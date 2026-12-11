Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zum Lean-Paket G des Starrheitssatzes (Quartik, Dichotomie, Defektgerade)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-g.md`, Grundlage `main` bei
Commit `53a1b23`.

## Gelesen

Gelesen habe ich `CLAUDE.md`, den Auftrag und die Leseliste:

- `codex-astra-a9-lean-bauplan.md`, Zeilen 15 und 17 sowie die Paketzeile G;
- `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`, Nr. 15 und 17;
- `chatgpt-a9-uomega7-defektgerade.md`, §2 mit C8–C10;
- `neon-gegenlesung-a9-dq.md`;
- die Lean-Dateien der Pakete A–E und F′ unter `paket-a9-{a,b,c,d,e,f2}/`.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Es gab keine Subagenten und keine Fremdmodelle. Ein Projektgedächtnis wurde mir nicht eingeblendet.

## Dateien

| Datei | Inhalt | Zeilen |
|---|---|---|
| `RigidIncidenceG.lean` | rein kombinatorische Inzidenzzählung (`IncidenceCount`, `IncidenceCount.false`), importiert nur Mathlib | 541 |
| `RigidQuarticG.lean` | Nr. 17: `finrank_XL`, `rank_psi`, `quartic_cut`, `finrank_UL`, `markSpan_props`, `classify_line` | 1140 |
| `RigidDefectG.lean` | Nr. 15: Kern von `A(n_t)`, `UL_le_XL_of_Dsp_eq_bot`, geometrische Eingaben, `incidenceCount`, `defect_ne_bot`, Korollar `defect_line` | 359 |

Der Bauplan schätzt 300–520 Zeilen. Es sind 2040 geworden. Den größten Teil nehmen die Rangrechnung mit `ψ` (Interpolation einschließlich Fernpunkt) und die vier Kapazitätsfälle der Zählung ein.

Die Modulliste `paket-a9-module.txt` hat am Ende drei eigene Zeilen unter `# Paket G` bekommen, in der Bauordnung Inzidenz, Quartik, Defekt. Die Pakete A–F′ sind unverändert.

## Neue Sätze und Köpfe

Alle Sätze stehen im Namensraum `YangBounds.Rigid`. Die Bezeichnungen folgen A–F′: `F = RatFunc k`, `[CharP k 2]`, `hA : CaseA alg M`, `hf : DiagWitness M f` und `t ∈ Om M` für die zehn Stellen bzw. Geraden.

### Definitionen (`RigidQuarticG`)

- `OnL M t P := normal M t ⬝ᵥ P = 0`. Die Blockpunkte auf der Geraden sind `ptsL M t := (Ypts M).filter (OnL M t)`.
- `XL M f t := ⨆ P ∈ ptsL M t, Xblk M f P`.
- `markPts M f t`: die `P ∈ ptsL` mit `ν ∈ G P`, wobei `ν = sqVec (normal M t)`. `marks` ist ihre Anzahl.
- `jPts M f t`: die `P ∈ ptsL` mit `¬ G P ≤ F ∙ ν`. `jL` ist ihre Anzahl.
- `UL hA hf t := span {z_t, T z_t, N z_t}` mit `z_t = zRow hf t`. Das ist der dreidimensionale Spann der Pfadkoeffizienten `λ (a², ab + ba, b²) ⊗ ν` (`zRow_coe`, `rowT_zRow_coe`, `rowN_zRow_coe`).
- `markSpan M f t := span {P² ⊗ ν : P ∈ markPts}`.
- `psiRow M t`: auf `V` die Kontraktion des letzten Faktors mit `a^[2]` und mit `b^[2]`.

### Nr. 17

```lean
theorem finrank_XL (hA) (hf) {t} (ht : t ∈ Om M) :
    finrank F (XL M f t) = marks M f t + jL M f t
theorem rank_psi (hA) (hf) {t} (ht : t ∈ Om M) :
    finrank F ((XL M f t).map (psiRow M t)) = min 5 (jL M f t)
theorem finrank_UL_inf_XL_add (hA) (hf) {t} (ht : t ∈ Om M) :
    finrank F ↥(UL hA hf t ⊓ XL M f t) + finrank F ((XL M f t).map (psiRow M t)) =
      finrank F (XL M f t)
theorem quartic_cut (hA) (hf) {t} (ht : t ∈ Om M) :
    finrank F (XL M f t) = marks M f t + jL M f t ∧
      finrank F ↥(UL hA hf t ⊓ XL M f t) = finrank F (XL M f t) - min 5 (jL M f t)
theorem finrank_UL (hA) (hf) {t} (ht : t ∈ Om M) : finrank F (UL hA hf t) = 3
theorem markSpan_props (hA) (hf) {t} (ht : t ∈ Om M) :
    markSpan M f t ≤ UL hA hf t ∧ finrank F (markSpan M f t) = marks M f t
theorem classify_line (hA) (hf) {t} (ht : t ∈ Om M) (h : UL hA hf t ≤ XL M f t) :
    (marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧ jL M f t ≤ 5) ∨
      (finrank F (XL M f t) = 8 ∧ 5 < jL M f t)
```

Der Beweisgang folgt C8–C10:

- `X_L` liegt im Bild von `Γ²(L) ⊗ F³` (`XL_le_phi`).
- Der Kern von `ψ` auf `X_L` ist `U_L ∩ X_L` (`UL_inf_XL`, mit `phiLin_ker` und `mem_UL_of_psi`).
- Das Bild von `ψ` auf `X_L` ist `span {v_P : P ∈ jPts}` mit `v_P = (t² P P, s² P P)` für `P = s a + t b` (`map_psiRow_XL`).
- Die Spur legt das Bild in fünf feste Vektoren (`psiL_mem_five`).
- Höchstens fünf der `v_P` sind unabhängig. Das liefert die homogene Interpolation `binary_vandermonde` einschließlich des Fernpunkts `s = 0` (`vq_indep`).
- Ein Zweierblock zählt bei `m` und bei `j` (`finrank_Gsp_eq`).

### Inzidenzzählung (`RigidIncidenceG`)

```lean
structure IncidenceCount (pts : Finset α) (lines : Finset β) (on mk : β → α → Prop)
    (w : α → ℕ) (pt : α → Prop) : Prop  -- card_lines, w_mem, sum_w, pt_pts, mk_on, two, one,
                                        -- four, meet, cubic, dich
theorem IncidenceCount.false (h : IncidenceCount pts lines on mk w pt) : False
```

Die Felder bedeuten im Einzelnen:

- zehn Geraden;
- Gewichte 1 oder 2 mit Summe 17;
- zwei verschiedene Geraden teilen höchstens einen Punkt;
- ein Punkt vom Gewicht 1 ist höchstens einmal markiert;
- durch jeden Punkt gehen höchstens vier Geraden;
- zwei Geraden treffen sich in einem Punkt `pt`;
- drei Punkte `pt` liegen nie zusammen auf allen zehn Geraden;
- jede Gerade ist regulär (drei Markierungen) oder Ausnahme (Gewicht 8 auf ihr).

Behandelt sind alle Fälle von `D = ⊥`:

- drei oder mehr Ausnahmen kosten mindestens 18 Dimensionen;
- bei zwei Ausnahmen braucht man außen 8 Markierungen, die Kapazität ist 6;
- bei einer Ausnahme braucht man außen 18 Markierungen, die Kapazität ist 17;
- ohne Ausnahme braucht man 30 Markierungen, die Kapazität ist höchstens 29, und 27, wenn fünf Punkte vierfach markiert sind.

Im Fall ohne Ausnahme gehen `meet` und `cubic` in drei Schritten ein:

- Zwei Punkte vom Grad vier liegen stets auf einer gemeinsamen Geraden (`join`). Sonst träfen sich die beiden Geraden, die keinen der beiden enthalten, in einem `Q`, und `P, P', Q` verletzten `cubic`.
- Drei Punkte vom Grad vier liegen nie auf einer Geraden (`not_collinear`).
- Also gibt es höchstens fünf Punkte vom Grad vier (`card_deg_four_le`). Bei fünf solchen hat jeder andere Punkt höchstens Grad zwei (`deg_le_two_of_five`), und die Kapazität fällt auf 27.

### Nr. 15 (`RigidDefectG`)

```lean
theorem mem_XL_of_blockOp (hA) (hf) (t) {x : rowSpace F}
    (hx : blockOp hA hf (normal M t) x = 0) : x ∈ XL M f t
theorem UL_le_XL_of_Dsp_eq_bot (hA) (hf) (hD : Dsp (rowT hA hf) (rowN hA hf) = ⊥) (t) :
    UL hA hf t ≤ XL M f t
theorem incidenceCount (hA) (hf) (hD : Dsp (rowT hA hf) (rowN hA hf) = ⊥) :
    IncidenceCount (Ypts M) (Om M) (OnL M) (fun t P => P ∈ markPts M f t)
      (fun P => finrank F (Gsp M f P)) (· ≠ 0)
theorem defect_ne_bot (hA) (hf) : Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥
theorem defect_line (hA) (hf) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 1 ∧ finrank F (pairSp M f) = 7
```

Die geometrischen Eingaben der Zählung sind diese:

- `normal_ne_smul`: Normalen verschiedener Stellen sind nicht proportional. `cubOm` ist surjektiv, und `cubMono (c • x) = c³ cubMono x`.
- `cross_normal_ne_zero` liefert `meet` mit `Q = n_t × n_t'`.
- `two_lines_two_points` liefert `two`, über `cross_ne_zero_of_zero` und `eq_smul_cross_of_dot` aus B.
- `marked_once` liefert `one`. In Charakteristik zwei erzwingt `ν ∥ ν'` schon `n ∥ n'` (`exists_smul_of_sqVec`).
- `four_through` ist `atMostFourThrough.{u,u}` mit `E = F`.
- `exists_line_avoiding` liefert `cubic`: `cub_unisolvent` auf `κ = mulLin X₁ (linLin X₂ X₃)`, mit `linLin_eq_zero` und `mulLin_eq_zero`.
- `sum_weights` liefert `dim V = 17`.
- `dich` kommt aus `classify_line` und `finrank_XL_eq_sum`.

`defect_line` ist das Korollar mit F′ (`defect_eq_one`): `u = 7` und `dim D = 1`.

## Abweichungen vom Bauplan

1. **Geraden als Stellen.** `L` wird durch die Stelle `t ∈ Om M` vertreten, mit `a = aPt M t`, `b = bPt M t` und `n = a × b`. Alle Sätze zu Nr. 17 tragen daher `(hA) (hf) (ht : t ∈ Om M)`. `U L` heißt `UL hA hf t`, weil `T` und `N` von `hA` und `hf` abhängen.
2. **`quartic_cut` mit natürlicher Subtraktion.** Die Gleichung steht wie im Bauplan mit `-` in `ℕ`. Sie folgt aus der additiven Form `finrank_UL_inf_XL_add` und `rank_psi`. Die Subtraktion schneidet nicht ab, denn `min 5 j_L` ist der Rang eines Bildes von `X_L`. Für H ist die additive Form exportiert.
3. **`defect_ne_bot` ohne Hypothese `hinc`.** Der Bauplan nimmt `hinc : D = ⊥ → ∀ L, U L ≤ XL L` als Voraussetzung. Hier ist `hinc` als `UL_le_XL_of_Dsp_eq_bot` bewiesen, und `defect_ne_bot` hat nur `hA hf`. Das ist eine Verstärkung. Der Beweis nutzt drei Bausteine:
   - `A(n_t) z_t ∈ D` (`blockOp_normal_mem_Dsp`, E);
   - die Vertauschbarkeit mit `T` und `N` (`blockOp_comm_T/N`, E);
   - `ker A(n_t) ⊆ X_L` (`mem_XL_of_blockOp`). Für diesen Schritt dient ein inverser Blockskalar mit `(n ⬝ᵥ P)⁻¹` außerhalb von `L`.
4. **Kapazitätsfälle ausgegliedert.** Sie stehen in einer eigenen Datei, `RigidIncidenceG`, als abstrakte Struktur über beliebigen Typen. Das Feld `meet` verlangt nur einen Schnittpunkt `Q` mit `pt Q` (hier `Q ≠ 0`), nicht `Q ∈ Ypts`. Das Hilfslemma `join` braucht keine Voraussetzung `P ≠ P'`.
5. **`XL` als Supremum über `ptsL`.** `X_L` ist `⨆ P ∈ ptsL, Xblk P`, mit `iSupIndep_Xblk'` über ganz `F³`. Blöcke außerhalb von `Ypts` sind `⊥`.
6. **`jL` über `G P ≰ F ν`.** `j` zählt die Blöcke mit nichtverschwindendem Bild modulo `F ν`, gefasst als `¬ Gsp M f P ≤ F ∙ ν`.

Keine Aussage ist gegenüber dem Bauplan abgeschwächt.

## Eingehende Wegdatei-Nummern

- **Nr. 7** (Normalenbasis, aus C): `cubOm_bijective`, `cub_unisolvent`, `atMostFourThrough`, `lam_ne_zero`, `cubMono_mulLin`, `mulLin_eq_zero`.
- **Nr. 8** (Blöcke, aus D): `Xblk`, `Gsp_props`, `iSup_Xblk`, `iSupIndep_Xblk`, `isInternal_Xblk`, `finrank_rowSpace`, `Ypts_zero`.
- **Nr. 9** (Zeilen und Operatoren, aus D/E): `rowZ`, `rowT`, `rowN`, `rowT_rowZ`, `rowN_rowZ`, `mem_rowSpace`.
- **Nr. 10** (Blockoperator und Defekt, aus E): `blockOp`, `blockOp_of_mem`, `blockOp_comm_T/N`, `blockOp_normal_mem_Dsp`, `blockScalar_of_mem`, `Dsp`, `pairSp`.
- **F′**: `defect_eq_one` für das Korollar.
- Umgesetzt sind **Nr. 17** (Quartikrang und Dichotomie) und **Nr. 15** (`D ≠ ⊥`), Nr. 17 vor Nr. 15.

## Bau

Umgebung:

- Toolchain `lean-4.36.0` nach `lean/lean-toolchain`;
- Mathlib aus `lake exe cache get`;
- `lakefile.toml`, `lake-manifest.json` und die Workflows unverändert (`git diff --exit-code` leer).

Für die Läufe habe ich die Dateien der Pakete A–G und `NineShortAnyChar.lean` (Paket 11) nach `lean/YangBounds/` kopiert. Vor dem Lauf habe ich ihre Bauprodukte gelöscht und dann alle dreizehn Module in einem `lake build` frisch gebaut:

| Modul | Zeit |
|---|---|
| `NineShortAnyChar` | 2.7 s |
| `RigidFrameA` | 2.8 s |
| `RigidWitnessB` | 5.6 s |
| `RigidNormalC` | 6.0 s |
| `RigidRowD` | 11 s |
| `RigidBlockD` | 6.9 s |
| `RigidCubicE` | 5.2 s |
| `RigidContractE` | 5.3 s |
| `RigidLiftE` | 3.4 s |
| `RigidQuotF2` | 3.0 s |
| `RigidIncidenceG` | 4.7 s |
| `RigidQuarticG` | 10 s |
| `RigidDefectG` | 12 s |
| gesamt | `Build completed successfully (18423 jobs)`, real 1 min 12 s, Exit 0 |

Die Läufe ergaben:

- Die Dateien von Paket G bauen ohne Fehler und ohne Warnung.
- `grep` findet in den drei Dateien weder `sorry` noch `native_decide`.
- Die Kopien waren vor dem Löschen byteweise gleich den abgelegten Dateien (`cmp`).

Danach habe ich die Kopien und ihre Bauprodukte unter `lean/.lake/build` entfernt. `git status` zeigt unter `lean/` nichts. Übrig bleibt nur das von Git ignorierte Verzeichnis `lean/.lake/` mit dem Mathlib-Cache. Die elan-Überschreibung für die Toolchain liegt außerhalb des Repos.

SHA-256:

```
ab3e6ac384d61846d8f3311feeb1a924148c9607f02b18262534448bde3288f8  RigidIncidenceG.lean
5504607e31d662a9d35e9e507ba70b0f11cefa253436252bd409381e3876a4c8  RigidQuarticG.lean
182385c585c6ae83fb368a43e91e30a2ac569fbf583fcb05840893b5c618cdad  RigidDefectG.lean
```

## Achsenausgabe

```
'YangBounds.Rigid.IncidenceCount.double_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.IncidenceCount.false' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.binary_vandermonde' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.vq_indep' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_XL' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.rank_psi' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quartic_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_UL' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.markSpan_props' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.classify_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.linLin_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_smul_of_sqVec' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.normal_ne_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_XL_of_blockOp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.UL_le_XL_of_Dsp_eq_bot' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_line_avoiding' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.incidenceCount' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defect_ne_bot' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defect_line' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Hinweise für H

- **Import.** `public import YangBounds.RigidDefectG` holt G samt A–F′. Alles steht in `@[expose] public section`.
- **Dichotomie je Gerade.** `classify_line hA hf ht h` braucht nur `h : UL hA hf t ≤ XL M f t`. Im regulären Fall liefert er `UL = markSpan`, also `U_L = span {P² ⊗ ν : P markiert}` mit genau drei markierten Punkten. Für `h` hilft `mem_XL_of_blockOp`: Jeder Vektor im Kern von `A(n_t)` liegt in `X_L`.
- **Ranglemmata einzeln.** `quartic_cut`, `rank_psi`, `finrank_UL_inf_XL_add`, `finrank_UL`, `markSpan_props` und `finrank_XL_eq_sum` stehen auch einzeln bereit.
- **`u = 7`.** `defect_line hA hf` liefert `finrank D = 1 ∧ finrank (pairSp M f) = 7` ohne weitere Voraussetzung. `defect_ne_bot hA hf` liefert `D ≠ ⊥`.
- **Geometrie.** Die Lemmata sind einzeln nutzbar: `normal_ne_smul`, `cross_normal_ne_zero`, `two_lines_two_points`, `marked_once`, `four_through`, `exists_line_avoiding`, `sum_weights`.
- **Fallstrick.** `local notation "V"` kollidiert mit benannten Argumenten `(V := …)`. Für Rangformeln auf Untermoduln von `rowSpace F` hilft `finrank_inf_ker_add_map` (generisch).
