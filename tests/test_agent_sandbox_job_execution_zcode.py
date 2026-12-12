"""ZCode preflight and refresh-stall guard behavior for the agent-sandbox entrypoint.

Split from test_agent_sandbox_job_execution.py to keep each file under the
per-file token budget. The shared sources fixture and bash helper live in
agent_sandbox_job_execution_support.
"""

import os

import pytest

from agent_sandbox_job_execution_support import DEFAULTS, bash, sources

PREFLIGHT_PROMPT = "Reply with the one word hello"


def _zcode_guard_source(sources):
    source = sources["entrypoint"]
    start = source.index('    stall_class="${AGENT_MODEL_CLASS:-full}"')
    end = source.index("\n    ;;", start)
    return source[start:end]


def _zcode_shim(tmp_path, body, preflight="printf '%s\\n' hello\nexit 0\n"):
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


def test_zcode_healthy_not_due_refresh_sequence_succeeds(sources, tmp_path):
    assert DEFAULTS["agent_sandbox_zcode_refresh_stall_seconds"] == 2700
    assert DEFAULTS["agent_sandbox_zcode_refresh_stall_seconds_flash"] == 1500
    assert "AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT" in sources["entrypoint"]
    assert "AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH" in sources["entrypoint"]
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
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2",
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout.count("ZCode Built-in skipped (not-due)") == 5
    assert "exact final answer" in result.stdout
    assert "agent-entrypoint: zcode printed only refresh skips" not in result.stderr


@pytest.mark.parametrize("output", [
    """while :; do
  printf '%s\\n' 'ZCode Built-in missing' 'ZCode Built-in skipped (not-due)'
  sleep 0.05
done
""",
    """printf '%s' 'ZCode Built-in missing'
while :; do sleep 0.05; done
""",
])
def test_zcode_refresh_noise_does_not_satisfy_first_response(sources, tmp_path, output):
    path = _zcode_shim(tmp_path, output)
    script = (
        "status=0\n"
        + _zcode_guard_source(sources)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="2",
    )

    assert result.returncode == 76
    assert "agent-entrypoint: last zcode API status: none seen" in result.stderr
    assert "agent-entrypoint: zcode gave no first model response within 2s; failing the job." in result.stderr


def test_zcode_real_output_resets_refresh_stall_timer(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        """printf '%s\\n' 'ZCode Built-in skipped (not-due)'
sleep 1.8
printf '%s\\n' 'ordinary zcode output'
sleep 1.4
printf '%s\\n' 'final answer after progress'
exit 0
""",
    )
    script = (
        "status=0\n"
        + _zcode_guard_source(sources)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="2",
    )

    assert result.returncode == 0, result.stderr
    assert "ordinary zcode output" in result.stdout
    assert "final answer after progress" in result.stdout
    assert "agent-entrypoint: zcode printed only refresh skips" not in result.stderr


def test_zcode_guard_removes_workspace_checkpoint_on_early_exit(sources, tmp_path):
    temp_dir = tmp_path / "tmp"
    temp_dir.mkdir()
    script = (
        "touch() { return 1; }\nstatus=0\n"
        + _zcode_guard_source(sources)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, TMPDIR=str(temp_dir),
        PATH=os.environ["PATH"], AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2",
    )

    assert result.returncode != 0
    assert list(temp_dir.iterdir()) == []


def test_zcode_workspace_change_resets_refresh_stall_timer(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        """printf '%s\\n' 'ZCode Built-in skipped (not-due)'
sleep 0.7
printf '%s\\n' 'correct workspace edit' > workspace-result.txt
sleep 1.6
printf '%s\\n' 'final answer after workspace progress'
exit 0
""",
    )
    script = (
        "status=0\n"
        + _zcode_guard_source(sources)
        + '\nexit "$status"\n'
    )
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="2",
    )

    assert result.returncode == 0, result.stderr
    assert (tmp_path / "workspace-result.txt").read_text().strip() == "correct workspace edit"
    assert "final answer after workspace progress" in result.stdout
    assert "no workspace or output progress" not in result.stderr


@pytest.mark.parametrize(("model_class", "expected_stall"), [("flash", 1500), ("full", 2700)])
def test_zcode_model_class_selects_configured_stall_window(sources, tmp_path, model_class, expected_stall):
    path = _zcode_shim(
        tmp_path,
        'printf "selected-stall=%s\\n" "$AGENT_ZCODE_REFRESH_STALL_SECONDS"\nexit 0\n',
    )
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS=model_class,
        AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2700",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="1500",
    )

    assert result.returncode == 0, result.stderr
    assert f"selected-stall={expected_stall}" in result.stdout


def test_zcode_no_first_response_fails_before_stall_window(sources, tmp_path):
    path = _zcode_shim(tmp_path, "while :; do sleep 0.05; done\n")
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="10",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="10", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="2",
    )

    assert result.returncode == 76
    assert "agent-entrypoint: last zcode API status: none seen" in result.stderr
    assert "agent-entrypoint: zcode gave no first model response within 2s; failing the job." in result.stderr


def test_zcode_api_error_does_not_count_as_first_response(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        "printf '%s\\n' 'error: code 1302 rate limit reached'\nwhile :; do sleep 0.05; done\n",
    )
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=15, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="10",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="2",
    )

    assert result.returncode == 76
    assert "agent-entrypoint: last zcode API status: error: code 1302 rate limit reached" in result.stderr
    assert "agent-entrypoint: zcode> error: code 1302 rate limit reached" in result.stderr
    assert "agent-entrypoint: zcode gave no first model response within 2s; failing the job." in result.stderr


def test_zcode_api_error_resets_stall_timer_after_progress(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        "printf '%s\\n' 'ordinary zcode output'\nsleep 1.4\n"
        "printf '%s\\n' 'error: code 1302 rate limit reached'\nsleep 1.4\n"
        "printf '%s\\n' 'final answer after progress'\nexit 0\n",
    )
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="2",
    )

    assert result.returncode == 0, result.stderr
    assert "ordinary zcode output" in result.stdout
    assert "error: code 1302 rate limit reached" in result.stdout
    assert "final answer after progress" in result.stdout


def test_zcode_preflight_hello_then_real_prompt_runs(sources, tmp_path):
    path = _zcode_shim(
        tmp_path,
        "touch real-prompt-ran\nprintf '%s\\n' 'real prompt answer'\nexit 0\n",
    )
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_PREFLIGHT_SECONDS="2",
    )

    assert result.returncode == 0, result.stderr
    # The shim only answers hello for the exact preflight prompt, so a passed
    # preflight proves the prompt text; the marker proves the real prompt ran.
    assert (tmp_path / "real-prompt-ran").exists()
    assert "hello" in result.stdout
    assert "real prompt answer" in result.stdout
    assert result.stdout.index("hello") < result.stdout.index("real prompt answer")


@pytest.mark.parametrize("preflight", [
    "while :; do sleep 0.05; done\n",
    "printf '%s\\n' goodbye\nexit 0\n",
])
def test_zcode_preflight_failure_ends_job_before_real_prompt(sources, tmp_path, preflight):
    path = _zcode_shim(
        tmp_path,
        "touch real-prompt-ran\nprintf '%s\\n' 'real prompt answer'\nexit 0\n",
        preflight=preflight,
    )
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="2",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="2", AGENT_ZCODE_PREFLIGHT_SECONDS="2",
    )

    assert result.returncode == 77
    assert (
        "agent-entrypoint: zcode preflight got no hello within 2s; the model request path is not working."
        in result.stderr
    )
    assert "gave no first model response" not in result.stderr
    assert not (tmp_path / "real-prompt-ran").exists()
    assert "real prompt answer" not in result.stdout


@pytest.mark.parametrize(("window", "expected"), [("2", 76), ("6", 0)])
def test_zcode_silent_first_turn_survives_raised_window(sources, tmp_path, window, expected):
    # The default window rose from 300s to 1800s; at test scale the old 2s
    # window still kills a 3s silent first turn, the raised 6s window does not.
    assert DEFAULTS["agent_sandbox_zcode_first_response_seconds"] == 1800
    path = _zcode_shim(
        tmp_path,
        "sleep 3\nprintf '%s\\n' 'first turn finished after silence'\nexit 0\n",
    )
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=12, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="10",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="10", AGENT_ZCODE_FIRST_RESPONSE_SECONDS=window,
        AGENT_ZCODE_PREFLIGHT_SECONDS="2",
    )

    assert result.returncode == expected, result.stderr
    if expected == 0:
        assert "first turn finished after silence" in result.stdout
        assert "gave no first model response" not in result.stderr
    else:
        assert "agent-entrypoint: zcode gave no first model response within 2s; failing the job." in result.stderr


def test_zcode_first_response_window_never_exceeds_job_budget(sources, tmp_path):
    path = _zcode_shim(tmp_path, "while :; do sleep 0.05; done\n")
    script = "status=0\n" + _zcode_guard_source(sources) + '\nexit "$status"\n'
    result = bash(
        script, tmp_path, timeout=8, PATH=f"{path}:{os.environ['PATH']}", AGENT_PROMPT="fixture",
        AGENT_MODEL_CLASS="full", AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT="10",
        AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH="10", AGENT_ZCODE_FIRST_RESPONSE_SECONDS="30",
        AGENT_ZCODE_PREFLIGHT_SECONDS="2", AGENT_JOB_BUDGET_SECONDS="2",
    )

    assert result.returncode == 76
    assert "agent-entrypoint: zcode gave no first model response within 2s; failing the job." in result.stderr
