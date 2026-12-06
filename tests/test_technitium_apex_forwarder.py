"""The conditional-forwarder list carries the parent apex domain alongside the DHCP guest names."""

from pathlib import Path
import unittest

import yaml
from ansible.template import trust_as_template

from test_openbao_denied_vs_absent_writes import _render

ROOT = Path(__file__).resolve().parents[1]
DNS_INGRESS_DEFAULTS = "roles/technitium_dns/defaults/main/02-ingress-and-apex.yml"


class TechnitiumApexForwarder(unittest.TestCase):
    def setUp(self):
        defaults = yaml.safe_load((ROOT / DNS_INGRESS_DEFAULTS).read_text(encoding="utf-8"))
        self.variables = {
            key: trust_as_template(value) if isinstance(value, str) else value
            for key, value in defaults.items()
        }
        self.variables.update({
            "technitium_dns_dhcp_guest_fqdns": ["guest40.example.net"],
            "technitium_dns_apex_domain": "example.net",
        })

    def zones(self, **overrides):
        return _render("technitium_dns_conditional_forwarder_zones", dict(self.variables, **overrides))

    def test_apex_domain_joins_the_guest_names_when_enabled(self):
        self.assertTrue(self.variables["technitium_dns_apex_forwarder_enabled"])
        self.assertEqual(self.zones(), ["guest40.example.net", "example.net"])

    def test_disabled_apex_forwarder_leaves_only_the_guest_names(self):
        self.assertEqual(
            self.zones(technitium_dns_apex_forwarder_enabled=False),
            ["guest40.example.net"],
        )

    def test_empty_apex_domain_leaves_only_the_guest_names(self):
        self.assertEqual(self.zones(technitium_dns_apex_domain=""), ["guest40.example.net"])


if __name__ == "__main__":
    unittest.main()
