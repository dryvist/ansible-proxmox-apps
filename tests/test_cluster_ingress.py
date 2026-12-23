"""Exercise production DNS ownership, router normalization, and ACME selection."""

import json
from pathlib import Path
import unittest

import yaml
from ansible.template import trust_as_template

from health_probes_check_mode_support import role_file
from test_openbao_denied_vs_absent_writes import _all, _find, _render

ROOT = Path(__file__).resolve().parents[1]
DNS = "roles/technitium_dns/tasks/main/ingress_and_apex.yml"
DNS_EXPLICIT_INGRESS = "roles/technitium_dns/tasks/main/explicit_ingress_names.yml"
DNS_SPLIT_HORIZON = "roles/technitium_dns/tasks/split_horizon.yml"
DNS_INGRESS_DEFAULTS = "roles/technitium_dns/defaults/main/02-ingress-and-apex.yml"
DNS_APP_DEFAULTS = "roles/technitium_dns/defaults/main/03-forwarders-and-query-log.yml"


class ClusterIngress(unittest.TestCase):
    def setUp(self):
        defaults = yaml.safe_load(
            (ROOT / "roles/technitium_dns/defaults/main/02-ingress-and-apex.yml").read_text()
        )
        self.variables = {
            key: trust_as_template(value) if isinstance(value, str) else value
            for key, value in defaults.items()
        }
        self.variables.update({
            "tofu_data": {"ingress": [{
                "name": "proxmox", "apex": True,
                "fqdn": "pve.example.com",
                "host_aliases": ["proxmox.example.com"],
                "tls_domains": ["pve.example.com", "proxmox.example.com"],
            }]},
            "technitium_dns_zone": "pve.example.com",
            "technitium_dns_apex_domain": "example.com",
            "technitium_dns_ingress_target_ip": "192.0.2.50",
            "technitium_dns_apply": True,
            "technitium_dns_role": "primary",
            "technitium_dns_proxmox_endpoint_a_records": [],
        })

    def test_canonical_child_and_parent_alias_use_one_ingress_target(self):
        names = _render("technitium_dns_explicit_ingress_names", self.variables)
        self.assertEqual(names, ["pve.example.com", "proxmox.example.com"])
        writer = _find(DNS_EXPLICIT_INGRESS, "Create explicitly named ingress A records")
        for role in ["primary", "secondary"]:
            for name, zone in [(names[0], "pve.example.com"), (names[1], "example.com")]:
                variables = dict(self.variables, item=name, technitium_dns_role=role)
                variables.update({key: trust_as_template(value) for key, value in writer["vars"].items()})
                self.assertEqual(_render("_ingress_record_zone", variables), zone)
                self.assertEqual(_all(writer["when"], variables), role == "primary" or zone == "example.com")
                self.assertEqual(_render(writer["ansible.builtin.uri"]["body"]["ipAddress"], variables, wrap=False), "192.0.2.50")

    def test_dns_ingress_aliases_match_router_hostname_fallback(self):
        route = dict(self.variables["tofu_data"]["ingress"][0])
        route.pop("apex")
        route.pop("hostname", None)
        blank_hostname_route = dict(route, name=route["fqdn"], hostname="")
        explicit_hostname_route = dict(route, hostname=route["host_aliases"][0])
        variables = dict(
            self.variables,
            tofu_data={"ingress": [route, explicit_hostname_route, blank_hostname_route]},
        )

        self.assertEqual(
            set(_render("technitium_dns_ingress_aliases", variables)),
            {route["name"], explicit_hostname_route["hostname"], blank_hostname_route["name"]},
        )
        aliases = _render("technitium_dns_ingress_aliases", variables)
        ingress_variables = dict(variables, technitium_dns_ingress_aliases=aliases)
        for task_name in [
            "Create Traefik ingress alias A records",
            "Create Traefik ingress alias apex A records",
        ]:
            writer = _find("roles/technitium_dns/tasks/main/ingress_and_apex.yml", task_name)
            writer_variables = dict(
                ingress_variables,
                item=route["name"],
                technitium_dns_role="primary",
                technitium_dns_apply=True,
            )
            self.assertIn(route["name"], _render(writer["loop"], writer_variables, wrap=False))
            self.assertEqual(
                _render(
                    writer["ansible.builtin.uri"]["body"]["ipAddress"],
                    writer_variables,
                    wrap=False,
                ),
                self.variables["technitium_dns_ingress_target_ip"],
            )

        host_ip = self.variables["technitium_dns_ingress_target_ip"]
        build_variables = dict(
            ingress_variables,
            item=route["name"],
            hostvars={
                route["name"]: {
                    "hostname": route["name"],
                    "container_ip": host_ip,
                }
            },
        )
        builder = _find("roles/technitium_dns/tasks/main/build_records.yml", "Build A records from inventory")
        self.assertFalse(_all(builder["when"], build_variables))

    def test_ingress_ownership_disables_legacy_apex_writer(self):
        self.assertTrue(_render("technitium_dns_cluster_ingress_owned", self.variables))
        task = _find("roles/technitium_dns/tasks/main/health_check.yml", "Configure the health-checked zone apex")
        variables = dict(self.variables, technitium_dns_apex_health_check_enabled=True)
        self.assertFalse(_all(task["when"], variables))
        variables["tofu_data"] = {"ingress": [{"name": "proxmox", "apex": True}]}
        self.assertTrue(_all(task["when"], variables))

    def test_apex_cleanup_removes_old_nodes_and_preserves_ingress_address(self):
        task = _find(DNS, "Delete existing Proxmox endpoint apex A records")
        records = [{"type": "A", "name": "pve.example.com", "rData": {"ipAddress": ip}} for ip in ["192.0.2.10", "192.0.2.50"]]
        variables = dict(self.variables, technitium_dns_existing_records={"json": {"response": {"records": records}}})
        self.assertEqual(_render(task["loop"], variables, wrap=False), records[:1])

    def test_inventory_cnames_share_the_extra_writer_and_preserve_live_names(self):
        tasks = "roles/technitium_dns/tasks/main/infra_a_records.yml"
        writer = _find(tasks, "Create extra CNAME records (verbatim FQDN target)")
        reader = _find(tasks, "Get existing A records for zone")
        explicit = {"name": "explicit", "target": "external.example.invalid"}
        available = {"name": "available", "target": "leased.example.invalid"}
        zone = self.variables["technitium_dns_zone"]
        records = [
            {"type": "A", "name": f"OCCUPIED.{zone}"},
            {"type": "CNAME", "name": f"existing.{zone}"},
            {"type": "CNAME", "name": f"explicit.{zone}"},
        ]
        variables = dict(
            self.variables,
            technitium_dns_api_url="http://localhost:5380",
            technitium_dns_api_token="fixture",
            technitium_dns_existing_records={"json": {"response": {"records": records}}},
            technitium_dns_extra_cname_records=[explicit, {"name": "empty", "target": ""}],
            technitium_dns_inventory_cname_records=[
                available,
                {"name": "occupied", "target": available["target"]},
                {"name": "existing", "target": available["target"]},
            ],
        )
        variables.update({key: trust_as_template(value) for key, value in writer["vars"].items()})
        self.assertIn("&listZone=true", _render(reader["ansible.builtin.uri"]["url"], variables, wrap=False))
        self.assertEqual(_render(writer["loop"], variables, wrap=False), [explicit, available])
        body = writer["ansible.builtin.uri"]["body"]
        for record in [explicit, available]:
            row = dict(variables, item=record)
            self.assertEqual(_render(body["domain"], row, wrap=False), f"{record['name']}.{zone}")
            self.assertEqual(_render(body["cname"], row, wrap=False), record["target"])

    def test_failed_probes_preserve_dns_and_existing_writer(self):
        task = _find(DNS, "Require a reachable ingress before changing cluster DNS ownership")
        variables = dict(self.variables, technitium_dns_ingress_target_ip="",
                         technitium_dns_vip_probe={"failed": True},
                         technitium_dns_ingress_fallback_probe={"failed": True})
        self.assertFalse(_all(task["ansible.builtin.assert"]["that"], variables))
        variables["technitium_dns_ingress_target_ip"] = "192.0.2.50"
        self.assertFalse(_all(task["ansible.builtin.assert"]["that"], variables))
        variables["technitium_dns_ingress_fallback_probe"] = {"failed": False}
        self.assertTrue(_all(task["ansible.builtin.assert"]["that"], variables))
        tasks = yaml.safe_load((ROOT / DNS).read_text())
        names = [item["name"] for item in tasks]
        self.assertLess(names.index(task["name"]), names.index("Stop the legacy apex writer before ingress takes DNS ownership"))
        self.assertLess(names.index(task["name"]), names.index("Delete existing Proxmox endpoint apex A records"))

    def test_real_acme_default_selects_discovery_only_for_multizone(self):
        defaults = yaml.safe_load(role_file("roles/traefik/defaults/main.yml").read_text())
        expression = defaults["traefik_acme_route53_discovery"]
        variables = {"traefik_base_domain": "pve.example.com", "traefik_ingress_routes": self.variables["tofu_data"]["ingress"]}
        self.assertTrue(_render(expression, variables, wrap=False))
        variables["traefik_ingress_routes"] = [{"tls_domains": ["pve.example.com", "*.pve.example.com"]}]
        self.assertFalse(_render(expression, variables, wrap=False))

    def test_router_prefers_explicit_fqdn_over_legacy_apex_domain(self):
        task = _find("roles/traefik/tasks/routes.yml", "Build Traefik routers from the inventory ingress table")
        item = dict(self.variables["tofu_data"]["ingress"][0], fqdn="cluster.example.com", port=8006, backends=["node.example.com"])
        variables = {
            "item": item, "traefik_base_domain": "pve.example.com",
            "traefik_health_check_interval_overrides": {},
            "traefik_health_check_interval": "10s", "traefik_health_check_timeout": "5s",
        }
        routes = _render(task["ansible.builtin.set_fact"]["traefik_routes"], variables, wrap=False)
        self.assertEqual(routes[0]["fqdn"], "cluster.example.com")
        self.assertEqual(routes[0]["host_aliases"], ["proxmox.example.com"])

    def test_split_horizon_record_data_renders_vlan_and_default_targets(self):
        initialize = _find(DNS_SPLIT_HORIZON, "Initialize Split Horizon record data with the current ingress target")
        add_vlan = _find(DNS_SPLIT_HORIZON, "Add each ingress VLAN CIDR and VIP to Split Horizon record data")
        writer = _find(DNS_SPLIT_HORIZON, "Create or update Split Horizon APP records when data differs")
        variables = {
            "technitium_dns_ingress_target_ip": "203.0.113.10",
            "tofu_data": {
                "ingress_vips_by_vlan": {
                    "vlan20": "192.0.2.20",
                    "vlan30": "198.51.100.30",
                },
                "vlan_cidrs": {
                    "vlan20": "192.0.2.0/24",
                    "vlan30": "198.51.100.0/24",
                },
            },
        }
        record_data = {
            key: [_render(value, variables, wrap=False) for value in values]
            for key, values in initialize["ansible.builtin.set_fact"][
                "technitium_dns_split_horizon_record_data"
            ].items()
        }
        for vlan, vip in variables["tofu_data"]["ingress_vips_by_vlan"].items():
            vlan_variables = dict(
                variables,
                technitium_dns_split_horizon_record_data=record_data,
                item={"key": vlan, "value": vip},
            )
            record_data = _render(
                add_vlan["ansible.builtin.set_fact"]["technitium_dns_split_horizon_record_data"],
                vlan_variables,
                wrap=False,
            )
        writer_variables = dict(
            variables,
            technitium_dns_split_horizon_record_data=record_data,
            technitium_dns_role="primary",
            technitium_dns_split_horizon_app_name="Split Horizon",
            item={"item": "llm", "json": {"response": {"records": []}}},
        )
        rendered = _render(
            writer["ansible.builtin.uri"]["body"]["recordData"],
            writer_variables,
            wrap=False,
        )
        self.assertEqual(
            json.loads(rendered),
            {
                "192.0.2.0/24": ["192.0.2.20"],
                "198.51.100.0/24": ["198.51.100.30"],
                "private": ["203.0.113.10"],
                "public": ["203.0.113.10"],
            },
        )
        desired_data = json.loads(rendered)

        def writes_for(live_data):
            # The live APP record as the records/get response carries it; the
            # task's own vars parse it before `when` compares the data.
            live_record = {
                "type": "APP",
                "rData": {
                    "appName": "Split Horizon",
                    "classPath": "SplitHorizon.SimpleAddress",
                    "recordData": json.dumps(live_data),
                },
            }
            write_variables = dict(
                writer_variables,
                item={"item": "llm", "json": {"response": {"records": [live_record]}}},
            )
            for name, expression in writer["vars"].items():
                write_variables[name] = _render(expression, write_variables, wrap=False)
            return _all(writer["when"], write_variables)

        self.assertFalse(writes_for(desired_data))
        self.assertTrue(writes_for({**desired_data, "public": ["198.51.100.99"]}))
        body = writer["ansible.builtin.uri"]["body"]
        self.assertEqual(body["type"], "APP")
        self.assertEqual(body["appName"], "{{ technitium_dns_split_horizon_app_name }}")
        self.assertEqual(body["classPath"], "SplitHorizon.SimpleAddress")

    def test_split_horizon_is_inert_until_multiple_vips_are_published(self):
        include = _find(DNS, "Configure Split Horizon app and records for multiple ingress VLANs")
        alias_task = _find(DNS, "Create Traefik ingress alias A records")
        variables = dict(
            self.variables,
            technitium_dns_apply=True,
            technitium_dns_ingress_aliases=["llm", "grafana"],
            tofu_data={"ingress_vips_by_vlan": {"vlan20": "192.0.2.20"}},
        )
        self.assertFalse(_all(include["when"], variables))
        self.assertEqual(_render(alias_task["loop"], variables, wrap=False), ["llm", "grafana"])

        variables["tofu_data"]["ingress_vips_by_vlan"]["vlan30"] = "198.51.100.30"
        self.assertTrue(_all(include["when"], variables))
        self.assertEqual(_render(alias_task["loop"], variables, wrap=False), ["grafana"])

    def test_split_horizon_app_defaults_build_the_mirrored_vendor_zip_url(self):
        defaults = yaml.safe_load((ROOT / DNS_APP_DEFAULTS).read_text(encoding="utf-8"))
        variables = {
            "technitium_dns_query_log_app_mirror_endpoint": "https://s3.example.net/artifacts",
            "technitium_dns_split_horizon_app_version": "11.0",
            "technitium_dns_split_horizon_app_filename": "SplitHorizonApp-11.0.zip",
        }
        self.assertEqual(defaults["technitium_dns_split_horizon_app_name"], "Split Horizon")
        self.assertEqual(defaults["technitium_dns_split_horizon_app_version"], "11.0")
        self.assertEqual(
            _render(defaults["technitium_dns_split_horizon_app_filename"], variables, wrap=False),
            "SplitHorizonApp-11.0.zip",
        )
        self.assertEqual(
            _render(defaults["technitium_dns_split_horizon_app_url"], variables, wrap=False),
            "https://s3.example.net/artifacts/technitium/SplitHorizonApp-11.0.zip",
        )
        ingress_defaults = yaml.safe_load((ROOT / DNS_INGRESS_DEFAULTS).read_text(encoding="utf-8"))
        self.assertEqual(ingress_defaults["technitium_dns_split_horizon_names"], ["llm"])

        installer = _find(DNS_SPLIT_HORIZON, "Install the Split Horizon app from the internal object-storage mirror")
        self.assertIn("technitium_dns_split_horizon_app_url", installer["ansible.builtin.uri"]["url"])


if __name__ == "__main__":
    unittest.main()
