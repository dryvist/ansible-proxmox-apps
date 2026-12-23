"""The grafana_stack_restart tag recreates the stack only when asked for by name."""

from pathlib import Path
import unittest

import yaml

from health_probes_check_mode_support import role_file

REPO = Path(__file__).resolve().parents[1]


class GrafanaStackRestartTag(unittest.TestCase):
    def test_play_includes_restart_only_on_request(self):
        playbook = yaml.safe_load((REPO / "playbooks/site/04e-grafana-stack.yml").read_text())
        play = next(p for p in playbook if p.get("hosts") == "grafana_group")
        block = next(t for t in play["tasks"] if t.get("block"))["block"]
        call = next(
            t for t in block
            if t.get("ansible.builtin.include_role", {}).get("tasks_from") == "restart"
        )
        self.assertEqual(call["tags"], ["never", "grafana_stack_restart"])
        self.assertEqual(call["when"], "'grafana_stack_restart' in ansible_run_tags")
        self.assertEqual(call["ansible.builtin.include_role"]["apply"]["tags"], ["grafana_stack_restart"])

    def test_restart_recreates_the_stack(self):
        tasks = yaml.safe_load((role_file("roles/grafana_stack/tasks/restart.yml")).read_text())
        compose = tasks[0]["community.docker.docker_compose_v2"]
        self.assertEqual(compose["recreate"], "always")
        self.assertEqual(compose["project_src"], "{{ grafana_stack_data_dir }}")


if __name__ == "__main__":
    unittest.main()
