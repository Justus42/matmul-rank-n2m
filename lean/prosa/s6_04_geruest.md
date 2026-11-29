# Bericht S6-04: Gerüst zu 3×2×7 in Lean

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Nach `CLAUDE.md` Regel 6 schreibe ich „bewiesen" nur bei Status geprüft; die sieben Zusammensetzungen heißen hier deshalb „zusammengesetzt, ohne eigenes `sorry`". In diesem Auftrag ist kein Beweis einer der 25 Aussagen gefüllt.

- Auftrag: S6-04, Stufe 6, Runde 2. Rolle: Formalisierer (Gerüst).
- Grundlage: `PROTOKOLL.md` Version 0.8 (Abschnitt 3, Stufe 6, „Reihenfolge" Punkt 2), Bauplan `lean/prosa/s6_327_bauplan.md` (Abschnitt 3 und 5), Stand `stufe6` bei 67a9855.
- Zweig `claude/project-thread-z9nznw`, Pull Request an `stufe6`. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs.
- Keine Subagenten, kein Fremdmodell.

---

## 0. Ergebnis in Zahlen

- Dateien neu: 26 unter `lean/YangBounds/` (`K327Defs.lean` und die 25 Dateien aus Bauplan 3.5) und `lean/MatMulRank/Solution327.lean`. Geändert: `.github/scripts/lean_report.py`, `lean/Axioms.lean`.
- Aussagen G-01 bis G-32: **25 mit `sorry`** (G-01 bis G-16, G-18 bis G-21, G-23 bis G-27), **7 zusammengesetzt ohne eigenes `sorry`** (G-17, G-22, G-28, G-29, G-30, G-31, G-32).
- Der Endsatz (G-31 `YangBounds.K327.rank_eq_35`, und G-32 `MatMulRank.rank_three_two_seven_eq_35` mit der Aussage von `MatMulRank/Challenge327.lean`) hat kein eigenes `sorry`. Er folgt im Gerüst aus G-01 bis G-27, der oberen Schranke `YangBounds.Upper3x2x7.rank_three_two_seven_le_35` und vorhandenen Sätzen.
- `K327Defs.lean` enthält kein `sorry`; `scaleAlg` trägt einen Beweis von `correct`, die Brückenlemmas haben Beweise ohne `sorry`.
- Axiom-Bericht (lokaler Lauf, siehe Abschnitt 5): alle 32 Aussagen zeigen `sorryAx` (die 7 Zusammensetzungen über die Aussagen, die sie benutzen), 0 ohne `sorryAx`, 0 mit anderen Axiomen oder fehlend. Maßgeblich ist der Lauf in Actions.
- Abweichungen vom Bauplan: 21, alle in der Form, keine macht eine Aussage leichter (Abschnitt 3).
- Lücken im Sinn des Protokolls: **keine** (Abschnitt 6).

## 1. Die Aussagen G-01 bis G-32

| Nr. | Glied | Datei | voller Lean-Name | Stand |
|---|---|---|---|---|
| G-01 | K-19 | `lean/YangBounds/K327Restfall.lean` | `YangBounds.K327.restfall` | `sorry` |
| G-02 | K-12 (Kernteil), K-33 (i) | `lean/YangBounds/K327Basics.lean` | `YangBounds.K327.scaled_basics` | `sorry` |
| G-03 | K-21 | `lean/YangBounds/K327Spaces.lean` | `YangBounds.K327.spaces` | `sorry` |
| G-04 | K-22 | `lean/YangBounds/K327Brent.lean` | `YangBounds.K327.brent_groups` | `sorry` |
| G-05 | K-23 | `lean/YangBounds/K327VectorW.lean` | `YangBounds.K327.vector_w` | `sorry` |
| G-06 | K-24 | `lean/YangBounds/K327Decomp.lean` | `YangBounds.K327.decomposition` | `sorry` |
| G-07 | K-25 | `lean/YangBounds/K327Decomp.lean` | `YangBounds.K327.condition_D'` | `sorry` |
| G-08 | K-26 | `lean/YangBounds/K327Decomp.lean` | `YangBounds.K327.omega_mul_J` | `sorry` |
| G-09 | K-27 | `lean/YangBounds/K327Closing.lean` | `YangBounds.K327.closing_lemma` | `sorry` |
| G-10 | K-28 | `lean/YangBounds/K327CaseE3Shape.lean` | `YangBounds.K327.shape_e3` | `sorry` |
| G-11 | K-29 | `lean/YangBounds/K327CaseE3SatzR.lean` | `YangBounds.K327.satzR_e3` | `sorry` |
| G-12 | K-30 (a), (c), (d) | `lean/YangBounds/K327CaseE2Shape.lean` | `YangBounds.K327.shape_e2` | `sorry` |
| G-13 | K-31 | `lean/YangBounds/K327CaseE2SatzR.lean` | `YangBounds.K327.satzR_e2` | `sorry` |
| G-14 | K-3 (entformt) | `lean/YangBounds/K327Koszul.lean` | `YangBounds.K327.koszul_deg2` | `sorry` |
| G-15 | K-2 | `lean/YangBounds/K327Fibers.lean` | `YangBounds.K327.interpolation` | `sorry` |
| G-16 | K-6 | `lean/YangBounds/K327Fibers.lean` | `YangBounds.K327.fiber_decomposition` | `sorry` |
| G-17 | K-35 (GM) | `lean/YangBounds/K327SatzGM.lean` | `YangBounds.K327.satzG_GM` | zusammengesetzt, ohne eigenes `sorry` |
| G-18 | K-35 (G0) bis (G3) | `lean/YangBounds/K327SatzG.lean` | `YangBounds.K327.satzG_G0_G3` | `sorry` |
| G-19 | K-35 (G4) | `lean/YangBounds/K327SatzG4.lean` | `YangBounds.K327.satzG_G4` | `sorry` |
| G-20 | K-36 | `lean/YangBounds/K327Operators.lean` | `YangBounds.K327.operators` | `sorry` |
| G-21 | K-37 | `lean/YangBounds/K327Local.lean` | `YangBounds.K327.local_contradiction` | `sorry` |
| G-22 | Kern | `lean/YangBounds/K327Kern.lean` | `YangBounds.K327.kern` | zusammengesetzt, ohne eigenes `sorry` |
| G-23 | K-12 (Rahmenteil) | `lean/YangBounds/K327Scale.lean` | `YangBounds.K327.scale_props` | `sorry` |
| G-24 | K-32 | `lean/YangBounds/K327PairForms.lean` | `YangBounds.K327.pair_forms` | `sorry` |
| G-25 | K-11, K-1 | `lean/YangBounds/K327LemmaA.lean` | `YangBounds.K327.lemmaA_with_factor` | `sorry` |
| G-26 | K-33 (iv), (v), K-10 (Rang) | `lean/YangBounds/K327APoints.lean` | `YangBounds.K327.apoint_change` | `sorry` |
| G-27 | K-18 (c), K-9 | `lean/YangBounds/K327Frame.lean` | `YangBounds.K327.no_zero_forms` | `sorry` |
| G-28 | Rahmen | `lean/YangBounds/K327Frame.lean` | `YangBounds.K327.frame` | zusammengesetzt, ohne eigenes `sorry` |
| G-29 | K-41′ (Teil) | `lean/YangBounds/K327Endsatz.lean` | `YangBounds.K327.no_algorithm_34` | zusammengesetzt, ohne eigenes `sorry` |
| G-30 | K-41′, K-8, K-18 (b) | `lean/YangBounds/K327Endsatz.lean` | `YangBounds.K327.lower_bound_35` | zusammengesetzt, ohne eigenes `sorry` |
| G-31 | Endsatz | `lean/YangBounds/K327Endsatz.lean` | `YangBounds.K327.rank_eq_35` | zusammengesetzt, ohne eigenes `sorry` |
| G-32 | Endsatz (Aussagen-Datei) | `lean/MatMulRank/Solution327.lean` | `MatMulRank.rank_three_two_seven_eq_35` | zusammengesetzt, ohne eigenes `sorry` |

Kontext aller Dateien: `namespace YangBounds.K327`, `open S4BedingterAusschluss MvPolynomial Module` (in `K327PairForms`, `K327APoints`, `K327Frame` zusätzlich `Matrix` für `*ᵥ`), `variable {K : Type u} [Field K]`. Kein `[Infinite K]` im Kern; `[Infinite K]` steht nur in G-24, G-25, G-27, G-28, G-29.

Jede Datei hat den Kopf `module`, nur `public import` und `@[expose] public section` (P-13, P-16), höchstens 232 Zeilen (`K327Defs.lean`; P-14). Kein eigenes Axiom, kein `native_decide`. Unverändert: `Challenge.lean`, `Definitions.lean`, `Solution.lean`, `comparator.json`, `formalization.yaml`, `Challenge327.lean`, `lakefile.toml`, `lake-manifest.json`, die Kettendateien und der Bauplan.

**Importe (wer welche Aussage benutzen darf).** Jede Datei importiert `K327Defs` und die Dateien der Aussagen aus der Spalte „hängt ab von" bzw. „folgt aus" des Bauplans (3.3, 3.4); der Graph ist kreisfrei. Zusätzlich: `K327Frame` importiert `YangBounds.YangN3` (für `sn2_of_stronglyNormalized`), `K327Endsatz` importiert `YangN3Teil1`, `YangN3` und `Upper3x2x7`. `Solution327.lean` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` (Brücke) und `YangBounds.K327Endsatz`, nicht `MatMulRank.Challenge327`.

## 2. Endgültige Wortlaute

Die Wortlaute stehen so in den Dateien (ohne Docstring, bis vor `:=`). Die Docstrings in den Dateien geben jede Aussage zusätzlich in Worten wieder.

**G-01** (`sorry`)

```lean
theorem restfall (alg : BilinearAlgorithm K 3 2 7 34) (h1 : YangN3Teil3.SN1 alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (YangN3Teil3.Kbar alg) = 6 ∧
      finrank K (LinearMap.range (YangN3Teil3.L alg)) = 6 ∧
      finrank K (LinearMap.range (YangN3Teil3.H alg)) = 4 ∧
      finrank K (YangN3Teil3.N alg) = 3 ∧
      finrank K (YangN3Teil3.Ssub alg) = 1
```

**G-02** (`sorry`)

```lean
theorem scaled_basics (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    YangN3Teil3.SN1 alg ∧
      (∀ (i : Fin 3) (x : Matrix (Fin 2) (Fin 7) K),
        YangN3Teil3.f alg i x = aVec alg i * YangN3Teil3.bvec alg x) ∧
      (∀ y : Fin 7 → K, YangN3Teil3.φ alg 0 y = jv alg y) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0)
```

**G-03** (`sorry`)

```lean
theorem spaces (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    YangN3Teil3.J alg = Jspace alg ∧
      LinearIndependent K (qVec alg) ∧
      finrank K (Kprime alg) = 13 ∧
      Kprime alg = Jspace alg ⊔ (Jspace alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
        (Jspace alg).map (LinearMap.mulLeft K (aVec alg 2)) ∧
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) =
        Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
          (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2)) ∧
      finrank K ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)) = 3 ∧
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) =
        (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) ⊓
          ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
            (LinearMap.mulLeft K (aVec alg 1)) ⊓
          ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
            (LinearMap.mulLeft K (aVec alg 2)) ∧
      finrank K ((YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0)) = 1
```

**G-04** (`sorry`)

```lean
theorem brent_groups (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    (∀ (i : Fin 3) (k : Fin 7), aVec alg i * qVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin 7), bVec alg i * pVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin 7),
        aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg) ∧
      LinearIndependent K
        (fun ik : Fin 3 × Fin 7 => (Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)) ∧
      Kprime alg ⊔
          Submodule.span K (Set.range fun ik : Fin 3 × Fin 7 => bVec alg ik.1 * qVec alg ik.2) =
        ⊤ ∧
      Jspace alg ≤ Kprime alg ∧
      (∀ y : Fin 7 → K, kappa alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin 7 → K), bVec alg i * piv alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin 7 → K),
        aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg) ∧
      (∀ i : Fin 3, i ≠ 0 → ∀ y : Fin 7 → K,
        cVec alg i * jv alg y - aVec alg i * kappa alg y ∈ Kprime alg)
```

**G-05** (`sorry`)

```lean
theorem vector_w (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    (∃ w, IsW alg w) ∧
      (∀ w, IsW alg w →
        w ∈ Jspace alg ∧ w ≠ 0 ∧
          (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = wP alg w 1 ∧
          finrank K (wP alg w 1) = 3 ∧
          wP alg w 2 ≤ Jspace alg ∧ wP alg w 3 ≤ Kprime alg ∧
          (finrank K (wP alg w 2) = 5 ∨ finrank K (wP alg w 2) = 6)) ∧
      ∀ w w', IsW alg w → IsW alg w' → ∃ c : K, c ≠ 0 ∧ w' = c • w
```

**G-06** (`sorry`)

```lean
theorem decomposition (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ ∧
      21 ≤ finrank K (Kpp alg)
```

**G-07** (`sorry`)

```lean
theorem condition_D' (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (J30 alg) = 8 ∧
      (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧
      Set.InjOn (Theta alg) (J30 alg) ∧
      Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧
      finrank K ((J30 alg).map (Theta alg)) = 8
```

**G-08** (`sorry`)

```lean
theorem omega_mul_J (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
      (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg
```

**G-09** (`sorry`)

```lean
theorem closing_lemma (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (h21 : finrank K (Kpp alg) = 21) (hKS : KS alg w) :
    Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      IsAModule alg (Kpp alg) ∧
      ∀ j ∈ J30 alg, ∀ i, j i ∈ wP alg w 2
```

**G-10** (`sorry`)

```lean
theorem shape_e3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 6) :
    (∃ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u) ∧
      (∀ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u →
        ∀ F G : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u * ev (aVec alg 1) (aVec alg 2) G = 0 →
            F = 0 ∧ G = 0) ∧
      finrank K (Kpp alg) = 21
```

**G-11** (`sorry`)

```lean
theorem satzR_e3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 6) :
    KS alg w ∧ finrank K (Kpp alg) = 21
```

**G-12** (`sorry`)

```lean
theorem shape_e2 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 5) :
    (∃ g₀ : MvPolynomial (Fin 2) K, g₀.totalDegree = 2 ∧
      (∀ g : MvPolynomial (Fin 2) K, g.totalDegree ≤ 2 →
        (w * ev (aVec alg 1) (aVec alg 2) g = 0 ↔ ∃ c : K, g = c • g₀)) ∧
      (∀ t, w t ≠ 0 → eval (aPoint alg t) g₀ = 0) ∧
      ∀ u₁ ∈ Jspace alg, ∀ u₂ ∈ Jspace alg,
        Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ →
        ∀ F G₁ G₂ : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G₁.totalDegree ≤ 1 →
          G₂.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u₁ * ev (aVec alg 1) (aVec alg 2) G₁ +
              u₂ * ev (aVec alg 1) (aVec alg 2) G₂ = 0 →
            G₁ = 0 ∧ G₂ = 0 ∧ ∃ l : MvPolynomial (Fin 2) K, l.totalDegree ≤ 1 ∧ F = g₀ * l) ∧
      (∃ u₁ ∈ Jspace alg, ∃ u₂ ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂) ∧
      finrank K (Kpp alg) = 21 ∧
      Kpp alg ⊓ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊥
```

**G-13** (`sorry`)

```lean
theorem satzR_e2 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 5) :
    KS alg w ∧ finrank K (Kpp alg) = 21
```

**G-14** (`sorry`)

```lean
theorem koszul_deg2 (φ : Fin 3 → MvPolynomial (Fin 2) K) (hφ : ∀ i, (φ i).totalDegree ≤ 2)
    (h : φ 0 + X 0 * φ 1 + X 1 * φ 2 = 0) :
    ∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K,
      (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧
        ∀ i, φ i = ∑ k, ψ i k * Xa k
```

**G-15** (`sorry`)

```lean
theorem interpolation {r : ℕ} (ξ : Fin r → Fin 2 → K) (c : Fin r → K)
    (hc : ∀ t t', ξ t = ξ t' → c t = c t') :
    ∃ P : MvPolynomial (Fin 2) K, ∀ t, eval (ξ t) P = c t
```

**G-16** (`sorry`)

```lean
theorem fiber_decomposition {r : ℕ} (a₁ a₂ : Fin r → K) (M : Submodule K (Fin r → K))
    (hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M) :
    (∀ (ξ : Fin 2 → K), ∀ v ∈ M, fiberInd a₁ a₂ ξ * v ∈ M) ∧
      (∀ P : MvPolynomial (Fin 2) K, ∀ v ∈ M, ev a₁ a₂ P * v ∈ M) ∧
      (∀ ξ : Fin 2 → K,
        M.map (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) = M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      M = (⨆ ξ : Fin 2 → K, M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      iSupIndep (fun ξ : Fin 2 → K => M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      (∀ X : Finset (Fin r),
        (∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' → (t ∈ X ↔ t' ∈ X)) →
          M.map (onSet X) = M ⊓ KOn X ∧
          finrank K (M.map (onSet X)) =
            ∑ ξ ∈ X.image (pointOf a₁ a₂), finrank K ↥(M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
          M ⊓ KOn X = ⨆ ξ ∈ X.image (pointOf a₁ a₂), M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      ∀ (ξ : Fin 2 → K) (v : Fin r → K),
        (Submodule.span K (Set.range fun P : MvPolynomial (Fin 2) K => ev a₁ a₂ P * v)).map
            (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) =
          K ∙ (fiberInd a₁ a₂ ξ * v)
```

**G-17** (zusammengesetzt)

```lean
theorem satzG_GM (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w) :
    finrank K (Kpp alg) = 21 ∧ IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      (∀ j ∈ J30 alg, ∀ i, j i ∈ wP alg w 2) ∧
      Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤
```

**G-18** (`sorry`)

```lean
theorem satzG_G0_G3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    (∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg)) ∧
      (∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' →
        alg.alpha t = alg.alpha t') ∧
      (∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) ∧
      (∀ z ∈ Om alg, cVec alg 1 z ≠ 0 ∨ cVec alg 2 z ≠ 0) ∧
      (Yset alg).card = 26 ∧ (Om alg).card = 8 ∧
      (∀ ξ : Fin 2 → K, fiber alg ξ ⊆ Yset alg →
        (fiber alg ξ).card =
          2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))) ∧
      Disjoint (Kprime alg) (KOn (Om alg)) ∧
      Kpp alg = Kprime alg ⊔ KOn (Om alg) ∧
      (J30 alg).map (Theta alg) = KOn (Om alg)
```

**G-19** (`sorry`)

```lean
theorem satzG_G4 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∀ z ∈ Om alg, (∀ t, aPoint alg t = aPoint alg z → t = z) ∧ w z ≠ 0
```

**G-20** (`sorry`)

```lean
theorem operators (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    finrank K ((Kpp alg).map (onSet (Yset alg))) = 13 ∧
      IsAModule alg ((Kpp alg).map (onSet (Yset alg))) ∧
      ∃ τ ν : (Fin 34 → K) →ₗ[K] (Fin 34 → K),
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          τ m ∈ (Kpp alg).map (onSet (Yset alg)) ∧ ν m ∈ (Kpp alg).map (onSet (Yset alg))) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ∀ i : Fin 3, i ≠ 0 →
          τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m) ∧
        ∀ y : Fin 7 → K,
          onSet (Yset alg) (kappa alg y) = -τ (onSet (Yset alg) (jv alg y)) ∧
          onSet (Yset alg) (bVec alg 0 * piv alg y) = -ν (onSet (Yset alg) (jv alg y))
```

**G-21** (`sorry`)

```lean
theorem local_contradiction (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∀ z ∈ Om alg, w z = 0
```

**G-22** (zusammengesetzt)

```lean
theorem kern (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False
```

**G-23** (`sorry`)

```lean
theorem scale_props {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) :
    Scaled (scaleAlg alg h1) ∧
      (YangN3Teil3.SN2 alg → YangN3Teil3.SN2 (scaleAlg alg h1)) ∧
      ∀ t, (coeffMat ((scaleAlg alg h1).alpha t)).rank = (coeffMat (alg.alpha t)).rank
```

**G-24** (`sorry`)

```lean
theorem pair_forms [Infinite K] (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (hα : α ≠ 0)
    (hα' : α' ≠ 0) (hI : ¬ ∃ c : K, c ≠ 0 ∧ α' = c • α)
    (hII : ¬ ((coeffMat α).rank = 1 ∧ (coeffMat α').rank = 1 ∧
      LinearMap.range (coeffMat α).mulVecLin = LinearMap.range (coeffMat α').mulVecLin)) :
    ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 →
        LinearIndependent K ![coeffMat α *ᵥ YangN3Teil2.rowT x,
          coeffMat α' *ᵥ YangN3Teil2.rowT x]
```

**G-25** (`sorry`)

```lean
theorem lemmaA_with_factor [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h : ∀ t, alg.alpha t ≠ 0) (g : (YangN3Teil2.Var → K) → K)
    (hg : YangN3Teil2.IsNonzeroPolyFun g) :
    ∃ (x : YangN3Teil2.Var → K) (hS : IsUnit (YangN3Teil2.matS x).det)
      (hT : IsUnit (YangN3Teil2.matT x).det),
      g x ≠ 0 ∧
        YangN3Teil2.StronglyNormalized
          (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT)
```

**G-26** (`sorry`)

```lean
theorem apoint_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (x : YangN3Teil2.Var → K)
    (hS : IsUnit (YangN3Teil2.matS x).det) (hT : IsUnit (YangN3Teil2.matT x).det)
    (h1 : YangN3Teil3.SN1
      (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT)) :
    (∀ t t', aPoint (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1) t =
        aPoint (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1) t' ↔
      ¬ LinearIndependent K ![coeffMat (alg.alpha t) *ᵥ YangN3Teil2.rowT x,
        coeffMat (alg.alpha t') *ᵥ YangN3Teil2.rowT x]) ∧
    (∀ t t', (∃ c : K, c ≠ 0 ∧ alg.alpha t' = c • alg.alpha t) →
      (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1).alpha t' =
        (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1).alpha t) ∧
    ∀ t, (coeffMat ((YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT).alpha t)).rank = (coeffMat (alg.alpha t)).rank
```

**G-27** (`sorry`)

```lean
theorem no_zero_forms [Infinite K] (alg : BilinearAlgorithm K 3 2 7 34) :
    ∀ t, alg.alpha t ≠ 0
```

**G-28** (zusammengesetzt)

```lean
theorem frame [Infinite K] (alg : BilinearAlgorithm K 3 2 7 34) :
    ∃ alg' : BilinearAlgorithm K 3 2 7 34,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg'
```

**G-29** (zusammengesetzt)

```lean
theorem no_algorithm_34 [Infinite K] : IsEmpty (BilinearAlgorithm K 3 2 7 34)
```

**G-30** (zusammengesetzt)

```lean
theorem lower_bound_35 (K : Type u) [Field K] : 35 ≤ tensorRank K 3 2 7
```

**G-31** (zusammengesetzt)

```lean
theorem rank_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35
```

**G-32** (zusammengesetzt)

```lean
theorem rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35
```


### 2.1 Definitionen (`lean/YangBounds/K327Defs.lean`)

In den Abschnitten der Datei sind `variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)` gesetzt; `Scaled`, `aPoint`, `FiberProp`, `Yset`, `Om`, `fiber`, `chi`, `jv`, `piv`, `kappa`, `Kpp`, `wP`, `IsAModule`, `pr`, `syzMap`, `J30`, `Theta`, `IsW` nehmen `alg` als erstes ausdrückliches Argument (`pr` nur `r` implizit). Wiederverwendet, nicht neu definiert: `S4BedingterAusschluss.{aVec, bVec, pVec, qVec, Wmap, Kprime, Jspace, cVec, ev, mulP}`, `YangN3Teil3.{SN1, SN2, f, φ, J, Kbar, L, H, N, Ssub, bvec, W, avec, e32}`, `YangN3Teil2.{Var, matS, matT, rowT, changeBasis, IsPolyFun, IsNonzeroPolyFun, StronglyNormalized}`.

```lean
def coeffMat {n l : ℕ} (α : Matrix (Fin n) (Fin l) K →ₗ[K] K) : Matrix (Fin n) (Fin l) K :=
  Matrix.of fun i j => α (unitMatrix i j)

def Scaled : Prop := ∀ t, alg.alpha t (unitMatrix 0 0) = 1

def pointOf (a₁ a₂ : Fin r → K) (t : Fin r) : Fin 2 → K := ![a₁ t, a₂ t]

noncomputable def fiberSet (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) : Finset (Fin r) :=
  Finset.univ.filter fun t => pointOf a₁ a₂ t = ξ

noncomputable def fiberInd (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) : Fin r → K :=
  fun t => if pointOf a₁ a₂ t = ξ then 1 else 0

def aPoint (t : Fin r) : Fin 2 → K := ![aVec alg 1 t, aVec alg 2 t]

def FiberProp : Prop :=
  ∀ t t', t ≠ t' → aPoint alg t = aPoint alg t' →
    alg.alpha t = alg.alpha t' ∨
      ((coeffMat (alg.alpha t)).rank = 1 ∧ (coeffMat (alg.alpha t')).rank = 1)

noncomputable def Yset : Finset (Fin r) :=
  Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 1

noncomputable def Om : Finset (Fin r) :=
  Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 2

noncomputable def fiber (ξ : Fin 2 → K) : Finset (Fin r) := fiberSet (aVec alg 1) (aVec alg 2) ξ

noncomputable def chi (ξ : Fin 2 → K) : Fin r → K := fiberInd (aVec alg 1) (aVec alg 2) ξ

def onSet (X : Finset (Fin r)) : (Fin r → K) →ₗ[K] (Fin r → K) where
  toFun v t := if t ∈ X then v t else 0
  map_add' v w := by
    funext t
    by_cases h : t ∈ X <;> simp [h]
  map_smul' c v := by
    funext t
    by_cases h : t ∈ X <;> simp [h]

def KOn (X : Finset (Fin r)) : Submodule K (Fin r → K) where
  carrier := {v | ∀ t, t ∉ X → v t = 0}
  add_mem' {v w} hv hw t ht := by simp [hv t ht, hw t ht]
  zero_mem' t _ := rfl
  smul_mem' c v hv t ht := by simp [hv t ht]

def jv (y : Fin m → K) : Fin r → K := ∑ k, y k • qVec alg k

def piv (y : Fin m → K) : Fin r → K := ∑ k, y k • pVec alg k

def kappa (y : Fin m → K) : Fin r → K := piv alg y - bVec alg 0 * jv alg y

def Kpp : Submodule K (Fin r → K) :=
  Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
    (Kprime alg).map (LinearMap.mulLeft K (aVec alg 2))

noncomputable def wP (v : Fin r → K) (d : ℕ) : Submodule K (Fin r → K) :=
  mulP (aVec alg 1) (aVec alg 2) v d

def IsAModule (M : Submodule K (Fin r → K)) : Prop :=
  ∀ x ∈ M, aVec alg 1 * x ∈ M ∧ aVec alg 2 * x ∈ M

def pr (i : Fin 3) : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) := LinearMap.proj i

def syzMap : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) :=
  pr 0 + (LinearMap.mulLeft K (aVec alg 1)).comp (pr 1) +
    (LinearMap.mulLeft K (aVec alg 2)).comp (pr 2)

def J30 : Submodule K (Fin 3 → Fin r → K) :=
  (⨅ i : Fin 3, (Jspace alg).comap (pr i)) ⊓ LinearMap.ker (syzMap alg)

def Theta : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) :=
  ∑ i : Fin 3, (LinearMap.mulLeft K (bVec alg i)).comp (pr i)

def IsW (w : Fin r → K) : Prop :=
  ∃ v ∈ YangN3Teil3.Ssub alg, v ≠ 0 ∧ w = YangN3Teil3.φ alg 0 v

noncomputable def Xa : Fin 3 → MvPolynomial (Fin 2) K := ![1, X 0, X 1]

def KS {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (w : Fin r → K) : Prop :=
  ∀ j ∈ J30 alg, ∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K,
    (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧
      ∀ i, j i = w * ev (aVec alg 1) (aVec alg 2) (∑ k, ψ i k * Xa k)

noncomputable def scaleAlg {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) : BilinearAlgorithm K 3 2 m r where
  alpha t := (alg.alpha t (unitMatrix 0 0))⁻¹ • alg.alpha t
  beta t := alg.beta t
  coeff t := alg.alpha t (unitMatrix 0 0) • alg.coeff t
  correct A B := by
    rw [alg.correct A B]
    refine Finset.sum_congr rfl fun t _ => ?_
    have h := h1 t
    rw [LinearMap.smul_apply, smul_smul, smul_eq_mul]
    congr 1
    field_simp
```

Lemmas mit Beweis ohne `sorry` in derselben Datei: `aPoint_eq_pointOf` (`rfl`), `onSet_apply` (`rfl`), `mem_KOn` (`Iff.rfl`), `syzMap_apply` (`rfl`), `mem_J30` (Mitgliedschaft in J³_0 in der Mengenform des Bauplans), `Theta_apply` (`Θ j = Σ_i b_i·j_i`), die Brückenlemmas `Wmap_eq_W` (`Wmap alg = YangN3Teil3.W alg`, `rfl`), `aVec_eq_avec` (`aVec alg i = YangN3Teil3.avec alg (e32 i 0)`, `rfl`) und zusätzlich `Kprime_eq_ker_W` (`rfl`). Das Feld `correct` von `scaleAlg` hat einen Beweis mit `field_simp`, ohne `sorry`.

## 3. Abweichungen vom Bauplan (alter und neuer Wortlaut)

„Alt" ist der Lean-nahe Wortlaut des Bauplans (3.2 bis 3.4), „neu" der Wortlaut im Gerüst. Keine Abweichung macht eine Aussage leichter. Wo eine Aussage stärker geworden ist, steht es dabei.

**A-01 (Definitionen, `J30`).** Alt: Unterraum `{j | (∀ i, j i ∈ Jspace alg) ∧ j 0 + aVec alg 1 * j 1 + aVec alg 2 * j 2 = 0}`. Neu: `(⨅ i : Fin 3, (Jspace alg).comap (pr i)) ⊓ LinearMap.ker (syzMap alg)` mit den neuen Hilfsdefinitionen `pr i` (Projektion) und `syzMap alg j = j 0 + aVec alg 1 * j 1 + aVec alg 2 * j 2`. Gleicher Inhalt; `mem_J30` gibt die alte Mengenform. Grund: kein Beweis der Unterraumaxiome in der Definition.

**A-02 (Definitionen, `onSet`, `KOn`).** Alt: `onSet X v := fun t => if t ∈ X then v t else 0`; „K^X ist `{v | ∀ t ∉ X, v t = 0}`". Neu: `onSet X : (Fin r → K) →ₗ[K] (Fin r → K)` mit derselben Vorschrift (lineare Abbildung, weil G-20 `(Kpp alg).map (onSet (Yset alg))` braucht), und eine eigene Definition `KOn X : Submodule K (Fin r → K)` mit dem Träger `{v | ∀ t, t ∉ X → v t = 0}`, `X : Finset (Fin r)`.

**A-03 (Definitionen, Fasern).** Alt: `chi alg ξ := fun t => if aPoint alg t = ξ then 1 else 0`; keine Definition der Faser. Neu: allgemeine Fassungen für beliebige `a₁ a₂ : Fin r → K` (für G-16): `pointOf a₁ a₂ t := ![a₁ t, a₂ t]`, `fiberSet a₁ a₂ ξ := univ.filter (pointOf a₁ a₂ · = ξ)`, `fiberInd a₁ a₂ ξ := fun t => if pointOf a₁ a₂ t = ξ then 1 else 0`; für das Verfahren `fiber alg ξ := fiberSet (aVec alg 1) (aVec alg 2) ξ` und `chi alg ξ := fiberInd (aVec alg 1) (aVec alg 2) ξ`. Wegen `aPoint alg t = pointOf (aVec alg 1) (aVec alg 2) t` (`rfl`) ist `chi` definitorisch die alte Vorschrift. `aPoint` ist unverändert.

**A-04 (G-03).** Alt: `(N alg).map (φ alg 0) = {j ∈ Jspace | aVec 1 * j ∈ Jspace ∧ aVec 2 * j ∈ Jspace}` mit `finrank = 3`; `(Ssub alg).map (φ alg 0) = {j ∈ f₀N | aVec 1 * j ∈ f₀N ∧ aVec 2 * j ∈ f₀N}` mit `finrank = 1`. Neu: `Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2))` bzw. dasselbe mit `f₀N := (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)` ausgeschrieben, die Dimensionen als eigene Konjunktionsglieder. Gleicher Inhalt.

**A-05 (G-04).** Alt: `∀ i ∈ {1,2}, cVec i * jv y - aVec i * kappa y ∈ Kprime`. Neu: `∀ i : Fin 3, i ≠ 0 → ∀ y : Fin 7 → K, …`. Gleicher Inhalt. Die übrigen Teile wie im Bauplan, mit `y : Fin 7 → K` ausdrücklich.

**A-06 (G-05, G-24, G-26).** Alt: `∃ c ≠ 0, …`. Neu: `∃ c : K, c ≠ 0 ∧ …`. Gleicher Inhalt.

**A-07 (G-10).** Alt: „(hs, h2), `IsW alg w`, `finrank (wP alg w 2) = 6`, `u ∈ Jspace`, `Jspace alg = wP alg w 2 ⊔ K ∙ u` ⟹ (Injektivität auf P_3 × P_1) `∧ finrank (Kpp alg) = 21`; dazu `∃ u ∈ Jspace, Jspace alg = wP alg w 2 ⊔ K ∙ u`". Neu: `(∃ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u) ∧ (∀ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u → Injektivität) ∧ finrank K (Kpp alg) = 21`. `finrank (Kpp) = 21` hängt nicht von u ab und steht deshalb außerhalb der Implikation. Gleichwertig, weil die Existenz von u Teil der Aussage ist.

**A-08 (G-12).** Alt: `λ` als Name des Faktors, `∀ u₁ u₂ ∈ Jspace`, `deg Gᵢ ≤ 1`, die Aussagen über u nach dem ∃ g₀ gereiht. Neu: Faktor `l` (`λ` ist in Lean ein Schlüsselwort), `∀ u₁ ∈ Jspace alg, ∀ u₂ ∈ Jspace alg`, `G₁.totalDegree ≤ 1 → G₂.totalDegree ≤ 1`; alle Aussagen, die g₀ benutzen, stehen innerhalb desselben `∃ g₀`; danach die Existenz von u₁, u₂, `finrank K (Kpp alg) = 21` und `Kpp alg ⊓ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊥`. Gleicher Inhalt.

**A-09 (G-16, stärker).** Alt: (i) `∀ v ∈ M, chi ξ * v ∈ M` und `∀ P, ev a₁ a₂ P * v ∈ M`; (ii) `M = ⨆ ξ, M ⊓ K^{T_ξ}` (direkt); (iii) für eine Vereinigung X von Fasern `finrank (M.map (onSet X)) = ∑ ξ ∈ Fasern in X, finrank (M ⊓ K^{T_ξ})` und `M ⊓ K^X = ⨆_{T_ξ ⊆ X} (M ⊓ K^{T_ξ})`; (iv) `(span von {ev P * v}).map (mulLeft (chi ξ)) = K ∙ (chi ξ * v)`. Neu (Wortlaut in Abschnitt 2): für beliebige `a₁ a₂ : Fin r → K` und `M` mit `∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M`, mit `fiberInd`, `fiberSet`, `KOn`; „direkt" als `iSupIndep (fun ξ => M ⊓ KOn (fiberSet a₁ a₂ ξ))`; „X Vereinigung von Fasern" als Voraussetzung `∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' → (t ∈ X ↔ t' ∈ X)`; „Fasern in X" als `X.image (pointOf a₁ a₂)`; (iv) mit `Submodule.span K (Set.range fun P => ev a₁ a₂ P * v)`. **Zusätzlich** (stärker als der Lean-nahe Wortlaut, aber Inhalt von K-6 (ii) und (iii) der Kette): in (i) `M.map (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) = M ⊓ KOn (fiberSet a₁ a₂ ξ)` (Kette: „M_ξ := χ_ξ·M = M ∩ K^{T_ξ}"), und in (iii) `M.map (onSet X) = M ⊓ KOn X` (Kette: die Einschränkung bildet ⊕_{T_ξ⊆X} M_ξ bijektiv auf M|_X ab). Grund: G-18 misst d_ξ als `dim χ_ξ·K″`, (ii) und (iii) arbeiten mit `M ∩ K^{T_ξ}`; ohne die Gleichsetzung passen G-16 und G-18 nicht zusammen.

**A-10 (G-18).** Alt: `Faser ⊆ Yset → card (Faser ξ) = 2 * finrank ((Kpp alg).map (mulLeft (chi ξ)))`, `K^Ω`. Neu: `fiber alg ξ ⊆ Yset alg → (fiber alg ξ).card = 2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))`, `KOn (Om alg)`. Gleicher Inhalt. Die Teile (G0) bis (G3) stehen als zehn Konjunktionsglieder in der Reihenfolge des Bauplans.

**A-11 (G-20).** Alt: `∃ τ ν : KY →ₗ[K] KY`, beide vertauschen mit `mulLeft (aVec 1)`, `mulLeft (aVec 2)` auf `KY`, `∀ m : KY, bVec 0 * bVec 0 * m = bVec 0 * τ m - ν m`, `onSet Y (kappa alg y) = -τ ⟨onSet Y (jv alg y), _⟩`, `onSet Y (bVec alg 0 * piv alg y) = -ν ⟨onSet Y (jv alg y), _⟩`. Neu: `∃ τ ν : (Fin 34 → K) →ₗ[K] (Fin 34 → K)` mit `∀ m ∈ KY, τ m ∈ KY ∧ ν m ∈ KY`, `∀ m ∈ KY, ∀ i : Fin 3, i ≠ 0 → τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m`, `∀ m ∈ KY, bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m` und `onSet Y (kappa alg y) = -τ (onSet Y (jv alg y))`, `onSet Y (bVec alg 0 * piv alg y) = -ν (onSet Y (jv alg y))`, dabei `KY = (Kpp alg).map (onSet (Yset alg))` ausgeschrieben. Gleichwertig: Abbildungen auf KY lassen sich (über ein Komplement) auf K^34 fortsetzen, und Abbildungen von K^34, die KY in sich abbilden, geben eingeschränkt Abbildungen auf KY. Grund: keine Untertypen und keine Mitgliedschaftsbeweise in der Aussage.

**A-12 (G-09, G-17).** Alt: „`IsCompl`-Zerlegung `Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg)` mit `Disjoint`" bzw. „`Kpp = Kprime ⊔ Θ(J30)` (disjunkt)". Neu: zwei Glieder `Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg)` und `Disjoint (Kprime alg) ((J30 alg).map (Theta alg))`. Gleicher Inhalt.

**A-13 (G-07).** Alt: `InjOn (Theta alg) (J30 alg)`. Neu: `Set.InjOn (Theta alg) (J30 alg)` (mit Koerzion auf die Menge). Gleich.

**A-14 (G-22).** Alt: `(alg : BilinearAlgorithm K 3 2 7 34) → Scaled alg → SN2 alg → FiberProp alg → False`. Neu: dieselben Voraussetzungen als benannte Hypothesen `(hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False`. Gleich.

**A-15 (G-26).** Alt: mit `alg' := changeBasis alg (matS x) (matT x) hS hT` und `â := scaleAlg alg' h1`. Neu: ohne `let`, beide Ausdrücke ausgeschrieben; „alg ohne Nullform" als Hypothese `h0 : ∀ t, alg.alpha t ≠ 0`; (v), (iv) für alle `t t'`. Gleicher Inhalt.

**A-16 (G-25).** Alt: `∃ x hS hT, g x ≠ 0 ∧ YangN3Teil2.StronglyNormalized (changeBasis …)`. Neu: `∃ (x : YangN3Teil2.Var → K) (hS : IsUnit (matS x).det) (hT : IsUnit (matT x).det), g x ≠ 0 ∧ …`, Hypothese „∀ t, alg.alpha t ≠ 0" als `h`. Gleich.

**A-17 (G-02, G-03, G-05, Kontext).** Alt: Kontext `(hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg)` als `variable`. Neu: in jedem Satz ausdrücklich als Argumente; `alg : BilinearAlgorithm K 3 2 7 34` explizit. G-23, G-25, G-26 für allgemeine `m r`, wie im Bauplan.

**A-18 (G-29).** Alt: `[Infinite K] ⟹ IsEmpty (BilinearAlgorithm K 3 2 7 34)`. Neu: `theorem no_algorithm_34 [Infinite K] : IsEmpty (BilinearAlgorithm K 3 2 7 34)` mit implizitem `K`. Gleich.

**A-19 (G-32).** Bauplan: „z. B. `MatMulRank.rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35`". Neu: genau so; das ist zeichengleich die Aussage in `Challenge327.lean` (Zeile 95). `Solution327.lean` importiert `MatMulRank.Solution` und benutzt `tensorRank_eq_yangBounds` (Bauplan Abschnitt 5, Punkt 2).

**A-20 (Brückenlemmas).** Alt: `Wmap alg = YangN3Teil3.W alg`, `aVec alg i = YangN3Teil3.avec alg (e32 i 0)`. Neu: dieselben (`Wmap_eq_W`, `aVec_eq_avec`), dazu `Kprime_eq_ker_W` und die Hilfslemmas aus 2.1. Keine Aussage des Gerüsts.

**A-21 (Beweis von G-28, keine Aussage).** Bauplan 3.6 wählt die Minoren für ungeordnete Paare. Der Beweis im Gerüst nimmt geordnete Paare `(t, t′) : Fin 34 × Fin 34` (für jedes Paar ohne (I) und (II) die Funktion aus G-24, sonst die Konstante 1) und das Produkt über alle. Das ändert keine Aussage.

## 4. Zusammensetzungen (G-17, G-22, G-28 bis G-32)

- **G-17** aus G-05 (`dim w·P_2 ∈ {5, 6}`), G-13 bzw. G-11 ((KS) und `dim K″ = 21`), G-09 und G-06.
- **G-22** aus G-05 (∃ w), G-18 (`|Ω| = 8`, also ein `z ∈ Ω`), G-19 (`w z ≠ 0`) und G-21 (`w z = 0`).
- **G-28** aus G-27, G-24 (je Paar, mit `Classical.choose`), `YangN3Teil2.IsNonzeroPolyFun.prod`, G-25, `YangN3.sn2_of_stronglyNormalized`, G-23 und G-26, wie Bauplan 3.6 Punkt 2.
- **G-29** aus G-28 und G-22. **G-30** aus `le_tensorRank_of_infinite`, `YangN3.yang_n3_infinite` (`170 ≤ 5r`, also `34 ≤ r`) und G-29. **G-31** aus `Upper3x2x7.rank_three_two_seven_le_35` und G-30 mit `le_antisymm`. **G-32** aus `MatMulRank.tensorRank_eq_yangBounds` und G-31.

## 5. Axiom-Bericht und `sorry`-Bericht

Geändert in `.github/scripts/lean_report.py` (Lauf `lean-project.yml`):

- Neue Liste `SKELETON` mit je einer Zeile für G-01 bis G-32 (Nummer, Glied und Datei, voller Lean-Name). Die Zeilen werden an `MAIN_THEOREMS` angehängt und erscheinen so in der Tabelle je Hauptsatz (offene Aussagen als `SORRY`, Warnung, kein Fehler). Zusätzlich gibt der Bericht eine Zeile `SKELETON <3,2,7> (G-01 to G-32): n with sorryAx, m without sorryAx (STANDARD), k OTHER or MISSING, of 32` und eine eigene Tabelle in der Job-Zusammenfassung aus. Damit ist die Fortschrittsregel der Stufe 6 je Aussage ablesbar.
- `CHALLENGE_FILE` ist jetzt die Liste `CHALLENGE_FILES = ["MatMulRank/Challenge.lean", "MatMulRank/Challenge327.lean"]`. Das gewollte `sorry` der Aussagen-Datei zu 3×2×7 wird wie das der Challenge zu 4×2×4 getrennt als `INTENDED` ausgegeben und mit Ort aufgelistet, auch in der Job-Zusammenfassung. Jedes andere `sorry`, also alle 25 des Gerüsts, wird weiter gezählt und mit Ort gemeldet (Build-Warnungen und Vorkommen im Quelltext). Nichts wird verschwiegen.
- `SOLUTION_MODULES` enthält zusätzlich `MatMulRank.Solution327`, damit G-32 im Axiom-Bericht gefunden wird. `Challenge327` wird nicht importiert (gleicher Satzname).
- Der Lauf bleibt grün, solange `lake build` durchgeht: Weder der `sorry`-Bericht noch der Axiom-Bericht lassen den Job scheitern (wie bisher). Auf `main` liegt diese Fassung des Skripts erst nach dem Merge des Sammelzweigs; der Lauf auf `main` ist nicht berührt.

Geändert in `lean/Axioms.lean`: zwei Importe (`YangBounds.K327Endsatz`, `MatMulRank.Solution327`) und 32 Zeilen `#print axioms` für G-01 bis G-32, mit dem Hinweis, dass dort `sorryAx` erwartet ist, solange ein Beweis offen ist. Die Datei ist nicht der maßgebliche Bericht (`lean/README.md`).

**Lokaler Lauf** (Lean 4.36.0, Mathlib wie in `lake-manifest.json`): `lake build` aller Ziele grün (4347 Jobs). `sorry`-Bericht: 25 Deklarationen mit `declaration uses sorry`, 25 Vorkommen im Quelltext, alle in den 25 Aussagen des Gerüsts; `INTENDED`: je eine Deklaration in `Challenge.lean` und `Challenge327.lean`. Axiom-Bericht: `SKELETON <3,2,7> (G-01 to G-32): 32 with sorryAx, 0 without sorryAx (STANDARD), 0 OTHER or MISSING, of 32`; alle übrigen Hauptsätze unverändert `STANDARD`. Kein anderes Axiom als `propext`, `Classical.choice`, `Quot.sound` und `sorryAx`. Maßgeblich ist der Lauf in Actions (Nummern im Pull Request und im Bericht an den Orchestrator).

**Werkzeuge.** `releases.lean-lang.org` war aus der Umgebung nicht erreichbar; die Toolchain kam aus dem GitHub-Release `leanprover/lean4` v4.36.0. Der Mathlib-Cache (`lake exe cache get`, `cache.mathlib.org`) war erreichbar.

## 6. Lücken

**Keine.** Beim Aufschreiben habe ich jede Aussage gegen den Wortlaut des Glieds in Bauplan 1.2 und, wo der Lean-nahe Wortlaut knapp war (K-6, K-27, K-28, K-30, K-33, K-36), gegen die Kette gelesen. Die Zusammensetzung des Endsatzes folgt; Lean hat sie ohne eigenes `sorry` angenommen.

**Hinweise ohne Lückencharakter:**

1. Alle sieben Zusammensetzungen zeigen im Axiom-Bericht `sorryAx`, weil sie offene Aussagen benutzen. Nach der Fortschrittsregel zählt eine Aussage erst, wenn sie selbst und alles, was sie benutzt, kein `sorryAx` mehr zeigt.
2. G-18 und G-19 bis G-21 tragen die Hypothese `IsW alg w`, auch wo die Folgerung `w` nicht nennt (G-18), wie im Bauplan. Weil G-05 ein solches `w` liefert, schwächt das keine Aussage ab.
3. G-24 verlangt in (II) gleiche Spalträume, (FE) nur Rang 1 (Bauplan Abschnitt 4, Punkt 5); G-28 benutzt aus (II) nur den Rang.
4. G-11 und G-13 importieren nach der Spalte „hängt ab von" nur G-10 bzw. G-12 und G-14, nicht G-09. Braucht ein späterer Beweis mehr, ist das eine Änderung der Importe, keine Wortlautänderung.
