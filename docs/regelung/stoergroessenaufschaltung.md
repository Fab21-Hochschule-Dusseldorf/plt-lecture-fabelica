# Störgrößenaufschaltung am Rührkessel mit Heizmantel

**Skript:** Regelungstechnik, *Störgrößenaufschaltung* (Reaktor mit Mantelheizung: Energiebilanzen, Linearisierung, Laplace-Transformation, dynamische und stationäre Aufschaltung) · **Modell:** [R301.mo](../models/R301.mo), Lösung mit Aufschaltung [R301R.mo](../models/R301R.mo) · **Dauer:** etwa 90 Minuten

Im Skript leiten Sie die Übertragungsfunktion $T_R(s)$ eines beheizten Reaktors von Hand her: zwei Energiebilanzen, linearisiert, Laplace-transformiert, nach $T_R$ aufgelöst. Daraus folgt die Aufschaltung der Außentemperatur. fabelica linearisiert dieselbe Anlage exakt und zeigt Pole, Nullstellen, Verstärkungen und Bode-Diagramme. Sie vergleichen beides Zahl für Zahl und stoßen dabei auf eine Annahme der Herleitung, die in dieser Anlage nicht gilt. Danach bauen Sie die Aufschaltung und messen, was sie bringt.

## Die Anlage

![Das Modell R301: links der Heizwasser-Vorlauf über das Stellventil TV301 in den Heizmantel W301, darüber der Rührkessel R301 mit der Temperaturmessung TI301 und dem Regler TIC301; rechts die Durchflussmessung FT302 im Rücklauf; die Verluste qra301 und qma301 als Formelblöcke](../img/stoergroessenaufschaltung/01-anlage.png)

- **R301** ist ein Rührkessel (2,5 m³) mit 2 m³ Wasser, ohne Zu- und Ablauf. Seine Wärmekapazität ist $C_R = \rho\,V\,c_p$.
- **W301** ist der Heizmantel: 0,4 m³ Wasser, das vom Heizwasser durchströmt wird und ideal durchmischt ist. Er gibt $k_W A_{M,R}\,(T_M - T_R)$ an den Kessel ab.
- **TV301** stellt den Heizwasserstrom: lineare Kennlinie, $K_{vs} = 2\ \mathrm{m^3/h}$, Vorlauf 90 °C und 3 bar, Rücklauf 1 bar.
- **qra301** und **qma301** sind die Verluste an die Außentemperatur $T_A$, genau wie im Skript. Ihre Formel steht im Block. qma301 wirkt über den Eingang Q_In auf das Wasser des Mantels, qr301 zieht den Verlust des Kessels von der Wärme aus dem Mantel ab.
- **TIC301** ist ein PI-Regler ($k = 20\ \%/\mathrm{K}$, $T_i = 2000\ \mathrm{s}$) auf die Stellung von TV301.
- **FT302** misst den Heizwasserstrom im Rücklauf. Die Manteltemperatur ist die Variable `w301.T`.

Die Größen des Skripts im Modell (Wasser des Modells: $\rho = 995{,}6\ \mathrm{kg/m^3}$, $c_p = 4{,}184\ \mathrm{kJ/(kg\,K)}$):

| Größe | Wert |
|---|---|
| $V_R$, $V_M$ | 2 m³, 0,4 m³ |
| $k_W A_{M,R}$ | 4 kW/K |
| $k_R A_{R,A}$ | 0,2 kW/K |
| $k_M A_{M,A}$ | 0,3 kW/K |
| Arbeitspunkt | $T_R = 70\,{}^\circ\mathrm{C}$, $T_M = 72{,}5\,{}^\circ\mathrm{C}$, $T_A = 20\,{}^\circ\mathrm{C}$, TV301 auf 45,0 % |

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC301_SP | Sollwert der Reaktortemperatur in °C | 70 °C |
| TA301 | Außentemperatur in °C | 20 °C |

Ausgänge: TI301_PV (Reaktortemperatur), FI302_PV (Heizwasserstrom in kg/s).

Zwei **Analysepunkte** liegen schon im Diagramm: **L** auf der Leitung von TIC301 zu TV301 (dort wird der Regelkreis geöffnet, das Ventil also festgehalten) und **u** auf der Leitung von qma301 zum Mantel. Über **u** gibt fabelica eine zusätzliche Wärme $\Delta Q$ in den Mantel, das $\Delta Q$ des Skripts.

## Aufgaben

**1. Die Formeln des Skripts mit Zahlen.** Berechnen Sie $C_R$, $C_M$, $a_R = k_W A_{M,R} + k_R A_{R,A}$ und $a_M = k_M A_{M,A} + k_W A_{M,R}$. Werten Sie dann die Lösung für $T_R(s)$ aus dem Skript aus:

- a) die beiden Pole der Strecke (die Nullstellen des Nenners) und ihre Zeitkonstanten;
- b) die stationären Verstärkungen $T_R/Q$ in K/kW und $T_R/T_A$ in K/K ($s \to 0$);
- c) die stationäre Aufschaltung $\Delta Q_\text{stat}/T_A$ in kW/K und die Zeitkonstante $T_D$ der dynamischen Aufschaltung, geschrieben als $\Delta Q(s) = -K\,(1 + T_D\,s)\,T_A(s)$.

**2. Linearisieren in fabelica.**

1. Öffnen Sie R301 mit **File › Open…**.
2. Wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 600× und klicken Sie **Run**. Das Modell beginnt im Arbeitspunkt; TI301_PV bleibt bei 70 °C.
3. Öffnen Sie unten den Tab **Linear analysis**. Fügen Sie mit **+ input** den Eingang `TA301` und mit **+ output** den Ausgang `TI301_PV` hinzu.
4. Klicken Sie **the run's state now**.
5. Lesen Sie ab:
    - im Tab **Modes** die Pole und ihre Zeitkonstanten $\tau$;
    - im Tab **Step** für den Kanal **qma301.y → w301.Q_In → TI301_PV** die stationäre Verstärkung;
    - für **TA301 → TI301_PV** die stationäre Verstärkung und im Tab **Poles & zeros** die Nullstelle.

Vergleichen Sie mit Aufgabe 1.

**3. Warum stimmt es nicht?** Die Pole und Verstärkungen aus fabelica weichen deutlich von Ihrer Rechnung ab. Das Skript setzt den Wärmeeintrag $\dot Q_\text{Eingang}$ als Stellgröße an. Im Bild des Skripts steht aber $\dot Q_\text{Eingang} = \dot m\,c_p\,(T_\text{Vorlauf} - T_\text{Rücklauf})$.

- a) Welche Temperatur hat der Rücklauf eines ideal durchmischten Mantels?
- b) Linearisieren Sie $\dot Q_\text{Eingang}$ im Arbeitspunkt, das Ventil (also $\dot m$) fest. Welcher Term kommt in der Bilanz des Mantels hinzu, und wie ändert er $a_M$?
- c) Lesen Sie $\dot m_0$ an FI302_PV ab und rechnen Sie Aufgabe 1 a) bis c) noch einmal. Stimmt es jetzt?

**4. Die Ventilstellung als Stellgröße.** Der Regler stellt nicht $\dot Q$, sondern die Stellung von TV301.

- a) Lesen Sie die stationäre Verstärkung des Kanals **tic301.y → tv301.Position (L) → TI301_PV** ab, in K/%.
- b) Wie viel kW mehr bringt 1 % Ventilstellung? Bestimmen Sie diese Verstärkung $K_y$ auf zwei Wegen: aus den Verstärkungen von Aufgabe 4 a) und 2, und aus $c_p\,(T_V - T_{M,0})\,\partial\dot m/\partial y$ mit dem Kanal **… (L) → FI302_PV**.
- c) Rechnen Sie die stationäre Aufschaltung aus Aufgabe 3 in %/K um.

**5. Der Regelkreis.** Wählen Sie den Kanal **tic301.y → tv301.Position (L) → tic301.y (L)** und den Tab **Bode**. Wie groß sind Phasenreserve, Amplitudenreserve und $M_s$? Wie schnell ist der Regelkreis ungefähr?

**6. Die Aufschaltung bauen.** Bauen Sie in **Design** die Aufschaltung nach dem Blockbild des Skripts:

1. Die Abweichung der Außentemperatur vom Auslegungswert: `Feedback` (Modelica.Blocks.Math) mit TA301 an `u1` und einem `Constant` mit 20 an `u2`.
2. Die Kompensation: `TransferFunction` (Modelica.Blocks.Continuous) mit $K\,(1 + T_D\,s)/(1 + T_1\,s)$, also `b = {K*T_D, K}`, `a = {T_1, 1}`, mit $K$ in %/K aus Aufgabe 4 c), $T_D$ aus Aufgabe 3 und $T_1 = 30\ \mathrm{s}$.
3. Ein Summenpunkt `Add` zwischen TIC301 und TV301: Reglerausgang an `u1`, Kompensation an `u2`, `y` an die Stellung von TV301.

Warum braucht die Kompensation den Nenner $1 + T_1\,s$? Die fertige Anlage ist [R301R.mo](../models/R301R.mo); dort multipliziert der Eingang TY301_ON die Kompensation mit 1 (ein) oder 0 (aus).

**7. Vergleich im Lauf.** Öffnen Sie R301R, **Real time**, **Pacing** 600×, **Run**.

1. Setzen Sie TY301_ON auf 0 (aus) und TA301 auf 10 °C. Wie weit und wann sinkt TI301_PV?
2. Setzen Sie TA301 wieder auf 20 °C und warten Sie, bis sich nichts mehr ändert.
3. Setzen Sie TY301_ON auf 1 (ein) und TA301 wieder auf 10 °C.

Vergleichen Sie die größte Abweichung. Wo steht das Ventil am Ende, und welchen Anteil davon liefert die Aufschaltung?

**8. Vergleich im Frequenzbereich.** Entfernen Sie den Analysepunkt **L** (Rechtsklick auf die Leitung, **Remove analysis point**): Jetzt ist der Kreis geschlossen. Linearisieren Sie mit TY301_ON = 0 und mit TY301_ON = 1, und vergleichen Sie im Tab **Bode** den Kanal **TA301 → TI301_PV**. Ändern Sie in **Design** die Kompensation in eine rein stationäre (`b = {K}`, `a = {1}`) und linearisieren Sie noch einmal.

**9. Zum Nachdenken.**

- a) Die Aufschaltung ist aus dem linearen Modell berechnet. Warum muss der PI-Regler trotzdem noch etwas nachstellen?
- b) In Wirklichkeit ist die Dämmung nass geworden, $k_R A_{R,A}$ ist um die Hälfte größer, die Aufschaltung rechnet aber mit 0,2 kW/K. Was passiert nach einem Sprung der Außentemperatur, mit und ohne Regler?
- c) Der dynamische Anteil wirkt nur in den ersten Minuten. Warum ist er hier klein, und bei welcher Anlage wäre er wichtig?

## Hinweise

- Der Kessel hat keinen Zu- und Ablauf; sein Füllstand ändert sich nie. Im Tab **Modes** erscheinen deshalb ein Pol bei 0 (`r301.vessel.V`) und der Integrator des Reglers bei 0. Beide berühren keinen Kanal: Sie kürzen sich mit Nullstellen bei 0.
- Der Analysepunkt **L** öffnet den Kreis für alle Kanäle der Linearisierung: Das Ventil steht fest, wie im Skript, wo die Stellgröße fest ist. Für das Verhalten mit Regler (Aufgabe 8) muss er weg.
- Die Formelblöcke qra301 und qma301 kennen die Außentemperatur TA301 über ihren Namen; deshalb führt keine Leitung zu ihnen.
- Der Regler zeigt seinen Typ als lange graue Schrift (`…SimpleController.PI`); sie gehört zum Symbol.

## Lösung

??? success "1. Die Formeln des Skripts mit Zahlen"
    $$C_R = 995{,}6\ \tfrac{\mathrm{kg}}{\mathrm{m^3}} \cdot 2\ \mathrm{m^3} \cdot 4{,}184\ \tfrac{\mathrm{kJ}}{\mathrm{kg\,K}} = 8331\ \mathrm{kJ/K}, \qquad C_M = 1666\ \mathrm{kJ/K}$$

    $$a_R = 4 + 0{,}2 = 4{,}2\ \mathrm{kW/K}, \qquad a_M = 0{,}3 + 4 = 4{,}3\ \mathrm{kW/K}$$

    a) Der Nenner ist $(C_M s + a_M)(C_R s + a_R) - (k_W A_{M,R})^2 = C_M C_R\,s^2 + (C_M a_R + C_R a_M)\,s + a_M a_R - (k_W A_{M,R})^2$, also

    $$1{,}388 \cdot 10^7\,s^2 + 42\,822\,s + 2{,}06 = 0 \quad\Rightarrow\quad s_1 = -4{,}89 \cdot 10^{-5}\ \mathrm{s^{-1}},\ s_2 = -3{,}04 \cdot 10^{-3}\ \mathrm{s^{-1}}$$

    Die Zeitkonstanten sind $\tau_1 = 20\,460\ \mathrm{s}$ (5,7 h) und $\tau_2 = 329\ \mathrm{s}$.

    b) Für $s \to 0$:

    $$\frac{T_R}{Q} = \frac{k_W A_{M,R}}{a_M a_R - (k_W A_{M,R})^2} = \frac{4}{2{,}06} = 1{,}94\ \mathrm{K/kW}, \qquad \frac{T_R}{T_A} = \frac{k_R A_{R,A}\,a_M + k_W A_{M,R}\,k_M A_{M,A}}{2{,}06} = \frac{0{,}86 + 1{,}2}{2{,}06} = 1{,}00$$

    Bei festem Wärmeeintrag folgt der Kessel der Außentemperatur also eins zu eins: Die zugeführte Wärme kann nur an die Umgebung gehen.

    c) $$\frac{\Delta Q_\text{stat}}{T_A} = -\frac{k_R A_{R,A}\,a_M + k_W A_{M,R}\,k_M A_{M,A}}{k_W A_{M,R}} = -\frac{2{,}06}{4} = -0{,}515\ \mathrm{kW/K}, \qquad T_D = \frac{k_R A_{R,A}\,C_M}{k_R A_{R,A}\,a_M + k_W A_{M,R}\,k_M A_{M,A}} = 162\ \mathrm{s}$$

??? success "2. Linearisieren in fabelica"
    ![Der Tab Modes: Pole bei 0 (Füllstand, Integrator des Reglers), bei -1,56e-4 mit 6420 s, getragen von der Kesseltemperatur, und bei -0,00381 mit 262 s, getragen von der Manteltemperatur](../img/stoergroessenaufschaltung/02-modes.png)

    fabelica findet die Pole $-1{,}557 \cdot 10^{-4}\ \mathrm{s^{-1}}$ ($\tau = 6422\ \mathrm{s}$, getragen von `r301.vessel.medium.T`) und $-3{,}812 \cdot 10^{-3}\ \mathrm{s^{-1}}$ ($\tau = 262\ \mathrm{s}$, `w301.jacket.medium.T`), dazu die beiden Pole bei 0 aus den Hinweisen. Die stationären Verstärkungen:

    | Kanal | fabelica | Skript (Aufgabe 1) |
    |---|---|---|
    | qma301.y → w301.Q_In → TI301_PV | 0,4854 K/kW | 1,94 K/kW |
    | TA301 → TI301_PV | 0,2857 K/K | 1,00 K/K |

    ![Pole und Nullstellen des Kanals TA301 → TI301_PV: die Nullstelle bei -0,00706, die Pole bei -0,00381 und -0,000156](../img/stoergroessenaufschaltung/03-pole-nullstellen.png)

    Die Nullstelle des Kanals TA301 → TI301_PV liegt bei $-7{,}065 \cdot 10^{-3}\ \mathrm{s^{-1}}$; nach dem Skript wäre sie $-(k_R A_{R,A}\,a_M + k_W A_{M,R}\,k_M A_{M,A})/(k_R A_{R,A}\,C_M) = -6{,}18 \cdot 10^{-3}\ \mathrm{s^{-1}}$. Der langsame Pol ist dreimal so schnell, die Verstärkungen sind ein Viertel so groß.

??? success "3. Warum stimmt es nicht?"
    a) Der Mantel ist ideal durchmischt: Sein Wasser verlässt ihn mit der Manteltemperatur, $T_\text{Rücklauf} = T_M$.

    b) $\dot Q_\text{Eingang} = \dot m\,c_p\,(T_V - T_M)$ hängt von $T_M$ ab. Linearisiert:

    $$\Delta \dot Q_\text{Eingang} = c_p\,(T_V - T_{M,0})\,\Delta\dot m - \dot m_0\,c_p\,\Delta T_M$$

    Der zweite Term wirkt wie ein weiterer Wärmeverlust des Mantels, nicht an die Umgebung, sondern an den Vorlauf: Ist der Mantel wärmer, nimmt das durchströmende Wasser weniger auf. In der Bilanz des Mantels wird

    $$a_M^* = k_M A_{M,A} + k_W A_{M,R} + \dot m_0\,c_p$$

    und $\Delta Q = c_p\,(T_V - T_{M,0})\,\Delta\dot m$ ist der Wärmeeintrag bei fester Manteltemperatur, das $\Delta Q$ des Skripts. Sonst bleibt die Herleitung, wie sie ist.

    c) FI302_PV zeigt $\dot m_0 = 0{,}3516\ \mathrm{kg/s}$, also $\dot m_0\,c_p = 1{,}471\ \mathrm{kW/K}$ und $a_M^* = 5{,}771\ \mathrm{kW/K}$. Damit:

    | | Skript mit $a_M^*$ | fabelica |
    |---|---|---|
    | Pole | $-1{,}557 \cdot 10^{-4}$, $-3{,}812 \cdot 10^{-3}\ \mathrm{s^{-1}}$ | $-1{,}557 \cdot 10^{-4}$, $-3{,}812 \cdot 10^{-3}\ \mathrm{s^{-1}}$ |
    | $T_R/Q$ | $4/8{,}239 = 0{,}4855\ \mathrm{K/kW}$ | 0,4854 K/kW |
    | $T_R/T_A$ | $2{,}354/8{,}239 = 0{,}2857$ | 0,2857 |
    | Nullstelle $T_A$ | $-7{,}065 \cdot 10^{-3}\ \mathrm{s^{-1}}$ | $-7{,}065 \cdot 10^{-3}\ \mathrm{s^{-1}}$ |

    Jetzt stimmt alles auf vier Stellen. Die Aufschaltung wird

    $$\frac{\Delta Q_\text{stat}}{T_A} = -\frac{0{,}2 \cdot 5{,}771 + 4 \cdot 0{,}3}{4} = -0{,}5886\ \mathrm{kW/K}, \qquad T_D = \frac{0{,}2 \cdot 1666}{2{,}354} = 141{,}5\ \mathrm{s}$$

    Das Heizwasser hält den Mantel nahe an seiner Vorlauftemperatur. Deshalb folgt der Kessel bei festem Ventil der Außentemperatur nur zu 29 % und nicht ganz, wie bei festem Wärmeeintrag.

??? success "4. Die Ventilstellung als Stellgröße"
    a) **tic301.y → tv301.Position (L) → TI301_PV**: 0,2753 K/%.

    b) Aus den Verstärkungen: $K_y = 0{,}2753 / 0{,}4854 = 0{,}567\ \mathrm{kW/\%}$. Aus dem Ventil: Der Kanal **(L) → FI302_PV** hat 0,007745 kg/s je %, also $K_y = 4{,}184 \cdot (90 - 72{,}5) \cdot 0{,}007745 = 0{,}567\ \mathrm{kW/\%}$. Beides stimmt überein.

    c) $$K = \frac{-0{,}5886\ \mathrm{kW/K}}{0{,}567\ \mathrm{kW/\%}} = -1{,}038\ \%/\mathrm{K}$$

    Dasselbe ergibt sich ohne Formeln direkt aus den beiden Kanälen: $K = -(T_R/T_A)/(T_R/y) = -0{,}2857/0{,}2753 = -1{,}038\ \%/\mathrm{K}$. Fällt die Außentemperatur um 1 K, öffnet die Aufschaltung TV301 um 1,04 %.

??? success "5. Der Regelkreis"
    Phasenreserve 57,5° bei $\omega_D = 9{,}3 \cdot 10^{-4}\ \mathrm{rad/s}$, keine Grenze der Amplitudenreserve, $M_s = 1{,}22$. Der Kreis ist gut gedämpft; seine Zeitskala ist etwa $1/\omega_D \approx 18$ Minuten. Eine Störung der Außentemperatur bemerkt er erst, wenn der Kessel schon kälter wird.

??? success "6. Die Aufschaltung bauen"
    ![R301R: oben links die Kette TA301, die Abweichung von 20 degC, die Kompensation ty301, mit TY301_ON ein- und ausgeschaltet; ihr Ausgang im Summenpunkt sum301 zum Reglerausgang addiert](../img/stoergroessenaufschaltung/04-anlage-sga.png)

    Mit $K = -1{,}038\ \%/\mathrm{K}$, $T_D = 141{,}5\ \mathrm{s}$ und $T_1 = 30\ \mathrm{s}$: `b = {-146.9, -1.0379}`, `a = {30, 1}`. Ein reines $K\,(1 + T_D\,s)$ müsste einen Sprung der Außentemperatur unendlich schnell und hoch beantworten; das kann kein Ventil, und eine reine Ableitung verstärkt jedes Rauschen der Messung. Mit $T_1 = 30\ \mathrm{s}$ springt die Stellung bei einem Sprung von 10 K zuerst um $1{,}038 \cdot 10 \cdot 141{,}5/30 = 49\ \%$ und geht dann auf 10,4 % zurück. Bei 20 K wäre der Sprung schon größer als das, was das Ventil von 45 % aus noch öffnen kann.

??? success "7. Vergleich im Lauf"
    ![Echtzeit über 10 Stunden Anlagenzeit: TI301_PV sinkt nach dem ersten Sprung der Außentemperatur ohne Aufschaltung um 0,33 K, steigt beim Zurückstellen ebenso, und bleibt nach dem dritten Sprung mit Aufschaltung fast genau bei 70 degC](../img/stoergroessenaufschaltung/05-sprung.png)

    | Sprung der Außentemperatur 20 → 10 °C | größte Abweichung von TI301_PV | nach |
    |---|---|---|
    | ohne Aufschaltung | −0,33 K | 28 min |
    | mit stationärer Aufschaltung ($T_D = 0$) | −0,047 K | 9 min |
    | mit dynamischer Aufschaltung | −0,014 K | 12 min |

    Am Ende steht TV301 auf 55,8 %. Die Aufschaltung liefert $1{,}038 \cdot 10 = 10{,}4\ \%$, der PI-Regler nur noch 0,35 %; ohne Aufschaltung muss er die ganzen 10,7 % aufbringen, und das dauert.

??? success "8. Vergleich im Frequenzbereich"
    ![Bode-Diagramm des geschlossenen Kreises von TA301 nach TI301_PV: ohne Aufschaltung höchstens -26 dB, mit dynamischer Aufschaltung höchstens -56 dB](../img/stoergroessenaufschaltung/06-bode-geschlossen.png)

    Mit geschlossenem Kreis geht der Betrag bei tiefen Frequenzen gegen 0 (der Integrator regelt jede bleibende Abweichung aus) und bei hohen Frequenzen ebenfalls (der Kessel ist träge). Dazwischen liegt der größte Betrag:

    | | größter Betrag $|T_R/T_A|$ | bei |
    |---|---|---|
    | ohne Aufschaltung | 0,050 K/K (−26 dB) | $7{,}4 \cdot 10^{-4}\ \mathrm{rad/s}$ |
    | stationäre Aufschaltung | 0,0070 K/K (−43 dB) | $1{,}4 \cdot 10^{-3}\ \mathrm{rad/s}$ |
    | dynamische Aufschaltung | 0,0015 K/K (−56 dB) | $1{,}5 \cdot 10^{-3}\ \mathrm{rad/s}$ |

    Die stationäre Aufschaltung drückt die Störung um den Faktor 7, die dynamische um den Faktor 34.

??? success "9. Zum Nachdenken"
    a) Die Anlage ist nicht linear: Für 10 K weniger braucht sie 10,7 % mehr Ventil, das lineare Modell sagt 10,4 %. Den Rest, und jeden Fehler im Modell, gleicht der I-Anteil aus. Aufschaltung und Regelung ergänzen sich: Die Aufschaltung handelt sofort und ungefähr, der Regler spät und genau.

    b) Die Aufschaltung gleicht dann nur einen Teil des zusätzlichen Verlusts aus. Ohne Regler bliebe eine Abweichung; mit dem PI-Regler verschwindet sie wieder, nur die vorübergehende Abweichung wird größer. Ein Lauf mit 0,3 kW/K in qra301 und unveränderter Aufschaltung: Nach dem Sprung von 20 auf 10 °C sinkt TI301_PV ohne Aufschaltung um 0,43 K, mit ihr um 0,14 K (mit richtigem Modell 0,014 K). Auch eine ungenaue Aufschaltung hilft also noch.

    c) $T_D = 141{,}5\ \mathrm{s}$ ist klein gegen die Zeitkonstante des Kessels von 107 Minuten: Der Mantel ist schnell, die Wärme der Kompensation kommt fast so schnell an, wie der Verlust wirkt. Wichtig wird der dynamische Anteil, wenn der Stellweg langsamer ist als der Weg der Störung, etwa bei einem dicken Mantel mit viel Stahl oder einer Störung, die direkt am Kessel angreift.
