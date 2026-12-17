# Data licenses

The code in this project is MIT-licensed (see `LICENSE`). The generated files in `data/` (and their base64 copies
in `data/js/`) are derived from the sources below and carry their licenses. If you share `data/`, keep this file and
the attributions.

| Source | Used for | License | Attribution |
|---|---|---|---|
| Westminster Leningrad Codex (WLC) | Hebrew text | Public domain | — |
| Open Scriptures Hebrew Bible (OSHB / morphhb), https://github.com/openscriptures/morphhb | Hebrew lemma + morphology tags, `wlc/VerseMap.xml` versification table | CC BY 4.0 | "Open Scriptures Hebrew Bible Project" |
| Open Scriptures HebrewLexicon, `HebrewStrong.xml`, https://github.com/openscriptures/HebrewLexicon | Hebrew headwords, transliteration, pronunciation, glosses | CC BY 4.0 (the underlying Strong's dictionary text is public domain) | "Open Scriptures Hebrew Bible Project" |
| unfoldingWord® Greek New Testament (UGNT), https://git.door43.org/unfoldingWord/UGNT | Greek text, lemma, Strong's, morphology | CC BY-SA 4.0 | "unfoldingWord® Greek New Testament, CC BY-SA 4.0, unfoldingWord" |
| OpenBible.info cross-references, https://www.openbible.info/labs/cross-references/ | Cross-reference graph, including one-vote links and the vote count on each link | CC BY | "OpenBible.info" |
| Henry Barclay Swete, *The Old Testament in Greek* (Cambridge, 1887–1894; reprint 1909), as the `greek_lxx` field in https://github.com/brain-fuel/bible | Septuagint verse text (`data/lxx/`) | Public domain | Swete's text is public domain. brain-fuel/bible marks this text CC0. A verse that the source maps to a different Masoretic number follows that map for the Psalms only |
| Sir Lancelot C. L. Brenton, *The Septuagint Version of the Old Testament according to the Vatican Text, translated into English* (London: Samuel Bagster, 1844). eBible.org text, introduction dated 1851, https://ebible.org/Scriptures/eng-Brenton_usfm.zip | English Septuagint (`data/brenton/`) | Public domain. eBible.org: "Published in 1851, and now in the Public Domain." | "Sir Lancelot Charles Lee Brenton, 1851" |
| Syriac Peshitta NT: British and Foreign Bible Society 1905 edition, distributed by CrossWire Bible Society as SWORD module `Peshitta` v2.0, https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/Peshitta.zip | Syriac verse text and word index | Public domain (module `.conf`: `DistributionLicense=Public Domain`, "Public Domain. Courtesy John Richards.") | "Peshitta, British and Foreign Bible Society 1905; SWORD module by CrossWire Bible Society" (courtesy, not required) |
| King James Version (via `thiagobodruk/bible` `en_kjv.json`, https://github.com/thiagobodruk/bible) | English verse text and English search; verse text quoted in the centrality reports | Public domain (in the UK the KJV is under Crown letters patent) | — |
| Clementine Vulgate (1592), Latin text as arranged in https://github.com/brain-fuel/bible `bible/ot` and `bible/nt` | Latin verse text and Latin search (`vulgate`) | Text public domain. Verses that differ from King James numbering follow STEPBible TVTMS (https://github.com/STEPBible/STEPBible-Data), CC BY 4.0, Tyndale House, Cambridge | "Clementine Vulgate (public domain). Verse alignment where it differs from the King James Version: STEPBible TVTMS, CC BY 4.0, Tyndale House, Cambridge." |

Which `data/` files inherit which license:

| File | Derived from | License |
|---|---|---|
| `crossrefs.json.gz` | OpenBible, votes of 1 and up, with the vote stored on each link | CC BY |
| `lxx/*.json.gz` | Swete Septuagint via brain-fuel/bible | Public domain |
| `brenton/*.json.gz` | Brenton 1851 via eBible.org | Public domain |
| `lemma_index`, `strongs_index`, `morph_index`, `prefix_trie`, `surface`, `verse_surface` | morphhb/WLC + UGNT | CC BY 4.0 (Hebrew part) and CC BY-SA 4.0 (Greek part); treat the files as CC BY-SA 4.0 |
| `heb_surface_index`, `heb_form_strongs`, `heb_versemap` | morphhb/WLC | CC BY 4.0 |
| `heb_lemma_words` | HebrewLexicon | CC BY 4.0 |
| `greek_words` | UGNT | CC BY-SA 4.0 |
| `translit_index` | HebrewLexicon + morphhb + UGNT | CC BY-SA 4.0 |
| `syr_verse_text`, `syr_surface_index` | CrossWire 1905 Peshitta | Public domain |
| `syr_greek_links` | Peshitta (public domain) × UGNT Strong's numbers (statistical co-occurrence) | CC BY-SA 4.0 (derived from UGNT) |
| `kjv` | King James Version | Public domain |
| `vulgate` | Clementine Vulgate text; TVTMS alignment where the verse numbers differ | Public domain text; the alignment is CC BY 4.0, so treat this file as CC BY 4.0 |
| `centrality` | computed from the OpenBible graph; community labels written for this project | CC BY (OpenBible attribution) |
| `data/js/*.js` | byte-for-byte base64 copies of the files above | same as the matching `.json.gz` |

The KJV text is used in the app (English line and English search) and quoted in the centrality reports in `docs/`.
