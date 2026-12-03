Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-13 (m = 16 und m = 10, Fall 1)

Gegenstand: `chatgpt-13-m16-m10-restfaelle.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Die Eingangssätze (K33, K35, K35a, L1, L3a, Q17/Q18, Q46, T17, FP3–FP5, D1a, D1e) wurden als gegeben genommen und nicht neu geprüft.

**Ergebnis der Lesung:** Kein Fehler gefunden. Bei m = 16 bleibt für das Tupel (4,0,1,0,0,7,3) nur der Zweig V₁ = 0 mit dem Gleichheitshaushalt aus A5. Bei m = 10, Fall 1 bleibt genau eine kubische Relation κ₀ auf H.

## Nachgerechnet

- **Fundstellenkorrektur:** K36 (chatgpt-4) gibt n ≥ 6 aus V₁ ≠ 0. Also folgt n < 6 ⇒ V₁ = 0 aus K36, wie in chatgpt-13 angegeben.
- **A0:** 3ρ_H − s = 5s + 3Δ_H mit ρ_H = Δ_H + 2s. Die Schranken q_Y ≤ min(4ν, 3 − ε + ν) und ω ≤ ε − ν passen zu D1b mit g = 0.
- **A1:** Alle vier Zeilen der Tabelle (12, 20, 15, 18) sind gegen den Bedarf 21 nachgerechnet. Zur Verschärfung: Es gilt d_Y = 0, also liegt der Zusatzvektor von K″ über K′ ⊕ Z in M = K″ ∩ F^Ω. Damit ist P(a_iK″) von T_iη aufgespannt, und bei R = 1 liegen beide auf einer Geraden. Mit c_iJ ⊆ K″ folgt dim B(E) ≤ 1 und mit L1 dim E ≤ 2.
- **A2, Satz (A-K):** a_μu_λ − a_λu_μ = (μ₂ − μ₁T)(a₂u₁ − a₁u₂). Die Verschiebung liegt also in der dritten Koszul-Familie und damit in E. Aus T17 folgt P(c_μ a_i x) = P(a_μ c_i x) ∈ P(ℓ₀K″) = 0, also u_μ(H) ⊆ L₀. Rang des Paares auf H gleich 4 bei Teilrängen ≤ 2 ergibt u_λ(H) = E.
- **A3:** Δ_H = 3, ρ_H = 9, dim HP₁ = 12, dim HP₂ = 18, dim K₂(H) = 24. Ausschluss von r_e = 2. Ausschluss von r_e = 1: Die generische Kombination hat Rang 1, also u₂ = α·q bei u₁ = α·p. Die Zeilenfehler hängen dann nur von fünf Werten α(h_ij) ab. Die Abbildung von K₂(H_e) dorthin ist injektiv (A0, wegen q_Y = 0). Also 6 ≤ dim K₂(H_e) ≤ 5. Ferner dim(H ∩ H_eP₁) ≥ 7 + 9 − 12 = 4.
- **A4 (Normalform, Schnittlemma):** V₀ = hP₁, H = hP₂ ⊕ Fh′, hP₃ ⊆ J, hP₄ ⊆ S; die Elimination mit K35 in Grad 4 gibt dim(hP₃ ∩ h′P₁) ≤ 1, also Δ_H ∈ {2, 3}.
- **A4.1:** dim(H_e ∩ hP₂) ≥ 3 + 6 − 7 = 2. Die Relation g·(hf) − f·(hg) widerspricht K₂(H_e) = 0.
- **A4.2:** Ausschluss von r_e = 2 und r_e = 0 nachgerechnet. Bei r_e = 1 gilt dim G ≤ 2, also unabhängige Funktionale α, β und eine gemeinsame Bildgerade. Bei generischem λ und α, β unabhängig gilt ker u_λ ≠ ker u_μ auf H_e, also faktorisiert u_μ nicht durch u_λ.
- **A4.2, Abschluss in einer Richtung:** Die Zerlegung HP₁ = hP₃ ⊕ h′P₁ gibt {x ∈ H : ℓx ∈ H} = V₀. Aus h* = 0 folgt Surjektivität der Koszul-Abbildung H³ → J³₀, damit {x ∈ J : ℓx ∈ J} = H. Aus e = 0 folgt Surjektivität der Koszul-Abbildung J³ → Syz(K′), damit {x ∈ K′ : ℓx ∈ K′} = J. Nachgerechnet über die Darstellung (−ℓx, x, 0) als Summe der drei Koszul-Paare: x = y − ℓ_⊥w mit ℓw im kleineren Raum. Mit (A-K) folgt v₀ ∈ J und dim v₀P₁ = 3 > 2 = dim E.
- **B1–B2:** Die Abbildung P₁ → S/HP₂ hat Rang 1; das gilt in beiden Unterfällen 1a und 1b aus chatgpt-6. Ferner dim(ℓP₁ + ℓ′P₁) = 5, dim HP₃ ≥ 29, dim K₃(H) ≤ 1. Bei K₃(H) = 0 ist j* − G(a) ∈ J nicht null und wird von ℓ annulliert.

## Hinweise

- **Gleichheit in A0 und dim HP₂ ∈ {18, 21}:** Die Begründung der Gleichheit über h* = 0 ist nur knapp. Für den Ausschluss braucht man sie nicht. Bei Δ_H = 3 erzwingt schon die Sättigung 24 ≤ 24 dim HP₂ = 18. Bei Δ_H = 2 reicht dim HP₂ ≤ 21: Alle drei Fälle von A4.2 schließen dann genauso aus.
- **Richtung μ:** Sie darf von z abhängen. Die Unabhängigkeit von λ = (1, T) folgt aus der Transzendenz von T.
- **B3 nicht nachgerechnet:** Die polarisierte Identität ℓ(a + Xb)(j* − Xπ(j*)) = F(a + Xb) auf Ω und die Ebenenteilbarkeit von κ₀ sind hier nicht nachgeprüft.
- **B4:** Die Folgerung ist richtig. Das Büschel xI + y·diag(α₁, α₂, α₃) ist nur ein Gegenbeispiel zur Dimensionsfolgerung und kein Verfahren.

## Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 nach chatgpt-13 (nur Prosa)

- m = 16: nur noch V₁ = 0, Δ_H = 3, b_e = 4, r_e = 0, dim H_e = 3, K₂(H_e) = 0, H_eP₂ = HP₂ (A5).
- m = 10: Fall 1 (3,0,0,0,2,3,0) mit genau einer kubischen Relation κ₀; Fall 2 (3,0,1,0,0,4,1) mit t_λ = 1.
- m = 11: die vier Tupel aus chatgpt-12 §4, unverändert offen.

## Möglicher nächster Schritt für m = 16 (vom Chat, ungeprüft)

Der Ausschlussweg aus A4.2 bräuchte im Zweig V₁ = 0 zwei Aussagen:
1. u_μ faktorisiert auf H nicht durch u_λ. Wegen u₁(H_e) = u₂(H_e) = 0 liegt H_e in beiden Kernen. Gefragt ist ker(u_λ|H) ⊄ ker(u_μ|H), mit dim ker(u_λ|H) = 5.
2. Abschluss in einer Richtung: {x ∈ K′ : ℓx ∈ K′} ⊆ J. Wegen e = 0 und h* = 0 reduziert sich das auf {x ∈ H : ℓx ∈ H} = V₀ für jede Richtung ℓ.

Gelten beide, folgt wie in A4.2 v₀ ∈ J und dim v₀P₁ = 3 > dim E = 2.
