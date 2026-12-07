"""Hatchet worker for the Vikunja-to-OpenHands work loop.

Three workflows: intake, dispatch and audit. A workflow decides nothing. Each
run sends Pepper, the homelab work authority, one instruction and applies the
clerk requests in Pepper's answer through the Vikunja clerk, word for word.
Pepper and the clerk are agents on the LLM router.
"""

import json
import os
import urllib.request
from datetime import timedelta
from pathlib import Path

from hatchet_sdk import ConcurrencyExpression, ConcurrencyLimitStrategy, Context, EmptyModel, Hatchet

CLERK = "agent-vikunja-clerk"
HERE = Path(__file__).resolve().parent
SETTINGS = {
    "openhands_project": os.environ.get("WORK_LOOP_OPENHANDS_PROJECT", ""),
    "repo_allowlist": os.environ.get("WORK_LOOP_REPO_ALLOWLIST", ""),
    "audit_task": os.environ.get("WORK_LOOP_AUDIT_TASK", ""),
    "max_runs": os.environ.get("WORK_LOOP_MAX_RUNS", "6"),
}

hatchet = Hatchet()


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


def instruction(workflow: str) -> str:
    text = (HERE / "instructions" / f"{workflow}.md").read_text(encoding="utf-8")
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
    """Write the run summary to each memory bank after the clerk requests are applied."""
    if not os.environ.get("WORK_LOOP_HINDSIGHT_URL"):
        return
    body = {"items": [{"content": json.dumps(summary)}]}
    for bank in memory_banks(workflow):
        try:
            memory_post(f"{bank}/memories", body)
        except Exception as error:  # a memory failure never blocks or changes a decision
            ctx.log(f"warning: retain to memory bank {bank} failed: {type(error).__name__}")


def decide_and_apply(workflow: str, ctx: Context, event: dict) -> dict:
    """Ask Pepper, then send each clerk request in its answer to the clerk."""
    run = f"{workflow}-{ctx.workflow_run_id}"
    payload = {
        "decision": workflow,
        "instruction": instruction(workflow),
        "event": event,
        "memory": recall(workflow, ctx),
    }
    envelope = answer_json(ask(os.environ["WORK_LOOP_PEPPER_MODEL"], caller(run) + json.dumps(payload)))
    ctx.log(json.dumps({"pepper": envelope})[:4000])
    if envelope.get("status") != "ok":
        raise RuntimeError(f"Pepper answered status {envelope.get('status')!r}: {envelope.get('reason', '')}")
    decision = envelope.get("result", {})
    applied = []
    for index, request in enumerate(decision.get("clerk_requests", [])):
        reply = answer_json(ask(CLERK, caller(f"{run}-{index}") + request))
        applied.append({"request": request, "status": reply.get("status"), "outcome": reply.get("outcome")})
        ctx.log(json.dumps(applied[-1])[:2000])
    retain(
        workflow,
        ctx,
        {
            "run": run,
            "decision": envelope.get("decision"),
            "reason": envelope.get("reason"),
            "clerk_requests": applied,
        },
    )
    refused = [item for item in applied if item["status"] != "ok"]
    if refused:
        raise RuntimeError(f"{len(refused)} of {len(applied)} clerk requests did not return ok")
    return {"decision": decision, "applied": applied}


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
    return decide_and_apply("intake", ctx, input.model_dump())


@workflow_task("dispatch", ["3-59/10 * * * *"], [])
def dispatch(input: EmptyModel, ctx: Context) -> dict:
    return decide_and_apply("dispatch", ctx, input.model_dump())


@workflow_task("audit", ["11 */2 * * *"], [])
def audit(input: EmptyModel, ctx: Context) -> dict:
    return decide_and_apply("audit", ctx, input.model_dump())


def main() -> None:
    worker = hatchet.worker("work-loop-worker", workflows=[intake, dispatch, audit], slots=3)
    worker.start()


if __name__ == "__main__":
    main()
