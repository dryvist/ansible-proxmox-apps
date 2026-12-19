"""Static contract checks for YouTrack Hub API reconciliation."""

from copy import deepcopy
from pathlib import Path

import yaml
from jinja2.nativetypes import NativeEnvironment


ROOT = Path(__file__).resolve().parents[1]
TASKS_DIR = ROOT / "roles/youtrack/tasks"
DEFAULTS = yaml.safe_load(
    (ROOT / "roles/youtrack/defaults/main.yml").read_text(encoding="utf-8")
)
ENV = NativeEnvironment()
ENV.filters["combine"] = lambda first, second: {**first, **second}
ENV.filters["bool"] = lambda value: value if isinstance(value, bool) else str(value).lower() in ("true", "yes", "1")


def _tasks():
    for path in sorted(TASKS_DIR.glob("*.yml")):
        tasks = yaml.safe_load(path.read_text(encoding="utf-8")) or []
        for task in tasks:
            yield task


def _task(name):
    return next(task for task in _tasks() if task.get("name") == name)


def _render(value, context):
    if isinstance(value, dict):
        return {key: _render(item, context) for key, item in value.items()}
    if isinstance(value, list):
        return [_render(item, context) for item in value]
    if isinstance(value, str) and "{{" in value:
        return ENV.from_string(value).render(context)
    return value


def _condition_matches(when, context):
    expressions = when if isinstance(when, list) else [when]
    return all(
        ENV.from_string("{{ " + expression + " }}").render(context)
        for expression in expressions
    )


def _desired_module_fields():
    return _render(
        DEFAULTS["youtrack_hub_auth_module_fields"],
        {"youtrack_hub_provider_url": "https://authelia.example.test"},
    )


def _module_drift(module, desired):
    expression = _task("Detect drift in the YouTrack Hub authentication module")[
        "ansible.builtin.set_fact"
    ]["youtrack_hub_auth_module_drift"]
    return ENV.from_string(expression).render(
        {
            "youtrack_hub_auth_module": module,
            "youtrack_hub_auth_module_fields": desired,
        }
    )


def _identity_check(user, link):
    task = _task("Determine whether the OAuth identity link already exists")
    context = {
        "youtrack_hub_identity_user_read": {
            "status": 200,
            "json": {"type": "UsersPage", "users": [user]},
        },
        "youtrack_hub_identity_link": link,
        "youtrack_hub_auth_module_name": "Authelia",
    }
    for name, expression in task.get("vars", {}).items():
        context[name] = _render(expression, context)
    facts = {
        name: _render(expression, context)
        for name, expression in task["ansible.builtin.set_fact"].items()
    }
    return facts


def test_matching_auth_module_fields_do_not_trigger_a_write():
    desired = _desired_module_fields()
    module = {"id": "module-1", **deepcopy(desired)}

    drift = _module_drift(module, desired)
    context = {"youtrack_hub_auth_module_drift": drift, "ansible_check_mode": False}

    assert drift is False
    assert not _condition_matches(
        _task("Update the existing YouTrack Hub authentication module")["when"],
        context,
    )


def test_scope_with_groups_triggers_an_update_with_the_required_type():
    desired = _desired_module_fields()
    module = {
        "id": "module-1",
        **deepcopy(desired),
        "scope": "openid profile email groups",
    }
    drift = _module_drift(module, desired)
    context = {
        "youtrack_hub_auth_module_drift": drift,
        "ansible_check_mode": False,
        "youtrack_hub_auth_module_fields": desired,
    }

    assert drift is True
    assert _condition_matches(
        _task("Update the existing YouTrack Hub authentication module")["when"],
        context,
    )
    body = _render(
        _task("Update the existing YouTrack Hub authentication module")[
            "ansible.builtin.uri"
        ]["body"],
        context,
    )
    assert body["type"] == "Oauth2authmoduleJSON"
    assert body["scope"] == "openid profile email"
    assert set(body) == set(desired) | {"type"}


def test_existing_identity_link_does_not_trigger_a_write():
    link = {"login": "operator", "identifier": "operator"}
    user = {
        "id": "user-1",
        "login": "operator",
        "details": [
            {
                "$type": "Oauth2detailsJSON",
                "authModule": {"name": "Authelia"},
                "identifier": "operator",
            }
        ],
    }
    facts = _identity_check(user, link)
    context = {**facts, "youtrack_hub_identity_link": link, "ansible_check_mode": False}

    assert facts["youtrack_hub_identity_link_present"] is True
    assert not _condition_matches(
        _task("Create the missing OAuth identity link for {{ youtrack_hub_identity_link.login }}")["when"],
        context,
    )


def test_missing_identity_link_posts_the_expected_body():
    link = {"login": "operator", "identifier": "operator"}
    user = {"id": "user-1", "login": "operator", "details": []}
    facts = _identity_check(user, link)
    context = {
        **facts,
        "youtrack_hub_identity_link": link,
        "youtrack_hub_auth_module": {"id": "module-1"},
        "ansible_check_mode": False,
    }
    task = _task("Create the missing OAuth identity link for {{ youtrack_hub_identity_link.login }}")

    assert facts["youtrack_hub_identity_link_present"] is False
    assert _condition_matches(task["when"], context)
    body = _render(task["ansible.builtin.uri"]["body"], context)
    assert body == {
        "type": "Oauth2detailsJSON",
        "authModule": {"id": "module-1"},
        "identifier": "operator",
    }


def test_every_task_that_references_the_admin_token_is_hidden_from_logs():
    for task in _tasks():
        if "youtrack_hub_admin_token" in yaml.safe_dump(task):
            assert task.get("no_log") is True, task.get("name", "unnamed token task")


def test_every_get_runs_in_check_mode_without_reporting_a_change():
    for task in _tasks():
        uri = task.get("ansible.builtin.uri")
        if isinstance(uri, dict) and uri.get("method", "GET").upper() == "GET":
            assert task.get("check_mode") is False, task.get("name", "unnamed GET")
            assert task.get("changed_when") is False, task.get("name", "unnamed GET")


def test_identity_links_accept_the_api_type_field_alias():
    link = {"login": "operator", "identifier": "operator"}
    user = {
        "id": "user-1",
        "login": "operator",
        "details": [
            {
                "type": "Oauth2detailsJSON",
                "authModule": {"name": "Authelia"},
                "identifier": "operator",
            }
        ],
    }

    assert _identity_check(user, link)["youtrack_hub_identity_link_present"] is True


def test_identity_link_check_ignores_details_without_a_type_field():
    link = {"login": "operator", "identifier": "operator"}
    user = {
        "id": "user-1",
        "login": "operator",
        "details": [
            {"authModule": {"name": "Authelia"}, "identifier": "operator"},
            {"$type": "Oauth2detailsJSON", "identifier": "operator"},
        ],
    }

    assert _identity_check(user, link)["youtrack_hub_identity_link_present"] is False


def test_no_task_loops_over_registered_uri_results():
    for task in _tasks():
        loop = str(task.get("loop", ""))
        assert ".results" not in loop, task.get("name", "unnamed task")


def test_agent_hub_role_is_gated_and_hides_the_admin_token():
    assert DEFAULTS["youtrack_agent_hub_roles"] == []

    task = _task("Ensure the YouTrack agent Hub role exists")
    assert task["when"] == "youtrack_agent_hub_roles | length > 0"
    assert not _condition_matches(task["when"], {"youtrack_agent_hub_roles": []})
    assert _condition_matches(
        task["when"], {"youtrack_agent_hub_roles": [{"name": "AI Agent"}]}
    )

    include = task["ansible.builtin.include_role"]
    assert include["name"] == "jpe_ansible.youtrack.hub_roles"
    assert include["apply"]["no_log"] is True
    assert task["vars"] == {
        "youtrack_url": "{{ youtrack_hub_base_url }}",
        "youtrack_api_key": "{{ youtrack_admin_api_token }}",
        "hub_roles": "{{ youtrack_agent_hub_roles }}",
    }
    assert task["no_log"] is True


def test_youtrack_scoped_admin_token_is_used_only_for_youtrack_api_includes():
    main = yaml.safe_load((ROOT / "roles/youtrack/tasks/main.yml").read_text(encoding="utf-8"))
    names = [task.get("name") for task in main]
    publisher = _task("Publish the YouTrack-scoped admin API token")
    projects = _task("Ensure the declared YouTrack projects exist")
    assert names.index(publisher["name"]) < names.index(projects["name"])
    assert publisher["when"] == "youtrack_admin_api_token_publish_openbao | bool"
    assert publisher["no_log"] is True

    publish = publisher["block"][0]
    assert publish["ansible.builtin.include_tasks"]["file"] == "publish_agent_token.yml"
    assert publish["ansible.builtin.include_tasks"]["apply"]["no_log"] is True
    # The publisher loops over youtrack_agent_accounts, so the admin block passes only the admin account.
    assert publish["vars"] == {
        "youtrack_agent_accounts": [
            {
                "login": "{{ youtrack_admin_api_login }}",
                "token_name": "{{ youtrack_admin_api_token_name }}",
                "token_remint": "{{ youtrack_admin_api_token_remint }}",
                "openbao_mount": "{{ youtrack_admin_api_openbao_mount }}",
                "openbao_path": "{{ youtrack_admin_api_openbao_path }}",
                "openbao_field": "{{ youtrack_admin_api_openbao_field }}",
            }
        ]
    }
    set_admin_token = publisher["block"][1]
    token_expression = set_admin_token["ansible.builtin.set_fact"]["youtrack_admin_api_token"]
    assert "service_tokens_minted" in token_expression
    # The per-account task registers its leaf read as youtrack_agent_openbao_read.
    assert "youtrack_agent_openbao_read" in token_expression
    assert set_admin_token["no_log"] is True
    fallback = _task("Use the Hub token for YouTrack API calls when scoped publication is disabled")
    assert fallback["ansible.builtin.set_fact"]["youtrack_admin_api_token"] == (
        "{{ youtrack_hub_admin_token }}"
    )
    assert fallback["when"] == "not youtrack_admin_api_token_publish_openbao | bool"
    assert fallback["no_log"] is True

    assert projects["vars"]["youtrack_api_key"] == "{{ youtrack_admin_api_token }}"
    apps_block = _task("Install the YouTrack closure-log app")
    apps = next(
        task
        for task in apps_block["block"]
        if task.get("name") == "Include the YouTrack closure-log app role"
    )
    assert apps["vars"]["youtrack_apps_token"] == "{{ youtrack_admin_api_token }}"

    hub_role = _task("Ensure the YouTrack agent Hub role exists")
    assert hub_role["vars"]["youtrack_api_key"] == "{{ youtrack_admin_api_token }}"
    assert names.index(fallback["name"]) < names.index(hub_role["name"])
    account_users = _task("Ensure Hub users for YouTrack agent accounts marked for creation")
    assert account_users["vars"]["youtrack_api_key"] == "{{ youtrack_hub_admin_token }}"
    publisher_tasks = yaml.safe_load(
        (ROOT / "roles/youtrack/tasks/publish_agent_token_one.yml").read_text(encoding="utf-8")
    )
    service_token_task = next(
        task
        for task in publisher_tasks
        if task.get("name") == "Ensure the named YouTrack token exists for its service user"
    )
    assert service_token_task["vars"]["youtrack_api_key"] == "{{ youtrack_hub_admin_token }}"


def test_auth_module_selection_reads_the_hub_page_object():
    task = _task("Select the configured YouTrack Hub authentication module")
    expression = task["ansible.builtin.set_fact"]["youtrack_hub_auth_module_matches"]
    page = {
        "type": "AuthmodulesPage",
        "authmodules": [{"name": "Hub", "id": "core"}, {"name": "Authelia", "id": "module-1"}],
    }
    matches = _render(
        expression,
        {"youtrack_hub_auth_modules_read": {"json": page}, "youtrack_hub_auth_module_name": "Authelia"},
    )
    assert [module["id"] for module in matches] == ["module-1"]
