"""Prevent Cribl pipeline templates from using JavaScript that Cribl expressions lack."""

from __future__ import annotations

import re
from pathlib import Path

from health_probes_check_mode_support import role_file

ROOT = Path(__file__).resolve().parents[1]
PIPELINE_TEMPLATES = role_file("roles/cribl_stream/templates/pipelines")
UNSUPPORTED = re.compile(r"\?\?|\?\.|\b(?<!Number\.)(?:parseInt|parseFloat|isNaN|BigInt)\b")


def test_pipeline_templates_use_only_supported_javascript():
    templates = sorted(PIPELINE_TEMPLATES.rglob("*.j2"))
    assert templates, "expected Cribl pipeline templates to scan"

    offenders = []
    for template in templates:
        for line_number, line in enumerate(template.read_text(encoding="utf-8").splitlines(), start=1):
            if UNSUPPORTED.search(line):
                relative_path = template.relative_to(ROOT)
                offenders.append(f"{relative_path}:{line_number}: {line.strip()}")

    assert not offenders, "unsupported JavaScript in pipeline templates:\n" + "\n".join(offenders)
