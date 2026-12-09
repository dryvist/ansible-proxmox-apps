"""A DENIED read must never reach a privileged write.

Five instances of this defect were fixed in #1641/#1653/#1656/#1659/#1661. These
are the remaining six, and two of them are DESTRUCTIVE rather than merely loud:

  * openbao_secrets/tasks/publish.yml -- the read-before-write exists so a
    single-field publish cannot drop siblings. A denied read leaves `.secret`
    undefined, `default({}, true)` contributes no siblings, and the anti-clobber
    merge BECOMES the clobber. Authelia's storage encryption key travels this
    path and is unrecoverable if lost.
  * the shared dryvist.homelab.openbao_secrets seed_generated.yml, which the app-secret
    seeding calls -- a denied read collapses to
    {}, so EVERY declared field looks unset, fresh values are minted for all of
    them, and the write rotates live credentials the file's own header promises
    are "never rewritten".

Both the 403 case and the 404 case are asserted for every site. Testing only the
404 path passes *because of* the bug -- absence was always tolerated correctly;
it is the denial that was conflated with it.

These render the REAL expressions out of the task files, never a reimplementation
-- retyping a template performs its own escaping and can pass while the real
expression fails.

openbao_secrets' KV read gate, where the false "absent" is minted, is tested end
to end by dryvist.secrets_management/tests/openbao_secrets/verify_read_gate.yml.
"""

from pathlib import Path
import unittest

from openbao_denied_vs_absent_writes_support import (
    BAO_ABSENT,
    CLI_ABSENT,
    CLI_DENIED,
    MOD_ABSENT_MSG,
    MOD_DENIED_MSG,
    ROOT,
    SECRETS_ROLES,
    HOMELAB_ROLES,
    _all,
    _cli,
    _find,
    _render,
    _writes_to_openbao,
)


class SeedContext7Key(unittest.TestCase):
    REL = SECRETS_ROLES / "openbao/tasks/seed_context7_key.yml"

    def test_read_distinguishes_absence_from_denial_and_connection_failure(self):
        task = _find(self.REL, "Read the current external Context7 fields")
        for result, fails in [
            (_cli(0, ""), False),
            (_cli(2, CLI_ABSENT), False),
            (_cli(2, CLI_DENIED), True),
            (_cli(1, "connection refused"), True),
        ]:
            with self.subTest(result=result):
                self.assertEqual(
                    _all(task["failed_when"], {
                        "openbao_context7_current": result,
                        "openbao_absent_stderr_marker": BAO_ABSENT,
                    }), fails,
                )

    def test_only_missing_or_empty_keys_are_seeded(self):
        task = _find(self.REL, "Copy only the missing Context7 field from its existing bundle")
        for data, seeds in [({}, True), ({"CONTEXT7_API_KEY": ""}, True),
                            ({"CONTEXT7_API_KEY": " "}, True),
                            ({"CONTEXT7_API_KEY": "existing"}, False)]:
            with self.subTest(data=data):
                self.assertEqual(_all(task["when"], {"openbao_context7_data": data}), seeds)

    def test_write_preserves_siblings_uses_cas_and_excludes_the_router_key(self):
        import json

        task = _find(self.REL, "Create the missing Context7 field with a merge-preserving CAS write")
        variables = {
            "openbao_context7_data": {"sibling": "preserved"},
            "openbao_context7_version": 4,
            "openbao_context7_source": {"stdout": json.dumps({"data": {"data": {
                "CONTEXT7_API_KEY": "context7-only",
                "LLM_ROUTER_MASTER_KEY": "must-not-copy",
            }}})},
        }
        variables["openbao_context7_merged"] = _render(
            task["vars"]["openbao_context7_merged"], variables, wrap=False,
        )
        uri = task["ansible.builtin.uri"]
        self.assertTrue(uri["url"].endswith("/v1/secrets-external/data/ai/saas/context7"))
        self.assertEqual(uri["method"], "POST")
        self.assertEqual(int(_render(uri["body"]["options"]["cas"], variables, wrap=False)), 4)
        self.assertEqual(variables["openbao_context7_merged"],
                         {"sibling": "preserved", "CONTEXT7_API_KEY": "context7-only"})


class PromoteAppSecret(unittest.TestCase):
    """A denied read must not wipe the siblings the merge promises to keep."""

    REL = SECRETS_ROLES / "openbao/tasks/promote_app_secret.yml"
    TASK = "Read the app's currently-stored secret fields"

    def _fails(self, result):
        return _all(
            _find(self.REL, self.TASK)["failed_when"],
            {
                "openbao_promote_current": result,
                "openbao_absent_stderr_marker": BAO_ABSENT,
            },
        )

    def test_a_DENIED_read_fails_the_task(self):
        self.assertTrue(self._fails(_cli(2, CLI_DENIED)))

    def test_a_genuinely_absent_path_does_NOT_fail(self):
        self.assertFalse(self._fails(_cli(2, CLI_ABSENT)))

    def test_a_successful_read_does_NOT_fail(self):
        self.assertFalse(self._fails(_cli(0, "")))


class PublishReadBeforeWrite(unittest.TestCase):
    """The highest-consequence site: the anti-clobber merge must not clobber."""

    # The read itself registers unconditionally: a bare `msg` is not injected
    # into `failed_when` on ansible-core 2.21, so the classification is the
    # separate task below it and that is what carries the discrimination.
    REL = HOMELAB_ROLES / "openbao_secrets/tasks/publish.yml"
    TASK = "Fail unless the read-before-write found the path simply absent"

    def _fails(self, result):
        return _all(
            _find(self.REL, self.TASK)["when"],
            {"openbao_secrets_publish_existing": result},
        )

    def test_a_DENIED_read_fails_rather_than_clobbering(self):
        self.assertTrue(self._fails({"failed": True, "msg": MOD_DENIED_MSG}))

    def test_a_not_yet_seeded_path_does_NOT_fail(self):
        # A first publish must still be able to create the path.
        self.assertFalse(self._fails({"failed": True, "msg": MOD_ABSENT_MSG}))

    def test_a_successful_read_does_NOT_fail(self):
        self.assertFalse(self._fails({"failed": False, "secret": {"a": "b"}}))


class KvRetentionProbe(unittest.TestCase):
    """A denied config read must not fire a privileged retention write."""

    REL = SECRETS_ROLES / "openbao/tasks/init/03b-kv-mounts.yml"
    FAIL_TASK = 'FAIL -- the retention read was DENIED, so "unset" cannot be concluded'
    WRITE_TASK = "Set KV v2 version retention on the tuned mounts (write-if-changed)"

    def _denied(self, results):
        return _render(
            _find(self.REL, self.FAIL_TASK)["vars"]["_denied"],
            {
                "openbao_kv_config_checks": {"results": results},
                "openbao_absent_stderr_marker": BAO_ABSENT,
            },
            wrap=False,
        )

    def _write_fires(self, check):
        conds = [
            c
            for c in _find(self.REL, self.WRITE_TASK)["when"]
            if "openbao_bootstrap_token" not in str(c)
        ]
        return _all(
            conds,
            {
                "item": [{"path": "secret", "max_versions": 10}, check],
                "openbao_absent_stderr_marker": BAO_ABSENT,
                "openbao_kv_mount_targets": [{"name": "secret"}],
            },
        )

    def test_a_denied_config_read_is_named(self):
        got = self._denied(
            [{"rc": 2, "stderr": CLI_DENIED, "item": {"path": "secret"}}]
        )
        self.assertEqual(list(got), ["secret"])

    def test_an_absent_config_is_NOT_named(self):
        got = self._denied(
            [{"rc": 2, "stderr": CLI_ABSENT, "item": {"path": "secret"}}]
        )
        self.assertEqual(list(got), [])

    def test_the_write_does_NOT_fire_on_a_denied_read(self):
        self.assertFalse(self._write_fires(_cli(2, CLI_DENIED)))

    def test_the_write_STILL_fires_on_a_genuinely_absent_config(self):
        # The guard must not disable the behaviour it protects.
        self.assertTrue(self._write_fires(_cli(2, CLI_ABSENT)))

    def test_the_write_fires_when_retention_differs(self):
        self.assertTrue(
            self._write_fires(_cli(0, "", '{"data": {"max_versions": 3}}'))
        )

    def test_the_write_does_NOT_fire_when_retention_already_matches(self):
        self.assertFalse(
            self._write_fires(_cli(0, "", '{"data": {"max_versions": 10}}'))
        )


if __name__ == "__main__":
    unittest.main()
