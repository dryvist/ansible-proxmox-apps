"""The shared status report list defines the GPU report data and periods."""

import re
from pathlib import Path

import pytest
import yaml

from status_post_tasks import load_status_post_plays, status_post_text

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "playbooks/vars/status-posts.yml"
GPU_IDS = ("gpu", "gpu-daily")
GPU_ROW_IDS = ["target", "running", "peak", "slots", "share", "idle", "evals"]
GPU_LINE = ("%(group)s: %(running)s of %(slots)s at once (%(share)s), peak %(peak)s"
            " · nothing running %(idle)s · evals %(evals)s")


def _reports():
    return yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]


def _report(report_id):
    return next(item for item in _reports() if item["id"] == report_id)


def _windows(report):
    """The lookback of every query, such as 1h, 1h:1m or 24h."""
    return [window for row in report["metrics"] for window in re.findall(r"\[([^\]]+)]", row["query"])]


def test_every_status_report_is_one_list_entry():
    reports = _reports()
    assert [report["id"] for report in reports] == ["gpu", "gpu-daily", "tracker", "pull-request"]
    assert all({"id", "title", "metrics", "period", "mode", "daily_digest_time", "timezone"}
               <= report.keys() for report in reports)
    assert all(report["metrics"] for report in reports)
    playbook = status_post_text()
    assert "file: vars/status-posts.yml" in playbook
    assert "selectattr('id', 'equalto', status_post_name)" in playbook
    assert "templates/status-post-message.j2" in playbook


@pytest.mark.parametrize("report_id", GPU_IDS)
def test_each_gpu_report_prints_one_line_per_machine_from_the_same_rows(report_id):
    report = _report(report_id)
    rows = report["metrics"]
    assert report["line_group"] == "accelerator"
    assert report["line_format"] == GPU_LINE
    assert [row["id"] for row in rows] == GPU_ROW_IDS
    assert all(row.get("query") and row.get("by") == "accelerator" for row in rows)
    assert [row["id"] for row in rows if not row.get("higher_is_better", True)] == ["idle"]
    assert rows[0]["green"] == 100


def test_no_report_shows_a_busy_or_memory_percent():
    queries = " ".join(row["query"] for report in _reports() for row in report["metrics"] if row.get("query"))
    assert not re.search(r"busy|vram|memory", queries)


def test_the_hourly_gpu_report_posts_only_a_machine_that_crosses_its_target():
    report = _report("gpu")
    rows = report["metrics"]
    assert report["title"] == "Local LLM target crossed, 1 h"
    assert report["period"] == "1h"
    assert report["mode"] == "change"
    assert report["daily_digest_time"] is None
    assert report["timezone"] == "America/New_York"
    windows = _windows(report)
    assert windows and all(window.startswith("1h") for window in windows)
    assert rows[0]["bands"][0] == 0
    assert rows[0]["bands"][1:] == [100] * 10
    playbook = status_post_text()
    assert "status_post_row.query ~ ' offset ' ~ status_post_report.period" in playbook


def test_the_daily_gpu_report_covers_the_previous_utc_day_once_per_host():
    report = _report("gpu-daily")
    assert report["title"] == "Local LLM requests running, 24 h"
    assert report["period"] == "24h"
    assert report["mode"] == "daily"
    assert report["window"] == "previous-utc-day"
    assert report["daily_digest_time"] == "07:13"
    assert report["timezone"] == "America/New_York"
    assert int(report["daily_digest_time"].split(":")[1]) not in {0, 15, 30, 45}
    windows = _windows(report)
    assert windows and all(window.startswith("24h") for window in windows)
    assert all("bands" not in row for row in report["metrics"])
    # The hourly rows with every window widened and no bands.
    hourly = [{key: value for key, value in row.items() if key != "bands"} for row in _report("gpu")["metrics"]]
    assert [dict(row, query=row["query"].replace("[24h", "[1h")) for row in report["metrics"]] == hourly
    playbook = status_post_text()
    assert "(status_post_now_epoch | int // 86400) * 86400 - 86400" in playbook
    assert "status_post_range_step" in playbook


def test_daily_reports_post_even_when_change_reports_skip():
    playbook = load_status_post_plays()[0]
    post = next(task for task in playbook["tasks"]
                if task.get("name", "").startswith("Post the status"))
    assert post["when"] == "status_post_report.mode != 'change' or status_post_message | length > 0"


def test_every_daily_report_has_the_same_odd_minute_local_digest_time():
    daily_reports = [report for report in _reports() if report["mode"] == "daily"]
    assert daily_reports
    assert all(report["daily_digest_time"] == "07:13" for report in daily_reports)
    assert all(report["timezone"] == "America/New_York" for report in daily_reports)
