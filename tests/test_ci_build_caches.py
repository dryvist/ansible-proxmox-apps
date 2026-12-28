#!/usr/bin/env python3
"""The CI build caches must reach every consumer, by name.

The registry mirror serves runner daemons; the apt cache serves test packages.
These tests verify each consumer's wiring.

  * The registry-mirror and apt-proxy plays in site.yml target the docker VMs
    (the runner hosts), not only the LXC containers.
  * The mirror is addressed by FQDN under the ingress zone; a container_ip
    lookup would put an address in a daemon config (docs/IP_AUTHORITY.md).
  * Every Molecule scenario runs on the upstream geerlingguy/docker-debian12-
    ansible image, waits for the instance to finish booting before any other
    module runs, and includes the shared apt-proxy task; no scenario builds
    or pre-bakes an image of its own -- a role that needs Docker Engine gets
    it from its own docker_engine meta dependency at converge, through the
    same apt cache.
"""

import json
import unittest
from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

from health_probes_check_mode_support import role_file

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "playbooks" / "site" / "01-baseline-infra.yml"
# The Docker daemon play (registry mirror, storage driver, DNS) has its own file.
DOCKER_DAEMON_SITE = ROOT / "playbooks" / "site" / "01a-docker-daemon.yml"
MOLECULE = ROOT / "molecule"
SHARED_TASK = "../resources/tasks/apt_proxy.yml"
BOOT_WAIT = "../resources/tasks/wait_for_boot.yml"
DOCKER_ENGINE = role_file("roles/docker_engine")
PACKAGE_CACHES = yaml.safe_load(
    (ROOT / "inventory" / "group_vars" / "all" / "package_caches.yml").read_text()
)
DOCKER_DAEMON_TASKS = DOCKER_ENGINE / "tasks" / "daemon_json.yml"
BASE_IMAGE = "mirror.gcr.io/geerlingguy/docker-debian12-ansible:latest"


def _play(name):
    for path in (SITE, DOCKER_DAEMON_SITE):
        for play in yaml.safe_load(path.read_text()):
            if play.get("name") == name:
                return play
    raise AssertionError(f"play {name!r} not found in {SITE} or {DOCKER_DAEMON_SITE}")


def _daemon_json_task():
    tasks = yaml.safe_load(DOCKER_DAEMON_TASKS.read_text(encoding="utf-8"))
    return next(task for task in tasks if task["name"] == "Configure Docker daemon JSON")


def _tasks(node):
    if isinstance(node, list):
        for entry in node:
            yield from _tasks(entry)
    elif isinstance(node, dict):
        if "name" in node and "hosts" not in node:
            yield node
        for key in ("tasks", "block", "rescue", "always", "pre_tasks", "post_tasks"):
            if key in node:
                yield from _tasks(node[key])


def _mark_templates(value):
    """Recursively mark every string in a loaded YAML structure as a trusted
    template, matching how Ansible treats values sourced from a play/task."""
    if isinstance(value, str):
        return trust_as_template(value)
    if isinstance(value, dict):
        return {k: _mark_templates(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_mark_templates(v) for v in value]
    return value


class CiBuildCaches(unittest.TestCase):
    def test_both_cache_plays_reach_the_docker_vms(self):
        for name in (
            "Configure Docker registry mirror on docker hosts",
            "Configure apt proxy on LXC containers and docker VMs",
        ):
            with self.subTest(play=name):
                self.assertIn("docker_vms", _play(name)["hosts"])

    def test_the_mirror_is_addressed_by_the_estate_domain(self):
        # Guest names resolve under the estate domain; the ingress subdomain
        # carries only ingress vhosts. tofu_data.domain matches the apt
        # Proxy-Auto-Detect hook, which addresses its own guest the same way.
        registry = PACKAGE_CACHES["package_cache_registry"]
        self.assertIn("registry_group", registry)
        self.assertIn("tofu_data.domain", registry)
        self.assertNotIn("ingress_domain", registry)
        self.assertNotIn("container_ip", registry)

    def test_the_mirror_host_renders_under_the_estate_domain(self):
        # A real Templar render of the ACTUAL expressions, not a
        # reimplementation of them: with ingress_domain and tofu_data.domain
        # set to two DIFFERENT values, the URL must land on the estate
        # domain, never the ingress one -- the bug this guards was a guest
        # name built from the wrong one, which resolves to nothing.
        task = _daemon_json_task()
        defaults = yaml.safe_load((DOCKER_ENGINE / "defaults" / "main.yml").read_text())
        content_expr = trust_as_template(task["ansible.builtin.copy"]["content"])
        tofu_inventory = json.loads((ROOT / "tests" / "inventory_load" / "tofu_inventory.json").read_text())
        tofu_inventory["domain"] = "example.com"
        variables = _mark_templates(
            {
                **defaults,
                **PACKAGE_CACHES,
                "groups": {"registry_group": ["registry-1"]},
                "ingress_domain": "pve.example.com",
                "tofu_data": tofu_inventory,
                "hostvars": {
                    "localhost": {
                        "tofu_data": {"constants": {"service_ports": {"registry": 5000}}}
                    }
                },
                "ansible_facts": {"virtualization_type": "kvm"},
            }
        )
        templar = Templar(loader=DataLoader(), variables=variables)
        parsed_daemon_json = json.loads(templar.template(content_expr))
        self.assertEqual(
            parsed_daemon_json["registry-mirrors"],
            ["http://registry-1.example.com:5000"],
        )
        self.assertEqual(
            parsed_daemon_json["insecure-registries"],
            ["registry-1.example.com:5000"],
        )
        self.assertNotIn("pve.", str(parsed_daemon_json))

    def test_daemon_json_content_renders_as_valid_json_with_one_newline(self):
        task = _daemon_json_task()
        content_expr = task["ansible.builtin.copy"]["content"]
        defaults = yaml.safe_load((DOCKER_ENGINE / "defaults" / "main.yml").read_text())
        variables = _mark_templates(
            {
                **defaults,
                **PACKAGE_CACHES,
                "groups": {"registry_group": ["registry-1"]},
                "hostvars": {"localhost": {"tofu_data": {"constants": {"service_ports": {"registry": 5000}}}}},
                "tofu_data": {"domain": "example.com"},
                "ansible_facts": {"virtualization_type": "lxc"},
            }
        )
        templar = Templar(loader=DataLoader(), variables=variables)
        rendered = templar.template(trust_as_template(content_expr))
        self.assertTrue(rendered.endswith("\n"))
        self.assertFalse(rendered.endswith("\n\n"))
        parsed = json.loads(rendered)
        self.assertEqual(parsed["registry-mirrors"], ["http://registry-1.example.com:5000"])
        self.assertEqual(parsed["storage-driver"], "fuse-overlayfs")

    def test_docker_vms_gather_the_facts_the_netplan_override_needs(self):
        # The netplan override is templated from facts (the VM's own default
        # interface and gateway); a play with gather_facts: false only has
        # them when a task explicitly gathers them.
        play = _play("Configure Docker registry mirror on docker hosts")
        self.assertFalse(play.get("gather_facts", True))
        tasks = list(_tasks(play))
        gather = next(t for t in tasks if t["name"] == "Gather the default route")
        self.assertIn("docker_vms", str(gather["when"]))
        self.assertIn(
            "ansible_default_ipv4", gather["ansible.builtin.setup"]["filter"]
        )
        remove_task = next(
            t for t in tasks if t["name"] == "Remove the hand-placed resolver override"
        )
        self.assertEqual(remove_task["ansible.builtin.file"]["path"], "/etc/netplan/60-dns-interim.yaml")
        self.assertEqual(remove_task["ansible.builtin.file"]["state"], "absent")
        override_task = next(
            t for t in tasks if t["name"] == "Configure the estate resolver on docker VMs"
        )
        self.assertIn("docker_vms", str(override_task["when"]))
        dest = override_task["ansible.builtin.copy"]["dest"]
        dest_basename = dest.rsplit("/", 1)[-1]
        # Netplan concatenates nameserver lists across files in lexical
        # order; this file's address is only tried first if its name sorts
        # before the cloud-init file's.
        self.assertEqual(sorted([dest_basename, "50-cloud-init.yaml"])[0], dest_basename)
        self.assertEqual(override_task["ansible.builtin.copy"]["mode"], "0600")
        flush = next(
            t for t in tasks if t["name"] == "Apply any pending netplan/resolver changes before the probe"
        )
        self.assertEqual(flush["ansible.builtin.meta"], "flush_handlers")
        probe = next(
            t for t in tasks if t["name"] == "Verify a guest name resolves through the new resolver"
        )
        self.assertIn("apt_cacher_group", str(probe["when"]))
        self.assertIs(probe.get("changed_when"), False)
        self.assertIn("getent hosts", probe["ansible.builtin.command"]["cmd"])

    def test_the_netplan_override_renders_the_interface_gateway_and_domain(self):
        # A real Templar render of the ACTUAL override content, not a
        # reimplementation of it.
        play = _play("Configure Docker registry mirror on docker hosts")
        task = next(
            t for t in _tasks(play) if t["name"] == "Configure the estate resolver on docker VMs"
        )
        content_expr = trust_as_template(task["ansible.builtin.copy"]["content"])
        variables = _mark_templates(
            {
                "ansible_facts": {
                    "default_ipv4": {"interface": "eth0", "gateway": "192.0.2.1"}
                },
                "tofu_data": {"domain": "example.com"},
            }
        )
        templar = Templar(loader=DataLoader(), variables=variables)
        rendered = templar.template(content_expr)
        parsed = yaml.safe_load(rendered)
        iface = parsed["network"]["ethernets"]["eth0"]
        self.assertEqual(iface["nameservers"]["addresses"], ["192.0.2.1"])
        self.assertEqual(iface["nameservers"]["search"], ["example.com"])

    def test_every_scenario_runs_on_the_upstream_image(self):
        scenarios = [d for d in MOLECULE.iterdir() if (d / "molecule.yml").exists()]
        self.assertGreater(len(scenarios), 0)
        for scenario in scenarios:
            with self.subTest(scenario=scenario.name):
                config = yaml.safe_load((scenario / "molecule.yml").read_text())
                for platform in config["platforms"]:
                    self.assertEqual(platform.get("image"), BASE_IMAGE, platform["name"])
                    self.assertTrue(platform.get("pre_build_image"), platform["name"])
                    self.assertNotIn("dockerfile", platform, platform["name"])
                # The prepare playbook molecule runs: the scenario's own, or the
                # one provisioner.playbooks points it at.
                prepare = ((config.get("provisioner") or {}).get("playbooks") or {}).get("prepare", "prepare.yml")
                tasks = list(_tasks(yaml.safe_load((scenario / prepare).read_text())))
                includes = [t.get("ansible.builtin.include_tasks") for t in tasks]
                self.assertIn(SHARED_TASK, includes)
                # The boot wait is the first thing after the connection wait:
                # any module that runs before it can lose its /tmp payload.
                connected = next(i for i, t in enumerate(tasks) if "ansible.builtin.wait_for_connection" in t)
                self.assertEqual(includes[connected + 1], BOOT_WAIT, scenario.name)

    def test_https_repositories_bypass_the_cache(self):
        # apt's https method inherits the http proxy when its own is unset, and
        # the cache does not tunnel TLS -- an https repository would then be
        # skipped silently.
        path = MOLECULE / "resources" / "tasks" / "apt_proxy.yml"
        self.assertIn('Acquire::https::Proxy "DIRECT";', path.read_text())


if __name__ == "__main__":
    unittest.main()
