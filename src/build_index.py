#!/usr/bin/env python3
"""bible-index build script: morphhb + UGNT -> gzipped JSON indexes."""
import gzip, json, os, re, unicodedata, xml.etree.ElementTree as ET
from collections import defaultdict, Counter

OUT = "data"
os.makedirs(OUT, exist_ok=True)

def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return
    import requests
    r = requests.get(url, timeout=600)
    r.raise_for_status()
    open(path, "wb").write(r.content)

# morphhb: one OSIS file per book (no MasoreticText.xml). UGNT: one USFM file per book on Door43.
OT = "Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal".split()
NT = dict(zip("MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV".split(),
              "Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev".split()))
os.makedirs("/tmp/morphhb", exist_ok=True); os.makedirs("/tmp/ugnt", exist_ok=True)
for b in OT:
    fetch(f"https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/{b}.xml", f"/tmp/morphhb/{b}.xml")
for n, code in enumerate(NT, start=41):
    fetch(f"https://git.door43.org/unfoldingWord/UGNT/raw/branch/master/{n}-{code}.usfm", f"/tmp/ugnt/{n}-{code}.usfm")
# WLC -> KJV versification table, and Strong's Hebrew lexicon (headwords, xlit, pron, glosses)
fetch("https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/VerseMap.xml", "/tmp/morphhb/VerseMap.xml")
fetch("https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/HebrewStrong.xml", "/tmp/morphhb/HebrewStrong.xml")

def parse_osis(path):
    root = ET.parse(path).getroot()
    verses = {}
    for verse in root.iter("{http://www.bibletechnologies.net/2003/OSIS/namespace}verse"):
        osisID = verse.get("osisID")
        if not osisID:
            continue
        words = []
        for w in verse.iter("{http://www.bibletechnologies.net/2003/OSIS/namespace}w"):
            text = "".join(w.itertext()).strip()
            if text:
                words.append({"id": w.get("id"), "lemma": w.get("lemma"), "morph": w.get("morph"), "text": text})
        verses[osisID] = words
    return verses

def parse_usfm(path, book):
    verses, ch, vid = {}, 0, None
    text = re.sub(r"\\f .*?\\f\*", "", open(path, encoding="utf-8").read())  # drop footnotes
    for m in re.finditer(r"\\c\s+(\d+)|\\v\s+(\d+)|\\w\s+([^|\\]+)\|([^\\]*)\\w\*", text):
        if m.group(1):
            ch = int(m.group(1))
        elif m.group(2):
            vid = f"{book}.{ch}.{int(m.group(2))}"
            verses.setdefault(vid, [])
        elif vid:
            a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(4)))
            words = verses[vid]
            words.append({"id": a.get("x-id") or f"{vid}.w{len(words)+1}", "lemma": a.get("lemma"),
                          "morph": a.get("x-morph"), "text": m.group(3).strip(), "strong": a.get("strong")})
    return verses

heb, grk = {}, {}
for b in OT:
    heb.update(parse_osis(f"/tmp/morphhb/{b}.xml"))
for n, code in enumerate(NT, start=41):
    grk.update(parse_usfm(f"/tmp/ugnt/{n}-{code}.usfm", NT[code]))
print("Hebrew verses:", len(heb), "Greek verses:", len(grk))

# Versification: renumber Hebrew (WLC) verses to English (KJV) numbering so ids match the crossref graph.
# Psalm titles merge into verse 1; a WLC verse split across two KJV verses ("!a"/"!b") is indexed under both.
targets = defaultdict(list)
for v in ET.parse("/tmp/morphhb/VerseMap.xml").getroot().iter("{http://www.APTBibleTools.com/namespace}verse"):
    w, k = v.get("wlc"), v.get("kjv").split("!")[0]
    targets[w.split("!")[0]].append((w, k))
vmap = {}
for base, pairs in targets.items():
    ks = [k for _, k in pairs]
    halves = {w[-1] for w, _ in pairs if "!" in w}
    if halves and halves != {"a", "b"}:
        ks.append(base)  # only one half moves; the other half stays at the same number
    vmap[base] = list(dict.fromkeys(ks))
heb_en, heb_versemap = {}, defaultdict(list)
for wid, words in heb.items():
    for eid in vmap.get(wid, [wid]):
        heb_en.setdefault(eid, []).extend(words)
        heb_versemap[eid].append(wid)
heb_versemap = {e: ws for e, ws in heb_versemap.items() if ws != [e]}
print("Hebrew verses after WLC->KJV renumbering:", len(heb_en), "| renumbered/merged:", len(heb_versemap))
heb = heb_en

lemma_idx, strongs_idx, morph_idx, prefix, surface = defaultdict(set), defaultdict(set), defaultdict(set), defaultdict(set), {}
verse_surface = {}

def add_word(verse_id, w):
    if w.get("id"):
        surface[w["id"]] = w
    lem = w.get("lemma")
    if lem:
        lemma_idx[lem].add(verse_id)
        for i in range(1, len(lem)+1):
            prefix[lem[:i]].add(lem)
    m = w.get("morph")
    if m:
        morph_idx[m].add(verse_id)
    # Strong's: UGNT has strong="G00260" (4 digits + extra digit) -> "G26"; morphhb lemma "b/7225", "1254 a" -> "H7225", "H1254"
    st = w.get("strong")
    if st:
        for s in re.findall(r"G(\d{4})", st):
            strongs_idx["G" + str(int(s))].add(verse_id)
    elif lem:
        for s in re.findall(r"\d+", lem):
            strongs_idx["H" + str(int(s))].add(verse_id)

for vid, words in list(heb.items()) + list(grk.items()):
    for w in words:
        add_word(vid, w)
    verse_surface[vid] = [w["text"].replace("/", "") for w in words]

# Hebrew word search: normalized surface forms (letters only, final forms at word end), full token and stem
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
TOFINAL = dict(zip("כמנפצ", "ךםןףץ"))
def heb_norm(t):
    t = re.sub(r"[^\u05D0-\u05EA/]", "", t).translate(FINALS)
    return "/".join(x[:-1] + TOFINAL.get(x[-1], x[-1]) if x else x for x in t.split("/"))
heb_surface, form_strongs = defaultdict(set), defaultdict(Counter)
for vid, words in heb.items():
    for w in words:
        segs = heb_norm(w["text"]).split("/")
        lparts = (w.get("lemma") or "").split("/")
        main = next((i for i, x in enumerate(lparts) if re.search(r"\d", x)), None)
        h = "H" + str(int(re.search(r"\d+", lparts[main]).group())) if main is not None else None
        forms = {heb_norm("".join(segs))}
        if main is not None and main < len(segs) and segs[main]:
            forms.add(segs[main])
        for f in forms - {""}:
            heb_surface[f].add(vid)
            if h:
                form_strongs[f][h] += 1

# Lexicon + transliteration. skel() folds a Latin transliteration to a consonant skeleton:
# vowels, w/y/j, alef/ayin marks dropped; sh/s/ts/tz/c-cedilla -> S, ch/kh/h -> H, k/q -> K, ph/f/p -> P, th/t -> T.
def ascii_fold(s):
    s = unicodedata.normalize("NFKD", s.replace("ç", "s").replace("Ç", "S"))
    return re.sub(r"[^a-z]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())
def skel(s, src="xlit"):
    s = ascii_fold(s)
    out = []
    for a, b in [("sh", "S"), ("ts", "S"), ("tz", "S"), ("ch", "H"), ("kh", "H"), ("ph", "P"), ("th", "T"), ("x", "KS")]:
        s = s.replace(a, b)
    for c in s:
        c = {"s": "S", "c": "S", "h": "H", "k": "K", "q": "K", "f": "P", "p": "P", "t": "T", "b": "B", "v": "" if src == "xlit" else "B",
             "g": "G", "d": "D", "l": "L", "m": "M", "n": "N", "r": "R", "z": "Z"}.get(c, c if c.isupper() else ".")
        if c and (not out or out[-1] != c):  # "." (vowel, w/y/j) separates, so only directly doubled letters (bb) collapse
            out.append(c)
    return "".join(out).replace(".", "")
def vowel_form(s):
    return re.sub(r"[wyj]", "", ascii_fold(s))
HEB_SK = dict(zip("בגדהזחטכלמנסעפצקרשת", "BGDHZHTKLMNS PSKRST".replace(" ", "_")))
def heb_skel(form):
    return "".join(c for c in (HEB_SK.get(ch, "") for ch in form.translate(FINALS)) if c != "_")  # unpointed script: no doubling to collapse
NS_L = "{http://openscriptures.github.com/morphhb/namespace}"
heb_words, translit = {}, defaultdict(Counter)
for e in ET.parse("/tmp/morphhb/HebrewStrong.xml").getroot().iter(NS_L + "entry"):
    w, hid = e.find(NS_L + "w"), e.get("id")
    if w is None or not hid:
        continue
    meaning, usage = e.find(NS_L + "meaning"), e.findtext(NS_L + "usage") or ""
    defs = list(dict.fromkeys(d.text.strip() for d in meaning.iter(NS_L + "def") if d.text)) if meaning is not None else []
    xlit, pron = w.get("xlit") or "", w.get("pron") or ""
    heb_words[hid] = {"w": w.text, "x": xlit, "p": pron, "g": ", ".join(defs[:3]) or usage.strip()[:60], "pos": w.get("pos"), "k": vowel_form(xlit)}
    for key in {skel(xlit), skel(pron.replace("kh", "ch"))} - {""}:
        translit[key][hid] += 1000  # lexical forms outrank inflected surface forms
for f, cnt in form_strongs.items():
    for h, c in cnt.items():
        translit[heb_skel(f)][h] += c
# common modern spellings that Strong's xlit/pron don't produce
ALIASES = {"H3068": ["yahweh", "yhwh"], "H1984": ["hallelu", "hallel"], "H3050": ["yah"], "H543": ["amen"], "H4899": ["mashiach", "messiah"]}
for hid, names in ALIASES.items():
    if hid in heb_words:
        heb_words[hid]["a"] = [vowel_form(n) for n in names]
        for n in names:
            translit[skel(n, "query")][hid] += 1000
GR = dict(zip("αβγδεζηθικλμνξοπρσςτυφχψω", ["a","b","g","d","e","z","e","th","i","k","l","m","n","x","o","p","r","s","s","t","u","ph","ch","ps","o"]))
def greek_xlit(t):
    t, out = unicodedata.normalize("NFD", t.lower()), ""
    rough = "\u0314" in t[:3]
    t = "".join(c for c in t if not unicodedata.combining(c))
    for i, c in enumerate(t):
        out += "n" if c == "γ" and t[i+1:i+2] in ("γ", "κ", "χ", "ξ") else GR.get(c, "")
    return ("h" if rough else "") + out
gr_lemma_strong = defaultdict(Counter)
for vid, words in grk.items():
    for w in words:
        m = re.match(r"G(\d{4})", w.get("strong") or "")
        if m and w.get("lemma"):
            gr_lemma_strong["G" + str(int(m.group(1)))][w["lemma"]] += 1
greek_words = {}
for gid, lc in gr_lemma_strong.items():
    lem = lc.most_common(1)[0][0]
    x = greek_xlit(lem)
    greek_words[gid] = {"w": lem, "x": x, "k": vowel_form(x)}
    translit[skel(x.replace("ch", "kh").replace("kh", "k"))][gid] += 1000

def dump(name, obj):
    p = os.path.join(OUT, name)
    with gzip.open(p, "wt", encoding="utf-8") as g:
        json.dump(obj, g, separators=(",", ":"))
    print(name, round(os.path.getsize(p)/1e6, 2), "MB,", len(obj), "keys")

dump("lemma_index.json.gz", {k: sorted(v) for k, v in sorted(lemma_idx.items())})
dump("strongs_index.json.gz", {k: sorted(v) for k, v in sorted(strongs_idx.items())})
dump("morph_index.json.gz", {k: sorted(v) for k, v in sorted(morph_idx.items())})
dump("prefix_trie.json.gz", {k: sorted(v) for k, v in sorted(prefix.items())})
dump("surface.json.gz", surface)
dump("verse_surface.json.gz", verse_surface)
dump("heb_surface_index.json.gz", {k: sorted(v) for k, v in sorted(heb_surface.items())})
dump("heb_form_strongs.json.gz", {k: [h for h, _ in c.most_common()] for k, c in sorted(form_strongs.items())})
dump("heb_lemma_words.json.gz", heb_words)
dump("greek_words.json.gz", greek_words)
dump("translit_index.json.gz", {k: [i for i, _ in c.most_common()] for k, c in sorted(translit.items())})
dump("heb_versemap.json.gz", heb_versemap)
cr = "data/crossrefs.json.gz"
print("crossrefs:", round(os.path.getsize(cr)/1e3, 1), "KB") if os.path.exists(cr) else print("crossrefs.json.gz missing")
