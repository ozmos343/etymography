# etymology explorer — draft 01

## the idea, restated

a word is a node. its roots are its ancestors, other words from the same root are its cousins. you can climb all the way back to the most primitive root in the system, or fan out sideways to see what else grew from the same root.

the point is not to settle what a word comes from. the point is to let you move through what we know, and see where it is solid, where it is reconstructed, and where it is contested. exploration over authority.

navigation is a 2d force graph: links pull, nodes push apart, families cluster. no fixed tree. drag, zoom, click a word to centre it.

## data model

### node

every form is its own node, even homonyms. bear (v.) and bear (n.) are two nodes, not one word with two meanings. that is the whole trap, and the model has to make it visible.

- `id`: stable, e.g. `en-bear-v`, `pie-bher-1`, `lat-ferre`
- `form`: as written, e.g. `bear`, `*bʰer-`, `ferre`
- `language`: e.g. `English`, `Latin`, `Greek`, `Proto-Germanic`, `Proto-Indo-European`, `Sanskrit`
- `gloss`: short meaning, e.g. `to carry, to bear children`
- `attested`: true / false. reconstructed forms are false, and carry a `*` in the form.
- `period`: when known, e.g. `old english`, `14c.`, `reconstructed`
- `kind`: `root`, `form`, `word`
- `note`: one or two sentences, plain language, no hedging buried in footnotes

### edge

edges are the etymology. a node can have more than one parent. a compound has two. a borrowing jumps languages. the graph is a directed graph, not a tree.

- `from`: parent id
- `to`: child id
- `type`: `inherited`, `borrowed`, `derived`, `compound`, `cognate`
  - `cognate` is for siblings that share a parent but do not derive from each other, e.g. Sanskrit `bharati` next to Latin `ferre`. useful for showing width without inventing a parent link.
- `confidence`: `attested`, `reconstructed`, `probable`, `disputed`, `folk`
- `source`: where this link comes from, e.g. `Etymonline *bher-`, `Wiktionary: bear`
- `source_url`: when there is one
- `note`: why we think this link exists, and what is uncertain about it

### visual language for uncertainty

uncertainty is a first-class visual, not a footnote.

- solid edge: attested derivation
- dashed edge: reconstructed / inferred
- dotted edge: disputed / probable
- faded node + `*`: reconstructed form, ghostlier than attested words
- grey / separate cluster: a different root that happens to look the same
- every edge keeps provenance on click: source, confidence, note

filters the explorer needs from the start:

- show / hide by confidence, so you can look at only the solid stuff, or only the arguments
- show / hide by language family, so you can isolate the Germanic branch, or the Latin branch
- highlight a node's ancestors, descendants, or cousins on click

## seed family 01: *bʰer- (1) “to carry, to bear children”

why this root first: it is big, familiar, and it shows all three branches at once, Germanic, Latin, Greek, from one PIE root. it also has the perfect homonym trap built in, and two honest disputes.

sources checked for this draft:

- Etymonline, *bher- (1): https://www.etymonline.com/word/*bher-
- Wiktionary, bear (etymology 2, verb): https://en.wiktionary.org/w/index.php?title=bear&diff=prev&oldid=90558549

note on spelling: Etymonline writes `*bher-`, Wiktionary writes `*bʰer-`. same root, different transcription conventions. the draft uses `*bʰer-` for the node, and records the variant in the note.

### nodes

#### root

- `pie-bher-1` — `*bʰer-` — Proto-Indo-European — “to carry, also to bear children” — reconstructed, not attested — kind: root

#### intermediates

- `pgmc-berana` — `*beraną` — Proto-Germanic — “to carry, bear” — reconstructed
- `lat-ferre` — `ferre` — Latin — “to bear, carry” — attested
- `grk-pherein` — `pherein` — Greek — “to carry, bear” — attested
- `san-bharati` — `bharati` — Sanskrit — “he carries, brings” — attested cognate, not a parent of the English words

#### Germanic leaves

- `en-bear-v` — `bear (v.)` — English — “to carry, convey, give birth to” — Old English `beran`
- `en-birth` — `birth` — English — Old English `byrþ`, from `*ber-` + `-ti`, “a bearing”
- `en-burden` — `burden` — English — Old English `byrðen`, “a load”
- `en-bairn` — `bairn` — English / Scots — Old English `bearn`, “child”, literally “that which is born”
- `en-barrow` — `barrow` — English — “a frame for carrying a load”
- `en-bier` — `bier` — English — “a frame for carrying the dead”

#### Latin leaves

- `en-fertile` — `fertile` — English, via Latin `fertilis`, from `ferre` — “bearing, productive”
- `en-transfer` — `transfer` — English, via Latin `transferre`, `trans-` “across” + `ferre` — literally “carry across”
- `en-prefer` — `prefer` — English, via Latin `praeferre`, `prae-` “before” + `ferre` — “carry before”
- `en-infer` — `infer` — English, via Latin `inferre`, `in-` “in” + `ferre` — “carry in”
- `en-offer` — `offer` — English, via Latin `offerre`, `ob-` “toward” + `ferre` — “carry toward”
- `en-suffer` — `suffer` — English, via Latin `sufferre`, `sub-` “under” + `ferre` — “carry under, bear up under”

#### Greek leaves

- `en-metaphor` — `metaphor` — English, via Latin `metaphora`, Greek `metaphora` “a transfer”, from `metapherein` “carry over”, `meta-` “over” + `pherein` — literally “a carrying over”
- `en-periphery` — `periphery` — English, via Greek `periphereia`, `peri-` “around” + `pherein` — “carrying around”
- `en-euphoria` — `euphoria` — English, via Greek `euphoria`, `eu-` “well” + `pherein` — “bearing well”
- `en-amphora` — `amphora` — English, via Latin `amphora`, Greek `amphoreus`, `amphi-` “both” + `phoreus` “bearer” — a jar carried by two handles
- `en-pheromone` — `pheromone` — English, Greek `pherein` “carry” + `hormone` — a chemical that carries a message

#### the trap: a different root

- `pie-bherH-brown` — `*bʰerH-` — Proto-Indo-European — “brown, bright” — reconstructed — kind: root, separate cluster
- `en-bear-n` — `bear (n.)` — English, the animal — Old English `bera`, Proto-Germanic `*berô`, PIE `*bʰerH-` “brown” — same spelling as `bear (v.)`, different root entirely

this pair is in the seed on purpose. if the explorer cannot show that these two `bear`s are not related, it has failed at the one thing that makes it interesting.

#### disputes, kept visible

- `en-bring` — `bring` — English — Etymonline lists it under `*bher- (1)`, other sources derive it separately. edge from `*beraną`, confidence: `disputed`. the graph shows the disagreement, it does not pick a winner.
- `en-ferret` — `ferret` — English, via Old French `furet`, probably from Latin `fur` “thief”, probably from `*bhor-` / `*bher-` “carry”. edge from `ferre`, confidence: `probable`. the “thief as carrier-away” link is probable, not certain.

### edges, in short

- `*bʰer-` → `*beraną`, `ferre`, `pherein`, `bharati` (cognate for the last): reconstructed, except the attested forms themselves
- `*beraną` → `bear (v.)`, `birth`, `burden`, `bairn`, `barrow`, `bier`: attested
- `*beraną` → `bring`: disputed
- `ferre` → `fertile`, `transfer`, `prefer`, `infer`, `offer`, `suffer`: attested
- `ferre` → `ferret`: probable
- `pherein` → `metaphor`, `periphery`, `euphoria`, `amphora`, `pheromone`: attested
- `*bʰerH-` → `bear (n.)`: reconstructed, separate cluster, no edge to `*bʰer-`

count for this seed: 25 nodes, 24 edges. small enough to hand-check, big enough to feel like a graph instead of a list.

## interaction, first pass

- search / type a word, it centres, its neighbours expand one hop
- click a node: highlight ancestors, descendants, cousins; detail panel shows form, language, gloss, confidence, source, note
- drag any node to rearrange the cluster; the layout settles again
- breadcrumb trail: the path you took to get here, so you can climb back to the root or jump sideways
- “show me the root” button: centres the most primitive root in the current cluster
- “show me cousins” button: expands all words sharing the current node's parent

later, not now: time as a dimension, a slider or a vertical pull toward older forms; sound / IPA from the existing lexicon; user notes on a node.

## what this is not

- not a single source of truth. every edge carries its source and its confidence, and disputed edges stay disputed.
- not a Wiktionary import yet. the import question comes after the seed proves the model. Wiktionary is the big open source, but it is inconsistent and noisy, and Etymonline is cleaner to read but not open data. that decision is still open.
- not the full hub build yet. eventual home is probably `etymology.casuconsulto.click`, following the subdomain pattern, but the seed lives as a draft first.

## next steps

1. agree / correct this seed. especially: is `bring` in or out, and is `ferret` worth keeping as the probable case?
2. pick seed family 02. good candidates: `*ǵenh₁-` “give birth, beget” (kin, kind, genus, generate, nation, nature), or `*ped-` “foot” (foot, pedal, pedestrian, pedigree).
3. build the first working prototype on the seed data only, 25 nodes, with the confidence filters and the detail panel. verify in a real browser before calling it anything.
4. only then decide the import route: hand-curated growth, Wiktionary parse, or a mix, curated roots with imported leaves.

## open questions

- do reconstructed forms get their own visual treatment beyond the `*` and fading, or is that enough?
- do we want a time axis at all in v1, or keep it purely topological and add time later?
- how do we handle a word with two equally good parents, show both at full strength, or rank them?
- what is the seed size that feels right to explore: 25, or is that too small to get lost in?
