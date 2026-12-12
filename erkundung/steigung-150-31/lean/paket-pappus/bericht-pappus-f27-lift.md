Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren F27 über Körpern mit einem Element außerhalb von {0, 1}

Ausgangsstand ist `main` nach PR #1031 und #1032 bei
`c6ede5cb03a71f393f9899bec521f336d19b6abe`.

## Satzköpfe in `MatMulRank.Pappus`

```lean
theorem rank25_upper_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 25 ≤ 123

theorem rank25_bounds_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123
```

## Zertifikate und Rückvergleich

Alle Quellen liegen unter `erkundung/steigung-fuenf/pappus/`.
Das Skript `generate_f27_lift.py` prüft vor der Verarbeitung die SHA-256-Werte.

| JSON | Lean-Modul | SHA-256 |
| --- | --- | --- |
| `3x2x25-r123-q-f27.json` | `PappusData25Q` | `be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2` |
| `3x2x25-r123-f2t-f27.json` | `PappusData25Poly` | `906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99` |
| `3x2x25-r123-gf3-f27.json` | `PappusData25Three` | `fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35` |

Ohne Argument erzeugt das Skript die drei Dateien in der Produktreihenfolge
der JSONs. Mit `--check` liest es die gespeicherten Lean-Tripel und zerlegt
jede Zahl durch Division mit Rest. Der erste Eintrag steht jeweils an der
niedrigsten Stelle. Die Reihenfolge ist zeilenweise. Nach 6, 50 bzw. 75
Einträgen muss der Quotient null sein.

**ℚ.** Die Matrizen u und v bleiben ganzzahlig, w wird mit 6 multipliziert.
In Basis 256 steht die Ziffer 2n für n und 2n + 1 für −n − 1. Der Abgleich
dekodiert die Vorzeichen, dividiert die Ausgabeeinträge durch 6 und
vergleicht die rationalen Zahlen exakt.

**F₂(t).** Ein Byte kodiert ein Polynom, Bit i steht für den Koeffizienten
von tⁱ. Pro Produkt sucht das Skript einen Teiler s von D = t⁴ + t²,
der die Nenner von u beseitigt. Die Faktoren für u, v und w sind
s, 1 und D/s. Für jeden JSON-Eintrag n/d mit Faktor f prüft das Skript
für das aus Lean gelesene Polynom p die Gleichung p · d = f · n in F₂[t].
Zusätzlich prüft es das Produkt der drei Faktoren gegen D.

**GF(3).** Die Ziffern zur Basis 3 entsprechen direkt den Restklassen
0, 1 und 2 der JSON-Einträge.

Der Aufruf aus dem Repository-Stamm ergab

```console
$ python3 erkundung/steigung-150-31/lean/paket-pappus/generate_f27_lift.py --check
3x2x25-r123-q-f27.json: 123 terms, 16113 coefficients match
3x2x25-r123-f2t-f27.json: 123 terms, 16113 coefficients match
3x2x25-r123-gf3-f27.json: 123 terms, 16113 coefficients match
```

## Kernel-Prüfung und Übertragung

In `PappusLift25.lean` zerlegt `checkInputs` jede Rechnung nach den
sechs Positionen der linken Matrix. Pro Position prüft `decide +kernel`
50 rechte Matrixeinheiten mit je 75 Ausgabeeinträgen. Das ergibt je
Zertifikat 22 500 Identitäten.

Für die Fallunterscheidung prüft `rank25_upper_of_third` direkt, ob
2 bzw. 3 in K verschwinden. Bei diesen Primzahlen liefert
`CharP.charP_iff_prime_eq_zero` die jeweilige Charakteristik.

- In Charakteristik 2 liefert die Voraussetzung ein a ≠ 0, 1.
  Dann ist D(a) = a²(a + 1)² ≠ 0. Mit `poly25_check` und `poly_sound`
  lässt sich das Verfahren bei t = a auswerten.
- In Charakteristik 3 überträgt `three_cast_sound` die Rechnung
  `gf3_25_check` über den Homomorphismus aus `ZMod 3` nach K.
- Im verbleibenden Fall ist 6 = 2 · 3 ≠ 0. `q25_sound` überträgt
  `q25_check` über `Int.castRingHom K`. Der Konstruktor `algorithm`
  dividiert die Ausgabekoeffizienten durch den Faktor 6.

Jeder Zweig liefert einen Algorithmus mit 123 Produkten.
Für R = tensorRank K 3 2 25 ergibt `yang_plus_one_from_twelve`
die Ungleichung 607 ≤ 5R. Mit `omega` folgt 122 ≤ R.
Der genaue Rang bleibt offen.

## GitHub Actions und Axiome

Die Läufe auf [PR #1034](https://github.com/Justus42/matmul-rank-n2m/pull/1034)
zum Commit `4cf1ab96069eb02bb9709528fbb11d4c566d4129` umfassen den
[Paketbau mit Axiomprüfung](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49030986324)
und den [Projektbau](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49030986332).

Ausgabe von `#print axioms` im Paketlauf

```text
'MatMulRank.Pappus.rank25_upper_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank25_bounds_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Beide Läufe waren erfolgreich. Der Paketlauf meldet für das gesamte Modul
`YangBounds.PappusLift25` eine Bauzeit von 90 Sekunden.
