#!/usr/bin/env python3
"""Übung Reglerauslegung: die Füllstandsregelung L102 (und L102R mit Vorfilter und Vorsteuerung)
mit Sollwertsprung 1,0 auf 1,2 m bei 60 s und Störung (Ablaufventil 50 auf 70 %) bei 1000 s, aus
fabelica (--mo-run). Drei Bilder nach docs/figures/reglerauslegung/:

- einstellung.png: k bei Ti = 200 s verändert, Ti bei k = 500 %/m verändert;
- antiwindup.png: Sollwert 1,0 auf 0,4 m, das Zulaufventil schließt ganz; mit und ohne Anti-Windup;
- vorsteuerung.png: PI allein, Vorfilter T = Ti, Vorsteuerung allein, Vorfilter und Vorsteuerung.

    .venv/bin/python scripts/figures/reglerauslegung.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
"""
import json, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
BIN = os.environ.get("FABELICA_BIN", str(ROOT.parent / "nomosim/src-tauri/target/release/fabelica"))
SP = "Fabelica.Interfaces.RealInput LIC102_SP(start = 1, min = 0.1, max = 1.8)"
DV = "Fabelica.Interfaces.RealInput V102_Y(start = 50, min = 0, max = 100)"


def run(model, reps, exprs=("tank.level", "v101.Position")):
    s = (ROOT / "docs/models" / model).read_text()
    for a, b in reps:
        assert a in s, a
        s = s.replace(a, b)
    p = Path(tempfile.mkdtemp(prefix="l102-")) / model
    p.write_text(s)
    r = subprocess.run([BIN, "--mo-run", str(p), "--every", "1", *exprs], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    return d["t"], [d["values"][e] for e in exprs]


def steps(sp_to=1.2, dv=True, stop=1600):
    return [(SP, f"Fabelica.Interfaces.RealOutput LIC102_SP = if time < 60 then 1 else {sp_to}"),
            (DV, "Fabelica.Interfaces.RealOutput V102_Y = " + ("if time < 1000 then 50 else 70" if dv else "50")),
            ("StopTime = 1800, Interval = 0.5", f"StopTime = {stop}, Interval = 0.5")]


def pi(k, Ti, extra=""):
    return [("k = 50, Ti = 500", f"k = {k}, Ti = {Ti}{extra}")]


def summary(name, t, h, u, w=1.2):
    seg = [(a, b) for a, b in zip(t, h) if 60 <= a < 1000]
    hmax = max(b for _, b in seg)
    ts = next((a - 60 for a, b in reversed(seg) if abs(b - w) > 0.004), 0)
    dist = min(b for a, b in zip(t, h) if a >= 1000)
    print(f"{name}: Überschwingen {(hmax - w) / (w - 1) * 100:.1f} %, Ausregelzeit (±2 %) {ts:.0f} s, "
          f"Ventil höchstens {max(u):.1f} %, nach der Störung tiefster Füllstand {dist:.4f} m")


def plot(ax, t, y, label, color, ls="-"):
    ax.plot([x / 60 for x in t], y, label=label, color=color, lw=1.8, ls=ls)


COLORS = ["#2563eb", "#dc2626", "#15803d", "#a855f7", "#6e7781"]


def main():
    out = ROOT / "docs/figures/reglerauslegung"
    out.mkdir(parents=True, exist_ok=True)
    jobs = {
        **{f"k{k}": ("L102.mo", pi(k, 200) + steps()) for k in (200, 500, 1000, 2000)},
        **{f"Ti{Ti}": ("L102.mo", pi(500, Ti) + steps()) for Ti in (50, 500)},
        "start": ("L102.mo", pi(50, 500) + steps()),
        # (bis 3000 s: der Integrator ohne Anti-Windup baut sich langsam ab)
        "aw": ("L102.mo", pi(500, 200) + steps(0.4, False, 3000)),
        "noaw": ("L102.mo", pi(500, 200, ", Ni = 1e6") + steps(0.4, False, 3000)),
        "vf200": ("L102.mo", pi(500, 200, ", wp = 0") + steps()),
        "vfvs": ("L102R.mo", steps()),
        # (Vorsteuerung allein: der Sollwert ungefiltert an den Regler, das Vorfilter ohne Last)
        "vs": ("L102R.mo", steps() + [("connect(vf102.y, lic102.u_s) annotation(Line(points = {{-18.6, 80}, {-28, 80}}, color = {37, 99, 235}));",
                                       "connect(LIC102_SP, lic102.u_s);")]),
    }
    with ThreadPoolExecutor(4) as ex:
        res = dict(zip(jobs, ex.map(lambda j: run(*j), jobs.values())))
    for k in jobs:
        if k not in ("aw", "noaw"):
            summary(k, res[k][0], *res[k][1])

    fig, axes = plt.subplots(2, 2, figsize=(11, 6.4), sharex=True, constrained_layout=True,
                             gridspec_kw={"height_ratios": [2, 1]})
    for col, (title, keys, labels) in enumerate([
        ("$T_i$ = 200 s, $k$ verändert", ["k200", "k500", "k1000", "k2000"], ["k = 200 %/m", "k = 500 %/m", "k = 1000 %/m", "k = 2000 %/m"]),
        ("$k$ = 500 %/m, $T_i$ verändert", ["Ti50", "k500", "Ti500", "start"], ["Ti = 50 s", "Ti = 200 s", "Ti = 500 s", "Start: k = 50 %/m, Ti = 500 s"]),
    ]):
        for key, lab, c in zip(keys, labels, COLORS):
            t, (h, u) = res[key]
            plot(axes[0, col], t, h, lab, c)
            plot(axes[1, col], t, u, lab, c)
        axes[0, col].set_title(title)
        axes[0, col].legend(fontsize=8, loc="lower right")
        axes[0, col].set_ylim(0.98, 1.3)
        axes[1, col].set_ylim(0, 105)
        axes[1, col].set_xlabel("Zeit in min")
    axes[0, 0].set_ylabel("Füllstand in m")
    axes[1, 0].set_ylabel("Zulaufventil in %")
    for ax in axes.flat:
        ax.grid(alpha=0.3)
        ax.axvline(1, color="#6e7781", lw=0.8, ls=":")
        ax.axvline(1000 / 60, color="#6e7781", lw=0.8, ls=":")
    axes[0, 0].text(1.2, 1.285, "Sollwert 1,2 m", fontsize=8, color="#6e7781", va="top")
    axes[0, 0].text(1000 / 60 + 0.2, 1.285, "Ablauf 70 %", fontsize=8, color="#6e7781", va="top")
    fig.savefig(out / "einstellung.png", dpi=150, facecolor="white")

    fig, axes = plt.subplots(2, 1, figsize=(8, 5.6), sharex=True, constrained_layout=True, gridspec_kw={"height_ratios": [2, 1]})
    for key, lab, c in (("aw", "mit Anti-Windup (Ni = 0,9)", COLORS[0]), ("noaw", "ohne Anti-Windup (Ni = 10⁶)", COLORS[1])):
        t, (h, u) = res[key]
        plot(axes[0], t, h, lab, c)
        plot(axes[1], t, u, lab, c)
        reach = next(a for a, b in zip(t, h) if a > 60 and b <= 0.4)
        reopen = next(a for a, b in zip(t, u) if a > reach and b > 0.5)
        print(f"{lab}: 0,4 m bei {reach:.0f} s, Ventil öffnet wieder bei {reopen:.0f} s, tiefster Füllstand {min(h):.3f} m")
    axes[0].axhline(0.4, color="#6e7781", lw=0.8, ls=":")
    axes[0].set_ylabel("Füllstand in m")
    axes[1].set_ylabel("Zulaufventil in %")
    axes[1].set_xlabel("Zeit in min")
    axes[0].legend(fontsize=9)
    for ax in axes:
        ax.grid(alpha=0.3)
    fig.savefig(out / "antiwindup.png", dpi=150, facecolor="white")

    fig, axes = plt.subplots(2, 1, figsize=(8, 5.6), sharex=True, constrained_layout=True, gridspec_kw={"height_ratios": [2, 1]})
    for key, lab, c in (("k500", "PI allein", COLORS[0]), ("vf200", "Vorfilter T = Ti = 200 s", COLORS[4]),
                        ("vs", "Vorsteuerung allein", COLORS[1]), ("vfvs", "Vorfilter 30 s und Vorsteuerung", COLORS[2])):
        t, (h, u) = res[key]
        plot(axes[0], t, h, lab, c)
        plot(axes[1], t, [min(100, max(0, x)) for x in u], lab, c)
    axes[0].set_ylabel("Füllstand in m")
    axes[1].set_ylabel("Zulaufventil in %")
    axes[1].set_xlabel("Zeit in min")
    axes[0].set_ylim(0.98, 1.3)
    axes[0].legend(fontsize=9, loc="upper right")
    for ax in axes:
        ax.grid(alpha=0.3)
        ax.axvline(1000 / 60, color="#6e7781", lw=0.8, ls=":")
    fig.savefig(out / "vorsteuerung.png", dpi=150, facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
