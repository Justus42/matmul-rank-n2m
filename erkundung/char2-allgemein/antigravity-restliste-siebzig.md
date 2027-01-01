Außerhalb der Stufen, ungeprüft, kein Status.

# Lesungen der Restliste für die 70 (R2–R6)

**Auftrag:** [auftrag-antigravity-restliste-siebzig.md](auftrag-antigravity-restliste-siebzig.md) (`antigravity-restliste-siebzig`). **Lesestand:** `main` bei `1623d26` (Merge #2252). **Geänderte Datei:** nur diese Zieldatei. Kein Rechenlauf, kein Lean-Bau.

**Belegarten:** *hergeleitet* (hier Schritt für Schritt nachvollzogen), *übernommen* (aus der genannten Datei, nicht neu hergeleitet), *vermutet* (nicht belegt). In Urteilsspalten stehen ausschließlich „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“.

**Kürzel** (wie in [weg-siebzig.md](../weg-siebzig.md)):
- **WD** = [weg-siebzig.md](../weg-siebzig.md)
- **FA** = [fable-beweisarchitektur-m13.md](../moonshots/3213-fanokern/fable-beweisarchitektur-m13.md)
- **OP** = [opus-gegenlesung-produktspann.md](../moonshots/3213-fanokern/opus-gegenlesung-produktspann.md) (#1870)
- **ML** = [chatgpt-gegenlesung-m14-lage.md](chatgpt-gegenlesung-m14-lage.md)
- **DV** = [chatgpt-14-8-d-vier.md](chatgpt-14-8-d-vier.md)
- **LÜ** = [chatgpt-f2-14-8-luecke.md](chatgpt-f2-14-8-luecke.md)
- **OGL** = [opus-gegenlesung-14-8-luecke.md](opus-gegenlesung-14-8-luecke.md) (#2238)
- **OGS** = [opus-gegenlesung-eingaenge-siebzig.md](opus-gegenlesung-eingaenge-siebzig.md) (#2233)
- **OGW** = [opus-gegenlesung-weg-siebzig.md](opus-gegenlesung-weg-siebzig.md) (#2244)
- **AGA** = [antigravity-gegenlesung-weg-siebzig-a.md](antigravity-gegenlesung-weg-siebzig-a.md) (#2241)
- **B** = [chatgpt-bueschel-14-7.md](chatgpt-bueschel-14-7.md)
- **B-GL** = [opus-gegenlesung-bueschel-14-7.md](opus-gegenlesung-bueschel-14-7.md) (#2010)
- **LF** = [opus-binaerer-schritt-m10-12.md](../a10-a12/opus-binaerer-schritt-m10-12.md)
- **RP** = [chatgpt-restprofile-9-11.md](chatgpt-restprofile-9-11.md)

---

## Teil 1: Urteil

### 1.0 Urteilstafel

| Posten | Gegenstand | Urteil | Belegart |
|---|---|---|---|
| **R2** | (K2)–(K4), (K6)–(K8) in FA §6.1 und Übertrag auf `m = 14` in ML §4.1 K2 | trägt mit Präzisierung | hergeleitet (Eingänge `(K1)`, `(H2)`, `(H5)`, `(K5)` übernommen) |
| **R3** | E55: normierte gegen rohe Syzygien (DV §1.1, §4, §6.2; vgl. LÜ §3.1) | trägt mit Präzisierung | hergeleitet |
| **R6** | E25: Koszul-Schritte in DV §4 außerhalb von `j(U) = 2` (vgl. LÜ §3.1) | trägt mit Präzisierung | hergeleitet |
| **R4** | Lemma F (LF §1) bei `m = 14` an fester nichtbinärer Farbe (B-GL §1.1, Teil von E15) | trägt mit Präzisierung | hergeleitet |
| **R5** | RP §0: `dim A = d`, `dim L₀ = g + d`, `dim C = 3m + g + d` (Bedarf in `B1–B41` und Herleitung) | trägt mit Präzisierung | hergeleitet |

Kein Posten trägt nicht. Die einzelnen Präzisierungen und die Abgrenzung der betroffenen Blätter stehen in §§1.1–1.4.

---

### 1.1 R2: (K2)–(K4), (K6)–(K8) in FA §6.1 und Übertrag auf `m = 14` (ML §4.1 K2)

**Rahmen bei `m = 14` (hergeleitet aus übernommenen Eingängen):** In Profil `14.3` mit `θ ≥ 1` gelten `m = 14`, `r = 5m − 1 = 69`, `dim V = r − 3m = 27 = 2m − 1`, `g = 0`, `B = B₁ × B₂ × B₃ ⊆ V`, `β = dim B`, `π′ = 2m − 1 − β = 27 − β`, `B^E = B₁ + B₂ + B₃ ⊆ E`, `dim E = 3m = 42`. Nach `(K1)` (übernommen, AGA §1) ist die Summe `B₁ + B₂ + B₃` direkt, also `dim B^E = β`. Nach Satz I und `(H5)` (übernommen, AGA §1) gilt `d = 1` in jeder Basis von `14.3` mit `θ ≥ 1`.

| Aussage | Urteil | Begründung und Belegart |
|---|---|---|
| **(K2) Paarbasis** (FA Z. 160; ML §4.1 K2) | trägt mit Präzisierung | **Hergeleitet.** Bildet man die `2β` Paarprodukte über einer **reinen Basis von `B`**, so ist ihr Bild unter `Π` gleich `B` (`dim β`), und ihr Kernanteil liegt in `τ(B^E)` (für jedes Paarglied ist `ℓ₁ ∈ {0, P}` und `ρ₂ ∈ {0, y}`, also `ℓ₁ ρ₂ᵀ ∈ {0, P ⊗ y} ⊆ B^E`; nach `(H2)` liegt umgekehrt jedes `τ_{P⊗y}` mit `(P ⊗ y)_c ∈ B_c` im Paarspann). Wegen `dim B^E = β` (`(K1)`) hat der Paarspann `P_span` Dimension `2β`, die `2β` Paarglieder sind unabhängig. Da `Π⁻¹(V) = R` von Rang-eins-Tensoren aufgespannt wird (`dim R = r = 5m − 1`), ergänzen `r − 2β = (5m − 1) − 2(2m − 1 − π′) = m + 1 + 2π′` weitere Rang-eins-Tensoren (Kernterme) zu einer Basis von `R`; bei `m = 14` sind das `15 + 2π′`. **Präzisierung:** Die Wahl über einer *reinen Basis von `B`* steht in ML §4.1 K2 (bei `(K6)`), sollte aber bereits in `(K2)` genannt werden (wie in OP #1870 zu `(H4)`). |
| **(K3) Inaktive Kernterme sind Ω-Stellen** (FA Z. 161) | trägt | **Hergeleitet.** Ein Y-Produkt `t` der Klasse `c′` hat `ℓ_{c′} = 0`, `ℓ_c = ℓ_{c″} = P` und Pfad `(P ⊗ x)_c + (P ⊗ y)_{c″}`. Liegt dieser Pfad in `B = ∏ B_d`, so liegen `(P ⊗ x)_c ∈ B_c` und `(P ⊗ y)_{c″} ∈ B_{c″}` einzeln in `B`. Für jeden reinen Vektor `w ∈ B_d` liegt das zugehörige Paarglied `g_{c′}(w)` der Klasse `c′` im Paarspann `P_span` über einer reinen Basis von `B` (schreibt man `w = Σ α_i w_i` aus der reinen Basis, stimmen `g_{c′}(w)` und `Σ α_i g_{c′}(w_i)` im Pfadvektor und im Kreuzbild `N^(c′,c″)` überein). Das Y-Produkt ist `g_{c′}((P ⊗ x)_c) + g_{c′}((P ⊗ y)_{c″}) ∈ P_span` (gleiches `A`, `B` addiert sich), im Widerspruch zur Basisunabhängigkeit. Hängt nicht an `m`. |
| **(K4) Klassen inaktiver Kernterme mod `B^E` unabhängig** (FA Z. 162–163) | trägt mit Präzisierung | **Hergeleitet.** Der Spann von `P_span` und den `k₀` inaktiven Kerntermen `t_1, …, t_{k₀}` hat Dimension `2β + k₀` und `Π`-Bild `B` (`dim β`), also Schnitt `τ(E) ∩ (P_span + ⟨t_1, …, t_{k₀}⟩)` der Dimension `β + k₀`, wobei `P_span ∩ τ(E) = τ(B^E)` (`dim β`). Zu jedem `t_j` existiert `p_j ∈ P_span` mit `t_j + p_j = τ(e_j) ∈ τ(E)` und `e_j = N(t_j + p_j) ≡ ℓ₁(t_j) ρ₂(t_j)ᵀ (mod B^E)` (da die gekreuzten Tensoren aller Paarglieder in `B^E` liegen). Die `t_j + p_j` sind modulo `P_span` unabhängig. Da `N: τ(E) → E` bijektiv ist (`N ∘ τ = id_E`, Produktunabhängigkeit `B-040`, übernommen), sind die Restklassen `e_j + B^E ∈ E/B^E` linear unabhängig. **Präzisierung:** „`N` ist bijektiv auf `E`“ in FA Z. 163 meint `N: τ(E) → E` (Produktunabhängigkeit `B-040`). |
| **(K6) Aktive Kernterme und linke Matrizen** (FA Z. 166; ML §4.1 K2 Z. 157) | trägt mit Präzisierung | **Hergeleitet.** Aus `m + 1 + 2π′` Kerntermen und `(K5): k₀ ≤ m` (für `m = 14` übernommen aus ML §4.1 K1 / AGA §3, `E36`) folgen mindestens `1 + 2π′` aktive Kernterme. Für jede linke Matrix `A ≠ 0` hat `𝒴_A → V/B` als Kern den inaktiven Teil; wegen `dim(V/B) = π′` hat `𝒴_A` modulo dem inaktiven Teil höchstens Dimension `π′`. **Präzisierung:** Wie OP #1870 und ML §4.1 K2 vermerken, dürfen in einer *beliebigen* Paarbasis zwei aktive Terme derselben linken Matrix dieselbe Restklasse mod `B` haben. Erst in einer Paarbasis über einer reinen Basis von `B` mit **maximalem `k₀ = κ₀`** sind die aktiven Terme je `A` modulo `B` unabhängig (sonst ersetzt man `A ⊗ B₂` durch den inaktiven Ω-Term `A ⊗ (B₁ + B₂)` und erhöht `k₀`), sodass höchstens `π′` auf ein `A` fallen. Dann erzwingt `1 + 2π′ > 2π′` mindestens drei verschiedene linke Matrizen für jedes `π′ ≥ 1`. Bedingt auf `(K5)`. |
| **(K7) `θ ≤ 2π′`** (FA Z. 167) | trägt | **Hergeleitet.** Mit `V = B ⊕ W_def` (`dim W_def = π′`) gilt `D_c = pr_c(V) = B_c + pr_c(W_def)`, also `dim D_c ≤ dim B_c + π′`. Summation über `c = 1, 2, 3` ergibt `dim V̂ ≤ β + 3π′`, somit `θ = dim V̂ − dim V ≤ (β + 3π′) − (β + π′) = 2π′`. Unabhängig von `m`. |
| **(K8) `π′ = d + ρ_x`** (FA Z. 168; ML §4.1 K2 Z. 152–155) | trägt mit Präzisierung | **Hergeleitet.** In einer Paarbasis über einer reinen Basis von `B` liefern beide Glieder jedes der `β` Paare denselben Vektor `κ(v) P_i ⊗ w_i` bis auf einen Skalar ≠ 0 (`w_i` unabhängig in `V`). Zusammen mit den `m + 1 + 2π′` Kerntermen ergibt die Rangzählung von `C` (Satz I, `g = 0`): `dim C = β + (m + 1 + 2π′) − ρ_x = (2m − 1 − π′) + (m + 1 + 2π′) − ρ_x = 3m + π′ − ρ_x` mit `ρ_x ≥ 0`. Abgleich mit `dim C = 3m + d` (R5) gibt `π′ = d + ρ_x`. Bei `m = 14` (14.3, `θ ≥ 1`) gilt `42 + π′ − ρ_x = 43`, also `π′ = 1 + ρ_x`. **Präzisierung:** Gilt nur in einer Paarbasis über einer *reinen Basis von `B`*; wegen `d = 1` in jeder Basis ist `ρ_x = π′ − 1` dort festgelegt (wie OP #1870). ML §4.1 K2 grenzt korrekt ab, dass `(A1)–(A6)` aus FA §6.2 nur bei `π′ = 1` (und `f₁ ≤ 1`) gelten. |

**Blätter danach (R2):** Für `R2` stehen **alle 18 Blätter `B24–B41`** nicht mehr auf ungelesenen Teilen von `(K2)–(K4), (K6)–(K8)` (relativ zu `E36` für `(K5)` und `B-040`). In WD §3.2 bleibt für `B24–B41` damit nur noch `R1` (E9, Hopcroft–Kerr / Lean-Paket J9) offen (sowie R5, siehe §1.4).

---

### 1.2 R3 und R6: DV §1.1, §4, §6.2 im Vergleich mit LÜ §3.1

#### R3 (E55): Identifikation normierter und roher Syzygien (DV §1.1, §4, §6.2)

**Hergeleitet (exakte Bijektion):** Sei `F = F₂(v₁/v₀)` (ggf. nach Konstantenkörpererweiterung), `v = (v₀, v₁)` generisch, `ℓ_t(v) = A_t v ∈ A ⊗ F`, `ρ_t(v) = B_tᵀ J₂ v ∈ X ⊗ F`. Wähle eine äußere Basisänderung `M ∈ GL₃(F)` mit `λ_t := (M ℓ_t(v))_0 ≠ 0` für alle `t = 1, …, r`, und setze `Λ := diag(λ₁, …, λ_r)`. Im skalierten Rahmen sind `a_t = λ_t⁻¹ M ℓ_t(v)` (so `a_{t,0} = 1`), `α′_t(A) = α_t(M⁻¹ A T) / λ_t`, `C′_t = λ_t M C_t`.

1. **Roh gegen skaliert im Ausgabekern:** Wegen `∑_t s′_t C′_t = M ∑_t (λ_t s′_t) C_t` und Invertierbarkeit von `M` gilt `s′ ∈ K′ ⇔ Λ s′ ∈ K ⊗ F` (`K = ker([C_t]_t)`). Da `Λ` diagonal und invertierbar ist und sowohl `K` als auch `F^Ω` über `F₂` definiert sind, folgt exakt `U := K′ ∩ F^Ω = Λ⁻¹((K ∩ F₂^Ω) ⊗ F) = Λ⁻¹(U_r ⊗ F)`.
2. **Lineare Syzygien von `U`:** Setze für `k_t ∈ A* ⊗ F` und `u_t ∈ F³` den Wechsel `u_t := λ_t⁻¹ M⁻ᵀ k_t` (bzw. `k_t = λ_t Mᵀ u_t`). Dann gilt `a_t · u_t = λ_t⁻¹ (M ℓ_t(v)) · (λ_t⁻¹ M⁻ᵀ k_t) = λ_t⁻² (ℓ_t(v) · k_t)`. Wegen `λ_t ≠ 0` liefert das eine exakte `F`-lineare Bijektion
   `{ (u₀, u₁, u₂) ∈ U³ : ∑_i a_i u_i = 0 }  ≅  { k ∈ (U_r ⊗ F)³ : ℓ_t(v) · k_t = 0 ∀ t }`.
   In Kreuzproduktform gilt `Mᵀ ((M ℓ_t) × r′) = (det M) (ℓ_t × M⁻¹ r′)` (Prüfung über Skalarprodukt mit `ℓ_t` und `M⁻¹ r′`); daher überträgt sich `u_t = L_t (a_t × r′)` genau zu `k_t = L_t (ℓ_t(v) × r)` mit `r = (det M) M⁻¹ r′`.
3. **Prüfung der drei Stellen in DV (und LÜ §3.1):**
   - **DV §1.1 (Z. 47–50):** Für `T ∈ K₁ ⊗ F` ist `T_i(v) ∈ K ⊗ F`, also `u_i := Λ⁻¹ M⁻ᵀ T_i(v) ∈ K′ = S` (hier **`g = 0`**). Auf `Y` ist `A_t v = κ_t(v) p_t`, `A_t w = κ_t(w) p_t`, `b₀(t) = (M A_t w)_0 / (M A_t v)_0 = κ_t(w) / κ_t(v)` (das `(M p_t)_0` kürzt sich weg, es ist ≠ 0 wegen `λ_t ≠ 0`) und `T_t(z) = κ_t(z) k′_t`. Damit ist `b₀(t) u_t = λ_t⁻¹ M⁻ᵀ T_t(w)`, und wegen `T_i(w) ∈ K ⊗ F` (Grad 1 in `z`) folgt `(b₀ u_i)_Y ∈ S_Y`, also `u_i ∈ ℒ`. Für `T(v) = 0` ist `T = (v × z) k` mit `k` konstant in `z`; Koprimität von `κ_t(z)` und `v × z` erzwingt `k_Y = 0`, also `k ∈ K₀ ⊗ F`. Umgekehrt liefert jedes `k ∈ K₀` über `u = Λ⁻¹ M⁻ᵀ k` injektiv eine lineare Syzygie von `U` (wegen `dim_F(K₀ ⊗ F) = dim_{F₂} K₀`). Damit `b ≤ j(U)` und `dim K₁ ≤ j(ℒ) + b`. **Präzisierung:** Die Herleitung benutzt `g = 0` (`Λ⁻¹(K ⊗ F) = K′ = S`). Der *letzte Satz* von DV §1.1 (`K₁^Ω = P₁(z) K₀`) gehört nicht zu E55 und bleibt abgelehnt (OGS A2).
   - **DV §4 (Z. 189) und LÜ §3.1 (Z. 135–139):** Aus `U = ⟨Q⟩ ⊕ L · P₁` (`L ∈ J \ {0}`) folgt `u_t = L_t (a_t × r′)`, also nach obigem Wechsel `k_t = L_t (ℓ_t(v) × r)`. In DV §4 gilt für `k ∈ K₀` zusätzlich `k_t ⊥ im A_t = span(ℓ_t(v), A_t w)` auf Ω, also `r ∈ im A_t` auf dem Träger von `L` (in DV Z. 189 als „zweite Orthogonalität zu `b_t`“ bezeichnet). In LÜ §3.1 gilt entsprechend für `W_G(v)_t = ℓ_t(v) × G ρ_t(v) ∈ (U_r ⊗ F)³` (auf `Y` ist `W_G = 0` wegen `u = 4`): `W_G(v)_t = L_t (ℓ_t(v) × r_G) = ℓ_t(v) × (r_G ψ(ρ_t(v)))` mit `L_t = ψ(ρ_t(v))` (`L ∈ J = im Q`, unabhängig vom äußeren Basiswechsel `M`), also `G − r_G ψ ∈ H(v)`. *(Hinweis: Auch `W_G(v)` transformiert als Kovektor mit `M⁻ᵀ`, weil `M ℓ_t × M G ρ_t = (det M) M⁻ᵀ (ℓ_t × G ρ_t)`.)*
   - **DV §6.2 (Z. 236–242):** Für `k ∈ K₀` mit `k_t ∈ a^⊥` auf Ω wähle `M ∈ GL₃(F)` mit `M a = e₂` und `(M ℓ_t(v))_0 ≠ 0` für alle `t` (**Präzisierung:** existiert über unendlichem `F`, da `a^⊥ ∩ (im A_t)^⊥` für jedes `t` Dimension ≤ 1 < 2 = `dim a^⊥` hat). Dann ist `u_t = λ_t⁻¹ M⁻ᵀ k_t ∈ U` orthogonal zu `e₂` (`u₂ = 0`). Aus `a₀ u₀ + a₁ u₁ = 0` in `S = H P₂` hebt man nach `H ⊗ P₂`: `X₀ F + X₁ G = R · P₂`. Reduktion mod `(X₀, X₁)` mit `R = (X₀, X₁, X₂, 0, 0)` ergibt `P₂ ∈ (X₀, X₁)`, sodass nach Verschieben um `R`-Vielfache `X₀ F + X₁ G = 0` frei gilt, also `F = X₁ L`, `G = X₀ L` mit `L ∈ H ⊗ P₁` (und `L ∈ J` wegen `k_H = m`). Das liefert `u_t = L_t (a_t × e₂)` und nach Rücktransformation `k_t = (det M) L_t (ℓ_t(v) × a)`. (Die Konstante `det M ≠ 0` wird in `L` absorbiert.) Injektivität folgt aus `a_t × e₂ ≠ 0` auf Ω (da `rk A_t = 2` und `v` generisch, sodass `M ℓ_t(v) ∉ ⟨e₂⟩`).

**Urteil R3 (E55):** **trägt mit Präzisierung** (expliziter Transformationssatz `u_t = λ_t⁻¹ M⁻ᵀ k_t`, Bedingung `g = 0` für `S = K′` in DV §1.1, Existenz von `M` mit `M a = e₂` und `λ_t ≠ 0` über unendlichem `F` in DV §6.2; Abgrenzung gegen den letzten Satz von DV §1.1).

#### R6 (E25): Koszul-Schritte in DV §4 außerhalb von `j(U) = 2` (Vergleich mit LÜ §3.1)

**Hergeleitet (alle Schritte von DV §4 Z. 173–189, Charakteristik 2):** Voraussetzungen aus D §3.1 (übernommen): `m = 14, r = 69, n = 5, g = 0, d = 2, k_H = 14`, `R = (X₀, X₁, X₂, 0, 0)` (Rang 3), `Q = Q_R = (X₀², X₁², X₂², 0, 0) ∈ U`, quadratischer Formalkern `R P₁`, kubischer Formalkern `R P₂`, `dim U = 4`, `j(U) = 3`. Ergänze `Q` durch `f₀, f₁, f₂` zu einer Basis von `U` (gehoben in `P₂⁵`).

1. **Keilabbildung und Injektion (DV Z. 173–177):** `R ∧ Q` hat die drei Komponenten `X₀X₁(X₀+X₁), X₀X₂(X₀+X₂), X₁X₂(X₁+X₂)` mit `ggT = 1` in `F[X₀, X₁, X₂]`. Ist `R ∧ F` rational proportional zu `R ∧ Q`, so teilt der Nenner alle drei Komponenten (ist also konstant), und aus Gradgleichheit folgt `R ∧ (F + c Q) = 0`, wegen Primitivität von `R` also `F ≡ c Q (mod R P₁)`. Daher sind `w_i := (R ∧ f_i) ∧ (R ∧ Q)` (`i = 0, 1, 2`) über `F` unabhängig. Eine lineare Syzygie `L_Q Q + Σ L_i f_i ∈ R P₂` ergibt `Σ L_i w_i = 0`; aus `L₀ = L₁ = L₂ = 0` folgt `L_Q (R ∧ Q) = 0`, also `L_Q = 0`. Die Projektion auf `(L₀, L₁, L₂)` ist injektiv, somit `dim Syz₁(w₀, w₁, w₂) ≥ 3`.
2. **Rang-eins-Klassifikation der `w_i` (DV Z. 179):** Über `F(X₀, X₁, X₂)` hat `(w₀, w₁, w₂)`:
   - bei Rang 3 keine Syzygie;
   - bei Rang 2 einen eindimensionalen Syzygienraum mit primitivem Generator `(p₀, p₁, p₂)` von Grad `δ ≥ 0`; für `δ ≥ 1` gibt es höchstens eine lineare Syzygie, für `δ = 0` eine konstante Relation der `w_i` (Widerspruch).
   Also Rang 1: schreibe `w_i = h_i · g` mit `g` primitiv und homogenen skalaren `h₀, h₁, h₂` ohne gemeinsamen Faktor (`F`-unabhängig). Zwei `F`-unabhängige lineare Syzygien `L, L′` von `h` sind rational unabhängig (sonst `p L = q L′` mit koprimen `p, q` vom Grad 1, also `p | L′`, `L′ = p c` mit konstantem `c ≠ 0` und `c · h = 0`, Widerspruch). Daher ist `L × L′ ∈ P₂³` ungleich 0 und rational proportional zu `h`. Wegen `ggT(h₀, h₁, h₂) = 1` gilt `L × L′ = q · h`, also `deg h ≤ 2`. Grad 0 ist unmöglich (drei unabhängige Konstante). Bei Grad 2 wäre `q` konstant; für eine dritte unabhängige Syzygie `L″` gäbe `L × L″ = q′ h` die rationale Abhängigkeit `L × (L″ + (q′/q) L′) = 0`, wieder eine konstante Relation (ebenso falls `L × L″ = 0`). Also `deg h = 1`. Nach `F`-linearem Basiswechsel von `(f₀, f₁, f₂)` gilt `(h₀, h₁, h₂) = (X₀, X₁, X₂)`.
3. **Koszul-Stufe 1 (Grad 1, DV Z. 181–185):** Da `j(U) = 3` injektiv in den dreidimensionalen Syzygienraum von `(X₀, X₁, X₂)` abbildet, heben sich alle drei Koszul-Syzygien nach `U`: `X_j f_i + X_i f_j ≡ L_{ij} Q (mod R)` (`0 ≤ i < j ≤ 2`, `L_{ij} ∈ P₁`). Die Dreiecksidentität `X₀(X₂f₁+X₁f₂) + X₁(X₂f₀+X₀f₂) + X₂(X₁f₀+X₀f₁) = 0` (Char. 2) erzwingt `(X₀ L₁₂ + X₁ L₀₂ + X₂ L₀₁) Q ∈ R P₂`; Keilprodukt mit `R` und `R ∧ Q ≠ 0` liefern `X₀ L₁₂ + X₁ L₀₂ + X₂ L₀₁ = 0`. Reduktion mod `X₀` ergibt `X₁ L₀₂ + X₂ L₀₁ ≡ 0 (mod X₀)`, wegen Koprimität von `X₁, X₂` und Grad 1 also `L₀₁ ≡ a₀ X₁`, `L₀₂ ≡ a₀ X₂ (mod X₀)` mit `a₀ ∈ F`, mithin `L₀₁ = a₀ X₁ + a₁ X₀`, `L₀₂ = a₀ X₂ + a₂ X₀` (`a₁, a₂ ∈ F`). Einsetzen ergibt `X₀(L₁₂ + a₂ X₁ + a₁ X₂) = 0`, also `L₁₂ = a₁ X₂ + a₂ X₁`. Insgesamt `L_{ij} = a_i X_j + a_j X_i`. Nach Ersetzen `f_i ↦ f_i + a_i Q` gilt `X_j f_i + X_i f_j ≡ 0 (mod R)`.
4. **Koszul-Stufe 2 (Grad 2, DV Z. 185–188):** Im freien Modul `F[X₀, X₁, X₂]⁵` lautet das `X_j f_i + X_i f_j = Q_{ij} R` mit `Q_{ij} ∈ P₂`. Dieselbe Dreiecksidentität und `R ≠ 0` geben `X₀ Q₁₂ + X₁ Q₀₂ + X₂ Q₀₁ = 0`. Reduktion mod `X₀` gibt wegen Koprimität von `X₁, X₂` und Grad 2 eine Linearform `L₀` mit `Q₀₁ = X₁ L₀ + X₀ L₁`, `Q₀₂ = X₂ L₀ + X₀ L₂` (`L₁, L₂ ∈ P₁`); Einsetzen und Kürzen durch `X₀` geben `Q₁₂ = X₁ L₂ + X₂ L₁`. Insgesamt `Q_{ij} = X_j L_i + X_i L_j`. Verschieben `f_i ↦ f_i + L_i R` (ändert die Klasse mod `R P₁` nicht) liefert `X_j f_i = X_i f_j` frei. Komponentenweise folgt `f_i = X_i L` für einen linearen Vektor `L ∈ H ⊗ P₁`, dessen Bild in `J = H P₁` ungleich 0 ist (sonst `L ∈ F · R`, also `f_i ∈ R P₁`). Damit `U = ⟨Q⟩ ⊕ L · P₁`, `L ∈ J \ {0}`.
5. **Schluss `j(U) = 3 ⇒ b ≤ 1` (DV Z. 189):** Mit R3 hat jedes `k ∈ K₀` die Form `k_t = L_t (ℓ_t(v) × r)` (`r ∈ F³` eindeutig, da `L_t ≠ 0` auf mindestens zwei unabhängigen `ℓ_t(v)`). Die Orthogonalität zu `im A_t` auf Ω erzwingt `r ∈ ⋂_{t ∈ supp(L)} im A_t`. Hätte dieser Durchschnitt Dimension 2, so annihiliert eine feste Linearform `α ∈ A* \ {0}` alle `ℓ_t(v)` auf `supp(L)`, also `(∑ α_i X_i) L = 0` in `S = H P₂`; das gibt `(∑ α_i X_i) ℓ(X) = q(X) R(X)` in `F[X₀, X₁, X₂]⁵` (`q ∈ P₁`). Da `∑ α_i X_i` nicht alle Komponenten von `R = (X₀, X₁, X₂, 0, 0)` teilt, teilt es `q`, also `q = c (∑ α_i X_i)`, `ℓ(X) = c R(X)`, `L = 0` in `J`, Widerspruch. Also `b = dim K₀ ≤ 1`.

**Abgleich mit LÜ §3.1 (Z. 133):** Die elementare Koszul-Rechnung in LÜ §3.1 (Reduktion mod `X₀` für `Q_{ij}`, dieselbe Rechnung bei Grad 0 für `L_{ij}`) stimmt mit den Schritten 3–4 wörtlich überein. LÜ §3.1 übernimmt die Schritte 1–2 (Keilabbildung und Rang-eins-Klassifikation) aus DV §4; sie sind oben vollständig nachvollzogen.

**Präzisierung (wie OGS A8/A9):** Der letzte Absatz von DV §4 (Z. 191, Folgerung „`h ≤ 7`, bei `h = 7` dann `b = 2` und `j(U) = 2`“) benutzt nicht die Koszul-Schritte, sondern die abgelehnte Ungleichung `h − 5 ≤ b` (OGS A8). In LÜ §3.1 wird diese Folgerung ohne A8 ersetzt.

**Urteil R6 (E25):** **trägt mit Präzisierung** (beide Koszul-Stufen sowie die vorgelagerte Rang-eins-Klassifikation und `j(U) = 3 ⇒ b ≤ 1` sind lückenlos; abzugrenzen ist nur die A8-abhängige Folgerung in DV Z. 191).

**Blätter danach (R3 und R6):** Nach R3 und R6 stehen **`B21–B23`** nicht mehr auf ungelesenen Teilen von `E55` oder `E25` (auch R5 ist in §1.4 abgedeckt; andere Eingänge wie R1 betreffen `B21–B23` nicht).

---

### 1.3 R4: Lemma F (LF §1) bei `m = 14` an fester nichtbinärer Farbe (B-GL §1.1, Teil von E15)

**Hergeleitet (LF §1.1–1.3):** Sei `(α_t, β_t, C_t)_{t=1}^r` eine Zerlegung von `⟨3, 2, m⟩` über `F₂` (`m = 14, r = 69`), `K ⊇ F₂` ein Körper der Charakteristik 2, `x₀, x₁, x₂` eine Basis von `K³`, `v ∈ K²`, `w ∈ K² \ {0}` mit `vᵀ w = 0`, `λ_{i,t} = α_t(x_i vᵀ)` mit `λ_{0,t} ≠ 0` für alle `t`, `a_i = (λ_{i,t}/λ_{0,t})_t`, `J(y) = (β_t(w yᵀ))_t` und `κ = (v^{[2]})ᵀ w`.

1. **Beweis von Lemma F:** Aus `∑_{i=0}^2 a_i² · J(y_i) = 0` folgt nach Multiplikation mit `λ_{0,t}²`: `∑_i λ_{i,t}² β_t(w y_iᵀ) = 0`. Weil die Koeffizienten von `α_t` in `F₂` liegen (`c² = c`) und `char K = 2` (Quadrieren additiv), gilt `λ_{i,t}² = α_t(x_i^{[2]} (v^{[2]})ᵀ)` (auch über nicht perfekten Körpern). Multiplikation mit `C_t`, Summation über `t` und Anwendung der Brent-Identität über `K` ergeben `κ · ∑_i x_i^{[2]} y_iᵀ = 0`. In Charakteristik 2 ist `det(X^{[2]}) = (det X)² ≠ 0` (alle Vorzeichen sind `1`, Quadrieren ist additiv), also sind `x₀^{[2]}, x₁^{[2]}, x₂^{[2]}` unabhängig. Mit `κ ≠ 0` folgt `y₀ = y₁ = y₂ = 0`.
2. **Injektivität von `J(·)` und `(F1)–(F4)`:** Aus `J(y) = 0` folgt durch Brent `A (w yᵀ) = 0` für alle `A ∈ K^{3×2}`; da `w ≠ 0`, ist `y = 0`. Damit `dim J = m` an jedem `v ≠ 0`. Weiter folgen `H ∩ a₁⁻¹ H = 0` (`(F1)`), `s = dim V₀ = 0` (`(F2)`), `2n ≤ m` (`(F3)`) und `D_J = D_H = 0` (`(F4)`) ohne Abhängigkeit von `m`, `r` oder einem bewegten Rahmen.
3. **Anwendung an fester nichtbinärer Farbe `v = (v₀, v₁) ∈ K² \ {0}` (`[v₀ : v₁] ∉ P¹(F₂)`):**
   - Wegen `vᵀ w = 0`, `w ≠ 0` ist `w = c (v₁, v₀)` (`c ∈ K^×`), also `κ = c v₀ v₁ (v₀ + v₁) ≠ 0`, da `v₀ ≠ 0`, `v₁ ≠ 0`, `v₀ ≠ v₁`.
   - Jedes `A_t ∈ F₂^{3×2} \ {0}` hat `A_t v ≠ 0` (bei Rang 2 trivial; bei Rang 1 ist `ker A_t` über `F₂` definiert und enthält keinen nichtbinären Punkt).
   - **Präzisierung 1 (Körpererweiterung bei `λ_{0,t} ≠ 0`):** B-GL Z. 55 schreibt „nach geeigneter äußerer Basiswahl“. Über `F₄` selbst hat `PG(2, 4)` nur `21 < 69 = r` Punkte, sodass die Hyperebenen `(A_t v)^⊥` dort alle Punkte überdecken können. Die Wahl einer Basis `x₀, x₁, x₂` mit `x₀ᵀ (A_t v) ≠ 0` für alle `t` ist über einem hinreichend großen (z. B. unendlichen) Erweiterungskörper `K ⊇ F₄` immer möglich (so formuliert es B §1.1 Z. 53). Da die betrachteten Dimensions- und Rangbedingungen über `F₄` definiert sind, ändern sie sich beim Übergang `F₄ ⊆ K` nicht.
   - **Präzisierung 2 (K1 in B-GL Z. 63, `K35a` an fester Farbe):** B-GL Z. 63 schreibt: „Aus `c(a_t) h_t = 0` für alle `t` folgt durch Quadrieren `∑_i c_i² a_{i,t}² h_t = 0`.“ Wörtliches Quadrieren ergibt `∑_i c_i² a_{i,t}² h_t² = 0` (nicht `h_t`). Der Schluss stimmt dennoch über eine Umformulierung: Wo `h_t ≠ 0`, erzwingt `c(a_t) h_t = 0` im Körper `K` bereits `c(a_t) = 0`, also `c(a_t)² = ∑_i c_i² a_{i,t}² = 0`; erneutes Multiplizieren mit `h_t` liefert `∑_i c_i² a_{i,t}² h_t = 0` für *alle* `t`. Lemma F gibt dann `c_i² y = 0` für `i = 0, 1, 2`; bei `h ≠ 0` (`y ≠ 0`) folgt `c = 0`.

**Urteil R4 (Teil von E15):** **trägt mit Präzisierung** (Erweiterungskörper `K ⊇ F₄` für `λ_{0,t} ≠ 0`; in B-GL K1 den Linearfaktor `c(a_t)` auf `supp(h)` quadrieren statt die ganze Gleichung).

**Blätter danach (R4):** **`B4–B5`** (`14.7`) stehen danach nicht mehr auf ungelesenen Teilen von Lemma F (und damit von `E15` insgesamt, da `Θ` und Normalenrang schon durch OGW §1.3 / B-GL §1.1 abgedeckt sind).

---

### 1.4 R5: RP §0 (`dim A = d`, `dim L₀ = g + d`, `dim C = 3m + g + d`)

**Schritt 1 — Braucht ein Blatt `B1–B41` diese Gleichungen? (hergeleitet aus den Eingangslisten, übernommen):** **Ja**, alle drei werden (direkt oder über die gemeinsamen Rahmen-Eingänge) gebraucht:
- **`dim C = 3m + g + d`:** direkt in `opus-m14-f2-lage.md` §1.1 (`E10`, alle Blätter `B1–B41`), in FA §0 (`E11`, `B3–B5, B24–B41`), in `chatgpt-f2-kubik-m12-15.md` §1 (`E10`), in `chatgpt-14-7-ziel-b.md` §0 und `gegenlesung-paarzahl.md` Z. 38 (`B4–B5`), in `chatgpt-14-8-bueschel.md` §0 (`B6–B23`, über `dim C_Y = dim C − 15 − u − d_Ω`) sowie in `(K8)` (`B24–B41`).
- **`dim L₀ = g + d`:** über `fable-beweisarchitektur.md` K3 (`E12`: `dim ker(π b₀ | K′) = g + d`, `B1–B3, B24–B41`) und über `q ≤ g + d` in `E10`, `B4–B23`, `B24–B41`.
- **`dim A = d`:** zitiert über RP §0 (1) in `chatgpt-14-7-ziel-b.md` §0 (`B4–B5`), `chatgpt-14-8-bueschel.md` §0, `chatgpt-14-8-d-eins.md` §0, `chatgpt-14-8-d-vier.md` §0 (`B6–B23`) sowie als Eingang für die Schranken `ε ≤ g + 2d`, `σ ≤ d + p` in RP §0 (3).

*(Hinweis, übernommen: `antigravity-gegenlesung-m17-eingaenge.md` §§2–3 hatte die drei Gleichungen bereits nachvollzogen und mit `paket-1/SlopeBrentFixed.lean:163–183` (`xi_map_Kpp`, `finrank_S_inf_L0`) abgeglichen; weil `RP` §0 selbst sie nur als „übernommen (Quelle)“ ohne Beweis druckt, folgt die eigenständige Herleitung hier.)*

**Schritt 2 — Lesung und Herleitung (hergeleitet):** In RP §0 (Z. 15–28) gelten im bewegten SC/FE-Rahmen `F = k(z)` mit `a = (1, a₁, a₂)`, `b = (b₀, b₁, b₂)`, `c_i = b_i − a_i b₀` (daher `c₀ = 0` und `c_i J ⊆ K″ = C`), `dim K′ = r − 3m`, `dim S = r − 3m − g`, `S ⊆ K′`, `ρ_J = dim J³₀ = 3m − dim S`, `V = K′ ⊕ Θ(J³)` mit `Θ`-Injektivität auf ganz `J³`, `Z = Θ(J³₀)` (`dim Z = ρ_J`, `Z ∩ K′ = 0`, `Z ⊆ C`):

1. **`dim C = 3m + g + d`:** Mit `d := dim(C / (K′ ⊕ Z))` und `K′ ∩ Z = 0` folgt `dim C = dim K′ + ρ_J + d = (r − 3m) + (3m − (r − 3m − g)) + d = 3m + g + d`.
2. **`dim L₀ = g + d`:** Betrachte `φ := P ∘ mul(b₀) : K′ → V/C` mit `ker φ = L₀`. Jedes `v ∈ V` zerfällt als `v = k + Θ(j)` (`k ∈ K′ ⊆ C`, `j ∈ J³`). Wegen `Θ(j) − b₀ σ(j) = c₁ j₁ + c₂ j₂ ∈ C` gilt `v ≡ b₀ σ(j) (mod C)` mit `σ(j) ∈ S ⊆ K′`. Also ist `φ` surjektiv auf `V/C` (sogar `φ|_S` ist surjektiv). Rang-Nullität gibt `dim L₀ = dim K′ − dim(V/C) = (r − 3m) − (r − (3m + g + d)) = g + d`.
3. **`dim A = d`:** Da bereits `φ|_S : S → V/C` surjektiv ist mit Kern `S ∩ L₀ = A`, folgt sofort `dim A = dim S − dim(V/C) = (r − 3m − g) − (r − 3m − g − d) = d` (gleichwertig über `Ξ: V → S`, `k + Θ(j) ↦ σ(j)`, mit `Ξ(C) = S ∩ L₀` und `ker Ξ = K′ ⊕ Z ⊆ C`, wie in `SlopeBrentFixed.lean`, `xi_map_Kpp` / `finrank_S_inf_L0`).

Alle drei Gleichungen sind charakteristikfrei.

**Urteil R5:** **trägt mit Präzisierung** (RP §0 selbst enthält keine Herleitung; oben sind alle drei Gleichungen aus `V = K′ ⊕ Θ(J³)`, `K′ ∩ Z = 0`, `S ⊆ K′`, `a₀ = 1` und `c_i J ⊆ C` hergeleitet).

**Blätter danach (R5):** **`B1–B41`** (alle 41 Blätter der Wegdatei) stehen danach nicht mehr auf ungelesenen Teilen von RP §0 (`dim A = d`, `dim L₀ = g + d`, `dim C = 3m + g + d`).

---

### 1.5 Gesamtbilanz der Restliste R2–R6 gegen WD §3.2

Übernommen aus WD §3.2 und den Befunden oben (hergeleitet):

- **`B1–B3`:** frei von R2–R6 (offen bleiben in WD §3.2 nur R7 `rahmen.py 17 --full` und R8 Markenabgleich).
- **`B4–B5`:** nach R4 und R5 frei von allen Lesepunkten der Restliste WD §3.2.
- **`B6–B20`:** frei von allen Lesepunkten der Restliste WD §3.2 (über R5).
- **`B21–B23`:** nach R3, R6 und R5 frei von allen Lesepunkten der Restliste WD §3.2.
- **`B24–B41`:** nach R2 und R5 frei von R2–R6; in WD §3.2 bleibt für sie nur **R1** (E9, Hopcroft–Kerr / Lean-Paket J9).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[vermutet] Einheitliche Kette für Lean-Zuschnitt nach R3/R6:** Die explizite Transformationsformel `u_t = λ_t⁻¹ M⁻ᵀ k_t` samt der Kreuzprodukt-Kovarianz `Mᵀ((M ℓ_t) × r′) = (det M)(ℓ_t × M⁻¹ r′)` lässt sich als kleines, breitenunabhängiges Linearalgebra-Lemma formulieren, das `DV §1.1`, `DV §4`, `DV §6.2`, `LÜ §3.1` und `BJ (42)` gemeinsam abdeckt.
2. **[vermutet] Präzisierung der Marke von `RP §0` in `stand.yml`:** Nach OGW §1.3 (für `Θ`, `3n − s`) und §1.4 hier (für `dim A = d`, `dim L₀ = g + d`, `dim C = 3m + g + d`) sowie dem Verweis auf `SlopeBrentFixed.lean` sollte `chatgpt-restprofile-9-11.md` im Rahmen von R8 einen eigenen Eintrag in `stand.yml` erhalten, der §0 explizit von den unbenutzten Teilen (§§1–10) trennt.
3. **[vermutet] Kleiner Lean-Baustein für `K35a` an fester nichtbinärer Farbe:** Die in R4 korrigierte zweizeilige Herleitung (erst `c(a_t)` auf `supp(h)` quadrieren, dann Lemma F anwenden) vermeidet bei der Formalisierung von `B4–B5` einen bewegten Rahmen und schließt direkt an `paket-lemma-f` an.
