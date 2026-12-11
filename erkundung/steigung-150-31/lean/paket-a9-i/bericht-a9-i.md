Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket I: globale Ränge, singuläre Blöcke und Träger (Nr. 18 bis 20 der Wegdatei)

## Auftrag und Rahmen

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-i.md`. Er gilt außerhalb der Stufen. Ich habe nach seiner Leseregel gelesen: `CLAUDE.md` und die Leseliste des Auftrags, also

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`, Zeilen 18 bis 20 (Paket I), dazu die Zeilen 21 und 22 nur für die Schnittstelle zu J,
- `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`, Nr. 18 bis 20,
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, Abschnitt 1 (G1 bis G4),
- `erkundung/char2-allgemein/claude/chatgpt-a9-q2-abhaengigkeit.md`,
- die Pakete A bis H unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g,h}/` mit ihren Berichten, besonders die Hinweise für I in `bericht-a9-h.md`.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Ich habe keine Subagenten vergeben und keine Fremdmodelle befragt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Dateien

Alle neuen Dateien liegen unter `erkundung/steigung-150-31/lean/paket-a9-i/`:

| Datei | Inhalt | Zeilen | SHA-256 |
|---|---|---|---|
| `RigidRanksI.lean` | Nr. 18, G1 und G2b | 493 | `c507ed7695a3f54787cda4c05352891e58e9e4e10de73fed0bbbeba5c4218506` |
| `RigidSingularI.lean` | Nr. 19, G3 | 537 | `4109eff48079098ae0b5364c0f32fb295addcb008577221c9cf81afaef194c89` |
| `RigidSupportI.lean` | Nr. 20, G4 | 364 | `606b3a6b60e6e35543844734dc1e0b452d966196c1d1f31072c39f79e00ce48a` |
| `bericht-a9-i.md` | dieser Bericht | | |

Die Importkette lautet `RigidG0H` (Paket H) → `RigidRanksI` → `RigidSingularI` → `RigidSupportI`. In `erkundung/steigung-150-31/lean/paket-a9-module.txt` habe ich nur einen Block angehängt: eine Leerzeile, `# Paket I` und die drei Pfade. Die Pakete A bis H habe ich nicht geändert. `lakefile.toml`, `lake-manifest.json` und die Workflows sind ebenfalls unverändert.

Die drei Lean-Dateien enthalten kein `sorry`, kein `admit`, kein `native_decide`, keine `axiom`-Deklaration und kein `opaque`. Geprüft habe ich das mit `grep` über die drei Dateien, ohne Treffer.

## Die Sätze, ihre Köpfe und die Abweichungen vom Bauplan

Alle Sätze stehen im Namensraum `YangBounds.Rigid`. Die Abschnittsvariablen sind wie in A bis H gesetzt: `k` ist ein Körper, `[CharP k 2]` gilt, `F = RatFunc k`, `M` ist ein Algorithmus mit `hA : CaseA alg M` und `hf : DiagWitness M f`.

### Nr. 18, `global_ranks` (G1, G2b), Datei `RigidRanksI.lean`

```lean
theorem global_ranks (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.range (lSum hA hf) = Alt F ∧ finrank F (Alt F) = 9 ∧
      (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) ∧
        Submodule.span F
          (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) = ⊤) ∧
      (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) ∧
        Submodule.span F
          (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) = ⊤) ∧
      finrank F (LinearMap.range (qSum M f)) = 7 ∧ Function.Injective (zSum hf) ∧
      LinearMap.ker (rowT hA hf) ≠ ⊥
```

Neue Begriffe:

- `diagMap : rowSpace K →ₗ (Fin 3 → Fin 3 → K)` liest die Diagonaleinträge `u_{iil}`.
- `Alt K := ker diagMap` ist der diagonalnulle Raum 𝒜 in V.
- `zSum hf`, `lSum hA hf` und `qSum M f` sind die Summen `∑ c_L z_L`, `∑ c_L T z_L` und `∑ c_L q_L` über Ω als lineare Abbildungen auf `F^Ω`. Ω ist als Subtyp `{t // t ∈ Om M}` indiziert.
- `AQ Q` ist der Raum A ⊗ Q.
- Wichtige Teilsätze: `range_lSum`, `finrank_AQ_inf` (`dim((A⊗Q)∩V) + 10 = 3 dim Q`), `finrank_range_qSum`, `zSum_injective`, `finrank_range_zSum` (= 10), `finrank_ker_lSum` (= 1), `zSum_mem_ker_rowT` und `ker_rowT_ne_bot`.

Abweichungen vom Bauplan:

- `QuotBasis bq` und `QuotBasis ap` habe ich ausgeschrieben, als lineare Unabhängigkeit mit Spann gleich `⊤` der Klassen in `Ten3 F ⧸ rowSpace F`. Das ist wörtlich die Form von `quot_basis` aus Paket F′. G2a ist nicht neu bewiesen, sondern aus `quot_basis` übernommen, wie der Auftrag es verlangt.
- „rk qSum = 7“ steht als `finrank (range qSum) = 7` da.

### Nr. 19, `singular_block` (G3), Datei `RigidSingularI.lean`

```lean
def NoCommonLine {K : Type u} [Field K] {W : Type*} [AddCommMonoid W] [Module K W]
    (T N : Module.End K W) : Prop :=
  ∀ w : W, w ≠ 0 → T w ∈ K ∙ w → N w ∈ K ∙ w → False

def TP (hA) (hf) (P : Fin 3 → F) : Module.End F (Xblk M f P)   -- restriction of T
def NP (hA) (hf) (P : Fin 3 → F) : Module.End F (Xblk M f P)   -- restriction of N

def Regular (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) : Prop :=
  t ∈ Om M ∧ UL hA hf t ≤ XL M f t ∧ marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧
    jL M f t ≤ 5

theorem singular_block (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) :
    finrank F (Xblk M f P) = 2 ∧ finrank F ((Xblk M f P).map (rowT hA hf)) = 1 ∧
      NoCommonLine (TP hA hf P) (NP hA hf P) ∧ ∀ t, Regular hA hf t → ¬ OnL M t P
```

Weitere ausgeführte Sätze:

- `line_lemma`: kein `x ≠ 0` mit `T x = 0` und `N x = μ x`.
- `coline_lemma`: kein Funktional `d ≠ 0` mit `d ∘ T = 0` und `d ∘ N = ν d`.
- `Singular hA hf P := Xblk M f P ⊓ ker (rowT hA hf) ≠ ⊥`. Das ist die ambiente Fassung. Zwischen ihr und `ker (TP P) ≠ ⊥` vermitteln `singular_of_ker_TP` und `ker_TP_of_singular`.
- `mem_Ypts_of_singular`, `singular_dims`, `singular_noCommonLine`, `regular_or_exceptional` und `singular_not_on_regular`.
- `singular_kernel_indep`: Ist `x ≠ 0` in `X P` und `T x = 0`, dann gilt `N x ∉ F ∙ x`.

Beweisweg: Die Begleiteigenbasis `ε_s = (z_s, β_s z_s)` aus Paket D liefert das Linien- und das Kolinienlemma. In Charakteristik zwei erzwingt `β² = γ²` die Gleichheit `β = γ`. Eine gemeinsame invariante Gerade `F w` eines singulären Zweierblocks hat nach dem Linienlemma `T w = τ w` mit `τ ≠ 0`. Das Funktional auf `X P` mit Kern `F w` wird über die Blockprojektion durch null fortgesetzt und widerspricht dann dem Kolinienlemma. Die Dimension 2 folgt so: Die Gleichung `dim (X P ⊓ ker T) + rk = dim X P` zusammen mit `rk ≥ 1` (`map_rowT_Xblk_ne_bot`) und `dim X P ≤ 2` (`Gsp_props`) ergibt, dass ein Block der Dimension 1 mit Kern eine gemeinsame invariante Gerade wäre. Auf einer regulären Geraden ist die Blockprojektion von `U_L = markSpan` die Gerade durch `P² ⊗ ν_L`. Diese Gerade ist T- und N-invariant.

Abweichungen vom Bauplan:

1. **`rk (TP P) = 1`** steht als `finrank ((Xblk M f P).map (rowT hA hf)) = 1`, also als Bild in V und nicht als `finrank (range (TP P))`. Der Grund ist technisch: `LinearMap.finrank_range_add_finrank_ker` auf `Module.End F (Xblk M f P)` lief beim Synthetisieren der Instanzen für den Unter-Untermodul (`Xblk` liegt in `rowSpace F` in `Ten3 F`) in eine whnf-Zeitüberschreitung. Inhaltlich ist es dieselbe Zahl, denn `range (TP P)` ist das Urbild von `(X P).map T` unter der Inklusion. Paket J kann die Bildfassung direkt benutzen.
2. **`NoCommonLine`** steht über dem Grundkörper `F`, nicht über allen Erweiterungskörpern. Für G6 und G7 (Paket J und K) reicht die Fassung über `F`: Dort werden `k_P` und `N_P k_P` über `F` als unabhängig gebraucht. Dafür steht `singular_kernel_indep` bereit.
3. **„regulär“** gibt es in A bis H nicht als Begriff. Ich habe `Regular` definiert. Es ist die Ausgabe von `nondefective_line` (Paket H) mit `UL ≤ XL` (nichtdefekt), drei Marken, `UL = markSpan` und `jL ≤ 5`. `regular_or_exceptional` zeigt: Jede nichtdefekte Gerade (`G0At … t 0`) ist regulär, oder sie ist eine Ausnahme. „Ausnahme“ heißt die zweite Alternative von `nondefective_line`.
4. Die Inzidenz `On P L` steht als `OnL M t P` aus Paket G da (`normal M t ⬝ᵥ P = 0`).

### Nr. 20, `singular_mem_support` (G4), Datei `RigidSupportI.lean`

```lean
theorem singular_mem_support (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {P : Fin 3 → F} (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) :
    P ∈ blkSupp hA hf k₀

theorem singular_mem_support' (hA) (hf) {k₀} (hG : G0 hA hf k₀) {P}
    (hP : Singular hA hf P) : P ∈ blkSupp hA hf k₀

theorem singular_mem_support_of_span (hA) (hf) {k₀ : rowSpace F}
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) {P}
    (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) : P ∈ blkSupp hA hf k₀
```

Hilfssätze:

- `scalar_of_many_eigvecs`: Eine `3 × 3`-Matrix mit mindestens sechs paarweise nicht proportionalen Eigenvektoren, von denen höchstens vier auf einer Ebene liegen, ist skalar.
- `plane_sqVec_normal`: Eine Ebene `ℓ ⬝ ν = 0` mit `ℓ ≠ 0` enthält höchstens vier der quadrierten Normalen `ν_L = n_L^[2]`.
- `exists_left_null`: Ein singulärer Block trägt ein Funktional `d ≠ 0` auf V mit `d ∘ T = 0` und `d = d ∘ pr_P`.
- `exists_diag_coeffs`: Aus `d ∘ T = 0` folgt `d u = ∑ c_{il} u_{iil}`.
- Dazu `dual_eq_dot`, `arr_eq_sum` und `diag_sum_sym3`.

Beweisweg nach G4:

1. Ein linker Kernvektor wird durch null fortgesetzt (`exists_left_null`). Wegen `dim X P = 2` und `dim T(X P) = 1` (Nr. 19) gibt es `x₀ ∈ X P \ T(X P)`. Ein Funktional `φ` auf V tötet `T(X P)` und erfüllt `φ x₀ ≠ 0`. Dann ist `d = φ ∘ pr_P`.
2. G1 (`range_lSum`, Nr. 18) und `lSum = T ∘ zSum` ergeben, dass `d` den Raum 𝒜 tötet. `d` faktorisiert also über `diagMap`. Die Fortsetzung auf ganz `F^{3×3}` liefert eine Koeffizientenmatrix `c`.
3. Angenommen `P ∉ K`, also `pr_P k₀ = 0`. Für `L ∈ Ω` mit `P ∉ L` gibt G0 (`G0_block_off`) `pr_P z_L = pr_P N z_L = 0`. Daraus folgt `λ_L (c ν_L) ⬝ a_L^[2] = λ_L (c ν_L) ⬝ b_L^[2] = 0`. Mit `λ_L ≠ 0` und `eq_smul_sqVec_cross` folgt `c ν_L ∈ F ν_L`.
4. Wegen `|Ω| = 10` und `four_through` gibt es mindestens sechs solche `L`. Ihre `ν_L` sind paarweise nicht proportional (`normal_ne_smul`, `exists_smul_of_sqVec`).
5. `c` ist skalar (`scalar_of_many_eigvecs`). Dann ist `d` ein Vielfaches der Spur, die auf V verschwindet. Es folgt `d = 0`, ein Widerspruch.

Abweichungen vom Bauplan:

1. **Keine Wurzelmatrix.** Bauplan und Prosa ziehen koordinatenweise Quadratwurzeln `C` der Matrix `(c_{ij})` über dem algebraischen Abschluss und betrachten die Normalen `n_L` als Eigenrichtungen von `C`. Ich bleibe über `F`: Die quadrierten Normalen `ν_L = n_L^[2]` sind Eigenvektoren von `c` selbst. Das ist dieselbe Aussage, denn in Charakteristik zwei ist `C n_L ∈ F̄ n_L` gleichbedeutend mit `c ν_L ∈ F ν_L`. Der algebraische Abschluss kommt nur in `plane_sqVec_normal` vor. Dort wird die Ebene `ℓ` gewurzelt (`IsAlgClosed.exists_pow_nat_eq`), damit `AtMostFourThrough` aus Paket C mit `E = AlgebraicClosure F` greift.
2. **Die Schranke „höchstens fünf“** (Bauplan: „nach Nr. 7“) ist als eigener linear-algebraischer Satz `scalar_of_many_eigvecs` ausgeführt. Für jeden Eigenwert `μ` mit Faser `S_μ` gilt `1 ≤ dim E_μ ≤ 2`. Ist `dim E_μ = 1`, dann ist `#S_μ ≤ 1`, sonst ist `#S_μ ≤ 4`. Die Eigenräume sind unabhängig (`Module.End.eigenspaces_iSupIndep`, `finrank_biSup_eq_sum` aus Paket G), also `∑ dim E_μ ≤ 3`. Zusammen ergibt das `#S + 2#R ≤ 9` und `#S ≤ 4#R`, also `#S ≤ 5`. Der nichtdiagonalisierbare Fall braucht keine Sonderbehandlung.
3. **„support k₀“** steht als `blkSupp hA hf k₀` aus Paket H. `k₀` ist ein beliebiger Vektor mit `G0 hA hf k₀`. Für einen Spannvektor von `D` gibt es die Fassung `singular_mem_support_of_span`. Sie benutzt `G0_of_eq_span` aus Paket H.
4. Die Voraussetzung `ker (TP P) ≠ ⊥` ist wie im Bauplan. Die ambiente Fassung `Singular` steht als `singular_mem_support'` daneben.

## Eingehende Nummern der Wegdatei

| Neue Nummer | benutzt aus A bis H (Paket, Nummer) |
|---|---|
| 18 | F′ (G2a: `quot_basis`, `span_quotMap_bq`, `quotMap_bq`), H (`pairSp`, `defect_line` mit `u = 7`), D (`rowT`, `rowZ`, `rowSpace`, `quotMap`), G (`rowT_zRow_coe`, `zRow_coe`) |
| 19 | D (Begleiteigenbasis `eigenBasis`, `companion_eigVec`, `eigVec_linearIndependent`, `rowY_identity_V`, `Gsp_props`, `rowTN_mem_Xblk`, `Xblk_eq_bot`, `vals_ne_zero_Y`), G (`finrank_inf_ker_add_map`), H (`blkProj`, `UL`, `XL`, `markSpan`, `nondefective_line`, `G0At`), 18 nur indirekt über den Import |
| 20 | 18 (`range_lSum`, `lSum_eq`), 19 (`singular_dims`, `mem_Ypts_of_singular`, `singular_of_ker_TP`), H (`G0`, `G0_block_off`, `blkProj_self`, `blkProj_mem`, `blkProj_rowT`, `blkProj_rowN`, `blkSupp`, `G0_of_eq_span`), G (`four_through`, `normal_ne_smul`, `exists_smul_of_sqVec`, `eq_smul_sqVec_cross`, `sqVec_dot_sqVec`, `sqVec_ne_zero`, `normal_ne_zero'`, `rowN_zRow_coe`, `zRow_coe`, `finrank_biSup_eq_sum`), C (`atMostFourThrough`, `lam_ne_zero`), A (`frame_split … card_Om`), B (`normal_ne_zero`) |

## Bau

Gebaut habe ich wie in Bericht H beschrieben. Die 17 Dateien der Modulliste (Paket 11, A bis H, I) habe ich nur für den Lauf nach `lean/YangBounds/` kopiert und mit `cmp` gegen die Quellen geprüft, ohne Abweichung. Ihre alten Bauprodukte unter `lean/.lake/build` habe ich vorher gelöscht. Die Werkzeugkette war `lean4 v4.36.0`, Mathlib wie in `lake-manifest.json`, Mathlib-Cache über `lake exe cache get`. Der Befehl war `lake build` mit den 17 Modulnamen. Er endete mit Exit 0 (`Build completed successfully (18431 jobs)`) in 1 min 37 s Wandzeit.

| Modul | Zeit |
|---|---|
| `NineShortAnyChar` | 1,7 s |
| `RigidFrameA` | 1,7 s |
| `RigidWitnessB` | 5,1 s |
| `RigidNormalC` | 4,6 s |
| `RigidRowD` | 7,6 s |
| `RigidBlockD` | 5,8 s |
| `RigidCubicE` | 3,7 s |
| `RigidContractE` | 4,8 s |
| `RigidLiftE` | 3,5 s |
| `RigidQuotF2` | 3,1 s |
| `RigidIncidenceG` | 3,6 s |
| `RigidQuarticG` | 10 s |
| `RigidDefectG` | 11 s |
| `RigidG0H` | 13 s |
| `RigidRanksI` | 5,8 s |
| `RigidSingularI` | 11 s |
| `RigidSupportI` | 5,1 s |

Die drei neuen Module erzeugten keine Warnungen. Nach dem Lauf habe ich alle Kopien und ihre Bauprodukte wieder entfernt. Unter `lean/` ist nichts geändert (`git status` sauber, `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` ohne Unterschied).

## Axiomausgabe

`#print axioms` steht am Ende jeder der drei Dateien für alle dort bewiesenen Sätze, 62 Zeilen. Alle zeigen eine Teilmenge von `[propext, Classical.choice, Quot.sound]`. Die Hauptsätze lauten:

```
RigidRanksI.lean:  'YangBounds.Rigid.global_ranks' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSingularI.lean: 'YangBounds.Rigid.singular_block' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSingularI.lean: 'YangBounds.Rigid.singular_kernel_indep' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSupportI.lean: 'YangBounds.Rigid.singular_mem_support' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSupportI.lean: 'YangBounds.Rigid.singular_mem_support'' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSupportI.lean: 'YangBounds.Rigid.singular_mem_support_of_span' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSupportI.lean: 'YangBounds.Rigid.scalar_of_many_eigvecs' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidSupportI.lean: 'YangBounds.Rigid.plane_sqVec_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Nur `mem_AQ`, `tens_mem_AQ` und `AQmap_injective` zeigen die kleinere Menge `[propext, Quot.sound]`.

## Hinweise für Paket J (Nr. 21, 22)

- **Singulär:** Mit `Singular hA hf P` (ambient) und den Übergängen `singular_of_ker_TP` und `ker_TP_of_singular` lässt sich ohne Unter-Untermodul-Instanzen arbeiten. Ich empfehle, in J nur die ambiente Fassung zu benutzen. Dimensionen von Bildern lassen sich als `(Xblk M f P).map (rowT hA hf)` schreiben, Kerne als `Xblk ⊓ ker rowT` mit `finrank_inf_ker_add_map` aus Paket G.
- **G6, lokales Funktional mit f(k_P) = 0:** Das Muster aus `exists_left_null` (`Submodule.exists_dual_map_eq_bot_of_notMem`, danach `φ ∘ₗ blkProj hA hf P`) liefert ein Funktional auf V, das außerhalb des Blocks P null ist. Es lässt sich direkt übertragen, nur mit dem Kern `F ∙ k_P` statt `T(X P)`.
- **Ausnahmen und reguläre Geraden:** `regular_or_exceptional` zerlegt jede nichtdefekte Gerade. `singular_not_on_regular` schließt reguläre Geraden durch `P` aus, `defective_disjoint_supp` (Paket H) zusammen mit `singular_mem_support` defekte. Durch einen singulären Punkt gehen also nur nichtdefekte Ausnahmegeraden, wie in G6 gebraucht.
- **G5 (`no_line_support`):** `dual_eq_dot` und `plane_sqVec_normal` können helfen. Der Kern von G5 ist aber die formale Identität `ℓ F₂ = g R₀` aus Nr. 11, die hier nicht vorkommt.
- **Eindeutigkeit des Kerns:** `finrank_ker_lSum` (`= 1`) und `zSum_injective` stehen für `dim ker T = 1` bereit. Für `ker T ≤ X P` braucht J noch die Invertierbarkeit von `T` auf den übrigen Blöcken.

## Hinweise für Paket K

- G7 braucht `T_P k_P = 0` und die Unabhängigkeit von `k_P` und `N_P k_P`. Die zweite liefert `singular_kernel_indep` direkt über `F`.
- Die gemeinsame Rahmenkombination über `F(t)` in Abschnitt 3 der Prosa braucht `finrank_AQ_inf` in der Fassung für `q′_L = q_L + t p_L`. Der Beweis in `RigidRanksI.lean` benutzt von `q` nur, dass die `b_L ⊗ q_L` eine Quotientenbasis bilden. Er sollte sich deshalb mit `quot_basis` für die verschobenen Vektoren übertragen lassen. `bq` bleibt dabei unverändert, weil `b_L ⊗ p_L = N z_L ∈ V`.
