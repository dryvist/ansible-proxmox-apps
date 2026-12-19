"""Render launch-event connections and verify the native window-delta pipeline."""

import pytest
import yaml

from test_cribl_internal_metrics_to_victoriametrics import _render_inputs
from test_cribl_litellm_trace_contract import ROLE, render
from test_cribl_otel_span_metrics import filter_matches


@pytest.mark.parametrize("namespace", ["", "fixture-namespace"])
def test_s2s_launch_metrics_preserves_the_log_connection(namespace):
    source = _render_inputs(namespace)["inputs"]["tcpjson:in_cribl_s2s"]
    assert source["sendToRoutes"] is False
    assert source["connections"].count({
        "output": "victoriametrics_rw", "pipeline": "agent_launch_to_metrics",
    }) == 1
    assert {"output": "splunk_hec", "pipeline": "force_splunk_meta"} in source["connections"]


@pytest.mark.parametrize("namespace", ["", "fixture-namespace"])
def test_only_claude_ai_input_adds_launch_metrics_and_preserves_logs(namespace):
    routing = {
        "claude_code": {"port": 10311, "index": "claude", "sourcetype": "claude:code"},
        "codex_cli": {"port": 10312, "index": "codex", "sourcetype": "codex:cli"},
        "agy_cli": {"port": 10313, "index": "gemini", "sourcetype": "antigravity:cli"},
    }
    inputs = _render_inputs(namespace, cribl_stream_ai_log_routing=routing)["inputs"]
    for name, entry in routing.items():
        source = inputs[f"tcpjson:in_ai_{name}"]
        expected = [{
            "output": f"splunk_hec_{entry['index']}" if namespace else "splunk_hec",
            "pipeline": "ai_stamp",
        }]
        if name == "claude_code":
            expected.append({"output": "victoriametrics_rw", "pipeline": "agent_launch_to_metrics"})
        assert source["sendToRoutes"] is False
        assert source["connections"] == expected


def test_registered_launch_pipeline_emits_only_launch_window_deltas():
    defaults = yaml.safe_load((ROLE / "defaults/main/00-install.yml").read_text())
    assert defaults["cribl_stream_base_pipelines"].count("agent_launch_to_metrics") == 1
    pipeline = render("agent_launch_to_metrics")
    assert pipeline["output"] == "victoriametrics_rw"
    parser, drop, project, aggregation = pipeline["functions"]
    assert [step["id"] for step in pipeline["functions"]] == ["serde", "drop", "eval", "aggregation"]
    assert parser["conf"] == {
        "mode": "extract", "type": "json", "srcField": "_raw", "dstField": "launch_event",
    }
    assert filter_matches({"_raw": '{"event":"agent_launch"}'}, parser["filter"])
    assert not filter_matches({"_raw": "ordinary log"}, parser["filter"])
    assert project["conf"]["add"] == [
        {"name": name, "value": f"(__e.launch_event || __e).{name}"}
        for name in ("event", "source", "executor", "outcome", "tier")
    ]
    for payload in ({"event": "agent_launch"}, {"launch_event": {"event": "agent_launch"}}):
        assert not filter_matches(payload, drop["filter"])
    for payload in ({}, {"event": "decision"}, {"launch_event": {"event": "decision"}}):
        assert filter_matches(payload, drop["filter"])
    assert aggregation["filter"] == "event === 'agent_launch'"
    assert aggregation["conf"] == {
        "passthrough": False, "preserveGroupBys": True, "metricsMode": True,
        "cumulative": False, "flushOnInputClose": False, "timeWindow": "10s",
        "groupbys": ["source", "executor", "outcome", "tier"],
        "aggregations": ["count().as(agent_launch_events)"],
    }
