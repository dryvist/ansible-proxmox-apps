"""Exercise opt-in Apps routes through the existing shared ingress consumers."""

import os
from pathlib import Path
import unittest
from unittest.mock import patch

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.plugins.loader import init_plugin_loader
from ansible.template import Templar, trust_as_template
from ansible.utils.collection_loader import AnsibleCollectionConfig

from test_openbao_denied_vs_absent_writes import _find, _render

ROOT = Path(__file__).resolve().parents[1]
DNS = "roles/technitium_dns/tasks/main/ingress_and_apex.yml"


class AppsIngress(unittest.TestCase):
    def test_apps_ingress_source_is_opt_in(self):
        if not AnsibleCollectionConfig.collection_finder:
            init_plugin_loader()
        resolver = _find("inventory/load_tofu/validate.yml", "Resolve the published OpenTofu inventory")
        expression = resolver["vars"]["inventory_resolve_ingress_sources"]
        for uri in [None, "", "s3://fixture-inventory/apps/biz/docker/ingress.json"]:
            with self.subTest(uri=uri), patch.dict(os.environ):
                if uri is None:
                    os.environ.pop("TOFU_APPS_INGRESS_S3_URI", None)
                else:
                    os.environ["TOFU_APPS_INGRESS_S3_URI"] = uri
                self.assertEqual(_render(expression, {}, wrap=False), [{"s3_uri": uri}] if uri else [])

    def test_apps_route_uses_shared_dns_authelia_and_tls(self):
        route = {
            "name": "twenty", "hostname": "crm", "group": "twenty_group",
            "ip": "apps-fixture.pve.example.com", "port": 3000,
            "scheme": "http", "sso": True, "public": False, "ui": True,
        }
        ingress = [{"name": "authelia", "ip": "192.0.2.14", "port": 9091}, route]
        loader = DataLoader()
        dns_variables = loader.load_from_file(
            str(ROOT / "roles/technitium_dns/defaults/main/02-ingress-and-apex.yml"),
            trusted_as_template=True,
        )
        dns_variables.update({
            "tofu_data": {"ingress": ingress},
            "technitium_dns_ingress_domain": "pve.example.com",
            "technitium_dns_ingress_target_ip": "192.0.2.50",
        })
        aliases = _render("technitium_dns_ingress_aliases", dns_variables)
        self.assertEqual(set(aliases), {"authelia", "crm"})
        writer = _find(DNS, "Create Traefik ingress alias A records")
        dns_variables.update(technitium_dns_ingress_aliases=aliases, item="crm")
        body = writer["ansible.builtin.uri"]["body"]
        self.assertEqual(_render(body["domain"], dns_variables, wrap=False), "crm.pve.example.com")
        self.assertEqual(_render(body["ipAddress"], dns_variables, wrap=False), "192.0.2.50")

        variables = loader.load_from_file(str(ROOT / "roles/traefik/defaults/main.yml"), trusted_as_template=True)
        variables.update({
            "traefik_base_domain": "pve.example.com", "traefik_ingress_routes": ingress,
            "traefik_dashboard_enabled": False, "traefik_dashboard_breakglass_enabled": False,
            "traefik_wall_kiosk_networks": [], "traefik_wall_kiosk_route_names": [],
            "tofu_data": {"ingress": ingress},
        })
        builder = _find("roles/traefik/tasks/routes.yml", "Build Traefik routers from the inventory ingress table")
        for item in ingress:
            variables["item"] = item
            variables["traefik_routes"] = _render(builder["ansible.builtin.set_fact"]["traefik_routes"], variables, wrap=False)
        template_dir = ROOT / "roles/traefik/templates"
        templar = Templar(loader=loader, variables=variables).copy_with_new_env(searchpath=[str(template_dir)])
        rendered = yaml.safe_load(templar.template(trust_as_template((template_dir / "dynamic.yml.j2").read_text())))
        router = rendered["http"]["routers"]["twenty"]
        self.assertEqual(router["rule"], "Host(`crm.pve.example.com`)")
        self.assertEqual(router["entryPoints"], ["websecure"])
        self.assertIn("authelia", router["middlewares"])
        self.assertEqual(router["tls"]["certResolver"], "letsencrypt")
        self.assertEqual(router["tls"]["domains"], [{"main": "pve.example.com", "sans": ["*.pve.example.com"]}])
        self.assertEqual(rendered["http"]["services"]["twenty"]["loadBalancer"]["servers"],
                         [{"url": "http://apps-fixture.pve.example.com:3000"}])
        self.assertNotIn("twenty-tunnel", rendered["http"]["routers"])


if __name__ == "__main__":
    unittest.main()
