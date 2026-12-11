# etymography orphan families — brief (oz, Dec 11, 2026)

oz picked all four next-steps after affix batch 02. this is step 4:
fill the 16 orphan pieces with new families. the cleanup (step 1) is
done and live; batch 03 (step 2) runs after this, so it can decompose
the new words too.

## the problem

16 affix pieces have zero words attached, because their words are not
in the database at all — the db is 25 PIE families, and dictate /
transport / project / transmit / conduct / invoke / thermal / chronic /
metamorphosis / thermometer / democrat / phobia / philosophy / audio /
vision / vital belong to none of them. batch 02 left the pieces empty
rather than forcing them. now we add the families they belong to.

the 16: dict-, port-, ject-, mit-, duc-, voc-, therm-, chron-,
morph-, -meter, -crat, -phob, phil-, aud-, vis-, vit-.
(affix node ids: aff-dict, aff-port, aff-ject, aff-mit, aff-duc,
aff-voc, aff-therm, aff-chron, aff-morph, aff-meter, aff-crat,
aff-phob, aff-phil, aff-aud, aff-vis, aff-vit — they already exist,
do not recreate them.)

## what a family is here

data.json currently: 2,242 nodes, 3,344 edges, 25 families, schema v2.
a family is:

- a families[] entry: {"id": "<slug>", "root_id": "<root node id>",
  "name": "*deik-", "gloss": "to show, point out", "status": "curated"}
- a root node: {"id": "pie-<slug>", "form": "*deik-", "display":
  "*deik-", "language": "pie", "gloss": ..., "attested": false,
  "kind": "root", "family_id": "<slug>", "note": ..., "sources":
  [{"name": "Etymonline ...", "url": ...}]}
- intermediate nodes: latin "lat-<form>" kind "form" language "la";
  greek "grc-<form>" kind "form" language "grc"; english "en-<word>"
  kind "word" language "en". every node: form, display, gloss (real,
  quoted sense, never invented), attested (false only with a * form),
  family_id, note, sources.
- edges: {"id": "<from>--<to>--<type>", "from", "to", "type",
  "confidence", "note", "sources"}. types: inherited (root -> latin/
  greek form), derived (form -> form within a language), borrowed
  (latin/greek -> english, usually via french — say so in the note),
  cognate (english/germanic cousin of the root, e.g. wise/wit under
  *weyd- if you include them), component (orphan affix -> word).
  confidence: attested / reconstructed / probable / disputed / folk,
  honest per edge.

## shape of each family

root + 2–5 intermediate forms + 6–15 english words. quality over
quantity: a word earns its place by a real, sourced derivation, not
by filling a quota. every english word in the family gets a component
edge from the orphan piece IF the piece is really in it (predict =
pre- + dict- gets the dict- edge; batch 03 adds pre- later — do not
add other pieces' edges, keep scope clean). a family word that does
not contain the piece (e.g. duke under duc-, voice under voc- if you
judge voc- is not in it) gets no component edge, and that is fine —
the family is bigger than the piece.

## honesty rules (standing, oz Dec 6–7 + batch 02)

- semantic pieces only, no inflection, no false splits, no invented
  glosses. verify every derivation against Etymonline / Wiktionary
  (web search) where you are not certain — these are reference facts.
- where the PIE root is secure, root the family at PIE. where it is
  not (chron-, morph-, phil- are the known uncertain ones; mit- is
  debated), do NOT invent a PIE root: root the family at the greek/
  latin form instead (root node language grc/la, kind root, attested
  true, form without *), with the note saying plainly that the deeper
  origin is uncertain. an honest greek-rooted family beats a fake PIE
  one. family id then is the stem slug (chron, morph, phil).
- homophones stay separate; lookalikes get rejected and reported
  (philistine is not phil-; victim under vit- needs checking, not
  assuming).
- NO new languages (the 11 are pie, pgmc, en, ang, la, grc, sa, non,
  got, hit, pit). old french intermediates have no language code —
  fold them into the borrowed edge note, as the existing db does.
- check every node id and every (from, to, type) triple against
  data.json before writing; no collisions, no duplicates. some words
  you want may already exist in another family — if so, do not
  duplicate the node; report it instead (a word lives in one family).

## the three fragments (built in parallel)

1. **orphan-families-a.json** — dict-, port-, ject-, mit-, duc-.
   candidate roots to verify: *deik- "to show, point out" (dicere),
   *per- "to lead, pass over" (portare, portus), *ye- "to throw"
   (iacere), mittere (root debated — check), *deuk- "to lead"
   (ducere). words to verify, not assume: dictate, dictionary,
   predict, verdict, indicate, index / transport, import, export,
   support, portable, report, opportunity, passport / reject,
   inject, project, subject, object, eject, trajectory, jet /
   transmit, permit, submit, commit, admit, emit, dismiss, mission,
   promise / produce, reduce, conduct, educate, induce, duke, duct.
2. **orphan-families-b.json** — voc-, aud-, vis-, vit-.
   candidate roots: *wekʷ- "to speak" (vox, vocare), *h₂ew- "to
   hear, perceive" (audire; obey is oboedire, from audire — verify),
   *weyd- "to see" (videre; greek idea and history are this root too;
   wise/wit are germanic cognates), *gʷih₃- "to live" (vita; greek
   bios/zoon, english quick are cognates). words: vocal, voice,
   advocate, invoke, evoke, vocation, vowel / audio, audience,
   audible, audition, obey, audit / vision, visible, visit,
   supervise, provide, evidence, video, view, prudent / vital,
   vitamin, vivid, revive, survive, viable, convivial.
3. **orphan-families-c.json** — therm-, chron-, morph-, -meter,
   -crat, -phob, phil- (the greek set).
   candidate roots: *gʷʰer- "warm" (thermos), khronos (uncertain),
   morphe (uncertain), *meh₁- "to measure" (metron), kratos "power"
   (check the root), phobos "fear" (*bʰegʷ- "to flee" — verify),
   philos "dear, loving" (uncertain). words: thermal, thermometer,
   hypothermia / chronic, chronicle, synchronize, anachronism /
   metamorphosis, amorphous, morphology, morphine / diameter,
   parameter, barometer, perimeter, meter / democrat, aristocrat,
   autocrat, bureaucrat / xenophobe, hydrophobe, claustrophobia
   (-phob inside -phobia: judge it, report the call) / philosophy,
   philology, philanthropy, philharmonic.

## workflow

- read schema-02-affixes-draft.md, validate.py, and one existing
  curated family end to end in data.json (tend or sta) as the
  template before writing anything.
- fragment format: {"families": [...], "nodes": [...], "edges": [...]}.
  write ONLY your fragment file in import/. do not edit data.json,
  do not merge, do not deploy — the parent merges, validates, deploys.
- report back: families added with root + word counts, words you
  rejected and why, any word that already existed in another family,
  and anything uncertain (especially root calls).
