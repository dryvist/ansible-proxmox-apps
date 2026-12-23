"""The grafana_alert_status tag is opt-in, read-only and keeps the password out of logs."""

from pathlib import Path
import unittest

import yaml

from health_probes_check_mode_support import role_file

REPO = Path(__file__).resolve().parents[1]


class GrafanaAlertStatusTag(unittest.TestCase):
    def test_play_includes_alert_status_only_on_request(self):
        playbook = yaml.safe_load((REPO / "playbooks/site/04e-grafana-stack.yml").read_text())
        play = next(p for p in playbook if p.get("hosts") == "grafana_group")
        block = next(t for t in play["tasks"] if t.get("block"))["block"]
        call = next(
            t for t in block
            if t.get("ansible.builtin.include_role", {}).get("tasks_from") == "alert_status"
        )
        self.assertEqual(call["tags"], ["never", "grafana_alert_status"])
        self.assertEqual(call["when"], "'grafana_alert_status' in ansible_run_tags")

    def test_tasks_only_read_and_hide_the_password(self):
        tasks = yaml.safe_load((role_file("roles/grafana_stack/tasks/alert_status.yml")).read_text())
        for task in tasks:
            uri = task.get("ansible.builtin.uri")
            if uri:
                self.assertNotIn("method", uri)
                if "password" in uri:
                    self.assertTrue(task.get("no_log"))
        self.assertTrue(tasks[0].get("no_log"))


if __name__ == "__main__":
    unittest.main()
