Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): Gegenlesung ⟨3,3,m⟩ ≥ 6m + 2 bei m = 5 und m = 6

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/codex-astra-333-m5-m6.md` (GPT 6.3 Astra, #1412), dazu das Skript `erkundung/codex-astra-333-m5-m6/profiles.py`. Astra schließt dort die beiden Fälle, die Fables Weg offen ließ. Damit gilt R_K(⟨3,3,m⟩) ≥ 6m + 2 über jedem Körper auch für m = 5 (32) und m = 6 (38). Du hast Fables Hauptbeweis für m ≥ 7 schon gegengelesen (`erkundung/antigravity-gegenlesung-333.md`). Diese Lesung baut darauf auf.

## Fragen

1. **§1, Profilliste:** Stimmt sie, einschließlich des Einsatzes der Zeilenraumbarriere (Z)? Rechne sie mit dem Skript und von Hand nach.
2. **§2, Gleichheit im höheren Abschluss bei g = 2, m = 5:** Erzwingt die Gleichheit C(5,2) = 10 = 2m wirklich, dass die letzte Schicht eindimensional ist? Gilt das in jeder Charakteristik?
3. **§3, projizierte Zeilen bei t = 1:** Trägt die gemeinsame Polynomdarstellung, die dim Q ≤ m + 2 gibt? Prüfe besonders:
   - die polynomiale Abhängigkeit vom Punkt;
   - die Behandlung von Spur eins;
   - die Charakteristik 2 und 3;
   - endliche Körper.
4. **§4:** Schließen die Ungleichungen alle fünf Zeilen aus, auch die durch (Z) gestrichene Zeile?

Urteil je Punkt: trägt, trägt mit Reparatur oder trägt nicht. Bei einer Lücke nenne die genaue Stelle.

## Regeln

- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Scheitert ein Schritt ohne Reparatur, lege eine Datei unter `versuche/` an.

## Form

Schreibe deinen Bericht selbst ins Repo als `erkundung/antigravity-gegenlesung-333-m5-m6.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Öffne einen eigenen Pull Request an `main`, Titel ohne Urteil.
