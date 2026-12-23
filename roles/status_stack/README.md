# status_stack

Gatus (catalog + OIDC + keystone uptime probes), Uptime Kuma (operator status
UI) and AutoKuma (Kuma monitor sync) as one Docker-in-LXC compose project on
the tofu `status` guest.

## Split

- **Gatus** is the IaC uptime-probe source of record (catalog URLs, keystones,
  OIDC client probes, plus the `monitor_targets`-derived ICMP/TCP/HTTP checks
  below) at `60s`, scraped by Prometheus.
- **Uptime Kuma** is the status UI. Ansible creates the first admin via Kuma's
  own `/setup` endpoint; it never talks to the Kuma API directly.
- **AutoKuma** syncs Uptime Kuma monitors from `monitor_targets` via its own
  socket.io client, in static-monitors mode (one `.json` file per monitor
  under `status_stack_autokuma_static_monitors_dir`). This replaces the
  previous "no maintained first-party API worth depending on" stance — Kuma
  monitors are no longer hand-added in the UI.

## monitor_targets — one generator, two renderers

`inventory/load_tofu/monitor_targets.yml` derives ICMP/TCP/HTTP targets from
the published tofu inventory (guests, PVE nodes, and named services whose
health path is already used elsewhere in this repo — OpenBao, Cribl) and
propagates the `monitor_targets` fact to every host, the same way `tofu_data`
is propagated. Gatus and AutoKuma both render from it; nothing here
hand-declares a guest, node, or service target twice. A later Prometheus
blackbox `file_sd` package is expected to reuse the same fact.

Guests get ICMP checks. Guests tagged `specialist-eval` also get a direct Gatus
HTTP health check when one of the known platform tags appears in
`status_stack_eval_health_probes`. These probes use the same `fqdn` as that
guest's ICMP check; an unknown platform tag adds no HTTP endpoint. There is no
generic per-guest port map in this repo (`host_services` is not published).
DNS query checks are out of scope — no existing Gatus/Prometheus DNS-check
pattern exists to reuse.

Every published package cache (`tofu_data.cache_proxy_urls` and the image
registry) gets one real request per kind from `status_stack_package_cache_probes`,
every `status_stack_package_cache_interval`. These endpoints alert on the first
failed request, on the degraded topic.

## Alerting

Both Gatus and AutoKuma alert to ntfy. Gatus fires the same alert for a
status failure and a slow-response failure, so the "urgent vs degraded"
routing is implemented as a criticality split by endpoint group: `keystone`/
`node`/`service` groups route to `status_stack_ntfy_topic_urgent` (priority
`status_stack_ntfy_priority_urgent`), everything else to
`status_stack_ntfy_topic_degraded`.

Evaluation guest health probes use the existing `guest` group, the same
non-paging route as their ICMP checks. This keeps their notifications on the
degraded topic without adding or changing an alert override.

## Deadman receivers

`status_stack_deadman_endpoints` declares, per pusher, one Gatus external
endpoint under the `deadman` group and one Uptime Kuma push monitor (rendered
as an AutoKuma static monitor). Pushers `POST
/api/v1/endpoints/deadman_<name>/external?success=<bool>&error=<msg>` to Gatus
with the shared bearer token (`bao_monitoring_secrets.GATUS_EXTERNAL_TOKEN`)
and `GET /api/push/<token>?status=up|down&msg=…` to Kuma, where the push token
is `sha256("<gatus token>:<endpoint name>")[:20]`; a pusher silent for longer than its
`heartbeat` goes unhealthy in both and alerts on ntfy. The
pushers are `jacobpevans.observability.service_deadman` and the media stack's validators.

| Endpoint source | Name | Heartbeat |
| --- | --- | --- |
| Shared `service_deadman_group_checks`, selected per inventory host | `<check>-<inventory_hostname>` | `5m` |
| `status_stack_deadman_single_endpoints` | `download-vpn` | `10m` |
| `status_stack_deadman_single_endpoints` | `sqlite-backup` | `26h` |

The shared catalog and skip rules live in `inventory/group_vars/all/service_deadman.yml`.
Selection uses each host's groups and variables; a zero-replica host has a
data-disk endpoint and no runner-pool endpoint. Each selected host has its
own Gatus state and Kuma push token. The old shared service-check endpoints
are not rendered. Add other single-pusher receivers to
`status_stack_deadman_single_endpoints` with their existing names and heartbeats.

Gatus replaces spaces, `.`, `_`, `,`, `/`, `#`, `+`, and `&` in names with
`-`, then joins the group and name with `_`; the service pusher uses the same
key. Deadman alerts retain failure/success thresholds of `1` and a `24h`
minimum reminder interval. `tests/test_deadman_endpoints_declared.py`
renders a sample inventory and verifies the receiver and pusher names match.

## Auth overlays

`status_stack_authenticated_endpoints` may add API-key probes when inventory
already has Homarr/OpenBao secrets. Do not invent Authelia session automation.

## Prometheus

`prometheus_group` scrapes Gatus `/metrics` when a `status`-tagged guest exists.

## Installation

This role ships with the repo; no separate install step. Its only collection
dependency, `community.docker`, is pinned in the repo-root `requirements.yml`.
Hosts are selected from the terraform inventory: the `status`-tagged guest is
grouped into `status_group` by `inventory/load_tofu.yml`, and the
`playbooks/site/04-secrets-and-collab-apps.yml` play runs this role against it.

## Usage

Run via the standard site playbook (scoped — never the full `site.yml`):

```bash
ansible-playbook playbooks/site.yml --tags status
```

For component-scoped converges, `--tags gatus` renders Gatus configuration,
reconciles only the Gatus service, and checks its HTTP endpoint. It does not
run Docker engine setup, Uptime Kuma password or setup probes, or AutoKuma
monitor rendering. Use `--tags uptime_kuma` for the Kuma service and initial
setup, or `--tags autokuma` for the AutoKuma monitor set and service. The
untagged role run and the `status` tag still converge the full stack.

Or include the role directly against the status host:

```yaml
- name: Configure the status stack
  hosts: status_group
  become: true
  roles:
    - role: status_stack
```
