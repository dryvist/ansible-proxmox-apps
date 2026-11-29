"""The OpenHands webhook row targets the guest's own address, never the proxy's ingress name."""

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


def test_the_target_is_the_guest_address_over_plain_http():
    (row,) = _rows()
    assert row["target_url"] == "http://guest.example.invalid:443/api/automation/v1/events/org-1/vikunja"
    assert "proxy.example.invalid" not in row["target_url"]


def test_no_row_without_an_org_id_or_a_host():
    assert _rows(vikunja_openhands_events_org_id="") == []
    assert _rows(groups={"openhands_host": []}) == []
