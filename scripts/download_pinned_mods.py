#!/usr/bin/env python3
"""Hash-verified indexed artifacts only; static check is safe for quick CI."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import tomllib
from urllib.parse import quote, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT=Path(__file__).resolve().parents[1]
CDN={"cdn.modrinth.com","mediafilez.forgecdn.net","edge.forgecdn.net"}

def check_url(url):
    u=urlsplit(url)
    if u.scheme!="https" or u.hostname not in CDN or u.username or u.password or u.port not in (None,443):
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

class SafeRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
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
        yield m,url

def fetch(m,url):
    with build_opener(SafeRedirect()).open(artifact_request(url,os.environ.get("CF_API_KEY")),timeout=90) as response:
        data=response.read()
    d=m["download"]
    if hashlib.new(d["hash-format"],data).hexdigest()!=d["hash"].lower(): raise ValueError("hash mismatch: "+m["filename"])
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
            data=fetch(m,url)
            (args.target/m["filename"]).write_bytes(data)
            print("Verified",m["filename"],len(data))
if __name__=="__main__": main()
