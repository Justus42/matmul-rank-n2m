Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-21 (m = 10, Fall 2: bewegter Block, letzte Zweige)

Gegenstand: `chatgpt-21-m10-bewegter-block-abschluss.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: L4 mit den Identitäten R_i(z) = 0, R_i′(z) = −D_z u_i, R_i″(z) = −2D_z w_i; FP3–FP5; (21.1) mit e_R|_Ω ∈ Z; die in den Lesungen zu chatgpt-18 bis -20 nachgerechneten Bausteine.

**Ergebnis der Lesung:** Kein Fehler gefunden in §2 bis §5. Damit entfallen bei m = 10, Fall 2 auch die Zweige (1, 0) und (2, 0), also der ganze Fall 2 (3,0,1,0,0,4,1). Das gilt auf Prosaebene und unter allen übernommenen Bausteinen aus chatgpt-12 bis -21.

## Nachgerechnet

- **§2.**
  - Mit n = (−t*, μ) affin in z ist n·c = c_μ und n₁·c = c_{μ′}. Aus n₁·c = b₀n·c folgt (21.3).
  - β_d = 0 hieße b₀ = α_d auf B*, im Widerspruch zu FP4.
  - P* ist eindeutig, weil die räumlichen Teile von n₀ und n₁ unabhängig sind. Aus n₁·(a − P*) = −c_μ und μ·(a − P*) = 0 auf B* folgt (21.4); daraus (21.5).
- **§3, (21.6) und (21.7).**
  - Totales Ableiten von Σμ_iR_i(z) und Σμ_iR_i′(z), mit dem μ′-Term.
  - u_{μ′} = α_du_μ + β_du_λ auf H. Mit u_μ(H_μ) ⊆ L₀ folgt w_μ(h) ∈ E. D2* gibt w_μ|_Y = 0, also w_μ(h) ∈ G.
  - Anwenden von B ergibt (21.7).
- **§4.1.**
  - K″ = K′ + M wegen d_Y = 0; m₀K″ ⊆ K″.
  - B(E) und P(ℓM) liegen im Bild von F^{B*}, dort wirkt m₀ als t*. Daraus (21.8) und (21.9).
- **§4.2 und §4.3 (ν = 2).**
  - r = c_λψ̃(h) = b₀v₀ − w_λ(h) liegt in M und verschwindet auf B*, also r ∈ N, entgegen Ξ(r) = v₀.
  - Bei G = 0 gilt ker A = u_λ(ker u_μ|_H) ⊆ L₀. Das erzwingt A ≠ 0 und ker A = L₀ und führt auf §4.2.
- **§5.1 (A = 0).**
  - B(G) ≠ 0 nach (21.7).
  - Die Eigenlinien von m₀ auf E haben die Eigenwerte t* (für G) und t₁ ≠ t* (für L₀).
  - v₀ verschwindet auf B*; mit E|_Ω ⊆ N folgt c_λv₀ ∈ M, also Ξ(b₀v₀) = v₀ und P(ℓb₀v₀) = ζ. Auf dieser Projektionsgeraden hat m₀ aber den Eigenwert t* statt t₁.
- **§5.2 (A ≠ 0, G = L₀).** ℓb₀v₀ = ℓ*b₀v₀ + α_d(ℓ − ℓ*)v₀ − c_λv₀ auf B*, jeder Term in M_{B*}. Also P(ℓb₀v₀) = 0, entgegen ζ.
- **§5.3 (A ≠ 0, G ≠ L₀).**
  - Unterfall a_g = 0: w_μ(h) = −(β_d/2)g₁. D2* in beiden Richtungen und (21.3) geben b₀g₁ = 2w_λ(h) − α_dg₁ auf B*, mit w_λ(h) ∈ U.
  - Unterfall a_g ≠ 0: Auf Y ist v₀|_Y ein ℓ-Eigenvektor, also auf einer Faser P getragen. Auf B* gilt g₁ = (ℓ − ℓ(P))v₀. Der Vergleich der D_E-Gleichung für v₀ auf B* und auf Y gibt m₀(P) = t*, also P = P*. Dann (21.13).
  - In beiden Unterfällen liegt b₀g₁ in M, entgegen B(g₁) = ζ.

## Hinweise

- **Abhängigkeiten.** Der Abschluss stützt sich auf die gesamte Kette chatgpt-12 bis -21 und auf die Lesungen dazu, die jeweils Teile nur gelesen haben. Insbesondere sind von §1 hier (20.7), (20.8) und E|_Y ⊆ I nur von ChatGPT selbst nachgerechnet. Für den Ausschluss werden sie aber nicht gebraucht: Die Beweise in §4 und §5 verwenden (21.1) und nicht die lokale Obstruktion.
- **Stand bei m = 10.** Offen bleibt Fall 1 (3,0,0,0,2,3,0) mit drei Haushalten (t = 8 zweimal, t = 9).
- **m = 11.** Nach §7 übertragen sich der ν = 2-Ausschluss und die Zweige mit A ≠ 0 auf (3,0,1,0,1,4,1), sofern dim E = 2, u_λ(H) = E und u_μ = A u_λ gelten. Offen bleibt dort ν = 1 mit A = 0.
