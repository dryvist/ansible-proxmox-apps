"""The YouTrack agent accounts use the synced role without delete permissions."""
from app_agent_helpers import _render, _yaml


DELETE_PERMISSION_KEYS = [
    "JetBrains.YouTrack.DELETE_ISSUE",
    "JetBrains.YouTrack.DELETE_COMMENT",
    "JetBrains.YouTrack.DELETE_ATTACHMENT_ISSUE",
    "JetBrains.YouTrack.CREATE_ATTACHMENT_ISSUE",
    "JetBrains.YouTrack.CREATE_ARTICLE_COMMENT",
    "JetBrains.YouTrack.CREATE_ARTICLE",
]


def test_agent_accounts_hold_only_roles_without_delete_permissions(monkeypatch):
    defaults = _yaml("roles/youtrack/defaults/main.yml")
    play = _yaml("playbooks/site/04e-youtrack.yml")[0]
    play_vars = play["vars"]
    expected_role = {
        "name": "Agent Writer",
        "copy_from": "Contributor",
        "deny": DELETE_PERMISSION_KEYS,
    }

    restricted_role = {
        **expected_role,
        "name": "Agent Restricted Writer",
        "add": ["JetBrains.YouTrack.READ_HIDDEN_STUFF", "JetBrains.YouTrack.PRIVATE_READ_ISSUE"],
    }

    assert play_vars["youtrack_agent_hub_roles"] == [expected_role, restricted_role]

    def clerk_roles(projects):
        monkeypatch.setenv("YOUTRACK_AGENT_CLERK_RESTRICTED_PROJECTS", projects)
        restricted = _render(play_vars["youtrack_agent_clerk_restricted_projects"], {})
        return _render(
            play_vars["youtrack_agent_clerk_roles"],
            {"youtrack_agent_clerk_restricted_projects": restricted},
        )

    assert clerk_roles("") == [{"role": "Agent Writer"}]
    assert clerk_roles("ONE, TWO") == [
        {"role": "Agent Writer"},
        {"project": "ONE", "role": "Agent Restricted Writer"},
        {"project": "TWO", "role": "Agent Restricted Writer"},
    ]
    assert expected_role["deny"] == DELETE_PERMISSION_KEYS

    accounts = defaults["youtrack_agent_accounts"]
    assert len(accounts) == 3
    shared = accounts[0]
    assert shared["login"] == "{{ youtrack_agent_write_login }}"
    assert shared["roles"] == [{"role": "Agent Writer"}]
    assert shared["ensure_user"] is True
    assert shared["exclusive"] is True

    for account in accounts:
        roles = account.get("roles", [])
        if isinstance(roles, str):
            roles = _render(roles, {"youtrack_agent_clerk_roles": clerk_roles("ONE")})
        assert {role["role"] for role in roles} <= {"Agent Writer", "Agent Restricted Writer"}

    clerk = accounts[1]
    assert clerk["roles"] == "{{ youtrack_agent_clerk_roles }}"
    assert clerk["exclusive"] is True
    assert "teams" not in clerk

    eval_account = accounts[2]
    assert eval_account["exclusive"] is True
    assert eval_account["roles"] == [
        {"role": "Agent Writer", "project": "EVAL"},
        {"role": "Agent Writer", "project": "TEST"},
    ]

    publisher = _yaml("roles/youtrack/tasks/publish_agent_token.yml")
    ensure_users = next(
        task for task in publisher if task["name"] == "Ensure Hub users for YouTrack agent accounts marked for creation"
    )
    declared = ensure_users["vars"]["service_users_declared"][0]
    assert declared["roles"] == "{{ youtrack_agent_account.roles }}"
    assert declared["exclusive"] == (
        "{{ youtrack_agent_account.exclusive | default(false) | bool }}"
    )
