#!/usr/bin/env bash
# Upgrade pending OpenTimestamps proofs to complete Bitcoin attestations.
# Run any time a few hours or more after freezing. Proofs that are already
# complete are left unchanged. Commits and pushes any proofs that changed.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

mapfile -t PROOFS < <(git ls-files '*.ots')
[[ ${#PROOFS[@]} -gt 0 ]] || { echo "No .ots proofs in repo."; exit 0; }

for P in "${PROOFS[@]}"; do
  echo "== $P"
  bash code/ots.sh upgrade "$P" || echo "   (still pending; try again later)"
  rm -f "$P.bak"
done

if ! git diff --quiet -- '*.ots'; then
  git add -- '*.ots'
  git commit -q -m "Upgrade OpenTimestamps proofs to Bitcoin attestations"
  git push -q origin HEAD
  echo "Upgraded proofs committed and pushed."
else
  echo "No proofs changed."
fi
