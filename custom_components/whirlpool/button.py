"""Button platform for the Whirlpool Appliances integration."""

from typing import override

from whirlpool.oven import Cavity as OvenCavity, Oven

from homeassistant.components.button import ButtonEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import WhirlpoolConfigEntry
from .entity import WhirlpoolEntity, WhirlpoolOvenEntity

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: WhirlpoolConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the button platform."""
    appliances_manager = config_entry.runtime_data
    entities: list[ButtonEntity] = [
        WhirlpoolOvenStopButton(oven, cavity)
        for oven in appliances_manager.ovens
        for cavity in (OvenCavity.Upper, OvenCavity.Lower)
        if oven.get_oven_cavity_exists(cavity)
    ]
    entities.extend(
        WhirlpoolOvenKitchenTimerCancelButton(oven) for oven in appliances_manager.ovens
    )
    async_add_entities(entities)


class WhirlpoolOvenStopButton(WhirlpoolOvenEntity, ButtonEntity):
    """Button to stop the current cook in an oven cavity."""

    _appliance: Oven

    def __init__(self, appliance: Oven, cavity: OvenCavity) -> None:
        """Initialize the oven stop button."""
        super().__init__(appliance, cavity, "oven_stop", "-stop")

    @override
    async def async_press(self) -> None:
        """Stop cooking."""
        WhirlpoolOvenStopButton._check_service_request(
            await self._appliance.stop_cook(self.cavity)
        )


class WhirlpoolOvenKitchenTimerCancelButton(WhirlpoolEntity, ButtonEntity):
    """Button to cancel the oven kitchen timer."""

    _appliance: Oven
    _attr_translation_key = "oven_kitchen_timer_cancel"

    def __init__(self, appliance: Oven) -> None:
        """Initialize the kitchen timer cancel button."""
        super().__init__(appliance, unique_id_suffix="-kitchen_timer_cancel")

    @override
    async def async_press(self) -> None:
        """Cancel the kitchen timer."""
        self._check_service_request(
            await self._appliance.get_kitchen_timer().cancel_timer()
        )
