#!/usr/bin/env python3
"""Temperaturverlauf entlang der Platte (Übung Plattenwärmeübertrager): W202 im Gegen- und im
Gleichstrom aus fabelica (--mo-run, die Temperaturen TP und TS des Wärmeübertragers am Ende des
Laufs), dagegen die analytische Lösung der gekoppelten Differentialgleichungen des Skripts
(Thermodynamik, Plattenwärmetauscher). Bild nach docs/figures/plattenwaermetauscher/.

    .venv/bin/python scripts/figures/plattenwaermetauscher.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
FABELICA_LIB: wahlweise ein Ordner mit einer Fabelica-Bibliothek, die die eingebaute ersetzt (--lib).
"""
import json
import math
import os
import pathlib
import subprocess
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

ROOT = pathlib.Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))
LIB = os.environ.get("FABELICA_LIB")
HOT, COLD, INK, MUTED = "#eb6834", "#2a78d6", "#0b0b0b", "#52514e"  # (Kategorien 2 und 1)
PARALLEL = "N = 20, Arrangement = Fabelica.Process.HeatExchangers.FlowArrangement.ParallelFlow,"


def run(model, exprs, subs=()):
    """Die Werte der Ausdrücke am Ende des Experiments von docs/models/<model>, im Text vorher
    jedes (alt, neu) aus subs ersetzt."""
    text = (ROOT / "docs/models" / model).read_text()
    for old, new in subs:
        assert old in text, old
        text = text.replace(old, new)
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / model
        f.write_text(text)
        cmd = [BIN, "--mo-run", str(f), *(["--lib", LIB] if LIB else []), *exprs]
        out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    return {k: v[-1] for k, v in json.loads(out)["values"].items()}


def profile(x, Cp, Cs, KA, Tp_in, Ts_in, counter):
    """Die analytische Lösung: Produktseite (Cp, tritt bei x = 0 mit Tp_in ein) und Serviceseite
    (Cs, tritt im Gegenstrom bei x = 1, im Gleichstrom bei x = 0 mit Ts_in ein), x der Anteil der
    Fläche. Mit theta = Tp - Ts ist d(theta)/dx = -K A mu theta, mu = 1/Cp -+ 1/Cs (Skript)."""
    mu = 1 / Cp - 1 / Cs if counter else 1 / Cp + 1 / Cs
    f = lambda s: KA * s / Cp if abs(KA * mu) < 1e-9 else -math.expm1(-KA * mu * s) / (Cp * mu)
    th0 = (Tp_in - Ts_in) / (f(1) + math.exp(-KA * mu)) if counter else Tp_in - Ts_in
    Tp = [Tp_in - th0 * f(s) for s in x]
    return Tp, [t - th0 * math.exp(-KA * mu * s) for t, s in zip(Tp, x)]


FINE = [k / 200 for k in range(201)]


def panel(ax, title, xs, sim, ana, labels, xlabel="Anteil der Austauschfläche $x$"):
    """Ein Verlauf: analytisch (ana: eine Funktion von x, die beiden Seiten) als Linie, fabelica
    (sim: an den Punkten xs) als Punkte; die Seiten direkt beschriftet, mit ihrer Richtung."""
    a = ana(FINE)
    for t, af, color, label, up in [(sim[1], a[1], HOT, labels[1], True), (sim[0], a[0], COLD, labels[0], False)]:
        ax.plot(FINE, af, color=color, lw=2, zorder=2)
        ax.plot(xs[::2], t[::2], "o", ms=6, color=color, mec="white", mew=1.5, zorder=3)
        # (die warme Seite über ihrer Kurve, die kalte darunter; zur Seite, wo die Kurve sich entfernt)
        left = (af[110] > af[90]) == up
        ax.annotate(label, (0.5, af[100]), xytext=(-6 if left else 6, 8 if up else -8), textcoords="offset points",
                    ha="right" if left else "left", va="bottom" if up else "top", color=INK, fontsize=10)
    ax.set_title(title, color=INK, fontsize=11, loc="left")
    ax.set_xlabel(xlabel, color=INK)
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))  # (Dezimalkomma)
    ax.grid(color="#e4e3df", lw=0.8)
    ax.tick_params(colors=MUTED)
    for s in ax.spines.values():
        s.set_color("#c3c2b7")


def legend(fig):
    fig.legend(handles=[plt.Line2D([], [], color=MUTED, lw=2, label="analytisch (Skript)"),
                        plt.Line2D([], [], color=MUTED, ls="", marker="o", ms=6, mec="white", label="fabelica, N = 20 Zellen")],
               loc="outside lower center", frameon=False, ncol=2, fontsize=9)


def main():
    N = 20
    xs = [k / N for k in range(N + 1)]
    names = [f"w202.{s}[{k}]" for s in ("TP", "TS") for k in range(1, N + 2)]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharey=True, constrained_layout=True)
    for ax, (title, subs, counter) in zip(axes, [("Gegenstrom", (), True), ("Gleichstrom", (("N = 20,", PARALLEL),), False)]):
        v = run("W202.mo", names + ["FI202_PV"], subs)
        tp, ts = [v[f"w202.TP[{k}]"] for k in range(1, N + 2)], [v[f"w202.TS[{k}]"] for k in range(1, N + 2)]
        # (Öl 0,9 kg/s mit 2200 J/(kg K), Wasser wie gemessen mit 4184 J/(kg K); K A = 600 * 3,90 W/K.
        # TP, TS und profile() zählen x in Richtung des Öls; das Bild wie das Skript in Richtung des
        # warmen Mediums, im Gegenstrom also gespiegelt)
        mirror = (lambda x: [1 - s for s in x]) if counter else (lambda x: list(x))
        ana = lambda x, mirror=mirror, v=v, counter=counter: profile(mirror(x), 0.9 * 2200, v["FI202_PV"] * 4184, 600 * 3.90, 20, 80, counter)
        panel(ax, title, mirror(xs), (tp, ts), ana, ("Öl ←" if counter else "Öl →", "Wasser →"), "Anteil der Austauschfläche $x$ in Strömungsrichtung des Wassers")
        ana = ana(mirror(xs))
        print(f"{title}: Öl {tp[-1]:.2f} (analytisch {ana[0][-1]:.2f}) °C, Wasser aus "
              f"{ts[0] if counter else ts[-1]:.2f} (analytisch {ana[1][0] if counter else ana[1][-1]:.2f}) °C, "
              f"größte Abweichung {max(abs(a - b) for a, b in zip(tp + ts, ana[0] + ana[1])):.3f} K")
    axes[0].set_ylabel("Temperatur in °C", color=INK)
    legend(fig)
    out = ROOT / "docs/figures/plattenwaermetauscher"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "profil.png", dpi=150, facecolor="white")
    print("wrote", out / "profil.png")


if __name__ == "__main__":
    main()
