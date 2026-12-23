Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): E₁₁ in Lean, Rang eins und u ≤ 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien.

## Lage

`paket-e11-rang-drei` enthält jetzt auch `E11Festigkeit.lean` (#1986). Darin:
- die feste symmetrische Matrix (`exists_const_sym`) und damit `IsConstMat` ohne Annahme;
- Rang eins als einzigen Fall (`exists_const_rank_one`);
- den festen Träger und Astra §5.1 Abs. 1.

Was bis R_F₂(⟨3,2,11⟩) ≥ 55 ohne `NoProfile11` fehlt, steht in `erkundung/char2-allgemein/opus-lean-e11-festigkeit.md`, „Nächster Schritt“, Punkte 1–4. Prosa: Astra §§5–6 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`).

Hinweise auf mögliche Abkürzungen gibt Dots Architektur (`erkundung/char2-allgemein/chatgpt-f2-architektur.md` §§1.2, 2.3, 3.2 unter E₁₁): Der H-Quadrikpreis (G3) und das Festigkeitslemma sollen Teile der alten Fallunterscheidung ersetzen. Diese Abschnitte werden gerade gegengelesen (Auftrag `opus-gegenlesung-f2-architektur`). Nutze sie nur, wo du die Herleitung selbst nachvollziehst.

## Ziel

Die Punkte 1–4 des „Nächsten Schritts“ in Lean:
1. Astra §5 Abs. 1–4;
2. §5.1 mit dem endlichen Test über F₂ (117 Paare, 48 Pfadebenen), als Zertifikat oder mit `decide`, oder ersetzt durch eine kürzere Herleitung;
3. §6 (u ≤ 1) mit den Flach-Listen;
4. der Endsatz R_F₂(⟨3,2,11⟩) ≥ 55 ohne `NoProfile11`.

Den Zuschnitt wählst du. Neue Module nur in `paket-e11-rang-drei`, samt Eintrag in dessen Modulliste. Keine Workflowänderung, nichts unter `lean/`, vorhandene Sätze nicht abschwächen.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Neue Module in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-rang-eins.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-e11-rang-eins`.
