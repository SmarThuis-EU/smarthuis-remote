from homeassistant.components.sensor import SensorDeviceClass,SensorEntity
from homeassistant.const import SIGNAL_STRENGTH_DECIBELS_MILLIWATT
from .entity import RemoteEntity

async def async_setup_entry(hass,entry,async_add_entities):
    if not entry.data["host"].endswith(":18123"):
        async_add_entities([Signal(entry,"rssi")])

class Signal(RemoteEntity,SensorEntity):
    _attr_name="Wifi"
    _attr_device_class=SensorDeviceClass.SIGNAL_STRENGTH
    _attr_native_unit_of_measurement=SIGNAL_STRENGTH_DECIBELS_MILLIWATT
    @property
    def available(self):
        return self.remote.online and self.remote.rssi is not None
    @property
    def native_value(self):
        return self.remote.rssi
