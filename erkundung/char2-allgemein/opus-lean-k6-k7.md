Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-k6-k7: Punktdirektheit, `PointS1`, R1 und 50 ≤ R_{F₂}(⟨3,2,10⟩) in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-k6-k7`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-k6-k7.md`.
- **Lesestand:** `92628e8340888f1e2e37b145cca34a17bdafae86` (Merge von Pull Request #1856), der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält (hinzugefügt in `33b9cd8`). Bis `4521bc9` hat `main` nur Dateien außerhalb dieses Auftrags geändert.
- **Verbrauch:** fünf Rechenblöcke, jeder unter dreißig Minuten (Werkzeugkette und Mathlib-Cache; Bau der achtzehn Vorgängermodule; `K6Direct` mit drei Übersetzungsläufen; `K7Rel` mit drei Übersetzungsläufen; abschließender Paketlauf mit `sorry`-Prüfung und Achsen-Scan). Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (`decide +kernel`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Das Ziel ist in Lean hergeleitet, ohne Zusatzannahme und ohne `sorry`:

```lean
theorem ten_restA10' (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) : RestA10' alg
theorem ten_rank_ge_50 : 50 ≤ tensorRank (ZMod 2) 3 2 10
```

Astras Ungleichung ist mitbewiesen, nicht als Voraussetzung eingesetzt (`card_add_finrank_S_le`). Der Satz `ten_rank_ge_50` hängt nur an `propext`, `Classical.choice` und `Quot.sound`. Er stützt sich auf die achtzehn unveränderten Module der Vorgängerpakete und den Hauptbaum `lean/`. Deren Sätze sind hier übernommen, nicht neu hergeleitet; welche davon geprüft sind, sagt dieser Bericht nicht.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-k6-k7/`, Modulliste `erkundung/char2-allgemein/lean/paket-k6-k7-module.txt`: die achtzehn Module der Liste `paket-k5-k7-module.txt`, dann die beiden neuen.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `K6Direct.lean` | reine Tensoren, Erweiterungslemma, Lemma H, Lemma Q, Lemma P, Astras Ungleichung, S2, P1 und `PointS1` bei m = 10 | `YangBounds.K5Restrict` | 827 |
| `K7Rel.lean` | R1 (b ≥ 2) aus `PointS1`, zwei Relationen, `RestA10'`, Endsatz | `YangBounds.K6Direct` | 167 |

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-k6-k7` (Liste `char2-allgemein/lean`). Dazu kommen die beiden Pfade `erkundung/char2-allgemein/lean/paket-k6-k7-module.txt` und `erkundung/char2-allgemein/lean/paket-k6-k7/**` unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):** Lean 4.36.0, Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`. `erkundung_pakete.py stage` über die Modulliste: achtzehn Dateien „IDENTICAL, kept“, zwei „COPIED“. `lake build` der zwanzig Module: „Build completed successfully (18441 jobs)“. `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`. Warnungen in den neuen Modulen: zwei Hinweise auf den veralteten Namen `dite_cond_eq_true` (`K7Rel.lean`, Zeilen 43 und 46), sonst keine. Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht. Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über alle zwanzig Module: `AXIOM-SUMMARY|theorems=1148|nonstandard=0`. Davon neu: 89 Sätze in `K6Direct`, 15 in `K7Rel`, mitgezählt die automatisch erzeugten Hilfssätze. Jeder Satz hängt höchstens an `propext`, `Classical.choice` und `Quot.sound`. Die Hauptsätze `ten_pointS1`, `ten_point_direct`, `ten_two_relations`, `ten_restA10'` und `ten_rank_ge_50` hängen an allen drei. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`. Die endlichen Fakten stehen mit `decide +kernel`: `lemH_fin`, `exists_cov`, `decode_inj`, `xor_ne_zero`, `xor3_ne_zero`, `xor3_ne`, `good_swap` und `ne_add_one`.

## Sätze im Wortlaut

Alle im Namensraum `YangBounds.A10`. Belegart jeweils: hergeleitet (Lean); die mit `decide +kernel` geführten zusätzlich nachgerechnet.

### `K6Direct.lean`

Bezeichnungen: `outerL u w` ist u ⊗ w ∈ E = F₂^{3×m}. `Sof F` ist der Spann der u ⊗ g und `Wof F` der Spann der g, jeweils über eine endliche Menge `F` von Paaren (P, g). `Fall G` ist die Menge aller (P, g) mit g ∈ G_P. `Gc alg c P` ist `Gsp (frameOf alg) (rval alg) P c`, also Fables G_{P,c}. Damit ist `Sof (Fall (Gc alg c))` Fables Σ_P P ⊗ G_{P,c} (Dimension r_c) und `Wof (Fall (Gc alg c))` Fables Σ_P G_{P,c} (Dimension w_c).

```lean
theorem ext_le (F J : Finset (Fin 8 × (Fin m → ZMod 2)))
    (hJ : ∀ x ∈ J, x.1 = 0 → x.2 = 0) :
    finrank (ZMod 2) (Wof (J ∪ F)) + finrank (ZMod 2) (Sof F) ≤
      finrank (ZMod 2) (Sof (J ∪ F)) + finrank (ZMod 2) (Wof F)

theorem lemH_fin : ∀ a : Fin 8 → ZMod 2, a 0 = 0 → (∀ i : Fin 3, ∑ P, decode P i * a P = 0) →
    ∀ P : Fin 8, P ≠ 0 →
      a P = ∑ i, decode P i * (a (unitPt i) + ∑ Q, a Q) + ∑ Q, a Q

theorem lemH (hw0 : w 0 = 0) (hrel : ∑ P, outerL (decode P) (w P) = 0) (P : Fin 8)
    (hP : P ≠ 0) : w P = xv w (decode P) + sw w

theorem para (hw0 : w 0 = 0) (hrel : ∑ P, outerL (decode P) (w P) = 0) {P Q R : Fin 8}
    (hP : P ≠ 0) (hQ : Q ≠ 0) (hR : R ≠ 0) (hS : P ^^^ Q ^^^ R ≠ 0) :
    w P + w Q + w R + w (P ^^^ Q ^^^ R) = 0

def S2 : Prop := ∀ P Q : Fin 8, P ≠ Q → P ≠ 0 → Q ≠ 0 → ∀ u, u ∈ G P → u ∈ G Q → u = 0

theorem lemQ (hS2 : S2 G) (hw : ∀ P, w P ∈ G P) (hw0 : w 0 = 0)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) {P Q : Fin 8} (hPQ : P ≠ Q) (hP : P ≠ 0)
    (hQ : Q ≠ 0) (h1 : w P = 0) (h2 : w Q = 0) : ∀ R, w R = 0

theorem rel_dim (hS2 : S2 G) (hw : ∀ P, w P ∈ G P) (hw0 : w 0 = 0)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) (hne : ∃ P, w P ≠ 0) :
    finrank (ZMod 2) (Wof (univ.image fun P => (P, w P))) + 2 ≤
      finrank (ZMod 2) (Sof (univ.image fun P => (P, w P)))

theorem finrank_W_le_S (hG0 : G 0 = ⊥) :
    finrank (ZMod 2) (Wof (Fall G)) ≤ finrank (ZMod 2) (Sof (Fall G))

theorem two_add_finrank_W_le (hS2 : S2 G) (hG0 : G 0 = ⊥) (hw : ∀ P, w P ∈ G P)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) (hne : ∃ P, w P ≠ 0) :
    finrank (ZMod 2) (Wof (Fall G)) + 2 ≤ finrank (ZMod 2) (Sof (Fall G))

theorem class_rep (b : TestForm X) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hdiag : ∀ t c, b.f (fr t c) (R t c) = 0)
    (t : Ω) {c c' : Fin 3} (hcc : c ≠ c') :
    b.f (fr t c') (R t c) = b.f (fr t 0) (R t 1)

theorem exists_dual (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m)
    (t₀ : OmegaT alg) : ∃ N ∈ LinearMap.ker (Gm alg).mulVecLin, ∀ t : OmegaT alg,
      (testOf N).f (frameOf alg t 0) (rval alg t 1) = if t = t₀ then 1 else 0

theorem card_add_finrank_S_le (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) (c : Fin 3) :
    Fintype.card (OmegaT alg) + finrank (ZMod 2) (Sof (Fall (Gc alg c))) ≤
      3 * finrank (ZMod 2) (Wof (Fall (Gc alg c)))

theorem ten_S2 (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) (c : Fin 3) : S2 (Gc alg c)

theorem ten_sum_S (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) ≤ 19

theorem ten_point_direct (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) (c : Fin 3)
    (w : Fin 8 → (Fin 10 → ZMod 2)) (hw : ∀ P, w P ∈ Gc alg c P)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) : w = 0

theorem ten_pointS1 (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    PointS1 (frameOf alg) (rval alg)
```

Dazu die Bausteine `outerL`, `contr`, `contr_outer`, `exists_contr`, `outer_eq_zero`, `outer_inj_left`, `two_le_finrank`, `ext_step`, `unitPt`, `sw`, `yv`, `xv`, `ker_cases`, `Sof_image`, `Wof_image`, `mem_Fall`, `Fall_zero`, `good_swap`, `finrank_Wrow`, `Gc_zero`, `outer_mem_D`, `outer_mem_Wrow`, `Sof_le_D`, `Sof_le_Wrow` und `rval_mem_W`.

### `K7Rel.lean`

```lean
theorem isRel_relOf {x : ↥T → ZMod 2} (hx : x ∈ LinearMap.ker (psi fr R T)) :
    IsRel fr R (relOf T x)

theorem two_le_finrank_ker_psi [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0) (t₀ : Ω)
    (hPS : PointS1 fr R) (hcard : finrank (ZMod 2) X + 1 ≤ Fintype.card Ω) :
    2 ≤ finrank (ZMod 2) (LinearMap.ker (psi fr R univ))

theorem ten_two_relations (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

theorem ten_restA10' (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) : RestA10' alg

theorem ten_rank_ge_50 : 50 ≤ tensorRank (ZMod 2) 3 2 10
```

Dazu `relOf`, `mem_relOf`, `relOf_nonempty`, `relOf_injective` und `exists_two_ne`. `psi`, `sigma`, `Gloc`, `Wsum`, `PointS1`, `IsRel` und `RestA10'` sind unverändert aus `A10Lower.lean`, `A10Tail.lean` und `K7Lines.lean` übernommen.

## Zuordnung zu den Prosaschritten

Quelle der Schritte: `erkundung/a10-a12/fable-beweisarchitektur.md`, übernommen als Gliederung, nicht als gegeben. Astras Ungleichung steht dort in §4 als übernommen aus `codex-astra-a11-a12-f2.md` §3.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| §3 Folgerung S2 | `ten_S2` | hergeleitet aus `ten_s1` mit dim U′ = 1. In der Form „ein u ≠ 0 liegt in höchstens einem G_{P,c} einer Farbe“; mehr braucht der Beweis nicht. |
| §4 Lemma H | `lemH_fin`, `lemH`, `para` | hergeleitet. Der Kern ist je Koordinate eine endliche Aussage über 256 Wertevektoren (nachgerechnet, `decide +kernel`). Statt der Nullsummenmengen der Fano-Ebene steht die explizite affine Formel w_P = x(P) + x₀ mit x₀ = Σ_P w_P. |
| §4 Lemma P | `lemQ`, `ker_cases`, `rel_dim`, `ext_le`, `two_add_finrank_W_le` | hergeleitet. **Abweichung im Weg:** Statt „Tensorbasis aus Endpunkten“ steht ein Erweiterungslemma: Fügt man reine Tensoren P ⊗ g einzeln hinzu, so wächst dim Σ g höchstens so stark wie dim Σ P ⊗ g (`ext_le`). Lokal: Hat eine Relation zwei Nullstellen, so ist sie null (`lemQ`, aus Lemma H und S2). Daher sind die Koeffizientenrelationen der Tensoren P ⊗ w_P höchstens die konstante (`ker_cases`). Die |A| Tensoren spannen also |A| − 1 Dimensionen, ihre rechten Faktoren höchstens |A| − 3 (`rel_dim`). Ohne Relation gibt dasselbe Lemma w_c ≤ r_c (`finrank_W_le_S`), was Astras Rechnung braucht. |
| §4 Astras Ungleichung r_c − w_c ≤ ⌊(2r_c − m − 1)/3⌋ | `exists_dual`, `class_rep`, `card_add_finrank_S_le` | hergeleitet, **mitbewiesen**, keine Voraussetzung. Bewiesen ist m + 1 ≤ 3w_c − r_c in der Form \|Ω\| + r_c ≤ 3w_c, für jedes straffe Verfahren und jedes m. Astras Ungleichung folgt daraus durch Umstellen. Beweis wie in der Prosa: Jede Klasse hat einen Vertreter P_{t,c′} ⊗ ρ_c(t) mit rechtem Faktor in W_c (`class_rep`, mit `term_test` und dem endlichen Fakt `good_swap`). Die Klassen sind modulo V₀ unabhängig; die duale Familie N_t ⊥ V₀ kommt aus (T2) (`exists_dual`, Beweis aus `testSet_indep` übernommen und umgestellt). Σ_P P ⊗ G_{P,c} liegt in V₀ ∩ F₂³ ⊗ W_c. |
| §4 Folgerung P1 (e_c = 0 bei m = 10) | `ten_sum_S`, `ten_point_direct` | hergeleitet. Σ_c r_c ≤ 19 aus `ten_s1` mit U′ = X. Dann wie in der Prosa: Aus \|Ω\| + r_c ≤ 3w_c und w_c ≤ r_c folgt r_c ≥ 6 in jeder Farbe, also r_c ≤ 7. Lemma P gäbe w_c ≤ 5, also r_c ≤ 4. |
| §4 Punktdirektheit ⇒ `PointS1` | `ten_pointS1` | hergeleitet. Die Abbildung ⊕_P G′_{P,c} → D_c ∩ F₂³ ⊗ U′ ist nach P1 injektiv; mit `ten_s1` folgt die Summe. |
| §5 Lemma R1 (b ≥ 2) | `two_le_finrank_ker_psi`, `ten_two_relations` | hergeleitet. **Abweichung:** Fable schätzt g = Σ dim G_{P,c} über dim(V₀ ∩ F₂³ ⊗ X′) = 2m − 1 − 3l ab. Hier steht stattdessen `PointS1` mit U′ = X′, also g ≤ 2 dim X′ − 1. Das gibt b ≥ \|Ω\| + 1 − dim X′ = 2 + l (Fable: 2 + 2l); für das Ziel genügt b ≥ 2. Zwei verschiedene Elemente ≠ 0 von Λ = ker φ sind zwei verschiedene nichtleere Relationen (`relOf`). |
| §4 Ausnahme m = 11, r = (9,6,6) | — | nicht Gegenstand dieses Auftrags. Bei m = 11 schließt die Zahlenrechnung von `ten_point_direct` nicht (r_c = 9, w_c = 7 ist mit allen vier Ungleichungen verträglich). |

## Was offen bleibt

Für m = 10 nichts im Rahmen des Auftrags. Mit `ten_rank_ge_49` (Paket `paket-rahmenbruecke`) und `ten_rank_ge_50` steht in Lean 50 ≤ R_{F₂}(⟨3,2,10⟩). Eine passende obere Schranke habe ich nicht gesucht.

Für m = 11 (`eleven_rank_of_rest'`) fehlen weiterhin `NoProfile11 (ZMod 2) profileE11` und `RestA10'` bei Länge 54. Die Bausteine `card_add_finrank_S_le`, `finrank_W_le_S`, `two_add_finrank_W_le`, `lemQ` und `two_le_finrank_ker_psi` sind allgemein in m. `ten_S2`, `ten_sum_S` und `ten_point_direct` sind auf m = 10 zugeschnitten. Bei m = 11 bräuchte P1 zusätzlich den Ausnahmefall der Prosa (§4, dort von Astra übernommen) sowie `eleven_s1` mit `ten_rank_ge_50` als Voraussetzung `h50`.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-k6-k7/K6Direct.lean`
- `erkundung/char2-allgemein/lean/paket-k6-k7/K7Rel.lean`
- `erkundung/char2-allgemein/lean/paket-k6-k7-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag)
- `versuche/V-K67-LEAN-k6-k7.md`
- dieser Bericht
