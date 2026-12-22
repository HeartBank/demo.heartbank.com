#!/usr/bin/env python3
"""The link-preview card (og.png, 1200x630), drawn from the same gift, fonts and purple as the boards.   python3 build-og.py"""
import io, os, runpy, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); B = runpy.run_path(os.path.join(HERE, "build-boards.py"))
page = ('<!doctype html><html data-theme="light"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600&family=IBM+Plex+Sans:wght@400;600&display=swap"><style>%s'
        'html,body{width:1200px;height:630px;overflow:hidden}.c{display:flex;align-items:center;gap:56px;height:630px;padding:0 80px}.c h1{font-size:84px;line-height:1.02;letter-spacing:-.03em;margin:26px 0 20px}.c p{font-size:30px;line-height:1.4;color:var(--ink-dim)}.c .art{margin:0;flex:none}.c header{padding:0;min-height:0}.c .wordmark{font-size:34px}</style></head><body><div class="c"><div>%s<h1>Gift labels that open.</h1><p>B-Stamp™ drawings</p></div>%s</div></body></html>'
        % (B["css"](), B["head"](B["mk"]("en"), "none"), B["gift"](470)))
with tempfile.TemporaryDirectory() as tmp:
    src, out = os.path.join(tmp, "card.html"), os.path.join(HERE, "og.png"); io.open(src, "w", encoding="utf-8").write(page)
    subprocess.run([B["CHROME"], "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1200,730", "--virtual-time-budget=6000", "--screenshot=" + out, "file://" + src], check=True, capture_output=True)
    subprocess.run(["magick", out, "-crop", "1200x630+0+0", "+repage", "-strip", out], check=True)
print("og.png %d bytes" % os.path.getsize(out))
