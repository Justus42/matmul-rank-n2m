Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: echte Verfahren mit t_λ > 0 und knappem Abstand zu (9)

Modell: Gemini 4 Neon, Reasoning hoch. Bis zu sechs Rechenblöcke zu je höchstens 30 Minuten. Keine Fremdmodelle.

Ergebnisdatei `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md` mit Skripten im selben Ordner, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Deine Empirie (`quadratisch/antigravity-empirie-rangschranke.md`) fand in 163 Verfahren keine Verletzung von (9): 4t_λ ≤ 4d_Y + d + 3g. Du hast aber selbst gezeigt, dass (9) für r ≥ 19m/3 automatisch gilt (§2.2). Alle 18 Verfahren mit t_λ > 0 liegen in diesem Bereich, und ihr Abstand ist groß (S₉ ≥ 256).

Fable (`quadratisch/fable-rangschranke.md`) hat (9) nicht hergeleitet. Der kleinste offene Fall ist der erste Test d = d_Ω = 1, g = d_Y = 0 (§2.4). Ein Verfahren in diesem Profil mit t_λ ≥ 1 würde (9) verletzen. In Fables Flip-Stichprobe für m = 3 war überall H_λ = 0.

Die Empirie testet (9) also noch nicht dort, wo es darauf ankommt.

## Ziel

Echte, voll Brent-geprüfte Verfahren für ⟨3,2,m⟩ (SC, FE, gute Richtung λ wie bisher) mit **H_λ ≠ 0, möglichst t_λ ≥ 1, und kleinem Abstand** S₉ = (4d_Y + d + 3g) − 4t_λ. Vorrang haben:

1. **Reines d-Stratum:** g = d_Y = 0 mit H_λ ≠ 0. Jedes solche Verfahren mit 4t_λ > d_Ω verletzt (9).
2. **Kleines Verhältnis:** wenig g und d bei t_λ ≥ 1, gemessen am Quotienten 4t_λ / (4d_Y + d + 3g).
3. **Kurze Länge:** r < 19m/3, möglichst nahe 5m.

**Achtung:** Direkte Summen mit HK-Blöcken drücken r/m unter 19/3, ändern aber den Abstand S₉ nicht. Sie zählen hier nicht als Fortschritt. Gesucht ist ein kleiner Abstand, nicht ein kleines r/m.

## Ansätze (Vorschläge, frei wählbar)

- **Verdichten:** deine aktiven Blöcke (`Active(3,2,15)`, `Active multi-H`, `Active deg2-H`) schrittweise kürzen. Summanden einzeln entfernen, die γ neu lösen und t_λ sowie S₉ verfolgen.
- **Kurze Startpunkte:** Flip-Wanderungen mit Plus-Schritten von HK, Strassen-Blöcken und ihren Summen für m = 3 bis 8. Die Zielfunktion belohnt H_λ ≠ 0 und bestraft g und d.
- **Gezielte Konstruktion im reinen d-Stratum:** α-/β-Splits, die eine z-lineare Relation in J erzeugen, sodass H_λ ≠ 0 wird.

## Bericht

- Was versucht wurde, mit Zahlen: Anzahl Verfahren, Verteilung von (r/m, g, d_Ω, d_Y, dim H_λ, t_λ, S₉).
- Die zehn Verfahren mit dem kleinsten Abstand S₉ bei t_λ ≥ 1, dazu alle mit H_λ ≠ 0 im reinen d-Stratum. Jedes vollständig als Datei oder per Seed reproduzierbar.
- Jede Verletzung von (9) mit vollständigen Daten und einer zweiten, unabhängigen Prüfung in einem anderen Körper.
- Ausdrücklich: Bleibt eine Verletzung aus, ist das kein Beweis.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/quadratisch/antigravity-empirie-rangschranke.md` und die drei Skripte `antigravity-empirie-*.py` im selben Ordner
- `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` §1, §2.4 und §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skripte im Ordner, Rohausgaben im Bericht.
