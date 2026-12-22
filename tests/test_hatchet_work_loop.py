"""Unit tests for the Hatchet work-loop worker in roles/hatchet_docker/files/work_loop."""

from __future__ import annotations

import json
import re
from pathlib import Path
import sys

import pytest

from hatchet_work_loop_support import FakeContext, FakeRouter, work_loop  # noqa: F401

SETTING_PLACEHOLDERS = ["{openhands_project}", "{repo_allowlist}", "{audit_task}", "{max_runs}"]


def test_answer_json_reads_fenced_object_and_rejects_reply_without_one(work_loop):
    reply = 'Here is the answer:\n```json\n{"decisions": [], "clerk_requests": ["Update task 1"]}\n```'
    assert work_loop.answer_json(reply) == {"decisions": [], "clerk_requests": ["Update task 1"]}
    with pytest.raises(ValueError):
        work_loop.answer_json("no object here")


def test_decide_sends_the_fixed_prompt_first_and_binds_the_answer_to_the_schema(work_loop, monkeypatch):
    router_io = sys.modules["router_io"]
    monkeypatch.setenv("WORK_LOOP_MODEL", "judge-model")
    sent = []
    monkeypatch.setattr(router_io, "chat", lambda body: sent.append(body) or '{"stale": [], "reason": "none"}')

    assert router_io.decide(work_loop.DECISIONS["stale"], {"ready": []}) == {"stale": [], "reason": "none"}

    assert sent[0]["model"] == "judge-model"
    assert [message["role"] for message in sent[0]["messages"]] == ["system", "user"]
    assert sent[0]["messages"][1]["content"] == '{"ready": []}'
    assert sent[0]["response_format"]["json_schema"]["schema"] == work_loop.DECISIONS["stale"]["schema"]


def test_judge_prints_one_json_event_line_to_stdout(work_loop, monkeypatch, capsys):
    FakeRouter({"stale": {"stale": [5]}}).install(monkeypatch, work_loop)

    work_loop.judge("stale", {"ready": []}, FakeContext(), "run-1")

    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 1
    event = json.loads(lines[0])
    assert event["source"] == "hatchet-work-loop"
    assert event["event"] == "judgment"
    assert event["kind"] == "stale"


def test_dispatch_applies_only_candidate_ids_up_to_slots_in_answer_order(work_loop, monkeypatch):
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
    router.install(monkeypatch, work_loop)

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
    router.install(monkeypatch, work_loop)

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
    router.install(monkeypatch, work_loop)

    work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    assert router.judgment_data("start_or_halt")[0]["running"] == 1


def test_dispatch_never_exceeds_max_runs_whatever_the_model_answers(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")
    monkeypatch.setitem(work_loop.SETTINGS, "max_runs", "3")
    running = [{"id": "8", "dispatched_at": "2026-12-06T10:00:00Z", "result_at": ""}]
    router = FakeRouter(
        {"start_or_halt": {"start": True, "slots": 5}, "pick_next": {"task_ids": [1, 2, 3, 4]}},
        {
            "labelled openhands. Return each": {"status": "ok", "items": running},
            "labelled openhands:ready or openhands-ready. Return each": {
                "status": "ok", "items": [{"id": str(number)} for number in (1, 2, 3, 4)],
            },
        },
    )
    router.install(monkeypatch, work_loop)

    assert work_loop.dispatch_steps(FakeContext(), "cap", {}, {}) == {"dispatched": ["1", "2"]}


def test_memory_recalls_both_banks_before_first_judgment_and_retains_after_last_request(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_HINDSIGHT_URL", "https://memory.example.invalid")
    monkeypatch.setenv("WORK_LOOP_HINDSIGHT_SHARED_BANK", "shared-bank")
    events = []

    def fake_memory_post(path, body):
        events.append(("memory", path))
        return {"results": []}

    router = FakeRouter({"start_or_halt": {"start": False, "slots": 0}})

    def recording_ask(model, content):
        events.append(("ask", "clerk"))
        return router(model, content)

    def recording_decide(entry, data):
        events.append(("ask", "judgment"))
        return router.decide(entry, data)

    monkeypatch.setattr(sys.modules["hindsight"], "memory_post", fake_memory_post)
    monkeypatch.setattr(work_loop, "ask", recording_ask)
    monkeypatch.setattr(work_loop, "decide", recording_decide)
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")

    work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    first_ask = events.index(("ask", "judgment"))
    assert events.index(("memory", "work-loop-dispatch/memories/recall")) < first_ask
    assert events.index(("memory", "shared-bank/memories/recall")) < first_ask
    last_ask = max(index for index, (kind, _) in enumerate(events) if kind == "ask")
    assert events.index(("memory", "work-loop-dispatch/memories")) > last_ask
    assert events.index(("memory", "shared-bank/memories")) > last_ask


def test_every_catalog_entry_has_a_closed_schema_and_no_unfilled_setting(work_loop):
    assert set(work_loop.DECISIONS) == {"dev_plan", "dev_validate", "pick_next", "stale", "start_or_halt", "throughput"}
    for entry in [*work_loop.DECISIONS.values(), *work_loop.FANOUTS.values()]:
        schema = entry["schema"]
        assert schema["additionalProperties"] is False
        assert schema["required"] == list(schema["properties"])
        assert not any(placeholder in entry["prompt"] for placeholder in SETTING_PLACEHOLDERS)
    for entry in work_loop.FANOUTS.values():
        assert set(entry["fill"] + entry["add_labels"]) <= set(entry["schema"]["properties"])


@pytest.mark.parametrize("value", ["true", "1", "yes", "invalid"])
def test_paused_dispatch_selects_nothing(work_loop, monkeypatch, value):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", value)
    router = FakeRouter({"start_or_halt": {"start": True, "slots": 6}})
    router.install(monkeypatch, work_loop)
    assert work_loop.dispatch_steps(FakeContext(), "paused", {}, {}) == {"dispatched": []}
    assert router.calls == []


def test_dispatch_writes_a_unique_attempt_for_each_task_and_run(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "dispatch_paused", "false")
    router = FakeRouter(
        {"start_or_halt": {"start": True, "slots": 2}, "pick_next": {"task_ids": [1, 2]}},
        {"labelled openhands:ready or openhands-ready": {"status": "ok", "items": [{"id": "1"}, {"id": "2"}]}},
    )
    router.install(monkeypatch, work_loop)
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
    monkeypatch.setattr(work_loop, "decide", router.decide)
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
