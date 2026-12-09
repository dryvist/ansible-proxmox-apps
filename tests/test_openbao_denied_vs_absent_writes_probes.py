"""Object storage and Technitium probe tests for denied-vs-absent writes.

Split from test_openbao_denied_vs_absent_writes.py to keep each file under the
per-file token budget.
"""

from pathlib import Path
import unittest

from openbao_denied_vs_absent_writes_support import (
    ROOT,
    _all,
    _cli,
    _find,
    _render,
)


class ObjectStorageProbes(unittest.TestCase):
    """head-bucket returns 403 and 404 with no rc-level distinction."""

    REL = ROOT / "roles/object_storage/tasks/buckets.yml"
    LIFECYCLE_REL = ROOT / "roles/object_storage/tasks/lifecycle.yml"
    CASES = [
        ("Read current versioning status", "object_storage_versioning_current", REL),
        (
            "Read current lifecycle configuration on managed buckets",
            "object_storage_lifecycle_current",
            LIFECYCLE_REL,
        ),
    ]

    def _fails(self, task_name, var, result, rel):
        return _all(_find(rel, task_name)["failed_when"], {var: result})

    def test_a_DENIED_probe_fails_every_site(self):
        for task_name, var, rel in self.CASES:
            with self.subTest(task=task_name):
                self.assertTrue(
                    self._fails(task_name, var, _cli(255, "An error occurred (403)"), rel)
                )

    def test_a_genuinely_absent_object_does_NOT_fail(self):
        for task_name, var, rel in self.CASES:
            with self.subTest(task=task_name):
                self.assertFalse(
                    self._fails(
                        task_name, var, _cli(255, "An error occurred (404) Not Found"), rel
                    )
                )

    def test_success_does_NOT_fail(self):
        for task_name, var, rel in self.CASES:
            with self.subTest(task=task_name):
                self.assertFalse(self._fails(task_name, var, _cli(0, ""), rel))

    def test_bucket_check_reports_only_error_codes(self):
        check = _find(self.REL, "Check which default buckets already exist")
        self.assertIs(check["failed_when"], False)

        report = _find(self.REL, "Report failed default bucket checks")
        errors = _render(
            report["vars"]["object_storage_bucket_check_errors"],
            {
                "object_storage_bucket_check": {
                    "results": [
                        {
                            **_cli(255, "An error occurred (403) Access denied"),
                            "item": {"name": "denied"},
                        },
                        {
                            **_cli(255, "An error occurred (404) Not Found"),
                            "item": {"name": "absent"},
                        },
                        {
                            **_cli(255, "NoSuchLifecycleConfiguration"),
                            "item": {"name": "tolerated"},
                        },
                        {
                            **_cli(
                                255,
                                "An error occurred (SignatureDoesNotMatch) when calling the HeadBucket "
                                "operation: fakekey0123456789fakekey",
                            ),
                            "item": {"name": "signed"},
                        },
                        {
                            **_cli(255, "unparsed failure echoing credentialwithoutanydigits"),
                            "item": {"name": "opaque"},
                        },
                        {
                            **_cli(255, 'Could not connect to the endpoint URL: "https://store.example.invalid/x"'),
                            "item": {"name": "offline"},
                        },
                    ]
                }
            },
            wrap=False,
        )
        self.assertIn("bucket=denied rc=255", errors)
        self.assertNotIn("bucket=absent", errors)
        self.assertNotIn("bucket=tolerated", errors)
        self.assertIn("bucket=signed rc=255 error=SignatureDoesNotMatch", errors)
        self.assertIn("bucket=opaque rc=255 error=unrecognised", errors)
        self.assertNotIn("fakekey", errors)
        self.assertNotIn("credentialwithoutanydigits", errors)
        self.assertIn("bucket=offline rc=255 error=Could not connect to the endpoint URL", errors)
        self.assertNotIn("example.invalid", errors)

    def test_bucket_create_reports_only_error_codes(self):
        report = _find(self.REL, "Report failed default bucket creation")
        errors = _render(
            report["vars"]["object_storage_bucket_create_errors"],
            {
                "object_storage_bucket_create": {
                    "results": [
                        {"skipped": True, "item": {"item": {"name": "existing"}}},
                        {**_cli(0, ""), "item": {"item": {"name": "created"}}},
                        {
                            **_cli(
                                254,
                                "An error occurred (BucketAlreadyOwnedByYou) when calling the "
                                "CreateBucket operation: secretwithoutdigitsinthemessage",
                            ),
                            "item": {"item": {"name": "owned"}},
                        },
                        {
                            **_cli(254, "noise (InvalidAccessKeyId) credentialwithoutdigits"),
                            "item": {"item": {"name": "loose"}},
                        },
                    ]
                }
            },
            wrap=False,
        )
        self.assertNotIn("bucket=existing", errors)
        self.assertNotIn("bucket=created", errors)
        self.assertIn("bucket=owned rc=254 error=BucketAlreadyOwnedByYou", errors)
        self.assertIn("bucket=loose rc=254 error=unrecognised", errors)
        self.assertNotIn("secretwithoutdigitsinthemessage", errors)
        self.assertNotIn("credentialwithoutdigits", errors)


class TechnitiumZoneList(unittest.TestCase):
    """A bad token answers HTTP 200, so status is the only honest discriminator."""

    REL = ROOT / "roles/technitium_dns/tasks/main/build_records.yml"
    TASK = "FAIL -- the zone list was not usable, so the live zone type is unknown"

    def _fails(self, zone_list):
        task = _find(self.REL, self.TASK)
        variables = {
            "technitium_dns_zone_list": zone_list,
            "technitium_dns_apply": True,
        }
        variables["_status"] = _render(task["vars"]["_status"], variables, wrap=False)
        return _all(task["when"], variables)

    def test_an_invalid_token_fails_rather_than_using_the_heuristic(self):
        # HTTP 200 with an error body -- the shape that caused an earlier failure.
        self.assertTrue(
            self._fails({"status": 200, "json": {"status": "invalid-token"}})
        )

    def test_an_ok_response_does_NOT_fail(self):
        self.assertFalse(
            self._fails(
                {"status": 200, "json": {"status": "ok", "response": {"zones": []}}}
            )
        )

    def test_a_transport_failure_fails(self):
        self.assertTrue(self._fails({"status": -1, "json": {}}))


if __name__ == "__main__":
    unittest.main()