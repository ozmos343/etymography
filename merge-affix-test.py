"""Merge the schema-02 affix test cluster into data.json.

oz approved the draft defaults 2026-12-06 ~23:30 CST ("your defaults
are sane i think"). No id collisions, no same-form duplicates were
found before merging. Schema version goes 1 -> 2.

One-off and already run: it asserts on id collisions, so a second
run fails loudly instead of double-merging. Kept as provenance for
the schema bump. Paths are cwd-relative (run from the repo root),
unlike the later __file__-relative scripts.
"""
import json

data = json.load(open("data.json"))
test = json.load(open("affix-test-tend-sist.json"))

main_ids = {n["id"] for n in data["nodes"]}
assert not (main_ids & {n["id"] for n in test["nodes"]}), "node collision"
main_eids = {e["id"] for e in data["edges"]}
assert not (main_eids & {e["id"] for e in test["edges"]}), "edge collision"

data["schema_version"] = "2"
data["meta"]["updated"] = "2026-12-06"
data["meta"]["note"] = ("schema 2: affixes as first-class nodes, lemmas + "
                        "word forms. see schema-02-affixes-draft.md")
data["families"].extend(test["families"])
data["nodes"].extend(test["nodes"])
data["edges"].extend(test["edges"])

json.dump(data, open("data.json", "w"), indent=2, ensure_ascii=False)
print(f"merged: {len(data['nodes'])} nodes, {len(data['edges'])} edges, "
      f"{len(data['families'])} families")
