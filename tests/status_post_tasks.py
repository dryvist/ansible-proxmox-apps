"""Load the status-post playbook with its split task files expanded."""

from pathlib import Path

import yaml


PLAYBOOK = Path(__file__).resolve().parents[1] / "playbooks/status-post.yml"


def load_status_post_plays():
    """Return the status-post plays with status-post task imports in place."""

    def expand(tasks, source):
        expanded = []
        for task in tasks:
            task = dict(task)
            import_key = next(
                (key for key in ("ansible.builtin.import_tasks", "ansible.builtin.include_tasks",
                                 "import_tasks", "include_tasks") if key in task),
                None,
            )
            if import_key is None:
                for key in ("block", "rescue", "always"):
                    if key in task:
                        task[key] = expand(task[key], source)
                expanded.append(task)
                continue

            reference = task[import_key]
            reference = reference if isinstance(reference, str) else reference["file"]
            relative = Path(reference)
            if (len(relative.parts) < 2 or relative.parts[0] != "tasks"
                    or not relative.name.startswith("status-post-")
                    or relative.suffix != ".yml"):
                expanded.append(task)
                continue

            imported_path = source.parent / relative
            imported = yaml.safe_load(imported_path.read_text(encoding="utf-8"))
            children = expand(imported, imported_path)
            inherited = {key: value for key, value in task.items() if key != import_key}
            for child in children:
                child.update({key: value for key, value in inherited.items() if key != "name"})
            expanded.extend(children)
        return expanded

    plays = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))
    for play in plays:
        play["tasks"] = expand(play.get("tasks", []), PLAYBOOK)
    return plays
