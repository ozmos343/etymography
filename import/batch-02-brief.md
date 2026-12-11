# etymography affix batch 02 — brief (oz, Dec 10, 2026)

oz: "both, as much as we can do right" — more words split into the pieces
we have AND more new pieces. quality over quantity: a false split is
worse than a missing split.

## where things stand (checked Dec 10, 2026, data.json)

- 2,222 nodes, 3,019 edges, 25 families, schema v2.
- pieces already live: 102 affix nodes (37 prefixes, 33 stems, 32 suffixes),
  914 component edges, 701 words using a piece, 803 nodes in the pieces view.
- all of import/affix-{prefixes,stems,suffixes}.json is already merged.
  nothing is waiting on disk; batch 02 is new work.
- 841 english words have NO component edge at all. many are genuinely
  monomorphemic (bear, bring, build, blind, blue) or their pieces are not
  among the 102 — only add an edge where the piece is really in the word.
- 18 pieces have ZERO words attached (orphans): ab-, -ant, dict-, port-,
  ject-, mit-, duc-, voc-, therm-, chron-, morph-, -meter, -crat, -phob,
  phil-, aud-, vis-, vit-. most of their words are not in the database at
  all (the db is family-based, 25 PIE families; dictate / transport /
  project / transmit are not in it). fill an orphan ONLY from a word
  already in data.json whose family genuinely fits — never by inventing a
  word, a family, or a wrong-family assignment. if an orphan cannot be
  filled honestly, leave it and say so in the report.
- lemmas are thin: only 7 form_of edges in the whole db. where a lemma
  decomposes (intend = in- + tend-), add the component edges on the lemma.

## standing rules (oz, Dec 6–7, 2026)

- semantic affixes only. pure inflection (plural / past / gerundive
  endings etc.) is excluded — it changes how a word fits a sentence, it
  does not make a new word.
- a word splits only into pieces actually in it. no clever-looking false
  splits (bring is not br- + -ing; ablaze is not ab- + laze).
- homophones stay separate nodes: directional in- (PIE *en 'in') vs
  negative in- (PIE *ne- 'not') are already two nodes, aff-in and
  aff-in-neg — follow that pattern, never merge distinct pieces that
  happen to look alike.
- every affix node: gloss (never invented — quote the source sense),
  note, at least one source (Etymonline or Wiktionary, with url).
  every component edge: confidence honest (attested / reconstructed /
  probable / disputed), note where it is not obvious, source where
  available. do not invent a gloss for a word that has none.
- NO new families. NO new languages (the 11 are pie, pgmc, en, ang, la,
  grc, sa, non, got, hit, pit). a new word node is allowed ONLY if it
  already belongs to one of the 25 families — otherwise leave it out and
  report it as a gap, do not force it.

## schema / format (see schema-02-affixes-draft.md, validate.py)

- affix node: {id: "aff-<name>", form, display, language, gloss,
  attested: true, kind: "affix", family_id: null, note, sources: [{name,
  url}], affix_role: "prefix"|"stem"|"suffix"}. id must not collide with
  any existing node id. display keeps the hyphen on the joining side
  ("-ion", "in-", "tend-").
- component edge: {id: "<from>--<to>--component", from: affix id, to:
  word/lemma id, type: "component", confidence, note, sources}. the
  (from, to, type) triple must not already exist in data.json — check
  before adding.
- fragment files are {"nodes": [...], "edges": [...]} only. the parent
  merges; workers do NOT touch data.json.
- after the merge the parent runs validate.py — it must pass clean.

## the three fragments (built in parallel)

1. **batch-02-existing.json** — decompose words into the 102 pieces we
   have. audit every english word with no component edge (841 of them;
   list in the parent's message / data.json — compute it, do not guess),
   plus latin/greek words where a piece genuinely applies. output:
   component edges only, no new nodes except lemmas that need to exist
   to carry a decomposition (kind "lemma", family of the word family).
   report: how many words audited, how many edges added, the words you
   deliberately left out and why (monomorphemic / piece not in the 102).
2. **batch-02-new-affixes.json** — new prefixes + suffixes. choose them
   by what the database already holds: a new piece earns its place by
   having real db words to attach to (check first, propose the piece
   second). aim roughly 15–25 new pieces, each with at least 2 words,
   ideally more. candidates to verify, not to assume: co-, counter-,
   extra-, hyper-, macro-, micro-, neo-, pan-, pseudo-, ultra-, -acy,
   -an/-ian, -ary, -ate, -cide, -ette, -fy, -gram, -ure, -ology. output:
   new affix nodes + component edges. report: pieces added, words each
   covers, candidates you rejected and why.
3. **batch-02-stems-orphans.json** — new stems + orphan fill. new stems
   chosen the same way (db words first): verify candidates like cap-/
   cept-, cred-, fac-/fect-, grad-/gress-, leg-, loc-, nat-, nov-,
   path-, rupt-, sci-, sens-, struct-, tract-, vers-/vert-, viv-.
   plus: fill the 18 orphans from words already in data.json where the
   family genuinely fits (ab- and -ant have real candidates — flagrant,
   euphoriant, flame-retardant, pedant for -ant; check ab- by hand, most
   substring hits are false). output: new stem nodes + component edges
   (to existing words only, unless a new word genuinely belongs to one
   of the 25 families). report: orphans filled / left unfilled with
   reasons, stems added, words each covers.

## workflow

- read schema-02-affixes-draft.md, validate.py, and
  import/affix-{prefixes,stems,suffixes}.json as the format template
  before writing anything.
- verify every claim against data.json and, where the etymology is not
  already in the db, against Etymonline / Wiktionary (web search is
  fine for this — these are reference facts, not live state).
- write ONLY your fragment file. do not edit data.json, do not merge,
  do not deploy. report back counts + the rejected list + anything
  uncertain, so the parent can merge, validate and deploy.
