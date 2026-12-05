# Centrality report: load-bearing verses in the OpenBible cross-reference graph

_Generated 2026-11-14 from `bible-index/data/crossrefs.json.gz` (OpenBible.info cross-references, votes ≥ 2). Raw scores for all 31,044 verses: `centrality/scores.csv`._

## Key caveat up front

Roughly **59% of all edge endpoints in this graph come from range expansion** (a cross-ref to `Num.26.5-Num.26.51` becomes 47 edges). The top of every ranking is dominated by verses that point at, or are pointed at by, long ranges: genealogies, census lists, plague cycles, and NT summary verses like Luke 24:44. Of the top 50, 41 get more than 60% of their degree from ranges. So read these rankings as *the structure of the expanded OpenBible graph*, not as a measure of theological weight. A sidebar ranking on point-to-point links only is given in §6.

## 1. Method

- **Graph:** undirected, unweighted simple graph. Verified **31,044 nodes, 539,953 edges**, matching the expected counts. **1 connected component**, so every centrality is computed on the full graph. Mean degree is 34.8, median 28, min 1, max 436.
- **Tools:** python-igraph 1.0.0 for betweenness and closeness, because it's C-backed and much faster than networkx at this size. networkx 3.7 for Louvain and modularity. Run on 8 cores, single-threaded.
- **Degree centrality:** degree/(n−1). Tables show raw degree.
- **Betweenness:** **exact** (Brandes over all 31,044 sources, unweighted shortest paths), runtime **234 s**. The tables show the normalized value raw/((n−1)(n−2)/2), which matches networkx `normalized=True`. For comparison I also ran k=500 source sampling (seed 42, 3.7 s). Its Spearman correlation with exact is 0.93, but it recovered only 27 of the exact top-50 betweenness verses and 42 of the top-50 combined. That gap is why the exact values are used.
- **Closeness:** exact, (n−1)/Σ distances over the whole graph (single component), runtime **74 s**.
- **Louvain:** `networkx.community.louvain_communities(G, resolution=1.0, seed=42)`, runtime 12.4 s. It found **14 communities**, modularity **0.460**. Louvain is stochastic, so a different seed will shift the boundaries somewhat.
- **Combined score:** the mean of min-max-normalized degree, betweenness and closeness (each scaled to 0–1 across all verses).
- **Verse text and notes:** KJV (public domain) from `thiagobodruk/bible` `en_kjv.json` on GitHub. KJV versification is English, the same as OpenBible's. Only `3John.1.15` (absent from KJV, which ends 3 John at v.14) had no text. For each top-50 verse I drew 5 neighbors at random (Python `random.Random(42)`) and wrote the note from the verse text plus those neighbors' texts. The notes describe *what the links connect*, not interpretation.
- **Total compute:** about 5.4 min.

**Caveats.** (1) OpenBible votes are crowdsourced and noisy, and a 2-vote floor keeps 97% of pairs, including weak links. (2) Range expansion inflates degree, as described above, and the ranges were expanded with the dataset's own maximum verse per chapter. (3) The graph is unweighted, so a 2-vote link counts the same as a 100-vote link. (4) Versification is English/KJV-style. Hebrew-numbered verses elsewhere in bible-index won't line up 1:1, for example in Malachi 4 or the psalm superscriptions. (5) Betweenness is exact, so it has no sampling error, but the k=500 comparison shows how unstable a sampled ranking would be. (6) The three measures are strongly correlated (Spearman: degree–betweenness 0.92, degree–closeness 0.91, betweenness–closeness 0.85), so the combined score is mostly a degree-like signal.

## 2. Top 50 verses by combined score

Betweenness is normalized. *Pt-deg* is the degree from single-verse (non-range) links only. The neighbors are the 5 random samples the note is based on.

| # | Ref | Degree | Pt-deg | Betweenness | Closeness | Combined | Louvain | Note (based on sampled neighbors) | Sampled neighbors |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Gen.35.22** | 436 | 24 | 0.00758 | 0.3351 | 0.950 | C3 | 'Now the sons of Jacob were twelve' – fans out to tribal censuses/rosters (Num.26, Num.7, 1Chr.12) and the Joseph story; degree mostly from range expansion. | Num.26.57, Deut.33.3, 1Chr.12.35, Num.7.39, Gen.37.2 |
| 2 | **Luke.24.44** | 406 | 83 | 0.00464 | 0.3622 | 0.848 | C8 | Law–Prophets–Psalms fulfilment saying – tied to Isaiah 53 Servant, the Branch (Isa.11.1), Melchizedek (Gen.14.18), lament psalms. | Isa.53.9, Isa.53.1, Isa.11.1, Ps.88.13, Gen.14.18 |
| 3 | **Acts.4.27** | 341 | 50 | 0.00414 | 0.3449 | 0.744 | C8 | Herod and Pilate against the anointed (Ps.2 echo) – tied to the Passion narratives (trial, Golgotha, temple saying) and John 1:11. | Matt.27.11, John.1.11, Matt.27.33, Mark.14.58, Acts.4.30 |
| 4 | **Acts.7.36** | 319 | 21 | 0.00326 | 0.3346 | 0.670 | C9 | Stephen's summary of Exodus/wilderness – tied to manna, wilderness complaint, Neh.9 recital, Ps.105. | Deut.2.35, Exod.16.4, Neh.9.21, Num.11.15, Ps.105.45 |
| 5 | **Isa.44.8** | 265 | 51 | 0.00300 | 0.3503 | 0.646 | C7 | 'Is there a God beside me?' – tied to Deut.32 monotheism and the covenant sanctions of Lev.26/Deut.28, plus Acts.17. | Acts.17.26, Deut.28.61, Lev.26.15, Deut.32.12, Lev.26.29 |
| 6 | **Matt.28.20** | 241 | 147 | 0.00280 | 0.3529 | 0.623 | C1 | 'I am with you alway' – tied to OT divine-presence promises (Jer.30.11, 1Chr.22.11), teaching statutes (Deut.4.5), Rom.16.26. | Jer.30.11, Deut.4.5, Ps.42.5, Rom.16.26, 1Chr.22.11 |
| 7 | **Acts.3.19** | 295 | 75 | 0.00183 | 0.3522 | 0.621 | C2 | Repent, sins blotted out, times of refreshing – tied to Isaiah's Zion/nations oracles (Isa.2, 60, 66) and Joel 3. | Isa.2.3, Joel.3.17, Isa.66.19, Isa.60.22, Isa.2.1 |
| 8 | **Gen.46.8** | 193 | 6 | 0.00508 | 0.3115 | 0.611 | C3 | Names of Israel's sons who went into Egypt – tied to Chronicles genealogies and Exod.1.1. | 1Chr.5.1, 1Chr.8.37, 1Chr.2.33, 1Chr.2.30, Exod.1.1 |
| 9 | **Neh.9.10** | 283 | 24 | 0.00258 | 0.3328 | 0.609 | C9 | Signs and wonders on Pharaoh – tied verse-by-verse to the plague narrative (Exod.7–11). | Exod.11.1, Exod.8.6, Exod.8.29, Exod.7.14, Exod.10.11 |
| 10 | **Jer.29.11** | 269 | 14 | 0.00195 | 0.3460 | 0.595 | C2 | 'Thoughts of peace… an expected end' (letter to the exiles) – tied to restoration oracles (Ezek.36, Jer.31), Isa.40.8. | Rev.14.11, Ezek.36.36, Jer.31.26, Ezek.36.15, Isa.40.8 |
| 11 | **Heb.11.32** | 210 | 31 | 0.00324 | 0.3385 | 0.593 | C9 | Gideon, Barak, Samson, Jephthah, David, Samuel – tied to Judg.4–5, 1Sam.28, Acts.3.24. | Judg.5.13, Judg.5.11, Acts.3.24, Judg.4.23, 1Sam.28.7 |
| 12 | **Dan.9.27** | 270 | 34 | 0.00170 | 0.3494 | 0.591 | C7 | 'Confirm the covenant… one week', sacrifice ceases – tied to Deut.28 curses, Heb.10.9, Eccl.3.3. | Deut.28.33, Deut.28.21, Eccl.3.3, Heb.10.9, Deut.28.38 |
| 13 | **Jer.21.2** | 236 | 18 | 0.00258 | 0.3372 | 0.581 | C6 | Zedekiah asks Jeremiah to inquire as Nebuchadrezzar attacks – tied to Ps.136 wonders, 2Chr.20, Saul's inquiry (1Sam.28.15), Ezek.14.7. | Ps.136.5, 2Chr.20.30, Ps.136.8, 1Sam.28.15, Ezek.14.7 |
| 14 | **Acts.24.25** | 224 | 80 | 0.00220 | 0.3475 | 0.574 | C2 | Felix trembles at 'judgment to come', defers – tied to Heb.3.8, Jas.4.13, Rev.20.14, Matt.25.35. | Heb.3.8, Jer.38.23, Matt.25.35, Rev.20.14, Jas.4.13 |
| 15 | **2Chr.36.17** | 281 | 34 | 0.00167 | 0.3343 | 0.570 | C7 | Chaldean slaughter at Jerusalem's fall – tied to Jer.52/39 accounts, Deut.28–29 curses, Ezek.9.6. | Deut.28.53, Jer.52.10, Jer.39.9, Deut.29.26, Ezek.9.6 |
| 16 | **Isa.9.6** | 245 | 97 | 0.00141 | 0.3536 | 0.567 | C2 | 'Unto us a child is born… government upon his shoulder' – tied to Phil.2.6, Mic.5.4, Zech.12.8, kingship texts. | Phil.2.6, Zech.12.8, Mic.5.4, Matt.12.42, 2Chr.10.16 |
| 17 | **Gen.15.18** | 197 | 57 | 0.00286 | 0.3321 | 0.554 | C3 | Covenant with Abram: land from Egypt to Euphrates – tied to Joshua's boundary/allotment lists and Gal.3.16. | Josh.19.2, Josh.19.26, Gal.3.16, Josh.12.4, Josh.9.1 |
| 18 | **Gen.42.13** | 268 | 16 | 0.00239 | 0.3108 | 0.549 | C3 | 'Thy servants are twelve brethren' – tied to Numbers census lists and Matt.2.18 (Rachel). | Num.1.47, Matt.2.18, Num.26.7, Num.26.28, Num.10.1 |
| 19 | **Gen.49.8** | 166 | 32 | 0.00332 | 0.3312 | 0.549 | C3 | Jacob's blessing: Judah's brothers will bow – tied to Davidic/Solomonic monarchy (Ps.78.71, 1Chr.12, 1Kgs.4). | Ps.78.71, Judg.20.18, 1Kgs.4.2, 2Chr.11.15, 1Chr.12.22 |
| 20 | **Jer.28.8** | 250 | 6 | 0.00144 | 0.3399 | 0.547 | C7 | Earlier prophets foretold war and pestilence – tied to covenant curses (Lev.26, Deut.28), 1Kgs.14.9, Joel 3. | Deut.28.37, Lev.26.16, 1Kgs.14.9, Joel.3.8, Deut.28.59 |
| 21 | **Gen.49.10** | 169 | 104 | 0.00244 | 0.3497 | 0.546 | C2 | 'The sceptre shall not depart from Judah… until Shiloh' – tied to Ps.2.6, Isa.11.1, John.6.14. | John.6.14, Isa.44.8, 2Thess.2.1, Isa.11.1, Ps.2.6 |
| 22 | **Isa.11.11** | 239 | 61 | 0.00163 | 0.3392 | 0.545 | C2 | Lord recovers the remnant a second time from the nations – tied to Ezek.37.19 (two sticks), Joel 2–3, Zech.12. | Zech.12.4, Joel.3.4, Gen.14.1, Ezek.37.19, Joel.2.32 |
| 23 | **Jer.30.15** | 246 | 17 | 0.00151 | 0.3390 | 0.545 | C4 | 'Thy sorrow is incurable' for sin – tied to Mic.1.9, Ezek.22, Isa.59, Neh.9.31. | Ezek.22.2, Ezek.20.40, Mic.1.9, Neh.9.31, Isa.59.4 |
| 24 | **Ezek.2.3** | 259 | 22 | 0.00130 | 0.3358 | 0.540 | C4 | Prophet sent to a rebellious nation – tied to Ezek.16 and 20 indictments, Neh.9.33 confession. | Neh.9.33, Ezek.16.56, Ezek.20.9, Ezek.16.54, Ezek.20.45 |
| 25 | **Jas.5.16** | 200 | 72 | 0.00197 | 0.3423 | 0.536 | C1 | Confess faults, pray, be healed – tied to Ps.41.4, Ps.34.15, Acts.5.16, Luke.18.2. | Ps.34.15, Luke.18.2, Jonah.1.8, Acts.5.16, Ps.41.4 |
| 26 | **Acts.26.18** | 221 | 123 | 0.00124 | 0.3483 | 0.531 | C2 | Open eyes, darkness to light, forgiveness – tied to Isa.29.18/43.8 (blind see), John.9.7, Heb.10.10. | John.9.7, Isa.43.8, Isa.29.18, Heb.10.10, Acts.28.28 |
| 27 | **Acts.13.17** | 214 | 24 | 0.00180 | 0.3373 | 0.530 | C9 | God chose the fathers, brought them out of Egypt – tied to Ps.77.15, Jer.32.20, Jer.33.26, Acts.7. | Acts.7.37, Jer.33.26, Jer.32.20, Acts.7.26, Ps.77.15 |
| 28 | **Eccl.9.10** | 177 | 80 | 0.00245 | 0.3367 | 0.529 | C2 | Work with might; no work in the grave – tied to Eccl.9.5–6, Hezekiah's zeal (2Chr.29.3), Ps.132.3. | 2Chr.29.3, Acts.20.30, Eccl.9.5, Ps.132.3, Eccl.9.6 |
| 29 | **Isa.63.7** | 223 | 44 | 0.00146 | 0.3400 | 0.527 | C9 | Recital of the LORD's lovingkindnesses – tied to Ps.78 history, Ps.118.29, Ezek.16.10. | Ps.78.64, Ps.78.37, Ps.118.29, Ps.78.15, Ezek.16.10 |
| 30 | **Col.2.16** | 243 | 30 | 0.00186 | 0.3202 | 0.524 | C5 | Don't be judged on food, holy days, sabbaths – tied to Lev.11 food laws and Lev.23 festival calendar. | Lev.11.15, Lev.11.14, Lev.23.15, Lev.11.34, Lev.11.6 |
| 31 | **Gal.5.22** | 225 | 84 | 0.00117 | 0.3433 | 0.522 | C1 | Fruit of the Spirit – tied to 1Cor.13.13, Ps.143.10, Titus.2.6, 2John 5, fig-tree parable. | 2John.1.5, Luke.13.6, Titus.2.6, 1Cor.13.13, Ps.143.10 |
| 32 | **Hos.2.14** | 229 | 24 | 0.00118 | 0.3414 | 0.522 | C2 | 'I will allure her… into the wilderness' – tied to restoration oracles (Jer.31, Jer.33, Ezek.36, Zeph.3.19). | Jer.33.9, Ezek.36.9, Jer.33.20, Zeph.3.19, Jer.31.24 |
| 33 | **Acts.26.20** | 213 | 70 | 0.00131 | 0.3446 | 0.521 | C1 | Repent and do works meet for repentance – tied to Luke.3.12 (Baptist), Dan.4.27, Rom.10/15, Eph.5.1. | Rom.10.18, Dan.4.27, Rom.15.18, Luke.3.12, Eph.5.1 |
| 34 | **1Pet.2.9** | 193 | 152 | 0.00141 | 0.3486 | 0.517 | C2 | Chosen generation, royal priesthood, peculiar people – tied to Deut.26.18, Isa.4.3, Acts.20.28, Jude 1. | Acts.20.28, Isa.4.3, John.12.23, Deut.26.18, Jude.1.1 |
| 35 | **Isa.9.7** | 206 | 90 | 0.00122 | 0.3477 | 0.517 | C2 | Endless government on David's throne – tied to 1Chr.11.9, Rom.1.3 (seed of David), Ps.61.7, Ezek.17.24. | 1Chr.11.9, Ps.61.7, Ezek.17.24, Lev.26.6, Rom.1.3 |
| 36 | **Ezek.20.36** | 231 | 4 | 0.00155 | 0.3284 | 0.516 | C4 | 'As I pleaded with your fathers in the wilderness' – tied to golden calf (Exod.32.30), Korah (Num.16), Ps.106.40. | Jer.30.15, Num.16.10, Exod.32.30, Ps.106.40, Num.16.39 |
| 37 | **Rev.15.3** | 195 | 71 | 0.00139 | 0.3467 | 0.515 | C2 | Song of Moses and of the Lamb – tied to Exod.15.6, Deut.32.4, Ps.78.12, Ps.95.1. | Exod.15.6, Ps.95.1, Ps.119.27, Ps.78.12, Deut.32.4 |
| 38 | **Heb.12.2** | 217 | 110 | 0.00130 | 0.3391 | 0.514 | C2 | Jesus endured the cross, sat at God's right hand – tied to Heb.10.12, John.13.32, Mark.9.12, Ps.19.5. | Heb.10.12, John.13.32, Ps.19.5, Heb.10.33, Mark.9.12 |
| 39 | **Jer.50.17** | 213 | 42 | 0.00154 | 0.3347 | 0.513 | C6 | Israel a scattered sheep, devoured by Assyria then Babylon – tied to Matt.10.6, 1Kgs.22.17, 2Kgs.24.17, Isa.7.20. | Matt.10.6, Isa.36.3, 1Kgs.22.17, Isa.7.20, 2Kgs.24.17 |
| 40 | **Jer.1.3** | 222 | 9 | 0.00182 | 0.3242 | 0.513 | C7 | Jeremiah's ministry dated Jehoiakim→Zedekiah→captivity – tied to 2Kgs.24, 2Chr.36.13, Jer.26, Jer.52. | Jer.34.14, 2Chr.36.13, 2Kgs.24.6, Jer.26.21, Jer.52.34 |
| 41 | **Ezek.25.15** | 191 | 12 | 0.00227 | 0.3246 | 0.510 | C3 | Oracle against the Philistines' vengeance – tied to 1Sam Philistine/Saul/David stories (1Sam.13, 17, 21), Joel.3.13. | 1Sam.21.14, 1Sam.17.51, 1Sam.13.9, Joel.3.13, 1Sam.17.14 |
| 42 | **Zech.13.7** | 196 | 111 | 0.00130 | 0.3452 | 0.509 | C2 | 'Smite the shepherd, and the sheep shall be scattered' – tied to Rom.5.8, John.3.17, Acts.26.23, Zech.11.7. | Acts.26.23, Rom.5.8, John.3.17, 2Sam.18.3, Zech.11.7 |
| 43 | **Gen.17.4** | 209 | 11 | 0.00234 | 0.3146 | 0.509 | C3 | 'My covenant is with thee… father of many nations' – tied to Numbers censuses (1, 26) and Gen.28.3. | Num.26.1, Num.26.64, Gen.28.3, Num.26.39, Num.1.45 |
| 44 | **Matt.25.16** | 177 | 5 | 0.00200 | 0.3357 | 0.508 | C5 | Servant trades five talents into ten – loosely tied to 2Tim.4.7, 1Cor.9.22, 1Chr.29.1, 2Sam.7.3 (97% range-derived). | 2Tim.4.7, 1Chr.29.1, 1Cor.9.22, 2Sam.7.3, Isa.60.15 |
| 45 | **Jer.25.12** | 227 | 23 | 0.00116 | 0.3349 | 0.507 | C6 | After seventy years Babylon punished – tied to Jer.27.22, Jer.50–51, Isa.21.2, Hab.2.1. | Isa.21.2, Hab.2.1, Jer.27.22, Jer.51.26, Jer.50.5 |
| 46 | **Ps.78.12** | 231 | 13 | 0.00157 | 0.3229 | 0.507 | C9 | Marvels in Egypt, field of Zoan – tied to the plague/Passover narrative (Exod.7, 9, 12). | Exod.9.27, Exod.12.12, Exod.9.32, Exod.12.38, Exod.7.11 |
| 47 | **Titus.2.14** | 193 | 144 | 0.00115 | 0.3482 | 0.505 | C2 | Gave himself to redeem a peculiar people – tied to Ps.72.14, Ps.33.12, Isa.59.20, Heb.8.3. | Ps.72.14, Ps.33.12, Heb.8.3, Isa.59.20, Luke.1.75 |
| 48 | **1Pet.1.11** | 200 | 41 | 0.00109 | 0.3449 | 0.502 | C8 | Prophets foretold Christ's sufferings and glory – tied to Isa.53.5/10, Ps.22, Dan.7.13. | Ps.22.19, Dan.7.13, Isa.53.5, Isa.53.10, Acts.17.11 |
| 49 | **Gen.46.15** | 224 | 9 | 0.00198 | 0.3132 | 0.502 | C3 | Sons of Leah, thirty-three souls – tied to Numbers tribal census/camp lists, Gen.49.14. | Num.1.26, Gen.12.5, Num.10.35, Num.10.27, Gen.49.14 |
| 50 | **Matt.23.37** | 185 | 63 | 0.00143 | 0.3427 | 0.502 | C4 | 'O Jerusalem… thou that killest the prophets' – tied to Jer.25.7, 1Thess.2.15, Zech.11.4, Prov.1.27. | Prov.1.27, Jer.25.7, 1Thess.2.15, Eph.5.29, Zech.11.4 |

## 3. Top 10 Louvain communities

14 communities in all. Sizes: 4859, 4436, 4079, 3235, 3116, 2426, 2052, 1386, 1379, 1192, 966, 921, 828, 169. The labels are mine, based on the book shares and the top-degree verses' KJV text.

| C | Size | Top books (share) | Top-degree verses | Label |
|---|---|---|---|---|
| C1 | 4,859 | Acts 14%, Ps 10%, Prov 7%, 1Cor 5%, Luke 5% | Matt.28.20 (241), Gal.5.22 (225), Acts.26.20 (213), Jas.5.16 (200), Jas.3.6 (189) | Discipleship, mission and Christian conduct: NT exhortation alongside Proverbs/Psalms wisdom |
| C2 | 4,436 | Ps 16%, Isa 9%, John 9%, Luke 5%, Rom 4% | Acts.3.19 (295), Jer.29.11 (269), Isa.9.6 (245), Isa.11.11 (239), Hos.2.14 (229) | Messianic promise and salvation: Isaiah/Psalms prophecy ↔ John, Luke, Romans |
| C3 | 4,079 | Gen 22%, Josh 12%, Num 11%, 1Chr 11%, 1Sam 8% | Gen.35.22 (436), Gen.42.13 (268), Gen.46.15 (224), Gen.17.4 (209), Gen.15.18 (197) | Patriarchs, twelve tribes, genealogies and the conquest/allotment of the land |
| C4 | 3,235 | Ezek 9%, Jer 8%, 2Kgs 6%, Ps 6%, Num 6% | Ezek.2.3 (259), Jer.30.15 (246), Ezek.20.36 (231), Neh.9.26 (208), Amos.2.4 (195) | Israel's rebellion and prophetic indictment (Ezekiel/Jeremiah, Kings history) |
| C5 | 3,116 | Exod 16%, Num 14%, Lev 13%, 1Chr 9%, 2Chr 7% | Col.2.16 (243), Num.1.47 (223), Prov.3.9 (192), Num.1.4 (187), Matt.25.16 (177) | Tabernacle/temple, priesthood, offerings, Levites and the sacred calendar |
| C6 | 2,426 | Isa 15%, Jer 11%, Ezek 10%, 2Kgs 8%, 2Chr 8% | Jer.21.2 (236), Isa.13.1 (234), Jer.25.12 (227), Ps.137.8 (226), Jer.50.17 (213) | Babylon: siege, captivity and oracles against Babylon and the nations |
| C7 | 2,052 | Jer 21%, Ezek 10%, Isa 7%, Deut 7%, Ps 5% | 2Chr.36.17 (281), Dan.9.27 (270), Isa.44.8 (265), Jer.28.8 (250), Dan.9.11 (228) | Covenant curse fulfilled: Deut 28 sanctions → fall of Jerusalem, Jeremiah, Daniel 9 |
| C8 | 1,386 | Ps 23%, Job 12%, Luke 11%, Matt 11%, John 10% | Luke.24.44 (406), Acts.4.27 (341), 1Pet.1.11 (200), Mark.9.12 (191), 1Cor.15.3 (156) | Passion of Christ and OT fulfilment: suffering Psalms/Job ↔ Gospel Passion narratives |
| C9 | 1,379 | Exod 21%, Ps 17%, Job 15%, Gen 6%, Judg 4% | Acts.7.36 (319), Neh.9.10 (283), Ps.78.12 (231), Isa.63.7 (223), Acts.13.17 (214) | Exodus wonders and the recital of salvation history (Exodus, Ps 78/105, Neh 9, Acts 7/13) |
| C10 | 1,192 | Job 15%, Ps 8%, Prov 8%, Deut 7%, Exod 6% | Mal.3.5 (171), Eccl.5.8 (165), Matt.25.35 (165), Matt.25.40 (164), John.21.17 (162) | Justice and judgment: oppression of the poor, the stranger, judgment by deeds (Job, Mal 3, Matt 25) |

## 4. Flags

### 4a. Bridge nodes (hinges)

**Definition:** the verse is in the **top 1% of betweenness** (rank ≤ 310) and its **degree rank ÷ betweenness rank ≥ 7**. In other words, it carries far more shortest paths than its number of links would predict. I also tried the residual from a log–log regression of betweenness on degree (slope 1.89). It mostly surfaced degree-2–7 verses with negligible absolute betweenness, such as 1Sam.20.36 and Zech.6.9, which are local quirks rather than hinges, so I didn't use it for this list. Those residuals are in the CSV.

| Ref | Degree | Deg rank | Btw rank | Ratio | Communities among neighbors | What it bridges |
|---|---|---|---|---|---|---|
| **Ps.56.8** | 89 | 1393 | 21 | 66.3 | 9 (top: C3×49, C1×10, C9×9) | 'Thou tellest my wanderings' – joins the Num.33 itinerary (55 links) to Psalms, 1 Samuel and Hebrews; neighbors span 9 communities. |
| **Ezra.9.2** | 66 | 3352 | 96 | 34.9 | 8 (top: C5×27, C4×23, C2×5) | Intermarriage confession – links Ezra/Nehemiah to the Deut/Exod marriage laws; split between the priesthood (C5) and rebellion (C4) clusters. |
| **Gen.46.8** | 193 | 54 | 2 | 27.0 | 8 (top: C3×169, C5×10, C2×5) | Names of those who went into Egypt – joins Genesis to the Chronicles genealogies and the Exodus/Numbers rosters. |
| **Gen.49.8** | 166 | 113 | 5 | 22.6 | 10 (top: C3×116, C2×24, C5×8) | Judah's blessing – joins patriarchs (C3) to Davidic kingship (1Kgs, 1–2Chr) and to messianic C2; 10 communities. |
| **Gen.49.7** | 103 | 833 | 43 | 19.4 | 9 (top: C3×85, C1×6, C7×4) | Simeon/Levi scattered – joins Genesis to Joshua's allotment lists (54 Josh links). |
| **Isa.44.5** | 77 | 2187 | 143 | 15.3 | 8 (top: C2×35, C5×27, C1×7) | 'I am the LORD's… subscribe with his hand' – joins Isaiah to the Neh.10 covenant-signing list. |
| **Jer.17.26** | 77 | 2187 | 144 | 15.2 | 7 (top: C3×41, C5×13, C2×10) | Offerings brought from the cities of Judah – joins Jeremiah to Joshua's town lists and Leviticus offerings. |
| **Num.24.17** | 125 | 417 | 36 | 11.6 | 12 (top: C2×39, C12×28, C6×26) | 'There shall come a Star out of Jacob' – the most spread-out neighbor set (12 communities), joining Genesis, Isaiah, Psalms and Matthew. |
| **Ezra.2.1** | 165 | 116 | 11 | 10.5 | 9 (top: C5×73, C7×72, C6×8) | Return from captivity list – joins exile (C7, Jer) and temple/priesthood (C5, Neh lists). |
| **Acts.7.47** | 82 | 1803 | 181 | 10.0 | 8 (top: C5×48, C2×15, C3×7) | 'But Solomon built him an house' – joins Acts to the temple-building chapters of 1 Kings. |
| **Zech.12.6** | 95 | 1118 | 119 | 9.4 | 8 (top: C2×46, C5×27, C6×10) | Governors of Judah like a fire – joins Zechariah to the Neh.3/12 lists and Isaiah. |
| **Prov.28.2** | 92 | 1248 | 138 | 9.0 | 10 (top: C6×36, C4×21, C7×17) | 'For the transgression of a land many are the princes' – a wisdom saying wired into the succession of kings in 1–2 Kings and 2 Chronicles. |
| **Gen.46.12** | 77 | 2187 | 265 | 8.3 | 8 (top: C3×51, C7×9, C2×8) | Sons of Judah (Er, Onan, Perez…) – joins Genesis to the Chronicles genealogies, Ruth and Matthew 1. |
| **Josh.10.40** | 118 | 503 | 61 | 8.2 | 6 (top: C3×89, C4×14, C2×5) | Joshua's southern conquest summary – joins the Joshua lists to Deuteronomy's conquest commands. |
| **Neh.7.6** | 154 | 179 | 22 | 8.1 | 8 (top: C5×74, C7×69, C4×3) | Return-from-captivity list (parallel to Ezra 2:1) – joins Ezra, Jeremiah and 2 Chronicles. |

**Pattern:** the hinges are mostly **lists that sit at both ends of history.** Genesis 46 and 49, Ezra 2 and Nehemiah 7 tie the patriarchal/tribal cluster to the exile/return and temple clusters through long range-expanded rosters. The two non-list hinges stand out. **Num 24:17** (the Star out of Jacob) has neighbors in 12 communities, the widest spread of the 15 hinges. **Ps 56:8** has betweenness rank 21 on only 89 links, because one large range ties it to the Numbers 33 wilderness itinerary.

### 4b. Low-degree verses that rank high

**Definition:** degree < 5 **and** (top 1% combined, rank ≤ 310, **or** top 1% betweenness).

**Result: none qualify.** 853 verses have degree < 5, and none is in the top 1% or even the top 5% of betweenness, or in the top 1% combined. Even at degree < 10, none reaches the top 1% of betweenness. In this graph high betweenness requires many links. The closest cases:

| Ref | Degree | Btw rank | Combined rank | Neighbors | Text (KJV) |
|---|---|---|---|---|---|
| 1Sam.20.36 | 4 | 9755 | 30703 | 1Sam.20.20, 20.21, 20.22, Ps.35.16 | Jonathan's arrow signal to David |
| Zech.6.9 | 4 | 10401 | 30494 | Ezra.6.14, Zech.1.1, 7.1, 8.1 | "And the word of the LORD came unto me, saying" |
| 1Chr.4.14 | 4 | 25050 | 30640 | 1Chr.4.23, 2Kgs.24.14, Gen.36.43, Neh.11.35 | Genealogy, "valley of Charashim" (craftsmen) |
| Ruth.1.10 | 4 | 26046 | 28322 | Ps.119.63, Ps.16.3, Ruth.1.7, Zech.8.23 | "Surely we will return with thee unto thy people" |

The best low-degree verse sits at betweenness rank ~9,755 of 31,044, the top third but nowhere near the top. Its links run *across* local clusters (1 Sam 20 ↔ Ps 35, Zechariah ↔ Ezra), which is why it beats other degree-4 verses.

## 5. Observation: kingship, covenant, exile

_Observation, not a deep dive._ Among the **top 10**, the clearest exile text is **Jer 29:11**, from the letter to the exiles, whose neighbors are Ezekiel 36 restoration oracles. **Isa 44:8** is linked mostly to the covenant sanctions of Lev 26 and Deut 28. **Acts 4:27** is a kingship verse in the Psalm 2 sense: Herod and Pilate against the anointed. **Acts 7:36** and **Neh 9:10** recite the Exodus deliverance that the covenant rests on. In the **top 50** the three themes are explicit and plentiful:
- **Kingship:** Isa 9:6–7, Gen 49:8 and 49:10 (sceptre of Judah), plus Jer 21:2 (Zedekiah under Nebuchadrezzar).
- **Covenant:** Gen 15:18 and 17:4 (Abrahamic) and Dan 9:27 ('confirm the covenant'), plus Jer 28:8, which is wired to the covenant curses.
- **Exile:** 2Chr 36:17, Jer 1:3, 25:12, 30:15 and 50:17, Isa 11:11, Hos 2:14 and Ezek 2:3.

12 of the top 50 belong to the three judgment/exile communities (C4, C6, C7), which together hold ~7,700 verses, a quarter of the graph. In this network kingship and covenant run mostly through Genesis 49/Isaiah 9 into the messianic cluster (C2), while exile forms its own large, dense region. The range-expansion caveat applies, since several of these verses (Jer 28:8, Jer 1:3) get more than 95% of their degree from ranges.

## 6. Sidebar: point-to-point degree (ranges excluded)

Counting only single-verse ↔ single-verse links at votes ≥ 2, the most-linked verses are: 1Pet.2.9 (152), Matt.28.20 (147), Titus.2.14 (144), Rev.11.15 (126), Acts.26.18 (123), 1Chr.28.9 (123), Isa.41.10 (117), 1John.5.20 (117), Rev.21.8 (116), 1Cor.1.30 (115), 1Tim.3.16 (113), Isa.57.15 (113), Zech.13.7 (111), Matt.6.13 (111), Heb.12.2 (110). This list leans much more toward the New Testament and doctrine (1 Pet 2:9, Matt 28:20, Titus 2:14, Isa 41:10, 1 Tim 3:16). Only 6 of these 15 appear in the combined top 50, which shows how much range expansion reshapes the main ranking. A natural next step is to rerun the centralities on this range-free graph, or with range edges down-weighted.

## 7. Files
- `docs/centrality_report.md`: this report
- `centrality/scores.csv`: all 31,044 verses with degree, degree centrality, raw/normalized/k500 betweenness, closeness, combined score, ranks, log-residual and community
- `centrality/{run.py,analyze.py,extra.py,report.py}`: code. `results.pkl` holds the raw arrays and communities.
