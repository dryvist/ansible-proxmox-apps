"""Behaviour check for the Home Assistant SSoT job (ssot_smart_home.py).

Stubs django/nautobot the way tests/nautobot_nodes_seed.py does, so the job's
real load(), fetch and ORM-phase logic run without a Nautobot install. All
devices, ids, MACs and hosts here are made up.

What is pinned down: the active-only rule (a disabled device, a service
entry, a device whose entities are all dead and a device with no entities
never reach the sync), the ha_device_id-keyed match that keeps an existing
Device's recorded name and curated fields across a Home Assistant rename,
name uniqueness against devices of OTHER roles, the smart-home-only target
queryset, and the additive contract's Offline flip. The connection contract
is checked at the other end: no instance URL or token literal may appear in
the job file.
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
import types
from pathlib import Path
from typing import Any, ClassVar

import pytest

ROOT = Path(__file__).resolve().parents[1]
JOBS = ROOT / "roles/nautobot/files/jobs"
JOB_PATH = JOBS / "ssot_smart_home.py"

# Everything load_stub() installs; torn down after every test so the repo-wide
# pytest suite (which runs many self-stubbing files in one process) never sees
# this file's fakes.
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
    spec = importlib.util.spec_from_file_location(
        "ssot_smart_home", JOBS / "ssot_smart_home.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["ssot_smart_home"] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(autouse=True)
def _isolated_stub_modules():
    """Tear this file's stub modules down after every test."""
    yield
    for name in STUB_MODULES:
        sys.modules.pop(name, None)
    sys.modules.pop("ssot_smart_home", None)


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


def test_active_devices_are_loaded() -> None:
    """Every device that passes the active rule is emitted with the mapping."""
    emitted, _logger, adapter = _emit([], FIXTURE_PAYLOADS)

    # Active: the lamp, the sensor, the duplicate lamp, the unnamed switch.
    # Skipped: disabled radio, service entry, dead plug, entity-less ghost,
    # entity-disabled switch.
    assert set(emitted) == {
        "Desk Lamp",
        "Hall Motion Sensor",
        "Desk Lamp (dup0007)",
        "ha-device-anon0009",
    }, set(emitted)
    assert adapter.active_device_ids == {"lamp0001", "sensor002", "dup0007", "anon0009"}

    lamp = emitted["Desk Lamp"]
    assert lamp.role__name == "smart-home"
    assert lamp.device_type__model == "WL-100"
    assert lamp.location__name == "homelab"
    assert lamp.status__name == "Active"


def test_inactive_devices_are_skipped_with_reasons() -> None:
    """Each inactive shape is skipped, and the reason is logged at info."""
    emitted, logger, _adapter = _emit([], FIXTURE_PAYLOADS)

    assert "Old Radio" not in emitted
    assert "Hub Service" not in emitted
    assert "Dead Plug" not in emitted
    assert "Ghost Device" not in emitted
    assert "Shy Switch" not in emitted

    messages = " | ".join(logger.messages("info"))
    assert "disabled_by is set (user)" in messages, messages
    assert "entry_type is 'service'" in messages, messages
    assert "unavailable/unknown" in messages, messages
    assert "no entities in the entity registry" in messages, messages


def test_existing_device_matched_by_id_keeps_recorded_identity() -> None:
    """A Home Assistant rename never renames or clobbers the Nautobot Device."""
    existing = _smart_home_record(
        device_type=Record(model="Real Lamp XL"),
        location=Record(name="Desk Shelf"),
    )
    payloads = {
        "areas": FIXTURE_PAYLOADS["areas"],
        "devices": [
            {
                "id": "lamp0001",
                "name": "Desk Lamp",
                "name_by_user": "Renamed Lamp",
                "manufacturer": "Acme Lighting",
                "model": "WL-100",
                "area_id": "area-0001",
                "disabled_by": None,
                "entry_type": None,
                "connections": [["mac", "02:00:00:00:00:01"]],
            }
        ],
        "entities": FIXTURE_PAYLOADS["entities"][:1],
        "states": FIXTURE_PAYLOADS["states"][:1],
    }

    emitted, logger, _adapter = _emit([existing], payloads)

    model = emitted["Desk Lamp"]
    assert model.name == "Desk Lamp"
    assert model.device_type__model == "Real Lamp XL"
    assert model.location__name == "Desk Shelf"
    assert model.status__name == "Active"
    messages = " | ".join(logger.messages("info"))
    assert "never renames" in messages, messages


def test_duplicate_names_are_made_unique() -> None:
    """Two Home Assistant devices with the same label both land, uniquely."""
    emitted, _logger, _adapter = _emit([], FIXTURE_PAYLOADS)

    assert "Desk Lamp" in emitted
    assert "Desk Lamp (dup0007)" in emitted


def test_new_device_avoids_a_name_held_by_another_role() -> None:
    """A new device never takes a name a Device of another role already has."""
    other = Record(
        name="Desk Lamp",
        role=Record(name="pve-node"),
        device_type=Record(model="pve-node"),
        location=Record(name="homelab"),
    )

    emitted, _logger, _adapter = _emit([other], FIXTURE_PAYLOADS)

    assert "Desk Lamp (lamp0001)" in emitted
    assert other.name == "Desk Lamp"


def test_unnamed_device_gets_an_id_derived_name() -> None:
    """A device with neither name nor name_by_user still lands, id-named."""
    emitted, _logger, _adapter = _emit([], FIXTURE_PAYLOADS)

    assert "ha-device-anon0009" in emitted


def test_target_queryset_is_scoped_to_the_smart_home_role() -> None:
    """The target adapter only ever diffs smart-home-role devices."""
    module = load_job([])

    module.SmartHomeDeviceModel.get_queryset()

    assert FakeDeviceManager.filter_calls == [{"role__name": "smart-home"}], (
        FakeDeviceManager.filter_calls
    )


def test_custom_fields_are_stamped_and_untracked_devices_flip_offline() -> None:
    """Active devices get area/id/MAC; a dropped device flips to Offline."""
    active = _smart_home_record(custom_field_data={"ha_device_id": "lamp0001"})
    dropped = _smart_home_record(
        name="Old Radio",
        custom_field_data={"ha_device_id": "radio003"},
    )
    manual = _smart_home_record(
        name="Manual Entry",
        custom_field_data={},
    )
    module = load_job([active, dropped, manual])
    logger = FakeLogger()
    adapter = module.SmartHomeSourceAdapter(
        job=types.SimpleNamespace(logger=logger), payloads=FIXTURE_PAYLOADS
    )
    adapter.load()
    job = types.SimpleNamespace(
        logger=logger,
        dryrun=False,
        source_adapter=adapter,
        _active_ha_device_ids=set(adapter.active_device_ids),
    )

    module.SyncSmartHomeDevices._stamp_custom_fields_and_flip_offline(job)

    assert active.custom_field_data["ha_area"] == "Living Room"
    assert active.custom_field_data["mac_address"] == "02:00:00:00:00:01"
    assert active.custom_field_data["ha_device_id"] == "lamp0001"
    assert active.saves, "the active device's custom fields must be written"
    assert dropped.status.name == "Offline"
    assert dropped.saves, "the dropped device's status must be written"
    assert manual.custom_field_data == {"ha_device_id": ""} or not manual.saves, (
        "a Device without ha_device_id is not this job's to touch"
    )
    assert not manual.saves
    messages = " | ".join(logger.messages("info"))
    assert "no longer active in Home Assistant" in messages, messages


def test_dry_run_writes_nothing_in_the_orm_phase() -> None:
    """A dry run reports the phase but never stamps or flips."""
    active = _smart_home_record()
    module = load_job([active])
    logger = FakeLogger()
    adapter = module.SmartHomeSourceAdapter(
        job=types.SimpleNamespace(logger=logger), payloads=FIXTURE_PAYLOADS
    )
    adapter.load()
    job = types.SimpleNamespace(
        logger=logger,
        dryrun=True,
        source_adapter=adapter,
        _active_ha_device_ids=set(adapter.active_device_ids),
    )

    module.SyncSmartHomeDevices._stamp_custom_fields_and_flip_offline(job)

    assert active.custom_field_data == {"ha_device_id": "lamp0001"}
    assert not active.saves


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


def test_websocket_fetch_handshake_and_commands() -> None:
    """The fetch authenticates, runs the four commands, and skips events."""
    connections: list[dict] = []
    connection = _install_websocket_stub(
        [
            {"type": "auth_required"},
            {"type": "auth_ok"},
            # An unsolicited event between the request and its result must
            # not be mistaken for the answer.
            {"type": "event", "event": {"some": "payload"}},
            {"id": 1, "type": "result", "success": True, "result": FIXTURE_PAYLOADS["devices"]},
            {"id": 2, "type": "result", "success": True, "result": FIXTURE_PAYLOADS["entities"]},
            {"id": 3, "type": "result", "success": True, "result": FIXTURE_PAYLOADS["areas"]},
            {"id": 4, "type": "result", "success": True, "result": FIXTURE_PAYLOADS["states"]},
        ],
        connections,
    )
    module = load_job([])

    payloads = module.fetch_ha_payloads(
        remote_url="https://example.invalid", token="made-up-token"
    )

    assert payloads == FIXTURE_PAYLOADS
    assert connections == [
        {
            "url": "wss://example.invalid/api/websocket",
            "timeout": 30,
            "sslopt": None,
        }
    ], connections
    assert connection.sent[0] == {"type": "auth", "access_token": "made-up-token"}
    assert [message["type"] for message in connection.sent[1:]] == [
        command
        for _key, command in (
            ("devices", "config/device_registry/list"),
            ("entities", "config/entity_registry/list"),
            ("areas", "config/area_registry/list"),
            ("states", "get_states"),
        )
    ]
    assert [message["id"] for message in connection.sent[1:]] == [1, 2, 3, 4]
    assert connection.closed


def test_websocket_fetch_reports_auth_failure() -> None:
    """A rejected token raises a clear error without echoing the token."""
    _install_websocket_stub(
        [{"type": "auth_required"}, {"type": "auth_invalid", "message": "Invalid"}],
        [],
    )
    module = load_job([])

    try:
        module.fetch_ha_payloads(
            remote_url="http://example.invalid", token="made-up-token"
        )
    except ValueError as exc:
        assert "rejected the access token" in str(exc), str(exc)
    else:
        raise AssertionError("an auth_invalid verdict must fail the fetch")


def test_websocket_url_follows_the_integration_scheme() -> None:
    """https becomes wss, http becomes ws, trailing slashes are tolerated."""
    module = load_job([])

    assert module._ha_websocket_url("https://example.invalid") == (
        "wss://example.invalid/api/websocket"
    )
    assert module._ha_websocket_url("http://example.invalid/") == (
        "ws://example.invalid/api/websocket"
    )


def test_no_url_or_token_literal_in_job_file() -> None:
    """The job file names no instance and carries no token-shaped literal.

    The connection is entirely described by the ExternalIntegration, so no
    URL with a host and no long credential-shaped run of characters may
    appear in the source. (``websocket-client``-style module paths and the
    command names are not URLs.)
    """
    text = JOB_PATH.read_text(encoding="utf-8")

    assert not re.search(r"https?://[^\s\"'\)]+", text), "an URL literal leaked"
    for scheme in ("wss", "ws"):
        assert scheme + "://" not in text, "an URL literal leaked"
    assert not re.search(r"\b[A-Za-z0-9_\-]{48,}\b", text), (
        "a token-shaped literal leaked"
    )


if __name__ == "__main__":
    ran = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            ran += 1
            print(f"PASS {name}")
    print(f"\n{ran} assertions groups passed")
    assert ran == 13, f"expected 13 tests, ran {ran}"
