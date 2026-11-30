# Zweipunktregler: Raumheizung mit Hysterese

**Skript:** Regelungstechnik, *Zweipunktregler* (Funktionsprinzip, Hysterese und Totzone, Beispiel Heizungsregelung) · **Modell:** [H101.mo](../models/H101.mo) · **Dauer:** etwa 45 Minuten

Das Skript heizt einen Raum auf 22 °C mit einem Zweipunktregler: Unter 21,5 °C schaltet er die Heizung ein, über 22,5 °C aus. Hier läuft genau dieser Regler an einem Raum mit Heizkörper. Sie sehen, wie oft er schaltet und wie weit die Raumtemperatur tatsächlich schwankt. Dabei bleibt sie nicht im Band der Hysterese: Der Heizkörper speichert Wärme und gibt sie nach dem Ausschalten noch ab. Und Sie sehen, was passiert, wenn man die Hysterese immer kleiner macht.

## Die Anlage

![Das Modell H101: links der Zweipunktregler tic101 mit dem Sollwert TIC101_SP und der gemessenen Raumtemperatur, sein binärer Ausgang an h101, das die Heizleistung als Wärmestrom heat in den Heizkörper radiator gibt; der Heizkörper überträgt Wärme über transfer an den Raum room, der über die Wand wall an die Außenluft outside verliert; der Temperaturfühler tt101 rechts unter dem Raum, sein Messwert zurück zum Regler](../img/zweipunktregler/01-anlage.png)

- **tic101** ist ein Zweipunktregler (`Modelica.Blocks.Logical.OnOffController`) mit `bandwidth = 1`: Er schaltet ein, wenn die Raumtemperatur unter Sollwert − 0,5 K fällt, und aus, wenn sie über Sollwert + 0,5 K steigt. Dazwischen bleibt er, wie er ist.
- **h101** macht aus dem Schaltsignal die Heizleistung: ein 2000 W, aus 0 W.
- **radiator** ist der Heizkörper mit 20 kJ/K Wärmekapazität. Er gibt seine Wärme über **transfer** (50 W/K) an den Raum ab.
- **room** ist der Raum mit Möbeln und Innenflächen, 500 kJ/K. Über **wall** (50 W/K) verliert er Wärme an die Außenluft **outside**.
- **tt101** misst die Raumtemperatur, ohne eigene Verzögerung.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC101_SP | Sollwert der Raumtemperatur in °C | 22 °C |
| TA101 | Außentemperatur in °C | 0 °C |

Ausgänge: TI101_PV (Raumtemperatur in °C), H101_ON (Heizung ein). Raum und Heizkörper starten bei 22 °C, die Heizung aus. Die Hysterese ist ein Parameter des Reglers: Sie ändern sie in **Design** (Regler anklicken, `bandwidth`).

## Aufgaben

**1. Von Hand.**

- a) Bei welchen Raumtemperaturen schaltet der Regler mit `bandwidth = 1` und Sollwert 22 °C ein und aus?
- b) Bei 0 °C außen: Welche Heizleistung braucht der Raum im Mittel, um 22 °C zu halten? Welchen Anteil der Zeit muss die Heizung (2 kW) also eingeschaltet sein?
- c) Schätzen Sie die Schaltperiode ab. Nehmen Sie dazu an, die Heizleistung käme ohne Verzögerung im Raum an: Der Raum erwärmt sich mit $(P - \dot Q_\text{Verlust})/C$ und kühlt mit $\dot Q_\text{Verlust}/C$ ab, und er durchläuft dabei jeweils die Hysterese. Wie hängt die Periode von der Hysterese ab?

**2. Vier Stunden Heizbetrieb.** Öffnen Sie H101, wählen Sie **Simulate** und klicken Sie **Run**.

- a) Wie lange dauert ein Ein-Aus-Zyklus, wenn sich der Betrieb eingeschwungen hat?
- b) Zwischen welchen Temperaturen schwankt der Raum? Bleibt er zwischen 21,5 und 22,5 °C?
- c) Kreuzen Sie im Baum **Model · Variables** die Temperatur des Heizkörpers an, `radiator.T`. Erklären Sie mit ihr, warum Ihre Schätzung aus Aufgabe 1c nicht stimmt.

**3. Schaltfrequenz und Hysterese.** Ändern Sie in **Design** die `bandwidth` des Reglers auf 0,25, 0,5 und 2 K und simulieren Sie jeweils. Notieren Sie Schaltperiode, tiefste und höchste Raumtemperatur. Tragen Sie die Periode über der Hysterese auf. Ist sie proportional, wie in Aufgabe 1c?

**4. Ohne Hysterese.** Setzen Sie `bandwidth = 0`. Was zeigt die Simulation? Wie oft schaltet der Regler? Was würde ein echter Heizungsschütz dazu sagen?

**5. Die Außentemperatur.** Setzen Sie `bandwidth` zurück auf 1 und `TA101` auf −10 °C, dann auf +10 °C (in **Real time** im Tab **Signals**, oder als Startwert in **Design**). Wie ändern sich Einschaltdauer, Schaltperiode und der Mittelwert der Raumtemperatur?

**6. Zum Nachdenken.**

- a) Warum fällt der Raum unter die Einschaltgrenze und steigt über die Ausschaltgrenze? Welche Rolle spielt die Wärmekapazität des Heizkörpers?
- b) Bei −10 °C außen ist es im Mittel kühler im Raum als bei +10 °C, obwohl der Sollwert gleich ist. An welchen Regler erinnert Sie das?
- c) Ein Schütz soll höchstens zweimal in der Stunde einschalten, um ihn zu schonen. Welche Hysterese wählen Sie, und was kostet das an Komfort?
- d) Wann ist ein Zweipunktregler einem stetigen PI-Regler vorzuziehen, wann nicht?

## Hinweise

- Die Schaltzeitpunkte finden Sie am einfachsten an H101_ON, die Periode zwischen zwei Einschaltvorgängen. Lesen Sie erst nach der ersten Stunde ab: Die ersten Zyklen sind noch nicht eingeschwungen.
- Mit den Cursorn im Plot (Klick: A, ++shift++-Klick: B) lesen Sie Zeitabstände direkt ab.
- `radiator.T` und `room.T` sind in Kelvin. Im Plot können Sie `radiator.T - 273.15` als Ausdruck eingeben.
- Die Heizleistung ist elektrisch: Was in den Heizkörper geht, geht ganz als Wärme in den Raum, nur später.

## Lösung

??? success "1. Von Hand"
    a) Ein bei $22 - 0{,}5 = 21{,}5\,{}^\circ\mathrm{C}$, aus bei $22 + 0{,}5 = 22{,}5\,{}^\circ\mathrm{C}$, wie im Beispiel des Skripts.

    b) Der Raum verliert $\dot Q_\text{Verlust} = 50\ \mathrm{W/K} \cdot (22 - 0)\ \mathrm{K} = 1100\ \mathrm{W}$. Die Heizung muss also $1100/2000 = 55\,\%$ der Zeit laufen.

    c) Ohne Verzögerung durchläuft der Raum die Hysterese $b$ beim Heizen mit $(2000 - 1100)\ \mathrm{W}/500\ \mathrm{kJ/K} = 1{,}8\ \mathrm{mK/s}$ und beim Abkühlen mit $1100\ \mathrm{W}/500\ \mathrm{kJ/K} = 2{,}2\ \mathrm{mK/s}$:

    $$t_\text{Periode} = b\,C\left(\frac{1}{P - \dot Q_\text{Verlust}} + \frac{1}{\dot Q_\text{Verlust}}\right) = b \cdot 1010\ \mathrm{s/K}$$

    Für $b = 1$ K sind das 16,8 Minuten, 3,6 Zyklen je Stunde. Die Periode wäre proportional zur Hysterese.

??? success "2. Vier Stunden Heizbetrieb"
    ![Simulate: die Raumtemperatur TI101_PV schwingt zwischen 21,3 und 22,7 °C, darunter das Schaltsignal H101_ON, etwa alle 40 Minuten ein Zyklus](../img/zweipunktregler/02-zyklen.png)

    a) Eingeschwungen dauert ein Zyklus **40,6 Minuten**, 1,5 je Stunde; die Heizung ist 54,9 % der Zeit an.

    b) Der Raum schwankt zwischen **21,28 und 22,65 °C**, 1,37 K statt 1 K. Er fällt 0,22 K unter die Einschalt- und steigt 0,15 K über die Ausschaltgrenze.

    c) Der Heizkörper braucht nach dem Einschalten Zeit, bis er warm ist: Seine Zeitkonstante ist $20\ \mathrm{kJ/K} / 50\ \mathrm{W/K} = 400\ \mathrm{s}$, und er pendelt zwischen etwa 25 und 60 °C. Solange er kalt ist, kühlt der Raum trotz eingeschalteter Heizung weiter ab. Nach dem Ausschalten ist er heiß und heizt den Raum weiter. Der Raum wird also bei jedem Umschalten erst einige Minuten in die alte Richtung weitergetragen. Die Schätzung aus 1c rechnet ohne diese Speicherung und gibt 16,8 statt 40,6 Minuten.

??? success "3. Schaltfrequenz und Hysterese"
    ![Links die Schaltperiode über der Hysterese: von 15,7 min bei 0,1 K über 40,6 min bei 1 K bis 59,2 min bei 2 K, nicht proportional; rechts tiefste und höchste Raumtemperatur über der Hysterese, beide außerhalb des grauen Bandes der Schaltgrenzen, der Mittelwert knapp unter 22 °C](../figures/zweipunktregler/hysterese.png)

    | Hysterese | Schaltperiode | Zyklen je Stunde | Raum von … bis | Schwankung | Schätzung 1c |
    |---|---|---|---|---|---|
    | 0,1 K | 15,7 min | 3,8 | 21,86 … 22,12 °C | 0,26 K | 1,7 min |
    | 0,25 K | 22,2 min | 2,7 | 21,74 … 22,23 °C | 0,49 K | 4,2 min |
    | 0,5 K | 29,5 min | 2,0 | 21,57 … 22,38 °C | 0,81 K | 8,4 min |
    | 1 K | 40,6 min | 1,5 | 21,28 … 22,65 °C | 1,37 K | 16,8 min |
    | 2 K | 59,2 min | 1,0 | 20,76 … 23,15 °C | 2,39 K | 33,7 min |

    Die Periode wächst mit der Hysterese, aber nicht proportional: Bei kleiner Hysterese bestimmt der Heizkörper den Takt, nicht die Schaltgrenzen. Die Schwankung des Raums ist immer 0,16 bis 0,39 K größer als die Hysterese, bei 0,1 K mehr als doppelt so groß.

    ![Simulate mit bandwidth = 0,25: die Raumtemperatur schwankt enger, zwischen 21,7 und 22,2 °C, die Heizung schaltet häufiger](../img/zweipunktregler/03-hysterese-klein.png)

??? success "4. Ohne Hysterese"
    Mit `bandwidth = 0` schaltet der Regler jedes Mal um, wenn die Raumtemperatur 22 °C kreuzt, und das geschieht alle paar Sekunden: Mit dem Experiment des Modells (Ausgabe alle 5 s) zählt man mehr als 180 Einschaltvorgänge je Stunde, mit 2 s Ausgabeschritt rund 500. Die Raumtemperatur bleibt dabei innerhalb von 0,1 K um 22 °C.

    Der Grund: Zwischen Heizleistung und Raumtemperatur liegen nur zwei Speicher, Heizkörper und Raum, und keine Totzeit. Die Raumtemperatur reagiert auf das Umschalten sofort mit einer Änderung ihrer Steigung; schon eine winzige Überschreitung schaltet zurück. Wie schnell das geht, bestimmt hier nur die Schrittweite der Simulation, nicht die Anlage. Ein echtes Schütz würde nach wenigen Tagen versagen. In Wirklichkeit begrenzen der träge Fühler, Totzeiten und Mindestlaufzeiten die Schaltfrequenz; die Hysterese ist das einfachste Mittel dafür.

??? success "5. Die Außentemperatur"
    | Außentemperatur | Wärmeverlust bei 22 °C | Einschaltdauer | Schaltperiode | Raum von … bis | Mittel |
    |---|---|---|---|---|---|
    | −10 °C | 1600 W | 79,3 % | 58,6 min | 21,01 … 22,53 °C | 21,70 °C |
    | 0 °C | 1100 W | 54,9 % | 40,6 min | 21,28 … 22,65 °C | 21,95 °C |
    | +10 °C | 600 W | 30,5 % | 46,5 min | 21,44 … 22,86 °C | 22,20 °C |

    Die Einschaltdauer folgt der Energiebilanz: 1600/2000 = 80 %, 600/2000 = 30 %. Die Periode ist am kürzesten, wenn die Heizung etwa die Hälfte der Zeit läuft; bei −10 °C dauert das Aufheizen lange, bei +10 °C das Abkühlen.

??? success "6. Zum Nachdenken"
    a) Siehe 2c: Der Heizkörper ist ein Speicher zwischen Schalter und Raum. Beim Einschalten ist er kalt und muss erst warm werden, beim Ausschalten ist er heiß und heizt weiter. Je größer seine Wärmekapazität im Verhältnis zum Wärmeübergang, desto weiter überschwingt der Raum. Eine Fußbodenheizung mit viel Masse überschwingt deshalb stärker als ein Heizlüfter.

    b) Bei −10 °C heizt die Heizung lange und schaltet bei einem kalten Heizkörper ein; der Raum fällt tiefer unter die Einschaltgrenze (21,01 °C) als er über die Ausschaltgrenze steigt. Bei +10 °C ist es umgekehrt. Der Mittelwert weicht also abhängig von der Last vom Sollwert ab: wie die bleibende Regelabweichung eines P-Reglers. Ein Zweipunktregler hat keinen I-Anteil, der sie beseitigen würde.

    c) Höchstens zwei Zyklen je Stunde heißt eine Periode von mindestens 30 Minuten: nach Aufgabe 3 eine Hysterese von gut 0,5 K. Dann schwankt der Raum um 0,8 K. Strenger, eine Stunde Periode, verlangt 2 K Hysterese und 2,4 K Schwankung.

    d) Ein Zweipunktregler genügt, wo das Stellglied ohnehin nur ein und aus kann (Heizstab, Pumpe, Magnetventil) und die Strecke träge genug ist, dass die Schwankung nicht stört: Heizungen, Kühlschränke, Druckbehälter mit Kompressor, Füllstände mit Pumpe. Wo die Regelgröße genau und ruhig auf dem Sollwert stehen soll, oder das Stellglied stetig ist (Regelventil), ist ein PI-Regler besser.
