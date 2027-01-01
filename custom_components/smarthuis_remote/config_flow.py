import asyncio
import re
import aiohttp
try:
    import probatio as vol
except ImportError:
    import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector, area_registry, device_registry, entity_registry
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from . import DOMAIN
from .protocol import DOMAINS,valid

def first_rooms(hass):
    """Offer only ordinary visible lights that already belong to a room."""
    areas=area_registry.async_get(hass)
    devices=device_registry.async_get(hass)
    entities=entity_registry.async_get(hass)
    grouped={}
    budget=11000
    for entity in entities.entities.values():
        eid=entity.entity_id
        if not eid.startswith("light.") or entity.hidden_by or entity.disabled_by or entity.entity_category:
            continue
        device=devices.async_get(entity.device_id) if entity.device_id else None
        if device and device.disabled_by:
            continue
        area_id=entity.area_id or (device.area_id if device else None)
        area=areas.async_get_area(area_id) if area_id else None
        if area:
            grouped.setdefault((area.name,area_id),[]).append(eid)
    rooms=[]
    for (name,_),items in sorted(grouped.items()):
        selected=[]
        for eid in sorted(items)[:8]:
            if len(eid)<=budget:
                selected.append(eid)
                budget-=len(eid)
        if selected:
            rooms.append({"name":name[:24],"entities":selected})
        if len(rooms)==8:
            break
    return rooms


class RemoteFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return Screens()

    discovered_host=""
    discovered_uid=""

    async def async_step_zeroconf(self,discovery_info):
        name=discovery_info.hostname.lower().rstrip(".")
        if not re.fullmatch(r"smarthuis-remote-[0-9a-f]{6}\.local",name) or discovery_info.port!=80:
            return self.async_abort(reason="invalid_device")
        host=next((x for x in discovery_info.addresses if valid(x)),None)
        if not host:
            return self.async_abort(reason="invalid_device")
        self.discovered_host=host
        self.discovered_uid=name.split(".")[0]
        await self.async_set_unique_id(self.discovered_uid)
        self._abort_if_unique_id_configured(updates={"host":host})
        self.context["title_placeholders"]={"name":name}
        return await self.async_step_user()

    async def async_step_reconfigure(self,user_input=None):
        entry=self._get_reconfigure_entry()
        self.discovered_host=entry.data["host"]
        return await self.configure(user_input,entry)

    async def async_step_user(self,user_input=None):
        return await self.configure(user_input,None)

    async def configure(self,user_input,entry):
        errors={}
        if user_input:
            host=user_input.get("host",self.discovered_host).strip().lower()
            pin=user_input["pin"].strip()
            if not valid(host) or not re.fullmatch("[0-9]{6}",pin):
                errors["base"]="invalid"
            else:
                try:
                    async with async_get_clientsession(self.hass).post(
                        "http://"+host+"/pair",json={"pin":pin},
                        timeout=aiohttp.ClientTimeout(total=5),allow_redirects=False) as r:
                        if r.status==200:
                            data=await r.json()
                            key=data["key"]
                            uid=data.get("id",host)
                            if not re.fullmatch("[a-f0-9]{64}",key) or (uid!=host and not re.fullmatch("smarthuis-remote-[a-f0-9]{6}",uid)):
                                raise ValueError
                            if self.discovered_uid and uid!=self.discovered_uid:
                                return self.async_abort(reason="invalid_device")
                            if entry:
                                if entry.unique_id not in (uid,entry.data["host"]):
                                    return self.async_abort(reason="invalid_device")
                                return self.async_update_reload_and_abort(entry,data_updates={"key":key,"host":host})
                            await self.async_set_unique_id(uid)
                            self._abort_if_unique_id_configured(updates={"host":host,"key":key})
                            rooms=first_rooms(self.hass) if user_input.get("auto_lights",True) else []
                            return self.async_create_entry(options={"rooms":rooms},title="SmarThuis Remote · "+uid.removeprefix("smarthuis-remote-").upper(),data={"host":host,"key":key})
                        errors["base"]="pin"
                except (aiohttp.ClientError,asyncio.TimeoutError,KeyError,ValueError,TypeError):
                    errors["base"]="connect"
        fields={}
        if entry or not self.discovered_uid:
            fields[vol.Required("host",default=(user_input or {}).get("host",self.discovered_host))]=str
        fields[vol.Required("pin")]=str
        if not entry:
            fields[vol.Optional("auto_lights",default=(user_input or {}).get("auto_lights",True))]=bool
        return self.async_show_form(step_id="reconfigure" if entry else "user",
            errors=errors,data_schema=vol.Schema(fields))


class Screens(config_entries.OptionsFlow):
    async def async_step_init(self,user_input=None):
        rooms=self.config_entry.options.get("rooms",[])
        if user_input:
            self.index=int(user_input["screen"])
            return await self.async_step_edit()
        choices=[{"value":str(i),"label":r["name"]} for i,r in enumerate(rooms)]
        if len(rooms)<8:
            choices.append({"value":str(len(rooms)),"label":"+ Nieuwe kamer"})
        return self.async_show_form(step_id="init",data_schema=vol.Schema({
            vol.Required("screen",default=choices[-1]["value"]):selector.SelectSelector(
                selector.SelectSelectorConfig(options=choices,mode=selector.SelectSelectorMode.LIST))}))

    async def async_step_edit(self,user_input=None):
        rooms=list(self.config_entry.options.get("rooms",[]))
        i=self.index
        old=rooms[i] if i<len(rooms) else {"name":"","entities":[]}
        errors={}
        if user_input:
            if user_input.get("delete"):
                if i<len(rooms):
                    rooms.pop(i)
                return self.async_create_entry(title="",data={"rooms":rooms})
            name=user_input.get("name","").strip()
            ids=list(dict.fromkeys(user_input.get("entities",[])))
            if name and len(name)<=24 and 1<=len(ids)<=8 and all(x.split(".")[0] in DOMAINS for x in ids):
                if i<len(rooms):rooms.pop(i)
                place=int(user_input.get("position",i))
                rooms.insert(place,{"name":name,"entities":ids})
                if sum(len(x) for r in rooms for x in r["entities"])>11000:
                    return self.async_abort(reason="too_large")
                return self.async_create_entry(title="",data={"rooms":rooms})
            errors["base"]="size"
        schema={vol.Optional("name",default=old["name"]):str,
            vol.Optional("entities",default=old["entities"]):selector.EntitySelector(
                selector.EntitySelectorConfig(domain=DOMAINS,multiple=True))}
        schema[vol.Optional("position",default=str(i))]=selector.SelectSelector(
            selector.SelectSelectorConfig(options=[{"value":str(k),"label":str(k+1)} for k in range(max(i+1,len(rooms)))]))
        if i<len(rooms):
            schema[vol.Optional("delete",default=False)]=bool
        return self.async_show_form(step_id="edit",data_schema=vol.Schema(schema),errors=errors)
