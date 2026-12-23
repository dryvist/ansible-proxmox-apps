# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""Behavior of the weekly guest upgrade's window gate and post-upgrade health check."""

import datetime
import os
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

import jinja2
import yaml

ROOT = Path(__file__).resolve().parents[1]
WINDOW_TASKS = yaml.safe_load((ROOT / "playbooks/tasks/guest-os-upgrade-window.yml").read_text(encoding="utf-8"))
VERIFY_TASK = yaml.safe_load((ROOT / "playbooks/tasks/guest-health-verify.yml").read_text(encoding="utf-8"))[0]
SNAPSHOT_TASKS = yaml.safe_load((ROOT / "playbooks/tasks/guest-health-snapshot.yml").read_text(encoding="utf-8"))
VARS = yaml.safe_load((ROOT / "inventory/group_vars/all/guest_os_upgrade.yml").read_text(encoding="utf-8"))


def window_open(moment, first_night=True, check_mode=False):
    """Render a guest's window expression with the controller clock fixed at `moment` (UTC)."""
    expression = WINDOW_TASKS[0]["ansible.builtin.set_fact"]["guest_os_upgrade_window_open"]
    env = jinja2.Environment()
    env.globals["now"] = lambda utc=False, fmt=None: moment
    env.filters["intersect"] = lambda a, b: [x for x in a if x in b]
    groups = VARS["guest_os_upgrade_first_night_groups"][:1] if first_night else []
    weekday = env.from_string(VARS["guest_os_upgrade_weekday"]).render(**VARS, group_names=groups)
    rendered = env.from_string(expression).render(
        **{**VARS, "guest_os_upgrade_weekday": weekday, "ansible_check_mode": check_mode})
    return rendered.strip() == "True"


def render_shell(task):
    return jinja2.Environment().from_string(task["ansible.builtin.shell"]["cmd"]).render()


STUBS = {
    "systemctl": 'printf "%s" "$STUB_FAILED"',
    "ss": 'printf "%s" "$STUB_SOCKETS"',
    "docker": 'printf "%s" "$STUB_CONTAINERS"',
}


class WindowGate(unittest.TestCase):
    def test_open_only_on_the_declared_weekday_and_hours(self):
        saturday = datetime.datetime(2026, 12, 19)  # a Saturday
        self.assertTrue(window_open(saturday.replace(hour=6)))
        self.assertTrue(window_open(saturday.replace(hour=12, minute=59)))
        self.assertFalse(window_open(saturday.replace(hour=5, minute=59)))
        self.assertFalse(window_open(saturday.replace(hour=13)))
        self.assertFalse(window_open(datetime.datetime(2026, 12, 20, 8)))  # Sunday
        self.assertFalse(window_open(datetime.datetime(2026, 12, 18, 8)))  # Friday

    def test_every_other_guest_has_the_same_hours_on_the_next_day(self):
        self.assertTrue(window_open(datetime.datetime(2026, 12, 20, 6), first_night=False))
        self.assertFalse(window_open(datetime.datetime(2026, 12, 19, 8), first_night=False))

    def test_a_check_run_is_never_outside_the_window(self):
        self.assertTrue(window_open(datetime.datetime(2026, 12, 16, 2), check_mode=True))


class HealthVerify(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        bindir = Path(self.tmp.name)
        for name, body in STUBS.items():
            path = bindir / name
            path.write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8")
            path.chmod(path.stat().st_mode | stat.S_IEXEC)
        self.bindir = bindir

    def verify(self, before, now):
        env = {
            "PATH": f"{self.bindir}:/usr/bin:/bin",
            "BEFORE_FAILED": before.get("failed", ""),
            "BEFORE_PORTS": before.get("ports", ""),
            "BEFORE_CONTAINERS": before.get("containers", ""),
            "STUB_FAILED": now.get("failed", ""),
            "STUB_SOCKETS": "".join(f"LISTEN 0 4096 {p} 0.0.0.0:*\n" for p in now.get("ports", [])),
            "STUB_CONTAINERS": "".join(f"{c}\n" for c in now.get("containers", [])),
        }
        done = subprocess.run(
            ["bash", "-c", render_shell(VERIFY_TASK)], env=env, capture_output=True, text=True, check=False
        )
        return done.returncode, done.stderr

    def test_a_guest_that_serves_what_it_served_passes(self):
        rc, _ = self.verify(
            {"ports": "0.0.0.0:80\n[::]:443", "containers": "web\ndb"},
            {"ports": ["0.0.0.0:80", "[::]:443", "127.0.0.1:9"], "containers": ["web", "db", "extra"]},
        )
        self.assertEqual(rc, 0)

    def test_a_socket_that_stopped_listening_fails(self):
        rc, err = self.verify({"ports": "0.0.0.0:80\n0.0.0.0:443"}, {"ports": ["0.0.0.0:80"]})
        self.assertEqual(rc, 1)
        self.assertIn("not-listening:0.0.0.0:443", err)

    def test_a_container_that_stopped_fails(self):
        rc, err = self.verify({"containers": "web\ndb"}, {"containers": ["web"]})
        self.assertEqual(rc, 1)
        self.assertIn("not-running:db", err)

    def test_a_new_failed_unit_fails_and_an_old_one_does_not(self):
        rc, err = self.verify({"failed": "old.service"}, {"failed": "old.service loaded failed failed Old\nnew.service loaded failed failed New\n"})
        self.assertEqual(rc, 1)
        self.assertIn("failed-unit:new.service", err)
        self.assertNotIn("old.service", err)

    def test_it_retries_for_the_declared_time(self):
        self.assertEqual(VERIFY_TASK["until"], "guest_health_verify.rc == 0")
        self.assertEqual(VERIFY_TASK["retries"], "{{ guest_os_upgrade_health_retries }}")
        self.assertGreaterEqual(VARS["guest_os_upgrade_health_retries"] * VARS["guest_os_upgrade_health_delay"], 120)


class HealthSnapshot(unittest.TestCase):
    def test_the_snapshot_reads_what_the_verification_compares(self):
        registered = [t["register"] for t in SNAPSHOT_TASKS if "register" in t]
        self.assertEqual(registered, ["guest_health_failed_before", "guest_health_ports_before", "guest_health_containers_before"])
        env = VERIFY_TASK["environment"]
        for name, register in (("BEFORE_FAILED", registered[0]), ("BEFORE_PORTS", registered[1]), ("BEFORE_CONTAINERS", registered[2])):
            self.assertEqual(env[name], "{{ %s.stdout }}" % register)

    def test_a_guest_with_failed_units_is_not_upgraded(self):
        guard = SNAPSHOT_TASKS[-1]
        self.assertIn("ansible.builtin.assert", guard)
        self.assertEqual(guard["ansible.builtin.assert"]["that"], "guest_health_failed_before.stdout_lines | length == 0")

    def test_every_read_runs_in_check_mode(self):
        for task in SNAPSHOT_TASKS[:3] + [VERIFY_TASK]:
            self.assertIs(task["check_mode"], False)
            self.assertIs(task["changed_when"], False)


if __name__ == "__main__":
    os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    unittest.main()
