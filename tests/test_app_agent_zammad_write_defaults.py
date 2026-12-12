"""Zammad service-bot defaults contract, moved out of the boundaries test."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def _yaml(relative_path: str, _depth: int = 0):
    tasks = yaml.safe_load((ROOT / relative_path).read_text(encoding="utf-8"))
    if _depth < 10 and isinstance(tasks, list):
        tasks = _resolve_imports(tasks, relative_path, _depth)
    return tasks


def _resolve_imports(tasks, relative_path: str, depth: int):
    i = 0
    while i < len(tasks):
        task = tasks[i]
        if "ansible.builtin.import_tasks" in task:
            imported = task.pop("ansible.builtin.import_tasks")
            parent = (ROOT / relative_path).parent
            tasks[i] = _yaml(str(parent / imported), depth + 1)
            i += 1
            continue
        for branch in ("block", "rescue", "always"):
            if branch in task:
                task[branch] = _resolve_imports(task[branch], relative_path, depth)
        i += 1
    return tasks


def _defaults(role: str) -> dict:
    values = {}
    for path in sorted((ROOT / "roles" / role / "defaults" / "main").glob("*.yml")):
        values.update(yaml.safe_load(path.read_text(encoding="utf-8")) or {})
    return values


def test_zammad_agent_write_defaults_and_exact_access_are_single_sourced():
    defaults = _defaults("zammad")
    assert defaults["zammad_agent_write_groups"] == ["{{ zammad_groups[0] }}"]
    override = defaults["zammad_service_bot_overrides"]["write"]
    assert override["groups"] == "{{ zammad_agent_write_groups }}"
    assert defaults["zammad_service_bot_group_rights"] == ["create", "change", "read"]
    assert override["publish_enabled"] == "{{ zammad_agent_token_publish_openbao }}"
    bootstrap = (ROOT / "roles/zammad/files/zammad_bootstrap/20-groups-and-tokens.rb")
    bootstrap = bootstrap.read_text()
    assert "scoped_bots = service_bots.select { |bot| bot['access'] }" in bootstrap
    assert "reject { |u| scoped_user_ids.include?(u.id) }" in bootstrap
    assert "user.group_names_access_map = access" in bootstrap
    verification = _yaml("roles/zammad/tasks/verify_agent_write_rights.yml")
    assert all(task.get("no_log") is True for task in verification)
    assert any(task.get("ansible.builtin.assert") for task in verification)
