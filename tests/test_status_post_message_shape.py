"""The shared status renderer changes bands and keeps posts within Slack limits."""

from pathlib import Path

import yaml

from metric_scale_support import _render, expected_mark, marks, metric_scale, no_value_mark

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "playbooks/templates"
MESSAGE_TEMPLATE = TEMPLATES / "status-post-message.j2"
REPORTS = ROOT / "playbooks/vars/status-posts.yml"
DASH_BASE = "https://grafana.example.test"
GPU_HOSTS = ("host-a", "host-b", "host-c")


def _rank(scale, mark):
    colored = marks(scale)
    plain = [entry["mark"] for entry in scale["no_value"]]
    if mark in colored:
        return colored.index(mark)
    if mark in plain:
        return -(plain.index(mark) + 1)
    return 0


def _message(report, rows, instant, *, scale, et="04:35", base=DASH_BASE,
             history=None, previous=None):
    return _render(MESSAGE_TEMPLATE, {
        "status_post_report": report,
        "status_post_rows": rows,
        "status_post_generated_et": et,
        "status_post_instant_reads": {"results": instant},
        "status_post_previous_reads": {"results": previous or []},
        "status_post_history_reads": {"results": history or []},
        "status_post_dashboard_base": base,
        "status_metric_scale": scale,
    }, trim_blocks=False, extensions=["jinja2.ext.do"])


def _ok(value):
    return {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(value)]}]}}}


def _series(host, value):
    return {"metric": {"accelerator": host}, "value": [0, str(value)]}


def _gpu_daily():
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    return next(report for report in reports if report["id"] == "gpu-daily")


def test_change_mode_with_no_band_change_renders_nothing(metric_scale):
    row = {"component": "lanes", "label": "busy:", "query": "q", "by": "accelerator",
           "unit": "%", "decimals": 0, "green": 50}
    report = {"id": "gpu", "title": "GPU", "mode": "change", "period": "1h"}
    now = {"status": 200, "json": {"data": {"result": [_series("host-a", 52)]}}}
    previous = {"status": 200, "json": {"data": {"result": [_series("host-a", 54)]}}}
    assert _message(report, [row], [now], scale=metric_scale, previous=[previous]) == ""


def test_change_mode_renders_only_the_line_that_changed_band(metric_scale):
    row = {"component": "lanes", "label": "busy:", "query": "q", "by": "accelerator",
           "unit": "%", "decimals": 0, "green": 50}
    report = {"id": "gpu", "title": "GPU", "mode": "change", "period": "1h"}
    now = {"status": 200, "json": {"data": {"result": [_series("host-a", 100), _series("host-b", 52)]}}}
    previous = {"status": 200, "json": {"data": {"result": [_series("host-a", 0), _series("host-b", 54)]}}}
    text = _message(report, [row], [now], scale=metric_scale, previous=[previous])
    lines = text.splitlines()
    assert lines == [
        "04:35",
        f"{expected_mark(metric_scale, row, 100)} host-a busy: 0% -> 100%",
    ]
    assert "host-b" not in text


def test_idle_gpu_busy_slots_use_the_good_band_from_report_data(metric_scale):
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    report = next(item for item in reports if item["id"] == "gpu")
    row = report["metrics"][0]
    assert row["higher_is_better"] is False
    current = {"status": 200, "json": {"data": {"result": [_series("host-a", 0)]}}}
    previous = {"status": 200, "json": {"data": {"result": [_series("host-a", 20)]}}}

    text = _message(report, [row], [current], scale=metric_scale, previous=[previous])

    mark = text.splitlines()[1].split(" ", 1)[0]
    assert mark == expected_mark(metric_scale, row, 0)
    assert mark != marks(metric_scale)[0]


def test_idle_gpu_tokens_use_neutral_mark_from_report_data(metric_scale):
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    report = next(item for item in reports if item["id"] == "gpu")
    row = next(item for item in report["metrics"] if item["label"] == "tokens, 1 h:")
    assert row["idle_ok"] is True
    assert expected_mark(metric_scale, row, 0) == marks(metric_scale)[0]
    current = {"status": 200, "json": {"data": {"result": [_series("host-a", 0)]}}}
    previous = {"status": 200, "json": {"data": {"result": [_series("host-a", 20)]}}}

    text = _message(report, [row], [current], scale=metric_scale, previous=[previous])

    mark = text.splitlines()[1].split(" ", 1)[0]
    assert mark != marks(metric_scale)[0]
    assert mark == no_value_mark(metric_scale, "informational")


def test_the_daily_gpu_report_has_one_sparkline_line_per_host_and_one_link(metric_scale):
    report = _gpu_daily()
    rows = report["metrics"]
    values = ((10, 30, 50), (20, 40, 60), (30, 50, 70))
    instant = [
        {"status": 200, "json": {"data": {"result": [
            _series(host, row_values[index]) for host, row_values in zip(GPU_HOSTS, values)
        ]}}}
        for index in range(3)
    ]
    history = [{
        "status": 200,
        "status_post_row": rows[0],
        "json": {"data": {"result": [
            {"metric": {"accelerator": host}, "values": [[0, "5"], [3600, "10"], [7200, "15"]]}
            for host in GPU_HOSTS
        ]}},
    }]
    text = _message(report, rows, instant, scale=metric_scale, history=history)
    lines = text.splitlines()
    assert len(lines) <= 8
    assert lines[0] == "04:35"
    assert len(lines) == len(GPU_HOSTS) + 2
    assert all(host in line and "busy:" in line and "tokens " in line and "prompt cache " in line
               for host, line in zip(GPU_HOSTS, lines[1:-1]))
    assert all("▂" in line or "▃" in line or "▄" in line or "▅" in line for line in lines[1:-1])

    link = f"<{DASH_BASE}/d/local-llm-scoreboard|dashboard>"
    assert lines[-1] == link
    assert text.count(link) == 1
    assert report["title"] not in text
    assert (report["title"] + text).count(report["title"]) == 1
    assert len(report["title"]) + 4 + len(text.rstrip("\n")) <= 400


def test_unmeasured_rows_sort_before_colored_ones_when_cut(metric_scale):
    rows = [{"component": "lane", "label": f"row{i}:", "query": f"q{i}", "green": 100}
            for i in range(8)]
    instant = [{"status": -1}] + [_ok(100) for _ in range(7)]
    report = {"id": "sample", "title": "Tracker status", "mode": "daily"}
    lines = _message(report, rows, instant, scale=metric_scale).splitlines()
    assert len(lines) <= 8
    assert lines[0] == "04:35"
    assert lines[1].startswith(no_value_mark(metric_scale, "unmeasured"))
    best = expected_mark(metric_scale, rows[0], 100)
    assert all(line.startswith(best) for line in lines[2:7])
    assert lines[-1] == "+2 more"


def test_rows_keep_spec_order_when_the_post_fits(metric_scale):
    rows = [{"component": "lane", "label": f"row{i}:", "query": f"q{i}", "green": 100}
            for i in range(3)]
    instant = [_ok(100), _ok(0), _ok(100)]
    report = {"id": "sample", "title": "Tracker status", "mode": "daily"}
    lines = _message(report, rows, instant, scale=metric_scale).splitlines()
    assert lines[1:] == [
        f"{expected_mark(metric_scale, rows[0], 100)} lane row0: 100",
        f"{expected_mark(metric_scale, rows[1], 0)} lane row1: 0",
        f"{expected_mark(metric_scale, rows[2], 100)} lane row2: 100",
    ]


def test_every_message_stays_under_four_hundred_characters_and_eight_lines(metric_scale):
    rows = [{"component": "lane", "label": "x" * 150 + f"{i}:", "query": f"q{i}", "green": 100}
            for i in range(5)]
    report = {"id": "sample", "title": "Tracker status", "mode": "daily"}
    text = _message(report, rows, [_ok(100) for _ in rows], scale=metric_scale)
    assert len(text.rstrip("\n").splitlines()) <= 8
    assert len(report["title"]) + 4 + len(text.rstrip("\n")) <= 400


def test_the_template_renders_the_same_under_both_trim_blocks_settings(metric_scale):
    rows = [{"component": "lane", "label": "busy:", "query": "q", "green": 100}]
    context = {
        "status_post_report": {"id": "sample", "title": "Tracker status", "mode": "daily"},
        "status_post_rows": rows,
        "status_post_generated_et": "04:35",
        "status_post_instant_reads": {"results": [_ok(100)]},
        "status_post_previous_reads": {"results": []},
        "status_post_history_reads": {"results": []},
        "status_post_dashboard_base": DASH_BASE,
        "status_metric_scale": metric_scale,
    }
    strict = _render(MESSAGE_TEMPLATE, context, trim_blocks=False, extensions=["jinja2.ext.do"])
    loose = _render(MESSAGE_TEMPLATE, context, trim_blocks=True, extensions=["jinja2.ext.do"])
    assert strict == loose
