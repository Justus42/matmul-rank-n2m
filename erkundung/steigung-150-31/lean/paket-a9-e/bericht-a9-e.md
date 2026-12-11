Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket E des Lean-Bauplans für ⟨3,2,9⟩ (Wegdatei Nr. 10–12)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-e.md`. Basis ist `main` bei Commit `d852b52`. Ich habe keine Subagenten und keine Fremdmodelle benutzt.

## Was ich gelesen habe

Außer `CLAUDE.md` und dem Auftrag habe ich nur die Leseliste gelesen:

- **Bauplan** `codex-astra-a9-lean-bauplan.md`: ganz, mit Schwerpunkt auf den Zeilen 10–12 und Zeile E der Pakettabelle.
- **Wegdatei** `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: ganz, gebraucht habe ich Nr. 10–12.
- **Lesenotiz** `pruefung-chatgpt-q2-und-reduzibel.md`: Abschnitt A₉.
- **Pakete A bis D:** die Lean-Dateien und die Berichte, vor allem die Hinweise für Paket E in `bericht-a9-d.md`. Von `RigidNormalC.lean` und `RigidWitnessB.lean` habe ich die Köpfe ganz und die Beweise nur stellenweise gelesen.

Die Stellen `Fam3K3:54` und `FamBasics:120` brauchte ich nicht (siehe Abweichungen). Für Namen und Köpfe habe ich kurz diese Bestandsstellen angesehen:

- `FamDefs:40–50` (`V0`, `subP1`);
- `FamBasics:25–45` (`scaled_basics_gen`);
- `S4BedingterAusschluss:359` (`cVec`);
- `K327SatzG:72` (`satzG_mem_Yset`);
- die Mathlib-Lemmata zu `DirectSum.IsInternal`, `Submodule.iSup_induction`, `dualAnnihilator` und zum Kreuzprodukt.

Die Prosaquellen der Wegdatei (UB, B, G) standen nicht auf der Leseliste. Den Beweisweg von Nr. 10–12 habe ich aus den Zeilen des Bauplans und den Paketen A bis D selbst ausgeschrieben.

## Ergebnis in Kürze

Neu sind drei Dateien unter `erkundung/steigung-150-31/lean/paket-a9-e/`, alle im Namensraum `YangBounds.Rigid`:

| Datei | Modul | Inhalt | importiert | Zeilen |
| --- | --- | --- | --- | ---: |
| `RigidCubicE.lean` | `YangBounds.RigidCubicE` | Nr. 11 | `RigidNormalC` (Paket C) | 259 |
| `RigidContractE.lean` | `YangBounds.RigidContractE` | Nr. 10 | `RigidBlockD` (Paket D) | 421 |
| `RigidLiftE.lean` | `YangBounds.RigidLiftE` | Nr. 12 | `RigidContractE`, `RigidCubicE` | 178 |

Die Zeilenzahlen enthalten die `#print axioms`-Zeilen. Die Pakete A bis D sind unverändert.

- Alle drei Köpfe schließen ohne `sorry`. Kein Kopf ist offen. Auch **u + dim D = 8** ist bewiesen (`finrank_pairSp_add_finrank_Dsp`).
- Jeder der 60 neuen Sätze hängt genau von `propext`, `Classical.choice` und `Quot.sound` ab.
- Die Modulliste `paket-a9-module.txt` hat vier neue Zeilen: einen Kommentar und drei Pfade.

Abkürzungen wie in den Berichten C und D: `F = RatFunc k`, `M : BilinearAlgorithm F 3 2 9 44`, `hA : CaseA alg M`, `hf : DiagWitness M f`. `H` steht für `S8.f0N`, `J` für `S4BedingterAusschluss.Jspace` und `S` für `subP1 M (J M)`. T und N sind `rowT hA hf` und `rowN hA hf` aus Paket D. Alle algorithmusbezogenen Hauptsätze verlangen `[CharP k 2]`.

## Beweisweg

### Nr. 10

1. **π₀ und V∞.** `contr n` kontrahiert den ersten Faktor von E = A⊗A⊗B₀ mit der Linearform n. `piRow n` ist die Einschränkung auf V, `pi0 = piRow e₀`.
   - π₀ ist über jedem Körper surjektiv. Der Schnitt `pi0Sec w` setzt u₀ⱼₗ = u_{j0l} = w_{jl}, u₁₁₁ = −w₀₀ und sonst null. Das Array ist symmetrisch in den ersten beiden Indizes und hat Spur null.
   - Der Rangsatz gibt dim V∞ = 17 − 9 = 8 (`finrank_Vinf`).
   - Die Algorithmusdaten werden dafür nicht gebraucht.
2. **B und D.** `Bmap T N x = (π₀x, π₀Tx, π₀Nx)`, `Dsp T N = ker B`. Es gilt D ⊆ V∞. Der Rangsatz für B auf V∞ gibt dim B(V∞) + dim D = 8 (`finrank_map_Vinf_add_finrank_Dsp`).
3. **A n.** `blockScalar h c` ist für eine innere direkte Summe X das Endomorphismus, der auf X i als Skalar c i wirkt. Er ist definiert als `toModule (c i • subtype) ∘ (coeLinearMap)⁻¹`.
   - `blockOp hA hf n` ist `blockScalar` zu `isInternal_Xblk` mit c P = n ⬝ᵥ P.
   - Auf X P gilt A n x = n(P)·x (`blockOp_of_mem`).
4. **Vertauschung und π n = π₀ ∘ A n.** T und N erhalten jeden Block (`rowTN_mem_Xblk`). Daher stimmen A n ∘ T und T ∘ A n auf jedem Block überein, ebenso für N. Weil die Blöcke V aufspannen, sind die Abbildungen gleich (`rowSpace_ext`).
   - Für x = P²⊗g ∈ X P gilt π_n x = n(P)·P⊗g. Wegen P₀ = 1 ist das n(P)·π₀x (`piRow_of_mem_Xblk`).
   - Daraus folgt π n = π₀ ∘ A n (`piRow_eq_pi0_comp`) und B(A n x) = (π_n x, π_n Tx, π_n Nx) (`Bmap_blockOp`).
5. **A(n_t) z_t ∈ D.** Es gilt z = a⊗q, Tz = b⊗q + a⊗p und Nz = b⊗p. Mit π_n(x⊗w) = (n·x)w und n·a = n·b = 0 für n = a×b verschwinden alle drei Komponenten.
   - Das gilt an jeder Stelle t, nicht nur auf Ω (`blockOp_normal_mem_Dsp`).
6. **Die Vektoren (Aᵢ − aᵢI)z_s** (`liftVec`). Mit a₀ = 1 gilt B z_s = (q, b₀q + p, b₀p) (`Bmap_rowZ`). Daraus folgt B((Aᵢ − aᵢI)z_s) = (0, cᵢq_s, cᵢp_s) mit cᵢ = bᵢ − aᵢb₀ (`Bmap_liftVec`).
   - Diese Rechnung gilt ebenfalls an jeder Stelle. Die erste Komponente ist null, also liegt der Vektor in V∞.
   - Auf Ω ist c₁ ≠ 0 oder c₂ ≠ 0, sonst läge t in Y (`exists_cVec_ne_zero`, über `scaled_basics_gen` und `satzG_mem_Yset`).
   - Daher ist cᵢ⁻¹(Aᵢ − aᵢI)z_L ∈ V∞ ein Urbild von (0, q_L, p_L) (`exists_Vinf_lift`).
7. **u + dim D ≤ 8.** Nach Schritt 6 gilt 0 × U′ ⊆ B(V∞), mit dim(0 × U′) = u. Zusammen mit Schritt 2 folgt u + dim D ≤ 8 (`finrank_pairSp_add_finrank_Dsp_le`).

### Nr. 11

1. **mulR₀.** `mulR M f c` ist (c₀X₀ + c₁X₁ + c₂X₂)·(f₀X₀² + f₁X₁² + f₂X₂²) in den zehn Kubikkoordinaten von `ev3` aus Paket B.
   - `ev3_mulR` gibt den Wert ℓ(a)·(f₀ + a₁²f₁ + a₂²f₂). Er verschwindet wegen der ersten Diagonalrelation und a₀ = 1 (`mulR_mem_ker`).
   - `mulR` ist injektiv, weil f₀ ≠ 0 (`mulR_injective`). Das folgt aus der linearen Unabhängigkeit der fᵢ in Paket C.
2. **ker ev₃ = range mulR₀.** dim H¹⁰ = 30. Nach Nr. 5 ist range ev₃ = K″, und dim K″ = 27. Also ist dim ker ev₃ = 3 = dim range mulR₀ (`cubic_kernel_eq`).
3. **S⁽¹⁾ = J.** `firstProlong M W` ist W ⊓ a₁⁻¹W ⊓ a₂⁻¹W, wie `V0` in `FamDefs`. J ⊆ S⁽¹⁾ gilt ohne Voraussetzungen (`J_le_firstProlong`). Für die Umkehrung:
   - Sei v ∈ S⁽¹⁾ mit v = ev₂Q, a₁v = ev₂Q₁ und a₂v = ev₂Q₂ (range ev₂ = S nach Nr. 5).
   - `mulX0`, `mulX1` und `mulX2` multiplizieren eine Quadrik mit X₀, X₁ und X₂. Es gilt ev₃(Xᵢ·Q) = aᵢ·ev₂Q (`ev3_mulX1` usw.).
   - Daher liegen X₁Q − X₀Q₁ und X₂Q − X₀Q₂ in ker ev₃. Nach Schritt 2 sind sie mulR₀(c) und mulR₀(d).
   - **Reduktion modulo X₀:** Vergleiche die Koeffizienten ohne X₀ (Indizes 6–9).
     - Index 6 von d gibt d₁f₁ = 0, also d₁ = 0, weil f₁ ≠ 0.
     - Danach geben Index 8 von d und die Indizes 6 und 8 von c: Q₄ = 0, Q₃ = c₁f₁ und Q₅ = c₁f₂.
   - Mit ev₂R₀ = 0 (`ev2_diagLift`) folgt v = ev₂(Q − c₁R₀) = ev₁(Q₀ − c₁f₀, Q₁, Q₂) ∈ J (`firstProlong_eq`).

### Nr. 12

1. **Lifts.** v aus Nr. 10, Schritt 6, und w = z_L − b₀(L)·v. Dann gilt B w = (q, b₀q + p, b₀p) − b₀(0, q, p) = (q, p, 0) (`pair_lifts_at`).
2. **V∞ wird von den (Aᵢ − aᵢI)z_L aufgespannt** (`Zinf_eq_Vinf`).
   - Sei Zinf der Spann der `liftVec hA hf i L` für i ∈ Fin 3 und L ∈ Ω. Er liegt in V∞.
   - Sei φ ein Funktional, das auf Zinf verschwindet, und m = (φ(z_s))_s seine Zeilenauswertung. Dann gilt aᵢ·m = (φ(Aᵢz_s))_s (`aVec_mul_rowEval`):
     - auf Y, weil z_s im Block X(a_s) liegt und Aᵢ dort als aᵢ(s) wirkt (`blockOp_rowZ_Y`);
     - auf Ω, weil φ((Aᵢ − aᵢI)z_s) = 0.
   - Die rechte Seite ist die Zeilenauswertung von φ ∘ Aᵢ und liegt in S. Also liegt m in S⁽¹⁾, und das ist J nach Nr. 11 (`rowEval_mem_J`).
   - Die Zeilenauswertung ist injektiv. Daher bettet der Annihilator von Zinf in J ein, also dim ann(Zinf) ≤ 9 (`finrank_dualAnnihilator_Zinf_le`).
   - `Subspace.finrank_add_finrank_dualAnnihilator_eq` gibt dim Zinf ≥ 17 − 9 = 8 = dim V∞. Also ist Zinf = V∞.
3. **B(V∞) = 0 × U′.** B bildet die Erzeugenden von Zinf auf (0, cᵢq_L, cᵢp_L) ∈ 0 × U′ ab. Die Gegenrichtung steht schon in Nr. 10 (`map_Vinf_Bmap`).
4. **u + dim D = 8** folgt mit Nr. 10, Schritt 2 (`finrank_pairSp_add_finrank_Dsp`).

## Neue Definitionen

```lean
-- any field K
def contr (n : Fin 3 → K) : Ten3 K →ₗ[K] Ten2 K            -- u ↦ (j,l) ↦ Σᵢ nᵢ u_{ijl}
def piRow (n : Fin 3 → K) : rowSpace K →ₗ[K] Ten2 K        -- π_n = contr n on V
def pi0 : rowSpace K →ₗ[K] Ten2 K := piRow (Pi.single 0 1)  -- π₀
def pi0Sec (w : Ten2 K) : Ten3 K                            -- a section of π₀
def Vinf (K) : Submodule K (rowSpace K) := LinearMap.ker pi0    -- V∞
def Bmap (T N : Module.End K (rowSpace K)) :
    rowSpace K →ₗ[K] Ten2 K × Ten2 K × Ten2 K                -- x ↦ (π₀x, π₀Tx, π₀Nx)
def Dsp (T N) : Submodule K (rowSpace K) := LinearMap.ker (Bmap T N)   -- D
def zeroPair (U : Submodule K (Ten2 K × Ten2 K)) :
    Submodule K (Ten2 K × Ten2 K × Ten2 K) := U.map (LinearMap.inr ..)  -- 0 × U
def blockScalar (h : DirectSum.IsInternal X) (c : ι → K) : Module.End K E

-- any field K, any m, r
def mulR (M) (f : Fin 3 → H M) : (Fin 3 → K) →ₗ[K] (Fin 10 → H M)   -- ℓ ↦ ℓ·R₀
def mulX0 / mulX1 / mulX2 (M) (Q : Fin 6 → H M) : Fin 10 → H M      -- Xᵢ·Q
def firstProlong (M) (W : Submodule K V) : Submodule K V              -- W⁽¹⁾

-- k, M : BilinearAlgorithm (RatFunc k) 3 2 9 44
def pairSp (M) (f) : Submodule F (Ten2 F × Ten2 F)           -- U′ = span {(q_L, p_L) : L ∈ Ω}
def blockOp (hA) (hf) (n : Fin 3 → F) : Module.End F (rowSpace F)    -- A n   [CharP k 2]
def liftVec (hA) (hf) (i : Fin 3) (s : Fin 44) : rowSpace F         -- (Aᵢ − aᵢI) z_s
def Zinf (hA) (hf) : Submodule F (rowSpace F)                        -- span of the liftVec on Ω
```

## Hauptsätze

Alle drei stehen unter `variable [CharP k 2]`.

```lean
/-- **Item 10.** -/
theorem block_contraction (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Surjective (pi0 (K := F)) ∧ finrank F (Vinf F) = 8 ∧
      (∀ n, piRow n = pi0 ∘ₗ blockOp hA hf n) ∧
      (∀ t ∈ Om M, blockOp hA hf (normal M t) ⟨rowZ M f t, rowZ_mem hf t⟩ ∈
        Dsp (rowT hA hf) (rowN hA hf)) ∧
      finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 8

/-- **Item 11.** -/
theorem cubic_kernel (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.ker (ev3 M) = LinearMap.range (mulR M f) ∧
      firstProlong M (subP1 M (J M)) = J M

/-- **Item 12.** -/
theorem pair_lifts (hA : CaseA alg M) (hf : DiagWitness M f) :
    (∀ t ∈ Om M, ∃ v ∈ Vinf F, ∃ w : rowSpace F,
      Bmap (rowT hA hf) (rowN hA hf) v = (0, rowQ M f t, rowP M f t) ∧
      Bmap (rowT hA hf) (rowN hA hf) w = (rowQ M f t, rowP M f t, 0)) ∧
    (Vinf F).map (Bmap (rowT hA hf) (rowN hA hf)) = zeroPair (pairSp M f) ∧
    finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 8
```

## Weitere exportierte Sätze

```lean
-- any field K
theorem contr_apply / piRow_apply / pi0_eq_contr                   -- formulas
theorem contr_tens (n x) (w) : contr n (tens x w) = (n ⬝ᵥ x) • w
theorem contr_single (i x w) : contr (Pi.single i 1) (tens x w) = x i • w
theorem pi0_apply (u) : pi0 u = fun j l => (u : Ten3 K) 0 j l
theorem pi0Sec_mem (w) : pi0Sec w ∈ rowSpace K
theorem pi0_surjective : Function.Surjective (pi0 (K := K))
theorem mem_Vinf : u ∈ Vinf K ↔ pi0 u = 0
theorem finrank_Vinf : finrank K (Vinf K) = 8
@[simp] theorem Bmap_apply (T N x) : Bmap T N x = (pi0 x, pi0 (T x), pi0 (N x))
theorem mem_Dsp : x ∈ Dsp T N ↔ pi0 x = 0 ∧ pi0 (T x) = 0 ∧ pi0 (N x) = 0
theorem Dsp_le_Vinf (T N) : Dsp T N ≤ Vinf K
theorem finrank_zeroPair (U) : finrank K (zeroPair U) = finrank K U
theorem finrank_map_Vinf_add_finrank_Dsp (T N) :
    finrank K ((Vinf K).map (Bmap T N)) + finrank K (Dsp T N) = 8
theorem blockScalar_of_mem (h) (c) (hx : x ∈ X i) : blockScalar h c x = c i • x
theorem linearMap_ext_of_iSup (hsup : ⨆ i, X i = ⊤) (h : ∀ i, ∀ x ∈ X i, A x = B x) : A = B

-- any field K, any m, r
theorem mulR_apply / ev3_mulR (f c t) : ev3 M (mulR M f c) t = ℓ(a t) * (f₀ + a₁² f₁ + a₂² f₂)(t)
theorem ev3_mulX0 (Q) : ev3 M (mulX0 M Q) = ev2 M Q              -- likewise
theorem ev3_mulX1 (Q) : ev3 M (mulX1 M Q) = aVec M 1 * ev2 M Q   -- ev3_mulX2
theorem mem_firstProlong : v ∈ firstProlong M W ↔ v ∈ W ∧ aVec M 1 * v ∈ W ∧ aVec M 2 * v ∈ W
theorem J_le_firstProlong : J M ≤ firstProlong M (subP1 M (J M))

-- k, M (without characteristic)
theorem mulR_mem_ker (hA) (hf) (c) : mulR M f c ∈ LinearMap.ker (ev3 M)
theorem ev2_diagLift (hf) : ev2 M (diagLift f) = 0
theorem piRow_of_mem_Xblk (hP : P 0 = 1) (n) (hx : x ∈ Xblk M f P) :
    piRow n x = (n ⬝ᵥ P) • pi0 x
theorem exists_cVec_ne_zero (hA) (ht : t ∈ Om M) : ∃ i : Fin 3, cVec M i t ≠ 0
theorem finrank_cubics (hA) : finrank F (Fin 10 → H M) = 30

-- k, M; [CharP k 2]
theorem witness_ne_zero (hA) (hf) (i) : f i ≠ 0
theorem mulR_injective (hA) (hf) : Function.Injective (mulR M f)
theorem cubic_kernel_eq (hA) (hf) : LinearMap.ker (ev3 M) = LinearMap.range (mulR M f)
theorem firstProlong_eq (hA) (hf) : firstProlong M (subP1 M (J M)) = J M
theorem blockOp_of_mem (hA) (hf) (n) (hP : P ∈ Ypts M) (hx : x ∈ Xblk M f P) :
    blockOp hA hf n x = (n ⬝ᵥ P) • x
theorem blockOp_rowZ_Y (hA) (hf) (n) (hs : s ∈ Yset M) :
    blockOp hA hf n ⟨rowZ M f s, _⟩ = (n ⬝ᵥ aPt M s) • ⟨rowZ M f s, _⟩
theorem rowSpace_ext (hA) (hf) (h : ∀ P ∈ Ypts M, ∀ x ∈ Xblk M f P, A x = B x) : A = B
theorem blockOp_comm_T (hA) (hf) (n) : blockOp hA hf n ∘ₗ rowT hA hf = rowT hA hf ∘ₗ blockOp hA hf n
theorem blockOp_comm_N (hA) (hf) (n) : blockOp hA hf n ∘ₗ rowN hA hf = rowN hA hf ∘ₗ blockOp hA hf n
theorem piRow_eq_pi0_comp (hA) (hf) (n) : piRow n = pi0 ∘ₗ blockOp hA hf n
theorem Bmap_blockOp (hA) (hf) (n) (x) : Bmap (rowT ..) (rowN ..) (blockOp hA hf n x) =
    (piRow n x, piRow n (rowT hA hf x), piRow n (rowN hA hf x))
theorem blockOp_normal_mem_Dsp (hA) (hf) (t : Fin 44) :          -- every site, not only Ω
    blockOp hA hf (normal M t) ⟨rowZ M f t, _⟩ ∈ Dsp (rowT hA hf) (rowN hA hf)
theorem Bmap_rowZ (hA) (hf) (s) : Bmap (rowT ..) (rowN ..) ⟨rowZ M f s, _⟩ =
    (rowQ M f s, bVec M 0 s • rowQ M f s + rowP M f s, bVec M 0 s • rowP M f s)
theorem Bmap_liftVec (hA) (hf) (i) (s) : Bmap (rowT ..) (rowN ..) (liftVec hA hf i s) =
    (0, cVec M i s • rowQ M f s, cVec M i s • rowP M f s)
theorem liftVec_mem_Vinf (hA) (hf) (i) (s) : liftVec hA hf i s ∈ Vinf F
theorem exists_Vinf_lift (hA) (hf) (ht : t ∈ Om M) :
    ∃ v ∈ Vinf F, Bmap (rowT ..) (rowN ..) v = (0, rowQ M f t, rowP M f t)
theorem zeroPair_le_map_Vinf (hA) (hf) : zeroPair (pairSp M f) ≤ (Vinf F).map (Bmap ..)
theorem finrank_pairSp_add_finrank_Dsp_le (hA) (hf) : u + dim D ≤ 8
theorem pair_lifts_at (hA) (hf) (ht : t ∈ Om M) : ∃ v ∈ Vinf F, ∃ w, B v = (0,q,p) ∧ B w = (q,p,0)
theorem Zinf_le_Vinf (hA) (hf) : Zinf hA hf ≤ Vinf F
theorem aVec_mul_rowEval (hA) (hf) (hφ : φ ∈ (Zinf hA hf).dualAnnihilator) (i) :
    aVec M i * (fun s => φ ⟨rowZ M f s, _⟩) = fun s => (φ ∘ₗ blockOp hA hf (Pi.single i 1)) ⟨rowZ M f s, _⟩
theorem rowEval_mem_J (hA) (hf) (hφ : φ ∈ (Zinf hA hf).dualAnnihilator) :
    (fun s => φ ⟨rowZ M f s, _⟩) ∈ J M
theorem finrank_dualAnnihilator_Zinf_le (hA) (hf) : finrank F (Zinf hA hf).dualAnnihilator ≤ 9
theorem Zinf_eq_Vinf (hA) (hf) : Zinf hA hf = Vinf F
theorem map_Vinf_Bmap (hA) (hf) : (Vinf F).map (Bmap (rowT ..) (rowN ..)) = zeroPair (pairSp M f)
theorem finrank_pairSp_add_finrank_Dsp (hA) (hf) :
    finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 8
theorem finrank_Dsp_le_one (hA) (hf) (hu : 7 ≤ finrank F (pairSp M f)) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 1
theorem finrank_Dsp_eq_one (hA) (hf) (hu : 7 ≤ finrank F (pairSp M f))
    (hD : Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 1 ∧ finrank F (pairSp M f) = 7
```

Mit `_` sind Zugehörigkeitsbeweise gekürzt, mit `..` die Argumente `hA hf`, mit `/` mehrere Sätze gleicher Art. Die Dateien enthalten die vollen Köpfe.

## Abweichungen vom Bauplan

- **Namen.** Die Zeichen des Bauplans heißen in Lean so:

  | Bauplan | Lean |
  | --- | --- |
  | π₀, π n | `pi0`, `piRow n` |
  | V∞ | `Vinf F` |
  | B | `Bmap (rowT hA hf) (rowN hA hf)` |
  | D | `Dsp (rowT hA hf) (rowN hA hf)` |
  | A n | `blockOp hA hf n` |
  | U′, u | `pairSp M f`, `finrank F (pairSp M f)` |
  | zeroPair | `zeroPair` |
  | q L, p L | `rowQ M f L`, `rowP M f L` (Paket D) |
  | n L | `normal M L` (Paket B) |
  | ev 3 | `ev3 M` (Paket B) |
  | mulR₀ | `mulR M f` |
  | firstProlong | `firstProlong M` |

- **Köpfe mit `hA` und `hf`.** Wie in Paket D hängen V, z, T und N vom Zeugen f ab. Deshalb tragen `block_contraction`, `cubic_kernel` und `pair_lifts` die Argumente `(hA) (hf)`. Der Bauplan nennt keine Argumente.
- **W³ und zeroPair.** B hat Werte in `Ten2 F × Ten2 F × Ten2 F`, also W × (W × W). `zeroPair U = U.map (LinearMap.inr ..)` besteht aus den Tripeln (0, x, y) mit (x, y) ∈ U.
- **Nr. 10, Quelle der Surjektivität.** Der Bauplan nennt `Fam3K3:54 jL_injective` und `FamBasics:120 basics_linearIndependent`. Ich brauche keine von beiden: π₀ hat einen expliziten Schnitt (`pi0Sec`) und ist über jedem Körper surjektiv.
- **Nr. 10, A n z ∈ D.** Der Kopf nennt wie der Bauplan `∀ t ∈ Om M`. Bewiesen ist mehr: `blockOp_normal_mem_Dsp` gilt an jeder Stelle, weil n = a×b immer zu a und b orthogonal ist. Auf Y ist n = 0.
- **Nr. 10, B(Aᵢ − aᵢI)z.** `Bmap_liftVec` gilt an jeder Stelle und für jedes i. Auf Y und für i = 0 ist cᵢ = 0.
- **Nr. 10, Bauweg für A n.** Der Bauplan schreibt „A n wirkt blockweise durch n(P)“. A n ist allgemein als `blockScalar` über `DirectSum.IsInternal` konstruiert, nicht über `exists_fiber_functional`.
- **Nr. 11, Bauweg.** Der Bauplan nennt als Eingänge „Bilddimension 27, drei unabhängige formale Vielfache und Reduktion modulo X₀“. Ich nutze:
  - für den Kubikkern nur die Bilddimension 27 und die Injektivität von mulR₀ (f₀ ≠ 0);
  - für S⁽¹⁾ ⊆ J die Reduktion modulo X₀. Sie braucht nur die Koeffizienten mit den Indizes 6–9 und f₁ ≠ 0.

  Die formalen Vielfachen `formalMultiples` aus Paket B sind dafür nicht nötig.
- **Nr. 12, Bauweg.** Der Bauplan schlägt vor, den gemeinsamen Annihilator der (Aᵢ − aᵢI)z mit J zu identifizieren und dann zu dualisieren. Ich zeige nur die Einbettung des Annihilators in J über die Zeilenauswertung, nicht die Gleichheit. Die Einbettung genügt für dim ≥ 8. Die Gleichheit folgt danach aus den Dimensionen, ist aber nicht als eigener Satz ausgeschrieben.
- **Zusätze.** Dazugekommen sind B(V∞) ⊆ 0 × U′ als eigene Gleichung `map_Vinf_Bmap` und zwei Folgerungen für F′ und H:
  - `finrank_Dsp_le_one`: aus u ≥ 7 folgt dim D ≤ 1;
  - `finrank_Dsp_eq_one`: aus u ≥ 7 und D ≠ ⊥ folgen dim D = 1 und u = 7.
- **Keine Abschwächung.** Keine Aussage des Bauplans wurde abgeschwächt.
- **Umfang.** Zusammen 858 Zeilen, mehr als die geschätzten 250–420. Gründe sind:
  - die allgemeinen Teile (Kontraktionen, `blockScalar`, `linearMap_ext_of_iSup`);
  - die Aufteilung auf drei Dateien;
  - die `#print axioms`-Zeilen.

## Build

Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Mathlib laut `lean/lake-manifest.json`. Die Toolchain habe ich wie in Bericht D eingerichtet:

- `elan` über `elan-init.sh` von `raw.githubusercontent.com`;
- `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4`, mit dem Python-Paket `zstandard` entpackt;
- eingebunden mit `elan toolchain link` und `elan override set`. Der Override liegt in `~/.elan`, außerhalb des Repos.

`lake exe cache get` meldete einen abgelehnten Zugriff des Proxys auf `reservoir.lean-lang.org`. Der Mathlib-Cache wurde trotzdem geladen, die folgenden Läufe bauten Mathlib nicht neu.

Für die Läufe habe ich diese Dateien nach `lean/YangBounds/` kopiert:

- `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean`
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean`
- `erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean`
- `erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean`
- `erkundung/steigung-150-31/lean/paket-a9-d/RigidRowD.lean`
- `erkundung/steigung-150-31/lean/paket-a9-d/RigidBlockD.lean`
- `erkundung/steigung-150-31/lean/paket-a9-e/RigidCubicE.lean`
- `erkundung/steigung-150-31/lean/paket-a9-e/RigidContractE.lean`
- `erkundung/steigung-150-31/lean/paket-a9-e/RigidLiftE.lean`

Die Kopien der drei neuen Dateien waren vor dem letzten Lauf bytegleich mit der Quelle (`cmp`). Nach den Läufen habe ich die neun Kopien und ihre Bauprodukte unter `lean/.lake/build` gelöscht. `git status` zeigt unter `lean/` keine Änderung, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exitcode 0.

Befehle aus `lean/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | nicht festgehalten (Ausgabe über `tail` gefiltert); Cache geladen | 1 min 3 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD` (Vorbau, ohne neue Module) | 0 | 3 min 36 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD YangBounds.RigidCubicE YangBounds.RigidContractE YangBounds.RigidLiftE` (letzte Fassung, die drei neuen Module frisch) | 0 | 9,6 s (RigidCubicE 4,0 s, RigidContractE 4,9 s, RigidLiftE 3,3 s) |
| `lake env lean YangBounds/RigidCubicE.lean` (letzte Fassung) | 0 | 3,5 s |
| `lake env lean YangBounds/RigidContractE.lean` (letzte Fassung) | 0 | 5,0 s |
| `lake env lean YangBounds/RigidLiftE.lean` (letzte Fassung) | 0 | 3,9 s |

Paket-Befehl:

```
cd lean
lake exe cache get
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD YangBounds.RigidCubicE YangBounds.RigidContractE YangBounds.RigidLiftE
```

Zwischenläufe mit `lake env lean`, in Reihenfolge:

1. **`RigidCubicE.lean`:**
   - Exitcode 1: `smul_eq_zero.mp` auf eine Gleichung, die `simp` schon in eine Disjunktion zerlegt hatte. Dazu ein Hinweis des Linters auf ungenutztes `[CharP k 2]` in `finrank_cubics`, behoben mit `omit … in`.
   - Exitcode 0 mit einem eingefügten `trace_state` zur Diagnose. Danach habe ich es entfernt.
   - Exitcode 0 ohne Warnung. Danach habe ich eine ungenutzte Hilfsgleichung entfernt; erneut Exitcode 0 ohne Warnung.
2. **`RigidContractE.lean`:**
   - Exitcode 1. Getroffen waren:
     - `simp` ohne Fortschritt bei dim W = 9;
     - eine Instanzabweichung bei `(Bmap T N).comp (Vinf K).subtype`;
     - ein `rw` mit `LinearEquiv.ofBijective_apply` in `blockScalar_of_mem`;
     - die Syntax `induction … using Submodule.iSup_induction`;
     - dazu Warnungen: veraltetes `push_neg` und ungenutztes `[CharP k 2]`.
   - Exitcode 1: dieselbe Instanzabweichung bei `domRestrict`, behoben mit dem benannten Argument `(V := ↥(Vinf K))`. Dazu eine Warnung zu ungenutztem `[DecidableEq ι]`.
   - Exitcode 0 ohne Warnung.
3. **`RigidLiftE.lean`:**
   - Exitcode 1: `omega` in `Zinf_eq_Vinf`, weil die obere Schranke dim Zinf ≤ 8 fehlte. Zuerst ein Diagnoselauf mit `trace_state` (Exitcode 1), dann mit `Submodule.finrank_mono` behoben.
   - Exitcode 0 ohne Warnung.
   - Nach Ergänzung von `finrank_Dsp_le_one` und `finrank_Dsp_eq_one`: Exitcode 1 (unbekannter Name `Submodule.finrank_pos_iff`), dann Exitcode 0 ohne Warnung.

Danach kamen der Lauf mit `lake build` und die Einzelläufe der Tabelle.

Die Ausgaben zu den drei neuen Modulen enthalten keine Warnung und keinen Fehler. Die Dateien setzen wie die Pakete B bis D `set_option linter.unusedSimpArgs false`. Eine Durchsuchung der drei Dateien nach `sorry`, `admit`, `native_decide`, `opaque` und `axiom` fand nur die Zeilen mit `#print axioms`.

## Axiomausgabe

Ausgabe von `lake env lean` für die drei neuen Dateien, letzte Fassung, in der Reihenfolge `RigidCubicE`, `RigidContractE`, `RigidLiftE` und in Dateireihenfolge. Alle 60 Zeilen nennen genau die drei erlaubten Axiome.

```
'YangBounds.Rigid.mulR_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev3_mulX0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev3_mulX1' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev3_mulX2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev3_mulR' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_firstProlong' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.J_le_firstProlong' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mulR_mem_ker' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev2_diagLift' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.witness_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mulR_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_cubics' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubic_kernel_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.firstProlong_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubic_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.contr_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.contr_tens' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.piRow_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pi0_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pi0_eq_contr' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.contr_single' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pi0Sec_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pi0_surjective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Bmap_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_Dsp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Dsp_le_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_zeroPair' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_map_Vinf_add_finrank_Dsp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockScalar_of_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.linearMap_ext_of_iSup' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.piRow_of_mem_Xblk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_of_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_rowZ_Y' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowSpace_ext' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_comm_T' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_comm_N' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.piRow_eq_pi0_comp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Bmap_blockOp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_normal_mem_Dsp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Bmap_rowZ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Bmap_liftVec' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.liftVec_mem_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_cVec_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_Vinf_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.zeroPair_le_map_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_pairSp_add_finrank_Dsp_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.block_contraction' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pair_lifts_at' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Zinf_le_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.aVec_mul_rowEval' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rowEval_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_dualAnnihilator_Zinf_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Zinf_eq_Vinf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.map_Vinf_Bmap' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_pairSp_add_finrank_Dsp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Dsp_le_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Dsp_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pair_lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
9e4e6eb0489024e501b6cfd980ff7f3185db1079cd3275181faae2a34bced421  erkundung/steigung-150-31/lean/paket-a9-e/RigidCubicE.lean
42bdd2ed2775c9a45d5cb03d31d35704f5cf7d4f9ba510185ba882c91760ec49  erkundung/steigung-150-31/lean/paket-a9-e/RigidContractE.lean
92a4c542356d515065e3dba2872e301e304b809606de68dffc5cbfa421693db1  erkundung/steigung-150-31/lean/paket-a9-e/RigidLiftE.lean
247524986eda9da06e076b231f14708d76e43928e867fa6943242ea426807938  erkundung/steigung-150-31/lean/paket-a9-d/RigidBlockD.lean
382282cbc70ece6918b076f431604ba5f62f342470a65cfa18ff77ea584da602  erkundung/steigung-150-31/lean/paket-a9-d/RigidRowD.lean
2f7fd545c5892dcb97ef2d3bdf27ef9b763faa9468e225955275193550fc3562  erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean
f09d6c7fd0a27d2ff0d1a6a2402492818ee822925f86e14bd9550aa4c50068d6  erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean
d9ee57c93f3881ea53b64aa183ebf33c3ffe79feb3d91768ecf7f4ca290ed82b  erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean
ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe  erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean
```

## Hinweise für Paket F′ (G2a und Q2)

- **Import:** `import YangBounds.RigidLiftE` und `open YangBounds.Rigid`. Für einen Bau müssen P11 und die Pakete A bis E mitkopiert werden. Die Modulliste nennt sie in Bauordnung.
- **u:** `finrank F (pairSp M f)`, mit `pairSp M f = span ((fun t => (rowQ M f t, rowP M f t)) '' Om M)` in `Ten2 F × Ten2 F`. Auf Ω gilt q = a⊗h und p = b⊗h (`rowP_omega` aus Paket D).
- **Q2 → dim D ≤ 1:** Wer u ≥ 7 als `7 ≤ finrank F (pairSp M f)` zeigt, erhält mit `finrank_Dsp_le_one hA hf hu` sofort dim D ≤ 1. Die Gleichung selbst ist `finrank_pairSp_add_finrank_Dsp hA hf`.
- **Quotient und Paarraum:** `map_Vinf_Bmap` identifiziert B(V∞) mit 0 × U′. `pair_lifts_at` liefert zu jedem L ∈ Ω Urbilder von (0, q_L, p_L) in V∞ und von (q_L, p_L, 0) in V.
- **Zahlen:** `finrank_Vinf`, `pi0_surjective`, `finrank_map_Vinf_add_finrank_Dsp` und `finrank_zeroPair` gelten über jedem Körper.

## Hinweise für Paket G (Nr. 15, 17)

- **hinc** (D = ⊥ → U L ≤ XL L) braucht nach dem Bauplan, dass A n mit T und N vertauscht. Das sind `blockOp_comm_T` und `blockOp_comm_N`.
- **Weitere Bausteine:**
  - `blockOp_of_mem` und `blockOp_rowZ_Y`: A n auf den Blöcken und den Y-Zeilen;
  - `Bmap_blockOp`: B(A n x) = (π_n x, π_n Tx, π_n Nx);
  - `piRow_of_mem_Xblk`: π_n auf einem Block.
- **Erweiterung:** `rowSpace_ext` erweitert Gleichungen von den Blöcken auf V, `linearMap_ext_of_iSup` allgemein.
- **Defektvektoren:** Mit `Bmap_liftVec` und `Bmap_rowZ` sind die Werte von B auf z_s und den (Aᵢ − aᵢI)z_s an allen Stellen explizit.

## Hinweise für Paket H (Nr. 16)

- **dim D = 1 und u = 7:** Aus u ≥ 7 (F′) und D ≠ ⊥ (Nr. 15) folgt das mit `finrank_Dsp_eq_one hA hf hu hD`. Danach lässt sich ein Generator k₀ von `Dsp (rowT hA hf) (rowN hA hf)` wählen.
- **G0:** Für A_n z_L ∈ D steht `blockOp_normal_mem_Dsp` an jeder Stelle. Für A_n M(x) z_L ∈ D braucht man `blockOp_comm_T` und `blockOp_comm_N`.
  - A_n vertauscht mit dem Büschel `pencil (rowT hA hf) (rowN hA hf) x y`.
  - Mit `Bmap_blockOp` und denselben Kreuzproduktgleichungen wie in `blockOp_normal_mem_Dsp` folgt die Aussage.
  - Als eigener Satz ist das nicht ausgeschrieben.
- **Blockkoeffizienten:** `blockOp_of_mem` gibt A_n x = n(P)·x auf X P. Für die Koeffizienten s/n(P) außerhalb von L ist das der Anschluss.

## Was offen bleibt

In den Zeilen 10–12 ist kein Kopf offen. An Paket F′ und allen späteren Paketen habe ich nicht gearbeitet.
