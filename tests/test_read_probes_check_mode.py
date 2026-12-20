"""Read-only probes consumed by later tasks run in check mode."""

from pathlib import Path
import unittest

import yaml


REPO = Path(__file__).resolve().parents[1]
PROBES = (
    (
        "roles/ssh_ca_trust/tasks/main.yml",
        "Fetch the CA public key from OpenBao",
        "ansible.builtin.uri",
    ),
    (
        "roles/technitium_install/tasks/main.yml",
        "Check for the Technitium DNS systemd unit",
        "ansible.builtin.stat",
    ),
)


class ReadProbesCheckMode(unittest.TestCase):
    def test_registered_read_probes_run_in_check_mode(self):
        for relative_path, task_name, module in PROBES:
            with self.subTest(task=task_name):
                tasks = yaml.safe_load((REPO / relative_path).read_text(encoding="utf-8"))
                task = next((task for task in tasks if task.get("name") == task_name), None)

                self.assertIsNotNone(task, f"Task not found: {task_name}")
                self.assertIn(module, task)
                self.assertIs(task.get("check_mode"), False)

    def test_technitium_unit_probe_runs_in_every_mode(self):
        tasks = yaml.safe_load(
            (REPO / "roles/technitium_install/tasks/main.yml").read_text(encoding="utf-8")
        )
        task_name = "Check for the Technitium DNS systemd unit"
        task = next((task for task in tasks if task.get("name") == task_name), None)

        self.assertIsNotNone(task, f"Task not found: {task_name}")
        self.assertNotIn("when", task)


if __name__ == "__main__":
    unittest.main()
