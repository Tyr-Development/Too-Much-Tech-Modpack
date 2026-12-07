#!/usr/bin/env python3
"""Read-only provider metadata census. No JAR downloads, no pins or source writes."""
import argparse
import json
import os
import re
import tomllib
from pathlib import Path
from urllib.parse import urlencode, urlsplit, quote
from urllib.request import Request, urlopen, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

ROOT = Path(__file__).resolve().parents[1]
DONOR = "4675ce623c2a72d82f1e5d9849088a102f9a16b6"
DONOR_ROOT = "https://raw.githubusercontent.com/heatwaveqc/Too-Much-Magic-Modpack/" + DONOR
MC = "1.21.1"
LOADER = "neoforge"
# Explicit publisher mirrors, reviewed 2026-11-28; never fuzzy match a name.
MIRRORS = {
    "create": ("create", "UjX6dr61"),
    "applied-energistics-2": ("ae2", "7Ac6mXbf"),
    "draconic-evolution": ("draconic-evolution", "84xwXpNh"),
    "actually-additions": ("actually-additions", "iNeJmgFj"),
    "essentials": ("essentialsmod", "JBj75QBi"),
    "mekanism": ("mekanism", "10.7.19.85"),
    "mekanism-generators": ("mekanism-generators", "10.7.19.85"),
    "mekanism-additions": ("mekanism-additions", "10.7.19.85"),
    "mekanism-tools": ("mekanism-tools", "10.7.19.85"),
    "createaddition": ("createaddition", None),
    "ender-io": ("enderio", None),
    "enderio-evolution": ("enderio_evolution", None),
    "immersive-engineering": ("immersiveengineering", None),
    "industrial-foregoing": ("industrial-foregoing", None),
    "powah-rearchitected": ("powah", None),
    "ad-astra": ("ad-astra", None),
    "oritech": ("oritech", "1.2.13"),
    "crossroads": ("crossroads", "1.21.1-2.12.1"),
    "pneumaticcraft-repressurized": ("pneumaticcraft-repressurized", "8.2.24"),
    "patchouli": ("nU0bVIaL", "BIogJv2D"),
    "geckolib": ("8BmcQJ2H", "4.9.3"),
    "extreme-reactors": ("extreme-reactors", None),
    "flux-networks": ("flux-networks", None),
    "functional-storage": ("functional-storage", None),
    "integrated-dynamics": ("integrated-dynamics", None),
    "integrated-tunnels": ("integrated-tunnels", None),
    "laserio": ("laserio", None),
    "mob-grinding-utils": ("mob-grinding-utils", None),
    "modular-routers": ("modular-routers", None),
    "mystical-agriculture": ("mystical-agriculture", None),
    "pipez": ("pipez", None),
    "productivebees": ("productive-bees", None),
    "refined-storage": ("refined-storage", None),
    "rftools-builder": ("rftools-builder", None),
    "rftools-power": ("rftools-power", None),
    "rftools-utility": ("rftools-utility", None),
    "rftools-dimensions": ("rftools-dimensions", None),
    "sophisticated-storage": ("sophisticated-storage", None),
    "xnet": ("xnet", None),
    "stargate-journey": ("stargate-journey", None),
    "infinite-dimensions": ("infinite-dimensions", None),
    "create-big-cannons": ("create-big-cannons", None),
    "create-new-age": ("create-new-age", None),
    "create-diesel-generators": ("create-diesel-generators", None),
}


def get(url, headers=None):
    request = Request(url, headers={"User-Agent":"Tyr-Development/Too-Much-Tech-Modpack metadata audit", **(headers or {})})
    if headers and "x-api-key" in headers:
        if urlsplit(url).netloc!="api.curseforge.com" or urlsplit(url).scheme!="https": raise ValueError("invalid credential destination")
        with build_opener(NoRedirect()).open(request,timeout=20) as response: return response.read()
    with urlopen(request, timeout=20) as response:
        return response.read()

def api(url, headers=None):
    return json.loads(get(url, headers))

def source_identity(url):
    u = urlsplit(url)
    p = u.path.strip("/").split("/")
    if u.scheme != "https":
        raise ValueError("not HTTPS")
    if u.hostname == "modrinth.com" and len(p) >= 2 and p[0] in {"mod","project"}:
        return "modrinth", p[1], p[3] if len(p)>=4 and p[2]=="version" else None
    if u.hostname in {"www.curseforge.com", "curseforge.com"} and len(p)>=3 and p[:2]==["minecraft","mc-mods"]:
        return "curseforge", p[2], p[4] if len(p)>=5 and p[3]=="files" and p[4].isdigit() else None
    raise ValueError("unsupported provider identity")

def mr(row, ident, ver):
    base = "https://api.modrinth.com/v2"
    project = api(base+"/project/"+quote(ident,safe=""))
    if project.get("project_type") != "mod":
        raise ValueError("provider project is not a mod")
    if project["id"] != ident and project["slug"] != ident:
        raise ValueError("project identity mismatch")
    args = urlencode({"loaders":json.dumps([LOADER]),"game_versions":json.dumps([MC])})
    versions = api(base+"/project/"+project["id"]+"/version?"+args)
    eligible = [v for v in versions if MC in v["game_versions"] and LOADER in v["loaders"]]
    if ver:
        # URL version component can be an exact ID or a version-number slug.
        eligible = [v for v in eligible if v["id"] == ver or v["version_number"] == ver]
    elif row.get("survey_version"):
        exact = [v for v in eligible if v["version_number"] == row["survey_version"]]
        if exact: eligible = exact
        elif row.get("id") in {"ender-io","enderio-evolution","createaddition"}:
            version = row["survey_version"]
            eligible = [v for v in eligible if version.lower() in v["version_number"].lower() or any(version.lower() in f["filename"].lower() for f in v["files"])]
    if not eligible:
        raise ValueError("no matching compatible version")
    v = eligible[0] if ver else next((v for v in eligible if v["version_type"]=="release"), eligible[0])
    f = [f for f in v["files"] if f["primary"] and f["filename"].endswith(".jar")]
    if len(f)!=1: raise ValueError("no unique primary JAR")
    return {"provider":"modrinth","project_id":project["id"],"version_id":v["id"],"version":v["version_number"],"channel":v["version_type"],"side":{"client":project.get("client_side"),"server":project.get("server_side")},"license":project.get("license"),"file":f[0],"dependencies":v.get("dependencies",[])}

def cf(row, ident, ver, key):
    if not key: raise ValueError("CurseForge API key unavailable; no unverified pin")
    base = "https://api.curseforge.com/v1"
    headers = {"x-api-key":key}
    if ident.isdigit():
        project = api(base+"/mods/"+ident,headers)["data"]
    else:
        q=urlencode({"gameId":432,"classId":6,"slug":ident})
        projects=api(base+"/mods/search?"+q,headers)["data"]
        matches=[p for p in projects if p["slug"]==ident]
        if len(matches)!=1: raise ValueError("no unique CurseForge project")
        project=matches[0]
    pid=project["id"]
    if not isinstance(pid,int): raise ValueError("invalid project ID")
    if ver:
        files=[api(f"{base}/mods/{pid}/files/{ver}",headers)["data"]]
    else:
        files=api(f"{base}/mods/{pid}/files?"+urlencode({"gameVersion":MC,"modLoaderType":6,"pageSize":50}),headers)["data"]
    eligible=[f for f in files if f["modId"]==pid and MC in f.get("gameVersions",[]) and "NeoForge" in f.get("gameVersions",[]) and f["fileName"].endswith(".jar") and (not ver or str(f["id"])==str(ver))]
    if not eligible: raise ValueError("no exact compatible NeoForge file")
    if not ver and row.get("survey_version"):
        s=row["survey_version"]
        exact=[f for f in eligible if re.search(r"(?<![0-9.])"+re.escape(s)+r"(?![0-9.])",f["fileName"])]
        if exact: eligible=exact
    f=eligible[0] if ver else next((f for f in eligible if f["releaseType"]==1),eligible[0])
    return {"provider":"curseforge","project_id":pid,"file_id":f["id"],"channel":f["releaseType"],"filename":f["fileName"],"hashes":f.get("hashes",[]),"download_available":bool(f.get("downloadUrl")),"dependencies":f.get("dependencies",[]),"allow_distribution":project.get("allowModDistribution"),"license":"review official project license separately","project_url":project.get("links",{}).get("websiteUrl")}

def inspect(row, donor_rows, key):
    rid=row["id"]
    if row["status"]=="pinned":
        return {"id":rid,"status":"already-pinned","path":row["packwiz_file"]}
    if row["status"]!="approved" or not row.get("targeted_inclusion"):
        return {"id":rid,"status":"not-active","reason":row["status"]}
    if row.get("selection_state")=="targeted_alternative":
        return {"id":rid,"status":"isolated-review","reason":"alternative or isolated test selection required"}
    result={"id":rid}
    donor=donor_rows.get(rid)
    if donor:
        result["donor_candidate"]={"source_commit":DONOR,"path":"mods/"+donor["packwiz_slug"]+".pw.toml","source":donor.get("source"),"version":donor.get("version")}
    try:
        provider,ident,ver=source_identity(row["project_url"])
        if rid=="biogene":ident,ver="1367211","7131732"
        if rid=="biomation":ident,ver="1678130","8793326"
        if rid in {"create-biotech","infinite-dimensions","enhanced-genetics"}:
            try:
                result["candidate"]=mr(row,{"create-biotech":"create-biotech","infinite-dimensions":"infinite-dimensions","enhanced-genetics":"enhanced-genetics"}[rid], {"create-biotech":"trH2kDWS"}.get(rid))
                result["status"]="candidate";return result
            except (HTTPError,ValueError):pass
        if provider=="modrinth": result["candidate"]=mr(row,ident,ver)
        else:
            # Exact frozen donor metadata can supply numeric project/file IDs, avoiding forbidden slug search.
            if donor:
                try:
                    dm=tomllib.loads(get(DONOR_ROOT+"/mods/"+donor["packwiz_slug"]+".pw.toml").decode())
                    upd=dm.get("update",{}).get("curseforge",{})
                    if upd and (not ver or str(upd["file-id"])==str(ver)):
                        result["candidate"]=cf(row,str(upd["project-id"]),str(upd["file-id"]),key)
                        result["donor_side"]=dm["side"]
                        result["donor_hash"]=dm["download"]["hash"]
                    elif dm.get("update",{}).get("modrinth"):
                        upd=dm["update"]["modrinth"]
                        result["candidate"]=mr(row,upd["mod-id"],upd["version"])
                except Exception: pass
            if not result.get("candidate"):
                try: result["candidate"]=cf(row,ident,ver,key)
                except (HTTPError,ValueError):
                    if rid not in MIRRORS: raise
                    ident,ver=MIRRORS[rid]
                    result["mirror"]="https://modrinth.com/mod/"+ident
                    result["candidate"]=mr(row,ident,ver)
        result["status"]="candidate"
    except Exception as exc:
        result["status"]="unresolved"
        result["reason"]=f"HTTP {exc.code}" if isinstance(exc,HTTPError) else (str(exc) if isinstance(exc,ValueError) else type(exc).__name__)
    return result


def required_libraries(results, rows):
    # Only dependencies explicitly declared by an approved tech/infrastructure candidate.
    # Return reviewable candidate rows; actual promotion requires integration writer.
    known = {r["candidate"]["project_id"] for r in results if r.get("candidate",{}).get("provider")=="modrinth"}
    known |= {r.get("provider_project_id") for r in rows if r["status"]=="pinned"}
    ids={r["id"] for r in rows}
    parent_ids={r["id"] for r in rows if r.get("status")=="approved" and r.get("targeted_inclusion")}
    pending=[r for r in results if r["id"] in parent_ids and r.get("candidate",{}).get("provider")=="modrinth"]
    extra=[]
    while pending and len(extra)<50:
        parent=pending.pop(0)
        for dep in parent["candidate"].get("dependencies",[]):
            if dep.get("dependency_type")!="required":continue
            pid,vid=dep.get("project_id"),dep.get("version_id")
            if not pid or pid in known:continue
            known.add(pid)
            try:
                candidate=mr({},pid,vid)
                proj=api("https://api.modrinth.com/v2/project/"+pid)
                slug=proj["slug"]
                if slug in ids: raise ValueError("existing manifest ID requires reconciliation")
                # Declared provider dependency, not a separately chosen gameplay feature.
                rid="dep-"+slug
                if rid in ids: raise ValueError("duplicate dependency row")
                ids.add(rid)
                entry={"id":rid,"name":proj["title"],"status":"approved","category":"required-library","targeted_inclusion":True,"selection_state":"targeted","project_url":"https://modrinth.com/mod/"+pid,"packwiz_installed":False,"selection_source":"Required provider dependency of "+parent["id"],"notes":"Dependency only; provider-declared closure, runtime QA pending."}
                result={"id":rid,"status":"candidate","candidate":candidate,"dependency_row":entry}
                extra.append(result);pending.append(result)
                print("DEPENDENCY_CANDIDATE",rid,pid,"required by",parent["id"])
            except Exception as exc:
                print("DEPENDENCY_UNRESOLVED",pid,type(exc).__name__,str(exc))
    return extra

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    rows=json.loads((ROOT/"manifest/mods.json").read_text())["mods"]
    donor_rows={}
    try:
        donor_pack=tomllib.loads(get(DONOR_ROOT+"/pack.toml").decode())
        current_pack=tomllib.loads((ROOT/"pack.toml").read_text())
        if donor_pack["versions"]==current_pack["versions"]:
            donor_rows={r["id"]:r for r in api(DONOR_ROOT+"/manifest/mods.json")["mods"] if r.get("enabled_in_pack") and r.get("packwiz_slug")}
    except Exception as exc:
        print("Donor lookup unavailable:",type(exc).__name__)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(lambda row: inspect(row,donor_rows,os.environ.get("CF_API_KEY")),rows))
    results.extend(required_libraries(results, rows))
    counts={}
    for row in results:
        counts[row["status"]]=counts.get(row["status"],0)+1
        if row.get("status")=="candidate":
            c=row["candidate"]
            print("CANDIDATE",row["id"],c["provider"],c.get("version_id",c.get("file_id")))
            if c["provider"]=="curseforge": print("CF_REVIEW",json.dumps({"id":row["id"],"candidate":c,"donor_side":row.get("donor_side"),"donor_hash":row.get("donor_hash")},separators=(",",":")))
            else: print("MR_REVIEW",json.dumps({"id":row["id"],"license":c.get("license",{}).get("id"),"version":c["version"],"project":c["project_id"]},separators=(",",":")))
        elif row.get("status")=="unresolved":
            print("UNRESOLVED",row["id"],row["reason"],"donor="+str("donor_candidate" in row))
    args.output.write_text(json.dumps({"schema":1,"counts":counts,"rows":results},indent=2)+"\n")
    print("Metadata-only census",counts,"donor candidates",sum("donor_candidate" in r for r in results))
if __name__=="__main__": main()
