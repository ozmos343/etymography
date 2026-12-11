"""Build affix-test-tend-sist.json — the schema-02 test cluster.

Two families (*ten- "stretch" and *stā- "stand") chosen because they
share prefixes (in-, con-) across different roots, which is exactly
the case schema 01 could not express: a piece like in- belongs to no
single family. The cluster exercises every schema-02 addition at
once — affix nodes (prefix/stem/suffix, family_id null), lemma nodes
(intend, insist, ...), word forms (intention, insistent, ...) linked
back by form_of edges, and component edges from pieces to both Latin
forms and English forms.

Output is a standalone fragment (schema_version "2-draft"), not a
merge: merge-affix-test.py is the step that folds it into data.json
and bumps the real schema_version to "2". The asserts at the bottom
re-check the v2 invariants on the fragment itself, so a bad edit here
fails before it ever reaches data.json.
"""
import json

def src(name, url):
    """One citation entry, in the {name, url} shape data.json uses."""
    return {"name": name, "url": url}

ET_TEND = src("Etymonline tend", "https://www.etymonline.com/word/tend")
ET_STA = src("Etymonline *sta-", "https://www.etymonline.com/word/*sta-")
ET_ION = src("Etymonline -ion", "https://www.etymonline.com/word/-ion")

def node(nid, form, display, lang, gloss, attested, kind, fam, note, sources, affix_role=None, freq=None):
    """Build one node dict; affix_role/frequency keys only when set.

    Optional keys are omitted rather than null so the fragment matches
    the shape hand-written nodes in data.json already have.
    """
    n = {"id": nid, "form": form, "display": display, "language": lang, "gloss": gloss,
         "attested": attested, "kind": kind, "family_id": fam, "note": note, "sources": sources}
    if affix_role:
        n["affix_role"] = affix_role
    if freq:
        n["frequency"] = freq
    return n

def edge(frm, to, typ, conf, note, sources):
    """Build one edge dict; id encodes endpoints + type for uniqueness."""
    return {"id": f"{frm}--{to}--{typ}", "from": frm, "to": to, "type": typ,
            "confidence": conf, "note": note, "sources": sources}

nodes = [
    node("pie-ten", "*ten-", "*ten-", "pie", "to stretch", False, "root", "tend", "PIE root behind Latin tendere.", [ET_TEND]),
    node("pie-sta", "*stā-", "*stā-", "pie", "to stand, set down, make firm", False, "root", "sta", "PIE root behind Latin sistere and stare.", [ET_STA]),
    node("lat-tendere", "tendere", "tendere", "la", "to stretch, extend, make tense; aim, direct", True, "form", "tend", "Latin verb, from PIE *ten-.", [ET_TEND]),
    node("lat-sistere", "sistere", "sistere", "la", "to stand still, stop, make stand, place", True, "form", "sta", "Latin verb, causative of stare, from PIE *stā-.", [ET_STA]),
    node("lat-stare", "stare", "stare", "la", "to stand", True, "form", "sta", "Latin verb, from PIE *stā-.", [ET_STA]),
    node("lat-intendere", "intendere", "intendere", "la", "to stretch out, extend; turn one's attention", True, "form", "tend", "Latin, in- + tendere.", [ET_TEND]),
    node("lat-attendere", "attendere", "attendere", "la", "to stretch toward, give heed to", True, "form", "tend", "Latin, ad- + tendere.", [ET_TEND]),
    node("lat-contendere", "contendere", "contendere", "la", "to stretch against, contend", True, "form", "tend", "Latin, con- + tendere.", [ET_TEND]),
    node("lat-insistere", "insistere", "insistere", "la", "to stand upon, persist", True, "form", "sta", "Latin, in- + sistere.", [ET_STA]),
    node("lat-persistere", "persistere", "persistere", "la", "to stand through, persist", True, "form", "sta", "Latin, per- + sistere.", [ET_STA]),
    node("lat-consistere", "consistere", "consistere", "la", "to stand together, consist", True, "form", "sta", "Latin, con- + sistere.", [ET_STA]),
    node("aff-in", "in-", "in-", "la", "in, into, toward; on, upon", True, "affix", None, "Latin prefix, shared by tend- and sist- words.", [ET_TEND], affix_role="prefix"),
    node("aff-ad", "ad-", "ad-", "la", "to, toward", True, "affix", None, "Latin prefix; d assimilates to t before tendere, giving at- in attend.", [ET_TEND], affix_role="prefix"),
    node("aff-con", "con-", "con-", "la", "together, with", True, "affix", None, "Latin prefix, shared by contend and consist.", [ET_TEND], affix_role="prefix"),
    node("aff-per", "per-", "per-", "la", "through, thoroughly", True, "affix", None, "Latin prefix in persist.", [ET_STA], affix_role="prefix"),
    node("aff-tent", "tent-", "tent-", "la", "stretch (past participle stem of tendere)", True, "affix", None, "Stem piece, from Latin tentus, past participle of tendere.", [ET_TEND], affix_role="stem"),
    node("aff-sist", "sist-", "sist-", "la", "stand (stem of sistere)", True, "affix", None, "Stem piece, from Latin sistere.", [ET_STA], affix_role="stem"),
    node("aff-ion", "-ion", "-ion", "la", "action, state, or condition of", True, "affix", None, "Suffix forming abstract nouns from verbs, from Latin -ionem.", [ET_ION], affix_role="suffix"),
    node("aff-ent", "-ent", "-ent", "la", "forming adjectives, one who does / is", True, "affix", None, "Suffix forming adjectives from present participles; semantic, not just inflection, in this test.", [ET_STA], affix_role="suffix"),
    node("en-intend", "intend", "intend", "en", "to direct one's attention to, to plan", True, "lemma", "tend", "Lemma; from Latin intendere via Old French entendre.", [ET_TEND], freq=3),
    node("en-attend", "attend", "attend", "en", "to give heed to, to be present", True, "lemma", "tend", "Lemma; from Latin attendere.", [ET_TEND], freq=3),
    node("en-contend", "contend", "contend", "en", "to struggle, to assert", True, "lemma", "tend", "Lemma; from Latin contendere.", [ET_TEND], freq=2),
    node("en-insist", "insist", "insist", "en", "to demand firmly, to stand upon", True, "lemma", "sta", "Lemma; from Latin insistere via Middle French insister.", [ET_STA], freq=3),
    node("en-persist", "persist", "persist", "en", "to continue firmly, to stand through", True, "lemma", "sta", "Lemma; from Latin persistere.", [ET_STA], freq=2),
    node("en-consist", "consist", "consist", "en", "to be composed of, to stand together", True, "lemma", "sta", "Lemma; from Latin consistere.", [ET_STA], freq=2),
    node("en-intention", "intention", "intention", "en", "the act of intending; a plan", True, "word", "tend", "Form of intend; in- + tent- + -ion.", [ET_TEND, ET_ION], freq=3),
    node("en-attention", "attention", "attention", "en", "the act of attending; heed", True, "word", "tend", "Form of attend; at- (ad-) + tent- + -ion.", [ET_TEND, ET_ION], freq=3),
    node("en-contention", "contention", "contention", "en", "struggle, dispute", True, "word", "tend", "Form of contend; con- + tent- + -ion.", [ET_TEND, ET_ION], freq=2),
    node("en-intent", "intent", "intent", "en", "intention, purpose", True, "word", "tend", "Form of intend; in- + tent-.", [ET_TEND], freq=2),
    node("en-insistent", "insistent", "insistent", "en", "demanding firmly", True, "word", "sta", "Form of insist; in- + sist- + -ent.", [ET_STA], freq=2),
    node("en-persistent", "persistent", "persistent", "en", "continuing firmly", True, "word", "sta", "Form of persist; per- + sist- + -ent.", [ET_STA], freq=2),
    node("en-consistent", "consistent", "consistent", "en", "in agreement, reliable", True, "word", "sta", "Form of consist; con- + sist- + -ent.", [ET_STA], freq=2),
]

edges = [
    edge("pie-ten", "lat-tendere", "inherited", "reconstructed", "PIE *ten- to Latin tendere.", [ET_TEND]),
    edge("pie-sta", "lat-sistere", "inherited", "reconstructed", "PIE *stā- to Latin sistere.", [ET_STA]),
    edge("pie-sta", "lat-stare", "inherited", "reconstructed", "PIE *stā- to Latin stare.", [ET_STA]),
    edge("aff-in", "lat-intendere", "component", "attested", "in- + tendere.", [ET_TEND]),
    edge("lat-tendere", "lat-intendere", "derived", "attested", "tendere with in-.", [ET_TEND]),
    edge("aff-ad", "lat-attendere", "component", "attested", "ad- + tendere, d assimilates to t.", [ET_TEND]),
    edge("lat-tendere", "lat-attendere", "derived", "attested", "tendere with ad-.", [ET_TEND]),
    edge("aff-con", "lat-contendere", "component", "attested", "con- + tendere.", [ET_TEND]),
    edge("lat-tendere", "lat-contendere", "derived", "attested", "tendere with con-.", [ET_TEND]),
    edge("aff-in", "lat-insistere", "component", "attested", "in- + sistere.", [ET_STA]),
    edge("lat-sistere", "lat-insistere", "derived", "attested", "sistere with in-.", [ET_STA]),
    edge("aff-per", "lat-persistere", "component", "attested", "per- + sistere.", [ET_STA]),
    edge("lat-sistere", "lat-persistere", "derived", "attested", "sistere with per-.", [ET_STA]),
    edge("aff-con", "lat-consistere", "component", "attested", "con- + sistere.", [ET_STA]),
    edge("lat-sistere", "lat-consistere", "derived", "attested", "sistere with con-.", [ET_STA]),
    edge("lat-intendere", "en-intend", "borrowed", "attested", "Latin intendere via Old French.", [ET_TEND]),
    edge("lat-attendere", "en-attend", "borrowed", "attested", "Latin attendere.", [ET_TEND]),
    edge("lat-contendere", "en-contend", "borrowed", "attested", "Latin contendere.", [ET_TEND]),
    edge("lat-insistere", "en-insist", "borrowed", "attested", "Latin insistere via Middle French.", [ET_STA]),
    edge("lat-persistere", "en-persist", "borrowed", "attested", "Latin persistere.", [ET_STA]),
    edge("lat-consistere", "en-consist", "borrowed", "attested", "Latin consistere.", [ET_STA]),
    edge("en-intend", "en-intention", "form_of", "attested", "intention is the noun form of intend.", [ET_TEND, ET_ION]),
    edge("en-attend", "en-attention", "form_of", "attested", "attention is the noun form of attend.", [ET_TEND, ET_ION]),
    edge("en-contend", "en-contention", "form_of", "attested", "contention is the noun form of contend.", [ET_TEND, ET_ION]),
    edge("en-intend", "en-intent", "form_of", "attested", "intent is a form of intend.", [ET_TEND]),
    edge("en-insist", "en-insistent", "form_of", "attested", "insistent is the adjective form of insist.", [ET_STA]),
    edge("en-persist", "en-persistent", "form_of", "attested", "persistent is the adjective form of persist.", [ET_STA]),
    edge("en-consist", "en-consistent", "form_of", "attested", "consistent is the adjective form of consist.", [ET_STA]),
    edge("aff-in", "en-intention", "component", "attested", "in- + tent- + -ion.", [ET_TEND, ET_ION]),
    edge("aff-tent", "en-intention", "component", "attested", "tent- stem.", [ET_TEND]),
    edge("aff-ion", "en-intention", "component", "attested", "-ion suffix.", [ET_ION]),
    edge("aff-ad", "en-attention", "component", "attested", "ad- (as at-) + tent- + -ion.", [ET_TEND, ET_ION]),
    edge("aff-tent", "en-attention", "component", "attested", "tent- stem.", [ET_TEND]),
    edge("aff-ion", "en-attention", "component", "attested", "-ion suffix.", [ET_ION]),
    edge("aff-con", "en-contention", "component", "attested", "con- + tent- + -ion.", [ET_TEND, ET_ION]),
    edge("aff-tent", "en-contention", "component", "attested", "tent- stem.", [ET_TEND]),
    edge("aff-ion", "en-contention", "component", "attested", "-ion suffix.", [ET_ION]),
    edge("aff-in", "en-intent", "component", "attested", "in- + tent-.", [ET_TEND]),
    edge("aff-tent", "en-intent", "component", "attested", "tent- stem.", [ET_TEND]),
    edge("aff-in", "en-insistent", "component", "attested", "in- + sist- + -ent.", [ET_STA]),
    edge("aff-sist", "en-insistent", "component", "attested", "sist- stem.", [ET_STA]),
    edge("aff-ent", "en-insistent", "component", "attested", "-ent suffix.", [ET_STA]),
    edge("aff-per", "en-persistent", "component", "attested", "per- + sist- + -ent.", [ET_STA]),
    edge("aff-sist", "en-persistent", "component", "attested", "sist- stem.", [ET_STA]),
    edge("aff-ent", "en-persistent", "component", "attested", "-ent suffix.", [ET_STA]),
    edge("aff-con", "en-consistent", "component", "attested", "con- + sist- + -ent.", [ET_STA]),
    edge("aff-sist", "en-consistent", "component", "attested", "sist- stem.", [ET_STA]),
    edge("aff-ent", "en-consistent", "component", "attested", "-ent suffix.", [ET_STA]),
    edge("aff-tent", "lat-tendere", "component", "probable", "tent- is the past participle stem of tendere; kept as probable, the stem is not a separate word.", [ET_TEND]),
    edge("aff-sist", "lat-sistere", "component", "probable", "sist- is the stem of sistere; kept as probable, same caveat.", [ET_STA]),
]

data = {
    "schema_version": "2-draft",
    "meta": {"name": "etymology explorer affix test", "updated": "2026-12-06",
             "note": "schema 02 draft test cluster, not merged into data.json"},
    "languages": [
        {"id": "pie", "name": "Proto-Indo-European", "family": "indo-european", "reconstructed": True},
        {"id": "la", "name": "Latin", "family": "italic", "reconstructed": False},
        {"id": "en", "name": "English", "family": "germanic", "reconstructed": False},
    ],
    "families": [
        {"id": "tend", "root_id": "pie-ten", "name": "*ten-", "gloss": "to stretch", "status": "curated"},
        {"id": "sta", "root_id": "pie-sta", "name": "*stā-", "gloss": "to stand", "status": "curated"},
    ],
    "nodes": nodes,
    "edges": edges,
}

json.dump(data, open("affix-test-tend-sist.json", "w"), indent=2, ensure_ascii=False)
print(f"nodes {len(nodes)} edges {len(edges)}")

ids = {n["id"] for n in nodes}
assert len(ids) == len(nodes)
by_id = {n["id"]: n for n in nodes}
for n in nodes:
    if n["kind"] == "affix":
        assert n.get("affix_role") in ("prefix", "stem", "suffix"), n
        assert n.get("family_id") is None, n
    else:
        assert n["family_id"] in ("tend", "sta"), n
for e in edges:
    assert e["from"] in ids and e["to"] in ids, e
    assert e["from"] != e["to"]
    if e["type"] == "component":
        assert by_id[e["from"]]["kind"] == "affix", e
    if e["type"] == "form_of":
        assert by_id[e["from"]]["kind"] == "lemma", e
        assert by_id[e["to"]]["kind"] == "word", e
print("v2 test validation ok")
for piece in ("aff-in", "aff-ion", "aff-tent", "aff-sist", "aff-con"):
    users = [e["to"] for e in edges if e["type"] == "component" and e["from"] == piece]
    print(piece, "->", users)
