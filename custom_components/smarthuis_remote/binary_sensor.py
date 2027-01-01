from homeassistant.components.binary_sensor import BinarySensorDeviceClass,BinarySensorEntity
from .entity import RemoteEntity

async def async_setup_entry(hass,entry,async_add_entities):
    async_add_entities([Connection(entry,"connection")])

class Connection(RemoteEntity,BinarySensorEntity):
    _attr_device_class=BinarySensorDeviceClass.CONNECTIVITY
    _attr_name="Verbinding"
    @property
    def is_on(self):
        return self.remote.online
    @property
    def extra_state_attributes(self):
        return {"kamers":len(self.remote.entry.options.get("rooms",[])),"firmware":self.remote.version}
