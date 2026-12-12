Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket L: Geometrie der beiden Ausnahmen (Nr. 25 bis 28 der Wegdatei)

## Auftrag und Rahmen

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-l.md`. Gelesen habe ich nur `CLAUDE.md` und die Leseliste des Auftrags:

- den Bauplan `codex-astra-a9-lean-bauplan.md`, Zeilen 25 bis 28 und Zeile L;
- die Wegdatei `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`, Nr. 25 bis 28 und die Bezüge 7 bis 10, 16, 17 und 24;
- die Prosa G7/G8 in `chatgpt-a9-globaler-starrheitssatz.md`, §4.1;
- die Fable-Gegenlesung zur Lean-Brücke mit Lesenotiz (gezielt durchsucht, zu Nr. 25 bis 28 nichts gefunden);
- die Pakete A bis K: die Lean-Dateien in Auszügen, `bericht-a9-k.md` ganz, darin besonders die „Hinweise für Paket L“.

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Es gab keine Subagenten und keine Fremdmodelle. Aus dem Projektgedächtnis war nichts eingeblendet.

Die Pakete A bis K sind unverändert. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und die Workflows sind unverändert. An `paket-a9-module.txt` habe ich nur am Ende den Block `# Paket L` mit zwei Zeilen angehängt.

## Ergebnis in Kürze

Es gibt zwei neue Lean-Dateien, beide ohne `sorry`. Alle vier Köpfe schließen.

- `RigidPlanesL.lean` deckt Nr. 25 bis 27 ab: `exception_planes`, `exception_proj`, `marks_on_each`, `lead_outside` und `mixed_projection`.
- `RigidOuterL.lean` deckt Nr. 28 ab: `outer_blocks`, dazu `outer_blocks_exists` für den Erzeuger k₀ aus Paket H.

Alle Risikopunkte des Auftrags sind als eigene Sätze in Lean ausgeschrieben (siehe unten). Eine offene Stelle bleibt nicht.

## Dateien

| Datei | Zeilen | SHA-256 |
|---|---|---|
| `RigidPlanesL.lean` | 929 | `e23453d8aa484d4cafc9a36834b783509b597f6f1620f0ceea5932b048c1544d` |
| `RigidOuterL.lean` | 395 | `56cfcaec0ffd046d534bcad0b0b75aac6a52800237d60fa8ba08d86de4c9a65a` |

Importe:
- `RigidPlanesL` importiert `YangBounds.RigidOrbitK`, also transitiv A bis K.
- `RigidOuterL` importiert `YangBounds.RigidPlanesL`.

Beide Dateien beginnen wie A bis K mit `module` / `public import` / `@[expose] public section`. Namensraum ist `YangBounds.Rigid`. Für alle Sätze gilt der Rahmen aus A bis K:
- `alg`, `M` mit `hA : CaseA alg M` und `hf : DiagWitness M f`;
- `F = RatFunc k` mit `[CharP k 2]`, wo nötig.

## Die Sätze, ihre Köpfe und die Abweichungen vom Bauplan

### Gemeinsame Begriffe

- `outerPts hA hf := (Ypts M).filter fun Q => ∀ E ∈ excSet hA hf, ¬ OnL M E Q`. Das sind die Blockpunkte außerhalb beider Ausnahmen, im Bauplan „outer“.
- `outerSp hA hf := ⨆ Q ∈ outerPts hA hf, Xblk M f Q`. Das ist die äußere Blocksumme, im Bauplan „outside“.
- Die beiden Ausnahmen E₁ ≠ E₂ stehen als Hypothesen `h₁ : E₁ ∈ excSet hA hf`, `h₂ : E₂ ∈ excSet hA hf`, `h12 : E₁ ≠ E₂` im Kopf. Der singuläre Punkt steht als `hP : Singular hA hf P` im Kopf. Beide kommen aus Paket J (`exists_singular`, `singular_intersection`, `excSet = {E₁, E₂}`).

**Abweichung:** Der Bauplan indiziert die Ausnahmen mit i ∈ {1, 2}. Ich nehme stattdessen ein beliebiges `E ∈ excSet hA hf`. Das ist gleichwertig, weil `excSet = {E₁, E₂}` gilt, und spart eine Aufzählung.

### Nr. 25, Datei `RigidPlanesL.lean`

```lean
theorem exception_planes (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    XL M f E₁ ⊓ XL M f E₂ = Xblk M f P ∧ finrank F ↥(XL M f E₁ ⊔ XL M f E₂) = 14 ∧
      finrank F (outerSp hA hf) = 3

theorem isCompl_outerSp (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) :
    IsCompl (XL M f E₁ ⊔ XL M f E₂) (outerSp hA hf)

def projFromInfinity (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) :
    Vinf F →ₗ[F] XL M f E

theorem exception_proj (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) :
    LinearMap.ker (piRow (normal M E)) = XL M f E ∧
      Function.Bijective (projFromInfinity hA hf E)
```

Weg:
- Der Schnitt XL E₁ ⊓ XL E₂ ist die Blocksumme über ptsL E₁ ∩ ptsL E₂. Das folgt aus der Unabhängigkeit der Blöcke (`biSup_inf_biSup`). Nach `ptsL_inter_eq` ist dieser Schnitt {P}.
- Die Dimensionen folgen aus dim X P = 2 (`singular_dims`), dim XL Eᵢ = 8 und dim V = 17.
- Die äußere Summe ist das Komplement von XL E₁ ⊔ XL E₂ (`isCompl_outerSp`). Daher hat sie Dimension 3.
- `xlProj hA hf E := ∑ P ∈ ptsL M E, blkProj hA hf P` ist die Projektion auf X_E längs der übrigen Blöcke. `projFromInfinity` ist ihre Einschränkung auf V∞, mit Bild in X_E.
- Injektivität (`eq_zero_of_xlProj`): Sei x ∈ V∞ mit xlProj x = 0. Die Blockskalierung `invOff` multipliziert mit (n_E·Q)⁻¹ auf den Blöcken außerhalb E und mit 0 auf E. Sie erfüllt A_{n_E} ∘ invOff = id − xlProj (`blockOp_invOff`). Also ist π_{n_E}(invOff x) = π₀(x) = 0, und invOff x liegt in X_E. Wegen xlProj ∘ invOff = 0 (`xlProj_invOff`) folgt invOff x = 0 und damit x = 0.
- Surjektivität folgt aus dim V∞ = 8 = dim X_E.

**Abweichungen:**
- Die Sättigung X_E = planeSpace E kommt fertig aus Paket K (`XL_eq_planeSpace`). Sie wird hier nicht noch einmal aus Dimension acht hergeleitet.
- `projFromInfinity` ist über die Blockprojektionen definiert. Der Bauplan legt keine Definition fest.

### Nr. 26, Datei `RigidPlanesL.lean`

```lean
theorem marks_on_each (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (hreg : Regular hA hf t) {E : Fin 44} (hE : E ∈ excSet hA hf) :
    ∃ P ∈ markPts M f t, OnL M E P

theorem lead_outside (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    (hnot : t ∉ excSet hA hf) {E : Fin 44} (hE : E ∈ excSet hA hf) :
    normal M E ⬝ᵥ aPt M t ≠ 0

theorem regular_lead_off (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (hreg : Regular hA hf t) {E : Fin 44} (hE : E ∈ excSet hA hf) : ¬ OnL M E (aPt M t)

theorem defective_lead_off (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) {t : Fin 44} {s : F}
    (hs : G0At hA hf k₀ t s) (hs0 : s ≠ 0) {E : Fin 44} (hE : E ∈ excSet hA hf) :
    ¬ OnL M E (aPt M t)

theorem regular_outer_mark (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (hreg : Regular hA hf t) : ∃ Q ∈ markPts M f t, Q ∈ outerPts hA hf
```

Weg:
- **Fernvektor.** `farVec hA hf t := λ⁻¹ (N z − b₀ T z + b₀² z)` liegt in U_L (`farVec_mem_UL`). Als Tensor ist er δ_L² ⊗ ν_L mit δ_L = b_L − b_{L,0} a_L (`farVec_coe`). Er liegt in V∞ (`farVec_mem_Vinf`) und ist nicht null (`farVec_ne_zero`).
- **`marks_on_each`.** Bei einer regulären Geraden gilt U_L = markSpan. Läge keine Markierung auf E, so hätte farVec keine Komponente in X_E, und xlProj von farVec wäre null. Nach `eq_zero_of_xlProj` wäre dann farVec = 0. Das ist ein Widerspruch.
- **Ausschluss Λ (`regular_lead_off`).** Läge a_L auf E, so wäre a_L ein markierter Punkt auf E. Zusammen mit der Markierung aus `marks_on_each` lägen dann zwei markierte Punkte von L auf E (`eq_of_on_two`). Das widerspricht ptsL L ∩ ptsL E ≤ 1 (Paket J).
- **Ausschluss defekter Geraden (`defective_lead_off`).** Ist s ≠ 0 in G0At und a_L ∈ E, so liegen k₀, T k₀ und N k₀ in X_E ∩ V∞. Das folgt aus `blockOp_mem_XL` und `mem_Dsp`. Nach `rho_three` (Paket K) hat ihr Spann Dimension 3. Aber dim (X_E ∩ V∞) ≤ 2 (`finrank_XL_inf_Vinf_le`, aus dem generischen `finrank_ker_piRow_inf_Vinf_le`). Das ist ein Widerspruch.
- **`lead_outside`** fasst beide Fälle zusammen. Mit s = 0 ist die Gerade nach `regular_or_exceptional` regulär, denn sie liegt nicht in excSet. Mit s ≠ 0 greift der defekte Fall.
- **`regular_outer_mark`** zählt: Eine reguläre Gerade hat drei Markierungen und höchstens eine auf jeder Ausnahme. Also liegt mindestens eine außerhalb beider Ausnahmen.

**Abweichungen:**
- Der Kopf von `lead_outside` verlangt `t ∈ Om M` und `t ∉ excSet`. Der Bauplan schreibt „L ∉ exceptions“.
- Die beiden Ausschlüsse stehen als eigene Sätze da, nicht als Fallunterscheidung im Inneren.
- Die Aussage „jede reguläre Gerade hat eine Außenmarkierung“ steht schon hier (`regular_outer_mark`), nicht erst in Nr. 28. Sie folgt nur aus Zählen. Nr. 28 ruft sie auf.

### Nr. 27, Datei `RigidPlanesL.lean`

```lean
def crossCoeff (n₁ n₂ : Fin 3 → K) : rowSpace K →ₗ[K] (Fin 3 → K)
-- u ↦ (l ↦ ∑ i, ∑ j, n₁ i * n₂ j * u i j l)

theorem crossCoeff_of_coe (n₁ n₂ : Fin 3 → K) {u : rowSpace K} {Q g : Fin 3 → K}
    (h : (u : Ten3 K) = pureSq Q g) :
    crossCoeff n₁ n₂ u = ((n₁ ⬝ᵥ Q) * (n₂ ⬝ᵥ Q)) • g

theorem mixed_projection (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) :
    Function.Surjective (crossCoeff (normal M E₁) (normal M E₂)) ∧
      LinearMap.ker (crossCoeff (normal M E₁) (normal M E₂)) = XL M f E₁ ⊔ XL M f E₂ ∧
      outerSp hA hf ⊓ LinearMap.ker (crossCoeff (normal M E₁) (normal M E₂)) = ⊥ ∧
      (outerSp hA hf).map (crossCoeff (normal M E₁) (normal M E₂)) = ⊤ ∧
      (∀ Q ∈ outerPts hA hf, (Xblk M f Q).map (crossCoeff (normal M E₁) (normal M E₂)) =
        Gsp M f Q) ∧
      iSupIndep (fun Q : outerPts hA hf => Gsp M f Q.1) ∧
      (⨆ Q ∈ outerPts hA hf, Gsp M f Q) = ⊤
```

Weg:
- **Surjektivität** (`crossCoeff_surjective`, gilt generisch in Charakteristik zwei für n₁ × n₂ ≠ 0): Man wählt x mit n₁·x = 1 und n₂·x = 0, und y entsprechend umgekehrt. Dann bildet sym3 (symT x y) g nach `crossCoeff_of_symT` auf g ab. Der Tensor liegt nach `sym3_symT_mem` im Zeilenraum.
- **Kern.** XL Eᵢ = ker π_{nᵢ} liegt im Kern (`ker_piRow_le_ker_crossCoeff_left/right`). Gleichheit folgt aus der Dimension: 17 − 3 = 14.
- **Zerlegung von B₀.** Auf X Q wirkt crossCoeff durch Multiplikation mit n₁(Q) n₂(Q) ≠ 0 (`map_Xblk_crossCoeff`). Es bildet X Q also auf G Q ab. Zusammen mit `isCompl_outerSp` ist crossCoeff auf outerSp ein Isomorphismus auf F³. Damit sind die G Q (Q äußer) unabhängig und spannen F³ auf.

**Abweichungen:**
- Der Bauplan nennt eine angepasste Punktbasis. Ich setze den gemischten Koeffizienten direkt über die beiden Normalen n_{E₁}, n_{E₂} an. Auf Q² ⊗ g ergibt das q₁ q₂ g mit qᵢ = nᵢ·Q, also dasselbe ohne Basiswechsel.
- „DirectDecomp (⊤ : Submodule F B₀) outerG“ ist ausgeschrieben als `iSupIndep` und `⨆ = ⊤`. Dazu kommen die beiden Aussagen zur Einschränkung auf outerSp.

### Nr. 28, Datei `RigidOuterL.lean`

Neue Begriffe:

- `regSet hA hf := (Om M).filter (Regular hA hf)` sind die regulären Geraden.
- `defSet hA hf := (Om M).filter fun t => ¬ UL hA hf t ≤ XL M f t` sind die defekten Geraden.
- `outerRest hA hf E₁ E₂ k₀ Q := span{cc(k₀|_Q)} ⊔ ⨆ Q' ∈ outerPts.erase Q, Gsp M f Q'` mit cc = crossCoeff n_{E₁} n_{E₂}.

```lean
theorem crossCoeff_zRow (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    (n₁ n₂ : Fin 3 → F) :
    crossCoeff n₁ n₂ (zRow hf t) =
      (lam hf t * ((n₁ ⬝ᵥ aPt M t) * (n₂ ⬝ᵥ aPt M t))) • sqVec (normal M t)

theorem crossCoeff_zRow_mem (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {Q : Fin 3 → F} {t : Fin 44} (ht : t ∈ Om M)
    (hQt : ¬ OnL M t Q) :
    crossCoeff (normal M E₁) (normal M E₂) (zRow hf t) ∈ outerRest hA hf E₁ E₂ k₀ Q

theorem outerRest_ne_top (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) (k₀ : rowSpace F)
    {Q : Fin 3 → F} (hQ : Q ∈ outerPts hA hf)
    (hbad : ¬ (finrank F (Gsp M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0)) :
    outerRest hA hf E₁ E₂ k₀ Q ≠ ⊤

theorem outer_block (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {Q : Fin 3 → F} (hQ : Q ∈ outerPts hA hf) :
    finrank F (Gsp M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0

theorem Om_subset_union (hA : CaseA alg M) (hf : DiagWitness M f) :
    Om M ⊆ excSet hA hf ∪ regSet hA hf ∪ defSet hA hf

theorem card_regSet_le (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (hcard : (outerPts hA hf).card = 3) : (regSet hA hf).card ≤ 3

theorem outer_blocks (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) :
    (outerPts hA hf).card = 3 ∧
      (∀ Q ∈ outerPts hA hf, finrank F (Xblk M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0) ∧
      (∀ t, Regular hA hf t → ∃ Q ∈ markPts M f t, Q ∈ outerPts hA hf) ∧
      (regSet hA hf).card ≤ 3 ∧ 5 ≤ (defSet hA hf).card

theorem outer_blocks_exists (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ k₀ : rowSpace F, k₀ ≠ 0 ∧ Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀ ∧ G0 hA hf k₀ ∧
      (outerPts hA hf).card = 3 ∧
      (∀ Q ∈ outerPts hA hf, finrank F (Xblk M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0) ∧
      (∀ t, Regular hA hf t → ∃ Q ∈ markPts M f t, Q ∈ outerPts hA hf) ∧
      (regSet hA hf).card ≤ 3 ∧ 5 ≤ (defSet hA hf).card
```

Weg zu `outer_block`, durch Widerspruch. Sei Q äußer, und es gelte dim G Q = 2 oder k₀|_Q = 0.

1. **Linearer Schritt** (`outerRest_ne_top`): Die äußeren G Q' zerlegen F³ direkt. Also hat ⨆_{Q' ≠ Q} G Q' die Dimension 3 − dim G Q. Mit dem Span von cc(k₀|_Q) kommt höchstens eins dazu. In beiden Fällen bleibt die Summe unter 3. `exists_dot_zero_of_ne_top` gibt dann ein ℓ ≠ 0, das outerRest annulliert.
2. **Jede Gerade L ∉ excSet mit n_L(Q) ≠ 0** (`crossCoeff_zRow_mem`): Man zerlegt z_L in Blockkomponenten (`sum_blkProj`).
   - Die Komponenten auf den Ausnahmen liegen in XL E₁ ⊔ XL E₂ = ker cc.
   - Die Komponente bei Q ist nach `G0_block_off` ein Vielfaches von k₀|_Q.
   - Die Komponenten bei den übrigen äußeren Punkten bildet cc nach G Q' ab.

   Also liegt cc z_L in outerRest, und ℓ·cc(z_L) = 0. Nach `crossCoeff_zRow` ist cc z_L = λ_L n₁(a_L) n₂(a_L) ν_L. Mit `lam_ne_zero` und `lead_outside` folgt ℓ·ν_L = 0.
3. **Kubik:** Sei E der algebraische Abschluss von F. In E wählt man ℓ₀ mit ℓ₀ᵢ² = ℓᵢ (`IsAlgClosed.exists_pow_nat_eq`). In Charakteristik zwei gilt (ℓ₀·n)² = ℓ·ν (`sq_dotProduct_of_two`). Die Kubik ist
   n ↦ (n·(n₁ × n₂)) · n(Q) · ℓ₀(n), mit Koeffizienten `mulLin cE (linLin QE ℓ₀)`.

   Sie verschwindet an allen zehn Normalen:
   - an E₁ und E₂ durch den ersten Faktor;
   - an Geraden durch Q durch den zweiten Faktor;
   - an allen übrigen Geraden durch den dritten Faktor, nach Schritt 2.

   Nach `cub_unisolvent_map` (Paket C) ist sie null. `mulLin_eq_zero` mit n₁ × n₂ ≠ 0 und `linLin_eq_zero` mit Q ≠ 0 (Q₀ = 1) geben ℓ₀ = 0, also ℓ = 0. Das ist ein Widerspruch.

Weg zu `outer_blocks`:
- Die Summe der dim X Q über die äußeren Punkte ist dim outerSp = 3 (`exception_planes`, `finrank_biSup_eq_sum`). Jeder Summand ist 1, also gibt es drei äußere Punkte.
- Jede reguläre Gerade hat eine Außenmarkierung (`regular_outer_mark`). Bei dim G Q = 1 bestimmt die Markierung die Gerade (`marked_once`, Paket G). Also gilt regSet.card ≤ 3.
- Ω ⊆ excSet ∪ regSet ∪ defSet (`Om_subset_union`, über `nondefective_line_of_span` und `regular_or_exceptional`). Mit |Ω| = 10 und |excSet| = 2 folgt defSet.card ≥ 5.

**Abweichungen:**
- „Q ∈ support k₀“ ist als `blkProj hA hf Q k₀ ≠ 0` formuliert.
- `outer_blocks` nimmt ein beliebiges k₀ mit `G0 hA hf k₀`. Mehr braucht der Beweis nicht, insbesondere weder k₀ ≠ 0 noch D = F k₀. `outer_blocks_exists` liefert die Fassung mit dem Erzeuger aus `defect_line_G0`.
- Statt des Faktors n(P) am singulären Punkt P steht n·(n₁ × n₂). Das ist dasselbe bis auf einen Skalar, denn P liegt auf beiden Ausnahmen. Es spart den Bezug auf P.
- Der Wurzelkörper ist der algebraische Abschluss `AlgebraicClosure F`, kein kleinerer Körper.
- Die in der Wegdatei (Nr. 28, Ergänzung) erwähnte zweite Begründung, die zwei Außenmarkierungen über die direkte Summe ausschließt, brauche ich nicht. Die Injektivität kommt aus `marked_once` mit dim G Q = 1.

## Eingehende Nummern der Wegdatei

| Nr. | Eingang in Lean |
|---|---|
| 7 | `cub_unisolvent_map`, `cubMono_mulLin`, `mulLin_eq_zero` (Paket C) |
| 8–10 | Blöcke, `Gsp_props`, `finrank_Xblk`, `iSupIndep_Xblk'`, `blkProj`, `sum_blkProj` |
| 16 | `G0`, `G0At`, `G0_block_off`, `defect_line_G0`, `nondefective_line_of_span` (Paket H) |
| 17 | `Regular`, `markSpan`, `marked_once`, `regular_or_exceptional` |
| 24 | `rho_three`, `XL_eq_planeSpace`, `finrank_XL_of_exceptional` (Paket K) |
| J | `exists_singular`, `singular_intersection`, `singular_dims`, `card_ptsL_inter_le_one` |
| 25–27 | in Nr. 28 über `exception_planes`, `mixed_projection`, `lead_outside`, `regular_outer_mark` |

## Stand der Risikopunkte des Auftrags

1. **Der Fall n(Q) = 0 für eine defekte Gerade durch Q bei k_Q = 0.** Er ist ohne Zusatzannahme erledigt. Für Geraden durch Q verschwindet die Kubik schon durch den Faktor n(Q). G0 wird nur für Geraden mit n_L(Q) ≠ 0 benutzt (`crossCoeff_zRow_mem` hat `hQt : ¬ OnL M t Q`). Das gilt gleichermaßen für reguläre und defekte Geraden.
2. **Transport der Unisolvenz über die invertierbare Auswertungsmatrix.** Er stand schon in Paket C als `cub_unisolvent_map` für jede Körpererweiterung `[Algebra F E]`. Ich wende ihn auf E = `AlgebraicClosure F` an.
3. **Die Kubik n(P) n(Q) ℓ₀(n) über einem Wurzelkörper.** Sie ist geschlossen, siehe Schritt 3 oben.

Lücken in der Prosa habe ich nicht gefunden. Zwei Schritte sind in der Prosa nur kurz angedeutet und stehen hier als eigene Sätze:
- Der lineare Schritt (Komponenten auf den Ausnahmen fallen weg, die Komponente bei Q ist ein Vielfaches von k₀|_Q): `crossCoeff_zRow_mem`.
- Die Dimensionsrechnung für outerRest: `outerRest_ne_top`.

## Bau

Die Umgebung ist dieselbe wie in Bericht K:
- `elan`;
- `lean-4.36.0-linux` von GitHub, mit `elan toolchain link` verknüpft;
- `elan override set` auf `lean/`, nach den Läufen mit `elan override unset` wieder entfernt;
- `lake exe cache get`.

Für die Läufe habe ich die 23 Dateien der Modulliste (bis Paket K) und die beiden neuen Dateien nach `lean/YangBounds/` kopiert.

**Lauf 1.** Er baute die 23 Abhängigkeiten in einem Lauf frisch: Exit 0, `Build completed successfully (18445 jobs)`, Wandzeit 454 s. Zeiten je Modul habe ich in diesem Lauf nicht erhoben.

**Lauf 2.** Vorher habe ich die Bauprodukte von `RigidPlanesL` und `RigidOuterL` gelöscht. Dann `lake build YangBounds.RigidPlanesL` und danach `lake build YangBounds.RigidOuterL`. Die Abhängigkeiten wurden aus Lauf 1 abgespielt.

| Modul | Lauf 1 | Lauf 2 (Wandzeit des Aufrufs) |
|---|---|---|
| 23 Abhängigkeiten (A bis K, Paket 11, Paket 354/73) | zusammen 454 s | abgespielt |
| `RigidPlanesL` | – | 31 s, Exit 0, `Build completed successfully (18443 jobs)` |
| `RigidOuterL` | – | 22 s, Exit 0, `Build completed successfully (18445 jobs)` |

In beiden L-Modulen gab es keine Warnung und keinen Fehler. Vor dem Commit habe ich nach `sorry`, `admit`, `native_decide`, `axiom` und `maxHeartbeats` gesucht, in beiden Dateien ohne Treffer.

Danach habe ich alle 25 Kopien und ihre Bauprodukte unter `lean/.lake/build` entfernt. `git status` zeigt unter `lean/` nichts. `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` ist leer.

## Axiomausgabe

Jeder neue Satz hat am Dateiende eine Zeile `#print axioms`, zusammen 67 Zeilen (54 in `RigidPlanesL`, 13 in `RigidOuterL`). Alle 67 Ausgaben lauten:

```
depends on axioms: [propext, Classical.choice, Quot.sound]
```

Darunter sind:

```
'YangBounds.Rigid.exception_planes' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exception_proj' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.marks_on_each' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.lead_outside' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mixed_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.outer_blocks_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Hinweise für Paket M

- `outer_blocks hA hf hG` liefert alles aus Nr. 28 für jedes k₀ mit `G0 hA hf k₀`. `outer_blocks_exists hA hf` bündelt das mit dem Erzeuger aus `defect_line_G0` (k₀ ≠ 0, D = F k₀).
- Exportierte Daten:
  - `outerPts` (die drei äußeren Punkte) und `outerSp`;
  - `regSet` mit `mem_regSet` und `defSet` mit `mem_defSet`;
  - `excSet = {E₁, E₂}` aus Paket J;
  - `Om_subset_union`.
- Die Linearformen n(P) sind `fun n => n ⬝ᵥ P`, wie in A bis K über `OnL M t P := normal M t ⬝ᵥ P = 0`. Den gemischten Koeffizienten gibt `crossCoeff (normal M E₁) (normal M E₂)`.
- `crossCoeff_zRow` gibt cc z_L = λ_L n₁(a_L) n₂(a_L) ν_L für jede Gerade in Ω. `lead_outside` gibt n_E(a_L) ≠ 0 für L ∉ excSet.
- `exception_proj` und `eq_zero_of_xlProj` geben die Injektivität der Projektion V∞ → X_E auf Ebene von `rowSpace`.
- Lean-Hinweis: Lineare Abbildungen, deren Definitionsbereich ein Untermodul eines Untermoduls ist (etwa `Vinf F` in `rowSpace F`), elaborieren in diesem Stand schlecht. `LinearMap.ker_eq_bot` und `map_sub` scheitern an der Instanzsuche, `Submodule.eq_top_of_finrank_eq` läuft in eine Zeitüberschreitung. Ich bin deshalb über `rowSpace`-Abbildungen und `Submodule.eq_of_le_of_finrank_eq` gegangen.
- Die Kubik-Technik (`sq_dotProduct_of_two`, `map_dotProduct'`, `exists_dot_zero_of_ne_top`) ist generisch formuliert und lässt sich wiederverwenden.

## Grenzen

- Alles hier ist ungeprüft und hat keinen Status. Ein erfolgreicher Bau sagt nichts darüber, ob die Lean-Aussagen die Prosa treu wiedergeben.
- Die Bauläufe liefen lokal, nicht in Actions. Actions habe ich nicht beobachtet.
- An Paket M und später habe ich nicht gearbeitet.
