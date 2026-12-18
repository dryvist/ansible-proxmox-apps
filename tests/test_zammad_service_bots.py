"""Every Zammad service bot comes from one list, and a registry caller is one more row.

The bootstrap's user, group and token fragments run against in-memory Zammad
models with the role's own bot rows (fixture emails and tokens). A caller row
in the shape zammad_caller_bots renders (tests/template_render/verify/
agent_app_logins.yml) adds exactly its user and token and changes nothing else.
"""

from __future__ import annotations

import json
import shutil
import subprocess

import pytest

from app_agent_helpers import ROOT, _render, _yaml
import yaml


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


def _zammad_defaults() -> dict:
    values = {}
    for path in sorted((ROOT / "roles" / "zammad" / "defaults" / "main").glob("*.yml")):
        values.update(yaml.safe_load(path.read_text(encoding="utf-8")) or {})
    return values


def _resolve(value, variables: dict, _depth: int = 0):
    """Fully resolve nested template variables into their final value, leaving
    env-lookup templates as-is (the test environment carries no real secrets)."""
    if _depth > 10:
        raise AssertionError("variable resolution did not converge")
    if isinstance(value, dict):
        return {key: _resolve(child, variables, _depth + 1) for key, child in value.items()}
    if isinstance(value, list):
        return [_resolve(child, variables, _depth + 1) for child in value]
    if not isinstance(value, str) or "{{" not in value or "lookup('env'" in value:
        return value
    return _resolve(_render(value, variables), variables, _depth + 1)


def _service_bots(defaults: dict):
    variables = dict(defaults)
    variables["tofu_data"] = {"domain": "test.example"}
    variables["agent_callers_app_logins"] = _FIXTURE_LOGINS
    variables["zammad_agent_tier_secret_values"] = {"zammad_agent_write_api_token": "fixture-agent-write"}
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

FRAGMENTS = ROOT / "roles/zammad/files/zammad_bootstrap"
MODELS = ROOT / "tests/fixtures/zammad_service_bot_models.rb"
GROUPS = ["Incidents", "Homelab Infrastructure", "AI/LLM Serving", "Hermes Agent", "Media", "Security IDS", "Acceptance"]
GROUP_LISTS = {
    "{{ zammad_groups }}": GROUPS,
    "{{ zammad_agent_write_groups }}": ["Incidents"],
    "{{ zammad_clerk_groups }}": ["Incidents", "Acceptance"],
}
WRITE = ["change", "create", "read"]
# A fixture caller name, so nothing can be keyed on a real caller's name.
CALLER = {
    "name": "zammad-scout",
    "email": "svc-zammad-scout@example.test",
    "firstname": "Zammad",
    "lastname": "Scout",
    "token": "fixture-secret-zammad-scout",
    "permissions": ["ticket.agent"],
    "access": {"groups": GROUPS, "rights": ["create", "change", "read"]},
    "publish": {"enabled": True, "mount": "agent-tier", "path": "zammad-scout", "key": "ZAMMAD_AGENT_SCOUT_TOKEN"},
}
def _role_bots() -> list[dict]:
    """The role's static rows and registry-backed service bots with fixture values."""
    defaults = _yaml("roles/zammad/defaults/main/03-service-bots.yml")
    before = defaults["zammad_service_bots_before_agent_write"]
    after = defaults["zammad_service_bots_after_agent_write"]
    bots = []

    def resolve_static_rows(rows):
        for row in rows:
            bot = {key: value for key, value in row.items() if key != "publish"}
            bot["email"] = f"{row['name']}@example.test"
            bot["token"] = f"fixture-secret-{row['name']}"
            if "access" in row:
                bot["access"] = {"groups": GROUP_LISTS[row["access"]["groups"]], "rights": row["access"]["rights"]}
            bots.append(bot)

    resolve_static_rows(before)
    bots.append(
        {
            "name": "agent-write",
            "email": "svc-agent-write@example.test",
            "firstname": "Service",
            "lastname": "Agent Write",
            "token": "fixture-secret-agent-write",
            "permissions": ["ticket.agent"],
            "access": {"groups": GROUP_LISTS["{{ zammad_agent_write_groups }}"], "rights": WRITE},
        }
    )
    resolve_static_rows(after)
    bots.append(
        {
            "name": "zammad-clerk",
            "email": "svc-zammad-clerk@example.test",
            "firstname": "Zammad",
            "lastname": "Clerk",
            "token": "fixture-secret-zammad-clerk",
            "permissions": ["ticket.agent"],
            "access": {"groups": GROUP_LISTS["{{ zammad_clerk_groups }}"], "rights": WRITE},
        }
    )
    return bots


def _run(tmp_path, bots: list[dict]) -> dict:
    ruby = shutil.which("ruby")
    if ruby is None:
        pytest.skip("ruby is not available in this environment")
    env_fragment = (FRAGMENTS / "00-env-and-settings.rb").read_text(encoding="utf-8")
    users_fragment = (FRAGMENTS / "10-admin-and-users.rb").read_text(encoding="utf-8")
    slices = [
        env_fragment[env_fragment.index("# One row per token-only service bot") : env_fragment.index("smtp_host")],
        users_fragment[users_fragment.index("# --- Dedicated AI service accounts") :],
        (FRAGMENTS / "20-groups-and-tokens.rb").read_text(encoding="utf-8"),
    ]
    (tmp_path / "slices.json").write_text(json.dumps(slices), encoding="utf-8")
    result = subprocess.run(
        [ruby, str(MODELS), str(tmp_path / "slices.json"), str(tmp_path / "state.json")],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
        env={
            "PATH": "/usr/bin:/bin:/usr/local/bin",
            "FIXTURE_GROUPS": json.dumps(GROUPS),
            "ZAMMAD_ORGANIZATION": "dryvist",
            "ZAMMAD_HERMES_ORGANIZATION": "Hermes",
            "ZAMMAD_SERVICE_BOTS": json.dumps(bots),
        },
    )
    assert result.returncode == 0, result.stderr
    assert "fixture-secret" not in result.stdout
    return json.loads((tmp_path / "state.json").read_text(encoding="utf-8"))


def test_existing_bots_keep_their_users_access_and_tokens(tmp_path):
    state = _run(tmp_path, _role_bots())
    users = {user["email"].split("@")[0]: user for user in state["users"]}
    users["agent-write"] = users["svc-agent-write"]
    users["zammad-clerk"] = users["svc-zammad-clerk"]
    tokens = {token["name"]: token for token in state["tokens"]}
    full = {group: ["full"] for group in GROUPS}

    assert set(tokens) == {"hermes", "ai", "splunk", "ntfy", "cribl", "agent-write", "zammad-triage", "zammad-clerk"}
    for name in ("hermes", "splunk", "ntfy", "cribl"):
        assert users[name]["roles"] == ["Agent", "Customer"]
    for name in ("ai", "agent-write", "zammad-triage", "zammad-clerk"):
        assert users[name]["roles"] == ["Agent"]
    for name in ("admin", "hermes", "ai", "splunk", "ntfy", "cribl"):
        assert users[name]["access"] == full
    assert users["agent-write"]["access"] == {"Incidents": WRITE}
    assert users["zammad-triage"]["access"] == {group: ["read"] for group in GROUPS}
    assert users["zammad-clerk"]["access"] == {"Acceptance": WRITE, "Incidents": WRITE}
    assert (users["hermes"]["org"], users["ai"]["org"], users["admin"]["org"]) == ("Hermes", "dryvist", "dryvist")
    assert users["agent-write"]["name"] == ["Service", "Agent Write"]
    assert users["zammad-triage"]["name"] == ["Zammad", "Triage"]

    for name, token in tokens.items():
        owner = {"agent-write": "svc-agent-write", "zammad-clerk": "svc-zammad-clerk"}.get(name, name)
        assert token["owner"] == f"{owner}@example.test"
        assert token["token"] == f"fixture-secret-{name}"
        assert token["persistent"] is True
        scopes = ["ticket.agent", "knowledge_base.editor"] if name in ("hermes", "ai") else ["ticket.agent"]
        assert token["prefs"] == {"permission": scopes}
    assert state["agent_role_permissions"] == ["knowledge_base.editor", "ticket.agent"]


def test_a_caller_row_adds_only_its_own_user_and_token(tmp_path):
    (tmp_path / "without").mkdir()
    (tmp_path / "with").mkdir()
    without = _run(tmp_path / "without", _role_bots())
    with_caller = _run(tmp_path / "with", _role_bots() + [CALLER])

    added_users = [user for user in with_caller["users"] if user not in without["users"]]
    added_tokens = [token for token in with_caller["tokens"] if token not in without["tokens"]]
    assert len(with_caller["users"]) == len(without["users"]) + 1
    assert len(with_caller["tokens"]) == len(without["tokens"]) + 1
    assert added_users == [
        {
            "email": "svc-zammad-scout@example.test",
            "login": "svc-zammad-scout@example.test",
            "name": ["Zammad", "Scout"],
            "roles": ["Agent"],
            "active": True,
            "org": None,
            "access": {group: WRITE for group in sorted(GROUPS)},
        }
    ]
    assert added_tokens == [
        {
            "name": "zammad-scout",
            "owner": "svc-zammad-scout@example.test",
            "prefs": {"permission": ["ticket.agent"]},
            "token": "fixture-secret-zammad-scout",
            "persistent": True,
        }
    ]


@pytest.mark.parametrize(
    "bots",
    [
        [],
        [{k: v for k, v in CALLER.items() if k != "token"}],
        [CALLER | {"access": {"groups": GROUPS}}],
        [CALLER, CALLER],
    ],
    ids=["empty", "no-token", "access-without-rights", "duplicate-name"],
)
def test_a_malformed_bot_list_fails_before_anything_is_written(tmp_path, bots):
    ruby = shutil.which("ruby")
    if ruby is None:
        pytest.skip("ruby is not available in this environment")
    with pytest.raises(AssertionError):
        _run(tmp_path, bots)
    assert not (tmp_path / "state.json").exists()