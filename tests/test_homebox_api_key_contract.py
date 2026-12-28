"""Homebox publishes its API key to the configured OpenBao destination."""

from pathlib import Path
import re
import unittest

import yaml

from ansible import constants as C

REPO = Path(__file__).resolve().parents[1]
# The role comes from the installed jacobpevans.homebox collection
# (`python3 scripts/install_galaxy_requirements.py`), like secrets_collection_support.py.
ROLE = next(
    path
    for path in (
        Path(entry).expanduser() / "ansible_collections/jacobpevans/homebox/roles/homebox"
        for entry in C.COLLECTIONS_PATHS
    )
    if path.is_dir()
)
DEFAULTS = yaml.safe_load(
    (ROLE / "defaults/main.yml").read_text(encoding="utf-8")
)
VARS = yaml.safe_load(
    (REPO / "inventory/group_vars/homebox_group.yml").read_text(encoding="utf-8")
)
ROLE_TASKS = yaml.safe_load(
    (ROLE / "tasks/main.yml").read_text(encoding="utf-8")
)
API_KEY_TASKS = yaml.safe_load(
    (ROLE / "tasks/api_key.yml").read_text(encoding="utf-8")
)
SECRET_WORDS = re.compile(r"password|token")


def is_assert(task):
    return "ansible.builtin.assert" in task


class HomeboxAPIKeyContract(unittest.TestCase):
    def test_publish_task_uses_role_openbao_destination_defaults(self):
        task = next(
            task
            for task in API_KEY_TASKS
            if task["name"] == "Publish the freshly minted Homebox service API key to OpenBao"
        )
        task_text = yaml.safe_dump(task)
        self.assertIn("homebox_api_key_openbao_path", task_text)
        self.assertIn("homebox_api_key_openbao_field", task_text)
        self.assertEqual(DEFAULTS["homebox_api_key_openbao_path"], "homebox/main/rw")
        self.assertEqual(DEFAULTS["homebox_api_key_openbao_field"], "API_KEY")

    def test_publish_flag_is_off_by_default_and_on_for_homebox(self):
        self.assertIs(DEFAULTS["homebox_api_key_publish_openbao"], False)
        self.assertIs(VARS["homebox_api_key_publish_openbao"], True)

    def test_secret_handling_tasks_suppress_logs(self):
        # Asserts only test presence and must stay visible, because no_log
        # would hide their fail_msg. Every other task that names a token or a
        # password needs no_log.
        checked = []
        for task in API_KEY_TASKS:
            name = task["name"]
            with self.subTest(task=name):
                if is_assert(task):
                    self.assertIsNot(task.get("no_log"), True)
                    continue
                if SECRET_WORDS.search(yaml.safe_dump(task).lower()):
                    checked.append(name)
                    self.assertIs(task.get("no_log"), True)
        # Non-vacuous: the login, list, OpenBao read, mint and publish tasks
        # all name a token or password, so at least these must be checked.
        self.assertGreaterEqual(len(checked), 5)

    def test_main_includes_api_key_tasks_behind_publish_flag_and_check_mode(self):
        includes = [
            task
            for task in ROLE_TASKS
            if isinstance(task.get("ansible.builtin.include_tasks"), dict)
            and task["ansible.builtin.include_tasks"].get("file") == "api_key.yml"
        ]
        self.assertEqual(len(includes), 1)
        include = includes[0]
        self.assertEqual(
            include["ansible.builtin.include_tasks"]["apply"]["tags"], ["homebox"]
        )
        self.assertIn("homebox", include.get("tags", []))
        self.assertEqual(
            include.get("when"),
            ["homebox_api_key_publish_openbao | bool", "not ansible_check_mode"],
        )

    def test_mint_and_publish_report_changed(self):
        # uri reports ok on a POST; both tasks run only when they write.
        for name in (
            "Mint the Homebox service API key",
            "Publish the freshly minted Homebox service API key to OpenBao",
        ):
            task = next(task for task in API_KEY_TASKS if task["name"] == name)
            with self.subTest(task=name):
                self.assertIs(task.get("changed_when"), True)
                self.assertIn("when", task)


if __name__ == "__main__":
    unittest.main()
