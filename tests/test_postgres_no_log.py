"""Every postgres role task whose loop item or arguments carry a password sets no_log."""

import re

import yaml

from health_probes_check_mode_support import REPO


ROLE = REPO / "roles/postgres"
# Each record of these lists has a password field.
PASSWORD_LISTS = re.compile(r"\bpostgres_(?:managed_databases(?:_effective)?|readonly_logins)\b")
PASSWORD_VALUES = re.compile(r"\w*(?:password|secret_access_key|cipher_pass)\b")
ASSERT = "ansible.builtin.assert"


def _tasks(tasks, hidden=False):
    for task in tasks or []:
        no_log = task.get("no_log", hidden)
        for section in ("block", "rescue", "always"):
            yield from _tasks(task.get(section), no_log)
        if "block" not in task:
            yield task, no_log


def _carries_password(task):
    loop = str(task.get("loop", ""))
    # map(attribute=...) keeps one named field of each record.
    if PASSWORD_LISTS.search(loop) and "map(attribute=" not in loop:
        return True
    # A failed assert prints its expression, never the value.
    arguments = [
        value for key, value in task.items()
        if key not in ("name", "when", "loop", "register", ASSERT)
    ]
    return any(
        "{{" in text and PASSWORD_VALUES.search(expression)
        for text in _strings(arguments)
        for expression in re.findall(r"\{\{(.*?)\}\}", text, re.DOTALL)
    )


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from _strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from _strings(child)


def test_tasks_that_carry_a_password_set_no_log():
    files = sorted([*(ROLE / "tasks").rglob("*.yml"), *(ROLE / "handlers").glob("*.yml")])
    carrying = [
        (f"{path.relative_to(ROLE)}: {task['name']}", no_log)
        for path in files
        for task, no_log in _tasks(yaml.safe_load(path.read_text(encoding="utf-8")))
        if _carries_password(task)
    ]
    assert carrying
    assert [name for name, no_log in carrying if no_log is not True] == []
