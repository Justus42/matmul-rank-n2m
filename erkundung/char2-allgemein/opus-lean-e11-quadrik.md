Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-quadrik: E₁₁ im Rahmen `BinaryFrame`, Quadriken, Nullpunkte, Kubiken und Rang 13

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-quadrik`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-quadrik.md`.
- **Lesestand:** `52645b1` (Merge von Pull Request #1895). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält. Der Auftrag selbst kam mit `562173e` hinein.
- **Verbrauch:** vier von zehn Rechenblöcken, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`), Mathlib-Cache, Bau der sechzehn vorhandenen Module der Bauliste;
  2. Schritte 1 bis 3 und die Ausschöpfung (Übersetzungsläufe bis zum fehlerfreien Bau);
  3. Schritt 4: Rangprüfung mit einem Python-Programm, Zertifikate für `coord`, die Sätze `plane`, `two_relations`, `planes`, `crossY_frame`;
  4. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Arithmetik in Lean mit `ring`, `linear_combination`, `omega`, `decide`, oder mit dem genannten Python-Programm), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis in Kürze

Die Schritte 1 bis 4 aus „Nächster Schritt“ von `opus-lean-e11-sieben.md` stehen in Lean (hergeleitet, ungeprüft). Damit gilt in Lean:

1. **`CrossY` im Fall (10, 18, 2)** für jeden Rahmen `E11Rahmen.IsFrame alg c S T ν` mit `(2 : k) = 0` (`crossY_frame`).
2. **Nur (11, 21) bleibt** (`e11_k11_frame` für `BinaryFrame` in Charakteristik zwei, `e11_k11_noProfile` für die Daten von `NoProfile11 (ZMod 2) profileE11`). Das sind `E11Rahmen.e11_k11_of_crossY_frame` bzw. `…_noProfile` (übernommen) mit `crossY_frame` als Hypothese.

`NoProfile11 (ZMod 2) profileE11` ist damit nicht erreicht. Offen ist der Fall (11, 21) (Astra §§4–6).

Abweichungen vom Prosaweg (Einzelheiten in der Zuordnung):
- Die Quadrikformel steht nicht als Dimensionsformel. Sie steht in der Form, die gebraucht wird: ⋂_P D_P = 0, in Lean als ⨆_P (H ∩ ker(·)_{Y_P}) = H (`sup_ker_eq`). Die Kollinearität der Rahmenpunkte brauche ich dafür nicht. Statt ihrer dient die explizite Relation Σ_u (Sᵀu)₀² Q(P_u) = 0 für jede Quadrik Q (`quad_rel_framePt`), dazu die Verschiedenheit der sieben Rahmenpunkte (`framePt_inj`).
- Rang 13 rechne ich je Ebene. Die Bedingung lautet: parallel zum Punkt modulo dem Relationswert. Sieben Fälle gibt es nach der Lage des binären Nullpunkts der Relation. Die Zertifikate stammen aus einer Elimination über F₂ (Programm im Paket). In Lean steht nur die Folgerung, dass jede der 18 Unbekannten-Identitäten aus den Bedingungen folgt. Die Rangzahl 13 selbst ist nur mit dem Programm nachgerechnet.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-quadrik/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-quadrik-module.txt`.

| Datei | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Quadrik.lean` | Quadriken und Kubiken an den sieben binären Punkten, höchstens ein projektiver Nullpunkt, b ≤ 2, Ausschöpfung, Quadrikrelation, Rang 13 je Ebene, `CrossY`, nur (11, 21) | `YangBounds.E11Sieben` | 1855 |
| `coord_certificates.py` | Erzeugt den Beweis von `coord` (Zertifikate) und prüft den Rang 13 in allen sieben Fällen; braucht `sympy`. Wird nicht gebaut. | – | 165 |

Die Bauliste nennt siebzehn Dateien. Sechzehn davon sind unveränderte Dateien vorhandener Pakete (`paket-e11`, `paket-lemma-f`, `paket-kubik`, `paket-f2-rest`, `paket-m11`, `paket-e11-bruecke`, `paket-e11-kubik`, `paket-e11-k-zehn`, `paket-e11-crossy`, `paket-e11-rahmen`, `paket-e11-sieben`), wie in der Bauliste von `paket-e11-sieben`. Neu ist nur `E11Quadrik.lean`. Unter `lean/` und in den vorhandenen Paketen habe ich nichts geändert.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-quadrik` (Liste `char2-allgemein/lean`). Dazu kommen der Name in der Paketliste der Matrix und die beiden Pfade (`…/paket-e11-quadrik-module.txt`, `…/paket-e11-quadrik/**`) unter `pull_request` und unter `push`. Sonst ist am Workflow nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow, Stand `52645b1` mit den Dateien dieses Auftrags):**
- `erkundung_pakete.py stage`: siebzehn Dateien kopiert.
- `lake build` der siebzehn Module: „Build completed successfully (18435 jobs)“. `E11Quadrik` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die siebzehn Module: `AXIOM-SUMMARY|theorems=854|nonstandard=0`. Auf `E11Quadrik` entfallen 133 Satzkonstanten, Hilfskonstanten von Lean eingeschlossen. Alle hängen höchstens von `propext`, `Classical.choice` und `Quot.sound` ab. Einige wenige brauchen weniger, etwa `fc_eq` und `split_eq` nur `propext` und `Quot.sound`. Kein `sorryAx`, kein eigenes Axiom.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11Quadrik`. Bezeichnungen: `bpt K i` sind die sieben binären Punkte (1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1), (1,1,1) in `K³`. `Qe q x` ist die Quadrik mit Koeffizienten `q : Fin 6 → K`, `Lf r x` die Linearform. `N0, N1, N2` sind die drei Fano-Kubiken (x × x^[2])ₖ. `evalPt c w = Σ cᵢ • wᵢ`. `lamT x H i` ist `finrank ((Tsp x H).map (evalPt (bpt K i)))`. `crs`/`crsE` bezeichnen das Kreuzprodukt eines Punkts mit einem Tripel in `K` bzw. in einem Modul. `ia`, `ib`, `rho0`, `rho1`, `dd` sind feste Tabellen über `Fin 7`. In den E₁₁-Sätzen ist `ã` = `E11Rahmen.aT c S T`, `Hᴱ` = `Hsp (aVec M) (Jspace M)`, `HP₁ᴱ`, `HP₂ᴱ` wie in `E11Rahmen`, `Dᴱ` = `Dloc (aVec M) (Yset M) Hᴱ`, `λᴱ` = `lam (aVec M) Hᴱ`, `λ̃` = `lamT ã Hᴱ`.

### Sieben Punkte, Quadriken, Kubiken (allgemein, `K` Körper)

```lean
theorem qint_eval (h2 : (2 : K) = 0) {y : Fin 7 → K} (hy : ∑ i, y i = 0) (i : Fin 7) :
    Qe (qint y) (bpt K i) = y i

theorem fc_eq {q q' : Fin 6 → K} {r r' : Fin 3 → K} (h : ∀ i, fc q q' r r' (bpt K i) = 0)
    (x : Fin 3 → K) :
    fc q q' r r' x = n0c q q' r r' * N0 x + n1c q q' r r' * N1 x + n2c q q' r r' * N2 x

theorem minor_eq_zero [Infinite K] (q : Fin 6 → K) (r s r' s' : Fin 3 → K)
    (h : ∀ x, Qe q x * (Lf r x * Lf s x - Lf r' x * Lf s' x) = 0) {x₀ : Fin 3 → K}
    (h0 : Qe q x₀ ≠ 0) (x : Fin 3 → K) : Lf r x * Lf s x - Lf r' x * Lf s' x = 0
```

`fc q q' r r' x = Qe q x * Lf r x + Qe q' x * Lf r' x`. `fc_eq` gilt ohne Voraussetzung an die Charakteristik.

### Relationen an den binären Punkten (allgemein, `x : Fin 3 → Fin r → K`, `H` Unterraum)

`Indep x H` ist K35a für x: Kein g ∈ H ∖ 0 wird von einer nichttrivialen Linearform in x annulliert. `NInj x H` ist die Injektivität von h ↦ Σₖ Nₖ(x) hₖ auf H³ (die zwölf Kubiken).

```lean
theorem eq_zero_of_two_zeros (hI : Indep x H) {w : Fin 3 → Fin r → K} (hw : w ∈ Tsp x H)
    {i j : Fin 7} (hij : i ≠ j) (hi : evalPt (bpt K i) w = 0) (hj : evalPt (bpt K j) w = 0) :
    w = 0

theorem no_three [Infinite K] (h2 : (2 : K) = 0) (hI : Indep x H) (hN : NInj x H)
    {w₁ w₂ : Fin 3 → Fin r → K} (hw₁ : w₁ ∈ Tsp x H) (hw₂ : w₂ ∈ Tsp x H) (hw₁0 : w₁ ≠ 0)
    (hw₂0 : w₂ ≠ 0) {i₁ i₂ i₃ : Fin 7} (h12 : i₁ ≠ i₂) (h13 : i₁ ≠ i₃) (h23 : i₂ ≠ i₃)
    (e₁ : evalPt (bpt K i₁) w₁ = 0) (e₂ : evalPt (bpt K i₂) w₂ = 0)
    (e₃ : evalPt (bpt K i₃) (w₁ + w₂) = 0) : False

theorem sum_lam_ge [Infinite K] (h2 : (2 : K) = 0) (hI : Indep x H) (hN : NInj x H)
    (hT : finrank K (Tsp x H) = 2) :
    12 ≤ ∑ i : Fin 7, lamT x H i
```

### Im Rahmen (`alg : BilinearAlgorithm k 3 2 m r`, `F` = `RatFunc k`)

```lean
theorem indep_frame (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) : Indep ã Hᴿ
theorem ninj_frame (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hV : Hsp (aVec M) Hᴿ = ⊥) : NInj ã Hᴿ
theorem map_frame_le (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (W : Submodule F (Fin r → F)) (i : Fin 7) (hsi : sTu S i ≠ 0) :
    (Tsp ã W).map (evalPt (bpt F i)) ≤
      (Tsp (aVec M) W).map (evalPt (framePt S (fano i)))
```

`sTu S i` = (Sᵀu)₀ für u = `fano i`. `Hᴿ` = `Hsp (aVec M) (Jspace M)`.

### E₁₁, Fall (10, 18, 2) (`alg : BilinearAlgorithm k 3 2 11 54`)

`hP` ist die Profilhypothese wie in `E11Rahmen`. `hk : finrank F HP₁ᴱ = 10`, `hL : finrank F HP₂ᴱ = 18`, `hu : Slope.Brent.uDim M = 2`. Alle Sätze nehmen `(h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M) (hP) (hk) (hL) (hu)`, `sum_lamT_ge` nur bis `hk`.

```lean
theorem sum_lamT_ge … : 12 ≤ ∑ i : Fin 7, λ̃ i

theorem exhaust … :
    (∀ i, sTu S i ≠ 0 ∧ Dᴱ (framePt S (fano i)) + λᴱ (framePt S (fano i)) = 4 ∧
      λᴱ (framePt S (fano i)) = λ̃ i) ∧
    ∑ i : Fin 7, Dᴱ (framePt S (fano i)) = 16 ∧ ∑ i : Fin 7, λ̃ i = 12

theorem ker_eq_lam … (i : Fin 7) :
    Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) =
      (Tsp (aVec M) Hᴱ).map (evalPt (framePt S (fano i)))

theorem ker_eq_lamT … (i : Fin 7) :
    Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) =
      (Tsp ã Hᴱ).map (evalPt (bpt F i))
```

### Schritt 1: die Quadrikrelation und ⋂ D_P = 0

```lean
theorem quad_rel_framePt (h2 : (2 : k) = 0) (S : Matrix (Fin 3) (Fin 3) k)
    (hs : ∀ i, sTu S i ≠ 0) (m : Fin 6) :
    ∑ i : Fin 7, (ι (sTu S i)) ^ 2 * w2c (framePt S (fano i)) m = 0

theorem framePt_inj {S : Matrix (Fin 3) (Fin 3) k} (hS : S.det ≠ 0) {i j : Fin 7}
    (hsi : sTu S i ≠ 0) (hsj : sTu S j ≠ 0) (h : framePt S (fano i) = framePt S (fano j)) :
    i = j

theorem sup_ker_eq … :
    (⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i))))) =
      Hᴱ
```

`w2c p` sind die sechs quadratischen Monome von p in der Reihenfolge von `MovingFrame.w2`.

### Schritt 4: Rang 13 auf einer Ebene (allgemein; `A` Modul über `K`)

```lean
theorem coord (h2 : (2 : K) = 0) (i0 : Fin 7) (α β : Fin 3 → Fin 3 → K)
    (hA : ∀ i m, crs (bpt K i) (fun n => ∑ k, bpt K i k * α n k) m * (∑ k, bpt K i k * rho1 K i0 k) =
      crs (bpt K i) (fun n => ∑ k, bpt K i k * β n k) m * (∑ k, bpt K i k * rho0 K i0 k))
    (hB : ∀ m, crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * α n k) m = 0 ∧
      crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * β n k) m = 0) :
    ∃ f₀ f₁ : K, ∃ μ : Fin 3 → K, ∀ n k, α n k = (if n = k then f₀ else 0) + μ n * rho0 K i0 k ∧
      β n k = (if n = k then f₁ else 0) + μ n * rho1 K i0 k

theorem plane (h2 : (2 : K) = 0) {r : Fin 3 → A} {i0 : Fin 7}
    (hz : ∑ k, bpt K i0 k • r k = 0)
    (hli : LinearIndependent K ![r (ia i0), r (ib i0)])
    {g : Fin 3 → Fin 3 → A} (hg : ∀ n k, g n k ∈ Submodule.span K {r (ia i0), r (ib i0)})
    (hc : ∀ i m, crsE (bpt K i) (fun n => ∑ k, bpt K i k • g n k) m ∈
      K ∙ (∑ k, bpt K i k • r k)) :
    ∃ f : A, ∃ μ : Fin 3 → K, ∀ n k, g n k = (if n = k then f else 0) + μ n • r k
```

### Schritt 4: die beiden Ebenen und `CrossY` (E₁₁)

```lean
theorem deficit (f : Fin 7 → ℕ) (hs : ∑ i, f i = 12) :
    (∃ i, f i = 0) ∨ ∃ i j, i ≠ j ∧ f i ≤ 1 ∧ f j ≤ 1

theorem two_relations … :
    ∃ w₁ ∈ Tsp ã Hᴱ, ∃ w₂ ∈ Tsp ã Hᴱ, ∃ i₁ i₂ : Fin 7,
      evalPt (bpt F i₁) w₁ = 0 ∧ evalPt (bpt F i₂) w₂ = 0 ∧ LinearIndependent F ![w₁, w₂]

theorem planes …
    {w₁ w₂ : Fin 3 → Fin 54 → F} (hw₁ : w₁ ∈ Tsp ã Hᴱ) (hw₂ : w₂ ∈ Tsp ã Hᴱ) {i₁ i₂ : Fin 7}
    (hz₁ : evalPt (bpt F i₁) w₁ = 0) (hz₂ : evalPt (bpt F i₂) w₂ = 0)
    (hli : LinearIndependent F ![w₁, w₂]) :
    Hᴱ ≤ Submodule.span F {w₁ (ia i₁), w₁ (ib i₁)} ⊔ Submodule.span F {w₂ (ia i₂), w₂ (ib i₂)} ∧
      Submodule.span F {w₁ (ia i₁), w₁ (ib i₁)} ⊓ Submodule.span F {w₂ (ia i₂), w₂ (ib i₂)} = ⊥ ∧
      LinearIndependent F ![w₁ (ia i₁), w₁ (ib i₁)] ∧
      LinearIndependent F ![w₂ (ia i₂), w₂ (ib i₂)] ∧
      ∀ w ∈ Tsp ã Hᴱ, ∃ s₁ s₂ : F, w = s₁ • w₁ + s₂ • w₂

theorem aT_on_Yc (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) {i : Fin 7}
    {t : Fin 54} (ht : t ∈ Yc (aVec M) (Yset M) (framePt S (fano i))) (n : Fin 3) :
    ã n t = (ι (sTu S i))⁻¹ * bpt F i n

theorem crossY_frame (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    E11KZehn.CrossY M
```

### Nur (11, 21)

```lean
theorem e11_k11_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F HP₁ᴱ = 11 ∧ finrank F HP₂ᴱ = 21

theorem e11_k11_noProfile {alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54}
    {M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank (RatFunc (RatFunc (ZMod 2))) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
      finrank (RatFunc (RatFunc (ZMod 2)))
        (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21
```

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 und mein Bericht `opus-lean-e11-sieben.md`, Abschnitt „Nächster Schritt“, Schritte 1 bis 4.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Astra §3, erster Absatz: „Die Quadriken haben als einzige Zeilenrelation die Summe aller sieben Zeilen“ | `qint_eval`, `quad_rel`, `quad_rel_framePt` | hergeleitet. In binären Koordinaten interpoliert eine Quadrik jede Wertefolge mit Summe null (`qint_eval`, Charakteristik zwei). An den Rahmenpunkten gilt Σ_u (Sᵀu)₀² Q(P_u) = 0 (`quad_rel_framePt`; „Rücknahme der Skalierungen“). Dass es die einzige Relation ist, brauche ich nicht. |
| Nächster Schritt 1: Quadrikformel, Σ dim D_P = 16, ⋂ D_P = 0 | `exhaust` (Σ D_P = 16), `sup_ker_eq` (⨆ K_P = H) | hergeleitet. Abweichung: keine Dimensionsformel, keine Kollinearitätsaussage. ⋂ D_P = 0 folgt dual als ⨆_P (H ∩ ker(·)_{Y_P}) = H. Der Beweis nutzt dim (HP₂)_Y = 16 (`E11Rahmen.e11_k10_sharp_frame`, übernommen), Σ D_P = 16 und die Quadrikrelation. Dazu kommt, dass die sieben Rahmenpunkte verschieden sind (`framePt_inj`) und alle von Y getroffen werden. |
| Nächster Schritt 2 / Astra §3: „eine Kombination hat höchstens einen projektiven Nullpunkt“, Rang ≥ 2 nach K35a | `eq_zero_of_rank_one`, `eq_zero_of_two_zeros`, `indep_frame` | hergeleitet. K35a für ã (`indep_frame`) folgt aus `E11Bridge.e11_data` (übernommen) über `aT_eq_R`. |
| Nächster Schritt 3 / Astra §3, dritter Absatz: b ≤ 2 über Kubiken gegen die zwölf Normalenspalten | `fc_eq`, `minor_eq_zero`, `ninj_frame`, `no_three`, `sum_lam_ge`, `sum_lamT_ge` | hergeleitet. Die Kubik Q₁R₁ + Q₂R₂ mit Nullstellen an den sieben Punkten liegt im Spann der Fano-Kubiken (`fc_eq`). Die Injektivität auf den zwölf Kubiken (`ninj_frame`) stammt aus `E11Rahmen.nMap_injOn` und `frame_normal_identity` (übernommen). In Lean steht b ≤ 2 als Σ_u λ̃_u ≥ 12 in ã-Koordinaten. Drei verschiedene Verlustpunkte für zwei Relationen sind ausgeschlossen (`no_three`). |
| Astra §3, Ende des dritten Absatzes: „alle lokalen Annullatoren voll ausgeschöpft“ | `exhaust`, `ker_eq_lam`, `ker_eq_lamT`, `map_frame_le` | hergeleitet. D_P + λ_P = 4 an allen sieben Punkten. H ∩ ker(·)_{Y_P} ist genau der Wertespann der Relationen bei P, in a- und in ã-Koordinaten. Die Zahlen 28 = 7 · 4 usw. sind mit `omega` nachgerechnet. |
| Astra §3: „Zwei unabhängige Kombinationen mit binärem Nullpunkt lassen sich wählen“ | `deficit`, `two_relations` | hergeleitet. `deficit` ist Arithmetik (`omega`, `Finset.card_nsmul_le_sum`). |
| Astra §3: „Ihre Bildebenen müssen zusammen alle vier Dimensionen spannen … direkt“ | `planes` | hergeleitet: H ≤ E₁ ⊔ E₂ aus `sup_ker_eq`, dim E_k ≤ 2 wegen des Nullpunkts, dim H = 4 (übernommen aus `e11_data`), also direkt. |
| Nächster Schritt 4 / Astra §3, vierter Absatz: Rang 13, Fünferkern | `coord`, `plane`, `crsE_mem`, `rho_eq` | hergeleitet in Lean; nachgerechnet mit `coord_certificates.py`: in allen sieben Lagen des Nullpunkts 24 Bedingungen vom Rang 13 über F₂. Abweichung: Statt „binärer Außenwechsel“ behandle ich die sieben Lagen des Nullpunkts einzeln, mit festen Koordinaten (r_{ia}, r_{ib}) der Ebene. Lean prüft nur die 18 Identitäten, jeweils als `linear_combination` mit F₂-Zertifikat und einem Vielfachen von 2 = 0. |
| Astra §3, vierter Absatz: „Schreibe j als lineare Matrix in a auf den vier H-Koordinaten … Der binäre Test gilt über F durch Skalarerweiterung“ | `aT_on_Yc`, `crossY_frame` | hergeleitet. Abweichung im Zuschnitt: j'' = (Sᵀ)⁻¹ j liegt in (ã·H)³ (`mulP1_aT_eq`), also j''ₙ = Σₖ ãₖ hₙₖ. Auf Y_u gilt ã = u/(Sᵀu)₀ (`aT_on_Yc`). Damit ist Σₖ uₖ hₙₖ − uₙ Σₖ uₖ h_{d,k} ein Wert der Relationen bei u. Die Zerlegung längs E₁ ⊕ E₂ ersetzt die Projektionen, `plane` liefert hₙₖ = δₙₖ f + μ₁ₙ w₁ₖ + μ₂ₙ w₂ₖ, also j'' = ã f und j = a f. Kofaktorformeln für Kreuzprodukte werden nicht gebraucht. |
| `CrossY` ⇒ nur (11, 21) | `e11_k11_frame`, `e11_k11_noProfile` | `E11Rahmen.e11_k11_of_crossY_frame` übernommen; die Verkettung ist hergeleitet. |
| Astra §§4–6 (Fall (11, 21)) | – | offen. |

## Nächster Schritt (genau benannt)

Es bleibt der Fall (11, 21) mit `finrank F HP₁ᴱ = 11`, `finrank F HP₂ᴱ = 21`, eine Relation R (`E11Sieben.k11_seven`: dim Tsp = 1, 19 ≤ Σ_P D_P). Zu zeigen ist `False`, für `IsFrame` mit `(2 : k) = 0`. Gliederung nach Astra §§4–6:

1. **Fallteilung nach u = `Slope.Brent.uDim M`** (u = 2 gegen u ≤ 1, Astra §4 und §6), mit den vorhandenen Zählsätzen aus `paket-e11-kubik` und `paket-e11-rahmen`.
2. **u = 2, Astra §4:** (a) Die formalen Kerne in Grad zwei und drei auf H sind die Vielfachen von R (24 − 21 = 3, 40 − 34 = 6). (b) Die rechten Räume W_P sind fest und binär. (c) Der Raum D der Abbildungen W → F³ mit W_P ↦ FP hat dim D = 5. (d) Die symmetrische Matrix M und ihre Ränge 3, 2, 1. Dabei nützen aus diesem Paket direkt `eq_zero_of_two_zeros` (R hat höchstens einen binären Nullpunkt), die Quadrikrelation `quad_rel_framePt` und die Technik von `sup_ker_eq` (⋂ D_P = 0 bei Σ D_P = 19). Ebenso nützt `fc_eq` (die Fano-Kubiken in Astras letztem Absatz von §4: B(a × a^[2]), aᵀB(a × a^[2]) = 0 erzwingt B skalar).
3. **Sonderfall u = 2, Astra §5:** die Zählung l ≤ 5 + b (hergeleitet in Prosa) und die Normalform R = (X, Y, 0, 0), j = X h₁ = Y h₂. §5.1 braucht die Programmrechnung (117 Paare, 48 Pfadebenen). Für Lean ist sie erst als Zertifikat zuzuschneiden, etwa als endliche Liste mit `decide` über F₂, ähnlich `coord_certificates.py`.
4. **u ≤ 1, Astra §6:** die Programmteile (651 und 1834 Flachs) brauchen ebenso einen Zertifikatszuschnitt.

Der erste konkrete Lean-Schritt ist 2(a). Dafür zeige man mit `MovingFrame.finrank_Tsp` und den Zahlen 21, 34 aus `e11_data`, dass die formalen Relationen von Grad zwei und drei auf H genau die Vielfachen von R sind.

## Technisches

- `fin_cases` liefert Indizes der Form `⟨0, ⋯⟩`. Für `![…] i` braucht `simp only` dann zusätzlich `Fin.isValue`, `Fin.zero_eta`, `Fin.mk_one`, `Fin.reduceFinMk` neben `Matrix.cons_val_*`.
- `ring` scheitert nicht laut. Es fällt auf `ring_nf` zurück und lässt das Ziel offen. In `first | … | …` daher `ring1` nehmen.
- `linear_combination (norm := module)` rechnet in Moduln. Eine Charakteristik-zwei-Identität 2 • v = 0 geht als eigene Hypothese hinein.
- `simp only [hpar]` mit `hpar : j l t = a l t * j 0 t` läuft in eine Endlosschleife (l = 0). Abhilfe: `rw` je Summand.
- `SetLike.not_le_iff_exists` ist veraltet; `IsConcreteLE.not_le_iff_exists` nehmen.
- Ein erzeugter Beweis mit 18 `linear_combination`-Zielen je Fall baut in rund zwanzig Sekunden.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-quadrik/E11Quadrik.lean`
- `erkundung/char2-allgemein/lean/paket-e11-quadrik/coord_certificates.py`
- `erkundung/char2-allgemein/lean/paket-e11-quadrik-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11Q-LEAN-e11-quadrik.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`, `PROTOKOLL.md` nur angelesen (Kopf); `STATUS.md` und `LOG.md` nicht, der Auftrag liegt außerhalb der Stufen;
- `versuche/` nach Titel, ganz gelesen `V-E11S-LEAN-e11-sieben.md`, `V-E11R-LEAN-e11-rahmen.md`, `V-E11C-LEAN-e11-crossy.md`;
- der Auftrag und mein Bericht `opus-lean-e11-sieben.md`;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–5 (§§4–5 für den nächsten Schritt);
- aus `paket-e11-rahmen/E11Rahmen.lean` die Definitionen und Sätze `IsFrame`, `aT`, `SF`, `aVec_eq`, `inv_formula_SF`, `exists_R`, `aT_mul_mem`, `frame_normal_identity`, `nMap`, `nMap_injOn`, `finrank_Z4F`, `a_on_Y_frame`, `e11_k10_sharp_frame`, `e11_k11_of_crossY_frame`, `e11_k11_of_crossY_noProfile`; `paket-e11-sieben/E11Sieben.lean` ganz; aus `paket-e11-k-zehn/E11KZehn.lean` `CrossY`, `map_cross_eq`; aus `paket-e11/MovingSpaces.lean` `mulP1`, `Hsp`, `lin`, `Tsp`, `mem_Tsp`, `map_lin`, `finrank_map_add_inf_ker`; aus `paket-e11-bruecke` `cross`, `cross_apply`, `e11_data`; aus `SlopeGrowth` `degree_one_independent`;
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).
