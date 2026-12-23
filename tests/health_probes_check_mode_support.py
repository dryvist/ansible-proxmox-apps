"""Shared readers for role check-mode contract tests."""

from pathlib import Path

from ansible import constants as C


REPO = Path(__file__).resolve().parents[1]


def role_file(relative_path):
    """Return roles/<role>/<file> from this repository, else from the installed collection that holds the role."""
    local = REPO / relative_path
    if (REPO / Path(*Path(relative_path).parts[:2])).is_dir():
        return local
    return next(
        path
        for entry in C.COLLECTIONS_PATHS
        for path in sorted((Path(entry).expanduser() / "ansible_collections/jacobpevans").glob(f"*/{relative_path}"))
    )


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
