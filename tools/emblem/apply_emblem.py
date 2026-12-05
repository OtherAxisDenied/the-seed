"""Rebuild the emblem in place in both sites.

    python3 tools/emblem/apply_emblem.py

Regenerates, from emblem_kw.py and kingwen.json, the twelve hour marks, the King Wen
hexagram ring with its 384 line ticks and 64 hexagram ticks, the timewave compression
(two dashed rings and the faint spiral), the emblem's aria-label, and the timewave player
script, in every page that carries the emblem. It is idempotent: running it again on an
up-to-date tree changes nothing. It never adds a 60-tick dial or Fu Xi order, and it
checks the King Wen order of the result.
"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import emblem_kw as K

PAGES = ['terence-mckenna-site/index.html', 'the-seed-site/index.html', 'the-seed-site/mandalas/the-seed-logo.html']
JS_START = '\n// Timewave compression'
JS_END = '\n})();\n'

def check_king_wen(s):
    m = re.search(r'<path class="hex-glyphs" d="([^"]*)"/>', s); assert m
    assert m.group(1) == re.search(r'<path class="hex-glyphs" d="([^"]*)"/>', K.hexring_svg()).group(1)
    assert 'class="hourmarks"' in s and s.count('class="yao-ticks"') == 1

changed = 0
for rel in PAGES:
    p = ROOT / rel; s = p.read_text(encoding='utf-8'); o = s
    s = re.sub(r'<g class="hourmarks"[^>]*><path d="[^"]*"/></g>', lambda m: K.hourmarks_svg(), s, count=1)
    s = re.sub(r'<g class="hexring"[^>]*>(?:<path[^>]*/>)+</g>', lambda m: K.hexring_svg(), s, count=1)
    s = re.sub(r'<g class="timewave".*?</g></g>\n', lambda m: K.timewave_svg(), s, count=1, flags=re.S)
    s = re.sub(r'aria-label="A ring of twelve rainbow stars[^"]*"', lambda m: 'aria-label="' + K.ARIA + '"', s, count=1)
    a = s.find(JS_START)
    if a >= 0:
        b = s.index(JS_END, a) + len(JS_END)
        s = s[:a] + K.TIMEWAVE_JS + s[b:]
    check_king_wen(s)
    if s != o:
        p.write_text(s, encoding='utf-8'); changed += 1; print('updated', rel)
print('pages checked:', len(PAGES), 'changed:', changed)
