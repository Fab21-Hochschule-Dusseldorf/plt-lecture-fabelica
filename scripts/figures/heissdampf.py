#!/usr/bin/env python3
"""Heißdampf-Anlage HD100 aus fabelica (--mo-run): die elektrischen Leistungen von Kessel und
Überhitzer über dem Dampfmassenstrom (stationär, je Stellung des Verbraucherventils ein Lauf),
dagegen die Bilanz des Skripts mit den Werten seiner Dampftafel; und ein Lastsprung der
Dampfabnahme. HD100A: das Anfahren mit seiner Schrittkette, und der Ausfall des Frischwassers
mit den beiden Verriegelungen, die nacheinander ansprechen. Bilder nach docs/figures/heissdampf/.

    .venv/bin/python scripts/figures/heissdampf.py [leistung] [lastsprung] [anfahren] [frischwasser]

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben). HD100
braucht rumocas Zustandswahl für Trommel und Überhitzer (rumoca-Branch plt-steam); bis sie in
fabelica ist, ein so gebautes fabelica.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

ROOT = pathlib.Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))
B1, UE, INK, MUTED = "#eb6834", "#2a78d6", "#0b0b0b", "#52514e"
INPUT = 'Fabelica.Interfaces.RealInput HV109_Y(start = 20, min = 0, max = 100)'
# (die Dampftafel des Skripts: h'' bei 20 bar; das Speisewasser mit c_p 4,19 kJ/(kg K) bei 7 °C;
# der Heißdampf bei 20 bar und 304 °C aus dem log-p-h-Diagramm, hier der IF97-Wert)
H2, HW, H304 = 2798.77, 4.19 * 7, 3033.6


def run(exprs, subs=(), at=None, every=None, model="HD100.mo"):
    """Die Werte der Ausdrücke im Lauf von docs/models/HD100.mo (oder model), im Text vorher jedes
    (alt, neu) aus subs ersetzt: am Ende, zu den Zeiten at oder alle every Sekunden."""
    text = (ROOT / "docs/models" / model).read_text()
    for old, new in subs:
        assert old in text, old
        text = text.replace(old, new)
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / model
        f.write_text(text)
        when = ["--every", str(every)] if every else ["--at", ",".join(map(str, at))] if at else []
        out = json.loads(subprocess.run([BIN, "--mo-run", str(f), *when, *exprs], capture_output=True, text=True, check=True).stdout)
    last = [l for l in out["log"] if not l.startswith("input ")][-1]
    assert not last.startswith("stopped"), last
    return out["t"], out["values"]


def style(ax):
    ax.grid(color="#e4e3df", lw=0.8)
    ax.tick_params(colors=MUTED)
    for s in ax.spines.values():
        s.set_color("#c3c2b7")
    comma = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
    ax.xaxis.set_major_formatter(comma)
    ax.yaxis.set_major_formatter(comma)


def leistung(out):
    """P_B1 und P_UE über dem Dampfmassenstrom: je Ventilstellung ein Lauf bis 3600 s."""
    ys = [10, 20, 29.1, 40, 50]
    with ThreadPoolExecutor(len(ys)) as pool:
        res = list(pool.map(lambda y: run(["FI108_PV", "PIC101_Y", "TIC106_Y"], [(INPUT, INPUT.replace("start = 20", f"start = {y}")), ("StopTime = 1800", "StopTime = 3600")])[1], ys))
    m = [r["FI108_PV"][-1] for r in res]
    fig, ax = plt.subplots(figsize=(7.5, 4.4), constrained_layout=True)
    mm = [0, 1800]
    for p, h, color, label in [([r["PIC101_Y"][-1] for r in res], H2 - HW, B1, "Kessel B1: $P_{B1}$"), ([r["TIC106_Y"][-1] for r in res], H304 - H2, UE, "Überhitzer UE: $P_{UE}$")]:
        ax.plot(mm, [x / 3600 * h for x in mm], color=color, lw=2, zorder=2)
        ax.plot(m, p, "o", ms=7, color=color, mec="white", mew=1.5, zorder=3)
        ax.annotate(label, (1500, 1500 / 3600 * h), xytext=(0, 8), textcoords="offset points", ha="right", va="bottom", color=INK, fontsize=10)
        for x, y in zip(m, p):
            print(f"{label}: {x:.1f} kg/h -> {y:.2f} kW (Bilanz {x / 3600 * h:.2f} kW)")
    ax.set_xlim(0, 1800)
    ax.set_ylim(0, 1400)
    ax.set_xlabel("Dampfmassenstrom $\\dot m$ in kg/h", color=INK)
    ax.set_ylabel("elektrische Leistung in kW", color=INK)
    style(ax)
    fig.legend(handles=[plt.Line2D([], [], color=MUTED, lw=2, label="Bilanz mit der Dampftafel des Skripts"),
                        plt.Line2D([], [], color=MUTED, ls="", marker="o", ms=7, mec="white", label="fabelica, stationär")],
               loc="outside lower center", frameon=False, ncol=2, fontsize=9)
    fig.savefig(out / "leistung.png", dpi=150, facecolor="white")


def lastsprung(out):
    """Die Dampfabnahme springt bei 600 s von 29,1 % (1000 kg/h) auf 40 %."""
    subs = [(INPUT, "Modelica.Blocks.Sources.Step HV109_Y(offset = 29.1, height = 10.9, startTime = 600)"),
            ("connect(HV109_Y, hv109.Position)", "connect(HV109_Y.y, hv109.Position)"),
            ("y_start = 530)", "y_start = 769)"), ("y_start = 45)", "y_start = 65.3)"), ("y_start = 81)", "y_start = 82.7)")]
    t, v = run(["FI108_PV", "PI101_PV", "TI106_PV", "PIC101_Y", "TIC106_Y", "LI102_PV"], subs, every=5)
    t = [x / 60 for x in t]
    fig, axes = plt.subplots(3, 1, figsize=(7.5, 7.2), sharex=True, constrained_layout=True)
    for ax, keys, ylabel in [(axes[0], [("FI108_PV", INK, "FI108")], "Dampf in kg/h"), (axes[1], [("PI101_PV", B1, "PI101")], "Druck B1 in bar"),
                             (axes[2], [("PIC101_Y", B1, "Heizleistung B1"), ("TIC106_Y", UE, "Heizleistung UE")], "Leistung in kW")]:
        for k, color, label in keys:
            ax.plot(t, v[k], color=color, lw=2, label=label)
        ax.set_ylabel(ylabel, color=INK)
        style(ax)
    axes[2].legend(frameon=False, fontsize=9, loc="center right")
    axes[2].set_xlabel("Zeit in min", color=INK)
    axes[2].set_xlim(0, 30)
    i = min(range(len(t)), key=lambda k: v["PI101_PV"][k])
    print(f"Lastsprung: Druck min {v['PI101_PV'][i]:.3f} bar bei {t[i]:.2f} min, Dampf dann {v['FI108_PV'][i]:.1f} kg/h; "
          f"TI106 min {min(v['TI106_PV']):.2f} °C; Level min {min(v['LI102_PV']):.2f} %; am Ende {v['FI108_PV'][-1]:.1f} kg/h, "
          f"{v['PIC101_Y'][-1]:.1f} kW, {v['TIC106_Y'][-1]:.2f} kW, {v['PI101_PV'][-1]:.3f} bar")
    for target in (19.9, 19.99):
        k = next((k for k in range(len(t)) if t[k] > 12 and v["PI101_PV"][k] >= target), None)
        print(f"  zurück auf {target} bar bei {t[k]:.1f} min" if k else f"  nicht zurück auf {target}")
    fig.savefig(out / "lastsprung.png", dpi=150, facecolor="white")


# (HD100A: START nach 10 s gesetzt, wie es die Studierenden von Hand tun)
START = [("Fabelica.Interfaces.BooleanInput START(start = false)", "Modelica.Blocks.Sources.BooleanStep START(startTime = 10)"), ("connect(START, ", "connect(START.y, ")]
SCHRITTE = ["S0 aus", "S1 Füllen", "S2 Aufheizen", "S3 Überhitzen", "S4 Betrieb", "S5 Störung"]


def changes(t, y):
    """Wann sich ein Signal ändert: (Zeit, neuer Wert)."""
    return [(t[i], y[i]) for i in range(1, len(t)) if y[i] != y[i - 1]]


def anfahren(out):
    """HD100A von kalt: START bei 10 s, bis 30 min."""
    t, v = run(["SCHRITT", "LI102_PV", "PI101_PV", "TI105_PV", "ue.T", "FI108_PV", "PIC101_Y", "TIC106_Y", "LI103_PV", "xv107_ACT.Y"],
               START + [("StopTime = 1800", "StopTime = 3610")], every=1, model="HD100A.mo")
    m = [x / 60 for x in t]
    fig, axes = plt.subplots(5, 1, figsize=(7.5, 9.6), sharex=True, constrained_layout=True, height_ratios=[0.8, 1, 1, 1, 1])
    axes[0].step(m, v["SCHRITT"], where="post", color=INK, lw=2)
    for ax, keys, ylabel in [(axes[1], [("LI102_PV", UE, "LI102")], "Füllstand B1 in %"), (axes[2], [("PI101_PV", B1, "PI101")], "Druck B1 in bar"),
                             (axes[3], [("TI105_PV", B1, "TI105: Kessel B1"), ("ue.T", UE, "Überhitzer UE")], "Temperatur in °C"),
                             (axes[4], [("PIC101_Y", B1, "Heizung B1"), ("TIC106_Y", UE, "Heizung UE")], "Leistung in kW")]:
        for k, color, label in keys:
            ax.plot(m, v[k], color=color, lw=2, label=label)
        ax.set_ylabel(ylabel, color=INK)
        if len(keys) > 1:
            ax.legend(frameon=False, fontsize=9, loc="center right")
    for ax in axes:
        style(ax)
        for x, _ in changes(t, v["SCHRITT"]):
            ax.axvline(x / 60, color=MUTED, lw=0.8, ls=":")
    axes[0].set_yticks(range(5), SCHRITTE[:5], fontsize=8)
    axes[0].set_ylim(-0.4, 4.4)
    axes[1].axhline(50, color=MUTED, lw=0.8, ls="--")
    axes[2].axhline(20, color=MUTED, lw=0.8, ls="--")
    axes[4].set_xlabel("Zeit in min", color=INK)
    axes[4].set_xlim(0, 30)
    fig.savefig(out / "anfahren.png", dpi=150, facecolor="white")
    print("Anfahren: Schritte", [(x, int(y)) for x, y in changes(t, v["SCHRITT"])])
    k = lambda key, f: f(range(len(t)), key=lambda i: v[key][i])
    for key, f in [("PI101_PV", min), ("PI101_PV", max), ("LI102_PV", max), ("TI105_PV", min), ("FI108_PV", max), ("LI103_PV", min)]:
        i = k(key, f)
        print(f"  {key} {f.__name__} {v[key][i]:.4g} bei {t[i]:.0f} s")
    i = next(i for i in range(len(t)) if v["xv107_ACT.Y"][i] > 99.9)
    print(f"  XV107 offen bei {t[i]:.0f} s; LI102 min nach dem Anfahren {min(v['LI102_PV'][600:]):.2f} % bei {t[600 + v['LI102_PV'][600:].index(min(v['LI102_PV'][600:]))]:.0f} s")
    for at in (200, 504, 505, 1810, 3610):
        print(f"  t = {at} s: " + ", ".join(f"{key} {v[key][at]:.5g}" for key in ("LI102_PV", "PI101_PV", "TI105_PV", "ue.T", "FI108_PV", "PIC101_Y", "TIC106_Y")))


def frischwasser(out):
    """HD100A im Betrieb, der Frischwasserzulauf HV100 bei 30 min geschlossen: FB1 läuft leer."""
    hv100 = "Fabelica.Interfaces.RealInput HV100_Y(start = 100, min = 0, max = 100)"
    t, v = run(["SCHRITT", "LI103_PV", "LI102_PV", "LSL103", "LSL104", "PI101_PV", "FI108_PV", "PIC101_Y", "TIC106_Y", "p1.Speed"],
               START + [(hv100, "Modelica.Blocks.Sources.Step HV100_Y(offset = 100, height = -100, startTime = 1800)"), ("connect(HV100_Y, ", "connect(HV100_Y.y, "),
                        ("StopTime = 1800", "StopTime = 5400")], every=1, model="HD100A.mo")
    m = [x / 60 for x in t]
    fig, axes = plt.subplots(4, 1, figsize=(7.5, 8), sharex=True, constrained_layout=True)
    axes[0].plot(m, v["LI103_PV"], color=INK, lw=2, label="LI103: FB1")
    axes[0].plot(m, v["LI102_PV"], color=UE, lw=2, label="LI102: B1")
    axes[0].axhline(10, color=INK, lw=0.8, ls="--")
    axes[0].axhline(20, color=UE, lw=0.8, ls="--")
    axes[0].set_ylabel("Füllstand in %", color=INK)
    axes[0].legend(frameon=False, fontsize=9, loc="upper right")
    axes[1].plot(m, v["p1.Speed"], color=INK, lw=2)
    axes[1].set_ylabel("Drehzahl P1 in %", color=INK)
    axes[2].plot(m, v["FI108_PV"], color=INK, lw=2)
    axes[2].set_ylabel("Dampf in kg/h", color=INK)
    axes[3].plot(m, v["PIC101_Y"], color=B1, lw=2, label="Heizung B1")
    axes[3].plot(m, v["TIC106_Y"], color=UE, lw=2, label="Heizung UE")
    axes[3].set_ylabel("Leistung in kW", color=INK)
    axes[3].legend(frameon=False, fontsize=9, loc="upper right")
    trips = [("LSL103", changes(t, v["LSL103"])), ("LSL104", changes(t, v["LSL104"]))]
    for ax in axes:
        style(ax)
        for _, ch in trips:
            for x, _ in ch:
                ax.axvline(x / 60, color=MUTED, lw=0.8, ls=":")
    for name, ch in trips:
        if ch:
            axes[1].annotate(name, (ch[0][0] / 60, 50), xytext=(4, 0), textcoords="offset points", color=INK, fontsize=9, va="center")
    axes[3].set_xlabel("Zeit in min", color=INK)
    axes[3].set_xlim(25, 90)
    fig.savefig(out / "frischwasser.png", dpi=150, facecolor="white")
    print("Frischwasser zu bei 1800 s:", {n: ch for n, ch in trips}, "Schritte", [(x, int(y)) for x, y in changes(t, v["SCHRITT"])])
    for at in (1800, int(trips[0][1][0][0]), int(trips[1][1][0][0]), 5400):
        print(f"  t = {at} s: " + ", ".join(f"{key} {v[key][at]:.5g}" for key in ("LI103_PV", "LI102_PV", "PI101_PV", "FI108_PV", "PIC101_Y", "TIC106_Y", "p1.Speed")))


def main():
    out = ROOT / "docs/figures/heissdampf"
    out.mkdir(parents=True, exist_ok=True)
    # (alle, oder die genannten: heissdampf.py anfahren frischwasser)
    for f in [globals()[n] for n in sys.argv[1:]] or [leistung, lastsprung, anfahren, frischwasser]:
        f(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
