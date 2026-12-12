Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren mit 89 Produkten und Rangschranke für Spaltenblöcke

Ausgangsstand ist `main` nach PR #1028 bei
`5212db62e8c4f38c2d8e73dfd8f6abeb5365bc7b`.

## Satzköpfe in `MatMulRank.Pappus`

```lean
theorem rank18_upper (K : Type*) [Field K] : tensorRank K 3 2 18 ≤ 89

theorem upper_bound_floor16 (K : Type*) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m - m / 16
```

## Datenabgleich

Die Quelle `erkundung/steigung-fuenf/pappus/3x2x18-r89-gf2.json` hat
SHA-256 `897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c`.

`generate_b89.py` prüft den Hash und schreibt die 89 Produkte in ihrer
JSON-Reihenfolge als `binaryTerms18` nach `PappusData18.lean`. Jeder
Eintrag steht für ein konstantes Polynom über F₂. Entsprechend der
Basis 256 von `polyOps` belegt er ein Byte. Die Matrizen u, v und w
werden zeilenweise kodiert, der erste Eintrag im niedrigsten Byte.

Mit `--check` liest das Skript die Tripel aus der vorhandenen Lean-Datei.
Es vergleicht durch wiederholte Division mit Rest durch 256 jedes Byte
mit dem zugehörigen Matrixeintrag und prüft, dass der letzte Quotient
null ist. Die 89 Produkte enthalten jeweils 6 + 36 + 54 Einträge.
Der Aufruf aus dem Repository-Stamm ergab

```console
$ python3 erkundung/steigung-150-31/lean/paket-pappus/generate_b89.py --check
89 terms, 8544 coefficients match 3x2x18-r89-gf2.json
```

## Rechnung und Spaltenaddition

In `PappusBinary18.lean` zerlegt `checkInputs` die Prüfung von
`check (polyOps [1]) 18 binaryTerms18` nach den sechs Positionen der
linken Matrix. Für jede Position prüft `decide +kernel` die 36 rechten
Eingaben mit je 54 Ausgabeeinträgen, insgesamt 11 664 Identitäten.
Mit `poly_sound` bei 0 und Nenner `[1]` erhält man den Algorithmus
über jedem Körper der Charakteristik 2.

Hat K ein Element außerhalb von {0, 1}, liefert `upper_bound_floor13`
bei 18 Spalten die Schranke 90 − 1 = 89. Für allgemeines m folgt
die zweite Schranke aus ⌊m/13⌋ ≥ ⌊m/16⌋.

Andernfalls gilt 1 + 1 = 0, denn 1 + 1 = 1 würde 1 = 0 erzwingen.
Damit hat K Charakteristik 2 und `rank18_upper_char2` ist anwendbar.
Die starke Induktion in `PappusFloor16.lean` verwendet für 3 bis 15
Spalten `hopcroft_kerr` und für 16, 17 und 18 Spalten die Schranken
79, 84 und 89 aus `rank16`, `rank17_upper` und `rank18_upper_char2`.
Ab m = 19 bleiben nach Abtrennen von 16 Spalten mindestens 3 Spalten.
Mit `rank_add_columns` und der Induktionsannahme erhält man

```text
79 + 5(m − 16) − ⌊(m − 16)/16⌋ = 5m − ⌊m/16⌋.
```

## GitHub Actions und Axiome

Die Läufe für `c7942865f6b33c66ce6dc432409ee95772f35769` auf
[PR #1031](https://github.com/Justus42/matmul-rank-n2m/pull/1031)
umfassen den [Paketbau mit Axiomprüfung](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49028094405)
und den [Projektbau](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49028094415).

Ausgabe von `#print axioms` im Paketlauf

```text
'MatMulRank.Pappus.rank18_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.upper_bound_floor16' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Der Paketlauf meldet für das gesamte Modul `PappusBinary18` 17 Sekunden
Bauzeit. Für `binary18_check` nennt er `propext` und `Quot.sound`.
