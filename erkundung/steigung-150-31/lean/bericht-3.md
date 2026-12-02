Außerhalb der Stufen, ungeprüft, kein Status.

# Quadratische Brent-Kopplung

Grundlage des Laufs war `main` bei `c5954c5be98f364f313f11b6b40ed658e396a898` mit den Paketen aus PR 386 und 389 sowie den quadratischen Quellen aus PR 390. Die Satzköpfe T-40 bis T-48 im Nachtrag stimmen wörtlich mit der geladenen Datei überein. Im älteren Bauplan ist `HE` als Bild des Kerns von `psi` im Umgebungsraum notiert. In Paket 3 bezeichnet `HE` den Kern in `H` selbst. `heInAmbient` bildet ihn in den Umgebungsraum ab. Das verwendet denselben Raum und dieselbe Dimension. [Nachtrag](bauplan-606.md) · [Lean-Datei](paket-3/SlopeQuadratic.lean) · [Älterer Bauplan](bauplan.md)

## Aussagen aus Paket 3

`A` steht für die vom Dateilauf ausgegebene Liste `[propext, Classical.choice, Quot.sound]`.

| Aussage | Name in `YangBounds.Slope.Brent` | Stand | `#print axioms` |
| --- | --- | --- | --- |
| T-40 · Q12 | `quadratic_target_bound` | `dim HP₂ ≤ n + 5v` geladen | A |
| T-41 · Q17 | `quadratic_witness_injective` | Injektivität mit drei Zeilenfehlern auf Ω und Syzygienfehler auf Y geladen | A |
| T-42 · Q18 | `quadratic_kernel_bound` | `dim K₂(H_e) ≤ qY + 3 dim EE` geladen | A |
| T-43 · L5 | `rank_directional_H_eq` | `bE + rE = rk F_λ\|H` geladen | A |
| T-44 · Q19 | `directional_omega_rank` | `dim(E_λ ∩ U) = epsilon − nu` geladen | A |
| T-45 · Q19 | `moving_joint_budget` | Gemeinsames Budget `bE + rE ≤ 2 epsilon − nu` geladen | A |
| T-46 · E_e | `rank_EE_le` | `dim EE ≤ 2 rE` geladen | A |
| T-47 · Q20 | `Y_error_bound` | `qY ≤ 4 nu + hStar` über `Fam.delta` geladen | A |
| T-48 · Richtung | `exists_good_direction` | Ein konstanter Parameter für die Nichtnullbedingungen und die Ränge in beiden Büscheln geladen | A |
| Hilfssatz | `a_mul_H_mem_J` | Zugehörigkeit von `aᵢ h` zu `J` für `h ∈ H` geladen | A |

Für Q17 legt `symmSix` die sechs Koeffizienten in einer symmetrischen Matrix mit verdoppelter Diagonale ab. Die Zeilenkontraktion ergibt eine Syzygie. Bei verschwindendem Zeugen liegt ihr erster Fehler im disjunkten Schnitt von `K′` und `Z`. Nach der globalen Θ-Injektivität folgt die zeilenweise Θ-Injektivität. Q18 beschränkt die Ausgaben auf `EE|Ω` und das erste Fehlerbild auf `Y`. Q20 verwendet Rang-Nullität auf `cube H` und die vorhandene Kerndimensionsschranke für `Fam.delta`. Die gemeinsame Richtung aus T-48 wird aus dem konstanten Körper gewählt. Der Beweis vereinigt die endlich vielen Ausnahmen aus beiden Rangbüscheln und die Nullbedingungen von `cLam` auf Ω. [Q17–Q21](../quadratisch/chatgpt-2-606-125.md)

## Folgepaket

Die Kopfprüfung benutzt `#check (∀ …, …)` mit den Abschnittsbindern aus dem Nachtrag. Zwei isolierte Lean-Beispiele über `ℤ` verifizieren die Koeffizientenrechnung von den Dimensions- und Rangungleichungen zu Q21 und von Q21 zur Länge.

| Aussage | Stand | `#print axioms` |
| --- | --- | --- |
| T-49 | Typ der quadratischen Dimensionsrechnung elaboriert | Keine Deklaration |
| T-50 | Typ von DIM3 elaboriert | Keine Deklaration |
| T-51 | Typ von Q21 elaboriert, isolierte Arithmetik ausgeführt | Keine Deklaration |
| T-52 | Typ der skalierten Längenschranke elaboriert | Keine Deklaration |
| T-53 | Typ der allgemeinen Längenschranke elaboriert | Keine Deklaration |
| T-54 | Typ der Schranke in `YangBounds` elaboriert | Keine Deklaration |
| T-55 | Öffentlicher Lösungs-Satztyp elaboriert | Keine Deklaration |
| T-56 | Öffentlicher Challenge-Satztyp getrennt mit gemeinsamem Definitionsblock elaboriert | Keine Deklaration |

## Lean-Lauf und Kopien

Lean war `4.36.0` für `x86_64-unknown-linux-gnu`, Release, Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib war auf Tag `v4.36.0`, Commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

| Befehl aus `lean/` der separaten Projektkopie | Exitcode |
| --- | --- |
| `lake env lean --version` | 0 |
| `git -C .lake/packages/mathlib rev-parse HEAD` | 0 |
| `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` | 0 |
| `lake exe cache get Mathlib.LinearAlgebra.Charpoly.Basic` | 0 |
| `lake env lean YangBounds/SlopeQuadratic.lean` | 0 |
| `lake build +YangBounds.SlopeQuadratic` | 0 |
| `lake env lean /workspace/work/lean-tools/QuadraticPlanHeads.lean` | 0 |
| `lake env lean /workspace/work/lean-tools/QuadraticChallengeHead.lean` | 0 |
| `cmp <(tail -1 /workspace/work/lean-tools/quad-plan.log) <(head -1 /workspace/work/lean-tools/quad-challenge.log)` | 0 |
| `lake env lean /workspace/work/lean-tools/QuadraticArithmetic.lean` | 0 |
| `sha256sum YangBounds/Slope{Polynomial,Frame,ErrorSpace,MovingRelations1,Dimensions,BrentFixed,BrentMoving,Quadratic}.lean` | 0 |
| `git diff --exit-code HEAD -- lakefile.toml lake-manifest.json` | 0 |

Jeder Kopierbefehl endete mit Exitcode 0. Der Bytevergleich der acht Kopien und der Vergleich der neun Satzköpfe endeten ebenfalls mit Exitcode 0.

```sh
cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean YangBounds/SlopeDimensions.lean
cp ../erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean YangBounds/
cp ../erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean YangBounds/
cp ../erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean YangBounds/
```

| Temporäre Datei in `lean/YangBounds/` | SHA-256 der Kopie und der Vorlage |
| --- | --- |
| `SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |
| `SlopeDimensions.lean` | `8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8` |
| `SlopeBrentFixed.lean` | `d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b` |
| `SlopeBrentMoving.lean` | `a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66` |
| `SlopeQuadratic.lean` | `018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001` |
| Definitionsblock im temporären Challenge-Kopflauf und in den beiden Vorlagen, einschließlich Markierungszeilen, ohne abschließenden Zeilenumbruch | `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de` |

## Wörtliche Ausgabe von `#print axioms`

```text
'YangBounds.Slope.Brent.quadratic_target_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quadratic_witness_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.quadratic_kernel_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.rank_directional_H_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.directional_omega_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.moving_joint_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.rank_EE_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.Y_error_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.exists_good_direction' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.a_mul_H_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Laufgrenzen

In `SlopeQuadratic.lean` gibt es keine `sorry`-Stellen, keine neu deklarierten Axiome und kein `native_decide`. Für T-56 ist ein `sorry` am künftigen separaten Challenge-Satzplatz vorgesehen. Der ausgeführte Challenge-Kopflauf verwendet `#check`.

Die formale Zusammensetzung von Q21 und die Rangbrücke zum neuen Endsatz sind Gegenstand von Paket 4. Vollständiger Projektbau, `leanchecker`, Palomar-Comparator, GitHub Actions und eine numerische Gegenprobe zur neuen Schranke wurden nicht ausgeführt.
