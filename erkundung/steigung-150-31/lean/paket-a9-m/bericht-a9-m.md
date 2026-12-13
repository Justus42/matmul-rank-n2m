Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket M: Koordinatenkubiken und abhängige Linearformen (Nr. 29 und 30 der Wegdatei)

## Auftrag und Rahmen

Gelesen habe ich nur `CLAUDE.md` und die Leseliste des Auftrags:

- den Bauplan `codex-astra-a9-lean-bauplan.md`, Zeilen 29 und 30 und Zeile M;
- die Wegdatei `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`, Nr. 29 und 30 und die Bezüge 7, 16 und 26 bis 28;
- die Prosa zu G8 in `chatgpt-a9-globaler-starrheitssatz.md`, §4.2, dazu §0 (Rahmen) und §4.1 für die Bezeichnungen;
- die Pakete A bis L: `bericht-a9-l.md` ganz, `RigidOuterL.lean` ganz, aus den übrigen Lean-Dateien die Köpfe, die M benutzt (gezielt gesucht).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Es gab keine Subagenten und keine Fremdmodelle. Aus dem Projektgedächtnis war nichts eingeblendet.

Die Pakete A bis L sind unverändert. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und die Workflows sind unverändert. An `paket-a9-module.txt` habe ich nur am Ende den Block `# Paket M` mit zwei Zeilen angehängt.

## Ergebnis in Kürze

Es gibt zwei neue Lean-Dateien, beide ohne `sorry`. Beide Köpfe schließen.

- `RigidCubicsM.lean` deckt Nr. 29 ab: die Struktur `CubicData`, `outer_cubics` und `outer_cubics_exists`.
- `RigidQuadricM.lean` deckt Nr. 30 ab: `dependent_cubics` (allgemein über einem algebraisch abgeschlossenen Körper der Charakteristik zwei), `dependent_cubics_frame` (im Rahmen) und die Bündelung `outer_cubics_independent` für Paket N.

Alle drei Risikostellen des Auftrags sind in Lean ausgeschrieben (siehe unten). Eine offene Stelle bleibt nicht. Eine Lücke in der Prosa habe ich nicht gefunden. Einige Schritte stehen in der Prosa nur als Behauptung; sie sind hier eigene Sätze (Abschnitt „Prosa und Lean“).

## Dateien

| Datei | Zeilen | SHA-256 |
|---|---|---|
| `RigidCubicsM.lean` | 690 | `9f754eecdd17a38a03cf41bbb78dccaf0e34e31ae49e81a6c85dcdf7933eb976` |
| `RigidQuadricM.lean` | 244 | `39d15a41e40d2eda4df453f8e676744f77a7577b19db23a62b0403d8b499e769` |

Importe:
- `RigidCubicsM` importiert `YangBounds.RigidOuterL`, also transitiv A bis L.
- `RigidQuadricM` importiert `YangBounds.RigidCubicsM`.

Beide Dateien beginnen wie A bis L mit `module` / `public import` / `@[expose] public section`. Namensraum ist `YangBounds.Rigid`. Im Rahmenteil gilt der Rahmen aus A bis L:
- `alg`, `M` mit `hA : CaseA alg M` und `hf : DiagWitness M f`;
- `F = RatFunc k` mit `[CharP k 2]`;
- `E = AlgebraicClosure F`, `liftV v = (algebraMap F E (v i))ᵢ`.

## Die Sätze, ihre Köpfe und die Abweichungen vom Bauplan

### Gemeinsame Begriffe (allgemeiner Teil, beliebiger Körper K)

```lean
def rootCrd (μ : Fin 3 → Fin 3 → K) (v : Fin 3 → K) : Fin 3 → K := fun i => μ i ⬝ᵥ v

def fCub (Lf : Fin 3 → Fin 3 → K) (i : Fin 3) (x : Fin 3 → K) : K := x i ^ 2 * (Lf i ⬝ᵥ x)

structure RootBasis (m μ : Fin 3 → Fin 3 → K) : Prop where
  dual : ∀ i j, μ i ⬝ᵥ m j = if i = j then 1 else 0
  expand : ∀ v : Fin 3 → K, ∑ j, (μ j ⬝ᵥ v) • m j = v

structure CubicData {ι : Type v} (m μ Lf : Fin 3 → Fin 3 → K) (nrm : ι → Fin 3 → K)
    (Om exc reg dfc : Finset ι) : Prop where
  basis : RootBasis m μ
  coeff_self : ∀ i, Lf i i = 0
  nonprop : ∀ i j, i ≠ j → ∀ c : K, Lf i ≠ c • Lf j
  def_val : ∀ t ∈ dfc, ∃ c : K, c ≠ 0 ∧ ∀ i, fCub Lf i (rootCrd μ (nrm t)) = c
  reg_coord : ∀ t ∈ reg, ∃ i, rootCrd μ (nrm t) i ≠ 0 ∧ ∀ j, j ≠ i → rootCrd μ (nrm t) j = 0
  cover : ∀ t ∈ Om, t ∈ exc ∨ t ∈ reg ∨ t ∈ dfc
  exc_sub : exc ⊆ Om
  reg_sub : reg ⊆ Om
  dfc_sub : dfc ⊆ Om
  card_exc : exc.card = 2
  card_reg : reg.card ≤ 3
  card_dfc : 5 ≤ dfc.card
```

Lesart: m ist die Wurzelbasis, μ ihre duale Familie, x = rootCrd μ n sind die Koordinaten des Punktes n in der Wurzelbasis (n = Σ xⱼ mⱼ). Eine Linearform Lfᵢ ist ihr Koeffizientenvektor, Lfᵢ(x) = Lf i ⬝ᵥ x. Projektive Punkte sind Vertreter in K³; „projektiv ein Koordinatenpunkt“ heißt „genau eine Koordinate ≠ 0“, „nicht proportional“ heißt „∀ c, v ≠ c • w“. Quotiententypen kommen nicht vor.

Hilfssätze: `rootBasis_of_det` (Zeilen einer invertierbaren Matrix A und Zeilen von (Aᵀ)⁻¹), `RootBasis.dot_eq`, `RootBasis.crd_m`, `RootBasis.eq_zero_of_rootCrd`, `RootBasis.sqVec_eq` (in Charakteristik zwei v^[2] = Σ xⱼ² mⱼ^[2]), `CubicData.Lf_ne_zero`, `CubicData.crd_ne_zero` (die Punkte von dfc liegen im Torus x₀x₁x₂ ≠ 0).

**Abweichungen:**
- Der Bauplan schreibt `CubicData Lf`. Ich führe die Wurzelbasis m, ihre duale Familie μ, die Punkte nrm und die vier Indexmengen als Parameter mit. Ohne sie lassen sich „in der Wurzelbasis“, „defekte“ und „reguläre Normale“ nicht ausdrücken. Die Struktur ist vom Rahmen unabhängig, damit N sie allgemein benutzen kann.
- Linearformen sind Koeffizientenvektoren `Fin 3 → K`, kein eigener Typ `LinForm`.
- Die Zählungen aus Nr. 28 (|exc| = 2, |reg| ≤ 3, 5 ≤ |dfc|) und die Überdeckung Ω ⊆ exc ∪ reg ∪ dfc stehen als Felder in `CubicData`. Nr. 30 braucht |exc| = 2 und die Überdeckung, N braucht 5 ≤ |dfc|.
- Die Überdeckung ist als Disjunktion formuliert, nicht als Finset-Vereinigung. Das spart `DecidableEq ι` in der Struktur.
- Der gemeinsame Wert steht als `∃ c ≠ 0` in `def_val`. Den expliziten Wert gibt der eigene Satz `fCub_defective`.

### Nr. 29, Datei `RigidCubicsM.lean`

Neue Begriffe im Rahmen:

- `outerPt hA hf : Fin 3 → (Fin 3 → F)` zählt die drei äußeren Punkte auf (über `Finset.equivFinOfCardEq`), mit `outerPt_mem`, `outerPt_injective`, `exists_outerPt_eq`, `outerPts_eq_image`, `outerPt_zero` (P₀ = 1).
- `gVec hA hf E₁ E₂ k₀ i := crossCoeff (normal M E₁) (normal M E₂) (blkProj hA hf (outerPt hA hf i) k₀)`, also gᵢ = cc(k₀|_{Pᵢ}).
- `rootMat`: koordinatenweise Quadratwurzeln der gᵢ in E (`IsAlgClosed.exists_pow_nat_eq`), als Zeilen einer Matrix. `rootM` sind ihre Zeilen mᵢ, `rootMu` die Zeilen von (rootMatᵀ)⁻¹.
- `linF hA hf E₁ E₂ k₀ i j := rootM … j ⬝ᵥ liftV (outerPt hA hf i)`, also Lfᵢ(x) = (Σ xⱼ mⱼ)·Pᵢ = n(Pᵢ).

```lean
theorem outer_cubics (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hG : G0 hA hf k₀) :
    CubicData (rootM hA hf E₁ E₂ k₀) (rootMu hA hf E₁ E₂ k₀) (linF hA hf E₁ E₂ k₀)
      (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf) (defSet hA hf)

theorem outer_cubics_exists (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ m μ Lf : Fin 3 → Fin 3 → AlgebraicClosure (RatFunc k),
      CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf)
        (defSet hA hf)

theorem fCub_defective (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hG : G0 hA hf k₀) {t : Fin 44} (ht : t ∈ defSet hA hf) {s : F}
    (hs : G0At hA hf k₀ t s) (i : Fin 3) :
    fCub (linF hA hf E₁ E₂ k₀) i (rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t))) =
      algebraMap F E s / algebraMap F E
        (lam hf t * ((normal M E₁ ⬝ᵥ aPt M t) * (normal M E₂ ⬝ᵥ aPt M t)))
```

Weitere exportierte Sätze (Auswahl): `gVec_ne_zero`, `Gsp_eq_span` (G Pᵢ = F gᵢ), `sqVec_dot_gVec` (gᵢ ⊥ Pᵢ^[2]), `gVec_linearIndependent`, `det_gMat_ne_zero`, `eq_zero_of_sum_liftV_gVec` (die gᵢ bleiben über E unabhängig), `det_rootMat_ne_zero`, `rootBasis`, `sqVec_rootM` (mᵢ^[2] = gᵢ), `linF_dot` (Lfᵢ(x) = n·Pᵢ), `linF_self`, `linF_nonprop`, `crossCoeff_zRow_defective`, `liftV_sqVec_normal`, `crd_regular`, `liftV_normal_nonprop`, `rootCrd_normal_nonprop`.

Weg:
- **g ist Basis.** Nach `mixed_projection` (Paket L) ist ⨆_{Q äußer} G Q = ⊤, und nach `outer_block` ist dim G Pᵢ = 1. Da gᵢ ∈ G Pᵢ und gᵢ ≠ 0 (cc ist auf outerSp injektiv), gilt G Pᵢ = F gᵢ. Die gᵢ spannen also F³ und sind unabhängig.
- **m ist Basis.** In Charakteristik zwei ist der Frobenius ein Ringhomomorphismus. Also det(rootMat)² = det(rootMat^[2]) = φ(det g) ≠ 0 (`RingHom.map_det`).
- **Kein xᵢ-Term.** (mᵢ·Pᵢ)² = mᵢ^[2]·Pᵢ^[2] = φ(gᵢ·Pᵢ^[2]) = 0 (`sq_dotProduct_of_two` aus L, `Gsp_props` aus D).
- **Nichtproportional.** Aus Lfᵢ = c Lfⱼ folgt mₗ·(Pᵢ − c Pⱼ) = 0 für alle l, also Pᵢ = c Pⱼ (det rootMat ≠ 0). Die nullte Koordinate gibt c = 1 (P₀ = 1), die Aufzählung ist injektiv.
- **Defekte Normalen** (`fCub_defective`). Sei L defekt mit Skalar s aus G0.
  - s ≠ 0 nach `UL_le_XL_iff` (Paket H).
  - L meidet jedes Pᵢ: Pᵢ trägt k₀ (`outer_block`), eine defekte Gerade meidet den Träger von k₀ (`defective_avoids`).
  - `crossCoeff_zRow_defective`: Man zerlegt z_L in Blockkomponenten. cc tötet die Blöcke auf E₁, E₂ (Kern aus `mixed_projection`). An Pᵢ gibt `G0_block_off` (s/n_L(Pᵢ)) k₀|_{Pᵢ}. Also cc z_L = Σᵢ (s/n_L(Pᵢ)) gᵢ.
  - `crossCoeff_zRow` (L) gibt cc z_L = C_L ν_L mit C_L = λ_L n₁(a_L) n₂(a_L) ≠ 0 (`lam_ne_zero`, `lead_outside`).
  - In E gilt ν_L = Σⱼ xⱼ² gⱼ (`liftV_sqVec_normal`). Koeffizientenvergleich in der Basis g gibt φ(C_L) xᵢ² = φ(s)/φ(n_L·Pᵢ). Mit Lfᵢ(x) = φ(n_L·Pᵢ) folgt fᵢ(x) = φ(s)/φ(C_L), für alle i gleich und ≠ 0.
- **Reguläre Normalen** (`crd_regular`). Eine reguläre Gerade ist an einem äußeren Pᵢ markiert (`regular_outer_mark`, L). Dann ν_L ∈ G Pᵢ = F gᵢ, und der Koeffizientenvergleich gibt xⱼ² = 0 für j ≠ i. Wegen n_L ≠ 0 ist xᵢ ≠ 0.
- **Zählungen** aus `outer_blocks`, `Om_subset_union` (L) und `excSet_eq_pair` (J).

**Abweichungen:**
- `outer_cubics` nimmt E₁, E₂ und k₀ als Hypothesen, wie die Sätze in L, und liefert konkrete m, μ, Lf. Die Form des Bauplans (`∃ Lf, CubicData Lf`) ist `outer_cubics_exists`. Sie wählt k₀ aus `defect_line_G0` und E₁, E₂ aus `singular_intersection`.
- `outer_cubics` braucht k₀ ≠ 0 (für `UL_le_XL_iff`), nicht D = F k₀.
- Der Wurzelkörper ist `AlgebraicClosure (RatFunc k)`, kein kleinerer Körper. Paket L hat dieselbe Wahl getroffen.
- Die Prosa wählt eine Basis (P, U₁, U₂) und den gemischten Koeffizienten in ihr. Ich übernehme aus L den gemischten Koeffizienten über die beiden Normalen n_{E₁}, n_{E₂}. Die gᵢ sind damit bis auf die Skalare n₁(Pᵢ) n₂(Pᵢ) ≠ 0 dieselben. Die Aussagen von G8 hängen davon nicht ab.
- Zusätzlich exportiert: `rootCrd_normal_nonprop` (verschiedene Ω-Normalen haben nichtproportionale Wurzelkoordinaten, aus `cross_normal_ne_zero`, Paket G). N braucht das für „mindestens fünf **verschiedene** defekte Normalen“.

### Nr. 30, Datei `RigidQuadricM.lean`

```lean
theorem dependent_cubics [IsAlgClosed K] (h2 : (2 : K) = 0) {ι : Type v}
    {m μ Lf : Fin 3 → Fin 3 → K} {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hd : ¬ LinearIndependent K Lf)
    (hu : ∀ κ : Fin 10 → K, (∀ t ∈ Om, cubMono (nrm t) ⬝ᵥ κ = 0) → κ = 0) : False

theorem dependent_cubics_frame (hA : CaseA alg M) (hf : DiagWitness M f)
    {m μ Lf : Fin 3 → Fin 3 → E} {exc reg dfc : Finset (Fin 44)}
    (h : CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) exc reg dfc) :
    LinearIndependent E Lf

theorem outer_cubics_independent (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hG : G0 hA hf k₀) :
    CubicData (rootM hA hf E₁ E₂ k₀) (rootMu hA hf E₁ E₂ k₀) (linF hA hf E₁ E₂ k₀)
        (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf) (defSet hA hf) ∧
      LinearIndependent E (linF hA hf E₁ E₂ k₀)

theorem outer_cubics_independent_exists (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ m μ Lf : Fin 3 → Fin 3 → AlgebraicClosure (RatFunc k),
      CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf)
        (defSet hA hf) ∧ LinearIndependent (AlgebraicClosure (RatFunc k)) Lf
```

Hilfssätze: `eq_zero_of_two_term`, `CubicData.relation_ne_zero`, `quadQ` mit `quadMono_quadQ`, `quad_zero_of_def`.

Weg zu `dependent_cubics`:
1. Aus hd gibt es d ≠ 0 mit Σ dᵢ Lfᵢ = 0. Wegen paarweiser Nichtproportionalität sind alle dᵢ ≠ 0 (`relation_ne_zero` über `eq_zero_of_two_term`).
2. Man wählt rᵢ mit rᵢ² = dᵢ und setzt q(x) = r₀x₁x₂ + r₁x₀x₂ + r₂x₀x₁. In den Koordinaten von nrm ist das der Koeffizientenvektor `quadQ μ r = r₀ μ₁μ₂ + r₁ μ₀μ₂ + r₂ μ₀μ₁` (`linLin` aus G). Ein Koordinatenwechsel der Kubiken entfällt damit.
3. **q verschwindet auf dfc** (`quad_zero_of_def`): Mit xᵢ²Lfᵢ(x) = c ≠ 0 und Σ dᵢ Lfᵢ(x) = 0 gilt c·q(x)² = x₀²x₁²x₂² Σ dᵢ Lfᵢ(x) = 0 in Charakteristik zwei. Die Prosa teilt durch xᵢ²; Lean multipliziert stattdessen.
4. **q verschwindet auf reg**: Jedes Monom xⱼxₖ (j ≠ k) enthält eine Koordinate, die am Koordinatenpunkt null ist.
5. **Die Zählung**: Die Normalen der beiden Ausnahmen spannen höchstens einen zweidimensionalen Raum (`finrank_span_finset_le_card`, |exc| = 2). Also gibt es ℓ ≠ 0, das auf beiden verschwindet (`exists_dot_zero_of_ne_top` aus L). Die Kubik ℓ·q (`mulLin`) verschwindet dann auf ganz Ω (Überdeckung).
6. Unisolvenz gibt ℓ·q = 0, `mulLin_eq_zero` (C) gibt q = 0. Aber q(m₁ + m₂) = r₀ ≠ 0, denn rootCrd μ (m₁ + m₂) = (0, 1, 1).

`dependent_cubics_frame` setzt K = E und hu = `cub_unisolvent_map hA hf E` (Paket C).

**Abweichungen:**
- Der Bauplan nennt `hu : Bijective (cub n')`. Ich verlange nur die Injektivität der Auswertung κ ↦ (cubMono(n_t)·κ)_{t ∈ Ω}. Mehr braucht der Beweis nicht, und genau diese Form liefert Paket C über jeder Körpererweiterung. Bei zehn Punkten ist sie gleichwertig zur Bijektivität. Die Aussage wird dadurch nicht schwächer, sondern stärker.
- `dependent_cubics` ist allgemein über jedem algebraisch abgeschlossenen Körper K mit 2 = 0 formuliert. `IsAlgClosed` wird nur für die Wurzeln rᵢ benutzt.
- Die Prosa spricht von „drei unabhängigen linearen Vielfachen der Quadrik“, die an zwei Normalen nicht injektiv ausgewertet werden können. Lean wählt direkt eine Linearform ℓ ≠ 0 durch die beiden Ausnahmenormalen. Das ist derselbe Dimensionsschluss (drei gegen zwei).
- Die Prosa nennt die Quadrik „nichtnullig“ ohne Begründung. Lean zeigt q(m₁ + m₂) = r₀ ≠ 0.
- Zusätzlich gibt es `outer_cubics_independent` und `outer_cubics_independent_exists`. Sie bündeln Nr. 29 und 30 als Eingang für N.

## Eingehende Nummern der Wegdatei

| Nr. | Eingang in Lean |
|---|---|
| 7 | `cub_unisolvent_map`, `cubMono_mulLin`, `mulLin_eq_zero` (C); `normal_ne_zero` (B); `lam_ne_zero` (C) |
| 16 | `G0`, `G0At`, `G0_block_off`, `defective_avoids`, `UL_le_XL_iff`, `defect_line_G0` (H) |
| 26 | `lead_outside`, `regular_outer_mark` (L) |
| 27 | `mixed_projection`, `crossCoeff_mem_Gsp`, `crossCoeff_zRow` (L) |
| 28 | `outer_blocks`, `outer_block`, `outer_blocks_exists`, `regSet`, `defSet`, `Om_subset_union` (L) |
| sonst | `Gsp_props` (D), `markPts`/`mem_markPts`, `linLin`, `quadMono_linLin`, `cross_normal_ne_zero` (G), `excSet`, `excSet_eq_pair`, `exists_singular`, `singular_intersection` (J), `sq_dotProduct_of_two`, `map_dotProduct'`, `exists_dot_zero_of_ne_top` (L) |

## Stand der Risikostellen des Auftrags

1. **Wahl des Wurzelkörpers und Übertragung der Daten aus F.** Erledigt. F′ = `AlgebraicClosure F`. Die Charakteristik zwei überträgt sich über `charP_of_injective_algebraMap` (für den Frobenius) bzw. `two_eq_zero_closure`. Vektoren werden koordinatenweise mit `liftV` übertragen. Die lineare Unabhängigkeit der gᵢ über E folgt aus det(φ g) = φ(det g) ≠ 0 (`eq_zero_of_sum_liftV_gVec`). Die Wurzeln mᵢ sind über det(m)² = φ(det g) wieder eine Basis.
2. **Projektive Gleichheit über Vertreter.** Erledigt, ohne Quotiententypen. Alle Punkte sind Vektoren in E³. Proportionalität ist `v = c • w`, Koordinatenpunkt heißt eine Koordinate ≠ 0 und die übrigen null. Untermodule von Untermodulen kommen in M nicht vor. Lineare Abbildungen gehen über Matrizen auf `Fin 3 → E` (`Matrix.eq_zero_of_mulVec_eq_zero`, `Matrix.eq_zero_of_vecMul_eq_zero`).
3. **Quadrik durch acht Punkte und Zählung.** Erledigt, siehe Weg zu Nr. 30, Schritte 3 bis 6. Die acht Nicht-E-Normalen sind über die Überdeckung reg ∪ dfc erfasst. Die Zählung der verbleibenden Auswertungen ist die Dimensionsschranke für den Spann der beiden Ausnahmenormalen.

## Prosa und Lean

Lücken in der Prosa habe ich nicht gefunden. Folgende Schritte stehen in §4.2 nur als Behauptung und sind hier eigene Sätze:

- „die m_i sind wieder eine Basis“: `det_rootMat_ne_zero`.
- „Die L_i sind nichtnullig und paarweise nichtproportional“: `linF_nonprop`, `CubicData.Lf_ne_zero`.
- „Für H sind alle n_H(P_i) ≠ 0“: im Beweis von `fCub_defective` über `defective_avoids` und `outer_block`.
- Der Vergleich der beiden Ausdrücke für C_× z_H: `crossCoeff_zRow_defective` und der Koeffizientenvergleich in `fCub_defective`.
- „Eine Λ-Normale liegt auf einer der drei Koordinatenachsen“: `crd_regular`. Wie in Fables Ergänzung 5 ist es ein Koordinatenpunkt.
- In Fall 1 „mit allen d_i nichtnullig“: `CubicData.relation_ne_zero`.

## Bau

Die Umgebung ist dieselbe wie in Bericht L:
- `elan` über `elan-init.sh`;
- `lean-4.36.0-linux.tar.zst` von GitHub, mit Python-`zstandard` entpackt, mit `elan toolchain link` verknüpft;
- `elan override set` auf `lean/`, nach den Läufen mit `elan override unset` wieder entfernt (die Einstellung liegt in `~/.elan`);
- `lake exe cache get`.

Für die Läufe habe ich die 25 Dateien der Modulliste bis Paket L (Paket 11, A bis L, Paket 354/73) und die beiden neuen Dateien nach `lean/YangBounds/` kopiert. Die beiden neuen Kopien habe ich mit `cmp` gegen die Quellen geprüft, ohne Abweichung.

**Lauf 1.** `lake build YangBounds.RigidOuterL` baute die 25 Abhängigkeiten frisch: Exit 0, `Build completed successfully (18445 jobs)`, Wandzeit etwa 526 s (aus den Zeitstempeln der Logdatei). Zeiten je Modul habe ich nicht erhoben.

**Lauf 2.** Vorher habe ich die Bauprodukte von `RigidCubicsM` und `RigidQuadricM` gelöscht. Dann `lake build YangBounds.RigidCubicsM` und danach `lake build YangBounds.RigidQuadricM`. Die Abhängigkeiten wurden aus Lauf 1 abgespielt.

| Modul | Lauf 1 | Lauf 2 (Wandzeit des Aufrufs, Modulzeit laut lake) |
|---|---|---|
| 25 Abhängigkeiten (Paket 11, A bis L, Paket 354/73) | zusammen etwa 526 s | abgespielt |
| `RigidCubicsM` | – | 15 s (6,6 s), Exit 0, `Build completed successfully (18447 jobs)` |
| `RigidQuadricM` | – | 12 s (4,4 s), Exit 0, `Build completed successfully (18449 jobs)` |

In beiden M-Modulen gab es keine Warnung und keinen Fehler. Vor dem Commit habe ich nach `sorry`, `admit`, `native_decide`, `axiom` und `maxHeartbeats` gesucht, in beiden Dateien ohne Treffer.

Danach habe ich alle 27 Kopien und ihre Bauprodukte unter `lean/.lake/build` entfernt. `git status` zeigt unter `lean/` nichts. `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` ist leer. Die Bauläufe liefen lokal, nicht in Actions.

## Axiomausgabe

Jeder neue Satz hat am Dateiende eine Zeile `#print axioms`, zusammen 49 Zeilen (41 in `RigidCubicsM`, 8 in `RigidQuadricM`). Alle 49 Ausgaben lauten:

```
depends on axioms: [propext, Classical.choice, Quot.sound]
```

Darunter sind:

```
'YangBounds.Rigid.fCub_defective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_cubics' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_cubics_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.dependent_cubics' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.dependent_cubics_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_cubics_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_cubics_independent_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Hinweise für Paket N

- Import: `YangBounds.RigidQuadricM` (bringt `RigidCubicsM` mit).
- Eingang für Nr. 31: `outer_cubics_independent hA hf h₁ h₂ h12 hk hG` gibt `CubicData` und `LinearIndependent E Lf` für konkrete m, μ, Lf. `outer_cubics_independent_exists hA hf` gibt dasselbe existenziell.
- Der Satz `torus_bound` lässt sich rein allgemein über einem Körper K formulieren (`CubicData m μ Lf nrm Om exc reg dfc`, `LinearIndependent K Lf`). Im Rahmen ist K = `AlgebraicClosure (RatFunc k)`, also algebraisch abgeschlossen, mit `two_eq_zero_closure`.
- Die projektiven Punkte für N sind x_t = `rootCrd μ (nrm t)`. Für die defekten Normalen gibt es:
  - den gemeinsamen Wert: `CubicData.def_val` (`fCub Lf i x_t = c ≠ 0` für alle i), explizit `fCub_defective`;
  - die Lage im Torus: `CubicData.crd_ne_zero`;
  - die Verschiedenheit: `rootCrd_normal_nonprop` (für t ≠ t' in Ω ist x_{t'} kein Vielfaches von x_t);
  - die Anzahl: `CubicData.card_dfc` (5 ≤ |dfc|) mit `dfc_sub`.
- fᵢ(x) = `fCub Lf i x = x i ^ 2 * (Lf i ⬝ᵥ x)`. Der xᵢ-Koeffizient von Lfᵢ ist null (`coeff_self`), also verschwinden alle fᵢ an den drei Koordinatenpunkten.
- Kubiken als Koeffizientenvektoren gehen wie in C über `cubMono`, `mulLin`, `linLin`. Die Unisolvenz in den Normalenkoordinaten ist `cub_unisolvent_map hA hf E`. Wer in den Koordinaten x rechnen will, schreibt Kubiken wie `quadQ` über μ in die Normalenkoordinaten um. Das erspart einen Substitutionssatz für Kubiken.

## Grenzen

- Alles hier ist ungeprüft und hat keinen Status. Ein erfolgreicher Bau sagt nichts darüber, ob die Lean-Aussagen die Prosa treu wiedergeben.
- Die Bauläufe liefen lokal, nicht in Actions. Actions habe ich nicht beobachtet.
- An Paket N und später habe ich nicht gearbeitet.
