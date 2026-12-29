"""Additional role contracts for first-install service actions."""

import pytest

from service_check_mode_contract_support import assert_case

CASES = [
    {
        "role": "traefik",
        "probes": [("tasks/main.yml", "Check for the Traefik systemd unit", "traefik_unit_file", "/etc/systemd/system/traefik.service")],
        "tasks": [("tasks/main.yml", "Enable + start Traefik", "not ansible_check_mode or traefik_unit_file.stat.exists")],
        "handlers": [("Restart traefik", "not ansible_check_mode or traefik_unit_file.stat.exists")],
    },
    {
        "role": "service_deadman",
        "probes": [("tasks/main.yml", "Check for the validator systemd timer unit", "service_deadman_timer_unit_file", "/etc/systemd/system/{{ service_deadman_service_name }}.timer")],
        "tasks": [("tasks/main.yml", "Enable and start the validator timer", "not ansible_check_mode or service_deadman_timer_unit_file.stat.exists")],
        "handlers": [("Reload systemd and restart deadman timer", "not ansible_check_mode or service_deadman_timer_unit_file.stat.exists")],
    },
    {
        "role": "ntfy_docker",
        "probes": [
            ("tasks/slack_fanout.yml", "Check for the ntfy-to-slack systemd unit template", "ntfy_docker_slack_unit_file", "/etc/systemd/system/ntfy-to-slack@.service"),
            ("tasks/zammad_subscriber.yml", "Check for the ntfy subscriber systemd unit", "ntfy_docker_subscriber_unit_file", "/etc/systemd/system/ntfy-subscribe.service"),
            ("tasks/canary.yml", "Check for the ntfy canary systemd timer", "ntfy_docker_canary_timer_unit_file", "/etc/systemd/system/ntfy-canary.timer"),
        ],
        "tasks": [
            ("tasks/slack_fanout.yml", "Enable and start every ntfy-to-slack instance", "not ansible_check_mode or ntfy_docker_slack_unit_file.stat.exists"),
            ("tasks/zammad_subscriber.yml", "Enable and start the ntfy subscriber", "not ansible_check_mode or ntfy_docker_subscriber_unit_file.stat.exists"),
            ("tasks/canary.yml", "Enable and start the ntfy canary timer", "not ansible_check_mode or ntfy_docker_canary_timer_unit_file.stat.exists"),
        ],
        "handlers": [
            ("Restart ntfy-to-slack instances", "not ansible_check_mode or ntfy_docker_slack_unit_file.stat.exists"),
            ("Restart ntfy subscriber", "not ansible_check_mode or ntfy_docker_subscriber_unit_file.stat.exists"),
            ("Restart ntfy canary timer", "not ansible_check_mode or ntfy_docker_canary_timer_unit_file.stat.exists"),
        ],
    },
    {
        "role": "cribl_stream",
        "installs": [("tasks/github_actions.yml", "Deploy the Cribl OpenBao Agent systemd units", "cribl_stream_github_agent_units")],
        "probes": [
            ("tasks/main.yml", "Check for the Cribl Stream systemd unit", "cribl_stream_unit_file", "/etc/systemd/system/cribl.service"),
        ],
        "tasks": [
            ("tasks/main.yml", "Ensure Cribl Stream service is running", "not ansible_check_mode or cribl_stream_unit_file.stat.exists"),
            ("tasks/main.yml", "Rotate the management API admin credential off the vendor default", "not ansible_check_mode or cribl_stream_unit_file.stat.exists"),
            ("tasks/github_actions.yml", "Enable each Cribl OpenBao Agent and restart only when its own files change", "not ansible_check_mode or not item.changed"),
        ],
        "handlers": [
            ("Restart cribl stream", "not ansible_check_mode or cribl_stream_unit_file.stat.exists"),
        ],
    },
]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["role"])
def test_first_install_service_actions_have_check_mode_gates(case):
    assert_case(case)
