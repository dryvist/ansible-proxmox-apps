"""Preload-library extensions (VectorChord) install, preload and restart only under an explicit gate.

The shared cluster serves many apps, so adding a preload library must never restart it during a routine
converge. These tests render the role's own expressions and when-clauses, so a dropped gate, a lost
existing preload entry or an unpinned package fails here rather than on the live cluster.
"""

from pathlib import Path

import yaml
from jinja2 import Environment

ROOT = Path(__file__).resolve().parents[1]


def _load(relative: str):
    return yaml.safe_load((ROOT / relative).read_text(encoding="utf-8"))


def _defaults() -> dict:
    return _load("roles/postgres/defaults/main/00-install-and-backup.yml")


def _env() -> Environment:
    env = Environment()
    env.filters["bool"] = bool
    env.filters["flatten"] = lambda lists: [item for sub in lists for item in sub]
    env.filters["dict2items"] = lambda d: [{"key": k, "value": v} for k, v in d.items()]
    return env


def _preload_task() -> dict:
    tasks = _load("roles/postgres/tasks/main/cluster_config.yml")[0]["block"]
    (task,) = [
        t for t in tasks
        if t.get("community.postgresql.postgresql_alter_system", {}).get("param") == "shared_preload_libraries"
    ]
    return task


def _extension_task() -> dict:
    tasks = [t for top in _load("roles/postgres/tasks/main/roles_and_databases.yml") for t in top.get("block", [])]
    (task,) = [t for t in tasks if "community.postgresql.postgresql_ext" in t]
    return task


def test_vchord_ships_as_a_pinned_release_deb_for_postgres_18():
    deb = _defaults()["postgres_extension_debs"]["vchord"]
    assert deb["pg_major"] == "18"
    assert deb["url"].endswith("/1.1.1/postgresql-18-vchord_1.1.1-1_amd64.deb")
    assert deb["sha256"] == "7637a18a97157db8d904bb7093e5ce33b6a395c0acac9ae6b660032f3d57a33e"
    assert deb["preload"] == "vchord"


def test_pgvector_pin_applies_to_the_shared_app_cluster_only():
    # Immich accepts pgvector >=0.5 <1; PGDG's newest is 1.x.
    assert _defaults()["postgres_extension_package_versions"] == {}
    group_vars = _load("inventory/group_vars/postgres_group.yml")
    assert group_vars["postgres_extension_package_versions"] == {"vector": "0.8*"}


def test_preload_value_keeps_existing_entries_and_adds_vchord_once():
    expression = _preload_task()["community.postgresql.postgresql_alter_system"]["value"]
    template = _env().from_string(expression)
    debs = _defaults()["postgres_extension_debs"]
    databases = [{"name": "immich", "extensions": ["vector", "vchord", "cube", "earthdistance"]}]
    rendered = template.render(
        postgres_running_preload={"query_result": [{"shared_preload_libraries": "pg_stat_statements"}]},
        postgres_extension_debs=debs,
        postgres_managed_databases_effective=databases,
    ).strip()
    assert rendered == "pg_stat_statements,vchord"
    again = template.render(
        postgres_running_preload={"query_result": [{"shared_preload_libraries": "pg_stat_statements, vchord"}]},
        postgres_extension_debs=debs,
        postgres_managed_databases_effective=databases,
    ).strip()
    assert again == "pg_stat_statements,vchord"


def test_preload_task_runs_only_when_a_database_needs_a_preload_library():
    task = _preload_task()
    debs = _defaults()["postgres_extension_debs"]
    env = _env()
    gate = lambda dbs: all(
        env.compile_expression(c)(
            postgres_extension_debs=debs,
            postgres_managed_databases_effective=dbs,
        )
        for c in task["when"]
    )
    assert gate([{"name": "immich", "extensions": ["vchord"]}])
    assert not gate([{"name": "nautobot"}])


def test_preload_change_restarts_only_with_explicit_permission():
    assert _preload_task()["notify"] == "Restart postgresql for preload libraries"
    handlers = _load("roles/postgres/handlers/main.yml")
    (handler,) = [h for h in handlers if h["name"] == "Restart postgresql for preload libraries"]
    env = _env()
    allowed = lambda value: all(env.compile_expression(c)(postgres_allow_restart=value, ansible_check_mode=False) for c in handler["when"])
    assert allowed(True)
    assert not allowed(False)
    assert _load("roles/postgres/defaults/main/00-install-and-backup.yml")["postgres_allow_restart"] is False


def test_preload_extensions_wait_until_the_library_is_loaded():
    task = _extension_task()
    assert task["community.postgresql.postgresql_ext"]["cascade"] is True
    debs = _defaults()["postgres_extension_debs"]
    env = _env()

    def creates(extension, running):
        return all(
            env.compile_expression(c)(
                item=[{"name": "immich"}, extension],
                postgres_extension_debs=debs,
                postgres_running_preload={"query_result": [{"shared_preload_libraries": running}]},
            )
            for c in task["when"]
        )

    assert not creates("vchord", "")
    assert creates("vchord", "vchord")
    assert creates("earthdistance", "")


def test_immich_database_is_declared_on_the_shared_cluster():
    group_vars = _load("inventory/group_vars/postgres_group.yml")
    (immich,) = [d for d in group_vars["postgres_managed_databases"] if d["name"] == "immich"]
    assert immich["user"] == "immich"
    assert immich["extensions"] == ["vector", "cube", "earthdistance"]
    assert "bao_apps_secrets.immich_db_password" in immich["password"]
    assert "mandatory(" in immich["password"]


def test_shared_cluster_pins_its_running_major():
    # The unversioned package follows PGDG's newest major and would create a second, empty cluster.
    group_vars = _load("inventory/group_vars/postgres_group.yml")
    assert group_vars.get("postgres_version") == "18"
