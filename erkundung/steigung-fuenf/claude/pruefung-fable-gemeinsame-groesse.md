Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-gemeinsame-groesse.md`

Antwort von Fable (`claude-fable-5-2`, Denkstufe high) über die Bridge, Batch `claude:msgbatch_01GzPktan14gqUc1LEhn7hXi`, Stand `c1abcfe`; vollständig im ersten Lauf (`end_turn`, Denken 39.596 von 46.717 Ausgabetokens), ~1,01 US-$. Auftrag `auftrag-fable-gemeinsame-groesse.md`. Gelesen ganz. Keine Rechnungen; die Schlusskette in §5 (★) hat der Chat nachvollzogen.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein Φ hergeleitet.** Alle gemeinsamen Größen aus A- und B-Seite auf Rahmenebene (Doppeletiketten, Defekte ε_s, Rang [𝔄, 𝔅], h, J_Y) verschwinden bei Δ_A = Δ_B = 0 und enthalten m nicht, nur d = 3m − ℓ. K₀ ist aber schon im doppelt exakten Fall offen. Ein Φ muss deshalb die Einbettung X ⊂ K^{3×m} benutzen (§4).
2. **Doppeletikett (§1):** Jeder Rang-eins-Term trägt ein Paar (i, k) benutzter Punkte (A-Punkt, B-Punkt). Bei b₂ = 0 geben (i, k) und (k, i) zwei Rang-eins-Basen desselben Y_{ik} mit demselben Projektor; (V2) sagt, dass sie bei HK übereinstimmen.
3. **B-Konikschar (§2):** Die B-seitige Schar am Punkt [w_k] ist W_{y_k}; (ii) heißt: w_{i(s)} ist Eigenvektor aller B_t C_s A_t.
4. **Kommutator (§3):** Rang [𝔄, 𝔅] ≤ h ≤ ⌊b₂/2⌋. Er misst h, nicht ℓ − m.
5. **Lokale Identität (L_u) (§5):** je Kernindex, charakteristikfrei; mit bloßem Zählen ist sie die Substitutionsmethode.
6. **Netzkorang ν (§5):** ν = generische Dimension des Linkskerns von D(x) = [C_t x] ∈ K^{m×ℓ}. (★) ℓ > m ⇒ ν ≥ 1 (aus der Minorenteilbarkeit des Ω-Netzes). Bei ℓ = m und det D ≢ 0 ist ν = 0, und jede Rang-eins-Matrix in X sitzt an einer Ebene im A_t. ν ist additiv auf direkten Summen und keine Funktion der Summenräume.
7. **Fehlende Aussage (§6):** (M₀) im doppelt exakten Fall ist ν = 0; mit (★) folgte K₀ bei Δ_B = 0. Stabile Fassung (M) ν ≤ c″·h, dazu bräuchte man ν ≥ ℓ − m oder eine feinere Netzgröße.
8. **Rechnungen (§8):** ν an HK5, Sechserkern, Kern 24 über P²(F₄), P²(F₁₆); Inzidenzen an HK5; polynomiale Schnitte b(x) am Kern 24.

## Einordnung

**hergeleitet (Prosa)** —
- **Wertvollste Klarstellung des Strangs seit der Paarzerlegung:** Die eingeengte Frage war falsch gestellt, soweit sie eine Größe aus A- und B-*Rahmen*daten suchte. Im doppelt exakten Fall ist die ganze Frage schon da, und dort sind alle diese Größen null. Das passt zur Gegenlesung von (B2) (h ist die Rahmengröße, b₂ nicht).
- **ν ist ein echter neuer Kandidat:** null bei HK (wenn det D ≢ 0, zu messen), mindestens eins bei ℓ > m, nicht aus Summenräumen. Schwäche: (★) gibt nur ν ≥ min(1, ℓ − m); ob ν mit ℓ − m wächst, ist offen. Die Messung ist billig und gehört an Claude Code.
- (★) hängt an der Minorenteilbarkeit bei zusammenfallenden Ebenen im A_t; Fable verlässt sich dort auf die Quelle.
- **Gegenlesung nötig** durch ein Nicht-Claude-Modell: §1 (Doppeletikett, π_{(i,k)} = π_{(k,i)}), §3 (Rang [𝔄, 𝔅] ≤ h), §5 (★) und (L_u).

**offen** — (M₀), (M), ν ≥ ℓ − m; die drei Rechnungen aus §8.
