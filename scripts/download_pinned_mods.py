#!/usr/bin/env python3
"""Hash-verified indexed artifacts only; static check is safe for quick CI."""
import argparse
import hashlib
import os
import json
from urllib.error import HTTPError
from pathlib import Path, PurePosixPath
import re
import tomllib
from urllib.parse import quote, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT=Path(__file__).resolve().parents[1]
CDN={"cdn.modrinth.com","mediafilez.forgecdn.net","edge.forgecdn.net"}
GITHUB_ASSETS={"biotech-machinery":{"name":"biotech-neoforge-1.21.1-2.5.jar","url":"https://github.com/UpperMoon0/Biotech/releases/download/v2.5/biotech-neoforge-1.21.1-2.5.jar","sha":"b305e67e4b03a2c1fe894fd1e6297891a50a3e5b1a0cde77f463226a99f094d1","api":"https://api.github.com/repos/UpperMoon0/Biotech/releases/tags/v2.5"},"ad-astra-planets":{"name":"adastraplanets-1.21.1-1.0.1.jar","url":"https://github.com/duduslugee/ad-astra-planets/releases/download/v1.0.1/adastraplanets-1.21.1-1.0.1.jar","sha":"10a0064c49257765323394f2b7ced8a517059962972fa7f47f2467878d91e3ca","api":"https://api.github.com/repos/duduslugee/ad-astra-planets/releases/tags/v1.0.1"},"keysets":{"name":"keyset-neoforge-1.3.0+mc1.21.1.jar","url":"https://github.com/Meneleet-official/keyset/releases/download/v1.3.0/keyset-neoforge-1.3.0%2Bmc1.21.1.jar","sha":"25fbfbc5f03265eb31215adda90430146cbfb2ed8f00d7098fac10a13d94bceb","api":"https://api.github.com/repos/Meneleet-official/keyset/releases/tags/v1.3.0"}}
GITHUB_URLS={a["url"] for a in GITHUB_ASSETS.values()}
GITHUB_REDIRECTS={"release-assets.githubusercontent.com","objects.githubusercontent.com"}

def check_url(url):
    u=urlsplit(url)
    if u.scheme!="https" or (u.hostname not in CDN and url not in GITHUB_URLS) or u.username or u.password or u.port not in (None,443):
        raise ValueError("Unapproved artifact origin")
    return url

CF_CDN={"mediafilez.forgecdn.net","edge.forgecdn.net"}

def artifact_request(url, key=None):
    check_url(url)
    req=Request(url,headers={"User-Agent":"TooMuchTech-CI/1.0"})
    if urlsplit(url).hostname in CF_CDN:
        if not key: raise ValueError("Missing CURSEFORGE_API_KEY; add repository Actions secret")
        req.add_unredirected_header("x-api-key",key)
    return req

class GitHubRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        u=urlsplit(newurl)
        if u.scheme!="https" or u.hostname not in GITHUB_REDIRECTS or u.username or u.password or u.port not in (None,443):raise ValueError("Unapproved GitHub asset redirect")
        return super().redirect_request(req,fp,code,msg,headers,newurl)

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

class SafeRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        if urlsplit(newurl).hostname not in CDN:raise ValueError("Unapproved CDN redirect")
        # Never forward credentials across redirects, even to another approved CDN.
        result=super().redirect_request(req,fp,code,msg,headers,newurl)
        if result is not None and urlsplit(newurl).hostname in CF_CDN and urlsplit(req.full_url).hostname in CF_CDN:
            key=req.get_header("X-api-key")
            if key: result.add_unredirected_header("x-api-key",key)
        return result

def pins(root):
    idx=tomllib.loads((root/"index.toml").read_text())
    seen=set()
    for entry in idx.get("files",[]):
        path=PurePosixPath(entry["file"])
        if not entry.get("metafile") or path.parts[0]!="mods": continue
        if len(path.parts)!=2 or not path.name.endswith(".pw.toml"): raise ValueError("unsafe mod path")
        m=tomllib.loads((root/path).read_text())
        name=m["filename"]
        if Path(name).name!=name or "\\" in name or not name.endswith(".jar") or name in seen:
            raise ValueError("unsafe/duplicate JAR filename")
        seen.add(name)
        if m.get("side") not in {"client","server","both"}: raise ValueError("invalid side")
        d=m["download"]
        alg=d["hash-format"]
        if alg not in {"sha1","sha256","sha512"} or not re.fullmatch("[0-9a-fA-F]{"+str(2*hashlib.new(alg).digest_size)+"}",d["hash"]):
            raise ValueError("invalid artifact digest")
        url=d.get("url")
        if not url and d.get("mode")=="metadata:curseforge":
            fid=m["update"]["curseforge"]["file-id"]
            if not isinstance(fid,int) or fid<=0: raise ValueError("invalid CurseForge file")
            url=f"https://mediafilez.forgecdn.net/files/{fid//1000}/{fid%1000:03d}/{quote(name)}"
        check_url(url)
        if url in GITHUB_URLS and not any(a["url"]==url and a["name"]==name and alg=="sha256" and a["sha"]==d["hash"] for a in GITHUB_ASSETS.values()):raise ValueError("GitHub asset identity mismatch")
        yield m,url

def cf_download_url(m,key):
    if not key:raise ValueError("Missing CURSEFORGE_API_KEY")
    p=m["update"]["curseforge"]
    req=Request(f'https://api.curseforge.com/v1/mods/{p["project-id"]}/files/{p["file-id"]}',headers={"x-api-key":key,"User-Agent":"TooMuchTech-CI/1.0"})
    with build_opener(NoRedirect()).open(req,timeout=30) as response:f=json.load(response)["data"]
    if f["id"]!=p["file-id"] or f["modId"]!=p["project-id"] or f["fileName"]!=m["filename"]:raise ValueError("CF API identity mismatch")
    if not any(h["algo"]==1 and h["value"].lower()==m["download"]["hash"].lower() for h in f["hashes"]):raise ValueError("CF API hash mismatch")
    url=f.get("downloadUrl")
    if not url or urlsplit(url).hostname not in CF_CDN:raise ValueError("Provider has no permitted download URL")
    return check_url(url)

def fetch(m,url):
    key=os.environ.get("CF_API_KEY")
    if m["download"].get("mode")=="metadata:curseforge":url=cf_download_url(m,key)
    opener=build_opener(GitHubRedirect() if url in GITHUB_URLS else SafeRedirect())
    try:
        with opener.open(artifact_request(url,key),timeout=90) as response:data=response.read()
    except HTTPError as exc:raise ValueError(f'Download failed for {m["filename"]}: HTTP {exc.code}') from None
    d=m["download"]
    if hashlib.new(d["hash-format"],data).hexdigest()!=d["hash"].lower():raise ValueError("hash mismatch: "+m["filename"])
    return data

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--target",type=Path)
    p.add_argument("--side",choices=["client","server"],default="server")
    args=p.parse_args()
    roster=list(pins(args.root))
    if not roster: raise ValueError("empty pin roster")
    print("Validated",len(roster),"indexed artifact origins and hashes; no binary verification yet")
    if args.target:
        args.target.mkdir(parents=True,exist_ok=False)
        for m,url in roster:
            if m["side"] not in {args.side,"both"}: continue
            print("Downloading",m["filename"],flush=True)
            data=fetch(m,url)
            (args.target/m["filename"]).write_bytes(data)
            print("Verified",m["filename"],len(data))
if __name__=="__main__": main()
