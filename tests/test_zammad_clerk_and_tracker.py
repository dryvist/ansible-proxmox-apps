"""Zammad clerk token and tracker agent contracts, moved out of the boundaries test."""

from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template


ROOT = Path(__file__).resolve().parents[1]


def _yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _defaults(role: str) -> dict:
    values = {}
    for path in sorted((ROOT / "roles" / role / "defaults" / "main").glob("*.yml")):
        values.update(_yaml(path) or {})
    return values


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