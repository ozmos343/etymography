"""Merge affix batch 02 (existing-piece decomposition, new prefixes +
suffixes, new stems + orphan fill) into data.json.

oz: "both, as much as we can do right". three workers built fragments
in parallel; this script merges all three, with two parent
adjudications and one dedupe:

dedupe: fragments 1 and 3 both added the same four -ant edges
(euphoriant, flagrant, flame-retardant, itinerant). the fragment-3
copies are kept — better notes and real word-page sources (Wiktionary
word pages) versus fragment 1's Etymological WordNet dataset link.

drop 1: fragment 1's aff-ant -> en-quadrant. fragment 3 rejected it
and the rejection stands: aff-ant's gloss is "one who does or makes;
characterized by or serving in the capacity of (the action)". quadrant
is "a fourth part" — neither. flagrant ("blazing") fits the gloss;
quadrant does not, even though both are Latin participles in form.

drop 2: fragment 3's aff-ab -> en-abortuary (probable, two steps
inside an unreviewed etymwn import). fragment 1's aff-ab ->
en-advance (attested, Etymonline: Late Latin abante, ab- + ante)
now fills the ab- orphan cleanly, so the thin edge is unnecessary.

out of scope, noted for a later cleanup (fragment 1's flags, not
fixed here): ferret's borrowed: lat-ferre edge is wrong (Latin fur
"thief", not ferre); convey/convoy's borrowed: lat-vehere edges are
wrong (should be *conviare*, com- + via); duplicate nodes pedica /
pedo / impedire exist in both lat- and la- forms.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
data = json.loads((REPO / "data.json").read_text())
before_nodes, before_edges = len(data["nodes"]), len(data["edges"])

seen_triples = {(e["from"], e["to"], e["type"]) for e in data["edges"]}
seen_ids = {n["id"] for n in data["nodes"]}
dropped = []

def merge(name, keep_node=True):
    """Merge one fragment, deduping triples and applying adjudications.

    Duplicate (from, to, type) triples are dropped, not asserted on,
    because the parallel workers legitimately overlapped; the two
    named drops are the parent adjudications in the module docstring.
    Node id collisions still assert — those mean real disagreement.
    Returns (nodes_added, edges_added).
    """
    frag = json.loads((REPO / "import" / f"{name}.json").read_text())
    added_n, added_e = 0, 0
    for n in frag["nodes"]:
        assert n["id"] not in seen_ids, f"node id collision: {n['id']}"
        seen_ids.add(n["id"])
        data["nodes"].append(n)
        added_n += 1
    for e in frag["edges"]:
        key = (e["from"], e["to"], e["type"])
        if key in seen_triples:
            dropped.append((name, e["id"], "duplicate triple"))
            continue
        if e["id"] == "aff-ant--en-quadrant--component":
            dropped.append((name, e["id"], "adjudicated out: quadrant is not an -ant agent/characteristic"))
            continue
        if e["id"] == "aff-ab--en-abortuary--component":
            dropped.append((name, e["id"], "adjudicated out: thin probable edge, ab- now filled by advance"))
            continue
        assert e["from"] in seen_ids and e["to"] in seen_ids, f"unknown endpoint: {e['id']}"
        seen_triples.add(key)
        data["edges"].append(e)
        added_e += 1
    print(f"{name}: +{added_n} nodes, +{added_e} edges")
    return added_n, added_e

total_n = total_e = 0
# order matters for the dedupe: stems-orphans merges before existing,
# so the fragment-3 copies of the four shared -ant edges are the ones
# kept (better notes, real word-page sources).
for name in ("batch-02-new-affixes", "batch-02-stems-orphans", "batch-02-existing"):
    n, e = merge(name)
    total_n += n
    total_e += e

data["meta"]["updated"] = "2026-12-10"
data["meta"]["note"] = ("schema 2: affixes as first-class nodes, lemmas + "
                        "word forms; affix batch 01 (93 affixes, 870 "
                        "component edges); affix batch 02 (21 affixes, "
                        "328 component edges). see "
                        "schema-02-affixes-draft.md")

(REPO / "data.json").write_text(
    json.dumps(data, indent=2, ensure_ascii=False))
print(f"merged: {before_nodes} -> {len(data['nodes'])} nodes, "
      f"{before_edges} -> {len(data['edges'])} edges, "
      f"{len(data['families'])} families")
print(f"dropped ({len(dropped)}):")
for name, eid, why in dropped:
    print(f"  {name}: {eid} — {why}")
