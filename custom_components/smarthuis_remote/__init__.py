"""Local SmarThuis Remote integration."""
import asyncio
from datetime import timedelta
import hashlib
import hmac
import json
import logging
from pathlib import Path
import re
import secrets

import aiohttp
from homeassistant.const import Platform
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.helpers.dispatcher import async_dispatcher_send
from .heating import Heating
from .protocol import layout,command,sign

DOMAIN = "smarthuis_remote"
PLATFORMS = [Platform.BINARY_SENSOR, Platform.SENSOR, Platform.UPDATE]
_LOG = logging.getLogger(__name__)
VERSION = "1.0.0-rc.5"

class Remote:
    def __init__(self,hass,entry):
        self.hass=hass
        self.entry=entry
        self.heating=Heating(hass,entry)
        self.lock=asyncio.Lock()
        self.session=async_get_clientsession(hass)
        self.signal=f"{DOMAIN}_{entry.entry_id}"
        self.online=False
        self.ticket=""
        self.version=None
        self.rssi=None
        self.running=True
        self.failures=0

    @property
    def url(self):
        return "http://"+self.entry.data["host"]

    async def sync(self,now):
        if self.lock.locked() or not self.running:
            return
        async with self.lock:
            entry=self.entry
            key=entry.data["key"]
            get=self.hass.states.get
            screens=layout(entry.options.get("rooms",[]),get,self.heating.holds)
            nonce=secrets.token_hex(16)
            body=json.dumps([nonce,screens,1],separators=(",",":")).encode()
            try:
                async with self.session.post(self.url+"/sync",data=body,headers={"Content-Type":"application/json","X-Sign":sign(key,body)},timeout=aiohttp.ClientTimeout(total=3),allow_redirects=False) as response:
                    if response.status!=200 or response.content_length and response.content_length>2048:
                        raise ValueError
                    payload=await response.read()
                    if len(payload)>2048 or not hmac.compare_digest(response.headers.get("X-Sign",""),sign(key,nonce.encode()+payload)):
                        raise ValueError
                    reply=json.loads(payload)
                    if isinstance(reply,list) and len(reply)==4 and isinstance(reply[0],list):
                        reply,version,rssi,ticket=reply
                        if not isinstance(version,str) or len(version)>32 or type(rssi)!=int or not isinstance(ticket,str) or (ticket and not re.fullmatch("[a-f0-9]{32}",ticket)):
                            raise ValueError
                        self.version,self.rssi,self.ticket=version,rssi,ticket
            except (TimeoutError,aiohttp.ClientError,ValueError,TypeError):
                self.failures+=1
                if self.failures==3:
                    _LOG.warning("%s is offline. Controleer het netwerk en de koppeling",entry.title)
                    self.online=False
                    self.ticket=""
                    async_dispatcher_send(self.hass,self.signal)
                return
            if not self.running:
                return
            self.failures=0
            self.online=True
            async_dispatcher_send(self.hass,self.signal)
            if reply and self.hass.config_entries.async_get_entry(entry.entry_id) is entry:
                action=command(layout(entry.options.get("rooms",[]),get),reply,get)
                if action:
                    try:
                        if action[:2]==("climate","hold"):
                            await self.heating.apply(**action[2])
                        else:
                            await self.hass.services.async_call(*action,blocking=True)
                    except HomeAssistantError as err:
                        _LOG.warning("Bediening mislukt: %s",err)

    async def install(self):
        async with self.lock:
            if not self.online or not self.ticket or not self.running:
                raise HomeAssistantError("Tik eerst op de remote op Menu → Update toestaan.")
            def read_image():
                folder=Path(__file__).parent
                data=(folder/"firmware.bin").read_bytes()
                checksum=hashlib.sha256(data).hexdigest()
                marker=f"SmarThuisRemoteApp:JC4827W543C:OTA1:{VERSION}".encode()
                if not 65536<len(data)<=0x1e0000 or data[0]!=233 or data[12:14]!=b"\x09\x00" or marker not in data or checksum!=(folder/"firmware.sha256").read_text().strip():
                    raise HomeAssistantError("Firmwarecontrole mislukt.")
                return data,checksum
            try:
                image,sha=await self.hass.async_add_executor_job(read_image)
                proof=sign(self.entry.data["key"],f"ota1:{self.ticket}:{len(image)}:{sha}".encode())
                self.ticket=""
                # Arduino-ESP32 2.x expects Content-Disposition before Content-Type.
                boundary=secrets.token_hex(16)
                form=(f'--{boundary}\r\nContent-Disposition: form-data; name="firmware"; filename="firmware.bin"\r\n'
                      'Content-Type: application/octet-stream\r\n\r\n').encode()+image+f'\r\n--{boundary}--\r\n'.encode()
                headers={"Content-Type":f"multipart/form-data; boundary={boundary}","X-Hash":sha,"X-Size":str(len(image)),"X-Sign":proof}
                async with self.session.post(self.url+"/ota",data=form,headers=headers,allow_redirects=False,timeout=aiohttp.ClientTimeout(total=120)) as result:
                    if result.status!=200 or await result.read()!=b"OK":
                        raise HomeAssistantError("Update geweigerd. Controleer de remote en geef opnieuw toestemming.")
            except (OSError,TimeoutError,aiohttp.ClientError) as err:
                raise HomeAssistantError("Controleer het firmwarebestand en de verbinding met de remote.") from err
        for _ in range(25):
            await asyncio.sleep(2)
            if self.online and self.version==VERSION:
                return
        raise HomeAssistantError("Geen bevestiging van de nieuwe versie. Controleer de remote.")

async def async_setup_entry(hass,entry):
    remote=entry.runtime_data=Remote(hass,entry)
    await remote.heating.load()
    await hass.config_entries.async_forward_entry_setups(entry,PLATFORMS)
    entry.async_on_unload(async_track_time_interval(hass,remote.heating.tick,timedelta(seconds=10)))
    entry.async_on_unload(async_track_time_interval(hass,remote.sync,timedelta(milliseconds=500)))
    return True

async def async_unload_entry(hass,entry):
    entry.runtime_data.running=False
    ok=await hass.config_entries.async_unload_platforms(entry,PLATFORMS)
    entry.runtime_data.running=not ok
    return ok
