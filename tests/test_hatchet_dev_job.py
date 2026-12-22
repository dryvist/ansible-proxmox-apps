"""Unit tests for the Hatchet dev-job workflow."""

import sys

import pytest

from hatchet_work_loop_support import FakeContext, FakeRouter, work_loop  # noqa: F401

DEV_JOB = {"id": "7", "title": "Add a pack", "labels": ["dev-job"], "result": ""}


def test_dev_job_plans_an_allowlisted_job_and_queues_it_for_dispatch(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "repo_allowlist", "o/r, o/other")
    job = {**DEV_JOB, "description": "repo: o/r\nprofile: cribl-pack-build\nBuild it."}
    router = FakeRouter(
        {"dev_plan": {"plan": "1. Add the pack."}},
        {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}},
    )
    router.install(monkeypatch, work_loop)

    result = work_loop.run_workflow("dev-job", FakeContext(), {}, work_loop.dev_job_steps)

    assert result == {"jobs": {"7": "planned"}}
    assert "cribl-pack-build" in router.judgment_data("dev_plan")[0]["profile"]
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task 7:")]
    assert len(updates) == 1
    assert "dev-job:planned" in updates[0] and "openhands:ready" in updates[0]
    assert "dev-job plan:\n1. Add the pack." in updates[0]


@pytest.mark.parametrize("description", ["repo: x/y", "no repository line", "repo: o/r\nprofile: missing"])
def test_dev_job_blocks_a_job_it_cannot_plan_without_a_judgment(work_loop, monkeypatch, description):
    monkeypatch.setitem(work_loop.SETTINGS, "repo_allowlist", "o/r")
    job = {**DEV_JOB, "description": description}
    router = FakeRouter({}, {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}})
    router.install(monkeypatch, work_loop)

    result = work_loop.run_workflow("dev-job", FakeContext(), {}, work_loop.dev_job_steps)

    assert result == {"jobs": {"7": "blocked"}}
    assert router.judged() == []
    assert any("dev-job:blocked" in text for text in router.requests(work_loop.CLERK))


@pytest.mark.parametrize(("checks", "verdict", "outcome"), [
    ("pending", None, "pending"),
    ("failure", None, "failure"),
    ("success", "pass", "ready"),
    ("success", "fail", "blocked"),
])
def test_dev_job_validates_only_after_every_check_passes(work_loop, monkeypatch, checks, verdict, outcome):
    job = {
        **DEV_JOB,
        "labels": ["dev-job", "dev-job:planned"],
        "description": "repo: o/r\ndev-job plan:\n1. Add the pack.",
        "dispatch": "openhands:dispatch task=7 attempt=a",
        "result": "openhands:done https://github.com/o/r/pull/3 task=7 attempt=a repo=o/r head=abc reason=ok",
    }
    router = FakeRouter(
        {"dev_validate": {"verdict": verdict, "reason": "matches the plan"}},
        {
            "List open tasks labelled dev-job": {"status": "ok", "items": [job]},
            "Return the latest openhands:dispatch comment": {
                "status": "ok", "items": [{"text": "openhands:dispatch task=7 attempt=a"}],
            },
        },
    )
    router.install(monkeypatch, work_loop)
    monkeypatch.setattr(sys.modules["dev_job"], "pull_checks", lambda owner, repo, number, expected_head: checks)
    monkeypatch.setattr(sys.modules["dev_job"], "pull_diff", lambda owner, repo, number: "diff --git a/x b/x")

    result = work_loop.run_workflow("dev-job", FakeContext(), {}, work_loop.dev_job_steps)

    assert result == {"jobs": {"7": outcome}}
    if verdict is None:
        assert router.judged() == []
    else:
        data = router.judgment_data("dev_validate")[0]
        assert data["plan"].strip() == "1. Add the pack." and data["diff"].startswith("diff --git")
        label = "dev-job:validated" if verdict == "pass" else "dev-job:blocked"
        assert any(label in text for text in router.requests(work_loop.CLERK))


def test_dev_job_blocks_with_the_planners_reason_when_the_plan_is_empty(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "repo_allowlist", "o/r")
    job = {**DEV_JOB, "description": "repo: o/r"}
    router = FakeRouter(
        {"dev_plan": {"plan": " ", "reason": "names no change"}},
        {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}},
    )
    router.install(monkeypatch, work_loop)

    assert work_loop.dev_job_steps(FakeContext(), "empty", {}, {}) == {"jobs": {"7": "blocked"}}
    assert any("the planner refused: names no change" in text for text in router.requests(work_loop.CLERK))


def test_a_failed_model_call_fails_the_run_after_the_other_jobs_finish(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "repo_allowlist", "o/r")
    jobs = [{**DEV_JOB, "description": "repo: o/r"}, {**DEV_JOB, "id": "8", "description": "repo: x/y"}]
    router = FakeRouter({}, {"List open tasks labelled dev-job": {"status": "ok", "items": jobs}})
    router.install(monkeypatch, work_loop)

    def refused(entry, data):
        raise OSError("HTTP Error 403")

    monkeypatch.setattr(work_loop, "decide", refused)
    with pytest.raises(RuntimeError, match="'7'"):
        work_loop.dev_job_steps(FakeContext(), "refused", {}, {})
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update")]
    assert len(updates) == 1 and "task 8" in updates[0]


def test_dev_job_keeps_validated_jobs_active(work_loop, monkeypatch):
    finished = {**DEV_JOB, "labels": ["dev-job", "dev-job:planned", "dev-job:validated"], "description": "repo: o/r"}
    router = FakeRouter({}, {"List open tasks labelled dev-job": {"status": "ok", "items": [finished]}})
    router.install(monkeypatch, work_loop)

    assert work_loop.dev_job_steps(FakeContext(), "active", {}, {}) == {"jobs": {"7": "implementing"}}


def result_job(labels=None, **overrides):
    return {
        **DEV_JOB,
        "labels": labels or ["openhands"],
        "description": "repo: o/r\ndev-job plan:\n1. Add the pack.",
        "dispatch": "openhands:dispatch task=7 attempt=a",
        "result": "openhands:done https://github.com/o/r/pull/3 task=7 attempt=a repo=o/r head=abc reason=ok",
        **overrides,
    }


@pytest.mark.parametrize("labels", [["openhands-ready", "dev-job-planned"], [{"title": "openhands:ready"}, {"title": "dev-job:planned"}]])
def test_legacy_and_canonical_loop_labels_are_read(work_loop, labels):
    names = sys.modules["dev_job"].label_names({"labels": labels + ["dev-job", "openhands"]})
    assert names == {"openhands:ready", "dev-job:planned", "dev-job", "openhands"}


@pytest.mark.parametrize("change", ["task=8", "attempt=stale"])
def test_stale_or_wrong_task_result_is_ignored_and_still_running(work_loop, monkeypatch, change):
    job = result_job()
    field = change.split("=", 1)[0]
    job["result"] = job["result"].replace(f"{field}={'7' if field == 'task' else 'a'}", change)
    assert sys.modules["dev_job"].task_result(job) is None
    assert work_loop.is_running(job) is True
    router = FakeRouter({}, {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}})
    router.install(monkeypatch, work_loop)
    assert work_loop.dev_job_steps(FakeContext(), "stale", {}, {}) == {"jobs": {"7": "implementing"}}
    assert not any(text.startswith("Update") for text in router.requests(work_loop.CLERK))


@pytest.mark.parametrize(("prefix", "pull", "head", "number"), [
    ("done", "https://github.com/o/r/pull/3", "abc", "3"),
    ("failed", "https://github.com/o/r/pull/3", "abc", "3"),
    ("failed", "none", "none", "none"),
])
def test_result_parser_preserves_reason(work_loop, prefix, pull, head, number):
    module = sys.modules["dev_job"]
    job = result_job(result=f"openhands:{prefix} {pull} task=7 attempt=a repo=o/r head={head} reason=tests failed with exit 1")
    parsed = module.task_result(job)
    assert parsed == {
        "status": prefix, "pr": number, "task": "7", "attempt": "a", "repo": "o/r",
        "head": head, "reason": "tests failed with exit 1",
    }


@pytest.mark.parametrize("fields", ["", " task=7 repo=o/r head=abc reason=ok"])
def test_result_parser_rejects_comments_without_attempt(work_loop, fields):
    job = result_job(result=f"openhands:done https://github.com/o/r/pull/3{fields}")
    assert sys.modules["dev_job"].task_result(job) is None
    assert work_loop.is_running(job) is True


@pytest.mark.parametrize("result", [
    "before openhands:done https://github.com/o/r/pull/3 task=7 attempt=a repo=o/r head=abc reason=ok",
    "openhands:done https://github.com/o/r/pull/3 task=7 attempt=a repo=o/r head=abc reason=ok\nafter",
])
def test_result_parser_rejects_extra_comment_text(work_loop, result):
    assert sys.modules["dev_job"].task_result(result_job(result=result)) is None


def test_result_parser_accepts_trailing_newline(work_loop):
    job = result_job(result=result_job()["result"] + "\n")
    assert sys.modules["dev_job"].task_result(job)["attempt"] == "a"


def test_result_parser_accepts_leading_whitespace_and_rejects_empty_reason(work_loop):
    module = sys.modules["dev_job"]
    job = result_job(result=" \n" + result_job()["result"])
    assert module.task_result(job)["attempt"] == "a"
    job["result"] = job["result"].replace("reason=ok", "reason=")
    assert module.task_result(job) is None


def test_reconcile_skips_write_when_a_new_dispatch_supersedes_result(work_loop, monkeypatch):
    job = result_job(result="openhands:failed none task=7 attempt=a repo=o/r head=none reason=tests failed")
    router = FakeRouter({}, {
        "List open tasks labelled dev-job": {"status": "ok", "items": [job]},
        "Return the latest openhands:dispatch comment": {
            "status": "ok", "items": [{"text": "openhands:dispatch task=7 attempt=b"}],
        },
    })
    router.install(monkeypatch, work_loop)

    assert work_loop.dev_job_steps(FakeContext(), "stale", {}, {}) == {"jobs": {"7": "implementing"}}
    assert not any(text.startswith("Update") for text in router.requests(work_loop.CLERK))


@pytest.mark.parametrize("labels", [["openhands"], ["dev-job", "dev-job:planned", "dev-job:validated", "review"]])
def test_ordinary_and_validated_jobs_reconcile_ready_idempotently_then_merge(work_loop, monkeypatch, labels):
    job = result_job(labels)
    router = FakeRouter({"dev_validate": {"verdict": "pass"}}, {
        "List open tasks labelled dev-job": {"status": "ok", "items": [job]},
        "Return the latest openhands:dispatch comment": {
            "status": "ok", "items": [{"text": "openhands:dispatch task=7 attempt=a"}],
        },
    })
    router.install(monkeypatch, work_loop)
    module = sys.modules["dev_job"]
    monkeypatch.setattr(module, "pull_checks", lambda *args: "success")
    monkeypatch.setattr(module, "pull_diff", lambda *args: "diff --git a/x b/x")
    assert work_loop.dev_job_steps(FakeContext(), "first", {}, {}) == {"jobs": {"7": "ready"}}
    writes = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update")]
    assert len(writes) == 1 and "review" in writes[0] and "status=ready" in writes[0]
    job["reconcile"] = "openhands:reconcile task=7 attempt=a head=abc status=ready"
    router.calls.clear()
    router.decisions.clear()
    assert work_loop.dev_job_steps(FakeContext(), "again", {}, {}) == {"jobs": {"7": "ready"}}
    assert not any(text.startswith("Update") for text in router.requests(work_loop.CLERK))
    assert router.judged() == []
    monkeypatch.setattr(module, "pull_checks", lambda *args: "merged")
    assert work_loop.dev_job_steps(FakeContext(), "merge", {}, {}) == {"jobs": {"7": "merged"}}
    assert any("mark the task done" in text for text in router.requests(work_loop.CLERK))


@pytest.mark.parametrize("state", ["pending", "failure", "closed-unmerged", "head-changed"])
def test_reconciliation_revokes_review_and_distinguishes_pr_states(work_loop, monkeypatch, state):
    job = result_job(["openhands", "review"], reconcile="openhands:reconcile task=7 attempt=a head=abc status=ready")
    router = FakeRouter({}, {
        "List open tasks labelled dev-job": {"status": "ok", "items": [job]},
        "Return the latest openhands:dispatch comment": {
            "status": "ok", "items": [{"text": "openhands:dispatch task=7 attempt=a"}],
        },
    })
    router.install(monkeypatch, work_loop)
    monkeypatch.setattr(sys.modules["dev_job"], "pull_checks", lambda *args: state)
    assert work_loop.dev_job_steps(FakeContext(), "check", {}, {}) == {"jobs": {"7": state}}
    writes = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update")]
    assert len(writes) == 1
    assert "remove the label" in writes[0] and "review" in writes[0] and f"status={state}" in writes[0]
    if state in ("failure", "closed-unmerged"):
        assert "dev-job:blocked" in writes[0]


def test_failed_result_blocks_with_reason_once(work_loop, monkeypatch):
    job = result_job(result="openhands:failed none task=7 attempt=a repo=o/r head=none reason=test command failed")
    router = FakeRouter({}, {
        "List open tasks labelled dev-job": {"status": "ok", "items": [job]},
        "Return the latest openhands:dispatch comment": {
            "status": "ok", "items": [{"text": "openhands:dispatch task=7 attempt=a"}],
        },
    })
    router.install(monkeypatch, work_loop)
    assert work_loop.dev_job_steps(FakeContext(), "failed", {}, {}) == {"jobs": {"7": "blocked"}}
    writes = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update")]
    assert len(writes) == 1 and "dev-job:blocked" in writes[0] and "reason=test command failed" in writes[0]
    job["reconcile"] = "openhands:reconcile task=7 attempt=a head=none status=blocked reason=test command failed"
    router.calls.clear()
    assert work_loop.dev_job_steps(FakeContext(), "again", {}, {}) == {"jobs": {"7": "blocked"}}
    assert not any(text.startswith("Update") for text in router.requests(work_loop.CLERK))
