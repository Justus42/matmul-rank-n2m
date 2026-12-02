Außerhalb der Stufen, ungeprüft, kein Status.

## Gegenbeispiele zum Invarianzsatz (Endwert ≠ 0)

Keine: Alle Ketten V₀ ⊇ V₁ ⊇ … enden bei 0 (über 𝔽ₚ: 85 Rahmen, über 𝔽_(2^16): 75 Rahmen).

# Messlauf zu Defektprofilen, Gegenproben und Ketten

| Größe | Wert |
| --- | --- |
| Befehl | `python3 -I -B erkundung/defektprofile/messlauf.py` |
| Exitcode | 0 |
| Laufzeit | 37.31 s |
| Skript-SHA256 | `72fb9e2244945ad8e4334939136395eb8c8ad8e746363f1615697f38c30aa749` |
| Primkörper 𝔽ₚ | p = 1000000007 |
| Charakteristik-2-Feld | 𝔽_(2^16) über x¹⁶ + x⁵ + x³ + x² + 1 (0x1002d) |
| Seeds | 7, 31, 83, 370, 20261202 |
| Umfang 𝔽ₚ | 17 Verfahren × 5 Seeds = 85 Rahmen |
| Umfang 𝔽_(2^16) | 15 Verfahren × 5 Seeds = 75 Rahmen (Auswertung-quadratisch und Auswertung-Zweitfehler ausgelassen: Konstruktionen setzen Charakteristik ≠ 2 voraus; in Charakteristik 2 fehlt 2⁻¹ bzw. die Brent-Gleichungen werden inkonsistent) |
| Grundlage | [rangsatz.py](../astra-lage-2/test/rangsatz.py), [gegenprobe.py](../steigung-150-31/test/gegenprobe.py), [uebergabe-chatgpt.md](../steigung-150-31/uebergabe-chatgpt.md) §1, [chatgpt-2-606-125.md](../steigung-150-31/quadratisch/chatgpt-2-606-125.md) |
| Rohdaten | [messwerte.txt](messwerte.txt) |

## Defektprofile, Gegenproben und Ketten über 𝔽ₚ (Seed 7)

| Verfahren | m | r | x | n | s | v | g | d | e | h* | ν | ΔDIM1 | ΔDIM3 | Schlupf 5s | Schlupf Q21 | Kette V₀→… | Endwert |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3x2x5-r25-hk71 | 5 | 25 | 5 | 1 | 0 | 1 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 2 | 4 | 0 | 0 |
| 3x2x5-r25-hk71-Split | 5 | 26 | 10 | 1 | 0 | 1 | 1 | 2 | 1 | 2 | 0 | 0 | 0 | 62 | 124 | 0 | 0 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 35 | 0 | 0 | 0 | 3 | 9 | 6 | 2 | 0 | 0 | 0 | 254 | 508 | 0 | 0 |
| 3x2x6-r30-hk71 | 6 | 30 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 12 | 0 | 0 |
| 3x2x7-r35-hk71 | 7 | 35 | 7 | 1 | 0 | 1 | 0 | 0 | 1 | 4 | 0 | 0 | 0 | 4 | 8 | 0 | 0 |
| 3x2x8-r40-hk71 | 8 | 40 | 8 | 1 | 0 | 1 | 0 | 0 | 1 | 5 | 0 | 0 | 0 | 5 | 10 | 0 | 0 |
| Naiv-m3 | 3 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m4 | 4 | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m5 | 5 | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m6 | 6 | 36 | 36 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Auswertung-quadratisch | 18 | 176 | 448 | 3 | 1 | 2 | 76 | 46 | 139 | 0 | 3 | 0 | 0 | 2005 | 4010 | 1->0 | 0 |
| Auswertung-Zweitfehler | 9 | 84 | 204 | 2 | 0 | 2 | 36 | 21 | 62 | 0 | 0 | 0 | 0 | 936 | 1872 | 0 | 0 |
| HK-Summe(5+5+5+5+5)-Paar-101 | 25 | 127 | 35 | 3 | 0 | 3 | 1 | 3 | 5 | 15 | 0 | 0 | 0 | 99 | 198 | 0 | 0 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | 30 | 152 | 40 | 4 | 0 | 4 | 1 | 3 | 6 | 17 | 0 | 0 | 0 | 101 | 202 | 0 | 0 |
| HK-Summe(5+5+5+5+7)-Paar-103 | 27 | 137 | 37 | 3 | 0 | 3 | 1 | 3 | 5 | 17 | 0 | 0 | 0 | 101 | 202 | 0 | 0 |
| HK-Summe(5+5+5+5+8)-Paar-104 | 28 | 142 | 38 | 3 | 0 | 3 | 1 | 3 | 5 | 18 | 0 | 0 | 0 | 102 | 204 | 0 | 0 |
| HK-Summe(5+5+5+7+8)-Paar-105 | 30 | 152 | 40 | 3 | 0 | 3 | 1 | 3 | 5 | 20 | 0 | 0 | 0 | 104 | 208 | 0 | 0 |

## Zusammenfassung der Gegenproben

| Prüfung | Rahmen | Verletzungen | Kennwert |
| --- | --- | --- | --- |
| DIM1: x = v + g + 2d + 2e + h* | 85 | 0 | 0 |
| DIM3: 5n = 3m − 3x + 5(g + d + e) | 85 | 0 | 0 |
| 5s ≤ 12g + 24d + h* − 2ν | 85 | 0 | min Schlupf = 0 |
| Q21: 6m + 9v + 5g + 48e + 17h* + 4ν ≤ 25x | 85 | 0 | min Schlupf = 0 |
| Kette V₀ ⊇ V₁ ⊇ … über 𝔽ₚ (Endwert = 0) | 85 | 0 | max Länge = 1 |
| Kette V₀ ⊇ V₁ ⊇ … über 𝔽_(2^16) (Endwert = 0) | 75 | 0 | max Länge = 0 |

## Abweichungen gegenüber Seed 7 über 𝔽ₚ

| Verfahren | Seed | Größe | Seed 7 | Wert |
| --- | --- | --- | --- | --- |
| Keine Abweichungen | — | — | — | — |

## Kette V₀ ⊇ V₁ ⊇ … über 𝔽_(2^16) (Seed 7)

| Verfahren | m | r | n | s | v | Kette V₀→… | Endwert |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3x2x5-r25-hk71 | 5 | 25 | 1 | 0 | 1 | 0 | 0 |
| 3x2x5-r25-hk71-Split | 5 | 26 | 1 | 0 | 1 | 0 | 0 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 0 | 0 | 0 | 0 | 0 |
| 3x2x6-r30-hk71 | 6 | 30 | 2 | 0 | 2 | 0 | 0 |
| 3x2x7-r35-hk71 | 7 | 35 | 1 | 0 | 1 | 0 | 0 |
| 3x2x8-r40-hk71 | 8 | 40 | 1 | 0 | 1 | 0 | 0 |
| Naiv-m3 | 3 | 18 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m4 | 4 | 24 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m5 | 5 | 30 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m6 | 6 | 36 | 0 | 0 | 0 | 0 | 0 |
| HK-Summe(5+5+5+5+5)-Paar-101 | 25 | 127 | 3 | 0 | 3 | 0 | 0 |
| HK-Summe(5+5+5+5+5+5)-Paar-102 | 30 | 152 | 4 | 0 | 4 | 0 | 0 |
| HK-Summe(5+5+5+5+7)-Paar-103 | 27 | 137 | 3 | 0 | 3 | 0 | 0 |
| HK-Summe(5+5+5+5+8)-Paar-104 | 28 | 142 | 3 | 0 | 3 | 0 | 0 |
| HK-Summe(5+5+5+7+8)-Paar-105 | 30 | 152 | 3 | 0 | 3 | 0 | 0 |

## Abweichungen gegenüber Seed 7 über 𝔽_(2^16)

| Verfahren | Seed | Größe | Seed 7 | Wert |
| --- | --- | --- | --- | --- |
| Keine Abweichungen | — | — | — | — |
