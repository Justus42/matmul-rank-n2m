Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-c12-nr7-unterfaelle · C₁₂ Nr. 7 (Rang 3): Unterfälle II und III

**Autor:** Antigravity (Gemini 4 Helium). **Auftrag:** [auftrag-antigravity-c12-nr7-unterfaelle.md](auftrag-antigravity-c12-nr7-unterfaelle.md) (Auftragsnummer `antigravity-c12-nr7-unterfaelle`). **Lesestand:** `b45d3b4` (`main`). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.

**Belegarten.** *übernommen*: direkt aus den genannten Quelldateien zitiert. *hergeleitet*: eigene mathematische Herleitung in diesem Bericht. *nachgerechnet*: eigene Python-/C++-Prüfungen in [`antigravity-c12-nr7-unterfaelle/`](antigravity-c12-nr7-unterfaelle/) mit gespeicherten Ausgaben. Eine Kennzeichnung gilt bis zum nächsten Wechsel.

---

## Kurzübersicht

| Teilfall von C₁₂ Nr. 7 (Rang 3) | Ergebnis | Belegart |
|---|---|---|
| **Globale Lage `E ∩ E′`** | Immer `E ∩ E′ = Q₂`; alle 4 Geraden `E′` durch `P₀` oder `Q₁` fallen sowohl in Unterfall II als auch in Unterfall III (ohne Binaritätsannahme an `k`). | hergeleitet (§0) |
| **Unterfall II, `SINGLE`** (`IIa-1`, `IIa-2`, `IIb`) | **Vollständig ausgeschlossen** im gemeinsamen `W₀`-Lift mit exakter `T₅`-Pfadsignatur `Σ₅`, Punkt-Direktheit, `Z₄`- und Brent-Filter (`surv_all = 0` in allen 3 Modellen). | hergeleitet (§1) und nachgerechnet ([`check_ii.txt`](antigravity-c12-nr7-unterfaelle/check_ii.txt)) |
| **Unterfall II, `TRIPLE`** (`IIa-1`, `IIa-2`) | **Ausgeschlossen** (`surv_all = 0` in beiden Modellen). | hergeleitet (§1) und nachgerechnet ([`check_ii.txt`](antigravity-c12-nr7-unterfaelle/check_ii.txt)) |
| **Unterfall II, `TRIPLE`** (`IIb`) | **Offen.** Einziger Überlebender aus Unterfall II (`dim = 20`-Zeuge im `W₀`-Quotienten). | nachgerechnet ([`check_ii.txt`](antigravity-c12-nr7-unterfaelle/check_ii.txt)) |
| **Unterfall III, `SINGLE`** (alle 9 `Σ₅`-überlebenden `(c_λ, β, ℓ_{t₀}, κ_f)`-Fälle) | **Vollständig ausgeschlossen** (`leaves = 0, surv_all = 0` in allen 9 Fällen). | hergeleitet (§2) und nachgerechnet ([`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt), [`check_iii.txt`](antigravity-c12-nr7-unterfaelle/check_iii.txt)) |
| **Unterfall III, `TRIPLE`** (`c_λ = 0, β = Y₀` sowie `c_λ = 1, β ∈ {Y₀, Y₁, Y₀+Y₁}`) | **Ausgeschlossen** (`surv_all = 0` in allen 4 Modellen; zudem fallen alle 14 Orbits mit `rk(s′) ≤ 2` algebraisch). | hergeleitet (§2) und nachgerechnet ([`check_iii.txt`](antigravity-c12-nr7-unterfaelle/check_iii.txt)) |
| **Unterfall III, `TRIPLE`** (`c_λ = 0, β ∈ {Y₁, Y₀+Y₁}`) | **Offen.** Ein einziges Modell bis auf die Symmetrie `M(x₀,x₁,x₂) = (x₀, x₁+x₀, x₂+x₀)` (`dim = 20`-Zeuge im `W₀`-Quotienten). | hergeleitet (§2) und nachgerechnet ([`check_iii.txt`](antigravity-c12-nr7-unterfaelle/check_iii.txt)) |

Abbruchregel greift: je Unterfall genau ein Ansatz (gemeinsamer `W₀`-Lift mit `Σ₅`, Punkt-Direktheit, `Z₄`- und Brent-Filter). Kein zweiter Ansatz auf `IIb TRIPLE` oder `III TRIPLE (c_λ = 0, β ∈ {Y₁, Y₀+Y₁})`; fehlende Aussage in §3 festgehalten und [`V-C12-nr7-rang3-h0-t5.md`](../../versuche/V-C12-nr7-rang3-h0-t5.md) ergänzt.

---

## 0. Übernommene Eingänge und globales Lemma `E ∩ E′ = Q₂`

**Übernommen.** Aus [`antigravity-c12-nr7-nr8.md`](antigravity-c12-nr7-nr8.md) §2 und [`V-C12-nr7-rang3-h0-t5.md`](../../versuche/V-C12-nr7-rang3-h0-t5.md):

- C₁₂ Nr. 7 (Rang 3) über `F₂`: `(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1), rk R = 3`, `U_F = E j₀ = E′ k`, `j₀` binär mit Träger auf `{P₀, Q₁} ⊂ {E = 0}`, `E = Y₀`, `P₀ = (0, 1, 0)`, `Q₁ = (0, 0, 1)`, `Q₂ = (0, 1, 1)`, `P₁ = (1, 0, 1)`.
- Binärer Fehlerkern `H₀ = ker Λ` (`dim_{F₂} H₀ = 3`) mit Basis `T₁, T₂, T₃` (deren 9 Koordinatenformen `T_{j,i} ∈ W*` linear unabhängig sind), `𝒟_rel` (`dim_{F₂} 𝒟_rel = 5`) mit `T₄ := e₂ ⊗ j₀` und `T₅ ∈ 𝒟_rel \ (H₀ ⊕ ⟨T₄⟩)`, sodass identisch in `F₂[s, t]`:
  $$s \mid V_0(t, (s, t)), \qquad s\,(A_t(s, t) \times T_5(Q_t(s, t))) = t\, V_0(t, (s, t)), \qquad \varphi(T_4) = 1,\ \varphi(T_5) = \zeta,$$
  wobei `V₀(t, v) = (Y₁(A_t(v)), Y₀(A_t(v)), 0) j₀(Q_t(v))`, `u₀(s, t) = s t`, Farbe 1: `(Y₀(A_t), j₀(Q_t)) = (s, t)`, Farbe 2: `(t, s)`.
- Ein `H`-Erzeuger `h₄ ∈ H \ (H₀)_K` hat nach Skalierung die Form `T_{h₄} = T₅ + ζ T₄ + ∑_{j=1}^3 μ_j T_j` (`μ_j ∈ K`). In der `GL₄(K)`-Basis `(h₁, h₂, h₃, h₄′)` mit `h₄′ := T₅ + ζ T₄` (also nach Absorbieren von `∑ μ_j T_j`) lautet die Relation `R′ : K³ → K⁴`, und `F₀ := (im R′)^⊥ = ⟨f⟩` hat wegen `rk R′ = 3` Dimension `1`.
- Die beiden noch offenen Unterfälle aus `antigravity-c12-nr7-nr8.md` sind:
  - **Unterfall II:** `j₀ ∈ H₀ P₁, α · Q₁ = 1`;
  - **Unterfall III:** `j₀ ∉ H₀ P₁, (α · Q₁, c_g) ≠ (0, 0)`.
- **Struktur der `W₀`-Lift-Methode** (in Anlehnung an [`codex-astra-c12-rest3.md`](codex-astra-c12-rest3.md) und [`chatgpt-c12-gemeinsamer-lift.md`](chatgpt-c12-gemeinsamer-lift.md)): `W₀ := W / ⟨w₀⟩` (`dim 11`, erzeugt von `T₁, T₂, T₃, T₄, T₅` modulo dem zwölften Basisvektor `g` bzw. `w₀`).

**Hergeleitet (Lemma `E ∩ E′ = Q₂`).**
In der `GL₄(K)`-Basis `(h₁, h₂, h₃, h₄′)` hat die quadratische Identität die Form `Q = c Q_F + E L′ + B′ R′` (mit `Q_F = R′(X^[2])`, `L′ : K³ → K⁴` linear entsprechend `j₀ = L′ · T` bis auf Skalar). Kontrahieren mit `f ∈ F₀ = (im R′)^⊥` annulliert `f · Q_F = (f · R′)(X^[2]) = 0` und `f · (B′ R′) = 0`, sodass bis auf einen Skalar aus `K^*` gilt:
$$f \cdot L′ = E′.$$
Am Punkt `Q₂ ∈ {E = 0} \ {P₀, Q₁}` liegt kein Defektatom, sodass `dim D_{Q₂} = 3` und `j₀ = 0` auf allen guten Paaren bei `Q₂`. Folglich gilt `L′(Q₂) ∈ D_{Q₂}^⊥ = K · R′(Q₂)`, und daher
$$E′(Q₂) = f \cdot L′(Q₂) \in K\,(f \cdot R′(Q₂)) = \{0\}.$$
Wegen `E′ ≠ E` folgt **`E ∩ E′ = Q₂`** allgemein für ganz C₁₂ Nr. 7 (Rang 3) – ohne jede Binaritätsannahme an `k`. Insbesondere entfallen alle 4 Geraden `E′` mit `P₀ ∈ {E′ = 0}` oder `Q₁ ∈ {E′ = 0}`.

Es verbleiben nur die 2 Geraden `Y₁ + Y₂` und `Y₀ + Y₁ + Y₂`. Die Transformation
$$M(x₀, x₁, x₂) = (x₀,\ x₁ + x₀,\ x₂ + x₀) \in GL₃(F₂)$$
(`det M = 1, M⁻¹ = M`) fixiert `E = Y₀`, `P₀ = (0,1,0)`, `Q₁ = (0,0,1)`, `Q₂ = (0,1,1)` und `E′ = Y₁ + Y₂`, erhält `ℒ = ⟨U_F, f⟩` (`Y₁ ↦ Y₁ + Y₀`), vertauscht `R₁ := (1,0,0) ↔ R₂ := (1,1,1)` sowie `X₁ := (1,1,0) ↔ X₂ := (1,0,1)`, und erfüllt `M^T V₀ = ((Y₁ + Y₀)(a) j₀, Y₀(a) j₀, 0)` (ist also eine exakte Symmetrie). Per `GL₃(F₂)` wähle o. B. d. A. **`E′ = Y₁ + Y₂`** (`{E′ = 0} = {Q₂, R₁, R₂}`, `{E = E′ = 1} = {X₁, X₂}`).

---

## 1. Unterfall II (`j₀ ∈ H₀ P₁, α · Q₁ = 1`)

### 1.1 Reduktion auf drei starre `W₀`-Modelle (`IIa-1`, `IIa-2`, `IIb`)

**Hergeleitet.** Hier ist `L′ = (p₁, p₂, p₃, 0)` und `R′ = (s + ζ p, r₄)` mit `r₄ = (a₀, a₁, 1) ∈ {Y₂, Y₀+Y₂, Y₁+Y₂, Y₀+Y₁+Y₂}` (da `α · Q₁ = 1`, `Q₁ = (0,0,1)`). Die Bedingung `f · L′ = E′` und `f · R′ = 0` ergibt:
$$f₁ p₁ + f₂ p₂ + f₃ p₃ = E′, \qquad f₁ s₁ + f₂ s₂ + f₃ s₃ + f₄′ r₄ = ζ E′.$$
An jedem Punkt `P ∈ {Q₂, R₁, R₂}` (`dim D_P = 3`, `j₀ = 0`) gilt:
- falls `r₄(P) = 1`: `p(P) = 0`;
- falls `r₄(P) = 0`: `rk_{F₂}([p(P), s(P)]) ≤ 1`.

**Fall IIa (`r₄ ≠ E′`, also `r₄ ∈ {Y₂, Y₀+Y₂}` nach `Y₁ ↦ Y₁ + Y₀`).** Auf `{E′ = 0} \ {r₄ = 0}` verschwindet `p` an zwei Punkten (und im Schnittpunkt `E′ ∩ r₄` erzwingt `f · p = E′` zunächst `p|_{E′} = 0` – hier verschwindet `p` an `Q₂` und einem der Punkte `R₁, R₂`, also nach `f₁ s₁ + f₂ s₂ + f₃ s₃ + f₄′ r₄ = ζ E′` auch am dritten Punkt). Damit gilt `p_j = β_j E′`. Per `GL₃(F₂)` auf `H₀` setze **`p = (E′, 0, 0)`** (`j₀ = E′ h₁`), also `f₁ = 1` und `f₂ s₂ + f₃ s₃ + f₄′ r₄ = s₁ + ζ E′`. Aus dem Defektatom bei `P₀` (`r₄(P₀) = 0`) folgt `(s₂(P₀), s₃(P₀)) ≠ (0, 0)`. Modulo `GL₂(F₂)` auf `(h₂, h₃)`, Schifts `h₁ ↦ h₁ + c₂ h₂ + c₃ h₃` und `T₅ ↦ T₅ + β · T` bleiben je `r₄` genau 2 Orbits; je einer erzwingt `R(R₁) = 0` oder `R(R₂) = 0` im Widerspruch zu `rk R = 3`. Es bleiben nur:
- **`IIa-1`:** `r₄ = Y₂`, `p = (E′, 0, 0)`, `s = (0, Y₀, Y₁)`;
- **`IIa-2`:** `r₄ = Y₀ + Y₂`, `p = (E′, 0, 0)`, `s = (0, Y₀, Y₁)`.

**Nachgerechnet.** In [`verify_reductions.py`](antigravity-c12-nr7-unterfaelle/verify_reductions.py) ([`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt)) liefert die vollständige Orbit-Aufzählung exakt diese 2 Überlebenden (`DEAD`: `r₄ = Y₂, s = (0, 0, Y₁)` an `R₁`; `r₄ = Y₀+Y₂, s = (0, 0, Y₀+Y₁)` an `R₂`).

**Fall IIb (`r₄ = E′ = Y₁ + Y₂`).** **Hergeleitet.** Auf `supp(U)` erzwingt `κ = 1 + ζ` (mit `r₄ = s + t`) die Bedingung `c_t = d_t = 1` (ein Farbe-2-Rahmen mit `r₄ = E′ = 0` ist unmöglich, da `U_F = E′ k = 0`). Die Bedingung `rk_{F₂}([p(P), s(P)]) ≤ 1` für alle `P ∈ {Q₂, R₁, R₂}` lässt bei `rk(p|_{E′}) = 2` (erzwungen durch `rk R = 3`, da `R(P) ≠ 0` auf `E′`) nur `s|_{E′} = 0` oder `s|_{E′} = p|_{E′}` zu; bei `rk(p|_{E′}) = 1` verbleiben nur die vertauschten Fälle. Letztere sowie `s|_{E′} = 0` scheitern an `c_t = 1` auf `supp(U)` (für `s|_{E′} = 0` gilt `p(P) ≠ 0` und `s = 0` auf `E′`, sodass `T₅(Q_t)` an `supp(U)` nicht `s` erfüllt). Somit gilt `s|_{E′} = p|_{E′}`. Nach Schift von `T₅` um ein `F₂³`-Vielfaches von `T` gilt `s = p` und `R′ = ((1 + ζ) p, E′)`. Wegen `rk(p|_{E′}) = 2` und `f · p = E′` ist `p` bis auf `GL₃(F₂)` auf `H₀` eindeutig als `p = (Y₀+Y₂, Y₂, E′) = (P₁, Y₂, E′)` normierbar. Der Schift `T₅ ↦ T₅ + T₃` liefert die Normalform **`IIb`**:
$$r₄ = E′,\quad p = (P₁, Y₂, E′),\quad s = (P₁, Y₂, 0),\quad E′ \cdot T₅ = P₁ T₁ + Y₂ T₂,\quad R′ = ((1+ζ)P₁,\ (1+ζ)Y₂,\ ζ E′,\ E′).$$

**Nachgerechnet.** [`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt): bei `rk(p|_{E′}) = 2` treten nur `s = 0` (`42` Paare) und `s = p` (`42` Paare) auf; bei `rk(p|_{E′}) = 1` (vertauscht) existieren `0` `supp(U)`-Rahmen.

### 1.2 Exakte `T₅`-Pfadsignatur `Σ₅` und gemeinsamer `W₀`-Lift

**Hergeleitet.**
1. **Antisymmetrische Signatur `Σ₅`.** Auf jedem guten Paar verschwindet `T₅` in `𝒟_rel` modulo `F₂ P` auf beiden Zeilen, also verschwindet das antisymmetrische Paarungsbild `Σ₅(t) := (0, (f_t, u_t, 0), (f_s + f_t, u_t, 0))` (mit `f_v := Y₁(A_t) j₀(Q_t)`, `u_v := Y₀(A_t) j₀(Q_t)`). Bei einem **Einzel-Defektatom (`SINGLE`)** an `P₀` mit `A_{t₀} = ℓ_{t₀} P₀` (`ℓ_{t₀} ∈ {s, t, s + t}`) gilt `dim im(Σ₅) ≤ dim(S/B) = 2`, was eine der 6 linearen Gleichungen `f_t = κ_f u_t` (`ℓ = s`), `f_s = κ_f u_t` (`ℓ = t`) bzw. `f_s + f_t = κ_f u_t` (`ℓ = s + t`) mit `κ_f ∈ {0, 1}` erzwingt.
   - **Nachgerechnet** ([`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt)):
     - `IIa-1`: nur `ℓ = s + t, κ_f = 1` (`f_s + f_t = u_t`) hält Farbe 1, Farbe 2 und `≥ 2` `supp(U)`-Normalen.
     - `IIa-2`: nur `ℓ = s + t, κ_f = 0` (`f_s + f_t = 0`) hält Farbe 1, Farbe 2 und `≥ 2` `supp(U)`-Normalen.
     - `IIb`: 5 von 6 `(ℓ, κ_f)`-Paaren haben `rk(Z₄) ≤ 11 < 12`; nur `ℓ = t, κ_f = 0` (`f_s = 0`) erreicht `rk(Z₄) = 12` (`C1 = 4, C2 = 4`).
2. **Gemeinsamer `W₀`-Lift (`check_ii.cpp`).** In `W₀ = W / ⟨w₀⟩` (`dim 11`, erzeugt von `T₁, T₂, T₃, T₄, T₅`) hat `A ⊗ W₀` Dimension `33`, `B_max + def` Dimension `21` (in jedem Modell durch `assert(bd.sz == 21)` bestätigt), sodass der Brent-Ausgangsrang in `(A ⊗ W₀) / (B_max + def)` gleich `need_bd = 12` sein muss. Außerdem werden exakt getestet:
   - eindeutige 7-Punkt-`Sym₂(A)`-Zerlegung für `T0`-Kanäle mit verschwindendem Defektbild und für kanalverträgliche Paare (`assert(found <= 1)`),
   - kanalweise Punkt-Direktheit `∑_c dim Λ′_{P,c} ≤ dim D_P^bin + 1` für alle `P ∈ PG(2, F₂)` sowie `∑_P ∑_c dim Λ′_{P,c} ≤ 21` (`SINGLE`) bzw. `20` (`TRIPLE`),
   - Invarianz der `INACT`-Zeilen `(n, h)` über alle zugehörigen Rahmen (per `assert` kontrolliert) und `|I ∩ E′| ≤ 2`,
   - `|A| + |I| ≤ 16`, mindestens je ein Farbe-1- und Farbe-2-Rahmen sowie `≥ 2` verschiedene `supp(U)`-Normalen,
   - `rk(Z₄) = 12` über `GF(2)[z]/(x³¹ + x³ + 1)` (Irreduzibilität per Rabin-Test in [`verify_reductions.py`](antigravity-c12-nr7-unterfaelle/verify_reductions.py) nachgerechnet; für `12×12`-Matrizen mit Grad-`≤ 1`-Einträgen gilt `deg det ≤ 12 < 31`, also Gleichheit mit dem `F₂(z)`-Rang), sowie für jeden gefundenen Zeugen unabhängige Gegenrechnung mit bruchfreiem `F₂[z]`-Rang (`rank_f2z_exact`).

### 1.3 Ergebnis in Unterfall II

**Nachgerechnet** ([`check_ii.cpp`](antigravity-c12-nr7-unterfaelle/check_ii.cpp), [`check_ii.txt`](antigravity-c12-nr7-unterfaelle/check_ii.txt)):

| Modell | Typ | `#act` | `leaves` | `surv_BD_I` | `surv_all` | `min_dim` |
|---|---|---:|---:|---:|---:|---:|
| `IIa-1` (`fs+ft=u`) | `SINGLE` | 10 | 222 | 0 | **0** | 99 |
| `IIa-2` (`fs+ft=0`) | `SINGLE` | 10 | 222 | 0 | **0** | 99 |
| `IIb` (`fs=0`) | `SINGLE` | 14 | 1085 | 0 | **0** | 99 |
| `IIa-1` | `TRIPLE` | 14 | 2114 | 0 | **0** | 99 |
| `IIa-2` | `TRIPLE` | 14 | 2114 | 0 | **0** | 99 |
| `IIb` | `TRIPLE` | 22 | 2047 | 1 | **1** (nach erstem Zeugen gestoppt) | 20 |

**Zeuge für `IIb TRIPLE`** (`|A| = 5, |I| = 7, dim = 20`, aus [`check_ii.txt`](antigravity-c12-nr7-unterfaelle/check_ii.txt)):
- `A`: `(typ=2, a=(0,1,0), b=(0,0,1), sig=(1,1,0))`, `(typ=1, a=(0,1,0), b=(1,0,1), sig=(1,0,1))`, `(typ=1, a=(1,1,0), b=(0,0,1), sig=(0,1,1))`, `(typ=2, a=(0,0,1), b=(0,1,0), sig=(0,1,0))`, `(typ=1, a=(0,0,1), b=(1,0,1), sig=(0,0,1))`.
- `I`: `(n=(0,0,1), h=2)`, `(n=(0,1,1), h=4)`, `(n=(0,1,1), h=8)`, `(n=(1,0,0), h=3)`, `(n=(1,0,1), h=1)`, `(n=(1,1,0), h=13)`, `(n=(1,1,1), h=15)`.

Damit sind **`IIa-1`, `IIa-2` (beide Typen) und `IIb SINGLE` vollständig ausgeschlossen**; aus Unterfall II bleibt allein **`IIb TRIPLE`** offen.

---

## 2. Unterfall III (`j₀ ∉ H₀ P₁, (α · Q₁, c_g) ≠ (0, 0)`)

### 2.1 Zweite binäre Relation, Kopplung von `r₄` an `α, β` und Eliminierung von `rk(s′) ≤ 2`

**Hergeleitet.**
1. **Dimensionszählung.** Die 13 binären Linearformen `{T_{j,i} (9), j₀ (1), t₀, t₁, t₂ (3)}` liegen in `(H P₁) ∩ W*` der Dimension `≤ dim_K(H P₁) = 11`. Es existieren daher **zwei** über `F₂` linear unabhängige binäre Relationen `α · T₅ = s · T + c_g j₀` und `β · T₅ = s′ · T + c_g′ j₀`. Modulo Unterfall I (`γ = 0`) normieren `GL₂(F₂)`-Zeilenoperationen dieses Paar eindeutig zu:
   $$α \cdot T₅ = s \cdot T \quad (α \cdot Q₁ = 1), \qquad β \cdot T₅ = s′ \cdot T + j₀ \quad (β \cdot Q₁ = 0,\ β \in \{Y₀, Y₁, Y₀+Y₁\}).$$
   Elimination von `j₀` liefert die explizite Kopplung der vierten Komponente `r₄` an `α` und `β`:
   $$R′ = (s + ζ s′,\ α + ζ β), \qquad L′ = (s′,\ β).$$
2. **Fallunterscheidung nach `r_E := dim span_{F₂}{L′(P) : P ∈ {Q₂, R₁, R₂}}`.** Auf `E′ = {Q₂, R₁, R₂}` gilt `L′(P) ∈ K · R′(P)`:
   - `r_E = 0`: `L′ = E′ w` erzwingt `β = w₄ E′`. Wegen `β · Q₁ = 0` und `E′(Q₁) = 1` folgt `w₄ = 0`, also `j₀ ∈ H₀ P₁` – Widerspruch.
   - `r_E = 1`: Erzwingt `R′({E′ = 0}) ⊆ K · u`, also `rk R′ ≤ 2` – Widerspruch.
   - `r_E = 2`: `R′ = λ L′ + E′ v` (`λ ∈ K, v ∈ F₂⁴`). Die vierte Komponente `α + (λ + ζ) β = v₄ E′` erzwingt wegen `α · Q₁ = 1`, `β · Q₁ = 0`, `E′(Q₁) = 1` sofort `v₄ = 1`, `λ = c_λ + ζ` (`c_λ ∈ {0, 1}`), `α = E′ + c_λ β` und `s = c_λ s′ + w₀ E′` (`w₀ ∈ F₂³`). Nach Schift `T₅ ↦ T₅ + w₀ · T` gilt:
     $$E′ \cdot T₅ = c_λ j₀, \qquad β \cdot T₅ = s′ \cdot T + j₀, \qquad R′ = ((c_λ + ζ) s′,\ (c_λ + ζ) β + E′),$$
     und aus `E′(a) · h₄′ = (c_λ + ζ) j₀` folgt `k = (c_λ + ζ)⁻¹ E h₄′` (mit der Möglichkeit eines nichtbinären `h₄′`).
3. **Bestimmung von `E′(A_t)` ohne Binaritätsannahme an `k`.** Auswertung von `E′(a) · h₄′ = (c_λ + ζ) j₀` auf `supp(U)` liefert über die exakten `h₄′`-Werte:
   - auf **Farbe 1** (`j₀(Q_t) = t`): `h₄′ ∈ {ζ, 1 + ζ}`, also **`E′(A_t) = t`** (2 Rahmen);
   - auf **Farbe 2** (`j₀(Q_t) = s`): `h₄′ ∈ {0, 1}`, also **`E′(A_t) = c_λ s + t`** (2 Rahmen für `c_λ = 0`, 4 für `c_λ = 1`).
   (Dies beantwortet den zweiten Punkt der Aufgabenstellung – den möglichen reinen `p`-Wert von `k` – ohne zusätzliche Binaritätsannahme.)
   **Nachgerechnet** in [`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt): alle `2` Farbe-1-Rahmen liefern `h₄′ ∈ {z, 1 + z}`, alle `8` Farbe-2-Rahmen liefern `h₄′ ∈ {0, 1}`.
4. **Ausschluss von `s′(P) = 0` (`P ∈ {X₁, X₂, P₀}`) und von `rk(s′) ≤ 2`.** Aus `f · R′ = 0` und `f · L′ = E′` folgt `(c_λ + ζ)(f · L′) + f₄ E′ = 0`, also **`f₄ = c_λ + ζ`**. Für jeden Punkt `P ∈ {X₁, X₂, P₀}` gilt `E′(P) = 1`, daher
   $$f_{123} \cdot s′(P) = 1 + (c_λ + ζ) β(P) \neq 0,$$
   also **`s′(P) ≠ 0` für alle `P ∈ {X₁, X₂, P₀}`**. Wäre außerdem `rk(s′) ≤ 2`, gäbe es `u ∈ F₂³ \ {0}` mit `u · s′ = 0`, sodass `(u, 0) · R′ = (c_λ + ζ)(u · s′) = 0`, also `(u, 0) ∈ F₀ = ⟨f⟩`, im Widerspruch zu `f₄ = c_λ + ζ ≠ 0`. Folglich ist **`rk(s′) = 3`**, womit `s′` per `GL₃(F₂)` auf `H₀` eindeutig auf **`s′ = (Y₀+Y₂, Y₂, E′)`** (Werte `(e₀, e₁, e₂)` auf `(R₁, R₂, P₀)`) normiert ist.

**Nachgerechnet** ([`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt)): von den `16` `GL₃(F₂)`-Orbits von `(s′(R₁), s′(R₂), s′(P₀))` erfüllen nach `rk(s′) = 3`, `s′(P) ≠ 0` auf `{P₀, X₁, X₂}`, `C1 ≥ 1, C2 ≥ 1`, `≥ 2` `supp(U)`-Normalen und `rk(Z₄) = 12` exakt:
- **`6` `TRIPLE`-Modelle** (`c_λ ∈ {0, 1}`, `β ∈ {Y₀, Y₁, Y₀+Y₁}`, alle mit `vals = (e₀, e₁, e₂)`),
- **`9` `SINGLE`-Fälle** (`c_λ = 0`: `ℓ_{t₀} = s+t, κ_f ∈ {0, 1}` für alle 3 `β`; `c_λ = 1`: `ℓ_{t₀} = t, κ_f = 0` für alle 3 `β`).

### 2.2 Ergebnis des gemeinsamen `W₀`-Lifts in Unterfall III

**Nachgerechnet** ([`check_iii.cpp`](antigravity-c12-nr7-unterfaelle/check_iii.cpp), [`check_iii.txt`](antigravity-c12-nr7-unterfaelle/check_iii.txt), identischer `W₀`-Lift wie in §1.2, `dimBD = 21`, `uniq = 1` in allen 15 Läufen):

| Typ | `c_λ` | `β` | `ℓ_{t₀}, κ_f` | `NA` | `NI` | `leaves` | `surv_all` | `min_dim` |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `SINGLE` | `0` | `Y₀` | `st,0` | 10 | 9 | 0 | **0** | 99 |
| `SINGLE` | `0` | `Y₀` | `st,u` | 10 | 9 | 0 | **0** | 99 |
| `SINGLE` | `0` | `Y₁` | `st,0` | 10 | 9 | 0 | **0** | 99 |
| `SINGLE` | `0` | `Y₁` | `st,u` | 10 | 9 | 0 | **0** | 99 |
| `SINGLE` | `0` | `Y₀+Y₁` | `st,0` | 10 | 9 | 0 | **0** | 99 |
| `SINGLE` | `0` | `Y₀+Y₁` | `st,u` | 10 | 9 | 0 | **0** | 99 |
| `SINGLE` | `1` | `Y₀` | `t,0` | 14 | 9 | 0 | **0** | 99 |
| `SINGLE` | `1` | `Y₁` | `t,0` | 14 | 9 | 0 | **0** | 99 |
| `SINGLE` | `1` | `Y₀+Y₁` | `t,0` | 14 | 9 | 0 | **0** | 99 |
| `TRIPLE` | `0` | `Y₀` | `triple` | 18 | 9 | 3474 | **0** | 99 |
| `TRIPLE` | `0` | `Y₁` | `triple` | 18 | 9 | 4 | **1** (nach erstem Zeugen gestoppt) | 20 |
| `TRIPLE` | `0` | `Y₀+Y₁` | `triple` | 18 | 9 | 10 | **1** (nach erstem Zeugen gestoppt) | 20 |
| `TRIPLE` | `1` | `Y₀` | `triple` | 22 | 9 | 1956 | **0** | 99 |
| `TRIPLE` | `1` | `Y₁` | `triple` | 22 | 9 | 270 | **0** | 99 |
| `TRIPLE` | `1` | `Y₀+Y₁` | `triple` | 22 | 9 | 270 | **0** | 99 |

**Hergeleitet (Äquivalenz von `β = Y₁` und `β = Y₀ + Y₁`).** Die in §0 notierte Symmetrie `M(x₀, x₁, x₂) = (x₀, x₁ + x₀, x₂ + x₀)` bildet `β = Y₁` exakt auf `β = Y₀ + Y₁` ab und vertauscht in `s′ = (Y₀+Y₂, Y₂, E′)` lediglich die ersten beiden Spalten (`h₁ ↔ h₂`), während `E, E′, P₀, Q₁, Q₂` und `ℒ = ⟨U_F, f⟩` erhalten bleiben. Die beiden überlebenden `III TRIPLE`-Zeilen stellen daher **ein einziges** Modell dar.

**Zeuge für `III TRIPLE, c_λ = 0, β = Y₁`** (`|A| = 5, |I| = 7, dim = 20`, aus [`check_iii.txt`](antigravity-c12-nr7-unterfaelle/check_iii.txt)):
- `A`: `(typ=1, a=(1,0,0), b=(0,0,1), sig=(0,0,1))`, `(typ=2, a=(0,1,0), b=(0,0,1), sig=(1,1,0))`, `(typ=1, a=(0,1,1), b=(1,1,0), sig=(1,1,1))`, `(typ=2, a=(0,1,1), b=(0,0,1), sig=(0,1,0))`, `(typ=1, a=(0,1,1), b=(1,0,1), sig=(1,0,1))`.
- `I`: `(n=(0,0,1), h=2)`, `(n=(0,1,1), h=4)`, `(n=(0,1,1), h=14)`, `(n=(1,0,0), h=3)`, `(n=(1,0,1), h=1)`, `(n=(1,1,0), h=5)`, `(n=(1,1,1), h=7)`.

---

## 3. Abbruchstelle, fehlende Aussage und Programme

**Verbleibender Kern von C₁₂ Nr. 7 (Rang 3).** Sämtliche `SINGLE`-Fälle (in II und III) sowie `IIa-1 TRIPLE`, `IIa-2 TRIPLE` und 4 der 6 `III TRIPLE`-Modelle sind im gemeinsamen `W₀`-Lift ausgeschlossen. Offen bleiben genau **zwei** `TRIPLE`-Modelle (jeweils mit `E′ = Y₁ + Y₂` und Dreier-Defektatom bei `P₀`):
1. **`IIb TRIPLE`:** `r₄ = E′ = Y₁ + Y₂`, `p = (P₁, Y₂, E′)`, `s = (P₁, Y₂, 0)` (`E′ · T₅ = P₁ T₁ + Y₂ T₂`, `R′ = ((1+ζ)P₁, (1+ζ)Y₂, ζ E′, E′)`).
2. **`III TRIPLE` (`c_λ = 0`, `β ∈ {Y₁, Y₀+Y₁}`):** `s′ = (Y₀+Y₂, Y₂, E′)`, `E′ · T₅ = 0`, `β · T₅ = s′ · T + j₀` (beide `β` äquivalent unter `M`).

**Fehlende Aussage.** Der hier benutzte `W₀`-Lift testet den 11-dimensionalen Quotienten `W₀ = W / ⟨w₀⟩` und die punktweisen Direktheitsschranken, nicht jedoch:
- den vollständigen 12-dimensionalen Lift in `W = W₀ ⊕ ⟨w₀⟩` (einschließlich der zwölften Koordinate `w₀` bzw. `g`),
- die explizite Kompatibilität der drei Produkte `(Q₁, Q₂, Q₃)` des Dreier-Defektatoms bei `P₀` (`P₀ ⊗ R`-Relation in der vierten Koordinate und Verträglichkeit von `T₅(Q_c)` am Punkt `P₀`),
- den vollen 36-dimensionalen Brent-Ausgangsrang auf den `20` guten Paaren, den `3` Dreier-Produkten und den `16` `Ω`-Produkten.

**Programme und gespeicherte Ausgaben** in [`antigravity-c12-nr7-unterfaelle/`](antigravity-c12-nr7-unterfaelle/):
- [`verify_reductions.py`](antigravity-c12-nr7-unterfaelle/verify_reductions.py) / [`verify_reductions.txt`](antigravity-c12-nr7-unterfaelle/verify_reductions.txt): Irreduzibilität von `x³¹ + x³ + 1`, `IIa`-Orbits, `IIa`/`IIb`-`Σ₅`-Vorfilter, `IIb`-Klassifikation, `III`-`h₄′`-Werte auf `supp(U)` und `III`-Orbitzählung (`rk(s′) = 3`).
- [`check_ii.cpp`](antigravity-c12-nr7-unterfaelle/check_ii.cpp) / [`check_ii.txt`](antigravity-c12-nr7-unterfaelle/check_ii.txt): exakter `W₀`-Lift für `IIa-1`, `IIa-2`, `IIb` (`SINGLE` und `TRIPLE`).
- [`check_iii.cpp`](antigravity-c12-nr7-unterfaelle/check_iii.cpp) / [`check_iii.txt`](antigravity-c12-nr7-unterfaelle/check_iii.txt): exakter `W₀`-Lift für alle 9 `III SINGLE`-Fälle und alle 6 `III TRIPLE`-Modelle mit `rk(s′) = 3`.
