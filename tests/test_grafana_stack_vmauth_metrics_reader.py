"""The required vmauth metrics reader fails closed and verifies a live query."""

import json
from pathlib import Path

import jinja2
from jinja2 import meta
import pytest
import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles/grafana_stack"
SAMPLE_TOKEN = "fixture-quota-reader-token"
SAMPLE_WRITE_TOKEN = "fixture-quota-writer-token"
VMAUTH_TOKEN_TASKS = yaml.safe_load((ROLE / "tasks/vmauth_token.yml").read_text(encoding="utf-8"))


def _task(name):
    return next(task for task in VMAUTH_TOKEN_TASKS if task.get("name") == name)


def _defaults():
    return yaml.safe_load((ROLE / "defaults/main/10-vmauth.yml").read_text(encoding="utf-8"))


def _token_task(name):
    return next(task for task in VMAUTH_TOKEN_TASKS if task.get("name") == name)


def _render(template_name, context):
    environment = jinja2.Environment(undefined=jinja2.StrictUndefined)
    environment.filters["bool"] = lambda value: value is True or str(value).lower() == "true"
    environment.filters["to_json"] = json.dumps
    source = (ROLE / "templates" / template_name).read_text(encoding="utf-8")
    names = {name: "fixture" for name in meta.find_undeclared_variables(environment.parse(source))}
    names.update(context)
    return environment.from_string(source).render(names)


@pytest.mark.parametrize(
    "required, token, accepted",
    [(False, "", True), (False, "token", True), (True, "", False), (True, "token", True)],
)
def test_required_reader_token_guard(required, token, accepted):
    task = _task("Require the vmauth metrics reader token when query verification is enabled")
    templar = Templar(
        loader=DataLoader(),
        variables={
            "grafana_stack_vmauth_metrics_reader_required": required,
            "grafana_stack_vmauth_metrics_reader_token": token,
        },
    )
    assert templar.evaluate_conditional(trust_as_template(task["ansible.builtin.assert"]["that"][0])) is accepted
    assert task["when"] == "grafana_stack_vmauth_enabled | bool"
    assert task["no_log"] is True


def test_metrics_query_verification_uses_the_required_reader_without_logging_data():
    verify = yaml.safe_load((ROLE / "tasks/verify.yml").read_text(encoding="utf-8"))
    deploy_block = verify[0]["block"]
    vmauth = next(task for task in deploy_block if task.get("name") == "Verify the vmauth quota route")
    query = next(
        task for task in vmauth["block"]
        if task.get("name") == "Verify vmauth answers an authorized metrics query"
    )

    assert query["ansible.builtin.uri"]["url"].endswith("/api/v1/query?query=up")
    assert query["ansible.builtin.uri"]["headers"]["Authorization"] == (
        "Bearer {{ grafana_stack_vmauth_metrics_reader_token }}"
    )
    assert query["ansible.builtin.uri"]["status_code"] == 200
    assert query["no_log"] is True
    assert query["when"] == "grafana_stack_vmauth_metrics_reader_required | bool"


READER_PATHS = [
    "/api/v1/query",
    "/api/v1/query_range",
    "/api/v1/series",
    "/api/v1/labels",
    "/api/v1/label/[^/]+/values",
]
SAMPLE_READER_TOKEN = "fixture-metrics-reader-token"


def test_metrics_reader_defaults_to_no_token_and_read_only_paths():
    defaults = _defaults()
    assert defaults["grafana_stack_vmauth_metrics_reader_token"] == ""
    assert defaults["grafana_stack_vmauth_metrics_reader_required"] is False
    assert defaults["grafana_stack_vmauth_metrics_reader_paths"] == READER_PATHS


def test_metrics_reader_token_is_optional_and_read_from_its_own_bucket():
    quota_request = _token_task("Read the vmauth quota tokens from OpenBao")["community.hashi_vault.vault_kv2_get"]
    read = _token_task("Read the vmauth metrics reader token from OpenBao")
    assert read["community.hashi_vault.vault_kv2_get"] == {**quota_request, "path": "apps/metrics-reader"}
    assert read["failed_when"] is False
    assert read["no_log"] is True
    resolve = _token_task("Resolve the vmauth metrics reader token")
    assert set(resolve["ansible.builtin.set_fact"]) == {"grafana_stack_vmauth_metrics_reader_token"}
    assert resolve["no_log"] is True
    assert _token_task(
        "Require the vmauth metrics reader token when query verification is enabled"
    )["when"] == "grafana_stack_vmauth_enabled | bool"


@pytest.mark.parametrize(
    "result, accepted",
    [
        ({"msg": "Invalid or missing path ['apps/metrics-reader']"}, True),
        ({"msg": "Forbidden: Permission Denied to path ['apps/metrics-reader']."}, False),
        ({"secret": {"metrics_reader_token": SAMPLE_READER_TOKEN}}, True),
    ],
)
def test_only_an_absent_metrics_reader_bucket_is_accepted_as_a_read_error(result, accepted):
    templar = Templar(loader=DataLoader(), variables={"grafana_stack_vmauth_metrics_reader_secret": result})
    assertion = _token_task(
        "Reject vmauth metrics reader secret read errors other than an absent bucket"
    )["ansible.builtin.assert"]
    assert templar.evaluate_conditional(trust_as_template(assertion["that"][0])) is accepted


def _vmauth_users(reader_token):
    defaults = _defaults()
    return yaml.safe_load(_render("vmauth.yml.j2", {
        "grafana_stack_vmauth_quota_token": SAMPLE_TOKEN,
        "grafana_stack_vmauth_write_token": SAMPLE_WRITE_TOKEN,
        "grafana_stack_vmauth_quota_expr": defaults["grafana_stack_vmauth_quota_expr"],
        "grafana_stack_vmauth_writer_label": defaults["grafana_stack_vmauth_writer_label"],
        "grafana_stack_vmauth_metrics_reader_token": reader_token,
        "grafana_stack_vmauth_metrics_reader_paths": defaults["grafana_stack_vmauth_metrics_reader_paths"],
        "grafana_stack_vm_port": 8428,
    }))["users"]


@pytest.mark.parametrize("reader_token", ["", "   "])
def test_no_metrics_reader_client_without_its_token(reader_token):
    assert len(_vmauth_users(reader_token)) == 2


def test_metrics_reader_client_reaches_only_read_only_query_paths():
    users = _vmauth_users(SAMPLE_READER_TOKEN)
    assert len(users) == 3
    reader = users[2]
    assert reader["bearer_token"] == SAMPLE_READER_TOKEN
    assert reader["url_map"] == [{"src_paths": READER_PATHS, "url_prefix": "http://127.0.0.1:8428/"}]
    for user in users:
        for route in user["url_map"]:
            for path in route["src_paths"]:
                if user is not users[1]:
                    assert not any(word in path for word in ("import", "delete", "admin", "/api/v1/write"))
