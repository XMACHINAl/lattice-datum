#!/usr/bin/env python3
"""data/*.json.gz -> data/js/<name>.js so index.html also works when opened straight from disk (file://).

Browsers block fetch() on file:// pages, but <script src> still loads. Each bundle just stores the gzip bytes
as base64:  window.__BI_DATA=window.__BI_DATA||{};__BI_DATA['<name>']='<base64>';
index.html decodes and gunzips it exactly like a fetched .json.gz. Re-run after any other build script.
Run from the project root:  python3 src/build_bundles.py
"""
import base64, glob, os

os.makedirs("data/js", exist_ok=True)
for old in glob.glob("data/js/*.js"):
    os.remove(old)
for gz in sorted(glob.glob("data/*.json.gz")):
    name = os.path.basename(gz)[:-len(".json.gz")]
    b64 = base64.b64encode(open(gz, "rb").read()).decode("ascii")
    with open(f"data/js/{name}.js", "w", encoding="ascii") as f:
        f.write(f"window.__BI_DATA=window.__BI_DATA||{{}};__BI_DATA['{name}']='{b64}';\n")
    print(f"data/js/{name}.js {os.path.getsize(f'data/js/{name}.js') / 1e6:.2f} MB")
