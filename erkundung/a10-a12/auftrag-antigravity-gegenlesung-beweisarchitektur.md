Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung von Fables Beweisarchitektur

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält (erkundung/a10-a12/auftrag-antigravity-gegenlesung-beweisarchitektur.md); nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Gegenstand

Fables Bericht `erkundung/a10-a12/fable-beweisarchitektur.md` mit den Programmen in `erkundung/a10-a12/fable-beweisarchitektur/`. Er schlägt für die Profile mit g = d = 0 über F₂ (A₁₀, A₁₁, A₁₂, D₁₁, B₁₂) einen kürzeren Weg vor als Astras Abstieg (`erkundung/a10-a12/codex-astra-a11-a12-f2.md`). Die Prüfstellen nennt Fable selbst in §12.

## Frage

Trägt der Weg für m = 10, 11, 12?

1. **§§1–2:** Wörterbuch (W0)–(W3), Zählidentität (Satz 1) und Satz 1′. Folgt aus r = 5m − 1 und |Ω| = m + 1 wirklich die Straffheit, und ist das Astras Datensatz?
2. **§3, Lemma S:** Einschränkung auf Zeilen in U′^⊥, Kern der Projektion, Folgerungen S1 und S2.
3. **§4:** Lemma H, Lemma P und P1; den Ausnahmefall m = 11 (übernommen von Astra) nur auf Verträglichkeit.
4. **§5:** R1 (b ≥ 2), (G), (L), R3 (S) und Satz 2. Sind die sieben Geradenmuster bis auf Kollineationen vollständig, und codiert `relationen.py` (G) und (S) so wie hergeleitet?
5. **§6, Satz 3:** der Schluss auf |Ω| ≥ 14.
6. **§8, Lemma D:** u ≥ 3n − k_H.

Führe `run.sh` selbst aus. Die Programme importieren `gf2.py` aus ihrem Ordner. Ist `PYTHONSAFEPATH` gesetzt, setze `PYTHONPATH` auf den Ordner.

## Lieferung

Ein Bericht `erkundung/a10-a12/antigravity-gegenlesung-beweisarchitektur.md` in zwei Teilen:
- **Teil 1, Urteil (zuerst und vollständig).** Je Punkt: trägt, trägt mit Präzisierung, oder Lücke (mit genauer Stelle). Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- **Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).** Neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

Schreibe den Bericht selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `antigravity-gegenlesung-beweisarchitektur`.
