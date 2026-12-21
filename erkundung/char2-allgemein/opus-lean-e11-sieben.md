Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-sieben: E₁₁ im Rahmen `BinaryFrame` mit bis zu sieben Punkten

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-sieben`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-sieben.md`.
- **Lesestand:** `7eefb7f` (Merge von Pull Request #1890). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält.
- **Verbrauch:** sieben von zehn Rechenblöcken, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`) und Mathlib-Cache;
  2. Bau der Kette bis `E11Rahmen` (fünfzehn Module);
  3. bis 6. Übersetzungsläufe von `E11Sieben` bis zum fehlerfreien Bau;
  7. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Arithmetik in Lean mit `omega` oder `simp`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Erledigt ist **Schritt 1** (Punktzählung mit sieben Punkten), dazu Vorarbeit für Schritt 2. **Schritt 2** (`CrossY` im Fall (10, 18, 2)) und **Schritt 3** (Fall (11, 21)) sind offen. `NoProfile11 (ZMod 2) profileE11` ist nicht erreicht.

1. **Punktzählung** (hergeleitet, Lean `finrank_HP2_Y_le_sum`, `card_pts_frame`): Für jede Wertemenge von a auf Y gilt dim (HP₂)_Y ≤ Σ_{P ∈ a(Y)} dim H_{Y_P}. Im Rahmen `BinaryFrame` hat a auf Y höchstens sieben Werte, nämlich Sᵀu/(Sᵀu)₀ mit u ∈ F₂³ ∖ {0}. Das ist Astras Σ_P dim D_P als obere Schranke.
2. **Lokale Verluste** (hergeleitet, Lean `local_loss`, `Tsp_eq_bot_of_inj3`): Eine lineare Relation w ∈ Tsp, an einem Punkt c ausgewertet, ergibt Σ cᵢwᵢ ∈ H mit Nullstellen auf Y_c. Also gilt dim H_{Y_c} + λ_c ≤ 4 mit λ_c = dim Tsp(c). Sind die Abbildungen H → H_{Y_c} an drei Punkten mit Determinante ≠ 0 injektiv, so ist Tsp = 0.
3. **Die beiden Fälle** (hergeleitet, Lean `k10_seven`, `k11_seven`, `noProfile_seven`):
   - Im Fall (10, 18, 2) gilt 16 ≤ Σ_P dim H_{Y_P} und Σ_P λ_P ≤ 12 bei höchstens sieben Punkten. Es gibt zwei unabhängige Relationen. Unter den injektiven Punkten liegen keine drei in allgemeiner Lage.
   - Im Fall (11, 21) gilt 19 ≤ Σ_P dim H_{Y_P} und Σ_P λ_P ≤ 9. Es gibt genau eine Relation.
4. **Die Zählung allein entscheidet keinen Fall** (hergeleitet, Arithmetik). Ein Beispiel: An sieben Punkten sei dim H_{Y_P} = 3 und λ_P = 1. Das erfüllt alle Bedingungen aus 3. in beiden Fällen. Bei vier Punkten (`paket-e11-crossy`) war 4 · 4 = 16 scharf. Bei sieben ist die Schranke 28. Der Rest von Astra §3 (Quadriken, Kubiken, Rang 13) ist nötig.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-sieben/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-sieben-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Sieben.lean` | Punktzerlegung mit beliebig vielen Punkten, lokale Verluste, höchstens sieben Punkte im Rahmen, die beiden Fälle mit Zählung | `YangBounds.E11Rahmen` | 370 |

Die Bauliste nennt sechzehn Dateien. Fünfzehn davon sind unveränderte Dateien vorhandener Pakete:
- `paket-e11`: `MovingSpaces`, `MovingFormal`, `MovingBudget`;
- `paket-lemma-f`: `BinaryLemmaF`, `BinaryFrameBridge`, `BinaryZeroD`;
- `paket-kubik`: `BinaryKubik`;
- `paket-f2-rest`: `BinaryRestProfiles`;
- `paket-m11`: `M11Reduce`;
- `paket-e11-bruecke`: `E11Cubic`, `E11Bridge`;
- `paket-e11-kubik`: `E11Kubik`;
- `paket-e11-k-zehn`: `E11KZehn`;
- `paket-e11-crossy`: `E11Crossy`;
- `paket-e11-rahmen`: `E11Rahmen`.

Neu ist nur `E11Sieben.lean`.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-sieben` (Liste `char2-allgemein/lean`), dazu der Name in der Paketliste der Matrix. Außerdem die Pfade `erkundung/char2-allgemein/lean/paket-e11-sieben-module.txt` und `erkundung/char2-allgemein/lean/paket-e11-sieben/**`, je unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: sechzehn Dateien kopiert.
- `lake build` der sechzehn Module: „Build completed successfully (18433 jobs)“. `E11Sieben` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die sechzehn Module: `AXIOM-SUMMARY|theorems=721|nonstandard=0`. Auf `E11Sieben` entfallen 37 Sätze, mitgezählt die automatisch erzeugten Hilfssätze. Jeder hängt nur an einer Teilmenge von `propext`, `Classical.choice` und `Quot.sound`. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11Sieben`.

### Punktzerlegung (allgemein: `K` Körper, `a : Fin 3 → Fin r → K`)

```lean
def val (a : Fin 3 → Fin r → K) (t : Fin r) : Fin 3 → K := fun i => a i t
def Yc (a) (Y : Finset (Fin r)) (c : Fin 3 → K) : Finset (Fin r) := Y.filter fun t => val a t = c
def pts (a) (Y : Finset (Fin r)) : Finset (Fin 3 → K) := Y.image (val a)

theorem onSet_Y_sum (Y : Finset (Fin r)) (v : Fin r → K) :
    onSet Y v = ∑ c ∈ pts a Y, onSet (Yc a Y c) v
theorem map_onSet_Yc_le (Y : Finset (Fin r)) (c : Fin 3 → K) (W : Submodule K (Fin r → K)) :
    (mulP1 a (mulP1 a W)).map (onSet (Yc a Y c)) ≤ W.map (onSet (Yc a Y c))
theorem finrank_biSup_le {K : Type*} [DivisionRing K] {V : Type*} [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] {ι : Type*} (s : Finset ι) (N : ι → Submodule K V) :
    finrank K ↥(⨆ i ∈ s, N i) ≤ ∑ i ∈ s, finrank K (N i)
theorem finrank_HP2_Y_le_sum (Y : Finset (Fin r)) (W : Submodule K (Fin r → K)) :
    finrank K ((mulP1 a (mulP1 a W)).map (onSet Y)) ≤
      ∑ c ∈ pts a Y, finrank K (W.map (onSet (Yc a Y c)))
```

### Lokale Verluste (allgemein)

```lean
def evalPt (c : Fin 3 → K) : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K)   -- w ↦ Σ cᵢ • wᵢ
theorem evalPt_mem {X : Finset (Fin r)} {c : Fin 3 → K} (hc : ∀ t ∈ X, ∀ i, a i t = c i)
    {W : Submodule K (Fin r → K)} {w : Fin 3 → Fin r → K} (hw : w ∈ Tsp a W) :
    evalPt c w ∈ W ⊓ LinearMap.ker (onSet X)
theorem local_loss {X : Finset (Fin r)} {c : Fin 3 → K} (hc : ∀ t ∈ X, ∀ i, a i t = c i)
    (W : Submodule K (Fin r → K)) :
    finrank K (W.map (onSet X)) + finrank K ((Tsp a W).map (evalPt c)) ≤ finrank K W
theorem Tsp_eq_bot_of_inj3 (Y : Finset (Fin r)) (W : Submodule K (Fin r → K))
    (C : Matrix (Fin 3) (Fin 3) K) (hC : C.det ≠ 0)
    (hinj : ∀ j, W ⊓ LinearMap.ker (onSet (Yc a Y (C j))) = ⊥) :
    Tsp a W = ⊥
-- Dloc a Y W c := finrank K (W.map (onSet (Yc a Y c))),
-- lam a W c := finrank K ((Tsp a W).map (evalPt c)).
```

### Höchstens sieben Punkte im Rahmen (`alg : BilinearAlgorithm k 3 2 m r`, `F` = `RatFunc k`)

```lean
def framePt (S : Matrix (Fin 3) (Fin 3) k) (u : Fin 3 → Fin 2) : Fin 3 → F := fun i =>
  ι (∑ a, ((u a).val : k) * S a i) / ι (∑ a, ((u a).val : k) * S a 0)
theorem pts_subset_frame (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    pts (aVec M) (Yset M) ⊆ (Finset.univ.erase 0).image (framePt S)
theorem card_pts_frame (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    (pts (aVec M) (Yset M)).card ≤ 7
```

### E₁₁ (`alg : BilinearAlgorithm k 3 2 11 54`)

`Pᴱ` = `pts (aVec M) (Yset M)`, `Dᴱ` = `Dloc (aVec M) (Yset M) Hᴱ`, `λᴱ` = `lam (aVec M) Hᴱ`, `hP` die Profilhypothese wie in `E11Rahmen`.

```lean
theorem sum_local_ge (hm) (hs) (hP) :
    finrank F HP₂ᴱ ≤ (∑ c ∈ Pᴱ, Dᴱ c) + Slope.Brent.uDim M
theorem local_loss_e11 (hm) (hs) (hP) (c : Fin 3 → F) : (Dᴱ c) + (λᴱ c) ≤ 4
theorem sum_loss_e11 (hm) (hs) (hP) :
    (∑ c ∈ Pᴱ, Dᴱ c) + (∑ c ∈ Pᴱ, λᴱ c) ≤ 4 * Pᴱ.card
theorem finrank_Tsp_e11 (hm) (hs) (hP) :
    finrank F (Tsp (aVec M) Hᴱ) + finrank F HP₁ᴱ = 12
theorem k10_seven (hb : Slope.Binary.BinaryFrame alg) (hm) (hs) (hP)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    Pᴱ.card ≤ 7 ∧ 16 ≤ (∑ c ∈ Pᴱ, Dᴱ c) ∧ (∑ c ∈ Pᴱ, λᴱ c) ≤ 12 ∧
      finrank F (Tsp (aVec M) Hᴱ) = 2 ∧
      ∀ C : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 →
        ¬ ∀ j, Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (C j))) = ⊥
theorem k11_seven (hb : Slope.Binary.BinaryFrame alg) (hm) (hs) (hP)
    (hk : finrank F HP₁ᴱ = 11) (hL : finrank F HP₂ᴱ = 21) :
    Pᴱ.card ≤ 7 ∧ 19 ≤ (∑ c ∈ Pᴱ, Dᴱ c) ∧ (∑ c ∈ Pᴱ, λᴱ c) ≤ 9 ∧
      finrank F (Tsp (aVec M) Hᴱ) = 1
```

### Die Daten von `NoProfile11 (ZMod 2) profileE11`

`alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54`, `F₂` = `RatFunc (RatFunc (ZMod 2))`.

```lean
theorem noProfile_seven (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M)
    (hs : Scaled M) (hP : …) :
    (pts (aVec M) (Yset M)).card ≤ 7 ∧
    ((finrank F₂ HP₁ᴱ = 11 ∧ 19 ≤ ∑ c ∈ pts (aVec M) (Yset M),
          finrank F₂ (Hᴱ.map (onSet (Yc (aVec M) (Yset M) c)))) ∨
      (finrank F₂ HP₁ᴱ = 10 ∧ 16 ≤ ∑ c ∈ pts (aVec M) (Yset M),
          finrank F₂ (Hᴱ.map (onSet (Yc (aVec M) (Yset M) c)))))
```

(Im Quelltext sind `HP₁ᴱ` und `Hᴱ` an dieser Stelle ausgeschrieben.)

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 und mein Bericht `opus-lean-e11-rahmenfrage.md`, Abschnitt „Nächster Schritt“.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Nächster Schritt 1: dim (HP₂)_Y ≤ Σ_u dim H_{Y_u} | `onSet_Y_sum`, `map_onSet_Yc_le`, `finrank_HP2_Y_le_sum`, `sum_local_ge` | hergeleitet. Abweichung: zerlegt wird nach den tatsächlichen Werten von a auf Y, nicht nach u. Das braucht keine Rahmenhypothese. `E11Crossy.map_onSet_mulP1_le` und `E11Crossy.finrank_HP2_Y_ge` sind übernommen. |
| „bis zu sieben Punkte“ | `pts_subset_frame`, `card_pts_frame` | hergeleitet aus `E11Rahmen.a_on_Y_frame` (übernommen). Die Zahl 7 = 2³ − 1 ist mit `simp` nachgerechnet. Dass die sieben `framePt S u` paarweise verschieden sind, ist nicht gezeigt und wird nicht gebraucht. |
| Astra §3, zweiter Absatz: „D_P annihiliert beide Werte bei P“, lokale Rangverluste | `evalPt_mem`, `local_loss`, `local_loss_e11`, `sum_loss_e11` | hergeleitet. λ_P ist hier die Dimension der Werte von Tsp bei P; Astras Rangverlust „gegenüber Rang zwei“ ist 2 − λ_P. |
| Astra §3, zweiter Absatz: Σ dim D_P = 16 | `k10_seven` (16 ≤ Σ) | hergeleitet, nur als untere Schranke. Die Gleichheit und ⋂ D_P = 0 brauchen die Quadrikformel; offen. |
| Fall (11, 21): Σ dim D_P | `k11_seven` (19 ≤ Σ) | hergeleitet, nur als untere Schranke. Astra §7 nennt 20; das braucht ℓ₀ = 1 und u ≤ 1 aus §6; offen. |
| `E11Crossy.Tsp_eq_bot_of_inj` für drei feste Punkte | `Tsp_eq_bot_of_inj3` | hergeleitet, für drei Punkte mit Determinante ≠ 0. |
| Astra §3, dritter Absatz (b ≤ 2), vierter Absatz (Rang 13), also `CrossY` | – | offen. |
| Astra §§4–6 (Fall (11, 21)) | – | offen. |

## Nächster Schritt (genau benannt)

1. **Quadrikformel.** Im Fall mit sieben verschiedenen Punkten: dim (HP₂)_Y = Σ_P dim D_P − dim ⋂_P D_P, mit D_P ⊆ F⁴ dem Zeilenspann einer H-Basis auf Y_P. Bei weniger als sieben Punkten fällt der Schnittterm weg (zu prüfen). Lean-Weg: (HP₂)_Y ist das Bild von H ⊗ Sym²(F³) unter (h ⊗ Q) ↦ (Q(P) · h|_{Y_P})_P. Die Auswertung der sechs quadratischen Monome an den sieben Punkten Sᵀu/(Sᵀu)₀ hat Rang sechs mit genau einer Relation. Gebraucht wird dafür die Lage der Punkte: Drei `framePt S u` sind genau dann kollinear, wenn u, v, w über F₂ abhängig sind (Determinante det S · det(u, v, w) / Normierungen, mit 2 = 0).
2. **Höchstens ein projektiver Nullpunkt.** Für w ∈ Tsp ∖ 0 hat c ↦ Σ cᵢwᵢ Rang ≥ 2 (Astra: „nach K35a“; im Hauptbaum oder in `E11Bridge.k35a` nachsehen). Damit ist λ_P ≥ 1 an allen Punkten außer höchstens einem je Relation.
3. **b ≤ 2 über Kubiken** (Astra §3, dritter Absatz): Ein Paar Q₁, Q₂ quadratischer Polynome mit Q₁R₁ + Q₂R₂ = 0 an allen Punkten gäbe eine kubische Spalte im Spann der Fano-Kubiken. Das widerspricht `E11Rahmen.finrank_Z4F` (Injektivität auf den zwölf Normalenspalten). In den Koordinaten ã rechnen; dort sind die Punkte binär bis auf Skalar.
4. **Rang 13** (Astra §3, vierter Absatz): ergibt `CrossY`. Mit `E11Rahmen.e11_k11_of_crossY_noProfile` bleibt dann nur (11, 21).
5. Fall (11, 21): Astra §§4–6. Die Programmteile (117 Paare in §5.1, 651 und 1834 Flachs in §6) brauchen vor einer Lean-Fassung einen eigenen Zuschnitt, etwa als Zertifikat, das `decide` über F₂ prüft.

## Technisches

- `local notation` mit Argument scheitert an `quotPrecheck`, wenn der Rumpf eine Projektion `(…).map` enthält. Abhilfe: eine `def` (`Dloc`, `lam`) und Notation ohne Argument.
- `if_pos`/`if_neg` sind in dieser Mathlib veraltet. `simp only [h, ↓reduceIte]` nehmen.
- Eine Aussage mit `Finset.image` nach `Fin 3 → F` braucht `open Classical in` vor dem Satz, damit `DecidableEq` gefunden wird.
- `rw [hai i]` scheitert, wenn das Ziel nach `simp only` nur bis auf Entfalten von `val` passt; `exact (hai i).symm` geht.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-sieben/E11Sieben.lean`
- `erkundung/char2-allgemein/lean/paket-e11-sieben-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11S-LEAN-e11-sieben.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen `V-E11R-LEAN-e11-rahmen.md`, `V-E11C-LEAN-e11-crossy.md`, `V-E11Z-LEAN-e11-k-zehn.md`;
- der Auftrag und mein Bericht `opus-lean-e11-rahmenfrage.md`;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` ganz;
- `paket-e11-crossy/E11Crossy.lean` ganz, aus `paket-e11-rahmen/E11Rahmen.lean` Kopf, Signaturen und die Abschnitte ab `a_on_Y_frame`, aus `paket-e11-k-zehn/E11KZehn.lean` die Definitionen `SyzU`, `CrossU`, `CrossY`, aus `paket-e11/MovingSpaces.lean` `Tsp`, `mem_Tsp`, `finrank_Tsp`, `finrank_map_add_inf_ker`, im Hauptbaum `K327Defs.lean` (`onSet`);
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

`PROTOKOLL.md` habe ich nur angelesen (Kopf), `STATUS.md` und `LOG.md` nicht; der Auftrag liegt außerhalb der Stufen.
