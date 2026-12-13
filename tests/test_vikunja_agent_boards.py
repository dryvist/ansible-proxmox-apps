# Run from the repository root with: python3 -m pytest tests --ignore=tests/e2e -v
"""Static contract for the per-agent Vikunja boards."""

from pathlib import Path

from app_agent_helpers import (
    ROOT,
    _login,
    _render,
    _task_tree,
    _uri_tasks,
    _vikunja_defaults,
    _when_text,
    _yaml,
)

BOARD_TASKS = [
    ROOT / "roles/vikunja/tasks/agent_boards.yml",
    ROOT / "roles/vikunja/tasks/agent_board_one.yml",
]
PROJECT_VIEWS_TASK = ROOT / "roles/vikunja/tasks/read_project_views.yml"


def _tasks_of(path):
    return list(_task_tree(_yaml(str(path))))


def _fact_task(path, fact_name):
    return next(
        task
        for task in _tasks_of(path)
        if isinstance(task.get("ansible.builtin.set_fact"), dict)
        and fact_name in task["ansible.builtin.set_fact"]
    )


def _include_definition(task):
    include = task.get("ansible.builtin.include_tasks")
    return {"file": include} if isinstance(include, str) else include or {}


def _include_file(task):
    return _include_definition(task).get("file")


def _apply_tags(task):
    return _include_definition(task).get("apply", {}).get("tags", [])


# --- 1: the gate ---------------------------------------------------------------


def test_agent_boards_are_off_by_default():
    defaults = _vikunja_defaults()
    assert defaults["vikunja_agent_boards_enabled"] is False


def test_the_board_share_right_is_admin():
    assert _vikunja_defaults()["vikunja_agent_boards_permission"] == 2


def test_the_kanban_view_title_is_the_upstream_default_view_title():
    assert _vikunja_defaults()["vikunja_agent_boards_kanban_title"] == "Kanban"


def test_the_default_board_owner_is_an_operator_share_owner():
    defaults = _vikunja_defaults()
    owners = [
        _render(owner, defaults) if isinstance(owner, str) else owner
        for owner in defaults["vikunja_operator_share_owner_usernames"]
    ]
    assert _render(defaults["vikunja_agent_boards_owner_username"], defaults) in owners


def test_the_default_board_owner_is_the_catalog_walks_last_owner():
    defaults = _vikunja_defaults()
    owners = defaults["vikunja_operator_share_owner_usernames"]
    assert _render(defaults["vikunja_agent_boards_owner_username"], defaults) == _render(
        owners[-1], defaults
    )


# --- 2: main.yml gates the block ------------------------------------------------


def test_main_yml_gates_the_block_on_the_flag_and_check_mode():
    includes = [
        task
        for task in _tasks_of(ROOT / "roles/vikunja/tasks/main.yml")
        if _include_file(task) == "agent_boards.yml"
    ]
    assert len(includes) == 1
    assert isinstance(includes[0]["when"], list)
    assert any("vikunja_agent_boards_enabled" in str(clause) for clause in includes[0]["when"])
    assert any("not ansible_check_mode" in str(clause) for clause in includes[0]["when"])
    assert includes[0].get("no_log") is True


def test_main_yml_notes_the_check_mode_skip():
    notes = [
        task
        for task in _tasks_of(ROOT / "roles/vikunja/tasks/main.yml")
        if task.get("ansible.builtin.debug")
        and "Agent board provisioning" in str(task["ansible.builtin.debug"].get("msg", ""))
    ]
    assert len(notes) == 1
    assert isinstance(notes[0]["when"], list)
    assert any("ansible_check_mode" in str(clause) for clause in notes[0]["when"])
    assert any("vikunja_agent_boards_enabled" in str(clause) for clause in notes[0]["when"])


# --- 3: the loop list renders from a fixture roster -------------------------------


def test_the_board_loop_iterates_the_active_roster():
    loop = next(
        task
        for task in _tasks_of(ROOT / "roles/vikunja/tasks/agent_boards.yml")
        if _include_file(task) == "agent_board_one.yml"
    )
    assert loop["loop"] == "{{ vikunja_agent_roles_active }}"


def test_the_loop_list_renders_from_a_fixture_roster():
    defaults = _vikunja_defaults()
    enabled = defaults | {"vikunja_agent_roles_enabled": ["workstation", "nightly"]}
    logins = [
        _login("nightly", False),
        _login("scout", True),
        {"app": "zammad", "agent": "scout", "caller": True},
    ]
    roster = _render(
        defaults["vikunja_agent_roles_active"],
        enabled | {"agent_callers_app_logins": logins},
    )
    assert [row["role"] for row in roster] == ["workstation", "nightly", "scout"]
    assert all(row["username"] == "svc-agent-" + row["role"] for row in roster)


# --- 4: the block is self-sufficient and additive ---------------------------------


def test_the_block_builds_the_owner_credential_map_and_requires_it():
    tasks = _tasks_of(ROOT / "roles/vikunja/tasks/agent_boards.yml")
    assert any(
        _include_file(task) == "project_share_owner_password_map.yml"
        for task in tasks
    )
    assert any(
        isinstance(task.get("ansible.builtin.assert"), dict)
        and "vikunja_project_share_owner_password_map" in str(task["ansible.builtin.assert"])
        for task in tasks
    )


def test_the_board_lookup_covers_only_the_owner_s_own_top_level_projects():
    expression = _fact_task(
        ROOT / "roles/vikunja/tasks/agent_boards.yml", "vikunja_agent_boards_owner_projects"
    )["ansible.builtin.set_fact"]["vikunja_agent_boards_owner_projects"]
    rendered = _render(
        expression,
        {
            "vikunja_agent_project_catalog": [
                {"id": 1, "title": "workstation", "owner": {"username": "svc-mcp-rw"}, "parent_project_id": 0},
                {"id": 2, "title": "workstation", "owner": {"username": "svc-mcp-rw"}, "parent_project_id": 1},
                {"id": 3, "title": "workstation", "owner": {"username": "admin"}, "parent_project_id": 0},
            ],
            "vikunja_agent_boards_owner_username": "svc-mcp-rw",
        },
    )
    assert [project["id"] for project in rendered] == [1]


# --- 4a: the block consumes the catalog walk --------------------------------------


def test_the_block_consumes_the_catalog_walk_instead_of_logging_in_again():
    assert not _uri_tasks(ROOT / "roles/vikunja/tasks/agent_boards.yml")
    expression = _fact_task(
        ROOT / "roles/vikunja/tasks/agent_boards.yml", "vikunja_agent_boards_owner_projects"
    )["ansible.builtin.set_fact"]["vikunja_agent_boards_owner_projects"]
    assert "vikunja_agent_project_catalog" in str(expression)
    for path in BOARD_TASKS:
        assert "vikunja_agent_boards_login" not in path.read_text(encoding="utf-8"), path


def test_the_board_tasks_run_in_the_catalog_owner_session():
    for path in BOARD_TASKS:
        for task in _uri_tasks(path):
            header = task["ansible.builtin.uri"].get("headers", {}).get("Authorization", "")
            assert "vikunja_catalog_login.json.token" in str(header), task["name"]
    read = _uri_tasks(PROJECT_VIEWS_TASK)[0]
    header = read["ansible.builtin.uri"].get("headers", {}).get("Authorization", "")
    assert "vikunja_project_views_login.json.token" in str(header), read["name"]


def test_the_shared_views_read_uses_the_catalog_session_and_keeps_the_result_name():
    path = ROOT / "roles/vikunja/tasks/agent_board_one.yml"
    include = next(task for task in _tasks_of(path) if _include_file(task) == "read_project_views.yml")
    assert include["vars"]["vikunja_project_views_project_id"] == "{{ vikunja_agent_board_project_id }}"
    assert include["vars"]["vikunja_project_views_login"] == "{{ vikunja_catalog_login }}"
    assert _apply_tags(include) == ["vikunja_agent_boards"]

    views = _fact_task(path, "vikunja_agent_board_views")
    assert views["ansible.builtin.set_fact"]["vikunja_agent_board_views"] == "{{ vikunja_project_views_read }}"
    assert views["changed_when"] is False
    assert views["no_log"] is True


def test_main_yml_runs_the_catalog_walk_before_the_boards_block():
    tasks = _tasks_of(ROOT / "roles/vikunja/tasks/main.yml")
    catalog = next(
        index
        for index, task in enumerate(tasks)
        if _include_file(task) == "agent_project_catalog.yml"
    )
    boards = next(
        index
        for index, task in enumerate(tasks)
        if _include_file(task) == "agent_boards.yml"
    )
    assert catalog < boards
    assert "vikunja_agent_boards" in tasks[catalog]["tags"]


def test_agent_board_tags_reach_each_dynamic_include_in_both_paths():
    main = _tasks_of(ROOT / "roles/vikunja/tasks/main.yml")
    catalog = next(task for task in main if _include_file(task) == "agent_project_catalog.yml")
    boards = next(task for task in main if _include_file(task) == "agent_boards.yml")
    assert _apply_tags(catalog) == ["vikunja_agent_access", "vikunja_agent_boards"]
    assert _apply_tags(boards) == ["vikunja_agent_boards"]

    expected = {
        "agent_project_catalog.yml": ["vikunja_agent_access", "vikunja_agent_boards"],
        "agent_boards.yml": ["vikunja_agent_boards"],
        "agent_board_one.yml": ["vikunja_agent_boards"],
    }
    for filename, tags in expected.items():
        tasks = _tasks_of(ROOT / "roles/vikunja/tasks" / filename)
        for task in tasks:
            if _include_file(task) in {
                "project_share_owner_password_map.yml",
                "agent_catalog_owner.yml",
                "agent_board_one.yml",
                "read_project_views.yml",
                "operator_access_project.yml",
            }:
                assert _apply_tags(task) == tags, task["name"]


def test_the_board_is_resolved_by_exact_title_and_created_when_absent():
    tasks = _tasks_of(ROOT / "roles/vikunja/tasks/agent_board_one.yml")
    expression = _fact_task(
        ROOT / "roles/vikunja/tasks/agent_board_one.yml", "vikunja_agent_board_project"
    )["ansible.builtin.set_fact"]["vikunja_agent_board_project"]
    rendered = _render(
        expression,
        {
            "vikunja_agent_boards_owner_projects": [
                {"id": 1, "title": "workstation"},
                {"id": 2, "title": "nightly"},
            ],
            "vikunja_agent_board": {"role": "nightly"},
        },
    )
    assert rendered == {"id": 2, "title": "nightly"}
    create = next(task for task in tasks if task.get("register") == "vikunja_agent_board_created")
    assert create["when"] == "vikunja_agent_board_project | length == 0"
    body = create["ansible.builtin.uri"]["body"]
    assert body == {"title": "{{ vikunja_agent_board.role }}"}


def test_no_board_task_deletes_a_project():
    for path in BOARD_TASKS:
        assert "state: absent" not in path.read_text(encoding="utf-8"), path
        for task in _uri_tasks(path):
            assert task["ansible.builtin.uri"].get("method") != "DELETE", task["name"]


def test_board_writes_only_create_projects_views_and_shares_and_report_change():
    for path in BOARD_TASKS:
        for task in _uri_tasks(path):
            uri = task["ansible.builtin.uri"]
            if uri.get("method") not in ("PUT", "POST"):
                continue
            url = str(uri.get("url", ""))
            assert task.get("changed_when") is True, task["name"]
            assert url.endswith("/api/v1/projects") or "/views" in url, task["name"]


def test_the_kanban_view_is_created_only_when_the_live_read_shows_none():
    tasks = _tasks_of(ROOT / "roles/vikunja/tasks/agent_board_one.yml")
    read = next(
        task
        for task in _tasks_of(PROJECT_VIEWS_TASK)
        if task.get("ansible.builtin.uri", {}).get("method") == "GET"
        and "/views" in str(task["ansible.builtin.uri"].get("url", ""))
    )
    create = next(
        task
        for task in tasks
        if task.get("ansible.builtin.uri", {}).get("method") == "PUT"
        and "/views" in str(task["ansible.builtin.uri"].get("url", ""))
    )
    assert read["register"] == "vikunja_project_views_read"
    assert read.get("check_mode") is False
    assert read.get("changed_when") is False
    assert read.get("no_log") is True
    body = create["ansible.builtin.uri"]["body"]
    assert body["view_kind"] == "kanban"
    assert body["title"] == "{{ vikunja_agent_boards_kanban_title }}"
    assert "vikunja_agent_board_views.json" in str(create["when"])


# --- 5: the share -----------------------------------------------------------------


def test_the_board_share_reuses_the_shared_reconciler_with_the_clerk():
    tasks = _tasks_of(ROOT / "roles/vikunja/tasks/agent_board_one.yml")
    share = next(
        task for task in tasks if _include_file(task) == "operator_access_project.yml"
    )
    share_vars = share["vars"]
    assert share_vars["vikunja_share_grantee_username"] == "{{ vikunja_agent_boards_clerk.username }}"
    assert share_vars["vikunja_share_permission"] == "{{ vikunja_agent_boards_permission }}"
    assert share_vars["vikunja_share_login"] == "{{ vikunja_catalog_login }}"
    assert "vikunja_agent_boards_clerk" in _when_text(share)
    assert "password_field" in _when_text(share)


def test_the_roster_agent_user_never_receives_a_board_share():
    for path in BOARD_TASKS:
        assert "vikunja_agent_board.username" not in path.read_text(encoding="utf-8"), path


def test_the_board_clerk_is_the_vikunja_clerk_tier():
    defaults = _vikunja_defaults()
    expression = _fact_task(
        ROOT / "roles/vikunja/tasks/agent_boards.yml", "vikunja_agent_boards_clerk"
    )["ansible.builtin.set_fact"]["vikunja_agent_boards_clerk"]
    rendered = _render(expression, defaults)
    assert rendered["username"] == "svc-agent-clerk"
    assert rendered["password_field"] == "vikunja_agent_clerk_password"
    assert _render(expression, {"vikunja_agent_tiers": []}) == {}


# --- 6: the board id map -----------------------------------------------------------


def test_the_board_project_id_prefers_the_created_project():
    expression = _fact_task(
        ROOT / "roles/vikunja/tasks/agent_board_one.yml", "vikunja_agent_board_project_id"
    )["ansible.builtin.set_fact"]["vikunja_agent_board_project_id"]
    created = _render(
        expression,
        {"vikunja_agent_board_created": {"json": {"id": 5}}, "vikunja_agent_board_project": {}},
    )
    existing = _render(
        expression,
        {"vikunja_agent_board_created": {"skipped": True}, "vikunja_agent_board_project": {"id": 7}},
    )
    assert created == 5
    assert existing == 7


def test_the_board_id_map_accumulates_the_resolved_ids():
    expression = _fact_task(
        ROOT / "roles/vikunja/tasks/agent_board_one.yml", "vikunja_agent_board_ids"
    )["ansible.builtin.set_fact"]["vikunja_agent_board_ids"]
    rendered = _render(
        expression,
        {
            "vikunja_agent_board_ids": {"nightly": 11},
            "vikunja_agent_board": {"role": "scout"},
            "vikunja_agent_board_project_id": 12,
        },
    )
    assert rendered == {"nightly": 11, "scout": 12}
