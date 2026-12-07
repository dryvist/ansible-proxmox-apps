"""The parent apex domain joins the DHCP guest conditional-forwarder zones."""

from pathlib import Path
import unittest

import yaml
from ansible.template import trust_as_template

from test_openbao_denied_vs_absent_writes import _all, _find, _render

ROOT = Path(__file__).resolve().parents[1]
DNS_DEFAULTS = "roles/technitium_dns/defaults/main/02-ingress-and-apex.yml"
DNS_FORWARDERS = "roles/technitium_dns/tasks/main/dhcp_guest_forwarders.yml"


class ApexForwarder(unittest.TestCase):
    def setUp(self):
        defaults = yaml.safe_load((ROOT / DNS_DEFAULTS).read_text())
        self.variables = {
            key: trust_as_template(value) if isinstance(value, str) else value
            for key, value in defaults.items()
        }
        self.variables.update({
            "technitium_dns_dhcp_guest_fqdns": ["guest40.example.net"],
            "technitium_dns_apex_domain": "example.net",
            "technitium_dns_apex_forwarder_enabled": True,
        })

    def test_enabled_apex_appends_to_the_guest_forwarder_names(self):
        self.assertEqual(
            _render("technitium_dns_conditional_forwarder_zones", self.variables),
            ["guest40.example.net", "example.net"],
        )

    def test_disabled_apex_forwarder_keeps_only_guest_names(self):
        variables = dict(self.variables, technitium_dns_apex_forwarder_enabled=False)
        self.assertEqual(
            _render("technitium_dns_conditional_forwarder_zones", variables),
            ["guest40.example.net"],
        )

    def test_empty_apex_domain_adds_no_zone(self):
        variables = dict(self.variables, technitium_dns_apex_domain="")
        self.assertEqual(
            _render("technitium_dns_conditional_forwarder_zones", variables),
            ["guest40.example.net"],
        )

    def test_forwarder_tasks_drive_off_the_combined_zone_list(self):
        zones = _render("technitium_dns_conditional_forwarder_zones", self.variables)
        variables = dict(
            self.variables,
            technitium_dns_conditional_forwarder_zones=zones,
            technitium_dns_existing_zones=["example.net"],
            technitium_dns_apply=True,
        )
        protect = _find(DNS_FORWARDERS, "Protect existing DHCP guest DNS zones")
        self.assertEqual(_render(protect["loop"], variables, wrap=False), zones)
        reader = _find(DNS_FORWARDERS, "Read existing DHCP guest conditional-forwarder records")
        self.assertEqual(_render(reader["loop"], variables, wrap=False), ["example.net"])
        creator = _find(DNS_FORWARDERS, "Create missing DHCP guest conditional-forwarder zones")
        self.assertEqual(_render(creator["loop"], variables, wrap=False), ["guest40.example.net"])
        gated = [
            "Gather the resolver's default IPv4 gateway",
            "Require a default gateway for DHCP guest forwarding",
        ]
        for name in gated:
            self.assertTrue(_all(_find(DNS_FORWARDERS, name)["when"], variables))
            empty = dict(variables, technitium_dns_conditional_forwarder_zones=[])
            self.assertFalse(_all(_find(DNS_FORWARDERS, name)["when"], empty))
        self.assertNotIn("technitium_dns_dhcp_guest_fqdns", (ROOT / DNS_FORWARDERS).read_text())


if __name__ == "__main__":
    unittest.main()
