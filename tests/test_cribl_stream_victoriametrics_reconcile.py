from pathlib import Path
import unittest

import yaml

from health_probes_check_mode_support import role_file


ROOT = Path(__file__).resolve().parents[1]
TASKS = role_file("roles/cribl_stream") / "tasks" / "main.yml"
OUTPUT_TASKS = role_file("roles/cribl_stream") / "tasks" / "outputs.yml"


def _task_named(name: str, source: Path = TASKS):
    tasks = yaml.safe_load(source.read_text(encoding="utf-8"))
    return next(task for task in tasks if task.get("name") == name)


class VictoriaMetricsReconcileContract(unittest.TestCase):
    def test_output_reconcile_when_victoriametrics_destination_is_missing(self):
        facts = _task_named(
            "Extract live Splunk HEC output settings", OUTPUT_TASKS
        )["ansible.builtin.set_fact"]
        guard = _task_named(
            "Deploy Cribl Stream outputs configuration", OUTPUT_TASKS
        )["when"][1]

        self.assertIn("cribl_stream_victoriametrics_live", facts)
        self.assertIn("cribl_stream_victoriametrics_otlp_live", facts)
        self.assertNotIn("cribl_stream_outputs_live.content", str(facts))
        self.assertIn("'victoriametrics_otlp' not in cribl_stream_outputs_live_ids", guard)
        self.assertIn("'victoriametrics_rw' not in cribl_stream_outputs_live_ids", guard)

    def test_output_reconcile_when_victoriametrics_destination_url_drifts(self):
        guard = _task_named(
            "Deploy Cribl Stream outputs configuration", OUTPUT_TASKS
        )["when"][1]

        self.assertIn("cribl_stream_victoriametrics_live.get('url', '')", guard)
        self.assertIn("cribl_stream_victoriametrics_rw_url", guard)
        self.assertIn("cribl_stream_victoriametrics_otlp_live.get('endpoint', '')", guard)
        self.assertIn("cribl_stream_victoriametrics_otlp_endpoint", guard)
        self.assertIn("cribl_stream_victoriametrics_otlp_live.get('systemFields', [])", guard)

    def test_validation_requires_live_victoriametrics_output(self):
        validation = (
            ROOT / "playbooks" / "validate-pipeline" / "cribl_stream.yml"
        ).read_text(encoding="utf-8")

        self.assertIn("Read live Cribl Stream outputs configuration", validation)
        self.assertIn(
            "Assert VictoriaMetrics remote-write output is configured", validation
        )
        self.assertIn("cribl_stream_victoriametrics_rw_url", validation)


if __name__ == "__main__":
    unittest.main(verbosity=2)
