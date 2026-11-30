# Verdichter: adiabate Kompression

**Skript:** Thermodynamik, *Ideale Gase*: adiabate Zustandsänderung, Isentropengleichungen, *Beispiel: Adiabate Kompression eines idealen Gases* (dazu das Kolbenbeispiel in *Innere Energie, Arbeit, Wärme und Enthalpie*) · **Modell:** [K101.mo](../models/K101.mo) · **Dauer:** etwa 45 Minuten

Ein Verdichter saugt Umgebungsluft an und drückt sie in ein Druckluftnetz mit 5 bar. Im Skript rechnen Sie isentrop: Aus dem Druckverhältnis folgt die Austrittstemperatur, aus der Enthalpieerhöhung und der Wellenleistung der Massenstrom. In der Simulation ist es umgekehrt: Der Verdichter hat eine Kennlinie. Den Massenstrom legen Drehzahl und Gegendruck fest, die Leistung folgt daraus. Sie sehen außerdem, was die Rechnung voraussetzt: einen Polytropenexponenten und eine Wärmekapazität, die nicht von der Temperatur abhängt.

## Die Anlage

![Das Modell K101: Umgebungsluft von links über die Messstelle FT101 in den Verdichter K101, dahinter die Messstelle FT/TT/PT102 und das Druckluftnetz mit 5 bar; die Drehzahl K101_N von oben, die Wellenleistung JI101_PV unter dem Verdichter](../img/verdichter/01-anlage.png)

- **inlet** ist die Ansaugung: Umgebungsluft mit 1 bar und 20 °C.
- **FT101** misst den Massenstrom der angesaugten Luft.
- **K101** ist der Verdichter. Seine Kennlinie: 6 bar Druckerhöhung ohne Förderung, 4 bar bei 0,006 m³/s im Normzustand (0 °C, 1,01325 bar), dazwischen quadratisch, mit dem Quadrat der Drehzahl skaliert. Die Luft verlässt ihn mit $T_2 = T_1\,(p_2/p_1)^{(n-1)/n}$, der Polytropenexponent $n$ ist der Parameter `PolytropicExponent`, eingestellt auf 1,4. Gegen die Förderrichtung sperrt eine Rückschlagklappe.
- **FT/TT/PT102** misst hinter dem Verdichter Temperatur und Druck.
- **net** ist das Druckluftnetz mit festen 5 bar.
- Das Medium ist `Modelica.Media.Air.DryAirNasa`: trockene Luft als ideales Gas, aber mit einer Wärmekapazität $c_p(T)$, die mit der Temperatur steigt (NASA-Polynome).

Eingang (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| K101_N | Drehzahl von K101 in % | 100 % |

Ausgänge:

- FI101_PV: Massenstrom in g/s;
- TI102_PV: Temperatur hinter K101 in °C;
- PI102_PV: Druck hinter K101 in bar;
- JI101_PV: Wellenleistung in kW, vom Ausgang P des Verdichters. Sie ist berechnet, nicht gemessen: Massenstrom mal Enthalpieerhöhung, $\dot m\,(h_2 - h_1)$, also die Leistung eines adiabaten Verdichters ohne Verluste im Antrieb.

## Aufgaben

**1. Von Hand.** Luft ($c_p = 1{,}005\ \mathrm{kJ/(kg\,K)}$, $c_v = 0{,}718\ \mathrm{kJ/(kg\,K)}$, $\kappa = 1{,}4$, $R = 287\ \mathrm{J/(kg\,K)}$) wird von $p_1 = 1\ \mathrm{bar}$, $T_1 = 20\,{}^\circ\mathrm{C}$ stationär und isentrop auf $p_2 = 5\ \mathrm{bar}$ verdichtet. Die Wellenleistung ist $\dot W_\mathrm{s} = 1\ \mathrm{kW}$.

- a) Berechnen Sie $T_2$ und die Enthalpieerhöhung $\Delta h$.
- b) Welcher Massenstrom wird verdichtet?
- c) Wie groß sind $\dot H$ und $\dot U$ des Stoffstroms?
- d) Berechnen Sie die Dichten und die Volumenströme vor und hinter dem Verdichter.
- e) Zum Vergleich ein geschlossenes System: In einem gut isolierten Zylinder werden 1 mol Luft mit $W = 500\ \mathrm{J}$ langsam verdichtet. Um wie viel steigen $T$, $U$ und $H$?

**2. In fabelica auf 1 kW stellen.**

1. Öffnen Sie K101 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time** und klicken Sie **Run**.
3. Im Tab **Signals** setzen Sie K101_N so, dass JI101_PV 1,00 kW zeigt.
4. Lesen Sie FI101_PV, TI102_PV und PI102_PV ab.

**3. Rechnung und Simulation.** Vergleichen Sie $T_2$ und $\dot m$ mit Aufgabe 1. Welcher Wert stimmt genau, welcher nicht? Woran liegt der Unterschied?

**4. Die Drehzahl.** Setzen Sie K101_N auf 100 % und auf 85 %. Was ändert sich, was nicht? Warum hängt $T_2$ nicht von der Drehzahl ab? Unter welcher Drehzahl fördert K101 nichts mehr? Bestimmen Sie sie aus der Kennlinie und prüfen Sie mit 80 %.

**5. Volumenströme und innere Energie.** Kreuzen Sie im Baum **Model · Variables** `fm101.Measure.D` und `fm102.Measure.D` an, die Dichten vor und hinter K101 (bei 92,3 %). Berechnen Sie daraus die Volumenströme und $\dot U = \dot m\,(u_2 - u_1)$ mit $u = h - p/\rho$. Vergleichen Sie mit Aufgabe 1c und 1d.

**6. Ein realer Verdichter.** Reibung und Verwirbelung erzeugen Entropie: Ein adiabater Verdichter arbeitet polytrop mit $n > \kappa$.

1. Wechseln Sie in **Design**, wählen Sie K101 und setzen Sie `PolytropicExponent` auf 1,5.
2. Lassen Sie K101 wieder in **Real time** mit 92,3 % laufen.

Wie ändern sich $T_2$, $\dot m$ und die Wellenleistung? Berechnen Sie den isentropen Wirkungsgrad $\eta_\mathrm{s} = \Delta h_\mathrm{s}/\Delta h$. Bei welcher Drehzahl braucht K101 wieder 1 kW, und wie viel Luft fördert er dann?

**7. Zum Nachdenken.**

- Setzen Sie `PolytropicExponent` auf 1,3. Die Luft wird kühler und die Leistung kleiner. Ist das mit einem adiabaten Verdichter möglich? Was zeigt JI101_PV dann nicht mehr richtig an?
- Im geschlossenen Zylinder (1e) ist die zugeführte Arbeit gleich $\Delta U$, im Verdichter gleich $\dot m\,\Delta h$. Wo bleibt im offenen System der Unterschied? Warum ist $\dot U/\dot W_\mathrm{s}$ in Aufgabe 5 auch bei $n = 1{,}5$ etwa $1/\kappa$?

## Hinweise

- JI101_PV ist $\dot m\,(h_2 - h_1)$. Das ist die Wellenleistung nur, solange der Verdichter keine Wärme abgibt.
- Der Massenstrom folgt aus der Kennlinie, nicht aus der Leistung. Um eine bestimmte Leistung zu bekommen, stellen Sie die Drehzahl.
- Die Temperatur in der Rechnung ist in Kelvin einzusetzen; TI102_PV zeigt °C.
- Den Polytropenexponenten ändern Sie im **Design** am Bauteil K101 (Parameter `PolytropicExponent`). Danach startet ein Lauf mit der Drehzahl 100 %: Setzen Sie K101_N wieder.

## Lösung

??? success "1. Von Hand"
    a) Isentrope Zustandsänderung des idealen Gases:

    $$\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{\kappa-1}{\kappa}} = 5^{0{,}4/1{,}4} = 1{,}5838, \qquad T_2 = 293{,}15\ \mathrm{K}\cdot 1{,}5838 = 464{,}3\ \mathrm{K} = 191{,}15\,{}^\circ\mathrm{C}$$

    $$\Delta h = c_p\,(T_2 - T_1) = 1{,}005\ \mathrm{\tfrac{kJ}{kg\,K}}\cdot 171{,}15\ \mathrm{K} = 172{,}0\ \mathrm{kJ/kg}$$

    b) Ohne Wärme und ohne Änderung von kinetischer und potenzieller Energie geht die ganze Wellenleistung in die Enthalpie:

    $$\dot m = \frac{\dot W_\mathrm{s}}{\Delta h} = \frac{1\ \mathrm{kW}}{172{,}0\ \mathrm{kJ/kg}} = 5{,}81\ \mathrm{g/s}$$

    c) $\dot H = \dot m\,\Delta h = \dot W_\mathrm{s} = 1{,}00\ \mathrm{kW}$ und

    $$\dot U = \dot m\,c_v\,(T_2 - T_1) = \frac{c_v}{c_p}\,\dot W_\mathrm{s} = \frac{\dot W_\mathrm{s}}{\kappa} = 0{,}714\ \mathrm{kW}$$

    d) $\rho = p/(R\,T)$:

    $$\rho_1 = \frac{10^5\ \mathrm{Pa}}{287\ \mathrm{\tfrac{J}{kg\,K}}\cdot 293{,}15\ \mathrm{K}} = 1{,}189\ \mathrm{kg/m^3}, \qquad \rho_2 = \frac{5\cdot 10^5\ \mathrm{Pa}}{287\ \mathrm{\tfrac{J}{kg\,K}}\cdot 464{,}3\ \mathrm{K}} = 3{,}752\ \mathrm{kg/m^3}$$

    $$\dot V_1 = \frac{\dot m}{\rho_1} = 4{,}89\cdot 10^{-3}\ \mathrm{m^3/s} = 17{,}6\ \mathrm{m^3/h}, \qquad \dot V_2 = \frac{\dot m}{\rho_2} = 1{,}55\cdot 10^{-3}\ \mathrm{m^3/s} = 5{,}6\ \mathrm{m^3/h}$$

    e) Im geschlossenen System ohne Wärme ist $\Delta U = W$. Mit $c_v = \tfrac52 R$ und $c_p = \tfrac72 R$ (molar):

    $$\Delta T = \frac{W}{n\,c_v} = \frac{500\ \mathrm{J}}{1\ \mathrm{mol}\cdot 2{,}5\cdot 8{,}314\ \mathrm{\tfrac{J}{mol\,K}}} = 24{,}1\ \mathrm{K}, \qquad \Delta U = 500\ \mathrm{J}, \qquad \Delta H = n\,c_p\,\Delta T = 700\ \mathrm{J}$$

??? success "2. und 3. In fabelica"
    ![Echtzeit: K101_N auf 92,3 %, die Wellenleistung JI101_PV bei 1,00 kW, der Massenstrom 5,78 g/s, hinter dem Verdichter 191,15 °C und 5 bar](../img/verdichter/02-1kw.png)

    Bei **K101_N = 92,3 %** zeigt JI101_PV 1,00 kW. Dabei fördert K101 FI101_PV = 5,78 g/s, hinter ihm sind TI102_PV = 191,15 °C und PI102_PV = 5,00 bar.

    - **$T_2$ stimmt genau** mit der Rechnung überein. Das Modell rechnet die Austrittstemperatur mit derselben Formel, $T_2 = T_1\,(p_2/p_1)^{(n-1)/n}$ mit $n = 1{,}4$.
    - **Der Massenstrom ist 0,6 % kleiner** (5,78 statt 5,81 g/s). Das Modell rechnet die Enthalpie nicht mit festem $c_p$, sondern mit dem temperaturabhängigen der Luft: $h_2 - h_1 = 466{,}77 - 293{,}59 = 173{,}18\ \mathrm{kJ/kg}$ statt 172,0 kJ/kg. Zwischen 20 °C und 191 °C ist $c_p$ im Mittel also 1,012 statt 1,005 kJ/(kg K). Für 1 kW reicht deshalb etwas weniger Luft.

    Ein reales Gas ist DryAirNasa nicht: Es gilt $p = \rho R T$, nur $c_p$ und damit $\kappa$ hängen von der Temperatur ab. Bei 5 bar und diesen Temperaturen wäre der Realgasanteil ohnehin klein.

??? success "4. Die Drehzahl"
    | K101_N | FI101_PV | JI101_PV | TI102_PV |
    |---|---|---|---|
    | 100 % | 7,75 g/s | 1,34 kW | 191,15 °C |
    | 92,3 % | 5,78 g/s | 1,00 kW | 191,15 °C |
    | 85 % | 3,17 g/s | 0,55 kW | 191,15 °C |
    | 80 % | 0,004 g/s (rückwärts) | 0,00 kW | 20 °C |

    Die Drehzahl ändert nur, **wie viel** Luft K101 fördert. Was mit jedem Kilogramm passiert, legen Druckverhältnis und Polytropenexponent fest: $T_2$ und $\Delta h$ bleiben, die Leistung ist proportional zum Massenstrom.

    Gegen 4 bar Druckerhöhung fördert K101 nur, solange seine Nullförderhöhe darüber liegt:

    $$6\ \mathrm{bar}\cdot\left(\frac{N}{100\,\%}\right)^2 > 4\ \mathrm{bar} \quad\Rightarrow\quad N > 81{,}6\,\%$$

    Bei 80 % fließt nur der Leckstrom der Rückschlagklappe zurück, und TT102 misst die Luft des Netzes mit 20 °C.

??? success "5. Volumenströme und innere Energie"
    Bei 92,3 % zeigt fabelica $\rho_1 = 1{,}1884\ \mathrm{kg/m^3}$ und $\rho_2 = 3{,}7516\ \mathrm{kg/m^3}$. Damit:

    $$\dot V_1 = \frac{5{,}78\ \mathrm{g/s}}{1{,}1884\ \mathrm{kg/m^3}} = 17{,}5\ \mathrm{m^3/h}, \qquad \dot V_2 = \frac{5{,}78\ \mathrm{g/s}}{3{,}7516\ \mathrm{kg/m^3}} = 5{,}55\ \mathrm{m^3/h}$$

    $$u_2 - u_1 = (h_2 - h_1) - \left(\frac{p_2}{\rho_2} - \frac{p_1}{\rho_1}\right) = 173{,}18 - (133{,}28 - 84{,}15) = 124{,}05\ \mathrm{kJ/kg}, \qquad \dot U = 0{,}717\ \mathrm{kW}$$

    Das sind die Werte aus Aufgabe 1 (17,6 m³/h, 5,6 m³/h, 0,714 kW), bis auf den etwas kleineren Massenstrom und das etwas größere mittlere $c_p$. Die Luft wird auf ein Drittel ihres Volumens verdichtet, nicht auf ein Fünftel: Sie ist hinter K101 heißer.

??? success "6. Ein realer Verdichter"
    ![Mit Polytropenexponent 1,5 bei 92,3 %: derselbe Massenstrom 5,78 g/s, aber 228,13 °C hinter dem Verdichter und 1,22 kW Wellenleistung](../img/verdichter/03-polytrop.png)

    Mit $n = 1{,}5$ und 92,3 % bleibt der Massenstrom bei 5,78 g/s: Die Kennlinie hängt nicht von $n$ ab. Die Luft verlässt K101 aber mit **228,13 °C**, das ist auch von Hand

    $$T_2 = 293{,}15\ \mathrm{K}\cdot 5^{0{,}5/1{,}5} = 501{,}3\ \mathrm{K} = 228{,}1\,{}^\circ\mathrm{C}$$

    Die Enthalpieerhöhung ist $504{,}73 - 293{,}59 = 211{,}14\ \mathrm{kJ/kg}$, die Wellenleistung steigt auf **1,22 kW**. Der isentrope Wirkungsgrad:

    $$\eta_\mathrm{s} = \frac{\Delta h_\mathrm{s}}{\Delta h} = \frac{173{,}18\ \mathrm{kJ/kg}}{211{,}14\ \mathrm{kJ/kg}} = 0{,}82$$

    Mit 1 kW Wellenleistung, bei **K101_N = 88,9 %**, fördert K101 nur noch 4,72 g/s (JI101_PV = 0,997 kW), 18 % weniger als der isentrope Verdichter. Die Differenz $211{,}14 - 173{,}18 = 38\ \mathrm{kJ/kg}$ ist Reibung: Sie heizt die Luft zusätzlich auf, ohne ihren Druck weiter zu erhöhen.

??? success "7. Zum Nachdenken"
    **$n = 1{,}3$:** Bei 92,3 % zeigt fabelica 151,85 °C und 0,77 kW. Adiabat ist das nicht möglich: Ohne Wärmeabgabe ist die Isentrope ($n = \kappa$) die günstigste Verdichtung, jede Reibung führt zu $n > \kappa$. Ein $n < \kappa$ heißt, dass die Luft während der Verdichtung Wärme abgibt, etwa an einen gekühlten Zylinder. Dann ist die Wellenleistung $\dot W_\mathrm{s} = \dot m\,\Delta h + |\dot Q_\mathrm{ab}|$, und JI101_PV, das nur $\dot m\,\Delta h$ rechnet, zeigt zu wenig an.

    **Offen und geschlossen:** Im Verdichter verrichtet die Welle neben der Volumenänderungsarbeit auch die Verschiebearbeit: Sie schiebt die Luft gegen $p_2$ aus dem Verdichter und bekommt beim Ansaugen $p_1 v_1$ geschenkt. Deshalb ist die technische Arbeit $w_\mathrm{t} = \Delta u + \Delta(p v) = \Delta h$. Für ein ideales Gas ist $\Delta(p v) = R\,\Delta T$ und $\Delta h/\Delta u = c_p/c_v = \kappa$, unabhängig davon, auf welchem Weg $T_2$ erreicht wird. Bei $n = 1{,}5$ und 88,9 % zeigt fabelica $\dot U = 0{,}715\ \mathrm{kW}$ bei 0,997 kW: Auch hier ist $\dot U/\dot W_\mathrm{s} \approx 1/\kappa$.
