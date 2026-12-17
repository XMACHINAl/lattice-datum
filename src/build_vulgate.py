#!/usr/bin/env python3
"""Clementine Vulgate -> data/vulgate.json.gz (verse id -> Latin), aligned to the KJV verse ids.

The text is the public-domain Clementine Vulgate. Chapter files come from
https://github.com/brain-fuel/bible (bible/ot and bible/nt), which places that text on
King James verse numbers. Where the Vulgate numbering differs, that project follows
STEPBible's TVTMS mapping (CC BY 4.0, Tyndale House, Cambridge).

Run from the project root:
  python3 src/build_vulgate.py [path/to/bible-main]
With no path, the script downloads the brain-fuel/bible main archive into the system temp folder.
"""
import base64, gzip, io, json, os, sys, tarfile, urllib.request

URL = "https://codeload.github.com/brain-fuel/bible/tar.gz/refs/heads/main"
CODE = {
    "GEN": "Gen", "EXO": "Exod", "LEV": "Lev", "NUM": "Num", "DEU": "Deut", "JOS": "Josh", "JDG": "Judg", "RUT": "Ruth",
    "1SA": "1Sam", "2SA": "2Sam", "1KI": "1Kgs", "2KI": "2Kgs", "1CH": "1Chr", "2CH": "2Chr", "EZR": "Ezra", "NEH": "Neh",
    "EST": "Esth", "JOB": "Job", "PSA": "Ps", "PRO": "Prov", "ECC": "Eccl", "SOS": "Song", "ISA": "Isa", "JER": "Jer",
    "LAM": "Lam", "EZE": "Ezek", "DAN": "Dan", "HOS": "Hos", "JOE": "Joel", "AMO": "Amos", "OBA": "Obad", "JON": "Jonah",
    "MIC": "Mic", "NAH": "Nah", "HAB": "Hab", "ZEP": "Zeph", "HAG": "Hag", "ZEC": "Zech", "MAL": "Mal",
    "MAT": "Matt", "MAR": "Mark", "LUK": "Luke", "JOH": "John", "ACT": "Acts", "ROM": "Rom", "1CO": "1Cor", "2CO": "2Cor",
    "GAL": "Gal", "EPH": "Eph", "PHP": "Phil", "COL": "Col", "1TH": "1Thess", "2TH": "2Thess", "1TI": "1Tim", "2TI": "2Tim",
    "TIT": "Titus", "PHM": "Phlm", "HEB": "Heb", "JAM": "Jas", "1PE": "1Pet", "2PE": "2Pet", "1JO": "1John", "2JO": "2John",
    "3JO": "3John", "JDE": "Jude", "REV": "Rev",
}

def archive_root():
    if len(sys.argv) > 1:
        return sys.argv[1]
    cache = "/tmp/lattice-vulgate/bible-main.tar.gz"
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    if not os.path.exists(cache):
        print("downloading", URL)
        urllib.request.urlretrieve(URL, cache)
    return cache

def chapter_jsons(root):
    if os.path.isdir(root):
        for testament in ("ot", "nt"):
            base = os.path.join(root, "bible", testament)
            if not os.path.isdir(base):
                base = os.path.join(root, testament)
            for code in sorted(os.listdir(base)):
                folder = os.path.join(base, code)
                if not os.path.isdir(folder):
                    continue
                for name in sorted(os.listdir(folder)):
                    if name.endswith(".json"):
                        yield code, json.load(open(os.path.join(folder, name), encoding="utf-8"))
        return
    with tarfile.open(root, "r:gz") as tar:
        for member in tar.getmembers():
            parts = member.name.split("/")
            if len(parts) == 5 and parts[1] == "bible" and parts[2] in ("ot", "nt") and parts[4].endswith(".json"):
                yield parts[3], json.load(io.TextIOWrapper(tar.extractfile(member), encoding="utf-8"))

def clean(text):
    return " ".join(text.replace("\u00a0", " ").split())

def main():
    out, absent = {}, []
    for code, chapter in chapter_jsons(archive_root()):
        osis = CODE.get(code)
        if not osis:
            continue
        for verse in chapter["verses"]:
            ref = f"{osis}.{chapter['chapter']}.{verse['verse']}"
            text = clean(verse.get("latin_vulgate") or "")
            flagged = (verse.get("refs") or {}).get("latin_vulgate", {}).get("absent")
            if text and not flagged:
                out[ref] = text
            elif flagged or not text:
                absent.append(ref)
    kjv = json.load(gzip.open("data/kjv.json.gz", "rt", encoding="utf-8"))
    missing = sorted(set(kjv) - set(out))
    print(f"verses: {len(out)}  KJV verses without Latin: {len(missing)}")
    if missing[:12]:
        print(" ", ", ".join(missing[:12]), "..." if len(missing) > 12 else "")
    for spot, needle in (("Gen.1.1", "In principio"), ("John.3.16", "dilexit"), ("Ps.23.1", "Dominus")):
        assert needle in out[spot], (spot, out.get(spot))
        print(spot, out[spot][:90])
    with gzip.open("data/vulgate.json.gz", "wt", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    raw = open("data/vulgate.json.gz", "rb").read()
    b64 = base64.b64encode(raw).decode("ascii")
    os.makedirs("data/js", exist_ok=True)
    with open("data/js/vulgate.js", "w", encoding="ascii") as f:
        f.write(f"window.__BI_DATA=window.__BI_DATA||{{}};__BI_DATA['vulgate']='{b64}';\n")
    print(f"vulgate.json.gz {len(raw) / 1e6:.2f} MB  bundle {os.path.getsize('data/js/vulgate.js') / 1e6:.2f} MB")
    print(f"absent flags: {len(absent)}")

if __name__ == "__main__":
    main()
