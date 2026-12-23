Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean, Festigkeit von N, danach Rang eins

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien.

## Lage

`paket-e11-rang-drei` schließt im Fall (11, 21) den Rang drei: den nichtbinären Nullpunkt vollständig, den binären Nullpunkt bis auf die Annahme `IsConstMat`. Das ist die Festigkeit der Matrix N, Astra Schritt 2(b), §4 Abs. 3. Berichte: `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md` und `erkundung/char2-allgemein/opus-lean-e11-binaerer-punkt.md`. Prosa: Astra §§4–6 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`).

E₁₁ ist die letzte Lücke, an der R_F₂(⟨3,2,11⟩) = 55 in Lean hängt. Es ist ein Baustein für einen späteren gemeinsamen F₂-Eintrag bei Palomar.

## Ziel

1. `IsConstMat` herleiten oder durch einen Ersatz überflüssig machen. Damit ist Rang drei ohne Annahme geschlossen.
2. Dann Astra §5 (Rang eins), mit `E11Elf.rank_one` als Eingang.
3. Dann Astra §6 (u ≤ 1), falls Zeit bleibt.
4. Wenn alles steht: ein Satz „R_F₂(⟨3,2,11⟩) ≥ 55“ ohne die Voraussetzung `NoProfile11`, über `eleven_rank_of_rest` oder dessen Nachfolger.

Den Zuschnitt wählst du. Neue Module nur in `paket-e11-rang-drei`, samt Eintrag in dessen Modulliste. Keine Workflowänderung, nichts unter `lean/`, vorhandene Sätze nicht abschwächen.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Neue Module in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-festigkeit.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-festigkeit`.
