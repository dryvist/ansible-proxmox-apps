# Commands and testing

## Commands

> **Every converge runs through Semaphore.** Playbooks read plain environment
> variables. `scripts/run-ansible.sh` is the runner Semaphore calls and the
> break-glass path from a workstation. The commands below are that
> break-glass path, plus local development and testing.
>
> The OpenBao-node play (`--tags openbao` on `openbao_group`) is the single
> converge still run from a workstation under the secret-zero wrapper,
> because its inputs are the seal key and the provisioning identities. The
> AppRole TTL verification playbook (`verify-approle-ttls.yml`, below) runs
> through Semaphore like every other play — it is read-only against issued
> tokens and revokes everything it creates, so it carries none of the
> seal-key/provisioning-identity constraint that keeps the OpenBao-node play
> on a workstation.
>
> **Every converge has a wall-clock budget: soft warning at 5 minutes, hard
> cap at Semaphore's own per-task duration ceiling minus a 150s margin**
> (`SEMAPHORE_MAX_TASK_DURATION_SEC`, forwarded into the task environment by
> `iac-platform`; 900s minus the margin, 750s, when that env var is absent).
> `site.yml` checks the clock between stages via the shared
> `dryvist.homelab.converge_gate` playbook (imported from
> `playbooks/site/budget-gate.yml`) and stops the run at the first stage
> boundary past the cap, with a failed recap, the `TASKS RECAP` naming the
> slowest tasks, and a `--limit` rerun hint for whichever hosts recorded an
> isolated-play failure. A single task is capped at 4 minutes by
> `task_timeout` in `ansible.cfg`. A converge that needs longer is a defect
> to file, not a value to raise: scope it with `--limit <group>,localhost`
> and `--tags`. `CONVERGE_WALL_CLOCK_CAP` (seconds) is honoured only on
> `main`, the promotion boundary where a full end-to-end converge is the
> point, and even there is clamped to never exceed the Semaphore-derived
> cap; every other branch gets the default.

For a scoped ntfy server configuration change, append `ntfy_integrations` to
the template's `--skip-tags` list. This skips the independent Slack fan-out,
Zammad subscriber, canary, and ai-jobs credential stages while retaining the
ntfy server deployment and health check. Full ntfy runs still include them.

```bash
# Deploy all apps (the main pipeline does not require SOPS). A full
# site.yml is a promotion-boundary action, not a development one: scope a
# development converge with --limit and --tags (see the budget above).
scripts/run-ansible.sh playbooks/site.yml

# Deploy all apps including SOPS-only roles (e.g., haproxy, mailpit)
sops exec-env secrets.enc.yaml 'scripts/run-ansible.sh \
  playbooks/site.yml'

# Deploy GitHub runners (reads the runner registration variables)
scripts/run-ansible.sh playbooks/site.yml \
  --tags github_runner --limit docker_vms,localhost

# Add runner_prune_now to start github-runner-docker-prune.service and wait
# for it before the data-disk free-space check; alone, it runs only that.
scripts/run-ansible.sh playbooks/site.yml \
  --tags github_runner,runner_prune_now --limit docker_vms,localhost

# Read-only container audit (also the last step of every runner converge).
# It also reads only the LABELS and NO_DEFAULT_LABELS lines of each review
# runner's env file and asserts NO_DEFAULT_LABELS=true and no self-hosted.
scripts/run-ansible.sh playbooks/site.yml \
  --tags runner_container_audit --limit docker_vms,localhost

# Remove named non-runner containers, logging docker inspect and docker diff
# for each first; refuses an empty list and any runner container name.
scripts/run-ansible.sh playbooks/site.yml \
  --tags runner_remove_containers,runner_container_audit --limit docker_vms,localhost \
  -e '{"github_runner_remove_containers": ["<name>"]}'

# Edit encrypted secrets
sops secrets.enc.yaml

# Validate pipeline
ansible-playbook -i inventory/hosts.yml playbooks/validate-pipeline.yml

# Validate the whole *arr media stack via its APIs: indexer sync, download
# client safety flags (never auto-delete), qBittorrent killswitch-adjacent
# invariants (DHT/PEX/LSD off, narrow auth-bypass whitelist), media-management
# policy, root-folder <-> Plex library path consistency, and health (read-only,
# fails loud on any drift; a single failure never masks the rest of the report).
sops exec-env secrets.enc.yaml 'ansible-playbook \
  -i inventory/hosts.yml playbooks/validate-media.yml'
# Scope to one app: --tags prowlarr|radarr|sonarr|qbittorrent|flaresolverr|plex|seerr|sortarr|consistency
# Add --tags deep to actively test each indexer against its tracker (slow, live)

# Hatchet failover test (kill test A): hard-stops the first docker-ai guest
# tagged hatchet-killtest, requires the other to keep answering /ready while
# the engine takes over, then always starts the stopped guest again. Standalone,
# on-demand; never part of site.yml. Targets are derived from the published
# inventory and the PVE power token is read through the Semaphore AppRole login;
# caller-supplied values are refused. The database failover it deliberately
# does not cover is operator-owned — see roles/hatchet_docker/README.md.
ansible-playbook -i inventory/hosts.yml playbooks/hatchet-killtest.yml

# Re-trigger searches for pending monitored items (Sonarr + Radarr). Standalone,
# on-demand; never part of site.yml. Scope with --tags sonarr (or --tags radarr).
sops exec-env secrets.enc.yaml 'ansible-playbook \
  -i inventory/hosts.yml playbooks/search-missing.yml'

# Assert that issued AppRole tokens honour their declared bounds. Standalone,
# on-demand; never part of site.yml. Runs through its own Semaphore job like
# every other play; the command below is the local/on-demand form. Logs in
# with the AppRole credentials already in the environment, asserts each
# issued token's creation TTL against the declared one, and revokes every
# token it created. Roles with no ambient credentials are named in the
# output and are not covered by the run.
ansible-playbook playbooks/verify-approle-ttls.yml

# Weekly Debian guest OS upgrade. Semaphore splits the Saturday run into waves,
# one task per upgrade_wave_<n> group (at most 12 LXC containers each). Every
# run upgrades the guests it targets, but only inside the window declared in
# inventory/group_vars/all/guest_os_upgrade.yml (UTC): a run that starts late, or
# reaches a host after the window closes, skips it. Stateless containers upgrade
# in batches of a tenth of the targeted hosts. Stateful and user-facing
# containers (the groups named in playbooks/upgrade.yml) and every VM upgrade one
# at a time, each between a health snapshot (failed units, listening sockets,
# running containers) and a health check that must see the same afterwards. A
# failed host stops the run before the next batch. The apt upgrade runs with
# service restarts held; the restart is a step of its own after the packages
# are in place. Guests with another upgrade path (the groups in
# guest_os_upgrade_left_out_groups, for example GPU guests) are left out, and
# the run names each one with its reason at the end. Rerun one wave with the
# comma form of
# --limit; do not join group names with ':'. Under a wave limit the VM and
# execution-plane plays match no hosts and skip.
ansible-playbook -i inventory/hosts.yml playbooks/upgrade.yml \
  --limit upgrade_wave_1,localhost

# Feed Homebox from Nautobot (one-way CSV import, standalone, never part of
# site.yml). Without the flag it only renders the feed and logs its size: no
# Homebox credential is read and no Homebox call is made. Targets and scope are
# the homebox_feed_* variables in inventory/group_vars/homebox_group.yml.
scripts/run-ansible.sh playbooks/homebox-feed.yml --limit localhost
# Post the import to every target:
scripts/run-ansible.sh playbooks/homebox-feed.yml --limit localhost \
  -e homebox_feed_apply=true

# Fire one GitHub workflow_dispatch for pull-request reconciliation in the
# target repository (owner/repository/workflow/ref and the OpenBao GitHub
# mount + permission set all come from the environment; the ref defaults to
# main). The short-lived GitHub token is minted per run with the run's own
# OpenBao identity and never written to disk; the dispatched workflow owns
# what the reconciliation does. A Semaphore template in the target
# repository calls this every 5 minutes while enabled.
scripts/run-ansible.sh playbooks/pr-reconcile-dispatch.yml \
  -i localhost, --limit localhost

# Lint
ansible-lint
```

> **`--limit` must include `localhost`.** The inventory loader
> (`inventory/load_tofu.yml`) runs on `hosts: localhost` and populates the
> dynamic inventory via `add_host`. Running with `--limit <group>` but **not**
> `localhost` silently skips the loader, so no hosts are added and every play
> reports "no hosts matched". Always use `--limit <group>,localhost`.
>
> **`scripts/run-ansible.sh` wraps `ansible-playbook` with a stale-checkout
> guard.** The `site.yml` commands above go through it; the standalone
> playbooks below call `ansible-playbook` directly and skip it. The guard
> refuses to converge from a checkout behind its tracked branch (a stale
> checkout deploys old content and still exits 0 with a green play recap);
> `ALLOW_STALE_CHECKOUT=1` is the deliberate escape hatch for a pinned
> replay. It does **not** cover every stale-checkout case: a detached HEAD
> (CI's PR checkout, or a manual `git checkout <sha>`) has no tracked branch
> to compare against, so the guard skips the check there rather than failing
> — it does not, and structurally cannot, detect staleness on a detached
> checkout.

## Execution Performance & Optimization

A full `site.yml` evaluates 55+ hosts, and every task pays transport cost
even when it changes nothing. The PCT connection uses Paramiko directly, so
OpenSSH multiplexing does not reuse its sessions. Homarr uses the upstream
Proxmox connection plugin, with its role minimizing repeated API calls. The
levers, in order of effect:

1. **Scope with `--limit`**: the host group you are working on plus
   localhost (e.g., `--limit sortarr,localhost`). This is the lever that
   turns a fleet converge into a minutes-long one.
2. **Scope with `--tags`**: `--tags <tag-name>` runs only that role's plays
   (e.g., `--tags github_runner`). Combine with `--limit`.
3. **Cut the task count, not the per-task cost**: a loop of `command` tasks
   against one host pays the transport cost once per item. Run read-only
   probes on the controller (`delegate_to: localhost`) or collapse a loop of
   `set_fact` into one expression — see `dryvist.secrets_management/roles/openbao/tasks/init/02-initialize-cluster.yml`
   for the shape.
4. **Do not raise `forks`**: `ansible.cfg` sets it deliberately. A worker is a
   forked controller of ~110 MiB, the execution plane is memory-capped, and
   OpenSSH penalises a source that opens too many connections at once. The
   value moves only with the plane's memory limit, never from a command line.
5. **SSH pipelining and multiplexing** are enabled in `ansible.cfg` for the
   OpenSSH connection. Pipelining does not apply to PCT. Plays that need no
   facts already set `gather_facts: false`.

## Testing

### Fast (CI + pre-commit — runs automatically)

| Check | Command | When |
| --- | --- | --- |
| Ansible lint | `ansible-lint` | pre-commit, every PR |
| Playbook syntax | `ansible-playbook --syntax-check` | every PR (CI) |
| Inventory group validation | see below | every PR (CI) |
| Converge-telemetry contract | `python3 tests/test_converge_telemetry.py` | every PR (CI) |
| Molecule tests | `molecule test -s <scenario>` | develop PRs: scenarios matched by changed roles; main promotion PRs and pushes: full matrix |

The shared Ansible workflow selects scenarios from the caller's role map.
Changes to shared Ansible inputs, `requirements-ci.txt`, or unmapped paths
widen a pull request to the full matrix. `requirements.yml` and contract
workflow changes use contract-only coverage because the required contracts run
in the same `Merge Gate`. CI gate and local Molecule harness changes run the
default smoke scenario and selector self-check; other unmapped workflow paths
widen to the full matrix.

**Inventory validation locally:**

```bash
TOFU_INVENTORY_PATH=$PWD/tests/inventory_load/tofu_inventory.json \
  ansible-playbook tests/inventory_load/verify_inventory.yml \
    -i inventory/hosts.yml -c local
```

### Extended (manual)

Full Molecule test deploys the `mssql_docker` role in a Docker container,
starts SQL Server, and verifies port 1433 is accepting connections.
Requires Docker on the local machine (~5-10 min).

```bash
# Install or refresh Ansible Galaxy dependencies
python3 scripts/install_galaxy_requirements.py

# Run full test cycle (create -> converge -> idempotence -> verify -> destroy)
molecule test

# Or step through individually for debugging
molecule converge   # deploy role into container
molecule verify     # run assertions
molecule destroy    # clean up
```

### Reviewing a new check: which layer does it observe?

Ask one question of any check being added or changed: **does it observe the
layer that can actually break, or a layer upstream of it?** A check that reads
the wrong layer passes for the wrong reason, and a passing check nobody
questions is worse than no check at all.

Seams where this has bitten in practice:

| Check observes | What can still break |
| --- | --- |
| the evaluated config | whether the file reached disk |
| a file copied | whether the service parsed it |
| a command's exit code | whether it matched any hosts at all |
| a declared dependency | whether it is pinned |
| one platform | the platforms CI actually builds |
| a route responding | whether the payload was accepted |

Concrete shapes seen here: a play targeting a group nothing populates matches
zero hosts, warns once, and exits 0 having deployed nothing; a copied dashboard
reports `changed` whether or not the service could parse it; an HTTP endpoint
returns 200 to an empty body while rejecting every real payload.

Two habits that catch all of them:

- **Read the artifact back.** Query the service for what it loaded; re-fetch the
  object you wrote. An exit code describes the command, not the outcome.
- **Make failure loud.** `failed_when: false` and a permissive default turn a
  rejected request into a passing result — and an error body often maps cleanly
  over the same filters as a success body, so the output still looks plausible.

When a limit is exceeded, split the thing rather than raising the limit.
Raising it is always available and always looks reasonable, which is how a
limit stops being one.
