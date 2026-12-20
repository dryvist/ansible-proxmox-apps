"""Contracts for local-state deployment and safe Technitium build replacement."""

import base64
from pathlib import Path
import unittest

from jinja2 import Environment
import yaml


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles" / "technitium_install"


def _task(tasks, name):
    return next(task for task in tasks if task.get("name") == name)


class TechnitiumUpgradeSafety(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.main = yaml.safe_load((ROLE / "tasks" / "main.yml").read_text(encoding="utf-8"))
        cls.upgrade = yaml.safe_load((ROLE / "tasks" / "upgrade.yml").read_text(encoding="utf-8"))
        cls.deploy = yaml.safe_load((ROLE / "tasks" / "deploy_app.yml").read_text(encoding="utf-8"))
        cls.download = yaml.safe_load((ROLE / "tasks" / "download_app.yml").read_text(encoding="utf-8"))
        cls.defaults = yaml.safe_load((ROLE / "defaults" / "main.yml").read_text(encoding="utf-8"))
        cls.dns_playbook = yaml.safe_load(
            (ROOT / "playbooks/site/02-dns-and-pipeline.yml").read_text(encoding="utf-8")
        )

    def test_fresh_install_skips_configured_login_until_credential_bootstrap(self):
        deploy = _task(self.main, "Deploy or upgrade Technitium when local state differs from the pin")
        default_login = _task(self.main, "Try login with default password")
        bootstrap = _task(self.main, "Bootstrap credentials (default password still active)")
        upgrade_tasks = _task(self.upgrade, "Deploy the pinned Technitium build from local state")["block"]
        configured_login = _task(upgrade_tasks, "Log in to the upgraded server")
        verify = _task(upgrade_tasks, "Confirm the upgraded server reports the pinned version")

        main_names = [task.get("name") for task in self.main]
        self.assertLess(main_names.index(deploy["name"]), main_names.index(default_login["name"]))
        self.assertLess(main_names.index(default_login["name"]), main_names.index(bootstrap["name"]))
        for task in (configured_login, verify):
            self.assertIn(
                "technitium_install_previous_build_path | default('') | length > 0",
                task["when"],
            )

        previous_build_guard = Environment().compile_expression(
            "technitium_install_previous_build_path | default('') | length > 0"
        )
        self.assertFalse(previous_build_guard(technitium_install_previous_build_path=""))
        self.assertTrue(previous_build_guard(technitium_install_previous_build_path="/opt/technitium/builds/15.3"))

    def test_installed_build_uses_the_unit_and_version_marker_not_the_api(self):
        unit = _task(self.main, "Check for the Technitium DNS systemd unit")
        marker = _task(self.main, "Check the installed Technitium version marker")
        decision = _task(self.main, "Decide whether the pinned Technitium build needs deployment")
        deploy = _task(self.main, "Deploy or upgrade Technitium when local state differs from the pin")

        self.assertEqual(unit["ansible.builtin.stat"]["path"], "/etc/systemd/system/dns.service")
        self.assertEqual(marker["ansible.builtin.stat"]["path"], "{{ technitium_install_version_marker }}")
        condition = decision["ansible.builtin.set_fact"]["technitium_install_deployment_required"]
        self.assertIn("technitium_install_dns_unit_file.stat.exists", condition)
        self.assertIn("technitium_install_version_marker_stat.stat.exists", condition)
        self.assertIn("technitium_install_app_version", condition)
        self.assertNotIn("technitium_install_check", condition)
        self.assertNotIn("api_url", condition)
        self.assertEqual(deploy["when"], "technitium_install_deployment_required | bool")

        templating = Environment()
        templating.filters["b64decode"] = lambda value: base64.b64decode(value).decode()
        rendered = templating.from_string(condition).render(
            technitium_install_dns_unit_file={"stat": {"exists": True}},
            technitium_install_version_marker_stat={"stat": {"exists": True}},
            technitium_install_version_marker_content={
                "content": base64.b64encode(self.defaults["technitium_install_app_version"].encode()).decode(),
            },
            technitium_install_app_version=self.defaults["technitium_install_app_version"],
            technitium_install_check={"status": -1},
        )
        self.assertEqual(rendered.strip(), "False")

        install_play = _task(self.dns_playbook, "Install and bootstrap Technitium DNS server")
        self.assertEqual(install_play["serial"], 1)
        self.assertEqual(install_play["max_fail_percentage"], 0)

    def test_changed_build_is_staged_switched_restarted_then_checked_before_cleanup(self):
        deployment = _task(self.upgrade, "Deploy the pinned Technitium build from local state")
        block = deployment["block"]
        names = [task["name"] for task in block]
        download = _task(block, "Download and verify the pinned Technitium app build")
        prepare = _task(block, "Prepare the versioned Technitium app build")
        switch = _task(block, "Atomically switch to the pinned Technitium build")
        restart = _task(block, "Enable and restart Technitium DNS for the changed build")
        wait = _task(block, "Wait for Technitium after the build restart")
        backup = _task(block, "Back up Technitium DNS data before switching builds")
        stop_before_backup = _task(block, "Stop Technitium before backing up DNS data")
        login = _task(block, "Log in to the upgraded server")
        verify = _task(block, "Confirm the upgraded server reports the pinned version")
        marker = _task(block, "Record the healthy Technitium build version")
        cleanup = _task(self.upgrade, "Remove the previous versioned Technitium build after health succeeds")

        self.assertLess(names.index(download["name"]), names.index(prepare["name"]))
        self.assertEqual(prepare["ansible.builtin.include_tasks"], "deploy_app.yml")
        self.assertEqual(switch["ansible.builtin.command"]["argv"][:2], ["mv", "-Tf"])
        self.assertEqual(restart["ansible.builtin.systemd_service"]["state"], "restarted")
        self.assertNotEqual(restart["ansible.builtin.systemd_service"]["state"], "started")
        self.assertLess(names.index(switch["name"]), names.index(restart["name"]))
        self.assertLess(names.index(restart["name"]), names.index(wait["name"]))
        self.assertLess(names.index(stop_before_backup["name"]), names.index(backup["name"]))
        self.assertEqual(stop_before_backup["ansible.builtin.systemd_service"]["state"], "stopped")
        self.assertLess(names.index(backup["name"]), names.index(switch["name"]))
        self.assertIn(
            "technitium_install_previous_build_path | default('') | length > 0",
            backup["when"],
        )
        self.assertIn("not ansible_check_mode", backup["when"])
        self.assertEqual(backup["community.general.archive"]["path"], "{{ technitium_install_data_dir }}")
        self.assertEqual(backup["community.general.archive"]["mode"], "0600")
        backup_path = deployment["vars"]["technitium_install_data_backup_path"]
        self.assertEqual(backup["community.general.archive"]["dest"], "{{ technitium_install_data_backup_path }}")
        self.assertIn("b64decode", backup_path)
        self.assertIn("unknown", backup_path)
        backup_directory = _task(block, "Ensure the Technitium backup directory exists before upgrade")
        self.assertEqual(backup_directory["ansible.builtin.file"]["mode"], "0700")
        self.assertEqual(self.defaults["technitium_install_backup_dir"], "/var/backups/technitium")
        self.assertLess(names.index(wait["name"]), names.index(marker["name"]))
        self.assertLess(names.index(wait["name"]), names.index(login["name"]))
        self.assertLess(names.index(login["name"]), names.index(verify["name"]))
        self.assertLess(names.index(verify["name"]), names.index(marker["name"]))
        self.assertTrue(login["no_log"])
        self.assertTrue(verify["no_log"])

        rescue = deployment["rescue"]
        restore_data = _task(rescue, "Restore the pre-upgrade Technitium data")
        finish_restore = _task(restore_data["always"], "Finish restored data cleanup and restart DNS")
        rollback_restart = _task(finish_restore["always"], "Restart Technitium on the restored build")
        self.assertIn(
            "technitium_install_upgrade_service_stopped | default(false) | bool",
            " ".join(rollback_restart["when"]),
        )
        rescue_names = [task["name"] for task in rescue]
        self.assertLess(
            rescue_names.index("Atomically restore the previous Technitium build link"),
            rescue_names.index(restore_data["name"]),
        )
        self.assertLess(rescue_names.index(restore_data["name"]), rescue_names.index(
            "Report the failed Technitium build deployment"
        ))
        self.assertGreater(self.upgrade.index(cleanup), self.upgrade.index(deployment))
        self.assertGreater(self.upgrade.index(
            _task(self.upgrade, "Remove the legacy Technitium app directory after health succeeds")
        ), self.upgrade.index(deployment))
        self.assertIn("technitium_install_app_version", marker["ansible.builtin.copy"]["content"])

        extraction = _task(self.deploy, "Extract the Technitium app distribution")
        self.assertIn(".staging", extraction["ansible.builtin.unarchive"]["dest"])
        self.assertIn("technitium_install_staging_directory is changed", " ".join(extraction["when"]))
        self.assertIn("technitium_install_staging_cleanup is changed", " ".join(extraction["when"]))
        self.assertIn("technitium_install_app_download is changed", " ".join(extraction["when"]))
        self.assertIn("checksum", self.download[0]["ansible.builtin.get_url"])

    def test_pinned_version_has_a_recorded_mirror_digest(self):
        version = self.defaults["technitium_install_app_version"]
        digests = self.defaults["technitium_install_app_sha256s"]
        self.assertIn(
            version,
            digests,
            "Re-seed artifacts/technitium/ from the official image, run "
            "`sha256sum <seeded-tarball>` on the mirrored archive, then add its "
            "64-hex output under this version in roles/technitium_install/defaults/main.yml.",
        )
        self.assertRegex(digests[version], r"^[0-9a-f]{64}$")

    def test_gatus_declares_an_http_probe_for_each_dns_tagged_guest(self):
        targets = yaml.safe_load((ROOT / "inventory/load_tofu/monitor_targets.yml").read_text(encoding="utf-8"))
        probe = _task(targets, "Build HTTP health targets — Technitium DNS API")
        self.assertEqual(probe["loop"], "{{ monitor_targets_guests | dict2items }}")
        self.assertIn("'dns' in", probe["when"])
        environment = Environment()
        condition = environment.compile_expression(probe["when"])
        self.assertTrue(condition(item={"value": {"tags": ["dns"]}}))
        self.assertFalse(condition(item={"value": {"tags": ["vm"]}}))
        values = probe["ansible.builtin.set_fact"]["monitor_targets_http"]
        self.assertIn("technitium-api-", values)
        self.assertIn("monitor_targets_technitium_api_port", values)
        self.assertIn("[200, 301, 302]", values)
        rendered = environment.from_string(values).render(
            monitor_targets_http=[],
            monitor_targets_technitium_api_port=5380,
            item={"key": "mt-technitium", "value": {"hostname": "mt-technitium"}},
            tofu_data={"domain": "example.test"},
        )
        self.assertEqual(yaml.safe_load(rendered), [{
            "name": "technitium-api-mt-technitium",
            "fqdn": "mt-technitium.example.test",
            "port": 5380,
            "path": "/",
            "expect_status": [200, 301, 302],
            "group": "service",
        }])

    def test_data_rollback_is_gated_on_a_written_backup_archive(self):
        deployment = _task(self.upgrade, "Deploy the pinned Technitium build from local state")
        rescue = deployment["rescue"]
        restore = _task(rescue, "Restore the pre-upgrade Technitium data")
        restore_tasks = restore["block"]
        extract = _task(restore_tasks, "Extract the pre-upgrade Technitium data to staging")
        preserve = _task(restore_tasks, "Move the failed Technitium data path aside after restore extraction")
        install = _task(restore_tasks, "Move restored Technitium data into place")
        finish = _task(restore["always"], "Finish restored data cleanup and restart DNS")
        remove = _task(finish["block"], "Remove the failed Technitium data copy after restore succeeds")
        rollback_restart = _task(finish["always"], "Restart Technitium on the restored build")

        restore_names = [task["name"] for task in restore_tasks]
        self.assertLess(restore_names.index(extract["name"]), restore_names.index(preserve["name"]))
        self.assertLess(restore_names.index(extract["name"]), restore_names.index(install["name"]))
        self.assertEqual(extract["ansible.builtin.unarchive"]["dest"], "{{ technitium_install_data_restore_staging_dir }}")
        self.assertEqual(preserve["ansible.builtin.command"]["argv"][:2], ["mv", "-T"])
        self.assertEqual(install["ansible.builtin.command"]["argv"][:2], ["mv", "-T"])
        self.assertEqual(
            remove["ansible.builtin.file"]["path"],
            "{{ technitium_install_data_failed_path }}",
        )
        self.assertIn(
            "technitium_install_data_restore_complete | default(false) | bool",
            remove["when"],
        )
        self.assertIn("dns.service", rollback_restart["ansible.builtin.systemd_service"]["name"])

        for task in (extract, preserve, install):
            self.assertEqual(task["when"][0], "technitium_install_data_backup is defined")
            self.assertIn("technitium_install_data_backup is changed", task["when"])
            self.assertIn("not ansible_check_mode", task["when"])

        always_names = [task["name"] for task in deployment["always"]]
        self.assertTrue(any("staging directory" in name for name in always_names))
        self.assertTrue(any("tarball" in name for name in always_names))


if __name__ == "__main__":
    unittest.main(verbosity=2)
