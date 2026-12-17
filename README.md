# Lattice Datum

Lattice Datum is a private, offline study tool for the Hebrew Bible, the Greek New Testament, the Septuagint,
Brenton's English Septuagint, the Clementine Latin Vulgate, the Syriac Peshitta New Testament and the King James Version.
Search from one box, hear any verse line read
aloud, then explore the cross-references around any verse as an interactive graph, with range-free centrality ranks
and thematic communities.

## Live site

The app is published at [https://xmachinal.github.io/lattice-datum/](https://xmachinal.github.io/lattice-datum/).

It also runs offline by downloading the repo and double-clicking `index.html`.

## Open it

**Double-click `index.html`.** That's it: no server and no install. Keep the `data/` folder next to `index.html`.
The study tools work with no internet connection. The only optional request is the anonymous usage counter below,
and opening the file from disk does not send it.

* Opened from disk (`file://`), the page loads its data from the script bundles in `data/js/`, because browsers
  block `fetch()` on local files.
* Served over http(s) (for example `python3 -m http.server 8000` in this folder), it fetches the `data/*.json.gz`
  files instead and falls back to the bundles if a fetch fails.

The texts, indexes and graph load from this folder, and nothing is loaded from a CDN. Served over http(s), the page
also sends anonymous usage counts (see [Usage stats](#usage-stats)). That request is not awaited: if it has not
finished in about a second, the page drops it and carries on.

### Browser support

The data is gzip-compressed and unpacked in the browser with `DecompressionStream`:

| Browser | Minimum version |
|---|---|
| Chrome / Edge | 80+ |
| Firefox | 113+ |
| Safari | 16.4+ |

On first open the page reads about 20 MB of bundles. The first graph appears in about 1 second, and full search is
ready in about 3 seconds. JS memory use is about 200 MB, plus about 170 MB more if you load the optional
word→lemma data.

### Syriac font

Syriac text needs a Syriac font. **Windows** includes Estrangelo Edessa. On **macOS or Linux**, install
**Noto Sans Syriac** (free, SIL Open Font License) from Google Fonts or your system's Noto font package, then reload.
Without one, Syriac letters appear as empty boxes. Search still works, and the page shows a notice when it detects
that no Syriac font is available.

Font stacks used (the first installed font wins):

* Hebrew: SBL Hebrew, Ezra SIL, Noto Serif Hebrew, Noto Sans Hebrew, Taamey Frank CLM, Cardo, Times New Roman
* Greek: SBL Greek, Gentium Plus, Gentium Book Plus, Noto Serif, Cardo, Times New Roman
* Syriac: Noto Sans Syriac (Western/Eastern), Estrangelo Edessa, Serto Jerusalem, East Syriac Adiabene

## Using it

**Search** (left panel). Pick a tab, then type:

| Tab | What you can type |
|---|---|
| All | Anything below. English matches come first unless the word is a close Hebrew/Greek transliteration (`shalom`). Latin matches are listed with them. |
| Hebrew | Hebrew letters with or without points (`דבר`, `בְּרֵאשִׁית`), a transliteration (`dabar`, `shalom`, `chesed`), `H7225`, morphhb lemmas, morph codes (`HNcmsa`) |
| Greek | Greek with or without accents (`λογος`), a transliteration (`logos`, `agape`), `G26`, lemmas, morph codes |
| Latin | Clementine Vulgate words (`verbum`, `principium`, `lux`). `æ` and `œ` match `ae` and `oe`. Several words find verses with all of them. |
| Syriac | Syriac letters (`ܐܒܘܢ`). Results show **likely Greek** equivalents, e.g. `ܡܫܝܚܐ` → `G5547 χριστός (0.77)`. These are statistical hints (see below). |
| English | KJV words (`beginning`). Several words find verses with all of them; the exact phrase (“living water”) is listed first. |

A verse reference (`John 3:16`, `1 Cor 13:4`, `Gen.1.1`) jumps straight to that verse. The **Index** menu narrows
Hebrew/Greek searches to lemma, Strong's, morph code, verse words or Hebrew word/transliteration. **+ word→lemma
data** loads the optional 7 MB `surface` file, which adds word → lemma rows.

Every result shows the **KJV English** first, then the **Hebrew or Greek**, then for an Old Testament verse the
**Septuagint** and **Brenton**, then the **Latin Vulgate**, then the **Syriac** where there is one, plus the verse's
centrality rank (`#463`). Click a result to show its cross-references. The list under the verse shows each OpenBible
suggestion with its vote count.
Click or tap a verse line, in any of the five languages, to hear that line. **Stop**, next to Share this verse, ends
the reading. The page uses the browser's speech voices and picks the closest voice for English, Greek, Latin, Hebrew
or Syriac. If the device has no voice for that language, it says so and does not read the line in the wrong language.
A Latin line may use a nearby Romance voice (Italian, Spanish, Portuguese, Romanian, French or Catalan) when no Latin
voice is installed.

**Graph** (right panel):

* The focus panel shows the full verse in every available language, its range-free centrality rank, degree and
  community.
* **Depth** 1-4 hops (capped at the nearest 300 verses). **Back** returns to the previous verse.
* **Colour** by hops or by **community**, with a legend of the 10 largest communities.
* **Size** by cross-refs, **centrality** (rank) or **range-free degree**.
* Hover a node to see its texts, rank and community. Click it to make it the focus.

**Top verses** lists the 50 most central verses (range-free), and **Recent** lists the verses you've opened. Click
any of them to focus it.

**Read** (header) opens a book, then a chapter, as continuous text. `?read=John.3` opens that chapter. **Single**, **Side by side**, and **Interlinear** change the layout. Old Testament chapters can show Hebrew, the Septuagint, and Brenton; those files load one book at a time when the page is served over http. **Plan** marks chapters read on this device. **Most linked** ranks verses by the sum of OpenBible votes and also shows how many verses are linked. A note under a verse is stored in this browser.

**Export notes** and **Import notes** move those notes between devices as a JSON file (`{"app":"lattice-datum","notes":{"John.3.16":"…"}}`). Import merges the file into the notes already on this device. There is no account on this static copy: nothing is uploaded.

**Keyboard:** `/` focuses the search box, `Esc` clears it, and `Alt+←` goes back. On a phone those hints are hidden. The search box stays on screen, **Clear** empties it, and the verse text below is shown in full (the page scrolls; the graph follows).

Read-aloud speaks with a matching voice when the device has one. Otherwise Hebrew and Greek are transliterated and read in English, Latin uses Italian, then Spanish, then English, and Syriac is romanized and read in English or Italian. The page says which fallback it used.

**Share this verse.** The control above the verse text copies a link to that verse, or opens the system share sheet
when the browser offers one. A copied link looks like
`https://xmachinal.github.io/lattice-datum/?verse=John.3.16#ref=John.3.16`. Opening it loads that verse and
highlights it, including the first load. `#John.3.16` and `#ref=John.3.16` open the same verse. The confirmation
"Link copied" shows when the link was copied instead of shared.

**Links:** the address bar keeps the verse, depth, tab and search (`index.html#ref=John.3.16&depth=2&tab=en&q=love`),
so you can bookmark a view.

**Theme:** light or dark, following your system setting.

**About & sources** (top right) has the full attribution.

## Usage stats

Page visits, searches, cross-reference graph opens, and read-aloud taps are counted on [Abacus](https://abacus.jasoncameron.dev/), a
free public counter. There is no account, no API key, and no cookie. The request sends no personal data and no
referrer.

A weekly report can read each count with a plain HTTP GET. The body is JSON, `{"value": 123}`, and a GET does not
increment the counter. Do not reuse a cached response; add any query string (it is ignored) if a client would
otherwise keep an old body.

- Visits: <https://abacus.jasoncameron.dev/get/xmachinal.github.io/lattice-datum-visits>
- Searches: <https://abacus.jasoncameron.dev/get/xmachinal.github.io/lattice-datum-searches>
- Cross-reference graph opens: <https://abacus.jasoncameron.dev/get/xmachinal.github.io/lattice-datum-graph-opens>
- Read-aloud taps: <https://abacus.jasoncameron.dev/get/xmachinal.github.io/lattice-datum-voice-taps>
- Chapter reads: <https://abacus.jasoncameron.dev/get/xmachinal.github.io/lattice-datum-chapter-reads>

When a count has been read, the page shows the visit total in the footer.

## Folder layout

```
index.html                 the whole app (HTML + CSS + JS, no dependencies)
data/*.json.gz             gzipped JSON data (fetched when served over http)
data/js/*.js               the same bytes as base64 script bundles (used from file://)
src/                       build scripts (Python 3)
tests/test_data.py         data tests (python3 -m unittest)
docs/                      centrality reports, Peshitta scope note
DATA_LICENSES.md           licenses of the data
LICENSE                    MIT (code)
requirements.txt           Python packages for the build scripts
```

### Data files

| File | Contents | Keys |
|---|---|---|
| `crossrefs` | verse → `[neighbor, votes]` (OpenBible, votes ≥ 1, ranges expanded) | 31,043 |
| `lxx/<Book>` | verse → Swete Septuagint Greek, one book per file, loaded when that book is opened | 39 books |
| `brenton/<Book>` | verse → Brenton 1851 English, one book per file. No Nehemiah or canonical Esther | 37 books |
| `kjv` | verse → KJV English text | 31,102 |
| `vulgate` | verse → Clementine Vulgate Latin, on King James verse numbers | 31,092 |
| `verse_surface` | verse → Hebrew/Greek words (previews) | 31,102 |
| `lemma_index`, `strongs_index`, `morph_index` | lemma / Strong's / morph code → verses | 26,573 / 13,960 / 4,554 |
| `prefix_trie` | lemma prefix → lemmas (suggestions) | 55,561 |
| `heb_surface_index`, `heb_form_strongs` | Hebrew word form → verses / Strong's | 44,768 / 44,747 |
| `heb_lemma_words`, `greek_words` | Strong's → headword, transliteration, gloss | 8,674 / 5,320 |
| `translit_index` | consonant skeleton → Strong's | 14,480 |
| `heb_versemap` | English verse → Hebrew (WLC) numbering where it differs | 1,973 |
| `syr_verse_text`, `syr_surface_index` | Peshitta NT verse text / word form → verses | 7,957 / 16,447 |
| `syr_greek_links` | Syriac form → up to 3 likely Greek Strong's numbers (Dice ≥ 0.5) | 1,644 |
| `centrality` | verse → range-free degree, betweenness, closeness, combined score, rank, community; top-10 community labels; top 50 | 29,843 |
| `surface` (optional) | word id → word, lemma, morph | 444,775 |

## Data sources and licenses

| Data | Source | License |
|---|---|---|
| Hebrew text | Westminster Leningrad Codex via Open Scriptures Hebrew Bible (morphhb) | WLC public domain; OSHB lemmas/morphology CC BY 4.0 |
| Hebrew lexicon | Open Scriptures HebrewLexicon (`HebrewStrong.xml`) | CC BY 4.0 |
| Greek text | unfoldingWord Greek New Testament (UGNT), Door43 | CC BY-SA 4.0 |
| Syriac text | British and Foreign Bible Society 1905 Peshitta, CrossWire SWORD module `Peshitta` | Public domain |
| Latin text | Clementine Vulgate, via [brain-fuel/bible](https://github.com/brain-fuel/bible); differing verse numbers follow STEPBible TVTMS | Public domain text; versification map CC BY 4.0 |
| Septuagint | Henry Barclay Swete, *The Old Testament in Greek* (Cambridge, 1887–1894), the `greek_lxx` field in [brain-fuel/bible](https://github.com/brain-fuel/bible) | Public domain. Where that project records a Masoretic verse, the Psalms in this app are shown on King James numbers |
| Brenton | Sir Lancelot C. L. Brenton, 1844 (eBible.org `eng-Brenton`, introduction dated 1851), [eng-Brenton_usfm.zip](https://ebible.org/Scriptures/eng-Brenton_usfm.zip) | Public domain. "Published in 1851, and now in the Public Domain" (eBible) |
| English text | King James Version, `thiagobodruk/bible` `en_kjv.json` | Public domain |
| Cross-references | OpenBible.info | CC BY |

Details, attribution lines and which data file inherits which license: [DATA_LICENSES.md](DATA_LICENSES.md).

## Rebuilding the data

You don't need to rebuild anything to use the app. To regenerate `data/`, run these from this folder with Python 3.9+:

```bash
pip install -r requirements.txt

# 1. cross-references (OpenBible dump: FromVerse<TAB>ToVerse<TAB>Votes)
python3 src/build_crossrefs.py cross_references.txt data/crossrefs.json.gz 1   # last arg = min votes

# 2. Hebrew + Greek indexes (downloads morphhb, VerseMap.xml, HebrewStrong.xml and UGNT to the system temp folder)
python3 src/build_index.py

# 3. Syriac Peshitta NT (downloads CrossWire Peshitta.zip; refuses to run unless its .conf says Public Domain)
python3 src/build_peshitta.py

# 4. KJV English (downloads en_kjv.json, or pass a local copy)
python3 src/build_kjv.py [en_kjv.json]

# 4b. Clementine Vulgate (downloads brain-fuel/bible, or pass an extracted checkout)
python3 src/build_vulgate.py [path/to/bible-main]

# 4c. Septuagint Greek (Swete) and Brenton English, per book
python3 src/build_septuagint.py [bible-main.tar.gz] [eng-Brenton_usfm.zip]

# 5. Syriac -> Greek statistical links (needs steps 2 and 3)
python3 src/build_syr_links.py

# 6. centrality (needs the scores CSV from the centrality analysis; see below)
python3 src/build_centrality.py scores_range_free.csv

# 7. ALWAYS LAST: script bundles for opening from disk
python3 src/build_bundles.py
```

Notes:

* **Cross-references.** The OpenBible dump used here has 344,799 data rows. 3,314 rows with a negative vote are dropped,
  and every vote of 1 or more is kept (341,485 rows). Range targets expand to every verse in the span. Links are made
  undirected, and the higher vote is kept when both directions exist. Each verse maps to `[neighbor, votes]`, highest
  votes first. The result has 31,043 verses and 550,539 edges. The suggestion list shows that vote count. **Most linked**
  ranks by the sum of those votes.
* **Hebrew/Greek (`build_index.py`).** This is Stephen's script, patched:
  * It fetches per-book morphhb files and UGNT USFM.
  * Strong's numbers come from the lemma.
  * WLC verse numbers are mapped to English numbering with morphhb `VerseMap.xml`; `heb_versemap` keeps the Hebrew
    numbering for display ("Heb. Mal.3.19").
  * It adds the Hebrew word-form index, the lexicon and the transliteration index.
* **Transliteration.** Queries and the index are folded to a consonant skeleton: vowels and w/y/j are dropped, and
  sh/ts/tz → S, ch/kh/h → H, k/q → K, ph/f/p → P, th/t → T. Ambiguous spellings fan out. Matches are ranked by edit
  distance and frequency: `dabar` → H1697, `shalom` → H7965, `chesed` → H2617, `logos` → G3056.
* **Syriac (`build_peshitta.py`).** It reads the zText module with `pysword` and strips vowel points and punctuation
  from word forms. The text is consonantal, with no lemmas, so search matches word forms only. The module carries a
  verse number inline in Mark.9.49; the build splits Mark.9.50 back out.
* **Syriac → Greek (`build_syr_links.py`).** For each Syriac form in ≥ 3 verses, it takes the Dice coefficient of
  verse co-occurrence with each Greek Strong's number, `2·|both| / (|form| + |Strong's|)`, and keeps the top 3 with
  a score ≥ 0.5. This is co-occurrence, not word alignment: frequent words (`ܐܒܘܢ` "our Father") often get no link,
  and some links are near-synonyms.
* **Latin (`build_vulgate.py`).** It reads `latin_vulgate` from the brain-fuel/bible chapter files (Old Testament and
  New Testament only; the deuterocanon is not part of this app). The files already use King James verse numbers.
  Where the Clementine numbering differs, that alignment follows STEPBible TVTMS (CC BY 4.0). Ten King James verses
  have no verse of their own: 1Chr.11.47, 1Chr.20.8, Ezek.2.10, Isa.45.25, Job.42.17, Judg.21.25, Lev.26.46,
  Num.11.35, Ps.16.11 and Ps.44.22. The build also writes `data/js/vulgate.js`.
* **Centrality (`build_centrality.py`).** The input CSV comes from the analysis described in
  [docs/centrality_report_range_free.md](docs/centrality_report_range_free.md). It covers the OpenBible graph with
  range rows dropped (29,843 verses), with igraph betweenness and harmonic closeness, and networkx
  `louvain_communities(resolution=1.0, seed=42)`, which found 72 communities. Community labels for C1-C10 are read
  from section 5 of that report. The CSV itself isn't included; `data/centrality.json.gz` is the shipped result.

### Tests

```bash
python3 -m unittest discover -s tests -v
```

The tests check crossref symmetry and BFS counts, index shapes, versification (Mal.4.1 ← Heb. Mal.3.19),
transliteration spot checks, the Syriac files (Matt.6.9 contains ܐܒܘܢ), the KJV ids against the graph, the
centrality file (top 50, ranks 1-50, labels C1-C10), the Syriac → Greek links, and that every `data/js` bundle
decodes to exactly its `.json.gz`.

## Decision notes

* **Syriac source (2026-11-14).** A request for the CAL (Comprehensive Aramaic Lexicon) data was abandoned. The
  lemmatized ETCBC/syrnt text was deferred because its Sedra-derived tagging is licensed for non-commercial use only.
  The app instead uses the public-domain CrossWire 1905 Peshitta, which supports word-form search only. See
  [docs/peshitta_scope.md](docs/peshitta_scope.md).

## Known limitations

* **Syriac is NT-only and word-form-only.** It has no dictionary-form (lemma) search and no Syriac ↔ Hebrew links,
  because no public-domain lemmatized Syriac source is available. Syriac → Greek links are statistical hints only.
* **The Syriac late books.** 2 Peter, 2-3 John, Jude and Revelation are in the CrossWire module, but its `.conf`
  doesn't say which Syriac version they come from. The original Peshitta canon lacked them.
* **Syriac font.** On macOS and Linux, a Syriac font must be installed (see above).
* **Verses without graph nodes (60).** These have text and can be searched, but OpenBible has no cross-reference for
  them even with one-vote links kept: 56 OT verses (mostly speech formulas and genealogy) and Matt.17.21, Mark.11.26,
  Rom.16.24 and Rev.12.18.
* **Septuagint numbering.** Psalms are aligned to King James numbers. In other books the Septuagint and Brenton keep
  the source's verse divisions, so Exodus 8:1 in Brenton is the line about Aaron's rod, while the King James and the
  Greek Septuagint line beside it are the command to go to Pharaoh. Nehemiah and canonical Esther have no Brenton file
  in the eBible edition. The Septuagint and Brenton are fetched per book over http; opening `index.html` from disk
  does not include those files in the `data/js` bundles.
* **Notes.** Export and import are a JSON file on the device. This copy has no server account.
* **Graph nodes without original-language text (2).** 2Cor.13.14 (UGNT puts that text under 13.13) and Neh.7.68
  (absent from the WLC). 3John.1.15 has no KJV text, because the KJV ends 3 John at v.14.
* **Centrality coverage.** Centrality covers the range-free graph (29,843 verses) from the older cross-reference file.
  Exod.13.1, Gen.43.6 and Prov.30.19 are in that file and have no positive vote in the current OpenBible dump, so they
  are no longer graph nodes. The 1,201 graph verses that are reached only through range links have no rank. The graph
  itself uses the range-expanded links.
* **Transliteration is heuristic.** `hallelujah` doesn't resolve (try `hallel`), and unusual spellings may rank the
  intended word 2nd or 3rd.
* **Graph size.** The 300-node cap makes depths 2-4 look alike around busy verses.
* **Morphhb lemma keys.** Hebrew `lemma_index` keys are morphhb ids (`b/7225`). Use Hebrew script or transliteration
  to search words.
* **KJV text.** The KJV is the 1769-style text from the source edition; italics and marginal notes are not marked.
* **Latin gaps (10).** The Clementine Vulgate has no separate verse for 1Chr.11.47, 1Chr.20.8, Ezek.2.10, Isa.45.25,
  Job.42.17, Judg.21.25, Lev.26.46, Num.11.35, Ps.16.11 and Ps.44.22. The verse view says so. Read-aloud uses whatever
  speech voices the device has; Syriac and Hebrew voices are uncommon.
