Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: Lean-Paket zur verschärften Paarraumzeile (N0+) und zum Zertifikat 354/73

Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-354-73.md`. Gelesener Stand: `main` bei `ba4ed5fa9ba423ec9af3775d05f84b25a4863de9`.

Gelesen habe ich `CLAUDE.md`, den Auftrag und die Leseliste: PZ (`chatgpt-paarraumzeile.md`) §2 und Anhang A, die Gegenlesung `fable-gegenlesung-n0plus.md`, EV (`chatgpt-ecke-deltaA-vier.md`) §5 sowie im Lean-Bestand `SlopePairSpace.lean`, `SlopeSixteen.lean` (`eps_le_nu_add_u` und die Zeilen davor, `ell_eq`, `qY_le_ell`), `SlopeSixtyThree.lean`, `SlopeSixtyThreeFinal.lean` und `SlopeSixtyThreeCharTwo.lean`. Von weiteren Dateien habe ich nur Köpfe gelesen: `SlopeKappa.lean` (`bE_add_rE_le_nu`), `SlopeTwentyOne.lean` (`nu_add_sigma_le`), `SlopeBrentMoving.lean` (`epsilon`), `SlopeOmega.lean` (`finrank_pair_eq'`), `SlopeQuadratic.lean` (Definitionen, `rank_directional_H_eq`), `SlopeDimensions.lean`, `SlopeBrentFixed.lean` (`HLambda`, `directionalU`, `Z`). T7 kommt im Bestand als `decomp_gen` vor. Den Hilfssatz `c_comb_mem_Z` (c₁h₁ + c₂h₂ ∈ Z) habe ich in `SlopeRestProfiles.lean` gefunden. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Ich habe keine Subagenten und keine Fremdmodelle verwendet.

## Ergebnis

Alle fünf Ziele sind in Lean ohne `sorry` bewiesen, in der einen Datei `SlopePairSpacePlus.lean`. Zeile 3 steht mit ℓ = dim M_Y statt ℓ₀. Das Zertifikat ergibt mit den vorhandenen Lean-Formen weiterhin 354/73, siehe unten. Der Hauptsatz lautet

```lean
theorem YangBounds.lower_bound_slope_354_73 (K : Type u) [Field K] (m : ℕ) :
    354 * m ≤ 73 * YangBounds.tensorRank K 3 2 m
```

über jedem Körper, ohne Voraussetzung an die Charakteristik.

## Abgegebene Dateien

- `SlopePairSpacePlus.lean`: Modul `YangBounds.SlopePairSpacePlus`. Es importiert öffentlich `YangBounds.SlopeSixtyThreeFinal` und `YangBounds.SlopeRestProfiles`, dazu `Mathlib.Algebra.Field.ZMod` für die beiden Beispielinstanzen.
- `zertifikat_354_73.py`: exakte Nachrechnung des ganzzahligen Zertifikats in den Lean-Zeilenformen. Das Skript braucht nur die Python-Standardbibliothek. Aufruf: `python3 -I zertifikat_354_73.py`. Ausgabe: `certificate OK`.
- `bericht-354-73.md`: dieser Bericht.
- Außerdem: ein Block in `erkundung/steigung-150-31/lean/paket-a9-module.txt` (Leerzeile, Kommentar, ein Pfad) und die Pfadzeile `"erkundung/steigung-150-31/lean/paket-354-73/**"` in `.github/workflows/erkundung-pakete.yml`. Der Workflow führt die Auslösepfade zweimal, unter `pull_request` und unter `push`. Ich habe dieselbe Zeile in beide Listen eingetragen, damit der Lauf auch nach einem Merge auf `main` ausgelöst wird. Sonst ist der Workflow unverändert.

## Die neuen Sätze und ihre Köpfe

Alle Sätze bis auf die letzten beiden stehen im Namensraum `YangBounds.Slope.Brent`, im bewegten Rahmen `Moves alg M` über `F = RatFunc k`. Bezeichnungen wie in `SlopePairSpace.lean`.

1. **`finrank_map_cLam_USp`** (Hilfssatz): dim c_λU_S = u_S, wenn c_λ auf Ω nirgends verschwindet.
   ```lean
   theorem finrank_map_cLam_USp (l : Fin 2 → F) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
       finrank F ((USp M).map (LinearMap.mulLeft F (cLam M l))) = uS M
   ```

2. **`N0plus_moving`** (Ziel 1, N0+): 2s + B + R + 2a″_S ≤ 3D_S + 3ν. Die Voraussetzungen sind dieselben wie bei `N0_moving`.
   ```lean
   theorem N0plus_moving (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
       (hgood : GoodDirection M l) :
       2 * finrank F (V0 M) + bE M + rE M l + 2 * aS M ≤ 3 * dS M + 3 * nu M l
   ```
   Beweis: Der Beweis von `N0_moving` ist wörtlich übernommen, bis einschließlich `hTrange`. Dort ist T(p) = c_λ(c_λh₁ + c₂h₂) auf W′ × W′ injektiv, und es gilt range T ⊆ 𝒬 := X + c₂U_S. Neu ist nur der Schluss:
   - c_λU_S ⊆ X ⊆ 𝒬, denn c_λU_S ist ein Summand von `Xcal`.
   - range T ∩ c_λU_S = 0. Sei T(p) = c_λ·f mit f ∈ U_S, und sei z = c_λh₁ + c₂h₂. Dann gilt c_λz = c_λf. Auf Ω folgt z = f, weil c_λ dort nicht verschwindet (`hgood.1`). Außerhalb von Ω verschwinden c_λ, c₂ (`cVec_zero_off_Om`) und f (f ∈ F^Ω). Also ist z = f ∈ U_S ⊆ K′. Zugleich ist z = c₁h₁ + c₂(λ₂h₁ + h₂) ∈ Z (`c_comb_mem_Z`). Mit Z ∩ K′ = 0 (T7, `(decomp_gen M hs).2.2.2.2.1`) folgt z = 0 und damit T(p) = 0.
   - Also dim range T + u_S ≤ dim 𝒬, mit `finrank_map_cLam_USp`. Die Abschätzung von dim 𝒬 nach oben ist die aus `N0_moving` (`dX`, `d3`, `d1`, `kV2` …). Darin steht u_S genau einmal, und es kürzt sich.

   Das ist die Quotientenform aus Fables Punkt 3, als direkte Summe in 𝒬 gezählt. Die Disjunktheit beweise ich nicht über (c₁W + c₂W) ∩ U_S = 0 und Invertierbarkeit von c₁ auf F^Ω, sondern direkt über die Gleichung c_λz = c_λf. Mathematisch ist das derselbe Schritt. Die Invertierbarkeit von c_λ auf F^Ω geht punktweise ein.

3. **`bE_add_rE_le_eps_add_sig`** (Zeile `B+R-eps-sig`): B + R ≤ ε + σ. Das ist die erste Hälfte von `bE_add_rE_le_nu`, die der Bestand nur zusammen mit ε ≤ g + 2d führt.
   ```lean
   theorem bE_add_rE_le_eps_add_sig (hs : Scaled M) (l : Fin 2 → F)
       (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
       (bE M : ℤ) + rE M l ≤
         (epsilon M l : ℤ) + finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l))
   ```

4. **`eps_le_nu_add_uS`** (Ziel 2, Zeile `eps-nu-us`): ε ≤ ν + u_S.
   ```lean
   theorem eps_le_nu_add_uS (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
       (epsilon M l : ℤ) ≤ nu M l + uS M
   ```
   Beweis: Rangsatz für die Y-Restriktion auf im u_λ. Ihr Kern ist im u_λ ∩ F^Ω (`inf_ker_onSet_Y`). Er liegt in S (L2, `directionalU_mem_S`), in K′ (`dirU_eq`, `brent_pair_facts`) und in F^Ω, also in U_S. ε, ν und σ sind alle auf H_λ gemessen (`epsilon`, `nu`, `directionalU` auf `HLambda`). Damit ist der Definitionsbereich einheitlich, den Fable in Punkt 5 offen lässt.

5. **`dS_le_u_add_uS_add_ell`** (Ziel 3, Zeile `DS-u-us-ell0` in der Lean-Form): D_S ≤ u + u_S + ℓ mit ℓ = `ell M` = dim M_Y.
   ```lean
   theorem dS_le_u_add_uS_add_ell (hs : Scaled M) :
       (dS M : ℤ) ≤ uU M + uS M + ell M
   ```
   Beweis: Die Abbildung (f, w) ↦ f_Y bildet 𝒟_S nach M_Y = K′_Y ∩ b₀⁻¹C_Y ab, denn b₀f_Y = w_Y mit w ∈ K′ ⊆ K″. Im Kern liegen die ersten Komponenten in U_S. Hat ein Kernelement die erste Komponente 0, liegt die zweite in U.

   **Abweichung vom Auftrag (Name und Form).** Der Auftrag nennt `dS_le_u_add_uS_add_ell0` mit ℓ₀ = g + d_Ω + q − u. Der Lean-Bestand kennt weder ℓ₀ noch d_Ω. Er führt ℓ = dim M_Y mit `ell_eq`: ℓ = g + d + q − u. Ich habe die Zeile daher mit ℓ gezeigt und den Satz entsprechend benannt. Nach der Gleichung für ℓ₀ und der Zeile d_Ω ≤ d (PZ, Anhang A) gilt ℓ₀ ≤ ℓ. Die Lean-Zeile ist also die schwächere Form. Für das Zertifikat ist das unschädlich: In PZ §2.5 kommt d_Ω nur in der Gleichung für ℓ₀ (Gewicht −15) und in `dO-d` (Gewicht 15) vor, und beide heben sich auf. Ersetzt man ℓ₀ durch ℓ, wird aus der ℓ₀-Gleichung genau `ell_eq`, und `dO-d` entfällt. Der Wert bleibt 354/73. Dasselbe Ersetzen hat schon `weighted_Z63` vorgenommen.

6. **`weighted_Z354`** (Ziel 4): Die Hypothesen sind wörtlich die von `weighted_Z63` (LPQ und RET-v mit δ), der Schluss ist 354m ≤ 73r. Bewiesen per `linear_combination`.
   ```lean
   theorem weighted_Z354 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
       (hgood : GoodDirection M l) (δ : ℕ)
       (hLPQ : 6 * (n M - (bE M : ℤ)) ≤
         (finrank F (HP2 M) : ℤ) + (qY M : ℤ) + 3 * (finrank F (EE M) : ℤ) + (δ : ℤ))
       (hRET : (δ : ℤ) ≤ (n M - (bE M : ℤ)) + 4 * v M + (qY M : ℤ) + 4 * (rE M l : ℤ) -
         2 * (finrank F (EE M) : ℤ) + 2 * (nu M l : ℤ)) :
       354 * (m : ℤ) ≤ 73 * (r : ℤ)
   ```

7. **`slope_354_73_moving_ne_two`**, **`slope_354_73_moving_two`**, **`slope_354_73_moving`**, **`YangBounds.slope_354_73_algorithm_length`**, **`YangBounds.lower_bound_slope_354_73`** (Ziel 5): Sie sind zusammengesetzt wie die Gegenstücke zu 63/13 und gehen dieselben Wege.
   - Für 2 ≠ 0: δ = 0, LPQ ist `quadratic_dimension_budget`, RET-v folgt aus B ≤ n, v ≥ 0 und dim EE ≤ 2R. Das ist der Weg von `slope_63_13_moving_ne_two`.
   - Für 2 = 0: δ = dim 𝒟′, LPQ ist `quadratic_budget_two`, RET-v ist `ret_v`, mit t ≠ 0 aus `exists_good_direction'`. Das ist der Weg von `slope_63_13_moving_two`.
   - Die Fallunterscheidung steht in `slope_354_73_moving`, der Abschluss über jedem Körper ist wörtlich der von `slope_63_13_algorithm_length` (Grundwechsel nach K(z), Spalten mit α = 0 entfernen, `frame_gen`, `exists_moving_frame`).
   - Dazu kommen zwei `example`-Instanzen über `ZMod 2` und `ZMod 3`.
   ```lean
   theorem slope_354_73_moving (hm : Moves alg M) (hs : Scaled M) :
       354 * (m : ℤ) ≤ 73 * (r : ℤ)
   theorem YangBounds.slope_354_73_algorithm_length (K : Type u) [Field K] {m r : ℕ}
       (alg : BilinearAlgorithm K 3 2 m r) : 354 * m ≤ 73 * r
   theorem YangBounds.lower_bound_slope_354_73 (K : Type u) [Field K] (m : ℕ) :
       354 * m ≤ 73 * YangBounds.tensorRank K 3 2 m
   ```

Abgeschwächt habe ich nur Zeile 3 (ℓ statt ℓ₀, Begründung oben). N0+, Zeile 2, das Zertifikat und der Endsatz haben die Form aus dem Auftrag.

## Zuordnung Zertifikatszeile → Lean-Satz

Die Gewichte stammen aus PZ §2.5. Im Lean-Beweis stehen sie als Koeffizienten von `linear_combination` mit dem Ziel 5·354m ≤ 5·73r. Bei Gleichungen hängt das Vorzeichen davon ab, wie die Lean-Hypothese ausgerichtet ist. Bei Ungleichungen entspricht das Lean-Gewicht dem PZ-Gewicht.

| PZ-Zeile | PZ-Gewicht | Lean-Satz | Lean-Gewicht |
|---|---:|---|---:|
| DIM1 | 25 | `slope_dimension_identities` (1. Teil) | −25 |
| DIM2 | 6 | `slope_dimension_identities` (2. Teil) | −6 |
| n − s − v = 0 | 20 | `v M = n M − s M` (Definition, `rfl`) | 20 |
| ℓ₀ − g − d_Ω − q + u = 0 | −15 | `ell_eq` (ℓ = g + d + q − u), mit `qDim = qOm`, `uDim = uU` per `rfl` | 15 |
| dO-d | 15 | entfällt (hebt sich mit der ℓ₀-Gleichung auf) | — |
| EE-2R | 5 | `rank_EE_le` | 5 |
| B+R-eps-sig | 20 | `bE_add_rE_le_eps_add_sig` (neu) | 20 |
| nu+sig-g-2d | 20 | `nu_add_sigma_le` | 20 |
| q-g-d | 50 | `qOm_le` | 50 |
| us+nu-d-q | 25 | `uS_add_nu_le` | 25 |
| DS-u-d-q | 10 | `dS_le` | 10 |
| R-aS | 5 | `rE_le_aS` | 5 |
| qY-ell0 | 10 | `qY_le_ell` (q_Y ≤ ℓ) | 10 |
| L-n-5v | 5 | `quadratic_target_bound` | 5 |
| eO-EE | 15 | entfällt (e_Ω ist in Lean `dim EE` selbst) | — |
| LPQ | 5 | Hypothese `hLPQ` | 5 |
| RET-v | 5 | Hypothese `hRET` | 5 |
| N0+ | 5 | `N0plus_moving` (neu) | 5 |
| eps-nu-us | 20 | `eps_le_nu_add_uS` (neu) | 20 |
| DS-u-us-ell0 | 5 | `dS_le_u_add_uS_add_ell` (neu, mit ℓ) | 5 |
| Rest e ≥ 0 | 140 | `koszul_defects_nonneg` (e) | 140 |
| Rest h* ≥ 0 | 55 | `koszul_defects_nonneg` (h*) | 55 |
| Rest a″_S ≥ 0 | 5 | `Int.natCast_nonneg` | 5 |

Die Kombination ergibt 73x − 18m − 140e − 55h* − 5a″_S ≥ 0. Mit x = 5r − 24m folgt 365r ≥ 1770m, also 73r ≥ 354m. Das Hilfsskript prüft genau diese Identität exakt, mit ganzen Zahlen in den Lean-Zeilenformen. Ein LP-Löser war nicht nötig: Die Umstellung von ℓ₀ und d_Ω auf ℓ und d lässt sich von Hand ablesen (siehe Punkt 5).

## Bau

Der Bau lief wie in den Berichten der Pakete `paket-a9-*`:

- **Werkzeugkette:** `lean4 v4.36.0`. Der Download über `release.lean-lang.org` war in dieser Sitzung gesperrt. Ich habe deshalb das offizielle Release-Archiv `lean-4.36.0-linux.tar.zst` von GitHub (`leanprover/lean4`, Tag `v4.36.0`) geladen und mit `elan toolchain link` eingebunden.
- **Mathlib:** Stand wie in `lake-manifest.json`, Cache über `lake exe cache get`.
- **Vorlauf:** Die Abhängigkeiten aus dem Hauptbaum (`YangBounds.SlopeSixtyThreeFinal`, `YangBounds.SlopeRestProfiles`) habe ich unverändert gebaut. Das dauerte 3 min 11 s Wandzeit.
- **Lauf:** Die neue Datei habe ich nur für den Lauf nach `lean/YangBounds/SlopePairSpacePlus.lean` kopiert und mit `cmp` gegen die Quelle geprüft. Der Befehl `lake build YangBounds.SlopePairSpacePlus` endete mit Exit 0: `Build completed successfully (5417 jobs)`.

| Modul | Zeit | Warnungen | `sorry` |
|---|---|---|---|
| `YangBounds.SlopePairSpacePlus` | 6,5 s (Neubau nach Löschen der Bauprodukte: 9,0 s Wandzeit) | keine | keines |

Nach dem Lauf habe ich die Kopie und ihre Bauprodukte unter `lean/.lake/build` entfernt. Unter `lean/` ist nichts geändert: `git status` zeigt dort nichts, und `lakefile.toml` und `lake-manifest.json` sind unverändert. Die Pakete A bis I der Modulliste habe ich nicht mitgebaut. Das neue Modul importiert keines von ihnen.

Die Axiomprüfung des Workflows habe ich lokal nachgestellt, mit den Unterbefehlen `gen-axioms` und `axiom-report` von `.github/scripts/erkundung_pakete.py`, nur für das neue Modul. Ergebnis: `AXIOM-SUMMARY|theorems=19|nonstandard=0`. Die 19 Einträge sind die 11 benannten Sätze und 8 automatisch erzeugte Hilfsbeweise. Actions habe ich nicht beobachtet.

## Axiomausgabe

`#print axioms` steht am Ende der Datei für alle elf benannten Sätze. Ausgabe des Baus:

```text
'YangBounds.Slope.Brent.finrank_map_cLam_USp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.N0plus_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.bE_add_rE_le_eps_add_sig' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.eps_le_nu_add_uS' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.dS_le_u_add_uS_add_ell' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.weighted_Z354' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_354_73_moving_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_354_73_moving_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_354_73_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.slope_354_73_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_354_73' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Was eine Aufnahme in den Hauptbaum bräuchte

Die Datei ließe sich unverändert als `lean/YangBounds/SlopePairSpacePlus.lean` in den Hauptbaum übernehmen. Sie hängt nur von `SlopeSixtyThreeFinal`, `SlopeRestProfiles` und Mathlib ab und braucht weder eine Änderung an `lakefile.toml` noch an bestehenden Dateien. Ein Bündel nach dem Muster von `lean/MatMulRank/SolutionBundle6313.lean` bräuchte zweierlei. Erstens müsste die Aussagen-Datei mit dem Comparator-Abgleich um den Satz `354 * m ≤ 73 * tensorRank K 3 2 m` ergänzt werden. Zweitens müsste die Lösungsdatei `YangBounds.lower_bound_slope_354_73` importieren und weiterreichen. Vorher ist nach Abschnitt 5 des Protokolls eine Prüfung nötig, vor allem von `N0plus_moving` und der beiden neuen Zeilen.
