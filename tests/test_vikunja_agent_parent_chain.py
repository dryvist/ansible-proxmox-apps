"""Static regression checks for the Vikunja app-agent parent-chain guard."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CHAIN_PATH = ROOT / "roles/vikunja/tasks/agent_assert_parent_chain.yml"
STEP_PATH = ROOT / "roles/vikunja/tasks/agent_assert_parent_step.yml"


def test_parent_chain_walk_is_single_bounded_expression_with_existing_guards():
    text = CHAIN_PATH.read_text(encoding="utf-8")
    tasks = yaml.safe_load(text)

    assert "agent_assert_parent_step.yml" not in text
    assert not STEP_PATH.exists()
    assert all("ansible.builtin.include_tasks" not in task for task in tasks)

    scan_task = next(
        task for task in tasks
        if task.get("name") == "Walk the allowlisted project's parent chain once"
    )
    scan = scan_task["ansible.builtin.set_fact"]["vikunja_agent_parent_chain_scan"]
    assert "namespace(" in scan
    assert "range(1, (vikunja_agent_project_catalog | length) + 1)" in scan
    assert "if scan.parent_id != 0" in scan
    assert "vikunja_agent_project_by_id" in scan
    assert "scan.ids" in scan
    assert "scan.missing" in scan
    assert "scan.repeated" in scan
    assert "vikunja_agent_parent_chain_ids" in text

    assertions = [task["ansible.builtin.assert"] for task in tasks if "ansible.builtin.assert" in task]
    assert len(assertions) == 3
    assert all(assertion.get("quiet") is True for assertion in assertions)

    chain_message = (
        "Vikunja app-agent {{ vikunja_agent_tier.id }} project "
        "{{ vikunja_agent_allowed_project.title }} has an unresolved or cyclic parent chain."
    )
    allowlist_message = (
        "Vikunja app-agent {{ vikunja_agent_tier.id }} project "
        "{{ vikunja_agent_allowed_project.title }} has a parent chain outside its allowlist."
    )
    assert sum(assertion.get("fail_msg") == chain_message for assertion in assertions) == 2
    allowlist_assertion = next(
        assertion for assertion in assertions if assertion.get("fail_msg") == allowlist_message
    )
    assert "vikunja_agent_parent_chain_ids" in str(allowlist_assertion.get("that", []))
    assert "vikunja_agent_allowed_project_ids" in str(allowlist_assertion.get("that", []))
