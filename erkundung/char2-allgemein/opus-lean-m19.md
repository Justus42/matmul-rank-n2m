Außerhalb der Stufen, ungeprüft, kein Status.

# R_F₂(⟨3,2,19⟩) ≥ 94 in Lean: Schritte 1, 2 und 4; Schritt 3 offen

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m19.md`, Auftragsnummer `opus-lean-m19`.
- **Lesestand:** `main` bei `b762bdb` (Merge von #1989). Das ist der erste Commit auf `main` mit der Auftragsdatei; sie kam mit `4444cf9`. Gearbeitet habe ich an `b762bdb`. Vor dem Bericht habe ich gegen `origin/main` bei `9bc23b4` verglichen. `git diff b762bdb 9bc23b4` ändert unter `lean/`, `.github/`, `erkundung/char2-allgemein/lean/` und `versuche/` nur `paket-e11-rang-drei` und `versuche/V-E11F-LEAN-e11-festigkeit.md`. Dieses Paket berührt keine der beiden Stellen. Dots Kurzbeweis `chatgpt-m19-bildrang-kurzbeweis.md` liegt erst auf `9bc23b4`; ich habe ihn dort gelesen (`git show origin/main:…`).
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Fünf Rechenblöcke, jeder unter 30 Minuten:
  1. Toolchain, Mathlib-Cache und Bau von `paket-lemma-f` und `paket-kopplungspreis` in einer Arbeitskopie;
  2. `BinaryNormalSyzygy` und `BinaryFrameKappa`;
  3. `BinaryCouplingPlus`;
  4. `BinaryProfileM19` und `BinaryFanoImageRank`;
  5. der nachgestellte Workflow-Lauf.
- **Belegarten:**
  - *hergeleitet*: eigener Beweis in diesem Paket, in Lean ausgeführt;
  - *nachgerechnet*: eine fremde Herleitung (Dot), die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz des Hauptbaums, von `paket-lemma-f` oder `paket-kopplungspreis`, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions läuft mit dem Pull Request an.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, die Liste unter `versuche/` mit `V-KP-LEAN-kopplungspreis.md`. Zu m = 19 in Lean steht dort nichts.
  - Prosa: `chatgpt-f2-kopplungspreis-44-9.md` (ganz), `chatgpt-m19-f2-kopplungspreis-abschluss.md` (ganz), `chatgpt-m19-bildrang-kurzbeweis.md` (ganz), `opus-gegenlesung-kopplungspreis.md`, `opus-gegenlesung-m19-abschluss.md`, `opus-lean-kopplungspreis.md`.
  - Lean: `paket-lemma-f/` und `paket-kopplungspreis/` ganz, dazu Ausschnitte des Hauptbaums: `SlopeDimensions.lean`, `SlopeErrorSpace.lean` (`g`, `d`), `SlopePairSpace.lean` (`uS`, `qOm`, `uS_add_nu_le`, `qOm_le`), `SlopeQuadratic.lean` (`nu`, `uOnH`), `R328*` (`Usp`, `piN`, `piNl`, `lVec`, `cLam`), `K327Decomp.lean` (`decomp_gen`, `decomp_finrank_Kprime`), `FamBasics.lean` (`scaled_basics_gen`), `Basic.lean` (`tensorRank_attained`).

## Kurzantwort

1. **Der Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` steht nicht.** Es fehlt Schritt 3, die straffe Lage. §6 sagt genau, was dafür noch zu bauen ist.
2. **Schritt 1 steht** (nachgerechnet, mit einer Abweichung bei (K+)). (NS), (K+), d > 0 ⇒ m ≥ 9k + 2, die Schranke (B) und 44m + 2 ≤ 9R ab m = 20 bauen ohne `sorry`. Dieser Teil hängt nicht von den Schritten 2–4 ab.
   - Über `ZMod 2`: `lower_bound_B_zmod_two` und `lower_bound_slope_44_9_add_two_zmod_two`.
   - (B) gilt in Lean für jedes m, auch m = 0.
3. **Schritt 2 steht** (nachgerechnet). `profile_m19`: Jedes binäre Verfahren für ⟨3,2,19⟩ mit höchstens 93 Produkten gibt einen bewegten Rahmen der Länge genau 93 mit (k, g, d, e, h*, n) = (2, 0, 0, 0, 3, 6) und dim S = 36.
4. **Schritt 4 steht als eigenständige endliche Aussage** (nachgerechnet nach Dots Kurzbeweis). `image_rank_le`: Für ein lokal erzeugtes Quadrikbild mit gemischtem Rang drei gilt ∑_{N≠0} dim E_N ≤ 4j − 4. `image_rank_six` gibt daraus ≤ 20 im Sechsermodell.
   - Die Datei hängt nur an Mathlib.
   - Sie verwendet keine Aufzählung und keine Bahnzertifikate; `decide` braucht sie nur für Aussagen über F₂³.
   - Dots Kurzbeweis habe ich dabei Schritt für Schritt nachvollzogen. Ich habe keinen Fehler gefunden (§5).
5. **Achsen:** Alle 276 Sätze der zehn gebauten Module hängen nur an `propext`, `Classical.choice` und `Quot.sound`.

## 1. Paket und Build

| Datei | Inhalt | Dots Schritt |
|---|---|---|
| `BinaryNormalSyzygy.lean` | (NS): `normal_syzygy`, mit `omega_pair_injective` und `kappa_injective` | 1, §3 |
| `BinaryFrameKappa.lean` | Kubikidentität a × a^[2] im binären Rahmen: `frame_kappa` | 1, §3 |
| `BinaryCouplingPlus.lean` | (K+) im Gleichheitsfall: `saturated_relKer_eq_bot`, mit `ns_vec`, `pi_on_omega`, `brentU_syz` | 1, §4 |
| `BinaryProfileM19.lean` | (K+) im Rahmen, Profil, (B), +2 ab m = 20, Profil bei m = 19 | 1, §5; 2 |
| `BinaryFanoImageRank.lean` | Bildrang ≤ 4j − 4 über F₂³ | 4 |

Alle Pfade liegen unter `erkundung/char2-allgemein/lean/paket-m19/`.

- **Modulliste:** `erkundung/char2-allgemein/lean/paket-m19-module.txt`, in Bauordnung. Die ersten fünf Zeilen bauen `paket-lemma-f` und `paket-kopplungspreis` unverändert mit.
- **Workflow:** In `.github/workflows/erkundung-n2n.yml` ist genau ein Matrixeintrag dazugekommen, `paket-m19` mit `listdir: char2-allgemein/lean`, dazu die zwei zugehörigen Pfade unter `pull_request` und unter `push`. Sonst ist nichts geändert.
- **Unter `lean/`** und in vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`).** Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` nachgestellt:
- `stage` in einer frischen Kopie des Arbeitsbaums: alle zehn Dateien `COPIED`. Die so entstandenen Dateien unter `lean/YangBounds/` stimmen Byte für Byte mit meiner Arbeitskopie überein.
- `lake build` der zehn Module in der Arbeitskopie: `Build completed successfully (18409 jobs)`.
- `sorry-check`: `SORRY-COUNT|0`.
- `gen-axioms`, `axiom-report`: 276 Sätze in 10 Modulen, keiner mit einem Axiom außer `propext`, `Classical.choice`, `Quot.sound`.
- Keine Warnung aus den fünf neuen Modulen.

**sha256:**

| Datei | sha256 |
|---|---|
| `BinaryNormalSyzygy.lean` | `0c3ba451820e80bc5b40199442bed5e63fc1ad9f24a650831248e74dc239fc70` |
| `BinaryFrameKappa.lean` | `1795a7ce02ac00c6bf1f14b3072964cf16dca14f22ea1042be1f7f49088f5022` |
| `BinaryCouplingPlus.lean` | `cf7b774da55269685117cce90e2beab0eb63ab31da98bf2f59f2714053dc6232` |
| `BinaryProfileM19.lean` | `1d890daf8d7b289cc7a2225885cc743e80aa7611bbe2cf7cced381647ad049c2` |
| `BinaryFanoImageRank.lean` | `dcbe98f4384e91f985e2ffd8feba9e47bdccf9d2a38a89e4f75d54a9899203dc` |
| `paket-m19-module.txt` | `9fc09541d77df91a5327368f3473ee49f54c76020a56ce6aa829fdc57c3addce` |

Maßgeblich ist der Lauf in Actions (Protokoll §5.1.4).

## 2. Schritt 1: (NS) und (K+)

Namensraum `YangBounds.Slope.Binary`. `K` ist ein Körper, `M : BilinearAlgorithm K 3 2 m r`; `relSum`, `relKer`, `frobRel`, `ellV`, `FrobY` stammen aus `paket-kopplungspreis` (übernommen). ℛ ist dort mit den geänderten Werten ℓ = C·a gebildet (`opus-lean-kopplungspreis.md` §5).

### 2.1 (NS), Dot §3 (nachgerechnet)

```lean
def KappaRel (M : BilinearAlgorithm K 3 2 m r) (C A : Matrix (Fin 3) (Fin 3) K) : Prop :=
  ∀ t, ∃ ρ : K, ρ ≠ 0 ∧ ∀ i, ∑ k, A i k * kappaCubic (ellAt M C t) k = ρ * abCross M t i

theorem normal_syzygy (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hV0 : V0 M = ⊥) (hC : C.det ≠ 0) (hA : A.det ≠ 0) (hK : KappaRel M C A)
    (X : Fin 3 → Fin 3 → S8.f0N M)
    (hrow : ∀ i, relSum M C (X i) = 0)
    (hrel : ∑ i, ellV M C i * frobRel M C (X i) = 0) : X = 0
```

- `kappaCubic ℓ = (ℓ₁ℓ₂(ℓ₁+ℓ₂), ℓ₀ℓ₂(ℓ₀+ℓ₂), ℓ₀ℓ₁(ℓ₀+ℓ₁))` sind die drei Fano-Kubiken, `abCross M t = (ω₁₂, −c₂, c₁)` ist a × b an der Stelle t.
- Die Zeilen `X i` sind die Relationen D_l in Dots Matrixform: `X i j` ist Dots M_ij. `hrow` sagt Ma = 0, `hrel` ist die angenommene Relation ∑ ℓ_i Q(R_i) = 0.
- Der Beweis folgt Dot: P = 0 formal über `kappa_injective` (Auswertung der drei Fano-Kubiken mit H-Koeffizienten ist injektiv, weil Θ∘Δ injektiv ist und s = 0); Koeffizientenvergleich gibt M symmetrisch; aᵀMa = ∑ a_i² M_ii = 0 und Lemma F (`FrobWitness`) geben M_ii = 0; z = (M₁₂, M₀₂, M₀₁) erfüllt a × z = 0, also z = f a mit f ∈ W = V0 = ⊥.
- `kappa_injective` benutzt `omega_pair_injective`: Aus c₁x₀ + c₂x₁ + ω₁₂x₂ = 0 mit x ∈ H³ folgt x = 0. Grundlage sind `decomp_gen` (Θ-Form und Injektivität auf J³₀) und `delta_props` (übernommen, Hauptbaum).

```lean
theorem frame_kappa (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) :
    ∃ C A : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 ∧ A.det ≠ 0 ∧ FrobY M C ∧ KappaRel M C A
```

- Hier ist `F = RatFunc k`. Das ist Dots Identität a × a^[2] = v₀v₁(v₀+v₁)λ⁻³ (A_{·0} × A_{·1}) im binären Rahmen, mit C = adj(Sᵀ) und A = adj(Sᵀ)ᵀ.
- Hilfssätze: `cr_mulVec` ((Nv) × (Nw) = adj(N)ᵀ (v × w)), `kappa_binary` (κ(L) = g₀g₁(g₀+g₁) · E₀ × E₁ in Charakteristik 2).
- Der Teil `FrobY` ist der Beweis von `frobY_of_moves` (übernommen, `paket-kopplungspreis`), hier für dasselbe C wiederholt.

### 2.2 (K+), Dot §4 (hergeleitet; Abweichung vom Prosaweg)

```lean
theorem saturated_relKer_eq_bot (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hV0 : V0 M = ⊥) (hC : C.det ≠ 0) (hA : A.det ≠ 0) (hY : FrobY M C) (hK : KappaRel M C A)
    (hg : g M = 0) (hsat : finrank K (relKer M C) = Brent.uS M)
    (hnu0 : Brent.nu M (direction 0) = 0) (hnu1 : Brent.nu M (direction 1) = 0) :
    relKer M C = ⊥
```

**Abweichung.** Dot arbeitet mit dΩ und der Identität dim M_{Y,0} = g + dΩ + q − u. Beides gibt es in Lean nicht. Ich gehe ohne dΩ:
- Im Gleichheitsfall ρ_H = d + q liefert die Kette ρ_H ≤ u_S ≤ u_S + ν(λ) ≤ d + q (`uS_add_nu_le`, übernommen) für beide Koordinatenrichtungen λ zugleich ρ_H = u_S und ν(λ) = 0.
- ρ_H = u_S heißt Q(ℛ) = U_S (`frobRel_onto`); g = 0 heißt S = K′, also U = U_S (`Usp_le_USp`).
- ν(λ) = 0 heißt: Die Richtungsfehler U_λ(h) verschwinden auf Y (`uOnH_Y_of_nu`). Das ersetzt Dots M_{Y,0} = 0.

**Fehlertripel.** Dots E(h) und E′(h) sind die Brent-Fehler dreier Koszul-Syzygien von h ∈ H:
- s₀ = (0, −a₂h, a₁h), s₁ = (a₂h, 0, −h), s₂ = (−a₁h, h, 0) in J³₀ (`syzA`).
- `brentU_syz`: E₀ = a₂U₀ − a₁U₁, E₁ = U₁, E₂ = −U₀. Also verschwinden sie auf Y. `errors_mem_Usp` legt E und E′ in U = Q(ℛ).
- `a_dot_E`, `a_dot_E'`: a·E = 0 und a·E′ + b·E = 0.
- `ns_vec` (aus (NS)): erst E = 0, dann E′ = 0.
- `pi_on_omega`: Auf Ω folgt π(a_i h) = −b_i h. Auf eine Relation R ∈ ℛ angewandt, gibt das Θ(CᵀR) = 0 mit CᵀR ∈ J³₀, gegen die Injektivität von Θ (`decomp_gen`, übernommen).

### 2.3 (K+) im Rahmen, Profil, (B), +2 (nachgerechnet)

```lean
theorem coupling_plus_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) :
    ∃ ρH : ℕ, 3 * n M ≤ (m : ℤ) + ρH ∧
      (∀ i : Fin 2, (ρH : ℤ) + Brent.nu M (direction i) ≤ d M + Brent.qOm M) ∧
      (g M = 0 → 0 < ρH → (ρH : ℤ) < d M + Brent.qOm M)
```

Das ist (K) zusammen mit (K+): `three_n_le_m_add_relKer` und `frobRel_injective` (übernommen, `paket-kopplungspreis`), `relKer_le_uS` (hergeleitet), `frame_kappa`, `saturated_relKer_eq_bot`.

```lean
theorem binary_profile (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ r' ≤ r, ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r'),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      n M = 3 * (5 * (m : ℤ) - r') + g M + d M + e M ∧
      (m : ℤ) - 8 * (5 * (m : ℤ) - r') = 2 * g M + 3 * d M + 3 * e M + hStar M ∧
      0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧ 0 ≤ hStar M ∧
      (0 < d M → 9 * (5 * (m : ℤ) - r') + 2 ≤ m) ∧
      (d M = 0 → 19 * (5 * (m : ℤ) - r') + 7 * g M + 6 * e M ≤ 2 * m)
```

- k = 5m − r′, mit der Rahmenlänge r′ ≤ r. Die beiden Identitäten sind Dots (1), aus DIM1/DIM2 (`slope_dimension_identities`, übernommen) mit s = 0, wobei s = 0 aus V0 = ⊥ folgt.
- d > 0 ⇒ 9k + 2 ≤ m ist Dots §5, mit den drei Fällen (g = 0, ρ_H > 0), (g = 0, ρ_H = 0) und g > 0.
- d = 0 ⇒ 19k + 7g + 6e ≤ 2m kommt aus `six_n_le_S` (übernommen, `paket-lemma-f`) und dim S = 2m − k − g.

```lean
theorem binary_bound_B (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    19 * (5 * (m : ℤ) - r) ≤ 2 * m ∨ 9 * (5 * (m : ℤ) - r) + 2 ≤ m

theorem lower_bound_B_zmod_two (m : ℕ) :
    5 * (m : ℤ) ≤ YangBounds.tensorRank (ZMod 2) 3 2 m +
      max (2 * (m : ℤ) / 19) (((m : ℤ) - 2) / 9)

theorem lower_bound_slope_44_9_add_two_zmod_two {m : ℕ} (hm : 20 ≤ m) :
    44 * m + 2 ≤ 9 * YangBounds.tensorRank (ZMod 2) 3 2 m
```

- `/` ist die ganzzahlige Division auf ℤ. Für den Divisor 19 bzw. 9 ist sie die untere Gaußklammer, auch bei negativem m − 2.
- Dazu dieselben Aussagen für ein einzelnes Verfahren: `bound_B_zmod_two` und `slope_44_9_add_two_zmod_two`.

## 3. Schritt 2: das Profil bei m = 19 (nachgerechnet)

```lean
theorem profile_m19 (hTwo : (2 : K) = 0) {r : ℕ} (hr : r ≤ 93)
    (alg0 : BilinearAlgorithm K 3 2 19 r) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 19 93)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 19 93),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 3 ∧ n M = 6 ∧
      finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) = 36
```

- d > 0 gäbe 9k + 2 ≤ 19, also k ≤ 1 und r′ ≥ 94 > 93. Also d = 0.
- Dann 19k + 7g + 6e ≤ 38. Zusammen mit r′ ≤ 93 folgt k = 2, r′ = 93 und g = e = 0.
- Mit (1) folgen n = 6 und h* = 3, mit `decomp_finrank_Kprime` (übernommen) dim S = 93 − 57 = 36.
- Die Länge des Rahmens ist damit genau 93; ein kürzerer Rahmen ist durch dieselbe Arithmetik ausgeschlossen. Einen eigenen Verweis auf 44m + 1 ≤ 9r braucht der Satz nicht.
- Kein Rangwert kleinerer Breite wird benutzt.

## 4. Schritt 4: Bildrang ≤ 4j − 4 (nachgerechnet nach Dots Kurzbeweis)

Namensraum `YangBounds.Slope.Binary.Fano`, `V3 = Fin 3 → ZMod 2`. Die Datei hängt nur an Mathlib und an keinem Verfahren.

**Formulierung.** Eine binäre Vektorquadrik wird über ihre Wertetabelle U ↦ Q(U) angesprochen.
- `ev q` macht aus sechs Koeffizientenvektoren die Wertetabelle. `ev_zero` und `ev_parity` (Fano-Parität (1): ∑_U Q(U) = 0) sind die beiden Eigenschaften, die der Beweis braucht.
- Die Daten sind eine an das Bild angepasste Basis `v : Fin j → V3 → V3` mit einer Zuordnung `p : Fin j → Option V3`. Dabei heißt `some P`: lokale Quadrik mit Parallelitätsfehler nur bei P; `none` heißt: Wandquadrik Q_*, bis auf Eichung.

```lean
structure LocalImage : Prop where
  zero : ∀ i, v i 0 = 0
  parity : ∀ i, ∑ U, v i U = 0
  loc : ∀ i P, p i = some P → P ≠ 0 ∧ ∀ U, U ≠ P → cross U (v i U) = 0
  wall : ∀ i, p i = none → ∃ lam : V3, ∀ U, v i U = (1 + dot lam U) • U
  indep : ∀ P, LinearIndependent (ZMod 2) (fun i : {i // p i = some P} => cross P (v i P))
  wall_unique : ∀ i i', p i = none → p i' = none → i = i'

def E (N : V3) : Submodule (ZMod 2) (Fin j → ZMod 2) where
  carrier := {η | ∃ lam : V3, ∀ U, dot N U = 0 → ∑ i, η i • v i U = dot lam U • U}

theorem image_rank_le (h : LocalImage v p)
    (hmix : Submodule.span (ZMod 2) (Set.range fun i => ∑ U, cross U (v i U)) = ⊤) :
    ∑ N ∈ nz, finrank (ZMod 2) (E v N) ≤ 4 * j - 4

theorem image_rank_six (h : LocalImage v p)
    (hmix : Submodule.span (ZMod 2) (Set.range fun i => ∑ U, cross U (v i U)) = ⊤)
    (hj : j ≤ 6) :
    ∑ N ∈ nz, finrank (ZMod 2) (E v N) + 3 * (6 - j) ≤ 20
```

- `nz` sind die sieben Normalen N ≠ 0. `E v N` ist Dots E_N, punktweise auf den drei Punkten der Geraden N^⊥ geschrieben.
- Punktweise und formal fallen hier zusammen (hergeleitet, nicht in Lean). Eine binäre Quadrik in zwei Variablen hat drei Koeffizienten, und ihre Werte an (1,0), (0,1), (1,1) bestimmen sie. Für die obere Schranke reicht ohnehin „formal ⇒ punktweise“, und das ist bloßes Einsetzen.
- `hmix` ist der gemischte Rang drei: Nach Dot ist der Koeffizient von X₀X₁X₂ des Kreuzkubiks X × Q(X) gleich ∑_U U × Q(U).

**Beweisgang, Lemma für Lemma wie bei Dot:**

| Lean | Dot | Inhalt |
|---|---|---|
| `ev_parity` | (1) | Wertesumme jeder Quadrik ist 0 |
| `E_eq_zero_of_not_avail` | §2 | Liegt der Punkt einer lokalen Quadrik auf der Geraden, ist ihre Koordinate in E_N null (lokale Unabhängigkeit) |
| `tau_restr_E` | (2), Richtung ⇒ | Auf E_N verschwindet die Geradensumme σ_N |
| `finrank_E_add` | (3), je Gerade | dim E_N + [N aktiv] ≤ #verfügbar |
| `count_avail`, `sum_avail` | (3), Summe | ∑_N #verfügbar = 4j + 3w, w die Zahl der Wandquadriken |
| `active_of_wall`, `line_sum_wall` | §2, e = 1 | Mit Wand sind alle sieben Geraden aktiv |
| `lineVal_local` | (4), (5) | σ_N(Q_i) = ∑_{U≠P} f_i(U) + N·Q_i(P) für N·P = 1 |
| `two_normals` | (6) | Genau zwei Normalen N mit N·P = 1 und σ_N = 1; ihre Summe ist P × Q_i(P) |
| `pair_lemma` | §3, Paarsummen | Die Paarsummen von höchstens drei Vektoren liegen in einer Ebene |
| `four_active` | §3 | Ohne Wand und mit gemischtem Rang drei: mindestens vier aktive Geraden |

- `decide` braucht die Datei nur für Aussagen über F₂³ mit höchstens drei Vektorvariablen, zum Beispiel `two_normals`, `pair_lemma` und die Zählungen 4 und 7. Eine Aufzählung von Bildräumen oder Bahnen gibt es nicht.
- **Nachgerechnet (Python, unabhängig vom Lean-Beweis):** 4 000 zufällige angepasste Basen aus allen 2¹⁸ Quadriken. Lokale Vertreter: 48 je Punkt (6 Klassen zu 8 Eichungen), Wandvertreter: 8. In den 2 650 Fällen mit gemischtem Rang drei ist ∑ dim E_N ≤ 4j − 4, und die Schranke wird erreicht. Das Skript liegt nicht im Repo; es dient nur als Kontrolle.

**Was in `image_rank_six` übernommen ist.** Die Formel „Rang des Sechsermodells = Bildrang + 3(6 − j)“ (Abschluss §3, gegengelesen in `opus-gegenlesung-m19-abschluss.md` 1.4) und „Rang der augmentierten Zeilen ≤ ∑ dim E_N“ (Kurzbeweis §2) stehen nicht in Lean. `image_rank_six` ist nur die Arithmetik 4j − 4 + 3(6 − j) ≤ 20. Beide Formeln gehören zu Schritt 3 (§6).

## 5. Beobachtungen zu Dots Kurzbeweis

Ich habe den Kurzbeweis beim Formalisieren Schritt für Schritt nachvollzogen. Einen Fehler habe ich nicht gefunden. Im Einzelnen:

1. **(2) und die formale Identität.** Die Herleitung trägt. Für E_N braucht man nur die Richtung „formal ⇒ σ_N = 0“, und die gilt auch ohne Parallelität: Wendet man den Koeffizienten an U auf beide Seiten an, gibt das ∑ η_i f_i(U) = ℓ(U). Die Summe über die Gerade ist 0, weil ℓ linear ist.
2. **Lokale Unabhängigkeit.** Dots „erzwingt η_i = 0“ braucht genau die Unabhängigkeit der ε_P-Werte der an P gebundenen Basisquadriken. Die Wandquadrik und die Quadriken anderer Punkte sind an P parallel. In Lean ist das die Voraussetzung `indep`.
3. **(5).** In Lean setze ich f(0) = 0 und nehme den Nullpunkt in die Geradensumme auf. Damit wird der Indikator von N·U = 0 überall gleich 1 + N·U, und (5) folgt aus (4) ohne Randfall.
4. **(6).** Die Aussage „genau zwei der vier Normalen“ prüft `two_normals` über alle P, u und Konstanten c. Ist P × u ≠ 0, dann gilt u ∉ {0, P}; deshalb ist der affine Funktional auf der Ebene N·P = 1 nicht konstant.
5. **Paarsummen-Lemma.** Es trägt. In Lean geht es über eine Fallunterscheidung nach |S| ∈ {0, 1, 2, 3} und einen `decide`-Satz für drei Vektoren.
6. **Was der Kurzbeweis voraussetzt und Lean nicht zeigt:**
   - die Bildraumreduktion auf eine angepasste Basis aus B ∩ W_P (Dots §1, letzter Absatz). Sie stützt sich auf W₀ = ⟨Q_*⟩ und W_P/W₀ ≅ P^⊥. Die Python-Kontrolle bestätigt die Zahlen (eine Wandklasse, sechs lokale Klassen je Punkt).
   - `wall_unique`. Es entspricht dim B = j: Zwei Wandquadriken wären modulo Eichung abhängig. Ohne diese Voraussetzung wäre die Aussage falsch: Mit zwei Wänden und drei lokalen Quadriken ergibt dieselbe, dort exakte Rechnung 4j − 1.

## 6. Was fehlt: Schritt 3 und der Endsatz

Der Endsatz braucht noch einen Satz der Form

```lean
theorem no_tight_m19 (hTwo : (2 : K) = 0) (alg : BilinearAlgorithm (RatFunc K) 3 2 19 93)
    (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 19 93) (hb : BinaryFrame alg)
    (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hV0 : V0 M = ⊥)
    (hg : g M = 0) (hd : d M = 0) (he : e M = 0) (hh : hStar M = 3) (hn : n M = 6) : False
```

Danach ist der Endsatz kurz: Aus `profile_m19`, `no_tight_m19`, `binaryCoeffs_zmod_two` und `tensorRank_attained` folgt, dass kein Verfahren der Länge ≤ 93 existiert, also `94 ≤ tensorRank (ZMod 2) 3 2 19`.

Für `no_tight_m19` fehlen, in dieser Reihenfolge:
1. **Dimensionsanschluss** (Abschluss §2.1). Bei d = 0 ist die quadratische Auswertung HP₂ → S bijektiv. Der Beweis von `six_n_le_S` (`paket-lemma-f`) zeigt die Injektivität über `DEprime M = ⊥`, legt sie aber nicht als eigenen Satz ab; das wäre der erste Baustein. Dazu kommen J = HP₁ ⊕ Fτ, |Ω| = dim J³₀ = 21 und C = S ⊕ Θ(J³₀). Θ-Injektivität und J³₀ stehen schon im Hauptbaum (`decomp_gen`).
2. **β-Erweiterung von `BinaryFrame`.** `BinaryFrame` hält bisher nur die binäre Struktur der α-Seite fest. Der Abstieg braucht auch die rechten Pfadabbildungen R_t binär. Das wäre in `binaryFrame_scaleAlg_changeBasis` mitzuführen, in einem neuen Modul, denn `paket-lemma-f` bleibt unverändert.
3. **Binärer Abstieg** (13.5 §2, Opus' Gegenlesung des Abstiegs, Punkte 1–4). Für die sechs binären Richtungen B_ν braucht man binäre Vektorquadriken Q_ν, die das lineare System auf Ω und Y lösen. Dazu kommen die Isomorphie des Systems zu J und die Eichungen Q_ν = Xℓ_ν ↔ HP₁. Das ist der größte Baustein. Er ist im Repo nirgends in Lean vorhanden.
4. **Punktkerne** (Abschluss §2.2). Aus der Y-Gleichung und der Kreuzung mit P folgen die Voraussetzungen `LocalImage` für das Bild η ↦ Q^η, gegebenenfalls mit Nullkoordinaten.
5. **Augmentierte Zeilen** (Abschluss §2.3). 18 Koszul-Erzeuger und drei τ-Lifts ergeben die Zeile (N⊗η ; bℓ(a) + bil(Q^η)(b,a)), und Θ-Injektivität verlangt Rang 21. Auf jeder Geraden sind die Zeilen Bilder einer linearen Abbildung auf E_N. Mit der Bildreduktion „+3(6 − j)“ und `image_rank_six` ergibt das höchstens 20.

Mein Eindruck: Die Bausteine 3 und 5 sind je mindestens so groß wie dieses ganze Paket. Im Rahmen dieses Auftrags habe ich sie nicht begonnen. Einen Grund, warum sie nicht gehen sollten, habe ich nicht gesehen.

## 7. Technisches

- **Entscheidbarkeit in endlichen Sätzen.** `decide` über `Fin 3 → ZMod 2` läuft schnell, wenn man ∀/∃ über V3 vorher auf Tripel in `ZMod 2` umschreibt (`forall_V3`, `exists_V3`). Summen und Mächtigkeiten über `Finset.univ : Finset V3` gehen auch direkt.
- **Instanzen.** Ein Prädikat wie `avail` sollte eine billige `Decidable`-Instanz über `match` bekommen, und in Beweisen mit diesem Prädikat sollte kein `classical` stehen. Sonst treffen zwei Instanzen aufeinander, und `rw`/`change` laufen in Heartbeat-Grenzen. `lineVal` ist `@[irreducible]`, damit `whnf` nicht die Summe über V3 auswertet.
- **Filter und `omega`.** `Finset.card_filter` erzeugt `filter (fun i => P i)`, ein eigener Satz liefert `filter P`. `omega` hält das für zwei Atome; eine `rfl`-Gleichung zwischen beiden hilft.
- **Surjektivität aus Dimension.** `injective_iff_surjective_of_finrank_eq_finrank` ließ sich in `frobRel_onto` nicht unifizieren. Es geht über `range = ⊤` mit `Submodule.eq_top_of_finrank_eq` und `LinearMap.finrank_range_of_inj`.
