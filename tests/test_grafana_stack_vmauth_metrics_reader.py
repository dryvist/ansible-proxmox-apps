"""The required vmauth metrics reader fails closed and verifies a live query."""

from pathlib import Path

import pytest
import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles/grafana_stack"
TASKS = yaml.safe_load((ROLE / "tasks/vmauth_token.yml").read_text(encoding="utf-8"))


def _task(name):
    return next(task for task in TASKS if task.get("name") == name)


@pytest.mark.parametrize(
    "required, token, accepted",
    [(False, "", True), (False, "token", True), (True, "", False), (True, "token", True)],
)
def test_required_reader_token_guard(required, token, accepted):
    task = _task("Require the vmauth metrics reader token when query verification is enabled")
    templar = Templar(
        loader=DataLoader(),
        variables={
            "grafana_stack_vmauth_metrics_reader_required": required,
            "grafana_stack_vmauth_metrics_reader_token": token,
        },
    )
    assert templar.evaluate_conditional(trust_as_template(task["ansible.builtin.assert"]["that"][0])) is accepted
    assert task["when"] == "grafana_stack_vmauth_enabled | bool"
    assert task["no_log"] is True


def test_metrics_query_verification_uses_the_required_reader_without_logging_data():
    verify = yaml.safe_load((ROLE / "tasks/verify.yml").read_text(encoding="utf-8"))
    deploy_block = verify[0]["block"]
    vmauth = next(task for task in deploy_block if task.get("name") == "Verify the vmauth quota route")
    query = next(
        task for task in vmauth["block"]
        if task.get("name") == "Verify vmauth answers an authorized metrics query"
    )

    assert query["ansible.builtin.uri"]["url"].endswith("/api/v1/query?query=up")
    assert query["ansible.builtin.uri"]["headers"]["Authorization"] == (
        "Bearer {{ grafana_stack_vmauth_metrics_reader_token }}"
    )
    assert query["ansible.builtin.uri"]["status_code"] == 200
    assert query["no_log"] is True
    assert query["when"] == "grafana_stack_vmauth_metrics_reader_required | bool"
