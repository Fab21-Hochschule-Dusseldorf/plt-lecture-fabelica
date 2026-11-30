# Reglerauslegung: einen PI-Füllstandsregler einstellen

**Skript:** Regelungstechnik, *Stabilitätsreserven im Frequenzbereich*, *PID-Regler* (P-, I-Anteil, Anti-Windup, Bumpless Transfer, VDE 2858) und *Seminar Regelungstechnik in der Prozessleittechnik* (Parametrierung, `pidtune`, Vorsteuerung und Vorfilter) · **Modell:** [L102.mo](../models/L102.mo), Lösung der Erweiterung [L102R.mo](../models/L102R.mo) · **Dauer:** etwa 90 Minuten

Im Seminar baut man eine Füllstandsstrecke in einer Anlagensimulation, regelt sie mit dem PI-Baustein einer Soft-SPS und stellt $K_p$ und $T_i$ von Hand ein. Hier liegen Strecke und Regler in einem fabelica-Diagramm. Sie stellen den Regler zuerst von Hand ein, mit Sollwertsprüngen und Störungen. Dann lesen Sie die Stabilitätsreserven in **Linear analysis** ab, übertragen die Strecke nach MATLAB für `pidtune` und prüfen das Ergebnis in der Anlage. Zuletzt sehen Sie, was Anti-Windup bewirkt, wenn das Ventil anschlägt, und was Vorfilter und Vorsteuerung am Führungsverhalten ändern.

## Die Anlage

![Das Modell L102: links der Zulauf feed über das Zulaufventil v101 in den Behälter tank, unten der Ablauf über das Ablaufventil v102 zum Abfluss sink; rechts die Füllstandsanzeige lt102 mit der Dämpfung lt102_d und dem Ausgang LT102_PV; oben der Regler lic102 mit dem Sollwert LIC102_SP, seine Stellgröße mit dem Analysepunkt L zum Zulaufventil](../img/reglerauslegung/01-anlage.png)

- **feed** liefert Wasser mit 3 bar. Es tritt bei 1,8 m in den Behälter, also über dem Wasser: Der Zulauf hängt nur von der Stellung des Ventils **v101** ab ($K_{vs} = 10\ \mathrm{m^3/h}$, linear), nicht vom Füllstand.
- **tank** ist 2 m hoch und hat 0,5 m² Querschnitt.
- **v102** ($K_{vs} = 10\ \mathrm{m^3/h}$) lässt das Wasser durch die Schwerkraft ab. Seine Stellung V102_Y ist die Störung.
- **lt102** misst den Füllstand, **lt102_d** dämpft den Messwert wie ein Messumformer (PT1, 10 s).
- **lic102** ist ein PI-Regler (`Modelica.Blocks.Continuous.LimPID`) in der Standardform des Skripts, $y = k\,\bigl(e + \frac{1}{T_i}\int e\,\mathrm{d}t\bigr)$ mit $e$ = Sollwert − Messwert, begrenzt auf 0…100 %. Er startet mit $k = 50$ %/m und $T_i = 500$ s.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| LIC102_SP | Sollwert des Füllstands in m | 1 m |
| V102_Y | Stellung des Ablaufventils in %, die Störung | 50 % |

Ausgang: LT102_PV, der gemessene Füllstand in m. Bei 1 m steht das Zulaufventil auf 11,03 %.

Analysepunkte: **L** auf der Stellgröße (dort schneidet fabelica den Regelkreis auf) und **y** auf dem Messwert. Im Tab **Linear analysis** bekommen Sie so den offenen Regelkreis mit seinen Reserven und die Strecke vom Ventil zum Messwert.

## Aufgaben

**1. Von Hand.**

- a) Bei 2 bar Druckabfall lässt ein Ventil $\dot V = K_v\sqrt{\Delta p/\Delta p_0 \cdot \rho_0/\rho}$ durch ($\Delta p_0 = 1$ bar, $\rho_0 = 1000\ \mathrm{kg/m^3}$, $\rho = 995{,}6\ \mathrm{kg/m^3}$). Um wie viel m³/s ändert sich der Zulauf je % Ventilstellung? Wie schnell steigt der Füllstand je %? Das ist die Integrierkonstante $K_I$ der Strecke für schnelle Vorgänge.
- b) Ein reiner P-Regler mit $k = 500$ %/m: Wie weit bleibt der Füllstand unter dem Sollwert, wenn das Ventil im Ruhezustand 11,03 % braucht? Und nach der Störung, wenn es etwa 15,4 % braucht? (Skript: P-Anteil, bleibende Regelabweichung.)
- c) Welche Amplituden- und Phasenreserve verlangt das Skript für einen Regelkreis in der Prozessleittechnik?

**2. Die Ausgangslage.**

1. Öffnen Sie L102, wechseln Sie auf **Real time**, **Pacing** 50×, **Run**.
2. Setzen Sie LIC102_SP auf 1,2 m. Notieren Sie Überschwingen und Ausregelzeit (bis der Füllstand im Band ±4 mm um 1,2 m bleibt).
3. Wenn der Füllstand ruht, setzen Sie V102_Y auf 70 %. Wie tief fällt der Füllstand, wie lange dauert es, bis er wieder bei 1,2 m ist?
4. Öffnen Sie **Linear analysis** und klicken Sie **steady state**. Lesen Sie über dem Bode-Diagramm Phasenreserve, Durchtrittsfrequenz und Ms ab.

**3. Von Hand einstellen.** Wechseln Sie in **Design**, klicken Sie den Regler lic102 an und ändern Sie rechts `k` und `Ti`. Wiederholen Sie für jede Einstellung Aufgabe 2 (Sprung und Störung) und klicken Sie in **Linear analysis** erneut **steady state**: Die Arbeitspunkte legen sich übereinander.

- a) Halten Sie $T_i = 200$ s und erhöhen Sie $k$: 200, 500, 1000, 2000 %/m.
- b) Halten Sie $k = 500$ %/m und ändern Sie $T_i$: 50, 200, 500 s.
- c) Wählen Sie eine Einstellung, mit der die Phasenreserve mindestens 45° beträgt und der Sollwertsprung höchstens 20 % überschwingt. Begründen Sie Ihre Wahl.

**4. Mit `pidtune`.**

1. Linearisieren Sie mit **steady state**, öffnen Sie den Tab **Matrices** und klicken Sie **copy as MATLAB (ss)**.
2. Fügen Sie den Text in MATLAB ein. `sys` hat einen Eingang (die Stellgröße am Punkt L) und zwei Ausgänge: den Messwert `lt102_d.y` und den Reglerausgang. Die Strecke ist der erste Kanal:

    ```matlab
    G = minreal(sys(1, 1));       % Strecke: Ventilstellung in % -> Messwert in m
    C = pidtune(G, 'PI', 0.04)    % Durchtritt bei 0,04 rad/s, Phasenreserve 60° (Vorgabe)
    k = C.Kp, Ti = C.Kp / C.Ki    % Parallelform -> Standardform
    ```

3. Tragen Sie $k$ und $T_i$ in lic102 ein. Zeigt fabelica die Phasenreserve und die Durchtrittsfrequenz, die `pidtune` versprochen hat? Wie verhält sich die Anlage bei Sprung und Störung?

**5. Anti-Windup und Handbetrieb.** Stellen Sie $k = 500$ %/m, $T_i = 200$ s ein.

- a) Setzen Sie den Sollwert von 1,0 auf 0,4 m. Das Zulaufventil schließt ganz, der Behälter läuft über den Ablauf leer. Wie verhält sich der Füllstand bei 0,4 m?
- b) Setzen Sie im Regler `Ni = 1e6` und wiederholen Sie a. Was ist jetzt anders, und warum? (Im LimPID wird die Differenz zwischen begrenzter und unbegrenzter Stellgröße, geteilt durch $k\,N_i$, auf den Integrator zurückgeführt.)
- c) Stellen Sie `Ni` zurück auf 0,9. Klicken Sie im Lauf auf das Ventil v101 und erzwingen Sie im Faceplate mit der Hand dessen Stellung, 20 %, für einige Minuten (Handbetrieb). Lassen Sie die Hand dann los. Was macht das Ventil im Augenblick des Umschaltens? Was müsste ein Regler mit Bumpless Transfer tun?

**6. Erweiterung: Vorfilter und Vorsteuerung.** Das Skript vergleicht im Seminar beide in MATLAB an $G(s) = 1/((s+1)^2(s+5))$. Hier an der Anlage, mit $k = 500$ %/m, $T_i = 200$ s:

- a) Vorfilter: Setzen Sie im Regler `wp = 0`. Dann wirkt der P-Anteil nur auf den Messwert, nicht auf den Sollwert. Zeigen Sie, dass das einem Vorfilter $1/(1 + T_i s)$ vor einem gewöhnlichen PI-Regler entspricht. Wie ändert sich der Sollwertsprung, wie die Störung?
- b) Vorsteuerung: Für schnelle Vorgänge ist die Strecke ein Integrator, $G(s) \approx K_I/s$. Die ideale Vorsteuerung wäre $G^{-1}(s) = s/K_I$, nicht realisierbar. Machen Sie sie mit einem Tiefpass realisierbar, wie im Skript, und bauen Sie sie ein: Sollwert über `Modelica.Blocks.Continuous.TransferFunction` und ein `Modelica.Blocks.Math.Add` zur Stellgröße. Vergleichen Sie mit und ohne Vorfilter $1/(1 + 30\,\mathrm{s}\cdot s)$ vor dem Regler.

**7. Zum Nachdenken.**

- a) fabelica zeigt bei jeder Einstellung aus Aufgabe 3 eine unendliche Amplitudenreserve. Warum? Gilt das für jedes $T_i$?
- b) Über 500 %/m wird der Anstieg nach dem Sollwertsprung kaum noch schneller. Warum nicht?
- c) Der Regler wurde bei 1 m eingestellt. Gilt die Phasenreserve auch bei 0,3 m und bei 1,6 m, obwohl Zeitkonstante und Verstärkung der Strecke sich mit dem Füllstand ändern (Übung [PT1-Glied am Behälter](pt1-behaelter.md))?
- d) Ordnen Sie Parameter und Signale von LimPID denen des `PIDCtrl` nach VDE 2858 Blatt 3 zu (Skript, Bild des Bausteins). Was fehlt LimPID für den Einsatz in einem Leitsystem?
- e) Weder Vorfilter noch Vorsteuerung verbessern das Störverhalten. Was würde helfen, wenn man die Stellung des Ablaufventils messen kann?

## Hinweise

- Die Ausregelzeit lesen Sie am besten im Plot mit den Cursorn ab (Klick: A, ++shift++-Klick: B).
- Jeder Klick auf **steady state** fügt einen Arbeitspunkt hinzu. Häkchen blenden einzelne aus, **×** entfernt sie; fabelica behält die letzten acht.
- **steady state** linearisiert am Ruhezustand des Diagramms, wie es jetzt ist: mit den Reglerparametern im Diagramm und den Eingängen, wie sie in **Signals** stehen.
- `pidtune` gibt die Parallelform $K_p + K_i/s$ aus, LimPID erwartet die Standardform $k\,(1 + 1/(T_i s))$: $k = K_p$, $T_i = K_p/K_i$. Die Einheit von $k$ ist % Ventilstellung je m Füllstand.
- Ohne dritten Parameter wählt `pidtune` die Durchtrittsfrequenz selbst. Mit `pidtuneOptions('PhaseMargin', …)` geben Sie eine andere Phasenreserve vor.

## Lösung

??? success "1. Von Hand"
    a) $\dot V = K_v\sqrt{2 \cdot 1000/995{,}6}\ \mathrm{m^3/h} = 1{,}417\,K_v\ \mathrm{m^3/h}$. Ein Prozent Stellung sind $K_{vs}/100 = 0{,}1\ \mathrm{m^3/h}$ an $K_v$, also

    $$\frac{\partial \dot V}{\partial y} = 0{,}1417\ \frac{\mathrm{m^3/h}}{\%} = 3{,}937 \cdot 10^{-5}\ \frac{\mathrm{m^3/s}}{\%}, \qquad K_I = \frac{1}{A}\,\frac{\partial \dot V}{\partial y} = 7{,}87 \cdot 10^{-5}\ \frac{\mathrm{m}}{\mathrm{s}\,\%}$$

    fabelica hat genau diese Zahl in der Matrix B (Zustand `tank.vessel.V`). Ein Prozent mehr Öffnung hebt den Füllstand um 0,28 m pro Stunde.

    b) Ohne I-Anteil braucht der Regler eine Abweichung, um das Ventil offen zu halten: $e = y/k$. Bei 11,03 % sind das 22 mm, nach der Störung bei 15,4 % 31 mm. In fabelica (Reglertyp P, $k = 500$): 0,978 m und 0,970 m, also 22 mm und 30 mm.

    c) Amplitudenreserve mindestens 6 dB, Phasenreserve mindestens 45°.

??? success "2. Die Ausgangslage"
    ![Füllstand LT102_PV mit der Starteinstellung: nach dem Sollwertsprung auf 1,2 m bei 1 min langsamer Anstieg mit Überschwingen auf 1,23 m, nach der Störung bei 16,7 min ein Einbruch auf 1,16 m, der sich nur langsam erholt](../img/reglerauslegung/02-ausgangslage.png)

    Mit $k = 50$ %/m und $T_i = 500$ s ist der Regler träge. Der Füllstand braucht nach dem Sollwertsprung über 5 Minuten bis 1,18 m, schwingt um 15 % über (1,231 m) und ist erst nach 939 s im Band. Nach der Störung fällt er auf 1,156 m, 44 mm unter den Sollwert, und ist nach 10 Minuten noch nicht zurück.

    **Linear analysis:** Phasenreserve 68,4° bei 0,0043 rad/s, Amplitudenreserve ∞, Ms 1,04. Der Regelkreis ist sehr robust, aber langsam: Die Durchtrittsfrequenz entspricht einer Zeitkonstante von etwa 4 Minuten.

??? success "3. Von Hand einstellen"
    ![Füllstand und Ventilstellung nach dem Sollwertsprung auf 1,2 m (1 min) und der Störung (16,7 min): links bei Ti = 200 s mit k von 200 bis 2000 %/m, rechts bei k = 500 %/m mit Ti von 50 bis 500 s und die Starteinstellung](../figures/reglerauslegung/einstellung.png)

    | $k$ in %/m | $T_i$ in s | Phasenreserve | bei ω in rad/s | Ms | Überschwingen | Ausregelzeit | tiefster Füllstand nach der Störung |
    |---|---|---|---|---|---|---|---|
    | 50 | 500 | 68,4° | 0,0043 | 1,04 | 15,3 % | 939 s | 1,156 m |
    | 200 | 200 | 65,2° | 0,0163 | 1,13 | 16,4 % | 551 s | 1,182 m |
    | 500 | 200 | 62,6° | 0,0372 | 1,26 | 12,9 % | 364 s | 1,191 m |
    | 1000 | 200 | 52,6° | 0,0659 | 1,43 | 19,9 % | 209 s | 1,195 m |
    | 2000 | 200 | 40,5° | 0,107 | 1,72 | 25,9 % | 134 s | 1,196 m |
    | 500 | 50 | 42,3° | 0,0406 | 1,49 | 38,4 % | 216 s | 1,192 m |
    | 500 | 500 | 67,3° | 0,0370 | 1,23 | 6,1 % | 386 s | 1,192 m |

    - Ein größeres $k$ macht den Kreis schneller und drückt die Störung kleiner, kostet aber ab etwa 500 %/m Phasenreserve: Die Dämpfung des Messumformers (10 s) wird bei hohen Durchtrittsfrequenzen sichtbar.
    - Ein kleineres $T_i$ zieht die Abweichung schneller weg, kostet aber viel Phasenreserve: Bei $T_i = 50$ s schwingt der Füllstand 38 % über. Ein großes $T_i$ dämpft, lässt aber eine Störung lange stehen.
    - Eine gute Wahl ist $k = 500$ %/m, $T_i = 200$ s: 62,6° Phasenreserve, 13 % Überschwingen, Ausregelzeit 6 Minuten, und die Störung lenkt den Füllstand nur um 9 mm aus.

    ![Linear analysis: der offene Regelkreis für die Starteinstellung und für k = 500 %/m, Ti = 200 s im Bode-Diagramm übereinander; die zweite Kurve kreuzt 0 dB knapp neunmal höher](../img/reglerauslegung/03-bode.png)

??? success "4. Mit pidtune"
    `minreal` wirft zwei Zustände hinaus, die im Messwert nicht zu sehen sind: die Wassertemperatur und den Integrator des Reglers. Übrig bleibt die Strecke

    $$G(s) = \frac{K}{(1 + \tau s)(1 + T_m s)}, \qquad K = 0{,}181\ \mathrm{m}/\%,\ \tau = 2302\ \mathrm{s},\ T_m = 10\ \mathrm{s}$$

    `pidtune(G, 'PI', 0.04)` sucht den PI-Regler, dessen offener Kreis bei $\omega_c = 0{,}04$ rad/s durch 0 dB geht und dort 60° Phasenreserve hat. Diese zwei Bedingungen legen $k$ und $T_i$ fest. Von Hand: Bei 0,04 rad/s ist $|G| = 1{,}828 \cdot 10^{-3}$ m/% und $\angle G = -111{,}2°$. Der Regler muss also $\angle C = -120° + 111{,}2° = -8{,}8°$ beitragen:

    $$T_i = \frac{1}{\omega_c \tan 8{,}8°} = 161\ \mathrm{s}, \qquad k = \frac{1}{|G|\sqrt{1 + 1/(\omega_c T_i)^2}} = 541\ \frac{\%}{\mathrm{m}}$$

    Vergleichen Sie diese Werte mit dem, was `pidtune` bei Ihnen ausgibt.

    Mit $k = 540$ %/m und $T_i = 160$ s zeigt fabelica eine **Phasenreserve von 59,9° bei 0,0400 rad/s** und Ms 1,28: Die Linearisierung in fabelica und der Entwurf in MATLAB passen zusammen. In der Anlage schwingt der Sollwertsprung 16 % über, die Ausregelzeit ist 313 s, die Störung lenkt um 8 mm aus. Das ist fast die Einstellung von Hand aus Aufgabe 3.

    ![Linear analysis, Tab Matrices: A, B, C und D der Linearisierung mit den Namen der Zustände, Ein- und Ausgänge, darüber die Knöpfe copy as MATLAB, Python und Modelica](../img/reglerauslegung/04-matrizen.png)

??? success "5. Anti-Windup und Handbetrieb"
    ![Füllstand und Zulaufventil nach dem Sollwertsprung von 1,0 auf 0,4 m: mit Anti-Windup hält der Füllstand bei 0,4 m an, ohne Anti-Windup fällt er bis 0,06 m, weil das Ventil eine Viertelstunde zu lange geschlossen bleibt](../figures/reglerauslegung/antiwindup.png)

    a) Der Sollwert springt bei $t = 60$ s. Mit Anti-Windup ($N_i = 0{,}9$) läuft der Füllstand mit geschlossenem Ventil hinunter und erreicht 0,4 m bei $t = 911$ s. Im selben Augenblick öffnet das Ventil wieder. Der Füllstand unterschreitet 0,4 m nur um 3 mm.

    b) Ohne Anti-Windup integriert der Regler während der ganzen Zeit die Abweichung von bis zu −0,6 m auf. Seine unbegrenzte Stellgröße fällt auf −621 %. Bei 0,4 m ist die Abweichung null, der Integrator steht aber tief im Negativen, und das Ventil bleibt zu. Erst wenn der Füllstand lange genug unter dem Sollwert war, um den Integrator wieder abzubauen, öffnet es, bei $t = 1796$ s, 15 Minuten zu spät. Bis dahin ist der Behälter fast leer, 0,06 m. Ausgeregelt ist er erst bei $t = 2476$ s.

    c) Beim Erzwingen sieht das Ventil 20 %, der Regler rechnet aber weiter. Da der Füllstand steigt (bis 1,20 m), fährt er seine Stellgröße auf 0 % und bleibt dort (sein Anti-Windup hält ihn an der Grenze). Beim Loslassen springt das Ventil von 20 % auf 0 %: ein Stoß in der Stellgröße. Danach fällt der Füllstand und schwingt auf 0,988 m unter. Ein Regler mit Bumpless Transfer führt im Handbetrieb seinen Integrator so nach, dass seine Stellgröße gleich der Handstellgröße ist; beim Umschalten macht sie dann keinen Sprung.

??? success "6. Erweiterung: Vorfilter und Vorsteuerung"
    a) Mit Sollwertgewicht $w_p$ ist die Stellgröße $y = k\,(w_p\,w - x) + \frac{k}{T_i s}(w - x)$. Für die Führung wirkt also

    $$k\,\frac{1 + w_p T_i s}{T_i s}\,w \;\overset{w_p = 0}{=}\; k\,\frac{1 + T_i s}{T_i s} \cdot \frac{1}{1 + T_i s}\,w$$

    ein gewöhnlicher PI-Regler hinter einem Vorfilter $1/(1 + T_i s)$. Das Filter kürzt die Nullstelle des PI-Reglers, die das Überschwingen verursacht. Gerechnet mit beiden Varianten, `wp = 0` und einem PT1-Block mit 200 s vor dem Regler, kommt dasselbe heraus: kein Überschwingen, aber 420 s bis 90 % und 700 s Ausregelzeit, doppelt so lang wie ohne Filter. Die Störung ist dieselbe (1,190 m), denn das Vorfilter liegt außerhalb des Regelkreises.

    b) Die Vorsteuerung mit Tiefpass ist

    $$G_{VS}(s) = \frac{s}{K_I\,(1 + T_f s)} = \frac{12\,700\ \%\,\mathrm{s/m} \cdot s}{1 + 30\,\mathrm{s}\cdot s}$$

    ![Das Modell L102R: der Sollwert LIC102_SP über das Vorfilter vf102 an den Regler lic102 und über die Vorsteuerung vs102 an den Summierer add102, der die Stellgrößen von Regler und Vorsteuerung addiert und zum Zulaufventil gibt](../img/reglerauslegung/05-vorsteuerung.png)

    Ein Sollwertsprung $\Delta w$ gibt einen Impuls auf das Ventil: Spitze $\Delta w/(K_I T_f) = 85$ % bei 0,2 m, abklingend mit 30 s. Das ist genau der Zulauf, der den Füllstand wie $\Delta w\,(1 - e^{-t/T_f})$ steigen lässt. Die Lösung [L102R.mo](../models/L102R.mo) enthält sie (`vs102`, `add102`) zusammen mit dem Vorfilter `vf102`, $1/(1 + 30\,\mathrm{s}\cdot s)$.

    ![Füllstand und Zulaufventil nach dem Sollwertsprung für vier Strukturen: PI allein schwingt 13 % über, mit Vorfilter Ti kommt er ohne Überschwingen, aber langsam, Vorsteuerung allein schwingt 31 % über, Vorfilter und Vorsteuerung zusammen erreichen 1,2 m in einer Minute ohne Überschwingen; nach der Störung bei 16,7 min sind alle vier gleich](../figures/reglerauslegung/vorsteuerung.png)

    | Struktur | Überschwingen | bis 90 % | Ausregelzeit | Ventil höchstens | nach der Störung |
    |---|---|---|---|---|---|
    | PI allein | 12,9 % | 31 s | 364 s | 100 % | 1,191 m |
    | Vorfilter $T = T_i$ (`wp = 0`) | 0 % | 420 s | 700 s | 23 % | 1,190 m |
    | Vorsteuerung allein | 30,9 % | 26 s | 166 s | 100 % (gefordert 185 %) | 1,191 m |
    | Vorfilter 30 s und Vorsteuerung (L102R) | 0 % | 41 s | 56 s | 96 % | 1,191 m |

    Die Vorsteuerung allein macht es schlechter: Der Regler sieht den ungefilterten Sprung und gibt zusätzlich zur Vorsteuerung Gas, das Ventil schlägt an. Erst mit dem passenden Vorfilter sieht der Regler einen Sollwert, dem der Füllstand dank der Vorsteuerung schon folgt; er muss nur noch Modellfehler ausgleichen. Das ist die Struktur des Skripts: Das Vorfilter gibt den gewünschten Verlauf vor, die Vorsteuerung (die Umkehrung der Strecke) erzeugt ihn, der Regler korrigiert. Die Ausregelzeit sinkt von 364 s auf 56 s.

??? success "7. Zum Nachdenken"
    a) Die Phase des offenen Kreises ist $-90° + \arctan(\omega T_i) - \arctan(\omega\tau) - \arctan(\omega T_m)$. Oberhalb von $1/\tau$ ist der dritte Term fast −90°, die Phase also $-180° + \arctan(\omega T_i) - \arctan(\omega T_m)$. Solange $T_i > T_m = 10$ s, bleibt sie über −180°, und keine Verstärkung macht den Kreis instabil. Mit $T_i = 10$ s läuft sie asymptotisch auf −180° zu (fabelica, $k = 500$: Phasenreserve 0,4°, Ms 26), mit $T_i = 5$ s schneidet sie −180°, und der Kreis ist instabil (Phasenreserve −16,7°).

    b) Bei $k = 500$ %/m verlangt der Sprung um 0,2 m schon 100 % Stellgröße. Mehr als ganz offen geht nicht: Der Anstieg ist durch das Ventil begrenzt, nicht durch den Regler. Größeres $k$ macht nur das Ende schneller und das Überschwingen größer.

    c) Ja. Bei 0,3 m, 1,0 m und 1,6 m Sollwert zeigt fabelica mit $k = 540$ %/m, $T_i = 160$ s 60,5°, 59,9° und 59,8° Phasenreserve, immer bei 0,040 rad/s. Zeitkonstante (1260 s, 2302 s, 2912 s) und Verstärkung (0,099, 0,181, 0,229 m/%) der Strecke ändern sich stark, ihr Verhältnis $K/\tau = K_I = 7{,}87 \cdot 10^{-5}$ m/(s %) nicht. Der Durchtritt liegt weit über $1/\tau$, wo die Strecke ein Integrator ist.

    d) $k$ ↔ `P` ($K_p$), $T_i$ ↔ `Ti`, $T_d$ ↔ `Td`, `yMax`/`yMin` ↔ `MVMax`/`MVMin`, `u_s` ↔ `SP`, `u_m` ↔ `PV`, `y` ↔ `MV`. LimPID fehlen die Betriebsarten: Hand- und Automatikbetrieb mit Handstellwert `MVMan` und stoßfreiem Umschalten (Aufgabe 5c), interner und externer Sollwert (`SPInt`, `SPMan`) mit eigenen Grenzen, die Skalierung von Mess- und Stellbereich und die Zustände, die ein Leitsystem über MTP bedient.

    e) Eine Störgrößenaufschaltung: Die gemessene Stellung des Ablaufventils, mit einem passenden Faktor auf die Stellgröße addiert, öffnet das Zulaufventil, bevor der Füllstand fällt. Im Ruhezustand bei 1 m braucht der Zulauf 11,03 % bei 50 % Ablauf, also etwa 0,22 % je % Ablaufventil.
