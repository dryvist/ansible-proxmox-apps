"""Direct status_line macro tests: grading, formatting, and sparklines."""

from pathlib import Path

import jinja2
import pytest
import yaml

from metric_scale_support import expected_mark, marks, metric_scale, no_value_mark
from status_post_tasks import load_status_post_plays

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "playbooks/templates"
ENV = jinja2.Environment(loader=jinja2.FileSystemLoader(str(TEMPLATES)), extensions=["jinja2.ext.do"])


def _line(row, value, history=(), *, scale):
    macro = ENV.get_template("status-lines.j2").module.status_line
    return str(macro(row, value, list(history), scale))


@pytest.mark.parametrize(
    ("row", "value"),
    [
        ({"component": "lane", "label": "busy:", "green": 100}, 0.5),
        ({"component": "lane", "label": "busy:", "green": 100}, 1),
        ({"component": "lane", "label": "busy:", "green": 100}, 10),
        ({"component": "lane", "label": "busy:", "green": 100}, 25),
        ({"component": "lane", "label": "busy:", "green": 100}, 50),
        ({"component": "lane", "label": "busy:", "green": 100}, 75),
        ({"component": "lane", "label": "busy:", "green": 100}, 99.9),
        ({"component": "lane", "label": "busy:", "green": 100}, 100),
        ({"component": "lane", "label": "busy:", "green": 100}, 150),
        ({"component": "Zammad", "label": "open tickets:", "green": 10, "higher_is_better": False}, 20),
        ({"component": "Zammad", "label": "open tickets:", "green": 10, "higher_is_better": False}, 0),
        ({"component": "jobs:"}, 5),
    ],
)
def test_marks_grade_by_share_of_target(row, value, metric_scale):
    assert _line(row, value, scale=metric_scale).startswith(expected_mark(metric_scale, row, value))


def test_unmeasured_takes_the_unmeasured_mark(metric_scale):
    assert _line({"component": "Zammad", "label": "open tickets:"}, None, scale=metric_scale) == (
        f"{no_value_mark(metric_scale, 'unmeasured')} Zammad open tickets: unmeasured")


def test_decimals_round_the_number_but_not_the_mark(metric_scale):
    row = {"component": "lane", "label": "busy:", "green": 50, "unit": "%", "decimals": 0}
    assert _line(row, 49.6, scale=metric_scale) == f"{expected_mark(metric_scale, row, 49.6)} lane busy: 50%"


def test_default_formatting_is_whole_or_one_decimal(metric_scale):
    row = {"component": "jobs:"}
    mark = no_value_mark(metric_scale, "informational")
    assert _line(row, "7", scale=metric_scale) == f"{mark} jobs: 7"
    assert _line(row, "1.234", scale=metric_scale) == f"{mark} jobs: 1.2"


@pytest.mark.parametrize(
    ("history", "tail"),
    [
        ([[0, "1"], [1, "8"]], " ▁█ ↑7"),
        ([3, 1], " █▁ ↓2"),
        ([2, 2, 2], " ▁▁▁ →"),
    ],
)
def test_sparkline_and_arrow(metric_scale, history, tail):
    row = {"component": "Vikunja", "label": "open tasks:", "sparkline": True}
    assert _line(row, 8, history, scale=metric_scale).endswith(tail)


def test_with_decimals_a_change_that_rounds_away_is_flat(metric_scale):
    row = {"component": "lane", "label": "tokens:", "unit": "%", "decimals": 0, "sparkline": True}
    assert _line(row, 0.3, [0.2, 0.3], scale=metric_scale).endswith(" →")


def test_a_percent_sparkline_scales_from_0_to_100(metric_scale):
    row = {"component": "lane", "label": "tokens:", "unit": "%", "decimals": 0, "sparkline": True}
    assert _line(row, 0.2, [0.0, 0.4, 0.1, 0.3, 0.2], scale=metric_scale) == (
        f"{no_value_mark(metric_scale, 'informational')} lane tokens: 0% ▁▁▁▁▁ →")
    assert _line(row, 100, [0, 50, 100], scale=metric_scale).endswith(" ▁▅█ ↑50")


def test_a_sparkline_without_a_percent_unit_scales_min_to_max(metric_scale):
    row = {"component": "lane", "label": "tok/s:", "sparkline": True}
    assert _line(row, 0.4, [0.0, 0.4, 0.2], scale=metric_scale).endswith(" ▁█▅ ↓0.2")


def test_one_point_of_history_draws_no_sparkline(metric_scale):
    row = {"component": "Vikunja", "label": "open tasks:", "sparkline": True}
    assert _line(row, 8, [5], scale=metric_scale) == (
        f"{no_value_mark(metric_scale, 'informational')} Vikunja open tasks: 8")


def test_the_sparkline_draws_every_point_of_the_range_read(metric_scale):
    # The range read alone sets the window; the macro must not drop its oldest points.
    row = {"component": "lane", "label": "tokens:", "unit": "%", "decimals": 0, "sparkline": True}
    history = [[i, str(i * 4)] for i in range(13)]
    bars = _line(row, 48, history, scale=metric_scale).split(" ")[-2]
    assert len(bars) == 13
    assert "status_post_range_step" in yaml.safe_dump(load_status_post_plays(), sort_keys=False)
    assert "else 7200" in yaml.safe_dump(load_status_post_plays(), sort_keys=False)


def test_every_share_band_renders_its_own_mark(metric_scale):
    row = {"component": "lane", "label": "busy:", "green": 100}
    line_marks = set(marks(metric_scale)) | {entry["mark"] for entry in metric_scale["no_value"]}
    lines = [_line(row, band, scale=metric_scale) for band in metric_scale["example_share_of_target_bands"]]
    for index, line in enumerate(lines):
        assert line.startswith(marks(metric_scale)[index] + " ")
    for line in lines:
        assert line.split(" ", 1)[0] in line_marks


def test_a_row_uses_its_own_bands_instead_of_example_bands(metric_scale):
    band_count = len(marks(metric_scale))
    row_bands = [100 * index / (band_count - 1) for index in range(band_count)]
    row = {"component": "lane", "label": "busy:", "green": 100, "bands": row_bands}
    value = 50
    row_index = max(
        index for index, threshold in enumerate(row_bands) if value * 100 >= threshold * 100
    )
    example_index = max(
        index
        for index, threshold in enumerate(metric_scale["example_share_of_target_bands"])
        if value * 100 >= threshold * 100
    )

    assert row_index != example_index
    assert _line(row, value, scale=metric_scale).startswith(f"{marks(metric_scale)[row_index]} ")
