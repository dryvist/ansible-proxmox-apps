"""Each Immich guest runs one component, and the server uses only external services.

Renders the role's own templates per component, so a bundled database, a
missing secret or a password login that stays enabled fails here.
"""

import json
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles" / "immich"

BASE = {
    "immich_bind_address": "0.0.0.0",
    "immich_web_port": 2283,
    "immich_ml_port": 3003,
    "immich_valkey_port": 6379,
    "immich_data_dir": "/opt/immich",
    "immich_library_dir": "/var/lib/immich",
    "immich_cache_dir": "/var/cache/immich",
    "immich_tz": "UTC",
    "immich_server_image": "server@sha256:" + "a" * 64,
    "immich_machine_learning_image": "ml@sha256:" + "b" * 64,
    "immich_machine_learning_cuda_image": "ml-cuda@sha256:" + "c" * 64,
    "immich_valkey_image": "valkey@sha256:" + "d" * 64,
    "immich_ml_gpu": False,
    "immich_db_host": "db.example.test",
    "immich_db_port": 5432,
    "immich_db_user": "immich",
    "immich_db_name": "immich",
    "immich_db_password": "db-pw",
    "immich_db_vector_extension": "pgvector",
    "immich_valkey_host": "valkey.example.test",
    "immich_valkey_password": "valkey-pw",
}


def _render(name: str, **overrides) -> str:
    env = Environment(loader=FileSystemLoader(ROLE / "templates"), undefined=StrictUndefined)
    env.filters["to_nice_json"] = lambda value: json.dumps(value, indent=4)
    return env.get_template(name).render(**{**BASE, **overrides})


def _services(component: str, **overrides) -> dict:
    return yaml.safe_load(_render("docker-compose.yml.j2", immich_component=component, **overrides))["services"]


def _defaults() -> dict:
    return yaml.safe_load((ROLE / "defaults" / "main.yml").read_text(encoding="utf-8"))


def test_each_component_renders_only_its_own_service():
    assert list(_services("server")) == ["immich-server"]
    assert list(_services("ml")) == ["immich-machine-learning"]
    assert list(_services("valkey")) == ["valkey"]


def test_server_keeps_cache_on_its_own_mount_and_reads_the_config_file():
    volumes = _services("server")["immich-server"]["volumes"]
    assert "/var/lib/immich:/data" in volumes
    assert "/var/cache/immich/thumbs:/data/thumbs" in volumes
    assert "/var/cache/immich/encoded-video:/data/encoded-video" in volumes
    assert "/opt/immich/immich-config.json:/config/immich-config.json:ro" in volumes


def test_server_env_points_at_external_database_and_valkey():
    facts = {"processor_vcpus": 80, "processor_nproc": 4}
    cores = Environment().from_string(_defaults()["immich_cpu_cores"]).render(ansible_facts=facts)
    env = _render("env.j2", immich_component="server", immich_cpu_cores=cores)
    assert "DB_HOSTNAME=db.example.test" in env
    assert "CPU_CORES=4" in env.splitlines()
    assert "DB_PASSWORD=db-pw" in env
    assert "REDIS_HOSTNAME=valkey.example.test" in env
    assert "REDIS_PASSWORD=valkey-pw" in env
    assert "IMMICH_CONFIG_FILE=/config/immich-config.json" in env
    assert "DB_DATA_LOCATION" not in env


def test_server_selects_the_vector_extension_the_shared_cluster_provides():
    assert "DB_VECTOR_EXTENSION=pgvector" in _render("env.j2", immich_component="server", immich_cpu_cores=4)
    assert _defaults()["immich_db_vector_extension"] == "vectorchord"
    group = yaml.safe_load((ROOT / "inventory/group_vars/immich_group.yml").read_text(encoding="utf-8"))
    assert group["immich_db_vector_extension"] == "pgvector"


def test_ml_uses_the_cuda_image_and_reserves_a_gpu_only_when_asked():
    cpu = _services("ml")["immich-machine-learning"]
    gpu = _services("ml", immich_ml_gpu=True)["immich-machine-learning"]
    assert cpu["image"].startswith("ml@") and "deploy" not in cpu
    assert gpu["image"].startswith("ml-cuda@")
    assert gpu["deploy"]["resources"]["reservations"]["devices"][0]["driver"] == "nvidia"


def test_valkey_keeps_its_password_out_of_the_command_line():
    service = _services("valkey")["valkey"]
    assert "valkey-pw" not in json.dumps(service)
    conf = _render("valkey.conf.j2", immich_component="valkey")
    assert "requirepass valkey-pw" in conf
    assert 'save ""' in conf and "appendonly no" in conf


def test_server_config_uses_oidc_only_and_leaves_database_backups_to_the_cluster():
    config = _defaults()["immich_config"]
    assert config["passwordLogin"]["enabled"] is False
    assert config["oauth"]["enabled"] is True
    assert config["oauth"]["tokenEndpointAuthMethod"] == "client_secret_post"
    assert config["oauth"]["storageLabelClaim"] == "preferred_username"
    assert config["oauth"]["mobileOverrideEnabled"] is True
    assert config["backup"]["database"]["enabled"] is False
    assert config["machineLearning"]["urls"] == "{{ immich_ml_urls }}"


def test_images_are_v3_4_2_pinned_by_digest():
    defaults = _defaults()
    for key in ("immich_server_image", "immich_machine_learning_image", "immich_machine_learning_cuda_image"):
        assert ":v3.4.2" in defaults[key] and "@sha256:" in defaults[key]


def test_inventory_maps_each_component_to_its_group():
    groups = (ROOT / "inventory" / "load_tofu" / "lxc_groups.yml").read_text(encoding="utf-8")
    assert "'immich-ml' in (item.value.tags" in groups
    assert "'immich-valkey' in (item.value.tags" in groups
    assert yaml.safe_load((ROOT / "inventory/group_vars/immich_group.yml").read_text())["immich_component"] == "server"
    assert yaml.safe_load((ROOT / "inventory/group_vars/immich_ml_group.yml").read_text())["immich_component"] == "ml"
    assert yaml.safe_load((ROOT / "inventory/group_vars/immich_valkey_group.yml").read_text())["immich_component"] == "valkey"
