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

LABEL_TITLES = [
    "epic",
    "needs:split",
    "needs:info",
    "from:untrusted",
    "operator:step",
    "openhands:ready",
    "gpu:yes",
    "gpu:no",
    "check:stale",
    "check:duplicate",
    "check:priority",
    "coding:no",
    "dev-job",
    "dev-job:planned",
    "dev-job:validated",
    "dev-job:blocked",
    "review",
]
LABEL_RENAMES = {
    "needs-split": "needs:split",
    "needs-info": "needs:info",
    "from-untrusted": "from:untrusted",
    "operator-step": "operator:step",
    "openhands-ready": "openhands:ready",
}
BUCKET_TITLES = ["Backlog", "Ready", "In progress", "Blocked", "Done"]
TASK_FILES = [
    ROOT / "roles/vikunja/tasks/tracker_labels.yml",
    ROOT / "roles/vikunja/tasks/tracker_board.yml",
    ROOT / "roles/vikunja/tasks/tracker_board_one.yml",
]
PROJECT_VIEWS_TASK = ROOT / "roles/vikunja/tasks/read_project_views.yml"


# --- 1: the declared labels ---------------------------------------------------


def test_the_label_titles_are_declared_in_order():
    defaults = _vikunja_defaults()
    labels = defaults["vikunja_tracker_labels"]
    assert [row["title"] for row in labels] == LABEL_TITLES
    assert defaults["vikunja_tracker_label_renames"] == LABEL_RENAMES


def test_every_declared_label_has_a_hex_color_and_a_description():
    for row in _vikunja_defaults()["vikunja_tracker_labels"]:
        assert re.fullmatch(r"[0-9a-fA-F]{6}", row["hex_color"]), row
        assert len(row["description"]) > 0, row


def _label_fact(name, variables):
    # The last definition of labels_live predicts the rename after the API call.
    tasks = _yaml(str(TASK_FILES[0]))
    facts = [
        task["ansible.builtin.set_fact"][name]
        for task in tasks
        if name in task.get("ansible.builtin.set_fact", {})
    ]
    return _render(facts[-1], variables)


def _label_state(live, declared):
    variables = _vikunja_defaults() | {
        "vikunja_tracker_labels_live": live,
        "vikunja_tracker_labels": declared,
    }
    for name in ("vikunja_tracker_labels_rename_collisions", "vikunja_tracker_labels_to_rename"):
        variables[name] = _label_fact(name, variables)
    return variables


def test_old_label_is_renamed_in_place_and_check_mode_only_predicts_it():
    old = {"id": 180, "title": "openhands-ready", "hex_color": "abcdef", "description": "Keep this description."}
    target = {"title": "openhands:ready", "hex_color": "000000", "description": "Declared description."}
    tasks = _yaml(str(TASK_FILES[0]))
    rename = next(
        task for task in tasks
        if task.get("ansible.builtin.uri", {}).get("url", "").endswith("labels/{{ vikunja_tracker_label_old.id }}")
    )
    for check_mode in (False, True):
        variables = _label_state([old], [target]) | {"ansible_check_mode": check_mode, "vikunja_port": 3456}
        assert variables["vikunja_tracker_labels_rename_collisions"] == []
        assert variables["vikunja_tracker_labels_to_rename"] == [
            {"key": "openhands-ready", "value": "openhands:ready"}
        ]
        variables["item"] = variables["vikunja_tracker_labels_to_rename"][0]
        variables["vikunja_tracker_label_old"] = _render(rename["vars"]["vikunja_tracker_label_old"], variables)
        uri = rename["ansible.builtin.uri"]
        assert uri["method"] == "POST"
        assert _render(uri["url"], variables).endswith("/labels/180")
        assert {name: _render(value, variables) for name, value in uri["body"].items()} == {
            "id": 180,
            "title": "openhands:ready",
            "hex_color": "abcdef",
            "description": old["description"],
        }
        assert _render("{{ " + rename["when"] + " }}", variables) is (not check_mode)
        variables["vikunja_tracker_labels_live"] = _label_fact("vikunja_tracker_labels_live", variables)
        assert variables["vikunja_tracker_labels_live"] == [old | {"title": "openhands:ready"}]
        assert _label_fact("vikunja_tracker_labels_missing", variables) == []
        assert _label_fact("vikunja_tracker_label_ids", variables) == {"openhands:ready": 180}


def test_colliding_label_titles_fail_before_any_label_write():
    old, new = {"id": 180, "title": "openhands-ready"}, {"id": 181, "title": "openhands:ready"}
    variables = _label_state([old, new], [new])
    tasks = _yaml(str(TASK_FILES[0]))
    stop = next(task for task in tasks if "ansible.builtin.fail" in task)
    collisions = _render(stop["loop"], variables)
    assert collisions == [{"key": "openhands-ready", "value": "openhands:ready"}]
    assert variables["vikunja_tracker_labels_to_rename"] == []
    message = _render(stop["ansible.builtin.fail"]["msg"], variables | {"item": collisions[0]})
    assert "collision" in message and "openhands-ready" in message and "openhands:ready" in message
    assert stop.get("ignore_errors", False) is False
    for task in tasks:
        uri = task.get("ansible.builtin.uri", {})
        if uri.get("method") in ("POST", "PUT") and "/labels" in uri.get("url", ""):
            assert tasks.index(stop) < tasks.index(task)
    assert variables["vikunja_tracker_labels_live"] == [old, new]


def test_already_renamed_label_needs_no_rename_or_create():
    new = {"id": 180, "title": "openhands:ready", "hex_color": "abcdef", "description": "Existing label."}
    variables = _label_state([new], [new])
    assert variables["vikunja_tracker_labels_rename_collisions"] == []
    assert variables["vikunja_tracker_labels_to_rename"] == []
    assert _label_fact("vikunja_tracker_labels_missing", variables) == []
    assert _label_fact("vikunja_tracker_label_ids", variables) == {"openhands:ready": 180}


def test_the_catalog_task_gets_only_the_labels_it_lacks():
    tasks = _yaml(str(TASK_FILES[0]))
    loop = next(t["loop"] for t in tasks if t["name"] == "Put every declared label on the label catalog task")
    ids = {"vikunja_tracker_label_ids": {"a": 1, "b": 2}}
    for labels, expected in (([{"id": 1}], ["b"]), (None, ["a", "b"])):
        missing = _render(loop, ids | {"vikunja_tracker_label_catalog_task": {"id": 9, "labels": labels}})
        assert [row["key"] for row in missing] == expected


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
