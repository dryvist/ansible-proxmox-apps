"""Splunk leg of the OTLP metrics pipeline rolls up to the configured window."""
from test_cribl_litellm_trace_contract import render


PIPELINE = "otel_metrics_to_splunk"


def _step_ids(pipeline):
    return [step["id"] for step in pipeline["functions"]]


def test_rollup_renders_once_after_leading_drop_with_default_window():
    pipeline = render(PIPELINE)
    ids = _step_ids(pipeline)
    assert ids.count("rollup_metrics") == 1
    assert ids.index("rollup_metrics") == ids.index("drop") + 1
    rollup = pipeline["functions"][ids.index("rollup_metrics")]
    assert rollup["conf"] == {"dimensions": ["*"], "timeWindow": "300s", "gaugeRollup": "last"}


def test_zero_window_renders_no_rollup():
    pipeline = render(PIPELINE, cribl_stream_otel_splunk_rollup_window_sec=0)
    assert "rollup_metrics" not in _step_ids(pipeline)


PROMETHEUS_PIPELINE = "prometheus_to_netmon"


def _downsample_drops(pipeline, minutes):
    return [step for step in pipeline["functions"] if f"% {minutes} !== 0" in step.get("filter", "")]


def test_prometheus_downsample_renders_for_listed_jobs_by_default():
    drops = _downsample_drops(render(PROMETHEUS_PIPELINE), 5)
    assert len(drops) == 1
    assert drops[0]["filter"] == (
        "/^(pve_node_exporter|guest_node_exporter)$/.test(job) "
        "&& Math.floor(_time / 60) % 5 !== 0"
    )


def test_prometheus_downsample_renders_configured_minutes():
    pipeline = render(PROMETHEUS_PIPELINE, cribl_stream_prometheus_splunk_downsample_minutes=3)
    drops = _downsample_drops(pipeline, 3)
    assert len(drops) == 1
    assert "% 3" in drops[0]["filter"]


def test_prometheus_downsample_absent_when_minutes_is_zero():
    pipeline = render(PROMETHEUS_PIPELINE, cribl_stream_prometheus_splunk_downsample_minutes=0)
    assert _downsample_drops(pipeline, 5) == []
