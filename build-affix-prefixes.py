#!/usr/bin/env python3
"""Build import/affix-prefixes.json — prefixes fragment, affix batch 01.

Reads data.json (read-only) to validate targets. Writes the fragment only.
Does NOT touch data.json. Does NOT commit.

Every component edge here is verified by one of:
  - a Wiktionary category ("English terms prefixed with X-") on the word page, or
  - an Etymonline word page that states the prefix decomposition, or
  - the word's own note in data.json stating the decomposition (translucent only).
No edge is by string matching alone.

Lemma rule (oz, 2026-12-07): when a component edge goes to a word form,
the form's lemma gets the same edge if the lemma itself contains the piece
(and NOT the suffix that made the form). The builder checks every target
against data.json's form_of edges and lemma nodes and reports the count.
In this db the form/lemma structure only covers the tend-/sist- test cluster
(6 lemma nodes, 7 form_of edges), and none of this fragment's 246 targets
participates in it, so the lemma-edge count is 0 — verified, not assumed.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).with_name("data.json")
OUT = pathlib.Path(__file__).with_name("import") / "affix-prefixes.json"

# ---------------------------------------------------------------- nodes
# affix_id -> (form, language, gloss, note, source_name, source_url)
NODES = {
 "aff-un": ("un-", "ang",
  "not, opposite of; reversal, deprivation, removal",
  "Two Old English sources merged in one English prefix: un- (1) of negation, from OE un-, PGmc *un-, PIE *n-, combining form of PIE *ne- 'not'; un- (2) of reversal and deprivation, from OE on-/un-, PGmc *andi-, PIE *anti 'against, opposite'. Etymonline treats them as un- (1) and un- (2).",
  "Etymonline un-", "https://www.etymonline.com/word/un-"),
 "aff-re": ("re-", "la",
  "back, back from, back to the original place; again, anew, once more; undoing, backward",
  "From Old French re-, Latin re-, PIE *ure 'back' (de Vaan) or *wret-/*wert- 'to turn' (Watkins). Reduced to red- before vowels and h.",
  "Etymonline re-", "https://www.etymonline.com/word/re-"),
 "aff-dis": ("dis-", "la",
  "lack of, not; opposite of, do the opposite of; apart, away",
  "From Old French des-, Latin dis- 'apart, asunder, not, un-', PIE *dis- 'apart, asunder', secondary form of *dwis-, related to bis and duo. Assimilates to dif- before f-, di- before voiced consonants.",
  "Etymonline dis-", "https://www.etymonline.com/word/dis-"),
 "aff-mis": ("mis-", "ang",
  "bad, wrong; badly, wrongly; failed, mistaken",
  "From Middle English mys-, mis-, Old English mis-, PGmc *missa- 'wrongly, badly', from *missaz (whence also miss), PIE *mit-stos 'mutual, reciprocal', from *meyt(h2)- 'to replace, switch, exchange, swap', extended from *mey- 'to change'. The PIE root is marked uncertain on Wiktionary.",
  "Wiktionary mis-", "https://en.wiktionary.org/wiki/mis-"),
 "aff-pre": ("pre-", "la",
  "before, in front of (in time or place)",
  "From Old French pre-, Medieval Latin pre-, Latin prae 'before in time or place', PIE *peri-, extended form of *per- (1) 'forward'.",
  "Etymonline pre-", "https://www.etymonline.com/word/pre-"),
 "aff-post": ("post-", "la",
  "after, behind, afterward",
  "From Latin post 'behind, after, afterward', from *pos-ti, PIE *apo-.",
  "Etymonline post-", "https://www.etymonline.com/word/post-"),
 "aff-anti": ("anti-", "grc",
  "against, opposed to, opposite of, instead",
  "From Old French anti-, Latin anti-, Greek anti, PIE *anti 'against' (also 'in front of, before', root *ant- 'front, forehead'). Shortened to ant- before vowels and h. In a few English words (anticipate, antique) anti- represents Latin ante-, not anti-.",
  "Etymonline anti-", "https://www.etymonline.com/word/anti-"),
 "aff-de": ("de-", "la",
  "down, off, away, from among, down from; down to the bottom, totally (intensive/completive); undo, reverse, privative",
  "From Latin de, PIE demonstrative stem *de-. As a living prefix in English its primary function is privative/reversive (defrost, defuse, de-escalate); in older borrowings it is often intensive/completive.",
  "Etymonline de-", "https://www.etymonline.com/word/de-"),
 "aff-ex": ("ex-", "la",
  "out of, from; upwards, completely, deprive of, without; former",
  "From Latin ex, PIE *eghs 'out'. Reduced to e- before b/d/g, consonantal i/l/m/n/v. The intensive sense ('thoroughly') is common in borrowings such as expect.",
  "Etymonline ex-", "https://www.etymonline.com/word/ex-"),
 "aff-sub": ("sub-", "la",
  "under, beneath; behind; from under; resulting from further division; inferior, subordinate; somewhat, partial",
  "From Latin sub, PIE *(s)up-, variant of *upo 'under'. Assimilated before c/f/g/p/r/m; su- before s-.",
  "Etymonline sub-", "https://www.etymonline.com/word/sub-"),
 "aff-super": ("super-", "la",
  "above, over; over, beyond",
  "From Latin super, PIE *(s)uper-, variant of *uper 'over'. Appears as sur- in words via Old French.",
  "Etymonline super-", "https://www.etymonline.com/word/super-"),
 "aff-inter": ("inter-", "la",
  "between, among, during",
  "From Latin inter, PIE *enter 'between, among', comparative of *en 'in'. Appears as entre- in French borrowings; intel- before l- in Latin.",
  "Etymonline inter-", "https://www.etymonline.com/word/inter-"),
 "aff-trans": ("trans-", "la",
  "across, beyond, through, on the other side of; go beyond",
  "From Latin trans, PIE *tra-, variant of *tere- (2) 'cross over, pass through, overcome'.",
  "Etymonline trans-", "https://www.etymonline.com/word/trans-"),
 "aff-over": ("over-", "ang",
  "above; highest; across; higher in power or authority; too much; above normal; outer; beyond in time, too long",
  "From Old English ofer, PIE *uper 'over'.",
  "Etymonline over-", "https://www.etymonline.com/word/over-"),
 "aff-under": ("under-", "ang",
  "beneath, under; less than, deficient, insufficient; subordinate to",
  "From Middle English under-, Old English under-, PGmc *under, PIE *(H)ndher 'below' and *h1nter 'inside'.",
  "Wiktionary under-", "https://en.wiktionary.org/wiki/under-"),
 "aff-out": ("out-", "ang",
  "motion/direction from within; removal; to a full end, completely; beyond the bounds of",
  "From Old English ut, PGmc *ut-, PIE *widh- 'up, out'.",
  "Etymonline out-", "https://www.etymonline.com/word/out-"),
 "aff-fore": ("fore-", "ang",
  "before in time, rank, position; front part; earliest time",
  "From Old English fore-, PGmc *fura 'before', PIE *prae-, extended form of *per- (1) 'forward'.",
  "Etymonline fore-", "https://www.etymonline.com/word/fore-"),
 "aff-non": ("non-", "la",
  "not, lack of; sham",
  "From Anglo-French noun-, Old French non-, Latin non 'not', from Old Latin noenum (*ne oinom, PIE *ne- 'not' + *oi-no- 'one'). Mere negation or absence, as against un-, which gives the opposite.",
  "Etymonline non-", "https://www.etymonline.com/word/non-"),
 "aff-a": ("a-", "grc",
  "not, without",
  "Greek a-, an- (the alpha privative), PIE *ne- 'not'. an- before vowels. Distinct from Old English a- (1) (aflame, akin, afoot, from OE an 'on, in, into') and from Latin a-/ab- 'away' (aff-ab): Etymonline lists three separate a- prefixes.",
  "Etymonline a-", "https://www.etymonline.com/word/a-"),
 "aff-ab": ("ab-", "la",
  "away, from, from off, down; disjunction, separation, departure",
  "From Latin ab, PIE *apo- 'off, away'. Reduced to a- before m/p/v; abs- before c/q/t. No English word in data.json yet attests it; the prefix is added sourced, with zero component edges.",
  "Etymonline ab-", "https://www.etymonline.com/word/ab-"),
 "aff-be": ("be-", "ang",
  "near, in, by, during, about; around",
  "From Old English be-/bi, PGmc *bi 'around, about', PIE *bhi, reduced form of *ambhi- 'around'.",
  "Etymonline be-", "https://www.etymonline.com/word/be-"),
 "aff-en": ("en-", "la",
  "in; into; put in or on; cause to be, make into; intensive",
  "en- (1): from French en-, Latin in- (PIE *en 'in'); en- (2): Greek en 'in'. Assimilates to em- before p/b/m/l/r.",
  "Etymonline en-", "https://www.etymonline.com/word/en-"),
 "aff-pro": ("pro-", "la",
  "forward, forth, toward the front; beforehand, in advance; taking care of; in place of, on behalf of",
  "From Latin pro / Greek pro, PIE *pro-, extended form of *per- (1) 'forward'. The modern 'in favor of' sense is 19th century.",
  "Etymonline pro-", "https://www.etymonline.com/word/pro-"),
 "aff-retro": ("retro-", "la",
  "backwards; behind",
  "From Latin retro, probably the ablative of *reteros, based on re- 'back'.",
  "Etymonline retro-", "https://www.etymonline.com/word/retro-"),
 "aff-semi": ("semi-", "la",
  "half; partial, incomplete; somewhat, rather, quasi-",
  "Borrowed from Latin semi- 'half', PIE *semi-/*semi 'half'. Cognate with Greek hemi- and English sam.",
  "Wiktionary semi-", "https://en.wiktionary.org/wiki/semi-"),
 "aff-bi": ("bi-", "la",
  "two, having two, twice, double, doubly, twofold, once every two",
  "From Latin bi-, Old Latin dvi-, PIE *dwo- 'two'. bin- before vowels.",
  "Etymonline bi-", "https://www.etymonline.com/word/bi-"),
 "aff-tri": ("tri-", "la",
  "three, having three, once every three",
  "From Latin tres (neuter tria) / Greek trias, treis, PIE *trei- 'three'. Of Latin and Greek origin.",
  "Etymonline tri-", "https://www.etymonline.com/word/tri-"),
 "aff-mono": ("mono-", "grc",
  "one, single, alone; containing one",
  "From Greek monos 'single, alone', PIE *men- (4) 'small, isolated'.",
  "Etymonline mono-", "https://www.etymonline.com/word/mono-"),
 "aff-multi": ("multi-", "la",
  "many, many times, much",
  "From Latin multus 'much, many', PIE *ml-to-, root *mel- (2) 'strong, great, numerous'. mult- before vowels.",
  "Etymonline multi-", "https://www.etymonline.com/word/multi-"),
 "aff-poly": ("poly-", "grc",
  "many, much, multi-, one or more",
  "From Greek polys 'much', PIE *pele- (1) 'to fill'. The Greek equivalent of Latin multi-.",
  "Etymonline poly-", "https://www.etymonline.com/word/poly-"),
 "aff-auto": ("auto-", "grc",
  "self, one's own, by oneself, of oneself",
  "From Greek autos 'self, same'. aut- before vowels, auth- before aspirates. From 1895 also 'automobile'.",
  "Etymonline auto-", "https://www.etymonline.com/word/auto-"),
 "aff-tele": ("tele-", "grc",
  "far, far off, operating over distance",
  "Word-forming element of Greek origin, from Greek tele 'far off, afar, at or to a distance', related to teleos (genitive telos) 'end, goal, completion, result', PIE *kwel- (2) 'far' in space or time. tel- before vowels. Built here as a prefix; do not also build it as a stem.",
  "Etymonline tele-", "https://www.etymonline.com/word/tele-"),
 "aff-in-neg": ("in-", "la",
  "not, opposite of, without",
  "Negative Latin in- 'not', PIE *ne- 'not', cognate with Greek an- and Old English un-. im-/il-/ir- by assimilation of -n- with the following consonant. Distinct from directional in- (aff-in, PIE *en 'in'): the two Latin prefixes are unrelated homophones; Etymonline lists them as in- (1) 'not' and in- (2) 'in'. One node covers all allomorphs (im-/il-/ir-).",
  "Etymonline in-", "https://www.etymonline.com/word/in-"),
}

# ---------------------------------------------------------------- edges
# affix_id -> list of word forms (no language prefix; all en- nodes).
# Every word was verified: Wiktionary "English terms prefixed with X-" category,
# or an Etymonline/Wiktionary word page stating the decomposition (ETYM_NOTES),
# or the word's own note in data.json (translucent).
TARGETS = {
 "aff-un": ["unbirth","unbishop","unblack","unblue","unexpected","unfetter","ungender","unhypnotic","unkind","unkindred","unmanacle","unmanageable","unmorbid","unnature","unobvious","unpardonable","unrespect","unspectacular","unsufferable","unsurrendering","unsuspect","unwayed","unweight"],
 "aff-re": ["rebirth","respect","rebleach","reconvey","redate","reendow","reflame","regender","regenesis","remanufacture","reweight","rerender","rescope","retransfer","recommend","render"],
 "aff-dis": ["disrespect","disburden","discommend","disprefer","disendow","dismortgage"],
 "aff-mis": ["misdate","misrender","misinfer","misrespect"],
 "aff-pre": ["preferment","prefetch","premorbid","premortal","predose","preweight","presleep","prefer"],
 "aff-post": ["postdate","posthypnotic","postdose","postgenderism","postsleep","postfertile"],
 "aff-anti": ["antigene","antiblue","antiblack","antigender","antimurder","antisleep","antiking","antinature","antihypnotic","antiskeptic","antibirth","antidote"],
 "aff-de": ["descope","demanufacture","dephlegm","deweight","defend","demand","despise","deviate"],
 "aff-ex": ["execute","expect","emancipate"],
 "aff-sub": ["subspecies","subgenre","subgeneration","subsquare","subcommand","subfertile","submanager","subquadruple","subscope","subaspect"],
 "aff-super": ["superwave","supermorbid","supergene","supernation","superspectacle","superspectacular","supermanager","superspecies","superscope","superinspect"],
 "aff-inter": ["intergender","intervehicle","interbring","interwave","intergene"],
 "aff-trans": ["transgender","transnature","transfer","transit","translucent"],
 "aff-over": ["overburden","overgenerate","overdate","overdemand","oversleep","oversquare","overpedal","overmanipulate","overspeculate","overking","overkind","overweigh","overobvious","overmanage"],
 "aff-under": ["underweight","underdose","undermaintain","undersleep","underbring","underkind","undermanage"],
 "aff-out": ["outgeneral","outmaneuver","outsleep","outmanage","outbring","outsuffer","outfoot"],
 "aff-fore": ["foreweigh","foreking","foreway","foredate","forebring"],
 "aff-non": ["nonmortal","nonmorbid","nongender","nonmurder","nonhypnotic","nonmanual","nonbleach","nonblue","nonmanager","nondonor","nonmortuary","nonking","nonnature","nonbirth","nondemand","nonobvious","nonpedestrian","nonsleep","nonspectacular","nonpedigree","nonsquare","nonquadrilateral","nonquarantine","nonsoporific","nonskeptic","nonsuspect","nonblack","nonfertile","nonmortgage"],
 "aff-a": ["agender","amaranth","anecdote"],
 "aff-ab": [],
 "aff-be": ["become","betray","bespectacled","beblind","beweigh","bewag","bewave","besleep"],
 "aff-en": ["emblaze","engender","enfetter","enlighten"],
 "aff-pro": ["prospect","progenesis"],
 "aff-retro": ["retrogenesis"],
 "aff-semi": ["semispecies"],
 "aff-bi": ["bivector","bigender","bimanual"],
 "aff-tri": ["tripod","trispectrum","trigeneration","tri-quarter"],
 "aff-mono": ["monospecies"],
 "aff-multi": ["multimorbid","multigenre","multispecies","multidose","multivehicle","multigender","multiperspective","multination","multidate","multimanager","multicommand","multiquarter"],
 "aff-poly": ["polyspectrum"],
 "aff-auto": ["autohypnosis","autohypnotic","autogenerate","autogeneration"],
 "aff-tele": ["telegenesis","telecommand","telemanipulate"],
 # existing affix nodes receiving new edges:
 "aff-in": ["income","inspect","inbring","inblind","immanacle","infer","inhume","illuminate","illustrate"],
 "aff-con": ["comorbid","cogenerate","comanager","cobishop","cogenesis","comanage","command","commend"],
 "aff-in-neg": ["insomnia","insufferable","immortal","infertile"],
}

# word -> (note, source_name, source_url) for edges attested by a word page
# rather than by a Wiktionary prefix category. All pages fetched 2026-12-07.
ETYM_NOTES = {
 "recommend": ("Etymonline (recommend entry, on the commend page): from Latin re-, here perhaps an intensive prefix, + commendare 'commit to one's care'.",
   "Etymonline commend", "https://www.etymonline.com/word/commend"),
 "render": ("Etymonline (render entry, linked from the execute page): from Vulgar Latin *rendere, a variant of Latin reddere 'give back, return, restore', from red- 'back' + dare 'to give'.",
   "Etymonline execute", "https://www.etymonline.com/word/execute"),
 "prefer": ("Etymonline: from Latin praeferre 'place or set before, carry in front', from prae 'before' + ferre 'to carry'.",
   "Etymonline prefer", "https://www.etymonline.com/word/prefer"),
 "antidote": ("Wiktionary: from Greek antididomi 'to give in return, repay', from anti 'against' + didomi 'to give'.",
   "Wiktionary antidote", "https://en.wiktionary.org/wiki/antidote"),
 "defend": ("Etymonline: from Latin defendere 'ward off, protect', from de 'from, away' + -fendere 'to strike, hit, push'.",
   "Etymonline defend", "https://www.etymonline.com/word/defend"),
 "demand": ("Etymonline: from Latin demandare 'entrust, charge', from de- 'completely' + mandare 'to order'.",
   "Etymonline demand", "https://www.etymonline.com/word/demand"),
 "despise": ("Etymonline: from Latin despicere 'look down on, scorn', from de- 'down' + spicere/specere 'to look at'.",
   "Etymonline despise", "https://www.etymonline.com/word/despise"),
 "deviate": ("Etymonline: from Late Latin deviare 'to turn aside', from Latin phrase de via, from de 'off' + via 'way'.",
   "Etymonline deviate", "https://www.etymonline.com/word/deviate"),
 "execute": ("Etymonline: from Latin exequi/exsequi 'to follow out', from ex- 'out' + sequi 'follow'.",
   "Etymonline execute", "https://www.etymonline.com/word/execute"),
 "expect": ("Etymonline: from Latin expectare/exspectare 'await, look out for', from ex- 'thoroughly' + spectare 'to look'.",
   "Etymonline expect", "https://www.etymonline.com/word/expect"),
 "emancipate": ("Etymonline: from Latin emancipare 'put (a son) out of paternal authority', from assimilated form of ex- 'out, away' + mancipare 'deliver, transfer or sell'. The em- is ex- assimilated before m, NOT en-.",
   "Etymonline emancipate", "https://www.etymonline.com/word/emancipate"),
 "transfer": ("Etymonline: from Latin transferre 'bear across, carry over', from trans 'across, beyond' + ferre 'to carry'.",
   "Etymonline transfer", "https://www.etymonline.com/word/transfer"),
 "transit": ("Etymonline: from Latin transire 'cross over, go over', from trans 'across, beyond' + ire 'to go'.",
   "Etymonline transit", "https://www.etymonline.com/word/transit"),
 "translucent": ("data.json note: 'From Latin translucentem, shining through, from trans-, through, + lucere, to shine'; Wiktionary: from Latin translucens, accusative of translucens, present participle of translucere.",
   "Wiktionary translucent", "https://en.wiktionary.org/wiki/translucent"),
 "command": ("Etymonline: from Vulgar Latin *commandare, from Latin commendare 'to recommend, entrust to'; the commend entry on the same page gives commendare as com- + mandare.",
   "Etymonline command", "https://www.etymonline.com/word/command"),
 "commend": ("Etymonline: from Latin commendare 'to commit to the care or keeping (of someone)', from com-, here perhaps an intensive prefix, + mandare 'to commit to one's charge'.",
   "Etymonline commend", "https://www.etymonline.com/word/commend"),
 "infer": ("Etymonline: from Latin inferre 'bring into, carry in', from in- 'in' (in- (2)) + ferre 'to carry'.",
   "Etymonline infer", "https://www.etymonline.com/word/infer"),
 "inhume": ("Wiktionary: from Latin in and humo 'to bury'.",
   "Wiktionary inhume", "https://en.wiktionary.org/wiki/inhume"),
 "illuminate": ("Etymonline (illumination entry, on the illuminate page): from Latin illuminare 'to throw into light', from assimilated form of in- 'in, into' + lumen 'light'.",
   "Etymonline illuminate", "https://www.etymonline.com/word/illuminate"),
 "illustrate": ("Etymonline (illustration entry, on the illustrate page): from Latin illustrare 'light up, make light', from assimilated form of in- 'in' + lustrare 'make bright, illuminate'.",
   "Etymonline illustrate", "https://www.etymonline.com/word/illustrate"),
 "amaranth": ("Etymonline: from Greek amarantos 'unfading, undecaying', from a- 'not' + stem of marainein 'die away, waste away, decay'.",
   "Etymonline amaranth", "https://www.etymonline.com/word/amaranth"),
 "anecdote": ("Etymonline: from Greek anekdota 'things unpublished', from an- 'not' + ekdotos 'published'. an- is a- before vowels.",
   "Etymonline anecdote", "https://www.etymonline.com/word/anecdote"),
 "enlighten": ("Etymonline: 'see en- (1) + lighten'.",
   "Etymonline enlighten", "https://www.etymonline.com/word/enlighten"),
}

# Wiktionary category label overrides: (affix, word) -> category suffix.
# Default is the affix form (e.g. "un-"); aff-con defaults to "co-",
# aff-in-neg defaults to "in-".
CAT_OVERRIDE = {
 ("aff-in-neg", "immortal"): "im-",
 ("aff-in-neg", "infertile"): "in- (inverse)",
 ("aff-a", "agender"): "a- (not)",
 ("aff-non", "nonblack"): "non- (not)",
 ("aff-non", "nonfertile"): "non- (not)",
 ("aff-non", "nonmortgage"): "non- (not)",
}
CAT_DEFAULT = {"aff-con": "co-", "aff-in-neg": "in-", "aff-in": "in-"}

# Extra sense-disambiguation bits appended to Wiktionary-category edge notes.
EXTRA = {
 ("aff-in", "income"): " English in- formation (in- + come); linked to Latin in- (2), the prefix English uses for this pattern, not a Latin borrowing.",
 ("aff-in", "inbring"): " English in- formation (in- + bring); linked to Latin in- (2), the prefix English uses for this pattern, not a Latin borrowing.",
 ("aff-in", "inblind"): " English in- formation (in- + blind); linked to Latin in- (2), the prefix English uses for this pattern, not a Latin borrowing.",
 ("aff-in", "inspect"): " in- + specere 'to look at' (directional 'into').",
 ("aff-in", "immanacle"): " im- is in- assimilated before m; directional 'into' (put into manacles).",
 ("aff-in-neg", "insomnia"): " Negative sense confirmed by the etymology: in- + somnus 'sleep'.",
 ("aff-in-neg", "insufferable"): " Negative sense confirmed by the etymology: in- + sufferable.",
 ("aff-in-neg", "immortal"): " im- is in- (negative) assimilated before m: in- + mortal.",
 ("aff-in-neg", "infertile"): " in- (inverse) + fertile.",
 ("aff-en", "emblaze"): " em- is en- assimilated before b.",
}
CON_NOTE = " co-/com- is the assimilated form of con- (com- before b/m/p, co- before vowels and h)."

def main():
    """Validate NODES/TARGETS against data.json, write the fragment.

    Collects every error before exiting (like validate.py) so one run
    reports all bad targets at once. Writes import/affix-prefixes.json
    only; merging is merge-affix-batch-01.py's job.
    """
    d = json.loads(ROOT.read_text())
    db_nodes = {n["id"]: n for n in d["nodes"]}
    db_edge_ids = {e["id"] for e in d["edges"]}
    db_comp = {(e["from"], e["to"]) for e in d["edges"] if e["type"] == "component"}
    langs = {l["id"] for l in d["languages"]}
    errs = []

    # --- lemma rule inputs: form_of edges (lemma -> form) and lemma nodes
    lemma_of = {}  # form id -> lemma id
    for e in d["edges"]:
        if e["type"] == "form_of":
            lemma_of[e["to"]] = e["from"]
    lemma_nodes = {n["id"] for n in d["nodes"] if n.get("kind") == "lemma"}

    # --- nodes
    nodes = []
    for nid, (form, lang, gloss, note, sname, surl) in NODES.items():
        if nid in db_nodes:
            errs.append(f"node id collision: {nid} already in data.json")
        if lang not in langs:
            errs.append(f"node {nid} has unknown language {lang}")
        nodes.append({
            "id": nid, "form": form, "display": form, "language": lang,
            "gloss": gloss, "attested": True, "kind": "affix", "family_id": None,
            "note": note, "sources": [{"name": sname, "url": surl}],
            "affix_role": "prefix",
        })

    # --- edges
    edges = []
    seen = set()
    lemma_edges_added = []
    per_affix = {}
    for aff, words in TARGETS.items():
        per_affix[aff] = 0
        for w in words:
            nid = "en-" + w
            if nid not in db_nodes:
                errs.append(f"target node missing from data.json: {nid}")
                continue
            if db_nodes[nid].get("kind") != "word":
                errs.append(f"target {nid} is kind {db_nodes[nid].get('kind')}, expected word")
            key = (aff, nid)
            if key in seen:
                errs.append(f"duplicate edge in fragment: {aff} -> {nid}")
            if key in db_comp:
                errs.append(f"edge already in data.json: {aff} -> {nid}")
            seen.add(key)
            eid = f"{aff}--{nid}--component"
            if eid in db_edge_ids:
                errs.append(f"edge id collision: {eid}")
            if w in ETYM_NOTES:
                note, sname, surl = ETYM_NOTES[w]
                src = [{"name": sname, "url": surl}]
            else:
                label = CAT_OVERRIDE.get((aff, w))
                if label is None:
                    label = CAT_DEFAULT.get(aff)
                if label is None:
                    label = NODES[aff][0]
                note = f"Wiktionary lists {w} in 'English terms prefixed with {label}'."
                if aff == "aff-con":
                    note += CON_NOTE
                note += EXTRA.get((aff, w), "")
                src = [{"name": f"Wiktionary {w}", "url": f"https://en.wiktionary.org/wiki/{w}"}]
            edges.append({
                "id": eid, "from": aff, "to": nid, "type": "component",
                "confidence": "attested", "note": note, "sources": src,
            })
            per_affix[aff] += 1
            # --- lemma rule: if this word is a form with a lemma in the db,
            # and the lemma itself contains this piece, add the same edge
            # to the lemma. Prefixes live in the base, so a prefix in the
            # form is in the lemma too; the suffix-that-made-the-form case
            # does not arise here (this fragment is prefixes only).
            if nid in lemma_of:
                lem = lemma_of[nid]
                if (aff, lem) in seen or (aff, lem) in db_comp:
                    continue
                if lem in lemma_nodes or lem in db_nodes:
                    le = {
                        "id": f"{aff}--{lem}--component", "from": aff, "to": lem,
                        "type": "component", "confidence": "attested",
                        "note": note + f" Lemma of {w}: the lemma itself contains this prefix.",
                        "sources": src,
                    }
                    edges.append(le)
                    seen.add((aff, lem))
                    lemma_edges_added.append((aff, w, lem))
                    per_affix[aff] += 1
            # also report if a target IS itself a lemma node (informational)
            if nid in lemma_nodes:
                print(f"NOTE: target {nid} is itself a lemma-kind node")

    if errs:
        print("VALIDATION FAILED:")
        for e in errs:
            print(" -", e)
        sys.exit(1)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"nodes": nodes, "edges": edges}, indent=1) + "\n")
    print(f"wrote {OUT}: {len(nodes)} nodes, {len(edges)} edges")
    print(f"lemma component edges added: {len(lemma_edges_added)}")
    for aff, w, lem in lemma_edges_added:
        print(f"  lemma edge: {aff} -> {lem} (form {w})")
    print("per-prefix edge counts (new nodes + existing aff-in/aff-con):")
    for aff in TARGETS:
        print(f"  {aff}: {per_affix[aff]}")
    print(f"total attested edges: {sum(1 for e in edges if e['confidence']=='attested')}, "
          f"probable: {sum(1 for e in edges if e['confidence']=='probable')}")
    print(f"form_of edges in db: {len(lemma_of)}, lemma nodes in db: {len(lemma_nodes)}")

if __name__ == "__main__":
    main()
