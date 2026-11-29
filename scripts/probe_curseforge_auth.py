#!/usr/bin/env python3
"""Scoped credential and original JDT binary probe; no game or full roster downloads."""
import hashlib,io,json,os,re,tomllib,zipfile
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import build_opener
from audit_target_metadata import api
from download_pinned_mods import artifact_request,SafeRedirect,CF_CDN

def main():
    key=os.environ.get("CF_API_KEY")
    if not key:
        print("CF_AUTH MISSING"); return 1
    try:
        project=api("https://api.curseforge.com/v1/mods/1002348",{"x-api-key":key})["data"]
        assert project["id"]==1002348 and project["slug"]=="just-dire-things"
        file=api("https://api.curseforge.com/v1/mods/1002348/files/7463040",{"x-api-key":key})["data"]
        assert file["id"]==7463040 and file["modId"]==1002348
        assert "1.21.1" in file["gameVersions"] and "NeoForge" in file["gameVersions"]
    except HTTPError as exc:
        print("CF_AUTH HTTP",exc.code);return 1
    except Exception as exc:
        print("CF_AUTH FAILED",type(exc).__name__);return 1
    print("CF_AUTH PASS")
    result={"project_id":1002348,"file_id":7463040,"filename":file["fileName"],"hashes":file["hashes"],"dependencies":file["dependencies"],"allow_distribution":project.get("allowModDistribution")}
    print("JDT_METADATA",json.dumps(result,separators=(",",":")))
    url=file.get("downloadUrl")
    if not url:
        print("JDT_DOWNLOAD BLOCKED no provider download URL");return 1
    if urlsplit(url).hostname not in CF_CDN:
        print("JDT_DOWNLOAD BLOCKED unexpected provider host");return 1
    try:
        with build_opener(SafeRedirect()).open(artifact_request(url,key),timeout=60) as res:
            data=res.read(20_000_001)
        assert 10000<len(data)<=20_000_000
        expected=next(h["value"] for h in file["hashes"] if h["algo"]==1)
        assert re.fullmatch("[a-fA-F0-9]{40}",expected)
        assert hashlib.sha1(data).hexdigest()==expected.lower()
        with zipfile.ZipFile(io.BytesIO(data)) as jar:
            meta=tomllib.loads(jar.read("META-INF/neoforge.mods.toml").decode())
        assert any(m["modId"]=="justdirethings" and m["version"]=="1.5.7" for m in meta["mods"])
        print("JDT_BINARY",json.dumps({"sha256":hashlib.sha256(data).hexdigest(),"sha1":expected.lower(),"size":len(data),"mods":meta["mods"],"dependencies":meta.get("dependencies",{})},separators=(",",":")))
        return 0
    except HTTPError as exc:
        print("JDT_DOWNLOAD HTTP",exc.code);return 1
    except Exception as exc:
        print("JDT_DOWNLOAD FAILED",type(exc).__name__);return 1
if __name__=="__main__":raise SystemExit(main())
