"""Switch platform for the Whirlpool Appliances integration."""

from typing import override

from whirlpool.oven import Oven

from homeassistant.components.switch import SwitchEntity
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import WhirlpoolConfigEntry
from .entity import WhirlpoolEntity

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: WhirlpoolConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the switch platform."""
    appliances_manager = config_entry.runtime_data
    entities: list[SwitchEntity] = []
    for oven in appliances_manager.ovens:
        entities.append(WhirlpoolOvenControlLockSwitch(oven))
        entities.append(WhirlpoolOvenSabbathSwitch(oven))
    async_add_entities(entities)


class WhirlpoolOvenControlLockSwitch(WhirlpoolEntity, SwitchEntity):
    """Switch for oven control lock (child lock)."""

    _appliance: Oven
    _attr_entity_category = EntityCategory.CONFIG
    _attr_translation_key = "oven_control_lock"

    def __init__(self, appliance: Oven) -> None:
        """Initialize the oven control lock switch."""
        super().__init__(appliance, unique_id_suffix="-control_lock")

    @property
    @override
    def is_on(self) -> bool | None:
        """Return true if control lock is enabled."""
        return self._appliance.get_control_locked()

    @override
    async def async_turn_on(self, **kwargs: object) -> None:
        """Enable control lock."""
        self._check_service_request(await self._appliance.set_control_locked(True))

    @override
    async def async_turn_off(self, **kwargs: object) -> None:
        """Disable control lock."""
        self._check_service_request(await self._appliance.set_control_locked(False))


class WhirlpoolOvenSabbathSwitch(WhirlpoolEntity, SwitchEntity):
    """Switch for oven Sabbath mode."""

    _appliance: Oven
    _attr_entity_category = EntityCategory.CONFIG
    _attr_translation_key = "oven_sabbath_mode"

    def __init__(self, appliance: Oven) -> None:
        """Initialize the oven Sabbath mode switch."""
        super().__init__(appliance, unique_id_suffix="-sabbath_mode")

    @property
    @override
    def is_on(self) -> bool | None:
        """Return true if Sabbath mode is enabled."""
        return self._appliance.get_sabbath_mode()

    @override
    async def async_turn_on(self, **kwargs: object) -> None:
        """Enable Sabbath mode."""
        self._check_service_request(await self._appliance.set_sabbath_mode(True))

    @override
    async def async_turn_off(self, **kwargs: object) -> None:
        """Disable Sabbath mode."""
        self._check_service_request(await self._appliance.set_sabbath_mode(False))
