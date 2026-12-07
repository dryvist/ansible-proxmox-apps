"""The ARC k3s host is wired as a standalone server using upstream role facts."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
K3S_TASKS = yaml.safe_load(
    (ROOT / "roles" / "github_runner_arc" / "tasks" / "k3s.yml").read_text(
        encoding="utf-8"
    )
)
RUNNER_PLAYS = yaml.safe_load(
    (ROOT / "playbooks" / "site" / "04b-github-runners.yml").read_text(
        encoding="utf-8"
    )
)


def test_k3s_role_uses_upstream_single_node_control_node_selection():
    matches = [
        task
        for task in K3S_TASKS
        if task.get("name") == "Install k3s (single-node server)"
    ]

    assert len(matches) == 1
    include_role = matches[0]["ansible.builtin.include_role"]
    role_vars = matches[0]["vars"]

    assert include_role["name"] == "xanmanning.k3s"
    assert role_vars["k3s_build_cluster"] is False
    assert "k3s_control_node" not in role_vars

    gather_facts = next(
        task
        for task in K3S_TASKS
        if task.get("name") == "Gather the minimal facts the k3s role reads"
    )
    assert "ansible_facts.fqdn is not defined" in gather_facts["when"]


def test_arc_play_targets_dynamic_enabled_host_group():
    runner_play = next(
        play
        for play in RUNNER_PLAYS
        if play.get("name") == "Deploy GitHub Actions runners"
    )
    group_by = next(
        task
        for task in runner_play["tasks"]
        if "ansible.builtin.group_by" in task
    )
    arc_group = group_by["ansible.builtin.group_by"]["key"]
    assert arc_group == "github_runner_arc"
    assert group_by["when"] == "github_runner_arc_enabled | default(false) | bool"

    arc_play = next(
        play
        for play in RUNNER_PLAYS
        if any(
            task.get("name") == "Include github_runner_arc role"
            for parent in play.get("tasks", [])
            for task in parent.get("block", [])
        )
    )
    assert arc_play["hosts"] == arc_group
