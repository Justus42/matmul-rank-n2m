Außerhalb der Stufen, ungeprüft, kein Status.

# Geradenträger und Faserverteilung im quadratischen Rahmen

## hergeleitet (Prosa) – Ausgangslage und Bezug

Betrachtet wird Fall A für `⟨3,2,9⟩` in Charakteristik `2` im Zweig `(V1)` über dem Arbeitskörper `F = K(z)` (`char F = 2`). Die hier genutzten Rahmenaussagen stammen aus:

- `erkundung/astra-lage-4/schluss.md` und `erkundung/astra-lage-4/geruest.md` (Zweig `codex/astra-lage-gegenlesung`, PR 423),
- `erkundung/steigung-150-31/quadratisch/gemini-15-char2-m9-v1-v2.md`, `gemini-16-char2-m9-v1-restfall.md`, `gemini-17-char2-m9-rang-neun.md`,
- den Lesungen `pruefung-char2-m9-kopplung.md`, `pruefung-char2-m9-v1-v2.md`, `pruefung-char2-m9-v1-restfall.md` und `pruefung-char2-m9-rang-neun.md`.

Im Rahmen gelten insbesondere:

1. `W := K′|_Y = ⊕_{P ∈ P_Y} W_P` mit `dim W = 17`, wobei `P_Y ⊆ F²` endlich ist und `A_1|_{W_P} = p_1 · id`, `A_2|_{W_P} = p_2 · id` für `P = (p_1, p_2) ∈ P_Y` gelten.
2. `H = ⟨h_0, h_{11}, h_{22}⟩` (`dim H = 3`) und `ev_{2,Y} : H ⊗ P_2 → W` ist surjektiv mit eindimensionalem Kern `⟨R⟩`, `R = h_0 ⊗ 1 + h_{11} ⊗ X² + h_{22} ⊗ Y²`. Insbesondere gilt `h_{0,P} = p_1² h_{11,P} + p_2² h_{22,P}` auf jedem `W_P`, also `W_P = span{h_{11,P}, h_{22,P}}` und `d_P := dim W_P ∈ {1, 2}` mit `Σ_{P ∈ P_Y} d_P = 17`. Setze `N_1 := |{P ∈ P_Y : d_P = 1}|`, `N_2 := |{P ∈ P_Y : d_P = 2}|`; dann gilt `N_1 + 2 N_2 = 17` und `|P_Y| = N_1 + N_2 = 17 − N_2`.
3. Auf `Ω` (`|Ω| = 10`) liegen Punkte `a(ω) = (a_1(ω), a_2(ω)) ∈ F²`, Richtungen `(c_1(ω), c_2(ω)) ≠ (0, 0)`, `Δ(ω) = a_1(ω)c_2(ω) + a_2(ω)c_1(ω)`, Skalare `λ_ω ≠ 0`, Geraden `L_ω : ℓ_ω(X, Y) := c_2(ω)X + c_1(ω)Y + Δ(ω) = 0` mit Normalen `n_ω = (Δ(ω), c_2(ω), c_1(ω))ᵀ` sowie `h_{11}(ω) = λ_ω c_2(ω)²`, `h_{22}(ω) = λ_ω c_1(ω)²`, `h_0(ω) = λ_ω Δ(ω)²`.
4. `rk Sym³(n) = 10`. Daraus folgen (wie in `schluss.md` und `gemini-17` hergeleitet und in `pruefung-char2-m9-rang-neun.md` gegengelesen):
   - Die zehn projektiven Normalen `[n_ω] ∈ P²(F)` sind paarweise verschieden, also sind die zehn affinen Geraden `L_ω ⊆ F²` paarweise verschieden (`|L_ω ∩ L_{ω′}| ≤ 1` für `ω ≠ ω′`).
   - Für jede Faser `P ∈ P_Y` liegen höchstens vier Normalen auf der dualen Geraden `nᵀ P̃ = 0`, also `|Ω_P| ≤ 4` für `Ω_P := {ω ∈ Ω : P ∈ L_ω}`.
5. Für die Graphabbildungen `M, L, N : W → F^Ω` gelten `M(f(A)h_Y)_ω = f(a(ω))h_ω`, `L(f(A)h_Y)_ω = (D_{c,ω}f)(a(ω))h_ω` (`D_{c,ω} = c_1(ω)∂_X + c_2(ω)∂_Y`), `L = M ∘ T`, `N = M ∘ S_0`, und `(V2)` gilt bedingungslos in Fall A: `T(W_P) ⊆ W_P` und `S_0(W_P) ⊆ W_P` (aus `F^{Y_P} = W_P ⊕ b_0|_{Y_P} W_P`, `b_0² = S_0 + b_0 T`).
6. Im Zweig `(V1)` gilt `m_ω(W_P) = 0` für alle `ω ∈ Ω` und `P ∉ L_ω`. Nach Astra (`schluss.md`) folgen daraus `W_P ∩ W_even = 0`, Invertierbarkeit von `T` und `rk M = 9` (gleichwertig `χ ∘ M = 0`).

**Hauptergebnis von Teil 1:** Die Kopplung von `(V1)`, `(V2)` (also `(D)` für aktive Fasern), `W = H_Y · P_2` (mit Kern `R`) und `rk Sym³(n) = 10` führt über jedem Körper der Charakteristik `2` auf einen **Widerspruch**. Der Zweig `(V1)` scheidet damit vollständig aus — sogar unabhängig davon, ob man zuvor auf `rk M = 9` (über `N = M S_0` und `T` invertierbar) reduziert.

---

## hergeleitet (Prosa) – Teil 1: Widerspruch im Zweig `(V1)` über die `Y↔Ω`-Kopplung

### 1.1 Ausrichtung eindimensionaler Fasern und Eindeutigkeit

Fixiere eine Stelle `ω ∈ Ω` und definiere in `H` die beiden Elemente

```text
h_ω^(1) := c_1(ω)² h_{11} + c_2(ω)² h_{22},
h_ω^(2) := h_0 + a_1(ω)² h_{11} + a_2(ω)² h_{22}.
```

Wegen `(c_1(ω), c_2(ω)) ≠ (0, 0)` gilt `h_ω^(1) ≠ 0`; da der Koeffizient von `h_0` in `h_ω^(1)` gleich `0` und in `h_ω^(2)` gleich `1` ist, ist `H_{0,ω} := ⟨h_ω^(1), h_ω^(2)⟩ ⊆ H` stets zweidimensional. In `char F = 2` verschwinden beide an `ω`:

```text
h_ω^(1)(ω) = c_1(ω)² (λ_ω c_2(ω)²) + c_2(ω)² (λ_ω c_1(ω)²) = 0,
h_ω^(2)(ω) = λ_ω (Δ(ω) + a_1(ω)c_2(ω) + a_2(ω)c_1(ω))² = 0.
```

Betrachte nun eine Faser `P = (p_1, p_2) ∈ S_ω := P_Y ∩ L_ω`:

- Ist `d_P = 2`, so bilden `{h_{11,P}, h_{22,P}}` eine Basis von `W_P`. Wegen `(c_1(ω)², c_2(ω)²) ≠ (0, 0)` ist `h_ω^(1)|_{W_P} ≠ 0` und spannt einen eindimensionalen Unterraum von `W_P` auf.
- Ist `d_P = 1`, so gilt `W_P = F · e_P` mit `h_{11,P} = μ_{1,P} e_P`, `h_{22,P} = μ_{2,P} e_P`. Dabei gilt `(μ_{1,P}, μ_{2,P}) ≠ (0, 0)` (sonst wäre auch `h_{0,P} = p_1² h_{11,P} + p_2² h_{22,P} = 0`, im Widerspruch zu `W_P = (H_Y · P_2)|_{W_P} ≠ 0`). Wir nennen eine eindimensionale Faser `P ∈ S_ω`
  - **ausgerichtet** auf `L_ω`, wenn `h_ω^(1)|_{W_P} = 0`, also `c_1(ω)² μ_{1,P} + c_2(ω)² μ_{2,P} = 0`;
  - **nicht ausgerichtet** auf `L_ω`, wenn `h_ω^(1)|_{W_P} ≠ 0`, also `c_1(ω)² μ_{1,P} + c_2(ω)² μ_{2,P} ≠ 0`.

**Hilfssatz 1 (Eindeutigkeit der ausgerichteten Geraden je 1-dim Faser).** *Jede eindimensionale Faser `P ∈ P_Y` ist auf höchstens eine der zehn Geraden `L_ω` (`ω ∈ Ω`) ausgerichtet.*

*Herleitung.* Sei `P = (p_1, p_2)` eindimensional und sowohl auf `L_ω` als auch auf `L_{ω′}` ausgerichtet. Dann lösen `(μ_{1,P}, μ_{2,P}) ≠ (0, 0)` die beiden Gleichungen `c_1(ω)² μ_{1,P} + c_2(ω)² μ_{2,P} = 0` und `c_1(ω′)² μ_{1,P} + c_2(ω′)² μ_{2,P} = 0`. In `char F = 2` verschwindet daher die Determinante

```text
c_1(ω)² c_2(ω′)² + c_2(ω)² c_1(ω′)² = (c_1(ω) c_2(ω′) + c_2(ω) c_1(ω′))² = 0,
```

also `c_1(ω) c_2(ω′) + c_2(ω) c_1(ω′) = 0`. Folglich gilt `(c_2(ω), c_1(ω)) = s · (c_2(ω′), c_1(ω′))` für ein `s ∈ F*`. Da beide Geraden durch denselben affinen Punkt `P = (p_1, p_2)` laufen, folgt `Δ(ω) = p_1 c_2(ω) + p_2 c_1(ω) = s · Δ(ω′)`, also `n_ω = s · n_{ω′}`. Weil die zehn Normalen wegen `rk Sym³(n) = 10` projektiv verschieden sind, erzwingt dies `ω = ω′`.

---

### 1.2 Dimensionsschranken auf einer einzelnen Geraden `L_ω`

Für festes `ω ∈ Ω` zerlege `S_ω = P_Y ∩ L_ω` in seine drei disjunkten Teilmengen mit Anzahlen:

- `k_2(ω)`: Anzahl der 2-dim Fasern in `S_ω`,
- `k_1^{al}(ω)`: Anzahl der auf `L_ω` ausgerichteten 1-dim Fasern in `S_ω`,
- `k_1^{na}(ω)`: Anzahl der auf `L_ω` nicht ausgerichteten 1-dim Fasern in `S_ω`.

Setze `A(ω) := {P ∈ S_ω : d_P = 2 oder P auf L_ω ausgerichtet}`, sodass `|A(ω)| = k_2(ω) + k_1^{al}(ω)`.

Da `P = (p_1, p_2) ∈ L_ω` und `a(ω) ∈ L_ω` beide `c_2(ω) X + c_1(ω) Y + Δ(ω) = 0` erfüllen und `(c_1(ω), c_2(ω)) ≠ (0, 0)` gilt, existiert zu jedem `P ∈ S_ω` ein eindeutiger Parameter `τ_P ∈ F` mit

```text
p_1 = a_1(ω) + τ_P c_1(ω),     p_2 = a_2(ω) + τ_P c_2(ω).
```

Für `P ≠ P′` in `S_ω` gilt `τ_P ≠ τ_{P′}`. In `char F = 2` folgt mit `h_{0,P} = p_1² h_{11,P} + p_2² h_{22,P}` auf jedem `W_P` (`P ∈ S_ω`):

```text
h_ω^(2)|_{W_P} = (p_1² + a_1(ω)²) h_{11,P} + (p_2² + a_2(ω)²) h_{22,P}
               = τ_P² (c_1(ω)² h_{11,P} + c_2(ω)² h_{22,P})
               = τ_P² · h_ω^(1)|_{W_P}.
```

**Hilfssatz 2 (Lokale Ränge auf `L_ω`).** *Für jedes `ω ∈ Ω` gelten:*

1. `2 k_2(ω) + k_1^{al}(ω) + k_1^{na}(ω) = Σ_{P ∈ S_ω} d_P ≤ 8`.
2. `|A(ω)| = k_2(ω) + k_1^{al}(ω) ≤ 3`.

*Herleitung.* Setze `W_{L_ω} := ⊕_{P ∈ S_ω} W_P`. Die Einschränkung `ev_{2,L_ω} : H ⊗ P_2 → W → W_{L_ω}` ist surjektiv.

- *Zu 1:* Weil `ℓ_ω(P) = 0` für alle `P ∈ S_ω`, verschwindet `ev_{2,L_ω}` auf `H ⊗ (ℓ_ω · P_1)` (Dimension `3 · 3 = 9`, da `ℓ_ω ≠ 0` Grad `1` hat) sowie auf `R = h_0 ⊗ 1 + h_{11} ⊗ X² + h_{22} ⊗ Y²`. Dabei liegt `R` nicht in `H ⊗ (ℓ_ω · P_1)`, denn seine `h_0`-Komponente ist `1 ∉ ℓ_ω · P_1`. Somit hat `ker(ev_{2,L_ω})` mindestens Dimension `9 + 1 = 10`, und wegen `dim(H ⊗ P_2) = 18` folgt `dim W_{L_ω} ≤ 18 − 10 = 8`.
- *Zu 2:* Setze `V_ω := ⊕_{P ∈ S_ω} F · h_ω^(1)|_{W_P} ⊆ W_{L_ω}`. Nach Abschnitt 1.1 trägt jede 2-dim Faser `2 − 1 = 1`, jede ausgerichtete 1-dim Faser `1 − 0 = 1` und jede nicht ausgerichtete 1-dim Faser `1 − 1 = 0` zum Quotienten `W_{L_ω} / V_ω` bei; somit gilt `dim(W_{L_ω} / V_ω) = k_2(ω) + k_1^{al}(ω) = |A(ω)|`. Die surjektive Komposition `H ⊗ P_2 → W_{L_ω} → W_{L_ω} / V_ω` verschwindet sowohl auf `H ⊗ (ℓ_ω · P_1)` als auch (wegen `h_ω^(2)|_{W_P} = τ_P² h_ω^(1)|_{W_P} ∈ F · h_ω^(1)|_{W_P}`) auf `H_{0,ω} ⊗ P_2`. Sie faktorisiert daher über
  `(H / H_{0,ω}) ⊗ (P_2 / (ℓ_ω · P_1))`,
  dessen Dimension `(3 − 2) · (6 − 3) = 3` beträgt. Also `|A(ω)| = dim(W_{L_ω} / V_ω) ≤ 3`.

---

### 1.3 Vandermonde-Dichotomie auf `L_ω`

Setze für `ω ∈ Ω` und `P ∈ S_ω`:

```text
δ_{ω,P} := m_{ω,P}(h_ω^(1)|_{W_P}) ∈ F,     S_ω^{bad} := {P ∈ S_ω : δ_{ω,P} ≠ 0}.
```

**Hilfssatz 3 (Vandermonde-Dichotomie).** *Unter `(V1)` und `(V2)` gilt für jedes `ω ∈ Ω` genau einer der beiden Fälle:*

- **Typ I (`S_ω^{bad} = ∅`):** *Keine nicht ausgerichtete 1-dim Faser auf `L_ω` ist aktiv (`m_{ω,Q} = 0`), und es gilt exakt*
  `k_2(ω) + k_1^{al}(ω) = 3`.
- **Typ II (`|S_ω^{bad}| ≥ 6`):** *Es gelten*
  `k_2(ω) + k_1^{na}(ω) ≥ 6`, `k_2(ω) + k_1^{al}(ω) ≤ 2`, `|S_ω| ≥ 6` *und für die Gesamtzahl `k_1(ω) = k_1^{al}(ω) + k_1^{na}(ω)` der 1-dim Fasern auf `L_ω`:*
  `k_1(ω) ≥ 6 − k_2(ω) + k_1^{al}(ω)`.

*Herleitung.* Wähle eine Linearform `t ∈ P_1` mit `t(P) = τ_P` auf `L_ω`, nämlich `t := c_1(ω)⁻¹(X + a_1(ω))` bei `c_1(ω) ≠ 0` und sonst `t := c_2(ω)⁻¹(Y + a_2(ω))`. Für `f ∈ {1, t, t²} ⊆ P_2` und `i ∈ {1, 2}` gilt wegen `h_ω^(i)(ω) = 0` nach der Formel für `M`:

```text
m_ω(f(A) h_{ω,Y}^(i)) = f(a(ω)) · h_ω^(i)(ω) = 0.
```

Mit `(V1)` (`m_ω(w) = Σ_{P ∈ S_ω} m_{ω,P}(w_P)`) und `h_ω^(2)|_{W_P} = τ_P² h_ω^(1)|_{W_P}` liefert `f = t^k` (`k = 0, 1, 2`):

- für `i = 1`: `Σ_{P ∈ S_ω} τ_P^k · δ_{ω,P} = 0` (`k = 0, 1, 2`, mit `0⁰ := 1`),
- für `i = 2`: `Σ_{P ∈ S_ω} τ_P^{k+2} · δ_{ω,P} = 0` (`k = 0, 1, 2`, also Exponenten `2, 3, 4`; auch im Fall `τ_P = 0` gilt `h_ω^(2)|_{W_P} = 0 = 0² h_ω^(1)|_{W_P}`).

Somit annulliert die `5 × |S_ω^{bad}|`-Vandermonde-Matrix `(τ_P^j)_{0 ≤ j ≤ 4, P ∈ S_ω^{bad}}` den nirgends verschwindenden Vektor `(δ_{ω,P})_{P ∈ S_ω^{bad}}`. Da die `τ_P` paarweise verschieden sind, haben je höchstens fünf Spalten vollen Rang (auch wenn ein `τ_P = 0` vorkommt: die Zeilen `j = 1, 2, 3, 4` sind auf den höchstens vier Punkten mit `τ_P ≠ 0` invertierbar, und `j = 0` liefert dann auch `δ_{ω,P} = 0` für `τ_P = 0`). Folglich gilt entweder `S_ω^{bad} = ∅` oder `|S_ω^{bad}| ≥ 6`.

- *Fall Typ I (`S_ω^{bad} = ∅`):* Auf jeder nicht ausgerichteten 1-dim Faser `Q ∈ S_ω` spannt `h_ω^(1)|_{W_Q} ≠ 0` den ganzen Raum `W_Q` auf, sodass `δ_{ω,Q} = 0` sofort `m_{ω,Q} = 0` erzwingt. Daher liegt jede aktive Faser `P ∈ S_ω^{act} := {P ∈ S_ω : m_{ω,P} ≠ 0}` in `A(ω)`. Wegen `(V2)` gilt `l_{ω,P} = m_{ω,P} ∘ T_P`, sodass auch `l_ω` auf `⊕_{P ∉ S_ω^{act}} W_P` verschwindet. Die Herleitung von `(D)` in `gemini-15` Schritt 4A (`f = 1`, `t + τ_1` bzw. `(t + τ_1)(t + τ_2)` mit `D_{c,ω}(t²) = 0` in `char F = 2` für `h* ∈ {h_{11}, h_{22}}` mit `h*_ω ≠ 0`, gültig auch bei `a(ω) ∈ Y`) liefert daher direkt `|S_ω^{act}| ≥ 3`. Zusammen mit Hilfssatz 2(2) folgt `3 ≤ |S_ω^{act}| ≤ |A(ω)| ≤ 3`, also `k_2(ω) + k_1^{al}(ω) = 3`.
- *Fall Typ II (`|S_ω^{bad}| ≥ 6`):* Auf jeder ausgerichteten 1-dim Faser gilt `h_ω^(1)|_{W_Q} = 0`, also `δ_{ω,Q} = 0`. Daher enthält `S_ω^{bad}` nur 2-dim Fasern und nicht ausgerichtete 1-dim Fasern, was `k_2(ω) + k_1^{na}(ω) ≥ |S_ω^{bad}| ≥ 6` und `|S_ω| ≥ 6` gibt. Subtraktion von Hilfssatz 2(1) (`2 k_2(ω) + k_1^{al}(ω) + k_1^{na}(ω) ≤ 8`) ergibt `k_2(ω) + k_1^{al}(ω) ≤ 2`. Schließlich gilt `k_1(ω) = k_1^{na}(ω) + k_1^{al}(ω) ≥ 6 − k_2(ω) + k_1^{al}(ω)`.

---

### 1.4 Globale Doppelzählung und Widerspruch

Sei `B` die Anzahl der Typ-II-Geraden und `G := 10 − B` die Anzahl der Typ-I-Geraden unter den zehn Geraden `{L_ω : ω ∈ Ω}`.

**Schritt A (`B ≤ 3`).** Wäre `B ≥ 4`, so wähle vier verschiedene Typ-II-Geraden `L_{ω_1}, L_{ω_2}, L_{ω_3}, L_{ω_4}`. Jede enthält mindestens sechs Punkte aus `P_Y`, und je zwei schneiden sich in höchstens einem Punkt. Inklusion-Exklusion liefert

```text
|P_Y| ≥ |⋃_{i=1}^4 (L_{ω_i} ∩ P_Y)| ≥ 4 · 6 − C(4, 2) · 1 = 24 − 6 = 18,
```

im Widerspruch zu `|P_Y| = 17 − N_2 ≤ 17`. Also gilt `B ∈ {0, 1, 2, 3}`.

**Schritt B (Globale Ungleichung `(I)` aus den Typ-I-Geraden).** Setze

```text
g_2 := Σ_{Typ I} k_2(ω),    g_1^{al} := Σ_{Typ I} k_1^{al}(ω),
b_2 := Σ_{Typ II} k_2(ω),   b_1^{al} := Σ_{Typ II} k_1^{al}(ω).
```

Nach Hilfssatz 3 gilt `g_2 + g_1^{al} = 3 G = 30 − 3 B`. Andererseits gilt:

- `g_2 + b_2 = Σ_{d_P = 2} |Ω_P| ≤ 4 N_2` (da jede Faser höchstens vier Normalen trägt), also `g_2 ≤ 4 N_2 − b_2`;
- `g_1^{al} + b_1^{al} ≤ N_1 = 17 − 2 N_2` (nach Hilfssatz 1 ist jede 1-dim Faser auf höchstens eine Gerade ausgerichtet), also `g_1^{al} ≤ 17 − 2 N_2 − b_1^{al}`.

Addition liefert `30 − 3 B ≤ 17 + 2 N_2 − b_2 − b_1^{al}`, umgeformt:

```text
(I)   b_2 + b_1^{al} ≤ 2 N_2 + 3 B − 13.
```

**Schritt C (Globale Ungleichung `(II)` aus den Typ-II-Geraden für `B ≥ 1`).** Sei `P_1 := {P ∈ P_Y : d_P = 1}` (`|P_1| = N_1 = 17 − 2 N_2`). Jede Typ-II-Gerade enthält nach Hilfssatz 3 mindestens `6 − k_2(ω) + k_1^{al}(ω)` Punkte aus `P_1`, und je zwei verschiedene Typ-II-Geraden teilen höchstens einen Punkt aus `P_1`. Inklusion-Exklusion auf `⋃_{Typ II} (L_ω ∩ P_1)` ergibt

```text
17 − 2 N_2 = N_1 ≥ Σ_{Typ II} k_1(ω) − C(B, 2) ≥ 6 B − b_2 + b_1^{al} − C(B, 2),
```

umgeformt:

```text
(II)  b_2 − b_1^{al} ≥ 2 N_2 + 6 B − C(B, 2) − 17.
```

**Schritt D (Ausschluss von `B = 2` und `B = 3`).** Subtraktion von `(II)` von `(I)` eliminiert `2 N_2` vollständig:

```text
2 b_1^{al} ≤ (2 N_2 + 3 B − 13) − (2 N_2 + 6 B − C(B, 2) − 17) = C(B, 2) − 3 B + 4.
```

- Für `B = 2`: `2 b_1^{al} ≤ 1 − 6 + 4 = −1 < 0`, Widerspruch.
- Für `B = 3`: `2 b_1^{al} ≤ 3 − 9 + 4 = −2 < 0`, Widerspruch.

**Schritt E (Ausschluss von `B = 1`).** Für `B = 1` (`G = 9`) liefert Schritt D zunächst `2 b_1^{al} ≤ 0 − 3 + 4 = 1`, also `b_1^{al} = 0`. Aus `(I)` folgt `2 N_2 − 10 ≥ b_2 ≥ 0`, also `N_2 ≥ 5`. Aus `(II)` und Hilfssatz 3 (`b_2 = k_2(ω*) ≤ 2` auf der einzigen Typ-II-Geraden `L_{ω*}`) folgt `2 N_2 − 11 ≤ b_2 ≤ 2`, also `N_2 ≤ 6`. Es verbleiben `N_2 ∈ {5, 6}`.

Auf den neun paarweise verschiedenen Typ-I-Geraden teilen je zwei höchstens eine 2-dim Faser, sodass die Paare von 2-dim Fasern auf den neun Typ-I-Geraden paarweise disjunkt sind:

```text
Σ_{Typ I} C(k_2(ω), 2) ≤ C(N_2, 2).
```

Zugleich gilt `g_2 = 27 − g_1^{al} ≥ 27 − N_1 = 10 + 2 N_2` mit `k_2(ω) ∈ {0, 1, 2, 3}`. Wegen Konvexität von `x ↦ C(x, 2)` auf ganzen Zahlen wird `Σ_{i=1}^9 C(x_i, 2)` bei gegebener Summe `S = Σ x_i` minimal, wenn alle `x_i` in `{⌊S/9⌋, ⌈S/9⌉}` liegen:

- `N_2 = 5` (`N_1 = 7`): `g_2 ≥ 20`. Minimum bei sieben `2`-en und zwei `3`-en:
  `7 · C(2, 2) + 2 · C(3, 2) = 7 + 6 = 13 > 10 = C(5, 2)`, Widerspruch.
- `N_2 = 6` (`N_1 = 5`): `g_2 ≥ 22`. Minimum bei fünf `2`-en und vier `3`-en:
  `5 · C(2, 2) + 4 · C(3, 2) = 5 + 12 = 17 > 15 = C(6, 2)`, Widerspruch.

**Schritt F (Ausschluss von `B = 0`).** Für `B = 0` (`G = 10`, `b_2 = b_1^{al} = 0`) liefert `(I)` sofort `2 N_2 ≥ 13`, also `N_2 ∈ {7, 8}` (wegen `2 N_2 + N_1 = 17`), und `g_2 = 30 − g_1^{al} ≥ 30 − N_1 = 13 + 2 N_2` mit `k_2(ω) ∈ {0, 1, 2, 3}`:

- `N_2 = 7` (`N_1 = 3`): `g_2 ≥ 27`. Minimum der Paarsumme bei drei `2`-en und sieben `3`-en:
  `3 · C(2, 2) + 7 · C(3, 2) = 3 + 21 = 24 > 21 = C(7, 2)`, Widerspruch.
- `N_2 = 8` (`N_1 = 1`): `g_2 ≥ 29`. Da `k_2(ω) ≤ 3` für alle zehn Geraden gilt, treten entweder zehn Geraden mit `k_2(ω) = 3` auf (Paarsumme `10 · 3 = 30 > 28 = C(8, 2)`, Widerspruch) oder **neun** Geraden mit `k_2(ω) = 3` und eine mit `k_2(ω) = 2`. Auf acht Punkten überdeckt jedoch jede Dreipunktgerade durch einen festen Punkt `P` zwei der sieben übrigen Punkte, paarweise disjunkt außerhalb von `P`; daher liegt jeder der acht Punkte auf höchstens `⌊7/2⌋ = 3` Dreipunktgeraden. Die Gesamtzahl der Dreipunktgeraden auf acht Punkten beträgt damit höchstens `⌊(8 · 3)/3⌋ = 8 < 9`, Widerspruch.

Alle Fälle `B ∈ {0, 1, 2, 3}` und `B ≥ 4` führen auf einen Widerspruch. Damit ist der Zweig `(V1)` in Fall A für `⟨3,2,9⟩` in Charakteristik `2` ausgeschlossen (**hergeleitet (Prosa)**).

---

### 1.5 Einordnung gegenüber `rk M = 9` und `χ`

1. **Stärke der Herleitung:** Der obige Widerspruch kommt bereits mit `(V1)`, `(V2)` (also `(D)` für aktive Fasern), `W = H_Y · P_2` (mit Kern `R`) und `rk Sym³(n) = 10` aus. Die zusätzlichen Stufen aus `schluss.md` (`N = M S_0`, `T` invertierbar, `rk M = 9` bzw. `χ M = 0`) werden gar nicht erst benötigt, stehen aber im vollen Einklang mit dem Ergebnis: Zweig `(V1)` hat weder Lösungen mit `rk M = 10` noch mit `rk M = 9`.
2. **Zusätzliche `χ`-Struktur bei `rk M = 9` (hergeleitet (Prosa)):** Gilt `rk M = 9`, also `χ ∘ M = 0` auf `W = J_Y · P_1`, so gilt `χ((f · j)|_Ω) = 0` für alle `j ∈ J` und `f ∈ {1, X, Y}`, also
   `span(χ, χ · a_1, χ · a_2) ⊆ (J|_Ω)^⊥`.
   Liegen die Punkte `{a(ω) : ω ∈ S_χ}` (`S_χ := {ω ∈ Ω : χ_ω ≠ 0}`) nicht alle auf einer affinen Geraden, so hat `span(χ, χ · a_1, χ · a_2)` Dimension `3`, also `dim(J|_Ω) ≤ 10 − 3 = 7`. Zusammen mit der in `gemini-16` Schritt 3.1 hergeleiteten unteren Schranke `dim(J|_Ω) ≥ 7` erzwingt das sofort `dim(J|_Ω) = 7` (`dim J_0 = 2`). Dies erklärt die in Teil 2(a) durchgängig beobachtete Zahl `dim(J|_Ω) = 7`.
3. **Unabhängige `χ`-Kontrolle für `B = 0` (Skizze):** Im Fall `B = 0` ist jede 1-dim Faser auf genau einer Geraden `L_ω` aktiv, erzwingt dort also `χ_ω = 0`; auf 2-dim Fasern sind die Richtungen `(c_2(ω)², c_1(ω)²)` verschiedener Geraden paarweise unabhängig, sodass jeder von `S_χ` getroffene 2-dim Punkt mindestens `3` Geraden aus `S_χ` tragen muss (`|P_χ| ≥ 7`, mit `|S_χ| ≥ 6` aus `GL_3`-Invarianz von `V_9`). Das schließt `B = 0` auch direkt über `χ` aus, ist aber durch Schritt F oben bereits ohne `χ` abgedeckt.

---

## hergeleitet (Prosa) – Verifikationsskript zu Teil 1

Lauf mit `python3 -I -B`, nur Standardbibliothek, Laufzeit `0.014 s`, Exitcode `0`.

```python
# Script 1: Verifikation der Hilfsaussagen aus Teil 1 (Standardbibliothek, python3 -I -B)
# 1) Vollstaendige Ganzzahlpruefung der kombinatorischen Ungleichungen fuer alle (N2, B)
# 2) Stichprobenpruefung ueber GF(64) fuer rk(ev_{2,L}) <= 8, |A(w)| <= 3 und die Vandermonde-Dichotomie

import random
import time

t0 = time.perf_counter()

# --- Teil A: Vollstaendige Ganzzahlpruefung der Kombinatorik ---
surviving = []
for N2 in range(9):
    N1 = 17 - 2 * N2
    N = N1 + N2
    for B in range(11):
        G = 10 - B
        # B >= 4 ausgeschlossen: 4 Typ-II-Geraden mit >= 6 Punkten brauchen >= 4*6 - C(4,2) = 18 > N Punkte
        if B >= 4 and 18 > N:
            continue
        # Auf jeder Typ-II-Geraden gilt k2 + k1_al <= 2, also b2 + b1_al <= 2*B
        for b2 in range(2 * B + 1):
            for b1_al in range(2 * B - b2 + 1):
                # (I) Typ-I-Inzidenzen: 3*G <= (4*N2 - b2) + (N1 - b1_al) <=> b2 + b1_al <= 2*N2 + 3*B - 13
                if b2 + b1_al > 2 * N2 + 3 * B - 13:
                    continue
                # (II) Typ-II-Union der 1-dim Fasern: N1 >= 6*B - C(B,2) - b2 + b1_al
                if B >= 1 and N1 < 6 * B - (B * (B - 1)) // 2 - b2 + b1_al:
                    continue
                # Paarzahlung auf den N2 2-dim Fasern ueber die G Typ-I-Geraden (mit k2(w) in {0,1,2,3})
                g2_min = max(0, 3 * G - (N1 - b1_al))
                g2_max = min(4 * N2 - b2, 3 * G)
                if g2_min > g2_max:
                    continue
                if G > 0:
                    q_div, r_mod = divmod(g2_min, G)
                    min_pairs = r_mod * (q_div + 1) * q_div // 2 + (G - r_mod) * q_div * (q_div - 1) // 2
                else:
                    min_pairs = 0
                total_pairs = N2 * (N2 - 1) // 2
                if min_pairs > total_pairs:
                    continue
                surviving.append((N2, N1, B, b2, b1_al, g2_min, g2_max, min_pairs, total_pairs))

print("Teil A - Ueberlebende Tupel (N2, N1, B, b2, b1_al, g2_min, g2_max, min_pairs, C(N2,2)):")
print(" ", surviving)
# Fuer (8, 1, 0): g2 >= 29 auf 10 Geraden mit k2(w) <= 3 erfordert >= 9 Dreipunktgeraden auf 8 Punkten.
# Max. Grad eines Punktes in Dreipunktgeraden auf 8 Punkten ist floor(7/2) = 3 => max. 8*3/3 = 8 Dreipunktgeraden.
print("  Check Resttupel (8,1,0): benoetigte 3-Punkt-Geraden >= 9, max. moeglich auf 8 Punkten = (8*3)//3 =", (8 * 3) // 3)

# --- Teil B: GF(64)-Pruefung der lokalen Geraden-Auswertung und Vandermonde-Dichotomie ---
Q, POLY = 64, 0b1000011
MUL = [[0] * Q for _ in range(Q)]
for a in range(Q):
    for b in range(Q):
        x, y, r = a, b, 0
        while y:
            if y & 1:
                r ^= x
            x <<= 1
            if x & Q:
                x ^= POLY
            y >>= 1
        MUL[a][b] = r
INV = [0] * Q
for a in range(1, Q):
    for b in range(1, Q):
        if MUL[a][b] == 1:
            INV[a] = b
            break
SQ = [MUL[a][a] for a in range(Q)]


def rank_gf(M):
    rows = [row[:] for row in M]
    m, n = len(rows), len(rows[0])
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        ip = INV[rows[r][c]]
        rr = [MUL[x][ip] for x in rows[r]]
        rows[r] = rr
        for i in range(m):
            fac = rows[i][c]
            if i != r and fac:
                for j in range(c, n):
                    rows[i][j] ^= MUL[fac][rr[j]]
        r += 1
    return r


def solve_left_vec(A, b):
    # Loest x^T * A = b^T (A: m x n, b: Laenge n)
    m, n = len(A), len(A[0])
    M = [[A[i][j] for i in range(m)] + [b[j]] for j in range(n)]
    r, pivs = 0, []
    for c in range(m):
        piv = next((i for i in range(r, n) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        ip = INV[M[r][c]]
        rr = [MUL[x][ip] for x in M[r]]
        M[r] = rr
        for i in range(n):
            fac = M[i][c]
            if i != r and fac:
                for j in range(c, m + 1):
                    M[i][j] ^= MUL[fac][rr[j]]
        pivs.append(c)
        r += 1
    for i in range(r, n):
        if M[i][m] != 0:
            return None
    x = [0] * m
    for idx, pc in enumerate(pivs):
        x[pc] = M[idx][m]
    return x


random.seed(99)
a1, a2 = random.randint(0, Q - 1), random.randint(0, Q - 1)
c1, c2 = random.randint(1, Q - 1), random.randint(1, Q - 1)
Delta = MUL[a1][c2] ^ MUL[a2][c1]
al_dir = (SQ[c2], SQ[c1])
ms_a = [1, a1, a2, SQ[a1], MUL[a1][a2], SQ[a2]]
h_w = [SQ[Delta], SQ[c2], SQ[c1]]
E_M = [MUL[h_w[i]][m] for i in range(3) for m in ms_a]

print("\nTeil B - GF(64) Auswertung ev_{2,L} und Vandermonde-Dichotomie:")
for k2, k1_al, k1_na in [(4, 0, 0), (3, 1, 0), (3, 0, 1), (3, 0, 2), (2, 1, 2), (2, 0, 3), (2, 0, 4), (2, 0, 5), (1, 0, 5), (0, 0, 8), (0, 0, 9)]:
    taus = random.sample(range(1, Q), k2 + k1_al + k1_na)
    rows, meta = [], []
    idx = 0
    for _ in range(k2):
        tau = taus[idx]; idx += 1
        p1, p2 = a1 ^ MUL[tau][c1], a2 ^ MUL[tau][c2]
        ms = [1, p1, p2, SQ[p1], MUL[p1][p2], SQ[p2]]
        rows.append([MUL[SQ[p1]][m] for m in ms] + ms + [0] * 6)
        rows.append([MUL[SQ[p2]][m] for m in ms] + [0] * 6 + ms)
        meta.append(("2dim", None))
    for _ in range(k1_al):
        tau = taus[idx]; idx += 1
        p1, p2 = a1 ^ MUL[tau][c1], a2 ^ MUL[tau][c2]
        ms = [1, p1, p2, SQ[p1], MUL[p1][p2], SQ[p2]]
        mu1, mu2 = al_dir
        mu0 = MUL[SQ[p1]][mu1] ^ MUL[SQ[p2]][mu2]
        rows.append([MUL[mu0][m] for m in ms] + [MUL[mu1][m] for m in ms] + [MUL[mu2][m] for m in ms])
        meta.append(("1dim_al", (mu1, mu2)))
    for _ in range(k1_na):
        tau = taus[idx]; idx += 1
        p1, p2 = a1 ^ MUL[tau][c1], a2 ^ MUL[tau][c2]
        ms = [1, p1, p2, SQ[p1], MUL[p1][p2], SQ[p2]]
        while True:
            mu1, mu2 = random.randint(1, Q - 1), random.randint(1, Q - 1)
            if (MUL[SQ[c1]][mu1] ^ MUL[SQ[c2]][mu2]) != 0:
                break
        mu0 = MUL[SQ[p1]][mu1] ^ MUL[SQ[p2]][mu2]
        rows.append([MUL[mu0][m] for m in ms] + [MUL[mu1][m] for m in ms] + [MUL[mu2][m] for m in ms])
        meta.append(("1dim_na", (mu1, mu2)))
    dimW = len(rows)
    rk = rank_gf(rows)
    x = solve_left_vec(rows, E_M) if rk == dimW else None
    nz_delta = None
    act_na = None
    if x is not None:
        pos = 0
        nz_delta = 0
        act_na = 0
        for kind, d in meta:
            if kind == "2dim":
                u1, u2 = x[pos], x[pos + 1]; pos += 2
                if (MUL[SQ[c1]][u1] ^ MUL[SQ[c2]][u2]) != 0:
                    nz_delta += 1
            else:
                val = x[pos]; pos += 1
                mu1, mu2 = d
                if MUL[val][MUL[SQ[c1]][mu1] ^ MUL[SQ[c2]][mu2]] != 0:
                    nz_delta += 1
                if kind == "1dim_na" and val != 0:
                    act_na += 1
    print(f"  (k2={k2}, k1_al={k1_al}, k1_na={k1_na}): dim={dimW:2d}, rk={rk}, surj={str(rk == dimW):5s}, m_w_loesbar={str(x is not None):5s}, |S_bad|={nz_delta}, aktive_na={act_na}")

print(f"\nLaufzeit: {time.perf_counter() - t0:.3f} s")
```

Ausgabe:

```text
Teil A - Ueberlebende Tupel (N2, N1, B, b2, b1_al, g2_min, g2_max, min_pairs, C(N2,2)):
  [(8, 1, 0, 0, 0, 29, 30, 28, 28)]
  Check Resttupel (8,1,0): benoetigte 3-Punkt-Geraden >= 9, max. moeglich auf 8 Punkten = (8*3)//3 = 8

Teil B - GF(64) Auswertung ev_{2,L} und Vandermonde-Dichotomie:
  (k2=4, k1_al=0, k1_na=0): dim= 8, rk=7, surj=False, m_w_loesbar=False, |S_bad|=None, aktive_na=None
  (k2=3, k1_al=1, k1_na=0): dim= 7, rk=6, surj=False, m_w_loesbar=False, |S_bad|=None, aktive_na=None
  (k2=3, k1_al=0, k1_na=1): dim= 7, rk=7, surj=True , m_w_loesbar=True , |S_bad|=0, aktive_na=0
  (k2=3, k1_al=0, k1_na=2): dim= 8, rk=8, surj=True , m_w_loesbar=True , |S_bad|=0, aktive_na=0
  (k2=2, k1_al=1, k1_na=2): dim= 7, rk=7, surj=True , m_w_loesbar=True , |S_bad|=0, aktive_na=0
  (k2=2, k1_al=0, k1_na=3): dim= 7, rk=7, surj=True , m_w_loesbar=False, |S_bad|=None, aktive_na=None
  (k2=2, k1_al=0, k1_na=4): dim= 8, rk=8, surj=True , m_w_loesbar=True , |S_bad|=6, aktive_na=4
  (k2=2, k1_al=0, k1_na=5): dim= 9, rk=8, surj=False, m_w_loesbar=False, |S_bad|=None, aktive_na=None
  (k2=1, k1_al=0, k1_na=5): dim= 7, rk=7, surj=True , m_w_loesbar=False, |S_bad|=None, aktive_na=None
  (k2=0, k1_al=0, k1_na=8): dim= 8, rk=8, surj=True , m_w_loesbar=True , |S_bad|=8, aktive_na=8
  (k2=0, k1_al=0, k1_na=9): dim= 9, rk=8, surj=False, m_w_loesbar=False, |S_bad|=None, aktive_na=None

Laufzeit: 0.014 s
```

- *Was dieser Lauf zeigt:* Teil A prüft mechanisch alle endlichen ganzzahligen Parameterkombinationen `(N_2, N_1, B, b_2, b_1^{al})` aus Abschnitt 1.4 durch und bestätigt, dass nach den Ungleichungen `(I)`, `(II)` und der Paarsummen-Schranke einzig `(8, 1, 0)` übrig bleibt (das an der Dreipunktgeraden-Schranke `8 < 9` scheitert). Teil B bestätigt an Stichproben über `GF(64)` die Schranken `rk(ev_{2,L}) ≤ 8`, `|A(ω)| ≤ 3` und die Vandermonde-Dichotomie (insbesondere `|S_bad| = 0` und `aktive_na = 0` bei `(3,0,1)`, `(3,0,2)`, `(2,1,2)`, dagegen `|S_bad| = 6` bei `(2,0,4)` und `|S_bad| = 8` bei `(0,0,8)`).
- *Was dieser Lauf NICHT zeigt:* Teil B liefert nur Stichproben über festem `GF(64)` und ersetzt die allgemeine körperunabhängige Herleitung in den Abschnitten 1.1–1.4 nicht (diese steht eigenständig).

---

## Skizze – Teil 2: Orientierungsrechnung über `GF(2^k)` (`k ≤ 8`)

### 2.1 Frobenius-Linearisierung für Teil 2(a) (`hergeleitet (Prosa)` für den Ansatz)

Um reine `Ω`-Daten mit `rk Sym³(n) = 10` und `rk M = 9` über einem vollkommenen Körper `F = GF(2^k)` konstruktiv zu finden, schreibe `κ ∈ V_9^⊥ \ {0}` (mit `κ_ω ≠ 0` auf allen zehn Stellen) als `κ_ω = u_ω²` und setze `v(ω) := u_ω · n(ω) ∈ F³`. Nach `gemini-17` Teilschritt 2a lauten die `17` Gleichungen für `rk M = 9` in Charakteristik `2` nach Wurzelziehen (alle `m ∈ {1, X, Y, X², XY, Y²}`):

1. `v_0(ω) + a_1(ω) v_1(ω) + a_2(ω) v_2(ω) = 0` (`n(ω)ᵀ a(ω) = 0`),
2. für jedes `i ∈ {0, 1, 2}` steht `v_i ∈ F¹⁰` senkrecht auf dem sechselementigen System
   `S_a := {1, a_1, a_2, √a_1, √a_2, √(a_1 a_2)} ⊆ F¹⁰`
   (die drei geraden Bedingungen `m ∈ {1, X², Y²}` geben `v_i ⊥ {1, a_1, a_2}`, die neun ungeraden Bedingungen `Σ v_i² m = 0` werden nach Wurzelziehen zu `v_i ⊥ {√a_1, √a_2, √(a_1 a_2)}`).

Bei vorgegebenen `a_1, a_2 ∈ F¹⁰` sind dies `17` lineare Gleichungen (`v_0 ⊥ 1` folgt aus `v_1 ⊥ a_1`, `v_2 ⊥ a_2`) in `20` Unbekannten `(v_1, v_2) ∈ F²⁰`, also generisch ein `3`-dimensionaler Lösungsraum. Mit `r_ω := u_ω⁻¹` lautet die Bedingung `κ ∈ V_9^⊥` (`Σ κ_ω n_k² n_j = 0`) anschließend

```text
Σ_{ω=1}^{10} (v_k(ω)² v_j(ω)) · r_ω = 0     (k, j ∈ {0, 1, 2}),
```

also `9` homogene lineare Gleichungen in `10` Unbekannten `r_1, ..., r_{10}`. Ist der Kern eindimensional mit `r_ω ≠ 0` überall, so erfüllen `n(ω) := r_ω v(ω)` und `κ_ω := r_ω⁻²` alle `17` Gleichungen für `rk M = 9`; man prüft nur noch `rk Sym³(n) = 10`.

### 2.2 Skript und Ausgabe zu Teil 2(a) und 2(b)

Lauf mit `python3 -I -B`, nur Standardbibliothek, Laufzeit `1.421 s`, Exitcode `0`.

```python
# Script 2: Orientierungsrechnung zu Teil 2(a) und 2(b) (Standardbibliothek, python3 -I -B)
# 2(a): Konstruktion von Omega-Daten ueber GF(2^k) (k = 3..8) mit rk(Sym^3) = 10 und rk(M) = 9
# 2(b): Erweiterung eines expliziten GF(16)-Beispiels um b0 (chi*N = 0) und Y-Fasern ((D), (S1), (V1), (V2))

import random
import time

t0 = time.perf_counter()

IRRED = {
    3: 0b1011,       # t^3 + t + 1
    4: 0b10011,      # t^4 + t + 1
    5: 0b100101,     # t^5 + t^2 + 1
    6: 0b1000011,    # t^6 + t + 1
    7: 0b10000011,   # t^7 + t + 1
    8: 0b100011101,  # t^8 + t^4 + t^3 + t^2 + 1
}


def make_gf(k):
    q = 1 << k
    poly = IRRED[k]
    # Log/exp tables for fast multiplication even at k=8
    exp = [0] * (2 * q)
    log = [0] * q
    x = 1
    for i in range(q - 1):
        exp[i] = x
        exp[i + q - 1] = x
        log[x] = i
        x <<= 1
        if x & q:
            x ^= poly
    mul = [[0] * q for _ in range(q)]
    for a in range(1, q):
        la = log[a]
        row = mul[a]
        for b in range(1, q):
            row[b] = exp[la + log[b]]
    inv = [0] * q
    for a in range(1, q):
        inv[a] = exp[(q - 1) - log[a]]
    sq = [mul[a][a] for a in range(q)]
    sqrt = [0] * q
    for a in range(q):
        sqrt[sq[a]] = a
    return q, mul, inv, sq, sqrt


def rref(M, mul, inv):
    rows = [r[:] for r in M]
    m, n = len(rows), len(rows[0])
    r, pivs = 0, []
    for c in range(n):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        ip = inv[rows[r][c]]
        rr = [mul[x][ip] for x in rows[r]]
        rows[r] = rr
        for i in range(m):
            fac = rows[i][c]
            if i != r and fac:
                for j in range(c, n):
                    rows[i][j] ^= mul[fac][rr[j]]
        pivs.append(c)
        r += 1
    return rows, r, pivs


def nullspace(M, mul, inv):
    rows, rk, pivs = rref(M, mul, inv)
    n = len(M[0])
    pivset = set(pivs)
    free = [c for c in range(n) if c not in pivset]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(pivs):
            v[pc] = rows[i][fc]
        basis.append(v)
    return basis


def solve_right_rows(E_Y, E_target, mul, inv):
    m, n, k = len(E_Y), len(E_Y[0]), len(E_target)
    M = [[E_Y[i][j] for i in range(m)] + [E_target[t][j] for t in range(k)] for j in range(n)]
    rows, rk, pivs = rref(M, mul, inv)
    if rk != m:
        return None
    for j in range(rk, n):
        if any(rows[j][m + t] != 0 for t in range(k)):
            return None
    X = [[0] * m for _ in range(k)]
    for idx, pc in enumerate(pivs):
        for t in range(k):
            X[t][pc] = rows[idx][m + t]
    return X


def sym3_matrix(n_vecs, mul, sq):
    S3 = []
    for n0, n1, n2 in n_vecs:
        S3.append([
            mul[sq[n0]][n0], mul[sq[n0]][n1], mul[sq[n0]][n2],
            mul[sq[n1]][n0], mul[sq[n1]][n1], mul[sq[n1]][n2],
            mul[sq[n2]][n0], mul[sq[n2]][n1], mul[sq[n2]][n2],
            mul[mul[n0][n1]][n2],
        ])
    return S3


def search_omega(k, trials=50, seed=42):
    q, mul, inv, sq, sqrt = make_gf(k)
    random.seed(seed)
    hits = []
    for trial in range(trials):
        a1 = [random.randint(0, q - 1) for _ in range(10)]
        a2 = [random.randint(0, q - 1) for _ in range(10)]
        Sa = [
            [1] * 10, a1, a2,
            [sqrt[x] for x in a1], [sqrt[x] for x in a2],
            [sqrt[mul[a1[w]][a2[w]]] for w in range(10)],
        ]
        eqs = []
        for s in Sa:
            eqs.append(s[:] + [0] * 10)
            eqs.append([0] * 10 + s[:])
            eqs.append([mul[s[w]][a1[w]] for w in range(10)] + [mul[s[w]][a2[w]] for w in range(10)])
        ns = nullspace(eqs, mul, inv)
        if not ns:
            continue
        vec = [0] * 20
        for b in ns:
            c = random.randint(1, q - 1)
            for j in range(20):
                vec[j] ^= mul[c][b[j]]
        v1, v2 = vec[:10], vec[10:]
        v0 = [mul[a1[w]][v1[w]] ^ mul[a2[w]][v2[w]] for w in range(10)]
        vs = [v0, v1, v2]
        req = [[mul[sq[vs[kk][w]]][vs[jj][w]] for w in range(10)] for kk in range(3) for jj in range(3)]
        rns = nullspace(req, mul, inv)
        if len(rns) != 1:
            continue
        r = rns[0]
        if any(x == 0 for x in r):
            continue
        n_vecs = [[mul[r[w]][vs[i][w]] for i in range(3)] for w in range(10)]
        if any(n_vecs[w][1] == 0 and n_vecs[w][2] == 0 for w in range(10)):
            continue
        S3 = sym3_matrix(n_vecs, mul, sq)
        if rref(S3, mul, inv)[1] != 10:
            continue
        # Direkte Rangpruefung fuer M (10x18), L (10x18) und J|_Omega (10x9), lam = 1
        E_M, E_L, E_J = [], [], []
        for w in range(10):
            n0, n1, n2 = n_vecs[w]
            c1, c2 = n2, n1
            hw = [sq[n0], sq[n1], sq[n2]]
            ms = [1, a1[w], a2[w], sq[a1[w]], mul[a1[w]][a2[w]], sq[a2[w]]]
            dms = [0, c1, c2, 0, n0, 0]
            E_M.append([mul[hw[i]][m] for i in range(3) for m in ms])
            E_L.append([mul[hw[i]][m] for i in range(3) for m in dms])
            E_J.append([mul[hw[i]][m] for i in range(3) for m in ms[:3]])
        rk_M = rref(E_M, mul, inv)[1]
        rk_L = rref(E_L, mul, inv)[1]
        rk_ML = rref([E_M[w] + E_L[w] for w in range(10)], mul, inv)[1]
        rk_J = rref(E_J, mul, inv)[1]
        if rk_M == 9 and rk_L == 9 and rk_ML == 9:
            hits.append((trial, a1, a2, n_vecs, r, vs, rk_J))
    return hits


print("=== Teil 2(a): Omega-Daten mit rk(Sym^3) = 10 und rk(M) = rk(L) = 9 ===")
for k in range(3, 9):
    hits = search_omega(k, trials=50, seed=42)
    rkJ_set = sorted({h[6] for h in hits})
    print(f"GF(2^{k:d}) (Poly {bin(IRRED[k])}): {len(hits):2d}/50 Treffer, beobachtete dim(J|_Omega) = {rkJ_set}")

# Explizites GF(16)-Beispiel mit moeglichst vielen Mehrfach-Schnittpunkten aus 200 Versuchen
q, mul, inv, sq, sqrt = make_gf(4)
hits16 = search_omega(4, trials=200, seed=42)
best = None
for h in hits16:
    trial, a1, a2, n_vecs, r, vs, rk_J = h
    pt_lines = {}
    for x in range(q):
        for y in range(q):
            ls = [w for w in range(10) if (mul[n_vecs[w][1]][x] ^ mul[n_vecs[w][2]][y] ^ n_vecs[w][0]) == 0]
            if ls:
                pt_lines[(x, y)] = ls
    hist = {}
    for ls in pt_lines.values():
        if len(ls) >= 2:
            hist[len(ls)] = hist.get(len(ls), 0) + 1
    score = hist.get(4, 0) * 10 + hist.get(3, 0) * 3
    if best is None or score > best[0]:
        best = (score, h, hist, pt_lines)

score, (trial, a1, a2, n_vecs, r, vs, rk_J), hist, pt_lines = best
kap = [inv[sq[x]] for x in r]
print(f"\nAusgewaehltes GF(16)-Beispiel (trial={trial}, Poly={bin(IRRED[4])}, lam=1):")
print(f"  rk(Sym^3)=10, rk(M)=9, rk(L)=9, im(M)=im(L), dim(J|_Omega)={rk_J}, Schnittpunkte(deg>=2)={hist}")
for w in range(10):
    n0, n1, n2 = n_vecs[w]
    assert (mul[n1][a1[w]] ^ mul[n2][a2[w]] ^ n0) == 0
    print(f"  w={w}: a=({a1[w]:2d},{a2[w]:2d}), n=(Delta={n0:2d}, c2={n1:2d}, c1={n2:2d}), kappa={kap[w]:2d}")

# Pruefe Orthogonalitaet von kappa, kappa*a1, kappa*a2 zu J|_Omega
E_J = []
for w in range(10):
    n0, n1, n2 = n_vecs[w]
    hw = [sq[n0], sq[n1], sq[n2]]
    E_J.append([mul[hw[i]][m] for i in range(3) for m in (1, a1[w], a2[w])])
for label, vec in [
    ("kappa", kap),
    ("kappa*a1", [mul[kap[w]][a1[w]] for w in range(10)]),
    ("kappa*a2", [mul[kap[w]][a2[w]] for w in range(10)]),
]:
    ok = True
    for col in range(9):
        s = 0
        for w in range(10):
            s ^= mul[vec[w]][E_J[w][col]]
        if s != 0:
            ok = False
            break
    print(f"  {label:8s} perp J|_Omega: {ok}")

# === Teil 2(b): Erweiterungsversuche am GF(16)-Beispiel ===
print("\n=== Teil 2(b): Erweiterungsversuche am GF(16)-Beispiel ===")

# 1) Pruefung auf b0 in GF(16)^10 mit chi*N = 0 (im(N) <= im(M) = V9)
aug = []
for i in range(3):
    aug.append([vs[i][w] for w in range(10)] + [0])
    rhs1 = rhs2 = 0
    for w in range(10):
        rhs1 ^= mul[vs[i][w]][n_vecs[w][2]]
        rhs2 ^= mul[vs[i][w]][n_vecs[w][1]]
    aug.append([mul[vs[i][w]][a1[w]] for w in range(10)] + [rhs1])
    aug.append([mul[vs[i][w]][a2[w]] for w in range(10)] + [rhs2])
rows_A, rkA, _ = rref([row[:10] for row in aug], mul, inv)
rows_aug, rkAug, pivs_aug = rref(aug, mul, inv)
b0_sols = 0
if rkA == rkAug:
    pivset = set(pivs_aug)
    free = [c for c in range(10) if c not in pivset]
    b0_part = [0] * 10
    for idx, pc in enumerate(pivs_aug):
        b0_part[pc] = rows_aug[idx][10]
    basis = []
    for fc in free:
        v = [0] * 10
        v[fc] = 1
        for idx, pc in enumerate(pivs_aug):
            v[pc] = rows_aug[idx][fc]
        basis.append(v)
    for c0 in range(q):
        for c1 in range(q):
            b0 = [b0_part[w] ^ mul[c0][basis[0][w]] ^ mul[c1][basis[1][w]] for w in range(10)]
            b1 = [mul[b0[w]][a1[w]] ^ n_vecs[w][2] for w in range(10)]
            b2 = [mul[b0[w]][a2[w]] ^ n_vecs[w][1] for w in range(10)]
            ok = True
            for i in range(3):
                s01 = s02 = s12 = 0
                for w in range(10):
                    fac = mul[kap[w]][sq[n_vecs[w][i]]]
                    s01 ^= mul[fac][mul[b0[w]][b1[w]]]
                    s02 ^= mul[fac][mul[b0[w]][b2[w]]]
                    s12 ^= mul[fac][mul[b1[w]][b2[w]]]
                if s01 or s02 or s12:
                    ok = False
                    break
            if ok:
                b0_sols += 1
print(f"1) Test b0 fuer chi*N = 0: gerader Teil rkA={rkA}, rkAug={rkAug} ({q**2} Kandidaten), volle Loesungen={b0_sols}")

# 2) Y-Faser-Erweiterung: (S1) rk(E_Y)=17, geom. (D), Maximierung von (V1)-Geraden und (V2)-Pruefung
E_M, E_L = [], []
for w in range(10):
    n0, n1, n2 = n_vecs[w]
    c1, c2 = n2, n1
    hw = [sq[n0], sq[n1], sq[n2]]
    ms = [1, a1[w], a2[w], sq[a1[w]], mul[a1[w]][a2[w]], sq[a2[w]]]
    dms = [0, c1, c2, 0, n0, 0]
    E_M.append([mul[hw[i]][m] for i in range(3) for m in ms])
    E_L.append([mul[hw[i]][m] for i in range(3) for m in dms])

a_set = {(a1[w], a2[w]) for w in range(10)}
cand_inter = [pt for pt, ls in pt_lines.items() if len(ls) >= 2 and pt not in a_set]
cand_inter.sort(key=lambda p: -len(pt_lines[p]))


def eval_config(c2_pts, c1_assign):
    rows_Y, fibers = [], []
    k2 = [0] * 10
    k1_al = [0] * 10
    for pt in c2_pts:
        p1, p2 = pt
        ms = [1, p1, p2, sq[p1], mul[p1][p2], sq[p2]]
        s = len(rows_Y)
        rows_Y.append([mul[sq[p1]][m] for m in ms] + ms + [0] * 6)
        rows_Y.append([mul[sq[p2]][m] for m in ms] + [0] * 6 + ms)
        fibers.append((pt, pt_lines[pt], 2, None, s, s + 2))
        for w in pt_lines[pt]:
            k2[w] += 1
    for pt, w0 in c1_assign:
        p1, p2 = pt
        ms = [1, p1, p2, sq[p1], mul[p1][p2], sq[p2]]
        mu1, mu2 = sq[n_vecs[w0][1]], sq[n_vecs[w0][2]]
        mu0 = mul[sq[p1]][mu1] ^ mul[sq[p2]][mu2]
        s = len(rows_Y)
        rows_Y.append([mul[mu0][m] for m in ms] + [mul[mu1][m] for m in ms] + [mul[mu2][m] for m in ms])
        fibers.append((pt, pt_lines[pt], 1, w0, s, s + 1))
        k1_al[w0] += 1
    if rref(rows_Y, mul, inv)[1] != 17:
        return None
    M_mat = solve_right_rows(rows_Y, E_M, mul, inv)
    L_mat = solve_right_rows(rows_Y, E_L, mul, inv)
    v1_lines = sum(
        1 for w in range(10)
        if all(all(M_mat[w][c] == 0 for c in range(s, e)) for pt, ls, dp, w0, s, e in fibers if w not in ls)
    )
    d_geom = sum(1 for w in range(10) if sum(1 for pt, ls, dp, w0, s, e in fibers if w in ls) >= 3)
    v2_fibs = 0
    inj_fibs = 0
    for pt, ls, dp, w0, s, e in fibers:
        M_blk = [[M_mat[w][c] for c in range(s, e)] for w in range(10)]
        L_blk = [[L_mat[w][c] for c in range(s, e)] for w in range(10)]
        rkM_b = rref(M_blk, mul, inv)[1]
        if rkM_b == dp:
            inj_fibs += 1
            if rref([M_blk[w] + L_blk[w] for w in range(10)], mul, inv)[1] == rkM_b:
                v2_fibs += 1
    return (v1_lines, d_geom, v2_fibs, inj_fibs, fibers, M_mat, L_mat, k2, k1_al)


# Suche A: volles geometrisches (D) (10/10 Geraden >= 3 Punkte) + rk(E_Y) = 17
best_D = None
random.seed(123)
for _ in range(1500):
    N2 = random.randint(0, 7)
    N1 = 17 - 2 * N2
    N = N1 + N2
    pool = cand_inter[:]
    random.shuffle(pool)
    pool.sort(key=lambda p: -(len(pt_lines[p]) + random.random() * 2.0))
    chosen, cnt = [], [0] * 10
    for pt in pool:
        if len(chosen) == N:
            break
        if any(cnt[w] < 3 for w in pt_lines[pt]):
            chosen.append(pt)
            for w in pt_lines[pt]:
                cnt[w] += 1
    used = set(chosen)
    for w in range(10):
        while cnt[w] < 3 and len(chosen) < N:
            pts_w = [pt for pt, ls in pt_lines.items() if w in ls and pt not in used and pt not in a_set]
            if not pts_w:
                break
            pt = random.choice(pts_w)
            chosen.append(pt); used.add(pt)
            for ww in pt_lines[pt]:
                cnt[ww] += 1
    if any(c < 3 for c in cnt) or len(chosen) > N:
        continue
    while len(chosen) < N:
        pt = random.choice([p for p in pt_lines if p not in used and p not in a_set])
        chosen.append(pt); used.add(pt)
    chosen.sort(key=lambda p: -len(pt_lines[p]))
    c2_pts, c1_pts, k2_tmp = [], [], [0] * 10
    for pt in chosen:
        if len(c2_pts) < N2 and all(k2_tmp[w] < 3 for w in pt_lines[pt]):
            c2_pts.append(pt)
            for w in pt_lines[pt]:
                k2_tmp[w] += 1
        else:
            c1_pts.append(pt)
    if len(c2_pts) != N2:
        continue
    k1_tmp, c1_assign = [0] * 10, []
    for pt in c1_pts:
        opts = [w for w in pt_lines[pt] if k2_tmp[w] + k1_tmp[w] < 3]
        w0 = max(opts, key=lambda w: k2_tmp[w] + k1_tmp[w]) if opts else pt_lines[pt][0]
        if k2_tmp[w0] + k1_tmp[w0] < 3:
            k1_tmp[w0] += 1
        c1_assign.append((pt, w0))
    res = eval_config(c2_pts, c1_assign)
    if res is None:
        continue
    key = (res[0], res[2], res[3], -N)
    if best_D is None or key > best_D[0]:
        best_D = (key, N2, N1, res)

# Suche B: Maximierung von (V1)-Geraden ohne harte (D)-Forderung
best_V1 = None
random.seed(7)
for _ in range(500):
    N2 = random.randint(2, 7)
    N1 = 17 - 2 * N2
    pool = cand_inter[:]
    random.shuffle(pool)
    pool.sort(key=lambda p: -(len(pt_lines[p]) + random.random() * 1.5))
    c2_pts, k2_tmp = [], [0] * 10
    for pt in pool:
        if len(c2_pts) == N2:
            break
        if all(k2_tmp[w] < 3 for w in pt_lines[pt]):
            c2_pts.append(pt)
            for w in pt_lines[pt]:
                k2_tmp[w] += 1
    if len(c2_pts) < N2:
        continue
    used = set(c2_pts)
    c1_assign, k1_tmp = [], [0] * 10
    for w in sorted(range(10), key=lambda w: -k2_tmp[w]):
        need = 3 - k2_tmp[w]
        if need <= 0 or len(c1_assign) + need > N1:
            continue
        pts_w = [pt for pt, ls in pt_lines.items() if w in ls and pt not in used and pt not in a_set]
        if len(pts_w) < need:
            continue
        pts_w.sort(key=lambda p: -len(pt_lines[p]))
        for pt in pts_w[:need]:
            c1_assign.append((pt, w)); used.add(pt); k1_tmp[w] += 1
    rem = N1 - len(c1_assign)
    for w in sorted(range(10), key=lambda w: k2_tmp[w] + k1_tmp[w]):
        if rem == 0:
            break
        pts_w = [pt for pt, ls in pt_lines.items() if w in ls and pt not in used and pt not in a_set]
        for pt in pts_w:
            if rem == 0:
                break
            c1_assign.append((pt, w)); used.add(pt); k1_tmp[w] += 1; rem -= 1
    if len(c1_assign) != N1:
        continue
    res = eval_config(c2_pts, c1_assign)
    if res is None:
        continue
    key = (res[0], res[1], res[2], res[3])
    if best_V1 is None or key > best_V1[0]:
        best_V1 = (key, N2, N1, res)

for title, item in [
    ("2a) Bestes Y-Modell mit vollem geom. (D) (10/10) und rk(E_Y)=17", best_D),
    ("2b) Bestes Y-Modell mit max. (V1)-Geraden und rk(E_Y)=17", best_V1),
]:
    _, N2, N1, (v1_lines, d_geom, v2_fibs, inj_fibs, fibers, M_mat, L_mat, k2, k1_al) = item
    print(f"\n{title}:")
    print(f"  N2={N2}, N1={N1}, N={N1+N2}, rk(M)={rref(M_mat, mul, inv)[1]}, rk(L)={rref(L_mat, mul, inv)[1]}")
    print(f"  (V1)-Geraden={v1_lines}/10, geom.(D)-Geraden={d_geom}/10, M|_Wp-injektiv={inj_fibs}/{len(fibers)}, (V2)-Fasern={v2_fibs}/{len(fibers)}")
    for w in range(10):
        geom_cnt = sum(1 for pt, ls, dp, w0, s, e in fibers if w in ls)
        v1_M = all(all(M_mat[w][c] == 0 for c in range(s, e)) for pt, ls, dp, w0, s, e in fibers if w not in ls)
        v1_L = all(all(L_mat[w][c] == 0 for c in range(s, e)) for pt, ls, dp, w0, s, e in fibers if w not in ls)
        act_on = sum(1 for pt, ls, dp, w0, s, e in fibers if w in ls and any(M_mat[w][c] != 0 for c in range(s, e)))
        print(f"    w={w}: |A(w)|={k2[w]+k1_al[w]} (k2={k2[w]}, k1_al={k1_al[w]}), geom_pts={geom_cnt}, aktiv_auf_L={act_on}, (V1)_M={str(v1_M):5s}, (V1)_L={str(v1_L):5s}")

print(f"\nLaufzeit: {time.perf_counter() - t0:.3f} s")
```

Ausgabe:

```text
=== Teil 2(a): Omega-Daten mit rk(Sym^3) = 10 und rk(M) = rk(L) = 9 ===
GF(2^3) (Poly 0b1011):  8/50 Treffer, beobachtete dim(J|_Omega) = [7]
GF(2^4) (Poly 0b10011): 20/50 Treffer, beobachtete dim(J|_Omega) = [7]
GF(2^5) (Poly 0b100101): 31/50 Treffer, beobachtete dim(J|_Omega) = [7]
GF(2^6) (Poly 0b1000011): 41/50 Treffer, beobachtete dim(J|_Omega) = [7]
GF(2^7) (Poly 0b10000011): 45/50 Treffer, beobachtete dim(J|_Omega) = [7]
GF(2^8) (Poly 0b100011101): 50/50 Treffer, beobachtete dim(J|_Omega) = [7]

Ausgewaehltes GF(16)-Beispiel (trial=9, Poly=0b10011, lam=1):
  rk(Sym^3)=10, rk(M)=9, rk(L)=9, im(M)=im(L), dim(J|_Omega)=7, Schnittpunkte(deg>=2)={2: 22, 4: 2, 3: 3}
  w=0: a=( 4, 0), n=(Delta= 5, c2=12, c1= 5), kappa= 5
  w=1: a=(13, 2), n=(Delta=12, c2= 8, c1= 7), kappa= 7
  w=2: a=( 5, 7), n=(Delta= 2, c2= 7, c1= 9), kappa= 2
  w=3: a=( 8, 5), n=(Delta= 3, c2= 4, c1= 1), kappa= 2
  w=4: a=(14,13), n=(Delta= 3, c2= 1, c1= 1), kappa=15
  w=5: a=( 7,15), n=(Delta= 6, c2=13, c1=11), kappa= 6
  w=6: a=( 2,15), n=(Delta=13, c2=14, c1= 3), kappa= 8
  w=7: a=(14, 6), n=(Delta= 2, c2= 5, c1= 7), kappa= 8
  w=8: a=( 3,12), n=(Delta= 2, c2= 9, c1= 8), kappa= 9
  w=9: a=( 1, 1), n=(Delta=11, c2=10, c1= 1), kappa= 1
  kappa    perp J|_Omega: True
  kappa*a1 perp J|_Omega: True
  kappa*a2 perp J|_Omega: True

=== Teil 2(b): Erweiterungsversuche am GF(16)-Beispiel ===
1) Test b0 fuer chi*N = 0: gerader Teil rkA=8, rkAug=8 (256 Kandidaten), volle Loesungen=0

2a) Bestes Y-Modell mit vollem geom. (D) (10/10) und rk(E_Y)=17:
  N2=0, N1=17, N=17, rk(M)=9, rk(L)=9
  (V1)-Geraden=5/10, geom.(D)-Geraden=10/10, M|_Wp-injektiv=17/17, (V2)-Fasern=0/17
    w=0: |A(w)|=3 (k2=0, k1_al=3), geom_pts=3, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=1: |A(w)|=3 (k2=0, k1_al=3), geom_pts=3, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=2: |A(w)|=3 (k2=0, k1_al=3), geom_pts=4, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=3: |A(w)|=3 (k2=0, k1_al=3), geom_pts=3, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=4: |A(w)|=3 (k2=0, k1_al=3), geom_pts=6, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=5: |A(w)|=0 (k2=0, k1_al=0), geom_pts=3, aktiv_auf_L=3, (V1)_M=False, (V1)_L=False
    w=6: |A(w)|=0 (k2=0, k1_al=0), geom_pts=3, aktiv_auf_L=3, (V1)_M=False, (V1)_L=False
    w=7: |A(w)|=1 (k2=0, k1_al=1), geom_pts=3, aktiv_auf_L=3, (V1)_M=False, (V1)_L=False
    w=8: |A(w)|=1 (k2=0, k1_al=1), geom_pts=3, aktiv_auf_L=2, (V1)_M=False, (V1)_L=False
    w=9: |A(w)|=0 (k2=0, k1_al=0), geom_pts=3, aktiv_auf_L=3, (V1)_M=False, (V1)_L=False

2b) Bestes Y-Modell mit max. (V1)-Geraden und rk(E_Y)=17:
  N2=3, N1=11, N=14, rk(M)=9, rk(L)=9
  (V1)-Geraden=6/10, geom.(D)-Geraden=8/10, M|_Wp-injektiv=14/14, (V2)-Fasern=0/14
    w=0: |A(w)|=3 (k2=1, k1_al=2), geom_pts=3, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=1: |A(w)|=3 (k2=1, k1_al=2), geom_pts=3, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=2: |A(w)|=3 (k2=1, k1_al=2), geom_pts=5, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=3: |A(w)|=0 (k2=0, k1_al=0), geom_pts=3, aktiv_auf_L=3, (V1)_M=False, (V1)_L=False
    w=4: |A(w)|=3 (k2=2, k1_al=1), geom_pts=4, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=5: |A(w)|=3 (k2=1, k1_al=2), geom_pts=4, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=6: |A(w)|=0 (k2=0, k1_al=0), geom_pts=0, aktiv_auf_L=0, (V1)_M=False, (V1)_L=False
    w=7: |A(w)|=0 (k2=0, k1_al=0), geom_pts=0, aktiv_auf_L=0, (V1)_M=False, (V1)_L=False
    w=8: |A(w)|=3 (k2=1, k1_al=2), geom_pts=4, aktiv_auf_L=3, (V1)_M=True , (V1)_L=True 
    w=9: |A(w)|=0 (k2=0, k1_al=0), geom_pts=3, aktiv_auf_L=3, (V1)_M=False, (V1)_L=False

Laufzeit: 1.421 s
```

### 2.3 Einordnung des Laufs

- **Was Teil 2(a) zeigt:** Der reine `Ω`-Weg ist **offen** — über jedem getesteten Körper `GF(2^k)` (`k = 3, ..., 8`) existieren reichlich explizite `Ω`-Konfigurationen mit `rk Sym³(n) = 10` und `rk M = rk L = 9`, `im M = im L` (bis hin zu `50/50` Zufallstreffern über `GF(256)`). Alle gefundenen Beispiele haben `dim(J|_Ω) = 7` mit `κ, κ a_1, κ a_2 ⊥ J|_Ω`.
- **Was Teil 2(b) zeigt:** Am expliziten `GF(16)`-Beispiel (`trial = 9`, `2` Vierfach- und `3` Dreifach-Schnittpunkte) lassen sich das volle geometrische `(D)` (`10/10` Geraden mit `≥ 3` Punkten), `Σ d_P = 17`, `rk E_Y = 17` und Injektivität aller Blöcke `M|_{W_P}` gemeinsam realisieren. Auf jeder Geraden mit `|A(ω)| = 3` gelten `(V1)_M` und `(V1)_L` automatisch, wobei zusätzliche nicht ausgerichtete 1-dim Fasern (z. B. `w = 4` mit `6` geometrischen Punkten und genau `3` aktiven) exakt verschwinden. Die Erweiterung scheitert im Beispiel an zwei Stellen:
  1. bereits `Ω`-seitig existiert kein `b_0 ∈ GF(16)^{10}` mit `χ N = 0` (`0/256` Kandidaten erfüllen die ungeraden Gleichungen);
  2. `Y`-seitig bricht `(V1)` (und in der Folge die Blockbedingung `(V2)`) an den übrigen `4` bis `5` Geraden ab, weil das Gesamtbudget `Σ d_P = 17` die Bedingung `|A(ω)| = 3` nicht gleichzeitig auf allen zehn Geraden speisen kann — genau die in Teil 1 allgemein hergeleitete Schranke.
- **Was der Lauf NICHT zeigt:** Eine Suche über festem `GF(2^k)` schließt nichts allgemein aus; die allgemeine Unmöglichkeit von Zweig `(V1)` folgt ausschließlich aus der körperunabhängigen Herleitung in Teil 1, nicht aus den Stichproben in Teil 2(b).

---

## Schluss: Hergeleitet / Skizze / Offen

- **hergeleitet (Prosa):**
  - Eindeutigkeit der ausgerichteten Geraden je 1-dim Faser in Charakteristik `2` (Hilfssatz 1).
  - Lokale Geradenschranken `Σ_{P ∈ S_ω} d_P ≤ 8` und `|A(ω)| = k_2(ω) + k_1^{al}(ω) ≤ 3` aus `ev_{2,L_ω}` (Hilfssatz 2).
  - Vandermonde-Dichotomie auf jeder Geraden `L_ω` unter `(V1)` und `(V2)`: entweder Typ I (`k_2(ω) + k_1^{al}(ω) = 3`, keine aktiven nicht ausgerichteten 1-dim Fasern) oder Typ II (`k_2(ω) + k_1^{na}(ω) ≥ 6`, `k_2(ω) + k_1^{al}(ω) ≤ 2`) (Hilfssatz 3).
  - Vollständiger globaler Widerspruch für alle `(B, N_2)` im Zweig `(V1)` von Fall A für `⟨3,2,9⟩` in Charakteristik `2` über Inklusion-Exklusion, die globale Doppelzählung `(I)–(II)`, Paarsummen-Konvexität auf den `N_2` zweidimensionalen Fasern und die Schranke von höchstens `8` Dreipunktgeraden auf `8` Punkten (Abschnitt 1.4).
  - Die `χ`-Relation `span(χ, χ a_1, χ a_2) ⊆ (J|_Ω)^⊥` bei `rk M = 9` (Abschnitt 1.5) sowie die konstruktive Existenz reiner `Ω`-Daten mit `rk Sym³ = 10` und `rk M = 9` über `GF(2^k)` für `3 ≤ k ≤ 8` (Abschnitt 2.1–2.2).
- **Skizze:**
  - Die alternative Schließung des Teilfalls `B = 0` über `χ` (`|S_χ| ≥ 6` und `k_P ∈ {0, 3, 4}` auf 2-dim Fasern) sowie die heuristische `Y`-Erweiterungssuche in Teil 2(b).
- **offen:**
  - Unabhängige Gegenlesung (und ggf. Lean-Formalisierung) der Herleitung aus Teil 1.
  - Für den Gesamtausschluss von Fall A bei `⟨3,2,9⟩` in Charakteristik `2` bleibt weiterhin der komplementäre Zweig **„`(V1)` scheitert“** (`r_0 = 7`, `dim J_0 = 2`, Gleichungsliste `(R1)–(R9)` in `gemini-16-char2-m9-v1-restfall.md`) offen.
