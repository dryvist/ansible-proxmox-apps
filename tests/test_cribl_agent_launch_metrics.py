"""Tests for the agent_launch_to_metrics pipeline and its S2S input connection."""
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