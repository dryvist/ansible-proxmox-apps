# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""Contract for the standalone weekly Debian guest upgrade playbook."""

from pathlib import Path
import os
import subprocess
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
PLAYS = yaml.safe_load((ROOT / "playbooks/upgrade.yml").read_text(encoding="utf-8"))
SORT_PLAY = PLAYS[2]
UPGRADE_PLAYS = PLAYS[3:7]
NAME_PLAY = PLAYS[7]
SHARED = yaml.safe_load((ROOT / "playbooks/tasks/guest-os-upgrade.yml").read_text(encoding="utf-8"))


def _when(tasks, module):
    return [t.get("when", "") for t in tasks if module in t]


def _apt_task():
    block = next(t for t in SHARED if "block" in t)
    apt = next(t for t in block["block"] if "ansible.builtin.apt" in t)
    return block, apt


class WeeklyGuestUpgradeContract(unittest.TestCase):
    def test_brackets_the_run_with_the_inventory_load(self):
        self.assertEqual(PLAYS[1]["import_playbook"], "site/00-load-and-telemetry.yml")

    def test_every_run_upgrades_no_play_skips_a_schedule(self):
        self.assertFalse(any(p["hosts"] == "localhost" for p in UPGRADE_PLAYS))
        self.assertFalse(any("guest_os_upgrade_skip" in t.get("when", "") for t in SHARED))

    def test_targets_and_batch_sizes(self):
        stateless, guarded, vm, plane = UPGRADE_PLAYS
        for play in (stateless, guarded, vm):
            self.assertIn("!guest_os_upgrade_left_out", play["hosts"])
            self.assertEqual(play["max_fail_percentage"], 0)
        self.assertEqual(stateless["serial"], "10%")
        self.assertEqual(guarded["serial"], 1)
        self.assertEqual(vm["serial"], 1)
        self.assertIn("inventory_hostname == plane_host", _when(vm["tasks"], "ansible.builtin.meta"))
        self.assertIn("inventory_hostname != plane_host", _when(plane["tasks"], "ansible.builtin.meta"))
        for play in (stateless, guarded, vm, plane):
            self.assertIn(
                "tasks/guest-os-upgrade.yml",
                [t.get("ansible.builtin.import_tasks") for t in play["tasks"]],
            )

    def test_stateful_guests_are_in_their_own_serial_play_and_out_of_the_batches(self):
        stateless, guarded, _vm, _plane = UPGRADE_PLAYS
        named = [g for g in guarded["hosts"].split(":") if g and g[0] not in "&!"]
        self.assertGreaterEqual(len(named), 5)
        for group in ("zammad_group", "authelia_group", "openbao_group", "llm_router_group", "postgres_group"):
            self.assertIn(group, named)
        self.assertEqual(
            sorted(f"!{g}" for g in named),
            sorted(g for g in stateless["hosts"].split(":") if g.endswith("_group") and g.startswith("!")
                   and g[1:] in named),
        )
        self.assertIn("&lxc_containers", guarded["hosts"])

    def test_health_check_wraps_the_serial_plays_only(self):
        stateless, guarded, vm, plane = UPGRADE_PLAYS
        for play in (guarded, vm):
            self.assertIs(play["vars"]["guest_os_upgrade_health_check"], True)
        for play in (stateless, plane):
            self.assertNotIn("guest_os_upgrade_health_check", play.get("vars", {}))
        imports = {t["name"]: t for t in SHARED if "ansible.builtin.import_tasks" in t}
        self.assertEqual(imports["Record what the guest serves"]["ansible.builtin.import_tasks"], "guest-health-snapshot.yml")
        self.assertEqual(
            imports["Check that the guest serves what it served before"]["ansible.builtin.import_tasks"],
            "guest-health-verify.yml",
        )
        for task in imports.values():
            self.assertIn("guest_os_upgrade_health_check", task["when"])
        reboot_verify = [t for t in vm["tasks"] if t.get("ansible.builtin.import_tasks") == "tasks/guest-health-verify.yml"]
        self.assertEqual(len(reboot_verify), 1)

    def test_every_play_starts_with_the_window_gate(self):
        for play in UPGRADE_PLAYS:
            self.assertEqual(play["tasks"][0]["ansible.builtin.import_tasks"], "tasks/guest-os-upgrade-window.yml")

    def test_shared_steps_end_unowned_hosts_then_upgrade(self):
        ends = _when(SHARED, "ansible.builtin.meta")
        self.assertIn("ansible_facts.os_family != 'Debian'", ends)
        _block, apt = _apt_task()
        self.assertEqual(apt["ansible.builtin.apt"]["upgrade"], "dist")

    def test_distribution_upgrade_runs_async_and_waits_for_completion(self):
        block, apt = _apt_task()
        self.assertEqual(apt["ansible.builtin.apt"], {
            "update_cache": True, "upgrade": "dist", "autoremove": True,
        })
        self.assertEqual(apt["async"], 1800)
        self.assertEqual(apt["poll"], 0)
        self.assertEqual(apt["register"], "guest_os_upgrade_job")
        wait = block["block"][block["block"].index(apt) + 1]
        self.assertEqual(wait["ansible.builtin.async_status"]["jid"],
                         "{{ guest_os_upgrade_job.ansible_job_id }}")
        self.assertEqual(wait["register"], "guest_os_upgrade_status")
        self.assertEqual(wait["until"], "guest_os_upgrade_status.finished")
        self.assertGreaterEqual(wait["retries"] * wait["delay"], apt["async"])
        self.assertEqual(apt["environment"]["DEBIAN_FRONTEND"], "noninteractive")
        self.assertEqual(wait["environment"], {"DEBIAN_FRONTEND": "noninteractive"})

    def test_the_upgrade_holds_service_restarts_and_always_releases_the_hold(self):
        block, apt = _apt_task()
        self.assertEqual(apt["environment"]["NEEDRESTART_MODE"], "l")
        self.assertEqual(apt["environment"]["NEEDRESTART_SUSPEND"], "1")
        hold = block["block"][0]["ansible.builtin.copy"]
        self.assertEqual(hold["dest"], "/usr/sbin/policy-rc.d")
        self.assertIn("exit 101", hold["content"])
        self.assertEqual(block["always"][0]["ansible.builtin.file"],
                         {"path": "/usr/sbin/policy-rc.d", "state": "absent"})
        stale = SHARED[SHARED.index(block) - 1]["ansible.builtin.file"]
        self.assertEqual(stale, {"path": "/usr/sbin/policy-rc.d", "state": "absent"})
        restart = next(t for t in SHARED if t.get("name") == "Restart the services that run replaced files")
        self.assertEqual(restart["ansible.builtin.command"], "needrestart -r a -b")
        self.assertGreater(SHARED.index(restart), SHARED.index(block))

    def test_only_vms_reboot_and_the_plane_reboot_is_deferred(self):
        stateless, guarded, vm, plane = UPGRADE_PLAYS
        self.assertFalse(any("ansible.builtin.reboot" in t for t in stateless["tasks"] + guarded["tasks"]))
        self.assertTrue(any("ansible.builtin.reboot" in t for t in vm["tasks"]))
        shutdown = next(t for t in plane["tasks"] if "ansible.builtin.command" in t)
        self.assertEqual(shutdown["ansible.builtin.command"]["cmd"], "shutdown -r +2")

    def test_a_guest_is_left_out_by_its_inventory_group_and_named(self):
        inventory = {"all": {
            "vars": yaml.safe_load((ROOT / "inventory/group_vars/all/guest_os_upgrade.yml").read_text(encoding="utf-8")),
            "children": {
                "lxc_containers": {"hosts": {"gpu-guest": {}, "plain-guest": {}, "nixos-guest": {}}},
                "nvidia_gpu_group": {"hosts": {"gpu-guest": {}}},
                "nixos_guests": {"hosts": {"nixos-guest": {}}},
            },
        }}
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "ansible.cfg").touch()
            (Path(tmp) / "hosts.yml").write_text(yaml.safe_dump(inventory), encoding="utf-8")
            (Path(tmp) / "play.yml").write_text(yaml.safe_dump([SORT_PLAY, NAME_PLAY]), encoding="utf-8")
            done = subprocess.run(
                ["ansible-playbook", "-i", "hosts.yml", "play.yml"],
                cwd=tmp, capture_output=True, text=True, check=False,
                env={**os.environ, "ANSIBLE_CONFIG": f"{tmp}/ansible.cfg", "ANSIBLE_LOCAL_TEMP": tmp,
                     "ANSIBLE_NOCOLOR": "1"},
            )
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        named = done.stdout.split("Name each guest with its reason")[1].split("PLAY RECAP")[0]
        self.assertIn("gpu-guest: GPU guest, upgraded with the AI serving stack", named)
        self.assertIn("nixos-guest: NixOS guest", named)
        self.assertNotIn("plain-guest", named)


if __name__ == "__main__":
    unittest.main()
