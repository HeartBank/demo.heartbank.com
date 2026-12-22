#!/usr/bin/env python3
"""Draw every board (English, Khmer, and a dark pass) and canvas.json. Never hand-edit the output.

    python3 build-boards.py            # draws, then measures each board's height in headless Chrome
"""
import functools, http.server, io, json, os, re, subprocess, threading
from brand import EMBLEM, tok
from words import W

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# This surface's own colors. ACCENT is not a choice: it is the ink the B-QR recipe draws a heartbank.com code in (codes/1.svg).
_inks = [c for c in re.findall(r'fill="(#[0-9a-f]{6})"', io.open(os.path.join(HERE, "codes", "1.svg")).read()) if c != "#ffffff"]
ACCENT = max(set(_inks), key=_inks.count)
ACCENT_D = "#c9a6ec"                                              # the same purple, lifted for a dark ground
LAYERS = [("#3b1759", "#f7effd"), ("#7a41ae", "#ffffff"), ("#e4d3f4", "#2c1245"), (None, None)]   # wrapping paper, dark to light
KRAFT, KRAFT2, KRAFT3, CREAM = "#d8b07c", "#c79a62", "#e6c79b", "#fff7ea"                          # the gift box

def css():
    g = lambda p: ";".join("--%s:%s" % (k, tok("%s-%s" % (p, k))) for k in ("bg", "surface", "surface-2", "line", "line-strong", "ink", "ink-dim", "ink-faint"))
    root = (':root{%s;--accent:%s;--accent-ink:#fff;--danger:#b3261e;--wash:color-mix(in oklab,%s 9%%,%s);--font-display:"Newsreader",Georgia,serif;'
            '--font-text:"IBM Plex Sans",system-ui,sans-serif;--font-khmer:"Noto Sans Khmer","Khmer Sangam MN",sans-serif;color-scheme:light}\n'
            '[data-theme=dark]{%s;--accent:%s;--accent-ink:#1d0b2e;--danger:#ff8a80;--wash:color-mix(in oklab,%s 14%%,%s);color-scheme:dark}\n'
            % (g("l"), ACCENT, ACCENT, tok("l-bg"), g("d"), ACCENT_D, ACCENT_D, tok("d-bg")))
    return root + io.open(os.path.join(HERE, "board.base.css"), encoding="utf-8").read()

# ---------------------------------------------------------------- drawing
def heart(cx, cy, w, fill="var(--accent)", extra=""):
    """The B-Emblem, centered on its measured box (brand.json mark.geometry). Never a stock heart."""
    k = w / 18.0828
    return '<path transform="translate(%.1f %.1f) scale(%.3f) translate(-12.7237 -11.2776)" d="%s" fill="%s" %s/>' % (cx, cy, k, EMBLEM, fill, extra)
def label(cx, cy, w, rot=0):
    """A small B-Stamp: white heart, purple edge, a hint of a code. The real one is codes/*.svg."""
    k = w / 18.0828
    q = "".join('<rect x="%.2f" y="%.2f" width="2.4" height="2.4" rx=".3" fill="none" stroke="%s" stroke-width=".9"/>' % (x, y, ACCENT) for x, y in ((5.6, 9.4), (11.4, 9.4), (5.6, 15.2)))
    q += "".join('<rect x="%.2f" y="%.2f" width="1.1" height="1.1" fill="%s"/>' % (x, y, ACCENT) for x, y in ((9.2, 9.6), (9.4, 12.2), (6.2, 13), (11.6, 13.2), (13, 15), (11.2, 16.4), (13.4, 17), (9, 15.2), (8.9, 17.2)))
    return ('<g transform="translate(%.1f %.1f) rotate(%s) scale(%.3f) translate(-12.7237 -11.2776)"><path d="%s" fill="#fff" stroke="%s" stroke-width=".9"/>%s</g>' % (cx, cy, rot, k, EMBLEM, ACCENT, q))
def gift(w=240, stamp=True, lid=0):
    """A kraft-paper box tied with ribbon, the stamp on its front. lid > 0 lifts the lid and lets light out."""
    s = ['<svg class="art" width="%d" height="%d" viewBox="0 0 240 200" aria-hidden="true">' % (w, w * 200 / 240)]
    s.append('<ellipse cx="120" cy="186" rx="92" ry="8" fill="var(--ink)" opacity=".10"/>')
    if lid: s.append('<path d="M50 84 L30 20 L210 20 L190 84 Z" fill="var(--accent)" opacity=".16"/>')
    s.append('<path d="M44 84h152v96a6 6 0 0 1-6 6H50a6 6 0 0 1-6-6z" fill="%s"/><path d="M152 84h44v96a6 6 0 0 1-6 6h-38z" fill="%s"/>' % (KRAFT, KRAFT2))
    s.append('<path d="M66 84h16v102H66z" fill="%s"/>' % CREAM)
    s.append('<g transform="translate(0 %d) rotate(%s 40 80)">' % (-lid, -9 if lid else 0))
    s.append('<path d="M36 58a5 5 0 0 1 5-5h158a5 5 0 0 1 5 5v26a4 4 0 0 1-4 4H40a4 4 0 0 1-4-4z" fill="%s"/><path d="M152 53h47a5 5 0 0 1 5 5v26a4 4 0 0 1-4 4h-48z" fill="%s"/><path d="M66 53h16v35H66z" fill="#fff"/>' % (KRAFT3, KRAFT))
    s.append('<path d="M74 52C52 22 30 34 40 46c6 7 22 7 34 6zM74 52c22-30 44-18 34-6-6 7-22 7-34 6z" fill="%s" stroke="%s" stroke-width="2"/><circle cx="74" cy="51" r="6" fill="#fff" stroke="%s" stroke-width="2"/></g>' % (CREAM, KRAFT2, KRAFT2))
    if stamp: s.append(label(136, 136, 62, -4))
    return "".join(s) + "</svg>"
def phone(x, y, h, inner, rot=0):
    w = h * .5
    return ('<g transform="translate(%s %s) rotate(%s)"><rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="var(--ink)"/><rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="var(--bg)"/>%s</g>'
            % (x, y, rot, -w/2, -h/2, w, h, w*.16, -w/2+w*.06, -h/2+w*.06, w*.88, h-w*.12, w*.11, inner))
def spot(kind, w=104):
    s = '<svg width="%d" height="%d" viewBox="0 0 104 88" aria-hidden="true"><rect width="104" height="88" rx="14" fill="var(--wash)"/>' % (w, w * 88 / 104)
    if kind == 1:
        s += label(34, 52, 40, -6) + phone(72, 42, 62, '<rect x="-9" y="-16" width="18" height="18" rx="9" fill="var(--accent)"/><path d="M-9 10h18M-9 16h11" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/>', 6)
    elif kind == 2:
        s += '<g transform="translate(6 2) scale(.385)">' + re.sub(r'^<svg[^>]*>|</svg>$', '', gift()) + '</g>'
    else:
        s += phone(52, 44, 72, heart(0, -14, 17) + '<path d="M-10 6h20M-10 13h20M-10 20h12" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/>')
    return s + "</svg>"
def shoes():
    def one(x, y): return ('<g transform="translate(%d %d)"><path d="M0 40V14c8 6 20 4 24-6l26 18c8 5 26 4 30 14v6H0z" fill="#fff"/><path d="M0 42h80v7a4 4 0 0 1-4 4H4a4 4 0 0 1-4-4z" fill="#7a41ae"/><path d="M28 14l-8 9M36 20l-8 9M44 26l-7 8" stroke="#7a41ae" stroke-width="3" stroke-linecap="round"/></g>' % (x, y))
    return '<svg viewBox="0 0 170 170" aria-hidden="true"><rect width="170" height="170" fill="#e9bf7a"/><path d="M0 118h170v52H0z" fill="#d8a75c"/>%s%s</svg>' % (one(22, 62), one(66, 92))
def road():
    return ('<svg viewBox="0 0 170 170" aria-hidden="true"><rect width="170" height="170" fill="#a9d3dc"/><circle cx="132" cy="38" r="16" fill="#fbe3a1"/><path d="M0 96c40-22 70-18 100-6s50 6 70-4v84H0z" fill="#6fa26b"/><path d="M62 170c10-34 24-54 34-72l10 2c0 22 8 44 22 70z" fill="#ecd9b4"/>'
            '<g><circle cx="84" cy="96" r="7" fill="#7a4b32"/><path d="M75 128c0-16 3-23 9-23s9 7 9 23z" fill="#7a41ae"/><circle cx="104" cy="103" r="6" fill="#7a4b32"/><path d="M97 129c0-13 2-19 7-19s7 6 7 19z" fill="#e8744f"/></g></svg>')
def clip():
    return ('<svg viewBox="0 0 350 197" aria-hidden="true"><rect width="350" height="197" fill="#f0b996"/><path d="M0 150h350v47H0z" fill="#b8754f"/><rect x="30" y="24" width="86" height="70" rx="4" fill="#cfe6ee"/><path d="M73 24v70M30 59h86" stroke="#fff" stroke-width="5"/>'
            '<path d="M150 197c0-52 14-72 46-72s46 20 46 72z" fill="#3f7f78"/><circle cx="196" cy="92" r="30" fill="#8a5a3c"/><path d="M165 92c-4-46 66-46 62 0-8-18-20-24-31-24s-23 6-31 24z" fill="#231712"/><path d="M186 102c6 7 14 7 20 0" fill="none" stroke="#231712" stroke-width="3" stroke-linecap="round"/></svg>')
def wave(n=30, h=26, on=1.0):
    hs = [.3,.55,.8,.5,.95,.6,.35,.7,1,.65,.4,.75,.5,.9,.6,.3,.5,.85,.45,.7,.95,.55,.35,.6,.8,.5,.3,.65,.4,.25]
    return '<svg width="100%%" height="%d" viewBox="0 0 %d %d" preserveAspectRatio="none" aria-hidden="true">%s</svg>' % (h, n*6, h, "".join('<rect x="%d" y="%.1f" width="3" height="%.1f" rx="1.5" fill="var(--accent)" opacity="%s"/>' % (i*6, h/2 - h*hs[i%30]/2, h*hs[i%30], 1 if i < n*on else .35) for i in range(n)))
def ico(d, s=24, sw=2): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % (s, s, sw, d)
PLAY = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12-7.5a1 1 0 0 0 0-1.72l-12-7.5A1 1 0 0 0 7 4.5z" fill="currentColor"/></svg>'
I_SHARE, I_MIC, I_BELL = "M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6", "M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11v1a7 7 0 0 0 14 0v-1M12 19v3", "M6 9a6 6 0 0 1 12 0c0 6 2 8 2 8H4s2-2 2-8M10 21h4"
I_GEAR = "M4 7h10M18 7h2M4 17h2M10 17h10M14 7a2 2 0 1 0 4 0 2 2 0 1 0-4 0M6 17a2 2 0 1 0 4 0 2 2 0 1 0-4 0"
I_CHECK, I_PEN, I_PIC = "M5 12.5l4.5 4.5L19 7.5", "M4 20l1-5L16 4l4 4L9 19z", "M4 5h16v14H4zM4 16l5-5 4 4 3-3 4 4M15 9h.01"

# ---------------------------------------------------------------- frames
def mk(lang):
    i = 1 if lang == "km" else 0
    def t(k, *a):
        s = W[k][i]; s = s % a if a else s
        return re.sub("℠", '<small style="font-size:.7em">℠</small>', s)
    t.lang = lang
    return t
def head(t, right="seg"):
    logo = '<span class="wordmark" role="img" aria-label="HeartBank®">Heart<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="%s"/></svg>ank<sup>®</sup></span>' % EMBLEM
    seg = '<span class="seg"><span%s>EN</span><span%s>ខ្មែរ</span></span>' % (' class="on"' if t.lang == "en" else "", ' class="on"' if t.lang == "km" else "")
    r = {"seg": seg, "share": seg + '<span class="ic" role="img" aria-label="%s">%s</span>' % (t("share"), ico(I_SHARE, 22)),
         "me": '<span class="ic">%s</span><span class="ic">%s</span>' % (ico(I_BELL, 22), ico(I_GEAR, 22)), "none": ""}[right]
    return '<header>%s<span class="tools">%s</span></header>%s' % (logo, r, '<span class="kmd">%s</span>' % t("draft") if t.lang == "km" else "")
def foot(t, site="t", counted=False, report=False):
    links = ([t("report")] if report else []) + [t("terms"), t("privacy")]
    return ('<footer><div class="ls">%s</div><p>%s %s %s</p><div class="r"><span>%s · %s</span><span class="seg"><span class="on">%s</span><span>%s</span><span>%s</span></span></div></footer>'
            % ("".join("<span>%s</span>" % x for x in links), t("disc1"), t("disc_" + site), t("count" if counted else "nocount"), t("founder"), t("ceo"), t("auto"), t("light"), t("dark")))
def pg(t, body, right="seg", cls="", **f): return '<div class="app">%s<main class="%s">%s</main>%s</div>' % (head(t, right), cls, body, foot(t, **f))
def btn(x, cls=""): return '<button class="btn %s">%s</button>' % (cls, x)
def H(x): return "<h1>%s</h1>" % x
def P(x): return '<p class="p">%s</p>' % x
def F(x, st=""): return '<p class="fine" style="%s">%s</p>' % (st, x)
def push(*x): return '<div class="stack push">%s</div>' % "".join(x)
def ch(x, on=False, kind="dot"): return '<div class="choice%s"><span class="%s">%s</span><span>%s</span></div>' % (" on" if on else "", kind, ico(I_CHECK, 16, 3) if kind == "box" and on else "", x)
def step(t, n): return '<p class="stepn">%s</p>' % (t("step", n) if t.lang == "en" else t("step").replace("%d", "១២៣៤"[n-1]))
def names(t, f=None, d=None): return "<dl><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl>" % (t("from"), f or t("mom"), t("for"), d or t("dara"))
def player(t, k="voice", dur="0:42"): return '<div class="play"><span class="pb">%s</span><div class="t"><span>%s</span><b>%s</b>%s</div></div>' % (PLAY, dur, t(k), wave(30, 24, 0))
def simple(t, art, h, *rest, **f): return pg(t, art + H(t(h)) + "".join(rest), cls="center", **f)

def lock_art(t):   # the box tied shut: no clock, no padlock
    return gift(230)
def blankmark(color="var(--line-strong)"):
    return '<svg class="art" width="150" height="150" viewBox="0 0 150 150" aria-hidden="true">%s</svg>' % heart(75, 75, 112, "none", 'stroke="%s" stroke-width=".55"' % color)

B = {}
def board(id, title, page, w=390, dark=False):
    def d(fn): B[id] = dict(title=title, page=page, w=w, dark=dark, fn=fn); return fn
    return d

# ---- scanning the stamp
board("G1", "Scan: a blank stamp", "scan", dark=True)(lambda t: simple(t, gift(), "g1h", P(t("g1p")), push(btn(t("g1b")), F(t("g1f")))))
board("G2", "Scan: not ready yet", "scan")(lambda t: simple(t, gift(), "g2h", P(t("g2p")), push(F(t("g2f")))))
board("G3", "Scan: one part opens later", "scan")(lambda t: pg(t, '<div class="gift">%s</div>%s<div class="note" style="margin-top:20px"><b>%s</b>%s</div>%s%s' % (names(t), H(t("g3h")), t("g3s"), t("g3d"), F(t("g3p"), "margin-top:14px"), gift(220)), report=True))
board("G4", "Scan: everything opens later", "scan")(lambda t: simple(t, lock_art(t), "g4h", P(t("g4p")), report=True))
def layer(t, n):
    bg, ink = LAYERS[n]; under = LAYERS[n+1][0] if n < 2 else tok("l-bg")
    body = ['<div class="k">%s</div><div class="big">%s</div>' % (t("from"), t("mom")), '<div class="k">%s</div><div class="big">%s</div>' % (t("for"), t("dara")), '<p class="words">%s</p>' % t("note")][n]
    fold = '<svg class="fold" width="390" height="250" viewBox="0 0 390 250" aria-hidden="true"><path d="M150 0H390V210Z" fill="%s"/><path d="M150 0L390 210C330 214 262 196 226 152C196 116 190 52 150 0Z" fill="%s" opacity=".16"/><path d="M150 0L390 210C322 200 250 168 220 128C194 92 184 40 150 0Z" fill="%s"/></svg>' % (under, "#000", ["#5a2a83", "#9560c8", "#f3e9fb"][n])
    return '<div class="layer" style="background:%s;color:%s">%s%s<div class="more">%s</div></div>' % (bg, ink, fold, body, t("tap"))
for n, x in enumerate(("who it’s from", "who it’s for", "the words")):
    board("G5%s" % "abc"[n], "Opening %d: %s" % (n + 1, x), "scan")(lambda t, n=n: layer(t, n))
def opened(t, full):
    b = '<div class="gift">%s<p class="words">%s</p>' % (names(t), t("note"))
    if full: b += player(t) + '<div class="pics"><div>%s</div><div>%s</div><div class="w">%s<span class="pb">%s</span></div></div><p class="hour">%s</p>' % (shoes(), road(), clip(), PLAY, t("hourline"))
    b += '<p class="hour">%s</p>' % t("thankyou") + '<div class="ends">%s%s</div></div>' % (btn(t("thank"), "ghost") if full else "", btn(t("keep"), "ghost"))
    return pg(t, b, report=True)
board("G6", "Open: words only, no account behind it", "scan")(lambda t: opened(t, False))
board("G7", "Open: voice, photos, a video, the hour", "scan", dark=True)(lambda t: opened(t, True))
board("G8", "Open: the giver stays unnamed", "scan")(lambda t: pg(t, '<div class="gift">%s<p class="words">%s</p><p class="hour">%s</p><div class="ends">%s</div></div>' % (names(t, t("g8from"), t("sophy")), t("g8note"), t("thankyou"), btn(t("keep"), "ghost")), report=True))
board("G9", "Scan: the giver took it back", "scan")(lambda t: simple(t, blankmark(), "g9h", P(t("g9p"))))
board("G10", "Scan: not one of ours", "scan")(lambda t: simple(t, '<svg class="art" width="150" height="150" viewBox="0 0 150 150" aria-hidden="true">%s</svg>' % label(75, 75, 118), "g10h", P(t("g10p"))))
board("G11", "Scan: no internet", "scan")(lambda t: simple(t, gift(), "g11h", P(t("g11p")), push(btn(t("retry")))))
board("G12", "Report a stamp", "scan")(lambda t: pg(t, H(t("g12h")) + '<div class="stack">%s</div><label>%s</label><textarea class="field" rows="3"></textarea>%s' % (ch(t("g12a"), True) + ch(t("g12b")) + ch(t("g12c")) + ch(t("g12d")), t("g12e"), push(btn(t("send")), F(t("g12f"))))))
board("G13", "Keep this", "scan")(lambda t: simple(t, gift(), "g13h", P(t("g13p")), push(btn(t("login")), F(t("g13f")))))

# ---- writing on it
board("W0", "Write: no stamp scanned yet", "write")(lambda t: simple(t, '<svg class="art" width="240" height="200" viewBox="0 0 240 200" aria-hidden="true">%s%s</svg>' % (label(70, 116, 92, -8), phone(168, 100, 176, '<rect x="-26" y="-30" width="52" height="52" rx="8" fill="none" stroke="var(--accent)" stroke-width="3" stroke-dasharray="14 24" stroke-dashoffset="7"/>' + heart(0, -4, 30), 7)), "w0h", P(t("w0p")), push(btn(t("w0b"), "ghost"))))
board("W1", "Write: how old are you?", "write")(lambda t: pg(t, H(t("w1h")) + '<div class="stack" style="margin-top:8px">%s</div>' % "".join('<div class="choice">%s</div>' % t(k) for k in ("u13", "a13", "a18")) + F(t("w1f"), "margin-top:14px")))
board("W2", "Write: under 13", "write")(lambda t: simple(t, gift(), "w2h", P(t("w2p")), push(btn(t("w2b")))))
board("W3", "Write 1: say it", "write", dark=True)(lambda t: pg(t, step(t, 1) + H(t("w3h")) + '<button class="mic">%s%s</button><p class="fine" style="text-align:center">%s</p><div class="pair" style="margin-top:22px">%s%s</div>%s' % (ico(I_MIC, 48, 1.7), t("sayit"), t("upto"), btn(ico(I_PEN, 20) + t("typeit"), "ghost"), btn(ico(I_PIC, 20) + t("addpics"), "ghost"), push(F(t("w3f"))))))
board("W4", "Write 1: recording", "write")(lambda t: pg(t, step(t, 1) + '<div class="center" style="display:flex;flex-direction:column">%s<p style="font:500 40px var(--font-text);font-variant-numeric:tabular-nums;margin:6px 0 24px">0:42</p>%s<button class="mic" style="margin-top:34px"><svg width="44" height="44" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="3" fill="currentColor"/></svg>%s</button></div>%s' % (H(t("w4h")), wave(30, 72), t("stop"), push(F(t("w4f"), "text-align:center")))))
board("W5", "Write 1: the message so far", "write")(lambda t: pg(t, step(t, 1) + H(t("w5h")) + player(t, "yourvoice") + '<div class="row" style="border:0;padding-top:0"><div></div><button class="sbtn">%s</button></div><div class="row"><div><b>%s</b><small>%s</small></div><button class="sbtn">%s</button></div><div class="row"><div><b>%s</b><div class="pics" style="width:150px;margin:8px 0 0"><div>%s</div><div>%s</div></div></div><button class="sbtn">%s</button></div>%s' % (t("again"), t("yournote"), t("note"), t("edit"), t("w5pics"), shoes(), road(), t("edit"), push(btn(t("next"))))))
board("W6", "Write 1: type it", "write")(lambda t: pg(t, step(t, 1) + H(t("w6h")) + '<textarea class="field" rows="9">%s</textarea>%s' % (t("note"), push(btn(t("done"))))))
board("W7", "Write 1: photos or a video", "write")(lambda t: pg(t, step(t, 1) + H(t("w7h")) + P(t("w7p")) + '<div class="pics" style="margin-top:18px"><div>%s</div><div>%s</div></div>%s' % (shoes(), road(), btn(ico(I_PIC, 20) + t("choose"), "ghost")) + F(t("w7f"), "margin-top:14px") + push(btn(t("done")))))
board("W8", "Write 1: a video over a minute", "write")(lambda t: pg(t, step(t, 1) + H(t("w8h")) + P(t("w8p")) + '<div class="pics" style="margin-top:18px"><div class="w">%s</div></div>%s' % (clip(), push(btn(t("another")), btn(t("back"), "ghost")))))
board("W9", "Write 2: the names", "write")(lambda t: pg(t, step(t, 2) + H(t("w9h")) + '<label>%s</label><input class="field" value="%s"><label>%s</label><input class="field" value="%s">%s<div class="choice" style="margin-top:18px"><span class="box"></span><span>%s</span></div>%s' % (t("w9for"), t("dara"), t("w9from"), t("mom"), F(t("w9f"), "margin-top:8px"), t("w9un"), push(btn(t("next"))))))
board("W9b", "Write 2: staying unnamed", "write")(lambda t: pg(t, step(t, 2) + H(t("w9h")) + '<label>%s</label><input class="field" value="%s">%s<label>%s</label><input class="field" value="%s">%s' % (t("w9for"), t("sophy"), '<div style="margin-top:18px">%s</div>' % ch(t("w9un"), True, "box"), t("w9say"), t("g8from"), push(btn(t("next"))))))
hr = lambda t, y: '<div class="stack" style="margin-top:20px">%s%s</div>' % (ch(t("w10y"), y), ch(t("w10n")))
board("W10", "Write 3: the hour, nothing picked for you", "write")(lambda t: pg(t, step(t, 3) + H(t("w10h")) + P(t("w10p")) + hr(t, False) + F(t("w10f"), "margin-top:16px") + push(btn(t("next")))))
board("W11", "Write 3: the hour, added", "write")(lambda t: pg(t, step(t, 3) + H(t("w10h")) + P(t("w10p")) + hr(t, True) + '<p class="lab" style="margin-top:22px">%s</p><p class="hour" style="border:0;padding:0">%s</p>' % (t("w11s"), t("hourline")) + push(btn(t("next")))))
board("W12", "Write 4: the day", "write")(lambda t: pg(t, step(t, 4) + H(t("w12h")) + '<div class="stack" style="margin-top:8px">%s%s</div><div class="field" style="margin-top:10px">%s</div><p class="lab" style="margin-top:22px">%s</p><div class="stack">%s</div>%s' % (ch(t("w12a")), ch(t("w12b"), True), t("day"), t("w12c"), ch(t("w9from"), False, "box") + ch(t("w9for"), False, "box") + ch(t("g3s"), True, "box"), push(btn(t("next"))))))
board("W13", "Write: finish", "write")(lambda t: pg(t, H(t("w13h")) + '<div class="gift" style="box-shadow:inset 0 0 0 1px var(--line-strong);border-radius:18px;padding:16px 18px 4px;margin-top:6px">%s<p class="words" style="font-size:20px;line-height:1.5;margin:14px 0 16px">%s</p>%s<p class="fine" style="margin:0 0 12px">%s</p></div>%s' % (names(t), t("note"), player(t, "yourvoice"), t("hourline"), push(F(t("w13f")), btn(t("finish")), btn(t("back"), "ghost")))))
board("W14", "Write: it’s ready", "write", dark=True)(lambda t: simple(t, gift(260), "w14h", P(t("w14p")), push('<h2 style="margin:0">%s</h2>' % t("w14s"), btn(t("w14a"), "ghost"), '<span class="link" style="justify-content:center">%s</span>' % t("w14b"))))

# ---- my stamps
tabs = lambda t, on: H(t("m1h")) + '<div class="tabs"><span%s>%s</span><span%s>%s</span></div>' % (' class="on"' if on == 0 else "", t("wrote"), ' class="on"' if on else "", t("kept"))
rw = lambda t, n, s, b: '<div class="row"><div><b>%s</b><small>%s</small></div><button class="sbtn">%s</button></div>' % (n, s, b)
f_ = lambda t, n: "%s %s" % (t("for"), t(n)); fr = lambda t, n: "%s %s" % (t("from"), t(n))
m1 = lambda t: '<div class="app rel">%s<main>%s</main></div>' % (head(t, "me"), tabs(t, 0) + rw(t, f_(t, "dara"), t("m1a"), t("takeback")) + rw(t, f_(t, "grandma"), t("m1b"), t("takeback")) + rw(t, f_(t, "teacher"), t("m1c"), t("cont")))
board("M1", "Mine: what I wrote", "mine")(lambda t: pg(t, tabs(t, 0) + rw(t, f_(t, "dara"), t("m1a"), t("takeback")) + rw(t, f_(t, "grandma"), t("m1b"), t("takeback")) + rw(t, f_(t, "teacher"), t("m1c"), t("cont")), "me"))
board("M2", "Mine: what I kept", "mine")(lambda t: pg(t, tabs(t, 1) + rw(t, fr(t, "grandpa"), t("m2a"), t("open")) + rw(t, fr(t, "mom"), t("m2b"), t("open")), "me"))
board("M3", "Mine: nothing saved", "mine")(lambda t: pg(t, tabs(t, 0) + '<div style="margin-top:28px">%s%s</div>' % (P(t("m3p")), btn(t("w0b"), "ghost").replace('class="btn', 'style="margin-top:20px" class="btn')), "me"))
board("M4", "Mine: take one back", "mine")(lambda t: m1(t)[:-6] + '<div class="dim"></div><div class="sheetup">%s%s%s</div></div>' % (H(t("m4h")), P(t("m4p")), '<div class="stack" style="margin-top:22px">%s%s</div>' % (btn(t("m4y"), "danger"), btn(t("m4n"), "ghost"))))

# ---- thank.heartbank.com
board("T1", "thank.heartbank.com: front page", "pages")(lambda t: simple(t, gift(270), "t1h", P(t("t1p")), push(btn(t("print")), btn(t("mail"), "ghost"), F(t("t1f"))), right="share", counted=True))
board("T2", "thank.heartbank.com/hour", "pages")(lambda t: pg(t, H(t("t2h")) + P(t("t2p")) + '<p class="hour" style="margin-top:22px">%s</p>' % t("t2q") + F(t("t2s")), counted=True))

# ---- heartbank.com
def heroart():
    return ('<svg class="heroart" viewBox="0 0 300 240" aria-hidden="true"><g transform="translate(6 34)">%s</g>%s</svg>' % (re.sub(r'^<svg[^>]*>|</svg>$', '', gift(lid=16)), phone(238, 130, 168, heart(0, -46, 26) + '<path d="M-24 -14h48M-24 0h48M-24 14h30" stroke="var(--accent)" stroke-width="5" stroke-linecap="round"/><rect x="-26" y="34" width="52" height="22" rx="11" fill="var(--accent)" opacity=".25"/>', 6)))
def home(t):
    how = "".join('<div class="c">%s<div><h2>%s</h2><p class="fine">%s</p></div></div>' % (spot(n), t("s%d" % n), t("s%dp" % n)) for n in (1, 2, 3))
    return pg(t, '<div class="hero"><div>%s%s<div class="stack doors" style="margin-top:22px">%s%s</div>%s</div>%s</div><div class="sec"><h2 style="margin-bottom:18px">%s</h2><div class="pics3">%s</div></div><div class="sec split"><h2>%s</h2>%s</div>'
              % (H(t("h1h")), P(t("h1p")), btn(t("print")), btn(t("mail"), "ghost"), F(t("h1f"), "margin-top:12px"), heroart(), t("how"), how, t("sch"), P(t("schp"))), right="share", site="h", counted=True)
board("H1", "heartbank.com: front page", "get", dark=True)(home)
board("H1D", "heartbank.com: front page, computer", "get", w=1280)(home)
tile = lambda a, b, on=False: '<div class="choice tile%s"><b>%s</b><small>%s</small></div>' % (" on" if on else "", a, b)
kw = dict(right="share", site="h", counted=True)
def thumb(): return '<div class="thumb">%s</div>' % "".join('<img alt="" src="codes/%d.svg">' % n for n in range(1, 13))
board("P1", "Print 1: choose", "get")(lambda t: pg(t, H(t("p1h")) + '<p class="lab">%s</p><div class="pair">%s%s</div><p class="lab" style="margin-top:22px">%s</p><div class="trio">%s</div>%s' % (t("paper"), ch(t("letter"), True), ch(t("a4")), t("howmany"), tile(t("n12"), t("sheet1"), True) + tile(t("n24"), t("sheet2")) + tile(t("n36"), t("sheet3")), push(btn(t("p1b")), F(t("p1f")))), **kw))
board("P2", "Print 2: making it", "get")(lambda t: pg(t, '<div style="margin:auto;text-align:center">%s<div class="dots" style="justify-content:center"><i></i><i></i><i></i></div></div>' % H(t("p2h")), **kw))
board("P3", "Print 3: ready", "get")(lambda t: pg(t, '<div style="text-align:center">%s</div>%s<div class="stack">%s%s</div><div class="note" style="margin-top:20px"><b>%s</b>%s</div><span class="link" style="margin-top:8px">%s</span>' % (H(t("p3h")), thumb(), btn(t("p3b")), btn(t("p3s"), "ghost"), t("p3n"), t("p3np"), t("p3m")), **kw))
board("P4", "Print: enough for today", "get")(lambda t: simple(t, gift(), "p4h", P(t("p4p")), push(btn(t("mail"))), **kw))
def sheet(t, w, h, name):
    top, m = 58, 48
    return ('<div class="page" style="width:%dpx;height:%dpx"><div class="t" style="top:26px"><span>%s</span><span>%s</span></div><div class="g" style="left:%dpx;right:%dpx;top:%dpx;bottom:%dpx;grid-template-rows:repeat(4,1fr)">%s</div><div class="samp">%s</div></div>'
            % (w, h, t("sh"), "heartbank.com", m, m, top, m, "".join('<div class="lbl"><img alt="" src="codes/%d.svg"><span>B-Stamp™ · %s</span></div>' % (n, t("scan")) for n in range(1, 13)), t("sample")))
board("S1", "The printed sheet, Letter", "get", w=816)(lambda t: sheet(t, 816, 1056, "Letter"))
board("S2", "The printed sheet, A4", "get", w=794)(lambda t: sheet(t, 794, 1123, "A4"))
board("O1", "Mailed 1: choose", "get")(lambda t: pg(t, H(t("o1h")) + '<div class="pair" style="margin-top:8px">%s%s</div><div class="sum"><div class="row"><span>%s</span><span>%s</span></div><div class="row"><span>%s</span><span>$___</span></div></div>%s' % (tile(t("pack1").split(" ")[-1] if t.lang == "km" else "12", t("sheet1"), True), tile("២៤" if t.lang == "km" else "24", t("sheet2")), t("o1c"), t("free"), t("o1s"), push(btn(t("o1b")), F(t("o1f")))), **kw))
board("O2", "Mailed 2: order in", "get")(lambda t: simple(t, gift(), "o2h", P(t("o2p")), push(F(t("o2f")), btn(t("print"), "ghost")), **kw))
board("O3", "Mailed: none to send right now", "get")(lambda t: simple(t, gift(), "o3h", P(t("o3p")), push(btn(t("print"))), **kw))
board("O4", "Mailed: outside the US", "get")(lambda t: simple(t, gift(), "o4h", P(t("o4p")), push(btn(t("print"))), **kw))
def mail(t, s, p, extra=""):
    lg = head(t, "none")
    return '<div class="mailbg"><div class="mailc">%s%s<p>%s</p>%s<p class="fine" style="margin-top:22px;color:#5b5766">%s</p></div></div>' % (lg, H(t(s)), t(p), extra, t("ef"))
rows = lambda t: '<div class="sum">%s</div>' % "".join('<div class="row"><span>%s</span><span>%s</span></div>' % x for x in ((t("order"), "4K7M"), (t("pack1"), t("free")), (t("o1s"), "$___"), (t("paid"), "•••• 4242")))
board("E1", "Email: receipt", "post", w=600)(lambda t: mail(t, "e1s", "e1p", rows(t)))
board("E2", "Email: in the mail", "post", w=600)(lambda t: mail(t, "e2s", "e2p", '<p style="margin-top:14px">%s</p>' % t("e2q")))
board("K1", "Packing: the list", "post")(lambda t: pg(t, H(t("k1h")) + rw(t, "4K7M", t("k1a"), t("open")) + rw(t, "4K7P", t("k1b"), t("open")) + rw(t, "4K7R", t("k1a"), t("open")), "me", site="h"))
board("K2", "Packing: one order", "post")(lambda t: pg(t, H(t("k2h", "4K7M") if t.lang == "en" else t("k2h").replace("%s", "4K7M")) + '<div class="note"><b>%s: %s</b>%s</div><p class="lab" style="margin-top:22px">%s</p><p style="font-weight:600">[ Name ]<br>[ Street ]<br>[ City, State ZIP ]</p>%s%s' % (t("k2a"), t("k1a"), t("k2b"), t("k2c"), F(t("k2f"), "margin-top:10px"), push(btn(t("k2l")), btn(t("k2d"), "ghost"))), "me", site="h"))
board("K3", "Packing: nothing to pack", "post")(lambda t: pg(t, H(t("k3h")) + P(t("k3p")), "me", site="h"))

PAGES = [("scan", "Scan and open"), ("write", "Write"), ("get", "Get stamps"), ("mine", "My stamps"), ("pages", "thank.heartbank.com"), ("post", "Email and packing")]
FONTS = "https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,600&family=IBM+Plex+Sans:wght@400;500;600&family=Noto+Sans+Khmer:wght@400;500;600&display=swap"

def html(b, lang, theme):
    from hashlib import sha256
    return ('<!doctype html>\n<html lang="%s" data-theme="%s"%s>\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=%d">\n%s<title>%s</title>\n<link rel="icon" type="image/svg+xml" href="favicon.svg">\n<link rel="stylesheet" href="%s">\n<link rel="stylesheet" href="board.css?v=%s">\n</head>\n<body>%s</body>\n</html>\n'
            % (lang, theme, ' class="wide"' if b["w"] == 1280 else "", b["w"], "".join('<meta name="%s" content="noindex,nofollow">\n' % c for c in ("googlebot", "bingbot", "slurp", "yandex")), b["title"], FONTS.replace("&", "&amp;"), sha256(css().encode()).hexdigest()[:8], b["fn"](mk(lang))))

MEASURE = """<!doctype html><body><script>
const F=%s,out={};let left=F.length;
F.forEach(([f,w])=>{const i=document.createElement('iframe');i.width=w;i.height=100;i.style.border=0;i.src=f;i.onload=async()=>{const d=i.contentDocument;await d.fonts.ready;
 const el=d.body.firstElementChild,bad=[];
 if(d.documentElement.scrollWidth>w+0.5)bad.push('wide '+d.documentElement.scrollWidth);
 d.querySelectorAll('input,textarea').forEach(x=>{if(parseFloat(i.contentWindow.getComputedStyle(x).fontSize)<16)bad.push('field<16')});
 d.querySelectorAll('button').forEach(x=>{const r=x.getBoundingClientRect();if(r.height<44)bad.push('tap '+Math.round(r.height)+' '+x.textContent.slice(0,20))});
 d.querySelectorAll('h1,p,b,button,span,dd,small').forEach(x=>{const r=x.getBoundingClientRect();if(r.width&&(r.right>w+0.5||r.left<-0.5)&&!x.closest('.samp'))bad.push('out '+x.textContent.slice(0,20))});
 // contrast: every element holding its own text, against the nearest solid ground (paper art and pictures excluded)
 const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),px=c=>{cv.clearRect(0,0,1,1);cv.fillStyle=c;cv.fillRect(0,0,1,1);return [...cv.getImageData(0,0,1,1).data]},
 lum=c=>{const l=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*l[0]+.7152*l[1]+.0722*l[2]};
 d.querySelectorAll('body *').forEach(x=>{if(x.closest('svg,.samp')||![...x.childNodes].some(n=>n.nodeType==3&&n.data.trim()))return;const g=e=>i.contentWindow.getComputedStyle(e);let e=x,b=[255,255,255,255];while(e){const c=px(g(e).backgroundColor);if(c[3]>250){b=c;break}e=e.parentElement}
  const fg=px(g(x).color),a=lum(fg),q=lum(b),k=(Math.max(a,q)+.05)/(Math.min(a,q)+.05);if(k<4.5)bad.push('contrast '+k.toFixed(1)+' '+x.textContent.trim().slice(0,18))});
 d.querySelectorAll('.btn:not(.ghost),.mic,.pb').forEach(x=>{const e=px(i.contentWindow.getComputedStyle(x).backgroundColor),b=px(i.contentWindow.getComputedStyle(d.body).backgroundColor),a=lum(e),q=lum(b);if(e[3]>250&&(Math.max(a,q)+.05)/(Math.min(a,q)+.05)<3)bad.push('button melts into the page')});
 out[f]=[Math.ceil(el.getBoundingClientRect().height),bad];if(!--left){document.body.innerHTML='<pre id=r>'+JSON.stringify(out)+'</pre>'}};document.body.append(i)});
</script>"""
def measure(files):
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_GET(self):
            if self.path == "/__m": b = (MEASURE % json.dumps(files)).encode(); self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(b)
            else: super().do_GET()
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=HERE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    for budget in (20000, 40000, 60000):      # a slow font load can outlast the first budget; never measure a half-loaded page
        d = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=%d" % budget, "--dump-dom", "http://127.0.0.1:%d/__m" % srv.server_port], capture_output=True, text=True, timeout=110).stdout
        m = re.search(r'<pre id="r">(.*?)</pre>', d, re.S)
        if m: break
    srv.shutdown()
    if not m: raise SystemExit("measuring failed: " + d[-300:])
    return json.loads(m.group(1).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&"))

def main():
    io.open(os.path.join(HERE, "board.css"), "w", encoding="utf-8").write(css())
    want, files = [], []
    for id, b in B.items():
        for sfx, lang, theme, row in (("", "en", "light", 0), ("Km", "km", "light", 1)) + ((("Dark", "en", "dark", 2),) if b["dark"] else ()):
            f = id + sfx + ".html"; io.open(os.path.join(HERE, f), "w", encoding="utf-8").write(html(b, lang, theme))
            want.append((id, f, b, row)); files.append((f, b["w"]))
    keep = {f for f, _ in files} | {"index.html", "wall.html"}
    for f in os.listdir(HERE):
        if re.fullmatch(r"[A-Z]\w*\.html", f) and f not in keep: os.remove(os.path.join(HERE, f))      # a board that no longer exists
    m = measure(files); boards, bad = [], 0
    for pid, _ in PAGES:
        mine = [x for x in want if x[2]["page"] == pid]; y = 0
        for row in (0, 1, 2):
            r = [x for x in mine if x[3] == row]; X = {}; x0 = 0
            for id, b in [(i, b) for i, b in B.items() if b["page"] == pid]: X[id] = x0; x0 += b["w"] + 80
            for k, (id, f, b, _) in enumerate(r):
                boards.append(dict(file=f, title=b["title"] + ["", " (Khmer)", " (dark)"][row], x=X[id] if row < 2 else sum(q[2]["w"] + 80 for q in r[:k]), y=y, w=b["w"], h=m[f][0], page=pid))
                if m[f][1]: bad += 1; print("  ⚠", f, m[f][1][:4])
            if r: y += max(m[f][0] for _, f, _, _ in r) + 140
    json.dump({"pages": [{"id": a, "name": n} for a, n in PAGES], "artboards": boards}, io.open(os.path.join(HERE, "canvas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%d boards drawn (%d screens), %d with a layout fault" % (len(boards), len(B), bad))
if __name__ == "__main__": main()
