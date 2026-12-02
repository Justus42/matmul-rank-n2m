Außerhalb der Stufen, ungeprüft, kein Status.

# Rangrechnung im bewegten Rahmen

| Größe | Wert |
| --- | --- |
| Aufruf | `python3 -I -B erkundung/astra-lage-2/test/rangsatz.py` |
| Feld und Laufzeitgrenze | 𝔽ₚ mit p = 1000000007, 30 Minuten |
| Seeds | 7, 31, 83, 370, 20261202 |
| Umfang | 12 Ausgangsverfahren + 5 HK-Summen, 85 Rahmen |
| Rahmen | Konstanter zufälliger Basiswechsel in GL₃ × GL₂ und (SC), gleichverteiltes z mit A₀(z) ≠ 0 auf jeder Stelle, gleichverteiltes T mit c₁+Tc₂ ≠ 0 auf Ω, jeweils mit Verwerfung |
| Zusatzverfahren | Spaltendirektsummen der angegebenen HK-Breiten, Basiswechsel je Block mit Seeds 201, 202, …, je ein Paar (α,β,γ), (α,β,−γ) mit Seed im Namen |
| Tensoridentität | Alle Paare von Eingabeeinheitsmatrizen pro Verfahren vor dem Rahmenwechsel und in jedem bewegten Rahmen |
| A | Ränge der sechs Produktblöcke auf H und H_N3, t₂ als Differenz der Nullitäten |
| C | Nullität der gestapelten Koeffizienten von X⁰, X¹, X² für beide Rᵢ in (ξ, η₁, η₂), Nullität bei X=z zusätzlich mit n verglichen |
| Nichttrivial | A genau bei 6b_N3 > 4(g+d), C genau bei n−f > 0 |
| Grundlagen | [OpenRouter, Abschnitt 2, Richtungen 1 und 3](../openrouter/antwort.md), [Übergabe, §§1, 2.3, 5](../../steigung-150-31/uebergabe-chatgpt.md), [gegenprobe.py](../../steigung-150-31/test/gegenprobe.py) |
| Alle Messwerte | [messwerte.txt](messwerte.txt) |

## Werte bei Seed 7 und Nichttrivialität über alle Seeds

| Verfahren | m | r | n | f | g | d | g+d | n−f | b_N3 | 6b_N3 | dim 𝒦₂(H) | dim 𝒦₂(H_N3) | t₂ | 4(g+d) | A nichttrivial | C nichttrivial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3x2x5-r25-hk71 | 5 | 25 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| 3x2x5-r25-hk71-Split | 5 | 26 | 1 | 1 | 1 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0/5 | 0/5 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 0 | 0 | 3 | 9 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 48 | 0/5 | 0/5 |
| 3x2x6-r30-hk71 | 6 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| 3x2x7-r35-hk71 | 7 | 35 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| 3x2x8-r40-hk71 | 8 | 40 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| Naiv-m3 | 3 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| Naiv-m4 | 4 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| Naiv-m5 | 5 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| Naiv-m6 | 6 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0/5 | 0/5 |
| Auswertung-quadratisch | 18 | 176 | 3 | 0 | 76 | 46 | 122 | 3 | 3 | 18 | 8 | 0 | 8 | 488 | 0/5 | 5/5 |
| Auswertung-Zweitfehler | 9 | 84 | 2 | 0 | 36 | 21 | 57 | 2 | 2 | 12 | 0 | 0 | 0 | 228 | 0/5 | 5/5 |
| HK-Summe(5+5+5+5+5)-Paar-101 | 25 | 127 | 3 | 0 | 1 | 3 | 4 | 3 | 3 | 18 | 0 | 0 | 0 | 16 | 5/5 | 5/5 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | 30 | 152 | 4 | 1 | 1 | 3 | 4 | 3 | 3 | 18 | 0 | 0 | 0 | 16 | 5/5 | 5/5 |
| HK-Summe(5+5+5+5+7)-Paar-103 | 27 | 137 | 3 | 0 | 1 | 3 | 4 | 3 | 3 | 18 | 0 | 0 | 0 | 16 | 5/5 | 5/5 |
| HK-Summe(5+5+5+5+8)-Paar-104 | 28 | 142 | 3 | 0 | 1 | 3 | 4 | 3 | 3 | 18 | 0 | 0 | 0 | 16 | 5/5 | 5/5 |
| HK-Summe(5+5+5+7+8)-Paar-105 | 30 | 152 | 3 | 0 | 1 | 3 | 4 | 3 | 3 | 18 | 0 | 0 | 0 | 16 | 5/5 | 5/5 |

## Vergleiche über alle Seeds

| Vergleich | Nichttriviale Verfahren | Nichttriviale Rahmen | Verletzungen |
| --- | --- | --- | --- |
| A · t₂ ≤ 4(g+d) | 5 | 25 | 0 |
| C · n−f ≤ g+d | 7 | 35 | 0 |

## Verletzungen

| Verfahren | Seed | Vergleich | m | r | n | f | g | d | g+d | n−f | b_N3 | 6b_N3 | dim 𝒦₂(H) | dim 𝒦₂(H_N3) | t₂ | 4(g+d) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Keine | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

## Abweichungen gegenüber Seed 7

| Verfahren | Seed | Größe | Seed 7 | Wert |
| --- | --- | --- | --- | --- |
| Keine Rang- oder Dimensionsabweichungen | — | — | — | — |
