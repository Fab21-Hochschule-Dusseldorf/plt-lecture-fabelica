#!/usr/bin/env python3
"""Übung Sensordynamik: der träge Temperaturfühler (PT2, T1 = 50 s, T2 = 7 s) der
Temperaturregelung T102, aus fabelica (--mo-run). Zwei Bilder nach docs/figures/sensordynamik/:

- sprungtest.png: der Fühler allein, sein Eingang springt von 40 auf 50 °C; t50 und t90 abgelesen,
  daraus T1 und T2 mit der Gittersuche des Skripts (Instrumentierung, Übertragungsverhalten);
- regelkreis.png: Sollwertsprung 40 auf 45 °C (20 s) und Störung (Handventil 50 auf 40 %, 600 s),
  wahre Temperatur gegen Messwert: ohne Fühlerverzögerung im Kreis, mit ihr und demselben Regler,
  mit ihr und nachgestelltem Regler.

    .venv/bin/python scripts/figures/sensordynamik.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
"""
import json, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))
SP = "Fabelica.Interfaces.RealInput TIC102_SP(start = 40, min = 20, max = 80)"
DV = "Fabelica.Interfaces.RealInput HV102_Y(start = 50, min = 0, max = 100)"
SENSOR_IN = "connect(ti102.PV, tt102a.u) annotation(Line(points = {{-29, 62}, {-15.2, 62}}, color = {37, 99, 235}));"
LOOP_MEAS = ("connect(tt102b.y, tic102.u_m) annotation(Line(points = {{18.6, 62}, {24, 62}, {24, 110}, {-40, 110}, {-40, 102}}, "
             "color = {37, 99, 235}), __fabelica(analysis = \"out\"));")


def run(reps, exprs, every):
    s = (ROOT / "docs/models/T102.mo").read_text()
    for a, b in reps:
        assert a in s, a
        s = s.replace(a, b)
    p = Path(tempfile.mkdtemp(prefix="t102-")) / "T102.mo"
    p.write_text(s)
    r = subprocess.run([BIN, "--mo-run", str(p), "--every", str(every), *exprs], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    return np.array(d["t"]), [np.array(d["values"][e]) for e in exprs]


def pt2(t, T1, T2):
    return 1 - (T1 * np.exp(-t / T1) - T2 * np.exp(-t / T2)) / (T1 - T2)


def grid(t50, t90):
    """Die Gittersuche des MATLAB-Skripts: T1 in 10…100 s, T2 in 1…30 s, je 500 Werte."""
    T1, T2 = np.meshgrid(np.linspace(10, 100, 500), np.linspace(1, 30, 500), indexing="ij")
    with np.errstate(all="ignore"):
        err = np.abs(pt2(t50, T1, T2) - 0.5) + np.abs(pt2(t90, T1, T2) - 0.9)
    err[T1 <= T2] = np.nan
    i = np.unravel_index(np.nanargmin(err), err.shape)
    return T1[i], T2[i]


def crossing(t, y, level):
    i = int(np.argmax(y >= level))
    return t[i - 1] + (level - y[i - 1]) / (y[i] - y[i - 1]) * (t[i] - t[i - 1])


def loop(k, Ti, lag):
    reps = [("k = 5, Ti = 20", f"k = {k}, Ti = {Ti}"),
            (SP, "Fabelica.Interfaces.RealOutput TIC102_SP = if time < 20 then 40 else 45"),
            (DV, "Fabelica.Interfaces.RealOutput HV102_Y = if time < 600 then 50 else 40"),
            ("StopTime = 600, Interval = 0.2", "StopTime = 1200, Interval = 0.2")]
    if not lag:
        reps.append((LOOP_MEAS, "connect(ti102.PV, tic102.u_m);"))
    return run(reps, ["T102_TRUE", "TI102_PV"], 0.5)


def main():
    out = ROOT / "docs/figures/sensordynamik"
    out.mkdir(parents=True, exist_ok=True)
    cases = [(5, 20, False, "ohne Fühlerverzögerung im Kreis: k = 5 kW/K, Ti = 20 s"),
             (5, 20, True, "mit Fühler (50 s, 7 s), derselbe Regler"),
             (2.2, 50, True, "mit Fühler, nachgestellt: k = 2,2 kW/K, Ti = 50 s")]
    with ThreadPoolExecutor(4) as ex:
        step = ex.submit(run, [(SENSOR_IN, "tt102a.u = if time < 10 then 40 else 50;"), ("StopTime = 600, Interval = 0.2", "StopTime = 400, Interval = 0.1")], ["TI102_PV"], 0.1)
        loops = list(ex.map(lambda c: loop(*c[:3]), cases))
        t, (y,) = step.result()

    t50, t90 = crossing(t, y, 45) - 10, crossing(t, y, 49) - 10
    T1, T2 = grid(t50, t90)
    T1r, T2r = grid(round(t50), round(t90))
    print(f"Sprungtest: t50 = {t50:.2f} s, t90 = {t90:.2f} s, t90/t50 = {t90 / t50:.3f}, t63 = {crossing(t, y, 46.32) - 10:.2f} s")
    print(f"Gittersuche: T1 = {T1:.2f} s, T2 = {T2:.2f} s; mit t50, t90 auf ganze Sekunden: T1 = {T1r:.2f} s, T2 = {T2r:.2f} s")
    print("Gittersuche mit den Zeiten des Skripts (41 s, 95 s): T1 = %.2f s, T2 = %.2f s" % grid(41, 95))
    fig, ax = plt.subplots(figsize=(8, 4.4), constrained_layout=True)
    ax.plot(t - 10, y, color="#2563eb", lw=2.2, label="fabelica: Messwert TI102_PV")
    tt = np.linspace(0, 390, 400)
    ax.plot(tt, 40 + 10 * pt2(tt, T1, T2), color="#dc2626", lw=1.2, ls="--", label=f"PT2 aus der Gittersuche: T1 = {T1:.1f} s, T2 = {T2:.1f} s".replace(".", ","))
    ax.plot(tt, 40 + 10 * (1 - np.exp(-tt / (t50 / np.log(2)))), color="#6e7781", lw=1.2, ls=":", label="PT1 mit demselben t50 (zum Vergleich)")
    for tx, lv, name in ((t50, 45, "$t_{50}$"), (t90, 49, "$t_{90}$")):
        ax.plot([0, tx, tx], [lv, lv, 39.5], color="#15803d", lw=0.9)
        ax.text(tx + 4, 40.2, f"{name} = {tx:.1f} s".replace(".", ","), color="#15803d")
    ax.set_xlim(-10, 390)
    ax.set_ylim(39.5, 50.8)
    ax.set_xlabel("Zeit nach dem Sprung in s")
    ax.set_ylabel("Temperatur in °C")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right", fontsize=8)
    fig.savefig(out / "sprungtest.png", dpi=150, facecolor="white")

    fig, axes = plt.subplots(3, 1, figsize=(8.5, 8), sharex=True, constrained_layout=True)
    for ax, (k, Ti, lag, title), (t, (T, M)) in zip(axes, cases, loops):
        ax.plot(t, T, color="#dc2626", lw=1.8, label="wahre Temperatur T102_TRUE")
        ax.plot(t, M, color="#2563eb", lw=1.8, label="Messwert TI102_PV")
        ax.axhline(45, color="#6e7781", lw=0.8, ls=":")
        ax.set_title(title, fontsize=10)
        ax.set_ylim(30, 60)
        ax.set_ylabel("°C")
        ax.grid(alpha=0.3)
        s1, s2 = (t >= 20) & (t < 600), t >= 600
        print(f"{title}: Sprung wahr {T[s1].min():.2f} … {T[s1].max():.2f}, gemessen {M[s1].min():.2f} … {M[s1].max():.2f}; "
              f"Störung wahr bis {T[s2].max():.2f}, gemessen bis {M[s2].max():.2f} °C")
    axes[0].legend(fontsize=8, loc="lower right")
    axes[-1].set_xlabel("Zeit in s")
    fig.savefig(out / "regelkreis.png", dpi=150, facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
