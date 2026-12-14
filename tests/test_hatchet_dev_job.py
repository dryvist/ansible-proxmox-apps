"""Unit tests for the Hatchet dev-job workflow."""

import json
import sys

import pytest

from hatchet_work_loop_support import PEPPER, FakeContext, FakeRouter, work_loop  # noqa: F401

DEV_JOB = {"id": "7", "title": "Add a pack", "labels": ["dev-job"], "result": ""}


def test_dev_job_plans_an_allowlisted_job_and_queues_it_for_dispatch(work_loop, monkeypatch):
    monkeypatch.setitem(work_loop.SETTINGS, "repo_allowlist", "o/r, o/other")
    job = {**DEV_JOB, "description": "repo: o/r\nprofile: cribl-pack-build\nBuild it."}
    router = FakeRouter(
        {"dev_plan": {"plan": "1. Add the pack."}},
        {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}},
    )
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("dev-job", FakeContext(), {}, work_loop.dev_job_steps)

    assert result == {"jobs": {"7": "planned"}}
    payload = json.loads(router.requests(PEPPER)[0])
    assert payload["decision"] == "dev_plan" and payload["tier"] == "standard"
    assert "cribl-pack-build" in payload["data"]["profile"]
    updates = [text for text in router.requests(work_loop.CLERK) if text.startswith("Update Vikunja task 7:")]
    assert len(updates) == 1
    assert "dev-job:planned" in updates[0] and "openhands-ready" in updates[0]
    assert "dev-job plan:\n1. Add the pack." in updates[0]


@pytest.mark.parametrize("description", ["repo: x/y", "no repository line", "repo: o/r\nprofile: missing"])
def test_dev_job_blocks_a_job_it_cannot_plan_without_asking_pepper(work_loop, monkeypatch, description):
    monkeypatch.setitem(work_loop.SETTINGS, "repo_allowlist", "o/r")
    job = {**DEV_JOB, "description": description}
    router = FakeRouter({}, {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}})
    monkeypatch.setattr(work_loop, "ask", router)

    result = work_loop.run_workflow("dev-job", FakeContext(), {}, work_loop.dev_job_steps)

    assert result == {"jobs": {"7": "blocked"}}
    assert router.judged() == []
    assert any("dev-job:blocked" in text for text in router.requests(work_loop.CLERK))


@pytest.mark.parametrize(("checks", "verdict", "outcome"), [
    ("pending", None, "testing: pending"),
    ("failure", None, "testing: failure"),
    ("success", "pass", "validated"),
    ("success", "fail", "blocked"),
])
def test_dev_job_validates_only_after_every_check_passes(work_loop, monkeypatch, checks, verdict, outcome):
    job = {
        **DEV_JOB,
        "labels": ["dev-job", "dev-job:planned"],
        "description": "repo: o/r\ndev-job plan:\n1. Add the pack.",
        "result": "openhands:done https://github.com/o/r/pull/3 Tests: make test, no new failures.",
    }
    router = FakeRouter(
        {"dev_validate": {"verdict": verdict, "reason": "matches the plan"}},
        {"List open tasks labelled dev-job": {"status": "ok", "items": [job]}},
    )
    monkeypatch.setattr(work_loop, "ask", router)
    monkeypatch.setattr(sys.modules["dev_job"], "pull_checks", lambda owner, repo, number: checks)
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


def test_dev_job_skips_finished_jobs_and_intake_skips_dev_job_tasks(work_loop, monkeypatch):
    finished = {**DEV_JOB, "labels": ["dev-job", "dev-job:planned", "dev-job:validated"], "description": "repo: o/r"}
    task = {"id": "8", "title": "t", "description": "repo: o/r", "labels": ["dev-job"], "project_id": "9", "latest_comment": ""}
    router = FakeRouter(
        {"start_or_halt": {"start": True, "slots": 0}},
        {
            "List open tasks labelled dev-job": {"status": "ok", "items": [finished]},
            "List open tasks created or changed": {"status": "ok", "items": [task]},
            "Return the text of the latest comment": {"status": "ok", "items": []},
        },
    )
    monkeypatch.setattr(work_loop, "ask", router)

    assert work_loop.run_workflow("dev-job", FakeContext(), {}, work_loop.dev_job_steps) == {"jobs": {}}
    work_loop.run_workflow("intake", FakeContext(), {}, work_loop.intake_steps)

    assert "classify" not in router.judged()
