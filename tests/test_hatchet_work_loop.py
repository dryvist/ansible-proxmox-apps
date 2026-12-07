"""Unit tests for the Hatchet work-loop worker in roles/hatchet_docker/files/work_loop."""

from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

import pytest

WORK_LOOP = Path(__file__).resolve().parent.parent / "roles/hatchet_docker/files/work_loop"
WORKFLOWS = ["intake", "dispatch", "audit"]
SETTING_PLACEHOLDERS = ["{openhands_project}", "{repo_allowlist}", "{audit_task}", "{max_runs}"]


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


@pytest.fixture
def work_loop(monkeypatch):
    monkeypatch.setitem(sys.modules, "hatchet_sdk", _stub_hatchet_sdk())
    monkeypatch.delenv("WORK_LOOP_HINDSIGHT_URL", raising=False)
    spec = importlib.util.spec_from_file_location("work_loop_worker", WORK_LOOP / "worker.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_answer_json_reads_fenced_object_and_rejects_reply_without_one(work_loop):
    reply = 'Here is the answer:\n```json\n{"decisions": [], "clerk_requests": ["Update task 1"]}\n```'
    assert work_loop.answer_json(reply) == {"decisions": [], "clerk_requests": ["Update task 1"]}
    with pytest.raises(ValueError):
        work_loop.answer_json("no object here")


def test_decide_and_apply_sends_each_clerk_request_in_order(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_PEPPER_MODEL", "pepper-model")
    sent = []

    def fake_ask(model, content):
        sent.append((model, content))
        if model == "pepper-model":
            return '{"status": "ok", "decision": "intake", "result": {"clerk_requests": ["first request", "second request"]}, "reason": "ok"}'
        return '{"status": "ok", "outcome": "done"}'

    monkeypatch.setattr(work_loop, "ask", fake_ask)

    result = work_loop.decide_and_apply("intake", FakeContext(), {})

    clerk_texts = [content.split("\n", 1)[1] for model, content in sent if model == work_loop.CLERK]
    assert clerk_texts == ["first request", "second request"]
    assert [item["request"] for item in result["applied"]] == ["first request", "second request"]


def test_decide_and_apply_refused_envelope_raises_and_never_calls_clerk(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_PEPPER_MODEL", "pepper-model")
    sent = []

    def fake_ask(model, content):
        sent.append(model)
        return '{"status": "refused", "decision": "dispatch", "result": {"clerk_requests": ["update task 7"]}, "reason": "no safe decision"}'

    monkeypatch.setattr(work_loop, "ask", fake_ask)

    with pytest.raises(RuntimeError, match="refused"):
        work_loop.decide_and_apply("dispatch", FakeContext(), {})
    assert work_loop.CLERK not in sent


def test_decide_and_apply_raises_when_a_clerk_reply_is_not_ok(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_PEPPER_MODEL", "pepper-model")

    def fake_ask(model, content):
        if model == "pepper-model":
            return '{"status": "ok", "decision": "dispatch", "result": {"clerk_requests": ["update task 7"]}, "reason": "ok"}'
        return '{"status": "refused", "outcome": "no mandate"}'

    monkeypatch.setattr(work_loop, "ask", fake_ask)

    with pytest.raises(RuntimeError):
        work_loop.decide_and_apply("dispatch", FakeContext(), {})


def test_memory_recalls_both_banks_before_pepper_and_retains_after(work_loop, monkeypatch):
    monkeypatch.setenv("WORK_LOOP_PEPPER_MODEL", "pepper-model")
    monkeypatch.setenv("WORK_LOOP_HINDSIGHT_URL", "https://memory.example.invalid")
    monkeypatch.setenv("WORK_LOOP_HINDSIGHT_SHARED_BANK", "shared-bank")
    events = []

    def fake_memory_post(path, body):
        events.append(("memory", path))
        return {"results": []}

    def fake_ask(model, content):
        events.append(("ask", model))
        if model == "pepper-model":
            return '{"status": "ok", "decision": "intake", "result": {"clerk_requests": ["first request"]}, "reason": "ok"}'
        return '{"status": "ok", "outcome": "done"}'

    monkeypatch.setattr(work_loop, "memory_post", fake_memory_post)
    monkeypatch.setattr(work_loop, "ask", fake_ask)

    work_loop.decide_and_apply("intake", FakeContext(), {})

    pepper_at = events.index(("ask", "pepper-model"))
    assert events.index(("memory", "work-loop-intake/memories/recall")) < pepper_at
    assert events.index(("memory", "shared-bank/memories/recall")) < pepper_at
    last_ask = max(index for index, (kind, _) in enumerate(events) if kind == "ask")
    assert events.index(("memory", "work-loop-intake/memories")) > last_ask
    assert events.index(("memory", "shared-bank/memories")) > last_ask


@pytest.mark.parametrize("workflow", WORKFLOWS)
def test_instruction_fills_every_setting_placeholder(work_loop, workflow):
    text = work_loop.instruction(workflow)
    for placeholder in SETTING_PLACEHOLDERS:
        assert placeholder not in text
