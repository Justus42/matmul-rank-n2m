Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Charakteristik 2 für ⟨3,2,9⟩, Fall A: Folgeauftrag zum Restfall von (V1), Schritte 1 bis 4; von Justus übermittelt, unverändert eingefügt. Die GF(64)-Läufe liegen nicht als Skript vor. Lesung des Chats: `pruefung-char2-m9-v1-restfall.md`.

# Charakteristik 2, ⟨3,2,9⟩, Fall A — Restfall von (V1) (Schritte 1–4)

## Ausgangslage

* **Fall A (`⟨3,2,9⟩`, `r = 44`):** `(v, g, d, e, h*, n, s) = (3, 0, 0, 0, 1, 3, 0)`, `char K = 2`, `m = 9`, `r = 44`, `k = 17`, `dim K″ = 27`, `|Y| = 34`, `|Ω| = 10`, `U = K′ ∩ K^Ω = 0`.

* `H = ⟨h₀, h₁₁, h₂₂⟩` mit der einzigen quadratischen Relation `R : h₀ + a₁²h₁₁ + a₂²h₂₂ = 0`; `K₁(H) = 0`, `H·P₁ = J` (`dim = 9`), `H·P₂ = K′ = S` (`dim = 17`).

* `(V2)` gilt bedingungslos (aus `D = 0`, `K^Y = W ⊕ b₀W`, `b₀π(J) ⊆ K′`).

* `(V1) ⇔ K′_good = K′`; `dim K′_good ≥ dim H_{K′} + dim(J|_Ω + π(J)|_Ω)` mit `H_{K′} = {x ∈ K′ : a₁x, a₂x ∈ K′} ⊇ J` und `dim(J|_Ω + π(J)|_Ω) ≤ 8`.

* Offen war der Restfall `dim(J|_Ω + π(J)|_Ω) ≤ 7` und `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≤ 16`.

## Schritt 1 – `H_{K′}` genau bestimmen

**Ergebnis:** In Fall A gilt **`H_{K′} = J`** (also **`dim H_{K′} = 9`**) — **Hergeleitet** (charakteristikfrei, reine lineare Algebra). Trotz `h* = 1` (Nichtsurjektivität von `H³ → J³₀`) verschwinden sowohl der Kern als auch das Bild der zugehörigen Koszul-Obstruktionsabbildung `H_{K′}/J → J³₀/κ_H(H³)` aufgrund der eindeutigen quadratischen Relation `R ∈ K₂(H)`.

### 1.1 Koszul-Abbildungen `κ : J³ → Syz(K′)` und `κ_H : H³ → J³₀` — **Hergeleitet**

* **Surjektivität von `κ` (Hergeleitet):** Sei `ev₁ : (K′)³ → K″`, `(z₀, z₁, z₂) ↦ z₀ + a₁z₁ + a₂z₂`, mit Kern `Syz(K′)`. Wegen `K″ = K′ + a₁K′ + a₂K′` gilt `dim Syz(K′) = 3k − dim K″ = 51 − 27 = 24`. Definiere (charakteristikfrei)
  `κ : J³ → (K′)³`, `κ(j₀, j₁, j₂) := (a₁j₂ − a₂j₁, a₂j₀ − j₂, j₁ − a₁j₀)`.
  Alle Komponenten liegen in `J·P₁ = S ⊆ K′`, und es gilt
  `ev₁(κ(j₀, j₁, j₂)) = (a₁j₂ − a₂j₁) + a₁(a₂j₀ − j₂) + a₂(j₁ − a₁j₀) = 0`,
  also `im(κ) ⊆ Syz(K′)`. Weiter gilt `κ(j₀, j₁, j₂) = 0` genau dann, wenn `j₁ = a₁j₀ ∈ J` und `j₂ = a₂j₀ ∈ J` (die erste Komponente `a₁j₂ − a₂j₁ = 0` folgt automatisch), d. h. `ker(κ) = {(h, a₁h, a₂h) : h ∈ H} ≅ H` hat Dimension `n = 3`. Damit ist `rk(κ) = 3m − n = 27 − 3 = 24 = dim Syz(K′)`, also ist **`κ : J³ → Syz(K′)` surjektiv**.

* **Kokern von `κ_H` (Hergeleitet):** Eingeschränkt auf `H³` landet dieselbe Formel in `J³₀ = ker(σ : J³ → S)` (denn `a_i H ⊆ J` und `σ(κ_H(q₀, q₁, q₂)) = 0`). Ihr Kern ist `{(h, a₁h, a₂h) : h ∈ V₀} ≅ V₀` mit Dimension `s = 0`, sodass `dim κ_H(H³) = 3n − s = 9` gilt. Mit `dim J³₀ = 3m − dim S = 27 − 17 = 10` folgt `dim(J³₀ / κ_H(H³)) = 10 − 9 = 1 = h*`.

* **Expliziter Erzeuger von `J³₀ / κ_H(H³)` in Fall A (Hergeleitet):** Mit der Basis `H = ⟨h₀, h₁₁, h₂₂⟩` und der eindeutigen quadratischen Relation `h₀ + a₁²h₁₁ + a₂²h₂₂ = 0` setze
  `j_R := (h₀, a₁h₁₁, a₂h₂₂) ∈ J³`.
  Es gilt `σ(j_R) = h₀ + a₁(a₁h₁₁) + a₂(a₂h₂₂) = 0`, also `j_R ∈ J³₀`. Wäre `j_R = κ_H(q₀, q₁, q₂)` für ein `(q₀, q₁, q₂) ∈ H³`, so lieferte die zweite Komponente `a₁h₁₁ = a₂q₀ − q₂`, also `q₂ + a₁h₁₁ − a₂q₀ = 0`, d. h. `(q₂, h₁₁, −q₀) ∈ K₁(H)`. Wegen `K₁(H) = 0` folgte `h₁₁ = 0` — Widerspruch zu `dim H = 3`. Folglich liegt `j_R` nicht in `κ_H(H³)`, und wegen `h* = 1` gilt
  `J³₀ = K(z)·j_R ⊕ κ_H(H³)`.

### 1.2 Herleitung von `H_{K′} = J` — **Hergeleitet**

Die Inklusion `J ⊆ H_{K′}` gilt wegen `J·P₁ = S ⊆ K′`. Sei umgekehrt `x ∈ H_{K′}` beliebig, also `x, a₁x, a₂x ∈ K′`.

1. **Syzygien und Lifte in `J³` (Hergeleitet):** Beide Tripel `s₁ := (−a₁x, x, 0)` und `s₂ := (−a₂x, 0, x)` liegen in `Syz(K′)`. Da `κ : J³ → Syz(K′)` surjektiv ist, existieren `u = (u₀, u₁, u₂) ∈ J³` und `w = (w₀, w₁, w₂) ∈ J³` mit `κ(u) = s₁` und `κ(w) = s₂`. Komponentenweise ergibt sich:

   * aus `κ(u) = (−a₁x, x, 0)`: `u₁ = a₁u₀ ∈ J` und `x = a₂u₀ − u₂` (die erste Komponente `a₁u₂ − a₂u₁ = −a₁x` folgt automatisch);

   * aus `κ(w) = (−a₂x, 0, x)`: `w₂ = a₂w₀ ∈ J` und `x = w₁ − a₁w₀` (die erste Komponente folgt automatisch).

2. **Übergang nach `J³₀` (Hergeleitet):** Setze `j := (−u₂ − w₁, w₀, u₀) ∈ J³`. Durch Subtraktion der beiden Ausdrücke für `x` gilt
   `σ(j) = (−u₂ − w₁) + a₁w₀ + a₂u₀ = (a₂u₀ − u₂) − (w₁ − a₁w₀) = x − x = 0`,
   also `j ∈ J³₀`. *(Allgemein definiert dies eine charakteristikfreie lineare Abbildung `δ : H_{K′}/J → J³₀/κ_H(H³)`, deren Kern in `{−a₁a₂q + J : q ∈ H, a₁²q ∈ J, a₂²q ∈ J}` liegt.)*

3. **Auswertung mit `J³₀ = K(z)·j_R ⊕ κ_H(H³)` und `K₂(H) = ⟨R⟩` (Hergeleitet):** Schreibe
   `j = α·j_R + κ_H(q₀, q₁, q₂)` mit `α ∈ K(z)` und `q₀, q₁, q₂ ∈ H`.
   Die dritte Komponente lautet `u₀ = α·a₂h₂₂ + q₁ − a₁q₀`. Multiplikation mit `a₁` liefert:
   `u₁ = a₁u₀ = α·a₁a₂h₂₂ + a₁q₁ − a₁²q₀`.
   Da `u₁ ∈ J` und (wegen `q₁ ∈ H`) `a₁q₁ ∈ J` gelten, liegt `α·a₁a₂h₂₂ − a₁²q₀` in `J = H·P₁`. Es existieren daher `f₀, f₁, f₂ ∈ H` mit
   `f₀ + a₁f₁ + a₂f₂ + a₁²q₀ − α·a₁a₂h₂₂ + a₂²·0 = 0`,
   d. h. `(f₀, f₁, f₂, q₀, −αh₂₂, 0) ∈ K₂(H)`.
   Weil `K₂(H)` eindimensional ist und von `R = (h₀, 0, 0, h₁₁, 0, h₂₂)` aufgespannt wird, existiert ein Skalar `β ∈ K(z)` mit
   `(f₀, f₁, f₂, q₀, −αh₂₂, 0) = β·(h₀, 0, 0, h₁₁, 0, h₂₂)`.
   Aus der fünften und sechsten Komponente folgt `−αh₂₂ = 0` und `0 = βh₂₂`. Wegen `h₂₂ ≠ 0` erzwingt dies **`α = 0`** und **`β = 0`**, und aus der vierten Komponente folgt **`q₀ = βh₁₁ = 0`**.

4. **Schluss auf `x ∈ J` (Hergeleitet):** Mit `α = 0` und `q₀ = 0` reduziert sich die dritte Komponente auf `u₀ = q₁ ∈ H`. Wegen `q₁ ∈ H` liegt `a₂u₀ = a₂q₁` in `J`, und zusammen mit `u₂ ∈ J` folgt `x = a₂u₀ − u₂ = a₂q₁ − u₂ ∈ J`. Somit gilt **`H_{K′} = J`** und **`dim H_{K′} = 9`**.

## Schritt 2 – Folgerung für `(V1)`

**Ergebnis:** Mit `H_{K′} = J` (`dim = 9`) gilt für `r₀ := dim(J|_Ω + π(J)|_Ω)` stets `r₀ ≤ 8` und `dim K′_good = 9 + dim im(ρ)` (**Hergeleitet**). Damit ist `(V1)` **genau dann** erfüllt, wenn **entweder** `r₀ = 8` gilt **oder** `r₀ ≤ 7` ist und der Quotient `K′_good / (J + v(J) + b₀π(J))` die volle Restdimension `8 − r₀` hat (**Hergeleitet**).

### 2.1 Exakte Dimensionsbilanz für `K′_good` und `K′_bek` — **Hergeleitet**

* **Bild und Kern von `ρ` (Hergeleitet):** Für jedes `x ∈ K′` zerlege `a₁x = x₁ + z₁(x)` und `a₂x = x₂ + z₂(x)` mit `x₁, x₂ ∈ K′` und `z₁(x), z₂(x) ∈ K^Ω`. Es gilt
  `K′_good = { x ∈ K′ : c₂z₁(x) + c₁z₂(x) = 0 } = { x ∈ K′ : ∃ w ∈ K^Ω mit a₁x + c₁w ∈ K′, a₂x + c₂w ∈ K′ }`,
  mit eindeutig bestimmtem `w =: ρ(x)` und `ker(ρ) = H_{K′} = J` (`dim = 9`). Also gilt `dim K′_good = 9 + dim im(ρ)`, `dim im(ρ) ≤ 8`, und `(V1) ⇔ dim im(ρ) = 8`.

* **Bekannter Unterraum `K′_bek := J + v(J) + b₀π(J)` (Hergeleitet):**

  1. Für alle `j ∈ J = H·P₁` liegt `v(j) := π(j) + b₀j` in `K′_good` mit `ρ(v(j)) = j|_Ω`.

  2. Aus der vierten Brent-Gleichung `b_i π(j) ∈ K′` (`i = 0, 1, 2`, `j ∈ J`) folgt in `char K = 2` wegen `b_i = a_i b₀ + c_i` sofort `a_i(b₀π(j)) + c_iπ(j) = b_iπ(j) ∈ K′`, also `b₀π(J) ⊆ K′_good` mit `ρ(b₀π(j)) = π(j)|_Ω`.

  3. Zusammen mit `J = ker(ρ) ⊆ K′_bek` gilt für `R_bek := ρ(K′_bek) = J|_Ω + π(J)|_Ω ⊆ im(ρ)` und `r₀ := dim R_bek`:
     `dim K′_bek = 9 + r₀` und `r₀ ≤ dim im(ρ) ≤ 8`.

### 2.2 Genaue Äquivalenzbedingung für `(V1)` — **Hergeleitet**

Die lineare Obstruktionsabbildung `Φ : K′ / J → K^Ω`, `Φ(x + J) := c₂·z₁(x) + c₁·z₂(x)` (an jeder Stelle `ω ∈ Ω`: `Φ(x + J)_ω = m_ω(ℓ_ω(A)·x_Y)`), hat Kern `K′_good / J` und faktorisiert wegen `K′_bek / J ⊆ ker(Φ)` zu
`Φ_bar : K′ / K′_bek → K^Ω` auf einem Raum der Dimension `17 − (9 + r₀) = 8 − r₀`.

Die folgenden fünf Bedingungen sind exakt äquivalent (**Hergeleitet**):

1. **(V1) gilt** (`m_ω(W_p) = 0` für alle `ω ∈ Ω` und `p ∉ L_ω`).

2. **`dim im(ρ) = 8`** (also `dim(im(ρ) / R_bek) = 8 − r₀`).

3. **`dim(K′_good / K′_bek) = 8 − r₀`**, d. h. entweder `r₀ = 8` (Alternative A: `K′_bek = K′_good = K′`) oder `r₀ ≤ 7` und es existieren exakt `8 − r₀` modulo `K′_bek` linear unabhängige Elemente `x₁, ..., x_{8−r₀} ∈ K′_good` (Alternative B; nur für `r₀ = 7` reicht genau ein weiteres Element).

4. **`Φ_bar = 0` auf ganz `K′ / K′_bek`:** Für jede Basis `x₁, ..., x_{8−r₀}` eines Komplements von `K′_bek` in `K′` existiert `w_l ∈ K^Ω` mit `a₁x_l + c₁w_l ∈ K′` und `a₂x_l + c₂w_l ∈ K′`.

5. **Dual in `(W, M)`:** Mit `δ_i(u) := M(A_i u) + a_i^Ω M(u)` (`i = 1, 2`) gilt `c₂^Ω δ₁(u) + c₁^Ω δ₂(u) = 0` auf einem Komplement von `H_Y·P₁ + T(H_Y·P₁) + S₀(H_Y·P₁)` in `W`.

**Korollar (Hergeleitet):** `(V1)` scheitert **genau dann**, wenn `r₀ ≤ 7` gilt und `Φ_bar ≠ 0` ist.

## Schritt 3 – Untere Schranke für `dim(J|_Ω + π(J)|_Ω)` und `Y`-Prüfung des `GF(64)`-Beispiels

**Ergebnis:**

* **Hergeleitet:** Unbedingt gilt `dim J₀ ≤ 2`, also **`dim(J|_Ω) ≥ 7`** und **`dim(J|_Ω + π(J)|_Ω) ≥ 7`**. Der gesamte Restfall `r₀ ≤ 7` schrumpft auf genau **eine** Konfiguration: `dim J₀ = 2`, `dim(J|_Ω) = 7`, `π(J)|_Ω ⊆ J|_Ω`, `dim(J₀·P₁) = 6 ⊆ V_Y`, `b₀π(J) ⊆ J + v(J)` und `v(J₀) ⊆ J`.

* **Offen:** Die stärkere Schranke `dim(J|_Ω + π(J)|_Ω) ≥ 8` lässt sich allein aus den bisherigen `Ω`- und Faserbedingungen noch nicht herleiten.

* **Hergeleitet zur `Y`-Prüfung von `trial=6` (`r₀ = 7`, `dim(K′|_Ω) = 10`):** Die `Y`-Bedingungen `(V2)`, `T_p ≠ 0`, `K35` (Grad 2) und `K^Y = W ⊕ b₀W` schließen alle Faserzerlegungen mit `N_2 ≥ 5` aus und zwingen bei `N_2 ≤ 4` jede der mindestens `N_1 ≥ 9` eindimensionalen Fasern auf drei starre Spektrallinien im `[L + tM ; N + sM]`-Büschel. Ob bei `N_2 ∈ {1, 2, 3, 4}` noch ein passendes `Y` existiert, bleibt **Offen**.

### 3.1 Untere Schranke `dim(J|_Ω + π(J)|_Ω) ≥ 7` und Reduktion des Restfalls — **Hergeleitet**

**Lemma (`dim(J₀·P₁) = 3·dim J₀`, charakteristikfrei) — Hergeleitet:**
Für `J₀ := J ∩ V_Y = {j ∈ J : j|_Ω = 0}` ist `ev₁ : J₀³ → J₀·P₁ ⊆ V_Y`, `(u₀, u₁, u₂) ↦ u₀ + a₁u₁ + a₂u₂`, injektiv.
*Herleitung:* Aus `u₀ + a₁u₁ + a₂u₂ = 0` folgt `u := (u₀, u₁, u₂) ∈ J³₀`. Wegen `c_i|_Y = 0` und `u_i|_Ω = 0` verschwindet `Θ(u) = c₁u₁ + c₂u₂` überall; Injektivität von `Θ` auf `J³` gibt `u = 0`.

**Folgerungen — Hergeleitet:**

1. `J₀·P₁ ⊆ V_Y = ker M` mit `dim V_Y = 17 − dim(K′|_Ω) ∈ {7, 8}` (da `rk L = 9 ⇒ dim(K′|_Ω) ∈ {9, 10}`).

2. `3·dim J₀ = dim(J₀·P₁) ≤ dim V_Y ≤ 8 ⇒ dim J₀ ≤ 2`. Mit `dim J₀ ≥ 1` folgt **`dim J₀ ∈ {1, 2}`**, **`dim(J|_Ω) ∈ {7, 8}`** und **`r₀ ≥ dim(J|_Ω) ≥ 7`**.

3. **Kollaps des Restfalls (`r₀ ≤ 7`):** Exakt äquivalent zu `dim J₀ = 2`, `dim(J|_Ω) = 7`, `dim(J₀·P₁) = 6 ⊆ V_Y`, **`π(J)|_Ω ⊆ J|_Ω`** (`r₀ = 7`), **`v(J₀) ⊆ J`** (äquivalent `T(J₀) ⊆ H_Y·P₁`, da `M(A_i T(u)) = L(A_i u) = a_i^Ω M(T(u))` für `u ∈ J₀ ⇒ T(u) ∈ H_{K′} = J`) und **`b₀π(J) ⊆ J + v(J)`** (`dim K′_bek = 16`).

### 3.2 Zusätzliche `Y↔Ω`-Struktursätze — **Hergeleitet**

1. **Injektivität von `M|_{W_p}` (Hergeleitet):** Aus `0 ≠ w_p ∈ W_p ∩ ker M` folgte `(w_p, 0) ∈ H_{K′} = J`, Widerspruch zu `K35` (Grad 1) bzw. `s = 0`.

2. **Dritte Auswertungsabbildung `N := M ∘ S₀` und Büschelidentität (Hergeleitet):** Für alle `f ∈ P₂` (Grad-2-Homogenisierung `F(Z, X, Y)`) und `h ∈ H` gilt
   `N(f(A)h_Y) := M(S₀(f(A)h_Y)) = F(b₀^Ω, b₁^Ω, b₂^Ω)·h_Ω`,
   und in `char K = 2` für jeden Skalar `μ`:
   `(M + μ L + μ² N)(f(A)h_Y) = F(a^Ω + μ b^Ω)·h_Ω`.
   Auf jeder 1-dim Faser `W_p = ⟨e_p⟩` (`b₀|_{Y_p} = (β₁, β₂)` mit `β₁ ≠ β₂`, `t_p = β₁ + β₂ ≠ 0`, `s_p = β₁β₂`) gelten `(L + t_p M)(e_p) = 0`, `(N + s_p M)(e_p) = 0` und `(M + β_i⁻¹ L + β_i⁻² N)(e_p) = 0` (`β_i ≠ 0`).

3. **Faserschranke bei `dim(K′|_Ω) = 10`: `N_2 ∈ {1, 2, 3, 4}` und `N_1 ≥ 9` (Hergeleitet):**
   Mit `W_even := H_Y + A₁² H_Y + A₂² H_Y = ker(L)` (`dim = 8`) gilt `T(W_even) ⊆ V_Y`. Bei `dim(K′|_Ω) = 10` ist `dim V_Y = 7 < 8`, also `dim ker(T) ≥ 1`. Wegen `(V2)` und `T_p ≠ 0` auf allen 1-dim Fasern existiert eine 2-dim Faser `p*` mit `0 ≠ w* ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even`. Darstellung `w* = g₁(A₁², A₂²)h₁₁,Y + g₂(A₁², A₂²)h₂₂,Y` mit `g₁ = c₀ + c₁U + c₂V + U(α₁U + α₂V)`, `g₂ = d₀ + d₁U + d₂V + V(α₁U + α₂V)` liefert auf allen `N_2 − 1` übrigen 2-dim Fasern `p = (x, y) ≠ p*` die Gleichungen `g₁(x², y²) = g₂(x², y²) = 0`:

   * *Teilerfremder Fall:* Nach Bézout (inkl. Schnittpunkt `[α₂ : α₁ : 0]` im Unendlichen) höchstens `4 − 1 = 3` affine Nullstellen ⇒ `N_2 − 1 ≤ 3`, also `N_2 ≤ 4`.

   * *Gemeinsamer Faktor `F(U, V)` (oder `g₁ = 0` bzw. `g₂ = 0`):* Erzwingt `w* = ℓ(A)² h*_Y` (`0 ≠ ℓ ∈ P₁`, `0 ≠ h* ∈ H ⊗ K_bar`), woraus `ℓ(A) h*_Y ∈ W_{p*}` und `(a₁ + p₁*) ℓ(a₁, a₂) h* = 0` folgen — Widerspruch zu `K35` (Grad 2).
     Folglich gelten **`N_2 ∈ {1, 2, 3, 4}`** und **`N_1 = 17 − 2N_2 ≥ 9`**.

### 3.3 Zahlenprüfung von `trial=6` (`GF(64)`, Standardbibliothek)

Ansatz: `a = (1, x, y)`, `b = M₀·a = (x, y, 1)` (Eigenwerte von `M₀` in `GF(64)`: `μ ∈ {1, 58, 59}`) an den 10 Punkten `[(1, 23), (5, 60), (7, 25), (8, 6), (9, 7), (14, 6), (34, 45), (38, 63), (42, 45), (50, 37)]`.

```
# 1. Konsistenz der neuen Restfall-Relationen auf trial=6:
rk(M17) = 10, rk(L17) = 9, rk(N17) = 10
dim(J0) = 2, dim(J0 * P1) in V17 = 6 (vs dim ker(M17) = 7)
dim(L(J0*P1)) = 6, dim(J0*P1 cap W_even) = 0
L(J_0) <= J|_Omega ? True
u_0: rk(J_O)=7, rk(J_O + L(w_u))=8, rk(J_O + b0*L(u))=8, rk(J_O + sum)=7
u_1: rk(J_O)=7, rk(J_O + L(w_u))=8, rk(J_O + b0*L(u))=8, rk(J_O + sum)=7
dim(J|_Omega + v(J)|_Omega) = 10, b0*pi(J)|_Omega <= J|_Omega + v(J)|_Omega ? True
dim(ker M cap ker L) = 1 (erzeugt durch A1^2*h0 + A2^2*h11 + h22)
dim(ker M cap ker N) = 0, dim(ker L cap ker N) = 1, dim(ker M cap ker L cap ker N) = 0

# 2. Pruefung der Faserschranke: N_2 = 1, N_1 = 15 mit W_{p*} cap W_even != 0 (GF(64)):
rk(E_Y) = 17 (erwartet 17)
w*_Y = [47, 31, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
Supported ONLY on p* (rows 0,1): True
Min rk(h*P2) on sample h in H: 6

# 3. Vollstaendige Pruefung aller 4096 Paare (t, s) in GF(64)^2 fuer [L + t*M ; N + s*M] auf trial=6:
Rank counts (t==0, rk): [((False, 7), 3), ((False, 8), 183), ((False, 10), 3846), ((True, 7), 3), ((True, 9), 61)]
#    Alle 186 Treffer mit t != 0 liegen exakt auf den 3 Linien s = mu*t + mu^2 (mu in {1, 58, 59}).

# 4. Rang von M + lam*L + lam^2*N fuer alle 64 lam in GF(64) und Aufspann auf Linie mu = 1:
rk(M + lam L + lam^2 N) = 8: count=3, sample=[1, 58, 59]
rk(M + lam L + lam^2 N) = 10: count=61, sample=[0, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lam=1:  dim K_lam = 9, dim M(K_lam) = 7
lam=58: dim K_lam = 9, dim M(K_lam) = 7
lam=59: dim K_lam = 9, dim M(K_lam) = 7
dim span_{t in 2..7} (ker(L+tM) cap ker(N+(t+1)M)) = 6

```

* *Was diese Zahlenbeispiele zeigen:* Test 1 zeigt, dass die rein `Ω`-seitigen Folgen aus 3.1 `trial=6` nicht widerlegen. Test 2 zeigt, dass `N_2 = 1, N_1 = 15` mit `W_{p*} ∩ W_even ≠ 0` auf `Y` allein realisierbar ist. Test 3 & 4 zeigen für `trial=6` über `GF(64)`, dass alle 1-dim Fasern auf den drei Spektrallinien `s = μ t + μ²` (`μ ∈ {1, 58, 59}`) liegen müssen (über `GF(2^{2k+1})` bliebe nur `μ = 1`, **Skizze**).

* *Was sie NICHT zeigen:* Sie schließen `trial=6` bei `N_2 ∈ {1, 2, 3, 4}` über `GF(64)` nicht endgültig aus und liefern keinen allgemeinen Satz für `dim(K′|_Ω) = 9`.

## Schritt 4 – Ergebnis und Gleichungsliste des Restfalls

**Ergebnis:** `(V1)` ist nicht allgemein hergeleitet, sondern auf einen einzigen **Restfall der Kodimension 1** reduziert (**Hergeleitet**): Da `H_{K′} = J` (`dim = 9`) und `r₀ ∈ {7, 8}` gelten, folgt `(V1)` bei `r₀ = 8` zwingend und kann ausschließlich bei `r₀ = 7` (`dim J₀ = 2`), `K′_good = J + v(J)` (`dim = 16`) und `Φ_bar ≠ 0` scheitern.

Damit zerfällt Fall A für `⟨3,2,9⟩` in Charakteristik 2 in zwei vollständig beschriebene Endkonfigurationen (**Hergeleitet**):

* **Zweig 1 (`(V1)` gilt):** Es gelten `(D)` und die endliche Suchfrage `(S1)–(S10)` aus `gemini-15-char2-m9-v1-v2.md`.

* **Zweig 2 (`(V1)` scheitert):** Exakt die Gleichungsliste `(R1)–(R9)` unten.

### Gleichungsliste `(R1)–(R9)` der Restkonfiguration — **Hergeleitet**

* **(R1) Grundraum `W`, Faserzerlegung und `H ⊗ P₂ → W`:**
  `W = K′|_Y = ⊕_{p ∈ P_Y} W_p` (`dim W = 17`), `d_p := dim W_p ∈ {1, 2}`, `Σ d_p = 17` (`9 ≤ |P_Y| ≤ 17`), `A_i|_{W_p} = p_i·id`; `ev₂_Y : H ⊗ P₂ → W` surjektiv mit 1-dim Kern `⟨h₀ ⊗ 1 + h₁₁ ⊗ X² + h₂₂ ⊗ Y²⟩`; `K₁(H) = 0`, `H_Y·P₁ = J|_Y` (`dim = 9`), `H_{K′} = J` (`dim = 9`), `K35` (Grad 2): `dim(h_Y·P₂) = 6` für `0 ≠ h ∈ H`.

* **(R2) `Ω`-Daten und `Sym³`-Vollrang:**
  `(c₁(ω), c₂(ω)) ≠ (0, 0)`, `λ(ω) ≠ 0`, `Δ(ω) = a₁(ω)c₂(ω) + a₂(ω)c₁(ω)`, `h₁₁|_Ω = λ c₂²`, `h₂₂|_Ω = λ c₁²`, `h₀|_Ω = λ Δ²`, `rk(Sym³(c₂, c₁, Δ)) = 10`.

* **(R3) Auswertungen `M, L, N` und Blockoperatoren `T, S₀`:**
  `M(f(A)h_Y) = f(a^Ω)h_Ω`, `L(f(A)h_Y) = (D_c f)(a^Ω)h_Ω`, `N(f(A)h_Y) = F(b₀^Ω, b₁^Ω, b₂^Ω)h_Ω`; `L = M ∘ T`, `N = M ∘ S₀`, `(M + μ L + μ² N)(f(A)h_Y) = F(a^Ω + μ b^Ω)h_Ω`; `rk(L) = 9`, `ker(L) = W_even` (`dim = 8`), `rk(M) ∈ {9, 10}`, `dim V_Y = 17 − rk(M) ∈ {7, 8}`.

* **(R4) Exakte Restfall-Dimensionen (`dim J₀ = 2`, `r₀ = 7`):**
  `dim J₀ = 2` (`J₀ = (H_Y·P₁) ∩ ker M`), `dim(J|_Ω) = 7`, `dim(J₀·P₁) = 6 ⊆ ker M`, **`π(J)|_Ω ⊆ J|_Ω`** (`{b₀^Ω, b₁^Ω, b₂^Ω}·H|_Ω ⊆ {1, a₁^Ω, a₂^Ω}·H|_Ω`).

* **(R5) Invarianz- und Reduktionsgleichungen:**
  `T(J₀) ⊆ H_Y·P₁` (`(H_Y·P₁) ∩ T(H_Y·P₁) = T(J₀)`, `dim = 2`), `S₀(H_Y·P₁) ⊆ H_Y·P₁ + T(H_Y·P₁)` (`b₀π(J) ⊆ J + v(J)`), und **`(S₀ + T²)(J₀) ⊆ H_Y·P₁`** (da für `u ∈ J₀` gilt `ρ(b₀π(u) + v(v(u))) = π(u)|_Ω + v(u)|_Ω = 0 ⇒ b₀π(u) + v(v(u)) ∈ ker ρ = J`).

* **(R6) Hyperebene `W_good` (`dim = 16`) und Scheitern von `(V1)`:**
  `W_good := H_Y·P₁ + T(H_Y·P₁)` hat Dimension `16`; `c₂^Ω δ₁(u) + c₁^Ω δ₂(u) = 0` für alle `u ∈ W_good` (mit `δ_i(u) = M(A_i u) + a_i^Ω M(u)`); für `x_* ∈ W \ W_good` gilt **`c₂^Ω δ₁(x_*) + c₁^Ω δ₂(x_*) ≠ 0`** (`K′_good = J + v(J)`, `im(ρ) = J|_Ω`).

* **(R7) Blockdiagonalität `(V2)` und Faser-Kopplung `M ↔ L ↔ N`:**
  `[T, A_i] = [S₀, A_i] = 0` (`T(W_p) ⊆ W_p`, `S₀(W_p) ⊆ W_p`); `M|_{W_p}` injektiv, `L|_{W_p} = M|_{W_p} ∘ T_p` mit **`T_p ≠ 0`**, `N|_{W_p} = M|_{W_p} ∘ S_{0,p}`; auf jeder 1-dim Faser `W_p = ⟨e_p⟩` (`t_p = β₁ + β₂ ≠ 0`, `s_p = β₁β₂`): `(L + t_p M)(e_p) = 0`, `(N + s_p M)(e_p) = 0`, `(M + β_i⁻¹ L + β_i⁻² N)(e_p) = 0` (`β_i ≠ 0`).

* **(R8) Aufspaltung nach `rk(M)`:**

  * **R8a (`rk(M) = 10`, `dim V_Y = 7`):** `dim ker(T) ≥ 1`, **`N_2 ∈ {1, 2, 3, 4}`**, **`N_1 = 17 − 2N_2 ≥ 9`**, und es existiert eine 2-dim Faser `p*` mit `0 ≠ w* ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even`.

  * **R8b (`rk(M) = 9`, `dim V_Y = 8`):** **`im(M) = im(L) = λ·(Sym³(c₁, c₂, Δ) \ {c₁c₂Δ})`** und `im(N) ⊆ im(L)` (Verschwinden der `λ c₁c₂Δ`-Koordinate für alle `f(a^Ω)h_Ω` und `F(b^Ω)h_Ω`).

* **(R9) Faserhebung von `b₀|_Y` und vierte Brent-Gleichung:**
  Auf jeder Faser `p ∈ P_Y` existieren `W_p ↪ K(z)^{2d_p}` und `b₀|_{Y_p} ∈ K(z)^{2d_p}` mit `K(z)^{2d_p} = W_p ⊕ b₀|_{Y_p}W_p` und `b₀|_{Y_p}² w = S_{0,p}(w) + b₀|_{Y_p} T_p(w)`; für alle `j ∈ J` und `i ∈ {0, 1, 2}` gilt `b_i π(j) ∈ K′`.

## Zusammenfassung (Hergeleitet / Skizze / Offen)

**Hergeleitet** wurden in diesem Folgeauftrag die charakteristikfreie Gleichheit `H_{K′} = J` (`dim = 9`) über die surjektive Koszul-Abbildung `J³ → Syz(K′)` und die eindeutige quadratische Relation `R ∈ K₂(H)` (Schritt 1); die exakte Äquivalenz `(V1) ⇔ dim im(ρ) = 8 ⇔ dim(K′_good / K′_bek) = 8 − r₀` (Schritt 2); die Injektivität von `ev₁ : J₀³ → V_Y` mit der universellen unteren Schranke `dim(J|_Ω + π(J)|_Ω) ≥ dim(J|_Ω) ≥ 7` (`dim J₀ ∈ {1, 2}`), die Injektivität von `M|_{W_p}`, die dritte Auswertungsabbildung `N = M ∘ S₀` samt Büschelidentität `(M + μ L + μ² N)(f(A)h_Y) = F(a^Ω + μ b^Ω)h_Ω`, die Faserschranke `rk(M) = 10 ⇒ N_2 ∈ {1, 2, 3, 4}, N_1 ≥ 9`, die Relation `(S₀ + T²)(J₀) ⊆ H_Y·P₁`, die vollständige `GF(64)`-Spektralanalyse von `trial=6` (Schritt 3) sowie die komplette Gleichungsliste `(R1)–(R9)` der einzigen verbleibenden Konfiguration, in der `(V1)` scheitern kann (Schritt 4). Als **Skizze** stehen der mögliche Ausschluss von `trial=6` über `GF(2^{2k+1})` über die einzelne Spektrallinie `μ = 1` sowie der Hinweis auf die numerischen Filter über `(R7)`/`(R8)`. **Offen** bleiben, ob `r₀ = 7` (das System `(R1)–(R9)`, insbesondere R8b mit `rk(M) = 9` sowie R8a bei `N_2 ∈ {1, 2, 3, 4}` über Körpern mit dritten Einheitswurzeln) überhaupt lösbar ist oder durch globale Kommutativität `[A₁, A₂] = 0` ausgeschlossen wird, und — falls `(V1)` überall gilt — ob die endliche Suchfrage `(S1)–(S10)` aus Zweig 1 eine Lösung in Charakteristik 2 besitzt.