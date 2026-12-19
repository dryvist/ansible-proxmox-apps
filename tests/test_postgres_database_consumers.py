"""Database-consumer passwords use named arrangements and the shared domain prefetch."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

from secrets_collection_support import HOMELAB_ROLES


ROOT = Path(__file__).resolve().parents[1]


def _load(relative: str):
    return yaml.safe_load((ROOT / relative).read_text(encoding="utf-8"))


def _render(value, variables):
    if isinstance(value, dict):
        return {key: _render(item, variables) for key, item in value.items()}
    if isinstance(value, list):
        return [_render(item, variables) for item in value]
    if not isinstance(value, str):
        return value
    return Templar(loader=DataLoader(), variables=variables).template(
        trust_as_template(value)
    )


def test_shared_secret_path_builder_derives_postgres_password_field():
    plugin = HOMELAB_ROLES.parent / "plugins" / "filter" / "secret_path.py"
    spec = spec_from_file_location("homelab_secret_path", plugin)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)

    path_filter = module.FilterModule().filters()["secret_path"]
    password_arrangement = {
        "service": "postgres",
        "instance": "twenty",
        "access": "rw",
        "kind": "password",
    }
    assert path_filter(
        {**password_arrangement, "kind": password_arrangement["kind"].upper()},
        "field",
    ) == "POSTGRES_TWENTY_RW_PASSWORD"


def test_prefetch_builds_the_database_consumer_domain_from_arrangements():
    task = _load("playbooks/tasks/scope_database_consumer_secrets.yml")[0]
    consumer = {
        "name": "twenty",
        "cluster": "postgres-apps",
        "password_secret": {
            "service": "postgres",
            "instance": "twenty",
            "access": "rw",
            "kind": "password",
        },
    }
    variables = {
        "openbao_secrets_active_groups": ["postgres_group"],
        "openbao_secrets_domain_groups_source": {
            "database-consumers": ["postgres_group", "postgres_ai_group"],
        },
        "groups": {
            "postgres_group": ["postgres-apps-1", "postgres-apps-2"],
            "postgres_ai_group": ["postgres-ai-1"],
        },
        "ansible_play_hosts_all": ["postgres-apps-1", "postgres-apps-2"],
        "hostvars": {
            "postgres-apps-1": {
                "postgres_database_consumer_cluster": "postgres-apps",
                "postgres_database_consumers": [consumer],
            },
            "postgres-apps-2": {
                "postgres_database_consumer_cluster": "postgres-apps",
                "postgres_database_consumers": [consumer],
            },
            "postgres-ai-1": {
                "postgres_database_consumer_cluster": "postgres-ai",
                "postgres_database_consumers": [],
            },
        },
    }
    for name, value in task["vars"].items():
        variables[name] = _render(value, variables)
    domain = variables["_database_consumer_domain"]

    assert domain["name"] == "database-consumers"
    assert domain["credential_domain"] == "ansible-converge"
    assert domain["paths"] == [
        {
            "service": "postgres",
            "instance": "twenty",
            "access": "rw",
            "kind": "PASSWORD",
        },
    ]
    assert "mount:" not in str(task)
    assert "path:" not in str(task)
    assert "field:" not in str(task)


def test_publisher_and_postgres_role_key_passwords_by_consumer_name():
    publish_tasks = _load("playbooks/tasks/publish_secret_domain_facts.yml")
    publish = next(
        task
        for task in publish_tasks
        if task.get("name") == "Publish database-consumer passwords by consumer name"
    )
    publish_expression = publish["ansible.builtin.set_fact"]["bao_db_consumer_secrets"]
    role_tasks = _load("roles/postgres/tasks/main/database_consumers.yml")
    provision = next(
        task
        for task in role_tasks
        if task.get("name") == "Add each catalog consumer to the effective managed database list"
    )
    password_expression = provision["ansible.builtin.set_fact"]["postgres_database_consumer_databases"]

    assert "dryvist.homelab.secret_path('field')" in publish_expression
    assert "kind" in publish_expression
    assert "item.name" in publish_expression
    assert "bao_db_consumer_secrets[item.name]" in password_expression
    assert "item.password_secret.field" not in str(role_tasks)


def test_effective_databases_are_computed_after_consumers_are_added():
    tasks = _load("roles/postgres/tasks/main/database_consumers.yml")
    consumers_added = next(
        index
        for index, task in enumerate(tasks)
        if task.get("name") == "Add each catalog consumer to the effective managed database list"
    )
    effective_computed = next(
        index
        for index, task in enumerate(tasks)
        if task.get("name") == "Compute effective managed databases after resolving consumers"
    )

    assert effective_computed > consumers_added
