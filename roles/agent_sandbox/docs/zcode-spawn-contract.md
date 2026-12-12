# ZCode spawn contract — exit statuses and special cases

This file holds the detail moved out of [README.md](../README.md), which keeps
the spawn contract itself: `zcode --mode yolo` with the prompt in `AGENT_PROMPT`,
stderr merged into the guarded stream, and one shell function
`run_zcode_prompt` called twice, once for the preflight and once for the real
prompt. The preflight prompt body is loaded from
`agent_sandbox_zcode_preflight_prompt_file` in ai-llm-prompts at
`agent_sandbox_zcode_preflight_prompt_catalog_ref` (default `v1`); its default
path is `automation/agent-sandbox-zcode-preflight.md`. The role fails before configuring the
dispatcher when the fetched prompt is empty or unavailable. The job proceeds
only if zcode exits 0 with `hello` (case-insensitive) in its output within
`agent_sandbox_zcode_preflight_seconds` (default 90,
`AGENT_ZCODE_PREFLIGHT_SECONDS`). Otherwise the job ends with exit status 77
and `agent-entrypoint: zcode preflight got no hello within <window>s; the
model request path is not working.` The real prompt never runs after a failed
preflight. ZCode 4 in `--prompt` mode prints nothing until its first turn
finishes, so a silent first turn after a passed preflight is work, not death.

## Time limits

Dispatcher limit variables in `defaults/main/20-dispatcher.yml`:

| Limit | Variable | Default | Container environment |
| --- | --- | --- | --- |
| Preflight hello | `agent_sandbox_zcode_preflight_seconds` | 90 | `AGENT_ZCODE_PREFLIGHT_SECONDS` |
| First-response backstop | `agent_sandbox_zcode_first_response_seconds` | 1800 | `AGENT_ZCODE_FIRST_RESPONSE_SECONDS` |
| Stall, full class | `agent_sandbox_zcode_refresh_stall_seconds` | 2700 | `AGENT_ZCODE_REFRESH_STALL_SECONDS_DEFAULT` |
| Stall, flash class | `agent_sandbox_zcode_refresh_stall_seconds_flash` | 1500 | `AGENT_ZCODE_REFRESH_STALL_SECONDS_FLASH` |
| Overall job budget, full | `agent_sandbox_job_timeout` | 5400 | `AGENT_TIMEOUT_DEFAULT` |
| Overall job budget, flash | `agent_sandbox_job_timeout_flash` | 3600 | `AGENT_TIMEOUT_FLASH` |

The dispatcher selects the budget by model class (IDs containing `flash` use
the flash budget), passes it to the container as `AGENT_JOB_BUDGET_SECONDS`,
and enforces it externally; the entrypoint clamps the preflight and
first-response windows so neither ever exceeds that budget. The selected stall
window is exported as `AGENT_ZCODE_REFRESH_STALL_SECONDS`. Workspace file
changes (excluding `.git`) and ordinary output reset the stall clock.

## Exit statuses

| Status | Meaning |
| --- | --- |
| 0 | Success. |
| 75 | Stall: no workspace or output progress for the stall window. |
| 76 | No first model response within the first-response window (backstop after a passed preflight). |
| 77 | Preflight: no hello within the preflight window; the model request path is not working. |
| 64 | Unsupported model class for the stall guard (also the entrypoint's general usage-error status). |
| 65 | gitleaks flagged the change (or failed to run); publishing refused. |
| other | ZCode's own exit status, propagated. |

## Special cases in the embedded script

ZCode-specific special cases in the embedded script, and their fate under this
contract (none are removed in this change):

- `--mode yolo` single-argv spawn — kept; this is the contract's only invocation shape.
- `2>&1` stderr merge into the guarded stream — kept; the guard watches one stream.
- Ignored `ZCode Built-in missing` line — kept; refresh noise must not reset the stall clock.
- Ignored `ZCode Built-in skipped (not-due)` line — kept; same reason.
- API-status lines (HTTP 4xx/5xx, `1302`, `rate limit`, `rate_limit`,
  `quota`, `error`+`code`) barred from counting as first progress — now
  redundant for its original purpose of keeping the short 300 s liveness probe
  honest, since the preflight proves the path; kept because the raised
  backstop still benefits.
- First-response silence-means-death kill (exit 76) as a quick model-path
  liveness probe — now redundant as a probe; kept only as the generous
  1800 s hang backstop.
- Flash-vs-full stall window split (`*flash*` model IDs) — kept.
- Workspace-change stall reset that prunes `.git` — kept.
- Failure diagnostics dumping the last API status and the last 20 output lines — kept.
- Partial-line tolerance when a read times out mid-line — kept.
