Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Blöcke und allgemeine obere Schranke

Basis ist `main` bei `1d8802111fd9ae588da694fb7a0eb8dac891b205`.

## Ziel 9

Für eine Breite von 14, 15 oder 16 spart der jeweilige Pappus-Block
genau ein Produkt gegenüber der Schranke 5m. Ab Breite 17 zerlegt
`upper_bound_floor14` die Spalten in 14 und m − 14. Der zweite Block
hat mindestens drei Spalten und sein Quotient bei Division durch 14
ist um eins kleiner. Die starke Induktion endet bei 14, 15 oder 16
oder bei einer Breite zwischen 3 und 13. Im letzten Fall greift
`hopcroft_kerr`. Damit entfällt jeder Bedarf an Schranken für einzelne
Spalten oder Spaltenpaare. Die Division im Satz ist natürliche Division.

`YangBounds.tensorRank_le_add_columns` steht bereits in
`paket-8/Upper3x2x9.lean`. Die Modulliste nimmt diese Abhängigkeit vor
den neuen Dateien auf. `rank_add_columns` überträgt den Satz mit
`MatMulRank.tensorRank_eq_yangBounds` auf die Rangdefinition der
Pappus-Sätze. Die Suche nach Hopcroft–Kerr ergab nur einzelne Breiten.
Der neue Satz für alle m ≥ 3 fügt an die Basisfälle 3, 4 und 5 jeweils
Dreierblöcke an. Er braucht kein drittes Körperelement.

### Satzköpfe

```lean
namespace MatMulRank.Pappus

theorem rank_add_columns (K : Type*) [Field K] (m n : ℕ) :
    tensorRank K 3 2 (m + n) ≤ tensorRank K 3 2 m + tensorRank K 3 2 n

theorem hopcroft_kerr (K : Type*) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m

theorem upper_bound_floor14 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - m / 14

end MatMulRank.Pappus
```

### Daten und Reproduktion

Für Breite 3 sind die ersten 15 Produkte des Sechser-Verfahrens auf
die ersten drei Spalten von v und w eingeschränkt. Der entsprechende
Algorithmus in `Upper3x2x9` ist privat. Für Breite 5 werden alle 25
Produkte übernommen. Für Breite 4 lässt sich die temporäre JSON aus
dem Repo-Stamm wie folgt erzeugen.

```sh
PYTHONPATH=lean/prosa python3 -B -c 'import s12_03_erzeuger as g; g.MM = 4; g.main("four.json")'
```

Nur das Feld `products` wird verwendet. Die Beschreibung im Erzeuger
ist fest für Breite 8 formuliert. Bei Breite 4 ergänzt er die drei
Einheitszeilen um (1,1,1) und wählt die Methoden 1,2,1,2.
Für jede Matrix werden die Einträge zeilenweise ab Index 0 als
Σᵢ (xᵢ mod 5) · 5ⁱ codiert. Der Prüfer liest die Ziffern als ganze
Zahlen von −2 bis 2. `check_hk3`, `check_hk4` und `check_hk5` prüfen
324, 576 und 900 Koeffizienten mit `decide +kernel`. Die bestehende
Konstruktion `algorithm` nutzt den Ringhomomorphismus von ℤ
nach K mit Skalierungsfaktor 1.

Die Pappus-Daten unter `erkundung/steigung-fuenf/pappus/` gehen über
die importierten Sätze ein. Die folgenden Prüfsummen umfassen auch
die Hopcroft–Kerr-Quellen unter `verfahren/` und die temporäre JSON.

| Datei | SHA-256 |
| --- | --- |
| `3x2x5-r25-hk71.json` | `37b2aaf8f44ac0834450fc8fcf7c77c6040e756c3b0ef190b7948c79f642c92f` |
| `3x2x6-r30-hk71.json` | `6c8fb92da3a05092040def6619c09798ee3352b65b6b869c1efe37622dd7ba16` |
| `four.json` | `b35d055163061a3c3aab483b462dd810a9eb9cfaaa9988de2c00b4ac2c335208` |
| `3x2x14-r69-q-m7.json` | `e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec` |
| `3x2x14-r69-f2t-m7.json` | `ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2` |
| `3x2x15-r74-q.json` | `9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1` |
| `3x2x15-r74-f2t.json` | `6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15` |
| `3x2x16-r79-q.json` | `2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93` |
| `3x2x16-r79-gf2.json` | `ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef` |
| `3x2x16-r79-f2t.json` | `830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d` |
| `3x2x17-r84-gf2.json` | `88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70` |

## Ziel 10

`PappusSummary.lean` gibt mit `#check` und `#print axioms` die Aussagen
und Axiome der sieben Hauptsätze aus. Bei Breite 17 erfordert die obere
Schranke Charakteristik 2. Die untere Schranke gilt über jedem Körper.
Für die Steigung 1722/355 muss dagegen 2 in K ungleich null sein.

```lean
namespace MatMulRank.Pappus
variable {K : Type*} [Field K]

theorem rank14_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 14 = 69

theorem ranks_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79

theorem rank16 (K : Type*) [Field K] : tensorRank K 3 2 16 = 79

theorem rank17_upper (K : Type*) [Field K] [CharP K 2] :
    tensorRank K 3 2 17 ≤ 84

theorem rank17_lower (K : Type*) [Field K] :
    83 ≤ tensorRank K 3 2 17

-- upper_bound_floor14 is stated above.
end MatMulRank.Pappus

namespace YangBounds
universe u

theorem lower_bound_slope_1722_355 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    1722 * m ≤ 355 * YangBounds.tensorRank K 3 2 m

end YangBounds
```

## Lokaler Bau und Axiome

Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Die Kopien unter `lean/YangBounds/` entstanden nach dem Paketworkflow
und wurden nach dem Lauf entfernt. Lokaler Umfang waren die vier
angehängten Module und alle ihre Abhängigkeiten. Die übrigen Einträge
der Modulliste wurden nicht eigens gebaut. Die Vorläufe überschnitten
sich zeitlich. Die Modulzeiten sind die Angaben von Lake.

| Lauf | Dauer |
| --- | ---: |
| Vorlauf mit Upper3x2x9, PappusCheck, PappusRank14, PappusBinary16 und Slope1722 | 488,984 s |
| Vorlauf PappusData15 bis PappusData17 | 78,905 s |
| Modul PappusHopcroftKerr | 5,5 s |
| Modul PappusFloor | 1,3 s |
| Modul PappusSummary | 1,3 s |
| Gemeinsamer Bau der vier angehängten Module mit Vorbauten | 6,446 s |
| Axiomscan mit dem Workflow-Skript und Lean | 4,681 s |
| Separater Aufruf von Lean für PappusSummary | 2,351 s |

Der Scan umfasst auch private Hilfssätze. Die Sammeldatei führt
keine neuen Sätze ein. Sie gibt die Axiome direkt aus.

```text
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=31|nonstandard=0
'MatMulRank.Pappus.rank14_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.ranks_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank16' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank17_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank17_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.upper_bound_floor14' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_1722_355' depends on axioms: [propext, Classical.choice, Quot.sound]
```
