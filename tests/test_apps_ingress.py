"""Exercise opt-in Apps routes through the existing shared ingress consumers."""

import os
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.plugins.loader import init_plugin_loader
from ansible.template import Templar, trust_as_template
from ansible.utils.collection_loader import AnsibleCollectionConfig

from health_probes_check_mode_support import role_file
from test_openbao_denied_vs_absent_writes import _find, _render

ROOT = Path(__file__).resolve().parents[1]
DNS = "roles/technitium_dns/tasks/main/ingress_and_apex.yml"


class AppsIngress(unittest.TestCase):
    def test_apps_ingress_source_is_opt_in(self):
        if not AnsibleCollectionConfig.collection_finder:
            init_plugin_loader()
        resolver = _find("inventory/load_tofu/validate.yml", "Resolve the published OpenTofu inventory")
        uri_list_expression = resolver["vars"]["load_tofu_apps_ingress_s3_uris"]
        source_expression = resolver["vars"]["inventory_resolve_ingress_sources"]
        first = "s3://fixture-inventory/apps/biz/docker/one.json"
        second = "s3://fixture-inventory/apps/biz/docker/two.json"
        legacy = "s3://fixture-inventory/apps/biz/docker/legacy.json"
        cases = [
            ("[]", "", []),
            (f'["{first}", "{second}"]', "", [{"s3_uri": first}, {"s3_uri": second}]),
            (f'["{first}"]', legacy, [{"s3_uri": first}]),
            ("[]", legacy, [{"s3_uri": legacy}]),
        ]
        for plural, single, expected in cases:
            with self.subTest(plural=plural, single=single), patch.dict(
                os.environ,
                {
                    "TOFU_APPS_INGRESS_S3_URIS": plural,
                    "TOFU_APPS_INGRESS_S3_URI": single,
                },
            ):
                uri_list = _render(uri_list_expression, {}, wrap=False)
                self.assertEqual(
                    _render(source_expression, {"load_tofu_apps_ingress_s3_uris": uri_list}, wrap=False),
                    expected,
                )

        with patch.dict(
            os.environ,
            {"TOFU_APPS_INGRESS_S3_URIS": "[]", "TOFU_APPS_INGRESS_S3_URI": ""},
        ):
            uri_list = _render(uri_list_expression, {"inventory_apps_ingress_s3_uris": [first, second]}, wrap=False)
            self.assertEqual(uri_list, [first, second])
            self.assertEqual(
                _render(source_expression, {"load_tofu_apps_ingress_s3_uris": uri_list}, wrap=False),
                [{"s3_uri": first}, {"s3_uri": second}],
            )

    def test_apps_objects_merge_and_duplicate_hostnames_fail(self):
        result = subprocess.run(
            [
                "ansible-playbook",
                str(ROOT / "tests/inventory_load/verify_apps_ingress_merge.yml"),
                "-i",
                str(ROOT / "tests/inventory_load/localhost.yml"),
                "-c",
                "local",
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)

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

        variables = loader.load_from_file(str(role_file("roles/traefik/defaults/main.yml")), trusted_as_template=True)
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
        template_dir = role_file("roles/traefik/templates")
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
