"""App-agent tokens use bounded scopes and shared idempotent publication."""

import re

from app_agent_helpers import _render, _task, _vikunja_defaults, _yaml


_MISSING = object()


def _token_include_runs(include_task, user, clerk_password=_MISSING, only_users=()):
    clerk_user = {"username": "svc-mcp-clerk"}
    if clerk_password is not _MISSING:
        clerk_user["password"] = clerk_password
    return _render(
        "{{ " + include_task["when"] + " }}",
        {
            "vikunja_mcp_user": user,
            "vikunja_service_users": [clerk_user],
            "vikunja_mcp_token_only_users": list(only_users),
        },
    )


def test_vikunja_interactive_and_agent_tokens_publish_to_separate_leaves():
    defaults = _vikunja_defaults()
    tasks = _yaml("roles/vikunja/tasks/mcp_token_one.yml")
    static = _task(tasks, "Resolve the static OpenBao fields for {{ vikunja_mcp_user.username }}")
    static_fields = static["ansible.builtin.set_fact"]["vikunja_mcp_token_static_fields"]
    shared = defaults["vikunja_mcp_token_users"][0]
    base_variables = {
        "vikunja_url_openbao_key": "VIKUNJA_MCP_URL",
        "vikunja_mcp_url": "https://vikunja.example.invalid/api/v1",
        "vikunja_token_openbao_mount": "secret",
        "vikunja_token_openbao_path": "ai/mcp/vikunja",
        "vikunja_mcp_token_mount": "secret",
        "vikunja_mcp_token_path": "ai/mcp/vikunja",
    }
    shared_fields = _render(static_fields, {**base_variables, "vikunja_mcp_user": shared})
    assert shared_fields == {"VIKUNJA_MCP_URL": "https://vikunja.example.invalid/api/v1"}

    tiers = {tier["id"]: tier for tier in defaults["vikunja_agent_tiers"]}
    read_tier = dict(tiers["vikunja-read"])
    read_tier["project_allowlist"] = defaults["vikunja_agent_read_allowlist"]
    read_fields = _render(
        static_fields,
        {
            **base_variables,
            "vikunja_mcp_user": read_tier,
            "vikunja_mcp_token_mount": "agent-tier",
            "vikunja_mcp_token_path": "vikunja-read",
        },
    )
    assert read_fields == {
        "VIKUNJA_AGENT_READ_ALLOWLIST": _render("{{ vikunja_mcp_user.project_allowlist | to_json }}", {
            "vikunja_mcp_user": read_tier
        })
    }

    publish = next(task for task in tasks if str(task.get("name", "")).startswith("Publish the token to OpenBao"))
    assert "{{ vikunja_mcp_token_mount }}" in publish["ansible.builtin.uri"]["url"]
    assert "vikunja_mcp_token_static_fields" in publish["ansible.builtin.uri"]["body"]["data"]
    assert "vikunja_mcp_token_static_fields" in publish["when"]
    token_loop = _task(
        _yaml("roles/vikunja/tasks/mcp_tokens.yml"),
        "Mint and publish MCP and app-agent tokens per identity",
    )
    assert " ".join(token_loop["loop"].split()) == (
        "{{ vikunja_mcp_token_users + vikunja_clerk_token_users + vikunja_openhands_token_users + vikunja_agent_tiers "
        "+ vikunja_agent_roles_active }}"
    )


def test_vikunja_clerk_tokens_skip_when_service_password_is_empty():
    defaults = _vikunja_defaults()
    token_loop = _task(
        _yaml("roles/vikunja/tasks/mcp_tokens.yml"),
        "Mint and publish MCP and app-agent tokens per identity",
    )

    for password in (_MISSING, ""):
        for user in defaults["vikunja_clerk_token_users"]:
            assert _token_include_runs(token_loop, user, password) in (False, "False")


def test_vikunja_clerk_tokens_run_when_service_password_is_set():
    defaults = _vikunja_defaults()
    token_loop = _task(
        _yaml("roles/vikunja/tasks/mcp_tokens.yml"),
        "Mint and publish MCP and app-agent tokens per identity",
    )

    for user in defaults["vikunja_clerk_token_users"]:
        assert _token_include_runs(token_loop, user, "fixture-password") in (True, "True")


def test_vikunja_other_token_users_run_when_clerk_password_is_empty():
    defaults = _vikunja_defaults()
    token_loop = _task(
        _yaml("roles/vikunja/tasks/mcp_tokens.yml"),
        "Mint and publish MCP and app-agent tokens per identity",
    )
    other_users = (
        defaults["vikunja_mcp_token_users"]
        + defaults["vikunja_openhands_token_users"]
        + defaults["vikunja_agent_tiers"]
    )

    for user in other_users:
        assert _token_include_runs(token_loop, user, "") in (True, "True")


def test_vikunja_token_selector_empty_runs_all_and_named_runs_only_those():
    defaults = _vikunja_defaults()
    token_loop = _task(
        _yaml("roles/vikunja/tasks/mcp_tokens.yml"),
        "Mint and publish MCP and app-agent tokens per identity",
    )
    every_user = (
        defaults["vikunja_mcp_token_users"]
        + defaults["vikunja_clerk_token_users"]
        + defaults["vikunja_openhands_token_users"]
        + defaults["vikunja_agent_tiers"]
    )
    assert defaults["vikunja_mcp_token_only_users"] == []

    for user in every_user:
        assert _token_include_runs(token_loop, user, "fixture-password") in (True, "True")
        expected = user["username"] == "svc-mcp-clerk"
        ran = _token_include_runs(token_loop, user, "fixture-password", ["svc-mcp-clerk"])
        assert ran in ((True, "True") if expected else (False, "False"))


def _decide(matching, stale, current, publish=True, fields=("token",)):
    decide = _task(
        _yaml("roles/vikunja/tasks/mcp_token_one.yml"),
        "Decide whether a token with exactly its scopes exists for {{ vikunja_mcp_user.username }}",
    )
    variables = {
        "vikunja_mcp_token_matching_existing": matching,
        "vikunja_mcp_token_stale_ids": stale,
        "vikunja_token_publish_openbao": publish,
        "vikunja_mcp_token_fields": list(fields),
        "vikunja_bao_current": {"json": {"data": {"data": current}}},
    }
    variables["_current"] = _render(decide["vars"]["_current"], variables)
    variables["_published"] = _render(decide["vars"]["_published"], variables)
    facts = decide["ansible.builtin.set_fact"]
    return (bool(_render(facts["vikunja_mcp_token_exists"], variables)),
            _render(facts["vikunja_mcp_token_delete_ids"], variables))


def test_vikunja_token_whose_key_never_reached_openbao_is_replaced():
    token = [{"id": 7, "title": "openhands-trigger"}]
    assert _decide(token, [], {"token": "kept"}) == (True, [])
    assert _decide(token, [], {}) == (False, [7])
    assert _decide(token, [], {"token": ""}) == (False, [7])
    assert _decide(token, [], {}, publish=False) == (True, [])
    assert _decide(token, [7], {"token": "kept"}) == (False, [7])
    assert _decide([], [], {}) == (False, [])
    assert _decide(token, [], {"url": "u"}, fields=("",)) == (True, [])


def test_vikunja_token_scope_validation_runs_without_publication():
    defaults = _vikunja_defaults()
    main = _yaml("roles/vikunja/tasks/main.yml")
    token_include = _task(main, "Validate MCP API token scopes and publish when enabled")
    assert token_include["when"] == ["not ansible_check_mode"]

    token_flow = _yaml("roles/vikunja/tasks/mcp_tokens.yml")
    per_identity = _task(token_flow, "Mint and publish MCP and app-agent tokens per identity")
    non_clerk_user = defaults["vikunja_mcp_token_users"][0]
    assert _token_include_runs(per_identity, non_clerk_user, "") in (True, "True")
    assert "vikunja_token_publish_openbao | bool" in _task(
        token_flow, "Assert OpenBao write credentials are present"
    )["when"]

    identity_tasks = _yaml("roles/vikunja/tasks/mcp_token_one.yml")
    for name in (
        "Log in to Vikunja as {{ vikunja_mcp_user.username }}",
        "List existing API tokens for {{ vikunja_mcp_user.username }}",
        "Compare existing token scopes for {{ vikunja_mcp_user.username }}",
    ):
        task = _task(identity_tasks, name)
        assert "when" not in task
        assert "vikunja_token_publish_openbao" not in str(task)

    for name in (
        "Delete same-title Vikunja tokens with unauthorized scopes for {{ vikunja_mcp_user.username }}",
        "Mint API token for {{ vikunja_mcp_user.username }}",
        "Read current OpenBao secret at {{ vikunja_mcp_token_path }}",
        "Publish the token to OpenBao for {{ vikunja_mcp_user.username }}",
    ):
        assert "vikunja_token_publish_openbao | bool" in str(_task(identity_tasks, name)["when"])


def test_vikunja_clerk_scope_adds_but_never_deletes():
    permissions = _vikunja_defaults()["vikunja_clerk_task_permissions"]
    assert not any("delete" in actions for actions in permissions.values())


def test_vikunja_write_tier_token_keeps_every_action_but_delete():
    defaults = _vikunja_defaults()
    write_row = next(row for row in defaults["vikunja_agent_tiers"] if row["id"] == "vikunja-write")
    assert write_row["permissions"] == "{{ vikunja_agent_write_permissions }}"
    rw = {
        "tasks": ["read_all", "read_one", "create", "update", "delete", "delete_bulk"],
        "tasks_comments": ["create", "read_all", "delete"],
        "tasks_assignees": ["delete"],
    }
    permissions = _render(defaults["vikunja_agent_write_permissions"], {"vikunja_rw_permissions": rw})
    assert permissions == {
        "tasks": ["read_all", "read_one", "create", "update"],
        "tasks_comments": ["create", "read_all"],
    }
    assert _render(defaults["vikunja_agent_write_permissions"], {}) == {}


def test_vikunja_token_set_facts_never_read_a_key_they_set():
    # set_fact renders every key before it sets any: a sibling reference is
    # undefined for the first identity and the previous identity's value after.
    for task in _yaml("roles/vikunja/tasks/mcp_token_one.yml"):
        facts = task.get("ansible.builtin.set_fact") or {}
        for key, expression in facts.items():
            siblings = [other for other in facts if other != key and re.search(rf"\b{other}\b", str(expression))]
            assert not siblings, f"{task['name']}: {key} reads {siblings}"


def test_inventory_enables_the_vikunja_and_zammad_agent_token_publishers():
    assert _yaml("inventory/group_vars/vikunja_group.yml")["vikunja_token_publish_openbao"] is True
    zammad = _yaml("inventory/group_vars/zammad_group.yml")
    assert zammad["zammad_agent_token_publish_openbao"] is True
    assert "zammad_token_publish_openbao" not in zammad


def test_zammad_agent_token_gate_covers_only_the_agent_tier_publish():
    defaults = _yaml("roles/zammad/defaults/main/02-smtp-signing-health.yml")
    assert defaults["zammad_token_publish_openbao"] is False
    assert defaults["zammad_agent_token_publish_openbao"] == "{{ zammad_token_publish_openbao }}"
    bots = _yaml("roles/zammad/defaults/main/03-service-bots.yml")
    static_bots = bots["zammad_service_bots_before_agent_write"] + bots["zammad_service_bots_after_agent_write"]
    gates = {bot["name"]: bot["publish"]["enabled"] for bot in static_bots if "publish" in bot}
    assert gates == {
        "hermes": "{{ zammad_token_publish_openbao }}",
        "splunk": "{{ zammad_token_publish_openbao }}",
    }
    overrides = bots["zammad_service_bot_overrides"]
    assert overrides["write"]["publish_enabled"] == "{{ zammad_agent_token_publish_openbao }}"
    assert overrides["clerk"]["publish_enabled"] == "{{ zammad_clerk_token_publish_openbao }}"
    # Each registry caller's leaf is an agent-tier publish too.
    caller_bots = _yaml("roles/zammad/defaults/main/04-caller-bots.yml")
    assert "'enabled': zammad_agent_token_publish_openbao" in caller_bots["zammad_caller_bots"]
    assert _task(_yaml("roles/zammad/tasks/main.yml"), "Publish each Zammad bot connection to OpenBao")["when"] == (
        "zammad_bot.publish.enabled | bool"
    )


def test_vikunja_token_tasks_run_after_user_creation_and_before_share_reconciles():
    tasks = _yaml("roles/vikunja/tasks/main.yml")

    def position(name):
        return tasks.index(_task(tasks, name))

    tokens = position("Validate MCP API token scopes and publish when enabled")
    assert position("Create Vikunja service users (idempotent — skipped if already present)") < tokens
    assert position("Create Vikunja app-agent users (idempotent — skipped if already present)") < tokens
    assert tokens < position("Note MCP token minting is deferred")
    assert tokens < position("Reconcile app-agent Vikunja project access")
    assert tokens < position("Grant the operator access to the automation-owned projects")
