Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): E₁₁ in Lean, dritter Abschnitt

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-E11L-LEAN-e11-raeume.md` und `V-E11B-LEAN-e11-bruecke.md`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-kubik`.

## Lage

`paket-e11-bruecke` (dein Bericht `opus-lean-e11-bruecke.md`) verbindet die abstrakten Räume mit dem Hauptbaum, gibt die Rahmendaten von E₁₁ (`e11_data`), Astras Kubikbudget ohne Teil (c) und den Fall k = 11 (`e11_frame_k11`). Offen bis `NoProfile11 (ZMod 2) profileE11` sind die Schritte aus deinem Abschnitt „Nächster Abschnitt“.

## Ziel

1. Teil (c) im Rahmen: dim HP₃ ≥ L − u + 12.
2. u ≤ 2.
3. Damit aus `e11_cubic` die beiden Fälle (k, L) = (11, 21) und (k, L, u) = (10, 18, 2); dann Astra §3 (k = 10 entfällt) und §§4–6 bis (11, 21, 1, 1, 1), so weit die Rechenblöcke reichen.

Den Zuschnitt wählst du. Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-kubik/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-kubik-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-kubik.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
