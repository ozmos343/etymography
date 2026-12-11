#!/usr/bin/env python3
"""Build the affix-stems fragment (batch 01) for the etymology explorer.

Writes import/affix-stems.json with {"nodes": [...], "edges": [...]}.
Does NOT merge into data.json and does NOT edit it; the coordinator merges.

Every stem source URL below was actually opened and checked 2026-12-07
(Etymonline root/entry pages, Wiktionary word pages). Every component edge
is either attested (a source states the word contains the piece, or the
word's reviewed note in data.json states the Latin/Greek compound) or
probable (the word's existing derived edge in data.json runs through a
base word that already carries the piece, so the chain implies it).
No edge was made by string matching alone.

Stems with zero verified words in data.json are still included, sourced,
with a note saying so: dict, port, ject, mit, duc, voc, therm, chron,
morph, meter, crat, phob, phil, aud, vis, vit.
"""
import json, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent / "data.json"
DATA = json.loads(HERE.read_text())
IDS = {n["id"] for n in DATA["nodes"]}
EIDS = {e["id"] for e in DATA["edges"]}
EPAIRS = {(e["from"], e["to"], e["type"]) for e in DATA["edges"]}

def src(name, url):
    """One citation entry, in the {name, url} shape data.json uses."""
    return {"name": name, "url": url}

ETYM = "Etymonline"
WIKT = "Wiktionary"

NODES = [
    {
        "id": "aff-dict", "form": "dict-", "display": "dict-",
        "language": "la", "gloss": "say, speak", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Stem of Latin dicere 'to say, speak': dict- is the past participle "
                 "stem (dictus; frequentative dictare). From PIE *deik- 'to show, "
                 "pronounce solemnly'. No English word in data.json yet attests it; "
                 "the stem is added sourced, with zero component edges."),
        "sources": [src("Etymonline dictate", "https://www.etymonline.com/word/dictate")],
    },
    {
        "id": "aff-port", "form": "port-", "display": "port-",
        "language": "la", "gloss": "carry", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Stem of Latin portare 'to carry' (PIE *per- (2) 'to lead, pass over'). "
                 "Distinct from the -fer- stem (ferre): portare is the ordinary verb "
                 "'carry', ferre the irregular one. No English word in data.json yet "
                 "attests it; the stem is added sourced, with zero component edges."),
        "sources": [src("Etymonline transport", "https://www.etymonline.com/word/transport")],
    },
    {
        "id": "aff-scrib", "form": "scrib-", "display": "scrib-",
        "language": "la", "gloss": "write", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["script-"],
        "note": ("Stem of Latin scribere 'to write' (PIE *skribh- 'to cut'). script- is "
                 "the past participle stem (scriptus), the shape the piece takes in "
                 "manuscript (manu scriptus). One node: Etymonline treats scribere and "
                 "its participle stem as one verb."),
        "sources": [src("Etymonline scribe", "https://www.etymonline.com/word/scribe")],
    },
    {
        "id": "aff-ject", "form": "ject-", "display": "ject-",
        "language": "la", "gloss": "throw, cast", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["iect-"],
        "note": ("English spelling of the stem in compounds from Latin -iectus, past "
                 "participle of iacere 'to throw, cast' (frequentative iactare; cf. "
                 "deiectare, proiectare). From PIE *ye- 'to throw, impel'. No English "
                 "word in data.json yet attests it; the stem is added sourced, with "
                 "zero component edges."),
        "sources": [src("Etymonline jet", "https://www.etymonline.com/word/jet")],
    },
    {
        "id": "aff-mit", "form": "mit-", "display": "mit-",
        "language": "la", "gloss": "send, let go", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["miss-"],
        "note": ("Stem of Latin mittere 'to release, let go; send, throw'. miss- is the "
                 "past participle stem (missus, as in missio 'a sending'). de Vaan "
                 "traces mittere to PIE *m(e)ith- 'to exchange, remove'. No English "
                 "word in data.json yet attests it; the stem is added sourced, with "
                 "zero component edges."),
        "sources": [src("Etymonline mission", "https://www.etymonline.com/word/mission")],
    },
    {
        "id": "aff-fer", "form": "fer-", "display": "fer-",
        "language": "la", "gloss": "carry, bear", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Stem of Latin ferre 'to bear, carry', the Latin shape of PIE *bher- (1) "
                 "'to carry' (family bher-1, root pie-bher-1). English -fer- words are "
                 "built on ferre, not directly on *bher-; this node is the Latin stem "
                 "piece, distinct from the reconstructed PIE root node."),
        "sources": [src("Etymonline *bher-", "https://www.etymonline.com/word/*bher-")],
    },
    {
        "id": "aff-duc", "form": "duc-", "display": "duc-",
        "language": "la", "gloss": "lead", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["duct-"],
        "note": ("Stem of Latin ducere 'to lead' (PIE *deuk- 'to lead'). duct- is the "
                 "past participle stem (ductus, as in conductus, pp of conducere). No "
                 "English word in data.json yet attests it; the stem is added sourced, "
                 "with zero component edges."),
        "sources": [src("Etymonline conduct", "https://www.etymonline.com/word/conduct")],
    },
    {
        "id": "aff-voc", "form": "voc-", "display": "voc-",
        "language": "la", "gloss": "voice; call", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["vok-"],
        "note": ("Stem of Latin vox (genitive vocis) 'voice' (PIE *wekw- 'to speak') and "
                 "of vocare 'to call, appeal to' (cf. invocare). vok- is listed as an "
                 "allomorph in the brief; no English word in data.json attests it and "
                 "Latin vocare shows voc- throughout, so it is kept as a variant only "
                 "and no word is linked on the vok- spelling. Zero component edges."),
        "sources": [
            src("Etymonline vocal", "https://www.etymonline.com/word/vocal"),
            src("Etymonline invoke", "https://www.etymonline.com/word/invoke"),
        ],
    },
    {
        "id": "aff-graph", "form": "-graph", "display": "-graph",
        "language": "grc", "gloss": "write, draw", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Combining form from Greek graphein 'to write, express by written "
                 "characters', earlier 'to draw, represent by lines drawn', originally "
                 "'to scrape, scratch' (PIE *gerbh- 'to scratch, carve'). Appears as "
                 "-grapher / -graphy in English formations."),
        "sources": [src("Etymonline -graphy", "https://www.etymonline.com/word/-graphy")],
    },
    {
        "id": "aff-phon", "form": "-phon", "display": "-phon",
        "language": "grc", "gloss": "sound, voice", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Combining form from Greek phōnē 'sound, voice' (PIE *bha- (2) 'to "
                 "speak, tell, say')."),
        "sources": [src("Etymonline phone", "https://www.etymonline.com/word/phone")],
    },
    {
        "id": "aff-bio", "form": "bio-", "display": "bio-",
        "language": "grc", "gloss": "life", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek bios 'one's life, course or way of "
                 "living, lifetime' (PIE *gwei- 'to live'). In modern scientific "
                 "compounds extended to 'organic life'."),
        "sources": [src("Etymonline bio-", "https://www.etymonline.com/word/bio-")],
    },
    {
        "id": "aff-geo", "form": "geo-", "display": "geo-",
        "language": "grc", "gloss": "earth", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Combining form of Greek gē 'the earth, land, a land or country' (of "
                 "unknown origin, perhaps pre-Indo-European)."),
        "sources": [src("Etymonline geo-", "https://www.etymonline.com/word/geo-")],
    },
    {
        "id": "aff-therm", "form": "therm-", "display": "therm-",
        "language": "grc", "gloss": "heat", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek thermos 'hot, warm', thermē 'heat' "
                 "(PIE *gwher- 'to heat, warm'). Before vowels therm-. No English word "
                 "in data.json yet attests it; the stem is added sourced, with zero "
                 "component edges."),
        "sources": [src("Etymonline thermo-", "https://www.etymonline.com/word/thermo-")],
    },
    {
        "id": "aff-chron", "form": "chron-", "display": "chron-",
        "language": "grc", "gloss": "time", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek khronos 'time, a defined time, a "
                 "lifetime, a season, a while', of uncertain origin. Before vowels "
                 "chron-. No English word in data.json yet attests it; the stem is "
                 "added sourced, with zero component edges."),
        "sources": [src("Etymonline chrono-", "https://www.etymonline.com/word/chrono-")],
    },
    {
        "id": "aff-morph", "form": "morph-", "display": "morph-",
        "language": "grc", "gloss": "form, shape", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek morphē 'form, shape; beauty, outward "
                 "appearance', a word of uncertain etymology. Before vowels morph-. No "
                 "English word in data.json yet attests it; the stem is added sourced, "
                 "with zero component edges."),
        "sources": [src("Etymonline morpho-", "https://www.etymonline.com/word/morpho-")],
    },
    {
        "id": "aff-log", "form": "-log", "display": "-log",
        "language": "grc", "gloss": "word, speech; study, discourse", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Combining form from Greek -logia, from -log-, combining form of legein "
                 "'to speak, tell' (PIE *leg- (1) 'to collect, gather', with "
                 "derivatives meaning 'to speak, to pick out words'); Greek logos "
                 "'word, speech, statement, discourse'. The -log- inside -logy and "
                 "-logue."),
        "sources": [src("Etymonline -logy", "https://www.etymonline.com/word/-logy")],
    },
    {
        "id": "aff-scope", "form": "-scope", "display": "-scope",
        "language": "grc", "gloss": "instrument for seeing; watcher", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element meaning 'an instrument for seeing', from Late "
                 "Latin -scopium, from Greek -skopion, from skopein 'to look at, "
                 "examine' (PIE *spek- 'to observe', family spek). The Greek branch "
                 "of *speḱ-, distinct from the Latin spec- branch: English scope "
                 "comes via Greek skopos 'watcher', not Latin specere."),
        "sources": [src("Etymonline -scope", "https://www.etymonline.com/word/-scope")],
    },
    {
        "id": "aff-meter", "form": "-meter", "display": "-meter",
        "language": "grc", "gloss": "measure", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek metron 'meter, a verse; that by which "
                 "anything is measured; measure, length, size, limit, proportion' (PIE "
                 "*me- (2) 'to measure'). As 'device for measuring', abstracted from "
                 "gasometer etc. No English word in data.json yet attests it; the stem "
                 "is added sourced, with zero component edges."),
        "sources": [src("Etymonline meter", "https://www.etymonline.com/word/meter")],
    },
    {
        "id": "aff-crat", "form": "-crat", "display": "-crat",
        "language": "grc", "gloss": "rule, power", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element forming nouns meaning 'rule or government by', "
                 "from Greek -kratia 'power, might; rule, sway; power over', from "
                 "kratos 'strength' (PIE *kre-tes- 'power, strength'). Productive in "
                 "English from c. 1800. No English word in data.json yet attests it; "
                 "the stem is added sourced, with zero component edges."),
        "sources": [src("Etymonline -crat", "https://www.etymonline.com/word/-crat")],
    },
    {
        "id": "aff-phob", "form": "-phob", "display": "-phob",
        "language": "grc", "gloss": "fear", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek -phobia 'panic fear of', from phobos "
                 "'fear, panic fear, terror', originally 'flight' (PIE *bhegw- 'to "
                 "run'). The stem is phob-; -phobia is the abstract noun. No English "
                 "word in data.json yet attests it; the stem is added sourced, with "
                 "zero component edges."),
        "sources": [src("Etymonline -phobia", "https://www.etymonline.com/word/-phobia")],
    },
    {
        "id": "aff-phil", "form": "phil-", "display": "phil-",
        "language": "grc", "gloss": "love, loving", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Word-forming element from Greek philos 'loving', as in Philadelphia, "
                 "'brotherly love', from philos + adelphos 'brother'. No English word "
                 "in data.json yet attests it; the stem is added sourced, with zero "
                 "component edges."),
        "sources": [src("Etymonline philo-", "https://www.etymonline.com/word/philo-")],
    },
    {
        "id": "aff-ped", "form": "ped-", "display": "ped-",
        "language": "la", "gloss": "foot", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Latin stem of pes (genitive pedis) 'foot': the Latin shape of PIE "
                 "*ped- 'foot' (family ped, root pie-ped). This node is the Latin stem "
                 "piece used in English formations (pedalis, pedester, expedire, "
                 "impedire), distinct from the reconstructed PIE root node pie-ped, "
                 "which is the root itself."),
        "sources": [src("Etymonline *ped-", "https://www.etymonline.com/word/*ped-")],
    },
    {
        "id": "aff-man", "form": "man-", "display": "man-",
        "language": "la", "gloss": "hand", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Latin stem of manus 'hand, strength, power over; armed force; "
                 "handwriting': the Latin shape of PIE *man- (2) 'hand' (family man, "
                 "root pie-man-2). This node is the Latin stem piece used in English "
                 "formations (manualis, mandare, manipulus), distinct from the "
                 "reconstructed PIE root node pie-man-2, which is the root itself."),
        "sources": [src("Etymonline manual", "https://www.etymonline.com/word/manual")],
    },
    {
        "id": "aff-spec", "form": "spec-", "display": "spec-",
        "language": "la", "gloss": "look at, see", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["spect-"],
        "note": ("Stem of Latin specere 'to look at, see' (PIE *speḱ- 'to observe', "
                 "family spek, root pie-spek). spect- is the frequentative stem, from "
                 "spectare 'to watch, look at'. One node: Etymonline treats "
                 "specere/spectare as one root family."),
        "sources": [src("Etymonline *spek-", "https://www.etymonline.com/word/*spek-")],
    },
    {
        "id": "aff-aud", "form": "aud-", "display": "aud-",
        "language": "la", "gloss": "hear", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Stem of Latin audire 'to hear' (PIE *au- 'to perceive'). No English "
                 "word in data.json yet attests it; the stem is added sourced, with "
                 "zero component edges."),
        "sources": [src("Etymonline audio-", "https://www.etymonline.com/word/audio-")],
    },
    {
        "id": "aff-vis", "form": "vis-", "display": "vis-",
        "language": "la", "gloss": "see", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["vid-"],
        "note": ("Past participle stem of Latin videre 'to see' (PIE *weid- 'to see'); "
                 "vid- is the present stem (video 'I see'). One node: the two "
                 "spellings are one verb's stems. No English word in data.json yet "
                 "attests it; the stem is added sourced, with zero component edges."),
        "sources": [src("Etymonline video", "https://www.etymonline.com/word/video")],
    },
    {
        "id": "aff-luc", "form": "luc-", "display": "luc-",
        "language": "la", "gloss": "light, shine", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["lum-"],
        "note": ("Stem of Latin lucere 'to shine' (PIE *leuk- 'light, brightness', "
                 "family leuk, root pie-leuk). lum- is the stem of lumen 'light' "
                 "(genitive luminis). One node: lucere and lumen are one root's Latin "
                 "shapes."),
        "sources": [src("Etymonline *leuk-", "https://www.etymonline.com/word/*leuk-")],
    },
    {
        "id": "aff-mort", "form": "mort-", "display": "mort-",
        "language": "la", "gloss": "death; dead", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Stem of Latin mors (genitive mortis) 'death' and mortuus 'dead', past "
                 "participle of mori 'to die': the Latin shape of PIE *mer- 'to die' "
                 "(family mer, root pie-mer). Distinct from the reconstructed PIE root "
                 "node pie-mer: this node is the Latin stem piece used in English "
                 "formations (mortalis, mortuus)."),
        "sources": [src("Etymonline *mer-", "https://www.etymonline.com/word/*mer-")],
    },
    {
        "id": "aff-vit", "form": "vit-", "display": "vit-",
        "language": "la", "gloss": "life", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "variants": ["viv-"],
        "note": ("Stem of Latin vita 'life' (vitalis 'of or belonging to life'), related "
                 "to vivere 'to live' (PIE *gwei- 'to live'). viv- is the stem of "
                 "vivere. One node: vita/vivere are one root's Latin shapes. No "
                 "English word in data.json yet attests it; the stem is added sourced, "
                 "with zero component edges."),
        "sources": [src("Etymonline vital", "https://www.etymonline.com/word/vital")],
    },
    {
        "id": "aff-gen", "form": "gen-", "display": "gen-",
        "language": "la", "gloss": "give birth, beget; kind, race", "attested": True,
        "kind": "affix", "family_id": None, "affix_role": "stem",
        "note": ("Stem of Latin gignere 'to beget', generare 'to bring forth, beget, "
                 "produce', and genus (genitive generis) 'race, stock, kind': the "
                 "Latin shape of PIE *ǵenh1- 'to produce, beget, give birth' (family "
                 "genh1, root pie-genh1), with the Greek twin genos 'race, kind' "
                 "(genealogy, genesis, gene). Distinct from the reconstructed PIE "
                 "root node pie-genh1: this node is the Latin/Greek stem piece used "
                 "in English formations."),
        "sources": [src("Etymonline *gene-", "https://www.etymonline.com/word/*gene-")],
    },
]

# stem source, for edges that rely on the stem page (the word itself is
# verified by the reviewed note in data.json, named in the edge note).
STEM_SRC = {n["id"]: n["sources"] for n in NODES}

def wikt(word):
    """Citation list pointing at a Wiktionary word page."""
    return [src(f"Wiktionary: {word}", f"https://en.wiktionary.org/wiki/{word}")]

# --- attested component edges -------------------------------------------
# (target, note). Sources default to the stem's source page; a Wiktionary
# word page is used where the word was verified there instead of in a
# reviewed data.json note. The note names the verification basis.
# Each entry: (target_id, note, sources_or_None)
ATTESTED = {
    "aff-fer": [
        ("en-transfer", "Latin transferre, trans- across + ferre, literally carry across.", None),
        ("en-prefer", "Latin praeferre, prae- before + ferre, carry before.", None),
        ("en-infer", "Latin inferre, in- in + ferre, carry in.", None),
        ("en-offer", "Latin offerre, ob- toward + ferre, carry toward.", None),
        ("en-suffer", "Latin sufferre, sub- under + ferre, carry under, bear up under.", None),
        ("en-fertile", "English, via Latin fertilis, from ferre.", None),
        ("en-lucifer", "Latin lucifer, light-bearer, lux, light, + ferre, to carry.", None),
        ("en-somniferous", "Latin somnifer, from somni-, sleep, + ferre, to bear, carry.", None),
    ],
    "aff-ped": [
        ("en-pedal", "Latin pedalis, of the foot.", None),
        ("en-pedestrian", "Latin pedester, on foot, via pedes, one who goes on foot.", None),
        ("en-expedite", "Latin expeditus, past participle of expedire, literally to free the feet from fetters.", None),
        ("en-impede", "Latin impedire, to entangle the feet, to hinder.", None),
        ("en-impediment", "Latin impedimentum, a hindrance, from impedire.", None),
        ("en-expedition", "Latin expeditionem, noun of action from expedire.", None),
        ("en-pedicure", "Modern coinage from Latin ped-, foot, + cura, care, via French pedicure.", None),
        ("en-quadruped", "Latin quadrupes, four-footed, from quadri-, four, + pes, foot.", None),
    ],
    "aff-man": [
        ("en-amanuensis", "Latin amanuensis, alteration of (servus) a manu, servant from the hand.", None),
        ("en-command", "Latin commandare, com- + mandare, to give into one's hand.", None),
        ("en-demand", "Latin demandare, de- + mandare, to give into one's hand.", None),
        ("en-emancipate", "Latin emancipatus, past participle of emancipare, from ex- + mancipium, from manus + capere.", None),
        ("en-manacle", "Latin manicula, little hand, diminutive of manus.", None),
        ("en-manage", "Italian maneggio, from maneggiare, to handle, from Latin manus, hand.", None),
        ("en-manager", "Agent noun from manage, which is from Latin manus, hand.", None),
        ("en-mandate", "Latin mandatum, past participle of mandare, to give into one's hand, from manus + dare.", None),
        ("en-maneuver", "Latin manu operare, to work with the hand.", None),
        ("en-manicure", "Latin manus, hand + cura, care.", None),
        ("en-manipulate", "Latin manipulus, handful, from manus, hand + plere, to fill.", None),
        ("en-manner", "Vulgar Latin *manuaria, way of handling, from Latin manuarius, of the hand, from manus.", None),
        ("en-manual", "Latin manualis, of the hand, from manus.", None),
        ("en-manufacture", "Medieval Latin manufactura, a making by hand, from Latin manu, ablative of manus, + factura.", None),
        ("en-manure", "Latin manu operare, work with the hand, via Old French manovrer; essentially the same word as maneuver.", None),
        ("en-manuscript", "Latin manu scriptus, written by hand.", None),
    ],
    "aff-spec": [
        ("en-aspect", "Latin aspectus, a look, from aspicere, ad- + specere, to look at.", None),
        ("en-inspect", "Latin inspectus, past participle of inspicere, in- into + specere, to look at.", None),
        ("en-perspective", "Latin perspicere, per- through + specere, to see through.", None),
        ("en-prospect", "Latin prospectus, from prospicere, pro- forward + specere, to look forward.", None),
        ("en-respect", "Latin respectus, from respicere, re- back + specere, to look back at, regard.", None),
        ("en-special", "Latin specialis, from species, of a particular kind; species is from specere.", None),
        ("en-species", "Borrowed from Latin species, appearance, kind, from specere.", None),
        ("en-specimen", "Latin specimen, a mark or example, from specere, to look at.", None),
        ("en-spectacle", "Latin spectaculum, a public show, from spectare, to view, watch.", None),
        ("en-spectacular", "Latin spectaculum, a sight or show, + -ar. Derived in English from spectacle.", None),
        ("en-spectrum", "Latin spectrum, an appearance, from specere, to look at.", None),
        ("en-speculate", "Latin speculatus, from speculari, to observe, from speculum, a mirror, from specere.", None),
        ("en-speculum", "Latin speculum, a reflector or looking-glass, from specere, to look at.", None),
        ("en-suspect", "Latin suspectus, past participle of suspicere, sub- from below + specere, to look at from below.", None),
    ],
    "aff-luc": [
        ("en-elucidate", "Late Latin elucidatus, past participle of elucidare, to make light or clear, from ex- + lucidus.", None),
        ("en-illuminate", "Latin illuminatus, past participle of illuminare, to light up, from in- + luminare, to shine, from lumen.", None),
        ("en-lucent", "Latin lucentem, shining, present participle of lucere.", None),
        ("en-lucid", "Latin lucidus, clear, bright, from lucere, to shine.", None),
        ("en-lucifer", "Latin lucifer, light-bearer, lux, light, + ferre, to carry.", None),
        ("en-lucubrate", "Latin lucubratus, past participle of lucubrare, to work by lamplight, from lux, light.", None),
        ("en-lumen", "Latin lumen, light.", None),
        ("en-luminary", "Latin luminaria, lights, via Old French luminaire, from lumen.", None),
        ("en-luminous", "Latin luminosus, full of light, from lumen.", None),
        ("en-pellucid", "Latin pellucidus, transparent, from per-, through, + lucidus, clear.", None),
        ("en-translucent", "Latin translucentem, shining through, from trans-, through, + lucere, to shine.", None),
    ],
    "aff-mort": [
        ("en-immortal", "Latin immortalis, deathless, from in- not plus mortalis, mortal.", None),
        ("en-mortal", "Latin mortalis, subject to death, from mors, death.", None),
        ("en-mortality", "Latin mortalitas, from mortalis.", None),
        ("en-mortgage", "Old French morgage, mort gaige, literally dead pledge, from mort, dead, from Latin mortuus.", None),
        ("en-mortify", "Latin mortificare, to deaden, from mortuus, dead, plus facere, to make.", None),
        ("en-mortuary", "Late Latin mortuarius, pertaining to the dead, from Latin mortuus, dead.", None),
    ],
    "aff-gen": [
        ("en-engender", "Latin ingenerare, from gignere.", None),
        ("en-gender", "Old French gendre, genre, from stem of Latin genus.", None),
        ("en-gene", "Coined 1909, from Greek genea, generation, race.", None),
        ("en-genealogy", "Greek genealogia, genos + logia.", None),
        ("en-general", "Latin generalis, from genus.", None),
        ("en-generate", "Latin generare, to beget, produce, from genus.", None),
        ("en-generation", "Latin generatio, noun of action from generare.", None),
        ("en-genesis", "Greek genesis, from gignesthai, and Latin genesis.", None),
        ("en-genus", "Borrowed from Latin genus, race, stock, kind.", None),
        ("en-genre", "French genre, from Latin genus.", None),
        ("en-euphorigenic", "Wiktionary: euphoria + -genic, the -genic piece from Greek -genēs.", "wikt-euphorigenic"),
    ],
    "aff-scrib": [
        ("en-manuscript", "Latin manu scriptus, written by hand; scriptus is the past participle of scribere.", None),
    ],
    "aff-graph": [
        ("en-anecdotographer", "Wiktionary: anecdote + -o- + -grapher.", "wikt-anecdotographer"),
        ("en-vectorcardiography", "Wiktionary: vector + cardiography; -graphy from Greek -graphia, from graphein.", "wikt-vectorcardiography"),
    ],
    "aff-phon": [
        ("en-dataphone", "Wiktionary: data + phone.", "wikt-dataphone"),
    ],
    "aff-bio": [
        ("en-bioburden", "Wiktionary: bio- + burden.", "wikt-bioburden"),
        ("en-biodata", "Wiktionary: bio- + data.", "wikt-biodata"),
        ("en-biospecimen", "Wiktionary: bio- + specimen.", "wikt-biospecimen"),
    ],
    "aff-geo": [
        ("en-geodata", "Wiktionary: geo- + data.", "wikt-geodata"),
    ],
    "aff-scope": [
        ("en-scope", "Via Latin scopus and Greek skopos, a watcher, from the metathesized form of PIE *speḱ-.", None),
        ("en-laparoscope", "Wiktionary: laparo- + -scope.", "wikt-laparoscope"),
        ("en-vectorscope", "Wiktionary: vector + -scope.", "wikt-vectorscope"),
        ("en-descope", "Wiktionary: de- + scope.", "wikt-descope"),
        ("en-rescope", "Wiktionary: re- + scope.", "wikt-rescope"),
    ],
    "aff-log": [
        ("en-genealogy", "Greek genealogia, genos + logia.", None),
        ("en-dosology", "Wiktionary: dose + -ology.", "wikt-dosology"),
        ("en-spectrology", "Wiktionary: spectro- + -ology (obsolete, spectrometry) or spectre + -ology (study of ghosts); -log- is the piece in both readings.", "wikt-spectrology"),
    ],
}

WIKT_URLS = {
    "wikt-euphorigenic": "euphorigenic",
    "wikt-anecdotographer": "anecdotographer",
    "wikt-vectorcardiography": "vectorcardiography",
    "wikt-dataphone": "dataphone",
    "wikt-bioburden": "bioburden",
    "wikt-biodata": "biodata",
    "wikt-biospecimen": "biospecimen",
    "wikt-geodata": "geodata",
    "wikt-laparoscope": "laparoscope",
    "wikt-vectorscope": "vectorscope",
    "wikt-descope": "descope",
    "wikt-rescope": "rescope",
    "wikt-dosology": "dosology",
    "wikt-spectrology": "spectrology",
}

# --- probable component edges -------------------------------------------
# The word's existing derived edge in data.json runs through a base word
# that already carries the piece, so the chain implies the piece survives
# into the derived word. Each entry: (target_id, base_id).
# The edge note names the base; confidence stays "probable", never upgraded.
PIECE = {
    "aff-fer": "fer-", "aff-ped": "ped-", "aff-man": "man-",
    "aff-spec": "spec-", "aff-mort": "mort-", "aff-gen": "gen-",
    "aff-scrib": "scrib-", "aff-log": "log-",
}
PROBABLE = {
    "aff-fer": [
        ("en-aminotransfer", "en-transfer"), ("en-cotransfer", "en-transfer"),
        ("en-counteroffer", "en-offer"), ("en-disprefer", "en-prefer"),
        ("en-electrotransfer", "en-transfer"), ("en-infertile", "en-fertile"),
        ("en-insufferable", "en-suffer"), ("en-misinfer", "en-infer"),
        ("en-outsuffer", "en-suffer"), ("en-phosphotransfer", "en-transfer"),
        ("en-postfertile", "en-fertile"), ("en-preference", "en-prefer"),
        ("en-preferential", "en-prefer"), ("en-preferment", "en-prefer"),
        ("en-preferrer", "en-prefer"), ("en-retransfer", "en-transfer"),
        ("en-self-fertile", "en-fertile"), ("en-subfertile", "en-fertile"),
        ("en-sufferable", "en-suffer"), ("en-sufferation", "en-suffer"),
        ("en-transferee", "en-transfer"), ("en-transferor", "en-transfer"),
        ("en-transferrer", "en-transfer"), ("en-unsufferable", "en-suffer"),
    ],
    "aff-ped": [
        ("en-backpedal", "en-pedal"), ("en-expeditely", "en-expedite"),
        ("en-expediteness", "en-expedite"), ("en-expediter", "en-expedite"),
        ("en-expeditionist", "en-expedition"), ("en-expeditious", "en-expedite"),
        ("en-hydropedal", "en-pedal"), ("en-impedance", "en-impede"),
        ("en-impeder", "en-impede"), ("en-impedible", "en-impede"),
        ("en-impedimental", "en-impediment"), ("en-nonpedestrian", "en-pedestrian"),
        ("en-overpedal", "en-pedal"), ("en-pedestrianize", "en-pedestrian"),
        ("en-pedestrial", "lat-pedester"), ("en-quadripedal", "en-pedal"),
        ("en-quadrupedal", "en-quadruped"), ("en-sesquipedal", "en-pedal"),
        ("en-suprapedal", "en-pedal"),
    ],
    "aff-man": [
        ("en-bimanual", "en-manual"), ("en-comanage", "en-manage"),
        ("en-comanager", "en-manager"), ("en-commandable", "en-command"),
        ("en-commandeer", "en-command"), ("en-commander", "en-command"),
        ("en-commandery", "en-command"), ("en-commandment", "en-command"),
        ("en-commandwide", "en-command"), ("en-cybercommand", "en-command"),
        ("en-emancipatory", "en-emancipate"), ("en-emancipatrix", "en-emancipate"),
        ("en-manaclelike", "en-manacle"), ("en-manageable", "en-manage"),
        ("en-manageless", "en-manage"), ("en-management", "en-manage"),
        ("en-managerese", "en-manager"), ("en-managerial", "en-manage"),
        ("en-managership", "en-manager"), ("en-mandatary", "en-mandate"),
        ("en-mandator", "en-mandate"), ("en-maneuverer", "en-maneuver"),
        ("en-manipulatable", "en-manipulate"), ("en-mannerism", "en-manner"),
        ("en-mannerist", "en-manner"), ("en-mannerize", "en-manner"),
        ("en-mannerless", "en-manner"), ("en-mannerly", "en-manner"),
        ("en-mannerpunk", "en-manner"), ("en-manualize", "en-manual"),
        ("en-manually", "en-manual"), ("en-manufacturable", "en-manufacture"),
        ("en-manufactural", "en-manufacture"), ("en-manumation", "en-manual"),
        ("en-manurable", "en-manure"), ("en-manurage", "en-manure"),
        ("en-metacommand", "en-command"), ("en-micromanage", "en-manage"),
        ("en-multicommand", "en-command"), ("en-multimanager", "en-manager"),
        ("en-nondemand", "en-demand"), ("en-nonmanager", "en-manager"),
        ("en-nonmanual", "en-manual"), ("en-outmanage", "en-manage"),
        ("en-outmaneuver", "en-maneuver"), ("en-overdemand", "en-demand"),
        ("en-overmanage", "en-manage"), ("en-overmanipulate", "en-manipulate"),
        ("en-overmanner", "en-manner"), ("en-remanufacture", "en-manufacture"),
        ("en-self-command", "en-command"), ("en-subcommand", "en-command"),
        ("en-submanager", "en-manager"), ("en-supermanager", "en-manager"),
        ("en-telecommand", "en-command"), ("en-telemanipulate", "en-manipulate"),
        ("en-undermanage", "en-manage"), ("en-unimanual", "en-manual"),
        ("en-unmanacle", "en-manacle"), ("en-unmanageable", "en-manage"),
        ("en-manuscriptal", "en-manuscript"), ("en-manuscription", "en-manuscript"),
    ],
    "aff-spec": [
        ("en-aspectual", "en-aspect"), ("en-bespectacled", "en-spectacle"),
        ("en-biospecimen", "en-specimen"), ("en-disrespect", "en-respect"),
        ("en-inspecter", "en-inspect"), ("en-inspection", "en-inspect"),
        ("en-inspector", "en-inspect"), ("en-intraspecies", "en-species"),
        ("en-metaperspective", "en-perspective"),
        ("en-microperspective", "en-perspective"),
        ("en-microspecies", "en-species"), ("en-minispectacle", "en-spectacle"),
        ("en-misrespect", "en-respect"), ("en-monospecies", "en-species"),
        ("en-multiperspective", "en-perspective"),
        ("en-multispecies", "en-species"), ("en-nonspectacular", "en-spectacular"),
        ("en-nonsuspect", "en-suspect"), ("en-overspeculate", "en-speculate"),
        ("en-perspectival", "en-perspective"),
        ("en-perspectiveless", "en-perspective"),
        ("en-perspectively", "en-perspective"),
        ("en-phylospecies", "en-species"), ("en-polyspectrum", "en-spectrum"),
        ("en-prospectless", "en-prospect"), ("en-respectability", "en-respect"),
        ("en-respectable", "en-respect"), ("en-respectful", "en-respect"),
        ("en-respectworthy", "en-respect"), ("en-self-respect", "en-respect"),
        ("en-semispecies", "en-species"), ("en-specialisation", "en-special"),
        ("en-specialise", "en-special"), ("en-specialist", "en-special"),
        ("en-speciality", "en-special"), ("en-specially", "en-special"),
        ("en-specialness", "en-special"), ("en-specialogue", "en-special"),
        ("en-specialty", "en-special"), ("en-specieslike", "en-species"),
        ("en-specieswide", "en-species"), ("en-specimina", "en-specimen"),
        ("en-spectacularly", "en-spectacular"),
        ("en-spectacularness", "en-spectacular"), ("en-spectra", "en-spectrum"),
        ("en-spectrology", "en-spectrum"), ("en-spectrumy", "en-spectrum"),
        ("en-specula", "en-speculum"), ("en-speculatist", "en-speculate"),
        ("en-subaspect", "en-aspect"), ("en-subspecies", "en-species"),
        ("en-superinspect", "en-inspect"), ("en-superspecies", "en-species"),
        ("en-superspectacle", "en-spectacle"),
        ("en-superspectacular", "en-spectacular"),
        ("en-suspectable", "en-suspect"), ("en-suspectful", "en-suspect"),
        ("en-suspectless", "en-suspect"), ("en-suspector", "en-suspect"),
        ("en-trispectrum", "en-spectrum"), ("en-unrespect", "en-respect"),
        ("en-unspectacular", "en-spectacular"), ("en-unsuspect", "en-suspect"),
    ],
    "aff-mort": [
        ("en-dismortgage", "en-mortgage"), ("en-immortalist", "en-immortal"),
        ("en-immortality", "en-immortal"), ("en-mortalize", "en-mortal"),
        ("en-mortalness", "en-mortal"), ("en-mortgageless", "en-mortgage"),
        ("en-mortification", "en-mortify"), ("en-mortifier", "en-mortify"),
        ("en-nonmortal", "en-mortal"), ("en-nonmortgage", "en-mortgage"),
        ("en-nonmortuary", "en-mortuary"), ("en-premortal", "en-mortal"),
    ],
    "aff-gen": [
        ("en-agender", "en-gender"), ("en-ambigender", "en-gender"),
        ("en-androgenesis", "en-genesis"), ("en-antigender", "en-gender"),
        ("en-antigene", "en-gene"), ("en-autogenerate", "en-generate"),
        ("en-autogeneration", "en-generation"), ("en-bigender", "en-gender"),
        ("en-cisgender", "en-gender"), ("en-cisgenesis", "en-genesis"),
        ("en-cogenerate", "en-generate"), ("en-cogenesis", "en-genesis"),
        ("en-corticogenesis", "en-genesis"), ("en-cosmogenesis", "en-genesis"),
        ("en-crossgender", "en-gender"), ("en-eigengene", "en-gene"),
        ("en-endogenesis", "en-genesis"), ("en-engenderer", "en-engender"),
        ("en-gender-variant", "en-gender"), ("en-gendercide", "en-gender"),
        ("en-genderfluid", "en-gender"), ("en-genderfuck", "en-gender"),
        ("en-genderism", "en-gender"), ("en-genderize", "en-gender"),
        ("en-genderqueer", "en-gender"), ("en-gene-splicing", "en-gene"),
        ("en-genealogist", "en-genealogy"), ("en-genealogize", "en-genealogy"),
        ("en-genelike", "en-gene"), ("en-genera", "en-genus"),
        ("en-generalisation", "en-general"), ("en-generalise", "en-general"),
        ("en-generalism", "en-general"), ("en-generality", "en-general"),
        ("en-generalization", "en-general"), ("en-generalize", "en-general"),
        ("en-generally", "en-general"), ("en-generalness", "en-general"),
        ("en-generalship", "en-general"), ("en-generatable", "en-generate"),
        ("en-generational", "en-generation"), ("en-generationer", "en-generation"),
        ("en-geneses", "en-genesis"), ("en-genetic", "en-gene"),
        ("en-geneticist", "en-gene"), ("en-genetics", "en-gene"),
        ("en-genome", "en-gene"), ("en-genomics", "en-gene"),
        ("en-genotype", "en-gene"), ("en-genreless", "en-genre"),
        ("en-genric", "en-genre"), ("en-glottogenesis", "en-genesis"),
        ("en-glycogenesis", "en-genesis"), ("en-haematogenesis", "en-genesis"),
        ("en-homogenesis", "en-genesis"), ("en-hypergenesis", "en-genesis"),
        ("en-ichnogenus", "en-genus"), ("en-immunogene", "en-gene"),
        ("en-intergender", "en-gender"), ("en-intergene", "en-gene"),
        ("en-intragender", "en-gender"), ("en-karyogenesis", "en-genesis"),
        ("en-kinetogenesis", "en-genesis"), ("en-leptogenesis", "en-genesis"),
        ("en-lithogenesis", "en-genesis"), ("en-metagene", "en-gene"),
        ("en-microgeneration", "en-generation"),
        ("en-microgenesis", "en-genesis"), ("en-microgenre", "en-genre"),
        ("en-minigene", "en-gene"), ("en-minigenre", "en-genre"),
        ("en-misgendering", "en-gender"), ("en-multigender", "en-gender"),
        ("en-multigenre", "en-genre"), ("en-neogenesis", "en-genesis"),
        ("en-nongender", "en-gender"), ("en-oncogene", "en-gene"),
        ("en-outgeneral", "en-general"), ("en-overgenerate", "en-generate"),
        ("en-perigenesis", "en-genesis"), ("en-postgenderism", "en-gender"),
        ("en-progenesis", "en-genesis"), ("en-pseudogene", "en-gene"),
        ("en-radiogenesis", "en-genesis"), ("en-regender", "en-gender"),
        ("en-regenesis", "en-genesis"), ("en-retrogenesis", "en-genesis"),
        ("en-subgeneration", "en-generation"), ("en-subgenre", "en-genre"),
        ("en-subgenus", "en-genus"), ("en-supergene", "en-gene"),
        ("en-telegenesis", "en-genesis"), ("en-teleogenesis", "en-genesis"),
        ("en-telogenesis", "en-genesis"), ("en-transgender", "en-gender"),
        ("en-trigeneration", "en-generation"), ("en-ungender", "en-gender"),
    ],
    "aff-scrib": [
        ("en-manuscriptal", "en-manuscript"), ("en-manuscription", "en-manuscript"),
    ],
    "aff-log": [
        ("en-genealogist", "en-genealogy"), ("en-genealogize", "en-genealogy"),
    ],
}

# probable edges whose note needs more than the generated default.
PROBABLE_NOTE_OVERRIDE = {
    ("aff-ped", "en-pedetentous"): (
        "Derived in data.json from Latin pes; the ped- foot piece. "
        "(Not in PROBABLE list: its base is a Latin node, not an English word.)"
    ),
    ("aff-spec", "en-spectrology"): (
        "Via spectrum, which contains spec-; data.json derived edge spectrum -> "
        "spectrology implies the piece. Wiktionary gives spectro- + -ology "
        "(obsolete, spectrometry) or spectre + -ology (study of ghosts); both "
        "trace to spectrum."
    ),
    ("aff-spec", "en-biospecimen"): (
        "Via specimen, which contains spec-; data.json derived edge specimen -> "
        "biospecimen implies the piece. Wiktionary also gives bio- + specimen."
    ),
}

# affix -> Latin form nodes, following the test-cluster precedent
# (aff-tent -> lat-tendere, aff-sist -> lat-sistere, both probable:
# the stem is not a separate word). (stem, latin_id, note)
LATIN_EDGES = [
    ("aff-fer", "lat-ferre", "fer- is the stem of ferre; kept as probable, the stem is not a separate word."),
    ("aff-ped", "lat-pes", "ped- is the stem of pes (genitive pedis); kept as probable, the stem is not a separate word."),
    ("aff-man", "lat-manus", "man- is the stem of manus; kept as probable, the stem is not a separate word."),
    ("aff-spec", "lat-specere", "spec- is the stem of specere; kept as probable, the stem is not a separate word."),
    ("aff-spec", "lat-spectare", "spect- is the frequentative stem, from spectare; kept as probable, the stem is not a separate word."),
    ("aff-luc", "lat-lucere", "luc- is the stem of lucere; kept as probable, the stem is not a separate word."),
    ("aff-luc", "lat-lumen", "lum- is the stem of lumen; kept as probable, the stem is not a separate word."),
    ("aff-mort", "lat-mors", "mort- is the stem of mors (genitive mortis); kept as probable, the stem is not a separate word."),
    ("aff-mort", "lat-mortuus", "mort- is the stem of mortuus, past participle of mori; kept as probable, the stem is not a separate word."),
    ("aff-gen", "lat-genus", "gen- is the stem of genus (genitive generis); kept as probable, the stem is not a separate word."),
    ("aff-gen", "lat-generare", "gen- is the stem of generare; kept as probable, the stem is not a separate word."),
    ("aff-gen", "lat-gignere", "gen- is the perfect stem of gignere (genui, genitus); kept as probable, the stem is not a separate word."),
]

# en-pedetentous is derived from lat-pes in data.json, so it is not in
# PROBABLE (which is keyed by English base words); handle it here.
EXTRA_PROBABLE = [
    ("aff-ped", "en-pedetentous"),
]


def build_edges():
    """Assemble component edges from ATTESTED / PROBABLE / LATIN_EDGES.

    Every edge is checked against data.json as it is added: no id
    collision, no duplicate, no edge that already exists, target must
    be a real node. A fragment that would corrupt the merge fails
    here, in the builder, not later in the coordinator's merge.
    """
    edges = []
    seen = set()

    def add(frm, to, confidence, note, sources):
        """Append one checked component edge (see build_edges)."""
        eid = f"{frm}--{to}--component"
        assert eid not in EIDS, f"edge id collides with data.json: {eid}"
        assert eid not in seen, f"duplicate edge id in fragment: {eid}"
        assert (frm, to, "component") not in EPAIRS, f"edge already in data.json: {(frm, to)}"
        assert to in IDS, f"unknown target node: {to}"
        seen.add(eid)
        edges.append({
            "id": eid, "from": frm, "to": to, "type": "component",
            "confidence": confidence, "note": note, "sources": sources,
        })

    for stem, lst in ATTESTED.items():
        for target, note, wkey in lst:
            sources = wikt(WIKT_URLS[wkey]) if wkey else STEM_SRC[stem]
            add(stem, target, "attested", note, sources)
    for stem, lst in PROBABLE.items():
        piece = PIECE[stem]
        for target, base in lst:
            if (stem, target) in PROBABLE_NOTE_OVERRIDE:
                note = PROBABLE_NOTE_OVERRIDE[(stem, target)]
            else:
                base_form = base[3:] if base.startswith("en-") else base
                note = (f"Via {base_form}, which contains {piece}; data.json derived "
                        f"edge {base} -> {target} implies the piece.")
            add(stem, target, "probable", note, STEM_SRC[stem])
    for stem, target in EXTRA_PROBABLE:
        note = PROBABLE_NOTE_OVERRIDE[(stem, target)]
        add(stem, target, "probable", note, STEM_SRC[stem])
    for stem, lat, note in LATIN_EDGES:
        add(stem, lat, "probable", note, STEM_SRC[stem])
    return edges


def main():
    """Validate the fragment against data.json, then write affix-stems.json.

    Probable edges get the extra proof obligation: the base word must
    itself carry the piece and the derived edge base -> target must
    already exist in data.json, so "probable" means implied by the
    graph, not guessed from spelling.
    """
    # node checks
    nids = [n["id"] for n in NODES]
    assert len(nids) == len(set(nids)), "duplicate node ids in fragment"
    assert not (set(nids) & IDS), f"node id collides with data.json: {set(nids) & IDS}"
    for n in NODES:
        assert n["language"] in {l["id"] for l in DATA["languages"]}, n["id"]
        assert n["kind"] == "affix" and n["family_id"] is None
        assert n["affix_role"] in ("prefix", "stem", "suffix")
        assert n["sources"], n["id"]
        assert n["gloss"], n["id"]
    # probable edges: the base must itself carry the piece, i.e. the base is
    # either an attested target of the same stem, or a Latin node named in
    # LATIN_EDGES for that stem, or another probable target of the same stem.
    attested_targets = {s: {t for t, _, _ in lst} for s, lst in ATTESTED.items()}
    probable_targets = {s: {t for t, _ in lst} for s, lst in PROBABLE.items()}
    latin_bases = {}
    for s, lat, _ in LATIN_EDGES:
        latin_bases.setdefault(s, set()).add(lat)
    for stem, lst in PROBABLE.items():
        ok = attested_targets.get(stem, set()) | probable_targets.get(stem, set()) | latin_bases.get(stem, set())
        for target, base in lst:
            assert base in ok or base.startswith("lat-"), f"{stem} -> {target}: base {base} does not carry the piece"
            # the derived edge must exist in data.json
            assert (base, target, "derived") in EPAIRS, f"no derived edge {base} -> {target} in data.json"
    edges = build_edges()
    out = {"nodes": NODES, "edges": edges}
    path = pathlib.Path(__file__).with_name("affix-stems.json")
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    # per-stem counts
    from collections import Counter
    c = Counter(e["from"] for e in edges)
    ca = Counter(e["from"] for e in edges if e["confidence"] == "attested")
    print(f"wrote {path}: {len(NODES)} nodes, {len(edges)} edges")
    for n in NODES:
        print(f"  {n['id']:12s} {n['form']:10s} edges={c.get(n['id'], 0):3d} attested={ca.get(n['id'], 0):3d}")


if __name__ == "__main__":
    main()
