"""The shared status renderer changes bands and keeps posts within Slack limits."""

from pathlib import Path

import pytest
import yaml

from metric_scale_support import _render, expected_mark, marks, metric_scale, no_value_mark

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "playbooks/templates"
MESSAGE_TEMPLATE = TEMPLATES / "status-post-message.j2"
REPORTS = ROOT / "playbooks/vars/status-posts.yml"
DASH_BASE = "https://grafana.example.test"
GPU_HOSTS = ("host-a", "host-b", "host-c")
GPU_VALUES = {
    "host-a": {"target": 26, "running": 4.2, "peak": 9, "slots": 16, "share": 26, "idle": 19, "evals": 38},
    "host-b": {"target": 140, "running": 11, "peak": 15, "slots": 16, "share": 69, "idle": 3, "evals": 40},
    "host-c": {"target": 100, "running": 8, "peak": 8, "slots": 8, "share": 100, "idle": 0, "evals": 0},
}
GPU_LINES = [
    "host-a: 4.2 of 16 at once (26%), peak 9 · nothing running 19% · evals 38%",
    "host-b: 11.0 of 16 at once (69%), peak 15 · nothing running 3% · evals 40%",
    "host-c: 8.0 of 8 at once (100%), peak 8 · nothing running 0% · evals 0%",
]
GPU_LINK = f"<{DASH_BASE}/d/local-llm-scoreboard|dashboard>"


def _rank(scale, mark):
    colored = marks(scale)
    plain = [entry["mark"] for entry in scale["no_value"]]
    if mark in colored:
        return colored.index(mark)
    if mark in plain:
        return -(plain.index(mark) + 1)
    return 0


def _message(report, rows, instant, *, scale, et="04:35", base=DASH_BASE,
             history=None, previous=None, trim_blocks=False):
    return _render(MESSAGE_TEMPLATE, {
        "status_post_report": report,
        "status_post_rows": rows,
        "status_post_generated_et": et,
        "status_post_instant_reads": {"results": instant},
        "status_post_previous_reads": {"results": previous or []},
        "status_post_history_reads": {"results": history or []},
        "status_post_dashboard_base": base,
        "status_metric_scale": scale,
    }, trim_blocks=trim_blocks, extensions=["jinja2.ext.do"])


def _ok(value):
    return {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(value)]}]}}}


def _series(host, value):
    return {"metric": {"accelerator": host}, "value": [0, str(value)]}


def _read(*series):
    return {"status": 200, "json": {"data": {"result": list(series)}}}


def _report(report_id):
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    return next(report for report in reports if report["id"] == report_id)


def _reads(rows, values):
    """One read per row, in row order, from {host: {row id: value}}.
    A host without a value for a row has no series in that read."""
    return [
        _read(*[_series(host, host_values[row["id"]]) for host, host_values in values.items()
                if row["id"] in host_values])
        for row in rows
    ]


def test_the_hourly_gpu_report_keeps_only_the_host_that_crossed_its_target(metric_scale):
    report = _report("gpu")
    rows = report["metrics"]
    instant = _reads(rows, {"host-a": GPU_VALUES["host-a"] | {"target": 130},
                            "host-b": {"target": 60, "running": 1, "peak": 2, "slots": 16, "share": 6, "idle": 95, "evals": 4}})
    previous = [_read(_series("host-a", 60), _series("host-b", 60))]
    lines = _message(report, rows, instant, scale=metric_scale, previous=previous).splitlines()
    assert lines == ["04:35", f"{marks(metric_scale)[-1]} {GPU_LINES[0]}", GPU_LINK]


def test_the_hourly_gpu_report_is_empty_while_no_host_crosses_its_target(metric_scale):
    report = _report("gpu")
    rows = report["metrics"]
    instant = _reads(rows, {"host-a": GPU_VALUES["host-a"] | {"target": 60}, "host-b": GPU_VALUES["host-b"]})
    previous = [_read(_series("host-a", 40), _series("host-b", 150))]
    assert _message(report, rows, instant, scale=metric_scale, previous=previous) == ""


def test_a_failed_first_read_lists_no_host(metric_scale):
    report = _report("gpu-daily")
    rows = report["metrics"]
    instant = [{"status": -1}] + _reads(rows, GPU_VALUES)[1:]
    assert _message(report, rows, instant, scale=metric_scale).splitlines() == ["04:35", GPU_LINK]


def test_an_idle_host_takes_the_worst_mark_in_the_daily_gpu_report(metric_scale):
    report = _report("gpu-daily")
    rows = report["metrics"]
    instant = _reads(rows, {"host-a": {"target": 0, "running": 0, "peak": 0, "slots": 16, "share": 0, "idle": 100}})
    lines = _message(report, rows, instant, scale=metric_scale).splitlines()
    worst = marks(metric_scale)[0]
    assert worst != no_value_mark(metric_scale, "informational")
    assert lines[1] == f"{worst} host-a: 0.0 of 16 at once (0%), peak 0 · nothing running 100% · evals no data"


def test_the_daily_gpu_report_prints_one_running_requests_line_per_host_and_one_link(metric_scale):
    report = _report("gpu-daily")
    rows = report["metrics"]
    # The reads come back unsorted; the post lists hosts by name.
    text = _message(report, rows, _reads(rows, dict(reversed(GPU_VALUES.items()))), scale=metric_scale)
    lines = text.splitlines()
    assert len(lines) <= 8
    assert lines[0] == "04:35"
    assert lines[1:-1] == [f"{expected_mark(metric_scale, rows[0], GPU_VALUES[host]['target'])} {line}"
                           for host, line in zip(GPU_HOSTS, GPU_LINES)]
    assert lines[-1] == GPU_LINK
    assert text.count(GPU_LINK) == 1
    assert report["title"] not in text
    assert (report["title"] + text).count(report["title"]) == 1
    assert len(report["title"]) + 4 + len(text.rstrip("\n")) <= 400


def test_an_absent_value_prints_no_data_instead_of_zero(metric_scale):
    report = _report("gpu-daily")
    rows = report["metrics"]
    instant = _reads(rows, {"host-a": {key: value for key, value in GPU_VALUES["host-a"].items() if key != "evals"},
                            "host-b": GPU_VALUES["host-b"]})
    instant[2] = {"status": -1}
    lines = _message(report, rows, instant, scale=metric_scale).splitlines()
    assert [line.split(" ", 1)[1] for line in lines[1:3]] == [
        "host-a: 4.2 of 16 at once (26%), peak no data · nothing running 19% · evals no data",
        "host-b: 11.0 of 16 at once (69%), peak no data · nothing running 3% · evals 40%",
    ]


@pytest.mark.parametrize("report_id", ["gpu", "gpu-daily"])
def test_each_gpu_report_renders_the_same_under_both_trim_blocks_settings(report_id, metric_scale):
    report = _report(report_id)
    rows = report["metrics"]
    instant = _reads(rows, GPU_VALUES)
    previous = [_read(_series("host-a", 60), _series("host-b", 60), _series("host-c", 90))]
    strict = _message(report, rows, instant, scale=metric_scale, previous=previous)
    assert strict == _message(report, rows, instant, scale=metric_scale, previous=previous, trim_blocks=True)
    assert len(strict.splitlines()) > 2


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
