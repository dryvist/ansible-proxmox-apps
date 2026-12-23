# immich

Deploys [Immich](https://immich.app), a self-hosted photo and video library, as
**Docker-in-LXC**. Each guest runs one component, so each one is sized and
backed up on its own:

| Component | Group (tag) | Runs |
| --- | --- | --- |
| `server` | `immich_group` (`immich`) | `immich-server` |
| `ml` | `immich_ml_group` (`immich-ml`) | `immich-machine-learning`, the CUDA image on a guest also tagged `nvidia-gpu` |
| `valkey` | `immich_valkey_group` (`immich-valkey`) | Valkey for the job queue, with no persistence |

The database lives on the shared Postgres cluster (`postgres_group`), which
installs the vector extension and backs it up. `immich_db_vector_extension`
names that extension for Immich (`vectorchord` by default, or `pgvector`).
Immich's own database dump stays off.

## Installation

This role ships in the `ansible-proxmox-apps` repository and is applied by
`playbooks/site.yml`. Install collection dependencies with:

```bash
python3 scripts/install_galaxy_requirements.py
```

## Prerequisites

- tofu-proxmox declares each guest with its tag, and the server guest's
  library and cache datasets bind-mounted at `immich_library_dir` and
  `immich_cache_dir`.
- tofu-proxmox publishes the `immich_web`, `immich_ml` and `immich_valkey`
  service ports.
- OpenBao holds `secret/apps/immich` (`immich_db_password`,
  `immich_valkey_password`) and the Authelia client secret
  `authelia_oidc_immich_client_secret`.
- A GPU machine-learning guest has the NVIDIA container toolkit installed.

## Variables

| Variable | Default | Description |
| --- | --- | --- |
| `immich_component` | `server` | `server`, `ml` or `valkey` |
| `immich_library_dir` | `/var/lib/immich` | Library dataset: originals, uploads, profiles, backups |
| `immich_cache_dir` | `/var/cache/immich` | Cache dataset: thumbnails and encoded video |
| `immich_ml_urls` | `[]` | Machine-learning URLs, tried in order |
| `immich_ml_gpu` | `false` | Run the CUDA image and reserve a GPU |
| `immich_cpu_cores` | cores the guest may use | Cores the server may use (`CPU_CORES`) |
| `immich_integrity_checks_weekday` | `0` | Cron weekday of the integrity checks |
| `immich_integrity_checks_start_hour` | `3` | Hour of the first check, in `immich_tz`; the others follow hourly |
| `immich_integrity_checks_minute` | `7` | Minute of each check |
| `immich_config` | OIDC only, storage template, no DB dump, weekly integrity checks | Rendered to `IMMICH_CONFIG_FILE` |
| `immich_manage_services` | `true` | False (molecule) renders config but skips compose up |

## Usage

```bash
ansible-playbook playbooks/site.yml --tags immich
```

Users sign in with SSO; password login is off. Create the first admin with
`immich-admin grant-admin` inside the server container after their first login.
