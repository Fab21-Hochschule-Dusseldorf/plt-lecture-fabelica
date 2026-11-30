#!/usr/bin/env python3
"""Übung Zweipunktregler: die Raumheizung H101 bei verschiedenen Hysteresen (bandwidth des
OnOffController), je 16 h aus fabelica (--mo-run), ausgewertet in den letzten 8 h. Bild nach
docs/figures/zweipunktregler/hysterese.png: Schaltperiode und Schwankungsbreite der
Raumtemperatur über der Hysterese.

    .venv/bin/python scripts/figures/zweipunktregler.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
"""
import json, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))


def cycle(bw, ta=0):
    """Mittlere Schaltperiode (s), tiefste und höchste Raumtemperatur, Mittel, Einschaltdauer."""
    s = (ROOT / "docs/models/H101.mo").read_text()
    for a, b in (("tic101(bandwidth = 1)", f"tic101(bandwidth = {bw})"), ("TA101(start = 0,", f"TA101(start = {ta},"),
                 ("StopTime = 14400, Interval = 5", "StopTime = 57600, Interval = 2")):
        assert a in s, a
        s = s.replace(a, b)
    p = Path(tempfile.mkdtemp(prefix="h101-")) / "H101.mo"
    p.write_text(s)
    r = subprocess.run([BIN, "--mo-run", str(p), "--every", "2", "TI101_PV", "h101.y"], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    t, T, q = d["t"], d["values"]["TI101_PV"], d["values"]["h101.y"]
    on = [i for i in range(1, len(q)) if q[i] > 0 and q[i - 1] == 0 and t[i] >= 28800]  # (Einschalten, letzte 8 h)
    seg, qs = T[on[0]:on[-1] + 1], q[on[0]:on[-1] + 1]
    return dict(period=(t[on[-1]] - t[on[0]]) / (len(on) - 1), lo=min(seg), hi=max(seg), mean=sum(seg) / len(seg),
                duty=sum(1 for x in qs if x > 0) / len(qs))


def main():
    out = ROOT / "docs/figures/zweipunktregler"
    out.mkdir(parents=True, exist_ok=True)
    bws = [0.1, 0.25, 0.5, 1, 1.5, 2]
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(cycle, bws))
    for bw, r in zip(bws, res):
        print(f"Hysterese {bw} K: Periode {r['period'] / 60:.1f} min ({3600 / r['period']:.2f} je h), Raum {r['lo']:.2f} … {r['hi']:.2f} °C, "
              f"Mittel {r['mean']:.2f} °C, Einschaltdauer {r['duty'] * 100:.1f} %")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    a1.plot(bws, [r["period"] / 60 for r in res], "o-", color="#2563eb")
    a1.set_xlabel("Hysterese (bandwidth) in K")
    a1.set_ylabel("Schaltperiode in min")
    a1.set_xlim(0, 2.1)
    a1.set_ylim(0, 65)
    a1.set_title("Ein Ein-Aus-Zyklus dauert …")
    a2.fill_between([0] + bws, [22 - b / 2 for b in [0] + bws], [22 + b / 2 for b in [0] + bws], color="#6e7781", alpha=0.18, label="Schaltgrenzen 22 °C ± Hysterese/2")
    a2.plot(bws, [r["hi"] for r in res], "o-", color="#dc2626", label="höchste Raumtemperatur")
    a2.plot(bws, [r["lo"] for r in res], "o-", color="#2563eb", label="tiefste Raumtemperatur")
    a2.plot(bws, [r["mean"] for r in res], "s--", color="#15803d", ms=4, label="Mittelwert")
    a2.set_xlabel("Hysterese (bandwidth) in K")
    a2.set_ylabel("Raumtemperatur in °C")
    a2.set_xlim(0, 2.1)
    a2.set_title("… und so weit schwankt der Raum")
    a2.legend(fontsize=8, loc="upper left")
    for ax in (a1, a2):
        ax.grid(alpha=0.3)
    fig.savefig(out / "hysterese.png", dpi=150, facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
