#!/usr/bin/env python3
"""Merge the 5 bulk-batch fragments into data.json, preserving existing data exactly.

Bulk import, messy on purpose (oz: no hand-checking required):
imported families are marked status "imported" and the pre-existing
seed families are stamped "curated", so a reader can always tell
which parts of the graph were hand-checked. Every fragment is
assert-checked for id collisions and language conflicts before it
lands; swapped-out roots and messiest links reported by the workers
are collected and printed, not silently dropped.

One-off, already run, NOT idempotent (a re-run asserts on family
collisions). Paths are absolute workspace paths from before the
__file__-relative convention; kept as the provenance record.
"""
import json, glob, pathlib, collections
base_p = pathlib.Path("/home/hatch/workspace/etymology-explorer/data.json")
d = json.loads(base_p.read_text())
before_nodes = len(d["nodes"])
before_edges = len(d["edges"])
# existing families are curated
for f in d["families"]:
    f["status"] = "curated"
existing_ids = {n["id"] for n in d["nodes"]}
existing_eids = {e["id"] for e in d["edges"]}
existing_langs = {l["id"] for l in d["languages"]}
existing_fams = {f["id"] for f in d["families"]}
per_family = {}
swaps = {}
messiest = []
for fp in sorted(glob.glob("/home/hatch/workspace/etymology-explorer/import/family-*.json")):
    frag = json.loads(pathlib.Path(fp).read_text())
    for lang in frag.get("languages", []):
        if lang["id"] in existing_langs:
            assert next(l for l in d["languages"] if l["id"] == lang["id"]) == lang, f"language conflict {lang}"
        else:
            d["languages"].append(lang)
            existing_langs.add(lang["id"])
    for fam in frag["families"]:
        assert fam["id"] not in existing_fams, f"family collision {fam['id']}"
        assert fam.get("status") == "imported", f"family {fam['id']} not marked imported"
        d["families"].append(fam)
        existing_fams.add(fam["id"])
    for n in frag["nodes"]:
        assert n["id"] not in existing_ids, f"node collision {n['id']}"
        existing_ids.add(n["id"])
        per_family.setdefault(n["family_id"], [0, 0])[0] += 1
    d["nodes"].extend(frag["nodes"])
    for e in frag["edges"]:
        assert e["id"] not in existing_eids, f"edge collision {e['id']}"
        existing_eids.add(e["id"])
    d["edges"].extend(frag["edges"])
    # per-family edge counts: count by the from-node's family
    node_fam = {n["id"]: n["family_id"] for n in frag["nodes"]}
    for e in frag["edges"]:
        per_family[node_fam[e["from"]]][1] += 1
    if frag.get("swapped_out"):
        swaps[",".join(frag["family_ids"])] = frag["swapped_out"]
    messiest.extend(frag.get("messiest_links", []))
d["meta"]["updated"] = "2026-12-06"
d["meta"]["note"] = "hand-curated seed (3 families, curated) plus bulk imported batch (10 families, imported, messy on purpose, no hand-check). uncertainty is first-class, not a footnote."
base_p.write_text(json.dumps(d, indent=2, sort_keys=True, ensure_ascii=False))
print(f"before: {before_nodes} nodes, {before_edges} edges")
print(f"after: {len(d['nodes'])} nodes, {len(d['edges'])} edges, {len(d['families'])} families, {len(d['languages'])} languages")
print("per-family (nodes, edges):")
for fid in sorted(per_family):
    print(f"  {fid}: {per_family[fid]}")
print("swaps:", swaps)
print("messiest links collected:", len(messiest))
