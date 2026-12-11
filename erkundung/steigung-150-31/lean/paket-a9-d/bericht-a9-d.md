Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket D des Lean-Bauplans für ⟨3,2,9⟩ (Wegdatei Nr. 8–9)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-d.md`. Basis ist `main` bei Commit `45c5c3f`. Ich habe keine Subagenten und keine Fremdmodelle benutzt.

## Was ich gelesen habe

Außer `CLAUDE.md` und dem Auftrag habe ich nur die Leseliste gelesen:

- **Bauplan:** ganz, mit Schwerpunkt auf den Zeilen 8 und 9 und Paket D. Die Zeilen 10–12 und Paket E nur zur Schnittstelle.
- **Wegdatei:** die Tabelle in §1 und §2. Gebraucht habe ich Nr. 8 und 9.
- **Starrheitsprosa:** §0 ganz, §1 und §2 ganz, von §3 der Anfang. Das Zeilenmodell selbst (V, Blöcke, Formeln für z, Tz und Nz) steht in §0, nicht in §1.
- **Pakete A, B und C:** die Lean-Dateien und die Berichte, vor allem die Hinweise für Paket D.
- **Bestand an den genannten Stellen:** `SlopeFrame:98`, `FamBrent:51` und `:124`, `K327Fibers:231`, `K327Operators:88`.

Für Namen und Köpfe habe ich außerdem kurz diese Bestandsstellen angesehen:

- `SlopeBrentFixed:295–316`: `piSyzygy`, `brentU`, `brentQ` mit ihren `_apply`-Sätzen;
- `K327Defs:40–190`: `Scaled`, `pointOf`, `fiberInd`, `Yset`, `Om`, `onSet`, `KOn`, `Kpp`, `subP1`, `J30`, `Theta`, `IsAModule`;
- `K327Fibers:139` (`fiberInd_mul_mem`) und den Anfang von `K327Operators` (`onSet_mul`, `onSet_of_mem_KOn`);
- `Fam3K3:48–80` (`jL`, `range_jL`, `piJ`, `piJ_eq`);
- `FamBasics:33` (`scaled_basics_gen`);
- `SlopeFiberK52:112` (`zero_d_isAModule`) und `SlopeQuadratic:80` (`a_mul_H_mem_J`);
- dazu Mathlib-Lemmata.

## Ergebnis in Kürze

Neu sind zwei Dateien unter `erkundung/steigung-150-31/lean/paket-a9-d/`, beide im Namensraum `YangBounds.Rigid`:

| Datei | Modul | Inhalt | Zeilen |
| --- | --- | --- | ---: |
| `RigidRowD.lean` | `YangBounds.RigidRowD` | Nr. 8 | 838 |
| `RigidBlockD.lean` | `YangBounds.RigidBlockD` | Nr. 9 | 654 |

Die Zeilenzahlen enthalten die `#print axioms`-Zeilen. `RigidRowD` importiert nur `YangBounds.RigidNormalC` (Paket C, unverändert) und darüber A und B. `RigidBlockD` importiert nur `RigidRowD`.

- Beide Köpfe schließen ohne `sorry`. Kein Kopf ist offen, auch der Basisteil von Nr. 9 bei mehrfachen β nicht.
- Jeder der 98 neuen Sätze hängt höchstens von `propext`, `Classical.choice` und `Quot.sound` ab. 91 Sätze nennen alle drei, 7 Sätze nur `propext` und `Quot.sound`.
- Die Modulliste `paket-a9-module.txt` hat drei neue Zeilen für Paket D: einen Kommentar und zwei Pfade.

Abkürzungen wie in Bericht C: `F = RatFunc k`, `M : BilinearAlgorithm F 3 2 9 44`, `hA : CaseA alg M`, `hf : DiagWitness M f`. `H` steht für `S8.f0N`, `J` für `S4BedingterAusschluss.Jspace` und `S` für `subP1 M (J M)`. Alle algorithmusbezogenen Hauptsätze verlangen `[CharP k 2]`.

## Beweisweg

### Nr. 8

1. **Raum.** E = A⊗A⊗B₀ ist `Ten3 F = Fin 3 → Fin 3 → Fin 3 → F`. V = `rowSpace F` ist der Kern von `quotMap : Ten3 F →ₗ (Fin 3 → Fin 3 → F) × F`.
   - `quotMap` liefert die neun antisymmetrischen Differenzen u_{k+1,k+2,l} − u_{k+2,k+1,l} und die Spur u₀₀₀ + u₁₁₁ + u₂₂₂.
   - `quotMap` ist surjektiv, mit dem expliziten Schnitt `quotSec`. Der Rangsatz gibt dim V = 27 − 10 = 17 (`finrank_rowSpace`).
   - `mem_rowSpace`: V besteht genau aus den Arrays, die in den ersten beiden Indizes symmetrisch sind und Spur null haben.
2. **Vektoren.** Es gelten q_s = a_s ⊗ h_s und z_s = a_s ⊗ q_s mit h_s = `vals M f s`. Die Spur von z_s ist Σ aᵢ²fᵢ(s) = 0 (`hf.diagZeros.1`), also z_s ∈ V (`rowZ_mem`).
3. **Wörterbuch.** Einem Koeffizientenarray c ordne ich die Matrix `xOf M f c` über H zu, mit x_{ij} = Σ_l c_{ijl} f_l. Mit j = `jOf M (xOf M f c)` ∈ J³ aus Paket C gilt:
   - ⟪c, z_s⟫ = (Σ aᵢjᵢ)(s) (`pairB_rowZ`);
   - ⟪c, b⊗q⟫ = Θ(j)(s) (`pairB_b_rowQ`);
   - ⟪c, a⊗p⟫ = (Σ aᵢπ(jᵢ))(s) (`pairB_a_rowP`);
   - ⟪c, b⊗p⟫ = (Σ bᵢπ(jᵢ))(s) (`pairB_b_rowP`).

   Weil f eine Basis von H ist, kommt jede Matrix vor (`exists_xOf`). Daher ist das Bild von c ↦ (⟪c, z_s⟫)_s genau S (`range_evC`, mit ev₁ bijektiv aus Paket B).
4. **Spann und Dualität.** Die Abbildung c ↦ (⟪c, z_s⟫)_s faktorisiert über den Dualraum von Zs = span{z_s}. Also gilt 17 = dim S ≤ dim Zs ≤ dim V = 17, und Zs = V (`span_rowZ`).
   - Die Zeilenauswertung φ ↦ (φ(z_s))_s ist daher injektiv.
   - Ihr Bild enthält S und hat Dimension 17, ist also gleich S (`rowEval`).
5. **p, T, N.** Ich setze (p_s)_{jl} = π(a_j f_l)(s) (`rowP`).
   - **Invarianz von V:** Tz_s := b⊗q + a⊗p und Nz_s := b⊗p liegen in V (`rowTZ_mem`, `rowNZ_mem`). Ein Koeffizientenarray, das V annulliert, gibt ein j ∈ J³₀. Wegen `brentU = 0` (Σ aᵢπ(jᵢ) = Θ(j)) und Charakteristik 2 ist dann ⟪c, Tz_s⟫ = 2Θ(j)(s) = 0. Wegen `brentQ = 0` ist ⟪c, Nz_s⟫ = 0. `mem_rowSpace_of_pairB` schließt daraus Tz_s, Nz_s ∈ V.
   - **Wohldefiniertheit:** Für jedes c liegt (⟪c, Tz_s⟫)_s = Σ (aᵢπ(jᵢ) + bᵢjᵢ) in K′. Das folgt aus den Brent-Gruppen `a·π(j) − b·j ∈ K′` (`brent_groups_gen`) und Charakteristik 2. Ebenso folgt (⟪c, Nz_s⟫)_s = Σ bᵢπ(jᵢ) ∈ K′. Mit K′ = S überträgt sich jede lineare Relation unter den z_s auf die Tz_s und die Nz_s (`rowTZ_rowNZ_relations`).
   - **Konstruktion:** Das allgemeine Lemma `exists_lift` liefert damit T und N auf V (`rowT`, `rowN`). Beide sind durch die Werte an den z_s eindeutig (`rowEnd_ext`).
6. **Ω.** Aus `pi_on_parts` (π(aᵢh) = −bᵢh) und Charakteristik 2 folgt p = b⊗h (`rowP_omega`). Mit h = λν und ν = n^[2] (`vals_eq_lam`) ergibt sich x²z + xTz + Nz = λ(xa+b)²⊗ν (`pencil_rowZ_omega`). Diese Rechnung gilt in jeder Charakteristik.
7. **Y.** Aus c₁ = c₂ = 0 folgt b = βa mit β = b₀(s) (`bPt_Y`). Aus `pi_on_parts` folgt p = a⊗g mit g_l = π(f_l)(s) (`rowP_Y`). Daraus folgt βTz − Nz = β²z (`rowY_identity`).

### Nr. 9

1. **Bezeichnungen.**
   - `Ypts M` ist die Bildmenge von `aPt M` auf Y.
   - `fiberY M P` sind die Y-Stellen über P.
   - G P = `Gsp M f P` = span{h_s : s ∈ fiberY P}.
   - X P = `Xsp M f P` = (G P).map (h ↦ P²⊗h) ⊆ E, in V als `Xblk M f P` (Komap).

   Es gilt P₀ = 1, weil a₀ = 1 (`Ypts_zero`). Die Gleichung X P = span{z_s : s ∈ fiberY P} steht als `Xsp_eq_span`.
2. **G P.** G P ⊆ ker(g ↦ P^[2]·g) folgt aus der ersten Diagonalnullstelle. Dieser Kern hat Dimension 2, weil P₀ = 1. Für dim G P ≥ 1 zeige ich h_s ≠ 0 auf Y (`vals_ne_zero_Y`):
   - Sonst verschwände S an s.
   - Dann verschwänden auch K″ = K′ ⊕ K^Ω (s ∉ Ω) und b₀K′ an s.
   - Das widerspricht K″ + b₀K′ = F⁴⁴.
3. **Spann.** Ein Funktional, das auf allen X P verschwindet, hat eine Zeilenauswertung in K′ ∩ K^Ω = 0 (`iSup_Xblk`).
4. **Unabhängigkeit** (`exists_fiber_functional`, `iSupIndep_Xblk`).
   - Sei v die Zeilenauswertung von φ und χ der Faserindikator von (P₁, P₂).
   - K″ ist ein 𝒜-Modul (`zero_d_isAModule`), also liegt χv in K″ (`fiberInd_mul_mem`).
   - Zerlege χv = w + ω mit w ∈ K′ und ω ∈ K^Ω. Dann ist w die Zeilenauswertung eines ψ.
   - Dieses ψ stimmt auf X P mit φ überein und verschwindet auf allen anderen Blöcken.
   - Daraus folgt die Disjunktheit. Mit `isInternal_submodule_iff_iSupIndep_and_iSup_eq_top` erhält man `DirectSum.IsInternal`.
5. **T und N erhalten X P** (`fiber_vanish_TN`, `rowTN_mem_Xblk`).
   - Sei K″|_Y = `KprY M` die Einschränkung von K′ auf Y. Dann gilt K^Y ≤ K″|_Y + b₀K″|_Y (`KOn_Y_le`), dim K″|_Y = 17 (`finrank_KprY`) und |Y| = 34.
   - `K327.split_operators` liefert daraus: Aus m′, m″ ∈ K″|_Y und b₀m′ = m″ folgt m′ = m″ = 0 (`KprY_split_unique`).
   - Seien m, τ′, ν′ die Y-Einschränkungen der Zeilenauswertungen von φ, φ∘T und φ∘N. Nach Nr. 8 gilt b₀²m = b₀τ′ − ν′.
   - Verschwindet φ auf X P, so ist χm = 0, also b₀(χτ′) = χν′. K″|_Y ist χ-stabil, daher gilt χτ′ = χν′ = 0.
   - Folglich verschwinden φ∘T und φ∘N auf X P. Mit `Submodule.exists_le_ker_of_notMem` folgt TX P ⊆ X P und NX P ⊆ X P.
6. **Eigenbasis** (`eigVec_linearIndependent`, `companion_eigVec`, `eigenBasis`).
   - Sei Σ g_s(z_s, β_s z_s) = 0. Dann gilt Σ g_s v(s) = 0 und Σ g_s β_s v(s) = 0 für alle v ∈ K′.
   - Jeder Einheitsvektor e_{s₀} mit s₀ ∈ Y liegt in K″|_Y + b₀K″|_Y. Daraus folgt g_{s₀} = 0.
   - Wegen |Y| = 34 = dim(V × V) sind die Vektoren eine Basis.
   - Die Eigenwertgleichung Nz + βTz = β²z folgt aus Nr. 8 und Charakteristik 2.
   - Ob Werte β mehrfach vorkommen, spielt nirgends eine Rolle.

## Neue Definitionen

```lean
-- any field K
abbrev Ten3 (K) := Fin 3 → Fin 3 → Fin 3 → K          -- E = A ⊗ A ⊗ B₀
abbrev Ten2 (K) := Fin 3 → Fin 3 → K                  -- W = A ⊗ B₀
def tens (x : Fin 3 → K) (w : Ten2 K) : Ten3 K        -- (x ⊗ w) i j l = x i * w j l
def tens2 (x h : Fin 3 → K) : Ten2 K                  -- (x ⊗ h) j l = x j * h l
def pureSq (x h : Fin 3 → K) : Ten3 K := tens x (tens2 x h)
def quotMap : Ten3 K →ₗ[K] (Fin 3 → Fin 3 → K) × K   -- (k,l) ↦ u_{k+1,k+2,l} − u_{k+2,k+1,l}; trace
def rowSpace (K) : Submodule K (Ten3 K) := LinearMap.ker quotMap
def quotSec : (Fin 3 → Fin 3 → K) × K → Ten3 K       -- a section of quotMap
def pairB : Ten3 K →ₗ[K] Ten3 K →ₗ[K] K              -- ⟪c, u⟫ = Σ c_{ijl} u_{ijl}
def unit3 (i j l) : Ten3 K
def pencil (T N : Module.End K V) (x y : K) : Module.End K V := x^2 • 1 + (x*y) • T + y^2 • N
def companion (T N : Module.End K V) : Module.End K (V × V)  -- (u, w) ↦ (w, N u + T w)
def sqTens (P : Fin 3 → K) : (Fin 3 → K) →ₗ[K] Ten3 K -- h ↦ P² ⊗ h
def dotL (v : Fin 3 → K) : (Fin 3 → K) →ₗ[K] K       -- g ↦ v ⬝ᵥ g

-- any field K, any m, r
def rowQ (M) (f) (s) : Ten2 K := tens2 (aPt M s) (vals M f s)
def rowZ (M) (f) (s) : Ten3 K := tens (aPt M s) (rowQ M f s)
def rowP (M) (f) (s) : Ten2 K                         -- (j,l) ↦ π(a_j f_l)(s) (0 if a_j f_l ∉ J)
def rowTZ (M) (f) (s) : Ten3 K := tens (bPt M s) (rowQ M f s) + tens (aPt M s) (rowP M f s)
def rowNZ (M) (f) (s) : Ten3 K := tens (bPt M s) (rowP M f s)
def xOf (M) (f) (c : Ten3 K) : Fin 3 → Fin 3 → H M  -- x_{ij} = Σ_l c_{ijl} f_l
def evC (M) (f) : Ten3 K →ₗ[K] (Fin r → K)           -- c ↦ (⟪c, z_s⟫)_s
def Ypts (M) : Finset (Fin 3 → K)                     -- a-points of Y
def fiberY (M) (P) : Finset (Fin r)                   -- Y-sites over P
def Gsp (M) (f) (P) : Submodule K (Fin 3 → K)         -- span {h_s : s ∈ fiberY P}
def Xsp (M) (f) (P) : Submodule K (Ten3 K) := (Gsp M f P).map (sqTens P)

-- k, M : BilinearAlgorithm (RatFunc k) 3 2 9 44
def rowEvalL (hf) : Module.Dual F (rowSpace F) →ₗ[F] (Fin 44 → F)
def rowEval (hA) (hf) : Module.Dual F (rowSpace F) ≃ₗ[F] subP1 M (J M)   -- [CharP k 2]
def rowT (hA) (hf) : Module.End F (rowSpace F)                          -- [CharP k 2]
def rowN (hA) (hf) : Module.End F (rowSpace F)                          -- [CharP k 2]
structure RowModel (hf : DiagWitness M f)
def rowModel (hA) (hf) : RowModel hf
def Xblk (M) (f) (P) : Submodule F (rowSpace F) := (Xsp M f P).comap (rowSpace F).subtype
def KprY (M) : Submodule F (Fin 44 → F) := (Kprime M).map (onSet (Yset M))
def eigVec (hf) (s : Yset M) : rowSpace F × rowSpace F    -- (z_s, b₀(s) • z_s)
def eigenBasis (hA) (hf) : Basis (Yset M) F (rowSpace F × rowSpace F)   -- [CharP k 2]
structure BlockModel {hf} (R : RowModel hf) : Prop
```

## Hauptsätze

Alle folgenden Sätze stehen unter `variable [CharP k 2]`.

```lean
structure RowModel (hf : DiagWitness M f) where
  T : Module.End F (rowSpace F)
  N : Module.End F (rowSpace F)
  rowEval : Module.Dual F (rowSpace F) ≃ₗ[F] subP1 M (J M)
  rowEval_apply : ∀ φ s, (rowEval φ : Fin 44 → F) s = φ ⟨rowZ M f s, rowZ_mem hf s⟩
  T_rowZ : ∀ s, (T ⟨rowZ M f s, rowZ_mem hf s⟩ : Ten3 F) =
    tens (bPt M s) (rowQ M f s) + tens (aPt M s) (rowP M f s)
  N_rowZ : ∀ s, (N ⟨rowZ M f s, rowZ_mem hf s⟩ : Ten3 F) = tens (bPt M s) (rowP M f s)
  rowZ_omega : ∀ t ∈ Om M, rowZ M f t = lam hf t • pureSq (aPt M t) (sqVec (normal M t))
  pencil_omega : ∀ (x : F), ∀ t ∈ Om M, (pencil T N x 1 ⟨rowZ M f t, rowZ_mem hf t⟩ : Ten3 F) =
    lam hf t • pureSq (x • aPt M t + bPt M t) (sqVec (normal M t))

theorem row_model (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (rowSpace F) = 17 ∧ (∀ s, rowZ M f s ∈ rowSpace F) ∧
      Submodule.span F (Set.range (rowZ M f)) = rowSpace F ∧ Nonempty (RowModel hf)

theorem exists_row_model (hA : CaseA alg M) :
    ∃ (f : Fin 3 → H M) (hf : DiagWitness M f), Nonempty (RowModel hf)

structure BlockModel {hf : DiagWitness M f} (R : RowModel hf) : Prop where
  point_zero : ∀ P ∈ Ypts M, P 0 = 1
  X_eq : ∀ P, Xsp M f P = (Gsp M f P).map (sqTens P)
  X_le : ∀ P, Xsp M f P ≤ rowSpace F
  G_perp : ∀ P, ∀ g ∈ Gsp M f P, sqVec P ⬝ᵥ g = 0
  finrank_G : ∀ P ∈ Ypts M, 1 ≤ finrank F (Gsp M f P) ∧ finrank F (Gsp M f P) ≤ 2
  isInternal : DirectSum.IsInternal fun P : Ypts M => Xblk M f P.1
  T_mem : ∀ P ∈ Ypts M, ∀ x ∈ Xblk M f P, R.T x ∈ Xblk M f P
  N_mem : ∀ P ∈ Ypts M, ∀ x ∈ Xblk M f P, R.N x ∈ Xblk M f P
  eigenbasis : ∃ B : Basis (Yset M) F (rowSpace F × rowSpace F), ∀ s : Yset M,
    B s = ((⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F),
      bVec M 0 s • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F)) ∧
    companion R.T R.N (B s) = bVec M 0 s • B s

theorem block_model (hA : CaseA alg M) {hf : DiagWitness M f} (R : RowModel hf) : BlockModel R
```

`BlockModel` und die Sätze, die `Ypts M` als Indexmenge benutzen, stehen unter `open Classical in`.

## Weitere exportierte Sätze

```lean
-- any field K (Ten3, quotient coordinates, pairing)
theorem tens_apply / tens2_apply / pureSq_apply / quotMap_apply / pairB_apply   -- formulas
theorem mem_rowSpace : u ∈ rowSpace K ↔ (∀ i j l, u i j l = u j i l) ∧ u 0 0 0 + u 1 1 1 + u 2 2 2 = 0
theorem quotMap_quotSec (x) : quotMap (quotSec x) = x
theorem quotMap_surjective : Function.Surjective quotMap
theorem finrank_rowSpace : finrank K (rowSpace K) = 17
@[simp] theorem pairB_unit3 (i j l) (u) : pairB (unit3 i j l) u = u i j l
theorem eq_zero_of_pairB (h : ∀ c, pairB c u = 0) : u = 0
theorem mem_rowSpace_of_pairB (h : ∀ c, (∀ v ∈ rowSpace K, pairB c v = 0) → pairB c u = 0) :
    u ∈ rowSpace K
theorem exists_lift (z y : ι → E) (V) (hspan : span (range z) = V) (hy : ∀ s, y s ∈ V)
    (h : ∀ γ, ∑ s, γ s • z s = 0 → ∑ s, γ s • y s = 0) :
    ∃ T : V →ₗ[K] V, ∀ s (hs : z s ∈ V), (T ⟨z s, hs⟩ : E) = y s
theorem pencil_apply (T N) (x y) (v) : pencil T N x y v = x^2 • v + (x*y) • T v + y^2 • N v
theorem dual_eq_of_span (hS : ∀ u ∈ S, u ∈ W) (φ ψ) (h : φ = ψ on S) (x : W)
    (hx : (x : E) ∈ span S) : φ x = ψ x
theorem finrank_ker_dotL (v) (hv : v 0 = 1) : finrank K (ker (dotL v)) = 2
@[simp] theorem companion_apply (T N) (x) : companion T N x = (x.2, N x.1 + T x.2)

-- any field K, any m, r (dictionary between coefficient arrays and J³)
theorem rowZ_eq_pureSq : rowZ M f s = pureSq (aPt M s) (vals M f s)
theorem rowP_apply (hs : Scaled M) : rowP M f s j l = piJ M ⟨_, a_mul_H_mem_J M hs j (f l)⟩ s
theorem pairB_rowZ : pairB c (rowZ M f s) = (∑ i, aVec M i * jOf M (xOf M f c) i) s
theorem pairB_b_rowQ : pairB c (tens (bPt M s) (rowQ M f s)) = Theta M (jOf M (xOf M f c)) s
theorem pairB_a_rowP (hs) : pairB c (tens (aPt M s) (rowP M f s)) =
    (∑ i, aVec M i * piJ M ⟨jOf M (xOf M f c) i, _⟩) s
theorem pairB_b_rowP (hs) : pairB c (tens (bPt M s) (rowP M f s)) =
    (∑ i, bVec M i * piJ M ⟨jOf M (xOf M f c) i, _⟩) s
theorem piJ_jOf_xOf (hs) : piJ M ⟨jOf M (xOf M f c) i, _⟩ = ∑ j, ∑ l, c i j l • piJ M ⟨a_j f_l, _⟩
theorem coe_xOf / evC_apply / evC_eq / pairB_sum_smul
theorem Xsp_eq_span : Xsp M f P = span (rowZ M f '' fiberY M P)
theorem Gsp_le_ker (h : ∀ s, sqVec (aPt M s) ⬝ᵥ vals M f s = 0) : Gsp M f P ≤ ker (dotL (sqVec P))
theorem mem_fiberY / mem_Ypts / rowZ_mem_Xsp / sqTens_apply

-- k, M (without characteristic)
theorem rowZ_mem (hf) (s) : rowZ M f s ∈ rowSpace F
theorem syz_jOf (hs) (c) : jOf.. 0 + a₁ * jOf.. 1 + a₂ * jOf.. 2 = evC M f c
theorem jOf_xOf_mem_J30 (hs) (hc : evC M f c = 0) : jOf M (xOf M f c) ∈ J30 M
theorem finrank_S (hA) : finrank F (subP1 M (J M)) = 17
theorem rowEvalL_pairB (hf) (c) : rowEvalL hf ((pairB c).comp (rowSpace F).subtype) = evC M f c
theorem rowZ_omega (hf) (ht : t ∈ Om M) : rowZ M f t = lam hf t • pureSq (aPt M t) (sqVec (normal M t))
theorem bPt_Y (hs) (ht : t ∈ Yset M) : bPt M t = bVec M 0 t • aPt M t
theorem rowP_Y (hA) (ht : t ∈ Yset M) : rowP M f t = tens2 (aPt M t) (fun l => piN M (f l) t)
theorem rowY_identity (hA) (ht : t ∈ Yset M) :
    bVec M 0 t • rowTZ M f t - rowNZ M f t = (bVec M 0 t) ^ 2 • rowZ M f t
theorem aPt_zero / Ypts_zero / not_mem_Om_of_Y / mem_Y_of_not_Om / pointOf_eq_iff
theorem Xsp_le (hf) : Xsp M f P ≤ rowSpace F
theorem rowZ_mem_Xblk / dual_eq_on_Xblk
theorem onSet_Y_Kpp (hA) (hu : u ∈ Kpp M) : onSet (Yset M) u ∈ KprY M
theorem fiberInd_mul_KprY (hA) (ξ) (hx : x ∈ KprY M) : fiberInd (aVec M 1) (aVec M 2) ξ * x ∈ KprY M
theorem KOn_Y_le (hA) : KOn (Yset M) ≤ KprY M ⊔ (KprY M).map (mulLeft (bVec M 0))
theorem finrank_KprY (hA) : finrank F (KprY M) = 17
theorem KprY_split_unique (hA) (h1 : m' ∈ KprY M) (h2 : m'' ∈ KprY M)
    (h : bVec M 0 * m' - m'' = 0) : m' = 0 ∧ m'' = 0
theorem Yset_nonempty (hA) : Nonempty (Yset M)

-- k, M; [CharP k 2]
theorem exists_xOf (hA) (hf) (X : Fin 3 → Fin 3 → H M) : ∃ c, xOf M f c = X
theorem range_evC (hA) (hf) : range (evC M f) = subP1 M (J M)
theorem span_rowZ (hA) (hf) : span F (range (rowZ M f)) = rowSpace F
theorem rowEvalL_injective / range_rowEvalL
@[simp] theorem rowEval_apply (hA) (hf) (φ) (s) : (rowEval hA hf φ : _) s = φ ⟨rowZ M f s, _⟩
theorem rowEval_mem (hA) (hf) (φ) : (fun s => φ ⟨rowZ M f s, _⟩) ∈ subP1 M (J M)
theorem exists_rowEval_eq (hA) (hf) (hv : v ∈ subP1 M (J M)) : ∃ φ, ∀ s, φ ⟨rowZ M f s, _⟩ = v s
theorem pairB_rowTZ_rowNZ_of_evC (hA) (hc : evC M f c = 0) (s) :
    pairB c (rowTZ M f s) = 0 ∧ pairB c (rowNZ M f s) = 0
theorem rowTZ_mem / rowNZ_mem (hA) (hf) (s)
theorem brent_pi_mem (hA) (i) (j : J M) :
    aVec M i * piJ M j + bVec M i * j ∈ Kprime M ∧ bVec M i * piJ M j ∈ Kprime M
theorem pairB_rowTZ_mem_S / rowTZ_rowNZ_relations / exists_rowT / exists_rowN
theorem rowT_rowZ (hA) (hf) (s) : (rowT hA hf ⟨rowZ M f s, _⟩ : Ten3 F) = rowTZ M f s
theorem rowN_rowZ (hA) (hf) (s) : (rowN hA hf ⟨rowZ M f s, _⟩ : Ten3 F) = rowNZ M f s
theorem rowEnd_ext (hA) (hf) (h : ∀ s, A ⟨rowZ M f s, _⟩ = B ⟨rowZ M f s, _⟩) : A = B
theorem RowModel.T_eq (hA) (R : RowModel hf) : R.T = rowT hA hf      -- likewise N_eq
theorem rowP_omega (hA) (ht : t ∈ Om M) : rowP M f t = tens2 (bPt M t) (vals M f t)
theorem rowTZ_omega (hA) (ht) : rowTZ M f t = tens (bPt M t) (tens2 (aPt M t) (vals M f t)) +
    tens (aPt M t) (tens2 (bPt M t) (vals M f t))
theorem rowNZ_omega (hA) (ht) : rowNZ M f t = pureSq (bPt M t) (vals M f t)
theorem pencil_rowZ_omega (hA) (hf) (x) (ht) :
    (pencil (rowT hA hf) (rowN hA hf) x 1 ⟨rowZ M f t, _⟩ : Ten3 F) =
      lam hf t • pureSq (x • aPt M t + bPt M t) (sqVec (normal M t))
theorem vals_ne_zero_Y (hA) (hf) (hs : s ∈ Yset M) : vals M f s ≠ 0
theorem Gsp_props (hA) (hf) (hP : P ∈ Ypts M) :
    (∀ g ∈ Gsp M f P, sqVec P ⬝ᵥ g = 0) ∧ 1 ≤ finrank F (Gsp M f P) ∧ finrank F (Gsp M f P) ≤ 2
theorem exists_fiber_functional (hA) (hf) (φ) (hP : P 0 = 1) :
    ∃ ψ, ∀ s ∈ Yset M, ψ ⟨rowZ M f s, _⟩ = if aPt M s = P then φ ⟨rowZ M f s, _⟩ else 0
theorem iSup_Xblk / iSupIndep_Xblk / isInternal_Xblk (hA) (hf)
theorem rowEval_onSet_mem / rowY_identity_V
theorem fiber_vanish_TN (hA) (hf) (hP : P 0 = 1) (φ) (hφ : φ = 0 at z_s, s ∈ fiberY M P) :
    ∀ s ∈ fiberY M P, φ (rowT hA hf ⟨rowZ M f s, _⟩) = 0 ∧ φ (rowN hA hf ⟨rowZ M f s, _⟩) = 0
theorem rowTN_mem_Xblk (hA) (hf) (hP : P 0 = 1) (hx : x ∈ Xblk M f P) :
    rowT hA hf x ∈ Xblk M f P ∧ rowN hA hf x ∈ Xblk M f P
theorem eigVec_linearIndependent (hA) (hf) : LinearIndependent F (eigVec hf)
theorem companion_eigVec (hA) (hf) (s) :
    companion (rowT hA hf) (rowN hA hf) (eigVec hf s) = bVec M 0 s • eigVec hf s
@[simp] theorem coe_eigenBasis (hA) (hf) : ⇑(eigenBasis hA hf) = eigVec hf
```

Mit `_` sind Zugehörigkeitsbeweise gekürzt, mit `/` mehrere Sätze gleicher Art. Die Datei enthält die vollen Köpfe.

## Abweichungen vom Bauplan

- **Köpfe mit `hf`.** Der Bauplan schreibt `row_model (hA) : Nonempty (RowModel M)`. In Lean hängen z_s = a_s²⊗h_s und λ von der gewählten H-Basis f ab, also vom Zeugen `hf : DiagWitness M f`.
  - Deshalb heißt der Kopf `row_model (hA) (hf)`. Er enthält zusätzlich dim V = 17, z_s ∈ V und span z = V.
  - Die Form des Bauplans ohne fest gewähltes f steht als `exists_row_model hA : ∃ f hf, Nonempty (RowModel hf)`.
- **Was `RowModel` als Feld trägt.**
  - V, q, z und p sind feste Definitionen (`rowSpace F`, `rowQ`, `rowZ`, `rowP`), keine Felder. Die Gleichung z = a⊗q gilt per Definition.
  - Felder sind T, N, die Zeilenauswertung und die Gleichungen. Je zwei `RowModel` haben dieselben T und N (`RowModel.T_eq`, `RowModel.N_eq`).
  - dim V = 17 steht in `row_model` und als `finrank_rowSpace`.
- **Γ² als symmetrische Arrays im vollen 27-Raum.** Der Bauplan schlägt symmetrische Arrays mit sechs freien Einträgen vor. Ich habe V als Unterraum von E = A⊗A⊗B₀ (`Ten3 F`) modelliert: symmetrisch in den ersten beiden Indizes, Spur null.
  - So sind a⊗q, b⊗q, b⊗p und der Quotient E/V ohne Umrechnung verfügbar.
  - Paket F′ braucht diese Formen, Nr. 18 spricht vom Quotienten des vollen 27-Raums.
  - Die Spur ist u₀₀₀ + u₁₁₁ + u₂₂₂, wie in der Prosa (Σᵢ u_{ii,i}).
- **p und Vorzeichen.** p_s ist an allen 44 Stellen durch (p_s)_{jl} = π(a_j f_l)(s) definiert.
  - Auf Ω liefert Paket A π(aᵢh) = −bᵢh. Erst in Charakteristik 2 gilt p = b⊗h, wie in der Prosa (`rowP_omega`).
  - Auch die Wohldefiniertheit von T braucht Charakteristik 2: Die Brent-Gruppe liefert a·π(j) − b·j ∈ K′, gebraucht wird a·π(j) + b·j.
- **Büschel.** `pencil T N x y = x² • 1 + (x*y) • T + y² • N` ist allgemein definiert. Der Bauplankopf `pencil x 1 (z L) = λ L • pureSq (x • a L + b L) (ν L)` steht mit Koerzion nach `Ten3 F` da (`pencil_rowZ_omega`, Feld `pencil_omega`).
  - Es gilt ν = `sqVec (normal M t)` = n^[2], und λ ist `lam hf` aus Paket C.
  - „Auf Ω“ heißt `∀ t ∈ Om M`.
- **`block_model`.** Der Bauplan schreibt `block_model (h : RowModel M) (hsplit) (hπ) : Nonempty (Blocks h)`. Mein Kopf ist `block_model (hA) (R : RowModel hf) : BlockModel R`.
  - `BlockModel` ist eine Prop-Struktur, weil keines ihrer Felder Daten trägt. Die Basis steht als Existenzaussage im Feld `eigenbasis`, konkret als `eigenBasis hA hf`.
  - Statt `hsplit` und `hπ` nimmt der Satz `hA`. Beide folgen daraus (`frame_split hA`, `pi_on_parts hA`), zusätzlich werden `zero_d_isAModule` und `brent_groups_gen` gebraucht.
- **Indexmenge der Blöcke.** Die Blöcke laufen über die Finset `Ypts M` der a-Punkte von Y, als Subtyp. P₀ = 1 ist das Feld `point_zero`.
  - X P = P²⊗G P steht als `Xsp M f P = (Gsp M f P).map (sqTens P)` in E.
  - Die innere direkte Summe ist über `Xblk M f P = (Xsp M f P).comap (rowSpace F).subtype` formuliert, als `DirectSum.IsInternal`.
  - G P ≤ (P^[2])^⊥ heißt `sqVec P ⬝ᵥ g = 0`. 1 ≤ dim G P ≤ 2 gilt für P ∈ `Ypts M`.
- **Begleitmatrix.** `companion T N (u, w) = (w, N u + T w)` entspricht der Matrix (0 I; N T) der Prosa.
  - Die Eigenwertgleichung braucht Charakteristik 2.
  - Charakteristikfrei gilt βTz − Nz = β²z (`rowY_identity`, `rowY_identity_V`).
  - Die Basis ist durch `Yset M` (als Typ) indiziert, mit Wert (z_s, b₀(s)·z_s).
- **Mehrfache β.** Weder die Unabhängigkeit noch die Blockinvarianz benutzen verschiedene β. Gebraucht wird nur K^Y = K″|_Y ⊕ b₀K″|_Y, und das gilt global.
- **Bauweg.** Der Bauplan schlägt vor, die Eigenbasis faserweise aus der dualen Auswertung von W ⊕ βW zu konstruieren. Ich habe global gearbeitet: Unabhängigkeit über K^Y = K″|_Y ⊕ b₀K″|_Y, Blockinvarianz über die Eindeutigkeit in `K327.split_operators` zusammen mit den Faserindikatoren.
- **Umfang.** Die Dateien sind mit 838 und 654 Zeilen länger als die geschätzten 360–600 Zeilen. Gründe sind das allgemeine Lift-Lemma, das Wörterbuch Koeffizienten ↔ J³ und die `#print axioms`-Zeilen.
- **Keine Abschwächung.** Keine Aussage wurde abgeschwächt. Dazugekommen sind dim V = 17 im Kopf, die Eindeutigkeit von T und N und die explizite Basis.

## Build

Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Mathlib laut `lean/lake-manifest.json`. Die Toolchain habe ich wie in den Berichten A bis C eingerichtet:

- `elan` über `elan-init.sh` von `raw.githubusercontent.com`;
- `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4`, mit dem Python-Paket `zstandard` entpackt;
- eingebunden mit `elan toolchain link` und `elan override set`. Der Override liegt in `~/.elan`, außerhalb des Repos.

`lake exe cache get` meldete einen abgelehnten Zugriff des Proxys auf `reservoir.lean-lang.org`. Der Cache wurde trotzdem vollständig geladen: 9117 Dateien entpackt.

Für die Läufe habe ich diese Dateien nach `lean/YangBounds/` kopiert:

- `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean`
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean`
- `erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean`
- `erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean`
- `erkundung/steigung-150-31/lean/paket-a9-d/RigidRowD.lean`
- `erkundung/steigung-150-31/lean/paket-a9-d/RigidBlockD.lean`

Die Kopien der beiden neuen Dateien waren vor dem letzten Lauf bytegleich mit der Quelle (`cmp`). Nach den Läufen habe ich die sechs Kopien und ihre Bauprodukte unter `lean/.lake/build` gelöscht. `git status` zeigt unter `lean/` keine Änderung, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exitcode 0.

Befehle aus `lean/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | 0 | 1 min 14 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC` (Vorbau, ohne neue Module) | 0 | 4 min 19 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD` (letzte Fassung, beide neuen Module frisch) | 0 | 24,8 s (RigidRowD 12 s, RigidBlockD 9,1 s) |
| `lake env lean YangBounds/RigidRowD.lean` (letzte Fassung) | 0 | 11,6 s |
| `lake env lean YangBounds/RigidBlockD.lean` (letzte Fassung) | 0 | 8,6 s |

Paket-Befehl:

```
cd lean
lake exe cache get
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD
```

Zwischenläufe, in Reihenfolge:

1. **Allgemeiner Teil** (Tensoren, `rowSpace`, `quotMap`, `pairB`, `exists_lift`), als Skizze außerhalb des Repos mit `import Mathlib`:
   - Exitcode 1: `mem_rowSpace` (zu starkes `simp`), `pairB_unit3` (`ite` als Funktion) und `exists_lift` (`mkQ` vor `liftQ_apply`).
   - Exitcode 0.
2. **`lake env lean YangBounds/RigidRowD.lean`:**
   - Exitcode 1. Getroffen waren:
     - eine Summenkoerzion in `piJ_jOf_xOf`;
     - die Richtung von `frame_dims.1`;
     - `sub_eq_zero` in `rowEnd_ext`;
     - ein `change` im Büschel-Lemma;
     - der Name `piN` (fehlendes `open R328 (piN)`).
   - Exitcode 1: Reihenfolge von `simp` und `rowT_rowZ` im Büschel-Lemma.
   - Exitcode 0 mit fünf Hinweisen des Linters auf ungenutztes `[CharP k 2]`. Behoben mit `omit … in`.
   - Exitcode 0 ohne Warnung.
3. **`lake env lean YangBounds/RigidBlockD.lean`:**
   - Exitcode 1. Getroffen waren:
     - fehlende `Decidable`-Instanzen, behoben mit `open Classical in`;
     - der mehrdeutige Name `onSet_of_mem_KOn` (`K327` und `Slope.Brent`);
     - der Faserindikator in `fiber_vanish_TN`;
     - `simp` in `eigVec_linearIndependent`;
     - die Instanz `Nonempty (Yset M)` für `basisOfLinearIndependentOfCardEqFinrank`.
   - Exitcode 1: ein `rw` unter einer `Decidable`-Instanz in `exists_fiber_functional`, ersetzt durch `simp only`.
   - Exitcode 0 mit Warnungen: veraltete Namen `if_pos` und `if_neg`, ersetzt durch `ite_eq_left` und `ite_eq_right`, und der ungenutzte Parameter `hf` in `Xblk`. `Xblk` nimmt jetzt `M f` statt `hf`.
   - Exitcode 0 ohne Warnung.

Danach kamen die `#print axioms` dazu. Es folgten der Lauf mit `lake build` und die Einzelläufe der Tabelle.

Die Ausgaben zu beiden neuen Modulen enthalten keine Warnung und keinen Fehler. Die Dateien setzen wie die Pakete B und C `set_option linter.unusedSimpArgs false`. Eine Durchsuchung beider Dateien nach `sorry`, `admit`, `native_decide`, `opaque` und `axiom` fand nur die Zeilen mit `#print axioms`.

## Axiomausgabe

Ausgabe von `lake env lean YangBounds/RigidRowD.lean` und `lake env lean YangBounds/RigidBlockD.lean`, letzte Fassung, in Dateireihenfolge. Die Zeilen mit `[propext, Quot.sound]` gehören zu Sätzen, die definitionsgemäß gelten. Sie nennen nur zwei der drei erlaubten Axiome.

```
'YangBounds.Rigid.tens_apply' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.tens2_apply' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.pureSq_apply' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.quotMap_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_rowSpace' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quotMap_quotSec' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quotMap_surjective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_rowSpace' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_unit3' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.eq_zero_of_pairB' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_rowSpace_of_pairB' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pencil_apply' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.rowZ_eq_pureSq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowP_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.coe_xOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_rowZ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_b_rowQ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.piJ_jOf_xOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_a_rowP' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_b_rowP' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.evC_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.evC_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_sum_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.dual_eq_of_span' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.rowZ_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.syz_jOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_xOf_mem_J30' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_xOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_S' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.range_evC' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.span_rowZ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEvalL_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEvalL_pairB' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.range_rowEvalL' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEval_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEval_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_rowEval_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_rowTZ_rowNZ_of_evC' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowTZ_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowNZ_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.brent_pi_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pairB_rowTZ_mem_S' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowTZ_rowNZ_relations' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_rowT' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_rowN' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowT_rowZ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowN_rowZ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEnd_ext' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowP_omega' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowZ_omega' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowTZ_omega' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowNZ_omega' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pencil_rowZ_omega' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.bPt_Y' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowP_Y' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowY_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.RowModel.T_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.RowModel.N_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.row_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_row_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_fiberY' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_Ypts' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.sqTens_apply' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.Xsp_eq_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowZ_mem_Xsp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Gsp_le_ker' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_ker_dotL' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.companion_apply' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.aPt_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Ypts_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.not_mem_Om_of_Y' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_Y_of_not_Om' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pointOf_eq_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Xsp_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowZ_mem_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.dual_eq_on_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.vals_ne_zero_Y' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Gsp_props' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_fiber_functional' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.iSup_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.iSupIndep_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.isInternal_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.onSet_Y_Kpp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.fiberInd_mul_KprY' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.KOn_Y_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_KprY' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.KprY_split_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEval_onSet_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowY_identity_V' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.fiber_vanish_TN' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowTN_mem_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.eigVec_linearIndependent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.companion_eigVec' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Yset_nonempty' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.coe_eigenBasis' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.block_model' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
382282cbc70ece6918b076f431604ba5f62f342470a65cfa18ff77ea584da602  erkundung/steigung-150-31/lean/paket-a9-d/RigidRowD.lean
247524986eda9da06e076b231f14708d76e43928e867fa6943242ea426807938  erkundung/steigung-150-31/lean/paket-a9-d/RigidBlockD.lean
2f7fd545c5892dcb97ef2d3bdf27ef9b763faa9468e225955275193550fc3562  erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean
f09d6c7fd0a27d2ff0d1a6a2402492818ee822925f86e14bd9550aa4c50068d6  erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean
d9ee57c93f3881ea53b64aa183ebf33c3ffe79feb3d91768ecf7f4ca290ed82b  erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean
ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe  erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean
```

## Hinweise für Paket E (Nr. 10–12)

- **Import:** `import YangBounds.RigidBlockD` und `open YangBounds.Rigid`. Für einen Bau müssen P11 und die Pakete A bis D mitkopiert werden. Die Modulliste nennt sie in Bauordnung.
- **Einstieg** unter `[CharP k 2]`:

  ```lean
  obtain ⟨f, hf⟩ := diagonal_witness hA
  let R := rowModel hA hf
  have hB := block_model hA R
  ```

  Man kann auch direkt mit `rowT hA hf`, `rowN hA hf` und `rowEval hA hf` arbeiten. `RowModel.T_eq` und `RowModel.N_eq` führen jedes `RowModel` darauf zurück.
- **π₀ und Aₙ:** Beide sind nicht definiert.
  - π₀ kontrahiert den ersten Faktor mit dem 0-ten Koordinatenfunktional, also u ↦ (u 0 : Ten2 F), eingeschränkt auf V.
  - Aₙ wirkt auf X P durch n(P). Man kann es über `isInternal_Xblk` blockweise definieren.
  - Alternativ liefert `exists_fiber_functional` die zugehörigen dualen Projektionen.
  - Wegen P₀ = 1 (`Ypts_zero`) ist π₀ auf jedem X P die Abbildung P²⊗g ↦ P⊗g.
- **Wörterbuch:** `pairB_rowZ`, `pairB_b_rowQ`, `pairB_a_rowP` und `pairB_b_rowP` übersetzen Koeffizientenarrays in Tripel j ∈ J³. Mit `exists_xOf` entsteht jedes j ∈ J³. Für Nr. 12 („gemeinsamer Annihilator der (Aᵢ − aᵢI)z mit J identifizieren“) ist das der Weg von Funktionalen auf E zu J.
- **Zeilendualität:** `rowEval`, `rowEval_apply`, `exists_rowEval_eq`, `rowEval_mem` und `span_rowZ`. Ein Funktional auf V ist durch seine Werte an den z_s bestimmt (`dual_eq_of_span`), ebenso ein Endomorphismus (`rowEnd_ext`).
- **K″|_Y:** `KprY`, `KOn_Y_le`, `finrank_KprY`, `KprY_split_unique` und `fiberInd_mul_KprY` sind die Zerlegung K^Y = K″|_Y ⊕ b₀K″|_Y. Sie dürften für Nr. 13 und 14 nützlich sein.
- **Namen:** `onSet_mul` und `onSet_of_mem_KOn` gibt es in `K327` und in `Slope.Brent`; mit `K327.` qualifizieren. `pencil`, `companion`, `Ten3`, `tens` und `pairB` liegen in `YangBounds.Rigid`.
- **Allgemeinheit:**
  - Die Tensoren, `rowSpace`, `quotMap`, `pairB`, `exists_lift`, `pencil`, `companion`, `dual_eq_of_span`, `dotL` und `sqTens` gelten über jedem Körper.
  - `rowQ`, `rowZ`, `rowP`, `rowTZ`, `rowNZ`, `xOf`, `evC`, `Ypts`, `fiberY`, `Gsp`, `Xsp` und die `pairB_*`-Sätze gelten für beliebige K, m und r.

## Hinweise für Paket F′ (Quotientenbasis G2a und Q2)

- **z, Tz und Nz auf Ω:**
  - z: `rowZ_omega hf ht : rowZ M f t = lam hf t • pureSq (aPt M t) (sqVec (normal M t))`.
  - Tz: `rowT_rowZ` zusammen mit `rowTZ_omega hA ht`, also l_L = Tz_L = b⊗a⊗h + a⊗b⊗h.
  - Nz: `rowN_rowZ` zusammen mit `rowNZ_omega hA ht`, also Nz = b²⊗h.
  - Dabei gelten h = `vals M f t` = λν (`vals_eq_lam`), q = `rowQ` = a⊗h und p = b⊗h (`rowP_omega`).
- **Zeilenauswertung:** `rowEval hA hf : Module.Dual F (rowSpace F) ≃ₗ[F] subP1 M (J M)` mit `rowEval_apply`. Die Umkehrung gibt `exists_rowEval_eq`.
- **Quotient E/V:**
  - `quotMap` hat Kern V (Definition von `rowSpace`) und ist surjektiv (`quotMap_surjective`, Schnitt `quotSec`). Damit hat E/V die zehn Koordinaten des Bauplans.
  - Koordinate (k, l) ist u_{k+1,k+2,l} − u_{k+2,k+1,l}. Für k = 0, 1, 2 sind das die Paare (1,2), (2,0), (0,1). Die zehnte Koordinate ist die Spur.
- **Erwartung für b⊗q (nicht formalisiert).** Für `tens (bPt M t) (rowQ M f t)` auf Ω erwarte ich:
  - die antisymmetrischen Koordinaten (b_{k+1}a_{k+2} − b_{k+2}a_{k+1})h_l = −n_k h_l, in Charakteristik 2 also λ n_k n_l²;
  - als Spur λ Σ aᵢbᵢnᵢ² = λ n₀n₁n₂, das ist `theta_diag_lam` aus Paket C.

  Das sind die zehn Kubikmonome von Paket C (`cubIdx`, `theta_cubArg_lam`).
- **Paarung:** `mem_rowSpace_of_pairB` und `pairB_unit3` testen die Zugehörigkeit zu V über Koeffizientenarrays.

## Was offen bleibt

In den Zeilen 8 und 9 ist kein Kopf offen. An Paket E und allen späteren Paketen habe ich nicht gearbeitet.
