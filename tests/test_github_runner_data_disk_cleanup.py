"""Pre-migration trees are removed only after fresh data-mount checks."""

from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
DATA_DISK = ROOT / "roles" / "github_runner" / "tasks" / "data_disk.yml"
TASKS = yaml.safe_load(DATA_DISK.read_text(encoding="utf-8"))


def iter_tasks(tasks):
    for task in tasks:
        if not isinstance(task, dict):
            continue
        yield task
        for section in ("block", "rescue", "always"):
            yield from iter_tasks(task.get(section, []))


def task_by_name(name):
    return next((task for task in iter_tasks(TASKS) if task.get("name") == name), None)


class GithubRunnerDataDiskCleanup(unittest.TestCase):
    def test_cleanup_rechecks_each_mount_and_requires_the_data_disk(self):
        mounts = {
            "/var/lib/docker": "github_runner_docker_cleanup_mount",
            "/var/lib/containerd": "github_runner_containerd_cleanup_mount",
        }

        for path, register in mounts.items():
            probe = task_by_name(f"Recheck {path} before reclaiming pre-migration trees")
            with self.subTest(path=path):
                self.assertIsNotNone(probe)
                self.assertEqual(
                    probe["ansible.builtin.command"]["cmd"],
                    f"findmnt -no TARGET,UUID --mountpoint {path}",
                )
                self.assertEqual(probe["register"], register)
                self.assertIs(probe["failed_when"], False)
                self.assertIs(probe["check_mode"], False)

        cleanup = task_by_name("Reclaim pre-migration trees once both data mounts are proven")
        self.assertIsNotNone(cleanup)
        self.assertEqual(
            cleanup["when"],
            [
                "github_runner_docker_cleanup_mount.rc == 0",
                "github_runner_docker_cleanup_mount.stdout.split() | length == 2",
                "github_runner_docker_cleanup_mount.stdout.split()[0] == '/var/lib/docker'",
                "github_runner_docker_cleanup_mount.stdout.split()[1] == github_runner_data_uuid.stdout | trim",
                "github_runner_containerd_cleanup_mount.rc == 0",
                "github_runner_containerd_cleanup_mount.stdout.split() | length == 2",
                "github_runner_containerd_cleanup_mount.stdout.split()[0] == '/var/lib/containerd'",
                "github_runner_containerd_cleanup_mount.stdout.split()[1] == github_runner_data_uuid.stdout | trim",
            ],
        )
        removal = next(
            task
            for task in iter_tasks(cleanup["block"])
            if task.get("ansible.builtin.file", {}).get("state") == "absent"
        )
        self.assertEqual(removal["ansible.builtin.file"]["path"], "{{ item }}")
        self.assertEqual(
            removal["loop"],
            [
                "/var/lib/docker.pre-datadisk",
                "/var/lib/containerd.pre-datadisk",
            ],
        )

    def test_docker_prune_remains_migration_only_and_skips_check_mode(self):
        migration_cleanup = task_by_name("Prune dangling Docker data")
        self.assertIsNotNone(migration_cleanup)
        self.assertEqual(migration_cleanup["when"], "not ansible_check_mode")
        parent = next(
            task
            for task in TASKS
            if migration_cleanup in list(iter_tasks(task.get("block", [])))
        )
        self.assertIn("github_runner_docker_mount.rc != 0", parent["when"])
        self.assertIn("github_runner_containerd_mount.rc != 0", parent["when"])


if __name__ == "__main__":
    unittest.main()
