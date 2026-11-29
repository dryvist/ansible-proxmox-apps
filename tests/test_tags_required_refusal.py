"""A tags-only launch that names no tags is refused before anything else runs."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_refusal_is_imported_first():
    first = yaml.safe_load((ROOT / "playbooks" / "site.yml").read_text())[0]
    assert first["import_playbook"] == "site/00-tags-required.yml"


def test_refusal_runs_only_on_tags_required():
    play = yaml.safe_load((ROOT / "playbooks" / "site" / "00-tags-required.yml").read_text())[0]
    assert play["hosts"] == "localhost"
    assert play["tags"] == ["never", "tags_required"]
    assert "reject('eq', 'tags_required')" in play["tasks"][0]["ansible.builtin.assert"]["that"]
