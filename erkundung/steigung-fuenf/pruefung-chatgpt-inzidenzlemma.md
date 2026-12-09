Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-inzidenzlemma.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-inzidenzlemma.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `ffaa7e913fef3388`), Lesestand `83de649`. Gelesen ganz. Keine Rechnung; den Basiswechsel in §1.4 hat der Chat als Tensoridentität nachvollzogen (die Kreuzterme A ⊗ B₁ ⊗ C₂ heben sich auf; B_u C₁ = 0 für u in der zweiten Spaltengruppe).

## Ergebnis

**übernommen (Quelle)** —
1. **(L_u) trägt** aus der Brent-Identität, charakteristikfrei, auch mit Rang-zwei-B_s; gilt für die tatsächlichen C_s, nicht für beliebige Hebungen (ein Zusatz aus span{C_t} ändert M_{s,u} um ein Vielfaches von I₂).
2. **Σ_s |I_M(s)| ≥ 6ℓ** ohne (I) und (II), über lineare Schnitte der surjektiven Abbildungen und R(⟨2,2,2⟩) = 7.
3. **(I) und (II) sind termweise falsch, auch doppelt exakt:** Zwei HK3-Kopien in getrennten Spaltengruppen; Basiswechsel (A, B₁, C₁), (A, B₂, C₂) ↦ (A, B₁, C₁ + C₂), (A, B₂ − B₁, C₂) zweier Terme mit gleichem A. Das Verfahren bleibt gültig mit r = 5m, Δ_A = Δ_B = 0, b₂ = 0, aber |I_M(s*)| = 4, und I_M ⊄ I_B. Mit mehr Kopien wächst |I_M| unbeschränkt.
4. **Fehlender Satz (N):** Jedes Verfahren mit Δ_A = 0 hat eine Darstellung mit denselben Ω-Tripeln, höchstens gleich vielen Y-Termen, A-Faktoren vom Rang eins, in der jeder Y-Term höchstens zwei aktive Kernindizes hat. Daraus folgte r ≥ 24m/5 bei Δ_A = 0; ein entsprechender Satz mit Mittelwert 3/2 gäbe K₀.
5. Teilfrage 2 nach Abbruchregel nicht begonnen.

## Einordnung

**hergeleitet (Prosa)** —
- Das Gegenbeispiel ist dieselbe Erscheinung wie b₂ in der Gegenlesung von (B2): Termzählungen hängen von der Basis innerhalb einer Rahmengruppe ab. Die Zählung bleibt richtig, nur muss die obere Schranke für Σ|I_M| an einer **bestmöglichen** Darstellung ansetzen.
- **Konkretisierung des Begleitchats:** Ein Basiswechsel dieser Art mischt nur Terme mit gleichem A-Faktor (oder gleichem B- oder C-Faktor). Gruppiert man die Y-Terme nach ihrem A-Faktor, ist (N) eine Frage je Gruppe: Die B ⊗ C-Teile einer Gruppe bilden einen Tensor, und gesucht ist seine Zerlegung mit kleinster Inzidenzsumme. Bei HK sind die Gruppen nach (V2) Paare mit Inzidenzsumme 1 + 2 = 3; K₀ hieße dann: Keine Gruppe muss mehr als (3/2)·|Gruppe| kosten.
- Prüfstein bleibt: mit Kappe 2 je Term genau 24m/5.

**offen** — (N) oder die Gruppenfassung; ob die Gruppen nach dem A-Faktor in jedem Verfahren mit Δ_A = 0 klein bleiben.
