Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung von Astras Nachtrag zu E.6–E.8

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält (erkundung/a10-a12/auftrag-opus-gegenlesung-e6.md); nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Gegenstand

Astras Nachtrag `erkundung/a10-a12/codex-astra-e11-u2-luecke.md` mit `codex-astra-e11-u2-luecke/check.py`. Er antwortet auf die Punkte E.6 bis E.8 deiner Gegenlesung `erkundung/a10-a12/opus-gegenlesung-m11.md`. Grundlage ist Astras E₁₁-Bericht `erkundung/a10-a12/codex-astra-e11-c12-f2.md`, §§4–5.

## Frage

Trägt der Nachtrag?

1. **§2 (E.6):** Darf M vor der Rangunterscheidung binär gewählt werden, und folgt daraus die Inklusion ⟨h_x, h_y⟩ ⊆ ker u ∩ ker w? Trägt der direkte Abschluss über b·r = 0?
2. **§3 (E.7):** der Fall mit nicht binärem Nullpunkt ohne Parallelität, mit den beiden Rangtests.
3. **§4 (E.8):** die lokale Zählung l ≤ 5 + b, die Normalform R = (X, Y, 0, 0), j = X h₁ = Y h₂ und der Produktraumtest über 139 Paare. Sind die notwendigen Bedingungen (2) richtig hergeleitet, und codiert `check.py` sie richtig?
4. Bleibt für R_F₂(⟨3,2,11⟩) = 55 damit irgendeine Stelle offen?

Führe `check.py` selbst aus.

## Lieferung

Ein Bericht `erkundung/a10-a12/opus-gegenlesung-e6.md` in zwei Teilen:
- **Teil 1, Urteil (zuerst und vollständig).** Je Punkt: trägt, trägt mit Präzisierung, oder Lücke (mit genauer Stelle). Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- **Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).** Neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-e6`.
