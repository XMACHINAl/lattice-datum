#!/usr/bin/env python3
"""Build undirected cross-ref adjacency from the OpenBible dump.

Each verse maps to a list of [neighbor, votes], highest votes first.
Links with at least min_votes are kept. The OpenBible default here is 1,
so a single vote is included and negative votes are dropped.
Usage: python3 src/build_crossrefs.py cross_references.txt data/crossrefs.json.gz [min_votes=1]"""
import sys, gzip, json, re
from collections import defaultdict

src_path, out_path = sys.argv[1], sys.argv[2]
MIN_VOTES = int(sys.argv[3]) if len(sys.argv) > 3 else 1
REF = re.compile(r'^(\w+)\.(\d+)\.(\d+)$')

def parse(ref):
    m = REF.match(ref)
    if not m: raise ValueError(ref)
    return m.group(1), int(m.group(2)), int(m.group(3))

lines = [l.rstrip('\n') for l in open(src_path, encoding='utf-8')]
rows, stats = [], defaultdict(int)
stats['total_lines'] = len(lines)
# Pass 1: max verse per (book, chapter) seen anywhere, for cross-chapter ranges
maxv = defaultdict(int)
for l in lines:
    if not l or l.startswith('#') or l.startswith('From Verse'):
        stats['skipped_header_comment'] += 1; continue
    parts = l.split('\t')
    if len(parts) < 3: stats['malformed'] += 1; continue
    try: votes = int(parts[2])
    except ValueError: stats['malformed'] += 1; continue
    rows.append((parts[0], parts[1], votes))
    for r in [parts[0]] + parts[1].split('-'):
        try:
            b, c, v = parse(r); maxv[(b, c)] = max(maxv[(b, c)], v)
        except ValueError: pass
stats['data_rows'] = len(rows)

def expand(tgt):
    if '-' not in tgt: return [tgt]
    a, b = tgt.split('-', 1)
    ba, ca, va = parse(a); bb, cb, vb = parse(b)
    if ba != bb:
        stats['cross_book_ranges_endpoints_only'] += 1
        return [a, b]
    out = []
    for c in range(ca, cb + 1):
        lo = va if c == ca else 1
        hi = vb if c == cb else maxv[(ba, c)]
        out += [f'{ba}.{c}.{v}' for v in range(lo, hi + 1)]
    if ca != cb: stats['cross_chapter_ranges'] += 1
    return out

# undirected pair -> highest vote seen, after ranges are expanded
best = {}
for s, t, votes in rows:
    if votes < MIN_VOTES: stats['dropped_low_votes'] += 1; continue
    stats['kept_pairs'] += 1
    srcs = expand(s)
    tgts = expand(t)
    if len(tgts) > 1 or '-' in t:
        stats['range_targets'] += 1; stats['range_verses_added'] += len(tgts) - 1
    if '-' in s: stats['range_sources'] += 1
    for a in srcs:
        for b in tgts:
            if a == b: stats['self_loops_skipped'] += 1; continue
            pair = (a, b) if a < b else (b, a)
            if pair not in best or votes > best[pair]: best[pair] = votes

adj = defaultdict(list)
for (a, b), votes in best.items():
    adj[a].append([b, votes]); adj[b].append([a, votes])
out = {k: sorted(adj[k], key=lambda x: (-x[1], x[0])) for k in sorted(adj)}
with gzip.open(out_path, 'wt', encoding='utf-8', compresslevel=9) as f:
    json.dump(out, f, separators=(',', ':'))
stats['nodes'] = len(out)
stats['undirected_edges'] = sum(len(v) for v in out.values()) // 2
stats['max_degree'] = max(len(v) for v in out.values())
import os; stats['output_bytes'] = os.path.getsize(out_path)
for k, v in stats.items(): print(f'{k}: {v}')
