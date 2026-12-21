Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): m = 11 über F₂ in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-A10-LEAN-f2-restprofile.md` und `V-A10-LEAN-a10.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-m11`.

## Lage

Dein Paket `paket-f2-rest` zeigt in Lean: Bei m = 11 bleiben an der Länge 54 nur die Profile A₁₁ und E₁₁ (`binary_rest_profile_eleven`). Dein Paket `paket-a10` enthält Fables straffen Weg für m = 10 bis auf die Schritte K3 bis K7.

Prosa zu m = 11, gegengelesen:
- A₁₁ fällt über F₂: `erkundung/a10-a12/codex-astra-a11-a12-f2.md` (Farbzerlegung, Abstieg), gegengelesen von Helium (`antigravity-gegenlesung-a11-a12.md`) und von dir (#1720, A₁₁).
- E₁₁ fällt über F₂: `chatgpt-e11-f2-letzter-datensatz.md` mit `codex-astra-e11-c12-f2.md` und `codex-astra-e11-u2-luecke.md`, gegengelesen von dir (#1720, Kette m = 11; #1733, E.6 bis E.8), bedingt auf die übernommenen Rahmenaussagen.

## Ziel

**55 ≤ tensorRank (ZMod 2) 3 2 11** in Lean, also A₁₁ und E₁₁ an der Länge 54 ausschließen. Wähle Weg und Reihenfolge selbst; A₁₁ zuerst liegt nahe. Nutze, was in `lean/` und in deinen Paketen schon steht (bewegter Rahmen, Restprofile, Fano-Kern aus `paket-a10`), und nenne es. Wo die Prosa auf Rahmenaussagen baut, die noch nicht in Lean stehen, formuliere sie als ausdrückliche Lean-Voraussetzung und bündle sie wie `OpenA10`.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Schließt das Ziel nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau (Lean-Aussage, Prosaschritt, woran es hängt). Ergänze `versuche/` entsprechend.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-m11/` mit Modulliste `erkundung/char2-allgemein/lean/paket-m11-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-m11.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
