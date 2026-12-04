Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-27 (Profil (1,1,0,1,2) des Tupels (4,0,1,0,0,4,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-27-m11-profil-rho-zwei.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `f0fb7edb9ef279a9503d3c1f41e798ddd2f4eac00e8c99f9539dace6f3a17b69`. Laut Datei gelesen am main-Stand `75de9e8`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden. Laut Text entfällt das Profil (1,1,0,1,2) über Hebel (c). Ich habe den Ausschluss Schritt für Schritt nachgerechnet. Von (4,0,1,0,0,4,0) bleiben damit die beiden Profile mit t_λ = 1 offen: (1,1,1,1,1), bei dem der Unterfall q_Y = 2 im echten Rangabfall schon entfällt, und (1,1,1,1,2). Eine unabhängige Zweitlesung des Ausschlusses steht aus.

## Nachgerechnet (Hebel (c), §3)

- §3.1, v = v₀|_Ω ∈ N: Wegen g_δ ∈ U verschwindet (d_δ − t_δ)v₀ auf Y. Der Zeuge e_R = a_k²b_d(d_δ − s_δ)v₀ gibt (d_δ − s_δ)v ∈ Z. Die Differenz ist (t_δ − s_δ)v ∈ U ⊕ Z = N, und es gilt t_δ − s_δ = b_d/a_k ≠ 0.
- (27.13): B(g_δ) = d_λζ. Dafür wird a_δ = d_λℓ + d_μm₀ zerlegt, P(ℓb₀v₀) = ζ aus SOL1 (1) benutzt und P(m₀b₀v₀) = m̄₀P(b₀v₀) = 0.
- (27.14): die punktweise Identität auf B_* aus SOL1 (4) mit d_δ − d_* = d_λ(ℓ − ℓ_*).
- (27.15): Auf den Blöcken B ≠ B_* gilt M_B = F^B nach (25.10). Deshalb projizieren alle Anteile außerhalb von B_* auf null. Auf B_* liegen g_δ, v und c_λv in K″. Das ergibt d_λζ = (d_* − t_δ)P(b₀v) ≠ 0. Das stimmt mit (25.26) überein.
- §3.2, eine einzige Y-Faser: Für zwei Punkte im Y-Träger von v₀ gilt δ·Δ = 0 mit konstantem Δ. Ableiten nach z gibt δ′·Δ = 0, und mit δ′ = a_dδ + b_dμ und b_d ≠ 0 folgt μ·Δ = 0. Da δ und μ unabhängig sind, ist Δ = 0. Dann gilt t_δ = δ(P_Y).
- §3.3, μ(P_Y) = t_*:
  - Aus B(v₀) = 0 folgt ξ_Y = −ξ_Ω ≠ 0.
  - ξ_Ω liegt nach (25.10) im t_*-Eigenraum von m̄₀.
  - b₀y ist auf der einen Faser P_Y getragen, und dort wirkt m₀ als μ(P_Y).
  - Benutzt wird nur, dass m₀K″ ⊆ K″.
- §3.4, P_Y = P_*: n(z)·(1, P_Y) = 0 gilt identisch in z, und P_Y ist konstant. Also liegt (1, P_Y) im gemeinsamen Kern der beiden konstanten Normalen, und deren gemeinsamer Punkt ist P_*. Daraus folgt t_δ = δ(P_*) = d_*, im Widerspruch zu (27.15).
- §0, Unabhängigkeit von δ und δ′: Die Determinante ist b_d ≠ 0.

## Nur gelesen, nicht nachgerechnet

- Die Blockzerlegung von M, also dass die Einschränkung eines Elements von M auf einen Block wieder in M liegt (FP3–FP5 aus C8, über C12 und C19). (25.10) braucht sie, ebenso die Invarianz von Θ(J³) unter den Faserfunktionen.
- Dass die a-Punkte der Y-Fasern im Scherrahmen konstant sind. Das ist auch in SOL2 und C25 (25.13) benutzt.
- Die Zeugenformel (24.10). Ich hatte sie bei chatgpt-24 nur gelesen, Astra hat sie in PR 450 nachgerechnet.
- Hebel (a) und (b): (27.1)–(27.12), darunter die neue Bedingung m₀²k + v₀ ∈ HP₁ und Q(ker u) = Fg_δ. Für den Ausschluss werden sie nicht gebraucht.

## Anmerkung

Hebel (c) nutzt nur drei Dinge: den bewegten Anteil b_d ≠ 0 einer Nullrichtung mit (d − t)v₀|_Y = 0, die Quotientenwirkung von m₀ und die Lage von P(F^Ω) im t_*-Eigenraum. Ob das Argument mit der einen Y-Faser auf (1,1,1,1,ρ) übertragbar ist, ist offen. Dort liegt der Y-Träger nach (24.19) auf einer Geraden durch P_c, und P_c ist im echten Rangabfall bewegt.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
