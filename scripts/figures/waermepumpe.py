#!/usr/bin/env python3
"""log-p-h-Diagramm der Wärmepumpe (Übung Wärmepumpe): der Kreisprozess von WP101R im Beharrungszustand
(--mo-run, die Enthalpien und Drücke am Verdichter, am Kondensator- und am Verdampferaustritt), dazu das
Nassdampfgebiet und der ideale Kreisprozess des Skripts (0 °C / 45 °C, ohne Überhitzung und Unterkühlung,
isentrop), beide aus dem Kältemittel des Modells (Fabelica.Media.R134a, über ein kleines Modell, das die
Sättigungstemperatur abfährt). Bild nach docs/figures/waermepumpe/.

    .venv/bin/python scripts/figures/waermepumpe.py

FABELICA_BIN: das Programm (Vorgabe: die Release-Version im fabelica-Repository daneben).
FABELICA_LIB: wahlweise ein Ordner mit einer Fabelica-Bibliothek, die die eingebaute ersetzt (--lib).
"""
import json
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
SIM, INK, MUTED, GRID = "#2a78d6", "#0b0b0b", "#52514e", "#e4e3df"

# Das Nassdampfgebiet von -25 bis 70 °C (die Stoffwerte sind bis 65 °C angepasst) und der ideale Kreisprozess
DOME = """model Dome
  package M = Fabelica.Media.R134a;
  Real T = 248.15 + time "Sättigungstemperatur in K";
  Real p = M.saturationPressure(T)/1e5;
  Real hl = M.bubbleEnthalpy(M.setSat_T(T))/1e3;
  Real hv = M.dewEnthalpy(M.setSat_T(T))/1e3;
  Real pe = M.saturationPressure(273.15);
  Real pc = M.saturationPressure(318.15);
  Real h1 = M.dewEnthalpy(M.setSat_T(273.15))/1e3 "ideal: gesättigter Dampf bei 0 degC";
  Real h3 = M.bubbleEnthalpy(M.setSat_T(318.15))/1e3 "ideal: siedende Flüssigkeit bei 45 degC";
  M.ThermodynamicState s1 = M.setState_phX(pe, h1*1e3);
  Real h2 = M.isentropicEnthalpy(pc, s1)/1e3 "ideal: isentrop auf den Kondensationsdruck";
  annotation(experiment(StopTime = 95, Interval = 1));
end Dome;
"""


def fabelica(model_text, name, exprs, every=None):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / name
        f.write_text(model_text)
        cmd = [BIN, "--mo-run", str(f), *(["--lib", LIB] if LIB else []), *(["--every", str(every)] if every else []), *exprs]
        return json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)["values"]


def comma(v, _=None):
    return f"{v:g}".replace(".", ",")


def main():
    dome = fabelica(DOME, "Dome.mo", ["p", "hl", "hv", "pe", "pc", "h1", "h2", "h3"], every=1)
    v = {k: a[-1] for k, a in fabelica((ROOT / "docs/models/WP101R.mo").read_text(), "WP101R.mo", [
        "e101.p", "e103.p", "v102.h_in", "v102.h_out", "v102.h_is", "m103.h", "TI101_PV", "TI102_PV", "TI103_PV", "e101.TSat", "COP"]).items()}
    pe, pc = v["e101.p"], v["e103.p"]
    h1, h2, h2s, h3 = v["v102.h_in"], v["v102.h_out"], v["v102.h_is"], v["m103.h"] / 1e3
    ideal = {k: dome[k][-1] for k in ("pe", "pc", "h1", "h2", "h3")}
    # (der Dampfanteil nach dem Ventil: Siede- und Taulinie beim Verdampfungsdruck, zwischen den Stützstellen linear)
    i = next(k for k, p in enumerate(dome["p"]) if p > pe)
    f = (pe - dome["p"][i - 1]) / (dome["p"][i] - dome["p"][i - 1])
    hl, hv = (dome[n][i - 1] + f * (dome[n][i] - dome[n][i - 1]) for n in ("hl", "hv"))
    x4 = (h3 - hl) / (hv - hl)

    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    # (die beiden Äste getrennt: das Gebiet schließt sich erst am kritischen Punkt, bei 40,6 bar, außerhalb des Bilds)
    ax.plot(dome["hl"], dome["p"], color=INK, lw=1.6, zorder=2)
    ax.plot(dome["hv"], dome["p"], color=INK, lw=1.6, zorder=2)
    ax.annotate("Siedelinie\n$x = 0$", (dome["hl"][20], dome["p"][20]), xytext=(-12, 0), textcoords="offset points", ha="right", va="center", color=INK, fontsize=9)
    ax.annotate("Taulinie\n$x = 1$", (dome["hv"][4], dome["p"][4]), xytext=(14, 0), textcoords="offset points", ha="left", va="center", color=INK, fontsize=9)
    ax.text(330, 2.1, "Nassdampfgebiet", color=MUTED, fontsize=9, ha="center")

    # der ideale Kreisprozess des Skripts, gestrichelt
    ip = [ideal["h1"], ideal["h2"], ideal["h3"], ideal["h3"], ideal["h1"]], [ideal["pe"] / 1e5, ideal["pc"] / 1e5, ideal["pc"] / 1e5, ideal["pe"] / 1e5, ideal["pe"] / 1e5]
    ax.plot(*ip, color=MUTED, lw=1.2, ls=(0, (4, 3)), zorder=3, label="ideal (Skript): 0 °C / 45 °C, isentrop, COP %s" % f"{(ideal['h2'] - ideal['h3']) / (ideal['h2'] - ideal['h1']):.2f}".replace(".", ","))

    # der simulierte: 1 Verdichter ein, 2 aus, 3 Kondensator aus, 4 nach dem Expansionsventil
    ax.plot([h1, h2, h3, h3, h1], [pe, pc, pc, pe, pe], color=SIM, lw=2.2, zorder=4, label="WP101R, simuliert: COP %s" % f"{v['COP']:.2f}".replace(".", ","))
    ax.plot([h1, h2s], [pe, pc], color=SIM, lw=1, ls=":", zorder=4)
    ax.plot([h1, h2, h3, h3], [pe, pc, pc, pe], "o", ms=7, color=SIM, mec="white", mew=1.5, zorder=5)
    ax.plot([h2s], [pc], "o", ms=5, color="white", mec=SIM, mew=1.2, zorder=5)
    labels = [(h1, pe, "1: %s °C, %s kJ/kg" % (comma(round(v["TI101_PV"], 1)), comma(round(h1, 1))), (8, -14), "left"),
              (h2, pc, "2: %s °C, %s kJ/kg" % (comma(round(v["TI102_PV"], 1)), comma(round(h2, 1))), (8, 8), "left"),
              (h2s, pc, "2s: %s kJ/kg" % comma(round(h2s, 1)), (-6, 8), "right"),
              (h3, pc, "3: %s °C, %s kJ/kg" % (comma(round(v["TI103_PV"], 1)), comma(round(h3, 1))), (-8, 8), "right"),
              (h3, pe, "4: %s °C, $x$ = %s" % (comma(round(v["e101.TSat"], 1) + 0.0), comma(round(x4, 2))), (8, -14), "left")]
    for x, y, s, off, ha in labels:
        ax.annotate(s, (x, y), xytext=off, textcoords="offset points", ha=ha, color=SIM, fontsize=9)
    ax.annotate("Verdichter", ((h1 + h2) / 2, (pe * pc) ** 0.5), xytext=(10, 0), textcoords="offset points", color=MUTED, fontsize=9)
    ax.annotate("Expansionsventil", (h3, 4.5), xytext=(285, 4.5), textcoords="data", ha="left", va="center", color=MUTED, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.8))
    ax.annotate("Kondensator  %s bar" % comma(round(pc, 2)), ((h3 + h2) / 2, pc), xytext=(0, -14), textcoords="offset points", ha="center", color=MUTED, fontsize=9)
    ax.annotate("Verdampfer  %s bar" % comma(round(pe, 3)), ((h3 + h1) / 2, pe), xytext=(0, 6), textcoords="offset points", ha="center", color=MUTED, fontsize=9)

    ax.set_yscale("log")
    ax.set_ylim(1, 20)
    ax.set_xlim(150, 490)
    ax.yaxis.set_major_locator(matplotlib.ticker.FixedLocator([1, 1.5, 2, 3, 4, 5, 7, 10, 15, 20]))
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(comma))
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlabel("spezifische Enthalpie $h$ in kJ/kg", color=INK)
    ax.set_ylabel("Druck $p$ in bar", color=INK)
    ax.set_title("R134a: der Kreisprozess der Wärmepumpe WP101R im log-p-h-Diagramm", color=INK, fontsize=11, loc="left")
    ax.grid(color=GRID, lw=0.8, which="both")
    ax.tick_params(colors=MUTED)
    for s in ax.spines.values():
        s.set_color("#c3c2b7")
    ax.legend(loc="lower center", bbox_to_anchor=(0.46, 0.02), frameon=False, fontsize=9)
    out = ROOT / "docs/figures/waermepumpe"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "logph.png", dpi=150, facecolor="white")
    print("wrote", out / "logph.png")
    print("ideal: p %.3f / %.3f bar, h1 %.2f, h2 %.2f, h3 %.2f kJ/kg" % (ideal["pe"] / 1e5, ideal["pc"] / 1e5, ideal["h1"], ideal["h2"], ideal["h3"]))
    print("WP101R: p %.3f / %.3f bar, h1 %.2f, h2s %.2f, h2 %.2f, h3 %.2f kJ/kg, x4 %.3f, COP %.3f" % (pe, pc, h1, h2s, h2, h3, x4, v["COP"]))


if __name__ == "__main__":
    main()
