# fabelica kurz

!!! note "fabelica hieß nomosim"
    Bis Version 0.2.15 hieß fabelica **nomosim**. Ein installiertes nomosim aktualisiert sich selbst zu fabelica. Modelle, die noch die alten Namen (`Nomosim.…`) tragen, stellt fabelica beim Öffnen um; die Originale legt es in einen Ordner `.nomosim-backup` daneben.

fabelica simuliert verfahrenstechnische Anlagen als Modelica-Diagramme: Behälter, Ventile, Pumpen, Wärmetauscher, Reaktoren und Kolonnen aus der Bibliothek **Fabelica**, dazu Regler und Logik aus der Modelica Standard Library. Es läuft auf Windows, macOS und Linux. Das ausführliche Handbuch ist in fabelica unter **Help › fabelica Manual**.

## Die drei Modi

Oben im Fenster wählen Sie:

| Modus | Wofür |
|---|---|
| **Design** | Das Diagramm zeichnen und ändern. Ein Doppelklick ins Leere öffnet die Schnellsuche für Bauteile; ein Klick auf ein Bauteil zeigt rechts seine Parameter. |
| **Simulate** | Das Experiment des Modells so schnell wie möglich bis zu seinem Ende rechnen und plotten. |
| **Real time** | Die Anlage zeitgerafft laufen lassen (**Pacing**, z. B. 5× oder 50×), mit Live-Werten im Diagramm. Im Tab **Signals** setzen Sie Eingänge von Hand, wie ein Leitsystem oder eine SPS über OPC UA. |

## Was Sie in den Übungen oft brauchen

- **Signale setzen:** Tab **Signals** unten, Wert ins Feld **Set** schreiben, ++enter++.
- **Variablen plotten:** links im Baum **Model · Variables** ein Bauteil aufklappen und die Variable ankreuzen.
- **Linearisieren:** Tab **Linear analysis**. Ein Rechtsklick auf eine Signalverbindung, **Analysis point**, setzt einen Analysepunkt (u, y oder L für den aufgeschnittenen Regelkreis). Unter **Linearize at** linearisiert **steady state** im Ruhezustand, **the run's state now** dort, wo der Lauf gerade steht, und **its start** am Anfang des Experiments. Sie bekommen Bode-, Sprung- und Nyquist-Diagramm, Pole und Nullstellen, Amplituden- und Phasenreserve und die Matrizen A, B, C, D, auch zum Export nach MATLAB.
- **Eigenes Bauteil platzieren:** Doppelklick ins Diagramm, Namen tippen (z. B. `LimPID`), ++enter++.

## Ohne Fenster

Zum Nachrechnen gibt es fabelica auch auf der Kommandozeile (macOS: `fabelica.app/Contents/MacOS/fabelica`):

```sh
fabelica --mo-run M101.mo --at 0,60,120 TI103_PV FI101_PV
fabelica --mo-lin M101R.mo --from-run
```

Die erste Zeile rechnet das Experiment und gibt die Werte zu den genannten Zeiten als JSON aus, die zweite linearisiert dort, wo der Lauf endet.
