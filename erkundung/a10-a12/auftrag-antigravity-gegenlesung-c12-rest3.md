Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung Astra, C₁₂ Rest Nr. 3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-c12-rest3`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Gegenstand

Astras Bericht `erkundung/a10-a12/codex-astra-c12-rest3.md` mit Programmen unter `codex-astra-c12-rest3/` (`search.cpp`, `lift.cpp`, `run.sh`) und Versuchsnotiz `versuche/V-C12-rest3-projektion.md`. Er schließt Rest Nr. 3 von C₁₂ über F₂ aus (Tabelle der Reste in `opus-moonshot-c12.md`): nach Projektion längs des konstanten Teils bleibt eine Normalform, und in jeder Vervollständigung der sieben nötigen Stellen passen höchstens zehn Ω-Stellen, gebraucht 17. Der Begleitchat hat `run.sh` nachgelaufen, die Ausgaben sind zeichengleich. Die Rechnung ist doppelt gezählt; Gegenstand ist vor allem die Prosa-Reduktion davor.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Punkt: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel).

1. **§1, übernommene Eingänge:** Stehen sie in den genannten Quellen (`fable-c12-neuer-ansatz.md`, `chatgpt-c12-f2-e11-hebel.md`, `opus-moonshot-c12.md`, `antigravity-c12-reste.md`, `chatgpt-c12-lemma-b.md`, `fable-c12-quotient-222.md`) in genau der Form, in der Astra sie benutzt? Besonders Lemma B mit dem Ausschluss von Grad zwei und die Abwesenheit linearer Annullatoren von U.
2. **§1, hergeleitet:** die Signaturbedingung (Rang zwei, Bijektion auf dem Kern modulo B) als notwendig und hinreichend; die Einbettung X ⊂ V ⊗ Λ.
3. **§2, Projektion:** det M(c(1, Z)) ≠ 0, h ≥ 2, die beiden Punktbedingungen, die Vergrößerung auf B′ und F (erfasst sie wirklich alle inaktiven Stellen?), die Lösungsformeln für e = 0 und e = 1, und dass die Bahnsuche alle Teilräume bis auf GL₃ × GL₃ erfasst.
4. **§3, Normalform:** die Zeilentypen I bis III, die Forderung „je zwei verschiedene P je Typ“ und die nötige inaktive Stelle; sind die sieben Stellen wirklich in jeder Lösung enthalten?
5. **§4, Hebung:** Sind die Symmetrieschritte (GL(L), Reihenfolge-Normierung in C) zulässig, sodass `lift.cpp` keinen Fall auslässt? Lies den Code an den Stellen, die der Bericht nennt (`path`, `addChannel`, `contains`, `recount`).

Benenne, wo F₂ gebraucht wird, und ob ein Schritt stillschweigend mehr verlangt, als die Quellen geben.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen, etwa ob sich der Weg auf Nr. 4 bis 6 übertragen lässt. Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/a10-a12/antigravity-gegenlesung-c12-rest3.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
