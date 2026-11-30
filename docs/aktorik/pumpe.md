# Pumpe: Betriebspunkt und Regelung

**Skript:** Aktorik, *Pumpen* (Pumpen- und Anlagenkennlinie, Betriebspunkt, Drossel-, Bypass- und Drehzahlregelung, Affinitätsgesetze) · **Modell:** [P201.mo](../models/P201.mo) · **Dauer:** etwa 60 Minuten

Eine Kreiselpumpe fördert in einen Behälter. Wie viel sie fördert, entscheidet der Schnittpunkt ihrer Kennlinie mit der Anlagenkennlinie. Soll weniger fließen, gibt es drei Wege: die Drossel schließen, einen Teil über den Bypass zurückfahren oder die Drehzahl senken. Alle drei liefern denselben Durchfluss, aber die Pumpe arbeitet dabei sehr unterschiedlich. Das Modell rechnet mit dem Beispiel des Skripts: 100 m³/h und 40 m Förderhöhe bei voller Drehzahl.

## Die Anlage

![Das Modell P201: links der Saugbehälter suction, die Pumpe P201 mit ihrem Drehzahleingang, die Messstelle fm201 mit Förderstrom FI201 und Druck PI201, der Abzweig zum Bypassventil FV203 zurück auf die Saugseite, die Messstelle fm202 mit dem Durchfluss FI202, die Drossel FV202, die Rohrleitung und rechts der Behälter tank](../img/pumpe/01-anlage.png)

- **suction** ist der Saugbehälter bei 1 bar, **tank** der Behälter bei 1 bar, in den gefördert wird. Ohne Höhenunterschied ist die Anlagenkennlinie eine Parabel durch den Ursprung.
- **P201** ist eine Kreiselpumpe: Bei 100 % Drehzahl fördert sie gegen den geschlossenen Schieber 50 m, bei 100 m³/h 40 m. Ihre Kennlinie ist $\Delta p = n^2\,\Delta p_0 - k\,\dot m^2$: eine Parabel, die mit der Drehzahl $n$ nach den Affinitätsgesetzen wandert.
- **fm201** misst hinter der Pumpe den Förderstrom FI201 und den Druck PI201.
- **FV203** (Kvs 250) führt einen Teil des Förderstroms auf die Saugseite zurück: der Bypass.
- **fm202** misst den Durchfluss FI202 zum Behälter.
- **FV202** (Kvs 140, linear) ist die Drossel, **pipe** die Rohrleitung zum Behälter: 940 m, DN125.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| P201_N | Drehzahl der Pumpe in % der Nenndrehzahl | 100 % |
| FV202_Y | Stellung der Drossel in % | 100 % |
| FV203_Y | Stellung des Bypassventils in % | 0 % |

Ausgänge: FI201_PV (Förderstrom der Pumpe in m³/h), FI202_PV (Durchfluss zum Behälter in m³/h), PI201_PV (Druck hinter der Pumpe in bar, absolut). Die Pumpe saugt bei 1 bar, ihr Förderdruck ist also $\Delta p = \text{PI201\_PV} - 1\ \mathrm{bar}$.

## Aufgaben

**1. Von Hand.** Eine Pumpe liefert bei 2900 min⁻¹ $Q = 100\ \mathrm{m^3/h}$, $H = 40\ \mathrm{m}$ und braucht $P = 22\ \mathrm{kW}$.

- a) Welcher Förderdruck $\Delta p$ entspricht 40 m Förderhöhe?
- b) Welche hydraulische Leistung $P_h = \Delta p \cdot Q$ gibt die Pumpe an das Wasser ab? Welchen Wirkungsgrad hat sie?
- c) Was liefern die Affinitätsgesetze bei 1450 min⁻¹ für $Q$, $H$ und $P$?

**2. Der Betriebspunkt.**

1. Öffnen Sie P201 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time** und klicken Sie **Run**.
3. Lesen Sie im Tab **Signals** FI201_PV und PI201_PV ab und rechnen Sie den Förderdruck in die Förderhöhe um.
4. Lassen Sie sich die hydraulische Leistung in kW anzeigen: Rechtsklick in den Plot, **Add trace…**, Ausdruck `(PI201_PV - 1)*FI201_PV/36`.

Warum fördert die Pumpe gerade so viel und nicht mehr?

**3. Drehzahl halbieren.** Setzen Sie P201_N auf 50 %. Lesen Sie Förderstrom, Förderhöhe und Leistung ab und vergleichen Sie mit Aufgabe 1c. Stimmen die Affinitätsgesetze? Wenn nicht ganz: warum?

**4. Drei Wege zu 50 m³/h.** In den Behälter sollen nur noch 50 m³/h fließen (FI202_PV). Stellen Sie das dreimal ein und gehen Sie jedes Mal von den Startwerten aus:

- a) **Drehzahl:** nur P201_N senken.
- b) **Drossel:** P201_N = 100 %, nur FV202_Y schließen.
- c) **Bypass:** P201_N = 100 %, FV202_Y = 100 %, nur FV203_Y öffnen.

Notieren Sie jeweils die Stellung, FI201_PV, die Förderhöhe und die hydraulische Leistung. Tragen Sie die drei Betriebspunkte in ein H-Q-Diagramm wie im Skript ein (Pumpenkennlinien, Anlagenkennlinien).

**5. Wohin geht die Leistung?** Der Behälter bekommt in allen drei Fällen dasselbe. Wo bleibt der Rest der Leistung? Plotten Sie dazu die Leistung, die in der Drossel verloren geht, `(fv202.A.p - fv202.B.p)/1e5*FI202_PV/36`, und überlegen Sie, was im Bypass verloren geht.

**6. Zum Nachdenken.**

- a) Bei der Bypass-Regelung fördert die Pumpe fast das Doppelte ihres Nennstroms. Geht das mit einer wirklichen Pumpe? Sehen Sie sich dazu das Kennlinienblatt der Etanorm im Skript an (Kennlinie, NPSH, Leistung).
- b) Das Modell kennt keinen Wirkungsgrad, nur die hydraulische Leistung. Im Kennlinienblatt der Etanorm braucht die Pumpe bei $Q = 0$ etwa die Hälfte der Leistung wie im Nennpunkt, und die Leistung steigt etwa linear mit dem Förderstrom. Schätzen Sie damit die Wellenleistung der Pumpe aus Aufgabe 1 für die drei Regelungsarten ab. Welche ist am schlechtesten?
- c) Der Behälter steht 10 m höher: Setzen Sie in **Design** bei **tank** den Parameter **Pressure** auf 2 bar. Wie viel fördert die Pumpe jetzt bei 100 % und bei der Drehzahl aus Aufgabe 4a? Warum gelten die Affinitätsgesetze für den Betriebspunkt nicht mehr?
- d) Wofür setzt man die Bypass-Regelung trotzdem ein?

## Hinweise

- Förderhöhe aus Förderdruck: $H = \Delta p/(\rho\,g)$. Das Modell rechnet Wasser mit $\rho = 995{,}6\ \mathrm{kg/m^3}$; 1 bar entspricht 10,24 m.
- Die hydraulische Leistung in kW ist $\Delta p\,[\mathrm{bar}] \cdot Q\,[\mathrm{m^3/h}]/36$, denn $1\ \mathrm{bar} \cdot 1\ \mathrm{m^3/h} = 10^5\ \mathrm{Pa} \cdot \frac{1}{3600}\ \mathrm{m^3/s} = 27{,}8\ \mathrm{W}$.
- P201 hat kein Volumen: Jeder Wert ist sofort stationär. Ziehen Sie die Regler im Diagramm oder tippen Sie die Werte im Tab **Signals**.
- Eine Variable eines Bauteils finden Sie im Baum **Model · Variables** (in **Simulate**) oder durch einen Klick auf das Bauteil in **Real time**: Es öffnet sein Faceplate mit allen Werten, etwa `p201.dP`, den Förderdruck.

## Lösung

??? success "1. Von Hand"
    a) $\Delta p = \rho\,g\,H = 1000\ \mathrm{kg/m^3} \cdot 9{,}81\ \mathrm{m/s^2} \cdot 40\ \mathrm{m} = 3{,}92\ \mathrm{bar}$ (mit dem Wasser des Modells 3,905 bar).

    b) $P_h = 3{,}92 \cdot 10^5\ \mathrm{Pa} \cdot \frac{100}{3600}\ \mathrm{m^3/s} = 10{,}9\ \mathrm{kW}$. Von 22 kW an der Welle kommen 49 % im Wasser an.

    c) Mit $n_2/n_1 = 1/2$: $Q = 50\ \mathrm{m^3/h}$, $H = 40\ \mathrm{m}/4 = 10\ \mathrm{m}$, $P = 22\ \mathrm{kW}/8 = 2{,}75\ \mathrm{kW}$.

??? success "2. Der Betriebspunkt"
    fabelica zeigt FI201_PV = **100,0 m³/h** und PI201_PV = **4,905 bar**: $\Delta p = 3{,}905\ \mathrm{bar}$, $H = 40{,}0\ \mathrm{m}$, $P_h = 10{,}85\ \mathrm{kW}$. Das ist der Nennpunkt des Skripts.

    Die Pumpe kann nur so viel fördern, wie die Anlage bei ihrem Förderdruck durchlässt: Mehr Strom verlangt mehr Druck (Anlagenkennlinie, steigend), die Pumpe liefert bei mehr Strom aber weniger Druck (Pumpenkennlinie, fallend). Der Betriebspunkt ist der einzige Punkt, an dem beide gleich sind. Hier gehen 3,40 bar in der Rohrleitung und 0,51 bar in der offenen Drossel verloren.

??? success "3. Drehzahl halbieren"
    ![Real time: P201 bei der halben Drehzahl, FI201_PV 48,70 m³/h, PI201_PV 1,989 bar, darüber die hydraulische Leistung als Trend](../img/pumpe/02-halbe-drehzahl.png)

    Bei 50 % zeigt fabelica **48,70 m³/h** und PI201_PV = **1,989 bar**: $H = 10{,}13\ \mathrm{m}$, $P_h = 1{,}34\ \mathrm{kW}$. Das ist das 0,123fache von 10,85 kW, fast genau $1/8$. Die Affinitätsgesetze des Skripts (50 m³/h, 10 m) stimmen bis auf 2,6 % im Strom.

    Die Pumpe selbst folgt den Affinitätsgesetzen exakt: Ihr Modell skaliert den Druck mit $n^2$. Der Betriebspunkt liegt aber auf der **Anlagenkennlinie**, und die ist keine genaue Parabel: Bei halbem Strom ist $Re$ in der Rohrleitung halb so groß, $\lambda$ steigt, und das Rohr braucht für 50 m³/h etwas mehr als ein Viertel des Drucks. Das ist die Abweichung durch geänderte Reibungsverluste, die das Skript erwähnt. Mit 51,3 % Drehzahl fließen genau 50 m³/h.

??? success "4. Drei Wege zu 50 m³/h"
    | Regelung | Stellung | FI201_PV (Pumpe) | FI202_PV (Behälter) | PI201_PV | H | $P_h$ |
    |---|---|---|---|---|---|---|
    | Nennpunkt | | 100,0 m³/h | 100,0 m³/h | 4,905 bar | 40,0 m | 10,85 kW |
    | Drehzahl | P201_N = 51,3 % | 50,0 m³/h | 50,0 m³/h | 2,040 bar | 10,65 m | 1,44 kW |
    | Drossel | FV202_Y = 18,5 % | 50,0 m³/h | 50,0 m³/h | 5,637 bar | 47,5 m | 6,45 kW |
    | Bypass | FV203_Y = 58,1 % | 198,3 m³/h | 50,0 m³/h | 2,039 bar | 10,64 m | 5,72 kW |

    ![H-Q-Diagramm: Pumpenkennlinie bei 100 % und 51,3 %, Anlagenkennlinie mit offener und mit angedrosselter Drossel, die Betriebspunkte Nennpunkt, Drehzahl, Drossel und Bypass; daneben die hydraulische Leistung in den vier Fällen](../figures/pumpe/01-kennlinien.png)

    - **Drehzahl:** Die Pumpenkennlinie wandert nach unten, der Betriebspunkt rutscht auf der unveränderten Anlagenkennlinie zu 50 m³/h und 10,6 m.
    - **Drossel:** Die Pumpe bleibt auf ihrer Kennlinie für 100 %. Die Drossel macht die Anlagenkennlinie steiler, bis sie die Pumpenkennlinie bei 50 m³/h schneidet, dort bei 47,5 m.
    - **Bypass:** Die Anlage bleibt unverändert und braucht für 50 m³/h wieder 10,6 m. Damit die Pumpe so wenig Druck macht, muss sie weit rechts auf ihrer Kennlinie laufen: 198 m³/h, von denen 148 m³/h im Kreis über FV203 zurückfließen.

??? success "5. Wohin geht die Leistung?"
    Der Behälter bekommt in allen drei Fällen 50 m³/h über dieselbe Rohrleitung, die dafür **1,27 kW** braucht. Der Rest geht in Ventilen verloren (Werte aus den Läufen von Aufgabe 4):

    | Regelung | Rohrleitung | Drossel FV202 | Bypass FV203 | Pumpe gesamt |
    |---|---|---|---|---|
    | Drehzahl | 1,27 kW | 0,18 kW (offen) | – | 1,44 kW |
    | Drossel | 1,27 kW | 5,18 kW | – | 6,45 kW |
    | Bypass | 1,27 kW | 0,18 kW (offen) | 4,28 kW | 5,72 kW |

    Bei der Drossel vernichtet das Ventil den Überdruck der Pumpe, beim Bypass fördert die Pumpe 148 m³/h im Kreis. Nur die Drehzahlregelung gibt der Pumpe genau den Druck und den Strom, den die Anlage braucht.

??? success "6. Zum Nachdenken"
    a) Nein. Im Kennlinienblatt endet die Kennlinie für 2100 min⁻¹ bei etwa 28 m³/h, und der NPSH-Wert steigt schon ab etwa 24 m³/h steil an: Weiter rechts kavitiert die Pumpe, der Wirkungsgrad fällt, und der Motor wird überlastet. Eine Pumpe mit 100 m³/h im Nennpunkt hat bei 198 m³/h keine Kennlinie mehr. Das quadratische Modell der Pumpe rechnet über das Ende der wirklichen Kennlinie hinaus.

    b) Mit $P_W \approx 22\ \mathrm{kW} \cdot (0{,}5 + 0{,}5 \cdot Q/100\ \mathrm{m^3/h})$ bei voller Drehzahl und den Förderströmen aus Aufgabe 4 (eine Schätzung, nicht aus dem Modell):

    - Drossel, 50 m³/h: $22 \cdot 0{,}75 = 16{,}5\ \mathrm{kW}$;
    - Bypass, 198 m³/h: $22 \cdot 1{,}49 = 32{,}8\ \mathrm{kW}$, mehr als im Nennpunkt;
    - Drehzahl: Der Betriebspunkt liegt fast auf der Affinitätsparabel des Nennpunkts, der Wirkungsgrad bleibt etwa gleich: $22 \cdot 0{,}513^3 = 3{,}0\ \mathrm{kW}$.

    An der Welle ist die Bypass-Regelung bei einer Radialpumpe also die schlechteste, obwohl ihre hydraulische Leistung etwas kleiner ist als die der Drossel: Die Leistungsaufnahme einer Radialpumpe steigt mit dem Förderstrom.

    c) Mit dem Behälter bei 2 bar zeigt fabelica bei 100 % **88,9 m³/h** und bei 51,3 % nur noch **22,6 m³/h** statt 50. Die Anlagenkennlinie beginnt jetzt bei $H_\text{stat} = 10{,}2\ \mathrm{m}$ und geht nicht mehr durch den Ursprung. Die Affinitätsgesetze verschieben einen Punkt der Pumpe entlang einer Parabel durch den Ursprung ($H \sim Q^2$); der neue Betriebspunkt liegt aber auf der Anlagenkennlinie. Bei halber Drehzahl schafft die Pumpe gegen den geschlossenen Schieber nur 12,5 m, kaum mehr als die statische Höhe.

    d) Wie im Skript: um einen Mindeststrom durch die Pumpe zu sichern (Teillast, instabile Kennlinien, Erwärmung bei geschlossenem Schieber) und bei Axialpumpen, deren Leistungsaufnahme mit sinkendem Förderstrom steigt. Dort ist der Bypass sparsamer als die Drossel.
