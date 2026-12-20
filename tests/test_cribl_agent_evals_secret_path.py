"""Cribl Agent Evals reads its existing HEC field through a valid arrangement."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import yaml

from secrets_collection_support import HOMELAB_ROLES


ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = ROOT / "roles/cribl_stream/defaults/main/21-agent-evals-hec.yml"
TASKS = ROOT / "roles/cribl_stream/tasks/agent_evals_hec.yml"


def test_agent_evals_hec_secret_path_and_stored_field():
    defaults = yaml.safe_load(DEFAULTS.read_text(encoding="utf-8"))
    tasks = yaml.safe_load(TASKS.read_text(encoding="utf-8"))
    arrangement = defaults["cribl_stream_agent_evals_hec_secret"]

    plugin = HOMELAB_ROLES.parent / "plugins" / "filter" / "secret_path.py"
    spec = spec_from_file_location("homelab_secret_path", plugin)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    path_filter = module.FilterModule().filters()["secret_path"]

    rendered = {
        "mount": path_filter(arrangement, "mount"),
        "path": path_filter(arrangement, "path"),
        "field": defaults["cribl_stream_agent_evals_hec_field"],
    }
    assert rendered == {
        "mount": "int",
        "path": "splunk/hec-agent-evals/rw",
        "field": "SPLUNK_HEC_AGENT_EVALS_RW_TOKEN",
    }

    lookup = tasks[0]["community.hashi_vault.vault_kv2_get"]
    assert lookup["engine_mount_point"] == (
        "{{ cribl_stream_agent_evals_hec_secret | dryvist.homelab.secret_path('mount') }}"
    )
    assert lookup["path"] == (
        "{{ cribl_stream_agent_evals_hec_secret | dryvist.homelab.secret_path('path') }}"
    )
    token_expression = tasks[1]["ansible.builtin.set_fact"][
        "cribl_stream_agent_evals_hec_token"
    ]
    assert "cribl_stream_agent_evals_hec_field" in token_expression
    assert "secret_path('field')" not in token_expression
