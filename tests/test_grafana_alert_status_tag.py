"""The grafana_alert_status tag is opt-in, read-only and keeps the password out of logs."""

import unittest

import yaml

from health_probes_check_mode_support import role_file



class GrafanaAlertStatusTag(unittest.TestCase):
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
