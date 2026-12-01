"""The grafana_stack_restart tag recreates the stack only when asked for by name."""

from pathlib import Path
import unittest

import yaml

MAIN = Path(__file__).resolve().parents[1] / "roles" / "grafana_stack" / "tasks" / "main.yml"


class GrafanaStackRestartTag(unittest.TestCase):
    def test_restart_task_is_opt_in_and_recreates(self):
        tasks = yaml.safe_load(MAIN.read_text())
        restart = [t for t in tasks if "grafana_stack_restart" in t.get("tags", [])]
        self.assertEqual(len(restart), 1)
        task = restart[0]
        self.assertEqual(task["tags"], ["never", "grafana_stack_restart"])
        self.assertEqual(task["when"], "'grafana_stack_restart' in ansible_run_tags")
        compose = task["community.docker.docker_compose_v2"]
        self.assertEqual(compose["recreate"], "always")
        self.assertEqual(compose["project_src"], "{{ grafana_stack_data_dir }}")


if __name__ == "__main__":
    unittest.main()
