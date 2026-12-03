Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A: Analyse des Restzweigs `r_0 = 7` (`(R1)–(R9)`)

## Überblick und Beantwortung der drei Leitfragen

Betrachtet wird der letzte verbleibende Zweig von Fall A für `⟨3,2,9⟩` in Charakteristik `2` über einem Körper `F = K(z)` (`char F = 2`), in dem `(V1)` scheitert: `r_0 = 7`, `dim J_0 = 2`, `dim(J|_Ω) = 7`, Gleichungsliste `(R1)–(R9)` aus `gemini-16-char2-m9-v1-restfall.md` (**übernommen (gemini-16-char2-m9-v1-restfall.md, pruefung-char2-m9-v1-restfall.md)**).

Kurzantworten auf die drei Fragen:

1. **Lokale Schranken und Ausrichtung bei `r_0 = 7` — hergeleitet (Prosa):**
   - Hilfssatz 1 (Eindeutigkeit der ausgerichteten Geraden je 1-dim Faser), Hilfssatz 2 (`2 k_2(ω) + k_1^{al}(ω) + k_1^{na}(ω) ≤ 8` und `k_2(ω) + k_1^{al}(ω) ≤ 3`) sowie `|Ω_P| ≤ 4` gelten **unverändert auf allen zehn Geraden `L_ω`** (sie nutzen `(V1)` nicht).
   - Weil `W_good` in `W` Kodimension `1` hat (`dim W_good = 16`, `dim W = 17`), hat das Scheitern von `(V1)` exakt **Rang `1`**: Es gibt `η ∈ W* \ {0}` (`ker η = W_good`) und `γ ∈ F^Ω \ {0}` mit
     `ℓ_ω(P) m_{ω,P} = γ_ω η_P`, `ℓ_ω(P) l_{ω,P} = γ_ω (η_P ∘ T_P)` und `ℓ_ω(P) n_{ω,P} = γ_ω (η_P ∘ S_{0,P})`
     für alle `ω ∈ Ω` und `P ∈ P_Y`.
   - Das zerlegt `Ω = Ω_0 ⊔ Ω_1` (`γ_ω = 0` vs. `γ_ω ≠ 0`) und `P_Y = (P_Y \ S_η) ⊔ S_η` (`S_η := {P : η_P ≠ 0}`, `|S_η| ≥ 3`) mit **Disjunktheit** `S_η ∩ L_ω = ∅` für alle `ω ∈ Ω_1`.
   - Auf **`Ω_0`** gilt `(V1)` exakt, also gilt dort die volle Vandermonde-Dichotomie (Typ I / Typ II). Auf **`P_Y \ S_η`** gilt `(V1)` für alle zehn Geraden, also gelten dort Astras Frobenius-Schluss (`W_P ∩ W_even = 0`, `T_P` invertierbar) sowie Injektivität von `ρ|_{W_P} : W_P → J|_Ω` mit Träger in `Ω_P`.
   - Auf **`Ω_1`** entfällt die Vandermonde-Dichotomie, aber der (nach Satz 1 erzwungene) Kernvektor `w* = w_D ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even` legt über `E = D^{[1/2]}` die Richtung fast aller 1-dim Fasern fest (`[μ_{1,P} : μ_{2,P}] = [g_2(x², y²) : g_1(x², y²)]` außerhalb `|Z(g_1, g_2)| ≤ 3`) und erzwingt auf jeder `Ω_1`-Geraden sogar die schärfere Schranke **`k_2(ω) + k_1^{al}(ω) ≤ 1`**, während jede Typ-II-Gerade in `Ω_0` durch `p* ∈ S_η` laufen muss.

2. **Doppelzählung und algebraische Ausschlüsse:**
   - **Vollständig ausgeschlossen (über jedem Körper der Charakteristik `2`) — hergeleitet (Prosa):**
     - **Fall R8b (`rk M = 9`):** In drei Zeilen ausgeschlossen (Satz 1); im Restzweig gilt zwingend **`rk M = 10`** (`dim ker M = 7`).
     - **`η ∘ T = 0` und `J|_Ω ⊆ V_9`:** Ausgeschlossen durch Anwendung der Vandermonde-Dichotomie auf `l_ω` (Satz 2); insbesondere gilt `M(W_good) ≠ V_9`.
     - **`d_η := dim span{η, η ∘ T, η ∘ S_0} = 1`:** Ausgeschlossen (Satz 4).
     - **`dim ker T ≥ 2`:** Elementar über die Idealdimensionen `dim((I²)_6) − dim(I_3) ≤ 12` über allen vier Normalformen von `E_2` ausgeschlossen (Satz 5); es gilt zwingend **`dim ker T = 1`** (genau eine 2-dim Faser `p* ∈ S_η` mit `det(T_{p*}) = 0`).
     - **Faserzahlen `N_2 ∈ {0, 5, 6, 7, 8}`**, **`G_1 ≤ 1`** (`G_0 ≥ 9`), **`G_I ≥ 6`**, **`B_0 = 3` für `N_2 ≥ 2`** sowie die **Körper `GF(2)` und `GF(4)`** (Satz 6) und das gesamte `GF(64)`-Beispiel **`trial=6`** aus `gemini-15`/`gemini-16` über `GF(64)_bar` (Abschnitt 6).
   - **Reine Doppelzählung über allgemeinen Körpern (`|F| ≥ 8`) — offen:** Die reine Inzidenz-Doppelzählung mit den geänderten Schranken führt nicht zum Widerspruch. Es verbleiben `199` kombinatorische Profile `(N_2, N_1, G_1, G_I, B_0, g_{in,I}, g_{out})` über alle vier Faserverteilungen `N_2 ∈ {1, 2, 3, 4}` (`N_1 ∈ {15, 13, 11, 9}`, `G_1 ∈ {2, …, 9}`, `G_I ∈ {0, …, 5}`, `B_0 ∈ {0, 1, 2, 3}`).

3. **Eingrenzung der übrigen vier Faserverteilungen `N_2 ∈ {1, 2, 3, 4}`:**
   - **Korollar 5a (reine `Ω`-Seite) — hergeleitet (Prosa):** `χ ∘ M ≠ 0` ist ausschließlich auf der einen 2-dim Faser `W_{p*}` getragen. Nach affiner Translation `p* = (0, 0)` erzwingt das `16` Verschwindungsgleichungen `χ(M(m(A) h_Y)) = 0` und `16` Gleichungen `χ(N(m(A) h_Y)) = 0` für alle `(m, h) ≠ (1, h_{11}), (1, h_{22})` sowie `χ · a_1^Ω, χ · a_2^Ω ∈ (J|_Ω)^⊥` (mit `χ ∉ (J|_Ω)^⊥`).
   - **Korollar 5b (reine `Y`-Seite) — hergeleitet (Prosa):** `T(W_even) = ker M ⊇ J_0 · P_1`, also hat `V_inv := {v ∈ W_even : A_1 v, A_2 v ∈ W_even}` mindestens Dimension **`3`** (mit einem 3-dim Unterraum `U_0 = T⁻¹(J_0) ⊆ V_inv`, dessen Produkt `U_0 · P_1 ⊆ W_even` Dimension `7` hat).
   - **Gesamtstatus des Restzweigs `r_0 = 7` über allgemeinen Körpern (`|F| ≥ 8`) — offen:** Über `GF(4)` ist der Restzweig vollständig ausgeschlossen (Satz 6). Über `GF(8)` und `GF(16)` zeigte keines von `955` geprüften regulären `Y`-Modellen (`rk E_Y = 17` mit `w* ∈ W_{p*} ∩ W_even`) über `N_2 ∈ {1, 2, 3, 4}` ein `dim V_inv ≥ 3` (alle `955` hatten `dim V_inv = 1`), und keines der `89` geprüften `Ω`-Modelle nach Korollar 5a erreichte `dim(J|_Ω) = 7`. Ob `dim V_inv ≥ 3` zusammen mit `(R1)–(R9)` über jedem Körper `F` (`char F = 2`, `|F| ≥ 8`) zum Widerspruch führt, bleibt offen.

---

## 1. Übernommene Ausgangslage und eigenständige Prüfung von `gemini-16` §3.2

### 1.1 Übernommener Rahmen — übernommen (gemini-15, gemini-16, pruefung-char2-m9-v1-v2, pruefung-char2-m9-v1-restfall, schluss.md, antigravity-char2-rang-neun)

Wir übernehmen den bereits gegengelesenen Rahmen für Fall A (`⟨3,2,9⟩`, `r = 44`, `char F = 2`, `r_0 = 7`, `(V1)` scheitert):

1. `W := K′|_Y = ⊕_{P ∈ P_Y} W_P` (`dim W = 17`), `A_1|_{W_P} = p_1 · id`, `A_2|_{W_P} = p_2 · id`, `ev_{2,Y} : H ⊗ P_2 → W` surjektiv mit eindimensionalem Kern `⟨R⟩`, `R = h_0 ⊗ 1 + h_{11} ⊗ X² + h_{22} ⊗ Y²`, `d_P := dim W_P ∈ {1, 2}`, `N_1 + 2 N_2 = 17`, `|P_Y| = 17 − N_2`.
2. `H_{K′} = J = H · P_1` (`dim = 9`, `gemini-16` Schritt 1), `dim J_0 = 2` (`J_0 = (H_Y · P_1) ∩ ker M`), `dim(J|_Ω) = 7`, `dim(J_0 · P_1) = 6 ⊆ ker M`, `π(J)|_Ω = {b_0^Ω, b_1^Ω, b_2^Ω} · H|_Ω ⊆ J|_Ω` mit `b_i = a_i b_0 + c_i` (`i = 1, 2`) und `b_i π(j) ∈ K′` (`i ∈ {0, 1, 2}, j ∈ J`).
3. Auf `Ω` (`|Ω| = 10`): `(c_1(ω), c_2(ω)) ≠ (0, 0)`, `λ_ω ≠ 0`, `Δ(ω) = a_1(ω) c_2(ω) + a_2(ω) c_1(ω)`, `n_ω = (Δ(ω), c_2(ω), c_1(ω))ᵀ`, `h_0(ω) = λ_ω Δ(ω)²`, `h_{11}(ω) = λ_ω c_2(ω)²`, `h_{22}(ω) = λ_ω c_1(ω)²`, `rk Sym³(n) = 10`, `L_ω : ℓ_ω(X, Y) := c_2(ω) X + c_1(ω) Y + Δ(ω) = 0`. Daraus folgen paarweise verschiedene Geraden `L_ω` und `|Ω_P| ≤ 4` für `Ω_P := {ω ∈ Ω : P ∈ L_ω}` (`schluss.md`, `antigravity-char2-rang-neun.md`).
4. `M(f(A) h_Y) = f(a^Ω) h_Ω`, `L = M ∘ T` mit `L(f(A) h_Y) = (D_c f)(a^Ω) h_Ω` (`D_c = c_1 ∂_X + c_2 ∂_Y`), `rk L = 9`, `im(L) = V_9 := λ · span(Sym³(c_1, c_2, Δ) \ {c_1 c_2 Δ})`, `ker L = W_even := H_Y + A_1² H_Y + A_2² H_Y` (`dim = 8`), `rk M ∈ {9, 10}`.
5. `(V2)` gilt bedingungslos (`gemini-15` Schritt 3): `F^{Y_P} = W_P ⊕ b_0|_{Y_P} W_P`, `b_0|_{Y_P}² w = S_{0,P}(w) + b_0|_{Y_P} T_P(w)`, `[T, A_i] = [S_0, A_i] = 0`, `T_P ≠ 0` für alle `P ∈ P_Y`, `T|_{H_Y · P_1}` injektiv.
6. `W_good := {w ∈ W : m_ω(ℓ_ω(A) w) = 0 für alle ω ∈ Ω} = H_Y · P_1 + T(H_Y · P_1)` hat Dimension `16` (mit `S_0(H_Y · P_1) ⊆ W_good`, `T(J_0) ⊆ H_Y · P_1`, `(S_0 + T²)(J_0) ⊆ H_Y · P_1`). Auf `W_good` existiert genau ein `ρ(w) ∈ J|_Ω` mit `M(A_i w) + a_i^Ω M(w) = c_i^Ω ρ(w)` (`i = 1, 2`), und `ker ρ = H_Y · P_1`.

### 1.2 Eigenständige Herleitung der ungeprüften Punkte aus `gemini-16` §3.2 — hergeleitet (Prosa)

In `pruefung-char2-m9-v1-restfall.md` waren drei Aussagen aus `gemini-16` §3.2 als nicht nachgerechnet vermerkt. Da wir sie im Folgenden tragen lassen, leiten wir alle drei eigenständig her:

**Hilfssatz 0a (Keine Einzel-Faser in `H_Y · P_1` und Injektivität von `M|_{W_P}`) — hergeleitet (Prosa).**
*Für jede Faser `P = (p_1, p_2) ∈ P_Y` gilt `W_P ∩ (H_Y · P_1) = 0`, und `M|_{W_P}` ist injektiv.*

*Herleitung.* Sei `u ∈ W_P ∩ (H_Y · P_1)`, geschrieben als Bild eines `ũ = f_0 h_0 + f_1 h_{11} + f_2 h_{22} ∈ H ⊗ P_1`. Weil `u` nur auf `P` getragen ist, gilt `(A_1 + p_1 I) u = 0` in `W`, also `(X + p_1) ũ ∈ ker(ev_{2,Y}) = F · R`. Der `h_0`-Koeffizient von `(X + p_1) ũ` ist `(X + p_1) f_0` (entweder `0` oder vom Grad `≥ 1`), während der `h_0`-Koeffizient von `R` gleich `1` (Grad `0`) ist. Daher muss `(X + p_1) ũ = 0` in `H ⊗ P_2` gelten, also `ũ = 0` und `u = 0`.
Sei nun `w_P ∈ W_P ∩ ker M` mit Lift `x ∈ K′` (`x_Y = w_P`, `x_Ω = 0`). Für `i = 1, 2` stimmt `a_i x` sowohl auf `Y` (`A_i w_P = p_i w_P`) als auch auf `Ω` (`a_i^Ω · 0 = 0`) mit `p_i x ∈ K′` überein, also `x ∈ H_{K′} = J`, d. h. `w_P ∈ W_P ∩ (H_Y · P_1) = 0`.

**Hilfssatz 0b (Formel für `N = M ∘ S_0` und Büschelidentität) — hergeleitet (Prosa).**
*Für alle `f ∈ P_2` (Grad-2-Homogenisierung `F(Z, X, Y)`) und `h ∈ H` gelten `N(f(A) h_Y) := M(S_0(f(A) h_Y)) = F(b_0^Ω, b_1^Ω, b_2^Ω) h_Ω` und in `char F = 2` für jedes `μ ∈ F_bar`: `(M + μ L + μ² N)(f(A) h_Y) = F(a^Ω + μ b^Ω) h_Ω`.*

*Herleitung.* Aus `b_0|_Y² h_Y = (b_0 π(h))_Y + b_0|_Y v(h)_Y` gilt `S_0(h_Y) = (b_0 π(h))_Y`. Auf `Y` gilt `c_1 = c_2 = 0`, also `b_i|_Y = A_i b_0|_Y` und `π(a_i h)_Y = A_i π(h)_Y`; auf `Ω` gilt `π(h)_Ω = b_0^Ω h_Ω` und `π(a_i h)_Ω = (a_i^Ω b_0^Ω + c_i^Ω) h_Ω = b_i^Ω h_Ω`. Aus der vierten Brent-Gleichung liegen die sechs Elemente `b_0 π(h), b_1 π(h), b_2 π(h), b_1 π(a_1 h), b_1 π(a_2 h), b_2 π(a_2 h)` in `K′`; ihre `Y`-Anteile sind wegen `[S_0, A_i] = 0` genau `S_0(m(A) h_Y)` für `m ∈ {1, X, Y, X², XY, Y²}`, und ihre `Ω`-Anteile sind `F(b_0^Ω, b_1^Ω, b_2^Ω) h_Ω`. Die Büschelidentität folgt monomial in `char F = 2` aus `(a_i + μ b_i)² = a_i² + μ² b_i²`, `(1 + μ b_0)(a_i + μ b_i) = a_i + μ c_i + μ² b_0 b_i` und `(a_1 + μ b_1)(a_2 + μ b_2) = a_1 a_2 + μ Δ + μ² b_1 b_2`.

**Hilfssatz 0c (Darstellung von `W_even` und Bézout-Faserschranke `N_2 ∈ {1, 2, 3, 4}`) — hergeleitet (Prosa).**
*Ist `rk M = 10` (`dim ker M = 7`), so existiert eine 2-dim Faser `p* ∈ P_2` mit `0 ≠ w* ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even`. Schreibt man `w* = g_1(A_1², A_2²) h_{11,Y} + g_2(A_1², A_2²) h_{22,Y}` mit*
```text
g_1(U, V) = c_0 + c_1 U + c_2 V + U(α_1 U + α_2 V),
g_2(U, V) = d_0 + d_1 U + d_2 V + V(α_1 U + α_2 V),
```
*so sind `g_1, g_2` in `F_bar[U, V]` teilerfremd und beide ungleich null. Die affine gemeinsame Nullstellenmenge `Z(g_1, g_2) := {P = (x, y) ∈ F_bar² : g_1(x², y²) = g_2(x², y²) = 0}` hat Größe `|Z(g_1, g_2)| ≤ 3` und enthält alle übrigen 2-dim Fasern `P ∈ P_2 \ {p*}`. Insbesondere gelten `N_2 ∈ {1, 2, 3, 4}` und `N_1 = 17 − 2 N_2 ∈ {9, 11, 13, 15}`.*

*Herleitung.* Wegen `L(W_even) = 0` bildet `T` den 8-dim Raum `W_even` in den 7-dim Raum `ker M` ab, also `ker T ≠ 0`. Wegen `(V2)` und `T_P ≠ 0` ist `T_P` auf jeder 1-dim Faser invertierbar, sodass `p* ∈ P_2` mit `0 ≠ w* ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even` existiert. Mit `h_{0,Y} = A_1² h_{11,Y} + A_2² h_{22,Y}` parametrisieren die acht Koeffizienten `(c_0, c_1, c_2, d_0, d_1, d_2, α_1, α_2)` exakt `W_even` (`dim = 8`). Auf jeder 2-dim Faser `P = (x, y) ≠ p*` bilden `{h_{11,P}, h_{22,P}}` eine Basis von `W_P`, also erzwingt `w*|_{W_P} = 0` genau `g_1(x², y²) = g_2(x², y²) = 0`.
Wäre `g_1 = 0` (oder `g_2 = 0`), so wäre `α_1 = α_2 = 0`, also `g_2(X², Y²) = ℓ(X, Y)²` für `0 ≠ ℓ ∈ P_1(F_bar)` und `w* = ℓ(A)² h_{22,Y}`. Hätten `g_1, g_2 ≠ 0` einen nichtkonstanten gemeinsamen Faktor `F(U, V) ∈ F_bar[U, V]`:
- Bei `deg F = 2` wäre `g_2 = λ g_1`, woraus `V(α_1 U + α_2 V) = λ U(α_1 U + α_2 V)` und `α_1 = α_2 = 0` folgten — Widerspruch zu `deg = 2`.
- Bei `deg F = 1` und `α_1 = α_2 = 0` gilt `g_1 = λ_1 F, g_2 = λ_2 F`, also `w* = ℓ(A)² (λ_1 h_{11} + λ_2 h_{22})_Y` mit `F(X², Y²) = ℓ(X, Y)²`.
- Bei `deg F = 1` und `(α_1, α_2) ≠ (0, 0)` muss der lineare Teil von `F` sowohl `U(α_1 U + α_2 V)` als auch `V(α_1 U + α_2 V)` teilen, also `F(U, V) = α_1 U + α_2 V + γ`, und die Restfaktoren sind `U + β_1` bzw. `V + β_2`. Damit folgt
  `w* = F(A_1², A_2²) ((A_1² + β_1) h_{11,Y} + (A_2² + β_2) h_{22,Y}) = ℓ(A)² (h_0 + β_1 h_{11} + β_2 h_{22})_Y`.

In jedem dieser Fälle gilt `w* = ℓ(A)² h*_Y` mit `0 ≠ ℓ ∈ P_1(F_bar)` und `0 ≠ h* ∈ H ⊗ F_bar`. Weil `w*` nur auf `p*` getragen ist, verschwindet `ℓ(P) h*_P` für alle `P ≠ p*`, während `w* = ℓ(p*) · ℓ(A) h*_Y ≠ 0` zeigt, dass `0 ≠ ℓ(A) h*_Y ∈ W_{p*} ∩ (H_Y · P_1)` — Widerspruch zu Hilfssatz 0a (nach Erweiterung auf `F_bar`).
Folglich sind `g_1, g_2` teilerfremd. Bei `(α_1, α_2) = (0, 0)` haben beide Grad `≤ 1`, also höchstens `1` gemeinsame affine Nullstelle. Bei `(α_1, α_2) ≠ (0, 0)` schneiden sich die beiden projektiven Quadriken im Unendlichen mindestens im Punkt `[U : V : W] = [α_2 : α_1 : 0]`, sodass nach dem Satz von Bézout höchstens `2 · 2 − 1 = 3` affine gemeinsame Nullstellen `(u, v) ∈ F_bar²` verbleiben. Da `(x, y) ↦ (x², y²)` in `char F = 2` injektiv ist, gilt `|Z(g_1, g_2)| ≤ 3`, also `N_2 − 1 ≤ 3` und `N_2 ∈ {1, 2, 3, 4}`.

---

## 2. Ausschluss von Fall R8b (`rk M = 9`) — hergeleitet (Prosa)

**Satz 1 (Ausschluss von R8b: zwingend `rk M = 10`) — hergeleitet (Prosa).**
*Im Restzweig `(R1)–(R9)` gilt über jedem Körper `F` der Charakteristik `2` zwingend `im(M) = F^Ω`, also `rk M = 10` und `dim V_Y = dim ker M = 7`. Fall R8b (`rk M = 9`) ist ausgeschlossen.*

*Herleitung.* Die drei Elemente `h_0, a_1 h_{11}, a_2 h_{22}` liegen in `J = H · P_1`. Nach `(R4)` (`π(J)|_Ω ⊆ J|_Ω`) existieren daher `j_0, j_1, j_2 ∈ J` mit
```text
j_0|_Ω = π(h_0)|_Ω = b_0^Ω h_0|_Ω,
j_1|_Ω = π(a_1 h_{11})|_Ω = b_1^Ω h_{11}|_Ω,
j_2|_Ω = π(a_2 h_{22})|_Ω = b_2^Ω h_{22}|_Ω.
```
Dann liegt `x := j_0 + a_1 j_1 + a_2 j_2` in `J · P_1 = K′`, also `x|_Ω = M(x_Y) ∈ im(M)`. Mit `b_i = a_i b_0 + c_i`, `h_0 + a_1² h_{11} + a_2² h_{22} = 0`, `h_{11}|_Ω = λ c_2²`, `h_{22}|_Ω = λ c_1²` und `Δ = a_1 c_2 + a_2 c_1` ergibt sich in `char F = 2`:
```text
x|_Ω = b_0^Ω (h_0 + a_1² h_{11} + a_2² h_{22})|_Ω + (a_1^Ω c_1^Ω h_{11}|_Ω + a_2^Ω c_2^Ω h_{22}|_Ω)
     = 0 + λ c_1 c_2 (a_1 c_2 + a_2 c_1)
     = λ c_1 c_2 Δ.
```
Also liegt `λ c_1 c_2 Δ` in `im(M)`. Zusammen mit `V_9 = im(L) ⊆ im(M)` und `rk Sym³(c_1, c_2, Δ) = 10` folgt `im(M) = V_9 + F · (λ c_1 c_2 Δ) = F^Ω`, also `rk M = 10`.

*(Dual formuliert: Bei `rk M = 9` wären `χ, χ a_1, χ a_2 ∈ (J|_Ω)^⊥` für den Annihilator `χ ∈ V_9^⊥ \ {0}`; Paarung mit `b_0 h_0, b_1 h_{11}, b_2 h_{22} ∈ J|_Ω` und Addition eliminiert `b_0` identisch und liefert `χ(λ c_1 c_2 Δ) = 0`, Widerspruch.)*

---

## 3. Rang-1-Defekt von `(V1)`, lokale Schranken und globale Ausrichtungsstarrheit — hergeleitet (Prosa)

### 3.1 Rang-1-Zerlegung des `(V1)`-Defekts — hergeleitet (Prosa)

Für jedes `ω ∈ Ω` definiere `φ_ω ∈ W*` durch `φ_ω(w) := m_ω(ℓ_ω(A) w)`. Nach `(R6)` gilt
`W_good = ⋂_{ω ∈ Ω} ker(φ_ω) = H_Y · P_1 + T(H_Y · P_1)`
mit `dim W_good = 16` in `dim W = 17`. Daher hat `span{φ_ω : ω ∈ Ω} ⊆ W*` Dimension `17 − 16 = 1`: Es existieren ein (bis auf `F*` eindeutiges) Funktional `η ∈ W* \ {0}` mit `ker η = W_good` sowie Skalare `γ_ω ∈ F` (`ω ∈ Ω`), nicht alle null, mit
```text
m_ω(ℓ_ω(A) w) = γ_ω · η(w)         für alle w ∈ W, ω ∈ Ω.
```
Wegen `(V2)` (`[T, A_i] = [S_0, A_i] = 0`) folgen unmittelbar
```text
l_ω(ℓ_ω(A) w) = γ_ω · η(T(w)),     n_ω(ℓ_ω(A) w) = γ_ω · η(S_0(w))     für alle w ∈ W, ω ∈ Ω.
```
Einschränkung auf jede Faser `W_P` (`ℓ_ω(A)|_{W_P} = ℓ_ω(P) · id`) ergibt faserweise für alle `ω ∈ Ω` und `P ∈ P_Y`:
```text
(1)   ℓ_ω(P) · m_{ω,P} = γ_ω · η_P,
(2)   ℓ_ω(P) · l_{ω,P} = γ_ω · (η_P ∘ T_P),
(3)   ℓ_ω(P) · n_{ω,P} = γ_ω · (η_P ∘ S_{0,P}),
```
mit `η_P := η|_{W_P} ∈ W_P*`. Setze
```text
Ω_0 := {ω ∈ Ω : γ_ω = 0}  (G_0 := |Ω_0|),     Ω_1 := {ω ∈ Ω : γ_ω ≠ 0}  (G_1 := |Ω_1| ≥ 1),
S_η := {P ∈ P_Y : η_P ≠ 0}  (S_η ≠ ∅).
```

**Folgerungen aus `(1)–(3)` — hergeleitet (Prosa):**

1. **Disjunktheit (`S_η ∩ L_ω = ∅` für alle `ω ∈ Ω_1`):** Ist `ω ∈ Ω_1` und `P ∈ L_ω`, so gibt `(1)` sofort `0 = 0 · m_{ω,P} = γ_ω η_P`, also `η_P = 0` (`P ∉ S_η`).
2. **Mindestgröße von `S_η` (`|S_η| ≥ 3`):** Wegen `H_Y · P_1 ⊆ ker η` gilt `Σ_{P ∈ S_η} f(P) η_P(h_P) = 0` für alle `f ∈ P_1, h ∈ H`. Wäre `|S_η| ≤ 2` (oder `|S_η| = 3` nicht kollinear), so trennt `P_1` die Punkte von `S_η`, was `η_P(h_{11,P}) = η_P(h_{22,P}) = 0` und `η_P = 0` erzwingt — Widerspruch. Also gilt `|S_η| ≥ 3` (bei `|S_η| = 3` kollinear).
3. **Exaktes `(V1)` und Vandermonde-Dichotomie auf `Ω_0`:** Für jedes `ω ∈ Ω_0` erzwingen `(1)–(3)` sofort `m_{ω,P} = l_{ω,P} = n_{ω,P} = 0` für alle `P ∉ L_ω`. Damit gilt für **jedes `ω ∈ Ω_0`** wörtlich Hilfssatz 3 aus `antigravity-char2-rang-neun.md`:
   - **Typ I:** `k_2(ω) + k_1^{al}(ω) = 3`,
   - **Typ II:** `k_2(ω) + k_1^{na}(ω) ≥ 6` und `k_2(ω) + k_1^{al}(ω) ≤ 2`.
4. **Unveränderte Grundschranken auf allen zehn Geraden:** Hilfssatz 1 (jede 1-dim Faser ist auf höchstens eine der zehn Geraden ausgerichtet) und Hilfssatz 2 (`2 k_2(ω) + k_1^{al}(ω) + k_1^{na}(ω) ≤ 8` und `k_2(ω) + k_1^{al}(ω) ≤ 3`) aus `antigravity-char2-rang-neun.md` benutzen `(V1)` nirgends und gelten auf allen zehn Geraden `L_ω` (`ω ∈ Ω_0 ∪ Ω_1`); Hilfssatz 2(1) (`Σ_{P ∈ L ∩ P_Y} d_P ≤ 8`) gilt sogar für **jede** affine Gerade `L ⊆ F_bar²`.
5. **Exaktes `(V1)` auf `P_Y \ S_η`, Invertierbarkeit von `T_P` und `J|_Ω`-Trägerschranke:**
   - Für jede Faser `P ∉ S_η` (`η_P = 0`) gibt `(1)–(3)` sofort `m_{ω,P} = l_{ω,P} = n_{ω,P} = 0` für alle `ω ∉ Ω_P`. Nach Astras Frobenius-Argument (`schluss.md`) gilt daher **`W_P ∩ W_even = 0` und `T_P` ist invertierbar** für jedes `P ∉ S_η`.
   - Jede 2-dim Faser `P ∈ S_η` liegt auf mindestens einer Geraden aus `Ω_0` (`|Ω_P ∩ Ω_0| ≥ 1`), denn auf `Ω_1` sind alle `m_{ω,P} = (γ_ω / ℓ_ω(P)) η_P` Vielfache desselben Funktionals `η_P` (Rang `≤ 1 < 2 = rk M|_{W_P}`).
   - Für jedes `P ∉ S_η` liegt `W_P ⊆ ker η = W_good`, und wegen `ker ρ = H_Y · P_1` sowie Hilfssatz 0a (`W_P ∩ (H_Y · P_1) = 0`) ist **`ρ|_{W_P} : W_P → J|_Ω` injektiv**. Aus `M(A_i w_P) + a_i^Ω M(w_P) = c_i^Ω ρ(w_P)` folgt für `w_P ∈ W_P`:
     `ρ(w_P)_ω = τ_P(ω) m_{ω,P}(w_P)` für `ω ∈ Ω_P`, und `ρ(w_P)_ω = 0` für `ω ∉ Ω_P`.
     Also trägt `Ω_P` einen `d_P`-dim Unterraum von `J|_Ω`.
   - **Trägerschranke für `J|_Ω`:** Für jede Teilmenge `S ⊆ Ω` sei `J_S := {j ∈ J : supp(j|_Ω) ⊆ S}` und `d_S := dim(J_S / J_0) = dim(J|_Ω ∩ F^S)`. Auf `J_S³` (`dim = 3(2 + d_S) = 6 + 3 d_S`) ist `Θ : J_S³ ∩ J³_0 → F^S` injektiv, also `dim(J_S³ ∩ J³_0) ≤ |S|`, somit `dim(J_S · P_1) ≥ 6 + 3 d_S − |S|`. Wegen `M(J_S · P_1) ⊆ F^S` (`dim ≤ |S|`) folgt
     `6 + 3 d_S − 2|S| ≤ dim((J_S · P_1) ∩ ker M) ≤ dim ker M = 7 ⇒ 3 d_S ≤ 2|S| + 1`.
     Für `|S| = 2` folgt `d_S ≤ 1`. Damit gilt:
     - **Jede 2-dim Faser `P ∉ S_η` liegt auf mindestens drei Geraden (`|Ω_P| ∈ {3, 4}`).**
     - **Höchstens ein Einheitsvektor `e_ω` (`ω ∈ Ω`) liegt in `J|_Ω`.**

### 3.2 Ausschluss von `η ∘ T = 0`, `J|_Ω ⊆ V_9` und `d_η = 1` — hergeleitet (Prosa)

**Satz 2 (Ausschluss von `η ∘ T = 0` und `J|_Ω ⊆ V_9`) — hergeleitet (Prosa).**
*In `(R1)–(R9)` gelten `η ∘ T ≠ 0`, `J|_Ω ⊈ V_9` und `M(W_good) ≠ V_9`.*

*Herleitung.* Wäre `η ∘ T = 0`, so lieferte `(2)` für **alle zehn** `ω ∈ Ω` und alle `P ∉ L_ω` sofort `l_{ω,P} = 0`. Da `l_ω(f(A) h_{ω,Y}^{(i)}) = (D_{c,ω} f)(a(ω)) h_ω^{(i)}(ω) = 0` für alle `f ∈ P_2` und `i ∈ {1, 2}` gilt, erhält man mit `δ̃_{ω,P} := l_{ω,P}(h_ω^{(1)}|_{W_P})` exakt dieselbe `5 × |S̃_ω^{bad}|`-Vandermonde-Bedingung wie in `antigravity-char2-rang-neun.md` §1.3. Zudem nutzt die Herleitung von `(D)` (`|S_ω^{act}(l_ω)| ≥ 3` im Fall `S̃_ω^{bad} = ∅`) für `k_ω = 0, 1, 2` ausschließlich `l_ω` auf `f = t`, `f = t + τ_1` bzw. `f = (t + τ_1)(t + τ_2)` (`l_ω(f(A) h*_Y) = c* h*_ω ≠ 0` bzw. `(τ_1 + τ_2) c* h*_ω ≠ 0`). Damit gilt die volle Vandermonde-Dichotomie für `l_ω` auf allen zehn Geraden `L_ω`, was den exakten Doppelzählungs-Widerspruch aus `antigravity-char2-rang-neun.md` §1.4 erzeugt. Folglich ist `η ∘ T ≠ 0`.
Wäre `J|_Ω ⊆ V_9`, so läge `M(W_good) = M(H_Y · P_1 + T(H_Y · P_1)) = J|_Ω + L(H_Y · P_1)` in `V_9 = ker χ`. Da `χ ∘ M ≠ 0` (Satz 1) dann auf `W_good = ker η` verschwände, folgte `χ ∘ M = c · η` (`c ∈ F*`), und damit `c · (η ∘ T) = χ ∘ M ∘ T = χ ∘ L = 0`, im Widerspruch zu `η ∘ T ≠ 0`. Also gelten `J|_Ω ⊈ V_9` und `M(W_good) ≠ V_9`.

**Satz 4 (`d_η := dim span{η, η ∘ T, η ∘ S_0} ∈ {2, 3}`) — hergeleitet (Prosa).**
*Die drei Funktionale `η, η ∘ T, η ∘ S_0 ∈ W*` spannen einen Unterraum der Dimension `2` oder `3` auf.*

*Herleitung.* Wäre `d_η = 1`, so gälten `η ∘ T = λ_0 η` (mit `λ_0 ≠ 0` nach Satz 2) und `η ∘ S_0 = μ_0 η`. Für `p* ∈ S_η` und `0 ≠ w* ∈ ker(T_{p*})` (Hilfssatz 0c und Punkt 5 aus 3.1) folgten `λ_0 η_{p*}(w*) = η(T(w*)) = 0 ⇒ η_{p*}(w*) = 0` und `η_{p*}(S_{0,p*}(w*)) = μ_0 η_{p*}(w*) = 0`. Wäre `S_{0,p*}(w*) = σ w*` (`σ ∈ F`), so folgte aus `b_{0,p*}² w* = S_{0,p*}(w*) = σ w*` durch Wurzelziehen in `char F = 2` sofort `b_{0,p*} w* = √σ w* ∈ W_{p*}` (mit `√σ ∈ F`, da `w* ≠ 0`), im Widerspruch zu `W_{p*} ∩ b_{0,p*} W_{p*} = 0`. Also bilden `{w*, S_{0,p*}(w*)}` eine Basis von `W_{p*}`, was `η_{p*} = 0` erzwingt — Widerspruch zu `p* ∈ S_η`.

### 3.3 Globale Ausrichtungsstarrheit durch `w* ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even` — hergeleitet (Prosa)

Sei `p* ∈ P_2 ∩ S_η` und `0 ≠ w* = w_D ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even` gemäß Hilfssatz 0c, mit `E := D^{[1/2]} ∈ M_3(F_bar)` (nicht skalar) und `g_1(U, V), g_2(U, V)` teilerfremd (`|Z(g_1, g_2)| ≤ 3`). Setze `Ω_E := {ω ∈ Ω : n_ωᵀ ist Linkseigenvektor von E}`.

**Satz 3 (Ausrichtungsstarrheit und Geradenklassifikation) — hergeleitet (Prosa).**
1. *Jede 1-dim Faser `P = (x, y) ∈ P_1 \ Z(g_1, g_2)` hat ihre eindeutige Richtung `[μ_{1,P} : μ_{2,P}] = [g_2(x², y²) : g_1(x², y²)]`.*
2. *Auf jeder Geraden `L_ω` (`ω ∈ Ω`) gilt für jedes `P = (x, y) ∈ L_ω` (`P̃ = (1, x, y)ᵀ`):*
   ```text
   F_ω(τ_P²) := c_2(ω)² g_1(x², y²) + c_1(ω)² g_2(x², y²) = (n_ωᵀ E P̃)²,
   ```
   *und `F_ω` ist als Polynom in `s = τ²` höchstens linear.*
3. *Genau dann gilt `F_ω ≡ 0` auf `L_ω`, wenn `ω ∈ Ω_E`. In diesem Fall ist jede 1-dim Faser auf `L_ω \ Z(g_1, g_2)` auf `L_ω` ausgerichtet, und es gilt `k_2(ω) + k_1^{na}(ω) ≤ 3 + 1_{p* ∈ L_ω} ≤ 4 < 6` (`L_ω` ist nie Typ II).*
4. *Ist `ω ∉ Ω_E`, so hat `F_ω(τ²) = 0` höchstens eine Lösung auf `L_ω`, also `|A(ω) \ {p*}| ≤ 1` (`L_ω` ist nie Typ I). Insbesondere gilt für jedes `ω ∈ Ω_1`: `p* ∉ L_ω`, `ω ∉ Ω_E` und **`k_2(ω) + k_1^{al}(ω) ≤ 1`**.*
5. *Für die zehn Geraden gelten:*
   - *Jede Gerade in `Ω_0^{out} := {ω ∈ Ω_0 : p* ∉ L_ω}` liegt in `Ω_E` und ist Typ I (`k_2(ω) + k_1^{al}(ω) = 3`).*
   - *Jede Typ-II-Gerade in `Ω_0` liegt in `Ω_0^{in} := {ω ∈ Ω_0 : p* ∈ L_ω}` (außerhalb `Ω_E`); damit sind die 1-dim Fasern der `B_0` Typ-II-Geraden paarweise disjunkt, und es gilt `5 B_0 + N_2 + b_1^{al} ≤ 16` (insbesondere `B_0 = 3 ⇒ N_2 = 1`).*
   - *`|Ω_E| ≤ 5`, also `G_I ≤ 5`, `B_0 ≤ 3`, `1 ≤ |Ω_0^{in}| ≤ 4`, `G_0 = G_I + B_0 ≤ 8` und **`G_1 = |Ω_1| ≥ 2`**.*

*Herleitung.*
- *Zu 1:* Auf `P ∈ P_1` gibt `w*|_{W_P} = 0` genau `g_1(x², y²) μ_{1,P} + g_2(x², y²) μ_{2,P} = 0`. Außerhalb `Z(g_1, g_2)` ist `(g_1, g_2) ≠ (0, 0)`, was `[μ_{1,P} : μ_{2,P}] = [g_2 : g_1]` erzwingt.
- *Zu 2:* Mit `w* = (h_0, h_{11}, h_{22}) D (1, X², Y²)ᵀ` und `h_{0,P} = x² h_{11,P} + y² h_{22,P}` gelten `g_1(x², y²) = x² (D P̃^{[2]})_0 + (D P̃^{[2]})_1` und `g_2(x², y²) = y² (D P̃^{[2]})_0 + (D P̃^{[2]})_2`. Für `P ∈ L_ω` gilt `c_2² x² + c_1² y² = Δ²`, also
  `c_2² g_1 + c_1² g_2 = Δ² (D P̃^{[2]})_0 + c_2² (D P̃^{[2]})_1 + c_1² (D P̃^{[2]})_2 = (n_ω^{[2]})ᵀ D P̃^{[2]} = (n_ωᵀ E P̃)²`.
  Weil `P̃ = ã(ω) + τ (0, c_1, c_2)ᵀ` affin-linear in `τ` ist, ist `(n_ωᵀ E P̃)²` in `char F = 2` höchstens linear in `τ²`.
- *Zu 3:* `F_ω ≡ 0` auf `L_ω` bedeutet `n_ωᵀ E P̃ = 0` für alle `P̃ ∈ ker n_ωᵀ`, also genau `ω ∈ Ω_E`. Dann erfüllt jede 1-dim Faser `P ∈ L_ω \ Z(g_1, g_2)` die Ausrichtungsbedingung `c_1² μ_{1,P} + c_2² μ_{2,P} = c_1² g_2 + c_2² g_1 = 0`. Alle 2-dim Fasern `≠ p*` und alle nicht ausgerichteten 1-dim Fasern auf `L_ω` liegen daher in `Z(g_1, g_2)`, was `(k_2(ω) − 1_{p* ∈ L_ω}) + k_1^{na}(ω) ≤ |Z(g_1, g_2)| ≤ 3` gibt.
- *Zu 4:* Ist `ω ∉ Ω_E`, so hat `F_ω(τ²) = 0` in `char F = 2` höchstens eine Lösung `τ ∈ F`. Jede 2-dim Faser `P ≠ p*` auf `L_ω` erfüllt `g_1 = g_2 = 0 ⇒ F_ω(τ_P²) = 0`, und jede ausgerichtete 1-dim Faser `P ∈ L_ω` erfüllt entweder `P ∈ Z(g_1, g_2)` (also `F_ω(τ_P²) = 0`) oder `c_1² g_2 + c_2² g_1 = 0` (also ebenfalls `F_ω(τ_P²) = 0`). Daher `|A(ω) \ {p*}| ≤ 1`.
  Für `ω ∈ Ω_1` gilt `p* ∉ L_ω` (da `p* ∈ S_η`) sowie `m_ω(w*) = (γ_ω / ℓ_ω(p*)) η_{p*}(w*)` und `n_ω(w*) = (γ_ω / ℓ_ω(p*)) η_{p*}(S_{0,p*}(w*))`. Wegen `{w*, S_{0,p*}(w*)} = Basis(W_{p*})` und `η_{p*} ≠ 0` verschwindet mindestens einer dieser beiden Werte nicht; da `m_ω(w*) = λ_ω (n_ωᵀ E ã(ω))²` und `n_ω(w*) = λ_ω (n_ωᵀ E b̃(ω))²`, ist `n_ωᵀ` kein Linkseigenvektor von `E` (`ω ∉ Ω_E`), also `k_2(ω) + k_1^{al}(ω) = |A(ω)| ≤ 1`.
- *Zu 5:* Für `ω ∈ Ω_0^{out}` verschwinden `m_ω(w*), l_ω(w*), n_ω(w*)`, also `ω ∈ Ω_E` (wie in `schluss.md`), und nach 3. ist `L_ω` Typ I. Alle Typ-II-Geraden in `Ω_0` müssen daher durch `p*` laufen (`k_2(ω) ≥ 1`); weil sich je zwei Geraden durch `p*` nur in `p*` schneiden, sind sowohl ihre übrigen 2-dim Fasern (`b_2 ≤ B_0 + (N_2 − 1)`) als auch ihre 1-dim Fasern paarweise disjunkt:
  `17 − 2 N_2 = N_1 ≥ Σ_{Typ II} k_1(ω) ≥ 6 B_0 − b_2 + b_1^{al} ≥ 5 B_0 − (N_2 − 1) + b_1^{al} ⇒ 5 B_0 + N_2 + b_1^{al} ≤ 16`.
  Schließlich liegen alle projektiven Linkseigenpunkte einer nichtskalaren `3 × 3`-Matrix `E` entweder auf höchstens `3` Punkten oder auf einer Geraden (die wegen `rk Sym³(n) = 10` höchstens `4` Normalen trägt) plus höchstens `1` Punkt außerhalb, also `|Ω_E| ≤ 5`, `G_I ≤ 5`, `G_0 = G_I + B_0 ≤ 5 + 3 = 8` und `G_1 = 10 − G_0 ≥ 2`.

---

## 4. Exakte Schranke `dim ker T = 1` und ihre Korollare — hergeleitet (Prosa)

**Satz 5 (Vollständiger Ausschluss von `dim ker T ≥ 2`) — hergeleitet (Prosa).**
*Im Restzweig `(R1)–(R9)` gilt über jedem Körper `F` der Charakteristik `2` zwingend `dim ker T = 1`.*

*Herleitung.* Angenommen, `dim ker T ≥ 2`. Da `T_P ≠ 0` auf jeder Faser gilt, gibt es zwei verschiedene 2-dim Fasern `p_1*, p_2* ∈ P_2` mit `0 ≠ w_1* = w_{D_1} ∈ W_{p_1*} ∩ W_even` und `0 ≠ w_2* = w_{D_2} ∈ W_{p_2*} ∩ W_even`. Setze `E_1 := D_1^{[1/2]}, E_2 := D_2^{[1/2]} ∈ M_3(F_bar)`. Nach Hilfssatz 0c hat keine der beiden Matrizen eine affine Eigengerade (`|Z(g^{(i)})| ≤ 3`).

Mit homogenen Koordinaten `P = (Z, X, Y)ᵀ` setze `Q := P × (E_2 P) = (Q_0, Q_1, Q_2)ᵀ`, `Q̃ := P × (E_1 P) = (Q̃_0, Q̃_1, Q̃_2)ᵀ` und `C := det(P, E_1 P, E_2 P) = (E_1 P) · Q ∈ F_bar[Z, X, Y]_3`.

1. **`C ≢ 0` und Auswertungsformel:** Auf jeder affinen Faser `P = (1, x, y)` gilt `g_1^{(i)}(x², y²) = (X (E_i P)_0 + (E_i P)_1)² = (Q_2^{(i)})²`, `g_2^{(i)}(x², y²) = (Y (E_i P)_0 + (E_i P)_2)² = (Q_1^{(i)})²` und `x² g_2^{(i)} + y² g_1^{(i)} = (X (E_i P)_2 + Y (E_i P)_1)² = (Q_0^{(i)})²` (bis auf Vorzeichen, die in `char F = 2` entfallen). Also gilt `g_1^{(1)} g_2^{(2)} + g_2^{(1)} g_1^{(2)} = C(1, x, y)²`. Wäre `C ≡ 0`, so wären die teilerfremden Paare `(g_1^{(1)}, g_2^{(1)})` und `(g_1^{(2)}, g_2^{(2)})` skalare Vielfache voneinander, im Widerspruch zu `w_1* ∈ W_{p_1*}`, `w_2* ∈ W_{p_2*}` (`p_1* ≠ p_2*`). Also `C ≢ 0`, und jede 1-dim Faser `P ∈ P_1` erfüllt `C(P) = 0` sowie `μ_P ∥ Q(P)^{[2]}` (für `P ∉ Z(E_2)`) und `μ_P ∥ Q̃(P)^{[2]}` (für `P ∉ Z(E_1)`).

2. **Elementare Kodimensionsschranke `dim((I²)_6) − dim(I_3) ≤ 12`:** Sei `I := ⟨Q_0, Q_1, Q_2⟩ ⊆ F_bar[Z, X, Y]`. Da `C = (E_1 P) · Q ∈ I_3` und `C ≢ 0`, gilt `C · I_3 ⊆ (I²)_6` mit `dim(C · I_3) = dim(I_3)`. Die Abbildung
   `Φ : (H ⊗ P_2) / ⟨R⟩ → (I²)_6`, `f_0 h_0 + f_1 h_{11} + f_2 h_{22} ↦ f_0 Q_0² + f_1 Q_1² + f_2 Q_2²`
   ist wohldefiniert, weil `Φ(R) = Z² Q_0² + X² Q_1² + Y² Q_2² = (P · Q)² = 0`. Ihr Bild in `(I²)_6 / (C · I_3)` hat Dimension höchstens `dim((I²)_6) − dim(I_3)`.

   Unter `GL_3(F_bar)`-Konjugation `E_2 ↦ A E_2 A⁻¹` transformiert `Q = P × (E_2 P)` gemäß `(det A) A^{-T} Q`, sodass `dim(I_3)` und `dim((I²)_6)` nur von der `GL_3(F_bar)`-Konjugationsklasse von `E_2 mod F_bar · I` abhängen. Da `E_2` keine affine Eigengerade besitzt (und ein nilpotenter Rang-1-Anteil mit Eigengerade `Z = 0` konstante `(g_1, g_2)` und damit `0 ≠ w_2* ∈ W_{p_2*} ∩ H_Y` ergäbe, Widerspruch zu Hilfssatz 0a), verbleiben genau **vier** Normalformen:
   - **`diag(0, 1, λ)` (`λ ≠ 0, 1`):** `I = ⟨XY, YZ, XZ⟩`; `I_3` lässt genau `Z³, X³, Y³` aus (`dim = 10 − 3 = 7`), `(I²)_6` lässt genau die `9` Monome mit einem Exponenten `≥ 5` aus (`dim = 28 − 9 = 19`), Differenz `19 − 7 = 12`.
   - **`jordan_2+1` (`E_2 P = (X, 0, Y)ᵀ`):** `I = ⟨XY, YZ, X²⟩`; `I_3` lässt genau `Z³, X Z², Y³` aus (`dim = 7`), `(I²)_6 = ⟨X⁴, X³ Y, X² Y², X² Y Z, X Y² Z, Y² Z²⟩_6` lässt genau die `9` Monome `{Z⁶, X Z⁵, X² Z⁴, X³ Z³, Y Z⁵, X Y Z⁴, Y⁶, X Y⁵, Y⁵ Z}` aus (`dim = 19`), Differenz `12`.
   - **`jordan_3` (`E_2 P = (X, Y, 0)ᵀ`):** `I = ⟨Y², XY, ZY + X²⟩`; `I_3` wird von den `5` Monomen `{Y³, X Y², Z Y², X² Y, X Y Z}` sowie `X³ + X Y Z` und `Z² Y + X² Z` aufgespannt (`dim = 7`). In `(I²)_6` liegen alle `13` Monome mit `c ≥ 4`, `c = 3`, oder (`c = 2, b ≥ 2`), sowie die `6` Elemente mit paarweise verschiedenen Leitmonomen `{Z² X³ Y, Z X⁴ Y, X⁵ Y, Z⁴ Y², Z X⁵, X⁶}` aus `X Y (Z Y + X²) · P_2` und `(Z² Y² + X⁴) · P_2` (`dim = 13 + 6 = 19`), Differenz `12`.
   - **`rank-1` mit Eigengerade `Z = 0` (`diag(1, 0, 0)`):** `I = Z · ⟨X, Y⟩`; `dim(I_3) = 5`, `dim((I²)_6) = 15 − 3 = 12`, Differenz `12 − 5 = 7 ≤ 12`.

   In allen vier Fällen hat `K := ker((H ⊗ P_2)/⟨R⟩ → (I²)_6 / (C · I_3))` Dimension **`dim K ≥ 17 − 12 = 5`** (im Rang-1-Fall sogar `≥ 10`).

3. **Verschwinden von `K` auf allen 1-dim Fasern und Rang auf `P_2`:**
   Aus dem Vektorprodukt `Q × Q̃ = (P × E_2 P) × (P × E_1 P) = C · P` folgt `Q_i² Q̃_j² ≡ Q_j² Q̃_i² (mod C)`, also `Q_i² · w(Q̃^{[2]}) ≡ Q̃_i² · w(Q^{[2]}) ≡ 0 (mod C)` für jedes `w ∈ K`. Bei `diag_3`, `jordan_2+1`, `jordan_3` gilt `gcd(Q_0, Q_1, Q_2) = 1`, also teilt `C` unmittelbar `w(Q̃^{[2]})`; im Rang-1-Fall ist `Z = 0` der einzige gemeinsame Faktor von `Q_0, Q_1, Q_2`, der auf keinem affinen Punkt verschwindet (und zudem ist `Z(E_2) = {p_1*}` einelementig). Daher verschwindet jedes `w ∈ K` auf **sämtlichen** 1-dim Fasern `P ∈ P_1`, und es gelten `w(Q̃(p_1*)^{[2]}) = 0` (`dim ev_{p_1*}(K) ≤ 1`) sowie `w(Q(p_2*)^{[2]}) = 0` (`dim ev_{p_2*}(K) ≤ 1`).

   Sei `Z_{12} := P_2 \ {p_1*, p_2*} ⊆ Z(E_1) ∩ Z(E_2)`. Wegen `p_2* ∈ Z(E_1) \ Z_{12}` und `|Z(E_1)| ≤ 3` gilt `|Z_{12}| ∈ {0, 1, 2}`:
   - **`|Z_{12}| = 0` (`N_2 = 2`):** `dim ev_{P_2}(K) ≤ 1 + 1 = 2 < 5 ≤ dim K`.
   - **`|Z_{12}| = 1` (`N_2 = 3`):** `dim ev_{P_2}(K) ≤ 1 + 1 + 2 = 4 < 5 ≤ dim K`.
   - **`|Z_{12}| = 2` (`N_2 = 4`, `Z_{12} = {p_3, p_4}`):** Dann hat `E_2` drei verschiedene affine Eigenvektoren `p_1*, p_3, p_4` (nicht kollinear, da `E_2` keine affine Eigengerade besitzt). Durch eine projektive Transformation `P′ = A P` (mit zugehöriger Basis `h′ = (A^{-T})^{[2]} h`, unter der `R`, `Φ` und `P^{[2]} · h = 0` kovariant bleiben) werden `p_1* = (1, 0, 0)`, `p_3 = (0, 1, 0)`, `p_4 = (0, 0, 1)` und `E_2 = diag(0, 1, λ)` (`λ ≠ 0, 1`), also `Q′ = ((λ + 1) X′ Y′, λ Y′ Z′, X′ Z′)`. Weil `E_1` und `E_2` beide die Gerade `Z′ = 0` (durch `p_3, p_4`) erhalten, teilt `Z′` die Kubik `C′ = det(P′, E_1′ P′, E_2′ P′)`. Setzen von `Z′ = 0` in `f′_0 (Q′_0)² + f′_1 (Q′_1)² + f′_2 (Q′_2)² = K_3 · C′` gibt `f′_0(0, X′, Y′) (λ + 1)² (X′)² (Y′)² = 0`, also `Z′ ∣ f′_0`. Folglich gilt `f′_0(p_3) = f′_0(p_4) = 0` für jedes `w ∈ K`; da auf `W_{p_3} = span{h′_0, h′_2}` bzw. `W_{p_4} = span{h′_0, h′_1}` jeweils die `h′_0`-Komponente verschwindet, folgt `dim ev_{p_3}(K) ≤ 1` und `dim ev_{p_4}(K) ≤ 1`. Insgesamt:
     `dim ev_{P_2}(K) ≤ 1 + 1 + 1 + 1 = 4 < 5 ≤ dim K`.

In allen drei Fällen besitzt `ev_{2,Y} : (H ⊗ P_2)/⟨R⟩ → W` einen nichttrivialen Kern — Widerspruch zu `rk(ev_{2,Y}) = 17`. Somit gilt `dim ker T = 1`.

### Zwei Korollare von Satz 5 für alle vier Faserverteilungen `N_2 ∈ {1, 2, 3, 4}` — hergeleitet (Prosa)

**Korollar 5a (Eindeutiger Träger von `χ ∘ M` und `16` reine `Ω`-Gleichungen) — hergeleitet (Prosa).**
*Sei `χ ∈ V_9^⊥ \ {0}` und `p* ∈ P_2 ∩ S_η` die nach Satz 5 eindeutige 2-dim Faser mit `det(T_{p*}) = 0`. Dann ist `ψ := χ ∘ M ∈ W* \ {0}` **ausschließlich auf der einen Faser `W_{p*}` getragen** (und annulliert `im(T_{p*})`). Nach affiner Translation `p* = (0, 0)` gelten für alle `16` Paare `(m, h) ∈ {1, X, Y, X², XY, Y²} × {h_0, h_{11}, h_{22}} \ {(1, h_{11}), (1, h_{22})}`:*
```text
Σ_{ω ∈ Ω} χ_ω m(a(ω)) h(ω) = 0     und     Σ_{ω ∈ Ω} χ_ω F_m(b(ω)) h(ω) = 0,
```
*wobei `(α, β) := (χ(h_{11}|_Ω), χ(h_{22}|_Ω)) ≠ (0, 0)` ist. Insbesondere liegen `χ · a_1^Ω` und `χ · a_2^Ω` in `(J|_Ω)^⊥`, während `χ ∉ (J|_Ω)^⊥` gilt.*

*Herleitung.* Auf jeder 1-dim Faser und auf jeder 2-dim Faser `P ≠ p*` ist `T_P` nach Satz 5 invertierbar, also `M(W_P) = M(T_P(W_P)) = L(W_P) ⊆ V_9 = ker χ`, mithin `ψ|_{W_P} = 0`. Da `rk M = 10` (Satz 1), gilt `ψ ≠ 0`, und `ψ` ist ausschließlich auf `W_{p*}` getragen. Wegen `(V2)` gilt dasselbe für `ψ ∘ S_0 = χ ∘ N`. Auf `W_{p*}` wirkt `m(A)` als Skalar `m(p*)`; bei `p* = (0, 0)` verschwinden `m(0, 0)` für `m ≠ 1` sowie `h_{0,p*} = 0² h_{11,p*} + 0² h_{22,p*} = 0`. Wäre `α = β = 0`, so wäre `ψ = 0`, Widerspruch. Für jedes `j ∈ J` gilt `ψ(A_i j_Y) = 0 · ψ(j_Y) = 0`, also `χ · a_i^Ω ∈ (J|_Ω)^⊥`.

**Korollar 5b (`W_even`-Invarianzschranke auf `Y`) — hergeleitet (Prosa).**
*Für alle `N_2 ∈ {1, 2, 3, 4}` gilt `T(W_even) = ker M ⊇ J_0 · P_1`. Der Raum `U_0 := T⁻¹(J_0) ⊆ W_even` hat Dimension `3` und liegt ganz im Unterraum*
```text
V_inv := {v ∈ W_even : A_1 v ∈ W_even und A_2 v ∈ W_even};
```
*insbesondere gilt **`dim V_inv ≥ 3`** und **`dim(U_0 · P_1) = 7`** (Kodimension `1` in `W_even`).*

*Herleitung.* Nach Satz 1 und Satz 5 gilt `dim T(W_even) = dim W_even − dim ker T = 8 − 1 = 7 = dim ker M`, also `T(W_even) = ker M`. Da `ker T ⊆ W_even` und `J_0 ⊆ J_0 · P_1 ⊆ ker M`, hat `U_0 := T⁻¹(J_0) ⊆ W_even` die Dimension `dim J_0 + dim ker T = 2 + 1 = 3`. Für jedes `v ∈ U_0` und `i ∈ {1, 2}` gilt wegen `(V2)`: `T(A_i v) = A_i T(v) ∈ J_0 · P_1 ⊆ ker M`, also `L(A_i v) = M(T(A_i v)) = 0`, d. h. `A_i v ∈ ker L = W_even`. Somit `U_0 ⊆ V_inv`, `dim V_inv ≥ 3`, und `T(U_0 · P_1) = J_0 · P_1` (`dim = 6`) liefert `dim(U_0 · P_1) = 6 + 1 = 7`.

---

## 5. Ausschluss über `GF(2)` und `GF(4)` — hergeleitet (Prosa)

**Satz 6 (Keine Lösung über `GF(2)` und `GF(4)`) — hergeleitet (Prosa).**
*Über `F = GF(2)` und `F = GF(4)` besitzt `(R1)–(R9)` keine Lösung (für kein `N_2 ∈ {1, 2, 3, 4}`).*

*Herleitung.* Über `GF(2)` gibt es nur `4 < 13 ≤ |P_Y|` affine Punkte. Sei `F = GF(4)` und `w* = g_1(A_1², A_2²) h_{11,Y} + g_2(A_1², A_2²) h_{22,Y} ∈ W_{p*} ∩ W_even` nach Hilfssatz 0c, also
`w* = c_0 h_{11} + c_1 X² h_{11} + c_2 Y² h_{11} + d_0 h_{22} + d_1 X² h_{22} + d_2 Y² h_{22} + α_1 X² h_0 + α_2 Y² h_0`.
Setze `f(X, Y) := α_1 (X² + (p_1*)²) + α_2 (Y² + (p_2*)²)` (bei `α_1 = α_2 = 0` setze `f(X, Y) := X² + (p_1*)²`). Auf jeder Faser `P ∈ P_Y` verschwindet `f(A_1, A_2) w*` (für `P ≠ p*` wegen `w*|_P = 0`, für `P = p*` wegen `f(p*) = 0`).
Über `GF(4)` gelten für alle `(x, y) ∈ GF(4)²` die Identitäten `x⁴ = x` und `y⁴ = y`, also:
- `X⁴ h_i ≡ X h_i`, `Y⁴ h_i ≡ Y h_i` (`i ∈ {0, 11, 22}`),
- `X² Y² h_{11} = Y² (h_0 + Y² h_{22}) ≡ Y² h_0 + Y h_{22}`,
- `X² Y² h_{22} = X² (h_0 + X² h_{11}) ≡ X² h_0 + X h_{11}`.

Im Produkt `f(X, Y) w*` heben sich die beiden einzigen potenziellen `X² Y² h_0`-Terme wegen `α_1 α_2 + α_2 α_1 = 0` in `char F = 2` weg. Somit reduziert sich `f(X, Y) w*` modulo `⟨R, X⁴ + X, Y⁴ + Y⟩` zu einem Element `r ∈ H ⊗ P_2`, das auf allen Fasern `P ∈ P_Y` verschwindet (`r ∈ ker ev_{2,Y}`). Wäre `r ∈ ⟨R⟩`, so verschwände `f(x, y) g_1(x², y²) = f(x, y) g_2(x², y²) = 0` auf ganz `GF(4)²`. Da `f(x, y) = 0` eine affine Gerade in `GF(4)²` ist (genau `4` Punkte), verschwänden `g_1` und `g_2` auf den übrigen `16 − 4 = 12` Punkten von `GF(4)²` — Widerspruch zu `|Z(g_1, g_2)| ≤ 3` (Hilfssatz 0c). Also `0 ≠ r + ⟨R⟩ ∈ ker(ev_{2,Y}) / ⟨R⟩`, Widerspruch zu `rk(ev_{2,Y}) = 17`.

---

## 6. Vollständiger Ausschluss von `trial=6` (`gemini-15`/`gemini-16`) über `GF(64)_bar` — hergeleitet (Prosa)

Auf dem in `gemini-15` §2.4 und `gemini-16` §3.3 konstruierten `GF(64)`-Beispiel `trial=6` (`a = (1, x, y)`, `b = (x, y, 1)` an `10` Punkten, `rk M = 10`, `rk L = 9`, `r_0 = 7`) war in `gemini-16` offen geblieben, ob ein `Y`-Lift für `N_2 ∈ {1, 2, 3, 4}` existiert. Unsere Werkzeuge schließen `trial=6` über dem gesamten algebraischen Abschluss `GF(64)_bar` vollständig aus (mit rechnerischer Verifikation der expliziten Matrizen in Teil 5 des Skripts):

1. **Spektrale Hülle der 1-dim Fasern:** Jede 1-dim Faser `e_P` erfüllt `(L + t_P M)(e_P) = 0` und `(N + s_P M)(e_P) = 0` (`t_P ≠ 0`), liegt also in der Hülle `all_vecs := span_{t ≠ 0} (ker(L + t M) ∩ ker(N + s M))`. Auf `trial=6` liegen alle Treffer auf den drei Linien `s = μ t + μ²` (`μ ∈ {1, 58, 59}`), und `all_vecs` hat Dimension `15` in `W` (`dim = 17`), also hat `perp := (all_vecs)^⊥ ⊆ W*` Dimension `2`.
2. **Träger von `perp` in `P_2`:** Da `perp` auf allen `N_1` 1-dim Fasern verschwindet, ist `perp` ganz auf `P_2` getragen.
   - Die Menge der Linearformen `ℓ ∈ P_1` mit `perp(ℓ(A) · (H_Y · P_1)) = 0` hat Dimension `0`; daher kann `supp(perp) ⊆ P_2` nicht aus `1` oder `2` Punkten bestehen (`N_2 ∈ {1, 2}` sofort ausgeschlossen).
   - Der Raum der quadratischen Formen `q ∈ P_2` mit `perp(q(A) · H_Y) = 0` hat Dimension `3` und wird von `Y + X²`, `1 + X Y` und `X + Y²` aufgespannt. Deren **einzige** gemeinsame Nullstellen in `GF(64)_bar²` sind die drei Punkte `(1, 1)`, `(58, 59)` und `(59, 58)` (die drei Fixpunkte von `a ↦ M_0 a`). Folglich müssen alle drei Punkte in `P_2` liegen.
3. **Widerspruch über fehlende Geradeninzidenzen:** Keiner der drei Punkte `(1, 1)`, `(58, 59)`, `(59, 58)` liegt auf auch nur einer der zehn Geraden `L_ω` von `trial=6` (`Ω_P = ∅`). Nach Abschnitt 3.1 erzwingt `Ω_P = ∅` jedoch entweder `M|_{W_P} = 0` (falls `P ∉ S_η`) oder `rk(M|_{W_P}) ≤ 1` (falls `P ∈ S_η`) — beides im Widerspruch zur Injektivität von `M|_{W_P}` (`d_P = 2`, Hilfssatz 0a).

*(Zusätzlich zeigt Teil 5a des Skripts, dass die zehn Geraden von `trial=6` überhaupt nur einen einzigen Dreifachpunkt `(6, 54)` besitzen und keine Teilmenge `Ω_P` eines Punktes in `GF(64)_bar²` einen nichtnulligen Vektor aus `J|_Ω` trägt, sodass sogar `P_Y = S_η` erzwungen wäre.)*

---

## 7. Kombinatorische Doppelzählung und verbleibende Restbeschreibung

### 7.1 Kombinatorische Doppelzählung unter Sätzen 1–5 — hergeleitet (Prosa)

Für die zehn Geraden mit Zerlegung `10 = G_I + B_0 + G_1` (`G_I` Typ-I-Geraden in `Ω_0`, davon `g_{in,I}` durch `p*` und `g_{out}` nicht durch `p*`; `B_0` Typ-II-Geraden in `Ω_0`, alle durch `p*`; `G_1` Geraden in `Ω_1`) gelten nach Sätzen 1–5:
- `N_2 ∈ {1, 2, 3, 4}`, `N_1 = 17 − 2 N_2 ∈ {15, 13, 11, 9}`,
- `G_I ≤ 5`, `B_0 ≤ 3`, `1 ≤ g_{in,I} + B_0 ≤ 4`, `G_1 ≥ 2`,
- Disjunktheit auf den `B_0` Typ-II-Geraden durch `p*`: `b_2 = B_0 + b_2^{other}` mit `0 ≤ b_2^{other} ≤ min(B_0, N_2 − 1)`, `b_1^{al} ≤ 2 B_0 − b_2`, `N_1 ≥ 6 B_0 − b_2 + b_1^{al}` (also `5 B_0 + N_2 + b_1^{al} ≤ 16`, d. h. `B_0 = 3 ⇒ N_2 = 1`),
- Auf den `g_{in,I}` Typ-I-Geraden durch `p*`: die übrigen 2-dim Fasern `s_{in} := Σ (k_2(ω) − 1) ≤ min(2 g_{in,I}, N_2 − 1 − b_2^{other})` sind paarweise disjunkt und disjunkt zu denen der Typ-II-Geraden;
- Auf den `g_{out}` Typ-I-Geraden außerhalb `p*`: jede trägt höchstens `min(3, N_2 − 1)` 2-dim Fasern, und die Paarsumme über `P_2 \ {p*}` erfüllt `Σ C(k_2(ω), 2) ≤ C(N_2 − 1, 2)`;
- Typ-I-Bilanz: `3 G_I ≤ (g_{in,I} + s_{in}) + g_2^{out} + (N_1 − b_1^{al})`.

Die vollständige Ganzzahlaufzählung in Teil 4 des Skripts zeigt: Diese Ungleichungen lassen noch **`199` Profile** `(N_2, N_1, G_1, G_I, B_0, g_{in,I}, g_{out})` zu:
- nach `N_2`: `N_2 = 1` (`58` Profile), `N_2 = 2` (`47`), `N_2 = 3` (`47`), `N_2 = 4` (`47`);
- nach `G_1`: `G_1 = 2` (`2` Profile), `G_1 = 3` (`14`), `G_1 = 4` (`30`), `G_1 = 5` (`46`), `G_1 = 6` (`46`), `G_1 = 7` (`33`), `G_1 = 8` (`20`), `G_1 = 9` (`8`);
- nach `B_0`: `B_0 = 0` (`56`), `B_0 = 1` (`72`), `B_0 = 2` (`60`), `B_0 = 3` (`11`, ausschließlich bei `N_2 = 1`).

### 7.2 Präzise Restbeschreibung (offen)

Nach dem Ausschluss von R8b (`rk M = 9`), `η ∘ T = 0`, `d_η = 1`, `dim ker T ≥ 2`, `N_2 ∉ {1, 2, 3, 4}`, `G_1 ≤ 1`, `GF(2)`, `GF(4)` und `trial=6` reduziert sich der gesamte Zweig `(R1)–(R9)` auf folgende stark verengte Restfrage (**offen**):

> Existiert über einem Körper `F` der Charakteristik `2` (`|F| ≥ 8`) eine Konfiguration mit `N_2 ∈ {1, 2, 3, 4}` (`N_1 = 17 − 2 N_2`), genau einer 2-dim Faser `p* = (0, 0) ∈ S_η` mit `det(T_{p*}) = 0` (`dim ker T = 1`), `rk M = 10`, `G_1 ∈ {2, …, 9}`, `G_I ≤ 5`, `B_0 ≤ 3`, welche **gleichzeitig** erfüllt:
> 1. **Auf `Y` (Korollar 5b):** `dim V_inv ≥ 3` mit `U_0 ⊆ V_inv` (`dim U_0 = 3`, `w* ∈ U_0`) und `dim(U_0 · P_1) = 7` in `W_even` (`dim = 8`), wobei alle 1-dim Fasern außerhalb `Z(g_1, g_2)` die Richtung `[g_2(x², y²) : g_1(x², y²)]` besitzen;
> 2. **Auf `Ω` (Korollar 5a):** `16` Verschwindungsgleichungen `χ(M(m(A) h_Y)) = 0` und `16` Gleichungen `χ(N(m(A) h_Y)) = 0` für `(m, h) ≠ (1, h_{11}), (1, h_{22})` mit `(α, β) ≠ (0, 0)`, `rk Sym³ = 10`, `dim(J|_Ω) = 7` (`χ a_1, χ a_2 ∈ (J|_Ω)^⊥`, `χ ∉ (J|_Ω)^⊥`) und `π(J)|_Ω ⊆ J|_Ω`;
> 3. **Kopplung:** `W_good = H_Y · P_1 + T(H_Y · P_1)` (`dim = 16`), `S_η ∩ L_ω = ∅` für `ω ∈ Ω_1`, `k_2(ω) + k_1^{al}(ω) ≤ 1` für `ω ∈ Ω_1`, und `L = M ∘ T`, `N = M ∘ S_0`?

Der vielversprechendste nächste Hebel für einen allgemeinen Ausschluss ist **Korollar 5b (`dim V_inv ≥ 3` auf `Y`)** in Verbindung mit **Korollar 5a**: Auf `Y` allein bedeutet `v ∈ U_0 ⊆ V_inv`, dass `x · q(x², y²) = q̃(x², y²)` und `y · q(x², y²) = q̂(x², y²)` mit Polynomen `q, q̃, q̂` vom Grad `≤ 3` in `(U, V)` auf allen 1-dim Fasern außerhalb `Z(g_1, g_2)` gelten — eine Bedingung, die in keinem der `955` getesteten `GF(8)`-/`GF(16)`-Modelle erfüllt war.

---

## 8. Rechnerprüfung über `GF(4)`, `GF(8)`, `GF(16)` und `GF(64)`

Skript: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-pruefung.py` (nur Standardbibliothek).

- **Befehl:** `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-pruefung.py`
- **Exitcode:** `0`
- **Laufzeit:** `2.722 s`
- **sha256:** `9edd0b59faee37d57997cb38bbed1493e336c0c6fc8f2782c48b55f11fa2485c`

Vollständige Ausgabe:

```text
=== Part 1: Theorem 1 check (rk M = 9 + pi(J)|_Omega <= J|_Omega over GF(16)) ===
  rk(M)=9 Omega-samples: 223, identity verified: 223/223
  with dim(J|_Omega)=7: 223, admitting b0^Omega with pi(J)|_Omega <= J|_Omega: 0

=== Part 2: Theorem 5 check (Hilbert-Burch dimensions & dim ker(T) >= 2 exclusion) ===
  2a) Canonical normal form dimensions dim(I_3), dim((I^2)_6), codim <= 12:
      diag_3            : dim(I_3)= 7, dim((I^2)_6)=19, diff=12 => dim K >= 5
      jordan_3          : dim(I_3)= 7, dim((I^2)_6)=19, diff=12 => dim K >= 5
      jordan_2+1        : dim(I_3)= 7, dim((I^2)_6)=19, diff=12 => dim K >= 5
      rank1_semisimple  : dim(I_3)= 5, dim((I^2)_6)=12, diff= 7 => dim K >= 10
      rank1_nilpotent   : dim(I_3)= 5, dim((I^2)_6)=12, diff= 7 => dim K >= 10
  2b) Legal Jordan-type pairs (E1, E2) over GF(16) (p1*, p2*, Z12 as 2-dim + all C=0 as 1-dim):
      diag_3     x diag_3    : valid=25, max_rk(1dim)=12, max_rk(all)=14
      diag_3     x jordan_3  : valid=22, max_rk(1dim)=12, max_rk(all)=14
      diag_3     x jordan_2+1: valid=25, max_rk(1dim)=12, max_rk(all)=14
      diag_3     x inf_rank1 : valid=24, max_rk(1dim)= 7, max_rk(all)= 9
      jordan_3   x jordan_3  : valid=22, max_rk(1dim)=12, max_rk(all)=14
      jordan_3   x jordan_2+1: valid=23, max_rk(1dim)=12, max_rk(all)=14
      jordan_3   x inf_rank1 : valid=22, max_rk(1dim)= 7, max_rk(all)= 9
      jordan_2+1 x jordan_2+1: valid=25, max_rk(1dim)=12, max_rk(all)=14
      jordan_2+1 x inf_rank1 : valid=24, max_rk(1dim)= 7, max_rk(all)= 9
      inf_rank1  x inf_rank1 : valid=25, max_rk(1dim)= 3, max_rk(all)= 5
  2c) Forced common zeros |Z12| in {0, 1, 2} over GF(64):
      |Z12|=0 (N2=2): rk(1dim)=[(12, 15)], rk(all)=[(14, 15)]
      |Z12|=1 (N2=3): rk(1dim)=[(11, 15)], rk(all)=[(13, 15)]
      |Z12|=2 (N2=4): rk(1dim)=[(7, 1), (10, 14)], rk(all)=[(11, 1), (12, 14)]

=== Part 3: Theorem 6 check (GF(4) impossibility for all N2 in {1,2,3,4}) ===
  GF(4) tested maximal configurations by N2: [(1, 507), (2, 615), (3, 283), (4, 66)]
  GF(4) max rk(ev_{2,Y}) by N2 (all <= 16 < 17): [(1, 16), (2, 16), (3, 16), (4, 16)]

=== Part 4: Exhaustive combinatorial narrowing under Theorems 1-5 ===
  Total surviving tuples (N2, N1, G1, G_I, B0, g_in_I, g_out): 199
  By N2: [(1, 58), (2, 47), (3, 47), (4, 47)]
  By G1: [(2, 2), (3, 14), (4, 30), (5, 46), (6, 46), (7, 33), (8, 20), (9, 8)]
  By B0: [(0, 56), (1, 72), (2, 60), (3, 11)]
  N2 values allowed when B0=3: [1]

=== Part 5: Complete exclusion of trial=6 (gemini-15/16) over GF(64)_bar ===
  5a) Line multiplicities (>=2) in GF(64)^2: [(2, 41), (3, 1)]
      Subsets of size <=2 supporting nonzero v in J|_Omega: 0
      Triple point (6, 54) on lines [2, 5, 7]: rk(J_perp|_hit) = 3
  5b) dim(all_vecs)=15, dim(perp)=2, dim(lin_kill)=0, dim(quad_kill)=3
      Common zeros of quad_kill in GF(64)^2: [(1, 1), (58, 59), (59, 58)]
      Line incidences of forced 2-dim point (1, 1): []
      Line incidences of forced 2-dim point (58, 59): []
      Line incidences of forced 2-dim point (59, 58): []

=== Part 6: Finite-field probes for N2 in {1,2,3,4} over GF(8) and GF(16) ===
  6a) Y-model probe for Corollary 5b (requires dim(V_inv) >= 3):
      GF(8) N2=1 (N1=15): valid rk=17 models=189, dim(V_inv) dist=[(1, 189)]
      GF(8) N2=2 (N1=13): valid rk=17 models=170, dim(V_inv) dist=[(1, 170)]
      GF(8) N2=3 (N1=11): valid rk=17 models= 95, dim(V_inv) dist=[(1, 95)]
      GF(8) N2=4 (N1= 9): valid rk=17 models= 47, dim(V_inv) dist=[(1, 47)]
      GF(16) N2=1 (N1=15): valid rk=17 models=137, dim(V_inv) dist=[(1, 137)]
      GF(16) N2=2 (N1=13): valid rk=17 models=137, dim(V_inv) dist=[(1, 137)]
      GF(16) N2=3 (N1=11): valid rk=17 models= 97, dim(V_inv) dist=[(1, 97)]
      GF(16) N2=4 (N1= 9): valid rk=17 models= 83, dim(V_inv) dist=[(1, 83)]
  6b) Pure-Omega probe for Corollary 5a (16 vanishing equations at p*=(0,0)):
      GF(8) Cor. 5a Omega-samples: dim(J|_Omega)=[(8, 16)], b0_hits=0
      GF(16) Cor. 5a Omega-samples: dim(J|_Omega)=[(8, 73)], b0_hits=0

All assertions passed. Total runtime: 2.722 s
```

- **Was dieser Lauf zeigt — hergeleitet (Prosa):**
  - Teil 1, 2a–2c und 3 bestätigen die allgemeinen Herleitungen der Sätze 1, 5 und 6 an konkreten Matrizen über `GF(4)`, `GF(16)` und `GF(64)` (einschließlich aller Normalformen und `|Z_{12}| ∈ {0, 1, 2}`).
  - Teil 4 führt die vollständige ganzzahlige Aufzählung der kombinatorischen Ungleichungen aus Abschnitt 7.1 exakt durch (`199` überlebende Profile).
  - Teil 5 führt die exakte Matrix- und Schnittpunktrechnung aus Abschnitt 6 durch und schließt `trial=6` über `GF(64)_bar` für alle `N_2 ∈ {1, 2, 3, 4}` aus.
  - Teil 6 zeigt an `955` zufälligen regulären `Y`-Modellen (`rk E_Y = 17`, `w* ∈ W_{p*} ∩ W_even`) über `GF(8)` und `GF(16)` für alle vier Faserverteilungen `N_2 ∈ {1, 2, 3, 4}`, dass generisch stets `dim V_inv = 1` gilt (nie `≥ 3` wie von Korollar 5b verlangt), und an `89` `Ω`-Modellen nach Korollar 5a, dass generisch `dim(J|_Ω) = 8` (nie `7`) auftritt.
- **Was dieser Lauf NICHT zeigt — offen:**
  - Teil 6 ist eine Stichprobenprüfung über `GF(8)` und `GF(16)` und schließt nicht aus, dass über `GF(8)`, `GF(16)` oder größeren Körpern der Charakteristik `2` spezielle (nicht-generische) Punktkonfigurationen mit `dim V_inv ≥ 3` und `dim(J|_Ω) = 7` existieren, die `(R1)–(R9)` erfüllen. Die allgemeinen Ausschlüsse in den Abschnitten 1.2–5 stehen unabhängig von den Stichproben.
