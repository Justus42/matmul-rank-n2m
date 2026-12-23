Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-rang-eins: E₁₁ im Fall (11, 21), Astra §5 Absätze 1–4 in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-rang-eins`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-rang-eins.md`.
- **Lesestand:** `2c72c07` (Merge von Pull Request #1990, „begleitchat-a-profile-bericht“). Das ist der erste Commit auf `main` (erste Elternlinie), der den Auftrag enthält. Der Auftrag selbst kam mit `4df37e5` in diesen Zweig. Beim Abschluss stand `main` auf `9bc23b4`. Die Commits seit dem Lesestand berühren keine Datei dieses Auftrags.
- **Verbrauch:** drei von zwölf Rechenblöcken, jeder unter dreißig Minuten. Der längste Einzellauf dauerte 5 min 41 s (Bau der vorhandenen Bauliste).
  1. Werkzeugkette (Lean 4.36.0 aus den GitHub-Releases, ohne elan), Mathlib-Cache, Bau der 21 Module der vorhandenen Bauliste. Dazu Lesen von Astra §§4–6, des Vorberichts `opus-lean-e11-festigkeit.md`, der Architektur von Dot und der Rahmenmodule.
  2. Abstrakter Teil des neuen Moduls: Fano-Ebene über F₂, Zählung, Fallanalyse, Normalform (`sec5`, `sec5_xy`).
  3. Anbindung an den Algorithmus (`local_kernels`, `exists_rel`, `normal_form`, `exists_normal_form`), Paketlauf wie in Actions, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean;
  - *nachgerechnet*: endliche Tatsachen über F₂ mit `decide` in Lean (kein `native_decide`), Arithmetik mit `ring`, `linear_combination`, `omega`;
  - *übernommen*: aus einem vorhandenen Modul der Bauliste, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Die Sätze stehen im Rahmen der vorhandenen Pakete: `E11Rahmen.IsFrame alg c S T ν`, `Slope.Moves alg M`, `Scaled M`, Profil `profileE11`, `dim HP₁ = 11`, `u = 2`, Grundkörper k mit `(2 : k) = 0`, F = `RatFunc k`.

1. **Teilziel (1), Astra §5 Absätze 1–4: hergeleitet, in Lean, ohne `sorry`.**
   - Abstrakt, über jedem Körper K mit 2 = 0 (`sec5`): Gegeben sind lokale Kerne K_q ⊆ K⁴ an den sieben binären Punkten mit Σ dim K_q ≤ 9 und ⨆ K_q = K⁴, eine Relation R (4×3, Rang ≥ 2) mit R(q) ∈ K_q an allen sieben Punkten und ein Träger A mit A(q) ∈ K_q genau an den sechs Punkten q ≠ p₀. Dann hat R genau einen binären Nullpunkt C, und es gilt C ≠ p₀, A(C) = 0, Bild A ⊆ Bild R. Außerdem ist A(q) ∥ R(q) an allen Punkten außer p₀ und dem dritten Punkt der Geraden C p₀, dort aber nicht.
   - Normalform, abstrakt (`sec5_xy`): Es gibt binäre Punkte q₂, q₃ ≠ C, sodass die Geraden X = C × q₂ und Y = C × q₃ verschieden sind und nicht durch p₀ gehen, und A = μ₂ R + X·w₂ = μ₃ R + Y·w₃.
   - Am Algorithmus (`local_kernels`, `exists_rel`, `normal_form`, `exists_normal_form`): Ein Träger j ≠ 0 in J, der auf Y nur in Y_p getragen ist, hat die Normalform j = X·h₁ = Y·h₂ mit h₁, h₂ ∈ H und X = C × q₂, Y = C × q₃, C ≠ p, X(p) ≠ 0, Y(p) ≠ 0. Zusammen mit `E11Festigkeit.exists_fixed_carrier` gibt es einen solchen Träger j = Σ Λ_j q_j mit Λ über k.
2. **Teilziel (2), §5.1 mit dem endlichen Test: nicht erreicht.** Nicht begonnen. Den Grund und den genauen nächsten Schritt nennt der Abschnitt „Nächster Schritt“.
3. **Teilziel (3), §6 (u ≤ 1): nicht erreicht.** Nicht begonnen.
4. **Teilziel (4), R_F₂(⟨3,2,11⟩) ≥ 55 ohne `NoProfile11`: nicht erreicht.**

Die Abkürzungen aus Dots `chatgpt-f2-architektur.md` (G3, Festigkeitslemma) habe ich nicht benutzt.

## Zuordnung zu Astra §5, Absätze 1–4

Quelle: `erkundung/a10-a12/codex-astra-e11-c12-f2.md`, §5.

| Prosaschritt | Lean | Beleg |
|---|---|---|
| Abs. 1: j auf Y nur bei P getragen, A seine Darstellung auf H | `exists_fixed_carrier` (Träger), `E11RangDrei.exists_rep` (Darstellung), in `normal_form` als A mit j = Σ_m (A ã)_m b_m | übernommen, Zusammenbau hergeleitet |
| Abs. 1: lokale Annullatoren, Σ dim D_P = 19, Schnitt null | `local_kernels`: K_q = {γ : Σ γ_m b_m = 0 auf Y_q}, Σ dim K_q ≤ 9, ⨆ K_q = ⊤ | hergeleitet aus `E11Sieben.sum_local_ge`, `E11RangDrei.sup_ker_e11`, `sum_D_le_CY`, `CY_le` (übernommen) |
| Abs. 1: Relation R | `exists_rel`: R ≠ 0 mit Σ_m (R ã)_m b_m = 0 aus dim(H ⊗ W) = 12 > 11 = dim J | hergeleitet |
| Abs. 1 (und §4): Rang R ≥ 2 | `exists_rel`: bei Rang ≤ 1 wäre R x = ℓ(x)·v, und h = Σ v_m b_m ∈ H hätte die Linearform ℓ(ã) als Annullator | hergeleitet, mit `E11Elf.no_annihilator` (übernommen) |
| Abs. 1: Zusatzbedingung A(Q)·D_Q = 0 an den sechs Punkten Q ≠ P | `normal_form`, Schritt `hAK`: A(q) ∈ K_q für q ≠ p, weil j auf Y_q verschwindet; `hAp`: A(p) ∉ K_p, sonst j = 0 nach `E11Elf.eq_zero_of_onY` | hergeleitet |
| Abs. 1: Zählung l ≤ 5 + b aus 19 ≤ 28 − l − (4 − b) | `count_le` (dim V + Σ dim N_q ≤ Σ dim K_q + dim B über den Quotienten V/B), `lb_span`, in `sec5` als `master` | hergeleitet |
| Abs. 2: Fall r = 3 ausgeschlossen | `sec5`, Schritt 1 (Bild A ⊆ Bild R über die Projektion G = A mod Bild R, `card_zero_le_three`) und Schritt 2 ohne binären Nullpunkt (injektives R: linke Inverse E, Eigenpunktbedingung, `E11RangDrei.scalar_of_quad`) | hergeleitet, `scalar_of_quad` übernommen |
| Abs. 3: r = 2, b = 2, binärer Nullpunkt C, A(C) = 0, genau ein schlechter Punkt, P unter seinen Urbildern | `sec5`, Schritt 2 mit Nullpunkt: höchstens ein schlechter Punkt nach der Zählung, mindestens einer nach `par4_all` und `eq_smul_of_par`, C ≠ p₀, A(C) = 0, schlechter Punkt = dritter Punkt von C p₀ | hergeleitet |
| Abs. 3: „Ohne binären Nullpunkt … Proportionalität“ | `quad_zero_of_six`, `par4_all`, `eq_smul_of_par` | hergeleitet |
| Abs. 4: Normalform j = X h₁ = Y h₂, X, Y binär durch C, X(P), Y(P) ≠ 0 | `rank_one_form`, `sec5_xy`, `normal_form`, `exists_normal_form` | hergeleitet |
| Fano-Tatsachen (dritter Punkt, Abschluss, Wahl von q₂, q₃) | `third_bin`, `third_ne_left`, `third_ne_right`, `third_third`, `closed_card_bool`, `exists_q23`, `crs3_bin_ne`; Übertragung nach K über `phi : ZMod 2 →+* K` | nachgerechnet (`decide`), Übertragung hergeleitet |

## Abweichungen von der Prosa

- **Eingang.** Der „Nächste Schritt“ des Vorberichts schlug den Eingang über `Dtr_eq_carrier` und `carrier_unique` vor (N = R + A·(ζ_P j)). Ich arbeite stattdessen direkt in Koordinaten einer Basis b von H. R ist eine Relation zwischen den Produkten ã_i b_m, A die Darstellung des Trägers aus `exists_rep`. Die lokalen Kerne K_q sind Kerne der Auswertung auf Y_q. Damit entfällt der Umweg über die symmetrische Matrix N. Den Weg über N habe ich nicht versucht.
- **Zählung.** Astra zählt 19 ≤ 28 − l − (4 − b). In Lean steht die gleichwertige Ungleichung 4 + l ≤ 9 + b. Sie folgt über den Quotienten V/B mit B = Bild R + Bild A: Die Bilder der K_q in V/B spannen V/B, und N_q ⊆ K_q ∩ B (`count_le`). l ist dabei die Summe der Dimensionen von N_q = span{R(q), A(q)} (bei q = p₀ nur R(q)). Nach unten abgeschätzt wird sie durch `lb_span`, wahlweise gegen die Familien P_q = Bild R oder P_q = K·R(q).
- **r = 3.** Astra zählt Eigenpunkte eines nichtskalaren Endomorphismus (höchstens vier). In Lean: Hat R keinen binären Nullpunkt und ist injektiv, dann gibt es nach der Zählung höchstens einen schlechten Punkt (q ≠ p₀ mit A(q) nicht parallel zu R(q)). Mit E = R⁻¹A (linke Inverse) ist jeder andere Punkt ein Eigenpunkt von E. Die höchstens zwei Punkte p₀ und der schlechte Punkt lassen ein binäres Viereck frei (`E11RangDrei.exists_two_cover`, `exists_quad`). Dort greift `E11RangDrei.scalar_of_quad`: E ist skalar, also A = c·R und A(p₀) ∈ K_{p₀}, ein Widerspruch. Ist R nicht injektiv, so ist Rang R = 2 und die Zählung lässt keinen schlechten Punkt zu; dann folgt A = c·R aus `par4_all` und `eq_smul_of_par`, wieder ein Widerspruch.
- **Bild A ⊆ Bild R.** Astra unterscheidet die Projektionsränge eins und zwei (l ≥ 6 + 3 bzw. 6 + 5). In Lean genügt eine Zählung für G = A mod Bild R ≠ 0 gegen die Familie P_q = Bild R: G verschwindet an höchstens drei binären Punkten (`card_zero_le_three`, eine Gerade), bei zwei Nullpunkten ist Rang G ≤ 1 (`finrank_range_le_one`). Mit b ≤ Rang R + Rang G und höchstens einem binären Nullpunkt von R übersteigt l dann 5 + b.
- **A(C) = 0** folgt in Lean aus der Zählung gegen die Familie P_q = K·R(q): Es gibt genau einen schlechten Punkt q₁, und q₁ ≠ C, weil R(C) = 0 zu A(C) parallel ist. Wegen C ≠ p₀ und C ∉ {q₁} liegt A(C) in K·R(C) = 0. Astras Satz „Bei C = P gilt dasselbe“ steht als C ≠ p₀ im Ergebnis; auch C ≠ p₀ folgt aus der Zählung.
- **Normalform.** Lean gibt A = μ R + X·w statt R = (X, Y, 0, 0) und liefert damit j = X·h₁ = Y·h₂ direkt. Die Skalierung X(P) = Y(P) = 1 steht als X(p) ≠ 0, Y(p) ≠ 0. Die Koordinatenwahl C = (0,0,1), P = (1,1,0) aus §5.1 ist nicht vollzogen.

## Paket und Bau

- **Modul.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11RangEins.lean`, neu, Modul `YangBounds.E11RangEins`. Es importiert `YangBounds.E11Festigkeit`, hat englische Kommentare und die Kopfzeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- **Bauliste.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: zwei Kommentarzeilen (Auftrag und Bericht des neuen Moduls) und eine neue letzte Zeile mit dem Pfad des Moduls.
- **Workflow.** Unverändert. Der vorhandene Matrixeintrag `paket-e11-rang-drei` erfasst Paketordner und Bauliste über seine Pfadfilter.
- Sonst ist nichts geändert: nichts unter `lean/`, kein Workflow, kein vorhandenes Modul. Kein vorhandener Satz ist abgeschwächt.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `python3 ../.github/scripts/erkundung_pakete.py stage …/paket-e11-rang-drei-module.txt .. modules.txt`: 22 Dateien, alle `IDENTICAL, kept` oder `COPIED`.
2. `lake build $(cat modules.txt)`: Rückgabe 0, „Build completed successfully (18445 jobs).“ Das neue Modul baut ohne Warnung. Die Warnungen im Protokoll stammen aus vorhandenen Dateien unter `lean/YangBounds/`.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=1213|nonstandard=0`.

Vor dem neuen Modul baute die vorhandene Bauliste mit 21 Modulen ebenfalls (18443 Jobs). Die kopierten Dateien unter `lean/YangBounds/` und `PaketAxioms.lean` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit. Ein Lauf in Actions steht aus.

## Achsenliste

Der Achsen-Scan erfasst 88 Einträge des Moduls `YangBounds.E11RangEins`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Die `decide`-Sätze `third_ne_left`, `third_ne_right`, `third_third` benutzen nur `propext`. Insgesamt hat die Bauliste 1213 Sätze und 0 nichtstandardmäßige. Es gibt kein `sorryAx`, kein `Lean.ofReduceBool` und keine eigenen Axiome.

## Sätze im Wortlaut

Notation im Abschnitt `Frame` wie in `E11Festigkeit`: `F = RatFunc k`, `V = Fin 54 → F`, `ι = algebraMap k F`, `ã = E11Rahmen.aT c S T`, `Hᴱ = Hsp (aVec M) (Jspace M)`, `HP₁ᴱ = mulP1 (aVec M) Hᴱ`, `pt = E11Quadrik.bpt F`. In den abstrakten Abschnitten ist `pt = E11Quadrik.bpt K`.

### Hauptsätze

```lean
theorem sec5 (h2 : (2 : K) = 0) (Ks : Fin 7 → Submodule K (Fin 4 → K))
    (hsum : ∑ q, finrank K (Ks q) ≤ 9) (htop : ⨆ q, Ks q = ⊤)
    (R A : Matrix (Fin 4) (Fin 3) K) (hR2 : 2 ≤ finrank K (LinearMap.range R.mulVecLin))
    (hRK : ∀ q, R *ᵥ pt q ∈ Ks q) (p₀ : Fin 7) (hAK : ∀ q, q ≠ p₀ → A *ᵥ pt q ∈ Ks q)
    (hAp : A *ᵥ pt p₀ ∉ Ks p₀) :
    ∃ C : Fin 7, C ≠ p₀ ∧ R *ᵥ pt C = 0 ∧ A *ᵥ pt C = 0 ∧ (∀ q, q ≠ C → R *ᵥ pt q ≠ 0) ∧
      LinearMap.range A.mulVecLin ≤ LinearMap.range R.mulVecLin ∧
      (∀ q, q ≠ p₀ → q ≠ third C p₀ → Par4 (R *ᵥ pt q) (A *ᵥ pt q)) ∧
      ¬ Par4 (R *ᵥ pt (third C p₀)) (A *ᵥ pt (third C p₀))
```
Hergeleitet. Astra §5 Abs. 1–3.

```lean
theorem sec5_xy (h2 : (2 : K) = 0) (Ks : Fin 7 → Submodule K (Fin 4 → K))
    (hsum : ∑ q, finrank K (Ks q) ≤ 9) (htop : ⨆ q, Ks q = ⊤)
    (R A : Matrix (Fin 4) (Fin 3) K) (hR2 : 2 ≤ finrank K (LinearMap.range R.mulVecLin))
    (hRK : ∀ q, R *ᵥ pt q ∈ Ks q) (p₀ : Fin 7) (hAK : ∀ q, q ≠ p₀ → A *ᵥ pt q ∈ Ks q)
    (hAp : A *ᵥ pt p₀ ∉ Ks p₀) :
    ∃ C q₂ q₃ : Fin 7, C ≠ p₀ ∧ q₂ ≠ C ∧ q₃ ≠ C ∧ R *ᵥ pt C = 0 ∧ A *ᵥ pt C = 0 ∧
      crs3 (crs3 (pt C) (pt q₂)) (crs3 (pt C) (pt q₃)) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (pt p₀) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (pt p₀) ≠ 0 ∧
      ∃ μ₂ μ₃ : K, ∃ w₂ w₃ : Fin 4 → K,
        (∀ x, A *ᵥ x = μ₂ • (R *ᵥ x) + E11Quadrik.Lf (crs3 (pt C) (pt q₂)) x • w₂) ∧
        (∀ x, A *ᵥ x = μ₃ • (R *ᵥ x) + E11Quadrik.Lf (crs3 (pt C) (pt q₃)) x • w₃)
```
Hergeleitet. Astra §5 Abs. 4, abstrakt.

```lean
theorem local_kernels (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ Ks : Fin 7 → Submodule F (Fin 4 → F),
      (∀ p γ, γ ∈ Ks p ↔ ∀ t ∈ E11Festigkeit.Ys M S p, ∑ n, γ n * b n t = 0) ∧
      ∑ p, finrank F (Ks p) ≤ 9 ∧ ⨆ p, Ks p = ⊤
```
Hergeleitet aus übernommenen Sätzen (`E11Sieben.sum_local_ge`, `E11RangDrei.sup_ker_e11`, `E11RangDrei.sum_D_le_CY`, `E11RangDrei.CY_le`, `E11Quadrik.pts_subset_fano`). Hat eine Punktklasse Y_p keine Stelle, so ist K_p = ⊤, und ⨆ = ⊤ gilt sofort.

```lean
theorem exists_rel (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ R : Matrix (Fin 4) (Fin 3) F, evH c S T b R = 0 ∧
      2 ≤ finrank F (LinearMap.range R.mulVecLin)
```
Hergeleitet. Dabei ist `evH c S T b G = Σ_m Σ_i G m i • (ã i * b m)`.

```lean
theorem normal_form (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : E11Festigkeit.CarriedAt M S p f) :
    ∃ C q₂ q₃ : Fin 7, C ≠ p ∧ q₂ ≠ C ∧ q₃ ≠ C ∧
      crs3 (crs3 (pt C) (pt q₂)) (crs3 (pt C) (pt q₃)) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (pt p) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (pt p) ≠ 0 ∧
      ∃ h₁ ∈ Hᴱ, ∃ h₂ ∈ Hᴱ, ∀ t,
        f t = E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (fun i => ã i t) * h₁ t ∧
        f t = E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (fun i => ã i t) * h₂ t
```
Hergeleitet. Astra §5 Abs. 1–4 am Algorithmus.

```lean
theorem exists_normal_form (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ p : Fin 7, ∃ Λ : Fin 11 → k, (∑ j, ι (Λ j) • qVec M j) ≠ 0 ∧
      E11Festigkeit.CarriedAt M S p (∑ j, ι (Λ j) • qVec M j) ∧
      ∃ C q₂ q₃ : Fin 7, C ≠ p ∧ q₂ ≠ C ∧ q₃ ≠ C ∧
        crs3 (crs3 (pt C) (pt q₂)) (crs3 (pt C) (pt q₃)) ≠ 0 ∧
        E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (pt p) ≠ 0 ∧
        E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (pt p) ≠ 0 ∧
        ∃ h₁ ∈ Hᴱ, ∃ h₂ ∈ Hᴱ, ∀ t,
          (∑ j, ι (Λ j) • qVec M j) t =
              E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (fun i => ã i t) * h₁ t ∧
          (∑ j, ι (Λ j) • qVec M j) t =
              E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (fun i => ã i t) * h₂ t
```
Hergeleitet aus `normal_form` und `E11Festigkeit.exists_fixed_carrier` (übernommen).

### Hilfssätze

Fano-Ebene (Abschnitt `Fano`):

- `third : Fin 7 → Fin 7 → Fin 7`: Tafel des dritten Punkts einer binären Geraden.
- `third_bin`, `third_ne_left`, `third_ne_right`, `third_third`: `bpt (third a b) = bpt a + bpt b` für a ≠ b und die Grundregeln. Nachgerechnet (`decide`).
- `closed_card_bool`: Eine unter `third` abgeschlossene Menge binärer Punkte mit mindestens vier Elementen ist alles. Nachgerechnet (`decide` über `Fin 7 → Bool`).
- `exists_q23`, `crs3_bin_ne`: Wahl von q₂, q₃ außerhalb der Geraden C p mit unabhängigen Geraden C × q₂, C × q₃. Verschiedene binäre Punkte sind unabhängig. Nachgerechnet (`decide`).
- `phi`, `bpt_map`, `crs3_map'`, `map_ne_zero'`, `third_pt`, `crs3_pt_ne`, `exists_q23_K`, `pt_indep`, `lin_eq_zero`: Übertragung nach K mit 2 = 0 über den Ringhomomorphismus `ZMod 2 →+* K`. Eine lineare Abbildung, die an drei Basispunkten verschwindet, ist null. Hergeleitet.

Lineare Algebra (Abschnitt `Lin`):

- `Par4 v w := ∀ i l, v i * w l = v l * w i` mit `par4_zero_left`, `par4_of_mem`, `par4_symm`, `exists_smul_of_par4`, `mem_of_par4`. Hergeleitet.
- `one_le_span_left`, `one_le_span_right`, `two_le_span`, `lb_span`: untere Schranken für dim span{v, w}. Hergeleitet.
- `count_le`: `finrank K V + ∑ q, finrank K (N q) ≤ ∑ q, finrank K (Ks q) + finrank K B` für N q ≤ Ks q ⊓ B und ⨆ Ks q = ⊤. Hergeleitet.
- `quad_zero_of_six`: Eine quadratische Form, die an sechs binären Punkten verschwindet, verschwindet in Charakteristik zwei identisch (die Kreuzterme fallen in Paaren). Hergeleitet.
- `minor_eq`, `par4_all`: Die 2×2-Minoren von (R x, A x) sind quadratische Formen. Parallelität an sechs Punkten gibt Parallelität überall. Hergeleitet.
- `finrank_le_one_of_par`, `pair_const`, `const_eq`, `eq_smul_of_par`: Ist A x ∥ R x für alle x und Rang R ≥ 2, so ist A = c·R. Hergeleitet.

Zählung und Fallanalyse (Abschnitt `Main`):

- `zero_closed`, `card_zero_le_three`: Die binären Nullstellen einer linearen Abbildung G ≠ 0 sind unter `third` abgeschlossen, also höchstens drei (mit `closed_card_bool`). Hergeleitet.
- `finrank_span_pt`, `finrank_range_le_one`, `finrank_range_le_two`, `pt_ne_zero`. Hergeleitet.

Normalform (Abschnitt `XY`):

- `rank_one_form`: Verschwindet G an pt C und pt q (C ≠ q), so ist G x = (C × q)(x)·w. Hergeleitet.

Algorithmus (Abschnitt `Frame`):

- `evH`, `evH_apply`, `evH_on_Ys`: Auswertung einer Matrix linearer Formen auf der Basis von H. Auf Y_q ist ã = (Sᵀu_q)₀⁻¹·u_q (aus `E11Quadrik.aT_on_Yc`, übernommen). Hergeleitet.

## Nächster Schritt (genau benannt)

1. **Astra §5.1, Absatz 2, in Lean.** Eingang: `exists_normal_form` und, für den ersten Absatz, `E11Festigkeit.carrier_unique` und `carrier_span_U`. Zu zeigen ist, dass T₁ + P j auf Y nur auf X = 0 getragen ist und dass der Teilraum solcher Abbildungen in D höchstens eindimensional und fest ist. Daraus folgen T₁ = P j + f B₁ und T₂ = P j + g B₂ mit festen binären B₁, B₂ und Skalaren f, g ≠ 0. Vorher sind die Koordinaten C = (0,0,1), P = (1,1,0) zu wählen (eine Kollineation von F₂³, über `decide` zu finden) und die fünf Formen (j, zwei Einträge von B₁, zwei von B₂) als unabhängig nachzuweisen. Benötigt werden außerdem die Stellen von X = 0 und Y = 0 außerhalb C, an denen „die H-Werte verfügbar“ sind. Diesen Satz der Prosa („die beiden freien Verluste sind schon auf der freien Ebene ausgeschöpft“) muss man aus der Zählung in `sec5` zurückgewinnen: Dort ist l = 7, und es bleiben genau zwei Dimensionen für die freie Ebene.
2. **Astra §5.1, Absätze 3–5:** die fünf rechten Pfadkoordinaten (J', (x+y)J'/(xf), …) als binäre Linearformen. Dann der endliche Test. Für Lean braucht er eine Kodierung der 117 Paare (33 nach dem ersten Normalentest) und der 48 Pfadebenen als endliche Daten über F₂, eine `decide`-Prüfung, dass in keiner Ebene die 15 Ausgaben im Produktraum liegen, und einen Satz, der jeden wirklichen Algorithmus auf eine dieser Ebenen abbildet. Das ist weiterhin die größte offene Lücke. Ob Dots G3 diesen Test ersetzen kann, habe ich nicht untersucht.
3. **Astra §6** (u ≤ 1): die Flach-Listen (651 und 1834) ebenso als endlichen Test kodieren.
4. Erst dann `NoProfile11 (ZMod 2) profileE11` und mit `M11Rest.eleven_rank_of_noE11` R_F₂(⟨3,2,11⟩) ≥ 55.

## Technisches

- Lean 4.36.0 direkt aus dem Release-Archiv auf GitHub, entpackt mit dem Python-Paket `zstandard`. `elan-init` schlug beim Herunterladen fehl, elan ist nicht nötig.
- `decide` über Abschlusseigenschaften von `Finset (Fin 7)` läuft in die Rekursionsgrenze. Über `Fin 7 → Bool` mit `set_option maxRecDepth 100000 in` (vor dem Doc-Kommentar) geht es.
- `fin_cases` greift nicht auf Werte in `ZMod 2`. Hilfe: `(by decide : ∀ x : ZMod 2, x = 0 ∨ x = 1)`.
- `set` mit `Module.finBasisOfFinrankEq` führt zu einer Zeitüberschreitung in `whnf`. `have b' : Module.Basis … := …` und `obtain ⟨b, hb⟩ : ∃ b, b = Hᴱ.subtype ∘ b'` gehen.
- `(2 : RatFunc k) = ι 2` schließt `simp` nicht (es bleibt `RatFunc.C 2`). `(map_ofNat ι 2).symm` geht.
- `push_neg` ist veraltet, `push Not at` geht. `if_pos` und `if_neg` geben Veraltungswarnungen, `simp only [hq, ite_true]` geht.
- `set N := fun q => …` passt nicht zu `N q` in Zielen. `obtain ⟨N, hNdef⟩ : ∃ N, N = fun q => …` mit `rw [hNdef]` und `beta_reduce` hilft.
- Kopien unter `lean/YangBounds/` und `PaketAxioms.lean` vor dem Commit löschen.

## Dateien

- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11RangEins.lean` (neu).
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (ergänzt).
- `erkundung/char2-allgemein/opus-lean-e11-rang-eins.md` (dieser Bericht).
- `versuche/V-E11G-LEAN-e11-rang-eins.md` (neu).
