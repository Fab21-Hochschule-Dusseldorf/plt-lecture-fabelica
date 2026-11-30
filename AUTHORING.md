# Eine Übung schreiben

Vorbild ist die fertige Übung **3-Wege-Mischventil**: [docs/thermo/mischventil.md](docs/thermo/mischventil.md),
ihr Modell [docs/models/M101.mo](docs/models/M101.mo) (mit Lösung [M101R.mo](docs/models/M101R.mo)) und ihre
Szene [docs/scenes/mischventil.js](docs/scenes/mischventil.js). Lies sie ganz, bevor du schreibst.

## Was zu einer Übung gehört

| Datei | Inhalt |
|---|---|
| `docs/<kapitel>/<übung>.md` | die Seite: `thermo/`, `regelung/`, `aktorik/`, `labor/` |
| `modelica/lectures/HSD/EI/PLT/Examples/<ID>.mo` | das Modell, mit dem die Studierenden anfangen; dazu `<ID>R.mo` o. ä. für Lösungen, die eigene Modelle brauchen. `docs/models` verweist dorthin (Downloads der Seiten) |
| `docs/scenes/<übung>.js` | die Szene, die die Bilder aus fabelica macht |
| `docs/img/<übung>/*.png` | die Bilder (macht `scripts/shots.sh <übung>`, nie von Hand) |

## Die Seite

Deutsch, Sie-Form, knapp und fachlich. Aufbau wie beim Mischventil:

1. Titel, dann eine Zeile **Skript:** (Kapitel und Abschnitt, aus dem die Übung stammt) · **Modell:** (Links) · **Dauer:**.
2. Ein Absatz: worum es geht, und was die Simulation über die Rechnung hinaus zeigt.
3. `## Die Anlage`: Bild des Diagramms, die Bauteile in einer Liste, eine Tabelle der Eingänge (Signal, Bedeutung, Startwert), die Ausgänge.
4. `## Aufgaben`, nummeriert und **fett** betitelt:
    - zuerst die Rechenaufgaben des Skripts, mit dessen Zahlen;
    - dann Aufgaben in fabelica, mit konkreten Schritten (Menüs und Knöpfe **fett**, wie sie in fabelica heißen: Design, Simulate, Real time, Run, Pacing, Signals, Linear analysis, steady state, …);
    - dann Fragen, die zum Nachdenken zwingen: Warum weicht die Simulation von der Rechnung ab? Was passiert, wenn …?
5. `## Hinweise`: Stolpersteine.
6. `## Lösung`: je Aufgabe ein aufklappbarer Block `??? success "…"`, mit Rechenweg in Formeln und den Werten aus fabelica, an passender Stelle mit Bild.

Formeln: `$…$` und `$$…$$` (KaTeX), Dezimalkomma als `1{,}2`. KaTeX ist strenger als LaTeX: `80\,{}^\circ\mathrm{C}`
(nicht `\,^\circ`), `Q_{\max}` (nicht `Q_\max`); `node scripts/check-math.js` prüft alle Formeln. Verschachtelte Listen mit **4** Leerzeichen einrücken.
Bilder: `![Alt-Text, der beschreibt, was man sieht](../img/<übung>/01-….png)`. Alt-Text ohne eckige Klammern.

**Jede Zahl in einer Lösung kommt aus einem Lauf**, nicht aus dem Kopf: `--mo-run` oder `--mo-lin` (siehe unten).
Wo das Skript eine Zahl hat, vergleiche: Stimmt die Simulation, sag es. Weicht sie ab, erkläre warum (Modellannahmen, Stoffwerte, Dynamik).
Das Skript liegt unter `$SKRIPT` (siehe unten); zitiere es nicht wörtlich seitenweise, sondern nenne den Abschnitt.
**Fehler im Skript** werden im Skript korrigiert (in seiner LaTeX-Quelle), nicht auf der Seite kommentiert: Die Seite rechnet
mit den korrigierten Werten. Arbeiten mehrere zugleich, meldet jeder seine Funde (Datei:Zeile, Fehler, Korrektur), und einer korrigiert.

## Das Modell

- Die Modelle sind Klassen der Bibliothek `lectures` (`modelica/lectures/`), jede Datei beginnt mit
  `within lectures.HSD.EI.PLT.Examples;`. fabelicas Startseite zeigt die Modelle mit `annotation(experiment(…))`;
  ein Teil, den andere Modelle platzieren, hat keins.
- Eine Schaltung (SPICE) als `.asc` neben dem Modell, mit Ports, ist ein SPICE-Block, den das Modell platziert;
  so gelangt sie mit der Bibliothek zu den Studierenden.
- Bauteile aus der **Fabelica-Bibliothek** (in fabelica: `/Users/proto/projects/nomosim/src-tauri/modelica/Fabelica/package.mo`,
  erzeugt von `scripts/library.py` dort; die Anlage unter `Fabelica.Process`, dazu `Fabelica.Thermal`, `Fabelica.Automation`,
  `Fabelica.Media`, `Fabelica.Interfaces`; nachzuschlagen in `docs/reference/library.md` dort) und der **Modelica Standard Library** 4.1 (Regler `Modelica.Blocks.Continuous.LimPID`,
  Logik `Modelica.Blocks.Logical.*`, Ablaufketten `Modelica.StateGraph`, Quellen `Modelica.Blocks.Sources.*`).
  Beispiele zum Abschauen: `/Users/proto/projects/nomosim/examples/*.mo` (T101, LC101, HX201, T301, P501, B401).
- Kennzeichen nach R&I: Bauteile klein (`tv103`, `fm101`, `lic101`), Signale an der Grenze des Diagramms groß
  (`TV103_Y` Stellgröße von außen, `TI103_PV` Messwert, `LIC101_SP` Sollwert). Eine ID je Übung, die es in
  fabelica noch nicht gibt (nicht T101, LC101, HX201, T301, P501, B401).
- Eingänge, die die Studierenden von Hand setzen sollen, als `Fabelica.Interfaces.RealInput`/`BooleanInput` mit
  `start`, `min`, `max` und deutscher Beschreibung; Messwerte als `RealOutput`.
- Jedes Bauteil mit `annotation(Placement(…))`, jede Verbindung mit `Line(points = …)`, deren Enden genau auf
  den Anschlüssen liegen. Fluidleitungen `color = {168, 123, 0}, thickness = 1`, analoge Signale
  `color = {37, 99, 235}`, binäre `color = {124, 58, 237}, pattern = LinePattern.Dash`. Ordentlich: links nach
  rechts, keine Linie durch ein Bauteil, Beschriftungen ohne Überlappung. Prüfe das am Bild der Szene.
- Beschreibungsstrings deutsch. `annotation(experiment(StopTime = …, Interval = …))` passend zur Übung.
- Ein Analysepunkt an einer Signalverbindung: `annotation(Line(…), __fabelica(analysis = "loop"))` (oder `"in"`, `"out"`).

## Prüfen ohne Fenster

```sh
B=/Users/proto/projects/nomosim/src-tauri/target/release/fabelica
M=modelica/lectures/HSD/EI/PLT/Examples
$B --mo-run $M/M101.mo --at 0,60,120 TI103_PV FI101_PV "tank.T - 273.15" 2>/dev/null
$B --mo-lin $M/M101R.mo --from-run 2>/dev/null      # --in NAME, --out NAME, --trim, --full
scripts/check-models.sh                                       # alle Modelle laufen
```

Ausgabe JSON (Warnungen von rumoca gehen nach stderr). Ein Modell immer über seinen Pfad in `modelica/` starten,
nicht über den Symlink `docs/models/` (fabelica sucht von dort aus das Paket an der falschen Stelle).
`--mo-lin` eines Modells im Paket braucht ein fabelica nach 0.3.0 (fabelica PR #10).
Parameter ausprobieren: Kopie des Modells in deinem Arbeitsordner (Scratchpad) mit `sed` ändern und laufen
lassen, nicht das Original; in der Kopie die `within`-Zeile streichen (mit ihr kollidiert sie mit der
gleichnamigen Klasse der Bibliothek).
Baue fabelica **nicht** neu und ändere nichts im Arbeitsbaum von `/Users/proto/projects/nomosim`.

## Wenn der Fabelica-Bibliothek oder rumoca etwas fehlt

- **Fabelica-Bibliothek:** in einem eigenen Worktree von fabelica arbeiten (`git -C /Users/proto/projects/nomosim worktree add
  ../nomosim-<thema> -b plt-<thema>`), dort `scripts/library.py` ändern und
  `python3 scripts/library.py src-tauri/modelica/Fabelica/package.mo` und `python3 scripts/library-reference.py`
  (ihre Referenz, `docs/reference/library.md`) erzeugen. Testen mit
  `$B --mo-run … --lib ../nomosim-<thema>/src-tauri/modelica` (die Fabelica-Bibliothek dort ersetzt die eingebaute).
  Auf dem Branch committen, nicht pushen, nicht mergen. Neue Klassen im Stil der vorhandenen (Namen und
  Parameter wie dort; Beschreibungen englisch wie der Rest der Bibliothek).
- **rumoca** (der Modelica-Compiler): Fehler werden in unserem Fork behoben, nie upstream gemeldet. Eigener
  Worktree von `/Users/proto/projects/rumoca` (`git worktree add ../rumoca-<thema> -b plt-<thema> fabelica`),
  Test in rumocas eigenen Tests, committen, nicht pushen.
- Melde in deinem Bericht genau, was auf welchem Branch liegt. Gemergt wird zentral.

## Bilder

```sh
scripts/shots.sh <übung>       # wartet, bis keine andere Szene läuft (Lock), dann fabelica-Entwicklungsversion
```

Szene nach dem Vorbild `docs/scenes/mischventil.js`; `model(app, "<ID>.mo")` aus `lib.js` öffnet ein Modell.
Store-Funktionen: `/Users/proto/projects/nomosim/src/store.ts` (`setMoMode`, `setPace`, `moSet`, `moStop`,
`addTrace` …), Szenen-API: `/Users/proto/projects/nomosim/src/scenes.ts`, weitere Szenen als Muster:
`/Users/proto/projects/nomosim/docs/scenes/*.js` (z. B. `level-loop.js` für die lineare Analyse).
Sieh dir jedes Bild an (Read auf die PNG) und verbessere Layout oder Szene, bis es gut aussieht.
Modelle, die eine noch nicht gemergte Änderung der Fabelica-Bibliothek brauchen, laufen in der Entwicklungsversion noch nicht:
Szene schreiben, nicht abspielen, im Bericht sagen.

## Abbildungen, die nicht aus fabelica kommen

Diagramme aus Laufdaten (log-p-h-Diagramm, Kennlinienfelder, Temperaturprofile): ein Skript
`scripts/figures/<übung>.py` (matplotlib aus `requirements-figures.txt`, in `.venv` schon installiert: `.venv/bin/python scripts/figures/<übung>.py`; holt seine Daten mit `--mo-run`), die Bilder nach
`docs/figures/<übung>/`. So lassen sie sich neu erzeugen, wenn sich ein Modell ändert. Nicht nach `docs/img/`
(dort nur, was eine Szene macht). Hell lesbar, Achsen mit Größe und Einheit, deutsche Beschriftung.

## Bauen und prüfen

```sh
.venv/bin/mkdocs build --strict -d <dein Scratchpad>/site      # nicht ins gemeinsame site/
python3 scripts/check-docs.py <dein Scratchpad>/site
node scripts/check-math.js                                    # jede Formel lässt sich setzen
```

`mkdocs.yml` (nav) und `docs/index.md` nicht ändern: nenne im Bericht die Einträge, sie werden zentral ergänzt.
Nicht committen (mehrere arbeiten zugleich in diesem Repository).
