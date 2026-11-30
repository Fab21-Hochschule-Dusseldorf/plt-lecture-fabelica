#!/usr/bin/env python3
"""Übung PT1-Glied am Behälter: der Behälter L101 (Ablauf proportional zur Wurzel des Füllstands)
gegen sein lineares PT1-Modell. Zwei Bilder nach docs/figures/pt1-behaelter/:

- sprung.png: drei Sprünge des Zulaufs ab 1 m (+10 %, -50 %, +40 %), nichtlinear (--mo-run) gegen
  das PT1 aus der Linearisierung bei 1 m (--mo-lin --trim);
- zeitkonstante.png: die Zeitkonstante T über dem Füllstand im Arbeitspunkt (--mo-lin --trim bei
  vier Zuläufen) gegen T ~ Wurzel(H).

    .venv/bin/python scripts/figures/pt1-behaelter.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
"""
import json, math, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))
MODEL = (ROOT / "docs/models/L101.mo").read_text()
INPUT = "Fabelica.Interfaces.RealInput FZU101(start = 2.727, min = 0, max = 6)"
Q0 = 2.727  # kg/s: Ruhezustand bei 1 m


def variant(reps):
    s = MODEL
    for a, b in reps:
        assert a in s, a
        s = s.replace(a, b)
    d = tempfile.mkdtemp(prefix="pt1-")
    p = Path(d) / "L101.mo"
    p.write_text(s)
    return str(p)


def fabelica(*args):
    r = subprocess.run([BIN, *args], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def step(q):
    """Der Zulauf springt bei t = 100 s von Q0 auf q: Zeit (ab dem Sprung) und Füllstand."""
    p = variant([(INPUT, f"Fabelica.Interfaces.RealOutput FZU101 = if time < 100 then {Q0} else {q}"),
                 ("StopTime = 3600, Interval = 1", "StopTime = 4100, Interval = 1")])
    d = fabelica("--mo-run", p, "--every", "10", "LI101_PV")
    return [t - 100 for t in d["t"]], d["values"]["LI101_PV"]


def linear(q):
    """Linearisiert im Ruhezustand beim Zulauf q: Zeitkonstante (Mode des Volumens) und Verstärkung."""
    p = variant([(INPUT, INPUT.replace("start = 2.727", f"start = {q}"))])
    d = fabelica("--mo-lin", p, "--trim")
    tau = next(m["tau"] for m in d["analysis"]["modes"] if m["states"][0][0] == "tank.vessel.V")
    # (der Füllstand dort: ein langer Lauf, bis er sich nicht mehr ändert)
    p = variant([(INPUT, INPUT.replace("start = 2.727", f"start = {q}")), ("StopTime = 3600, Interval = 1", "StopTime = 15000, Interval = 10")])
    h = fabelica("--mo-run", p, "LI101_PV")["values"]["LI101_PV"][-1]
    return tau, d["analysis"]["channels"][0]["dc_gain"], h


def main():
    out = ROOT / "docs/figures/pt1-behaelter"
    out.mkdir(parents=True, exist_ok=True)
    steps = [(3.0, "+10 %", "#2563eb"), (1.3635, "−50 %", "#dc2626"), (3.818, "+40 %", "#15803d")]
    qs = [1.3635, 1.928, 2.727, 3.34]
    with ThreadPoolExecutor(4) as ex:
        runs = list(ex.map(lambda s: step(s[0]), steps))
        lins = list(ex.map(linear, qs))
    T, K, _ = lins[2]  # (bei 1 m)
    print(f"bei 1 m: T = {T:.1f} s, K = {K:.4f} m/(kg/s)")

    fig, ax = plt.subplots(figsize=(8, 4.6), constrained_layout=True)
    for (q, name, c), (t, h) in zip(steps, runs):
        ax.plot([x / 60 for x in t], h, color=c, lw=2, label=f"Zulauf {name}: Behälter")
        lin = [1 + K * (q - Q0) * (1 - math.exp(-max(x, 0) / T)) for x in t]
        ax.plot([x / 60 for x in t], lin, color=c, lw=1.5, ls="--", label=f"Zulauf {name}: PT1 aus 1 m")
        print(f"{name}: Behälter am Ende {h[-1]:.3f} m, PT1 {lin[-1]:.3f} m")
    ax.axhline(1.9, color="#6e7781", lw=1, ls=":")
    ax.text(1, 1.92, "Überlauf bei 1,9 m", color="#6e7781", ha="left", va="bottom")
    ax.set_xlim(-1, 66)
    ax.set_ylim(-0.05, 2.05)
    ax.set_xlabel("Zeit nach dem Sprung in min")
    ax.set_ylabel("Füllstand in m")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right", bbox_to_anchor=(0.99, 0.2), fontsize=8)
    fig.savefig(out / "sprung.png", dpi=150, facecolor="white")

    fig, ax = plt.subplots(figsize=(6, 4), constrained_layout=True)
    H = [h for _, _, h in lins]
    hs = [0.2 + k * 0.02 for k in range(66)]
    ax.plot(hs, [T * math.sqrt(h) for h in hs], color="#6e7781", lw=1.5, label=r"$T(1\,\mathrm{m})\cdot\sqrt{\bar H/1\,\mathrm{m}}$")
    ax.plot(H, [t for t, _, _ in lins], "o", color="#2563eb", ms=7, label="fabelica: Modes im Ruhezustand")
    for q, (t, k, h) in zip(qs, lins):
        ax.annotate(f"{t:.0f} s", (h, t), textcoords="offset points", xytext=(8, -12), fontsize=9)
        print(f"Q = {q} kg/s: H = {h:.4f} m, T = {t:.1f} s, K = {k:.4f} m/(kg/s), T/sqrt(H) = {t / math.sqrt(h):.1f} s, K*Q/H = {k * q / h:.3f}")
    ax.set_xlabel(r"Füllstand im Arbeitspunkt $\bar H$ in m")
    ax.set_ylabel("Zeitkonstante $T$ in s")
    ax.set_xlim(0, 1.65)
    ax.set_ylim(0, 1000)
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right", fontsize=9)
    fig.savefig(out / "zeitkonstante.png", dpi=150, facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
