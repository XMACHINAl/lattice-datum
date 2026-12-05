#!/usr/bin/env python3
"""Range-free centrality scores -> data/centrality.json.gz for the graph panel.

Input: scores_range_free.csv from the centrality analysis described in docs/centrality_report_range_free.md
(OpenBible cross-refs, >= 2 votes, range rows dropped; igraph betweenness/harmonic closeness,
networkx louvain_communities(resolution=1.0, seed=42)). Community labels are read from section 5 of that report.
Run from the project root:  python3 src/build_centrality.py path/to/scores_range_free.csv
"""
import csv, gzip, json, os, re, sys

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
v = {}
for r in rows:
    # [degree, betweenness (normalized), harmonic closeness (normalized), combined score, rank, community]
    v[r["ref"]] = [int(r["degree"]), float(f'{float(r["betweenness_norm"]):.3g}'), round(float(r["harmonic_closeness_norm"]), 4),
                   round(float(r["combined"]), 4), int(r["rank_combined"]), int(r["community"])]
labels, sizes = {}, {}
for line in open("docs/centrality_report_range_free.md", encoding="utf-8"):
    m = re.match(r"\| C(\d+) \| ([\d,]+) \|.*\| ([^|]+) \|\s*$", line)
    if m:
        labels[m.group(1)] = m.group(3).strip()
for x in v.values():
    sizes[x[5]] = sizes.get(x[5], 0) + 1
top = [r for r, _ in sorted(v.items(), key=lambda kv: kv[1][4])[:50]]
out = {"fields": ["degree", "betweenness", "closeness", "combined", "rank", "community"], "verses": v,
       "labels": labels, "sizes": {str(k): n for k, n in sizes.items()}, "top": top, "n": len(v)}
with gzip.open("data/centrality.json.gz", "wt", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(f"verses {len(v)}, communities {len(sizes)}, labelled {len(labels)}, top[:5] {top[:5]}")
print(f"centrality.json.gz {os.path.getsize('data/centrality.json.gz') / 1e6:.2f} MB")
