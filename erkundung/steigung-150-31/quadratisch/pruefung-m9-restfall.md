Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesen: Ausschluss von r = 44 für ⟨3,2,9⟩ bei 2 ≠ 0

Nachrechnung durch den Begleitchat am 02.12.2026 zu `chatgpt-5-m9.md`. Kein Lean-Lauf. Ergebnis: in den neuen Schritten kein Fehler gefunden; der Beweis steht und fällt mit der Rahmenwahl (A.0) und mit den übernommenen Bausteinen.

## Nachgerechnet, kein Fehler gefunden

- **A.1 (Wachstumslemma).** Aus K35 folgt dim(hP₁ ∩ h′P₁) ≤ 1: Elimination gibt h·(f₁g₂ − f₂g₁)(a) = 0, K35 mit D = 2 macht daraus eine Polynomidentität, Teilerfremdheit gibt g = μf, und K35 mit D = 1 schließt (h − μh′)f₁(a) = 0 aus. Stufenbasis nach erster Nichtnullstelle: Koordinatenweise Multiplikation erzeugt keine Einträge vor dem Pivot. Daraus dim WP₁ ≥ dim W + 2 (W ⊆ J) und ≥ dim W + 3 (W ⊆ H, dim W ≥ 2).
- **A.2 (K42).** Mit W = H: dim(HP₁/H) ≥ 3, also Δ_H ≤ 2v − 3; mit K33 und K37 folgt s ≤ 2v − 3 für m ≤ 9, n ≥ 2. Schließt die Fälle 1–7 aus.
- **A.3 (Fall 8).** Faseridentität aus `../../defektklassifikation/buendel.md` §2 nachgerechnet (K″ bei d = 0 invariant, Faserindikatoren, T8, D1, U × U ⊆ D): g ≤ p ≤ 2g. Bei g = 0 folgt |Y| = 2k, dann E2 (Lean, PR 372): 18 ≤ 17.
- **B.1.** E_e ⊆ S ∩ L₀ = 0 bei d = 0; quadratische Produkte aus H_e liegen in S; b_e ≤ p aus D2*; q_Y ≤ p aus Φ_D(J³₀) ⊆ D. p = 1 gibt 18 ≤ 17; p = 2 gibt D = U × U, q_Y = 0, b_e = 2.
- **B.2 (K43).** Träger: u_i(h₀) = ψ(a_ih₀) − a_iψ(h₀) + c_ih₀ auf Ω, also h₀|_Ω auf I = supp w. Die drei Koszul-Syzygien zu h₀ sind nach K35 unabhängig, ihre Θ-Bilder c₁h₀, c₂h₀, (a₁c₂ − a₂c₁)h₀ ebenso; auf einer Faser sind sie proportional zu h₀, also trägt h₀ mindestens drei Rang-zwei-Fasern, und FB gibt drei verschiedene b₀-Werte auf I. Bei rk ψ = 2 stabilisiert c_i/c_λ den Raum span(1, b₀) auf I; wegen 1, b₀, b₀² unabhängig ist der Faktor konstant, also c₁h₀ und c₂h₀ abhängig. Widerspruch.
- **Kürzere Verfahren:** Yang (arXiv:2609.14393 v3) gibt schon R ≥ ⌈(24·9+2)/5⌉ = 44 über jedem Körper; Q21 wird dafür nicht gebraucht.

## Nicht nachgeprüft oder offen

1. **Rahmenwahl A.0 (Nachtrag: von Hand gegen die Lean-Definitionen geprüft, kein Fehler gefunden).** `frame_b0` liefert Scaled, SN2, `FiberProp` (FE) und `B0Sep` (FB); `exists_moving_frame` (`paket-b/SlopeFrame.lean`, `Moves`) setzt a(t) = (A + zB)/(1 + zB₀) und b₀ = B₀/(1 + zB₀). Koeffizientenvergleich in z: Zwei Rang-zwei-Stellen mit gleichem neuen a haben gleiches altes A und gleiches altes B (sonst wäre b ∝ a, also Rang eins). An Rang-eins-Stellen ist das neue a konstant in z, an Rang-zwei-Stellen nicht. Also sind die neuen Rang-zwei-Fasern genau die alten, FE gilt im neuen Rahmen, und weil B₀ ↦ B₀/(1 + zB₀) injektiv ist, folgt FB aus altem FE und FB. Nullformen entfallen, weil Yang schon r ≥ 44 gibt. Nicht in Lean.
2. **Übernommene Bausteine ohne Lean:** Kernungleichung 5s ≤ 12g + 24d + h* − 2ν (Q17–Q20 in Lean, Zusammensetzung in Paket 4 offen), Satz über invariante Räume, K33, K35, K37, Faseridentität, D1, D2*, Φ_D(J³₀) ⊆ D.
3. **Teil C (korrigiertes E2):** 6n ≤ dim S + 12g + 24d + h* − 2ν schließt das reine v-Profil aus, verbessert die Steigung aber nicht: Ein lineares Programm mit DIM1, DIM3, Kernungleichung und dieser Ungleichung ergibt weiter 606/125 (Optimum im reinen d-Profil).

## Literatur

Tsyganov u. a. (arXiv:2609.22054): kein Ableiten nach dem Parameter (K(t) dient nur der Unendlichkeit), keine Unabhängigkeit von Monomen auf Trägern, keine Ketten- oder Wachstumsschranken, keine Brent-Gruppen. Ihr Lemma 2 (Gleichheitsfall erzwingt einen invarianten Unterraum F ⊆ J) und Lemma 3 (gemeinsamer Eigenvektor) entsprechen dem Satz über invariante Räume. K35, K33/K42 und K43 haben dort keine Entsprechung. Yang, Lemma 9, nicht selbst gelesen.
