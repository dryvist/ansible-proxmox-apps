"""Dashboard-link tests for the status post: uid links, base URLs, and the GPU scoreboard link."""

from pathlib import Path

import jinja2
import yaml

from metric_scale_support import metric_scale, no_value_mark

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "playbooks/templates"
GPU_SPEC = ROOT / "playbooks/vars/status-posts/gpu.yml"
ENV = jinja2.Environment(loader=jinja2.FileSystemLoader(str(TEMPLATES)), extensions=["jinja2.ext.do"])


def _play():
    plays = yaml.safe_load((ROOT / "playbooks/status-post.yml").read_text(encoding="utf-8"))
    assert len(plays) == 1
    return plays[0]


def _ok(value):
    return {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(value)]}]}}}


def test_a_row_with_a_dashboard_uid_links_it_after_the_arrow(metric_scale):
    macro = ENV.get_template("status-lines.j2").module.status_line
    row = {"component": "lane", "label": "tokens:", "unit": "%", "decimals": 0, "sparkline": True, "dashboard": "abc"}
    line = str(macro(row, 100, [0, 50, 100], metric_scale, "https://grafana.example.test"))
    assert line.endswith(" ▁▅█ ↑50 <https://grafana.example.test/d/abc|dashboard>")


def test_no_link_without_a_dashboard_uid_or_a_base(metric_scale):
    macro = ENV.get_template("status-lines.j2").module.status_line
    row = {"component": "Vikunja", "label": "open tasks:"}
    assert str(macro(row, 8, [], metric_scale, "https://grafana.example.test")) == (
        f"{no_value_mark(metric_scale, 'informational')} Vikunja open tasks: 8")
    assert str(macro(dict(row, dashboard="abc"), 8, [], metric_scale, "")) == (
        f"{no_value_mark(metric_scale, 'informational')} Vikunja open tasks: 8")


def test_the_message_passes_the_dashboard_base_to_every_row(metric_scale):
    text = ENV.get_template("status-post-message.j2").render(
        status_post_rows=[{"component": "lane", "label": "busy:", "dashboard": "abc"}],
        status_post_title="t",
        status_post_generated_utc="u",
        status_post_instant_reads={"results": [_ok(5)]},
        status_post_history_reads={"results": []},
        status_post_dashboard_base="https://grafana.example.test",
        status_metric_scale=metric_scale,
    )
    assert "<https://grafana.example.test/d/abc|dashboard>" in text


def test_the_gpu_rows_link_the_local_llm_scoreboard():
    spec = yaml.safe_load(GPU_SPEC.read_text(encoding="utf-8"))
    assert all(row.get("dashboard") == "local-llm-scoreboard" for row in spec["status_post_rows"])


def test_the_dashboard_base_is_the_grafana_vhost_from_the_environment():
    assert _play()["vars"]["status_post_dashboard_base"] == "https://grafana.{{ status_post_ingress_domain }}"
