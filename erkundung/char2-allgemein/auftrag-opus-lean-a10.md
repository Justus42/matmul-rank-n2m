Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): A₁₀ in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-A10-LEAN-f2-restprofile.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-a10`.

## Lage

Dein Paket `paket-f2-rest` (`opus-lean-f2-restprofile.md`) zeigt in Lean: Bei m = 10 bleibt an der Länge 49 nur das Profil A₁₀, und `binary_ten_rank_zmod_two_of_no_A10` gibt 50 ≤ tensorRank (ZMod 2) 3 2 10 unter der Voraussetzung, dass kein bewegter Rahmen der Länge 49 das Profil A₁₀ hat. Diese Voraussetzung ist offen.

Prosa dazu, gegengelesen:
- Fables straffer Weg: `erkundung/a10-a12/fable-beweisarchitektur.md` (kein straffes binäres Verfahren der Länge 5m − 1: jede Relation unter den Rang-zwei-Stellen hat ≥ 9 Stellen, also |Ω| ≥ 14), gegengelesen von Helium in `antigravity-gegenlesung-beweisarchitektur.md`; bedingt auf die Rahmenbrücke |Ω| = m + 1 und auf R_{F₂}(⟨3,2,k⟩) = 5k für k < m.
- Astras Aufzählung `codex-astra-a10-f2-aufzaehlung.md` (Eintrag `a10-f2-ausschluss`).

A₉ (B-045, `rank_three_two_nine_eq_45_all`, Stufe 18) und dein `binary_nine_rank_zmod_two` liegen vor.

## Ziel

Die Voraussetzung von `binary_ten_rank_zmod_two_of_no_A10` in Lean beweisen, also **50 ≤ tensorRank (ZMod 2) 3 2 10** ohne Zusatzannahme. Wähle den Weg selbst; Fables straffer Weg ist der naheliegende. Wenn ein Schritt Werkzeuge braucht, die im Hauptbaum für die A-Profile über beliebigen Körpern schon stehen, nutze sie und nenne sie.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Schließt das Ziel nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau (Lean-Aussage, Prosaschritt, woran es hängt). Ergänze `versuche/V-A10-LEAN-f2-restprofile.md` oder lege einen neuen Eintrag an.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-a10/` mit Modulliste `erkundung/char2-allgemein/lean/paket-a10-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-a10.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
