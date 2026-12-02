Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtrag zur Steigung aus quadratischen Relationen

Der neue Längenschluss ist `606 * m ≤ 125 * r` bei `(2 : K) ≠ 0`. Paket 3 zählt den Kern der quadratischen Auswertung auf `H_e` und verbindet ihn mit den Fehlerbildern auf `Y` und `Ω`. Paket 4 kombiniert diese Abschätzungen mit DIM1 und DIM3. Die neue Kette ersetzt L6 und L7.

[Q17–Q21](../quadratisch/chatgpt-2-606-125.md) · [Q8 und Q12](../quadratisch/chatgpt-1-339-70.md) · [Audit zu Q3–Q6](../quadratisch/gemini-4-audit-und-omega.md) · [Prüfnotiz](../quadratisch/pruefnotiz.md) · [Paket 1](paket-1/SlopeBrentFixed.lean) · [Paket 2](paket-2/SlopeBrentMoving.lean)

## Paket 3 · Quadratische Auswertung und gemeinsame Richtung

Die Satzköpfe stehen in `YangBounds.Slope.Brent`. Ohne eigene Körperbinder gelten `{K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)`. Das Modul verwendet `S8.f0N M` als `H`. Der Lean-Raum `HE M` ist der Kern von `psi M` **in** `H`. `heInAmbient M` liefert die Einbettung in `Fin r → K`. Die sechs Koeffizienten haben die Reihenfolge `00, 01, 02, 11, 12, 22`. `HP2 M` ist das Bild der quadratischen Auswertung auf `H⁶`, `K2 M` ihr Kern auf `HE⁶`. Im bewegten Abschnitt gelten `{k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 m r} {N : BilinearAlgorithm (RatFunc k) 3 2 m r}`.

- `bE` ist der Rang von `psi`. `rE` ist der Rang von `directionalU` auf `HE`. `EE` ist die Summe der beiden Koordinatenbilder auf `HE`.
- `qY` ist der Rang von `onSet (Yset M) ∘ₗ brentU M`. `nu` zählt den Rang von `directionalU` auf ganz `HLambda` mit Ausgabe auf `Y`.
- `GoodDirection` verlangt Nichtnullheit von `cLam` auf `Ω` und Dominanz beider Koordinatenränge in zwei Büscheln. Deren Definitionsbereiche sind `HE` mit voller Ausgabe sowie `H` mit Ausgabe auf `Y`. Die zweite Rangbedingung auf dem festen Definitionsbereich `H` reicht für Q20, da `H ≤ HLambda`.

```lean
-- T-40, Q12. The second-degree evaluation grows by at most five codimensions.
theorem quadratic_target_bound :
    (finrank K (HP2 M) : ℤ) ≤ n M + 5 * v M

-- T-41, Q17. The three Ω-row errors together with the Y-error detect every relation.
theorem quadratic_witness_injective (hs : Scaled M) (hTwo : (2 : K) ≠ 0) :
    Function.Injective (quadraticWitness M hs)

-- T-42, Q18. The rank budget for quadratic relations on H_e.
theorem quadratic_kernel_bound (hs : Scaled M) (hTwo : (2 : K) ≠ 0) :
    finrank K (K2 M) ≤ qY M + 3 * finrank K (EE M)

-- T-43, L5. The first directional error on H_e and the defect map share H.
theorem rank_directional_H_eq (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    bE M + rE M l = finrank K (LinearMap.range (directionalOnH M l))

-- T-44, Q19. The first error supported on Ω has dimension ε - ν.
theorem directional_omega_rank (hs : Scaled M) (l : Fin 2 → K) :
    finrank K ↥(LinearMap.range (directionalU M l) ⊓ Usp M) = epsilon M l - nu M l

-- T-45, Q19. The rank on Y is unavailable to the second directional error.
theorem moving_joint_budget (hm : Moves alg N) (hs : Scaled N) (hTwo : (2 : RatFunc k) ≠ 0)
    (l : Fin 2 → k) (hnz : ∀ t ∈ Om N, cLam N (liftDirection l) t ≠ 0) :
    bE N + rE N (liftDirection l) ≤ 2 * epsilon N (liftDirection l) - nu N (liftDirection l)

-- T-46. The common space E_e has dimension at most twice the generic rank.
theorem rank_EE_le (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (EE M) ≤ 2 * rE M l

-- T-47, Q20. The remaining syzygies contribute at most h_* to the first error on Y.
theorem Y_error_bound (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    (qY M : ℤ) ≤ 4 * (nu M l : ℤ) + hStar M

-- T-48. One constant satisfies the nonvanishing and both generic rank conditions.
theorem exists_good_direction {k : Type u} [Field k] [Infinite k] [Algebra k K] (hs : Scaled M) :
    ∃ t : k, GoodDirection M ![1, algebraMap k K t]
```

**Q12.** Quotientenrang für die Multiplikationen mit `a₁, a₂` modulo `H`, dann für `a₁², a₁a₂, a₂²` modulo `HP₁`. Jeweils liegt `V₀` im Kern. Damit kosten die fünf Bilder je höchstens `v` Dimensionen.

**Q17 und Q18.** Die symmetrische Matrix hat Diagonale `2h_ii`. Ihre Zeilenkontraktion `j` ist eine Syzygie, weil die doppelte quadratische Auswertung null ist. Auf `Ω` gilt Q2 in der Form `Σ aᵢ eᵢ = u(j) + 2 Θ(j)`. Verschwinden die drei Zeilenfehler und `u(j)|Y`, liegt `u(j) = −2 Θ(j)` in `K′ ∩ Z`. Die Injektivität von `Theta` auf `J30` gibt `j = 0`. Dieselbe Injektivität auf jeder Zeile liefert die verschwindende Matrix. Für Q18 liegen die drei Zeilenfehler in drei Kopien des auf `Ω` eingeschränkten `EE`. Der vierte Partner liegt im `qY`-dimensionalen Bild.

**L5 und Q19.** D2* und die Nichtnullheit von `cLam` auf `Ω` geben die Kerngleichheit zwischen dem Fehlerpaar auf `H` und dem ersten Fehler auf `HE`. L4 beschränkt den zweiten Fehler auf dem Kern des ersten durch `E_λ ∩ U`. Der Rangverlust bei der Restriktion von `E_λ` auf `Y` ist genau dieses Schnittmaß, weil `E_λ ≤ K′` und `Y` und `Ω` den Grundraum partitionieren. Die Subtraktion in Q19 ist in `ℕ` formuliert. Die Rangmonotonie liefert `nu ≤ epsilon` für die spätere Übertragung nach `ℤ`.

**Q20 und Richtungswahl.** Das Bild von `Fam.delta` auf `cube H` ist der Spann der drei Koszul-Familien. Ihre Fehler auf `Y` werden von den beiden Koordinatenbildern und zwei Multiplikationsbildern dieser Räume erzeugt. Die Kodimension des Koszul-Bildes in `J30` ist höchstens `hStar`, mit `famV0_finrank_cube_ge` und `famV0_finrank_ker_le`. Für die gemeinsame Richtung genügen endlich viele Ausschlüsse. Ein Rangtest für `f + t g` wird über `range g` auf eine quadratische Abbildung komprimiert. Ihre Determinante ist ein charakteristisches Polynom, also monisch. Der andere Rangtest tauscht `f,g` und ersetzt den von null verschiedenen Parameter durch seinen Kehrwert. Zu den Rang-Ausschlüssen auf beiden Definitionsbereichen kommen die höchstens endlich vielen Nullstellen von `c₁ + t c₂` auf `Ω`.

Größtes technisches Risiko ist der Wechsel zwischen dem Kern in `H`, seiner Einbettung in den Umgebungsraum und der auf `Ω` eingeschränkten Ausgabe in der quadratischen Kopplung. Zwischenziel sind T-40 bis T-42 mit vollständigen Beweistermen und Axiomausgabe.

## Paket 4 · Arithmetik und Rangbrücke

Geplantes Modul `YangBounds.SlopeQuadraticBound`, Namensraum `YangBounds.Slope.Brent`. Bei T-49 bis T-51 gelten wieder `{K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)`.

```lean
-- T-49 · Rang-Nullität der quadratischen Auswertung
theorem quadratic_dimension_budget (hs : Scaled M) (hTwo : (2 : K) ≠ 0) :
    6 * (n M - (bE M : ℤ)) ≤
      (finrank K (HP2 M) : ℤ) + (qY M : ℤ) + 3 * (finrank K (EE M) : ℤ)

-- T-50 · DIM3
theorem quadratic_dim_three (hs : Scaled M) :
    5 * n M = 3 * (m : ℤ) - 3 * x M + 5 * (g M + d M + e M)

-- T-51 · Q21
theorem quadratic_master (hs : Scaled M) (hTwo : (2 : K) ≠ 0)
    (l : Fin 2 → K) (hgood : GoodDirection M l)
    (hbudget : bE M + rE M l ≤ 2 * epsilon M l - nu M l)
    (hL3 : (epsilon M l : ℤ) ≤ g M + 2 * d M) :
    6 * (m : ℤ) + 9 * v M + 5 * g M + 48 * e M + 17 * hStar M + 4 * (nu M l : ℤ) ≤
      25 * x M

-- T-52 · Längenschranke für skalierte Verfahren über dem konstanten Körper
theorem scaled_quadratic_length_bound {k : Type u} [Field k] [Infinite k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hTwo : (2 : k) ≠ 0) :
    606 * m ≤ 125 * r

-- T-53 · Allgemeine Längenschranke
theorem quadratic_algorithm_length_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    606 * m ≤ 125 * r

-- T-54 · Rang in YangBounds
theorem quadratic_rank_lower_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    606 * m ≤ 125 * YangBounds.tensorRank K 3 2 m
```

T-49 benutzt Rang-Nullität auf `Fin 6 → HE M`. Die Auswertung hat Bild in `HP2 M` über die Einbettung von `HE` in `H`, und Rang-Nullität für `psi` gibt `dim HE = n − b_e`. T-50 folgt aus DIM1, DIM2 und `n = s + v`. T-51 setzt Q12, Q18, Q19, Q20 und `dim EE ≤ 2 r_e` in T-49 ein. Nach Verrechnung von `r_e` bleibt `5n ≤ 5v + 12g + 24d + h_* − 2ν`. Mit DIM1 und DIM3 ergibt sich Q21 über `ℤ`.

T-52 verwendet `exists_moving_frame`. Über `RatFunc k` wählt T-48 ein `t : k`. Die Richtung `![1, algebraMap k (RatFunc k) t]` ist `liftDirection ![1,t]`. Auf diesem einen Rahmen liefern T-45 und T-16 die beiden Budgets für T-51. Nichtnegativität der aus DIM1 bekannten Defekte und `nu ≥ 0` geben `6m ≤ 25x`. Mit `x = 5r − 24m` folgt die Längenschranke. T-53 nutzt wie Paket F den Wechsel nach `RatFunc K`, `removeZeroAlpha`, `Fam.frame_gen` und die Längenmonotonie. T-54 wendet T-53 auf `YangBounds.tensorRank_attained` an.

Größtes technisches Risiko ist die einheitliche Richtung beim Instanziieren von T-45, T-48 und T-51 sowie die Subtraktion beim Wechsel von `ℕ` nach `ℤ`. Zwischenziel sind T-49 bis T-51 im skalierten Rahmen. Danach folgen Körperwechsel und Rangbrücke.

## Öffentlicher Satztyp

T-55 in `MatMulRank.SolutionQuadraticSlope` und T-56 im separaten Modul `MatMulRank.ChallengeQuadraticSlope` tragen in `namespace MatMulRank` mit `universe u` denselben Kopf.

```lean
-- T-55 und T-56
theorem rank_three_two_quadratic_slope_lower_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    606 * m ≤ 125 * tensorRank K 3 2 m
```

Die Lösung verwendet `MatMulRank.tensorRank_eq_yangBounds` und T-54. Die geplante Challenge-Datei übernimmt den gemeinsamen Definitionsblock einschließlich Markierungszeilen bytegleich aus [ChallengeSlope.lean](../../steigung-bauplan/paket-f/ChallengeSlope.lean). Ihr separater Satzplatz trägt ein `sorry`. Für die beiden endgültigen Module sind getrennte Importläufe mit Vergleich von `#check`, `#print axioms` und SHA-256 vorgesehen.
