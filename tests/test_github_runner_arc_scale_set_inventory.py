"""Validate the ARC scale sets declared for the runner inventory."""

from pathlib import Path
import re

import yaml

from app_agent_helpers import _render


ROOT = Path(__file__).resolve().parents[1]
HOST_VARS = ROOT / "inventory" / "host_vars" / "docker-host-540.yml"
INVENTORY = yaml.safe_load(HOST_VARS.read_text(encoding="utf-8"))
SCALE_SETS = INVENTORY["github_runner_arc_scale_sets"]

GROUPS = {"runners-public", "runners-private"}
LANE_LABEL = {"review": "review", "general": "proxmox", "heavy": "heavy"}
NAMES = {
    "arc-review-public",
    "arc-review-private",
    "arc-general-public",
    "arc-general-private",
    "arc-heavy-public",
}
LABEL_VARIABLES = {
    **yaml.safe_load((ROOT / "roles" / "github_runner" / "defaults" / "main" / "00-runner.yml").read_text(encoding="utf-8")),
    **yaml.safe_load((ROOT / "inventory" / "group_vars" / "docker_vms.yml").read_text(encoding="utf-8")),
    **INVENTORY,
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
    assert set(names) == NAMES

    for scale_set in SCALE_SETS:
        assert REQUIRED_KEYS <= scale_set.keys()
        assert scale_set["group"] in GROUPS
        assert scale_set["min_runners"] <= scale_set["max_runners"]
        lane = scale_set["name"].split("-")[1]
        labels = _render(_render(scale_set["labels"], LABEL_VARIABLES), LABEL_VARIABLES).split(",")
        assert labels[-1] == LANE_LABEL[lane]
        assert ("self-hosted" in labels) == (lane != "review")
        assert scale_set["release_name"] == scale_set["name"]

    max_request_mib = sum(
        scale_set["max_runners"] * _memory_mib(scale_set["memory_request"])
        for scale_set in SCALE_SETS
    )
    idle_floor_mib = sum(
        scale_set["min_runners"] * _memory_mib(scale_set["memory_request"])
        for scale_set in SCALE_SETS
    )

    assert max_request_mib <= (60 - 2) * 1024
    assert idle_floor_mib <= 12 * 1024


def test_review_pods_keep_their_work_folder_in_memory_inside_their_limit():
    tasks = yaml.safe_load((ROOT / "roles" / "github_runner_arc" / "tasks" / "arc.yml").read_text(encoding="utf-8"))
    volumes = next(
        task["kubernetes.core.helm"]["values"]["template"]["spec"]["volumes"]
        for task in tasks
        if task["name"] == "Install the ARC runner scale sets"
    )

    for scale_set in SCALE_SETS:
        rendered = _render(volumes, {"item": scale_set})
        if scale_set["name"].startswith("arc-review-"):
            assert rendered == [{"name": "work", "emptyDir": {"medium": "Memory", "sizeLimit": scale_set["work_memory"]}}]
            assert 2 * _memory_mib(scale_set["work_memory"]) <= _memory_mib(scale_set["memory_limit"])
        else:
            assert rendered == []
