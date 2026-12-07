"""Per-bucket IAM selection and bucket-safety contracts."""

import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles" / "object_storage"
DEFAULTS = ROLE / "defaults" / "main" / "00-core.yml"
IAM_DEFAULTS = ROLE / "defaults" / "main" / "10-iam.yml"
IAM = ROLE / "tasks" / "iam.yml"
BUCKET_IAM = ROLE / "tasks" / "iam_bucket.yml"
BUCKET_IAM_ROLE = ROLE / "tasks" / "iam_bucket_role.yml"
BUCKET_TASKS = ROLE / "tasks" / "buckets.yml"


def _task(tasks, name):
    for task in tasks:
        if task.get("name") == name:
            return task
        for key in ("block", "always", "rescue"):
            if key in task:
                try:
                    return _task(task[key], name)
                except AssertionError:
                    pass
    raise AssertionError(f"task {name!r} not found")


def _buckets():
    return yaml.safe_load(DEFAULTS.read_text(encoding="utf-8"))["object_storage_default_buckets"]


class BucketRoleSelection(unittest.TestCase):
    def test_existing_iam_buckets_are_flagged_for_the_legacy_credential_path(self):
        legacy = [bucket for bucket in _buckets() if bucket.get("iam_legacy_path")]
        self.assertEqual(len(legacy), 10)
        self.assertNotIn("raw-event-archive", [bucket["name"] for bucket in legacy])
        self.assertNotIn("splunk-addons", [bucket["name"] for bucket in legacy])

    def test_raw_event_archive_rw_policy_cannot_delete_objects(self):
        bucket = next(bucket for bucket in _buckets() if bucket["name"] == "raw-event-archive")
        self.assertNotIn("s3:DeleteObject", bucket["iam_policy_actions"]["rw"])

    def test_splunk_addons_rw_policy_cannot_delete_objects(self):
        bucket = next(bucket for bucket in _buckets() if bucket["name"] == "splunk-addons")
        self.assertNotIn("s3:DeleteObject", bucket["iam_policy_actions"]["rw"])

    def test_nonlegacy_seed_path_uses_the_secrets_arrangement(self):
        tasks = yaml.safe_load(BUCKET_IAM_ROLE.read_text(encoding="utf-8"))
        seed = _task(tasks, "Seed the key pair and reconcile the endpoint, region and bucket name")
        path = seed["vars"]["openbao_secrets_seed_path"]
        self.assertIn("dryvist.homelab.secret_path", path)

    def test_arrangement_is_read_with_the_reader_approle(self):
        tasks = yaml.safe_load(IAM.read_text(encoding="utf-8"))
        read = _task(tasks, "Read the secrets arrangement for non-legacy RustFS credentials")
        self.assertEqual(read["community.hashi_vault.vault_kv2_get"]["auth_method"], "approle")

    def test_terrakube_is_reader_only_without_bucket_settings(self):
        bucket = next(bucket for bucket in _buckets() if bucket["name"] == "terrakube")
        self.assertEqual(bucket["iam_roles"], ["ro"])
        self.assertFalse({"policy", "versioning"} & bucket.keys())

    def test_pgbackrest_repository_bucket_is_unversioned_and_offsite_owner_managed(self):
        bucket = next(
            bucket for bucket in _buckets() if bucket["name"] == "dryvist-homelab-pgbackrest"
        )
        self.assertEqual(bucket["offsite_owner"], "pgbackrest")
        self.assertFalse({"policy", "versioning"} & bucket.keys())

    def test_bucket_ensure_does_not_recreate_or_configure_terrakube(self):
        tasks = yaml.safe_load(BUCKET_TASKS.read_text(encoding="utf-8"))
        create = _task(tasks, "Create missing default buckets")
        self.assertEqual(create["when"], "item.rc != 0")
        self.assertIn("create-bucket", create["ansible.builtin.command"]["cmd"])
        self.assertIn("selectattr('versioning', 'defined')", _task(tasks, "Read current versioning status")["loop"])
        self.assertIn("selectattr('policy', 'defined')", _task(tasks, "Read current bucket policy")["loop"])
        commands = [task.get("ansible.builtin.command", {}).get("cmd", "") for task in tasks]
        self.assertFalse(any("delete-bucket" in cmd or "s3 rm" in cmd for cmd in commands))

    def test_bucket_cli_failures_report_error_codes_never_stderr(self):
        tasks = yaml.safe_load(BUCKET_TASKS.read_text(encoding="utf-8"))
        check = _task(tasks, "Check which default buckets already exist")
        create = _task(tasks, "Create missing default buckets")
        check_report = _task(tasks, "Report failed default bucket checks")
        create_report = _task(tasks, "Report failed default bucket creation")

        self.assertIs(check["no_log"], True)
        self.assertIs(create["no_log"], True)
        self.assertEqual(check["register"], "object_storage_bucket_check")
        self.assertIs(check["failed_when"], False)
        self.assertEqual(create["register"], "object_storage_bucket_create")
        self.assertIs(create["failed_when"], False)
        self.assertNotIn("no_log", check_report)
        self.assertNotIn("no_log", create_report)
        for report in (
            check_report["vars"]["object_storage_bucket_check_errors"],
            create_report["vars"]["object_storage_bucket_create_errors"],
        ):
            self.assertIn("An error occurred [(]([A-Za-z0-9]{1,64})[)]", report)
            self.assertNotIn("regex_replace", report)

    def test_iam_loops_over_bucket_configs_and_selected_roles(self):
        task = _task(yaml.safe_load(IAM.read_text(encoding="utf-8")), "Resolve each bucket's configured credentials")
        self.assertEqual(task["loop"], "{{ object_storage_default_buckets }}")
        self.assertEqual(task["loop_control"]["loop_var"], "object_storage_iam_bucket_config")
        bucket_iam = yaml.safe_load(BUCKET_IAM.read_text(encoding="utf-8"))[0]
        self.assertEqual(
            bucket_iam["loop"],
            "{{ object_storage_iam_bucket_config.iam_roles | default(object_storage_iam_roles) }}",
        )

    def test_only_terrakube_and_langfuse_override_the_default_roles(self):
        roles = ["ro", "rw"]
        overrides = [bucket["name"] for bucket in _buckets() if bucket.get("iam_roles", roles) != roles]
        self.assertEqual(overrides, ["terrakube", "langfuse"])


if __name__ == "__main__":
    unittest.main()
