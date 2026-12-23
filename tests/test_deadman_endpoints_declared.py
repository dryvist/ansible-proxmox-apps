"""Render per-host deadman receivers and exercise the matching pusher URLs."""

from __future__ import annotations

import re
import shlex
import subprocess
from pathlib import Path

import yaml
from ansible import constants as C
from ansible.inventory.manager import InventoryManager
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template
from ansible.vars.hostvars import HostVars
from ansible.vars.manager import VariableManager

from health_probes_check_mode_support import role_file

ROOT = Path(__file__).resolve().parents[1]


def test_deadman_endpoints_follow_host_checks_and_pusher_urls(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "INVENTORY_ENABLED", ["yaml"])
    inventory_file = tmp_path / "inventory.yml"
    inventory_file.write_text(yaml.safe_dump({
        "all": {
            "hosts": {"status-fixture": {}},
            "children": {"docker_vms": {"hosts": {
                "runner.alpha_1": {"github_runner_replicas": 2},
                "runner.beta_2": {"github_runner_replicas": 0},
            }}},
        },
    }))
    loader = DataLoader()
    (tmp_path / "group_vars").symlink_to(ROOT / "inventory/group_vars", target_is_directory=True)
    inventory = InventoryManager(loader=loader, sources=[str(inventory_file)])
    manager = VariableManager(loader=loader, inventory=inventory)
    HostVars(inventory=inventory, variable_manager=manager, loader=loader)
    variables = manager.get_vars(host=inventory.get_host("status-fixture"))
    assert variables["media_default_quality_profile"] == "HD - 720p/1080p"
    variables.update(loader.load_from_file(
        str(ROOT / "roles/status_stack/defaults/main.yml"), trusted_as_template=True,
    ))
    variables.update({
        "ansible_managed": "test fixture",
        "ingress_domain": "example.test",
        "status_stack_deadman_token": "fixture-token",
        "status_stack_kuma_keystones": [],
        "status_stack_oidc_clients": [],
    })
    templar = Templar(loader=loader, variables=variables)
    rendered = templar.template(trust_as_template(
        (ROOT / "roles/status_stack/templates/gatus-config.yaml.j2").read_text(),
    ))
    (tmp_path / "gatus.yaml").write_text(rendered)
    endpoints = yaml.safe_load(rendered)["external-endpoints"]
    by_name = {endpoint["name"]: endpoint for endpoint in endpoints}
    expected = {
        "github-runner-pool-runner.alpha_1": "5m",
        "github-runner-data-disk-runner.alpha_1": "5m",
        "github-runner-data-disk-runner.beta_2": "5m",
        "download-vpn": "10m",
        "sqlite-backup": "26h",
    }
    assert {name: ep["heartbeat"]["interval"] for name, ep in by_name.items()} == expected
    assert len(endpoints) == len(expected)
    for endpoint in endpoints:
        assert endpoint["alerts"] == [{
            "type": "ntfy", "failure-threshold": 1, "success-threshold": 1,
            "minimum-reminder-interval": "24h",
        }]

    for host in inventory.get_hosts("docker_vms"):
        host_variables = manager.get_vars(host=host)
        host_variables.update(loader.load_from_file(
            str(role_file("roles/service_deadman/defaults/main.yml")), trusted_as_template=True,
        ))
        host_variables.update({
            "ansible_managed": "test fixture", "ingress_domain": "example.test",
            "service_deadman_gatus_token": "fixture-token",
            "service_deadman_hc_url": "", "service_deadman_hc_ping_key": "",
            "service_deadman_offsite_hc_url": "",
            "service_deadman_state_dir": str(tmp_path / "state"),
        })
        host_templar = Templar(loader=loader, variables=host_variables)
        script = host_templar.template(trust_as_template(
            (role_file("roles/service_deadman/templates/service-deadman-validate.sh.j2")).read_text(),
        ))
        (tmp_path / f"{host.name}.sh").write_text(script)
        # Run the rendered report function with a local curl recorder. Probes
        # are below the first check marker and are not executed by this fixture.
        functions = script.partition("\n# --- ")[0]
        for check in host_templar.template(trust_as_template("{{ service_deadman_checks }}")):
            endpoint = by_name[f"{check['name']}-{host.name}"]
            key = "_".join(re.sub(r"[ ._,/#+&]", "-", endpoint[field]) for field in ("group", "name"))
            capture = tmp_path / "curl-arguments.txt"
            subprocess.run([
                "bash", "-c",
                f"curl() {{ printf '%s\\n' \"$@\" > {shlex.quote(str(capture))}; }}\n"
                + functions + f"\ngatus_report {shlex.quote(check['name'])} true OK\n",
            ], check=True, capture_output=True, text=True)
            assert capture.read_text().splitlines()[-1] == (
                f"https://gatus.example.test/api/v1/endpoints/{key}/external"
            )
