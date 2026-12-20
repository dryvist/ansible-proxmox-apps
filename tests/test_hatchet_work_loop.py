"""Unit tests for the Hatchet work-loop worker in roles/hatchet_docker/files/work_loop."""

from __future__ import annotations

import json
import re
from pathlib import Path
import sys

import pytest

KINDS = ["classify", "dedupe", "estimate", "start_or_halt", "pick_next", "throughput", "stale", "dev_plan", "dev_validate"]
SETTING_PLACEHOLDERS = ["{openhands_project}", "{repo_allowlist}", "{audit_task}", "{max_runs}"]
from hatchet_work_loop_support import PEPPER, FakeContext, FakeRouter, work_loop  # noqa: F401


def test_answer_json_reads_fenced_object_and_rejects_reply_without_one(work_loop):
    reply = 'Here is the answer:\n```json\n{"decisions": [], "clerk_requests": ["Update task 1"]}\n```'
    assert work_loop.answer_json(reply) == {"decisions": [], "clerk_requests": ["Update task 1"]}
    with pytest.raises(ValueError):
        work_loop.answer_json("no object here")


def test_judge_sends_decision_tier_instruction_and_data_and_raises_on_refusal(work_loop, monkeypatch):
    router = FakeRouter({"classify": {"class": "homelab"}})
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.judge("classify", {"id": "5"}, FakeContext(), "run-1")

    assert result == {"class": "homelab"}
    payload = json.loads(router.requests(PEPPER)[0])
    assert payload["decision"] == "classify" and payload["tier"] == "fast"
    assert "homelab" in payload["instruction"]
    assert payload["data"] == {"id": "5"}

    def refuse(model, content):
        return json.dumps({"status": "refused", "decision": "dedupe", "result": {}, "reason": "unclear"})

    monkeypatch.setattr(work_loop, "ask", refuse)
    with pytest.raises(RuntimeError, match="dedupe.*refused.*unclear"):
        work_loop.judge("dedupe", {}, FakeContext(), "run-2")


def test_judge_prints_one_json_event_line_to_stdout(work_loop, monkeypatch, capsys):
    monkeypatch.setattr(work_loop, "ask", FakeRouter({"classify": {"class": "homelab"}}))

    work_loop.judge("classify", {"id": "5"}, FakeContext(), "run-1")

    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 1
    event = json.loads(lines[0])
    assert event["source"] == "hatchet-work-loop"
    assert event["event"] == "judgment"
    assert event["kind"] == "classify"


@pytest.mark.parametrize("task_class", ["homelab", "client-or-work"])
def test_intake_adds_openhands_ready_only_for_non_client_work(work_loop, monkeypatch, task_class):
    task = {"id": "5", "title": "t", "description": "repo: o/r", "project_id": "9", "latest_comment": ""}
    router = FakeRouter(
        {
            "start_or_halt": {"start": True, "slots": 0},
            "classify": {"class": task_class},
            "dedupe": {"duplicate_of": None},
            "estimate": {"effort": 2, "openhands_ready": True},
        },
        {
            "List open tasks created or changed": {"status": "ok", "items": [task]},
            "Return the text of the latest comment": {"status": "ok", "items": []},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    work_loop.run_workflow("intake", FakeContext(), {}, work_loop.intake_steps)

    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task 5:")]
    assert len(updates) == 1
    assert "effort:2" in updates[0]
    if task_class == "homelab":
        assert "openhands:ready" in updates[0]
        assert "openhands-ready" not in updates[0]
    else:
        assert "openhands:ready" not in updates[0]
        assert "openhands-ready" not in updates[0]


def test_intake_halts_after_audit_read_when_gate_says_no(work_loop, monkeypatch):
    router = FakeRouter({"start_or_halt": {"start": False, "slots": 0}})
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("intake", FakeContext(), {}, work_loop.intake_steps)

    assert result == {"intake": "closed"}
    assert router.judged() == ["start_or_halt"]
    clerk_requests = router.requests(work_loop.CLERK)
    assert len(clerk_requests) == 1
    assert clerk_requests[0].startswith("Return the text of the latest comment starting 'work-loop audit:'")


def test_dispatch_applies_only_candidate_ids_up_to_slots_in_pepper_order(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")
    candidates = [{"id": "1"}, {"id": "2"}, {"id": "3"}]
    router = FakeRouter(
        {
            "start_or_halt": {"start": True, "slots": 2},
            "pick_next": {"task_ids": [3, 99, 1, 2, 3]},
        },
        {
            "labelled openhands. Return each": {"status": "ok", "items": []},
            "labelled openhands:ready or openhands-ready. Return each": {"status": "ok", "items": candidates},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    assert result["dispatched"] == ["3", "1"]
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task")]
    assert [text.split(":", 1)[0] for text in updates] == ["Update Vikunja task 3", "Update Vikunja task 1"]


def test_dispatch_matches_int_pick_to_string_candidate_id(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")
    router = FakeRouter(
        {
            "start_or_halt": {"start": True, "slots": 1},
            "pick_next": {"task_ids": [10739]},
        },
        {
            "labelled openhands. Return each": {"status": "ok", "items": []},
            "labelled openhands:ready or openhands-ready. Return each": {"status": "ok", "items": [{"id": "10739"}]},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    assert result["dispatched"] == ["10739"]
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task 10739:")]
    assert len(updates) == 1


def test_dispatch_counts_only_dispatched_tasks_without_a_later_result_as_running(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")
    open_tasks = [
        {"id": "7", "dispatched_at": "", "result_at": ""},
        {"id": "8", "dispatched_at": "2026-12-06T10:00:00Z", "result_at": ""},
        {"id": "9", "dispatch": "openhands:dispatch task=9 attempt=a",
         "result": "openhands:done https://github.com/o/r/pull/3 task=9 attempt=a repo=o/r head=abc reason=ok"},
    ]
    router = FakeRouter(
        {"start_or_halt": {"start": False, "slots": 0}},
        {"labelled openhands. Return each": {"status": "ok", "items": open_tasks}},
    )
    monkeypatch.setattr(work_loop, "ask", router)

    work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    gate = [data for data in router.judgment_data("start_or_halt")][0]
    assert gate["running"] == 1


def test_memory_recalls_both_banks_before_first_judgment_and_retains_after_last_request(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_HINDSIGHT_URL", "https://memory.example.invalid")
    monkeypatch.setenv("WORK_LOOP_HINDSIGHT_SHARED_BANK", "shared-bank")
    events = []

    def fake_memory_post(path, body):
        events.append(("memory", path))
        return {"results": []}

    router = FakeRouter({"start_or_halt": {"start": False, "slots": 0}})

    def recording_ask(model, content):
        events.append(("ask", model))
        return router(model, content)

    monkeypatch.setattr(sys.modules["hindsight"], "memory_post", fake_memory_post)
    monkeypatch.setattr(work_loop, "ask", recording_ask)

    work_loop.run_workflow("intake", FakeContext(), {}, work_loop.intake_steps)

    first_ask = events.index(("ask", PEPPER))
    assert events.index(("memory", "work-loop-intake/memories/recall")) < first_ask
    assert events.index(("memory", "shared-bank/memories/recall")) < first_ask
    last_ask = max(index for index, (kind, _) in enumerate(events) if kind == "ask")
    assert events.index(("memory", "work-loop-intake/memories")) > last_ask
    assert events.index(("memory", "shared-bank/memories")) > last_ask


@pytest.mark.parametrize("kind", KINDS)
def test_decision_file_exists_and_fills_every_setting_placeholder(work_loop, kind):
    text = work_loop.decision_text(kind)
    assert text.startswith("# ")
    for placeholder in SETTING_PLACEHOLDERS:
        assert placeholder not in text


@pytest.mark.parametrize("value", ["true", "1", "yes", "invalid"])
def test_paused_dispatch_selects_nothing(work_loop, monkeypatch, value):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", value)
    router = FakeRouter({"start_or_halt": {"start": True, "slots": 6}})
    monkeypatch.setattr(work_loop, "ask", router)
    assert work_loop.dispatch_steps(FakeContext(), "paused", {}, {}) == {"dispatched": []}
    assert router.calls == []


def test_dispatch_writes_a_unique_attempt_for_each_task_and_run(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")
    router = FakeRouter(
        {"start_or_halt": {"start": True, "slots": 2}, "pick_next": {"task_ids": [1, 2]}},
        {"labelled openhands:ready or openhands-ready": {"status": "ok", "items": [{"id": "1"}, {"id": "2"}]}},
    )
    monkeypatch.setattr(work_loop, "ask", router)
    for run in ("first", "second"):
        work_loop.dispatch_steps(FakeContext(), run, {}, {})
    writes = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task")]
    attempts = [re.search(r"openhands:dispatch task=\d+ attempt=([^']+)", text).group(1) for text in writes]
    assert len(attempts) == len(set(attempts)) == 4
    assert all("add the label openhands," in text for text in writes)
    assert all("remove the labels openhands:ready, openhands-ready" in text for text in writes)


def test_dispatch_stops_after_pause_is_enabled_mid_run(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_DISPATCH_PAUSED", "false")
    router = FakeRouter(
        {"start_or_halt": {"start": True, "slots": 2}, "pick_next": {"task_ids": [1, 2]}},
        {"labelled openhands:ready or openhands-ready": {"status": "ok", "items": [{"id": "1"}, {"id": "2"}]}},
    )

    def pause_after_first_write(model, content):
        response = router(model, content)
        if model == work_loop.CLERK and "Update Vikunja task 1:" in content:
            monkeypatch.setenv("WORK_LOOP_DISPATCH_PAUSED", "true")
        return response

    monkeypatch.setattr(work_loop, "ask", pause_after_first_write)
    assert work_loop.dispatch_steps(FakeContext(), "pause", {}, {}) == {"dispatched": ["1"]}
    assert len([text for text in router.requests(work_loop.CLERK) if text.startswith("Update")]) == 1


def test_pause_default_reaches_worker_compose_environment():
    import yaml

    role = Path(__file__).resolve().parent.parent / "roles/hatchet_docker"
    defaults = yaml.safe_load((role / "defaults/main.yml").read_text())
    assert defaults["hatchet_docker_work_loop_dispatch_paused"] is True
    compose = (role / "templates/docker-compose.yml.j2").read_text()
    worker = compose.split("  hatchet-work-loop:", 1)[1].split("    volumes:", 1)[0]
    assert re.search(r"WORK_LOOP_DISPATCH_PAUSED:.*hatchet_docker_work_loop_dispatch_paused.*bool", worker)
