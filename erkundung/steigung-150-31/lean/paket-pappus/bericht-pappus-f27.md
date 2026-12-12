Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren F27 für 25 Spalten in Charakteristik 11

Ausgangsstand ist `main` nach PR #1027 bei
`7ef3aacdbebe7d67147e34fe849f0dab283505f5`.

## Satzköpfe in `MatMulRank.Pappus`

```lean
theorem rank25_upper_char11 (K : Type*) [Field K] [CharP K 11] :
    tensorRank K 3 2 25 ≤ 123

theorem rank25_bounds_char11 (K : Type*) [Field K] [CharP K 11] :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123
```

In `PappusEleven.lean` prüft `check25` mit `decide +kernel` in einem Aufruf
für 300 Paare von Matrixeinheiten jeweils 75 Ausgabeeinträge. Die 22 500
Identitäten gelten modulo 11. `eleven_sound` rechtfertigt den Resttest von
`gf11Ops` in `ZMod 11`. Über `ZMod.castHom` überträgt `eleven_cast_sound`
die Rechnung auf jeden Körper K der Charakteristik 11.

`algorithm terms25 (eleven_cast_sound K) check25` liefert einen Algorithmus vom Typ
`BilinearAlgorithm K 3 2 25 123`. Für die Untergrenze ergibt
`yang_plus_one_from_twelve K 25` mit dem Nachweis von 12 ≤ 25
die Ungleichung 607 ≤ 5R für R = tensorRank K 3 2 25.
Daraus folgt mit `omega` die Schranke 122 ≤ R. Der genaue Rang bleibt offen.

## Abgleich der Lean-Daten mit dem JSON

Quelle ist `erkundung/steigung-fuenf/pappus/3x2x25-r123-gf11-f27.json`
mit SHA-256 `1f4037fbe8cf7978a3522817564cc1ec8aa60d0a567775a738330fbac955f8cc`.

`generate_f27.py` prüft den Hash und erzeugt `terms25` in
`PappusData25.lean` in der Produktreihenfolge des JSON. Pro Tripel
kodiert das Skript die Matrizen u, v und w jeweils zeilenweise zur Basis 11.
Der erste Eintrag steht an der niedrigsten Stelle.

Der folgende Aufruf aus dem Repository-Stamm liest die Lean-Datei ohne
Neuerzeugung. Er zerlegt jede Zahl mit `divmod`, vergleicht jede Ziffer
mit dem entsprechenden Matrixeintrag und prüft, dass kein Restquotient
übrig bleibt. Die 123 Tripel enthalten jeweils 6 + 50 + 75 Einträge.

```console
$ python3 erkundung/steigung-150-31/lean/paket-pappus/generate_f27.py --check
123 terms, 16113 coefficients match 3x2x25-r123-gf11-f27.json
```

## GitHub Actions

Die erfolgreichen Läufe zu `a6ba756c8ea37eeb9ce94c90ff300a6154910bf9` auf dem
[PR-Zweig](https://github.com/Justus42/matmul-rank-n2m/pull/1028) umfassen
den [Paketbau mit Axiomprüfung](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49019473706)
und den [Projektbau](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49019473398).

## Ausgabe von `#print axioms`

```text
'MatMulRank.Pappus.rank25_upper_char11' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank25_bounds_char11' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Der Paketlauf meldet für das gesamte Modul `YangBounds.PappusEleven`
21 Sekunden Bauzeit. Für `check25` führt die Axiomprüfung nur `propext` auf.
