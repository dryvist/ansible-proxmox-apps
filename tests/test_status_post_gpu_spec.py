"""GPU status-post spec tests: the GPU spec rows and the one-hour window they read."""

from pathlib import Path

import yaml

from status_post_tasks import load_status_post_plays

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "playbooks/vars/status-posts.yml"


def _gpu():
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    return next(report for report in reports if report["id"] == "gpu")


def test_the_gpu_spec_expands_every_row_by_accelerator():
    report = _gpu()
    assert report["title"] == "Local LLM utilization, 1 h"
    assert report["metrics"]
    assert all(row.get("query") and row.get("by") == "accelerator" for row in report["metrics"])
    assert all("vllm:num_requests_running" in row["query"] for row in report["metrics"] if "slots busy" in row["label"])


def test_the_gpu_spec_has_no_generation_rate_row():
    metrics = _gpu()["metrics"]
    assert not [row for row in metrics if "tok/s" in row["label"]]
    assert all(row.get("green") is not None for row in metrics)


def test_the_gpu_rows_link_the_local_llm_scoreboard():
    assert all(row.get("dashboard") == "local-llm-scoreboard" for row in _gpu()["metrics"])


def test_the_gpu_post_reads_a_one_hour_window():
    # The post runs hourly, so every figure covers the last hour; the playbook's
    # sparkline range read stays the whole day.
    report = _gpu()
    assert all("[1h" in row["query"] and "1 h" in row["label"] for row in report["metrics"])
    playbook = yaml.safe_dump(load_status_post_plays(), sort_keys=False)
    assert "timestamp() - 86400" in playbook
