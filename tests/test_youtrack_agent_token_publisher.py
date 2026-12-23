"""The YouTrack agent-token publisher is gated, uses the collection role and hides tokens."""

from app_agent_helpers import ROOT, _render, _task, _task_tree, _yaml


def _values_for_key(value, name):
    if isinstance(value, dict):
        for key, nested in value.items():
            if key == name:
                yield nested
            yield from _values_for_key(nested, name)
    elif isinstance(value, list):
        for nested in value:
            yield from _values_for_key(nested, name)


def test_youtrack_agent_token_publisher_is_gated_and_uses_the_collection_contract():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    assert defaults["youtrack_agent_token_publish_openbao"] is False
    play = _yaml("playbooks/site/04e-youtrack.yml")[0]
    assert play["vars"]["youtrack_agent_token_publish_openbao"] is True
    assert defaults["youtrack_agent_write_login"] == "svc-ai"
    assert defaults["youtrack_agent_write_token_name"] == "agent-tier-youtrack-write"
    assert defaults["youtrack_agent_write_token_remint"] is False
    first = defaults["youtrack_agent_accounts"][0]
    legacy_values = {
        "youtrack_agent_write_login": defaults["youtrack_agent_write_login"],
        "youtrack_agent_write_token_name": defaults["youtrack_agent_write_token_name"],
        "youtrack_agent_write_token_remint": defaults["youtrack_agent_write_token_remint"],
        "youtrack_agent_write_openbao_mount": defaults["youtrack_agent_write_openbao_mount"],
        "youtrack_agent_write_openbao_path": defaults["youtrack_agent_write_openbao_path"],
        "youtrack_agent_write_openbao_field": defaults["youtrack_agent_write_openbao_field"],
    }
    assert {
        key: _render(value, legacy_values) if isinstance(value, str) else value for key, value in first.items()
    } == {
        "login": "svc-ai",
        "full_name": "AI agents",
        "roles": [{"role": "Agent Writer"}],
        "ensure_user": True,
        "exclusive": True,
        "token_name": "agent-tier-youtrack-write",
        "token_remint": False,
        "openbao_mount": "agent-tier",
        "openbao_path": "youtrack-write",
        "openbao_field": "YOUTRACK_AGENT_WRITE_TOKEN",
    }

    main = _yaml("roles/youtrack/tasks/main.yml")
    entry = _task(main, "Publish the YouTrack agent token to OpenBao")
    assert entry["when"] == "youtrack_agent_token_publish_openbao | bool"
    assert entry["ansible.builtin.include_tasks"]["apply"]["no_log"] is True
    assert entry["no_log"] is True

    publisher_tasks = _yaml("roles/youtrack/tasks/publish_agent_token.yml")
    publish_loop = _task(publisher_tasks, "Publish each YouTrack agent account token")
    assert publish_loop["ansible.builtin.include_tasks"]["file"] == "publish_agent_token_one.yml"
    assert publish_loop["loop"] == "{{ youtrack_agent_accounts }}"
    assert publish_loop["loop_control"]["loop_var"] == "youtrack_agent_account"

    tasks = _yaml("roles/youtrack/tasks/publish_agent_token_one.yml")
    mint = _task(tasks, "Ensure the named YouTrack token exists for its service user")
    assert mint["ansible.builtin.include_role"]["name"] == "jpe_ansible.youtrack.service_tokens"
    assert mint["vars"]["youtrack_url"] == "{{ youtrack_hub_base_url }}"
    assert mint["vars"]["youtrack_api_key"] == "{{ youtrack_hub_admin_token }}"
    assert mint["vars"]["service_tokens_declared"] == [
        {"login": "{{ youtrack_agent_account.login }}", "name": "{{ youtrack_agent_account.token_name }}"}
    ]
    assert "youtrack_agent_account.token_remint | bool" in mint["vars"]["service_tokens_remint"]
    assert mint["no_log"] is True
    assert mint["ansible.builtin.include_role"]["apply"]["no_log"] is True

    openbao_assert = _task(publisher_tasks, "Require OpenBao write credentials for YouTrack publication")
    assert "youtrack_openbao_addr | length > 0" in openbao_assert["ansible.builtin.assert"]["that"]
    assert "youtrack_openbao_token | length > 0" in openbao_assert["ansible.builtin.assert"]["that"]
    assert openbao_assert["no_log"] is True

    token_publish = _task(tasks, "Publish a newly minted YouTrack token through the shared OpenBao publisher")
    token_publish_vars = token_publish["vars"]
    assert token_publish["ansible.builtin.include_tasks"]["file"].endswith("/zammad/tasks/publish_mcp.yml")
    assert token_publish_vars["zammad_token_openbao_mount"] == "{{ youtrack_agent_account.openbao_mount }}"
    assert token_publish_vars["zammad_token_openbao_path"] == "{{ youtrack_agent_account.openbao_path }}"
    assert token_publish_vars["zammad_token_openbao_key"] == "{{ youtrack_agent_account.openbao_field }}"
    assert token_publish_vars["zammad_publish_url"] is False
    assert token_publish_vars["zammad_publish_token"] == (
        "{{ service_tokens_minted[youtrack_agent_account.token_name] }}"
    )
    assert token_publish["when"] == (
        "youtrack_agent_account.token_name in (service_tokens_minted | default({}, true))"
    )
    assert token_publish["no_log"] is True
    assert token_publish["ansible.builtin.include_tasks"]["apply"]["no_log"] is True

    minted = {"agent-tier-youtrack-write": "fixture-token"}
    condition = "{{ " + token_publish["when"] + " }}"
    account = {"token_name": "agent-tier-youtrack-write"}

    assert _render(
        condition,
        {"youtrack_agent_account": account, "service_tokens_minted": minted},
    )
    assert not _render(
        condition,
        {"youtrack_agent_account": account, "service_tokens_minted": {}},
    )


def test_youtrack_existing_token_leaf_requires_remint_only_when_empty():
    tasks = _yaml("roles/youtrack/tasks/publish_agent_token_one.yml")
    requirement = _task(tasks, "Require an existing YouTrack token value or a newly minted token")
    expression = "{{ " + requirement["ansible.builtin.assert"]["that"][0] + " }}"
    variables = {
        "youtrack_agent_account": {
            "token_name": "agent-tier-youtrack-write",
            "openbao_field": "YOUTRACK_AGENT_WRITE_TOKEN",
        },
        "service_tokens_minted": {},
        "youtrack_agent_openbao_read": {
            "json": {"data": {"data": {"YOUTRACK_AGENT_WRITE_TOKEN": "present"}}}
        },
    }
    assert _render(expression, variables)
    variables["youtrack_agent_openbao_read"] = {"json": {"data": {"data": {}}}}
    assert not _render(expression, variables)
    fail_msg = requirement["ansible.builtin.assert"]["fail_msg"]
    assert "token_remint=true" in fail_msg
    assert "youtrack_agent_accounts" in fail_msg
    assert requirement["no_log"] is True


def test_youtrack_agent_clerk_account_has_explicit_identity_defaults():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    assert defaults["youtrack_agent_clerk_roles"] == []
    assert defaults["youtrack_agent_clerk_token_remint"] is False
    assert defaults["youtrack_validate_certs"] is True

    clerk = defaults["youtrack_agent_accounts"][1]
    assert _render(clerk["login"], {"youtrack_agent_write_login": "svc-ai"}) == "svc-ai-youtrack-clerk"
    assert clerk["full_name"] == "YouTrack clerk"
    assert clerk["roles"] == "{{ youtrack_agent_clerk_roles }}"
    assert clerk["ensure_user"] is True
    assert clerk["token_name"] == "youtrack-clerk"
    assert clerk["token_remint"] == "{{ youtrack_agent_clerk_token_remint }}"


def test_youtrack_agent_clerk_account_uses_the_live_token_leaf():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    clerk = defaults["youtrack_agent_accounts"][1]
    assert clerk["openbao_mount"] == "int"
    assert clerk["openbao_path"] == "youtrack/youtrack-clerk/rw"
    assert clerk["openbao_field"] == "YOUTRACK_YOUTRACK_CLERK_RW_API_TOKEN"


def test_youtrack_eval_account_has_only_eval_and_test_project_roles():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    eval_account = defaults["youtrack_agent_accounts"][2]

    assert _render(eval_account["login"], {"youtrack_agent_write_login": "svc-ai"}) == (
        "svc-ai-youtrack-eval"
    )
    assert eval_account["full_name"] == "YouTrack eval"
    assert eval_account["ensure_user"] is True
    assert eval_account["token_name"] == "youtrack-eval"
    assert eval_account["roles"] == [
        {"role": "Agent Writer", "project": "EVAL"},
        {"role": "Agent Writer", "project": "TEST"},
    ]
    assert eval_account["token_remint"] == "{{ youtrack_agent_eval_token_remint }}"
    assert eval_account["openbao_mount"] == "int"
    assert eval_account["openbao_path"] == "youtrack/youtrack-eval/rw"
    assert eval_account["openbao_field"] == "YOUTRACK_YOUTRACK_EVAL_RW_API_TOKEN"


def test_youtrack_agent_clerk_and_eval_remint_defaults_stay_disabled():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    remint_variables = (
        "youtrack_agent_write_token_remint",
        "youtrack_agent_clerk_token_remint",
        "youtrack_agent_eval_token_remint",
    )
    assert all(defaults[name] is False for name in remint_variables)

    for playbook in (ROOT / "playbooks").rglob("*.yml"):
        document = _yaml(playbook.relative_to(ROOT).as_posix())
        for name in remint_variables:
            values = list(_values_for_key(document, name))
            assert all(
                value is not True
                and not (isinstance(value, str) and value.strip().lower() == "true")
                for value in values
            ), f"{name} must not be enabled in {playbook.relative_to(ROOT)}"


def test_youtrack_users_are_validated_and_created_before_token_minting():
    tasks = _yaml("roles/youtrack/tasks/publish_agent_token.yml")
    account_roles = _task(tasks, "Require Hub roles for each YouTrack account marked for creation")
    role_condition = "{{ " + account_roles["ansible.builtin.assert"]["that"][0] + " }}"
    assert not _render(role_condition, {"youtrack_agent_account": {"roles": []}})
    assert _render(role_condition, {"youtrack_agent_account": {"roles": [{}]}})
    assert "youtrack_agent_clerk_roles" in account_roles["ansible.builtin.assert"]["fail_msg"]
    assert account_roles.get("no_log") is not True

    ensure_users = _task(tasks, "Ensure Hub users for YouTrack agent accounts marked for creation")
    assert ensure_users["ansible.builtin.include_role"]["name"] == "jpe_ansible.youtrack.service_users"
    assert ensure_users["vars"]["youtrack_url"] == "{{ youtrack_hub_base_url }}"
    assert ensure_users["vars"]["youtrack_api_key"] == "{{ youtrack_hub_admin_token }}"
    assert ensure_users["vars"]["service_users_declared"] == [
        {
            "login": "{{ youtrack_agent_account.login }}",
            "full_name": "{{ youtrack_agent_account.full_name }}",
            "roles": "{{ youtrack_agent_account.roles }}",
            "exclusive": "{{ youtrack_agent_account.exclusive | default(false) | bool }}",
            "teams": "{{ youtrack_agent_account.teams | default([]) }}",
        }
    ]
    assert ensure_users["when"] == "youtrack_agent_account.ensure_user | default(false) | bool"
    assert ensure_users["no_log"] is True
    assert ensure_users["ansible.builtin.include_role"]["apply"]["no_log"] is True

    names = [task["name"] for task in tasks]
    assert names.index(account_roles["name"]) < names.index(ensure_users["name"])
    assert names.index(ensure_users["name"]) < names.index("Publish each YouTrack agent account token")


def test_youtrack_admin_api_token_uses_admin_names_and_requires_a_value():
    main = _yaml("roles/youtrack/tasks/main.yml")
    set_admin_token = _task(main, "Set the YouTrack-scoped admin API token from the minted value or OpenBao leaf")
    expression = set_admin_token["ansible.builtin.set_fact"]["youtrack_admin_api_token"]
    assert ".get(youtrack_admin_api_token_name)" in expression
    assert ".get(youtrack_admin_api_openbao_field, '')" in expression
    assert "youtrack_agent_write_token_name" not in expression
    assert "youtrack_agent_write_openbao_field" not in expression

    admin_token_block = _task(main, "Publish the YouTrack-scoped admin API token")["block"]
    set_index = admin_token_block.index(set_admin_token)
    require_admin_token = admin_token_block[set_index + 1]
    assert require_admin_token["name"] == "Stop when the YouTrack-scoped admin API token is empty"
    assert require_admin_token["ansible.builtin.assert"]["that"] == [
        "youtrack_admin_api_token | length > 0"
    ]
    assert require_admin_token["no_log"] is True


def test_youtrack_publisher_writes_only_the_tier_leaf_and_hides_tokens():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    assert defaults["youtrack_agent_write_openbao_mount"] == "agent-tier"
    assert defaults["youtrack_agent_write_openbao_path"] == "youtrack-write"
    assert defaults["youtrack_agent_write_openbao_field"] == "YOUTRACK_AGENT_WRITE_TOKEN"
    # The router derives the endpoint, so no address is stored anywhere.
    assert not [key for key in defaults if key.startswith("youtrack_mcp_")]

    task_files = [
        _yaml("roles/youtrack/tasks/publish_agent_token.yml"),
        _yaml("roles/youtrack/tasks/publish_agent_token_one.yml"),
    ]
    assert all("MCP_URL" not in str(tasks) for tasks in task_files)

    for tasks in task_files:
        for task in _task_tree(tasks):
            serialized = str(task)
            if any(
                secret in serialized
                for secret in (
                    "youtrack_hub_admin_token",
                    "service_tokens_minted",
                    "youtrack_openbao_token",
                    "zammad_publish_token",
                )
            ):
                assert task.get("no_log") is True, task.get("name")


def test_agent_accounts_are_ensured_after_projects_with_the_youtrack_api_credential():
    main = _yaml("roles/youtrack/tasks/main.yml")
    names = [task.get("name") for task in main]
    # Project-scoped roles need the projects, and the YouTrack-scoped admin credential, to exist first.
    assert names.index("Publish the YouTrack agent token to OpenBao") > names.index(
        "Ensure the declared YouTrack projects exist"
    )
    assert names.index("Publish the YouTrack agent token to OpenBao") > names.index(
        "Use the Hub token for YouTrack API calls when scoped publication is disabled"
    )
    users = _task(
        _yaml("roles/youtrack/tasks/publish_agent_token.yml"),
        "Ensure Hub users for YouTrack agent accounts marked for creation",
    )
    assert users["vars"]["service_users_youtrack_api_key"] == "{{ youtrack_admin_api_token }}"
