"""Roles and catalogs of the dryvist collections that the contract tests read.

The OpenBao and Authelia roles live in dryvist.secrets_management, and the
resource-domain reader role lives in dryvist.homelab. Contract tests read their
sources from the installed collections. Run
`python3 scripts/install_galaxy_requirements.py` before running pytest.
"""

from pathlib import Path

from ansible import constants as C
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

COLLECTION_ROOT = Path("ansible_collections", "dryvist")


def _installed_collection(name: str) -> Path:
    for entry in C.COLLECTIONS_PATHS:
        candidate = Path(entry).expanduser() / COLLECTION_ROOT / name
        if candidate.is_dir():
            return candidate
    raise RuntimeError(
        f"dryvist.{name} is not installed; "
        "run `python3 scripts/install_galaxy_requirements.py` first"
    )


SECRETS_COLLECTION = _installed_collection("secrets_management")
SECRETS_ROLES = SECRETS_COLLECTION / "roles"
# The OpenBao resource-domain catalog: each domain and its KV paths.
SECRETS_DOMAIN_CATALOG = (
    SECRETS_COLLECTION / "playbooks" / "group_vars" / "all" / "openbao_secrets.yml"
)
HOMELAB_ROLES = _installed_collection("homelab") / "roles"


def read_secrets_role(rel: str) -> str:
    return (SECRETS_ROLES / rel).read_text(encoding="utf-8")


def _load_role_defaults(role: str, loader: DataLoader) -> dict:
    """Load a role's defaults the way the role loader does: defaults/main.yml
    when the role has one, otherwise every defaults/main/*.yml merged in
    sorted order. Trusted as templates, like role vars are, so default values
    holding expressions (e.g. "{{ openbao_kv_mount }}/data/ai/donna") render
    instead of leaking through as literal text.
    """
    defaults_dir = SECRETS_ROLES / role / "defaults"
    single = defaults_dir / "main.yml"
    if single.is_file():
        return loader.load_from_file(str(single), trusted_as_template=True) or {}

    merged: dict = {}
    for path in sorted((defaults_dir / "main").glob("*.yml")):
        merged.update(loader.load_from_file(str(path), trusted_as_template=True) or {})
    return merged


def render_secrets_role_default(role: str, name: str, extra_vars: dict | None = None):
    """Render one default of roles/<role>, with extra_vars over the role's defaults."""
    loader = DataLoader()
    variables = _load_role_defaults(role, loader)
    variables.update(extra_vars or {})
    return Templar(loader=loader, variables=variables).template(variables[name])


def render_secrets_role_template(role: str, template: str, extra_vars: dict | None = None) -> str:
    """Render roles/<role>/templates/<template> from the installed collection.

    Renders with ansible-core's own Templar so the output matches a real
    template task: the role's templates directory is the jinja2 search path,
    so sibling includes such as agent-read-policy.hcl.j2 resolve, and the
    full Ansible filter set (mandatory, to_json, ...) is available. Variables
    are the role's defaults overlaid by extra_vars.
    """
    loader = DataLoader()
    variables = _load_role_defaults(role, loader)
    variables.update(extra_vars or {})
    templates_dir = SECRETS_ROLES / role / "templates"
    templar = Templar(loader=loader, variables=variables).copy_with_new_env(
        searchpath=[str(templates_dir)]
    )
    source = trust_as_template((templates_dir / template).read_text(encoding="utf-8"))
    return templar.template(source)
