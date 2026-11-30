# PT1-Glied am Behälter: linear oder nicht?

**Skript:** Regelungstechnik, *Übertragungsglieder: PT1-Übertragungsglied* und *Abweichungsgrößen, Normierung und Notation* · **Modell:** [L101.mo](../models/L101.mo) · **Dauer:** etwa 45 Minuten

Ein Behälter mit freiem Ablauf ist das Standardbeispiel für ein PT1-Glied. Das Skript linearisiert ihn um einen Arbeitspunkt und erhält eine lineare Differentialgleichung erster Ordnung mit einer Zeitkonstanten $T$ und einer Verstärkung $K$. Der Behälter selbst ist aber nicht linear: Sein Ablauf wächst mit der Wurzel des Füllstands. In dieser Übung vergleichen Sie beide. Sie sehen, wie gut das PT1 kleine Sprünge beschreibt und wie es bei großen versagt. Außerdem sehen Sie, dass $T$ und $K$ vom Arbeitspunkt abhängen.

## Die Anlage

![Das Modell L101: links der Zulauf feed mit dem Eingang FZU101 in den Boden des Behälters tank, vom Boden der Ablauf über die Messstelle fm102 mit der Durchflussanzeige FI und das Handventil hv102 zum Abfluss sink; am Behälter die Füllstandsanzeige LI mit dem Ausgang LI101_PV](../img/pt1-behaelter/01-anlage.png)

- **feed** speist Wasser von 20 °C mit dem Massenstrom FZU101 in den Behälter. Der Zulauf hängt also nicht vom Füllstand ab, wie $\dot V_{zu}$ im Skript.
- **tank** ist 2 m hoch und hat 1 m² Querschnitt. Zu- und Ablauf liegen am Boden. Ab 1,9 m läuft er über.
- **hv102** ist ein Handventil mit $K_{vs} = 40\ \mathrm{m^3/h}$ und linearer Kennlinie, zu 80 % offen. Es entspricht der Drossel im Skript: Der Ablauf zum Abfluss bei 1 bar entsteht allein durch den hydrostatischen Druck $\rho g H$.
- **fm102** misst den Ablauf, **lt101** den Füllstand.

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| FZU101 | Zulauf in kg/s | 2,727 kg/s |
| HV102_Y | Stellung des Ablaufventils in % | 80 % |

Ausgänge: LI101_PV (Füllstand in m), FI102_PV (Ablauf in kg/s).

Mit den Startwerten ist der Behälter im Ruhezustand: Bei 1 m Füllstand fließen 2,727 kg/s zu und ab. Die Dichte des Wassers ist im Modell $\rho = 995{,}6\ \mathrm{kg/m^3}$.

Der Zulauf ist mit einem Analysepunkt **u** markiert, die Füllstandsmessung mit **y**. Im Tab **Linear analysis** ist der Kanal vom Zulauf zum Füllstand damit schon eingerichtet.

## Aufgaben

**1. Von Hand linearisieren.** Der Behälter mit Querschnitt $A$ gehorcht

$$A\,\dot H = \dot V_{zu} - \dot V_{ab}, \qquad \dot V_{ab} = c\,\sqrt{H}$$

mit einer Konstanten $c$, in der Ventil, Dichte und Erdbeschleunigung stecken (im Skript: $c = c_0\sqrt{\rho g}$).

- a) Entwickeln Sie $\dot V_{ab}$ um den Arbeitspunkt $(\bar H, \overline{\dot V})$ in eine Taylorreihe bis zum linearen Glied. Schreiben Sie die Steigung nur mit $\bar H$ und $\overline{\dot V}$, ohne $c$.
- b) Bringen Sie die linearisierte Gleichung auf die Form $T\,\dot{\tilde H} + \tilde H = K\,\widetilde{\dot V}_{zu}$. Wie hängen $T$ und $K$ von $A$, $\bar H$ und $\overline{\dot V}$ ab?
- c) Rechnen Sie $T$ und $K$ für den Ruhezustand von L101 aus: $A = 1\ \mathrm{m^2}$, $\bar H = 1\ \mathrm{m}$, $\bar{\dot m} = 2{,}727\ \mathrm{kg/s}$. Geben Sie $K$ in m pro kg/s an.
- d) Normieren Sie wie im Skript, und zwar auf den Arbeitspunkt: $H^* = \tilde H/\bar H$, $\dot V^* = \widetilde{\dot V}_{zu}/\overline{\dot V}$. Wie groß ist die normierte Verstärkung $K^*$? Hängt sie vom Arbeitspunkt ab?

**2. Der Ruhezustand.** Öffnen Sie L101 und klicken Sie in **Simulate** auf **Run**. Bleibt der Füllstand bei 1 m? Was zeigt FI102_PV?

**3. Ein kleiner Sprung.**

1. Wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 50× und klicken Sie **Run**.
2. Setzen Sie im Tab **Signals** FZU101 auf 3,0 kg/s, also 10 % mehr.
3. Lesen Sie den neuen Füllstand ab, wenn er sich nicht mehr ändert, und die Zeit, nach der er 63 % seines Wegs zurückgelegt hat.

Vergleichen Sie mit dem PT1 aus Aufgabe 1c: Endwert $1 + K\,\Delta\dot m$ und Zeitkonstante $T$.

**4. Zwei große Sprünge.** Sagen Sie zuerst mit dem PT1 aus Aufgabe 1c voraus, wo der Füllstand landet, und simulieren Sie dann:

- a) FZU101 halbiert, von 2,727 auf 1,3635 kg/s;
- b) FZU101 um 40 % erhöht, auf 3,818 kg/s.

Starten Sie dazu jeweils einen neuen Lauf, damit der Behälter wieder bei 1 m beginnt.

**5. Linearisieren an mehreren Arbeitspunkten.**

1. Starten Sie einen Lauf in **Real time**. Öffnen Sie den Tab **Linear analysis**.
2. Setzen Sie FZU101 auf 1,3635 kg/s und klicken Sie unter **Linearize at** auf **steady state**. fabelica sucht den Ruhezustand zu diesem Zulauf, ohne dass Sie warten müssen, und linearisiert dort.
3. Wiederholen Sie das für 1,928, 2,727 und 3,34 kg/s.
4. Lesen Sie für jeden Arbeitspunkt die Zeitkonstante im Tab **Modes** ab (der Mode, den `tank.vessel.V` trägt) und die Verstärkung im Tab **Step**. Den Füllstand im Arbeitspunkt rechnen Sie aus $K$ zurück oder lesen ihn in einem Lauf ab.

Tragen Sie $T$ über $\bar H$ auf. Welches Gesetz erkennen Sie? Wo liegen die Knickfrequenzen im Tab **Bode**?

**6. Zum Nachdenken.**

- a) Beim Sprung nach oben (Aufgabe 3) braucht der Behälter für 63 % länger als $T$, beim halbierten Zulauf (Aufgabe 4a) kürzer. Erklären Sie das mit dem Ergebnis von Aufgabe 5.
- b) Das PT1 aus 1 m hält den Sprung um +40 % für sicher. Was sagen Sie einem Kollegen, der eine Überfüllsicherung mit dem linearen Modell auslegt?
- c) **Modes** zeigt einen zweiten Mode mit genau der halben Zeitkonstante, getragen von `tank.vessel.medium.T`. Was ist das, und warum taucht er in der Sprungantwort des Füllstands nicht auf?
- d) Sie öffnen HV102 ganz (HV102_Y = 100 %) bei gleichem Zulauf. Wird der Behälter schneller oder langsamer? Schätzen Sie $T$ ab, bevor Sie linearisieren.
- e) Ein Füllstandsregler, der den Zulauf stellt, soll zwischen 0,25 m und 1,5 m gut arbeiten. Muss er sich an den Füllstand anpassen? Rechnen Sie $K/T$ für die Arbeitspunkte aus Aufgabe 5 aus, und sehen Sie sich die Bode-Diagramme oberhalb der Knickfrequenzen an.

## Hinweise

- **steady state** hält die Eingänge fest, wie sie in **Signals** stehen. Ändern Sie FZU101 vor dem Klick, nicht danach.
- Die Zeit, nach der der Füllstand 63 % erreicht, lesen Sie am besten im Plot mit den Cursorn ab: ein Klick setzt A, ein Klick mit ++shift++ setzt B.
- Massenstrom und Volumenstrom: $\dot V = \dot m/\rho$. Mit $\rho = 995{,}6\ \mathrm{kg/m^3}$ sind 2,727 kg/s gleich $2{,}739 \cdot 10^{-3}\ \mathrm{m^3/s}$ oder 9,86 m³/h.
- Der Ablauf hängt nicht nur am Ventil: Auch der Anschlussstutzen des Behälters hat einen kleinen Druckverlust. Er wächst ebenfalls mit dem Quadrat des Durchflusses, das Wurzelgesetz bleibt also gültig.

## Lösung

??? success "1. Von Hand linearisieren"
    a) Die Taylorreihe bis zum linearen Glied:

    $$\dot V_{ab} \approx c\sqrt{\bar H} + \frac{c}{2\sqrt{\bar H}}\,\tilde H = \overline{\dot V} + \frac{\overline{\dot V}}{2\bar H}\,\tilde H$$

    Die Steigung ist der Ablauf im Arbeitspunkt geteilt durch den doppelten Füllstand.

    b) In Abweichungsgrößen wird die Bilanz zu $A\,\dot{\tilde H} = \widetilde{\dot V}_{zu} - \frac{\overline{\dot V}}{2\bar H}\tilde H$. Mit $\frac{2\bar H}{\overline{\dot V}}$ multipliziert:

    $$\underbrace{\frac{2A\bar H}{\overline{\dot V}}}_{T}\,\dot{\tilde H} + \tilde H = \underbrace{\frac{2\bar H}{\overline{\dot V}}}_{K}\,\widetilde{\dot V}_{zu}$$

    $T$ ist die doppelte Verweilzeit $V/\dot V$ des Behälters. Beide, $T$ und $K$, wachsen mit dem Füllstand.

    c) Mit dem Massenstrom $\bar{\dot m} = \rho\,\overline{\dot V}$:

    $$T = \frac{2\rho A\bar H}{\bar{\dot m}} = \frac{2 \cdot 995{,}6\ \mathrm{kg/m^3} \cdot 1\ \mathrm{m^2} \cdot 1\ \mathrm{m}}{2{,}727\ \mathrm{kg/s}} = 730\ \mathrm{s}, \qquad K = \frac{2\bar H}{\bar{\dot m}} = \frac{2\ \mathrm{m}}{2{,}727\ \mathrm{kg/s}} = 0{,}733\ \frac{\mathrm{m}}{\mathrm{kg/s}}$$

    d) $\tilde H = K\,\widetilde{\dot V}_{zu}$ im Beharrungszustand, also

    $$K^* = \frac{\tilde H/\bar H}{\widetilde{\dot V}_{zu}/\overline{\dot V}} = K\,\frac{\overline{\dot V}}{\bar H} = 2$$

    an jedem Arbeitspunkt: 1 % mehr Zulauf gibt 2 % mehr Füllstand. Die Normierung auf den Arbeitspunkt macht die Verstärkung unabhängig von ihm; die Zeitkonstante bleibt es nicht.

??? success "2. Der Ruhezustand"
    Der Füllstand bleibt bei 1,00 m, FI102_PV zeigt 2,727 kg/s, so viel wie zufließt.

??? success "3. Ein kleiner Sprung"
    ![Der Sprung in Simulate: FZU101 springt bei 100 s von 2,727 auf 3,0 kg/s; der Füllstand steigt von 1,00 m auf 1,21 m, der Ablauf auf 3,0 kg/s](../img/pt1-behaelter/02-sprung.png)

    Der Füllstand steigt auf **1,210 m**. 63 % des Wegs, 1,133 m, erreicht er **779 s** nach dem Sprung.

    Das PT1 aus Aufgabe 1c sagt $1 + 0{,}733 \cdot 0{,}273 = 1{,}200\ \mathrm{m}$ und $T = 730\ \mathrm{s}$ voraus. Der Endwert liegt also 1 cm daneben, 5 % der Änderung, und der Behälter ist 7 % langsamer. Beides hat denselben Grund: Bei 1,1 m, in der Mitte des Wegs, ist der Behälter bereits träger und verstärkt stärker als bei 1 m (Aufgabe 5).

??? success "4. Zwei große Sprünge"
    ![Füllstand über der Zeit nach drei Sprüngen des Zulaufs ab 1 m: durchgezogen der Behälter, gestrichelt das PT1 aus 1 m. Bei +10 % liegen beide fast aufeinander; bei −50 % fällt das PT1 auf 0 m, der Behälter nur auf 0,25 m; bei +40 % bleibt das PT1 bei 1,80 m, der Behälter läuft bei 1,90 m über](../figures/pt1-behaelter/sprung.png)

    | Sprung | PT1 aus 1 m sagt | Behälter erreicht |
    |---|---|---|
    | +10 %, 3,0 kg/s | 1,200 m | 1,210 m |
    | −50 %, 1,3635 kg/s | $1 - 0{,}733 \cdot 1{,}364 = 0{,}000\ \mathrm{m}$, leer | 0,251 m |
    | +40 %, 3,818 kg/s | $1 + 0{,}733 \cdot 1{,}091 = 1{,}80\ \mathrm{m}$ | läuft über: 1,90 m, 0,057 kg/s gehen über den Rand |

    Der Behälter selbst endet dort, wo $c\sqrt{H}$ den neuen Zulauf abführt: $H = \bar H\,(\dot m/\bar{\dot m})^2$, also $0{,}5^2 = 0{,}25$ m und $1{,}4^2 = 1{,}96$ m, mehr als der Überlauf bei 1,9 m. Das PT1 rechnet mit der Steigung des Ablaufs bei 1 m. Unter 1 m ist die Kennlinie $\dot m(H)$ steiler: Schon ein kleinerer Abfall senkt den Ablauf genug, der Behälter fällt weniger tief. Über 1 m ist sie flacher, und er muss höher steigen.

    Beim halbierten Zulauf sind 63 % des Wegs nach **491 s** erreicht, schneller als $T = 730\ \mathrm{s}$.

??? success "5. Linearisieren an mehreren Arbeitspunkten"
    ![Linear analysis: drei Arbeitspunkte im Bode-Diagramm übereinander, Zulauf FZU101 zum Füllstand; je höher der Füllstand, desto größer die Verstärkung und desto tiefer die Knickfrequenz](../img/pt1-behaelter/03-bode.png)

    | FZU101 in kg/s | $\bar H$ in m | $T$ in s | $K$ in m/(kg/s) | $T/\sqrt{\bar H}$ in $\mathrm{s/\sqrt{m}}$ | $K^* = K\,\bar{\dot m}/\bar H$ |
    |---|---|---|---|---|---|
    | 1,3635 | 0,251 | 365 | 0,366 | 728 | 1,99 |
    | 1,928 | 0,501 | 516 | 0,518 | 729 | 2,00 |
    | 2,727 | 1,000 | 729 | 0,732 | 729 | 2,00 |
    | 3,34 | 1,500 | 893 | 0,897 | 729 | 2,00 |

    $T$ wächst mit der Wurzel des Füllstands, $T = 729\ \mathrm{s} \cdot \sqrt{\bar H/1\ \mathrm{m}}$; zwischen 0,25 m und 1,5 m ändert sie sich um den Faktor 2,4. Bei 1 m stimmt fabelica mit Aufgabe 1c auf 0,1 % überein. Die normierte Verstärkung ist überall 2, wie in Aufgabe 1d.

    ![Die Zeitkonstante T über dem Füllstand im Arbeitspunkt: die vier Punkte aus fabelica liegen auf der Kurve 729 s mal Wurzel aus H](../figures/pt1-behaelter/zeitkonstante.png)

    Im Bode-Diagramm liegt die Knickfrequenz bei $\omega_0 = 1/T$: $2{,}7 \cdot 10^{-3}$ rad/s bei 0,25 m, $1{,}4 \cdot 10^{-3}$ rad/s bei 1 m und $1{,}1 \cdot 10^{-3}$ rad/s bei 1,5 m. Bei tiefen Frequenzen ist der Betrag $20\lg K$: −8,7 dB, −2,7 dB und −0,9 dB.

    ![Linear analysis, Tab Step: die Sprungantworten des linearen Modells an den drei Arbeitspunkten, Endwerte 0,37, 0,73 und 0,90 m pro kg/s](../img/pt1-behaelter/04-sprung-linear.png)

??? success "6. Zum Nachdenken"
    a) Beim Sprung nach oben läuft der Behälter in Füllstände, an denen $T$ größer ist: er wird unterwegs träger, 779 s statt 730 s. Beim halbierten Zulauf läuft er hinunter bis 0,25 m, wo $T$ nur noch 365 s ist: 491 s.

    b) Ein lineares Modell gilt nur in der Nähe seines Arbeitspunkts. Für eine Grenzwertbetrachtung (Überfüllen, Leerlaufen) muss man mit der nichtlinearen Bilanz rechnen, hier $H = \bar H\,(\dot m/\bar{\dot m})^2$, oder die Anlage simulieren. Das PT1 sagt 1,80 m voraus, 10 cm unter dem Überlauf. Ohne Überlauf stiege der Behälter auf 1,96 m, 16 cm höher: Die Reserve, die das lineare Modell verspricht, gibt es nicht.

    c) ![Linear analysis, Tab Modes: zwei Moden, der langsamere mit 729 s getragen von tank.vessel.V, der schnellere mit 365 s von tank.vessel.medium.T](../img/pt1-behaelter/05-modes.png)

    Der zweite Zustand ist die Temperatur des Wassers im Behälter. Wie sie sich nach einer Änderung der Zulauftemperatur einstellt, bestimmt die Verweilzeit $V/\dot V = \rho A\bar H/\bar{\dot m} = 365\ \mathrm{s}$; das ist genau $T/2$ aus Aufgabe 1b. Der Füllstand hängt bei konstanter Dichte nicht von der Temperatur ab. Im Kanal vom Zulauf zum Füllstand kommt dieser Mode deshalb nicht vor, weder in Bode noch in Step.

    d) Schneller. Bei gleichem Zulauf sinkt der Füllstand, denn $c$ wächst mit dem $K_v$ des Ventils: $\bar H = (0{,}8)^2 \cdot 1\ \mathrm{m} = 0{,}64\ \mathrm{m}$. Da $T = 2\rho A\bar H/\bar{\dot m}$, fällt $T$ im selben Verhältnis auf etwa $0{,}64 \cdot 730\ \mathrm{s} = 467\ \mathrm{s}$. fabelica: $\bar H = 0{,}652\ \mathrm{m}$ und $T = 475\ \mathrm{s}$. Der Anschlussstutzen des Behälters bremst den Ablauf etwas mit; sein Anteil wird bei offenem Ventil größer, deshalb nicht ganz 0,64 m.

    e) $K$ und $T$ wachsen beide mit dem Füllstand, ihr Verhältnis nicht:

    $$\frac{K}{T} = \frac{2\bar H/\bar{\dot m}}{2\rho A\bar H/\bar{\dot m}} = \frac{1}{\rho A} = 1{,}004 \cdot 10^{-3}\ \frac{\mathrm{m/s}}{\mathrm{kg/s}}$$

    fabelica gibt an allen vier Arbeitspunkten $1{,}004 \cdot 10^{-3}$ (etwa $0{,}3664/364{,}8$ und $0{,}8969/892{,}9$). Oberhalb der Knickfrequenz ist $G(s) \approx K/(Ts)$, ein Integrator, und der hängt nur vom Querschnitt ab: Im Bode-Diagramm fallen die drei Kurven dort zusammen. Ein Regler, dessen Durchtrittsfrequenz deutlich über $1/T$ liegt, sieht also an jedem Füllstand dieselbe Strecke und muss sich nicht anpassen. Die Übung [Reglerauslegung](reglerauslegung.md) zeigt das an einem geregelten Behälter. Anders ist es bei einem langsamen Regler mit Durchtritt nahe $1/T$, und anders, wenn der Regler den Ablauf stellt: Dann ändert sich die Verstärkung des Ventils mit $\sqrt{H}$.
