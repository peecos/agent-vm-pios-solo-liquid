#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Render the committed public master; --check detects a stale projection."""
import argparse
import hashlib
from pathlib import Path
import markdown

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
source = (root / 'SPECIFICATION.md').read_text()
md = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc'])
body = md.convert(source)
sha = hashlib.sha256(source.encode()).hexdigest()
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="source-sha256" content="{sha}"><title>Agent VM Starter — peecos</title>
<style>:root{{color-scheme:light}}*{{box-sizing:border-box}}body{{margin:0;overflow-wrap:anywhere;background:#f8faf9;color:#203331;font:17px/1.65 system-ui,sans-serif}}main{{max-width:980px;margin:auto;padding:36px 24px 80px}}a{{color:#126c63}}h1,h2,h3{{line-height:1.2}}h2{{margin-top:2.4em}}nav{{border:1px solid #cadbd5;border-radius:12px;padding:16px 24px;background:white}}table{{display:block;overflow-x:auto;border-collapse:collapse;margin:24px 0;font-size:.93rem}}td,th{{padding:10px;border:1px solid #cadbd5;text-align:left;vertical-align:top}}th{{background:#edf4f1}}pre{{overflow:auto;background:#eef3f1;padding:18px}}code{{overflow-wrap:anywhere}}footer{{margin-top:48px;border-top:1px solid #cadbd5;padding-top:18px;font-size:.9rem}}</style></head>
<body><main><p><a href="https://www.peecos.org/">peecos</a> · Independent agent workspace · Documentation release</p>
<nav aria-label="Contents">{md.toc}</nav>{body}
<footer>Canonical authoring source: SPECIFICATION.md. <a href="https://github.com/peecos/agent-vm-starter">Repository</a> · Valto Loikkanen · CC BY 4.0 · AI-assisted documentation. No accepted runtime or image is implied.</footer>
</main></body></html>
'''
target = root / 'index.html'
if args.check:
    if not target.exists() or target.read_text() != page:
        raise SystemExit('Generated index.html differs; run scripts/render.py')
    print('Generated master matches source')
else:
    target.write_text(page)
    print('Rendered index.html from SPECIFICATION.md')
