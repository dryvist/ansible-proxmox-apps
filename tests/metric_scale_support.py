"""Shared loader for the machine-readable metric-scale block behind the status marks.

The scale has one home: the yaml block in the metric-scale prompt page at
status_metric_scale_url, read from playbooks/tasks/load-metric-scale.yml so the
URL lives in one copy. Status-post tests download it at run time through the
session-scoped metric_scale fixture; a failed download errors the tests rather
than falling back to a local copy, and no mark, band or label is copied into
this repository.
"""

from pathlib import Path
import urllib.request

import jinja2
import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCALE_TASKS = ROOT / "playbooks/tasks/load-metric-scale.yml"
REF_PLACEHOLDER = "{{ status_metric_scale_ref | default(status_metric_scale_ref_default) }}"


def status_metric_scale_url():
    fetch = yaml.safe_load(SCALE_TASKS.read_text(encoding="utf-8"))[0]
    defaults = fetch["vars"]
    return defaults["status_metric_scale_url_default"].replace(
        REF_PLACEHOLDER, defaults["status_metric_scale_ref_default"])


def download_metric_scale():
    with urllib.request.urlopen(status_metric_scale_url(), timeout=30) as response:
        page = response.read().decode("utf-8")
    block = page.split("```yaml", 1)[1].split("```", 1)[0]
    return yaml.safe_load(block)["metric_scale"]


@pytest.fixture(scope="session")
def metric_scale():
    return download_metric_scale()


def marks(scale):
    """The coloured marks a Slack status line uses, as the templates pick them."""
    return scale.get("slack_scale", scale["scale"])


def no_value_mark(scale, label):
    return next(entry["mark"] for entry in scale["no_value"] if entry["label"] == label)


def expected_mark(scale, row, value):
    """The mark the macro should pick for a measured row, mirroring its rule.

    Division-free like the macro: scaled >= band * base exactly when the share
    of target is at least band percent, so a share of exactly one hundred
    percent reaches the last band and a value of zero when lower is better is
    at target.
    """
    if row.get("green") is None:
        return no_value_mark(scale, "informational")
    higher = row.get("higher_is_better", True)
    scaled = value * 100 if higher else row["green"] * 100
    base = row["green"] if higher else value
    index = 0
    for band, threshold in enumerate(scale["example_share_of_target_bands"]):
        if scaled >= threshold * base:
            index = band
    return marks(scale)[index]


def _render(template_path, context, *, trim_blocks=True, extensions=()):
    """Render a template with the same Jinja defaults used by Ansible."""
    template_path = Path(template_path)
    environment = jinja2.Environment(
        trim_blocks=trim_blocks,
        loader=jinja2.FileSystemLoader(str(template_path.parent)),
        extensions=extensions,
    )
    return environment.from_string(template_path.read_text(encoding="utf-8")).render(context)
