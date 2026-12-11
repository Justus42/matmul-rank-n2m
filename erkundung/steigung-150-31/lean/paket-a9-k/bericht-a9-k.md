Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket K: Deformation und Defektbahn (Nr. 23 und 24 der Wegdatei, G7)

## Auftrag und Rahmen

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-k.md`. Gelesen habe ich nur `CLAUDE.md` und die Leseliste des Auftrags:

- den Bauplan, Zeilen 23, 24 und Zeile K;
- die Wegdatei, Nr. 23 und 24;
- aus der Wegdatei ρ = 3 (Fassung 2) die Stellen zu ρk = 3 und D⁺;
- G7 in Prosa;
- die Fable-Gegenlesung mit Lesenotiz;
- die Pakete A bis J, davon die Lean-Dateien in Auszügen sowie `bericht-a9-j.md` und die Hinweise für K in `bericht-a9-i.md`.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Es gab keine Subagenten und keine Fremdmodelle. Aus dem Projektgedächtnis war nichts eingeblendet.

Die Pakete A bis J sind unverändert. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und die Workflows sind unverändert. An `paket-a9-module.txt` habe ich am Ende nur den Block `# Paket K` mit zwei Zeilen angehängt.

## Ergebnis in Kürze

Zwei neue Lean-Dateien, ohne `sorry`.

- `RigidSliceK.lean` deckt Nr. 23 ab: `exception_slice`, `deformed_relations` und `exception_coords`.
- `RigidOrbitK.lean` deckt Nr. 24 ab: `defect_orbit`. Dazu kommt der Exportsatz `rho_three` (ρk = 3 für jeden Erzeuger k₀ von D).

Beide offenen Übergänge an Nr. 24 sind als eigene Sätze in Lean ausgeschrieben:
- G0 auf den übrigen acht Geraden: `zSum_mem_span_kP`;
- Injektivität von π₀ auf X P: `eq_zero_of_pi0_Xblk` und `Xblk_inf_Vinf_eq_bot`.

Die größte Abweichung vom Bauplan: Ich arbeite nicht über dem Körper F(t), sondern mit einem generischen Wert t ∈ F. Begründung siehe unten.

## Dateien

| Datei | Zeilen | SHA-256 |
|---|---|---|
| `RigidSliceK.lean` | 761 | `148e9305afcaf4a9a6b0e320349b9500699b79b10c2a594caf4413922b700756` |
| `RigidOrbitK.lean` | 223 | `ed8ec404530dbc64965b15e510a18bb80f8c4ea1a38b10187066934437179b14` |

Importe:
- `RigidSliceK` importiert `YangBounds.RigidMeetJ`, also transitiv A bis J.
- `RigidOrbitK` importiert `YangBounds.RigidSliceK`.

Namensraum: `YangBounds.Rigid`, wie in A bis J. Für alle Sätze gilt der Rahmen aus A bis J:
- `alg`, `M` mit `hA : CaseA alg M` und `hf : DiagWitness M f`;
- `F = RatFunc k` mit `[CharP k 2]`, wo nötig.

## Die Sätze, ihre Köpfe und die Abweichungen vom Bauplan

### Nr. 23, Datei `RigidSliceK.lean`

Neue Begriffe:

- `planeSpace M E := ker (piRow (normal M E))`. Das ist der Raum V_E = ker π_{n_E}.
- `rowQT M f t L := rowQ M f L + t • rowP M f L` ist die Zeile von q′ = q + t p. `qSumT M f t` ist die zugehörige Summenabbildung `({L // L ∈ Om M} → F) →ₗ Ten2 F`.
- `coefD M E t L := normal M E ⬝ᵥ (aPt M L + t • bPt M L)`, also D_E(L) = n_E·(a_L + t b_L). `diagD M E t` ist die Diagonalabbildung c ↦ (L ↦ coefD E t L · c L).
- `Generic M t :=`
  - `(∀ s ∈ Yset M, t * bVec M 0 s ≠ 1)`, und
  - `∀ E ∈ Om M, ∀ L ∈ Om M, E ≠ L → coefD M E t L ≠ 0`.
- `Cex hA hf E := (XL M f E).comap (lSum hA hf)`. Das ist C_E wie im Bauplan.

Hauptsätze:

```lean
theorem exception_slice (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) :
    XL M f E = planeSpace M E ∧ finrank F ↥(Alt F ⊓ XL M f E) = 3 ∧
      finrank F (Cex hA hf E) = 4 ∧ (Cex hA hf E).map (zSum hf) ≤ XL M f E

theorem deformed_relations (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) {t : F} (ht : Generic M t) :
    LinearMap.ker (qSumT M f t) = relSp M f ∧ (Cex hA hf E).map (diagD M E t) = relSp M f ∧
      finrank F (Cex hA hf E) = 4

theorem exists_generic (hA : CaseA alg M) (hf : DiagWitness M f) : ∃ t : F, Generic M t

theorem exception_coords (hA : CaseA alg M) (hf : DiagWitness M f)
    (L : {L // L ∈ Om M}) (hL : L.1 ∈ excSet hA hf) :
    (∀ c ∈ relSp M f, c L = 0) ∧ ∀ c ∈ LinearMap.ker (lSum hA hf), c L = 0
```

Beweisgang in Lean:

1. **`XL_eq_planeSpace`.** Zuerst X_E ≤ V_E. Die Gleichheit folgt über die Dimension: `finrank_XL_of_exceptional` aus J gibt 8, und `finrank_ker_piRow` gibt 8. Letzteres folgt aus der Surjektivität von π_n (`piRow_surjective`), mit explizitem Urbild.
2. **Untere Schranke für 𝒜 ∩ X_E.** Die gemischten Tensoren sym3(symT a_E b_E) g liegen in 𝒜 ∩ X_E (`mixMap`). Daraus folgt dim (𝒜 ∩ X_E) ≥ 3, also dim C_E = 1 + dim (𝒜 ∩ X_E) ≥ 4 (`finrank_Cex`).
3. **Nebenbefund.** `map_Cex_zSum_le`: z(C_E) ⊆ X_E. Das läuft über `blockOp` (Paket H).
4. **Injektivität von x² + x y T + y² N bei (1, t)** (`pencil_one_injective`). Grundlage ist die Begleiteigenbasis aus Paket D: Ist t·β_s ≠ 1 für alle s ∈ Y, dann ist I + tT + t²N injektiv. Das allgemeine Eigenbasis-Lemma heißt `eq_zero_of_eigenbasis`.
5. **Rang von q′.** Aus dieser Injektivität und `finrank_AQ` folgt rank q′ ≥ 7 (`seven_le_finrank_range_qSumT`). Mit R ≤ ker q′ (`relSp_le_ker_qSumT`) und dim R = 3 (`defect_line_G0`, H) ergibt sich ker q′ = R (`ker_qSumT_eq`).
6. **Abbildung D_E.** D_E bildet C_E nach ker q′ = R ab (`diagD_mem_ker_qSumT`). Ihr Kern hat höchstens Dimension 1, weil coefD E t L ≠ 0 für L ≠ E (`finrank_ker_diagD_le`). Mit dim C_E ≥ 4 und dim R = 3 folgt D_E(C_E) = R und dim C_E = 4. Daraus folgt dim (𝒜 ∩ X_E) = 3.
7. **Rückgabe nach F** (`exception_coords`). Für c ∈ R gilt c = D_E(c′) mit c′ ∈ C_E. Die E-Koordinate ist dann coefD E t E · c′_E = 0, denn n_E·a_E = n_E·b_E = 0 (`coefD_self`). Für c ∈ ker lSum gilt (D_E c) ∈ R, also ist (D_E c)_L = 0 an der jeweils anderen Ausnahme L. Wegen coefD E t L ≠ 0 folgt c_L = 0 (`relSp_coord_exception`).

**Abweichungen bei Nr. 23:**

1. **Generisches t ∈ F statt Erweiterung nach F(t).**
   - *Was sich ändert:* Der Bauplan erweitert R und C_E nach F(t). Ich wähle stattdessen ein t ∈ F, für das `Generic M t` gilt. Weil F = k(x) unendlich ist (`infinite_ratFunc`), gibt es ein solches t. Das zeigt `exists_generic`, indem es endlich viele verbotene Werte vermeidet.
   - *Warum keine Abschwächung:* Die Aussagen über F(t) dienen im Bauplan nur der Rückgabe nach F, und die Rückgabe `exception_coords` ist wörtlich die Aussage des Bauplans über F. Der Weg über F(t) bräuchte in Lean einen Basiswechsel samt Kern- und Rangvergleich für alle beteiligten Abbildungen. Mit dem generischen t entfällt das. Die Determinantenaussage „konstanter Term eins“ wird ersetzt durch „t·β_s ≠ 1 für alle s“. Das ist dieselbe Nicht-Nullstellen-Bedingung, ausgewertet an einer Stelle.
   - *Folge für die Bezeichnungen:* `Rext` und `Cext` aus dem Bauplan werden zu `relSp M f` und `Cex hA hf E`.
2. **Zusätzliche Hypothese und Konjunktion in `deformed_relations`.** Der Satz hat die zusätzliche Hypothese `ht : Generic M t`. Er gibt außerdem `finrank F (Cex hA hf E) = 4` zurück, weil dieser Wert in seinem Beweis anfällt.
3. **Index der Ausnahme.** Statt eines Index i ∈ {1, 2} trägt jeder Satz die Hypothese `E ∈ excSet hA hf`. Damit gilt er für beide Ausnahmen. In `exception_coords` ist der Index ein Element `L : {L // L ∈ Om M}`, damit `c L` direkt die Koordinate in `{L // L ∈ Om M} → F` ist.
4. **Name des Raums.** `planeSpace` ist als Kern von π_{n_E} definiert. Die Gleichheit mit dem Bauplan-Ausdruck steht in der ersten Konjunktion von `exception_slice`.

### Nr. 24, Datei `RigidOrbitK.lean`

Neue Begriffe:

- `Dplus hA hf k₀ := span F (Set.range ![k₀, rowT hA hf k₀, rowN hA hf k₀])`, das ist D⁺ = ⟨k₀, T k₀, N k₀⟩.
- `rhoK hA hf k₀ := finrank F (Dplus hA hf k₀)`, das ist ρk.

Hauptsätze:

```lean
theorem defect_orbit (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {k₀ : rowSpace F} (hk : k₀ ≠ 0)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀)
    {c : {L // L ∈ Om M} → F} (hc : c ∈ LinearMap.ker (lSum hA hf)) (hc0 : c ≠ 0) :
    zSum hf c ≠ 0 ∧ zSum hf c ∈ F ∙ blkProj hA hf P k₀ ∧
      rowT hA hf (blkProj hA hf P k₀) = 0 ∧
      LinearIndependent F ![blkProj hA hf P k₀, rowN hA hf (blkProj hA hf P k₀)] ∧
      rowT hA hf k₀ ≠ 0 ∧ rhoK hA hf k₀ = 3

theorem rho_three (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F} (hk : k₀ ≠ 0)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) :
    rhoK hA hf k₀ = 3 ∧ LinearIndependent F ![k₀, rowT hA hf k₀, rowN hA hf k₀] ∧
      rowT hA hf k₀ ≠ 0
```

Daneben gibt es `defect_orbit'`. Es ist `defect_orbit` und gibt zusätzlich `LinearIndependent F ![k₀, rowT hA hf k₀, rowN hA hf k₀]` zurück.

Beweisgang in Lean:

1. z(c) ≠ 0 und z(c) ∈ ker T kommen aus `zSum_mem_ker_rowT` (I). Mit `ker_rowT_le_Xblk` (J) folgt z(c) ∈ X P.
2. **G0 auf den übrigen acht Geraden** (`zSum_mem_span_kP`). Es gilt z(c) = pr_P z(c) = Σ c_L pr_P z_L.
   - Für die beiden Ausnahmen ist c_L = 0 nach `exception_coords`.
   - Jede andere Gerade L ∈ Ω geht nicht durch P. Denn nach `onL_singular_iff` (J) liegt P genau auf den Ausnahmegeraden.
   - Für diese Geraden gibt `G0_block_off` (H) die Aussage pr_P z_L ∈ F k_P, zusammen mit `G0_of_eq_span` (H) aus D = F k₀.

   Ob eine Gerade defekt ist oder nicht, spielt dabei keine Rolle: beide Sätze aus H und J gelten für jede Gerade außerhalb von `excSet`.
3. Aus z(c) = μ k_P mit μ ≠ 0 folgen k_P ≠ 0 und T k_P = 0. Damit ist der Satz `singular_kernel_indep` (I) anwendbar, und `kP_pair_indep` liefert die Unabhängigkeit von k_P und N k_P.
4. **Injektivität von π₀ auf X P** (`eq_zero_of_pi0_Xblk`). Ein Element von X P hat die Form P² ⊗ g. Wegen P₀ = 1 gilt π₀(P² ⊗ g) = P ⊗ g, und damit ist π₀ auf X P injektiv. Mit `Ypts_zero` (D) folgt X P ∩ V∞ = 0 (`Xblk_inf_Vinf_eq_bot`).
5. **T k₀ ≠ 0.** Wäre T k₀ = 0, dann läge k₀ in ker T ≤ X P. Zugleich gilt k₀ ∈ D ≤ V∞ (`Dsp_le_Vinf`, E). Also wäre k₀ = 0.
6. **Unabhängigkeit von k₀, T k₀, N k₀.** Man wendet pr_P auf eine lineare Relation an. Es gilt pr_P T = T pr_P und pr_P N = N pr_P (`blkProj_rowT`, `blkProj_rowN`, H). Mit T k_P = 0 bleibt eine Relation zwischen k_P und N k_P. Deren Koeffizienten verschwinden, und danach auch der Koeffizient von T k₀. Es folgt ρk = 3 (`finrank_span_eq_card`).
7. **`rho_three`.** Der singuläre Punkt kommt aus `exists_singular` (J). Ein c ≠ 0 in ker lSum gibt es, weil `finrank_ker_lSum` (I) die Dimension 1 liefert.

**Abweichungen bei Nr. 24:**

1. **k_P als Element von V.** k_P steht als `blkProj hA hf P k₀ : rowSpace F`, also als Projektion von k₀ auf den Block, eingebettet in V. Das ist die Lesart des Bauplans („eingebettet in V“).
2. **`TP P kP` und `NP P kP`.** Beide stehen als `rowT hA hf kP` und `rowN hA hf kP`. Weil kP ∈ X P liegt und pr_P mit T und N vertauscht (H), stimmen die eingeschränkten Operatoren auf kP mit T und N überein. Ein eigener Blockoperator wird nicht eingeführt.
3. **Hypothesen statt fester Daten.** P, k₀ und ρk sind keine global festgelegten Daten. Der Satz trägt sie als Hypothesen:
   - `hP : Singular hA hf P` (P ist der singuläre Punkt aus J);
   - `hk : k₀ ≠ 0`;
   - `hD : Dsp … = F ∙ k₀` (k₀ erzeugt D).

   ρk ist `rhoK hA hf k₀`. Nach `rho_three` hängt der Wert 3 nicht von der Wahl des Erzeugers ab.
4. **Mehr als im Bauplan.** Zusätzlich gibt es `rho_three`, das ohne c und P auskommt, und `defect_orbit'` mit der Unabhängigkeit von k₀, T k₀, N k₀.

Keine Aussage des Bauplans wurde abgeschwächt.

## Eingehende Nummern der Wegdatei

Die Nummern stammen aus den Bauplanzeilen. Für Nr. 23 sind es 7–9, 16–18 und 22, für Nr. 24 sind es 10, 16, 18–20 und 22–23. Welche Nummer zu welchen Lean-Sätzen gehört, habe ich selbst zugeordnet.

| Nummer | Herkunft | benutzte Lean-Sätze |
|---|---|---|
| 7–9 | Begleitmatrix, Eigenbasis | `companion_apply`, `companion_eigVec`, `coe_eigenBasis`, `Ypts_zero` (D) |
| 10 | π₀, V∞, D | `pi0_apply`, `mem_Vinf`, `Dsp_le_Vinf` (E); `sqTens_apply`, `pureSq_apply` (D) |
| 16 | G0 | `G0_of_eq_span`, `G0_block_off`, `defect_line_G0` (H) |
| 17–18 | Summenabbildungen, Rang | `lSum_eq`, `finrank_ker_lSum`, `zSum_mem_ker_rowT`, `finrank_AQ`, `tens_mem_AQ`, `mem_Alt` (I); Blockoperator `ker_blockOp_normal`, `XL_le_ker_blockOp`, `blkProj_*` (H) |
| 19–20 | singulärer Kern | `singular_kernel_indep`, `mem_Ypts_of_singular` (I) |
| 22 | singulärer Schnitt | `exists_singular`, `onL_singular_iff`, `ker_rowT_le_Xblk`, `mem_excSet`, `finrank_XL_of_exceptional` (J) |
| 23 | eigene Datei | Eingang für Nr. 24: `exception_coords` |

Aus B und F2 kommen außerdem `eq_smul_cross_of_dot`, `two_eq_zero_ratFunc`, `card_Om_subtype`, `finrank_QCoord` und `bq`.

## Stand der beiden offenen Übergänge an Nr. 24

- **G0 auf den übrigen acht Geraden.** Ausgeschrieben in `zSum_mem_span_kP`. Der Übergang braucht nicht, dass die acht Geraden „nicht defekt“ sind. Er braucht nur, dass sie nicht durch P gehen (`onL_singular_iff`, J), und dazu `G0_block_off` (H). Kein Rest ist offen.
- **Injektivität von π₀ auf X P.** Ausgeschrieben in `eq_zero_of_pi0_Xblk` (P₀ = 1, elementar) und `Xblk_inf_Vinf_eq_bot`. Kein Rest ist offen.

Beide Übergänge laufen in Lean ohne `sorry` durch. Über Status und Prüfung sagt das nichts.

## Bau

Die Umgebung ist dieselbe wie in Bericht J:
- `elan`;
- `lean-4.36.0-linux` von GitHub, mit `elan toolchain link` verknüpft;
- `elan override set` außerhalb des Repos, nach den Läufen mit `elan override unset` wieder entfernt;
- `lake exe cache get`.

Für die Läufe habe ich die 21 Dateien der Modulliste (Paket 11, A bis J, Paket 354/73) und die beiden neuen Dateien nach `lean/YangBounds/` kopiert. Alle 23 Kopien habe ich mit `cmp` gegen die Quellen geprüft, ohne Abweichung.

**Lauf 1.** Er baute die 21 Abhängigkeiten in einem Lauf frisch: Exit 0, `Build completed successfully (18441 jobs)`, Wandzeit 5 min 57 s. Der Lauf dauerte länger als in Bericht J, weil dabei auch Module des Hauptbaums gebaut wurden.

**Lauf 2.** Vorher habe ich die Bauprodukte von `RigidSliceK` und `RigidOrbitK` gelöscht. Dann:

```
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD YangBounds.RigidCubicE YangBounds.RigidContractE YangBounds.RigidLiftE YangBounds.RigidQuotF2 YangBounds.RigidIncidenceG YangBounds.RigidQuarticG YangBounds.RigidDefectG YangBounds.RigidG0H YangBounds.RigidRanksI YangBounds.RigidSingularI YangBounds.RigidSupportI YangBounds.SlopePairSpacePlus YangBounds.RigidLineJ YangBounds.RigidCountJ YangBounds.RigidMeetJ YangBounds.RigidSliceK YangBounds.RigidOrbitK
```

Exit 0, `Build completed successfully (18445 jobs)`, Wandzeit 71 s. Die 21 Abhängigkeiten wurden aus Lauf 1 wieder abgespielt, die beiden K-Module frisch gebaut. Es gab keine Warnung und keinen Fehler in den K-Modulen.

| Modul | Lauf 1 | Lauf 2 |
|---|---|---|
| `NineShortAnyChar` | 2,2 s | abgespielt |
| `RigidFrameA` | 3,1 s | abgespielt |
| `RigidWitnessB` | 6,4 s | abgespielt |
| `RigidNormalC` | 6,2 s | abgespielt |
| `RigidRowD` | 10 s | abgespielt |
| `RigidBlockD` | 8,5 s | abgespielt |
| `RigidCubicE` | 4,5 s | abgespielt |
| `RigidContractE` | 6,1 s | abgespielt |
| `RigidLiftE` | 4,7 s | abgespielt |
| `RigidQuotF2` | 3,9 s | abgespielt |
| `RigidIncidenceG` | 9,6 s | abgespielt |
| `RigidQuarticG` | 13 s | abgespielt |
| `RigidDefectG` | 16 s | abgespielt |
| `RigidG0H` | 19 s | abgespielt |
| `RigidRanksI` | 7,6 s | abgespielt |
| `RigidSingularI` | 14 s | abgespielt |
| `RigidSupportI` | 7,8 s | abgespielt |
| `SlopePairSpacePlus` | 7,0 s | abgespielt |
| `RigidLineJ` | 5,2 s | abgespielt |
| `RigidCountJ` | 4,0 s | abgespielt |
| `RigidMeetJ` | 7,2 s | abgespielt |
| `RigidSliceK` | – | 56 s |
| `RigidOrbitK` | – | 6,6 s |

Vor dem Commit habe ich nach `sorry`, `admit`, `native_decide` und `axiom` gesucht, in beiden Dateien ohne Treffer.

Danach habe ich alle 23 Kopien und ihre Bauprodukte unter `lean/.lake/build` entfernt. `git status` zeigt unter `lean/` nichts. `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` ist leer.

## Axiomausgabe

Am Ende jeder Datei steht ein `#print axioms` für jeden neuen Satz, insgesamt 52 Zeilen (45 in `RigidSliceK`, 7 in `RigidOrbitK`). Ausgabe aus Lauf 2:

- `sym3_symT_diag` hängt ab von `[propext, Quot.sound]`.
- Alle übrigen 51 Sätze hängen ab von `[propext, Classical.choice, Quot.sound]`:
  - `RigidSliceK`: `piRow_surjective`, `finrank_ker_piRow`, `sym3_symT_mem`, `symT_ne_zero`, `sym3L_symT_injective`, `contr_sym3_symT`, `eq_zero_of_eigenbasis`, `qSumT_apply`, `coefD_eq`, `coefD_self`, `infinite_ratFunc`, `XL_le_planeSpace`, `finrank_planeSpace`, `XL_eq_planeSpace`, `rowTN_mem_XL`, `mixMap_injective`, `mixMap_mem`, `three_le_finrank_Alt_inf_XL`, `ker_lSum_le_Cex`, `finrank_Cex`, `single_mem_Cex`, `zSum_mem_XL_of_mem_Cex`, `map_Cex_zSum_le`, `companion_pair_apply`, `companion_pair`, `pencil_one_injective`, `pencil_zRow_coe`, `piRow_pencil_zRow`, `relSp_le_ker_qSumT`, `tens_add_right`, `tens_smul_right`, `map_AQ_quotMap_T`, `finrank_AQ_inf_T`, `map_range_pencil_zSum_le`, `seven_le_finrank_range_qSumT`, `ker_qSumT_eq`, `diagD_mem_ker_qSumT`, `finrank_ker_diagD_le`, `not_dot_both_zero`, `exists_generic`, `deformed_relations`, `exception_slice`, `relSp_coord_exception`, `exception_coords`;
  - `RigidOrbitK`: `eq_zero_of_pi0_Xblk`, `Xblk_inf_Vinf_eq_bot`, `zSum_mem_span_kP`, `kP_pair_indep`, `defect_orbit'`, `defect_orbit`, `rho_three`.

Kein Satz hängt von einem anderen Axiom ab.

## Hinweise für Paket L

- `rho_three hA hf hk hD` liefert ρk = 3, die Unabhängigkeit von k₀, T k₀, N k₀ und T k₀ ≠ 0. Gebraucht werden nur ein Erzeuger k₀ von D und `hk : k₀ ≠ 0`. Ein singulärer Punkt oder ein c ist nicht nötig.
- `Dplus hA hf k₀` und `rhoK hA hf k₀` sind die Definitionen von D⁺ und ρk. Mit `rhoK = 3` gilt `finrank F (Dplus hA hf k₀) = 3` per `rfl`-Entfaltung.
- `exception_coords` gibt beide Nullkoordinaten über F, für R und für ker lSum, an jeder Ausnahme.
- `exception_slice` gibt X_E = V_E, dim (𝒜 ∩ X_E) = 3, dim C_E = 4 und z(C_E) ⊆ X_E.
- `XL_eq_planeSpace` und `finrank_planeSpace` (= 8) stehen auch einzeln zur Verfügung.
- `eq_zero_of_pi0_Xblk` und `Xblk_inf_Vinf_eq_bot` geben die Injektivität von π₀ auf jedem Block über einem Punkt mit P₀ = 1, nicht nur am singulären Punkt.
- `defect_orbit` und `defect_orbit'` stehen in der Form des Bauplans bereit.
- `Generic`, `exists_generic`, `pencil_one_injective` und `ker_qSumT_eq` lassen sich wiederverwenden, wenn L eine andere Deformation braucht.
- Beide Dateien beginnen mit `module` / `public import` / `@[expose] public section`, wie A bis J. Paket L importiert `YangBounds.RigidOrbitK`.

## Grenzen

- Alles hier ist ungeprüft und hat keinen Status. Ein erfolgreicher Bau sagt nichts darüber, ob die Lean-Aussagen die Prosa treu wiedergeben.
- Die Abweichung „generisches t ∈ F statt F(t)“ ist eine Entscheidung dieses Pakets. Eine Prüfung muss sie gesondert ansehen.
- Ich habe die Bezeichnungen der Wegdatei auf die Lean-Namen aus A bis J abgebildet. Wo die Wegdatei Blockoperatoren T_P, N_P nennt, steht in Lean T, N auf Elementen von X P.
- An L oder später habe ich nicht gearbeitet. Actions habe ich nicht beobachtet.
