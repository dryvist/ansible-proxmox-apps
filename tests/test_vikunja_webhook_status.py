"""The project webhook status report runs only on its tag and never shows a secret."""

from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

ROLE = Path(__file__).resolve().parents[1] / "roles/vikunja"
REPORT = "Report the project webhooks and Vikunja's webhook log lines"


def _tasks(name):
    return yaml.safe_load((ROLE / "tasks" / name).read_text(encoding="utf-8"))


def test_the_status_include_runs_only_on_its_tag():
    (include,) = [t for t in _tasks("main.yml") if t.get("name", "").startswith("Report the declared project webhooks")]
    assert include["tags"] == ["never", "vikunja_webhook_status"]
    assert include["ansible.builtin.include_tasks"]["apply"]["tags"] == ["vikunja_webhook_status"]


def test_the_only_post_is_the_login():
    posts = [t["name"] for t in _tasks("webhook_status.yml")
             if t.get("ansible.builtin.uri", {}).get("method", "GET") != "GET"]
    assert posts == ["Log in as each webhook owner"]


def test_the_report_hides_secret_fields_and_keeps_the_webhook_rows():
    (task,) = [t for t in _tasks("webhook_status.yml") if t["name"] == REPORT]
    templar = Templar(loader=DataLoader())
    templar.available_variables = {
        "_vikunja_status_webhooks": {"results": [{"json": [
            {"id": 7, "target_url": "http://receiver/events", "events": ["task.updated"],
             "secret": "s3cret", "basic_auth_password": "pw", "created": "2026-11-29T14:15:00Z"},
        ]}]},
        "_vikunja_status_journal": {"stdout_lines": ["ERROR Could not send Webhook: timeout", "noise"]},
    }
    msg = {k: templar.template(trust_as_template(v)) for k, v in task["ansible.builtin.debug"]["msg"].items()}
    assert msg["webhooks"] == [{"id": 7, "target_url": "http://receiver/events", "events": ["task.updated"],
                                "created": "2026-11-29T14:15:00Z"}]
    assert msg["journal"] == ["ERROR Could not send Webhook: timeout"]
