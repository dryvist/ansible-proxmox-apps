"""Structural checks for the agent-sandbox job source change composition."""

from pathlib import Path

from jinja2.nativetypes import NativeEnvironment
import yaml


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles/agent_sandbox"


def test_job_source_changes_combine_dispatcher_list():
    tasks = yaml.safe_load((ROLE / "tasks/main/job_execution.yml").read_text())
    combine_task = next(
        task for task in tasks
        if task.get("name", "").strip() == "Combine job source changes"
    )
    expression = combine_task["ansible.builtin.set_fact"][
        "agent_sandbox_job_source_changes"
    ]["dispatcher"]
    dispatcher_vars = yaml.safe_load(
        (ROLE / "vars/job_execution_dispatcher.yml").read_text()
    )

    dispatcher_changes = NativeEnvironment().from_string(expression).render(
        _agent_sandbox_job_dispatcher=dispatcher_vars
    )

    expected_changes = dispatcher_vars[
        "agent_sandbox_job_dispatcher_source_changes"
    ]["dispatcher"]
    assert isinstance(dispatcher_changes, list)
    assert dispatcher_changes == expected_changes
    assert dispatcher_changes
    assert all(
        isinstance(change, dict) and {"before", "after"} <= change.keys()
        for change in dispatcher_changes
    )
