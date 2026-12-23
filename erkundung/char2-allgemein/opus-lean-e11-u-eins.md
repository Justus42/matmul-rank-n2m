Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-u-eins: E₁₁ in Lean, u ≥ 1, Satz 55 auf den Fall u = 1 zurückgeführt, erste Fehlersyzygie

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-u-eins`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-u-eins.md`.
- **Lesestand:** `c330773` („Begleitchat: Lean-Fortschritt und Dot-Bericht aufnehmen, Folgeaufträge“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Beginn und beim Abschluss stand `main` auf `d9f8dd9` (Merge von Pull Request #2015).
- **Verbrauch:** drei von zwölf Rechenblöcken, jeder unter dreißig Minuten.
  1. Werkzeugkette (Lean 4.36.0, ohne elan), Mathlib-Cache, Bau der vorhandenen Bauliste mit 50 Modulen. Gelesen: Auftrag, Vorbericht `opus-lean-e11-schluss.md`, Dot `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §§1–5, Astra `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §6 und die benutzten Module. Wegwahl (siehe unten). Satz u ≥ 1.
  2. Rückführung auf u = 1, Endsatz bedingt, Daten des Falls u = 1 (ℓ, q, erste Fehlersyzygie, |Y|, C_Y, lokale Kerne), ebene Geometrie, Dot §3 erster Absatz.
  3. Paketlauf wie in Actions, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean;
  - *nachgerechnet*: Arithmetik mit `ring`, `linear_combination`, `decide`, `omega`; die Koeffizienten der sieben `linear_combination` in `rank_two_line` habe ich vorher mit sympy bestimmt;
  - *übernommen*: aus einem vorhandenen Modul oder aus der Prosa, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

# Teil 1

## Ergebnis

**Der Endsatz `R_F₂(⟨3,2,11⟩) ≥ 55` steht nicht.** Er steht bedingt, mit einer einzigen Annahme, die nur noch den Fall (k_H, L, u) = (11, 21, 1) betrifft:

> `eleven_rank_of_noU1 (h : NoE11U1) : 55 ≤ tensorRank (ZMod 2) 3 2 11`.

`NoE11U1` verlangt: Kein `BinaryFrameAB` über `RatFunc (ZMod 2)` mit bewegtem Rahmen im Profil E₁₁, `FiberProp`, k_H = 11, L = 21 und u = 1. Die Fälle u = 0 (neu, `u_pos`), u = 2 (`E11Schluss.noE11AB_u_two`, #2012) und u ≥ 3 (`E11Kubik.u_le_two`) sind darin schon ausgeschieden, ebenso k_H = 10 (`E11Quadrik.e11_k11_noProfile`).

Im Fall u = 1 steht Dot §2 und Dot §3 bis einschließlich „Nach binärem Koordinatenwechsel und Skalierung von f sei also E = X“: Die Relation hat Rang zwei, ihr Kern ist ein binärer Punkt u_q, und E ist parallel zu einer der drei binären Geraden durch u_q (`first_syzygy_line`). Es fehlen Dot §3 ab „Jetzt ist 𝒬 = YR + X(X+Y)e₁“, Dot §4 und Dot §5.

Eine Lücke in der Prosa habe ich auf dem formalisierten Stück nicht gefunden.

## Wegwahl: Dot statt Astra §6

Der Auftrag fragt zuerst, ob der Annullator-Weg von Astra §6 nötig ist. Er ist es nicht, jedenfalls nicht für die Teile, die hier stehen:

- **u = 0.** Dot §2 (letzter Absatz) zeigt mit der Quadrik 𝒬 = R(𝐗^[2]) direkt U ≠ 0. In Rahmenkoordinaten ã = S^{-T}a ist das kurz: 𝒬 liegt in HP₂ ⊆ S, verschwindet auf Y, weil ã auf jeder Y-Klasse ein Vielfaches eines binären Vektors ist, und 𝒬 = 0 hieße Rang eins für R. Damit entfallen für u = 0 Annullator F, K = Z^⊥, die Paarung mit Z und `sec3_aug`/`sec3_core`.
- **u = 1.** Dot §3 schreibt selbst: „Dies benutzt nicht die eigenständige Dimensionsaussage über die ersten Fehler aus Astra §6.“ Gebraucht werden nur ℓ = q_Ω = 1 und die erste Fehlersyzygie. Die habe ich aus `SyzU` und dem Annullatorverbot (`E11Elf.no_annihilator`) gewonnen.
- **Schlussrechnung.** Dots §5 ersetzt die Multiplizitätsrechnung aus Astra §6 durch die Projektion auf ⟨2,2,3⟩ mit der Prüfung der 216 Tripel. `sec3_core`/`sec3_aug` (#2004) brauche ich auf diesem Weg nicht.

## Ergebnis je Schritt

| Schritt | Ergebnis | Lean | Beleg |
|---|---|---|---|
| 1a. u ≥ 1 (Dot §2, letzter Absatz) | **steht** | `u_pos`, `u_ne_zero_frame`; Hilfen `quad_data`, `bpt_idem`, `aT_sq_on_Ys`, `aVec_mulVec`, `aT_mulVec`, `sq_rel`, `sq_rel'`, `lin_repr`, `lin_ne_zero` | hergeleitet; `E11Elf.e11_rel` (Rel₂ = P₁R, Rel₃ = P₂R), `E11Quadrik.aT_on_Yc` übernommen |
| 1b. u = 1: `SyzU`, ℓ = q_Ω = 1 (Astra §6 Abs. 1, Dot §3 Abs. 1 Satz 1) | **steht** | `syzU_u_one`, `ell_eq_one` | hergeleitet; `E11KZehn.errors_zero`, `E11KZehn.relation_zero` übernommen |
| 1c. Ein erstes Fehlertripel ist nicht null (Dot §3: „Es gibt ein nichtnulliges u(h)“) | **steht** | `first_error_exists`, `firstTriple`, `fst_mem`, `firstTriple_mem`, `firstTriple_sum`, `snd_mem_U` | hergeleitet |
| 1d. Erste Fehlersyzygie D(a)U₀ + E(a)f = 0 mit unabhängigen D, E | **steht** | `first_syzygy`, `no_lin_ann`, `b0_fst_mem`, `firstTriple_b0`, `onSet_mem_sup` | hergeleitet; Annullatorverbot `E11Elf.no_annihilator` übernommen |
| 1e. Zählungen \|Y\| ≤ 39, dim C_Y ≤ 20 | **steht** | `card_Y_le`, `CY_le_u1`, `finrank_KpY` | hergeleitet |
| 1f. Lokale Kerne für u = 1: Σ dim K_P ≤ 8, ⨆ K_P = F⁴ | **steht** | `sup_ker_u1`, `local_kernels_u1` | hergeleitet nach dem Muster von `E11RangDrei.sup_ker_e11` (dort u = 2) |
| 1g. Rang ≤ 2 ⇒ binäre Nullstelle der Relation (Dot §2 Abs. 2) | **steht** | `binary_zero`, `rel_rank_three_or_binary` | hergeleitet; `E11RangEins.exists_rel` übernommen |
| 1h. Dot §3 Abs. 1 Rest: Rang drei unmöglich, Rang zwei, E parallel zu einer binären Geraden durch den Kernpunkt | **steht** | `first_syzygy_line`; ebene Geometrie `rank_three_false`, `rank_two_line`, `avoid`, `par_of_ker`, `smul_of_par`, `one_of_three`, `third_zero` | hergeleitet; Koeffizienten in `rank_two_line` nachgerechnet |
| 1i. Lokalisierung von ℒ_Y an einem Y-Punkt P₀ (Dot §3 Abs. 1, Sätze 2–3) | **steht nicht** | – | – |
| 1j. Dot §3 Abs. 2: Normalform 𝒬 = YR + X(X+Y)e₁, f = D(a)(X+Y)(a)h₁, U₀ = X(a)(X+Y)(a)h₁, X(P₀) = 0, Y(P₀) ≠ 0, Eindeutigkeit der ersten Fehlersyzygie, Folgen auf Y | **steht nicht** | – | – |
| 1k. Dot §4: drei Rechtsformen j, k, i gleichzeitig binär | **steht nicht** | – | – |
| 1l. Dot §5: Projektion auf ⟨2,2,3⟩, 216 Tripel | **steht nicht** | – | – |
| 2. Fallunterscheidung nach k_H ohne `hbin` | **steht** (schon vor diesem Auftrag) | `E11Quadrik.e11_k11_noProfile`, `E11Quadrik.e11_k11_frame`, `E11Rahmen.e11_cases_frame` | übernommen. `e11_k11_frame` arbeitet mit `BinaryFrame` und h2 : 2 = 0, ohne `hbin`; den Fall (10, 18, 2) schließt `E11Quadrik.crossY_frame`. Neu ist nur der Anschluss an `BinaryFrameAB` in `u_eq_one_noProfile`. |
| 3. Endsatz | **steht bedingt** auf `NoE11U1` | `u_eq_one_noProfile`, `NoE11U1`, `noProfile11AB_of_noU1`, `eleven_rank_of_noU1` | hergeleitet; `A10.eleven_rank_of_noE11AB` übernommen |

## Der Gang

Bezeichnungen wie in den Vorberichten: F = RatFunc k, ã = `E11Rahmen.aT c S T` die Rahmenkoordinaten, H = Hᴱ, S = HP₁ᴱ ⊇ HP₂ᴱ, U = `R328.Usp M` = S ∩ F^Ω, pt q = `E11Quadrik.bpt F q` die sieben binären Punkte, Y_q = `E11Festigkeit.Ys M S q`.

1. **u ≥ 1 (`u_pos`).** Sei h eine Basis von H und R die lineare Relation (`E11Elf.e11_rel`), in ã geschrieben R_j(a) = Σ_l ρ_{jl} ã_l. Setze Q = Σ_j Σ_l ρ_{jl} ã_l² h_j (`quad_data`).
   - Q ∈ HP₂ ⊆ S, weil `aT_mul_mem` zweimal greift.
   - Auf Y_q ist ã(t) = μ · u_q mit binärem u_q, also ã_l(t)² = μ ã_l(t) (`bpt_idem`, `aT_sq_on_Ys`) und Q(t) = μ Σ_j R_j(a(t)) h_j(t) = 0. Also Q ∈ U.
   - Wäre Q = 0, so wäre die Spalte (Σ_l ρ_{jl} Y_l²)_j eine quadratische Relation, also D·R (Rel₂ = P₁R). Vergleich an den Punkten e_l und e_l + e_m gibt ρ_{jl} = δ_l ρ_{jl} und für δ_l = δ_m = 1 auch ρ_{jl} = ρ_{jm} (Charakteristik zwei). Dann hat R Rang eins, gegen `RankTwo R`.
2. **Rückführung (`u_eq_one_noProfile`).** In der Lage von `NoProfile11AB (ZMod 2) profileE11`: k_H = 11 und L = 21 aus `e11_k11_noProfile`, u ≤ 2 aus `u_le_two`, u ≠ 2 aus `noE11AB_u_two`, u ≠ 0 aus `u_pos`. Es bleibt u = 1.
3. **Daten für u = 1.**
   - `syzU_u_one`, `ell_eq_one`: Mit ℓ = 0 machte `SyzU` alle Fehlertripel null (`errors_zero`), dann stürbe die lineare Relation auf H (`relation_zero`), obwohl dim T(H) = 3·4 − 11 = 1. Also ℓ = q_Ω = 1.
   - `first_error_exists`: Wären alle ersten Tripel null, gälte dasselbe Argument.
   - `first_syzygy`: Die Komponenten eines nichtnulligen ersten Tripels liegen in K′. Ihre Y-Teile liegen in der Geraden M_Y (ℓ = 1), und nicht alle Y-Teile verschwinden. Zieht man Vielfache einer Komponente f ab, bleiben Vektoren in U. Das gibt firstTriple = d U₀ + e f und, aus Σ aᵢ · Tripelᵢ = 0, D(a)U₀ + E(a)f = 0. E = 0 oder D = cE gäbe einen linearen Annullator von U₀ oder von cU₀ + f, gegen `no_annihilator`.
   - `card_Y_le`, `CY_le_u1`: |Y| ≤ 39 und dim (HP₃)_Y ≤ 20, aus dim K′_Y = 20 (`finrank_KpY`) und F^Y ⊆ K′_Y + b₀K′_Y (`onSet_mem_sup`).
   - `local_kernels_u1`: wie `sup_ker_e11`, mit u = 1 und der Schranke 20 statt 19.
   - `binary_zero` (Dot §2 Abs. 2): Hat die Relation Rang ≤ 2, dann hat sie eine binäre Nullstelle pt q. Sonst gäben die sieben Geraden ⟨R u_q⟩ ⊆ K_q ∩ im R mit `E11RangEins.count_le` die Ungleichung 4 + 7 ≤ Σ dim K_q + rk R ≤ 8 + 2.
4. **Dot §3 Abs. 1 (`first_syzygy_line`).** Mit U₀ = Q(a) und f = 𝓕(a) hebt sich die erste Syzygie zu D𝒬 + E𝓕 ∈ Rel₃ = P₂R, also D𝒬 + E𝓕 = BR. Ausgewertet an y ∈ ker E mit D(y) ≠ 0 heißt das ρy ∥ ρy^[2] (in Lean: `E11RangEins.Par4`). Ebene Geometrie über dem unendlichen Körper F:
   - `rank_three_false`: Ist ρ injektiv, so folgt y ∥ y^[2] auf ker E außerhalb ker D, also y_i y_j (y_j − y_i) = 0, und alle Koordinaten von ε verschwinden. Das ist Dots „keine gemeinsame lineare Teilerform“.
   - Also Rang zwei, und `binary_zero` gibt ker ρ = ⟨pt q⟩.
   - `rank_two_line`: Bei Rang zwei mit Kern pt q ist ε parallel zu einem pt q′ mit pt q′ · pt q = 0, also zu einer der drei binären Geraden durch u_q. Das ist Dots „E = X nach binärem Koordinatenwechsel“.

## Sätze im Wortlaut

Abkürzungen: `F = RatFunc k`, `ã = E11Rahmen.aT c S T`, `Hᴱ = Hsp (aVec M) (Jspace M)`, `HP₁ᴱ = mulP1 (aVec M) Hᴱ`, `V = Fin 54 → F`. `hP` steht für `(Slope.v M, …, Slope.s M) = Slope.Binary.profileE11`.

```lean
theorem u_pos (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) (hP) (hk : finrank F HP₁ᴱ = 11) :
    0 < Slope.Brent.uDim M

theorem u_eq_one_noProfile (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
    (M : BilinearAlgorithm F₂ 3 2 11 54)
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M) (hP) :
    finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
      finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21 ∧
      Slope.Brent.uDim M = 1

def NoE11U1 : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54) (M : BilinearAlgorithm F₂ 3 2 11 54),
    Slope.Binary.BinaryFrameAB alg → Slope.Moves alg M → Scaled M → FiberProp M →
      (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
        Slope.Binary.profileE11 →
      finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 →
      finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21 →
      Slope.Brent.uDim M = 1 → False

theorem noProfile11AB_of_noU1 (h : NoE11U1) :
    Slope.Binary.NoProfile11AB (ZMod 2) Slope.Binary.profileE11

theorem eleven_rank_of_noU1 (h : NoE11U1) : 55 ≤ tensorRank (ZMod 2) 3 2 11
```

Dabei ist `F₂ = RatFunc (RatFunc (ZMod 2))` (lokale Schreibweise im Modul).

```lean
theorem first_syzygy (hm : Slope.Moves alg M) (hs : Scaled M) (hP)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    ∃ (h : S8.f0N M) (U₀ f : V) (d e : Fin 3 → F), U₀ ∈ R328.Usp M ∧ U₀ ≠ 0 ∧
      f ∈ mulP1 (aVec M) (Jspace M) ∧ onSet (Yset M) f ≠ 0 ∧
      (∀ i, firstTriple h i = d i • U₀ + e i • f) ∧ e ≠ 0 ∧ (∀ c : F, d ≠ c • e) ∧
      ∀ t, (∑ i, d i * aVec M i t) * U₀ t + (∑ i, e i * aVec M i t) * f t = 0

theorem local_kernels_u1 (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP) (hk : finrank F HP₁ᴱ = 11)
    (hu : Slope.Brent.uDim M = 1)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ Ks : Fin 7 → Submodule F (Fin 4 → F),
      (∀ p γ, γ ∈ Ks p ↔ ∀ t ∈ E11Festigkeit.Ys M S p, ∑ n, γ n * b n t = 0) ∧
      ∑ p, finrank F (Ks p) ≤ 8 ∧ ⨆ p, Ks p = ⊤

theorem rank_two_line [Infinite K] (h2 : (2 : K) = 0) {ρ : Matrix (Fin 4) (Fin 3) K} {q : Fin 7}
    (hker : ∀ y, ρ *ᵥ y = 0 → ∃ s : K, y = s • pt q) {ε δ : Fin 3 → K} (hε : ε ≠ 0)
    (hδ : ∀ c : K, δ ≠ c • ε)
    (hpar : ∀ y, ε ⬝ᵥ y = 0 → δ ⬝ᵥ y ≠ 0 →
      E11RangEins.Par4 (ρ *ᵥ y) (ρ *ᵥ fun l => y l ^ 2)) :
    ∃ q' : Fin 7, pt q' ⬝ᵥ pt q = 0 ∧ ∀ i j, pt q' i * ε j = pt q' j * ε i

theorem first_syzygy_line (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP) (hk : finrank F HP₁ᴱ = 11)
    (hu : Slope.Brent.uDim M = 1) :
    ∃ (h : Fin 4 → V) (ρ : Matrix (Fin 4) (Fin 3) F) (q : Fin 7),
      Submodule.span F (Set.range h) = Hᴱ ∧ E11RangEins.evH c S T h ρ = 0 ∧
      finrank F (LinearMap.range ρ.mulVecLin) = 2 ∧ ρ *ᵥ E11Quadrik.bpt F q = 0 ∧
      ∃ (U₀ f : V) (δ ε : Fin 3 → F), U₀ ∈ R328.Usp M ∧ U₀ ≠ 0 ∧
        f ∈ mulP1 (aVec M) (Jspace M) ∧ onSet (Yset M) f ≠ 0 ∧ ε ≠ 0 ∧
        (∀ c : F, δ ≠ c • ε) ∧
        (∀ t, (δ ⬝ᵥ fun l => ã l t) * U₀ t + (ε ⬝ᵥ fun l => ã l t) * f t = 0) ∧
        ∃ q' : Fin 7, E11Quadrik.bpt F q' ⬝ᵥ E11Quadrik.bpt F q = 0 ∧
          ∀ i j, E11Quadrik.bpt F q' i * ε j = E11Quadrik.bpt F q' j * ε i
```

## Dateien

- Neues Modul `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11UEins.lean` (`YangBounds.E11UEins`, importiert `YangBounds.E11Schluss`).
- Bauliste `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: zwei Kommentarzeilen und die Zeile `char2-allgemein/lean/paket-e11-rang-drei/E11UEins.lean` am Ende. Sonst unverändert.
- Nicht geändert: der Workflow, `lean/` auf `main`, `paket-lemma-f` und alle anderen Module der Bauliste.

## Lokaler Paketlauf

Wie im Workflow `erkundung-n2n.yml` (Matrixeintrag `paket-e11-rang-drei`), mit `.github/scripts/erkundung_pakete.py`:

- `stage`: 51 Module kopiert, keine Abweichung.
- `lake build` der 51 Module: erfolgreich. `YangBounds.E11UEins` baut in 21 s, ohne Warnung.
- `sorry-check`: `SORRY-COUNT|0`.
- `gen-axioms` und `axiom-report`: ohne Fehler (Exit 0).

Die Kopien unter `lean/YangBounds/` habe ich danach gelöscht. Den Lauf in Actions habe ich nicht abgewartet.

## Achsenliste

Der Achsen-Scan erfasst 73 Einträge des Moduls `YangBounds.E11UEins`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: 71 benutzen `propext`, `Classical.choice` und `Quot.sound`, einer nur `propext`, einer `propext` und `Quot.sound`. Insbesondere:

| Satz | Achsen |
|---|---|
| `YangBounds.E11UEins.eleven_rank_of_noU1` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.noProfile11AB_of_noU1` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.u_eq_one_noProfile` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.u_pos`, `u_ne_zero_frame`, `quad_data` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.syzU_u_one`, `ell_eq_one`, `first_error_exists`, `first_syzygy` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.card_Y_le`, `CY_le_u1`, `sup_ker_u1`, `local_kernels_u1` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.binary_zero`, `rel_rank_three_or_binary` | propext, Classical.choice, Quot.sound |
| `YangBounds.E11UEins.rank_three_false`, `rank_two_line`, `first_syzygy_line` | propext, Classical.choice, Quot.sound |

## Warum ich nach drei Blöcken anhalte

Bis zum Endsatz fehlen Dot §3 Abs. 2, §4 und §5. Dafür braucht es neue Bausteine, die im Paket noch nicht stehen: die Lokalisierung von ℒ_Y an P₀, die formale Normalform von 𝒬 und 𝓕 in Rel₃, die rechten Datenformen T_h mit K35a und die Projektion auf ⟨2,2,3⟩ mit der endlichen Prüfung. Ich liefere den gebauten Stand jetzt geschlossen ab und halte die Fortsetzung für einen eigenen Auftrag wert.

## Nächster Schritt (genau)

`NoE11U1` beweisen, in dieser Reihenfolge und jeweils aufbauend auf `first_syzygy_line`:

1. **Dot §3 Abs. 1, Sätze 2–3:** dim ℒ = 2 für ℒ = {f ∈ S : b₀ f_Y ∈ S_Y}. Der Kern auf Y ist U, das Bild auf Y hat Dimension 2·20 − 39 = 1 (`CY_le_u1`, `card_Y_le`). ℒ_Y ist a-invariant und sitzt deshalb an einem einzigen Y-Punkt P₀. In Lean: ein P₀ : Fin 7 mit f_Y auf Y_{P₀} getragen, für das f aus `first_syzygy`.
2. **Dot §3 Abs. 2:** Nach binärem Koordinatenwechsel mit ε = X gilt formal 𝒬 = YR + X(X+Y)e₁, daraus f = D(a)(X+Y)(a)h₁ und U₀ = X(a)(X+Y)(a)h₁. Dann X(P₀) = 0, Y(P₀) ≠ 0, und jede weitere erste Fehlersyzygie ist proportional zu (D, X). Folgen auf Y: Außerhalb P₀ ist u(h) = 0, also p(h) ∥ a. An P₀ gilt X(p(h)) = 0.
3. **Dot §4:** die rechten Datenformen j = (X+Y)T₁, k = (X+Y)T₂, i = XT₁ = YT₂. Ihre Träger auf Y sind disjunkt (Tabelle in Dot §4), sie sind unabhängig, und jede ist ein Skalar mal eine feste binäre Form (K35a, Injektivität von J auf die Rechtsformen). Hier tritt `BinaryFrameAB` (binäre rechte Zeilen, `he`) ein.
4. **Dot §5:** Restriktion auf X, Y links und j, k, i rechts, Ziel ⟨2,2,3⟩. Stellenweise (xJ, yK, (x+y)I) = (F₁, F₂, F₃) oder 0. Dann die Rangbilanz über die 216 Tripel splitbarer binärer Quadriken. Die endliche Prüfung lässt sich wie `E11EndtestDrei.check3_parts` mit `decide` über F₂ führen; vorher ist zu klären, wie der Quotient nach den drei inaktiven Rechtecken (Dimension zwölf) in Lean dargestellt wird.

# Teil 2: Was sich ergibt

1. *Vermutet:* Für u = 1 wird `sec3_core`/`sec3_aug` aus #2004 auf Dots Weg nicht gebraucht. Dots §5 ersetzt die Multiplizitätsrechnung von Astra §6 vollständig.
2. *Vermutet:* Schritt 1 des nächsten Schritts (Lokalisierung an P₀) ist kurz. Die a-Invarianz von ℒ_Y folgt aus der Invarianz von S_Y und K′_Y. Ein a-invarianter eindimensionaler Raum von Funktionen auf Y sitzt auf einer Y-Klasse, weil die Klassen nach den binären Punkten verschiedene Eigenwerte von ã tragen. Das ist dasselbe Muster wie `E11Festigkeit`.
3. *Vermutet:* Die ebene Geometrie aus `rank_three_false` und `rank_two_line` (über einem unendlichen Körper der Charakteristik zwei) trägt auch Dots Eindeutigkeitsaussage in §3 Abs. 2. Dort ist wieder eine Teilbarkeit E ∣ (R ∧ 𝒬) auf ker E außerhalb ker D auszuwerten.
