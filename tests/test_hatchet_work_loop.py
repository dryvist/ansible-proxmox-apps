"""Unit tests for the Hatchet work-loop worker in roles/hatchet_docker/files/work_loop."""

from __future__ import annotations

import importlib.util
import json
import sys
import types
from pathlib import Path

import pytest

WORK_LOOP = Path(__file__).resolve().parent.parent / "roles/hatchet_docker/files/work_loop"
KINDS = ["classify", "dedupe", "estimate", "start_or_halt", "pick_next", "throughput", "stale"]
SETTING_PLACEHOLDERS = ["{openhands_project}", "{repo_allowlist}", "{audit_task}", "{max_runs}"]
PEPPER = "pepper-model"


def _stub_hatchet_sdk() -> types.ModuleType:
    sdk = types.ModuleType("hatchet_sdk")

    class Hatchet:
        def task(self, **_kwargs):
            return lambda function: function

        def worker(self, *_args, **_kwargs):
            return types.SimpleNamespace(start=lambda: None)

    class ConcurrencyExpression:
        def __init__(self, **kwargs):
            self.kwargs = kwargs

    class ConcurrencyLimitStrategy:
        CANCEL_NEWEST = "CANCEL_NEWEST"

    class Context:
        pass

    class EmptyModel:
        pass

    sdk.Hatchet = Hatchet
    sdk.ConcurrencyExpression = ConcurrencyExpression
    sdk.ConcurrencyLimitStrategy = ConcurrencyLimitStrategy
    sdk.Context = Context
    sdk.EmptyModel = EmptyModel
    return sdk


class FakeContext:
    workflow_run_id = "run-1"

    def __init__(self):
        self.lines = []

    def log(self, line):
        self.lines.append(line)


class FakeRouter:
    """Answers Pepper by decision name and the clerk by a substring of its request text. Clerk ids are strings."""

    def __init__(self, judgments, clerk_replies=None):
        self.judgments = judgments
        self.clerk_replies = clerk_replies or {}
        self.calls = []

    def __call__(self, model, content):
        self.calls.append((model, content))
        body = content.split("\n", 1)[1]
        if model == PEPPER:
            kind = json.loads(body)["decision"]
            return json.dumps({"status": "ok", "decision": kind, "result": self.judgments.get(kind, {}), "reason": "ok"})
        for text, reply in self.clerk_replies.items():
            if text in body:
                return json.dumps(reply)
        return json.dumps({"status": "ok", "outcome": "done", "items": []})

    def requests(self, model):
        return [content.split("\n", 1)[1] for sent, content in self.calls if sent == model]

    def judged(self):
        return [json.loads(text)["decision"] for text in self.requests(PEPPER)]

    def judgment_data(self, kind):
        return [json.loads(text)["data"] for text in self.requests(PEPPER) if json.loads(text)["decision"] == kind]


@pytest.fixture
def work_loop(monkeypatch):
    monkeypatch.setitem(sys.modules, "hatchet_sdk", _stub_hatchet_sdk())
    monkeypatch.delenv("WORK_LOOP_HINDSIGHT_URL", raising=False)
    monkeypatch.setenv("WORK_LOOP_PEPPER_MODEL", PEPPER)
    monkeypatch.syspath_prepend(str(WORK_LOOP))
    monkeypatch.delitem(sys.modules, "github_audit", raising=False)
    spec = importlib.util.spec_from_file_location("work_loop_worker", WORK_LOOP / "worker.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
        assert "openhands-ready" in updates[0]
    else:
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
    candidates = [{"id": "1"}, {"id": "2"}, {"id": "3"}]
    router = FakeRouter(
        {
            "start_or_halt": {"start": True, "slots": 2},
            "pick_next": {"task_ids": [3, 99, 1, 2, 3]},
        },
        {
            "labelled openhands. Return each": {"status": "ok", "items": []},
            "labelled openhands-ready. Return each": {"status": "ok", "items": candidates},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    assert result["dispatched"] == ["3", "1"]
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task")]
    assert [text.split(":", 1)[0] for text in updates] == ["Update Vikunja task 3", "Update Vikunja task 1"]


def test_dispatch_matches_int_pick_to_string_candidate_id(work_loop, monkeypatch):
    router = FakeRouter(
        {
            "start_or_halt": {"start": True, "slots": 1},
            "pick_next": {"task_ids": [10739]},
        },
        {
            "labelled openhands. Return each": {"status": "ok", "items": []},
            "labelled openhands-ready. Return each": {"status": "ok", "items": [{"id": "10739"}]},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    assert result["dispatched"] == ["10739"]
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task 10739:")]
    assert len(updates) == 1


def test_dispatch_counts_only_dispatched_tasks_without_a_later_result_as_running(work_loop, monkeypatch):
    open_tasks = [
        {"id": "7", "dispatched_at": "", "result_at": ""},
        {"id": "8", "dispatched_at": "2026-12-06T10:00:00Z", "result_at": ""},
        {"id": "9", "dispatched_at": "2026-12-06T10:00:00Z", "result_at": "2026-12-06T11:00:00Z"},
    ]
    router = FakeRouter(
        {"start_or_halt": {"start": False, "slots": 0}},
        {"labelled openhands. Return each": {"status": "ok", "items": open_tasks}},
    )
    monkeypatch.setattr(work_loop, "ask", router)

    work_loop.run_workflow("dispatch", FakeContext(), {}, work_loop.dispatch_steps)

    gate = [data for data in router.judgment_data("start_or_halt")][0]
    assert gate["running"] == 1


def test_audit_counts_passes_from_github_and_writes_pepper_limit(work_loop, monkeypatch):
    done = [
        {"task_id": "4", "text": "openhands:done https://github.com/o/r/pull/1"},
        {"task_id": "5", "text": "openhands:done https://github.com/o/r/pull/2"},
        {"task_id": "6", "text": "openhands:done https://github.com/o/r/pull/3"},
    ]
    conclusions = {"1": "success", "2": "failure", "3": None}

    def fake_github(path):
        if "/pulls/" in path:
            return {"head": {"sha": path.rsplit("/", 1)[-1]}}
        number = path.split("/commits/")[1].split("/")[0]
        check_runs = [] if conclusions[number] is None else [{"id": 1, "conclusion": conclusions[number]}]
        return {"check_runs": check_runs}

    monkeypatch.setattr(sys.modules["github_audit"], "github_json", fake_github)
    ready_tasks = [{"id": "11", "created": "2026-11-20T08:00:00Z"}]
    router = FakeRouter(
        {"throughput": {"limit": 3, "intake_open": True}, "stale": {"stale": [7]}},
        {
            "List the latest 10 comments starting 'openhands:done'": {"status": "ok", "items": done},
            "labelled openhands-ready. Return each": {"status": "ok", "items": ready_tasks},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    work_loop.run_workflow("audit", FakeContext(), {}, work_loop.audit_steps)

    throughput = router.judgment_data("throughput")[0]
    assert throughput["passed"] == 1
    assert throughput["reviewed"] == 2
    stale_input = router.judgment_data("stale")[0]
    assert stale_input["ready"] == ready_tasks
    assert stale_input["running_or_dispatched"] == []
    writes = router.requests(work_loop.CLERK)
    assert any("limit 3; intake open; passed 1 of 2 reviewed; stale 7." in text for text in writes)
    assert "Comment on Vikunja task 7: work-loop audit: stale, what blocks this?" in writes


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

    monkeypatch.setattr(work_loop, "memory_post", fake_memory_post)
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
