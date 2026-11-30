# Sensordynamik: ein träger Temperaturfühler im Regelkreis

**Skript:** Instrumentierung, *Übertragungsverhalten* ($t_{50}$, $t_{90}$, PT2-Identifikation, Beispiel eines trägen Fühlers) · **Modell:** [T102.mo](../models/T102.mo) · **Dauer:** etwa 60 Minuten

Ein Temperaturfühler im Schutzrohr misst nicht die Temperatur von jetzt, sondern die von vor einer Weile. Das Skript beschreibt ihn als PT2 und bestimmt die beiden Zeitkonstanten aus $t_{50}$ und $t_{90}$. Als Beispiel nennt es einen Fühler mit $T_1 = 50$ s und $T_2 = 7$ s an einem schnellen Prozess: Der Regler muss auf die Trägheit des Fühlers abgestimmt sein, sonst schwingt der Kreis über. Hier steckt genau dieser Fühler in der Temperaturregelung eines Durchlauferhitzers. Sie sehen, was der Fühler anzeigt und was das Wasser wirklich tut, wie viel Phasenreserve der Fühler kostet, und Sie identifizieren ihn aus einem Sprungversuch.

## Die Anlage

![Das Modell T102: Kaltwasser supply durch den Durchlauferhitzer e102, die Messstelle tm102 und das Handventil hv102 zum Abfluss drain; über der Messstelle der Anzeiger ti102 mit dem Ausgang T102_TRUE und dahinter die zwei Verzögerungen des Fühlers tt102a und tt102b mit dem Ausgang TI102_PV; oben der Regler tic102, der den Messwert des Fühlers bekommt und die Heizleistung des Erhitzers stellt](../img/sensordynamik/01-anlage.png)

- **supply** liefert Wasser mit 20 °C und 3 bar. Das Handventil **hv102** ($K_{vs} = 2{,}5\ \mathrm{m^3/h}$, 50 % offen) stellt den Durchfluss ein, 0,49 kg/s.
- **e102** ist ein elektrischer Durchlauferhitzer mit 10 l Inhalt, bis 100 kW.
- **tm102** und **ti102** messen die Temperatur am Austritt ohne Verzögerung: die wahre Temperatur T102_TRUE.
- **tt102a** und **tt102b** sind der Fühler: zwei PT1 mit $T_1 = 50$ s (Schutzrohr) und $T_2 = 7$ s (Messelement). Ihr Ausgang TI102_PV ist, was das Leitsystem sieht.
- **tic102** ist ein PI-Regler (`LimPID`, $k = 5$ kW/K, $T_i = 20$ s, 0…100 kW). Er ist so eingestellt, als gäbe es den Fühler nicht: $T_i$ gleich der Zeitkonstante des Erhitzers.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC102_SP | Sollwert der Austrittstemperatur in °C | 40 °C |
| HV102_Y | Stellung des Handventils in %: der Durchfluss | 50 % |

Ausgänge: TI102_PV (Messwert des Fühlers), T102_TRUE (wahre Temperatur), beide in °C. Analysepunkte: **L** auf der Heizleistung, **y** auf dem Messwert des Fühlers und auf der wahren Temperatur.

## Aufgaben

**1. Von Hand.**

- a) Die Sprungantwort zweier PT1 ist $y(t) = 1 - \frac{T_1 e^{-t/T_1} - T_2 e^{-t/T_2}}{T_1 - T_2}$. Bestimmen Sie $t_{50}$ und $t_{90}$ für $T_1 = 50$ s, $T_2 = 7$ s (numerisch, etwa durch Probieren). Wie groß ist $t_{90}/t_{50}$? Vergleichen Sie mit einem PT1 (3,32) und mit zwei gleichen PT1.
- b) Ohne Fühler hat der Regelkreis seinen Durchtritt bei 0,12 rad/s. Welche Phase hat der Fühler bei dieser Frequenz? Was folgt daraus für die Phasenreserve, wenn man ihn in den Kreis setzt?
- c) Das MATLAB-Skript im Skript sucht $T_1$ und $T_2$ für $t_{50} = 41$ s und $t_{90} = 95$ s. Rechnen Sie es nach (MATLAB oder Python). Was für ein Fühler ist das?

**2. Der Fühler im Kreis.** Öffnen Sie T102, wechseln Sie auf **Real time**, **Pacing** 5×, **Run**. Setzen Sie TIC102_SP auf 45 °C. Beobachten Sie TI102_PV und T102_TRUE eine Weile. Zwischen welchen Werten schwankt der Messwert, zwischen welchen die wahre Temperatur?

**3. Was der Fühler kostet.**

1. Öffnen Sie **Linear analysis** und klicken Sie **steady state**. Lesen Sie Amplitudenreserve, Phasenreserve und Ms ab.
2. Wechseln Sie in **Design**. Löschen Sie die Verbindung von tt102b zum Regler und verbinden Sie stattdessen den Ausgang von ti102 mit dem Messeingang `u_m` des Reglers: Er misst jetzt die wahre Temperatur. Klicken Sie wieder **steady state** und vergleichen Sie.
3. Wiederholen Sie Aufgabe 2 mit dieser Schaltung. Was zeigt jetzt der Fühler, der ja noch mitläuft?

Stellen Sie danach die ursprüngliche Verbindung wieder her (oder öffnen Sie T102 neu).

**4. Nachstellen.** Stellen Sie den Regler mit Fühler so ein, dass die Phasenreserve 60° beträgt. Ein guter Anfang ist $T_i = T_1 = 50$ s; dann suchen Sie $k$. Wiederholen Sie den Sollwertsprung auf 45 °C. Wie weit schwingen Messwert und wahre Temperatur über?

**5. Weniger Durchfluss.** Schließen Sie bei 45 °C das Handventil auf 40 %, einmal mit dem ursprünglichen Regler ($k = 5$ kW/K, $T_i = 20$ s), einmal mit Ihrem aus Aufgabe 4. Was passiert? Linearisieren Sie mit **steady state** bei 40 % und erklären Sie es.

**6. Den Fühler identifizieren.** Im Labor taucht man einen Fühler in ein Bad anderer Temperatur und misst seine Sprungantwort. Hier erzwingen Sie den Sprung:

1. Starten Sie einen Lauf in **Real time** (**Pacing** 5×) und warten Sie, bis alles ruht (40 °C).
2. Klicken Sie auf den Anzeiger ti102. Klicken Sie in seinem Faceplate auf die Hand neben `PV` und tragen Sie 50 ein: Der Fühler sieht ab jetzt 50 °C.
3. Lesen Sie im Plot ab, wann TI102_PV 45 °C ($t_{50}$) und 49 °C ($t_{90}$) erreicht, gerechnet ab dem Sprung.
4. Bestimmen Sie daraus $T_1$ und $T_2$ mit dem MATLAB-Skript des Skripts.

**7. Zum Nachdenken.**

- a) Nach Aufgabe 4 zeigt das Leitsystem ein Überschwingen von 0,4 K. Das Wasser schwingt um 1,7 K über. Was bedeutet das für einen Prozess, bei dem 46 °C nicht überschritten werden dürfen?
- b) Das Skript erwähnt, man könne den Fühler mit einem inversen Filter kompensieren, warnt aber davor. Warum?
- c) Ein Fühler mit dünnerem Schutzrohr hätte $T_1 = 10$ s. Was würde das dem Regelkreis bringen?
- d) Warum ist die Identifikation aus $t_{50}$ und $t_{90}$ empfindlich? Rechnen Sie mit auf ganze Sekunden gerundeten Zeiten.

## Hinweise

- Ein Regelkreis, der nur mit 5° Phasenreserve schwingt, klingt sehr langsam ab. Lassen Sie den Lauf lange genug laufen, oder stellen Sie **Pacing** höher.
- Erzwungene Werte werden orange angezeigt. Ein Klick auf die Hand gibt sie wieder frei; ein neuer Lauf beginnt ohne.
- Die Zeiten liest man im Plot mit den Cursorn ab: Klick setzt A, ++shift++-Klick setzt B.
- `LimPID` stellt in kW, die Verstärkung $k$ ist also in kW je K Regelabweichung.

## Lösung

??? success "1. Von Hand"
    a) $y(t_{50}) = 0{,}5$ und $y(t_{90}) = 0{,}9$ numerisch gelöst: **$t_{50} = 42{,}2$ s, $t_{90} = 122{,}7$ s**, $t_{90}/t_{50} = 2{,}91$. Ein PT1 hat 3,32, zwei gleiche PT1 2,32. Das Verhältnis liegt dazwischen: Der Fühler ist ein PT2 mit verschiedenen Zeitkonstanten. Der größere Teil seiner Trägheit steckt in $T_1$.

    b) Der Fühler dreht bei $\omega = 0{,}12$ rad/s die Phase um

    $$-\arctan(0{,}12 \cdot 50) - \arctan(0{,}12 \cdot 7) = -80{,}5° - 40{,}0° = -120{,}5°$$

    und dämpft den Betrag auf $1/(\sqrt{1 + 36}\,\sqrt{1 + 0{,}71}) = 0{,}13$. Ohne Fühler hat der Kreis fast 90° Phasenreserve; der Fühler nimmt mehr weg. Der Durchtritt rückt deshalb zu tieferen Frequenzen, wo der Fühler weniger dreht, aber der Kreis wird viel schwächer gedämpft.

    c) Die Gittersuche gibt $T_1 = 24{,}6$ s und $T_2 = 24{,}2$ s, fast gleich: $t_{90}/t_{50} = 95/41 = 2{,}32$, genau das Verhältnis zweier gleicher PT1. Der Fühler aus dem Datenblatt besteht aus zwei etwa gleich schnellen Verzögerungen von je 24 s. Die Gittersuche schließt $T_1 = T_2$ aus (dort wird die Formel 0/0) und landet deshalb knapp daneben.

??? success "2. Der Fühler im Kreis"
    ![Nach dem Sollwertsprung auf 45 °C: die wahre Temperatur schwingt mit großer Amplitude, zwischen 35 und 57 °C, der Messwert des Fühlers viel ruhiger, zwischen 40 und 49 °C, um eine Viertelperiode verspätet](../img/sensordynamik/02-schwingung.png)

    Der Kreis schwingt mit einer Periode von gut 2 Minuten und klingt nur langsam ab. In den ersten 10 Minuten schwankt der Messwert zwischen 40,0 und 49,2 °C, die wahre Temperatur zwischen **34,8 und 56,6 °C**. Wer nur den Messwert sieht, unterschätzt die Schwankung um mehr als die Hälfte: Der Fühler glättet und verzögert.

??? success "3. Was der Fühler kostet"
    | Messung im Kreis | Amplitudenreserve | Phasenreserve | bei ω | Ms |
    |---|---|---|---|---|
    | wahre Temperatur (ohne Fühler) | ∞ | 89,7° | 0,120 rad/s | 1,00 |
    | Fühler, $T_1 = 50$ s, $T_2 = 7$ s | 2,4 dB | 5,2° | 0,046 rad/s | 11,8 |

    Ohne Fühler kürzt $T_i = 20$ s die Zeitkonstante des Erhitzers (20,3 s), der Kreis ist ein reiner Integrator mit 90° Phasenreserve. Der Fühler kostet 84,5° Phasenreserve und bringt den Kreis an den Rand der Instabilität: Die Amplitudenreserve ist nur 2,4 dB, das Skript verlangt mindestens 6 dB.

    ![Drei Regelkreise nach dem Sollwertsprung und der Störung bei 600 s, je wahre Temperatur und Messwert; oben ohne Fühler im Kreis, die wahre Temperatur erreicht 45 °C in einer halben Minute; Mitte mit Fühler und demselben Regler, starke Schwingungen, nach der Störung anwachsend; unten mit Fühler und nachgestelltem Regler, ruhig mit kleinem Überschwingen](../figures/sensordynamik/regelkreis.png)

    Ohne Fühler im Kreis steht die wahre Temperatur nach **31 s** bei 45 °C (±0,1 K), ohne Überschwingen. Der Fühler läuft mit und zeigt 45 °C erst nach 211 s: Er ist nur noch Anzeige, und seine Trägheit stört niemanden.

??? success "4. Nachstellen"
    Mit $T_i = 50$ s und $k = 2{,}2$ kW/K zeigt fabelica **60,3° Phasenreserve bei 0,0197 rad/s**, 19,0 dB Amplitudenreserve, Ms 1,42. Der Durchtritt liegt damit sechsmal tiefer als ohne Fühler: Der Kreis muss langsamer sein als der Fühler.

    ![Linear analysis: der offene Regelkreis mit Fühler im Bode-Diagramm, mit dem ursprünglichen Regler (Phasenreserve 5,2°) und dem nachgestellten (60,3°)](../img/sensordynamik/03-bode.png)

    Beim Sprung auf 45 °C schwingt der Messwert auf **45,38 °C** über (0,38 K, 8 %), die wahre Temperatur auf **46,71 °C** (1,71 K, 34 %). Ausgeregelt (±0,1 K) ist der Messwert nach 197 s, die wahre Temperatur nach 220 s.

    Mit $k = 1$ kW/K und $T_i = 50$ s (Phasenreserve 75,2°) schwingt auch die wahre Temperatur nicht mehr über, ausgeregelt nach 190 s.

??? success "5. Weniger Durchfluss"
    Mit dem ursprünglichen Regler wächst die Schwingung nach dem Schließen auf 40 % an: Der Kreis ist instabil (im Bild oben, Mitte, ab 600 s). Bei weniger Durchfluss ist der Erhitzer träger und verstärkt stärker:

    | Handventil | Verstärkung $K$ | Zeitkonstante | ursprünglicher Regler | nachgestellter Regler |
    |---|---|---|---|---|
    | 50 % | 0,488 K/kW | 20,3 s | 5,2°, 2,4 dB | 60,3°, 19,0 dB |
    | 40 % | 0,610 K/kW | 25,4 s | **−3,1°, −1,5 dB** | 50,7°, 16,6 dB |

    $K = 1/(\dot m\,c_p)$ wächst, wenn der Massenstrom sinkt; die Kreisverstärkung steigt um 25 %, und 2,4 dB Reserve waren zu wenig. Der nachgestellte Regler verliert ebenfalls Reserve, bleibt aber gut gedämpft; die wahre Temperatur steigt nach der Störung kurz auf 49,1 °C, der Messwert auf 47,5 °C.

??? success "6. Den Fühler identifizieren"
    ![Die Sprungantwort des Fühlers aus fabelica, von 40 auf 50 °C; t50 = 42,2 s und t90 = 122,7 s eingezeichnet; das identifizierte PT2 liegt genau darauf, ein PT1 mit demselben t50 steigt anfangs schneller und später langsamer](../figures/sensordynamik/sprungtest.png)

    Der Messwert erreicht 45 °C nach **42,2 s** und 49 °C nach **122,7 s**, wie in Aufgabe 1a gerechnet. Die Gittersuche des Skripts findet daraus **$T_1 = 50{,}0$ s, $T_2 = 7{,}0$ s**, den Fühler des Modells. Das PT1 mit demselben $t_{50}$ (gepunktet) passt nicht: Es steigt ohne die S-Form des PT2 sofort an und erreicht 90 % erst später.

    ![Der Sprungversuch in Simulate: der Eingang des Fühlers springt bei 30 s auf 50 °C, der Messwert TI102_PV steigt S-förmig von 40 auf 50 °C; die wahre Temperatur fällt auf 20 °C, weil der Regler die Heizung abschaltet](../img/sensordynamik/04-sprungtest.png)

    Der Regler sieht dabei einen Messwert über dem Sollwert und schaltet die Heizung ab; das Wasser kühlt auf seine Zulauftemperatur von 20 °C ab. Für den Fühler spielt das keine Rolle, er sieht nur den erzwungenen Sprung. Im Labor wäre das Bad vom Prozess ohnehin getrennt.

??? success "7. Zum Nachdenken"
    a) Beim Sollwertsprung zeigt das Leitsystem höchstens 45,4 °C, das Wasser hat 46,7 °C. Eine Grenze von 46 °C wird überschritten, ohne dass ein Alarm am Messwert anspricht. Für Grenzwerte braucht man einen schnellen Fühler oder einen Regler, der auch die wahre Temperatur nicht überschwingen lässt (hier etwa $k = 1$ kW/K).

    b) Die Umkehrung des Fühlers ist $(1 + 50s)(1 + 7s)$: ein zweifacher Differenzierer. Er verstärkt hohe Frequenzen ohne Grenze, bei 1 rad/s um den Faktor 350. Messrauschen und Störungen würden auf den Regler durchschlagen. Man kann ihn nur mit einem Tiefpass zusammen bauen, und der gibt einen Teil der Verzögerung zurück.

    c) Mit $T_1 = 10$ s dreht der Fühler bei 0,05 rad/s nur noch 26,6° + 19,3° statt 68,2° + 19,3°. Derselbe Entwurf auf 60° Phasenreserve erlaubt dann einen Durchtritt bei 0,05 rad/s statt 0,02 rad/s: fabelica zeigt mit $k = 3{,}0$ kW/K, $T_i = 36{,}5$ s 60,5° bei 0,049 rad/s. Die wahre Temperatur schwingt beim Sprung nur noch 0,9 K über statt 1,7 K und ist nach 101 s statt 220 s ausgeregelt; die Störung hebt sie um 2,9 K statt 4,1 K. Die Trägheit des Fühlers ist hier die eigentliche Grenze für die Regelgüte, nicht die Anlage.

    d) Die PT2-Kurve ist um $t_{50}$ und $t_{90}$ herum flach, kleine Fehler in den Zeiten verschieben $T_1$ und $T_2$ deutlich. Mit 42 s und 123 s statt 42,2 s und 122,7 s liefert die Gittersuche $T_1 = 50{,}2$ s und $T_2 = 6{,}75$ s: $T_2$ ändert sich um 3,5 %, weil eine Sekunde an $t_{50}$ viel von der kleinen Zeitkonstante ausmacht. Messrauschen und eine nicht ganz sprungförmige Anregung (ein Bad kühlt beim Eintauchen ab) machen es noch schwerer.
