# Heißdampf-Anlage: Kessel und Überhitzer

**Skript:** Thermodynamik, *Phasenwechsel*: Wasserdampftafel, log-p-h-Diagramm und die Aufgaben zur Heißdampf-Anlage · **Modell:** [HD100.mo](../models/HD100.mo) (Betrieb), [HD100A.mo](../models/HD100A.mo) (Anfahren und Verriegelungen) · **Dauer:** etwa 60 Minuten, mit HD100A 120 Minuten

Eine verfahrenstechnische Anlage braucht Heißdampf mit 20 bar und 304 °C. Frischwasser mit 7 °C wird in einen elektrisch beheizten Kessel gepumpt und dort verdampft, ein elektrischer Überhitzer bringt den Sattdampf auf 304 °C. Im Skript bestimmen Sie den Betriebspunkt mit der Dampftafel, entwerfen die MSR-Stellen und rechnen die Heizleistungen. In fabelica läuft dieselbe Anlage mit ihren drei Regelkreisen. Sie prüfen die Leistungsbilanz und sehen, was die stationäre Rechnung nicht zeigt: wie der Kessel einen Lastsprung aus seinem Energievorrat überbrückt. Das zweite Modell, HD100A, setzt Ihre Antworten zu den Fehlerfällen und zum Anfahren um: Eine Schrittkette fährt die Anlage von kalt an, und vier Verriegelungen greifen ein, wenn Sie einen Fehler herbeiführen.

## Die Anlage

![Das Modell HD100: links der offene Frischwasserbehälter FB1, die Pumpe P1 und die Rückschlagklappe RV101 vor dem Kessel B1 mit Heizstab EH101 darunter; rechts von B1 die Messungen LI102, TI105 und PI101; oben der Überhitzer UE, die Messstelle mit TI106, PI107 und FI108 und das Verbraucherventil HV109 zu den Prozessen; die Regler LIC102 über der Pumpe, PIC101 unter dem Kessel und TIC106 über dem Überhitzer](../img/heissdampf/01-anlage.png)

- **FB1** ist der oben offene Frischwasserbehälter: 2 m³, zu Beginn zu 80 % mit Wasser von 7 °C gefüllt. LI103 zeigt seinen Füllstand.
- **P1** ist die Speisepumpe (25 bar Druckerhöhung bei 0,5 kg/s, 30 bar ohne Förderung). Ihre Drehzahl stellt der Füllstandsregler **LIC102**. Die Rückschlagklappe **RV101** verhindert, dass B1 rückwärts in FB1 entleert.
- **B1** ist der Dampfkessel, 1 m³. Wasser und Dampf sind darin im Gleichgewicht (`Fabelica.Process.Vessels.SteamDrum`): Der Druck legt die Temperatur fest, die Siedetemperatur. Unten speist das Wasser ein, oben verlässt Sattdampf den Kessel. Der Heizstab **EH101** gibt die Leistung, die der Druckregler **PIC101** vorgibt (0 bis 1200 kW).
- **UE** ist der elektrische Überhitzer (0,1 m³). Seine Leistung stellt der Temperaturregler **TIC106** (0 bis 150 kW).
- **HV109** steht für alle Dampfverbraucher: Seine Stellung ist die Dampfabnahme. Dahinter liegen die Prozesse bei 5 bar.
- Das Medium ist Wasser und Dampf nach IF97 (`Modelica.Media.Water.StandardWater`).

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| HV109_Y | Stellung des Verbraucherventils in % | 20 % |
| PIC101_SP | Solldruck in B1 in bar | 20 bar |
| LIC102_SP | Sollfüllstand in B1 in % | 50 % |
| TIC106_SP | Solltemperatur des Heißdampfs in °C | 304 °C |

Ausgänge:

- PI101_PV, LI102_PV, TI105_PV: Druck (bar), Füllstand (%) und Temperatur (°C) in B1;
- TI106_PV, PI107_PV, FI108_PV: Temperatur (°C), Druck (bar) und Massenstrom (kg/h) des Heißdampfs;
- PIC101_Y, TIC106_Y: die Heizleistungen von B1 und UE in kW, die Stellgrößen der Regler;
- LI103_PV: Füllstand von FB1 in %.

### HD100A: Anfahrkette und Verriegelungen

![Das Modell HD100A: oben links der Frischwasserzulauf mit HV100 über FB1, darunter P1 mit der Mindestmengenleitung zurück nach FB1; in der Mitte der Kessel B1 mit Heizstab und Druckregler; oben der Überhitzer mit seinem Regler, dahinter das Abnahmeventil XV107 und das Verbraucherventil HV109; ganz unten die Schrittkette S0 bis S5; gestrichelte violette Linien führen von den Messungen zur Kette und von der Kette zu Pumpe, Heizungen und Abnahmeventil](../img/heissdampf/02-hd100a.png)

HD100A ist HD100 mit dem, was Aufgabe 2 verlangt. Dazugekommen sind:

- **HV100**, der Frischwasserzulauf aus dem Netz (3 bar, 7 °C) in FB1. FB1 fasst hier 0,5 m³ und hat einen Überlauf: Bei offenem HV100 steht er bei 95 %.
- die **Mindestmengenleitung** mit FV101 von der Druckseite der Pumpe zurück nach FB1, wie sie Speisepumpen haben: P1 fördert auch dann, wenn die Rückschlagklappe gegen den Kesseldruck geschlossen bleibt.
- **XV107**, das Abnahmeventil vor dem Verbraucherventil HV109. Sein Antrieb fährt es in 10 s auf oder zu.
- je ein **Schalter** vor Pumpe, Heizstab und Überhitzerheizung (swP1, swB1, swUE): Gesperrt gibt er 0 weiter, sonst die Stellgröße des Reglers. TIC106 wird angehalten, solange die Kette seine Heizung nicht freigibt, damit sein Integralanteil nicht wegläuft.
- B1 steht zu Beginn mit 30 % Wasser unter 1,2 bar (105 °C). Kälter kann der Kessel im Modell nicht sein, siehe Hinweise.

![Die Schrittkette vergrößert: Anfangsschritt s0, Schritte s1 bis s5, dazwischen die Transitionen t1 bis t7 als Balken; darüber die Verknüpfungen orS01, norS34 und orS5; unter der Kette der Eingang START und der Rückweg von t7 nach s0; darüber Kessel, Heizstab, Schalter swB1 und Druckregler pic101](../img/heissdampf/03-kette.png)

Die **Anfahrkette** (`Modelica.StateGraph`) setzt die Stichpunkte aus Aufgabe 2c um. Der Ausgang SCHRITT zeigt die Nummer des aktiven Schritts; im laufenden Diagramm ist der aktive Schritt grün.

| Schritt | frei oder offen | weiter, wenn |
|---|---|---|
| S0 Aus | nichts: P1 und beide Heizungen gesperrt, XV107 zu | START gesetzt |
| S1 Füllen | P1: LIC102 füllt B1 | LI102 über 49 % |
| S2 Aufheizen | dazu der Heizstab: PIC101 regelt auf 20 bar | TI105 über 212 °C |
| S3 Überhitzen | dazu die Heizung von UE: TIC106 regelt auf 304 °C | TI106 über 300 °C |
| S4 Betrieb | dazu XV107 auf | Störung: PSL107 oder LSL104 |
| S5 Störung | XV107 zu, Heizung von UE gesperrt | START zurückgenommen (dann S0) |

Die **Verriegelungen** sind die Fehlerfälle aus Aufgabe 2b:

| Verriegelung | spricht an | Wirkung | wieder frei |
|---|---|---|---|
| LSL103 | FB1 unter 10 % | P1 aus | FB1 über 30 % |
| LSL104 | B1 unter 20 % | Heizstab aus; im Betrieb geht die Kette nach S5: XV107 zu, Heizung von UE aus | Heizstab: B1 über 20 %; S5: START zurücknehmen |
| PSL107 | Dampfdruck unter 15 bar (der Ausgang zeigt das auch beim Anfahren; er wirkt nur im Betrieb, S4) | die Kette geht nach S5: XV107 zu | START zurücknehmen |
| TSH106 | Heißdampf über 330 °C | Heizung von UE aus | unter 310 °C |

Anders als im Skript sperrt S5 auch bei einem Druckverlust die Heizung des Überhitzers: Bei geschlossenem XV107 strömt kein Dampf, den sie erwärmen könnte.

![Der Überhitzer vergrößert: über ue der Schalter swUE, rechts davon der Regler tic106 mit dem Schalter swSP an seinem Sollwert; die Hysterese tsh106 und die Verknüpfung orUE sperren die Heizung; an der Dampfleitung die Messungen ti106, pi107 und fi108, dann XV107 mit seinem Antrieb und HV109](../img/heissdampf/04-ueberhitzer.png)

![Das Speisewasser vergrößert: der Zulauf fw über hv100 in den Behälter fb1; li103 mit der Verriegelung lsl103; die Pumpe p1 mit dem Schalter swP1 und der Verknüpfung orP1 darüber; hinter der Pumpe zweigt bei j101 die Mindestmengenleitung mit fv101 zurück nach fb1 ab; rv101 vor dem Kessel b1](../img/heissdampf/05-speisewasser.png)

Eingänge von HD100A:

| Signal | Bedeutung | Start |
|---|---|---|
| START | Anlage anfahren; zurücknehmen quittiert eine Störung (S5 nach S0) | aus |
| HV109_Y | Stellung des Verbraucherventils in %; 100 % steht für einen Bruch der Leitung | 29 % |
| HV100_Y | Stellung des Frischwasserzulaufs in % | 100 % |
| LIC102_SP, PIC101_SP, TIC106_SP | Sollwerte wie in HD100 | 50 %, 20 bar, 304 °C |

Ausgänge: wie in HD100, dazu SCHRITT (0 bis 5) und die vier Verriegelungen LSL103, LSL104, PSL107, TSH106 (1: angesprochen). PIC101_Y und TIC106_Y zeigen die Leistung hinter dem Schalter, gesperrt also 0.

## Aufgaben

**1. Von Hand: der Betriebspunkt.** Benutzen Sie die Wasserdampftafel und das log-p-h-Diagramm des Skripts.

- a) Wo liegt der Betriebspunkt 20 bar, 304 °C im log-p-h-Diagramm, bezogen auf Siede- und Taulinie?
- b) Welche Temperatur und welcher Druck herrschen in B1 im Regelbetrieb?

**2. Von Hand: MSR-Stellen, Fehlerfälle, Anfahren.**

- a) Welche MSR-Stellen brauchen Pumpe und Heizungen? Geben Sie zu jeder die Funktion an und für die Regelungen den Sollwert.
- b) Welche Fehlerfälle sind mit welchen Aktionen zu berücksichtigen?
- c) Beschreiben Sie das Anfahren der Anlage in Stichpunkten.

**3. Von Hand: die Heizleistungen.** Welche elektrischen Leistungen $P_{B1}(\dot m)$ und $P_{UE}(\dot m)$ brauchen Kessel und Überhitzer in Abhängigkeit vom Dampfmassenstrom? Rechnen Sie stationär und ohne Verluste, das Speisewasser mit $c_p = 4{,}19\ \mathrm{kJ/(kg\,K)}$. Wie groß sind sie für $\dot m = 1000\ \mathrm{kg/h}$?

**4. In fabelica: 1000 kg/h.**

1. Öffnen Sie HD100 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time**, stellen Sie **Pacing** auf 20× und klicken Sie **Run**.
3. Im Tab **Signals** setzen Sie HV109_Y so, dass FI108_PV 1000 kg/h zeigt. Warten Sie, bis sich nichts mehr ändert.
4. Lesen Sie PIC101_Y, TIC106_Y, PI101_PV, TI105_PV und PI107_PV ab.

Vergleichen Sie die Leistungen mit Aufgabe 3 und TI105_PV mit Aufgabe 1b.

**5. Die Kennlinie.** Stellen Sie auch etwa 500 kg/h und 1500 kg/h ein. Liegen die Leistungen auf Geraden durch den Ursprung? Warum braucht der Überhitzer nur einen Bruchteil der Kesselleistung, obwohl er den Dampf um 92 K erwärmt?

**6. Ein Lastsprung.** Stellen Sie wieder 1000 kg/h ein und öffnen Sie dann HV109_Y in einem Schritt auf 40 %. Beobachten Sie FI108_PV, PI101_PV, TI106_PV und die beiden Heizleistungen.

- a) Woher kommt in den ersten Minuten der zusätzliche Dampf, bevor PIC101 die Heizleistung erhöht hat?
- b) Warum geht der Dampfstrom nach dem Sprung erst wieder zurück?
- c) Warum sinkt TI106_PV kurz, und warum nur wenig?

**7. Zum Nachdenken.**

- B1 hat eine Druckmessung und eine Temperaturmessung, aber nur einen Regler, PIC101. Was zeigt TI105_PV, wenn Sie PIC101_SP auf 22 bar stellen? Warum wäre ein zweiter Regler TIC105, der mit demselben Heizstab 212,45 °C halten soll, ein Fehler?
- Die Prozesse sollen Dampf mit geregeltem Druck bekommen. Vergleichen Sie PI107_PV mit PI101_PV bei 1000 kg/h. Was würde ein Regler tun, der mit einem Ventil hinter UE 20 bar halten soll, während PIC101 den Kessel auf 20 bar regelt? Was müssten Sie ändern?
- Was passiert, wenn FB1 leer läuft? Welche Verriegelung aus Aufgabe 2b greift zuerst, und welche später?

**8. In fabelica: Anfahren von kalt.**

1. Öffnen Sie HD100A, wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 10× und klicken Sie **Run**.
2. Setzen Sie im Tab **Signals** den Haken bei START. Notieren Sie die Zeit.
3. Beobachten Sie die Kette im Diagramm und im Trend SCHRITT, PI101_PV und LI102_PV. Notieren Sie, wann die Kette weiterschaltet, bis S4 erreicht ist. Lassen Sie den Lauf danach noch 20 Minuten (simuliert) weiterlaufen.

- a) Wie lange dauert jeder Schritt? Schätzen Sie die Dauer von S2 aus einer Energiebilanz: Wie viel Wasser ist von welcher auf welche Temperatur zu bringen, und mit welcher Leistung?
- b) Warum fällt PI101_PV in S1 unter 1 bar, obwohl nichts abgelassen wird?
- c) LI102_PV steigt in S2 auf über 60 %, obwohl der Sollwert 50 % ist. Woher kommt das? Und warum fällt der Füllstand nach dem Anfahren erst unter den Sollwert, bevor er sich einstellt?
- d) S3 dauert nur etwa eine Sekunde. Welche Temperatur hat der Überhitzer schon, bevor seine Heizung läuft, und warum?

**9. Die Leitung bricht.** Die Anlage läuft in S4 mit rund 1000 kg/h. Sagen Sie zuerst voraus: Welche Verriegelung spricht an, wenn die Dampfleitung hinter der Anlage bricht, sofort oder verzögert?

1. Stellen Sie HV109_Y in einem Schritt auf 100 %. Beobachten Sie FI108_PV, PI101_PV, PI107_PV und SCHRITT.
2. Stellen Sie HV109_Y wieder auf 29 %. Nehmen Sie START zurück und setzen Sie es neu.
3. Wiederholen Sie den Versuch mit HV109_Y = 60 %.

- a) Wie lange dauert es, bis PSL107 anspricht? Warum nicht sofort?
- b) Warum spricht PSL107 bei 60 % gar nicht an? Welcher Druck stellt sich ein, und was begrenzt ihn?
- c) Nach dem Ansprechen ist der Druck schon nach Sekunden wieder über 15 bar. Was würde ein Abnahmeventil tun, das PSL107 ohne die Kette direkt schließt und öffnet?

**10. Kein Verbraucher nimmt Dampf ab.** Die Anlage läuft wieder in S4. Schließen Sie HV109_Y in einem Schritt auf 0 %.

- a) Welche Verriegelung spricht an, und wie schnell? Warum kommt TIC106 zu spät?
- b) Was zeigt TI106_PV danach, und warum bleibt der Wert stehen? Öffnen Sie HV109_Y wieder auf 29 %.
- c) Auf welchen Wert steigt PI101_PV, während niemand Dampf abnimmt?

**11. Das Frischwasser fällt aus.** Sagen Sie mit Ihrer Antwort auf die letzte Frage von Aufgabe 7 voraus, wann welche Verriegelung anspricht: FB1 ist zu 95 % voll und fasst 0,5 m³, B1 fasst 1 m³. Schließen Sie dann HV100_Y auf 0 % und lassen Sie die Anlage laufen (Pacing 10×, etwa 45 Minuten simuliert).

- a) Wann sprechen LSL103 und LSL104 an? Vergleichen Sie mit Ihrer Vorhersage.
- b) Auf welchen Wert geht PIC101_Y, sobald P1 steht, und warum gerade auf diesen?
- c) Öffnen Sie HV100_Y wieder. Wann läuft P1 wieder an, und was tut die Kette?

**12. Zum Nachdenken.**

- LSL103 wird erst bei 30 % wieder frei, TSH106 erst unter 310 °C, und nach PSL107 bleibt die Kette in S5, bis jemand START zurücknimmt. Was hätte jede der drei Verriegelungen zur Folge, wenn sie bei genau dem Wert wieder freigäbe, bei dem sie anspricht?
- Nach einer Störung steigt der Druck in B1 auf über 23 bar, und in S1 fällt er auf 0,3 bar. Welche zwei Einrichtungen hat ein echter Kessel dafür, und welche davon zeigt das R&I-Schema des Skripts?
- Stellen Sie im Betrieb LIC102_SP auf 10 %. Was geschieht, und was sagt das über den Bereich, den ein Sollwert haben darf?

## Hinweise

- Der Kessel ist ein Gleichgewichtsmodell: Wasser und Dampf haben immer die Siedetemperatur zum Druck. Unterkühltes Wasser in B1 kann es darin nicht geben, und der Füllstand kennt kein Aufschäumen durch Dampfblasen.
- Ein Lauf braucht einige Sekunden, bis die Regler eingeschwungen sind. Nach einer Änderung der Abnahme dauert es einige Minuten, bis PIC101 den Druck wieder hält: Lesen Sie erst ab, wenn sich nichts mehr ändert.
- Die Pumpe fördert nur, wenn ihre Druckerhöhung den Kesseldruck übersteigt: Gegen 20 bar braucht sie etwa 80 % Drehzahl.
- Die Enthalpien im Modell können Sie im Baum **Model · Variables** ankreuzen, z. B. `b1.evaporator.h_v` (Sattdampf) und `ue.volume.medium.h` (Heißdampf), in J/kg.
- HD100A: Setzen Sie START erst, wenn der Lauf läuft. Nach einer Störung (S5) fährt die Anlage erst wieder an, wenn Sie START zurücknehmen und neu setzen; die Ursache müssen Sie vorher selbst beheben.
- HD100A: „Kalt“ heißt 1,2 bar und 105 °C. Das Gleichgewichtsmodell des Kessels kennt nur siedendes Wasser unter seinem eigenen Dampf, und bei 1 bar liefe Wasser aus FB1 durch die stehende Pumpe in den Kessel.
- HD100A: Solange kein Dampf strömt, zeigt TI106_PV nicht die Temperatur im Überhitzer, sondern die des Dampfs, der von den Prozessen her an der Messstelle ansteht (rund 190 °C). Die Temperatur im Überhitzer finden Sie als `ue.T` unter **Variables**.
- HD100A: In **Real time** schafft der Rechner etwa das Zehnfache der Echtzeit. Ein Ausrufezeichen neben der Laufzeit sagt, dass er dem gewählten Pacing nicht folgt; die Ergebnisse stimmen trotzdem.

## Lösung

??? success "1. Der Betriebspunkt"
    a) Nach der Dampftafel siedet Wasser bei 20 bar mit 212,45 °C. Bei 304 °C ist der Dampf also um rund 92 K überhitzt: Der Betriebspunkt liegt im log-p-h-Diagramm rechts der Taulinie, im Gebiet des überhitzten Dampfs, bei etwa 3030 kJ/kg.

    b) In B1 sind Wasser und Dampf im Gleichgewicht. Mit dem Solldruck 20 bar herrscht dort die Siedetemperatur 212,45 °C.

??? success "2. MSR-Stellen, Fehlerfälle, Anfahren"
    a) MSR-Stellen mit Funktion:

    | Stelle | Funktion | Sollwert |
    |---|---|---|
    | PC B1 | Druckregelung B1, Stellgröße Heizstab EH101 | 20 bar |
    | T B1 | Temperatur in B1: Anzeige und Überwachung; als Regelgröße gleichwertig zum Druck (dann 212,45 °C), aber nur einer der beiden Regler wirkt auf den Heizstab (Aufgabe 7) | |
    | LC B1 | Füllstandsregelung B1, Stellgröße Drehzahl P1 | 50 % |
    | TC UE | Temperaturregelung Überhitzer, Stellgröße Heizung UE | 304 °C |
    | PC Dampfversorgung | Druckregelung der Prozessdampfversorgung mit dem Abnahmeventil; ihr Sollwert liegt unter dem Kesseldruck (Aufgabe 7) | < 20 bar |
    | LSL FB1 | Pumpe P1 aus, wenn FB1 leer ist | |
    | LSL B1 | Heizungen aus, wenn B1 leer ist | |

    b) Fehlerfälle und Aktionen:

    - FB1 läuft leer → Pumpe P1 aus (Trockenlaufschutz).
    - B1 läuft leer → beide Heizungen aus, Abnahmeventil zu.
    - starker Druckverlust in der Leitung zu den Verbrauchern (Leitungsbruch) → Abnahmeventil zu.
    - Überhitzung im Überhitzer, weil keine Verbraucher Dampf abnehmen → Heizung des Überhitzers aus.

    c) Anfahren:

    1. Abnahmeventil zu.
    2. B1 bis zum Sollfüllstand füllen.
    3. Druckregelung von B1 auf 20 bar einschalten.
    4. Wenn B1 seine Zieltemperatur hat: Temperaturregelung des Überhitzers einschalten.
    5. Wenn der Überhitzer seine Zieltemperatur hat: Abnahmeventil auf.

??? success "3. Die Heizleistungen von Hand"
    Stationär fließt so viel Speisewasser zu, wie Dampf abgeht. Der Kessel erwärmt das Wasser von 7 °C bis zum Sieden und verdampft es, der Überhitzer erwärmt den Sattdampf auf 304 °C:

    $$P_{B1} = \dot m\,(h'' - h_W), \qquad P_{UE} = \dot m\,(h_{304} - h'')$$

    Mit $h'' = 2798{,}77\ \mathrm{kJ/kg}$ (Dampftafel, 20 bar), $h_W = c_p\cdot 7\ \mathrm{K} = 29{,}3\ \mathrm{kJ/kg}$ und $h_{304} \approx 3030\ \mathrm{kJ/kg}$ (log-p-h-Diagramm bei 20 bar und 304 °C):

    $$P_{B1} = \dot m\cdot 2769{,}4\ \mathrm{kJ/kg}, \qquad P_{UE} \approx \dot m\cdot 231\ \mathrm{kJ/kg}$$

    Für $\dot m = 1000\ \mathrm{kg/h} = 0{,}2778\ \mathrm{kg/s}$:

    $$P_{B1} = 769\ \mathrm{kW}, \qquad P_{UE} \approx 64\ \mathrm{kW}$$

    Das Diagramm lässt sich nur auf etwa 10 kJ/kg genau ablesen; mit dem genauen Wert $h_{304} = 3033{,}6\ \mathrm{kJ/kg}$ (IF97) wird $P_{UE} = 65{,}2\ \mathrm{kW}$.

    Davon gehen $\dot m\,r = 0{,}2778\ \mathrm{kg/s}\cdot 1889{,}89\ \mathrm{kJ/kg} = 525\ \mathrm{kW}$ allein ins Verdampfen.

??? success "4. und 5. In fabelica"
    Bei **HV109_Y = 29,1 %** zeigt FI108_PV 999,4 kg/h. Dabei sind:

    | Größe | fabelica | Rechnung |
    |---|---|---|
    | PIC101_Y | 768,65 kW | 769 kW |
    | TIC106_Y | 65,31 kW | 64 kW (65,2 kW mit IF97) |
    | PI101_PV | 20,00 bar | 20 bar |
    | TI105_PV | 212,38 °C | 212,45 °C |
    | PI107_PV | 19,96 bar | |

    Die Leistungen stimmen mit der Bilanz überein. Die kleinen Unterschiede kommen von den Stoffwerten: fabelica rechnet nach IF97 mit $h'' = 2798{,}4\ \mathrm{kJ/kg}$, Siedetemperatur 212,38 °C und $h_W = 29{,}52\ \mathrm{kJ/kg}$ (Wasser bei 7 °C und 1 bar), die Dampftafel des Skripts mit 2798,77 kJ/kg und 212,45 °C. Der Heißdampf hat im Modell $h_{304} = 3033{,}6\ \mathrm{kJ/kg}$. Die Arbeit der Pumpe (etwa 2 kJ/kg) und Wärmeverluste kennt das Modell nicht.

    ![Die elektrischen Leistungen über dem Dampfmassenstrom: die Punkte aus fabelica liegen für Kessel und Überhitzer auf den Geraden der Bilanz durch den Ursprung](../figures/heissdampf/leistung.png)

    Beide Leistungen sind proportional zum Massenstrom, die Punkte aus fabelica liegen auf den Geraden der Bilanz. Mit HV109_Y = 50 % (1561 kg/h) steht PIC101_Y an seiner Grenze 1200 kW: Mehr als $1200\ \mathrm{kW}/0{,}769\ \mathrm{kW\,h/kg} \approx 1560\ \mathrm{kg/h}$ kann B1 bei 20 bar nicht verdampfen. Öffnet HV109 weiter, sinkt der Druck in B1, bis nur noch so viel Dampf abströmt, wie 1200 kW erzeugen. Der Überhitzer braucht nur 8,5 % der Kesselleistung: Dampf hat eine kleine Wärmekapazität (im Mittel $235\ \mathrm{kJ/kg}/92\ \mathrm{K} = 2{,}6\ \mathrm{kJ/(kg\,K)}$), der Kessel dagegen muss die Verdampfungsenthalpie $r = 1889{,}89\ \mathrm{kJ/kg}$ aufbringen, gut zwei Drittel seiner Leistung.

??? success "6. Ein Lastsprung"
    ![Lastsprung der Dampfabnahme bei 10 min von 29,1 % auf 40 %: der Dampfstrom springt auf 1374 kg/h, sinkt mit dem Druck auf 1298 kg/h und steigt wieder auf 1371 kg/h; der Druck in B1 fällt auf 19,1 bar und ist nach knapp zehn Minuten wieder bei 20 bar; die Heizleistung von B1 steigt von 769 auf 1054 kW, die des Überhitzers von 65 auf 90 kW](../figures/heissdampf/lastsprung.png)

    a) Im ersten Moment strömen 1374 kg/h statt 1000 kg/h ab, die Heizleistung ist aber noch die alte. Der Dampf kommt aus dem **Energievorrat des Kessels**: Weil mehr Dampf abgeht als entsteht, sinkt der Druck in B1 und mit ihm die Siedetemperatur. Das Wasser ist dann wärmer als seine neue Siedetemperatur, ein Teil davon verdampft (Nachverdampfung), und auch die Kesselwand gibt Wärme ab. Der Druck fällt so in knapp einer Minute bis auf 19,1 bar; 19,9 bar hat B1 erst nach knapp sechs Minuten wieder, 20 bar nach knapp zehn.

    b) Der Durchfluss durch HV109 hängt vom Druck davor ab. Mit dem Kesseldruck sinkt er von 1374 auf 1298 kg/h. Erst wenn PIC101 die Heizleistung erhöht hat (auf 1054 kW, $0{,}769\ \mathrm{kW}/(\mathrm{kg/h})\cdot 1371\ \mathrm{kg/h}$), steigt der Druck wieder auf 20 bar und der Dampfstrom auf 1371 kg/h.

    c) Mehr Dampf durch UE heißt im ersten Moment weniger Energie je Kilogramm: TI106_PV fällt auf 296,6 °C. TIC106 erhöht die Leistung sofort von 65 auf 84 kW; der Überhitzer hat nur 0,1 m³ Dampf, er reagiert in Sekunden. Nach einer Minute ist TI106_PV wieder über 303 °C, am Ende braucht UE 89,6 kW.

??? success "7. Zum Nachdenken"
    **Druck und Temperatur in B1:** In B1 sind Wasser und Dampf im Gleichgewicht, Druck und Temperatur hängen über die Dampfdruckkurve fest zusammen. Mit PIC101_SP = 22 bar zeigt TI105_PV die Siedetemperatur bei 22 bar, 217,26 °C (IF97). Ein Temperaturregler auf 212,45 °C und ein Druckregler auf 22 bar an demselben Heizstab verlangten zwei Zustände zugleich: Die Integralanteile laufen gegeneinander weg. Es genügt ein Regler; der zweite Messwert dient der Überwachung.

    **Druckregelung der Versorgung:** Zwischen B1 und PI107 fallen bei 1000 kg/h 0,04 bar ab (PI107_PV = 19,96 bar). Ein Regler, der hinter UE 20 bar halten soll, erreicht das nie: Er öffnet sein Ventil ganz und bleibt mit vollem Integralanteil in der Begrenzung, die Prozesse bekommen den Druck, den B1 und die Leitung übrig lassen. Entweder läuft B1 höher (etwa 21 bar, dann siedet er bei 214,9 °C nach der Dampftafel), oder die Versorgung wird auf einen Druck unter dem Kesseldruck geregelt.

    **FB1 läuft leer:** Zuerst spricht LSL FB1 an und schaltet P1 ab. B1 gibt weiter Dampf ab, sein Füllstand sinkt. Liegt LSL B1 bei 20 %, fehlen bis dahin 30 % von 1 m³, rund 255 kg Wasser von 212 °C: Bei 1000 kg/h vergeht gut eine Viertelstunde, bis LSL B1 die Heizungen abschaltet und das Abnahmeventil schließt. Die Reihenfolge ist gewollt: Erst schützt die Anlage die Pumpe, dann den Kessel.

??? success "8. Anfahren von kalt"
    ![Anfahren von HD100A über 30 Minuten: der Schritt springt bei 0,2 min auf S1, bei 3,3 min auf S2 und bei 8,4 min über S3 auf S4; der Füllstand steigt von 30 auf 61 %, fällt bis 18,8 min auf 41 % und läuft dann auf 50 % ein; der Druck fällt erst auf 0,3 bar, steigt in S2 auf 20 bar und schwingt auf 21,5 bar über; der Überhitzer ist dem Kessel in S2 um bis zu 80 K voraus; die Heizung von B1 steht in S2 auf 1200 kW](../figures/heissdampf/anfahren.png)

    a) Mit START bei 10 s:

    | Schritt | von | bis | Dauer |
    |---|---|---|---|
    | S1 Füllen | 10 s | 200 s | 190 s |
    | S2 Aufheizen | 200 s | 504 s | 304 s |
    | S3 Überhitzen | 504 s | 505 s | 1 s |
    | S4 Betrieb | 505 s | | XV107 nach 10 s offen |

    Vom Start bis zum Betrieb vergehen 495 s, gut 8 Minuten. In S1 fördert P1 anfangs 1,2 kg/s, in den 190 s zusammen 193 kg. (Setzen Sie START später, geht das Füllen etwas schneller, in 167 s bei START nach 100 s: LIC102 integriert schon, während er noch gesperrt ist.)

    Für S2: Am Ende stehen in B1 61,1 % von 1 m³ mit $\rho' = 850\ \mathrm{kg/m^3}$, also 520 kg siedendes Wasser mit $h' = 908{,}6\ \mathrm{kJ/kg}$ (Dampftafel, 20 bar). Am Anfang von S2 hat es 69 °C, $h \approx 4{,}19 \cdot 69 = 289\ \mathrm{kJ/kg}$. Die Kesselwand (im Modell 300 kg Stahl mit 0,5 kJ/(kg K)) wird um 143 K wärmer:

    $$Q \approx 520\ \mathrm{kg}\cdot(908{,}6 - 289)\ \mathrm{kJ/kg} + 300\ \mathrm{kg}\cdot 0{,}5\ \mathrm{kJ/(kg\,K)}\cdot 143\ \mathrm{K} = 322\ \mathrm{MJ} + 21\ \mathrm{MJ} = 343\ \mathrm{MJ}$$

    $$t = \frac{343\ \mathrm{MJ}}{1200\ \mathrm{kW}} = 286\ \mathrm{s}$$

    fabelica braucht 304 s. Die Differenz steckt im Dampf: Die 0,39 m³ über dem Wasser und der Überhitzer füllen sich mit Dampf von 20 bar, rund 4 kg mit je 2800 kJ/kg sind weitere 11 MJ, und 44 kg Speisewasser kommen in S2 noch mit 7 °C statt mit 69 °C dazu.

    b) Das Speisewasser hat 7 °C, der Kessel 105 °C. Im Kessel sind Wasser und Dampf im Gleichgewicht, der Druck ist der Dampfdruck zur Temperatur des Wassers. 287 kg Wasser von 105 °C und 193 kg von 7 °C mischen sich mit der Wärme aus der Kesselwand zu 69 °C, und dazu gehören 0,30 bar: Der Dampf kondensiert am kalten Wasser. PI101_PV zeigt am Ende von S1 0,30 bar, TI105_PV 68,8 °C. Ein echter Kessel wird beim Füllen entlüftet, sonst zieht er Vakuum.

    c) Wasser dehnt sich aus: Von 69 °C bis 212 °C sinkt die Dichte von 978 auf 850 kg/m³, um 13 %. Die 480 kg, die am Ende von S1 49 % füllen, brauchen bei 212 °C 56,5 %. LIC102 hat in den ersten gut zwei Minuten von S2 außerdem noch 44 kg nachgespeist, bis er die Pumpe ganz zurückgenommen hatte: zusammen 61,1 %. Ablassen kann LIC102 nicht, der Füllstand sinkt erst, wenn Dampf abgeht.

    Danach verliert B1 0,27 kg/s Dampf, und P1 steht: Gegen 20 bar fördert die Pumpe erst ab gut 80 % Drehzahl in den Kessel, darunter läuft alles über die Mindestmengenleitung zurück. LIC102 ist ein langsamer PI-Regler (Nachstellzeit 200 s), und sein Ausgang stand minutenlang auf 0. Nach 837 s ist der Füllstand wieder bei 50 %, aber erst nach 1127 s (18,8 min) ist die Drehzahl mit 84,5 % hoch genug: Der Füllstand ist dann auf 40,9 % gefallen. Das kalte Wasser, das nun auf einmal kommt, drückt den Druck auf 18,7 bar, PIC101 geht bis 980 kW. Nach 30 Minuten ist die Anlage eingeschwungen, nach einer Stunde zeigt sie 978 kg/h, 20,00 bar, 50,0 %, 752,4 kW und 63,9 kW. Das sind die Werte der Bilanz aus Aufgabe 3: $0{,}2718\ \mathrm{kg/s}\cdot 2769\ \mathrm{kJ/kg} = 752\ \mathrm{kW}$.

    d) Der Überhitzer hat am Ende von S2 schon 294,5 °C (`ue.T`), ohne dass seine Heizung gelaufen wäre. Er ist ein geschlossenes Volumen, in das mit steigendem Druck Dampf aus dem Kessel nachströmt: Der einströmende Dampf verdichtet den, der schon darin ist, und die Einschiebearbeit bleibt als Wärme im Überhitzer. Das Modell kennt keine Wand, die diese Wärme aufnähme. TIC106 hebt in S3 nur noch die letzten 6 K, und das bei 0,1 m³ Dampf (0,8 kg) in einer Sekunde.

    ![HD100A in Echtzeit nach 15 Minuten: Schritt S4 der Kette ist grün, B1 zeigt 20,0 bar, P1 läuft wieder an; im Trend oben der Schritt mit seinen Stufen, der Füllstand von B1 und der Druck](../img/heissdampf/06-angefahren.png)

??? success "9. Die Leitung bricht"
    Mit HV109_Y = 100 % springt der Dampfstrom von 983 auf 2920 kg/h. B1 kann mit 1200 kW höchstens 1560 kg/h verdampfen (Aufgabe 5): Der Rest kommt aus seinem Energievorrat, der Druck fällt.

    a) PSL107 spricht **48 s** nach dem Bruch an, bei PI107_PV = 15 bar; der Dampfstrom ist bis dahin auf 2064 kg/h gesunken. Die Kette geht nach S5, XV107 ist 10 s später zu. Sofort kann PSL107 nicht ansprechen: Gemessen wird vor XV107, und dort hält der Kessel den Druck, solange sein Wasser nachverdampft, wie beim Lastsprung in Aufgabe 6. Ein Druckwächter hinter XV107, in der Leitung selbst, spräche schneller an, müsste beim Anfahren aber überbrückt werden, solange die Leitung noch drucklos ist.

    b) Bei 60 % nimmt die Leitung zuerst 1939 kg/h ab. Der Druck sinkt, bis nur noch so viel abströmt, wie B1 mit seiner größten Heizleistung verdampft: Nach zehn Minuten stehen 16,9 bar und 1563 kg/h, PIC101_Y steht auf 1200 kW. 16,9 bar liegen über den 15 bar von PSL107, die Verriegelung bleibt still: Eine Überlast oder ein kleines Leck erkennt sie nicht. Stellen Sie von dort auf 80 %, spricht sie nach 54 s an.

    c) 11 s nach dem Ansprechen ist der Druck wieder über 15 bar, denn bei geschlossenem XV107 heizt B1 mit voller Leistung gegen keine Abnahme. Ein Ventil, das allein dem Druckwächter folgt, ginge wieder auf, der Druck fiele, es ginge wieder zu: Es pendelt, und die Leitung bleibt gebrochen. Deshalb hält die Kette die Störung in S5 fest, bis ein Mensch die Ursache behoben und quittiert hat. In S5 steigt der Druck noch auf 23,6 bar, bevor PIC101 die Heizung ganz zurückgenommen hat.

    Nehmen Sie START zurück und setzen es neu, läuft die Kette in einer Sekunde durch S1 bis S3, alle Bedingungen sind ja erfüllt, und öffnet XV107. TSH106 spricht dabei für eine Sekunde an: TIC106 hat beim Anhalten den Integralanteil behalten, mit dem er beim Bruch an seiner Grenze von 150 kW stand.

    ![HD100A zwei Minuten nach dem Bruch der Leitung: Schritt S5 ist grün, XV107 schließt, B1 zeigt 14,9 bar; im Trend springt der Dampfstrom nach oben und der Druck fällt, bis der Schritt von 4 auf 5 wechselt](../img/heissdampf/07-leitungsbruch.png)

??? success "10. Kein Verbraucher nimmt Dampf ab"
    a) **TSH106** spricht nach **2 s** an. Die Heizung des Überhitzers gibt 64 kW in 0,8 kg Dampf, der nicht mehr abströmt: Die Temperatur steigt mit über 20 K/s, nach einer Sekunde zeigt TI106_PV 326 °C. TIC106 nimmt die Leistung zwar zurück (nach einer Sekunde auf 19 kW), aber ein PI-Regler mit 20 s Nachstellzeit ist dafür zu langsam. Die Verriegelung schaltet hart ab.

    b) TI106_PV bleibt bei 330,9 °C stehen: Ohne Durchfluss und ohne Wärmeverluste kühlt im Modell nichts ab, TSH106 bleibt angesprochen. Sobald Sie HV109_Y wieder öffnen, strömt Sattdampf von 219 °C nach, nach einer Sekunde ist TSH106 frei und TIC106 regelt wieder.

    c) PI101_PV steigt in knapp einer Minute auf 22,8 bar und bleibt dort: PIC101 nimmt die Heizleistung auf 0 zurück, aber was bis dahin an Wärme im Kessel ist, bleibt darin. Die Kette bleibt in S4, LSL104 und PSL107 haben keinen Grund anzusprechen.

    Schließen Sie HV109_Y nur auf 10 %, steigt TI106_PV auf 321,5 °C und TSH106 bleibt still: Der Rest an Dampfstrom (343 kg/h) kühlt genug.

??? success "11. Das Frischwasser fällt aus"
    ![Ausfall des Frischwassers bei 30 Minuten: der Füllstand von FB1 fällt gleichmäßig von 95 % auf 10 %, bei 56 min spricht LSL103 an und die Drehzahl von P1 fällt auf 0; der Füllstand von B1 fällt von da an von 50 % auf 20 %, bei 71 min spricht LSL104 an: der Dampfstrom fällt auf 0, beide Heizleistungen fallen auf 0; zwischen den beiden Verriegelungen heizt B1 nur noch mit 520 kW](../figures/heissdampf/frischwasser.png)

    Vorhersage: FB1 verliert von 95 % bis 10 % $0{,}85 \cdot 0{,}5\ \mathrm{m^3} = 425\ \mathrm{kg}$. Bei 978 kg/h sind das 1564 s, 26 Minuten. Dann steht P1, und B1 verliert von 50 % bis 20 % $0{,}30\ \mathrm{m^3}\cdot 850\ \mathrm{kg/m^3} = 255\ \mathrm{kg}$: weitere 938 s, knapp 16 Minuten.

    a) Mit HV100_Y = 0 % bei 1800 s:

    | Ereignis | Zeit | nach |
    |---|---|---|
    | LSL103 spricht an, P1 aus | 3363 s | 1563 s (26 min) |
    | LSL104 spricht an: Heizstab aus, Kette nach S5, XV107 zu, Heizung von UE aus | 4283 s | weiteren 920 s (15,3 min) |

    Die erste Zeit trifft die Vorhersage auf die Sekunde, die zweite auf 2 %: In B1 siedet das Wasser, und während der Füllstand sinkt, wird der Dampfraum größer und nimmt selbst Dampf auf. Zuerst schützt die Anlage ihre Pumpe, eine Viertelstunde später ihren Kessel. Am Ende steht B1 mit 19,7 % und 18,4 bar.

    b) PIC101_Y fällt von 752 auf 520 kW. Solange P1 fördert, muss der Heizstab das Speisewasser von 7 °C zum Sieden bringen und verdampfen, danach nur noch verdampfen: $0{,}2718\ \mathrm{kg/s}\cdot 1889{,}9\ \mathrm{kJ/kg} = 514\ \mathrm{kW}$ mit der Verdampfungsenthalpie aus Aufgabe 3, dazu der Dampf, der den frei werdenden Raum im Kessel füllt. Die Regelgröße von PIC101 ist der Druck, die Störung sieht er nur daran, dass er weniger heizen muss.

    c) FB1 füllt sich mit 0,47 kg/s. LSL103 gibt P1 erst bei 30 % wieder frei, 213 s nach dem Öffnen. Vier Sekunden später ist B1 über 20 % und der Heizstab läuft wieder. Die Kette bleibt in S5: XV107 öffnet erst, wenn Sie START zurücknehmen und neu setzen. Im Lauf zu dieser Lösung geschah das acht Minuten nach dem Öffnen, bei 41 % in B1: S1 füllt den Kessel in 104 s auf 49 %, und weil der Heizstab in S1 gesperrt ist, fällt der Druck dabei auf 10 bar; S2 holt ihn in 84 s zurück.

??? success "12. Zum Nachdenken"
    **Wieder frei beim selben Wert:** Jede der drei würde schalten, sobald ihre eigene Wirkung den Messwert zurückholt. LSL103: Bei 10 % stoppt P1, FB1 füllt sich, P1 läuft an, nimmt mehr, als zuläuft (bis 1,2 kg/s gegen 0,47 kg/s), und stoppt wieder: Die Pumpe schaltet beliebig oft um den Grenzwert. TSH106 täte dasselbe im Sekundentakt, solange TIC106 seine Leistung noch nicht zurückgenommen hat. Sie sehen das, wenn Sie HV109_Y erst auf 50 % und dann in einem Schritt auf 10 % stellen: TSH106 schaltet trotz seiner 20 K Hysterese in zwölf Sekunden sechsmal. PSL107 ließe das Abnahmeventil pendeln (Aufgabe 9c). Darum haben Grenzwertschalter eine Hysterese, und Schutzeinrichtungen halten sich selbst, bis jemand quittiert.

    **Druck:** Gegen zu hohen Druck hat jeder Dampfkessel ein Sicherheitsventil; das R&I-Schema des Skripts zeigt es am Überhitzer. Es fehlt im Modell: Die 23,6 bar nach einer Störung blieben in der Anlage stehen. Gegen Unterdruck beim Füllen und Abkühlen braucht der Kessel eine Entlüftung oder einen Vakuumbrecher; die zeigt das Schema nicht.

    **LIC102_SP = 10 %:** LIC102 nimmt die Pumpe ganz zurück, B1 verdampft weiter. 918 s später, bei 20 %, spricht LSL104 an: Heizstab aus, Kette nach S5. Der Füllstand bleibt bei 19,7 % stehen, über dem neuen Sollwert, die Pumpe läuft also nicht mehr an. Ein Sollwert, den der Bediener unter den Grenzwert der Verriegelung stellen darf, fährt die Anlage in die Abschaltung. Der Bereich des Sollwerts gehört begrenzt, hier auf mehr als 20 %.
