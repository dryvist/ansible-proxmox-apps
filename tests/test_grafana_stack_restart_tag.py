"""The grafana_stack_restart tag recreates the stack only when asked for by name."""

import unittest

import yaml

from health_probes_check_mode_support import role_file



class GrafanaStackRestartTag(unittest.TestCase):
    def test_restart_recreates_the_stack(self):
        tasks = yaml.safe_load((role_file("roles/grafana_stack/tasks/restart.yml")).read_text())
        compose = tasks[0]["community.docker.docker_compose_v2"]
        self.assertEqual(compose["recreate"], "always")
        self.assertEqual(compose["project_src"], "{{ grafana_stack_data_dir }}")


if __name__ == "__main__":
    unittest.main()
