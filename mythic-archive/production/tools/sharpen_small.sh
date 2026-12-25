#!/bin/bash
# Upscale every PNG in images/ that is under 2700px wide to 2720px.
# Originals are kept in ref/orig/. Prints EXITED when done.
# Run from the film folder: bash ../../tools/sharpen_small.sh > ../../sharpen.log 2>&1 &
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJ="$HERE/../projects/001-nymeria"
ORIG="$HERE/../../ref/orig"
mkdir -p "$ORIG"
for f in "$PROJ"/images/*.png; do
  [ -e "$f" ] || continue
  w=$(python3 -c "from PIL import Image; print(Image.open('$f').size[0])")
  if [ "$w" -lt 2700 ]; then
    cp "$f" "$ORIG/$(basename "$f")"
    python3 "$HERE/upscale.py" "$f" "$f.tmp" && mv "$f.tmp" "$f"
  fi
done
echo EXITED
