"""SSoT Data Source job: Home Assistant smart-home devices.

Source of truth: the live Home Assistant WebSocket API — the device, entity
and area registries plus the current entity states. The connection is
described by a Nautobot ExternalIntegration (its ``remote_url`` is the Home
Assistant base URL) whose SecretsGroup carries the long-lived access token as
a ``token`` Secret with ``HTTP`` access type; the job input is an ObjectVar
selecting that ExternalIntegration, and no URL or token appears anywhere in
this file. Active devices DiffSync into Nautobot Devices with role
``smart-home``.

Active-only rule: a device is skipped — at info level, with the reason — when
it is disabled (``disabled_by`` set), when its ``entry_type`` is ``service``,
or when every one of its registry entities is disabled or reports
``unavailable``/``unknown``. A device with no registry entities has no signal
of activity and is skipped too.

Mapping: Manufacturer = the device's manufacturer (fallback ``Generic``);
DeviceType = its model (fallback ``smart-home-device``); Role =
``smart-home``; Location = the shared ``homelab`` default the other jobs use.
Device name = ``name_by_user`` or ``name``, made unique. The area name,
device id and primary MAC (from ``connections``) ride in the ``ha_area``,
``ha_device_id`` and ``mac_address`` custom fields, ensured here the way
``ssot_common`` ensures other prerequisites.

Additive: like every sibling seed job this job creates and updates and never
deletes — but unlike them it knows which devices it owns (``ha_device_id``).
A tracked device that no longer passes the active rule is flipped to status
``Offline`` in an ORM phase after the sync instead of being left Active or
removed; a device that becomes active again is flipped back by the ordinary
DiffSync status update, which stays managed.

Matching is by ``ha_device_id``, not by name. Home Assistant users rename
devices freely, and these models are identified by name alone (``delete`` is
a no-op), so a name-keyed match would turn every rename into a stranded
duplicate beside the new name. An existing Device therefore also KEEPS its
recorded name, DeviceType and Location — Home Assistant's copies are seeded
only for a device Nautobot does not have yet, the same curated-field rule
``ssot_nodes`` applies to the nodes.

The target adapter loads only role ``smart-home`` Devices, so this job never
diffs (and with delete suppressed, can never delete) Devices owned by the
other seed jobs.

Live-validation notes: the ExternalIntegration field names (``remote_url``,
``secrets_group``, ``verify_ssl``, ``timeout``) and the WebSocket command
types (``config/{device,entity,area}_registry/list``, ``get_states``, the
``auth`` handshake and the ``result`` envelope) are read from Home
Assistant's ``websocket_api`` and ``config`` components and Nautobot 3.x;
``websocket-client`` is installed into the venv by ``nautobot_pip_packages``.
"""
from __future__ import annotations

import json
import ssl

from diffsync import Adapter
from nautobot.apps.jobs import ObjectVar, register_jobs
from nautobot.dcim.models import Device
from nautobot.extras.models import ExternalIntegration
from nautobot_ssot.contrib import NautobotAdapter
from nautobot_ssot.jobs.base import DataMapping, DataSource
from ssot_common import (
    LOCATION_NAME,
    MANUFACTURER,
    STATUS_ACTIVE,
    AdditiveNautobotModel,
    ensure_device_type,
    ensure_location,
    ensure_role,
)

SMART_HOME_ROLE = "smart-home"
DEFAULT_DEVICE_TYPE = "smart-home-device"
# Status a tracked device gets when it no longer passes the active rule.
OFFLINE_STATUS = "Offline"
# The WebSocket API endpoint on every Home Assistant instance.
WEBSOCKET_PATH = "/api/websocket"
# The commands the job sends after auth, in order, with their payload keys.
HA_COMMANDS = (
    ("devices", "config/device_registry/list"),
    ("entities", "config/entity_registry/list"),
    ("areas", "config/area_registry/list"),
    ("states", "get_states"),
)
# Entity states that mean "this entity is not reporting".
DEAD_STATES = ("unavailable", "unknown")
SERVICE_ENTRY_TYPE = "service"
# Custom fields this job owns on Device.
AREA_FIELD = "ha_area"
DEVICE_ID_FIELD = "ha_device_id"
MAC_FIELD = "mac_address"
CUSTOM_FIELDS = {
    DEVICE_ID_FIELD: "Home Assistant Device ID",
    AREA_FIELD: "Home Assistant Area",
    MAC_FIELD: "Primary MAC Address",
}
# Suffix length when a display name has to be made unique.
NAME_SUFFIX_LENGTH = 8


def ensure_smart_home_fields():
    """Idempotently ensure the smart-home Device custom fields exist.

    Mirrors how ``ssot_common`` and ``ensure_vmid_field`` ensure scaffolding
    via the ORM before any row is written, keyed by ``key`` so re-running
    never duplicates. Text-typed: area names, Home Assistant ids and MAC
    addresses are read back as strings.
    """
    from django.contrib.contenttypes.models import ContentType
    from nautobot.extras.models import CustomField

    fields = {}
    for key, label in CUSTOM_FIELDS.items():
        field, _ = CustomField.objects.get_or_create(
            key=key, defaults={"label": label, "type": "text"}
        )
        field.content_types.add(ContentType.objects.get_for_model(Device))
        fields[key] = field
    return fields


def _ha_websocket_url(remote_url: str) -> str:
    """Return the instance's WebSocket endpoint from its base URL.

    https speaks wss and http speaks ws, and the WebSocket API always lives
    at ``/api/websocket``. The URL comes from the ExternalIntegration — no
    instance address is written here.
    """
    base = str(remote_url).strip().rstrip("/")
    if "://" in base:
        scheme, rest = base.split("://", 1)
    else:
        scheme, rest = "https", base
    websocket_scheme = "wss" if scheme == "https" else "ws"
    return websocket_scheme + "://" + rest + WEBSOCKET_PATH


def _ha_command(connection, msg_id: int, command: str):
    """Send one command and return its result, skipping interleaved events.

    Home Assistant pushes ``event`` messages between results; only the
    envelope whose id matches the request carries the answer.
    """
    connection.send(json.dumps({"id": msg_id, "type": command}))
    while True:
        message = json.loads(connection.recv())
        if message.get("id") != msg_id or message.get("type") != "result":
            continue
        if not message.get("success"):
            raise ValueError(f"Home Assistant command {command!r} failed: {message.get('error')}")
        return message.get("result")


def fetch_ha_payloads(remote_url, token, timeout=30, verify_ssl=True):
    """Connect to Home Assistant and return the registry and state payloads.

    Authenticates with the long-lived access token per the WebSocket API
    handshake (the token is never logged and never leaves this function),
    then runs the registry/state list commands. Returns a dict with
    ``devices``, ``entities``, ``areas`` and ``states`` lists.
    """
    try:
        import websocket  # the websocket-client distribution
    except ImportError as exc:
        raise ImportError(
            "websocket-client is required for the Home Assistant sync; it is "
            "installed into the Nautobot venv by nautobot_pip_packages."
        ) from exc

    connection = websocket.create_connection(
        _ha_websocket_url(remote_url),
        timeout=timeout,
        sslopt={"cert_reqs": ssl.CERT_NONE} if not verify_ssl else None,
    )
    try:
        hello = json.loads(connection.recv())
        if hello.get("type") != "auth_required":
            raise ValueError(
                "Home Assistant WebSocket handshake did not start: got "
                f"{hello.get('type')!r}, expected 'auth_required'"
            )
        connection.send(json.dumps({"type": "auth", "access_token": token}))
        verdict = json.loads(connection.recv())
        if verdict.get("type") != "auth_ok":
            raise ValueError(
                f"Home Assistant rejected the access token ({verdict.get('type')!r}); "
                "check the token Secret in the ExternalIntegration's SecretsGroup"
            )
        payloads = {}
        for msg_id, (key, command) in enumerate(HA_COMMANDS, start=1):
            payloads[key] = _ha_command(connection, msg_id, command) or []
        return payloads
    finally:
        connection.close()


def _manufacturer(device: dict) -> str:
    """The device's manufacturer, falling back to the shared ``Generic``."""
    return str(device.get("manufacturer") or "").strip() or MANUFACTURER


def _display_name(device: dict) -> str:
    """The user-facing name Home Assistant shows, or empty when neither set."""
    return str(device.get("name_by_user") or device.get("name") or "").strip()


def _primary_mac(connections) -> str:
    """The first ``mac`` connection address, lowercased; empty when absent."""
    for entry in connections or []:
        if len(entry) > 1 and str(entry[0]).lower() == "mac":
            return str(entry[1]).strip().lower()
    return ""


def _entity_is_live(entity: dict, states_by_id: dict) -> bool:
    """A registry entity is live when enabled and actually reporting."""
    if entity.get("disabled_by"):
        return False
    state = states_by_id.get(entity.get("entity_id"))
    return state is not None and str(state.get("state")) not in DEAD_STATES


def _skip_reason(device: dict, entities_by_device: dict, states_by_id: dict):
    """Why this device is not synced, or None when it passes the active rule."""
    if device.get("disabled_by"):
        return f"disabled_by is set ({device['disabled_by']})"
    if device.get("entry_type") == SERVICE_ENTRY_TYPE:
        return "entry_type is 'service'"
    entities = entities_by_device.get(str(device.get("id") or ""), [])
    if not entities:
        return "no entities in the entity registry"
    if not any(_entity_is_live(entity, states_by_id) for entity in entities):
        return (
            f"all {len(entities)} of its entities are disabled or report "
            "unavailable/unknown"
        )
    return None


def _unique_name(label: str, device_id: str, used_names: set) -> str:
    """Return a display name no synced Device already uses.

    ``name_by_user`` or ``name``; when Home Assistant recorded neither, the
    device id stands in so an unnamed device still lands in the inventory.
    A collision — two Home Assistant devices with the same label, or a name
    a Device of ANOTHER role already holds, which Nautobot would reject — is
    resolved deterministically with the device id as suffix.
    """
    base = label or f"ha-device-{device_id[:NAME_SUFFIX_LENGTH]}"
    candidate = base
    while candidate in used_names or Device.objects.filter(name=candidate).exists():
        candidate = f"{base} ({device_id[:NAME_SUFFIX_LENGTH]})"
    return candidate


class SmartHomeDeviceModel(AdditiveNautobotModel):
    """DiffSync model mirroring a Nautobot Device for a smart-home device.

    Scoped to smart-home-role devices so the target adapter only ever loads
    (and thus only ever updates) the devices this job owns — the other seed
    jobs own the rest. The Home Assistant specifics (area, device id, MAC)
    are NOT DiffSync attributes; they are stamped in the job's ORM phase,
    like the guest ``vmid`` field is in ``ssot_virtualization``.
    """

    @classmethod
    def get_queryset(cls):
        """Load only smart-home-role devices into the target adapter."""
        return Device.objects.filter(role__name=SMART_HOME_ROLE)

    _model = Device
    _modelname = "device"
    _identifiers = ("name",)
    _attributes = ("role__name", "device_type__model", "location__name", "status__name")

    name: str
    role__name: str
    device_type__model: str
    location__name: str
    status__name: str


class SmartHomeNautobotAdapter(NautobotAdapter):
    """Target adapter: loads existing smart-home Devices from the Nautobot ORM.

    Scoping lives on ``SmartHomeDeviceModel.get_queryset`` (smart-home role
    only), so this adapter only diffs devices this job owns.
    """

    top_level = ("device",)
    device = SmartHomeDeviceModel


class SmartHomeSourceAdapter(Adapter):
    """Source adapter: builds Device models from the Home Assistant payloads."""

    top_level = ("device",)
    device = SmartHomeDeviceModel

    def __init__(self, *args, job=None, payloads=None, **kwargs):
        """Store the owning Job and the fetched payloads."""
        super().__init__(*args, **kwargs)
        self.job = job
        self.payloads = payloads or {}
        self.active_device_ids: set = set()

    def load(self) -> None:
        """Populate Device models from the Home Assistant payloads (active only).

        Existing Devices are matched by ``ha_device_id`` and keep their
        recorded name, DeviceType and Location — see the module docstring for
        why a name-keyed match cannot work here. Only a device Nautobot does
        not have yet gets the Home Assistant model and the default location.
        Status stays managed: a device that passes the active rule is
        expected to be Active, and that is an assertion this job is entitled
        to make (an inactive one is flipped to Offline by the ORM phase, not
        silently carried as Active).
        """
        ensure_location()
        ensure_role(SMART_HOME_ROLE, Device)
        ensure_smart_home_fields()
        devices = self.payloads.get("devices") or []
        entities = self.payloads.get("entities") or []
        areas = self.payloads.get("areas") or []
        states = self.payloads.get("states") or []

        entities_by_device: dict = {}
        for entity in entities:
            device_id = str(entity.get("device_id") or "")
            if device_id:
                entities_by_device.setdefault(device_id, []).append(entity)
        states_by_id = {
            str(state.get("entity_id")): state
            for state in states
            if state.get("entity_id")
        }
        area_names = {
            str(area.get("area_id")): str(area.get("name") or "")
            for area in areas
            if area.get("area_id")
        }
        self.area_names = area_names

        curated = {}
        for existing in Device.objects.filter(role__name=SMART_HOME_ROLE).select_related(
            "device_type", "location"
        ):
            device_id = existing.custom_field_data.get(DEVICE_ID_FIELD)
            if device_id:
                curated[str(device_id)] = existing

        active_devices = []
        for device in devices:
            device_id = str(device.get("id") or "")
            if not device_id:
                self.job.logger.info(
                    "Skipping a Home Assistant device with no id: %s", device
                )
                continue
            reason = _skip_reason(device, entities_by_device, states_by_id)
            if reason:
                self.job.logger.info(
                    "Skipping Home Assistant device %r: %s",
                    _display_name(device) or device_id,
                    reason,
                )
                continue
            self.active_device_ids.add(device_id)
            active_devices.append((device, device_id))

        # Reserve the existing Devices' recorded names BEFORE any new device
        # picks, so load order can never hand a recorded name away: the
        # matched Device is emitted under that name regardless of the order
        # its Home Assistant entry happens to arrive in.
        used_names = {
            curated[device_id].name
            for _device, device_id in active_devices
            if device_id in curated
        }

        for device, device_id in active_devices:
            existing = curated.get(device_id)
            if existing is not None:
                # Already reserved by the pre-seed above.
                name = existing.name
                model = getattr(existing.device_type, "model", None)
                location_name = getattr(existing.location, "name", None)
                derived = _display_name(device)
                if derived and derived != name:
                    self.job.logger.info(
                        "Home Assistant now calls %r %r; keeping the recorded "
                        "name (this job never renames)",
                        name,
                        derived,
                    )
                if model is None:
                    model = str(device.get("model") or "").strip() or DEFAULT_DEVICE_TYPE
                    ensure_device_type(model, _manufacturer(device))
                if location_name is None:
                    location_name = LOCATION_NAME
            else:
                name = _unique_name(_display_name(device), device_id, used_names)
                # Reserve it even though no Device exists yet: a later entry
                # in the same run must not take this name too.
                used_names.add(name)
                model = str(device.get("model") or "").strip() or DEFAULT_DEVICE_TYPE
                location_name = LOCATION_NAME
                ensure_device_type(model, _manufacturer(device))
            self.add(
                self.device(
                    name=name,
                    role__name=SMART_HOME_ROLE,
                    device_type__model=model,
                    location__name=location_name,
                    status__name=STATUS_ACTIVE,
                )
            )


class SyncSmartHomeDevices(DataSource):
    """Sync active Home Assistant devices into Nautobot Devices."""

    external_integration = ObjectVar(
        model=ExternalIntegration,
        queryset=ExternalIntegration.objects.all(),
        display_field="display",
        required=True,
        label="Home Assistant Instance",
        description=(
            "ExternalIntegration whose remote_url is the Home Assistant base "
            "URL and whose SecretsGroup carries the access token (token "
            "Secret, HTTP access type)."
        ),
    )

    class Meta:
        """Job metadata."""

        name = "SSoT: Smart Home (Home Assistant devices)"
        data_source = "Home Assistant"
        data_target = "Nautobot"
        description = "DiffSync active Home Assistant devices into Nautobot Devices."
        has_sensitive_variables = False

    @classmethod
    def config_information(cls):
        """Dictionary describing the configuration of this DataSource."""
        return {"Instances": "Found in Extensibility -> External Integrations menu."}

    @classmethod
    def data_mappings(cls):
        """List describing the data mappings involved in this DataSource."""
        return (
            DataMapping("Manufacturer", "", "Manufacturer", "dcim.manufacturer"),
            DataMapping("Device model", "", "DeviceType", "dcim.device_type"),
            DataMapping("Area", "", "Custom field", "extras.custom_field.ha_area"),
            DataMapping("Device", "", "Device", "dcim.device"),
        )

    def run(self, external_integration, *args, **kwargs):
        """Bind the selected ExternalIntegration, sync, then run the ORM phase."""
        self.external_integration = external_integration
        super().run(*args, **kwargs)
        self._stamp_custom_fields_and_flip_offline()

    def load_source_adapter(self) -> None:
        """Connect to Home Assistant, then load the source adapter."""
        integration = self.external_integration
        secrets_group = integration.secrets_group
        if secrets_group is None:
            raise ValueError(
                f"The ExternalIntegration {integration.name!r} has no "
                "SecretsGroup. Attach one that carries the Home Assistant "
                "access token as a token Secret."
            )
        from nautobot.extras.choices import (
            SecretsGroupAccessTypeChoices,
            SecretsGroupSecretTypeChoices,
        )

        token = secrets_group.get_secret_value(
            access_type=SecretsGroupAccessTypeChoices.TYPE_HTTP,
            secret_type=SecretsGroupSecretTypeChoices.TYPE_TOKEN,
        )
        payloads = fetch_ha_payloads(
            remote_url=integration.remote_url,
            token=token,
            timeout=integration.timeout if integration.timeout else 30,
            verify_ssl=bool(integration.verify_ssl),
        )
        self.source_adapter = SmartHomeSourceAdapter(job=self, payloads=payloads)
        self.source_adapter.load()
        self._active_ha_device_ids = set(self.source_adapter.active_device_ids)

    def load_target_adapter(self) -> None:
        """Load the Nautobot target adapter (smart-home-role Devices only)."""
        self.target_adapter = SmartHomeNautobotAdapter(job=self)
        self.target_adapter.load()

    def _stamp_custom_fields_and_flip_offline(self) -> None:
        """Stamp the Home Assistant custom fields; flip untracked devices Offline.

        ORM (not DiffSync), like the sibling jobs' primary-IP phases: the
        custom fields are the generic path this job keeps out of its DiffSync
        models, and the Offline flip is the one change DiffSync cannot
        express at all — delete is suppressed, so a device that dropped out
        of the active set arrives as an unmatched target that DiffSync must
        leave alone, not a diff to apply. Flipping instead of deleting keeps
        the ``ha_device_id`` mapping intact for the day the device returns.

        A smart-home Device with no ``ha_device_id`` was created by hand or
        by another job; it is not this job's to touch.
        """
        if getattr(self, "dryrun", False):
            self.logger.info(
                "Dry run: custom-field stamps and Offline flips are not applied."
            )
            return
        from django.contrib.contenttypes.models import ContentType
        from nautobot.extras.models import Status

        devices = self.source_adapter.payloads.get("devices") or []
        area_names = getattr(self.source_adapter, "area_names", {})
        # Per device: the area NAME comes from the device's area_id key into
        # the area registry, not from the device id itself.
        areas_by_device: dict = {}
        macs: dict = {}
        for device in devices:
            device_id = str(device.get("id") or "")
            areas_by_device[device_id] = area_names.get(
                str(device.get("area_id") or ""), ""
            )
            macs[device_id] = _primary_mac(device.get("connections"))
        active_ids = getattr(self, "_active_ha_device_ids", set())

        offline_status, _ = Status.objects.get_or_create(
            name=OFFLINE_STATUS, defaults={"color": "808080"}
        )
        offline_status.content_types.add(ContentType.objects.get_for_model(Device))

        for device in Device.objects.filter(role__name=SMART_HOME_ROLE):
            device_id = str(device.custom_field_data.get(DEVICE_ID_FIELD) or "")
            if not device_id:
                continue
            if device_id not in active_ids:
                if device.status.name != OFFLINE_STATUS:
                    self.logger.info(
                        "Flipping Device %r to Offline: it is no longer active "
                        "in Home Assistant (it stays mapped via %s=%s)",
                        device.name,
                        DEVICE_ID_FIELD,
                        device_id,
                    )
                    device.status = offline_status
                    device.validated_save()
                continue
            desired = {
                DEVICE_ID_FIELD: device_id,
                AREA_FIELD: areas_by_device.get(device_id, ""),
                MAC_FIELD: macs.get(device_id, ""),
            }
            changed = {
                key: value
                for key, value in desired.items()
                if device.custom_field_data.get(key) != value
            }
            if changed:
                device.custom_field_data.update(changed)
                device.validated_save()


register_jobs(SyncSmartHomeDevices)
