#!/bin/sh
# One .zip per skill in dist/, each holding the skill's folder, as Ombro's
# "Add from a file" and `ombro skills add <file>.zip` expect.
set -eu
SCRIPTS=$(cd "$(dirname "$0")" && pwd)
cd "$SCRIPTS/../skills"
mkdir -p ../dist
rm -f ../dist/*.zip
for d in */; do
  d=${d%/}
  [ -f "$d/SKILL.md" ] || continue
  zip -qr -X "../dist/$d.zip" "$d" -x "*.DS_Store"
  echo "dist/$d.zip"
done

# The index the app reads to list the skills: titles, summaries, versions and each zip's sha256.
python3 "$SCRIPTS/skills_index.py"
