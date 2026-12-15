"""The domain->groups scoping map names only real domains and real groups.

playbooks/site/00-resource-domain-secrets-prefetch.yml's "Pre-fetch resource-domain
secrets from OpenBao" play declares openbao_secrets_domain_groups (which
domains this run's hosts need, per group) as hand-maintained data,
independent of the domain catalog in dryvist.secrets_management's
playbooks/group_vars/all/openbao_secrets.yml and
of the group names in that same play's `hosts:` pattern, the scope-detection
plays immediately above it, and the tofu-tag-derived groups
used by the ClickHouse, Langfuse, Git mirror, and iDRAC KVM consumers. A typo or a
renamed/removed domain or group on either side would make
dryvist.homelab.openbao_secrets' narrow_domains.yml silently
decide a domain is never needed -- exactly the empty-secret-over-a-live-one
failure class this scoping was built not to reintroduce.

The functional behaviour of the narrowing gate itself is proven against the
production task file in dryvist.secrets_management/tests/openbao_secrets/verify_domain_scoping.yml;
this test only pins the real map's own vocabulary.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml
from jinja2 import Template

from app_agent_helpers import _render
from secrets_collection_support import SECRETS_DOMAIN_CATALOG

ROOT = Path(__file__).resolve().parent.parent
PLAYBOOK = ROOT / "playbooks" / "site" / "00-resource-domain-secrets-prefetch.yml"
SCOPE_DETECT_PLAYBOOK = ROOT / "playbooks" / "site" / "00a-secrets-scope-detect.yml"
DOMAIN_GROUPS_FILE = ROOT / "playbooks" / "site" / "vars" / "openbao_secrets_domain_groups.yml"
DOMAINS_FILE = SECRETS_DOMAIN_CATALOG
LEGACY_PREFETCH_GROUPS_FILE = (
    ROOT / "tests" / "inventory_load" / "managed_secrets_legacy_groups.yml"
)
LXC_GROUPS_FILE = ROOT / "inventory" / "load_tofu" / "lxc_groups.yml"

PREFETCH_PLAY_NAME = "Pre-fetch resource-domain secrets from OpenBao"
MEDIA_SCOPE_GROUP = "media_group"
TOFU_TAG_CONSUMER_GROUPS = {
    "clickhouse_group": "clickhouse",
    "langfuse_group": "langfuse",
    "git_mirror_group": "git-mirror",
    "idrac_kvm_group": "idrac",
    "homebox_group": "homebox",
    "docker_ai_group": "docker-ai",
    "leantime_group": "leantime",
    "wall_group": "wall",
}
DEADMAN_SCOPE_GROUPS = {
    "technitium_dns_group",
    "traefik_group",
    "haproxy_group",
    "openbao_group",
    "docker_vms",
}


def _load_plays() -> list[dict]:
    with PLAYBOOK.open() as f:
        return yaml.safe_load(f)


def _prefetch_play() -> dict:
    plays = _load_plays()
    for play in plays:
        if play.get("name") == PREFETCH_PLAY_NAME:
            return play
    raise AssertionError(f"could not find the {PREFETCH_PLAY_NAME!r} play")


def _hosts_pattern_groups(hosts_value: str) -> set[str]:
    return {group for group in re.split(r"[\s:]+", hosts_value) if group}


def _render_prefetch_hosts(*, managed=False, media=False, deadman_groups=None) -> str:
    scope_facts = {}
    if managed:
        scope_facts["openbao_secrets_managed_group_in_scope"] = True
    if media:
        scope_facts["openbao_secrets_media_group_in_scope"] = True
    if deadman_groups:
        scope_facts["openbao_secrets_deadman_groups_in_scope"] = sorted(deadman_groups)
    return Template(_prefetch_play()["hosts"]).render(
        hostvars={"localhost": scope_facts}
    ).strip()


def _domain_groups() -> dict:
    with DOMAIN_GROUPS_FILE.open() as f:
        return yaml.safe_load(f)["openbao_secrets_domain_groups"]


def _declared_domain_names() -> set[str]:
    with DOMAINS_FILE.open() as f:
        data = yaml.safe_load(f)
    return {domain["name"] for domain in data["openbao_secrets_domains"]}


def _legacy_prefetch_groups() -> set[str]:
    with LEGACY_PREFETCH_GROUPS_FILE.open() as f:
        return set(yaml.safe_load(f)["managed_secrets_legacy_groups"])


def _tofu_tag_consumer_groups() -> set[str]:
    source = LXC_GROUPS_FILE.read_text()
    return {
        group
        for group, tag in TOFU_TAG_CONSUMER_GROUPS.items()
        if re.search(
            rf"\['{re.escape(group)}'\]\s*if '{re.escape(tag)}' in "
            r"\(item\.value\.tags \| default\(\[\]\)\)",
            source,
        )
    }


def _deadman_detect_play() -> dict:
    detect_plays = yaml.safe_load(SCOPE_DETECT_PLAYBOOK.read_text())
    for play in detect_plays:
        if play.get("name") == "Detect whether this run's --limit includes a deadman watchdog host":
            return play
    raise AssertionError("could not find the deadman watchdog scope detector play")


def _render_detected_deadman_groups(group_hosts: dict[str, list[str]], active_hosts: set[str]) -> set[str]:
    play = _deadman_detect_play()
    expression = play["tasks"][0]["ansible.builtin.set_fact"][
        "openbao_secrets_deadman_groups_in_scope"
    ]
    hostvars = {
        host: {"group_names": [group for group, members in group_hosts.items() if host in members]}
        for host in active_hosts
    }
    rendered = _render(
        expression,
        {
            "openbao_secrets_deadman_scope_groups": play["vars"]["openbao_secrets_deadman_scope_groups"],
            "hostvars": hostvars,
            "ansible_play_hosts_all": sorted(active_hosts),
        },
    )
    return set(rendered if isinstance(rendered, list) else yaml.safe_load(rendered))


def test_prefetch_play_selects_the_capability_group():
    assert _hosts_pattern_groups(
        _render_prefetch_hosts(managed=True, media=True, deadman_groups=DEADMAN_SCOPE_GROUPS)
    ) == {"managed_secrets_group"}


def test_media_only_limit_fetches_media_domain_and_publishes_it_to_localhost():
    # scripts/run-ansible.sh adds localhost to Semaphore's --limit, so the
    # fallback play runs on the controller while the media detector supplies
    # media_group as the active consumer group.
    prefetch_hosts = _hosts_pattern_groups(_render_prefetch_hosts(media=True))
    assert prefetch_hosts == {"managed_secrets_group", "localhost"}
    assert prefetch_hosts & {"localhost", "media_group"} == {"localhost"}
    assert "media" in _domains_requested_for_active_groups({"media_group"})

    detect_plays = yaml.safe_load(SCOPE_DETECT_PLAYBOOK.read_text())
    media_detect = next(
        play
        for play in detect_plays
        if play.get("name") == "Detect whether this run's --limit includes a media-stack host"
    )
    assert media_detect["hosts"] == "media_group"
    assert media_detect["tasks"][0]["ansible.builtin.set_fact"] == {
        "openbao_secrets_media_group_in_scope": True
    }

    play = _prefetch_play()
    block = next(task["block"] for task in play["tasks"] if "block" in task)
    publish = next(
        task
        for task in block
        if task.get("name") == "Publish the media domain's secrets to localhost too"
    )
    assert publish["ansible.builtin.set_fact"]["bao_media_secrets"]
    assert publish["delegate_to"] == "localhost"
    assert publish["delegate_facts"] is True
    assert publish["run_once"] is True


def test_deadman_only_limit_uses_controller_fallback_too():
    assert _hosts_pattern_groups(
        _render_prefetch_hosts(deadman_groups={"traefik_group"})
    ) == {
        "managed_secrets_group",
        "localhost",
    }

    deadman_detect = _deadman_detect_play()
    assert deadman_detect["hosts"] == (
        "technitium_dns_group:traefik_group:haproxy_group:openbao_group:docker_vms"
    )
    assert set(deadman_detect["vars"]["openbao_secrets_deadman_scope_groups"]) == DEADMAN_SCOPE_GROUPS
    assert _render_detected_deadman_groups(
        {
            "technitium_dns_group": ["dns"],
            "traefik_group": ["ingress"],
            "haproxy_group": ["proxy"],
            "openbao_group": ["bao"],
            "docker_vms": ["docker"],
        },
        {"ingress"},
    ) == {"traefik_group"}


def test_openbao_only_limit_fetches_only_its_mapped_domain_set():
    groups_in_scope = _render_detected_deadman_groups(
        {
            "technitium_dns_group": ["dns"],
            "traefik_group": ["ingress"],
            "haproxy_group": ["proxy"],
            "openbao_group": ["bao"],
            "docker_vms": ["docker"],
        },
        {"bao"},
    )
    assert groups_in_scope == {"openbao_group"}
    assert _hosts_pattern_groups(
        _render_prefetch_hosts(deadman_groups=groups_in_scope)
    ) == {"managed_secrets_group", "localhost"}

    requested = _domains_requested_for_active_groups(groups_in_scope)
    unmapped_domains = _declared_domain_names() - set(_domain_groups())
    assert set(_domain_groups()["monitoring"]) & groups_in_scope == {"openbao_group"}
    assert requested == unmapped_domains | {"monitoring"}


def test_managed_host_limit_keeps_the_original_prefetch_hosts():
    assert _hosts_pattern_groups(
        _render_prefetch_hosts(managed=True, media=True, deadman_groups={"openbao_group"})
    ) == {
        "managed_secrets_group"
    }

    detect_plays = yaml.safe_load(SCOPE_DETECT_PLAYBOOK.read_text())
    managed_detect = next(
        play
        for play in detect_plays
        if play.get("name") == "Detect whether this run's --limit includes a managed secrets host"
    )
    assert managed_detect["hosts"] == "managed_secrets_group"
    assert managed_detect["tasks"][0]["ansible.builtin.set_fact"] == {
        "openbao_secrets_managed_group_in_scope": True
    }


def test_every_mapped_domain_is_a_real_declared_domain():
    mapped_domains = set(_domain_groups().keys())
    declared_domains = _declared_domain_names()

    unknown = mapped_domains - declared_domains
    assert not unknown, (
        f"openbao_secrets_domain_groups names domain(s) {sorted(unknown)} that "
        f"are not in dryvist.secrets_management's playbooks/group_vars/all/openbao_secrets.yml's "
        f"openbao_secrets_domains ({sorted(declared_domains)}) -- a typo here "
        "makes narrow_domains.yml silently ignore that entry."
    )


def test_every_mapped_group_is_reachable_by_the_scoping_gate():
    reachable_groups = (
        _legacy_prefetch_groups()
        | {MEDIA_SCOPE_GROUP}
        | DEADMAN_SCOPE_GROUPS
        | _tofu_tag_consumer_groups()
    )

    all_mapped_groups: set[str] = set()
    for groups in _domain_groups().values():
        all_mapped_groups.update(groups)

    unreachable = all_mapped_groups - reachable_groups
    assert not unreachable, (
        f"openbao_secrets_domain_groups names group(s) {sorted(unreachable)} "
        "that the scoping gate can never see as active: they are neither in "
        "the pre-fetch play's own `hosts:` pattern nor one of the two "
        "out-of-play scope groups (media_group, the deadman watchdog set) or "
        "a tofu-tag-derived consumer group "
        "detected by the plays immediately above it -- any domain mapped "
        "ONLY to such a group would never be fetched, on any run."
    )


def test_clickhouse_domain_is_mapped_to_its_real_consumer_groups():
    clickhouse_groups = _domain_groups().get("clickhouse", [])
    assert clickhouse_groups == ["clickhouse_group", "langfuse_group"]
    assert set(clickhouse_groups) <= _tofu_tag_consumer_groups() | _legacy_prefetch_groups()


def test_postgres_backup_s3_domain_is_mapped_to_both_postgres_groups():
    assert _domain_groups().get("postgres_backup_s3") == [
        "postgres_group",
        "postgres_ai_group",
    ]


def _domains_requested_for_active_groups(active_groups: set[str]) -> set[str]:
    domain_groups = _domain_groups()
    return {
        domain
        for domain in _declared_domain_names()
        if not domain_groups.get(domain)
        or set(domain_groups[domain]).intersection(active_groups)
    }


def test_default_grafana_only_scope_fetches_apps_without_clickhouse():
    requested = _domains_requested_for_active_groups({"grafana_group"})
    assert "apps" in requested
    assert "clickhouse" not in requested


def test_domains_with_no_traced_consumer_are_left_unmapped_not_guessed():
    # observability and local-cloud have no consumer anywhere in this repo
    # today (see the map's own comment) -- they must be ABSENT from the map
    # (the "always fetch" safe default), never present with a guessed,
    # unverified group list.
    mapped_domains = set(_domain_groups().keys())
    for unconsumed in ("observability", "local-cloud"):
        assert unconsumed not in mapped_domains, (
            f"{unconsumed!r} has no traced consumer in this repo and must stay "
            "out of openbao_secrets_domain_groups so it is always fetched, not "
            "gated on a guessed group list"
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
