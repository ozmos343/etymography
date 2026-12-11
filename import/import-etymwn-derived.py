#!/usr/bin/env python3
"""import etymwn derived forms (eng + lat only) into data.json, messy route.

source: import/etymwn.tsv (6,031,431 lines, Etymological WordNet, via
https://huggingface.co/datasets/ruoxining/ety-diction-en)
format: "lang: word \\t rel:xxx \\t lang: word"
  - rel:etymology / rel:is_derived_from: parent is the SECOND column
  - rel:etymological_origin_of / rel:has_derived_form: parent is the FIRST column
this pass only uses the second pair, i.e. parent -> derived form.

parents: only nodes already in data.json, matched by language + form
(case-insensitive, leading * stripped). ambiguous parents are skipped
entirely -- in practice only (en, bear): bear (v.) in bher-1 vs bear (n.)
in bherH-brown. assigning bearable/bearer to one of them by guess would
contaminate the trap family, so bear gets no derived forms in this pass.

targets: only eng -> en and lat -> la children. no french/italian/spanish
in this pass. no enm children (avoid adding a new language for this pass).

child pruning, in order:
  1. single word, lowercase first letter, letters a-z plus hyphen only,
     length >= 3, no leading/trailing/double hyphen
  2. drop pure inflections (parent+s/es/d/ed/ing, e-drop + ing/ed,
     doubled-consonant + ed/ing, y -> ies/ied)
  3. dedupe by (parent_id, child_form, child_lang)
  4. cap per parent at 40, keep the shortest 40
messy is allowed: derivational suffixes (-er, -ness, -ly, -ment, -ation,
-able, -less, ...) are kept, and no meaning is invented for any child.

new nodes: gloss is "" (empty). schema-01.md + validate.py were updated
together to allow an empty gloss ONLY for etymwn derived imports, marked
by note == "etymwn derived form, imported, unreviewed". do not invent a
gloss. kind=word, attested=true, family_id = parent's family.
new edges: type=derived, confidence=probable, same note/source.

rerunnable / idempotent: nodes created by this import (identified by
that note) are never used as parents, so a second run adds 0.
existing nodes/edges/families are not changed, except meta.note.
"""
import json, pathlib, re, collections

BASE = pathlib.Path(__file__).resolve().parent.parent
DATA = BASE / "data.json"
TSV = BASE / "import" / "etymwn.tsv"
SOURCE = {"name": "Etymological WordNet (Wiktionary)",
          "url": "https://huggingface.co/datasets/ruoxining/ety-diction-en"}
NOTE = "etymwn derived form, imported, unreviewed"

ETYMWN_TO_SCHEMA = {"eng": "en", "lat": "la", "ang": "ang", "grc": "grc",
                    "san": "sa", "non": "non", "got": "got", "hit": "hit",
                    "p_gem": "pgmc", "p_ine": "pie", "enm": "enm"}
SCHEMA_TO_ETYMWN = {v: k for k, v in ETYMWN_TO_SCHEMA.items()}
TARGET_LANGS = {"eng": "en", "lat": "la"}
RELS = {"rel:has_derived_form", "rel:etymological_origin_of"}
WORD_RE = re.compile(r"^[a-z][a-z-]*[a-z]$|^[a-z]{3}$")
INFLECT_SUFFIXES = ("s", "es", "d", "ed", "ing")


def is_inflection(parent, child):
    """True if `child` is just an inflected form of `parent`.

    Inflections (plurals, past tenses) are grammar, not etymology:
    keeping them would flood the graph with nodes that teach nothing
    about descent. Derivational forms (-er, -ness, -able) are kept.
    """
    p, c = parent.lower(), child.lower()
    if c == p:
        return True
    for suf in INFLECT_SUFFIXES:
        if c == p + suf:
            return True
    if p.endswith("e"):
        for suf in ("ing", "ed", "d"):
            if c == p[:-1] + suf:
                return True
    # doubled final consonant: stop -> stopped / stopping
    if len(p) >= 2 and p[-1] not in "aeiou":
        for suf in ("ed", "ing"):
            if c == p + p[-1] + suf:
                return True
    # y -> ies / ied: try -> tries / tried
    if p.endswith("y"):
        if c == p[:-1] + "ies" or c == p[:-1] + "ied":
            return True
    return False


def clean_word(s):
    """'eng: bear' -> ('eng', 'bear') or None"""
    if ": " not in s:
        return None
    lang, word = s.split(": ", 1)
    return lang.strip(), word.strip()


def main():
    """Scan the etymwn TSV, add pruned derived children, rewrite data.json.

    Idempotent by construction (see module docstring): imported nodes
    are never parents, so a second run adds nothing. The TSV itself
    is gitignored — 6M lines of someone else's dataset do not belong
    in this repo; import/etymwn-derived-01.md records the run.
    """
    d = json.loads(DATA.read_text())
    nodes, edges = d["nodes"], d["edges"]
    node_by_id = {n["id"]: n for n in nodes}
    existing_edge_keys = {(e["from"], e["to"], e["type"]) for e in edges}
    existing_edge_ids = {e["id"] for e in edges}

    # parent index: (etymwn_lang, form) -> node, skipping ambiguous + imports
    parent_candidates = collections.defaultdict(list)
    for n in nodes:
        if n.get("note") == NOTE:
            continue  # never expand nodes this import created
        lang = SCHEMA_TO_ETYMWN.get(n["language"])
        if not lang:
            continue
        form = n["form"].lstrip("*").lower()
        parent_candidates[(lang, form)].append(n)
    parents = {}
    ambiguous = []
    for key, lst in parent_candidates.items():
        if len(lst) == 1:
            parents[key] = lst[0]
        else:
            ambiguous.append((key, [n["id"] for n in lst]))
    print(f"parents: {len(parents)} unambiguous, ambiguous skipped: {ambiguous}")

    stats = collections.Counter()
    # candidates: parent_id -> { (child_form, child_lang): None } preserving order
    cand = collections.defaultdict(dict)
    with open(TSV, encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 3:
                stats["bad_lines"] += 1
                continue
            a, rel, b = parts
            if rel not in RELS:
                continue
            pa = clean_word(a)
            pb = clean_word(b)
            if not pa or not pb:
                continue
            # parent match is case-insensitive, per spec
            parent = parents.get((pa[0], pa[1].lower()))
            if parent is None:
                continue
            # raw: parent matched, relation is derived-type, child is eng/lat
            if pb[0] not in TARGET_LANGS:
                stats["raw_child_wrong_lang"] += 1
                continue
            stats["raw"] += 1
            child_lang_etym, child_form = pb
            child_lang = TARGET_LANGS[child_lang_etym]
            key = (child_form, child_lang)
            if key in cand[parent["id"]]:
                stats["dedupe"] += 1
                continue
            cand[parent["id"]][key] = None

    # prune per parent
    kept = {}  # parent_id -> list of (child_form, child_lang)
    for pid, children in cand.items():
        parent = node_by_id[pid]
        pform = parent["form"].lstrip("*").lower()
        pruned = []
        for (cform, clang) in children:
            if cform == pform:
                stats["drop_self"] += 1
                continue
            if " " in cform or not cform[0].islower():
                stats["drop_multiword_or_proper"] += 1
                continue
            if len(cform) < 3 or not re.fullmatch(r"[a-z][a-z\-]*[a-z]|[a-z]{3}", cform) \
                    or cform.startswith("-") or cform.endswith("-") or "--" in cform:
                stats["drop_bad_chars_or_short"] += 1
                continue
            if is_inflection(pform, cform):
                stats["drop_inflection"] += 1
                continue
            pruned.append((cform, clang))
        # cap 40, shortest first
        pruned.sort(key=lambda x: (len(x[0]), x[0]))
        if len(pruned) > 40:
            stats["drop_cap"] += len(pruned) - 40
            pruned = pruned[:40]
        kept[pid] = pruned
        stats["pruned_total"] += len(pruned)

    # merge
    new_nodes, new_edges = [], []
    skipped_cross_family = []
    skipped_existing_edge = []
    for pid, children in kept.items():
        parent = node_by_id[pid]
        for (cform, clang) in children:
            cid = f"{clang}-{cform}"
            child = node_by_id.get(cid)
            if child is None:
                child = {"id": cid, "form": cform, "display": cform,
                         "language": clang, "gloss": "",
                         "attested": True, "kind": "word",
                         "family_id": parent["family_id"],
                         "note": NOTE, "sources": [dict(SOURCE)]}
                node_by_id[cid] = child
                new_nodes.append(child)
            elif child["family_id"] != parent["family_id"]:
                skipped_cross_family.append((pid, cid, child["family_id"]))
                continue
            eid = f"{pid}--{cid}"
            if (pid, cid, "derived") in existing_edge_keys or eid in existing_edge_ids:
                skipped_existing_edge.append(eid)
                continue
            edge = {"id": eid, "from": pid, "to": cid, "type": "derived",
                    "confidence": "probable", "note": NOTE,
                    "sources": [dict(SOURCE)]}
            existing_edge_keys.add((pid, cid, "derived"))
            existing_edge_ids.add(eid)
            new_edges.append(edge)

    d["nodes"].extend(new_nodes)
    d["edges"].extend(new_edges)
    d["meta"]["note"] = ("hand-curated seed (3 families, curated) plus bulk imported "
                         "batch (10 families, imported, messy on purpose, no hand-check) "
                         "plus etymwn derived forms (eng/lat, imported, unreviewed). "
                         "uncertainty is first-class, not a footnote.")
    DATA.write_text(json.dumps(d, indent=2, sort_keys=True, ensure_ascii=False) + "\n")

    print(f"raw derived edges (parent in data, child eng/lat): {stats['raw']}")
    print(f"dedupe: {stats['dedupe']}, drop self: {stats['drop_self']}, "
          f"multiword/proper: {stats['drop_multiword_or_proper']}, "
          f"bad chars/short: {stats['drop_bad_chars_or_short']}, "
          f"inflections dropped: {stats['drop_inflection']}, cap dropped: {stats['drop_cap']}")
    print(f"pruned kept (before merge): {stats['pruned_total']}")
    print(f"new nodes: {len(new_nodes)}, new edges: {len(new_edges)}")
    print(f"skipped cross-family edges: {len(skipped_cross_family)} {skipped_cross_family[:10]}")
    print(f"skipped already-existing edges: {len(skipped_existing_edge)}")
    print(f"totals after: {len(d['nodes'])} nodes, {len(d['edges'])} edges")
    # per-parent top 10 + noisiest kept
    per_parent = sorted(((pid, len(v)) for pid, v in kept.items()),
                        key=lambda x: -x[1])[:10]
    print("top parents:", per_parent)
    longest = sorted([(cform, pid) for pid, vs in kept.items() for (cform, _) in vs],
                     key=lambda x: -len(x[0]))[:10]
    print("longest kept:", longest)
    # save stats for the log
    out = {"stats": dict(stats), "new_nodes": len(new_nodes),
           "new_edges": len(new_edges),
           "skipped_cross_family": skipped_cross_family,
           "skipped_existing_edge": skipped_existing_edge,
           "top_parents": per_parent, "longest_kept": longest,
           "ambiguous_parents": ambiguous,
           "totals_after": {"nodes": len(d["nodes"]), "edges": len(d["edges"])}}
    (BASE / "import" / "etymwn-derived-01-stats.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
