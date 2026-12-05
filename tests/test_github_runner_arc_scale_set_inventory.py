"""Validate the ARC scale sets declared for the runner inventory."""

from pathlib import Path
import re

import yaml


ROOT = Path(__file__).resolve().parents[1]
HOST_VARS = ROOT / "inventory" / "host_vars" / "docker-host-540.yml"
INVENTORY = yaml.safe_load(HOST_VARS.read_text(encoding="utf-8"))
SCALE_SETS = INVENTORY["github_runner_arc_scale_sets"]

GROUPS = {"runners-public", "runners-private"}
EXPECTED_LABELS = {
    "arc-review-public": "Linux,X64,terraform,terrakube,review",
    "arc-review-private": "Linux,X64,terraform,terrakube,review",
    "arc-general-public": "self-hosted,Linux,X64,terraform,terrakube,proxmox",
    "arc-general-private": "self-hosted,Linux,X64,terraform,terrakube,proxmox",
    "arc-heavy-public": "self-hosted,Linux,X64,heavy",
}
REQUIRED_KEYS = {"name", "release_name", "group", "labels"}


def _memory_mib(value):
    match = re.fullmatch(r"(\d+)(Mi|Gi)", str(value))
    assert match is not None
    amount = int(match.group(1))
    return amount * 1024 if match.group(2) == "Gi" else amount


def test_arc_scale_sets_fit_the_inventory_memory_budget():
    names = [scale_set["name"] for scale_set in SCALE_SETS]
    release_names = [scale_set["release_name"] for scale_set in SCALE_SETS]

    assert len(names) == len(set(names))
    assert len(release_names) == len(set(release_names))
    assert set(names) == set(EXPECTED_LABELS)

    for scale_set in SCALE_SETS:
        assert REQUIRED_KEYS <= scale_set.keys()
        assert scale_set["group"] in GROUPS
        assert scale_set["min_runners"] <= scale_set["max_runners"]
        assert scale_set["labels"] == EXPECTED_LABELS[scale_set["name"]]
        assert scale_set["release_name"] == scale_set["name"]

    review_and_general_max_mib = sum(
        scale_set["max_runners"] * _memory_mib(scale_set["memory_request"])
        for scale_set in SCALE_SETS
        if scale_set["name"].startswith(("arc-review-", "arc-general-"))
    )
    idle_floor_mib = sum(
        scale_set["min_runners"] * _memory_mib(scale_set["memory_request"])
        for scale_set in SCALE_SETS
    )

    assert review_and_general_max_mib <= 48 * 1024
    assert idle_floor_mib <= 12 * 1024
