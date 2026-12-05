# Centrality report (range-free graph): OpenBible cross-references, votes ≥ 2, direct verse-to-verse links only

_Generated 2026-11-14. This follows up `centrality_report.md`, which used the range-expanded graph. Raw scores: `centrality/scores_range_free.csv` (includes each verse's old combined rank)._

## 1. Graph construction

- **Source:** `cross_references.txt` (343,609 data rows plus 1 header).
- **Filters:** keep rows with votes ≥ 2 **and** no range (`-`) in either the source or the target cell. This dropped 9,493 rows for low votes and 85,702 range rows, keeping 248,414 rows. There were 0 self-loops. Edges are undirected and deduped: A→B and B→A collapse to one edge.
- **Overlap rule:** if a pair appears as a direct row **and** also arises from some range expansion, it is **kept**, because the direct row makes it a direct link. Only edges that exist *solely* through range expansion are removed.
- **Result:** **29,843 nodes, 219,828 edges.** 320,125 edges (59.3%) were removed compared with the range-expanded graph, which had 31,044 nodes and 539,953 edges.
- **Verses dropped:** **1,201** of the 31,044 verses have no direct link and drop out entirely. No new verses appear.
- **Consistency check:** every one of the 219,828 range-free edges exists in `bible-index/data/crossrefs.json.gz` (0 missing).
- **Connectivity:** **50 connected components.** The largest has 29,735 verses (99.6%). The other 49 are tiny, each 2–3 verses, 108 verses in total.
- **Degree:** mean 14.7, median 11, max 152. 5,061 verses have degree < 5, and 1,094 have degree 1.

## 2. Method

- **Betweenness:** **exact** (igraph Brandes, all sources, unweighted), runtime **334 s**. A timing test ran briefly alongside it, so the clean runtime is about 140 s. Normalized by (n−1)(n−2)/2.
- **Closeness:** the graph is disconnected, so I used **normalized harmonic centrality on the full graph**, Σ(1/d)/(n−1), where unreachable pairs contribute 0. igraph runtime 49 s. As a check, standard closeness restricted to the largest component (50 s) correlates with it at Spearman 0.99993 on that component, so the choice doesn't change rankings. Both values are in the CSV.
- **Degree:** raw degree, with degree/(n−1) in the CSV.
- **Louvain:** networkx `louvain_communities(resolution=1.0, seed=42)`, 9.4 s. It found **72 communities** (18 with ≥ 100 verses; the rest are the tiny components and small fragments). **Modularity 0.462**, versus 0.460 on the range-expanded graph.
- **Combined score:** the mean of min-max-normalized degree, betweenness and harmonic closeness.
- **Notes:** written from the KJV text (public domain, `thiagobodruk/bible`) of each verse plus 5 neighbors drawn with `random.Random(42)`.
- **Total compute:** about 7.4 min. The runs used python-igraph 1.0.0 and networkx 3.7.

**Caveats.** (1) The votes are crowdsourced, and a 2-vote floor keeps weak links. (2) Dropping ranges removes real links as well as inflated ones. A verse cited mainly as part of a passage, such as a genealogy or the plague cycle, now looks peripheral. (3) The graph is unweighted. (4) KJV/English versification. (5) Spearman correlations are degree–betweenness 0.90, degree–closeness 0.91 and betweenness–closeness 0.78, so the combined score still leans on degree. (6) Louvain partitions depend on the seed.

## 3. Top 50 by combined score

| # | Ref | Degree | Betweenness | Closeness (harmonic) | Combined | Old rank | Louvain | Note | Sampled neighbors |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Matt.28.20** | 147 | 0.00488 | 0.3133 | 0.984 | 6 | C6 | 'Observe all things… I am with you alway' – tied to 'did as the LORD commanded' texts (Exod.38.22, 40.16), Ezek.44.5, Acts.2.42. | Acts.2.42, 1Cor.16.24, Ezek.44.5, Exod.40.16, Exod.38.22 |
| 2 | **1Pet.2.9** | 152 | 0.00371 | 0.3161 | 0.918 | 34 | C1 | Chosen generation, royal priesthood, peculiar people – tied to Eph.1.14, Col.1.13 (darkness→kingdom), Titus.2.14, Acts.13.17. | Eph.1.14, Col.1.13, Rev.11.1, Acts.13.17, Titus.2.14 |
| 3 | **Titus.2.14** | 144 | 0.00365 | 0.3180 | 0.898 | 47 | C5 | Gave himself to redeem a peculiar people – tied to 1John.3.5, 2Cor.5.15, Ezek.36.25 (sprinkle clean water), Num.25.13 (covenant of priesthood). | Num.25.13, 1John.3.5, 1John.3.2, 2Cor.5.15, Ezek.36.25 |
| 4 | **1Chr.28.9** | 123 | 0.00348 | 0.3129 | 0.835 | 82 | C12 | David to Solomon: 'the LORD searcheth all hearts… seek him… forsake him' – tied to Jer.17.10, Heb.11.6, 1Chr.29.18, Isa.1.28. | 2Chr.14.7, Heb.11.6, Jer.17.10, 1Chr.29.18, Isa.1.28 |
| 5 | **Rev.21.8** | 116 | 0.00331 | 0.3119 | 0.807 | 206 | C2 | Fearful, unbelieving, murderers, liars → second death – tied to vice texts (Eph.5.3, Prov.12.22, Ps.14.1) and Mark.16.16. | Eph.5.3, Ps.14.1, Prov.12.22, Prov.5.11, Mark.16.16 |
| 6 | **Rev.11.15** | 126 | 0.00284 | 0.3111 | 0.796 | 80 | C1 | 'Kingdoms of this world are become the kingdoms of our Lord… he shall reign' – tied to Isa.24.23 (LORD reigns in Zion), Gen.49.8, Luke.13.19, Mal.4.3. | Luke.13.19, Gen.49.8, Mal.4.3, Ps.113.3, Isa.24.23 |
| 7 | **Acts.26.18** | 123 | 0.00262 | 0.3130 | 0.776 | 26 | C1 | Open eyes, darkness to light, forgiveness – tied to Mark.10.52 (blind healed), Luke.24.47, 1Cor.1.2, Prov.20.12. | Mark.10.52, Prov.20.12, 1Cor.1.2, Luke.24.47, 2Kgs.5.17 |
| 8 | **Zech.13.7** | 111 | 0.00299 | 0.3091 | 0.771 | 42 | C1 | 'Smite the shepherd' – tied to Isa.40.11 (shepherd), John.21.16 (feed my sheep), Acts.8.33 (Isa 53), Phil.2.6. | Phil.2.6, John.21.16, John.1.51, Isa.40.11, Acts.8.33 |
| 9 | **Gen.49.10** | 104 | 0.00304 | 0.3053 | 0.755 | 21 | C1 | Sceptre not depart from Judah… gathering of the people – tied to Gal.4.4, Rev.7.9, Acts.15.17, Acts.13.32 (Gentiles gathered). | Gal.4.4, Rev.7.9, Isa.54.3, Acts.15.17, Acts.13.32 |
| 10 | **Heb.9.14** | 105 | 0.00293 | 0.3091 | 0.754 | 74 | C5 | Blood of Christ purges conscience – tied to Heb.10.2/10.14, Lev.4.32 (sin-offering lamb without blemish), Heb.12.22. | Heb.12.22, 1Tim.1.17, Heb.10.2, Heb.10.14, Lev.4.32 |
| 11 | **Isa.57.15** | 113 | 0.00245 | 0.3104 | 0.740 | 228 | C12 | High and holy One dwells with the contrite – tied to Ps.34.18 (broken heart), Joel.2.13, 1Sam.2.2, Ps.92.1. | Gen.45.27, Ps.92.1, 1Sam.2.2, Ps.34.18, Joel.2.13 |
| 12 | **Mal.3.5** | 110 | 0.00263 | 0.2982 | 0.733 | 91 | C2 | Swift witness against sorcerers, adulterers, oppressors of hireling/widow/stranger – tied to the Law (Lev.19.26, 20.10, Deut.5.11, 15.13), Jer.29.23. | Lev.19.26, Deut.5.11, Jer.29.23, Deut.15.13, Lev.20.10 |
| 13 | **Isa.41.10** | 117 | 0.00224 | 0.3070 | 0.731 | 71 | C6 | 'Fear thou not; for I am with thee' – tied to Gen.46.3, Ps.73.23, Phil.4.13, Zech.10.12. | Gen.46.3, Ps.73.23, Phil.4.13, Num.23.21, Zech.10.12 |
| 14 | **1John.5.20** | 117 | 0.00216 | 0.3115 | 0.730 | 176 | C1 | Son of God come… this is the true God – tied to John.20.28 ('My Lord and my God'), Isa.44.6, Acts.3.15, Rom.16.26. | Rom.16.26, Isa.44.6, John.20.28, Acts.3.15, Matt.13.11 |
| 15 | **1Tim.3.16** | 113 | 0.00225 | 0.3090 | 0.725 | 111 | C1 | Mystery of godliness: God manifest in the flesh – tied to 1John.1.2, 1John.5.20, Phil.2.6, Luke.8.10. | 1John.5.20, 1John.1.2, Luke.8.10, Col.1.23, Phil.2.6 |
| 16 | **1Cor.1.30** | 115 | 0.00209 | 0.3120 | 0.722 | 101 | C1 | Christ made unto us wisdom, righteousness, sanctification, redemption – tied to Eph.1.7, Rom.5.19/5.21, Col.2.6. | Eph.1.7, 1John.5.20, Rom.5.19, Col.2.6, Rom.5.21 |
| 17 | **Matt.6.13** | 111 | 0.00223 | 0.3098 | 0.720 | 85 | C1 | Lead us not into temptation… thine is the kingdom – tied to John.17.15, Gen.48.16 (angel redeemed me from evil), Deut.8.2, Ps.29.10. | 1Pet.4.11, Gen.48.16, Deut.8.2, John.17.15, Ps.29.10 |
| 18 | **2Cor.5.21** | 109 | 0.00235 | 0.3023 | 0.716 | 124 | C5 | Made sin for us… righteousness of God in him – tied to John.16.10, Eph.1.6, John.17.23, John.13.10. | Song.1.5, John.16.10, Eph.1.6, John.17.23, John.13.10 |
| 19 | **Mic.5.2** | 87 | 0.00296 | 0.2974 | 0.704 | 125 | C1 | Ruler out of Bethlehem Ephratah – tied to Gen.35.19 (Ephrath = Bethlehem), Rom.9.5, Zech.13.7, Deut.33.27. | Deut.33.27, Zech.13.7, Gen.35.19, Rom.9.5, 1Sam.10.19 |
| 20 | **John.1.14** | 103 | 0.00223 | 0.3070 | 0.700 | 212 | C1 | Word made flesh, dwelt among us – tied to Rev.21.3 (tabernacle of God), Luke.2.11, Mark.9.2 (Transfiguration), Neh.8.17 (booths). | Mark.9.2, Neh.8.17, Deut.32.4, Luke.2.11, Rev.21.3 |
| 21 | **Heb.12.2** | 110 | 0.00204 | 0.3047 | 0.700 | 38 | C1 | Jesus endured the cross, set down at the right hand – tied to John.19.5, John.12.24, Heb.9.24, Isa.45.22 ('Look unto me'). | Heb.9.24, Heb.11.36, John.19.5, John.12.24, Isa.45.22 |
| 22 | **Matt.5.22** | 92 | 0.00262 | 0.3002 | 0.694 | 194 | C2 | Anger, 'Raca', 'thou fool' and judgment – tied to Eph.4.26, Matt.5.44, Rev.20.14, Ps.92.6. | Ps.25.3, Rev.20.14, Matt.5.44, Eph.4.26, Ps.92.6 |
| 23 | **Acts.20.28** | 89 | 0.00250 | 0.3090 | 0.689 | 134 | C1 | Overseers feed the church purchased with his blood – tied to Col.1.14, 1Cor.12.28, Ezek.34.31 (my flock), 1Cor.9.7. | Gal.1.13, 1Cor.9.7, Col.1.14, 1Cor.12.28, Ezek.34.31 |
| 24 | **John.14.6** | 108 | 0.00186 | 0.3088 | 0.687 | 266 | C1 | Way, truth, life – tied to Eph.2.18 (access to the Father), John.6.33, Isa.49.11 (highways), Col.2.17. | Isa.49.11, Eph.2.18, 1John.5.6, Col.2.17, John.6.33 |
| 25 | **1Cor.4.5** | 103 | 0.00213 | 0.3006 | 0.686 | 413 | C12 | Judge nothing before the time; Lord will reveal hearts – tied to Eccl.3.17, Ps.90.8, Jas.4.11, Luke.19.17. | Ps.90.8, Jas.4.11, Eccl.3.17, Prov.12.8, Luke.19.17 |
| 26 | **Rev.12.9** | 102 | 0.00210 | 0.3043 | 0.685 | 182 | C2 | Dragon, old serpent, Satan cast out – tied to John.14.30, Luke.22.3, 2Thess.2.9, Rev.13.2, Ezek.28.16. | John.14.30, Rev.13.2, Luke.22.3, 2Thess.2.9, Ezek.28.16 |
| 27 | **Exod.20.5** | 91 | 0.00234 | 0.2961 | 0.669 | 268 | C2 | Jealous God visiting iniquity – tied to its Deut.5.9 parallel, Lev.26.1 (no idols), Deut.32.41, 2Kgs.22.13, Luke.11.50. | 2Kgs.22.13, Deut.32.41, Luke.11.50, Lev.26.1, Deut.5.9 |
| 28 | **Rev.5.9** | 100 | 0.00186 | 0.3059 | 0.667 | 56 | C5 | New song: redeemed by thy blood out of every nation – tied to Ps.71.23, Lev.25.25 (kinsman redemption), Isa.43.14, Luke.24.21. | Rev.8.1, Ps.71.23, Luke.24.21, Lev.25.25, Isa.43.14 |
| 29 | **Zech.9.9** | 99 | 0.00191 | 0.3024 | 0.664 | 184 | C1 | 'Thy King cometh… riding upon an ass' – tied to Ezek.21.27 ('until he come whose right it is'), Matt.1.21, Matt.11.3, Isa.40.1. | Isa.40.1, Ezek.21.27, Matt.11.3, Matt.1.21, Acts.13.32 |
| 30 | **Matt.6.33** | 85 | 0.00235 | 0.3031 | 0.663 | 93 | C4 | Seek first the kingdom and righteousness – tied to Amos.5.14, Col.3.1, Rom.1.17, 1Tim.4.8. | 1Tim.4.8, 2Cor.5.21, Amos.5.14, Rom.1.17, Col.3.1 |
| 31 | **Matt.25.34** | 93 | 0.00196 | 0.3097 | 0.661 | 53 | C1 | The King: 'inherit the kingdom prepared for you' – tied to Ps.2.6, Rev.5.10 (kings and priests), Mal.3.17, 1Thess.2.12. | Rev.5.10, Mal.3.17, Ps.2.6, 1Thess.2.12, Luke.11.28 |
| 32 | **Isa.9.6** | 97 | 0.00178 | 0.3099 | 0.659 | 16 | C1 | Child born, government on his shoulder, Prince of Peace – tied to Ps.24.8 (King of glory), Matt.28.18, John.1.14, Isa.26.3. | John.1.14, Ps.24.8, Luke.10.6, Matt.28.18, Isa.26.3 |
| 33 | **Eccl.9.10** | 80 | 0.00260 | 0.2876 | 0.654 | 28 | C10 | Do it with thy might; no work in the grave – tied to diligence texts (Prov.22.29, Prov.31.15), 1Chr.22.5, Gen.24.33. | Prov.31.15, 1Chr.22.5, Acts.10.23, Prov.22.29, Gen.24.33 |
| 34 | **2Pet.2.3** | 91 | 0.00203 | 0.3010 | 0.653 | 179 | C2 | False teachers' covetous merchandise; damnation not slumbering – tied to Jude.1.11 (Balaam), Isa.56.11 (greedy shepherds), Ps.81.15. | Ps.81.15, Jer.48.16, 2Pet.1.16, Isa.56.11, Jude.1.11 |
| 35 | **Heb.10.22** | 94 | 0.00192 | 0.3007 | 0.652 | 158 | C5 | Draw near, hearts sprinkled, bodies washed – tied to Deut.23.11 (washing), Zech.13.1 (fountain for sin), John.8.9 (conscience). | Deut.23.11, John.8.9, 1Chr.12.33, Zech.13.1, Gen.18.23 |
| 36 | **John.1.29** | 93 | 0.00186 | 0.3046 | 0.650 | 299 | C5 | Behold the Lamb of God – tied to Exod.28.38 (Aaron bears iniquity), Num.7.39 (lamb offering), Rev.5.6, Isa.65.1. | Num.7.39, Exod.28.38, 1Tim.4.10, Rev.5.6, Isa.65.1 |
| 37 | **2Tim.2.19** | 94 | 0.00183 | 0.3038 | 0.649 | 123 | C1 | Foundation of God; the Lord knoweth them that are his – tied to Heb.11.10, Ps.101.4, Exod.33.12, Rev.22.4. | Rev.22.4, Ps.101.4, Rev.17.8, Heb.11.10, Exod.33.12 |
| 38 | **Gen.3.15** | 92 | 0.00190 | 0.3022 | 0.648 | 136 | C1 | Enmity; seed of the woman bruises the serpent's head – tied to Luke.10.19 (tread on serpents), Matt.1.25, 1Cor.15.3, Gen.49.17. | Luke.10.19, Gen.49.17, Matt.11.3, Matt.1.25, 1Cor.15.3 |
| 39 | **Rev.1.5** | 95 | 0.00164 | 0.3067 | 0.641 | 174 | C1 | Faithful witness, prince of the kings of the earth, washed us in his blood – tied to Ps.51.7, 1Cor.6.11, Heb.8.12, Acts.10.36. | Ps.51.7, Heb.8.12, John.3.11, 1Cor.6.11, Acts.10.36 |
| 40 | **Mal.1.11** | 89 | 0.00189 | 0.3031 | 0.641 | 141 | C1 | My name great among the Gentiles; pure offering everywhere – tied to Isa.60.6, Ps.96.10, Acts.7.49, Mark.12.9. | Mark.12.9, Lev.2.14, Isa.60.6, Acts.7.49, Ps.96.10 |
| 41 | **Heb.1.3** | 96 | 0.00168 | 0.3003 | 0.640 | 468 | C1 | Brightness of his glory… purged our sins, sat down – tied to 2Cor.4.6, 1Tim.3.16, Lev.4.31, Judg.13.20. | 2Cor.4.6, Rom.1.16, Judg.13.20, 1Tim.3.16, Lev.4.31 |
| 42 | **Isa.9.7** | 90 | 0.00192 | 0.2969 | 0.639 | 35 | C1 | No end of his government on David's throne – tied to Ps.99.4 (king loves judgment), John.12.34, Phil.2.9, 2Pet.1.11. | 1Thess.5.24, Ps.99.4, John.12.34, Phil.2.9, 2Pet.1.11 |
| 43 | **Col.1.23** | 94 | 0.00164 | 0.3062 | 0.638 | 322 | C1 | Continue grounded in the faith; gospel to every creature – tied to Acts.4.12, Acts.14.22, Heb.6.11, Luke.2.10. | Acts.4.12, Luke.2.10, Ps.125.5, Heb.6.11, Acts.14.22 |
| 44 | **Rev.3.19** | 86 | 0.00203 | 0.2964 | 0.637 | 709 | C11 | As many as I love, I rebuke and chasten – tied to Heb.12.6, Zeph.3.2 (received not correction), Ps.23.3, Jer.46.28. | Ps.23.3, Heb.12.6, Jer.46.28, Luke.1.20, Zeph.3.2 |
| 45 | **John.14.27** | 93 | 0.00169 | 0.3035 | 0.637 | 484 | C1 | Peace I leave with you – tied to Luke.24.36 and John.20.21 ('Peace be unto you'), Luke.2.14, Rev.1.4. | Rev.1.4, John.20.21, Luke.2.14, Prov.3.25, Luke.24.36 |
| 46 | **Isa.61.1** | 92 | 0.00170 | 0.3031 | 0.635 | 92 | C1 | Spirit of the Lord upon me… liberty to the captives – tied to Acts.10.38 (God anointed Jesus), Isa.29.19, Isa.66.2, Hos.6.1. | Deut.26.15, Isa.29.19, Hos.6.1, Acts.10.38, Isa.66.2 |
| 47 | **1Pet.5.8** | 87 | 0.00186 | 0.2983 | 0.630 | 513 | C2 | Devil as a roaring lion – tied to Jer.2.15 and 51.38 (roaring lions), Rev.2.10, Rev.12.12. | 1Pet.4.18, Rev.2.10, Rev.12.12, Jer.51.38, Jer.2.15 |
| 48 | **Ps.50.15** | 88 | 0.00186 | 0.2954 | 0.629 | 319 | C6 | Call upon me in the day of trouble – tied to cries that were answered (2Chr.14.11 Asa, 1Kgs.22.32 Jehoshaphat, 1Sam.7.9), Ps.55.16. | 1Kgs.22.32, 2Chr.14.11, Ps.55.16, 1Sam.7.9, Gen.31.3 |
| 49 | **Rev.2.10** | 84 | 0.00185 | 0.3021 | 0.627 | 563 | C1 | Faithful unto death, crown of life – tied to 1Pet.5.4 (crown of glory), 2Tim.2.5, Matt.24.9, 2Cor.6.5. | 2Cor.6.5, 1Pet.5.4, John.14.27, 2Tim.2.5, Matt.24.9 |
| 50 | **1Pet.2.5** | 89 | 0.00177 | 0.2973 | 0.627 | 271 | C1 | Lively stones, spiritual house, holy priesthood – tied to Exod.28.38, Ezek.20.40, Phil.1.11, Rom.16.27. | Ezek.20.40, Gen.6.9, Rom.16.27, Phil.1.11, Exod.28.38 |

Only **10 of the 50** were in the old top 50: Matt.28.20, Acts.26.18, Zech.13.7, Gen.49.10, Heb.12.2, Isa.9.6, Isa.9.7, Eccl.9.10, 1Pet.2.9 and Titus.2.14.

## 4. Old range-inflated top 10: where each now ranks

| Old # | Ref | Old degree | New degree | New combined rank | New betweenness rank |
|---|---|---|---|---|---|
| 1 | Gen.35.22 | 436 | 24 | **3962** | 1063 |
| 2 | Luke.24.44 | 406 | 83 | **82** | 97 |
| 3 | Acts.4.27 | 341 | 50 | **438** | 283 |
| 4 | Acts.7.36 | 319 | 21 | **7994** | 7070 |
| 5 | Isa.44.8 | 265 | 51 | **566** | 588 |
| 6 | Matt.28.20 | 241 | 147 | **1** | 1 |
| 7 | Acts.3.19 | 295 | 75 | **189** | 353 |
| 8 | Gen.46.8 | 193 | 6 | **24644** | 22954 |
| 9 | Neh.9.10 | 283 | 24 | **4831** | 6072 |
| 10 | Jer.29.11 | 269 | 14 | **9808** | 13044 |

- **Stayed:** only **Matt.28.20**, which rose from #6 to #1. It has the most direct links after 1Pet.2.9 and the highest betweenness.
- **Fell out of the top 10:** the other nine. Luke.24.44 (#82) and Acts.3.19 (#189) remain well connected. Acts.4.27 (#438) and Isa.44.8 (#566) fell further. The list and narrative verses collapsed: Gen.35.22 to #3,962, Neh.9.10 to #4,831, Acts.7.36 to #7,994, Jer.29.11 to #9,808 and Gen.46.8 to #24,644. In the old graph they were essentially range hubs.
- **Rose into the new top 10** (old rank in brackets): 1Pet.2.9 (34), Titus.2.14 (47), 1Chr.28.9 (82), Rev.21.8 (206), Rev.11.15 (80), Acts.26.18 (26), Zech.13.7 (42), Gen.49.10 (21), Heb.9.14 (74).

## 5. Top 10 Louvain communities

72 communities in all. Sizes of the largest 18: 4386, 4360, 3575, 2897, 2143, 2056, 1340, 1328, 1026, 1002, 954, 848, 731, 701, 655, 651, 545, 507. The labels are mine, based on book shares and the KJV text of the top verses.

| C | Size | Top books (share) | Top-degree verses | Label |
|---|---|---|---|---|
| C1 | 4,386 | John 10%, Acts 10%, Ps 7%, Luke 7%, Rom 6% | 1Pet.2.9 (152), Rev.11.15 (126), Acts.26.18 (123), 1John.5.20 (117), 1Cor.1.30 (115) | Christ, salvation and the church: Gospel/apostolic proclamation (John, Acts, Romans) |
| C2 | 4,360 | Prov 10%, Ps 7%, Jer 5%, Job 5%, Matt 4% | Rev.21.8 (116), Mal.3.5 (110), Rev.12.9 (102), Matt.5.22 (92), 2Pet.2.3 (91) | Sin, vice and judgment: the wicked, the devil, final punishment (Proverbs/Psalms ↔ NT warnings) |
| C3 | 3,575 | Jer 14%, Ezek 11%, Isa 10%, Ps 8%, Job 6% | Jas.2.13 (80), 1Thess.5.3 (74), Jer.25.9 (74), Mal.4.1 (69), Ps.9.16 (67) | Day of the LORD and judgment on the nations (Jeremiah, Ezekiel, Isaiah; Babylon in Jer.25.9) |
| C4 | 2,897 | Gen 18%, Josh 12%, Num 12%, 1Chr 8%, 1Sam 6% | Matt.6.33 (85), Gen.12.2 (66), Exod.3.8 (63), Isa.63.9 (63), Gen.12.7 (57) | Patriarchal promise, Exodus and the land (Abraham → Moses → Joshua) |
| C5 | 2,143 | Lev 18%, Num 16%, Exod 16%, Ezek 7%, 2Chr 5% | Titus.2.14 (144), 2Cor.5.21 (109), Heb.9.14 (105), Rev.5.9 (100), Heb.10.22 (94) | Sacrifice, priesthood and atonement: Leviticus/Numbers ↔ Hebrews and 'the blood of Christ' |
| C6 | 2,056 | Ps 27%, Isa 5%, 1Sam 5%, Gen 5%, 1Chr 3% | Matt.28.20 (147), Isa.41.10 (117), Mic.7.18 (88), Ps.50.15 (88), Isa.55.7 (83) | Prayer, God's presence and deliverance ('I am with thee', Psalms of trust, pardon) |
| C7 | 1,340 | Ps 14%, 1Chr 9%, Isa 7%, Neh 6%, 2Chr 6% | Rev.18.20 (81), Isa.61.10 (75), Isa.61.3 (74), Isa.12.6 (71), John.4.14 (71) | Rejoicing and worship in Zion (praise, music, joy; Isa 61, Chronicles/Nehemiah worship) |
| C8 | 1,328 | Jer 11%, Ezek 8%, Deut 7%, 2Kgs 5%, Matt 5% | Heb.12.25 (81), Acts.3.19 (75), Acts.7.51 (74), Acts.26.20 (70), Matt.3.2 (67) | Call to repentance vs stiff-necked rebellion (prophets ↔ Acts/Gospel preaching) |
| C9 | 1,026 | Ps 21%, Job 12%, Exod 8%, Deut 6%, Isa 6% | Rev.20.11 (74), Acts.14.15 (71), Rev.15.3 (71), Lev.10.3 (67), 1Kgs.17.1 (65) | God's majesty, holiness and sovereignty (throne, Creator, 'living God') |
| C10 | 1,002 | Gen 12%, Luke 8%, Prov 7%, Matt 7%, 2Sam 5% | Eccl.9.10 (80), Heb.6.10 (76), Matt.25.40 (71), 1Tim.5.10 (63), Ps.112.9 (62) | Good works, diligence, generosity and hospitality |

**Compared with the range-expanded graph:** the clusters organize by **doctrinal theme** rather than by book or passage. The old 'patriarchs/genealogies' cluster (old C3) shrinks into C4. The separate 'Babylon' and 'Deut 28 curses' clusters (old C6/C7) merge into a single prophetic-judgment cluster (C3). New thematic clusters appear: vice/judgment (C2), prayer and presence (C6), worship/joy (C7) and good works (C10).

## 6. Flags
### 6a. Bridge verses

**Same definition as before:** top 1% betweenness (rank ≤ 298) **and** degree rank ÷ betweenness rank ≥ 7. **8 qualify:**

| Ref | Degree | Deg rank | Btw rank | Ratio | Communities among neighbors | What it bridges |
|---|---|---|---|---|---|---|
| **Ezra.8.16** | 16 | 9646 | 198 | 48.7 | 7 | Names of the men Ezra summoned. Joins a small Ezra/Nehemiah name-list cluster (C15) to the rest of the graph. |
| **Neh.8.4** | 19 | 7450 | 195 | 38.2 | 4 | Ezra on the wooden pulpit, named men beside him. Joins the Nehemiah 8 roster cluster (C16) to the worship cluster (C7). |
| **Neh.8.7** | 25 | 4376 | 262 | 16.7 | 5 | The Levites who 'caused the people to understand the law'. The same hinge from the other side, toward C7. |
| **2Kgs.15.29** | 64 | 250 | 25 | 10.0 | 9 | Tiglath-pileser takes the northern towns and carries the people captive to Assyria. Joins Kings to Amos/Isaiah oracles and Joshua place lists (9 communities). |
| **Gen.49.8** | 32 | 2471 | 289 | 8.6 | 11 | Judah's blessing. Still a hinge without ranges, reaching 11 communities. |
| **Ps.88.1** | 38 | 1556 | 186 | 8.4 | 10 | 'O LORD God of my salvation, I have cried day and night'. Joins Psalms to Luke and 1 Chronicles (Heman) (10 communities). |
| **Ezra.7.6** | 44 | 974 | 130 | 7.5 | 11 | Ezra, 'a ready scribe', went up from Babylon. Joins Ezra/Nehemiah to Matthew's scribes (11 communities). |
| **Eccl.9.10** | 80 | 98 | 14 | 7.0 | 15 | 'Whatsoever thy hand findeth to do'. Neighbors span 15 communities, the widest of the eight. |

**Pattern:** the strongest hinges are now the **Ezra–Nehemiah return-from-exile rosters**. Their name lists form small, tight sub-clusters that are reachable through only a few verses, so those few verses carry all the shortest paths in and out. **2 Kgs 15:29**, the first Assyrian deportation, is the main narrative hinge, linking the Kings history to the prophets. Gen.49.8 is the only hinge carried over from the old list.

### 6b. Degree < 5 verses that rank high

**Definition:** degree < 5 and (top 1% combined or top 1% betweenness).

**Result: none qualify.** 5,061 verses have degree < 5, and none is in the top 1% (or top 5%) of betweenness or the top 1% combined. No verse with degree < 10 reaches the top 1% of betweenness either. The closest cases are more prominent than in the old graph, though:

| Ref | Degree | Btw rank | Combined rank | Neighbors | Text (KJV) |
|---|---|---|---|---|---|
| Ezra.8.14 | 4 | 1661 | 26721 | Ezra.2.14, Neh.10.12, Neh.10.16, Neh.7.19 | Sons of Bigvai, Uthai and Zabbud, seventy males |
| Lev.25.27 | 3 | 2204 | 24794 | Lev.25.16, Lev.25.24, Lev.27.18 | Count the years of the sale and restore the overplus (land redemption) |
| Exod.36.17 | 2 | 2206 | 27119 | Exod.26.4, Exod.27.9 | Fifty loops on the curtain edge |
| Exod.38.7 | 4 | 2222 | 17256 | 1Cor.1.24, 1Cor.2.2, Acts.9.15, Exod.25.12 | Staves put into the rings of the altar |
| Num.1.14 | 4 | 2908 | 22532 | Jer.11.19, Num.10.20, Num.2.14, Num.7.42 | Of Gad; Eliasaph son of Deuel |

Ezra.8.14, with betweenness rank 1,661 (top 5.6%) on just 4 links, is the closest. It's a single link joining parallel census lists (Ezra 2 ↔ Nehemiah 7/10). **Exod.38.7** is the curious one: an altar-construction verse wired directly to 1 Cor 1:24, 1 Cor 2:2 and Acts 9:15 ('bear my name'), which puts it at combined rank 17,256.

## 7. Observation: kingship, covenant, exile (compared with the range-expanded graph)

_Observation._ Without ranges, **kingship gets stronger and exile nearly disappears** from the top.

- **Top 10, kingship:** Rev.11.15 ('the kingdoms of this world are become the kingdoms of our Lord… he shall reign') and Gen.49.10 (the sceptre of Judah). 1Chr.28.9, David's charge to Solomon, also carries a conditional-covenant warning: 'if thou forsake him, he will cast thee off for ever'.
- **Top 10, covenant:** 1Pet.2.9 and Titus.2.14 use the Exodus/Deuteronomy 'peculiar people' covenant language. Titus.2.14 is linked to Num.25.13, the 'covenant of an everlasting priesthood'.
- **Top 50, kingship:** Mic.5.2 (ruler from Bethlehem), Zech.9.9 ('thy King cometh'), Isa.9.6–7, Matt.25.34 ('Then shall the King say…') and Rev.1.5 ('prince of the kings of the earth'). Most sit in the Christ/church cluster C1, so in direct citations kingship is read messianically.
- **Top 50, covenant:** Exod.20.5, Heb.9.14, Heb.10.22 and Gen.3.15, through the sacrifice/priesthood cluster C5.
- **Exile:** the only exile-themed verse left in the top 50 is Isa.61.1 ('liberty to the captives'), and it's used metaphorically. None of the old Jeremiah/2 Chronicles exile verses survive. None of the top 50 fall in the judgment/repentance clusters C3 and C8.

The exile prominence in the first report was largely a **range-expansion effect**: long ranges into Jeremiah and Kings narratives. Exile still exists as a large region (C3, 3,575 verses), but direct links don't make its verses central hubs. The Ezra–Nehemiah return lists show up as bridges instead (§6a).

## 8. Files
- `docs/centrality_report_range_free.md`: this report
- `centrality/scores_range_free.csv`: all 29,843 verses
- `centrality/crossrefs_range_free.json.gz`: the range-free adjacency list
- Code: `centrality/rf_build.py`, `rf_run.py`, `rf_analyze.py`, `rf_report.py`
