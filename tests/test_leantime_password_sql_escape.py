# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""The Leantime database password is escaped as a MariaDB string literal.

Each backslash must double and each single quote must double. The role's own
set_fact task is rendered by ansible-playbook, so the test covers the real
expression, including how the template engine treats backslashes.
"""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "roles" / "leantime" / "tasks" / "database.yml"
PASSWORD = "a\\b'c"
EXPECTED = "a\\\\b''c"


def escape_task():
    for task in yaml.safe_load(TASKS.read_text(encoding="utf-8")):
        if task.get("name") == "Escape the database password as an SQL string literal":
            return task
    raise AssertionError("the escape task is missing from the leantime database tasks")


@unittest.skipUnless(shutil.which("ansible-playbook"), "ansible-playbook is not on PATH")
class LeantimePasswordSqlEscape(unittest.TestCase):
    def test_backslashes_and_quotes_double(self):
        task = dict(escape_task())
        task.pop("no_log", None)
        play = [
            {
                "hosts": "localhost",
                "gather_facts": False,
                "vars": {"leantime_db_password": PASSWORD},
                "tasks": [
                    task,
                    {
                        "name": "Report the escaped value",
                        "ansible.builtin.copy": {
                            "content": "{{ leantime_db_password_sql | to_json }}",
                            "dest": "{{ out_path }}",
                            "mode": "0600",
                        },
                    },
                ],
            }
        ]
        with tempfile.TemporaryDirectory() as tmp:
            playbook = Path(tmp) / "play.yml"
            out = Path(tmp) / "out.json"
            playbook.write_text(json.dumps(play), encoding="utf-8")
            subprocess.run(
                ["ansible-playbook", str(playbook), "-c", "local", "-i", "localhost,", "-e", f"out_path={out}"],
                cwd=tmp,
                check=True,
                capture_output=True,
                text=True,
                env={"PATH": __import__("os").environ["PATH"], "HOME": tmp, "ANSIBLE_LOCAL_TEMP": tmp},
            )
            self.assertEqual(json.loads(out.read_text(encoding="utf-8")), EXPECTED)


if __name__ == "__main__":
    unittest.main()
