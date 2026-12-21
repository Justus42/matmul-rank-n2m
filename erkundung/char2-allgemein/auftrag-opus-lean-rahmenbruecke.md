Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Rahmenbrücke über F₂ in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-A10-LEAN-a10.md` und `V-M11-LEAN-m11.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-rahmenbruecke`.

## Lage

Deine Pakete `paket-a10` und `paket-m11` bündeln die offenen Voraussetzungen in `OpenA10` und `OpenA11`. Beide hängen an denselben Schritten aus Fables Beweisarchitektur (`erkundung/a10-a12/fable-beweisarchitektur.md` §9.1): K3 Rahmenbrücke (g = d = 0 ⇒ |Ω| = m + 1 im bewegten Rahmen und die Rückübertragung auf das binäre Verfahren über `RatFunc (RatFunc (ZMod 2))`) und K4 Satz 1 (r = 6m − |Ω| + σ/2, straff ⇔ |Ω| = m + 1). Siehe die Tabellen „Offenes Ziel“ in `opus-lean-a10.md` und `opus-lean-m11.md`.

## Ziel

K3 und K4 in Lean, allgemein in m (mindestens für m = 10 und m = 11), so dass `Fintype.card (OmegaT alg) ≤ m + 1` und `∀ t c, rval alg t c ≠ 0` für Verfahren mit Profil A_m folgen, also die ersten beiden Teile von `OpenA10` und `OpenA11`. Wähle den Weg selbst; nutze, was im Hauptbaum für bewegte Rahmen über beliebigen Körpern steht, und nenne es.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Schließt das Ziel nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-rahmenbruecke/` mit Modulliste `erkundung/char2-allgemein/lean/paket-rahmenbruecke-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-rahmenbruecke.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
