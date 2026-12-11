"""App-agent publishers read exact leaves, validate TLS and hide bearer tokens."""

import yaml

from app_agent_helpers import ROOT, _render, _task, _vikunja_defaults, _yaml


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


def test_zammad_agent_write_identity_uses_its_generated_token_and_publisher():
    defaults = _yaml("roles/zammad/defaults/main/00-install-db-ai.yml")
    all_defaults = _zammad_defaults()
    group_vars = (ROOT / "inventory/group_vars/zammad_group.yml").read_text(encoding="utf-8")
    bootstrap_tasks = _yaml("roles/zammad/tasks/main/nginx_and_bootstrap.yml")
    entrypoint = (ROOT / "roles/zammad/files/zammad_bootstrap.rb").read_text(encoding="utf-8")
    fragments = ROOT / "roles/zammad/files/zammad_bootstrap"
    ruby = "\n".join(path.read_text(encoding="utf-8") for path in sorted(fragments.glob("*.rb")))

    assert defaults["zammad_agent_write_email"].endswith("@{{ tofu_data.domain }}")
    assert "zammad_agent_tier_secret_values" in defaults["zammad_agent_write_api_token"]
    assert "lookup('env', 'ZAMMAD_AGENT_WRITE_API_TOKEN')" not in defaults["zammad_agent_write_api_token"]
    assert "zammad_agent_write_api_token" not in group_vars
    assert "ansible_bootstrap" in entrypoint
    assert "bootstrap_binding = binding" in entrypoint
    assert "eval(File.read(bootstrap_fragment), bootstrap_binding, bootstrap_fragment)" in entrypoint
    stage_fragments = _task(bootstrap_tasks, "Stage the Zammad bootstrap fragments on the target")
    assert stage_fragments["ansible.builtin.copy"]["src"] == "zammad_bootstrap/"
    assert stage_fragments["ansible.builtin.copy"]["dest"] == "{{ zammad_root }}/ansible_bootstrap/"
    assert "zammad_agent_write_api_token | length > 0" in str(
        _task(bootstrap_tasks, "Validate the bootstrap secrets are present")["ansible.builtin.assert"]["that"]
    )

    # The identity now arrives through the service-bot registry: the run task
    # carries one JSON row per bot with the email, the seeded token and the
    # token's permissions.
    run_tasks = _yaml("roles/zammad/tasks/main/bootstrap_run.yml")
    run_env = _task(run_tasks, "Run the idempotent Zammad bootstrap")["environment"]
    assert run_env["ZAMMAD_SERVICE_BOTS"] == "{{ zammad_bots | to_json }}"
    bots = _service_bots(all_defaults)
    agent_write = next(row for row in bots if row["name"] == "agent-write")
    assert agent_write["token"] == "fixture-agent-write"
    assert agent_write["permissions"] == ["ticket.agent"]
    assert "service_bots = JSON.parse(env!('ZAMMAD_SERVICE_BOTS'))" in ruby
    assert "bot['email'].downcase" in ruby
    assert "desired_roles = bot['customer'] ? customer_roles : agent_role" in ruby
    assert "[bot['name'], bot_users.fetch(bot['name']), bot['token']," in ruby
    assert "agent_role_permission_names = %w[ticket.agent knowledge_base.editor]" in ruby
    assert "([admin] + bot_users.values).reject { |u| scoped_user_ids.include?(u.id) }.each do |u|" in ruby

    role_tasks = _yaml("roles/zammad/tasks/main.yml")
    publish = _task(role_tasks, "Publish every bot token that has a store leaf")
    assert publish["ansible.builtin.import_tasks"] == "publish_bots.yml"
    publish_wrapper = _yaml("roles/zammad/tasks/publish_bots.yml")
    assert _task(publish_wrapper, "Publish every bot token that has a store leaf")["ansible.builtin.import_tasks"] == (
        "publish_bot_block.yml"
    )
    publisher_tasks = _yaml("roles/zammad/tasks/publish_bot_block.yml")
    publish_loop = _task(publisher_tasks, "Publish each Zammad bot connection to OpenBao")
    assert publish_loop["ansible.builtin.include_tasks"] == "publish_mcp.yml"
    assert publish_loop["loop"] == "{{ zammad_bots | selectattr('publish', 'defined') | list }}"
    assert publish_loop["when"] == "zammad_bot.publish.enabled | bool"
    publish_vars = publish_loop["vars"]
    assert publish_vars["zammad_publish_token"] == "{{ zammad_bot.token }}"
    assert publish_vars["zammad_token_openbao_mount"] == "{{ zammad_bot.publish.mount }}"
    assert publish_vars["zammad_token_openbao_path"] == "{{ zammad_bot.publish.path }}"
    assert publish_vars["zammad_token_openbao_key"] == "{{ zammad_bot.publish.key }}"
    assert publish_vars["zammad_url_openbao_key"] == "{{ zammad_bot.publish.url_key | default('') }}"

    token_guard = _task(
        publisher_tasks,
        "Assert the Zammad token is present before publishing {{ zammad_token_openbao_path }}",
    )
    token_condition = token_guard["ansible.builtin.assert"]["that"][0]
    assert _render("{{ " + token_condition + " }}", {"zammad_publish_token": ""}) is False
    assert _render("{{ " + token_condition + " }}", {"zammad_publish_token": "fixture-token"}) is True
    publisher_write = _task(
        publisher_tasks,
        "Publish the connection to OpenBao at {{ zammad_token_openbao_path }}",
    )
    assert publisher_tasks.index(token_guard) < publisher_tasks.index(publisher_write)
    assert publisher_write["ansible.builtin.uri"]["method"] == "POST"

    verification = _yaml("roles/zammad/tasks/verify_agent_write_rights.yml")
    rails_read = _task(verification, "Read the agent-write rights and API rows through rails")
    assert rails_read["ansible.builtin.command"]["cmd"] == (
        "zammad run rails r {{ zammad_root }}/ansible_agent_write_readback.rb"
    )
    assert rails_read["no_log"] is True
    permission_readback = _task(verification, "Resolve expected role and token permissions from the bootstrap source")
    assert "10-admin-and-users.rb" in permission_readback["ansible.builtin.set_fact"]["zammad_agent_write_expected_role_permission_names"]
    assert "20-groups-and-tokens.rb" in permission_readback["ansible.builtin.set_fact"]["zammad_agent_write_expected_token_permission_names"]
    assert "ZAMMAD_AGENT_WRITE_TOKEN_PERMISSIONS=" in permission_readback["ansible.builtin.set_fact"]["zammad_agent_write_token_row_permission_names"]
    expected_facts = permission_readback["ansible.builtin.set_fact"]
    role_path = {"role_path": str(ROOT / "roles/zammad")}
    assert _render(expected_facts["zammad_agent_write_expected_role_permission_names"], role_path) == [
        "knowledge_base.editor",
        "ticket.agent",
    ]
    assert _render(expected_facts["zammad_agent_write_expected_token_permission_names"], role_path) == ["ticket.agent"]
    assert "zammad_agent_write_effective_role_permission_names ==" in str(
        _task(verification, "Assert exact Agent role permissions and svc-agent-write token scope")
    )
    assert "zammad_agent_write_token_row_permission_names ==" in str(
        _task(verification, "Assert exact Agent role permissions and svc-agent-write token scope")
    )
    assert any("admin endpoints" in task.get("name", "") for task in verification)
    assert any("refused on every admin endpoint" in task.get("name", "") for task in verification)


def test_app_agent_fields_are_read_only_from_their_exact_agent_tier_leaves():
    vikunja_defaults = _vikunja_defaults()
    vikunja_group_vars = _yaml("inventory/group_vars/vikunja_group.yml")
    vikunja_reads = _yaml("roles/vikunja/tasks/read_agent_tier_values.yml")
    vikunja_login_task = _task(vikunja_reads, "Read each app-agent password from its provisioner-only login leaf")
    vikunja_token_task = _task(vikunja_reads, "Read each existing app-agent token from its token leaf")
    vikunja_assert = _task(vikunja_reads, "Require every enabled tier login leaf and password field to exist")
    assert vikunja_login_task["ansible.builtin.uri"]["url"].endswith(
        "/v1/{{ vikunja_agent_tier.openbao_mount }}/data/{{ vikunja_agent_tier.openbao_login_path }}"
    )
    assert vikunja_token_task["ansible.builtin.uri"]["url"].endswith(
        "/v1/{{ vikunja_agent_tier.openbao_mount }}/data/{{ vikunja_agent_tier.openbao_path }}"
    )
    assert vikunja_login_task["loop"] == vikunja_token_task["loop"] == "{{ vikunja_agent_tiers }}"
    assert vikunja_login_task["no_log"] is True
    assert vikunja_token_task["no_log"] is True
    assert vikunja_assert["no_log"] is True
    assert "item.status | default(0) == 200" in str(vikunja_assert["ansible.builtin.assert"]["that"])
    assert "item.vikunja_agent_tier.token_field" in str(
        _task(vikunja_reads, "Store existing app-agent tokens from their token leaves")
    )

    zammad_defaults = _yaml("roles/zammad/defaults/main/00-install-db-ai.yml")
    zammad_group_vars = (ROOT / "inventory/group_vars/zammad_group.yml").read_text(encoding="utf-8")
    zammad_reads = _yaml("roles/zammad/tasks/read_agent_tier_values.yml")
    zammad_uri = next(task for task in zammad_reads if "ansible.builtin.uri" in task)
    zammad_assert = next(
        task for task in zammad_reads
        if task.get("name") == "Require the svc-agent-write tier leaf and token field to exist"
    )
    assert zammad_uri["ansible.builtin.uri"]["url"].endswith("/v1/agent-tier/data/zammad-write")
    assert zammad_uri["ansible.builtin.uri"]["status_code"] == [200, 403, 404]
    assert zammad_uri["check_mode"] is False
    assert zammad_uri["no_log"] is True
    assert zammad_assert["no_log"] is True
    for field in (
        "vikunja_agent_read_password",
        "vikunja_agent_write_password",
        "zammad_agent_write_api_token",
    ):
        assert field not in vikunja_group_vars
        assert field not in zammad_group_vars
    assert "bao_apps_secrets" not in str(vikunja_defaults["vikunja_agent_passwords"])
    assert "bao_apps_secrets" not in str(zammad_defaults["zammad_agent_write_api_token"])


def test_direct_share_cleanup_uses_owner_login_not_tier_token():
    tasks = _yaml("roles/vikunja/tasks/agent_revoke_direct_share.yml")
    owner_login = _task(tasks, "Log in to the owner of project {{ vikunja_agent_project.id }}")
    assert "vikunja_project_share_owner_password_map" in str(owner_login["ansible.builtin.uri"]["body"])
    assert owner_login["no_log"] is True
    for name in (
        "List direct user shares on project {{ vikunja_agent_project.id }}",
        "Remove the tier's direct share on project {{ vikunja_agent_project.id }}",
    ):
        task = _task(tasks, name)
        authorization = task["ansible.builtin.uri"]["headers"]["Authorization"]
        assert authorization == "Bearer {{ vikunja_agent_share_owner_login.json.token }}"
        assert "vikunja_agent_tier_login" not in authorization
        assert task["no_log"] is True


def test_openbao_publishers_validate_tls_with_the_shared_ca_bundle():
    def task_nodes(value):
        if isinstance(value, list):
            for item in value:
                yield from task_nodes(item)
        elif isinstance(value, dict):
            yield value
            for key in ("block", "rescue", "always"):
                if key in value:
                    yield from task_nodes(value[key])

    for role in ("vikunja", "zammad"):
        openbao_uris = []
        for path in (ROOT / f"roles/{role}/tasks").rglob("*.yml"):
            for task in task_nodes(_yaml(str(path.relative_to(ROOT)))):
                uri = task.get("ansible.builtin.uri", {})
                if "openbao" in str(uri.get("url", "")).lower() or "token_openbao_addr" in str(uri.get("url", "")):
                    openbao_uris.append((path, task, uri))
        assert openbao_uris
        for _path, task, uri in openbao_uris:
            assert uri.get("validate_certs") is not False
            assert uri.get("ca_path") == "{{ openbao_ca_path }}"
            assert task.get("no_log") is True


def test_hermes_bridge_share_requests_hide_bearer_tokens():
    tasks = _yaml("roles/vikunja/tasks/hermes_bridge_share_one.yml")
    token_requests = [
        task for task in tasks
        if "Authorization" in task.get("ansible.builtin.uri", {}).get("headers", {})
    ]
    assert len(token_requests) == 3
    assert all(task.get("no_log") is True for task in token_requests)


def test_zammad_agent_write_verification_skips_check_mode():
    # It reads the bootstrap's stdout and live rights; check mode runs neither.
    bootstrap_tasks = _yaml("roles/zammad/tasks/main/nginx_and_bootstrap.yml")
    verify = _task(bootstrap_tasks, "Verify svc-agent-write effective roles and group access")
    assert verify["ansible.builtin.include_tasks"] == "../verify_agent_write_rights.yml"
    assert verify["when"] == "not ansible_check_mode"
    assert "zammad_bootstrap.stdout" in (ROOT / "roles/zammad/tasks/verify_agent_write_rights.yml").read_text(
        encoding="utf-8"
    )
