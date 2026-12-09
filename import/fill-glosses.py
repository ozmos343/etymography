#!/usr/bin/env python3
"""Fill empty glosses in data.json from Wiktionary.

Pass 1: piece-using words (targets of component edges) — priority.
Pass 2: remaining empty-gloss etymwn nodes.

Rules (oz, 2026-12-07): never invent a meaning. First / most common
sense only, one line. If no Wiktionary entry, leave gloss "".
Keep the etymwn source, add a Wiktionary source. Keep the note
"etymwn derived form, imported, unreviewed" unchanged.
No new nodes/edges, no other field changes.
"""
import json, re, sys, time, html, os, threading, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

CACHE_LOCK = threading.Lock()

def save_cache(cache):
    # snapshot under lock + atomic replace: never leave a torn file behind
    with CACHE_LOCK:
        snap = dict(cache)
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(snap, f, indent=1)
    os.replace(tmp, CACHE_PATH)

UA = {"User-Agent": "etymography-gloss-fill/1.0 (contact: ozmos343; bulk gloss fill, respectful rate)"}
# wiktionary endpoints: env vars win, defaults are the live service.
# (the per-entry etymonline / wiktionary source urls in the one-off
# import scripts are citation data, not app config — left as-is.)
API_BASE = os.environ.get("WIKTIONARY_API_BASE", "https://en.wiktionary.org/api/rest_v1")
API = API_BASE + "/page/definition/{}"
WIKI_PAGE_URL = os.environ.get("WIKTIONARY_PAGE_URL", "https://en.wiktionary.org/wiki/")
CACHE_PATH = "import/gloss-fill-cache.json"
DATA_PATH = "data.json"

def clean_def(raw):
    # strip <style>/<script> blocks FIRST (their CSS text survives tag-stripping)
    txt = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", raw or "", flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", "", txt)
    txt = html.unescape(txt)
    # safety net: any leftover CSS fragments from parser output
    txt = re.sub(r"\.mw-parser-output[^{]*\{[^}]*\}", "", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt

def first_sentence(txt, limit=220):
    # take up to the first sentence end, but keep short definitions whole
    if len(txt) <= limit:
        return txt
    m = re.search(r"\.\s", txt)
    if m and m.start() > 20:
        return txt[: m.start() + 1]
    return txt[:limit].rsplit(" ", 1)[0] + "…"

def cache_set(cache, key, value):
    with CACHE_LOCK:
        cache[key] = value
        return cache[key]

def lookup(word, lang, cache):
    key = f"{lang}:{word}"
    with CACHE_LOCK:
        if key in cache:
            return cache[key]
    url = API.format(urllib.parse.quote(word))
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=20) as r:
                payload = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return cache_set(cache, key, {"status": "no-entry"})
            if e.code in (429, 500, 502, 503):
                last = e
                time.sleep(2 ** attempt * 2)
                continue
            return cache_set(cache, key, {"status": f"http-{e.code}"})
        except Exception as e:  # network hiccup, retry
            last = e
            time.sleep(2 ** attempt * 2)
    else:
        return cache_set(cache, key, {"status": f"error:{last}"})

    # payload: {langcode: [{partOfSpeech, language, definitions:[{definition}]}]}
    # prefer the node's own language, then English
    order = []
    if lang in payload:
        order.append(lang)
    if "en" in payload and "en" not in order:
        order.append("en")
    order.extend(k for k in payload if k not in order)
    for code in order:
        for entry in payload.get(code, []):
            for d in entry.get("definitions", []):
                txt = clean_def(d.get("definition", ""))
                if not txt:
                    continue
                # skip bare cross-references / alternate forms with no meaning
                if re.match(r"^(Alternative (form|spelling|capitalization)|Misspelling|Obsolete (form|spelling)) of ", txt, re.I):
                    continue
                gloss = first_sentence(txt)
                # skip definitions that are just "form of X" with no content? keep them:
                # "plural of X" / "past tense of X" is real information about the form.
                return cache_set(cache, key, {"status": "filled", "gloss": gloss, "lang_found": code})
    return cache_set(cache, key, {"status": "no-definition"})

def main():
    d = json.load(open(DATA_PATH))
    try:
        cache = json.load(open(CACHE_PATH))
    except FileNotFoundError:
        cache = {}
    piece_users = {e["to"] for e in d["edges"] if e["type"] == "component"}
    empty = [n for n in d["nodes"] if n.get("gloss") == ""]
    group1 = [n for n in empty if n["id"] in piece_users]
    group2 = [n for n in empty if n["id"] not in piece_users]
    print(f"empty total {len(empty)}; piece-using {len(group1)}; rest {len(group2)}")

    def process(nodes, label):
        results = {}
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = {ex.submit(lookup, n["form"], n["language"], cache): n for n in nodes}
            done = 0
            for fut in as_completed(futs):
                n = futs[fut]
                try:
                    results[n["id"]] = fut.result()
                except Exception as e:
                    results[n["id"]] = {"status": f"error:{e}"}
                done += 1
                if done % 100 == 0:
                    print(f"  {label}: {done}/{len(nodes)} looked up")
                    save_cache(cache)
        return results

    r1 = process(group1, "piece-using")
    save_cache(cache)
    r2 = process(group2, "rest")
    save_cache(cache)

    # apply fills
    by_id = {n["id"]: n for n in d["nodes"]}
    stats = {}
    for label, results in (("piece-using", r1), ("rest", r2)):
        filled = blank = 0
        reasons = {}
        for nid, res in results.items():
            if res.get("status") == "filled":
                n = by_id[nid]
                n["gloss"] = res["gloss"]
                word = n["form"]
                src = {"name": f"Wiktionary: {word}",
                       "url": f"{WIKI_PAGE_URL}{urllib.parse.quote(word)}"}
                if src not in n.get("sources", []):
                    n.setdefault("sources", []).append(src)
                filled += 1
            else:
                blank += 1
                reasons[res.get("status", "?")] = reasons.get(res.get("status", "?"), 0) + 1
        stats[label] = {"filled": filled, "blank": blank, "reasons": reasons}
        print(label, stats[label])

    json.dump(d, open(DATA_PATH, "w"), indent=2, ensure_ascii=False)
    json.dump({"stats": stats, "results": {**r1, **r2}},
              open("import/gloss-fill-01-results.json", "w"), indent=1)
    print("wrote data.json; results in import/gloss-fill-01-results.json")

if __name__ == "__main__":
    main()
