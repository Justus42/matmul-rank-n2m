Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 24: Fehlerkappe und Endsatz über jedem Körper

**übernommen (Quelle)** — Grundlagen:
- Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-24-endsatz.md`. Dazu die Nachricht von Justus in dieser Sitzung: Endsätze über jedem Körper ohne Fallunterscheidung in der Aussage; bei Lücke in (20) oder (21) aufhören; lokaler Bau genügt; keine Subagenten, keine Fremdmodelle.
- Zweig: `claude/endsatz-17967320472636` von `main` (`cd539108dfc55d191a3293f2e2b27458a2daba96`).
- Gelesen:
  - `CLAUDE.md`, `versuche/README.md` und die Liste unter `versuche/`. Keine Datei dort behandelt (20), (21) oder den Endsatz bei 2 = 0 in Lean.
  - RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §3.3;
  - `erkundung/char2-allgemein/opus-kette-63-13.md` §3.4 und §4;
  - `erkundung/steigung-150-31/lean/pruefung-paket-23.md` (vom Auftrag ausdrücklich erlaubt);
  - `paket-20/SlopeSixtyThree.lean`, `paket-20/SlopeSixtyThreeCharTwo.lean`, `paket-23/SlopeQuadraticReturn.lean` (eigene Datei aus der Vorsitzung), dazu die Köpfe der Pakete 21 und 22;
  - unter `lean/YangBounds/`: `GoodDirection`, `rank_EE_le`, `uOnH_pencil` (privat) in `SlopeQuadratic.lean`; `uOnH_lin`, `uOnHE_pencil` (öffentlich) in `SlopeSixteenCharTwo.lean`; `finrank_inf_ker_add`, `finrank_HE_add_bE` in `SlopeSixteen.lean`.
- Nicht geöffnet: die übrigen `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben. Mir wurde nichts eingeblendet, was offenzulegen wäre.

## Ergebnis

**hergeleitet (Prosa)** — Alle fünf Ziele sind in Lean umgesetzt. (20) und (21) schließen, die Abbruchregel kam nicht zur Anwendung:
- Die Datei baut lokal ohne `sorry`, ohne Fehler und ohne Warnung.
- Alle neuen Sätze hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.
- Die drei Endsätze gelten über jedem Körper. Ihre Aussagen haben keine Annahme an die Charakteristik. Die Fallunterscheidung 2 = 0 oder 2 ≠ 0 steht nur im Beweis von `slope_63_13_moving`.
- Die Instanzen über `ZMod 2` und `ZMod 3` bauen.
- RET-v folgt ohne den Summanden 2ν, wie in `pruefung-paket-23.md` gerechnet. Der Summand bleibt nur in der Aussage von `ret_v`, damit sie wörtlich zur Annahme von `weighted_Z63_two` passt.
- Ein Bau in GitHub Actions hat nicht stattgefunden, siehe „Offen“.

## Dateien

**übernommen (Quelle)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-24/`.

| Datei | Modul beim Bau | Zeilen | Inhalt |
|---|---|---|---|
| `SlopeSixtyThreeFinal.lean` | `YangBounds.SlopeSixtyThreeFinal` | 333 | Ziele 1 bis 5 |
| `bericht-24.md` | — | | dieser Bericht |

**übernommen (Quelle)** — Importe: `YangBounds.SlopeQuadraticReturn` (öffentlich, Paket 23) und `Mathlib.Algebra.Field.ZMod` (nicht öffentlich, nur für die Instanzen über `ZMod 2` und `ZMod 3`).

**übernommen (Quelle)** — Benutzt werden, alle öffentlich:
- aus Paket 23: `ret0_v`;
- aus Paket 21: `E0`, `E0V`, `D0`, `mem_D0`;
- aus Paket 20: `DEprime`, `mem_DEprime`, `DEprime_le_DE`, `exists_good_direction'`, `weighted_Z63_two`, `slope_63_13_moving_ne_two`;
- aus `lean/YangBounds/`:
  - `HE`, `psi`, `bE`, `uOnH`, `uOnHE`, `rE`, `EE`, `qY`, `nu`, `GoodDirection` (`SlopeQuadratic.lean`);
  - `uOnHE_pencil` (`SlopeSixteenCharTwo.lean`);
  - `finrank_inf_ker_add` (`SlopeSixteen.lean`);
  - `mem_DE` (`SlopeSixteenCharTwoClose.lean`);
  - `n`, `v` (`SlopeDimensions.lean`), `direction` (`SlopeErrorSpace.lean`);
  - `YangN3Teil3.finrank_map_add_finrank_inf_ker`;
  - für den Rahmenwechsel wie in Paket 20: `infinite_ratFunc`, `YangN3Teil2.removeZeroAlpha`, `removeZeroAlpha_alpha_ne_zero`, `removeZeroAlpha_length_le`, `Fam.frame_gen`, `exists_moving_frame`, `tensorRank_attained`, `tensorRank`.

**hergeleitet (Prosa)** — Private Hilfssätze brauchte ich nicht. Die Pencil-Formel u_{(1,t)} = u₁ + t·u₂ auf E gibt es öffentlich als `uOnHE_pencil` in `SlopeSixteenCharTwo.lean`. Es wurde nichts kopiert. Hinweis für die Portierung: Paket 20 kopiert dieselbe Formel als privates `uOnHE_pencil'` aus `SlopeQuadratic.lean`. Sie ließe sich dort durch das öffentliche `uOnHE_pencil` ersetzen. Das ist eine Änderung an Paket 20 und gehört nicht zu diesem Auftrag.

## Sätze mit Datei und Zeile

**übernommen (Quelle)** — Datei `SlopeSixtyThreeFinal.lean`. Namensraum `YangBounds.Slope.Brent`, die beiden letzten Endsätze in `YangBounds`.

| Ziel | Satz oder Definition | Zeile | Inhalt |
|---|---|---:|---|
| — | `pairH` | 45 | f ↦ (u₁f, u₂f) auf H |
| — | `pairSpace` | 49 | A₁₂ = {(u₁f, u₂f) : f ∈ E} |
| — | `aStar` | 53 | a_* = dim A₁₂ |
| 2 | `HE_inf_ker_pairH` | 55 | E ∩ ker(u₁, u₂) = E₀ |
| — | `rE_eq_finrank_map` | 60 | r_i = dim u_i(E) |
| 2 | `finrank_E0V_add_aStar` | 68 | dim E₀ + a_* = N |
| 2 | `finrank_HE_add_bE_n` | 77 | N + B = `n M` (in ℤ) |
| 1 | `finrank_pairSpace_fst`, `finrank_pairSpace_snd` | 85, 97 | dim(A₁₂ ∩ (0 × V)) + r₁ = a_*, dim(A₁₂ ∩ (V × 0)) + r₂ = a_* |
| 1 | `pairComp`, `comp_mem_HE` | 112, 114 | f ↦ (u₁fᵢ, u₂fᵢ) auf H³; Komponenten von 𝒟′ liegen in E |
| 1 | `ret20` | 120 | RET (20) für 𝒟′: dim 𝒟′ + r₁ + r₂ ≤ dim 𝒟₀ + 3a_* |
| 3 | `ret21` | 180 | RET (21): a_* + dim EE ≤ R + r₁ + r₂ für R = `rE M ![1, t]`, t ≠ 0 |
| 4 | `ret_v` | 234 | RET-v für δ = dim 𝒟′ (2 = 0) |
| 5 | `slope_63_13_moving_two` | 249 | 63m ≤ 13r im bewegten Rahmen, Hilfssatz für 2 = 0 |
| 5 | `slope_63_13_moving` | 261 | 63m ≤ 13r im bewegten Rahmen, jeder Körper |
| 5 | `slope_63_13_algorithm_length` | 278 | jeder Algorithmus der Länge r für ⟨3,2,m⟩: 63m ≤ 13r |
| 5 | `lower_bound_slope_63_13` | 293 | 63m ≤ 13·R_K(⟨3,2,m⟩) |
| Probe | zwei `example` | 299, 303 | Instanzen über `ZMod 2` und `ZMod 3` |

**übernommen (Quelle)** — Bezeichnungen: E = `HE M`, N = `finrank (HE M)`, B = `bE M`, E₀ = `E0 M` bzw. `E0V M`, 𝒟′ = `DEprime M`, 𝒟₀ = `D0 M`, u₁ = `uOnH M (direction 0)`, u₂ = `uOnH M (direction 1)`, r_i = `rE M (direction i)`, R = `rE M ![1, t]`.

## Die genaue Aussage der Endsätze

**übernommen (Quelle)** — Ausgabe von `#check` in der Probe:

```
@slope_63_13_moving : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}, Slope.Moves alg M → K327.Scaled M → 63 * ↑m ≤ 13 * ↑r
slope_63_13_algorithm_length : ∀ (K : Type u_1) [inst : Field K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r),
  63 * m ≤ 13 * r
lower_bound_slope_63_13 : ∀ (K : Type u_1) [inst : Field K] (m : ℕ), 63 * m ≤ 13 * tensorRank K 3 2 m
```

**hergeleitet (Prosa)** — Keiner der drei Sätze hat eine Annahme an `(2 : K)`. `slope_63_13_algorithm_length` und `lower_bound_slope_63_13` haben dieselbe Gestalt wie die Fassungen `…_ne_two` aus Paket 20, nur ohne `hTwo`. `slope_63_13_algorithm_length` hat denselben Beweis wie `slope_63_13_algorithm_length_ne_two`, mit `slope_63_13_moving` statt `slope_63_13_moving_ne_two`.

**übernommen (Quelle)** — Ausgabe von `#check @ret_v`:

```
@ret_v : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r},
  Slope.Moves alg M →
    2 = 0 →
      ∀ (t : RatFunc k),
        t ≠ 0 →
          GoodDirection M ![1, t] →
            ↑(Module.finrank (RatFunc k) ↥(DEprime M)) ≤
              Slope.n M - ↑(bE M) + 4 * Slope.v M + ↑(qY M) + 4 * ↑(rE M ![1, t]) -
                  2 * ↑(Module.finrank (RatFunc k) ↥(EE M)) +
                2 * ↑(nu M ![1, t])
```

## Die Rechnung

**hergeleitet (Prosa)** — Ziel 1, (20) für 𝒟′. Drei Rangsätze hintereinander auf 𝒟′ ⊆ H³, mit den Abbildungen f ↦ (u₁fᵢ, u₂fᵢ) für i = 0, 1, 2:
- Komponente 0: Das Bild liegt in A₁₂, weil f₀ ∈ E. Kosten ≤ a_*.
- Komponente 1: 𝒟′ verlangt u₁f₁ = 0 voll. Das Bild liegt in A₁₂ ∩ (0 × V), Kosten ≤ a_* − r₁.
- Komponente 2: entsprechend mit u₂f₂ = 0, Kosten ≤ a_* − r₂.
- Der verbleibende Kern liegt in 𝒟₀: Jede Komponente liegt in E und im Kern von (u₁, u₂), also in E₀ (`HE_inf_ker_pairH`).
- dim(A₁₂ ∩ (0 × V)) = a_* − r₁ ist der Rangsatz für die erste Projektion auf A₁₂; ihr Bild ist u₁(E).

**hergeleitet (Prosa)** — Ziel 3, (21). L(x, y) = x + t·y auf A₁₂, t ≠ 0:
- Das Bild von L ist in u_{(1,t)}(E) enthalten (`uOnHE_pencil`). Also Rang ≤ R.
- Der Kern von L wird durch (x, y) ↦ y injektiv abgebildet: y = 0 erzwingt x = −t·y = 0.
- Sein Bild liegt in I₁ ∩ I₂ mit I_i = u_i(E): y = u₂f ∈ I₂, und y = −t⁻¹·x mit x = u₁f ∈ I₁.
- dim(I₁ ∩ I₂) = r₁ + r₂ − dim EE, weil EE = I₁ + I₂ (`finrank_sup_add_finrank_inf_eq`).

**hergeleitet (Prosa)** — Ziel 4, RET-v. Mit k = dim 𝒟₀, N₀ = dim E₀:
- k ≤ N₀ + 4v + q_Y (`ret0_v`, Paket 23);
- N₀ = N − a_* und N = n − B (Ziel 2);
- dim 𝒟′ ≤ k + 3a_* − r₁ − r₂ ≤ (n − B) + 4v + q_Y + 2a_* − r₁ − r₂;
- 2a_* ≤ 2R + 2r₁ + 2r₂ − 2·dim EE nach (21);
- r₁, r₂ ≤ R nach `GoodDirection` (zweite Bedingung);
- zusammen dim 𝒟′ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE ≤ … + 2ν, weil ν ≥ 0.

Der Beweis in Lean ist ein `omega`-Schritt aus diesen Zeilen.

**hergeleitet (Prosa)** — Ziel 5. `slope_63_13_moving_two`: Über F = k(z) liefert `exists_good_direction'` (mit dem Grundkörper F selbst, der unendlich ist) ein t ≠ 0 mit `GoodDirection M ![1, t]`. Dann `weighted_Z63_two` mit `ret_v`. 2 = 0 geht von k nach k(z) über `map_ofNat`. `slope_63_13_moving` unterscheidet im Beweis 2 = 0 (dieser Satz) und 2 ≠ 0 (`slope_63_13_moving_ne_two`).

## Wo die Lean-Fassung von der Prosa abweicht

**hergeleitet (Prosa)** — Abweichungen:
- **(20) für 𝒟′ statt für 𝒟.** So verlangt es der Auftrag, nach `opus-kette-63-13.md` §3.4. Die Komponenten 1 und 2 kosten dann a_* − r_i statt a_* − r_i^Ω. r_i^Ω kommt in Lean nicht vor.
- **Additive Formen.** (20) ist dim 𝒟′ + r₁ + r₂ ≤ dim 𝒟₀ + 3a_*, (21) ist a_* + dim EE ≤ R + r₁ + r₂, Ziel 2 ist dim E₀ + a_* = N und N + B = n. Keine Subtraktion in ℕ.
- **A₁₂ als Bild von E unter (u₁, u₂).** RET §3.3 definiert A₁₂ ebenso. a_* = dim A₁₂ ist hier eine Definition (`aStar`). Die Gleichung a_* = N − dim E₀ ist `finrank_E0V_add_aStar`.
- **Feste Richtung (1, t).** (21) ist für l = ![1, t] mit t ≠ 0 bewiesen, nicht für eine beliebige Richtung mit λ₁, λ₂ ≠ 0. Mehr braucht `weighted_Z63_two` nicht.
- **Kein ν.** RET-v folgt ohne 2ν. `nu M l ≥ 0` wird nur benutzt, um die Aussage an `weighted_Z63_two` anzupassen.
- **Name.** `finrank_HE_add_bE` gibt es schon in `SlopeSixteen.lean` (in ℕ, mit dim H). Die Fassung mit `n M` in ℤ heißt hier `finrank_HE_add_bE_n`.

## Dateien für die Portierung, in Bau-Reihenfolge

**übernommen (Quelle)** — Diese Dateien müssen für den Bau nach `lean/YangBounds/` kopiert werden, jeweils unter gleichem Namen. Jede importiert nur die vorige und Dateien, die schon unter `lean/YangBounds/` liegen:

| Nr. | Quelle | Ziel | Modul | importiert |
|---:|---|---|---|---|
| 1 | `paket-20/SlopeSixtyThree.lean` | `lean/YangBounds/SlopeSixtyThree.lean` | `YangBounds.SlopeSixtyThree` | `SlopePairSpace`, `SlopeSixteen`, `SlopeQuadraticBound` |
| 2 | `paket-20/SlopeSixtyThreeCharTwo.lean` | `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | `YangBounds.SlopeSixtyThreeCharTwo` | `SlopeSixteenCharTwoClose`, Nr. 1 |
| 3 | `paket-21/SlopeConstantInputs.lean` | `lean/YangBounds/SlopeConstantInputs.lean` | `YangBounds.SlopeConstantInputs` | `SlopeHasse`, Nr. 2 |
| 4 | `paket-22/SlopeQuotientKappa.lean` | `lean/YangBounds/SlopeQuotientKappa.lean` | `YangBounds.SlopeQuotientKappa` | Nr. 3 |
| 5 | `paket-23/SlopeQuadraticReturn.lean` | `lean/YangBounds/SlopeQuadraticReturn.lean` | `YangBounds.SlopeQuadraticReturn` | Nr. 4 |
| 6 | `paket-24/SlopeSixtyThreeFinal.lean` | `lean/YangBounds/SlopeSixtyThreeFinal.lean` | `YangBounds.SlopeSixtyThreeFinal` | Nr. 5, `Mathlib.Algebra.Field.ZMod` |

**offen** — Für einen Bau in Actions müsste außerdem die Sammeldatei `lean/YangBounds.lean` (oder der Workflow) Nr. 6 importieren. Das habe ich nicht geprüft und nicht geändert; `lean/` bleibt nach dem Auftrag unverändert.

## Build

**übernommen (Quelle)** — Umgebung wie in Paket 23:
- `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, `Lake version 5.0.0-src+611c117`;
- Mathlib wie in `lean/lake-manifest.json`, Abhängigkeiten über `lake exe cache get`;
- Die Toolchain kam wie in Paket 23 als `lean-4.36.0-linux.zip` aus den GitHub-Releases von `leanprover/lean4`, eingebunden mit `elan toolchain link`.
- `lakefile.toml`, `lake-manifest.json` und `lean-toolchain` unverändert.

**übernommen (Quelle)** — Nur für die Läufe kopierte ich die sechs Dateien der Tabelle oben nach `lean/YangBounds/`. Keine dieser Zieldateien gab es vorher. Danach:
- alle sechs Kopien mit `cmp` gegen die Quellen geprüft (gleich) und gelöscht;
- die erzeugten Bauergebnisse zu diesen sechs Modulen unter `lean/.lake/build/` gelöscht;
- `git status --short` zeigte nur `?? erkundung/steigung-150-31/lean/paket-24/`.

**übernommen (Quelle)** — Läufe (in `lean/`):

| Befehl | Exitcode | Dauer |
|---|---|---|
| `timeout 1500 lake build YangBounds.SlopeQuadraticReturn` (Pakete 20 bis 23) | 0 | etwa 7 min |
| `timeout 600 lake build YangBounds.SlopeSixtyThreeFinal` (Schlusslauf) | 0 | 4,1 s für die neue Datei |
| `lake env lean <Notiz>/Probe24.lean` | 0 | unter 1 min |

Der erste Bauversuch der neuen Datei scheiterte an fünf Stellen: Name `finrank_HE_add_bE` schon vergeben; `omega` in `ret20`, weil `set`-Variablen und ausgeschriebene Unterräume nicht gleichgesetzt wurden; `omega` in `ret_v` als Folge des Namenskonflikts (es griff der ältere Satz in ℕ); ein Umformungsschritt mit `t⁻¹`; fehlende `Field`-Instanz für `ZMod` (Import fehlte). Der zweite Versuch baute. `<Notiz>` ist der Notizordner der Sitzung außerhalb des Repos.

**übernommen (Quelle)** — Ausgabe des Schlusslaufs (nach Löschen des Bauergebnisses der neuen Datei), Zeilen zur neuen Datei:

```
ℹ [5414/5415] Built YangBounds.SlopeSixtyThreeFinal (4.1s)
info: YangBounds/SlopeSixtyThreeFinal.lean:309:0: 'YangBounds.Slope.Brent.HE_inf_ker_pairH' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:311:0: 'YangBounds.Slope.Brent.rE_eq_finrank_map' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:313:0: 'YangBounds.Slope.Brent.finrank_E0V_add_aStar' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:315:0: 'YangBounds.Slope.Brent.finrank_HE_add_bE_n' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:317:0: 'YangBounds.Slope.Brent.finrank_pairSpace_fst' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:319:0: 'YangBounds.Slope.Brent.finrank_pairSpace_snd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:321:0: 'YangBounds.Slope.Brent.comp_mem_HE' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:323:0: 'YangBounds.Slope.Brent.ret20' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:325:0: 'YangBounds.Slope.Brent.ret21' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:327:0: 'YangBounds.Slope.Brent.ret_v' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:329:0: 'YangBounds.Slope.Brent.slope_63_13_moving_two' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:331:0: 'YangBounds.Slope.Brent.slope_63_13_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:332:0: 'YangBounds.slope_63_13_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeSixtyThreeFinal.lean:333:0: 'YangBounds.lower_bound_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5415 jobs).
```

**übernommen (Quelle)** — Zur neuen Datei gibt die Ausgabe weder `error` noch `warning` aus. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei hat keinen Treffer.

## Probe

**übernommen (Quelle)** — `Probe24.lean` im Notizordner (SHA-256 `5ffa0b1a47b493bbbb3b833bdaf370f07a8d16dcc4f7772cac1b92ffa1ff0ce8`):

```lean
import YangBounds.SlopeSixtyThreeFinal
import Mathlib.Algebra.Field.ZMod
open YangBounds YangBounds.Slope.Brent
#check @ret20
#check @ret21
#check @finrank_E0V_add_aStar
#check @finrank_HE_add_bE_n
#check @ret_v
#check @slope_63_13_moving
#check @YangBounds.slope_63_13_algorithm_length
#check @YangBounds.lower_bound_slope_63_13
example (m : ℕ) : 63 * m ≤ 13 * YangBounds.tensorRank (ZMod 2) 3 2 m :=
  YangBounds.lower_bound_slope_63_13 (ZMod 2) m
example (m : ℕ) : 63 * m ≤ 13 * YangBounds.tensorRank (ZMod 3) 3 2 m :=
  YangBounds.lower_bound_slope_63_13 (ZMod 3) m
#print axioms ret20
#print axioms ret21
#print axioms finrank_E0V_add_aStar
#print axioms finrank_HE_add_bE_n
#print axioms ret_v
#print axioms slope_63_13_moving_two
#print axioms slope_63_13_moving
#print axioms YangBounds.slope_63_13_algorithm_length
#print axioms YangBounds.lower_bound_slope_63_13
```

**übernommen (Quelle)** — Der Lauf endete mit Exitcode 0; beide `example` wurden ohne Fehler angenommen. Die übrigen `#check`-Ausgaben:

```
@ret20 : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {M : BilinearAlgorithm (RatFunc k) 3 2 m r},
  Module.finrank (RatFunc k) ↥(DEprime M) + rE M (Slope.direction 0) + rE M (Slope.direction 1) ≤
    Module.finrank (RatFunc k) ↥(D0 M) + 3 * aStar M
@ret21 : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {M : BilinearAlgorithm (RatFunc k) 3 2 m r} (t : RatFunc k),
  t ≠ 0 →
    aStar M + Module.finrank (RatFunc k) ↥(EE M) ≤ rE M ![1, t] + rE M (Slope.direction 0) + rE M (Slope.direction 1)
@finrank_E0V_add_aStar : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {M : BilinearAlgorithm (RatFunc k) 3 2 m r},
  Module.finrank (RatFunc k) ↥(E0V M) + aStar M = Module.finrank (RatFunc k) ↥(HE M)
@finrank_HE_add_bE_n : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {M : BilinearAlgorithm (RatFunc k) 3 2 m r},
  ↑(Module.finrank (RatFunc k) ↥(HE M)) + ↑(bE M) = Slope.n M
```

## Axiome

**übernommen (Quelle)** — Ausgabe der Probe:

```
'YangBounds.Slope.Brent.ret20' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret21' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_E0V_add_aStar' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_HE_add_bE_n' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret_v' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_63_13_moving_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_63_13_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.slope_63_13_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
ef43bdbc65bf0b38ef01c504179f6ffa74249412c42c76c18c2853ce1f14ad7b  erkundung/steigung-150-31/lean/paket-24/SlopeSixtyThreeFinal.lean
c975d798614636916d6ff27a3f4856ed029622127729304d63c7f891c8ffe40e  erkundung/steigung-150-31/lean/paket-23/SlopeQuadraticReturn.lean
57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243  erkundung/steigung-150-31/lean/paket-22/SlopeQuotientKappa.lean
22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7  erkundung/steigung-150-31/lean/paket-21/SlopeConstantInputs.lean
2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThree.lean
03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThreeCharTwo.lean
```

Die fünf letzten Dateien waren beim Bau unverändert. Ihre Summen stimmen mit `bericht-23.md` überein.

## Offen

**offen** — Diese Punkte bleiben:
- **Build in Actions.** `lean-project.yml` baut nur `lean/`. Die Dateien der Pakete 20 bis 24 kommen darin nicht vor. Gebaut ist nur lokal in dieser Sitzung.
- **Die neuen Sätze sind ungeprüft.** Kein Prüfer nach Abschnitt 5 des Protokolls hat sie nachvollzogen. Auch die Kette der Pakete 20 bis 23, auf der die Endsätze ruhen, ist ungeprüft.
- **Portierung.** Die Tabelle oben ist eine Vorlage. Die Sammeldatei `lean/YangBounds.lean` und ein Comparator-Eintrag für die Endsätze fehlen.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block nach der Uhr des Containers: Den Auftrag las ich gegen 12:10 UTC, der Schlusslauf lief gegen 12:24 UTC, der Bericht entstand danach bis etwa 12:35 UTC. Der längste Lean-Lauf war der Neubau der Pakete 20 bis 23, etwa 7 Minuten.
