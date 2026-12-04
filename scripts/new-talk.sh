#!/usr/bin/env bash
# Create a new TU Delft talk:   ./new-talk.sh ~/Documents/Presentations/my-talk
set -euo pipefail
if [ $# -ne 1 ]; then echo "usage: $0 <new-talk-folder>"; exit 1; fi
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="$1"
if [ -e "$DEST" ]; then echo "error: $DEST already exists"; exit 1; fi
mkdir -p "$DEST/media"
cp -r "$SRC/_extensions" "$DEST/"
NAME="$(basename "$DEST")"
cp "$SRC/template.qmd" "$DEST/$NAME.qmd"
echo "Created $DEST/$NAME.qmd"
echo "Next:  cd \"$DEST\" && quarto preview $NAME.qmd"
