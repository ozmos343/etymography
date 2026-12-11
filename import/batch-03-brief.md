# etymography affix batch 03 — brief (oz, Dec 11, 2026)

oz picked all four next-steps after batch 02 ("1. 3, 4" then "fuck
it, 2 as well"). cleanup, isolation fix, panel layout and the orphan
families are done and live. this is batch 03: more pieces and words,
now that the database has 41 families to decompose.

## where things stand (checked Dec 11, 2026, data.json)

- 2,503 nodes, 3,736 edges, 41 families, schema v2.
- 123 affix pieces, 1,387 component edges, ZERO orphan pieces.
- 697 english words still have no component edge at all. some are
  monomorphemic, some are new orphan-family words whose piece is not
  on the surface (duke, voice, crony, the -cracy words), some are
  decomposable into pieces we already have.
- many words carry exactly one piece edge but contain a second real
  piece: predict (dict- linked, pre- not), transport (port- linked,
  trans- not), thermometer (therm- linked, -meter not), chronometer
  (chron- linked, -meter not). the orphan-family workers deliberately
  added only their own piece; the rest is this batch's job.

## standing rules (oz, Dec 6–7, 2026 + batch 02/orphan practice)

- semantic affixes only; pure inflection excluded.
- a word splits only into pieces actually in it. no false splits.
  the piece has to be in the word, not just its ancestry (voice does
  not get voc-, duke does not get duc-).
- homophones stay separate nodes (aff-in vs aff-in-neg pattern).
- every affix node: real gloss (quoted sense), note, ≥1 source
  (Etymonline/Wiktionary with url). every component edge: honest
  confidence, note where not obvious, source where available.
- NO new families in this batch, NO new languages (pie, pgmc, en,
  ang, la, grc, sa, non, got, hit, pit). new word nodes only if they
  genuinely belong to one of the 41 families — prefer edges on words
  already in the db.
- check every node id and (from, to, type) triple against data.json;
  no collisions, no duplicates.

## schema / format (see schema-02-affixes-draft.md, validate.py)

- affix node: {id: "aff-<name>", form, display, language, gloss,
  attested: true, kind: "affix", family_id: null, note, sources,
  affix_role: "prefix"|"stem"|"suffix"}.
- component edge: {id: "<from>--<to>--component", from, to,
  type: "component", confidence, note, sources}.
- fragments are {"nodes": [...], "edges": [...]}. parent merges.

## the three fragments (built in parallel, disjoint by design)

1. **batch-03-undecomposed.json** — words with NO component edge,
   decomposed into the existing 123 pieces. audit every english word
   with no piece (697; compute the list from data.json, do not guess)
   plus latin/greek words where a piece genuinely applies. edges
   only, no new nodes except lemmas that must exist to carry a
   decomposition. report: audited count, edges added, left-out
   classes with examples.
2. **batch-03-second-piece.json** — words that already use one piece
   but contain another real one. audit every word with ≥1 component
   edge for additional pieces among the existing 123 (predict needs
   pre-, thermometer needs -meter, transport needs trans-, and so
   on across the whole db, not just the new families). edges only.
   report: audited count, edges added, notable rejections.
3. **batch-03-new-pieces.json** — new affix pieces chosen by what the
   db already holds, each with ≥2 real db words. batch 02 rejected
   macro-, ultra-, -fy, -gram at one word each — recheck them against
   the bigger db, and look at what the orphan families made possible
   (-cracy has 6 words waiting; -metry, geo-, tele-, -scope and
   friends are candidates to verify, not assume). aim roughly 10–20
   new pieces. new affix nodes + component edges. report: pieces
   added with word counts, candidates rejected and why.

## workflow

- read schema-02-affixes-draft.md, validate.py, and
  import/affix-{prefixes,stems,suffixes}.json as format templates.
- verify etymologies against Etymonline / Wiktionary where the db
  does not already establish them.
- write ONLY your fragment file. do not edit data.json, do not merge,
  do not deploy. report counts + rejections + uncertainties.
