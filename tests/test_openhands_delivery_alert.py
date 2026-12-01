"""The OpenHands event-delivery alert renders, pages at warning, and is provisioned."""

from pathlib import Path

import yaml
from jinja2 import Environment

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "roles/grafana_stack/templates/alerting/rules-openhands.yml.j2"


def _render(prometheus_url: str) -> dict:
    return yaml.safe_load(
        Environment().from_string(TEMPLATE.read_text()).render(
            grafana_stack_prometheus_url=prometheus_url,
            grafana_stack_alert_folder="Alerting",
            grafana_stack_alert_eval_interval="1m",
        )
    )


def test_rule_fires_on_any_refused_delivery() -> None:
    rule = _render("http://prometheus.example.test:9090")["groups"][0]["rules"][0]
    expr = rule["data"][0]["model"]["expr"]
    assert 'service="openhands-events@file"' in expr
    assert 'code=~"4..|5.."' in expr
    assert rule["data"][1]["model"]["conditions"][0]["evaluator"] == {"type": "gt", "params": [0]}
    assert rule["labels"] == {"severity": "warning"}
    assert rule["noDataState"] == "OK"


def test_rule_is_deleted_without_a_prometheus_datasource() -> None:
    rendered = _render("")
    assert rendered["groups"] is None
    assert rendered["deleteRules"] == [{"orgId": 1, "uid": "openhands-event-delivery-failed"}]


def test_rule_file_is_provisioned() -> None:
    tasks = yaml.safe_load((ROOT / "roles/grafana_stack/tasks/provisioning.yml").read_text())
    task = next(t for t in tasks if t["name"] == "Render grafana unified-alerting provisioning")
    assert "rules-openhands" in task["loop"]
