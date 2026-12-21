Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): E₁₁ in Lean, die Rahmenfrage

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die fünf `V-E11…`-Dateien. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-rahmenfrage`.

## Lage

Dein Bericht `opus-lean-e11-crossy.md` zeigt: Im Rahmen der Pakete `paket-e11-kubik`, `paket-e11-k-zehn` und `paket-e11-crossy` (Koeffizienten mit x² = x, `Moves`, `Scaled`) ist das Profil E₁₁ schon durch eine Punktzählung widersprüchlich (`e11_false_F2`). `NoProfile11 (ZMod 2) profileE11` (`paket-m11`) quantifiziert aber über Algorithmen mit Koeffizienten in `RatFunc (ZMod 2)` und `BinaryFrame` mit Basiswechsel; dort gibt es auf Y bis zu sieben Punkte. Ob die Pakete seit `paket-e11-kubik` etwas über `NoProfile11` sagen, ist offen.

## Ziel

**Die Rahmenfrage entscheiden.** Entweder zeigen, dass sich `NoProfile11 (ZMod 2) profileE11` auf den binären Rahmen mit `Moves` zurückführen lässt (dann folgt E₁₁ aus `e11_false_F2`, und mit `eleven_rank_of_noE11` gilt 55 ≤ tensorRank (ZMod 2) 3 2 11), oder genau benennen, warum nicht, und dann die Kette auf den Rahmen mit `BinaryFrame` umstellen: zuerst Teil (c) des Kubikbudgets und `a_binary_on_Y` in der Fassung „binär bis auf einen gemeinsamen Basiswechsel“, so weit die Rechenblöcke reichen. Den Zuschnitt wählst du.

Prüfe außerdem und nenne im Bericht, welche Sätze aus `paket-e11-bruecke`, `paket-e11-kubik`, `paket-e11-k-zehn` und `paket-e11-crossy` im Rahmen von `NoProfile11` gelten und welche nicht.

Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-rahmen/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-rahmen-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-rahmenfrage.md`: die Antwort auf die Rahmenfrage, die Liste der geltenden und nicht geltenden Sätze, Sätze im Wortlaut, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
