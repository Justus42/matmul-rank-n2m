Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): E₁₁ über F₂ in Lean, erster Abschnitt

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-M11R-LEAN-m11-rest.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11`.

## Lage

Mit `paket-m11-rest` gilt `eleven_rank_of_noE11`: 55 ≤ tensorRank (ZMod 2) 3 2 11, sobald `NoProfile11 (ZMod 2) profileE11` steht. Dein Bericht `opus-lean-m11-rest.md` („Offenes Ziel“) nennt, woran es hängt: Zuerst braucht es die Räume des bewegten Rahmens samt Dimensionen (J = HP₁, S = JP₁ = ker Γ, C = SP₁, H, K35a, Injektivität von Θ auf T, q_Ω ≤ 1), dann Astras Kubikbudget mit der Reduktion auf (11, 21, 1, 1, 1) und ChatGPTs vier Schritte (Fano-Quadrik, erste Fehlersyzygie, drei binäre Rechtsformen, ⟨2,2,3⟩-Projektion mit 216 Tripeln). Die Rahmeneingänge sind gegengelesen (`erkundung/a10-a12/opus-c12-eingaenge.md`) und brauchen nach dir nur Dimensionsschranken; die Schranke 2g ≤ d + e (`chatgpt-m15-frobenius-koszul.md`, gegengelesen in `opus-gegenlesung-frobenius-koszul.md`) arbeitet mit denselben Räumen.

## Ziel

Erster Abschnitt: **die Räume HP_i des bewegten Rahmens mit ihren Dimensionen in Lean**, allgemein genug, dass sie für E₁₁ und später für die Profile bei m = 13 bis 15 dienen (dort auch die Schranke 2g ≤ d + e). Wenn das steht und Rechenblöcke übrig sind, fange mit Astras Kubikbudget an. Den Zuschnitt wählst du.

Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Abschnitt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
