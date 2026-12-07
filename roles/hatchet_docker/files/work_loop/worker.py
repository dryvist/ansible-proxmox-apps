"""Hatchet worker for the Vikunja-to-OpenHands work loop.

Three workflows: intake, dispatch and audit. A workflow gathers data, asks
Pepper, the homelab work authority, one small judgment at a time, and applies
each answer through a fixed Vikunja clerk request. Pepper and the clerk are
agents on the LLM router.
"""

import json
import os
import re
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from hatchet_sdk import ConcurrencyExpression, ConcurrencyLimitStrategy, Context, EmptyModel, Hatchet

CLERK = "agent-vikunja-clerk"
HERE = Path(__file__).resolve().parent
GITHUB_API = "https://api.github.com/repos/"
PR_URL = re.compile(r"https://github\.com/([^/\s]+)/([^/\s]+)/pull/(\d+)")
SETTINGS = {
    "openhands_project": os.environ.get("WORK_LOOP_OPENHANDS_PROJECT", ""),
    "repo_allowlist": os.environ.get("WORK_LOOP_REPO_ALLOWLIST", ""),
    "audit_task": os.environ.get("WORK_LOOP_AUDIT_TASK", ""),
    "max_runs": os.environ.get("WORK_LOOP_MAX_RUNS", "6"),
}

hatchet = Hatchet()

# Per-run request counter and journal of judgments and clerk requests. Both are
# dropped when the run ends, after its journal is retained.
_requests: dict[str, int] = defaultdict(int)
_journal: dict[str, list[dict]] = defaultdict(list)


def caller(request_id: str) -> str:
    return f"[caller: hatchet-work-loop; request: {request_id}]\n"


def ask(model: str, content: str) -> str:
    """Send one user message to a router agent and return its reply text."""
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": content}]}).encode()
    request = urllib.request.Request(
        os.environ["LLM_ROUTER_BASE_URL"].rstrip("/") + "/chat/completions",
        data=body,
        headers={
            "Authorization": "Bearer " + os.environ["WORK_LOOP_ROUTER_KEY"],
            "Content-Type": "application/json",
        },
    )
    timeout = int(os.environ.get("WORK_LOOP_AGENT_TIMEOUT_S", "900"))
    with urllib.request.urlopen(request, timeout=timeout) as reply:
        return json.load(reply)["choices"][0]["message"]["content"]


def answer_json(reply: str) -> dict:
    """Return the one JSON object an agent answered with, fenced or not."""
    start, end = reply.find("{"), reply.rfind("}")
    if start < 0 or end < start:
        raise ValueError("the agent's answer holds no JSON object")
    return json.loads(reply[start : end + 1])


def decision_text(kind: str) -> str:
    text = (HERE / "decisions" / f"{kind}.md").read_text(encoding="utf-8")
    for key, value in SETTINGS.items():
        text = text.replace("{" + key + "}", value)
    return text


def memory_post(path: str, body: dict) -> dict:
    """POST one JSON body to the Hindsight memory API and return its parsed reply."""
    request = urllib.request.Request(
        os.environ["WORK_LOOP_HINDSIGHT_URL"].rstrip("/") + "/v1/default/banks/" + path,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["WORK_LOOP_HINDSIGHT_KEY"],
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)


def memory_banks(workflow: str) -> list[str]:
    return [f"work-loop-{workflow}", os.environ.get("WORK_LOOP_HINDSIGHT_SHARED_BANK", "homelab-shared")]


def recall(workflow: str, ctx: Context) -> dict:
    """Read each memory bank before Pepper decides. Memory is advisory, so a failed call is logged and skipped."""
    memory = {}
    if not os.environ.get("WORK_LOOP_HINDSIGHT_URL"):
        return memory
    for bank in memory_banks(workflow):
        try:
            memory[bank] = memory_post(
                f"{bank}/memories/recall", {"query": f"work-loop {workflow} recent decisions and outcomes"}
            )
        except Exception as error:  # a memory failure never blocks or changes a decision
            ctx.log(f"warning: recall from memory bank {bank} failed: {type(error).__name__}")
    return memory


def retain(workflow: str, ctx: Context, summary: dict) -> None:
    """Write the run summary to each memory bank after the run's last request."""
    if not os.environ.get("WORK_LOOP_HINDSIGHT_URL"):
        return
    body = {"items": [{"content": json.dumps(summary)}]}
    for bank in memory_banks(workflow):
        try:
            memory_post(f"{bank}/memories", body)
        except Exception as error:  # a memory failure never blocks or changes a decision
            ctx.log(f"warning: retain to memory bank {bank} failed: {type(error).__name__}")


def _next_number(run: str) -> int:
    _requests[run] += 1
    return _requests[run]


def judge(kind: str, data: dict, ctx: Context, run: str) -> dict:
    """Ask Pepper one small judgment and return its result object."""
    payload = {"decision": kind, "tier": "fast", "instruction": decision_text(kind), "data": data}
    request_id = f"{run}-{kind}-{_next_number(run)}"
    envelope = answer_json(ask(os.environ["WORK_LOOP_PEPPER_MODEL"], caller(request_id) + json.dumps(payload)))
    _journal[run].append({"judgment": kind, "envelope": envelope})
    ctx.log(json.dumps({"pepper": envelope})[:2000])
    if envelope.get("status") != "ok":
        raise RuntimeError(
            f"Pepper {kind} answered status {envelope.get('status')!r}: {envelope.get('reason', '')}"
        )
    return envelope.get("result", {})


def clerk(request: str, ctx: Context, run: str) -> dict:
    """Send one plain-words request to the Vikunja clerk; raise unless its status is ok; return the envelope."""
    reply = answer_json(ask(CLERK, caller(f"{run}-clerk-{_next_number(run)}") + request))
    _journal[run].append({"request": request, "reply": reply})
    ctx.log(json.dumps({"request": request, "reply": reply})[:2000])
    if reply.get("status") != "ok":
        raise RuntimeError(f"Vikunja clerk answered status {reply.get('status')!r} for: {request[:200]}")
    return reply


def audit_record(ctx: Context, run: str) -> str:
    reply = clerk(
        f"Return the text of the latest comment starting 'work-loop audit:' on Vikunja task {SETTINGS['audit_task']}. "
        "Return each as an item with exactly these fields: text.",
        ctx,
        run,
    )
    items = reply.get("items", [])
    return items[0].get("text", "") if items else ""


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def openhands_tasks(ctx: Context, run: str) -> list[dict]:
    reply = clerk(
        f"List open tasks in project {SETTINGS['openhands_project']} labelled openhands. "
        "Return each as an item with exactly these fields: id, dispatched_at (the UTC time on the last "
        "'dispatched-by: work-loop' line of its description, or empty), result_at (the UTC time of its latest "
        "comment starting 'openhands:done' or 'openhands:failed', or empty).",
        ctx,
        run,
    )
    return reply.get("items", [])


def is_running(task: dict) -> bool:
    """Running means the work loop dispatched the task and no OpenHands result came after that dispatch."""
    dispatched = task.get("dispatched_at") or ""
    result = task.get("result_at") or ""
    return bool(dispatched) and (not result or result < dispatched)


def run_workflow(workflow: str, ctx: Context, event: dict, steps) -> dict:
    """Recall memory, run the workflow's steps, then retain every judgment and clerk request."""
    run = f"{workflow}-{ctx.workflow_run_id}"
    memory = recall(workflow, ctx)
    try:
        return steps(ctx, run, memory, event)
    finally:
        retain(workflow, ctx, {"run": run, "journal": _journal.pop(run, [])})
        _requests.pop(run, None)


def intake_tasks(event: dict, ctx: Context, run: str) -> list[dict]:
    task_id = (event.get("task") or {}).get("id") or event.get("id")
    fields = "Return each as an item with exactly these fields: id, title, description, project_id, latest_comment."
    if task_id:
        request = f"Return Vikunja task {task_id}. {fields}"
    else:
        request = f"List open tasks created or changed in the last 20 minutes. {fields}"
    return clerk(request, ctx, run).get("items", [])


def intake_steps(ctx: Context, run: str, memory: dict, event: dict) -> dict:
    gate = judge(
        "start_or_halt", {"step": "intake", "audit_record": audit_record(ctx, run), "running": 0}, ctx, run
    )
    if not gate.get("start"):
        ctx.log("intake closed")
        return {"intake": "closed"}
    tasks = [task for task in intake_tasks(event, ctx, run) if not (task.get("latest_comment") or "").startswith("intake:")]
    candidates: dict = {}
    for task in tasks:
        project = task.get("project_id")
        if project not in candidates:
            candidates[project] = clerk(
                f"List the open tasks in project {project} with id and title, newest 50. "
                "Return each as an item with exactly these fields: id, title.",
                ctx,
                run,
            ).get("items", [])
    for task in tasks:
        task_id, project = str(task["id"]), task.get("project_id")
        fields = {"id": task_id, "title": task.get("title"), "description": task.get("description")}
        task_class = judge("classify", fields, ctx, run).get("class")
        others = [candidate for candidate in candidates[project] if str(candidate.get("id")) != task_id]
        duplicate = judge("dedupe", {**fields, "candidates": others}, ctx, run).get("duplicate_of")
        duplicate = None if duplicate is None else str(duplicate)
        estimate = judge("estimate", fields, ctx, run)
        effort = estimate.get("effort")
        ready = estimate.get("openhands_ready") is True and task_class not in ("client-or-work", "other")
        label = " and the label openhands-ready" if ready else ""
        note = f", duplicate of task {duplicate}" if duplicate else ""
        clerk(
            f"Update Vikunja task {task_id}: add the label effort:{effort}{label}, "
            f"and comment 'intake: {task_class}, effort {effort}{note}'.",
            ctx,
            run,
        )
        if duplicate:
            clerk(f"Relate Vikunja task {task_id} to task {duplicate} as a duplicate.", ctx, run)
    return {"tasks": [str(task["id"]) for task in tasks]}


def dispatch_steps(ctx: Context, run: str, memory: dict, event: dict) -> dict:
    running = [task for task in openhands_tasks(ctx, run) if is_running(task)]
    gate = judge(
        "start_or_halt",
        {"step": "dispatch", "audit_record": audit_record(ctx, run), "running": len(running)},
        ctx,
        run,
    )
    slots = int(gate.get("slots") or 0)
    if not gate.get("start") or slots <= 0:
        ctx.log("dispatch: no slots")
        return {"dispatched": []}
    candidates = clerk(
        "List open tasks labelled openhands-ready. Return each as an item with exactly these fields: id, title, "
        "description, priority, labels, created.",
        ctx,
        run,
    ).get("items", [])
    picked = judge("pick_next", {"slots": slots, "candidates": candidates, "memory": memory}, ctx, run)
    known = {str(task.get("id")) for task in candidates}
    picked_ids = [str(task_id) for task_id in picked.get("task_ids", [])]
    chosen = list(dict.fromkeys(task_id for task_id in picked_ids if task_id in known))[:slots]
    stamp = utc_now()
    for task_id in chosen:
        clerk(
            f"Update Vikunja task {task_id}: move it to project {SETTINGS['openhands_project']}, add the label "
            "openhands, remove the label openhands-ready, and append the line "
            f"'dispatched-by: work-loop {stamp}' to the end of its description.",
            ctx,
            run,
        )
    return {"dispatched": chosen}


def github_json(path: str) -> dict:
    """GET one public GitHub API path without credentials and return its parsed JSON."""
    request = urllib.request.Request(
        GITHUB_API + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "hatchet-work-loop"},
    )
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)


def review_outcome(owner: str, repo: str, number: str) -> str | None:
    """Return pass, fail, or None when the pull request has no PR Agent review check yet."""
    pull = github_json(f"{owner}/{repo}/pulls/{number}")
    runs = github_json(
        f"{owner}/{repo}/commits/{pull['head']['sha']}/check-runs?check_name=PR%20Agent%20-%20Review"
    ).get("check_runs", [])
    if not runs:
        return None
    latest = max(runs, key=lambda check: check.get("id", 0))
    conclusion = latest.get("conclusion")
    if conclusion in ("success", "neutral"):
        return "pass"
    if conclusion == "failure":
        return "fail"
    return None


def count_outcomes(pulls: list[tuple[str, str, str]], ctx: Context) -> tuple[int, int]:
    passed = reviewed = 0
    for owner, repo, number in pulls:
        try:
            outcome = review_outcome(owner, repo, number)
        except Exception as error:  # a GitHub error for one pull request counts as not reviewed
            ctx.log(f"warning: review check for {owner}/{repo} pull {number} failed: {type(error).__name__}")
            continue
        if outcome is None:
            continue
        reviewed += 1
        if outcome == "pass":
            passed += 1
    return passed, reviewed


def audit_steps(ctx: Context, run: str, memory: dict, event: dict) -> dict:
    done = clerk(
        "List the latest 10 comments starting 'openhands:done' on tasks in project "
        f"{SETTINGS['openhands_project']}, newest first. Return each as an item with exactly these fields: "
        "task_id, text.",
        ctx,
        run,
    ).get("items", [])
    pulls = [match.groups() for item in done for match in PR_URL.finditer(item.get("text") or "")]
    passed, reviewed = count_outcomes(pulls, ctx)
    throughput = judge(
        "throughput",
        {"passed": passed, "reviewed": reviewed, "current": audit_record(ctx, run), "memory": memory},
        ctx,
        run,
    )
    ready = clerk(
        "List open tasks labelled openhands-ready. Return each as an item with exactly these fields: id, created.",
        ctx,
        run,
    ).get("items", [])
    stale_data = {"now": utc_now(), "running_or_dispatched": openhands_tasks(ctx, run), "ready": ready}
    stale = [str(task_id) for task_id in judge("stale", stale_data, ctx, run).get("stale", [])]
    intake = "open" if throughput.get("intake_open") else "closed"
    stale_text = ", ".join(str(task_id) for task_id in stale) or "none"
    clerk(
        f"Comment on Vikunja task {SETTINGS['audit_task']}: work-loop audit: limit {throughput.get('limit')}; "
        f"intake {intake}; passed {passed} of {reviewed} reviewed; stale {stale_text}.",
        ctx,
        run,
    )
    for task_id in stale:
        clerk(f"Comment on Vikunja task {task_id}: work-loop audit: stale, what blocks this?", ctx, run)
    return {"limit": throughput.get("limit"), "intake": intake, "passed": passed, "reviewed": reviewed, "stale": stale}


def single_flight(name: str) -> ConcurrencyExpression:
    # One run per workflow at a time; a trigger that finds one running is dropped.
    return ConcurrencyExpression(
        expression=f"'{name}'", max_runs=1, limit_strategy=ConcurrencyLimitStrategy.CANCEL_NEWEST
    )


def workflow_task(name: str, crons: list[str], events: list[str]):
    return hatchet.task(
        name=f"work-loop-{name}",
        on_crons=crons,
        on_events=events,
        input_validator=EmptyModel,
        concurrency=single_flight(f"work-loop-{name}"),
        execution_timeout=timedelta(minutes=45),
        retries=0,
    )


@workflow_task("intake", ["7-59/10 * * * *"], ["vikunja:task.created", "vikunja:task.updated"])
def intake(input: EmptyModel, ctx: Context) -> dict:
    return run_workflow("intake", ctx, input.model_dump(), intake_steps)


@workflow_task("dispatch", ["3-59/10 * * * *"], [])
def dispatch(input: EmptyModel, ctx: Context) -> dict:
    return run_workflow("dispatch", ctx, input.model_dump(), dispatch_steps)


@workflow_task("audit", ["11 */2 * * *"], [])
def audit(input: EmptyModel, ctx: Context) -> dict:
    return run_workflow("audit", ctx, input.model_dump(), audit_steps)


def main() -> None:
    worker = hatchet.worker("work-loop-worker", workflows=[intake, dispatch, audit], slots=3)
    worker.start()


if __name__ == "__main__":
    main()
