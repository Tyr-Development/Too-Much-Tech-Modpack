#!/usr/bin/env python3
"""Prepare a review-only closed subset of provider metadata; no JAR downloads."""
import argparse
import hashlib
import json
import re
import tomllib
from pathlib import Path
from urllib.parse import urlsplit
from download_pinned_mods import check_url

ROOT=Path(__file__).resolve().parents[1]
STANDARD_LICENSES={"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","ISC","MPL-2.0","LGPL-2.1-only","LGPL-2.1-or-later","LGPL-3.0-only","LGPL-3.0-or-later","GPL-2.0-only","GPL-2.0-or-later","GPL-3.0-only","GPL-3.0-or-later","AGPL-3.0-only","AGPL-3.0-or-later","CC0-1.0","Unlicense","CC-BY-4.0","CC-BY-SA-4.0"}
# Exact publisher-hosted originals for private QA only; no rehosting or redistribution.
DOWNLOAD_ONLY={"yeetus-experimentus":"LicenseRef-All-Rights-Reserved","create":"LicenseRef-Create-Mod-License","draconic-evolution":"LicenseRef-CoFH-Dont-Be-a-Jerk-License","applied-energistics-2":"LicenseRef-Multiple","cc-tweaked":"LicenseRef-CCPL","patchouli":"CC-BY-NC-SA-3.0","enderio-evolution":"LicenseRef-All-Rights-Reserved","dep-guideme":"LicenseRef-Multiple-OSS-Licenses","dep-brandons-core":"LicenseRef-CoFH-Dont-Be-a-Jerk-License","dep-ender-io-conduit-optimizer":"LicenseRef-All-Rights-Reserved","ad-astra":"LicenseRef-Terrarium-Licence","immersive-engineering":"LicenseRef-Custom","almostunified":"LicenseRef-All-Rights-Reserved","jade":"CC-BY-NC-SA-4.0","lootr":"LicenseRef-All-Rights-Reserved","corail-tombstone":"LicenseRef-All-Rights-Reserved","cooking-for-blockheads":"LicenseRef-All-Rights-Reserved","default-options":"LicenseRef-All-Rights-Reserved","brewin-and-chewin":"LicenseRef-All-Rights-Reserved","entity-culling":"LicenseRef-tr7zw-Protective-License","just-enough-resources-jer":"LicenseRef-Dont-Be-a-Jerk","just-zoom":"LicenseRef-DSMSLv3.1","more-darkness":"LicenseRef-All-Rights-Reserved","trashslot":"LicenseRef-All-Rights-Reserved","genetic-playground":"LicenseRef-All-Rights-Reserved","symbiont":"LicenseRef-All-Rights-Reserved","patientzero":"LicenseRef-All-Rights-Reserved","infinite-dimensions":"LicenseRef-All-Rights-Reserved","machina-mod":"LicenseRef-All-Rights-Reserved"}

def sha(data): return hashlib.sha256(data.encode()).hexdigest()
def q(value): return json.dumps(value,ensure_ascii=True)

def describe(c, rid):
    f=c["file"]
    name=f["filename"]
    if Path(name).name!=name or "\\" in name or not name.endswith(".jar"): raise ValueError("invalid filename")
    url=check_url(f["url"])
    if urlsplit(url).hostname!="cdn.modrinth.com" or not urlsplit(url).path.startswith("/data/"+c["project_id"]+"/versions/"+c["version_id"]+"/"): raise ValueError("wrong provider download identity")
    h=f["hashes"].get("sha512")
    if not h or not re.fullmatch("[0-9a-f]{128}",h): raise ValueError("missing SHA512")
    license_id=(c.get("license") or {}).get("id")
    if license_id not in STANDARD_LICENSES and DOWNLOAD_ONLY.get(rid)!=license_id: raise ValueError("manual license review: "+str(license_id))
    client,server=c["side"]["client"],c["side"]["server"]
    active={"required","optional"}
    if client in active and server in active: side="both"
    elif client in active and server=="unsupported": side="client"
    elif server in active and client=="unsupported": side="server"
    else: raise ValueError("manual side review")
    return name,url,h,side,license_id

def plan(root, census):
    reg=json.loads((root/"manifest/mods.json").read_text())
    rows={r["id"]:r for r in reg["mods"]}
    dependency_rows={}
    for result in census["rows"]:
        row=result.get("dependency_row")
        if row:
            if row["id"] in rows: raise ValueError("dependency row collision")
            rows[row["id"]]=row
            dependency_rows[row["id"]]=row
    index=(root/"index.toml").read_text()
    current=tomllib.loads(index)
    existing={p["file"] for p in current.get("files",[])}
    old={}
    names=set()
    for p in existing:
        if not p.startswith("mods/") or not p.endswith(".pw.toml"): continue
        m=tomllib.loads((root/p).read_text())
        names.add(m["filename"])
        d=m.get("update",{}).get("modrinth")
        if d: old[d["mod-id"]]=d["version"]
    # Exact byte identity between a pinned CF artifact and MR candidate satisfies dependency.
    cf_hashes={}
    for path in existing:
        if not path.startswith("mods/") or not path.endswith(".pw.toml"):continue
        m=tomllib.loads((root/path).read_text())
        if m.get("update",{}).get("curseforge") and m["download"]["hash-format"]=="sha1":cf_hashes[m["download"]["hash"]]=m["filename"]
    for result in census["rows"]:
        c=result.get("candidate",{})
        if c.get("provider")!="modrinth":continue
        f=c["file"];h=f["hashes"].get("sha1")
        if h in cf_hashes and f["filename"]==cf_hashes[h]:
            old[c["project_id"]]=c["version_id"]
            print("MR_ALIAS_MATCH",c["project_id"],c["version_id"],f["filename"])
    candidates={}
    blocked={}
    by_project={}
    for result in census["rows"]:
        rid=result["id"]
        row=rows[rid]
        c=result.get("candidate",{})
        if result["status"]!="candidate" or c.get("provider")!="modrinth": continue
        if row["status"]!="approved" or not row.get("targeted_inclusion"): continue
        try:
            name,url,h,side,lic=describe(c, rid)
            if c["project_id"] in old or c["project_id"] in by_project or name in names: raise ValueError("duplicate project or filename (alias satisfies dependencies if exact)")
            by_project[c["project_id"]]=rid
            names.add(name)
            candidates[rid]=(c,name,url,h,side,lic)
        except ValueError as exc: blocked[rid]=str(exc)
    # Remove every unresolved dependency or incompatible candidate until the set closes.
    changed=True
    while changed:
        changed=False
        selected=dict(old)
        selected.update({c[0]["project_id"]:c[0]["version_id"] for c in candidates.values()})
        reject={}
        for rid,(c,*_) in candidates.items():
            for d in c.get("dependencies",[]):
                project,version,kind=d.get("project_id"),d.get("version_id"),d.get("dependency_type")
                if kind=="required" and not ((project in selected and (not version or selected[project]==version)) or (not project and version and version in selected.values())):
                    reject[rid]="unclosed required dependency "+str(project or version)
                if kind=="incompatible" and (project in selected or (version and version in selected.values())):
                    reject[rid]="declared incompatible dependency "+str(project or version)
        for rid,reason in reject.items():
            blocked[rid]=reason
            del candidates[rid]
            changed=True
    files={}
    records={}
    for rid,(c,name,url,h,side,lic) in sorted(candidates.items()):
        rel="mods/"+rid+".pw.toml"
        if rel in existing or (root/rel).exists(): raise ValueError("would overwrite "+rel)
        content="\n".join(["name = "+q(rows[rid]["name"]),"filename = "+q(name),"side = "+q(side),"","[download]","url = "+q(url),'hash-format = "sha512"',"hash = "+q(h),"","[update.modrinth]","mod-id = "+q(c["project_id"]),"version = "+q(c["version_id"]),""])
        files[rel]=content
        index+="\n[[files]]\nfile = "+q(rel)+"\nhash = "+q(sha(content))+"\nmetafile = true\n"
        records[rid]={**dependency_rows.get(rid,{}),"status":"pinned","packwiz_installed":True,"packwiz_file":rel,"version":c["version"],"provider_project_id":c["project_id"],"provider_version_id":c["version_id"],"provider_license":lic,"declared_dependencies":c["dependencies"],"runtime_tested":False,"distribution_review_pending":lic in DOWNLOAD_ONLY.values()}
    pack=(root/"pack.toml").read_text()
    pack,n=re.subn(r'(?m)^hash = "[0-9a-f]{64}"$',"hash = "+q(sha(index)),pack)
    if n!=1: raise ValueError("ambiguous index hash")
    files["pack.toml"]=pack
    files["index.toml"]=index
    return {"records":records,"files":files,"blocked":blocked}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("census",type=Path)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    result=plan(ROOT,json.loads(args.census.read_text()))
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    for rid,reason in result["blocked"].items(): print("PIN_BLOCKED",rid,reason)
    for rid,record in result["records"].items(): print("PIN_RECORD",json.dumps([rid,record],separators=(",",":")))
    for path,content in result["files"].items(): print("PIN_CONTENT",json.dumps([path,content],separators=(",",":")))
    print("PIN_PREVIEW_COUNT",len(result["records"]))
if __name__=="__main__": main()
