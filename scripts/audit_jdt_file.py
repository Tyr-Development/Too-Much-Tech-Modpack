#!/usr/bin/env python3
"""Audit one explicitly reviewed MIT CurseForge file, never execute or store its JAR."""
import hashlib
import io
import json
import tomllib
import zipfile
from urllib.request import Request,build_opener
from download_pinned_mods import SafeRedirect,check_url
url=check_url("https://mediafilez.forgecdn.net/files/7463/040/justdirethings-1.5.7.jar")
with build_opener(SafeRedirect()).open(Request(url,headers={"User-Agent":"TooMuchTech exact-file audit"}),timeout=60) as response:
    data=response.read(20_000_001)
if not 10000<len(data)<=20_000_000: raise ValueError("unexpected JAR size")
with zipfile.ZipFile(io.BytesIO(data)) as jar:
    meta=tomllib.loads(jar.read("META-INF/neoforge.mods.toml").decode())
if not any(m["modId"]=="justdirethings" for m in meta["mods"]):raise ValueError("wrong mod ID")
print("JDT_AUDIT",json.dumps({"project_id":1002348,"file_id":7463040,"filename":"justdirethings-1.5.7.jar","sha256":hashlib.sha256(data).hexdigest(),"metadata":meta},separators=(",",":")))
