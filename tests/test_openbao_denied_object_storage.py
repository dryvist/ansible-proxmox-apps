"""A denied object storage probe must not pass for an absent object.

head-bucket and the versioning and lifecycle reads answer 403 and 404 with the
same exit code, so the role reads the error text. These tests render the real
expressions out of the role's task files.
"""

import unittest

from test_openbao_denied_vs_absent_writes import ROOT, _all, _cli, _find, _render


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


if __name__ == "__main__":
    unittest.main()
