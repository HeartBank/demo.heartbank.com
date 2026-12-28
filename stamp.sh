#!/bin/sh
# Write provenance into the generated PNGs (drawn by this repo's own code, no AI picture). Run after build-icons.py or build-og.py.
cd "$(dirname "$0")"; S="$HOME/Desktop/MA/.claude/skills/media/scripts/stamp.py"
for f in favicon-96x96.png apple-touch-icon.png icon-192.png icon-512.png og.png; do
  case "$(basename "$f")" in og*) K=composite; W="in this file's own label"; N="Drawn by code that AI wrote.";; *) K=drawn; W=https://demo.heartbank.com/; N="Drawn by this site's own code; no AI picture.";; esac
  python3 "$S" "$f" --source $K --rights reserved --credit "HeartBank®" --depicts "no identifiable person" --consent n/a --disclosure "$W" --register M-0075 --note "$N" >/dev/null || exit 1
done; echo "5 pictures stamped"
