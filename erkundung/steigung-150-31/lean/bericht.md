Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zum festen Rahmen der Brent-Kopplung

| Grundlage | Stand |
| --- | --- |
| Projektkopie beim Lean-Lauf | `main` bei `add548ab90664e97f0e729c83d7a702df314acea` |
| PR-Basis | `main` bei `f871b7c58c6f9670deebeef0d1ea4c62307cdf16` nach dem Merge von PR 383 |
| Übergabe und Prüfnotiz | PR 383, Kopf `a8f5c9f5b7d8d527696b9858b06218088b5db53e` |
| Numerische Gegenprobe | [test/antwort.md](../test/antwort.md), über PR 384 auf `main` |
| Lean | `4.36.0`, `x86_64-unknown-linux-gnu`, Release, Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` |
| Mathlib | Tag `v4.36.0`, Commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Lieferdateien | [Bauplan](bauplan.md), [SlopeBrentFixed.lean](paket-1/SlopeBrentFixed.lean) und dieser Bericht |

## Aussagen aus Paket 1

In der Tabelle bezeichnet `A` die wörtliche Axiomenliste `[propext, Classical.choice, Quot.sound]` aus dem Dateilauf. Die Satzköpfe T-01 bis T-13 im Bauplan sind dem geladenen Quelltext entnommen. Ξ hat als Lean-Kodomain den Umgebungsraum mit der Bildgleichheit T-01. Das macht die Gleichheit des Bildes von `K″` mit `S ⊓ L0` in T-04 direkt formulierbar.

| Aussage | Name in `YangBounds.Slope.Brent` | Stand | `#print axioms` |
| --- | --- | --- | --- |
| T-01 | `xi_range_ker` | Bild und voller Kern geladen | A |
| T-02 | `minor_mul_mem_Kpp` | T17 aus `Fam.decomp_gen` geladen | A |
| T-03 | `a_mul_Z_le` | Multiplikationsbild von `Z` aus `Fam3.k1` geladen | A |
| T-04 | `xi_map_Kpp` | Gleichheit `Ξ(K″) = S ∩ L₀` geladen | A |
| T-05 | `finrank_S_inf_L0` | Dimensionsgleichheit L1 geladen | A |
| T-06 | `projected_direction_on_S` | Gerichtete Inklusion für P2 geladen | A |
| T-07 | `projected_direction_bound` | Schranke `g+d` für P2 geladen | A |
| T-08 | `brent_pair_mem` | Zugehörigkeit des Paars zu `D` geladen | A |
| T-09 | `directional_factor` | Koszul-Faktorisierung mit Minuszeichen geladen | A |
| T-10 | `directional_d2` | D2* auf ganz `HLambda` geladen | A |
| T-11 | `f0N_le_HLambda` | Inklusion des ursprünglichen Definitionsbereichs geladen | A |
| T-12 | `directionalF_restrict` | Übereinstimmung mit `R328.Fl` auf `f0N` geladen | A |
| T-13 | `directional_projected` | Gerichtete Projektion mit Brent-Korrektur geladen | A |
| Hilfssatz | `brent_G_formula` | G-Identität auf `J³₀` geladen | A |
| Hilfssatz | `brentU_apply` | Auswertungsformel geladen | A |
| Hilfssatz | `brentQ_apply` | Auswertungsformel geladen | A |

## Satzköpfe der Folgepakete

Die Köpfe wurden als `#check (∀ …, …)` aus dem Bauplan erzeugt und mit dessen Hilfsdefinitionen und Abschnittsbindern elaboriert. Der Challenge-Kopf lief getrennt mit dem Definitionsblock aus Paket F. Die öffentlichen Satztypen aus beiden Läufen sind bytegleich. Der Bauplan beschreibt die Beweiswege der Folgepakete.

| Aussage | Stand | `#print axioms` |
| --- | --- | --- |
| T-14 | Typ von L2 elaboriert | Keine Deklaration |
| T-15 | Typ von L3a elaboriert | Keine Deklaration |
| T-16 | Typ von L3b elaboriert | Keine Deklaration |
| T-17 | Typ von L4 auf `J³₀` elaboriert | Keine Deklaration |
| T-18 | Typ von L4 auf `HLambda` für konstant eingebettetes `l` elaboriert | Keine Deklaration |
| T-19 | Typ der Rangbedingung für das lineare Büschel elaboriert | Keine Deklaration |
| T-20 | Typ der gemeinsamen Richtungswahl elaboriert | Keine Deklaration |
| T-21 | Typ der Gleichheit in L5 elaboriert | Keine Deklaration |
| T-22 | Typ der Schranke in L5 elaboriert | Keine Deklaration |
| T-23 | Typ der Inklusion und Rangschranke für `EE` elaboriert | Keine Deklaration |
| T-24 | Typ der Injektivität beider Koszul-Kopien elaboriert | Keine Deklaration |
| T-25 | Typ von L6 elaboriert | Keine Deklaration |
| T-26 | Typ von L7 elaboriert | Keine Deklaration |
| T-27 | Typ von S1 elaboriert | Keine Deklaration |
| T-28 | Typ von S2 elaboriert | Keine Deklaration |
| T-29 | Typ der skalierten Längenschranke elaboriert | Keine Deklaration |
| T-30 | Typ der allgemeinen Längenschranke elaboriert | Keine Deklaration |
| T-31 | Typ der Schranke in `YangBounds` elaboriert | Keine Deklaration |
| T-32 | Lösungs-Satztyp und vorhandene Rangbrücke elaboriert | Keine Deklaration |
| T-33 | Challenge-Satztyp mit dem gemeinsamen Definitionsblock elaboriert | Keine Deklaration |

## Befehle und Kopien

Alle Lean-Befehle liefen aus `lean/` der separaten Projektkopie. `SlopeDimensionsIntegrated.lean` liefert die in PR 370 bereits integrierte Fassung für den Modulnamen `YangBounds.SlopeDimensions`. Jede Kopie wurde byteweise mit ihrer Vorlage verglichen. `lakefile.toml` und `lake-manifest.json` sind bytegleich mit `HEAD`.

| Befehl | Exitcode |
| --- | --- |
| `lake env lean --version` | 0 |
| `git -C .lake/packages/mathlib rev-parse HEAD` | 0 |
| `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` | 0 |
| `lake build +YangBounds.SlopeBound +MatMulRank.Solution` | 0 |
| `lake env lean YangBounds/SlopeBrentFixed.lean` | 0 |
| `lake build +YangBounds.SlopeBrentFixed` | 0 |
| `lake env lean /workspace/work/lean-tools/SlopeBrentPlanHeads.lean` | 0 |
| `lake env lean /workspace/work/lean-tools/SlopeBrentChallengeHead.lean` | 0 |
| `cmp <(tail -1 /workspace/work/lean-tools/plan-heads-final.log) <(head -1 /workspace/work/lean-tools/challenge-head-final.log)` | 0 |
| `git diff --exit-code HEAD -- lakefile.toml lake-manifest.json` | 0 |
| `git diff --exit-code add548a f871b7c -- lean erkundung/steigung-bauplan erkundung/steigung-150-31/test` (aus dem Repository-Wurzelverzeichnis) | 0 |

Kopierbefehle in der Projektkopie. Jeder endete mit Exitcode 0.

```sh
cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations2.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean YangBounds/SlopeDimensions.lean
cp ../erkundung/steigung-bauplan/paket-f/SlopeBound.lean YangBounds/
cp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/
```

| Temporäre Datei in `lean/YangBounds/` | SHA-256 der Kopie und der Vorlage |
| --- | --- |
| `SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |
| `SlopeMovingRelations2.lean` | `6c92005d74b6eb51497bdf491cbb420c870b7c2ceeaec992661bdb7a365f9862` |
| `SlopeDimensions.lean` | `8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8` |
| `SlopeBound.lean` | `99b08b1ff2519bfb67d1a96d97ee6af5cd2902538e044b76e0468d775ddf932a` |
| `SlopeBrentFixed.lean` | `d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b` |
| Gemeinsamer Definitionsblock in `ChallengeSlope.lean`, `MatMulRank/Definitions.lean` und temporärem Challenge-Typlauf, einschließlich beider Markierungszeilen und ohne abschließenden Zeilenumbruch | `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de` |

Gemeinsamer öffentlicher Satztyp aus den separaten `#check`-Läufen.

```text
∀ (K : Type u) [inst : Field K], 2 ≠ 0 → ∀ (m : ℕ), 150 * m ≤ 31 * tensorRank K 3 2 m : Prop
```

## Wörtliche Axiomausgabe des Dateilaufs

```text
'YangBounds.Slope.Brent.xi_range_ker' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.minor_mul_mem_Kpp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.a_mul_Z_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.xi_map_Kpp' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_S_inf_L0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.projected_direction_on_S' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.projected_direction_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brent_G_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brent_pair_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.directional_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.directional_d2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.f0N_le_HLambda' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.directionalF_restrict' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.directional_projected' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brentU_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brentQ_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Satzplätze und Laufgrenzen

| Gegenstand | Stand |
| --- | --- |
| `sorry` in der gelieferten Lean-Datei | Keines |
| T-33, künftige `MatMulRank.ChallengeBrentSlope` | Ein `sorry` am separaten Satzplatz vorgesehen. Der ausgeführte Typvergleich verwendete ausschließlich `#check`. |
| Neue Axiome und `native_decide` | Keine Vorkommen in der Lean-Datei |
| Pakete 2–4 | Satztypen geladen. Erstellung der Beweisterme und Bau der späteren Lösungs- und Challenge-Module offen. |
| Weitere Läufe | Vollständiger Projektbau aller Ziele, `leanchecker`, Palomar-Comparator, GitHub Actions und Wiederholung der numerischen Gegenprobe wurden nicht ausgeführt. |
