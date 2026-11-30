# Totzeit: Förderband mit Bandwaage

**Skript:** Regelungstechnik, *Totzeitkompensation* · **Modell:** [F101.mo](../models/F101.mo), Lösung mit Smith-Prädiktor [F101R.mo](../models/F101R.mo) · **Dauer:** etwa 90 Minuten

Eine Dosierschnecke gibt Schüttgut auf ein Förderband, eine Bandwaage 30 m weiter misst den Massenstrom, und ein Regler stellt die Schnecke nach dem Messwert der Waage. Was die Schnecke ändert, sieht die Waage erst, wenn das Band es zu ihr gebracht hat: 20 s später. Im Skript steht, was diese Totzeit im Frequenzbereich bedeutet. Hier sehen Sie, wie sie die Reglereinstellung begrenzt, wie ein Smith-Prädiktor diese Grenze umgeht und was er dafür vom Modell der Strecke verlangt.

## Die Anlage

![Das Modell F101: links der Sollwert FIC101_SP und der PI-Regler fic101, dann die Aufgabe feeder, die Summe aufgabe mit der Störung Z_AUFGABE, das Band belt und die Bandwaage scale mit dem Messwert FI101_PV, der zum Regler zurückgeht](../img/totzeit/01-anlage.png)

Das Modell besteht aus Blöcken der Modelica Standard Library:

- **fic101**: der Mengenregler, ein PI-Regler mit $K_R = 0{,}05\ \%/(\mathrm{t/h})$ und $T_i = 4\ \mathrm{s}$; sein Ausgang ist die Stellung der Aufgabe, 0…100 %.
- **feeder**: die Aufgabe (Dosierschnecke), 2 t/h je Prozent Stellung; sie folgt ihr mit $T_1 = 4\ \mathrm{s}$ (PT1).
- **aufgabe** addiert die Störung Z_AUFGABE: Schüttgut, das schlechter fließt, als die Stellung erwarten lässt.
- **belt**: das Band, eine reine Totzeit (Modelica.Blocks.Nonlinear.FixedDelay): 30 m von der Aufgabe bis zur Waage bei $v = 1{,}5\ \mathrm{m/s}$.
- **scale**: die Bandwaage; sie multipliziert Belastung und Bandgeschwindigkeit und glättet mit $T_m = 2\ \mathrm{s}$ (PT1).

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| FIC101_SP | Sollwert des Massenstroms in t/h | 100 t/h |
| Z_AUFGABE | Störung an der Aufgabe in t/h | 0 t/h |

Ausgänge: FI101_PV (Massenstrom an der Waage, der Messwert) und F_AUFGABE (Massenstrom an der Aufgabe; in einer echten Anlage nicht gemessen, hier zum Vergleich), beide in t/h. Die Stellung der Aufgabe ist die Variable `fic101.y`.

## Aufgaben

**1. Von Hand.**

- a) Wie groß ist die Totzeit $T_t$ zwischen Aufgabe und Waage?
- b) Die Totzeit hat die Übertragungsfunktion $G(s) = e^{-sT_t}$. Geben Sie Betrag und Phase bei $\omega = 0{,}01$, $0{,}05$ und $0{,}1\ \mathrm{rad/s}$ an. Bei welcher Frequenz dreht sie die Phase um −90°, bei welcher um −180°? Vergleichen Sie mit dem Bode-Diagramm im Skript (dort über $\omega T_t$).
- c) Der offene Kreis ist $L(s) = G_R(s)\,K_S\,\dfrac{1}{1 + T_1 s}\,\dfrac{1}{1 + T_m s}\,e^{-sT_t}$ mit $G_R(s) = K_R\left(1 + \dfrac{1}{T_i s}\right)$ und $K_S = 2\ (\mathrm{t/h})/\%$. Vereinfachen Sie ihn mit $T_i = T_1$. Bei welcher Frequenz $\omega_c$ ist $|L| = 1$? Wie groß ist die Phasenreserve ohne und mit Totzeit?
- d) Bei welcher Frequenz erreicht die Phase −180°? Bei welcher Reglerverstärkung $K_{R,\text{krit}}$ wird der Kreis instabil, mit welcher Schwingungsdauer?

**2. Ein Sollwertsprung.**

1. Öffnen Sie F101 mit **File › Open…**.
2. Wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 10× und klicken Sie **Run**.
3. Setzen Sie im Tab **Signals** FIC101_SP auf 120.

Wann ändert sich F_AUFGABE, wann FI101_PV? Wann erreicht FI101_PV 120 t/h, wie weit schwingt es über?

**3. Ein schnellerer Regler.** Wechseln Sie in **Design**, wählen Sie fic101 und setzen Sie `k` auf 0,15. Wiederholen Sie Aufgabe 2. Was geschieht? Messen Sie die Schwingungsdauer und vergleichen Sie mit Aufgabe 1d.

**4. Der Smith-Prädiktor.** Öffnen Sie F101R. Unter dem Band liegt ein Modell der Strecke im Regler: **modelFeeder** und **modelScale** bilden das totzeitfreie Streckenmodell $\hat G(s)$ mit dem Ausgang $\hat y_p$, **modelBelt** die Totzeit $e^{-s\hat T_t}$ mit dem Ausgang $\hat y$. Der Regler bekommt $y - \hat y + \hat y_p$ (Block **smith**).

- a) Vergleichen Sie mit dem Bild des Smith-Prädiktors im Skript. Was sieht der Regler, wenn das Modell stimmt?
- b) fic101 hat hier $K_R = 0{,}5\ \%/(\mathrm{t/h})$, zehnmal so viel wie in F101. Wiederholen Sie den Sollwertsprung von Aufgabe 2 und vergleichen Sie.

**5. Linear analysis.** Die Verbindung von **smith** zum Regler trägt einen Analysepunkt **L**. Starten Sie F101R in **Real time**, öffnen Sie den Tab **Linear analysis** und klicken Sie **steady state**. Lesen Sie Durchtrittsfrequenz und Phasenreserve ab. Setzen Sie dann `k` von fic101 auf 0,05 (die Einstellung von F101) und klicken Sie noch einmal **steady state**. Mit diesen Werten: Wie groß ist die Phasenreserve von F101, mit seiner Totzeit? Vergleichen Sie mit Aufgabe 1c.

**6. Das Modell stimmt nicht.** Der Asynchronmotor des Bandes schlüpft unter Last: Das Band läuft langsamer, die Totzeit wird länger, das Modell im Regler bleibt bei 20 s. Setzen Sie in F101R (mit `k` = 0,5) `delayTime` von **belt** auf `30/1.35` (22,2 s), dann auf `30/1.2` (25 s), und wiederholen Sie jeweils den Sollwertsprung.

- a) Was geschieht?
- b) Wie viel zusätzliche Totzeit verträgt ein Kreis mit der Phasenreserve $\varphi_R$ bei $\omega_c$? Rechnen Sie für F101R und für F101 und vergleichen Sie mit den Läufen.

**7. Eine Störung.** Setzen Sie in F101 und in F101R (mit stimmendem Modell) Z_AUFGABE auf −20. Wie tief fällt FI101_PV, und wann ist es wieder innerhalb von 1 t/h um 100 t/h? Warum kann kein Regler den Einbruch auf 80 t/h verhindern?

**8. Nachdenken.**

- a) Setzen Sie in F101 einen Analysepunkt **L** auf die Verbindung von scale zu fic101 und linearisieren Sie. Warum zeigt fabelica den Kreis nicht?
- b) Die Waage misst die Bandgeschwindigkeit ohnehin. Wie ließe sich der Smith-Prädiktor damit gegen den Schlupf aus Aufgabe 6 schützen?
- c) Das Skript nennt als zweiten Weg die geeignete Wahl der Reglerparameter. Was gibt man dabei auf?

## Hinweise

- Die Totzeit sehen Sie am besten im Plot, F_AUFGABE und FI101_PV übereinander. Mit **Pacing** 10× vergehen 20 s Totzeit in 2 s.
- Der Regler beginnt nach jeder Änderung von `k` im Gleichgewicht: Sein Integrator startet bei $50\,\%/K_R$ (`xi_start = 50/fic101.k`).
- fabelica linearisiert ohne Totzeit. Ein Totzeitglied hat unendlich viele Zustände, den ganzen Bandinhalt; beim Linearisieren hält fabelica deshalb den Ausgang des Bandes fest. Ein Kreis über das Band erscheint offen, die Phase der Totzeit rechnen Sie selbst dazu: $-\omega T_t$.

## Lösung

??? success "1. Von Hand"
    a) $T_t = 30\ \mathrm{m} / 1{,}5\ \mathrm{m/s} = 20\ \mathrm{s}$.

    b) $|e^{-j\omega T_t}| = 1$ bei allen Frequenzen (0 dB), die Phase ist $-\omega T_t$:

    | $\omega$ in rad/s | 0,01 | 0,05 | 0,1 |
    |---|---|---|---|
    | Phase | −11,5° | −57,3° | −114,6° |

    −90° bei $\omega = \pi/(2T_t) = 0{,}0785\ \mathrm{rad/s}$, −180° bei $\omega = \pi/T_t = 0{,}157\ \mathrm{rad/s}$. Im Bild des Skripts ist das $\omega T_t = \pi/2 \approx 1{,}57$ für −π/2: Die Kurve fällt dort steil, weil die Frequenzachse logarithmisch, die Phase aber linear in $\omega$ ist.

    c) Mit $T_i = T_1$ kürzt sich der Pol der Aufgabe gegen die Nullstelle des Reglers:

    $$L(s) = \frac{K_R K_S}{T_i\,s}\cdot\frac{1}{1 + T_m s}\,e^{-sT_t} = \frac{0{,}025\ \mathrm{s^{-1}}}{s\,(1 + 2\ \mathrm{s}\cdot s)}\,e^{-20\ \mathrm{s}\cdot s}$$

    Der Betrag hängt nicht von der Totzeit ab. $|L| = 1$ bei $\omega_c \approx K_R K_S/T_i = 0{,}025\ \mathrm{rad/s}$ (genauer 0,02497, weil $2\omega_c \ll 1$). Ohne Totzeit ist die Phase dort $-90° - \arctan(2\ \mathrm{s}\cdot\omega_c) = -92{,}9°$, die Phasenreserve **87,1°**. Die Totzeit dreht um $\omega_c T_t = 0{,}50\ \mathrm{rad} = 28{,}6°$ weiter: Phasenreserve **58,5°**.

    d) Die Phase erreicht −180°, wenn $\omega T_t + \arctan(T_m\omega) = \pi/2$; numerisch $\omega_{180} = 0{,}0714\ \mathrm{rad/s}$. Dort ist $|L| = 0{,}025/(0{,}0714\cdot\sqrt{1 + (2 \cdot 0{,}0714)^2}) = 0{,}346$, die Amplitudenreserve 2,89 (9,2 dB). Instabil wird der Kreis bei $K_{R,\text{krit}} = 2{,}89 \cdot 0{,}05 = 0{,}144\ \%/(\mathrm{t/h})$ mit der Schwingungsdauer $2\pi/\omega_{180} = 88\ \mathrm{s}$, gut viermal die Totzeit.

??? success "2. Ein Sollwertsprung"
    ![Echtzeit, F101: der Sollwert springt bei 30 s auf 120 t/h; F_AUFGABE steigt sofort, FI101_PV 20 s später, schwingt auf 121,5 t/h über und erreicht 120 t/h nach gut einer Minute](../img/totzeit/02-sollwert.png)

    F_AUFGABE steigt sofort mit dem Sollwert, FI101_PV genau **20 s später**: die Totzeit. FI101_PV erreicht 120 t/h 71,5 s nach dem Sprung, schwingt auf **121,5 t/h** über (7,6 %) und bleibt 109 s nach dem Sprung innerhalb von 1 % um 120 t/h. Die Aufgabe steht am Ende bei 60 % Stellung.

??? success "3. Ein schnellerer Regler"
    ![Echtzeit, F101 mit k = 0,15: nach dem Sollwertsprung schwingt FI101_PV mit wachsender Amplitude, Periode 87 s](../img/totzeit/03-instabil.png)

    Mit $K_R = 0{,}15$ schwingt der Kreis mit wachsender Amplitude und der Periode **87 s**; gut 900 s nach dem Sprung erreicht FI101_PV schon 186 t/h. Mit $K_R = 0{,}14$ klingt die Schwingung (88 s) noch langsam ab, mit 0,10 schwingt FI101_PV auf 131,8 t/h über (Periode 100 s). Die Grenze liegt zwischen 0,14 und 0,15, wie in Aufgabe 1d gerechnet. Ohne Totzeit wäre der Kreis bei jeder Verstärkung stabil: Die Phase von $L$ erreicht dann nie −180°.

??? success "4. Der Smith-Prädiktor"
    ![Das Modell F101R: unter dem Band das Modell der Strecke im Regler, modelFeeder, modelScale und modelBelt; der Block smith bildet y − y_m + y_p für den Regler](../img/totzeit/04-smith-anlage.png)

    a) F101R ist das Bild des Skripts: $\hat G(s)$ = modelFeeder · modelScale, $e^{-s\hat T_t}$ = modelBelt. Stimmt das Modell, ist $y = \hat y$, und der Regler sieht nur $\hat y_p$, die Strecke ohne Totzeit. Er regelt einen Kreis ohne Totzeit, sein Ergebnis erreicht die Waage 20 s später.

    ![Echtzeit, F101R: nach dem Sollwertsprung folgt FI101_PV nach 20 s Totzeit in wenigen Sekunden, mit 0,9 t/h Überschwingen](../img/totzeit/05-smith-sollwert.png)

    b) FI101_PV beginnt wie in F101 20 s nach dem Sprung, erreicht 120 t/h aber schon **29,5 s** nach dem Sprung, schwingt nur auf **120,9 t/h** über und ist nach **28,5 s** innerhalb von 1 %. In F101 waren es 109 s. Schneller als die Totzeit geht es nicht: Der Prädiktor kompensiert sie nicht, er nimmt sie nur aus dem Regelkreis.

??? success "5. Linear analysis"
    ![Linear analysis, F101R: der Kreis des Smith-Prädiktors mit k = 0,5 (Phasenreserve 65,5° bei 0,228 rad/s) und mit k = 0,05 (87,1° bei 0,025 rad/s)](../img/totzeit/06-smith-bode.png)

    Mit $K_R = 0{,}5$: Phasenreserve **65,5°** bei $\omega_c = 0{,}228\ \mathrm{rad/s}$. Mit $K_R = 0{,}05$: **87,1°** bei $\omega_c = 0{,}0250\ \mathrm{rad/s}$, die Werte aus Aufgabe 1c ohne Totzeit. Die Linearisierung hält die Ausgänge beider Totzeiten fest; was übrig bleibt, ist genau der Kreis über $\hat G$, den der Regler im Smith-Prädiktor sieht. F101 hat bei derselben Durchtrittsfrequenz die Totzeit dazu:

    $$\varphi_R = 87{,}1° - 0{,}0250\ \mathrm{rad/s} \cdot 20\ \mathrm{s} \cdot \frac{180°}{\pi} = 58{,}5°$$

    Mit $K_R = 0{,}5$ ohne Prädiktor wären es $65{,}5° - 0{,}228 \cdot 20 \cdot 180°/\pi = -195°$: weit instabil.

??? success "6. Das Modell stimmt nicht"
    ![Echtzeit, F101R mit 25 s Totzeit im Band und 20 s im Modell: FI101_PV schwingt sich auf](../img/totzeit/07-smith-falsch.png)

    a) Bei 22,2 s schwingt FI101_PV auf 125,2 t/h über und braucht 84,5 s statt 28,5 s bis in das 1-%-Band. Bei 24 s (`30/1.25`) klingt die Schwingung kaum noch ab, bei 25 s schwingt sie sich auf, bis die Stellung an ihre Grenzen stößt. Jetzt ist $y \neq \hat y$, und der Unterschied läuft mit voller Totzeit durch den Kreis eines Reglers, der für einen Kreis ohne Totzeit eingestellt ist.

    b) Eine zusätzliche Totzeit $\Delta T$ dreht die Phase bei $\omega_c$ um $\omega_c\,\Delta T$, ohne den Betrag zu ändern. Instabil wird es bei $\Delta T_\text{max} = \varphi_R/\omega_c$:

    - F101R: $65{,}5° \cdot \pi/180° / 0{,}228\ \mathrm{rad/s} = 5{,}0\ \mathrm{s}$, also bei etwa 25 s im Band, wie im Lauf;
    - F101: $58{,}5° \cdot \pi/180° / 0{,}0250\ \mathrm{rad/s} = 40{,}9\ \mathrm{s}$: Der langsame Regler verträgt ein Band, das nur ein Drittel so schnell läuft.

    Der Smith-Prädiktor tauscht Robustheit gegen Geschwindigkeit, wie das Skript sagt.

??? success "7. Eine Störung"
    ![Echtzeit, F101: Z_AUFGABE bei 30 s auf −20 t/h; F_AUFGABE fällt sofort auf 80 t/h, FI101_PV 20 s später; der Regler holt die Aufgabe langsam zurück, FI101_PV schwingt auf 101,5 t/h über](../img/totzeit/08-stoerung.png)

    ![Echtzeit, F101R: dieselbe Störung; die Aufgabe ist knapp 30 s nach der Störung wieder bei 100 t/h, FI101_PV nach gut 50 s](../img/totzeit/09-smith-stoerung.png)

    | | F101 | F101R |
    |---|---|---|
    | FI101_PV fällt ab | 20 s nach der Störung | 20 s nach der Störung |
    | tiefster Wert | 80,0 t/h, 40 s nach der Störung | 80,0 t/h, 40 s nach der Störung |
    | wieder innerhalb von 1 t/h | nach 136,5 s (mit 1,5 t/h Überschwingen) | nach 51,5 s |
    | fehlende Menge | 259 kg | 135 kg |

    Die Störung erreicht die Waage nach 20 s; erst dann merkt sie der Regler. Was er an der Aufgabe ändert, kommt wieder 20 s später an der Waage an. 40 s lang fehlen also bei jedem Regler die vollen 20 t/h, mindestens $20\ \mathrm{t/h} \cdot 20\ \mathrm{s} = 111\ \mathrm{kg}$ zwischen 20 s und 40 s. Der Smith-Prädiktor verkürzt nur, was danach kommt. Schneller ginge es nur, wenn man die Störung an der Aufgabe misst, etwa mit einer zweiten Waage unter der Schnecke, und aufschaltet.

??? success "8. Nachdenken"
    a) Die Totzeit lässt sich nicht als endlich viele Zustände schreiben: Ihr Zustand ist der ganze Verlauf des Massenstroms über die letzten 20 s, der Bandinhalt. Eine lineare Analyse mit $A$, $B$, $C$, $D$ kann sie nur nähern (Padé, eine Kette von PT1-Gliedern). fabelica hält den Ausgang des Bandes fest; damit ist der Kreis an dieser Stelle aufgeschnitten, und der Kanal über das Band hat keine Wirkung. Die Phase $-\omega T_t$ gehört von Hand dazu, wie in Aufgabe 5.

    b) Die Totzeit ist $L/v$, und die Waage misst $v$. Ein Modell der Totzeit mit $\hat T_t = L/v$ aus der gemessenen Geschwindigkeit (eine variable Totzeit, in Modelica `VariableDelay`) folgt dem Schlupf; der Prädiktor bleibt dann auch bei langsamerem Band genau.

    c) Ohne Prädiktor muss die Durchtrittsfrequenz so klein bleiben, dass die Totzeit dort wenig Phase kostet ($\omega_c T_t$ deutlich unter 1). Der Regler wird langsam: 109 s statt 28,5 s für den Sollwertsprung, 259 kg statt 135 kg bei der Störung. Dafür verträgt er große Fehler in der Totzeit.
