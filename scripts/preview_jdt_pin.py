#!/usr/bin/env python3
"""Review-only promotion of the previously authenticated and hash-audited JDT original."""
import hashlib,json,re,tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def q(s):return json.dumps(s,ensure_ascii=True)
def plan(root):
    reg=json.loads((root/"manifest/mods.json").read_text())
    row=next(r for r in reg["mods"] if r["id"]=="just-dire-things")
    assert row["status"]=="approved" and row["targeted_inclusion"] and row["provider_file_id"]==7463040 and row["provider_project_id"]==1002348
    rel="mods/just-dire-things.pw.toml"
    index=(root/"index.toml").read_text()
    pack=(root/"pack.toml").read_text()
    assert tomllib.loads(pack)["index"]["hash"]==sha(index)
    assert rel not in {r["file"] for r in tomllib.loads(index).get("files",[])} and not (root/rel).exists()
    pin='name = "Just Dire Things"\nfilename = "justdirethings-1.5.7.jar"\nside = "both"\n\n[download]\nhash-format = "sha1"\nhash = "f0327d7d2f389020063849200a4128ac9dcb52da"\nmode = "metadata:curseforge"\n\n[update.curseforge]\nfile-id = 7463040\nproject-id = 1002348\n'
    index+="\n[[files]]\nfile = "+q(rel)+"\nhash = "+q(sha(pin))+"\nmetafile = true\n"
    pack,n=re.subn(r'(?m)^hash = "[0-9a-f]{64}"$',"hash = "+q(sha(index)),pack)
    assert n==1
    return {rel:pin,"index.toml":index,"pack.toml":pack}
if __name__=="__main__":
    for path,content in plan(ROOT).items():print("JDT_PIN_CONTENT",json.dumps([path,content],separators=(",",":")))
