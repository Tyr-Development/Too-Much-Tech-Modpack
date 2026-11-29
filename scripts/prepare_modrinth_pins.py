#!/usr/bin/env python3
"""Prepare exact Modrinth Packwiz metadata; no JAR downloads or Minecraft boot."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import tomllib
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
IDENT = re.compile(r"^[A-Za-z0-9]{8}$")
SHA1 = re.compile(r"^[0-9a-f]{40}$")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def get_version(version_id):
    if not IDENT.fullmatch(version_id):
        raise ValueError("invalid Modrinth version ID")
    req = Request("https://api.modrinth.com/v2/version/" + version_id,
                  headers={"User-Agent": "heatwaveqc/Too-Much-Tech-Modpack (metadata preflight)"})
    with urlopen(req, timeout=30) as response:
        return json.load(response)

def quote(value):
    return json.dumps(value, ensure_ascii=True)

def resolve(row, data, minecraft, loader):
    if data.get("id") != row["version_id"] or data.get("project_id") != row["project_id"]:
        raise ValueError("provider identity mismatch: " + row["id"])
    if minecraft not in data.get("game_versions", []) or loader not in data.get("loaders", []):
        raise ValueError("unsupported game/loader: " + row["id"])
    if data.get("version_number") != row["version"]:
        raise ValueError("version mismatch: " + row["id"])
    if data.get("version_type") != row["release_channel"]:
        raise ValueError("release channel mismatch: " + row["id"])
    files = data.get("files", [])
    primary = [f for f in files if f.get("primary")]
    if len(primary) != 1:
        raise ValueError("expected exactly one primary file: " + row["id"])
    f = primary[0]
    filename, url = f["filename"], f["url"]
    if Path(filename).name != filename or "\\" in filename or not filename.endswith(".jar"):
        raise ValueError("unsafe or non-JAR filename")
    u = urlsplit(url)
    if u.scheme != "https" or u.netloc != "cdn.modrinth.com":
        raise ValueError("unexpected download origin")
    checksum = f["hashes"]["sha1"]
    if not SHA1.fullmatch(checksum):
        raise ValueError("missing or invalid provider hash")
    lines = [
        "name = " + quote(row["name"]),
        "filename = " + quote(filename),
        'side = "both"', "",
        "[download]", "url = " + quote(url), 'hash-format = "sha1"',
        "hash = " + quote(checksum), "",
        "[update.modrinth]", "mod-id = " + quote(row["project_id"]),
        "version = " + quote(row["version_id"]), "",
    ]
    return "\n".join(lines).encode(), filename

def plan(root, fetch=get_version):
    pack_path = root / "pack.toml"
    index_path = root / "index.toml"
    register_path = root / "manifest/mods.json"
    pack_text = pack_path.read_text()
    pack = tomllib.loads(pack_text)
    index_raw = index_path.read_bytes()
    index = tomllib.loads(index_raw.decode())
    if pack["index"]["hash"] != digest(index_raw) or index["hash-format"] != "sha256":
        raise ValueError("existing Packwiz index does not match its lock")
    register = json.loads(register_path.read_text())
    requests = json.loads((root / "manifest/sandbox-pin-requests.json").read_text())["mods"]
    by_id = {m["id"]: m for m in register["mods"]}
    pinned = {m.get("provider_project_id"): m.get("provider_version_id") for m in register["mods"] if m["status"] == "pinned" and m.get("provider_project_id")}
    proposed = dict(pinned)
    data_by_id = {}
    for row in requests:
        ident = row["id"]
        if not SLUG.fullmatch(ident) or not all(IDENT.fullmatch(row[k]) for k in ("project_id", "version_id")):
            raise ValueError("unsafe request identity")
        entry = by_id[ident]
        if entry["status"] not in {"approved", "pinned"} or not entry.get("targeted_inclusion"):
            raise ValueError("not owner-approved: " + ident)
        if entry.get("provider_project_id") != row["project_id"] or entry.get("provider_version_id") != row["version_id"]:
            raise ValueError("request differs from approved provider identity: " + ident)
        if row["project_id"] in proposed and proposed[row["project_id"]] != row["version_id"]:
            raise ValueError("conflicting project versions")
        proposed[row["project_id"]] = row["version_id"]
        data_by_id[ident] = fetch(row["version_id"])
    outputs = {}
    existing = {f["file"]: f for f in index.get("files", [])}
    names = set()
    for row in requests:
        data = data_by_id[row["id"]]
        for dep in data.get("dependencies", []):
            kind, project, version = dep.get("dependency_type"), dep.get("project_id"), dep.get("version_id")
            if kind == "required" and not ((project in proposed and (not version or proposed[project] == version)) or (not project and version and version in proposed.values())):
                raise ValueError("unresolved required dependency: " + repr(dep))
            if kind == "incompatible" and (project in proposed or (version and version in proposed.values())):
                raise ValueError("incompatible dependency: " + repr(dep))
        content, filename = resolve(row, data, pack["versions"]["minecraft"], "neoforge")
        if filename in names:
            raise ValueError("duplicate JAR filename")
        names.add(filename)
        rel = "mods/" + row["id"] + ".pw.toml"
        if rel in existing:
            if existing[rel]["hash"] != digest(content) or (root / rel).read_bytes() != content:
                raise ValueError("existing pin differs; explicit reconciliation required")
        else:
            if (root / rel).exists():
                raise ValueError("unindexed existing file: " + rel)
            outputs[rel] = content
            index_raw += ("\n[[files]]\nfile = " + quote(rel) + "\nhash = " + quote(digest(content)) + "\nmetafile = true\n").encode()
        by_id[row["id"]].update(status="pinned", version=row["version"], packwiz_file=rel, packwiz_installed=True)
    new_pack, n = re.subn(r'(?m)^hash = "[0-9a-f]{64}"$', 'hash = "' + digest(index_raw) + '"', pack_text)
    if n != 1:
        raise ValueError("ambiguous pack index hash")
    outputs.update({"index.toml": index_raw, "pack.toml": new_pack.encode(),
                    "manifest/mods.json": (json.dumps(register, indent=2, ensure_ascii=False) + "\n").encode()})
    return outputs

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--apply", action="store_true", help="write reviewed metadata to the current checkout; no JARs")
    p.add_argument("--root", type=Path, default=ROOT)
    args = p.parse_args()
    outputs = plan(args.root)
    for rel, data in outputs.items():
        print(digest(data), rel)
    if args.apply:
        for rel, data in outputs.items():
            path = args.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    else:
        print("PREVIEW ONLY; no files written")

if __name__ == "__main__":
    main()
