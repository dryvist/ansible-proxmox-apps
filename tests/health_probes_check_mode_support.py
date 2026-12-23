"""Shared readers for role check-mode contract tests."""

import re
from pathlib import Path

from ansible import constants as C


REPO = Path(__file__).resolve().parents[1]


def role_file(relative_path):
    """Return roles/<role>/<file> from this repository, else from the installed collection that holds the role."""
    local = REPO / relative_path
    if local.is_file():
        return local
    return next(
        path
        for entry in C.COLLECTIONS_PATHS
        for path in sorted((Path(entry).expanduser() / "ansible_collections/jacobpevans").glob(f"*/{relative_path}"))
    )


def role_roots():
    """This repository's roles/ folder, then that of each ansible-collection-* in requirements.yml."""
    names = re.findall(r"/ansible-collection-(\w+)\.git", (REPO / "requirements.yml").read_text(encoding="utf-8"))
    return [REPO / "roles"] + [
        next(
            path
            for entry in C.COLLECTIONS_PATHS
            if (path := Path(entry).expanduser() / "ansible_collections/jacobpevans" / name / "roles").is_dir()
        )
        for name in names
    ]


def _tasks_in(value):
    if isinstance(value, list):
        for item in value:
            yield from _tasks_in(item)
    elif isinstance(value, dict):
        if "name" in value:
            yield value
        for key in ("block", "rescue", "always"):
            if key in value:
                yield from _tasks_in(value[key])
