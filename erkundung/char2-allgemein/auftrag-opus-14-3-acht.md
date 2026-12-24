Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3 mit θ ≥ 1, die erfüllbare Kopplung bei (8, 8, 8)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Die folgenden Berichte sind nicht gegengelesen.
- `erkundung/char2-allgemein/opus-14-3-kappa.md` §5 und `opus-14-3-h3.md` §§3.3, 5.
- An drei Stellen ist das Kopplungsmodell bei den Schranken (u_c) = (8, 8, 8) erfüllbar, auch mit Lemma S an allen ℰ-Urbildern:
  - H2 (b), „billig + billig“;
  - H3b, „billig c₀ / billig d“ bei β = (9, 8, 6);
  - H3b, zwei billige Kollisionen in c₀ bei β = (11, 6, 6).
- Nach kappa §5.2 braucht ein Widerspruch dort Information, die nicht über ℰ läuft.

## Ziel

Ein Ziel: **Finde die fehlende Bedingung bei (8, 8, 8) und entscheide damit mindestens eine der drei Zeilen.**

Mögliche Wege, frei wählbar:
- Nimm die Modelle, die der Löser bei (8, 8, 8) findet, als Kandidaten. Prüfe, ob sie sich zu einem wirklichen Verfahren der Länge 69 ergänzen lassen. Dazu gehören:
  - die Paarbasis (E4 in `opus-14-3-h3.md`);
  - die Paketgerade (E3);
  - die Hüllen δ;
  - (IH_14) an Teilformaten.
- Leite aus dem Scheitern eine Bedingung ab, die alle Modelle trifft, und nimm sie ins Kopplungsmodell auf.
- Schaffst du das nicht für alle, beschreibe die Bahn der Modelle bis auf Symmetrie. Benenne, was ein Verfahren dort zusätzlich bräuchte.

Weitere Vorgaben:
- Eingänge: (IH_14) und die genannten Berichte. R₂(14) ist kein Eingang.
- SAT-Rechnungen nur mit nachgeprüften Modellen. Prüfe die Kodierung gegen eine direkte Rechnung und rechne Gegenproben, wie in `opus-14-3-kappa/`.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-14-3-acht.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Dazu ein gleichnamiger Ordner mit POSIX-`run.sh`:
  - Rückgabecode 0, auch mit PYTHONSAFEPATH;
  - fehlende Python-Pakete in einer eigenen venv unter `$TMPDIR`, Aufruf über deren `bin/python`;
  - pip ohne geerbtes `PIP_TARGET` aufrufen;
  - Referenzen und Gegenproben.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-acht` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle. Rechenblöcke dauern höchstens 30 Minuten.
