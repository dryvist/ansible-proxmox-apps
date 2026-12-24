# YouTrack Hub settings

This role preserves selected YouTrack Hub settings through the Hub REST API.
It runs from the Ansible controller and does not enter the YouTrack container.
Read requests run during check mode; writes are limited to detected drift and
check mode reports drift without sending writes. The repository inventory enables
the agent-token publication task for the localhost play; the role default
remains false for runs without that inventory.

The `Configure YouTrack Hub settings` play in
`playbooks/site/04e-youtrack.yml` runs on `localhost` with a local
connection. It is tagged `never` and `youtrack`, so it runs only with `--tags youtrack`
(its own Semaphore template), alongside the always-tagged
resource-domain pre-fetch in `playbooks/site/00-load-and-telemetry.yml`. That
pre-fetch calls the existing `dryvist.homelab.openbao_secrets` role, which
stores `openbao_secrets_by_domain` on `hostvars['localhost']`; the play reads
the `apps` domain there to supply `youtrack_hub_admin_token`. When `--tags youtrack`
selects this play, the pre-fetch includes localhost if no managed-secrets host
is in scope and fetches the apps domain even without a YouTrack inventory group.

Run the focused play from the repository's Ansible dev shell with:

```sh
ansible-playbook -i inventory/hosts.yml playbooks/site.yml --tags youtrack
```

## Managed settings

- Confirms the Hub setup is complete by authenticating as the token owner.
- Updates the existing Authelia OAuth 2.0 auth module's scope, provider URLs,
  client ID, user ID and full-name paths, user-creation setting, and enabled
  state. The desired scope is `openid profile email`; it does not include
  `groups`.
- Adds the configured Authelia identity link to existing Hub users when absent.
- When `youtrack_agent_token_publish_openbao` is enabled, ensures each account
  in `youtrack_agent_accounts` has its named permanent token and publishes newly
  minted values to the declared OpenBao leaf. KV siblings are preserved. If a
  token already exists but its field is empty, the task fails and names the
  account's `token_remint` switch.
- When `youtrack_admin_api_token_publish_openbao` is enabled, ensures the
  named permanent YouTrack-scoped API token exists for the admin login and
  publishes newly minted values to its OpenBao leaf. The projects and closure-log
  app API calls use this token; Hub API calls continue to use the Hub token.
- The clerk account holds Agent Restricted Writer in each project listed in the
  comma-separated `YOUTRACK_AGENT_CLERK_RESTRICTED_PROJECTS` variable. An empty
  list adds nothing.
- The clerk account is created through
  `jpe_ansible.youtrack.service_users` before token minting. Its Hub roles come
  from `youtrack_agent_clerk_roles`, which must be configured before enabling
  account publication; the playbook assigns Agent Writer globally.
- The clerk token is published to `int/youtrack/youtrack-clerk/rw` in field
  `YOUTRACK_YOUTRACK_CLERK_RW_API_TOKEN`. Its remint switch defaults to false;
  enabling it mints a token for `svc-ai-youtrack-clerk` and publishes it to the
  same leaf.
- The eval account is created with Agent Writer scoped only to EVAL and TEST.
  Its token is published to `int/youtrack/youtrack-eval/rw` in field
  `YOUTRACK_YOUTRACK_EVAL_RW_API_TOKEN`; `youtrack_agent_eval_token_remint`
  defaults to false.
- Agent Writer is Contributor without issue delete, comment delete or article writes; no agent account holds Contributor.
- Agent Restricted Writer is Agent Writer that also sees issues whose visibility is restricted.
- Set `youtrack_closure_log_enabled: true` to install the optional YouTrack
  closure-log app. Its Slack channel and bot token are read from the apps-domain
  OpenBao data supplied to the YouTrack play.

The Hub owner account and the OAuth module's client secret are created and
maintained outside this role. The module must already exist; the role does not
create it or manage its client secret.

## Variables

| Variable | Default or source | Purpose |
| --- | --- | --- |
| `youtrack_hub_base_url` | `https://youtrack.$PROXMOX_SUBDOMAIN` | Hub URL |
| `youtrack_hub_provider_url` | `https://authelia.$PROXMOX_SUBDOMAIN` | OIDC provider URL |
| `youtrack_hub_admin_token` | `bao_apps_secrets.youtrack_hub_admin_token` | Permanent Hub API token from apps-domain OpenBao |
| `youtrack_hub_auth_module_name` | `Authelia` | Existing Hub auth module to manage |
| `youtrack_hub_auth_module_fields` | See `defaults/main.yml` | Desired managed module fields |
| `youtrack_hub_identity_links` | `DEFAULT_USERNAME` for both login and identifier | Hub logins and matching provider usernames to link |
| `youtrack_validate_certs` | `true` | TLS validation for the service-token collection role |
| `youtrack_projects_declared` | `[]` | YouTrack projects to ensure through `jpe_ansible.youtrack.projects` |
| `youtrack_admin_sharing_declared` | `[]` | Admin-owned tags and saved searches to share through `jpe_ansible.youtrack.sharing` |
| `youtrack_agent_write_sharing_declared` | `[]` | The same for those that `youtrack_agent_write_login` owns |
| `youtrack_agent_token_publish_openbao` | `false`; true in `playbooks/site/04e-youtrack.yml` | Enables the agent-token publisher |
| `youtrack_agent_write_login` | `svc-ai` | Existing YouTrack service-user login for the token |
| `youtrack_agent_write_token_name` | `agent-tier-youtrack-write` | Permanent YouTrack token name |
| `youtrack_agent_write_token_remint` | `false` | Deletes and re-creates the named token when explicitly enabled |
| `youtrack_agent_write_openbao_mount` | `agent-tier` | KV mount for the agent token |
| `youtrack_agent_write_openbao_path` | `youtrack-write` | Agent-token KV leaf path |
| `youtrack_agent_write_openbao_field` | `YOUTRACK_AGENT_WRITE_TOKEN` | Agent-token KV field |
| `youtrack_agent_accounts` | Existing write account, clerk, and eval | Accounts whose named tokens are ensured and published |
| `youtrack_agent_clerk_roles` | `[]` | Hub roles assigned to the clerk; must be nonempty when its account is ensured |
| `youtrack_agent_clerk_token_remint` | `false` | Deletes and re-creates the clerk's named token when explicitly enabled |
| `youtrack_agent_eval_token_remint` | `false` | Deletes and re-creates the eval account's named token when explicitly enabled |
| `youtrack_admin_api_token_publish_openbao` | `false`; true in `playbooks/site/04e-youtrack.yml` | Publishes the admin's YouTrack-scoped API token |
| `youtrack_admin_api_login` | `admin` | YouTrack Hub login for the admin API token |
| `youtrack_admin_api_token_name` | `ansible-youtrack-api` | Permanent YouTrack API token name |
| `youtrack_admin_api_openbao_mount` | `int` | KV mount for the admin API token |
| `youtrack_admin_api_openbao_path` | `youtrack/admin-api/rw` | Admin API token KV leaf path |
| `youtrack_admin_api_openbao_field` | `YOUTRACK_ADMIN_API_RW_API_TOKEN` | Admin API token KV field |
| `youtrack_admin_api_token_remint` | `false` | Deletes and re-creates the named admin token when explicitly enabled |
| `youtrack_openbao_addr` | `BAO_ADDR` controller environment variable | OpenBao API address for publication |
| `youtrack_openbao_token` | `BAO_TOKEN` controller environment variable | Converge identity token for publication |

With the repository inventory, the publication task runs under `--tags youtrack`
without an extra flag. To recover a token that exists in Hub while its
OpenBao field is empty, enable `token_remint` for that account
(`youtrack_agent_write_token_remint` for the existing account or
`youtrack_agent_clerk_token_remint` for the clerk or
`youtrack_agent_eval_token_remint` for eval).

An empty `DEFAULT_USERNAME` skips the default identity link. Supply an explicit
`youtrack_hub_identity_links` list to manage other Hub users.
