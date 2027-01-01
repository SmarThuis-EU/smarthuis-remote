from homeassistant.components.update import UpdateDeviceClass,UpdateEntity,UpdateEntityFeature
from homeassistant.const import EntityCategory
from awesomeversion import AwesomeVersion,AwesomeVersionException
from .entity import RemoteEntity
from . import VERSION

async def async_setup_entry(hass,entry,async_add_entities):
    if not entry.data["host"].endswith(":18123"):
        async_add_entities([Firmware(entry,"firmware")])

class Firmware(RemoteEntity,UpdateEntity):
    _attr_entity_category=EntityCategory.CONFIG
    _attr_name="Firmware"
    _attr_device_class=UpdateDeviceClass.FIRMWARE
    _attr_supported_features=UpdateEntityFeature.INSTALL
    _attr_release_summary="Laat de voeding aangesloten. Tik op de remote op Menu → Update toestaan en kies daarna binnen vijf minuten Installeren."
    @property
    def available(self):
        return self.remote.online and bool(self.remote.version)
    @property
    def installed_version(self):
        return self.remote.version
    @property
    def latest_version(self):
        try:
            if self.remote.version and AwesomeVersion(self.remote.version)>AwesomeVersion(VERSION):
                return self.remote.version
        except AwesomeVersionException:
            return None
        return VERSION
    async def async_install(self,version,backup,**kwargs):
        await self.remote.install()
