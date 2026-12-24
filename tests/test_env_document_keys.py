"""The load play keeps the settings that the OpenBao role reads from the env document."""

from pathlib import Path
import re

import pytest
import yaml

from app_agent_helpers import _task


LOAD_PLAY = Path(__file__).resolve().parents[1] / "playbooks" / "site" / "00-load-and-telemetry.yml"


def _kept_keys():
    plays = yaml.safe_load(LOAD_PLAY.read_text(encoding="utf-8"))
    keep = next(
        _task(play["tasks"], name)
        for play in plays
        for name in [t.get("name", "") for t in play.get("tasks", [])]
        if name.startswith("Keep AppRole pairs")
    )
    return keep["vars"]["_kept_keys"].strip()


@pytest.mark.parametrize(
    "key",
    [
        "OPENBAO_GITHUB_RUNNER_REGISTER_OWNERS",
        "OPENBAO_GITHUB_PR_RECONCILE_REPOSITORY",
        "OPENBAO_GITHUB_PR_RECONCILE_OWNERS",
        "OPENBAO_GITHUB_PR_RECONCILE_CALLER_OWNERS",
    ],
)
def test_the_key_and_no_longer_name_survives_the_load_play(key):
    assert re.match(_kept_keys(), key)
    assert not re.match(_kept_keys(), key + "_EXTRA")
