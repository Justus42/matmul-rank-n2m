Außerhalb der Stufen, ungeprüft, kein Status.

# Numerische Gegenprobe im bewegten Rahmen

| Größe | Wert |
| --- | --- |
| Aufruf | `python3 -I -B erkundung/steigung-150-31/test/gegenprobe.py` |
| Primkörper | p = 1000000007 |
| Seeds | 7, 31, 83, 370, 20261202 |
| Stichproben | 12 Verfahren × 5 Seeds = 60 Rahmen |
| Rahmen | Konstanter zufälliger Basiswechsel in GL₃ × GL₂ und (SC), danach Aᵢ(z) = Aᵢ + zBᵢ, q_z = q − zp_β, Division von α und Multiplikation von γ mit A₀(z), wie in [SlopeFrame.lean](../../steigung-bauplan/paket-b/SlopeFrame.lean) |
| Richtung | λ = (1,T), z und T gleichverteilt in 𝔽ₚ mit Wiederholung bei A₀(z)(t) = 0 bzw. c_λ(t) = 0 auf Ω |
| HK-Split | Erstes γ → E₀₀ und γ − E₀₀ bei gleichen α,β |
| HK-Redundanz | Drei Paare (α,β,γ), (α,β,−γ) mit Seed 71 |
| Auswertung-quadratisch | m = 18, sechs Paare i ≤ j mit je drei Spalten, q_z(ξ₀+zξ₁+z²ξ₂) = Aᵢ(z)Aⱼ(z)(U+zV). Seed 183, 216 Kandidaten je α-Rang eins und zwei |
| Auswertung-Zweitfehler | m = 9, drei Zeilen i mit je drei Spalten, q_z(ξ₀+zξ₁+z²ξ₂) = Aᵢ(z)(U+zV+z²W), p_β(ξ₀+zξ₁+z²ξ₂) = −Bᵢ(U+zV+z²W)+Aᵢ(z)G. Seed 184, 108 Kandidaten |
| Ausgabespalten der Auswertungsverfahren | γ durch Gauß-Jordan auf den Brent-Gleichungen |
| Tensorvergleich | Alle Paare von Eingabeeinheitsmatrizen je Ausgangsverfahren und je Stichprobe |
| Formeln | [Übergabe, §§1–7 und 12.1](https://github.com/Justus42/matmul-rank-n2m/blob/a8f5c9f5b7d8d527696b9858b06218088b5db53e/erkundung/steigung-150-31/uebergabe-chatgpt.md), [PR 370](https://github.com/Justus42/matmul-rank-n2m/pull/370) |
| Rohdaten | [messwerte.txt](messwerte.txt), [vergleiche.txt](vergleiche.txt) |

## Dimensionen bei Seed 7

| Verfahren | m | r | k | g | d | e | v | s | h_* | x | n | dim(S ∩ L₀) | dim u(J³₀) | ε_λ | b_e | r_e | dim(V₀ ∩ H_e) | rk F_λ\|H | dim E_e |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3x2x5-r25-hk71 | 5 | 25 | 10 | 0 | 0 | 1 | 1 | 0 | 2 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3x2x5-r25-hk71-Split | 5 | 26 | 11 | 1 | 2 | 1 | 1 | 0 | 2 | 10 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3x2x5-r25-hk71-Redundanz | 5 | 31 | 16 | 3 | 9 | 6 | 0 | 0 | 2 | 35 | 0 | 9 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3x2x6-r30-hk71 | 6 | 30 | 12 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3x2x7-r35-hk71 | 7 | 35 | 14 | 0 | 0 | 1 | 1 | 0 | 4 | 7 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3x2x8-r40-hk71 | 8 | 40 | 16 | 0 | 0 | 1 | 1 | 0 | 5 | 8 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m3 | 3 | 18 | 9 | 0 | 0 | 9 | 0 | 0 | 0 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m4 | 4 | 24 | 12 | 0 | 0 | 12 | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m5 | 5 | 30 | 15 | 0 | 0 | 15 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Naiv-m6 | 6 | 36 | 18 | 0 | 0 | 18 | 0 | 0 | 0 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Auswertung-quadratisch | 18 | 176 | 122 | 76 | 46 | 139 | 2 | 1 | 0 | 448 | 3 | 46 | 8 | 3 | 2 | 1 | 1 | 3 | 2 |
| Auswertung-Zweitfehler | 9 | 84 | 57 | 36 | 21 | 62 | 2 | 0 | 0 | 204 | 2 | 21 | 3 | 1 | 2 | 0 | 0 | 2 | 0 |

## Vergleiche über alle Seeds

| Formel | Vergleich | Stichproben | Linke Seite > 0 | Verletzt |
| --- | --- | --- | --- | --- |
| L1 | dim(S ∩ L₀) = d | 60 | 20 | 0 |
| L2 | rk(u(J³₀) mod S) = 0 | 60 | 0 | 0 |
| L3a | dim u(J³₀) ≤ 2g + 3d | 60 | 15 | 0 |
| L3a | q_err ≤ 2g + 3d | 60 | 15 | 0 |
| L3b | ε_λ ≤ g + 2d | 60 | 10 | 0 |
| L4 | rk(Q(ker u) mod (E_all ∩ U)) = 0 | 60 | 0 | 0 |
| L4 | rk(w_λ(ker u_λ) mod (E_λ ∩ U)) = 0 | 60 | 0 | 0 |
| L5 | b_e + r_e = rk F_λ\|H | 60 | 10 | 0 |
| L5 | rk F_λ\|H ≤ 2ε_λ | 60 | 10 | 0 |
| L6 | 2 dim(V₀ ∩ H_e) ≤ b_e + dim E_e | 60 | 5 | 0 |
| L6 | b_e + dim E_e ≤ b_e + min(d, 2r_e) | 60 | 10 | 0 |
| L7 | s ≤ 3ε_λ | 60 | 5 | 0 |
| L7 | 3ε_λ ≤ 3g + 6d | 60 | 10 | 0 |
| S2 | 6m + 15v + 60e + 25h_* + 5g ≤ 31x | 60 | 60 | 0 |
| DIM1 | x = v + g + 2d + 2e + h_* | 60 | 60 | 0 |
| DIM2 | 5s = 3m − 8x + 10g + 15d + 15e + 5h_* | 60 | 5 | 0 |
| DIM3 | 5n = 3m − 3x + 5(g + d + e) | 60 | 30 | 0 |
| P2 | dim P(c_λ K′) ≤ g + d | 60 | 5 | 0 |
| S1 | 3m + 15e + 5h_* ≤ 8x + 5g + 15d | 60 | 60 | 0 |
| Rang | max_i rk(u_i\|H_e) ≤ r_e | 60 | 5 | 0 |
| Koszul | rk(c₁W + c₂W) = 2 dim W | 60 | 5 | 0 |

## Bildräume bei den Inklusionen

| Formel | Bild | Stichproben mit Dimension > 0 | Maximale Dimension |
| --- | --- | --- | --- |
| L2 | u(J³₀) | 15 | 8 |
| L4 | Q(ker u) | 5 | 3 |
| L4 | w_λ(ker u_λ) | 5 | 1 |

## Verletzungen

| Verfahren | Seed | Formel | Vergleich | Links | Op. | Rechts |
| --- | --- | --- | --- | --- | --- | --- |
| Keine | — | — | — | — | — | — |

## Abweichungen gegenüber Seed 7

| Verfahren | Seed | Größe | Seed 7 | Wert |
| --- | --- | --- | --- | --- |
| Keine Dimensions- oder Rangabweichungen | — | — | — | — |
