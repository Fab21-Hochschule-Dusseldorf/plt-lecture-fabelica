# 3-Wege-Mischventil: Massen- und Energiebilanz

**Skript:** Thermodynamik, *Aufgabe: Massen- und Energiebilanz an einem 3-Wege-Mischventil* · **Modell:** [M101.mo](../models/M101.mo), Lösung der Erweiterung [M101R.mo](../models/M101R.mo) · **Dauer:** etwa 30 Minuten

Ein 3-Wege-Mischventil mischt Heißwasser und Kaltwasser zu einem Strom gewünschter Temperatur. Im Skript rechnen Sie die Bilanz von Hand. Hier prüfen Sie sie an einer Anlage, die sich nach genau dieser Bilanz verhält. Ein Ventil kennt allerdings keine Massenströme, nur Stellungen und Drücke: Welche Ströme sich einstellen, entscheidet die Anlage.

## Die Anlage

![Das Modell M101: Heißwasser von links oben über die Messstelle FT101 an Weg A des Mischventils TV103, Kaltwasser von links unten über FT102 an Weg B, die Mischung über den Wärmeverlust E103, die Messstelle FT/TT103 und das Handventil HV104 zum Abfluss](../img/mischventil/01-anlage.png)

- **hot** und **cold** sind Wasser bei 3 bar, mit 80 °C und 20 °C.
- **TV103** ist das Mischventil mit linearer Kennlinie und $K_{vs} = 10\ \mathrm{m^3/h}$. Seine Stellung $y$ öffnet Weg A (heiß) und schließt im selben Maß Weg B (kalt).
- **E103** steht für den Wärmeverlust an die Umgebung. Er ist ein kleines Volumen, dem die Leistung QV103 entzogen wird.
- **HV104** ist ein Handventil zum Abfluss bei 1 bar.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TV103_Y | Stellung des Mischventils in %, Weg A | 50 % |
| QV103 | Wärmeverlust in kW | 0 kW |

Ausgänge: FI101_PV, FI102_PV und FI103_PV (Massenströme heiß, kalt und Mischung in kg/s), TI103_PV (Mischtemperatur in °C).

## Aufgaben

**1. Von Hand.** Zulauf A: $\dot m_A = 1{,}2\ \mathrm{kg/s}$, $T_A = 80\,{}^\circ\mathrm{C}$. Zulauf B: $T_B = 20\,{}^\circ\mathrm{C}$. Die Mischung soll $T_\text{out} = 40\,{}^\circ\mathrm{C}$ haben; $c_p = 4{,}18\ \mathrm{kJ/(kg\,K)}$.

- a) Bestimmen Sie $\dot m_B$ und $\dot m_\text{out}$ für adiabates Mischen.
- b) Das Ventil verliert $\dot Q_\text{Verlust} = 5\ \mathrm{kW}$ an die Umgebung. Wie ändert sich $T_\text{out}$?

**2. In fabelica auf 40 °C stellen.**

1. Öffnen Sie M101 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time**, stellen Sie **Pacing** auf 5× und klicken Sie **Run**.
3. Im Tab **Signals** setzen Sie TV103_Y so, dass TI103_PV 40 °C zeigt.
4. Lesen Sie die drei Massenströme ab.

Erfüllen sie die Bilanz aus Aufgabe 1a?

**3. Die Stellung erklären.** Bei welcher Stellung haben Sie 40 °C erreicht? Begründen Sie diesen Wert ohne Simulation, aus der linearen Kennlinie und den gleichen Vordrücken beider Zuläufe.

**4. Warum nicht genau 1,2 kg/s?** Der heiße Massenstrom ist bei 40 °C nicht genau der aus der Aufgabe. Was legt das Mischventil fest, und was legt den Gesamtstrom fest? Mit welchem Bauteil der Anlage würden Sie $\dot m_A = 1{,}2\ \mathrm{kg/s}$ einstellen?

**5. Wärmeverlust.** Setzen Sie QV103 auf 5. Um wie viel sinkt TI103_PV? Vergleichen Sie mit Aufgabe 1b.

**6. Erweiterung: Temperaturregelung TIC103.** Halten Sie 40 °C mit einem PI-Regler statt von Hand.

1. Wechseln Sie in **Design** und löschen Sie den Eingang TV103_Y.
2. Platzieren Sie mit einem Doppelklick ins Diagramm `LimPID` (Modelica.Blocks.Continuous.LimPID) und einen `Constant` mit 40 als Sollwert.
3. Verbinden Sie:
    - den Sollwert mit `u_s`,
    - TI103_PV mit `u_m`,
    - `y` mit der Stellung von TV103.
4. Stellen Sie die Begrenzung auf 0…100 % (`yMax = 100`, `yMin = 0`).

Geben Sie mit QV103 = 5 kW eine Störung auf. Wie reagiert der Regler, und wo steht das Ventil danach?

## Hinweise

- Die Mischung braucht einige Sekunden, bis sie an TT103 ankommt: E103 und die Leitungen haben ein Volumen. Lesen Sie die Werte erst ab, wenn sie sich nicht mehr ändern.
- Jede Variable der Anlage können Sie im Baum **Model · Variables** links ankreuzen und plotten, z. B. `tv103.AB.p`, den Druck hinter dem Ventil.

## Lösung

??? success "1. Von Hand"
    a) Ohne Verlust bleibt die Enthalpie erhalten:

    $$\dot m_A\,c_p\,(T_A - T_\text{out}) = \dot m_B\,c_p\,(T_\text{out} - T_B)$$

    $$\dot m_B = \dot m_A\,\frac{T_A - T_\text{out}}{T_\text{out} - T_B} = 1{,}2\ \mathrm{kg/s}\cdot\frac{40\ \mathrm{K}}{20\ \mathrm{K}} = 2{,}4\ \mathrm{kg/s}, \qquad \dot m_\text{out} = \dot m_A + \dot m_B = 3{,}6\ \mathrm{kg/s}$$

    b) Der Verlust senkt die Austrittstemperatur, die Massenströme bleiben:

    $$\Delta T = \frac{\dot Q_\text{Verlust}}{\dot m_\text{out}\,c_p} = \frac{5\ \mathrm{kW}}{3{,}6\ \mathrm{kg/s}\cdot 4{,}18\ \mathrm{kJ/(kg\,K)}} = 0{,}33\ \mathrm{K}, \qquad T_\text{out} = 39{,}67\,{}^\circ\mathrm{C}$$

??? success "2.–4. In fabelica"
    ![Echtzeit: TV103_Y auf 33,3 %, die Mischtemperatur TI103_PV bei 40,0 °C, die Massenströme 1,19, 2,38 und 3,57 kg/s](../img/mischventil/02-40-grad.png)

    Bei **TV103_Y = 33,3 %** zeigt TI103_PV 40,0 °C. Dabei fließen FI101_PV = 1,19 kg/s, FI102_PV = 2,38 kg/s und FI103_PV = 3,57 kg/s. Das Verhältnis $\dot m_B/\dot m_A = 2{,}0$ ist das aus der Bilanz.

    Zur Stellung: Beide Zuläufe kommen mit 3 bar und münden in denselben Mischpunkt. Über beiden Wegen liegt also derselbe Druckabfall. Bei linearer Kennlinie ist $K_v$ proportional zur Stellung, und der Massenstrom bei gleichem Druckabfall proportional zu $K_v$:

    $$\frac{\dot m_A}{\dot m_B} = \frac{y}{100\,\% - y} = \frac{1}{2} \quad\Rightarrow\quad y = 33{,}3\,\%$$

    Das Mischventil legt also nur das **Verhältnis** fest. Der **Gesamtstrom** folgt aus allen Widerständen zwischen 3 bar und 1 bar, hier vor allem aus HV104. Um $\dot m_A = 1{,}2\ \mathrm{kg/s}$ einzustellen, öffnet man HV104 etwas weiter; die Stellung des Mischventils bleibt dabei 33,3 %.

??? success "5. Wärmeverlust"
    ![Mit 5 kW Wärmeverlust sinkt TI103_PV auf 39,66 °C](../img/mischventil/03-verlust.png)

    TI103_PV sinkt auf **39,66 °C**, also um 0,34 K. Die Massenströme ändern sich nicht. Die 0,01 K Unterschied zur Handrechnung kommen von $c_p$: Das Modell rechnet mit 4,184 statt 4,18 kJ/(kg K) und mit 3,57 statt 3,6 kg/s.

??? success "6. Temperaturregelung"
    Die fertige Anlage ist [M101R.mo](../models/M101R.mo): LimPID mit $k = 2\ \%/\mathrm{K}$ und $T_i = 5\ \mathrm{s}$, Ausgang auf 0…100 % begrenzt. Nach dem Start fährt der Regler das Ventil auf 33,3 %. Mit 5 kW Verlust öffnet er Weg A etwas weiter, auf 33,9 %, und hält wieder 40 °C. Das ist die Aufgabe des I-Anteils: Ein reiner P-Regler bliebe um eine Regelabweichung unter 40 °C.

    Die Verbindung vom Regler zum Ventil trägt einen Analysepunkt **L**. Im Tab **Linear analysis** liefert ein Klick auf **steady state** den offenen Regelkreis: Phasenreserve 122° bei 0,56 rad/s, ohne Grenze der Amplitudenreserve. Der Kreis ist also sehr gut gedämpft, und man könnte $k$ deutlich erhöhen.
