#!/usr/bin/env python3
"""Abbildungen der Übung Ventil und Anlagenkennlinie aus fabelica (--mo-run): Q über kV des Ventils
FV201 (V201, Kvs 20, linear, Stellung als Rampe) gegen die Rechnung des Skripts nach Nikuradse, und
die Betriebskennlinien (V201K) für Kvs 20, 12 und 6,5 sowie ohne Rohr. Bilder nach
docs/figures/ventil/; die Zahlen der Lösung druckt es aus.

    .venv/bin/python scripts/figures/ventil.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
"""
import json
import math
import os
import pathlib
import subprocess
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
C = ["#2a78d6", "#eb6834", "#1baf7a"]  # (Reihen 1-3 der Palette, in fester Reihenfolge)
plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "lines.linewidth": 2, "legend.frameon": False})


def run(model, exprs, subs=(), every=None):
    """--mo-run eines Modells aus docs/models/, mit Textersetzungen (alt, neu) in einer Kopie."""
    src = (ROOT / "docs/models" / model).read_text()
    for a, b in subs:
        assert a in src, a
        src = src.replace(a, b)
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / model
        p.write_text(src)
        cmd = [BIN, "--mo-run", str(p)] + (["--every", str(every)] if every else []) + list(exprs)
        out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    v = json.loads(out)
    return {"t": v["t"], **v["values"]}


def at(xs, ys, x):
    """ys bei x, linear zwischen den Punkten (xs steigend)."""
    for i in range(1, len(xs)):
        if xs[i] >= x:
            return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1])
    return ys[-1]


def de(x, n=2):
    return f"{x:.{n}f}".replace(".", ",")


def komma(fig):
    """Dezimalkomma an allen Achsen."""
    f = matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:g}".replace(".", ","))
    for ax in fig.axes:
        ax.xaxis.set_major_formatter(f)
        ax.yaxis.set_major_formatter(f)
    return fig


RAMP = (("Fabelica.Interfaces.RealInput FV201_Y(start = 100, min = 0, max = 100)", "Modelica.Blocks.Sources.Ramp FV201_Y(height = 100, duration = 100)"),
        ("connect(FV201_Y, ", "connect(FV201_Y.y, "), ("StopTime = 10, Interval = 0.1", "StopTime = 100, Interval = 0.5"))


def q_kv():
    """Q über kV: V201 mit der Stellung als Rampe (linear: kV = Kvs * Stellung) gegen das Skript."""
    v = run("V201.mo", ["FI201_PV", "PI201_PV"], RAMP, every=0.5)
    kv = [20 * t / 100 for t in v["t"]]
    q, p = v["FI201_PV"], v["PI201_PV"]
    # (Skript: lambda nach Nikuradse mit log10, rho 1000 kg/m3; R' in bar/(m3/h)^2)
    lam = 1 / (-2 * math.log10(0.006 / (3.71 * 40))) ** 2
    R = lam * 150 * 1000 * 8 / (0.04 ** 5 * math.pi ** 2) / 1e5 / 3600 ** 2
    hand = [math.sqrt(3 / (1 / k ** 2 + R)) if k > 0 else 0 for k in kv]
    print(f"Nikuradse: lambda {lam:.5f}, R' {R:.6f} bar/(m3/h)^2")
    for k in (5, 10, 15, 20):
        print(f"  kV {k:>2}: Q fabelica {at(kv, q, k):.3f}, Skript {math.sqrt(3 / (1 / k ** 2 + R)):.3f} m3/h")
    # (das Rohr nach fabelica: Druckabfall und lambda, wo 10 m3/h fließen, und bei kV = Kvs)
    for qq in (10, q[-1]):
        pp = at(q, p, qq)
        dp = (4 - pp) * 1e5
        w = qq / 3600 / (math.pi * 0.02 ** 2)
        lam_n = dp * 2 * 0.04 / (150 * 995.586 * w * w)
        print(f"  Q {qq:.3f}: dp Rohr {4 - pp:.3f} bar, dp Ventil {pp - 1:.3f} bar, v {w:.3f} m/s, Re {995.586 * w * 0.04 / 1e-3:.0f}, "
              f"lambda {lam_n:.5f}, R' {(4 - pp) / qq ** 2:.6f}")
    # (Kavitation: p1 vor dem Ventil, ab dem dpV > FL^2 (p1 - pD), FL 0,85, pD 0,0234 bar)
    pk = (1 - 0.85 ** 2 * 0.0234) / (1 - 0.85 ** 2)
    yk = at([-x for x in p], v["t"], -pk)
    print(f"  Kavitation ab p1 > {pk:.3f} bar: Stellung unter {yk:.2f} %, Q unter {at(v['t'], q, yk):.3f} m3/h")
    fig, ax = plt.subplots(figsize=(6.4, 4.2), constrained_layout=True)
    ax.plot(kv, q, color=C[0], label="fabelica (V201)")
    ax.plot(kv, hand, color=C[1], ls="--", label="Rechnung nach Skript (Nikuradse)")
    ax.annotate(f"{de(q[-1], 1)} m³/h", (20, q[-1]), xytext=(-6, -14), textcoords="offset points", ha="right", color=INK)
    ax.annotate(f"{de(hand[-1], 1)} m³/h", (20, hand[-1]), xytext=(-6, 6), textcoords="offset points", ha="right", color=INK)
    ax.set(xlim=(0, 20), ylim=(0, 16), xlabel="$k_V$ des Ventils in m³/h", ylabel="Durchfluss Q in m³/h")
    ax.set_title("FV201 in 150 m DN40 an 3 bar", color=INK, loc="left")
    ax.legend(loc="lower right", labelcolor=INK)
    return fig


def installed():
    """Betriebskennlinien: V201K, je Kvs 20, 12, 6,5 im Rohr und Kvs 20 ohne Rohr."""
    cases = [("Kvs 20", (("Kvs = 20", "Kvs = 20"),)), ("Kvs 12", (("Kvs = 20", "Kvs = 12"),)), ("Kvs 6,5", (("Kvs = 20", "Kvs = 6.5"),)),
             ("ohne Rohr", (("Length = 150", "Length = 0.001"),))]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True, constrained_layout=True)
    for i, (name, subs) in enumerate(cases):
        # (replace ersetzt jede Stelle: beide Leitungen)
        v = run("V201K.mo", ["FI211_PV", "FI212_PV", "fm211.Measure.p"], subs, every=0.5)
        t = v["t"]
        alpha = (v["fm211.Measure.p"][-1] - 1) / 3
        print(f"{name}: Q100 {v['FI211_PV'][-1]:.3f} m3/h, alpha {alpha:.3f}; linear bei 10/50 %: "
              f"{at(t, v['FI211_PV'], 10) / v['FI211_PV'][-1]:.3f}/{at(t, v['FI211_PV'], 50) / v['FI211_PV'][-1]:.3f}, "
              f"gleichprozentig bei 10/50 %: {at(t, v['FI212_PV'], 10) / v['FI212_PV'][-1]:.3f}/{at(t, v['FI212_PV'], 50) / v['FI212_PV'][-1]:.3f}")
        for ax, key in zip(axes, ("FI211_PV", "FI212_PV")):
            q = v[key]
            style = dict(color=INK2, ls=":") if name == "ohne Rohr" else dict(color=C[i])
            ax.plot(t, [x / q[-1] for x in q], label=f"{name}: α = {de(alpha)}" if name != "ohne Rohr" else "ohne Rohr: α = 1 (Ventilkennlinie)", **style)
    for ax, title in zip(axes, ("FV211, lineare Kennlinie", "FV212, gleichprozentige Kennlinie")):
        ax.set(xlim=(0, 100), ylim=(0, 1.02), xlabel="Stellung in %")
        ax.set_title(title, color=INK, loc="left")
    axes[0].set_ylabel("Durchfluss $Q/Q_{100}$")
    axes[1].legend(loc="upper left", labelcolor=INK)
    return fig


def main():
    out = ROOT / "docs/figures/ventil"
    out.mkdir(parents=True, exist_ok=True)
    for name, f in (("01-q-kv.png", q_kv), ("02-betriebskennlinie.png", installed)):
        komma(f()).savefig(out / name, dpi=150, facecolor="white")
        print("wrote", out / name)


if __name__ == "__main__":
    main()
