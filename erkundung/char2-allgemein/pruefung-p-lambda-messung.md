Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-p-lambda.md` und zur Messung (PR #513)

**übernommen (Quelle)** — ChatGPT: In Charakteristik 2 gilt P(b₀²W_λ) ⊆ P(c_λK′), Rang ≤ g + d (Basis über k(z²), Ableitung nach ζ = z²). Damit reduziert sich p_λ auf einen konstanten Transport: q^tr ≤ p_λ ≤ q^tr + g + d. Ferner δ_T ≤ 2v + b_E ≤ 2x + p_λ und s ≤ 4x + 2q^tr. Keine unbedingte Schranke für p_λ.

**hergeleitet (Prosa)** — Nachgerechnet: c_λ = D_λ/C² (die z-Terme heben sich auf), ∂_ζ c = b₀²c in Charakteristik 2, und die Zerlegung b₀ = c·(A₀B₀/D_λ) + z·b₀² auf Ω. Diese drei Schritte tragen.

**übernommen (Quelle)** — Messung (Claude Code, Opus): An 41 Zerlegungen mit d ≥ 1 gilt p_λ = 0 und δ_T = 0, keine der 7398 Einzelprüfungen verletzt. Die Daten sind aber entartet (s ≤ 1, K₂ = 0); die Frage ist damit nicht entschieden. Einziger belastbarer Befund: In allen Datensätzen mit d ≥ 1 gilt U ⊆ L₀, also p_λ = 0 aus strukturellem Grund.

**hergeleitet (Prosa)** — Folgerung: Gälte U ⊆ L₀ allgemein bei d ≥ 1 unter FE, so wäre p_λ = 0 und nach (20) der Vorarbeit s ≤ 3x; das ergäbe in jeder Charakteristik die Steigung 111/23 und eins über Yang für große m (nach `reserve.py` ab m = 42, mit einzelnen Ausnahmen darunter). Die Kernungleichung mit K ≤ 3 (und damit 606/125 in jeder Charakteristik) folgt daraus nicht, weil δ_T dann nur durch 2x beschränkt ist.

**offen** — Ob U ⊆ L₀ bei d ≥ 1 aus FE folgt, hängt am Beweis von `zero_d_omega_le_Kpp`, den bisher niemand außerhalb von Paket 11 gelesen hat. Die Messdaten sind dafür zu schwach.
