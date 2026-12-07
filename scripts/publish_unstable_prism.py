#!/usr/bin/env python3
"""Publish only a verified, owner-authorized, already-built Prism QA artifact.
No game boot, code execution from ZIP, downloads of third-party mods, or stable promotion.
"""
from __future__ import annotations
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import time
import zipfile

REPO = "Tyr-Development/Too-Much-Tech-Modpack"
REPO_ID = 1465876972
# Only the two previously verified immutable pre-transfer artifacts use the legacy raw URL.
LEGACY_REPO = "heatwaveqc/Too-Much-Tech-Modpack"
LEGACY_SNAPSHOTS = {46442383321: "2c242bfbf6b26265240e0010f756cb8afd10c20f", 46449899296: "f11861175d703733b86182be85dbf66a7b182b03"}

def installer_repo(run_id, snap):
    return LEGACY_REPO if LEGACY_SNAPSHOTS.get(int(run_id)) == snap else REPO

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = "Too-Much-Tech-Experimental-Prism"
FIXED = "Too-Much-Tech-Unstable.zip"
LEGACY_FIXED = FIXED
TITLE = "Too Much Tech — latest unstable QA (test worlds only)"
RELEASE = "unstable"
SHA = r"[0-9a-f]{40}"
LABEL = r"QA run ([0-9]+) attempt ([0-9]+) snapshot (" + SHA + r")"

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def gh(*args):
    result = subprocess.run(["gh", *args], check=True, stdout=subprocess.PIPE)
    return result.stdout

def api(path, *args):
    return json.loads(gh("api", f"repos/{REPO}/{path}", *args))

def read_run(run_id):
    require(re.fullmatch(r"[0-9]+", str(run_id)), "Invalid source run ID")
    run = api(f"actions/runs/{run_id}")
    require(run["repository"]["id"] == REPO_ID and run["head_repository"]["id"] == REPO_ID and run["id"] == int(run_id) and run["status"] == "completed" and run["conclusion"] == "success"
            and run["event"] == "workflow_dispatch" and run["head_branch"] == "test/full-integration"
            and run["path"].split("@")[0] == ".github/workflows/sandbox-smoke.yml"
            and run["run_attempt"] == 1, "Source is not a successful authorized TMT QA run")
    snap = run["head_sha"]
    require(re.fullmatch(SHA, snap), "Invalid immutable commit")
    jobs = api(f"actions/runs/{run_id}/attempts/1/jobs?per_page=100")["jobs"]
    matches = [j for j in jobs if j["name"] == "smoke" and j["conclusion"] == "success"]
    require(len(matches) == 1, "No unique passing smoke job")
    steps = {s["name"]:s["conclusion"] for s in matches[0]["steps"]}
    for name in ("Verify owner-approved SHA and scope", "Quick checks", "Record exact source and pinned roster",
                 "Disposable assembly and server boot", "Obtain official packwiz bootstrap and produce Prism QA instance",
                 "Upload direct-import Prism instance"):
        require(steps.get(name) == "success", "Missing successful evidence: "+name)
    matches = [a for a in api(f"actions/runs/{run_id}/artifacts?per_page=100")["artifacts"]
               if a["name"] == ARTIFACT and not a["expired"]]
    require(len(matches) == 1, "No unique unexpired Prism artifact")
    artifact = matches[0]
    require(artifact["workflow_run"]["repository_id"] == REPO_ID and artifact["workflow_run"]["id"] == int(run_id) and artifact["workflow_run"]["head_sha"] == snap
            and re.fullmatch(r"sha256:[a-f0-9]{64}", artifact.get("digest","") or ""), "Missing verified source artifact digest")
    return run, 1, snap, artifact

def download(artifact, destination):
    # curl strips auth on cross-host redirects; never use --location-trusted.
    subprocess.run(["curl","--fail","--silent","--show-error","--location",
                    "--retry","2","--header","Authorization: Bearer "+os.environ["GH_TOKEN"],
                    "--header","Accept: application/vnd.github+json",
                    "--output",str(destination),
                    f"https://api.github.com/repos/{REPO}/actions/artifacts/{int(artifact['id'])}/zip"], check=True)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    require("sha256:"+digest == artifact["digest"], "Artifact digest does not match GitHub")
    return digest

def validate_zip(path, snap, run_id, attempt):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        allowed = {"instance.cfg","mmc-pack.json","BUILD-MANIFEST.json","INSTALL-AND-TEST.txt",
                   "minecraft/packwiz-installer-bootstrap.jar"}
        require(len(names) == len(set(names)) and set(names) == allowed, "Unexpected or duplicate Prism files")
        require(sum(x.file_size for x in z.infolist()) < 2_000_000, "Unexpected archive size")
        meta = json.loads(z.read("BUILD-MANIFEST.json"))
        require(meta["source_commit"] == snap and meta["stable"] is False and meta["client_tested"] is False, "Wrong source or channel")
        require(meta["versions"] == {"minecraft":"1.21.1","neoforge":"21.1.265"}, "Wrong game or loader")
        mmc = json.loads(z.read("mmc-pack.json"))
        require(mmc == {"formatVersion":1,"components":[{"uid":"net.minecraft","version":"1.21.1","important":True},{"uid":"net.neoforged","version":"21.1.265"}]}, "Unexpected Prism components")
        expected = '[General]\nInstanceType=OneSix\nname=Too Much Tech - Experimental Sandbox\nOverrideCommands=true\nPreLaunchCommand="$INST_JAVA" -jar packwiz-installer-bootstrap.jar -s client https://raw.githubusercontent.com/'+installer_repo(run_id,snap)+'/'+snap+'/pack.toml\nOverrideMemory=true\nMinMemAlloc=2048\nMaxMemAlloc=8192\n'
        require(z.read("instance.cfg").decode() == expected, "Unexpected launcher commands or floating commit")
        boot = z.read("minecraft/packwiz-installer-bootstrap.jar")
        require(len(boot) == 98989 and hashlib.sha256(boot).hexdigest() == meta["bootstrap_sha256"], "Bootstrap digest mismatch")
        rows = meta["client_pins"]
        require(len(rows)>0 and len({x["filename"].casefold() for x in rows})==len(rows), "Empty or duplicate client inventory")
        for x in rows:
            alg=x["hash_format"]
            require(alg in ("sha1","sha256","sha512") and re.fullmatch(r"[a-f0-9]{"+str(2*hashlib.new(alg).digest_size)+"}",x["hash"]) and x["side"] in ("both","client") and PurePosixPath(x["filename"]).name == x["filename"] and "\\" not in x["filename"] and x["filename"].endswith(".jar"), "Invalid client inventory")
        require(z.testzip() is None, "Bad archive CRC")
    return meta

def release_or_none():
    result = subprocess.run(["gh","api",f"repos/{REPO}/releases/tags/{RELEASE}"],capture_output=True)
    if result.returncode:
        require(b"HTTP 404" in result.stderr, "Cannot read rolling release")
        return None
    rel = json.loads(result.stdout)
    require(rel["tag_name"] == RELEASE and rel["prerelease"] and not rel["draft"] and not rel.get("immutable",False),
            "Refusing to edit a stable, draft, immutable or unexpected release")
    return rel

def current_asset(rel):
    if rel is None: return None
    matches = [a for a in rel["assets"] if a["name"] == FIXED]
    require(len(matches) <= 1, "Ambiguous rolling asset")
    return matches[0] if matches else None

def label_identity(asset):
    match = re.fullmatch(LABEL, asset.get("label") or "")
    require(match is not None, "Existing rolling asset lacks provenance label")
    return int(match[1]), int(match[2]), match[3]

def patch_asset(asset, name, label):
    result = api(f"releases/assets/{asset['id']}","-X","PATCH","-f","name="+name,"-f","label="+label)
    require(result["name"] == name and result["label"] == label,"Asset rename not confirmed")
    return result

def publish(run_id, attempt, snap, artifact, path, digest, meta):
    label = f"QA run {run_id} attempt {attempt} snapshot {snap}"
    identity = (int(run_id), int(attempt))
    rel = release_or_none()
    existing = current_asset(rel)
    if existing:
        old_identity = label_identity(existing)
        if old_identity[:2] >= identity:
            print("Fixed URL already points to this or a newer verified run; no publication.")
            return
    notes = (f"**TEST WORLDS ONLY — UNSTABLE, NOT STABLE OR CLIENT-ACCEPTED.**\n\n"
             f"Metadata-only Prism instance: no third-party mod JARs, personal preferences, saved worlds or API keys. Client provider downloads are not yet tested.\n\n"
             f"Latest published source: [run {run_id}](https://github.com/{REPO}/actions/runs/{run_id}), "
             f"frozen snapshot [{snap}](https://github.com/{REPO}/commit/{snap}).\n\n"
             f"Prism ZIP SHA-256: \`{digest}\`.\n"
             f"Download {FIXED}; older named assets are retained. The release tag is a channel anchor, "
             "not the current pack commit; every ZIP pins its actual immutable packwiz source.\n"
             "This does not publish a stable release or certify gameplay. Scope omissions are recorded in the source QA ledger.\n")
    if rel is None:
        gh("release","create",RELEASE,"--repo",REPO,"--target",snap,"--prerelease","--latest=false",
           "--title",TITLE,"--notes",notes)
        rel = release_or_none()
    staged_name = f"Too-Much-Tech-Unstable-{run_id}-{attempt}.zip"
    staged_file = path.with_name(staged_name)
    path.rename(staged_file)
    staged = next((a for a in rel["assets"] if a["name"] == staged_name),None)
    if staged is None:
        gh("release","upload",RELEASE,str(staged_file)+"#"+label,"--repo",REPO)
        rel = release_or_none()
        staged = next(a for a in rel["assets"] if a["name"] == staged_name)
    require(staged["state"] == "uploaded" and staged["digest"] == "sha256:"+digest and staged["size"] == staged_file.stat().st_size and staged["label"] == label, "Staged asset failed integrity/provenance check")
    existing = current_asset(rel)
    archived = None
    if existing:
        old_run, old_attempt, old_snap = label_identity(existing)
        require((old_run,old_attempt) < identity,"Newer asset appeared")
        archive_name = f"Too-Much-Tech-Unstable-{old_run}-{old_attempt}.zip"
        require(not any(a["name"] == archive_name for a in rel["assets"]), "Prior archive already exists; do not overwrite")
        archived = patch_asset(existing, archive_name, existing["label"])
    try:
        final = patch_asset(staged,FIXED,label)
        require(final["digest"] == "sha256:"+digest,"Fixed asset digest changed")
    except Exception:
        # If the server applied the rename despite a lost response, keep the new
        # verified fixed asset; otherwise restore the prior working asset name.
        cur = current_asset(release_or_none())
        if archived and cur is None:
            patch_asset(archived,existing["name"],archived["label"])
        raise
    gh("release","edit",RELEASE,"--repo",REPO,"--prerelease","--latest=false","--title",TITLE,"--notes",notes)
    verify_fixed(run_id,attempt,snap,"sha256:"+digest)
    print("PUBLISHED https://github.com/"+REPO+"/releases/download/unstable/"+FIXED)
    print("SHA-256 "+digest)

def latest_prism_run():
    # A successful server-only smoke is not a Prism candidate. Inspect actual
    # package/upload step conclusions before choosing the newest eligible run.
    runs = api("actions/workflows/sandbox-smoke.yml/runs?branch=test%2Ffull-integration&event=workflow_dispatch&status=success&per_page=100")["workflow_runs"]
    for run in sorted(runs,key=lambda r:r["id"],reverse=True):
        if not (run["status"]=="completed" and run["conclusion"]=="success" and run["event"]=="workflow_dispatch" and run["head_branch"]=="test/full-integration" and run["run_attempt"]==1 and run["path"].split("@")[0]==".github/workflows/sandbox-smoke.yml"):
            continue
        jobs=api(f"actions/runs/{run['id']}/attempts/1/jobs?per_page=100")["jobs"]
        matches=[j for j in jobs if j["name"]=="smoke" and j["conclusion"]=="success"]
        require(len(matches)==1,"No unique passing smoke job in successful run")
        steps={s["name"]:s["conclusion"] for s in matches[0]["steps"]}
        if steps.get("Upload direct-import Prism instance") in (None,"skipped"):
            continue
        require(steps.get("Upload direct-import Prism instance")=="success","Unexpected Prism upload status")
        return str(run["id"])
    raise RuntimeError("No successful Prism run in reconciliation window")

def verify_fixed(run_id, attempt, snap, digest, download_bytes=True):
    # Verify the public fixed-name asset independently of upload/rename response.
    rel=release_or_none()
    asset=current_asset(rel)
    require(asset is not None and asset["state"]=="uploaded","Fixed asset missing")
    require(label_identity(asset)==(int(run_id),attempt,snap),"Fixed asset provenance mismatch")
    require(asset["digest"]==digest,"Fixed asset digest mismatch")
    if download_bytes:
        with tempfile.TemporaryDirectory(prefix="tmt-public-verify-") as tmp:
            dest=Path(tmp)/FIXED
            subprocess.run(["curl","--fail","--silent","--show-error","--location","--retry","2","--header","Cache-Control: no-cache","--output",str(dest),f"https://github.com/{REPO}/releases/download/{RELEASE}/{FIXED}"],check=True)
            require("sha256:"+hashlib.sha256(dest.read_bytes()).hexdigest()==digest,"Public fixed URL serves wrong bytes")
            validate_zip(dest,snap,run_id,attempt)
            # The existing ZIP must remain usable after ownership transfer:
            # raw.githubusercontent.com redirects are not assumed.
            canonical = Path(tmp)/"canonical-pack.toml"
            embedded = Path(tmp)/"embedded-pack.toml"
            source = installer_repo(run_id,snap)
            def raw_pack(repo, target):
                subprocess.run(["curl","--fail","--silent","--show-error","--location","--retry","2","--output",str(target),f"https://raw.githubusercontent.com/{repo}/{snap}/pack.toml"],check=True)
            raw_pack(REPO,canonical)
            require(canonical.stat().st_size > 0,"Empty canonical immutable pack file")
            if source != REPO:
                raw_pack(source,embedded)
                require(embedded.read_bytes()==canonical.read_bytes(),"Legacy installer URL serves different pack bytes")
            print("INSTALLER_SOURCE_VERIFIED",source,snap)
    print("FIXED_URL_VERIFIED",run_id,snap,digest)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    seed = json.loads((ROOT/"manifest/unstable-publication-seed.json").read_text())
    source_run = os.environ.get("SOURCE_RUN")
    reconcile = os.environ.get("RECONCILE_LATEST") == "1"
    require(not (source_run and reconcile),"Ambiguous publication source")
    run_id = source_run or (latest_prism_run() if reconcile else str(seed["run_id"]))
    run, attempt, snap, artifact = read_run(run_id)
    if not source_run and not reconcile:
        require((attempt,snap,artifact["id"],artifact["digest"]) ==
                (seed["attempt"],seed["snapshot"],seed["artifact_id"],seed["digest"]), "Seed identity changed")
    if not args.check:
        existing = current_asset(release_or_none())
        if existing and label_identity(existing)[:2] > (int(run_id),attempt):
            print("Publication already newer; no changes")
            return
        if existing and label_identity(existing)[:2] == (int(run_id),attempt):
            verify_fixed(run_id,attempt,snap,artifact["digest"])
            print("Publication already current; verified fixed URL")
            return
    with tempfile.TemporaryDirectory(prefix="tmt-unstable-") as tmp:
        path = Path(tmp)/FIXED
        digest = download(artifact,path)
        meta = validate_zip(path,snap,run_id,attempt)
        print(f"VERIFIED run {run_id}, snapshot {snap}, artifact {artifact['id']}, {len(meta['client_pins'])} client pins, sha256 {digest}")
        if not args.check:
            publish(run_id,attempt,snap,artifact,path,digest,meta)
        else:
            print("CHECK ONLY — no release or tag writes")
if __name__ == "__main__":
    main()
