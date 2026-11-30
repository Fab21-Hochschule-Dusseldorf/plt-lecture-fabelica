# Split-Range-Regelung: Heizen und Kühlen mit einem Regler

**Skript:** Regelungstechnik, *Split-Range-Regelung* (Prinzip, Auslegungshinweise); Thermodynamik, *Beispielrechnung mit Split-Range-Regelung* (Anfahren mit Heizung, 25 kW Kühlung im Betrieb) · **Modell:** [R303.mo](../models/R303.mo) · **Dauer:** etwa 60 Minuten

Ein Regler, ein Ausgangssignal, zwei Stellglieder mit entgegengesetzter Wirkung: Das Skript zeigt es an einer pH-Regelung, die mit 4…12 mA Base und mit 12…20 mA Säure dosiert. Die Fabelica-Bibliothek kennt keine pH-Chemie. Dieselbe Aufgabe stellt sich aber bei jedem Kessel, der mal geheizt und mal gekühlt werden muss, etwa beim exothermen Rührkessel aus dem Thermodynamik-Kapitel: Beim Anfahren muss er geheizt werden, läuft die Reaktion, muss ihre Wärme weg. Hier stellt ein Temperaturregler ein Heiz- und ein Kühlventil, geteilt bei 50 %. Sie fahren den Kessel an, schalten die Reaktionswärme zu, vergleichen die beiden Hälften mit der linearen Analyse und probieren Totzone und Überlappung aus.

## Die Anlage

![Das Modell R303: Druckwasser (120 degC) über das Heizventil TV303H und Kühlwasser (15 degC) über das Kühlventil TV303K in einen gemeinsamen Mantel W303 unter dem Kessel R303; der Temperaturregler TIC303 gibt sein Signal über den Signalteiler Y303 an beide Ventile](../img/split-range/01-anlage.png)

- **R303** ist ein Rührkessel mit 1 m³ Wasser, ohne Zu- und Ablauf, anfangs 25 °C.
- **W303** ist sein Mantel (0,15 m³, $k A = 3\ \mathrm{kW/K}$). Heiz- und Kühlwasser fließen über den Knoten **J303** gemeinsam hindurch.
- **TV303H** lässt Druckwasser mit 120 °C und 3 bar ein, **TV303K** Kühlwasser mit 15 °C und 3 bar ($K_{vs}$ je 2 m³/h). Der Rücklauf geht an 1 bar.
- **QR303** ist die Wärme der Reaktion, nachgebildet als Wärmestrom in den Kessel (negativ: ein Wärmebedarf).
- **TIC303** ist ein PI-Regler ($k = 4\ \%/\mathrm{K}$, $T_i = 1500\ \mathrm{s}$, Ausgang 0…100 %). Sein Ausgang geht über den Signalteiler **Y303** an beide Ventile. Auf der Leitung zum Signalteiler liegt ein Analysepunkt **L**.

Die Aufteilung steckt in den Stellungsreglern der Ventile, als Kennlinie (`Characteristic = Polygon`, Punkte `CharacteristicPoints`: Stellsignal in %, $K_v$ in % von $K_{vs}$). Das Heizventil öffnet zwischen 50 und 100 %, das Kühlventil zwischen 50 und 0 %:

| Reglerausgang | Einheitssignal | TV303K (Kühlen) | TV303H (Heizen) |
|---|---|---|---|
| 0 % | 4 mA | 100 % | 0 |
| 25 % | 8 mA | 50 % | 0 |
| 50 % | 12 mA | 0 | 0 |
| 75 % | 16 mA | 0 | 50 % |
| 100 % | 20 mA | 0 | 100 % |

Eingänge (im Tab **Signals** zu setzen):

| Signal | Bedeutung | Start |
|---|---|---|
| TIC303_SP | Sollwert der Kesseltemperatur in °C | 80 °C |
| QR303 | Wärme aus der Reaktion in kW | 0 kW |

Ausgänge: TI303_PV (Kesseltemperatur), TIC303_Y (Reglerausgang in %).

## Aufgaben

**1. Von Hand (Thermodynamik-Kapitel).** Ein Kessel mit 1 m³ Wasser ($\rho = 1000\ \mathrm{kg/m^3}$, $c_p = 4{,}2\ \mathrm{kJ/(kg\,K)}$) soll in 10 Minuten von 25 auf 80 °C kommen. Welche Heizleistung braucht er? Bei 80 °C setzt die Reaktion 25 kW frei. Was muss die Regelung dann tun?

**2. Anfahren.**

1. Öffnen Sie R303, wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 600× und klicken Sie **Run**.
2. Beobachten Sie TI303_PV und TIC303_Y, bis der Kessel bei 80 °C ruht. Die Heizleistung des Mantels ist die Variable `w303.Q` (im Tab **Variables** ankreuzen).

Wie lange dauert das Aufheizen, und welche mittlere Leistung hatte der Mantel? Vergleichen Sie mit Aufgabe 1. Warum schießt die Temperatur über 80 °C hinaus? Wo steht der Regler am Ende, und warum genau dort?

**3. Die Reaktion springt an.** Setzen Sie QR303 auf 25. Welches Ventil öffnet, wie weit, und um wie viel steigt die Temperatur vorübergehend? Setzen Sie danach QR303 auf −10 (ein Wärmebedarf) und beobachten Sie den Wechsel zurück aufs Heizen.

**4. Zwei Strecken in einem Kreis.** Linearisieren Sie in beiden Zuständen von Aufgabe 3, wenn sich nichts mehr ändert (Tab **Linear analysis**, **the run's state now**, einmal bei QR303 = 25, einmal bei QR303 = −10). Vergleichen Sie im Tab **Bode** den offenen Kreis **tic303.y → y303.u (L) → tic303.y (L)**: Durchtrittsfrequenz und Phasenreserve.

- a) In welchem Bereich ist die Strecke empfindlicher, und warum? Denken Sie an die Temperaturen von Heiz- und Kühlwasser.
- b) Bei welchem Teilungspunkt wären beide Bereiche gleich empfindlich? Ändern Sie in **Design** beide Kennlinien entsprechend und prüfen Sie es.

**5. Totzone und Überlappung.** Stellen Sie in **Design** die Kennlinien auf eine Totzone (Heizen ab 55 %, `[0, 0; 55, 0; 100, 100]`; Kühlen bis 45 %, `[0, 100; 45, 0; 100, 0]`) und danach auf eine Überlappung (Heizen ab 45 %, Kühlen bis 55 %). Beginnen Sie jeweils im Ruhezustand bei 80 °C und springen Sie mit QR303 von 0 auf 10 kW und von 0 auf −10 kW.

- a) Wie weit weicht die Temperatur in den drei Fällen ab?
- b) Was fließt bei Überlappung im Ruhezustand durch die beiden Ventile, und was kostet das?
- c) Was meint das Skript mit *keine Totzonen* und *keine unkontrollierte Doppeldosierung*, übertragen auf diese Anlage?

**6. Zum Nachdenken.**

- a) Fällt das Einheitssignal aus (Drahtbruch: 0 mA), fahren beide Ventile in ihre Sicherheitsstellung. Welche Sicherheitsstellung (*Fail Close* oder *Fail Open*) geben Sie Heiz- und Kühlventil bei einer exothermen Reaktion? Passt sie zur Aufteilung, die der Regler bei 4 mA ausgibt?
- b) Was überträgt sich vom pH-Beispiel des Skripts auf diese Anlage, und was nicht? Denken Sie an die Kennlinie der Strecke und daran, was eine Überlappung jeweils verschwendet.

## Hinweise

- Ein Analysepunkt muss vor dem Signalteiler sitzen. Läge er auf der Leitung zu nur einem Ventil, bliebe der Kreis über das andere geschlossen, und fabelica fände für den geöffneten Zweig *no effect*, solange dieser Zweig in seiner Ruhestellung steht.
- Steht der Regler genau im geschlossenen Bereich (bei Totzone zwischen 45 und 55 %), hat keine Stellung eine Wirkung: Eine Linearisierung dort meldet *no effect at this operating point*.
- Die Ventile zeigen als Stellung das Signal des Reglers, nicht ihren Hub; wie weit sie offen sind, steht in `tv303h.m_flow` und `tv303k.m_flow`.

## Lösung

??? success "1. Von Hand"
    $$\dot Q_\text{Heizung} = \rho\,c_p\,V\,\frac{\Delta T}{\Delta t} = 1000 \cdot 4{,}2 \cdot 1 \cdot \frac{55\ \mathrm{K}}{600\ \mathrm{s}} = 385\ \mathrm{kW}$$

    Im Betrieb muss die Regelung von Heizen auf Kühlen wechseln und 25 kW abführen; mit einem Regler geht das nur, wenn sein Ausgang beide Ventile stellt.

??? success "2. Anfahren"
    ![Echtzeit über 7,5 Stunden Anlagenzeit: TI303_PV steigt in 43 Minuten von 25 auf 80 Grad und schießt bis 84,9 Grad über; TIC303_Y erst bei 100 Prozent, dann um 50; nach dem Zuschalten der Reaktionswärme unter 50 (Kühlen), nach dem Wärmebedarf darüber (Heizen)](../img/split-range/02-verlauf.png)

    Das Heizventil ist bis 2030 s ganz offen (TIC303_Y = 100 %), der Mantel bringt höchstens 126 kW. Nach 2560 s (43 min) ist der Kessel bei 80 °C. Die mittlere Leistung war

    $$\bar{\dot Q} = \frac{995{,}6\ \mathrm{kg} \cdot 4{,}184\ \mathrm{kJ/(kg\,K)} \cdot 55\ \mathrm{K}}{2560\ \mathrm{s}} = 89{,}5\ \mathrm{kW}$$

    statt der 385 kW aus Aufgabe 1: Der Mantel ist durch seine Fläche und den Durchfluss begrenzt. Für 10 Minuten bräuchte er die vierfache Leistung.

    Die Temperatur schießt bis 84,9 °C hinaus (nach 3475 s). Solange das Ventil ganz offen ist, kann der Regler nichts mehr tun, der Mantel ist bei 96 °C und voller Wärme, und der I-Anteil braucht Zeit, wieder herunterzukommen. Bei einer exothermen Reaktion wäre das gefährlich; man fährt deshalb mit einer Sollwertrampe an.

    Am Ende steht TIC303_Y auf 50,0 %, genau am Teilungspunkt: Der Kessel hat keine Verluste und keine Reaktion, er braucht weder Wärme noch Kühlung, beide Ventile sind zu.

??? success "3. Die Reaktion springt an"
    Mit QR303 = 25 kW fällt TIC303_Y unter 50 %, das Kühlventil öffnet. Am Ende steht der Regler auf 43,3 %, das Kühlventil also bei $2 \cdot (50 - 43{,}3) = 13{,}5\ \%$ seines Hubs; 0,106 kg/s Kühlwasser führen die 25 kW ab. Die Temperatur steigt vorübergehend um 1,7 K (bis 81,7 °C nach 9 Minuten).

    Mit QR303 = −10 kW wechselt der Regler über den Teilungspunkt aufs Heizen, bis 54,2 %: 0,065 kg/s Druckwasser bringen 10 kW. Der Sprung von +25 auf −10 kW ist mit 35 kW groß; die Temperatur sinkt vorübergehend um 2,5 K.

??? success "4. Zwei Strecken in einem Kreis"
    ![Bode-Diagramm des offenen Kreises an zwei Arbeitspunkten: beim Kühlen kreuzt der Betrag 0 dB bei 2,6e-3 rad/s, beim Heizen bei 1,9e-3 rad/s](../img/split-range/03-bode.png)

    | Arbeitspunkt | Reglerausgang | Durchtrittsfrequenz | Phasenreserve | $M_s$ |
    |---|---|---|---|---|
    | Kühlen, QR303 = 25 kW | 43,3 % | $2{,}64 \cdot 10^{-3}\ \mathrm{rad/s}$ | 54,4° | 1,34 |
    | Heizen, QR303 = −10 kW | 54,2 % | $1{,}89 \cdot 10^{-3}\ \mathrm{rad/s}$ | 54,4° | 1,28 |

    a) Im Kühlbereich ist der Kreis 1,4-mal so schnell: Das Kühlwasser ist 65 K kälter als der Kessel, das Druckwasser nur 40 K wärmer. Ein Prozent Signal bewegt beim Kühlen mehr Wärme. Der Regler ist für beide Bereiche zugleich eingestellt und damit in einem von beiden nicht optimal.

    b) Gleich empfindlich werden die Bereiche, wenn der Kühlbereich um diesen Faktor breiter wird: Mit dem Teilungspunkt $s$ ist die Steigung der Kühlkennlinie $100/s$ und die der Heizkennlinie $100/(100 - s)$, also

    $$\frac{1{,}4}{s} = \frac{1}{100 - s} \quad\Rightarrow\quad s = \frac{100}{1 + 1/1{,}4} = 58\ \%$$

    Mit `[0, 0; 58, 0; 100, 100]` und `[0, 100; 58, 0; 100, 0]` liegen die Durchtrittsfrequenzen bei $2{,}33 \cdot 10^{-3}$ (Kühlen) und $2{,}19 \cdot 10^{-3}\ \mathrm{rad/s}$ (Heizen), die Phasenreserven bei 55,3° und 54,1°. Ein Teilungspunkt muss also nicht bei 50 % liegen; die Skalierung im Leitsystem, die das Skript nennt, ist genau diese Wahl.

??? success "5. Totzone und Überlappung"
    a) Größte Abweichung von 80 °C nach dem Sprung von QR303 aus dem Ruhezustand:

    | Kennlinien | QR303 0 → +10 kW | QR303 0 → −10 kW |
    |---|---|---|
    | Teilung bei 50 % | +0,64 K | −0,87 K |
    | Totzone 45…55 % | +1,54 K | −1,71 K |
    | Überlappung 45…55 % | +0,50 K | −0,54 K |

    Mit Totzone muss der I-Anteil den Ausgang erst langsam durch 10 % ohne jede Wirkung schieben; die Abweichung wird doppelt so groß. Mit Überlappung wirken um den Teilungspunkt beide Ventile in dieselbe Richtung (das eine schließt, das andere öffnet), der Kreis ist dort empfindlicher und schneller: Phasenreserve 50,3° bei $3{,}9 \cdot 10^{-3}\ \mathrm{rad/s}$.

    b) Im Ruhezustand steht der Regler bei Überlappung auf 51,2 %: Durch das Heizventil fließen 0,088 kg/s Druckwasser und bringen 14,8 kW, durch das Kühlventil 0,054 kg/s Kühlwasser und nehmen 14,8 kW mit. Die Anlage heizt und kühlt ständig zugleich, für nichts.

    c) Eine Totzone kostet Regelgüte, eine Überlappung kostet Energie (beim pH-Beispiel: Säure und Base, die sich nur gegenseitig neutralisieren). Das Skript rät zu einer *kleinen* Überlappung: Sie schließt die Lücke am Teilungspunkt, ohne dass viel gegeneinander arbeitet.

??? success "6. Zum Nachdenken"
    a) Bei einer exothermen Reaktion ist Kühlen der sichere Zustand: Kühlventil *Fail Open*, Heizventil *Fail Close*. Die Aufteilung passt dazu: Bei 4 mA, dem kleinsten Signal, gibt der Regler volle Kühlung und keine Heizung aus. Fällt das Signal unter 4 mA, erkennt das Leitsystem den Drahtbruch, und die Federn der Antriebe fahren die Ventile in genau diese Stellung. Hätte man die Bereiche umgekehrt verteilt (Heizen bei kleinem Signal, wie im Thermodynamik-Kapitel skizziert), müsste der Regler umgekehrt wirken, und Signalausfall und Sicherheitsstellung passten nicht mehr zusammen.

    b) Übertragen lässt sich die Struktur: ein Regler, ein Signal, zwei gegenläufige Stellglieder, der Teilungspunkt, Totzone und Überlappung, die Sicherheitsstellungen und die Frage, ob beide Bereiche gleich empfindlich sind. Anders ist die Strecke: Eine Temperatur folgt der Wärme nahezu linear, ein pH-Wert dagegen der Titrationskurve, deren Steigung am Neutralpunkt um Größenordnungen höher ist als daneben. Dort ändert sich die Verstärkung nicht um den Faktor 1,4 wie hier, sondern um Zehnerpotenzen, und ein fester PI-Regler ist entweder am Neutralpunkt zu schnell oder daneben zu langsam.
