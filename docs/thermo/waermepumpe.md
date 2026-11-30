# Wärmepumpe: Kreisprozess und Überhitzungsregelung

**Skript:** Thermodynamik, *Phasenwechsel: log-p-h-Diagramm*, mit den Aufgaben zur Wärmepumpe mit R134a · **Modell:** [WP101.mo](../models/WP101.mo), Lösung der Regelung [WP101R.mo](../models/WP101R.mo) · **Dauer:** etwa 90 Minuten

Im Skript lesen Sie den Kreisprozess einer Wärmepumpe aus dem log-p-h-Diagramm ab und rechnen ihre Leistungszahl COP. Dabei sind die Drücke, die Überhitzung und die Unterkühlung vorgegeben. In einer Anlage stellen sie sich dagegen selbst ein: Die Drücke ergeben sich aus den Wärmeübertragern und dem Verdichter, die Unterkühlung aus der Kältemittelfüllung. Die Überhitzung legt das Expansionsventil fest. Sie prüfen hier die Rechnung des Skripts an einer laufenden Anlage und regeln dann die Überhitzung.

## Die Anlage

![Das Modell WP101: links der Verdampfer E101 mit dem Grundwasser, oben die Messstelle M101 mit PI101, TI101 und TDI101, der Verdichter V102 und die Messstelle M102 mit TI102 und PI102, rechts der Kondensator E103 mit dem Heizwasser, unten die Messstelle M103 mit TI103 und TDI103 und das Expansionsventil TV104; in der Mitte die Berechnung des COP](../img/waermepumpe/01-anlage.png)

- **Kältemittel** ist R134a. Sein Stoffmodell `Fabelica.Media.R134a` ist an die Zustandsgleichung angepasst. Von −25 bis 65 °C trifft es den Sättigungsdruck auf 0,3 % und die Enthalpien auf 0,15 kJ/kg genau. Die Enthalpien beziehen sich wie im Diagramm des Skripts auf $h' = 200\ \mathrm{kJ/kg}$ bei $0\,{}^\circ\mathrm{C}$.
- **E101** ist der Verdampfer. Das Kältemittel strömt von unten nach oben, Grundwasser mit 12 °C im Gegenstrom (0,36 kg/s). Die Austauschfläche beträgt 1 m², mit $k = 720\ \mathrm{W/(m^2\,K)}$, wo das Kältemittel siedet, und $215\ \mathrm{W/(m^2\,K)}$ im überhitzten Dampf.
- **V102** ist ein Verdichter mit einem Hubvolumenstrom von 10 m³/h bei 100 % Drehzahl. Sein Liefergrad folgt aus 4 % Schadraum, sein isentroper Wirkungsgrad ist 80 %.
- **E103** ist der Kondensator. Das Heizwasser kommt mit 25 °C aus dem Rücklauf (0,18 kg/s) und strömt dem Kältemittel entgegen. Die Fläche beträgt wieder 1 m², mit $k = 740\ \mathrm{W/(m^2\,K)}$ beim Kondensieren und $220\ \mathrm{W/(m^2\,K)}$ im Dampf und in der Flüssigkeit.
- **TV104** ist das Expansionsventil ($K_{vs} = 0{,}1\ \mathrm{m^3/h}$, lineare Kennlinie). Es drosselt adiabat, ohne Arbeit: Die Enthalpie bleibt dabei gleich.
- **Messstellen:**
    - M101 misst im Sauggas: Verdampfungsdruck PI101, Sauggastemperatur TI101 und Überhitzung TDI101. Die Überhitzung ist die Temperatur über der Sättigungstemperatur beim gemessenen Druck.
    - M102 misst im Heißgas: Temperatur TI102 und Kondensationsdruck PI102.
    - M103 misst in der Flüssigkeit vor dem Ventil: Temperatur TI103 und Unterkühlung TDI103.
- Beide Wärmeübertrager sind in je 20 Zellen geteilt und rechnen die Masse und die Energie des Kältemittels in jeder Zelle. So liegt die Füllung fest: zusammen 1,10 kg, den größten Teil davon im Kondensator.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TV104_Y | Stellung des Expansionsventils in % | 35 % |
| SC102_Y | Drehzahl des Verdichters in % | 100 % |

Ausgänge:

- PI101_PV und PI102_PV: Verdampfungs- und Kondensationsdruck in bar;
- TI101_PV, TI102_PV und TI103_PV: Sauggas, Heißgas und Flüssigkeit in °C;
- TDI101_PV: Überhitzung in K;
- TDI103_PV: Unterkühlung in K;
- COP: Heizleistung des Kondensators durch die Leistung des Verdichters.

## Aufgaben

**1. Von Hand.** Lesen Sie im log-p-h-Diagramm für R134a (Skript, Abbildung *log p,h-Diagramm R134A*) ab und rechnen Sie:

- a) die Leistungszahl $\mathrm{COP} = \dfrac{h_2 - h_3}{h_2 - h_1}$ einer idealen Wärmepumpe mit R134a. Sie verdampft bei 0 °C und kondensiert bei 45 °C. Das Sauggas ist gesättigter Dampf, die Verdichtung isentrop, das Kondensat siedende Flüssigkeit;
- b) die Solldrücke für Verdampfung und Kondensation;
- c) den COP derselben Wärmepumpe mit 10 K Überhitzung, 15 K Unterkühlung und einem isentropen Verdichterwirkungsgrad von 0,8.

**2. Die Anlage in Betrieb nehmen.**

1. Öffnen Sie WP101 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time**, stellen Sie **Pacing** auf 10× und klicken Sie **Run**.
3. Warten Sie, bis sich die Werte nicht mehr ändern, und notieren Sie TDI101_PV, PI101_PV, PI102_PV und COP.
4. Stellen Sie TV104_Y im Tab **Signals** so ein, dass die Überhitzung TDI101_PV 10 K beträgt.
5. Lesen Sie alle Ausgänge ab.

Bei welchen Temperaturen verdampft und kondensiert das Kältemittel jetzt? Vergleichen Sie die Drücke mit Aufgabe 1b und den COP mit Aufgabe 1c.

**3. Den Kreisprozess eintragen.** Tragen Sie die vier Zustände aus den Messwerten von Aufgabe 2 in das log-p-h-Diagramm des Skripts ein:

- 1 aus PI101 und TI101 (Eintritt in den Verdichter);
- 2 aus PI102 und TI102 (Austritt aus dem Verdichter);
- 3 aus PI102 und TI103 (Austritt aus dem Kondensator);
- 4 nach dem Expansionsventil.

Warum genügen für den Punkt 4 der Druck PI101 und der Punkt 3? Lesen Sie $h_1$, $h_2$ und $h_3$ ab und rechnen Sie den COP. Welchen isentropen Wirkungsgrad hat der Verdichter nach Ihrer Ablesung?

**4. Energiebilanz.** Kreuzen Sie im Baum **Model · Variables** die Wärmeströme `e101.Q` und `e103.Q`, die Verdichterleistung `v102.P` und den Massenstrom `v102.m_flow` an. Gilt $\dot Q_\text{K} = \dot Q_\text{V} + P$? Rechnen Sie die Heizleistung auch aus dem Massenstrom und Ihren Enthalpien aus Aufgabe 3. Wie viel Wärme liefert die Anlage je Kilowatt Verdichterleistung, und woher kommt der Rest?

**5. Wozu die Überhitzung?** Öffnen Sie das Ventil auf 45 % und schließen Sie es danach auf 30 %. Was geschieht jeweils mit der Überhitzung, dem Verdampfungsdruck und dem COP? Bei 45 % ist der COP höher als bei 10 K Überhitzung. Warum betreibt man die Anlage trotzdem nicht so?

**6. Teillast.** Stellen Sie das Ventil wieder auf die Stellung aus Aufgabe 2 und senken Sie die Drehzahl SC102_Y auf 70 %. Was geschieht mit der Überhitzung? Erklären Sie das mit den Massenströmen durch Ventil und Verdichter. Was folgt daraus für eine feste Ventilstellung?

**7. Überhitzungsregelung TDIC101.** Ein PI-Regler soll die Überhitzung über das Expansionsventil auf 10 K halten.

1. **Die Strecke.** Stellen Sie bei 100 % Drehzahl und 10 K Überhitzung TV104_Y um 2 % höher. Wie weit und wie schnell ändert sich TDI101_PV? Welches Vorzeichen hat die Streckenverstärkung?
2. **Der Regler.** Wechseln Sie in **Design** und löschen Sie den Eingang TV104_Y. Platzieren Sie `LimPID` (Modelica.Blocks.Continuous.LimPID) und einen `Constant` mit 10 als Sollwert.
3. **Verbinden.** Verbinden Sie:
    - den Sollwert mit `u_s`;
    - den Ausgang PV von TDI101 mit `u_m`;
    - `y` mit der Stellung von TV104.
4. **Einstellen.** Begrenzen Sie den Ausgang auf 0…100 %. Welches Vorzeichen muss $k$ haben? Beginnen Sie mit $|k| = 1\ \%/\mathrm{K}$ und $T_i = 10\ \mathrm{s}$.
5. **Prüfen.** Wiederholen Sie den Drehzahlsprung auf 70 %. Wo steht das Ventil danach, und welchen COP hat die Anlage jetzt?
6. **Lineare Analyse.** Legen Sie einen Analysepunkt auf die Verbindung vom Regler zum Ventil. Lassen Sie die Anlage in **Real time** einschwingen (etwa 2 Minuten Anlagenzeit) und klicken Sie im Tab **Linear analysis** auf **the run's state now**. Wie groß sind Phasen- und Amplitudenreserve?

**8. Zum Nachdenken.**

- a) Der Heizungsrücklauf kommt mit 35 statt 25 °C (Parameter `Temperature` von `ruecklauf`). Was erwarten Sie für den Kondensationsdruck und den COP? Prüfen Sie es mit dem Regler aus Aufgabe 7.
- b) Für die Unterkühlung gibt es keinen Regler. Wovon hängt sie ab? Was geschieht, wenn die Anlage zu viel oder zu wenig Kältemittel enthält?
- c) Ein vollkommener Verdichter ($\eta_s = 1$, Parameter `Efficiency` von `v102`): Um wie viel steigt der COP? Warum liegt er dann über dem idealen COP aus Aufgabe 1a?
- d) Mit 5 K Überhitzung wäre der COP höher. Warum stellt man den Sollwert nicht auf 0 K?

## Hinweise

- Die Anlage ist steif, denn das Kältemittel verdampft in kleinen Zellen. Sie rechnet deshalb mit dem impliziten Löser (**Solver** „implicit (BDF)“), der im Experiment des Modells eingestellt ist. Mit dem expliziten Löser ist sie mehr als zehnmal langsamer.
- Nach jedem Eingriff braucht die Anlage ein bis zwei Minuten Simulationszeit, bis sie wieder ruht. Am langsamsten kommt der Kondensationsdruck an.
- Die Temperaturen in den Wärmeübertragern sehen Sie Zelle für Zelle unter `e101.T`, `e103.T` (Kältemittel, ab dem Eintritt) und `e101.TS`, `e103.TS` (Wasser). Den Dampfanteil zeigen `e101.x` und `e103.x`: Unter 0 ist das Kältemittel flüssig, über 1 überhitzt.
- `v102.h_in`, `v102.h_is` und `v102.h_out` sind die Enthalpien am Verdichter in kJ/kg: am Eintritt, isentrop verdichtet und am Austritt.

## Lösung

??? success "1. Von Hand"
    a) Aus dem Diagramm: Sauggas $h_1 = 398\ \mathrm{kJ/kg}$ auf der Taulinie bei $0\,{}^\circ\mathrm{C}$. Auf der Isentrope durch 1 bis zur 45-°C-Isobare liegt $h_2 = 427\ \mathrm{kJ/kg}$. Siedende Flüssigkeit bei $45\,{}^\circ\mathrm{C}$ hat $h_3 = 263\ \mathrm{kJ/kg}$, und das Ventil ändert die Enthalpie nicht: $h_4 = h_3$.

    $$\mathrm{COP} = \frac{h_2 - h_3}{h_2 - h_1} = \frac{427 - 263}{427 - 398} = \frac{164}{29} = 5{,}66$$

    Mit den Werten des Stoffmodells (398,6, 427,2 und 264,0 kJ/kg) sind es 5,70. Der Unterschied ist die Ablesegenauigkeit: Der Nenner ist nur 29 kJ/kg groß, 1 kJ/kg darin ändert den COP um 3,5 %.

    b) Die Sättigungsdrücke bei 0 °C und 45 °C: **2,93 bar** und **11,6 bar** (Stoffmodell: 2,925 und 11,61 bar).

    c) Sauggas 10 K überhitzt, bei 2,93 bar und 10 °C: $h_1 = 407\ \mathrm{kJ/kg}$. Flüssigkeit 15 K unterkühlt, bei 30 °C: $h_3 = 241\ \mathrm{kJ/kg}$. Die Isentrope durch 1 erreicht 11,6 bar bei $h_{2s} = 437\ \mathrm{kJ/kg}$; der Verdichter braucht mehr:

    $$h_2 = h_1 + \frac{h_{2s} - h_1}{\eta_s} = 407 + \frac{30}{0{,}8} = 444{,}5 \approx 445\ \mathrm{kJ/kg}, \qquad \mathrm{COP} = \frac{445 - 241}{445 - 407} = \frac{204}{38} = 5{,}37$$

    Die Unterkühlung gewinnt 22 kJ/kg Heizwärme dazu. Der schlechtere Verdichter kostet dagegen mehr, der COP sinkt also gegenüber a).

??? success "2. In fabelica"
    ![Echtzeit: TV104_Y auf 38,4 %, die Überhitzung TDI101_PV bei 10,1 K, die Unterkühlung bei 15,0 K, der COP bei 5,38](../img/waermepumpe/02-ueberhitzung.png)

    Mit 35 % Ventilstellung stellt sich die Anlage so ein:

    - 13,8 K Überhitzung;
    - 2,70 bar Verdampfungsdruck (−2,2 °C);
    - 11,20 bar Kondensationsdruck (43,6 °C);
    - COP 5,25.

    Für **10 K Überhitzung braucht das Ventil 38,4 %**. Dann zeigen die Ausgänge:

    | | fabelica | Aufgabe 1 |
    |---|---|---|
    | PI101_PV (Verdampfung) | 2,926 bar, 0,0 °C | 2,93 bar, 0 °C |
    | PI102_PV (Kondensation) | 11,63 bar, 45,05 °C | 11,6 bar, 45 °C |
    | TI101_PV / TDI101_PV | 10,1 °C / 10,1 K | 10 °C / 10 K |
    | TI103_PV / TDI103_PV | 30,1 °C / 15,0 K | 30 °C / 15 K |
    | TI102_PV (Heißgas) | 66,3 °C | – |
    | COP | 5,38 | 5,37 |

    Die Anlage ist so ausgelegt, dass sie bei 10 K Überhitzung genau im Arbeitspunkt der Aufgabe 1c läuft: Sie verdampft bei 0 °C und kondensiert bei 45 °C. Die Unterkühlung von 15 K ergibt sich aus der Füllung. Der COP stimmt mit der Handrechnung auf 0,2 % überein. Die Simulation rechnet nichts anderes als den Kreisprozess des Skripts, nur mit genaueren Enthalpien als den abgelesenen.

??? success "3. Der Kreisprozess im log-p-h-Diagramm"
    ![log-p-h-Diagramm von R134a mit Siede- und Taulinie: der simulierte Kreisprozess von 1 (10 °C, 407,5 kJ/kg) über 2 (66,2 °C, 445,3 kJ/kg) und 3 (30,1 °C, 241,8 kJ/kg) nach 4 (0 °C, Dampfanteil 0,21), gestrichelt der ideale Kreisprozess des Skripts](../figures/waermepumpe/logph.png)

    Das Bild zeigt den Kreisprozess von WP101R, also mit dem Regler aus Aufgabe 7. Er liegt höchstens 0,1 kJ/kg neben dem aus Aufgabe 2. Dort, bei 38,4 % Ventilstellung, zeigt WP101 (`v102.h_in`, `v102.h_is`, `v102.h_out` und `m103.h`, die Enthalpie an M103):

    - $h_1 = 407{,}5\ \mathrm{kJ/kg}$ beim Eintritt in den Verdichter;
    - $h_{2s} = 437{,}8\ \mathrm{kJ/kg}$ nach isentroper Verdichtung;
    - $h_2 = 445{,}4\ \mathrm{kJ/kg}$ beim Austritt aus dem Verdichter;
    - $h_3 = h_4 = 241{,}8\ \mathrm{kJ/kg}$ nach dem Kondensator und nach dem Ventil.

    $$\mathrm{COP} = \frac{445{,}4 - 241{,}8}{445{,}4 - 407{,}5} = \frac{203{,}6}{37{,}9} = 5{,}38, \qquad \eta_s = \frac{h_{2s} - h_1}{h_2 - h_1} = \frac{30{,}3}{37{,}9} = 0{,}80$$

    Für den Punkt 4 genügen Druck und Punkt 3: Das Ventil drosselt adiabat und ohne Arbeit, also ist $h_4 = h_3$. Er liegt senkrecht unter 3 im Nassdampfgebiet, mit dem Dampfanteil

    $$x_4 = \frac{h_4 - h'}{h'' - h'} = \frac{241{,}8 - 200{,}1}{398{,}6 - 200{,}1} = 0{,}21$$

    Ein Fünftel des Kältemittels verdampft also schon im Ventil. Der Rest verdampft im Verdampfer und nimmt dabei Wärme auf.

??? success "4. Energiebilanz"
    fabelica zeigt bei 10 K Überhitzung:

    - $\dot Q_\text{V}$ = `e101.Q` = 5,68 kW, aufgenommen im Verdampfer;
    - $P$ = `v102.P` = 1,30 kW, die Leistung des Verdichters;
    - $\dot Q_\text{K}$ = `e103.Q` = 6,98 kW, abgegeben im Kondensator.

    Die Bilanz geht auf: $5{,}68 + 1{,}30 = 6{,}98\ \mathrm{kW}$. Mit dem Massenstrom $\dot m = 0{,}0343\ \mathrm{kg/s}$ ist

    $$\dot Q_\text{K} = \dot m\,(h_2 - h_3) = 0{,}0343\ \mathrm{kg/s}\cdot 203{,}6\ \mathrm{kJ/kg} = 6{,}98\ \mathrm{kW}$$

    Das Heizwasser bestätigt es: 0,180 kg/s erwärmen sich von 25 auf 34,3 °C, das sind $0{,}180 \cdot 4{,}184 \cdot 9{,}26 = 6{,}98\ \mathrm{kW}$.

    Den Massenstrom legt der Verdichter fest. Er saugt seinen Hubvolumenstrom mal Liefergrad bei der Dichte des Sauggases an: $\dot m = \lambda\,\dot V_\text{H}\,\rho_1 = 0{,}900 \cdot \frac{10}{3600}\ \mathrm{m^3/s} \cdot 13{,}72\ \mathrm{kg/m^3} = 0{,}0343\ \mathrm{kg/s}$.

    Je Kilowatt Verdichterleistung liefert die Anlage also 5,38 kW Wärme. Davon kommen 4,38 kW aus dem Grundwasser: Es kühlt sich von 12 auf 8,2 °C ab.

??? success "5. Wozu die Überhitzung?"
    | TV104_Y | Überhitzung | Verdampfung | Kondensation | COP |
    |---|---|---|---|---|
    | 30 % | 18,1 K | 2,33 bar, −6,2 °C | 10,48 bar | 5,02 |
    | 38,4 % | 10,1 K | 2,93 bar, 0,0 °C | 11,63 bar | 5,38 |
    | 42 % | 2,3 K | 3,05 bar, 1,2 °C | 11,69 bar | 5,49 |
    | 45 % | 0 K | 3,08 bar, 1,5 °C | 11,51 bar | 5,56 |

    Ein **weiter geöffnetes Ventil** lässt mehr Kältemittel in den Verdampfer, als ganz verdampfen und dann noch überhitzen kann. Die überhitzte Zone am Austritt wird kürzer, bei 45 % verschwindet sie. Dann ist TI101 gleich der Sättigungstemperatur. Das Sauggas ist nass: $h_1 = 393{,}3\ \mathrm{kJ/kg}$ liegt unter $h'' = 399{,}4\ \mathrm{kJ/kg}$, rund 3 % des Sauggases sind flüssig. Der COP steigt, weil die ganze Fläche verdampft: Der Verdampfungsdruck steigt, und der Verdichter muss weniger hoch verdichten. Tropfen im Verdichter zerstören ihn aber (Flüssigkeitsschlag), und bei 0 K sagt die Messung nicht mehr, *wie* nass das Gas ist. Die Überhitzung ist das Maß, an dem man sieht, dass alles verdampft ist.

    Ein **weiter geschlossenes Ventil** lässt den Verdampfer hungern. Ein großer Teil seiner Fläche überhitzt nur noch Dampf, und das mit schlechtem Wärmeübergang. Damit der Verdampfer seine Wärme trotzdem bekommt, sinkt der Verdampfungsdruck auf −6,2 °C. Der COP fällt auf 5,02.

??? success "6. Teillast"
    ![Echtzeit: nach dem Drehzahlsprung auf 70 % fällt die Überhitzung TDI101_PV bei fester Ventilstellung auf 0 K](../img/waermepumpe/03-teillast.png)

    Bei 38,4 % Ventilstellung und 70 % Drehzahl ergibt sich:

    - Die **Überhitzung fällt auf 0 K**, das Sauggas ist nass ($h_1 = 393{,}6\ \mathrm{kJ/kg}$).
    - Der Verdampfungsdruck steigt auf 3,33 bar.
    - Der Kondensationsdruck fällt auf 10,22 bar.

    Der Verdichter saugt 30 % weniger Volumen an. Das Ventil lässt dagegen fast so viel durch wie vorher, denn sein Massenstrom hängt nur von der Stellung und den Drücken ab. Der Verdampfer füllt sich, bis die Drücke beide Ströme wieder gleich machen, und das gelingt erst mit nassem Sauggas.

    Eine feste Ventilstellung passt also nur zu einem Arbeitspunkt. Ändern sich Drehzahl, Quellentemperatur oder Heizlast, muss das Ventil nachgeführt werden. Das tut ein thermostatisches Expansionsventil mit seinem Fühler am Verdampferaustritt, ein elektronisches mit einem Regler.

??? success "7. Überhitzungsregelung"
    ![Das Modell WP101R: der Regler TDIC101 mit dem Sollwert 10 K, sein Messwert von TDI101, sein Ausgang auf die Stellung von TV104](../img/waermepumpe/04-regler.png)

    **Die Strecke.** Von 38,4 auf 40,4 % sinkt die Überhitzung von 10,1 auf 6,4 K. Nach 5 s ist der Sprung zu 63 % durchlaufen, nach etwa 30 s ist er fertig. Die Streckenverstärkung ist **negativ**: im Mittel −1,8 K/%, linearisiert bei 38,4 % −1,47 K/%. Sie hängt vom Arbeitspunkt ab, je kleiner die Überhitzung, desto stärker wirkt das Ventil.

    **Der Regler.** Weil mehr Ventil weniger Überhitzung bedeutet, muss der Regler umgekehrt wirken. Ist die Überhitzung zu groß, also $e = w - x < 0$, muss er öffnen. Das gelingt mit einem negativen $k$. Die fertige Anlage ist [WP101R.mo](../models/WP101R.mo): LimPID mit $k = -1\ \%/\mathrm{K}$ und $T_i = 10\ \mathrm{s}$, Ausgang 0…100 %. Mit $k > 0$ koppelt der Kreis mit: Der Regler schließt das Ventil ganz, der Verdichter saugt den Verdampfer bis unter 0,2 bar leer, und die Überhitzung steigt auf 70 K.

    ![Echtzeit mit Regler: nach dem Drehzahlsprung auf 70 % sinkt die Überhitzung kurz auf 6 K und kehrt auf 10 K zurück, das Ventil schließt von 38,4 auf 32,1 %, der COP steigt auf 6,24](../img/waermepumpe/05-regelung.png)

    **Prüfen.** Nach dem Drehzahlsprung auf 70 % sinkt die Überhitzung 4,5 s lang bis auf 6,1 K. Nach 33 s liegt sie wieder innerhalb von 0,5 K um den Sollwert. Das Ventil schließt dabei von 38,45 auf **32,1 %**. Danach gilt:

    | Größe | Wert |
    |---|---|
    | Verdampfung | 3,10 bar, 1,6 °C |
    | Kondensation | 10,17 bar, 40,0 °C |
    | Verdichter | 0,85 kW |
    | Heizleistung | 5,28 kW |
    | COP | 6,24 |

    Die Teillast verbessert den COP: Weil weniger Wärme durch dieselben Flächen geht, rücken Verdampfungs- und Kondensationstemperatur näher an die des Wassers.

    ![Lineare Analyse von WP101R im Ruhezustand: Bode-Diagramm des offenen Regelkreises am Ventil, Phasenreserve 115°, Amplitudenreserve 28,3 dB](../img/waermepumpe/06-linear.png)

    **Lineare Analyse.** Der offene Kreis am Ventil hat eine Phasenreserve von **115°** bei 0,24 rad/s und eine Amplitudenreserve von **28,3 dB** bei 3,9 rad/s. Der Kreis ist sehr gut gedämpft, $|k|$ könnte rund 25-mal größer werden, bevor er schwingt. Das liegt an der schnellen Strecke ohne Totzeit. Ein echter Temperaturfühler am Rohr hat dagegen eine Zeitkonstante von 10 bis 20 s. Mit einem Fühler von 20 s (ein `FirstOrder` vor `u_m`) sinkt die Phasenreserve beim selben Regler auf 50° bei 0,08 rad/s. Solche Fühler machen Überhitzungsregler empfindlich, sie neigen dann zum Pendeln.

??? success "8. Zum Nachdenken"
    a) **Rücklauf 35 °C.** Das Heizwasser kommt wärmer an, also muss das Kältemittel wärmer kondensieren, um seine Wärme loszuwerden. Mit dem Regler ergibt sich:

    | Größe | Rücklauf 25 °C | Rücklauf 35 °C |
    |---|---|---|
    | Kondensation | 11,63 bar, 45,1 °C | 14,60 bar, 54,1 °C |
    | Heißgas | 66,2 °C | 76,3 °C |
    | Verdichter | 1,30 kW | 1,48 kW |
    | Heizleistung | 6,99 kW | 6,63 kW |
    | COP | 5,38 | **4,49** |

    Der Verdichter muss höher verdichten. Er braucht mehr Arbeit je Kilogramm, und sein Liefergrad sinkt von 0,90 auf 0,87. Deshalb arbeiten Wärmepumpen am besten mit niedrigen Vorlauftemperaturen, zum Beispiel mit einer Fußbodenheizung.

    b) **Unterkühlung und Füllung.** Die Unterkühlung stellt sich ein: Was an Kältemittel nicht im Verdampfer gebraucht wird, sammelt sich als Flüssigkeit am Ende des Kondensators. Die Füllung lässt sich über `EnthalpyStart` von `e103` ändern. Mit Regler (10 K Überhitzung) ergibt sich:

    | Füllung | Unterkühlung | Kondensation | COP |
    |---|---|---|---|
    | 0,57 kg (`EnthalpyStart = 292`) | 6,0 K | 10,41 bar | 5,59 |
    | 0,82 kg (`EnthalpyStart = 280`) | 10,5 K | 10,89 bar | 5,53 |
    | 1,10 kg (WP101) | 15,0 K | 11,63 bar | 5,38 |
    | 1,56 kg (`EnthalpyStart = 268`) | 23,6 K | 13,76 bar | 4,98 |

    Zu viel Kältemittel staut sich im Kondensator. Die Flüssigkeit nimmt ihm Fläche zum Kondensieren, der Druck steigt, und der COP fällt, obwohl die Unterkühlung wächst. Mit weniger Kältemittel sinkt die Unterkühlung. Fehlt noch mehr, kommt am Ende Nassdampf an das Ventil. Seine Dichte ist viel kleiner, also lässt das Ventil viel weniger Masse durch, und der Verdampfer hungert. Deshalb hat die Füllmenge einer Kälteanlage einen Sollwert, oft mit einem Sammler hinter dem Kondensator, wie im R&I-Bild des Skripts.

    c) **Vollkommener Verdichter.** Mit $\eta_s = 1$ steigt der COP von 5,38 auf **6,60** ($h_2 = 437{,}1\ \mathrm{kJ/kg}$, Heißgas 58,2 °C). Er liegt über dem idealen COP von 5,70 aus Aufgabe 1a. Die Unterkühlung bringt 22 kJ/kg Heizwärme ohne Mehrarbeit ($h_3 = 241{,}4$ statt $264{,}0\ \mathrm{kJ/kg}$). Die Überhitzung hebt $h_2$ von 427,2 auf 437,1 kJ/kg, die Arbeit wächst dabei kaum, von 28,6 auf 29,6 kJ/kg. Diese Wärme der Überhitzung stammt aus dem Grundwasser, nicht aus dem Verdichter.

    d) **Sollwert 5 K.** Der COP steigt auf 5,47: Ein größerer Teil des Verdampfers verdampft, der Verdampfungsdruck steigt auf 3,03 bar. Die Reserve gegen nasses Sauggas wird aber kleiner. Ein kurzer Einbruch der Überhitzung wie beim Drehzahlsprung in Aufgabe 7, dort um 4 K, brächte dann Flüssigkeit in den Verdichter. Außerdem wächst bei kleiner Überhitzung die Verstärkung der Strecke (Aufgabe 5: von 30 auf 38,4 % im Mittel −0,95 K/%, von 38,4 auf 42 % −2,2 K/%): Der Kreis wird unruhiger.
