# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""Which guests playbooks/upgrade.yml upgrades, leaves out and reports, run with ansible-playbook.

The plays and the task files are the real ones. Only guest-os-upgrade.yml, the
steps inside a guest, is replaced by a stub that fails for guests with `broken`.
"""

import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLAYS = yaml.safe_load((ROOT / "playbooks/upgrade.yml").read_text(encoding="utf-8"))
VARS = yaml.safe_load((ROOT / "inventory/group_vars/all/guest_os_upgrade.yml").read_text(encoding="utf-8"))
STUB = [
    {"name": "Fail a broken guest", "ansible.builtin.fail": {"msg": "stub failure"}, "when": "broken | default(false)"},
    {"name": "Pass the health check", "ansible.builtin.set_fact": {"guest_health_verify": {"rc": 0}}},
]


def run(groups, *args, broken=(), unreachable=()):
    """Run the plays against `groups` ({group: [hosts]}); returns (return code, upgraded hosts, output)."""
    today = datetime.now(timezone.utc).isoweekday()
    hosts = {host for members in groups.values() for host in members}
    inventory = {"all": {
        "vars": {**VARS, "ansible_connection": "local", "ansible_python_interpreter": "{{ ansible_playbook_python }}",
                 "guest_os_upgrade_window_weekday": today,
                 "guest_os_upgrade_window_start_hour": 0, "guest_os_upgrade_window_end_hour": 24},
        "children": {
            "lxc_containers": {"hosts": {host: {
                **({"broken": True} if host in broken else {}),
                **({"ansible_connection": "ssh", "ansible_host": "192.0.2.1"} if host in unreachable else {}),
            } for host in sorted(hosts)}},
            **{group: {"hosts": {host: {} for host in members}}
               for group, members in groups.items() if group != "lxc_containers"},
        },
    }}
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(ROOT / "playbooks/tasks", Path(tmp) / "tasks")
        (Path(tmp) / "tasks/guest-os-upgrade.yml").write_text(yaml.safe_dump(STUB), encoding="utf-8")
        isolated = Path(tmp) / "tasks/guest-os-upgrade-isolated.yml"
        isolated.write_text(isolated.read_text(encoding="utf-8").replace("timeout: 60", "timeout: 1"), encoding="utf-8")
        (Path(tmp) / "ansible.cfg").touch()
        (Path(tmp) / "hosts.yml").write_text(yaml.safe_dump(inventory), encoding="utf-8")
        (Path(tmp) / "play.yml").write_text(yaml.safe_dump([p for p in PLAYS if "hosts" in p]), encoding="utf-8")
        done = subprocess.run(
            ["ansible-playbook", "-i", "hosts.yml", "play.yml", *args],
            cwd=tmp, capture_output=True, text=True, check=False,
            env={**os.environ, "ANSIBLE_CONFIG": f"{tmp}/ansible.cfg", "ANSIBLE_LOCAL_TEMP": tmp,
                 "ANSIBLE_NOCOLOR": "1", "ANSIBLE_SSH_ARGS": "-o ConnectTimeout=1"},
        )
    parts = done.stdout.split("Record that the guest was upgraded]")[1:]
    upgraded = {host for part in parts for host in hosts if f"ok: [{host}]" in part.split("TASK [")[0]}
    return done.returncode, upgraded, done.stdout + done.stderr


def report(output):
    return output.split("Name the guests this run left out]")[1].split("PLAY RECAP")[0]


class GuestUpgradeIsolation(unittest.TestCase):
    def test_the_first_night_touches_only_its_groups_and_names_the_rest(self):
        code, upgraded, output = run({
            "glance_group": ["dash"], "lxc_containers": ["later"], "nvidia_gpu_group": ["gpu"], "openbao_group": ["vault"],
        })
        self.assertEqual((code, upgraded), (0, {"dash"}), output)
        self.assertIn("later: its window is ISO weekday", report(output))
        self.assertIn("gpu: GPU guest", report(output))
        self.assertIn("vault: core guest", report(output))
        self.assertNotIn("dash", report(output))

    def test_a_failed_or_unreachable_guest_stops_no_other_and_ends_the_run_red(self):
        code, upgraded, output = run(
            {"wall_group": ["a-broken", "b-gone", "c-good", "d-good"]}, broken=["a-broken"], unreachable=["b-gone"])
        self.assertEqual((code, upgraded), (2, {"c-good", "d-good"}), output)
        self.assertIn("2 guest(s) failed", report(output))
        self.assertIn("a-broken (Guest OS upgrade): stub failure", report(output))
        self.assertIn("b-gone (Guest OS upgrade)", report(output))

    def test_a_failed_member_holds_back_only_its_own_cluster(self):
        code, upgraded, output = run(
            {"llm_router_group": ["router-1", "router-2"], "zammad_group": ["tickets"]},
            "--check", broken=["router-1"])
        self.assertEqual((code, upgraded), (2, {"tickets"}), output)
        self.assertIn("router-2: router-1 failed in the same cluster", report(output))

    def test_a_run_that_upgrades_no_guest_is_red(self):
        code, upgraded, output = run({"lxc_containers": ["later"]})
        self.assertEqual((code, upgraded), (2, set()), output)
        self.assertIn("This run upgraded no guest", report(output))


if __name__ == "__main__":
    unittest.main()
