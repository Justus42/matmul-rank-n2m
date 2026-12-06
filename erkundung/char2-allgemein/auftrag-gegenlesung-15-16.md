Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung der Bausteine (10) und (16)

Modell: **Gemini 4 Neon**, Reasoning: **hoch**. Nur lesen, nachrechnen und berichten. Keine Änderungen außer der Berichtsdatei.

## Lies

- `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` (§0, §1.1–1.4, §2.1–2.2; der Rest nur bei Bedarf)
- zum Nachschlagen der Begriffe: `erkundung/char2-allgemein/chatgpt-restprofile.md` §0, `erkundung/steigung-150-31/lean/paket-14/bericht-14.md`, `lean/YangBounds/FamDefs.lean`, `erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean` (K35a, K35b, `degree_two_growth`)

## Prüfe Schritt für Schritt

1. **(7)–(8):** Kern der Koszul-Abbildung Δ auf V₀³, dim HP₁ ≤ 3v + w, und die Gleichheit dim HP₂ = 3·dim HP₁ − ρ bei h* = 0.
2. **(9)–(10), Kern dieses Auftrags:** die Unabhängigkeit der zehn kubischen Vielfachen von h ≠ 0 in V₀ und der fünfzehn quartischen von h ≠ 0 in I. Besonders: die Ableitung nach dem bewegten Parameter (a_i′ = c_i, a₀′ = 0) und warum Θ(j) in K′ liegt; der Schluss für Charakteristik 3 (Grad 3) und 2 (Grad 4) über Potenzieren eines Minors.
3. **(11) und (12):** die Schnittschranken und daraus dim H ≥ 8 bzw. ≥ 9.
4. **(13)–(16):** die Koszul-Repräsentanten, die drei Gleichungen (15), die Injektivität der Abbildung in ((EE|_Ω) ∩ Z_H)³ und die Kernabrechnung dim K₂(E) ≤ h* + 3B + 3η − s.
5. **(17):** der Ausschluss von D16.

Für jeden Schritt: trägt / trägt mit Korrektur (welche) / trägt nicht (genaue Stelle, möglichst mit Gegenbeispiel). Kleine exakte Kontrollrechnungen (Python, endliche Körper oder ℚ) sind erwünscht; nenne Skript und Ausgabe.

## Form und Lieferung

- Bericht `erkundung/char2-allgemein/gegenlesung-15-16-antigravity.md`, Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; jeder Absatz mit der Marke „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“; nie „bewiesen“ oder „gelöst“.
- Ein Zweig, ein Pull Request an `main`. Falls kein Push möglich: Bericht als Datei an Justus.
