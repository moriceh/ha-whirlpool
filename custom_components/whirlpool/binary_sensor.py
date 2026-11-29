"""Binary sensors for the Whirlpool Appliances integration."""

from collections.abc import Callable
from dataclasses import dataclass
from datetime import timedelta
from typing import override

from whirlpool.dryer import Dryer
from whirlpool.oven import Cavity as OvenCavity, Oven
from whirlpool.washer import Washer

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import WhirlpoolConfigEntry
from .entity import WhirlpoolEntity, WhirlpoolOvenEntity

PARALLEL_UPDATES = 1
SCAN_INTERVAL = timedelta(minutes=5)


@dataclass(frozen=True, kw_only=True)
class WhirlpoolBinarySensorEntityDescription(BinarySensorEntityDescription):
    """Describes a Whirlpool binary sensor entity."""

    value_fn: Callable[[Washer | Dryer], bool | None]


WASHER_DRYER_SENSORS: list[WhirlpoolBinarySensorEntityDescription] = [
    WhirlpoolBinarySensorEntityDescription(
        key="door",
        device_class=BinarySensorDeviceClass.DOOR,
        value_fn=lambda appliance: appliance.get_door_open(),
    )
]


@dataclass(frozen=True, kw_only=True)
class WhirlpoolOvenBinarySensorEntityDescription(BinarySensorEntityDescription):
    """Describes a Whirlpool oven binary sensor entity."""

    value_fn: Callable[[Oven, OvenCavity], bool | None]


OVEN_CAVITY_BINARY_SENSORS: tuple[WhirlpoolOvenBinarySensorEntityDescription, ...] = (
    WhirlpoolOvenBinarySensorEntityDescription(
        key="oven_door",
        translation_key="oven_door",
        device_class=BinarySensorDeviceClass.DOOR,
        value_fn=lambda oven, cavity: oven.get_door_opened(cavity),
    ),
    WhirlpoolOvenBinarySensorEntityDescription(
        key="oven_door_locked",
        translation_key="oven_door_locked",
        device_class=BinarySensorDeviceClass.LOCK,
        value_fn=lambda oven, cavity: (
            (not locked) if (locked := oven.get_door_locked(cavity)) is not None else None
        ),
    ),
    WhirlpoolOvenBinarySensorEntityDescription(
        key="oven_meat_probe",
        translation_key="oven_meat_probe",
        device_class=BinarySensorDeviceClass.PLUG,
        value_fn=lambda oven, cavity: oven.get_meat_probe_status(cavity),
    ),
    WhirlpoolOvenBinarySensorEntityDescription(
        key="oven_clean_status",
        translation_key="oven_clean_status",
        device_class=BinarySensorDeviceClass.RUNNING,
        value_fn=lambda oven, cavity: oven.get_clean_oven_status(cavity),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: WhirlpoolConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Config flow entry for Whirlpool binary sensors."""
    appliances_manager = config_entry.runtime_data

    washer_binary_sensors = [
        WhirlpoolBinarySensor(washer, description)
        for washer in appliances_manager.washers
        for description in WASHER_DRYER_SENSORS
    ]

    dryer_binary_sensors = [
        WhirlpoolBinarySensor(dryer, description)
        for dryer in appliances_manager.dryers
        for description in WASHER_DRYER_SENSORS
    ]

    oven_binary_sensors = [
        WhirlpoolOvenBinarySensor(oven, cavity, description)
        for oven in appliances_manager.ovens
        for cavity in (OvenCavity.Upper, OvenCavity.Lower)
        if oven.get_oven_cavity_exists(cavity)
        for description in OVEN_CAVITY_BINARY_SENSORS
    ]

    async_add_entities(
        [*washer_binary_sensors, *dryer_binary_sensors, *oven_binary_sensors]
    )


class WhirlpoolBinarySensor(WhirlpoolEntity, BinarySensorEntity):
    """A class for the Whirlpool binary sensors."""

    _appliance: Washer | Dryer

    def __init__(
        self,
        appliance: Washer | Dryer,
        description: WhirlpoolBinarySensorEntityDescription,
    ) -> None:
        """Initialize the washer sensor."""
        super().__init__(appliance, unique_id_suffix=f"-{description.key}")
        self.entity_description: WhirlpoolBinarySensorEntityDescription = description

    @property
    @override
    def is_on(self) -> bool | None:
        """Return true if the binary sensor is on."""
        return self.entity_description.value_fn(self._appliance)


class WhirlpoolOvenBinarySensor(WhirlpoolOvenEntity, BinarySensorEntity):
    """A class for Whirlpool oven binary sensors."""

    def __init__(
        self,
        oven: Oven,
        cavity: OvenCavity,
        description: WhirlpoolOvenBinarySensorEntityDescription,
    ) -> None:
        """Initialize the oven binary sensor."""
        super().__init__(
            oven, cavity, description.translation_key, f"-{description.key}"
        )
        self.entity_description: WhirlpoolOvenBinarySensorEntityDescription = (
            description
        )

    @property
    @override
    def is_on(self) -> bool | None:
        """Return true if the binary sensor is on."""
        return self.entity_description.value_fn(self._appliance, self.cavity)
