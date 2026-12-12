"""ZCode preflight deadline tests."""

import os

from agent_sandbox_job_execution_support import (
    bash, sources, zcode_guard_source, zcode_shim,
)


def test_zcode_preflight_deadline_is_absolute_during_output(sources, tmp_path):
    preflight = """i=0
while [ "$i" -lt 10 ]; do
  printf '%s\n' 'ordinary output'
  sleep 0.25
  i=$((i + 1))
done
printf '%s\n' hello
exit 0
"""
    path = zcode_shim(tmp_path, "touch real-prompt-ran\n", preflight=preflight)
    script = "status=0\n" + zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_PREFLIGHT_SECONDS="2",
    )

    assert result.returncode == 77
    assert "agent-entrypoint: zcode preflight got no hello within 2s" in result.stderr
    assert not (tmp_path / "real-prompt-ran").exists()
