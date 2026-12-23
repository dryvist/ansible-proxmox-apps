"""An apt package with a declared version is pinned, so a distribution upgrade keeps that version."""

import yaml

from health_probes_check_mode_support import REPO

ROLE = "roles/apt_pinned_package/tasks/main.yml"


def _tasks(tasks):
    # Variable files are mappings, not task lists.
    for task in tasks if isinstance(tasks, list) else []:
        yield task
        for section in ("block", "rescue", "always", "tasks", "pre_tasks", "post_tasks", "handlers"):
            yield from _tasks(task.get(section))


def _load(path):
    return list(_tasks(yaml.safe_load(path.read_text(encoding="utf-8"))))


def _names_a_version(task):
    arguments = task.get("ansible.builtin.apt", {})
    # The one-line string form always contains "=", so it always counts.
    return "=" in str(arguments if isinstance(arguments, str) else arguments.get("name", ""))


def test_only_the_shared_role_installs_a_version_limited_apt_package():
    files = [*REPO.glob("roles/*/tasks/**/*.yml"), *REPO.glob("playbooks/**/*.yml")]
    limited = {
        str(path.relative_to(REPO))
        for path in files
        for task in _load(path)
        if _names_a_version(task)
    }
    assert limited == {ROLE}


def test_the_role_pins_before_it_installs_and_releases_a_hold_after():
    pin, unpin, install, release = _load(REPO / ROLE)
    assert "Pin: version {{ apt_pinned_package_version }}" in pin["ansible.builtin.copy"]["content"]
    assert "Pin-Priority: 1001" in pin["ansible.builtin.copy"]["content"]
    assert unpin["ansible.builtin.file"]["state"] == "absent"
    assert unpin["ansible.builtin.file"]["path"] == pin["ansible.builtin.copy"]["dest"]
    assert "allow_downgrade" in install["ansible.builtin.apt"]
    assert release["ansible.builtin.dpkg_selections"]["selection"] == "install"
