"""Tracker conventions: declared labels and kanban buckets, additive only."""

import re

from app_agent_helpers import (
    ROOT,
    _render,
    _task_tree,
    _uri_tasks,
    _vikunja_defaults,
    _when_text,
    _yaml,
)

LABEL_TITLES = ["epic", "needs-split", "needs-info", "from-untrusted", "operator-step"]
BUCKET_TITLES = ["Backlog", "Ready", "In progress", "Blocked", "Done"]
TASK_FILES = [
    ROOT / "roles/vikunja/tasks/tracker_labels.yml",
    ROOT / "roles/vikunja/tasks/tracker_board.yml",
    ROOT / "roles/vikunja/tasks/tracker_board_one.yml",
]
PROJECT_VIEWS_TASK = ROOT / "roles/vikunja/tasks/read_project_views.yml"


# --- 1: the declared labels ---------------------------------------------------


def test_the_five_label_titles_are_declared_in_order():
    labels = _vikunja_defaults()["vikunja_tracker_labels"]
    assert [row["title"] for row in labels] == LABEL_TITLES


def test_every_declared_label_has_a_hex_color_and_a_description():
    for row in _vikunja_defaults()["vikunja_tracker_labels"]:
        assert re.fullmatch(r"[0-9a-fA-F]{6}", row["hex_color"]), row
        assert len(row["description"]) > 0, row


# --- 2: the declared buckets --------------------------------------------------


def test_the_five_bucket_titles_are_declared_in_order():
    buckets = _vikunja_defaults()["vikunja_tracker_buckets"]
    assert [row["title"] for row in buckets] == BUCKET_TITLES


def test_only_ready_has_a_non_zero_limit_and_it_is_ten():
    limits = {row["title"]: row["limit"] for row in _vikunja_defaults()["vikunja_tracker_buckets"]}
    assert {title: limit for title, limit in limits.items() if limit != 0} == {"Ready": 10}


# --- 3: the declared names resolve against each other --------------------------


def test_default_done_and_rename_targets_are_declared_buckets():
    defaults = _vikunja_defaults()
    assert defaults["vikunja_tracker_default_bucket"] in BUCKET_TITLES
    assert defaults["vikunja_tracker_done_bucket"] in BUCKET_TITLES
    for new_title in defaults["vikunja_tracker_bucket_renames"].values():
        assert new_title in BUCKET_TITLES


# --- 4: the board project list renders from the agent project set ---------------


def test_board_projects_render_empty_when_the_agent_project_sets_are_undefined():
    expression = _vikunja_defaults()["vikunja_tracker_board_projects"]
    assert _render(expression, {}) == []


def test_board_projects_render_the_agent_domain_project_ids():
    expression = _vikunja_defaults()["vikunja_tracker_board_projects"]
    rendered = _render(expression, {"vikunja_agent_project_sets": {"domain": [7, 11]}})
    assert rendered == [7, 11]


def test_board_projects_add_the_acceptance_project_ids():
    expression = _vikunja_defaults()["vikunja_tracker_board_projects"]
    rendered = _render(expression, {"vikunja_agent_project_sets": {"domain": [7, 11], "acceptance": [11, 104]}})
    assert rendered == [7, 11, 104]


# --- 5: nothing in the three files deletes -------------------------------------


def test_no_new_task_file_uses_delete_or_state_absent():
    for path in TASK_FILES:
        assert "state: absent" not in path.read_text(encoding="utf-8"), path
        for task in _uri_tasks(path):
            assert task["ansible.builtin.uri"].get("method") != "DELETE", task["name"]


# --- 6: writes are gated and never run in check mode ----------------------------


def test_every_write_request_is_gated_and_none_runs_in_check_mode():
    for path in TASK_FILES:
        for task in _uri_tasks(path):
            uri = task["ansible.builtin.uri"]
            if uri.get("method") not in ("PUT", "POST"):
                continue
            assert "when" in task, task["name"]
            if uri.get("url", "").endswith("/login"):
                # A login creates no tracker state, but the reads it feeds only
                # work in check mode if the login runs there too.
                assert task.get("check_mode") is False, task["name"]
                continue
            assert "not ansible_check_mode" in _when_text(task), task["name"]
            assert task.get("check_mode") is not False, task["name"]


# --- 7: main.yml includes the conventions file; it runs labels first -------------------------


def test_main_yml_includes_both_convention_reconciles_labels_first():
    main = [t.get("ansible.builtin.include_tasks") for t in _task_tree(_yaml("roles/vikunja/tasks/main.yml"))]
    assert main.count("tracker_conventions.yml") == 1
    tasks = list(_task_tree(_yaml("roles/vikunja/tasks/tracker_conventions.yml")))
    includes = [t.get("ansible.builtin.include_tasks") for t in tasks]
    labels, board = includes.index("tracker_labels.yml"), includes.index("tracker_board.yml")
    assert labels < board
    for task in (tasks[labels], tasks[board]):
        assert "vikunja_tracker_conventions" in task.get("tags", []), task["name"]


# --- 8: every session the reconciles read through is registered -----------------


def test_every_login_is_registered_under_the_name_its_readers_use():
    for path, name in (
        (TASK_FILES[0], "vikunja_tracker_labels_login"),
        (TASK_FILES[1], "vikunja_tracker_board_logins"),
    ):
        logins = [t for t in _uri_tasks(path) if t["ansible.builtin.uri"]["url"].endswith("/login")]
        assert [t.get("register") for t in logins] == [name], path
    for path in TASK_FILES:
        text = path.read_text(encoding="utf-8")
        for used in set(re.findall(r"(vikunja_tracker_\w+_login)\.json", text)):
            assert used in ("vikunja_tracker_labels_login", "vikunja_tracker_board_login"), used


# --- 9: a board project is reconciled through the owner session that manages it --


def test_board_project_uses_the_owner_session_that_holds_admin_on_it():
    from jinja2.nativetypes import NativeEnvironment

    tasks = list(_task_tree(_yaml("roles/vikunja/tasks/tracker_board_one.yml")))
    probe, pick, stop = tasks[0], tasks[1], tasks[2]
    assert probe["ansible.builtin.uri"]["status_code"] == [200, 403, 404]
    assert probe["no_log"] is True and pick["no_log"] is True
    render = NativeEnvironment().from_string(pick["ansible.builtin.set_fact"]["vikunja_tracker_board_login"]).render
    manager, owner = {"json": {"token": "manager"}}, {"json": {"token": "owner"}}
    owned = {"status": 200, "x_max_permission": "2", "item": owner}
    for reads, expected in (
        ([{"status": 403, "item": manager}, owned], owner),
        ([{"status": 200, "x_max_permission": "0", "item": manager}, owned], owner),
        ([{"status": 403, "item": manager}, {"status": 404, "item": owner}], {}),
    ):
        assert render(vikunja_board_owner_reads={"results": reads}) == expected
    assert stop["when"] == "vikunja_tracker_board_login | length == 0"
    assert "ansible.builtin.fail" in stop


def test_tracker_board_uses_the_shared_project_views_read():
    path = TASK_FILES[2]
    tasks = _yaml(str(path))
    include = next(
        task
        for task in tasks
        if task.get("ansible.builtin.include_tasks") == "read_project_views.yml"
    )
    assert include["vars"]["vikunja_project_views_project_id"] == "{{ vikunja_tracker_board_project }}"
    assert include["vars"]["vikunja_project_views_login"] == "{{ vikunja_tracker_board_login }}"

    read = _uri_tasks(PROJECT_VIEWS_TASK)[0]
    assert read["register"] == "vikunja_project_views_read"
    assert read["changed_when"] is False
    assert read["check_mode"] is False
    assert read["no_log"] is True

    views = next(
        task
        for task in tasks
        if isinstance(task.get("ansible.builtin.set_fact"), dict)
        and "vikunja_board_views" in task["ansible.builtin.set_fact"]
    )
    assert views["ansible.builtin.set_fact"]["vikunja_board_views"] == "{{ vikunja_project_views_read }}"
