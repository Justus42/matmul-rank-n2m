Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zum Lean-Paket H des Starrheitssatzes (Defektgerade und G0)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-h.md`. Grundlage ist `main` bei Commit `bc51de2`. Die Datei hat Claude Code geschrieben. Kein Prüfer hat sie gelesen, und sie gilt nicht als gegeben.

## Gelesen

Gelesen habe ich `CLAUDE.md`, den Auftrag und die Leseliste:

- `codex-astra-a9-lean-bauplan.md`: Abgleichstabelle mit den Zeilen 16 bis 20 und Pakettabelle mit den Zeilen H und I;
- `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`, besonders Nr. 16;
- `chatgpt-a9-uomega7-defektgerade.md`, §3 mit (C12) und (C13) sowie §3.2;
- `bericht-a9-g.md` und `bericht-a9-f2.md`;
- die Lean-Dateien der Pakete A bis G. Davon habe ich die Köpfe gelesen, die H nutzt: `RigidContractE`, `RigidBlockD`, `RigidQuarticG`, `RigidDefectG`, `RigidQuotF2` und `pencil` in `RigidRowD`.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Es gab keine Subagenten und keine Fremdmodelle. Ein Projektgedächtnis wurde mir nicht eingeblendet.

## Dateien

| Datei | Modul | Inhalt | importiert | Zeilen |
|---|---|---|---|---:|
| `RigidG0H.lean` | `YangBounds.RigidG0H` | Nr. 16: R, Blockprojektionen, G0, `defect_line_G0`, Blockgleichungen, defekte und nichtdefekte Geraden | `RigidDefectG` (G, bringt A bis F′ mit) | 475 |

Der Bauplan schätzt 80 bis 150 Zeilen. Es sind 475 geworden, davon 34 Zeilen `#print axioms`. Den größten Teil nimmt die neue Blockprojektion `blkProj` ein, die A bis G noch nicht hatten.

In `paket-a9-module.txt` stehen am Ende drei neue Zeilen: eine Leerzeile, `# Paket H` und der Pfad. Die Pakete A bis G sind unverändert.

## Neue Sätze und Köpfe

Alles steht im Namensraum `YangBounds.Rigid`. Die Bezeichnungen folgen A bis G:

- `F = RatFunc k`, ab den Blockprojektionen gilt `[CharP k 2]`;
- `hA : CaseA alg M` und `hf : DiagWitness M f`;
- `D = Dsp (rowT hA hf) (rowN hA hf)`, `u = finrank F (pairSp M f)`;
- `A n = blockOp hA hf n`;
- die Gerade L wird durch die Stelle `t ∈ Om M` vertreten, mit Normale `n = normal M t` und `z = zRow hf t`.

### Relationsraum R

```lean
def pairMap (M) (f) : ({t // t ∈ Om M} → F) →ₗ[F] Ten2 F × Ten2 F
  -- Fintype.linearCombination F (fun t => (rowQ M f t.1, rowP M f t.1))
def relSp (M) (f) : Submodule F ({t // t ∈ Om M} → F) := LinearMap.ker (pairMap M f)
theorem pairMap_apply (c) : pairMap M f c = ∑ t, c t • (rowQ M f t.1, rowP M f t.1)
theorem range_pairMap : LinearMap.range (pairMap M f) = pairSp M f
theorem finrank_relSp_add (hA) : finrank F (relSp M f) + finrank F (pairSp M f) = 10
```

### Blockprojektionen und Träger

```lean
def blkProj (hA) (hf) (P : Fin 3 → F) : Module.End F (rowSpace F)
  -- blockScalar (isInternal_Xblk hA hf) (fun Q => if Q.1 = P then 1 else 0)
theorem blkProj_self (hP : P ∈ Ypts M) (hx : x ∈ Xblk M f P) : blkProj hA hf P x = x
theorem blkProj_other (hQ : Q ∈ Ypts M) (hne : Q ≠ P) (hx : x ∈ Xblk M f Q) : blkProj hA hf P x = 0
theorem blkProj_of_mem (P) (hQ : Q ∈ Ypts M) (hx : x ∈ Xblk M f Q) :
    blkProj hA hf P x = if Q = P then x else 0
theorem blkProj_mem (P) (x) : blkProj hA hf P x ∈ Xblk M f P
theorem mem_Xblk_iff_blkProj (hP : P ∈ Ypts M) : x ∈ Xblk M f P ↔ blkProj hA hf P x = x
theorem blkProj_of_not_mem (hP : P ∉ Ypts M) (x) : blkProj hA hf P x = 0
theorem sum_blkProj (x) : ∑ P : Ypts M, blkProj hA hf P.1 x = x
theorem blkProj_blockOp (n P x) : blkProj hA hf P (blockOp hA hf n x) = (n ⬝ᵥ P) • blkProj hA hf P x
theorem blkProj_comm_T (P) : blkProj hA hf P ∘ₗ rowT hA hf = rowT hA hf ∘ₗ blkProj hA hf P
theorem blkProj_comm_N (P) : blkProj hA hf P ∘ₗ rowN hA hf = rowN hA hf ∘ₗ blkProj hA hf P
theorem blkProj_rowT, blkProj_rowN  -- pointwise versions
def blkSupp (hA) (hf) (x : rowSpace F) : Finset (Fin 3 → F)  -- {P ∈ Ypts | pr_P x ≠ 0}
theorem mem_blkSupp : P ∈ blkSupp hA hf x ↔ P ∈ Ypts M ∧ blkProj hA hf P x ≠ 0
theorem mem_iSup_blkSupp (x) : x ∈ ⨆ P ∈ blkSupp hA hf x, Xblk M f P
theorem XL_le_ker_blockOp (t) : XL M f t ≤ LinearMap.ker (blockOp hA hf (normal M t))
theorem ker_blockOp_normal (t) : LinearMap.ker (blockOp hA hf (normal M t)) = XL M f t
theorem blockOp_rowT, blockOp_rowN  -- A n (T x) = T (A n x), A n (N x) = N (A n x)
```

### G0 und Nr. 16

```lean
def G0At (hA) (hf) (k₀ : rowSpace F) (t : Fin 44) (s : F) : Prop :=
  A (n_t) z_t = s • k₀ ∧ A (n_t) (T z_t) = s • T k₀ ∧ A (n_t) (N z_t) = s • N k₀ ∧
    ∀ x y : F, A (n_t) (pencil T N x y z_t) = s • pencil T N x y k₀
def G0 (hA) (hf) (k₀) : Prop := ∀ t ∈ Om M, ∃ s : F, G0At hA hf k₀ t s

theorem G0At_of_eq (hz : blockOp hA hf (normal M t) (zRow hf t) = s • k₀) : G0At hA hf k₀ t s
theorem G0_of_eq_span (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) : G0 hA hf k₀
theorem G0At_unique (hk : k₀ ≠ 0) (h : G0At hA hf k₀ t s) (h' : G0At hA hf k₀ t s') : s = s'
theorem G0.exists_fun (h : G0 hA hf k₀) : ∃ s : Fin 44 → F, ∀ t ∈ Om M, G0At hA hf k₀ t (s t)

-- Item 16
theorem defect_line_G0 (hA) (hf) :
    finrank F (pairSp M f) = 7 ∧ finrank F (relSp M f) = 3 ∧
      ∃ k₀ : rowSpace F, k₀ ≠ 0 ∧ Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀ ∧ G0 hA hf k₀
theorem finrank_Ssl_eq_one (hA) (hf) : finrank F (Ssl M f) = 1
```

Für `defect_line_G0` übernehme ich `u = 7` und `dim D = 1` aus G (`defect_line`). Der Generator wird erst danach gewählt: ein `v ≠ 0` in `D` aus `defect_ne_bot`, dann `D = F ∙ v` über `Submodule.eq_of_le_of_finrank_eq` mit `finrank_span_singleton`. `dim R = 3` folgt aus dem Rangsatz für `pairMap` mit `card_Om_subtype` (F′).

### Blockgleichungen an einer Geraden

```lean
-- without division, for every point P
theorem G0_block (h : G0At hA hf k₀ t s) (P : Fin 3 → F) :
    (normal M t ⬝ᵥ P) • blkProj hA hf P (zRow hf t) = s • blkProj hA hf P k₀ ∧
    (normal M t ⬝ᵥ P) • blkProj hA hf P (rowT hA hf (zRow hf t)) = s • blkProj hA hf P (rowT hA hf k₀) ∧
    (normal M t ⬝ᵥ P) • blkProj hA hf P (rowN hA hf (zRow hf t)) = s • blkProj hA hf P (rowN hA hf k₀)
-- defective line: L avoids the support of k₀
theorem defective_avoids (h : G0At hA hf k₀ t s) (hs : s ≠ 0) (hon : OnL M t P) :
    blkProj hA hf P k₀ = 0 ∧ blkProj hA hf P (rowT hA hf k₀) = 0 ∧ blkProj hA hf P (rowN hA hf k₀) = 0
theorem defective_disjoint_supp (h : G0At hA hf k₀ t s) (hs : s ≠ 0) (hP : P ∈ blkSupp hA hf k₀) :
    ¬ OnL M t P
-- off the line, n(P) ≠ 0 only here
theorem G0_block_off (h : G0At hA hf k₀ t s) (hP : ¬ OnL M t P) :
    blkProj hA hf P (zRow hf t) = (s / (normal M t ⬝ᵥ P)) • blkProj hA hf P k₀ ∧ (… T …) ∧ (… N …)
```

### Nichtdefekte Geraden

```lean
theorem UL_le_XL_iff (hk : k₀ ≠ 0) (h : G0At hA hf k₀ t s) : UL hA hf t ≤ XL M f t ↔ s = 0
theorem nondefective_line (ht : t ∈ Om M) (h : G0At hA hf k₀ t 0) :
    UL hA hf t ≤ XL M f t ∧ finrank F (XL M f t) = 3 + min 5 (jL M f t) ∧
      ((marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧ jL M f t ≤ 5) ∨
        (finrank F (XL M f t) = 8 ∧ 5 < jL M f t))
theorem nondefective_line_of_span (hk : k₀ ≠ 0) (hD : Dsp … = F ∙ k₀) (ht : t ∈ Om M)
    (hle : UL hA hf t ≤ XL M f t) :
    G0At hA hf k₀ t 0 ∧ finrank F (XL M f t) = 3 + min 5 (jL M f t) ∧ (dichotomy as above)
```

Für s = 0 liefert H damit die Voraussetzung `h : U_L ≤ X_L` von `classify_line`, wie Zeile 17 des Bauplans es verlangt. Die Dichotomie ist dann die aus G. Die Dimensionsgleichung `dim X_L = 3 + min 5 j_L` folgt aus `finrank_UL_inf_XL_add`, `finrank_UL` und `rank_psi` (G).

## Abweichungen vom Bauplan

1. **Name `defect_line_G0` statt `defect_line`.** Der Name `defect_line` ist in G schon vergeben (`dim D = 1 ∧ u = 7`). Den Satz aus G übernehme ich und beweise ihn nicht neu.
2. **Reihenfolge der Konjunktion.** Es steht `u = 7 ∧ dim R = 3 ∧ ∃ k₀, k₀ ≠ 0 ∧ D = F ∙ k₀ ∧ G0 k₀`. Das ist der Inhalt des Bauplans, nur mit `k₀ ≠ 0` als eigenem Konjunkt.
3. **R als Kern auf `F^Ω`.** `R = ker pairMap` mit `pairMap c = Σ c_L (q_L, p_L)` auf `{t // t ∈ Om M} → F`. Der Bauplan nennt R den „Kern von pairSum“. `pairSum` gibt es in A bis G nicht. `pairMap` ist diese Abbildung.
4. **M(x) als `pencil T N x y`.** G0 verlangt `A_n M(x,y) z = s M(x,y) k₀` für alle x, y, also auch für `M(x) = pencil x 1`. Zusätzlich stehen die Gleichungen für `z`, `T z` und `N z` einzeln in `G0At`. Das ist stärker als der Bauplan, nicht schwächer.
5. **Skalar je Gerade.** `G0` lautet `∀ t ∈ Om M, ∃ s, G0At …`. Als Funktion gibt es den Skalar über `G0.exists_fun`, eindeutig ist er nach `G0At_unique`.
6. **Blockkoeffizienten über `blkProj`.** Der Bauplan spricht von „Blockkoeffizienten am Block“. Hier sind das die Bilder unter der Projektion `pr_P` auf `X P` längs der anderen Blöcke. Die drei Gleichungen stehen ohne Division in `G0_block`. Die Form mit `s / n(P)` folgt in `G0_block_off`, und nur dort wird `n(P) ≠ 0` verlangt, wie der Paketeintrag H es vorschreibt.
7. **Träger K.** Gefasst als `blkSupp hA hf k₀`, die Blockpunkte mit `pr_P k₀ ≠ 0`. „L meidet K“ ist `defective_disjoint_supp`. Die feinere Fassung `defective_avoids` gilt für jeden Punkt auf L, auch für Punkte außerhalb `Ypts`, und erfasst auch `T k₀` und `N k₀`.
8. **Nebenfolge Σδ = 11 nicht formalisiert.** Die Größen δ (Korang von π₀M_β) gehören zu Paket F (Nr. 13–14). Dafür gibt es keine Lean-Datei, nur F′. Laut Wegdatei Nr. 16 werden Σδ = 11 und der Schlupf 1 danach nicht gebraucht. Vom Schlupf ist die Form aus F′ formalisiert: `finrank_Ssl_eq_one` (`dim S_sl = 3u − 20 = 1`). Das ist die einzige Stelle, an der H hinter dem Bauplan zurückbleibt.
9. **Zusätzlich.** `UL_le_XL_iff` gibt die Umkehrung: Aus `U_L ≤ X_L` folgt `s = 0`. `ker_blockOp_normal` gibt `ker A(n_t) = X_L`.

Sonst ist keine Aussage abgeschwächt.

## Eingehende Nummern der Wegdatei

- **Nr. 9** (Blöcke, aus D): `Xblk`, `isInternal_Xblk`, `iSup_Xblk`, `rowTN_mem_Xblk`, `Ypts_zero`, `Xblk_eq_bot` (G).
- **Nr. 10** (aus E): `blockOp`, `blockOp_of_mem`, `blockOp_comm_T/N`, `blockOp_normal_mem_Dsp`, `blockScalar`, `blockScalar_of_mem`, `rowSpace_ext`, `Dsp`, `pairSp`.
- **Nr. 12** (über F′): `card_Om_subtype`, `finrank_Ssl`, und über G `defect_eq_one`.
- **Nr. 13–14:** Ihre Lean-Gestalt ist hier nur F′ (u ≥ 7). Spektralschnitt und Brent-Budget gehen nicht ein.
- **Nr. 15** (aus G): `defect_ne_bot`, `defect_line`, `mem_XL_of_blockOp`.
- **Nr. 17** (aus G, für die nichtdefekten Geraden): `classify_line`, `finrank_UL_inf_XL_add`, `finrank_UL`, `rank_psi`, `UL`, `XL`, `marks`, `jL`, `markSpan`.
- Für `pencil` geht `pencil_apply` aus D (Nr. 8) ein.
- Umgesetzt ist **Nr. 16**. Für Nr. 17 liefert H die Voraussetzung `U_L ≤ X_L` bei s = 0.

## Bau

Die Umgebung habe ich wie in den Berichten F′ und G eingerichtet:

- `elan` über `elan-init.sh`;
- `lean-4.36.0-linux.tar.zst` von GitHub, mit `zstandard` entpackt;
- `elan toolchain link` und `elan override set`, beides außerhalb des Repos;
- `lake exe cache get` (9117 Dateien).

Für die Läufe habe ich die dreizehn Dateien aus der Modulliste und `RigidG0H.lean` nach `lean/YangBounds/` kopiert. Ein erster `lake build YangBounds.RigidDefectG` baute den Hauptbaum und A bis G vor (Exit 0). Danach liefen drei Zwischenläufe mit `lake env lean YangBounds/RigidG0H.lean`:

1. **Exit 1.** Fehler: `Decidable (Q = P)` fehlte im Kopf von `blkProj_of_mem`, und `split_ifs` griff nicht. Behoben mit `blkProj_self` und `blkProj_other` als Grundlemmata und mit `open Classical in`.
2. **Exit 1.** Fehler:
   - `LinearMap.coeFn_sum` ist unbekannt, ersetzt durch `LinearMap.sum_apply`;
   - `rw [← sum_blkProj]` schrieb auch innen um, ersetzt durch `suffices`;
   - `sub_smul` und `finrank_eq_one_iff'` scheiterten an Instanzen von `RatFunc`, ersetzt durch `smul_left_injective` und `Submodule.eq_of_le_of_finrank_eq`.
3. **Exit 0**, ohne Fehler und ohne Warnung.

Danach habe ich die Bauprodukte aller vierzehn Rigid-Module und von `NineShortAnyChar` unter `lean/.lake/build` gelöscht. Vorher war jede Kopie bytegleich mit ihrer Quelle (`cmp`). Dann habe ich frisch gebaut:

```
cd lean
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD YangBounds.RigidCubicE YangBounds.RigidContractE YangBounds.RigidLiftE YangBounds.RigidQuotF2 YangBounds.RigidIncidenceG YangBounds.RigidQuarticG YangBounds.RigidDefectG YangBounds.RigidG0H
```

| Modul | Zeit |
|---|---|
| `NineShortAnyChar` | 2.1 s |
| `RigidFrameA` | 2.3 s |
| `RigidWitnessB` | 5.6 s |
| `RigidNormalC` | 4.8 s |
| `RigidRowD` | 8.1 s |
| `RigidBlockD` | 7.7 s |
| `RigidCubicE` | 3.7 s |
| `RigidContractE` | 4.5 s |
| `RigidLiftE` | 3.4 s |
| `RigidQuotF2` | 3.4 s |
| `RigidIncidenceG` | 4.0 s |
| `RigidQuarticG` | 11 s |
| `RigidDefectG` | 11 s |
| `RigidG0H` | 15 s |
| gesamt | `Build completed successfully (18425 jobs)`, real 1 min 22 s, Exit 0 |

Die Ausgabe zeigt zu `RigidG0H` keine Warnung und keinen Fehler. Eine Suche in der Datei nach `sorry`, `admit`, `native_decide`, `axiom` und `opaque` findet nichts. Wie die Pakete B bis G setzt die Datei `set_option linter.unusedSimpArgs false`.

Danach habe ich die vierzehn Kopien und ihre Bauprodukte entfernt. `git status` zeigt unter `lean/` nichts, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exit 0. Übrig bleibt nur das von Git ignorierte `lean/.lake/` mit dem Mathlib-Cache. Workflows habe ich nicht geändert.

SHA-256:

```
85f8a1ad685f075066e61f73dfaccda88e43000b7779518dcc6a1b936430f725  RigidG0H.lean
```

## Axiomausgabe

```
'YangBounds.Rigid.pairMap_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.range_pairMap' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_relSp_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_of_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_self' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_other' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_Xblk_iff_blkProj' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_of_not_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.sum_blkProj' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_blockOp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_comm_T' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_comm_N' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_rowT' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blkProj_rowN' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_blkSupp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_iSup_blkSupp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.XL_le_ker_blockOp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ker_blockOp_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_rowT' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.blockOp_rowN' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.G0At_of_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.G0_of_eq_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.G0At_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.G0.exists_fun' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defect_line_G0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Ssl_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.G0_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defective_avoids' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defective_disjoint_supp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.G0_block_off' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.UL_le_XL_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.nondefective_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.nondefective_line_of_span' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Hinweise für I

- **Import.** `public import YangBounds.RigidG0H` bringt A bis G mit. Alles steht in `@[expose] public section`. Für einen Bau müssen die Dateien der Modulliste in ihrer Reihenfolge kopiert werden.
- **Generator festhalten.** `obtain ⟨hu, hR, k₀, hk, hD, hG0⟩ := defect_line_G0 hA hf`. Wer einen anderen Generator braucht, nimmt `G0_of_eq_span hA hf hD` für jedes `k₀` mit `D = F ∙ k₀`. Die Skalare als Funktion liefert `G0.exists_fun hA hf hG0`.
- **k_P für G4 und Nr. 24.** Die Projektion von `k₀` auf den Block `P`, eingebettet in V, ist `blkProj hA hf P k₀`. Benutzbar sind:
  - `blkProj_mem`: sie liegt in `Xblk M f P`;
  - `blkProj_rowT` und `blkProj_rowN`: `T_P k_P = pr_P (T k₀)`, ebenso für N;
  - `sum_blkProj`: `k₀ = Σ_P k_P`;
  - `mem_blkSupp` für den Träger, `mem_iSup_blkSupp` für `k₀ ∈ X_K`.
- **G0 bei P außerhalb K (G4).** `G0_block` liefert für jede Gerade `n(P) • pr_P z = s • pr_P k₀` und dasselbe für T z und N z, ohne Division. Bei `P ∉ K` und `s ≠ 0` erzwingt das `n(P) = 0` oder `pr_P z = 0`. Bei `n(P) ≠ 0` gibt `G0_block_off` die Proportionalität mit `s / n(P)`.
- **Defekt oder nichtdefekt.** `UL_le_XL_iff hk h` entscheidet: `s = 0` genau dann, wenn `U_L ≤ X_L`. Für s = 0 liefert `nondefective_line` die Dichotomie aus G und `dim X_L = 3 + min 5 j_L`. Für s ≠ 0 liefert `defective_disjoint_supp`, dass L den Träger meidet.
- **R und Schlupf.** `relSp M f` mit `finrank = 3`, `pairMap_apply` für die Auswertung. `finrank_Ssl_eq_one` gibt `dim S_sl = 1`.
- **Fallstrick.** Bei Vektorräumen über `RatFunc k` scheiterten `sub_smul` auf Untermoduln und `finrank_eq_one_iff'` an Instanzen (`Module.Free` über `Ring.toSemiring`). `smul_left_injective F` und `Submodule.eq_of_le_of_finrank_eq` mit `finrank_span_singleton` gehen ohne Umweg.

## Was offen bleibt

In H ist kein Kopf offen. Nicht formalisiert ist nur die Nebenfolge Σδ = 11 (Abweichung 8), weil F mit den δ in Lean fehlt. An I und späteren Paketen habe ich nicht gearbeitet.
