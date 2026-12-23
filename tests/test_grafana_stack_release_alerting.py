"""The pinned grafana-dashboards release holds every alerting file the role installs."""

import io
import re
import tarfile
import unittest
import urllib.request

import jinja2
import yaml

from health_probes_check_mode_support import role_file


DEFAULTS = role_file("roles/grafana_stack/defaults/main/40-release.yml")
ALERTING = "provisioning/alerting/"
CONTACT_POINT = "critical-slack-contact-point.yml"


class GrafanaStackReleaseAlerting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.defaults = yaml.safe_load(DEFAULTS.read_text(encoding="utf-8"))
        url = jinja2.Environment().from_string(cls.defaults["grafana_stack_dashboards_url"]).render(cls.defaults)
        with urllib.request.urlopen(url, timeout=60) as response:
            archive = tarfile.open(fileobj=io.BytesIO(response.read()), mode="r:gz")
        cls.files = {
            member.name.split(ALERTING)[1]: archive.extractfile(member).read().decode("utf-8")
            for member in archive.getmembers()
            if member.isfile() and ALERTING in member.name
        }

    def test_the_pinned_release_holds_every_listed_rule_file(self):
        self.assertLessEqual(set(self.defaults["grafana_stack_release_alert_rule_files"]), set(self.files))

    def test_the_pinned_contact_point_opens_its_defines_the_way_grafana_reads_them(self):
        # Grafana 13 treats the template text as a group of defines only when it
        # matches `{{\s*define`; a `{{- define` opener makes provisioning fail
        # with invalidFormat and grafana then restarts on every start.
        text = self.files[CONTACT_POINT]
        self.assertIsNone(re.search(r"{{-\s*define", text))
        self.assertTrue(re.search(r"{{\s*define", text))


if __name__ == "__main__":
    unittest.main()
