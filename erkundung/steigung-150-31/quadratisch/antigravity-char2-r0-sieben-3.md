Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r_0 = 7`: Teil 0 (`jordan_2+1`), `Ω`-`Y`-Kopplung und Fallunterscheidung nach `N_2`

## Überblick und Reihenfolge der `N_2`-Analyse — übernommen (antigravity-char2-r0-sieben.md §§1–7, antigravity-char2-r0-sieben-2.md §§2–6)

Diese Arbeit setzt `antigravity-char2-r0-sieben.md` (PR 436) und `antigravity-char2-r0-sieben-2.md` (PR 446) unter Berücksichtigung der Lesungen `pruefung-char2-r0-sieben.md` und `pruefung-char2-r0-sieben-2.md` fort. Wir arbeiten im Restfall aus §6.1 von `antigravity-char2-r0-sieben-2.md`: `⟨3,2,9⟩`, Charakteristik `2`, Fall A, `r_0 = 7` (`(R1)–(R9)`), `rk M = 10`, `dim ker T = 1`, `p* = (0, 0)`, `E*` vom Typ `diag_3`, `jordan_2+1` oder `jordan_3`, `r_λ = 3` und `(M_1, M_2, M_3) ≢ 0` auf `Y`, gekoppelt mit Korollar 5a und Satz 10 auf `Ω`.

**Wahl des Ausgangswerts `N_2 = 4` (Begründung in zwei Sätzen):** Bei `N_2 = 4` erzwingt die Bézout-Schranke `|Z(E*)| ≤ 3` eindeutig den Normalformtyp `diag_3` mit `P_2 \ {p*} = Z(E*)` (also `S = P_1`, `|S| = 9`), und die Auswertung `ev_{P_2} : W_even → W_{P_2}` (`8 → 8`) hat Rang `8` (allgemeine Lage) bzw. `7` (kollineare Lage). Dadurch fixieren die Bedingungen auf `P_2` die zu `v^{(2)} ∈ U_0` gehörigen Kubiken `C_{ℓ_k(A) v^{(2)}}` bis auf niedere Freiheitsgrade (Kegelschnittbüschel `span{K_1, K_2}` bzw. Linearformen `L_1, L_2`), sodass sich `N_2 = 4` über jedem Körper der Charakteristik `2` ausschließen lässt.

**Ergebnisübersicht:**

| Teil / Wert | Ergebnis über jedem Körper `F` (`char F = 2`) | Marke |
|---|---|---|
| Teil 0 (`jordan_2+1`, `K_2(A, B)` und `L · R ↦ L(A)² h_R`) | Alle Lagen von `q` explizit nachgerechnet (inkl. Korrektur einer Koordinatenbezeichnung für `V(I*)` aus PR 446); `L · R ↦ L(A)² h_R` direkt in zwei Zeilen hergeleitet | hergeleitet (Prosa) |
| Allgemeine `Ω`-`Y`-Kopplung (Satz 10 → Satz 11) | `0 ≠ T(j*) = A_1 w_1 + A_2 w_2 ∈ A_1 H_Y + A_2 H_Y` und zwei Grad-5-Identitäten `Ψ_{Ω,1} = Ψ_{Ω,2} = 0` auf `S`; die Relation `λ_1 a_1 + λ_2 a_2 + μ_1 b_1 + μ_2 b_2 = 0` auf `supp(χ)` schränkt `(a^Ω, b^Ω, c^Ω)` ein, liefert aber allein keine direkte Bedingung an `C_j^{(i)}` oder `r_λ` auf `Y` | hergeleitet (Prosa) |
| `N_2 = 4` (`|P_1| = 9`) | **Ausgeschlossen** über jedem Körper der Charakteristik `2` (Satz 12, Fall A allgemeine Lage und Fall B kollinear) | hergeleitet (Prosa) |
| `N_2 = 3` (`|P_1| = 11`) | `jordan_3` ausgeschlossen; im kollinearen Unterfall `p*, q_1, q_2 ∈ L_0` gelten `ker(ev_{P_2}|_{W_even}) = A_2² H_Y`, `P_1 ∩ L_0 = ∅`, `A_2 v^{(i)} = A_2² h_i` und `Y ∣ C_j^{(2)}` (Satz 13, §3.1 hergeleitet (Prosa)); Gesamtausschluss verbleibt mit genauer fehlender Aussage (§3.2) | offen |
| `N_2 = 2` (`|P_1| = 13`) | Verbleibt mit genauer fehlender Aussage (`rk(ev_{P_2}|_{W_even}) = 4`, `B_0 ≤ 2`, `2|S| ≥ 22 > 21`) | offen |
| `N_2 = 1` (`|P_1| = 15`) | Verbleibt mit genauer fehlender Aussage (`rk(ev_{P_2}|_{W_even}) = 2`, einziger Wert mit `B_0 = 3`, `2|S| ≥ 24 > 21`) | offen |

---

## 0. Teil 0: Explizite Nachrechnung von `K_2(A, B)` für `jordan_2+1` und `L · R ↦ L(A)² h_R` — hergeleitet (Prosa)

Im Abschnitt „Nur gelesen in Teil 2“ (sowie im Nachtrag) von `pruefung-char2-r0-sieben-2.md` blieben zwei algebraische Bausteine aus Satz 7 und Satz 9 von `antigravity-char2-r0-sieben-2.md` noch explizit nachzurechnen: die Werte von `K_2(A, B) := {P ∈ F_bar[Z, X, Y]_2 : A P, B P ∈ I_3*}` für die Normalform `jordan_2+1` (einschließlich `q ∉ V(I*)`) sowie die Zuordnung `R ↦ h_R`, `L · R ↦ L(A)² h_R` unter der Isomorphie `W_even / ⟨w*⟩ ≅ I_3*`. Beides wird hier vollständig ausgeschrieben.

### 0.1 `K_2(A, B)` für `jordan_2+1` (alle Lagen von `q`) — hergeleitet (Prosa)

Für die Normalform `jordan_2+1` mit `E* P = (X, 0, Y)ᵀ` (für `P = (Z, X, Y)ᵀ`) ist nach Satz 7 und dem Nachtrag von `pruefung-char2-r0-sieben-2.md`:
```text
Q*(P) = P × E* P = (X Y,  X Y + Y Z,  X²)ᵀ,
I_2*  = span{X Y, Y Z, X²}               (dim = 3),
I_3*  = span{X Y Z, X² Y, X Y², Y Z², Y² Z, X² Z, X³}   (dim = 7).
```
Die drei fehlenden Monome in `F_bar[Z, X, Y]_3` sind also **`Z³`**, **`X Z²`** und **`Y³`**: Eine Kubik `C ∈ F_bar[Z, X, Y]_3` liegt genau dann in `I_3*`, wenn ihre drei Koeffizienten `[Z³] C`, `[X Z²] C` und `[Y³] C` verschwinden.

**Korrektur der Punktbezeichnung aus PR 446:** Das Nullstellengebilde von `I* = ⟨X Y, Y Z, X²⟩` ist
```text
V(I*) = {[Z : X : Y] ∈ P²(F_bar) : X² = 0, Y Z = 0} = {q_1, q_2}
      mit q_1 := [1 : 0 : 0]   und   q_2 := [0 : 0 : 1].
```
*(Hinweis: In `antigravity-char2-r0-sieben-2.md`, Satz 9 Fall 2, waren die Projektivkoordinaten der beiden Punkte versehentlich als `[0:0:1]` und `[0:1:0]` bezeichnet; die zugehörigen Maximalideale `⟨X, Y⟩` und `⟨X, Z⟩` sowie die Dimensionsangaben `dim K_2 = 4` waren davon nicht betroffen.)*

Schreibe eine allgemeine homogene Quadrik als
```text
P(Z, X, Y) = c_{ZZ} Z² + c_{ZX} Z X + c_{ZY} Z Y + c_{XX} X² + c_{XY} X Y + c_{YY} Y².
```
Für eine Linearform `L = α Z + β X + γ Y` lauten die drei relevanten Koeffizienten von `L · P`:
```text
[Z³](L P)   = α c_{ZZ},
[X Z²](L P) = α c_{ZX} + β c_{ZZ},
[Y³](L P)   = γ c_{YY}.
```
Damit ergeben sich alle Lagen des Schnittpunkts `q = [z_0 : x_0 : y_0] = V(A, B)` unmittelbar durch Einsetzen:

1. **Lage `q_1 = [1 : 0 : 0] ∈ V(I*)` (`⟨A, B⟩ = ⟨X, Y⟩`):**
   - `X P ∈ I_3*` (`(α, β, γ) = (0, 1, 0)`): `[X Z²](X P) = c_{ZZ} = 0`.
   - `Y P ∈ I_3*` (`(α, β, γ) = (0, 0, 1)`): `[Y³](Y P) = c_{YY} = 0`.
   Es entfallen genau `Z²` und `Y²`, also
   ```text
   K_2(X, Y) = span{X Y, Y Z, X², Z X}     (dim = 4).
   ```

2. **Lage `q_2 = [0 : 0 : 1] ∈ V(I*)` (`⟨A, B⟩ = ⟨X, Z⟩`):**
   - `X P ∈ I_3*` (`(0, 1, 0)`): `c_{ZZ} = 0`.
   - `Z P ∈ I_3*` (`(1, 0, 0)`): `c_{ZZ} = 0` und `c_{ZX} = 0`.
   Es entfallen genau `Z²` und `Z X`, also
   ```text
   K_2(X, Z) = span{X Y, Y Z, X², Y²}     (dim = 4).
   ```

3. **Lage `q = [z_0 : x_0 : y_0] ∉ V(I*)`:**
   - *Fall 3a (`x_0 ≠ 0`, normiere `x_0 = 1`):* `⟨A, B⟩ = ⟨Z + z_0 X, Y + y_0 X⟩`.
     - `(Z + z_0 X) P ∈ I_3*` (`(1, z_0, 0)`): `c_{ZZ} = 0` und `c_{ZX} + z_0 c_{ZZ} = 0`, also `c_{ZZ} = c_{ZX} = 0`.
     - `(Y + y_0 X) P ∈ I_3*` (`(0, y_0, 1)`): `c_{YY} = 0`.
   - *Fall 3b (`x_0 = 0`, dann wegen `q ∉ V(I*)` zwingend `z_0 ≠ 0` und `y_0 ≠ 0`, normiere `z_0 = 1`):* `⟨A, B⟩ = ⟨X, Y + y_0 Z⟩`.
     - `X P ∈ I_3*` (`(0, 1, 0)`): `c_{ZZ} = 0`.
     - `(Y + y_0 Z) P ∈ I_3*` (`(y_0, 0, 1)`): `y_0 c_{ZX} = 0` (also `c_{ZX} = 0` wegen `y_0 ≠ 0`) und `c_{YY} = 0`.
   In beiden Fällen entfallen genau `Z², Z X, Y²`, also
   ```text
   K_2(A, B) = span{X Y, Y Z, X²} = I_2*     (dim = 3).
   ```

In allen Lagen gilt damit `dim K_2(A, B) ≤ 4` (und `= 3` außerhalb `V(I*)`), sodass Satz 9 Fall 2 (`dim(V_3 ∩ I_2*) ≥ 2 ⇒ r_λ ≤ 2`) auch für `jordan_2+1` lückenlos trägt.

### 0.2 Direkte Herleitung der Zuordnung `R ↦ h_R`, `L · R ↦ L(A)² h_R` — hergeleitet (Prosa)

Unter der Frobenius-semilinearen Isomorphie `W_even / ⟨w*⟩ ≅ I_3*` aus Satz 7 (`w_D ↦ C_{w_D} = (E P) · Q*(P)` mit `D = E^{[2]}`) gilt für jede Quadrik `R = c_0 Q*_0 + c_1 Q*_1 + c_2 Q*_2 ∈ I_2*` und jede Linearform `L(Z, X, Y) = a_0 Z + a_1 X + a_2 Y`:
Setze `h_R := c_0² h_0 + c_1² h_{11} + c_2² h_{22} ∈ H_Y`. In Charakteristik `2` ist `L(A)² = a_0² I + a_1² A_1² + a_2² A_2²`, sodass das Element `L(A)² h_R ∈ W_even` genau die Rang-1-Koeffizientenmatrix
```text
D = (c_0², c_1², c_2²)ᵀ (a_0², a_1², a_2²) = E^{[2]}     mit E = (c_0, c_1, c_2)ᵀ (a_0, a_1, a_2)
```
besitzt. Wegen `E P = (a_0 Z + a_1 X + a_2 Y) · (c_0, c_1, c_2)ᵀ = L(P) · (c_0, c_1, c_2)ᵀ` folgt unmittelbar:
```text
C_{L(A)² h_R}(P) = (E P) · Q*(P) = L(P) · (c_0 Q*_0(P) + c_1 Q*_1(P) + c_2 Q*_2(P)) = L(P) · R(P).
```
Speziell für `L = Z` (`a = (1, 0, 0)`) entspricht `Z · R` genau `h_R ∈ H_Y`, `X · R` genau `A_1² h_R` und `Y · R` genau `A_2² h_R`. Auf jeder 1-dim Faser `P = (1, x, y) ∈ S = P_1 \ Z(E*)` folgt zudem (mit demselben nichtnulligen Proportionalitätsfaktor `κ_P` wie für `W_even`):
```text
h_R|_P = κ_P · R(1, x, y)²,     (A_1 h_R)|_P = κ_P · x R(1, x, y)²,     (A_2 h_R)|_P = κ_P · y R(1, x, y)².
```

---

## 1. Allgemeine Rückkopplung von Satz 10 (`Ω`) auf `Y` — hergeleitet (Prosa)

Wir untersuchen zunächst für alle `N_2 ∈ {1, 2, 3, 4}` gemeinsam, welche Bedingungen Satz 10 (`j* = A_1 u_1 + A_2 u_2 ∈ J_0` sowie die lineare Relation `λ_1 a_1 + λ_2 a_2 + μ_1 b_1 + μ_2 b_2 = 0` auf `supp(χ)`) an die Kubiken `C_j^{(i)}` und an `r_λ` auf `Y` zurückgeben.

### 1.1 Rückkopplung von `j*`: `T(j*) ∈ A_1 H_Y + A_2 H_Y` und zwei Grad-5-Identitäten auf `S` — hergeleitet (Prosa)

**Satz 11 (Konstantenfreiheit von `T(j*)` und zwei Grad-5-Kopplungsgleichungen auf `S`) — hergeleitet (Prosa).**
*Sei `0 ≠ j* = A_1 u_1 + A_2 u_2 ∈ J_0 ∩ (A_1 H_Y + A_2 H_Y)` das konstantenfreie Element aus Satz 10(2) (mit `u_1, u_2 ∈ H_Y`, `j*|_{p*} = 0`). Sei `j^{(1)} = u_0^{(1)} + A_1 u_1^{(1)} + A_2 u_2^{(1)} ∈ J_0` (`u_k^{(1)} ∈ H_Y`) eine Ergänzung zu einer Basis `{j^{(1)}, j*}` von `J_0`, und seien `v^{(1)}, v^{(2)} ∈ U_0` Urbilder unter `T : U_0 → J_0` mit `T(v^{(1)}) = j^{(1)}`, `T(v^{(2)}) = j*` und `v^{(2)}|_{p*} = 0`. Dann gelten über jedem Körper `F` der Charakteristik `2`:*
1. *Auf `Ω` gilt **`N(j*) = b_0^Ω L(j*)`** und **`χ(b_0^Ω L(j*)) = 0`**. Daraus folgt*
   ```text
   0 ≠ T(j*) = A_1 w_1 + A_2 w_2 ∈ A_1 H_Y + A_2 H_Y     (w_1, w_2 ∈ H_Y)
   ```
   *(wiederum mit verschwindenden Konstanttermen) sowie auf `Ω`:*
   ```text
   a_1^Ω w_1|_Ω + a_2^Ω w_2|_Ω = M(T(j*)) = L(j*) = c_1^Ω u_1|_Ω + c_2^Ω u_2|_Ω.
   ```
2. *Bezeichnen `U_0, U_1, U_2, R_1, R_2, W_1, W_2 ∈ I_2*` die Quadriken mit `h_{U_k} = u_k^{(1)}`, `h_{R_k} = u_k` und `h_{W_k} = w_k` (gemäß §0.2), und `C_j^{(i)} ∈ I_3*` die Kubiken zu `v^{(i)}, A_1 v^{(i)}, A_2 v^{(i)}` (`i ∈ {1, 2}`, `j ∈ {0, 1, 2}`), so verschwinden auf **jedem** Punkt `P = [1 : x : y] ∈ S = P_1 \ Z(E*)` die beiden homogenen Polynome vom **Grad `5`** in `(I*²)_5`:*
   ```text
   Ψ_{Ω,1}(Z, X, Y) := U_0 C_0^{(2)} + U_1 C_1^{(2)} + U_2 C_2^{(2)} + R_1 C_1^{(1)} + R_2 C_2^{(1)} = 0,
   Ψ_{Ω,2}(Z, X, Y) := X R_1² + Y R_2² + W_1 C_1^{(2)} + W_2 C_2^{(2)} = 0.
   ```

*Herleitung.*
Vorab zur Normierung `v^{(2)}|_{p*} = 0`: Da `T_{p*}(v^{(2)}|_{p*}) = j*|_{p*} = 0` und `ker(T_{p*}) = ⟨w*|_{p*}⟩` (nach Satz 5, `dim ker T = 1`), lässt sich durch Addition eines eindeutigen Vielfachen von `w* ∈ U_0 ∩ ker T` stets `v^{(2)}|_{p*} = 0` bei unverändertem `T(v^{(2)}) = j*` erreichen.

1. Nach Hilfssatz 0b (`antigravity-char2-r0-sieben.md` §1.2) ist `N(A_i h_Y) = b_0^Ω b_i^Ω h_Ω` (da die Grad-2-Homogenisierungen von `X` bzw. `Y` gleich `Z X` bzw. `Z Y` sind). Mit `b_i = a_i b_0 + c_i` und `M(j*) = a_1^Ω u_1|_Ω + a_2^Ω u_2|_Ω = 0` folgt auf `Ω` in `char F = 2`:
   ```text
   N(j*) = N(A_1 u_1 + A_2 u_2)
         = b_0^Ω (b_1^Ω u_1|_Ω + b_2^Ω u_2|_Ω)
         = (b_0^Ω)² (a_1^Ω u_1|_Ω + a_2^Ω u_2|_Ω) + b_0^Ω (c_1^Ω u_1|_Ω + c_2^Ω u_2|_Ω)
         = b_0^Ω L(j*).
   ```
   Nach Korollar 5a für `N` (`antigravity-char2-r0-sieben.md` §7.1) ist `χ ∘ N` allein auf `W_{p*}` (`p* = (0, 0)`) getragen, also `χ(N(A_1 H_Y + A_2 H_Y)) = 0`. Da `j* ∈ A_1 H_Y + A_2 H_Y`, folgt **`χ(b_0^Ω L(j*)) = χ(N(j*)) = 0`**.

   Nach `(R5)` (`antigravity-char2-r0-sieben.md` §1.1, Punkt 6) gilt `T(J_0) ⊆ H_Y · P_1`, und wegen der Injektivität von `T|_{H_Y · P_1}` (ebd., Punkt 5) ist `T(j*) ≠ 0`. Schreibe `T(j*) = w_0 + A_1 w_1 + A_2 w_2` mit `w_0 = c_0 h_0 + c_1 h_{11} + c_2 h_{22}` und `w_1, w_2 ∈ H_Y`. Wegen `T(j*)|_{p*} = T_{p*}(j*|_{p*}) = 0`, `h_0|_{p*} = 0` und linearer Unabhängigkeit von `{h_{11}|_{p*}, h_{22}|_{p*}}` folgen sofort `c_1 = c_2 = 0`, also `w_0 = c_0 h_0`. Anwendung des Funktionals `ψ_b := (χ · b_0^Ω) ∘ M` aus Satz 10(2) (`ψ_b(h_0) = 1`, `ψ_b(A_1 H_Y + A_2 H_Y) = 0`) ergibt dann unter Nutzung von `M(T(j*)) = L(j*)`:
   ```text
   c_0 = ψ_b(T(j*)) = χ(b_0^Ω M(T(j*))) = χ(b_0^Ω L(j*)) = 0.
   ```
   Also gilt `w_0 = 0`, d. h. `0 ≠ T(j*) = A_1 w_1 + A_2 w_2 ∈ A_1 H_Y + A_2 H_Y`, und `M(T(j*)) = L(j*)` liefert unmittelbar `a_1^Ω w_1|_Ω + a_2^Ω w_2|_Ω = c_1^Ω u_1|_Ω + c_2^Ω u_2|_Ω`.

2. Auf jeder 1-dim Faser `P = (x, y) ∈ S = P_1 \ Z(E*)` wirkt `T_P` wegen `(V2)` (`T_P ≠ 0`) als ein nichtnulliger Skalar `t_P ∈ F_bar*`. Aus `T(v^{(1)}) = j^{(1)}`, `T(v^{(2)}) = j*` und `T(j*) = A_1 w_1 + A_2 w_2` folgen auf `W_P`:
   ```text
   j^{(1)}|_P = t_P · v^{(1)}|_P,     j*|_P = t_P · v^{(2)}|_P,     T(j*)|_P = t_P · j*|_P.
   ```
   Elimination von `t_P ≠ 0` liefert die beiden fasernweisen Identitäten
   ```text
   j^{(1)}|_P · v^{(2)}|_P + j*|_P · v^{(1)}|_P = 0     und     (j*|_P)² + v^{(2)}|_P · T(j*)|_P = 0.
   ```
   Nach §0.2 und Satz 7 (`w|_P = κ_P C_w(1, x, y)²` mit `κ_P ≠ 0` für alle `w ∈ W_even` sowie `x (C_0^{(i)})² = (C_1^{(i)})²`, `y (C_0^{(i)})² = (C_2^{(i)})²` auf `S`) ergibt Division durch `κ_P² ≠ 0`:
   - aus der ersten Identität:
     `(U_0² + x U_1² + y U_2²) (C_0^{(2)})² + (x R_1² + y R_2²) (C_0^{(1)})² = (U_0 C_0^{(2)} + U_1 C_1^{(2)} + U_2 C_2^{(2)} + R_1 C_1^{(1)} + R_2 C_2^{(1)})² = 0`;
   - aus der zweiten Identität:
     `(x R_1² + y R_2²)² + (C_0^{(2)})² (x W_1² + y W_2²) = (x R_1² + y R_2² + W_1 C_1^{(2)} + W_2 C_2^{(2)})² = 0`.
   Wurzelziehen in `char F = 2` und Homogenisierung in `(Z, X, Y)` liefern exakt `Ψ_{Ω,1}(1, x, y) = 0` und `Ψ_{Ω,2}(1, x, y) = 0` für alle `P = (x, y) ∈ S`. Da jeder Summand in `I_2* · I_3*` bzw. `⟨X, Y⟩ · (I_2*)²` liegt, gehören beide Polynome zu `(I*²)_5`.

**Bemerkung (Wirkung von `j*` auf `C_j^{(i)}` und `r_λ`):** `Ψ_{Ω,1}` und `Ψ_{Ω,2}` geben echte, von `Ω` (über `J_0 = ker(M|_{H_Y · P_1})` und `T(j*)`) bestimmte **Grad-5-Bedingungen** an die Kubiken `C_j^{(i)}` auf `S` zurück (linear in `C_j^{(i)}`, niedrigerer Grad als die Grad-7-Gleichungen `Φ_1, Φ_2` auf `Y` allein). Insbesondere gilt: Verschwindet `Ψ_{Ω,2}` sogar identisch als Polynom, so muss `X R_1² + Y R_2² = W_1 C_1^{(2)} + W_2 C_2^{(2)}` exakt in `F_bar[Z, X, Y]_5` gelten (was wegen `∂_X(X R_1² + Y R_2²) = R_1²`, `∂_Y(X R_1² + Y R_2²) = R_2²` und `(R_1, R_2) ≠ (0, 0)` nie trivial ist). Eine direkte Einschränkung an `r_λ` folgt aus `Ψ_{Ω,1}, Ψ_{Ω,2}` allein jedoch nicht ohne Kontrolle der möglichen Nullstellenanzahl auf `S`.

### 1.2 Analyse der linearen Relation `λ_1 a_1 + λ_2 a_2 + μ_1 b_1 + μ_2 b_2 = 0` auf `supp(χ)` — hergeleitet (Prosa)

Aus Satz 10(1) existieren `(λ_1, λ_2, μ_1, μ_2) ∈ F⁴ \ {0}` mit `λ_1 a_1 + λ_2 a_2 + μ_1 b_1 + μ_2 b_2 = 0` punktweise auf `supp(χ)`. Eine Fallunterscheidung zeigt, was diese Relation liefert — und warum sie allein **keine** direkte Bedingung an `C_j^{(i)}` oder `r_λ` auf `Y` zurückgibt:

1. **Fall `μ_1 = μ_2 = 0` (`(λ_1, λ_2) ≠ (0, 0)`):** Nach `GL_2(F)`-Transformation von `(A_1, A_2)` gilt `a_1(ω) = 0` für alle `ω ∈ supp(χ)` (wobei `a_2` auf `supp(χ)` nicht identisch verschwinden kann, sonst `Δ = a_1 c_2 + a_2 c_1 = 0` auf `supp(χ)` im Widerspruch zu `χ(λ c_1 c_2 Δ) = 1`). Dann gilt auf `supp(χ)` wegen `b_1 = a_1 b_0 + c_1` sofort `b_1 = c_1`, `Δ = a_2 c_1` und `h_0 = a_2² h_{22}`. Auf `W_good` liefert Paarung der `(R6)`-Gleichung `M(A_1 w) + a_1^Ω M(w) = c_1^Ω ρ(w)` mit `χ` (unter `χ(M(A_1 w)) = 0` aus Korollar 5a) die Bedingung `χ · c_1 ∈ (im ρ)^⊥ = (J|_Ω)^⊥`, was wegen `c_1 = b_1` auf `supp(χ)` bereits in Satz 10(1) (`χ · b_1 ∈ (J|_Ω)^⊥`) enthalten ist. Für `j* = A_1 u_1 + A_2 u_2` reduziert sich `a_1 u_1 + a_2 u_2 = 0` auf `supp(χ)` auf `a_2 u_2 = 0`.
2. **Fall `(μ_1, μ_2) ≠ (0, 0)`:** Nach `GL_2(F)`-Transformation sei `(μ_1, μ_2) = (1, 0)`, also `b_1 = λ_1 a_1 + λ_2 a_2` auf `supp(χ)`. Aus der elementaren Identität `a_2 b_1 + a_1 b_2 = a_2 c_1 + a_1 c_2 = Δ` folgt punktweise auf `supp(χ)`:
   ```text
   a_1 b_2 = λ_1 a_1 a_2 + λ_2 a_2² + Δ.
   ```
   Zugleich gilt `c_1 = b_1 + a_1 b_0 = a_1 (b_0 + λ_1) + λ_2 a_2` auf `supp(χ)`.

**Befund zur Rückkopplung auf `Y`:** Beide Fälle sind echte algebraische Restriktionen an die `Ω`-Parameter `(a^Ω, b^Ω, c^Ω)` und an `(J|_Ω)^⊥`. Weil jedoch die beiden über `χ` vermittelten Funktionale `χ ∘ M` und `χ ∘ N` nach Korollar 5a **ausschließlich auf `W_{p*}`** getragen sind (und daher sowohl `ker M ⊇ J_0 · P_1` als auch `A_1 W + A_2 W` vollständig annullieren), transportiert die Relation auf `supp(χ)` allein **keine** direkte polynomiale Gleichung an `r_λ` oder an die Kubiken `C_j^{(i)}` auf `Y \ {p*}`. Die eigentliche Rückkopplung von Satz 10 auf `Y` erfolgt daher über `j*` und `T(j*)` (Satz 11).

---

## 2. Fall `N_2 = 4`: Ausschluss über jedem Körper der Charakteristik `2` — hergeleitet (Prosa)

**Satz 12 (Ausschluss von `N_2 = 4`) — hergeleitet (Prosa).**
*Über keinem Körper `F` der Charakteristik `2` existiert eine Konfiguration im Restzweig `(R1)–(R9)` mit `N_2 = 4`.*

*Herleitung.* Angenommen, `N_2 = 4`. Dann gilt `|P_2| = 4` und `|P_1| = 17 − 2 · 4 = 9`. Nach Satz 5 gilt `dim ker T = 1` (mit der ausgezeichneten 2-dim Faser `p* = (0, 0) ∈ P_2`), und nach Hilfssatz 0c sowie Satz 7 gilt `P_2 \ {p*} ⊆ Z(E*)` mit `|Z(E*)| ≤ 3`. Folglich gilt Gleichheit:
```text
P_2 \ {p*} = Z(E*) = {q_1, q_2, q_3}     (drei verschiedene affine Punkte),
S := P_1 \ Z(E*) = P_1,     |S| = 9.
```
Da `E*` drei Eigenpunkte besitzt und nach Satz 7 keine Eigengerade hat, ist `E*` notwendig vom Normalformtyp **`diag_3`** mit drei paarweise verschiedenen Eigenwerten und drei nicht kollinearen Eigenpunkten `q_1, q_2, q_3`.

**Projektiver Koordinatenwechsel (`diag_3`-Koordinaten):** Wir führen homogene Koordinaten `P' = (Z', X', Y')ᵀ = M P` (`M ∈ GL_3(F_bar)`) so ein, dass
```text
q_1 = [1 : 0 : 0],     q_2 = [0 : 1 : 0],     q_3 = [0 : 0 : 1],
E'* = diag(0, 1, μ)    (μ ∈ F_bar \ {0, 1}),
Q'*(P') = P' × E'* P' = ((μ + 1) X' Y',  μ Y' Z',  X' Z')ᵀ,
I_2* = span{X' Y', Y' Z', X' Z'}.
```
Die Ferngerade `Z = 0` hat in `P'`-Koordinaten die Gleichung `L_∞(P') := α Z' + β X' + γ Y' = 0`. Weil `q_1, q_2, q_3` affin sind (`Z ≠ 0`), gilt **`α, β, γ ∈ F_bar \ {0}`**. Auf der affinen Ebene `L_∞(P') = 1` definieren die drei baryzentrischen Linearformen des Dreiecks `{q_1, q_2, q_3}`
```text
ℓ_1 := α Z' / L_∞,     ℓ_2 := β X' / L_∞,     ℓ_3 := γ Y' / L_∞     ∈ P_1(F_bar)
```
eine Basis von `P_1(F_bar)` mit `ℓ_k(q_j) = δ_{kj}` und `ℓ_1 + ℓ_2 + ℓ_3 = 1`. In der kontragredient transformierten Basis `(h'_0, h'_1, h'_2)` von `H_Y ⊗ F_bar` lautet die Grundrelation `R' = Z'² h'_0 + X'² h'_1 + Y'² h'_2 = 0`, und jedes `w ∈ W_even` wird eindeutig modulo `R'` als `w = w_{D'} = (D' P'^{[2]}) · (h'_0, h'_1, h'_2)ᵀ` mit `D' = E'^{[2]} ∈ M_3(F_bar) / F_bar · I` dargestellt, wobei `C_w(P') = (E' P') · Q'*(P') ∈ I_3*`.

Für jedes `v ∈ U_0` liegen `w_k := ℓ_k(A) v` (`k = 1, 2, 3`) in `W_even`. Auf jeder 1-dim Faser `P ∈ P_1 = S` wirkt `ℓ_k(A)` als Skalar `ℓ_k(P)`, sodass `ℓ_j(P) w_k|_P = ℓ_k(P) w_j|_P` für alle `j, k ∈ {1, 2, 3}` gilt. Mit `w|_P = κ_P C_w(P')²` (`κ_P ≠ 0` auf `S = P_1`) und Multiplikation mit `L_∞(P') ≠ 0` erhalten wir für **alle `9` Punkte `P ∈ P_1`**:
```text
(E1)   β X' · C_{w_1}(P')² = α Z' · C_{w_2}(P')²,
(E2)   γ Y' · C_{w_1}(P')² = α Z' · C_{w_3}(P')²,
(E3)   γ Y' · C_{w_2}(P')² = β X' · C_{w_3}(P')².
```

Auf `q_1, q_2, q_3` verschwinden jeweils `h'_0, h'_1, h'_2` (wegen `R'`), also:
```text
w_{D'}|_{q_1} = d'_{10} h'_1 + d'_{20} h'_2,
w_{D'}|_{q_2} = d'_{01} h'_0 + d'_{21} h'_2,
w_{D'}|_{q_3} = d'_{02} h'_0 + d'_{12} h'_1.
```
Da `p* ∉ {q_1, q_2, q_3}` gilt, unterscheiden wir nach der Lage von `p*` zu den drei Dreiecksseiten `{Z' = 0}`, `{X' = 0}`, `{Y' = 0}` genau zwei erschöpfende Fälle.

---

### 2.1 Fall A: `p*` ist mit keinen zwei Punkten aus `{q_1, q_2, q_3}` kollinear — hergeleitet (Prosa)

Hier hat `p*` lauter nichtnullige `P'`-Koordinaten. Durch diagonale Skalierung von `(Z', X', Y')` (die mit `E'* = diag(0, 1, μ)` vertauscht und damit `q_1, q_2, q_3`, `E'*` und `Q'*` erhält, während `α, β, γ ∈ F_bar*` angepasst werden) erreichen wir **`p* = [1 : 1 : 1]`**.

**Schritt A-1 (`ev_{P_2}` als Isomorphie und die drei Eigenräume `E_k`).**
Auf `p* = [1 : 1 : 1]` gilt `h'_0 + h'_1 + h'_2 = 0`, also
`w_{D'}|_{p*} = (Σ_j (d'_{0j} + d'_{2j})) h'_0 + (Σ_j (d'_{1j} + d'_{2j})) h'_1`.
Verschwindet `w_{D'}` auf `q_1, q_2, q_3`, so verschwinden alle sechs Außerdiagonaleinträge `d'_{ij}` (`i ≠ j`); verschwindet es zudem auf `p*`, so folgt `d'_{00} = d'_{11} = d'_{22}`, also `D' ∈ F_bar · I` und `w_{D'} = 0`. Damit ist `ev_{P_2} : W_even → W_{P_2}` ein Isomorphismus (`8 ≅ 8`).

Für `k ∈ {1, 2, 3}` sei `E_k := ev_{P_2}^{-1}(W_{q_k}) ⊆ W_even` (`dim E_k = 2`). Direktes Einsetzen liefert:
- `w_{D'} ∈ E_1` (`d'_{00} = 0` mod `I`): `d'_{01} = d'_{02} = d'_{12} = d'_{21} = 0`, `d'_{11} = d'_{10}`, `d'_{22} = d'_{20}`, also `E' = [[0, 0, 0], [e_1, e_1, 0], [e_2, 0, e_2]]` und
  `C_{w} = Z' · (μ e_1 Y'(Z' + X') + e_2 X'(Z' + Y'))`.
- Analog für `E_2` und `E_3`.

Mit dem 2-dim Kegelschnittbüschel durch die vier Punkte `{q_1, q_2, q_3, p*}`,
```text
K_1 := X'(Y' + Z'),     K_2 := Y'(X' + Z'),     K_3 := K_1 + K_2 = Z'(X' + Y')     ∈ I_2*,
```
gilt damit exakt:
```text
C(E_1) = Z' · span{K_1, K_2},     C(E_2) = X' · span{K_1, K_2},     C(E_3) = Y' · span{K_1, K_2}.
```

**Schritt A-2 (Die Grad-5-Kurven `Φ_1, Φ_2, Φ_3` für `v^{(2)}`).**
Wähle `0 ≠ v^{(2)} ∈ U_0` mit `v^{(2)}|_{p*} = 0` (wie in Satz 11) und setze `v_k := ℓ_k(A) v^{(2)} ∈ W_even` (`k = 1, 2, 3`). Wegen `v_k|_{p*} = ℓ_k(p*) v^{(2)}|_{p*} = 0` und `v_k|_{q_j} = δ_{kj} v^{(2)}|_{q_j}` liegt **`v_k ∈ E_k`** für `k = 1, 2, 3`. Da `dim(U_0 · P_1) = 7` (Korollar 5b) und `{ℓ_1, ℓ_2, ℓ_3}` eine Basis von `P_1` ist, sind `v_1, v_2, v_3` linear unabhängig und wegen `w*|_{p*} ≠ 0` insbesondere ungleich null modulo `⟨w*⟩`. Folglich gelten
```text
C_{v_1} = Z' Q_1,     C_{v_2} = X' Q_2,     C_{v_3} = Y' Q_3     mit 0 ≠ Q_1, Q_2, Q_3 ∈ span{K_1, K_2}.
```
Einsetzen in `(E1)–(E3)` ergibt für alle `9` Punkte `P ∈ P_1`:
```text
Z' X' · Φ_1 = 0,     Z' Y' · Φ_2 = 0,     X' Y' · Φ_3 = 0,
```
mit den drei homogenen Grad-5-Polynomen
```text
Φ_1 := β Z' Q_1² + α X' Q_2²,     Φ_2 := γ Z' Q_1² + α Y' Q_3²,     Φ_3 := γ X' Q_2² + β Y' Q_3².
```
Keines der drei verschwindet identisch, denn in `char F = 2` sind `∂_{Z'} Φ_1 = β Q_1² ≠ 0`, `∂_{Z'} Φ_2 = γ Q_1² ≠ 0` und `∂_{X'} Φ_3 = γ Q_2² ≠ 0`.

**Schritt A-3 (Dreiecksseiten und gemeinsame Faktoren).**
- *Auf `Z' = 0` (`X' Y' ≠ 0`):* Wegen `K_1|_{Z'=0} = K_2|_{Z'=0} = X' Y'` und `K_3|_{Z'=0} = 0` gilt `Q_k|_{Z'=0} = c_k X' Y'`, also `Φ_3|_{Z'=0} = (X' Y')² (γ c_2² X' + β c_3² Y') = 0`. Ist `(c_2, c_3) ≠ (0, 0)`, so gibt es **`≤ 1` Punkt** von `P_1` auf `Z' = 0`. Gilt `c_2 = c_3 = 0` (also `Z' ∣ Q_2` und `Z' ∣ Q_3`), so liegen bereits `q_2, q_3 ∈ P_2` auf `{Z' = 0}`, sodass Hilfssatz 2(1) (`Σ_{P ∈ L} d_P ≤ 8`) höchstens `8 − 4 = 4` Punkte von `P_1` auf `Z' = 0` zulässt. Symmetrisches gilt für `X' = 0` und `Y' = 0`.
- *Gemeinsame Faktoren von `Φ_1` und `Φ_2`:* Sei `F` ein irreduzibler gemeinsamer Teiler von `Φ_1` und `Φ_2`. Nach Hilfssatz 9a hat `F` eine nichtverschwindende partielle Ableitung.
  - Ist `∂_{Y'} F ≠ 0`, so folgt wegen `∂_{Y'} Φ_1 = 0` und `∂_{Y'} Φ_2 = α Q_3²` zunächst `F ∣ Q_3` und `F ∤ Z', X'`; aus `F ∣ Φ_2 = γ Z' Q_1² + α Y' Q_3²` folgt `F ∣ Q_1`, und aus `F ∣ Φ_1` folgt `F ∣ Q_2`.
  - Ist `∂_{X'} F ≠ 0`, so folgt symmetrisch `F ∣ Q_1, Q_2, Q_3`.
  - Ist `∂_{X'} F = ∂_{Y'} F = 0`, so ist `F = Z'` (bis auf Skalar), und aus `Z' ∣ Φ_1, Φ_2` folgen `Z' ∣ Q_2` und `Z' ∣ Q_3`.

Weil das Kegelschnittbüschel `span{K_1, K_2}` einen endlichen Basislokus `{q_1, q_2, q_3, p*}` aus vier Punkten hat, sind zwei Elemente aus `span{K_1, K_2} \ {0}` genau dann nicht teilerfremd, wenn sie proportional sind. Bis auf Permutation von `{q_1, q_2, q_3}` verbleiben exakt drei Unterfälle:

1. **Unterfall A1 (`Q_1, Q_2, Q_3` sind paarweise proportional: `Q_k = c_k Q_0`, `c_k ≠ 0`, `Q_0 ∈ span{K_1, K_2} ⊆ I_2*`):**
   Dann sind `Z' Q_0, X' Q_0, Y' Q_0` die Kubiken zu `c_1^{-1} v_1, c_2^{-1} v_2, c_3^{-1} v_3 ∈ H_7`. Nach §0.2 entsprechen diese modulo `⟨w*⟩` den Elementen `Z'(A)² h_{Q_0}, X'(A)² h_{Q_0}, Y'(A)² h_{Q_0}`. Da `w* ∈ H_7` und `{Z'(A)², X'(A)², Y'(A)²}` den Raum `span{I, A_1², A_2²}` aufspannt, liegen `h_{Q_0}, A_1² h_{Q_0}, A_2² h_{Q_0}` sämtlich in `H_7 = ker λ`. Damit gilt `λ_0(h_{Q_0}) = λ_1(h_{Q_0}) = λ_2(h_{Q_0}) = 0` für `0 ≠ h_{Q_0} ∈ H_Y`, also `r_λ ≤ 2` — Widerspruch zu Satz 8 (`r_λ = 3`).

2. **Unterfall A2 (keine Koordinate aus `{Z', X', Y'}` teilt zwei der Quadriken `Q_1, Q_2, Q_3`, und nicht alle drei sind proportional):**
   Dann gilt `gcd(Φ_1, Φ_2) = 1`, und jede der drei Seiten `Z' = 0, X' = 0, Y' = 0` enthält **`≤ 1` Punkt** von `P_1`. Für die Schnittmultiplizitäten von `Φ_1` und `Φ_2` (beide Grad `5`) in den vier Basispunkten gilt:
   - in `p* = [1:1:1]`: `Q_1, Q_2, Q_3` verschwinden in `p*`, also `mult_{p*}(Q_k²) ≥ 2`, mithin `mult_{p*}(Φ_1) ≥ 2`, `mult_{p*}(Φ_2) ≥ 2` und `I(p*; Φ_1, Φ_2) ≥ 2 · 2 = 4`;
   - in `q_2 = [0:1:0]`: `mult_{q_2}(Z' Q_1²) ≥ 3`, `mult_{q_2}(X' Q_2²) ≥ 2`, `mult_{q_2}(Y' Q_3²) ≥ 3`, also `mult_{q_2}(Φ_1) ≥ 2`, `mult_{q_2}(Φ_2) ≥ 3` und `I(q_2; Φ_1, Φ_2) ≥ 2 · 3 = 6`;
   - in `q_3 = [0:0:1]`: symmetrisch `mult_{q_3}(Φ_1) ≥ 3`, `mult_{q_3}(Φ_2) ≥ 2`, also `I(q_3; Φ_1, Φ_2) ≥ 3 · 2 = 6`;
   - in `q_1 = [1:0:0]`: `mult_{q_1}(Φ_1) ≥ 2` und `γ Φ_1 + β Φ_2 = α Φ_3` hat `mult_{q_1}(Φ_3) ≥ 3`, also wegen `β ≠ 0`: `I(q_1; Φ_1, Φ_2) = I(q_1; Φ_1, Φ_3) ≥ 2 · 3 = 6`.
   Nach dem Satz von Bézout liegen im Inneren `{Z' X' Y' ≠ 0}` höchstens `5 · 5 − (4 + 6 + 6 + 6) = 3` gemeinsame Nullstellen. Zusammen mit den drei Seiten folgt
   ```text
   |P_1| ≤ 3 + 1 + 1 + 1 = 6 < 9,     Widerspruch.
   ```

3. **Unterfall A3 (o. B. d. A. `Z' ∣ Q_2, Q_3` und `Z' ∤ Q_1`):**
   Dann ist `Q_2 = c_2 Z'(X' + Y')`, `Q_3 = c_3 Z'(X' + Y')` (`c_2, c_3 ≠ 0`) und `Q_1 = a_1 K_1 + b_1 K_2` mit `a_1 + b_1 ≠ 0`.
   - Auf `Z' = 0`: `≤ 4` Punkte von `P_1` (Hilfssatz 2(1)).
   - Auf `X' = 0` (`Z' Y' ≠ 0`): `Q_3|_{X'=0} = c_3 Z' Y' ≠ 0`, also `≤ 1` Punkt von `P_1`.
   - Auf `Y' = 0` (`Z' X' ≠ 0`): `Q_2|_{Y'=0} = c_2 Z' X' ≠ 0`, also `≤ 1` Punkt von `P_1`.
   - Im Inneren `{Z' X' Y' ≠ 0}` lautet die dritte Gleichung:
     `Φ_3 = Z'² (X' + Y')² (γ c_2² X' + β c_3² Y') = 0`.
     - Auf `X' + Y' = 0` (`Y' = X'`, `Z' X' ≠ 0`): `Q_2 = Q_3 = 0`, also reduziert sich `Φ_1 / Z' = 0` auf `β (a_1 + b_1)² X'² (X' + Z')² = 0` mit einziger Lösung `[1 : 1 : 1] = p* ∉ P_1` (`0` Punkte von `P_1`).
     - Auf `γ c_2² X' + β c_3² Y' = 0` (`Y' = t X'` mit `t := γ c_2² / (β c_3²) ≠ 0`; bei `t = 1` bereits `0` Punkte): für `t ≠ 0, 1` ist `Q_1(Z', X', t X') = X' ((a_1 + b_1 t) Z' + t (a_1 + b_1) X')`, sodass `Φ_1 / (Z' X'²) = 0` lautet:
       `β (a_1 + b_1 t)² Z'² + α c_2² (1 + t)² X' Z' + β t² (a_1 + b_1)² X'² = 0`.
       Wegen `α c_2² (1 + t)² ≠ 0` ist diese homogene Quadrik in `(Z', X')` ungleich null und liefert **`≤ 2` Punkte** von `P_1`.
   Insgesamt folgt
   ```text
   |P_1| ≤ 4 + 1 + 1 + 0 + 2 = 8 < 9,     Widerspruch.
   ```

Damit ist Fall A ausgeschlossen.

---

### 2.2 Fall B: `p*` ist mit zwei Punkten aus `{q_1, q_2, q_3}` kollinear — hergeleitet (Prosa)

O. B. d. A. liegen `p*, q_1, q_2` auf `{Y' = 0}`. Durch diagonale Skalierung von `Z', X'` sei **`p* = [1 : 1 : 0]`** (bei unverändertem `q_1 = [1:0:0], q_2 = [0:1:0], q_3 = [0:0:1]` und `Q'*`). Da `p*` affin ist, gilt `L_∞(p*) = α + β ≠ 0`, also `t := α / β ∈ F_bar \ {0, 1}`. Damit gelten
```text
ℓ_1(p*) = t / (t + 1),     ℓ_2(p*) = 1 / (t + 1),     ℓ_3(p*) = 0.
```

**Schritt B-1 (Auswertung auf `P_2` und `h'_2`-Bedingung).**
Auf `p* = [1 : 1 : 0]` gilt `h'_0 + h'_1 = 0`, also
`w_{D'}|_{p*} = (d'_{00} + d'_{01} + d'_{10} + d'_{11}) h'_1 + (d'_{20} + d'_{21}) h'_2`.
Damit hat `ev_{P_2}|_{W_even}` genau den eindimensionalen Kern `F_bar · (Y'² h'_2)` (zugehörige Kubik `X' Y' Z'`), und jedes `w ∈ W_even` erfüllt die lineare Bedingung
```text
w|_{p*, h'_2} = w|_{q_1, h'_2} + w|_{q_2, h'_2}.
```
Wendet man diese auf ein beliebiges `v ∈ U_0` und auf `ℓ_1(A) v ∈ W_even` an, so folgt
`(t / (t + 1)) v|_{p*, h'_2} = (ℓ_1(A) v)|_{p*, h'_2} = v|_{q_1, h'_2} + 0`,
also nach Multiplikation mit `t + 1` in `char F = 2`:
```text
v|_{q_1, h'_2} = t · v|_{q_2, h'_2}     und     v|_{p*, h'_2} = (t + 1) · v|_{q_2, h'_2}.
```

**Schritt B-2 (Die drei Dreiecksseiten `{Y' = 0}`, `{Z' = 0}`, `{X' = 0}`).**
1. **Auf `{Y' = 0}` (`P_1 ∩ {Y' = 0} = ∅`):** Nach Satz 8(2) gilt `U_0|_{p*} = W_{p*}`, also existiert `v^{(1)} ∈ U_0` mit `v^{(1)}|_{p*, h'_2} ≠ 0`; skaliere so, dass `v^{(1)}|_{q_2, h'_2} = 1`, `v^{(1)}|_{q_1, h'_2} = t` und `v^{(1)}|_{p*, h'_2} = t + 1`. Für `w_1 := ℓ_1(A) v^{(1)}` und `w_2 := ℓ_2(A) v^{(1)}` gelten
   - `d'_{20}(w_1) = t`, `d'_{21}(w_1) = 0`, also `C_{w_1}(Z', X', 0) = (E_{w_1} P')_2|_{Y'=0} · Q'*_2(Z', X', 0) = √t · Z' · X' Z' = √t · X' Z'²`;
   - `d'_{20}(w_2) = 0`, `d'_{21}(w_2) = 1`, also `C_{w_2}(Z', X', 0) = X' · X' Z' = X'² Z'`.
   Einsetzen in `(E1)` ergibt auf `{Y' = 0}` wegen `α = β t` in `char F = 2`:
   ```text
   β X' (t X'² Z'⁴) + (β t) Z' (X'⁴ Z'²) = β t X'³ Z'³ (Z' + X') = 0.
   ```
   Da `Z' X' ≠ 0` außerhalb `{q_1, q_2}` ist, liegt die einzige Lösung bei `Z' = X'`, also in `[1 : 1 : 0] = p* ∈ P_2`. Mithin gilt **`|P_1 ∩ {Y' = 0}| = 0`**.

2. **Auf `{Z' = 0}` und `{X' = 0}`:** Für beliebiges `v ∈ U_0` gilt auf `{Z' = 0}` wegen `Q'*(0, X', Y') = ((μ + 1) X' Y', 0, 0)ᵀ`:
   - `C_{ℓ_1(A) v}|_{Z'=0} = 0` (da `(ℓ_1(A) v)|_{q_2} = (ℓ_1(A) v)|_{q_3} = 0`),
   - `C_{ℓ_2(A) v}|_{Z'=0} = (μ + 1) √(v|_{q_2, h'_0}) X'² Y'`,
   - `C_{ℓ_3(A) v}|_{Z'=0} = (μ + 1) √(v|_{q_3, h'_0}) X' Y'²`.
   Gilt `P_1 ∩ {Z' = 0} ≠ ∅`, so können `v|_{q_2, h'_0}` und `v|_{q_3, h'_0}` nicht für alle `v ∈ U_0` verschwinden (sonst verschwände jede Kubik aus `H_7` und damit ganz `H_7` auf den Fasern in `P_1 ∩ {Z' = 0}`, im Widerspruch zu Satz 8(3)). Für ein `v ∈ U_0` mit `(v|_{q_2, h'_0}, v|_{q_3, h'_0}) ≠ (0, 0)` liefert `(E3)` auf `{Z' = 0}` (`X' Y' ≠ 0`) die nichtnullige lineare Gleichung
   `γ · v|_{q_2, h'_0} · X' + β · v|_{q_3, h'_0} · Y' = 0`,
   also **`|P_1 ∩ {Z' = 0}| ≤ 1`**. Symmetrisch folgt **`|P_1 ∩ {X' = 0}| ≤ 1`**.

**Schritt B-3 (Inneres `{Z' X' Y' ≠ 0}` mittels `v^{(2)}`).**
Für `0 ≠ v^{(2)} ∈ U_0` mit `v^{(2)}|_{p*} = 0` erzwingt Schritt B-1 wegen `t ≠ 1` sofort `v^{(2)}|_{q_1, h'_2} = v^{(2)}|_{q_2, h'_2} = 0`. Für `v_k := ℓ_k(A) v^{(2)} ∈ H_7` (`k = 1, 2, 3`) ergibt Einsetzen der Randbedingungen auf `P_2` (mod `I`):
- `v_1`: `d'_{01} = d'_{02} = d'_{12} = d'_{20} = d'_{21} = 0`, `d'_{00} = 0`, `d'_{11} = d'_{10}`, `d'_{22}` frei ⇒
  `C_{v_1} = Y' Z' · L_1(Z', X')` mit einer Linearform `L_1(Z', X') ≠ 0`;
- `v_2`: `d'_{10} = d'_{20} = d'_{02} = d'_{12} = d'_{21} = 0`, `d'_{11} = 0`, `d'_{00} = d'_{01}`, `d'_{22}` frei ⇒
  `C_{v_2} = Y' X' · L_2(Z', X')` mit einer Linearform `L_2(Z', X') ≠ 0`;
- `v_3`: `d'_{10} = d'_{20} = d'_{01} = d'_{21} = 0`, `d'_{00} = d'_{11} = 0`, `d'_{02}, d'_{12}, d'_{22}` frei ⇒
  `C_{v_3} = Y' · Q_3(Z', X', Y')` mit `0 ≠ Q_3 = (μ + 1) a_3 X' Y' + μ b_3 Y' Z' + c_3 X' Z' ∈ I_2*`.

(`L_1, L_2, Q_3` sind sämtlich ungleich null, da `v_1, v_2, v_3 ∈ H_7` linear unabhängig sind und `w*|_{p*} ≠ 0`.) Einsetzen in `(E1)` und `(E2)` auf `{Z' X' Y' ≠ 0}` ergibt nach Kürzen durch `Z' X' Y'²` bzw. `Z' Y'²`:
```text
(B1)   Φ_B(Z', X') := β Z' L_1(Z', X')² + α X' L_2(Z', X')² = 0,
(B2)   γ Y' Z' L_1(Z', X')² = α Q_3(Z', X', Y')².
```
Wegen `∂_{Z'} Φ_B = β L_1² ≠ 0` und `∂_{X'} Φ_B = α L_2² ≠ 0` ist `Φ_B` ein nichtnulliges homogenes Polynom vom Grad `3` in `(Z', X')`.

1. **Unterfall B1 (`L_1` und `L_2` linear unabhängig):**
   `(B1)` hat höchstens `3` Lösungen `X' = s Z'` (`s ∈ F_bar*`). Für jede solche Lösung gilt `L_1(1, s) ≠ 0` (sonst auch `L_2(1, s) = 0`, Widerspruch). Wegen `Q_3(Z', s Z', Y') = Z' · (c_3 s Z' + ((μ + 1) a_3 s + μ b_3) Y')` lautet `(B2)` nach Division durch `Z'² ≠ 0`:
   ```text
   γ L_1(1, s)² · Y' Z' + α (c_3 s)² · Z'² + α ((μ + 1) a_3 s + μ b_3)² · Y'² = 0.
   ```
   Wegen `γ L_1(1, s)² ≠ 0` ist diese homogene Quadrik in `(Z', Y')` ungleich null und besitzt **`≤ 2` Lösungen** je Wert von `s`. Auf `{Z' X' Y' ≠ 0}` liegen somit höchstens `3 · 2 = 6` Punkte, und zusammen mit Schritt B-2 folgt
   ```text
   |P_1| ≤ 6 + 0 + 1 + 1 = 8 < 9,     Widerspruch.
   ```

2. **Unterfall B2 (`L_1` und `L_2` proportional: `L_1 = c_1' L_0`, `L_2 = c_2' L_0` mit `c_1', c_2' ≠ 0`):**
   Hier zerfällt `Φ_B = L_0(Z', X')² (β c_1'² Z' + α c_2'² X')`.
   - Die Gerade `β c_1'² Z' + α c_2'² X' = 0` trägt (falls von `L_0 = 0` verschieden, dort `L_1 ≠ 0`) genau wie in B1 höchstens **`2` Punkte** von `P_1 ∩ {Z' X' Y' ≠ 0}`.
   - Auf `L_0(Z', X') = 0`: Ist `L_0` proportional zu `Z'` oder `X'`, so liegen dort `0` innere Punkte (`|P_1| ≤ 2 + 0 + 0 + 1 + 1 = 4 < 9`). Ist `L_0 = X' + t_0 Z'` (`t_0 ≠ 0`), so erzwingt `(B2)` dort `Q_3(Z', t_0 Z', Y') = Z' (c_3 t_0 Z' + ((μ + 1) a_3 t_0 + μ b_3) Y') = 0`.
     - Verschwindet diese Linearform in `(Z', Y')` nicht identisch, so liefert sie **`≤ 1` Punkt**, insgesamt `|P_1| ≤ 2 + 1 + 0 + 1 + 1 = 5 < 9`, Widerspruch.
     - Verschwindet sie identisch, so folgen `c_3 = 0` und `μ b_3 = (μ + 1) a_3 t_0`, also `Q_3 = c_3' Y' L_0` (`c_3' ≠ 0`). Mit `Q_0 := Y' L_0 = Y'(X' + t_0 Z') ∈ I_2*` lauten die drei Kubiken `C_{v_1} = c_1' Z' Q_0`, `C_{v_2} = c_2' X' Q_0`, `C_{v_3} = c_3' Y' Q_0`. Genau wie in Unterfall A1 folgen `h_{Q_0}, A_1² h_{Q_0}, A_2² h_{Q_0} ∈ H_7 = ker λ` und damit `r_λ ≤ 2` — Widerspruch zu Satz 8.

Damit ist auch Fall B ausgeschlossen, was Satz 12 herleitet.

---

## 3. Fall `N_2 = 3` — offen

Bei `N_2 = 3` gilt `|P_2| = 3`, `|P_1| = 11` und `P_2 = {p*, q_1, q_2}` mit `q_1, q_2 ∈ Z(E*)`. Aus Satz 6 (`antigravity-char2-r0-sieben.md`) ist bereits `B_0 ≤ 2` übernommen.

### 3.1 Ausschluss von `jordan_3` und Reduktion des kollinearen Unterfalls — hergeleitet (Prosa)

1. **Normalformtyp von `E*`:** Da `|Z(E*)| ≥ |P_2 \ {p*}| = 2` gilt, ist **`jordan_3`** (`|Z(E*)| = 1`) **ausgeschlossen**. Es verbleiben nur `diag_3` (`|S| ∈ {10, 11}`, je nachdem ob der dritte Eigenpunkt `q_3` in `P_1` liegt) und `jordan_2+1` (`Z(E*) = {q_1, q_2}`, also `S = P_1` und `|S| = 11`).

2. **Satz 13 (Reduktion des kollinearen Unterfalls `p*, q_1, q_2 ∈ L_0`) — hergeleitet (Prosa).**
   *Liegen `p*, q_1, q_2` auf einer affinen Geraden `L_0`, nach affiner Transformation o. B. d. A. `L_0 : Y = 0` mit `p* = (0, 0)`, `q_1 = (1, 0)`, `q_2 = (t, 0)` (`t ∈ F_bar \ {0, 1}`), so gelten über jedem Körper `F` der Charakteristik `2`:*
   1. *`rk(ev_{P_2}|_{W_even}) = 5` und **`ker(ev_{P_2}|_{W_even}) = A_2² H_Y`** (`dim = 3`).*
   2. ***`P_1 ∩ L_0 = ∅`**, d. h. für jeden Punkt `P = (x, y) ∈ P_1` gilt `y ≠ 0`.*
   3. *Für eine Basis `{w*, v^{(1)}, v^{(2)}}` von `U_0` mit `v^{(2)}|_{p*} = 0` existieren linear unabhängige `h_1, h_2 ∈ H_Y` mit **`A_2 v^{(1)} = A_2² h_1`** und **`A_2 v^{(2)} = A_2² h_2`**; insbesondere gilt `ker λ_2 = span{h_1, h_2}` und `C_2^{(1)} = Y R_1`, `C_2^{(2)} = Y R_2` mit linear unabhängigen `R_1, R_2 ∈ I_2*`.*
   4. ***`Y` teilt alle drei Kubiken von `v^{(2)}`:** `C_0^{(2)} = Y M_0`, `C_1^{(2)} = Y M_1`, `C_2^{(2)} = Y R_2` mit Quadriken `M_0, M_1 ∈ K_2(Y) := {M ∈ F_bar[Z, X, Y]_2 : Y M ∈ I_3*}` (`dim K_2(Y) = 5`), `M_1(q_1) = M_0(q_1)`, `M_1(q_2) = √t · M_0(q_2)`, und auf ganz `S` (`|S| ≥ 10`) verschwinden die beiden Grad-5-Polynome*
      ```text
      Ψ_1(Z, X, Y) := X M_0² + Z M_1² = 0,     Ψ_2(Z, X, Y) := Y M_0² + Z R_2² = 0.
      ```

   *Herleitung.*
   1. Jedes `w ∈ W_even` hat die Gestalt `w = f_0(X², Y²) h_0 + f_1(X², Y²) h_{11} + f_2(X², Y²) h_{22}` mit affin-linearen `f_k`. Auf `L_0 : Y = 0` liefert `R = h_0 + X² h_{11} + Y² h_{22} = 0` die Relation `h_0 = X² h_{11}`, sodass die `h_{11}`-Koordinate `x² f_0(x², 0) + f_1(x², 0)` alle Polynome vom Grad `≤ 2` in `x²` durchläuft (`dim = 3`), während die `h_{22}`-Koordinate `f_2(x², 0)` affin-linear in `x²` ist (`dim = 2`). Daher hat `ev_{P_2}(W_even)` Dimension `3 + 2 = 5`, und der 3-dim Kern enthält das 3-dim Bild `A_2² H_Y = span{Y² h_0, Y² h_{11}, Y² h_{22}}` (linear unabhängig mod `R`, da `R` einen nichtnulligen `h_0`-Konstantterm besitzt), woraus `ker(ev_{P_2}|_{W_even}) = A_2² H_Y` folgt.
   2. Für `w* ∈ W_{p*} ∩ W_even` verschwindet die affin-lineare Funktion `x² ↦ w*_{22}(x, 0)` bei `x = 1` und `x = t` (`1 ≠ t²`), also `w*_{22}(x, 0) ≡ 0`, und `w*|_{L_0} = c (x² + 1)(x² + t²) h_{11}` (`c ≠ 0` wegen `w*|_{p*} ≠ 0`). Auf einer 1-dim Faser `P = (x, 0) ∈ P_1 ∩ L_0` (`x ∉ {0, 1, t}`) erzwingt `w*|_P = 0` daher `h_{11}|_P = 0` (und `h_0|_P = 0`), also `h_{22}|_P ≠ 0`. Für jedes `v ∈ U_0` ist sowohl `x² ↦ v_{22}(x, 0) = α + β x²` als auch `x² ↦ (A_1 v)_{22}(x, 0) = α' + β' x²` affin-linear in `x²`, mit `x · v_{22}(x, 0) = (A_1 v)_{22}(x, 0)` für `x ∈ {0, 1, t}`. Einsetzen liefert `α' = 0`, `α + β = β'`, `α + β t² = t β'`, also `β = β' / (1 + t)` und `α = t β' / (1 + t)`. Für `v^{(1)} ∈ U_0` mit `v^{(1)}_{22}(p*) ≠ 0` (Satz 8(2), normiere `β' = 1 + t`) folgt `v^{(1)}_{22}(x, 0) = t + x²` und `(A_1 v^{(1)})_{22}(x, 0) = (1 + t) x²`. Auf jedem `P = (x, 0) ∈ P_1 ∩ L_0` ergäbe `(A_1 v^{(1)})|_P = x · v^{(1)}|_P` wegen `h_{22}|_P ≠ 0` die Gleichung `x (t + x²) = (1 + t) x² ⇔ x (x + 1)(x + t) = 0`, ohne Lösung außerhalb `{0, 1, t}`. Also `P_1 ∩ L_0 = ∅`.
   3. Da `A_2 v^{(i)} ∈ W_even` auf ganz `P_2 ⊂ {Y = 0}` verschwindet, liegen `A_2 v^{(1)}, A_2 v^{(2)}` in `ker(ev_{P_2}|_{W_even}) = A_2² H_Y`, also `A_2 v^{(i)} = A_2² h_i` mit `h_1, h_2 ∈ H_Y`. Aus der linearen Unabhängigkeit von `A_2 v^{(1)}, A_2 v^{(2)}` in `H_7 = U_0 · P_1` folgen lineare Unabhängigkeit von `h_1, h_2`, `ker λ_2 = span{h_1, h_2}` (da `r_λ = 3`) und nach §0.2 `C_2^{(i)} = Y R_i` mit `h_{R_i} = h_i`.
   4. Da `q_1, q_2 ∈ Z(E*)` Eigenvektoren von `E*` mit verschiedenen Eigenwerten sind, ist `{Y = 0}` unter `E*` invariant, also `Q*(Z, X, 0) = (0, 0, Q*_2(Z, X, 0))ᵀ` und `C_w(Z, X, 0) = (E_w P)_2|_{Y=0} · Q*_2(Z, X, 0)`. Weil `v^{(2)}|_{p*} = 0` nach obiger Rechnung `β' = 0` erzwingt, gilt `v^{(2)}_{22}(x, 0) ≡ (A_1 v^{(2)})_{22}(x, 0) ≡ 0`, also `(E P)_2|_{Y=0} = 0` für `v^{(2)}` und `A_1 v^{(2)}`. Damit teilt `Y` die Kubiken `C_0^{(2)}` und `C_1^{(2)}` (`C_0^{(2)} = Y M_0`, `C_1^{(2)} = Y M_1`). Für `w ∈ {v^{(2)}, A_1 v^{(2)}}` gilt `M_w(q_1)^2 ∝ w|_{q_1, h_{11}}` und `M_w(q_2)^2 ∝ w|_{q_2, h_{11}}`, sodass `(A_1 v^{(2)})|_{q_1} = v^{(2)}|_{q_1}` und `(A_1 v^{(2)})|_{q_2} = t · v^{(2)}|_{q_2}` die Randbedingungen `M_1(q_1) = M_0(q_1)` und `M_1(q_2) = √t · M_0(q_2)` geben. Division von `X (C_0^{(2)})² = Z (C_1^{(2)})²` und `Y (C_0^{(2)})² = Z (C_2^{(2)})²` durch `Y²` (mit `y ≠ 0` auf ganz `S`) liefert `Ψ_1 = Ψ_2 = 0` auf `S`.

### 3.2 Genaue fehlende Aussage für `N_2 = 3` — offen

Anders als bei `N_2 = 4` reicht die Betrachtung von `v^{(2)}` allein bei `N_2 = 3` nicht aus:
- Im **nicht-kollinearen Unterfall** (`p*, q_1, q_2` bilden ein Dreieck) hat `ker(ev_{P_2}|_{W_even})` Dimension `8 − 6 = 2`, sodass die Räume `ev_{P_2}^{-1}(W_{q_k})` statt Dimension `2` die Dimension `4` haben und keine Reduktion auf ein 2-dim Kegelschnittbüschel wie in Fall A von Satz 12 auftritt.
- Im **kollinearen Unterfall** reduziert Satz 13 zwar die Gleichungen für `v^{(2)}` auf das Grad-5-Paar `Ψ_1 = Ψ_2 = 0`, doch lässt `deg Ψ_1 · deg Ψ_2 = 25` (auch nach Abzug der Schnittmultiplizitäten in `q_1, q_2` und ggf. `q_3`) noch `≥ 10` gemeinsame Nullstellen zu (was der Orientierungslauf in §6 mit `12` Lösungen über `GF(16)` bestätigt).

**Genaue fehlende Aussage (`N_2 = 3`, offen):**
> Eine globale Schnittzahl- oder Inzidenzaussage über allgemeinen Körpern `F` (`char F = 2`), die für `N_2 = 3` (`E* ∈ {diag_3, jordan_2+1}`, `|S| ∈ {10, 11}`) die gleichzeitige Lösbarkeit **beider** `U_0`-Generatoren `v^{(1)}, v^{(2)}` (`dim(U_0 · P_1) = 7`, `r_λ = 3`) zusammen mit den beiden Grad-5-Kopplungsgleichungen `Ψ_{Ω,1} = Ψ_{Ω,2} = 0` aus Satz 11 auf `S` (und `rk(ev_{2,Y}) = 17`) ausschließt — oder alternativ ein reiner `Ω`-Ausschluss aus Satz 10 und Satz 11(1).

---

## 4. Fall `N_2 = 2` — offen

Bei `N_2 = 2` gilt `|P_2| = 2`, `|P_1| = 13`, `P_2 = {p*, q_1}` (`q_1 ∈ Z(E*)`), `|S| ∈ {11, 12, 13}`, und alle drei Normalformen `diag_3`, `jordan_2+1`, `jordan_3` sind zulässig. Aus Satz 6 (`antigravity-char2-r0-sieben.md`) ist `B_0 ≤ 2` übernommen; auf der Verbindungsgeraden `L_0` durch `p*` und `q_1` lässt Hilfssatz 2(1) höchstens `8 − 4 = 4` Punkte von `P_1` zu.

**Struktureller Engpass:**
1. Die `P_2`-Auswertung `ev_{P_2} : W_even → W_{P_2}` hat nur noch Rang `4` (`dim ker(ev_{P_2}|_{W_even}) = 4`), sodass die Randbedingungen auf `P_2` die sechs Kubiken `C_j^{(i)} ∈ I_3*` nicht mehr auf ein niedrigdimensionales Büschel einschränken.
2. Umgekehrt liefert das lineare System `x (C_0^{(i)})² = (C_1^{(i)})²`, `y (C_0^{(i)})² = (C_2^{(i)})²` in den `3 · 7 = 21` quadrierten Koeffizienten von `(C_0^{(i)}, C_1^{(i)}, C_2^{(i)}) ∈ (I_3*)³` auf `S` bereits `2 |S| ≥ 22 > 21` Gleichungen (wobei `v^{(1)}, v^{(2)}` einen **2-dim** Lösungsraum verlangen). Überbestimmtheit schließt jedoch nicht aus, dass `S` auf dem Schnitt spezieller Kurven (wie `Φ_1 = Φ_2 = 0` vom Grad `7`, `Ψ_{Ω,1} = Ψ_{Ω,2} = 0` vom Grad `5`) liegt, auf denen die Gleichungen rangdefekt sind.

**Genaue fehlende Aussage (`N_2 = 2`, offen):**
> Eine Aussage über allgemeinen Körpern `F` (`char F = 2`), die für `|S| ≥ 11` Punkte mit `rk(ev_{2,Y}) = 17` und `r_λ = 3` zeigt, dass die Gleichungen für `v^{(1)}, v^{(2)}` zusammen mit `Ψ_{Ω,1} = Ψ_{Ω,2} = 0` aus Satz 11 keinen 2-dim Lösungsraum in `(I_3*)³` (bzw. keinen 7-dim Raum `U_0 · P_1 ⊆ W_even`) erlauben — oder ein `N_2`-unabhängiger Ausschluss der gekoppelten `Ω`-Bedingungen (`dim(J|_Ω) = 7`, Korollar 5a, Satz 10, `T(j*) ∈ A_1 H_Y + A_2 H_Y`).

---

## 5. Fall `N_2 = 1` — offen

Bei `N_2 = 1` gilt `P_2 = {p*}`, `|P_1| = 15`, `|S| ∈ {12, 13, 14, 15}`, und alle drei Normalformen `diag_3`, `jordan_2+1`, `jordan_3` sind zulässig. Zudem ist `N_2 = 1` nach Satz 6 (`antigravity-char2-r0-sieben.md`) der einzige verbleibende Wert, bei dem der kombinatorische Zweig `B_0 = 3` (alle drei Typ-II-Geraden durch `p*` liegen in `Ω_0`) noch nicht durch Doppelzählung ausgeschlossen ist.

**Struktureller Engpass:**
1. Die `P_2`-Auswertung `ev_{p*} : W_even → W_{p*}` hat nur Rang `2` (`dim ker(ev_{p*}|_{W_even}) = 6`), sodass eine reine `P_2`-Starrheit wie bei `N_2 = 4` hier am schwächsten ist.
2. Dagegen ist die Überbestimmtheit auf `S` hier am stärksten (`2 |S| ≥ 24 > 21` lineare Gleichungen für einen 2-dim Lösungsraum in `(I_3*)³`, zusätzlich zu `Ψ_{Ω,1} = Ψ_{Ω,2} = 0` vom Grad `5` auf denselben `≥ 12` Punkten). Ohne Kontrolle möglicher gemeinsamer Komponenten oder Rangabfälle auf Kurven vom Grad `≤ 7` (gekoppelt mit `rk(ev_{2,Y}) = 17` und der maximalen Punktzahl `≤ 8` je Gerade aus Hilfssatz 2(1)) ergibt die reine Überbestimmtheit allein jedoch noch keinen Ausschluss.

**Genaue fehlende Aussage (`N_2 = 1`, offen):**
> Dieselbe globale Kopplungsaussage wie bei `N_2 = 2` (nun für `|S| ≥ 12` und `N_1 = 15`) sowie — falls über die Inzidenzseite weitergearbeitet wird — ein Ausschluss des Zweigs `B_0 = 3` bei `N_2 = 1`.

---

## 6. Rechnerprüfung (Verifikation expliziter Identitäten und Orientierung) — hergeleitet (Prosa)

*(Die nachstehenden Rechnerläufe über `GF(16)` und `GF(64)` prüfen ausschließlich die expliziten algebraischen Einzelschritte aus §§0–3 und dienen der Orientierung; sie werden an keiner Stelle als Argument für allgemeine Körper der Charakteristik `2` herangezogen.)*

Skript: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-3-pruefung.py` (nur Python-Standardbibliothek: `random`, `time`).

- **Befehl:** `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-3-pruefung.py`
- **Exitcode:** `0`
- **Laufzeit:** `8.865 s`
- **sha256:** `ad89ef6740d1bfd5f378c2b8b0338a819fbe6f2bdce4362f341930db8bbd3efe`

Vollständige Ausgabe:

```text
=== Part 0: K_2(A, B) for jordan_2+1 and L*R |-> L(A)^2 h_R ===
  0a) jordan_2+1 at q_1 = [1:0:0] (<X, Y>): dim K_2 = 4, basis = {XY, YZ, X^2, XZ}
  0b) jordan_2+1 at q_2 = [0:0:1] (<X, Z>): dim K_2 = 4, basis = {XY, YZ, X^2, Y^2}
  0c) jordan_2+1 at all 271 points q not in V(I*) over GF(16): dim K_2 = 3, K_2 = I_2*
  0d) L*R |-> L(A)^2 h_R verified (30 random trials each for diag_3, jordan_2+1, jordan_3)

=== Part 1: Satz 10 / Satz 11 coupling identities (T(j*), quintics, supp(chi)) ===
  1a) N(j*) = b_0 L(j*) and both supp(chi) relation identities verified (50/50 trials)
  1b) Both degree-5 coupling identities Psi_{Omega,1}=0 and Psi_{Omega,2}=0 verified (50/50 trials)

=== Part 2: N_2 = 4 exclusion algebra (Case A and Case B) ===
  2a) GF(16) Case A: rk(ev_P2)=8, C(E_k) exact; A2 max(int)=3 (<=3), max(tot)=6 (<=6<9); A3 max(int)=2 (<=2), max(tot)=8 (<=8<9)
  2b) GF(16) Case B: rk(ev_P2)=7, ker=<Y'^2 h2'>, |P_1 cap {Y'=0}|=0; B1 max(int)=6 (<=6 => tot<=8<9); B2 max(int)=3 (<=3 => tot<=5<9)
  2a) GF(64) Case A: rk(ev_P2)=8, C(E_k) exact; A2 max(int)=3 (<=3), max(tot)=6 (<=6<9); A3 max(int)=2 (<=2), max(tot)=8 (<=8<9)
  2b) GF(64) Case B: rk(ev_P2)=7, ker=<Y'^2 h2'>, |P_1 cap {Y'=0}|=0; B1 max(int)=6 (<=6 => tot<=8<9); B2 max(int)=3 (<=3 => tot<=5<9)

=== Part 3: N_2 = 3 collinear reduction (P_2 = {p*, q1, q2} on L_0: Y = 0) ===
  3a) rk(ev_{P_2}|_{W_even}) = 5 and ker(ev_{P_2}|_{W_even}) = A_2^2 H_Y (dim 3) verified
  3b) x(t + x^2) = (1+t)x^2 holds iff x in {0, 1, t} => P_1 cap L_0 = empty verified
  3c) GF(16) orientation (150 trials): Psi_1=Psi_2=0 alone (M_0!=0) reaches max |sols| = 12 (>= 10; v^(2) alone does not close N_2=3 collinear)

All assertions passed. Total runtime: 8.865 s
```
