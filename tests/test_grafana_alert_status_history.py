"""Check alert-history grouping and credential logging policy."""

from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

from health_probes_check_mode_support import role_file

ROOT = Path(__file__).resolve().parents[1]
TASKS = role_file("roles/grafana_stack/tasks/alert_status.yml")


def _tasks(path):
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))


def _find(rel, name):
    def walk(items):
        for task in items or []:
            if task.get("name") == name:
                return task
            for key in ("block", "rescue", "always"):
                if key in task:
                    hit = walk(task[key])
                    if hit:
                        return hit
        return None

    hit = walk(_tasks(rel))
    if hit is None:
        raise AssertionError(f"task {name!r} not found in {rel}")
    return hit


def _render(expr, variables, wrap=True):
    templar = Templar(loader=DataLoader())
    templar.available_variables = variables
    text = "{{ " + expr + " }}" if wrap else expr
    return templar.template(trust_as_template(text))


def test_history_lines_count_each_rule_and_new_state():
    task = _find(TASKS, "Report the alert state history")
    variables = {
        "grafana_stack_alert_status_titles": {
            "json": [
                {"id": 1, "uid": "a", "title": "Disk full"},
                {"id": 2, "uid": "b", "title": "Host down"},
            ]
        },
        "grafana_stack_alert_status_history": {
            "json": [
                {"alertId": 1, "newState": "Alerting"},
                {"alertId": 1, "newState": "Normal"},
                {"alertId": 1, "newState": "Alerting"},
                {"alertId": 9, "newState": "NoData"},
            ]
        },
    }
    lines_text = _render(
        task["vars"]["grafana_stack_alert_status_history_lines_text"],
        variables,
        wrap=False,
    )
    lines = _render(
        task["ansible.builtin.debug"]["msg"]["history_lines"],
        {"grafana_stack_alert_status_history_lines_text": lines_text},
        wrap=False,
    )

    assert lines == [
        "Disk full Alerting=2",
        "Disk full Normal=1",
        "rule-9 NoData=1",
    ]


def test_uri_passwords_are_never_logged():
    uri_tasks = [
        task
        for task in _tasks(TASKS)
        if "ansible.builtin.uri" in task and "password" in task["ansible.builtin.uri"]
    ]

    assert uri_tasks
    assert all(task.get("no_log") is True for task in uri_tasks)
