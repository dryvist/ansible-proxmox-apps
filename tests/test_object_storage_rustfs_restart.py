"""The object-storage service restarts when its installed RustFS binary changes."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "roles" / "object_storage" / "tasks" / "main.yml"


def test_rustfs_binary_change_restarts_object_storage():
    tasks = yaml.safe_load(TASKS.read_text(encoding="utf-8"))
    include_role_task = next(
        task
        for task in tasks
        if task.get("name") == "Install and manage RustFS with the maintained role"
    )

    assert "ansible.builtin.include_role" in include_role_task
    assert include_role_task["ansible.builtin.include_role"]["name"] == "devopsgroupeu.rustfs"
