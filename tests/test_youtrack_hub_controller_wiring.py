"""Static contracts for the localhost YouTrack play and secret pre-fetch."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SITE_PLAYBOOK = ROOT / "playbooks/site/04e-youtrack.yml"
PREFETCH_PLAYBOOK = ROOT / "playbooks/site/00-resource-domain-secrets-prefetch.yml"
SCOPE_PLAYBOOK = ROOT / "playbooks/site/00a-secrets-scope-detect.yml"


def _yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _play(plays, name):
    return next(play for play in plays if play.get("name") == name)


def test_youtrack_settings_run_on_localhost_with_controller_apps_secrets():
    play = _play(_yaml(SITE_PLAYBOOK), "Configure YouTrack Hub settings")

    assert play["hosts"] == "localhost"
    assert play["connection"] == "local"
    assert play["become"] is False
    assert play["gather_facts"] is False
    assert {"never", "youtrack"}.issubset(play["tags"])
    assert "projects" not in play["tags"]
    assert "hostvars['localhost'].openbao_secrets_by_domain['apps']" in play[
        "vars"
    ]["bao_apps_secrets"]
    assert "bao_apps_secrets.youtrack_hub_admin_token" in play["vars"][
        "youtrack_hub_admin_token"
    ]
    assert play["vars"]["youtrack_agent_hub_roles"] == [
        {
            "name": "Agent Writer",
            "copy_from": "Contributor",
            "deny": [
                "JetBrains.YouTrack.DELETE_ISSUE",
                "JetBrains.YouTrack.DELETE_COMMENT",
                "JetBrains.YouTrack.DELETE_ATTACHMENT_ISSUE",
            ],
        }
    ]
    assert play["vars"]["youtrack_agent_clerk_roles"] == [{"role": "Agent Writer"}]
    assert play["vars"]["youtrack_admin_api_token_publish_openbao"] is True
    assert play["vars"]["youtrack_agent_token_publish_openbao"] is True
    assert play["vars"]["youtrack_closure_log_enabled"] is True
    assert not (ROOT / "inventory/group_vars/youtrack_group.yml").exists()

    converge = play["tasks"][0]
    assert "block" in converge and "rescue" in converge
    assert any(
        task.get("ansible.builtin.include_role", {}).get("name") == "youtrack"
        for task in converge["block"]
    )


def test_youtrack_scope_selects_localhost_and_apps_in_the_existing_prefetch():
    scope = _play(
        _yaml(SCOPE_PLAYBOOK),
        "Detect whether this run selects the YouTrack localhost consumer",
    )
    assert scope["hosts"] == "localhost"
    assert "always" in scope["tags"]
    scope_expression = scope["tasks"][0]["ansible.builtin.set_fact"][
        "openbao_secrets_youtrack_in_scope"
    ]
    assert "ansible_run_tags" in scope_expression
    assert "youtrack" in scope_expression
    assert "projects" not in scope_expression and "'all'" not in scope_expression

    prefetch = _play(
        _yaml(PREFETCH_PLAYBOOK), "Pre-fetch resource-domain secrets from OpenBao"
    )
    assert "openbao_secrets_youtrack_in_scope" in prefetch["hosts"]

    block = prefetch["tasks"][0]["block"]
    preserve_map = next(
        task
        for task in block
        if task.get("name") == "Preserve the declared OpenBao consumer map"
    )
    assert "openbao_secrets_domain_groups" in preserve_map["ansible.builtin.set_fact"][
        "openbao_secrets_domain_groups_source"
    ]

    role_task = next(
        task
        for task in block
        if task.get("name") == "Fetch each resource-domain's KV subtree via its own AppRole"
    )
    role_vars = role_task["vars"]
    assert role_task["ansible.builtin.include_role"]["name"] == (
        "dryvist.homelab.openbao_secrets"
    )
    assert "openbao_secrets_domain_groups_source" in role_vars[
        "openbao_secrets_domain_groups"
    ]
    assert "'apps': []" in role_vars["openbao_secrets_domain_groups"]


def test_state_bundle_changes_touch_only_the_agent_projects():
    play = _play(_yaml(SITE_PLAYBOOK), "Configure YouTrack Hub settings")
    agent_projects = {"EVAL", "TEST"}
    bundle_names = {b["name"] for b in play["vars"]["youtrack_state_bundles_declared"]}

    for field in play["vars"].get("youtrack_custom_fields_reset", []):
        assert set(field.get("detach_from", [])) <= agent_projects
        assert not field.get("projects") and not field.get("project_overrides")
    for field in play["vars"]["youtrack_custom_fields_declared"]:
        assert set(field.get("projects", [])) <= agent_projects
        # The field keeps the built-in default bundle, so projects without an override keep theirs.
        assert field["bundle"] == "States"
        overrides = {o["project"]: o["bundle"] for o in field.get("project_overrides", [])}
        assert set(overrides) == set(field.get("projects", []))
        assert set(overrides.values()) <= bundle_names

    tasks = _yaml(ROOT / "roles/youtrack/tasks/main.yml")
    roles = [
        (t["ansible.builtin.include_role"]["name"], t["vars"].get("custom_fields_declared", ""))
        for t in tasks
        if t.get("ansible.builtin.include_role", {}).get("name", "").startswith("jpe_ansible.youtrack.")
    ]
    order = [name for name, _ in roles]
    assert order.index("jpe_ansible.youtrack.bundles") < order.index("jpe_ansible.youtrack.custom_fields")
    fields = [value for name, value in roles if name == "jpe_ansible.youtrack.custom_fields"]
    assert fields == [
        "{{ youtrack_custom_fields_reset }}",
        "{{ youtrack_custom_fields_declared }}",
    ]


def test_only_the_agent_projects_are_declared_and_both_track_time():
    # The acceptance suite logs work items on EVAL; the role changes time tracking only on declared projects.
    play = _play(_yaml(SITE_PLAYBOOK), "Configure YouTrack Hub settings")
    projects = {p["short_name"]: p for p in play["vars"]["youtrack_projects_declared"]}

    assert set(projects) == {"EVAL", "TEST"}
    assert all(p.get("time_tracking") is True for p in projects.values())
