Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): die endlichen Tests von E₁₁ durch kurze Herleitungen ersetzen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Für den geplanten F₂-Eintrag (Fassung 1: 44/9, 50, 55, 94) fehlt in Lean vor allem der Rest von E₁₁ (11,21). `IsConstMat` ist hergeleitet, Rang drei ist ausgeschlossen, Rang eins ist der einzige Fall (`erkundung/char2-allgemein/opus-lean-e11-festigkeit.md`, #1986). Was bleibt, stützt sich in der Prosa auf zwei Rechnerlisten:
- **Astra §5.1** (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`): Projektion auf fünf rechte Koordinaten, 117 Paare, 33 nach dem ersten Normalentest, 48 Pfadebenen.
- **Astra §6** (u ≤ 1): 651 Flachs aus zwei Spalten und die Liste mit 1834 Flachs.

Solche Listen sind in Lean teuer. Opus formalisiert parallel (Auftrag `opus-lean-e11-rang-eins`) und nimmt eine kürzere Herleitung gern auf.

Neue Werkzeuge, die helfen könnten, alle aus deiner Architektur `chatgpt-f2-architektur.md`:
- der H-Quadrikpreis (G3);
- das Festigkeitslemma §2.3 (fester Y-Träger, Ausnahmeblock);
- die Bildraum-Kompression aus m = 19 und A₁₀.

Die Architektur wird gerade von Opus gegengelesen.

## Ziel

Ein Ziel: Ersetze den Rechnertest von Astra §5.1 durch eine kurze strukturelle Herleitung oder durch einen viel kleineren endlichen Test. Dasselbe, falls es danach noch geht, für Astra §6. Ein kleinerer Test heißt hier: wenige Fälle mit je einem kurzen Zertifikat, das `decide` in Lean tragen kann.

**Abbruchregel:** Wenn nach drei Ansätzen keine Ersetzung für §5.1 steht, brich ab. Benenne dann genau, welcher Teil der Liste strukturell nötig ist und warum.

## Lieferung

- Einen Bericht `chatgpt-e11-endtests-kurz.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
