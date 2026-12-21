Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-c12-nr7-nr8 · C₁₂ über F₂: Nr. 8 und Nr. 7 (Rang 3)

**Autor:** Antigravity (Gemini 4 Helium). **Auftrag:** [auftrag-antigravity-c12-nr7-nr8.md](auftrag-antigravity-c12-nr7-nr8.md) (Auftragsnummer `antigravity-c12-nr7-nr8`). **Lesestand:** `a8c97f5` (`main`). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.

**Belegarten.** *übernommen*: direkt aus den genannten Quelldateien zitiert. *hergeleitet*: eigene mathematische Herleitung in diesem Bericht. *nachgerechnet*: eigene Python-Prüfungen in [`antigravity-c12-nr7-nr8/`](antigravity-c12-nr7-nr8/) mit gespeicherten Ausgaben. Eine Kennzeichnung gilt bis zum nächsten Wechsel.

---

## Kurzübersicht

| Restfall | Ergebnis | Belegart |
|---|---|---|
| **Nr. 8** (`(11, 21), u = 1, (d_Ω, q_Ω) = (1, 1), f ∉ HP₂`) | **Fällt vollständig** über die `H₀ / 𝒟_rel / (T₄, T₅)`-Reduktion und Frobenius-Kürzung an `r₄ U_F`. Kein überlebendes `(r₄, Ziel)`-Paar (`0` von `9`). | hergeleitet (§1) und nachgerechnet ([`verify_nr8.py`](antigravity-c12-nr7-nr8/verify_nr8.py), [`verify_nr8.txt`](antigravity-c12-nr7-nr8/verify_nr8.txt)) |
| **Nr. 7, Rang 3** (`(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1), rk R = 3`) | **Stark eingeengt, nicht vollständig ausgeschlossen.** Unterfall I fällt wie Nr. 8; Unterfall II wird auf `r₄ = (a₀, a₁, 1)`, `κ = 1 + ζ` eingeengt (bei `P₀ ∈ {E′ = 0}` ist `k` binär, und `4` von `8` `(E′, r₄)`-Paaren fallen); Unterfall III bleibt mit benannter Relation offen. Abbruchregel greift; Ansatz in [`V-C12-nr7-rang3-h0-t5.md`](../../versuche/V-C12-nr7-rang3-h0-t5.md). | hergeleitet (§2) und nachgerechnet ([`verify_nr7_r3.py`](antigravity-c12-nr7-nr8/verify_nr7_r3.py), [`verify_nr7_r3.txt`](antigravity-c12-nr7-nr8/verify_nr7_r3.txt)) |

---

## 0. Übernommene Eingänge und Notation

**Übernommen.** Aus [`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md) §§0–3, [`antigravity-gegenlesung-c12-restfaelle.md`](antigravity-gegenlesung-c12-restfaelle.md) §§0, 4d, 5, [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §§1–3, [`opus-moonshot-c12.md`](opus-moonshot-c12.md) §§1, 3.2 und [`codex-astra-e11-c12-f2.md`](codex-astra-e11-c12-f2.md) §§1–3:

- `K` ist der bewegte Rahmenkörper über `F₂` (mit transzendentem Parameter `ζ` über `F₂`, sodass im globalen inneren Basiswechsel `B(1, 0) = (1, ζ)` gilt; vgl. Opus §1 (E4)). `W = F₂¹²` ist der rohe rechte Zeilenraum, `A = F₂³` der Außenraum.
- `|Y| = 43`, `|Ω| = 16`, Gesamtlänge `59`; `dim H = 4`, `k_H = 11` (eine bis auf Skalar eindeutige lineare `H`-Relation `R : K³ → K⁴` mit `R(a) · h = 0`), `dim J = 12`, `dim S = 23`, `dim S_Y = 22`, `S = ker Γ = J P₁`.
- `U = S ∩ K^Ω = ⟨U_F⟩` (`u = 1`) ist über `F₂` definiert (da `Γ` über `F₂` definiert ist), `U_F = Q_F(a) · h` mit `Q_F = R(X^[2])` (`K`-linear in `R`, ohne Quadrierung der `K`-Koeffizienten von `R`), und `U_F` hat keinen linearen Annullator (auch über `K̄`).
- `ℒ = ⟨U_F, f⟩`, `dim ℒ_Y = 1`, getragen an einem einzigen binären Fano-Punkt `P₀ ∈ PG(2, F₂)`.
- `K35a`: kein Nichtnullvektor in `J` hat einen linearen Annullator (auch über `K̄`).
- `Θ(r) = b · r` ist auf `T = {r ∈ J³ : a · r = 0}` injektiv. Insbesondere kann keine nichttriviale lineare `H`-Relation nur von `h ∈ H` mit `u(h) = w(h) = 0` getragen werden (wie Opus §1 (E5): `b_t = b₀ a_t` auf `Y`, `p(h) = b h` auf `Ω`).
- `S_Y = ⊕_P S_P` ist bei `d_Ω = 1` punktweise binär zerlegt mit Defekt `2 dim S_Y − |Y| = 44 − 43 = 1`: `21` gute Paare und genau **ein** Defektatom (entweder eine Einzelkoordinate oder eine Dreier-Summen-Null-Ebene) am Punkt `P₀`. Auf jedem guten Paar `(c, d)` gilt `Q_c(v) = ℓ_d(v) R`, `Q_d(v) = ℓ_c(v) R`; auf einem Dreier `(1, 2, 3)` mit `ℓ₁ + ℓ₂ + ℓ₃ = 0` gilt `Q₁ = Q₃ + ℓ₂ R`, `Q₂ = Q₃ + ℓ₁ R` (`R ∈ W` fest).
- Fehlertripel: `u(h) = a × p(h) + (a × b) h`, `w(h) = b × p(h)` mit `a · u(h) = 0`, `a · w(h) = b · u(h)`. Für `T : W → K³` mit `T(q) = a h` ist `a × T(q)` nach Brent in `S³`.

---

## 1. Ausschluss von Nr. 8 (`(11, 21), u = 1, (d_Ω, q_Ω) = (1, 1), f ∉ HP₂`)

### 1.1 Zusätzliche Eingänge und Normierung

**Übernommen** ([`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md) §3; Gegenlesung §5):
- `J = H P₁ ⊕ K g`, `D g = U_F`, `f = D′ g`, `D′ ∦ D`.
- `D` ist binär; `g` ist bis auf Skalar eine feste binäre Rechtsform `g₀ ∈ W*`.
- `g_Y` trägt auf genau zwei verschiedenen binären Punkten `{P₀, Q₁} ⊂ {D = 0}`, wobei `Q₁ = {D = D′ = 0}`.
- Auf `Ω` sind die binären quadratischen Polynome `D(A_t(v)) g₀(Q_t(v))` für alle `t ∈ supp(U)` gleich einer festen nichtquadratischen binären Form `u₀(v) = ℓ₁(v) ℓ₂(v)` (`ℓ₁ ≠ ℓ₂`) und außerhalb `supp(U)` gleich `0`. Beide Reihenfolgen `(ℓ₁, ℓ₂)` (Farbe 1) und `(ℓ₂, ℓ₁)` (Farbe 2) kommen in `supp(U)` vor.

**Hergeleitet (Normierung):**
1. Da `D` und `Q₁` binär sind und `D′(Q₁) = 0`, `D′ ∦ D`, lässt sich `D′` durch Verschieben von `f` um ein `K`-Vielfaches von `U_F = D g₀` und Skalieren **binär** wählen, ohne `ℒ = ⟨U_F, f⟩` oder `Q₁` zu ändern.
2. Per `GL₃(F₂)` auf den Außenkoordinaten setze `D = X₀`, `D′ = X₁`, `P₀ = (0, 1, 0) = e₁`, `Q₁ = (0, 0, 1) = e₂`, `Q₂ = (0, 1, 1)`.
3. Per `GL₂(F₂)` auf den inneren Koordinaten `v = (s, t)` setze `ℓ₁ = s`, `ℓ₂ = t`, also `u₀(s, t) = s t`. Auf `supp(U)` gilt somit:
   - **Farbe 1:** `X₀(A_t(v)) = s`, `g₀(Q_t(v)) = t`;
   - **Farbe 2:** `X₀(A_t(v)) = t`, `g₀(Q_t(v)) = s`.
   Ein `GL₂(F₂)`-Wechsel erhält die Transzendenz des Verhältnisses `ζ` von `v = B(1, 0) = (1, ζ)` (bis auf globalen Skalar) über `F₂`.
4. **Werte von `g₀` auf `Y`:** Auf allen `21` guten Paaren `(c, d)` an jedem Punkt `P ≠ Q₁` ist `g₀ = 0`: Für `P ∉ {P₀, Q₁}` gilt das direkt wegen `supp(g_Y) = {P₀, Q₁}`; für `P = P₀` gilt `f_Y = (X₁ g₀)_Y = g₀_Y` und `b₀ f_Y ∈ S_Y`, während auf einem guten Paar `(v, v)` mit `b_c ≠ b_d` nur `v = 0` diese Bedingung erfüllt. Am Defektatom bei `P₀`:
   - *Einzelkoordinate `t₀`:* `g₀(Q_{t₀}(v)) = m(v) ∈ F₂[s, t]_1 \ {0}` (da `f_Y ≠ 0`).
   - *Dreier `(t₁, t₂, t₃)` mit `ℓ₁ + ℓ₂ + ℓ₃ = 0`:* In physischer Normierung `a_t = ℓ_c(v)⁻¹ A_t(v) = P₀`, `q_t = ℓ_c(v) Q_c(v)` ist `s_c = ℓ_c(v) g₀(Q_c(v))`. Die `ℒ_Y`-Richtung ist proportional zu `b_d + b_e = det(v, w) ℓ_c(v) / (ℓ₁(v) ℓ₂(v) ℓ₃(v))`, also proportional zu `ℓ_c(v)`. Nach Kürzen von `ℓ_c(v)` sind `g₀(Q₁(v)) = g₀(Q₂(v)) = g₀(Q₃(v)) = m(v) ∈ F₂[s, t]_1 \ {0}` gleich, und aus `Q₁ = Q₃ + ℓ₂ R` folgt `g₀(R) = 0`.
   (Die Identität `b_d + b_e = det(v, w) ℓ_c(v) / (ℓ₁ ℓ₂ ℓ₃)` ist in [`verify_nr8.py`](antigravity-c12-nr7-nr8/verify_nr8.py) zusätzlich nachgerechnet.)

### 1.2 Binärer Kern `H₀`, Raum `𝒟_rel` und Basis `(T₄, T₅)`

**Hergeleitet.**
1. **Struktur von `u(h)` und `H₀`:** Für jedes `h ∈ H` liegt `u(h)` in `ℒ³ = ⟨X₀ g₀, X₁ g₀⟩³` mit `a · u(h) = 0`. Aus K35a auf `g₀` folgt in Charakteristik 2 eindeutig `u(h) = Λ(h) (X₁(a), X₀(a), 0) g₀` für eine Linearform `Λ : H → K`. Wäre `Λ = 0`, folgte aus `a · w(h) = 0` und fehlendem Annullator von `U_F` auch `w(h) = 0` auf ganz `H`, im Widerspruch zur Injektivität von `Θ` auf `R`. Also `dim_K ker Λ = 3`.
2. Definiere den binären Raum `H₀ := {T : W → F₂³ | T(Q_t(v)) ∈ F₂ P ∀ t ∈ Y_P, ∀ P}`. Jedes `T ∈ H₀` liefert `a × T(q) ∈ U³` und `b × T(p) ∈ U³`, also `u(T) = w(T) = 0` und `(H₀)_K ⊆ ker Λ`. Umgekehrt erzwingt `u(h) = w(h) = 0` für `h ∈ ker Λ` auf ganz `Y` sowohl `T_h(q_t) ∈ K P` als auch `a_t × T_h(p_t) = u(h)_t = 0` (da `a_t × b_t = 0` auf `Y`), also `T_h(p_t) ∈ K P`; wegen `det(v, w) ≠ 0` folgt `T_h(Q_t(v)) ∈ K P` für alle `v`. Somit **`(H₀)_K = ker Λ`** und **`dim_{F₂} H₀ = 3`**.
3. Wähle eine binäre Basis `T₁, T₂, T₃` von `H₀`. Ihre **neun** Koordinatenformen `T_{j,i} ∈ W*` (`j ∈ {1,2,3}, i ∈ {0,1,2}`) sind über `F₂` linear unabhängig: Eine Relation in `W*` ergäbe nach Auswertung auf `q_t` eine lineare `H`-Relation nur in `H₀` (`u = w = 0`), entgegen `Θ`. Auf jedem `t ∈ Ω` erzwingt `A_t(v) × T_j(Q_t(v)) ≡ 0` in `F₂[s, t]_2^3` (Opus §3.2(a)) die Form `T_j(Q_t(v)) = h_{j,t} A_t(v)` mit **`h_{j,t} ∈ F₂`**.
4. **Raum `𝒟_rel` und `T₄ := e₂ ⊗ g₀`:** Wie in Dot §1 sei `𝒟_rel` der binäre Raum der `T : W → F₂³`, die auf allen `21` guten Paaren beide rohen Zeilen nach `F₂ P` abbilden und bei einem Dreier an `P₀` die Differenzen (`T(R) ∈ F₂ P₀`) annullieren.
   - Es gilt **`T₄ := e₂ ⊗ g₀ ∈ 𝒟_rel`**: Auf `P ∉ {P₀, Q₁}` und den guten Paaren an `P₀` ist `g₀ = 0`; an `Q₁ = e₂` gilt `T₄(w) = g₀(w) e₂ ∈ F₂ Q₁`; bei einem Dreier an `P₀` gilt `T₄(R) = g₀(R) e₂ = 0 ∈ F₂ P₀`.
   - Für jedes `T ∈ 𝒟_rel` liegt `a × T(q)` nach Brent in `S³`, verschwindet auf allen `21` guten Paaren und liegt am Defektatom von `P₀` in `ℒ_Y³` (bei einer Einzelkoordinate trivial; bei einem Dreier ist `a_c × T(Q_c(v)) = ℓ_c(v)(P₀ × T(Q₃(v)))`, also proportional zu `ℓ_c(v) ∝ b_d + b_e`). Aus `a · (a × T(q)) = 0` folgt eindeutig
     $$a_t \times T(q_t) = \varphi(T) \cdot V_0(t, (1, \zeta)), \qquad V_0(t, v) := \big(X_1(A_t(v)),\, X_0(A_t(v)),\, 0\big)\, g_0(Q_t(v)).$$
   - Es gilt `ker φ_K = H` (`dim_K H = 4`) und `φ(T₄) = 1 ≠ 0` (da `a × (0, 0, g₀(q)) = (X₁(a), X₀(a), 0) g₀(q)`). Folglich **`dim_{F₂} 𝒟_rel = 5`** und **`dim_{F₂}(𝒟_rel / H₀) = 2`**.
   - Außerdem liegt `H` in `(𝒟_rel)_K`: Auf guten Paaren folgt das wie in §0; bei einem Dreier an `P₀` liefert `u(h₄)_c = ℓ_c(v)(P₀ × T_{h₄}(Q_c(w))) = Λ(h₄) ℓ_c(v)(m(v), 0, 0)` nach Kürzen von `ℓ_c(v)` die Unabhängigkeit von `P₀ × T_{h₄}(Q_c(w))` von `c`, also `ℓ₂(w)(P₀ × T_{h₄}(R)) = 0` und (analog mit `ℓ₁(w)`, da `det(v, w) ≠ 0`) `T_{h₄}(R) ∈ K P₀`.
5. **Wahl von `T₅` und Teilbarkeitszwang `s ∣ V₀`:** Ergänze `T₄` durch ein binäres `T₅ ∈ 𝒟_rel \ (H₀ ⊕ ⟨T₄⟩)` zu einer Basis von `𝒟_rel / H₀`. Die Auswertung von `a × T₅(q) = φ(T₅) V₀` am Defektatom bei `P₀ = e₁` (`P₀ × (x₀, *, x₂) = (x₂, 0, x₀)`, `V₀ = ℓ_c(m, 0, 0)`) erzwingt nach Kürzen von `ℓ_c(1, ζ)` sofort `x₀(v) ≡ 0` und `φ(T₅) = x₂(1, ζ) / m(1, ζ)`. Wäre `x₂` ein `F₂`-Vielfaches von `m`, läge `T₅ − c T₄` in `H₀`, Widerspruch; also ist `{m, x₂}` eine Basis von `F₂[s, t]_1`.
   Homogenisieren von `m(1, ζ)(A_t(1, ζ) × T₅(Q_t(1, ζ))) = x₂(1, ζ) V₀(t, (1, ζ))` liefert wegen der Transzendenz von `ζ` über `F₂` die Polynomidentität in `F₂[s, t]_3^3`:
   $$m(s, t)\,\big(A_t(s, t) \times T_5(Q_t(s, t))\big) = x_2(s, t)\, V_0(t, (s, t)).$$
   Wegen `gcd(m, x₂) = 1` teilt `m(s, t)` jede Komponente von `V₀(t, (s, t))` an allen `t ∈ Ω`. Auf `t ∈ supp(U)` ist die zweite Komponente `s t`, also **`m ∈ {s, t}`**. Durch Tausch `s ↔ t` (erhält `u₀ = s t`) setze o. B. d. A. **`m(s, t) = s`**; durch Verschieben `T₅ ↦ T₅ + c T₄` (`c ∈ F₂`) setze **`x₂(s, t) = t`**. Damit gelten identisch in `F₂[s, t]`:
   $$s \mid V_0(t, (s, t)), \qquad s\,\big(A_t(s, t) \times T_5(Q_t(s, t))\big) = t\, V_0(t, (s, t)), \qquad \varphi(T_4) = 1,\ \varphi(T_5) = \zeta.$$
   Insbesondere gilt für jeden `H`-Erzeuger `h₄ ∈ H \ (H₀)_K` nach Skalierung:
   $$T_{h_4} = T_5 + \zeta T_4 + \sum_{j=1}^3 \mu_j T_j \qquad (\mu_1, \mu_2, \mu_3 \in K).$$
   (Man beachte: Auf `Y_{P₀}` ergibt das zur Kontrolle `P₀ × T_{h₄}(Q_c(w)) = (w_t + ζ w_s, 0, 0) = det(v, w)(1, 0, 0)`.)

### 1.3 Relation von `T₅` in `W*` und Frobenius-Kürzung

**Hergeleitet.**
1. **Binäres `r₄ ∈ {X₀, X₁, X₀ + X₁}`:** Da `g₀ ∉ H P₁`, liegt `g₀` außerhalb `span_{F₂}(T_{j,i})`, sodass `dim span_{F₂}(H₀, g₀) = 10` in `W* = (F₂¹²)*`. Die drei binären Koordinatenformen `t₀, t₁, t₂ ∈ W*` von `T₅` erfüllen daher eine nichttriviale `F₂`-Relation
   $$\alpha_0 t_0 + \alpha_1 t_1 + \alpha_2 t_2 = \sum_{j=1}^3 \sum_{i=0}^2 c_{ij} T_{j,i} + c_g g_0, \qquad \alpha \in \mathbb F_2^3 \setminus \{0\},\ c_{ij}, c_g \in \mathbb F_2.$$
   Auswertung auf `q_t = Q_t(1, ζ)` (mit `T₅(q_t) = a_t h_{4,t} + ζ g₀(q_t) e₂ + ∑_j μ_j a_t h_{j,t}` und `T_{j,i}(q_t) = a_{t,i} h_{j,t}`) gibt auf ganz `Ω ∪ Y`
   $$(\alpha \cdot a)\, h_4 + (\zeta \alpha_2 + c_g)\, g_0 = \sum_{j=1}^3 \big(s_j(a) + \mu_j (\alpha \cdot a)\big)\, h_j,$$
   wobei `s_j(X) := ∑_i c_{ij} X_i ∈ P₁(F₂)` binär sind. Wegen `g₀ ∉ H P₁` muss `ζ α₂ + c_g = 0` gelten; da `α₂, c_g ∈ F₂` und `ζ` transzendent über `F₂` ist, folgt **`α₂ = 0` und `c_g = 0`**. Damit ist `r₄ := α₀ X₀ + α₁ X₁ ∈ {X₀, X₁, X₀ + X₁}` nichtnull und binär, und wegen `k_H = 11` lautet die eindeutige lineare `H`-Relation (bis auf `K^*`)
   $$R = \big(s_1 + \mu_1 r_4,\ s_2 + \mu_2 r_4,\ s_3 + \mu_3 r_4,\ r_4\big).$$
   Insbesondere gilt in `W*` exakt **`α₀ t₀ + α₁ t₁ = ∑_{j=1}^3 s_j(a) h_j`** (ohne `μ_j`).

2. **Frobenius-Kürzung an `r₄ U_F`:** Da `U` über `F₂` definiert ist, stimmen `U_F = Q_F(a) · h` und `D g₀` auf `Ω` bis auf einen globalen Skalar `κ ∈ K^*` überein (in jeder termweisen Skalierung `a_t ↦ λ_t⁻¹ a_t, q_t ↦ λ_t q_t, h_{j,t} ↦ λ_t² h_{j,t}` bleiben `D(a_t) g₀(q_t)` und `r_j(a_t^[2]) h_{j,t}` invariant, und `r₄(a_t) U_F(t)` skaliert wie `s_j(a_t) r₄(a_t)(s_j(a_t) + r₄(a_t)) h_{j,t}` mit `λ_t⁻¹`). Multipliziere `U_F` mit `r₄` und setze `r₄ h₄ = ∑_{j=1}^3 (s_j + μ_j r₄) h_j` ein. Wegen der `K`-Linearität von `Q_F = R(X^[2])` und Charakteristik 2 gilt `r_j(a^[2]) = s_j(a)^2 + μ_j r₄(a)^2`, sodass sich die `μ_j r₄(a)^3`-Terme **identisch wegheben**:
   $$\kappa\, r_4(a_t)\, X_0(a_t)\, g_0(q_t) = \sum_{j=1}^3 s_j(a_t)\, r_4(a_t)\,\big(s_j(a_t) + r_4(a_t)\big)\, h_{j,t}.$$
   Für je zwei binäre Linearformen `s_j, r₄` auf einem binären Rahmen `A_t(s, t) = s α_t + t β_t` gilt `s_j r₄ (s_j + r₄) = det_bin(s_j(A_t), r₄(A_t)) · s t (s + t)`. Mit `h_{j,t} ∈ F₂` auf `Ω` und `c_t := ∑_{j=1}^3 det_bin(s_j(A_t), r₄(A_t)) h_{j,t} ∈ F₂` folgt an `(1, ζ)`:
   $$\kappa\, r_4(A_t(1, \zeta))\, X_0(A_t(1, \zeta))\, g_0(Q_t(1, \zeta)) = \zeta(1 + \zeta)\, c_t \qquad \forall t \in \Omega.$$

3. **Ausschluss von `r₄(a_t) = 0` auf `supp(U)`:** Gilt `r₄(a_t) = 0` für ein `t ∈ Ω`, so folgt wegen `h_{j,t} ∈ F₂` (`h_{j,t}^2 = h_{j,t}`):
   $$U_F(t) = \sum_{j=1}^3 s_j(a_t)^2 h_{j,t} = \Big(\sum_{j=1}^3 s_j(a_t) h_{j,t}\Big)^2 = \big(R(a_t) \cdot h_t\big)^2 = 0.$$
   Daher gilt auf **jedem** `t ∈ supp(U)` sowohl `r₄(A_t(1, ζ)) ≠ 0` als auch **`c_t = 1`** und **`κ · r₄(A_t(1, ζ)) = 1 + ζ`**.

4. **Widerspruch in allen drei Fällen von `r₄ ∈ {X₀, X₁, X₀ + X₁}`:**
   Auf jedem Farbe-1-Rahmen in `supp(U)` (`X₀(A_t) = s, g₀(Q_t) = t`) erzwingt `s ∣ V₀` die Teilbarkeit `s ∣ X₁(A_t)`, also `X₁(A_t) ∈ {0, s}`. Außerdem enthält `supp(U)` mindestens einen Farbe-1- und mindestens einen Farbe-2-Rahmen.
   - **`r₄ = X₀`:** Farbe 1 gibt `X₀(A_t) = s`, Farbe 2 gibt `X₀(A_t) = t`. Beides kann nicht zugleich `(1 + ζ)/κ` sein.
   - **`r₄ = X₁`:** Auf Farbe 1 erzwingt `X₁(A_t) ∈ {0, s}` zusammen mit `r₄(A_t) ≠ 0` sofort `X₁(A_t) = s`, also **`κ = 1 + ζ`** und **`X₁(A_t) = s` auf ganz `supp(U)`**. Betrachte nun einen Farbe-2-Rahmen `t ∈ supp(U)` (`X₀(A_t) = t`, `X₁(A_t) = s`, `g₀(Q_t) = s`). Die dritte Komponente von `s (A_t × T₅(Q_t)) = t V₀ = t (s², s t, 0)` lautet
     $$t\, T_{5,1}(Q_t(s, t)) + s\, T_{5,0}(Q_t(s, t)) = 0.$$
     Wegen `gcd(s, t) = 1` teilt `s` das Polynom `T_{5,1}(Q_t(s, t))`, also ist dessen `t`-Koeffizient `0`. Andererseits ergibt die Relation `t₁ = ∑_{j=1}^3 s_j(a) h_j` in `W*` nach Auswertung auf `Q_t(s, t)` genau `T_{5,1}(Q_t(s, t)) = ∑_{j=1}^3 s_j(A_t(s, t)) h_{j,t}`, dessen `t`-Koeffizient `∑_{j=1}^3 s_j(β_t) h_{j,t} = ∑_{j=1}^3 det_bin(s_j(A_t), s) h_{j,t} = c_t` ist. Damit **`c_t = 0`**, im Widerspruch zu **`c_t = 1`**.
   - **`r₄ = X₀ + X₁`:** Der Wechsel `X₁ ↦ X₀ + X₁` (d. h. `f ↦ f + U_F`, erhält `ℒ, P₀, Q₁, T₄, s ∣ V₀`) führt diesen Fall exakt auf `r₄ = X₁` zurück. (Direkt: auf Farbe 1 erzwingt `X₀ + X₁ ≠ 0` und `s ∣ X₁` sofort `X₁ = 0`, `r₄ = s`, `κ = 1 + ζ`; auf Farbe 2 folgt `X₁ = s + t`, `t(T_{5,0} + T_{5,1}) + s T_{5,0} = 0`, also `s ∣ (T_{5,0} + T_{5,1})` und `c_t = coeff_t(T_{5,0} + T_{5,1}) = 0 ≠ 1`.)

**Nachgerechnet.** [`verify_nr8.py`](antigravity-c12-nr7-nr8/verify_nr8.py) (Ausgabe: [`verify_nr8.txt`](antigravity-c12-nr7-nr8/verify_nr8.txt)):
- Die `μ_j`-Kürzung und die Determinantenidentität sind für alle `42 · 8 · 8 = 2688` Tripel `(Rahmen, r₄, s_j)` exakt bestätigt.
- Das Verschwinden von `U_F` bei `r₄(A_t) = 0`, die Farbe-1-Teilbarkeit und die Dreier-Identität sind bestätigt.
- Alle `9` Paare `(r₄, Ziel)` mit `r₄ ∈ {X₀, X₁, X₀ + X₁}` und `Ziel ∈ {s, t, s + t}` (entsprechend `κ ∈ {1 + ζ, (1 + ζ)/ζ, 1}`) werden über sämtliche `S = ∑ s_j h_j ∈ P₁(F₂)` und beide `T₅`-Lösungen je Rahmen ausgeschlossen:

| `r₄` | `Ziel` | vor `T₅`-Relation `(F1, F2)` | mit `T₅`-Relation `(F1, F2)` | Ergebnis |
|---|---|---|---|---|
| `X₀` | `s` | `(4, 0)` | `(4, 0)` | fällt |
| `X₀` | `t` | `(0, 12)` | `(0, 0)` | fällt |
| `X₀` | `s + t` | `(0, 0)` | `(0, 0)` | fällt |
| `X₁` | `s` | `(2, 4)` | `(2, 0)` | fällt |
| `X₁` | `t` | `(0, 2)` | `(0, 0)` | fällt |
| `X₁` | `s + t` | `(0, 4)` | `(0, 0)` | fällt |
| `X₀ + X₁` | `s` | `(2, 4)` | `(2, 0)` | fällt |
| `X₀ + X₁` | `t` | `(0, 2)` | `(0, 0)` | fällt |
| `X₀ + X₁` | `s + t` | `(0, 4)` | `(0, 0)` | fällt |

Damit **fällt der gesamte Restfall Nr. 8** über die angegebenen Eingänge.

---

## 2. Nr. 7, Rang 3 (`(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1), rk R = 3`)

### 2.1 Eingänge und dieselbe `(H₀, T₄, T₅)`-Reduktion

**Übernommen** ([`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md) §2 Z. 60–64 und §4.3; Gegenlesung §4d):
- `dim S_Y = 22`, `dim(H P₂)_Y = 19`, `J = H P₁ ⊕ K g`, `S = H P₂ ⊕ g P₁`, `dim H P₁ = 11`, `ker₂(H) = P₁ R ⊕ K Q`.
- In einem an `F₀ = ⟨e₄⟩` angepassten `GL₄(K)`-Wechsel auf `H` gilt `R = (X, Y, Z, 0)`, genau zwei Ausnahmen `e₁ = (1, 0, 0), e₂ = (0, 1, 0)` (alle fünf übrigen Punkte voll: `D_P = R(P)^⊥`), `s = dim ⋂_P D_P = 0`, und `Q₄ = E E′` (bis auf Skalar) mit den beiden verschiedenen binären Geraden `E = X + Y` und `E′ = X + Y + Z`. Keine Ausnahme liegt auf `E = 0` oder `E′ = 0`.
- Nach Skalierung und Shift von `f` um `U_F`: `U_F = E j₀ = E′ k`, `f = A j₀`, wobei `j₀, k ∈ H P₁` unabhängig sind, `j₀ ∈ W*` bis auf Skalar binär ist und auf genau zwei binären Punkten `{P₀, Q₁} ⊂ {E = 0}` trägt (`Q₁ = {E = A = 0}`). `k` ist nicht als binär gegeben.

**Hergeleitet (Normierung und Binaritätskriterium für `k`):**
1. Wähle wie in §1.1 `GL₃(F₂)`-Außenkoordinaten `(Y₀, Y₁, Y₂)` mit `Y₀ = E`, `Y₁ = A` (nach Shift um `E` binär), `P₀ = (0, 1, 0)`, `Q₁ = (0, 0, 1)`, `Q₂ = (0, 1, 1)`, sowie `GL₂(F₂)` auf `(s, t)`, sodass `E(A_t(v)) j₀(Q_t(v)) = s t` auf `supp(U)` und `0` sonst.
2. **Binarität von `k` falls `P₀ ∈ {E′ = 0}`:** Definiere `Z_{E′} := {z ∈ W* : z(Q_t(v)) = 0 ∀ t ∈ Y_P, ∀ P ∉ {E′ = 0}}`. Jedes `z ∈ (Z_{E′})_K` liefert `E′ z ∈ U = ⟨U_F⟩`, nach K35a injektiv, also `dim_{F₂} Z_{E′} ≤ 1`. Außerhalb `{E′ = 0}` verschwindet `k_Y` (wegen `U_F|_Y = 0`). Ist **`P₀ ∈ {E′ = 0}`**, sind alle vier Punkte außerhalb `{E′ = 0}` **gut** (`P ≠ P₀`), sodass `k_Y(P) = 0` dort das Verschwinden auf beiden rohen Zeilen erzwingt. Somit `k ∈ (Z_{E′})_K`, also ist **`k = k₀` bis auf Skalar binär**, und es gilt `E′(A_t(v)) k₀(Q_t(v)) = E(A_t(v)) j₀(Q_t(v)) = s t` auf `supp(U)` (insbesondere `E′(A_t(v)) ∈ {s, t}` auf ganz `supp(U)`). Ist dagegen `P₀ ∉ {E′ = 0}`, bleibt ein möglicher reiner `p`-Wert von `k` am Defektatom von `P₀` das einzige Hindernis (in Übereinstimmung mit [`chatgpt-c12-atomreste.md`](chatgpt-c12-atomreste.md) §4).
3. Die gesamte Herleitung von §1.2 überträgt sich wörtlich (ersetze `X₀, X₁, g₀` durch `Y₀, Y₁, j₀`): `H₀ = ker Λ` ist binär von Dimension `3` mit neun unabhängigen Formen in `W*` und `h_{j,t} ∈ F₂` auf `Ω`; `T₄ = e₂ ⊗ j₀ ∈ 𝒟_rel \ H₀`; `dim_{F₂} 𝒟_rel = 5`; `T₅ ∈ 𝒟_rel \ (H₀ ⊕ ⟨T₄⟩)` erfüllt `m(s, t) = s`, `x₂^{(5)}(s, t) = t`, `s ∣ V₀` und `s (A_t × T₅(Q_t)) = t V₀`; und `T_{h₄} = T₅ + ζ T₄ + ∑_{j=1}^3 μ_j T_j` (`μ_j ∈ K`).

### 2.2 Fallzerlegung an der binären `T₅`-Relation

**Hergeleitet.** Im Gegensatz zu Nr. 8 liegt `j₀` hier in **`H P₁`** (`dim_K H P₁ = 11`). Die drei binären Koordinatenformen `t₀, t₁, t₂ ∈ W*` von `T₅` erzwingen folgende disjunkte Zerlegung:

- **Unterfall I (`α · Q₁ = 0` und entweder `j₀ ∈ H₀ P₁` oder `c_g = 0`):**
  - Falls `j₀ ∈ H₀ P₁`: Da `span_{F₂}(H₀, t₀, t₁, t₂) ⊆ (H P₁) ∩ W*` Dimension höchstens `11 < 9 + 3` hat, existiert eine binäre Relation `α · T₅ = ∑_{j=1}^3 s_j(a) h_j` (`α ∈ F₂³ \ {0}`). Mit `α · Q₁ = 0` ergibt Auswertung auf `q_t` exakt `r₄ = α₀ Y₀ + α₁ Y₁` und `R = (s₁ + μ₁ r₄, s₂ + μ₂ r₄, s₃ + μ₃ r₄, r₄)`.
  - Falls `j₀ ∉ H₀ P₁` und `c_g = 0`: Wie in §1.3 gibt `dim span_{F₂}(H₀, j₀) = 10 < 12` eine Relation `α · T₅ = ∑_{j=1}^3 s_j(a) h_j + c_g j₀`; mit `α · Q₁ = c_g = 0` folgt dieselbe Relation `R`.
  - In beiden Fällen greift der Widerspruch aus §1.3 (und [`verify_nr8.py`](antigravity-c12-nr7-nr8/verify_nr8.py)) wörtlich, ohne `ker₂(H)` zu benutzen. **Unterfall I fällt vollständig.**

- **Unterfall II (`j₀ ∈ H₀ P₁` und `α · Q₁ = 1`):**
  Da `j₀` und `H₀` binär sind, gilt `j₀ = ∑_{j=1}^3 p_j(a) h_j` mit binären `p_j ∈ P₁(F₂)` (also `p₄ = 0` in der `(H₀, h₄)`-Basis). Die Relation `α · T₅ = ∑_{j=1}^3 s_j(a) h_j` hat `α = (a₀, a₁, 1)` (`4` Möglichkeiten) und liefert auf `q_t` exakt:
  $$r_4 = a_0 Y_0 + a_1 Y_1 + Y_2,\qquad R = \big(s_1 + \mu_1 r_4 + \zeta p_1,\ s_2 + \mu_2 r_4 + \zeta p_2,\ s_3 + \mu_3 r_4 + \zeta p_3,\ r_4\big).$$
  Multiplikation von `U_F = κ · Y₀ j₀` mit `r₄` und Einsetzen von `r₄ h₄ = ∑ r_j h_j` kürzt wieder alle `μ_j r₄³`-Terme weg und ergibt (in `verify_nr7_r3.py` über `1344` Tripel nachgerechnet):
  $$\kappa\, r_4(A_t(1, \zeta))\, Y_0(A_t(1, \zeta))\, j_0(Q_t(1, \zeta)) = \zeta(1 + \zeta)\,(c_t + \zeta d_t),$$
  mit `c_t = det_bin(α · T₅(Q_t), r₄(A_t))` und `d_t = det_bin(j₀(Q_t), r₄(A_t))`.

  **Nachgerechnet** ([`verify_nr7_r3.py`](antigravity-c12-nr7-nr8/verify_nr7_r3.py), [`verify_nr7_r3.txt`](antigravity-c12-nr7-nr8/verify_nr7_r3.txt)):
  1. Für alle vier `r₄ = (a₀, a₁, 1)` ist **`κ = 1 + ζ`** der **einzige** gemeinsame Wert zwischen Farbe 1 und Farbe 2. Auf `supp(U)` bleiben je `r₄`: `2` Farbe-1-Rahmen (`r₄ = s + t`), `10` Farbe-2-Rahmen (`r₄ = s + t`) und `2` Farbe-2-Rahmen (`r₄ = 0`, wo `U_F = ζ(1 + ζ) j₀² = (1 + ζ) ζ` erfüllt ist); auf `Typ 0` (`Y₀ = 0`) mit `j₀ ≠ 0` und `c_t = d_t = 0` bleiben je `2` Rahmen.
  2. **Einschränkung auf `Y` über `p₄ = 0`:** Unter den fünf Punkten außerhalb `{P₀, Q₁}` (wo `j₀_Y = 0`) sind `Q₂` und die beiden Punkte `R₁, R₂ ∈ {E′ = 0} \ {E = 0}` nicht-exzeptionell (`D_P = R(P)^⊥`). Wegen `p₄ = 0` erzwingt `r₄(P) ≠ 0` dort **`p(P) = 0`** (exakte binäre Nullstelle). Die drei Punkte auf der affinen Ebene `{r₄ = 1}` sind nie kollinear (ihre Summe liegt wieder auf `{r₄ = 1}`). Somit erzwingt `r₄(Q₂) = r₄(R₁) = r₄(R₂) = 1` sofort `p ≡ 0`, also `j₀ ≡ 0`, Widerspruch.
  3. **Kombination mit binärem `k₀` bei `P₀ ∈ {E′ = 0}`** (`E′ ∈ {Y₂, Y₀ + Y₂}`, `8` Paare `(E′, r₄)`):
     - **`E′ = Y₂, r₄ = (0, 0, 1)`** und **`E′ = Y₀ + Y₂, r₄ = (1, 0, 1)`** (also `r₄ = E′`): **fallen**, weil `supp(U)` zugleich `E′(A_t) ∈ {s, t}` (binäres `k₀`) und `r₄(A_t) ∈ {0, s + t}` (`κ = 1 + ζ`) verlangt (`0 + 0` Rahmen).
     - **`E′ = Y₂, r₄ = (1, 0, 1)`** und **`E′ = Y₀ + Y₂, r₄ = (0, 0, 1)`** (also `r₄ = E′ + Y₀`): **fallen** ohne Binarität von `k` durch drei nichtkollineare Nullstellen von `p` (`[(0,1,1),(1,0,0),(1,1,0)]` bzw. `[(0,1,1),(1,0,1),(1,1,1)]`).
     - Es bleiben hier nur **`4` Paare** (`E′ ∈ {Y₂, Y₀ + Y₂}` mit `r₄ ∈ {(0, 1, 1), (1, 1, 1)}`), jeweils mit genau **`1` Farbe-1-Rahmen**, **`3` Farbe-2-Rahmen** und `3` Normalen auf `supp(U)` (sowie `1` erzwungenen Nullstelle von `p`).
     - Bei `P₀ ∉ {E′ = 0}` (`E′ ∈ {Y₁, Y₀ + Y₁, Y₁ + Y₂, Y₀ + Y₁ + Y₂}`) sind alle `16` Paare `(E′, r₄)` durch diesen Filter noch nicht ausgeschlossen (für `E′ = Q₂`-Geraden haben die zwei erzwungenen Nullstellen von `p` als Verbindungsgerade `M = E′`).

- **Unterfall III (`j₀ ∉ H₀ P₁` und `γ := ζ (α · Q₁) + c_g ≠ 0`):**
  Hier gibt `α · T₅ = ∑_{j=1}^3 s_j(a) h_j + c_g j₀` auf `q_t` exakt
  $$\gamma\, j_0 = (\alpha \cdot a)\, h_4 + \sum_{j=1}^3 \big(s_j(a) + \mu_j (\alpha \cdot a)\big)\, h_j \qquad \big((\alpha \cdot Q_1, c_g) \in \{(0,1), (1,0), (1,1)\}\big).$$
  Anders als in den Unterfällen I und II ist `r₄` hier nicht durch `α · a` festgelegt (sonst wäre `j₀ ∈ H₀ P₁`). Für `(α · Q₁, c_g) = (0, 1)` (`γ = 1`, `j₀ = α · T₅ + ∑ s_j h_j`) zeigt [`verify_nr7_r3.py`](antigravity-c12-nr7-nr8/verify_nr7_r3.py), dass die lokale Rahmenkompatibilität auf allen `4` Farbe-1- und `12` Farbe-2-Rahmen erfüllt ist. Bei `P₀ ∈ {E′ = 0}` ist `k = k₀` binär und `supp(U)` auf `2` Farbe-1- und `6` Farbe-2-Rahmen (`5` Normalen) eingeschränkt.

### 2.3 Was fehlt (Abbruchstelle)

**Hergeleitet.** Mit diesem einen Ansatz (`H₀ / 𝒟_rel / (T₄, T₅)` gekoppelt an `(E, E′, j₀, k)`) ist Nr. 7 (Rang 3) auf zwei genau benannte Teilfälle eingeengt:
1. **Unterfall II** (`j₀ ∈ H₀ P₁`, `α · Q₁ = 1`, `κ = 1 + ζ`): Entweder `P₀ ∈ {E′ = 0}` mit `4` verbleibenden `(E′, r₄)`-Paaren (`1` Farbe-1-, `3` Farbe-2-Rahmen auf `supp(U)`), oder `P₀ ∉ {E′ = 0}` (`k` nicht binär gezeigt, `2` Farbe-1-, `10 + 2` Farbe-2-Rahmen). Es fehlt eine Kopplung der `12` Normalenspalten `Z₄` und der `36`-dimensionalen Brent-Ausgabe (bzw. ein gemeinsamer Lift der `H₀`-Koordinaten zusammen mit `T₅` und `Q = c Q_F + E j₀ + B′ R` in `W = F₂¹²`), die `R` mit `r₄ = (a₀, a₁, 1)` und `r_j = s_j + μ_j r₄ + ζ p_j` ausschließt.
2. **Unterfall III** (`j₀ ∉ H₀ P₁`, `(α · Q₁, c_g) ≠ (0, 0)`): Es fehlt eine Bedingung, die `r₄` gegenüber `α · a` festlegt (bzw. die `γ j₀`-Gleichung mit `Q₄ = E E′` und den beiden Ausnahmepunkten koppelt), sowie — falls `P₀ ∉ {E′ = 0}` — der Ausschluss oder die Charakterisierung eines reinen `p`-Wertes von `k` am Defektatom von `P₀`.

Nach der Abbruchregel des Auftrags wird hier kein zweiter Ansatz begonnen; der Ansatz ist in [`versuche/V-C12-nr7-rang3-h0-t5.md`](../../versuche/V-C12-nr7-rang3-h0-t5.md) abgelegt.

---

## 3. Gesamtlage und Programme

- **Auswirkung auf die C₁₂-Liste (übernommen aus [`chatgpt-c12-atomreste.md`](chatgpt-c12-atomreste.md) §4 und hergeleitet hier):** Mit dem Wegfall von Nr. 8 bleiben nach diesem Durchgang offen: Nr. 1 (soweit in `chatgpt-c12-atomreste.md` offen), Nr. 2 (Grad 2) und Nr. 7 (Rang 3, Unterfälle II und III).
- **Programme und Ausgaben** (Python 3, Standardbibliothek, unter `erkundung/a10-a12/antigravity-c12-nr7-nr8/`):
  - `python3 verify_nr8.py` → [`verify_nr8.txt`](antigravity-c12-nr7-nr8/verify_nr8.txt)
  - `python3 verify_nr7_r3.py` → [`verify_nr7_r3.txt`](antigravity-c12-nr7-nr8/verify_nr7_r3.txt)
