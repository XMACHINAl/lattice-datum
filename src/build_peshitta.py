#!/usr/bin/env python3
"""Syriac Peshitta layer: CrossWire SWORD module "Peshitta" (British and Foreign Bible Society 1905 text,
Public Domain) -> data/syr_verse_text.json.gz and data/syr_surface_index.json.gz.

Run from the repo root:  python3 src/build_peshitta.py      (needs: pip install pysword)
Surface text only: the module has no lemma or Strong's tagging."""
import gzip, json, os, re, urllib.request, zipfile
from collections import defaultdict

URL = "https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/Peshitta.zip"
ZIP = "/tmp/crosswire/Peshitta.zip"
OUT = "data"

os.makedirs(os.path.dirname(ZIP), exist_ok=True)
if not (os.path.exists(ZIP) and os.path.getsize(ZIP) > 1000):
    urllib.request.urlretrieve(URL, ZIP)

conf = zipfile.ZipFile(ZIP).read("mods.d/peshitta.conf").decode("utf-8")
lic = re.search(r"^DistributionLicense=(.*)$", conf, re.M)
if not lic or lic.group(1).strip().lower() != "public domain":
    raise SystemExit(f"Peshitta module license is not Public Domain: {lic and lic.group(1)!r}")
print("DistributionLicense:", lic.group(1).strip(), "| Versification:", re.search(r"^Versification=(.*)$", conf, re.M).group(1))

from pysword.modules import SwordModules
mods = SwordModules(ZIP)
mods.parse_modules()
bible = mods.get_bible_from_module("Peshitta")

def norm(word):
    """Consonantal form: drop vowel points/diacritics (U+0730-U+074A), punctuation and marks; fold final-form semkath."""
    word = re.sub(r"[\u0730-\u074A\u0700-\u070F\u200c\u200d]", "", word).replace("\u0724", "\u0723")
    return re.sub(r"[^\u0710-\u072F\u074D-\u074F]", "", word)

text, surface, words, books = {}, defaultdict(list), 0, []
for book in bible.get_structure().get_books()["nt"]:   # OSIS names match OpenBible/crossref ids (Matt ... Rev)
    n_before = len(text)
    for ch in range(1, book.num_chapters + 1):
        for vs in range(1, book.chapter_lengths[ch - 1] + 1):
            t = bible.get(books=[book.osis_name], chapters=[ch], verses=[vs]).strip()
            # a few module verses carry the next verse inline after its number (Mark.9.49 "... 50 ..."): split them out
            parts = re.split(r"\s+(\d+)\s+", t)
            pieces = [(vs, parts[0])] + [(int(parts[i]), parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
            for v, t in pieces:
                t = t.strip()
                vid = f"{book.osis_name}.{ch}.{v}"
                if not t or vid in text:
                    continue
                if v != vs:
                    print("split inline verse:", vid)
                text[vid] = t
                for w in t.split():
                    f = norm(w)
                    if f:
                        words += 1
                        if not surface[f] or surface[f][-1] != vid:
                            surface[f].append(vid)
    books.append(f"{book.osis_name}:{len(text) - n_before}")
print("books:", " ".join(books))
print("verses:", len(text), "words:", words, "unique forms:", len(surface))

def dump(name, obj):
    p = os.path.join(OUT, name)
    with gzip.open(p, "wt", encoding="utf-8") as g:
        json.dump(obj, g, ensure_ascii=False, separators=(",", ":"))
    print(name, round(os.path.getsize(p) / 1e6, 2), "MB,", len(obj), "keys")

dump("syr_verse_text.json.gz", text)
dump("syr_surface_index.json.gz", {k: v for k, v in sorted(surface.items())})
