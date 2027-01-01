from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import Entity,EntityCategory
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.core import callback
from . import DOMAIN

class RemoteEntity(Entity):
    _attr_has_entity_name=True
    _attr_should_poll=False
    _attr_entity_category=EntityCategory.DIAGNOSTIC
    def __init__(self,entry,kind):
        self.remote=entry.runtime_data
        uid=entry.unique_id or entry.entry_id
        self._attr_unique_id=uid+"_"+kind
        self._attr_device_info=DeviceInfo(identifiers={(DOMAIN,uid)},name=entry.title,manufacturer="SmarThuis",model="Mac-test" if entry.data["host"].endswith(":18123") else "Remote M3 Slim · JC4827W543C")
    async def async_added_to_hass(self):
        @callback
        def changed():
            self.async_write_ha_state()
        self.async_on_remove(async_dispatcher_connect(self.hass,self.remote.signal,changed))
