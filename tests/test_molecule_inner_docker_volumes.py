"""A scenario that starts a Docker daemon inside its instance needs a volume.

The instance is itself a container, so its root filesystem is an overlay. An
inner daemon left on that root unpacks image layers into it, and the kernel
does not accept an overlay as the upper layer of another overlay: a layer
carrying a whiteout entry fails on the mknod that records it. Layers without
one extract normally, so the failure reads as a bad image rather than a bad
scenario, and it only appears once someone deploys an image built with a
delete in a later layer.

Which scenarios nest is derived, not listed: the CI scenario selector already
closes each scenario over the roles it reaches, meta dependencies included, so
a scenario nests exactly when that closure contains docker_engine.
"""

import importlib.util
from pathlib import Path
import unittest

import yaml
from ansible import constants as C


ROOT = Path(__file__).resolve().parents[1]
SELECTOR = ROOT / ".github" / "scripts" / "select-molecule-scenarios.py"
# Where an inner daemon keeps image and container layers. Which one is in use
# depends on the image store it selected, so both are covered.
LAYER_ROOTS = ("/var/lib/docker", "/var/lib/containerd")


def _load_selector():
    spec = importlib.util.spec_from_file_location("scenario_selector", SELECTOR)
    if spec is None or spec.loader is None:
        raise ImportError(f"no loader for {SELECTOR}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _engine_roles():
    """docker_engine, and each collection role that depends on it."""
    return {"docker_engine"} | {
        meta.parents[1].name
        for entry in C.COLLECTIONS_PATHS
        for meta in Path(entry).expanduser().glob("ansible_collections/jacobpevans/*/roles/*/meta/main.yml")
        if "docker_engine" in meta.read_text(encoding="utf-8")
    }


def _nesting_scenarios():
    selector = _load_selector()
    engine_roles = _engine_roles()
    known = selector.roles_on_disk() | engine_roles
    return sorted(
        scenario
        for scenario, roles in selector.scenario_roles(known).items()
        if roles & engine_roles
    )


class MoleculeInnerDockerVolumes(unittest.TestCase):
    def test_nesting_scenarios_give_the_inner_daemon_a_volume(self):
        scenarios = _nesting_scenarios()
        self.assertTrue(scenarios, "no scenario was found to run an inner daemon")
        for scenario in scenarios:
            config = yaml.safe_load(
                (ROOT / "molecule" / scenario / "molecule.yml").read_text(encoding="utf-8")
            )
            for platform in config["platforms"]:
                with self.subTest(scenario=scenario, platform=platform["name"]):
                    volumes = platform.get("volumes", [])
                    for root in LAYER_ROOTS:
                        self.assertIn(
                            root,
                            volumes,
                            f"{root} is left on the instance's own overlay rootfs",
                        )
                    self.assertIs(
                        platform.get("keep_volumes"),
                        False,
                        "destroy leaves the inner daemon's anonymous volumes on the runner",
                    )


if __name__ == "__main__":
    unittest.main()
