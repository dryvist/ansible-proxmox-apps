        stall_class="${AGENT_MODEL_CLASS:-full}"
        if [ "${stall_class}" = flash ]; then
          export AGENT_ZCODE_REFRESH_STALL_SECONDS="${AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH:-\
    {{ agent_sandbox_zcode_refresh_stall_seconds_flash | default(1500) }}}"
        elif [ "${stall_class}" = full ]; then
          export AGENT_ZCODE_REFRESH_STALL_SECONDS="${AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT:-\
    {{ agent_sandbox_zcode_refresh_stall_seconds | default(2700) }}}"
        else
          echo "agent-entrypoint: unsupported model class for ZCode stall guard." >&2
          exit 64
        fi
        first_response_window_seconds="${AGENT_ZCODE_FIRST_RESPONSE_SECONDS:-}"
        if [ -z "${first_response_window_seconds}" ]; then
          first_response_window_seconds="{{ agent_sandbox_zcode_first_response_seconds | default(1800) }}"
        fi
        preflight_window_seconds="${AGENT_ZCODE_PREFLIGHT_SECONDS:-}"
        if [ -z "${preflight_window_seconds}" ]; then
          preflight_window_seconds="{{ agent_sandbox_zcode_preflight_seconds | default(90) }}"
        fi
        # Neither window may outlive the dispatcher's overall job budget.
        job_budget_seconds="${AGENT_JOB_BUDGET_SECONDS:-}"
        if [ -n "${job_budget_seconds}" ]; then
          if [ "${preflight_window_seconds}" -gt "${job_budget_seconds}" ]; then
            preflight_window_seconds="${job_budget_seconds}"
          fi
          if [ "${first_response_window_seconds}" -gt "${job_budget_seconds}" ]; then
            first_response_window_seconds="${job_budget_seconds}"
          fi
        fi
        preflight_prompt="${AGENT_ZCODE_PREFLIGHT_PROMPT:?agent sandbox preflight prompt is not configured}"
        workspace_root=$(git rev-parse --show-toplevel 2>/dev/null || pwd)
        workspace_checkpoint_dir=$(mktemp -d "${TMPDIR:-/tmp}/agent-sandbox-progress.XXXXXX")
        trap 'rm -rf -- "${workspace_checkpoint_dir}"' EXIT
        workspace_checkpoint="${workspace_checkpoint_dir}/checkpoint"
        touch "${workspace_checkpoint}"
        zcode_output_capture="${workspace_checkpoint_dir}/zcode-output"
        workspace_changed_since_checkpoint() {
          find "${workspace_root}" -name .git -prune -o \
            \( -type f -o -type d \) -newer "${workspace_checkpoint}" -print -quit | grep -q .
        }
        reset_stall_clock() {
          touch "${workspace_checkpoint}"
          now=${EPOCHREALTIME}
          now_microseconds=$((10#${now%%.*} * 1000000 + 10#${now#*.}))
          stall_deadline_microseconds=$((now_microseconds + stall_window_microseconds))
          workspace_check_deadline_microseconds=$((now_microseconds + workspace_poll_interval_microseconds))
          first_progress=true
        }
        record_zcode_line() {
          local line="$1"
          local lower_line="${line,,}"
          zcode_recent_lines+=("${line}")
          zcode_recent_line_count=$((zcode_recent_line_count + 1))
          if [ "${zcode_recent_line_count}" -gt 20 ]; then
            zcode_recent_lines=("${zcode_recent_lines[@]:1}")
            zcode_recent_line_count=20
          fi
          zcode_line_is_api_status=false
          if [[ "${lower_line}" =~ http.*[[:space:]/:]([45][0-9]{2})([^[:digit:]]|$) ]] \
            || [[ "${lower_line}" == *1302* ]] \
            || [[ "${lower_line}" == *"rate limit"* ]] \
            || [[ "${lower_line}" == *rate_limit* ]] \
            || [[ "${lower_line}" == *quota* ]] \
            || { [[ "${lower_line}" == *error* ]] && [[ "${lower_line}" == *code* ]]; }; then
            last_zcode_api_status="${line}"
            zcode_line_is_api_status=true
          fi
        }
        report_zcode_failure_diagnostics() {
          local recent_line
          printf 'agent-entrypoint: last zcode API status: %s\n' "${last_zcode_api_status}" >&2
          for recent_line in "${zcode_recent_lines[@]}"; do
            printf 'agent-entrypoint: zcode> %s\n' "${recent_line}" >&2
          done
        }
        # One guarded invocation path, called twice: the hello preflight
        # proves the model request path, then the real prompt runs. ZCode 4
        # in --prompt mode prints nothing until its first turn finishes, so
        # after a passed preflight a silent first turn is work, not death.
        run_zcode_prompt() {
          local prompt="$1" stage="$2" guard_window_seconds="$3"
          : >"${zcode_output_capture}"
          coproc zcode_cli { exec zcode --prompt "${prompt}" --mode yolo 2>&1; }
          zcode_cli_pid="${zcode_cli_PID}"
          exec {zcode_cli_output_fd}<&"${zcode_cli[0]}"
          stall_window_microseconds=$((AGENT_ZCODE_REFRESH_STALL_SECONDS * 1000000))
          first_response_window_microseconds=$((guard_window_seconds * 1000000))
          workspace_poll_interval_microseconds=5000000
          now=${EPOCHREALTIME}
          now_microseconds=$((10#${now%%.*} * 1000000 + 10#${now#*.}))
          stall_deadline_microseconds=$((now_microseconds + stall_window_microseconds))
          first_response_deadline_microseconds=$((now_microseconds + first_response_window_microseconds))
          preflight_deadline_microseconds=${first_response_deadline_microseconds}
          workspace_check_deadline_microseconds=$((now_microseconds + workspace_poll_interval_microseconds))
          stalled=false
          first_response_failed=false
          preflight_hello_seen=false
          first_progress=false
          zcode_recent_lines=()
          zcode_recent_line_count=0
          last_zcode_api_status="none seen"
          while :; do
            now=${EPOCHREALTIME}
            now_microseconds=$((10#${now%%.*} * 1000000 + 10#${now#*.}))
            if [ "${now_microseconds}" -ge "${workspace_check_deadline_microseconds}" ]; then
              if workspace_changed_since_checkpoint; then
                reset_stall_clock
              else
                now=${EPOCHREALTIME}
                now_microseconds=$((10#${now%%.*} * 1000000 + 10#${now#*.}))
                workspace_check_deadline_microseconds=$((now_microseconds + workspace_poll_interval_microseconds))
              fi
            fi
            failure_deadline_microseconds=${stall_deadline_microseconds}
            if [ "${stage}" = preflight ] \
              && [ "${preflight_hello_seen}" = false ] \
              && [ "${preflight_deadline_microseconds}" -lt "${failure_deadline_microseconds}" ]; then
              failure_deadline_microseconds=${preflight_deadline_microseconds}
            fi
            if [ "${first_progress}" = false ] \
              && [ "${first_response_deadline_microseconds}" -lt "${failure_deadline_microseconds}" ]; then
              failure_deadline_microseconds=${first_response_deadline_microseconds}
            fi
            remaining_microseconds=$((failure_deadline_microseconds - now_microseconds))
            if [ "${remaining_microseconds}" -le 0 ]; then
              if [ "${stage}" = preflight ] \
                && [ "${preflight_hello_seen}" = false ] \
                && [ "${now_microseconds}" -ge "${preflight_deadline_microseconds}" ]; then
                first_response_failed=true
                break
              fi
              if workspace_changed_since_checkpoint; then
                reset_stall_clock
                continue
              fi
              if [ "${first_progress}" = false ]; then
                first_response_failed=true
              else
                stalled=true
              fi
              break
            fi
            workspace_remaining_microseconds=$((workspace_check_deadline_microseconds - now_microseconds))
            read_timeout_microseconds=${remaining_microseconds}
            read_timeout_at_failure_deadline=true
            if [ "${workspace_remaining_microseconds}" -lt "${read_timeout_microseconds}" ]; then
              read_timeout_microseconds=${workspace_remaining_microseconds}
              read_timeout_at_failure_deadline=false
            fi
            remaining_seconds=$((read_timeout_microseconds / 1000000))
            remaining_fraction=$((read_timeout_microseconds % 1000000))
            printf -v remaining_timeout '%d.%06d' "${remaining_seconds}" "${remaining_fraction}"
            line=
            line_is_progress=false
            if IFS= read -r -t "${remaining_timeout}" line <&"${zcode_cli_output_fd}"; then
              line_complete=true
            else
              read_status=$?
              line_complete=false
            fi
            if [ "${line_complete}" = true ] || [ -n "${line}" ]; then
              record_zcode_line "${line}"
              if [ "${line_complete}" = true ]; then
                printf '%s\n' "${line}"
                printf '%s\n' "${line}" >>"${zcode_output_capture}"
              else
                printf '%s' "${line}"
                printf '%s' "${line}" >>"${zcode_output_capture}"
              fi
              if [ "${stage}" = preflight ] \
                && [ "${preflight_hello_seen}" = false ] \
                && [ "${now_microseconds}" -lt "${preflight_deadline_microseconds}" ] \
                && grep -Eqi '(^|[^[:alnum:]_])hello([^[:alnum:]_]|$)' "${zcode_output_capture}"; then
                preflight_hello_seen=true
              fi
              case "${line}" in
                *"ZCode Built-in missing"*|*"ZCode Built-in skipped (not-due)"*) ;;
                *)
                  if [ "${first_progress}" = true ] || [ "${zcode_line_is_api_status}" = false ]; then
                    reset_stall_clock
                    line_is_progress=true
                  fi
                  ;;
              esac
            fi
            if [ "${line_complete}" = true ]; then
              continue
            fi
            if [ "${read_status}" -gt 128 ]; then
              if [ "${read_timeout_at_failure_deadline}" = true ] && [ "${line_is_progress}" = false ]; then
                if workspace_changed_since_checkpoint; then
                  reset_stall_clock
                  continue
                fi
                if [ "${first_progress}" = false ]; then
                  first_response_failed=true
                else
                  stalled=true
                fi
                break
              fi
              continue
            fi
            break
          done
          if [ "${first_response_failed}" = true ]; then
            report_zcode_failure_diagnostics
            kill "${zcode_cli_pid}" 2>/dev/null || true
            wait "${zcode_cli_pid}" 2>/dev/null || true
            if [ "${stage}" = preflight ]; then
              status=77
            else
              echo "agent-entrypoint: zcode gave no first model response within" \
                "${guard_window_seconds}s; failing the job." >&2
              status=76
            fi
          elif [ "${stalled}" = true ]; then
            report_zcode_failure_diagnostics
            kill "${zcode_cli_pid}" 2>/dev/null || true
            wait "${zcode_cli_pid}" 2>/dev/null || true
            if [ "${stage}" = preflight ]; then
              status=77
            else
              echo "agent-entrypoint: zcode made no workspace or output progress for the stall" \
                "window; failing the job." >&2
              status=75
            fi
          elif [ "${status}" -eq 0 ]; then
            wait "${zcode_cli_pid}" || status=$?
          fi
          exec {zcode_cli_output_fd}<&-
        }
        run_zcode_prompt "${preflight_prompt}" preflight "${preflight_window_seconds}"
        if [ "${status}" -ne 0 ] || ! grep -Eqi '\bhello\b' "${zcode_output_capture}"; then
          echo "agent-entrypoint: zcode preflight got no hello within ${preflight_window_seconds}s;" \
            "the model request path is not working." >&2
          status=77
        else
          run_zcode_prompt "${AGENT_PROMPT}" run "${first_response_window_seconds}"
        fi
