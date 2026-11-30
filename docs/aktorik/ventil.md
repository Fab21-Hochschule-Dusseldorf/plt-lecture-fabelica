# Ventil und Anlagenkennlinie

**Skript:** Aktorik, *Auslegung von Rohrdurchmessern*, *Druckverlust in Rohrleitungen* und *Armaturen: Regelventile* (Kvs-Wert, Ventilautorität, Fließzahl $F_L$, Auswahl des Kvs-Werts) · **Modell:** [V201.mo](../models/V201.mo), Lösung der Betriebskennlinie [V201K.mo](../models/V201K.mo) · **Dauer:** etwa 90 Minuten

Ein Regelventil am Ende einer langen Rohrleitung: Im Skript legen Sie Rohr und Ventil von Hand aus und berechnen die Anlagenkennlinie. Hier fließt das Wasser wirklich, und zwar mit einem Rohrreibungsbeiwert, der von der Reynoldszahl abhängt. Sie sehen, wie viel vom Druck das Ventil tatsächlich bekommt, wie sich die Kennlinie des Ventils in der Anlage verbiegt und warum ein zu großes Ventil schlecht regelt.

## Die Anlage

![Das Modell V201: links die Quelle src mit 4 bar, die Rohrleitung pipe, die Messstelle fm201 mit dem Durchfluss FI201 und dem Druck PI201 darüber, das Regelventil FV201 mit seinem Eingang FV201_Y und rechts der Abfluss sink bei 1 bar](../img/ventil/01-anlage.png)

- **src** liefert Wasser von 20 °C mit 4 bar, **sink** nimmt es bei 1 bar ab. Über der Anlage liegen also $p_\text{ges} = 3\ \mathrm{bar}$, wie im Skript.
- **pipe** ist die Rohrleitung aus neuem, gezogenem Stahlrohr: $l = 150\ \mathrm{m}$, $d_i = 40\ \mathrm{mm}$, Rauheit $k = 0{,}006\ \mathrm{mm}$. Ihr Druckverlust folgt aus $\lambda$ (Modelica.Fluid, nach Colebrook), Länge und Durchmesser.
- **fm201** misst Durchfluss und Druck zwischen Rohr und Ventil.
- **FV201** ist ein Regelventil mit linearer Kennlinie und $K_{vs} = 20\ \mathrm{m^3/h}$, wie im Skript. Es rechnet $Q = K_v\sqrt{\Delta p_V \cdot 1000/\rho}$ mit $Q$ in m³/h und $\Delta p_V$ in bar.

Eingang (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| FV201_Y | Stellung des Regelventils FV201 in % | 100 % |

Ausgänge: FI201_PV (Durchfluss in m³/h) und PI201_PV (Druck vor dem Ventil in bar, absolut). Daraus folgen $\Delta p_R = 4\ \mathrm{bar} - \text{PI201\_PV}$ über dem Rohr und $\Delta p_V = \text{PI201\_PV} - 1\ \mathrm{bar}$ über dem Ventil.

## Aufgaben

**1. Rohrdurchmesser.** Durch die Anlage sollen höchstens $Q = 10\ \mathrm{m^3/h}$ Wasser von 20 °C fließen; $\rho = 1000\ \mathrm{kg/m^3}$, $\mu = 1{,}002 \cdot 10^{-3}\ \mathrm{Pa\,s}$.

- a) Welcher Durchmesser ergibt $Re = 100\,000$?
- b) Das Skript rechnet für den Druckverlust mit einem Rohr von $d_i = 40\ \mathrm{mm}$ weiter. Welche Geschwindigkeit und welche Reynoldszahl hat die Strömung darin bei 10 m³/h?
- c) Bis zu welchem Durchfluss bleibt die Strömung in diesem Rohr sicher turbulent ($Re > 4000$)?

**2. Druckverlust der Rohrleitung.** Berechnen Sie für das Rohr aus Aufgabe 1 mit der Formel von Nikuradse für hydraulisch raue Rohre

$$\frac{1}{\sqrt{\lambda}} = -2\log_{10}\left(\frac{k}{3{,}71\,d_i}\right)$$

den Rohrreibungsbeiwert $\lambda$, den Widerstand $R$ in $\Delta p = R\,Q^2$ (in bar/(m³/h)²) und den Druckverlust bei 10 m³/h.

**3. Anlagenkennlinie mit Kvs 20.** Das Skript wählt für diese Leitung ein Ventil mit $K_{vs} = 20\ \mathrm{m^3/h}$.

- a) Stellen Sie die Anlagenkennlinie $p_\text{ges}(Q)$ für Rohr und Ventil in Reihe auf.
- b) Welche Funktion $Q(k_V)$ ergibt sich bei $p_\text{ges} = 3\ \mathrm{bar}$?
- c) Welcher Durchfluss stellt sich bei $k_V = K_{vs}$ ein?
- d) Wie groß sind dann die Druckverluste in der Rohrleitung und im Ventil?
- e) Wie groß ist die Ventilautorität $\alpha = \Delta p_V / (\Delta p_V + \Delta p_R)$?

**4. In fabelica nachrechnen.**

1. Öffnen Sie V201 mit **File › Open…**.
2. Wechseln Sie oben auf **Real time** und klicken Sie **Run**.
3. Lesen Sie bei FV201_Y = 100 % im Tab **Signals** FI201_PV und PI201_PV ab.
4. Berechnen Sie daraus $\Delta p_R$, $\Delta p_V$ und $\alpha$.
5. Setzen Sie FV201_Y auf 25, 50 und 75 %. Bei linearer Kennlinie ist $k_V = K_{vs} \cdot y$; vergleichen Sie den Durchfluss mit Ihrer Funktion $Q(k_V)$ aus Aufgabe 3b.

Stimmen die Werte mit der Rechnung überein?

**5. Warum weniger Durchfluss?** Die Simulation liefert weniger, als Sie gerechnet haben. Berechnen Sie aus den Werten bei 100 % die Strömungsgeschwindigkeit, die Reynoldszahl und den Rohrreibungsbeiwert $\lambda = 2\,d_i\,\Delta p_R / (l\,\rho\,v^2)$, den das Modell tatsächlich hat. Suchen Sie den Punkt ($Re$, $k/d_i$) im Moody-Diagramm des Skripts. Gilt dort die Formel von Nikuradse?

**6. Ventil auswählen.** Gehen Sie die sechs Schritte des Skripts zur Auswahl des Kvs-Werts durch: $Q_{\max} = 10\ \mathrm{m^3/h}$, über der Anlage 3 bar, der Druckverlust des Rohrs aus Aufgabe 2.

1. Welcher $k_v$ ist nötig, welchen $K_{vs}$ wählen Sie aus der Tabelle des Skripts (Baureihe BOA-CVE)? Welche Ventilautorität erwarten Sie?
2. Prüfen Sie Ihre Wahl in fabelica: Wechseln Sie in **Design**, klicken Sie FV201 an und setzen Sie rechts unter **Parameters** den Wert **Kvs**. Lesen Sie in **Real time** bei 100 % Durchfluss und Druck ab. Reicht der Durchfluss, und wie groß ist $\alpha$ jetzt?
3. Das Skript verlangt eine Ventilautorität von mindestens 0,3. Warum ist $K_{vs} = 20$ hier ungünstig?

**7. Betriebskennlinie.** Wie hängt der Durchfluss in der Anlage von der Stellung ab, für ein lineares und ein gleichprozentiges Ventil, bei kleiner und bei großer Ventilautorität?

1. Wechseln Sie in **Design** und löschen Sie den Eingang FV201_Y.
2. Platzieren Sie mit einem Doppelklick ins Diagramm eine `Ramp` (Modelica.Blocks.Sources.Ramp) mit `height = 100` und `duration = 100` und verbinden Sie ihren Ausgang `y` mit der Stellung von FV201.
3. Klicken Sie ins Leere und setzen Sie rechts **StopTime** auf 100. Die Zeit in s ist jetzt die Stellung in %.
4. Klicken Sie **Run**. In **Simulate** erscheint FI201_PV über der Zeit.
5. Wiederholen Sie das mit **Characteristic** = *EqualPercentage* und mit $K_{vs}$ = 12 und 6,5.

Die fertige Lösung ist [V201K.mo](../models/V201K.mo): zwei gleiche Leitungen, oben linear, unten gleichprozentig. Welche Kennlinie wählen Sie bei kleiner Ventilautorität, damit ein Regler über den ganzen Hub etwa dieselbe Verstärkung $\mathrm{d}Q/\mathrm{d}y$ sieht?

**8. Linearisierung im CFC.** Das Skript sucht eine Funktion $x(Q)$, die aus dem Solldurchfluss die Stellung $x$ (0 bis 1) des Ventils mit $K_{vs} = 20$ berechnet, damit ein Regler eine lineare Strecke sieht.

- a) Leiten Sie $x(Q)$ aus Aufgabe 3 ab.
- b) Berechnen Sie $x$ für 5 und 10 m³/h und stellen Sie FV201_Y in V201 (wieder mit dem Eingang) auf diese Werte. Welcher Durchfluss stellt sich ein?
- c) Wie bekommen Sie eine Linearisierung, die zu der Anlage passt?

**9. Kavitation.** Wasser von 20 °C hat einen Dampfdruck von $p_D = 0{,}023\ \mathrm{bar}$; FV201 habe $F_L = 0{,}85$.

- a) Wie groß ist $\Delta p_\text{krit} = F_L^2\,(p_1 - p_D)$ bei voll offenem Ventil ($p_1$ = PI201_PV) und bei fast geschlossenem Ventil?
- b) Unterhalb welcher Stellung und welchen Durchflusses droht Kavitation? Lesen Sie es in fabelica ab, wo $\Delta p_V = \Delta p_\text{krit}$ wird.
- c) Warum zeigt die Simulation davon nichts? Was können Sie an der Anlage ändern?

**10. Zum Nachdenken.**

- a) Mit welchem Rohrdurchmesser erreichen Sie 10 m³/h mit einer Ventilautorität im empfohlenen Bereich 0,5 bis 0,7? Probieren Sie es in fabelica (**Diameter** von pipe).
- b) FV201 speist einen Behälter. In welche Stellung soll es bei Ausfall der Hilfsenergie fahren? Mit welchem Antrieb erreichen Sie das am einfachsten?
- c) Elektrische Antriebe brauchen laut Skript 20 bis 300 s für den ganzen Hub. Was bedeutet das für einen Durchflussregelkreis, dessen Strecke (wie hier) praktisch keine Verzögerung hat?

## Hinweise

- Drücke in fabelica sind absolut. Der Abfluss liegt bei 1 bar, der Vordruck bei 4 bar.
- Das Modell rechnet Wasser mit $\rho = 995{,}6\ \mathrm{kg/m^3}$ und $\mu = 1{,}0 \cdot 10^{-3}\ \mathrm{Pa\,s}$, das Skript mit 1000 kg/m³ und $1{,}002 \cdot 10^{-3}\ \mathrm{Pa\,s}$. Der Unterschied macht weniger als 1 % aus.
- V201 hat kein Volumen: Jeder Wert ist sofort stationär, Sie brauchen kein **Pacing**.
- Wie FV201 seinen $k_V$ aus der Stellung bildet, zeigt die Bibliothek: FV201 anklicken, rechts **Open class ↗**. Die gleichprozentige Kennlinie hat das Stellverhältnis 50: $k_V/K_{vs} = 50^{\,y-1}$.

## Lösung

??? success "1. Rohrdurchmesser"
    a) Mit $v = 4Q/(\pi D^2)$ wird $Re = \rho v D/\mu = 4\rho Q/(\pi\mu D)$, also

    $$D = \frac{4\rho Q}{\pi\,\mu\,Re} = \frac{4 \cdot 1000\ \mathrm{kg/m^3} \cdot 2{,}778 \cdot 10^{-3}\ \mathrm{m^3/s}}{\pi \cdot 1{,}002 \cdot 10^{-3}\ \mathrm{Pa\,s} \cdot 10^5} = 35{,}3\ \mathrm{mm}$$

    Jedes Rohr mit mindestens diesem Innendurchmesser hält $Re \le 10^5$ ein; das Skript rechnet den Druckverlust mit $d_i = 40\ \mathrm{mm}$.

    b) In $d_i = 40\ \mathrm{mm}$: $v = 2{,}21\ \mathrm{m/s}$ (im wirtschaftlichen Bereich 1 bis 3 m/s) und $Re = 88\,200$.

    c) $Re$ ist proportional zu $Q$: $Q_{\min} = 10\ \mathrm{m^3/h} \cdot 4000/88\,200 = 0{,}45\ \mathrm{m^3/h}$.

??? success "2. Druckverlust der Rohrleitung"
    $$\frac{1}{\sqrt{\lambda}} = -2\log_{10}\frac{0{,}006}{3{,}71 \cdot 40} = 8{,}787 \quad\Rightarrow\quad \lambda = 0{,}01295$$

    $$R = \frac{8\,\lambda\,l\,\rho}{\pi^2 d_i^5} = \frac{8 \cdot 0{,}01295 \cdot 150\ \mathrm{m} \cdot 1000\ \mathrm{kg/m^3}}{\pi^2 \cdot (0{,}04\ \mathrm{m})^5} = 1{,}538 \cdot 10^{10}\ \frac{\mathrm{Pa}}{(\mathrm{m^3/s})^2} = 0{,}01187\ \frac{\mathrm{bar}}{(\mathrm{m^3/h})^2}$$

    Bei 10 m³/h: $\Delta p_R = 0{,}01187 \cdot 10^2\ \mathrm{bar} = 1{,}19\ \mathrm{bar}$.

??? success "3. Anlagenkennlinie mit Kvs 20"
    a) Das Ventil braucht $\Delta p_V = (Q/k_V)^2$ (bar, m³/h, Wasser), das Rohr $R\,Q^2$. In Reihe addieren sich die Druckverluste:

    $$p_\text{ges}(Q) = \left(\frac{1}{k_V^2} + R\right) Q^2$$

    b) Nach $Q$ aufgelöst, mit $p_\text{ges} = 3\ \mathrm{bar}$:

    $$Q(k_V) = \sqrt{\frac{3\ \mathrm{bar}}{1/k_V^2 + 0{,}01187\ \mathrm{bar/(m^3/h)^2}}}$$

    c) $Q(20) = 14{,}45\ \mathrm{m^3/h}$.

    d) $\Delta p_R = 0{,}01187 \cdot 14{,}45^2 = 2{,}48\ \mathrm{bar}$, $\Delta p_V = (14{,}45/20)^2 = 0{,}52\ \mathrm{bar}$.

    e) $\alpha = 0{,}52/3 = 0{,}17$: unter dem Mindestwert 0,3 des Skripts.

??? success "4. In fabelica nachrechnen"
    ![Real time: FV201 voll offen, FI201_PV zeigt 12,46 m³/h und PI201_PV 1,386 bar](../img/ventil/02-voll-offen.png)

    Bei 100 % zeigt fabelica FI201_PV = **12,46 m³/h** und PI201_PV = **1,386 bar**. Damit ist $\Delta p_R = 4 - 1{,}386 = 2{,}61\ \mathrm{bar}$, $\Delta p_V = 0{,}39\ \mathrm{bar}$ und $\alpha = 0{,}39/3 = 0{,}13$.

    Über der Stellung, gegen die Rechnung aus Aufgabe 3b:

    | Stellung | $k_V$ | Q nach Aufgabe 3b | Q in fabelica |
    |---|---|---|---|
    | 25 % | 5 m³/h | 7,61 m³/h | 7,16 m³/h |
    | 50 % | 10 m³/h | 11,71 m³/h | 10,48 m³/h |
    | 75 % | 15 m³/h | 13,56 m³/h | 11,84 m³/h |
    | 100 % | 20 m³/h | 14,45 m³/h | 12,46 m³/h |

    ![Durchfluss über kV: die Kurve aus fabelica liegt unter der Rechnung nach dem Skript, bei kV = 20 m³/h 12,5 statt 14,5 m³/h](../figures/ventil/01-q-kv.png)

    Bei kleinem $k_V$ trägt das Ventil fast den ganzen Druck, und beide Kurven stimmen überein. Je weiter das Ventil öffnet, desto mehr Druck bleibt im Rohr, und dort rechnet das Modell mit mehr Reibung als das Skript (Aufgabe 5).

??? success "5. Warum weniger Durchfluss?"
    Bei 12,46 m³/h ist $v = Q/A = 2{,}75\ \mathrm{m/s}$ und $Re = 995{,}6 \cdot 2{,}75 \cdot 0{,}04/10^{-3} = 1{,}10 \cdot 10^5$. Aus dem Druckverlust:

    $$\lambda = \frac{2\,d_i\,\Delta p_R}{l\,\rho\,v^2} = \frac{2 \cdot 0{,}04\ \mathrm{m} \cdot 2{,}614 \cdot 10^5\ \mathrm{Pa}}{150\ \mathrm{m} \cdot 995{,}6\ \mathrm{kg/m^3} \cdot (2{,}75\ \mathrm{m/s})^2} = 0{,}0185$$

    Bei 10 m³/h ($Re = 88\,000$) liest man aus einem Lauf $\Delta p_R = 1{,}75\ \mathrm{bar}$ und $\lambda = 0{,}0192$ ab, statt 1,19 bar und 0,0130.

    Die Formel von Nikuradse gilt für **hydraulisch raue** Rohre, im Moody-Diagramm rechts oben, wo $\lambda$ nicht mehr von $Re$ abhängt. Ein neues, gezogenes Stahlrohr mit $k/d_i = 1{,}5 \cdot 10^{-4}$ ist bei $Re \approx 10^5$ aber im **Übergangsgebiet**: Die Rauheitsspitzen stecken noch in der viskosen Unterschicht, und $\lambda$ ist größer und hängt von $Re$ ab. Das Modell rechnet dort (Modelica.Fluid, Colebrook) mit $\lambda \approx 0{,}019$. Nikuradse liefert für dieses Rohr eine untere Grenze von $\lambda$, und das Rohr verliert in Wirklichkeit etwa 50 % mehr Druck als gerechnet.

??? success "6. Ventil auswählen"
    1. Daten: $Q_{\max} = 10\ \mathrm{m^3/h}$, 3 bar über der Anlage, Wasser 20 °C.
    2. Bei $Q_{\max}$ verliert das Rohr 1,19 bar; dem Ventil bleiben $\Delta p_V = 1{,}81\ \mathrm{bar}$ (das liegt über der Faustregel 0,3 bis 1 bar, aber mehr Druck steht nicht zur Verfügung).
    3. $k_v = 10/\sqrt{1{,}81} = 7{,}43\ \mathrm{m^3/h}$.
    4. Der nächste Wert der Baureihe ist $K_{vs} = 12$ (Sitz 25 mm, im DN40 lieferbar). Nach der Rechnung des Skripts: $Q_{100} = 12{,}63\ \mathrm{m^3/h}$, $\Delta p_V = 1{,}11\ \mathrm{bar}$, $\alpha = 0{,}37$.

    In fabelica mit Kvs = 12 bei 100 %: FI201_PV = **11,16 m³/h**, PI201_PV = **1,861 bar**, also $\Delta p_V = 0{,}86\ \mathrm{bar}$ und $\alpha = 0{,}29$. Der Durchfluss reicht mit 12 % Reserve. Die Autorität liegt knapp unter 0,3, weil das Rohr mehr Druck verliert als nach Nikuradse.

    $K_{vs} = 20$ (Sitz 32 mm) ist zu groß: Das Ventil bekommt voll offen nur 0,39 bar von 3 bar ($\alpha = 0{,}13$). Fast der ganze Durchfluss stellt sich auf dem ersten Drittel des Hubs ein, darüber ändert er sich kaum (Aufgabe 7). Der Regler hat unten eine sehr große und oben fast keine Verstärkung.

??? success "7. Betriebskennlinie"
    ![V201K in Simulate: über 100 s fährt die Rampe beide Ventile auf; FI211_PV (linear) steigt schnell und flacht ab, FI212_PV (gleichprozentig) steigt fast gleichmäßig](../img/ventil/03-betriebskennlinie.png)

    ![Betriebskennlinien Q/Q100 über der Stellung, links linear, rechts gleichprozentig, für Kvs 20, 12 und 6,5 im Rohr und ohne Rohr](../figures/ventil/02-betriebskennlinie.png)

    Die Kurven kommen aus Läufen von V201K mit Kvs 20, 12 und 6,5 und mit einem Rohr von 1 mm Länge (Ventilkennlinie, $\alpha = 1$). Die Autorität ist jeweils $\Delta p_V/3\ \mathrm{bar}$ bei 100 %: 0,13, 0,29 und 0,57.

    | Kvs | $\alpha$ | $Q_{100}$ | linear: $Q/Q_{100}$ bei 10 % / 50 % | gleichprozentig: bei 10 % / 50 % |
    |---|---|---|---|---|
    | ohne Rohr | 1 | 34,7 m³/h | 0,10 / 0,50 | 0,03 / 0,14 |
    | 6,5 | 0,57 | 8,49 m³/h | 0,13 / 0,60 | 0,04 / 0,19 |
    | 12 | 0,29 | 11,16 m³/h | 0,18 / 0,73 | 0,06 / 0,26 |
    | 20 | 0,13 | 12,46 m³/h | 0,27 / 0,84 | 0,08 / 0,37 |

    Je kleiner die Autorität, desto mehr verbiegt die Anlage die Kennlinie nach oben: Bei kleinen Stellungen trägt das Ventil fast den ganzen Druck, bei großen das Rohr. Aus der linearen Kennlinie wird eine schnell öffnende; bei $\alpha = 0{,}13$ fließen bei 50 % schon 84 % des Höchstwerts. Die gleichprozentige Kennlinie wird bei kleiner Autorität dagegen fast gerade (S-förmig). Deshalb gilt: **kleine Autorität, gleichprozentiges Ventil**; nur bei großer Autorität (oder wenn das Ventil fast den ganzen Druck trägt) bleibt das lineare Ventil linear.

??? success "8. Linearisierung im CFC"
    a) Mit $k_V = K_{vs}\,x$ in $Q(k_V)$ aus Aufgabe 3b und nach $x$ aufgelöst:

    $$x(Q) = \frac{Q}{K_{vs}\sqrt{p_\text{ges} - R\,Q^2}} = \frac{Q}{\sqrt{1200 - 4{,}75\,Q^2}} \qquad (Q \text{ in m}^3/\text{h})$$

    b) $x(5) = 0{,}152$ und $x(10) = 0{,}371$. Mit FV201_Y = 15,21 % zeigt fabelica **4,85 m³/h**, mit 37,13 % **9,15 m³/h**: 3 und 9 % zu wenig, wieder wegen des größeren $\lambda$.

    c) Den Widerstand der wirklichen Anlage messen statt rechnen: Aus dem Lauf bei 10 m³/h ist $R = \Delta p_R/Q^2 = 1{,}751/100 = 0{,}0175\ \mathrm{bar/(m^3/h)^2}$. Damit wird $x(5) = 0{,}156$ und $x(10) = 0{,}447$, und fabelica zeigt **4,96** und **10,01 m³/h**. Der kleine Rest bei 5 m³/h kommt daher, dass $\lambda$ bei kleinerem $Re$ noch etwas steigt. In der Praxis legt man die Linearisierung als Polygon aus gemessenen Punkten an, oder man nimmt das gleichprozentige Ventil und lässt dem Regler den Rest.

??? success "9. Kavitation"
    a) Voll offen ist $p_1 = 1{,}386\ \mathrm{bar}$: $\Delta p_\text{krit} = 0{,}85^2 \cdot (1{,}386 - 0{,}023) = 0{,}98\ \mathrm{bar}$, das Ventil braucht nur 0,39 bar. Fast geschlossen fließt nichts, das Rohr verliert nichts, $p_1 \approx 4\ \mathrm{bar}$: $\Delta p_\text{krit} = 0{,}7225 \cdot 3{,}977 = 2{,}87\ \mathrm{bar}$, aber über dem Ventil liegen fast 3 bar.

    b) Gleichheit $p_1 - 1 = 0{,}7225\,(p_1 - 0{,}023)$ gilt bei $p_1 = 3{,}54\ \mathrm{bar}$. Im Lauf mit der Rampe (V201, Stellung 0 bis 100 %) wird PI201_PV = 3,54 bar bei der Stellung **14,9 %** und **4,75 m³/h**. Darunter droht Kavitation, gleich mit welchem Kvs: Es kommt nur darauf an, wie viel Druck das Rohr bei diesem Durchfluss verliert.

    c) Das Ventilmodell kennt nur $Q = K_v\sqrt{\Delta p_V}$; es weiß nichts von Dampfblasen oder verblocktem Durchfluss. Abhilfe: das Ventil nicht gegen Atmosphärendruck entspannen (Gegendruck erhöhen, etwa mit einer Blende oder einem Behälter hinter dem Ventil), den Druckabbau auf zwei Stufen verteilen, oder eine Antikavitationsausführung (Lochkegel) mit größerem $F_L$ wählen.

??? success "10. Zum Nachdenken"
    a) Mit DN50 ($d_i = 50\ \mathrm{mm}$) und $K_{vs} = 12$ zeigt fabelica bei 100 % **15,56 m³/h** und PI201_PV = **2,675 bar**: $\alpha = 1{,}675/3 = 0{,}56$. Das größere Rohr verliert weniger Druck, und mehr bleibt für das Ventil.

    b) Ein Ventil, das einen Behälter speist, soll **schließen** (fail close), damit der Behälter nicht überläuft. Ein pneumatischer Antrieb mit Feder fährt bei Ausfall der Druckluft von selbst in diese Stellung; ein elektrischer braucht dafür einen Energiespeicher oder eine Rückstellfeder.

    c) Die Strecke von FV201_Y nach FI201_PV hat keine eigene Verzögerung: Der Antrieb ist hier das langsamste Glied. Ein Durchflussregler muss so langsam eingestellt werden, dass er den Antrieb nicht ständig an seine Stellgeschwindigkeit treibt; schnelle Störungen kann er nicht ausregeln. Für schnelle Regelkreise nimmt man deshalb pneumatische Antriebe mit Stellungsregler.
