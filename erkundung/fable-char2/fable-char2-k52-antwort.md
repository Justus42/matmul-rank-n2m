Außerhalb der Stufen, ungeprüft, kein Status.

Charakteristik 2, ⟨3,2,9⟩: Ersatz für K52 über die zweite Hasse-Ableitung
0. Ergebnis

hergeleitet (Prosa). Zu (a): Für Fall B ja, für Fall A nein.

Fall B fällt. moving_second_brent_range hat eine Fassung ohne 2 ≠ 0, wenn man die zweite Hasse-Ableitung statt der zweiten gewöhnlichen Ableitung nimmt: brentQ(ker brentU) ⊆ S ⊓ Usp. Bei d = 0 mit Faserinklusion ist S ⊓ Usp = 0, also brentQ = 0, und daraus folgt s = 0. Fall B hat s = 1.
Fall A fällt so nicht. Der Ersatz für K52 lautet 6n − κ ≤ dim S, wobei κ die Dimension der Relationen h₀ + a₁²h₁₁ + a₂²h₂₂ = 0 in H³ ist. Fall A erfüllt das mit κ = 1 als Gleichheit.

offen. Ich habe nichts gebaut und kein Skript laufen lassen. Die Definitionen von Dsp, Gmap, L0, Kpp, Theta, brentU, brentQ und die Datei paket-3/SlopeQuadratic.lean (T-42) liegen nicht im Material. Ich habe sie aus den Verwendungen in den vorliegenden Dateien erschlossen. Die Kernidentität (H2′) in §2 hängt davon nicht ab, §3 und §4 schon.

1. Wo die 2 eingeht

übernommen (Lean-Dateien im Material).

Stelle	was dort steht	was in Charakteristik 2 verloren geht
SlopeBrentMoving.lean, total_first	D(unscaledFirst ξ) = −2·Σ Bᵢ·p(ξᵢ) + unscaledFirst ξ′. Der Term Bᵢ·p(ξᵢ) entsteht zweimal, aus D(Aᵢ) und aus D(Q ξᵢ).	der ganze brentQ-Term
ebenda, differentiated_second	2 • brentQ j = −brentU j′ für brentU j = 0	Es bleibt brentU j′ = 0. Über brentQ j sagt die Gleichung nichts mehr.
ebenda, mem_of_two_smul_mem hTwo in moving_second_brent_range und moving_second_direction_range	Division durch 2	brentQ(ker brentU) ⊆ range brentU
SlopeFiberK52.lean, zero_brentU_brentQ	reicht hTwo nur an T-17 weiter	brentQ = 0 bei d = 0
SlopeQuadraticBound.lean, quadratic_dimension_budget	einzige Verwendung ist quadratic_kernel_bound M hs hTwo (T-42); der Rest ist Rang–Nullität	die Schranke für K2; im fehlerfreien Fall K₂(H) = 0
SlopeGrowthTwo.lean, degree_two_independent	Gradient mit 2*q 0, 2*q 3, 2*q 5	in der vorliegenden Datei nichts

übernommen (SlopeGrowthTwo.lean). Der Auftrag nennt das Gradientenargument als Stelle mit 2 ≠ 0. Die vorliegende Datei hat dort schon den Zweig by_cases hTwo mit square_columns_independent (Frobenius auf einem 3×3-Minor). Kein öffentlicher Satz der Datei trägt hTwo. Das passt zu O1 der Restbilanz.

2. Ersatz für moving_second_brent_range

hergeleitet (Prosa). Mit den Konstanten aᵢ, bᵢ, p, q von alg über k setze für ξ ∈ F^{3m}:

G₀ξ = Σᵢ aᵢ·q(ξᵢ),   G₁ξ = Σᵢ (bᵢ·q(ξᵢ) − aᵢ·p(ξᵢ)),   G₂ξ = Σᵢ bᵢ·p(ξᵢ)
𝔾(z) = G₀ + z·G₁ − z²·G₂

Ausmultiplizieren von Aᵢ = aᵢ + z·bᵢ und Q(ξ) = q(ξ) − z·p(ξ) gibt:

unscaledValue ξ  = 𝔾(z)ξ
unscaledFirst ξ  = (G₁ − 2z·G₂)ξ = 𝔾^[1](z)ξ
Σᵢ Bᵢ·p(ξᵢ)      = G₂ξ = −𝔾^[2]ξ

Die drei Größen des Lean-Codes sind also die nullte, erste und zweite Hasse-Ableitung desselben quadratischen Matrixpolynoms. Der Code wendet D zweimal an, und D∘D = 2·D^[2]. Daher kommt die 2.

hergeleitet (Prosa). Die Hasse-Ableitungen D^[n] auf k(z) erfüllen D^[2](fg) = D^[2]f·g + D^[1]f·D^[1]g + f·D^[2]g in jeder Charakteristik. Für 𝔾ξ = 0:

0 = D^[1](𝔾ξ) = 𝔾^[1]ξ + 𝔾ξ^[1]
0 = D^[2](𝔾ξ) = 𝔾^[2]ξ + 𝔾^[1]ξ^[1] + 𝔾ξ^[2]
⇒  G₂ξ = 𝔾^[1]ξ^[1] + 𝔾ξ^[2]                                  (H2)

hergeleitet (Prosa). Sei j ∈ J³₀ mit Koordinaten ξ und brentU j = 0. Dann ist 𝔾ξ^[1] = 0, also j′ := (Q(ξᵢ^[1]))ᵢ ∈ J³₀, wie in differentiated_second. Mit second_normalized, first_normalized und sum_normalized wird (H2) nach Kürzen von A₀ zu

brentQ j = Σᵢ aᵢ·Q(ξᵢ^[2]) − brentU j′          (aᵢ = aVec M i)        (H2′)

Der erste Summand liegt in S = J·P₁, der zweite nach moving_brent_range. Mit second_mem_U folgt:

T-17′:  (ker brentU).map brentQ ≤ S ⊓ Usp        ohne Voraussetzung an 2

hergeleitet (Prosa). Gegenproben:

Charakteristik ≠ 2. differentiated_sum auf j′ gibt brentU j′ = 2·Σ aᵢQ(ξᵢ^[2]). Damit wird (H2′) zu brentQ j = −½·brentU j′. Das ist die Lean-Identität.
Charakteristik 2, von Hand. Für ξ = ξ₀ + z²ξ₂ mit konstanten ξ₀, ξ₂ heißt 𝔾ξ = 0: G₀ξ₀ = G₁ξ₀ = G₁ξ₂ = G₂ξ₂ = 0 und G₂ξ₀ = G₀ξ₂. Die Lean-Identität wird zu 0 = 0, weil ξ′ = 0. (H2) gibt G₂ξ = G₀ξ₂ = 𝔾ξ^[2], was stimmt.
Zweiter Weg. Dieselbe Formel kommt im skalierten Rahmen heraus, mit D^[1]aᵢ = cᵢ und D^[2]aᵢ = −b₀cᵢ.
3. Folgen bei d = 0: brentQ = 0, s = 0, Fall B

übernommen (SlopeFiberK52.lean). Ohne hTwo stehen dort:

zero_d_brentU: brentU = 0 bei d = 0 und Fasereigenschaft.
Im Beweis von usp_le_g: Usp ≤ L0 und S ⊓ Usp = ⊥ (hUL, hInf).
zero_brent_directional, zero_brent_quadratic_budgets, c_comb_injective.
Im Beweis von c_square_mem_usp: directionalW l (a₁h) = c₁²·h für h ∈ V₀ mit psi h = 0, l = (1,0).

hergeleitet (Prosa). Bei d = 0 ist ker brentU = J³₀. T-17′ gibt brentQ j ∈ S ⊓ Usp = 0 für alle j, also brentQ = 0. Das ersetzt zero_brentU_brentQ in jeder Charakteristik.

hergeleitet (Prosa). Dann sind alle gerichteten Fehler null und bE = 0, also psi = 0 auf H. Für h ∈ V₀ folgt c₁²·h = directionalW l (a₁h) = 0, punktweise c₁·h = 0, und nach c_comb_injective h = 0. Also:

d = 0 und Fasereigenschaft  ⇒  s = 0        (jede Charakteristik)

hergeleitet (Prosa). Fall B (3,1,0,0,0,4,1) hat d = 0 und s = 1 und ist damit ausgeschlossen. In der Fallunterscheidung von gemini-12 §1 ersetzt d = 0 ⇒ s = 0 den Filter s ≤ 2g. Bei d = 0 bleibt dann 3 + 2g + 3e + h* = 4, also nur Fall A. Die Fälle d ≥ 1 fallen wie dort an K39a und K39b.

hergeleitet (Prosa). Zwei Querproben für Fall B, beide mit denselben Eingängen brentU = brentQ = 0:

Aus §4 folgt K₁(H) = 0, also 3n ≤ m. Fall B hat 3·4 > 9.
Die Relation R1 = (−h₁, h₀, 0, 0, 0, 0) aus gemini-12 hat einen Eintrag an einer Stelle, die nach §4 null sein muss.
4. Ersatz für K52 im fehlerfreien Fall, Fall A

offen. T-42 liegt nicht vor. Ich kann die Zeile mit der 2 dort nicht benennen. Der folgende Absatz rekonstruiert den Kern für brentU = brentQ = 0; das ist die Lage beider Profile.

hergeleitet (Prosa). Schreibe τ(h) := π(h) + b₀h. Aus directionalU = directionalW = 0 und directional_d2 folgt für h ∈ H:

(F-a)  π(aᵢh) = aᵢπ(h) − cᵢh,   also  τ(aᵢh) = aᵢτ(h) − cᵢh
(F-b)  cᵢ·τ(h) = 0,              also  τ(h) lebt auf Y
(F-c)  Σᵢ aᵢτ(jᵢ) = Σᵢ cᵢjᵢ     für j ∈ J³₀   (aus brentU j = 0 und bᵢ = cᵢ + aᵢb₀)

hergeleitet (Prosa). K₁(H) = 0: Für (g₀,g₁,g₂) ∈ H³ mit Σ aᵢgᵢ = 0 lebt die linke Seite von (F-c) auf Y, die rechte c₁g₁ + c₂g₂ auf Ω. Beide sind null, und c_comb_injective gibt g = 0.

hergeleitet (Prosa). K₂(H): Sei Σ_μ a^μ h_μ = 0 mit h_μ ∈ H, μ ∈ {0,1,2,11,12,22}. Wende (F-c) und (F-a) auf j = (h₀, h₁ + a₁h₁₁ + a₂h₁₂, h₂ + a₂h₂₂) an:

Σ_μ a^μ τ(h_μ) = c₁·g₁ + c₂·g₂
g₁ = h₁ + 2a₁h₁₁ + a₂h₁₂,    g₂ = h₂ + a₁h₁₂ + 2a₂h₂₂

Links steht etwas auf Y, rechts auf Ω, also c₁g₁ + c₂g₂ = 0. Es ist a₁g₁ + a₂g₂ = −(2h₀ + a₁h₁ + a₂h₂) ∈ J. Das Argument von c_comb_injective braucht nur g₁, g₂, a₁g₁ + a₂g₂ ∈ J und gibt g₁ = g₂ = 0 und 2h₀ + a₁h₁ + a₂h₂ = 0. Das sind drei Elemente von K₁(H) = 0:

h₁ = h₂ = h₁₂ = 0,     2h₀ = 2h₁₁ = 2h₂₂ = 0

Die 2 ist die Ableitung von aᵢ². In Charakteristik ≠ 2 folgt K₂(H) = 0, das ist K52. In Charakteristik 2 gehen genau die drei Diagonaleinträge verloren:

K₂(H) = { (h₀,0,0,h₁₁,0,h₂₂) : h₀ + a₁²h₁₁ + a₂²h₂₂ = 0 },    κ := dim K₂(H)
K52′:  6n − κ ≤ dim S        (d = 0, Fasereigenschaft, Charakteristik 2)

hergeleitet (Prosa). Fall A: n = 3, m = 9, dim S = 17. Aus K₁(H) = 0 folgt J = H·P₁ (9 = 9), also S = H·P₂ und κ = 18 − 17 = 1. K52′ gilt mit Gleichheit. J³₀ hat Dimension 10: neun Koszul-Syzygien aus H und die eine Relation R = (h₀, a₁h₁₁, a₂h₂₂). Die Zählung schließt Fall A nicht aus.

hergeleitet (Prosa). Was sich über R zusätzlich sagen lässt:

brentQ(R) = 0 ausgeschrieben ist c₁²h₁₁ + c₂²h₂₂ = 0. Auf Ω ist (h₀,h₁₁,h₂₂)(t) also proportional zu den Quadraten der drei 2×2-Minoren von α_t.
Die zweite Hasse-Ableitung der Relation h₀ + a₁²h₁₁ + a₂²h₂₂ = 0 gibt dieselbe Gleichung, nichts Neues.
Höhere Hasse-Ableitungen geben nichts mehr. Aus brentU = brentQ = 0 folgt ker 𝔾(z) = (ker G₀ ∩ ker G₁ ∩ ker G₂) ⊗ F. J³₀, H und R sind also über k definiert und hängen nicht von z ab.

hergeleitet (Prosa). Der letzte Punkt gibt eine Fassung von Fall A ohne bewegten Rahmen. Mit α_t ∈ k^{3×2} (Spalten a(t), b(t)) und β_t ∈ k^{2×m} (Zeilen p(t), q(t)) ist

𝒳 := ker G₀ ∩ ker G₁ ∩ ker G₂ = { Ξ ∈ k^{3×m} : α_tᵀ·Ξ·β_tᵀ ∈ k·1₂ für alle t }

und bei d = 0 mit Fasereigenschaft gilt dim_k 𝒳 = 6m − r + g. Fall A verlangt dim 𝒳 = 10.

offen. Ob c₁²h₁₁ + c₂²h₂₂ = 0, die Unabhängigkeit von z und die Fassung über 𝒳 in der Fall-A-Kette (gemini-13 bis -17, rk Sym³(n) = 10, Kern R) schon stehen, kann ich ohne diese Dateien nicht sagen. Fall A bleibt offen.

5. Die vier Ansätze einzeln

hergeleitet (Prosa).

Ansatz	Fall B	Fall A
schwächere Konstante (K52′)	nicht nötig	scheitert: 18 − 1 ≤ 17 ist erfüllt
Frobenius / Quadrate	nicht nötig	scheitert: Der Minor-Trick aus square_columns_independent braucht skalare Koeffizienten vor einem einzigen h. Bei R stehen drei verschiedene h aus H.
Hasse-Ableitung	trägt (§2, §3)	scheitert: liefert nur brentQ = 0, was dort wegen U = 0 schon gilt
andere Brent-Gleichung	nicht nötig	keine gefunden

offen. Eine Fassung der Kernungleichung für d > 0 in Charakteristik 2 habe ich nicht gesucht. Nach O1 und §3 wird sie für ⟨3,2,9⟩ nicht gebraucht.

6. Lean-Seite

hergeleitet (Prosa). Vorgeschlagene neue Köpfe, nicht elaboriert:

theorem exists_hasse_pair (k) [Field k] :
    ∃ (D₁ : Derivation k (RatFunc k) (RatFunc k)) (D₂ : RatFunc k →ₗ[k] RatFunc k),
      D₁ (z k) = 1 ∧ D₂ (z k) = 0 ∧
      ∀ f g, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g

-- total_second:  D₂ (unscaledValue ξ t) =
--   unscaledValue (D₂ ξ) t + unscaledFirst (D₁ ξ) t − Σ i, Bcoeff i t * pLinear (ξ i) t

theorem moving_second_brent_range' (hm : Moves alg M) (hs : Scaled M) :
    (LinearMap.ker (brentU M)).map (brentQ M) ≤ subP1 M (J M) ⊓ R328.Usp M

theorem zero_d_brentQ (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : brentQ M = 0

theorem zero_d_s_eq_zero (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : s M = 0

hergeleitet (Prosa). Zu exists_hasse_pair: Der Ringhomomorphismus k[z] → F⟦ε⟧, z ↦ z + ε, schickt Polynome ≠ 0 auf Einheiten (konstanter Koeffizient ≠ 0) und setzt sich auf F fort. D_n ist der Koeffizient von εⁿ. Die Alternative: T-17′ nur für polynomiale ξ zeigen und Polynomial.hasseDeriv benutzen. Welche Mathlib-Namen dafür im fixierten Stand vorhanden sind, habe ich nicht nachgesehen.

hergeleitet (Prosa). Der Rest ist Umbau von Vorhandenem. zero_d_brentQ braucht hInf aus usp_le_g als eigenes Lemma. zero_d_s_eq_zero braucht die Gleichung hz aus c_square_mem_usp als eigenes Lemma. In L1 kommt zero_d_s_eq_zero als Filter dazu; dann gibt omega nur Fall A aus. L4 der Restbilanz entfällt. Aufwand nach dem Maßstab der Restbilanz: klein bis mittel.

7. Was zuerst zu prüfen ist

offen.

(H2′) durch ein anderes Modell lesen lassen. (H2) selbst gilt für beliebige Matrizen G₀, G₁, G₂ und lässt sich mit Zufallsmatrizen über GF(2)[z] testen. Die eigentliche Fehlerquelle ist die Übersetzung über die drei Normierungslemmata.
total_second und moving_second_brent_range' in Lean bauen. Erst danach zählt der Ausschluss von Fall B als mehr als Prosa.
§4 gegen paket-3/SlopeQuadratic.lean (T-42) und gegen die Fall-A-Dateien abgleichen.

hergeleitet (Prosa). Zu (b): entfällt, weil (a) für Fall B trägt.