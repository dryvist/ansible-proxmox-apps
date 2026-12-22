"""stanza-create runs only when a configured pgBackRest repo lacks the stanza."""

import json

import pytest
import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

from health_probes_check_mode_support import REPO, _tasks_in


TASKS = list(_tasks_in(yaml.safe_load(
    (REPO / "roles/postgres/tasks/pgbackrest_stanza.yml").read_text(encoding="utf-8")
)))
BY_NAME = {task["name"]: task for task in TASKS}
READ = "Read which configured repos already hold the stanza"
CREATE = "Create the pgBackRest stanza in every configured repo"


def info(*codes):
    return json.dumps([{
        "name": "s",
        "backup": [],
        "repo": [{"key": key, "status": {"code": code}} for key, code in enumerate(codes, 1)],
        "status": {"code": 0},
    }])


@pytest.mark.parametrize(("stdout", "repo2", "creates"), [
    pytest.param(info(0), False, False, id="stanza-present"),
    pytest.param(info(2), False, False, id="stanza-present-without-backup"),
    pytest.param(info(1), False, True, id="stanza-missing"),
    pytest.param(info(99), False, True, id="repo-unreadable"),
    pytest.param(info(0, 1), True, True, id="new-repo2-lacks-stanza"),
    pytest.param(info(0, 0), True, False, id="both-repos-present"),
    pytest.param("[]", False, True, id="bare-list"),
    pytest.param("", False, True, id="empty-output"),
])
def test_stanza_create_runs_only_for_a_repo_without_it(stdout, repo2, creates):
    templar = Templar(DataLoader(), variables={
        "postgres_pgbackrest_stanza_info": {"stdout": stdout},
        "postgres_pgbackrest_repo2_enabled": repo2,
    })
    expression = trust_as_template("{{ " + BY_NAME[CREATE]["when"] + " }}")
    assert templar.template(expression) is creates


def test_the_repo_status_is_read_before_stanza_create():
    names = [task["name"] for task in TASKS]
    assert names.index(READ) < names.index(CREATE)
    assert BY_NAME[READ]["register"] == "postgres_pgbackrest_stanza_info"
