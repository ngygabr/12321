#!/usr/bin/env python3
"""12321: build the deployable index.html from the English page and its translations.
The page ships the English document as one string plus, per extra language, a compact list of edits (position, length, new text).
A small loader at the top reads the saved language (localStorage '12321.lang', default English), applies that language's edits and writes the document.
usage: assemble.py <en.html> <out index.html> [<lang>=<translated.html> ...]   e.g.  assemble.py en.html index.html hu=hu.html"""
import sys, json, re, difflib, bisect

en_path, out_path = sys.argv[1:3]
langs = dict(a.split('=', 1) for a in sys.argv[3:])
EN = open(en_path, encoding='utf-8').read()

def u16(s):
    """offsets in UTF-16 code units (JavaScript string indices) for every Python index"""
    nb = [i for i, ch in enumerate(s) if ord(ch) > 0xFFFF]
    return lambda p: p + bisect.bisect_left(nb, p)

TOK = re.compile(r'\w+|\s+|.', re.S)
def edits(A, B):
    """(pos, dellen, ins) in Python indices of A, so that applying them to A gives B"""
    out = []
    la, lb = A.splitlines(keepends=True), B.splitlines(keepends=True)
    oa = [0]
    for l in la: oa.append(oa[-1] + len(l))
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        sa, sb = ''.join(la[i1:i2]), ''.join(lb[j1:j2])
        base = oa[i1]
        ta, tb = TOK.findall(sa), TOK.findall(sb)
        pa = [0]
        for t in ta: pa.append(pa[-1] + len(t))
        for tg, a1, a2, b1, b2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
            if tg == 'equal': continue
            out.append((base + pa[a1], pa[a2] - pa[a1], ''.join(tb[b1:b2])))
    # merge edits that touch or are very close (fewer, larger edits)
    m = []
    for e in out:
        if m and e[0] - (m[-1][0] + m[-1][1]) <= 8:
            p, d, ins = m[-1]
            gap = A[p + d:e[0]]
            m[-1] = (p, e[0] + e[1] - p, ins + gap + e[2])
        else:
            m.append(e)
    return m

def apply(A, E):
    o, p = [], 0
    for pos, d, ins in E:
        o.append(A[p:pos]); o.append(ins); p = pos + d
    o.append(A[p:])
    return ''.join(o)

def js(x):
    s = json.dumps(x, ensure_ascii=False, separators=(',', ':'))
    return s.replace('</', '<\\/').replace('<!--', '<\\!--').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')

conv = u16(EN)
E = {}
for lg, path in langs.items():
    T = open(path, encoding='utf-8').read()
    ed = edits(EN, T)
    assert apply(EN, ed) == T, lg
    flat = []
    for pos, d, ins in ed:
        flat += [conv(pos), conv(pos + d) - conv(pos), ins]
    E[lg] = flat
    print(f'{lg}: {len(ed)} edits, {sum(len(x[2]) for x in ed)} chars inserted')

LOADER = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<!-- Link previews (Reddit, Facebook, Discord, Messenger, X ...). Crawlers do not run JavaScript, so these tags must be here in the static page, not in the game. English only. -->
<meta name="description" content="Take turns swapping two tiles to build a road across the board. Play against the computer or a friend. Create your own computer opponent. Free, no registration, in your browser.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="12321">
<meta property="og:title" content="12321">
<meta property="og:description" content="Take turns swapping two tiles to build a road across the board. Play against the computer or a friend. Create your own computer opponent. Free, no registration, in your browser.">
<meta property="og:url" content="https://12321.web.app/">
<meta property="og:image" content="https://12321.web.app/og.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="12321: Swap numbers. Build the road.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="12321">
<meta name="twitter:description" content="Take turns swapping two tiles to build a road across the board. Play against the computer or a friend. Create your own computer opponent. Free, no registration, in your browser.">
<meta name="twitter:image" content="https://12321.web.app/og.png">
<script>
/* 12321 language loader. The game below is the English page (D); each other language is a list of edits [position, length, new text, ...] on it.
   The chosen language (Settings, saved as '12321.lang', default English) is applied here, then the page is written. Built by assemble.py. */
(function(){
var D=__D__;
var E=__E__;
var l='en';try{l=localStorage.getItem('12321.lang')||'en'}catch(e){}
var e=E[l],d=D;
if(e){var o=[],p=0;for(var i=0;i<e.length;i+=3){o.push(D.slice(p,e[i]),e[i+2]);p=e[i]+e[i+1]}o.push(D.slice(p));d=o.join('')}else l='en';
document.documentElement.lang=l;
document.write(d);
})();
</script>
</head><body></body></html>
"""
page = LOADER.replace('__E__', js(E)).replace('__D__', js(EN))
open(out_path, 'w', encoding='utf-8').write(page)
print('wrote', out_path, len(page.encode('utf-8')), 'bytes')
