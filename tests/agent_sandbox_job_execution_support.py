"""Shared sources fixture and bash helper for the agent-sandbox job tests.

Not a test module itself. Kept separate so each test file stays under the per-file token budget.
"""

import hashlib
import os
import subprocess
import urllib.request
import re
from pathlib import Path

import pytest
import yaml

_DEFAULT_RES_RE = re.compile(
    r"\{\{\s*(agent_sandbox_\w+)\s*\|\s*default\([^)]*\)\s*\}\}"
)

_FILE_LOOKUP_RE = re.compile(r"\{\{\s*lookup\('file',\s*role_path ~ '/vars/job_execution_entrypoint\.sh'\)\s*\}\}")

ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles/agent_sandbox"
DEFAULTS = yaml.safe_load((ROLE / "defaults/main/00-runtime.yml").read_text())
CHANGES = yaml.safe_load((ROLE / "vars/job_execution.yml").read_text())[
    "agent_sandbox_job_source_changes"
]
CHANGES["dispatcher"] = yaml.safe_load(
    (ROLE / "vars/job_execution_dispatcher.yml").read_text()
)["agent_sandbox_job_dispatcher_source_changes"]["dispatcher"]


# A test-only sentinel keeps the production prompt in ai-llm-prompts.
PREFLIGHT_PROMPT = "fixture-preflight"


def zcode_guard_source(sources):
    source = sources["entrypoint"]
    start = source.index('    stall_class="${AGENT_MODEL_CLASS:-full}"')
    end = source.index("\n    ;;", start)
    return source[start:end]


def zcode_shim(tmp_path, body, preflight="printf '%s\\n' hello\nexit 0\n"):
    """Shim answering the hello preflight, then running the scripted body.

    Both invocations must use the real spawn shape (--prompt <prompt> --mode
    yolo). The preflight branch fires only for the exact preflight prompt, so
    the scripted body stands in for the real prompt; tests that need a broken
    preflight override it.
    """
    binary = tmp_path / "bin/zcode"
    binary.parent.mkdir()
    binary.write_text(
        "#!/bin/sh\n"
        'if [ "$3" != "--mode" ] || [ "$4" != "yolo" ]; then\n'
        "printf 'bad zcode invocation: %s\\n' \"$*\" >&2\n"
        "exit 64\n"
        "fi\n"
        f'if [ "$2" = "{PREFLIGHT_PROMPT}" ]; then\n'
        + preflight
        + "fi\n"
        + body
    )
    binary.chmod(0o755)
    return binary.parent


def _render(node):
    if isinstance(node, dict):
        return {k: _render(v) for k, v in node.items()}
    if isinstance(node, list):
        return [_render(v) for v in node]
    if isinstance(node, str):
        # Expand the role's file lookup exactly as the vars task would, then
        # apply the same defaults the role's defaults layer would supply.
        if "lookup('file'" in node:
            return _FILE_LOOKUP_RE.sub(
                lambda m: (ROLE / "vars/job_execution_entrypoint.sh").read_text(),
                node,
            )
        return _DEFAULT_RES_RE.sub(
            lambda m: str(DEFAULTS[m.group(1)]),
            node,
        )
    return node


CHANGES = _render(CHANGES)


@pytest.fixture(scope="module")
def sources():
    result = {}
    for kind, filename in (("dispatcher", "agent-dispatch.sh"), ("entrypoint", "entrypoint.sh")):
        url = (
            "https://raw.githubusercontent.com/dryvist/nix-agent-sandbox/"
            f"{DEFAULTS['agent_sandbox_dispatch_source_commit']}/scripts/{filename}"
        )
        with urllib.request.urlopen(url, timeout=30) as response:
            raw = response.read()
        if kind == "dispatcher":
            pin = next(p for p in DEFAULTS["agent_sandbox_dispatch_sources"] if p["name"] == filename)
            assert hashlib.sha256(raw).hexdigest() == pin["sha256"]
        source = raw.decode()
        result[kind + "_original"] = source
        for change in CHANGES[kind]:
            assert source.count(change["before"]) == change.get("count", 1)
            source = source.replace(change["before"], change["after"])
        if kind == "entrypoint":
            source = source.replace(
                "{{ agent_sandbox_zcode_refresh_stall_seconds | default(2700) }}",
                str(DEFAULTS["agent_sandbox_zcode_refresh_stall_seconds"]),
            )
            source = source.replace(
                "{{ agent_sandbox_zcode_refresh_stall_seconds_flash | default(1500) }}",
                str(DEFAULTS["agent_sandbox_zcode_refresh_stall_seconds_flash"]),
            )
            source = source.replace(
                "{{ agent_sandbox_zcode_first_response_seconds | default(1800) }}",
                str(DEFAULTS["agent_sandbox_zcode_first_response_seconds"]),
            )
            source = source.replace(
                "{{ agent_sandbox_zcode_preflight_seconds | default(90) }}",
                str(DEFAULTS["agent_sandbox_zcode_preflight_seconds"]),
            )
        checked = subprocess.run(
            ["bash", "-n"], check=False, input=source, text=True, capture_output=True,
        )
        assert checked.returncode == 0, checked.stderr
        result[kind] = source
    return result


def bash(script, tmp_path, *, timeout=None, **values):
    env = dict(os.environ)
    env.setdefault("AGENT_ZCODE_PREFLIGHT_PROMPT", PREFLIGHT_PROMPT)
    env.update(values)
    env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
    return subprocess.run(
        ["bash", "-euo", "pipefail", "-c", script],
        check=False, cwd=tmp_path, env=env, text=True, capture_output=True, timeout=timeout,
    )
