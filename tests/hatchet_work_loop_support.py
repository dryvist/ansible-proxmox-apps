"""Shared test support for the Hatchet work-loop modules."""

from __future__ import annotations

import importlib.util
import json
import sys
import types
from pathlib import Path

import pytest

WORK_LOOP = Path(__file__).resolve().parent.parent / "roles/hatchet_docker/files/work_loop"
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
    for name in ("github_audit", "router_io", "hindsight", "dev_job"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    spec = importlib.util.spec_from_file_location("work_loop_worker", WORK_LOOP / "worker.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
