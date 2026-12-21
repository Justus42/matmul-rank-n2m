Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): m = 11 über F₂ in Lean, der Rest

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-M11-LEAN-m11.md` und `V-K67-LEAN-k6-k7.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-m11-rest`.

## Lage

`paket-k6-k7` gibt `ten_rank_ge_50 : 50 ≤ tensorRank (ZMod 2) 3 2 10` ohne Zusatzannahme. Für m = 11 stehen in deinen Paketen die Reduktion auf A₁₁ und E₁₁ (`paket-m11`), die Rahmenbrücke (`eleven_omega_rval`), (L) und S1 bei |Ω| = 12 (`eleven_lines`, `eleven_s1`, unter 50 ≤ R(⟨3,2,10⟩), das jetzt gilt). Offen sind E₁₁ ganz und für A₁₁ die Schritte K6 und K7 bei m = 11, mit Astras Ausnahmefall r = (9,6,6) (Prosa: `erkundung/a10-a12/fable-beweisarchitektur.md` §4).

Prosa zu E₁₁, gegengelesen: `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` mit `codex-astra-e11-c12-f2.md` und `codex-astra-e11-u2-luecke.md`; die Rahmeneingänge (E₁₁-Hebel §3) sind in `opus-c12-eingaenge.md` gegengelesen und brauchen nach dir nur Dimensionsschranken.

## Ziel

**55 ≤ tensorRank (ZMod 2) 3 2 11** in Lean ohne Zusatzannahme. Reihenfolge und Weg wählst du; A₁₁ (K6/K7 bei m = 11) zuerst liegt nahe, E₁₁ ist der größere Brocken.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Schließt das Ziel nicht, liefere die Dateien, die ohne `sorry` bauen, und benenne das offene Ziel genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-m11-rest/` mit Modulliste `erkundung/char2-allgemein/lean/paket-m11-rest-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-m11-rest.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
