"""Tests for Hatchet audit outcomes and GitHub pull checks."""

import sys
from urllib.error import HTTPError

import pytest

from hatchet_work_loop_support import FakeContext, FakeRouter, work_loop  # noqa: F401


def github_responses(monkeypatch, *, pull=None, checks=None, required=None, protection=None, statuses=None, next_pull=None):
    audit = sys.modules["github_audit"]
    current = {"state": "open", "draft": False, "mergeable": True, "mergeable_state": "clean", "head": {"sha": "abc"}, "base": {"ref": "develop"}}
    current.update(pull or {})
    checks = checks if checks is not None else [{"id": 1, "name": "ci", "status": "completed", "conclusion": "success", "app": {"id": 5}}]
    required = required if required is not None else [{"context": "ci", "integration_id": 5}]
    calls = []

    def reply(path):
        calls.append(path)
        if "/pulls/" in path:
            return next_pull if next_pull and calls.count(path) > 1 else current
        if "/rules/branches/" in path:
            return [{"type": "required_status_checks", "parameters": {"required_status_checks": required}}]
        if "/protection/required_status_checks" in path:
            return protection or {"contexts": [], "checks": []}
        page = int(path.rsplit("page=", 1)[1])
        if "/check-runs?" in path:
            return {"check_runs": checks[(page - 1) * 100:page * 100]}
        if "/statuses?" in path:
            return (statuses or [])[(page - 1) * 100:page * 100]
        raise AssertionError(path)

    monkeypatch.setattr(audit, "github_json", reply)
    return audit, calls


def test_audit_counts_passes_from_github_and_writes_pepper_limit(work_loop, monkeypatch):
    done = [{"task_id": str(task), "text": f"openhands:done https://github.com/o/r/pull/{number}"}
            for task, number in zip((4, 5, 6), (1, 2, 3))]
    conclusions = {"1": "success", "2": "failure", "3": None}

    def fake_github(path):
        if "/pulls/" in path:
            return {"head": {"sha": path.rsplit("/", 1)[-1]}}
        number = path.split("/commits/")[1].split("/")[0]
        conclusion = conclusions[number]
        return {"check_runs": [] if conclusion is None else [{"id": 1, "conclusion": conclusion}]}

    monkeypatch.setattr(sys.modules["github_audit"], "github_json", fake_github)
    ready = [{"id": "11", "created": "2026-11-20T08:00:00Z"}]
    router = FakeRouter(
        {"throughput": {"limit": 3, "intake_open": True}, "stale": {"stale": [7]}},
        {
            "List the latest 10 comments starting 'openhands:done'": {"status": "ok", "items": done},
            "labelled openhands:ready or openhands-ready. Return each": {"status": "ok", "items": ready},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)
    work_loop.run_workflow("audit", FakeContext(), {}, work_loop.audit_steps)

    throughput = router.judgment_data("throughput")[0]
    stale = router.judgment_data("stale")[0]
    writes = router.requests(work_loop.CLERK)
    assert (throughput["passed"], throughput["reviewed"]) == (1, 2)
    assert stale["ready"] == ready and stale["running_or_dispatched"] == []
    assert any("passed 1 of 2 reviewed; stale 7." in text for text in writes)
    assert any("task 7: work-loop audit: stale" in text for text in writes)


@pytest.mark.parametrize(("pull", "outcome"), [
    ({"state": "closed"}, "closed-unmerged"), ({"state": "closed", "merged": True}, "merged"),
    ({"draft": True}, "pending"), ({"mergeable": False}, "pending"), ({"mergeable": None}, "pending"),
    ({"mergeable_state": "blocked"}, "pending"), ({"mergeable_state": "unknown"}, "pending"),
    ({"mergeable_state": None}, "pending"), ({"mergeable_state": "clean"}, "success"),
    ({"head": {"sha": "changed"}}, "head-changed"), ({}, "success"),
])
def test_ready_requires_open_non_draft_mergeable_current_head(work_loop, monkeypatch, pull, outcome):
    audit, _ = github_responses(monkeypatch, pull=pull)
    assert audit.pull_checks("o", "r", "3", "abc") == outcome


def test_missing_mergeable_state_is_not_ready(work_loop, monkeypatch):
    audit, _ = github_responses(monkeypatch)
    reply = audit.github_json

    def missing_state(path):
        result = reply(path)
        if "/pulls/" in path:
            result = dict(result)
            result.pop("mergeable_state", None)
        return result

    monkeypatch.setattr(audit, "github_json", missing_state)
    assert audit.pull_checks("o", "r", "3", "abc") == "pending"


@pytest.mark.parametrize(("status", "conclusion", "outcome"), [
    ("completed", "success", "success"), ("completed", "failure", "failure"),
    ("in_progress", None, "pending"), ("completed", "skipped", "pending"), ("completed", "neutral", "pending"),
])
def test_required_checks_require_completed_success(work_loop, monkeypatch, status, conclusion, outcome):
    check = {"id": 1, "name": "ci", "status": status, "conclusion": conclusion, "app": {"id": 5}}
    audit, _ = github_responses(monkeypatch, checks=[check])
    assert audit.pull_checks("o", "r", "3", "abc") == outcome


def test_missing_required_check_and_wrong_app_are_pending(work_loop, monkeypatch):
    checks = [[], [{"id": 1, "name": "ci", "status": "completed", "conclusion": "success", "app": {"id": 99}}]]
    for rows in checks:
        audit, _ = github_responses(monkeypatch, checks=rows)
        assert audit.pull_checks("o", "r", "3", "abc") == "pending"


def test_check_run_pagination_includes_required_check_after_first_hundred(work_loop, monkeypatch):
    checks = [{"id": i, "name": f"optional-{i}", "status": "completed", "conclusion": "success"} for i in range(100)]
    checks.append({"id": 101, "name": "ci", "status": "completed", "conclusion": "failure", "app": {"id": 5}})
    audit, calls = github_responses(monkeypatch, checks=checks)
    assert audit.pull_checks("o", "r", "3", "abc") == "failure"
    assert any("check-runs?per_page=100&page=2" in call for call in calls)


def test_ready_is_revoked_if_head_changes_during_check_read(work_loop, monkeypatch):
    latest = {"state": "open", "draft": False, "mergeable": True, "head": {"sha": "new"}}
    audit, _ = github_responses(monkeypatch, next_pull=latest)
    assert audit.pull_checks("o", "r", "3", "abc") == "head-changed"


def test_classic_required_status_is_checked(work_loop, monkeypatch):
    args = {"required": [], "checks": [], "protection": {"contexts": ["legacy"]}}
    audit, _ = github_responses(monkeypatch, **args, statuses=[{"context": "legacy", "state": "success"}])
    assert audit.pull_checks("o", "r", "3", "abc") == "success"
    audit, _ = github_responses(monkeypatch, **args)
    assert audit.pull_checks("o", "r", "3", "abc") == "pending"


@pytest.mark.parametrize(("conclusion", "outcome"), [("success", "success"), ("failure", "failure")])
def test_ruleset_required_checks_apply_when_classic_protection_is_absent(work_loop, monkeypatch, conclusion, outcome):
    check = {"id": 1, "name": "ci", "status": "completed", "conclusion": conclusion, "app": {"id": 5}}
    audit, _ = github_responses(monkeypatch, checks=[check])
    reply = audit.github_json

    def ruleset_only(path):
        if path.endswith("/protection/required_status_checks"):
            raise HTTPError(path, 404, "Not Found", {}, None)
        if path == "o/r/branches/develop":
            return {"name": "develop", "protected": True}
        return reply(path)

    monkeypatch.setattr(audit, "github_json", ruleset_only)
    assert audit.pull_checks("o", "r", "3", "abc") == outcome


@pytest.mark.parametrize("checks", [[], [{"id": 1, "name": "optional", "status": "completed", "conclusion": "failure"}]])
def test_known_empty_required_checks_are_ready_regardless_of_optional_runs(work_loop, monkeypatch, checks):
    audit, calls = github_responses(monkeypatch, required=[], protection={"contexts": [], "checks": []}, checks=checks)
    assert audit.pull_checks("o", "r", "3", "abc") == "success"
    assert calls.count("o/r/pulls/3") == 2


@pytest.mark.parametrize(("state", "outcome"), [(None, "pending"), ("failure", "failure"), ("success", "success")])
def test_classic_context_from_branch_fallback_is_required_with_ruleset_checks(work_loop, monkeypatch, state, outcome):
    statuses = [{"context": "legacy", "state": state}] if state else []
    audit, _ = github_responses(monkeypatch, statuses=statuses)
    reply = audit.github_json

    def branch_fallback(path):
        if path.endswith("/protection/required_status_checks"):
            raise HTTPError(path, 404, "Not Found", {}, None)
        if path == "o/r/branches/develop":
            return {"protected": True, "protection": {"required_status_checks": {"contexts": ["legacy"]}}}
        return reply(path)

    monkeypatch.setattr(audit, "github_json", branch_fallback)
    assert audit.pull_checks("o", "r", "3", "abc") == outcome
