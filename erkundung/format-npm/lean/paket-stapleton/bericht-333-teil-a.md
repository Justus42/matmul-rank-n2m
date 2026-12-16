Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: ⟨3,3,m⟩ ≥ 6m + 2 in Lean, Etappe 2, Teil A (Lemma A)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-333-etappe2.md`, Teil A. Claude Code (Opus 5.5), 16.12.2026.

## Lesestand

`main` bei `e2d16a6` (Merge #1403). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält; ihr Zweig-Commit ist `02d7677`.

Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/fable-333-plus-eins.md` §§0–3, §5 und §9, `erkundung/antigravity-gegenlesung-333.md` Gesamturteil und Prüfpunkte 1 bis 3, aus dem Paket die Bauliste `paket-stapleton-module.txt` und Teile von `PlusOneDual.lean` (Definitionen `orth`, `Asp`, `Dv`, `WdualL`, `range_WdualL`). Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `versuche/` (der Auftrag liegt außerhalb der Stufen), die Dateien der Etappe 1.

## Gewählte abstrakte Aussage

### Prosa

Sei K ein Körper und F ein Körper mit einer K-Algebrastruktur (später F = K(z₁, z₂)); F darf endlich sein. Sei ι eine endliche Indexmenge (später ι = {1, …, r}). Für g ∈ K^ι sei ext(g) ∈ F^ι koordinatenweise eingebettet, und für einen K-Unterraum V ⊆ K^ι sei V ⊗ F := span_F ext(V) ⊆ F^ι.

Sei q : X → F^ι F-linear mit q(x₀) = 1 (später q_x = a(x)/u, also 𝒜 = im q). Zwei Koordinaten t, t′ heißen gleichartig, wenn q_x(t) = q_x(t′) für jedes x ∈ X gilt; I_γ sind die Klassen, F^{I_γ} die auf I_γ getragenen Vektoren.

Sei H ⊆ F^ι ein Unterraum (später im W_Fᵀ = 𝒦^⊥) und L ⊆ F^ι ein Unterraum mit

- (i) L ⊆ H,
- (ii) q_x ⊙ L ⊆ L für jedes x ∈ X (Fable: 𝒜L = L),
- (iii) jedes f mit q_x ⊙ f ∈ H für alle x liegt in L.

(iii) und (i) gelten für L = (𝒜𝒦)^⊥ und H = 𝒦^⊥ von selbst (`orth_hyps`). (iii) ersetzt die Rechnung „H_γ ⊆ L“ aus Fable §5.1; mit (i) und (ii) allein wäre die Aussage falsch (L = 0).

**Aussage 1 (Zerlegung).** L = {f : 1_{I_γ} ⊙ f ∈ H für jede Klasse γ} = Σ_γ (H ∩ F^{I_γ}), und die Summe ist direkt.

**Aussage 2 (Rationalität).** Ist H = H_K ⊗ F für einen K-Unterraum H_K ⊆ K^ι, so ist L = L_K ⊗ F mit L_K = {g ∈ K^ι : 1_{I_γ} ⊙ g ∈ H_K für jedes γ}.

**Aussage 3 (Lemma A).** Sei W_Kᵀ : E_K → K^ι K-linear und injektiv, e : E_K → E_F K-linear mit span_F e(E_K) = E_F, und W_Fᵀ : E_F → F^ι F-linear mit W_Fᵀ(e(φ)) = ext(W_Kᵀ φ). Gelten (i) bis (iii) mit H = im W_Fᵀ, so gibt es einen K-Unterraum S₀ ⊆ E_K mit W_Fᵀ(span_F e(S₀)) = L und dim_K S₀ = dim_F L.

Später ist E_K = (X_K ⊗ Y_K)* = K^{3×m}, E_F = F^{3×m}, e die Einbettung, W_Kᵀ = `WdualL` über K und W_Fᵀ = `WdualL` über F. Dann ist span_F e(S₀) = S₀ ⊗ F, und mit (N) folgt S₀ ⊗ F ⊆ S wie in Fable §5.1, letzter Absatz. Dieser letzte Schritt steht nicht in der Datei.

### Zur Achtung im Auftrag: das trennende x

Der Beweis in Lean braucht kein trennendes x und keinen unendlichen Körper. Statt eines Diagonaloperators mit paarweise verschiedenen Werten benutzt er für jede Klasse das Produkt

1_{I(t)} = ∏_{s nicht gleichartig zu t} q(y_s), y_s = (q_{x_s}(t) − q_{x_s}(s))⁻¹ (x_s − q_{x_s}(s) x₀),

wobei x_s die Koordinaten s und t trennt (`ind_invariant`). Jeder Faktor ist ein Element von 𝒜 (wegen q(x₀) = 1), ist auf der Klasse von t gleich 1 und an der Stelle s gleich 0. Nach (ii) erhält jeder Faktor L, also auch das Produkt. Ein x, das alle Klassen zugleich trennt, kommt nicht vor. Die Vektoren x_s, y_s liegen in X über F; im Ergebnis kommen sie nicht vor, wie in Neon Prüfpunkt 3 für das trennende x festgestellt. Die K-Rationalität entsteht erst in Aussage 2, und dort nur aus den 0/1-Indikatoren, die über K definiert sind.

Aussage 2 benutzt keinen Satz über Skalarerweiterung aus Mathlib. Sie beruht auf einem elementaren Abstieg:
- `exists_decomp`: jedes f ∈ F^ι ist Σ_j b_j · ext(h_j) mit über K linear unabhängigen b_j ∈ F und h_j ∈ K^ι (Basis des K-Spanns der Koordinaten von f);
- `mem_of_sum_mem_extend`: liegt Σ_j b_j · ext(h_j) in V ⊗ F, so liegt jedes h_j in V (jede K-Linearform, die auf V verschwindet, wird nach F fortgesetzt; danach Doppelannullator);
- `finrank_extend`: dim_F(V ⊗ F) = dim_K V.

### Lean (Wortlaut)

```lean
theorem lemma_A {e : EK →ₗ[K] EF} {Wt : EK →ₗ[K] (ι → K)} {WF : EF →ₗ[F] (ι → F)}
    (hW : ∀ φ, WF (e φ) = extL K F (Wt φ)) (he : Submodule.span F (Set.range e) = ⊤)
    (hinj : Function.Injective Wt) {x₀ : X} (hq0 : q x₀ = 1)
    (hLH : L ≤ LinearMap.range WF) (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L)
    (hmax : ∀ f, (∀ x, q x * f ∈ LinearMap.range WF) → f ∈ L) :
    ∃ S₀ : Submodule K EK,
      (Submodule.span F (e '' (S₀ : Set EK))).map WF = L ∧ finrank K S₀ = finrank F L

theorem lemma_A_orth {e : EK →ₗ[K] EF} {Wt : EK →ₗ[K] (ι → K)} {WF : EF →ₗ[F] (ι → F)}
    (hW : ∀ φ, WF (e φ) = extL K F (Wt φ)) (he : Submodule.span F (Set.range e) = ⊤)
    (hinj : Function.Injective Wt) {x₀ : X} (hq0 : q x₀ = 1) (𝒦 : Submodule F (ι → F))
    (hK : ∀ f, f ∈ LinearMap.range WF ↔ ∀ κ ∈ 𝒦, f ⬝ᵥ κ = 0)
    (hLdef : ∀ f, f ∈ L ↔ ∀ c ∈ LinearMap.range q * 𝒦, f ⬝ᵥ c = 0)
    (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L) :
    ∃ S₀ : Submodule K EK,
      (Submodule.span F (e '' (S₀ : Set EK))).map WF = L ∧ finrank K S₀ = finrank F L

theorem lemma_A_split [Fintype ι] [DecidableEq ι] {x₀ : X} (hq0 : q x₀ = 1)
    {H : Submodule F (ι → F)} (hLH : L ≤ H) (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L)
    (hmax : ∀ f, (∀ x, q x * f ∈ H) → f ∈ L) : L = splitSub q H

theorem lemma_A_iSup [Fintype ι] [DecidableEq ι] {x₀ : X} (hq0 : q x₀ = 1)
    {H : Submodule F (ι → F)} (hLH : L ≤ H) (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L)
    (hmax : ∀ f, (∀ x, q x * f ∈ H) → f ∈ L) : L = ⨆ t, (H ⊓ supp q t)

theorem lemma_A_indep :
    iSupIndep fun γ : Quotient (sameSetoid q) => supp q γ.out

theorem extend_splitSubK (Hk : Submodule K (ι → K)) :
    extend (F := F) (splitSubK q Hk) = splitSub q (extend Hk)
```

Rahmen (`variable`): `K F : Type*` Körper mit `[Algebra K F]`; `ι` mit `[Fintype ι] [DecidableEq ι]`; `X` ein F-Modul, `q : X →ₗ[F] (ι → F)`; `EK` ein K-Modul, `EF` ein F-Modul mit `[Module K EF]`; `L : Submodule F (ι → F)`. Definitionen in der Datei: `extL K F` (koordinatenweise Einbettung, K-linear), `extend V = span F (extL K F '' V)`, `Same q t t' = ∀ x, q x t = q x t'`, `ind q R t` (0/1-Indikator der Klasse von t über einem Ring R), `splitSub q H = {f | ∀ t, ind q F t * f ∈ H}`, `splitSubK q Hk` (dasselbe über K), `supp q t = {f | ind q F t * f = f}`.

## Neue Dateien

- `erkundung/format-npm/lean/paket-stapleton/ThreeThreeLemmaA.lean` (`module`-Kopf, Namensraum `YangBounds.ThreeThreeA`, rund 530 Zeilen, importiert nur Mathlib);
- dieser Bericht.

Ergänzt: `erkundung/format-npm/lean/paket-stapleton-module.txt` um einen Block „Etappe 2A“ am Ende. Sonst ist nichts geändert, nichts unter `lean/`.

## `#print axioms`

Lokal gebaut mit Lean 4.36.0 und dem Mathlib-Stand aus `lean/lake-manifest.json`, in einer Kopie von `lean/` außerhalb des Repos (`lake build YangBounds.ThreeThreeLemmaA`, ohne Warnung):

```
'YangBounds.ThreeThreeA.lemma_A' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeA.lemma_A_orth' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeA.lemma_A_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeA.lemma_A_iSup' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeA.lemma_A_indep' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeA.extend_splitSubK' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.ThreeThreeA.finrank_extend' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Kein `sorry`, kein `native_decide`, keine eigenen Axiome.

## Actions-Lauf

Workflow „Lean build (erkundung n2n)“ (`.github/workflows/erkundung-n2n.yml`), ausgelöst durch Pull Request #1405, Lauf 49886688692 (https://github.com/Justus42/matmul-rank-n2m/actions/runs/49886688692) auf Commit `1fa69e3`. Job „Build paket-stapleton and report axioms“: success. Darin `Built YangBounds.ThreeThreeLemmaA`, die Prüfung auf `sorry` ohne Treffer und `AXIOM-SUMMARY|theorems=1696|nonstandard=0` für die ganze Bauliste. Alle 50 Einträge der neuen Datei in der Axiomliste (Sätze und von Lean erzeugte Hilfssätze) hängen nur von propext, Classical.choice und Quot.sound ab (37) oder nur von propext und Quot.sound (13). Der Bericht selbst wurde danach ergänzt. Das löst einen weiteren Lauf auf dem Pull Request aus; an der Lean-Datei ändert sich nichts.

## Stand

Teil A ist im Rahmen dieser Aussage vollständig formalisiert: Aussagen 1, 2, 3 und die Fassung mit L = (𝒜𝒦)^⊥ bauen lokal ohne `sorry`. Es ist eine Formalisierung außerhalb der Stufen und ohne Prüfung nach Abschnitt 5 des Protokolls.

## Was Etappe 3 zum Anschluss braucht

1. **Die Zerlegung über K selbst.** `lemma_A` verlangt `Wt` über K und `WF` über F mit `WF ∘ e = extL ∘ Wt`. Im Paket ist `WdualL alg` über einem einzigen Körper definiert. Etappe 3 braucht die Zerlegung über K und ihre Skalarerweiterung nach `GField K 2 2` (Einträge mit `algebraMap` abgebildet) und die Gleichung `WdualL alg_F (e Φ) = extL (WdualL alg_K Φ)` mit `e = Matrix.map · (algebraMap K F)`. `he` (die e(Φ) spannen F^{3×m}) folgt aus den Elementarmatrizen. `hinj` ist `WdualL_injective` über K.
2. **q und x₀.** Mit `q := Fintype.linearCombination F (qv alg_F)` ist `LinearMap.range q = Asp alg_F` (span der `qv`), und `x₀ := Pi.single 0 1` gibt `q x₀ = qv 0 = 1` unter SN1 (`qv_zero`).
3. **L und H.** Mit `L := Dv alg_F = orth (Asp * ker W)` und `𝒦 := ker W` gibt `range_WdualL` die Hypothese `hK`, und `hLdef` ist die Definition von `orth` (für ι = `Fin r`). Damit greift `lemma_A_orth`.
4. **Die Invarianz `hinv`** (Fable: 𝒜L = L) kommt aus der Bilanz (Bil) mit ε₂ = 0, das heißt `finrank Gsp = finrank Dv` mit `Dv ≤ Gsp` (`Dv_le_Gsp`), also `Gsp = Dv`, und daraus `qv k * f ∈ Dv` für `f ∈ Dv`. Das ist Etappe 1 bzw. 3.
5. **Von S₀ zu S.** `lemma_A` liefert `WF (S₀ ⊗ F) = L` und `dim_K S₀ = dim_F L`. Die Inklusion S₀ ⊗ F ⊆ S folgt mit (N) (`dual_inclusion`, `Rsp`) und der Injektivität von `WF`; das steht noch aus.
6. Teil B braucht S₀ als K-Unterraum von K^{3×m}; die Form `Submodule K (Matrix (Fin 3) (Fin m) K)` passt dazu direkt, wenn `EK` so gewählt wird.
