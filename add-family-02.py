"""Add the *ǵenh₁- family (genh1) to data.json — one-off, already run.

Hand-curated seed family: kin/kind/king on the Germanic side,
genus/generate/gender/nation/nature on the Latin side, genos/genesis
on the Greek side, Sanskrit janati as an attested cognate (explicitly
not a parent of the English words). Sources are Etymonline *gene- and
Wiktionary *ǵenh₁-; the two spellings are transcription conventions
for the same root, recorded as variants on the root node rather than
as separate roots.

Uncertainty is kept in the data, not smoothed over: king's link to
kin is probable (Etymonline: uncertain origin), and gene is a 1909
coinage, so its edge is probable too.

This mutates data.json in place and is NOT idempotent — running it
again would append a second copy of the family. It stays in the repo
as the provenance record of where these nodes came from. Run
validate.py after any edit like this.
"""
import json, pathlib
p = pathlib.Path(__file__).resolve().parent / "data.json"
d = json.loads(p.read_text())
GENE = {"name": "Etymonline *gene-", "url": "https://www.etymonline.com/word/*gene-"}
WIK = {"name": "Wiktionary: *ǵenh₁-", "url": "https://en.wiktionary.org/wiki/Reconstruction:Proto-Indo-European/%C7%B5enh%E2%82%81-"}
d["families"].append({"gloss": "to produce, beget, give birth", "id": "genh1", "name": "*ǵenh₁-", "root_id": "pie-genh1"})
nodes = [
 {"attested": False, "display": "*ǵenh₁-", "family_id": "genh1", "form": "*ǵenh₁-", "frequency": 2, "gloss": "to produce, beget, give birth", "id": "pie-genh1", "kind": "root", "language": "pie", "note": "PIE root. Etymonline writes *gene- / *genə-, Wiktionary writes *ǵenh₁-.", "period": "reconstructed", "sources": [GENE, WIK], "variants": ["*gene-", "*genə-"]},
 {"attested": False, "display": "*kunją", "family_id": "genh1", "form": "*kunją", "frequency": 1, "gloss": "family, race", "id": "pgmc-kunja", "kind": "form", "language": "pgmc", "note": "Proto-Germanic form, reconstructed.", "period": "reconstructed", "sources": [GENE]},
 {"attested": False, "display": "*kundjaz", "family_id": "genh1", "form": "*kundjaz", "frequency": 1, "gloss": "family, race", "id": "pgmc-kundjaz", "kind": "form", "language": "pgmc", "note": "Proto-Germanic form behind kind, reconstructed.", "period": "reconstructed", "sources": [GENE]},
 {"attested": False, "display": "*kuningaz", "family_id": "genh1", "form": "*kuningaz", "frequency": 1, "gloss": "king, ruler", "id": "pgmc-kuningaz", "kind": "form", "language": "pgmc", "note": "Proto-Germanic form behind king, reconstructed. Its link to *kunją is probable, not certain.", "period": "reconstructed", "sources": [{"name": "Etymonline king", "url": "https://www.etymonline.com/word/king"}]},
 {"attested": True, "display": "genus", "family_id": "genh1", "form": "genus", "frequency": 2, "gloss": "race, stock, kind; family, birth, descent, origin", "id": "lat-genus", "kind": "form", "language": "la", "note": "Latin genus, genitive generis.", "sources": [{"name": "Etymonline genus", "url": "https://www.etymonline.com/word/genus"}]},
 {"attested": True, "display": "gignere", "family_id": "genh1", "form": "gignere", "frequency": 1, "gloss": "to beget", "id": "lat-gignere", "kind": "form", "language": "la", "note": "Latin verb, to bring forth, beget.", "sources": [GENE]},
 {"attested": True, "display": "generare", "family_id": "genh1", "form": "generare", "frequency": 1, "gloss": "to bring forth, beget, produce", "id": "lat-generare", "kind": "form", "language": "la", "note": "Latin verb, from genus.", "sources": [GENE]},
 {"attested": True, "display": "nasci", "family_id": "genh1", "form": "nasci", "frequency": 1, "gloss": "to be born", "id": "lat-nasci", "kind": "form", "language": "la", "note": "Latin verb, Old Latin gnasci, to be born.", "sources": [GENE]},
 {"attested": True, "display": "natus", "family_id": "genh1", "form": "natus", "frequency": 1, "gloss": "born", "id": "lat-natus", "kind": "form", "language": "la", "note": "Latin past participle of nasci, born.", "sources": [GENE]},
 {"attested": True, "display": "genos", "family_id": "genh1", "form": "genos", "frequency": 1, "gloss": "race, kind", "id": "grc-genos", "kind": "form", "language": "grc", "note": "Greek genos, race, kind.", "sources": [GENE]},
 {"attested": True, "display": "gignesthai", "family_id": "genh1", "form": "gignesthai", "frequency": 1, "gloss": "to become, happen, be born", "id": "grc-gignesthai", "kind": "form", "language": "grc", "note": "Greek verb, to come into being, to be born.", "sources": [GENE]},
 {"attested": True, "display": "janati", "family_id": "genh1", "form": "janati", "frequency": 1, "gloss": "begets, bears", "id": "san-janati", "kind": "form", "language": "sa", "note": "Sanskrit, attested cognate, not a parent of the English words.", "sources": [WIK]},
 {"attested": True, "display": "kin", "family_id": "genh1", "form": "kin", "frequency": 3, "gloss": "family, race", "id": "en-kin", "kind": "word", "language": "en", "note": "Old English cynn, family, race, from Proto-Germanic *kunją.", "period": "old english", "sources": [GENE]},
 {"attested": True, "display": "kind", "family_id": "genh1", "form": "kind", "frequency": 3, "gloss": "class, sort, variety", "id": "en-kind", "kind": "word", "language": "en", "note": "Old English gecynd, kind, nature, race, from Proto-Germanic *kundjaz.", "period": "old english", "sources": [{"name": "Etymonline kind", "url": "https://www.etymonline.com/word/kind"}]},
 {"attested": True, "display": "kindred", "family_id": "genh1", "form": "kindred", "frequency": 2, "gloss": "family, relatives", "id": "en-kindred", "kind": "word", "language": "en", "note": "Middle English kinrede, from kin.", "sources": [GENE]},
 {"attested": True, "display": "king", "family_id": "genh1", "form": "king", "frequency": 3, "gloss": "ruler", "id": "en-king", "kind": "word", "language": "en", "note": "Old English cyning, from Proto-Germanic *kuningaz. Its link to kin is probable, not certain, Etymonline calls it of uncertain origin, possibly related to cynn.", "period": "old english", "sources": [{"name": "Etymonline king", "url": "https://www.etymonline.com/word/king"}]},
 {"attested": True, "display": "genus", "family_id": "genh1", "form": "genus", "frequency": 2, "gloss": "kind or class of things", "id": "en-genus", "kind": "word", "language": "en", "note": "Borrowed from Latin genus, race, stock, kind.", "sources": [{"name": "Etymonline genus", "url": "https://www.etymonline.com/word/genus"}]},
 {"attested": True, "display": "generate", "family_id": "genh1", "form": "generate", "frequency": 3, "gloss": "to beget, produce", "id": "en-generate", "kind": "word", "language": "en", "note": "From Latin generare, to beget, produce, from genus.", "sources": [GENE]},
 {"attested": True, "display": "generation", "family_id": "genh1", "form": "generation", "frequency": 3, "gloss": "act of procreating; a body born about the same period", "id": "en-generation", "kind": "word", "language": "en", "note": "From Latin generatio, noun of action from generare.", "sources": [GENE]},
 {"attested": True, "display": "general", "family_id": "genh1", "form": "general", "frequency": 3, "gloss": "pertaining to a whole class", "id": "en-general", "kind": "word", "language": "en", "note": "Via Latin generalis, from genus.", "sources": [GENE]},
 {"attested": True, "display": "gender", "family_id": "genh1", "form": "gender", "frequency": 3, "gloss": "kind, sort, class", "id": "en-gender", "kind": "word", "language": "en", "note": "From Old French gendre, genre, from stem of Latin genus.", "sources": [{"name": "Etymonline gender", "url": "https://www.etymonline.com/word/gender"}]},
 {"attested": True, "display": "genre", "family_id": "genh1", "form": "genre", "frequency": 2, "gloss": "kind, species", "id": "en-genre", "kind": "word", "language": "en", "note": "Via French genre, from Latin genus.", "sources": [GENE]},
 {"attested": True, "display": "gene", "family_id": "genh1", "form": "gene", "frequency": 2, "gloss": "hereditary unit", "id": "en-gene", "kind": "word", "language": "en", "note": "Coined 1909, from Greek genea, generation, race. Modern coinage, not an old borrowing, so this edge is probable.", "sources": [GENE]},
 {"attested": True, "display": "genesis", "family_id": "genh1", "form": "genesis", "frequency": 2, "gloss": "origin, creation", "id": "en-genesis", "kind": "word", "language": "en", "note": "Via Greek genesis, from gignesthai, and Latin genesis.", "sources": [GENE]},
 {"attested": True, "display": "genealogy", "family_id": "genh1", "form": "genealogy", "frequency": 2, "gloss": "account of descent", "id": "en-genealogy", "kind": "word", "language": "en", "note": "Via Greek genealogia, genos + logia.", "sources": [GENE]},
 {"attested": True, "display": "engender", "family_id": "genh1", "form": "engender", "frequency": 2, "gloss": "to beget, cause, produce", "id": "en-engender", "kind": "word", "language": "en", "note": "From Old French engendrer, Latin ingenerare, from gignere.", "sources": [GENE]},
 {"attested": True, "display": "native", "family_id": "genh1", "form": "native", "frequency": 3, "gloss": "born in a place", "id": "en-native", "kind": "word", "language": "en", "note": "From Latin nativus, innate, produced by birth, from natus.", "sources": [GENE]},
 {"attested": True, "display": "nation", "family_id": "genh1", "form": "nation", "frequency": 3, "gloss": "a people", "id": "en-nation", "kind": "word", "language": "en", "note": "From Latin natio, birth, origin, a people, from nasci.", "sources": [GENE]},
 {"attested": True, "display": "nature", "family_id": "genh1", "form": "nature", "frequency": 3, "gloss": "innate character; the natural world", "id": "en-nature", "kind": "word", "language": "en", "note": "From Latin natura, birth, innate character, from nasci.", "sources": [GENE]},
 {"attested": True, "display": "natal", "family_id": "genh1", "form": "natal", "frequency": 1, "gloss": "pertaining to birth", "id": "en-natal", "kind": "word", "language": "en", "note": "From Latin natalis, pertaining to birth, from natus.", "sources": [GENE]},
]
edges = [
 ("pie-genh1", "pgmc-kunja", "inherited", "reconstructed", "Reconstructed intermediate.", [GENE]),
 ("pgmc-kunja", "pgmc-kundjaz", "derived", "reconstructed", "Reconstructed form behind kind.", [GENE]),
 ("pie-genh1", "lat-genus", "inherited", "reconstructed", "Reconstructed link, Latin form itself is attested.", [GENE]),
 ("pie-genh1", "lat-gignere", "inherited", "reconstructed", "Reconstructed link, Latin form itself is attested.", [GENE]),
 ("pie-genh1", "lat-nasci", "inherited", "reconstructed", "Reconstructed link, Latin form itself is attested.", [GENE]),
 ("pie-genh1", "grc-genos", "inherited", "reconstructed", "Reconstructed link, Greek form itself is attested.", [GENE]),
 ("pie-genh1", "grc-gignesthai", "inherited", "reconstructed", "Reconstructed link, Greek form itself is attested.", [GENE]),
 ("pie-genh1", "san-janati", "cognate", "reconstructed", "Cognate, not a derivation. Sanskrit shares the parent, it is not a parent of the English words.", [WIK]),
 ("pgmc-kunja", "en-kin", "inherited", "attested", "Old English cynn, from Proto-Germanic *kunją.", [GENE]),
 ("en-kin", "en-kindred", "derived", "attested", "Middle English kinrede, from kin.", [GENE]),
 ("pgmc-kundjaz", "en-kind", "inherited", "attested", "Old English gecynd, from Proto-Germanic *kundjaz.", [{"name": "Etymonline kind", "url": "https://www.etymonline.com/word/kind"}]),
 ("pgmc-kunja", "pgmc-kuningaz", "derived", "probable", "Probable. Etymonline calls king of uncertain origin, possibly related to cynn, making a king originally a leader of the people.", [{"name": "Etymonline king", "url": "https://www.etymonline.com/word/king"}]),
 ("pgmc-kuningaz", "en-king", "inherited", "attested", "Old English cyning, from Proto-Germanic *kuningaz.", [{"name": "Etymonline king", "url": "https://www.etymonline.com/word/king"}]),
 ("lat-genus", "en-genus", "borrowed", "attested", "Borrowed from Latin genus.", [{"name": "Etymonline genus", "url": "https://www.etymonline.com/word/genus"}]),
 ("lat-genus", "lat-generare", "derived", "attested", "Latin generare, from genus.", [GENE]),
 ("lat-generare", "en-generate", "borrowed", "attested", "From Latin generare.", [GENE]),
 ("lat-generare", "en-generation", "borrowed", "attested", "From Latin generatio, from generare.", [GENE]),
 ("lat-genus", "en-general", "borrowed", "attested", "Via Latin generalis, from genus.", [GENE]),
 ("lat-genus", "en-gender", "borrowed", "attested", "From Old French gendre, genre, from stem of Latin genus.", [{"name": "Etymonline gender", "url": "https://www.etymonline.com/word/gender"}]),
 ("lat-genus", "en-genre", "borrowed", "attested", "Via French genre, from Latin genus.", [GENE]),
 ("lat-nasci", "lat-natus", "derived", "attested", "Latin natus, past participle of nasci.", [GENE]),
 ("lat-natus", "en-native", "borrowed", "attested", "From Latin nativus, from natus.", [GENE]),
 ("lat-natus", "en-nation", "borrowed", "attested", "From Latin natio, from nasci.", [GENE]),
 ("lat-natus", "en-nature", "borrowed", "attested", "From Latin natura, from nasci.", [GENE]),
 ("lat-natus", "en-natal", "borrowed", "attested", "From Latin natalis, from natus.", [GENE]),
 ("grc-genos", "en-genealogy", "borrowed", "attested", "Via Greek genealogia, genos + logia.", [GENE]),
 ("grc-genos", "en-gene", "borrowed", "probable", "Probable. Coined 1909, from Greek genea, generation, race. Modern coinage, not an old borrowing.", [GENE]),
 ("grc-gignesthai", "en-genesis", "borrowed", "attested", "Via Greek genesis, from gignesthai.", [GENE]),
 ("lat-gignere", "en-engender", "borrowed", "attested", "From Old French engendrer, Latin ingenerare, from gignere.", [GENE]),
]
for f, t, typ, conf, note, src in edges:
    d["edges"].append({"confidence": conf, "from": f, "id": f + "--" + t, "note": note, "sources": src, "to": t, "type": typ})
d["nodes"].extend(nodes)
d["meta"]["updated"] = "2026-12-06"
p.write_text(json.dumps(d, indent=2, sort_keys=True, ensure_ascii=False))
print(f"nodes {len(d['nodes'])} edges {len(d['edges'])} families {len(d['families'])}")
