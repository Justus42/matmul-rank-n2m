Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean, Fall (11, 21), Rang drei mit binärem Nullpunkt

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien.

## Lage

`paket-e11-rang-drei` (Bericht `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md`) schließt im Fall Rang drei den nichtbinären Nullpunkt (`rank_three_nonbinary_false`). Es reduziert Rang drei auf einen binären Nullpunkt (`rank_three_binary_point`) und enthält Vorarbeit (`normal_columns`, `exists_omega_place`). Prosa: Astra §4 Abs. 8 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`).

## Ziel

Den binären Nullpunkt schließen, nach „Nächster Schritt (genau benannt)“ im Bericht:
1. Lokales Modell an Ω-Stellen: (ã × b̃)(t) ist ein Vielfaches ≠ 0 der binären Normalen der Rohgeraden an t.
2. Schritt 2(b) oder ein Ersatz, etwa: Das Urbild {x : N x ∈ a·H} ist genau zweidimensional.
3. Der Teilerschluss (Faktor vom Grad −1) und der Widerspruch mit `exists_omega_place`.

Steht Rang drei ganz, dann Astra §5 (Rang eins) beginnen, mit `E11Elf.rank_one` als Eingang. Den Zuschnitt wählst du.

Ändere nichts unter `lean/`, nichts in vorhandenen Paketen außer `paket-e11-rang-drei` und nichts an Workflows. In `paket-e11-rang-drei` darfst du neue Module anlegen und in `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` eintragen. Vorhandene Sätze dort nicht abschwächen.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Neue Module in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`; der Matrixeintrag `paket-e11-rang-drei` in Actions baut sie mit.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-binaerer-punkt.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-binaerer-punkt`, ohne Ziffern und Zahlwörter.
