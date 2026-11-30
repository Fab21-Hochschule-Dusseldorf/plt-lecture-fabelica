# Hausheizung mit Störgrößenaufschaltung

**Skript:** Anhang, *Störgrößenaufschaltung am Hausbeispiel*; Regelungstechnik, *Störgrößenaufschaltung* · **Modell:** [H102.mo](../models/H102.mo), Lösung mit Heizkurve [H102R.mo](../models/H102R.mo) · **Dauer:** etwa 90 Minuten

Ein Raum wird über einen Heizkörper beheizt, ein Thermostat hält seine Temperatur. Im Skript rechnen Sie den stationären Zustand: Wie warm muss der Vorlauf sein, damit bei einer gegebenen Außentemperatur 20 °C im Raum möglich sind? Das Modell hat dieselben Bilanzen, dazu die Wärmekapazitäten von Raum und Heizkörper. Damit sehen Sie, wie lange ein Kälteeinbruch braucht, bis er im Raum ankommt, wo der Thermostat an seine Grenze stößt und warum die Heizkurve, die Vorlauftemperatur aus der Außentemperatur, eine Störgrößenaufschaltung ist.

## Die Anlage

![Das Modell H102: oben der Thermostat tic101, sein Ausgang über das Ventil tv101, die Δp-c-Pumpe pdc und den Leitwert cp2 an die Wärmezufuhr heizwasser; darunter von links nach rechts der Kessel mit T_VORLAUF, der Heizkörper, der Leitwert kHeiz, der Raum, die Hülle kHaus und die Umgebung mit T_AUSSEN; unten die Fühler tt101, tt102 und die Rücklauftemperatur](../img/hausheizung/01-anlage.png)

Das Modell setzt die drei Gleichungen des Skripts als Bauteile um (Modelica.Thermal.HeatTransfer und Modelica.Blocks):

- **kessel** liefert das Heizwasser mit der Vorlauftemperatur T_VORLAUF.
- **tv101** und **pdc**: Die Δp-c-Pumpe hält den Differenzdruck am Heizkörperventil auf $\Delta p = 0{,}2\ \mathrm{bar}$. Der Massenstrom hängt deshalb nur von der Ventilstellung $y$ ab: $K_v = K_{vs}\,y/100\,\%$ mit $K_{vs} = 1{,}5\ \mathrm{m^3/h}$ und $\dot m = \rho\,K_v\sqrt{\Delta p/1\ \mathrm{bar}}/3600$ mit $\rho = 1000\ \mathrm{kg/m^3}$, die Formel des Skripts.
- **heizwasser** bringt die Wärme $\dot m\,c_p\,(T_\text{Vorlauf} - T_\text{Rücklauf})$ in den Heizkörper. Weil $T_\text{Heiz}$ der Mittelwert aus Vor- und Rücklauf ist, ist das $2\,\dot m\,c_p\,(T_\text{Vorlauf} - T_\text{Heiz})$: ein Wärmeleitwert $2\,\dot m\,c_p$, den **cp2** rechnet ($c_p = 4180\ \mathrm{J/(kg\,K)}$).
- **heizkoerper**: Wasser und Stahl, $C_\text{Heiz} = 260\ \mathrm{kJ/K}$, bei seiner mittleren Temperatur $T_\text{Heiz}$.
- **kHeiz**: $k_\text{Heiz}A_\text{Heiz} = 240\ \mathrm{W/K}$ vom Heizkörper an den Raum.
- **raum**: Luft, Möbel, Innenwände, $C_\text{Haus} = 15\ \mathrm{MJ/K}$.
- **kHaus**: $k_\text{Haus}A_\text{Haus} = 300\ \mathrm{W/K}$ durch die Hülle an die Umgebung **aussen** mit T_AUSSEN.
- **tic101**: der Thermostat, ein PI-Regler mit $K_R = 50\ \%/\mathrm{K}$ (2 K Proportionalbereich) und $T_i = 2\ \mathrm{h}$, Ausgang 0…100 %. **tt101** misst die Raumtemperatur, **tt102** die des Heizkörpers.
- **ruecklauf** rechnet $T_\text{Rücklauf} = 2\,T_\text{Heiz} - T_\text{Vorlauf}$.

Die Werte sind so gewählt, dass bei 0 °C außen das Beispiel des Skripts gilt: 20 K vom Raum nach außen, 25 K vom Heizkörper zum Raum, 15 K zwischen Vor- und Rücklauf.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC101_SP | Sollwert der Raumtemperatur in °C | 20 °C |
| T_VORLAUF | Vorlauftemperatur in °C | 52,5 °C |
| T_AUSSEN | Außentemperatur in °C | 0 °C |

Ausgänge: TI101_PV (Raumtemperatur), TI102_PV (mittlere Heizkörpertemperatur $T_\text{Heiz}$), TI103_PV (Rücklauftemperatur), alle in °C; FI101_PV (Massenstrom in kg/s); TV101_Y (Ventilstellung in %).

Die Verbindung vom Thermostat zum Ventil trägt einen Analysepunkt **L**.

## Aufgaben

**1. Von Hand.** Die Raumtemperatur soll 20 °C sein.

- a) Außen ist es 0 °C (20 K Differenz), der Heizkörper braucht 25 K über der Raumtemperatur, Vor- und Rücklauf liegen 15 K auseinander. Berechnen Sie $T_\text{Heiz}$, $T_\text{Rücklauf}$ und $T_\text{Vorlauf}$.
- b) Der Vorlauf bleibt bei diesem Wert. Wie groß kann die Differenz vom Heizkörper zum Raum höchstens werden, auch bei beliebig großem Massenstrom? Bis zu welcher Außentemperatur reicht das?
- c) Außen ist es −10 °C (30 K). Welchen Vorlauf brauchen Sie bei weiterhin 15 K Spreizung?
- d) Legen Sie eine Gerade durch die Vorlauftemperaturen aus a) und c): $T_\text{Vorlauf} = a + b \cdot T_\text{Außen}$. Das ist die Heizkurve.

**2. Der Auslegungspunkt.** Berechnen Sie mit $k_\text{Haus}A_\text{Haus} = 300\ \mathrm{W/K}$ die Wärmeleistung bei 0 °C außen, daraus den Massenstrom bei 15 K Spreizung, den $K_v$-Wert bei 0,2 bar und die Ventilstellung. Prüfen Sie in fabelica:

1. Öffnen Sie H102 mit **File › Open…**.
2. Wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 600× (eine Stunde in sechs Sekunden) und klicken Sie **Run**.
3. Lesen Sie im Tab **Signals** TI101_PV, TI102_PV, TI103_PV, FI101_PV und TV101_Y ab.

**3. Kälteeinbruch.** Setzen Sie T_AUSSEN auf −10. Beobachten Sie einen halben Tag lang Raumtemperatur und Ventilstellung. Wo bleibt die Raumtemperatur stehen? Rechnen Sie diesen Wert mit dem ganz offenen Ventil nach. Bis zu welcher Außentemperatur hält der Thermostat mit 52,5 °C Vorlauf die 20 °C?

**4. Vorlauf von Hand.** Setzen Sie T_VORLAUF auf 65. Lesen Sie nach etwa zwei Tagen Anlagenzeit $T_\text{Heiz}$, $T_\text{Rücklauf}$, den Massenstrom und die Ventilstellung ab und vergleichen Sie mit Aufgabe 1c.

**5. Die Heizkurve.** H102R führt die Außentemperatur auf den Vorlauf: Der Block **heizkurve** rechnet $T_\text{Vorlauf} = 52{,}5\,{}^\circ\mathrm{C} - 1{,}25 \cdot T_\text{Außen}$, die Gerade aus Aufgabe 1d. Öffnen Sie H102R, starten Sie wie in Aufgabe 2 und setzen Sie T_AUSSEN auf −10. Wie tief fällt die Raumtemperatur jetzt, und wo steht das Ventil am Ende?

**6. Stör- und Stellverhalten (H102, linear).** Starten Sie H102 in **Real time** bei 0 °C außen und öffnen Sie den Tab **Linear analysis**.

1. Klicken Sie **steady state**. Lesen Sie die Phasenreserve des Thermostatkreises ab.
2. Fügen Sie unter **Inputs and outputs** mit **+ input** T_AUSSEN und T_VORLAUF hinzu, mit **+ output** TI101_PV, und klicken Sie wieder **steady state**.
3. Wählen Sie oben rechts den Kanal **T_AUSSEN → TI101_PV** und den Tab **Step**: das Störverhalten $G_{Z1}$ bei festem Ventil (am Punkt L ist der Kreis offen). Dann **T_VORLAUF → TI101_PV**: das Stellverhalten $G_S$ über den Vorlauf.
4. Lesen Sie die statischen Verstärkungen und unter **Modes** die Zeitkonstanten ab.

Das Skript gibt die ideale Aufschaltung als $G_{Z2}(s) = G_{Z1}(s)/G_S(s)$ an. Welche Steigung der Heizkurve folgt daraus für den stationären Zustand? Vergleichen Sie mit 1,25 aus Aufgabe 1d.

**7. Störverhalten des geschlossenen Kreises (H102R, linear).** H102R hat keinen Analysepunkt; der Thermostatkreis bleibt geschlossen. Starten Sie H102R in **Real time** bei 0 °C außen, fügen Sie im Tab **Linear analysis** T_AUSSEN als Eingang und TI101_PV als Ausgang hinzu und klicken Sie **steady state**. Setzen Sie dann im Design den Parameter `k1` von **heizkurve** auf 0 (der Vorlauf bleibt bei 52,5 °C: die Anlage ohne Heizkurve) und klicken Sie noch einmal **steady state**. Vergleichen Sie die beiden Sprungantworten im Tab **Step**: Um wie viel Kelvin sinkt die Raumtemperatur höchstens je Kelvin Außentemperatur, mit und ohne Heizkurve?

**8. Nachdenken.**

- a) Die Aufschaltung mit der Steigung 1,25 gleicht die Störung nicht ganz aus, die aus Aufgabe 6 schon. Warum hat das Skript trotzdem 1,25? Was macht in H102R das Ventil, und was täte es mit der Steigung aus Aufgabe 6? Probieren Sie es aus (`k1` von **heizkurve**).
- b) In H102R fällt TI103_PV beim Sprung der Außentemperatur für einen Augenblick auf 25 °C, obwohl der Vorlauf steigt. Ist das physikalisch? Woran liegt es?
- c) Mit 75 °C Vorlauf käme der Thermostat bis −18 °C außen allein zurecht. Warum stellt man den Vorlauf trotzdem nach der Außentemperatur? Setzen Sie in H102 bei 0 °C außen T_VORLAUF auf 75: Wo steht das Ventil, und was zeigt TI103_PV?
- d) Wie sieht die ideale Aufschaltung $G_{Z2}(s)$ für dieses Modell dynamisch aus? Was ändert sich, wenn die Wände Wärme speichern, so dass ein Kälteeinbruch den Raum erst nach Stunden erreicht?

## Hinweise

- Das Haus ist träge: Nach einer Störung dauert es einen Tag, bis die Werte stehen. Rechnen Sie mit **Pacing** 600×, dann vergeht eine Stunde in sechs Sekunden.
- Linearisieren Sie erst, wenn ein Lauf geht oder gelaufen ist: Am offenen Punkt L setzt fabelica die Ventilstellung des Laufs ein. Ohne Lauf stünde das Ventil dort auf 0.
- Wie im Skript ist $T_\text{Heiz}$ der Mittelwert aus Vor- und Rücklauf. Das gilt für den stationären Zustand bei nicht zu kleinem Massenstrom; TI103_PV ist daraus gerechnet, kein Messwert.
- Den Massenstrom gibt FI101_PV in kg/s; die Wärmeleistung an den Raum ist die Variable `kHeiz.Q_flow` in W (Baum **Model · Variables**).

## Lösung

??? success "1. Von Hand"
    a) $T_\text{Heiz} = 20\,{}^\circ\mathrm{C} + 25\ \mathrm{K} = 45\,{}^\circ\mathrm{C}$, $T_\text{Rücklauf} = 45\,{}^\circ\mathrm{C} - 7{,}5\ \mathrm{K} = 37{,}5\,{}^\circ\mathrm{C}$, $T_\text{Vorlauf} = 37{,}5\,{}^\circ\mathrm{C} + 15\ \mathrm{K} = 52{,}5\,{}^\circ\mathrm{C}$.

    b) Bei unendlich großem Massenstrom kühlt das Wasser im Heizkörper nicht ab: $T_\text{Heiz} \to T_\text{Vorlauf} = 52{,}5\,{}^\circ\mathrm{C}$, also höchstens 32,5 K über dem Raum. Die Leistungen verhalten sich wie die Temperaturdifferenzen ($k_\text{Haus}A_\text{Haus} / k_\text{Heiz}A_\text{Heiz} = 20/25$):

    $$\Delta T_\text{Haus,max} = 32{,}5\ \mathrm{K} \cdot \frac{20}{25} = 26\ \mathrm{K} \quad\Rightarrow\quad T_\text{Außen} \geq -6\,{}^\circ\mathrm{C}$$

    c) 30 K nach außen brauchen $30 \cdot 25/20 = 37{,}5\ \mathrm{K}$ am Heizkörper: $T_\text{Heiz} = 57{,}5\,{}^\circ\mathrm{C}$, $T_\text{Rücklauf} = 50\,{}^\circ\mathrm{C}$, $T_\text{Vorlauf} = 65\,{}^\circ\mathrm{C}$.

    d) $b = (65 - 52{,}5)\ \mathrm{K} / (-10 - 0)\ \mathrm{K} = -1{,}25$, also $T_\text{Vorlauf} = 52{,}5\,{}^\circ\mathrm{C} - 1{,}25 \cdot T_\text{Außen}$.

??? success "2. Der Auslegungspunkt"
    $$\dot Q = 300\ \mathrm{W/K} \cdot 20\ \mathrm{K} = 6\ \mathrm{kW}, \qquad \dot m = \frac{6000\ \mathrm{W}}{4180\ \mathrm{J/(kg\,K)} \cdot 15\ \mathrm{K}} = 0{,}0957\ \mathrm{kg/s}$$

    $$K_v = \frac{3600\ \mathrm{s/h} \cdot \dot m}{\rho\,\sqrt{0{,}2}} = 0{,}770\ \mathrm{m^3/h}, \qquad y = \frac{0{,}770}{1{,}5} \cdot 100\,\% = 51{,}4\,\%$$

    fabelica zeigt genau das: TI101_PV = 20,0 °C, TI102_PV = 45,0 °C, TI103_PV = 37,5 °C, FI101_PV = 0,0957 kg/s, TV101_Y = 51,35 %. Das Modell steht von Anfang an in diesem Zustand.

??? success "3. Kälteeinbruch"
    ![Echtzeit, H102: T_AUSSEN springt bei 1 h auf −10 °C; das Ventil läuft in gut einer Stunde auf 100 %, die Raumtemperatur sinkt weiter, nach 14 h auf 16,5 °C](../img/hausheizung/02-ohne-heizkurve.png)

    Der Thermostat öffnet das Ventil; nach 1,3 Stunden steht es auf 100 %. Mehr als 0,186 kg/s lässt es bei 0,2 bar nicht durch, und die Raumtemperatur sinkt weiter: 16,5 °C nach 13 Stunden, am Ende **15,59 °C**. Mit ganz offenem Ventil liegen drei Wärmeleitwerte in Reihe, das Heizwasser ($2\,\dot m_\text{max}\,c_p = 1558\ \mathrm{W/K}$), der Heizkörper (240 W/K) und die Hülle (300 W/K):

    $$G = \left(\frac{1}{1558} + \frac{1}{240} + \frac{1}{300}\right)^{-1}\ \mathrm{W/K} = 122{,}8\ \mathrm{W/K}, \qquad \dot Q = G\,(52{,}5 + 10)\ \mathrm{K} = 7676\ \mathrm{W}$$

    $$T_\text{Raum} = -10\,{}^\circ\mathrm{C} + \frac{7676\ \mathrm{W}}{300\ \mathrm{W/K}} = 15{,}59\,{}^\circ\mathrm{C}$$

    Nötig wären 9 kW. Mit offenem Ventil und 20 °C im Raum gibt der Heizkörper höchstens $32{,}5\ \mathrm{K} \cdot (1/1558 + 1/240)^{-1}\ \mathrm{W/K} = 6759\ \mathrm{W}$ ab: Das reicht bis $20\,{}^\circ\mathrm{C} - 6759/300\ \mathrm{K} = -2{,}5\,{}^\circ\mathrm{C}$. Die Läufe bestätigen es: Bei −2,5 °C hält der Thermostat 20,0 °C mit dem Ventil auf 99 %, bei −2,6 °C bleibt der Raum bei 19,96 °C. Die 26 K aus Aufgabe 1b gälten erst bei unendlich großem Massenstrom.

??? success "4. Vorlauf von Hand"
    ![Echtzeit, H102: bei 14 h der Vorlauf auf 65 °C; nach 30 h ist die Raumtemperatur wieder bei 20 °C, das Ventil beginnt zu schließen (am Ende auf 77 %)](../img/hausheizung/03-vorlauf-65.png)

    Mit 65 °C Vorlauf ist der Raum knapp 15 Stunden später wieder bei 20 °C und schwingt um 0,15 K über; das Ventil, bis dahin am Anschlag, schließt auf **77,0 %**. Es stellen sich $T_\text{Heiz} = 57{,}5\,{}^\circ\mathrm{C}$, $T_\text{Rücklauf} = 50{,}0\,{}^\circ\mathrm{C}$ und $\dot m = 0{,}1435\ \mathrm{kg/s}$ ein: die Zahlen aus Aufgabe 1c. Das ist kein Zufall: Der Thermostat hält 20 °C, also gibt der Raum 9 kW ab, also muss der Heizkörper 37,5 K über dem Raum liegen, gleich wie der Massenstrom ist. Die Spreizung $2\,(65 - 57{,}5)\ \mathrm{K} = 15\ \mathrm{K}$ folgt daraus, der Massenstrom $9000\ \mathrm{W}/(4180 \cdot 15)\ \mathrm{J/kg} = 0{,}1435\ \mathrm{kg/s}$ auch: das 1,5-Fache des Auslegungswerts.

??? success "5. Die Heizkurve"
    ![H102R: der Block heizkurve rechnet aus T_AUSSEN und dem Fußpunkt 52,5 °C den Vorlauf](../img/hausheizung/07-heizkurve-anlage.png)

    ![Echtzeit, H102R: T_AUSSEN springt bei 1 h auf −10 °C, der Vorlauf sofort auf 65 °C; die Raumtemperatur sinkt nur auf 19,8 °C, das Ventil geht auf 77 %](../img/hausheizung/08-mit-heizkurve.png)

    Der Vorlauf springt mit der Außentemperatur auf 65 °C. Die Raumtemperatur sinkt nur noch auf **19,79 °C** (2,8 h nach dem Sprung), schwingt auf 20,03 °C über und steht nach einem Tag wieder auf 20,0 °C. Das Ventil öffnet auf höchstens 83 % und bleibt bei **77,0 %**: der Zustand aus Aufgabe 4, nur ohne den Umweg über einen ausgekühlten Raum.

??? success "6. Stör- und Stellverhalten"
    ![Linear analysis, H102 im Auslegungspunkt: der Thermostatkreis mit 55° Phasenreserve bei 1,28e-4 rad/s](../img/hausheizung/04-regelkreis.png)

    Der Thermostatkreis hat **55,0° Phasenreserve** bei $\omega_c = 1{,}28 \cdot 10^{-4}\ \mathrm{rad/s}$ (eine Periode von 13,6 h), keine Grenze der Amplitudenreserve, $M_s = 1{,}15$.

    ![Step, T_AUSSEN → TI101_PV: bei festem Ventil steigt die Raumtemperatur um 0,619 K je Kelvin Außentemperatur, mit einer Zeitkonstante von 8,6 h](../img/hausheizung/05-stoerverhalten.png)

    ![Step, T_VORLAUF → TI101_PV: 0,381 K je Kelvin Vorlauf, verzögert durch den Heizkörper](../img/hausheizung/06-stellverhalten.png)

    Bei festem Ventil (Kreis offen) gilt stationär $G_{Z1}(0) = 0{,}619$ und $G_S(0) = 0{,}381$. **Modes** nennt zwei Zeitkonstanten: den Raum mit 30 981 s (8,6 h) und den Heizkörper mit 250 s. Von Hand: Heizwasser und Heizkörper leiten zusammen $G_r = (1/800 + 1/240)^{-1} = 184{,}6\ \mathrm{W/K}$ ($2\,\dot m\,c_p = 800\ \mathrm{W/K}$ im Auslegungspunkt), und der Raum liegt zwischen Vorlauf und Umgebung:

    $$G_{Z1}(0) = \frac{300}{300 + 184{,}6} = 0{,}619, \qquad G_S(0) = \frac{184{,}6}{484{,}6} = 0{,}381, \qquad \frac{G_{Z1}(0)}{G_S(0)} = 1{,}625$$

    Bei festem Ventil müsste der Vorlauf also um 1,625 K je Kelvin Außentemperatur steigen. Die Heizkurve des Skripts steigt nur um 1,25 K/K; den Rest macht der Thermostat (Aufgabe 8a).

??? success "7. Störverhalten des geschlossenen Kreises"
    ![Step, T_AUSSEN → TI101_PV im geschlossenen Kreis: mit Heizkurve sinkt der Raum um höchstens 0,022 K je Kelvin, ohne um 0,095 K; beide kehren auf 0 zurück](../img/hausheizung/09-vergleich.png)

    Beide Sprungantworten enden bei 0: Der I-Anteil des Thermostats regelt jede bleibende Abweichung aus. Ohne Heizkurve sinkt der Raum um höchstens **0,095 K je Kelvin** Außentemperatur (nach 2,9 h), mit Heizkurve um **0,022 K je Kelvin** (nach 2,7 h), gut viermal weniger. Im Bode-Diagramm liegt der höchste Betrag bei −15,5 dB ohne und −28,2 dB mit Heizkurve, beide bei $1{,}1 \cdot 10^{-4}\ \mathrm{rad/s}$.

    Die lineare Rechnung gilt für kleine Störungen. Für −10 K sagte sie ohne Heizkurve 0,95 K voraus; tatsächlich läuft das Ventil an den Anschlag (Aufgabe 3). Schon bei −2 K sinkt der Raum im Lauf um 0,22 K statt um 0,19 K, weil das Ventil bis 93 % aufgeht, wo der Massenstrom kaum noch Leistung bringt. Mit Heizkurve sind es im Lauf 0,044 K, wie linear vorhergesagt. Die Phasenreserve bleibt mit Heizkurve dieselbe: Die Aufschaltung liegt außerhalb des Regelkreises und ändert seine Stabilität nicht.

??? success "8. Nachdenken"
    a) Das Skript hält die Spreizung von 15 K fest; dafür muss der Massenstrom mit der Last steigen, um das 1,5-Fache bei −10 °C. Den Massenstrom stellt der Thermostat: In H102R öffnet er das Ventil von 51 % auf 77 %. Mit der Steigung 1,625 (`k1 = -1.625`) bleibt das Ventil bei 51,35 %, der Vorlauf steigt bei −10 °C auf 68,75 °C, und die Raumtemperatur sinkt nur auf 19,96 °C, zehn Minuten nach dem Sprung. Die Heizkurve muss die Störung nicht vollständig ausgleichen; es genügt, dass der Thermostat im Stellbereich bleibt und nur noch den Rest ausregelt.

    b) Nein. Im Modell ist $T_\text{Rücklauf} = 2\,T_\text{Heiz} - T_\text{Vorlauf}$, und $T_\text{Heiz}$ ist im Augenblick des Sprungs noch 45 °C: $2 \cdot 45 - 65 = 25\,{}^\circ\mathrm{C}$. Der Mittelwert setzt einen linearen Temperaturverlauf im Heizkörper voraus, also einen eingeschwungenen Zustand. In Wirklichkeit kommt das wärmere Wasser erst nach seiner Durchlaufzeit am Rücklauf an, bis dahin bleibt der Rücklauf bei 37,5 °C.

    c) Bei 0 °C außen und 75 °C Vorlauf schließt der Thermostat das Ventil auf **12,8 %**. Ein hoher Vorlauf hat Nachteile: Ein Brennwertkessel kondensiert nur bei kaltem Rücklauf, eine Wärmepumpe arbeitet mit schlechterer Leistungszahl, die Leitungen verlieren mehr Wärme, und das Ventil arbeitet fast geschlossen, wo eine kleine Hubänderung den Massenstrom stark ändert (hohe Streckenverstärkung). Die Heizkurve hält den Vorlauf so niedrig wie möglich.

    TI103_PV zeigt dabei **15,0 °C**, einen Rücklauf kälter als der Raum: unmöglich. Bei so kleinem Massenstrom kühlt das Wasser im Heizkörper fast bis auf Raumtemperatur ab, der Temperaturverlauf ist nicht mehr linear, und der Mittelwert $T_\text{Heiz} = (T_\text{Vorlauf} + T_\text{Rücklauf})/2$ gilt nicht mehr. Richtig wäre die logarithmische Temperaturdifferenz. Der Mittelwert taugt für den Auslegungsbereich, nicht für ein fast geschlossenes Ventil.

    d) Mit den Gleichungen des Modells: Damit der Raum nichts merkt, muss der Heizkörper die Hülle genau ausgleichen, $k_\text{Heiz}A_\text{Heiz}\,\Delta T_\text{Heiz} = -k_\text{Haus}A_\text{Haus}\,\Delta T_\text{Außen}$, und der Heizkörper folgt dem Vorlauf mit seiner Zeitkonstante $T_H = C_\text{Heiz}/(2\,\dot m\,c_p + k_\text{Heiz}A_\text{Heiz}) = 260\ \mathrm{kJ/K} / 1040\ \mathrm{W/K} = 250\ \mathrm{s}$:

    $$G_{Z2}(s) = \frac{G_{Z1}(s)}{G_S(s)} = 1{,}625\,(1 + 250\ \mathrm{s} \cdot s)$$

    (das Minus steht im Bild des Skripts an der Aufschaltstelle: Der Vorlauf steigt, wenn die Außentemperatur fällt). Ein PD-Glied: Der Vorlauf müsste kurz stärker springen, um den trägen Heizkörper vorzuheizen. Weil 250 s gegen die Stunden des Raums klein sind, genügt hier der statische Teil. Speichern die Wände Wärme, kommt der Kälteeinbruch im Raum erst nach Stunden an, $G_{Z1}$ wird viel träger als $G_S$, und $G_{Z2}$ wird ein Verzögerungsglied: Eine Heizkurve, die sofort reagiert, heizt vor und überhitzt den Raum. Heizungsregler rechnen deshalb mit einer *gedämpften Außentemperatur*, einem PT1 mit der Zeitkonstante des Gebäudes.
