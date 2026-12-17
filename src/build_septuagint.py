#!/usr/bin/env python3
"""Public-domain Septuagint Greek and Brenton's English, one gzipped JSON per book.

Greek: Henry Barclay Swete, The Old Testament in Greek (Cambridge, 1887–1894;
reprinted 1909), public domain. The verse strings are the KJV-aligned
`greek_lxx` field from https://github.com/brain-fuel/bible (CC0 for this text).
Where that project moved a verse onto a King James number, it followed STEPBible
TVTMS (CC BY 4.0, Tyndale House, Cambridge).

English: Sir Lancelot C. L. Brenton, The Septuagint Version of the Old Testament
according to the Vatican Text, translated into English (London, 1844; the eBible
eng-Brenton text, introduction dated 1851), public domain, from
https://ebible.org/Scriptures/eng-Brenton_usfm.zip
Brenton follows Septuagint verse numbers. In the Psalms those differ from the
King James, so both files are moved onto King James psalm numbers (Psalm 23 is
the shepherd psalm). Other books keep the source's own chapter and verse, which
is how the lines sit beside the English when the editions divide a passage
differently.

Output: data/lxx/<Book>.json.gz and data/brenton/<Book>.json.gz
mapping "chapter.verse" -> text. Loaded by the page when that book is opened.

Run from the repo root:
  python3 src/build_septuagint.py [path/to/bible-main.tar.gz] [path/to/brenton.zip]
"""
import gzip, io, json, os, re, sys, tarfile, urllib.request, zipfile

LXX_URL = "https://codeload.github.com/brain-fuel/bible/tar.gz/refs/heads/main"
BRENTON_URL = "https://ebible.org/Scriptures/eng-Brenton_usfm.zip"
CODE = {
    "GEN": "Gen", "EXO": "Exod", "LEV": "Lev", "NUM": "Num", "DEU": "Deut", "JOS": "Josh", "JDG": "Judg",
    "RUT": "Ruth", "1SA": "1Sam", "2SA": "2Sam", "1KI": "1Kgs", "2KI": "2Kgs", "1CH": "1Chr", "2CH": "2Chr",
    "EZR": "Ezra", "NEH": "Neh", "EST": "Esth", "JOB": "Job", "PSA": "Ps", "PRO": "Prov", "ECC": "Eccl",
    "SNG": "Song", "SOS": "Song", "ISA": "Isa", "JER": "Jer", "LAM": "Lam", "EZK": "Ezek", "EZE": "Ezek",
    "DAG": "Dan", "DAN": "Dan", "HOS": "Hos", "JOL": "Joel", "JOE": "Joel", "AMO": "Amos", "OBA": "Obad",
    "JON": "Jonah", "MIC": "Mic", "NAM": "Nah", "NAH": "Nah",
    "HAB": "Hab", "ZEP": "Zeph", "HAG": "Hag", "ZEC": "Zech", "MAL": "Mal",
}

def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 1000: return dest
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    print("downloading", url)
    urllib.request.urlretrieve(url, dest)
    return dest

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def write_book(folder, book, verses):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, book + ".json.gz")
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(verses, f, ensure_ascii=False, separators=(",", ":"))
    return os.path.getsize(path)

def mt_key(src):
    m = re.fullmatch(r"(\d+):(\d+)", (src or "").strip())
    return f"{int(m.group(1))}.{int(m.group(2))}" if m else None

def add_verse(dest, key, text):
    dest[key] = (dest[key] + " " + text) if key in dest else text

def build_lxx(archive):
    counts = {}
    psalm_map = {}
    with tarfile.open(archive, "r:gz") as tar:
        books = {}
        for member in tar.getmembers():
            parts = member.name.split("/")
            if len(parts) == 5 and parts[1] == "bible" and parts[2] == "lxx" and parts[4].endswith(".json"):
                code = parts[3]
                osis = CODE.get(code)
                if not osis: continue
                chapter = json.load(io.TextIOWrapper(tar.extractfile(member), encoding="utf-8"))
                dest = books.setdefault(osis, {})
                ch = chapter["chapter"]
                for verse in chapter.get("verses", []):
                    text = clean(verse.get("greek_lxx") or "")
                    if not text: continue
                    file_key = f"{ch}.{verse['verse']}"
                    src = ((verse.get("refs") or {}).get("mt") or {}).get("src")
                    key = file_key
                    if osis == "Ps":
                        mapped = mt_key(src)
                        if mapped:
                            psalm_map[file_key] = mapped
                            key = mapped
                    add_verse(dest, key, text)
        for book, verses in books.items():
            counts[book] = (len(verses), write_book("data/lxx", book, verses))
    return counts, psalm_map

def strip_usfm(text):
    text = re.sub(r"\\f .*?\\f\*", " ", text, flags=re.S)
    text = re.sub(r"\\x .*?\\x\*", " ", text, flags=re.S)
    text = re.sub(r"\\add\s*\*?", "", text)
    text = re.sub(r"\\sc\s*\*?", "", text)
    text = re.sub(r"\\[a-z0-9]+\*?", " ", text)
    text = text.replace("*", " ")
    return clean(text)

def build_brenton(path, psalm_map):
    counts = {}
    books = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            m = re.search(r"-([A-Z0-9]+)eng-Brenton\.usfm$", name)
            if not m: continue
            osis = CODE.get(m.group(1))
            if not osis: continue
            raw = z.read(name).decode("utf-8")
            dest = {}
            chapter = None
            verse = None
            buf = []
            def flush():
                if chapter and verse and buf:
                    text = strip_usfm(" ".join(buf))
                    if text: add_verse(dest, f"{chapter}.{verse}", text)
            for line in raw.splitlines():
                cm = re.match(r"\\c\s+(\d+)", line)
                if cm:
                    flush(); chapter = int(cm.group(1)); verse = None; buf = []; continue
                vm = re.match(r"\\v\s+(\d+)\s*(.*)", line)
                if vm and chapter:
                    flush(); verse = int(vm.group(1)); buf = [vm.group(2)]; continue
                if verse and line.strip() and not line.startswith("\\id") and not line.startswith("\\h"):
                    buf.append(line)
            flush()
            if osis == "Ps" and psalm_map:
                moved = {}
                for key in sorted(dest, key=lambda k: tuple(int(x) for x in k.split("."))):
                    add_verse(moved, psalm_map.get(key, key), dest[key])
                dest = moved
            books[osis] = dest
    for book, verses in books.items():
        counts[book] = (len(verses), write_book("data/brenton", book, verses))
    return counts

def main():
    lxx_src = sys.argv[1] if len(sys.argv) > 1 else fetch(LXX_URL, "/tmp/lattice-lxx/bible-main.tar.gz")
    br_src = sys.argv[2] if len(sys.argv) > 2 else fetch(BRENTON_URL, "/tmp/lattice-lxx/brenton.zip")
    lxx, psalm_map = build_lxx(lxx_src)
    br = build_brenton(br_src, psalm_map)
    print("LXX books", len(lxx), "verses", sum(n for n, _ in lxx.values()), "bytes", sum(b for _, b in lxx.values()))
    print("Brenton books", len(br), "verses", sum(n for n, _ in br.values()), "bytes", sum(b for _, b in br.values()))
    gen = json.load(gzip.open("data/lxx/Gen.json.gz", "rt", encoding="utf-8"))
    bgen = json.load(gzip.open("data/brenton/Gen.json.gz", "rt", encoding="utf-8"))
    assert "ἐποίησεν" in gen["1.1"] or "εποιησεν" in gen["1.1"].lower()
    assert bgen["1.1"].startswith("In the beginning God made")
    ps = json.load(gzip.open("data/lxx/Ps.json.gz", "rt", encoding="utf-8"))
    bps = json.load(gzip.open("data/brenton/Ps.json.gz", "rt", encoding="utf-8"))
    assert "ποιμαίνει" in ps["23.1"]
    assert "tends me as a shepherd" in bps["23.1"]
    assert "green grass" in bps["23.2"]
    print("Gen.1.1 LXX", gen["1.1"][:80])
    print("Gen.1.1 Brenton", bgen["1.1"][:80])
    print("Ps.23.1 Brenton", bps["23.1"][:80])

if __name__ == "__main__":
    main()
