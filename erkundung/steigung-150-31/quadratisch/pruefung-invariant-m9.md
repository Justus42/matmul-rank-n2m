Außerhalb der Stufen, ungeprüft, kein Status.

# Invariante Unterräume, Fallliste für ⟨3,2,9⟩ und Literatur

Nachrechnung durch den Begleitchat am 02.12.2026. Grundlage: `chatgpt-3-ausrichtung.md` §1, `../uebergabe-chatgpt.md` §1, `chatgpt-2-606-125.md`. Kein Lean-Lauf.

## 1. Satz v = 0 ⇒ n = 0 (`chatgpt-3-ausrichtung.md` §1)

Behauptung in allgemeinerer Form: Im generischen skalierten Rahmen enthält J keinen von 0 verschiedenen Unterraum W mit a₁W, a₂W ⊆ W. Aus v = 0 folgt V₀ = H, also ist H selbst invariant und n = 0.

Beweisgang, Schritt für Schritt nachgerechnet:

1. **Faserprojektionen.** Die Multiplikation mit a₁, a₂ wirkt koordinatenweise. Die von ihnen erzeugte Algebra enthält die Indikatoren der Fasern von t ↦ (a₁(t), a₂(t)) (Interpolation auf den endlich vielen Bildpunkten). Ein invariantes W enthält daher mit h auch jeden Faseranteil h_p.
2. **Reine Fasern.** Im Scherrahmen aᵢ = Aᵢ(z)/A₀(z) ist a an einer Rang-eins-Stelle konstant in z, an einer Rang-zwei-Stelle nicht. Zwei Rang-zwei-Stellen mit gleichem a haben proportionale Formen, also gleiches c = (c₁, c₂). Auf jeder Faser ist c daher konstant, c = γ.
3. **Rang-zwei-Faser** (γ ≠ 0): h_p ∈ W ⊆ J ⊆ S ⊆ K′, also γᵢh_p ∈ K′. Zugleich ist j = (−aᵢh_p, h_p in Stelle i, 0) ∈ J³₀ und Θ(j) = cᵢh_p = γᵢh_p ∈ Z. Wegen K′ ∩ Z = 0 folgt γᵢh_p = 0 und mit γᵢ ≠ 0 dann h_p = 0.
4. **Rang-eins-Faser** (γ = 0): Θ(j) = 0, und die Θ-Injektivität auf J³ gibt j = 0, also h_p = 0.

Ergebnis: kein Fehler gefunden. Der Beweis braucht 2 ≠ 0 nach meiner Lesung nicht.

Nicht nachgeprüft: S ⊆ K′, K′ ∩ Z = 0 und die Θ-Injektivität (aus der Übergabe übernommen); die Proportionalität in Schritt 2 als Aussage über rationale Funktionen in z (nur Skizze); dass der Rahmen derselbe ist wie in Q21.

**Folge.** Die absteigende Kette H ⊇ V₀ ⊇ V₁ ⊇ … mit V_{k+1} = {h ∈ V_k : a₁h, a₂h ∈ V_k} endet bei 0. Eine Schranke n ≤ C·v ist damit gleichwertig mit einer Längen- und Zuwachsschranke für diese Kette (Skizze, nicht ausgearbeitet).

**Literatur.** Tsyganov, Parkina, Samsonov und Rakhuba (arXiv:2609.22054) verwenden ein Argument mit invariantem Unterraum und gemeinsamem Eigenvektor kommutierender Diagonaloperatoren, um den Gleichheitsfall r = 24m/5 auszuschließen. Der Mechanismus aus Schritt 1 bis 4 liegt dem nahe; Abgleich im Einzelnen steht aus.

## 2. Fallliste für m = 9, r = 44 bei 2 ≠ 0

x = 5r − 24m = 4. Verwendet: DIM1 (x = v + g + 2d + 2e + h*), DIM3 (n = 3 + g + d + e), die Kernungleichung 5s ≤ 12g + 24d + h* − 2ν mit ν ≥ 0, s = n − v ≥ 0 und Abschnitt 1. Fälle mit e > 0 scheitern schon an der Kernungleichung; alle Fälle mit v = 0 scheitern an Abschnitt 1. Es bleiben neun Tupel (Aufzählung per Skript nachgeprüft):

| v | g | d | h* | n | s |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 4 | 3 |
| 1 | 1 | 1 | 0 | 5 | 4 |
| 1 | 2 | 0 | 1 | 5 | 4 |
| 1 | 3 | 0 | 0 | 6 | 5 |
| 2 | 0 | 1 | 0 | 4 | 2 |
| 2 | 1 | 0 | 1 | 4 | 2 |
| 2 | 2 | 0 | 0 | 5 | 3 |
| 3 | 0 | 0 | 1 | 3 | 0 |
| 3 | 1 | 0 | 0 | 4 | 1 |

Noch nicht angewandt: Q23 und Q27 aus `chatgpt-3-ausrichtung.md`, L6 und L7, die Kettenlänge aus Abschnitt 1.

## 3. Literaturcheck zur Neuheit (kurz, nicht erschöpfend)

Stand der Suche am 02.12.2026 (arXiv, alphaXiv, Websuche; keine Zitationsdatenbank):

- J. Yang, arXiv:2609.14393 (v3, 12.10.2026): R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ für m ≥ 3 über jedem Körper. Steigung 24/5.
- Tsyganov u. a., arXiv:2609.22054 (18.09.2026): R(⟨3,2,m⟩) > 24m/5 über jedem Körper, ⟨3,2,5⟩ = 25. Steigung 24/5.
- Keine Arbeit mit einer Steigung über 24/5 für ⟨3,2,m⟩ gefunden, auch nicht für Charakteristik ≠ 2.

Damit ist 606/125 nach dieser kurzen Suche nicht vorweggenommen. Neuheit ist damit nicht festgestellt.
