Außerhalb der Stufen, ungeprüft, kein Status.

# Kernungleichung und Polynomwachstum

Grundlage war `main` bei `54671a959e614b933e95ee21b5d1f0d1da97236b`. Die Satzköpfe von T-49 und T-50 stimmen wörtlich mit dem Nachtrag überein. Die Kernungleichung ist der angeforderte eigene Satz anstelle von T-51. Die Rangbrücke aus T-52 und T-53 wird auf die zwei Restlängen spezialisiert. Die Köpfe der beiden Endsätze entsprechen dem Auftrag. Die Pakete 1–3 werden unverändert importiert. [Nachtrag](bauplan-606.md) · [Kernungleichung und Restlängen](../quadratisch/chatgpt-7-k52.md) · [Prüfnotiz](../quadratisch/pruefung-k52.md)

## Aussagen und Axiomausgabe

Jeder Satz der Tabelle wurde im jeweiligen Dateilauf geladen. `A` ist die vollständige Ausgabe seiner Axiomliste aus `#print axioms`, nämlich `[propext, Classical.choice, Quot.sound]`. Die drei Dateien enthalten keine `sorry`-Stellen, keine neuen Axiome und kein `native_decide`, `admit` oder `opaque`.

| Aussage | Lean-Name | Stand | `#print axioms` |
| --- | --- | --- | --- |
| T-49 | `quadratic_dimension_budget` | Rang-Nullität der Auswertung auf sechs Kopien von `HE M` | A |
| T-50 · DIM3 | `quadratic_dim_three` | Dimensionsidentität für `H M` | A |
| Kernungleichung | `quadratic_kernel_inequality` | T-49 mit Q12, Q18, T-46 und T-47 sowie Rangmonotonie für ν ≤ ε | A |
| Hilfssatz | `sheared_derivative` (privat) | Ableitung der unskalierten A-Koordinate | A |
| Hilfssatz | `alpha_derivative` | Ableitung der skalierten A-Koordinate ist der Minor | A |
| Hilfssatz | `scaled_of_moves` (privat) | Skalierung aus den bewegten Koordinaten | A |
| K35a | `degree_one_independent` | Drei unabhängige Vielfache eines Nichtnullvektors aus `J` | A |
| Hilfssatz | `exists_first_nonzero` (privat) | Erste Nichtnullkoordinate | A |
| Hilfssatz | `maximal_prefix_line` (privat) | Schnitt mit dem Raum der Vektoren, die vor der maximalen Anfangskoordinate verschwinden | A |
| Wachstumslemma I | `degree_one_growth` | Dimensionszuwachs um mindestens zwei für jeden Nichtnull-Unterraum von `J` | A |
| K39a | `positive_s_defect` | Aus `0 < s M` folgt `2 ≤ v M` | A |
| Hilfssatz | `two_ne_zero_ratFunc` (privat) | Erhalt von `2 ≠ 0` unter Körpererweiterung | A |
| B1 und Restlängen | `exclude_short_scaled` (privat) | Richtung aus T-48, Budgets T-45 und T-16, Ausschluss über K39a | A |
| Rangbrücke | `length_from_small_profile` (privat) | Yang-Untergrenze nach der Körpererweiterung, Streichen von Nullsummanden, Skalierung | A |
| Endsatz für ⟨3,2,14⟩ | `YangBounds.rank_3_2_14` | `69 ≤ YangBounds.tensorRank K 3 2 14` | A |
| Endsatz für ⟨3,2,20⟩ | `YangBounds.rank_3_2_20` | `98 ≤ YangBounds.tensorRank K 3 2 20` | A |

Für K35a wird die skalare Linearkombination an jeder Nichtnullkoordinate von `h` vor dem Ableiten gekürzt. An einer Nullkoordinate verschwinden die beiden Seiten der Fehleridentität direkt. `Theta M j` liegt damit in `Kprime M` und in `Z M`. Disjunktheit und Injektivität stammen aus Paket 1. Das Wachstumslemma wählt die größtmögliche erste Nichtnullkoordinate eines Vektors aus `W`. Nach Elimination an dieser Koordinate bleibt im Schnitt mit dem entsprechenden Koordinatenraum genau die Gerade durch den gewählten Vektor. K39a verwendet das Lemma mit `W = V0 M`. [K35](../quadratisch/chatgpt-4-kette.md) · [Wachstumslemma I](../quadratisch/chatgpt-5-m9.md)

Die gemeinsame Richtung ist konstant über dem unendlichen Körper `RatFunc K`. Der bewegte Rahmen liegt über dessen rationalem Funktionenkörper. Die Kernungleichung und DIM2 liefern B1. Zusammen mit DIM1 und den nichtnegativen Defekten ergibt B1 für `m = 14, r = 68` die Bedingungen `s > 0` und `v ≤ 1`. Für `m = 20, r = 97` ergibt sich `v = 0` und `s = 12`. In beiden Fällen liefert K39a den Widerspruch.

## Lean-Lauf

Lean `4.36.0`, `x86_64-unknown-linux-gnu`, Release, Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib `v4.36.0`, Commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

| Befehl für den abschließenden Lauf aus `lean/` | Exitcode |
| --- | --- |
| `lake env lean --version` | 0 |
| `git -C .lake/packages/mathlib rev-parse HEAD` | 0 |
| `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` | 0 |
| `lake build +YangBounds.SlopeQuadraticBound +YangBounds.SlopeGrowth` | 0 |
| `lake env lean YangBounds/SlopeQuadraticBound.lean` | 0 |
| `lake env lean YangBounds/SlopeGrowth.lean` | 0 |
| `lake env lean YangBounds/SmallRanks.lean` | 0 |
| `sha256sum YangBounds/Slope{Polynomial,Frame,ErrorSpace,MovingRelations1,Dimensions,BrentFixed,BrentMoving,Quadratic,QuadraticBound,Growth}.lean YangBounds/SmallRanks.lean` | 0 |
| `git diff --exit-code HEAD -- lakefile.toml lake-manifest.json` | 0 |

Jede Kopie nach `lean/YangBounds/` war temporär und ergab Exitcode 0. Der Bytevergleich der elf Kopien, der Textvergleich der fünf vorgegebenen Satzköpfe und der Abgleich der 16 Axiomausgaben mit den Deklarationen liefen in einem lokalen `python3 -` aus dem Repositorium mit Exitcode 0. Die drei abschließenden Dateiläufe gaben keine Warnungen aus.

Die vorangegangenen Dateiläufe mit Zwischenfassungen hatten für `SlopeQuadraticBound.lean` die Exitcodes 1 und 0, für `SlopeGrowth.lean` die Exitcodes 1, 1, 0, 1, 1, 0, 1 und 0 und für `SmallRanks.lean` die Exitcodes 1 und 0. Der vorangegangene Import-Bau hatte Exitcode 0.

## SHA-256 der geladenen Kopien

Die Prüfsummen gelten für die in `lean/YangBounds/` geladenen Dateien und ihre jeweiligen Vorlagen. Die Quellpfade sind relativ zu `erkundung/`.

| Kopie | Quelle | SHA-256 |
| --- | --- | --- |
| `SlopePolynomial.lean` | `steigung-bauplan/paket-a/SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `steigung-bauplan/paket-b/SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeErrorSpace.lean` | `steigung-bauplan/paket-d/SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `SlopeMovingRelations1.lean` | `steigung-bauplan/paket-e/SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |
| `SlopeDimensions.lean` | `steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` | `8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8` |
| `SlopeBrentFixed.lean` | `steigung-150-31/lean/paket-1/SlopeBrentFixed.lean` | `d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b` |
| `SlopeBrentMoving.lean` | `steigung-150-31/lean/paket-2/SlopeBrentMoving.lean` | `a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66` |
| `SlopeQuadratic.lean` | `steigung-150-31/lean/paket-3/SlopeQuadratic.lean` | `018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001` |
| `SlopeQuadraticBound.lean` | `steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean` | `58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a` |
| `SlopeGrowth.lean` | `steigung-150-31/lean/paket-5/SlopeGrowth.lean` | `879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe` |
| `SmallRanks.lean` | `steigung-150-31/lean/paket-5/SmallRanks.lean` | `14fba478f6aae23d7c6b773aa40e9088e98e57e5f8aa3b9daa58ed5cbe619519` |

## Laufgrenzen

Offene Pflichtaussagen gibt es keine. Der optionale T-51 `quadratic_master` wurde nicht angelegt. Ein vollständiger Projektbau, `leanchecker`, ein Comparator, GitHub Actions und numerische Läufe gehörten nicht zum lokalen Lauf.
