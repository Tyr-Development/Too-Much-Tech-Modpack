#!/usr/bin/env python3
"""Build a metadata-only single-level Prism instance; never ship provider credentials or mod binaries."""
import hashlib,json,re,sys,tomllib,zipfile
from pathlib import Path
from download_pinned_mods import pins
ROOT=Path(__file__).resolve().parents[1]
def main(bootstrap,target,commit):
    assert re.fullmatch("[0-9a-f]{40}",commit)
    b=Path(bootstrap).read_bytes();assert len(b)==98989 and zipfile.is_zipfile(bootstrap)
    target=Path(target);target.mkdir(parents=True,exist_ok=False)
    mc=target/"minecraft";mc.mkdir()
    p=tomllib.loads((ROOT/"pack.toml").read_text());vers=p["versions"]
    (target/"instance.cfg").write_text('[General]\nInstanceType=OneSix\nname=Too Much Tech - Experimental Sandbox\nOverrideCommands=true\nPreLaunchCommand="$INST_JAVA" -jar packwiz-installer-bootstrap.jar -s client https://raw.githubusercontent.com/Tyr-Development/Too-Much-Tech-Modpack/'+commit+'/pack.toml\nOverrideMemory=true\nMinMemAlloc=2048\nMaxMemAlloc=8192\n')
    (target/"mmc-pack.json").write_text(json.dumps({"formatVersion":1,"components":[{"uid":"net.minecraft","version":vers["minecraft"],"important":True},{"uid":"net.neoforged","version":vers["neoforge"]}]},indent=2))
    (mc/"packwiz-installer-bootstrap.jar").write_bytes(b)
    mods=[{"filename":m["filename"],"side":m["side"],"hash":m["download"]["hash"],"hash_format":m["download"]["hash-format"]} for m,_ in pins(ROOT) if m["side"] in {"both","client"}]
    (target/"BUILD-MANIFEST.json").write_text(json.dumps({"source_commit":commit,"versions":vers,"client_pins":mods,"bootstrap_sha256":hashlib.sha256(b).hexdigest(),"client_tested":False,"stable":False},indent=2))
    (target/"INSTALL-AND-TEST.txt").write_text("Import this single-level ZIP in Prism Launcher. Use Java 21, fresh disposable world only. First launch uses packwiz and official provider downloads; restricted or changed provider access may require manual downloads through the official launcher. No CI credential or third-party binary included. Server smoke is not client launch acceptance. No existing saves. Experimental sandbox, not Stable.\n")
    print("PRISM PACKAGED",len(mods),"client pins; source",commit)
if __name__=="__main__":main(*sys.argv[1:])
