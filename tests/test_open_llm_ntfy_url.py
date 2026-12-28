"""The NTFY_URL promoted with the open-llm fields is the server that the ntfy role serves."""

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

from health_probes_check_mode_support import role_file
from secrets_collection_support import SECRETS_ROLES


def _render(expression, variables):
    return Templar(loader=DataLoader(), variables=variables).template(trust_as_template(expression))


def test_the_ntfy_url_is_promoted_with_the_open_llm_fields(monkeypatch):
    bucket = yaml.safe_load((SECRETS_ROLES / "openbao/defaults/main/01b-app-secrets.yml").read_text())
    defaults = yaml.safe_load(role_file("roles/ntfy_docker/defaults/main.yml").read_text())
    assert bucket["openbao_promoted_app_secrets"]["open-llm"]["NTFY_URL"] == "openbao_open_llm_ntfy_url"
    monkeypatch.setenv("PROXMOX_SUBDOMAIN", "example.test")
    url = _render(bucket["openbao_open_llm_ntfy_url"], {})
    assert url == "https://ntfy.example.test"
    # The publisher and the consumer name the same server.
    assert url == _render(defaults["ntfy_docker_base_url"], {"ntfy_docker_container_name": "ntfy"})
