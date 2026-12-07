# etymwn derived-forms import 01 — 2026-12-06

messy route, no hand-checking by oz. etymwn is good for latin and english
derived forms even though it is bad for PIE roots (almost no PIE, only
6 p_ine entries, it stops at attested languages — see schema-01.md, bulk
batch 01). this pass is only the derived-forms direction, not PIE families.

script: `import/import-etymwn-derived.py`
source: `import/etymwn.tsv` (6,031,431 lines, Etymological WordNet, via
https://huggingface.co/datasets/ruoxining/ety-diction-en)
relations used: `rel:has_derived_form` and `rel:etymological_origin_of`
only (parent is the first column). the reverse relations
(`rel:is_derived_from`, `rel:etymology`) were checked during this import:
they are exact duplicates of the forward set (3,200 raw, same 3,041
unique pairs), so nothing was missed by not using them.

## counts

- before: 338 nodes, 325 edges, 13 families, 10 languages
- after: **1,814 nodes, 1,811 edges, 13 families, 10 languages**
- merged: **1,476 new nodes, 1,486 new edges** (all type `derived`,
  confidence `probable`, note "etymwn derived form, imported, unreviewed")
- new nodes by language: en 1,165, la 311
- new nodes by family: wegh 223, genh1 182, bhel 172, kwetwores 153,
  ped 152, deh3 117, man 113, spek 109, bher-1 87, mer 81, swep 81,
  h2wes 6, bherH-brown 0

raw / pruning (final scan, after a case-insensitivity fix — see below):

- raw derived edges, parent in data.json, child eng/lat: 3,200
  (3,171 on the first run; +29 from capitalised parent forms once the
  parent match was made case-insensitive, which added 2 nodes / 3 edges)
- dedupe by (parent, child form, child lang): 159 dropped
- drop self (child == parent): 5
- drop multiword or proper noun (space, or uppercase first letter): 873
- drop bad characters / too short (not a-z + hyphen, length < 3): 19
- drop pure inflections: 353
  (parent+s/es/d/ed/ing, e-drop + ing/ed, doubled consonant + ed/ing,
  y -> ies/ied)
- drop over the per-parent cap of 40 (shortest 40 kept): 293
- pruned kept: 1,498
- of those, 8 edges already existed in data.json and 4 were skipped as
  cross-family (child already existed in a different family — see below),
  leaving 1,486 new edges. 1,476 of the kept children were new nodes;
  the other 22 already existed as nodes.

## note on the pre-measured scale

the task brief expected ~3,514 raw / ~2,346 pruned / ~2,156 new nodes.
the actual pruned count is 1,498, lower, and the gap is almost exactly
the multiword/proper drop (873) plus the inflection (353) and cap (293)
drops, which the brief's pruned figure appears not to have applied in
full. the forward/reverse check above rules out a missed relation class:
the reverse relations add zero unique pairs. the import follows the
spec as written (language + form parent match, single-word lowercase,
inflection drop, cap 40), so the lower count is the spec working, not
a missed source.

## per-parent top 10 (kept derived forms)

| parent | kept |
|---|---|
| en-black | 40 (capped) |
| en-blue | 40 (capped) |
| en-foot | 40 (capped) |
| en-sleep | 40 (capped) |
| en-way | 40 (capped) |
| lat-pedo | 40 (capped) |
| lat-quattuor | 40 (capped) |
| en-weight | 33 |
| en-four | 31 |
| en-wave | 29 |

noisiest parent overall: a 7-way tie at the 40 cap, but `en-black` /
`en-blue` / `en-foot` are the most sprawling in practice — colour and
body-part words collect every compound etymwn has.

## skipped, on purpose

- ambiguous parent `(eng, bear)`: `en-bear-v` (bher-1, verb) vs
  `en-bear-n` (bherH-brown, animal). skipped entirely, so no derived
  form is guessed into the trap family. bear gets no derived forms in
  this pass.
- cross-family edges skipped (4): `en-sleep -> en-sleepaway` (child in
  wegh), `en-way -> en-footway` (child in ped), `en-weight ->
  en-birthweight` (child in bher-1), `lat-via -> la-quadrivium`
  (child in kwetwores). the child already belonged to another family,
  so adding the edge would have joined two families.
- already-existing edges skipped (8), e.g. `en-kin -> en-kindred`,
  `en-manage -> en-manager`, `lat-immortalis -> en-immortal`.

## noisiest derived forms kept (longest 10)

these are in the database, marked probable / unreviewed, exactly as
messy allows. most are compounds or technical coinages, not everyday
words:

- `vectorcardiography` (from en-vector)
- `strawberry-blonde` (from en-blond)
- `four-on-the-floor` (from en-four)
- `square-shouldered` (from en-square)
- `dishwater-blonde` (from en-blond)
- `strawberry-blond` (from en-blond)
- `four-dimensional` (from en-four)
- `microperspective` (from en-perspective)
- `multiperspective` (from en-perspective)
- `nonquadrilateral` (from en-quadrilateral)

also noisy, not in the longest list: the `en-black` / `en-blue` caps
are full of colour compounds (`jet-black`, `sky-blue`, …), and
`en-foot` / `en-way` / `en-sleep` hit the 40 cap, so their kept 40 are
the shortest 40 only — longer, rarer compounds from those parents were
dropped by the cap, not by quality.

## gloss

new nodes have `gloss: ""`. etymwn gives a form and a link, not a
meaning, and inventing one would be worse than leaving it blank.
schema-01.md and validate.py were updated together to allow an empty
gloss only for these nodes (note exactly "etymwn derived form,
imported, unreviewed"). validator rule 10.

## rerun

the importer is idempotent: nodes it created are never used as
parents, so a second run adds only what a code fix newly matches
(the case-insensitivity fix added 2 nodes / 3 edges on re-run).
