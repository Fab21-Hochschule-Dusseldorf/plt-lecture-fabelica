#!/usr/bin/env python3
"""Temperaturverlauf entlang der Platte (Übung Wärmeübertrager: Datenblatt und k-Wert): W201 mit
dem k aus dem Datenblatt, im Betriebspunkt des Datenblatts und mit halbem Massenstrom 2, aus
fabelica (--mo-run) gegen die analytische Lösung des Skripts. Bild nach docs/figures/waermetauscher/.

    .venv/bin/python scripts/figures/waermetauscher.py

FABELICA_BIN, FABELICA_LIB: wie in plattenwaermetauscher.py.
"""
import matplotlib.pyplot as plt

from plattenwaermetauscher import ROOT, legend, panel, profile, run

K = "K = 8923"  # (W/(m2 K): Aufgabe 2; das Modell hat einen Platzhalter)


def main():
    N = 20
    xs = [k / N for k in range(N + 1)]
    names = [f"w201.{s}[{k}]" for s in ("TP", "TS") for k in range(1, N + 2)]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharey=True, constrained_layout=True)
    for ax, (title, F2) in zip(axes, [("Betriebspunkt des Datenblatts", 0.75), ("Massenstrom 2 halbiert", 0.375)]):
        v = run("W201.mo", names, (("K = 5000", K), ("F2(start = 0.75", f"F2(start = {F2}")))
        tp, ts = [v[f"w201.TP[{k}]"] for k in range(1, N + 2)], [v[f"w201.TS[{k}]"] for k in range(1, N + 2)]
        # (Produktseite Wasser 2, kalt; Serviceseite Wasser 1, warm; cp 4184 J/(kg K). TP, TS und
        # profile() zählen x in Richtung von Wasser 2; das Bild wie das Skript in Richtung des warmen
        # Wassers 1, also gespiegelt)
        mirror = lambda x: [1 - s for s in x]
        ana = lambda x, F2=F2: profile(mirror(x), F2 * 4184, 0.75 * 4184, 8923 * 0.69, 10, 75, True)
        panel(ax, f"{title}: $\\dot m_2$ = {F2:g} kg/s".replace(".", ","), mirror(xs), (tp, ts), ana, ("Wasser 2 ←", "Wasser 1 →"),
              "Anteil der Austauschfläche $x$ in Strömungsrichtung von Wasser 1")
        a = ana(mirror(xs))
        print(f"{title}: TA2 {tp[-1]:.2f} (analytisch {a[0][-1]:.2f}), TA1 {ts[0]:.2f} (analytisch {a[1][0]:.2f}) °C, "
              f"Abstand am Eintritt von Wasser 1 {ts[-1] - tp[-1]:.2f}, an seinem Austritt {ts[0] - tp[0]:.2f} K, "
              f"größte Abweichung {max(abs(p - q) for p, q in zip(tp + ts, a[0] + a[1])):.3f} K")
    axes[0].set_ylabel("Temperatur in °C")
    legend(fig)
    out = ROOT / "docs/figures/waermetauscher"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "profil.png", dpi=150, facecolor="white")
    print("wrote", out / "profil.png")


if __name__ == "__main__":
    main()
