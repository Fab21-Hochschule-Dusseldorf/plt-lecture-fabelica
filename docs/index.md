# Prozessleittechnik mit fabelica

Übungen zur Vorlesung **Prozessleittechnik** an der Hochschule Düsseldorf. Die Anlagen, Regelkreise und Stellglieder aus dem Skript liegen hier als Modelle, die Sie in [fabelica](fabelica.md) öffnen, simulieren, von Hand bedienen und linearisieren. Jede Übung nennt den Abschnitt des Skripts, aus dem sie stammt. Sie stellt zuerst Aufgaben zum Rechnen, dann zum Ausprobieren in fabelica, und hat die Lösung zum Aufklappen.

## So arbeiten Sie mit einer Übung

1. Installieren Sie fabelica (siehe [fabelica kurz](fabelica.md)) und binden Sie die Bibliothek der Übungen ein (siehe unten).
2. Öffnen Sie das Modell der Übung auf der Startseite von fabelica unter **lectures › HSD.EI.PLT**. Oder laden Sie es herunter (Link oben auf der Seite) und öffnen Sie es mit **File › Open…**.
3. Rechnen Sie die Aufgaben zuerst von Hand. Prüfen Sie dann in fabelica, ob die Anlage tut, was Ihre Rechnung sagt. Wenn nicht, finden Sie heraus, warum.

## Die Bibliothek einbinden

Die Modelle aller Übungen liegen in der Modelica-Bibliothek **lectures**, im Paket `lectures.HSD.EI.PLT.Examples`.

1. Öffnen Sie in fabelica **Modelica Libraries…** (++cmd+comma++, unter macOS im Menü fabelica, sonst im Menü File).
2. Klicken Sie unter **This project** oder **Every project** auf **Add from GitHub…**, tippen Sie `Fab21-Hochschule-Dusseldorf/plt-lecture-fabelica` und klicken Sie **Find its versions**.
3. Wählen Sie die Version Ihres Semesters (wenn die Vorlesung keine nennt: die oberste) und klicken Sie **Install**.

Die Startseite zeigt die Übungen dann unter **lectures › HSD.EI.PLT**; das Feld darüber findet eine nach Namen oder Beschreibung (z. B. `Mischventil`). Eine installierte Bibliothek bleibt, wie sie heruntergeladen wurde: Ändern Sie ein Modell, gilt das nur in seinem Fenster. Zum Weiterbauen laden Sie es von der Seite der Übung herunter. Eine neuere Version holen Sie unter **Modelica Libraries…** mit **Version…**.

## Übungen

### Thermodynamik

- [3-Wege-Mischventil](thermo/mischventil.md): Massen- und Energiebilanz, Stellung und Verhältnis, Wärmeverlust, Temperaturregelung.
- [Wärmeübertrager: Datenblatt und k-Wert](thermo/waermetauscher.md): Datenblatt vervollständigen, k aus der logarithmischen Temperaturdifferenz, Betriebspunkt und Teillast im Modell, Temperaturverlauf, Gleichstrom und ein zu grobes Modell.
- [Plattenwärmeübertrager](thermo/plattenwaermetauscher.md): Auslegung mit der logarithmischen Temperaturdifferenz, Gleich- und Gegenstrom, Temperaturverlauf gegen die analytische Lösung, Verschmutzung, Störungen im Trend, Temperaturregelung mit gleichprozentigem Ventil.
- [Verdichter: adiabate Kompression](thermo/verdichter.md): isentrope Handrechnung gegen den Verdichter K101 mit Kennlinie, Polytropenexponent und temperaturabhängigem c_p.
- [Wärmepumpe](thermo/waermepumpe.md): Kreisprozess mit R134a im log-p-h-Diagramm, COP und Drücke aus der laufenden Anlage, Überhitzungsregelung über das Expansionsventil.
- [Heißdampf-Anlage: Kessel und Überhitzer](thermo/heissdampf.md): Dampftafel, MSR-Stellen und Heizleistungen der Heißdampf-Anlage; HD100 mit Druck-, Füllstands- und Temperaturregelung, Leistungsbilanz und Lastsprung.
- [Rührkesselreaktor (CSTR)](thermo/cstr.md): exotherme Reaktion, Energiebilanz, Kühlwasserausfall, Runaway und warum das Schließen des Zulaufs allein nicht schützt.

### Regelungstechnik

- [PT1-Glied am Behälter](regelung/pt1-behaelter.md): Behälter mit Wurzel-Ablauf linearisiert, Zeitkonstante und Verstärkung über dem Arbeitspunkt, kleine und große Sprünge gegen das PT1.
- [Reglerauslegung](regelung/reglerauslegung.md): PI-Füllstandsregler von Hand und mit pidtune einstellen, Stabilitätsreserven, Anti-Windup, Vorfilter und Vorsteuerung.
- [Zweipunktregler](regelung/zweipunktregler.md): Raumheizung mit Hysterese, Schaltperiode über der Hysteresebreite, Überschwingen durch den Heizkörper.
- [Hausheizung mit Störgrößenaufschaltung](regelung/hausheizung.md): Thermostat am Anschlag, Heizkurve als Störgrößenaufschaltung, Stör- und Stellverhalten linear.
- [Störgrößenaufschaltung](regelung/stoergroessenaufschaltung.md): Rührkessel mit Heizmantel, die Übertragungsfunktion des Skripts gegen fabelicas Linearisierung, dann die Aufschaltung der Außentemperatur bauen und messen.
- [Kaskadenregelung](regelung/kaskade.md): Temperatur über den Heizwasserstrom, Druckstörung mit und ohne Kaskade, Innen- und Außenkreis nacheinander mit der linearen Analyse auslegen.
- [Split-Range-Regelung](regelung/split-range.md): Heizen und Kühlen mit einem Regler, Anfahren, Reaktionswärme, Teilungspunkt, Totzone, Überlappung und Sicherheitsstellungen.
- [Totzeit und Smith-Prädiktor](regelung/totzeit.md): Förderband mit Bandwaage, Totzeit im Frequenzgang, kritische Verstärkung, Smith-Prädiktor und seine Grenzen.
- [Sensordynamik](regelung/sensordynamik.md): träger Temperaturfühler (PT2) im Regelkreis, wahre Temperatur gegen Messwert, verlorene Phasenreserve, Identifikation aus t50 und t90.

### Aktorik

- [Ventil und Anlagenkennlinie](aktorik/ventil.md): Rohr und Reynoldszahl, Druckverlust, Kvs-Auswahl, Ventilautorität, Betriebskennlinie, Linearisierung, Kavitation.
- [Pumpe](aktorik/pumpe.md): Betriebspunkt, Affinitätsgesetze, Drossel-, Bypass- und Drehzahlregelung im Energievergleich.

### Labor

- [Praktikum: Füllstandsregelung](labor/fuellstand.md): Strecke nach R&I, Verriegelungen, P-Regler aus SUB und MUL, Kopplung mit einer Soft-SPS über OPC UA.
- [Praktikum: Modellprädiktive Regelung auf der SPS](labor/mpc-sps.md): Strecke linearisieren, modellprädiktiven Regler erzeugen und erproben, als PLCopen XML exportieren, auf einer SPS laufen lassen, die Strecke über PROFINET gekoppelt.
