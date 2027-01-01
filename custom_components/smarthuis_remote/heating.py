"""Timed setpoints owned by Home Assistant, independent of remote connectivity."""
import asyncio
import logging
import time
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.storage import Store

_LOG = logging.getLogger(__name__)


class Heating:
    def __init__(self,hass,entry):
        self.hass = hass
        self.store = Store(hass,1,"smarthuis_remote.holds."+entry.entry_id)
        self.lock = asyncio.Lock()
        self.holds = {}

    async def load(self):
        self.holds = await self.store.async_load() or {}

    async def set_value(self,eid,service,**values):
        await self.hass.services.async_call("climate",service,{"entity_id":eid,**values},blocking=True)

    @staticmethod
    def matches(state,hold):
        attrs = state.attributes
        return (state.state == hold["mode"]
                and attrs.get("temperature") == hold["target"]
                and attrs.get("preset_mode") == hold["expected"])

    async def apply(self,eid,target,hours):
        async with self.lock:
            state = self.hass.states.get(eid)
            if not state or state.state not in ("heat","heat_cool","auto"):
                return
            attrs = state.attributes
            original = attrs.get("temperature")
            preset = attrs.get("preset_mode")
            manual = "manual" if "manual" in (attrs.get("preset_modes") or []) and preset else preset
            old = self.holds.get(eid)
            continuing = old and self.matches(state,old)
            if hours:
                self.holds[eid] = dict(
                    original=old["original"] if continuing else original,
                    preset=old["preset"] if continuing else preset,
                    expected=manual, mode=state.state, target=target,
                    start=time.time(), end=time.time()+hours*3600)
                await self.store.async_save(self.holds)
            elif self.holds.pop(eid,None):
                await self.store.async_save(self.holds)
            changed = preset != manual
            try:
                if changed:
                    await self.set_value(eid,"set_preset_mode",preset_mode=manual)
                await self.set_value(eid,"set_temperature",temperature=target)
            except HomeAssistantError:
                if old:
                    self.holds[eid]=old
                else:
                    self.holds.pop(eid,None)
                await self.store.async_save(self.holds)
                if changed:
                    await self.set_value(eid,"set_preset_mode",preset_mode=preset)
                raise

    async def tick(self,now):
        if not self.holds or self.lock.locked():
            return
        async with self.lock:
            for eid,h in list(self.holds.items()):
                state = self.hass.states.get(eid)
                if not state or state.state in ("unknown","unavailable") or time.time()-h["start"]<30:
                    continue
                if state.state!="off" and state.attributes.get("temperature") is None:
                    continue
                # A later thermostat or automation change takes precedence.
                if self.matches(state,h):
                    if time.time()<h["end"]:
                        continue
                    try:
                        if h["preset"] and h["preset"]!=h["expected"]:
                            await self.set_value(eid,"set_preset_mode",preset_mode=h["preset"])
                        else:
                            await self.set_value(eid,"set_temperature",temperature=h["original"])
                    except HomeAssistantError as err:
                        _LOG.warning("Herstellen van %s mislukt: %s",eid,err)
                        continue
                del self.holds[eid]
                await self.store.async_save(self.holds)
