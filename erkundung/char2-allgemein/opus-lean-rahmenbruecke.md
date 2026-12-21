Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-rahmenbruecke: Rahmenbrücke über F₂ in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-rahmenbruecke`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-rahmenbruecke.md`.
- **Lesestand:** `c3fa6a2bcbaa4364c5ca047d2d91024ceb4b6453` (Merge von Pull Request #1845), der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält (hinzugefügt in `02f8ed7`).
- **Verbrauch:** sieben Rechenblöcke, jeder unter dreißig Minuten (Werkzeugkette und Cache; Bau der Abhängigkeiten; `RBCount`; `RBFrame`; `RBBridge`; zwei Läufe für Korrekturen und den Gesamtlauf mit Sorry- und Achsenprüfung). Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Programm), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`; geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis ist mir nichts eingeblendet worden.

## Kurzfassung

Das Ziel des Auftrags – die ersten beiden Teile von `OpenA10` und `OpenA11` – ist in Lean ohne `sorry` hergeleitet, mit folgender Einschränkung bei m = 11: Die beiden Teile folgen für alle Verfahren mit Profil A₁₁; ein Verfahren der Länge 54 hat entweder Profil A₁₁ oder Profil E₁₁, und E₁₁ ist nicht ausgeschlossen (das war schon vorher offen, siehe `opus-lean-m11.md`).

1. **K3 und K4 allgemein in m** (`rahmenbruecke`, hergeleitet): Für jedes Verfahren `alg` der Länge r ≤ R_{F₂}(⟨3,2,m⟩) gibt es einen binären Rahmen über `RatFunc (ZMod 2)` und einen bewegten Rahmen `M` über `RatFunc (RatFunc (ZMod 2))` mit
   - 6m ≤ |Ω| + r (Satz 1 als Ungleichung, K4),
   - |Ω| + r ≤ 6m + 4g(M) + 4d(M) (Rahmenschranke, K3),
   - bei g(M) = d(M) = 0: |Ω| + r = 6m, und alle Rechtswerte der Rang-zwei-Stellen sind ≠ 0 (T3).
   Dabei ist |Ω| = `Fintype.card (OmegaT alg)` über F₂ selbst gezählt; die Rückübertragung vom bewegten Rahmen auf F₂ ist Teil des Satzes.
2. **m = 10, ohne Voraussetzung** (`ten_omega_rval`, hergeleitet): Jedes Verfahren der Länge 49 für ⟨3,2,10⟩ über `ZMod 2` hat genau elf Rang-zwei-Stellen, und alle ihre Rechtswerte sind ≠ 0. Damit ist `OpenA10 alg ↔ RestA10 alg` (`openA10_iff`), wobei `RestA10` nur noch die Teile (L), `PointS1` und die zwei Relationen enthält; `ten_rank_of_rest` führt 50 ≤ R_{F₂}(⟨3,2,10⟩) auf `RestA10` zurück.
3. **m = 11** (`eleven_omega_rval`, hergeleitet): Jedes Verfahren der Länge 54 für ⟨3,2,11⟩ über `ZMod 2` hat genau zwölf Rang-zwei-Stellen mit Rechtswerten ≠ 0, oder es besitzt einen bewegten Rahmen mit Profil E₁₁. `eleven_rank_of_rest` führt 55 ≤ R_{F₂}(⟨3,2,11⟩) auf den Ausschluss von E₁₁ und `RestA10` für alle Verfahren der Länge 54 zurück.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-rahmenbruecke/`, Modulliste `erkundung/char2-allgemein/lean/paket-rahmenbruecke-module.txt`. Die ersten dreizehn Zeilen der Liste sind dieselben Dateien wie in `paket-m11-module.txt` (unverändert aus `paket-lemma-f`, `paket-kubik`, `paket-f2-rest`, `paket-a10`, `paket-m11`); dann die drei neuen Module:

| Modul | Inhalt | importiert | Sätze im Achsen-Scan |
|---|---|---|---:|
| `RBCount.lean` | K4 über F₂: unabhängige Produkte, (W0)–(W3), `count_le`, `six_mul_le`, `rightVal_ne_zero_of_card_le` | `A10Dict` | 88 |
| `RBFrame.lean` | K3: Rahmenschranke im bewegten Rahmen, Invarianz von Ω unter Rahmenwechsel, Rückübertragung auf F₂, Restprofile mit Ω | `BinaryRestProfiles`, `RBCount` | 235 |
| `RBBridge.lean` | `rahmenbruecke`, m = 10 und m = 11 | `RBFrame`, `M11Dict` | 29 |

(Mitgezählt die automatisch erzeugten Hilfssätze.)

Workflow: In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-rahmenbruecke` (Liste `char2-allgemein/lean`) samt den beiden Pfaden `erkundung/char2-allgemein/lean/paket-rahmenbruecke-module.txt` und `erkundung/char2-allgemein/lean/paket-rahmenbruecke/**` unter `pull_request` und `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, wie der Workflow):** Lean 4.36.0 (Werkzeugkette aus dem GitHub-Release, weil `release.lean-lang.org` in dieser Sitzung gesperrt ist), Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`. Ablauf `erkundung_pakete.py stage` (alle sechzehn Dateien nach `lean/YangBounds/` kopiert), `lake build` der sechzehn Module: „Build completed successfully (18433 jobs)“. `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`. Warnungen nur von Lintern (ungenutzte `simp`-Argumente, veraltete Namen in den übernommenen Dateien). Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder gelöscht. Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste (hergeleitet durch `gen-axioms`, `lake env lean`, `axiom-report`):** `AXIOM-SUMMARY|theorems=934|nonstandard=0` über alle sechzehn Module. Jeder Satz der drei neuen Module hängt höchstens an `propext`, `Classical.choice`, `Quot.sound`; kein `sorryAx`, kein `native_decide` (nur `decide` für endliche Fakten über `ZMod 2`). Für die Hauptsätze:

| Satz | Achsen |
|---|---|
| `YangBounds.A10.count_le` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.rightVal_ne_zero_of_card_le` | propext, Classical.choice, Quot.sound |
| `YangBounds.Slope.Binary.card_Om_add_le` | propext, Classical.choice, Quot.sound |
| `YangBounds.Slope.Binary.binary_moving_frame_omega` | propext, Classical.choice, Quot.sound |
| `YangBounds.Slope.Binary.binary_frame_omega` | propext, Classical.choice, Quot.sound |
| `YangBounds.Slope.Binary.binary_rest_profile_omega` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.rahmenbruecke` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.ten_omega_rval` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.ten_rank_of_rest` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.eleven_omega_rval` | propext, Classical.choice, Quot.sound |
| `YangBounds.A10.eleven_rank_of_rest` | propext, Classical.choice, Quot.sound |

## Sätze im Wortlaut

### `RBCount.lean` (K4 über F₂, Namensraum `YangBounds.A10`)

```lean
def IndepProducts : Prop :=
  ∀ x : Fin r → ZMod 2,
    (∀ i a b j, ∑ t, x t * (amat alg t i a * bmat alg t b j) = 0) → x = 0

theorem indepProducts_of_le (h : r ≤ tensorRank (ZMod 2) 3 2 m) : IndepProducts alg

theorem brent_colour (c c' i : Fin 3) (j : Fin m) :
    ∑ t, (leftVal alg t c i * rightVal alg t c' j) • alg.coeff t =
      if c = c' then 0 else unitMatrix i j

theorem finrank_V_add_le : finrank (ZMod 2) (Vsp alg) + 3 * m ≤ r

theorem card_Y_add_finrank_D_le (hI : IndepProducts alg) (c : Fin 3) :
    (Yc alg c).card + finrank (ZMod 2) (Dsp alg c) ≤ finrank (ZMod 2) (Vsp alg)

def Omega' : Finset (Fin r) :=
  univ.filter fun t => (∀ c, leftVal alg t c ≠ 0) ∧ ∀ c, rightVal alg t c ≠ 0

theorem finrank_perp_le :
    finrank (ZMod 2) (LinearMap.ker (Gm alg).mulVecLin) ≤ (Omega' alg).card

theorem count_le (hI : IndepProducts alg) :
    12 * m ≤ 2 * r + Fintype.card (OmegaT alg) + (Omega' alg).card

theorem six_mul_le (hI : IndepProducts alg) : 6 * m ≤ r + Fintype.card (OmegaT alg)

theorem rightVal_ne_zero_of_card_le (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) (t : OmegaT alg) (c : Fin 3) :
    rval alg t c ≠ 0
```

### `RBFrame.lean` (K3, Namensraum `YangBounds.Slope.Binary`)

```lean
theorem card_Om_add_le (hm : Moves alg M) (hs : Scaled M) :
    ((Om M).card : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M

theorem card_Om_moves (hm : Moves alg M) : (Om M).card = (Om alg).card

theorem card_Om_frameOf {A B : BilinearAlgorithm K 3 2 m r} (h : FrameOf A B) :
    (Om B).card = (Om A).card

theorem mn_ne_zero_iff_omega (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (t : Fin r) :
    mn (coeffMat (alg0.alpha t)) ≠ 0 ↔ ∀ c, A10.leftVal alg0 t c ≠ 0

theorem card_Om_baseChange (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    (Om (alg0.baseChange (RatFunc (ZMod 2)))).card = Fintype.card (A10.OmegaT alg0)

theorem binary_moving_frame_omega (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r)
    (h0 : ∀ t, alg0.alpha t ≠ 0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      Scaled alg ∧ FiberProp alg ∧ BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (Om M).card = Fintype.card (A10.OmegaT alg0)

theorem binary_frame_omega (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r)
    (hI : A10.IndepProducts alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (Fintype.card (A10.OmegaT alg0) : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M

theorem binary_rest_profile_omega (hm10 : 10 ≤ m) (hm15 : m ≤ 15) (hr : r + 1 = 5 * m)
    (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (hI : A10.IndepProducts alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈ restProfiles m ∧
        (Fintype.card (A10.OmegaT alg0) : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M
```

### `RBBridge.lean` (Namensraum `YangBounds.A10`)

```lean
theorem rahmenbruecke (hR : r ≤ tensorRank (ZMod 2) 3 2 m) :
    ∃ (alg' : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      Slope.Binary.BinaryFrame alg' ∧ Slope.Moves alg' M ∧ K327.Scaled M ∧ K327.FiberProp M ∧
        6 * m ≤ Fintype.card (OmegaT alg) + r ∧
        (Fintype.card (OmegaT alg) : ℤ) + r ≤ 6 * m + 4 * Slope.g M + 4 * Slope.d M ∧
        (Slope.g M = 0 → Slope.d M = 0 →
          Fintype.card (OmegaT alg) + r = 6 * m ∧ ∀ t c, rval alg t c ≠ 0)

theorem ten_rank_ge_49 : 49 ≤ tensorRank (ZMod 2) 3 2 10

theorem ten_omega_rval (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    Fintype.card (OmegaT alg) = 11 ∧ ∀ t c, rval alg t c ≠ 0

def RestA10 {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : Prop :=
  (∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card) ∧
    PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

theorem openA10_iff (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) : OpenA10 alg ↔ RestA10 alg

theorem ten_rank_of_rest (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10 alg) :
    50 ≤ tensorRank (ZMod 2) 3 2 10

theorem eleven_omega_rval (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54) :
    (Fintype.card (OmegaT alg) = 12 ∧ ∀ t c, rval alg t c ≠ 0) ∨
      ∃ (alg' : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
        (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54),
        Slope.Binary.BinaryFrame alg' ∧ Slope.Moves alg' M ∧ K327.Scaled M ∧
          K327.FiberProp M ∧
          (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
            Slope.Binary.profileE11

theorem eleven_rank_of_rest (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11)
    (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, RestA10 alg) :
    55 ≤ tensorRank (ZMod 2) 3 2 11
```

`RestA10` hängt nicht von m ab; bei m = 11 sind es dieselben drei Teile wie in `OpenA11` (die Schranke 12 an |Ω| und die Rechtswerte stehen nur in den ersten beiden Teilen).

## Zuordnung zu den Prosaschritten

Quelle der Prosaschritte: `erkundung/a10-a12/fable-beweisarchitektur.md` (§9.1, K3 und K4), übernommen als Zielbeschreibung, nicht als Beweis.

### K4: Satz 1 und (T3) — `RBCount.lean`

- **Unabhängige Produkte** (hergeleitet): Ist r ≤ R, so sind die r Produkte α_t ⊗ β_t linear unabhängig (`indepProducts_of_le`). Sonst ließe sich ein Term mit x_t ≠ 0 weglassen und die übrigen umgewichten; das gäbe ein Verfahren der Länge r − 1 < R. Folgerung: α_t ≠ 0 für alle t (`alpha_ne_zero_of_indep`), gebraucht für den Rahmenbau.
- **(W0)** (hergeleitet): Brents Gleichungen nach Farben zerlegt (`brent_colour`): Σ_t ℓ_c(t)_i r_{c′}(t)_j · coeff_t = [c ≠ c′] E_{ij}.
- **(W1)** (hergeleitet): dim V + 3m ≤ r (`finrank_V_add_le`), über eine injektive Abbildung `Wt` in den Kern der Auswertungsabbildung `Zlin` und `finrank_E` (dim E = 3m).
- **(W2)** (hergeleitet): |Y_c| + dim D_c ≤ dim V (`card_Y_add_finrank_D_le`), Aufspaltung über die Projektion auf die Farbe c; hier geht `IndepProducts` ein.
- **(W3)** (hergeleitet): dim V₀^⊥ ≤ |Ω′| (`finrank_perp_le`), Ω′ = Stellen mit allen Links- und allen Rechtswerten ≠ 0, über die injektive Abbildung `nuMap`.
- **Satz 1 als Ungleichung** (hergeleitet): 12m ≤ 2r + |Ω| + |Ω′| (`count_le`), daraus mit Ω′ ⊆ Ω: 6m ≤ r + |Ω| (`six_mul_le`). Das ist die Richtung „r ≥ 6m − |Ω|“ aus Fables r = 6m − |Ω| + σ/2; die Gleichung mit σ ist **nicht** formalisiert und wird nicht gebraucht.
- **(T3)** (hergeleitet): Ist |Ω| + r ≤ 6m, so ist |Ω′| = |Ω|, also sind alle Rechtswerte der Rang-zwei-Stellen ≠ 0 (`rightVal_ne_zero_of_card_le`).

### K3: Rahmenbrücke — `RBFrame.lean`

- **Rahmenschranke im bewegten Rahmen** (hergeleitet): |Ω_M| + r ≤ 6m + 4g + 4d (`card_Om_add_le`). Herleitung: |Ω_M| ≤ q + (ℓ − k′) + u über ker P = K″ (Quotientenabbildung), K′ ≤ K″ und U = K′ ⊓ K^Ω; dazu aus dem Hauptbaum q ≤ g + d, u ≤ u_S + g, u_S + ν ≤ d + q, dim J₃₀ + dim S = 3m, k′ + 3m = r, d = ℓ − k′ − ρ und g = k′ − dim S. Bei g = d = 0 und r = 5m − 1 ergibt sich |Ω_M| ≤ m + 1, zusammen mit K4 also |Ω| = m + 1 (Fables K3 in der Form „g = d = 0 ⇒ |Ω| = m + 1“).
- **Ω ist eine Rahmeninvariante** (hergeleitet): Rang 2 der 3×2-Koeffizientenmatrix ⇔ Kreuzprodukt der Spalten ≠ 0 (`rank_eq_two_iff`); das Kreuzprodukt verhält sich multiplikativ unter Basiswechsel (`mn_mul`) und Körpererweiterung (`mn_map`). Daraus: |Ω| bleibt beim Rahmenbau (`card_Om_frameOf`), beim Bewegen (`card_Om_moves`) und bei der Erweiterung F₂ → `RatFunc (ZMod 2)` (`card_Om_baseChange`) gleich.
- **Rückübertragung auf F₂** (hergeleitet): Über F₂ ist „Kreuzprodukt ≠ 0“ gleichwertig mit „alle drei Linkswerte ≠ 0“ (`mn_ne_zero_iff_omega`, endliche Fallunterscheidung mit `decide`). Damit ist |Ω_M| = `Fintype.card (OmegaT alg0)` (`binary_moving_frame_omega`).
- **Restprofile mit Ω** (hergeleitet, mit übernommenen Bausteinen): Für 10 ≤ m ≤ 15 und r = 5m − 1 liegt das Profil des bewegten Rahmens in `restProfiles m`, und die Rahmenschranke gilt (`binary_rest_profile_omega`). Bei m = 10 hat das einzige Restprofil g = d = 0; bei m = 11 hat A₁₁ g = d = 0, E₁₁ hat g = 0, d = 1.

### Zusammenführung — `RBBridge.lean`

- `rahmenbruecke` (hergeleitet) setzt K3 und K4 für beliebiges m zusammen.
- `ten_omega_rval` (hergeleitet): Mit r = 49 und g = d = 0 gilt 60 ≤ |Ω| + 49 ≤ 60, also |Ω| = 11, und (T3) gibt die Rechtswerte.
- `eleven_omega_rval` (hergeleitet): Bei A₁₁ dasselbe mit 66 ≤ |Ω| + 54 ≤ 66; bei E₁₁ wird der Rahmen zurückgegeben.
- `ten_rank_of_rest`, `eleven_rank_of_rest` (hergeleitet) rufen `ten_rank_of_openA10` (`paket-a10`) und `eleven_rank_of_openA11` (`paket-m11`) auf.

## Benutzte Ergebnisse

**Hauptbaum `lean/YangBounds/`** (übernommen, unverändert benutzt): für bewegte Rahmen über beliebigen Körpern `Moves`, `exists_moving_frame`, `shearedA` (`SlopeFrame`), `moving_fiberProp` (`SlopeFiberK52`), `qOm_le`, `uU_le`, `uS_add_nu_le` (`SlopePairSpace`), `syzygy_dimension` (`SlopeErrorSpace`), `decomp_finrank_Kprime` (`K327Decomp`), `finrank_KOn` (`K327Operators`), `scaleAlg`, `coeffMat`, `Om`, `Scaled`, `FiberProp` (`K327Defs`), `R328.Usp`, `pair_forms`, `lemmaA_with_factor`, `scale_props`, `apoint_change`, `sn2_of_stronglyNormalized`, `infinite_ratFunc`, `slope_dimension_identities`, `koszul_defects_nonneg`, `YangN3Teil3.finrank_map_add_finrank_inf_ker`, `tensorRank_le`, `tensorRank_attained`.

**Vorhandene Pakete** (übernommen, unverändert benutzt): `binaryFrame_scaleAlg_changeBasis`, `form_expand`, `mul_unit_mul`, die `BinaryCoeffs`-Sätze und `two_eq_zero_ratFunc` (`paket-lemma-f`); `binary_s_eq_zero`, `binary_slope`, `six_n_le_S`, `frobWitness_of_moves` (`paket-kubik`, `paket-lemma-f`); `restProfiles` (`paket-f2-rest`); `OmegaT`, `rval`, `leftVal`, `rightVal`, `frameOf`, `OpenA10`, `ten_rank_of_openA10` (`paket-a10`); `binary_eleven_rank_ge_54`, `profileE11`, `NoProfile11`, `OpenA11`, `eleven_rank_of_openA11` (`paket-m11`).

**Kopien privater Sätze** (übernommen, im Wortlaut als eigene Sätze im neuen Paket, weil die Vorlagen `private` sind): `map_unit` (Vorlage `map_unitMatrix` im Hauptbaum), `rb_rest_arith`, `rb_rest_list` (Vorlagen `rest_arith`, `rest_list` in `paket-f2-rest`), `frame_gen_binary_of` (Vorlage `frame_gen_binary` in `paket-lemma-f`, mit der zusätzlichen Folgerung `FrameOf`).

## Offenes Ziel

Für 50 ≤ R_{F₂}(⟨3,2,10⟩) bleibt in Lean (`ten_rank_of_rest`):

```lean
∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10 alg
```

also (L), `PointS1` und zwei verschiedene nichtleere Relationen. Für 55 ≤ R_{F₂}(⟨3,2,11⟩) bleibt (`eleven_rank_of_rest`) dasselbe bei Länge 54 und zusätzlich `NoProfile11 (ZMod 2) profileE11`. Die Rahmenschritte K5–K7 aus Fables Architektur sind nicht Gegenstand dieses Auftrags und nicht angefasst.

## Abweichungen vom Prosaweg

- Satz 1 steht nur als Ungleichung 6m ≤ r + |Ω| (hergeleitet über 12m ≤ 2r + |Ω| + |Ω′|), nicht als Gleichung r = 6m − |Ω| + σ/2. Für „straff ⇔ |Ω| = m + 1“ genügt das zusammen mit der Rahmenschranke.
- K3 steht als Schranke |Ω| + r ≤ 6m + 4g + 4d für alle g, d, nicht nur bei g = d = 0. Die Konstante 4 ist grob; sie reicht, weil die Restprofile bei m = 10 und bei A₁₁ g = d = 0 haben.
