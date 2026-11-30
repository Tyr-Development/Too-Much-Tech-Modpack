#!/usr/bin/env python3
"""Scoped renderer regression: metadata + two exact JARs, not a full client build."""
import io,json,tomllib,zipfile
from download_pinned_mods import pins,fetch,ROOT
from audit_target_metadata import api
rows=list(pins(ROOT))
assert not any("embeddium" in m["filename"].lower() for m,u in rows)
assert sum("sodium-neoforge-" in m["filename"].lower() for m,u in rows)==1
# Inspect provider-declared reverse dependencies across the full reviewed roster.
review=json.loads((ROOT/"active-pin-review.json").read_text())
assert review["counts"]["unknown"]==0
for r in review["rows"]:
    for d in r.get("dependencies",[]):
        if d.get("project_id") in {"sk9rgfiA","AANobbMI"} or d.get("modId") in {908741,394468}:
            print("RENDERER_DEP",r["filename"],json.dumps(d,sort_keys=True))
            assert not (d.get("project_id")=="sk9rgfiA" and d.get("dependency_type")=="required")
            assert not (d.get("modId")==908741 and d.get("relationType")==3)
for m,u in rows:
    if m["filename"].startswith(("sodium-neoforge-","veil-neoforge-")):
        data=fetch(m,u)
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            assert "META-INF/neoforge.mods.toml" in z.namelist()
            spec=tomllib.loads(z.read("META-INF/neoforge.mods.toml").decode())
            print("RENDERER_JAR",m["filename"],json.dumps(spec.get("dependencies",{}),sort_keys=True))
            if m["filename"].startswith("veil-"):
                for d in spec.get("dependencies",{}).get("veil",[]):
                    if d["modId"] in {"sodium","embeddium"}:print("VEIL_RENDERER_CONTRACT",json.dumps(d,sort_keys=True))
print("RENDERER_SCOPED_PASS (metadata and exact JAR hashes; no client launch)")
