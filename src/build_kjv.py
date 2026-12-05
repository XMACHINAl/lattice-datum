#!/usr/bin/env python3
"""KJV English text -> data/kjv.json.gz (verse id -> text), with verse ids matching crossrefs.json.gz.

Source: thiagobodruk/bible en_kjv.json (King James Version, public domain).
Run from the project root:  python3 src/build_kjv.py [path/to/en_kjv.json]
"""
import gzip, json, os, sys, urllib.request

URL = "https://raw.githubusercontent.com/thiagobodruk/bible/master/json/en_kjv.json"
CACHE = "/tmp/kjv/en_kjv.json"
# en_kjv.json lists the 66 books in Protestant order; these are the OSIS ids used by the graph
BOOKS = ("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer "
         "Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal "
         "Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev").split()

src = sys.argv[1] if len(sys.argv) > 1 else CACHE
if not os.path.exists(src):
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    print("downloading", URL)
    urllib.request.urlretrieve(URL, CACHE)
books = json.load(open(src, encoding="utf-8-sig"))
assert len(books) == 66, len(books)
out = {}
for osis, b in zip(BOOKS, books):
    for c, chap in enumerate(b["chapters"], 1):
        for v, t in enumerate(chap, 1):
            out[f"{osis}.{c}.{v}"] = t.strip()

graph = json.load(gzip.open("data/crossrefs.json.gz", "rt"))
print(f"verses: {len(out)}  graph nodes without KJV text: {sorted(set(graph) - set(out))}")
with gzip.open("data/kjv.json.gz", "wt", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(f"kjv.json.gz {os.path.getsize('data/kjv.json.gz') / 1e6:.2f} MB")
