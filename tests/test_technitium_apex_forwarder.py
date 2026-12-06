"""The conditional-forwarder zone list appends the parent apex when enabled."""

from pathlib import Path
import unittest

import yaml
from ansible.template import trust_as_template

from test_openbao_denied_vs_absent_writes import _render

ROOT = Path(__file__).resolve().parents[1]


class ApexForwarderZones(unittest.TestCase):
    def setUp(self):
        defaults = yaml.safe_load(
            (ROOT / "roles/technitium_dns/defaults/main/02-ingress-and-apex.yml").read_text()
        )
        self.variables = {
            key: trust_as_template(value) if isinstance(value, str) else value
            for key, value in defaults.items()
        }
        self.variables.update({
            "technitium_dns_dhcp_guest_fqdns": ["guest40.example.net"],
            "technitium_dns_apex_domain": "example.net",
            "technitium_dns_apex_forwarder_enabled": True,
        })

    def test_enabled_apex_appends_the_parent_zone(self):
        self.assertEqual(
            _render("technitium_dns_conditional_forwarder_zones", self.variables),
            ["guest40.example.net", "example.net"],
        )

    def test_disabled_apex_keeps_only_guest_names(self):
        self.variables["technitium_dns_apex_forwarder_enabled"] = False
        self.assertEqual(
            _render("technitium_dns_conditional_forwarder_zones", self.variables),
            ["guest40.example.net"],
        )

    def test_empty_apex_keeps_only_guest_names(self):
        self.variables["technitium_dns_apex_domain"] = ""
        self.assertEqual(
            _render("technitium_dns_conditional_forwarder_zones", self.variables),
            ["guest40.example.net"],
        )


if __name__ == "__main__":
    unittest.main()
