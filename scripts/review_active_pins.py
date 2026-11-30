#!/usr/bin/env python3
"""Read-only exact indexed provider identity/hash/version audit; never download JARs."""
import argparse,json,os,tomllib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from audit_target_metadata import api,cf,MC,LOADER
from download_pinned_mods import GITHUB_ASSETS
from urllib.error import HTTPError
ROOT=Path(__file__).resolve().parents[1]
def inspect(entry):
    path=entry["file"];m=tomllib.loads((ROOT/path).read_text());d=m["download"];u=m.get("update",{})
    result={"path":path,"filename":m["filename"],"side":m["side"],"decision":"hold exact reviewed pin"}
    try:
        if "modrinth" in u:
            p=u["modrinth"];v=api("https://api.modrinth.com/v2/version/"+p["version"])
            assert v["project_id"]==p["mod-id"] and MC in v["game_versions"] and LOADER in v["loaders"]
            f=next(x for x in v["files"] if x["filename"]==m["filename"])
            assert f["hashes"][d["hash-format"]].lower()==d["hash"].lower()
            result.update(status="verified",dependencies=v.get("dependencies",[]),version=v["version_number"])
        elif "curseforge" in u:
            p=u["curseforge"];key=os.environ.get("CF_API_KEY")
            if not key:raise ValueError("missing CURSEFORGE_API_KEY")
            v=cf({},str(p["project-id"]),str(p["file-id"]),key)
            assert v["filename"]==m["filename"] and v["download_available"] and v["allow_distribution"]
            assert next(x["value"] for x in v["hashes"] if x["algo"]==1).lower()==d["hash"].lower()
            result.update(status="verified",dependencies=v["dependencies"],version=v["filename"])
        elif d.get("url") in {a["url"] for a in GITHUB_ASSETS.values()}:
            gh=next(a for a in GITHUB_ASSETS.values() if a["url"]==d["url"]);release=api(gh["api"])
            assert any(a["name"]==m["filename"] and a["browser_download_url"]==d["url"] and a["digest"]=="sha256:"+d["hash"] for a in release["assets"])
            result.update(status="verified",version=m["filename"])
        else:raise ValueError("unrecognized provider")
    except Exception as exc:
        result["status"]="unknown";result["reason"]=f"HTTP {exc.code}" if isinstance(exc,HTTPError) else type(exc).__name__
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True);args=p.parse_args()
    entries=[e for e in tomllib.loads((ROOT/"index.toml").read_text()).get("files",[]) if e.get("metafile") and e["file"].startswith("mods/")]
    with ThreadPoolExecutor(max_workers=6) as pool:results=list(pool.map(inspect,entries))
    for r in results:
        if r["status"]!="verified":print("PIN_UNKNOWN",r["path"],r.get("reason"))
    counts={k:sum(r["status"]==k for r in results) for k in ("verified","unknown")}
    print("ACTIVE_PIN_REVIEW",json.dumps(counts))
    args.output.write_text(json.dumps({"counts":counts,"rows":results},indent=2)+"\n")
if __name__=="__main__":main()
