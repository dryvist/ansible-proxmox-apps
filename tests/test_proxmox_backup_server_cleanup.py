"""PBS scenario cleanup detaches its loop device and removes its backing file."""

from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCENARIO = ROOT / "molecule" / "proxmox_backup_server"
BACKING_FILE = "/var/tmp/molecule-datastore.img"


class ProxmoxBackupServerCleanup(unittest.TestCase):
    def test_cleanup_is_wired_to_molecule_and_handles_missing_instance(self):
        config = yaml.safe_load((SCENARIO / "molecule.yml").read_text(encoding="utf-8"))
        self.assertEqual(
            config["provisioner"]["playbooks"]["cleanup"],
            "${MOLECULE_PROJECT_DIRECTORY}/molecule/proxmox_backup_server/cleanup.yml",
        )
        sequence = config["scenario"]["test_sequence"]
        self.assertEqual(sequence[1:3], ["cleanup", "destroy"])
        self.assertEqual(sequence[-2:], ["cleanup", "destroy"])

        tasks = yaml.safe_load((SCENARIO / "cleanup.yml").read_text(encoding="utf-8"))[0]["tasks"]
        self.assertTrue(any(task.get("ansible.builtin.meta") == "end_host" for task in tasks))

    def test_cleanup_detaches_associated_devices_and_removes_scenario_artifacts(self):
        prepare = yaml.safe_load((SCENARIO / "prepare.yml").read_text(encoding="utf-8"))[0]["tasks"]
        self.assertTrue(
            any(
                task.get("ansible.builtin.command", {}).get("cmd")
                == f"truncate -s 4G {BACKING_FILE}"
                for task in prepare
            )
        )

        tasks = yaml.safe_load((SCENARIO / "cleanup.yml").read_text(encoding="utf-8"))[0]["tasks"]
        associated = next(
            task
            for task in tasks
            if task.get("name") == "Find loop devices attached to this run's datastore backing file"
        )
        self.assertEqual(
            associated["ansible.builtin.command"]["argv"],
            ["losetup", "--associated", BACKING_FILE],
        )
        self.assertEqual(associated.get("when"), "pbs_molecule_datastore_file.stat.exists")

        detach = next(task for task in tasks if task.get("name") == "Detach this run's datastore loop devices")
        self.assertEqual(detach["ansible.builtin.command"]["argv"][:2], ["losetup", "--detach"])
        backing_file = next(task for task in tasks if task.get("name") == "Remove this run's datastore backing file")
        self.assertEqual(backing_file["ansible.builtin.file"], {"path": BACKING_FILE, "state": "absent"})
        by_id_link = next(task for task in tasks if task.get("name") == "Remove the datastore by-id link")
        self.assertEqual(
            by_id_link["ansible.builtin.file"],
            {"path": "/dev/disk/by-id/molecule-datastore", "state": "absent"},
        )


if __name__ == "__main__":
    unittest.main()
