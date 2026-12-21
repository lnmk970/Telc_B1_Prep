#!/usr/bin/env python3
"""Adds <script src=".../dict.js" defer> (B1 dictionary (select text, add word, book button)) to every page in docs/ except the Tag60 iframe wrappers.
Safe to re-run (marker). Run after regenerating pages, together with scripts/homebtn/add.py."""
import os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs')
MARK = '<!--dict-->'
added = skipped = 0
for dp, dn, fn in os.walk(ROOT):
    for f in fn:
        if not f.endswith('.html'): continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, ROOT).replace('\\', '/')
        if rel.startswith('Tag60/') or rel == 'Sprechen/themen/index.html': skipped += 1; continue
        h = open(p, encoding='utf-8').read()
        if MARK in h or '</body>' not in h: skipped += 1; continue
        up = '../' * rel.count('/')
        tag = MARK + '<script src="%sdict.js" defer></script>' % up
        i = h.rindex('</body>')
        open(p, 'w', encoding='utf-8', newline='').write(h[:i] + tag + h[i:])
        added += 1
print('dict: added %d skipped %d' % (added, skipped))
