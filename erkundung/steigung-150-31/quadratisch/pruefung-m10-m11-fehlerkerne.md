Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-15 (m = 10, Fall 2; m = 11)

Gegenstand: `chatgpt-15-m10-m11-fehlerkerne.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: R1 und L4 (gemeinsame Ableitung), D2*, Q17 in der Form aus chatgpt-13 A0, die Kommutatoridentität aus chatgpt-10, K35, K35a, L6 (Θ injektiv) und chatgpt-14 §4.

**Ergebnis der Lesung:** Kein Fehler gefunden im Rang-eins-Lemma A15.2 (A1.1 bis A1.3). Damit entfällt bei m = 10, Fall 2 der Zweig ε = 1. A2, A3 und Teil B sind nur gelesen, nicht nachgerechnet; Ausnahmen siehe unten.

## Nachgerechnet

- **A1.1.** w_λ(x) = −½u_λ(ẋ) ∈ Fp. Nach D2* ist w_λ(x) = −c_λψ(x) auf Ω und null auf Y. Fall ψ(C) = 0: C ∩ h₀P₁ hat Dimension mindestens 2. Die Relation g(h₀f) − f(h₀g) liefert drei unabhängige quadratische Relationen, der Q17-Zeuge hat aber höchstens Rang q_Y ≤ 2. Sonst w_μ = (c_μ/c_λ)w_λ, also q = (c_μ/c_λ)p und E = Fp + Fq ⊆ U.
- **ψ-Identität.** Aus u_λ(h) = π(ℓh) − ℓπ(h) + c_λh folgt ψ(ℓh) = ℓψ(h) − c_λh + u_λ(h) auf Ω. Damit sind die Formeln für ψ(x) und ψ(y) in A1.2 und für ψ(x) in A1.3 richtig.
- **A1.2.**
  - Bei α(h₀) = 0 gilt C = h₀P₁, dim K₂(C) = 18 − 10 = 8 > 6.
  - Sonst folgt gp = fq aus A15.1. Auf I = supp p ist g = F₁f und ψ(y) = F₁ψ(x). Beide liegen in F(p/c_λ), und F₁ ist auf I nicht konstant; also ψ(x) = ψ(y) = 0.
  - Die Relation X₀(gx − fy) hat Zeilenfehler null. Ihr Y-Fehler verschwindet, weil u(J³₀) ⊆ E ⊆ U.
- **A1.3.**
  - Die Ersetzung μ ↦ μ − cλ ist eine formale Richtung, kein Rahmenwechsel; damit q = 0 und c_μ = 0 auf I.
  - Bei α(h₀) = 0 gilt c_μh₀ = 0 global. Das widerspricht der Injektivität von Θ: c_μh₀ = Θ(−a_μh₀, μ₁h₀, μ₂h₀).
  - Sonst ist x = h₀L ∈ C mit ψ(x) = 0. Für M = y⊗L² − x⊗Lg gilt y·L² = x·Lg, und die Zeilenkontraktion ist (x/2)(g(a)l − L(a)g_vec). Diese liegt im Koszul-Bild von x ∈ H, ihr u-Bild also in U.
- **Anwendung bei m = 10.** Nach chatgpt-14 §4 gilt H_λ = H, also ε = rk(u_λ|H), und die Faktorisierung ist erzwungen. Bei ε = 1 ist A15.2 anwendbar.
- **B2, Zahlen.** dim V₀P₁ = 3 + 3 − 1 = 5 = n. Koszul-Rang auf J³: 3·11 − 5 = 28 = 3·21 − 35.

## Hinweise

- **Reichweite von A15.2.** Das Lemma braucht weder h* = 0 noch H_λ = H, wohl aber dim E ≤ 2 (nur im Fall ψ(C) = 0) und die Faktorisierung. Ohne H_λ = H ist rk(u_λ|H) = 1 nicht dasselbe wie ε = 1 (B1).
- **Nicht nachgerechnet.**
  - A2: die Formeln b_e + r_e = 2 + ω, dim K₂(C) ≤ ν + 6ω, dim HP₂ ∈ {13, 16} und der Ausschluss von dim HP₂ = 13 bei ν = ω = 0.
  - A2.1: der spezielle Richtungsabschluss bei dim HP₁ = 8.
  - A2.2: der gesättigte Zweig.
  - Die Tabelle A3.
  - B1: Ausschluss von t_all = 0.
  - B3.
- **m = 10, Fall 2 bleibt offen**, mit sechs notwendigen Zweigen nach ν und ω (A3).

## Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (nur Prosa)

Die Aufzählung in `erkundung/steigung-150-31/restliste/` (Codex, PR 415) nimmt die Voraussetzungen des Arithmetiksatzes aus Paket 9 ohne 17 ≤ m. Sie ergibt für m = 7 bis 16 genau zehn Tupel: zwei bei m = 10, vier bei m = 11, eines bei m = 15, drei bei m = 16. Für m = 7, 8, 9, 12, 13, 14 bleibt kein Tupel.

- **m = 15, 16:** in Prosa ausgeschlossen (chatgpt-12 bis -14).
- **m = 10:** Fall 1 (eine kubische Relation κ₀) und Fall 2 (nur ε = 2, sechs Zweige) offen.
- **m = 11:** vier Tupel offen. Beim Tupel (3,0,1,0,1,4,1) ist t_all = 0 laut chatgpt-15 ausgeschlossen (nicht nachgerechnet).
