Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die Ecke bei 402/83 und die Schicht Δ_A = 4

Gegenlesung eines Fable-Ergebnisses durch eine andere Modellfamilie, danach ein gezielter Beweisversuch. Ergebnis als neue Datei `chatgpt-ecke-deltaA-vier.md`; Justus legt sie ab.

## Lage

**übernommen (Quelle)** — Nach `fable-querschnitt-9-11.md` §2.4 und §4 liegt die Ecke des linearen Steigungsprogramms bei 402/83 bei u = 2d, d_Ω = q = d, ν = 0, ℓ₀ = 0, Δ_A = 4d = B. Für d = 1 sind das die Daten der offenen Schicht Δ_A = 4 von B₁₀, B₁₁ und E₁₁. Die Ecke ist aus Gleitkommalösungen zurückgerundet, ein exaktes Zertifikat fehlt.

Nach Fables Empfindlichkeitsrechnung gäbe eine Schranke u ≤ d die Steigung 228/47. Ein lineares Defizit B + R ≤ (1 − θ)Δ_A gäbe mehr als 402/83.

## Kontrollpunkte

1. **Das Programm.**
   - Ist jede Nebenbedingung in Anhang A.2 eine Ungleichung, die in den Quellen hergeleitet ist? Nenne zu jeder die Fundstelle, oder markiere sie als offen.
   - Fehlt eine hergeleitete Ungleichung, die die Ecke abschneiden würde?
2. **Exaktes Zertifikat.** Löse das Programm in rationaler Arithmetik neu. Gib für 402/83 die exakte Ecke und die dualen Multiplikatoren an, also eine Linearkombination der Nebenbedingungen, die 402m ≤ 83r ergibt. Prüfe, ob die vier Bezugswerte 150/31, 1806/373, 402/83 und 606/125 exakt herauskommen. Skript mit Rohausgabe.
3. **Entsprechung zur Schicht Δ_A = 4.**
   - Stimmt, dass die Ecke für d = 1 genau die Daten der Schicht Δ_A = 4 von B₁₀, B₁₁ und E₁₁ hat (u = 2, d_Ω = q = 1, ν = 0, ℓ₀ = 0)?
   - Was bedeutet Fables Bemerkung, dort sei B + R ≤ 3 statt 4?
4. **K2 (δ-Lemma, Fable §3.2):** Trägt die Aussage dim(c₁ℬ + c₂ℬ) + a″ ≤ Δ_A in der hergeleiteten Form?
5. **Beweisversuch.** Zeige ein Lemma, das volle Ratio-Sättigung bei u = 2d, ν = 0 verbietet oder verteuert. Es soll linear in d gelten, etwa in einer dieser Formen:
   - u ≤ (2 − θ)d;
   - B + R ≤ Δ_A − θu;
   - eine gleichwertige Form.

   Prüfe es zuerst an d = 1, also an der Schicht Δ_A = 4 von B₁₀, B₁₁ und E₁₁. Gelingt es, rechne mit deinem Programm aus Kontrollpunkt 2 die neue Steigung. Gelingt es nicht, benenne die genaue Stelle, an der es hängt, und ob ein endlicher Test sie entscheiden könnte.

## Lies

- `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md` (ganz, mit Anhang A.2)
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, §3, §5, §6.1, §6.3
- `erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md`
- `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §4 bis §6
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §0 bis §3

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur oder trägt nicht. Für Kontrollpunkt 5: erreicht, teilweise erreicht oder nicht erreicht.
- Skripte mit Rohausgabe im Anhang.
