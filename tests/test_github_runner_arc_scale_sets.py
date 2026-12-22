"""ARC defaults and tasks support organization and enterprise scale sets."""

from pathlib import Path

import yaml

from app_agent_helpers import _render


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles" / "github_runner_arc"
DEFAULTS = yaml.safe_load((ROLE / "defaults" / "main.yml").read_text(encoding="utf-8"))
TASKS = yaml.safe_load((ROLE / "tasks" / "arc.yml").read_text(encoding="utf-8"))


def _render_default(name, **extra):
    return _render_value(DEFAULTS[name], **extra)


def _render_value(value, **extra):
    return _render(value, {**DEFAULTS, "github_runner_arc_org": "example", **extra})


def test_organization_defaults_render_the_url_and_single_default_scale_set():
    url = _render_default("github_runner_arc_config_url", github_runner_arc_enterprise_name="")
    scale_sets = DEFAULTS["github_runner_arc_scale_sets"]

    assert url == "https://github.com/example"
    assert len(scale_sets) == 1
    assert _render_value(scale_sets[0]["name"]) == "arc-runner-set"
    assert _render_value(scale_sets[0]["release_name"]) == "arc-runner-set"


def test_enterprise_defaults_render_the_enterprise_url():
    assert (
        _render_default(
            "github_runner_arc_config_url",
            github_runner_arc_enterprise_name="example-enterprise",
        )
        == "https://github.com/enterprises/example-enterprise"
    )


def test_runner_container_names_its_image_command_and_environment():
    scale_set_task = next(
        task
        for task in TASKS
        if str(task.get("kubernetes.core.helm", {}).get("chart_ref", "")).endswith(
            "gha-runner-scale-set"
        )
    )
    containers = scale_set_task["kubernetes.core.helm"]["values"]["template"]["spec"]["containers"]
    runner = next(container for container in containers if container["name"] == "runner")

    assert _render_value(runner["image"]) == DEFAULTS["github_runner_arc_runner_image"]
    assert DEFAULTS["github_runner_arc_runner_image"].startswith("ghcr.io/home-operations/actions-runner:")
    assert runner["command"] == ["/home/runner/run.sh"]
    env = {entry["name"]: entry["value"] for entry in runner["env"]}
    cache = "http://cache.example.com:3142"
    assert _render_value(env["APT_PROXY_URL"], github_runner_apt_proxy_url=cache) == cache
    assert not _render_value(env["APT_PROXY_URL"], github_runner_apt_proxy_url=None)
    address = "https://openbao.example.com"
    assert _render_value(env["OPENBAO_ADDR"], github_runner_bao_addr=address) == address


def test_listener_pods_and_their_metrics_service_use_the_controller_namespace():
    listener_label = "app.kubernetes.io/component=runner-scale-set-listener"
    wait = next(
        task
        for task in TASKS
        if listener_label in task.get("kubernetes.core.k8s_info", {}).get("label_selectors", [])
    )
    service = next(
        task
        for task in TASKS
        if task.get("kubernetes.core.k8s", {}).get("definition", {}).get("kind") == "Service"
    )
    stale_service = next(
        task
        for task in TASKS
        if task.get("kubernetes.core.k8s", {}).get("kind") == "Service"
        and task["kubernetes.core.k8s"].get("state") == "absent"
    )

    controller_namespace = "{{ github_runner_arc_controller_namespace }}"
    assert wait["kubernetes.core.k8s_info"]["namespace"] == controller_namespace
    assert service["kubernetes.core.k8s"]["definition"]["metadata"]["namespace"] == controller_namespace
    assert (
        stale_service["kubernetes.core.k8s"]["namespace"]
        == "{{ github_runner_arc_scale_set_namespace }}"
    )
    assert TASKS.index(stale_service) < TASKS.index(service)


def test_scale_set_chart_loops_and_token_references_are_hidden():
    matching = [
        task
        for task in TASKS
        if str(task.get("kubernetes.core.helm", {}).get("chart_ref", "")).endswith(
            "gha-runner-scale-set"
        )
    ]

    assert len(matching) == 1
    assert matching[0]["loop"] == "{{ github_runner_arc_scale_sets }}"

    for task in TASKS:
        serialized = yaml.safe_dump(task)
        if "github_token" in serialized or "ACCESS_TOKEN" in serialized:
            assert task.get("no_log") is True
