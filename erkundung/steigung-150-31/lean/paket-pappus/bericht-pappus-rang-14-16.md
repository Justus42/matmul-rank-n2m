Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren für 14 und 16 Spalten

## Ziel 7 · Rang 69 mit einem dritten Körperelement

Basis ist `main` bei `1d1f6e750b02c7be2d538f4b3985073f5f3edf74`.
Für jeden Körper K mit einem Element außerhalb von {0, 1} liefert
`rank14_of_third` den Rang 69. Für den Körper mit zwei Elementen
liefert der Beweis nur die untere Schranke.

### Satzköpfe und Konstruktionen

```lean
namespace MatMulRank.Pappus
variable {K : Type*} [Field K]

theorem q14_check : check qOps 14 q14 = true
theorem check14 : check (polyOps denom) 14 terms14 = true

noncomputable def dyadic14 (h : ringChar K ≠ 2) : BilinearAlgorithm K 3 2 14 69
noncomputable def parameter14 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 14 69

theorem exact14 (alg : BilinearAlgorithm K 3 2 14 69) : tensorRank K 3 2 14 = 69
theorem rank14_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 14 = 69
end MatMulRank.Pappus
```

### Daten und Rekonstruktion

Beide Dateien stammen aus `erkundung/steigung-fuenf/pappus/`.

| Datei | SHA-256 |
|---|---|
| `3x2x14-r69-q-m7.json` | `e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec` |
| `3x2x14-r69-f2t-m7.json` | `ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2` |

`PappusData14` übernimmt die Reihenfolge von `products`. Für jedes
Produkt seien V und W die kgV der Eintragsnenner in v und w. Gespeichert
werden ((D/(VW))u, Vv, Ww). Der Restfaktor liegt auf u, damit jeder
Eintrag in ein Byte passt. Jede Matrix wird zeilenweise gepackt,
beginnend mit der niedrigsten Stelle zur Basis 256.

- Für `q14` gilt D = 8. Die Nenner sind Zweierpotenzen. Der Code für
  eine ganze Zahl z ist 2z für z ≥ 0 und −2z−1 für z < 0.
- Für `terms14` gilt D = t³(t+1)² = t⁵+t³ in 𝔽₂[t]. Für das kgV
  nimmt man je den größten Exponenten von t und t+1. Bit j eines
  Bytes ist der Koeffizient von tʲ, beginnend bei j = 0.

Ein separater lokaler Abgleich hat die Zahlen aus der Lean-Datei
entpackt und durch Kreuzmultiplikation für jedes Produkt die drei
Proportionalitäten zu den JSON-Matrizen sowie das Produkt D der
Skalierungsfaktoren kontrolliert. Auch die direkte Summe der skalierten
Tensorprodukte ergab in beiden Fällen D mal den Multiplikationstensor.
Die Zuordnung zur JSON-Datei liegt außerhalb des Lean-Beweises.

### Rechnung im Kernel und Rang

`decide +kernel` kontrolliert pro Liste 6 · 28 · 42 = 7 056 Koeffizienten.
Für die Polynome zerlegt `checkInputs` die Rechnung nach den sechs
Einträgen der linken Eingabe. In Charakteristik 2 wertet `poly_sound`
bei a aus. Wegen a ≠ 0 und a ≠ 1 gilt D(a) ≠ 0. In anderer
Charakteristik überträgt `dyadic_sound` die Rechnung über ℤ nach K,
wo 8 ≠ 0 ist. `algorithm` dividiert jeweils die Ausgabematrizen durch
den gemeinsamen Faktor.

In `PappusRank14` liefert `YangBounds.tensorRank_le` die obere Schranke.
Für die untere ergibt `yang_plus_one_from_twelve K 14` die Ungleichung
343 ≤ 5 · R. Wegen 5 · 68 = 340 folgt 69 ≤ R.

## Ziel 8 · Rang 79 über jedem Körper

`PappusBinary16` übernimmt alle 79 Produkte aus
`erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json`
(SHA-256 `ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef`).
Die Einträge 0 und 1 sind konstante Polynome in derselben Bytekodierung
wie bei `terms14`. Reihenfolge und Matrizen bleiben unverändert.
Ein separater lokaler Abgleich hat alle Bytes mit der Eingabe verglichen
und die 192 Matrixeinheitenpaare mit je 48 Ausgabeeinträgen nachgerechnet.

`binary16_check` kontrolliert alle 9 216 Koeffizienten im Kernel.
Der Nenner ist konstant 1. Die Auswertung bei 0 funktioniert auch in 𝔽₂.
`exact16` verwendet `yang_plus_one_from_twelve K 16`, also 391 ≤ 5 · R
und damit 79 ≤ R. Für Charakteristik ungleich 2 verwendet `rank16`
den vorhandenen Satz `rank16_ne_two`.

### Satzköpfe und Konstruktion

```lean
namespace MatMulRank.Pappus

theorem binary16_check : check (polyOps [1]) 16 binaryTerms16 = true
noncomputable def binary16 (K : Type*) [Field K] [CharP K 2] :
    BilinearAlgorithm K 3 2 16 79
theorem rank16_binary (K : Type*) [Field K] [CharP K 2] :
    tensorRank K 3 2 16 = 79
theorem rank16 (K : Type*) [Field K] : tensorRank K 3 2 16 = 79

end MatMulRank.Pappus
```

## Lokaler Bau

Lean 4.36.0 mit Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Für die Läufe wurden die neuen Module und ihre Paketabhängigkeiten
aus der Modulliste nach `lean/YangBounds/` kopiert. Die Modulzeiten
stammen aus den Ausgaben von Lake. Die Läufe überlappten teilweise.

| Schritt | Wandzeit |
|---|---:|
| `PappusData14` | 42 s |
| `PappusRank14` | 4,9 s |
| `PappusBinary16` | 9,3 s |
| Erneuter gemeinsamer Bau mit vorgebauten Modulen | 1,309 s |
| `lake env lean` für Axiomscan und `#print axioms` | 10,630 s |

## Axiome

Ausgabe für die drei neuen Module und ihre Konstruktionen und Rangsätze.

```text
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=25|nonstandard=0
'MatMulRank.Pappus.dyadic14' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.parameter14' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.exact14' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank14_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.binary16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16_binary' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16' depends on axioms: [propext, Classical.choice, Quot.sound]
```
