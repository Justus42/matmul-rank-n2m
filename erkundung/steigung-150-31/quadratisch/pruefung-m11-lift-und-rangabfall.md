Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-28 (Profile mit t_λ = 1 des Tupels (4,0,1,0,0,4,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-28-m11-lift-und-rangabfall.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `77fb991fa8ab10b85ed3a03a12212cfa34af220a5261237e132d7cb82ef40e5c`. Laut Datei gelesen am main-Stand `1e51805`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden. Laut Text entfallen beide Profile (1,1,1,1,1) und (1,1,1,1,2) durch einen gemeinsamen Quotientenschluss (28.9)–(28.16), unabhängig von ρ, q_Y und der Alternative Lift oder Rangabfall. Ich habe den Schluss Schritt für Schritt nachgerechnet. Zusammen mit SOL2 und C24–C27 bleibt damit für das Tupel (4,0,1,0,0,4,0) bei r = 54 laut Text kein Profil offen. Eine unabhängige Zweitlesung steht aus. Sie sollte (25.10) einschließen, weil C27 und C28 beide daran hängen.

## Nachgerechnet

- (28.3) und (28.4), also (25.10) erneut: Auf B ≠ B_* gilt J|_B ⊆ M_B, weil c_λ auf B invertierbar ist und M_B stabilisiert. Mit der Invarianz unter a_i und b_i und mit T7 folgt F^B = M_B. Deshalb liegt P(F^Ω) im t_*-Eigenraum V_* von m̄₀.
- (28.5) und (28.6): Auf einer Y-Faser Q wirkt m₀ als μ(Q). Zwei verschiedene konstante Punkte haben verschiedene Niveaus μ(Q), denn die Determinante ist β_d(μ₁λ₂ − μ₂λ₁) ≠ 0. Das einzige Y-Niveau t_* gehört zu P_*.
- (28.7), doppelte Lokalisierung: Für x ∈ K′ mit B(x) ∈ V_* liegen P(x_Y) = −P(x_Ω) und P(b₀x_Y) = B(x) − P(b₀x_Ω) in V_*. Die Faserbeiträge sind Eigenvektoren zu paarweise verschiedenen Eigenwerten. Also verschwinden alle Beiträge außer dem von P_*.
- (28.9)–(28.10): G = p − b(ℓ_* + τ₀)v₀ mit B(G) = bζ. Die Kopplung (28.1) gilt punktweise. Auf der Faser P_* ist m₀ − σ = 1/b, also verschwindet G dort.
- (28.11)–(28.12): P(G_Y) = P(b₀G_Y) = 0, daraus P(G_Ω) = 0 und P(b₀G_Ω) = bζ.
- (28.13)–(28.15): Auf B_* gilt G = b(ℓ − ℓ_*)v₀, und mit (28.2) folgt b₀G = α_dG − b·c_λv₀. Der Differenzvektor b₀G_Ω − α_dG_Ω + b·c_λv₀ ist auf Ω \ B_* getragen und projiziert nach (28.3) auf null. Mit P(G_Ω) = 0 und c_λv₀ ∈ M folgt P(b₀G_Ω) = 0, im Widerspruch zu bζ ≠ 0.
- §1.1: Die Herleitung von c_λv₀ ∈ M aus P(c_μS) = 0, der dritten Fehleridentität und c_λ|_Y = 0.
- §§3–4: Die Einordnung der vier Fälle ändert den Schluss nicht. Er benutzt nur E = ⟨p, v₀⟩, B(p) = bζ, B(v₀) = 0, die Kopplung (28.1), (28.2), (28.3) und c_λv₀ ∈ M.

## Nur gelesen, nicht nachgerechnet

- Die Blockzerlegung von M (FP3–FP5 aus C8, über C12 und C19): Die Einschränkung eines Elements von M auf einen Block liegt wieder in M, und M_B ist auf B ≠ B_* unter a_i, b_i und c_i invariant. Dazu T7 als F^r = K′ ⊕ Θ(J³). Die Dimensionen passen: 21 + 33 = 54.
- Die Kopplung (28.1) aus SOL2 und C24 (24.13), die Blockidentität (28.2) aus SOL1 (4) und die Existenz von P_* mit μ(P_*) = t_*.
- Dass die a-Punkte auf Y konstant sind.

## Anmerkung

Der Schluss ist kurz und benutzt kaum etwas vom Profil. Gerade deshalb sollte eine Zweitlesung prüfen, ob er zu viel zeigt. Insbesondere wäre zu prüfen, ob dieselbe Rechnung auch Lagen ausschließt, die laut früheren Dateien möglich sein sollten. Mir ist kein solcher Fall aufgefallen. Profile mit t_λ = 0 haben kein p mit B(p) ≠ 0 und dieser Kopplung.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
