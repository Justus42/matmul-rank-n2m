Außerhalb der Stufen, ungeprüft, kein Status.

# Paket 15: kubische und quartische Unabhängigkeit, Innenraum I, eins über Yang bei m = 15 und die Restprofile bei m = 16

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-15-16.md`. Grundlage ist `main` bei `bf6343a9b1b8e3a9c5ce05cb37bd01006f00495a` (Merge von PR #526). Gearbeitet hat eine Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Prosa-Vorlage: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, §0 bis §2, dazu die Lesenotiz `pruefung-restprofile-15-16.md`. Lean-Muster: `paket-14/` und `paket-6/SlopeGrowthTwo.lean`.

## Ergebnis in Kürze

**hergeleitet (Prosa)** — Die Ziele 1, 2, 3 und 5 sind vollständig in Lean umgesetzt. Ziel 4 ist so weit umgesetzt, wie D16 es braucht. Kein Satz enthält `sorry`, keiner setzt eine Charakteristik voraus. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`.

- Ziel 1, (10): Für 0 ≠ h ∈ V₀ sind die zehn kubischen Vielfachen linear unabhängig, für 0 ≠ h ∈ I die fünfzehn quartischen.
- Ziel 2, (7): dim HP₁ + 3s ≤ 3n + w, also dim HP₁ ≤ 3v + w. Für n ≥ 2 folgt n + 3 ≤ 3v + w, also w ≥ n + 3 − 3v.
- Ziel 3, (11) und (12): (n, s) = (7, 4) ist unmöglich, das deckt A15 und A16 ab. (n, s) = (8, 5) ist ebenfalls unmöglich, das deckt B16 ab.
- Ziel 4: (16) ist nur im Fall B = 0, EE = 0, h* = 0 umgesetzt. Dort ist die quadratische Auswertung auf H⁶ injektiv. Daraus folgt 6n ≤ r − 3m, sobald d = g = h* = 0, und damit der Ausschluss von D16. Die allgemeine Ungleichung (16) ist **nicht** umgesetzt (siehe „Was offen bleibt“).
- Ziel 5, m = 15: 24 · 15 + 7 ≤ 5 · R(⟨3,2,15⟩) über jedem Körper. Weil R eine natürliche Zahl ist, gilt damit R(⟨3,2,15⟩) ≥ 74.
- Ziel 5, m = 16: Ein Verfahren für ⟨3,2,16⟩ der Länge r mit 5r ≤ 24 · 16 + 6 hat nach Basiswechsel und Rahmen-Normierung die Länge r′ = 78. Sein bewegter Rahmen hat das Profil C16 = (v,g,d,e,h*,n,s) = (4,0,1,0,0,7,3). A16, B16, D16 und der Fall x = 1 (r′ = 77) sind ausgeschlossen.

**hergeleitet (Prosa)** — Ein Prosa-Schritt, der nicht trägt, wurde nicht gefunden. Der Lean-Weg weicht an einigen Stellen von der Prosa ab. Die Abweichungen stehen unter „Befunde zur Prosa“.

## Neue Dateien

**hergeleitet (Prosa)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-15/`.

| Datei | Inhalt | Zeilen |
| --- | --- | --- |
| `SlopeFifteen.lean` | Ziele 1 bis 5 (Modul `YangBounds.SlopeFifteen`) | 1520 |
| `ChallengeYangPlusOneFifteen.lean` | Hauptsatz zu m = 15 mit `sorry` | 57 |
| `SolutionYangPlusOneFifteen.lean` | Hauptsatz zu m = 15, Beweis über `YangBounds.lower_bound_yang_plus_one_fifteen` | 23 |
| `bericht-15.md` | dieser Bericht | |

**übernommen (Quelle)** — `SlopeFifteen.lean` importiert `YangBounds.SlopeTwentyOne` aus Paket 14. Dazu kommen vier Mathlib-Module für Polynome in mehreren Variablen: `RingTheory.MvPolynomial.Homogeneous`, `RingTheory.Polynomial.UniqueFactorization`, `Algebra.MvPolynomial.NoZeroDivisors` und `Algebra.MvPolynomial.Nilpotent`. Die Challenge-Datei ist eine Kopie von `paket-14/ChallengeSlope15031.lean`. Geändert sind nur die Titelzeile, der Satz und die Zeilen für `#check` und `#print axioms`. Die Zeilen 1 bis 43 mit dem gemeinsamen Definitionsblock sind bis auf die Titelzeile 10 gleich (`diff`).

## Sätze (Datei `SlopeFifteen.lean`, Zeile)

### Allgemeine Hilfsmittel

**hergeleitet (Prosa)** — Diese Sätze gelten über einem beliebigen Körper F.

| Zeile | Satz | Aussage |
| --- | --- | --- |
| 40 | `pow_columns_independent` | In Charakteristik p: Sind die Spalten f₁, …, fₙ ∈ F^r linear unabhängig und gilt Σᵢ fᵢ(t)^p qᵢ = 0 für alle t, so ist q = 0. Beweis: Ein nichtverschwindender Maximalminor P liefert det(P^{(p)}) = (det P)^p ≠ 0, wobei P^{(p)} die eintragsweise p-te Potenz ist. |
| 96–135 | `toP3`, `toP6`, `toP10`, `lqCoeff`, `llCoeff` | Lineare, quadratische und kubische Formen in drei Variablen als Elemente von `MvPolynomial (Fin 3) F`, dazu die Koeffizienten der Produkte l·Q und l·L |
| 180 | `toP3_irreducible` | Eine lineare Form ≠ 0 ist irreduzibel. |
| 228 | `koszul_factor` | Seien l₁ ≠ 0 und l₂ lineare Formen, wobei l₂ kein Vielfaches von l₁ ist, und P₁, P₂ Polynome mit P₁ homogen vom Grad 2. Aus l₂P₁ = l₁P₂ folgt P₁ = l₁L und P₂ = l₂L für eine lineare Form L. |

### Bewegter Rahmen (F = K(z), Abschnitt `Moving`)

| Zeile | Satz | Aussage |
| --- | --- | --- |
| 278, 285 | `cubeWeight`, `quartWeight` | Die zehn kubischen und fünfzehn quartischen Monome in a₁, a₂ (mit a₀ = 1) |
| 294 | `Isp` | I = {h ∈ V₀ : a₁h ∈ V₀, a₂h ∈ V₀} |
| 330, 391 | `cube_mul_mem_Kprime`, `quart_mul_mem_Kprime` | Für h ∈ V₀ liegt hP₃ in K′, für h ∈ I liegt hP₄ in K′. |
| 433 | `syzygy_zero_of_Theta_mem` | j ∈ J³₀ und Θ(j) ∈ K′ ergeben j = 0. |
| **441** | **`degree_three_independent`** | (10), erster Teil: 0 ≠ h ∈ V₀ ⇒ die zehn a^α·h mit \|α\| ≤ 3 (homogenisiert mit a₀ = 1) sind linear unabhängig. |
| **553** | **`degree_four_independent`** | (10), zweiter Teil: 0 ≠ h ∈ I ⇒ die fünfzehn quartischen Vielfachen sind linear unabhängig. |
| **699** | **`finrank_HP1_le`** | (7): dim HP₁ + 3·dim V₀ ≤ 3·dim H + dim I |
| **770** | **`inner_space_bound`** | (7), zweite Form: dim H ≥ 2 ⇒ dim H + 3 + 3·dim V₀ ≤ 3·dim H + dim I |
| 853 | `cross_relation` | Kreuzmultiplikation: Aus l_i(a)h′ = Q_i(a)h (i = 1, 2) folgt l₂Q₁ = l₁Q₂ als Polynomidentität. |
| **904** | **`line_quad_inter_le_one`** | Schritt zu (11): Für 0 ≠ h ∈ V₀, h′ ∈ J und h′ ∉ hP₁ gilt dim(h′P₁ ∩ hP₂) ≤ 1. |
| **991** | **`exclude_n7_s4`** | (11): dim H = 7 und dim V₀ = 4 ist unmöglich. |
| **1036** | **`quad_quad_inter_le_three`** | Schritt zu (12): Für unabhängige h, h′ ∈ I mit dim V₀ ≤ 5 gilt dim(hP₂ ∩ h′P₂) ≤ 3. |
| **1101** | **`exclude_n8_s5`** | (12): dim H = 8 und dim V₀ = 5 ist unmöglich. |

**hergeleitet (Prosa)** — Alle Sätze dieses Abschnitts außer `finrank_HP1_le` setzen `Moves alg M` voraus, also einen bewegten Rahmen M über K(z) zu einem normierten Verfahren alg über K. K ist dabei ein beliebiger Körper.

### Kernabrechnung (Abschnitte `Fixed` und `Moving16`)

| Zeile | Satz | Aussage |
| --- | --- | --- |
| 1155 | `psiAmb_lift` | (13): Für eine Fortsetzung g von π auf V und h ∈ H gilt ψ_J(l(a)h) = l(a)ψ(h) + u_l(h)\|_Ω − c_l h. |
| **1177** | **`quadEval_H_injective`** | (16) im Fall ψ = 0 auf H, u₁ = u₂ = 0 auf H und J³₀ ⊆ Δ(H³): Die quadratische Auswertung H⁶ → V ist injektiv. |
| 1258 | `J30_le_delta_of_hStar` | h* = 0 ⇒ J³₀ ⊆ Δ(H³) |
| **1285** | **`six_n_le_of_null_defects`** | d = g = h* = 0 ⇒ 6n ≤ r − 3m |

**hergeleitet (Prosa)** — `psiAmb_lift`, `quadEval_H_injective` und `J30_le_delta_of_hStar` gelten über jedem Körper K. `six_n_le_of_null_defects` gilt im bewegten Rahmen.

### Profile und Hauptsätze (Namensraum `YangBounds`)

| Zeile | Satz | Aussage |
| --- | --- | --- |
| 1328 | `fifteen_profile` | Fallprüfung bei m = 15 mit den Filtern aus Paket 14 (DIM1, DIM2, K39b, P11, s ≤ 3g + 6d). Nur das Profil (v,g,d,e,h*,s) = (3,0,1,0,0,4) bleibt. |
| 1344 | `sixteen_profile` | Fallprüfung bei m = 16: Es gilt x = 6, und das Profil ist eines von A16, B16, C16 oder D16. |
| 1370 | `moving_profile_filters` | Die Filter aus Paket 14 im bewegten Rahmen, zusammengefasst |
| 1386 | `exclude_short_scaled_fifteen` | Bei m = 15 gibt es kein normiertes Verfahren mit 5r ≤ 366. |
| 1404 | `yang_plus_one_fifteen_algorithm_length` | Jedes Verfahren für ⟨3,2,15⟩ über K hat 367 ≤ 5r. |
| **1419** | **`lower_bound_yang_plus_one_fifteen`** | **24 · 15 + 7 ≤ 5 · R_K(⟨3,2,15⟩) für jeden Körper K** |
| 1425 | `exclude_D16_moving` | D16 bei r = 78, n = 6, d = g = h* = 0 ist unmöglich (36 ≤ 30). |
| **1438** | **`sixteen_short_profile`** | **m = 16: Gilt 5r ≤ 24 · 16 + 6, so gibt es r′ ≤ r, ein normiertes Verfahren `scaled` über K(z) mit FiberProp und einen bewegten Rahmen M mit r′ = 78 und (v,g,d,e,h*,n,s) = (4,0,1,0,0,7,3).** |

**übernommen (Quelle)** — Wortlaut von `sixteen_short_profile` aus der `#check`-Ausgabe der Probe:

```text
@YangBounds.sixteen_short_profile
  (ZMod
    2) : ∀ [inst : Field (ZMod 2)] {r : ℕ} (alg : YangBounds.BilinearAlgorithm (ZMod 2) 3 2 16 r),
  5 * r ≤ 24 * 16 + 6 →
    ∃ r' scaled M,
      r' ≤ r ∧
        YangBounds.K327.Scaled scaled ∧
          YangBounds.K327.FiberProp scaled ∧
            YangBounds.Slope.Moves scaled M ∧
              YangBounds.K327.Scaled M ∧
                r' = 78 ∧
                  YangBounds.Slope.v M = 4 ∧
                    YangBounds.Slope.g M = 0 ∧
                      YangBounds.Slope.d M = 1 ∧
                        YangBounds.Slope.e M = 0 ∧
                          YangBounds.Slope.hStar M = 0 ∧ YangBounds.Slope.n M = 7 ∧ YangBounds.Slope.s M = 3
```

## Lean-Weg zu den einzelnen Zielen

### Ziel 1: (10)

**hergeleitet (Prosa)** — Der Weg folgt §1.2. Sei q ∈ F¹⁰ mit Σ q_α a^α h = 0. Die drei Gradientenvektoren j_i = (∂_i f)(a)h werden als Kombinationen der sechs quadratischen Vielfachen von h geschrieben. Sie liegen in J (`quad_mul_mem_J`), und es gilt Σ a_i j_i = 3 f(a)h = 0. Also ist j ∈ J³₀. Die Ableitung D aus `exists_parameter_derivation` mit D(a_i) = c_i (`alpha_derivative`) wird auf die punktweise Identität f(a(t)) = 0 angewandt, an den Stellen t mit h_t ≠ 0. Daraus folgt Θ(j) = −Σ D(q_α) a^α h. Das liegt in K′, weil hP₃ ⊆ K′ (`cube_mul_mem_Kprime`). Mit `decomp_gen` (Θ ist injektiv auf J³₀, Z ∩ K′ = 0) folgt j = 0. Die quadratische Unabhängigkeit K35b (`degree_two_independent`) macht danach jeden Koeffizienten der Gradienten null. Damit sind sieben der zehn q_α null. Für die drei reinen Kuben bleiben 3q₀ = 3q₆ = 3q₉ = 0. Ist 3 ≠ 0 in F, so ist das schon q = 0. Ist 3 = 0, so ist die Charakteristik 3, und die Relation wird mit h_t² multipliziert. Sie lautet dann Σ (f_i(t))³ q_i = 0 mit den unabhängigen Spalten f = (h, a₁h, a₂h) aus K35a (`degree_one_independent`). `pow_columns_independent` mit p = 3 gibt q = 0.

**hergeleitet (Prosa)** — Der quartische Teil verläuft genauso. Für h ∈ I liegen die kubischen Vielfachen in J (`cube_mul_mem_J`) und die quartischen in K′ (`quart_mul_mem_Kprime`). Anstelle von K35b tritt die eben gezeigte kubische Unabhängigkeit. Übrig bleiben 4q und 2q für die sechs Monome mit nur geraden Exponenten. Ist 2 = 0, so wird die Relation mit h_t multipliziert. Sie lautet dann Σ (Q_b(a)h)(t)² q_b = 0 mit den sechs quadratischen Vielfachen von h als Spalten, und diese sind nach K35b unabhängig. `pow_columns_independent` mit p = 2 gibt q = 0.

### Ziel 2: (7)

**hergeleitet (Prosa)** — `finrank_HP1_le` arbeitet mit der Summenabbildung σ: H³ → V, (j₀,j₁,j₂) ↦ j₀ + a₁j₁ + a₂j₂. HP₁ liegt im Bild von σ auf H³. Δ(V₀³) liegt in H³ ∩ ker σ. Der Kern von Δ auf V₀³ bettet sich über die dritte Koordinate in I ein. Daraus folgt dim HP₁ ≤ 3n − (3s − w) mit Rang-Nullität und `j30_finrank_cube`, also dim(H³ ∩ ker σ) = dim J³₀. Lean benutzt dabei nur, dass sich der Kern in I einbettet. Die Gleichheit des Kerns mit {(a₂h, −a₁h, h) : h ∈ I} aus der Prosa wird nicht gebraucht. `inner_space_bound` verbindet dies mit dim HP₁ ≥ n + 3 (`degree_two_growth`, Paket 6, braucht n ≥ 2).

### Ziel 3: (11) und (12)

**hergeleitet (Prosa)** — A15 und A16, das heißt (n, s) = (7, 4), gehen wie in §1.3. Nach (7) ist w ≥ 1, und man wählt 0 ≠ h ∈ I. Dann gilt hP₁ ⊆ V₀ (`line_le`), dim hP₁ = 3 (K35a), hP₂ ⊆ H und dim hP₂ = 6 (K35b). Wähle h′ ∈ V₀ \ hP₁. Für dim(h′P₁ ∩ hP₂) ≥ 2 gäbe es zwei unabhängige Elemente w₁, w₂ im Schnitt. Kreuzmultiplikation (`cross_relation`, braucht die kubische Unabhängigkeit) und `koszul_factor` ergeben dann h′ − L(a)h ∈ J mit l₁(a)(h′ − L(a)h) = 0. Nach K35a (`linear_form_zero`) gilt also h′ = L(a)h ∈ hP₁, ein Widerspruch. Damit ist dim H ≥ 3 + 6 − 1 = 8.

**hergeleitet (Prosa)** — B16, das heißt (n, s) = (8, 5), geht wie in §1.4. Nach (7) ist w ≥ 2. Die Räume hP₁ und h′P₁ liegen in V₀, also schneiden sie sich wegen dim V₀ ≤ 5 nichttrivial. Das gibt l(a)h = l′(a)h′. Wäre l′ = c·l, so lieferte K35a angewandt auf h − c·h′ einen Widerspruch zur Unabhängigkeit. Jedes Element von hP₂ ∩ h′P₂ hat nach `koszul_factor` die Form (lL)(a)h. Der Schnitt liegt also im Spann von drei Vektoren. Damit ist dim H ≥ 6 + 6 − 3 = 9.

### Ziel 4: (16) und D16

**hergeleitet (Prosa)** — Lean setzt (13) und (14) in dem Fall um, den D16 braucht. Ist ψ = 0 auf H, sind u₁ = u₂ = 0 auf H und gilt J³₀ ⊆ Δ(H³), dann folgt aus einer Relation Σ Q_b(a)x_b = 0 mit x ∈ H⁶ zunächst Δ(f) = j(x) für ein f ∈ H³. Danach wird die Fortsetzung ψ_J = (g + b₀·)|_Ω angewandt, mit einer linearen Fortsetzung g von π auf ganz V (`exists_piExt`). Das liefert die drei Zeilen von (15) mit rechter Seite null. Die kombinierte c-Injektivität (`c_comb_injective`) gibt dann der Reihe nach f₂ = x₅ = 0, x₃ = 0, x₄ = 0, x₁ = f₀, x₂ = f₁. Aus Δ(f) = j(x) folgen f₀ = f₁ = 0 und x₀ = 0. Also ist die Auswertung injektiv, und es gilt dim HP₂ = 6n.

**hergeleitet (Prosa)** — Für D16 werden die Voraussetzungen so beschafft (`six_n_le_of_null_defects`):

- Eine gute Richtung (`exists_good_direction`) und `bE_add_rE_le` geben b_E = 0 aus d = g = 0. Also ist ψ = 0 auf H.
- `finrank_EE_le_d` gibt EE = 0 aus d = 0. Also sind u₁ = u₂ = 0 auf H = E.
- `J30_le_delta_of_hStar` gibt J³₀ ⊆ Δ(H³) aus h* = 0.

**hergeleitet (Prosa)** — Zusammen mit HP₂ ⊆ S (`HP2_le_S`, Paket 6) und dim S = r − 3m − g (`decomp_finrank_Kprime`) folgt 6n ≤ r − 3m. Bei D16 heißt das 36 ≤ 30.

### Ziel 5

**übernommen (Quelle)** — Die Rangbrücke ist wie in Paket 14 aufgebaut: `tensorRank_attained`, Basiswechsel nach K(z), `removeZeroAlpha`, `Fam.frame_gen` und `exists_moving_frame`. Die Filter DIM1, DIM2, K39b, P11 und `s_bound_three` stammen aus Paket 14 und sind in `moving_profile_filters` gebündelt.

**hergeleitet (Prosa)** — Bei m = 15 lässt die Fallprüfung nur (v, s) = (3, 4) mit r = 73 zu, also n = 7. Das fällt mit `exclude_n7_s4`. Bei m = 16 erzwingt die Fallprüfung x = 6, also r′ = 78. Im Fall x = 1 folgt aus DIM1 und DIM2 d = 0, mit P11 dann s = 0, und DIM2 schließt den Fall aus. A16 fällt mit `exclude_n7_s4`, B16 mit `exclude_n8_s5`, D16 mit `exclude_D16_moving`. Übrig bleibt C16.

## Befunde zur Prosa

**hergeleitet (Prosa)** — (10) trägt in der Form von §1.2. Lean macht drei Dinge genauer:

1. Die Kuben liegen nicht nur in S, sondern in K′. Lean braucht für Θ(j) ∈ K′ genau hP₃ ⊆ K′ bzw. hP₄ ⊆ K′.
2. Die Division jeder Zeile durch h_t ist unnötig. Die Spalten (h, a₁h, a₂h) bzw. die sechs quadratischen Vielfachen von h werden direkt potenziert, nachdem die Relation mit h_t² bzw. h_t multipliziert wurde.
3. In Charakteristik 2 fällt der kubische Fall ohne Frobenius heraus. Jedes kubische Monom hat einen ungeraden Exponenten, und die Gradientenkoeffizienten sind daher 1 oder 3. Frobenius wird nur für Charakteristik 3 (kubisch) und Charakteristik 2 (quartisch) gebraucht.

**hergeleitet (Prosa)** — Die Ausschlüsse (11) und (12) brauchen von (10) nur den kubischen Teil. Die quartische Unabhängigkeit wird für die Ziele 3 bis 5 nicht gebraucht. Sie ist trotzdem umgesetzt, weil der Auftrag sie als Ziel 1 nennt.

**hergeleitet (Prosa)** — Für den Satz „unabhängige lineare Formen sind teilerfremd, also Q_i = l_i L“ braucht Lean mehr als die Prosa angibt. Benutzt werden, dass `MvPolynomial (Fin 3) F` faktoriell ist, dass jede lineare Form ≠ 0 irreduzibel ist, und eine Gradbetrachtung über homogene Komponenten. Der Kofaktor L ist zunächst irgendein Polynom und wird erst über die homogene Komponente vom Grad 1 als lineare Form erkannt. Inhaltlich trägt der Schritt.

**hergeleitet (Prosa)** — §2.2 sagt „Für d = 0 mit FE gilt B = 0 und EE = 0“. Lean braucht für B = b_E = 0 zusätzlich g = 0. Das liefert die Fallprüfung bei D16. Die Faserbedingung FE wird für (17) selbst nicht gebraucht, nur für den Filter P11 in der Fallprüfung. Die obere Schranke ist dim HP₂ ≤ dim S = r − 3m − g, wie in (17). Die Schranke n + 5v aus `quadratic_target_bound` (Paket 4) würde hier nur 36 ≤ 36 geben und reicht nicht.

**hergeleitet (Prosa)** — Die Gleichheit des Koszul-Kerns auf V₀³ mit I (§1.1) und die Gleichung (8) werden nicht gebraucht. Beide sind nicht umgesetzt.

## Abweichungen und vorsichtigere Lesarten

**hergeleitet (Prosa)** — Ziel 4 heißt im Auftrag „Kernabrechnung (16) und Ausschluss D16“. Umgesetzt ist der Ausschluss von D16 und von (16) nur der Spezialfall B = 0, EE = 0, h* = 0, den D16 braucht. Die allgemeine Ungleichung dim K₂(E) ≤ h* + 3B + 3η − s mit dem Faserargument über M und dem Rang 3B ist nicht umgesetzt. Ich lese das vorsichtig als „Ziel 4 nur teilweise erreicht“.

**hergeleitet (Prosa)** — Der Satz zu m = 16 hat die Form „Jedes Verfahren mit 5r ≤ 24 · 16 + 6 führt auf r′ = 78 und das Profil C16 im bewegten Rahmen.“ Der Auftrag stellt die Form frei. Der Satz sagt **nicht**, dass C16 realisierbar ist. Er liefert auch keine untere Schranke für R(⟨3,2,16⟩), die über die von Yang hinausgeht.

**hergeleitet (Prosa)** — Die Profilwerte beziehen sich auf den bewegten Rahmen M über K(z)(z′) mit den Definitionen aus `SlopeDimensions` (n = dim H, s = dim V₀, v = n − s). Sie gelten nicht für das ursprüngliche Verfahren über K.

## Build

**übernommen (Quelle)** — Umgebung:

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`git -C .lake/packages/mathlib rev-parse HEAD`), wie in `lean/lake-manifest.json`
- `lean/lakefile.toml` und `lean/lake-manifest.json` unverändert

**übernommen (Quelle)** — Der Server `release.lean-lang.org` antwortete mit 403. Deshalb wurde das Archiv `lean-4.36.0-linux` von den GitHub-Releases von `leanprover/lean4` geladen und mit Python (`zstandard`) entpackt. Danach wurde es mit `elan toolchain link` eingebunden und für `lean/` als Override gesetzt. Der Override steht in `~/.elan`, nicht im Repo. `lake exe cache get` lief in 1 min 3 s.

**übernommen (Quelle)** — Die Abhängigkeiten und die neuen Dateien wurden wie in den Berichten 13 und 14 nur für die Läufe nach `lean/` kopiert. Danach wurden sie mit `cmp` als bytegleich bestätigt (alle Exitcode 0) und entfernt. Zuletzt gab `git status --porcelain` nur `?? erkundung/steigung-150-31/lean/paket-15/` aus, und `git diff --exit-code HEAD` endete mit Exitcode 0. Kopien (Quelle → Ziel unter `lean/`):

```text
erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean → YangBounds/SlopePolynomial.lean
erkundung/steigung-bauplan/paket-b/SlopeFrame.lean → YangBounds/SlopeFrame.lean
erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean → YangBounds/SlopeErrorSpace.lean
erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean → YangBounds/SlopeMovingRelations1.lean
erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean → YangBounds/SlopeDimensions.lean
erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean → YangBounds/SlopeBrentFixed.lean
erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean → YangBounds/SlopeBrentMoving.lean
erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean → YangBounds/SlopeQuadratic.lean
erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean → YangBounds/SlopeQuadraticBound.lean
erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean → YangBounds/SlopeGrowth.lean
erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean → YangBounds/SlopeGrowthTwo.lean
erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean → YangBounds/SlopeFiberK52.lean
erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean → YangBounds/SlopeHasse.lean
erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean → YangBounds/SlopeOmega.lean
erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean → YangBounds/SlopeRestProfiles.lean
erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean → YangBounds/SlopeTwentyOne.lean
erkundung/steigung-150-31/lean/paket-15/SlopeFifteen.lean → YangBounds/SlopeFifteen.lean
erkundung/steigung-150-31/lean/paket-15/ChallengeYangPlusOneFifteen.lean → MatMulRank/ChallengeYangPlusOneFifteen.lean
erkundung/steigung-150-31/lean/paket-15/SolutionYangPlusOneFifteen.lean → MatMulRank/SolutionYangPlusOneFifteen.lean
```

**übernommen (Quelle)** — Die Befehle liefen in `lean/`. Angegeben sind Exitcode und Laufzeit (real). Vor dem Schlussbau wurden die Bauprodukte von `SlopeFifteen` unter `.lake/build` gelöscht, damit das Modul neu übersetzt wird.

| Befehl | Exitcode | Laufzeit |
| --- | --- | --- |
| `lake exe cache get` | 0 | 1 min 3 s |
| Abhängigkeitsbau bis `YangBounds.SlopeTwentyOne` und `MatMulRank.Solution` (5427 Jobs) | 0 | 2 min 10 s |
| `timeout 1800 lake build YangBounds.SlopeFifteen MatMulRank.SolutionYangPlusOneFifteen` | 0 | 18,6 s |
| `lake env lean YangBounds/SlopeFifteen.lean` | 0 | 15,9 s |
| `lake env lean MatMulRank/ChallengeYangPlusOneFifteen.lean` | 0 | 1,4 s |
| `lake env lean MatMulRank/SolutionYangPlusOneFifteen.lean` | 0 | 2,0 s |
| `lake env lean MatMulRank/Char2Check15.lean` (nur Scratch) | 0 | 3,9 s |

**übernommen (Quelle)** — Auszug aus der Ausgabe des Schlussbaus:

```text
ℹ [5434/5437] Built YangBounds.SlopeFifteen (15s)
ℹ [5436/5437] Built MatMulRank.SolutionYangPlusOneFifteen (1.1s)
info: MatMulRank/SolutionYangPlusOneFifteen.lean:22:0: MatMulRank.rank_three_two_yang_plus_one_fifteen.{u} (K : Type u) [Field K] :
  24 * 15 + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 15
info: MatMulRank/SolutionYangPlusOneFifteen.lean:23:0: 'MatMulRank.rank_three_two_yang_plus_one_fifteen' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5437 jobs).
```

**übernommen (Quelle)** — Die Bau-Ausgabe enthält für die neuen Module keine Warnung. Die Warnungen im Log stammen aus vorhandenen Dateien, zum Beispiel `Basic`, `K327Spaces`, `LemmaP444`, `SatzE444` und `YangN4Haupt`. Die Challenge meldet in Zeile 50 die vorgesehene Warnung `declaration uses 'sorry'`. In `SlopeFifteen.lean` und `SolutionYangPlusOneFifteen.lean` wurde nach `sorry`, `admit`, `native_decide`, `axiom` am Zeilenanfang und `opaque` gesucht (`grep -nE`, Exitcode 1). Es gab keine Treffer.

**übernommen (Quelle)** — Während der Entwicklung lief `lake env lean YangBounds/SlopeFifteen.lean` 22-mal, Schlussläufe nicht mitgezählt. Die Fehler der Zwischenläufe waren Lean-technisch. Beispiele:

- `frobenius F p x` wurde nicht zu `x ^ p` vereinfacht (Lösung: `frobenius_def`).
- `Fin.succ`-Ketten in Summen über `Fin 10` und `Fin 15` wurden nicht normalisiert.
- Die Orientierung von `linearIndependent_fin2` war vertauscht.
- `finrank_range_le_card` liefert `Set.finrank`.
- `Jspace` war mehrdeutig.
- Ein Heartbeat-Timeout trat in der Fallprüfung bei m = 16 auf.
- `HP2_le_S` war doppelt definiert; es existiert bereits in Paket 6.

### Probe über ZMod 2

**übernommen (Quelle)** — `Char2Check15.lean` lag nur im Scratch-Verzeichnis und während des Laufs unter `lean/MatMulRank/`. Danach wurde die Datei entfernt. Inhalt:

- Import von `MatMulRank.SolutionYangPlusOneFifteen` und `Mathlib.Algebra.Field.ZMod`
- Instanz `Fact (Nat.Prime 2)`
- zwei `example`: den Hauptsatz für `ZMod 2` und `YangBounds.sixteen_short_profile` für `ZMod 2`
- `#check` beider Sätze

**übernommen (Quelle)** — Exitcode 0. SHA-256 der Probe: `15cea9b00095d8bbbd729d8108b74c3f2f6a4a8354a6d37d44e7a25140e0cefa`. Die erste Zeile der Ausgabe lautet wie folgt; die zweite `#check`-Ausgabe steht oben unter „Profile und Hauptsätze“:

```text
MatMulRank.rank_three_two_yang_plus_one_fifteen (ZMod 2) : 24 * 15 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 15
```

## Aussagen-Abgleich

**übernommen (Quelle)** — Aus den getrennten Läufen von Challenge und Solution wurde jeweils die `#check`-Ausgabe samt Fortsetzungszeile herausgeschnitten, mit `sed` vom Satznamen bis vor die Axiomzeile. `cmp` ergab Exitcode 0. Der Block von `-- BEGIN SHARED DEFINITIONS` bis einschließlich `-- END SHARED DEFINITIONS` hat 33 Zeilen. Er stimmt in `ChallengeYangPlusOneFifteen.lean` mit `lean/MatMulRank/Challenge.lean` und mit `lean/MatMulRank/Definitions.lean` überein (`cmp`, je Exitcode 0). SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`, wie in Bericht 14. Gemeinsame `#check`-Ausgabe:

```text
MatMulRank.rank_three_two_yang_plus_one_fifteen.{u} (K : Type u) [Field K] :
  24 * 15 + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 15
```

## Axiome

**übernommen (Quelle)** — Ausgabe der Läufe von Solution und Challenge:

```text
'MatMulRank.rank_three_two_yang_plus_one_fifteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_yang_plus_one_fifteen' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

**übernommen (Quelle)** — Die zweite Zeile stammt aus dem Challenge-Lauf. `sorryAx` ist dort vorgesehen.

**übernommen (Quelle)** — Ausgabe von `lake env lean YangBounds/SlopeFifteen.lean`, 22 Zeilen aus den Zeilen 1486 bis 1520 der Datei, ohne Dateipräfix:

```text
'YangBounds.Slope.Brent.pow_columns_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.degree_three_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.degree_four_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.koszul_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_HP1_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.inner_space_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.line_quad_inter_le_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.exclude_n7_s4' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quad_quad_inter_le_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.exclude_n8_s5' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.psiAmb_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quadEval_H_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.J30_le_delta_of_hStar' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.six_n_le_of_null_defects' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.fifteen_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.sixteen_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.moving_profile_filters' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.exclude_short_scaled_fifteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.yang_plus_one_fifteen_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_yang_plus_one_fifteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.exclude_D16_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.sixteen_short_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

**übernommen (Quelle)** — Die Liste umfasst die neuen Dateien, die Vorlagen und den Auftrag. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
aec0cbb76cd941be6190262eb224f8db38e4fadb0b7621e66516247138b64737  erkundung/steigung-150-31/lean/paket-15/ChallengeYangPlusOneFifteen.lean
4f0df89fe52e293b6d47954835be58da75881d2e56a2efae34e18ca34b49421b  erkundung/steigung-150-31/lean/paket-15/SlopeFifteen.lean
e7288f47bea646c9c7c4a48926cf47f8a155c650bdbc269eb24a5cf2cf2ed278  erkundung/steigung-150-31/lean/paket-15/SolutionYangPlusOneFifteen.lean
ef10a08ac1ae5a9f36c4f093bd593a0a26ca2c43396208d4d52b20d82ddff30e  erkundung/char2-allgemein/auftrag-lean-15-16.md
3aa61ef1c32b65ff442bd3d16ef383aa36c43c7d54bc6e2089e90ec38d28fb46  erkundung/char2-allgemein/chatgpt-restprofile-15-16.md
0693b6e3ae705ea74391c5f265d60eb7be7a4ffc07f6f09223a2ee1dbdab4e75  erkundung/char2-allgemein/pruefung-restprofile-15-16.md
e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d  erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean
f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416  erkundung/steigung-bauplan/paket-b/SlopeFrame.lean
f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4  erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean
ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba  erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean
8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8  erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean
d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b  erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean
a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66  erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean
018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001  erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean
58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a  erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean
879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe  erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f  erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
a99df51d1cb15d8514f294f3433046e2062ff2a68843aedfc3c3201e35b65137  erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean
e473a55dfe98876df401e442fac30067ffe99a14e203f731f6589d3b5123c7f5  erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean
d148b252cb29e399145639c19c4cd0d42b3b2c1749f90a2ac7bad24e87d164a8  erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
```

**übernommen (Quelle)** — Die Prüfsummen der Vorlagen, die auch in Bericht 14 stehen, stimmen mit Bericht 14 überein.

## Verbrauch

**übernommen (Quelle)** — Es gab keine Subagenten und keine Fremdmodell-Anfragen. Laut den Zeitstempeln des Sitzungsprotokolls lief die Sitzung ab etwa 00:14 UTC.

- Erster Block, etwa 00:14 bis 00:42 UTC: Toolchain, `lake exe cache get`, Abhängigkeitsbau und die Entwicklungsläufe.
- Zweiter Block, ab 00:42 UTC: Schlussbau, Einzelläufe, Abgleich und Probe.

**übernommen (Quelle)** — Kein Block war länger als 30 Minuten. Der längste einzelne Lauf war der Abhängigkeitsbau mit 2 min 10 s.

## Was offen bleibt

**offen** — Eine Prüfung nach Abschnitt 5 des Protokolls steht aus. Diese Datei setzt keinen Status. Die Befunde zur Prosa sind Lesarten des Lean-Wegs. Ob sie die Prosa ersetzen oder nur abkürzen, entscheidet die Prüfung.

**offen** — Die allgemeine Kernabrechnung (16), also dim K₂(E) ≤ h* + 3B + 3η − s und 6(n − B) ≤ dim HP₂ + h* + 3B + 3η − s, ist nicht in Lean umgesetzt. Umgesetzt ist nur der Fall B = 0, EE = 0, h* = 0. Dazu fehlen:

- der Raum M aller (x, f, g, k) mit Δ(f, g, k) = j(x) und die Faserdimension s
- der Rang höchstens 3B der Abbildung nach ψ³
- die Einbettung des Kerns nach ((EE|Ω) ∩ Z_H)³

**hergeleitet (Prosa)** — Für die Ziele 3 bis 5 wird das nicht gebraucht. Für C16 (§3 und §4 der Prosa) würde es gebraucht.

**offen** — C16 = (4,0,1,0,0,7,3) bei m = 16 ist nicht ausgeschlossen. Eins über Yang für m = 16 ist damit in Lean nicht erreicht. Ebenfalls nicht umgesetzt sind (8), die Diagonalschranke (18) aus §2.3 und alle Schritte aus §3 bis §5 der Prosa.
