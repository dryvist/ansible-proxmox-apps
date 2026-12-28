# Repo ownership and pipeline data flow

## This Repo Owns

- **Cribl Edge** (`cribl_edge` role — native install on LXC containers)
- **Cribl Stream** (`cribl_stream` role — native install on LXC containers)
  - Fleet policy: Cribl Cloud fleets are reserved for Linux machines
    (the LXC/VM nodes this repo deploys). macOS hosts run standalone,
    GitOps-managed Edge nodes (see nix-darwin docs/CRIBL-GITOPS.md).
- **HAProxy** (LXC container, syslog/netflow VIP forwarding to Cribl LXCs)
- **Syslog forwarding** (`syslog_forwarder` role — every managed Linux guest
  ships host + native-service logs on the Linux syslog port -> Cribl Edge ->
  Splunk `os` index; HAProxy sends directly to an Edge backend to avoid
  hairpinning its own messages through the syslog VIP)
- **Mailpit** (LXC container, SMTP relay with web UI)
- **ntfy** (LXC container, push notification server)
- **iDRAC KVM** (`idrac_kvm_docker` role — domistyle/idrac6 HTML5 KVM viewer +
  host `ipmitool`, Docker on dedicated VM 251). A Mac-only OrbStack exploratory
  variant lives at `orbstack-kubernetes/docker/idrac-webtop` (webtop +
  OpenWebStart + self-signed jar wrapper) and is not used in production.
- **Media stack**: `download_vpn` (qBittorrent-nox + Prowlarr behind
  Proton WireGuard with a fail-closed dual-stack nftables killswitch, NAT-PMP
  port forwarding, and three layers of continuous killswitch validation), plus
  LAN-only `sonarr`, `radarr`, `plex` (install + idempotent non-fatal claim +
  library-section creation), `seerr` (request UI, Docker-in-LXC), and
  `servarr_wiring` (idempotent API self-wiring: deterministic API keys, public
  Prowlarr indexers, Prowlarr -> Sonarr/Radarr app sync, and media-management
  settings — hardlinks + recycler bin). Root folders + qBittorrent download
  clients are owned by the devopsarr `servarr-config` tofu module
  (`tofu-proxmox`); reusable quality definitions and general policy by the
  `configarr` role (TRaSH-Guides). `servarr_wiring` does not manage profiles.
  `sonarr_language_audit` is a scheduled, read-only systemd timer that
  compares each episode file's recorded audio language against policy and
  reports mismatches (log + ntfy) — no Sonarr connection or setting touched.
- **Sortarr** (`sortarr` role — read-only media-library insights dashboard,
  Docker-in-LXC; reaches Sonarr/Radarr/Plex over the LAN via their existing
  API keys, no new *arr-side wiring).
- **Converge-freshness telemetry** (`callback_plugins/converge_telemetry.py` —
  posts per-host converge success/failure events to Splunk HEC at end of every
  `site.yml` run, so stale configuration management is detectable. Inert under
  `--check`, so a dry run cannot make a stale host look fresh. The SPL for
  the stale-converge and orphan-host alerts ships in
  [CONVERGE_FRESHNESS.md](../CONVERGE_FRESHNESS.md); the saved searches
  themselves land in `ansible-splunk`.)

**This repo does NOT own Splunk.** Splunk is managed by `ansible-splunk`.

## Pipeline Data Flow

```text
Sources: external network gear + managed Linux guest OS logs
         (syslog_forwarder role, Linux port 1517)
         -> HAProxy LXC (175, TCP+UDP 514-518, 1514-1518, 2055)
           |
       Cribl Edge LXCs (180, 181) [syslog ports 1514-1518]
         - Pipeline: sets index + sourcetype by port
         - Output: Splunk HEC (https, port 8088)
           |
       Cribl Stream LXCs (182, 183) [IPFIX port 2055]
         - Pipeline: sets index=netflow, sourcetype=ipfix
         - Output: Splunk HEC (https, port 8088)
           |
       Splunk Enterprise (200, managed by ansible-splunk)
```

## Production vs Testing Environments

| Environment | Infrastructure | Purpose |
| --- | --- | --- |
| **Production** | LXC containers, Proxmox VMs | Real pipeline workflows, production data |
| **Testing/Dev** | Docker Swarm on docker-host VM | Non-production experiments, Molecule tests |

**Rule:** ALL production log/network pipelines flow through LXC containers.
Docker Swarm on docker-host (250) is the non-production zone for development
and testing only. High-volume network traffic must never flow through
Docker's virtualized networking stack.

### docker-host VM (250) — Workload Classes

| Class | Services | Network | Ansible Tags |
| --- | --- | --- | --- |
| **Dev/Test** | mssql, etc. | default bridge | `mssql_docker` |

These workload classes are isolated by Docker network and Compose project.

### Syslog Port Assignments (from tofu pipeline_constants)

| Port | Source | Splunk Index |
| --- | --- | --- |
| 1514 | UniFi | unifi |
| 1515 | Palo Alto | firewall |
| 1516 | Cisco ASA | firewall |
| 1517 | Linux | os |
| 1518 | Windows | os |

### NetFlow Port (from tofu pipeline_constants)

| Port | Source | Splunk Index |
| --- | --- | --- |
| 2055 | UniFi IPFIX (UDP) | netflow |

### Service Ports (from tofu pipeline_constants)

| Port | Service |
| --- | --- |
| 8000 | Splunk Web UI |
| 8088 | Splunk HEC (HTTPS) |
| 8089 | Splunk Management |
| 8404 | HAProxy Stats |
| 9420 | Cribl Edge API |
| 9000 | Cribl Stream API (also S3 API on `object-storage` LXC) |
| 9001 | object-storage Console (loopback only) |
| 3142 | apt-cacher-ng |
| 1025 | Mailpit SMTP |
| 8025 | Mailpit Web UI |
| 8080 | ntfy HTTP |

Values are sourced from `tofu-proxmox/locals.tf`
`pipeline_constants.{service_ports, netflow_ports, vector_db_ports}`.
Do not hand-edit — fix the constant and re-run the producer workspace so
the published inventory is refreshed.
