"""Merge the orphan families into data.json (oz, Dec 11, 2026).

Batch 02 left 16 affix pieces with zero words — dict-, port-, ject-,
mit-, duc-, voc-, therm-, chron-, morph-, -meter, -crat, -phob,
phil-, aud-, vis-, vit- — because their words were not in the
database at all. Oz picked "fill the 16 orphan pieces with new
families" (then, an hour later, "fuck it, 2 as well" for batch 03).
Three workers built 16 families in parallel; this merges them.

Root calls, all honest rather than forced:
- mit- is rooted at Latin mittere, not a PIE root: the deeper
  derivation (*meyth2- via Proto-Italic *meito, or an *s- initial
  form resting on one hapax) is debated, and the root node says so.
- chron / morph / phil are rooted at the Greek form (khronos /
  morphe / philos): Etymonline calls all three of uncertain or
  unknown origin. No PIE roots invented.
- kar is rooted at PIE *kar- "hard", with kratos documented as the
  suffixed *kre-tes- "power, strength" on the root node.
- fragment B roots carry Etymonline spellings (*wekw-, *au-,
  *weid-, *gwei-) with modern laryngeal notation in the notes,
  matching the existing affix-node notes.

Component-edge discipline: the piece has to be in the word, not just
its ancestry. indicate/index (dic-, not dict-), opportunity/passport/
portal (portus "harbor", not portare "carry"), jet, duke, conduit,
voice, vowel, obey, prudent, view, viable, crony, and the -cracy /
metr- words are family members with no piece edge. -phob inside
-phobia does get edges (phob- is literally present); -crat inside
-cracy does not (no t on the surface). Cross-piece words
(thermometer, chronometer) carry only their own family's piece
edge here; batch 03 adds the rest.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
data = json.loads((REPO / "data.json").read_text())
before = (len(data["nodes"]), len(data["edges"]), len(data["families"]))

seen_ids = {n["id"] for n in data["nodes"]}
seen_fams = {f["id"] for f in data["families"]}
seen_triples = {(e["from"], e["to"], e["type"]) for e in data["edges"]}

for name in ("orphan-families-a", "orphan-families-b", "orphan-families-c"):
    frag = json.loads((REPO / "import" / f"{name}.json").read_text())
    for fam in frag["families"]:
        assert fam["id"] not in seen_fams, f"family collision: {fam['id']}"
        seen_fams.add(fam["id"])
        data["families"].append(fam)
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
    print(f"{name}: +{len(frag['families'])} families, "
          f"+{len(frag['nodes'])} nodes, +{len(frag['edges'])} edges")

data["meta"]["updated"] = "2026-12-11"
data["meta"]["note"] = ("schema 2: affixes as first-class nodes, lemmas + "
                        "word forms; affix batch 01 (93 affixes, 870 "
                        "component edges); affix batch 02 (21 affixes, "
                        "328 component edges); orphan families (16 new "
                        "families for the 16 wordless pieces). see "
                        "schema-02-affixes-draft.md")
(REPO / "data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
print(f"merged: {before[0]} -> {len(data['nodes'])} nodes, "
      f"{before[1]} -> {len(data['edges'])} edges, "
      f"{before[2]} -> {len(data['families'])} families")
