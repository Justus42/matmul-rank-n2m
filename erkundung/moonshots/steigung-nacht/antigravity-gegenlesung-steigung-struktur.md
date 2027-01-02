Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Strukturaussagen aus Dots Nacht zur binären Steigung

Auftragsnummer: `antigravity-gegenlesung-steigung-struktur`.
Lesestand: `main` bei `a2c4311`. Keine Subagenten, keine Fremdmodelle.
Gegengelesene Dateien: Berichte und Prüfprogramme zu VIII, IX, X, XI, XIV §§2–4, XV §§1–2 sowie dem Methodenpilot §§2–4 unter `erkundung/moonshots/steigung-nacht/`, ergänzt um punktuelles Nachsehen in XIII (`chatgpt-steigung-kubikgraph.md` §§2–3) und die Bezugsdateien zur straffen Seite des Sechzehner-Satzes (`erkundung/moonshots/claude/opus-sechzehner-*.md`, `erkundung/weg-siebzig.md`). Die Zahlenkette (I, III, VII) ist nicht Gegenstand.

---

## Teil 1: Urteil zuerst und vollständig

**Gesamtbild.** Alle sechs untersuchten Strukturbündel tragen im mathematischen Kern. Keine der benannten Aussagen trägt **nicht**. Mehrere Punkte brauchen jedoch eine **Präzisierung** — teils wegen einer unsauberen Charakteristik-2-Notation (`Sym²(V)` vs. symmetrische Tensoren `Γ²(V)`), teils wegen eines kleinen Begründungssprungs in der Prosa, teils wegen einer stillschweigend nötigen Körpererweiterung über `F₄` hinaus, teils wegen übernommener Eingänge (Straffheitsdefinition, Fables Einsetzlemma, W2, XIII-Graphform) oder wegen kleiner Lücken in den Prüf-Assertions.

### Kurzübersicht

| Nr. | Quelle | Aussage | Urteil |
|---|---|---|---|
| 1a | VIII | Satz SQ (Quadrate wirken durch null) | **trägt** |
| 1b | VIII | Hilbertfunktion `(m, m + κ, n)`, `M_d = 0` für `d ≥ 3` | **trägt** |
| 1c | VIII | Injektionen `(N)`, voller Zeilenspann `3n`, Surjektivität `X → V ⊗ H*` und `V₀ → Sym²(V) ⊗ H*` | **trägt mit Präzisierung** |
| 1d | VIII | `(S)`, `(C)`, `(E)`, Restpreis `(R)` samt Folgerungen und Gleichheitsrest §5 | **trägt** |
| 2a | IX | Satz FA (sechs kommutierende Idempotente, 42 Moden, `a = 0`) samt defektrobuster Fassung `a ≤ 403275 Δ` | **trägt mit Präzisierung** |
| 2b | IX | Korollar D0 (kein straffes Verfahren mit `k > 0` und `D_R = 0`) | **trägt mit Präzisierung** |
| 2c | IX | Satz T3 (`M'_j = 0` für `j ≥ 3` nach Transposition) | **trägt** |
| 3a | X | Hilbertformel `(HG)` | **trägt** |
| 3b | X | Syzygienpreis `(GP)` `e ≥ δ − a + g₂ + σ₁ − τ` | **trägt mit Präzisierung** |
| 3c | X | Schranke `(Pstraff)` `m ≥ 10k + 2e + 2l + s + g₂` (samt `(A0)`, `(Pgen)`, `(PGP)`) | **trägt mit Präzisierung** |
| 4a | XI | Spur-null-Fluss (`sl₃(F₂) ⊗ Λ⁰ → X`, Quotient `Q = Mat₃ ⊕ F₂`) | **trägt** |
| 4b | XI | Direktheit `(B)` `Σ n ⊗ K_n` (samt `(AP)`, `(NP)`) | **trägt** |
| 4c | XI | Farbpreis `(FP)` `36λ₀ ≤ 5L₀ᶜ` | **trägt** |
| 4d | XI | Zeile `(NEU)` `41m ≥ 414k + 176l + 93s + 93g₂` (samt `(FPG)`) | **trägt mit Präzisierung** |
| 5a | XIV §§2–4 | Zweifarbenpreis `(S2)` und `(SR)` | **trägt mit Präzisierung** |
| 5b | XIV §§2–4 | Lokalisierung `(NL)` | **trägt** |
| 5c | XIV §§2–4 | Reduziertes Pencil `(PZ)` samt `(3P)` und `(GP)` | **trägt mit Präzisierung** |
| 5d | XV §§1–2 | Formel `(PC)` | **trägt** |
| 5e | XV §§1–2 | Direktheit `(PD)` (und `(PL)`) | **trägt** |
| 6a | Methodenpilot §2 | Körpertransport `KT` | **trägt** |
| 6b | Methodenpilot §3 | Teilalgorithmus `TA` | **trägt** |
| 6c | Methodenpilot §3 | Stabilität `ST` (`ST1`, `ST2`, `End`) | **trägt mit Präzisierung** |
| 6d | Methodenpilot §4 | Dualität `DH` | **trägt** |

---

### 1. VIII `chatgpt-steigung-hilbert-modul.md`

**Konventionskontrolle.** In `chatgpt-steigung-hilbert-modul/check.py` lautet die Brent-Gleichung `Σ_t a_t ⊗ b_t ⊗ c_t = tar` mit `a_t = (p_t, q_t) ∈ F₂^{3×2}` und `b_t = (b_{t,0}, b_{t,1}) ∈ F₂^{2×m}`. In `hilbert_general2.py` (Z. 12) werden `x = b >> m = b_{t,1}` und `y = b & ((1<<m)−1) = b_{t,0}` gesetzt — die in §1 erwähnte Vertauschung der rechten Zeilen. Damit lauten die Brent-Identitäten:
- `Σ_t (p_t ⊗ x_t) ⊗ c_t = 0`, `Σ_t (q_t ⊗ y_t) ⊗ c_t = 0`,
- `Σ_t (p_t ⊗ y_t) ⊗ c_t = Id_{V⊗X}`, `Σ_t (q_t ⊗ x_t) ⊗ c_t = Id_{V⊗X}`,
- und durch Addition in Charakteristik 2 `Σ_t (p_t + q_t) ⊗ (x_t + y_t) ⊗ c_t = 0`.

(Gegenprobe an `s0.json`: `rank(px) = 11`, `rank(qy) = 11`, `rank(px + qy) = 22`, `rank(V₀) = 31`, `rank(c) = 48`.) Damit trägt auch die Re-Herleitung der Klassensurjektivität `V₀ + span{p_t ⊗ y_t : t ∈ Ω} = V ⊗ X` vollständig ohne Minimalität oder Straffheit: An jeder Y-Stelle liegt `p_t ⊗ y_t` schon in `V₀` (für `p_t = 0` ist es `0`, für `p_t = q_t` ist es `q_t ⊗ y_t ∈ V₀`, für `q_t = 0` ist es `p_t ⊗ x_t + p_t ⊗ (x_t + y_t) ∈ V₀`).

**1a. Satz SQ — trägt.**
Ein Funktional `T ∈ M₂*` entspricht einer linearen Familie symmetrischer Bilinearformen `x ↦ B_x` auf `V` (`B_x(p, q) = T_x(pq)`). Aus `T ∈ (V · V₀)⊥` folgt `B_R(v, P) = 0` für alle `v ∈ V` und jeden Pfad `P ⊗ R ∈ V₀`. An jeder Ω-Stelle liefert das `B_x(v, p) = 0`, `B_y(v, q) = 0` und `B_{x+y}(v, p+q) = 0`, also `B_x(v, q) = B_y(v, p)`. Einsetzen von `v = p` gibt `B_y(p, p) = B_x(p, q) = B_x(q, p) = 0`. In Charakteristik 2 ist `P ↦ B_x(P, P) = P^T T_x P = Σ_i P_i (T_x)_{ii}` linear in `P` (wegen `(p+q)² = p² + q²`), definiert also ein Funktional `d_T ∈ (V ⊗ X)*`, das alle Pfade und alle Ω-Klassenvertreter `p_t ⊗ y_t` annihiliert. Per Surjektivität folgt `d_T = 0`, also `v² ⊗ x = 0` in `M₂` und damit auf ganz `M`. Außerdem ist `S(V)/(x_i²)` über `F₂` tatsächlich isomorph zur Außenalgebra `Λ(V)` (alle `(Σ v_i x_i)² = Σ v_i² x_i² = 0`, und Vorzeichen entfallen).

**1b. Hilbertfunktion `(m, m + κ, n)` und `M_d = 0` für `d ≥ 3` — trägt.**
Für `N = 3` sind symmetrische 3×3-Matrizen mit nulliger Diagonale alternierend und bijektiv durch `G(x) ∈ V` mittels `B_x(v, w) = det(G(x), v, w)` parametrisiert. `B_R(v, P) = 0 ∀v` ist äquivalent zu `G(R) ∈ F₂ P`. An einer Ω-Stelle erzwingt die lineare Unabhängigkeit von `p, q` denselben Skalar `h_t ∈ F₂` für `p, q, p+q`. Jede Klasse `c_t` wird von zwei unabhängigen Richtungen `p_t, q_t` getötet; in `Λ(F₂³/(p_t, q_t)) = Λ(F₂¹)` verschwinden alle Grade `≥ 2`. Da die `c_t` den Teil `M_{≥1}` erzeugen, folgt `M_d = 0` für `d ≥ 3`. `dim M₀ = m`, `dim M₁ = 3m − dim V₀ = m + κ`, `dim M₂ = dim M₂* = n`.

**1c. Injektionen `(N)`, Zeilenspann `3n` und Surjektivitäten — trägt mit Präzisierung.**
- Die Injektivität von `G ↦ (h_t)_{t∈Ω}` trägt (über `P ⊗ x ↦ P × G(x)`).
- `(N)` `dim Σ n_i H = 3n` trägt vollständig in Charakteristik 2: `Σ_i n_i h_i = 0` erzwingt das Verschwinden von `P ⊗ x ↦ Σ_i det(e_i, P, G_i(x))` auf ganz `V ⊗ X`, also Symmetrie der 3×3-Matrix `M(x)` mit Zeilen `G_i(x)`. An `x = R_t(p_t)` und `y = R_t(q_t)` sind `h_vec ⊗ p_t^T` und `h_vec ⊗ q_t^T` symmetrisch; in Charakteristik 2 gilt `u v^T` symmetrisch genau dann, wenn `u = 0`, `v = 0` oder `u = v` (über `F₂`). Daher `h_vec ∈ F₂ p_t ∩ F₂ q_t = 0`.
- Der volle gemeinsame Zeilenspann `3n` trägt ebenfalls: `Σ_i e_i · G_i = 0` erzwingt `h_vec · p_t = h_vec · q_t = 0`, also `h_vec ∈ F₂ n_t`, also `n_j h_i + n_i h_j = 0` für alle `i ≠ j`; wegen der direkten Summe `Σ n_l H` aus `(N)` (mit drittem Koeffizient `0`) folgt `h_i = 0`. Daraus folgt sofort die Surjektivität von `X → V ⊗ H*`.
- **Präzisierung 1 (Charakteristik-2-Notation):** In §3.2 steht `Sym²(V)` für den **Quotienten** `S²(V)` (Kern von `V ⊗ V₀ → S²(V) ⊗ X` ist `Λ²V ⊗ X`), in §3.1 und §4 dagegen für den **Unterraum symmetrischer Tensoren** `Γ²(V) ⊂ V ⊗ V` mit Basis `{e_i ⊗ e_i, e_i ⊗ e_j + e_j ⊗ e_i}`, in dem `(p+q) ⊗ (p+q) = p ⊗ p + q ⊗ q + (p ⊗ q + q ⊗ p)` gilt und die sieben `P ⊗ P` tatsächlich einen 6D-Raum mit einziger Relation `Σ P ⊗ P = 0` aufspannen. In Charakteristik 2 sind `S²(V)` und `Γ²(V)` dual, nicht isomorph als `GL(V)`-Moduln; die beiden Bezeichnungen müssen getrennt werden.
- **Präzisierung 2 (Prosaschluss in §3.1, Z. 94):** Der Satz „voller Normalenspann würde dann `V ⊗ im F` im Raum symmetrischer Matrizen einschließen, was nur im Nullfall möglich ist“ trifft so nicht den Grund (für `F(h_t) = λ_t n_t` wäre `F(h_t) ⊗ n_t = λ_t n_t n_t^T` symmetrisch). Der korrekte Schluss folgt aber sofort und kürzer aus `(N)`: Ein Funktional `Φ ∈ (Γ²(V))* ⊗ H` mit diagonalem Teil `d = (d₁, d₂, d₃) ∈ H³` und Nebendiagonalteil `s ∈ H³`, das alle Ω-Pfade annihiliert, erfüllt `Σ n_k s_k = 0` (also `s = 0` nach `(N)`) und `d(h_t) ⊥ p_t, q_t`, also `d(h_t) ∈ F₂ n_t`, also `n_j d_i + n_i d_j = 0` (also `d = 0` nach `(N)`). Die Surjektivität `V₀ → Γ²(V) ⊗ H*` gilt somit uneingeschränkt.

**1d. `(S)`, `(C)`, `(E)`, Restpreis `(R)` und Gleichheitsrest §5 — trägt.**
- `(S)` `n = 3κ + e`: Die Sequenz `0 → E → V ⊗ V₀ → S²(V) ⊗ X → M₂ → 0` ist exakt, weil in Charakteristik 2 das Bild von `Σ e_i ⊗ u_i` in `S²(V) ⊗ X` genau dann null ist, wenn alle Diagonaleinträge null und die Nebendiagonaleinträge symmetrisch sind — exakt `Λ²(V) ⊗ X`.
- `(U)` `dim U ≤ d_loc + 3d_nl`: Wählt man eine Basis von `D_loc = Σ_P P ⊗ Z_P` aus reinen Tensoren `P_j ⊗ u_j`, so spannen die `u_j` den `Z`-Spann von `D_loc` auf (Dimension `≤ d_loc`); jede weitere Basisrichtung von `D_R / D_loc` bringt höchstens `dim V = 3` neue `Z`-Koeffizienten.
- `(C)` `a ≥ z − dim U`: In `Z' = Z/U` ist die Hamming-Code-Zerlegung (`[7,4,3]`, Basis `{1, e₁, e₂, e₃}`) exakt; die vier Liniensummen nicht durch `P` haben über `F₂` Summe null (jedes `Q ≠ P` liegt auf genau zwei der vier Geraden), bestimmen `v_P(h) ∈ V ⊗ Z'` eindeutig. Vernichtet `α ∈ (Z')*` das Bild von `c`, erzwingt `(N)` `α ∘ v_P = 0`; die sechs Werte `α(f_Q(h))` auf `Q ≠ P` liegen dann im 3D-Kern der `K₄`-Knoteninzidenzmatrix, also `α(f_Q(h)) = l(h) · Q`. Wegen `Σ_{Q≠0} (l · Q) Q = 0` in `V` lässt sich die Sektionsspaltung so schieben, dass ein modifiziertes Funktional `β ∈ X*` (mit `β|_Z = α`) alle rechten Pfadwerte und damit alle Ω-Klassen in `id_V ⊗ β` annihiliert; Surjektivität gibt `β = 0`, also `α = 0`.
- `(E)` `e ≥ a − d_nl + e_D`: Sauber und lückenlos. Im Raum `V ⊗ V ⊗ V` ist `(Λ²V ⊗ V) ∩ (V ⊗ Γ²V)` in Dimension 3 eindimensional (vollständig symmetrisch mit Nullen bei wiederholtem Index, also `F₂ · ε_{ijl}`). Die Polarform von `f_P(h) = c_h + L_h P` hebt `c_h` weg und liefert explizit Elemente in `E`.
- `(R)` `m ≥ 11κ − d_loc − 10d_nl + 3e_D` sowie `m ≥ (67κ + e_D)/7`, `m ≥ 10κ + e_D` (bei `d_nl = 0`) und `D = 0 ⇒ m ≥ 11κ`: Alle Umformungen sind exakt (`m = 9κ + 3e + z`, `2z = d + κ`, `d ≤ 2m − 19κ`). Ebenso `κ = k + ε − σ₁`.
- **§5 (`D = 0, m = 11k` straff):** Alle Zahlen (`z = k/2`, also `k` gerade; `n = 7z`, `e = a = z`, `dim H_exc = 6z`, `dim K_N = o − 3n = 3z`, `dim H^{(P)} ≤ 2z`) stimmen. Für die Äquivalenz aus Z. 217–219 wurde zusätzlich direkt an den Daten von `equality_probe.py` nachgerechnet, dass der 18-dimensionale Kern `Ks` der Symmetriebedingung auf `Σ_P P ⊗ v_P(y_P)` exakt mit dem 18-dimensionalen Urbild `Kd` des 3D-Diagonalraums unter `Θ` übereinstimmt.
- **Prüfer-Abdeckung:** `hilbert_general2.py` prüft `e_i² ⊗ e_k ∈ B2`, `len(B3) = 10m`, `(N)`, Zeilenrang, `E`, `E_D`, `d_loc`, `d_nl`, `U` und `(R)` direkt über `F₂` an allen fünf Verfahren aus der Tabelle.

---

### 2. IX `chatgpt-steigung-fano-farbalgebra.md`

**2a. Satz FA (exact und defektrobust) — trägt mit Präzisierung.**
- **Präzisierung:** Dieselbe Notation-/Prosa-Präzisierung wie in VIII §3.1 bei Z. 26–30 (`Γ²(V)` statt `S²(V)`, Schluss auf `F = 0` direkt über `(N)` statt `V ⊗ im F ⊂ Sym`). Außerdem in §2.3 (Z. 97) sollte klarer stehen, warum `e ∈ E_Q` nur Eigenkomponenten mit fehlendem Punkt `Q` besitzt (ohne `E_Q`-Invarianz von `L_{c,i}` vorauszusetzen): Auf `E_Q` gilt `π_P^1 π_P^2 = 0` für alle `P ≠ Q`, und da `π_P^2(E_{≠P}) ⊂ E_{≠P}`, gilt `(I + L₁(P))(I + L₂(P)) e = 0` auf `E_Q`. Einsetzen der direkten spektralen Zerlegung `e = Σ_ℓ e_ℓ` erzwingt `(1 + ℓ₁(P))(1 + ℓ₂(P)) = 0` für alle `P ≠ Q` und jedes `ℓ` mit `e_ℓ ≠ 0`, also `ker(ℓ₁) ∩ ker(ℓ₂) = F₂ Q`.
- Alle übrigen Schritte der **exakten Fassung** tragen lückenlos:
  - Bei `Δ = 0` folgt `H_P = ⊕_c H_{P,c}` und `H_* = ⊕_c H_{*,c}` direkt aus der Direktheit der `S_c` und der einzigen Relation `Σ P² = 0`.
  - In §2.1 verschwindet `h_{t,Q}` automatisch, sobald `v_t · Q = 0`; daher spannt `{v_t ⊗ h_{t,Q}}` den vollen Raum `V* ⊗ E_Q` und erzwingt `B_Q^c = 0`. Die `K₄`-Interpolation liefert `π_P^c = I + L_c(P)` auf `E_{≠P}` und `Σ_c L_c(P) = 0` auf ganz `E`.
  - In §2.2 reicht für `[L_c(P), L_c(Q)] h_{t,E} = 0`, dass `h_{t,E}` Eigenvektor von `π_Q^c` (mit Skalar `0` oder `1`) ist und damit in `E_{≠P}` verbleibt. Alle sechs `L_{c,i}` (`c = 1, 2; i = 1, 2, 3`) sind paarweise kommutierende Idempotente über `F₂` und daher simultan diagonalisierbar (Eigenräume `ker(L)` und `im(L)`).
  - In §2.4 ist für `d ≠ c_ℓ(P)` die Komponente `r_d(s_{P,ℓ}(e)) = π_P^d(e)` eindeutig bestimmt; auf jeder Ω-Stelle haben alle beteiligten Moden `e_{t,ℓ} ≠ 0` am Punkt `P_{v_t, j}` dieselbe Farbe `j`. Die beiden Bipartitionen der vier Normalen `{v : v · Q = 1}` nach `ℓ_j` und `ℓ_{j'}` sind wegen Unabhängigkeit von `ℓ_j, ℓ_{j'}` transversal (4 Zellen), erzwingen also Konstanz von `r_d s_{P_{v,j}(ℓ), ℓ}` und damit einen festen Graphen `E → H_*`, im Widerspruch zu `(N)` falls `H_* ≠ 0`.
- Die **defektrobuste Fassung** `a ≤ 403275 Δ` (§4) trägt vollständig mit exakten Konstanten:
  - `Δ = Σ_P b_P + a − Σ_c a_c` mit `b_* ≤ b_P` liefert `Σ_P b_P ≤ (7/6)Δ` und `w ≤ Δ`, also `dim F ≤ 3 Σ b_P + 21w ≤ 24,5Δ ≤ 25Δ`.
  - `dim B ≤ 7 dim F̄ ≤ 175Δ`. Die vier Schritte aus §2.2 laufen sauber modulo `B`.
  - Die 64 geordneten quadratfreien Wörter in den sechs `L_{c,i}` schließen `B` invariant ab (`dim K ≤ 64 dim B ≤ 11200Δ`), und `K = ⊕_Q (K ∩ E_Q)` folgt aus der Direktheit der Bilder der `E_Q` in `E/K`.
  - `dim U_* ≤ 3(25 + 12 · 11200)Δ = 403275Δ`, und `H/(K ⊕ U_*)` erfüllt alle Voraussetzungen der abstrakten Fassung von FA (inklusive Invarianz unter `π_P^c`). Ebenso stimmt `κ ≤ 806555 d + 806550 ξ`.
- `colour_rigidity.py` bildet exakt diese Konstruktion nach (inklusive Gegenmodell für `H_*` ohne feste gemeinsame Farbzerlegung).

**2b. Korollar D0 — trägt mit Präzisierung.**
Der Schluss aus `FA` (`Δ = 0 ⇒ a = 0`) und VIII `(C)` (`U = 0 ⇒ z ≤ a = 0`, also `κ = 2z − d = 0`) ist lückenlos. **Präzisierung:** Die Eingänge `ξ = 0` und `κ = k` stammen aus dem übernommenen Straffheitsbegriff (Fables Wörterbuch und Bericht V, nicht hier neu hergeleitet). Für §3.1 (`d_nl ≤ a`) ist die sauberste Formulierung über das Urbild `W` von `D_R` in `⊕_P (P ⊗ X_P)`: `Σ P ⊗ r_P ∈ V ⊗ Z` erzwingt `h_P = h ∈ H_*`, und der Kern von `W → H_*` liegt in `⊕_P (P ⊗ Z_P)` und bildet surjektiv auf `D_loc` ab, also `d_nl ≤ a`. In §3.2 (`n ≤ 126 d`) gehen zusätzlich Fables Einsetzlemma (Ü, V) und die Randprüfung `m > 3` ein.

**2c. Satz T3 — trägt.**
`line_tables.py` prüft erschöpfend alle 84 ungeordneten Normalentripel (77 mit nicht allen gleich: voller Rang 8 in `L_s ⊗ L_t ⊗ L_u`; 7 mit allen gleich: Wert in `F₂ v`). Das dreistufige Bootstrapping über Brents Klassenlemma (zwei Ω-Argumente fix, dann eines, dann beliebige) benutzt nur die Alterniertheit von `T` (aus Satz SQ für die Transposition, VIII §6) und trägt ohne Minimalität oder Straffheit. (Stichprobe §5.2–5.3: Auch `(Rad)` `dim Z/Z₀ ≤ d_loc + 4d_nl` und die Faktorisationsdimension `n(n+1)/2` für Formen, die `Z` annihilieren, stimmen.)

---

### 3. X `chatgpt-steigung-gale-frobenius.md`

**3a. Hilbertformel `(HG)` — trägt.**
- `dim G₀ = 2o − w` (da `R_t(L_t)` den Raum `W` aufspannen, ist `A₀` injektiv).
- `dim G₁ = 3o − d_p` (Auswertung von `S₂(L_t)` an den drei projektiven Punkten ist über `F₂` ein Isomorphismus).
- Für `j ≥ 2` ist `ker(ev_t: S_{j+1}(L_t) → F₂³) = s t (s+t) · S_{j-2}(L_t)` (Dimension `j − 1`). Das Bild von `ev ∘ A_j` hat Rang `Σ w_P − a` für `j = 2` (einzige Relation `Σ P^{[2]} = 0`) und `Σ w_P` für `j ≥ 3` (die sieben nichtkonstanten quadratfreien Monome sind über `F₂³ \ {0}` linear unabhängig und auf Grad `j ≥ 3` homogenisierbar).
- **Frobenius-Trick `(FG)`:** Für `λ ∈ (ker C_Ω)⊥` existiert `F_λ: W → V*` mit `F_λ(D_Ω) = 0` und `p_t · F_λ(y_t) = q_t · F_λ(x_t) = λ_t`. Mit `F(v)(x) = v^{[Frob2]} · F_λ(x)` liefert die **Binarität** `p_t^{[2]} = p_t`, `q_t^{[2]} = q_t` in Charakteristik 2 exakt `A₂(F)_t(s, t) = (s² p_t + t² q_t) · (s F_λ(x_t) + t F_λ(y_t)) = λ_t s t (s + t)`. Multiplikation mit `S_{j-2}` an den `o − σ_Ω` Pivotstellen liefert `0 ≤ τ ≤ σ_Ω ≤ σ₁` und `dim G_j ∈ [L₀, L₀ + (j−1)σ_Ω]` für `j ≥ 3`.

**3b. Syzygienpreis `(GP)` `e ≥ δ − a + g₂ + σ₁ − τ` — trägt mit Präzisierung.**
Alle algebraischen Schritte sind exakt:
- `dim K₁ = 3w − d_p`, `ker(K₁ ⊗ S₁ → K₂)` hat in Charakteristik 2 exakt Dimension `n_Ω` (alternierende 3×3-Matrizen).
- `dim K₂ = 6w − 4o + dim G₂ = 6w − o − Σ w_P + a + τ` und `g₂ = dim K₂ − 3 dim K₁ + n_Ω ≥ 0` geben `(K2)` `n_Ω = 3w + o − 2d_p + δ − a − τ + g₂`.
- `n ≥ n_Ω + 3l − 2(dim V₀ − d_p)` (jeder Basisvektor von `V₀ / D_Ω` legt einem Transporter `G̃: X → V` höchstens `dim(V / F₂ P) = 2` lineare Gleichungen auf). Zusammen mit `n = 3κ + e`, `l = m − w`, `dim V₀ = 2m − κ` und `o = m + κ + σ₁` ergibt sich `(GP)`.
- **Präzisierung (Prüfer):** In `chatgpt-steigung-gale-frobenius/gale_formula.py` Z. 39 fehlt der Term `+ g2` in der Assertion (`assert e>=delta-a+sig1-tau`). `g2 >= 0` wird separat in Z. 38 geprüft. Alle fünf in `reference.txt` protokollierten Beispiele erfüllen auch die stärkere Ungleichung mit `+ g2` (`actual79`: `2 ≥ 2`; `gadget86`: `5 ≥ 5`; `nonminimal121`: `48 ≥ 47`; `exotic46`: `0 ≥ 0`; `counter77`: `24 ≥ 24`).

**3c. Schranke `(Pstraff)` `m ≥ 10k + 2e + 2l + s + g₂` (samt `(A0)`, `(Pgen)`, `(PGP)`) — trägt mit Präzisierung.**
- `(A0)` `a ≤ 3ξ + θ/(6−α)`: Die Relation `Σ_P P_i P ⊗ h = 0` über `F₂³ \ {0}` (Diagonalsumme `4 ≡ 0`, Nebendiagonalsumme `2 ≡ 0`) liefert auf `A⁰` (`codim ≤ 3ξ`) für jede Farbe und jedes `i` eine Hamming-Relation `P_i h_{P,c} = x₀ + L P`. Aus dem Verschwinden auf der Ebene `P_i = 0` folgt `x₀ = 0` und `h_{P,c} = c_{i,c}(h)` auf `P_i = 1`; Punkte mit zwei Einsen erzwingen Gleichheit aller drei `c_{i,c}`, also `V ⊗ A_c⁰ ⊂ D_c`. Fables Einsetzlemma liefert `(6−α) Σ dim A_c⁰ ≤ θ`.
- `(Pgen)` und `(PGP)`: Die Echelon-Schranke `δ_col − δ = Σ_P dim R_P ≤ (7/3)ξ` trägt über `2^{r_i} − 1 ≤ (7/3)r_i` für `r_i ∈ {1, 2, 3}` (die erstführenden Pivot-Tensoren `{P_{i,t} ⊗ u_{i,t}}` in `V ⊗ X²` sind linear unabhängig). Die Dimensionszählung `dim α₀(ker β₀) = d_p − w + β`, `dim U_full ≥ 2κ + σ₁ + 2l + s − β − ξ` und Orthogonalität von `U_full` zu `Σ n_i H` (Rang `3n` nach VIII `(N)`) liefern `(Pgen)` exakt; Einsetzen von `(GP)` gibt `(PGP)`.
- `(Pstraff)` folgt bei `κ = k`, `ξ = θ = σ₁ = τ = 0` und `a = 0` nach `(A0)`. Beim 79er: `16 = 10 + 4 + 2`. Auch §5.1 `κ = k − θ + ξ` und die daraus eingesetzte Zeile Z. 244 (`11/3 ξ`, `−(10 + 1/(6−α)) θ`) sind rechnerisch exakt.
- **Präzisierung:** `(A0)` und `(Pstraff)` hängen an übernommenen Eingängen: Fables Einsetzlemma (Ü, V, mit separater Prüfung `U′ = X` aus `r < αm`) sowie den Straffheitsidentitäten `ξ = θ = σ₁ = 0`, `κ = k`.

---

### 4. XI `chatgpt-steigung-fano-fluss.md`

**4a. Spur-null-Fluss — trägt.**
Die Inzidenzmatrix der Fano-Ebene (14 Knoten, 21 Kanten, zusammenhängend) hat über `F₂` Rang 13, also Flussdimension 8. Die 21 Spur-null-Matrizen `P nᵀ` (`P · n = 0`) erfüllen alle 14 Knotensummen und spannen `sl₃(F₂)` (Dimension 8) auf, weil der Annullator `Pᵀ A n = 0` genau `F₂ · I` ist. Die Formel `Q_F(v ⊗ P nᵀ) = (a nᵀ, ℓ(n) · a)` mit `a = v × P` und `ℓ(n) = (n₂n₃, n₁n₃, n₁n₂)` stimmt in Charakteristik 2 exakt (Koeffizient von `v₁` ist `n₁(P₂n₂ + P₃n₃) = n₁² P₁ = n₁ P₁` wegen `P · n = 0`). `rank Q_F = 10`, `dim D_F = 14`, `Σ_n C_n = (0, 1)` (einzig `n = (1,1,1)` hat `n₁n₂n₃ = 1`), und `(0, 1) ⊗ u ↦ C(u)`. In `canonical.py` vollständig gegengerechnet.

**4b. Direktheit `(B)` (und `(AP)`, `(NP)`) — trägt.**
Aus `Σ_n n ⊗ u_n = 0` (`u_n ∈ K_n`) folgt, dass `(0, 1) ⊗ (a · Σ_n ℓ(n) ⊗ u_n)` für alle `a ∈ V` im Kern der Klassenabbildung liegt (da `a` von `{v × P : P ∈ n⊥}` aufgespannt wird). Injektivität von `C` auf `Λ⁰` erzwingt `Σ_n ℓ(n) ⊗ u_n = 0`. Die sechs Koordinaten `(n, ℓ(n))` haben auf den sieben Punkten Rang 6 und nur die volle Summe als Relation; daher sind alle `u_n` gleich, und `∩ K_n = 0` erzwingt `u_n = 0`. Ebenso stimmen `dim R = 3k_Σ`, `R / (R ∩ (C_F ⊗ Λ⁰)) ≅ A = Σ_n n⊥ ⊗ K_n`, `2k_Σ − dim A ≤ σ₁` `(AP)` und `11λ₀ ≤ 2o + σ₁` `(NP)`.

**4c. Farbpreis `(FP)` `36λ₀ ≤ 5L₀ᶜ` — trägt.**
Der Beweis ist elementar und vollständig lückenfrei:
- `d_P: Λ⁰ → J_P` ist injektiv wegen `(B)` (die drei `n ∈ P⊥` summieren zu null).
- `E_{P,c}` erhält `J_P` dank der **farbgetrennten** Definition von `J_P` (und `Λ`).
- `im R_{P,c} ⊂ ker ρ_P` (Dimension `Δ_P`), also `codim W_c ≤ Δ`.
- Auf `W_c` liegt `s_n = Σ_{P∈n⊥} T_{P,c} u + u` in `K_n` und erfüllt `Σ_n n ⊗ s_n = 0`; `(B)` erzwingt `s_n = 0`, also `T_{P,c} u = (I + L_c(P)) u` auf `W_c`.
- Auf `W' = W₁ ∩ W₂ ∩ ⋂_{i=1}^3 L₂(e_i)⁻¹(W₁)` (`codim ≤ 5Δ`) gilt `T_{P,1} T_{P,2} u = (I + L₁(P))(I + L₂(P)) u = 0` für alle `P ≠ 0`. Summation über alle sieben `P ≠ 0` liefert `u = 0` **auch bei nichtkommutierenden Operatoren** `L₁(e_i), L₂(e_j)`, da die Skalare `P_i, P_i P_j ∈ F₂` zentral sind (`Σ 1 = 7 ≡ 1`, `Σ P_i = 4 ≡ 0`, `Σ P_i P_j ∈ {2, 4} ≡ 0`). Also `λ₀ ≤ 5Δ`, äquivalent `36λ₀ ≤ 5L₀ᶜ`.

**4d. Zeile `(NEU)` `41m ≥ 414k + 176l + 93s + 93g₂` (und `(FPG)`) — trägt mit Präzisierung.**
Alle Koeffizienten sind exakt:
- `L₀ᶜ = m + 4κ + 3σ₁ + 3l + s − δ − δ_c`, `λ ≥ L₀ᶜ − (2o − w)`, `λ₀ ≥ 2κ + 2l + s − δ − δ_c`.
- Einsetzen in `(FP)` gibt `(FPG)` `5m ≥ 52κ + 57l + 31s − 31δ − 31δ_c − 15σ₁`.
- `31 × (PGP-X) + 2 × (FPG)` (mit `δ ≤ e − g₂`) eliminiert `e` und ergibt exakt `41m ≥ 414k + 176l + 93s + 93g₂`.
- **Präzisierung:** `(NEU)` erbt die Eingänge von X (`κ = k`, `σ₁ = 0`, `δ_c = 0`, `a = 0` über Fables Einsetzlemma). `(FPG)` selbst ist davon unabhängig.

---

### 5. XIV `chatgpt-steigung-projektor-zweifarben.md` §§2–4 und XV `chatgpt-steigung-farbnullraum.md` §§1–2

**5a. Zweifarbenpreis `(S2)` und `(SR)` (XIV §2) — trägt mit Präzisierung.**
- `U S_i(z) = Σ (n_t × e_i) ⊗ B_t z_t = 0`, und `ker(Z³ → S(Z))` besteht aus `(n₁ f, n₂ f, n₃ f)` mit `n_i f ∈ Z`.
- **Präzisierung (Körpererweiterung):** Eine Linearkombination `d = Σ c_i n_i`, die auf allen sieben binären Normalen `n ∈ F₂³ \ {0}` ungleich null ist, existiert **nicht über `F₄`** (dort hat `c · n = 0` als 2 `F₂`-Gleichungen in 3 `F₂`-Unbekannten stets eine nichtnullige Lösung in `F₂³`). Man braucht mindestens `F₈` (etwa `c = (1, α, α²)`), bzw. `F₆₄` für `F₄`-Unterräume `Z_φ, Z_ψ`. Da Tensorieren mit einer Körpererweiterung alle Dimensionen erhält, trägt `dim S(Z) ≥ 2 dim Z` (Z. 48 nennt „nach Erweiterung“, sollte dies aber auch bei `Z_φ, Z_ψ` explizit von `F₄` trennen).
- `S(Z_α) ⊥ U_C^α`, `U_C^φ ∩ U_C^ψ = 0`, `dim U_C² = 2u` geben exakt `2q ≤ dim S(Z_φ) ≤ D`, `2 dim I ≤ D − u` `(S2)`, `τ_N ≥ 2q − (D−u)/2` und `codim_{K_B}(S(Z_φ) + S(Z_ψ)) ≤ 2Δ` `(SR)`.

**5b. Lokalisierung `(NL)` (XIV §3) — trägt.**
Über einer unendlichen Erweiterung (hier explizit genannt) nimmt `R = f/d` auf den sieben projektiv verschiedenen Normalen sieben verschiedene nichtnullige Werte an. `dim(Z ∩ R⁻¹ Z) ≥ q − h`, induktiv `dim Z_k ≥ q − kh` bis `k = 6`, und das Minimalpolynom von `R` (Grad `≤ 7`, konstantes Glied `≠ 0`) macht `Z_6` `R`-invariant und damit normalengruppen-zerlegt. Die Rückkehr nach `F₄` (bzw. `F₂`) erhält `dim Z_loc ≥ q − 6h`, da `Z_6 ⊂ (⊕_n (Z ∩ F₄^{Ω_n}))_F`. Mit `dim S(Z_loc) = 2 dim Z_loc` folgt `codim_{K_B} K_B^loc ≤ 2Δ + 13h_φ + 13h_ψ ≤ 28Δ` unabhängig von `m`.

**5c. Reduziertes Pencil `(PZ)` samt `(3P)` und `(GP)` (XIV §4) — trägt mit Präzisierung.**
- Die Substitution `y_t = λ_{c_t}(s, t) w_t` auf `Y` ist für jede nichtbinäre Farbe invertierbar und führt auf das binäre, von `(s, t)` unabhängige Pencil `Z(s, t) = ker(sA + tB)`.
- **Präzisierung 1:** `(PZ)` beschreibt die echten `Z_α` erst nach Einschränkung auf `K_N` (in Z. 105 vermerkt). Bei den drei binären Punkten `(1,0), (0,1), (1,1)` ist es eine Relaxation.
- **Präzisierung 2 (Eingänge in §4.2–4.3):** `(3P)` benutzt Fables `W2` (Unabhängigkeit der `Y_c`-Pfadtupel) und die Binarität `p_{t,i}² = p_{t,i}` beim Koppeln von `p_i z + P_i y ∈ T = im C*` mit Brents Gleichung `Σ_t (p_t ⊗ x_t) ⊗ C_t = 0`. Die Minor-Nullstellenrechnung `2b ≤ Σ r_c ≤ σ₃` trägt sauber über `F₄[s, t]`. `(GP)` `q_gen ≤ 2(D−u) + σ₃/2 + Δ − (3/2) Σ ρ_c^Y` übernimmt zusätzlich die Graphform aus XIII §2.3 (`D_Y`-Einschluss für `Π(w) ∈ V_Y`, `dim D_Y − t_Y ≤ 2(D−u) − Σ ρ_c^Y`), was nicht allein in XIV steht. Die Zahlen `Σ dim D_{Y,c} = v − u + (D−u) − Σ ρ_c^Y` stimmen exakt.
- In `defect.py` wird der generische Rang `q_gen` bis Grad `max(4, τ + 2)` aus `polyker(AK, BK, j)` bestimmt; für die geprüften Beispiele mit `τ ≤ 5` ist das ausreichend.

**5d. Formel `(PC)` (XV §1.1) — trägt.**
`U V = I_{6m}` und die Brent-Identitäten in der `J`-Konvention (`B_tᵀ J c` vertauscht die inneren Zeilen) liefern `V(F₂³ ⊗ (c ⊗ F₂^m)) ⊂ L_c`, also `F₂³ ⊗ (c ⊗ F₂^m) ⊂ S_c = U(L_c)`. Projektion entlang `J c` (Kern exakt `F₂³ ⊗ (c ⊗ F₂^m)`, da `cᵀ J c = 0` in Charakteristik 2) bildet `S_c` auf `D_c` ab. Also `dim S_c = 3m + dim D_c` und `dim(K_B ∩ L_c) = (r − |Y_c|) − (3m + dim D_c) = v − |Y_c| − dim D_c = σ_{3,c}`.

**5e. Direktheit `(PD)` und Lokalisierung `(PL)` (XV §§1.2–2) — trägt.**
Eine Relation `z₁ + z₂ + z₃ = 0` mit `z_c ∈ K_B ∩ L_c` erzwingt koordinatenweise auf `Ω` (aus `z₁ + z₃ = z₂ + z₃ = 0`) und auf `Y` (zwei aktive Farben) einen gemeinsamen Stellenvektor `z ∈ F₂^r`. Dann geben `U(z₁) = Σ z_t (p_t ⊗ B_t) = 0` und `U(z₂) = Σ z_t (q_t ⊗ B_t) = 0` zusammen eine Abhängigkeit `Σ z_t (A_t ⊗ B_t) = 0`; Unabhängigkeit der `A ⊗ B`-Produkte erzwingt `z = 0`. Damit `dim K_pure = σ₃` und `dim(K_B / K_pure) = ε − σ₃ = θ`. Bei `Δ = 0` liefert die Koordinateninvarianz der `L_c` zusammen mit XIV `(NL)` unmittelbar `(PL)` `σ₃ = Σ_{n,c} dim T_{n,c}`, und bei `Δ ≥ 0` beträgt der Schnittverlust höchstens `3 · 28Δ = 84Δ`. *(Nebenbemerkung zum Prüfer: In `pure_defect.py` Z. 46–49 testet der Negativcheck nur die abstrakte Relation `(z,0)+(0,z)+(z,z)=0`, kein dupliziertes Brent-Verfahren; die Aussage selbst ist klar.)*

---

### 6. Methodenpilot `chatgpt-methodenpilot-palettenstabilitaet.md` §§2–4

**6a. Körpertransport `KT` — trägt.**
Für endliche Erweiterung `[L : K] = d`: Ein `L`-Verfahren mit `A`-Faktoren in der `K`-rationalen Palette `P` liefert für `X ∈ K^{n×p}` und `Y ∈ K^{p×dm} ≅ L^{p×m}` je Term ein `A_t(X) ∈ K` mal `B_t(Ỹ) ∈ L`. Zerlegung von `B_t(Ỹ)` in eine `K`-Basis von `L` braucht exakt `d` bilineare `K`-Produkte mit demselben `A_t ∈ P`; die `C`-Rekombination ist `K`-linear. Also `R^P_K(dm) ≤ d R^P_L(m)` und `λ^P_L = λ^P_K`. Für beliebige (auch transzendente) Erweiterungen `L/K` bildet die Brent-Gleichung bei fixierter endlicher `A`-Liste aus `P^r` ein endliches Polynomsystem über `K`; existiert eine `L`-Lösung, ist das erzeugte Ideal in `K[b, c]` echt, liegt in einem maximalen Ideal `m`, und `K[b, c]/m` ist nach Zariski-Lemma eine endliche Erweiterung von `K` mit Lösung. Die Palettenbedingung ist wesentlich (in `descent.py` zutreffend gegengeprobt).

**6b. Teilalgorithmus `TA` — trägt.**
Für jedes `W ⊂ X` ist die Projektion `S̄ ⊂ G ⊗ (X/W)` zulässig mit `dim S̄ = dim S − dim I_W`, und jeder zulässige Unterraum `S_W ⊂ I_W = S ∩ (G ⊗ W)` liefert `R^P_K(dim W) + R^P_K(m − dim W) ≤ dim S_W + dim S̄ ≤ dim S`. Ein Morphismus `f: (X', S') → (X, S)` liefert über `S_W = (id_G ⊗ f)(S')` automatisch ein zulässiges Bild in `I_{im f}` — auch wenn `f` nilpotent ist oder `S_W` nicht komplementiert wird.

**6c. Stabilität `ST` (`ST1`, `ST2`, `End`) — trägt mit Präzisierung.**
- Ist `m` minimal mit `r = R^P_K(m) < μm`, gilt für alle `0 < dim W < m`: `dim I_W ≤ r − μ(m − dim W) < (r/m) dim W` (die Differenz ist `(m − dim W)(μ − r/m) > 0`).
- Mit `H = G/L₀` (`dim H = 9`) und `D = S/(L₀ ⊗ X)` (`dim D = r − 3m`) ist `dim(D ∩ (H ⊗ W)) = dim I_W − 3 dim W`, also `(ST2)` `dim(D ∩ (H ⊗ W)) < (dim D / m) dim W`. Ebenso gilt `(a ⊗ J) ∩ L₀ = 0` für alle `a ≠ 0`, also `dim H_a = 2`.
- **Präzisierung (Grundkörper bei `End(S) = K̄`):** Der Schluss `End(S) = K̄` gilt für ein breitenkleinstes Gegenbeispiel **über dem algebraisch abgeschlossenen Körper `K̄`** (dessen Existenz bei `λ^P_K < μ` durch `KT` gesichert ist). Basiswechsel `S ⊗ F̄₂` eines über `F₂` minimalen Gegenbeispiels muss über `F̄₂` nicht minimal bleiben (falls `End_{F₂}(S) = F_{2^d}` mit `d > 1`, zerfällt `X ⊗ F̄₂` in Eigenräume und verletzt `ST`). In §3.2 und §7.1 sollte das noch schärfer auseinandergehalten werden.

**6d. Dualität `DH` — trägt.**
Aus `(id_{K²} ⊗ f)(B_a^I) ⊂ B_a^J` entsteht eine nach Label `a` blockdiagonale Matrix `M: E_I → E_J` mit `J_B^J M = (id_G ⊗ f) J_B^I`. Rechtsmultiplikation mit `C_I^*` und Natürlichkeit `(id_G ⊗ f) L_I = L_J (id_{K³} ⊗ f)` geben `J_B^J M C_I^* = J_B^J C_J^* (id_{K³} ⊗ f)`. Injektivität von `J_B^J` (`A ⊗ B`-Unabhängigkeit in `J`) erlaubt Kürzen; Dualisieren liefert `(id_{K³} ⊗ f^*) C_J = C_I M^*`, wegen Blockdiagonalität von `M^*` also `(id_{K³} ⊗ f^*)(C_a^J) ⊂ C_a^I`. Die Umkehrung folgt symmetrisch aus der `A ⊗ C`-Unabhängigkeit in `I`. Ebenso folgt die beidseitige `Hom`-Orthogonalität gegen jedes kürzere beidseitig unabhängige Testverfahren (`rank(f) = m` würde `m_Test ≥ m` verlangen).

---

### Nutzen für die straffe Seite des Sechzehner-Satzes

Auf der straffen Seite des Sechzehner-Satzes (`k = 1`, `r = 5m − 1`, `m ≤ 15`, `θ = σ₁ = σ₂ = σ₃ = 0`, `κ = 1`; vgl. `erkundung/moonshots/claude/opus-sechzehner-schlupf.md`, `opus-sechzehner-keimpaare.md`, `opus-sechzehner-defekt.md`, `erkundung/weg-siebzig.md` B1–B3) ergibt sich folgendes Bild:

1. **XIV §§2–4 und XV §§1–2 nützen der straffen Seite nicht direkt.** Im straffen Fall gilt `ε = D + u = 0`, also `D = u = q = Δ = σ₃ = 0`; alle Aussagen dort werden trivial. Ihr Nutzen liegt auf der **nichtstraffen** Seite (`θ ≥ 1`, `opus-sechzehner-theta-karte.md`) und für die allgemeine Steigung.
2. **VIII + IX + X + XI liefern echte, aufzählungsfreie Einschränkungen für die straffe Seite (`k = 1, m ≤ 15`):**
   - Aus **VIII** gilt `n = 3 + e`, `z = m − 3n = m − 9 − 3e` und `d = 2z − 1 = 2m − 6e − 19 ≥ 0`. Daraus folgt ohne jede Aufzählung:
     - Für **`m ≤ 12`**: `2m − 19 ≤ 5`, also **`e = 0`**. Mit **X `(GP)`** (`e ≥ δ + g₂`, da `a = 0` nach `(A0)`) folgt **`δ = 0` und `g₂ = 0`** (sofortige Ω-Punktdirektheit ohne `P1/P2` aus `opus-sechzehner-schlupf.md`).
     - Für **`m = 10`**: zusammen mit **XI `(FPG)`** (`5m ≥ 52k`) ergibt `50 ≥ 52` einen direkten Widerspruch.
     - Für **`m = 13, 14, 15`**: `2m − 19 ≤ 11`, also **`e ≤ 1`** (`n ≤ 4`; für `e = 1` gilt `(n, z, d) = (4, 1, 1)` bei `m = 13`, `(4, 2, 3)` bei `m = 14`, `(4, 3, 5)` bei `m = 15`).
   - Für die **vier noch offenen Defektprofile bei `m = 15`** in `opus-sechzehner-schlupf.md` P3 (alle mit `e_tot = 1`, `b ∈ {1, 2}`, und damit `δ = 1` auf `Ω`): `e ≤ 1` aus VIII und `e ≥ δ + g₂ = 1 + g₂` aus X `(GP)` erzwingen **`e = 1`, `g₂ = 0`, `n = 4`, `z = 3`, `d = 5`** (und Gleichheit in X §3.1: `n = n_Ω + 3l − 2(dim V₀ − d_p)`). Alle quadratischen Gale-Kerngeneratoren in `K₂` stammen dann aus `S₁ K₁`. (Derselbe Schnitt `e = 1, g₂ = 0, n = 4` greift als unabhängige Kontrolle auch bei den in `opus-sechzehner-defekt.md` ausgeschlossenen `b = 1`-Profilen für `m = 13, 14`.)
   - **XI `(NEU)`** schließt im straffen Fall `m = 10` (`410 ≥ 414`) direkt aus, bleibt für `m = 11..15` aber oberhalb `414/41 ≈ 10,098` und schließt die offenen `m = 15`-Profile mit `λ₀ ≤ 2` und `L₀ᶜ ∈ {18, 19}` nicht (`36 · 2 = 72 ≤ 5 · 18 = 90`).
   - **IX Korollar D0** (`D_R ≠ 0`) gibt für `m = 13, e = 1` nichts Neues (dort ist ohnehin `d = 1`), schließt aber allgemein jeden straffen `k = 1`-Nullrest aus; **IX Satz FA** erklärt strukturell, warum die Ausrichtungsfrage im straffen Fall ohne Zusatzannahme fällt.
3. **Methodenpilot (`KT`, `ST`, `TA`, `DH`)** ist vor allem für die asymptotische Steigung und minimale Gegenbeispiele gegen `μ` gebaut, nicht speziell für die feste straffe `m = 15`-Tafel. Für `k = 1` liefert `ST` immerhin die Randbedingung `End_{F₂}(S) = F₂` (da `gcd(m, 5m − 1) = 1`).

---

## Teil 2: Was sich ergibt (vermutet)

1. **Straffer `m = 15`-Rest mit `n = 4, g₂ = 0` (`e = δ = 1`, `d = 5`).** Die Kombination aus VIII (`d = 2m − 6e − 19`), X (`e ≥ δ + g₂`) und `opus-sechzehner-schlupf.md` P3 schnürt alle vier offenen Defektprofile bei `m = 15` auf den extrem engen Gale-Rand `g₂ = 0` (`K₂ = S₁ K₁`) mit `n = 4` Transportern ein. Es ist **vermutet**, dass die explizite Beschreibung von `g₂ = 0` zusammen mit dem Fano-Fluss aus XI (für `λ₀ = 2` im `sl₃(F₂) ⊗ F₂²`-Raum) diese vier Profile ohne neue große Aufzählung weiter einengt oder ausschließt — insbesondere als Alternativkontrolle zu `opus-sechzehner-defekt.md` beim `m = 13`-Fall `(n, z, d) = (4, 1, 1)`.
2. **Verbesserte Schranke gegen `δ = 0, e = 0` im straffen Fall `m = 11, 12`.** Da VIII + X für straffes `k = 1` und `m ≤ 12` schon `e = δ = g₂ = 0` erzwingen, entfällt für die straffe Seite bis `m = 12` die ganze Defekttafel `P1/P2` aus `opus-sechzehner-schlupf.md`. Es ist **vermutet**, dass eine direkte Schranke an `d = 2m − 19` bzw. eine Kombination von XI `(FP)` mit der `n = 3`-Transporterstruktur aus VIII den Schritt von `m ≥ 11k` (`5m ≥ 52k`) auf `m ≥ 13k` auch ohne `(IH_m)`-Rückgriff auf `e_tot` leisten könnte.
3. **Nächster Hebel auf der allgemeinen Seite (`σ₃` vs. `ST2`/`DH`).** Da `KT` erlaubt, das binäre Palettenproblem über `F̄₂` (mit binärer `A`-Palette) zu untersuchen, und XIV/XV den Defekt `σ₃` exakt in den reinen Auffaltungskernen lokalisieren (bei `Δ = 0` normalgruppenlokal), ist es **vermutet**, dass die Kopplung von `ST2` (`dim(D ∩ (H ⊗ W)) < (dim D/m) dim W`) an die lokalen Dreifachschnitte `T_{n,c}` aus XV §2 der aussichtsreichste Weg zu einer quantitativen Schranke an `σ₃` ist — und nicht eine weitere Verschärfung der abstrakten lokalen Paarungsmodelle.
