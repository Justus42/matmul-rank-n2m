Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): A₁₀ über F₂ in Lean, Schritte K6 und K7

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-K57-LEAN-k5-k7.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-k6-k7`.

## Lage

Mit `paket-k5-k7` (`opus-lean-k5-k7.md`) bleibt für 50 ≤ R_{F₂}(⟨3,2,10⟩) in Lean nur `∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10' alg`: `PointS1` (K6: Lemma H, Lemma P, Astras Ungleichung, e_c = 0) und zwei verschiedene nichtleere Relationen (K7: R1, b ≥ 2). Die Prosa steht in `erkundung/a10-a12/fable-beweisarchitektur.md`; Astras Ungleichung ist dort übernommen, ihre Quelle nennt die Beweisarchitektur.

## Ziel

`RestA10' alg` für jedes Verfahren der Länge 49, also **50 ≤ tensorRank (ZMod 2) 3 2 10** ohne Zusatzannahme. Wo Astras Ungleichung nötig ist, beweise sie mit; reicht der Aufwand nicht, formuliere sie als ausdrückliche Lean-Voraussetzung und nenne ihre Prosaquelle.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Schließt das Ziel nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-k6-k7/` mit Modulliste `erkundung/char2-allgemein/lean/paket-k6-k7-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-k6-k7.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
