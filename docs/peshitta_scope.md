> **Decision (2026-11-14):** CAL request abandoned; ETCBC/syrnt deferred due to non-commercial Sedra licensing; implemented CrossWire 1905 public-domain text (surface-only). See `src/build_peshitta.py` and the README.

# Peshitta (Syriac Aramaic) layer for bible-index: scoping doc

Scope only. Nothing has been built and nothing in `bible-index/` was touched.
Checked 2026-11-14. ✅ = I verified it this session by downloading or probing. ⚠️ = I could not verify it, or it is an estimate.

## 1. Recommendation

**Main source (NT): ETCBC/syrnt.** It is the SEDRA 3.0 NT export in Text-Fabric, at https://github.com/ETCBC/syrnt.
- ✅ It covers all 27 books and 7,957 verses with 109,640 words. 2Pet, 2–3John, Jude, Rev and John 7:53–8:11 are all there.
- ✅ Every word carries a lexeme, root, stem, prefix and suffix, plus morphology: part of speech, verb stem, tense, person, gender, number and state.
- ✅ It's a small, simple file to parse. `source/0.1/all-ordered.txt` is 6.2 MB raw and 0.7 MB gzipped, with one line per verse.
- ✅ Matt 6:9 in it reads ܐܒܘܢ ܕܒܫܡܝܐ ܢܬܩܕܫ ܫܡܟ. The word ܐܒܘܢ "our father" is tagged lexeme ܐܒܐ (ABA), root ܐܒ, suffix ON.

**Add the Sedra lexicon bulk download for glosses.** It comes from Beth Mardutho (https://sedra.bethmardutho.org/pages/downloads.html) and is regenerated weekly. The 2026-11-08 release has 3,465 roots, 35,892 lexemes, 65,000 word forms, 67,692 glosses and 3,078 etymologies, in gzipped JSONL, about 13.6 MB as a zip.
- ✅ All 3,038 syrnt lexemes match a Sedra lexeme through the SEDRA-3 transliteration (`translit_sedra3`). 1,105 of them are homographs, so the build has to pick among them using the root.
- ✅ Examples: ABA gives "father". MLCOTA gives "kingdom, realm, reign". WMA gives "name". XDW gives "consecrate, sanctify".

**Runner-up for the NT text: the CrossWire SWORD "Peshitta" module** (https://gitlab.com/crosswire-bible-society/peshitta).
- ✅ It's the BFBS 1905 text, marked Public Domain. It comes as one OSIS file of 1.68 MB with 7,957 verses.
- ✅ Its osisIDs are already OpenBible style (`Matt.6.9`, `Jas`, `1Pet`), and its Matt 6:9 matches syrnt word for word.
- Drawback: there's no tagging at all. Use it as a public-domain text spine, or as a cross-check on syrnt's verse alignment.

**OT, phase 2: ETCBC/peshitta**, the Leiden Peshitta Institute edition read by OCR.
- ✅ It has all 39 books plus the deuterocanon, about 310k words.
- ✅ Its license is **CC BY-NC 4.0**. This is stated in docs/about.md and overrides the repo-level MIT LICENSE.
- ✅ It has **no lemma or root tagging**, only word text and punctuation.
- ✅ It follows **Hebrew versification**: Malachi has 3 chapters, and the Psalm titles are verse 1 (Ps 3 has 9 verses). That means it can reuse the project's new `heb_versemap.json.gz`.
- ✅ Lemmas would have to come from looking up each word form in Sedra's 47k distinct forms. In a test this matched 83% of tokens in Genesis and 78% in Psalms, but about 30% of tokens were ambiguous.

**Candidates rejected or deferred**
- **CAL (cal.huc.edu).** ✅ Every terms/about URL returns "Please do not try to scrape our site… happy to provide legitimate academic users with relevant dumps… contact [the CAL editor]." There's no open download. Asking by email is possible but slow and contract-bound.
- **`pesh.json` and `pesh.parquet` from earlier work.** ✅ These were pulled by `rows.py` from the Hugging Face dataset `k-mktr/peshitta_nt_syr`, which has 7,956 verses as plain text with keys like `"Matt 6:9"`. The dataset has **no license stated** and **no tagging**, and its provenance isn't documented.
  - `p.py` was a per-verse lookup of 37 forgiveness and prayer verses. Its output file, `pesh_out.txt`, is empty: 0 bytes, never captured.
  - The text matches CrossWire, so CrossWire should replace it.
  - The parquet couldn't be opened here because pyarrow isn't installed, but it is the same 0.53 MB file the dataset lists.
- **NuBerea/peshitta on Hugging Face** (OT and NT, CC-BY-4.0 claimed). ✅ It's gated and needs a login, so I couldn't inspect it. ⚠️ Its quality and license are unverified.
- **Jossifresben/aramaic-root-atlas** (Apache-2.0 code). ✅ Its `peshitta_ot.csv` is ETCBC data, so it is CC BY-NC.
  - Its `cognates.json` has 1,642 Syriac↔Hebrew/Arabic root entries and 405 Greek parallels.
  - ✅ By the repo's own LICENSE-DATA.md, most of that file was "generated via the Anthropic Claude API… not yet systematically validated". Use it as a hint at most, never as ground truth.

## 2. Format and parsing (syrnt)
Each line of `all-ordered.txt` is one verse, and words are separated by spaces. Each word looks like `WORD|stem#lexeme#root#prefix#suffix#seyame#vs#…` (18 numeric fields; the codes are in `programs/constants.py`).
- Words are in SEDRA-3 ASCII. Converting to Syriac Unicode is a single `str.translate`: `ABGDHOZKY;CLMNSEI/XRWT` → `ܐܒܓܕܗܘܙܚܛܝܟܠܡܢܣܥܦܨܩܪܫܬ`.
- The lines carry no verse references. Labels come from walking `plain/0.1/*.txt` in canon order, or from `NT_BOOKS` in `constants.py`. Both give exactly 7,957 labels for 7,957 lines ✅.
- Only three book names need renaming for OpenBible IDs: `1Peter`→`1Pet`, `2Peter`→`2Pet` and `James`→`Jas` ✅.
- ✅ The IDs line up with the existing data. 7,954 of the 7,957 syrnt verse IDs exist in `crossrefs.json.gz`; the other three are Matt.17.21, Mark.11.26 and Rom.16.24, which are textual-variant verses. 7,956 also exist in the UGNT `verse_surface`.
- No Text-Fabric install is needed. A parser of about 40 lines works, and the scratch prototype is in `scratch/proto.py`.

## 3. Proposed new index files (all keyed by OpenBible verse IDs, same gzip+JSON pattern)
| File | Content | Size, NT only | Size with OT |
|---|---|---|---|
| `syr_lexeme_index.json.gz` | lexeme (Syriac) → verses | 0.25 MB, 3,038 keys ✅ measured | ~0.8 MB ⚠️ |
| `syr_root_index.json.gz` | root → verses | 0.23 MB, 1,800 keys ✅ | ~0.7 MB ⚠️ |
| `syr_surface_index.json.gz` | word form → verses | 0.33 MB, 16,439 keys ✅ | ~1.0 MB ⚠️ |
| `syr_verse_text.json.gz` | verse → Syriac text | 0.28 MB ✅ | ~1.1 MB ⚠️ |
| `syr_lexicon.json.gz` | lexeme → root, English gloss, transliteration (from Sedra) | ~0.1 MB ⚠️ | ~0.3 MB ⚠️ |
| `syr_echoes.json.gz` | Syriac lexeme → Greek Strong's, Syriac root → Hebrew Strong's (see §4) | ~0.1 MB ⚠️ | ~0.2 MB ⚠️ |

The NT layer adds about **1.2 MB gzipped**, and the full Bible about **4 MB**. The current `data/` folder is about 17 MB, so all of this can stay client-side. Load it lazily behind a "Syriac" toggle, the same way `surface` is loaded now.
- Typing in Syriac needs a Latin transliteration index, like the new Hebrew `translit_index`. It would map, for example, `abwun` → ܐܒܘܢ and `malkutha` → ܡܠܟܘܬܐ. Sedra's `translit_*` fields help, and the vowels have to be stripped out for search.

## 4. Cross-language echoes: how, and honest limits
**A. Syriac ↔ Greek, NT. Strongest, verified.** Line up each Syriac lexeme with the Greek Strong's numbers in the same verses (Dice co-occurrence over 7,957 verse pairs). The prototype is `scratch/align.py`.
- ✅ Results: ܐܒܐ (abba, father) → G3962 πατήρ, 0.94. ܡܠܟܘܬܐ (kingdom) → G932 βασιλεία, 0.97. ܫܡܐ (name) → G3686 ὄνομα, 0.94. ܫܡܝܐ (heaven) → G3772, 0.93. ܩܕܫ (sanctify) → G37, 0.92. ܠܚܡܐ (bread) → G740, 0.93. ܚܘܒܐ (love) → G26, 0.89.
- ✅ Of the 1,800 lexemes that appear in at least 3 verses, 1,249 have a best match scoring 0.5 or more, and 851 score 0.7 or more.
- Limits: rare words (under 3 verses) and function words are noisy. G5 ἀββά is too rare to pull ܐܒܐ toward itself.

**B. Syriac root ↔ Hebrew root. Workable with caveats.** The openscriptures/HebrewLexicon `LexicalIndex.xml` (CC BY 4.0 ✅) links Strong's numbers to BDB entries and their root groups, which gives 4,946 Strong's numbers with a root and 1,472 distinct roots.
- The Syriac and Hebrew alphabets match letter for letter. After removing points and final letterforms, and allowing for weak letters (ה/ו/י and doubled letters), **510 of 1,800 Syriac roots match a Hebrew root, covering 55% of NT word tokens** ✅. Examples: ܡܠܟ→מלך (H4427/H4428/H4438 malkuth), ܩܕܫ→קדש, ܕܒܪ→דבר.
- Limits ✅:
  1. **False friends.** ܫܡ (shem, name) wrongly matched שמה and landed on H8064 "heavens", because BDB lists H8034 shem as a "primitive word" with no root. The build needs a direct check of the noun's own spelling, plus a short hand-curated stoplist.
  2. **Regular sound shifts are missed.** Hebrew ז corresponds to Aramaic ד, Hebrew צ to Aramaic ע/ט, and Hebrew שׁ to Aramaic ת (for example שור/ܬܘܪ, ox). Adding these rules raises recall but also raises false hits.
  3. **Shared root doesn't mean shared meaning**, so the UI should say "possible echo".
- ⚠️ Not done: checking matches by hand against Brockelmann or Payne Smith. Sedra's `etymologies` table covers mostly Greek loanwords, not Hebrew cognates.

**C. Chained echoes.** Syriac lexeme → Greek Strong's (A) and Syriac root → Hebrew Strong's (B) give Hebrew ↔ Syriac ↔ Greek triples. An example is malkuth (H4438) ~ ܡܠܟܘܬܐ ~ βασιλεία (G932). From there the existing crossref graph can highlight verses that share a triple.
- For the Lord's Prayer this would chain ܐܒܘܢ/abba → πατήρ → אב (H1), ܫܡܟ → ὄνομα → שם (H8034, once the false-friend fix is in), and ܡܠܟܘܬܟ → βασιλεία → מלכות.

## 5. Build plan (when approved)
1. Write `src/build_syriac.py`. It downloads syrnt `all-ordered.txt` and `plain/0.1/*.txt`, pinned to a commit SHA, and Sedra's `lexemes`, `roots` and `glosses` files, pinned to a dated release. It parses them, converts to Unicode, renames the 3 books, and writes `syr_*` indexes 1–4.
2. Join the lexicon: match syrnt lexemes to Sedra by `translit_sedra3`, using the root to break homograph ties, and write `syr_lexicon`.
3. Build echoes: Greek Dice alignment (threshold ≥0.5, minimum 3 verses), and Hebrew root matching with normalization, weak-letter rules, a direct noun-spelling check and a stoplist. Write `syr_echoes` with a score and a method tag on each entry.
4. In `index.html`: add a Syriac search mode (lexeme, root, form, transliteration), show Syriac verse text in previews, add an "echoes" panel per word, and lazy-load all of it.
5. Test: Matt.6.9–13 word by word; the Greek match spot-checks above; that the 3 graph-missing verses fail gracefully; and the right-to-left display.
6. Phase 2 (OT): run ETCBC/peshitta 0.2 → Sedra form lookup → map verses through `heb_versemap`. Tag every ambiguous lemma as such. This is CC BY-NC and needs a licence note.

Effort ⚠️: about half a day for the NT layer with echoes, plus about a day for the OT.

## 6. Blockers and licensing risks
- **The NT tagging is non-commercial in practice.** The syrnt repo says MIT (Dirk Roorda 2019), but its data is a SEDRA 3.0 export. SEDRA was published as "non-commercial open source", and Sedra's current data is **CC BY-NC 4.0** ✅. The underlying BFBS 1905 text is public domain.
  - Stephen's personal, non-commercial use is fine with attribution to Kiraz and Bennett, Beth Mardutho, and ETCBC.
  - If the project goes on GitHub, keep a per-file data license table (like LICENSE-DATA.md in aramaic-root-atlas). The `syr_*` files must not be labelled MIT or CC0.
- **The OT is CC BY-NC and untagged**, so its lemmas will be roughly 70% unambiguous at best.
- **Canon caveat.** 2Pet, 2–3John, Jude and Rev aren't in the original 22-book Peshitta. In the BFBS-based text they come from later Syriac versions (⚠️ which exact version wasn't verified), so the UI should label them.
- **CAL is closed to scraping**, so using it means asking by email.
- **Sedra is regenerated weekly**, so builds must pin a dated release (or the Zenodo DOI) to be reproducible.

## 7. Open questions for Stephen
1. Should phase 1 be NT only? That's where the Lord's Prayer and the strong Greek alignment are. Or should we go straight to the full Bible?
2. Would he use the Sedra **vocalized** forms in the display (East or West Syriac pointing), or keep plain consonants?
3. Which echo types matter most: root echoes with Hebrew (looser) or translation echoes with Greek (tight)? Is "possible echo" an acceptable label?
4. Is the project ever going to be public or commercial? That decides whether the NC data can ship in the zip or repo.
5. Should we email CAL for a Peshitta dump, which would give richer lexical data? (That would be an outgoing message, so it needs his approval.)

Scratch prototypes and a sample (measurement only, not a build) are in a separate `peshitta/scratch/` folder (not included).
