Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket J: Geradenträger und singulärer Schnitt (Nr. 21 und 22 der Wegdatei)

## Auftrag und Rahmen

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-j.md`. Er gilt außerhalb der Stufen. Ich habe nach seiner Leseregel gelesen, also `CLAUDE.md` und die Leseliste:

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`, ganz, mit Schwerpunkt auf den Zeilen 21 und 22 und der Zeile J der Pakettabelle. Die Zeilen 23 bis 25 und die Pakete K und L habe ich nur für die Schnittstelle gelesen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`, ganz, gebraucht habe ich Nr. 21 und 22.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, ganz, gebraucht habe ich G5 und G6.
- Die Pakete A bis I unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g,h,i}/`. Ganz gelesen habe ich `bericht-a9-i.md`, `bericht-a9-e.md` bis zu den Hauptsätzen und `RigidCubicE.lean`. Von den übrigen Lean-Dateien habe ich die Köpfe gelesen und gezielt einzelne Beweise.

Für Namen habe ich außerdem kurz in den Bestand unter `lean/YangBounds/` gesehen: `K327Defs` (`KOn`, `Yset`, `Om`), `R328Fasern:47` (`fas_mem_Y_or_Om`), `K327Decomp:40` (`decomp_aVec_zero`). Dazu kamen einzelne Mathlib-Lemmata.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Ich habe keine Subagenten vergeben und keine Fremdmodelle befragt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

- Beide Nummern sind ohne `sorry` umgesetzt. Kein Kopf ist offen.
- Nr. 21: `no_line_support` (G5).
- Nr. 22: `two_exceptions` und `singular_intersection` (G6).
- Alle 32 neuen Sätze hängen genau von `propext`, `Classical.choice` und `Quot.sound` ab.
- Zur Frage nach dem Erweiterungskörper: G5 und G6 brauchen die Aussage „keine gemeinsame invariante Gerade“ nicht, weder über F noch über einer Erweiterung. Ich habe sie deshalb nicht nachgezogen. Begründung im Abschnitt „Erweiterungskörper“.

## Dateien

Alle neuen Dateien liegen unter `erkundung/steigung-150-31/lean/paket-a9-j/`:

| Datei | Inhalt | importiert | Zeilen | SHA-256 |
|---|---|---|---:|---|
| `RigidLineJ.lean` | Nr. 21, G5 | `RigidCubicE` (E) | 326 | `f5a8f45cff3abad39248ed0a282dcd7c7d7eab6305f62e1a565ee38642f53da2` |
| `RigidCountJ.lean` | Nr. 22, endliche Zählung der Ausnahmen | `RigidSupportI` (I), `RigidLineJ` | 173 | `b356b72acc989346538ec03ab95a954508400a84b5322c7113e8ff583eeb11b8` |
| `RigidMeetJ.lean` | Nr. 22, G6 | `RigidCountJ` | 302 | `0be7a7e4dc996b7348e22ba6c2f20bc3b1e44e8a000ad06d622cdd1ed99ba849` |
| `bericht-a9-j.md` | dieser Bericht | | | |

Die Zeilenzahlen enthalten die `#print axioms`-Zeilen.

In `erkundung/steigung-150-31/lean/paket-a9-module.txt` habe ich nur einen Block angehängt: eine Leerzeile, `# Paket J` und die drei Pfade in Bauordnung. Die Pakete A bis I sind unverändert. `lakefile.toml`, `lake-manifest.json` und die Workflows sind ebenfalls unverändert.

Die drei Lean-Dateien enthalten kein `sorry`, kein `admit`, kein `native_decide`, keine `axiom`-Deklaration und kein `opaque`. Geprüft habe ich das mit `grep`, ohne Treffer.

## Die Sätze, ihre Köpfe und die Abweichungen vom Bauplan

Alle Sätze stehen im Namensraum `YangBounds.Rigid`. Die Abschnittsvariablen sind wie in A bis I gesetzt: `k` ist ein Körper, `[CharP k 2]` gilt, `F = RatFunc k`, `M` ist ein Algorithmus mit `hA : CaseA alg M` und `hf : DiagWitness M f`. `S` ist `subP1 M (J M)`.

### Nr. 21, `no_line_support` (G5), Datei `RigidLineJ.lean`

```lean
def sitesOn (M : BilinearAlgorithm K 3 2 m r) (ℓ : Fin 3 → K) : Finset (Fin r) :=
  Finset.univ.filter fun t => ℓ ⬝ᵥ aPt M t = 0

theorem no_line_support (hA : CaseA alg M) (hf : DiagWitness M f) {ℓ : Fin 3 → F}
    (hℓ : ℓ ≠ 0) : subP1 M (J M) ⊓ KOn (K := F) (sitesOn M ℓ) = ⊥

theorem eq_zero_of_line_support (hA : CaseA alg M) (hf : DiagWitness M f) {ℓ : Fin 3 → F}
    (hℓ : ℓ ≠ 0) {v : V} (hv : v ∈ subP1 M (J M))
    (hoff : ∀ t, ℓ ⬝ᵥ aPt M t ≠ 0 → v t = 0) : v = 0
```

Weitere Sätze:

- `formal_line_identity`, über jedem Körper K und jedem K-Modul E. Seien `f : Fin 3 → E` linear unabhängig und `ℓ ≠ 0`. Gelten die zehn Koordinatengleichungen von `ℓ · Q = g · R₀` mit `R₀ = f₀X₀² + f₁X₁² + f₂X₂²`, dann gibt es `c` mit `g = c • ℓ` und `Q = c · R₀`.
- `mulLinQ M ℓ Q` ist `ℓ₀·X₀Q + ℓ₁·X₁Q + ℓ₂·X₂Q` in den Kubikkoordinaten von `ev₃`. Dazu gehören `ev3_mulLinQ`, `ev3_mulLinQ_eq_zero` und `coords_of_mulR_eq`.
- `lin3_eq_zero`, `eq_zero_of_smul_pair` und `mem_sitesOn`.

Beweisweg:

1. Sei `v = ev₂ Q ∈ S`, getragen auf `sitesOn ℓ`. Mit `a₀ = 1` ist `ev₃(ℓ·Q) = ℓ(a)·v`. Das ist an jeder der 44 Stellen null: auf der Geraden wegen `ℓ(a_t) = 0`, sonst wegen `v_t = 0`.
2. Nach Nr. 11 (`cubic_kernel_eq`) gilt `ℓ·Q = mulR f g` für ein `g`.
3. `g` ist proportional zu `ℓ`. Ich werte die Identität am Punkt `ℓ_j e_i − ℓ_i e_j` der Geraden aus, als Linearkombination der zehn Koordinatengleichungen. Das ergibt `(g_i ℓ_j − g_j ℓ_i) • (ℓ_j² f_i + ℓ_i² f_j) = 0`. Ist `(ℓ_i, ℓ_j) ≠ 0`, dann verschwindet der zweite Faktor nicht, weil die f linear unabhängig sind. Also ist `g_i ℓ_j = g_j ℓ_i` für alle Paare.
4. Damit ist `ℓ·(Q − c R₀) = 0` koordinatenweise. Multiplikation mit einer Linearform `ℓ ≠ 0` ist injektiv. Das zeigt eine Fallunterscheidung nach einer Koordinate `ℓ_i ≠ 0` mit Dreiecksauflösung. Also ist `Q = c R₀`, und `v = c · ev₂ R₀ = 0` (`ev2_diagLift`).

Abweichungen vom Bauplan:

1. **`DualPointForm`** gibt es in A bis I nicht. ℓ ist ein Vektor `Fin 3 → F`, die Gerade ist `{X : ℓ ⬝ᵥ X = 0}` in homogenen Koordinaten. Die a-Punkte `aPt M t` haben `a₀ = 1`.
2. **`sitesOn ℓ`** ist neu. Es ist die Menge aller 44 Stellen, nicht nur der Y-Stellen, wie der Auftrag es verlangt.
3. **„Eine zu ℓ teilerfremde Komponente von R₀“** (Bauplan) bzw. „ℓ teilt g“ (Prosa) ersetze ich durch die Auswertung an zwei Punkten der Geraden und die lineare Unabhängigkeit der fᵢ (Schritt 3). Das ist dieselbe Aussage in Koordinaten. Teilbarkeit von Polynomen wird nicht gebraucht.
4. **Zusatzkopf `eq_zero_of_line_support`:** Er bringt die Aussage in die Form, die G6 benutzt. Die Aussage ist nicht abgeschwächt.

### Nr. 22, endlicher Teil, Datei `RigidCountJ.lean`

```lean
def Exceptional (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) : Prop :=
  t ∈ Om M ∧ UL hA hf t ≤ XL M f t ∧ 5 < jL M f t

def excSet (hA : CaseA alg M) (hf : DiagWitness M f) : Finset (Fin 44) :=
  (Om M).filter (Exceptional hA hf)

def eN (hA : CaseA alg M) (hf : DiagWitness M f) : ℕ := (excSet hA hf).card

abbrev wt (M) (f) (P : Fin 3 → F) : ℕ := finrank F (Gsp M f P)

theorem eN_le_two (hA : CaseA alg M) (hf : DiagWitness M f) : eN hA hf ≤ 2
```

Weitere Sätze:

- `finrank_XL_of_exceptional`: dim X_L = 8.
- `exceptional_of_G0At`: Eine nichtdefekte Gerade mit `G0At … t 0`, die nicht regulär ist, ist eine Ausnahme.
- `sum_wt_exceptional`: `Σ_{P ∈ ptsL t} w P = 8`.
- `card_ptsL_inter_le_one` und `sum_wt_inter_le_two`.
- `sum_wt_union_le`: `≤ 17`.
- `sum_three_le`: gewichtete Einschluss-Ausschluss-Ungleichung für drei endliche Mengen.
- `not_three_exceptional` und `mem_excSet`.

Beweisweg, gewichtet wie im Bauplan verlangt: Jeder Blockpunkt P zählt mit `w P = dim G P`. Für drei verschiedene Ausnahmen gilt dann

`24 = Σ_{L₁} w + Σ_{L₂} w + Σ_{L₃} w ≤ Σ_{L₁∪L₂∪L₃} w + Σ_{L₁∩L₂} w + Σ_{L₁∩L₃} w + Σ_{L₂∩L₃} w ≤ 17 + 3·2`.

Ein Schnittpunkt zweier Geraden zählt dabei mit seiner Blockdimension. Zwei verschiedene Ω-Geraden haben höchstens einen gemeinsamen Blockpunkt (`two_lines_two_points`), und `w ≤ 2` (`Gsp_props`). Der Satz `IncidenceCount.not_three_exc` aus Paket G ließ sich nicht direkt verwenden, weil die Struktur `IncidenceCount` das Feld `dich` nur unter `D = ⊥` erfüllt. Die Zählung ist deshalb hier neu ausgeschrieben. Sie folgt demselben Muster.

### Nr. 22, `two_exceptions` und `singular_intersection` (G6), Datei `RigidMeetJ.lean`

```lean
theorem two_exceptions (hA : CaseA alg M) (hf : DiagWitness M f) :
    eN hA hf = 2 ∧ ∃! P : Fin 3 → F, Singular hA hf P

theorem singular_intersection (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    ∃ E₁ E₂ : Fin 44, E₁ ≠ E₂ ∧ excSet hA hf = {E₁, E₂} ∧ OnL M E₁ P ∧ OnL M E₂ P ∧
      (∀ Q ∈ Ypts M, OnL M E₁ Q → OnL M E₂ Q → Q = P) ∧
      LinearMap.ker (rowT hA hf) ≤ Xblk M f P ∧
      finrank F (LinearMap.ker (rowT hA hf)) = 1
```

Weitere Sätze:

- `exists_ne_zero_orth`: Zwei Vektoren in K³ haben einen gemeinsamen orthogonalen Vektor `≠ 0`.
- `exists_local_functional`: Es gibt φ mit `φ(pr_P y₀) = 0` und `φ ∘ pr_P ≠ 0`.
- `exceptional_of_on_singular`: Jede Ω-Gerade durch einen singulären Punkt ist eine nichtdefekte Ausnahme.
- `two_exceptional_through`: Durch jeden singulären Punkt gehen zwei verschiedene Ausnahmen.
- `exists_singular`, `excSet_eq_pair` und `singular_unique`.
- `Xblk_inf_ker_eq_bot`: Auf jedem anderen Block ist T injektiv.
- `ker_rowT_le_Xblk` und `finrank_ker_rowT`.
- `onL_singular_iff`: Für `t ∈ Ω` gilt `OnL t P ↔ t ∈ excSet`.

Beweisweg:

1. **Geraden durch P.** Sei P singulär und `k₀` der Generator aus `defect_line_G0` (Paket H). Nach G4 (`singular_mem_support'`) liegt P in `supp k₀`. Eine Gerade mit Skalar `s ≠ 0` meidet diesen Träger (`defective_disjoint_supp`). Bei `s = 0` ist die Gerade regulär oder eine Ausnahme (`regular_or_exceptional`). Eine reguläre Gerade geht nicht durch P (G3, `singular_not_on_regular`). Also ist jede Ω-Gerade durch P eine Ausnahme.
2. **Lokales Funktional.** Wegen `dim X P = 2` gibt es `y ∈ X P \ F·k_P`. Ein Funktional φ trennt y von `F·k_P` (`k_P = pr_P k₀`). Setze `d = φ ∘ pr_P`. Das folgt dem Muster von `exists_left_null` (Paket I), wie Bericht I es vorschlägt.
3. **Träger der Auswertung.** `v = (d z_s)_s` liegt in S (`rowEval_mem`). Es gilt `v_s = 0`:
   - an Y-Stellen mit `a_s ≠ P`, denn dort ist `pr_P z_s = 0`;
   - an Ω-Stellen mit `P ∉ L`, denn nach `G0_block_off` ist `pr_P z_L = (s/n(P))·k_P`, und φ tötet `k_P`.

   Geht höchstens eine Ausnahme E durch P, dann liegen alle a-Punkte der übrigen Stellen auf einer Geraden durch P und `a_E` (bzw. durch P allein). G5 (`eq_zero_of_line_support`) gibt `v = 0`. Weil `rowEval` injektiv ist, folgt `d = 0`. Das ist ein Widerspruch.
4. **Zählung.** `ker T ≠ ⊥` (Nr. 18), und T erhält die Blöcke. Daher ist ein Block singulär (`exists_singular`). Er liegt auf zwei verschiedenen Ausnahmen, und mit `eN ≤ 2` sind das alle (`excSet_eq_pair`). Ein zweiter singulärer Punkt läge auf denselben zwei Geraden. Das widerspricht `two_lines_two_points`.
5. **Kern.** Jede Blockkomponente `pr_Q x` eines `x ∈ ker T` liegt in `X Q ⊓ ker T`. Sie ist null, außer bei `Q = P`. Also gilt `x = pr_P x ∈ X P`. Mit `dim X P = 2` und `dim T(X P) = 1` (`singular_dims`) folgt `dim ker T = dim(X P ⊓ ker T) = 1`.

Abweichungen vom Bauplan:

1. **`eN` und „nichtdefekte Ausnahme“** gab es in A bis I nicht als Begriff. `Exceptional` ist ohne `k₀` formuliert: `t ∈ Ω`, `U_L ≤ X_L` und `j_L > 5`.
   - Nach `UL_le_XL_iff` (H) ist `U_L ≤ X_L` für `k₀ ≠ 0` genau der Skalar `s = 0` in `G0`.
   - `j_L > 5` ist die zweite Alternative von `nondefective_line`.
   - Daraus folgt `dim X_L = 8`.
   - Eine Definition über `dim X_L = 8` allein wäre falsch, denn eine reguläre Gerade mit `j_L = 5` hat ebenfalls `dim X_L = 8`.
2. **`Singular`** ist die ambiente Fassung aus I (`Xblk ⊓ ker T ≠ ⊥`), wie Bericht I empfiehlt. Zu `ker (TP P) ≠ ⊥` vermitteln `singular_of_ker_TP` und `ker_TP_of_singular` aus I.
3. **`P = meet E₁ E₂`** steht nicht als Gleichung mit einer Funktion `meet`. Es steht als:
   - E₁ und E₂ sind verschieden;
   - `excSet = {E₁, E₂}`;
   - beide Geraden gehen durch P;
   - jeder Blockpunkt auf beiden Geraden ist P.

   Das legt P als Schnittpunkt fest. Eine Funktion `meet` hätte Vertreter mit `P₀ = 1` normieren müssen, ohne Gewinn für K und L.
4. **Kopfform von `singular_intersection`:** Der Satz liefert E₁ und E₂ als Existenzaussage, zusammen mit `excSet = {E₁, E₂}`. Damit kann K die zwei Ausnahmen als `E₁, E₂` benennen.
5. **`ker T ≤ X P`** ist eine Ungleichung von Untermoduln von `rowSpace F`. **`dim (ker T) = 1`** steht als `finrank F (ker (rowT hA hf)) = 1`.

Keine Aussage ist gegenüber dem Bauplan abgeschwächt.

## Erweiterungskörper

Der Auftrag fragt, ob G5 oder G6 „keine gemeinsame invariante Gerade“ über einem Erweiterungskörper brauchen. Sie brauchen es nicht.

- G5 benutzt keine Operatoren T und N.
- G6 benutzt von G3 (Nr. 19) nur:
  - `singular_dims` (`dim X P = 2`, `dim T(X P) = 1`);
  - `singular_not_on_regular` (keine reguläre Gerade durch P);
  - `mem_Ypts_of_singular`.

  Dazu kommt `singular_mem_support'` (G4, Nr. 20). All das ist in I über F bewiesen. `NoCommonLine` und `singular_kernel_indep` kommen in J nicht vor.

Ich habe die Aussage über Erweiterungskörpern deshalb nicht nachgezogen. Für K (G7) braucht die Prosa die Unabhängigkeit von `k_P` und `N_P k_P` über F. Dafür steht `singular_kernel_indep` aus I bereit (siehe Hinweise für K).

## Eingehende Nummern der Wegdatei

| Neue Nummer | benutzt (Paket, Nummer) |
|---|---|
| 21 | 5 (B: `eval_spaces`, `ev2`, `ev3`), 7 (C: `witness_linearIndependent`), 11 (E: `cubic_kernel_eq`, `mulR`, `mulX0/1/2`, `ev3_mulX0/1/2`, `ev2_diagLift`), 6 (B: `diagLift`, `DiagWitness`), Bestand `decomp_aVec_zero`, `KOn` |
| 22, Zählung | 9 (D: `Gsp_props`), 15/17 (G: `classify_line`, `finrank_XL_eq_sum`, `ptsL`, `two_lines_two_points`, `sum_weights`), 16/17 (H: `nondefective_line`), 19 (I: `regular_or_exceptional`, `Regular`), A (`Om`) |
| 22, G6 | 8 (D: `rowEval`, `rowEval_mem`, `rowEval_apply`, `zRow`), 9 (D: `Xblk`, `rowZ_mem_Xblk`, `fiberY`, `mem_Ypts`), 16 (H: `defect_line_G0`, `G0`, `G0_block_off`, `defective_disjoint_supp`, `blkProj`, `blkProj_self`, `blkProj_other`, `blkProj_mem`, `blkProj_rowT`, `sum_blkProj`), 18 (I: `ker_rowT_ne_bot`), 19 (I: `Singular`, `singular_iff_exists`, `singular_dims`, `singular_not_on_regular`, `mem_Ypts_of_singular`), 20 (I: `singular_mem_support'`), 21 (J: `eq_zero_of_line_support`), G (`finrank_inf_ker_add_map`, `two_lines_two_points`), Bestand `R328.fas_mem_Y_or_Om` |

## Bau

Umgebung:

- `elan` über `elan-init.sh`.
- `lean-4.36.0-linux.tar.zst` von GitHub, mit Python-`zstandard` entpackt. `elan` selbst konnte die Werkzeugkette nicht laden, weil `release.lean-lang.org` im Netz dieser Sitzung gesperrt ist.
- `elan toolchain link` und `elan override set`, beides außerhalb des Repos.
- `lake exe cache get` (9117 Dateien).

Für die Läufe habe ich die 20 Dateien der Modulliste (Paket 11, A bis I, J) nach `lean/YangBounds/` kopiert und mit `cmp` gegen die Quellen geprüft, ohne Abweichung. Ihre Bauprodukte unter `lean/.lake/build` habe ich vorher gelöscht. Dann habe ich alle 20 Module in einem Lauf frisch gebaut:

```
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD YangBounds.RigidCubicE YangBounds.RigidContractE YangBounds.RigidLiftE YangBounds.RigidQuotF2 YangBounds.RigidIncidenceG YangBounds.RigidQuarticG YangBounds.RigidDefectG YangBounds.RigidG0H YangBounds.RigidRanksI YangBounds.RigidSingularI YangBounds.RigidSupportI YangBounds.RigidLineJ YangBounds.RigidCountJ YangBounds.RigidMeetJ
```

Der Lauf endete mit Exit 0 (`Build completed successfully (18437 jobs)`) nach 107 s Wandzeit.

| Modul | Zeit |
|---|---|
| `NineShortAnyChar` | 1,6 s |
| `RigidFrameA` | 1,7 s |
| `RigidWitnessB` | 4,8 s |
| `RigidNormalC` | 4,4 s |
| `RigidRowD` | 8,4 s |
| `RigidBlockD` | 5,7 s |
| `RigidCubicE` | 3,9 s |
| `RigidContractE` | 4,7 s |
| `RigidLiftE` | 3,9 s |
| `RigidQuotF2` | 2,0 s |
| `RigidIncidenceG` | 3,3 s |
| `RigidQuarticG` | 9,9 s |
| `RigidDefectG` | 11 s |
| `RigidG0H` | 14 s |
| `RigidRanksI` | 5,9 s |
| `RigidSingularI` | 10 s |
| `RigidSupportI` | 5,5 s |
| `RigidLineJ` | 3,0 s |
| `RigidCountJ` | 3,0 s |
| `RigidMeetJ` | 5,8 s |

Die drei neuen Module erzeugten keine Warnungen. Nach dem Lauf habe ich alle 20 Kopien und ihre Bauprodukte wieder entfernt. `git status` zeigt unter `lean/` nichts, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exit 0. Übrig bleibt nur das von Git ignorierte `lean/.lake/` mit dem Mathlib-Cache.

## Axiomausgabe

`#print axioms` steht am Ende jeder der drei Dateien für alle dort bewiesenen Sätze, zusammen 32 Zeilen. Alle 32 zeigen genau `[propext, Classical.choice, Quot.sound]`. Die Hauptsätze:

```
RigidLineJ.lean:  'YangBounds.Rigid.formal_line_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidLineJ.lean:  'YangBounds.Rigid.no_line_support' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidLineJ.lean:  'YangBounds.Rigid.eq_zero_of_line_support' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidCountJ.lean: 'YangBounds.Rigid.not_three_exceptional' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidCountJ.lean: 'YangBounds.Rigid.eN_le_two' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidMeetJ.lean:  'YangBounds.Rigid.two_exceptional_through' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidMeetJ.lean:  'YangBounds.Rigid.two_exceptions' depends on axioms: [propext, Classical.choice, Quot.sound]
RigidMeetJ.lean:  'YangBounds.Rigid.singular_intersection' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Hinweise für Paket K (Nr. 23, 24)

- **Die zwei Ausnahmen:** `singular_intersection hA hf hP` liefert `E₁ ≠ E₂` mit `excSet = {E₁, E₂}`, den Schnittpunkt P und `ker T ≤ X P`. Den singulären Punkt liefert `two_exceptions` (`∃!`) oder `exists_singular`.
- **XL Eᵢ = planeSpace Eᵢ (Nr. 23):** `finrank_XL_of_exceptional` gibt `dim X_{E_i} = 8` aus `(mem_excSet …).mp`.
- **„Alle Blöcke außerhalb Eᵢ haben invertierbares T“:** `Xblk_inf_ker_eq_bot hP (hQ : Q ≠ P)` gibt `X Q ⊓ ker T = ⊥`, also T injektiv auf X Q.
  - Für `c ∈ Cᵢ` mit `T z(c) ∈ X_{E_i}` liegt jede Blockkomponente `pr_Q z(c)` mit Q nicht auf Eᵢ in `X Q ⊓ ker T`. Dabei hilft `blkProj_rowT`: Die Komponente von `T z(c)` außerhalb von Eᵢ ist null.
  - P selbst liegt auf Eᵢ.
- **„Alle anderen Ω-Geraden meiden P“ (Nr. 24):** `onL_singular_iff hP ht : OnL M t P ↔ t ∈ excSet`. Für die übrigen acht Geraden gilt also `¬ OnL M t P`, und `G0_block_off` ist anwendbar.
- **Nr. 24:** `zSum c ∈ ker T ≤ X P` (`ker_rowT_le_Xblk`), `dim ker T = 1` (`finrank_ker_rowT`). Die Unabhängigkeit von `k_P` und `N_P k_P` über F gibt `singular_kernel_indep` aus I, sobald `T k_P = 0` gezeigt ist. Einen Erweiterungskörper braucht das nicht.
- **Formales Muster für Erweiterungen:** `formal_line_identity` ist über jedem Körper und Modul formuliert. Falls K Aussagen über `F(t)` braucht, die G5 benutzen, lässt sich dieser Kern direkt wiederverwenden. Die Bindung an M steckt nur in `no_line_support`.

## Hinweise für Paket L (Nr. 25 bis 28)

- **eN = 2:** `(two_exceptions hA hf).1`. Die beiden Geraden mit Schnittpunkt kommen aus `singular_intersection`.
- **Summe 14, außen 3 (Nr. 25):** Die Gewichte `wt M f P = dim G P` und `sum_wt_exceptional` (`= 8` je Ausnahme) sind exportiert, ebenso `Finset.sum_union_inter` im Muster von `sum_three_le`. Mit `card_ptsL_inter_le_one` und `singular_dims` (`w P = 2`) folgt `Σ_{L₁ ∪ L₂} w = 8 + 8 − 2 = 14`. Mit `sum_weights` bleiben außen 17 − 14 = 3.
- **Exceptional statt G0At:** Für einen Generator `k₀ ≠ 0` übersetzt `UL_le_XL_iff` (H) zwischen `U_L ≤ X_L` und `s = 0`. `exceptional_of_G0At` geht in die Gegenrichtung.

## Grenzen

Ich habe nicht an K oder später gearbeitet. Die Köpfe im Bauplan waren Entwürfe ohne Lean-Lauf. Alle Abweichungen stehen oben. Der Bericht vergibt keinen Status.
