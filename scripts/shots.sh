#!/bin/sh
# Bilder einer Übung aus fabelica: spielt docs/scenes/<name>.js in einer Entwicklungs-Version von
# fabelica ab (dessen scripts/docs-shots.sh), die Bilder nach docs/img/<name>/. Immer nur eine
# Szene zugleich (ein Lock), denn alle teilen sich die App, ihren Port und ihre Daten.
#   scripts/shots.sh mischventil [weitere …]
# FABELICA: das fabelica-Repository (Vorgabe: ../nomosim)
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
fabelica=${FABELICA:-$here/../nomosim}
lock=${TMPDIR:-/tmp}/plt-fabelica-shots.lock
until mkdir "$lock" 2>/dev/null; do sleep 5; done
trap 'rmdir "$lock"' EXIT
for n in "$@"; do
  nix shell nixpkgs#cargo nixpkgs#rustc nixpkgs#pnpm -c "$fabelica/scripts/docs-shots.sh" "$here/docs/scenes/$n.js"
done
