Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-rahmenfrage: Die Rahmenfrage zu E₁₁ und die Kette im Rahmen `BinaryFrame`

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-rahmenfrage`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-rahmenfrage.md`.
- **Lesestand:** `16e2a5a` (Merge von Pull Request #1886). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält. Hinzugefügt wurde die Datei in `93a50ee` auf dem Zweig dieses Pull Requests.
- **Verbrauch:** acht von zehn Rechenblöcken, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`) und Mathlib-Cache;
  2. Bau der Kette bis `E11Crossy` (vierzehn Module);
  3. bis 7. Übersetzungsläufe von `E11Rahmen` bis zum fehlerfreien Bau;
  8. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Arithmetik in Lean mit `omega` oder `ring`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Antwort auf die Rahmenfrage

**Nein.** `NoProfile11 (ZMod 2) profileE11` lässt sich nicht auf den binären Rahmen mit `Moves` zurückführen, jedenfalls nicht als Beweisweg. E₁₁ ist damit nicht abgeschlossen. Drei Gründe:

1. **Der Körper passt nicht** (hergeleitet, Lean `not_idem_ratFunc`). Die Kette aus `paket-e11-kubik`, `paket-e11-k-zehn` und `paket-e11-crossy` setzt für den Körper `k` von `alg` die Hypothese `hbin : ∀ x : k, x * x = x` voraus. In `NoProfile11 (ZMod 2)` ist `alg` ein Algorithmus über `RatFunc (ZMod 2)`. Dort ist `hbin` falsch, schon für x = X. Kein Satz der Kette mit `hbin` ist also auf die Daten von `NoProfile11` anwendbar. Die Sätze über `ZMod 2` (`e11_cases_F2`, `e11_false_F2`) sprechen über Algorithmen über `ZMod 2`, nicht über `RatFunc (ZMod 2)`.
2. **Eine Zurückführung ist so stark wie die Aussage selbst** (hergeleitet, Lean `reduces_iff`). Eine Zurückführung, die jedem `BinaryFrame`-Datum mit Profil E₁₁ ein F₂-Datum mit `Moves`, `Scaled` und demselben Profil zuordnet, gibt es genau dann, wenn `NoProfile11 (ZMod 2) profileE11` gilt. Der Zielrahmen enthält nämlich kein E₁₁ (`e11_false_F2`, übernommen aus `paket-e11-crossy`). Wer die Zurückführung beweist, hat E₁₁ schon ausgeschlossen. Sie ist kein Umweg um die offene Aussage herum.
3. **Inhaltlich hat der Rahmen von `NoProfile11` mehr Punkte auf Y** (hergeleitet, Lean `a_on_Y_frame`). An einer Stelle t ∈ Y gilt a(t) = Sᵀu/(Sᵀu)₀ mit einem binären Vektor u ≠ 0 und (Sᵀu)₀ ≠ 0. Im F₂-Rahmen mit `Moves` ist S = 1, und nur die vier Punkte mit u₀ = 1 bleiben (`a_binary_on_Y`, übernommen). Im Rahmen von `NoProfile11` liegt S über `RatFunc (ZMod 2)`. Hat S die erste Spalte (1, X, X²), dann ist (Sᵀu)₀ = u₀ + u₁X + u₂X² ≠ 0 für alle sieben u ≠ 0, und es gibt sieben verschiedene Punkte (hergeleitet von Hand, nicht in Lean). Die Zählung von `paket-e11-crossy` gibt dann nur dim (HP₂)_Y ≤ 7 · 4 = 28 und keinen Widerspruch. Ob `Fam.frame_gen` in `binary_rest_profile_eleven` ein solches S liefert, habe ich nicht geprüft. `NoProfile11` quantifiziert ohnehin über alle `BinaryFrame`-Daten.

**Folge:** Die Kette ist auf den Rahmen mit `BinaryFrame` umgestellt, zuerst Teil (c) und `a_binary_on_Y` wie verlangt, dazu die Reduktion des Falls k = 10 auf `CrossY` (Abschnitt „Paket“). Offen bleibt `CrossY` im Fall (10, 18, 2) mit bis zu sieben Punkten und der Fall (11, 21).

## Kurzfassung der Umstellung

Grundidee (hergeleitet): Bei `BinaryFrame alg` mit Daten (c, S, T, ν) ist der Koeffizientenvektor der verschobenen ersten Spalte

  Aᵢ + zBᵢ = ν · Σₐ S_{ai} wₐ,  wₐ = Σ_b c_{ab} g_b,  g_b = T_{0b} + z T_{1b},

und entsprechend Bᵢ = ν · Σₐ S_{ai} qₐ mit qₐ = Σ_b c_{ab} T_{1b}. Mit ℓ = Σₐ S_{a0} wₐ und den **Rahmenkoordinaten** ã = w/ℓ, b̃ = q/ℓ gilt a = Sᵀã und b = Sᵀb̃ (`aVec_eq`, `bVec_eq`). Weil S konstant ist, gilt auch ã = R·a mit R = (Sᵀ)⁻¹ (`exists_R`). Daher erzeugen ã und a dieselben Räume X·Pᵢ (`aT_mul_mem`). In diesen Koordinaten tritt eine Normalenidentität an die Stelle der binären:

  κ · ℓ⁻¹ (ã × b̃) = det T · (ã × ã^[2]),  κ = g₀ g₁ (g₁ − g₀) ≠ 0  (`frame_normal_identity`).

Bei T = 1 ist κ = z(1 + z), und die Identität wird die von `E11Kubik.normal_cubic_identity` (dort mit λ⁻¹ statt ℓ⁻¹). Kern ist eine Ringidentität mit c² = c und 2 = 0 (`frame_pair`, nachgerechnet mit `linear_combination` und `ring`).

Die neue Normalenabbildung h ↦ Σ ℓ⁻¹(ã × b̃)ᵢ hᵢ hat ihr Bild `Z4F` von H³ in HP₃ (`Z4F_le_HP3`), es verschwindet auf Y (`Z4F_le_ker`) und hat Dimension 3 · dim H = 12 (`finrank_Z4F`). Die Injektivität kommt ohne neue Rechnung: Nach dem Spatprodukt (`triple_transform`) ist Σ(ã × b̃)ᵢhᵢ = det(S)⁻¹ · Σ(a × b)ᵢ(Sᵀh)ᵢ. Dann greift `E11Kubik.normalMap_injOn` (übernommen) für Sᵀh ∈ H³. Damit läuft Teil (c) wörtlich wie in `E11Kubik.part_c` (`part_c_frame`).

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-rahmen/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-rahmen-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Rahmen.lean` | Rahmenfrage (`not_idem_ratFunc`, `reduces_iff`), Rahmenkoordinaten, Normalenidentität, Teil (c), zwei Fälle, Gleichheitsfall k = 10, k = 10 bis auf `CrossY`, a auf Y | `YangBounds.E11Crossy` | 794 |

Die Bauliste nennt fünfzehn Dateien. Vierzehn davon sind unveränderte Dateien vorhandener Pakete:
- `paket-e11`: `MovingSpaces`, `MovingFormal`, `MovingBudget`;
- `paket-lemma-f`: `BinaryLemmaF`, `BinaryFrameBridge`, `BinaryZeroD`;
- `paket-kubik`: `BinaryKubik`;
- `paket-f2-rest`: `BinaryRestProfiles`;
- `paket-m11`: `M11Reduce`;
- `paket-e11-bruecke`: `E11Cubic`, `E11Bridge`;
- `paket-e11-kubik`: `E11Kubik`;
- `paket-e11-k-zehn`: `E11KZehn`;
- `paket-e11-crossy`: `E11Crossy`.

Neu ist nur `E11Rahmen.lean`.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-rahmen` (Liste `char2-allgemein/lean`), dazu der Name in der Paketliste der Matrix. Außerdem die Pfade `erkundung/char2-allgemein/lean/paket-e11-rahmen-module.txt` und `erkundung/char2-allgemein/lean/paket-e11-rahmen/**`, je unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: fünfzehn Dateien kopiert.
- `lake build` der fünfzehn Module: „Build completed successfully (18431 jobs)“. `E11Rahmen` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die fünfzehn Module: `AXIOM-SUMMARY|theorems=684|nonstandard=0`. Auf `E11Rahmen` entfallen 70 Sätze, mitgezählt die automatisch erzeugten Hilfssätze. Jeder hängt nur an einer Teilmenge von `propext`, `Classical.choice` und `Quot.sound`. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11Rahmen`. `F` = `RatFunc k`, `ι` = `algebraMap k F`. `hP` steht für die Profilhypothese `(Slope.v M, …, Slope.s M) = Slope.Binary.profileE11`. `HP₁ᴱ`, `HP₂ᴱ`, `HP₃ᴱ` sind die Iterierten von `mulP1 (aVec M)` auf `Hsp (aVec M) (Jspace M)`, wie in `E11Kubik`.

### Rahmenfrage

```lean
theorem not_idem_ratFunc (k : Type u) [Field k] : ¬ ∀ x : RatFunc k, x * x = x

def ReducesToBinary : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54),
    Slope.Binary.BinaryFrame alg → Slope.Moves alg M → Scaled M → FiberProp M →
    (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11 →
    ∃ (alg₀ : BilinearAlgorithm (ZMod 2) 3 2 11 54)
      (M₀ : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54),
      Slope.Moves alg₀ M₀ ∧ Scaled M₀ ∧
        (Slope.v M₀, Slope.g M₀, Slope.d M₀, Slope.e M₀, Slope.hStar M₀, Slope.n M₀,
          Slope.s M₀) = Slope.Binary.profileE11

theorem reduces_iff :
    ReducesToBinary ↔ Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11
```

### Rahmenkoordinaten (allgemein: `alg : BilinearAlgorithm k 3 2 m r`)

```lean
def IsFrame (alg) (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) (ν : Fin r → k) : Prop :=
  (∀ t a b, c t a b * c t a b = c t a b) ∧ S.det ≠ 0 ∧ T.det ≠ 0 ∧
    ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b
theorem binaryFrame_iff : Slope.Binary.BinaryFrame alg ↔ ∃ c S T ν, IsFrame alg c S T ν

-- wv c T a t = Σ_b ι(c t a b) * gRow T b,  qv c T a t = Σ_b ι(c t a b) * ι(T 1 b),
-- ell c S T t = Σ_a ι(S a 0) * wv c T a t,  aT = wv/ell,  bT = qv/ell,
-- kap T = gRow T 0 * gRow T 1 * (gRow T 1 - gRow T 0).

theorem aVec_eq (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (i : Fin 3) (t : Fin r) :
    aVec M i t = ∑ a, ι (S a i) * aT c S T a t
theorem bVec_eq (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (i : Fin 3) (t : Fin r) :
    bVec M i t = ∑ a, ι (S a i) * bT c S T a t
theorem exists_R (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) :
    ∃ R : Matrix (Fin 3) (Fin 3) F,
      (∀ a t, aT c S T a t = ∑ i, R a i * aVec M i t) ∧
        ∀ a t, bT c S T a t = ∑ i, R a i * bVec M i t
theorem aT_mul_mem (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    {X : Submodule F (Fin r → F)} {v : Fin r → F} (hv : v ∈ X) (a : Fin 3) :
    aT c S T a * v ∈ mulP1 (aVec M) X
theorem kap_ne_zero (hT : T.det ≠ 0) : kap T ≠ 0
theorem frame_normal_identity (h2 : (2 : k) = 0) (hF : IsFrame alg c S T ν) (i : Fin 3) :
    kap T • (ellInv c S T * cross F (aT c S T) (bT c S T) i) =
      ι T.det • cross F (aT c S T) (E11Kubik.sq (aT c S T)) i
theorem Z4F_le_HP3 (h2 : (2 : k) = 0) (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) :
    Z4F M c S T ≤ HP (aVec M) (Hsp (aVec M) (Jspace M)) 3
theorem Z4F_le_ker (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M) :
    Z4F M c S T ≤ LinearMap.ker (onSet (Yset M))
theorem finrank_Z4F (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥)
    [FiniteDimensional F (Hsp (aVec M) (Jspace M))] :
    finrank F (Z4F M c S T) = 3 * finrank F (Hsp (aVec M) (Jspace M))

theorem a_on_Y_frame (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin r} (ht : t ∈ Yset M) :
    ∃ u : Fin 3 → k, (∀ a, u a * u a = u a) ∧ (∑ a, u a * S a 0) ≠ 0 ∧
      ∀ i, aVec M i t = ι (∑ a, u a * S a i) / ι (∑ a, u a * S a 0)
```

Hilfssätze ohne Rahmenbezug: `inv_formula`, `inv_formula_SF`, `triple_transform` (Spatprodukt unter x ↦ Pᵀx), `idem01`, `frame_pair` (Ringidentität der Normalen), `frame_minor` (w₁q₂ − w₂q₁ = det T · (c₁₀c₂₁ − c₁₁c₂₀)), `b_eq_on_Y`, `bT_on_Y`, `crossT_on_Y`, `nMap_injOn`.

### E₁₁ im Rahmen `BinaryFrame` (`alg : BilinearAlgorithm k 3 2 11 54`)

```lean
theorem part_c_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    finrank (RatFunc k) HP₂ᴱ + 12 ≤ finrank (RatFunc k) HP₃ᴱ + Slope.Brent.uDim M
theorem e11_cases_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    (finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21) ∨
      (finrank (RatFunc k) HP₁ᴱ = 10 ∧ finrank (RatFunc k) HP₂ᴱ = 18 ∧
        Slope.Brent.uDim M = 2)
theorem e11_k10_sharp_frame (h2 : (2 : k) = 0) (hF : IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) :
    finrank (RatFunc k) HP₃ᴱ = 28 ∧
      HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) = R328.Usp M ∧
      Z4F M c S T = HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ∧
      HP₂ᴱ.map (onSet (Yset M)) = HP₃ᴱ.map (onSet (Yset M)) ∧
      finrank (RatFunc k) (HP₂ᴱ.map (onSet (Yset M))) = 16
theorem crossU_of_crossY_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) (hY : E11KZehn.CrossY M) : E11KZehn.CrossU M
theorem e11_k11_of_syzU_frame   (h2) (hb) (hm) (hs) (hP) (hU : … → E11KZehn.SyzU M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21
theorem e11_k11_of_crossU_frame (h2) (hb) (hm) (hs) (hP) (hC : … → E11KZehn.CrossU M) : …
theorem e11_k11_of_crossY_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …)
    (hY : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → E11KZehn.CrossY M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21
```

### Die Daten von `NoProfile11 (ZMod 2) profileE11`

`alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54`, `M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54`, `F₂` = `RatFunc (RatFunc (ZMod 2))`.

```lean
theorem e11_cases_noProfile (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M)
    (hs : Scaled M) (hP : …) :
    (finrank F₂ HP₁ᴱ = 11 ∧ finrank F₂ HP₂ᴱ = 21) ∨
      (finrank F₂ HP₁ᴱ = 10 ∧ finrank F₂ HP₂ᴱ = 18 ∧ Slope.Brent.uDim M = 2)
theorem e11_k11_of_crossY_noProfile (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …)
    (hY : finrank F₂ HP₁ᴱ = 10 → finrank F₂ HP₂ᴱ = 18 → Slope.Brent.uDim M = 2 →
      E11KZehn.CrossY M) :
    finrank F₂ HP₁ᴱ = 11 ∧ finrank F₂ HP₂ᴱ = 21
```

## Welche Sätze im Rahmen von `NoProfile11` gelten

Maßstab (hergeleitet): Ein Satz „gilt im Rahmen von `NoProfile11`“, wenn er sich mit `k := RatFunc (ZMod 2)` und den Daten von `NoProfile11` (`BinaryFrame alg`, `Moves alg M`, `Scaled M`, `FiberProp M`, Profil E₁₁) anwenden lässt. Das ist so, wenn er für einen beliebigen Körper formuliert ist und weder `hbin` noch einen Algorithmus über `ZMod 2` verlangt. Die Einteilung beruht auf den Signaturen. In Lean instanziiert sind die Sätze, die `e11_cases_noProfile` und die `_frame`-Sätze benutzen: `e11_data`, `e11_cubic`, `profile_components`, `u_le_two`, `ker_onSet_Y_le`, `dim_add_le_of_restrict`, `restrict_eq_of_dim_eq`, `normalMap_injOn`, `normalMap_apply`, `k10_excluded`, `syzU_of_crossU`, `mem_HP1_of_cross`. Die übrigen Einträge „gilt“ sind nur nach der Signatur eingeordnet.

| Paket | gilt (ohne `hbin`, beliebiger Körper) | gilt nicht (nicht anwendbar) | Ersatz in `paket-e11-rahmen` |
|---|---|---|---|
| `paket-e11-bruecke` (`E11Cubic`) | alle: `cross`, `cross_apply`, `lin_cross`, `cross_mem_Tsp`, `cross_injective`, `finrank_cross_le`, `Tsp_mono`, `t_bounds`, `modVec`…, `rel2_eq_koszul`, `cubic_budget`, `exists_compl_in`, `cubic_budget_frame`, `budget_table_e11`; `binary_normal` als reine Ringidentität (ihre Hypothesen „p, q binär“ erfüllen die Koeffizienten von `alg` dort im Allgemeinen nicht) | – | `frame_pair` statt `binary_normal` |
| `paket-e11-bruecke` (`E11Bridge`) | alle: `subP1_eq`, `hsp_eq`, `f0N_eq`, `V0_eq`, `HP2_eq`, `J30_eq`, `Kprime_eq`, `Kpp_eq`, `mulP1_single_eq`, `k35a`, `profile_components`, `e11_data`, `e11_cubic`, `e11_frame_k11` | – | – |
| `paket-e11-kubik` | `dim_add_le_of_restrict`, `restrict_eq_of_dim_eq`, `sq`, `lamInv`, `z_mul_one_add_z_ne_zero`, `binary_pair`, `normal_component` (Ringidentitäten), `cross_ab_on_Y`, `theta_cross`, `normalMap`, `Z4`, `Z4_le_ker`, `normalMap_injOn`, `finrank_Z4`, `ker_onSet_Y_le`, `u_le_two` | `two_eq_zero_of_idem`, `normal_cubic_identity`, `Z4_le_HP3`, `part_c`, `e11_cases`, `e11_k10_sharp` (`hbin`); `zmod_two_idem`, `e11_cases_F2` (über `ZMod 2`) | `frame_normal_identity`, `Z4F_le_HP3`, `part_c_frame`, `e11_cases_frame`, `e11_k10_sharp_frame`, `e11_cases_noProfile` |
| `paket-e11-k-zehn` | `finrank_ker_cross_le`, `map_cross_eq`, `fst_Y_zero`, `pair_mem_U`, `SyzU`, `uOnH_e1`, `uOnH_e2`, `wOnH_e1`, `wOnH_e2`, `dir_pair_mem`, `errors_zero`, `c_ne_zero_on_Om`, `delta_zero_on_Om`, `relation_zero`, `ell_eq_zero`, `CrossU`, `syz_S_eq_cross`, `syzU_of_crossU`, `Tsp_le_HP1`, `mem_HP1_of_cross`, `CrossY`, `k10_excluded` | `idem_cases`, `a_binary_on_Y`, `crossU_of_crossY`, `e11_k11_of_syzU`, `e11_k11_of_crossU`, `e11_k11_of_crossY` (`hbin`) | `a_on_Y_frame`, `crossU_of_crossY_frame`, `e11_k11_of_syzU_frame`, `e11_k11_of_crossU_frame`, `e11_k11_of_crossY_frame`, `e11_k11_of_crossY_noProfile` |
| `paket-e11-crossy` | `Ypt`, `mem_Ypt`, `map_onSet_mulP1_le`, `map_onSet_HP2_le`, `Tsp_eq_bot_of_inj`, `finrank_HP2_Y_ge`; `onSet_Y_split` und `finrank_HP2_Y_le` gelten wie formuliert, ihre Hypothese „a auf Y binär“ ist dort aber nicht gegeben | `a12_binary_on_Y`, `finrank_HP2_Y_le_local`, `k10_false`, `crossY_k10`, `e11_k11`, `k11_false`, `e11_false` (`hbin`); `e11_false_F2` (über `ZMod 2`) | keiner. Die Fassung von `k10_false` oder `e11_false` für `BinaryFrame` wäre der offene Ausschluss selbst. |

Zu „gilt nicht“: Die Sätze sind nicht falsch, sondern ihre Hypothesen sind im Rahmen von `NoProfile11` nicht erfüllt. Ob ihre Schlüsse dort trotzdem gelten, habe ich nur für die ersetzten Sätze entschieden. Für `a_binary_on_Y` ist die Antwort nein, wenn S sieben Punkte erzeugt (Abschnitt „Antwort“, Punkt 3). Für `normal_cubic_identity` und `Z4_le_HP3` mit λ⁻¹ statt ℓ⁻¹ habe ich es nicht geprüft. Die beiden Faktoren unterscheiden sich um ν, das von Stelle zu Stelle wechselt.

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§2–3 und mein Bericht `opus-lean-e11-crossy.md`, Abschnitt „Nächster Schritt“.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Rahmenfrage (`opus-lean-e11-crossy.md`, Nächster Schritt 1) | `not_idem_ratFunc`, `reduces_iff`, `a_on_Y_frame` | hergeleitet. Die Antwort ist nein. Das Beispiel mit sieben Punkten (S mit erster Spalte (1, X, X²)) ist von Hand hergeleitet, nicht in Lean. |
| Astra §2 (c): λ⁻¹Z₄ ⊆ HP₃ über die binäre Normale | `frame_normal_identity`, `Z4F_le_HP3`, `Z4F_le_ker`, `finrank_Z4F`, `part_c_frame` | hergeleitet. Abweichung: ℓ⁻¹ statt λ⁻¹ (λ = ν·ℓ) und die Rahmenkoordinaten ã statt a. Die Arithmetik 34 + 33 usw. ist übernommen aus `e11_cubic`. |
| Astra §2 (e): zwei Fälle | `e11_cases_frame`, `e11_cases_noProfile` | hergeleitet, `u_le_two` und `e11_cubic` übernommen. |
| Astra §3, erster Absatz | `e11_k10_sharp_frame` | hergeleitet, wie `e11_k10_sharp` mit `Z4F`. |
| Astra §3, vierter Absatz bis Schritt 4 (ohne `CrossY`) | `crossU_of_crossY_frame`, `e11_k11_of_*_frame` | hergeleitet. Die Zwischenschritte `mem_HP1_of_cross`, `syzU_of_crossU`, `k10_excluded` sind übernommen aus `paket-e11-k-zehn`; sie brauchten kein `hbin`. |
| „a auf Y binär bis auf gemeinsamen Basiswechsel“ | `a_on_Y_frame` | hergeleitet. Weg: Auf Y ist ã × b̃ = 0, daraus verschwinden die 2×2-Minoren von c(t) (`frame_minor`), und in einer binären Matrix vom Rang eins sind alle von null verschiedenen Zeilen gleich (Fallunterscheidung über die Werte 0 und 1). |
| Astra §3, zweiter und dritter Absatz (`CrossY`) | – | offen. |
| Astra §§4–6 (Fall (11, 21)) | – | offen im Rahmen `BinaryFrame`. |

## Nächster Schritt (genau benannt)

1. **Punktzählung mit sieben Punkten.** `Ypt` durch die Stellenmengen Y_u = {t ∈ Y : a(t) = Sᵀu/(Sᵀu)₀} ersetzen, u ∈ F₂³ ∖ {0} mit (Sᵀu)₀ ≠ 0. `a_on_Y_frame` gibt die Zerlegung von Y. `E11Crossy.map_onSet_mulP1_le` gilt unverändert, weil a an jedem Punkt konstant ist. Ziel: dim (HP₂)_Y ≤ Σ_u dim H_{Y_u}. Das ist Astras Σ_P dim D_P.
2. **`CrossY` im Fall (10, 18, 2)** mit Astra §3, zweiter und dritter Absatz, mit bis zu sieben Punkten und Σ_P dim D_P = 16 (dim (HP₂)_Y = 16 steht in `e11_k10_sharp_frame`). Es lohnt sich, in den Koordinaten ã zu rechnen. Dort sind die Punkte auf Y binäre Vektoren bis auf Skalar, und die Räume X·Pᵢ sind dieselben (`aT_mul_mem`, `aVec_eq`). `Tsp_eq_bot_of_inj` gilt für die drei Punkte (1,0,0), (1,1,0), (1,0,1) in Koordinaten a. Für ã ist die Lage dieser Punkte neu zu prüfen.
3. Danach der Fall (11, 21), Astra §§4–6, mit Σ_P dim D_P = 20.

## Technisches

- Matrixinverse und Determinanten über `RatFunc k` nicht durch einen Hilfssatz mit `[Field L]` schicken. Die Instanzen `Field.toCommRing` und die direkt gesuchte `CommRing`-Instanz von `RatFunc` sind nur nach langem Entfalten gleich (`whnf`-Zeitüberschreitung). Abhilfe: den Hilfssatz über `F` selbst formulieren (`inv_formula_SF`) oder über `[CommRing R]` (`triple_transform`). Wo eine Matrix nur existieren muss, hilft `exists_R`.
- `ring` in `first | …` meiden. Es fällt auf `ring_nf` zurück, gelingt ohne zu schließen, und `first` versucht keine Alternative mehr. `ring1` nehmen.
- `ᵀ` und `*ᵥ` brauchen `open scoped Matrix`.
- `obtain ⟨…⟩ := hF` verbraucht `hF`. Wo `hF` später noch gebraucht wird, `hF.1`, `hF.2.2.1` nehmen.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-rahmen/E11Rahmen.lean`
- `erkundung/char2-allgemein/lean/paket-e11-rahmen-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11R-LEAN-e11-rahmen.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen die sechs `V-E11…`-Dateien (`V-E11-C12-pfadraeume.md`, `V-E11B-LEAN-e11-bruecke.md`, `V-E11C-LEAN-e11-crossy.md`, `V-E11K-LEAN-e11-kubik.md`, `V-E11L-LEAN-e11-raeume.md`, `V-E11Z-LEAN-e11-k-zehn.md`);
- der Auftrag und mein Bericht `opus-lean-e11-crossy.md`;
- `paket-m11/M11Reduce.lean` (`NoProfile11`, `profileE11`), `paket-lemma-f/BinaryFrameBridge.lean` (`BinaryFrame`, `gRow`, `lin_ne_zero`, `kappa_ne_zero`, `frobWitness_of_moves` bis zu den Formeln für `shearedA` und `Bcoeff`), `paket-e11-kubik/E11Kubik.lean` ganz, aus `paket-e11-k-zehn/E11KZehn.lean` die Signaturen sowie `a_binary_on_Y`, `crossU_of_crossY`, `k10_excluded` und die `e11_k11_of_*`-Sätze, aus `paket-e11-crossy/E11Crossy.lean` Kopf und Signaturen, aus `paket-e11-bruecke` die Signaturen, aus `paket-e11/MovingSpaces.lean` die Definitionen zu `mulP1`, `HP`, `Hsp`;
- im Hauptbaum `SlopeFrame.lean` (`Moves`, `shearedA`), `K327Defs.lean` (`Yset`, `Scaled`, `FiberProp`), `S4BedingterAusschluss.lean` (`aVec`, `bVec`);
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
