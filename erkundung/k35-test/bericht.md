Außerhalb der Stufen, ungeprüft, kein Status.

## Abweichungen (Rang ≠ 3 auf J oder Rang ≠ 6 auf H)

Keine Abweichungen: Alle 66617 getesteten Vektoren in J erreichten Rang 3 (85 Rahmen), alle 14341 getesteten Vektoren in H erreichten Rang 6 (55 Rahmen mit n > 0).

# Messlauf zu K35 und Aufzählung der Defekt-Tupel

| Größe | Wert |
| --- | --- |
| Befehl (K35-Messlauf) | `python3 -I -B erkundung/k35-test/messlauf.py` |
| Exitcode (K35-Messlauf) | 0 |
| Laufzeit (K35-Messlauf) | 81.18 s |
| SHA256 (`messlauf.py`) | `817bcd7dc827b118620de814195af6eb0299b408f7e8fb01264e27e70fe11f5d` |
| Befehl (Defekt-Tupel) | `python3 -I -B erkundung/k35-test/defekttupel.py` |
| Exitcode (Defekt-Tupel) | 0 |
| Laufzeit (Defekt-Tupel) | 0.083 s |
| SHA256 (`defekttupel.py`) | `a17f01faf449c3eb94a5cbb40dfe4e57ab32ad16bd9e85387c28a6de4478491c` |
| Primkörper 𝔽ₚ | p = 1000000007 |
| Seeds | 7, 31, 83, 370, 20261202 |
| Umfang | 17 Verfahren × 5 Seeds = 85 Rahmen über 𝔽ₚ |
| Stichproben je Rahmen | Basis (m bzw. n Vektoren), 200 Zufallskombinationen, Kleinträger via Gauß-Elimination auf verschiedenen Pivotmengen (Standard, rückwärts, zyklische Verschiebungen, Y/Ω-Sortierung, Spaltengewichte, bei dim = 2 alle 1-Pivot-Starts, sonst 50 zufällige Permutationen auf J / 100 auf H + bis zu 2 Runden gezielter Trägerverkleinerung) |
| Grundlage | [defektprofile/messlauf.py](../defektprofile/messlauf.py), [rangsatz.py](../astra-lage-2/test/rangsatz.py), [gegenprobe.py](../steigung-150-31/test/gegenprobe.py) |
| Rohdaten | [messwerte.txt](messwerte.txt), [defekttupel.txt](defekttupel.txt) |

## Zusammenfassung der K35-Prüfungen über 𝔽ₚ

| Testgruppe | Rahmen | Geprüfte Vektoren | Min. Rang | Min. \|Träger\| | Abweichungen |
| --- | --- | --- | --- | --- | --- |
| J · Basis (erwartet 3) | 85 | 1105 | 3 | 6 | 0 |
| J · 200 Zufallskombinationen (erwartet 3) | 85 | 17000 | 3 | 18 | 0 |
| J · Kleinträger-Vektoren (erwartet 3) | 85 | 48512 | 3 | 6 | 0 |
| H · Basis (erwartet 6) | 55 | 125 | 6 | 25 | 0 |
| H · 200 Zufallskombinationen (erwartet 6) | 55 | 11000 | 6 | 25 | 0 |
| H · Kleinträger-Vektoren (erwartet 6) | 55 | 3216 | 6 | 25 | 0 |

## Ergebnisse für J (Rang von (h, a₁h, a₂h), über alle 5 Seeds)

| Verfahren | m | r | n | s | Basis | Zufall | Kleinträger | Min. Rang | Min. \|Träger\| (Klein) | Abw. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3x2x5-r25-hk71 | 5 | 25 | 1 | 0 | 25 | 1000 | 332 | 3 | 8 | 0 |
| 3x2x5-r25-hk71-Split | 5 | 26 | 1 | 0 | 25 | 1000 | 325 | 3 | 8 | 0 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 0 | 0 | 25 | 1000 | 1002 | 3 | 14 | 0 |
| 3x2x6-r30-hk71 | 6 | 30 | 0 | 0 | 30 | 1000 | 190 | 3 | 8 | 0 |
| 3x2x7-r35-hk71 | 7 | 35 | 1 | 0 | 35 | 1000 | 532 | 3 | 8 | 0 |
| 3x2x8-r40-hk71 | 8 | 40 | 1 | 0 | 40 | 1000 | 623 | 3 | 8 | 0 |
| Naiv-m3 | 3 | 18 | 0 | 0 | 15 | 1000 | 15 | 3 | 6 | 0 |
| Naiv-m4 | 4 | 24 | 0 | 0 | 20 | 1000 | 20 | 3 | 6 | 0 |
| Naiv-m5 | 5 | 30 | 0 | 0 | 25 | 1000 | 25 | 3 | 6 | 0 |
| Naiv-m6 | 6 | 36 | 0 | 0 | 30 | 1000 | 30 | 3 | 6 | 0 |
| Auswertung-quadratisch | 18 | 176 | 3 | 1 | 90 | 1000 | 11133 | 3 | 159 | 0 |
| Auswertung-Zweitfehler | 9 | 84 | 2 | 0 | 45 | 1000 | 5206 | 3 | 76 | 0 |
| HK-Summe(5+5+5+5+5)-Paar-101 | 25 | 127 | 3 | 0 | 125 | 1000 | 5090 | 3 | 10 | 0 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | 30 | 152 | 4 | 0 | 150 | 1000 | 6267 | 3 | 10 | 0 |
| HK-Summe(5+5+5+5+7)-Paar-103 | 27 | 137 | 3 | 0 | 135 | 1000 | 5464 | 3 | 10 | 0 |
| HK-Summe(5+5+5+5+8)-Paar-104 | 28 | 142 | 3 | 0 | 140 | 1000 | 5702 | 3 | 10 | 0 |
| HK-Summe(5+5+5+7+8)-Paar-105 | 30 | 152 | 3 | 0 | 150 | 1000 | 6556 | 3 | 10 | 0 |

## Ergebnisse für H (Rang von h·{1, a₁, a₂, a₁², a₁a₂, a₂²}, über alle 5 Seeds)

| Verfahren | m | r | n | s | Basis | Zufall | Kleinträger | Min. Rang | Min. \|Träger\| (Klein) | Abw. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3x2x5-r25-hk71 | 5 | 25 | 1 | 0 | 5 | 1000 | 5 | 6 | 25 | 0 |
| 3x2x5-r25-hk71-Split | 5 | 26 | 1 | 0 | 5 | 1000 | 5 | 6 | 26 | 0 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| 3x2x6-r30-hk71 | 6 | 30 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| 3x2x7-r35-hk71 | 7 | 35 | 1 | 0 | 5 | 1000 | 5 | 6 | 35 | 0 |
| 3x2x8-r40-hk71 | 8 | 40 | 1 | 0 | 5 | 1000 | 5 | 6 | 40 | 0 |
| Naiv-m3 | 3 | 18 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| Naiv-m4 | 4 | 24 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| Naiv-m5 | 5 | 30 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| Naiv-m6 | 6 | 36 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| Auswertung-quadratisch | 18 | 176 | 3 | 1 | 15 | 1000 | 2302 | 6 | 174 | 0 |
| Auswertung-Zweitfehler | 9 | 84 | 2 | 0 | 10 | 1000 | 420 | 6 | 83 | 0 |
| HK-Summe(5+5+5+5+5)-Paar-101 | 25 | 127 | 3 | 0 | 15 | 1000 | 74 | 6 | 77 | 0 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | 30 | 152 | 4 | 0 | 20 | 1000 | 175 | 6 | 77 | 0 |
| HK-Summe(5+5+5+5+7)-Paar-103 | 27 | 137 | 3 | 0 | 15 | 1000 | 75 | 6 | 77 | 0 |
| HK-Summe(5+5+5+5+8)-Paar-104 | 28 | 142 | 3 | 0 | 15 | 1000 | 75 | 6 | 77 | 0 |
| HK-Summe(5+5+5+7+8)-Paar-105 | 30 | 152 | 3 | 0 | 15 | 1000 | 75 | 6 | 77 | 0 |

## Rang- und Dimensionsabweichungen gegenüber Seed 7

| Verfahren | Seed | Größe | Seed 7 | Wert |
| --- | --- | --- | --- | --- |
| Keine Abweichungen | — | — | — | — |

## Aufzählung der Defekt-Tupel für m = 9 bis 20 und r = ⌈(24m+2)/5⌉ bis HK − 1

Verwendete Bedingungen (`HK = 5m`, `x = 5r − 24m`, `k = r − 3m`, `v, g, d, e, h*, n, s ∈ ℤ≥0`, `s = n − v`):
- DIM1: `x = v + g + 2d + 2e + h*`
- DIM3: `5n = 3m − 3x + 5(g + d + e)`
- Kernungleichung: `5s ≤ 12g + 24d + h*`
- `v = 0 ⇒ n = 0`
- K39: `s > 0 ⇒ v ≥ 2` und `s ≥ 2 ⇒ v ≥ 3`
- K42 (falls `2 ≤ n < 6`): `s ≤ 2v − 3`
- E2 (falls `g = d = 0`): `6n ≤ r − 3m`

Vollständige Liste aller verbleibenden Tupel: [defekttupel.txt](defekttupel.txt).

| m | r | HK | x | Basis | +K39 | +K42 | +E2 | davon d=0 | davon e=0 | min s | max s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | 44 | 45 | 4 | 9 | 2 | 2 | 1 | 1 | 1 | 1 | 1 |
| 10 | 49 | 50 | 5 | 19 | 5 | 5 | 5 | 4 | 5 | 0 | 2 |
| 11 | 54 | 55 | 6 | 36 | 11 | 11 | 10 | 7 | 9 | 0 | 3 |
| 12 | 58 | 60 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 12 | 59 | 60 | 7 | 58 | 21 | 21 | 20 | 13 | 16 | 0 | 4 |
| 13 | 63 | 65 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 13 | 64 | 65 | 8 | 90 | 34 | 34 | 34 | 20 | 24 | 0 | 5 |
| 14 | 68 | 70 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | — | — |
| 14 | 69 | 70 | 9 | 134 | 56 | 56 | 55 | 29 | 35 | 0 | 6 |
| 15 | 73 | 75 | 5 | 8 | 1 | 1 | 1 | 0 | 1 | 4 | 4 |
| 15 | 74 | 75 | 10 | 187 | 84 | 84 | 83 | 41 | 48 | 0 | 7 |
| 16 | 78 | 80 | 6 | 21 | 8 | 8 | 7 | 4 | 7 | 2 | 6 |
| 16 | 79 | 80 | 11 | 260 | 123 | 123 | 123 | 56 | 65 | 0 | 8 |
| 17 | 82 | 85 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 17 | 83 | 85 | 7 | 39 | 16 | 16 | 15 | 8 | 15 | 1 | 7 |
| 17 | 84 | 85 | 12 | 349 | 175 | 175 | 174 | 74 | 85 | 0 | 9 |
| 18 | 87 | 90 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 18 | 88 | 90 | 8 | 70 | 32 | 32 | 31 | 15 | 27 | 0 | 8 |
| 18 | 89 | 90 | 13 | 457 | 239 | 239 | 238 | 95 | 109 | 0 | 10 |
| 19 | 92 | 95 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 19 | 93 | 95 | 9 | 113 | 56 | 56 | 55 | 26 | 42 | 0 | 9 |
| 19 | 94 | 95 | 14 | 591 | 321 | 321 | 321 | 120 | 137 | 0 | 11 |
| 20 | 97 | 100 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 20 | 98 | 100 | 10 | 168 | 86 | 86 | 85 | 38 | 60 | 0 | 10 |
| 20 | 99 | 100 | 15 | 753 | 424 | 424 | 423 | 149 | 170 | 0 | 12 |
| Gesamt | — | — | — | 3363 | 1694 | 1694 | 1681 | 700 | 856 | — | — |

Verbleibende Tupel für Paare (m, r) mit 1 bis 15 Tupeln:

| m | r | x | k | v | g | d | e | h* | n | s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | 44 | 4 | 17 | 3 | 1 | 0 | 0 | 0 | 4 | 1 |
| 10 | 49 | 5 | 19 | 3 | 0 | 0 | 0 | 2 | 3 | 0 |
| 10 | 49 | 5 | 19 | 3 | 0 | 1 | 0 | 0 | 4 | 1 |
| 10 | 49 | 5 | 19 | 3 | 1 | 0 | 0 | 1 | 4 | 1 |
| 10 | 49 | 5 | 19 | 3 | 2 | 0 | 0 | 0 | 5 | 2 |
| 10 | 49 | 5 | 19 | 4 | 1 | 0 | 0 | 0 | 4 | 0 |
| 11 | 54 | 6 | 21 | 3 | 0 | 0 | 0 | 3 | 3 | 0 |
| 11 | 54 | 6 | 21 | 3 | 0 | 1 | 0 | 1 | 4 | 1 |
| 11 | 54 | 6 | 21 | 3 | 1 | 0 | 0 | 2 | 4 | 1 |
| 11 | 54 | 6 | 21 | 3 | 1 | 0 | 1 | 0 | 5 | 2 |
| 11 | 54 | 6 | 21 | 3 | 1 | 1 | 0 | 0 | 5 | 2 |
| 11 | 54 | 6 | 21 | 3 | 2 | 0 | 0 | 1 | 5 | 2 |
| 11 | 54 | 6 | 21 | 3 | 3 | 0 | 0 | 0 | 6 | 3 |
| 11 | 54 | 6 | 21 | 4 | 0 | 1 | 0 | 0 | 4 | 0 |
| 11 | 54 | 6 | 21 | 4 | 1 | 0 | 0 | 1 | 4 | 0 |
| 11 | 54 | 6 | 21 | 4 | 2 | 0 | 0 | 0 | 5 | 1 |
| 15 | 73 | 5 | 28 | 3 | 0 | 1 | 0 | 0 | 7 | 4 |
| 16 | 78 | 6 | 30 | 3 | 0 | 1 | 0 | 1 | 7 | 4 |
| 16 | 78 | 6 | 30 | 3 | 1 | 1 | 0 | 0 | 8 | 5 |
| 16 | 78 | 6 | 30 | 3 | 2 | 0 | 0 | 1 | 8 | 5 |
| 16 | 78 | 6 | 30 | 3 | 3 | 0 | 0 | 0 | 9 | 6 |
| 16 | 78 | 6 | 30 | 4 | 0 | 1 | 0 | 0 | 7 | 3 |
| 16 | 78 | 6 | 30 | 4 | 2 | 0 | 0 | 0 | 8 | 4 |
| 16 | 78 | 6 | 30 | 5 | 1 | 0 | 0 | 0 | 7 | 2 |
| 17 | 83 | 7 | 32 | 3 | 0 | 1 | 0 | 2 | 7 | 4 |
| 17 | 83 | 7 | 32 | 3 | 0 | 2 | 0 | 0 | 8 | 5 |
| 17 | 83 | 7 | 32 | 3 | 1 | 1 | 0 | 1 | 8 | 5 |
| 17 | 83 | 7 | 32 | 3 | 2 | 0 | 0 | 2 | 8 | 5 |
| 17 | 83 | 7 | 32 | 3 | 2 | 1 | 0 | 0 | 9 | 6 |
| 17 | 83 | 7 | 32 | 3 | 3 | 0 | 0 | 1 | 9 | 6 |
| 17 | 83 | 7 | 32 | 3 | 4 | 0 | 0 | 0 | 10 | 7 |
| 17 | 83 | 7 | 32 | 4 | 0 | 1 | 0 | 1 | 7 | 3 |
| 17 | 83 | 7 | 32 | 4 | 1 | 1 | 0 | 0 | 8 | 4 |
| 17 | 83 | 7 | 32 | 4 | 2 | 0 | 0 | 1 | 8 | 4 |
| 17 | 83 | 7 | 32 | 4 | 3 | 0 | 0 | 0 | 9 | 5 |
| 17 | 83 | 7 | 32 | 5 | 0 | 1 | 0 | 0 | 7 | 2 |
| 17 | 83 | 7 | 32 | 5 | 1 | 0 | 0 | 1 | 7 | 2 |
| 17 | 83 | 7 | 32 | 5 | 2 | 0 | 0 | 0 | 8 | 3 |
| 17 | 83 | 7 | 32 | 6 | 1 | 0 | 0 | 0 | 7 | 1 |
