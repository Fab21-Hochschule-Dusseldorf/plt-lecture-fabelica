# Wärmeübertrager: Datenblatt und k-Wert

**Skript:** Thermodynamik, *Technik: Wärmeübertrager in der Verfahrenstechnik*, die Aufgaben zum Plattenwärmeübertrager B3-23A-30 (Datenblatt vervollständigen, Wärmedurchgangskoeffizient ermitteln) · **Modell:** [W201.mo](../models/W201.mo) · **Dauer:** etwa 45 Minuten

Ein Datenblatt beschreibt einen Wärmeübertrager in genau einem Betriebspunkt: zwei Massenströme, vier Temperaturen, eine Leistung. Im Skript vervollständigen Sie das Datenblatt des B3-23A-30 und bestimmen daraus den Wärmedurchgangskoeffizienten $k$. Hier setzen Sie dieses $k$ in ein Modell ein, das die Platte in schmale Streifen teilt, und prüfen damit den Betriebspunkt. Danach sehen Sie, was dasselbe Gerät außerhalb des Datenblatts tut und was ein zu grobes Modell aus ihm macht.

## Die Anlage

![Das Modell W201: oben Wasser 2 aus dem Zulauf feed2 durch den Plattenwärmeübertrager W201 von P1 nach P2, über die Messstelle TT202 zum Ablauf; unten im Gegenstrom Wasser 1 aus feed1 von S1 nach S2, über TT201 zum Ablauf; die Vorgaben F2, TE2, F1 und TE1 an den Zuläufen](../img/waermetauscher/01-anlage.png)

- **feed2** und **feed1** sind Zuläufe, die genau den eingestellten Massenstrom mit der eingestellten Temperatur liefern (`Modelica.Fluid.Sources.MassFlowSource_T`). Ein Block `From_degC` rechnet die Temperatur von °C in K um.
- **W201** ist der Plattenwärmeübertrager B3-23A-30 mit $A = 0{,}69\ \mathrm{m^2}$ (`Fabelica.Process.HeatExchangers.PlateHeatExchanger`). Oben fließt Wasser 2 (kalt) von P1 nach P2, unten im Gegenstrom Wasser 1 (warm) von S1 nach S2. Jede Seite hat 1 l Inhalt.
- **TT202** und **TT201** messen die Austrittstemperaturen. Die Abläufe gehen bei 1 bar ins Freie.

So rechnet W201: Er teilt die Platte in $N = 20$ gleich breite Streifen. In jedem Streifen ist jede Seite ein ideal durchmischtes Volumen, und durch die Platte geht

$$\dot Q_i = k\,\frac{A}{N}\,\bigl(\bar T_{1,i} - \bar T_{2,i}\bigr),$$

mit $\bar T$ dem Mittel aus Ein- und Austrittstemperatur des Streifens. Für $N \to \infty$ sind das die gekoppelten Differentialgleichungen des Skripts. Der Parameter **K** ist $k$ in W/(m² K). Im Modell steht ein Platzhalter, 5000 W/(m² K): Ihr Wert kommt aus Aufgabe 2.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| F1 | Massenstrom 1 (warm) in kg/s | 0,75 kg/s |
| TE1 | Eintrittstemperatur 1 in °C | 75 °C |
| F2 | Massenstrom 2 (kalt) in kg/s | 0,75 kg/s |
| TE2 | Eintrittstemperatur 2 in °C | 10 °C |

Ausgänge: TI201_PV und TI202_PV, die Austrittstemperaturen 1 und 2 in °C. Am Symbol von W201 steht die übertragene Leistung in kW (die Variable `w201.Q`). Den Temperaturverlauf entlang der Platte enthalten `w201.TP[k]` (Wasser 2) und `w201.TS[k]` (Wasser 1), $k = 1 \dots 21$, nebeneinander an derselben Stelle der Platte, gezählt in Strömungsrichtung von Wasser 2: `[1]` an seinem Eintritt, `[21]` an seinem Austritt. Wie im Skript in Strömungsrichtung des warmen Wassers 1 gezählt, liegt `[k]` bei $x = 1 - (k-1)/20$.

## Aufgaben

**1. Datenblatt vervollständigen (von Hand).** Das Datenblatt aus dem Skript:

| Plattentauscher Typ B3-23A-30 | Seite 1 | Seite 2 |
|---|---|---|
| Massenstrom | 0,75 kg/s | 0,75 kg/s |
| Wärmekapazität | 4200 J/(kg K) | 4201 J/(kg K) |
| Eintrittstemperatur | 75 °C | 10 °C |
| Austrittstemperatur | 32,0 °C | ? |
| übertragene Wärmeleistung | ? kW | |

Fläche 0,69 m², Profilplatten, Wasser/Wasser, Gegenstrom. Ergänzen Sie die Austrittstemperatur 2 und die Wärmeleistung. Der Wärmeübertrager sei verlustfrei.

**2. k-Wert (von Hand).** Bestimmen Sie $k$ aus $\dot Q = k\,A\,\Delta T_{m,\log}$. Was ist an den beiden Temperaturdifferenzen dieses Datenblatts besonders, und was folgt daraus für $\Delta T_{m,\log}$?

**3. Den Betriebspunkt in fabelica prüfen.**

1. Öffnen Sie W201 mit **File › Open…**.
2. Klicken Sie im **Design** auf den Wärmeübertrager W201 und tragen Sie rechts unter **Parameters** bei **K** Ihren Wert aus Aufgabe 2 ein.
3. Wechseln Sie oben auf **Real time** und klicken Sie **Run**.
4. Lesen Sie nach etwa 20 s im Tab **Signals** TI201_PV und TI202_PV ab, am Symbol von W201 die Leistung.

Stimmen die Werte mit dem Datenblatt überein? Woher kommen die kleinen Unterschiede?

**4. Temperaturverlauf.** Wechseln Sie auf **Simulate** und klicken Sie **Run**. Kreuzen Sie im Baum **Model · variables** unter w201 `TP[1]`, `TP[11]`, `TP[21]` und `TS[1]`, `TS[11]`, `TS[21]` an: Anfang, Mitte und Ende der Platte. Wie groß ist der Temperaturabstand der beiden Seiten an diesen drei Stellen? Erklären Sie das mit der Konstanten $\mu$ aus dem Skript.

**5. Halber Kaltwasserstrom.** Setzen Sie in **Real time** F2 auf 0,375 kg/s.

- a) Lesen Sie TI201_PV, TI202_PV und die Leistung ab, wenn sie sich nicht mehr ändern.
- b) Gilt $\dot Q = k\,A\,\Delta T_{m,\log}$ mit Ihrem $k$ auch hier? Rechnen Sie $\Delta T_{m,\log}$ aus den vier Temperaturen.
- c) Der Massenstrom 2 ist halbiert. Warum sinkt die Leistung um viel weniger als die Hälfte?

**6. Zum Nachdenken.**

- a) Ließe sich das Datenblatt auch im Gleichstrom erreichen? Überlegen Sie zuerst, dann stellen Sie bei W201 den Parameter **Arrangement** auf `ParallelFlow` und prüfen es.
- b) Der `HeatExchanger` der Fabelica-Bibliothek besteht je Seite aus einem einzigen, ideal durchmischten Volumen: Die Austrittstemperatur ist die Temperatur im ganzen Volumen. Rechnen Sie aus, welche Austrittstemperaturen dieses Modell mit $k$ aus Aufgabe 2 im Betriebspunkt des Datenblatts liefert. Was folgt daraus für die Wahl eines Modells?
- c) Im realen Apparat hängt $k$ von der Strömungsgeschwindigkeit ab. Was bedeutet das für Ihr Ergebnis aus Aufgabe 5?

## Hinweise

- Ohne Ihr $k$ rechnet W201 mit dem Platzhalter 5000 W/(m² K) und zeigt TI201_PV = 40,96 °C und TI202_PV = 44,04 °C. Das ist nicht das Datenblatt.
- Beide Seiten rechnen mit Wasser konstanter Stoffwerte, $c_p = 4184\ \mathrm{J/(kg\,K)}$, nicht mit 4200 und 4201 J/(kg K) wie das Datenblatt.
- Die Temperaturen brauchen nach dem Start und nach jeder Änderung einige Sekunden, bis sie stehen: Jede Seite hat 1 l Inhalt.
- `TP[1]` ist die Eintrittstemperatur von Wasser 2, `TP[21]` seine Austrittstemperatur. Wasser 1 strömt entgegen: `TS[21]` ist sein Eintritt, `TS[1]` sein Austritt.

## Lösung

??? success "1. Datenblatt"
    Die Wärmeleistung folgt aus der Seite, deren Temperaturen beide bekannt sind:

    $$\dot Q = \dot m_1\,c_{p1}\,(T_{E1} - T_{A1}) = 0{,}75\ \mathrm{kg/s}\cdot 4200\ \mathrm{J/(kg\,K)}\cdot 43\ \mathrm{K} = 135{,}45\ \mathrm{kW}$$

    Verlustfrei gibt Seite 1 genau das ab, was Seite 2 aufnimmt:

    $$T_{A2} = T_{E2} + \frac{\dot Q}{\dot m_2\,c_{p2}} = 10\,{}^\circ\mathrm{C} + \frac{135\,450\ \mathrm{W}}{0{,}75\ \mathrm{kg/s}\cdot 4201\ \mathrm{J/(kg\,K)}} = 52{,}99\,{}^\circ\mathrm{C}$$

??? success "2. k-Wert"
    Im Gegenstrom liegen die Temperaturdifferenzen an den beiden Enden der Platte, jeweils zwischen dem Eintritt der einen und dem Austritt der anderen Seite:

    $$\Delta t_1 = T_{E1} - T_{A2} = 75 - 52{,}99 = 22{,}01\ \mathrm{K}, \qquad \Delta t_2 = T_{A1} - T_{E2} = 32 - 10 = 22\ \mathrm{K}$$

    Beide sind gleich: Für $\Delta t_\text{max} = \Delta t_\text{min}$ ist $\Delta T_{m,\log} = \Delta t = 22\ \mathrm{K}$ (der Grenzwert der Formel). Damit

    $$k = \frac{\dot Q}{A\,\Delta T_{m,\log}} = \frac{135\,450\ \mathrm{W}}{0{,}69\ \mathrm{m^2}\cdot 22\ \mathrm{K}} = 8923\ \mathrm{W/(m^2\,K)}$$

    wie im Skript (8922,93 W/(m² K)).

??? success "3. Der Betriebspunkt in fabelica"
    ![W201 in Echtzeit mit K = 8923: TI201_PV zeigt 31,94 °C, TI202_PV 53,06 °C, am Wärmeübertrager 135,1 kW](../img/waermetauscher/02-betriebspunkt.png)

    Mit $K = 8923\ \mathrm{W/(m^2\,K)}$ zeigt fabelica **TI201_PV = 31,94 °C**, **TI202_PV = 53,06 °C** und **135,1 kW**. Das Datenblatt hat 32,0 °C, 52,99 °C und 135,45 kW.

    Der Unterschied kommt allein von $c_p$: Das Modell rechnet auf beiden Seiten mit 4184 J/(kg K). Der Wärmekapazitätsstrom ist dann $\dot C = 0{,}75 \cdot 4184 = 3138\ \mathrm{W/K}$ statt 3150 W/K, und dasselbe $k\,A$ kühlt Seite 1 etwas weiter ab. Für gleich große $\dot C$ im Gegenstrom gilt exakt (siehe Aufgabe 4: der Abstand ist überall gleich)

    $$T_{E1} - T_{A1} = \frac{k A/\dot C}{1 + k A/\dot C}\,(T_{E1} - T_{E2}) = \frac{1{,}962}{2{,}962}\cdot 65\ \mathrm{K} = 43{,}06\ \mathrm{K},$$

    also $T_{A1} = 31{,}94\,{}^\circ\mathrm{C}$, genau der Wert der Simulation. Mit $c_p = 4200\ \mathrm{J/(kg\,K)}$ ergibt dieselbe Formel 32,0 °C. Die Streifen des Modells kosten hier keine Genauigkeit.

??? success "4. Temperaturverlauf"
    ![Temperaturverlauf entlang der Platte über dem Anteil der Fläche in Strömungsrichtung von Wasser 1, links im Betriebspunkt des Datenblatts: zwei parallele Geraden, Wasser 1 von 75 auf 31,9 °C, Wasser 2 von 10 auf 53,1 °C; rechts mit halbem Massenstrom 2: gekrümmte Kurven, die sich zum Eintritt von Wasser 1 hin auf 4,9 K nähern. Punkte aus fabelica, Linien analytisch](../figures/waermetauscher/profil.png)

    fabelica zeigt am Ende des Laufs:

    | Stelle ($x$ in Richtung von Wasser 1) | Wasser 1 (`TS`) | Wasser 2 (`TP`) | Abstand |
    |---|---|---|---|
    | $x = 0$ (`[21]`) | 75,00 °C | 53,06 °C | 21,94 K |
    | $x = 0{,}5$ (`[11]`) | 53,47 °C | 31,53 °C | 21,94 K |
    | $x = 1$ (`[1]`) | 31,94 °C | 10,00 °C | 21,94 K |

    Der Abstand ist überall gleich, beide Verläufe sind Geraden. Das folgt aus den Differentialgleichungen des Skripts: Die Differenz $\theta = T_w - T_k$ ändert sich entlang der Fläche wie $\theta(x) = \theta(0)\,e^{-k\,\mu\,A\,x}$, im Gegenstrom mit

    $$\mu = \frac{1}{\dot C_w} - \frac{1}{\dot C_k} = 0 \quad\text{für}\quad \dot C_w = \dot C_k .$$

    Jede Seite nimmt auf jedem Stück Platte gleich viel Wärme auf bzw. ab, also ändern sich beide Temperaturen gleich schnell. Deshalb war in Aufgabe 2 $\Delta t_\text{max} = \Delta t_\text{min}$. Das Bild zeigt die Werte aus fabelica als Punkte und die analytische Lösung als Linien. Sie weichen um weniger als 0,001 K voneinander ab (erzeugt mit `scripts/figures/waermetauscher.py`).

??? success "5. Halber Kaltwasserstrom"
    ![W201 in Echtzeit mit F2 = 0,375 kg/s: TI201_PV 44,95 °C, TI202_PV 70,09 °C, 94,3 kW](../img/waermetauscher/03-halber-strom.png)

    a) Mit F2 = 0,375 kg/s zeigt fabelica **TI201_PV = 44,95 °C**, **TI202_PV = 70,09 °C** und **94,3 kW**.

    b) Die Temperaturdifferenzen an den Enden sind jetzt verschieden:

    $$\Delta t_1 = T_{A1} - T_{E2} = 44{,}95 - 10 = 34{,}95\ \mathrm{K}, \qquad \Delta t_2 = T_{E1} - T_{A2} = 75 - 70{,}09 = 4{,}91\ \mathrm{K}$$

    $$\Delta T_{m,\log} = \frac{34{,}95 - 4{,}91}{\ln(34{,}95/4{,}91)}\ \mathrm{K} = 15{,}3\ \mathrm{K}, \qquad k\,A\,\Delta T_{m,\log} = 8923 \cdot 0{,}69 \cdot 15{,}3\ \mathrm{W} = 94{,}2\ \mathrm{kW}$$

    Die Gleichung gilt also auch außerhalb des Datenblatts. Die verbleibenden 0,1 kW Unterschied kommen von den 20 Streifen: Bei gekrümmtem Verlauf ist das Modell nicht mehr exakt, liegt aber nur 0,02 K neben der analytischen Lösung (rechtes Bild in Aufgabe 4).

    c) Wasser 2 wird jetzt um 60,1 K statt um 43,1 K erwärmt und kommt bis auf 4,9 K an die Eintrittstemperatur von Wasser 1 heran (rechts im Bild von Aufgabe 4). Der kleinere Strom wird also viel stärker erwärmt. Die Leistung fällt deshalb nur um 30 %, von 135,1 auf 94,3 kW. Weiter steigern ließe sie sich kaum: Die Leistung begrenzt jetzt die Seite mit dem kleineren Wärmekapazitätsstrom, und die ist fast bis an die Eintrittstemperatur der anderen Seite erwärmt.

??? success "6. Zum Nachdenken"
    a) **Nein.** Im Gleichstrom streben beide Seiten derselben Mischungstemperatur zu, bei gleichen $\dot C$ also $(75 + 10)/2 = 42{,}5\,{}^\circ\mathrm{C}$. Keine der beiden kann sie überschreiten: Wasser 1 bleibt über, Wasser 2 unter 42,5 °C. 32 °C und 53 °C sind so unmöglich. fabelica zeigt mit `ParallelFlow` TI201_PV = 43,13 °C, TI202_PV = 41,87 °C und 100,0 kW.

    b) Bei einem durchmischten Volumen je Seite treibt die Differenz der beiden **Austrittstemperaturen** den Wärmestrom:

    $$\dot Q = k A\,(T_{A1} - T_{A2}), \quad T_{A1} = T_{E1} - \frac{\dot Q}{\dot C}, \quad T_{A2} = T_{E2} + \frac{\dot Q}{\dot C} \quad\Rightarrow\quad \dot Q = \frac{k A\,(T_{E1} - T_{E2})}{1 + 2\,k A/\dot C} = \frac{6157 \cdot 65}{1 + 2 \cdot 1{,}962}\ \mathrm{W} = 81{,}3\ \mathrm{kW}$$

    Das ergibt $T_{A1} = 49{,}1\,{}^\circ\mathrm{C}$ und $T_{A2} = 35{,}9\,{}^\circ\mathrm{C}$. fabelica liefert mit `HeatExchanger` (K = 8923, Area = 0,69) dasselbe: 49,10 °C, 35,90 °C und 81,27 kW. Das sind 40 % weniger Leistung als im Datenblatt. Das Modell kennt keinen Temperaturverlauf und damit keinen Vorteil des Gegenstroms: Wie im Gleichstrom kommen die beiden Austrittstemperaturen höchstens bis zur Mischungstemperatur. Auch ein größeres K hilft nicht: Mit K = 1 000 000 W/(m² K) zeigt fabelica 42,57 °C und 42,43 °C, beide nahe der Mischungstemperatur, und 101,4 kW. Den Betriebspunkt des Datenblatts erreicht dieses Modell mit keinem K. Für die Auslegung braucht es den Temperaturverlauf entlang der Platte.

    c) Weniger Strömung heißt weniger Turbulenz und einen schlechteren Wärmeübergang auf dieser Seite: Das reale $k$ ist bei halbem Massenstrom 2 kleiner als 8923 W/(m² K), die Leistung also kleiner als 94,3 kW. Das Modell hält K fest. Die Rechnung aus Aufgabe 5 bleibt richtig, braucht aber das $k$ dieses Betriebspunkts. Hersteller rechnen es aus Korrelationen für den Wärmeübergang auf jeder Seite.
