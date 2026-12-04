Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-24 (Restprofile des Tupels (4,0,1,0,0,4,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `9c82d24b6d260df11f05bf55320f841a5edf29ed507c32788e8d6cb6d8106ba3`. Laut Datei gelesen am main-Stand `87f96c2`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden. Die beiden Ausschlüsse tragen nach meiner Rechnung. Die feste Rohnormale (1,1,1,1,ρ) entfällt für ρ = 1, 2. Im bewegten Profil (1,1,0,1,ρ) entfällt der Unterfall v₀ ∈ J. Es bleiben die bewegte Rohnormale mit (1,1,0,1,ρ) und v₀ ∉ J sowie mit (1,1,1,1,ρ), jeweils ρ ∈ {1,2}. Die Schlüsse sind kurz und benutzen nur Eingänge aus SOL2 und T17. Eine unabhängige Zweitlesung steht aus.

## Nachgerechnet

- (24.1): m₀ wirkt punktweise diagonal auf F^r. Nach SOL2 stabilisiert es K″. Der induzierte Operator auf F^r/K″ wird von einem Produkt verschiedener Linearfaktoren annulliert, ist also diagonalisierbar. Deshalb schneiden sich Kern und Bild von m̄₀ − t_* nur in null.
- (24.2) L ∩ J = 0: Für 0 ≠ x ∈ L ∩ J liegt m₀x in K′, und B(m₀x) = m̄₀B(x) = 0. Also m₀x ∈ L = Fx. Das ist ein affiner Annullator von x ∈ J und widerspricht K35a (h ∈ J, h ≠ 0 ⇒ dim hP₁ = 3). Das Argument gilt für beide Blockarten.
- §1.2: Aus p, m₀p ∈ E ⊆ K′ und D_{m₀}(K′) = J folgt p ∈ J. m₀p ∈ J würde (m₀ − t_*)p ∈ L ∩ J ergeben.
- §1.3: Wegen T17 gilt c_λJ ⊆ K″. Weil c_i auf Y verschwinden, folgt c_λp ∈ M. Dann P(c_λm₀p) = m̄₀P(c_λp) = 0 und P(c_λv₀) = 0, also γ(v₀) = 0 nach (2). Aus B(v₀) = 0 folgt b₀v₀ ∈ K″ mit Ξ(b₀v₀) = v₀. (1) gibt P(ℓb₀v₀) = ζ. Punktweise gilt ℓb₀v₀ = (m₀ − t_*)ℓb₀p, also ζ ∈ Bild(m̄₀ − t_*). Zugleich ist ζ ein t_*-Eigenvektor (SOL2). Mit (24.1) folgt ein Widerspruch. Die Vertauschung von P mit m₀ ist zulässig, die mit ℓ wird nicht benutzt.
- §2.1: v₀ ∈ J widerspricht (24.2). Die Folgerung, dass δ dann eine Ausnahmerichtung ist, stimmt mit dem Richtungsabschluss in SOL2 überein.
- §2.2: Die Koszul-Zerlegung von (−d_δh^d, h^d, 0) in den Koordinaten (1, d_δ, m₀), daraus k ∈ D_{d_δ}(H) und m₀²k + v₀ ∈ J. Weiter k ≠ 0 und m₀³k ∉ K′.
- §2.3: die Umformung zu (24.7) aus u_δ(h) = 0, u_μ(h) = v₀ und δ′ = a_dδ + b_dμ. Weiter w_δ(h) ≠ 0 über ψ = φ·ψ(h) auf H, die Produktidentität und T7, sowie φ(k) ≠ 0 über L ∩ U = 0. In (24.8) die Aussagen E ∩ U = Fg_δ und q_Y = 1.
- §2.4: dim D_{d_δ}(H) = 1, denn zwei unabhängige Vektoren gäben zwei Relationen nur in X₀, X_δ und damit e_R = 0 nach (24.11).
- §3.1: p ∈ J ergäbe ℓv₀ ∈ K′ und mit D_ℓ(K′) = J dann v₀ ∈ J.
- (24.17) und (24.18): Ich habe die Einsetzung von m₀p = σp + (ℓ + τ₀)v₀ ausgerechnet. Die beiden Koeffizienten sind f(P_c)g_λ − g(P_c)f_λ und f(P_c)g_μ − g(P_c)f_μ mit P_c = (1, −τ₀, σ). P_c liegt nicht auf X_μ = t_*X₀, weil σ ≠ t_*.
- (24.19): die Einschränkung von (24.13) auf Y bei p|_Y = k_Y v₀|_Y.
- Im Lift-Fall (24.16) habe ich selbst nachgesehen: Der Trick aus §1.3 liefert dort nur ζ ∈ Bild(m̄₀ − σ). Das ist wegen σ ≠ t_* kein Widerspruch. Das bestätigt die Aussage der Datei.

## Nur gelesen, nicht nachgerechnet

- Die Ableitungsidentität vor (24.5). Nach C21 §3 gilt R_i(z; ξ̇, η̇_i) = D_z u_i(h). Daraus folgt q_zη̇_i − a_ih^d = (D_z/A₀(z))·u_i(h). Die Datei setzt den Faktor stillschweigend auf eins. Ein anderer Faktor ungleich null würde nur v₀ in (24.5)–(24.9) umskalieren. Die beiden Ausschlüsse benutzen (24.5) nicht.
- Die Kommutatoridentität für u_δ(m₀k) in §2.3.
- (24.9), die allgemeine Zeugenformel (24.10) und (24.12).
- Die formale Division in (24.15) bis (24.16).

## Anmerkungen

- Die Fundstelle „C4 K35a“ ist wie schon in SOL2 ungenau. In chatgpt-4 steht K35, K35a ist der Fall D = 1.
- Die Tabelle am Ende teilt die zweite Zeile in v₀ ∈ J und v₀ ∉ J auf. Ausgeschlossen ist nur der erste Unterfall.
- Der Hebel aus §1 ist allgemein: Der von m₀ auf F^r/K″ induzierte Operator ist diagonalisierbar, und ζ ist ein t_*-Eigenvektor. Ob das bei m = 10 Fall 1 oder bei (3,0,0,0,3,3,0) etwas bringt, ist offen.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
