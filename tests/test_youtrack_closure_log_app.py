"""Contracts for the opt-in YouTrack closure-log app and its secret paths."""

from app_agent_helpers import _render, _task, _yaml


def test_youtrack_closure_log_app_is_disabled_by_default():
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    assert defaults["youtrack_closure_log_enabled"] is False

    tasks = _yaml("roles/youtrack/tasks/main.yml")
    block = _task(tasks, "Install the YouTrack closure-log app")
    condition = "{{ " + block["when"] + " }}"
    assert not _render(condition, {"youtrack_closure_log_enabled": False})


def test_enabled_youtrack_closure_log_app_checks_npm_and_hides_secret_values():
    tasks = _yaml("roles/youtrack/tasks/main.yml")
    block = _task(tasks, "Install the YouTrack closure-log app")
    condition = "{{ " + block["when"] + " }}"
    assert _render(condition, {"youtrack_closure_log_enabled": True})
    assert block["no_log"] is True

    npm = _task(block["block"], "Check npm is available on the controller")
    assert npm["ansible.builtin.command"]["cmd"] == "npm --version"
    assert npm["delegate_to"] == "localhost"
    assert npm["changed_when"] is False
    assert npm["failed_when"] is False
    assert npm["check_mode"] is False
    assert npm["register"] == "youtrack_closure_log_npm_version"

    npm_assert = _task(block["block"], "Require npm on the controller")
    assert npm_assert["ansible.builtin.assert"]["that"] == [
        "youtrack_closure_log_npm_version.rc == 0"
    ]
    assert npm_assert["ansible.builtin.assert"]["fail_msg"]

    include = _task(block["block"], "Include the YouTrack closure-log app role")
    assert include["ansible.builtin.include_role"]["name"] == "jpe_ansible.youtrack.apps"
    assert include["ansible.builtin.include_role"]["apply"]["no_log"] is True
    assert include["vars"]["youtrack_apps_url"] == "{{ youtrack_hub_base_url }}"
    assert include["vars"]["youtrack_apps_token"] == "{{ youtrack_hub_admin_token }}"

    channel = include["vars"]["youtrack_apps_closure_log_channel"]
    assert "bao_apps_secrets.SLACK_YOUTRACK_HOME_CHANNEL" in channel
    assert "mandatory(" in channel
    slack_token = include["vars"]["youtrack_apps_closure_log_slack_token"]
    assert "bao_apps_secrets.YOUTRACK_MAIN_RW_BOT_TOKEN" in slack_token
    assert "mandatory(" in slack_token


def test_youtrack_closure_log_paths_are_scoped_to_the_apps_domain():
    play = _yaml("playbooks/site/04e-youtrack.yml")[0]
    assert "openbao_secrets_by_domain['apps']" in play["vars"]["bao_apps_secrets"]

    task = _task(
        _yaml("playbooks/tasks/scope_youtrack_closure_log_secrets.yml"),
        "Add YouTrack closure-log paths to the apps domain when enabled",
    )
    assert task["when"] == [
        "youtrack_closure_log_enabled | default(false) | bool",
        "hostvars['localhost'].openbao_secrets_youtrack_in_scope | default(false) | bool",
    ]
    assert task["vars"]["_youtrack_closure_log_secret_paths"] == [
        {
            "zone": "ext-slack",
            "service": "youtrack",
            "instance": "main",
            "access": "rw",
            "optional": True,
        },
        {
            "config": True,
            "service": "slack",
            "instance": "youtrack",
            "optional": True,
        },
    ]

    prefetch = _yaml("playbooks/site/00-resource-domain-secrets-prefetch.yml")[0]
    block = prefetch["tasks"][0]["block"]
    names = [task.get("name") for task in block]
    assert names.index("Scope YouTrack closure-log app secrets") < names.index(
        "Fetch each resource-domain's KV subtree via its own AppRole"
    )
