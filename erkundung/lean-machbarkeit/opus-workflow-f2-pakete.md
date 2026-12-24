Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zum Auftrag opus-workflow-f2-pakete

Auftrag: `erkundung/lean-machbarkeit/auftrag-opus-workflow-f2-pakete.md`.
Lieferung: `.github/workflows/erkundung-f2-pakete.yml` (neu) und dieser Bericht. Keine andere Datei geändert, keine Fremdmodelle.

## Was die Datei tut

- **Job `resolve`** (ein Lauf): liest den Eingang `pr` über die Umgebungsvariable `PR_INPUT`, nie direkt im Shell-Text. Nur bei `workflow_dispatch` mit nicht leerem `pr` wird er geprüft: zulässig ist `^[1-9][0-9]{0,9}$` (reine Ziffernfolge, ohne führende Null, höchstens zehn Stellen). Sonst bricht der Lauf mit einer Fehlermeldung ab, bevor irgendetwas gebaut wird. Ausgaben: `ref` (leer, oder `refs/pull/<pr>/merge`) und `group` (`ref`, sonst `github.ref`) für die Concurrency.
- **Job `build`**, Matrix über die fünf Pakete (`include` mit `package` und `modules` = Pfad der Modulliste im Paketordner), `fail-fast: false`, `timeout-minutes: 120` wie im Vorbild, `concurrency` je Ref und Paket (`erkundung-f2-pakete-<group>-<package>`, `cancel-in-progress: true`).
  1. `actions/checkout@v4` mit `ref: needs.resolve.outputs.ref` (leer heißt: Standard-Checkout des Ereignisses).
  2. **Modulliste vorhanden?** Fehlt sie im gebauten Stand, schreibt der Schritt die Warnung `übersprungen: Modulliste fehlt (<Pfad>)` als Annotation und als Überschrift in die Job-Zusammenfassung; alle folgenden Schritte werden übersprungen, der Eintrag endet grün.
  3. Danach dieselben Schritte wie in `erkundung-n2n.yml`: Toolchain und Mathlib-Revision lesen, Caches, elan, `lake exe cache get` mit `git diff --exit-code` auf `lake-manifest.json`, `lakefile.toml`, `lean-toolchain`; Kopie der gelisteten Dateien nach `lean/YangBounds/` nur im Runner (`erkundung_pakete.py stage`, nie über eine abweichende Datei); `lake build` genau der gelisteten Module; `sorry-check` (Fehlschlag bei „declaration uses 'sorry'“); `gen-axioms` und `axiom-report` (Fehlschlag bei einer Achse außer propext, Classical.choice, Quot.sound).
  4. Zusätzlich zum Vorbild ein letzter Schritt `git diff --exit-code --stat`: keine verfolgte Datei im Checkout wurde verändert (die Kopien sind unverfolgt).
- `permissions: contents: read`; der Workflow schreibt nichts zurück. `.github/scripts/erkundung_pakete.py` wird unverändert benutzt.
- **Auslöser:** `pull_request` und `push` auf `main` mit den Pfaden `erkundung/char2-allgemein/lean/<paket>/**` der fünf Pakete und der Workflow-Datei; `workflow_dispatch` mit dem optionalen Eingang `pr`.
- Der Kopfkommentar beschreibt, wie man ein weiteres Paket aufnimmt (Modulliste im Paketordner, ein `include`-Eintrag, der Ordner in beiden `paths`-Listen), und nennt die Abhängigkeiten.

## Abhängigkeiten zwischen den Paketen

Festgestellt aus den Modullisten der Pull-Request-Stände und aus den `import`-Zeilen der neuen Dateien:

- **Keines der fünf Pakete hängt von einem anderen der fünf ab.** Keine Modulliste nennt eine Datei aus einem anderen der fünf Ordner, und keine neue Datei importiert ein Modul eines anderen der fünf.
- Jede Liste stellt stattdessen unveränderte Dateien älterer Pakete bereit, die auf `main` liegen:

| Paket | neue Module | bereitgestellte ältere Pakete |
|---|---|---|
| paket-sk | SKBound | paket-e11 (MovingSpaces), paket-lemma-f, paket-kubik, paket-f2-rest |
| paket-f2-arith | F2DefectArith | keine (nur Mathlib) |
| paket-a12 | A12Rest | Liste von paket-m11-rest: paket-lemma-f, paket-kubik, paket-f2-rest, paket-a10, paket-m11, paket-rahmenbruecke, paket-k5-k7, paket-k6-k7, paket-m11-rest |
| paket-f2-induktion | F2Induction, F2InductionLeaves | paket-lemma-f, paket-kopplungspreis, paket-kubik, paket-f2-rest, paket-a10, paket-m11, paket-rahmenbruecke, paket-k5-k7, paket-k6-k7, paket-e11, paket-e11-*, paket-m11-rest, paket-m19; dazu importiert F2Induction `YangBounds.PappusBinary16` aus dem Hauptbaum `lean/YangBounds/` |
| paket-fano-schutz | FanoGuard | paket-a10 |

Die Listen von paket-a12 und paket-f2-induktion überschneiden sich stark; jeder Matrix-Eintrag läuft auf eigenem Runner mit eigener Kopie, die Überschneidung stört nicht.

**Die Modullisten brauchen keine Änderung.** Ich habe sie nicht verändert.

## Ergebnis der Prüfung

- `actionlint` 1.7.12 (aus den Quellen gebaut) mit `shellcheck` 0.12.0 (Option `-shellcheck` gesetzt; an einem Gegenbeispiel bestätigt, dass shellcheck tatsächlich läuft): **kein Befund** für `erkundung-f2-pakete.yml`. Zum Vergleich ist auch `erkundung-n2n.yml` ohne Befund.
- YAML mit `yaml.safe_load` gelesen; Matrix enthält die fünf Pakete.
- Prüfregel für `pr` lokal mit den Eingaben leer, `2051`, `0`, `012`, `12;ls`, `1 2`, `12345678901`, `abc` durchgespielt: leer nimmt den Standard-Ref, `2051` wird angenommen, alle anderen werden abgewiesen.
- Lokale Probe ohne Lean: Für jeden der fünf Pull Requests habe ich `main` mit dem Kopf des Pull Requests zusammengeführt (konfliktfrei) und `erkundung_pakete.py stage` mit der jeweiligen Modulliste laufen lassen. Alle fünf werden ohne Fehler bereitgestellt (sieben, eines, dreiundzwanzig, dreiundsechzig und fünf Module), keine Datei kollidiert mit `lean/YangBounds/`, keine verfolgte Datei ändert sich, und jeder `import YangBounds.…` jedes gelisteten Moduls zeigt auf ein früher gelistetes Modul oder eine Datei des Hauptbaums.
- **Nicht ausgeführt:** `lake build`, der sorry-Check und der Achsen-Check. Ob die Pakete bauen, zeigt erst der Lauf in Actions.
- Im Lauf dieses Pull Requests liegen die Modullisten noch nicht auf `main`; alle fünf Einträge sollten mit „übersprungen: Modulliste fehlt“ grün enden.

## Läufe für die offenen Pull Requests nach dem Merge

Nach dem Merge dieser Datei auf `main`, je Pull Request einmal (#2051, #2052, #2054, #2055, #2057):

- **Weboberfläche:** Actions → „Lean build (erkundung F2 packages)“ → „Run workflow“ → Branch `main`, Feld `pr` = Nummer des Pull Requests (z. B. `2051`) → „Run workflow“.
- **gh CLI:** `gh workflow run erkundung-f2-pakete.yml --ref main -f pr=2051`
- **REST:** `gh api -X POST repos/Justus42/matmul-rank-n2m/actions/workflows/erkundung-f2-pakete.yml/dispatches -f ref=main -f 'inputs[pr]=2051'`

Der Lauf baut `refs/pull/<pr>/merge`, also den Stand „Pull Request zusammengeführt mit dem aktuellen `main`“; auf die Zweige der Pull Requests wird nicht gepusht. Alle fünf Matrix-Einträge laufen; gebaut wird nur das Paket, dessen Modulliste im Merge-Stand liegt, die anderen vier enden mit „übersprungen: Modulliste fehlt“.

## Hinweise

- `refs/pull/<pr>/merge` gibt es nur für offene Pull Requests ohne Merge-Konflikt. Bei einem geschlossenen oder konfliktbehafteten Pull Request schlägt der Checkout fehl.
- Mit `pr` stammt die Workflow-Datei von `main`, das Skript `.github/scripts/erkundung_pakete.py` und alle Lean-Dateien aber aus dem Merge-Stand (wie beim Vorbild für `pull_request`). Die Rechte bleiben `contents: read`, es werden keine Geheimnisse benutzt.
- Ein `pull_request`-Lauf und ein `workflow_dispatch`-Lauf zum selben Pull Request haben dieselbe Concurrency-Gruppe; der spätere bricht den früheren ab. Das ist gewollt, beide bauen denselben Stand.
- Sobald die Datei auf `main` liegt, löst auch ein neuer Push auf einen der fünf Zweige diesen Workflow aus, weil der Merge-Stand die Datei enthält.
- `.github/scripts/erkundung_pakete.py` steht nicht in den `paths`, weil der Auftrag nur die Paketordner und die Workflow-Datei nennt. Eine Änderung am Skript löst weiter `erkundung-n2n.yml` aus. Wer sie auch hier will, nimmt die Zeile in beide `paths`-Listen auf.
- Eine Änderung am Skript war nicht nötig.
