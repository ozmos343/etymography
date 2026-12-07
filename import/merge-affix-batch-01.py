"""Merge affix batch 01 (prefixes, suffixes, stems) into data.json.

oz: "we need more pieces. a lot more pieces." three workers built
fragments in parallel; this script merges all three.

lemma rule (oz correction, Dec 7 ~02:39 CST): lemmas decompose too.
checked at merge: no fragment edge targets any of the 7 form_of
words (intention, attention, contention, intent, insistent,
persistent, consistent), so zero lemma edges are added by this batch
— the tend/sist lemmas already carry their prefix+stem edges from
the hand fix (commit 654ab00). the rule is recorded, it just has
zero applications here.
"""
import json

data = json.load(open("data.json"))
before_nodes, before_edges = len(data["nodes"]), len(data["edges"])

for name in ("affix-prefixes", "affix-suffixes", "affix-stems"):
    frag = json.load(open(f"import/{name}.json"))
    data["nodes"].extend(frag["nodes"])
    data["edges"].extend(frag["edges"])
    print(f"{name}: +{len(frag['nodes'])} nodes, +{len(frag['edges'])} edges")

data["meta"]["updated"] = "2026-12-07"
data["meta"]["note"] = ("schema 2: affixes as first-class nodes, lemmas + "
                        "word forms; affix batch 01 (93 affixes, 870 "
                        "component edges). see schema-02-affixes-draft.md")

json.dump(data, open("data.json", "w"), indent=2, ensure_ascii=False)
print(f"merged: {before_nodes} -> {len(data['nodes'])} nodes, "
      f"{before_edges} -> {len(data['edges'])} edges, "
      f"{len(data['families'])} families")
