"""Test infrastructure for the Home Assistant SSoT job tests.

Stubs django/nautobot the way tests/nautobot_nodes_seed.py does, so the job's
real load(), fetch and ORM-phase logic run without a Nautobot install. All
devices, ids, MACs and hosts here are made up.

This module provides the shared test fixtures, fake objects, and stub module
installation used by the test_nautobot_smart_home_seed.py test suite.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import types
from pathlib import Path
from typing import Any, ClassVar

ROOT = Path(__file__).resolve().parents[1]
JOBS = ROOT / "roles/nautobot/files/jobs"
JOB_PATH = JOBS / "ssot_smart_home.py"

# Stub and job modules installed by load_job(); torn down after every test so
# the repo-wide pytest suite never reuses these fakes or their stale model refs.
STUB_MODULES = (
    "diffsync",
    "nautobot",
    "nautobot.apps",
    "nautobot.apps.jobs",
    "nautobot.dcim",
    "nautobot.dcim.models",
    "nautobot.extras",
    "nautobot.extras.choices",
    "nautobot.extras.models",
    "nautobot_ssot",
    "nautobot_ssot.contrib",
    "nautobot_ssot.jobs",
    "nautobot_ssot.jobs.base",
    "ssot_common",
    "ssot_smart_home_fetch",
    "ssot_smart_home_models",
    "websocket",
    "django",
    "django.contrib",
    "django.contrib.contenttypes",
    "django.contrib.contenttypes.models",
)

# Made-up registry/state payloads in exactly the shape the Home Assistant
# WebSocket commands return. No real names, MACs or hosts.
FIXTURE_PAYLOADS = {
    "areas": [
        {"area_id": "area-0001", "name": "Living Room"},
        {"area_id": "area-0002", "name": "Garage"},
    ],
    "devices": [
        {
            "id": "lamp0001",
            "name": "Desk Lamp",
            "name_by_user": None,
            "manufacturer": "Acme Lighting",
            "model": "WL-100",
            "area_id": "area-0001",
            "disabled_by": None,
            "entry_type": None,
            "connections": [["mac", "02:00:00:00:00:01"]],
        },
        {
            "id": "sensor002",
            "name": None,
            "name_by_user": "Hall Motion Sensor",
            "manufacturer": "SenseCo",
            "model": "MS-2",
            "area_id": None,
            "disabled_by": None,
            "entry_type": None,
            "connections": [],
        },
        {
            "id": "radio003",
            "name": "Old Radio",
            "name_by_user": None,
            "manufacturer": "NoiseWorks",
            "model": "NR-3",
            "area_id": None,
            "disabled_by": "user",
            "entry_type": None,
            "connections": [],
        },
        {
            "id": "service4",
            "name": "Hub Service",
            "name_by_user": None,
            "manufacturer": None,
            "model": None,
            "area_id": None,
            "disabled_by": None,
            "entry_type": "service",
            "connections": [],
        },
        {
            "id": "deadplug",
            "name": "Dead Plug",
            "name_by_user": None,
            "manufacturer": "Sockety",
            "model": "SP-5",
            "area_id": None,
            "disabled_by": None,
            "entry_type": None,
            "connections": [],
        },
        {
            "id": "ghost06",
            "name": "Ghost Device",
            "name_by_user": None,
            "manufacturer": None,
            "model": None,
            "area_id": None,
            "disabled_by": None,
            "entry_type": None,
            "connections": [],
        },
        {
            "id": "dup0007",
            "name": "Desk Lamp",
            "name_by_user": None,
            "manufacturer": "Acme Lighting",
            "model": "WL-100",
            "area_id": None,
            "disabled_by": None,
            "entry_type": None,
            "connections": [],
        },
        {
            "id": "hidden08",
            "name": "Shy Switch",
            "name_by_user": None,
            "manufacturer": "Fliptronics",
            "model": "FS-8",
            "area_id": None,
            "disabled_by": None,
            "entry_type": None,
            "connections": [],
        },
        {
            "id": "anon0009",
            "name": None,
            "name_by_user": None,
            "manufacturer": None,
            "model": None,
            "area_id": None,
            "disabled_by": None,
            "entry_type": None,
            "connections": [],
        },
    ],
    "entities": [
        {"entity_id": "light.desk_lamp", "device_id": "lamp0001", "disabled_by": None},
        {
            "entity_id": "binary_sensor.hall_motion",
            "device_id": "sensor002",
            "disabled_by": None,
        },
        {"entity_id": "switch.old_radio", "device_id": "radio003", "disabled_by": None},
        {"entity_id": "switch.dead_plug", "device_id": "deadplug", "disabled_by": None},
        {"entity_id": "light.desk_lamp_2", "device_id": "dup0007", "disabled_by": None},
        {"entity_id": "switch.shy_switch", "device_id": "hidden08", "disabled_by": "user"},
        {"entity_id": "switch.anon_switch", "device_id": "anon0009", "disabled_by": None},
    ],
    "states": [
        {"entity_id": "light.desk_lamp", "state": "on"},
        {"entity_id": "binary_sensor.hall_motion", "state": "clear"},
        {"entity_id": "switch.old_radio", "state": "unavailable"},
        {"entity_id": "switch.dead_plug", "state": "unknown"},
        {"entity_id": "light.desk_lamp_2", "state": "on"},
        {"entity_id": "switch.anon_switch", "state": "on"},
    ],
}


class Record:
    """An object with named attributes, standing in for a model instance."""

    def __init__(self, **attrs: Any) -> None:
        self.custom_field_data = {}
        self.saves: list = []
        self.__dict__.update(attrs)

    def validated_save(self) -> None:
        """Record that the job wrote to this row."""
        self.saves.append(True)


class FakeM2M:
    """Stand-in for a content_types / m2m descriptor."""

    def __init__(self) -> None:
        self.added: list = []

    def add(self, *items) -> None:
        self.added.extend(items)


class FakeLogger:
    """Capture the job's log calls so skip reasons can be asserted."""

    def __init__(self) -> None:
        self.records: list[tuple[str, str, tuple]] = []

    def info(self, template, *args) -> None:
        self.records.append(("info", str(template), args))

    def warning(self, template, *args) -> None:
        self.records.append(("warning", str(template), args))

    def messages(self, level: str) -> list[str]:
        """The rendered messages logged at ``level``."""
        return [
            template % args if args else template
            for got, template, args in self.records
            if got == level
        ]


class FakeQuerySet(list):
    """List with the queryset methods the job chains onto filter()."""

    def select_related(self, *_args):
        """Ignore prefetch hints; the fakes are already whole objects."""
        return self

    def exists(self) -> bool:
        return len(self) > 0


def _lookup(item: Record, key: str) -> Any:
    """Resolve a Django-style `a__b` lookup, traversing dicts for JSON keys."""
    value: Any = item
    for part in key.split("__"):
        if isinstance(value, dict):
            value = value.get(part)
        else:
            value = getattr(value, part, None)
    return value


class FakeDeviceManager:
    """Minimal Django manager: only the filter() the job actually calls."""

    filter_calls: ClassVar[list[dict]] = []

    def __init__(self, store: list[Record]) -> None:
        self.store = store

    def filter(self, **kwargs):
        """Return the records matching every supplied lookup, and record it."""
        FakeDeviceManager.filter_calls.append(dict(kwargs))
        return FakeQuerySet(
            [
                item
                for item in self.store
                if all(_lookup(item, key) == value for key, value in kwargs.items())
            ]
        )


class _Adapter:
    """Stand-in for diffsync.Adapter that just collects added models."""

    def __init__(self, *_a, **_k) -> None:
        self.added: list[Any] = []

    def add(self, model) -> None:
        self.added.append(model)


class _Model:
    """Stand-in for the pydantic-ish DiffSync model base."""

    def __init__(self, **attrs: Any) -> None:
        self.__dict__.update(attrs)


def _device_cls(store: list[Record]):
    manager = FakeDeviceManager(store)
    return type("Device", (), {"objects": manager})


def _install_stub_modules(store: list[Record]) -> None:
    """Install the stubs the job module imports, exactly once per test."""
    FakeDeviceManager.filter_calls = []

    dcim = types.ModuleType("nautobot.dcim.models")
    dcim.Device = _device_cls(store)

    extras_models = types.ModuleType("nautobot.extras.models")

    class _ExternalIntegration:
        """Placeholder for the ObjectVar's model= reference."""

        class objects:
            """Stand-in for the manager the ObjectVar queryset needs."""

            @staticmethod
            def all():
                return []

    class _Status:
        """Stand-in for Status.objects.get_or_create."""

        class objects:
            @staticmethod
            def get_or_create(name=None, defaults=None):
                record = Record(name=name, color=(defaults or {}).get("color"))
                record.content_types = FakeM2M()
                return record, True

    class _CustomField:
        """Stand-in for CustomField.objects.get_or_create."""

        class objects:
            @staticmethod
            def get_or_create(key=None, defaults=None):
                spec = defaults or {}
                record = Record(key=key, label=spec.get("label"), type=spec.get("type"))
                record.content_types = FakeM2M()
                return record, True

    extras_models.ExternalIntegration = _ExternalIntegration
    extras_models.Status = _Status
    extras_models.CustomField = _CustomField

    extras_choices = types.ModuleType("nautobot.extras.choices")
    extras_choices.SecretsGroupAccessTypeChoices = types.SimpleNamespace(TYPE_HTTP="http")
    extras_choices.SecretsGroupSecretTypeChoices = types.SimpleNamespace(TYPE_TOKEN="token")

    contenttypes = types.ModuleType("django.contrib.contenttypes.models")

    class _ContentType:
        """Stand-in for the ContentType model's get_for_model."""

        class objects:
            @staticmethod
            def get_for_model(_model):
                return "content-type"

    contenttypes.ContentType = _ContentType

    nautobot = types.ModuleType("nautobot")
    apps_jobs = types.ModuleType("nautobot.apps.jobs")
    apps_jobs.register_jobs = lambda *_a, **_k: None
    apps_jobs.ObjectVar = lambda **_kwargs: None

    diffsync = types.ModuleType("diffsync")
    diffsync.Adapter = _Adapter

    ssot_contrib = types.ModuleType("nautobot_ssot.contrib")
    ssot_contrib.NautobotAdapter = _Adapter
    ssot_base = types.ModuleType("nautobot_ssot.jobs.base")

    class _DataSource:
        """Stand-in for the nautobot-ssot DataSource base."""

    class _DataMapping:
        """Stand-in for the dashboard mapping tuple entry."""

        def __init__(self, *args) -> None:
            self.args = args

    ssot_base.DataSource = _DataSource
    ssot_base.DataMapping = _DataMapping

    common = types.ModuleType("ssot_common")
    common.STATUS_ACTIVE = "Active"
    common.LOCATION_NAME = "homelab"
    common.MANUFACTURER = "Generic"
    common.AdditiveNautobotModel = _Model
    common.ensure_device_type = lambda *_a, **_k: None
    common.ensure_location = lambda *_a, **_k: None
    common.ensure_role = lambda *_a, **_k: None

    for name, module in {
        "nautobot": nautobot,
        "nautobot.apps": types.ModuleType("nautobot.apps"),
        "nautobot.apps.jobs": apps_jobs,
        "nautobot.dcim": types.ModuleType("nautobot.dcim"),
        "nautobot.dcim.models": dcim,
        "nautobot.extras": types.ModuleType("nautobot.extras"),
        "nautobot.extras.choices": extras_choices,
        "nautobot.extras.models": extras_models,
        "nautobot_ssot": types.ModuleType("nautobot_ssot"),
        "nautobot_ssot.contrib": ssot_contrib,
        "nautobot_ssot.jobs": types.ModuleType("nautobot_ssot.jobs"),
        "nautobot_ssot.jobs.base": ssot_base,
        "django": types.ModuleType("django"),
        "django.contrib": types.ModuleType("django.contrib"),
        "django.contrib.contenttypes": types.ModuleType("django.contrib.contenttypes"),
        "django.contrib.contenttypes.models": contenttypes,
        "diffsync": diffsync,
        "ssot_common": common,
    }.items():
        sys.modules[name] = module


def load_job(store: list[Record] | None = None):
    """Install stubs, import ssot_smart_home fresh, and return the module."""
    _install_stub_modules(store or [])
    sys.modules.pop("ssot_smart_home", None)
    if str(JOBS) not in sys.path:
        sys.path.insert(0, str(JOBS))
    spec = importlib.util.spec_from_file_location(
        "ssot_smart_home", JOBS / "ssot_smart_home.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["ssot_smart_home"] = module
    spec.loader.exec_module(module)
    return module


def _emit(devices: list[Record], payloads: dict):
    """Run the source adapter's load() and return (emitted models, logger)."""
    module = load_job(devices)
    logger = FakeLogger()
    adapter = module.SmartHomeSourceAdapter(
        job=types.SimpleNamespace(logger=logger), payloads=payloads
    )
    adapter.device = module.SmartHomeDeviceModel
    adapter.load()
    return {model.name: model for model in adapter.added}, logger, adapter


def _smart_home_record(**overrides) -> Record:
    """A smart-home-role Device record standing in for an existing row."""
    attrs = {
        "name": "Desk Lamp",
        "role": Record(name="smart-home"),
        "device_type": Record(model="WL-100"),
        "location": Record(name="homelab"),
        "status": Record(name="Active"),
        "custom_field_data": {"ha_device_id": "lamp0001"},
    }
    attrs.update(overrides)
    return Record(**attrs)


class FakeWebSocketConnection:
    """A scripted WebSocket connection replaying Home Assistant messages."""

    def __init__(self, script: list[dict]) -> None:
        self.script = list(script)
        self.sent: list[dict] = []
        self.closed = False

    def send(self, message: str) -> None:
        self.sent.append(json.loads(message))

    def recv(self) -> str:
        return json.dumps(self.script.pop(0))

    def close(self) -> None:
        self.closed = True


def _install_websocket_stub(script: list[dict], connections: list[dict]) -> None:
    """Install a websocket module whose create_connection replays ``script``."""
    connection = FakeWebSocketConnection(script)

    def create_connection(url, timeout=None, sslopt=None):
        connections.append({"url": url, "timeout": timeout, "sslopt": sslopt})
        return connection

    module = types.ModuleType("websocket")
    module.create_connection = create_connection
    sys.modules["websocket"] = module
    return connection
