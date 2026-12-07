#!/usr/bin/env python3
"""validate etymology-explorer/data.json against schema 01. exit 0 if valid, 1 if not."""
import json, sys, pathlib
p = pathlib.Path(__file__).with_name("data.json")
d = json.loads(p.read_text())
errs = []
def err(m): errs.append(m)
if d.get("schema_version") != "1":
    err("schema_version is not '1'")
nodes = d.get("nodes", [])
edges = d.get("edges", [])
langs = {l["id"] for l in d.get("languages", [])}
fams = {f["id"] for f in d.get("families", [])}
ids = [n["id"] for n in nodes]
if len(ids) != len(set(ids)):
    err("duplicate node ids")
eids = [e["id"] for e in edges]
if len(eids) != len(set(eids)):
    err("duplicate edge ids")
for n in nodes:
    if n.get("language") not in langs:
        err(f"node {n.get('id')} has unknown language {n.get('language')}")
    if n.get("family_id") not in fams:
        err(f"node {n.get('id')} has unknown family {n.get('family_id')}")
    if not n.get("attested", True) and not str(n.get("form", "")).startswith("*"):
        err(f"node {n.get('id')} is unattested but its form has no *")
    if n.get("kind") not in ("root", "form", "word", "affix"):
        err(f"node {n.get('id')} has bad kind {n.get('kind')}")
    # gloss: required, but may be "" only for etymwn derived imports
    # (etymwn gives a form and a link, not a meaning; do not invent one).
    g = n.get("gloss")
    if not isinstance(g, str):
        err(f"node {n.get('id')} has missing/non-string gloss")
    elif g == "" and n.get("note") != "etymwn derived form, imported, unreviewed":
        err(f"node {n.get('id')} has empty gloss but is not an etymwn derived import")
for f in d.get("families", []):
    if f.get("status") not in ("curated", "imported"):
        err(f"family {f.get('id')} has bad/missing status {f.get('status')!r}")
    if f.get("root_id") not in ids:
        err(f"family {f.get('id')} root {f.get('root_id')} does not exist")
    else:
        root = next(n for n in nodes if n["id"] == f["root_id"])
        if root.get("kind") != "root":
            err(f"family {f.get('id')} root {f.get('root_id')} is not kind root")
seen = set()
for e in edges:
    if e.get("from") not in ids or e.get("to") not in ids:
        err(f"edge {e.get('id')} has unknown endpoint")
    if e.get("from") == e.get("to"):
        err(f"edge {e.get('id')} is a self-edge")
    if e.get("type") not in ("inherited", "borrowed", "derived", "compound", "cognate"):
        err(f"edge {e.get('id')} has bad type {e.get('type')}")
    if e.get("confidence") not in ("attested", "reconstructed", "probable", "disputed", "folk"):
        err(f"edge {e.get('id')} has bad confidence {e.get('confidence')}")
    k = (e.get("from"), e.get("to"), e.get("type"))
    if k in seen:
        err(f"duplicate edge {k}")
    seen.add(k)
if errs:
    print(f"INVALID: {len(errs)} error(s)")
    for e in errs:
        print(" -", e)
    sys.exit(1)
print(f"valid: {len(nodes)} nodes, {len(edges)} edges, {len(langs)} languages, {len(fams)} families")
