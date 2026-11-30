#!/usr/bin/env python3
"""Resolve approved CurseForge candidates and declared required libraries.
Metadata only, no binary downloads, no secret-bearing URLs persisted.
"""
import argparse,hashlib,json,os,re,tomllib
from pathlib import Path
from audit_target_metadata import cf,api
from plan_sandbox_pins import q,sha
from download_pinned_mods import GITHUB_ASSETS

ROOT=Path(__file__).resolve().parents[1]
# Independently known cross-provider identities of already indexed projects.
# Verify canonical slug from CF numeric endpoint before accepting alias.
ALIASES={
  328085:("create","create"),388172:("geckolib","geckolib"),
  419699:("dep-architectury-api","architectury-api"),
  570073:("dep-resourceful-lib","resourceful-lib"),
  714059:("dep-resourceful-config","resourceful-config"),
  1028211:("dep-common-storage-lib","common-storage-lib"),
  287342:("dep-titanium","titanium"),
  531761:("dep-balm","balm"),
  306770:("patchouli","patchouli"),
  238222:("jei","jei"),
  637808:("brewin-and-chewin","brewin-and-chewin"),
  348521:("dep-cloth-config","cloth-config"),
  309927:("dep-curios","curios")
}
# Only shared provider-required dependencies, not optional add-ons.
# TMT owns final review of newly required gameplay-bearing dependencies.
SIDE_CLIENT={"keysets","better-advancements","enchantment-descriptions","inventory-tweaks-refoxed","keybind-bundles","oracle-index","more-overlays-updated"}
SIDE_SERVER={"simple-backups","spark"}
def main():
    p=argparse.ArgumentParser();p.add_argument("census",type=Path);p.add_argument("--output",type=Path,required=True);args=p.parse_args()
    key=os.environ.get("CF_API_KEY")
    if not key:raise SystemExit("Missing CURSEFORGE_API_KEY")
    reg=json.loads((ROOT/"manifest/mods.json").read_text());rows={r["id"]:r for r in reg["mods"]}
    index=(ROOT/"index.toml").read_text();pack=(ROOT/"pack.toml").read_text()
    assert tomllib.loads(pack)["index"]["hash"]==sha(index)
    pinned={}; names=set(); ids=set(rows)
    for entry in tomllib.loads(index).get("files",[]):
        if not entry.get("metafile"):continue
        m=tomllib.loads((ROOT/entry["file"]).read_text());names.add(m["filename"])
        c=m.get("update",{}).get("curseforge")
        if c:pinned[c["project-id"]]=c["file-id"]
    for pid,(rid,slug) in ALIASES.items():
        if rows.get(rid,{}).get("status")!="pinned":continue
        try:
            project=api(f"https://api.curseforge.com/v1/mods/{pid}",{"x-api-key":key})["data"]
            if project["id"]==pid and project["slug"]==slug:pinned[pid]="cross-provider identity"
        except Exception: pass
    print("CF_EXISTING_IDENTITIES",json.dumps(pinned,separators=(",",":")))
    candidates={};blocked={};project_to_id={};extra={}
    data=json.loads(args.census.read_text())
    for item in data["rows"]:
        rid=item["id"];c=item.get("candidate",{})
        if c.get("provider")!="curseforge" or rows.get(rid,{}).get("status")!="approved":continue
        gh=GITHUB_ASSETS.get(rid)
        if gh:
            release=api(gh["api"]);assert any(a["name"]==gh["name"] and a["browser_download_url"]==gh["url"] and a["digest"]=="sha256:"+gh["sha"] for a in release["assets"])
            if c["filename"]!=gh["name"]:blocked[rid]="GitHub/CF filename mismatch";continue
            c={**c,"github_asset":gh}
        if not gh and (not c["allow_distribution"] or not c["download_available"]):
            blocked[rid]="provider does not permit third-party download";continue
        if c["project_id"] in pinned or c["project_id"] in project_to_id:
            blocked[rid]="duplicate provider project";continue
        candidates[rid]=c;project_to_id[c["project_id"]]=rid
    if rows.get("keysets",{}).get("status")=="approved":
        gh=GITHUB_ASSETS["keysets"];release=api(gh["api"]);assert any(a["name"]==gh["name"] and a["browser_download_url"]==gh["url"] and a["digest"]=="sha256:"+gh["sha"] for a in release["assets"])
        candidates["keysets"]={"project_id":-1,"file_id":0,"filename":gh["name"],"hashes":[],"dependencies":[],"github_asset":gh}
    # Resolve numeric required deps only, with hard cap and explicit dependency provenance.
    pending=list(candidates);attempted=set()
    while pending:
        rid=pending.pop(0);c=candidates[rid]
        for d in c["dependencies"]:
            if d["relationType"]!=3:continue
            pid=d["modId"]
            if pid in pinned or pid in project_to_id or pid in attempted:continue
            attempted.add(pid)
            if len(attempted)>60:raise ValueError("dependency resolution limit")
            try:
                project=api(f"https://api.curseforge.com/v1/mods/{pid}",{"x-api-key":key})["data"]
                slug=project["slug"]
                # Match existing approved target by canonical URL or exact provider ID.
                matches=[r for r in rows.values() if r.get("provider_project_id")==pid or r["project_url"].split("/mc-mods/")[-1].split("/")[0] in {slug,str(pid)}]
                if matches:
                    if len(matches)!=1 or matches[0]["status"]!="approved":raise ValueError("existing target requires reconciliation")
                    new=matches[0]["id"]
                else:
                    new="dep-cf-"+slug
                    if new in ids:raise ValueError("duplicate dependency slug")
                item=cf({},str(pid),None,key)
                if not item["allow_distribution"] or not item["download_available"]:raise ValueError("provider restricts download")
                if not matches:
                    extra[new]={"id":new,"name":project["name"],"category":"required-library","status":"approved","targeted_inclusion":True,"selection_state":"targeted","project_url":project["links"]["websiteUrl"],"packwiz_installed":False,"selection_source":"Required CurseForge dependency of "+rid,"notes":"Provider-required only; private QA, runtime not tested."}
                    ids.add(new)
                candidates[new]=item;project_to_id[pid]=new;pending.append(new)
                print("CF_DEP",new,pid,"required by",rid)
            except Exception as exc:print("CF_DEP_BLOCKED",pid,type(exc).__name__)
    # Prune unresolved or incompatible closure. Provider relation 5 is incompatible.
    for rid,c in list(candidates.items()):
        name=c["filename"]
        h=next((x["value"] for x in c["hashes"] if x["algo"]==1),"")
        if Path(name).name!=name or "\\" in name or not name.endswith(".jar") or (not c.get("github_asset") and not re.fullmatch("[0-9a-fA-F]{40}",h)) or name in names:
            blocked[rid]="unsafe/duplicate filename or missing SHA1";del candidates[rid]
        else:names.add(name)
    while True:
        selected=set(pinned)|{c["project_id"] for c in candidates.values()}
        rejects={}
        for rid,c in candidates.items():
            for d in c["dependencies"]:
                if d["relationType"]==3 and d["modId"] not in selected:rejects[rid]="missing required CF project "+str(d["modId"])
                if d["relationType"]==5 and d["modId"] in selected:rejects[rid]="incompatible CF project "+str(d["modId"])
        if not rejects:break
        for rid,reason in rejects.items():blocked[rid]=reason;del candidates[rid]
    # Remove orphan new libraries whose parent was rejected, including transitively.
    while True:
        required={d["modId"] for c in candidates.values() for d in c["dependencies"] if d["relationType"]==3}
        orphan=[rid for rid,c in candidates.items() if rid in extra and c["project_id"] not in required]
        if not orphan:break
        for rid in orphan:del candidates[rid];blocked[rid]="orphan dependency"
    files={};records={}
    donor={i["id"]:i.get("donor_side") for i in data["rows"]}
    for rid,c in sorted(candidates.items()):
        row=rows.get(rid) or extra[rid]
        rel="mods/"+rid+".pw.toml"
        if (ROOT/rel).exists():raise ValueError("would overwrite "+rel)
        h=next((x["value"].lower() for x in c["hashes"] if x["algo"]==1),"")
        # Known UI-only targets and exact donor sides; gameplay and required libraries both pending actual server validation.
        side=donor.get(rid) or ("client" if rid in SIDE_CLIENT else "server" if rid in SIDE_SERVER else "both")
        content="\n".join(["name = "+q(row["name"]),"filename = "+q(c["filename"]),"side = "+q(side),"","[download]",'hash-format = "sha1"',"hash = "+q(h),'mode = "metadata:curseforge"',"","[update.curseforge]","file-id = "+str(c["file_id"]),"project-id = "+str(c["project_id"]),""])
        if c.get("github_asset"):
            gh=c["github_asset"];content="\n".join(["name = "+q(row["name"]),"filename = "+q(gh["name"]),"side = "+q(side),"","[download]","url = "+q(gh["url"]),'hash-format = "sha256"',"hash = "+q(gh["sha"]),""])
        files[rel]=content
        index+="\n[[files]]\nfile = "+q(rel)+"\nhash = "+q(sha(content))+"\nmetafile = true\n"
        records[rid]={**extra.get(rid,{}),"status":"pinned","packwiz_installed":True,"packwiz_file":rel,"version":c["filename"][:-4],"provider_project_id":c["project_id"],"provider_file_id":c["file_id"],"declared_dependencies":c["dependencies"],"provider_license":"original provider download permitted; redistribution review pending","distribution_review_pending":True,"runtime_tested":False}
        if c.get("github_asset"):
            records[rid]["provider_license"]="Publisher GitHub release; private QA download only; distribution review pending"
            records[rid]["provider_asset_url"]=c["github_asset"]["url"]
            if rid=="keysets":records[rid].pop("provider_project_id");records[rid].pop("provider_file_id")
    pack,n=re.subn(r'(?m)^hash = "[0-9a-f]{64}"$',"hash = "+q(sha(index)),pack);assert n==1
    files["pack.toml"]=pack;files["index.toml"]=index
    result={"records":records,"files":files,"blocked":blocked}
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    for rid,reason in blocked.items():print("CF_BLOCKED",rid,reason)
    for rid,record in records.items():print("CF_PIN_RECORD",json.dumps([rid,record],separators=(",",":")))
    for path,content in files.items():print("CF_PIN_CONTENT",json.dumps([path,content],separators=(",",":")))
    print("CF_PIN_PREVIEW_COUNT",len(records))
if __name__=="__main__":main()
