Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket F′: Quotientenbasis (G2a) und Paar-Rang (Q2) für ⟨3,2,9⟩

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-f2.md`. Das Paket liegt außerhalb der Stufen. Die Datei ist von Claude Code geschrieben, nicht von einem Prüfer gelesen und gilt nicht als gegeben.

## Gelesen

- `CLAUDE.md` und den Auftrag;
- `erkundung/char2-allgemein/claude/chatgpt-a9-q2-abhaengigkeit.md`, ganz;
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, Zeilen 1–42 (bis einschließlich §1, Absatz G1/Quotientenbasis);
- `erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md`, Zeilen 1–36 (§0 und §1.1);
- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`, Zeilen 1–60 (Abgleichstabelle mit Zeile 18 und die Pakettabelle bis E);
- aus den Paketen A bis E: die Hinweise für F′ in `bericht-a9-c.md`, `bericht-a9-d.md` und `bericht-a9-e.md`, den Build-Abschnitt von `bericht-a9-e.md`, die Satzköpfe von `RigidNormalC.lean`, `RigidRowD.lean`, `RigidContractE.lean` und `RigidLiftE.lean` sowie die Beweise von `theta_cubArg`, `cub_unisolvent` und `cubOm_bijective`;
- für Namen kurz: `RigidWitnessB.lean` (`aPt`, `bPt`, `normal`, `sqVec`, `vals`, `two_eq_zero_ratFunc`), `lean/YangBounds/K327Defs.lean` (`Om`, `KOn`, `mem_KOn`) und Mathlib-Lemmata (`cross_apply`, `basisOfLinearIndependentOfCardEqFinrank'`, `Submodule.finrank_quotient_add_finrank`, `LinearMap.ker_prodMap`, `LinearMap.range_domRestrict`).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Ins Projektgedächtnis war nichts eingeblendet. Für die Teilbarkeit einer Polynomidentität durch 2 habe ich einmal lokal `sympy` benutzt (nur zur Bestimmung des Koeffizienten für `linear_combination`; der Beweis selbst ist in Lean).

## Ergebnis in Kürze

Neu ist eine Datei, im Namensraum `YangBounds.Rigid`:

| Datei | Modul | Inhalt | importiert | Zeilen |
| --- | --- | --- | --- | ---: |
| `RigidQuotF2.lean` | `YangBounds.RigidQuotF2` | G2a, Q2, dim D ≤ 1 | `RigidLiftE` (Paket E) | 498 |

- Alle Köpfe schließen ohne `sorry`. Kein Kopf ist offen.
- Jeder der 29 neuen Sätze und Definitionen mit `#print axioms` hängt höchstens von `propext`, `Classical.choice` und `Quot.sound` ab.
- Die Pakete A bis E sind unverändert. Die Modulliste `paket-a9-module.txt` hat drei neue Zeilen: eine Leerzeile, einen Kommentar und einen Pfad.
- G2a braucht keine Aussage aus Nr. 13–16.

Abkürzungen wie in den Berichten C bis E: `F = RatFunc k`, `M : BilinearAlgorithm F 3 2 9 44`, `hA : CaseA alg M`, `hf : DiagWitness M f`, `V = rowSpace F ⊆ E = Ten3 F`, `U′ = pairSp M f`, `u = finrank F (pairSp M f)`. Die Sätze ab `quotMap_bq` verlangen `[CharP k 2]`.

## Gewählte Form von G2a

Ich habe die **direkte Form** gewählt: Die zehn Klassen [b_L ⊗ q_L] sind linear unabhängig und spannen E/V. Daneben gilt [a_L ⊗ p_L] = [b_L ⊗ q_L]. Die Θ-Matrix brauche ich nicht. Ich benutze aus Paket C nur die Unisolvenz in der Form `cubOm_bijective` sowie `vals_eq_lam` und `lam_ne_zero`.

Beweisweg:

1. **Koordinaten** (`quotMap_bq`). In den zehn Koordinaten `quotMap` von E/V (Paket D) gilt mit h_L = λ_L ν_L und n = a × b:
   - Koordinate (k,l) von b⊗q ist (b_{k+1}a_{k+2} − b_{k+2}a_{k+1}) h_l = −n_k h_l, in Charakteristik 2 also λ n_k n_l²;
   - die Spur ist λ Σ aᵢbᵢnᵢ² = λ n₀n₁n₂ (`trace_normal_sq`, eine Identität in Charakteristik 2).
2. **Paarung mit Kubiken** (`cubPair`, `cubPair_quotMap_bq`). Paart man Koordinate (k,l) mit dem Monom X_k X_l² (`cubIdx k l` aus Paket C) und die Spur mit X₀X₁X₂, so wird [b_L ⊗ q_L] zu λ_L · κ(n_L).
3. **Unabhängigkeit** (`quotMap_bq_linearIndependent`). Aus Σ c_L [b_L⊗q_L] = 0 folgt Σ c_L λ_L κ(n_L) = 0 für jede Kubik κ. Mit der Surjektivität von `cubOm` wähle ich die Lagrange-Kubik von L. Damit ist c_L λ_L = 0, wegen λ_L ≠ 0 also c_L = 0.
4. **Basis.** |Ω| = 10 (`frame_split hA`, Paket A) und dim E/V = 27 − 17 = 10 (`finrank_rowSpace`). Die Unabhängigkeit überträgt sich von `quotMap` auf `mkQ` über `quotLift`.
5. **[a⊗p] = [b⊗q]** (`mkQ_ap`). T z_L = b⊗q + a⊗p liegt in V (`rowTZ_mem`, Paket D). In Charakteristik 2 gilt −x = x.

## Weg von Q2

- **A ⊗ U** wird in den Koordinaten von A = F³ dargestellt: `AU U = {(u₁,u₂) | ∀ i, (u₁ i, u₂ i) ∈ U}` ⊆ E × E. `AU_eq_span` zeigt, dass das genau der Spann der reinen Tensoren x ⊗ w mit x ∈ A und w ∈ U ist. Damit ist die Darstellung an die Prosa angebunden. Es gilt `finrank_AU`: dim = 3 · dim U.
- **S_sl** ist `Ssl M f = AU (pairSp M f) ⊓ (rowSpace F).prod (rowSpace F)`.
- **Surjektivität** (`map_AU_quotMap2`). Für `quotMap2 = quotMap × quotMap` mit Kern V × V hat das Bild von A ⊗ U′ zwei Sorten von Elementen:
  - b_L ⊗ (q_L,p_L) wird zu ([b_L⊗q_L], 0), weil b⊗p = N z ∈ V (`rowNZ_mem`);
  - a_L ⊗ (q_L,p_L) wird zu (0, [a_L⊗p_L]) = (0, [b_L⊗q_L]), weil a⊗q = z ∈ V (`rowZ_mem`).

  Mit G2a ist das Bild ganz (E/V)², hat also Dimension 20.
- **Rangsatz** (`finrank_Ssl`): dim S_sl + 20 = 3u. Daraus folgt u ≥ 7 (`pair_rank_ge_seven`).
- **Folgerung:** `finrank_Dsp_le_one'` gibt dim D ≤ 1 über `finrank_Dsp_le_one` aus Paket E.

## Neue Sätze und Köpfe

Allgemein (über jedem Körper `K`):

```lean
abbrev QCoord (K : Type u) := (Fin 3 → Fin 3 → K) × K
def cubPair (κ : Fin 10 → K) : QCoord K →ₗ[K] K
theorem cubPair_apply (κ : Fin 10 → K) (x : QCoord K) :
    cubPair κ x = (∑ k, ∑ l, κ (cubIdx k l) * x.1 k l) + κ 4 * x.2
theorem finrank_quot_rowSpace : finrank K (Ten3 K ⧸ rowSpace K) = 10
theorem finrank_QCoord : finrank K (QCoord K) = 10
def quotLift : (Ten3 K ⧸ rowSpace K) →ₗ[K] QCoord K
theorem quotLift_mkQ (x : Ten3 K) : (quotLift (K := K)) ((rowSpace K).mkQ x) = quotMap x
def AU (U : Submodule K (Ten2 K × Ten2 K)) : Submodule K (Ten3 K × Ten3 K)
theorem mem_AU : p ∈ AU U ↔ ∀ i, (p.1 i, p.2 i) ∈ U
theorem tens_eq_smul (x : Fin 3 → K) (w : Ten2 K) (i : Fin 3) : tens x w i = x i • w
theorem tens_mem_AU (x : Fin 3 → K) {w : Ten2 K × Ten2 K} (hw : w ∈ U) :
    (tens x w.1, tens x w.2) ∈ AU U
theorem AU_eq_span (U : Submodule K (Ten2 K × Ten2 K)) :
    AU U = Submodule.span K {p | ∃ x : Fin 3 → K, ∃ w ∈ U, p = (tens x w.1, tens x w.2)}
def AUmap (U) : (Fin 3 → U) →ₗ[K] Ten3 K × Ten3 K
theorem AUmap_injective (U) : Function.Injective (AUmap U)
theorem range_AUmap (U) : LinearMap.range (AUmap U) = AU U
theorem finrank_AU (U) : finrank K (AU U) = 3 * finrank K U
```

Für ⟨3,2,9⟩ (`bq M f t = tens (bPt M t) (rowQ M f t)`, `ap M f t = tens (aPt M t) (rowP M f t)`), mit `[CharP k 2]`:

```lean
theorem trace_normal_sq (a b : Fin 3 → F) :
    a 0 * b 0 * (a ×₃ b 0 * a ×₃ b 0) + a 1 * b 1 * (…) + a 2 * b 2 * (…) =
    (a ×₃ b) 0 * (a ×₃ b) 1 * (a ×₃ b) 2
theorem quotMap_bq (hf) {t} (ht : t ∈ Om M) :
    quotMap (bq M f t) =
      (fun k l => lam hf t * (normal M t k * (normal M t l * normal M t l)),
        lam hf t * (normal M t 0 * normal M t 1 * normal M t 2))
theorem cubPair_quotMap_bq (hf) (κ : Fin 10 → F) {t} (ht : t ∈ Om M) :
    cubPair κ (quotMap (bq M f t)) = lam hf t * (cubMono (normal M t) ⬝ᵥ κ)
theorem mkQ_ap (hA) (hf) (t : Fin 44) :
    (rowSpace F).mkQ (ap M f t) = (rowSpace F).mkQ (bq M f t)
theorem quotMap_bq_linearIndependent (hA) (hf) :
    LinearIndependent F (fun t : {t // t ∈ Om M} => quotMap (bq M f t.1))
theorem card_Om_subtype (hA) : Fintype.card {t // t ∈ Om M} = 10
theorem span_quotMap_bq (hA) (hf) :
    Submodule.span F (Set.range fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) = ⊤
def quotBasis (hA) (hf) : Basis {t // t ∈ Om M} F (Ten3 F ⧸ rowSpace F)
theorem quotBasis_apply (hA) (hf) (t) : quotBasis hA hf t = (rowSpace F).mkQ (bq M f t.1)
-- G2a
theorem quot_basis (hA) (hf) :
    (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) ∧
      Submodule.span F (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) = ⊤) ∧
    (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) ∧
      Submodule.span F (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) = ⊤) ∧
    ∀ t ∈ Om M, (rowSpace F).mkQ (ap M f t) = (rowSpace F).mkQ (bq M f t)
-- Q2
def Ssl (M) (f) : Submodule F (Ten3 F × Ten3 F) :=
  AU (pairSp M f) ⊓ (rowSpace F).prod (rowSpace F)
def quotMap2 : Ten3 F × Ten3 F →ₗ[F] QCoord F × QCoord F := quotMap.prodMap quotMap
theorem ker_quotMap2 : LinearMap.ker quotMap2 = (rowSpace F).prod (rowSpace F)
theorem pair_mem_pairSp {t} (ht : t ∈ Om M) : (rowQ M f t, rowP M f t) ∈ pairSp M f
theorem map_AU_quotMap2 (hA) (hf) : (AU (pairSp M f)).map quotMap2 = ⊤
theorem finrank_Ssl (hA) (hf) : finrank F (Ssl M f) + 20 = 3 * finrank F (pairSp M f)
theorem finrank_Ssl_eq (hA) (hf) : finrank F (Ssl M f) = 3 * finrank F (pairSp M f) - 20
theorem pair_rank_ge_seven (hA) (hf) : 7 ≤ finrank F (pairSp M f)
-- Folgerung
theorem finrank_Dsp_le_one' (hA) (hf) : finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 1
theorem defect_eq_one (hA) (hf) (hD : Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 1 ∧ finrank F (pairSp M f) = 7
theorem quot_pair_rank (hA) (hf) :
    span (mkQ ∘ bq) = ⊤ ∧ LinearIndependent F (mkQ ∘ bq) ∧
    finrank F (Ssl M f) + 20 = 3 * finrank F (pairSp M f) ∧
    7 ≤ finrank F (pairSp M f) ∧ finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 1
```

`(hA)` und `(hf)` stehen kurz für `(hA : CaseA alg M)` und `(hf : DiagWitness M f)`; die genauen Köpfe stehen in der Datei.

**Abschwächungen:** keine. dim S_sl = 3u − 20 steht additiv (`finrank_Ssl`) und mit natürlicher Subtraktion (`finrank_Ssl_eq`) da. Wegen 3u ≥ 20 sind beide Formen gleichwertig.

## Eingehende Nummern der Wegdatei

| Nr. | Was | Lean-Stelle |
| --- | --- | --- |
| 1 | Charakteristik 2, F = RatFunc k | `[CharP k 2]`, `two_eq_zero_ratFunc` (B) |
| 3 | \|Ω\| = 10 | `(frame_split hA).card_Om` (A) |
| 4 | über Paket D: Brent-Gruppen für T z, N z ∈ V | in `rowTZ_mem`, `rowNZ_mem` (D) |
| 6 | Diagonalzeuge, Normalenform f(t) = λ ν | `vals_eq_lam` (C, mit `DiagWitness` aus B) |
| 7 | kubische Unisolvenz, λ ≠ 0 | `cubOm_bijective`, `lam_ne_zero`, `cubIdx`, `cubMono` (C) |
| 8 | Zeilenraum V, E/V-Koordinaten, z, Tz, Nz ∈ V | `quotMap`, `rowSpace`, `finrank_rowSpace`, `rowZ_mem`, `rowTZ_mem`, `rowNZ_mem` (D) |
| 8–12 | Definition des Paarraums U′ | `pairSp` (Definition in E, nur der Spann) |
| 10–12 | nur für die Folgerung dim D ≤ 1 bzw. dim D = 1 | `finrank_Dsp_le_one`, `finrank_Dsp_eq_one` (E) |

Nr. 2 und Nr. 5 gehen indirekt über Paket C ein. Nr. 9 (Blöcke, `RigidBlockD`) wird über den Import von Paket E mitgeladen. G2a und Q2 benutzen davon aber keinen Satz. **Nr. 13–16 gehen nicht ein.** Weder D ≠ ⊥ noch u = 7, die Defektgerade oder eine Spektralaussage werden benutzt. G2a hängt nur von Nr. 1–8 ab, Q2 zusätzlich von der Definition von U′. Das deckt sich mit `chatgpt-a9-q2-abhaengigkeit.md`.

## Build

Die Toolchain habe ich wie in Bericht E eingerichtet: Lean `4.36.0`, `elan` über `elan-init.sh`, `lean-4.36.0-linux.tar.zst` mit `zstandard` entpackt, `elan toolchain link` und `elan override set` (Override in `~/.elan`, außerhalb des Repos). `lake exe cache get` hat den Mathlib-Cache geladen (9117 Dateien entpackt).

Für die Läufe habe ich die neun Dateien aus Bericht E und `paket-a9-f2/RigidQuotF2.lean` nach `lean/YangBounds/` kopiert. Vor dem letzten Lauf war die Kopie der neuen Datei bytegleich mit der Quelle (`cmp`). Danach habe ich die zehn Kopien und ihre Bauprodukte unter `lean/.lake/build` gelöscht. `git status` zeigt unter `lean/` keine Änderung, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exitcode 0.

Befehle aus `lean/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | Ausgabe über `tail` gefiltert; Cache geladen | nicht gemessen |
| `lake build` der neun Module aus Bericht E (Vorbau) | 0 | 3 min 59 s |
| `lake env lean YangBounds/RigidQuotF2.lean` (letzte Fassung) | 0 | 3,7 s |
| `lake build` der neun Module und `YangBounds.RigidQuotF2` (letzte Fassung) | 0 | 5,6 s (RigidQuotF2 3,9 s) |

Paket-Befehl:

```
cd lean
lake exe cache get
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC YangBounds.RigidRowD YangBounds.RigidBlockD YangBounds.RigidCubicE YangBounds.RigidContractE YangBounds.RigidLiftE YangBounds.RigidQuotF2
```

Der erste Vorbau-Versuch brach sofort ab (Exitcode 127), weil `/usr/bin/time` fehlt. Ich habe ihn mit dem Bash-`time` wiederholt.

Zwischenläufe mit `lake env lean YangBounds/RigidQuotF2.lean`, in Reihenfolge:

1. **Exitcode 1.** Getroffen waren:
   - `map_smul'` von `cubPair` (`ring_nf` schloss die Summe nicht);
   - `quotLift` ohne expliziten Körper (Metavariable);
   - die Felder von `AU` mit `simpa`;
   - `trace_normal_sq` außerhalb des Abschnitts mit `[CharP k 2]`;
   - die neun Koordinaten in `quotMap_bq` (Vektorzugriffe nicht reduziert);
   - `CharTwo.neg_eq` auf einem Modulelement in `mkQ_ap`.
2. **Exitcode 1.** Getroffen waren:
   - `Pi.single` hinter einer Subtyp-Hülle;
   - ein `rw [← h]`, das auch die Null im `if` ersetzte;
   - `quotLift` an zwei weiteren Stellen;
   - dazu Warnungen: veraltete `if_pos`, `if_neg` und `if_true` sowie dreimal ungenutztes `[CharP k 2]`, behoben mit `omit … in`.
3. **Exitcode 1.** Getroffen waren ein `simpa` in `map_AU_quotMap2`, ein überzähliges `rfl` und `congr 1` auf `finrank` in `finrank_Ssl`.
4. **Exitcode 0** ohne Warnung und ohne Fehler.

Die Ausgabe des letzten `lake build` zeigt zu `RigidQuotF2` keine Warnung. Die dort angezeigten Warnungen stammen aus Modulen des Hauptbaums (`YangN4Haupt`, `R328Raeume`). Die Datei setzt wie die Pakete B bis E `set_option linter.unusedSimpArgs false`. Eine Suche in der Datei nach `sorry`, `admit`, `native_decide`, `opaque` und `axiom` fand nur die Zeilen mit `#print axioms`.

## Axiomausgabe

```
'YangBounds.Rigid.cubPair_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_quot_rowSpace' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_QCoord' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quotLift_mkQ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mem_AU' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.tens_eq_smul' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.tens_mem_AU' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.AU_eq_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.AUmap_injective' depends on axioms: [propext, Quot.sound]
'YangBounds.Rigid.range_AUmap' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_AU' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.trace_normal_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quotMap_bq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubPair_quotMap_bq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mkQ_ap' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quotMap_bq_linearIndependent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.card_Om_subtype' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.span_quotMap_bq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quotBasis_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quot_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ker_quotMap2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pair_mem_pairSp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.map_AU_quotMap2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Ssl' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Ssl_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pair_rank_ge_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_Dsp_le_one'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.defect_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quot_pair_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Vier Hilfssätze brauchen `Classical.choice` nicht. Alle liegen in der erlaubten Menge.

## Prüfsumme (SHA-256)

```
0a6494b3324dde5e926d0357c2913c3fe40d7692e88e3d5792aa4dcd620233b3  erkundung/steigung-150-31/lean/paket-a9-f2/RigidQuotF2.lean
```

## Hinweise für Paket G (Nr. 15, 17)

- **Import:** `import YangBounds.RigidQuotF2` bringt die Pakete A bis E mit. Für einen Bau müssen P11, die Pakete A bis E und diese Datei kopiert werden. Die Modulliste nennt sie in Bauordnung.
- **Nr. 15 braucht F′ nicht.** Für D ≠ ⊥ stehen die Bausteine aus Bericht E bereit. F′ liefert nur dim D ≤ 1 (`finrank_Dsp_le_one'`). Das kann G nutzen, um bei D ≠ ⊥ sofort dim D = 1 zu haben.
- **Quotientenkoordinaten:** `cubPair` und `cubPair_quotMap_bq` übersetzen E/V-Relationen in Kubikrelationen an den Normalen. Für G1 (Bild von l = Tz im diagonalfreien Teil von V) ist das dieselbe Rechnung in den neun Koordinaten ohne Spur.

## Hinweise für Paket H (Nr. 16)

- **u = 7 und dim D = 1:** `defect_eq_one hA hf hD` mit `hD : Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥` aus Nr. 15. Das ist `finrank_Dsp_eq_one` aus Paket E mit eingesetztem `pair_rank_ge_seven`; ein Umbau ist nicht nötig.
- **Schlupf:** Mit u = 7 gibt `finrank_Ssl` dim S_sl = 1. Wer den Schlupfraum für G0 oder die Relationsdimension dim R = 3 braucht, findet ihn als `Ssl M f`.
- **dim R = 3:** R ist der Kern von F^Ω → U′. Bei u = 7 folgt dim R = 10 − 7 mit `card_Om_subtype` und dem Rangsatz für die Abbildung c ↦ Σ c_L (q_L, p_L). Das ist hier nicht ausgeschrieben.
- **Quotientenbasis:** `quotBasis hA hf` ist eine `Basis {t // t ∈ Om M} F (Ten3 F ⧸ rowSpace F)`. `quotBasis_apply` gibt die Werte, `mkQ_ap` die Gleichheit der beiden Klassenfamilien.

## Was offen bleibt

In F′ ist kein Kopf offen. An Paket G und späteren Paketen habe ich nicht gearbeitet.
