Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „n4“, Etappe 5: Zweig m = 6 bis 9, (HK), (Qmin), (Qshort), (SS/SS6), (Tline), (Inv), (SI), Bilanz, Endsatz

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-n4-etappe5.md`. Die mathematische Vorlage ist `erkundung/n2n/chatgpt-n4-beweisfassung.md`, im Folgenden „die Prosa“. Daneben liegt `erkundung/n2n/fable-gesamtlesung-n4.md`, im Folgenden „die Gesamtlesung“.

**Lesestand.** Aufgesetzt habe ich auf `main` bei Commit `3d71c1b`. Während der Arbeit kam Etappe 4 auf `main` (bis Commit `82d2ea0`). Diesen Stand habe ich in den Zweig gemischt, siehe §8. Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- `bericht-etappe-1.md` (darin §1.4), `bericht-etappe-2.md` und `bericht-etappe-3.md`;
- die Lean-Dateien `N4Quotient.lean` und `N4Coupling.lean` ganz, von `N4Quadric.lean`, `N4Barrier.lean`, `N4Basis.lean`, `N4Pencil.lean` und `N4Defect.lean` die benutzten Aussagen;
- die Prosa ganz, die Gesamtlesung §§1–7 und `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` §§2.4 und 4;
- nach dem Einmischen von `main`: `bericht-etappe-4.md` bis §2 und die Aussagen von `N4Relation.lean` und `N4Large.lean`.

`versuche/` habe ich per Stichwortsuche durchgesehen („4,2,m“, „⟨4,2“, „n4“, „425“). Die Treffer gehören zu Stufe 2 und Stufe 4 und betreffen keine Lean-Arbeit zum Zweig m = 6 bis 9. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle Punkte des Auftrags sind formalisiert, ohne `sorry` und nur mit Standardaxiomen. Die Abbruchregel greift nicht: Einen Fehler in der Prosa habe ich nicht gefunden. Die Fallbäume der Prosa (§§5–6) sind in Lean durch eine einzige Zahlenbilanz ersetzt, siehe §6 und Abweichung A1.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `N4Short.lean` | 518 | H̃ in Koordinaten, (HK), (QS) als lineare Unabhängigkeit, (Qmin), D₀, (Qshort); Fall n = 4: D₀ = 0 für m ≤ 9, s + h ≤ 3 dim U |
| `N4Branch.lean` | 860 | abstrakt: Rangfakten zu f̄_j, M, t, q; disjunkte Bilder; (Tline); (Inv); (SI). Basiswechsel x₃ ↦ x₂ + λx₃ und Vertauschung 2 ↔ 3. Fall n = 4 für alle Glieder |
| `N4Small.lean` | 264 | Zahlenbilanz, Kern des Widerspruchs, generischer Punkt, Endsatz |

Die Bauliste `erkundung/n2n/lean/paket-n4-module.txt` hat einen neuen Block „Etappe 5“ mit drei Zeilen. Er steht hinter dem Block von Etappe 4. Der Workflow bleibt unverändert, denn er baut `paket-n4/**` und die Bauliste schon.

Der Endsatz:

```lean
theorem n4_rank_small (alg : BilinearAlgorithm K 4 2 m r) (hm6 : 6 ≤ m) (hm9 : m ≤ 9) :
    6 * m + 2 ≤ r

theorem n4_rank_ge_small (K : Type u) [Field K] (m : ℕ) (hm6 : 6 ≤ m) (hm9 : m ≤ 9) :
    6 * m + 2 ≤ tensorRank K 4 2 m
```

Für m = 6, 7, 8, 9 gibt es also über jedem Körper keine Zerlegung der Länge 6m + 1, und auch keine kürzere. Zusammen mit `n4_rank_ge` aus Etappe 4 (m ≥ 10) entsteht:

```lean
theorem n4_rank_ge_six (K : Type u) [Field K] (m : ℕ) (hm : 6 ≤ m) :
    6 * m + 2 ≤ tensorRank K 4 2 m

theorem n4_yang_plus_one_six (K : Type u) [Field K] (m : ℕ) (hm : 6 ≤ m) :
    (4 + 2) * m + (4 - 3) + 1 ≤ tensorRank K 4 2 m
```

Der Kern des Widerspruchs:

```lean
theorem n4_small_core [Infinite K] (alg : BilinearAlgorithm K 4 2 m r) (h1 : SN1 alg)
    (h2 : SN2 alg) (hQ : QuadPolar alg) (hr : r ≤ 6 * m + 1)
    (hK5 : 2 ≤ finrank K (commonKer alg) → finrank K (commonKer alg) + 5 ≤ m)
    (hP5 : 2 ≤ finrank K (commonKer alg) → 5 ≤ finrank K (Ustar alg h1))
    (hm6 : 6 ≤ m) (hm9 : m ≤ 9) : False
```

Er setzt (K5) und (P5) als Voraussetzungen. Am generischen Punkt liefern `n4_kernel_bound` (Etappe 1) und `n4_P5` (Etappe 2) beide. `removeZeroAlpha` entfernt die Terme mit α_t = 0, wie in Etappe 4.

## 1. Bezeichnungen

Wie in den Etappen 2 bis 4. Für eine Familie f₁, f₂, f₃ : U → Q (Lean: `f 0`, `f 1`, `f 2`) gilt:
- I = im f₁, N_U = ker f₁, ρ = dim I, dim U = m − s;
- f̄₂, f̄₃ sind f₂, f₃ modulo I (`quotF f 0`, `quotF f 1`), c_j = rk f̄_j; in Blockform sind das die C_i der Prosa;
- M = ker f̄₂ ∩ ker f̄₃ (`mSpace f`), t = `tRank f`, q = `qRank f`, δ = `sCore f`;
- l = rk L, h = rk H̃ (`skewExt (sumMap f)`);
- G₁, G₂, G₃ : D → U mit (C) f_i G_j = f_j G_i; U_* = ∑_j G_j(D) (`Ustar`), dazu der Bildspann ∑_x f_x(U_*);
- D₀ = ⋂_x ker G_x (`innerKer`).

Für ⟨4,2,m⟩ ist f_j = `fX alg (w j)` und G_j = `Gmap alg h1 (w j)`, jeweils für eine Ergänzung (x₀, w₁, w₂, w₃). Die Ergänzung hat maximales rk F_{w₁} (`exists_maxRank_completion`, Etappe 3).

## 2. (HK), (Qmin), (Qshort) (Prosa §§3.5–3.6) — `N4Short.lean`

| Lean | Aussage | Prosa |
|---|---|---|
| `Hmap`, `range_skewExt_eq_Hmap` | H̃(v₁,v₂,v₃) = (f₂v₁ + f₃v₂, −f₁v₁ + f₃v₃, −f₁v₂ − f₂v₃) hat dasselbe Bild wie `skewExt (sumMap f)` | §2.2, Koordinaten von H̃ |
| `hk_bound` | dim D + rk H̃ ≤ 3 dim U + dim ⋂_j ker G_j | (HK) |
| `quad_linearIndependent` | die (d+1)(d+2)/2 Produkte κ ⊙ μ ⊙ a_i ⊙ a_j (i ≤ j) sind linear unabhängig, für jede koordinatenweise Einheit κ | (QS) aus §3.2, in der Form für (Qmin) und (Qshort) |
| `quad_min` | für jedes 0 ≠ y ∈ D: dim Sym² X ≤ dim ∑_x f_x(U_*) + m | (Qmin) |
| `innerKer`, `iInf_ker_Gmap_completion` | D₀ = ⋂_x ker G_x = ⋂_j ker G_{w_j} | §3.5, Definition von D₀ |
| `quad_short` | dim D₀ > 0 ⇒ dim D₀ + dim Sym² X ≤ m + 1 | (Qshort) |
| `n4_quad_min` | s ≥ 1 ⇒ 10 ≤ dim ∑_x f_x(U_*) + m | (Qmin) bei n = 4 |
| `n4_innerKer_eq_bot` | m ≤ 9 ⇒ D₀ = 0 | §3.5, „d > 0 ⇒ d + 9 ≤ m“ |
| `n4_hk`, `n4_hk_small` | s + h ≤ 3 dim U + dim D₀; für m ≤ 9: s + h ≤ 3 dim U | (HK) bei n = 4 |

**(HK).** Γ(y) = (G₃y, −G₂y, G₁y) liegt wegen (C) in ker H̃, und ker Γ = ⋂ ker G_j. In Lean ist Γ = `(G 2).prod ((-G 1).prod (G 0))`.

**(Qmin), allgemeiner als in der Prosa.** Die Prosa formuliert (Qmin) für s = 1 und schreibt dim ∑ f_i(U_*) = 10 − dim(𝔔_y ∩ J). Lean zeigt nur die Ungleichung, dafür für jedes 0 ≠ y ∈ D, für jedes s und für jedes d (also für ⟨d+1, 2, m⟩). Der Beweis:
1. 𝔔_y = ⟨μ_y ⊙ a(x) ⊙ a(x')⟩ hat nach (QS) die Dimension dim Sym² X.
2. 𝔔_y liegt in ker W.
3. Jedes Produkt μ_y ⊙ a(x) ⊙ a(x') wird in Q = ker W / J zu f_x(G_{x'} y). Das liegt in ∑_x f_x(U_*) (`fX_Gmap_mem`).
4. dim J = m (`finrank_J`, Hauptbaum).

U_* = π(E_y(X)) wird dabei nicht benutzt. Der Auftrag verlangt (Qmin) so allgemein, dass ein späteres ⟨4,2,5⟩-Paket es nutzen kann. `n4_quad_min` setzt nur s ≥ 1 voraus und keine Schranke an m. Für m = 5 gibt es dim ∑_x f_x(U_*) ≥ 5.

**(Qshort).** Die Prosa verkürzt b(D₀) auf d − 1 Koordinaten und nimmt ein y ∈ D₀, dessen b(y) dort verschwindet. Lean geht so vor:
1. A = b(D₀) hat Dimension d. `exists_coords` (Hauptbaum, `YangN4Haupt`) wählt d − 1 Koordinaten Z, auf die A surjektiv projiziert. Also ist A ∩ C höchstens eindimensional. Dabei ist C der Raum der Vektoren, die auf Z verschwinden (`coordZero Z`).
2. `ySub` und `finrank_ySub_ge` (Rechteckpaket, `RectFamily`) liefern ein 0 ≠ y ∈ D₀ mit b(y) = 0 auf Z.
3. Die dim Sym² X Produkte 𝒜² ⊙ b(y) sind nach (QS) linear unabhängig. Sie liegen in V₀ = 𝒜² ⊙ b(D₀) und in C.
4. V₀ liegt im Bild von b (`psiU_mem_range_bmap`, mit E_y(X) ⊆ D für y ∈ D₀), hat also Dimension höchstens m. Außerdem gilt A ⊆ V₀.
5. Die Dimensionsformel für A und V₀ ∩ C gibt d + dim Sym² X ≤ m + 1.

Das ist d − 1 + 10 ≤ dim V₀ ≤ m wie in der Prosa, ohne die Projektion auf V₀. Bei n = 4 ist dim Sym² X = 10 (`card_pairs_three`, mit `decide`). Also gilt d + 9 ≤ m.

## 3. Disjunkte Bilder und q = 2t (Prosa §4.2, §5.2, §6.1, §6.2) — `N4Branch.lean`

| Lean | Aussage | Prosa |
|---|---|---|
| `coupling_bound` (Etappe 4, `N4Relation`) | dim U_* + 2q ≤ 3t + dim U | (SS/SS6), erste Ungleichung |
| `n4_coupling_bound` | dasselbe bei n = 4 | (SS/SS6) |
| `finrank_range_quotF_le_tRank` | c_j ≤ t | §5.3, „Dann q ≤ 4“ |
| `qRank_add_finrank_inf` | q + dim(im f̄₂ ∩ im f̄₃) = c₂ + c₃ | §5.2, „disjunkt, da q = 3“ |
| `disjoint_of_qRank_eq_two_mul`, `ker_quotF_eq_mSpace_of_qRank_eq_two_mul` | q = 2t ⇒ disjunkte Bilder und ker f̄₂ = ker f̄₃ = M | §5.1, §6.1, §6.2: „disjunkte Bilder und denselben Kern“ |
| `coupling_bound_disjoint`, `n4_coupling_bound_disjoint` | im f̄₂ ∩ im f̄₃ = 0 ⇒ G₂(D) ⊆ ker f̄₃, G₃(D) ⊆ ker f̄₂, dim U_* + q ≤ dim U + t | §5.2, Fall (3,1): „eines der g_i zum Nulloperator“ |
| `iSup_range_le_mSpace`, `n4_disjoint` | q = 2t ⇒ U_* ⊆ M und ∑_x f_x(U_*) ⊆ I | §5.1, §6.1: „sämtliche G_i(D) in M“, „auf M landen alle f_i in I“ |

**Kopplungsschranke.** Die Kopplungsschranke stand zunächst eigenständig in `N4Branch.lean`. Etappe 4 hat dieselbe Aussage unter demselben Namen `coupling_bound` gebaut. Nach dem Einmischen von `main` benutze ich deshalb deren Fassung und `range_G_zero_le_mSpace` aus `N4Relation.lean` (§8). Die zweite Ungleichung von (SS/SS6), 2(ρ + δ − 3) − e ≤ t ≤ ρ, braucht kein eigenes Lemma. Sie folgt in der Bilanz aus (S_t), h ≤ l + 3, l = ρ + q und `tRank_le`.

**Disjunkte Bilder statt V = g₂(D) + g₃(D).** Die Prosa schließt in §5.2 über die Quotientenabbildungen c_i : V → Q/I und (Gspan). Lean bleibt in U und zeigt:
1. Aus (C) folgt f̄₃(G₂y) = f̄₂(G₃y) (`quotF_coupling`).
2. Bei disjunkten Bildern verschwinden beide Seiten.
3. Also gilt U_* ⊆ ker f̄₂ + ker f̄₃, und die Dimensionsformel gibt dim U_* + q ≤ dim U + t.

Im Fall (3,1) von §5.2 ist U_* = U, und das widerspricht q > t. Die Bilanz benutzt die Schranke in der allgemeinen Form.

## 4. (Tline) und (Inv) mit Basiswechsel (Prosa §4.3) — `N4Branch.lean`

| Lean | Aussage | Prosa |
|---|---|---|
| `common_line` | mit (MP), ⋂ ker f_i = 0, dim N_U = 2, δ ≤ 1: f₂(N) = f₃(N) = T, dim T = 1, f₁⁻¹(T) ⊆ M, dim f₁⁻¹(T) = 3, t + 1 ≤ ρ | (Tline) |
| `star_line_inv` | dazu c₂ = c₃ = ρ − 1 und (MP) dritter Ordnung: ker f̄₂ = ker f̄₃ = f₁⁻¹(T), f_i(f₁⁻¹(T)) ⊆ T, U_* ⊆ f₁⁻¹(T), ∑_i f_i(U_*) ⊆ T | (Inv) |
| `linearIndependent_swap`, `linearIndependent_shear` | (x₀, w₁, w₃, w₂) und (x₀, w₁, w₂, w₂ + λw₃) mit λ ≠ 0 sind wieder Ergänzungen | §4.3, Basiswechsel |
| `n4_common_line` | (Tline) bei n = 4 | (Tline) |
| `n4_inv_aux`, `n4_inv` | dim N_U = 2 und ρ ≤ c₂ + 1 oder ρ ≤ c₃ + 1 ⇒ dim U_* ≤ 3 und dim ∑_x f_x(U_*) ≤ 1 | (Inv) mit Basiswechsel |

**Blöcke ohne Komplemente.** Wie in den Etappen 3 und 4 wähle ich keine Zerlegungen U = P ⊕ N_U und Q = I ⊕ Q'. T = im B₂ + im B₃ wird zu f₂(N) + f₃(N) ⊆ I, und „T ⊆ K_C“ wird zu „f₁⁻¹(T) ⊆ M“. Die Prosa sagt dim T = 1 und dim N_U = 2. Daraus wird dim f₁⁻¹(T) = dim N_U + dim T = 3 (`finrank_comap_of_le_range`, Etappe 3).

**(Inv).** Die Prosa schreibt A_i(T) ⊆ T und M = N_U ⊕ T. In Lean wird daraus:
1. ker f̄_j = f₁⁻¹(T). Das folgt aus ker f̄_j ⊇ f₁⁻¹(f_j(N)) (`comap_le_ker_quotF`, Etappe 3) und Dimensionsgleichheit bei c_j = ρ − 1.
2. f_i(f₁⁻¹(T)) ⊆ T. Für p ∈ f₁⁻¹(T) gibt es n ∈ N mit f₁p = f_j n. (MP) zweiter Ordnung liefert f_j p = f₁p'. (MP) dritter Ordnung (`mp_CAB`, Etappe 3) gibt f̄_j p' = 0. Also gilt p' ∈ f₁⁻¹(T) und f_j p = f₁p' ∈ T.
3. U_* ⊆ f₁⁻¹(T). Das folgt aus G₁(D) ⊆ M = f₁⁻¹(T) und f₁G_j = f_jG₁.
4. Aus 2 und 3 folgt ∑_i f_i(U_*) ⊆ T.

**Basiswechsel.** Die Prosa ersetzt x₃ durch x₂ + λx₃ und wählt λ außerhalb der Nullstellen eines (ρ − 1)-Minors. Lean geht so vor:
1. `finite_finrank_range_lt` (Etappe 3) sagt: rk(f̄₂ + λf̄₃) < rk f̄₂ gilt nur für endlich viele λ.
2. `Infinite.exists_notMem_finset` liefert ein λ ≠ 0 außerhalb dieser Menge.
3. Für die neue Ergänzung w' = (w₁, w₂, w₂ + λw₃) gilt ker f̄'₃ = ker(f̄₂ + λf̄₃) (`fX_add`, `fX_smul`), also c'₃ ≥ c₂ = ρ − 1.
4. (Tline) für w' gibt c'₃ ≤ t' ≤ ρ − 1.
5. (MP), (C), δ ≤ 1 und ⋂ ker f'_i = 0 gelten für w', weil sie für jede Ergänzung mit maximalem rk F_{w₁} bewiesen sind. Es ist w'₁ = w₁.
6. U_* und ∑_x f_x(U_*) hängen nicht von der Ergänzung ab (`iSup_range_Gmap_completion`, Etappe 2; `iSup_map_fX_completion`, hier).

Hat nur c₃ den Rang ρ − 1, vertauscht `n4_inv` vorher w₂ und w₃, wie die Prosa.

## 5. Stern-Invarianz (SI) (Prosa §4.4) — `N4Branch.lean`

| Lean | Aussage | Prosa |
|---|---|---|
| `star_invariance` | ker f̄₂ = ker f̄₃, im f̄₂ ∩ im f̄₃ = 0, h ≤ 2ρ + δ + t ⇒ f_i(M) ⊆ f₁(M) für alle i | Lemma (SI) |
| `n4_star_invariance` | q = 2t und h ≤ 2ρ + δ + t ⇒ dim ∑_x f_x(U_*) + t ≤ ρ | §6.2, „dim ∑ f_i(U_*) ≤ 2“ |

Die Prosa sagt A_i(K_C) ⊆ K_C. Lean zeigt f_i(M) ⊆ f₁(M) für ganz M = N_U ⊕ K_C, ohne Blöcke. Der Beweis folgt der Prosa:
1. Π(z) = (−[z₃], [z₂]) mit Werten in (Q/I)² erfüllt Π(H̃(0,0,v)) = (f̄₂v, f̄₃v). Daraus folgt dim(im H̃ ∩ ker Π) ≤ h − t.
2. S_H = H̃(U, U, 0) liegt in im H̃ ∩ ker Π.
3. Es gilt dim S_H ≥ 2ρ + δ. Die Projektion auf die Komponenten 2 und 3 hat ein Bild, das I × I enthält. Ihr Kern enthält f₂(N) + f₃(N) in der ersten Komponente. Die Dimension von I × I liefert `finrank_prod_submodule`.
4. Aus h ≤ 2ρ + δ + t folgt S_H = im H̃ ∩ ker Π.
5. Für p ∈ M gibt es a, b mit f₂a + f₃b = 0, −f₁a = f₃p und −f₁b = −f₂p.
6. Modulo I gilt f̄₂a = −f̄₃b. Bei disjunkten Bildern sind beide null, also a, b ∈ M.

Die Prosa setzt Gleichheit h = 2ρ + δ + t voraus. Lean setzt h ≤ 2ρ + δ + t voraus. Mit (S_t) ist das gleichwertig.

`n4_star_invariance` folgert die Dimensionsaussage: Wegen U_* ⊆ M (q = 2t) gilt ∑_x f_x(U_*) ⊆ f₁(M). Wegen N_U ⊆ M ist dim f₁(M) = dim M − dim N_U = ρ − t.

## 6. Zahlenbilanz und Endsatz (Prosa §§5–6) — `N4Small.lean`

**A1: Die Fallbäume sind durch eine Zahlenbilanz ersetzt.** Die Prosa geht in §5 und §6 Fall für Fall vor: s = m − 5, s = m − 6, (K5), δ ≤ 1, dann die Profile bei m = 6 und 7. Lean sammelt für die gewählte Ergänzung alle Ungleichungen in natürlichen Zahlen. `n4_small_arith` zeigt dann, dass dieses System für 6 ≤ m ≤ 9 keine Lösung hat. Der Beweis zerlegt nach m, δ und dim N_U, dann schließt `omega`. Die bedingten Glieder sind dafür vorher als Disjunktionen geschrieben. Der Lauf dauert etwa 8 Sekunden. Die Zahlen sind s, dim U, dim N_U, ρ, δ, l, h, t, q, c₂, c₃, p_* = dim U_* und σ = dim ∑_x f_x(U_*). Die Hypothesen und ihre Herkunft:

| Hypothese | Lean-Quelle | Prosa |
|---|---|---|
| dim U + s = m, ρ + dim N_U = dim U | `n4_quotient_ranks`, Rangformel | §2.2 |
| 3ρ + 2δ ≤ l + 6, l ≤ m + 1, s + ρ ≤ m ≤ s + ρ + 2δ, dim N_U ≤ 2δ | `n4_count` (Etappe 2) | (Zahl) |
| δ ≤ 1 | `n4_delta_le_one` (Etappe 3) | (D1) |
| δ ≤ 2 dim N_U | `sCore_le_two_mul_finrank_ker` | — |
| 2ρ + δ + t ≤ h, q ≤ 2t, l = ρ + q | `n4_star` (Etappe 2) | (S_t), §2.2 |
| h ≤ l + 3 | `n4_h_le_l_add_three` (Etappe 2) | (1) |
| q + δ ≤ 2ρ | `n4_pencil_bound` (Etappe 3) | (BS) |
| t ≤ ρ | `tRank_le` (N_U ⊆ M aus (MP)) | (SS/SS6), rechts |
| s ≥ 2 ⇒ s + 5 ≤ m | `n4_kernel_bound` (Etappe 1) | (K5) |
| s + h ≤ 3 dim U | `n4_hk_small` | (HK) mit (Qshort) |
| c_j ≤ t, q ≤ c₂ + c₃ | `finrank_range_quotF_le_tRank`, `qRank_add_finrank_inf` | §§5.2–5.3 |
| dim N_U = 2 ⇒ t + 1 ≤ ρ | `n4_common_line` | (Tline) |
| p_* ≤ dim U; s ≥ 2 ⇒ p_* ≥ 5 | `Submodule.finrank_le`; `n4_P5` (Etappe 2) | (P5) |
| p_* + 2q ≤ 3t + dim U | `n4_coupling_bound` | (SS/SS6) |
| q = c₂ + c₃ ⇒ p_* + q ≤ dim U + t | `n4_coupling_bound_disjoint` | §5.2 |
| q = 2t ⇒ p_* + t ≤ dim U und σ ≤ ρ | `n4_disjoint` | §5.1, §6.1 |
| q = 2t und h ≤ 2ρ + δ + t ⇒ σ + t ≤ ρ | `n4_star_invariance` | (SI), §6.2 |
| dim N_U = 2 und (ρ ≤ c₂ + 1 oder ρ ≤ c₃ + 1) ⇒ p_* ≤ 3 und σ ≤ 1 | `n4_inv` | (Inv), §5.2, §5.3, §6.1 |
| s ≥ 1 ⇒ 10 ≤ σ + m | `n4_quad_min` | (Qmin) |

**Welche Glieder tragen.** Außerhalb von Lean habe ich mit einem Python-Skript gezählt, das nur zur Orientierung dient. Ich habe je eine Hypothese weggelassen und alle ganzzahligen Lösungen aufgezählt:
- Ohne (Zahl), (S_t), h ≤ l + 3, q ≤ c₂ + c₃ oder (Inv) gibt es Lösungen für alle vier m.
- Ohne (HK) gibt es Lösungen nur bei m = 9, ohne (SS/SS6) nur bei m = 8 und ohne (P5) nur bei m = 8, 9.
- Ohne (Qmin) gibt es Lösungen nur bei m = 6, 7, ohne (SI) nur bei m = 7.
- Ohne eine der folgenden Hypothesen gibt es keine Lösung: δ ≤ 2 dim N_U, q ≤ 2t, (BS), t ≤ ρ, (K5), (Tline), die Schranke für disjunkte Bilder, (Disj). Jede davon ist einzeln entbehrlich.

(Tline) ist trotzdem gebaut und steckt im Beweis von (Inv). Das passt zur Gliederung der Prosa:
- (HK) und (Qshort) braucht sie in §5.1 und §5.2 bei m = 9.
- (SS/SS6) braucht sie in §5.2 und §5.3.
- (Qmin) und (SI) braucht sie in §§6.1–6.2.

**Endsatz.**
- `n4_small_gen` ist der Schluss am generischen Punkt. Er nimmt `genAlgR`, `genSN1R`, `genSN2R`, `quadPolar_genAlgR`, `n4_kernel_bound` und `n4_P5`.
- `n4_rank_small` gilt für jeden Körper und jede Zerlegung, mit `removeZeroAlpha`.
- `n4_rank_ge_small` ist dieselbe Aussage für `tensorRank`, mit `le_tensorRank_iff`.
- `n4_rank_ge_six` verbindet diesen Satz mit `n4_rank_ge` aus Etappe 4.

## 7. Abweichungen von der Prosa

- **A1** Die Fallbäume von §§5–6 sind durch die Zahlenbilanz `n4_small_arith` ersetzt (§6). Die einzelnen Fallschlüsse der Prosa (§5.1 m = 8 und m = 9, §5.2 (4,1) und (3,1), §5.3 (3,2), (4,1), (5,1), (6,0), §6.1 und §6.2) sind daher nicht einzeln in Lean nachgebaut. Ihre Bausteine sind die Hypothesen der Bilanz. Ob jeder Einzelschritt der Prosa stimmt, prüft Lean also nicht nach. Lean prüft, dass die Bausteine zusammen genügen.
- **A2** (Qmin) ist allgemeiner gefasst: als Ungleichung, für jedes 0 ≠ y ∈ D, jedes s und jedes d (§2). Die Gleichung dim ∑ f_i(U_*) = 10 − dim(𝔔_y ∩ J) und die Aussage dim U_* = 3 bei s = 1 kommen nicht vor.
- **A3** (HK) ist in der Form dim D + h ≤ 3 dim U + dim D₀ gebaut, ohne Subtraktion in ℕ.
- **A4** (Qshort) zählt mit der Dimensionsformel für b(D₀) und V₀ ∩ C statt mit der Projektion auf V₀ (§2).
- **A5** (SS/SS6) ist die Kopplungsschranke `coupling_bound` von Etappe 4 in U, ohne V = U/M. Die zweite Ungleichung entsteht erst in der Bilanz.
- **A6** (Gspan) in §5.2 ist durch die Schranke für disjunkte Bilder `coupling_bound_disjoint` ersetzt (§3).
- **A7** (Tline), (Inv) und (SI) sind ohne Blockzerlegung formuliert. (SI) zeigt f_i(M) ⊆ f₁(M) statt A_i(K_C) ⊆ K_C, mit h ≤ 2ρ + δ + t statt Gleichheit (§§4–5).
- **A8** Der Basiswechsel wählt λ über `finite_finrank_range_lt` statt über einen Minor (§4).
- **A9** Der Endsatz braucht Yangs Satz 2 nicht. Alle Glieder gelten für r ≤ 6m + 1, nicht nur für r = 6m + 1. Daher folgt 6m + 2 ≤ r direkt. Die Prosa schließt in §6.2 nur die Länge 6m + 1 aus und benutzt Yangs Satz 2 und die Ganzzahligkeit des Rangs.
- **A10** Die Prosa betont in §3.5, dass (Qshort) nur nach gesichertem d > 0 verwendet wird. In Lean ist `quad_short` auch so formuliert. `n4_innerKer_eq_bot` folgert daraus D₀ = 0 für m ≤ 9. In der Bilanz kommt d nicht mehr vor.

## 8. Einmischen von Etappe 4

Etappe 4 kam während der Arbeit auf `main`, mit `N4Relation.lean`, `N4Large.lean` und einem eigenen Block in der Bauliste. Ich habe `main` in den Zweig gemischt. Dabei gab es drei Folgen:
- Die Bauliste hatte einen Konflikt, weil beide Etappen ihren Block an derselben Stelle anhängen. Aufgelöst ist er so, dass beide Blöcke bleiben, Etappe 4 vor Etappe 5.
- Eine Namenskollision gab es bei `coupling_bound`: Beide Etappen hatten dieselbe Aussage unter diesem Namen im Namensraum `YangBounds.N4`. Ich habe meine Fassung und mein `range_G0_le_mSpace` gestrichen. `N4Branch.lean` importiert jetzt `N4Relation` und benutzt `coupling_bound` und `range_G_zero_le_mSpace` von dort.
- `N4Small.lean` importiert `N4Large` für `n4_rank_ge_six`.

Weitere gleiche Namen gibt es nicht; das habe ich mit einem Abgleich der Deklarationsnamen geprüft. Dateien von Etappe 4 habe ich nicht geändert. Etappe 4 enthält ebenfalls ein (Inv) (`map_mSpace_le`), aber in anderer Form, für m ≥ 10 und dim M = dim N + 1. Ich benutze es nicht.

## 9. Bau und Axiome

Gebaut habe ich lokal mit Lean v4.36.0 und dem Mathlib-Cache des Repos, genau wie der Workflow:
1. `erkundung_pakete.py stage` mit der Bauliste `paket-n4-module.txt`;
2. `lake build` für die 21 gelisteten Module;
3. `sorry-check`;
4. `gen-axioms` und `axiom-report`.

Ergebnis nach dem Einmischen von Etappe 4:
- Bau erfolgreich, `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=631|nonstandard=0`, für N4Short 50, N4Branch 64 und N4Small 29 Sätze einschließlich der Hilfssätze;
- keine Warnung aus den drei neuen Dateien.

Die Kopien unter `lean/YangBounds/` habe ich danach entfernt; `lean/` ist unverändert. Ein Lauf in Actions steht noch aus. Er startet mit dem Pull Request.

`#print axioms` am Ende der drei Dateien. Alle Sätze hängen genau von `propext`, `Classical.choice` und `Quot.sound` ab, darunter:

| Satz | Axiome |
|---|---|
| `hk_bound`, `quad_min`, `quad_short`, `n4_quad_min`, `n4_innerKer_eq_bot`, `n4_hk_small` | propext, Classical.choice, Quot.sound |
| `coupling_bound_disjoint`, `common_line`, `star_line_inv`, `star_invariance` | propext, Classical.choice, Quot.sound |
| `n4_coupling_bound`, `n4_disjoint`, `n4_common_line`, `n4_star_invariance`, `n4_inv` | propext, Classical.choice, Quot.sound |
| `n4_small_arith`, `n4_small_core`, `n4_small_gen`, `n4_rank_small` | propext, Classical.choice, Quot.sound |
| `n4_rank_ge_small`, `n4_rank_ge_six`, `n4_yang_plus_one_six` | propext, Classical.choice, Quot.sound |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`. `decide` kommt einmal vor, in `card_pairs_three` (Fintype.card der Paare i ≤ j in Fin 4).

## 10. Verbrauch

0 Subagenten, 0 Fremdmodell-Anfragen. Kein Rechenblock dauerte länger als 30 Minuten:
- Der längste Lean-Lauf war der Bau aller 21 Module ohne Cache der neuen Dateien, etwa 1,5 Minuten.
- Die Python-Zählung der Bilanz lief unter 5 Minuten.

Die Etappe kam auf 1 642 Zeilen Lean in drei Dateien. Geschätzt hatte ich in §1.4 von Etappe 1 1 200 bis 1 800. Kürzer als dort angenommen fiel der Fallbaum aus, weil die Zahlenbilanz ihn ersetzt. Länger fielen der Basiswechsel und (SI) ohne Blöcke aus.
