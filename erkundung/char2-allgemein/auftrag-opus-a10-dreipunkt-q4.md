Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): A₁₀ bei L = 17, Dreipunktzweig weiterführen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Du bist Autor. Lies:
- `CLAUDE.md` (Regeln 3, 5, 6, 7, 11, 15) und `versuche/`, soweit es A₁₀ betrifft;
- vollständig die Kette, auf der du aufbaust:
  - `erkundung/char2-allgemein/gemini-a10-frobenius-teil1.md`;
  - `erkundung/char2-allgemein/chatgpt-a10-frobenius-dreipunkt-wurzeltest.md`;
  - `erkundung/char2-allgemein/opus-gegenlesung-a10-frobenius.md` (dort §2: die Formeln, die bei Gemini fehlen; Rechnung B4).

Eingänge nach Bedarf, im Bericht zu nennen:
- `chatgpt-a-familie-9-11.md` (AF);
- `claude/chatgpt-globale-operatorstarrheit.md` (GO, besonders Q4 in §1.2 und Q12–Q13);
- `codex-astra-a10-a11.md` §§6–7.

**Rahmen:** A₁₀, ⟨3,2,10⟩, Länge 49, Charakteristik 2, L = 17, j = 1, u_Ω = 8, D_op = Fk, echter Nichtinzidenzfall. Die Gegenlesung hat die Kette Gemini → Dot in der blockweisen Lesart von ρ(k) ≠ 0 bestätigt. Sie gilt hier als Ausgangslage, nicht als geprüft.

**Ziel:** Den Dreipunktzweig (|K_Frob| = 3) schließen oder seine erste nicht ableitbare Stelle genau benennen. Arbeite in dieser Reihenfolge:

1. **Wurzelwerte in Q4.** Teilfall von Dot §3: voller Dreipunktträger, E ≠ L₀, kleine Rohgerade, eindimensionaler projizierter Schnittblock, τ ≠ 0. Fixiere die beiden Wurzeln von f = s² + τst + ηt². Bestimme R und S in jedem Rahmen. Setze die Vektoren in die gemeinsame Θ- und Quotientenbedingung Q4 ein. Gesucht ist ein Rangverlust von Operator- und Quotientenbedingungen zusammen, nicht ein Widerspruch im Inzidenzgerüst (das F₄-Beispiel zeigt, dass das Gerüst allein widerspruchsfrei ist).
2. **Zusatzannahmen von Dot abbauen**, je einzeln und in dieser Reihenfolge:
   - (a) Rohgeraden mit mehr als drei aktiven Punkten oder mit höherdimensionalem Schnittblock;
   - (b) bis zu zwei rein ergänzende Zusatzpunkte auf L₀;
   - (c) E = L₀. Nach B4 ist der Raum hier anders gebaut: Dimension 2 bis 3.
3. **Nur wenn 1 und 2 erledigt sind:** Träger mit 4 oder 5 Frobenius-Punkten (Geminis Plan, Teilschritt 2).

**A₁₁:** Keine Arbeit daran. Sag am Ende in einem Absatz, welche Schritte sich auf A₁₁ (m = 11, j = 2) übertragen und was sich dort ändert.

**Werkzeuge:** Prosa mit exakten Kontrollrechnungen, zum Beispiel über endlichen Körpern der Charakteristik 2 oder symbolisch. Rechnungen ersetzen keinen Beweisschritt. Höchstens drei Rechenblöcke zu je 30 Minuten. Keine Fremdmodelle, keine Subagenten, kein Lean.

**Abbruchregel:** Lässt sich ein Schritt nicht schließen, hörst du dort auf. Benenne die erste Implikation, die sich nicht ableiten lässt. Gib nach Möglichkeit ein kleines explizites Gegenmodell zu den bis dahin benutzten Bedingungen an und sage, welche Brent-Bedingung es nicht erfüllt. Fang dann keinen späteren Schritt mehr an. Ein gescheiterter Ansatz gehört als eigener Abschnitt in den Bericht, mit dem Grund des Scheiterns.

**Form:**
- Ergebnisdatei `erkundung/char2-allgemein/opus-a10-dreipunkt-q4.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle wie in Dots §5: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Kein Ausschluss und keine Ranggrenze ohne vollständige Herleitung.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
