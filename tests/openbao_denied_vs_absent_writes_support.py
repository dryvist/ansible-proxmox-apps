"""Shared helpers for OpenBao denied-vs-absent write tests.

Supports test_openbao_denied_vs_absent_writes.py and
test_openbao_denied_vs_absent_writes_probes.py.
"""

from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

from secrets_collection_support import SECRETS_DOMAIN_CATALOG, SECRETS_ROLES

ROOT = Path(__file__).resolve().parents[1]

# The real markers, read out of the role defaults rather than retyped.
BAO_ABSENT = yaml.safe_load(
    (SECRETS_ROLES / "openbao/defaults/main/01b-app-secrets.yml").read_text()
)["openbao_absent_stderr_marker"]
MOD_ABSENT = yaml.safe_load(SECRETS_DOMAIN_CATALOG.read_text(encoding="utf-8"))[
    "openbao_secrets_absent_msg_marker"
]

# What the two tools actually emit, taken from the CLI and from
# community.hashi_vault's vault_kv2_get source.
CLI_ABSENT = f"{BAO_ABSENT} at secret/apps/nope\n"
CLI_DENIED = "Code: 403. Errors:\n\n* 1 error occurred:\n\t* permission denied\n"
MOD_ABSENT_MSG = (
    f"{MOD_ABSENT} ['apps/nope'] with secret version 'latest'. "
    "Check the path or secret version."
)
MOD_DENIED_MSG = "Forbidden: Permission Denied to path ['apps/nope']."


def _tasks(path):
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))


def _find(rel, name):
    def walk(items):
        for t in items or []:
            if t.get("name") == name:
                return t
            for key in ("block", "rescue", "always"):
                if key in t:
                    hit = walk(t[key])
                    if hit:
                        return hit
        return None

    hit = walk(_tasks(rel))
    if hit is None:
        raise AssertionError(f"task {name!r} not found in {rel}")
    return hit


def _render(expr, variables, wrap=True):
    templar = Templar(loader=DataLoader())
    templar.available_variables = variables
    text = "{{ " + expr + " }}" if wrap else expr
    return templar.template(trust_as_template(text))


def _all(conds, variables):
    """Render a `failed_when` / `when` list. Ansible ANDs the elements.

    A bare YAML boolean is passed through rather than templated. That keeps the
    negative control honest: with the pre-fix `failed_when: false` this returns
    False, so the DENIED assertions fail (the real detection) while the absent
    and success assertions still pass -- absence was always tolerated correctly,
    and it is only the denial that was conflated with it. Templating the boolean
    instead would raise, turning every case red and hiding which one changed.
    """
    if not isinstance(conds, list):
        conds = [conds]
    return all(
        c if isinstance(c, bool) else bool(_render(c, variables)) for c in conds
    )


def _cli(rc, stderr, stdout="{}"):
    return {"rc": rc, "stderr": stderr, "stdout": stdout}


OPENBAO_WRITE_METHODS = {"POST", "PUT", "PATCH"}
OPENBAO_WRITE_COMMANDS = ("bao kv put", "bao kv patch", "bao write", "vault kv put", "vault kv patch", "vault write")


def _writes_to_openbao(items):
    """Names of the tasks under items, recursively, that write to OpenBao."""
    found = []
    for task in items or []:
        for key in ("block", "rescue", "always"):
            found += _writes_to_openbao(task.get(key))
        request = task.get("ansible.builtin.uri") or task.get("uri")
        if request and str(request.get("method", "GET")).upper() in OPENBAO_WRITE_METHODS:
            found.append(task.get("name", "?"))
        for module in ("ansible.builtin.command", "ansible.builtin.shell", "command", "shell"):
            body = task.get(module)
            if body is not None and any(w in str(body).lower() for w in OPENBAO_WRITE_COMMANDS):
                found.append(task.get("name", "?"))
        if "community.hashi_vault.vault_write" in task:
            found.append(task.get("name", "?"))
    return found