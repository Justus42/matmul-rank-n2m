Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-omega-defekt.md`

**übernommen (Quelle)** — Kernaussagen: (1) q_Ω = dim P(F^Ω) ≤ g + d, über jedem Körper, ohne FE und ohne bewegten Rahmen. (2) Daraus p_λ ≤ g + d, s ≤ 4g + 8d und mit der vollständigen DIM2 die Steigung 198m ≤ 41R für jeden Körper (198/41 ≈ 4,8293 > 24/5). (3) Ein SC/FE-Verfahren über GF(4)(z) mit m = 1, r = 12, g = 6, d = 2 widerlegt U ⊆ L₀ und F^Ω ⊆ K″.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet, Schritt für Schritt:
- (5): V = K′ ⊕ T mit T = span{aᵢp_k} aus `brent_groups_gen`; S ⊆ K′ gibt dim(S + T)^⊥ = r − dim S − 3m = g.
- (7): D_a = D ∩ (aC)^⊥ ist der Annihilator von P(aC) in D = C^⊥, also codim_D D_a = dim P(aC) ≤ d.
- (8): Für h ∈ S gibt (4) ein v ∈ C mit ch − av ∈ C; daraus ⟨cy, h⟩ = ⟨ay, v⟩ = 0.
- (9): c = b − ab₀; aᵢy und aᵢay liegen in (K′)^⊥, b·p_k und b₀p_k in K′; also cy ⊥ T.
- (10)–(12): c ist auf Ω invertierbar und auf Y null, daher rk(D_a → F^Ω) ≤ g; der Übergang zu D kostet höchstens d; Dualität gibt q_Ω ≤ g + d.
- (26)–(27): 5s ≤ 20g + 40d in DIM2 eingesetzt ergibt 3m ≤ 8x + 12,5(g + 2d) ≤ 20,5x; mit x = 5r − 24m folgt 990m ≤ 205r, also 198m ≤ 41r.
Diese Kette trägt und enthält keine Division durch 2. Die Datei `SlopeDimensionsIntegrated.lean` enthält keine Voraussetzung an die Charakteristik.

**offen** — Nicht nachgerechnet: die Inklusion P(cS) ⊆ P(aC) in (4) (Zitat aus `SlopeBrentFixed`), der Rangübergang von beliebigen Verfahren zum skalierten Rahmen über jedem Körper, und das Gegenbeispiel in §3 (Rechnerprüfung steht aus; für die Steigung nicht nötig). Gegenlesung durch ein Nicht-OpenAI-Modell oder ein Lean-Bau stehen aus.
