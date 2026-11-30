# Rührkesselreaktor mit exothermer Reaktion: Regeln, Überwachen, Schützen

**Skript:** Thermodynamik, *Reaktionsenthalpien und thermische Effekte in Reaktoren* (exotherme Neutralisation, CSTR, Energie- und Massenbilanz, Rolle der Leittechnik) · **Modell:** [R304.mo](../models/R304.mo) · **Dauer:** etwa 75 Minuten

Eine exotherme Reaktion heizt ihren Reaktor selbst, und je wärmer er wird, desto schneller reagiert sie. Das Skript rechnet die adiabate Erwärmung einer Neutralisation und stellt die Bilanzen des kontinuierlichen Rührkessels (CSTR) auf. Hier läuft ein solcher Kessel: Zulauf, Reaktion, Kühlmantel, Temperaturregelung, ein Alarm und eine Schutzeinrichtung. Sie prüfen die Energiebilanz am laufenden Reaktor, lassen die Kühlwasserpumpe ausfallen und sehen, was die Schutzeinrichtung leistet und was nicht. Die vier Aufgaben der Leittechnik aus dem Skript, *Messen, Regeln, Überwachen, Schützen*, haben hier je ein Bauteil.

## Die Anlage

![Das Modell R304: links der Zulauf über das Handventil HV303, die Messung FT303 und das Absperrventil XV303 mit seinem Antrieb in den Reaktor R304, unten links der Ablauf über HV304; rechts das Kühlwasser über die Pumpe P305 und das Stellventil TV304 in den Kühlmantel W304; rechts oben die Temperaturmessungen TI304 und TZ305 und der Regler TIC304](../img/cstr/01-anlage.png)

- **Zulauf:** je 20 % A und B in 60 % Lösemittel I (Massenanteile), 25 °C, 4 bar. Das Handventil **HV303** stellt den Durchsatz ein (50 %: 0,493 kg/s), **FT303** misst ihn, **XV303** sperrt ihn ab.
- **R304** ist ein geschlossener Rührkesselreaktor (`StirredTankReactor`, 1,25 m³) mit rund 1 m³ Inhalt über einem Gaspolster von 2 bar. Darin reagiert A + B → C mit der Reaktionsenthalpie $\Delta H_R = -2000\ \mathrm{kJ}$ je kg A, bei 80 °C zu 70 %. Die Geschwindigkeit ist $r = k_1\,x_A\,x_B\,e^{-E_a/(R\,T)}$ mit der Temperatur in °C ($k_1 = 19\,863\ \mathrm{kg/(m^3\,s)}$, $E_a = 4608$); um 80 °C verdoppelt sie sich alle 8 K. Das Produkt läuft über **HV304** ab.
- **Kühlung:** Kühlwasser (15 °C) über die Pumpe **P305** und das Stellventil **TV304** durch den Mantel **W304** ($k A = 2\ \mathrm{kW/K}$).
- **Messen und Regeln:** **TI304** misst die Reaktortemperatur, **TIC304** (PI, $k = -1\ \%/\mathrm{K}$, $T_i = 5000\ \mathrm{s}$) stellt TV304. Auf seinem Ausgang liegt ein Analysepunkt **L**.
- **Überwachen:** TI304 meldet über 90 °C den Alarm **TAH304**.
- **Schützen:** **TZ305** ist eine eigene Messstelle oben im Reaktor. Über 95 °C gibt sie dem Antrieb von XV303 den Befehl *Zu*. Der Antrieb (`ValveDriveOpenClose`) hält das Ventil dann zu, bis jemand **XV303_OPEN** gibt.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC304_SP | Sollwert der Reaktortemperatur in °C | 80 °C |
| HV303_Y | Stellung des Handventils im Zulauf in % | 50 % |
| P305_ON | Kühlwasserpumpe ein | ein |
| XV303_OPEN | Zulauf öffnen (nach einer Abschaltung) | aus |
| QY306 | Aktivität des Katalysators in % (0: Abstopper eingespritzt) | 100 % |

Ausgänge: TI304_PV (Reaktortemperatur), TAH304 (Alarm), FI303_PV (Zulauf in kg/s), ZSC303 (Zulauf zu). Im Tab **Variables** finden Sie unter `r304` den Anteil `xA`, die Geschwindigkeit `r` und die Reaktionswärme `Q_reaction` in kW, unter `w304` die Kühlleistung `Q` (negativ: dem Reaktor entzogen).

## Aufgaben

**1. Von Hand: die Neutralisation des Skripts.** Je 1 m³/h Natronlauge und Salzsäure mit 1 mol/L reagieren mit $\Delta H_R = -57\ \mathrm{kJ/mol}$ ($\rho = 1000\ \mathrm{kg/m^3}$, $c_p = 4{,}18\ \mathrm{kJ/(kg\,K)}$). Um wie viel erwärmt sich die Lösung ohne Kühlung?

**2. Von Hand: die Bilanz von R304.** Der Zulauf von 0,493 kg/s kommt mit 25 °C; im Reaktor bei 80 °C ist $x_A = 0{,}0597$ ($c_p = 4{,}18\ \mathrm{kJ/(kg\,K)}$).

- a) Um wie viel würde sich der Zulauf erwärmen, wenn A vollständig und ohne Kühlung umgesetzt würde ($\Delta T_\text{ad}$)?
- b) Wie viel A setzt der Reaktor um, und welche Wärme setzt das frei?
- c) Wie viel davon nimmt der kalte Zulauf auf, und wie viel muss der Mantel abführen? Vergleichen Sie mit dem Beispiel des Skripts.

**3. Normalbetrieb.** Öffnen Sie R304, wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 60× und klicken Sie **Run**. Lesen Sie TI304_PV, die Stellung von TV304, `r304.xA`, `r304.Q_reaction` und `w304.Q` ab und prüfen Sie Ihre Bilanz aus Aufgabe 2.

**4. Der Regelkreis.** Im Tab **Linear analysis** klicken Sie **the run's state now**.

- a) Im Tab **Modes**: Welche Moden hat der Reaktor? Welche Zeitkonstante haben die Anteile `Xi`, und woher kennen Sie diese Zahl?
- b) Im Tab **Bode** der Kanal **tic304.y → tv304.Position (L) → tic304.y (L)**: Phasenreserve, Durchtrittsfrequenz, $M_s$. Warum ist die Verstärkung $k$ des Reglers negativ?

**5. Die Kühlwasserpumpe fällt aus.** Setzen Sie P305_ON auf aus, stellen Sie **Pacing** auf 600× und beobachten Sie TI304_PV, TAH304, ZSC303 und `r304.xA`.

- a) Wann kommt der Alarm, wann löst die Schutzeinrichtung aus?
- b) Linearisieren Sie kurz nach dem Ausfall noch einmal (**the run's state now**). Was ist im Tab **Modes** aus den Moden der Temperatur geworden?
- c) Welche Temperatur erreicht der Reaktor, nachdem XV303 zu ist?

**6. Warum wird es nach der Abschaltung noch heißer?**

- a) Berechnen Sie, um wie viel sich der Reaktor noch erwärmen kann, wenn das A, das bei 95 °C noch in ihm ist ($x_A = 0{,}0394$), ohne Kühlung abreagiert. Vergleichen Sie mit Aufgabe 5 c).
- b) Überbrücken Sie die Schutzeinrichtung (in **Design** den Schaltwert `UpperLimit` von TZ305 auf 200) und wiederholen Sie den Ausfall. Wohin läuft der Reaktor jetzt? Vergleichen Sie mit 5 c).

**7. Den Reaktor abstoppen.** Starten Sie neu (Schaltwert wieder 95), lassen Sie die Pumpe ausfallen, und setzen Sie QY306 auf 0, sobald ZSC303 meldet, dass der Zulauf zu ist. Was geschieht mit der Temperatur?

**8. Zum Nachdenken.**

- a) Ein Bediener gibt XV303_OPEN, während TZ305 noch über 95 °C ist, und lässt den Befehl stehen. Was macht der Antrieb, der bei *Auf* und *Zu* zugleich bleibt, wo er ist? Wie muss die Steuerung den Befehl verknüpfen?
- b) Warum hat die Schutzeinrichtung eine eigene Messstelle TZ305 und benutzt nicht TI304?
- c) Was hätte man am Arbeitspunkt ändern können, damit das Schließen des Zulaufs allein genügt?

## Hinweise

- Der Kühlmantel ist ein `HeatingJacket`, den kaltes Wasser durchströmt; seine Leistung `w304.Q` ist deshalb negativ.
- TIC304 wirkt umgekehrt: Steigt die Temperatur, muss das Kühlventil weiter auf. In `LimPID` (Regelabweichung Sollwert minus Istwert) heißt das $k < 0$.
- Das Gemisch im Modell siedet nicht. In einer echten Anlage würde das Lösemittel oberhalb seines Siedepunkts verdampfen und den Druck treiben; davor schützt ein Sicherheitsventil, das hier fehlt.
- Ein neuer **Run** setzt die Anlage auf ihren Anfang zurück, auch eine ausgelöste Schutzeinrichtung.

## Lösung

??? success "1. Von Hand: die Neutralisation des Skripts"
    $$\dot n = 1\ \mathrm{mol/L} \cdot 1000\ \mathrm{L/h} = 1000\ \mathrm{mol/h}, \qquad \dot Q = 1000\ \mathrm{mol/h} \cdot 57\ \mathrm{kJ/mol} = 57\,000\ \mathrm{kJ/h} = 15{,}8\ \mathrm{kW}$$

    $$\Delta T_\text{adiabat} = \frac{\dot Q}{\dot m\,c_p} = \frac{57\,000\ \mathrm{kJ/h}}{2000\ \mathrm{kg/h} \cdot 4{,}18\ \mathrm{kJ/(kg\,K)}} = 6{,}8\ \mathrm{K}$$

??? success "2. Von Hand: die Bilanz von R304"
    a) Je kg Zulauf reagieren 0,2 kg A:

    $$\Delta T_\text{ad} = \frac{x_{A,\text{zu}}\,|\Delta H_R|}{c_p} = \frac{0{,}2 \cdot 2000\ \mathrm{kJ/kg}}{4{,}18\ \mathrm{kJ/(kg\,K)}} = 95{,}7\ \mathrm{K}$$

    vierzehnmal so viel wie bei der Neutralisation.

    b) $$\dot m_{A,\text{umgesetzt}} = \dot m\,(x_{A,\text{zu}} - x_A) = 0{,}4928\ \mathrm{kg/s} \cdot (0{,}2 - 0{,}0597) = 0{,}0691\ \mathrm{kg/s}$$

    Das ist ein Umsatz von 70 %. Er setzt $\dot Q_R = 0{,}0691 \cdot 2000 = 138{,}3\ \mathrm{kW}$ frei.

    c) Der Zulauf nimmt $\dot m\,c_p\,(T - T_\text{zu}) = 0{,}4928 \cdot 4{,}18 \cdot 55 = 113{,}3\ \mathrm{kW}$ auf. Der Mantel muss $138{,}3 - 113{,}3 = 25{,}0\ \mathrm{kW}$ abführen, so viel wie im Beispiel des Skripts. Die eigentliche Kühlung leistet also der kalte Zulauf; der Mantel nimmt nur den Rest. Das wird in Aufgabe 6 wichtig.

??? success "3. Normalbetrieb"
    TI304_PV bleibt bei 80,0 °C, TV304 steht auf 23,7 %, 0,114 kg/s Kühlwasser fließen, der Mantel hat 67,5 °C. `r304.xA` = 0,0597, `r304.Q_reaction` = 138,3 kW, `w304.Q` = −25,0 kW: Die Bilanz aus Aufgabe 2 geht auf.

??? success "4. Der Regelkreis"
    ![Der Tab Modes im Arbeitspunkt: ein Paar konjugiert komplexer Pole der Reaktortemperatur, vier Moden der Anteile mit 2018 s, der Druck des Gaspolsters und die Manteltemperatur](../img/cstr/02-modes.png)

    a) Die Moden, von langsam nach schnell:

    | Pol in 1/s | $\tau$ | getragen von |
    |---|---|---|
    | $-3{,}46 \cdot 10^{-4} \pm j\,3{,}25 \cdot 10^{-4}$ | 2890 s, $\zeta = 0{,}73$ | Reaktortemperatur und Anteile |
    | $-4{,}96 \cdot 10^{-4}$ (viermal) | 2018 s | die Anteile `Xi` |
    | $-2{,}74 \cdot 10^{-3}$ | 364 s | Druck des Gaspolsters |
    | $-6{,}17 \cdot 10^{-3}$ | 162 s | Manteltemperatur |

    Dazu Pole bei 0: der Integrator des Reglers und die Antriebe, die an ihrem Anschlag stehen. 2018 s ist die Verweilzeit: 994 kg Inhalt durch 0,4928 kg/s Durchsatz. Temperatur und Umsatz sind über die Reaktion gekoppelt und schwingen gedämpft miteinander.

    b) Phasenreserve 51,1° bei $7{,}3 \cdot 10^{-4}\ \mathrm{rad/s}$, keine Grenze der Amplitudenreserve, $M_s = 1{,}47$. Die Strecke von der Stellung von TV304 zur Temperatur hat die Verstärkung −2,47 K/%: Mehr Kühlwasser, kälterer Reaktor. Damit der Kreis gegenkoppelt, muss der Regler auf eine positive Regelabweichung (zu kalt) mit weniger Kühlwasser antworten, also $k < 0$.

??? success "5. Die Kühlwasserpumpe fällt aus"
    ![Echtzeit: nach dem Ausfall der Pumpe steigt TI304_PV erst langsam, dann schneller; TAH304 kommt bei 90 Grad, bei 95 Grad schließt XV303, und die Temperatur steigt trotzdem weiter bis 111 Grad](../img/cstr/04-runaway.png)

    a) Ohne die 25 kW Kühlung steigt die Temperatur, und die Reaktion wird schneller. TAH304 kommt 20 Minuten nach dem Ausfall (90 °C), TZ305 löst nach 28 Minuten aus (95 °C), XV303 ist 5 s später zu.

    b) ![Der Tab Modes kurz nach dem Ausfall: statt des Paares zwei reelle Pole, einer davon mit positivem Realteil](../img/cstr/03-modes-ohne-kuehlung.png)

    Das Paar der Temperatur ist in zwei reelle Pole zerfallen, einer davon liegt rechts: $+3{,}6 \cdot 10^{-5}\ \mathrm{s^{-1}}$. Ohne Kühlung ist der Arbeitspunkt bei 80 °C instabil: Die Wärme der Reaktion wächst mit der Temperatur schneller ($\partial \dot Q_R/\partial T$), als der Zulauf sie mitnimmt ($\dot m\,c_p$). Mit Kühlung war er stabil: Der Mantel nimmt mehr ab, je wärmer der Reaktor wird.

    c) Nach dem Schließen steigt die Temperatur weiter, auf 111,4 °C. Dabei läuft der Reaktor teilweise leer: Ohne Zulauf dehnt sich das Gaspolster, der Füllstand fällt von 1,20 auf 0,85 m.

??? success "6. Warum wird es nach der Abschaltung noch heißer?"
    a) Das A im Reaktor reagiert weiter, aber jetzt ohne kalten Zulauf und ohne Kühlung:

    $$\Delta T = \frac{x_A\,|\Delta H_R|}{c_p} = \frac{0{,}0394 \cdot 2000}{4{,}18} = 18{,}9\ \mathrm{K} \quad\Rightarrow\quad 95 + 18{,}9 = 113{,}9\,{}^\circ\mathrm{C}$$

    Das ist die höchste Temperatur, die die angesammelten Edukte erreichen können (in der Sicherheitstechnik die *MTSR*). Erreicht werden 111,4 °C, etwas weniger, weil mit dem auslaufenden Inhalt auch ein Teil des A den Reaktor verlässt.

    b) Ohne Schutzeinrichtung läuft der Reaktor in einen neuen stationären Zustand bei 107,7 °C: Umsatz 86 %, $x_A = 0{,}027$, 170 kW Reaktionswärme, die der weiter zulaufende kalte Zulauf aufnimmt. Das Schließen des Zulaufs hat den Reaktor also *heißer* gemacht (111,4 statt 107,7 °C): Es nimmt ihm seine wichtigste Kühlung, den Zulauf, und lässt die angesammelten Edukte trotzdem reagieren.

??? success "7. Den Reaktor abstoppen"
    ![Echtzeit: nach dem Ausfall der Pumpe steigt TI304_PV bis 95 Grad; der Abstopper hält die Reaktion an, die Temperatur bleibt bei 95 Grad](../img/cstr/05-abstopper.png)

    Mit QY306 = 0 steht die Reaktion still. Die Temperatur bleibt bei 95,0 °C stehen: Es entsteht keine Wärme mehr, und es geht keine verloren. Eine Schutzeinrichtung für diesen Reaktor muss also mehr tun als den Zulauf schließen: die Reaktion abstoppen, notkühlen oder den Inhalt in eine Vorlage ablassen.

??? success "8. Zum Nachdenken"
    a) Bei *Auf* und *Zu* zugleich bleibt `ValveDriveOpenClose`, wo es ist. Gibt der Bediener *Auf*, bevor die Temperatur fällt, und lässt den Befehl stehen, öffnet das Ventil, sobald TZ305 unter 95 °C fällt, ohne dass jemand die Ursache behoben hat; und löst TZ305 erneut aus, während *Auf* noch ansteht, bleibt das Ventil offen. Die Schutzfunktion muss Vorrang haben: *Auf* nur, wenn keine Auslösung ansteht (`Auf = XV303_OPEN and not TZ305`), und die Auslösung selbst gespeichert, bis sie quittiert ist.

    b) Eine Schutzeinrichtung darf nicht mit dem Fehler ausfallen, vor dem sie schützt. Fällt TI304 aus oder zeigt zu wenig, versagt die Regelung, und die Temperatur steigt; misst TZ305 mit demselben Fühler, merkt auch sie nichts. Deshalb trennt man Betriebs- und Schutzeinrichtung bis zum Sensor (IEC 61511).

    c) Je weniger Edukt sich im Reaktor ansammelt, desto weniger kann nach dem Schließen nachreagieren. Bei höherem Umsatz (wärmer, länger verweilen, weniger Durchsatz) oder verdünnterem Zulauf wäre $x_A$ kleiner und die MTSR niedriger. Das ist der Gedanke hinter Semibatch-Fahrweisen: dosieren nur so schnell, wie die Reaktion verbraucht.
