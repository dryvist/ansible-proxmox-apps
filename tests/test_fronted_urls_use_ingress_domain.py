"""A Traefik-fronted URL must be built from the ingress zone, not the apex.

There are two zones. `ingress_domain` (inventory/group_vars/all.yml) is where
every fronted vhost is published: the traefik role composes each router rule as
`<hostname>.<ingress_domain>`, and the technitium_dns role publishes the
matching alias in that same zone. `tofu_data.domain` is the apex, where guest
DHCP leases and direct guest FQDNs live.

Build a fronted name from the apex and nothing errors. The name either does not
resolve at all or resolves to the bare guest, so the request bypasses TLS and
the auth gate. Every consumer keeps working "successfully" while sending
traffic nowhere.

That is not hypothetical. Both endpoints checked here shipped broken:

  * `splunk_hec_base_url` / `splunk_mgmt_base_url` were built from the apex for
    nine days. `splunk-hec.<apex>` was NXDOMAIN the whole time, so Cribl Stream
    egress, the OpenBao voter-health timer and the converge-freshness callback
    were all posting into a hole. The callback catches every exception and
    downgrades it to a warning ("telemetry must never fail a run"), so nothing
    ever went red.

  * The ntfy alert URLs had the same defect, which is worse in kind: an alerting
    path that fails silently removes the signal that would have reported it.

The check is deliberately a fixed list of names rather than "no URL anywhere may
use the apex". Some apex uses are correct: email addresses, the PVE nodes
themselves, and a consumer reaching a service the ingress cannot carry at all --
Mailpit over SMTP, since there is no TCP entrypoint for it. (A non-fronted guest
is NOT such a case: it resolves to the same address under either zone, so it
should use the ingress form like everything else.) A blanket rule would flag the
legitimate ones, and a check that fails for reasons outside its own subject is a
check someone switches off.

To extend: add the variable to FRONTED_VARS, or the role default file to
FRONTED_ROLE_DEFAULTS. Anything whose URL has no port suffix and is served by
Traefik belongs here.
"""

import re
import sys
import unittest
from pathlib import Path

from secrets_collection_support import SECRETS_ROLES
from health_probes_check_mode_support import role_file

ROOT = Path(__file__).resolve().parents[1]
ALL_YML = ROOT / "inventory" / "group_vars" / "all" / "main.yml"

# Shared endpoint variables in group_vars/all.yml that name a fronted service.
FRONTED_VARS = (
    "splunk_hec_base_url",
    "splunk_mgmt_base_url",
)

# Role defaults that build a fronted URL inline, as (path, substring-to-find).
FRONTED_ROLE_DEFAULTS = (
    (SECRETS_ROLES / "openbao/defaults/main/09-snapshots-and-rotation.yml", "https://ntfy."),
    (role_file("roles/service_deadman/defaults/main.yml"), "https://ntfy."),
    (role_file("roles/status_stack/defaults/main.yml"), "https://ntfy."),
    # Homarr's integration URLs. Only the https:// ones are checked -- Jellyseerr
    # deliberately still uses an http:// guest address (it cannot take an API
    # bypass; see dryvist.secrets_management/roles/authelia/defaults/main/00-core.yml), and the marker below does
    # not match it, so this stays an assertion about the fronted URLs only.
    (ROOT / "roles/homarr/defaults/main/03-integrations.yml", "https://"),
)

APEX = "tofu_data.domain"
INGRESS = "ingress_domain"


def assignment(text, name):
    """The value of a top-level `name:` assignment, folded scalars included.

    Returns "" when the name is absent, never None: a caller that forgets the
    empty case would otherwise get a TypeError from `in` rather than the
    assertion failure it was written to produce.
    """
    line_match = re.search(r"^%s:[ \t]*(.*)$" % re.escape(name), text, re.M)
    if line_match is None:
        return ""
    continuation = re.search(
        r"^%s:\s*(?:>-|>|\|-|\|)?[ \t]*\n?((?:(?!^\S).*\n?)*)" % re.escape(name),
        text,
        re.M,
    )
    folded = continuation.group(1) if continuation else ""
    return (line_match.group(1) + "\n" + folded).strip()


class FrontedUrlsUseIngressDomain(unittest.TestCase):
    def test_all_yml_fronted_vars(self):
        text = ALL_YML.read_text()
        for name in FRONTED_VARS:
            with self.subTest(var=name):
                value = assignment(text, name)
                self.assertNotEqual(
                    "", value, "%s is not defined in %s" % (name, ALL_YML)
                )
                self.assertNotIn(
                    APEX,
                    value,
                    "%s builds a Traefik-fronted URL from the apex zone (%s). "
                    "Fronted names are published only under %s, so this "
                    "resolves to the bare guest or nowhere at all -- silently, "
                    "with no error at any layer. Use {{ %s }}."
                    % (name, APEX, INGRESS, INGRESS),
                )
                self.assertIn(
                    INGRESS,
                    value,
                    "%s must interpolate {{ %s }}; got: %s"
                    % (name, INGRESS, value),
                )

    def test_homarr_seerr_integration_uses_the_catalog_fqdn_and_service_port(self):
        text = (ROOT / "roles/homarr/defaults/main/03-integrations.yml").read_text()
        self.assertIn("dashboard_catalog_services", text)
        self.assertIn("map(attribute='fqdn')", text)
        self.assertIn("tofu_data.constants.media_ports.seerr_web", text)
        self.assertIn('url: "{{ homarr_seerr_endpoint }}"', text)
        self.assertNotIn('url: "https://seerr.{{ ingress_domain }}"', text)

    def test_role_defaults_fronted_urls(self):
        for rel, marker in FRONTED_ROLE_DEFAULTS:
            path = rel
            with self.subTest(path=str(rel)):
                self.assertTrue(path.is_file(), "%s is missing" % rel)
                offenders = [
                    line.strip()
                    for line in path.read_text().splitlines()
                    # Skip comments: prose may legitimately name the apex.
                    if marker in line
                    and not line.lstrip().startswith("#")
                    and APEX in line
                ]
                self.assertEqual(
                    [],
                    offenders,
                    "%s builds a fronted URL from the apex zone. Fronted names "
                    "resolve only under %s; from the apex the request goes to "
                    "the bare guest or nowhere, and an alerting path that fails "
                    "this way deletes its own warning. Offending lines: %s"
                    % (rel, INGRESS, offenders),
                )


if __name__ == "__main__":
    unittest.main(verbosity=2 if "-v" in sys.argv else 1)
