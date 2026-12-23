"""Reverse-direction tests for the OpenBao domain -> groups scoping map.

Moved out of ``test_openbao_secrets_domain_scoping_map.py`` to keep that
module under the repository's token limit. The original tests only catch a
map entry that points at something unreal; this module catches a map entry
that is simply missing by walking the real evidence trail instead.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from test_openbao_secrets_domain_scoping_map import (
    PREFETCH_PLAY_NAME,
    ROOT,
    _declared_domain_names,
    _domain_groups,
    _hosts_pattern_groups,
    _legacy_prefetch_groups,
)

# ---------------------------------------------------------------------------
# Reverse direction: does every domain a pre-fetch play group ACTUALLY
# consumes appear in the map? The tests above only catch a map entry that
# points at something unreal; they can't catch a map entry that is simply
# missing. This walks the real evidence trail instead (group_vars + the
# roles each group's own play(s) run) and flags any (domain, group) pair it
# finds that the map doesn't declare.
#
# Scope, matching narrow_domains.yml's own scoping mechanism: only roles
# named directly by a `roles:` list or a top-level `include_role`/
# `import_role` task in a play whose `hosts:` contains the group. A role
# that reaches a domain fact only via a further include_role/import_role
# inside ANOTHER role is not followed -- see the module docstring above for
# why (narrow_domains.yml itself doesn't need that either).
# ---------------------------------------------------------------------------

SITE_DIR = ROOT / "playbooks" / "site"
ROLES_DIR = ROOT / "roles"
GROUP_VARS_DIR = ROOT / "inventory" / "group_vars"


def _fact_name_for_domain(domain: str) -> str:
    return f"bao_{domain.replace('-', '_')}_secrets"


def _references_domain(text: str, domain: str) -> bool:
    return re.search(rf"\b{re.escape(_fact_name_for_domain(domain))}\b", text) is not None


def _iter_tasks(tasks) -> list[dict]:
    out = []
    for task in tasks or []:
        if not isinstance(task, dict):
            continue
        out.append(task)
        for key in ("block", "rescue", "always"):
            out.extend(_iter_tasks(task.get(key)))
    return out


def _roles_named_in_play(play: dict) -> set[str]:
    names: set[str] = set()
    for entry in play.get("roles") or []:
        name = entry.get("role") if isinstance(entry, dict) else entry
        if name:
            names.add(name)
    tasks = []
    for key in ("pre_tasks", "tasks", "post_tasks"):
        tasks.extend(_iter_tasks(play.get(key)))
    for task in tasks:
        for key in ("ansible.builtin.include_role", "ansible.builtin.import_role", "include_role", "import_role"):
            spec = task.get(key)
            if isinstance(spec, dict) and spec.get("name"):
                names.add(spec["name"])
    return names


def _plays_targeting_group(group: str) -> list[dict]:
    # Excludes the pre-fetch play itself: its own `hosts:` lists every group
    # only because it is the play DOING the fetch, and its include_role of
    # openbao_secrets naturally mentions every domain name generically --
    # that is not evidence any one of those groups consumes a domain.
    matches = []
    for playbook in sorted(SITE_DIR.glob("*.yml")):
        plays = yaml.safe_load(playbook.read_text())
        if not isinstance(plays, list):
            continue
        for play in plays:
            if not isinstance(play, dict) or "hosts" not in play:
                continue
            if play.get("name") == PREFETCH_PLAY_NAME:
                continue
            groups = {g.lstrip("!") for g in _hosts_pattern_groups(str(play["hosts"]))}
            if group in groups:
                matches.append(play)
    return matches


def _domains_consumed_by_group(group: str, declared_domains: set[str]) -> set[str]:
    texts = []
    group_vars_file = GROUP_VARS_DIR / f"{group}.yml"
    if group_vars_file.is_file():
        texts.append(group_vars_file.read_text())
    for play in _plays_targeting_group(group):
        for role in _roles_named_in_play(play):
            role_dir = ROLES_DIR / role
            if not role_dir.is_dir():
                continue  # e.g. an external collection FQCN -- not resolvable locally
            for path in role_dir.rglob("*"):
                if path.is_file():
                    texts.append(path.read_text(errors="ignore"))
    return {d for d in declared_domains if any(_references_domain(t, d) for t in texts)}


def test_every_domain_a_group_actually_consumes_is_declared_in_the_map():
    in_play_groups = _legacy_prefetch_groups()
    declared_domains = _declared_domain_names()
    domain_groups = _domain_groups()

    missing = sorted(
        (domain, group)
        for group in in_play_groups
        for domain in _domains_consumed_by_group(group, declared_domains)
        if group not in domain_groups.get(domain, [])
    )
    assert not missing, (
        f"these (domain, group) pairs are actually consumed (per group_vars/role "
        f"evidence) but missing from openbao_secrets_domain_groups: {missing} -- "
        "narrow_domains.yml would silently skip fetching that domain for that group"
    )
