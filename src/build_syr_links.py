#!/usr/bin/env python3
"""Statistical Syriac -> Greek links -> data/syr_greek_links.json.gz.

For each Syriac surface form found in >= 3 verses, the Dice coefficient against every Greek Strong's number:
    dice = 2 * |verses with both| / (|verses with the form| + |verses with the Strong's number|)
Keeps the top 3 with dice >= 0.5. It is verse-level co-occurrence, NOT a word alignment: treat it as a hint.
Needs data/syr_surface_index.json.gz (build_peshitta.py) and data/strongs_index.json.gz (build_index.py).
Run from the project root:  python3 src/build_syr_links.py
"""
import gzip, json, os
from collections import Counter, defaultdict

syr = json.load(gzip.open("data/syr_surface_index.json.gz", "rt", encoding="utf-8"))
strongs = json.load(gzip.open("data/strongs_index.json.gz", "rt"))
g_by_verse = defaultdict(list)
g_count = {}
for g, refs in strongs.items():
    if g.startswith("G"):
        refs = set(refs)
        g_count[g] = len(refs)
        for r in refs:
            g_by_verse[r].append(g)
links = {}
for form, refs in syr.items():
    refs = set(refs)
    if len(refs) < 3:
        continue
    co = Counter(g for r in refs for g in g_by_verse.get(r, ()))
    best = sorted(((round(2 * c / (len(refs) + g_count[g]), 2), g) for g, c in co.items()), reverse=True)[:3]
    best = [[g, d] for d, g in best if d >= 0.5]
    if best:
        links[form] = best
with gzip.open("data/syr_greek_links.json.gz", "wt", encoding="utf-8") as f:
    json.dump(links, f, ensure_ascii=False, separators=(",", ":"))
print(f"forms with >= 3 verses: {sum(len(r) >= 3 for r in syr.values())}, linked: {len(links)}")
for w in ["ܐܒܘܢ", "ܐܠܗܐ", "ܡܫܝܚܐ", "ܝܫܘܥ", "ܚܘܒܐ", "ܡܠܬܐ", "ܪܘܚܐ"]:
    print(w, links.get(w))
print(f"syr_greek_links.json.gz {os.path.getsize('data/syr_greek_links.json.gz') / 1e6:.2f} MB")
