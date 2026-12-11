---
skill-groups: [core, homelab]
---
# Ansible Proxmox Apps — AI Agent Documentation

Configure applications on Proxmox VMs and LXC containers.
VMs/containers are provisioned by `tofu-proxmox`;
this repo handles app config only.

## Container-runtime exceptions

Guests are system containers by default. These roles run Docker because the
vendor ships no other runnable form:

- `hatchet_docker`: Hatchet v0.114.2 ships only `hatchet-cli` as a native
  binary. The engine, API and Lite come only as container images or source,
  and nixpkgs has no package. Read 2026-11-01 from the
  [v0.114.2 release assets](https://github.com/hatchet-dev/hatchet/releases/tag/v0.114.2).
- `openhands`: vendor-shipped per-conversation containers.
- `unifi_insights_docker`: UniFi-Insights-Plus ships only a container image
  (`ghcr.io/jmasarweh/unifi-log-insight`) and no native package. Read
  2026-11-16 from the [v3.7.2 release](https://github.com/jmasarweh/UniFi-Insights-Plus/releases/tag/v3.7.2).

Full docs live under `docs/agents/`, one topic per page:

- [Repo ownership and pipeline data flow](docs/agents/repo-ownership.md) —
  what this repo owns (Cribl, HAProxy, DNS, notification services,
  the media stack, ...), the syslog/netflow pipeline, and prod-vs-test rules.
- [Inventory](docs/agents/inventory.md) — Nautobot as the system of record for
  infrastructure inventory (policy; nothing reads it yet), how `load_tofu.yml`
  resolves the dynamic inventory today, its groups, and every environment
  variable a role reads.
- [Secrets management](docs/agents/secrets.md) — at-rest encryption
  and where changes to the `openbao` role are made.
- [Commands and testing](docs/agents/commands-and-testing.md) — every
  `ansible-playbook` invocation this repo supports, performance tuning, and
  the fast/extended test tiers.
- [Dev environment and related repositories](docs/agents/dev-environment.md) —
  the Nix/direnv shell and how this repo relates to its peers.

## CI

Main-target pull requests and pushes to `main` run the full Molecule matrix,
required by `Merge Gate`. Develop pull requests and non-main pushes use the
shared changed-path selection; unmapped changes fail. An empty development
selection skips Molecule while the classifier and local contracts remain
required. Public pull-request CI stays on GitHub-hosted runners.

See the canonical policy in the `JacobPEvans/.github` README, “Ansible CI policy.”

## CI failure-fix notes

- Token Limits check: `.token-limits.yaml` caps each `tests/*.py` at 4000
  tokens (o200k_base). When a test file exceeds it, move whole test blocks
  into a new sibling `tests/test_*.py` file (import shared helpers such as
  `_render`, `metric_scale`, `_message`, `_ok` from the existing test
  modules); never delete or weaken tests. Count with
  `tiktoken.get_encoding("o200k_base")`.
- `requirements-ci.txt` installs pytest for running tests locally; the
  pre-commit config has no Python formatter (only whitespace/newline hooks).

## Repo map

- Root: `ansible.cfg`, `playbooks/`, `roles/` (70+ app roles), `inventory/`,
  `tests/` (pytest + node cjs), `molecule/`, `docs/agents/`, `scripts/`.
- `.token-limits.yaml` caps file tokens (per-file budgets checked by CI);
  `.yamllint`/`.markdownlint-cli2.yaml`/`.ansible-lint` set lint configs.
- `AGENTS.md` is this memory file; update it with new durable learnings.
