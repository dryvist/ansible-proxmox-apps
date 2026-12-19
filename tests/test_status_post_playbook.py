"""The shared status-post engine gates, reads and renders report-list data."""

from pathlib import Path

import yaml

from metric_scale_support import _render, expected_mark, metric_scale, no_value_mark
from status_post_tasks import load_status_post_plays, status_post_text

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "playbooks/templates"
MESSAGE_TEMPLATE = TEMPLATES / "status-post-message.j2"
REPORTS = ROOT / "playbooks/vars/status-posts.yml"
TRACKER = REPORTS


def _play():
    plays = load_status_post_plays()
    assert len(plays) == 1
    return plays[0]


def _message(rows, instant, history=None, *, scale, title="Tracker status", et="04:35"):
    report = {"id": "tracker", "title": title, "period": "24h", "mode": "daily"}
    return _render(MESSAGE_TEMPLATE, {
        "status_post_report": report,
        "status_post_rows": rows,
        "status_post_generated_et": et,
        "status_post_instant_reads": {"results": instant},
        "status_post_previous_reads": {"results": []},
        "status_post_history_reads": {"results": history or []},
        "status_post_dashboard_base": "",
        "status_metric_scale": scale,
    }, trim_blocks=False, extensions=["jinja2.ext.do"])


def _ok(value):
    return {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(value)]}]}}}


def _series(label, value):
    return {"metric": {"accelerator": label}, "value": [0, str(value)]}


def _reports():
    return yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]


def test_the_run_stays_local_and_unprivileged():
    play = _play()
    assert play["hosts"] == "localhost"
    assert play["connection"] == "local"
    assert play["gather_facts"] is False
    assert play["become"] is False
    assert play["vars"]["ansible_become"] is False


def test_the_gate_asserts_before_any_request():
    tasks = _play()["tasks"]
    first_uri = next(index for index, task in enumerate(tasks) if "ansible.builtin.uri" in task)
    gate = tasks[0]["ansible.builtin.assert"]["that"]
    assert first_uri > 0
    assert "status_post_name is match('^[a-z0-9-]+$')" in gate
    assert "status_post_channel is match('^[A-Za-z0-9_-]+$')" in gate


def test_the_extra_var_wins_over_the_env_fallback():
    selector = _play()["vars"]["status_post_name"]
    assert selector == "{{ status_post | default(lookup('env', 'STATUS_POST'), true) }}"


def test_every_metrics_read_fails_open_and_is_masked():
    tasks = _play()["tasks"]
    reads = [task for task in tasks if "ansible.builtin.uri" in task
             and str(task["ansible.builtin.uri"].get("url", "")).startswith("{{ status_post_metrics_url }}")]
    assert len(reads) == 3
    for task in reads:
        assert task["failed_when"] is False
        assert task["no_log"] is True
        assert task["changed_when"] is False


def test_the_clock_is_read_before_any_request_and_the_title_is_transport_metadata():
    tasks = _play()["tasks"]
    first_uri = next(index for index, task in enumerate(tasks) if "ansible.builtin.uri" in task)
    clock_index = next(index for index, task in enumerate(tasks) if "ansible.builtin.command" in task)
    clock = tasks[clock_index]
    assert clock_index < first_uri
    assert clock["changed_when"] is False
    assert "America/New_York" in str(clock["ansible.builtin.command"]["argv"])
    assert not [task for task in tasks if "status_post_generated_utc" in str(task)]
    builder = next(task for task in tasks if "status_post_message" in task.get("ansible.builtin.set_fact", {}))
    assert builder["vars"]["status_post_generated_et"] == "{{ status_post_eastern_clock.stdout | trim }}"
    post = next(task for task in tasks if task.get("name", "").startswith("Post the status"))
    assert post["ansible.builtin.uri"]["headers"]["Title"] == "{{ status_post_report.title }}"


def test_existing_reports_and_their_metric_rows_are_in_the_single_list():
    reports = _reports()
    tracker = next(report for report in reports if report["id"] == "tracker")
    assert tracker["title"] == "Tracker status"
    assert tracker["metrics"]
    assert all(row.get("query") for row in tracker["metrics"])
    playbook = status_post_text()
    assert "file: vars/status-posts.yml" in playbook
    assert "selectattr('id', 'equalto', status_post_name)" in playbook
    assert "templates/status-post-message.j2" in playbook


def test_a_message_with_every_read_failed_is_all_unmeasured(metric_scale):
    rows = next(report for report in _reports() if report["id"] == "tracker")["metrics"]
    lines = _message(rows, [{"status": -1} for _ in rows], scale=metric_scale).splitlines()
    assert lines[0] == "04:35"
    assert len(lines) == len(rows) + 1
    unmeasured = no_value_mark(metric_scale, "unmeasured")
    assert all(line.startswith(unmeasured) and line.endswith("unmeasured") for line in lines[1:])
    # The notification title is carried once in ntfy metadata, never repeated in the body.
    assert "Tracker status" not in "\n".join(lines)


def test_a_message_renders_rows_in_spec_order_with_history(metric_scale):
    rows = [
        {"component": "Vikunja", "label": "open tasks:", "query": "a", "green": 4000,
         "higher_is_better": False, "sparkline": True},
        {"component": "Zammad", "label": "open tickets:", "query": "b", "green": 500,
         "higher_is_better": False},
    ]
    ranged = [{"status": 200, "status_post_row": rows[0],
               "json": {"data": {"result": [{"values": [[0, "3900"], [1, "4100"]]}]}}}]
    lines = _message(rows, [_ok(4100), _ok(900)], ranged, scale=metric_scale).splitlines()
    assert lines[1] == f"{expected_mark(metric_scale, rows[0], 4100)} Vikunja open tasks: 4100 ▁█ ↑200"
    assert lines[2] == f"{expected_mark(metric_scale, rows[1], 900)} Zammad open tickets: 900"


def test_a_by_row_prints_one_sorted_line_per_series_with_its_own_history(metric_scale):
    row = {"component": "lanes", "label": "tokens, 4 h:", "query": "q", "by": "accelerator", "unit": "%",
           "decimals": 0, "green": 90, "sparkline": True}
    instant = {"status": 200, "json": {"data": {"result": [_series("lane-b", 95), _series("lane-a", 49.6)]}}}
    ranged = [{"status": 200, "status_post_row": row, "json": {"data": {"result": [
        {"metric": {"accelerator": "lane-a"}, "values": [[0, "40"], [1, "50"]]},
        {"metric": {"accelerator": "lane-b"}, "values": [[0, "99"], [1, "95"]]},
    ]}}}]
    lines = _message([row], [instant], ranged, scale=metric_scale).splitlines()
    assert lines[1:] == [
        f"{expected_mark(metric_scale, row, 49.6)} lane-a tokens, 4 h: 50% ▄▅ ↑10",
        f"{expected_mark(metric_scale, row, 95)} lane-b tokens, 4 h: 95% ██ ↓4",
    ]


def test_a_by_row_with_no_series_is_one_unmeasured_line(metric_scale):
    row = {"component": "lanes", "label": "slot duty, 4 h:", "query": "q", "by": "accelerator"}
    empty = {"status": 200, "json": {"data": {"result": []}}}
    assert _message([row], [empty], scale=metric_scale).splitlines()[1:] == [
        f"{no_value_mark(metric_scale, 'unmeasured')} lanes slot duty, 4 h: unmeasured"]
