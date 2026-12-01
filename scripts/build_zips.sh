#!/bin/sh
# One .zip per skill in dist/, each holding the skill's folder, as Ombro's
# "Add from a file" and `ombro skills add <file>.zip` expect.
set -eu
cd "$(dirname "$0")/../skills"
mkdir -p ../dist
rm -f ../dist/*.zip
for d in */; do
  d=${d%/}
  [ -f "$d/SKILL.md" ] || continue
  zip -qr -X "../dist/$d.zip" "$d" -x "*.DS_Store"
  echo "dist/$d.zip"
done
