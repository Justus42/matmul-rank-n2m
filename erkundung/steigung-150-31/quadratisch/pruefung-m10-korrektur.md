Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-18 (m = 10: Korrektur der Ausnahmerichtungen, Fall 2 und Fall 1)

Gegenstand: `chatgpt-18-m10-korrektur-fehlerzweige-graph.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: Astras Korrektur des Richtungsabschlusses (`erkundung/astra-lage-4/gegenlesen.md`, PR 423), Q14 und Q17/Q18, K35 und K35a, FP3 bis FP5, die Rohkonstanz aus chatgpt-17 §4.1 und §5.1.

**Ergebnis der Lesung:** Kein Fehler gefunden in (18.1), (18.2) mit dem Schluss dim HP₁ = 8, (18.9) mit dem Ausschluss von (ν, ω) = (0, 0) und (18.10). Bei m = 10, Fall 2 bleiben fünf Zweige offen. Bei Fall 1 ist T invertierbar; einen Ausschluss liefert das nicht.

## Nachgerechnet

- **(18.1).** Wegen u_μ(H) ⊆ L₀ gilt im A ⊆ L₀. Die dritte Koszul-Familie gibt a_μu_λ(h) − a_λu_μ(h) ∈ E; mit u_λ(H) = E folgt (a_μ − ℓA)E ⊆ E.
- **(18.2).**
  - Av₀ = αv₀, weil v₀ ∈ E und im A ⊆ Fv₀. Daraus (a_μ − αℓ)v₀ ∈ E und a_μE ⊆ E + ℓFv₀.
  - Sind μ und β = μ − αλ keine Ausnahmerichtungen, steigt die Kette in der richtigen Reihenfolge ab, jeweils zuerst v₀ und dann E:
    - auf K′: v₀ ∈ D_β(K′) = J, danach E ⊆ D_μ(K′) = J;
    - auf J: v₀ ∈ D_β(J) = H, danach E ⊆ H;
    - auf H: v₀ ∈ D_β(H) = V₀, damit ℓv₀ ∈ H, danach E ⊆ V₀.
  - Das widerspricht dim E = 2.
  - Bei dim HP₁ = 9 gibt es keine Ausnahmerichtungen, also dim HP₁ = 8. Q14 mit h* = 0 gibt ρ_H = 4 und dim HP₂ = 24 − (3·4 − 1) = 13.
- **(18.9).**
  - Fall C ⊆ h₀P₁: dim CP₂ = 12 − dim(fP₂ ∩ gP₂) = 9 (K35 in Grad 3), also dim K₂(C) = 3.
  - Sonst: HP₂ = h₀P₃ + h′P₂ hat Dimension 13, also dim(h₀P₃ ∩ h′P₂) = 3. Der Schnitt enthält h′LP₁, und das hat Dimension 3. Also G = LR, und es bleibt die formale Gleichung fF + (Q + Lg)R = 0.
  - Ihre Lösungen bilden einen Raum der Dimension 3, falls f | Q + Lg, und sonst der Dimension 1.
  - Mit (18.8) bei ω = 0 und k = 0: dim K₂(C) ≤ ν. Also entfällt (0, 0).
- **(18.10).**
  - Direktheit von W_P ⊕ βW_P bzw. W_P ⊕ β²W_P ist gleichbedeutend mit det[D_zG, BG] = det[AG, BG] ≠ 0 bzw. det[D_z²G, B²G] = det[(A² + 2zAB)G, B²G] ≠ 0.
  - Der höchste z-Koeffizient ist 2^{d_P}·det B·det[AG, BG], wenn B keine Nullstellen hat. Den Fall mit Nullstellen von B nur gelesen.
  - Aus Tw = 0 folgt β²w = S₀w ∈ W_P, also w = 0.
  - Das gilt nur bei 2 ≠ 0 und für generisches z.

## Hinweise

- **Nicht nachgerechnet:**
  - A1.1: die Bedingung L₁ | Q₂ im nichtkonstanten Fall.
  - A2.2: das bedingte Hilfslemma (18.4) und die Folgerung „fester Block FP5 Grad 0“.
  - (18.6) und die Zweige (0, 1) und (1, 1) im Einzelnen.
  - (18.12) und (18.13).
- **Zurückgenommener Ausschluss.** Den unterwegs angekündigten Ausschluss von (0, 2) hat der Text selbst zurückgezogen, weil [b₀v₀] ≠ 0 in M/N nicht gesichert ist. Das ist richtig so: Die alte Gleichung Ξ(b₀v₀) = v₀ setzte v₀ ∈ J voraus.
- **Abhängigkeit von (18.10).** Das Argument braucht die konstante Rohstruktur der Faserblöcke (chatgpt-17 §5.1). Die hat nur Astra als „hält“ markiert (Abschnitt Rohkoordinaten), der Chat hat sie nicht nachgerechnet.
