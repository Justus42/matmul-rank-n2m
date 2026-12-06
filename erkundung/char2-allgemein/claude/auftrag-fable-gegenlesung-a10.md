Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Gegenlesung von ChatGPTs Arbeit zu A₁₀ bei 2 ≠ 0

Modell: Claude Fable 5.2 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-ungerade.md`. ChatGPT reduziert dort A₁₀ bei 2 ≠ 0 auf zwei Zweige, (u_Ω, dim D) = (8, 1) und (9, 0). Daraus leitet es ein Spektralbudget her und formuliert ein exaktes Chartproblem. Die Reduktion ruht auf drei neuen Schritten. Ein kleines Rechenproblem auf ihnen lohnt erst, wenn sie tragen.

## Kontrollpunkte

1. **Kernidentität (4):** S⁽¹⁾ = J. Prüfe:
   - die Wahl der Linearform X₀ (generisch, Spaltenunabhängigkeit von R mod X₀ bleibt erhalten);
   - die Grade der gemischten Komponenten;
   - den Schluss L̄ᵢ = Xᵢc mit konstantem c.
2. **Paar-Rang (5) bis (9):**
   - die Operatoren Aᵢ und ihre Kommutation mit T, N;
   - die Vorzeichen in (6) und (7), gegen die Vorzeichen der Familienarbeit;
   - die Identifikation des Annihilators des Spanns der w_{ω,i} mit S⁽¹⁾;
   - daraus u_Ω = 9 − dim D als Gleichheit.
3. **Spektralbudget (10) bis (15):**
   - die Schnittrechnung (10);
   - die Gleichheit in (13);
   - die direkte Summe der 𝒜_β;
   - m_β ≥ 3δ_β über die Brent-Identität;
   - die Tabelle der zwei Zweige.

   Vergleiche mit Fables A₉-Fassung in Charakteristik 2 (`fable-a9-interpolation.md`) und ChatGPTs Verschärfung dort.
4. **Weitere Filter (16), (17), (19), (20):** Tragen sie? Ist der Dreipunkt-Test im Zweig D = 0 richtig begründet?
5. **Übertragungsurteile (§2.6, §2.7):** Stimmt, dass Satz A nicht übertragbar ist und Satz B nur unter einer Rahmenrelation gilt?
6. **Chartproblem (§4.1, §4.2):** Ist das System exakt im behaupteten Sinn? Gemeint ist: Jeder echte A₁₀-Rahmen erfüllt einen Chart, und umgekehrt liefert eine Lösung ein Verfahren. Ist die Übertragung eines Zertifikats über ℚ auf jede Charakteristik ≠ 2 richtig beschrieben? Nenne einen kleinsten Chart, auf dem ein Pilotlauf sinnvoll wäre, mit Variablenzahl.
7. **Skript:** Lass das Skript aus dem Anhang laufen und lege die Rohausgabe bei.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §0 bis §4, §8, Anhang A
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` und `claude/chatgpt-gegenlesung-fable-a9.md` §1 bis §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur oder trägt nicht. Bei „trägt nicht“: die genaue Stelle und, wenn möglich, eine reparierte Fassung.
- Eigene Skripte mit Rohausgabe im Anhang. Höchstens drei Rechenblöcke zu je 30 Minuten.
