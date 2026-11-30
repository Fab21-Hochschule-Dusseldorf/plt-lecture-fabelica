#!/bin/sh
# Jedes Modell der Bibliothek lectures (modelica/, der Ordner, den fabelica als Bibliothek nimmt) läuft
# in fabelica über sein Experiment (fabelica --mo-run).
# FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
# NGSPICE_LIB: ngspice für die SPICE-Blöcke (Vorgabe: das ngspice dieser Release-Version).
set -u
here=$(cd "$(dirname "$0")/.." && pwd)
bin=${FABELICA_BIN:-$here/../nomosim/src-tauri/target/release/fabelica}
export NGSPICE_LIB=${NGSPICE_LIB:-$here/../nomosim/src-tauri/target/ngspice-macos/out/opt/nomospice-ngspice/lib/libngspice.0.dylib}
fail=0
for m in "$here"/modelica/lectures/HSD/*/*/Examples/*.mo; do
  # (package.mo: das Paket; ein Block ohne Experiment wie Kaffeeautomat: ein Teil, kein Beispiel)
  case $m in */package.mo) continue ;; esac
  grep -q 'experiment(' "$m" || continue
  if out=$("$bin" --mo-run "$m" --lib "$here/modelica" 2>&1 >/dev/null); then echo "ok    ${m#$here/}"
  else echo "FEHLER ${m#$here/}: $(echo "$out" | grep -v 'warning' | tail -2)"; fail=1; fi
done
exit $fail
