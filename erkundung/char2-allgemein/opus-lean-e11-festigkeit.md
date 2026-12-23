Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-festigkeit: E₁₁ im Fall (11, 21), Festigkeit von N und Eingang in den Rang-eins-Fall in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-festigkeit`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-festigkeit.md`.
- **Lesestand:** `b3e8568` („Nahthebung ablegen und Lean-Aufträge für den binären Eintrag“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Beim Start stand `main` auf `241f9fc` (Merge von Pull Request #1979).
- **Verbrauch:** zwei von zwölf Rechenblöcken, jeder unter dreißig Minuten.
  1. Werkzeugkette (Lean 4.36.0 aus den GitHub-Releases, `elan toolchain link`), Mathlib-Cache, Bau der zwanzig Module der vorhandenen Bauliste, Lesen von Astra §§4–6, der Vorberichte und der Rahmenpakete.
  2. Das neue Modul `E11Festigkeit` (feste rechte Räume, Abstieg eines linearen Systems von F nach k, feste symmetrische Matrix, Rangschluss, Eingang in §5), Paketlauf wie in Actions, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean oder von Hand;
  - *nachgerechnet*: Arithmetik in Lean mit `simp`, `ring`, `abel`, `linear_combination`;
  - *übernommen*: aus der genannten Quelle oder einem vorhandenen Modul, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Die Sätze stehen im Rahmen der vorhandenen Pakete: `E11Rahmen.IsFrame alg c S T ν`, `Slope.Moves alg M`, `Scaled M`, Profil `profileE11`, `dim HP₁ = 11`, `u = 2`, Grundkörper k mit `(2 : k) = 0`, F = `RatFunc k`. Alles ist hergeleitet und ungeprüft.

1. **Ziel (1), Festigkeit: hergeleitet, ohne Astras Zerlegung in drei Gruppen.** Es gibt eine symmetrische Matrix N ≠ 0 mit Spalten in D, deren Einträge feste Kombinationen Σ_j Λ_{abj} q_j mit Λ über k sind (`exists_const_sym`). Das ist `IsConstMat` mit μ = 1 (`isConstMat_of`). Der Weg:
   - *Feste rechte Räume* (`pi_zero_of_zero`): Verschwindet f = Σ v_j q_j auf einer Punktklasse Y_P, dann auch π f = Σ v_j p_j. Grund: π f − b₀ f und b₀ π f liegen nach Brent in S. Die Einschränkung von π f − b₀ f auf Y_P liegt deshalb in M_Y = {g ∈ S_Y : b₀ g ∈ C_Y}, und M_Y = 0 wegen ℓ = 0. Dafür braucht man, dass S_Y unter Einschränkung auf Y_P stabil ist (`onSet_Ys_mem`). Das folgt aus C_Y ⊆ S_Y (`Kpp_Y_le`), also Stabilität unter den Koordinaten von ã (`KpY_lf`), und der kubischen Trennung der sieben Klassen.
   - *Aufspaltung:* Damit zerfallen die Bedingungen „Spalten von N in D, N symmetrisch“ in Bedingungen an Q-Zeilen und an P-Zeilen, jeweils mit Koeffizienten in k (`sys`, `sys_map`).
   - *Abstieg* (`exists_ne_zero_of_map`): Ein lineares System mit Koeffizienten in k, das über F eine Lösung ≠ 0 hat, hat eine über k. Die F-Lösung ist die symmetrische Matrix N₀ ≠ 0 mit Spalten in D aus `E11Elf.exists_sym` (übernommen).
2. **Folgen für Rang und Ziel (2), Eingang in Astra §5: hergeleitet.**
   - Für dieses feste N ist Rang drei unmöglich (`exists_const_sym_rank_ne_three`, über `E11BinaerPunkt.rank_three_false_of_const`). Rang zwei ist unmöglich (`E11Elf.rank_ne_two`), Rang null wegen N ≠ 0. Also Rang eins (`exists_const_rank_one`), und Astras Sonderfall aus §5 tritt ein (`exists_point_carrier`, über `E11Elf.rank_one`).
   - Fester Träger: Es gibt einen Punkt P und eine feste Form j = Σ Λ_j q_j ≠ 0 (Λ über k), die auf Y nur in Y_P getragen ist (`exists_fixed_carrier`).
   - Für jeden solchen Träger f gilt D = aH ⊕ F·(ζ_P f) (`Dtr_eq_carrier`), die Komponenten von a × ζ_P f spannen U (`carrier_span_U`), und zwei Träger am selben Punkt sind proportional (`carrier_unique`). Das ist der erste Absatz von Astra §5.1.
3. **Was fehlt.**
   - Ziel (2) im Ganzen: Astra §5 ab der Zählung l ≤ 5 + b, die Fallanalyse r = 3 und r = 2 und vor allem der Rechnertest von §5.1 (117 Paare, 48 Pfadebenen) sind nicht formalisiert.
   - Ziel (3): §6 (u ≤ 1) ruht auf Rechnerlisten (651 und 1834 Flachs). Nicht begonnen.
   - Ziel (4): R_F₂(⟨3,2,11⟩) ≥ 55 ohne `NoProfile11` ist nicht erreicht.

## Paket und Bau

- **Modul.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11Festigkeit.lean` (neu, 920 Zeilen, Modul `YangBounds.E11Festigkeit`, importiert `YangBounds.E11BinaerPunkt`, englische Kommentare, Kopfzeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
- **Bauliste.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: zwei Kommentarzeilen (Auftrag und Bericht des neuen Moduls) und eine neue letzte Zeile mit dem Pfad des Moduls.
- **Workflow.** Unverändert. Der vorhandene Matrixeintrag `paket-e11-rang-drei` erfasst Paketordner und Bauliste über seine Pfadfilter.
- Sonst ist nichts geändert: nichts unter `lean/`, kein Workflow, kein vorhandenes Modul. Kein vorhandener Satz ist abgeschwächt.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `python3 ../.github/scripts/erkundung_pakete.py stage …/paket-e11-rang-drei-module.txt .. modules.txt`: 21 Dateien, alle `IDENTICAL, kept` oder `COPIED`.
2. `lake build $(cat modules.txt)`: Rückgabe 0, „Build completed successfully (18443 jobs).“ Das neue Modul baut ohne Warnung.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=1125|nonstandard=0`.

Vor dem neuen Modul baute die vorhandene Bauliste mit zwanzig Modulen ebenfalls (18441 Jobs). Die kopierten Dateien unter `lean/YangBounds/` und `PaketAxioms.lean` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit.

## Achsenliste

Der Achsen-Scan erfasst 49 Einträge des Moduls `YangBounds.E11Festigkeit`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Insgesamt hat die Bauliste 1125 Sätze und 0 nichtstandardmäßige. Es gibt kein `sorryAx` und keine eigenen Axiome.

Benannte Sätze und Definitionen des Moduls:

`toMatrix'_of_compat exists_ne_zero_of_map Unk Eqn crs3_add_right crs3_smul_right crs3_sum crs3_sub_smul sysF sys sys_apply sys_map vanF van van_apply van_map Ys Ys_sub Ys_disj Ys_cover a_on_Ys Kpp_Y_le KpY_lf onSet_Ys_mem b0_pi_mem pi_zero_of_zero Rk q_eq_Rk p_eq_Rk crs3_on_Ys exists_const_sym isConstMat_of exists_const_sym_rank_ne_three exists_const_rank_one exists_point_carrier exists_fixed_carrier zeta CarriedAt CarriedAt.sub sTu_ne_of_carried carrier_mem_Dtr carrier_not_mem_Dker Dtr_eq_carrier carrier_span_U carrier_unique`

## Sätze im Wortlaut

Notation im Modul: `F` = `RatFunc k`, `V` = `Fin 54 → RatFunc k`, `ι` = `algebraMap k (RatFunc k)`, `HP₁ᴱ` = `mulP1 (aVec M) (Hsp (aVec M) (Jspace M))`. Die Punktklassen sind

```lean
abbrev Ys (p : Fin 7) : Finset (Fin 54) :=
  E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano p))
```

Die Vorspanne `(h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M) (hP : (Slope.v M, …, Slope.s M) = Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)` kürze ich unten mit „…“ ab, wo sie wörtlich wie im Modul steht. Welche Annahmen ein Satz trägt, steht in der ersten Zeile.

### Abstieg eines linearen Systems (hergeleitet)

```lean
theorem exists_ne_zero_of_map (ι : k →+* L) {n e : Type*} [Fintype n] [DecidableEq n]
    [Fintype e] [DecidableEq e] (Φk : (n → k) →ₗ[k] (e → k)) (ΦL : (n → L) →ₗ[L] (e → L))
    (hc : ∀ x : n → k, ΦL (fun i => ι (x i)) = fun j => ι (Φk x j))
    {w : n → L} (hw : w ≠ 0) (hΦ : ΦL w = 0) :
    ∃ x : n → k, x ≠ 0 ∧ Φk x = 0
```

Beweis: Wäre Φk injektiv, gäbe es eine linke Inverse G mit G ∘ Φk = id. Ihre Matrix, nach L abgebildet, ist eine linke Inverse von ΦL (`toMatrix'_of_compat`, `Matrix.map_mul`), im Widerspruch zu w.

### Feste rechte Räume (hergeleitet)

```lean
theorem Kpp_Y_le (hs : Scaled M) (hP : … = Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    (Kpp M).map (onSet (Yset M)) ≤ (Kprime M).map (onSet (Yset M))

theorem onSet_Ys_mem (h2 hF hm hs hP hu)
    {w : V} (hw : w ∈ (Kprime M).map (onSet (Yset M))) (i : Fin 7) :
    onSet (Ys M S i) w ∈ (Kprime M).map (onSet (Yset M))

theorem b0_pi_mem (v : Fin 11 → F) : bVec M 0 * (∑ j, v j • pVec M j) ∈ Kprime M

theorem pi_zero_of_zero (h2 hF hm hs hP hu)
    (v : Fin 11 → F) (p : Fin 7) (hf : ∀ t ∈ Ys M S p, (∑ j, v j • qVec M j) t = 0) :
    ∀ t ∈ Ys M S p, (∑ j, v j • pVec M j) t = 0
```

### Feste symmetrische Matrix (hergeleitet)

```lean
theorem exists_const_sym (h2 hF hm hs hP hk hu) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ E11Elf.Dtr M) ∧ (∀ k l, N l k = N k l) ∧
      ∃ Λ : Fin 3 → Fin 3 → Fin 11 → k, ∀ a b, N a b = ∑ j, ι (Λ a b j) • qVec M j

theorem isConstMat_of (N : Fin 3 → Fin 3 → V) (Λ : Fin 3 → Fin 3 → Fin 11 → k)
    (h : ∀ a b, N a b = ∑ j, ι (Λ a b j) • qVec M j) : E11BinaerPunkt.IsConstMat M N
```

### Rang (hergeleitet aus den vorhandenen Rangsätzen)

```lean
theorem exists_const_sym_rank_ne_three (h2 hF hm hs hP hk hu) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ E11Elf.Dtr M) ∧ (∀ k l, N l k = N k l) ∧
      E11BinaerPunkt.IsConstMat M N ∧
      finrank F (LinearMap.range (Fintype.linearCombination F N)) ≠ 3

theorem exists_const_rank_one (h2 hF hm hs hP hk hu) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ E11Elf.Dtr M) ∧ (∀ k l, N l k = N k l) ∧
      E11BinaerPunkt.IsConstMat M N ∧
      finrank F (LinearMap.range (Fintype.linearCombination F N)) = 1
```

### Eingang in Astra §5 (hergeleitet)

```lean
theorem exists_point_carrier (h2 hF hm hs hP hk hu) :
    ∃ c : Fin 3 → F, c ≠ 0 ∧ ∃ f ∈ Jspace M, f ≠ 0 ∧
      ∀ t ∈ Yset M, f t ≠ 0 → ∀ k, c k = c 0 * aVec M k t

theorem exists_fixed_carrier (h2 hF hm hs hP hk hu) :
    ∃ p : Fin 7, ∃ Λ : Fin 11 → k, (∑ j, ι (Λ j) • qVec M j) ≠ 0 ∧
      ∀ t ∈ Yset M, t ∉ Ys M S p → (∑ j, ι (Λ j) • qVec M j) t = 0

def zeta (p : Fin 7) : Fin 3 → F := fun l => ι (E11Quadrik.sTuL S p l)

def CarriedAt (M : BilinearAlgorithm (RatFunc k) 3 2 11 54) (S : Matrix (Fin 3) (Fin 3) k)
    (p : Fin 7) (f : V) : Prop :=
  ∀ t ∈ Yset M, t ∉ Ys M S p → f t = 0

theorem carrier_mem_Dtr (hm hs hP) {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M)
    (hcar : CarriedAt M S p f) : (fun i => zeta S p i • f) ∈ E11Elf.Dtr M

theorem carrier_not_mem_Dker (hm hs hP hk) {p : Fin 7} {f : V}
    (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f) :
    (fun i => zeta S p i • f) ∉ E11Elf.Dker M

theorem Dtr_eq_carrier (hm hs hP hk hu)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f) :
    E11Elf.Dtr M = E11Elf.Dker M ⊔ F ∙ (fun i => zeta S p i • f)

theorem carrier_span_U (hm hs hP hk hu)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f) :
    Submodule.span F (Set.range (MovingFrame.cross F (aVec M) (fun i => zeta S p i • f))) =
      R328.Usp M

theorem carrier_unique (hm hs hP hk hu)
    {p : Fin 7} {f g : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f)
    (hgJ : g ∈ Jspace M) (hgcar : CarriedAt M S p g) : ∃ cst : F, g = cst • f
```

## Zuordnung zu den Prosaschritten

Quelle: `erkundung/a10-a12/codex-astra-e11-c12-f2.md`.

| Astra | Lean | Belegart |
|---|---|---|
| §4 Abs. 2, Schritt 2(b): „Räume der rechten Y-Zeilen je Punkt nach Skalierung über F₂ definiert und unabhängig vom bewegten Parameter“ | `Kpp_Y_le`, `KpY_lf`, `onSet_Ys_mem`, `b0_pi_mem`, `pi_zero_of_zero` | hergeleitet, anderer Weg (siehe unten) |
| §4 Abs. 3 und 6: „feste symmetrische Matrix M von linearen Formen auf W mit Spalten in D“ | `sys`, `sys_map`, `exists_ne_zero_of_map`, `exists_const_sym`, `isConstMat_of` | hergeleitet |
| §4 Abs. 7–9: Rang drei unmöglich | `exists_const_sym_rank_ne_three` über `E11BinaerPunkt.rank_three_false_of_const` | hergeleitet; Rang-drei-Satz übernommen aus `E11BinaerPunkt` |
| §4, Rang zwei unmöglich | `exists_const_rank_one` über `E11Elf.rank_ne_two` | übernommen aus `E11Elf` |
| §5 Eingang: Rang eins, Form j auf Y nur bei P getragen | `exists_point_carrier` (über `E11Elf.rank_one`), `exists_fixed_carrier` | hergeleitet; `rank_one` übernommen |
| §5.1 Abs. 1: Formen mit Y-Träger nur P, Multiplikate spannen U, Proportionalität | `carrier_mem_Dtr`, `carrier_not_mem_Dker`, `Dtr_eq_carrier`, `carrier_span_U`, `carrier_unique` | hergeleitet |
| §5 Abs. 1–4 (Zählung l ≤ 5 + b, r = 3, r = 2, Normalform) | – | nicht formalisiert |
| §5.1 Abs. 2–5 (T₁, T₂, Pfadkoordinaten, Rechnertest) | – | nicht formalisiert |
| §6 | – | nicht begonnen |

## Abweichungen und Grenzen

- **Keine Zerlegung in drei Gruppen.** Astra leitet die festen rechten Räume über die Zerlegung von V_Y nach den drei Gruppen gleicher linker Kernrichtung ab. Ich brauche sie nicht. Es genügt M_Y = 0 (aus ℓ = 0, `E11KZehn.ell_eq_zero`) zusammen mit Brent und der Stabilität von S_Y unter Einschränkung auf Y_P.
- **Festigkeit nur für eine gewählte Matrix.** `exists_const_sym` liefert *ein* festes N. Dass jede symmetrische Matrix mit Spalten in D ein Vielfaches davon ist, habe ich nicht bewiesen. Für die Kette Rang drei → Rang eins → Träger braucht man es nicht. Ein Weg dahin: Der k-Lösungsraum des Systems hat Dimension eins, und das erweiterte System überträgt das nach F. Damit fiele `IsConstMat` auch aus `rank_three_false_of_const` als Annahme heraus.
- **Fester Träger.** `exists_fixed_carrier` gibt einen Träger mit Koeffizienten über k. Für k = F₂ ist das Astras „wähle j binär“.
- **Astra §5 ab Absatz 1 und §5.1 ab Absatz 2.** Das sind punktweise Rangzählungen über den sieben Punkten und ein Rechnertest über F₂ (117 Paare, 48 Pfadebenen). Beides ist nicht in diesem Auftrag formalisiert. Den Test in Lean nachzubauen (`decide` über endliche Listen) braucht eine eigene Kodierung der Pfadebenen und ihres Produktraums.
- **§6.** Ruht auf den Flach-Listen von `geometry` (651 und 1834). Nicht begonnen.
- **Ziel (4)** ist deshalb nicht erreicht. `NoProfile11` bleibt nötig.

## Nächster Schritt (genau benannt)

1. **Astra §5, Absätze 1–4, in Lean.** Eingang: `exists_fixed_carrier`, `Dtr_eq_carrier`, `carrier_unique`. Nach `Dtr_eq_carrier` hat jedes N mit Spalten in D die Form N = R + A·(ζ_P j) mit R in aH. Zu zeigen sind:
   - die Zusatzbedingung A(Q)·D_Q = 0 an den sechs Punkten Q ≠ P;
   - die Zählung l ≤ 5 + b aus 19 ≤ 28 − l − (4 − b);
   - der Ausschluss von r = 3 (Eigenpunkte eines nichtskalaren Endomorphismus);
   - die Normalform R = (X, Y, 0, 0), j = X h₁ = Y h₂ im Fall r = 2.

   Die lokalen Ränge liefern `E11RangDrei.core` und `count_quad`.
2. **Astra §5.1, Absätze 2–5:** T₁ = P j + f B₁, T₂ = P j + g B₂, die fünf Pfadkoordinaten und dann der endliche Test über F₂. Dafür braucht man eine Lean-Kodierung der 117 Paare und 48 Pfadebenen (oder eine Herleitung, die sie ersetzt) und einen Beweis, dass die 15 Ausgaben nicht im Produktraum liegen. Das ist die größte offene Lücke.
3. **Astra §6** (u ≤ 1): die Flach-Listen (651 und 1834) ebenso als endlichen Test kodieren.
4. Erst dann `NoProfile11 (ZMod 2) profileE11` und R_F₂(⟨3,2,11⟩) ≥ 55.

Getrennt davon und klein: die Eindeutigkeit der festen Matrix (siehe „Abweichungen“). Damit entfiele die Annahme `IsConstMat` aus `rank_three_false_of_const`.

## Technisches

- `λ` ist reserviert: `hsymλ` ist kein gültiger Bezeichner.
- `LinearMap.toMatrix'` der linken Inversen verlangt `[DecidableEq e]`.
- `Ys_cover` braucht `classical` für `DecidableEq (Fin 3 → F)`.
- `rw [← crs3_sum]` greift nicht auf entfaltete Summen. Eine `calc`-Kette mit `(crs3_sum …).symm` und `simp_rw` hilft.
- `release.lean-lang.org` gesperrt: Lean 4.36.0 aus den GitHub-Releases holen (zstd über das Python-Paket `zstandard`) und mit `elan toolchain link` einbinden.
- Kopien unter `lean/YangBounds/` und `PaketAxioms.lean` vor dem Commit löschen.

## Dateien

- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11Festigkeit.lean` (neu)
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (ergänzt)
- `erkundung/char2-allgemein/opus-lean-e11-festigkeit.md` (dieser Bericht)
- `versuche/V-E11F-LEAN-e11-festigkeit.md` (neu)

## Gelesen

- `CLAUDE.md`, `PROTOKOLL.md` (Anfang), der Auftrag.
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` (ganz).
- `erkundung/char2-allgemein/opus-lean-e11-binaerer-punkt.md`, `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md`.
- `versuche/V-E11P-LEAN-e11-binaerer-punkt.md`, `versuche/V-E11T-LEAN-e11-rang-drei.md`.
- Lean: `E11Elf.lean`, `E11RangDrei.lean`, `E11BinaerPunkt.lean`, `E11Rahmen`, `E11Quadrik`, `E11Sieben`, `E11KZehn`, `E11Bridge` aus den Erkundungspaketen. Aus `lean/YangBounds/`: `SlopeFrame.lean`, `SlopeBrentMoving.lean`, `SlopeSixteen.lean`, `K327Defs`, `K327Decomp`, `S4BedingterAusschluss` (nur gelesen).
