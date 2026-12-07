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
