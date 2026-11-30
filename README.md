# Prozessleittechnik mit fabelica

Übungen zur Vorlesung Prozessleittechnik (HS Düsseldorf): eine Modelica-Bibliothek für
[fabelica](https://github.com/Fab21-Hochschule-Dusseldorf/fabelica) und ihre Seiten. Je Übung eine Seite
(`docs/<kapitel>/<übung>.md`) mit Aufgaben und Lösung, ihre Modelle im Paket `lectures.HSD.EI.PLT.Examples`
(`modelica/lectures/HSD/EI/PLT/Examples/`, auf den Seiten über `docs/models` zum Herunterladen) und die
Bilder aus fabelica (`docs/img/<übung>/`, abgespielt von `docs/scenes/<übung>.js`).

**In fabelica:** **Modelica Libraries… › Add from GitHub…** `Fab21-Hochschule-Dusseldorf/plt-lecture-fabelica`:
die Startseite zeigt die Übungen unter **lectures › HSD.EI.PLT** (die Modelle in einem Paket `Examples`, mit
Experiment). Aus einem Klon: **Add a folder…** `modelica/` (nicht das Repository selbst: `docs/models`
verweist auf dieselben Modelle). **Seiten:** https://fab21-hochschule-dusseldorf.github.io/plt-lecture-fabelica/, gebaut und
veröffentlicht von `.github/workflows/pages.yml` (Settings › Pages › Source: GitHub Actions).

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve                       # Vorschau: http://127.0.0.1:8000/
.venv/bin/mkdocs build --strict && python3 scripts/check-docs.py site && node scripts/check-math.js
scripts/check-models.sh                      # jedes Modell läuft in fabelica (--mo-run)
scripts/shots.sh mischventil                 # die Bilder einer Übung neu (braucht ../nomosim)
```

Die Seite liest auch von `file://` (Suche eingeschlossen) und lädt nichts von Dritten: KaTeX und
der Such-Shim werden beim Bauen geholt (Material-Plugin `privacy`). `site/` (nicht im Repository) ist
die gebaute Seite zum Weitergeben: `site/index.html` öffnen.

Eine Version für ein Semester ist ein Tag (`git tag ws2026 && git push --tags`), den die Studierenden in
fabelica wählen. `corpus/` hält die Referenzläufe der Modelle, gegen die fabelicas Release sie prüft.
Wie eine Übung geschrieben wird: [AUTHORING.md](AUTHORING.md).
