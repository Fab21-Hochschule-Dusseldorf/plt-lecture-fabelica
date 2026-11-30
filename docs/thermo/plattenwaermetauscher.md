# Plattenwärmeübertrager: Auslegung, Gleich- und Gegenstrom, Regelung

**Skript:** Thermodynamik, *Seminar: Simulation und Regelung eines Plattenwärmeübertragers*; dazu *Technik: Wärmeübertrager in der Verfahrenstechnik*, Abschnitt Plattenwärmetauscher (Temperaturverlauf, $\Delta T_{m,\log}$) · **Modell:** [W202.mo](../models/W202.mo), Lösung der Erweiterung [W202R.mo](../models/W202R.mo) · **Dauer:** etwa 90 Minuten

Im Seminar legen Sie einen Plattenwärmeübertrager aus, in dem Heißwasser ein Öl von 20 °C auf 58 °C erwärmt. Die Auslegung beruht auf der mittleren logarithmischen Temperaturdifferenz. Das Modell löst dagegen die gekoppelten Differentialgleichungen des Skripts entlang der Platte. Es zeigt also, ob die Fläche reicht, wie die Temperaturen im Gleich- und im Gegenstrom verlaufen und wie schnell der Apparat auf Störungen antwortet. Zum Schluss regeln Sie die Öltemperatur mit dem Wasserventil und sehen, warum das schwieriger ist, als es aussieht.

## Die Anlage

![Das Modell W202: oben Öl aus dem Zulauf feed_oil durch den Plattenwärmeübertrager W202 von P1 nach P2, über die Messstelle TT203 zum Ablauf; unten Heißwasser aus 3 bar über das Regelventil TV202 und die Messstelle FT202 von S1 nach S2 durch W202, über TT204 zum Rücklauf](../img/plattenwaermetauscher/01-anlage.png)

- **feed_oil** liefert das Öl mit vorgegebenem Massenstrom und vorgegebener Temperatur, wie eine mengengeregelte Pumpe (`Modelica.Fluid.Sources.MassFlowSource_T`). Das Netzelement **oil** gibt dem Ölnetz sein Medium, `Fabelica.Media.ThermalOil`: $c_p = 2200\ \mathrm{J/(kg\,K)}$, $\rho = 870\ \mathrm{kg/m^3}$.
- **hot** ist Heißwasser bei 3 bar mit vorgegebener Temperatur (`Modelica.Fluid.Sources.Boundary_pT`). Es fließt über das Regelventil **TV202** (lineare Kennlinie, $K_{vs} = 6{,}3\ \mathrm{m^3/h}$) und die Messstelle **FT202** durch den Wärmeübertrager zum Rücklauf bei 1 bar.
- **W202** ist der Plattenwärmeübertrager (`Fabelica.Process.HeatExchangers.PlateHeatExchanger`): $A = 3{,}90\ \mathrm{m^2}$, $k = 600\ \mathrm{W/(m^2\,K)}$ (Parameter **Area** und **K**), Gegenstrom (Parameter **Arrangement**), je Seite 5 l Inhalt. Das Öl fließt von P1 nach P2, das Wasser von S1 nach S2.
- **TT203** und **TT204** messen die Austrittstemperaturen von Öl und Wasser.

So rechnet W202: Er teilt die Platte in $N = 20$ gleich breite Streifen. In jedem Streifen ist jede Seite ein ideal durchmischtes Volumen, und durch die Platte geht $\dot Q_i = k\,\frac{A}{N}\,(\bar T_{W,i} - \bar T_{\ddot O,i})$, mit $\bar T$ dem Mittel aus Ein- und Austrittstemperatur des Streifens. Für $N \to \infty$ sind das die gekoppelten Differentialgleichungen des Skripts,

$$\dot C_W\,\frac{\mathrm dT_W}{\mathrm dx} = -k\,A\,(T_W - T_{\ddot O}), \qquad \dot C_{\ddot O}\,\frac{\mathrm dT_{\ddot O}}{\mathrm dx} = \pm\,k\,A\,(T_W - T_{\ddot O}),$$

mit $x$ dem Anteil der Fläche in Strömungsrichtung des warmen Mediums (wie im Skript), $\dot C = \dot m\,c_p$, dem Pluszeichen im Gleichstrom und dem Minuszeichen im Gegenstrom. Mit 20 Streifen weicht das Modell hier um weniger als 0,01 K von der analytischen Lösung ab.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| F201 | Massenstrom Öl in kg/s | 0,9 kg/s |
| T201 | Eintrittstemperatur Öl in °C | 20 °C |
| T202 | Eintrittstemperatur Wasser in °C | 80 °C |
| TV202_Y | Stellung des Regelventils TV202 in % | 48,6 % |

Ausgänge: TI203_PV (Austrittstemperatur Öl in °C), TI204_PV (Austrittstemperatur Wasser in °C), FI202_PV (Massenstrom Wasser in kg/s). Am Symbol von W202 steht die übertragene Leistung in kW (`w202.Q`). Den Temperaturverlauf enthalten `w202.TP[k]` (Öl) und `w202.TS[k]` (Wasser), $k = 1 \dots 21$, nebeneinander an derselben Stelle der Platte, gezählt in Strömungsrichtung des Öls: `[1]` am Öleintritt P1, `[21]` am Ölaustritt P2. Im Gegenstrom liegt `[k]` damit bei $x = 1 - (k-1)/20$, im Gleichstrom bei $x = (k-1)/20$.

## Aufgaben

**1. Auslegung (von Hand).** Die Daten des Seminars: Wasser tritt mit 80 °C ein, 1,2 kg/s, $c_p = 4182\ \mathrm{J/(kg\,K)}$. Öl tritt mit 20 °C ein, 0,9 kg/s, $c_p = 2200\ \mathrm{J/(kg\,K)}$, und soll mit 58 °C austreten.

- a) Das Wasser soll zunächst mit 60 °C austreten. Vergleichen Sie die Leistung, die das Wasser abgibt, mit der, die das Öl braucht. Mit welcher Temperatur tritt das Wasser tatsächlich aus?
- b) Berechnen Sie $\Delta T_{m,\log}$ im Gegenstrom und die nötige Fläche für $k = 600\ \mathrm{W/(m^2\,K)}$.

**2. Gleichstrom (von Hand).** Welche $\Delta T_{m,\log}$ und welche Fläche bräuchte ein Gleichstrom-Wärmeübertrager für dieselben vier Temperaturen?

**3. Temperaturverlauf (von Hand).** Im Skript ändert sich die Differenz $\theta = T_w - T_k$ entlang der Fläche wie $\theta(x) = \theta(0)\,e^{-k\,\mu\,A\,x}$.

- a) Berechnen Sie $\mu$ und $k\,\mu\,A$ für den Gegenstrom mit $A = 3{,}90\ \mathrm{m^2}$. Was bedeutet das Vorzeichen? Wo ist die Differenz am größten? Wie hängt $e^{-k\,\mu\,A}$ mit den beiden Temperaturdifferenzen aus Aufgabe 1b zusammen?
- b) Berechnen Sie mit den Gegenstromformeln des Skripts die Temperatur von Öl und Wasser in der Mitte der Platte, $x = 0{,}5$.
- c) Im Gleichstrom ist der Verlauf durch die Eintrittstemperaturen allein bestimmt. Mit welcher Temperatur tritt das Öl bei $A = 3{,}90\ \mathrm{m^2}$ im Gleichstrom aus?

**4. Die Auslegung in fabelica prüfen.**

1. Öffnen Sie W202 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time** und klicken Sie **Run**.
3. Lesen Sie nach etwa 30 s im Tab **Signals** TI203_PV, TI204_PV und FI202_PV ab, am Symbol von W202 die Leistung.

Stimmen die Werte mit der Auslegung aus Aufgabe 1 überein? Warum steht TV202_Y auf 48,6 %? (Wasser hat 995,6 kg/m³; über dem Ventil liegen fast die ganzen 2 bar.)

Im Betrieb verschmutzen die Platten, und $k$ sinkt. Setzen Sie im **Design** bei W202 **K** auf 480 W/(m² K), 20 % weniger, und lassen Sie die Anlage wieder laufen. Wie warm wird das Öl? Erreicht es 58 °C, wenn Sie das Ventil ganz öffnen (TV202_Y = 100 %)? Setzen Sie **K** danach wieder auf 600.

**5. Gegenstrom und Gleichstrom in fabelica.**

1. Wechseln Sie auf **Simulate**, klicken Sie **Run** und kreuzen Sie im Baum **Model · variables** unter w202 einige Werte von `TP` und `TS` an, etwa `[1]`, `[11]` und `[21]`. Vergleichen Sie mit Aufgabe 3a und 3b.
2. Stellen Sie im **Design** bei W202 den Parameter **Arrangement** auf `ParallelFlow` und klicken Sie wieder **Run**. Wie warm wird das Öl jetzt? Vergleichen Sie mit Aufgabe 3c.
3. Setzen Sie **Area** auf Ihre Fläche aus Aufgabe 2. Erreicht das Öl nun 58 °C?

Setzen Sie danach **Arrangement** und **Area** wieder zurück.

**6. Störungen im Trend.** In **Real time** stellt fabelica die Ausgänge über dem Diagramm als Trend dar.

- a) Erhöhen Sie T202 von 80 auf 90 °C. Sagen Sie vorher voraus, um wie viel die Öltemperatur steigt; Ihr Ergebnis aus Aufgabe 4 genügt dafür. Welche der beiden Austrittstemperaturen antwortet zuerst, und warum?
- b) Setzen Sie T202 zurück auf 80 °C und senken Sie dann F201 um 30 % auf 0,63 kg/s. Wie warm wird das Öl, und wie ändert sich die Leistung?

In beiden Fällen weicht das Öl deutlich von 58 °C ab. Das soll ein Regler verhindern.

**7. Erweiterung: Temperaturregelung TIC203.** Halten Sie das Öl mit einem PI-Regler auf 58 °C. Der Regler stellt das Wasserventil.

1. Wechseln Sie in **Design** und löschen Sie den Eingang TV202_Y.
2. Platzieren Sie mit einem Doppelklick ins Diagramm `LimPID` (Modelica.Blocks.Continuous.LimPID) und einen `Constant` mit 58 als Sollwert.
3. Verbinden Sie:
    - den Sollwert mit `u_s`,
    - TI203_PV mit `u_m`,
    - `y` mit der Stellung von TV202.
4. Stellen Sie den Regler ein: PI (`controllerType`), $k = 10\ \%/\mathrm K$, $T_i = 3\ \mathrm s$, Begrenzung 0…100 % (`yMax = 100`, `yMin = 0`).
5. Klicken Sie mit der rechten Maustaste auf die Verbindung von `y` zum Ventil und wählen Sie **Analysis point: Loop transfer, opened here (L)**.

Prüfen Sie den Regelkreis:

- a) Starten Sie in **Real time**. Wo steht das Ventil, wenn das Öl 58 °C hat? Linearisieren Sie dort: Tab **Linear analysis**, **steady state**. Welche Phasenreserve hat der Kreis?
- b) Senken Sie F201 auf 0,63 kg/s. Was passiert?
- c) Linearisieren Sie auch dort (**steady state**). Erklären Sie das Verhalten aus b). Fügen Sie dazu im Panel TI203_PV als Ausgang hinzu (**+ output**): Der Kanal vom Eingang des Analysepunkts zu TI203_PV ist die Strecke vom Ventil zur Öltemperatur. Wie stark ändert sich ihre Verstärkung zwischen den beiden Betriebspunkten?
- d) Abhilfe: Stellen Sie bei TV202 die Kennlinie (**Characteristic**) auf `EqualPercentage` und den Regler auf $k = 3\ \%/\mathrm K$, $T_i = 5\ \mathrm s$. Wiederholen Sie b) und erhöhen Sie dann T202 auf 90 °C. Warum hilft die gleichprozentige Kennlinie?
- e) Erhöhen Sie F201 auf 1,17 kg/s (+30 %). Kann der Regler 58 °C halten? Liegt es am Ventil oder am Wärmeübertrager?

## Hinweise

- Das Modell rechnet für Wasser mit $c_p = 4184\ \mathrm{J/(kg\,K)}$ statt 4182 J/(kg K). Der Unterschied ist kleiner als 0,01 K.
- Der Wasserstrom ist kein Eingang: Ihn stellt das Ventil ein. Bei 48,6 % fließen 1,1995 kg/s, im Tab **Signals** gerundet 1,20 kg/s.
- **Arrangement** vertauscht im Modell die Richtung, in der das Wasser an der Platte entlangläuft. In der Anlage tauscht man dafür die Anschlüsse von Vor- und Rücklauf. Die Pfeile im Symbol zeigen, wie beide Seiten an der Platte entlangströmen.
- Nach dem Start und nach jeder Änderung brauchen die Temperaturen 10 bis 20 s, bis sie stehen.
- Die Linearisierung braucht einen Analysepunkt **L** im Regelkreis (Schritt 5 der Erweiterung). Die fertige Anlage W202R hat ihn.

## Lösung

??? success "1. Auslegung"
    a) Mit 60 °C gäbe das Wasser mehr ab, als das Öl aufnimmt:

    $$\dot Q_W = 1{,}2\ \mathrm{kg/s}\cdot 4182\ \mathrm{J/(kg\,K)}\cdot 20\ \mathrm K = 100{,}4\ \mathrm{kW}, \qquad \dot Q_{\ddot O} = 0{,}9\ \mathrm{kg/s}\cdot 2200\ \mathrm{J/(kg\,K)}\cdot 38\ \mathrm K = 75{,}24\ \mathrm{kW}$$

    Verlustfrei gibt das Wasser nur 75,24 kW ab und tritt mit $80\,{}^\circ\mathrm C - 75\,240\ \mathrm W/(1{,}2 \cdot 4182\ \mathrm{W/K}) = 65{,}0\,{}^\circ\mathrm C$ aus.

    b) Im Gegenstrom liegen an den Enden

    $$\Delta t_1 = 80 - 58 = 22\ \mathrm K, \qquad \Delta t_2 = 65 - 20 = 45\ \mathrm K, \qquad \Delta T_{m,\log} = \frac{45 - 22}{\ln(45/22)}\ \mathrm K = \frac{23}{0{,}716}\ \mathrm K = 32{,}14\ \mathrm K$$

    $$A = \frac{\dot Q}{k\,\Delta T_{m,\log}} = \frac{75\,240\ \mathrm W}{600\ \mathrm{W/(m^2\,K)}\cdot 32{,}14\ \mathrm K} = 3{,}90\ \mathrm{m^2}$$

    wie im Skript.

??? success "2. Gleichstrom"
    Im Gleichstrom treten beide Medien am selben Ende ein:

    $$\Delta t_1 = 80 - 20 = 60\ \mathrm K, \qquad \Delta t_2 = 65 - 58 = 7\ \mathrm K, \qquad \Delta T_{m,\log} = \frac{60 - 7}{\ln(60/7)}\ \mathrm K = 24{,}7\ \mathrm K$$

    $$A = \frac{75\,240\ \mathrm W}{600\ \mathrm{W/(m^2\,K)}\cdot 24{,}7\ \mathrm K} = 5{,}08\ \mathrm{m^2}$$

    Der Gleichstrom bräuchte 30 % mehr Fläche. Am Eintritt hat er eine große Differenz, am Austritt eine kleine; im Gegenstrom verteilt sie sich gleichmäßiger, zwischen 22 und 45 K.

??? success "3. Temperaturverlauf"
    a) Mit $\dot C_W = 1{,}2 \cdot 4182 = 5018\ \mathrm{W/K}$ und $\dot C_{\ddot O} = 0{,}9 \cdot 2200 = 1980\ \mathrm{W/K}$:

    $$\mu = \frac{1}{\dot C_W} - \frac{1}{\dot C_{\ddot O}} = (1{,}993 - 5{,}051)\cdot 10^{-4}\ \mathrm{K/W} = -3{,}058\cdot 10^{-4}\ \mathrm{K/W}, \qquad k\,\mu\,A = 600 \cdot 3{,}90 \cdot (-3{,}058\cdot 10^{-4}) = -0{,}716$$

    $\mu$ ist negativ, weil das Öl den kleineren Wärmekapazitätsstrom hat: Es erwärmt sich schneller, als das Wasser abkühlt. In Strömungsrichtung des Wassers wächst die Differenz deshalb, um den Faktor $e^{0{,}716} = 2{,}045$. Sie ist am Wassereintritt (Ölaustritt, $x = 0$) am kleinsten und am Wasseraustritt (Öleintritt, $x = 1$) am größten. Das ist genau das Verhältnis der Differenzen aus Aufgabe 1b, $45/22 = 2{,}045$: Umgekehrt folgt aus $k\,\mu\,A = -\ln(45/22)$ die Fläche $A = 0{,}716/(600 \cdot 3{,}058\cdot 10^{-4}) = 3{,}90\ \mathrm{m^2}$. Die logarithmische Temperaturdifferenz ist nichts anderes als die Lösung dieser Differentialgleichung.

    b) Mit $\theta(0) = T_{we} - T_{ka} = 80 - 58 = 22\ \mathrm K$ und $e^{-k\,\mu\,A \cdot 0{,}5} = e^{0{,}358} = 1{,}430$:

    $$T_w(0{,}5) = T_{we} - \frac{\dot C_k}{\dot C_k - \dot C_w}\,\theta(0)\,\bigl(1 - e^{-k\,\mu\,A\,x}\bigr) = 80\,{}^\circ\mathrm C - \frac{1980}{-3038}\cdot 22\ \mathrm K \cdot (-0{,}430) = 73{,}8\,{}^\circ\mathrm C$$

    $$T_k(0{,}5) = T_{ka} - \frac{\dot C_w}{\dot C_k - \dot C_w}\,\theta(0)\,\bigl(1 - e^{-k\,\mu\,A\,x}\bigr) = 58\,{}^\circ\mathrm C - \frac{5018}{-3038}\cdot 22\ \mathrm K \cdot (-0{,}430) = 42{,}4\,{}^\circ\mathrm C$$

    Die Differenz in der Mitte ist 31,5 K. Zur Probe: Bei $x = 1$ ergibt dieselbe Formel für das Öl 20,0 °C, seine Eintrittstemperatur.

    c) Im Gleichstrom ist $\mu = 1/\dot C_W + 1/\dot C_{\ddot O} = 7{,}043\cdot 10^{-4}\ \mathrm{K/W}$, $k\,\mu\,A = 1{,}648$, und

    $$T_k(1) = T_{ke} + \frac{\dot C_w}{\dot C_w + \dot C_k}\,\Delta T_\text{max}\,\bigl(1 - e^{-k\,\mu\,A}\bigr) = 20\,{}^\circ\mathrm C + \frac{5018}{6998}\cdot 60\ \mathrm K \cdot (1 - 0{,}192) = 54{,}7\,{}^\circ\mathrm C$$

    ![Temperaturverlauf entlang der Platte, über dem Anteil der Fläche in Strömungsrichtung des Wassers, links im Gegenstrom: Wasser von 80 auf 65,0 °C, Öl ihm entgegen von 20 auf 58,0 °C, die Differenz von 22 K am Wassereintritt auf 45 K am Wasseraustritt wachsend; rechts im Gleichstrom: Wasser von 80 auf 66,3 °C, Öl von 20 auf 54,7 °C, die Differenz von 60 K auf 11,5 K fallend. Punkte aus fabelica, Linien analytisch](../figures/plattenwaermetauscher/profil.png)

    Die Punkte sind die Werte von `w202.TP` und `w202.TS` aus fabelica, die Linien die analytische Lösung der Differentialgleichungen. Sie weichen im Gegenstrom um höchstens 0,002 K, im Gleichstrom um höchstens 0,009 K voneinander ab (erzeugt mit `scripts/figures/plattenwaermetauscher.py`).

??? success "4. Die Auslegung in fabelica"
    ![W202 in Echtzeit im Auslegungspunkt: TI203_PV 58,00 °C, TI204_PV 65,01 °C, FI202_PV 1,20 kg/s, am Wärmeübertrager 75,2 kW](../img/plattenwaermetauscher/02-auslegung.png)

    fabelica zeigt **TI203_PV = 58,00 °C**, **TI204_PV = 65,01 °C**, **FI202_PV = 1,20 kg/s** und **75,2 kW**: genau die Auslegung aus Aufgabe 1 (58 °C, 65,0 °C, 75,24 kW). Die Rechnung mit $\Delta T_{m,\log}$ und das Modell, das die Differentialgleichungen entlang der Platte löst, stimmen überein.

    Zur Stellung des Ventils: Für 1,2 kg/s Wasser bei 2 bar Druckabfall braucht das Ventil

    $$K_v = \dot V\,\sqrt{\frac{\rho/(1000\ \mathrm{kg/m^3})}{\Delta p/(1\ \mathrm{bar})}} = 4{,}339\ \mathrm{m^3/h}\cdot\sqrt{\frac{0{,}9956}{2}} = 3{,}06\ \mathrm{m^3/h}, \qquad y = \frac{K_v}{K_{vs}} = \frac{3{,}06}{6{,}3} = 48{,}6\,\%$$

    mit der linearen Kennlinie.

    Mit verschmutzten Platten ($K = 480\ \mathrm{W/(m^2\,K)}$) tritt das Öl nur noch mit **53,64 °C** aus, die Leistung fällt auf 66,6 kW. Auch mit ganz offenem Ventil (2,46 kg/s Wasser) erreicht es nur **55,20 °C**. Mehr Wasser hilft wenig, weil das Öl die Seite mit dem kleineren Wärmekapazitätsstrom ist: Es fehlt Fläche, nicht Heizwasser. Eine Auslegung genau auf $\dot Q = k\,A\,\Delta T_{m,\log}$ hat keine Reserve; in der Praxis schlägt man deshalb einen Verschmutzungszuschlag auf die Fläche auf.

??? success "5. Gegenstrom und Gleichstrom in fabelica"
    Im Gegenstrom zeigt fabelica am Ende des Laufs (mit $x$ in Strömungsrichtung des Wassers wie im Skript):

    | Stelle | Wasser (`TS`) | Öl (`TP`) | Differenz |
    |---|---|---|---|
    | $x = 0$ (`[21]`, Wassereintritt) | 80,00 °C | 58,00 °C | 22,00 K |
    | $x = 0{,}5$ (`[11]`) | 73,83 °C | 42,36 °C | 31,47 K |
    | $x = 1$ (`[1]`, Wasseraustritt) | 65,01 °C | 20,00 °C | 45,01 K |

    Die Differenz wächst in Richtung des Wassers um den Faktor 2,05, wie in Aufgabe 3a, und die Mitte stimmt mit Aufgabe 3b überein (73,8 °C und 42,4 °C).

    Mit **Arrangement** = `ParallelFlow` tritt das Öl mit **54,75 °C** aus, das Wasser mit 66,29 °C, die Leistung ist 68,8 kW. Das ist der Wert aus Aufgabe 3c. Mit Area = 5,08 m² erreicht das Öl auch im Gleichstrom 58,01 °C: Der Gleichstrom-Wärmeübertrager wäre 30 % größer.

??? success "6. Störungen im Trend"
    ![Trend in Echtzeit nach dem Sprung von T202 auf 90 °C: TI203_PV steigt sofort von 58,0 auf 64,3 °C, TI204_PV erst nach etwa 2 s von 65,0 auf 72,5 °C](../img/plattenwaermetauscher/03-wasser-90.png)

    a) Bei festen Massenströmen sind die Gleichungen linear in den Temperaturen. Das Öl nimmt also wieder denselben Anteil der Eintrittsdifferenz auf wie in Aufgabe 4, $(58{,}00 - 20)/(80 - 20) = 0{,}633$. Bei 10 K mehr steigt es um 6,3 K. fabelica zeigt: TI203_PV steigt von 58,00 auf **64,33 °C**, TI204_PV von 65,01 auf **72,51 °C**, die Leistung auf 87,8 kW.

    TI203_PV antwortet sofort: nach 1 s schon um 1,2 K, nach 5 s um 4,4 K, das sind zwei Drittel des Wegs. Im Gegenstrom tritt das heiße Wasser ja genau dort ein, wo das Öl austritt. TI204_PV ändert sich die ersten 2 s fast nicht (+0,02 K) und hat erst nach 6 s knapp 90 % seiner Änderung. Das wärmere Wasser muss erst durch den Apparat fließen: 5 l bei 1,2 kg/s dauern rund 4 s. Für die Regelung zählt nur die Öltemperatur, und die antwortet schnell.

    b) Mit F201 = 0,63 kg/s tritt das Öl mit **66,08 °C** aus, das Wasser mit 67,3 °C, die Leistung fällt auf **63,9 kW**. Weniger Öl wird stärker erwärmt, nimmt aber insgesamt weniger auf.

    ![Trend in Echtzeit nach dem Absenken des Ölstroms auf 0,63 kg/s: TI203_PV steigt auf 66,1 °C](../img/plattenwaermetauscher/04-oel-minus-30.png)

??? success "7. Temperaturregelung"
    a) Mit $k = 10\ \%/\mathrm K$ und $T_i = 3\ \mathrm s$ hält der Regler 58,00 °C bei einer Ventilstellung von 48,7 %; dabei fließen 1,201 kg/s Wasser. Die Linearisierung (**steady state**) ergibt eine Phasenreserve von 61° bei 0,26 rad/s und eine Amplitudenreserve von 10,8 dB: gut gedämpft.

    b) Mit F201 = 0,63 kg/s schwingt der Kreis dauerhaft: TI203_PV zwischen 57,0 und 59,2 °C, das Ventil zwischen 0,5 und 26,1 %, mit einer Periode von etwa 11 s.

    ![Trend in Echtzeit mit linearem Ventil und k = 10 %/K nach dem Absenken des Ölstroms: TI203_PV und die Ventilstellung schwingen dauerhaft](../img/plattenwaermetauscher/05-schwingung.png)

    c) Die Ruhelage bei 58 °C liegt jetzt bei 13,8 % Ventilstellung und 0,34 kg/s Wasser. Dort ergibt die Linearisierung eine Phasenreserve von −4,5° und eine Amplitudenreserve von −2,9 dB: Der Kreis ist instabil. Die Strecke vom Ventil zur Öltemperatur ist dort viel empfindlicher. Bei wenig Wasser ändert jedes Prozent Ventil die Öltemperatur stark, weil das Wasser im Apparat dann stark abkühlt und jeder zusätzliche Wasserstrom viel bringt. Die statische Verstärkung dieser Strecke (der Kanal vom Analysepunkt zu TI203_PV) steigt von **0,075 K/%** auf **0,84 K/%**, also auf das Elffache. Zugleich wird die Strecke langsamer, ihre langsamste Zeitkonstante wächst von 2,0 auf 7,5 s, weil das Wasser länger im Apparat bleibt. Ein Regler, der im Auslegungspunkt gut eingestellt ist, ist hier viel zu scharf.

    d) Eine gleichprozentige Kennlinie ändert $K_v$ um denselben Anteil je Prozent Hub: Bei kleinem Durchfluss ändert ein Prozent Hub wenig, bei großem viel. Das gleicht den Wärmeübertrager zu einem guten Teil aus. Die Verstärkung der Strecke ist nun 0,142 K/% im Auslegungspunkt (Ventil bei 81,6 %), 0,451 K/% bei 0,63 kg/s Öl (49,4 %) und 0,399 K/% bei 90 °C Wasser (58,0 %): Sie schwankt noch um das 3,2-fache statt um das Elffache. Der Regler wird für den empfindlichsten Punkt eingestellt, $k = 3\ \%/\mathrm K$, $T_i = 5\ \mathrm s$. Das ist die fertige Anlage [W202R.mo](../models/W202R.mo). Ihre Reserven:

    | Betriebspunkt | Ventil | Phasenreserve | Amplitudenreserve |
    |---|---|---|---|
    | Auslegung | 81,6 % | 91° bei 0,091 rad/s | 18,0 dB |
    | Öl 0,63 kg/s | 49,4 % | 46° bei 0,19 rad/s | 36,5 dB |
    | Wasser 90 °C | 58,0 % | 59° bei 0,23 rad/s | 18,4 dB |

    Nach dem Absenken des Ölstroms steigt TI203_PV kurz auf 63,8 °C (nach 6,5 s), unterschwingt auf 57,2 °C und ist nach 31,5 s wieder innerhalb von ±0,2 K um 58 °C. Das Ventil schließt von 81,6 auf 49,4 %. Nach dem Sprung des Wassers auf 90 °C steigt TI203_PV auf 61,4 °C (nach 5,5 s) und ist nach 21 s wieder innerhalb von ±0,2 K; das Ventil steht danach bei 58,0 %. Der Preis: Im Auslegungspunkt ist der Kreis nun langsamer als in a).

    ![W202R in Echtzeit nach dem Absenken des Ölstroms: TI203_PV kehrt nach einer Spitze von 63,8 °C auf 58 °C zurück, das Ventil schließt von 81,6 auf 49,4 %](../img/plattenwaermetauscher/06-gleichprozentig.png)

    e) Bei 1,17 kg/s Öl öffnet der Regler das Ventil ganz (100 %, 2,46 kg/s Wasser), und TI203_PV erreicht nur **53,96 °C**. Es liegt am Wärmeübertrager: Selbst mit 39 kg/s Wasser (ein Ventil mit $K_{vs} = 1000\ \mathrm{m^3/h}$) tritt das Öl nur mit 55,71 °C aus. Bei unbegrenzt viel Wasser bliebe das Wasser überall bei 80 °C, und das Öl erreichte höchstens $80 - 60\,e^{-kA/\dot C_{\ddot O}}\ \mathrm K = 80 - 60\,e^{-0{,}909}\ \mathrm K = 55{,}8\,{}^\circ\mathrm C$. Für mehr Öl braucht es mehr Fläche oder heißeres Wasser.
