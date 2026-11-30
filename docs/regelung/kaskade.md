# Kaskadenregelung: Temperatur über den Heizwasserstrom

**Skript:** Regelungstechnik, *Kaskadenregelung* (Außen- und Innenkreis, Auslegungshinweise) · **Modell:** [R302.mo](../models/R302.mo) mit einem Regelkreis, Lösung als Kaskade [R302R.mo](../models/R302R.mo) · **Dauer:** etwa 60 Minuten

Im Skript gibt ein Temperaturregler TIC den Sollwert eines Durchflussreglers FIC vor, der das Ventil des Heizmediums stellt. Störungen im Heizmedium regelt dann der schnelle Innenkreis aus, bevor sie die Temperatur erreichen. Hier ist es ein beheizter Rührkessel, dessen Heizwassernetz im Druck schwankt. Sie messen zuerst, was ein einzelner Temperaturregler aus einem Druckabfall macht, bauen dann die Kaskade und legen Innen- und Außenkreis nacheinander mit der linearen Analyse aus, wie es das Skript verlangt: den Innenkreis zuerst.

## Die Anlage

![Das Modell R302: links der Heizwasser-Vorlauf mit veränderlichem Druck HW302_P, das Stellventil FV302 mit seinem Antrieb, dahinter die Durchflussmessung FT302, der Heizmantel W302 unter dem Rührkessel R302; der Temperaturregler TIC302 stellt das Ventil direkt](../img/kaskade/01-anlage.png)

- **hw** ist der Heizwasser-Vorlauf, 90 °C. Sein Druck kommt von außen: HW302_P in bar.
- **FV302** ist das Stellventil ($K_{vs} = 2\ \mathrm{m^3/h}$, linear). Sein Antrieb **FV302_ACT** folgt der Stellgröße mit 5 s Verzögerung.
- **FT302** misst den Heizwasserstrom unmittelbar hinter dem Ventil, wie es das Skript empfiehlt.
- **W302** und **R302** sind Heizmantel und Rührkessel aus der Übung [Störgrößenaufschaltung](stoergroessenaufschaltung.md): 0,4 m³ und 2 m³ Wasser, $k_W A_{M,R} = 4\ \mathrm{kW/K}$. Der Kessel verliert $0{,}5\ \mathrm{kW/K} \cdot (T_R - 20\,{}^\circ\mathrm{C})$ an die Umgebung (qra302).
- **TIC302** ist ein PI-Regler ($k = 20\ \%/\mathrm{K}$, $T_i = 2000\ \mathrm{s}$) mit seinem Ausgang auf den Antrieb des Ventils. Auf dieser Leitung liegt ein Analysepunkt **L**.

Im Arbeitspunkt hält TIC302 den Kessel auf 70 °C; dafür braucht er 25 kW, also 0,4346 kg/s Heizwasser bei 55,8 % Ventilstellung.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC302_SP | Sollwert der Reaktortemperatur in °C | 70 °C |
| HW302_P | Vordruck des Heizwassers in bar | 3 bar |

Ausgänge: TI302_PV (Reaktortemperatur), FI302_PV (Heizwasserstrom in kg/s). Der Rücklauf geht an 1 bar.

## Aufgaben

**1. Von Hand.** Der Vordruck fällt von 3 auf 2 bar, das Ventil bleibt, wo es ist. Ventil und Mantel sind Widerstände, durch die der Massenstrom mit der Wurzel des Druckabfalls wächst.

- a) Auf welchen Wert fällt der Heizwasserstrom?
- b) Wie viel Heizleistung fehlt dem Mantel im ersten Augenblick ($T_V = 90\,{}^\circ\mathrm{C}$, $T_M = 76{,}25\,{}^\circ\mathrm{C}$, $c_p = 4{,}184\ \mathrm{kJ/(kg\,K)}$)?

**2. Ohne Kaskade.**

1. Öffnen Sie R302, wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 60× und klicken Sie **Run**.
2. Setzen Sie im Tab **Signals** HW302_P auf 2.
3. Beobachten Sie FI302_PV und TI302_PV, bis sich nichts mehr ändert.

Wie tief sinkt die Temperatur, und wann? Wie lange dauert es, bis der Heizwasserstrom wieder bei 0,43 kg/s ist? Warum so lange?

**3. Die Kaskade bauen.** Wechseln Sie in **Design**:

1. Platzieren Sie einen zweiten `LimPID` als Durchflussregler FIC302: PI, $k = 100\ \%/(\mathrm{kg/s})$, $T_i = 5\ \mathrm{s}$, Ausgang 0…100 %.
2. Verbinden Sie den Ausgang von TIC302 mit `u_s` von FIC302, den Ausgang von FI302 mit `u_m` und `y` von FIC302 mit dem Antrieb FV302_ACT.
3. TIC302 gibt jetzt einen Massenstrom vor: Begrenzen Sie ihn auf 0…0,75 kg/s und setzen Sie $k = 0{,}154\ (\mathrm{kg/s})/\mathrm{K}$. Warum gerade diesen Wert?

Die fertige Kaskade ist [R302R.mo](../models/R302R.mo).

**4. Der Innenkreis zuerst.** Legen Sie auf beide Reglerausgänge einen Analysepunkt **L** (Rechtsklick auf die Leitung, **Analysis point: Loop transfer, opened here (L)**). Mit beiden Punkten ist auch der Außenkreis offen, als stünde TIC302 auf Hand.

1. **Real time**, **Run**, im Tab **Linear analysis** **the run's state now**.
2. Wählen Sie den Kanal **fic302.y → fv302_ACT.u (L) → fic302.y (L)** und den Tab **Bode**.

Wie groß sind Durchtrittsfrequenz und Phasenreserve? Begründen Sie beide von Hand aus $k$, $T_i$, der Zeitkonstante des Antriebs und der Verstärkung des Ventils (Kanal **… (L) → FI302_PV**).

**5. Dann der Außenkreis.** Entfernen Sie den Analysepunkt am Ausgang von FIC302, der Innenkreis ist wieder geschlossen. Linearisieren Sie erneut und lesen Sie die Reserven des Kanals **tic302.y → fic302.u_s (L) → tic302.y (L)** ab. Vergleichen Sie mit dem einzelnen Regelkreis von R302 (Kanal **tic302.y → fv302_ACT.u (L) → tic302.y (L)**). Ist die Faustregel des Skripts, $T_\text{innen} \le \tfrac15\,T_\text{außen}$, erfüllt?

**6. Mit Kaskade.** Wiederholen Sie Aufgabe 2 mit R302R. Wie tief sinkt die Temperatur jetzt, und wie schnell ist der Heizwasserstrom zurück?

**7. Zum Nachdenken.**

- a) Linearisieren Sie beide Anlagen noch einmal bei 2 bar Vordruck (HW302_P auf 2, warten, bis sich nichts mehr ändert). Wie ändert sich die Verstärkung der Strecke, die der Temperaturregler sieht, ohne und mit Kaskade? Was bedeutet das für die Reglereinstellung?
- b) Welche Störung des Heizwassers regelt die Kaskade *nicht* schneller aus als der einzelne Regler?
- c) Wann wäre die Kaskade nutzlos oder sogar schädlich?

## Hinweise

- Ein Analysepunkt **L** öffnet seinen Kreis für die ganze Linearisierung. Liegt nur einer am Innenkreis, sieht fabelica den Innenkreis mitsamt geschlossenem Außenkreis; dessen Integrator verdirbt die Amplitudenreserve bei sehr tiefen Frequenzen. Deshalb in Aufgabe 4 beide Punkte.
- Der Antrieb ist hier ein Verzögerungsglied erster Ordnung (`FirstOrder`, 5 s), kein Stellungsregler aus der Fabelica-Bibliothek: So hat der Innenkreis eine Dynamik, die sich linearisieren lässt.
- Der Kessel hat keinen Zu- und Ablauf: Pol bei 0 im Tab **Modes** (`r302.vessel.V`), dazu die Integratoren der Regler bei 0.

## Lösung

??? success "1. Von Hand"
    a) Vor dem Abfall liegen 2 bar über Ventil und Mantel (3 bar auf 1 bar), danach 1 bar. Der Massenstrom fällt mit der Wurzel:

    $$\dot m = 0{,}4346\ \mathrm{kg/s} \cdot \sqrt{\tfrac{1\ \mathrm{bar}}{2\ \mathrm{bar}}} = 0{,}3073\ \mathrm{kg/s}$$

    b) $$\Delta\dot Q = \Delta\dot m\,c_p\,(T_V - T_M) = 0{,}127\ \mathrm{kg/s} \cdot 4{,}184\ \mathrm{kJ/(kg\,K)} \cdot 13{,}75\ \mathrm{K} = 7{,}3\ \mathrm{kW}$$

    Das ist fast ein Drittel der 25 kW, die der Kessel braucht.

??? success "2. Ohne Kaskade"
    ![Echtzeit, ein Regelkreis: nach dem Druckabfall fällt FI302_PV sofort von 0,43 auf 0,31 kg/s und kehrt erst nach einer Dreiviertelstunde zurück; TI302_PV sinkt dabei um 0,6 K](../img/kaskade/02-ohne-kaskade.png)

    FI302_PV fällt sofort auf 0,3073 kg/s, genau wie in Aufgabe 1. TI302_PV sinkt um 0,59 K auf 69,41 °C, am tiefsten 40 Minuten nach dem Druckabfall. Erst nach 47 Minuten ist der Heizwasserstrom wieder auf 1 % am alten Wert; FV302 steht dann auf 79,1 %.

    Der Regler sieht den Druckabfall nicht. Er merkt ihn erst, wenn der fehlende Wärmestrom den Mantel und dann den Kessel abgekühlt hat, und gleicht ihn so langsam aus, wie er für den trägen Kessel eingestellt ist.

??? success "3. Die Kaskade bauen"
    ![R302R: TIC302 gibt FIC302 den Sollwert, FIC302 stellt den Antrieb des Ventils, FI302 misst den Istwert](../img/kaskade/03-anlage-kaskade.png)

    Im einzelnen Kreis wirkt TIC302 mit $20\ \%/\mathrm{K}$ auf das Ventil, und 1 % Ventil bringt 0,007695 kg/s (Kanal **(L) → FI302_PV** in Aufgabe 4). Soll der Außenkreis gleich schnell bleiben, muss TIC302 jetzt $20 \cdot 0{,}007695 = 0{,}154\ (\mathrm{kg/s})/\mathrm{K}$ vorgeben: Der geschlossene Innenkreis hat die Verstärkung 1.

??? success "4. Der Innenkreis zuerst"
    ![Bode-Diagramm des Innenkreises: die Linie über dem Diagramm nennt keine Grenze der Amplitudenreserve und eine Phasenreserve von 90 Grad bei 0,154 rad/s](../img/kaskade/05-innenkreis.png)

    Durchtrittsfrequenz $\omega_D = 0{,}154\ \mathrm{rad/s}$, Phasenreserve 90°, keine Grenze der Amplitudenreserve, $M_s = 1{,}0$.

    Von Hand: Der Antrieb ist $1/(5\,s + 1)$, das Ventil hat $K_v = 0{,}007695\ \mathrm{(kg/s)/\%}$. Mit $T_i = 5\ \mathrm{s}$ kürzt die Nullstelle des PI-Reglers den Pol des Antriebs:

    $$L(s) = k\,\frac{1 + T_i\,s}{T_i\,s}\cdot\frac{K_v}{5\,s + 1} = \frac{k\,K_v}{T_i\,s}, \qquad \omega_D = \frac{k\,K_v}{T_i} = \frac{100 \cdot 0{,}007695}{5\ \mathrm{s}} = 0{,}154\ \mathrm{rad/s}$$

    Ein reiner Integrator hat überall −90° Phase, also 90° Reserve. Der Innenkreis schließt sich wie ein Verzögerungsglied mit $1/\omega_D = 6{,}5\ \mathrm{s}$.

??? success "5. Dann der Außenkreis"
    ![Bode-Diagramm des Außenkreises mit geschlossenem Innenkreis: Phasenreserve 59 Grad bei 7,6e-4 rad/s](../img/kaskade/06-aussenkreis.png)

    | | Phasenreserve | bei $\omega_D$ | Amplitudenreserve | $M_s$ |
    |---|---|---|---|---|
    | Außenkreis der Kaskade | 59,3° | $7{,}58 \cdot 10^{-4}\ \mathrm{rad/s}$ | 46,8 dB | 1,18 |
    | einzelner Regelkreis (R302) | 59,3° | $7{,}57 \cdot 10^{-4}\ \mathrm{rad/s}$ | 49,0 dB | 1,18 |

    Der Außenkreis ist so schnell und so gut gedämpft wie der einzelne Kreis: Gegen seine Zeitskala von $1/\omega_D \approx 1320\ \mathrm{s}$ ist der Innenkreis mit 6,5 s sofort fertig. Die Faustregel verlangt einen Faktor 5, hier ist es ein Faktor 200. Nur die Amplitudenreserve ist etwas kleiner: Bei hohen Frequenzen, wo der Innenkreis nicht mehr folgt, kostet er Phase.

??? success "6. Mit Kaskade"
    ![Echtzeit, Kaskade: nach dem Druckabfall ist FI302_PV nach einer halben Minute wieder bei 0,43 kg/s, TI302_PV bleibt bei 70 Grad](../img/kaskade/04-mit-kaskade.png)

    Der Heizwasserstrom fällt wieder auf 0,31 kg/s, ist aber nach 32 s wieder auf 1 % am alten Wert: FIC302 öffnet das Ventil auf 79,4 %. TI302_PV sinkt nur um 0,004 K, um den Faktor 160 weniger als ohne Kaskade.

??? success "7. Zum Nachdenken"
    a) Bei 2 bar:

    | Strecke des Temperaturreglers | 3 bar | 2 bar |
    |---|---|---|
    | einzeln: Ventilstellung → TI302_PV | 0,1739 K/% | 0,1207 K/% |
    | Kaskade: Sollwert FIC302 → TI302_PV | 22,60 K/(kg/s) | 22,60 K/(kg/s) |

    Ohne Kaskade verliert die Strecke 31 % Verstärkung, die Durchtrittsfrequenz des Kreises fällt von $7{,}57 \cdot 10^{-4}$ auf $5{,}74 \cdot 10^{-4}\ \mathrm{rad/s}$: Der Kreis wird langsamer. Mit Kaskade sieht der Temperaturregler einen Massenstrom, und der hängt nicht mehr vom Druck ab. Das meint das Skript mit *bessere Robustheit*: Der Innenkreis nimmt Ventilkennlinie und Vordruck aus der Strecke des Außenkreises.

    b) Eine Änderung der Vorlauftemperatur. Der Durchfluss bleibt dabei, wie er ist, der FIC sieht nichts; nur der Temperaturregler merkt es, so spät wie ohne Kaskade. Eine Kaskade hilft nur gegen Störungen, die ihr Innenkreis misst.

    c) Wenn der Innenkreis nicht deutlich schneller ist als der Außenkreis, etwa bei einem trägen Antrieb, einer stark gedämpften Messung oder einer Strecke, deren schneller Teil gar nicht im Innenkreis liegt. Dann kostet der zweite Regler nur Phase und Bedienaufwand.
