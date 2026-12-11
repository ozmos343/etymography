#!/usr/bin/env python3
"""Validate data.json (next to this script) against schema 02.

Usage: python3 validate.py   (no arguments; path is __file__-relative,
so it works from any cwd). Exit 0 and a one-line summary if valid;
exit 1 with every error found, one per line, if not. It collects all
errors instead of stopping at the first, because a bulk import can
break dozens of rows at once and fixing them one run at a time is
miserable.

What is checked is the structural contract in schema-01.md as amended
by schema-02-affixes-draft.md: unique ids, known languages/families,
node kinds, the affix rule (affixes are family-free, family_id null,
shared across families, with an affix_role), unattested forms spelled
with a leading *, family roots that exist and are kind root, edge
endpoints/types/confidences, component edges starting at an affix,
form_of edges running lemma -> word, and no duplicate
(from, to, type) edge triples.

Deliberately not checked: whether an etymology is *right*. Imported
families are messy on purpose (see README); uncertainty lives in edge
confidence and notes, not in the validator. The one content rule
enforced is gloss honesty: a gloss may be "" only for etymwn derived
imports, whose source gives a form and a link but no meaning — a
blank there is honest, an invented meaning would not be.
"""
import json, sys, pathlib
p = pathlib.Path(__file__).with_name("data.json")
d = json.loads(p.read_text())
errs = []
def err(m): errs.append(m)
if d.get("schema_version") != "2":
    err("schema_version is not '2'")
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
by_id = {n.get("id"): n for n in nodes}
for n in nodes:
    if n.get("language") not in langs:
        err(f"node {n.get('id')} has unknown language {n.get('language')}")
    # v2: affix nodes are family-free (shared across families);
    # every other node must have a family that exists.
    if n.get("kind") == "affix":
        if n.get("family_id") is not None:
            err(f"affix node {n.get('id')} must have family_id null, got {n.get('family_id')!r}")
        if n.get("affix_role") not in ("prefix", "stem", "suffix"):
            err(f"affix node {n.get('id')} has bad/missing affix_role {n.get('affix_role')!r}")
    elif n.get("family_id") not in fams:
        err(f"node {n.get('id')} has unknown family {n.get('family_id')}")
    if not n.get("attested", True) and not str(n.get("form", "")).startswith("*"):
        err(f"node {n.get('id')} is unattested but its form has no *")
    if n.get("kind") not in ("root", "form", "word", "affix", "lemma"):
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
    if e.get("type") not in ("inherited", "borrowed", "derived", "compound", "cognate", "component", "form_of"):
        err(f"edge {e.get('id')} has bad type {e.get('type')}")
    if e.get("type") == "component" and by_id.get(e.get("from"), {}).get("kind") != "affix":
        err(f"component edge {e.get('id')} must start at an affix node")
    if e.get("type") == "form_of":
        if by_id.get(e.get("from"), {}).get("kind") != "lemma":
            err(f"form_of edge {e.get('id')} must start at a lemma node")
        if by_id.get(e.get("to"), {}).get("kind") != "word":
            err(f"form_of edge {e.get('id')} must end at a word node")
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
