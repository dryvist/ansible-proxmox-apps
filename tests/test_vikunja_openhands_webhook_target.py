"""The declared task webhooks: OpenHands first, over the ingress route, then the Inbox row."""

from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

GROUP_VARS = Path(__file__).resolve().parents[1] / "inventory/group_vars/vikunja_group.yml"


def _rows(**extra):
    expr = yaml.safe_load(GROUP_VARS.read_text(encoding="utf-8"))["vikunja_task_webhooks"]
    templar = Templar(loader=DataLoader())
    templar.available_variables = {
        "vikunja_openhands_events_org_id": "org-1",
        "vikunja_openhands_project_id": 90,
        "groups": {"openhands_host": ["openhands"]},
        "hostvars": {"openhands": {"ansible_host": "guest.example.invalid"}},
        "ingress_domain": "proxy.example.invalid",
        "bao_apps_secrets": {"openhands_webhook_secret": "s"},
        **extra,
    }
    return templar.template(trust_as_template(expr))


def test_the_target_is_the_ingress_events_route_over_https():
    row = _rows()[0]
    assert row["target_url"] == "https://openhands.proxy.example.invalid/api/automation/v1/events/org-1/vikunja"
    assert "guest.example.invalid" not in row["target_url"]


def test_only_the_inbox_row_without_an_org_id_or_a_host():
    inbox = {
        "project_id": 40,
        "owner": "svc-mcp-rw",
        "target_url": "https://mcp.proxy.example.invalid/hooks/vikunja-task",
        "events": ["task.assignee.created"],
    }
    assert _rows()[1:] == [inbox]
    assert _rows(vikunja_openhands_events_org_id="") == [inbox]
    assert _rows(groups={"openhands_host": []}) == [inbox]
