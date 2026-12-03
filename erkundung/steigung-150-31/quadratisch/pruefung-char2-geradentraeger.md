Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu antigravity-char2-rang-neun (Charakteristik 2, m = 9, Fall A, Zweig (V1))

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-rang-neun.md` (PR 431, Antigravity, Gemini 4 Neon, Reasoning high, Auftrag vom Chat außerhalb des Projekts). Teil 1 von Hand gelesen am 03.12.2026; Script 1 mit `python3 -I -B` wiederholt (Exitcode 0). Teil 2 (Orientierungsrechnung) nur überflogen. Als gegeben genommen: (V1), (V2), die Herleitung von (D) aus gemini-15 Schritt 4A, höchstens vier Normalen je Faser (Astra, schluss.md; Gemini, gemini-17 Schritt 1), rk Sym³ = 10, die einzige Relation R auf H.

**Ergebnis der Lesung:** Kein Fehler gefunden in Teil 1. Damit ist der Zweig (V1) von Fall A bei ⟨3,2,9⟩ in Charakteristik 2 ausgeschlossen, und zwar über eine reine Inzidenz- und Zählrechnung, nicht über rk M. Offen bleibt der Zweig, in dem (V1) scheitert (r₀ = 7, (R1)–(R9) aus gemini-16).

## Nachgerechnet

- **1.1.**
  - h^(1) = c₁²h₁₁ + c₂²h₂₂ und h^(2) = h₀ + a₁²h₁₁ + a₂²h₂₂ verschwinden an ω (Charakteristik 2).
  - Auf einer Faser ist h₀ = p₁²h₁₁ + p₂²h₂₂, also d_P ≤ 2.
  - Hilfssatz 1: Ausrichtung auf zwei Geraden erzwingt (c₁c₂′ + c₂c₁′)² = 0. Beide Geraden gehen durch P, also n_ω = s·n_ω′, im Widerspruch dazu, dass die Normalen projektiv verschieden sind.
- **1.2.**
  - Parametrisierung P = a(ω) + τ_P(c₁, c₂) auf L_ω; in Charakteristik 2 liegt (c₁, c₂) auf der Geraden. Daraus h^(2)|_P = τ_P²·h^(1)|_P.
  - Hilfssatz 2: dim W_L ≤ 18 − 9 − 1 = 8, weil der Kern H ⊗ ℓ_ωP₁ und R enthält. Ferner |A(ω)| ≤ (3 − 2)(6 − 3) = 3.
- **1.3.**
  - m_ω(t^k h^(i)) = 0 gibt eine 5 × |S_bad|-Vandermonde-Bedingung mit den Exponenten 0 bis 4; also S_bad = ∅ oder |S_bad| ≥ 6.
  - Typ I: Die aktiven Fasern liegen in A(ω), dazu (D) über l_{ω,P} = m_{ω,P}∘T_P; also k₂ + k₁^al = 3.
  - Typ II: k₂ + k₁^na ≥ 6 und k₂ + k₁^al ≤ 2.
- **1.4.**
  - Schritt A: B ≥ 4 erzwingt mindestens 18 > 17 Punkte.
  - Die Ungleichungen (I) und (II); (I) − (II) gibt 2b₁^al ≤ C(B, 2) − 3B + 4, negativ bei B = 2 und B = 3.
  - B = 1: N₂ ∈ {5, 6}; die Paarsummen 13 > 10 bzw. 17 > 15 widersprechen sich.
  - B = 0: N₂ ∈ {7, 8}; 24 > 21, und bei N₂ = 8 höchstens acht Dreipunktgeraden auf acht Punkten.

## Hinweise

- **Abhängigkeiten.** Der Schluss stützt sich auf (D) aus gemini-15, die Schranke von vier Normalen je Faser und (V2), alle bereits gegengelesen. rk M = 9 und χ werden nicht gebraucht; damit ist auch Astras offener Punkt in `schluss.md` für diesen Zweig erledigt.
- **Teil 2.** Er zeigt nur, dass reine Ω-Daten mit rk M = 9 über GF(2^k) reichlich existieren; das bestätigt die Lesung zu gemini-17.
- **Stand bei ⟨3,2,9⟩, Charakteristik 2, Fall A.** Offen ist nur noch der Zweig mit r₀ = 7, (R1)–(R9).
