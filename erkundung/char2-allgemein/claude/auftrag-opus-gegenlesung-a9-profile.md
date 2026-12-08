Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-profile.md`

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein kurzer Rechenblock. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Ein nächster Auftrag soll gesättigte Spektralklassen mit Korang δ_β ≥ 2 bei A₉ ausschließen. Er baut auf (E1), (P1)/(P2), (A2) und (A3) aus `chatgpt-a9-profile.md` auf. Diese Gegenlesung klärt, ob sie tragen. Die Aufzählung in §3 und im Anhang ist schon unabhängig nachgerechnet; sie gehört nicht zum Auftrag.

## Kontrollpunkte

1. **(E1)/(E2), §1:** Gilt dim K_β = 8 und M(β)K_β ⊆ V_∞ in Charakteristik 2? Folgt m_β − δ_β ≤ 7 + e_β mit e_β ≤ 1? Folgt aus zwei gesättigten Klassen (4,12) wirklich ρ = 1?
2. **Modellierung der Profile, §3:** Trägt genau eine Klasse den Schlupf? Gibt es keine gesättigte Klasse mit δ_β = 0? Ist die Einzelklasse (0,1) richtig zugelassen?
3. **(P1)/(P2), §2:** Folgt (P1) für jedes δ_β aus (G4)? Sind die Punkt-, Geraden- und lokalen Schranken richtig? Ist die Kontrollkonstruktion am Ende von §2 nur als Zahlenkontrolle gebraucht, nicht als Modell?
4. **(A2)/(A3), §4.1:** Sind Spaltengrade und Leitkoeffizientenmatrix von Dmat richtig? Folgt Korang 2δ_β + ε_β an jedem β und daraus die exakte Faktorisierung von det Dmat vom Grad 23?
5. **(A1), §4.1, nachrangig:** Trägt die Partnerkapazität 3(n − b) − 4 ≤ 2b + R?

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0 bis §3, dazu (S20)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md`
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §4 und (F12) in §5
- `erkundung/chatgpt-forschungsanalyse-m9-11.md` §4
- bei Bedarf `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` §2.1 und `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` C12 bis C16, §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
