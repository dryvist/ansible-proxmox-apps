# cadvisor

Deploy [cAdvisor](https://github.com/google/cadvisor) as a Docker container
on every Docker-in-LXC/VM guest, reporting per-container CPU/memory/network/
disk metrics on port `8080` for the central Prometheus scrape.

## What It Does

1. Creates the compose project directory.
2. Renders and deploys a single-container `docker-compose.yml` (cAdvisor
   image, read-only host mounts for `/`, `/var/run`, `/sys`,
   `/var/lib/docker`, `/dev/disk`, plus the `/dev/kmsg` device it needs for
   the OOM-event log source).
3. Verifies the `/metrics` endpoint answers.

## Installation

No collection dependency beyond `community.docker` (already a repo
requirement for every `*_docker` role). Consumed as an ordinary role
dependency from `playbooks/site.yml`; nothing to install separately.

## Where It Runs

Wired into `playbooks/site.yml` against Docker VMs and the inventory's
`docker_group` tag — it has nothing to report on a guest with no Docker
containers to inspect. The `docker_engine` meta dependency (`meta/main.yml`)
installs Docker itself first.

## Usage

```bash
doppler run -- ansible-playbook -i inventory/hosts.yml playbooks/site.yml \
  --limit docker_vms,docker_group,localhost --tags cadvisor
```

### Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `cadvisor_image` | `ghcr.io/google/cadvisor:v0.60.6` (digest-pinned) | Pinned upstream image. |
| `cadvisor_container_name` | `cadvisor` | Container name. |
| `cadvisor_port` | `8080` | Host port the metrics endpoint is published on. |
| `cadvisor_data_dir` | `/opt/cadvisor` | Compose project directory. |

## Known limitations

- The container runs `privileged: true`, matching cAdvisor's own upstream
  deployment guidance for `/dev/kmsg` and cgroup access. On this repo's
  Docker-in-LXC guests, cAdvisor's actual visibility is still bounded by
  whatever the outer LXC's own privilege level exposes to the nested Docker
  daemon — `privileged: true` on the container cannot grant access beyond
  that ceiling. Metrics accuracy under this repo's actual LXC configuration
  has not been live-verified.

## Verification

```bash
curl -s http://<guest-mgmt-ip>:8080/metrics | head
```

## License

Apache-2.0, matching the repository (cAdvisor itself is Apache-2.0).
