#!/usr/bin/env python3
"""Abbildung der Übung Pumpe aus fabelica (--mo-run, Modell P201): Pumpenkennlinien bei 100 % und
bei der Drehzahl für 50 m³/h, die Anlagenkennlinie mit offener und mit angedrosselter Drossel, die
Betriebspunkte der drei Regelungsarten und ihre hydraulische Leistung. Bild nach
docs/figures/pumpe/; die Zahlen der Lösung druckt es aus.

    .venv/bin/python scripts/figures/pumpe.py
"""
import matplotlib.pyplot as plt

from ventil import C, INK, INK2, ROOT, de, komma, run

RHO_G = 995.586 * 9.80665  # (Wasser des Modells, Normfallbeschleunigung)
N50, Y_DROSSEL, Y_BYPASS = 51.29, 18.48, 58.08  # (Stellungen für 50 m³/h, gefunden mit Läufen von P201)
EX = ["FI201_PV", "FI202_PV", "p201.dP", "(PI201_PV - 1)*FI201_PV/36"]


def ramp(name, start):
    """Eingang name als Rampe 0 ... 100 % in 100 s statt fest."""
    return ((f"Fabelica.Interfaces.RealInput {name}(start = {start}, min = 0, max = 100)", f"Modelica.Blocks.Sources.Ramp {name}(height = 100, duration = 100)"),
            (f"connect({name}, ", f"connect({name}.y, "), ("StopTime = 60", "StopTime = 100"))


def fixed(name, start, value):
    return ((f"{name}(start = {start}", f"{name}(start = {value}"),)


def curve(*subs):
    v = run("P201.mo", ["FI201_PV", "p201.dP"], [s for sub in subs for s in sub], every=0.5)
    return v["FI201_PV"], [p * 1e5 / RHO_G for p in v["p201.dP"]]


def point(*subs):
    v = run("P201.mo", EX, [s for sub in subs for s in sub])
    return {k: x[-1] for k, x in v.items() if k != "t"}


def main():
    pts = {"Nennpunkt": point(), "Drehzahl": point(fixed("P201_N", 100, N50)), "Drossel": point(fixed("FV202_Y", 100, Y_DROSSEL)),
           "Bypass": point(fixed("FV203_Y", 0, Y_BYPASS)), "Drehzahl 50 %": point(fixed("P201_N", 100, 50))}
    for k, p in pts.items():
        print(f"{k}: Pumpe {p['FI201_PV']:.2f} m3/h, Anlage {p['FI202_PV']:.2f} m3/h, dP {p['p201.dP']:.4f} bar = {p['p201.dP'] * 1e5 / RHO_G:.2f} m, "
              f"P hydr. {p['(PI201_PV - 1)*FI201_PV/36']:.3f} kW")
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.7, 1]}, constrained_layout=True)
    # Pumpenkennlinien: die Drossel von zu nach auf, dann der Bypass von zu nach auf
    for n, color, ls in ((100, C[0], "-"), (N50, C[0], "--")):
        q1, h1 = curve(ramp("FV202_Y", 100), fixed("P201_N", 100, n))
        q2, h2 = curve(ramp("FV203_Y", 0), fixed("P201_N", 100, n))
        ax.plot(q1 + q2, h1 + h2, color=color, ls=ls, label=f"Pumpe, n = {de(n, 1).replace(',0', '')} %")
    # Anlagenkennlinien: die Drehzahl von 0 nach 100 %
    for y, ls, lab in ((100, "-", "Anlage, Drossel offen"), (Y_DROSSEL, "--", f"Anlage, Drossel {de(Y_DROSSEL, 1)} %")):
        q, h = curve(ramp("P201_N", 100), fixed("FV202_Y", 100, y))
        ax.plot(q, h, color=C[1], ls=ls, label=lab)
    for k, dx, dy, ha in (("Nennpunkt", 6, 4, "left"), ("Drehzahl", 6, -12, "left"), ("Drossel", 6, 4, "left"), ("Bypass", -4, 8, "right")):
        p = pts[k]
        ax.plot(p["FI201_PV"], p["p201.dP"] * 1e5 / RHO_G, "o", ms=7, color=INK, mec="white", mew=1.5, zorder=5)
        ax.annotate(k, (p["FI201_PV"], p["p201.dP"] * 1e5 / RHO_G), xytext=(dx, dy), textcoords="offset points", ha=ha, color=INK)
    ax.set(xlim=(0, 220), ylim=(0, 55), xlabel="Förderstrom der Pumpe Q in m³/h", ylabel="Förderhöhe H in m")
    ax.set_title("Kennlinien und Betriebspunkte (P201)", color=INK, loc="left")
    ax.legend(loc="upper right", labelcolor=INK)
    names = ["Nennpunkt", "Drehzahl", "Drossel", "Bypass"]
    vals = [pts[k]["(PI201_PV - 1)*FI201_PV/36"] for k in names]
    bars = bx.bar(names, vals, color=C[0], width=0.6)
    for b, v in zip(bars, vals):
        bx.annotate(f"{de(v, 2)} kW", (b.get_x() + b.get_width() / 2, v), xytext=(0, 3), textcoords="offset points", ha="center", color=INK)
    bx.set(ylim=(0, 12.5), ylabel="$P = \\Delta p \\cdot Q$ in kW")
    bx.set_title("Hydraulische Leistung der Pumpe", color=INK, loc="left")
    bx.grid(axis="x", visible=False)
    bx.tick_params(axis="x", colors=INK)
    out = ROOT / "docs/figures/pumpe"
    out.mkdir(parents=True, exist_ok=True)
    komma(fig)
    bx.set_xticks(range(len(names)), [f"{k}\n{de(pts[k]['FI202_PV'], 0)} m³/h" for k in names])  # (die Kategorien wieder als Namen, mit dem Strom zur Anlage)
    fig.savefig(out / "01-kennlinien.png", dpi=150, facecolor="white")
    print("wrote", out / "01-kennlinien.png")


if __name__ == "__main__":
    main()
