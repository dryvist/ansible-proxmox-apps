"""The shared status report list defines the GPU report data and periods."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "playbooks/vars/status-posts.yml"
PLAYBOOK = ROOT / "playbooks/status-post.yml"


def _reports():
    return yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]


def test_every_status_report_is_one_list_entry():
    reports = _reports()
    assert [report["id"] for report in reports] == ["gpu", "gpu-daily", "tracker", "pull-request"]
    assert all({"id", "title", "metrics", "period", "mode", "daily_digest_time", "timezone"}
               <= report.keys() for report in reports)
    assert all(report["metrics"] for report in reports)
    playbook = PLAYBOOK.read_text(encoding="utf-8")
    assert "file: vars/status-posts.yml" in playbook
    assert "selectattr('id', 'equalto', status_post_name)" in playbook
    assert "templates/status-post-message.j2" in playbook


def test_the_hourly_gpu_report_uses_one_hour_queries_and_change_mode():
    report = next(item for item in _reports() if item["id"] == "gpu")
    assert report["title"] == "Local LLM utilization, 1 h"
    assert report["period"] == "1h"
    assert report["mode"] == "change"
    assert report["metrics"]
    assert all(row.get("query") and row.get("by") == "accelerator" for row in report["metrics"])
    assert all("[1h" in row["query"] for row in report["metrics"])
    assert all(row.get("green") is not None for row in report["metrics"])
    assert not [row for row in report["metrics"] if "tok/s" in row["label"]]
    assert all(row.get("dashboard") == "local-llm-scoreboard" for row in report["metrics"])
    assert report["metrics"][0]["higher_is_better"] is False
    assert report["metrics"][1]["higher_is_better"] is False
    assert report["daily_digest_time"] is None
    assert report["metrics"][2]["sparkline"] is True
    playbook = PLAYBOOK.read_text(encoding="utf-8")
    assert "status_post_row.query ~ ' offset ' ~ status_post_report.period" in playbook


def test_the_daily_gpu_report_covers_the_previous_utc_day_once_per_host():
    report = next(item for item in _reports() if item["id"] == "gpu-daily")
    assert report["title"] == "Local LLM utilization, 24 h"
    assert report["period"] == "24h"
    assert report["mode"] == "daily"
    assert report["window"] == "previous-utc-day"
    assert report["daily_digest_time"] == "07:13"
    assert report["timezone"] == "America/New_York"
    assert int(report["daily_digest_time"].split(":")[1]) not in {0, 15, 30, 45}
    assert report["line_group"] == "accelerator"
    assert [row["label"] for row in report["metrics"]] == ["busy:", "tokens:", "prompt cache:"]
    assert all("[24h]" in row["query"] and row.get("by") == "accelerator" for row in report["metrics"])
    assert report["metrics"][0]["history_query"] == 'accelerator:busy_percent:avg5m{accelerator!=""}'
    playbook = PLAYBOOK.read_text(encoding="utf-8")
    assert "(status_post_now_epoch | int // 86400) * 86400 - 86400" in playbook
    assert "status_post_range_step" in playbook


def test_daily_reports_post_even_when_change_reports_skip():
    playbook = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[0]
    post = next(task for task in playbook["tasks"]
                if task.get("name", "").startswith("Post the status"))
    assert post["when"] == "status_post_report.mode != 'change' or status_post_message | length > 0"


def test_every_daily_report_has_the_same_odd_minute_local_digest_time():
    daily_reports = [report for report in _reports() if report["mode"] == "daily"]
    assert daily_reports
    assert all(report["daily_digest_time"] == "07:13" for report in daily_reports)
    assert all(report["timezone"] == "America/New_York" for report in daily_reports)
