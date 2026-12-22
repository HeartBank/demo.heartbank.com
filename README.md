# demo.heartbank.com

Drawings of the B-Stamp™ screens: scanning one, writing on it, printing a sheet at home, having some mailed. English and Khmer, with a few in dark. Nothing here is the real site, and nothing charges anybody.

**Front door:** <https://demo.heartbank.com/> · **The wall** (every screen at once): <https://demo.heartbank.com/wall.html>

## Rebuild

```sh
npm install                                          # the encoder the code recipe checks itself against
zsh scripts/codes.sh                                 # codes/*.svg, the twelve sample codes (they open nothing)
python3 build-boards.py                              # the boards + board.css + canvas.json; measures each board and prints layout faults
python3 build-icons.py && python3 build-og.py && sh stamp.sh   # icons, manifest, preview card
python3 build-index.py && python3 build-wall.py      # the front door and the wall, from canvas.json
node scripts/check-brand.mjs                         # the vendored brand layer still matches brand.lock
```

Never hand-edit a generated file (the boards, `index.html`, `wall.html`, `board.css`, `canvas.json`). Words live in `words.py`, drawings in `build-boards.py`, styles in `board.base.css`.

`build-boards.py` fails a board for text under 4.5:1 contrast, a button that melts into the page, a tap target under 44 px, a field under 16 px, or anything past the screen's edge.

The purple is read from the code recipe's own ink, so the screens and the printed labels cannot differ. The Khmer is our draft until a native reader approves it, and every Khmer screen says so. Names and pictures are made up. Once the real site is live, the site is the record and these drawings are dated.
