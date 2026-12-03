Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 437 (GPT 6.2 Sol: zwei Tupel bei m = 11)

Gegenstand: `erkundung/sol-m11/herleitung.md` und `bericht.md` (Codex, GPT 6.2 Sol, Reasoning high, Prompt vom Chat), Quellstand main `0a28f1a`. Von Hand gelesen am 03.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden in (5), (6), (7), (8) und den beiden Abschlüssen. Laut Text sind beide Tupel bei r = 54 ausgeschlossen, (3,1,1,0,0,5,2) und (3,0,1,0,1,4,1). Die neue Rechnung ist kurz und trägt viel. Sie sollte unabhängig gegengelesen werden, bevor man sich auf sie stützt.

## Fehler im Auftrag des Chats

Der Auftrag nannte als Länge „⌈(24m+2)/5⌉ = 55“. Richtig ist ⌈266/5⌉ = 54. Sol hat das bemerkt.

Ein Ausschluss von r = 54 ergibt R(⟨3,2,11⟩) ≥ 55. DIM1 habe ich nachgerechnet: x = v + g + 2d + 2e + h* = 6 für beide Tupel, also 5r = 270.

## Nachgerechnet

- **(5) P(c_μκ(J)) = 0.**
  - c_μ = b_μ − a_μb₀. Daraus c_μπ(j) = b_μπ(j) − a_μ(b₀π(j)) ∈ K′ + K′P₁ ⊆ K″ (vierte Brent-Gruppe).
  - c_μj ∈ M (T17).
  - b₀c_μj ∈ M:
    - außerhalb von B* wegen der Blockinvarianz;
    - auf B* im festen Block wegen c_μ|B* = 0;
    - im bewegten Block wegen (3): b₀c_μ = αc_μ + βc_λ.
  - Die Rechnung braucht K′ = S nicht und trägt deshalb auch bei g = 1.
- **(6).** Es gilt 2w_μ + u_{μ′} = −u_μ(h^d) ∈ L nach (5). Mit u_μ(h) = 0 ist u_{μ′}(h) = βu_λ(h). Dass w_μ ∈ U liegt, folgt aus D2* und c_μ|Y = 0.
- **(7).**
  - Auf Y gilt r_λ = 0, weil g₁ ∈ U auf Ω getragen ist. Also r_λ ∈ M.
  - Auf B* gilt nach D2* w_λ = b₀u_λ + (c_λ/c_μ)w_μ, mit w_μ = −βg₁/2 und (c_λ/c_μ)β = b₀ − α aus (3). Daraus folgt r_λ = −(b₀ + α)g₁/2.
- **(8).**
  - b₀g₁ ∈ M, also B(g₁) = 0.
  - g₁ ∈ S, weil u_λ(h) ∈ S nach L2 (E_λ ⊆ S, Übergabe §5.2/5.3) und l ∈ L ⊆ S. Also g₁ ∈ L.
- **Rang-eins-Schluss.**
  - Auf ker(u_μ|H) gilt ψ(h)|B* = 0 (D2*, c_μ ≠ 0).
  - c_λψ(h) = b₀e − w_λ(h) liegt in M und verschwindet auf B*, also liegt es in N. Andererseits ist Ξ = e. Daraus folgt e = 0.
  - u_λ|H verschwindet also auf ker(u_μ|H) und hat Rang ≤ 1, mit demselben Funktional wie u_μ.
- **Abschluss A.** Rang ≤ 1 widerspricht ε ≥ 2 bei H_λ = H (übernommen aus C15 B2).
- **Abschluss B.** Ein gemeinsames Funktional vom Rang eins widerspricht (A15.2) bei dim E ≤ 2. dim E ≤ 2 folgt aus R = 1 und dim(S ∩ ker B) = 1.

## Nicht nachgerechnet

- Die Herleitung von t_all > 0 für Tupel B im Nullzweig, also der Absatz mit a_iv₀ ∈ E und der Faserträger.
- Die Kopplung (2) im Einzelnen. Ich habe sie als Gegenstück zu C19 (19.1) und C21 (21.8) gelesen.
- (1) mit K″ = K′ + M. Das setzt d_Y = 0 voraus, und das folgt aus d = d_Ω = 1.
- Die Teile zum festen Block, die aus C20 §2 übertragen sind.
- Die Eingänge aus C15 B1 und B2, darunter H_λ = H, ε ≥ 2 und (A15.2). Sie sind übernommen.

## Hinweise

- **(6)–(8) umgehen die Fallunterscheidung von C21** nach ν, Eigenraum, Y-Zeugen und Punktbedingung. Das Argument müsste dann auch m = 10, Fall 2 kürzer erledigen. Das wäre eine gute Kontrolle: Wenn (6)–(8) bei m = 10 dasselbe Ergebnis liefern wie die lange Kette, spricht das für beide.
- **Gegenlesung.** Wegen der Kürze und Tragweite würde ich (5) und (7)–(8) von einem zweiten Modell lesen lassen, wie bei m = 10.
- **Was bei m = 11 offen ist.** Es bleiben die Tupel (3,0,0,0,3,3,0) und (4,0,1,0,0,4,0).
