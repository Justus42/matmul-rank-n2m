Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): Gegenlesung R(⟨3,3,m⟩) ≥ 6m + 2 für m ≥ 7

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/fable-333-plus-eins.md` (Fable, #1392). Dort steht ein Beweisentwurf für R_K(⟨3,3,m⟩) ≥ 6m + 2 über jedem Körper und für alle m ≥ 7. Bekannt ist über jedem Körper bisher Stapletons 6m + 1.

Der Entwurf setzt drei Bausteine aus `erkundung/chatgpt-dimension-drei-gesamtbericht.md` ein (Lemma A, Lemma B, der Abschluss (AS)), die dort nicht gegengelesen sind. Fable hat sie neu aufgeschrieben und nachgerechnet. Deine Lesung prüft also auch sie.

## Fragen

Arbeite die Prüfpunkte aus §10 des Berichts in der dort genannten Reihenfolge ab. Je Punkt gilt dein Urteil: trägt, trägt mit Reparatur oder trägt nicht. Bei einer Lücke nenne die genaue Stelle.
1. **Lemma B:**
   - Schritt 1: Halbstetigkeit, Dimension des Bildes in Q ⊗ T*, die drei Karten;
   - Schritte 3 und 4: Spurfaktorisierung und direkte Summe der Y_t.
2. **Lemma A:** Zerfällt L in die Summe der H_γ, und ist diese Summe über K definiert?
3. **Bilanz (Bil):** besonders (N) in der vollen Form.
4. **(MAC2):** die Schritte (b) und (c).
5. **(AS) in Charakteristik p:** der Abstieg auf F^p.
6. **Arithmetik in §6:** die Schwellen m ≥ 6 bei g = 2 und m ≥ 7 bei g = 3. Rechne sie mit einem kleinen Programm nach.
7. **Normalform:** ohne Erweiterung von K.

Wenn es billig geht, mach die unabhängige Probe aus §10: Gibt es ein künstliches Modell mit langer Kette (C₁ ≠ 0) oder mit beweglichem S, an dem die Bilanz scharf wird?

## Regeln

- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Scheitert ein Schritt ohne Reparatur, lege eine Datei unter `versuche/` an.

## Form

Schreibe deinen Bericht selbst ins Repo als `erkundung/antigravity-gegenlesung-333.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne, was hergeleitet, übernommen, vermutet oder offen ist. Öffne einen eigenen Pull Request an `main`, Titel ohne Urteil.
