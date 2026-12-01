"""The OpenHands events probe is opt-in, runs on the Vikunja guest and expects a refusal."""

from pathlib import Path
import unittest

import yaml

PLAYBOOK = Path(__file__).resolve().parents[1] / "playbooks" / "site" / "04d-webhook-status.yml"


class OpenHandsEventsProbe(unittest.TestCase):
    def test_probe_play_is_opt_in_and_expects_a_refusal(self):
        plays = yaml.safe_load(PLAYBOOK.read_text())
        play = next(p for p in plays if "vikunja_openhands_events_probe" in p["tags"])
        self.assertEqual(play["tags"], ["never", "vikunja_openhands_events_probe"])
        self.assertEqual(play["hosts"], "vikunja_group")
        post = play["tasks"][0]["ansible.builtin.uri"]
        self.assertEqual(post["method"], "POST")
        self.assertEqual(post["url"], "{{ vikunja_task_webhooks[0].target_url }}")
        self.assertNotIn(200, post["status_code"])
        self.assertNotIn("headers", post)


if __name__ == "__main__":
    unittest.main()
