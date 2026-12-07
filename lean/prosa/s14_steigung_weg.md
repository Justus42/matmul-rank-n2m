# Beweisweg zu 1647·m ≤ 340·R_K(⟨3,2,m⟩)

Diese Datei setzt `lean/prosa/s13_steigung_weg.md` fort. Sie enthält den Weg von dort bis zum zweiten Endsatz der Stufe 14: den kleineren Paarraum 𝒟_S, den linearen Schnitt (N1), das Zertifikat und die Rangbrücke. Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage. Sie setzt keinen Status. Maßgeblich ist der Lean-Text. Wo die Prosa der Quelle von einer Lean-Aussage abweicht, steht das in Abschnitt 5.

Die Lean-Namen beziehen sich auf die Zieldateien unter `lean/` nach der Portierungstabelle in `PROTOKOLL.md`, Abschnitt 3, Stufe 14. Die neue Datei ist `lean/YangBounds/SlopePairSpace.lean`, gelesen in ihrer Quelle `erkundung/steigung-150-31/lean/paket-18/SlopePairSpace.lean` auf `main` bei `331e17b`; ihre SHA-256-Summe `e5c637f5…48c4` stimmt mit der im Start-Eintrag der Stufe 14 überein. Die Dateien der Kette aus Stufe 13 sind auf `stufe14` bei `ad49144` gelesen. Die Zuordnung der Schritte zu Deklarationen ist aus dem Lean-Text gelesen und nicht von Lean erzeugt. Die von Lean erzeugte Liste der Abhängigkeiten gehört zum Schlusslauf (`lean/prosa/s14_abhaengigkeiten.md`).

Abkürzungen für Dateien: `YB/` steht für `lean/YangBounds/`, `MR/` für `lean/MatMulRank/`. Ohne Dateiangabe liegt eine Deklaration in `YB/SlopePairSpace.lean`, im Namensraum `YangBounds.Slope.Brent`.

---

## 0. Der Endsatz

```lean
theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, Aussage in `MR/ChallengeBundle.lean`, Lösung in `MR/SolutionBundle.lean`.

**Wortlaut.** Für jeden Körper K und jedes m ∈ ℕ gilt 1647·m ≤ 340·R_K(⟨3,2,m⟩). Die Aussage hat keine Voraussetzung an die Charakteristik. Aus dem Lean-Text gelesen: In `YB/SlopePairSpace.lean` kommt keine Annahme an die Charakteristik vor, und die dort benutzten Sätze der Kette aus Stufe 13 (Abschnitt 2) haben keine solche Voraussetzung.

**Aufbau des Wegs.** Die Schritte 1 bis 12 stehen in `lean/prosa/s13_steigung_weg.md`. Diese Datei zählt weiter.

| Schritt | Inhalt | Lean |
|---|---|---|
| 13 | Algebraische Identitäten im festen Rahmen, gemischte Syzygie | `YB/SlopePairSpace.lean` |
| 14 | Der Paarraum 𝒟_S und seine Zahlen | `YB/SlopePairSpace.lean` |
| 15 | Eingänge im bewegten Rahmen | `YB/SlopePairSpace.lean` |
| 16 | Hebung auf W und das c₂-Bild | `YB/SlopePairSpace.lean` |
| 17 | Die Abrechnung (N0) | `YB/SlopePairSpace.lean` |
| 18 | Der Schnitt (N1) und die Kappen | `YB/SlopePairSpace.lean`, `YB/SlopeOmega.lean` |
| 19 | Das Zertifikat (N2) | `YB/SlopePairSpace.lean` |
| 20 | 1647·m ≤ 340·r im bewegten Rahmen | `YB/SlopePairSpace.lean` |
| 21 | Länge jedes Verfahrens und Rangbrücke | `YB/SlopePairSpace.lean`, `MR/SolutionBundle.lean` |

---

## 1. Bezeichnungen

Es gelten alle Bezeichnungen aus Abschnitt 1 von `lean/prosa/s13_steigung_weg.md`. Insbesondere ist G(u, w) = b₀u − w (`Gmap`, `YB/R328Defs.lean`), D = {(u, w) ∈ K′ × K′ : G(u, w)|_Y = 0} (`Dsp`), U = K′ ∩ K^Ω (`Usp`), S = J + a₁J + a₂J (`subP1 M (Jspace M)`), H = J ∩ a₁⁻¹J ∩ a₂⁻¹J (`S8.f0N`), W := V₀ (`V0`), P die Projektion nach K^r/K″ (`P`). Die Quelle schreibt δ für G; diese Datei auch.

Neu in dieser Datei:

| Zeichen | Bedeutung | Lean |
|---|---|---|
| u_λ, w_λ auf H | u_λ und w_λ aus Schritt 3b, eingeschränkt auf H ⊆ H_λ | `uOnH` (`YB/SlopeQuadratic.lean`), `wOnH` |
| π₁(h), π₂(h) | π(a₁h), π(a₂h) für h ∈ H | `piA1`, `piA2` |
| j_mix(h) | die gemischte Syzygie (0, a₂h, −a₁h) ∈ J³₀ | `mixSyz` |
| m(h), w(h) | u_B(j_mix(h)), w_B(j_mix(h)) | `brentU M (mixSyz M h)`, `brentQ M (mixSyz M h)` |
| 𝒟_S | D ∩ (S × K^r), also die Paare (f, w) ∈ D mit f ∈ S | `DS` |
| D_S | dim 𝒟_S | `dS` |
| 𝓜 | δ(𝒟_S) | `Mcal` |
| a″_S | dim {f ∈ S : b₀f ∈ K′} | `aS` |
| U_S | S ∩ U | `USp` |
| u_S, u | dim U_S, dim U | `uS`, `uU` |
| q | dim P(K^Ω) | `qOm` |
| X_λ | 𝓜 + a_λ𝓜 + c_λU_S | `Xcal` |
| W′ | {h ∈ W : u_λ(h)\|_Y = 0}, als Unterraum von H | lokal `W'` im Beweis von `N0_moving` |

Das Zeichen u steht in dieser Datei für die Zahl dim U, u_λ und u_B für Fehlerabbildungen. Der Buchstabe m steht für die Formatzahl, m(h) für den Fehler der gemischten Syzygie. Die zweite Richtung ist stets die Koordinatenrichtung e₂ = (0, 1) (`direction 1`); u₂, w₂, c₂ sind u_{e₂}, w_{e₂}, c_{e₂}.

---

## 2. Vorausgesetzte Schritte aus `lean/prosa/s13_steigung_weg.md`

Benutzt werden die Tatsachen G1 bis G19 aus Abschnitt 2 dort und folgende Schritte der Kette aus Stufe 13. Ihre Beweise stehen dort und in den genannten Lean-Dateien.

| Nr. | Aussage | Schritt dort | Lean |
|---|---|---|---|
| V1 | Bewegter Rahmen: zu alg über k mit (SC) gibt es M über k(z) mit (SC) und `Moves alg M` | 1b | `exists_moving_frame` (`YB/SlopeFrame.lean`) |
| V2 | (u_B(j), w_B(j)) ∈ D für j ∈ J³₀ | 3a | `brent_pair_mem` (`YB/SlopeBrentFixed.lean`) |
| V3 | F_λ(h) = −(u_B, w_B)(j(h)) mit j(h) = (−a_λh, λ₀h, λ₁h); F_λ(h) ∈ D; δ(F_λ(h)) = c_λ(π(h) + b₀h) | 3b | `directional_factor`, `directional_d2`, `directionalF_restrict` (`YB/SlopeBrentFixed.lean`) |
| V4 | u_λ(h) ∈ K′ für h ∈ H; a_λh ∈ H für h ∈ W | 3c | `uOnH_mem_Kprime` (`YB/SlopeTwentyOne.lean`), `lVec_mul_mem_f0N` (`YB/SlopeOmega.lean`) |
| V5 | Identität (14): ψ(a_λh) = a_λψ(h) + u_λ(h)\|_Ω − c_λh für h ∈ W | 3d | `psi_liftH_eq` (`YB/SlopeTwentyOne.lean`) |
| V6 | c₁h₁ + c₂h₂ = 0 mit h₁, h₂ ∈ H gibt h₁ = h₂ = 0 | 3f | `c_comb_injective` (`YB/SlopeFiberK52.lean`) |
| V7 | s ≤ t + B; B + R(λ) = rk F_λ\|_H, wenn c_λ auf Ω nirgends verschwindet | 3g | `finrank_V0_le_T_add_bE` (`YB/SlopeRestProfiles.lean`), `rank_directional_H_eq` (`YB/SlopeQuadratic.lean`) |
| V8 | Im bewegten Rahmen: u_B(J³₀) ⊆ S | 4a | `moving_brent_range` (`YB/SlopeBrentMoving.lean`) |
| V9 | S ⊆ K′ und ρ + dim S = 3m | 5a | `syzygy_dimension` (`YB/SlopeErrorSpace.lean`) |
| V10 | DIM1: x = v + g + 2d + 2e + h*; DIM2: 5s = 3m − 8x + 10g + 15d + 15e + 5h* | 5b | `slope_dimension_identities` (`YB/SlopeDimensions.lean`) |
| V11 | v, g, d, e, h* ≥ 0 | 5c | `koszul_defects_nonneg` (`YB/SlopeDimensions.lean`) |
| V12 | dim(S ∩ L₀) = d | 6a | `finrank_S_inf_L0` (`YB/SlopeBrentFixed.lean`) |
| V13 | dim P(c_λK^r) ≤ g + d; P(K^Ω) ⊆ P(c_λK^r), wenn c_λ auf Ω nirgends verschwindet | 6c, 6e | `projected_c_top_bound`, `omega_le_c_image` (`YB/SlopeOmega.lean`) |
| V14 | Gute Richtung (i) bis (iii); über einem unendlichen Körper gibt es eine gute Richtung (1, t) | 7a, 7b | `GoodDirection`, `exists_good_direction` (`YB/SlopeQuadratic.lean`) |
| V15 | dim EE ≤ 2R(λ) für gutes λ | 7c | `rank_EE_le` (`YB/SlopeQuadratic.lean`) |
| V16 | Q19: B + R(λ) ≤ 2g + 4d − ν(λ), wenn c_λ auf Ω nirgends verschwindet | 8 | `bE_add_rE_le_nu` (`YB/SlopeKappa.lean`) |
| V17 | κ + 2t ≤ B + dim EE | 9 | `kappa_add_two_T_le` (`YB/SlopeKappa.lean`) |
| V18 | R43: s ≤ t + 3κ + 4ν(λ) für gutes λ | 10 | `s_le_R43` (`YB/SlopeKappa.lean`) |

Weiter benutzt: c_i verschwindet außerhalb Ω (`cVec_zero_off_Om`, `YB/SlopeRestProfiles.lean`); ein Vektor mit w|_Y = 0 liegt in K^Ω und ist gleich w|_Ω (`onSet_Om_of_Y_zero`, `YB/SlopeTwentyOne.lean`); c_λ·(w|_Ω) = c_λw (`cLam_mul_onSet_Om`, `YB/SlopeTwentyOne.lean`); Einschränkung vertauscht mit Multiplikation (`onSet_mul_left'`, `YB/SlopeTwentyOne.lean`); dim X ≤ dim(X ∩ ker f) + rk f (`finrank_le_inf_ker_add`, `YB/SlopeKappa.lean`); dim V0H = s (`finrank_V0H`, `YB/SlopeRestProfiles.lean`); Rang-Nullität in der Form dim X = dim f(X) + dim(X ∩ ker f) (`YangN3Teil3.finrank_map_add_finrank_inf_ker`, `YB/YangN3Teil3.lean`) und die Grassmann-Formel aus Mathlib (`Submodule.finrank_sup_add_finrank_inf_eq`).

---

## 3. Die Schritte

### Schritt 13: Algebraische Identitäten im festen Rahmen

In Schritt 13 und 14 ist M ein beliebiges Verfahren über einem Körper; wo (SC) gebraucht wird, steht es dabei.

**13a. Wortlaut.** Für h ∈ H gilt h ∈ J, a₁h ∈ J, a₂h ∈ J. Für λ ∈ K² und h ∈ H gilt

  u_λ(h) = λ₀π₁(h) + λ₁π₂(h) − a_λπ(h) + c_λh,
  w_λ(h) = b₀(λ₀π₁(h) + λ₁π₂(h)) − (a_λb₀ + c_λ)π(h).

**Beweis.** Die erste Aussage ist die Definition von H. Die π-Abbildung ist linear auf J, also π(a_λh) = λ₀π(a₁h) + λ₁π(a₂h) (`piNl_eq`). Einsetzen in die Definitionen von u_λ, w_λ aus Schritt 3b. □

**Lean.** `mem_H_parts`, `piA1`, `piA2`, `piNl_eq`, `uOnH_eq`, `wOnH_eq`, `wOnH`.

**13b. Wortlaut (gemischte Syzygie, Quelle (10)).** Für h ∈ H liegt j_mix(h) = (0, a₂h, −a₁h) in J³₀. Unter (SC) gilt

  m(h) = a₁π₂(h) − a₂π₁(h) − (b₁a₂h − b₂a₁h),  w(h) = b₁π₂(h) − b₂π₁(h),

und für λ mit λ₀ = 1

  m(h) = a_λu₂(h) − a₂u_λ(h).

**Beweis.** Die Komponenten liegen in J nach 13a, und syz(j_mix(h)) = 0 + a₁a₂h − a₂a₁h = 0. Die π-Werte der Komponenten sind 0, π₂(h), −π₁(h). Einsetzen in u_B(j) = Σ a_iπ(j_i) − Θ(j) mit a₀ = 1 (G1) und in w_B(j) = Σ b_iπ(j_i) gibt die ersten beiden Formeln. Für die dritte setzt man 13a mit λ = (1, λ₁) und mit e₂ ein und rechnet in den Koordinaten nach: Die π-Glieder geben a₁π₂ − a₂π₁, die π(h)-Glieder heben sich weg, die h-Glieder geben a_λc₂h − a₂c_λh = a₁c₂h − a₂c₁h = −(b₁a₂ − b₂a₁)h mit c_i = b_i − a_ib₀. □

**Lean.** `mixSyz`, `piSyzygy_mix`, `brentU_mix`, `brentQ_mix`, `brentU_mix_eq`.

**13c. Wortlaut (gemischte Identität, Quelle (11) und (14)).** Unter (SC) gilt für λ mit λ₀ = 1 und jedes h ∈ H

  c₂u_λ(h) = c_λu₂(h) + δ(m(h), w(h)) − b₀m(h) − a₂w_λ(h) + a_λw₂(h).

**Beweis.** Wegen δ(m, w) − b₀m = −w ist die rechte Seite c_λu₂ − w − a₂w_λ + a_λw₂. Man setzt 13a und 13b ein und vergleicht die Koeffizienten der vier Vektoren π₁(h), π₂(h), π(h), h. Bei π₁(h): rechts b₂ − a₂b₀ = c₂, links c₂. Bei π₂(h): rechts c_λ − b₁ − λ₁a₂b₀ + a_λb₀ = λ₁c₂, links λ₁c₂. Bei π(h): rechts −a₂c_λ + a₂(a_λb₀ + c_λ) − a_λ(a₂b₀ + c₂) = −a_λc₂, links −a_λc₂. Bei h: beide Seiten c₂c_λ. Es wird nicht geteilt, und es wird nicht auf Ω eingeschränkt. □

**Lean.** `mixed_identity`.

### Schritt 14: Der Paarraum 𝒟_S und seine Zahlen

**14a. Wortlaut (Quelle (7), erster Teil).** Unter (SC) ist der Kern von δ auf 𝒟_S gleich {(f, b₀f) : f ∈ S, b₀f ∈ K′}. Er hat die Dimension a″_S, und dim 𝓜 + a″_S = D_S.

**Beweis.** Ist (f, w) ∈ 𝒟_S mit b₀f − w = 0, so ist w = b₀f ∈ K′ und f ∈ S. Umgekehrt liegt (f, b₀f) mit f ∈ S, b₀f ∈ K′ in D, denn f ∈ K′ (S ⊆ K′, V9), b₀f ∈ K′ und G(f, b₀f) = 0; also in 𝒟_S und im Kern. Die Abbildung f ↦ (f, b₀f) ist injektiv, also hat der Kern die Dimension a″_S. Rang-Nullität für δ auf 𝒟_S. □

**Lean.** `mem_DS`, `mem_Dsp'`, `DS_inf_ker_eq`, `finrank_DS_inf_ker`, `finrank_Mcal_add_aS`.

**14b. Wortlaut.** Unter (SC) gilt für λ ∈ K² und h ∈ H: δ(u_λ(h), w_λ(h)) = c_λψ(h). Liegt u_λ(h) in S, so liegt (u_λ(h), w_λ(h)) in 𝒟_S.

**Beweis.** Nach V3 ist δ(F_λ(h)) = c_λ(π(h) + b₀h) und F_λ(h) ∈ D. Weil c_λ außerhalb Ω verschwindet, ist c_λ(π(h) + b₀h) = c_λ·(π(h) + b₀h)|_Ω = c_λψ(h). Die zweite Aussage ist die Definition von 𝒟_S. □

**Lean.** `Gmap_pair`, `pair_mem_DS`.

**14c. Wortlaut (Kappe).** Unter (SC) gilt D_S ≤ u + d + q.

**Beweis.** Betrachte φ = P∘δ auf 𝒟_S. Für (f, w) ∈ 𝒟_S verschwindet δ(f, w) auf Y, liegt also in K^Ω; daher liegt φ(𝒟_S) in P(K^Ω), Dimension ≤ q. Für (f, w) im Kern von φ ist b₀f − w ∈ K″ und w ∈ K′ ⊆ K″ (G4), also b₀f ∈ K″; mit f ∈ S ⊆ K′ liegt f in S ∩ L₀, Dimension d (V12). Die Paare im Kern von φ mit f = 0 haben w ∈ K′ und w|_Y = 0, also w ∈ U. Zweimal Rang-Nullität: D_S ≤ q + d + u. □

**Lean.** `dS_le`; dabei `onSet_Om_of_Y_zero`, `finrank_S_inf_L0`, `decomp_Kprime_le_Kpp`.

**14d. Wortlaut.** Unter (SC) gilt u ≤ u_S + g.

**Beweis.** S + U ⊆ K′ (V9). Grassmann: dim S + u − u_S = dim(S + U) ≤ k′. Also u − u_S ≤ k′ − dim S = g. □

**Lean.** `uU_le`.

Hilfssätze in diesem Abschnitt: Ein Vektor aus K^Ω verschwindet auf Y (`onSet_Y_eq_zero_of_KOn`), und K^Ω ist unter Multiplikation abgeschlossen (`mul_mem_KOn`).

### Schritt 15: Eingänge im bewegten Rahmen

Ab hier ist k ein Körper, alg ein Verfahren über k, F = k(z), und M ein Verfahren über F mit (SC) und `Moves alg M`.

**15a. Wortlaut (Eingang (i) der Quelle).** Für jede Richtung λ ∈ F² und h ∈ H_λ liegt u_λ(h) in S. Insbesondere liegt u_λ(h) für h ∈ H in S, und gilt zusätzlich u_λ(h)|_Y = 0, so liegt u_λ(h) in U_S.

**Beweis.** Nach V3 ist u_λ(h) = −u_B(j(h)), und u_B(j(h)) liegt nach V8 in S. Für die zweite Aussage: u_λ(h) ∈ K′ (V4) und u_λ(h) ∈ K^Ω, weil es auf Y verschwindet. □

**Lean.** `directionalU_mem_S`, `uOnH_mem_S`, `uOnH_mem_USp`.

**15b. Wortlaut (Quelle (7)).** Für jede Richtung λ ∈ F² und h ∈ H liegt c_λψ(h) in 𝓜.

**Beweis.** 14b und 15a: c_λψ(h) = δ(u_λ(h), w_λ(h)) mit (u_λ(h), w_λ(h)) ∈ 𝒟_S. □

**Lean.** `cLam_psi_mem`.

**15c. Wortlaut (Quelle (7)).** Für jede Richtung λ ∈ F² gilt R(λ) ≤ a″_S.

**Beweis.** Für e ∈ E ist ψ(e) = 0, also (u_λ(e), w_λ(e)) ∈ 𝒟_S mit δ = c_λψ(e) = 0 (14b, 15a). Daher liegt u_λ(E) in der ersten Projektion des Kerns von δ auf 𝒟_S, und diese hat Dimension ≤ a″_S (14a). □

**Lean.** `rE_le_aS`.

**15d. Wortlaut (Kappe).** Für jede Richtung λ ∈ F² gilt u + u_S + ν(λ) ≤ D_S.

**Beweis.** Rang-Nullität der ersten Projektion (f, w) ↦ f auf 𝒟_S: Ihr Kern enthält 0 × U, denn (0, w) mit w ∈ U liegt in D (w ∈ K′, w|_Y = 0). Auf dem Bild der ersten Projektion Rang-Nullität der Einschränkung f ↦ f|_Y: Der Kern enthält U_S, denn (f, 0) mit f ∈ U_S liegt in 𝒟_S (b₀f verschwindet auf Y). Das Bild enthält den Unterraum u_λ(H_λ)|_Y, denn F_λ(h) ∈ 𝒟_S (V3, 15a). Dieser Unterraum hat die Dimension ν(λ), also hat das Bild die Dimension mindestens ν(λ). Zusammen D_S ≥ u + u_S + ν(λ). □

**Lean.** `le_dS`.

### Schritt 16: Hebung auf W und das c₂-Bild

**16a. Wortlaut (Quelle (17)).** Für Richtungen λ, μ ∈ F² und h ∈ W mit u_λ(h)|_Y = 0 gilt

  c_μc_λh − c_μu_λ(h) ∈ 𝓜 + a_λ𝓜.

**Beweis.** Nach V5 ist ψ(a_λh) = a_λψ(h) + u_λ(h)|_Ω − c_λh, und u_λ(h)|_Ω = u_λ(h), weil u_λ(h) auf Y verschwindet. Also c_λh − u_λ(h) = a_λψ(h) − ψ(a_λh). Mal c_μ: c_μc_λh − c_μu_λ(h) = a_λ·(c_μψ(h)) − c_μψ(a_λh). Beide c_μψ-Terme liegen in 𝓜 nach 15b, denn h und a_λh liegen in H (V4). □

**Lean.** `lift_mem`. Der Lean-Text nennt die zweite Richtung `ν`; sie ist nicht die Zahl ν(λ).

**16b. Wortlaut (Quelle (15)).** Sei λ ∈ F² mit λ₀ = 1, und sei h ∈ H mit w_λ(h) = 0, u_λ(h)|_Y = 0 und u₂(h)|_Y = 0. Dann liegt c₂u_λ(h) in X_λ = 𝓜 + a_λ𝓜 + c_λU_S.

**Beweis.** Nach 13c mit w_λ(h) = 0 ist c₂u_λ(h) = c_λu₂(h) + δ(m, w) − b₀m + a_λw₂(h) mit (m, w) = (m(h), w(h)). Die vier Terme:
1. u₂(h) liegt in U_S (15a), also c_λu₂(h) ∈ c_λU_S.
2. (m, w) liegt in D (V2), und m in S (V8). Also (m, w) ∈ 𝒟_S und δ(m, w) ∈ 𝓜.
3. (m, 0) liegt in 𝒟_S: m ∈ K′ nach V2, m ∈ S, und b₀m|_Y = 0, weil m = a_λu₂(h) − a₂u_λ(h) (13b) auf Y verschwindet. Also b₀m = δ(m, 0) ∈ 𝓜.
4. (u₂(h), w₂(h)) liegt in 𝒟_S (14b, 15a). Aus u₂(h)|_Y = 0 und (b₀u₂(h) − w₂(h))|_Y = 0 folgt w₂(h)|_Y = 0, also (0, w₂(h)) ∈ 𝒟_S und w₂(h) = −δ(0, w₂(h)) ∈ 𝓜. Daher a_λw₂(h) ∈ a_λ𝓜. □

**Lean.** `Xcal`, `c2_mem_Xcal`.

### Schritt 17: Die Abrechnung (N0)

**Wortlaut (Quelle (N0) und (19)).** Ist λ ∈ F² gut mit λ₀ = 1, so gilt

  2s + B + R(λ) + 2a″_S ≤ 3D_S + u_S + 3ν(λ).

**Beweis.** Schreibe ν = ν(λ), R = R(λ), und F_H : H → V × V, h ↦ (u_λ(h), w_λ(h)).

1. *Y-Ränge auf H.* Der Rang von h ↦ u_λ(h)|_Y auf H ist ≤ ν, denn H ⊆ H_λ. Nach Bedingung (iii) der guten Richtung (V14) ist der Rang von h ↦ u₂(h)|_Y auf H höchstens derselbe, also ≤ ν.
2. *Schnitt mit U_S × 0 (Quelle (12), (13)).* Das Bild F_H(H) hat Dimension B + R (V7, denn c_λ verschwindet auf Ω nirgends) und liegt in 𝒟_S (14b, 15a). Auch U_S × 0 liegt in 𝒟_S und hat Dimension u_S. Grassmann in 𝒟_S: dim(F_H(H) ∩ (U_S × 0)) ≥ B + R + u_S − D_S. Ein Element von F_H(H) ∩ (U_S × 0) ist (u_λ(h), 0) mit w_λ(h) = 0 und u_λ(h) ∈ U_S, also u_λ(h)|_Y = 0. Mit A₁ := ker w_λ ∩ ker(h ↦ u_λ(h)|_Y) ⊆ H gilt daher dim u_λ(A₁) ≥ B + R + u_S − D_S.
3. *Zweiter Y-Fehler (Quelle (13)).* Mit A₂ := A₁ ∩ ker(h ↦ u₂(h)|_Y) gilt dim u_λ(A₂) ≥ dim u_λ(A₁) − ν nach 1, Rang-Nullität für u_λ auf A₁ und A₂ und ker u_λ ∩ A₂ ⊆ ker u_λ ∩ A₁. Also dim u_λ(A₂) ≥ B + R + u_S − D_S − ν.
4. *c₂-Bild (Quelle (16)).* Nach 15a und 16b liegt u_λ(A₂) in U_S und im Kern von f ↦ [c₂f] ∈ K^r/X_λ. Rang-Nullität auf U_S: Das Bild von U_S in K^r/X_λ unter dieser Abbildung hat Dimension ≤ u_S − dim u_λ(A₂) ≤ D_S − B − R + ν. Damit dim(X_λ + c₂U_S) ≤ dim X_λ + D_S − B − R + ν. Ferner dim X_λ ≤ 2·dim 𝓜 + u_S = 2(D_S − a″_S) + u_S (14a).
5. *Hebung auf W′ (Quelle (17), (18)).* Sei W′ = {h ∈ W : u_λ(h)|_Y = 0}. Rang-Nullität mit 1: s ≤ dim W′ + ν. Die Abbildung T : W′ × W′ → K^r, (h, k) ↦ c_λ·(c_λh + c₂k), ist injektiv: Aus T(h, k) = 0 folgt c_λh + c₂k = 0 auf Ω, weil c_λ dort nirgends verschwindet, und außerhalb Ω, weil c_λ und c₂ dort verschwinden. Wegen λ₀ = 1 ist c_λh + c₂k = c₁h + c₂(λ₁h + k), und h, λ₁h + k ∈ H. V6 gibt h = 0 und dann k = 0. Also dim T(W′ × W′) = 2·dim W′. Für (h, k) ∈ W′ × W′ ist

   T(h, k) = (c_λc_λh − c_λu_λ(h)) + c_λu_λ(h) + (c₂c_λk − c₂u_λ(k)) + c₂u_λ(k).

   Der erste und dritte Term liegen in 𝓜 + a_λ𝓜 (16a mit μ = λ und μ = e₂), der zweite in c_λU_S, der vierte in c₂U_S (15a). Also T(W′ × W′) ⊆ X_λ + c₂U_S.
6. *Zählen.* 2s ≤ 2·dim W′ + 2ν ≤ dim(X_λ + c₂U_S) + 2ν ≤ 2(D_S − a″_S) + u_S + D_S − B − R + 3ν. Umstellen gibt die Behauptung. □

Es wird nicht durch ein Körperelement geteilt.

**Lean.** `N0_moving`; dabei `rank_directional_H_eq`, `finrank_le_inf_ker_add`, `finrank_V0H`, `c_comb_injective`, `cVec_zero_off_Om`, `cLam_direction`.

### Schritt 18: Der Schnitt (N1) und die Kappen

Sei wieder M im bewegten Rahmen mit (SC).

**18a. Wortlaut (Quelle (N1), mit d statt d_Ω).** Ist λ ∈ F² gut mit λ₀ = 1, so gilt

  2s + B + 3R(λ) ≤ 3g + 4u_S + 3d + 3q + 3ν(λ).

**Beweis.** (N0) aus Schritt 17 und 2R ≤ 2a″_S (15c) geben 2s + B + 3R ≤ 3D_S + u_S + 3ν. Nach 14c und 14d ist D_S ≤ u + d + q ≤ u_S + g + d + q. Einsetzen. □

**Lean.** `N1_moving`.

**18b. Wortlaut (Kappen).** Für jede Richtung λ ∈ F²:

  u + ν(λ) ≤ g + d + q,  u_S + ν(λ) ≤ d + q,  u_S ≤ u,  q ≤ g + d.

**Beweis.** Aus 15d und 14c: u + u_S + ν ≤ D_S ≤ u + d + q, also u_S + ν ≤ d + q. Mit 14d folgt u + ν ≤ u_S + g + ν ≤ g + d + q. u_S ≤ u, weil U_S ⊆ U. Für q ≤ g + d: F ist unendlich (G14), es gibt also eine gute Richtung μ (V14); c_μ verschwindet auf Ω nirgends, also P(K^Ω) ⊆ P(c_μK^r), und dim P(c_μK^r) ≤ g + d (V13). □

**Lean.** `uU_add_nu_le`, `uS_add_nu_le`, `uS_le_uU`, `qOm_le`; die letzte Zeile über `omega_projection_bound` und `omega_projection_bound_of_dir` (`YB/SlopeOmega.lean`).

### Schritt 19: Das Zertifikat (N2)

**Wortlaut (Quelle (N2) und (23)).** Ist λ ∈ F² gut mit λ₀ = 1, so gilt mit R = R(λ)

  15m + 28v + 131e + 53h* + 13R ≤ 68x.

**Beweis.** Benutzt werden genau die folgenden Zeilen, jede in der Form „linke Seite ≤ 0“, mit den angegebenen nichtnegativen Gewichten:

| Zeile | Herkunft | Gewicht |
|---|---|---:|
| s − t − B | V7 | 30 |
| dim EE − 2R | V15 | 18 |
| s − t − 3κ − 4ν | V18 | 6 |
| κ + 2t − B − dim EE | V17 | 18 |
| B + R − 2g − 4d + ν | V16 | 41 |
| q − g − d | 18b | 49 |
| u + ν − g − d − q | 18b | 4 |
| u_S − u | 18b | 4 |
| u_S + ν − d − q | 18b | 24 |
| 2s + B + 3R − 3g − 4u_S − 3d − 3q − 3ν | 18a | 7 |

dazu die Gleichungen DIM1 in der Form x − v − g − 2d − 2e − h* = 0 mit Gewicht 56 und DIM2 in der Form 5s − 3m + 8x − 10g − 15d − 15e − 5h* = 0 mit Gewicht 10 (V10). Dann gilt identisch in allen Größen

  136x − (30m + 56v + 262e + 106h* + 26R) = 24ν − Σ (Gewicht · Zeile) + 56·DIM1 + 10·DIM2,

wobei DIM1 und DIM2 hier für die linken Seiten der beiden Gleichungen stehen, also null sind. Die rechte Seite ist ≥ 0, denn ν ≥ 0 und jede Zeile ist ≤ 0. Also 136x ≥ 30m + 56v + 262e + 106h* + 26R. Halbieren der ganzzahligen Ungleichung gibt die Behauptung; geteilt wird eine ganze Zahl, kein Körperelement. Auf v, g, d, e, h* wird kein Vorzeichen gebraucht. □

Die Gewichte und die Identität sind für diese Datei in exakter rationaler Arithmetik nachgerechnet; sie sind von Hand nachprüfbar.

**Lean.** `weighted_N2`. Lean gibt keine Gewichte an; `omega` findet die Kombination aus denselben Zeilen (`N1_moving`, `uU_add_nu_le`, `uS_add_nu_le`, `uS_le_uU`, `qOm_le`, `s_le_R43`, `kappa_add_two_T_le`, `finrank_V0_le_T_add_bE`, `rank_EE_le`, `bE_add_rE_le_nu`, `slope_dimension_identities`).

### Schritt 20: 1647·m ≤ 340·r im bewegten Rahmen

**Wortlaut.** Unter `Moves alg M` und (SC) für M gilt 1647·m ≤ 340·r (in ℤ).

**Beweis.** F = k(z) ist unendlich (G14). Nach V14 mit dem Körper F selbst gibt es ein gutes λ = (1, t), t ∈ F; es ist λ₀ = 1. Schritt 19 und V11 (v, e, h* ≥ 0) und R ≥ 0 geben 15m ≤ 68x = 68(5r − 24m), also 15m + 1632m ≤ 340r. □

**Lean.** `slope_1647_340_moving`.

### Schritt 21: Länge jedes Verfahrens und Rangbrücke

**21a. Wortlaut.** Jedes Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K erfüllt 1647·m ≤ 340·r.

**Beweis.** Wie Schritt 12a der Kette aus Stufe 13: Hebe alg nach K(w) (G13), streiche die Summanden mit α_t = 0 (G15) und erhalte Länge r′ ≤ r, wende G16 an (K(w) ist unendlich, G14) und erhalte ein Verfahren der Länge r′ mit (SC). V1 gibt M über K(w)(z) mit (SC) und `Moves`. Schritt 20 gibt 1647m ≤ 340r′ ≤ 340r. □

**Lean.** `YangBounds.slope_1647_340_algorithm_length`, `YB/SlopePairSpace.lean`.

**21b. Wortlaut.** 1647·m ≤ 340·R_K(⟨3,2,m⟩) mit dem Rangbegriff des Hauptbaums.

**Beweis.** G17 gibt ein Verfahren der Länge R_K(⟨3,2,m⟩); 21a. □

**Lean.** `YangBounds.lower_bound_slope_1647_340`, `YB/SlopePairSpace.lean`.

**21c. Endsatz.** Nach G18 stimmen die Rangbegriffe der Aussagen-Datei und des Hauptbaums überein; 21b. □

**Lean.** `MatMulRank.rank_three_two_slope_1647_340`, `MR/SolutionBundle.lean` (über `MatMulRank.tensorRank_eq_yangBounds`, `MR/Solution.lean`); Aussage in `MR/ChallengeBundle.lean`.

---

## 4. Deklarationen von `YB/SlopePairSpace.lean` und ihr Anteil am Weg

Aus dem Lean-Text gelesen, nicht von Lean erzeugt.

| Auf dem Weg benutzt | Nicht auf dem Weg |
|---|---|
| `wOnH`, `mem_H_parts`, `piA1`, `piA2`, `piNl_eq`, `uOnH_eq`, `wOnH_eq`, `mixSyz`, `piSyzygy_mix`, `brentU_mix`, `brentQ_mix`, `brentU_mix_eq`, `mixed_identity`, `DS`, `dS`, `Mcal`, `aS`, `USp`, `uS`, `uU`, `qOm`, `Xcal`, `mem_DS`, `mem_Dsp'`, `onSet_Y_eq_zero_of_KOn`, `mul_mem_KOn`, `DS_inf_ker_eq`, `finrank_DS_inf_ker`, `finrank_Mcal_add_aS`, `Gmap_pair`, `pair_mem_DS`, `dS_le`, `uU_le`, `directionalU_mem_S`, `uOnH_mem_S`, `uOnH_mem_USp`, `cLam_psi_mem`, `rE_le_aS`, `le_dS`, `lift_mem`, `c2_mem_Xcal`, `N0_moving`, `N1_moving`, `uU_add_nu_le`, `uS_add_nu_le`, `uS_le_uU`, `qOm_le`, `weighted_N2`, `slope_1647_340_moving`, `YangBounds.slope_1647_340_algorithm_length`, `YangBounds.lower_bound_slope_1647_340` | `directionalOnH_apply` (wird in der Datei nicht benutzt) |

Die Datei endet mit `#print axioms` für vierzehn ihrer Sätze. Sie enthält kein `sorry`, kein `axiom` und kein `native_decide`; das ist hier nur aus dem Text gelesen, maßgeblich ist der Axiom-Bericht des Baus.

Aus den Kettendateien der Stufe 13 kommen auf diesem Weg zu den in `lean/prosa/s13_steigung_weg.md`, Abschnitt 4, als benutzt genannten Deklarationen hinzu: `omega_projection_bound` und `omega_projection_bound_of_dir` (`YB/SlopeOmega.lean`), `cLam_mul_onSet_Om` und `onSet_mul_left'` (`YB/SlopeTwentyOne.lean`), `uOnH_formula'`, `cVec_zero_off_Om`, `finrank_V0H`, `liftH` und `psi_liftH` (`YB/SlopeRestProfiles.lean`), `directionalOnH` (`YB/SlopeQuadratic.lean`). Einige davon liegen schon auf dem Weg zu 402/83.

---

## 5. Abweichungen zwischen Prosa und Lean

Maßgeblich ist Lean. Die Abweichungen ändern die Lean-Aussagen nicht. Punkt 1 bis 4 stehen gleichlautend im Abschnitt „Abweichungen“ von `paket-18/bericht-18.md`; die übrigen sind für diese Datei aus dem Vergleich von Quelle und Lean-Text gelesen.

1. **d statt d_Ω.** Die Quelle schreibt (N1) und die Zeile u + ν ≤ g + d_Ω + q mit d_Ω, definiert in §1 (1) über dim(C ∩ F^Ω), und die Zeile ν ≤ ℓ₀. Lean definiert weder d_Ω noch ℓ₀. (N1) (`N1_moving`) und die Zeile u + ν ≤ g + d + q (`uU_add_nu_le`) stehen mit d. Wegen d_Ω ≤ d (Quelle) sind beide schwächer als die Prosa. Im Zertifikat (23) fällt dadurch die Zeile d_Ω − d ≤ 0 (Gewicht 25) weg.
2. **Kappe (8).** Die Quelle gibt in (8) die Gleichung D_S = u_S + u + dim(S_Y ∩ M_{Y,0}) und die Kappe D_S ≤ g + u_S + d_Ω + q. Lean hat nur die Ungleichungen D_S ≤ u + d + q (`dS_le`) und u ≤ u_S + g (`uU_le`), zusammen D_S ≤ g + u_S + d + q. Die Zeile ν ≤ ℓ₀ ist ersetzt durch u + u_S + ν ≤ D_S (`le_dS`). Die Zeile u_S ≤ d + q der Quelle steht in Lean in der stärkeren Form u_S + ν ≤ d + q (`uS_add_nu_le`).
3. **Hebekosten (13).** Die Quelle definiert V₁, V₂ ⊆ U_S und wählt eine lineare Hebung f ↦ h_f. Lean wählt keine Hebung und definiert weder V₁, V₂ noch den Schlupf ζ = D_S − (B + R). Es rechnet mit Rang-Nullität über den Unterräumen A₁, A₂ ⊆ H und ihren Bildern unter u_λ (Schritt 17, Punkte 2 und 3). Die Kosten ζ + ν sind dieselben.
4. **V₃ in (18).** Die Quelle wählt V₃ ⊆ F^Ω mit dim V₃ ≤ ν und u₁(H)|_Ω ⊆ U_S + V₃ und zählt 2ν für c₁V₃ + c₂V₃. Lean schränkt stattdessen W auf W′ = {u_λ|_Y = 0} ein (s ≤ dim W′ + ν) und zählt 2·dim W′. Die Kosten sind dieselben, 2ν in (19). Die Quelle sagt „die linke Seite hat exakt Dimension 2s“; Lean hat 2·dim W′.
5. **Richtungen.** Die Quelle benutzt zwei unabhängige gute Richtungen als Koordinaten 1 und 2, mit c₁ auf Ω nirgends null, und schreibt die Sätze mit a₁, c₁, u₁, w₁. Lean wechselt die Koordinaten nicht. Es benutzt eine gute Richtung λ = (1, t) an der Stelle von „Richtung 1“ und die Koordinatenrichtung e₂ (`direction 1`) an der Stelle von „Richtung 2“. Von e₂ wird nicht verlangt, dass c₂ auf Ω nirgends verschwindet oder dass e₂ gut ist; gebraucht wird nur, dass der Y-Rang von u₂ auf H höchstens ν(λ) ist, und das gibt Bedingung (iii) von `GoodDirection`. Die Injektivität in Schritt 17, Punkt 5 läuft über c_λh + c₂k = c₁h + c₂(λ₁h + k). Die Syzygie j_mix(h) = (0, a₂h, −a₁h) hängt nicht von λ ab; Lean schreibt m(h) als a_λu₂ − a₂u_λ (`brentU_mix_eq`), die Quelle als a₁u₂ − a₂u₁. Für λ = (1, t) sind beide gleich, weil u_λ linear in λ ist; die Form a₁u₂ − a₂u₁ steht in Lean nicht als eigener Satz.
6. **Identität (14).** Die Quelle leitet (14) auf V₂ her, mit c₁ψ(h_f) = b₀f und c₂ψ(h_f) = b₀g_f − w_f. Lean beweist in `mixed_identity` eine Identität für jedes h ∈ H, ohne Einschränkung auf Ω und ohne Voraussetzung an h, und setzt die Voraussetzungen erst in `c2_mem_Xcal` ein. Die Quelle sagt m(h_f) ∈ U_S; Lean benutzt nur (m(h), 0) ∈ 𝒟_S, also m(h) ∈ S ∩ K′ und b₀m(h)|_Y = 0. Die Inklusion U + b₀U_S ⊆ 𝓜 aus (7) steht in Lean nicht als Satz; benutzt werden nur w₂(h) ∈ 𝓜 und b₀m(h) ∈ 𝓜.
7. **Zertifikat.** Die Quelle gibt in §5.5 Gewichte für DIM1 (106), DIM3 (10) und v − n + s = 0 (50) und für elf Ungleichungen, darunter d_Ω − d (25) und u_S − d − q (24). Lean hat DIM3 und v − n + s nicht als Hypothesen (v ist als n − s definiert, `Slope.v`) und gibt keine Gewichte an. Die Gewichte in Schritt 19 sind für diese Datei mit DIM1 und DIM2 neu bestimmt: DIM1 mit 56, DIM2 mit 10, die Zeile d_Ω − d entfällt, die Zeile u_S − d − q ist durch u_S + ν − d − q ersetzt; dadurch bleibt ein Rest 24ν ≥ 0. Alle übrigen Gewichte der Ungleichungen sind die der Quelle, auch 24 für die ersetzte Zeile.
8. **Zeile q ≤ g + d.** Die Quelle verweist auf RP §0 (3). Lean beweist sie mit `omega_projection_bound` aus der Kette der Stufe 13, mit einer eigenen guten Richtung über F, unabhängig von der Richtung λ in Schritt 17.
9. **Rangbrücke.** Die Quelle schreibt in §5.5 (24): „für ein Verfahren minimaler Länge über K nach zulässigem Körperwechsel und im bewegten Rahmen“ und verweist auf GR §5.2. Lean führt die Schranke für jedes Verfahren über jedem Körper (Schritt 21a), mit derselben Reihenfolge wie in Stufe 13: erst Heben nach K(w), dann Streichen der Nullsummanden, dann (SC) und bewegter Rahmen über K(w)(z). Die gute Richtung ist (1, t) mit t aus F = K(w)(z), nicht eine Konstante aus K.
10. **Was nicht auf dem Weg liegt.** Aus der Quelle liegen nur §5.1 bis §5.3, die Kappen aus §5.1 und die Zeilen aus §1, die das Zertifikat (23) benutzt, auf dem Weg. Nicht auf dem Weg: das LP in §1 und Anhang A als Ganzes, darunter die Zeilen LPQ, δ_T, ε + σ ≤ Δ_A, σ ≤ u_S, ε − ν ≤ u_S und B + R ≤ ε + σ; die Identitäten (1) für |Ω|, Δ_A und ℓ₀; die Viererschicht (§3, §5.4, Anhang B); K2 (§4); die affinen Schnitte (§1.1); der Primalpunkt und die Aussage, das LP habe den Optimalwert 15/68 (§2, §5.5); §5.6. Lean enthält kein lineares Programm und keine Aussage über einen Optimalwert, nur die Ungleichung aus dem Zertifikat. Ebenso nicht auf dem Weg ist die Beobachtung im Bericht von Paket 18 über ein lineares Programm aus den Lean-Zeilen.
11. **Namensgleichheiten.**
    - u: in der Quelle und in `uU` die Zahl dim U; u_λ, u_B, u_i sind Fehlerabbildungen.
    - m: die Formatzahl; m(h) der Fehler der gemischten Syzygie.
    - ν: die Zahl ν(λ) (`nu`); in `lift_mem` heißt eine Richtung `ν`.
    - s: `Slope.s` ist s als ganze Zahl; im Lean-Text steht daneben `finrank F (V0 M)`.
    - δ: in der Quelle δ, in Lean `Gmap`, in `lean/prosa/s13_steigung_weg.md` G.
    - E: in Quelle und Lean ker ψ (`HE`), wie in `lean/prosa/s13_steigung_weg.md`.
    - h: im Code der Quelle steht `h` für h*; sonst ist h ein Element von H.
    - q: die Zahl dim P(K^Ω) (`qOm`); q_k sind die β-Vektoren aus Abschnitt 1.2 dort.
    - W: in der Quelle und hier W = V₀.
    - G1, G2: in `lean/prosa/s13_steigung_weg.md` Tatsachen des Hauptbaums; in der Quelle die Quelldateien `chatgpt-e11-deltaA-eins-gram.md` und `chatgpt-b10-b11-deltaA-zwei-gram.md`.

---

## 6. Quellen

- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` §0 bis §5 und Anhang A
- `erkundung/steigung-150-31/lean/paket-18/bericht-18.md`, nur Abschnitt „Abweichungen von der Prosa“
- `erkundung/steigung-150-31/lean/paket-18/SlopePairSpace.lean` (Ziel `lean/YangBounds/SlopePairSpace.lean`)
- `lean/prosa/s13_steigung_weg.md` als Grundlage, und die dort genannten Dateien des Hauptbaums, aus denen hier Namen und Wortlaut von Lean-Aussagen gelesen sind
- für Schritt 21c nur der Lean-Text von `erkundung/steigung-150-31/lean/paket-19/SolutionBundle.lean` (Ziel `lean/MatMulRank/SolutionBundle.lean`), um Name und Beweis des Endsatzes zu lesen

Die Quellen unter `erkundung/` gelten in Stufe 14 nicht als gegeben.
