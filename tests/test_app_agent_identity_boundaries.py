"""Contracts for exact app-agent access and credential handling."""

import re
from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template


ROOT = Path(__file__).resolve().parents[1]
VARIABLE = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*(?:token|password)[A-Za-z0-9_]*\b", re.I)


def _yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _yaml_documents(path: Path):
    return list(yaml.safe_load_all(path.read_text(encoding="utf-8")))


def _defaults(role: str) -> dict:
    values = {}
    for path in sorted((ROOT / "roles" / role / "defaults" / "main").glob("*.yml")):
        values.update(_yaml(path) or {})
    return values


def _task_tree(tasks):
    for task in tasks or []:
        if not isinstance(task, dict):
            continue
        yield task
        for branch in ("block", "rescue", "always"):
            yield from _task_tree(task.get(branch, []))


def _task_values(value):
    if isinstance(value, dict):
        return " ".join(_task_values(child) for child in value.values())
    if isinstance(value, list):
        return " ".join(_task_values(child) for child in value)
    return str(value) if isinstance(value, str) else ""


def _render(value, variables: dict):
    templar = Templar(loader=DataLoader())
    templar.available_variables = variables
    return templar.template(trust_as_template(value))


def _resolve(value, variables: dict, _depth: int = 0):
    """Fully resolve nested template variables (each level may be a `>-`
    scalar whose result is itself a template string) into the final value.

    env-lookup templates (`{{ lookup('env', ...) }}`) are left as-is: the
    test environment does not carry the real secret values, and the tests
    contract on the template itself, so they are not resolved away."""
    if _depth > 10:
        raise AssertionError("variable resolution did not converge")
    if isinstance(value, dict):
        return {key: _resolve(child, variables, _depth + 1) for key, child in value.items()}
    if isinstance(value, list):
        return [_resolve(child, variables, _depth + 1) for child in value]
    if not isinstance(value, str) or "{{" not in value or "lookup('env'" in value:
        return value
    return _resolve(_render(value, variables), variables, _depth + 1)


# Registry logins as the template-render verify suite shapes them: agent-write
# is a generated-credential caller, clerk a minted one; both stay in zammad_bots.
_FIXTURE_LOGINS = [
    {"app": "zammad", "agent": "write", "caller": False, "tier": "zammad-write",
     "credential": "generated", "login_path": "", "secret_field": "zammad_agent_write_api_token",
     "token_field": "ZAMMAD_AGENT_WRITE_TOKEN"},
    {"app": "zammad", "agent": "clerk", "caller": False, "tier": "zammad-clerk",
     "credential": "minted", "login_path": "", "secret_field": "", "token_field": "ZAMMAD_CLERK_TOKEN"},
]

# Bot names the registry contributes, in the order zammad_service_bots expects
# them: agent-write before the triage bot, zammad-clerk last.
_REGISTRY_BOT_ORDER = ("agent-write", "zammad-clerk")


def _service_bots(defaults: dict):
    variables = dict(defaults)
    variables["tofu_data"] = {"domain": "test.example"}
    variables["agent_callers_app_logins"] = _FIXTURE_LOGINS
    variables["zammad_agent_tier_secret_values"] = {"zammad_agent_write_api_token": "fixture-agent-write"}
    # The defaults concatenate templated sub-lists in one expression; the
    # templar renders each lazily, so resolve every level to its final value
    # first and combine them here, mirroring the defaults' intent.
    variables["zammad_agent_tier_logins"] = _resolve(variables["zammad_agent_tier_logins"], variables)
    registry = _resolve(variables["zammad_registry_service_bots"], variables)
    variables["zammad_registry_service_bots"] = registry
    variables["zammad_caller_bots"] = _resolve(variables["zammad_caller_bots"], variables)
    rows = []
    for name in _REGISTRY_BOT_ORDER:
        rows.extend(row for row in registry if row["name"] == name)
    variables["zammad_service_bots"] = (
        variables["zammad_service_bots_before_agent_write"]
        + [row for row in rows if row["name"] == "agent-write"]
        + variables["zammad_service_bots_after_agent_write"]
        + [row for row in rows if row["name"] == "zammad-clerk"]
    )
    return _resolve(defaults["zammad_bots"], variables)


def test_vikunja_tiers_single_source_identity_access_and_publication():
    defaults = _defaults("vikunja")
    tiers = defaults["vikunja_agent_tiers"]
    assert {tier["id"] for tier in tiers} == {"vikunja-read", "vikunja-write", "vikunja-clerk"}
    assert {tier["username"] for tier in tiers} == {"svc-agent-ro", "svc-agent-rw", "svc-agent-clerk"}
    assert all(tier["password_field"].startswith("vikunja_agent_") for tier in tiers)
    assert all(tier["token_tier"] in {"read-only", "read-write"} for tier in tiers)
    assert all(tier["openbao_mount"] == "agent-tier" for tier in tiers)
    assert all(tier["openbao_path"] == tier["id"] for tier in tiers)
    assert all(tier["share_permission"] in {0, 1} for tier in tiers)
    assert all(tier["project_allowlist"] for tier in tiers)
    assert all(tier["token_field"] != "VIKUNJA_MCP_TOKEN_RW" for tier in tiers)
    assert len({tier["token_field"] for tier in tiers}) == len(tiers)

    reconcile = (ROOT / "roles/vikunja/tasks/agent_tier_reconcile.yml").read_text()
    assert "agent_revoke_direct_share.yml" in reconcile
    assert "agent_assert_parent_chain.yml" in reconcile
    assert "parent_project_id" in reconcile
    assert "api/v1/teams" in reconcile
    assert "api/v1/projects?page=" in reconcile
    assert "no_log: true" in reconcile
    assert "vikunja_agent_tier.project_allowlist" in reconcile

    access = _yaml(ROOT / "roles/vikunja/tasks/operator_access_project.yml")
    assert not any(task.get("ansible.builtin.uri", {}).get("method") == "DELETE" for task in access)


def test_vikunja_shared_leaf_publishes_only_interactive_url_and_tokens():
    defaults = _defaults("vikunja")
    assert defaults["vikunja_token_openbao_path"] == "ai/mcp/vikunja"
    publisher = (ROOT / "roles/vikunja/tasks/mcp_token_one.yml").read_text()
    assert "vikunja_mcp_token_mount" in publisher
    assert "vikunja_mcp_user.openbao_mount" in publisher
    assert "vikunja_mcp_token_static_fields" in publisher
    assert "vikunja_mcp_user.project_allowlist" in publisher
    assert "vikunja_agent_read_allowlist" not in publisher
    token_loop = next(
        task for task in _yaml(ROOT / "roles/vikunja/tasks/mcp_tokens.yml")
        if task.get("name") == "Mint and publish MCP and app-agent tokens per identity"
    )
    assert set(token_loop["loop"].split()) >= {
        "vikunja_mcp_token_users",
        "vikunja_clerk_token_users",
        "vikunja_openhands_token_users",
        "vikunja_agent_tiers",
    }


def test_zammad_agent_write_defaults_and_exact_access_are_single_sourced():
    defaults = _defaults("zammad")
    assert defaults["zammad_agent_write_groups"] == ["{{ zammad_groups[0] }}"]
    bots = _service_bots(defaults)
    agent_write = next(row for row in bots if row["name"] == "agent-write")
    bootstrap = (ROOT / "roles/zammad/files/zammad_bootstrap/20-groups-and-tokens.rb").read_text()
    # Every scoped bot's user is excluded from the broad incident-group grant;
    # each carries exactly the access its registry row declares.
    assert "scoped_bots = service_bots.select { |bot| bot['access'] }" in bootstrap
    assert "scoped_user_ids = scoped_bots.map { |bot| bot_users.fetch(bot['name']).id }" in bootstrap
    assert "reject { |u| scoped_user_ids.include?(u.id) }" in bootstrap
    assert "user.group_names_access_map = access" in bootstrap
    assert agent_write["access"]["rights"] == defaults["zammad_service_bot_group_rights"]
    assert agent_write["publish"]["mount"] == "agent-tier"
    assert agent_write["publish"]["key"] == "ZAMMAD_AGENT_WRITE_TOKEN"
    verification = _yaml(ROOT / "roles/zammad/tasks/verify_agent_write_rights.yml")
    assert all(task.get("no_log") is True for task in verification)
    assert any(task.get("ansible.builtin.assert") for task in verification)


def test_zammad_clerk_token_publishes_to_private_tier_leaf():
    defaults = _defaults("zammad")
    # _resolve() fully resolves every template level to its final value, so the
    # gate and token carry the values the defaults declare, not the templates.
    bots = _service_bots(defaults)
    clerk_row = next(row for row in bots if row["name"] == "zammad-clerk")
    assert clerk_row["publish"]["enabled"] == defaults["zammad_clerk_token_publish_openbao"]
    assert clerk_row["publish"]["mount"] == "agent-tier"
    assert clerk_row["publish"]["path"] == "zammad-clerk"
    assert clerk_row["publish"]["key"] == "ZAMMAD_CLERK_TOKEN"
    assert clerk_row["token"] == defaults["zammad_clerk_api_token"]
    assert defaults["zammad_clerk_token_publish_openbao"] is False
    # The shared publisher block hides the bearer value it writes.
    publisher_block = (ROOT / "roles/zammad/tasks/publish_bot_block.yml").read_text()
    assert "no_log: true" in publisher_block


def test_tier_readbacks_cover_effective_permission_and_admin_refusal():
    reconcile = _yaml(ROOT / "roles/vikunja/tasks/agent_tier_reconcile.yml")
    reads = [t for t in reconcile if "{{ vikunja_mcp_url }}/projects/{{ item }}" in str(t.get("ansible.builtin.uri", ""))]
    assert reads and reads[0].get("no_log") is True
    checks = [t for t in reconcile if "attribute='x_max_permission'" in str(t.get("ansible.builtin.assert", ""))]
    assert checks and "vikunja_agent_tier.share_permission" in str(checks[0])

    verify = _yaml(ROOT / "roles/zammad/tasks/verify_agent_write_rights.yml")
    probe = [t for t in verify if "zammad_agent_write_api_token" in str(t.get("ansible.builtin.uri", ""))]
    assert probe and set(probe[0]["loop"]) == {"settings", "channels_email"}
    assert any("zammad_agent_write_admin_probe" in str(t.get("ansible.builtin.assert", "")) for t in verify)


def test_every_token_or_password_variable_in_app_tasks_is_no_log():
    task_root = ROOT / "roles"
    offenders = []
    for role in ("vikunja", "zammad"):
        for path in sorted((task_root / role / "tasks").rglob("*.yml")):
            task_index = 0
            for document in _yaml_documents(path):
                for task in _task_tree(document):
                    task_index += 1
                    task_values = " ".join(
                        _task_values(value)
                        for key, value in task.items()
                        if key not in {"name", "tags"}
                    )
                    if VARIABLE.search(task_values) and task.get("no_log") is not True:
                        offenders.append(
                            f"{path.relative_to(ROOT)} task {task_index}: {task.get('name', '')}"
                        )
    assert not offenders, "token/password-bearing tasks need no_log: true: " + "; ".join(offenders)


def test_zammad_tracker_agents_get_their_own_users_tokens_and_exact_group_access():
    defaults = _defaults("zammad")
    defaults["tofu_data"] = {"domain": "test.example"}
    bots = _service_bots(defaults)
    assert defaults["zammad_clerk_groups"] == ["{{ zammad_groups[0] }}", "Acceptance"]
    assert "Acceptance" in defaults["zammad_groups"]
    assert "Acceptance" not in defaults["zammad_agent_write_groups"]
    assert defaults["zammad_triage_api_token"] == "{{ lookup('env', 'ZAMMAD_TRIAGE_API_TOKEN') }}"
    assert defaults["zammad_clerk_api_token"] == "{{ lookup('env', 'ZAMMAD_CLERK_API_TOKEN') }}"
    # One registry row per tracker agent: own user (email/name), own token and
    # exactly the groups its row declares — no shared or hardcoded identities.
    users = (ROOT / "roles/zammad/files/zammad_bootstrap/10-admin-and-users.rb").read_text()
    assert "bot_users = service_bots.to_h do |bot|" in users
    assert "u = User.create!(login: email, firstname: bot['firstname'], lastname: bot['lastname']," in users
    triage_row = next(row for row in bots if row["name"] == "zammad-triage")
    clerk_row = next(row for row in bots if row["name"] == "zammad-clerk")
    # _resolve() fully resolves every template level, so the bot rows carry the
    # final values the defaults declare, not the template strings.
    assert triage_row["email"] == defaults["zammad_triage_email"].replace(
        "{{ tofu_data.domain }}", "test.example"
    )
    assert triage_row["token"] == defaults["zammad_triage_api_token"]
    assert triage_row["permissions"] == ["ticket.agent"]
    assert triage_row["access"]["groups"] == defaults["zammad_groups"]
    assert triage_row["access"]["rights"] == ["read"]
    assert clerk_row["email"] == defaults["zammad_clerk_email"].replace(
        "{{ tofu_data.domain }}", "test.example"
    )
    assert clerk_row["token"] == defaults["zammad_clerk_api_token"]
    assert clerk_row["access"]["groups"] == [defaults["zammad_groups"][0], "Acceptance"]
    assert clerk_row["access"]["rights"] == ["create", "change", "read"]
    bootstrap = (ROOT / "roles/zammad/files/zammad_bootstrap/20-groups-and-tokens.rb").read_text()
    assert "access = bot['access']['groups'].to_h do |group_name|" in bootstrap
    assert "[Group.find_by!(name: group_name).name, bot['access']['rights']]" in bootstrap
    assert (
        "service_tokens = service_bots.map do |bot|\n"
        "  [bot['name'], bot_users.fetch(bot['name']), bot['token'], { 'permission' => bot['permissions'] }]\n"
        "end" in bootstrap
    )
