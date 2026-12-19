"""The shared deadman check catalog determines which hosts resolve the token."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from ansible.errors import AnsibleTemplatePluginError
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

ROOT = Path(__file__).resolve().parent.parent
INVENTORY_VARS = yaml.safe_load(
    (ROOT / "inventory/group_vars/all/service_deadman.yml").read_text()
)


def _render(expression: str, variables: dict[str, object]) -> object:
    return Templar(loader=DataLoader(), variables=variables).template(
        trust_as_template(expression)
    )


def test_deadman_check_hosts_resolve_the_shared_gatus_token_lookup():
    token_expression = INVENTORY_VARS["service_deadman_gatus_token"]
    normalized_expression = " ".join(token_expression.split())
    checks_expression = " ".join(INVENTORY_VARS["service_deadman_checks"].split())
    assert "{{" in token_expression and "}}" in token_expression
    assert "hostvars['localhost'].openbao_secrets_by_domain['monitoring']" in normalized_expression
    assert "GATUS_EXTERNAL_TOKEN" in normalized_expression
    assert "service_deadman_checks | length > 0" in normalized_expression
    assert "default(undef(), true) | mandatory(" in normalized_expression
    assert "selectattr('key', 'in', group_names)" in checks_expression

    for group_name, declared_checks in INVENTORY_VARS["service_deadman_group_checks"].items():
        effective_checks = declared_checks
        if group_name == "docker_vms":
            effective_checks = [
                check for check in declared_checks if check["name"] != "github-runner-pool"
            ]
        assert effective_checks, f"{group_name} has no effective deadman check"

        token = _render(
            token_expression,
            {
                "service_deadman_checks": effective_checks,
                "hostvars": {
                    "localhost": {
                        "openbao_secrets_by_domain": {
                            "monitoring": {"GATUS_EXTERNAL_TOKEN": "fixture-token"}
                        }
                    }
                },
            },
        )
        assert token == "fixture-token", f"{group_name} did not resolve the shared token"

    assert _render(token_expression, {"service_deadman_checks": []}) == ""
    with pytest.raises(AnsibleTemplatePluginError, match="Gatus deadman token is missing"):
        _render(token_expression, {"service_deadman_checks": [{"name": "test"}]})
