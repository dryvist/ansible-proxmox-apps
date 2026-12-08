"""Zcode refresh-stall guard behavior for the agent-sandbox entrypoint.

Split from test_agent_sandbox_job_execution.py to keep each file under the
per-file token budget. The shared sources fixture and bash helper live in
agent_sandbox_job_execution_support.
"""

import os

from agent_sandbox_job_execution_support import DEFAULTS, bash, sources


def _zcode_guard_source(sources, stall_window=None):
    source = sources["entrypoint"]
    if stall_window is not None:
        source = source.replace(
            f"export AGENT_ZCODE_REFRESH_STALL_SECONDS={DEFAULTS['agent_sandbox_zcode_refresh_stall_seconds']}",
            f"export AGENT_ZCODE_REFRESH_STALL_SECONDS={stall_window}",
        )
    start = source.index("    export AGENT_ZCODE_REFRESH_STALL_SECONDS=")
    end = source.index("\n    ;;", start)
    return source[start:end]


def _zcode_shim(tmp_path, body):
    binary = tmp_path / "bin/zcode"
    binary.parent.mkdir()
    binary.write_text("#!/bin/sh\n" + body)
    binary.chmod(0o755)
    return binary.parent


def test_zcode_healthy_not_due_refresh_sequence_succeeds(sources, tmp_path):
    assert DEFAULTS["agent_sandbox_zcode_refresh_stall_seconds"] == 1500
    assert "export AGENT_ZCODE_REFRESH_STALL_SECONDS=1500" in sources["entrypoint"]
    path = _zcode_shim(
        tmp_path,
        """printf '%s\\n' \\
'ZCode Built-in missing' \\
'ZCode Built-in skipped (not-due)' \\
'ZCode Built-in skipped (not-due)' \\
'ZCode Built-in skipped (not-due)' \\
'ZCode Built-in skipped (not-due)' \\
'ZCode Built-in skipped (not-due)' \\
'exact final answer'\nexit 0\n""",
    )
    script = (
        "status=0\n"
        + _zcode_guard_source(sources)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture"
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout.count("ZCode Built-in skipped (not-due)") == 5
    assert "exact final answer" in result.stdout
    assert "agent-entrypoint: zcode printed only refresh skips" not in result.stderr


def test_zcode_stalled_refresh_diagnostics_fail_after_window(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        """printf '%s\\n' 'ZCode Built-in missing'
while :; do
  printf '%s\\n' 'ZCode Built-in skipped (not-due)'
  sleep 0.05
done
""",
    )
    script = (
        "status=0\n"
        + _zcode_guard_source(sources, stall_window=2)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture"
    )

    assert result.returncode == 75
    assert "agent-entrypoint: zcode printed only refresh skips for the stall window; failing the job." in result.stderr


def test_zcode_real_output_resets_refresh_stall_timer(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        """printf '%s\\n' 'ZCode Built-in missing'
sleep 1.8
printf '%s\\n' 'real zcode output'
sleep 1.4
printf '%s\\n' 'final answer after progress'
exit 0
""",
    )
    script = (
        "status=0\n"
        + _zcode_guard_source(sources, stall_window=2)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture"
    )

    assert result.returncode == 0, result.stderr
    assert "real zcode output" in result.stdout
    assert "final answer after progress" in result.stdout
    assert "agent-entrypoint: zcode printed only refresh skips" not in result.stderr
