# Praktikum: Modellprädiktive Regelung auf der SPS

**Skript:** Regelungstechnik, *Ausblick auf Advanced Process Control (APC)*; MSR-Technik, *4–20 mA-Stromschleife* und *Kommunikationsstrukturen in Prozessleitsystemen* · **Modell:** [LIC201.mo](../models/LIC201.mo) (Strecke), Lösungen [LIC201R.mo](../models/LIC201R.mo) (Regelkreis in fabelica), [LIC201C.mo](../models/LIC201C.mo) (der Regler allein, für den Export) und [LIC201K.mo](../models/LIC201K.mo) (Strecke für die Kopplung mit der SPS) · **Dauer:** ein Praktikumstermin

Ein Regler vom Entwurf bis auf die Steuerung, in einem Zug: Sie linearisieren die Strecke einer Füllstandsregelung, lassen fabelica daraus einen modellprädiktiven Regler machen, erproben ihn am Modell, exportieren ihn als Funktionsbaustein und bringen ihn auf eine SPS. Dort regelt er dieselbe Strecke, die weiter in fabelica läuft und über PROFINET an den Analogkanälen der SPS hängt. Die Simulation zeigt dabei, was eine Rechnung nicht zeigt: ob der Regler auf der SPS dasselbe tut wie im Entwurf, und was eine falsche Zykluszeit oder ein falscher Messbereich anrichten.

## Die Anlage

![Das Modell LIC201: links der Zulauf feed mit 3 bar und das Zulaufventil v201, in der Mitte der Behälter t201 mit der Füllstandsmessung lt201, unten das Ablaufventil v202 zum Ablauf sink; die Signale V201_Y, V202_Y und LT201_PV an der Grenze des Diagramms](../img/mpc-sps/01-anlage.png)

- **feed** ist der Zulauf mit 3 bar, **sink** der Ablauf in die Umgebung bei 1 bar.
- **v201** ist das Zulaufventil (Kvs 20), das Stellglied der Regelung. **v202** ist das Ablaufventil (Kvs 20); seine Stellung ist die Störgröße.
- **t201** ist ein offener Behälter, 2 m hoch mit 1 m² Grundfläche. Der Zulauf mündet in 1,5 m Höhe, der Ablauf sitzt am Boden. Er startet mit 1 m.
- **lt201** misst den Füllstand in m.

| Signal | Bedeutung | Start |
|---|---|---|
| V201_Y | Stellung des Zulaufventils in % | 13 % |
| V202_Y | Stellung des Ablaufventils in % (Störgröße) | 50 % |

Ausgang: LT201_PV, der Füllstand in m.

In den späteren Modellen kommen dazu:

| Signal | Modell | Bedeutung |
|---|---|---|
| LIC201_SP | LIC201R, LIC201K | Sollwert des Füllstands in m, Start 1 m |
| LT201_MA, SP201_MA | LIC201K | Füllstand und Sollwert als 4–20 mA (0 bis 2 m), für die Analogeingänge der SPS |
| V201_MA | LIC201K | Stellung des Zulaufventils als 4–20 mA (zu bis auf), vom Analogausgang der SPS |

## Aufgaben

**1. Die Strecke kennenlernen.**

1. Öffnen Sie LIC201 mit **File › Open…**, wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 100× und klicken Sie **Run**. Bei 13 % Ventilstellung steigt der Füllstand von 1 m aus. Wohin, und wie schnell?
2. Setzen Sie im Tab **Signals** V202_Y auf 90 %. Was geschieht mit dem Füllstand?
3. Der Ablauf folgt Torricelli: Der Durchfluss durch v202 wächst mit der Wurzel des Füllstands. Was heißt das für das Zeitverhalten der Strecke bei hohem und bei niedrigem Füllstand?

**2. Linearisieren und den Regler erzeugen.**

1. Stoppen Sie den Lauf, öffnen Sie LIC201 neu (V201_Y wieder 13 %, V202_Y 50 %) und öffnen Sie in **Design** den Tab **Linear analysis**. Klicken Sie **steady state**: fabelica sucht den Ruhezustand und linearisiert dort zwischen den beiden Analysepunkten, von der Ventilstellung zum Füllstand.
2. Lesen Sie den Arbeitspunkt ab (Ventilstellung, Füllstand) und unter **Matrices** das Modell. Von den zwei Zuständen des Behälters, Temperatur und Volumen, zählt für diesen Kanal nur das Volumen.
3. Berechnen Sie aus $A$ und $B$ des Volumens die Zeitkonstante $T$ und die Verstärkung $K$ der Strecke. Vergleichen Sie mit der Sprungantwort (**Step**).
4. Klicken Sie **LinearMPC**. fabelica macht aus dem Kanal einen modellprädiktiven Regler mit diesem Modell und diesem Arbeitspunkt und legt ihn in die Zwischenablage.

**3. Den Regler am Modell erproben.**

1. Speichern Sie LIC201 unter neuem Namen. Löschen Sie den Eingang V201_Y, drücken Sie ++ctrl+v++ (macOS ++cmd+v++) und klicken Sie über das Zulaufventil: Der Regler `lmpc` liegt im Diagramm. Mit ++ctrl+e++ spiegeln Sie ihn, damit sein Ausgang zum Ventil zeigt.
2. Verbinden Sie: einen neuen `RealInput` LIC201_SP (Start 1, 0 bis 2) an **SP**, den Füllstand von lt201 an **PV**, den Ausgang **Y** an die Stellung von v201. Vergleichen Sie mit LIC201R.
3. fabelica schlägt einen Horizont von vier Zeitkonstanten der Strecke vor und als Zyklus ein Dreißigstel davon. Dieses Ventil füllt den Behälter aber viel schneller, als er sich von selbst einstellt. Setzen Sie in den Eigenschaften des Reglers **Horizon** auf `60` und **Ts** auf `2`: eine Minute voraus, alle zwei Sekunden.
4. Fahren Sie in **Real time** (Pacing 10×) den Test der Übung, den Sie später an der SPS wiederholen:

    | Zeit | Eingriff |
    |---|---|
    | 60 s | LIC201_SP auf 1,7 m |
    | 300 s | V202_Y auf 90 % (Störung) |
    | 420 s | LIC201_SP auf 1,2 m |
    | 720 s | Ende |

5. Wie stellt der Regler das Ventil beim Sprung auf 1,7 m? Schwingt der Füllstand über? Wie tief fällt er nach der Störung, und wann ist er zurück?
6. Fügen Sie die Größe `Disturbance` des Reglers als Kurve hinzu (`lmpc.Disturbance`, in LIC201R `lic201.Disturbance`). Was zeigt die Größe vor und nach der Störung, und warum ist sie auch vor der Störung nicht null?
7. Setzen Sie **DisturbanceGain** auf `0` und wiederholen Sie den Test. Was ändert sich nach der Störung?

**4. Den Regler exportieren.**

1. Auf eine SPS geht der Regler allein, nicht der Behälter. Öffnen Sie LIC201C: der Regler mit drei Anschlüssen, SP, PV und Y. (In Ihrem eigenen Diagramm: Rechtsklick auf den Regler, **Create subsystem**.)
2. Wählen Sie **File › Export Code as PLCopen XML…**, geben Sie als **Cycle time** `2` ein, den Zyklus des Reglers, und wählen Sie einen Ordner.
3. fabelica schreibt zwei Dateien. Öffnen Sie `LIC201C_notes.txt`: Was enthält `LIC201C.xml`, und was bleibt von Hand zu tun?
4. Rechnen Sie vor: Welchen Zählwert liefert ein Analogeingang für 4–20 mA, dessen Bereichsende bei 27648 liegt, bei einem Füllstand von 1,2 m (Messbereich 0 bis 2 m)? Welchen Strom gibt der Messumformer dabei aus?

**5. Den Baustein in die SPS bringen.** Ihr SPS-Projekt hat eine dezentrale Peripheriestation am PROFINET, mit einer Analogeingabe- und einer Analogausgabebaugruppe für 4–20 mA.

1. Importieren Sie `LIC201C.xml` in der Entwicklungsumgebung der Steuerung (Import von PLCopen XML im Menü *Projekt*) und übernehmen Sie alle Objekte: den Funktionsbaustein `LIC201C`, seine 18 Funktionen und das Programm `LIC201C_Example`.
2. Legen Sie eine zyklische Task mit **2 s** an und hängen Sie `LIC201C_Example` ein.
3. Geben Sie den Variablen des Programms ihre Kanäle, in der E/A-Abbildung der Baugruppen oder mit einer Adresse in der Deklaration:

    | Variable | Kanal |
    |---|---|
    | `PV_raw` | Analogeingang, an dem der Füllstand liegt |
    | `SP_raw` | Analogeingang, an dem der Sollwert liegt |
    | `Y_raw` | Analogausgang zum Zulaufventil |

4. Setzen Sie die Bereiche in der Deklaration des Programms: `SP_hi` und `PV_hi` auf `2.0` (0 bis 2 m), `Y_lo` und `Y_hi` bleiben 0 und 100 (%). `FullScale` ist der Zählwert der Baugruppe am Bereichsende.
5. Der Regler soll nur mit gültigen Daten rechnen. Solange die Station nicht verbunden ist, lesen die Eingänge 0. Rufen Sie den Baustein nur auf, wenn die Daten der Station gültig sind; für den Test genügt `IF SP_raw > 0 THEN … END_IF` um den Rumpf des Programms, denn der Sollwert ist im Test nie 0 m.
6. Übersetzen Sie, laden Sie das Projekt auf die Steuerung und starten Sie sie (Kaltstart).

**6. Die Strecke mit der SPS koppeln.**

1. Starten Sie den PROFINET-Gerätesimulator pn-device-sim mit der Station Ihres SPS-Projekts und verbinden Sie die SPS mit ihr.
2. Öffnen Sie LIC201K: die Strecke von LIC201, dazu Messumformer, die Füllstand und Sollwert als 4–20 mA ausgeben, und der Eingang des Stellungsreglers am Ventil.
3. Wechseln Sie auf **Real time**, klicken Sie **Coupling** (das Netzwerk-Symbol) und wählen Sie **PROFINET: stations of a pn-device-sim**, Adresse `http://127.0.0.1:8099`.
4. Klicken Sie **Browse**, öffnen Sie die Station und geben Sie jedem Signal seinen Kanal: LT201_MA und SP201_MA je einen Eingangskanal (den liest die SPS), V201_MA den Ausgangskanal (den schreibt die SPS). Es müssen die Kanäle sein, die Sie in Aufgabe 5 den Variablen gegeben haben.
5. **OK**. Stellen Sie **Pacing** auf 1×: Die Uhr der SPS ist die Wanduhr, die Strecke muss Schritt halten.

**7. Der Lauf an der SPS.**

1. Klicken Sie **Run** und fahren Sie den Test aus Aufgabe 3 (Sollwert 1,7 m bei 60 s, V202_Y 90 % bei 300 s, Sollwert 1,2 m bei 420 s).
2. Vergleichen Sie mit Ihrem Lauf aus Aufgabe 3: höchster Füllstand, Zeitpunkt, ab dem der Füllstand innerhalb von 2 cm um 1,7 m bleibt, Ventilstellung bei 180 s, 300 s und 420 s, Füllstand am Ende.
3. Woher kommen die kleinen Unterschiede?

**8. Was, wenn …?** Überlegen Sie erst, probieren Sie dann.

- a) Die Task läuft mit 1 s statt mit 2 s.
- b) `PV_hi` und `SP_hi` bleiben auf 100 statt 2.
- c) Sie starten die SPS kalt, während die Strecke bei 1,7 m steht.
- d) Die Verbindung zur Station fällt für einige Sekunden aus, und der Baustein wird trotzdem aufgerufen.

## Hinweise

- Die Kopplung gibt es nur in **Real time**. Mit einer SPS im Kreis kann die Strecke nicht schneller laufen als die Uhr der SPS: Pacing 1×.
- Zwischen zwei Läufen bleiben die Kanäle der Station auf ihren letzten Werten stehen. Setzen Sie die Eingänge auf der Seite des Gerätesimulators auf 4 mA zurück und starten Sie die SPS kalt, sonst beginnt der Regler mit alten Daten.
- Eine Soft-SPS in einer virtuellen Maschine sendet ihre Zyklen ungleichmäßig. Bricht die Verbindung zur Station gelegentlich ab, verlängern Sie in den PROFINET-Einstellungen der Station den Sendetakt und die Ansprechüberwachung (hier genügten 32 ms und 10 Zyklen).
- Die Task muss den Zyklus des Exports haben. Wollen Sie einen anderen Zyklus, exportieren Sie neu mit diesem Zyklus (und setzen Sie **Ts** des Reglers gleich).
- Der Baustein beginnt nach jedem Laden und jedem Kaltstart von vorn. Sein Ausgang **Error** meldet einen fehlgeschlagenen Aufruf; das Beispielprogramm hält dann seine Ausgänge.
- Die ausführlichen Handbuchseiten in fabelica unter **Help › fabelica Manual**: *Control a level with a model predictive controller*, *Export a controller as code*, *Couple to a PLC over PROFINET* und *Test an exported controller on a PLC*.

## Lösung

??? success "1. Die Strecke kennenlernen"
    Bei 13 % steigt der Füllstand von 1 m auf 1,39 m: nach 5000 s sind es 1,33 m, nach 10000 s 1,38 m. Die Strecke gleicht sich selbst aus (mit dem Füllstand wächst der Ablauf, bis er dem Zulauf gleicht), aber sehr langsam.

    Mit dem Ablauf auf 90 % fällt der Füllstand auf einen neuen Ruhewert von 0,43 m; von 1 m aus sind es nach 2000 s schon 0,50 m. Hier unten ist die Strecke viel schneller als oben.

    Der Ablauf wächst mit $\sqrt{h}$, seine Steigung $\mathrm{d}q/\mathrm{d}h \sim 1/(2\sqrt{h})$ fällt mit dem Füllstand. Bei hohem Füllstand gleicht sich die Strecke also langsamer aus als bei niedrigem: Ihre Zeitkonstante hängt vom Arbeitspunkt ab. Ein lineares Modell stimmt nur in dessen Nähe.

??? success "2. Linearisieren und den Regler erzeugen"
    ![Der Tab Linear analysis nach steady state: der Kanal von V201_Y zum Füllstand, seine Sprungantwort, die über Stunden auf 0,21 m je Prozent steigt, rechts daneben der Knopf LinearMPC](../img/mpc-sps/02-linear.png)

    Der Ruhezustand liegt bei 13 % Ventilstellung und 1,390 m. Für das Volumen $V$ (bei 1 m² Grundfläche gleich dem Füllstand in m) liefert die Linearisierung

    $$\frac{\mathrm{d}V}{\mathrm{d}t} = -3{,}684\cdot 10^{-4}\,\frac{1}{\mathrm{s}}\cdot V + 7{,}874\cdot 10^{-5}\,\frac{\mathrm{m^3}}{\mathrm{s}\,\%}\cdot (u - 13\,\%)$$

    Daraus

    $$T = \frac{1}{|A|} = \frac{1}{3{,}684\cdot 10^{-4}\ \mathrm{s^{-1}}} = 2714\ \mathrm{s} \approx 45\ \mathrm{min}, \qquad K = \frac{B}{|A|} = \frac{7{,}874\cdot 10^{-5}}{3{,}684\cdot 10^{-4}} = 0{,}214\ \frac{\mathrm{m}}{\%}$$

    Ein PT1-Glied: Die Sprungantwort steigt auf 0,214 m je Prozent Ventilstellung und hat nach 45 min 63 % davon erreicht. Der Regler bekommt `A = [-0.000368408]`, `B = {7.87374e-5}`, `C = {1}`, `D = 0`, `U0 = 13`, `Y0 = 1.38984`.

??? success "3. Den Regler am Modell erproben"
    ![LIC201R nach dem Test: der Füllstand LT201_PV folgt dem Sollwert von 1,0 auf 1,7 m ohne Überschwingen, bricht nach der Störung bei 300 s kurz ein und geht ab 420 s auf 1,2 m; die Ventilstellung V201_Y erst voll offen, dann zurückgenommen, nach der Störung höher, beim Sprung nach unten zu](../img/mpc-sps/03-regelkreis.png)

    | Zeit | Füllstand | Ventilstellung |
    |---|---|---|
    | 60 s (vor dem Sprung) | 1,000 m | 11,0 % |
    | 90 s | 1,209 m | 100 % |
    | 120 s | 1,415 m | 100 % |
    | 180 s | 1,654 m | 31,9 % |
    | 300 s (vor der Störung) | 1,699 m | 14,9 % |
    | 330 s | 1,690 m | 28,5 % |
    | 420 s (vor dem Sprung) | 1,700 m | 27,5 % bei 360 s |
    | 600 s | 1,354 m | 0 % |
    | 720 s | 1,208 m | 18,9 % |

    Beim Sprung öffnet der Regler das Ventil ganz, von 60 s bis 127 s, und nimmt es zurück, sobald seine Vorhersage den Sollwert erreicht: Er sieht den Füllstand kommen. Der Füllstand bleibt ab 207 s innerhalb von 2 cm um 1,7 m und schwingt nicht über (höchstens 1,6995 m). Ein PI-Regler müsste dafür entweder langsam eingestellt sein oder er schwänge über.

    Nach der Störung fällt der Füllstand auf 1,689 m (bei 320 s) und ist bei 420 s wieder auf 1,700 m. Beim Sprung nach unten schließt der Regler das Ventil ganz, von 420 s bis 653 s, und fängt den Füllstand bei 1,2 m ab.

    `lic201.Disturbance` ist die Störgröße, die der Beobachter des Reglers schätzt: was neben der Stellgröße auf die Strecke wirkt, in deren Einheit. Vor der Störung sind es 0,16 % bei 60 s, nach der Störung −11,5 %: als wäre das Zulaufventil um 11,5 % weiter zu. Von null verschieden ist sie auch vorher, weil das lineare Modell bei 1,39 m gemacht ist und der Behälter bei 1,0 m und bei 1,7 m anders abläuft, als es sagt. Der Regler gleicht aus, was Modell und Messung unterscheidet, gleich woher es kommt.

    Mit **DisturbanceGain** 0 gilt der Unterschied nur noch als Versatz des Füllstands. Den gleicht der Regler erst im Tempo seines Modells aus, mit 45 min Zeitkonstante: Nach der Störung steht der Füllstand bei 420 s auf 1,671 m statt auf 1,700 m, am Ende auf 1,185 m statt auf 1,208 m auf dem Weg zu 1,2 m.

??? success "4. Den Regler exportieren"
    ![LIC201C: der Regler lic201 mit den Anschlüssen SP und PV links und Y rechts](../img/mpc-sps/04-regler.png)

    ![Der Dialog Export Code as PLCopen XML mit der Zykluszeit 2 s](../img/mpc-sps/05-export.png)

    `LIC201C.xml` enthält den Funktionsbaustein `LIC201C` (Eingänge `SP` und `PV`, Ausgang `Y`, die Parameter des Reglers als Eingänge mit ihren Werten als Vorgabe, dazu `Error`), die 18 Funktionen, die er aufruft, und das Programm `LIC201C_Example` als Beispiel seiner Verschaltung:

    ```
    ctl(SP := SP_lo + INT_TO_LREAL(SP_raw)/FullScale*(SP_hi - SP_lo),
        PV := PV_lo + INT_TO_LREAL(PV_raw)/FullScale*(PV_hi - PV_lo));
    IF NOT ctl.Error THEN
        Y_raw := LREAL_TO_INT(MAX(0.0, MIN(FullScale, (ctl.Y - Y_lo)/(Y_hi - Y_lo)*FullScale)));
    END_IF;
    ```

    Von Hand bleibt, laut `LIC201C_notes.txt`: importieren, die zyklische Task mit 2 s anlegen, die Variablen `SP_raw`, `PV_raw` und `Y_raw` auf ihre Kanäle legen, die Bereiche und `FullScale` setzen, und entscheiden, was bei Fehlern und beim Neustart gelten soll. Nicht in der Datei ist die Gerätekonfiguration: die Steuerung, ihr Feldbus, die Baugruppen und ihre Adressen.

    Der Messumformer gibt bei 1,2 m von 2 m

    $$I = 4\ \mathrm{mA} + \frac{1{,}2\ \mathrm{m}}{2\ \mathrm{m}}\cdot 16\ \mathrm{mA} = 13{,}6\ \mathrm{mA}$$

    aus, der Analogeingang liefert

    $$n = \frac{13{,}6\ \mathrm{mA} - 4\ \mathrm{mA}}{16\ \mathrm{mA}}\cdot 27648 = 0{,}6\cdot 27648 = 16589$$

    Das Programm rechnet zurück: $0 + 16589/27648\cdot(2{,}0 - 0) = 1{,}200\ \mathrm{m}$.

??? success "5. bis 7. Der Regler auf der SPS"
    ![LIC201K nach zwölf Minuten in Real time, über PROFINET gekoppelt: die Kurven in mA von Füllstand LT201_MA, Sollwert SP201_MA und Zulaufventil V201_MA, das der Regler auf der SPS schreibt](../img/mpc-sps-lauf/01-lauf.png)

    Der Import bringt den Baustein, seine 18 Funktionen und das Programm in einem Zug, das Projekt übersetzt ohne Fehler. Der Lauf an einer Soft-SPS, gegen denselben Test in fabelica allein (LIC201R):

    | | An der SPS | In fabelica |
    |---|---|---|
    | höchster Füllstand | 1,6996 m | 1,6995 m |
    | innerhalb von 2 cm um 1,7 m ab | 212 s | 207 s |
    | Füllstand bei 300 s und bei 420 s | 1,699 m, 1,700 m | 1,699 m, 1,700 m |
    | tiefster Füllstand nach der Störung | 1,689 m bei 320 s | 1,689 m bei 320 s |
    | Zulaufventil bei 300 s und bei 360 s | 15,0 %, 27,8 % | 14,9 %, 27,5 % |
    | Füllstand bei 718 s | 1,209 m | 1,208 m |

    Der Regler ist derselbe. Ein von Hand gestellter Sprung kommt an der SPS aber einige Sekunden später an als im Modell, hier 4 s: Das Signal wird gesetzt, der Messumformer gibt es aus, die Kopplung legt es auf den Kanal, und die Task der SPS liest es in ihrem nächsten Zyklus. Während der Füllstand steigt, macht das 28 mm aus. Rechnet man den Lauf in fabelica mit den Sprüngen 4 s später, weichen die beiden um höchstens 1,8 mm voneinander ab. Der Rest kommt aus dem Weg dazwischen: Die Task der SPS läuft nicht im Takt des Laufs in fabelica (ihre 2 s fallen irgendwo in dessen Zeit), die Werte gehen als 16-Bit-Zahlen über den Bus, und die Kopplung fügt ihre 50 ms hinzu. Am Anfang steht das Ventil zu, bis die SPS den ersten Sollwert sieht.

??? success "8. Was, wenn …?"
    Die Zahlen stammen aus Läufen von LIC201R, in denen der Fehler nachgestellt ist.

    - a) Der Baustein rechnet mit einem Zyklus von 2 s, fest im Code: Sein Modell geht je Aufruf 2 s weiter. Mit einer Task von 1 s läuft für ihn die Zeit doppelt so schnell wie für die Strecke, er hält sie für halb so träge, wie sie ist, und nimmt das Ventil zu spät zurück. Der Füllstand schwingt beim Sprung auf 1,7 m über, auf 1,711 m statt höchstens 1,6995 m. Danach hält der Regler den Sollwert, weil sein Beobachter den Unterschied ausgleicht. Bei einer Strecke mit Grenzwert kurz über dem Sollwert wäre das schon zu viel.
    - b) Der Regler bekommt bei 1 m Füllstand 50 und als Sollwert 50, bei 1,7 m 85: Werte fern von seinem Arbeitspunkt 1,39, und jede Abweichung fünfzigfach. Weil Istwert und Sollwert gleich falsch sind, hält er den Füllstand trotzdem beim Sollwert, aber schlechter: Am Anfang hebt er ihn um 11 mm an, beim Sprung kommt er langsamer heran (1,678 m statt 1,693 m bei 240 s), und seine geschätzte Störgröße wächst auf unsinnige 700 %. Ist nur einer der beiden Bereiche falsch, hält der Regler den Füllstand auf der falschen Höhe. Darum gehört die Skalierung dreimal gleich hin: im Messumformer, im Programm der SPS und in den Parametern der Baugruppe.
    - c) Der Baustein beginnt von vorn: Im ersten Zyklus setzt er sein Modell auf den Messwert, hier 1,7 m, und regelt von dort weiter. Im Lauf steht das Ventil vom ersten Zyklus an bei 14,3 bis 14,5 %, der Füllstand bleibt bei 1,700 m. Ein Regler, der sein Modell nicht am Messwert beginnt, finge bei seinem Arbeitspunkt an und liefe dem Füllstand erst hinterher.
    - d) Die Eingänge lesen 0: Der Regler sieht Füllstand und Sollwert bei 0 m. Sein Beobachter nimmt den Sprung des Messwerts als Störung, als fehlte plötzlich Zulauf. Fällt die Station bei 1,7 m für drei Zyklen (6 s) aus und wird der Baustein trotzdem aufgerufen, öffnet er das Ventil in dieser Zeit ganz. Der Füllstand steigt auf 1,773 m, 7 cm über den Sollwert, und ist erst nach über einer Minute zurück; die geschätzte Störgröße schlägt dabei von −275 % auf +117 % aus. Darum ruft das Programm den Baustein nur mit gültigen Daten auf und hält sonst seinen Ausgang.
