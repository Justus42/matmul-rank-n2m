Außerhalb der Stufen, ungeprüft, kein Status.

# Kette zu 63/13: Gegenlesung der Eingänge und Bestandsaufnahme in Lean

**übernommen (Quelle)**: Auftrag `erkundung/char2-allgemein/auftrag-opus-kette-63-13.md` (Blob `892124283e5498a97b70eccf43d757ca95647e25`), gelesen auf `main` bei Commit `aa1718b944d77af6e5b2eb7abbd81fe33c901a63`. Alle Pfade und Satznamen beziehen sich auf diesen Commit. Abkürzungen: GA = `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (Blob `b17c4d41…`), DK = `chatgpt-diagonalkern.md` (Blob `ddfcede5…`), RET = `chatgpt-diagonalkern-2.md` (Blob `b6e601de…`), OG = `opus-gegenlesung-diagonalkern.md`, OR = `opus-gegenlesung-ret.md`, ZV = `chatgpt-zweiv.md` (Blob `5a02c9db…`). Lean-Dateien liegen unter `lean/YangBounds/`, wenn nichts anderes steht.

**übernommen (Quelle)**: Gelesen habe ich `CLAUDE.md`, den Auftrag, OG und OR ganz, RET ganz, DK §1, GA §0 und §1, ZV Anhang A und `erkundung/steigung-150-31/lean/bauplan-k52-m9.md` an der Stelle zu PR 402. Unter `lean/` und `erkundung/steigung-150-31/lean/` habe ich mit grep gesucht und die gefundenen Satzköpfe gelesen. Ich habe keine gesperrte Datei geöffnet, keine Fremdmodelle und keine Subagenten benutzt und nichts eingeblendet bekommen, was offenzulegen wäre. Es gab einen Rechenblock (LP, unter einer Minute). Lean habe ich nicht gebaut. Die Angabe „in Lean auf `main`“ heißt nur: Der Satz steht in dieser Datei unter diesem Namen, und die Datei liegt im Glob `YangBounds.+` des `lakefile.toml`. Ob er geprüft ist, steht nicht hier.

## Bestandstabelle

Zeilen des kurzen Zertifikats Z63 (RET §4: 78x ≥ 18m + 5v + 150e + 60h* + 5a″_S + 5ℓ) mit ihren LP-Namen (Code GA/ZV Anhang A), darunter die Bausteine von RET-v. „alle“ heißt: ohne Annahme an die Charakteristik, „two“ heißt: 2 = 0.

| Zeile | Quelle | in Lean auf `main` (Datei, Satzname) / nur Prosa | Char. |
|---|---|---|---|
| DIM1 x = v+g+2d+2e+h*, DIM2 5s = 3m−8x+10g+15d+15e+5h* | GA §1.1 | `SlopeDimensions.lean`, `slope_dimension_identities` | alle |
| n = s + v | GA §0 (Definition) | `SlopeDimensions.lean`, `def v` | alle |
| Nichtnegativität v, e, h* (Restgewichte), a″_S, ℓ | GA §0, §1.1 | `SlopeDimensions.lean`, `koszul_defects_nonneg`; a″_S und ℓ sind `finrank` | alle |
| ℓ = g + d + q − u (`ell`) | GA §1.3 | `SlopeSixteen.lean`, `ell_eq` (ℓ = dim M_Y). Laut LP entbehrlich, siehe §4 | alle |
| ℓ₀ = g + d_Ω + q − u (`ell0`), q_Y ≤ ℓ₀ (`qY-ell0`), d_Ω ≤ d (`dO-d`) | GA §1.3, DK3 | ℓ₀ und d_Ω gibt es in Lean nicht. Die Summe der drei Zeilen ist q_Y ≤ g + d + q − u, und das folgt aus `SlopeSixteen.lean`, `qY_le_ell` mit `ell_eq` | alle |
| EE ≤ 2R (`EE-2R`) | GA §1.2, T-46 | `SlopeQuadratic.lean`, `rank_EE_le` | alle |
| Q19: B+R ≤ ε+σ, ε ≤ g+2d, ν+σ ≤ g+2d | GA §1.2 | Summe mit gleichen Gewichten: `SlopeKappa.lean`, `bE_add_rE_le_nu` (aus `rank_directional_H_eq`, `finrank_pair_eq'`, `SlopeBrentMoving.lean` `moving_direction_bound`, `SlopeTwentyOne.lean` `nu_add_sigma_le`) | alle |
| q ≤ g + d (`q-g-d`) | GA §1.3 | `SlopePairSpace.lean`, `qOm_le` (über `SlopeOmega.lean`, `omega_projection_bound`) | alle |
| u_S + ν ≤ d + q | GA §1.3 | `SlopePairSpace.lean`, `uS_add_nu_le` | alle |
| D_S ≤ u + d + q | GA §1.3 | `SlopePairSpace.lean`, `dS_le` | alle |
| R ≤ a″_S | GA §1.3 | `SlopePairSpace.lean`, `rE_le_aS` | alle |
| N0: 2s+B+R+2a″_S ≤ 3D_S+u_S+3ν | GA §1.3 | `SlopePairSpace.lean`, `N0_moving` | alle |
| Q12: L ≤ n + 5v | GA §1.4 | `SlopeQuadratic.lean`, `quadratic_target_bound` (T-40) | alle |
| e_Ω ≤ EE (`eO-EE`) | GA §1.4 | e_Ω gibt es in Lean nicht. Die Lean-Fassung von LPQ hat gleich 3·dim EE, und das Zertifikat braucht nur diese (§4) | alle |
| LPQ: 6(n−B) ≤ L + q_Y + 3e_Ω + δ_T | GA §1.4 | Bei 2 ≠ 0: `SlopeQuadraticBound.lean`, `quadratic_dimension_budget` (mit δ_T = 0, EE statt e_Ω). Bei 2 = 0: `SlopeSixteenCharTwoClose.lean`, `six_E_le` und `triangle_witness`, aber mit δ_T = dim D_E. Die für RET nötige Fassung mit δ_T = dim 𝒟 gibt es nur als Prosa (§3.3) | alle / two teilweise |
| **RET-v**: δ_T ≤ N + 4v + q_Y + 4R − 2EE + 2ν | RET §3, OR | nur Prosa | two |
| ↳ K35a über F | RET §1.2, KU §1.2 | `SlopeGrowth.lean`, `degree_one_independent` (h ∈ J) | alle |
| ↳ Kerngestalt (2), y = 0 | DK §2.1, RET §1.3, OG §1 | in Lean nur die Diagonalgestalt: `SlopeSixteenCharTwoClose.lean`, `witness_kernel_diag` (benutzt `offdiag_zero` und K35a) | two |
| ↳ c-Paar-Injektivität modulo K′, c_i²-Injektivität | DK §1, RET §1.1 | `SlopeTwentyOne.lean`, `c_comb_Kprime`, `c_mul_eq_zero`; `SlopeFiberK52.lean`, `c_comb_injective`. Für c_i² genügt ein punktweiser Schritt, siehe auch `SlopeSixteen.lean`, `sq_minors_independent` | alle |
| ↳ (Br), T7, Θ injektiv, Z ∩ K′ = 0 | DK §1 | `FamBrent.lean`, `brent_groups_gen` und `decomp_gen` | alle |
| ↳ T-17′ | KU §2.1, DK §1 | `SlopeHasse.lean`, `moving_second_brent_range'` | alle |
| ↳ G₀, F_Ω (konstanter fehlerfreier Eingaberaum) | DK §3.2, OG §4, RET §2.1 | nur Prosa | two |
| ↳ (4), (5), (6), (7), DK1-Lift (8), H1 | RET §2.1, DK §3.3 | nur Prosa (Werkzeug in Lean: `SlopeHasse.lean`, `exists_hasse_pair`, `second_hasse_relation`) | two |
| ↳ KJ, (9), (10), (11) | RET §2.2 | nur Prosa | KJ alle, (9) two |
| ↳ (12), H2 | RET §2.3 | nur Prosa | two |
| ↳ (15) bis (19), RET0 | RET §3.1, §3.2 | nur Prosa | two |
| ↳ (20) Übergang 𝒟 → 𝒟₀ | DK2, OG §6, RET §3.3 | nur Prosa | alle |
| ↳ (21), (22) Fehlerkosten | RET §3.3 | nur Prosa. Sie brauchen eine Richtung mit λ₁λ₂ ≠ 0, siehe §1 | alle |
| ↳ gute Richtung | GA §0 | `SlopeQuadratic.lean`, `GoodDirection`, `exists_good_direction` (ohne t ≠ 0) | alle |
| DK3: dim O_Y = ℓ₀ | DK §4.1 | nur Prosa. RET-v benutzt DK3 nicht | alle |
| Schluss auf R_K(⟨3,2,m⟩) | Muster für 1647/340 | `SlopePairSpace.lean`, `slope_1647_340_algorithm_length` (über `Fam.frame_gen`, `exists_moving_frame`) | alle |

**Urteil**: Alle GA-Zeilen, die das Zertifikat braucht, stehen schon in Lean auf `main`, über jedem Körper. Es fehlen nur RET-v und die Fassung von LPQ, in der δ_T die Dimension des genauen Diagonalkerns 𝒟 ist. Bei 2 ≠ 0 lässt sich 63/13 deshalb schon heute aus Lean-Sätzen zusammensetzen. Bei 2 = 0 muss die Rückkehrkette aus RET §2 und §3 neu formalisiert werden. Das ist eine Arbeit von Stufengröße, und ihr schwerster Teil ist der konstante Eingaberaum mit dem Hasse-Lift. Dazu kommen zwei kleine Anpassungen: eine gute Richtung mit t ≠ 0 und `triangle_witness` mit Bild in 𝒟.

## 1. Kontrollpunkt 1: Lesart von R

**übernommen (Quelle)**: GA §0 (Zeile 25 der Datei): „$R$ den maximalen gerichteten Rang auf $E$ … Die Richtung wird, wie in den Quellen, gut und für alle verwendeten Ränge gemeinsam gewählt.“ DK §1 (Zeile 55): „Für die Richtung λ gilt $R=\max\operatorname{rk}(u_\lambda|_E)$ … Damit $\operatorname{rk}(u_i|_E)\le R$.“ RET §1.1 (Zeile 62): „$R$ ist der maximale Richtungsrang auf E im guten generischen Rahmen“. RET §3.3 (Zeile 387) wählt für (21) „nichtnullige Koeffizienten λ₁, λ₂ einer Richtung, deren Rang auf E höchstens R ist“. In der Prosa ist R also das Maximum über alle Richtungen.

**übernommen (Quelle)**: In Lean ist R kein Maximum. Es ist `rE M l` für eine feste Richtung l, und `rE` ist definiert in `SlopeQuadratic.lean` Zeile 49 als `finrank K (LinearMap.range (uOnHE M l))`. Die Richtung erfüllt `GoodDirection` (`SlopeQuadratic.lean` Zeile 580):

```lean
def GoodDirection (l : Fin 2 → K) : Prop :=
  (∀ t ∈ Om M, cLam M l t ≠ 0) ∧
  (∀ i : Fin 2, rE M (direction i) ≤ rE M l) ∧
  ∀ i : Fin 2, finrank K (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i)))) ≤
    finrank K (LinearMap.range ((onSet (Yset M)).comp (uOnH M l)))
```

Verlangt wird nur, dass R die beiden Koordinatenrichtungen beschränkt, nicht jede Richtung. `exists_good_direction` (Zeile 867) liefert l = ![1, t] mit einem t aus einem unendlichen Konstantenkörper, mehr nicht. Die Endsätze (`weighted_N2`, `N0_moving`, `slope_1647_340_moving` in `SlopePairSpace.lean`) benutzen genau dieses l mit `l 0 = 1`. Dieselbe Definition steht in `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean` Zeile 580. EE ist in Lean wie in RET das volle Bild u₁(E) + u₂(E) (`SlopeQuadratic.lean` Zeile 51), ν ist `nu M l`.

**hergeleitet (Prosa)**: Was (21) wirklich braucht, ist eine Richtung λ mit λ₁λ₂ ≠ 0 und rk(u_λ|_E) ≤ R, und dabei muss R zugleich die Zahl sein, die in Q19, N0, R ≤ a″_S und EE ≤ 2R steht. Ein Maximum braucht es nicht. Mit der Lean-Lesart gilt: Ist t ≠ 0, so ist λ = l = (1, t) selbst eine solche Richtung, mit Gleichheit rk(u_l|_E) = R. Dann tragen (21) und (22) wie in OR Kontrollpunkt 7. Ist t = 0, also l = (1, 0), so sichert `GoodDirection` keine Richtung mit beiden Koeffizienten ungleich null und Rang ≤ R, und (21) ist dann aus den Lean-Voraussetzungen nicht herleitbar. Der Beweis von `exists_good_direction` schließt über `choose_pencils` ohnehin eine endliche Ausnahmemenge aus. Eine Fassung mit zusätzlich t ≠ 0 ist deshalb klein. Alle anderen Zeilen gelten für jedes l mit `GoodDirection` und `l 0 = 1`, nehmen also auch dieses t.

**hergeleitet (Prosa)**: Die übrigen Konventionen aus RET stimmen mit Lean überein. r_i ≤ R ist `GoodDirection`.2.1. r_i − r_i^Ω ≤ ν folgt aus `GoodDirection`.2.2, weil der Y-Rang von `uOnH M l` höchstens `nu M l` ist (siehe `N0_moving`, Beweisanfang `hYl`). Dabei ist r_i^Ω der Rang des Ω-Teils von u_i auf E.

**Urteil**: In der Prosa ist R das Maximum, und so wird es in RET (21) benutzt. In Lean ist R der Rang einer festen guten Richtung (1, t), die nur die Koordinatenrichtungen dominiert. Die Lücke schließt sich, wenn die gute Richtung t ≠ 0 hat.

## 2. Kontrollpunkt 2: K35a über F

**übernommen (Quelle)**: `erkundung/steigung-150-31/lean/bauplan-k52-m9.md` Zeile 33 nennt im „Bestand aus PR 402“ `alpha_derivative`, `degree_one_independent`, `degree_one_growth` und `positive_s_defect`. Auf `main` steht der Satz in `lean/YangBounds/SlopeGrowth.lean` (Blob `507e64f3…`), Zeile 51 bis 52:

```lean
/-- K35a. A nonzero vector in J has three independent degree-one multiples. -/
theorem degree_one_independent (hm : Moves alg M) {h : V}
    (hJ : h ∈ J M) (h0 : h ≠ 0) :
    LinearIndependent F ![h, aVec M 1 * h, aVec M 2 * h]
```

Dabei ist `F = RatFunc k` für einen beliebigen Körper `k` (`variable {k : Type u} [Field k]`), ohne Annahme an die Charakteristik. Die Datei ist zeichengleich mit `erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean` und kam mit Commit `8ce6c87` (S13-R1-A, Portierung der Kette 402/83) auf `main`. Am Ende steht `#print axioms degree_one_independent`. Status und Prüfvermerk habe ich nicht eingesehen, weil `pruefvermerke/` für diesen Auftrag gesperrt ist.

**hergeleitet (Prosa)**: Reichweite. Der Lean-Satz verlangt nur h ∈ J und ist damit stärker als die Fassung „0 ≠ h ∈ H“ in DK §1 und RET §1.2. Er gilt über dem bewegten Rahmenkörper F im Rahmen `Moves alg M`, und das ist der Rahmen von DK und RET. Auch der Beweis stimmt mit RET §1.2 überein: Er leitet nach dem Parameter z ab (`exists_parameter_derivation`, `alpha_derivative`: a_i′ = c_i) und schließt dann mit Θ und Z ∩ K′ = 0 (`decomp_gen`). Die Fassung über Erweiterungen F′/F (das Trägerargument aus OG §0) steht nicht in Lean.

**hergeleitet (Prosa)**: Wo die Kette K35a braucht: In RET §1.3 folgt y = 0 für ein F-rationales y ∈ E, dafür reicht die Lean-Fassung. Die Fassung über Erweiterungen braucht nur DK §3.1 und RET §1.3 letzter Absatz (Rang drei auf ker w, mit Quadratwurzeln). RET0 benutzt nach RET §3.2 diese Aussage nicht, und RET-v auch nicht. Für die Kette zu 63/13 genügt also K35a über F, und das steht in Lean. Zudem leistet in Lean `witness_kernel_diag` (`SlopeSixteenCharTwoClose.lean` Zeile 356) bei 2 = 0 schon den Schritt zur Diagonalgestalt (x₀₁ = x₀₂ = x₁₂ = 0), und der Kommentar dort in Zeile 235 nennt K35a für y = 0. Das ist die korrigierte Fassung von DK §2.1.

**Urteil**: K35a über F steht in Lean auf `main` und deckt die Stellen DK §2.1 und RET §1.2/§1.3, die die Kette braucht. Die Fassung über Erweiterungen fehlt in Lean, wird für RET-v aber nicht gebraucht.

## 3. Kontrollpunkt 3: Rahmenlemmata

### 3.1 Br und T7

**übernommen (Quelle)**: In der Prosa stehen (Br) und (T7) in DK §1 (Zeilen 32 bis 38) und RET §1.1 (Zeilen 44 bis 52), dort mit dem Verweis auf BL §2.2 und GK §2.

**übernommen (Quelle)**: In Lean stehen sie in `FamBrent.lean`, `brent_groups_gen` (Zeile 51, „F-05“), für einen skalierten Rahmen (`Scaled alg`) über jedem Körper. Der Satz liefert a_i q_k ∈ K′, b_i p_k ∈ K′, a_i p_k − b_i q_k ∈ K′ (das sind die Null- und Gleichheitsrelationen von (Br)), die lineare Unabhängigkeit der b_i q_k modulo K′ und K′ ⊔ span{b_i q_k} = ⊤. Die letzten beiden zusammen ergeben T7 als direkte Summe. Ebenda steht `decomp_gen` (Zeile 124, „F-06“): Θ(j) = c₁j₁ + c₂j₂ auf J³₀, Θ ist auf J³₀ injektiv, und Θ(J³₀) ist disjunkt zu K′. In der Kette werden sie benutzt über `c_comb_Kprime` (`SlopeTwentyOne.lean` Zeile 150) und `c_comb_injective` (`SlopeFiberK52.lean` Zeile 300, T-80).

**hergeleitet (Prosa)**: Die Hilfsaussagen κ(j) ∈ K′, b₀π(J) ⊂ K′ und c_i j − a_iκ(j) ∈ K′ aus DK §1 und RET §2.2 sind lineare Folgen dieser Lean-Sätze. Unter eigenem Namen habe ich sie auf `main` nicht gesucht. KJ aus RET §2.2 ist daraus in wenigen Zeilen zu gewinnen.

### 3.2 T-17′

**übernommen (Quelle)**: In der Prosa steht T-17′ in KU §2.1, zitiert in DK §1 (Zeile 55) und RET §1.1. In Lean steht es in `SlopeHasse.lean`, `moving_second_brent_range'` (Zeile 376):

```lean
theorem moving_second_brent_range' (hm : Moves alg M) (hs : Scaled M) :
    (LinearMap.ker (brentU M)).map (brentQ M) ≤ subP1 M (J M) ⊓ R328.Usp M
```

Das gilt ohne Annahme an die Charakteristik. Die ältere Fassung `moving_second_brent_range` (`SlopeBrentMoving.lean` Zeile 318, T-17) trägt laut ihrer Herleitung einen Faktor 2. Für 2 = 0 ist deshalb T-17′ die einschlägige Fassung.

### 3.3 DK3

**übernommen (Quelle)**: In der Prosa steht DK3 in DK §4.1 (Zeile 179): dim O_Y = g + d_Ω + q − u = ℓ₀. In Lean steht DK3 nicht. Es gibt keine Größe d_Ω und keinen Raum O_Y (grep nach `O_Y`, `dOm`, `DK3` ohne Treffer). Nahe kommt `SlopeSixteen.lean`, `ell_eq` (Zeile 833): ℓ = dim M_Y = g + d + q − u. Das ist ein anderer Raum mit d statt d_Ω.

**hergeleitet (Prosa)**: RET-v braucht DK3 nicht. DK3 geht nur in DK4 ein, und DK4 nur in H3 und SQ, die beide nicht in RET0 stecken. Im Zertifikat steht zwar q_Y ≤ ℓ₀, aber nur zusammen mit ℓ₀ = g + d_Ω + q − u und d_Ω ≤ d, und das ist als Summe dasselbe wie q_Y ≤ g + d + q − u (§4). Diese Summe steht in Lean als `qY_le_ell` (`SlopeSixteen.lean` Zeile 1836) zusammen mit `ell_eq`.

### 3.4 Die Fassung von LPQ, die RET braucht

**übernommen (Quelle)**: Bei 2 = 0 gibt Lean `triangle_witness` (`SlopeSixteenCharTwoClose.lean` Zeile 380): dim K₂(E) ≤ q_Y + 3·dim EE + dim D_E. Dazu kommt `six_E_le` (Zeile 691): 6·dim E ≤ dim HP₂ + dim K₂(E). D_E ist nach Zeile 66 der Kern von (e₀, e₁, e₂) ↦ e₀ + a₁²e₁ + a₂²e₂ auf E³, ohne Fehlerbedingungen.

**hergeleitet (Prosa)**: RET-v beschränkt δ_T = dim 𝒟 aus RET (2). 𝒟 ist ein Unterraum von D_E, der zusätzlich u₁(f₁)|_Ω = u₂(f₂)|_Ω = 0 und u_B(f₀, a₁f₁, a₂f₂) = 0 verlangt. Mit δ_T = dim D_E kann man RET-v also nicht einsetzen. Der Lean-Beweis hat die fehlenden Bedingungen aber schon in seinem Kern P4: Die Zeilenfehler `rowErr` sind die vollen Fehler `uOnH`. Bei Diagonalgestalt lauten sie (0, u₁(x₁₁), u₂(x₂₂)), also gilt u₁(f₁) = u₂(f₂) = 0 sogar voll. Der Y-Teil von u_B ist durch `fY` abgezogen. Der Ω-Teil verschwindet wegen der Dreieckskopplung (`SlopeSixteen.lean`, `triangle_coupling`) mit j_∇ = 0 (`theta_grad_ker`). Die Abbildung `diagPart` bildet P4 also in 𝒟′ := {f ∈ D_E : u₁(f₁) = u₂(f₂) = 0, u_B(j(f)) = 0} ⊂ 𝒟 ab. Eine Fassung von `triangle_witness` mit dim 𝒟′ statt dim D_E ist deshalb ein kleiner Umbau. Den Ω-Schritt habe ich nur in Prosa nachvollzogen, nicht in Lean.

**hergeleitet (Prosa)**: Anmerkung: Arbeitet man in RET mit 𝒟′ statt 𝒟, so kostet der Übergang (20) auf den Komponenten 1 und 2 nur a_* − r_i statt a_* − r_i^Ω. Mit (21) folgt dann 2a_* − r₁ − r₂ ≤ 2R + r₁ + r₂ − 2EE ≤ 4R − 2EE, also RET-v ohne den Summanden 2ν. Für das Zertifikat ist das nicht nötig. Es würde aber in Lean die ν-Buchhaltung in (20) und (22) sparen.

## 4. Kontrollpunkt 4: LP-Lauf mit genau den Zertifikatszeilen

**hergeleitet (Prosa)**: Den LP-Code habe ich unverändert aus ZV Anhang A genommen (Funktionen `row`, `model`, `solve`). Ich habe ihn mit `awk` aus der Datei geschnitten. Modell und `solve` sind zeichengleich mit RET Anhang A (per `diff` geprüft). Der eigene Treiber (Anhang A) ersetzt `model` durch eine Fassung, die nur die genannten Zeilen behält, und fügt RET-v hinzu. Die Variablen bleiben nichtnegativ (`bounds=(0,None)`), wie in GA §0. Behalten werden die Gleichungen DIM1, DIM2, n=s+v, ell0 und ell sowie die Ungleichungen EE-2R, B+R-eps-sig, eps-g-2d, nu+sig-g-2d, dO-d, q-g-d, us+nu-d-q, DS-u-d-q, R-aS, N0, qY-ell0, L-n-5v, eO-EE, LPQ und RET-v. Das sind genau die Zeilen mit Gewicht ungleich null im Dual aus RET §5.

**hergeleitet (Prosa)**: Ergebnis des Laufs (Rohausgabe in Anhang B):

| Modell | x/m | r/m |
|---|---:|---:|
| GA `all`, ohne Zusatz (Kontrolle) | 27/122 | 591/122 |
| GA `all` + RET-v (Kontrolle gegen RET §5) | 3/13 | 63/13 |
| **nur die Zertifikatszeilen + RET-v** | **3/13** | **63/13** |

Genau diese Zeilen geben also 63/13. Das Dual des eingeschränkten Modells hat den Nenner 416 und ist ein anderes, gleichwertiges Zertifikat. Das Dual mit Nenner 78 aus RET §5 erscheint unverändert im zweiten Kontrolllauf.

**hergeleitet (Prosa)**: Weglassprobe, jede Zeile einzeln. Ohne die Gleichung ℓ bleibt der Wert 3/13. ℓ ist also entbehrlich, und mit ihm der Restterm 5ℓ in Z63. Jede andere Zeile wird gebraucht: Ohne sie fällt der Wert unter 3/13 (zwischen 0 und 33/163, Anhang B).

**hergeleitet (Prosa)**: Zwei Umformungen ergeben die Lean-Fassungen der Zeilen. (i) Die Zeilen qY-ell0, ell0 und dO-d stehen im RET-Dual mit gleichem Gewicht 10. Ihre Summe ist (q_Y − ℓ₀) + (ℓ₀ − g − d_Ω − q + u) + (d_Ω − d) = q_Y − (g + d + q − u), also die Zeile q_Y ≤ ℓ aus `qY_le_ell` und `ell_eq`. (ii) e_Ω kommt nur in LPQ und eO-EE vor, beide mit Gewicht 5 und 15. Ersetzt man 3e_Ω durch 3EE, wird das Gewicht von eO-EE zu 0, und die Lean-Fassung `… + 3·dim EE + δ_T` genügt. Beides sind exakte Zeilenrechnungen. Ich habe sie nicht als eigenen LP-Lauf wiederholt.

**hergeleitet (Prosa)**: Daraus folgt für 2 ≠ 0: Mit δ_T = 0 gilt RET-v trivial, denn N ≥ 0 und 4R − 2EE ≥ 0 nach `rank_EE_le`. LPQ ist dort `quadratic_dimension_budget`. Damit steht jede Zeile des Zertifikats bei 2 ≠ 0 in Lean, und 13r ≥ 63m folgt durch eine lineare Kombination wie in `weighted_N2`. Ein solcher Zusammenbau steht auf `main` nicht.

## 5. Urteil: Was für eine Stufe 15 neu entstehen müsste

**hergeleitet (Prosa)**: Neu zu formalisieren sind nur Zeilen für 2 = 0, dazu ein gemeinsamer Zusammenbau. Ich ordne sie nach geschätztem Aufwand. Die Schätzung beruht auf dem Umfang der Prosa und dem Vergleich mit den Lean-Dateien auf `main` (zum Beispiel `SlopeHasse.lean` mit 530 Zeilen, `SlopeSixteenCharTwoClose.lean` mit 1231 Zeilen). Lean gebaut habe ich nicht.

| Baustein | Prosa | Aufwand |
|---|---|---|
| Gute Richtung mit t ≠ 0 (Variante von `exists_good_direction`) | §1 | klein |
| `triangle_witness` mit Bild in 𝒟 bzw. 𝒟′ statt D_E (LPQ für 2 = 0) | §3.4 | klein |
| KJ, c_i²-Injektivität, (12) mit H2, Rangrechnung (20) | RET §1.1, §2.2, §2.3, §3.3 | klein bis mittel |
| Fehlerkosten (21), (22) mit dem gemeinsamen Raum A₁₂ | RET §3.3 | mittel |
| (9) ∇h = q_zη′ + κ(h), dazu (10) und (11) mit der nur additiven Verbindung ∇ und der F-linearen Quotientenabbildung | RET §2.2 | mittel |
| Rückkehr (15) bis (19) und RET0: F_i, M_i, M_i⁰ mit q_Y-Abzug, Kürzung von r_w | RET §3.1, §3.2 | mittel |
| Konstanter Eingaberaum G₀ mit F_Ω, (10) bis (12) aus DK §3.2, vollständige Beschreibung (4), (5) von 𝒟₀, erste und zweite Hasse-Ableitung (6), (7), Lift (8) und Stabilität H1 | DK §3.2, §3.3, RET §2.1 | groß |
| Zusammenbau: Zertifikat Z63 für 2 = 0 und 2 ≠ 0 (lineare Kombination wie `weighted_N2`), Fallunterscheidung nach der Charakteristik, Schluss auf R_K nach dem Muster von `slope_1647_340_algorithm_length` | RET §4, §4 oben | klein |

**hergeleitet (Prosa)**: Der große Posten ist der konstante Eingaberaum. Man muss stellenweise einen konstanten Nenner wählen (SC, A₀ oder B₀ je Stelle), den Lösungsraum eines Systems mit Koeffizienten im Konstantenkörper als Skalenerweiterung eines konstanten Raums darstellen und dessen Stabilität unter Hasse-Ableitungen zeigen. `SlopeHasse.lean` hat das Hasse-Paar und die Syzygienkoordinaten (`exists_hasse_pair`, `syzygy_coordinates`, `second_hasse_relation`), aber keine Aussage über konstante Teilräume. Insgesamt schätze ich den Bestand neuer Lean-Zeilen auf ungefähr 2500 bis 4000, verteilt auf vier bis sechs Lean-Aufträge. Zum Vergleich: Die drei Dateien zu C16 auf `main` (`SlopeSixteen.lean`, `SlopeSixteenCharTwo.lean`, `SlopeSixteenCharTwoClose.lean`) haben zusammen rund 7200 Zeilen. Die Schätzung ist grob. Der größte Unsicherheitsfaktor ist, wie gut sich F_Ω mit der Mathlib-Darstellung von `RatFunc` und den Hasse-Ableitungen verträgt.

**offen**: Nicht geprüft habe ich die GA-Zeilen selbst (ich habe nur ihre Lean-Fundstellen gesucht), ob die gefundenen Lean-Sätze ohne `sorry` bauen, die Ω-Hälfte von u_B im Kern P4 (§3.4) in Lean, und ob `S8.f0N` genau das H aus RET ist (der Name `a_mul_H_mem_J` und die Notation in `bauplan-k52-m9.md` sprechen dafür). RET §2.4, SQ, §5 und §6 gehören nicht zur Kette und sind hier nicht gegengelesen. Die Rückkehrkette selbst ist nach OR gegengelesen, aber nicht nach Abschnitt 5 des Protokolls geprüft.

## Anhang A. Code

**hergeleitet (Prosa)**: Ausschnitt des LP-Codes aus ZV Anhang A, dann Aufruf mit `python3 -I -B`. Python 3.13.18, SciPy 1.18.1, SymPy 1.14.0. Arbeitsverzeichnis ist die Wurzel des Repos, und die Hilfsdateien liegen außerhalb des Repos in `$S`.

```sh
awk '/^## Anhang A/{f=1} f&&/^```python/{g=1;next} g&&/^```/{exit} g' \
    erkundung/char2-allgemein/chatgpt-zweiv.md > $S/zweiv_lp.py
python3 -I -B $S/kette63.py $S/zweiv_lp.py
```

`$S/zweiv_lp.py` hat SHA-256 `660a2bc67e13a7473e83cd57bf945d109f8ceb14fc2e021b78bab29901f3f2eb` und ist wörtlich der Python-Block aus ZV Anhang A. `$S/kette63.py` (SHA-256 `8730819faf10954f1d53d53176a8e3c1e572b6d53baf9359c378c01aeceba948`):

```python
import importlib.util, sys
from sympy import Rational as Q
spec = importlib.util.spec_from_file_location('zweiv_lp', sys.argv[1])
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
full_model = M.model
RETv = ('RET-v', dict(dT=1, n=-1, B=1, v=-4, qY=-1, R=-4, EE=2, nu=-2))
EQS = ['DIM1', 'DIM2', 'n=s+v', 'ell0', 'ell']
LES = ['EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'dO-d', 'q-g-d',
       'us+nu-d-q', 'DS-u-d-q', 'R-aS', 'N0', 'qY-ell0', 'L-n-5v', 'eO-EE', 'LPQ', 'RET-v']
def restricted(eqs, les):
    def model(char, extra=()):
        E, A = full_model(char, extra)
        E2 = [e for e in E if e[0] in eqs]; A2 = [a for a in A if a[0] in les]
        assert {e[0] for e in E2} == set(eqs) and {a[0] for a in A2} == set(les)
        return E2, A2
    return model
# 1) full GA model without RET (sanity) and with RET-v
M.model = full_model
print('== GA all, no extra'); v0, _ = M.solve('all')
print('== GA all + RET-v');   v1, _ = M.solve('all', [RETv])
# 2) only the certificate rows
M.model = restricted(EQS, LES)
print('== certificate rows only'); v2, z = M.solve('all', [RETv])
assert v0 == Q(27, 122) and v1 == Q(3, 13) and v2 == Q(3, 13)
# 3) drop one row at a time
print('== drop one row')
for name in EQS + LES:
    eqs = [e for e in EQS if e != name]; les = [a for a in LES if a != name]
    M.model = restricted(eqs, les)
    ex = [RETv] if name != 'RET-v' else []
    try:
        val, _ = M.solve('all', ex, verbose=False); print(name, 'objective=', val)
    except Exception as err:
        print(name, 'LP:', type(err).__name__, err)
```

**hergeleitet (Prosa)**: Ein erster Aufruf brach ab, bevor er rechnete: Ich hatte versehentlich die Markdown-Datei statt `zweiv_lp.py` übergeben, und `spec_from_file_location` gab `None` zurück. Der Lauf unten ist der einzige, der gerechnet hat. Die Rechnung ist exakt rational: `solve` rekonstruiert Primal- und Duallösung mit SymPy und prüft beide mit `assert`.

## Anhang B. Rohausgabe

```text
== GA all, no extra
all [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}
== GA all + RET-v
all ['RET-v'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v']
dual denominator 78 eq {'DIM1': 30, 'DIM2': 6, 'n=s+v': 20, 'ell0': -10, 'ell': -5} subtract {'EE-2R': 5, 'B+R-eps-sig': 20, 'eps-g-2d': 20, 'nu+sig-g-2d': 20, 'dO-d': 10, 'q-g-d': 35, 'us+nu-d-q': 5, 'DS-u-d-q': 15, 'R-aS': 5, 'N0': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'RET-v': 5} nonneg {'v': 5, 'e': 150, 'h': 60, 'aS': 5, 'ell': 5}
== certificate rows only
all ['RET-v'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26'}
tight ['EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'dO-d', 'q-g-d', 'us+nu-d-q', 'DS-u-d-q', 'R-aS', 'N0', 'qY-ell0', 'L-n-5v', 'eO-EE', 'LPQ', 'RET-v']
dual denominator 416 eq {'DIM1': 160, 'DIM2': 32, 'n=s+v': 120, 'ell0': -60} subtract {'EE-2R': 35, 'B+R-eps-sig': 130, 'eps-g-2d': 130, 'nu+sig-g-2d': 130, 'dO-d': 60, 'q-g-d': 140, 'us+nu-d-q': 20, 'DS-u-d-q': 60, 'R-aS': 40, 'N0': 20, 'qY-ell0': 60, 'L-n-5v': 30, 'eO-EE': 95, 'LPQ': 30, 'RET-v': 30} nonneg {'v': 10, 'g': 20, 'e': 800, 'h': 320, 'nu': 30, 'eO': 5}
== drop one row
DIM1 objective= 0
DIM2 objective= 0
n=s+v objective= 3/28
ell0 objective= 3/28
ell objective= 3/13
EE-2R objective= 33/163
B+R-eps-sig objective= 7/47
eps-g-2d objective= 7/47
nu+sig-g-2d objective= 7/47
dO-d objective= 3/28
q-g-d objective= 0
us+nu-d-q objective= 1/6
DS-u-d-q objective= 1/6
R-aS objective= 9/44
N0 objective= 1/6
qY-ell0 objective= 3/28
L-n-5v objective= 3/28
eO-EE objective= 3/28
LPQ objective= 3/28
RET-v objective= 3/28
```
