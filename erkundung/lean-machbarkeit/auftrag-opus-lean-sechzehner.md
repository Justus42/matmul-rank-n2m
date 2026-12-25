Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Was spart ein einheitlicher Satz „Ersparnis eins erzwingt m ≥ 16“ in Lean?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`, dann `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` (dein Plan) und `opus-machbarkeit-f2-eintrag.md`.

## Frage

Dein Plan schätzt den Lean-Aufwand für 60 und 65 auf 56 bis 106 Sitzungen. 70 und 75 kommen noch dazu, über die Fallanalysen der Profile 14.x und 15.x.

Angenommen, es gibt einen Satz „k = 1 über F₂ ⇒ m ≥ 16“. Wie viel davon entfällt dann, und was bleibt?

## Aufgabe

Schätze nur, beweise nichts.
1. **Gliederung:** Gliedere einen solchen Satz nach dem heutigen Stand in Bausteine:
   - straffe Seite: S1–S4, Satz G mit Keimpaaren bis 15, Defektprofile;
   - Klasse θ ≥ 1: theta-Karte, Dots Sätze A und B, Ein-Normalen-Lemma, Lemma P und Satz Z, V-h-Reduktion.

   Die Fundstellen stehen in `erkundung/stand.yml` und in `erkundung/moonshots/claude/`.
2. **Schätzung je Baustein:**
   - Lean-Aufwand in Sitzungen;
   - was ist endliche Rechnung (decide, Zertifikat), was ist lineare Algebra über F₂, was ist allgemein in m;
   - welche vorhandenen Lean-Pakete (`erkundung/char2-allgemein/lean/paket-*`, `lean/`) tragen schon.
3. **Szenarien:** Vergleiche drei Fälle:
   - (a) der bisherige Plan, Profil für Profil;
   - (b) der volle einheitliche Satz;
   - (c) einheitlich nur die Klasse θ ≥ 1, die straffe Seite weiter fallweise.
4. **Den größten Hebel benennen:** Welcher einzelne Baustein spart in Lean am meisten, wenn er einheitlich bewiesen wird?

## Lieferung

- Genau eine Datei `erkundung/lean-machbarkeit/opus-lean-sechzehner.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Tafel der Szenarien am Anfang. Kennzeichne jede Aussage als hergeleitet, übernommen oder geschätzt.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-lean-sechzehner` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Keine Fremdmodelle. Keine Workflow-Datei.
