import re
import math
import time
"""One display, up to eight named screens, eight entities per screen."""
import hashlib
import hmac
import json
import unicodedata
from ipaddress import IPv4Address

DOMAINS = ["light","switch","fan","input_boolean","sensor","binary_sensor","scene","cover","climate"]
GROUP = dict(zip(DOMAINS, ["Licht","Schakelaar","Ventilator","Schakelaar","Sensor","Sensor","Scene","Rolluik","Klimaat"]))

def valid(host):
    if re.fullmatch(r"smarthuis-remote-[0-9a-f]{6}\.local",host):
        return True
    try:
        host=host.removesuffix(":18123")
        a,b,_,_ = IPv4Address(host).packed
        return a == 10 or (a == 172 and 16 <= b <= 31) or (a,b) == (192,168)
    except ValueError:
        return False

def clean(value):
    return unicodedata.normalize("NFKD",str(value).replace("°"," gr ")).encode("ascii","ignore").decode().strip()[:28] or "?"

def temperature(value, fallback=-999):
    try:
        return round(float(value)*10)
    except (ValueError,TypeError,OverflowError):
        return fallback


def climate_row(eid,name,state,get,holds):
    attrs=state.attributes
    current=temperature(attrs.get("current_temperature"))
    target=temperature(attrs.get("temperature"))
    heating=int(attrs.get("hvac_action")=="heating")
    if state.state not in ("heat","heat_cool","auto") or not (int(attrs.get("supported_features") or 0)&1):
        return ["Klimaat",name,"Uit" if state.state=="off" else "Geen doel","",eid,heating,-1]
    step=max(5,temperature(attrs.get("target_temp_step"),5))
    origin=temperature(attrs.get("min_temp"),50)
    low=origin+max(0,math.ceil((80-origin)/step))*step
    high=min(280,temperature(attrs.get("max_temp"),280))
    high=low+((high-low)//step)*step
    if (attrs.get("temperature_unit","°C")!="°C" or target<50 or target>350 or
        step%5 or step>20 or high<=low):
        return ["Klimaat",name,"Geen bereik","",eid,heating,-1]
    presets=[]
    for suffix,default in (("comfort",200),("standby",170),("nacht",150)):
        helper=get("input_number.vv_"+eid.split(".",1)[1]+"_"+suffix)
        val=temperature(helper.state,default) if helper else default
        presets.append(val if low<=val<=high else min(high,max(low,default)))
    hold=(holds or {}).get(eid)
    mins=max(0,math.ceil((hold["end"]-time.time())/60)) if hold else 0
    return ["Klimaat",name,current,"climate",eid,heating,target,[low,high,step,*presets,mins]]


def layout(rooms, get, holds=None):
    result = []
    for room in rooms:
        devices = []
        for eid in room["entities"]:
            domain = eid.split(".")[0]
            if domain not in GROUP:
                continue
            state = get(eid)
            value = state.state if state else "unavailable"
            attrs = state.attributes if state else {}
            name = clean(attrs.get("friendly_name") or eid.split(".")[-1].replace("_"," "))
            action = ""
            flags = 0
            level = -1
            if state is None or value=="unavailable" or (value=="unknown" and domain!="scene"):
                label = "Offline"
            elif domain == "climate":
                devices.append(climate_row(eid,name,state,get,holds))
                continue
            elif domain == "cover":
                flags = int(attrs.get("supported_features",0)) & 15
                level = attrs.get("current_position")
                level = -1 if level is None else int(level)
                label = {"closed":"Dicht","open":"Open","opening":"Omhoog","closing":"Omlaag"}.get(value,"?")
                action = "cover" if flags else ""
            elif domain == "scene":
                label, action = "Start", "turn_on"
            elif domain in ("sensor","binary_sensor"):
                label = clean(value+" "+str(attrs.get("unit_of_measurement","")))
            elif value in ("on","off"):
                label,action = ("Aan","turn_off") if value=="on" else ("Uit","turn_on")
            else:
                label = "Offline"
            if domain=="light" and action:
                modes=set(attrs.get("supported_color_modes") or [])
                if modes-{"unknown","onoff"}:
                    flags |= 1
                    level=round((attrs.get("brightness") or 0)*100/255)
                if modes & {"rgb","rgbw","rgbww","hs","xy"}:
                    flags |= 2
                if "color_temp" in modes:
                    flags |= 4
            devices.append([GROUP[domain],name,label,action,eid,flags,level])
        devices.sort(key=lambda d: d[0])
        if devices:
            result.append([clean(room["name"]),devices])
    return result

def command(data,reply,get=None):
    if not isinstance(reply,list) or len(reply) not in (2,3):
        return None
    target,op = reply[:2]
    if not isinstance(op,str):
        return None
    n = reply[2] if len(reply)==3 else None
    if n is not None and type(n) is not int:
        return None
    for _,devices in data:
        for _,_,_,service,eid,flags,_,*extra in devices:
            if not service or target!=eid:
                continue
            domain=eid.split(".")[0]
            args={"entity_id":eid}
            if domain=="climate":
                if service=="climate" and op in ("heat0","heat1","heat2","heat4") and type(n) is int:
                    low,high,step=extra[0][:3]
                    if low<=n<=high and (n-low)%step==0:
                        return "climate","hold",dict(eid=eid,target=n/10,hours=int(op[-1]))
                return None
            if domain=="cover":
                if n is None and flags & {"open_cover":1,"close_cover":2,"stop_cover":8}.get(op,0):
                    return domain,op,args
                if op=="position" and flags&4 and n is not None and 0<=n<=100:
                    return domain,"set_cover_position",dict(args,position=n)
            elif domain=="light" and n is None and op in ("turn_on","turn_off") and service in ("turn_on","turn_off"):
                # A second tap can reverse a command before the first state report arrives.
                return domain,op,args
            elif n is None and op==service:
                return domain,service,args
            elif domain=="light" and n is not None:
                if op=="dim" and flags&1 and 1<=n<=100:
                    return domain,"turn_on",dict(args,brightness_pct=n)
                if op=="rgb" and flags&2 and 0<=n<=0xffffff:
                    return domain,"turn_on",dict(args,rgb_color=[n>>16,(n>>8)&255,n&255])
                if op=="white" and flags&4 and 0<=n<=100 and get:
                    attrs=get(eid).attributes
                    lo=attrs.get("min_color_temp_kelvin") or 2700
                    hi=attrs.get("max_color_temp_kelvin") or 6500
                    return domain,"turn_on",dict(args,color_temp_kelvin=round(lo+(hi-lo)*n/100))
    return None

def sign(key,body):
    return hmac.new(key.encode(),body,hashlib.sha256).hexdigest()
