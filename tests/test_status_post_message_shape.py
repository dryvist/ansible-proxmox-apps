"""House-rule shape tests for the shared status-post message engine.

One title with the US Eastern clock, at most 8 lines, one dashboard link at
the end, worst rows first when the post is cut, and the 800-character guard
rail. The 15-line-and-up gpu post is rendered from the real spec against fake
reads.
"""

import re
from pathlib import Path

import yaml

from metric_scale_support import _render, expected_mark, marks, metric_scale, no_value_mark

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "playbooks/templates"
MESSAGE_TEMPLATE = TEMPLATES / "status-post-message.j2"
REPORTS = ROOT / "playbooks/vars/status-posts.yml"
DASH_BASE = "https://grafana.example.test"
GPU_LANES = ("lane-a", "lane-b", "lane-c")
# One measured value per gpu spec row per lane, in spec row order; the marks
# they grade to span the whole scale so the worst-first cut has work to do.
GPU_LANE_VALUES = [
    (0.5, 8.0, 12.0),     # slots busy, 1 h avg:
    (3, 12, 24),          # slots busy, 1 h peak:
    (45.0, 90.0, 99.0),   # tokens, 1 h:
    (10, 50, 25),         # slot duty, 1 h:
    (5, 50, 50),          # busy, 1 h:
    (0, 80, 40),          # prompt cache, 1 h:
]


def _gpu():
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    return next(report for report in reports if report["id"] == "gpu")


def _rank(scale, mark):
    """The template's severity rank: colored marks in scale order, and the
    no-value marks (unmeasured and friends) before every colored mark, in
    their list order."""
    colored = marks(scale)
    plain = [entry["mark"] for entry in scale["no_value"]]
    if mark in colored:
        return colored.index(mark)
    if mark in plain:
        return -(plain.index(mark) + 1)
    return 0


def _message(rows, instant, *, scale, title="Tracker status", et="04:35", base="", history=None):
    return _render(MESSAGE_TEMPLATE, {
        "status_post_rows": rows,
        "status_post_title": title,
        "status_post_generated_et": et,
        "status_post_instant_reads": {"results": instant},
        "status_post_history_reads": {"results": history or []},
        "status_post_dashboard_base": base,
        "status_metric_scale": scale,
    }, trim_blocks=False, extensions=["jinja2.ext.do"])


def _ok(value):
    return {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(value)]}]}}}


def _lanes(*pairs):
    return {"status": 200, "json": {"data": {"result": [
        {"metric": {"accelerator": lane}, "value": [0, str(value)]} for lane, value in pairs]}}}


def _marks(lines):
    return [line.split(" ", 1)[0] for line in lines]


def test_the_title_prints_once_with_the_eastern_clock(metric_scale):
    rows = [{"component": "Vikunja", "label": "open tasks:", "query": "a",
             "green": 4000, "higher_is_better": False}]
    text = _message(rows, [_ok(10)], scale=metric_scale)
    lines = text.splitlines()
    assert re.match(r"^\*Tracker status\* · \d{2}:\d{2}$", lines[0])
    assert text.count("Tracker status") == 1


def test_the_gpu_spec_post_is_eight_lines_with_one_link(metric_scale):
    spec = _gpu()
    rows = spec["metrics"]
    assert len(rows) == len(GPU_LANE_VALUES)
    instant = [_lanes(*zip(GPU_LANES, values)) for values in GPU_LANE_VALUES]
    text = _message(rows, instant, scale=metric_scale,
                    title=spec["title"], base=DASH_BASE)
    lines = text.splitlines()

    # 6 rows x 3 lanes is 18 content lines; the post holds at 8 and cuts to
    # the worst 6 behind the "+N more" line.
    assert len(lines) <= 8
    assert len(lines) == 8
    assert lines[0].startswith(f"*{spec['title']}* · ")
    assert text.count(spec["title"]) == 1

    entries = []
    order = 0
    for row, values in zip(rows, GPU_LANE_VALUES):
        for value in values:
            mark = expected_mark(metric_scale, row, value)
            entries.append((_rank(metric_scale, mark), order, mark))
            order += 1
    entries.sort(key=lambda item: (item[0], item[1]))
    assert _marks(lines[1:7]) == [mark for _, _, mark in entries[:6]]

    link = f"<{DASH_BASE}/d/local-llm-scoreboard|dashboard>"
    assert lines[-1] == f"+{len(entries) - 6} more {link}"
    assert text.count(f"{DASH_BASE}/d/") == 1
    assert len(text.rstrip("\n")) <= 800
    # The real gpu spec's rows are short enough to stay under the soft
    # 400-character target even at the full eight lines.
    assert len(text.rstrip("\n")) < 400


def test_unmeasured_rows_sort_before_colored_ones_when_cut(metric_scale):
    rows = [{"component": "lane", "label": f"row{i}:", "query": f"q{i}", "green": 100}
            for i in range(8)]
    instant = [{"status": -1}] + [_ok(100) for _ in range(7)]
    lines = _message(rows, instant, scale=metric_scale).splitlines()
    assert len(lines) == 8
    assert lines[1].startswith(no_value_mark(metric_scale, "unmeasured"))
    best = expected_mark(metric_scale, rows[0], 100)
    assert all(line.startswith(best) for line in lines[2:7])
    assert lines[-1] == "+2 more"


def test_rows_keep_spec_order_when_the_post_fits(metric_scale):
    rows = [{"component": "lane", "label": f"row{i}:", "query": f"q{i}", "green": 100}
            for i in range(3)]
    instant = [_ok(100), _ok(0), _ok(100)]
    lines = _message(rows, instant, scale=metric_scale).splitlines()
    assert len(lines) == 4
    green = expected_mark(metric_scale, rows[0], 100)
    red = expected_mark(metric_scale, rows[1], 0)
    # The spec's middle row grades worst, but a post that fits keeps spec
    # order; only a cut reorders worst-first.
    assert _marks(lines[1:]) == [green, red, green]


def test_the_character_budget_cuts_rows_behind_a_more_line(metric_scale):
    rows = [{"component": "lane", "label": "x" * 150 + f"{i}:", "query": f"q{i}", "green": 100}
            for i in range(5)]
    text = _message(rows, [_ok(100) for _ in rows], scale=metric_scale)
    lines = text.splitlines()
    assert len(text.rstrip("\n")) <= 800
    assert len(lines) <= 8
    assert len(lines) == 6
    assert lines[-1] == "+1 more"


def test_a_small_post_stays_under_four_hundred_characters(metric_scale):
    rows = [
        {"component": "Vikunja", "label": "open tasks:", "query": "a", "green": 4000,
         "higher_is_better": False},
        {"component": "Vikunja", "label": "done in 24 h:", "query": "b", "green": 50,
         "higher_is_better": False},
        {"component": "Zammad", "label": "open tickets:", "query": "c", "green": 500,
         "higher_is_better": False},
    ]
    text = _message(rows, [_ok(3900), _ok(12), _ok(88)], scale=metric_scale)
    assert len(text.rstrip("\n")) < 400


def test_the_template_renders_the_same_under_both_trim_blocks_settings(metric_scale):
    rows = [{"component": "lane", "label": "busy:", "query": "q", "green": 100}]
    context = {
        "status_post_rows": rows,
        "status_post_title": "Tracker status",
        "status_post_generated_et": "04:35",
        "status_post_instant_reads": {"results": [_ok(100)]},
        "status_post_history_reads": {"results": []},
        "status_post_dashboard_base": DASH_BASE,
        "status_metric_scale": metric_scale,
    }
    strict = _render(MESSAGE_TEMPLATE, context, trim_blocks=False,
                     extensions=["jinja2.ext.do"])
    loose = _render(MESSAGE_TEMPLATE, context, trim_blocks=True,
                    extensions=["jinja2.ext.do"])
    assert strict == loose
