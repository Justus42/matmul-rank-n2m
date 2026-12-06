Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `methodentransfer-antigravity.md` (PR #535)

**übernommen (Quelle)** — Antigravity (Gemini 4 Neon, Reasoning hoch), vier Quellen.
- Übersetzung des Split Flattening: Δ_A = Σ rk(α_t) − 6m = r + |Ω| − 6m. Für die A-Familie ist Δ_A = 0, für E₁₁ gilt Δ_A ∈ {1,…,4}, für B₁₀ und B₁₁ Δ_A ∈ {2,3,4}, für C₁₁ Δ_A ∈ {3,…,8}.
- A-Familie: Die Sättigung nach Yang–Zhao liefert α_tβ_sγ_tα_s = δ_{ts}α_t. Das ist Fables (★), jetzt ohne Rahmen für m = 9, 10, 11. Diese Identitäten sind aber zusammen mit Δ_A = 0 gleichwertig zu den Brent-Gleichungen. Ein Widerspruch nach Art von Prop. 5.3 (⟨3,3,3⟩) entsteht daraus nicht.
- Höchste Einschätzung: Tomars Gram-Form bei positivem Überschuss für E₁₁ mit Δ_A = 1, also β_sγ_ωα_s = δ_{sω}I₂ − U_ω m_sᵀ mit einem Rang-eins-Defekt.
- Mittel: zwei Substitutionsschranken nach Wu–Peng für A₉.
  - Die Reduktion m = 9 → 8 hat gegen R(⟨3,2,8⟩) = 40 nur Schlupf 1.
  - Für jede Y-Faser der Größe s gilt s − p ≤ 3.
- OpenAI ω = 9/4 ist verworfen.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet, an `erkundung/char2-fallA/suche/hk45.json` über ℚ mit γ = wᵀ in der Spurform:
- Brent gilt.
- Σ rk(α_t) = 54 = 6m bei neun Rang-zwei-Termen.
- Alle 45² Kreuzidentitäten gelten.

Damit stimmt die Abgrenzung: Die Sättigung allein schließt nichts aus, Hopcroft–Kerr erfüllt sie selbst. Die Formel Δ_A = r + |Ω| − 6m ist für die A-Familie direkt nachzurechnen (5m − 1 + m + 1 = 6m). Einordnung: Für die A-Familie bestätigt das, dass der Weg über das Blocksystem in `chatgpt-a-familie-9-11.md` der richtige ist. Neu sind zwei Linien, die bisher niemand bearbeitet: E₁₁ mit Tomars Gram-Form und die Substitution m = 9 → 8 bei A₉.

**offen** — Nicht nachgerechnet:
- die Δ_A-Bereiche für E₁₁, B₁₀, B₁₁ und C₁₁ und die Gleichsetzung mit g + u + d_Ω + q;
- die Substitutionsschranken in §2.3, insbesondere die Zahl von drei γ-Pivots je Richtung v.

Die Schlupf-1-Schranke setzt R(⟨3,2,8⟩) = 40 über dem jeweiligen Körper voraus, also auch in Charakteristik 2.

**übernommen (Quelle)** — `STATUS.md`: B-038, R(⟨3,2,8⟩) = 40 über jedem Körper, Status geprüft, auf `stufe12`. Die Voraussetzung der Schlupf-1-Schranke liegt damit auch in Charakteristik 2 vor.
