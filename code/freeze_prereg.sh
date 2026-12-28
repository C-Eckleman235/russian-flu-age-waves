#!/usr/bin/env bash
# Freeze a preregistration: commit it, tag it, OpenTimestamp it, log it, push it.
#
# Usage: code/freeze_prereg.sh prereg/03-levitt-replication.md
#   File name must look like prereg/NN-name.md. Creates tag prereg-name-v1
#   (or -v2, -v3... if that tag already exists, e.g. after a logged deviation).
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
FILE="${1:?usage: code/freeze_prereg.sh prereg/NN-name.md}"
[[ -f "$FILE" ]] || { echo "No such file: $FILE" >&2; exit 1; }
BASE="$(basename "$FILE" .md)"
[[ "$BASE" =~ ^([0-9]+)-(.+)$ ]] || { echo "File name must be NN-name.md" >&2; exit 1; }
ID="${BASH_REMATCH[1]}"; NAME="${BASH_REMATCH[2]}"

# Pick the next free version tag
V=1; while git rev-parse -q --verify "refs/tags/prereg-$NAME-v$V" >/dev/null; do V=$((V+1)); done
TAG="prereg-$NAME-v$V"

# 1. Commit the preregistration exactly as frozen
git add "$FILE"
git diff --cached --quiet || git commit -q -m "Prereg $ID: freeze $NAME ($TAG)" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
COMMIT="$(git rev-parse HEAD)"
SHA="$(sha256sum "$FILE" | cut -d' ' -f1)"
UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

# 2. Tag the commit; the tag message carries the hash
git tag -a "$TAG" -m "Freeze preregistration $NAME
file:   $FILE
sha256: $SHA
frozen: $UTC"

# 3. OpenTimestamp the file (sends only its hash to public calendars)
rm -f "$FILE.ots"
bash code/ots.sh stamp "$FILE"

# 4. Add a row to the register in prereg/README.md
ROW="| $ID | $NAME | \`$TAG\` | \`${COMMIT:0:10}\` | \`$SHA\` | $UTC |"
python - "$ROW" <<'PY'
import sys, pathlib
p = pathlib.Path("prereg/README.md"); row = sys.argv[1]
text = p.read_text(encoding="utf-8")
placeholder = "| — | — | — | — | — | — |"
if placeholder in text:
    text = text.replace(placeholder, row, 1)
else:
    marker = "|---|---|---|---|---|---|\n"
    i = text.index(marker) + len(marker)
    j = text.find("\n\n", i)                     # end of the table
    text = text[:j] + "\n" + row + text[j:]
p.write_text(text, encoding="utf-8", newline="\n")
PY

# 5. Commit the proof and register row, push everything
git add "$FILE.ots" prereg/README.md
git commit -q -m "Prereg $ID: OpenTimestamps proof + register entry for $TAG" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q origin HEAD
git push -q origin "$TAG"

echo "Frozen $FILE as $TAG"
echo "  commit $COMMIT"
echo "  sha256 $SHA"
echo "  proof  $FILE.ots (pending; run code/upgrade_stamps.sh after a few hours)"
