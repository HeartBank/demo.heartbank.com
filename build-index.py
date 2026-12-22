#!/usr/bin/env python3
"""Generate index.html from canvas.json: the front door cannot drift from the boards.   python3 build-index.py"""
import hashlib, html, io, json, os, runpy, subprocess
from brand import EMBLEM, tok
HERE = os.path.dirname(os.path.abspath(__file__))
B = runpy.run_path(os.path.join(HERE, "build-boards.py")); ACCENT, ACCENT_D = B["ACCENT"], B["ACCENT_D"]
c = json.load(io.open(os.path.join(HERE, "canvas.json"), encoding="utf-8"))
v = lambda f: "%s?v=%s" % (f, hashlib.sha256(io.open(os.path.join(HERE, f), "rb").read()).hexdigest()[:8])
have = {b["file"]: b for b in c["artboards"]}
out = []
for p in c["pages"]:
    rows = ""
    for b in c["artboards"]:
        id = b["file"][:-5]
        if b["page"] != p["id"] or id.endswith(("Km", "Dark")): continue
        more = "".join(' <a href="%s"%s>%s</a>' % (v(id + s + ".html"), ' lang="km"' if s == "Km" else "", n) for s, n in (("Km", "ខ្មែរ"), ("Dark", "dark")) if id + s + ".html" in have)
        rows += '<li><a href="%s">%s</a><span class="m">%s%s</span></li>' % (v(b["file"]), html.escape(b["title"]), "computer " if b["w"] > 1000 else "", more)
    out.append("<h2>%s</h2><ul>%s</ul>" % (html.escape(p["name"]), rows))
D = "Screens for B-Stamp™, a gift label you scan to open. English and Khmer drawings."
page = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="googlebot" content="noindex,nofollow">
<meta name="bingbot" content="noindex,nofollow">
<meta name="slurp" content="noindex,nofollow">
<meta name="yandex" content="noindex,nofollow">
<script src="./analytics.js"></script>
<title>B-Stamp™ drawings</title>
<meta name="description" content="@DESC@">
<meta property="og:type" content="website">
<meta property="og:url" content="https://demo.heartbank.com/">
<meta property="og:site_name" content="HeartBank®">
<meta property="og:title" content="B-Stamp™ drawings">
<meta property="og:description" content="@DESC@">
<meta property="og:image" content="https://demo.heartbank.com/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A kraft-paper gift box with a purple heart-shaped B-Stamp on its front.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="B-Stamp™ drawings">
<meta name="twitter:description" content="@DESC@">
<meta name="twitter:image" content="https://demo.heartbank.com/og.png">
<meta name="theme-color" content="@ACC@">
<link rel="manifest" href="site.webmanifest">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="favicon-96x96.png">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600&amp;family=IBM+Plex+Sans:wght@400;600&amp;family=Noto+Sans+Khmer:wght@400&amp;display=swap">
<style>[hidden]{display:none!important}
:root{--bg:@L_BG@;--fg:@L_INK@;--dim:@L_INK_DIM@;--line:@L_LINE@;--acc:@ACC@;--on:#fff}
@media (prefers-color-scheme:dark){:root{--bg:@D_BG@;--fg:@D_INK@;--dim:@D_INK_DIM@;--line:@D_LINE@;--acc:@ACCD@;--on:#1d0b2e}}
*{box-sizing:border-box}body{margin:0;padding:16px 20px 64px;background:var(--bg);color:var(--fg);font:16px/1.6 "IBM Plex Sans","Noto Sans Khmer",system-ui,sans-serif}
main{max-width:40rem;margin:0 auto}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:24px}
.wm{font-weight:600;font-size:20px;letter-spacing:-.01em;--b:calc(.68em*1.1/.7534)}
.wm svg{width:var(--b);height:var(--b);color:var(--acc);margin:calc(var(--b)*-.09312) calc(var(--b)*-.09312 - 1px) calc(var(--b)*-.15333) calc(var(--b)*-.15343 + 1px)}
.wm sup{font-size:.55em;font-weight:500;vertical-align:.62em;line-height:0}
.share{display:inline-flex;align-items:center;gap:8px;min-height:44px;border:1px solid var(--line);border-radius:999px;background:none;color:var(--fg);font:inherit;font-size:14px;padding:0 16px;cursor:pointer}
h1{font:600 40px/1.1 "Newsreader",Georgia,serif;letter-spacing:-.02em;margin:0 0 12px}
h2{font:600 20px/1.3 "Newsreader",Georgia,serif;margin:36px 0 6px}
p{margin:0;color:var(--dim);max-width:34rem}
.start{display:flex;align-items:center;justify-content:center;min-height:52px;border-radius:14px;background:var(--acc);color:var(--on);font-weight:600;text-decoration:none;margin:22px 0 0;max-width:22rem}
ul{list-style:none;margin:0;padding:0}li{display:flex;justify-content:space-between;gap:16px;align-items:center;border-top:1px solid var(--line)}
li a{color:var(--fg);display:inline-flex;align-items:center;min-height:44px;text-underline-offset:3px;text-decoration-color:var(--dim)}.m{color:var(--dim);font-size:14px;white-space:nowrap}.m a{padding-left:12px}
small{display:block;margin-top:36px;color:var(--dim);font-size:14px}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:var(--fg);color:var(--bg);border-radius:999px;padding:8px 16px;font-size:14px}</style>
</head>
<body>
<main>
<div class="top"><span class="wm" role="img" aria-label="HeartBank®">Heart<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="@EMBLEM@"/></svg>ank<sup>®</sup></span><button type="button" class="share" id="share"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>Share</button></div>
<h1>B-Stamp™ drawings</h1>
<p>A B-Stamp™ is a gift label. You scan it, write on it, and stick it on a gift. The person who gets the gift scans it, and it opens. These are the screens, before anything is built.</p>
<a class="start" href="wall.html">See every screen at once</a>
@ROWS@
<small>Drawings, not the real site. They charge nobody, and the codes on the drawn sheets open nothing. The names and pictures are made up. The Khmer is our own draft until a native reader approves it. Visits are counted without cookies.</small>
</main>
<div id="toast" hidden>Link copied</div>
<script>
document.getElementById("share").addEventListener("click", async () => {
  const url = location.origin + location.pathname, text = document.querySelector('meta[name="description"]').content;
  try { if (navigator.share) { await navigator.share({ title: document.title, text, url }); return; } }
  catch (e) { if (e && e.name === "AbortError") return; }
  try { await navigator.clipboard.writeText(url); const t = document.getElementById("toast"); t.hidden = false; setTimeout(() => { t.hidden = true; }, 2200); }
  catch { window.prompt("", url); }
});
</script>
</body>
</html>
"""
for k, x in (("ROWS", "".join(out)), ("DESC", D), ("ACCD", ACCENT_D), ("ACC", ACCENT), ("EMBLEM", EMBLEM)): page = page.replace("@%s@" % k, x)
for p in "LD":
    for k in ("bg", "ink", "ink-dim", "line"): page = page.replace("@%s_%s@" % (p, k.upper().replace("-", "_")), tok("%s-%s" % (p.lower(), k)))
assert "@L_" not in page and "@D_" not in page, "unfilled brand placeholder"
io.open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html written: %d boards" % len(have))
subprocess.run(["python3", os.path.join(HERE, "stamp-analytics.py")], check=True)
