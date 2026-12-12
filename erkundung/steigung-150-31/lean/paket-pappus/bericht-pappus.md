Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Zertifikate für die Pappus-Verfahren

Grundlage ist `main` bei `397a7ae2e1efca1247822397595f451ed9d9db5a`. Die Ergänzung des Auftrags um das rationale Verfahren für m = 16 ist enthalten.

## Satzköpfe

Die folgenden Deklarationen stehen im Namensraum `MatMulRank.Pappus`. Die Ränge und Algorithmen verwenden die Definitionen aus `MatMulRank.Definitions`.

```lean
variable {K : Type*} [Field K]

noncomputable def alg15 : BilinearAlgorithm (ZMod 3) 3 2 15 74
noncomputable def alg16 : BilinearAlgorithm (ZMod 3) 3 2 16 79

theorem rank15_zmod : tensorRank (ZMod 3) 3 2 15 = 74
theorem rank16_zmod : tensorRank (ZMod 3) 3 2 16 = 79

theorem rank15_ne_two (h : ringChar K ≠ 2) : tensorRank K 3 2 15 = 74
theorem rank16_ne_two (h : ringChar K ≠ 2) : tensorRank K 3 2 16 = 79

theorem rank15_three [CharP K 3] : tensorRank K 3 2 15 = 74
theorem rank16_three [CharP K 3] : tensorRank K 3 2 16 = 79

theorem rank15_four [CharP K 2] (ω : K) (h : ω ^ 2 + ω + 1 = 0) :
    tensorRank K 3 2 15 = 74
theorem rank16_four [CharP K 2] (ω : K) (h : ω ^ 2 + ω + 1 = 0) :
    tensorRank K 3 2 16 = 79
```

Die zugehörigen Verfahren heißen `dyadic15`, `dyadic16`, `three15`, `three16`, `four15` und `four16`. Die Aussage in Charakteristik 2 setzt das angegebene ω voraus. Sie liefert insbesondere keine Aussage über den Primkörper mit zwei Elementen.

## Herkunft und Kodierung

Alle Daten stammen aus `erkundung/steigung-fuenf/pappus/`. Die Tabelle enthält die SHA-256-Werte der unveränderten Dateien.

| Datei | SHA-256 |
|---|---|
| `3x2x15-r74-gf3.json` | `ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b` |
| `3x2x16-r79-gf3.json` | `9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467` |
| `3x2x15-r74-q.json` | `9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1` |
| `3x2x16-r79-q.json` | `2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93` |
| `3x2x15-r74-gf4.json` | `bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b` |
| `3x2x16-r79-gf4.json` | `bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902` |

Jeder Eintrag von `products` ergibt ein Tripel natürlicher Zahlen in der Reihenfolge u, v, w. Die Ziffer an Stelle i · Breite + j ist der Eintrag (i,j), beginnend mit der niedrigsten Stelle. Die Reihenfolge der Produkte bleibt erhalten. Ein separater Rückvergleich in Python hat alle Tripel dekodiert und jeden Eintrag mit den JSON-Daten einschließlich der folgenden Skalierung verglichen. Die Lean-Rechnung verwendet nur die eingebetteten Tripel.

* **GF(3)** verwendet Basis 3. Die Rechnung summiert Produkte in ℕ und vergleicht den Rest modulo 3. `three_sound` wertet in `ZMod 3` aus. `three_cast_sound` transportiert diese Auswertung mit `ZMod.castHom` nach K.
* **Rationale Daten** verwenden Basis 256. Für jedes Produkt seien a und b die größten Nenner in u und v. Die drei ganzzahligen Faktoren sind a · u, b · v und (8 / (a · b)) · w. Eine ganze Zahl z erhält für z ≥ 0 den Code 2z und sonst den Code −2z − 1. Beide Rechnungen in ℤ ergeben das Achtfache des Multiplikationstensors. `dyadic_sound` verwendet `Int.castRingHom` und leitet aus der Charakteristik ab, dass 8 in K von null verschieden ist. Die Ausgabematrix jedes Produkts wird durch 8 geteilt.
* **GF(4)** verwendet Basis 4. Die Ziffern 0, 1, 2, 3 stehen für 0, 1, ω, 1 + ω. Die Rechnung führt Paare natürlicher Koeffizienten mit der Relation ω² = ω + 1. Sie reduziert beide Komponenten erst beim Vergleich modulo 2. `four_sound` rechtfertigt diese Auswertung direkt in K.

## Vom Koeffizientenvergleich zum Rang

Für die Matrixeinheiten an (i,j) und (k,l) vergleicht `check` an jeder Ausgabestelle (p,q) die Summe der Produkte u[i,j] · v[k,l] · w[p,q] mit dem Sollwert. Dieser ist bei i = p, j = k und l = q der gemeinsame Faktor d, sonst null. Für m = 15 sind es 8 100 Vergleiche, für m = 16 sind es 9 216. Alle sechs Rechnungen laufen mit `decide +kernel`.

`dot_sum` begründet das Überspringen von Produkten mit einer Nullziffer in einem der beiden Eingabefaktoren. `coefficient` liefert die Summenformel über `Fin`. In `algorithm` werden die beiden Linearformen ausmultipliziert und die Summen vertauscht. Nach Division durch d bleibt die Eintragsformel für A · B übrig.

`exact15` und `exact16` verwenden für die obere Schranke `tensorRank_eq_yangBounds`, `BilinearAlgorithm.toYangBounds` und `YangBounds.tensorRank_le`. Für die untere Schranke liefert `MatMulRank.yang_plus_one_from_twelve` jeweils 367 ≤ 5R bzw. 391 ≤ 5R. Ganzzahlig folgt R ≥ 74 bzw. R ≥ 79.

## Lokaler Bau

Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Der lokale Lauf verwendet den neuen Abschnitt der Modulliste und das Skript `.github/scripts/erkundung_pakete.py` aus dem Paket-Workflow. Die Kopien unter `lean/YangBounds/` dienen nur dem Bau. Die Zeiten sind Wandzeiten, parallel laufende Module überschneiden sich.

| Schritt | Zeit |
|---|---:|
| Vorbau von `MatMulRank.YangPlusOneBundle` mit Mathlib-Cache | 290,934 s |
| `PappusCheck` | 1,1 s |
| `PappusThreeSmall` | 3,1 s |
| `PappusThreeLarge` | 3,3 s |
| `PappusThree` | 0,614 s |
| `PappusDyadic` | 10 s |
| `PappusFour` | 10 s |
| `PappusRank` | 0,825 s |
| `lake build` für alle sieben neuen Module zusammen, nach Vorbau | 17,639 s |
| `lake env lean` für den Axiomscan mit zusätzlichen `#print axioms` | 3,344 s |

## Axiomausgabe

Der Workflow-Scan umfasst auch automatisch erzeugte Hilfssätze. Es folgen die Zusammenfassung und die direkte Lean-Ausgabe für die benannten Sätze und Algorithmen.

```text
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=56|nonstandard=0
'MatMulRank.Pappus.dot_sum' depends on axioms: [propext, Quot.sound]
'MatMulRank.Pappus.coefficient' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.form' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.algorithm' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.q15_check' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.q16_check' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.dyadic_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.dyadic15' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.dyadic16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.four_sound' depends on axioms: [propext, Quot.sound]
'MatMulRank.Pappus.gf4_15_check' depends on axioms: [propext]
'MatMulRank.Pappus.gf4_16_check' depends on axioms: [propext]
'MatMulRank.Pappus.four15' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.four16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.exact15' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.exact16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank15_zmod' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16_zmod' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank15_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank15_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank15_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.three_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.alg15' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.alg16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.three_cast_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.three15' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.three16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.gf3_16_check' depends on axioms: [propext]
'MatMulRank.Pappus.gf3_15_check' depends on axioms: [propext]
```
