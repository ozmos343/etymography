"""Data cleanup, Dec 11, 2026 (oz picked it off the batch-02 flags).

Three fixes, all flagged by the batch-02 fragment-1 worker:

1. ferret: the borrowed parent was lat-ferre "to bear, carry". Wrong.
   Ferret is Old French furet, from Latin fur "thief", from PIE *bhor-
   "thief", from *bher- "to carry" — the thief as carrier-away. The
   edge note already said so; the edge itself pointed at the wrong
   node. Adds lat-fur, re-points ferret at it, drops lat-ferre ->
   en-ferret. The fur derivation stays probable, as it was.

2. convey / convoy: the borrowed parent was lat-vehere "to carry"
   via a Latin convehere. Wrong. Both are from Vulgar Latin *conviare
   "to accompany on the way", com- + via "way, road" (the aff-con
   component edges from batch 02 already carry this analysis).
   Adds lat-conviare (unattested, * form), derived from lat-via,
   re-points convey and convoy at it, drops both lat-vehere edges.

3. Duplicate nodes pedica / pedo / impedire, each present twice: a
   curated lat- form node and an unreviewed etymwn la- word node.
   The la- copies go, with their edges (every one duplicates an edge
   the lat- node already has). Pedo is the one judgment call: the
   la- copy is the verb pedo, pedare "to furnish with feet", the
   lat- node is the noun pedo "one going on foot, foot soldier"
   (the parent of peon / pawn / pioneer). One node per form string
   is the db pattern, and the verb's inflection children already
   hang off lat-pedo, so the verb sense is recorded in lat-pedo's
   note rather than kept as a second node.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
data = json.loads((REPO / "data.json").read_text())
before_nodes, before_edges = len(data["nodes"]), len(data["edges"])
by_id = {n["id"]: n for n in data["nodes"]}
triples = {(e["from"], e["to"], e["type"]) for e in data["edges"]}

def add_node(node):
    """Add a node, asserting the id is new; keeps by_id in sync."""
    assert node["id"] not in by_id, f"node exists: {node['id']}"
    by_id[node["id"]] = node
    data["nodes"].append(node)
    print(f"+ node {node['id']}")

def add_edge(edge):
    """Add an edge, asserting no duplicate triple and real endpoints."""
    key = (edge["from"], edge["to"], edge["type"])
    assert key not in triples, f"duplicate edge: {key}"
    assert edge["from"] in by_id and edge["to"] in by_id, f"unknown endpoint: {edge['id']}"
    triples.add(key)
    data["edges"].append(edge)
    print(f"+ edge {edge['id']}")

def drop_edge(frm, to, typ):
    """Remove the (frm, to, typ) edge, asserting it exists first.

    The assert is the point: a cleanup script that silently drops
    nothing because a triple was mistyped would report success while
    leaving the wrong parent in place.
    """
    key = (frm, to, typ)
    assert key in triples, f"no such edge: {key}"
    triples.discard(key)
    data["edges"] = [e for e in data["edges"]
                     if (e["from"], e["to"], e["type"]) != key]
    print(f"- edge {frm} -> {to} ({typ})")

def drop_node(nid):
    """Remove a node, asserting no edge still touches it.

    Callers must drop the node's edges explicitly first, so every
    removed relationship is a deliberate, listed decision.
    """
    assert nid in by_id, f"no such node: {nid}"
    touching = [e for e in data["edges"] if e["from"] == nid or e["to"] == nid]
    assert not touching, f"{nid} still has edges: {[e['id'] for e in touching]}"
    del by_id[nid]
    data["nodes"] = [n for n in data["nodes"] if n["id"] != nid]
    print(f"- node {nid}")

# --- 1. ferret: ferre -> fur -------------------------------------------
add_node({
    "id": "lat-fur", "form": "fur", "display": "fur", "language": "la",
    "gloss": "thief", "attested": True, "kind": "form",
    "family_id": "bher-1",
    "note": "Latin fur 'thief', from PIE *bhor- 'thief', from *bher- "
            "'to carry' — the thief as the one who carries off.",
    "sources": [{"name": "Etymonline ferret",
                 "url": "https://www.etymonline.com/word/ferret"}],
})
add_edge({
    "id": "pie-bher-1--lat-fur--inherited", "from": "pie-bher-1",
    "to": "lat-fur", "type": "inherited", "confidence": "probable",
    "note": "Latin fur 'thief' from PIE *bhor-, from *bher- 'to carry'. "
            "The carrier-away link is probable, not certain.",
    "sources": [{"name": "Etymonline ferret",
                 "url": "https://www.etymonline.com/word/ferret"}],
})
add_edge({
    "id": "lat-fur--en-ferret--borrowed", "from": "lat-fur",
    "to": "en-ferret", "type": "borrowed", "confidence": "probable",
    "note": "Via Old French furet, from Latin fur 'thief'.",
    "sources": [{"name": "Etymonline ferret",
                 "url": "https://www.etymonline.com/word/ferret"}],
})
drop_edge("lat-ferre", "en-ferret", "borrowed")
by_id["en-ferret"]["note"] = (
    "Via Old French furet, from Latin fur 'thief', from PIE *bhor-, "
    "from *bher- 'to carry' — the thief as carrier-away. The fur "
    "derivation is probable, not certain.")
by_id["en-ferret"]["sources"] = [
    {"name": "Etymonline ferret",
     "url": "https://www.etymonline.com/word/ferret"},
    {"name": "Etymonline *bher-",
     "url": "https://www.etymonline.com/word/*bher-"},
]

# --- 2. convey / convoy: vehere -> *conviare ---------------------------
add_node({
    "id": "lat-conviare", "form": "*conviare", "display": "*conviare",
    "language": "la", "gloss": "to accompany on the way",
    "attested": False, "kind": "form", "family_id": "wegh",
    "note": "Vulgar Latin *conviare 'to accompany on the way', com- "
            "'together' + via 'way, road'. Reconstructed; the source of "
            "convey and convoy, not Latin convehere from vehere.",
    "sources": [{"name": "Etymonline convey",
                 "url": "https://www.etymonline.com/word/convey"}],
})
add_edge({
    "id": "lat-via--lat-conviare--derived", "from": "lat-via",
    "to": "lat-conviare", "type": "derived", "confidence": "probable",
    "note": "com- + via, reconstructed Vulgar Latin *conviare.",
    "sources": [{"name": "Etymonline convey",
                 "url": "https://www.etymonline.com/word/convey"}],
})
add_edge({
    "id": "lat-conviare--en-convey--borrowed", "from": "lat-conviare",
    "to": "en-convey", "type": "borrowed", "confidence": "probable",
    "note": "Via Old French conveier, from Vulgar Latin *conviare, "
            "com- + via.",
    "sources": [{"name": "Etymonline convey",
                 "url": "https://www.etymonline.com/word/convey"}],
})
add_edge({
    "id": "lat-conviare--en-convoy--borrowed", "from": "lat-conviare",
    "to": "en-convoy", "type": "borrowed", "confidence": "probable",
    "note": "Via French convoyer, from Vulgar Latin *conviare, "
            "com- + via, as convey, borrowed later.",
    "sources": [{"name": "Etymonline convoy",
                 "url": "https://www.etymonline.com/word/convoy"}],
})
drop_edge("lat-vehere", "en-convey", "borrowed")
drop_edge("lat-vehere", "en-convoy", "borrowed")

# --- 3. duplicate la- nodes --------------------------------------------
# pedica: la- copy's edges duplicate lat-pedica's.
drop_edge("lat-pes", "la-pedica", "derived")
drop_edge("aff-ped", "la-pedica", "component")
drop_node("la-pedica")
# impedire: la- copy is an inflection entry; lat-impedire is the lemma.
drop_edge("lat-pes", "la-impedire", "derived")
drop_node("la-impedire")
# pedo: la- copy is the verb; record the sense on lat-pedo, drop the copy.
drop_edge("lat-pes", "la-pedo", "derived")
drop_edge("aff-ped", "la-pedo", "component")
drop_node("la-pedo")
by_id["lat-pedo"]["note"] = (
    "Late Latin pedo, nominative of pedonem, one going on foot, a foot "
    "soldier, from pes. The same form is also the verb pedo, pedare "
    "'to furnish with feet' — the inflection children hanging off this "
    "node (pedabo, pedat, pedamus and the rest) are the verb's forms, "
    "imported unreviewed; peon, pawn and pioneer descend from the noun.")

data["meta"]["updated"] = "2026-12-11"
(REPO / "data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
print(f"cleanup: {before_nodes} -> {len(data['nodes'])} nodes, "
      f"{before_edges} -> {len(data['edges'])} edges")
