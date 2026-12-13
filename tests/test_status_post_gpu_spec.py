"""GPU status-post spec tests: the GPU spec rows and the one-hour window they read."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GPU_SPEC = ROOT / "playbooks/vars/status-posts/gpu.yml"
PLAYBOOK = ROOT / "playbooks/status-post.yml"


def test_the_gpu_spec_expands_every_row_by_accelerator():
    spec = yaml.safe_load(GPU_SPEC.read_text(encoding="utf-8"))
    assert spec["status_post_title"] == "Local LLM utilization, 1 h"
    assert spec["status_post_rows"]
    assert all(row.get("query") and row.get("by") == "accelerator" for row in spec["status_post_rows"])
    assert all("vllm:num_requests_running" in row["query"] for row in spec["status_post_rows"] if "slots busy" in row["label"])


def test_the_gpu_spec_has_no_generation_rate_row():
    spec = yaml.safe_load(GPU_SPEC.read_text(encoding="utf-8"))
    assert not [row for row in spec["status_post_rows"] if "tok/s" in row["label"]]
    assert all(row.get("green") is not None for row in spec["status_post_rows"])


def test_the_gpu_rows_link_the_local_llm_scoreboard():
    spec = yaml.safe_load(GPU_SPEC.read_text(encoding="utf-8"))
    assert all(row.get("dashboard") == "local-llm-scoreboard" for row in spec["status_post_rows"])


def test_the_gpu_post_reads_a_one_hour_window():
    # The post runs hourly, so every figure covers the last hour; the playbook's
    # sparkline range read stays the whole day.
    spec = yaml.safe_load(GPU_SPEC.read_text(encoding="utf-8"))
    assert all("[1h" in row["query"] and "1 h" in row["label"] for row in spec["status_post_rows"])
    assert "timestamp() - 86400" in PLAYBOOK.read_text(encoding="utf-8")
