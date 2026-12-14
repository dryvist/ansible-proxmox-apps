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

import re

import pytest

from nautobot_smart_home_seed_support import (
    FakeDeviceManager,
    FakeLogger,
    FIXTURE_PAYLOADS,
    JOB_PATH,
    Record,
    STUB_MODULES,
    _install_websocket_stub,
    _smart_home_record,
    _emit,
    load_job,
)

import sys


@pytest.fixture(autouse=True)
def _isolated_stub_modules():
    """Tear this file's stub modules down after every test."""
    yield
    for name in STUB_MODULES:
        sys.modules.pop(name, None)
    sys.modules.pop("ssot_smart_home", None)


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
