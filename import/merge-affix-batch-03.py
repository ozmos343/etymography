"""Merge affix batch 03 into data.json (oz, Dec 11, 2026).

"fuck it, 2 as well" — batch 03 ran after the orphan families so it
could decompose the new words too. Three fragments, disjoint by
design, zero collisions across them or against data.json:

- batch-03-undecomposed.json: 144 component edges across 127 words
  that had no piece at all (audited all 1,294 pieceless non-affix
  nodes). Judgment call kept: birth/weight -th compounds (31 edges)
  follow the wavelength/nationhood nested-constituent precedent.
- batch-03-second-piece.json: 425 component edges, second/third
  pieces for 367 words that already used one (audited all 1,086
  piece-using words). predict gets pre-, thermometer gets -meter,
  and whole prefix layers the orphan workers deliberately skipped
  (ad-, con-, in-, ex-, sub-, pro-, per-) are now linked.
- batch-03-new-pieces.json: 20 new pieces, 87 edges. -cracy and
  -metry earned nodes from the orphan families; -ish, -ee, -like,
  -osis, hypo-, intra-, peri-, para-, syn-, dia-, cis-, endo-,
  hydro-, xeno-, quadri-, demo-, -soph, somn- from db words.
  macro-/ultra-/-fy/-gram rechecked: still one word each, still out.
  geo-/tele-/-scope already existed as pieces.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
data = json.loads((REPO / "data.json").read_text())
before = (len(data["nodes"]), len(data["edges"]))

seen_ids = {n["id"] for n in data["nodes"]}
seen_triples = {(e["from"], e["to"], e["type"]) for e in data["edges"]}

for name in ("batch-03-undecomposed", "batch-03-second-piece",
             "batch-03-new-pieces"):
    frag = json.loads((REPO / "import" / f"{name}.json").read_text())
    for n in frag["nodes"]:
        assert n["id"] not in seen_ids, f"node collision: {n['id']}"
        seen_ids.add(n["id"])
        data["nodes"].append(n)
    for e in frag["edges"]:
        key = (e["from"], e["to"], e["type"])
        assert key not in seen_triples, f"duplicate edge: {key}"
        assert e["from"] in seen_ids and e["to"] in seen_ids, \
            f"unknown endpoint: {e['id']}"
        seen_triples.add(key)
        data["edges"].append(e)
    print(f"{name}: +{len(frag['nodes'])} nodes, +{len(frag['edges'])} edges")

data["meta"]["updated"] = "2026-12-11"
data["meta"]["note"] = ("schema 2: affixes as first-class nodes, lemmas + "
                        "word forms; affix batch 01 (93 affixes, 870 "
                        "component edges); affix batch 02 (21 affixes, "
                        "328 component edges); orphan families (16 new "
                        "families); affix batch 03 (20 affixes, 656 "
                        "component edges). see schema-02-affixes-draft.md")
(REPO / "data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
print(f"merged: {before[0]} -> {len(data['nodes'])} nodes, "
      f"{before[1]} -> {len(data['edges'])} edges")
