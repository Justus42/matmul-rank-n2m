Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Actions-Workflow für die Lean-Pakete unter `paket-a9-*`

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Anlass

Die Lean-Pakete zum Starrheitssatz liegen unter `erkundung/steigung-150-31/lean/paket-a9-<x>/`. Ihr Autor baut sie lokal, indem er die Dateien vorübergehend nach `lean/YangBounds/` kopiert (Rezept in Bericht 11). `lean-project.yml` wird von solchen Änderungen ausgelöst, baut aber nur `lean/`. Die Pakete werden in Actions also nicht kompiliert. Das soll ein eigener Workflow ändern.

## Leseliste

- `.github/workflows/lean-project.yml` und `.github/scripts/lean_report.py`: Daraus übernimmst du Toolchain, Caches, Mathlib-Cache und Axiomausgabe.
- `erkundung/steigung-150-31/lean/paket-11/bericht-11.md`, Abschnitt „Build“.
- `erkundung/steigung-150-31/lean/paket-a9-a/bericht-a9-a.md` und `RigidFrameA.lean`, nur den Kopf mit den Importen. Paket A ist der erste Testfall.

## Ziel

Ein neuer Workflow `.github/workflows/erkundung-pakete.yml`:

1. **Auslöser:** `pull_request` und `push` auf `main`, jeweils mit Pfaden unter `erkundung/steigung-150-31/lean/paket-a9-*/**` und der Workflow-Datei selbst. Dazu `workflow_dispatch`.
2. **Modulliste:** Eine Textdatei `erkundung/steigung-150-31/lean/paket-a9-module.txt` legt fest, was gebaut wird. Je Zeile steht ein Quellpfad unter `erkundung/`, in Bauordnung. Abhängigkeiten aus anderen Paketen, etwa P11/`NineShortAnyChar.lean`, stehen mit drin. Jedes neue Paket ergänzt diese Datei um seine eigenen Zeilen, und nur das.
3. **Bau:** In der Checkout-Kopie werden die gelisteten Dateien nach `lean/YangBounds/` kopiert. Eine Datei, die dort schon liegt, wird nicht überschrieben: Ist sie bytegleich, ist das in Ordnung, sonst schlägt der Lauf fehl. Danach `lake build` für genau die gelisteten Module. Nichts wird zurück ins Repo geschrieben.
4. **Prüfungen:** Der Lauf schlägt fehl bei einem Baufehler, bei jeder Warnung „declaration uses 'sorry'“ in den gelisteten Modulen und wenn `#print axioms` für einen Satz aus diesen Modulen mehr nennt als `propext`, `Classical.choice` und `Quot.sound`. Die Axiomausgabe kommt als Tabelle in die Job-Zusammenfassung. Dafür kannst du `lean_report.py` verwenden, wenn es passt, sonst ein kleines eigenes Skript unter `.github/scripts/`.
5. **Unverändert bleiben:** `lean-project.yml`, `lakefile.toml`, `lake-manifest.json` und alles unter `lean/` im Repo.

## Nachweis

Der Workflow muss im Pull Request mindestens einmal grün laufen, mit Paket A als Inhalt der Modulliste. Ist PR #926 (Paket A) noch nicht gemergt, nimm die Dateien von dessen Zweig `claude/upbeat-dijkstra-h7cg4o` nur für den Test und lass sie aus deinem PR heraus. Die Modulliste nennt dann trotzdem die künftigen Pfade.

Zusätzlich ein Negativtest: Ein Testcommit mit einem `sorry` in einer Kopie muss den Lauf rot machen. Diesen Commit nimmst du danach wieder zurück, ohne Force-Push.

## Grenzen

- Rechenblöcke dauern höchstens 30 Minuten.
- Keine Änderung an anderen Workflows.
- Wenn Actions-Minuten oder der Cache nicht reichen, liefere den Workflow mit einem Bericht über den Stand.

## Abgabe

Öffne einen Pull Request an `main` mit genau drei Dingen: der Workflow-Datei, der Modulliste und gegebenenfalls einem Skript unter `.github/scripts/`. Die Beschreibung ist Deutsch und hat diese Teile:

- den Bauweg;
- Links zum grünen Lauf und zum roten Negativlauf;
- die Anleitung für spätere Pakete in einem Satz.

PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil. Lesenotiz und LOG schreibt der Begleitchat.
