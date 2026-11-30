# Praktikum: Füllstandsregelung

**Skript:** Vorbereitung des Praktikums (*Anlagensimulation* und die Grundlagen zu OPC UA und zur Steuerung) · **Modell:** [LIC003.mo](../models/LIC003.mo) (Strecke), Lösungen [LIC003R.mo](../models/LIC003R.mo) (Verriegelungen und P-Regler) und [LIC003K.mo](../models/LIC003K.mo) (für die Kopplung mit der Steuerung) · **Dauer:** zwei Praktikumstermine

Das Praktikum des Skripts in fabelica: Sie bauen die Strecke einer Füllstandsregelung nach dem R&I-Diagramm, legen die Verriegelungen und einen P-Regler aus Bausteinen an und koppeln die Simulation dann über OPC UA mit einer Steuerung, die regelt: einer Soft-SPS mit OPC UA-Server. Die Bauteile der Strecke kommen aus der Fabelica-Bibliothek, die Logik aus der Modelica-Bibliothek.

## Die Anlage

Vorlage ist das R&I-Diagramm im Skript (*R&I-Diagramm der Strecke zur Füllstandsregelung*).

![Das Modell LIC003: oben links die Zufuhr feed mit 3 bar, das Auf/Zu-Ventil VV1 mit seinem Antrieb und das Regelventil VV2 in den Behälter tank; rechts am Behälter die Füllstandsanzeigen li001, li002 und lic003; unten der Ablauf über VV3, die Pumpe PL und VV4 zur Entnahme drain bei 2 bar](../img/fuellstand/01-anlage.png)

- **feed** ist die Flüssigkeits-Zufuhr mit 3 bar, **drain** die Entnahme bei 2 bar.
- **vv1** ist ein Auf/Zu-Ventil (Kvs 10) mit Magnetantrieb **vv1_ACT** (ValveDrive, 3 s Stellzeit), **vv2** das Regelventil (Kvs 6,3) für LIC003.
- **tank** ist ein offener Behälter, 1 m³ und 2 m hoch, Zulauf oben, Ablauf am Boden. Er startet mit 5 %.
- **li001** und **li002** sind Grenzschalter: Ihr binärer Ausgang wird wahr, wenn der Füllstand über 10 % bzw. 95 % steigt. **lic003** liefert den Füllstand in % für den Regler.
- **vv3** und **vv4** sind Auf/Zu-Ventile (Kvs 10) mit Magnetantrieben; jeder meldet die Endlage *offen* (IsOpen). **pl** ist die Pumpe; sie hat eine Rückschlagklappe.

Die Signale der Steuerung an der Grenze des Diagramms:

| Signal | Bedeutung | Start |
|---|---|---|
| VV1_OPEN | VV1 öffnen | ein |
| VV2_Y | Stellung von VV2 in % | 0 % |
| VV3_OPEN, VV4_OPEN | VV3 bzw. VV4 öffnen | aus |
| PL_N | Drehzahl der Pumpe in %, 0 heißt aus | 0 % |

Ausgänge: LIC003_PV (Füllstand in %), LI001 und LI002 (die Grenzschalter), VV3_FB und VV4_FB (Endlage *offen*).

Die Bausteine, die Sie brauchen:

| Wofür | Baustein in fabelica |
|---|---|
| Rand des Netzes bei festem Druck; Medium des Netzes | Fabelica.Process.Net.PressureBoundary, NetMedium |
| Auf/Zu-Ventil, Regelventil, Pumpe | Fabelica.Process.Valves.Valve, ControlValve, Fabelica.Process.Pumps.Pump |
| Behälter | Fabelica.Process.Vessels.StorageTank (offen; *Closed* für ein Gaspolster) |
| Füllstandsanzeige | Fabelica.Process.Measurements.LevelIndicator (mit Schaltausgängen) |
| Antriebe von Ventilen und Pumpen | Fabelica.Automation.Drives.ValveDrive … ValvePositioner, PumpDrive, PumpDrivePulse |
| Vergleich mit einem Grenzwert | Schaltausgang des LevelIndicator, oder Modelica.Blocks.Logical.GreaterThreshold |
| Umschalten zwischen zwei Signalen | Modelica.Blocks.Logical.Switch |
| Subtrahieren, Multiplizieren (SUB, MUL) | Modelica.Blocks.Math.Add (mit `k2 = -1`), Modelica.Blocks.Math.Product |
| UND, NICHT | Modelica.Blocks.Logical.And, Not; Modelica.Blocks.MathBoolean.And mit mehr Eingängen |

## Aufgaben

**1. Grundelemente kennenlernen.**

1. Öffnen Sie LIC003 mit **File › Open…**. Klicken Sie in **Design** jedes Bauteil an und sehen Sie sich rechts seine Parameter an, etwa beim Behälter *Volume*, *ShellLength*, *PortHeights* und *LevelStart*, bei li001 *Unit*, *UseUpperLimit* und *UpperLimit*.
2. Wechseln Sie auf **Real time**, stellen Sie **Pacing** auf 10× und klicken Sie **Run**.
3. Setzen Sie im Tab **Signals** VV2_Y auf 100 %. Wie viel fließt zu, und wann erreicht der Füllstand 50 %?
4. Öffnen Sie VV3 und VV4 (VV3_OPEN, VV4_OPEN), lassen Sie die Pumpe aber aus. Fließt etwas ab?
5. Setzen Sie VV1_OPEN aus und PL_N auf 100 %. Wie viel fördert die Pumpe? Was geschieht, wenn der Behälter leer ist?

**2. Die Strecke aus dem R&I bauen.** Legen Sie mit **File › New** ein leeres Diagramm an und bauen Sie die Strecke selbst: Doppelklick ins Diagramm öffnet die Schnellsuche, `pressure boundary`, `valve`, `storage tank`, `level indicator`, `pump`, `valve drive`, `net medium` platzieren die Bauteile. Setzen Sie die Parameter wie in der Liste oben und die Signale als `BooleanInput`, `RealInput`, `BooleanOutput` und `RealOutput` an die Grenze. Vergleichen Sie Ihr Ergebnis mit LIC003.

**3. Die Verriegelungen.** Legen Sie in einer Kopie von LIC003 die Verriegelungen aus Bausteinen an. Die Bedienung bekommt die Eingänge VV1_ON, PL_ON (Pumpe ein) und PL_N (Drehzahl).

- a) VV1 darf nur offen sein, solange der Füllstand unter 95 % ist: VV1_ON und nicht LI002 (`Not`, `And`) an den Antrieb von VV1.
- b) VV3 und VV4 sollen öffnen, sobald der Füllstand über 10 % ist: LI001 an beide Antriebe.
- c) Die Pumpe darf nur laufen, wenn VV3 und VV4 offen sind (Endlagen IsOpen der Antriebe), der Füllstand mindestens 10 % beträgt und PL_ON ein ist: alle vier an ein `MathBoolean.And` mit `nu = 4`, sein Ausgang an ein `Switch`, das PL_N oder 0 an die Pumpe gibt.

Prüfen Sie in **Real time**, ab 5 % Füllstand: Wann öffnen VV3 und VV4, wann läuft die Pumpe an? Schalten Sie die Pumpe aus (PL_ON) und lassen Sie den Behälter volllaufen: Was macht VV1?

**4. P-Regler LIC003 aus SUB und MUL.** Bilden Sie die Regelabweichung $e = \text{SP} - \text{PV}$ mit einem `Add` (`k2 = -1`), die Stellgröße $y = K_P \cdot e$ mit einem `Product` und begrenzen Sie sie mit einem `Limiter` auf 0 bis 100 %, bevor sie an VV2 geht. Sollwert LIC003_SP und Verstärkung LIC003_KP sind Eingänge.

1. Starten Sie mit LIC003_SP = 50 % und LIC003_KP = 5 %/%, die Pumpe läuft mit 100 %. Wo bleibt der Füllstand stehen, und wo steht VV2?
2. Warum erreicht der Füllstand den Sollwert nicht? Berechnen Sie die bleibende Regelabweichung aus der Stellung von VV2.
3. Wiederholen Sie es mit $K_P = 20$.

**5. Zum Nachdenken.**

- a) Stellen Sie LIC003_SP auf 100 % und LIC003_KP auf 50, die Pumpe läuft. Was macht VV1, wenn der Füllstand 95 % erreicht? Warum, und wie verhindern Sie es?
- b) Im Praktikum liegen die Verriegelungen in der Simulation, nicht in der Steuerung. Wohin gehören sie in einer wirklichen Anlage?
- c) Was passiert in LIC003 ohne Verriegelung, wenn die Pumpe den Behälter leerpumpt?

**6. Den OPC UA-Server der Steuerung einrichten.** Wie im Skript, mit Variablennamen, die gleich den Signalen von fabelica sind; dann ordnet fabelica sie von selbst zu.

1. Aktivieren Sie in der Entwicklungsumgebung der Steuerung den OPC UA-Server, mit den Sicherheitseinstellungen wie im Skript: `CommunicationPolicy` = `POLICY_BASIC256SHA256`, `CommunicationMode` = `ALL`, `UserAuthentication` = `ENABLED`, `AllowUserPasswordOnPlaintext` = `NO`. Legen Sie auf der Steuerung einen Benutzer an.
2. In der Entwicklungsumgebung der Steuerung ein neues Zertifikat für den OPC UA-Server erzeugen, nachdem Sie die Einstellungen geändert haben.
3. Variablen im Programm `PLC_PRG` (CFC) anlegen:

    ```text
    VAR
        LIC003_PV : REAL;          (* von fabelica: Füllstand in % *)
        LI001     : BOOL;          (* von fabelica: Füllstand über 10 % *)
        LI002     : BOOL;          (* von fabelica: Füllstand über 95 % *)
        VV2_Y     : REAL;          (* an fabelica: Stellung VV2 in % *)
        PL_N      : REAL;          (* an fabelica: Drehzahl der Pumpe in % *)
        PL_ON     : BOOL := TRUE;  (* an fabelica: Pumpe ein *)
        VV1_ON    : BOOL := TRUE;  (* an fabelica: Zulauf frei *)
        HMI_SP    : REAL := 50.0;  (* Bedienung: Sollwert in % *)
        HMI_PL_N  : REAL := 100.0; (* Bedienung: Drehzahl in % *)
        PID1      : PID;           (* PID-Baustein der Steuerung *)
    END_VAR
    ```

4. Die Variablen, die fabelica braucht, für OPC UA freigeben (Symbolkonfiguration). Zugriffsrechte: LIC003_PV, LI001 und LI002 schreibt fabelica (Lesen und Schreiben), die übrigen liest es (Lesen genügt).

**7. Die Steuerung mit fabelica koppeln.** fabelica ist der OPC UA-Client, die Steuerung der Server, wie im Skript.

1. Öffnen Sie LIC003K: LIC003R ohne den P-Regler, die Stellung von VV2 und die Pumpe kommen von der SPS, die Verriegelungen bleiben in fabelica. (Oder ändern Sie LIC003R selbst: Regler und LIC003_SP, LIC003_KP löschen, einen `RealInput` VV2_Y an die Stellung von VV2.)
2. Wechseln Sie auf **Real time** und klicken Sie in der Werkzeugleiste **OPC UA coupling** (das Netzwerk-Symbol).
3. **Mode**: *Client: fabelica connects to a PLC*. **Server address**: `opc.tcp://127.0.0.1:4840`, wenn die Soft-SPS auf demselben Rechner läuft, sonst die IP-Adresse der Steuerung.
4. **User** und **Password**: der Benutzer, den Sie auf der Steuerung angelegt haben. Kreuzen Sie **Signed and encrypted (Basic256Sha256)** an: Die Steuerung nimmt das Passwort nicht im Klartext.
5. Klicken Sie **Browse**, öffnen Sie im Adressraum der Steuerung den Ordner des Programms (*DeviceSet › ‹Name der Steuerung› › Resources › Application › Programs › PLC_PRG*) und klicken Sie daneben **match names** (oder gleich **match names everywhere**). Jedes Signal bekommt die Variable seines Namens; ← heißt, fabelica liest sie, → fabelica schreibt sie. (Ohne Browse: eine Vorlage für die Node-Id, in der `{name}` für den Namen des Signals steht, etwa `ns=4;s=|var|‹Name der Steuerung›.Application.PLC_PRG.{name}`; die Node-Ids der Steuerung und den Index ihres Namensraums, meist 4, zeigt Browse.)
6. Beim ersten verschlüsselten Verbindungsversuch lehnt die Steuerung das Zertifikat von fabelica ab. Verschieben Sie es in der Entwicklungsumgebung der Steuerung von den abgelehnten zu den vertrauenswürdigen Zertifikaten. Im Skript ist es umgekehrt, dort kopiert man das Zertifikat des Servers aus `rejected` nach `trusted`; fabelica selbst nimmt das Zertifikat des Servers ohne Prüfung an.
7. **OK** und **Run**. Im **Log** (++cmd+l++ bzw. ++ctrl+l++) steht `OPC UA client: coupled to opc.tcp://127.0.0.1:4840 every 100 ms`; der Tab **Signals** zeigt jedes Signal mit seiner Node-Id.

![Der Dialog OPC UA coupling: Mode Client, Server address opc.tcp://127.0.0.1:4840, eine Vorlage für die Node-Ids der Steuerung, User und verschlüsselte Verbindung, darunter die Signale von LIC003K](../img/fuellstand/04-kopplung.png)

Prüfen Sie die Kopplung: Ändern Sie VV2_Y in der Steuerung von Hand (online einen Wert schreiben). Folgt das Ventil in fabelica? Ändert sich LIC003_PV in der Steuerung?

**8. Regeln aus der Steuerung.** Bauen Sie in CFC wie im Skript:

- `PID1`, der PID-Baustein der Steuerung (seine Bibliothek gegebenenfalls ins Projekt aufnehmen): `ACTUAL` = LIC003_PV, `SET_POINT` = HMI_SP, `KP`, `TN`, `Y_MIN` = 0, `Y_MAX` = 100, `Y` an VV2_Y.
- Die Drehzahl: `SEL(LI001, 0.0, HMI_PL_N)` an PL_N. Das Skript bildet dasselbe mit `GE` und `MUX`; hier ist LI001 schon binär. Die Verriegelung in fabelica bleibt trotzdem wirksam.
- Eine schnelle Visualisierung (ohne ISA-101 und NAMUR): ein Schieberegler für HMI_SP, einer für HMI_PL_N, ein Balken für LIC003_PV.

Das Skript nimmt `KP` = 200 und `TN` = 1 für einen Füllstand in m. Hier ist der Füllstand in % von 2 m: Welche Größenordnung hat `KP` jetzt? Stellen Sie den Regler so ein, dass der Füllstand ohne großes Überschwingen auf den Sollwert kommt.

## Hinweise

- Füllstände sind in % der Behälterhöhe (2 m). Die Grenzschalter haben keine Hysterese.
- In **Real time** ziehen Sie die Eingänge mit den Schiebern und Schaltern im Diagramm oder setzen sie im Tab **Signals**. Ein Klick auf ein Bauteil öffnet sein Faceplate mit allen Werten, etwa `pl.Speed` oder `vv3.Position`.
- Ein Eingang eines Bausteins, an dem nichts hängt, bekommt seinen Wert unter **Inputs** in den Properties (so hat der Switch der Pumpe `u3 = 0`).
- Die Kopplung gibt es nur in **Real time**; sie beginnt mit **Run** und endet mit **Stop**. Während eines Laufs lässt sich der Dialog nicht öffnen.
- Ohne Steuerung können Sie die Signale mit einem beliebigen OPC UA-Client (etwa UaExpert) ansehen: Mode *Server*, dann liegen sie unter *Objects › Signals* als `ns=2;s=<Name>`.
- Das ausführliche Handbuch zur Kopplung ist in fabelica unter **Help › fabelica Manual**, *Couple to a PLC over OPC UA*.

## Lösung

??? success "1. Grundelemente kennenlernen"
    Mit VV2 voll offen fließen **7,55 m³/h** zu: 3 bar vor VV1, 1 bar im offenen Behälter, VV1 (Kvs 10) und VV2 (Kvs 6,3) in Reihe. Der Füllstand erreicht 10 % nach **25 s** und 50 % nach **216 s** (1 m³ Behälter: 0,21 %/s).

    Bei offenen VV3 und VV4 und stehender Pumpe fließt nichts ab: Unten im Behälter sind höchstens 1,2 bar, die Entnahme liegt bei 2 bar, und die Rückschlagklappe der Pumpe sperrt.

    Mit PL_N = 100 % fördert die Pumpe **5,53 m³/h**. Ohne Verriegelung läuft sie weiter, wenn der Behälter leer ist: Von 80 % aus ist er nach 467 s unter 10 % und dann leer (0,5 %, der Rest im Boden); die Pumpe läuft trocken.

??? success "2. Die Strecke aus dem R&I bauen"
    Die fertige Strecke ist [LIC003.mo](../models/LIC003.mo) (Bild oben). Anders als im R&I hängen die Füllstandsanzeigen alle rechts am Behälter: Die Messstellen eines StorageTank liegen rechts, die Stutzen links. Der Zulauf geht in den Stutzen oben (2 m), der Ablauf in den am Boden. Statt des Gas-Knotens über dem Behälter im Bild des Skripts ist der Behälter offen (*AmbientPressure* 1 bar).

??? success "3. Die Verriegelungen"
    ![Das Modell LIC003R: oben links Not und And für VV1, oben die Kette SUB, MUL und Limiter des P-Reglers an VV2, unten zwischen Behälter und Pumpe das And mit vier Eingängen und der Switch, der die Drehzahl an die Pumpe gibt](../img/fuellstand/02-verriegelung.png)

    Die Lösung ist [LIC003R.mo](../models/LIC003R.mo). Ab 5 % mit SP 50 %, PL_ON ein und PL_N 100 %:

    - Der Füllstand erreicht 10 % nach 25 s; LI001 öffnet VV3 und VV4, die nach 3 s in Endlage sind.
    - Erst dann gibt das And die Pumpe frei, sie läuft nach **28 s** an.
    - Mit ausgeschalteter Pumpe (und einem Sollwert über 95 %) steigt der Füllstand bis 95 %. Nach etwa 440 s spricht LI002 an, VV1 schließt, und der Füllstand bleibt bei **95,0 %** stehen.

??? success "4. P-Regler LIC003 aus SUB und MUL"
    ![Real time nach 900 s: der Füllstand steht bei 36,9 %, VV2 bei 65 %, die Pumpe läuft](../img/fuellstand/03-regelung.png)

    | $K_P$ | Füllstand | VV2 | Zulauf = Ablauf | bleibende Abweichung |
    |---|---|---|---|---|
    | 5 %/% | 36,9 % | 65,3 % | 5,39 m³/h | 13,1 % |
    | 20 %/% | 46,7 % | 65,8 % | 5,43 m³/h | 3,3 % |

    Im Beharrungszustand muss so viel zulaufen, wie die Pumpe abzieht. Dafür muss VV2 etwa 65 % offen stehen. Ein P-Regler gibt nur dann 65 % aus, wenn eine Regelabweichung da ist: $e = y/K_P = 65{,}3/5 = 13{,}1\ \%$. Ein größeres $K_P$ macht die Abweichung kleiner, aber nie null; das schafft erst ein I-Anteil (Aufgabe 8).

??? success "5. Zum Nachdenken"
    a) VV1 flattert: Bei 95 % spricht LI002 an, VV1 fährt zu; die Pumpe zieht weiter ab, der Füllstand sinkt unter 95 %, LI002 fällt ab und VV1 fährt wieder auf. In fabelica wechselt LI002 etwa alle 2,5 s, und VV1 pendelt zwischen etwa 25 und 95 % Stellung. Abhilfe: eine Hysterese (zu bei 95 %, wieder frei erst unter etwa 90 %, etwa mit einem RS-Flipflop) oder eine Verriegelung, die erst nach Quittierung wieder freigibt. Und der Sollwert gehört unter die Abschaltgrenze.

    b) In die Steuerung oder, wo es um die Sicherheit geht, in eine eigene Sicherheitssteuerung mit eigenen Schaltern (PLT-Schutzeinrichtung). Eine Simulation bildet Anlage und Feldgeräte nach; die Verriegelungen in der Simulation zu bauen hilft im Praktikum, die Strecke vor Fehlbedienung zu schützen, ersetzt sie in der Anlage aber nicht.

    c) Die Pumpe läuft trocken (Aufgabe 1). Genau das verhindert die Verriegelung mit LI001.

??? success "6. bis 8. Kopplung mit der Steuerung"
    Die Schritte stehen in den Aufgaben; ohne Steuerung sind sie hier nicht nachgerechnet. Zu erwarten:

    - Ohne Verschlüsselung (Endpunkt *None*) verbindet sich fabelica, aber mit `AllowUserPasswordOnPlaintext` = `NO` lehnt die Steuerung die Anmeldung ab. Mit Verschlüsselung scheitert der erste Versuch am Zertifikat, bis die Steuerung es als vertrauenswürdig führt. Das **Log** nennt den Grund.
    - Fehlt eine Variable in der Symbolkonfiguration, meldet das **Log** `no such variables at …` mit ihrem Namen, und der Lauf geht ohne Kopplung weiter.
    - Die Verriegelungen in LIC003K wirken auch dann, wenn die SPS etwas anderes will: Unter 10 % bleibt die Pumpe aus, auch wenn PL_N 100 % ist.

    Für den PID: Ein Meter Füllstand sind 50 %, aus `KP` = 200 je m wird 4 %/%. Ein `TN` von 1 s ist für einen Behälter, der in Minuten reagiert, viel zu kurz. Mit einem PI-Regler aus der Modelica-Bibliothek an Stelle der SPS (LimPID, $K_P = 5$, $T_N = 60\ \mathrm{s}$) kommt der Füllstand in LIC003R ab 5 % auf höchstens 53 % und bleibt nach 15 min innerhalb von 1 % um 50 %, ohne bleibende Abweichung. Das sind gute Startwerte für `PID1`.
