# Inventory

## System of record

**Nautobot is the system of record for infrastructure inventory** — device
identity, hardware (serials, asset tags, models), interfaces and MAC
addresses, IP addresses and their DNS names, rack and power topology, and
location. No dynamic (or possibly-dynamic) configuration may live outside it.
Every other system references Nautobot instead of keeping its own copy, and
docs point at it rather than restating its contents.

**Direction, not current behaviour.** No playbook here reads Nautobot yet —
the resolution described below is still what runs, and closing that gap is the
work. Absorption status and the (separately gated, not started) authority flip:
[`docs/nautobot/`](../nautobot/phase1-absorption-status.md). Until the flip is
open, do not add a *new* copy of a fact Nautobot models.

## Resolution today

Inventory is loaded dynamically via `load_tofu.yml`, which resolves its
source in priority order: `TOFU_INVENTORY_PATH` (explicit pin) → the
**RustFS published artifact** (written natively by the tofu-proxmox Terrakube
workspace; fetched with `amazon.aws` using credentials read from the secret
store).
Port constants come from `tofu_data.constants`
(defined in tofu-proxmox `locals.tf`).

This repo is a **read-only consumer** — it never reads `deployment.json`; the
published inventory is the source of truth, fetched fresh with no authoritative
local copy. The upstream desired-state's ACID single-writer contract is
documented once at
[Deployment state contract](https://docs.jacobpevans.com/infrastructure/deployment-state-contract).

Prometheus Macmon targets come from `tofu_data.workstations`, selected by role.
A missing role omits its target and emits a warning.

Each Apps root publishes one object at `apps/<area>/<kind>/<name>.json`.
`inventory_apps_ingress_s3_uris` in `inventory/group_vars/all/main.yml` lists the
objects every converge merges; a run on a local inventory file and the
object-store repair run merge none. When that list is empty,
`TOFU_APPS_INGRESS_S3_URIS` may name a JSON array of exact object URIs. The legacy
`TOFU_APPS_INGRESS_S3_URI` still supplies one object when the plural input is
empty. `dryvist.homelab.inventory_resolve` validates and appends every object's
routes to `tofu_data.ingress`; duplicate route names or frontend hostnames
fail. Existing Traefik, DNS and Gatus consumers use that same table. These
supplements do not add managed guests or change inventory groups. Unset or
empty inputs leave existing resolution unchanged. The shared collection must
support `inventory_resolve_ingress_sources` before enabling this input. Local
validation can pass that resolver variable directly with absolute `path`
sources instead of S3 URIs.

## Groups (from tofu inventory)

- `lxc_containers`: All LXC containers (`proxmox_pct_remote` connection)
- `cribl_edge`: Cribl Edge LXC containers (syslog processing)
- `cribl_stream_group`: Cribl Stream LXC containers (netflow/IPFIX processing)
- `docker_vms` / `cribl_docker_group`: Docker Swarm hosts (SSH, testing/dev + CI runners)
- `agent_sandbox_host`: `docker_vms` members tagged `agent-sandbox` (untrusted-agent Docker host; the `agent_sandbox` role's only target)
- `idrac_kvm_group`: Docker VMs tagged `idrac` (iDRAC KVM viewer VM 251)
- `docker_ai_group`: Containers tagged `docker-ai` (the shared Docker AI pair; Hatchet)
- `mailpit_group`: Containers tagged `smtp` (Mailpit SMTP relay)
- `ntfy_group`: Containers tagged `push` (ntfy push notifications)
- `upgrade_wave_<n>`: LXC containers, computed by the loader from every declared
  container (running or not), not from a tag. `n` is the container's position in
  the sorted container keys, floor-divided by 12, so each wave holds at most 12
  containers and numbering starts at 0. A new key shifts the waves of the keys
  sorted after it.

## Environment Variables

| Variable | Purpose | Source |
| --- | --- | --- |
| `TOFU_INVENTORY_PATH` | Explicit inventory file pin (tests/overrides) | env (optional) |
| `ANSIBLE_CONVERGE_TELEMETRY_ENABLED` | Off switch for converge-freshness telemetry (default on) | env (optional) |
| `TOFU_INVENTORY_S3_URI` | Override the published-inventory S3 location | env (optional) |
| `TOFU_APPS_INGRESS_S3_URIS` | JSON array of Apps inventory object URIs to merge into the shared ingress table | env (optional) |
| `TOFU_APPS_INGRESS_S3_URI` | Legacy single Apps inventory object URI, used when the plural input is empty | env (optional) |
| `BAO_ADDR` | Secret store API used by the inventory resolver | env |
| `BAO_TOKEN` | Secret-zero token allowed to read the object-storage path | env |
| `WALL_REPO_GRAPH_REPO` | `owner/repo` whose latest release holds the repository graph page; unset = keep the installed page | env (optional) |
| `PROXMOX_VE_NODE` | Proxmox node name | SOPS |
| `PROXMOX_VE_GATEWAY` | Network gateway (for IP derivation) | env / SOPS |
| `PROXMOX_DOMAIN` | Internal DNS domain | env / SOPS |
| `PROXMOX_SSH_KEY_PATH` | SSH identity for every SSH-reached guest, Docker VMs included; the run wrapper mints a certificate and sets this | env / SOPS |
| `SPLUNK_HEC_TOKEN` | Splunk HEC token (for Cribl output) | env / SOPS |
| `SPLUNK_PASSWORD` | Splunk admin password (for E2E validation) | env / SOPS |
| `HAPROXY_STATS_PASSWORD` | HAProxy stats page password | SOPS |
| `TECHNITIUM_DNS_API_TOKEN` | Technitium DNS API token | env |
| `NAUTOBOT_SEED_HARDWARE` | Path to the generated hardware seed slice (Nautobot Devices + Modules) | env (optional) |
| `MAILPIT_RELAY_HOST` | SMTP relay hostname | SOPS |
| `MAILPIT_RELAY_PORT` | SMTP relay port (default 587) | SOPS |
| `MAILPIT_RELAY_USERNAME` | SMTP relay username | SOPS |
| `MAILPIT_RELAY_PASSWORD` | SMTP relay password / app password | env / SOPS |
| `MSSQL_SA_PASSWORD` | SQL Server SA password (for mssql_docker role) | SOPS |
| `OPENBAO_APPROLE_GITHUB_RUNNER_ROLE_ID` | `github-runner` AppRole id; the per-host agent mints registration tokens with it | env |
| `OPENBAO_APPROLE_GITHUB_RUNNER_SECRET_ID` | `github-runner` AppRole secret-zero (non-expiring, CI source class) | env |
| `GITHUB_RUNNER_TOKEN` | (deprecated) Single-repo registration token (1h expiry) | SOPS |
| `BAO_TOKEN` | Privileged token for reconciling an initialized OpenBao cluster | operator environment |
| `OPENBAO_AWS_ROOT_ACCESS_KEY_ID` | AWS engine bootstrap/rotation access key | tier-0 injection |
| `OPENBAO_AWS_ROOT_SECRET_ACCESS_KEY` | AWS engine bootstrap/rotation secret key | tier-0 injection |
| `OPENBAO_AWS_TF_PROXMOX_ROLE_ARN` | IAM role exposed by `aws/sts/tf-proxmox` | environment |
| `OPENBAO_AWS_IAC_ADMIN_ROLE_ARN` | IAM role exposed by `aws/sts/openbao-iac-admin` | environment |
| `OPENBAO_AWS_HERMES_WEBHOOK_CONSUMER_ROLE_ARN` | IAM role exposed by `aws/sts/hermes-webhook-consumer`; unset = no role | environment |
| `OPENBAO_GITHUB_APP_ID` | Admin App ID (`github-admin` mount) | one-time environment |
| `OPENBAO_GITHUB_APP_PRIVATE_KEY` | Admin App private key | one-time environment |
| `OPENBAO_GITHUB_EVERYDAY_APP_ID` / `_PRIVATE_KEY` | Everyday App (`github` mount) | one-time environment |
| `OPENBAO_GITHUB_AGENTS_APP_ID` / `_PRIVATE_KEY` | Agents App (`github-agents` mount) | one-time environment |
| `OPENBAO_GITHUB_ADMIN_{DRYVIST,PERSONAL}_INSTALLATION_ID` | Admin App installations | env document |
| `OPENBAO_GITHUB_{DRYVIST,PERSONAL}_INSTALLATION_ID` | Everyday App installations | env document |
| `OPENBAO_GITHUB_EXTRA_READ_INSTALLATION_IDS` | `owner=id` list; each adds a `read-<owner>-all` set on the `github` mount | env document |
| `OPENBAO_GITHUB_AGENTS_DRYVIST_INSTALLATION_ID` | Agents App installation on `dryvist`; unset = `open-llm` mints nothing | env document |
| `OPENBAO_AI_SANDBOX_SECRET_ID_CIDR` | `open-llm` bind: the dispatcher host as one /32; unset = machine class | environment |
| `OPENBAO_GITHUB_HERMES_APP_ID` / `_PRIVATE_KEY` | Hermes App (`github-hermes` mount) | one-time environment |
| `OPENBAO_GITHUB_HERMES_DRYVIST_INSTALLATION_ID` | Hermes App installation on `dryvist`; unset = no mount | env document |
| `OPENBAO_GITHUB_HERMES_AUTHOR_{PUBLIC,PRIVATE}_REPOS` | Comma-separated repositories for `hermes-author-{public,private}`; unset = no set | env document |
| `OPENBAO_GITHUB_WORK_APP_ID` / `_PRIVATE_KEY` | Work App (`github-work` mount) | one-time environment |
| `OPENBAO_GITHUB_WORK_INSTALLATION_ID` | Work App installation; unset = no mount | env document |
| `idrac_kvm_r410_*` | Console fields in `secret/apps/idrac-kvm-r410` | OpenBao apps prefetch |
| `idrac_kvm_r710_*` | Optional console fields while the target is disabled | OpenBao apps prefetch |
| `SONARR_API_KEY` | Deterministic Sonarr API key (servarr_wiring/seerr) | SOPS |
| `RADARR_API_KEY` | Deterministic Radarr API key (servarr_wiring/seerr) | SOPS |
| `PROWLARR_API_KEY` | Deterministic Prowlarr API key (servarr_wiring) | SOPS |
| `SEERR_API_KEY` | Deterministic Seerr API key (seerr role) | SOPS |
| `PLEX_CLAIM_TOKEN` | Optional fresh Plex claim token (~4-min); passed ad-hoc to a converge or done via the web UI, never stored | ad-hoc / web UI |
| `PLEX_TOKEN` | Optional Plex account-token override; normally auto-discovered from the claimed server | env (optional) |
| `GLANCE_LLM_PROFILE_BEARER_TOKEN` | Bearer token for the optional Glance LLM profile tile | env (optional; required when enabled) |

The iDRAC console fields are target-prefixed `host`, `user`, and `password` values so the flat apps-secret merge stays unambiguous.
