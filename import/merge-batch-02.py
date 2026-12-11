#!/usr/bin/env python3
"""Merge the batch-02 fragments into data.json, preserving existing data exactly.

Batch-02 files only, named explicitly (batch-01 fragments are already
merged and must not be re-read — globbing family-*.json here would
re-merge them and assert). Same discipline as merge-batch-01.py:
imported status required, collisions assert, swaps and messiest
links printed. One-off, already run, not idempotent.
"""
import json, pathlib, sys
_HERE = pathlib.Path(__file__).resolve().parent
base_p = _HERE
data_p = _HERE.parent / "data.json"
files = [
    "family-leuk-dheh1.json",
    "family-sekw-gwem.json",
    "family-bhuh-dhghem.json",
    "family-h2ent.json",
    "family-h1ei.json",
    "family-nebh-gwhen.json",
]
d = json.loads(data_p.read_text())
before_nodes = len(d["nodes"])
before_edges = len(d["edges"])
existing_ids = {n["id"] for n in d["nodes"]}
existing_eids = {e["id"] for e in d["edges"]}
existing_langs = {l["id"] for l in d["languages"]}
existing_fams = {f["id"] for f in d["families"]}
per_family = {}
swaps = {}
messiest = []
for name in files:
    fp = base_p / name
    frag = json.loads(fp.read_text())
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
        assert n["id"] not in existing_ids, f"node collision {n['id']} in {name}"
        existing_ids.add(n["id"])
        per_family.setdefault(n["family_id"], [0, 0])[0] += 1
    d["nodes"].extend(frag["nodes"])
    for e in frag["edges"]:
        assert e["id"] not in existing_eids, f"edge collision {e['id']} in {name}"
        existing_eids.add(e["id"])
    d["edges"].extend(frag["edges"])
    node_fam = {n["id"]: n["family_id"] for n in frag["nodes"]}
    for e in frag["edges"]:
        per_family[node_fam[e["from"]]][1] += 1
    if frag.get("swapped_out"):
        swaps[",".join(frag["family_ids"])] = frag["swapped_out"]
    messiest.extend(frag.get("messiest_links", []))
d["meta"]["updated"] = "2026-12-06"
d["meta"]["note"] = "hand-curated seed (3 families, curated) plus bulk imported batches 01 and 02 (20 families, imported, messy on purpose, no hand-check), plus the etymwn derived-forms import. uncertainty is first-class, not a footnote."
data_p.write_text(json.dumps(d, indent=2, sort_keys=True, ensure_ascii=False))
print(f"before: {before_nodes} nodes, {before_edges} edges")
print(f"after: {len(d['nodes'])} nodes, {len(d['edges'])} edges, {len(d['families'])} families, {len(d['languages'])} languages")
print("per-family (nodes, edges):")
for fid in sorted(per_family):
    print(f"  {fid}: {per_family[fid]}")
print("swaps:", swaps)
print("messiest links collected:", len(messiest))
for m in messiest:
    print("  -", m)
