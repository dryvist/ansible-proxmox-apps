# nautobot

Deploys **Nautobot** as the homelab's IPAM/DCIM **source of truth** (issue #138):
a native install plus the SSoT DiffSync jobs that seed it from the hand-maintained
upstream sources, and an export Job that publishes the inventory artifact to S3.

Nautobot is the IPAM authority in the [addressing model](../../docs/IP_AUTHORITY.md);
**UniFi remains the DHCP + core-networking authority** and **tofu-proxmox
remains the provisioning + constants authority**. This role never runs a DHCP
server and never re-defines an upstream-owned value.

## Installation

Wired into `playbooks/site.yml` against any host in `nautobot_group`. The group
is populated by `inventory/load_tofu.yml` from `containers` tagged `nautobot` in
the OpenTofu inventory, reached over `proxmox_pct_remote`.

Prerequisites:

- The `nautobot` LXC exists (OpenTofu-managed; tags include `container`,
  `nautobot`).
- A reachable PostgreSQL primary, plus the SECRET_KEY and superuser password as
  environment variables. However you manage that is an implementation detail —
  the role reads plain environment variables, so anything that sets them works.

Install the collection dependencies once:

```sh
python3 scripts/install_galaxy_requirements.py
```

## Upgrade runbook

1. Before the converge, take a custom-format `pg_dump` of the `nautobot`
   database from the PostgreSQL primary and verify the archive with
   `pg_restore --list`. Restoring that dump is the database rollback path.
2. Take a Proxmox snapshot of the Nautobot LXC and retain it until the
   post-upgrade checks pass.
3. Converge the role through Semaphore. The Nautobot role installs the
   pinned versions, runs `nautobot-server migrate`, and runs
   `nautobot-server post_upgrade --no-migrate` after package or custom Job
   changes, and again on the next converge if an earlier one failed before it
   completed; the latter also collects static files and completes Nautobot's
   other post-upgrade operations.
4. Sign in through the main UI login page and confirm the dashboard loads.
   Nautobot 3.2.6 changes the "Continue with SSO" action from GET to POST, so
   when SSO login is enabled use the main login page, not a bookmarked SSO
   login URL.
5. Check `/api/status/` and confirm it reports Nautobot version `3.2.6`.

Keep the database dump and LXC snapshot until both checks pass.

## Usage

Converge the role:

```sh
ansible-playbook -i inventory/hosts.yml playbooks/site.yml \
  --tags nautobot --limit nautobot_group,localhost
```

Build a seed bundle without writing to the database, then inspect it:

```sh
ansible-playbook -i inventory/hosts.yml playbooks/site.yml \
  --tags nautobot --limit nautobot_group,localhost \
  -e nautobot_run_seed_jobs=false
```

Verify seed assembly offline, with no guest involved:

```sh
ansible-playbook tests/nautobot_seed/verify_seed_bundle.yml -c local
```

See the flag ladder below before enabling anything that writes.

## Secrets and command lines

`nautobot.env` remains the systemd `EnvironmentFile`. One-shot management
commands use `{{ nautobot_root }}/.nautobot-cmd-env.sh`, rendered from
`nautobot_env` with shell-quoted `export` lines. It is owned by
`nautobot_user:nautobot_group`, has mode `0600`, and is re-rendered on each role
run. It remains on disk between runs at the same trust boundary as
`nautobot.env`.

## Server layer owner

`nautobot_server_via_collection` picks who runs the server layer: system
packages, Redis, SECRET_KEY, venv and pinned packages, settings, environment
file, uWSGI, units, migrations, the first superuser, service start and the
health wait.

- `true` (set per run with `-e nautobot_server_via_collection=true`, or in the
  group vars once the cutover is accepted): the `jpe_ansible.nautobot.server`
  collection role does all of it (`tasks/server_collection.yml`). The `server_*`
  inputs in `inventory/group_vars/nautobot_group.yml` map the `nautobot_*`
  inputs, and service accounts stay off (`server_manage_accounts: false`)
  because this role still owns the tokens.
- `false` (role default, used by the first Molecule platform): this role does it
  (`tasks/server_legacy.yml`, `tasks/server_legacy_app.yml`).

Either way this role keeps the Jobs, the export contract, the seed bundle, the
token tasks, the export and discovery schedules and the seed run.

### Running the two parts separately

With the flag `true`, the converge has two parts, each safe to run alone and
each restarting the services inside itself after the files it changed:

| Part | Tag | Covers | Run it alone with |
| --- | --- | --- | --- |
| 1 | `nautobot_server` | The collection server role and its handlers. | `--skip-tags nautobot_jobs` |
| 2 | `nautobot_jobs` | Jobs, export contract, seed bundle, post-upgrade, tokens, schedules, seed run. | `--skip-tags nautobot_server` |

Add the skip tag to the run's arguments; the template's stored `--tags` keeps
the play selected. Part 2 alone reads the SECRET_KEY file that part 1 wrote, so
run part 1 first on a new host. With the flag `false` the role refuses either
skip tag.

Part 1 runs in three stages when one runner task must stay short. Each stage
adds its skip tags to `--skip-tags nautobot_jobs`; run them in this order on an
upgrade:

| Stage | Collection tag | Covers | Skip tags to add |
| --- | --- | --- | --- |
| 1 | `server_install` | System packages, Redis, virtual environment, pinned packages. | `server_secret,server_migrate,server_config` |
| 2 | `server_migrate` | Migrations, post-upgrade, first superuser. | `server_install,server_config` |
| 3 | `server_config` | Settings, environment file, uWSGI, units, service restart, web wait. | `server_install,server_migrate` |

Stages 2 and 3 also resolve the SECRET_KEY. A new host needs one run with no
stage skip tags.

## Two layers

`tasks/main.yml` splits into:

- **Deterministic layer (always on):** system deps, user, Redis on loopback,
  SECRET_KEY, rendered config/env/uWSGI, jobs + contract copied into place,
  systemd units. Idempotent, no live-DB writes. This is what Molecule validates
  (with `nautobot_manage_app: false`).
- **Live layer (`when: nautobot_manage_app`):** venv + pip install, migrate,
  `post_upgrade` after package or custom Job changes, superuser, service start,
  export/discovery schedules, health check, and — only when gated on — the
  one-shot seed run.

## Flag ladder

Enabling flags is **ordered**: `manage_app` → `build_seed` → `run_seed_jobs` →
`run_export`. Seed and export are safe to run as an **observed shadow SSoT**; no
flag here flips authority.

`build_seed` and `run_seed_jobs` default **on**, and must be changed together.
Every converge resolves a fresh tofu inventory, so every converge is the ingest
event. Running the jobs without rebuilding replays the bundle already on the
guest — the export's ordering guard sees a successful ingest and publishes
unchanged content, which is the stale-export failure the guard exists to catch.
Rebuilding without running leaves the fresh bundle unread.

| Flag | Default | What it does | Enable when |
| --- | --- | --- | --- |
| `nautobot_server_via_collection` | `false` | Hands the server layer to the collection server role. | Per run until the cutover is accepted. |
| `nautobot_manage_app` | `true` | Runs the live layer (install/migrate/services). | Production path (default). |
| `nautobot_build_seed` | `true` | Assembles `nautobot_seed.json` — a file only, no DB write. | Production path (default). |
| `nautobot_run_seed_jobs` | `true` | DiffSyncs the seed into live Nautobot (additive). | Production path (default). |
| `nautobot_run_export` | `false` | One-shot publish of the export during the converge. | Optional. |
| `nautobot_run_discovery` | `false` | SSH-CLI device onboarding (netmiko). | Optional; out of scope. |

### OpenID Connect login

The Nautobot group enables generic OpenID Connect through Authelia. Group sync
replaces a user's groups at each login and recalculates staff and superuser
status from the configured group lists.

| Variable | Default | Behavior |
| --- | --- | --- |
| `nautobot_oidc_enabled` | `false` | Enables the OIDC backend and pipeline when `true`. |
| `nautobot_oidc_client_id` | `nautobot` | Client ID registered with Authelia. |
| `nautobot_oidc_issuer_url` | Authelia issuer from `authelia_hostname` and `PROXMOX_SUBDOMAIN` | OIDC issuer endpoint. |
| `nautobot_oidc_scope` | `openid`, `profile`, `email`, `groups` | Requested OIDC scopes; group claims require `groups`. |
| `nautobot_oidc_client_secret` | Supplied by inventory from OpenBao | Added to the protected runtime environment only when OIDC is enabled. |
| `nautobot_oidc_superuser_groups` | `[]` | IdP group names granted Nautobot superuser status; the Nautobot group uses `admins`. |
| `nautobot_oidc_staff_groups` | `[]` | IdP group names granted Nautobot staff status; the Nautobot group uses `admins`. |

Caveats:

- **`manage_app`** — idempotent; Molecule pins it `false` to skip the multi-minute install and live DB.
- **`build_seed`** — every source is independent, so any subset builds a valid
  bundle covering just those slices; a core slice whose source is absent is left
  out and its seed job skipped, and with no source at all the seed step is
  skipped. A supplied source that assembles a core array empty still fails the
  run. The tofu inventory is resolved on every run, so a seed carrying the
  guest slice alone needs nothing extra on the controller. Never enable in
  Molecule (it stamps `generated_at`, breaking idempotence) —
  `tests/nautobot_seed/verify_seed_bundle.yml` covers assembly instead.
- **`run_seed_jobs`** — every model's `delete()` is a no-op, so re-runs are safe and cannot delete another owner's objects; an empty bundle is a no-op.
- **`run_export`** — only meaningful with `run_seed_jobs`; steady-state publishing already runs daily via the beat schedule.
- **`run_discovery`** — inert unless `NAUTOBOT_ONBOARD_TARGETS` is set; native-API discovery of Proxmox/iDRAC/UniFi is a tracked follow-up.

**Publish safety:** the export writes a **separate S3 key**
(`nautobot/nautobot_export.json`) — distinct from terraform's authoritative
`ansible_inventory.json`. No consumer reads it as source, so it stays a shadow
until the authority-flip. If the export bucket is unset the upload fails closed
(nothing is published).

## Ingress catalog boundary

The published OpenTofu ingress table is the current writer for UI hostname,
path, backend, and SSO metadata. It supports a shared hostname with a
path-specific API or webhook route, which lets browser UIs be SSO-gated without
breaking machine clients. A future Nautobot Config Context mirror may validate
this catalog, but it must remain additive and non-boot-critical until the
separate authority-flip gates are complete.

## Prefix roles and `dhcp-pool`

`tasks/seed_bundle.yml` builds Nautobot prefixes from `NAUTOBOT_SEED_NETWORKS`
(a list of `{vid, name, cidr, role?}`). Each network's prefix `role` now comes
from an **optional per-network `role`**, defaulting to the VLAN `name`:

```jmespath
{prefix: cidr, vlan_vid: vid, role: role || name}
```

This lets a scope be modelled as a first-class **`dhcp-pool`** prefix (or any
free-form role) without inventing a VLAN by that name — e.g. a
`{vid: 20, name: "servers", cidr: "…", role: "dhcp-pool"}` entry, or a standalone
pool prefix. Downstream (`ssot_vlans_prefixes.py`, `export_nautobot.py`) and the
export contract already accept any free-form role, so no other change is needed.
IPv6 prefixes seed with no code change once a v6 CIDR is present in
`NAUTOBOT_SEED_NETWORKS` (see the [IPv6 roadmap](../../docs/IP_AUTHORITY.md#ipv6-roadmap-planned-not-yet-code)).

## Go-live runbook (operator-gated)

All runtime gates ship `false`/`true` at their safe defaults above; advance the
cutover deliberately:

1. Place whichever sibling-repo sources you have on the controller and export
   their paths + `NAUTOBOT_SEED_NETWORKS` (now optionally carrying
   `role: dhcp-pool` and, later, v6 CIDRs) + `NAUTOBOT_EXPORT_S3_BUCKET`. None
   of these is required on its own: the resolved tofu inventory always supplies
   the guest slice, and each absent source just contributes nothing.
2. An ordinary converge now writes `nautobot_seed.json` and DiffSyncs it into
   live Nautobot — both flags default on. To inspect the bundle before it is
   read, run once with `-e nautobot_run_seed_jobs=false` and read the file.
3. Re-run without overrides → additive DiffSync populates live Nautobot.
   Re-runnable safely.
4. Optionally `-e nautobot_run_export=true` for an immediate publish. The daily
   beat schedule also publishes, but only when an ingest has succeeded since the
   last export — otherwise it fails loudly rather than republishing stale
   content.
5. **Observe** the shadow `nautobot_export.json` for one or more cycles.
6. The **authority-flip** — tofu-proxmox deriving `tofu_inventory.json`
   *from* Nautobot instead of `deployment.json` — is a separate, upstream,
   operator-approved step. Never a default here.

## Export contract coverage (authority-flip precondition)

The flip needs the export to be a **superset of the inventory**, so a rebuild
can read the artifact alone. Contract `1.1.0` closes most of that gap:

| Inventory fact | In the export | How |
| --- | --- | --- |
| hostname | yes | `virtual_machines[].name` |
| vmid | yes | `virtual_machines[].vmid`, from the `vmid` custom field |
| node | yes | `virtual_machines[].cluster` — one Cluster per Proxmox node |
| tags | yes | `virtual_machines[].tags` |
| mac | yes | `virtual_machines[].mac` |
| address | yes | `virtual_machines[].primary_address` |
| static vs reserved | yes | `ip_addresses[].type` — `host` vs `dhcp` |
| ports | **no, by design** | see below |

**Ports stay out.** `tofu_data.constants` (service, syslog and netflow ports) is
owned by tofu-proxmox, which is the constants authority. Exporting ports from
Nautobot would re-define an upstream-owned value, which this role does not do.
A consumer that needs both reads the constants from its existing source and the
IPAM facts from here; the flip does not change who owns a port number.

Still open before the flip, and all upstream of this repo: a consumer in
tofu-proxmox that reads the artifact, agreement on what happens when Nautobot
and `deployment.json` disagree during the cutover, and a soak period long enough
to trust the shadow artifact.

See [`docs/IP_AUTHORITY.md`](../../docs/IP_AUTHORITY.md) for the full authority
model, the static-anchor policy, and the cross-repo instructions.
