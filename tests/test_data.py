"""Stdlib smoke tests for the generated data. Run from the repo root:  python3 -m unittest discover -s tests -v"""
import gzip, itertools, json, math, os, re, unicodedata, unittest

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
REF = re.compile(r"^[1-3]?[A-Z][a-z]+\.\d+\.\d+$")
NT = set("Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev".split())
_cache = {}

def load(name):
    if name not in _cache:
        with gzip.open(os.path.join(DATA, name + ".json.gz"), "rt", encoding="utf-8") as f:
            _cache[name] = json.load(f)
    return _cache[name]

# --- transliteration query logic, mirrors skelVariants()/translitSearch() in index.html ---
def fold(s):
    s = unicodedata.normalize("NFKD", s.replace("ç", "s"))
    return re.sub("[^a-z]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())

SK = dict(s="S", h="H", k="K", q="K", f="P", p="P", t="T", b="B", g="G", d="D", l="L", m="M", n="N", r="R", z="Z")

def variants(q):
    s = fold(q)
    for a, b in [("sh", "S"), ("ts", "S"), ("tz", "S"), ("ph", "P"), ("th", "T"), ("x", "KS"), ("ch", "1"), ("kh", "1")]:
        s = s.replace(a, b)
    opts = [["H", "K"] if c == "1" else ["B", "."] if c == "v" else ["S", "K"] if c == "c" else [SK.get(c, c if c.isupper() else ".")] for c in s]
    out = set()
    for combo in itertools.product(*opts):
        acc = ""
        for c in combo:
            if not acc.endswith(c):
                acc += c
        out.add(acc.replace(".", ""))
    return out - {""}

def lev(a, b):
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (ca != cb))
    return d[-1]

def translit_top(q):
    tr, st, hw, gw = load("translit_index"), load("strongs_index"), load("heb_lemma_words"), load("greek_words")
    qv, score = re.sub("[wyj]", "", fold(q)), {}
    for v in variants(q):
        for i in tr.get(v, []):
            e = hw.get(i) or gw.get(i) or {}
            d = min([lev(qv, e.get("k", ""))] + [lev(qv, a) for a in e.get("a", [])])
            score[i] = min(score.get(i, 99), d - 0.7 * math.log10(len(st.get(i, [])) + 1))
    return sorted(score, key=score.get)

class CrossrefTests(unittest.TestCase):
    def test_symmetric_no_self_loops(self):
        adj = load("crossrefs")
        self.assertGreater(len(adj), 30000)
        for a, ns in adj.items():
            self.assertNotIn(a, ns)
            for b in ns:
                self.assertIn(a, adj[b], f"{a}->{b} not mirrored")

    def test_bfs_john_3_16(self):
        adj = load("crossrefs")
        seen, frontier = {"John.3.16"}, ["John.3.16"]
        for _ in range(2):
            frontier = [n for v in frontier for n in adj[v] if not (n in seen or seen.add(n))]
        self.assertEqual(len(adj["John.3.16"]) + 1, 108)
        self.assertEqual(len(seen), 3979)

class IndexShapeTests(unittest.TestCase):
    def test_verse_list_indexes(self):
        for name in ("lemma_index", "strongs_index", "morph_index", "heb_surface_index"):
            idx = load(name)
            self.assertGreater(len(idx), 1000, name)
            k, v = next(iter(idx.items()))
            self.assertIsInstance(v, list, name)
            self.assertTrue(all(REF.match(r) for r in v), name)

    def test_strongs_keys(self):
        st = load("strongs_index")
        self.assertTrue(all(re.match(r"^[HG][1-9]\d*$", k) for k in st))
        self.assertIn("Gen.1.1", st["H7225"])
        self.assertIn("John.13.35", st["G26"])

    def test_prefix_and_surface(self):
        self.assertIn("ἀγάπη", load("prefix_trie")["ἀγάπ"])
        first = load("verse_surface")["Gen.1.1"][0]
        self.assertEqual(re.sub(r"[^\u05D0-\u05EA]", "", first), "בראשית")
        self.assertEqual(load("heb_surface_index")["בראשית"][0], "Gen.1.1")
        self.assertEqual(load("heb_form_strongs")["בראשית"][0], "H7225")

    def test_lexicons(self):
        hw, gw = load("heb_lemma_words"), load("greek_words")
        self.assertEqual(hw["H1697"]["x"], "dâbâr")
        self.assertTrue({"w", "x", "p", "g", "k"} <= set(hw["H7965"]))
        self.assertEqual(gw["G3056"]["w"], "λόγος")

class VersificationTests(unittest.TestCase):
    def test_versemap(self):
        vm, vs = load("heb_versemap"), load("verse_surface")
        self.assertEqual(vm["Mal.4.1"], ["Mal.3.19"])
        self.assertTrue(vs["Mal.4.1"])
        self.assertNotIn("Mal.3.19", vs)
        self.assertIn("Ps.51.3", vm["Ps.51.1"])  # psalm title verses merge into English v.1

    def test_index_refs_match_graph(self):
        adj, vs = load("crossrefs"), load("verse_surface")
        missing = [r for r in vs if r not in adj]
        # remaining gaps are verses OpenBible never cross-references (incl. 4 NT verses UGNT includes), not numbering problems
        self.assertLess(len(missing), 70)
        for r in ("Matt.17.21", "Mark.11.26", "Rom.16.24", "Rev.12.18"):
            self.assertIn(r, missing)
        self.assertLessEqual(len([k for k in adj if k not in vs]), 2)

class TransliterationTests(unittest.TestCase):
    def test_spot_checks(self):
        expect = {"dabar": "H1697", "davar": "H1697", "shalom": "H7965", "elohim": "H430", "ruach": "H7307",
                  "chesed": "H2617", "hesed": "H2617", "bereshit": "H7225", "yahweh": "H3068",
                  "logos": "G3056", "agape": "G26", "pistis": "G4102"}
        for q, h in expect.items():
            self.assertEqual(translit_top(q)[0], h, q)
        self.assertIn("H1696", translit_top("dabar")[:2])

class SyriacTests(unittest.TestCase):
    def test_peshitta(self):
        text, idx, adj = load("syr_verse_text"), load("syr_surface_index"), load("crossrefs")
        self.assertGreater(len(text), 7900)
        self.assertIn("ܐܒܘܢ", text["Matt.6.9"].split())
        self.assertIn("Matt.6.9", idx["ܐܒܘܢ"])
        self.assertTrue(text["Mark.9.50"])  # split out of Mark.9.49 by the build
        self.assertTrue(all(re.fullmatch(r"[\u0710-\u072F\u074D-\u074F]+", k) for k in idx))
        extra = sorted(set(text) - set(adj))
        self.assertEqual(extra, ["Mark.11.26", "Matt.17.21", "Rom.16.24"])  # OpenBible never references these
        books = {k.split(".")[0] for k in text}
        self.assertEqual(len(books), 27)
        self.assertTrue(books <= NT)

class VulgateTests(unittest.TestCase):
    def test_clementine_on_kjv_numbers(self):
        vul, kjv = load("vulgate"), load("kjv")
        self.assertEqual(len(vul), 31092)
        self.assertIn("In principio creavit", vul["Gen.1.1"])
        self.assertIn("dilexit", vul["John.3.16"])
        self.assertIn("Dominus regit me", vul["Ps.23.1"])
        self.assertIn("Verbum", vul["John.1.1"])
        self.assertIn("orationem", vul["Matt.17.21"])
        missing = sorted(set(kjv) - set(vul))
        self.assertEqual(missing, [
            "1Chr.11.47", "1Chr.20.8", "Ezek.2.10", "Isa.45.25", "Job.42.17",
            "Judg.21.25", "Lev.26.46", "Num.11.35", "Ps.16.11", "Ps.44.22"])

class EnglishAndCentralityTests(unittest.TestCase):
    def test_kjv(self):
        kjv, adj = load("kjv"), load("crossrefs")
        self.assertEqual(len(kjv), 31102)
        self.assertTrue(kjv["Gen.1.1"].startswith("In the beginning God created"))
        self.assertIn("God so loved the world", kjv["John.3.16"])
        self.assertEqual(sorted(set(adj) - set(kjv)), ["3John.1.15"])  # KJV ends 3 John at v.14
        self.assertGreater(sum("beginning" in re.findall(r"[a-z]+", t.lower()) for t in kjv.values()), 100)

    def test_centrality(self):
        c, adj = load("centrality"), load("crossrefs")
        self.assertEqual(c["fields"], ["degree", "betweenness", "closeness", "combined", "rank", "community"])
        self.assertEqual(c["n"], len(c["verses"]))
        self.assertEqual(len(c["top"]), 50)
        self.assertEqual(c["top"][0], "Matt.28.20")
        self.assertEqual([c["verses"][r][4] for r in c["top"]], list(range(1, 51)))
        self.assertEqual(sorted(c["labels"], key=int), [str(i) for i in range(1, 11)])
        self.assertTrue(set(c["verses"]) <= set(adj))
        self.assertEqual(c["verses"]["1Pet.2.9"][0], 152)

    def test_syr_greek_links(self):
        links = load("syr_greek_links")
        self.assertEqual(links["ܡܫܝܚܐ"][0][0], "G5547")
        self.assertTrue(all(len(v) <= 3 and all(d >= 0.5 for _, d in v) for v in links.values()))

class BundleTests(unittest.TestCase):
    def test_bundles_match_gz(self):
        import base64, glob
        gz = sorted(glob.glob(os.path.join(DATA, "*.json.gz")))
        self.assertEqual(len(gz), len(glob.glob(os.path.join(DATA, "js", "*.js"))))
        for path in gz:
            name = os.path.basename(path)[:-8]
            js = open(os.path.join(DATA, "js", name + ".js"), encoding="ascii").read()
            m = re.fullmatch(r"window\.__BI_DATA=window\.__BI_DATA\|\|\{\};__BI_DATA\['([a-z_]+)'\]='([A-Za-z0-9+/=]+)';\n", js)
            self.assertTrue(m, name)
            self.assertEqual(m.group(1), name)
            self.assertEqual(base64.b64decode(m.group(2)), open(path, "rb").read(), name)

if __name__ == "__main__":
    unittest.main()
