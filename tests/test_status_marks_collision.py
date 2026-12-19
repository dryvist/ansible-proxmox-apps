"""The status and pull-request messages must never carry two marks next to each other."""

import yaml

from metric_scale_support import metric_scale
from test_pr_status_post_playbook import _render_pr
from test_status_post_playbook import REPORTS, _message, _ok


def test_no_message_line_carries_two_marks_next_to_each_other(metric_scale):
    marks = (set(metric_scale["scale"]) | set(metric_scale.get("slack_scale", []))
             | {entry["mark"] for entry in metric_scale["no_value"]})
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    tracker = next(report for report in reports if report["id"] == "tracker")
    rows = tracker["metrics"]
    status_text = _message(rows, [_ok(7) for _ in rows], scale=metric_scale)
    pr_text = _render_pr(scale=metric_scale)
    for text in (status_text, pr_text):
        for line in text.splitlines():
            assert not any(first + second in line for first in marks for second in marks)
