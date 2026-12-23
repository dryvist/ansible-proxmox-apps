# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""NixOS and unmanaged containers stay out of managed_linux_guests.

Each case renders the real expression with Ansible's Templar, the engine the loader uses.
"""

import unittest
from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template


ROOT = Path(__file__).resolve().parents[1]
GROUPS_EXPRESSION = yaml.safe_load(
    (ROOT / "inventory/load_tofu/lxc_groups.yml").read_text(encoding="utf-8")
)["add_lxc_hosts_groups"]
SCRAPE_EXPRESSION = yaml.safe_load(
    (ROOT / "inventory/group_vars/prometheus_group/20-guest-exporters.yml").read_text(encoding="utf-8")
)["guest_node_exporter_static_configs"]

GROUP_REPOSITORY_TAGS = yaml.safe_load(
    (ROOT / "inventory/group_vars/all/main.yml").read_text(encoding="utf-8")
)["group_repository_tags"]


def _render(expression, variables):
    templar = Templar(loader=DataLoader())
    templar.available_variables = variables
    return templar.template(trust_as_template(expression))


def _groups(container):
    return _render(
        GROUPS_EXPRESSION,
        {
            "item": {"key": "guest", "value": container},
            "tofu_data": {"containers": {"guest": container}},
            "group_repository_tags": GROUP_REPOSITORY_TAGS,
        },
    )


def _scraped(managed, nixos):
    meta = {
        name: {"address": f"{name}.example.test", "has_ip": True, "winrm": False, "labels": {"guest": name}}
        for name in managed + nixos
    }
    configs = _render(
        SCRAPE_EXPRESSION,
        {
            "groups": {"managed_linux_guests": managed, "nixos_guests": nixos},
            "prometheus_guest_scrape_meta": meta,
            "node_exporter_scrape_port": 9100,
        },
    )
    return sorted(config["labels"]["guest"] for config in configs)


class NixosGuestGroups(unittest.TestCase):
    def test_guest_without_os_type_is_managed(self):
        groups = _groups({"tags": []})
        self.assertIn("managed_linux_guests", groups)
        self.assertNotIn("nixos_guests", groups)

    def test_nixos_guest_skips_managed_linux_guests(self):
        groups = _groups({"tags": [], "os_type": "nixos"})
        self.assertIn("nixos_guests", groups)
        self.assertNotIn("managed_linux_guests", groups)

    def test_unmanaged_guest_skips_managed_linux_guests(self):
        groups = _groups({"tags": [], "os_type": "unmanaged"})
        self.assertIn("lxc_containers", groups)
        self.assertIn("all", groups)
        self.assertIn("unmanaged_guests", groups)
        self.assertNotIn("managed_linux_guests", groups)
        self.assertNotIn("nixos_guests", groups)

    def test_guest_of_a_group_repository_skips_the_baseline_but_stays_scraped(self):
        for tag in GROUP_REPOSITORY_TAGS:
            with self.subTest(tag=tag):
                groups = _groups({"tags": [tag]})
                self.assertIn("group_repository_guests", groups)
                self.assertIn("managed_linux_guests", groups)
        self.assertNotIn("group_repository_guests", _groups({"tags": ["docker"]}))

    def test_tags_derive_their_groups(self):
        self.assertIn("pbs_group", _groups({"tags": ["pbs"]}))
        self.assertNotIn("pbs_group", _groups({"tags": ["docker"]}))
        self.assertIn("llm_gpu_classify_group", _groups({"tags": ["gpu-passthrough", "llm-gpu-classify"]}))
        self.assertNotIn("llm_gpu_classify_group", _groups({"tags": ["gpu-passthrough"]}))

    def test_nixos_guest_stays_in_scrape_set(self):
        self.assertEqual(_scraped(["debian-guest"], ["nixos-guest"]), ["debian-guest", "nixos-guest"])


if __name__ == "__main__":
    unittest.main()
