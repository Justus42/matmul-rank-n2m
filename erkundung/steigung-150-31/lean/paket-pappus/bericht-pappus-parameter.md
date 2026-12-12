Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren mit Parameter und binäres Verfahren für 17 Spalten

Ergänzung zu `bericht-pappus.md` auf Basis von `f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea`.
Für 15 und 16 Spalten genügt ein drittes Körperelement. Für 17 Spalten
bleibt in Charakteristik 2 die Wahl zwischen Rang 83 und 84 offen.

## Daten und Rekonstruktion

Die Eingaben liegen unter `erkundung/steigung-fuenf/pappus/`.

| Datei | SHA-256 |
|---|---|
| `3x2x15-r74-f2t.json` | `6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15` |
| `3x2x16-r79-f2t.json` | `830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d` |
| `3x2x17-r84-gf2.json` | `88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70` |

Die Listen `terms15`, `terms16` und `terms17` folgen der Reihenfolge von
`products`. Für jedes Produkt der Parameterverfahren sei D = t³(t+1)².
Für u und v separat bestimmt man das kgV der Nenner aller Einträge in
𝔽₂[t]. Dazu nimmt man für t und t+1 jeweils den größten Exponenten.
Mit diesen beiden kgV U und V speichert man die drei Matrizen
Uu, Vv und (D/(UV))w. Alle Einträge sind Polynome vom Grad höchstens
sieben. Beim binären Verfahren bleiben die Matrizen unverändert und D = 1.

Jede Matrix steht zeilenweise in einer natürlichen Zahl. Bit 8i+j enthält
den Koeffizienten von tʲ im Eintrag i, jeweils ab null gezählt. Ein
separater lokaler Abgleich hat die Zahlen wieder entpackt und für jedes
der 74, 79 und 84 Produkte die Proportionalität der Matrizen und das
Produkt der drei Faktoren durch Kreuzmultiplikation in 𝔽₂[t] kontrolliert.
Lean verwendet die eingebetteten Zahlen. Die Zuordnung zu den JSON-Dateien
liegt außerhalb des Lean-Beweises.

## Rechnung im Kernel

`PappusPolynomial` rechnet mit Listen natürlicher Koeffizienten ohne
Gradgrenze für Zwischenergebnisse. `plus` addiert komponentenweise,
`times` faltet die Koeffizienten. `value_plus` und `value_times` zeigen
die Verträglichkeit mit der Auswertung nach dem Horner-Schema.
Der Test addiert bei einem Treffer der drei Indexgleichheiten D und
verlangt ausschließlich gerade Koeffizienten. In Charakteristik 2 ist
dies äquivalent zur gewünschten Gleichheit. Für D steht die Liste
`[0, 0, 0, 1, 0, 1]`, denn t³(t+1)² = t³+t⁵.

`checkInputs` trennt die sechs Positionen der linken Matrix für
`decide +kernel`. Der bestehende Test `check` erfasst damit für m = 15,
16 und 17 jeweils 8 100, 9 216 und 10 404 Koeffizienten.
`poly_sound` wendet `value_test` in `Polynomial (ZMod 2)` bei X an
und setzt anschließend X über `specialize` auf a. Wegen a ≠ 0 und
a ≠ 1 ist D(a) ≠ 0. Die Konstruktion `algorithm` dividiert die
Ausgabematrizen durch D(a). Bei m = 17 sind alle Polynome konstant,
also kann man bei 0 auswerten.

Für Charakteristik ungleich 2 verwendet `ranks_of_third` die vorhandenen
Sätze `rank15_ne_two` und `rank16_ne_two`. Die unteren Schranken folgen
über `exact15`, `exact16` und für 17 direkt aus
`yang_plus_one_from_twelve`, dort mit 24 · 17 + 7 = 415 = 5 · 83.

## Satzköpfe

```lean
namespace MatMulRank.Pappus
variable {K : Type*} [Field K]
noncomputable def parameter15 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 15 74
noncomputable def parameter16 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 16 79
theorem rank15_parameter [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    tensorRank K 3 2 15 = 74
theorem rank16_parameter [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    tensorRank K 3 2 16 = 79
theorem ranks_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79
theorem ranks_finite [Fintype K] (h : 2 < Fintype.card K) :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79
theorem ranks_infinite (K : Type*) [Field K] [Infinite K] :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79
noncomputable def binary17 (K : Type*) [Field K] [CharP K 2] :
    BilinearAlgorithm K 3 2 17 84
theorem rank17_upper (K : Type*) [Field K] [CharP K 2] :
    tensorRank K 3 2 17 ≤ 84
theorem rank17_lower (K : Type*) [Field K] :
    83 ≤ tensorRank K 3 2 17
end MatMulRank.Pappus
```

## Lokaler Bau

Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Für den Bau wurden die Pappus-Zeilen aus `paket-a9-module.txt` mit
`.github/scripts/erkundung_pakete.py stage` nach `lean/YangBounds/`
kopiert. Die Tabelle gibt Wandzeiten an. Der Vorbau und der Bau der
Datenmodule liefen teilweise gleichzeitig.

| Schritt | Zeit |
|---|---:|
| Vorbau von `PappusRank` nach `PappusCheck` | 552,363 s |
| `PappusPolynomial` | 5,3 s |
| `PappusData15` | 47 s |
| `PappusData16` | 46 s |
| `PappusData17` | 35 s |
| `lake build` für Polynomarithmetik und Datenmodule zusammen | 142,378 s |
| `PappusParameter` | 1,5 s |
| `lake build` für alle fünf Module mit vorgebauten Datenmodulen | 3,678 s |
| `lake env lean` für den Axiomscan einschließlich `#print axioms` | 3,216 s |

## Axiome

Ausgabe des Paketwerkzeugs und von `#print axioms` für die drei
Algorithmen und die Rangsätze im letzten Lauf.

```text
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=54|nonstandard=0
'MatMulRank.Pappus.parameter15' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.parameter16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.binary17' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank15_parameter' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16_parameter' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.ranks_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.ranks_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.ranks_infinite' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank17_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank17_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```
