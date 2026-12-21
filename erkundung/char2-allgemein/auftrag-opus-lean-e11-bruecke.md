Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): E₁₁ in Lean, zweiter Abschnitt

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-M11R-LEAN-m11-rest.md` und `V-E11L-LEAN-e11-raeume.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-bruecke`.

## Lage

`paket-e11` (dein Bericht `opus-lean-e11.md`) formalisiert die Räume des bewegten Rahmens abstrakt, mit `koszul_bound`, `finrank_HP_add_Rel`, `e11_frame` und den C₁₂-Eingängen als Dimensionssätzen. Offen bis `NoProfile11 (ZMod 2) profileE11` und damit bis 55 ≤ tensorRank (ZMod 2) 3 2 11 sind die beiden Schritte, die du im Abschnitt „Nächster Abschnitt“ genau benannt hast.

## Ziel

1. **Brücke zum Hauptbaum:** die abstrakten Räume sind die Rahmenräume (`Fam.subP1`, `Jspace`, `S8.f0N`, `Slope.Brent.HP2`), dazu die Rahmenaussagen aus Astra §1 (dim S, dim C, dim H, K35a) als Lean-Sätze über diese Räume, soweit sie im Hauptbaum noch nicht allgemein stehen.
2. **Astras Kubikbudget** (`codex-astra-e11-c12-f2.md` §2) in den Teilen (a) bis (e) deiner Liste, so weit die Rechenblöcke reichen.

Den Zuschnitt wählst du. Ändere nichts unter `lean/` und in den vorhandenen Paketen unter `erkundung/char2-allgemein/lean/`; ein neues Paket darf `paket-e11` importieren, wenn die Paketmechanik das trägt, sonst kopiere die nötigen Teile.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-bruecke/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-bruecke-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-bruecke.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
