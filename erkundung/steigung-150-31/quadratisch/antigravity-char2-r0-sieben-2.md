Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A: Fortsetzung zum Restzweig `r_0 = 7` (`(R1)–(R9)`)

## Überblick

Dieser Bericht setzt `antigravity-char2-r0-sieben.md` (PR 436) und die zugehörige Lesung `pruefung-char2-r0-sieben.md` fort (**übernommen (antigravity-char2-r0-sieben.md, pruefung-char2-r0-sieben.md)**). Wir arbeiten im selben Rahmen `(R1)–(R9)` über einem beliebigen Körper `F` der Charakteristik `2` (mit algebraischem Abschluss `F_bar`) und behandeln die beiden Teilaufgaben:

1. **Teil 1 — Vollständige Schließung der Lücke in Satz 5 (`dim ker T = 1`, Fall `N_2 = 3`) — hergeleitet (Prosa):**
   - Die in `pruefung-char2-r0-sieben.md` festgestellte Lücke (eine 1-dim Faser `q ∈ Z(E_1) ∩ Z(E_2)` bei `N_2 = 3`) wird über Weg (a) ohne Zusatzannahme geschlossen.
   - Einheitlich über die Menge `S_{12} := Z(E_1) ∩ Z(E_2) ∩ P_Y` aller gemeinsamen affinen Eigenpunkte von `E_1` und `E_2` (2-dim **und** 1-dim Fasern) gilt stets `|S_{12}| ∈ {0, 1, 2}`.
   - Im einzigen kritischen Fall `|S_{12}| = 2`, `S_{12} = {q_1, q_2}` (der sowohl die `N_2 = 3`-Lücke mit 2-dim `p_3 = q_1` und 1-dim `q = q_2` als auch `N_2 = 4` mit 2-dim `{p_3, p_4}` abdeckt), liefert die vollständig ausgeschriebene `Z′`-Faktor-Rechnung `dim ev_{q_1}(K) ≤ 1` und `dim ev_{q_2}(K) ≤ 1`, insgesamt `dim ev_{P_Y}(K) ≤ 1 + 1 + 1 + 1 = 4 < 5 ≤ dim K`.
   - Zusätzlich wird die in `pruefung-char2-r0-sieben.md` offengebliebene Verifikation des `Z′`-Tricks für `N_2 = 4` vollständig nachgeholt und der Rang-1-Typ für `E*` allgemein ausgeschlossen (Satz 7).
   - **Folge:** Satz 5 (`dim ker T = 1`), Korollar 5a, Korollar 5b und sämtliche Folgerungen in §7 von `antigravity-char2-r0-sieben.md` gelten **ohne Zusatzannahme** für alle `N_2 ∈ {1, 2, 3, 4}`.

2. **Teil 2 — Allgemeine Analyse von Korollar 5b und Korollar 5a über jedem Körper der Charakteristik `2`:**
   - **Satz 7 (Ausschluss des Rang-1-Typs für `E*`) — hergeleitet (Prosa):** Kein `w* ∈ W_{p*} ∩ W_even` kann zu einer Matrix `E*` vom Rang-1-Typ (weder halbeinfach noch nilpotent) gehören, weil `E*` mit Eigengerade `Z = 0` sofort `w* ∈ H_Y` ergibt (Widerspruch zu Hilfssatz 0a). Daher hat `E*` stets eine der drei Normalformen `diag_3`, `jordan_2+1` oder `jordan_3`, und `W_even / ⟨w*⟩ ≅ I_3*` (`dim = 7`) ist stets ein Isomorphismus.
   - **Satz 8 (`3 × 2`-Laplace-Hindernis und zwingendes `r_λ = 3`) — hergeleitet (Prosa):** Bezeichnet `H_7 := U_0 · P_1 = ker λ ⊆ W_even` (`0 ≠ λ ∈ (W_even)*`) den 7-dim Unterraum aus Korollar 5b und `λ_0(h) := λ(h)`, `λ_1(h) := λ(A_1² h)`, `λ_2(h) := λ(A_2² h)` in `H_Y*`, so sind `λ_0, λ_1, λ_2` über jedem Körper der Charakteristik `2` **linear unabhängig (`r_λ = 3`)**. Insbesondere sind `H_Y ⊆ H_7` (`λ_0 = 0`), der Unterfall `H_7 = ⟨w*⟩ ⊕ W_even^{(0)}` (`r_λ = 1`) sowie der gesamte Randfall `r_λ = 2` vollständig ausgeschlossen. Daraus folgen zwingend `dim(H_Y ∩ H_7) = 2`, `U_0|_{p*} = W_{p*}` (also `J_0|_{p*} = im(T_{p*}) ≠ 0`, `M(U_0) ⊈ V_9`) und das Nichtverschwinden von `H_7` auf **jeder** Faser `P ∈ P_Y \ {p*}` (kein Ausnahmepunkt `P_0` in `S = P_1 \ Z(E*)`).
   - **Satz 9 (Polynomidentitäten auf `S`, GCD-Lemma in `char F = 2`, Ausschluss proportionaler Kubiken-Tripel und Grenze reiner Bézout-Zählung) — hergeleitet (Prosa):** Für `U_0 = ⟨w*, v^{(1)}, v^{(2)}⟩` liefern die `6` Kubiken `C_j^{(i)} ∈ I_3*` auf allen `|S| ≥ 13 − N_2 ≥ 9` Fasern von `S = P_1 \ Z(E*)` die Gleichungen `x (C_0^{(i)})² = (C_1^{(i)})²`, `y (C_0^{(i)})² = (C_2^{(i)})²` mit `gcd(x C_0² + C_1², y C_0² + C_2²) = (gcd(C_0, C_1, C_2))²`. Der funktional abhängige Fall (`C_j^{(1)} = B P_j`, `C_j^{(2)} = A P_j`, d. h. alle drei `2 × 2`-Minoren `M_1, M_2, M_3` identisch null) ist über jedem Körper der Charakteristik `2` vollständig ausgeschlossen (`deg P_j ≤ 1` per Bézout `≤ 7 < 9 ≤ |S|`; `deg P_j = 2` einheitlich über `dim K_2(A, B) ≤ 4 ⇒ dim(V_3 ∩ I_2*) ≥ 2 ⇒ r_λ ≤ 2`, Widerspruch zu Satz 8). Zugleich wird begründet, warum reines Bézout-Zählen auf `S` allein im verbleibenden Fall `(M_1, M_2, M_3) ≢ 0` nicht trägt (`2 |S| = 18 < 21 = 3 dim I_3*` bei `N_2 = 4`; naive Parameterbilanz auf `Y` gleich `8 − 4 N_2`).
   - **Satz 10 (Kopplung von Korollar 5a mit `(R4)` und `J_0`) — hergeleitet (Prosa):** Bei `p* = (0, 0)` und Normierung `χ(λ c_1 c_2 Δ) = 1` gelten zwingend `χ(b_0 h_0) = 1`, `χ · a_1, χ · a_2, χ · b_1, χ · b_2 ∈ (J|_Ω)^⊥` (vier Vektoren in einem 3-dim Raum, also `λ_1 a_1 + λ_2 a_2 + μ_1 b_1 + μ_2 b_2 = 0` auf `supp(χ)`), und die Existenz eines nichtnulligen `j* ∈ J_0 ∩ (A_1 H_Y + A_2 H_Y)` (`j* = A_1 u_1 + A_2 u_2` mit `u_1, u_2 ∈ H_Y`, `j*|_{p*} = 0`, `Δ u_1|_Ω = a_2^Ω L(j*)`, `Δ u_2|_Ω = a_1^Ω L(j*)`).
   - **Verbleibender Gesamtstatus — offen:** Ein vollständiger Ausschluss über jedem Körper der Charakteristik `2` gelingt noch nicht. Offen bleibt der deutlich enger eingegrenzte Restfall `r_λ = 3` mit `(M_1, M_2, M_3) ≢ (0, 0, 0)` auf `Y`, gekoppelt mit Korollar 5a und Satz 10 auf `Ω`.

*(Hinweis zur Methodik: Alle Rechnerläufe in §6 dienen ausschließlich der Verifikation einzelner algebraischer Schritte und der Orientierung über `GF(2^k)`. Sie gehen an keiner Stelle als Argument in die Herleitungen über allgemeinen Körpern ein.)*

---

## 1. Übernommene Bezeichnungen — übernommen (antigravity-char2-r0-sieben.md, pruefung-char2-r0-sieben.md)

Wir übernehmen die Bezeichnungen und bereits gegengelesenen Resultate aus `antigravity-char2-r0-sieben.md` (bestätigt in `pruefung-char2-r0-sieben.md`):

- `W = ⊕_{P ∈ P_Y} W_P` (`dim W = 17`), `ev_{2,Y} : (H ⊗ P_2) / ⟨R⟩ → W` Isomorphismus mit `R = h_0 ⊗ 1 + h_{11} ⊗ X² + h_{22} ⊗ Y²` (`H = span{h_0, h_{11}, h_{22}}`, `K_1(H) = 0`), `d_P = dim W_P ∈ {1, 2}`, `N_1 + 2 N_2 = 17`, `|P_Y| = 17 − N_2`.
- Hilfssatz 0a: `W_P ∩ (H_Y · P_1) = 0` und `M|_{W_P}` injektiv für jedes `P ∈ P_Y`.
- Satz 1: `rk M = 10`, `dim ker M = 7`.
- Hilfssatz 0c: `W_even = H_Y + A_1² H_Y + A_2² H_Y` (`dim = 8`), jeder Kernvektor `0 ≠ w* = w_D ∈ ker(T_{p*}) ⊆ W_{p*} ∩ W_even` gehört zu einer Matrix `E = D^{[1/2]} ∈ M_3(F_bar)` ohne affine Eigengerade (`|Z(E)| ≤ 3`, wobei `Z(E) := {P ∈ F_bar² : E P̃ ∥ P̃} = Z(g_1, g_2)`), `N_2 ∈ {1, 2, 3, 4}`, `N_1 ∈ {9, 11, 13, 15}`.
- Satz 5, Schritte 1 und 2: Bei `dim ker T ≥ 2` existieren zwei verschiedene 2-dim Fasern `p_1*, p_2* ∈ P_2` mit `0 ≠ w_1* = w_{D_1} ∈ ker(T_{p_1*}) ⊆ W_{p_1*} ∩ W_even` und `0 ≠ w_2* = w_{D_2} ∈ ker(T_{p_2*}) ⊆ W_{p_2*} ∩ W_even`, zugehörigen Matrizen `E_1 = D_1^{[1/2]}`, `E_2 = D_2^{[1/2]}`, Vektorprodukten `Q := P × (E_2 P)`, `Q̃ := P × (E_1 P)` (`P = (Z, X, Y)ᵀ`), Kubik `C := det(P, E_1 P, E_2 P) = (E_1 P) · Q ≢ 0` in `I_3` (`I := ⟨Q_0, Q_1, Q_2⟩`), sowie `Φ(f_0 h_0 + f_1 h_{11} + f_2 h_{22}) = f_0 Q_0² + f_1 Q_1² + f_2 Q_2² ∈ (I²)_6` mit `K := ker(Φ mod C · I_3)` der Dimension `dim K ≥ 5`.

---

## 2. Teil 1: Vollständige Schließung der Lücke in Satz 5 (Fall `N_2 = 3` und Nachholung `N_2 = 4`) — hergeleitet (Prosa)

Wir schließen zunächst den Rang-1-Typ für jede Matrix `E` zu einem `w* ∈ W_{p*} ∩ W_even` allgemein aus; das vereinfacht sowohl Teil 1 (kein gesonderter `Z²`-Faktor bei `gcd(Q_0, Q_1, Q_2)`) als auch Teil 2.

### 2.1 Ausschluss des Rang-1-Typs für `E*` — hergeleitet (Prosa)

**Satz 7 (Kein Rang-1-Typ für `E*`, kanonische Isomorphie `W_even / ⟨w*⟩ ≅ I_3*`) — hergeleitet (Prosa).**
*Sei `p* ∈ P_2` und `0 ≠ w* = w_{D*} ∈ W_{p*} ∩ W_even` mit `E* := (D*)^{[1/2]} ∈ M_3(F_bar)` und `Q* := P × (E* P)`, `I* := ⟨Q*_0, Q*_1, Q*_2⟩`. Dann hat `E* + λ I` für kein `λ ∈ F_bar` den Rang `1`. Folglich besitzt `E*` (modulo `F_bar · I` und `GL_3(F_bar)`-Konjugation) genau eine der drei Normalformen `diag_3`, `jordan_2+1` oder `jordan_3`. Insbesondere gelten stets `gcd(Q*_0, Q*_1, Q*_2) = 1`, `dim I_2* = 3`, `dim I_3* = 7`, und die Abbildung*
```text
W_even / ⟨w*⟩  →  I_3*,     w_D + ⟨w*⟩  ↦  C_w(Z, X, Y) := det(P, E P, E* P)   (E = D^{[1/2]})
```
*ist ein `F_bar`-Vektorraumisomorphismus (nach Erweiterung der Skalare auf `F_bar` bzw. als `F`-Isomorphismus über das Frobenius-Quadrat `w ↦ C_w²` auf `P_1 \ Z(E*)`).*

*Herleitung.* Angenommen, für ein `λ ∈ F_bar` hat `Ẽ := E* + λ I` den Rang `1`, also `Ẽ = u vᵀ` mit `u, v ∈ F_bar³ \ {0}`. Da `λ I` beim Übergang zu `w_{D*}` nur `λ² (h_0 + X² h_{11} + Y² h_{22}) = λ² R = 0` addiert, definiert `D̃ := Ẽ^{[2]} = u^{[2]} (v^{[2]})ᵀ` denselben Vektor `w* = w_{D̃}`. Die Ebene `ker(vᵀ) ⊆ F_bar³` besteht aus projektiven Eigenvektoren von `E*` (Eigenwert `λ`):
- Ist `v` kein Vielfaches von `(1, 0, 0)ᵀ`, so ist `vᵀ P = 0` eine **affine** Eigengerade von `E*` mit unendlich vielen Punkten in `Z(E*)`, im Widerspruch zu `|Z(E*)| ≤ 3` (Hilfssatz 0c).
- Ist `v = c (1, 0, 0)ᵀ` (`c ≠ 0`), so stehen in Spalten `2` und `3` von `D̃ = u^{[2]} (c², 0, 0)` nur Nullen, und es folgt unmittelbar
  `w* = (h_0, h_{11}, h_{22}) D̃ (1, X², Y²)ᵀ = c² (u_0² h_0 + u_1² h_{11} + u_2² h_{22}) ∈ W_{p*} ∩ H_Y`,
  im Widerspruch zu Hilfssatz 0a (`W_{p*} ∩ (H_Y · P_1) = 0`).

(Beides gilt gleichermaßen für den halbeinfachen Rang-1-Fall `vᵀ u ≠ 0` wie für den nilpotenten Rang-1-Fall `vᵀ u = 0`.)

Damit verbleiben nach `GL_3(F_bar)`-Konjugation und Verschiebung um `λ I` genau die drei Normalformen `diag(0, 1, μ)` (`μ ∈ F_bar \ {0, 1}`), `jordan_2+1` und `jordan_3`. Für alle drei gilt (wie bereits in `antigravity-char2-r0-sieben.md` und `pruefung-char2-r0-sieben.md` geprüft) `gcd(Q*_0, Q*_1, Q*_2) = 1`, `dim I_2* = 3` und `dim I_3* = 7`. Die Zuordnung `E ↦ det(P, E P, E* P) = (E P) · Q*` bildet den 8-dim Raum `M_3(F_bar) / (F_bar · I)` (parametrisiert `W_even` über `D = E^{[2]}`) surjektiv auf `I_3* = F_bar[Z, X, Y]_1 · I_2*` (`dim = 7`) ab, mit dem 1-dim Kern `⟨E* mod F_bar · I⟩`, also genau `⟨w*⟩`.

### 2.2 Schließung der Lücke in Satz 5 (`dim ker T = 1` für alle `N_2 ∈ {1, 2, 3, 4}`) — hergeleitet (Prosa)

**Satz 5 (ergänzte, lückenlose Fassung: `dim ker T = 1` für alle `N_2 ∈ {1, 2, 3, 4}`) — hergeleitet (Prosa).**
*Im Restzweig `(R1)–(R9)` gilt über jedem Körper `F` der Charakteristik `2` zwingend `dim ker T = 1` (ohne Zusatzannahme für `N_2 = 3`).*

*Herleitung (Schritt 3 von Satz 5, vollständig).* Wir starten nach den bereits gegengelesenen Schritten 1 und 2 von Satz 5 (`dim ker T ≥ 2` liefert `p_1* ≠ p_2* ∈ P_2`, `w_1*, w_2*`, `E_1, E_2`, `Q = P × E_2 P`, `Q̃ = P × E_1 P`, `C = det(P, E_1 P, E_2 P) ≢ 0`, `K := ker(Φ mod C · I_3)` mit `dim K ≥ 5`). Nach Satz 7 gilt `gcd(Q_0, Q_1, Q_2) = 1` und `gcd(Q̃_0, Q̃_1, Q̃_2) = 1`.

1. **Lage von `p_1*, p_2*` und Definition von `S_{12}`:**
   Wegen `w_1*|_{W_{p_2*}} = 0` und `w_2*|_{W_{p_1*}} = 0` (auf 2-dim Fasern) gilt `p_2* ∈ Z(E_1)` und `p_1* ∈ Z(E_2)`. Wegen `w_1*|_{W_{p_1*}} ≠ 0` und `w_2*|_{W_{p_2*}} ≠ 0` gilt umgekehrt `p_1* ∉ Z(E_1)` (`Q̃(p_1*) ≠ 0`) und `p_2* ∉ Z(E_2)` (`Q(p_2*) ≠ 0`). Definiere die Menge **aller** (2-dim **und** 1-dim) Fasern in `P_Y`, die gemeinsame affine Eigenpunkte von `E_1` und `E_2` sind:
   ```text
   S_{12} := Z(E_1) ∩ Z(E_2) ∩ P_Y.
   ```
   Jede 2-dim Faser `P ∈ P_2 \ {p_1*, p_2*}` erfüllt `w_1*|_P = w_2*|_P = 0`, liegt also in `S_{12}`. Da `p_2* ∈ Z(E_1) \ S_{12}` und `|Z(E_1)| ≤ 3` (Hilfssatz 0c), gilt zwingend
   ```text
   |S_{12}| ∈ {0, 1, 2}.
   ```

2. **Auswertungsrang von `K` auf `P_Y \ S_{12}`:**
   Aus `Q × Q̃ = C · P` und `gcd(Q_0, Q_1, Q_2) = 1` folgt für jedes `w ∈ K` sowohl `C ∣ w(Q^{[2]})` als auch `C ∣ w(Q̃^{[2]})`.
   - **Alle 1-dim Fasern `P ∈ P_1 \ S_{12}`:** Hier gilt `C(P) = 0` sowie `Q(P) ≠ 0` (mit `μ_P ∥ Q(P)^{[2]}`) oder `Q̃(P) ≠ 0` (mit `μ_P ∥ Q̃(P)^{[2]}`). In beiden Fällen verschwindet `w|_{W_P}` für jedes `w ∈ K`, also `ev_P(K) = 0`.
   - **Die beiden 2-dim Fasern `p_1*` und `p_2*`:** Am Punkt `p_1* = (1, x_1, y_1)` gilt `Q(p_1*) = 0`, also `C(p_1*) = 0`, während `Q̃(p_1*) ≠ 0`. Aus `P · Q̃ = 0` folgt `Q̃_0(p_1*) = x_1 Q̃_1(p_1*) + y_1 Q̃_2(p_1*)`, sodass `(Q̃_1(p_1*), Q̃_2(p_1*)) ≠ (0, 0)`. Für `w = f_0 h_0 + f_1 h_{11} + f_2 h_{22} ∈ K` lautet `w|_{W_{p_1*}} = (f_0(p_1*) x_1² + f_1(p_1*)) h_{11}|_{p_1*} + (f_0(p_1*) y_1² + f_2(p_1*)) h_{22}|_{p_1*}`, und die aus `C ∣ w(Q̃^{[2]})` folgende Gleichung
     `0 = w(Q̃(p_1*)^{[2]}) = (f_0(p_1*) x_1² + f_1(p_1*)) Q̃_1(p_1*)² + (f_0(p_1*) y_1² + f_2(p_1*)) Q̃_2(p_1*)²`
     ist eine nichttriviale lineare Gleichung auf dem 2-dim Raum `W_{p_1*}`. Also `dim ev_{p_1*}(K) ≤ 1`. Symmetrisch folgt mit `Q(p_2*) ≠ 0` und `C(p_2*) = 0` genau `dim ev_{p_2*}(K) ≤ 1`.

3. **Fallunterscheidung nach `|S_{12}| ∈ {0, 1, 2}`:**
   - **`|S_{12}| = 0`:** `dim ev_{P_Y}(K) ≤ 1 + 1 = 2 < 5 ≤ dim K`.
   - **`|S_{12}| = 1`, `S_{12} = {q_1}`:** Unabhängig von `d_{q_1} ∈ {1, 2}` gilt `dim ev_{P_Y}(K) ≤ 1 + 1 + d_{q_1} ≤ 4 < 5 ≤ dim K`.
   - **`|S_{12}| = 2`, `S_{12} = {q_1, q_2}`** *(umfasst **sowohl** `N_2 = 4` mit `d_{q_1} = d_{q_2} = 2` **als auch** die `N_2 = 3`-Lücke mit `d_{q_1} = 2, d_{q_2} = 1` **als auch** `N_2 = 2` mit `d_{q_1} = d_{q_2} = 1`)*:
     1. *Projektive Basis `{p̃_1*, q̃_1, q̃_2}` und Diagonalisierung von `E_2`:* Die drei paarweise verschiedenen affinen Eigenpunkte `p_1*, q_1, q_2 ∈ Z(E_2)` können nicht kollinear sein: lägen ihre homogenen Vektoren `p̃_1*, q̃_1, q̃_2` in einem 2-dim Unterraum `V_L ⊆ F_bar³`, so besäße `E_2|_{V_L}` drei verschiedene 1-dim Eigenräume in einem 2-dim Raum, wäre also auf `V_L` skalar, womit die ganze affine Gerade `L` in `Z(E_2)` läge — Widerspruch zu `|Z(E_2)| ≤ 3`. Aus demselben Grund müssen die drei zugehörigen Eigenwerte `λ_0, λ_1, λ_2` von `E_2` paarweise verschieden sein (zwei gleiche Eigenwerte erzeugen eine affine Eigengerade durch die beiden zugehörigen affinen Punkte).
     2. *Kovarianter Basiswechsel:* Sei `A ∈ GL_3(F_bar)` mit `A p̃_1* = e_0 = (1, 0, 0)ᵀ`, `A q̃_1 = e_1 = (0, 1, 0)ᵀ`, `A q̃_2 = e_2 = (0, 0, 1)ᵀ`, und setze `P′ := A P = (Z′, X′, Y′)ᵀ`, `E′_i := A E_i A⁻¹` (`i = 1, 2`) sowie `h′ := (A^{-T})^{[2]} h` (mit `h = (h_0, h_{11}, h_{22})ᵀ`). Da der Frobenius `M ↦ M^{[2]}` in `char F = 2` ein Ringhomomorphismus ist, gelten:
        - `(P′^{[2]})ᵀ h′ = (A^{[2]} P^{[2]})ᵀ (A^{-T})^{[2]} h = (P^{[2]})ᵀ h = R`, also `R = (Z′)² h′_0 + (X′)² h′_1 + (Y′)² h′_2`, und auf jeder Faser `P ∈ P_Y` gilt `(P′(P)^{[2]})ᵀ h′|_{W_P} = 0`;
        - für jedes `w = f(P)ᵀ h ∈ H ⊗ P_2` gilt `w = f′(P′)ᵀ h′` mit `f′(P′) := A^{[2]} f(A⁻¹ P′)` (homogen vom Grad `2` in `P′`);
        - `Q′(P′) := P′ × (E′_2 P′) = (A P) × (A E_2 P) = (det A) A^{-T} Q(P)`, also `I′ := ⟨Q′_0, Q′_1, Q′_2⟩ = I` als Ideal nach dem linearen Koordinatenwechsel `P′ = A P`, und
          `Φ′(w) := f′_0 (Q′_0)² + f′_1 (Q′_1)² + f′_2 (Q′_2)² = (det A)² f(P)ᵀ Q(P)^{[2]} = (det A)² Φ(w)`;
        - `C′(P′) := det(P′, E′_1 P′, E′_2 P′) = (det A) C(P)`.
        Somit gilt `w ∈ K` genau dann, wenn `Φ′(w) ∈ C′ · I′_3`.
     3. *Teilbarkeit `Z′ ∣ C′` und `Z′ ∣ f′_0`:* Nach Verschiebung und Skalierung `E′_2 ↦ (λ_1 + λ_0)⁻¹ (E′_2 + λ_0 I)` (ändert `Q′` und `C′` nur um Skalare `≠ 0`) gilt `E′_2 = diag(0, 1, λ)` mit `λ := (λ_2 + λ_0) / (λ_1 + λ_0) ∈ F_bar \ {0, 1}`, also
        `Q′ = P′ × (0, X′, λ Y′)ᵀ = ((λ + 1) X′ Y′, λ Y′ Z′, X′ Z′)ᵀ`.
        Weil sowohl `q_1 ↔ e_1 = (0, 1, 0)ᵀ` als auch `q_2 ↔ e_2 = (0, 0, 1)ᵀ` Eigenvektoren von `E′_1` sind, hat die erste Zeile von `E′_1` Nullen in den Spalten `2` und `3` (`(E′_1 P′)_0 = μ Z′`). Daher ist die gesamte erste Zeile der Matrix `(P′, E′_1 P′, E′_2 P′)` gleich `(Z′, μ Z′, 0)`, also durch `Z′` teilbar: **`Z′ ∣ C′`**.
        Für jedes `w = f′_0 h′_0 + f′_1 h′_1 + f′_2 h′_2 ∈ K` besteht eine Darstellung `f′_0 (Q′_0)² + f′_1 (Q′_1)² + f′_2 (Q′_2)² = K′_3 · C′`. Einsetzen von `Z′ = 0` annulliert `Q′_1`, `Q′_2` und `C′` und ergibt
        `f′_0(0, X′, Y′) · (λ + 1)² (X′)² (Y′)² = 0` in `F_bar[X′, Y′]`.
        Wegen `λ ≠ 1` folgt `f′_0(0, X′, Y′) = 0`, also **`Z′ ∣ f′_0`** (unabhängig vom Repräsentanten modulo `R = (Z′)² h′_0 + (X′)² h′_1 + (Y′)² h′_2`, da auch `(Z′)²` durch `Z′` teilbar ist). Insbesondere gilt `f′_0(e_1) = f′_0(e_2) = 0`.
     4. *Lokale Schranke `dim ev_{q_1}(K) ≤ 1` und `dim ev_{q_2}(K) ≤ 1`:* Auf der Faser `W_{q_1}` (`P′(q_1) = e_1 = (0, 1, 0)ᵀ`) ergibt `R|_{W_{q_1}} = 0` genau `h′_1|_{W_{q_1}} = 0`. Zusammen mit `f′_0(e_1) = 0` folgt für jedes `w ∈ K`:
        `w|_{W_{q_1}} = f′_2(e_1) · h′_2|_{W_{q_1}} ∈ F_bar · h′_2|_{W_{q_1}}`,
        also **`dim ev_{q_1}(K) ≤ 1`** (gilt gleichermaßen für `d_{q_1} = 2` wie für `d_{q_1} = 1`). Symmetrisch liefert `P′(q_2) = e_2 = (0, 0, 1)ᵀ` genau `h′_2|_{W_{q_2}} = 0` und `f′_0(e_2) = 0`, also `w|_{W_{q_2}} = f′_1(e_2) · h′_1|_{W_{q_2}}` und **`dim ev_{q_2}(K) ≤ 1`**.
     5. *Abschluss:* Auf ganz `P_Y` folgt
        `dim ev_{P_Y}(K) ≤ dim ev_{p_1*}(K) + dim ev_{p_2*}(K) + dim ev_{q_1}(K) + dim ev_{q_2}(K) ≤ 1 + 1 + 1 + 1 = 4 < 5 ≤ dim K`.

In allen drei Fällen `|S_{12}| ∈ {0, 1, 2}` hat `ev_{2,Y} : (H ⊗ P_2)/⟨R⟩ → W` einen nichttrivialen Kern — Widerspruch zu `rk(ev_{2,Y}) = 17`. Also gilt `dim ker T = 1` bedingungslos für alle `N_2 ∈ {1, 2, 3, 4}`.

**Folgerung — hergeleitet (Prosa):** Korollar 5a, Korollar 5b und sämtliche kombinatorischen Schranken in §7 von `antigravity-char2-r0-sieben.md` gelten ohne Zusatzannahme auch im Fall `N_2 = 3`.

---

## 3. Teil 2A: Paritäts- und `3 × 2`-Laplace-Hindernis aus Korollar 5b (`r_λ = 3`) — hergeleitet (Prosa)

Ab hier sei `p* = (0, 0)` (nach affiner Translation) die eindeutige 2-dim Faser mit `det(T_{p*}) = 0`, `ker T = ⟨w*⟩ ⊆ W_{p*} ∩ W_even` (`h_0|_{p*} = 0`, `W_{p*} = span{h_{11}|_{p*}, h_{22}|_{p*}}`). Nach Korollar 5b hat `U_0 := T⁻¹(J_0) ⊆ V_inv := {v ∈ W_even : A_1 v, A_2 v ∈ W_even}` die Dimension `3` (mit `w* ∈ U_0`), und
```text
H_7 := U_0 · P_1 ⊆ W_even
```
hat Dimension `7` (Kodimension `1` in `W_even`). Sei `0 ≠ λ ∈ (W_even)*` das bis auf Skalar eindeutige Funktional mit `ker λ = H_7`. Definiere drei Funktionale `λ_0, λ_1, λ_2 ∈ H_Y*` durch
```text
λ_0(h) := λ(h),     λ_1(h) := λ(A_1² h),     λ_2(h) := λ(A_2² h)     (h ∈ H_Y)
```
und setze `r_λ := dim span{λ_0, λ_1, λ_2} ∈ {1, 2, 3}` (da `W_even = H_Y + A_1² H_Y + A_2² H_Y` und `λ ≠ 0`, ist `r_λ ≥ 1`). Weiter sei `W_even^{(0)} := {w ∈ W_even : w|_{p*} = 0} = A_1² H_Y + A_2² H_Y` (`dim W_even^{(0)} = 6`, `W_even = span{h_{11}, h_{22}} ⊕ W_even^{(0)}`).

Da `ev_{p*} : U_0 → W_{p*}` einen 3-dim Raum in einen 2-dim Raum abbildet und `w*|_{p*} ≠ 0` ist, können wir stets eine Basis `U_0 = ⟨w*, v^{(1)}, v^{(2)}⟩` mit **`v^{(2)}|_{p*} = 0`** (`v^{(2)} ∈ W_even^{(0)}`) wählen. Wegen `A_1 w* = A_2 w* = 0` hat `H_7 / ⟨w*⟩` die 6-elementige Basis `{v^{(1)}, A_1 v^{(1)}, A_2 v^{(1)}, v^{(2)}, A_1 v^{(2)}, A_2 v^{(2)}}`, d. h. die Abbildung `(f_1, f_2) ↦ f_1(A) v^{(1)} + f_2(A) v^{(2)} (mod w*)` ist ein Isomorphismus `P_1 ⊕ P_1 ≅ H_7 / ⟨w*⟩`.

### 3.1 Zwei elementare Paritätshilfssätze in Charakteristik `2` — hergeleitet (Prosa)

**Hilfssatz 8a (Kein `V_inv \ ⟨w*⟩` in `(H_Y · P_1) + W_{p*}`) — hergeleitet (Prosa).**
*Es gilt `(H_Y · P_1) ∩ A_1⁻¹(W_even) ∩ A_2⁻¹(W_even) = 0`, und folglich `V_inv ∩ ((H_Y · P_1) + W_{p*}) = ⟨w*⟩`.*

*Herleitung.* Sei `u = f_0(A) h_0 + f_1(A) h_{11} + f_2(A) h_{22} ∈ H_Y · P_1` (`f_i = a_i + b_i X + c_i Y`) mit `A_1 u, A_2 u ∈ W_even`. Da `ev_{2,Y} : (H ⊗ P_2)/⟨R⟩ → W` ein Isomorphismus und `R = h_0 + X² h_{11} + Y² h_{22} ∈ H ⊗ span{1, X², Y²}` ist, liegt ein Element `Σ q_i h_i ∈ H ⊗ P_2` genau dann in `W_even`, wenn in jedem `q_i` die Koeffizienten von `X`, `Y` und `X Y` verschwinden. Für `A_1 u` hat `X f_i = a_i X + b_i X² + c_i X Y` daher `a_i = c_i = 0`, und für `A_2 u` hat `Y f_i = b_i X Y` daher `b_i = 0`, also `u = 0`. Ist `v = u + z ∈ V_inv` mit `u ∈ H_Y · P_1`, `z ∈ W_{p*}`, so gilt wegen `A_i|_{W_{p*}} = 0` genau `A_i u = A_i v ∈ W_even`, also `u = 0` und `v = z ∈ W_{p*} ∩ W_even = ⟨w*⟩`.

**Hilfssatz 8b (`3 × 2`-Laplace-Lemma in Charakteristik `2`) — hergeleitet (Prosa).**
*Sei `N(X, Y) = [[f_1, f_2], [g_1, g_2], [r_1, r_2]] ∈ M_{3×2}(P_1(F_bar))` eine `3 × 2`-Matrix affin-linearer Polynome, deren drei `2 × 2`-Minoren*
```text
δ := f_1 g_2 + f_2 g_1,     Q_A := r_1 g_2 + r_2 g_1,     Q_B := r_1 f_2 + r_2 f_1
```
*sämtlich in `span{1, X², Y²}` liegen, mit `δ ≢ 0`. Schreibt man `δ = ℓ_0²`, `Q_A = ℓ_1²`, `Q_B = ℓ_2²` (`ℓ_0, ℓ_1, ℓ_2 ∈ P_1(F_bar)`), so gilt `dim span{ℓ_0, ℓ_1, ℓ_2} = 1` (d. h. `ℓ_1 = λ_1 ℓ_0`, `ℓ_2 = λ_2 ℓ_0` für Skalare `λ_1, λ_2 ∈ F_bar`). Insbesondere ist `Z := δ(A) h_0 + Q_A(A) h_{11} + Q_B(A) h_{22} ∈ ⟨w*⟩` in `W` **unmöglich**.*

*Herleitung.* Homogenisiere `f_i, g_i, r_i` und `ℓ_0, ℓ_1, ℓ_2` zu homogenen Linearformen `f̃_i, g̃_i, r̃_i, ℓ̃_0, ℓ̃_1, ℓ̃_2 ∈ F_bar[Z, X, Y]_1`. Da das Quadrat `(a Z + b X + c Y)² = a² Z² + b² X² + c² Y²` in `char F = 2` exakt die Grad-2-Homogenisierung von `a² + b² X² + c² Y²` ist, sind `ℓ̃_0², ℓ̃_1², ℓ̃_2²` genau die drei `2 × 2`-Minoren der homogenen Matrix `Ñ = [[f̃_1, f̃_2], [g̃_1, g̃_2], [r̃_1, r̃_2]]`. Die Laplace-Entwicklung von `det[Ñ, col_i(Ñ)] = 0` (`i = 1, 2`) liefert in `F_bar[Z, X, Y]_3` die beiden Polynomidentitäten
```text
r̃_i ℓ̃_0² + f̃_i ℓ̃_1² + g̃_i ℓ̃_2² = 0     (i = 1, 2).
```
Setze `d := dim span{ℓ̃_0, ℓ̃_1, ℓ̃_2} ∈ {1, 2, 3}` (`ℓ̃_0 ≠ 0` wegen `δ ≢ 0`):
- **`d = 3`:** Im Koordinatenwechsel `(u, v, w) := (ℓ̃_0, ℓ̃_1, ℓ̃_2)` sind die neun Monome `{u, v, w} × {u², v², w²}` paarweise verschieden, sodass alle Koeffizienten von `r̃_i, f̃_i, g̃_i` verschwinden — Widerspruch zu `δ ≢ 0`.
- **`d = 2`:** Wähle eine Basis `{u, v}` von `span{ℓ̃_0, ℓ̃_1, ℓ̃_2}` und schreibe `ℓ̃_k = α_k u + β_k v`. Ausmultiplizieren liefert in `char F = 2`:
  `(α_0² r̃_i + α_1² f̃_i + α_2² g̃_i) u² + (β_0² r̃_i + β_1² f̃_i + β_2² g̃_i) v² = 0`.
  Da `u²` und `v²` teilerfremde Polynome vom Grad `2` sind, während die Klammerausdrücke Grad `≤ 1` haben, verschwinden beide Klammerausdrücke identisch. Da `(α_0², α_1², α_2²)` und `(β_0², β_1², β_2²)` in `F_bar³` linear unabhängig sind, liegen beide Tripel `(r̃_1, f̃_1, g̃_1)` und `(r̃_2, f̃_2, g̃_2)` im selben 1-dim Orthogonalraum `F_bar · (c_r, c_f, c_g)`, sodass `(f̃_1, g̃_1)` und `(f̃_2, g̃_2)` über `F_bar[Z, X, Y]` proportional sind — Widerspruch zu `f̃_1 g̃_2 + f̃_2 g̃_1 = ℓ̃_0² ≢ 0`.

Also gilt `d = 1`, d. h. `ℓ_1 = λ_1 ℓ_0`, `ℓ_2 = λ_2 ℓ_0`. Läge nun `Z = δ(A) h_0 + Q_A(A) h_{11} + Q_B(A) h_{22}` in `⟨w*⟩` (`Z = c · w*`), so wäre wegen `⟨w*⟩ ⊆ W_even` und `R ∈ W_even` bereits `δ, Q_A, Q_B ∈ span{1, X², Y²}`, also `Z = ℓ_0(A)² (h_0 + λ_1² h_{11} + λ_2² h_{22}) = c · w*`:
- Bei `c = 0` wäre `ℓ_0² (h_0 + λ_1² h_{11} + λ_2² h_{22}) = κ R = κ (h_0 + X² h_{11} + Y² h_{22})` in `H ⊗ P_2`, unmöglich wegen linearer Unabhängigkeit von `1, X², Y²`.
- Bei `c ≠ 0` wäre `w* = c⁻¹ ℓ_0(A)² (h_0 + λ_1² h_{11} + λ_2² h_{22})`, im Widerspruch zu Hilfssatz 0c (bzw. Hilfssatz 0a, falls `ℓ_0` konstant ist).

### 3.2 Hauptsatz für `H_7 = U_0 · P_1`: zwingend `r_λ = 3` — hergeleitet (Prosa)

**Satz 8 (`r_λ = 3` und volle Faserabdeckung von `H_7`) — hergeleitet (Prosa).**
*Über jedem Körper `F` der Charakteristik `2` sind die drei Funktionale `λ_0, λ_1, λ_2 ∈ H_Y*` linear unabhängig (`r_λ = 3`). Insbesondere gelten:*
1. *`H_Y ⊈ H_7`, also **`dim(H_Y ∩ H_7) = 2`**;*
2. *`H_7 ≠ ⟨w*⟩ ⊕ W_even^{(0)}`, also **`U_0|_{p*} = W_{p*}`** (`{v^{(1)}|_{p*}, w*|_{p*}}` ist eine Basis von `W_{p*}`), **`J_0|_{p*} = im(T_{p*}) ≠ 0`** und **`M(U_0) ⊈ V_9`**;*
3. *`H_7` verschwindet auf **keiner** Faser `P ∈ P_Y \ {p*}`; insbesondere gilt **`(v^{(1)}|_P, v^{(2)}|_P) ≠ (0, 0)`** für alle `P ∈ P_Y \ {p*}` und **`(C_0^{(1)}(P), C_0^{(2)}(P)) ≠ (0, 0)`** für alle `P ∈ S := P_1 \ Z(E*)` (kein Ausnahmepunkt `P_0`).*

*Herleitung.*

**Schritt 1 (Allgemeines Nichtverschwinden von `δ` bei `L(A)² · H_Y ⊆ H_7`):**
Sei `0 ≠ L ∈ P_1(F_bar)` eine Linearform (konstant oder nichtkonstant) mit `L(A)² · H_Y ⊆ H_7` (nach Erweiterung der Skalare auf `F_bar`). Schreibe
```text
L(A)² h_{11} = f_1(A) v^{(1)} + f_2(A) v^{(2)} + α_1 w*,
L(A)² h_{22} = g_1(A) v^{(1)} + g_2(A) v^{(2)} + α_2 w*,
L(A)² h_0    = r_1(A) v^{(1)} + r_2(A) v^{(2)} + α_0 w*
```
mit `f_i, g_i, r_i ∈ P_1(F_bar)` und `α_i ∈ F_bar`, und definiere `δ := f_1 g_2 + f_2 g_1`, `Q_A := r_1 g_2 + r_2 g_1`, `Q_B := r_1 f_2 + r_2 f_1` sowie `Z := δ(A) h_0 + Q_A(A) h_{11} + Q_B(A) h_{22} ∈ H_Y · P_2`. Wir zeigen **`δ ≢ 0`**:

Wäre `δ ≡ 0` in `F_bar[X, Y]`, so gäbe es für die affin-linearen Zeilen `(f_1, f_2), (g_1, g_2) ∈ P_1(F_bar)²` nur zwei Möglichkeiten:
- *(i) Lineare Abhängigkeit über `F_bar`:* Ohne Einschränkung `(g_1, g_2) = μ (f_1, f_2)` (`μ ∈ F_bar`, bzw. `(f_1, f_2) = 0`), also `L(A)² (h_{22} + μ h_{11}) = (α_2 + μ α_1) w*` (bzw. `L(A)² h_{11} = α_1 w*`). Verschwindet die rechte Seite, so liegt `L² (h_{22} + μ h_{11})` in `⟨R⟩` — unmöglich, da der `h_0`-Koeffizient null ist und `L ≠ 0`. Verschwindet sie nicht, so ist `w* = c L(A)² h*` — Widerspruch zu Hilfssatz 0c (oder 0a bei konstantem `L`).
- *(ii) Gemeinsame konstante Richtung:* `(f_1, f_2) = ℓ_1 (a, b)` und `(g_1, g_2) = ℓ_2 (a, b)` mit `0 ≠ ℓ_1, ℓ_2 ∈ P_1(F_bar)` und `(a, b) ∈ F_bar² \ {0}`. Setze `u := ℓ_2(A) h_{11} + ℓ_1(A) h_{22} ∈ H_Y · P_1` (`u ≠ 0` wegen `K_1(H) = 0`). Dann gilt `L(A)² u = c w*` mit `c := α_1 ℓ_2(0,0) + α_2 ℓ_1(0,0)`.
  - Ist `L` konstant (`≠ 0`), so folgt `0 ≠ u ∈ W_{p*} ∩ (H_Y · P_1)` — Widerspruch zu Hilfssatz 0a.
  - Ist `L` nichtkonstant mit `L(0, 0) = 0`, so gibt Auswertung bei `p* = (0, 0)` sofort `0 = c w*|_{p*} ⇒ c = 0`, also `L(A)² u = 0` auf ganz `P_Y`, mithin `L(A) u = 0` auf ganz `P_Y`, d. h. `L(X, Y) (ℓ_2 h_{11} + ℓ_1 h_{22}) ∈ ⟨R⟩` — unmöglich (`h_0`-Koeffizient gleich `0`).
  - Ist `L` nichtkonstant mit `L(0, 0) ≠ 0`, so verschwindet `L(P)² u|_P` und damit `L(P) u|_P` auf ganz `P_Y \ {p*}`, also `L(A) u ∈ W_{p*}`. Wegen `L(A) u ≠ 0` (`h_0`-Koeffizient in `H ⊗ P_2` gleich `0`, also `∉ ⟨R⟩`) und `L(0, 0) · L(A) u = L(A)² u = c w*` folgt `c ≠ 0` und `w* = (L(0,0)/c) L(A) (ℓ_2(A) h_{11} + ℓ_1(A) h_{22}) ∈ W_even`. Da `R ∈ W_even`, müssen sowohl `L ℓ_2` als auch `L ℓ_1` in `span{1, X², Y²}` liegen, also Quadrate in `F_bar[X, Y]` sein. Weil `L` irreduzibel vom Grad `1` ist, erzwingt eindeutige Faktorisierung `L ∣ ℓ_2` und `L ∣ ℓ_1`, also `ℓ_2 = μ_2 L, ℓ_1 = μ_1 L`, und somit `w* = c̃ L(A)² (μ_2 h_{11} + μ_1 h_{22})` — Widerspruch zu Hilfssatz 0c.

Damit gilt stets **`δ ≢ 0`**. Zudem liefert die Kombination `δ(A) · (Gl. 3) + Q_A(A) · (Gl. 1) + Q_B(A) · (Gl. 2)` (in der sich die `v^{(1)}`- und `v^{(2)}`-Terme identisch wegheben) auf ganz `W` (einschließlich `p*`):
```text
L(A)² · Z = (α_0 δ(0,0) + α_1 Q_A(0,0) + α_2 Q_B(0,0)) · w* ∈ ⟨w*⟩.
```

**Schritt 2 (Ausschluss von `r_λ ≤ 2` in drei Fällen):**
- **Fall 1 (`λ_0 = 0`, d. h. `H_Y ⊆ H_7`):** Wähle `L = 1` in Schritt 1. Dann folgt unmittelbar `Z ∈ ⟨w*⟩` mit `δ ≢ 0` — Widerspruch zu Hilfssatz 8b.
- **Fall 2 (`r_λ = 1`, `λ_0 ≠ 0`):** Dann gilt `λ_1 = a_1 λ_0`, `λ_2 = a_2 λ_0` (`a_1, a_2 ∈ F`). Setze `s = (s_1, s_2) := (√a_1, √a_2) ∈ F_bar²`. Für jedes `μ ∈ F_bar` (sowie projektiv für `μ = ∞`) erfüllt `q_μ(X, Y) := (X + s_1)² + μ (Y + s_2)² = L_μ(X, Y)²` (und `q_∞ := (Y + s_2)²`) die Inklusion `q_μ(A) · H_Y ⊆ H_7`. Da die Koeffizienten der `3 × 2`-Matrix `N_μ = N^{(0)} + μ N^{(1)}` linear in `μ` sind, ist `Z_μ = Z^{(0)} + μ Z^{(1)} + μ² Z^{(2)} ∈ H_Y · P_2` quadratisch in `μ` und erfüllt nach Schritt 1 `q_μ(A) · Z_μ ∈ ⟨w*⟩` für alle `μ ∈ F_bar`. Auf jeder Faser `P = (x, y) ∈ P_Y \ {p*, s}` gilt `w*|_P = 0` und `(x + s_1)² + μ (y + s_2)² ≢ 0` als Polynom in `μ`, also `Z^{(0)}|_P = Z^{(1)}|_P = Z^{(2)}|_P = 0`.
  - *Unterfall 2a (`s = p* = (0, 0)`, d. h. `H_7 = ⟨w*⟩ ⊕ W_even^{(0)}`):* Dann liegt `Z_μ ∈ W_{p*}` für alle `μ ∈ F_bar ∪ {∞}`. Wähle `0 ≠ φ ∈ W_{p*}*` mit `ker φ = ⟨w*⟩`. Die quadratische Gleichung `φ(Z^{(0)}) + μ φ(Z^{(1)}) + μ² φ(Z^{(2)}) = 0` hat eine Wurzel `μ_0 ∈ F_bar ∪ {∞}` (oder verschwindet identisch, dann `μ_0 = 0`). Dann gilt `Z_{μ_0} ∈ ⟨w*⟩` mit `δ_{μ_0} ≢ 0` (Schritt 1) — Widerspruch zu Hilfssatz 8b.
  - *Unterfall 2b (`s ≠ p*`):* Auswertung von `q_μ(A) Z_μ ∈ ⟨w*⟩` bei `p* = (0, 0)` ergibt `(s_1² + μ s_2²) Z_μ|_{p*} ∈ ⟨w*|_{p*}⟩` für alle `μ ∈ F_bar`. Da `(s_1, s_2) ≠ (0, 0)`, folgt `Z_μ|_{p*} ∈ ⟨w*|_{p*}⟩` für alle `μ ∈ F_bar ∪ {∞}`, also `Z_μ ∈ ⟨w*⟩ ⊕ W_s` (mit `W_s = 0` bei `s ∉ P_Y`).
    - Ist `s ∉ P_Y`, so gilt `Z^{(0)} ∈ ⟨w*⟩` — Widerspruch zu Hilfssatz 8b.
    - Ist `s ∈ P_1` (`dim W_s = 1`), so besitzt die quadratische Abbildung `μ ↦ Z_μ|_{W_s}` eine Nullstelle `μ_0 ∈ F_bar ∪ {∞}`, also `Z_{μ_0} ∈ ⟨w*⟩` — Widerspruch zu Hilfssatz 8b.
    - Ist `s ∈ P_2 \ {p*}`, so verschwinden bei `s` sowohl `(A_1 + s_1)²|_s = 0` als auch `w*|_s = 0`, also `N^{(0)}(s) (v^{(1)}|_s, v^{(2)}|_s)ᵀ = 0` in `W_s²`. Da `H_7` Kodimension `1` in `W_even` hat und `W_even|_{W_s} = W_s` (`dim = 2`), gilt `dim(H_7|_{W_s}) ≥ 1`, also `(v^{(1)}|_s, v^{(2)}|_s) ≠ (0, 0)`. Mindestens eine Koordinatenkomponente von `(v^{(1)}|_s, v^{(2)}|_s)ᵀ` ist daher ein nichtnulliger Vektor im Kern von `N^{(0)}(s)`, sodass `rk N^{(0)}(s) ≤ 1` und alle drei `2 × 2`-Minoren `δ^{(0)}(s) = Q_A^{(0)}(s) = Q_B^{(0)}(s) = 0` verschwinden. Folglich ist `Z^{(0)}|_s = 0` und damit `Z^{(0)} ∈ ⟨w*⟩` — Widerspruch zu Hilfssatz 8b.
- **Fall 3 (`r_λ = 2`, `λ_0 ≠ 0`):** Es existiert eine (bis auf Skalar eindeutige) nichtkonstante Linearform `L ∈ P_1(F_bar)` mit `L(A)² · H_Y ⊆ H_7`.
  - *Vorbeobachtung (a):* Auf keiner Faser `P ∈ P_Y \ {p*}` gilt `H_7|_{W_P} = 0`. Denn sonst wäre `P` notwendig 1-dim (`dim(H_7|_{W_q}) ≥ 1` für jedes `q ∈ P_2`), und `H_7 = ker(ev_P|_{W_even})` (`dim = 7` in `8`) ergäbe `λ = c · ev_P|_{W_even}`, also `λ_1 = x_P² λ_0`, `λ_2 = y_P² λ_0` (`r_λ = 1`) — Widerspruch zu `r_λ = 2`. Also gilt `(v^{(1)}|_P, v^{(2)}|_P) ≠ (0, 0)` für alle `P ∈ P_Y \ {p*}`.
  - *Vorbeobachtung (b):* `{v^{(1)}|_{p*}, w*|_{p*}}` ist eine Basis von `W_{p*}`. Denn sonst läge `v^{(1)}|_{p*} ∈ ⟨w*|_{p*}⟩`, sodass `H_7 = ⟨w*⟩ ⊕ W_even^{(0)}` und `λ_1 = λ_2 = 0` (`r_λ = 1`) folgten — Widerspruch zu `r_λ = 2`.
  - Sei nun `Z ∈ H_Y · P_2` der Laplace-Vektor aus Schritt 1 (`L(A)² Z ∈ ⟨w*⟩`, `δ ≢ 0`).
    - Für jedes `P ∈ P_Y \ ({L = 0} ∪ {p*})` gilt `L(P)² ≠ 0` und `w*|_P = 0`, also `Z|_P = 0`.
    - Für jedes `P ∈ (P_Y \ {p*}) ∩ {L = 0}` gilt `L(P) = 0` und `w*|_P = 0`, also `N(P) (v^{(1)}|_P, v^{(2)}|_P)ᵀ = 0`; nach Vorbeobachtung (a) ist `(v^{(1)}|_P, v^{(2)}|_P) ≠ (0, 0)`, also `rk N(P) ≤ 1`, mithin `δ(P) = Q_A(P) = Q_B(P) = 0` und `Z|_P = 0`.
    - Also `Z ∈ W_{p*}`!
    - Ist `L(0, 0) ≠ 0`, so folgt aus `L(0, 0)² Z|_{p*} ∈ ⟨w*|_{p*}⟩` sofort `Z ∈ ⟨w*⟩` — Widerspruch zu Hilfssatz 8b.
    - Ist `L(0, 0) = 0`, so liefert Auswertung von `L(A)² h_k = f_k v^{(1)} + g_k v^{(2)} + α_k w*` bei `p* = (0, 0)` (mit `v^{(2)}|_{p*} = 0` und Basis `{v^{(1)}|_{p*}, w*|_{p*}}` nach Vorbeobachtung (b)) sofort `f_1(0, 0) = g_1(0, 0) = r_1(0, 0) = 0`, also `Q_A(0, 0) = Q_B(0, 0) = 0`. Zusammen mit `h_0|_{p*} = 0` folgt `Z|_{p*} = 0`, also `Z = 0 ∈ ⟨w*⟩` — Widerspruch zu Hilfssatz 8b.

Somit gilt zwingend **`r_λ = 3`**. Die drei Folgerungen 1.–3. ergeben sich unmittelbar aus `λ_0 ≠ 0`, Vorbeobachtung (b) (mit `T(U_0) = J_0` und `ψ(W_{p*}) ≠ 0`) und Vorbeobachtung (a) (zusammen mit `W_even / ⟨w*⟩ ≅ I_3*` aus Satz 7).

---

## 4. Teil 2B: Polynomidentitäten auf `S`, GCD-Lemma, Ausschluss proportionaler Tripel und Grenze reiner Bézout-Zählung — hergeleitet (Prosa)

Wir formulieren nun `U_0 ⊆ V_inv` explizit über die Kubiken in `I_3*` gemäß Satz 7 und prüfen die Reichweite von Bézout-Zählungen.

Sei `S := P_1 \ Z(E*)`. Da `|Z(E*)| ≤ 3` und `P_2 \ {p*} ⊆ Z(E*)` bereits `N_2 − 1` Punkte von `Z(E*)` belegt, liegen höchstens `4 − N_2` der 1-dim Fasern in `Z(E*)`, also
```text
|S| ≥ (17 − 2 N_2) − (4 − N_2) = 13 − N_2 ∈ {9, 10, 11, 12}.
```
Unter dem Isomorphismus `W_even / ⟨w*⟩ ≅ I_3*` aus Satz 7 entsprechen die sechs modulo `⟨w*⟩` linear unabhängigen Elemente `v^{(1)}, A_1 v^{(1)}, A_2 v^{(1)}, v^{(2)}, A_1 v^{(2)}, A_2 v^{(2)} ∈ H_7` sechs linear unabhängigen homogenen Kubiken
```text
C_0^{(1)}, C_1^{(1)}, C_2^{(1)}, C_0^{(2)}, C_1^{(2)}, C_2^{(2)} ∈ I_3*
```
mit `W_6 := span{C_j^{(i)}} ⊆ I_3*` (`dim W_6 = 6`). Auf jeder Faser `P = (x, y) ∈ S` werten sie sich über `w|_P = C_w(1, x, y)²` aus, sodass `A_1 v^{(i)}, A_2 v^{(i)} ∈ W_even` exakt den vier Polynomgleichungen
```text
Φ_1^{(i)}(x, y) := x (C_0^{(i)}(1, x, y))² + (C_1^{(i)}(1, x, y))² = 0,
Φ_2^{(i)}(x, y) := y (C_0^{(i)}(1, x, y))² + (C_2^{(i)}(1, x, y))² = 0     (i = 1, 2)
```
auf ganz `S` entspricht. Nach Satz 8(3) gilt `(C_0^{(1)}(1, x, y), C_0^{(2)}(1, x, y)) ≠ (0, 0)` für **jedes** `(x, y) ∈ S`. Daher hat die `2 × 3`-Matrix `(C_j^{(i)}(1, x, y))` in jedem Punkt `(x, y) ∈ S` den Rang `1` (Zeile proportional zu `(1, √x, √y)`), und alle drei Grad-`≤ 6`-Minoren
```text
M_1 := C_0^{(1)} C_1^{(2)} + C_1^{(1)} C_0^{(2)},   M_2 := C_0^{(1)} C_2^{(2)} + C_2^{(1)} C_0^{(2)},   M_3 := C_1^{(1)} C_2^{(2)} + C_2^{(1)} C_1^{(2)}
```
verschwinden auf ganz `S`.

### 4.1 GCD-Lemma in Charakteristik `2` und Ausschluss von `M_1 ≡ M_2 ≡ M_3 ≡ 0` — hergeleitet (Prosa)

**Hilfssatz 9a (GCD-Lemma in Charakteristik `2`) — hergeleitet (Prosa).**
*Für beliebige Polynome `C_0, C_1, C_2 ∈ F_bar[x, y]` mit `Φ_1 := x C_0² + C_1²` und `Φ_2 := y C_0² + C_2²` gilt `gcd(Φ_1, Φ_2) = (gcd(C_0, C_1, C_2))²`.*

*Herleitung.* Sei `G := gcd(C_0, C_1, C_2)`. Nach Herausziehen von `G²` dürfen wir `gcd(C_0, C_1, C_2) = 1` annehmen und zeigen `gcd(Φ_1, Φ_2) = 1`. Sei `F ∈ F_bar[x, y]` ein irreduzibler gemeinsamer Teiler von `Φ_1` und `Φ_2`. Da `F` irreduzibel ist, ist `F` kein Quadrat in `F_bar[x, y]`, sodass in `char F = 2` nicht gleichzeitig `∂_x F = 0` und `∂_y F = 0` gelten kann. Ohne Einschränkung sei `∂_x F ≠ 0`. In `char F = 2` gilt `∂_x Φ_2 = ∂_x (y C_0² + C_2²) = 0` identisch. Schreibt man `Φ_2 = F · H`, so folgt `0 = ∂_x Φ_2 = (∂_x F) H + F (∂_x H)`, also `F ∣ (∂_x F) H`. Weil `F` irreduzibel und `0 ≠ ∂_x F` von kleinerem `x`-Grad als `F` ist, gilt `F ∣ H`, d. h. `F² ∣ Φ_2`. Differenzieren von `Φ_2 = F² H̃` nach `y` ergibt `C_0² = ∂_y Φ_2 = F² (∂_y H̃)`, also `F ∣ C_0`. Aus `F ∣ Φ_1 = x C_0² + C_1²` und `F ∣ Φ_2 = y C_0² + C_2²` folgen dann sofort `F ∣ C_1` und `F ∣ C_2` — Widerspruch zu `gcd(C_0, C_1, C_2) = 1`.

**Satz 9 (Ausschluss proportionaler Kubiken-Tripel: `(M_1, M_2, M_3) ≢ (0, 0, 0)`) — hergeleitet (Prosa).**
*Die drei `2 × 2`-Minoren `M_1, M_2, M_3` verschwinden nicht gleichzeitig identisch in `F_bar[Z, X, Y]`.*

*Herleitung.* Angenommen, `M_1 ≡ M_2 ≡ M_3 ≡ 0`. Da die beiden Tripel `(C_0^{(1)}, C_1^{(1)}, C_2^{(1)})` und `(C_0^{(2)}, C_1^{(2)}, C_2^{(2)})` in `I_3*` linear unabhängig sind, existiert eine eindeutige gemeinsame Faktorisierung in homogenen Polynomen in `F_bar[Z, X, Y]`:
```text
C_j^{(1)} = B · P_j,     C_j^{(2)} = A · P_j     (j = 0, 1, 2)
```
mit teilerfremden, linear unabhängigen homogenen Polynomen `A, B` vom gleichen Grad `d_A ∈ {1, 2}` und drei linear unabhängigen homogenen Polynomen `P_0, P_1, P_2` vom Grad `d_P = 3 − d_A ∈ {1, 2}`.

- **Fall 1 (`d_P = 1`, `d_A = 2`):** Da `P_0, P_1, P_2 ∈ F_bar[Z, X, Y]_1` linear unabhängig sind, gilt `gcd(P_0, P_1, P_2) = 1`. Auf jedem Punkt `(x, y) ∈ S` gilt nach Satz 8(3) `(C_0^{(1)}, C_0^{(2)}) ≠ (0, 0)`, also `(A, B) ≠ (0, 0)` und damit `Ψ_1(x, y) := x P_0(1, x, y)² + P_1(1, x, y)² = 0` sowie `Ψ_2(x, y) := y P_0(1, x, y)² + P_2(1, x, y)² = 0`. Nach Hilfssatz 9a sind `Ψ_1` und `Ψ_2` teilerfremd.
  - Ist `P_0(1, x, y)` konstant (`≠ 0`), so haben `Ψ_1` und `Ψ_2` Grad `≤ 2` in `(x, y)`, also nach Bézout höchstens `2 · 2 = 4 < 9 ≤ |S|` affine Schnittpunkte.
  - Ist `P_0(1, x, y)` vom Grad `1`, so schneiden sich die projektiven Kubiken `Ψ̃_1 = X P_0² + Z P_1²` und `Ψ̃_2 = Y P_0² + Z P_2²` im eindeutigen unendlichen Nullpunkt `p_∞ = [0 : X_0 : Y_0]` von `P_0(0, X, Y) = 0`: dort gilt (bei o. E. `Y_0 ≠ 0`) `Y Ψ̃_1 + X Ψ̃_2 = Z (Y P_1² + X P_2²)`, also `I(p_∞; Ψ̃_1, Ψ̃_2) ≥ I(p_∞; Y P_0² + Z P_2², Z) = 2`. Nach Bézout verbleiben höchstens `3 · 3 − 2 = 7 < 9 ≤ |S|` affine Schnittpunkte — Widerspruch.

- **Fall 2 (`d_P = 2`, `d_A = 1`):** Hier sind `A, B ∈ F_bar[Z, X, Y]_1` linear unabhängige Linearformen, und `V_3 := span{P_0, P_1, P_2}` ist ein 3-dim Unterraum von `K_2(A, B) := {P ∈ F_bar[Z, X, Y]_2 : A P ∈ I_3* \text{ und } B P ∈ I_3*}`. Wir bestimmen `dim K_2(A, B)` für alle drei nach Satz 7 möglichen Normalformen von `I*` (alle drei Ideale `I*` sind bereits gesättigt: `⟨X Y, Y Z, X Z⟩` ist radikal, `⟨X Y, Y Z, X²⟩ = ⟨X², Y⟩ ∩ ⟨X, Z⟩` und `⟨Y², X Y, Z Y + X²⟩` ist `⟨X, Y⟩`-primär):
  - Ist der eindeutige gemeinsame Nullpunkt `q` von `A = B = 0` nicht in `V(I*)`, so ist in jedem Primärpunkt von `I*` mindestens eines von `A, B` eine Einheit, also `K_2(A, B) = I_2*` (`dim = 3`).
  - Liegt `q ∈ V(I*)`, so gilt `⟨A, B⟩ = m_q`, und direkte Berechnung in jeder Normalform ergibt `dim K_2(A, B) = 4`:
    - `diag_3` (`I* = ⟨X Y, Y Z, X Z⟩`, o. E. `q = [1:0:0]`, `m_q = ⟨X, Y⟩`): `K_2 = span{X Y, Y Z, X Z, Z²}`;
    - `jordan_2+1` (`I* = ⟨X Y, Y Z, X²⟩`): bei `q = [0:0:1]` (`⟨X, Y⟩`) ist `K_2 = span{X Y, Y Z, X², X Z}`, bei `q = [0:1:0]` (`⟨X, Z⟩`) ist `K_2 = span{X Y, Y Z, X², Y²}`;
    - `jordan_3` (`I* = ⟨Y², X Y, Z Y + X²⟩`, `q = [1:0:0]`, `⟨X, Y⟩`): `K_2 = span{Y², X Y, Z Y + X², X²}`.

  In **jedem** Fall gilt `dim K_2(A, B) ≤ 4` und `I_2* ⊆ K_2(A, B)` (`dim I_2* = 3`), also `dim(V_3 ∩ I_2*) ≥ 3 + 3 − 4 = 2`. Unter dem Isomorphismus `W_even / ⟨w*⟩ ≅ I_3*` aus Satz 7 entspricht jedes `R ∈ I_2*` einem `h_R ∈ H_Y`, und für jede Linearform `L = a_0 Z + a_1 X + a_2 Y` entspricht `L · R ∈ I_3*` exakt `(a_0² + a_1² A_1² + a_2² A_2²) h_R = L(A)² h_R ∈ W_even` (modulo `⟨w*⟩`). Da `W_6 = ⟨A, B⟩ · V_3 = ker λ̃` gilt, verschwinden **beide** Funktionale
  `λ_A := a_0² λ_0 + a_1² λ_1 + a_2² λ_2` und `λ_B := b_0² λ_0 + b_1² λ_1 + b_2² λ_2` in `H_Y*`
  auf demselben Unterraum `{h_R : R ∈ V_3 ∩ I_2*} ⊆ H_Y` der Dimension `≥ 2`. In dem 3-dim Raum `H_Y` müssen `λ_A` und `λ_B` daher linear abhängig sein (`c_A λ_A + c_B λ_B = 0`, `(c_A, c_B) ≠ (0, 0)`). Weil `A, B` linear unabhängig sind, sind auch `(a_0², a_1², a_2²)` und `(b_0², b_1², b_2²)` linear unabhängig in `F_bar³`, was eine nichttriviale lineare Abhängigkeit zwischen `λ_0, λ_1, λ_2` ergibt — also `r_λ ≤ 2`, im Widerspruch zu Satz 8.

*(Bemerkung: Im Teilfall `V_3 = I_2*` liefert zudem auch die reine Rangschranke auf `S` sofort einen unabhängigen Widerspruch: mit der Basis `{h̃_0, h̃_1, h̃_2}` von `H_Y` zu `{P_0, P_1, P_2}` gilt `h̃_1|_P = x h̃_0|_P` und `h̃_2|_P = y h̃_0|_P` für alle `P ∈ S`, sodass `ev_S(H ⊗ P_2)` über `P_3 / ⟨R̃, W̃*⟩` faktorisiert — mit zwei linear unabhängigen Kubiken `R̃, W̃*` aus `R` und `w*` —, also `rk(ev_S) ≤ 10 − 2 = 8 < 9 ≤ |S|`.)*

### 4.2 Warum reines Bézout-Zählen auf `S` allein im verbleibenden Fall `(M_1, M_2, M_3) ≢ 0` nicht trägt — hergeleitet (Prosa)

Für das direkte Bézout-Programm auf den Polynomgleichungen `Φ_1^{(i)} = Φ_2^{(i)} = 0` auf `S` ergeben sich zwei präzise Grenzen:

1. **Einzelnes Tripel `(C_0, C_1, C_2) ∈ (I_3*)³`:** Bei `gcd(C_0, C_1, C_2) = 1` haben `Φ_1 = x C_0² + C_1²` und `Φ_2 = y C_0² + C_2²` Grad `7`. Nach Abzug der unendlichen Schnittpunkte (`≥ 6` längs `Z = 0`) und der Eigenpunkte `Z(E*)` (je Schnittmultiplizität `≥ 4`, höchstens `3 · 4 = 12`) verbleibt die Bézout-Obergrenze `49 − 6 − 12 = 31`, deutlich über `|S| ≤ 15`.
2. **Exakte lineare Dimensionszählung für zwei Tripel auf `S` bei `N_2 = 4`:** Für eine beliebige `9`-elementige Punktmenge `S ⊆ F_bar² \ Z(E*)` (`N_2 = 4`, `N_1 = 9`) bilden die Gleichungen `√x · C_0(1, x, y) + C_1(1, x, y) = 0` und `√y · C_0(1, x, y) + C_2(1, x, y) = 0` ein homogenes lineares Gleichungssystem von `2 |S| = 18` Gleichungen in `3 · dim I_3* = 21` Unbekannten. Sein Lösungsraum hat daher für **jede** `9`-elementige Menge `S` automatisch Dimension `≥ 21 − 18 = 3` (und generisch auch `dim W_6 = 6`). Ein reines Bézout- oder Polynomzählargument ausschließlich auf den 1-dim Fasern `S` (ohne `P_2` und `rk(ev_{2,Y}) = 17`) kann den Fall `N_2 = 4` daher prinzipiell nicht ausschließen.
3. **Naive Parameterbilanz auf ganz `Y` (einschließlich `P_2`):** Auf ganz `P_2` stellen `A_1 v = b` und `A_2 v = c` in `W_even³` (`24` Unbekannte) genau `4 N_2` lineare Bedingungen, sodass der Lösungsraum modulo `(w*, 0, 0)` die Dimension `d = 23 − 4 N_2` hat (`7, 11, 15, 19` für `N_2 = 4, 3, 2, 1`). Ein 2-dim Unterraum in `Gr(2, d)` trägt `2(d − 2) = 42 − 8 N_2` Parameter, `N_1 = 17 − 2 N_2` Punkte in `F_bar²` tragen `2 N_1 = 34 − 4 N_2` Koordinaten, gegenüber `4 N_1 = 68 − 8 N_2` Gleichungen. Die naive Differenz beträgt
   ```text
   (76 − 12 N_2) − (68 − 8 N_2) = 8 − 4 N_2   ∈   {−8, −4, 0, +4}   (für N_2 = 4, 3, 2, 1).
   ```
   Trotz der positiven Bilanz `+4` bei `N_2 = 1` konnte Satz 8 den gesamten Rand `r_λ ≤ 2` algebraisch über Parität ausschließen; im offenen dichten Zweig `r_λ = 3` mit `(M_1, M_2, M_3) ≢ 0` bleibt dagegen offen, ob `Y` allein bereits widersprüchlich ist.

---

## 5. Teil 2C: Kopplung von Korollar 5a mit `(R4)` und `J_0` — hergeleitet (Prosa)

Wir koppeln nun Korollar 5a (`p* = (0, 0)`, `χ ∈ V_9^⊥` normiert durch `χ(λ c_1 c_2 Δ) = 1`) mit `(R4)` (`π(J)|_Ω ⊆ J|_Ω`) und `J_0 = T(U_0)`.

**Satz 10 (Vier Annihilatoren im 3-dim Raum `(J|_Ω)^⊥` und ein konstantenfreies Element in `J_0`) — hergeleitet (Prosa).**
*Bei `p* = (0, 0)` und Normierung `χ(λ c_1 c_2 Δ) = 1` gelten über jedem Körper `F` der Charakteristik `2`:*
1. *`χ(b_0^Ω h_0|_Ω) = 1`, und neben `χ · a_1^Ω, χ · a_2^Ω` liegen auch **`χ · b_1^Ω`** und **`χ · b_2^Ω`** im 3-dim Raum `(J|_Ω)^⊥`. Folglich existiert `(λ_1, λ_2, μ_1, μ_2) ∈ F⁴ \ {0}` mit*
   ```text
   λ_1 a_1(ω) + λ_2 a_2(ω) + μ_1 b_1(ω) + μ_2 b_2(ω) = 0     für alle ω ∈ supp(χ).
   ```
2. *Das Funktional `ψ_b := (χ · b_0^Ω) ∘ M ∈ W*` annulliert `A_1 H_Y + A_2 H_Y` und erfüllt `ψ_b(h_0) = 1`. Daraus folgt die Existenz eines nichtnulligen Elements*
   ```text
   0 ≠ j* = A_1 u_1 + A_2 u_2 ∈ J_0 ∩ (A_1 H_Y + A_2 H_Y)     (u_1, u_2 ∈ H_Y)
   ```
   *(alle drei Konstantterme verschwinden), mit `j*|_{p*} = 0`, `T(j*)|_{p*} = 0`, `(S_0 + T²)(j*)|_{p*} = 0` sowie auf ganz `Ω`:*
   ```text
   a_1^Ω u_1|_Ω + a_2^Ω u_2|_Ω = 0,     L(j*) = c_1^Ω u_1|_Ω + c_2^Ω u_2|_Ω,
   Δ u_1|_Ω = a_2^Ω L(j*),               Δ u_2|_Ω = a_1^Ω L(j*).
   ```

*Herleitung.*
1. Aus `b_1 = a_1 b_0 + c_1`, `b_2 = a_2 b_0 + c_2`, `h_0 = a_1² h_{11} + a_2² h_{22}`, `h_{11}|_Ω = λ c_2²`, `h_{22}|_Ω = λ c_1²` und `Δ = a_1 c_2 + a_2 c_1` gilt auf `Ω` in `char F = 2` identisch:
   ```text
   b_0 h_0 + a_1 b_1 h_{11} + a_2 b_2 h_{22} = a_1 c_1 (λ c_2²) + a_2 c_2 (λ c_1²) = λ c_1 c_2 Δ.
   ```
   Nach `(R4)` liegen `b_1 h_{11} = π(a_1 h_{11})|_Ω` und `b_2 h_{22} = π(a_2 h_{22})|_Ω` in `J|_Ω`. Nach Korollar 5a liegen `χ · a_1` und `χ · a_2` in `(J|_Ω)^⊥`, sodass `χ(a_1 b_1 h_{11}) = χ(a_2 b_2 h_{22}) = 0` folgt. Anwendung von `χ` auf die obige Identität liefert daher **`χ(b_0 h_0) = χ(λ c_1 c_2 Δ) = 1`**.

   Zur Prüfung von `χ · b_1 ∈ (J|_Ω)^⊥` werten wir `χ · b_1` auf den neun Erzeugern `{h, a_1 h, a_2 h : h ∈ H}` von `J|_Ω` aus:
   - `(χ · b_1)(a_1 h) = (χ · a_1)(b_1 h) = 0` und `(χ · b_1)(a_2 h) = (χ · a_2)(b_1 h) = 0`, weil `b_1 h = π(a_1 h)|_Ω ∈ J|_Ω` und `χ · a_1, χ · a_2 ∈ (J|_Ω)^⊥`;
   - `(χ · b_1)(h) = χ((a_1 b_0 + c_1) h) = (χ · a_1)(b_0 h) + χ(c_1 h) = 0 + 0 = 0`, weil `b_0 h = π(h)|_Ω ∈ J|_Ω` und `c_1 h ∈ λ · {c_1 Δ², c_1 c_2², c_1³} ⊆ V_9 = ker χ`.
   Symmetrisch folgt `χ · b_2 ∈ (J|_Ω)^⊥`. Wegen `dim (J|_Ω)^⊥ = 10 − 7 = 3` sind die vier Vektoren `χ · a_1, χ · a_2, χ · b_1, χ · b_2` linear abhängig, was die angegebene lineare Relation auf `supp(χ)` liefert.

2. Für `ψ_b := (χ · b_0^Ω) ∘ M` gelten `ψ_b(h_0) = χ(b_0 h_0) = 1` sowie `ψ_b(A_i h) = (χ · a_i)(b_0 h) = 0` für alle `i ∈ {1, 2}` und `h ∈ H`. Für jedes `j = (α_0 + β_0 A_1 + γ_0 A_2) h_0 + (α_1 + β_1 A_1 + γ_1 A_2) h_{11} + (α_2 + β_2 A_1 + γ_2 A_2) h_{22} ∈ J_0` folgt aus `M(j) = 0` sofort
   `0 = ψ_b(j) = α_0 + α_1 χ(b_0 h_{11}) + α_2 χ(b_0 h_{22})`.
   Da `dim J_0 = 2` und `J_0|_{p*} = T_{p*}(U_0|_{p*}) = im(T_{p*})` Dimension `1` hat (Satz 8(2)), existiert `0 ≠ j* ∈ J_0` mit `j*|_{p*} = 0`. Wegen `h_0|_{p*} = 0` und Basis `{h_{11}|_{p*}, h_{22}|_{p*}}` von `W_{p*}` erzwingt `j*|_{p*} = 0` zunächst `α_1* = α_2* = 0`, und die `ψ_b`-Gleichung erzwingt dann auch `α_0* = 0`. Also `j* = A_1 u_1 + A_2 u_2` mit `u_1, u_2 ∈ H_Y`. Da `T_{p*}` und `S_{0,p*}` linear auf `W_{p*}` wirken, verschwinden auch `T(j*)|_{p*}` und `(S_0 + T²)(j*)|_{p*}`. Schließlich folgen aus `M(j*) = a_1 u_1 + a_2 u_2 = 0` und `L(j*) = c_1 u_1 + c_2 u_2` punktweise auf `Ω`:
   `Δ u_1 = (a_1 c_2 + a_2 c_1) u_1 = c_2 (a_2 u_2) + a_2 (c_1 u_1) = a_2 (c_1 u_1 + c_2 u_2) = a_2 L(j*)`
   und analog `Δ u_2 = a_1 L(j*)`.

---

## 6. Präzise Restbeschreibung (offen) und Rechnerprüfung (nur Orientierung / Verifikation)

### 6.1 Verbleibende Restfrage — offen

Nach Schließung der `N_2 = 3`-Lücke in Satz 5 sowie den Ausschlüssen aus Sätzen 7–10 verbleibt über allgemeinen Körpern `F` der Charakteristik `2` (`|F| ≥ 8`) genau folgende enger gefasste Restfrage (**offen**):

> Existiert über einem Körper `F` der Charakteristik `2` (`|F| ≥ 8`) eine Konfiguration zu `(R1)–(R9)` mit `N_2 ∈ {1, 2, 3, 4}`, `dim ker T = 1`, `p* = (0, 0)`, `E*` vom Typ `diag_3`, `jordan_2+1` oder `jordan_3` (`dim I_3* = 7`), welche zusätzlich zu den Bedingungen aus §7.2 von `antigravity-char2-r0-sieben.md` gleichzeitig erfüllt:
> 1. **Auf `Y` (Sätze 7–9):** `r_λ = 3` (d. h. `λ_0, λ_1, λ_2` sind eine Basis von `H_Y*`, `dim(H_Y ∩ H_7) = 2`, `U_0|_{p*} = W_{p*}`, kein Ausnahmepunkt `P_0` in `S = P_1 \ Z(E*)`), und die drei `2 × 2`-Minoren `M_1, M_2, M_3` der sechs Kubiken `C_j^{(i)} ∈ I_3*` verschwinden nicht identisch;
> 2. **Auf `Ω` und Kopplung (Korollar 5a + Satz 10):** `χ(b_0 h_0) = 1`, `χ · a_1, χ · a_2, χ · b_1, χ · b_2 ∈ (J|_Ω)^⊥` (linear abhängig auf `supp(χ)`), Korollar 5a für `M` und `N`, sowie `0 ≠ j* = A_1 u_1 + A_2 u_2 ∈ J_0` mit `L(j*) ∈ J|_Ω ∩ V_9` und `Δ u_1|_Ω = a_2 L(j*)`, `Δ u_2|_Ω = a_1 L(j*)`?

### 6.2 Rechnerprüfung und Orientierungsläufe über `GF(8)`, `GF(16)` und `GF(64)` — hergeleitet (Prosa)

*(Die nachstehenden Rechnerläufe bestätigen ausschließlich explizite endliche Testfälle und dienen der Orientierung; sie sind kein Argument für allgemeine Körper der Charakteristik `2`.)*

Skript: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2-pruefung.py` (nur Python-Standardbibliothek).

- **Befehl:** `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2-pruefung.py`
- **Exitcode:** `0`
- **Laufzeit:** `3.503 s`
- **sha256:** `e018a8dcaf7c73ee260b8d5e9184e42175eab8b05fb8d87d333f78700ad76589`

Vollständige Ausgabe:

```text
=== Part 1: Theorem 5 N2 = 3 gap closure & Z'-factor verification ===
  GF(16): checked N2=3 (with 1-dim q in Z(E1) cap Z(E2)): 40, max dim ev(K)=2 (<=4), max rk(ev_2Y)=12 (<17)
  GF(16): checked N2=4 (with p3, p4 in Z(E1) cap Z(E2)):  40, max dim ev(K)=2 (<=4), max rk(ev_2Y)=12 (<17)
  GF(64): checked N2=3 (with 1-dim q in Z(E1) cap Z(E2)): 25, max dim ev(K)=2 (<=4), max rk(ev_2Y)=12 (<17)
  GF(64): checked N2=4 (with p3, p4 in Z(E1) cap Z(E2)):  25, max dim ev(K)=2 (<=4), max rk(ev_2Y)=12 (<17)

=== Part 2: Theorem 7 (no rank-1 E*) & K_2(X, Y) ideal checks (Theorem 9) ===
  2a) rank1_semisimple (v=(1,0,0)): columns (X^2, Y^2) of D* vanish => w* in H_Y (contradicts Lemma 0a)
  2a) rank1_semisimple (v=(1,2,3)): columns (X^2, Y^2) of D* vanish => w* in H_Y (contradicts Lemma 0a)
  2a) rank1_nilpotent  (v=(0,1,2)): columns (X^2, Y^2) of D* vanish => w* in H_Y (contradicts Lemma 0a)
  2b) diag_3    : dim I_2*=3, dim I_3*=7, dim K_2(X,Y)=4, dim K_2(off V(I*))=3 (all <= 4 => dim(V_3 cap I_2*) >= 2)
  2b) jordan_2+1: dim I_2*=3, dim I_3*=7, dim K_2(X,Y)=4, dim K_2(off V(I*))=3, dim K_2(X,Z)=4 (all <= 4 => dim(V_3 cap I_2*) >= 2)
  2b) jordan_3  : dim I_2*=3, dim I_3*=7, dim K_2(X,Y)=4, dim K_2(off V(I*))=3 (all <= 4 => dim(V_3 cap I_2*) >= 2)

=== Part 3: Theorem 9 (rk(ev_S) <= 8) & pure S-Bezout limit at N2 = 4 ===
  3a) GF(64) F1=F2=0 with |S|>=8: 1 cases (incl. |S|=9), max rk(ev_S) = 8 (<=8)
  3b) GF(16) 9 generic points S: 18 eqs in 21 unknowns -> nullity>=3, dim(6 cubics)=6 in 10/10 trials

=== Part 4: Theorem 10 identities & finite-field orientation probes ===
  4a) GF(8) Omega-probe (orientation only): Cor5a=9811, dim(J|_Omega)=7 & rkSym3=10: 30, L(J0)<=J|_Omega: 0, b0_hits: 0
  4b) GF(16) pointwise identity Delta*u1 = a2*L(j*), Delta*u2 = a1*L(j*): 20/20 verified

All assertions passed. Total runtime: 3.503 s
```

Diese Tests bestätigen die `N_2 = 3`- und `N_2 = 4`-Schlüsse aus Teil 1 (insbesondere `Z′ ∣ C′`, `Z′ ∣ f′_0` und `dim ev_{q_i}(K) ≤ 1` mit beliebiger Richtung auf der 1-dim Faser `q`), die exakten Idealdimensionen `dim K_2(A, B) ≤ 4` für Satz 9, die Grenze `rk(ev_S) ≤ 8` im Fall `V_3 = I_2*`, das 18-aus-21-Phänomen auf `S` bei `N_2 = 4` sowie die Identitäten aus Satz 10; der `GF(8)`-Lauf in Teil 4a (30 Treffer mit Korollar 5a und `dim(J|_Ω) = 7`, `0` mit `L(J_0) ⊆ J|_Ω` und `0` mit `b_0`) dient rein der Orientierung.
