Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): A₁₀ über F₂ in Lean, Schritte K5 bis K7

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-A10-LEAN-a10.md`, `V-M11-LEAN-m11.md` und `V-RB-LEAN-rahmenbruecke.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-k5-k7`.

## Lage

Mit `paket-rahmenbruecke` (`opus-lean-rahmenbruecke.md`) bleibt für 50 ≤ R_{F₂}(⟨3,2,10⟩) in Lean nur `∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10 alg`, also (L), `PointS1` und zwei verschiedene nichtleere Relationen. Das sind Fables Schritte K5 bis K7 (`erkundung/a10-a12/fable-beweisarchitektur.md` §9.1: Lemma S mit dem Einschränkungsargument, Lemma H, Lemma P und Folgerung P1; Lemma R1 und R2 mit dem Quadrikargument für (L)). Die Tabelle „Offenes Ziel“ in `opus-lean-a10.md` nennt, woran jeder Teil hängt.

## Ziel

`RestA10 alg` für jedes Verfahren der Länge 49, also **50 ≤ tensorRank (ZMod 2) 3 2 10** ohne Zusatzannahme. Reihenfolge und Weg wählst du; wenn der Aufwand nicht für alle drei Teile reicht, nimm zuerst den, der für m = 11 (A₁₁) ebenso gebraucht wird.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Schließt das Ziel nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-k5-k7/` mit Modulliste `erkundung/char2-allgemein/lean/paket-k5-k7-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-k5-k7.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
