#!/bin/zsh
# The twelve sample codes on the drawn sheets. Each address says SAMPLE and opens nothing. Run: zsh scripts/codes.sh
cd "${0:A:h}/.."
A=(2A 3B 4C 5D 6E 7F 2G 3H 4J 5K 6M 7N)
for i in {1..12}; do node --experimental-strip-types scripts/bqr-svg.mjs "HTTPS://B.333.ECO/SAMPLE${A[$i]}WXYZ23QRSTUVABCDEF" heartbank.com 320 2>/dev/null > codes/$i.svg & done; wait
