"""Read-only checks must respect check mode."""

from pathlib import Path
import unittest

import yaml

from health_probes_check_mode_support import role_file


REPO = Path(__file__).resolve().parents[1]
READ_ONLY_PROBES = {
    "roles/opentofu_cli/tasks/main.yml": (
        "Record the installed OpenTofu version",
    ),
    "roles/mssql_docker/tasks/main.yml": (
        "Verify SQL Server is accepting connections",
    ),
}
STATE_CHANGING_MODULES = {
    "ansible.builtin.file",
    "ansible.builtin.systemd",
    "ansible.posix.mount",
    "community.general.filesystem",
    "community.docker.docker_container",
}


def iter_tasks(tasks):
    for task in tasks:
        if not isinstance(task, dict):
            continue
        yield task
        for section in ("block", "rescue", "always"):
            yield from iter_tasks(task.get(section, []))


def task_by_name(tasks, name):
    return next((task for task in iter_tasks(tasks) if task.get("name") == name), None)


def is_state_changing(task):
    if STATE_CHANGING_MODULES.intersection(task):
        return True
    command = task.get("ansible.builtin.command", {}).get("cmd", "")
    container_command = task.get("community.docker.docker_container_exec", {}).get("command", "")
    return command.startswith(
        (
            "cp ",
            "mv ",
            "docker system prune",
            "docker network connect ",
            "docker run ",
        )
    ) or container_command.startswith("ip route replace ")


class SandboxAndServiceCheckMode(unittest.TestCase):
    def test_read_only_probes_run_in_check_mode(self):
        for relative_path, task_names in READ_ONLY_PROBES.items():
            tasks = yaml.safe_load(role_file(relative_path).read_text(encoding="utf-8"))
            for name in task_names:
                with self.subTest(task=name, path=relative_path):
                    task = task_by_name(tasks, name)
                    self.assertIsNotNone(task, f"Task not found: {name}")
                    self.assertIs(task.get("check_mode"), False)


if __name__ == "__main__":
    unittest.main()
