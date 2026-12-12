Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren für 13 Spalten

Basis ist `main` bei `ebdc4e846666a4fb5983f45df5814c1579be7496`.

Für jeden Körper mit einem Element außerhalb von {0, 1} liefert
`rank13_of_third` den Rang 64. Für den Körper mit zwei Elementen
liefert die Rechnung nur die Untergrenze. Aus Claim A folgt bei
m = 13 die Ungleichung 319 ≤ 5R und damit 64 ≤ R. Die Obergrenze
kommt in beiden Zweigen aus einem Verfahren mit 64 Produkten.

## Satzköpfe und Konstruktionen

```lean
namespace MatMulRank.Pappus
open Polynomial
variable {K : Type*} [Field K]

theorem q13_check : check qOps13 13 q13 = true

theorem check13 : check (polyOps denom13) 13 terms13 = true

theorem dyadic13_sound (h : (2 : K) ≠ 0) :
    Sound qOps13 (Int.castRingHom K) (16 : K)

theorem denom13_ne_zero [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    specialize a (value X denom13) ≠ 0

noncomputable def dyadic13 (h : (2 : K) ≠ 0) : BilinearAlgorithm K 3 2 13 64

noncomputable def parameter13 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 13 64

theorem exact13 (alg : BilinearAlgorithm K 3 2 13 64) : tensorRank K 3 2 13 = 64

theorem rank13_ne_two (h : (2 : K) ≠ 0) : tensorRank K 3 2 13 = 64

theorem rank13_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 13 = 64

theorem upper_bound_floor13 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - m / 13

end MatMulRank.Pappus
```

## Eingaben und Rekonstruktion

Beide Dateien liegen unter `erkundung/steigung-fuenf/pappus/`.

| Datei | SHA-256 |
| --- | --- |
| `3x2x13-r64-q-from3.json` | `e3919a9e7778e2ca87ec2d44c54d1b5c3301a558be723178a4ddf9680d677687` |
| `3x2x13-r64-f2t-g2-readable.json` | `e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e` |

`PappusData13` behält die Reihenfolge von `products` bei. Je Produkt
seien U, V, W die kgV der Eintragsnenner der drei Matrizen. Die
gemeinsame Skalierung D ist das kgV der 64 Produkte UVW. Die Listen
enthalten ((D/(VW))u, Vv, Ww). Jede Matrix wird zeilenweise ab dem
niedrigstwertigen Byte zur Basis 256 gepackt.

- **Dyadisch.** Die Eintragsnenner teilen 8. Bei zwei Produkten ist
  (U,V,W) = (1,2,8), daher D = 16. Der Code für z ist 2z für z ≥ 0
  und −2z−1 für z < 0. `qOps13` übernimmt die Arithmetik von `qOps`
  und testet auf die Skalierung 16. Diese ist als vierte Potenz
  von 2 in jedem Körper mit 2 ≠ 0 invertierbar.
- **Charakteristik 2.** Die Eintragsnenner teilen t²(t+1)². Für das
  Produkt der drei kgV erreichen die Exponenten von t und t+1
  jeweils höchstens 2 und 4. Beim 52. Produkt (ab 1) sind es 1 und 4.
  Daher D = t²(t+1)⁴ = t⁶+t². Bit j codiert den Koeffizienten von tʲ.
  `denom13_ne_zero` zeigt, dass D bei t = a für a ≠ 0 und a ≠ 1
  nicht verschwindet. `poly_sound` überträgt die Identität durch
  Auswertung nach K.

Ein separater lokaler Abgleich hat beide Listen aus der Lean-Datei
entpackt und in ℚ bzw. 𝔽₂(t) für jedes Produkt die drei
Proportionalitäten zu den JSON-Matrizen und das Produkt D der Faktoren
kontrolliert. Der JSON-Abgleich liegt außerhalb von Lean. Im Kernel
prüft `decide +kernel` für jede Liste alle 6 · 26 · 39 = 6084
Koeffizienten der skalierten Tensoridentität. Im Polynomfall zerlegt
`checkInputs` die Rechnung nach den sechs linken Eingabekoordinaten.

## Blockschranke

`upper_bound_floor13` verwendet natürliche Division. Für 3 ≤ m < 13
greift `hopcroft_kerr`. Bei den Breiten 13, 14 und 15 sparen die
Ränge 64, 69 und 74 jeweils ein Produkt gegenüber 5m. Ab m = 16
zerlegt `rank_add_columns` die Spalten in 13 und m − 13. Die Restbreite
ist mindestens 3 und der Quotient sinkt um genau eins. Damit erfasst
die starke Induktion auch die Reste 1 und 2.

## Lokaler Bau

Lean 4.36.0 mit dem Mathlib-Stand des Manifests. Die Modulliste wurde
mit `erkundung_pakete.py stage` kopiert. Der lokale Lauf umfasste
die drei neuen Module und ihre Abhängigkeiten. Die Modulzeiten
stammen aus Lake. Die temporären Kopien wurden danach entfernt.

| Schritt | Dauer |
| --- | ---: |
| PappusData13 | 48 s |
| PappusRank13 | 2,7 s |
| PappusFloor13 | 1,3 s |
| Vorlauf mit PappusData13 und PappusFloor | 53,461 s |
| Gemeinsamer Bau mit vorgebautem PappusData13 | 5,883 s |
| Lean-Lauf des generierten Axiomscans | 5,736 s |
| Separater Importtest beider Endaussagen mit Axiomausgabe | 2,060 s |

## Axiomausgabe

```text
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=25|nonstandard=0
'MatMulRank.Pappus.q13_check' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.check13' depends on axioms: [propext, Quot.sound]
'MatMulRank.Pappus.rank13_ne_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank13_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.upper_bound_floor13' depends on axioms: [propext, Classical.choice, Quot.sound]
```
