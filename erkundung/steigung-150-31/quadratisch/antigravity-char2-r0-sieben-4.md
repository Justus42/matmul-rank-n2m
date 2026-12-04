Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r_0 = 7`: Hilfssatz 2(1) und Fall `N_2 = 3`

## Überblick und Ergebnisübersicht für `N_2 = 3` — übernommen (antigravity-char2-r0-sieben.md §§1–7, antigravity-char2-r0-sieben-2.md §§2–6, antigravity-char2-r0-sieben-3.md §§0, 2, 3)

Diese Arbeit setzt `antigravity-char2-r0-sieben.md`, `antigravity-char2-r0-sieben-2.md` und `antigravity-char2-r0-sieben-3.md` unter Berücksichtigung der Lesungen `pruefung-char2-r0-sieben-2.md` und `pruefung-char2-r0-sieben-3.md` fort. In Teil 0 wird Hilfssatz 2(1) (`Σ_{P ∈ L ∩ P_Y} d_P ≤ 8`), der in Satz 12 von `-3.md` eingeht, eigenständig hergeleitet. In Teil 1 wird der Fall `N_2 = 3` (`|P_2| = 3`, `|P_1| = 11`, `P_2 = {p*, q_1, q_2}` mit `q_1, q_2 ∈ Z(E*)`, `E* ∈ {diag_3, jordan_2+1}`) nach der Lage von `p*` zur Verbindungsgeraden `L_{12}` durch `q_1, q_2` sowie nach `|Z(E*) ∩ P_1| ∈ {0, 1}` gegliedert.

**Ergebnisübersicht über jedem Körper `F` der Charakteristik `2`:**

| Teil / Unterfall von `N_2 = 3` | `|S| = |P_1 \ Z(E*)|` | Ergebnis | Marke |
|---|---|---|---|
| Teil 0: Hilfssatz 2(1) (`Σ_{P ∈ L ∩ P_Y} d_P ≤ 8`) | — | Eigenständige Herleitung für jede affine Gerade `L` | hergeleitet (Prosa) |
| Kollinear (`p* ∈ L_{12}`), `E* = diag_3`, `q_3 ∉ P_1` | `11` | **Ausgeschlossen** (Satz 14) | hergeleitet (Prosa) |
| Kollinear (`p* ∈ L_{12}`), `E* = diag_3`, `q_3 ∈ P_1` | `10` | **Ausgeschlossen** (Satz 14) | hergeleitet (Prosa) |
| Kollinear (`p* ∈ L_{12}`), `E* = jordan_2+1` (`Z(E*) ∩ P_1 = ∅`) | `11` | **Ausgeschlossen** (Satz 15) | hergeleitet (Prosa) |
| Nicht kollinear (`p* ∉ L_{12}`), `E* = diag_3`, `q_3 ∈ P_1` | `10` | Teilerfremder Hauptfall, alle zu `Φ̃_2, Φ̃_3` teilerfremden `G` (`d ≤ 4`) und `gcd(Q_3, Q̃_3) = 1` ausgeschlossen (Satz 16); entartete Restzweige offen (§4.2) | offen |
| Nicht kollinear (`p* ∉ L_{12}`), `E* = diag_3`, `q_3 ∉ P_1` | `11` | Wie oben (Satz 16); entartete Restzweige offen (§4.2) | offen |
| Nicht kollinear (`p* ∉ L_{12}`), `E* = jordan_2+1` (`Z(E*) ∩ P_1 = ∅`) | `11` | Wie oben (Satz 16); entartete Restzweige offen (§4.2) | offen |

Damit ist der gesamte kollineare Fall von `N_2 = 3` über jedem Körper der Charakteristik `2` ausgeschlossen; im nicht-kollinearen Fall verbleiben nur die in §4.2 benannten entarteten Faktorisierungs- bzw. Proportionalitätszweige.

---

## 0. Teil 0: Eigenständige Herleitung von Hilfssatz 2(1) — hergeleitet (Prosa)

Die nachfolgende Herleitung kommt ohne die erste Datei aus und nutzt lediglich die aus dem gegengelesenen Rahmen übernommenen Basisdaten `W = ⊕_{P ∈ P_Y} W_P`, `A_i|_{W_P} = p_i · id`, Surjektivität von `ev_{2,Y} : H ⊗ P_2 → W` (`dim H = 3`, `dim P_2 = 6`) und `R = h_0 ⊗ 1 + h_{11} ⊗ X² + h_{22} ⊗ Y² ∈ ker(ev_{2,Y})`.

**Hilfssatz 2(1) (Geradenschranke `Σ_{P ∈ L ∩ P_Y} d_P ≤ 8`) — hergeleitet (Prosa).**
*Für jede affine Gerade `L ⊆ F_bar²` gilt*
```text
Σ_{P ∈ L ∩ P_Y} d_P ≤ 8,     wobei d_P := dim W_P ∈ {1, 2}.
```

*Herleitung.* Sei `ℓ(X, Y) = a_0 + a_1 X + a_2 Y ∈ P_1(F_bar)` mit `(a_1, a_2) ≠ (0, 0)` eine Gleichung von `L`, und sei `W_L := ⊕_{P ∈ L ∩ P_Y} W_P` (Dimension `Σ_{P ∈ L ∩ P_Y} d_P`). Nach Erweiterung der Skalare auf `F_bar` ist die Komposition
```text
ev_{2,L} : (H ⊗ P_2) ⊗ F_bar ──ev_{2,Y}──▶ W ⊗ F_bar ──proj──▶ W_L
```
als Verkettung zweier Surjektionen surjektiv.

1. Für jeden Punkt `P = (p_1, p_2) ∈ L ∩ P_Y` wirkt `ℓ(A)` auf `W_P` als Multiplikation mit `ℓ(p_1, p_2) = 0`. Daher verschwindet `ev_{2,L}` auf dem Unterraum `U_L := H ⊗ (ℓ · P_1) ⊆ (H ⊗ P_2) ⊗ F_bar`. Da `ℓ` im Integritätsring `F_bar[X, Y]` Grad `1` hat, ist die Multiplikation `f ↦ ℓ · f : P_1 → P_2` injektiv, also gilt `dim(ℓ · P_1) = dim P_1 = 3` und `dim U_L = 3 · 3 = 9`.
2. Zudem liegt `R = h_0 ⊗ 1 + h_{11} ⊗ X² + h_{22} ⊗ Y²` in `ker(ev_{2,Y}) ⊆ ker(ev_{2,L})`.
3. Es gilt `R ∉ U_L`: In der Basis `{h_0, h_{11}, h_{22}}` von `H` ist die `h_0`-Komponente von `R` gleich `1` (Grad `0`), während jedes nichtnullige Polynom in `ℓ · P_1` wegen `deg ℓ = 1` mindestens Grad `1` besitzt.

Folglich hat `ker(ev_{2,L})` mindestens Dimension `9 + 1 = 10`. Mit `dim((H ⊗ P_2) ⊗ F_bar) = 3 · 6 = 18` folgt
```text
Σ_{P ∈ L ∩ P_Y} d_P = dim W_L = 18 − dim ker(ev_{2,L}) ≤ 18 − 10 = 8.
```

*(Anwendung in Satz 12 Fall A von `-3.md`: Auf einer Geraden durch zwei 2-dim Fasern `q_2, q_3 ∈ P_2` tragen diese bereits `2 + 2 = 4` bei, sodass höchstens `8 − 4 = 4` 1-dim Fasern aus `P_1` auf ihr liegen können.)*

---

## 1. Gemeinsame Grundlagen für `N_2 = 3` — hergeleitet (Prosa)

Im Folgenden sei `N_2 = 3`, also `|P_2| = 3`, `|P_1| = 17 − 2 · 3 = 11` und `P_2 = {p*, q_1, q_2}` mit `p* = (0, 0)` und `q_1, q_2 ∈ Z(E*)` (Hilfssatz 0c und Satz 7).

### 1.1 Zulässige Normalformen von `E*` und eigenständige Kurzfassung von Satz 13 — hergeleitet (Prosa)

1. **Ausschluss von `jordan_3`:** Da `E*` nach Satz 7 vom Typ `diag_3`, `jordan_2+1` oder `jordan_3` ist und `|Z(E*)| ≥ |P_2 \ {p*}| = 2` gilt, entfällt `jordan_3` (`|Z(E*)| = 1`). Es verbleiben exakt zwei Typen:
   - **`diag_3`:** `Z(E*) = {q_1, q_2, q_3}` (drei nicht kollineare Punkte in `P²(F_bar)`), also `|Z(E*) ∩ P_1| ∈ {0, 1}` und `|S| = |P_1 \ Z(E*)| ∈ {10, 11}` (`|S| = 10` genau bei `q_3 ∈ P_1`, `|S| = 11` bei `q_3 ∉ P_1`).
   - **`jordan_2+1`:** `Z(E*) = {q_1, q_2} ⊂ P_2`, also `Z(E*) ∩ P_1 = ∅` und `S = P_1` mit `|S| = 11`.

2. **Eigenständige Herleitung der kollinearen Reduktion (`p*, q_1, q_2 ∈ L_0`, Satz 13 aus `-3.md`):**
   Da §3 von `-3.md` in `pruefung-char2-r0-sieben-3.md` nicht gelesen wurde, fassen wir den benötigten Teil hier eigenständig zusammen. Liegen `p*, q_1, q_2` auf einer affinen Geraden `L_0`, so wähle affine Koordinaten mit `L_0 : Y = 0`, `p* = (0, 0)`, `q_1 = (1, 0)`, `q_2 = (t, 0)` (`t ∈ F_bar \ {0, 1}`).
   - **Kern von `ev_{P_2}|_{W_even}`:** Jedes `w ∈ W_even` hat die Form `f_0(X², Y²) h_0 + f_1(X², Y²) h_{11} + f_2(X², Y²) h_{22}` mit affin-linearen `f_k`. Auf `Y = 0` erzwingt `R = h_0 + X² h_{11} + Y² h_{22} = 0` die Relation `h_0 = X² h_{11}`, sodass die `h_{11}`-Koordinate `x² f_0(x², 0) + f_1(x², 0)` Dimension `3` (Grad `≤ 2` in `x²`) und die `h_{22}`-Koordinate `f_2(x², 0)` Dimension `2` (Grad `≤ 1` in `x²`) durchläuft. Also `rk(ev_{P_2}|_{W_even}) = 5`, und der 3-dim Kern ist das 3-dim Bild `A_2² H_Y = span{Y² h_0, Y² h_{11}, Y² h_{22}}` (linear unabhängig mod `R`, da `R` den Term `1 · h_0` enthält).
   - **`P_1 ∩ L_0 = ∅`:** Da `w*|_{q_1} = w*|_{q_2} = 0` (`1 ≠ t²`), verschwindet die affin-lineare Funktion `x² ↦ w*_{22}(x, 0)` identisch, und `w*|_{L_0} = c (x² + 1)(x² + t²) h_{11}` (`c ≠ 0` wegen `w*|_{p*} ≠ 0`). Auf einer 1-dim Faser `P = (x, 0) ∈ P_1 ∩ L_0` (`x ∉ {0, 1, t}`) erzwingt `w*|_P = 0` daher `h_{11}|_P = h_0|_P = 0`, also `h_{22}|_P ≠ 0`. Für jedes `v ∈ U_0` sind `v_{22}(x, 0) = α + β x²` und `(A_1 v)_{22}(x, 0) = α' + β' x²` affin-linear in `x²` und stimmen bei `x ∈ {0, 1, t}` mit `x · v_{22}(x, 0)` überein, was `α' = 0`, `β = β' / (1 + t)` und `α = t β' / (1 + t)` liefert. Für `v^{(1)} ∈ U_0` mit `v^{(1)}_{22}(p*) ≠ 0` (Satz 8(2), skaliere `β' = 1 + t`) folgt `v^{(1)}_{22}(x, 0) = t + x²`, `(A_1 v^{(1)})_{22}(x, 0) = (1 + t) x²`. Auf jedem `P = (x, 0) ∈ P_1 ∩ L_0` ergäbe `(A_1 v^{(1)})|_P = x · v^{(1)}|_P` die Gleichung `x (t + x²) = (1 + t) x² ⇔ x (x + 1)(x + t) = 0`, ohne Lösung für `x ∉ {0, 1, t}`. Somit **`P_1 ∩ L_0 = ∅`**.
   - **Teilbarkeit durch `L_0`:** Sei `{w*, v^{(1)}, v^{(2)}}` eine Basis von `U_0` mit `v^{(2)}|_{p*} = 0`. Da `A_2 v^{(i)} ∈ ker(ev_{P_2}|_{W_even}) = A_2² H_Y` gilt, existieren linear unabhängige `h_1, h_2 ∈ H_Y` mit `A_2 v^{(1)} = A_2² h_1`, `A_2 v^{(2)} = A_2² h_2`; unter der Isomorphie aus Satz 7 (`L · R ↦ L(A)² h_R`, vgl. `-3.md` §0.2) teilen daher `L_0` die Kubiken zu `A_2 v^{(1)}` und `A_2 v^{(2)}` mit linear unabhängigen Quotienten in `I_2*`. Ferner erzwingt `v^{(2)}|_{p*} = 0` oben `β' = 0`, also `v^{(2)}_{22}(x, 0) ≡ (A_1 v^{(2)})_{22}(x, 0) ≡ 0`. Da `q_1, q_2 ∈ Z(E*)` verschiedene Eigenwerte besitzen, ist `{Y = 0}` unter `E*` invariant, also `Q*(Z, X, 0) = (0, 0, Q*_2(Z, X, 0))ᵀ` und `C_w(Z, X, 0) = (E_w P)_2|_{Y=0} · Q*_2(Z, X, 0)`. Damit verschwinden `C_{v^{(2)}}` und `C_{A_1 v^{(2)}}` auf `L_0`, sodass **`L_0` alle drei Kubiken von `v^{(2)} · P_1`** teilt.

### 1.2 Zwei Hilfsmittel: Gewichtete Schnittzahl-Schranke und `r_λ`-Ausschluss — hergeleitet (Prosa)

**Hilfssatz 14a (Gewichtete Schnittzahl-Schranke für Gewichte `(1, 2)`) — hergeleitet (Prosa).**
*Sei `w(X^i Y^j) := i + 2 j` die gewichtete Ordnung im Ursprung `(0, 0)` von `F_bar[[X, Y]]`. Haben zwei teilerfremde Polynome `F, H ∈ F_bar[X, Y]` gewichtete Ordnungen `w(F) ≥ a` und `w(H) ≥ b`, so gilt*
```text
I((0, 0); F, H) ≥ ⌈a · b / 2⌉.
```

*Herleitung.* Die Ringerweiterung `F_bar[[X, Y]] ↪ F_bar[[u, v]]` mit `X = u`, `Y = v²` ist frei vom Rang `2` (mit Basis `{1, v}`). Für `F*(u, v) := F(u, v²)` und `H*(u, v) := H(u, v²)` besitzt jedes Monom `X^i Y^j` das Bild `u^i v^{2 j}` vom gewöhnlichen Grad `i + 2 j`, sodass `mult_{(0,0)}(F*) = w(F) ≥ a` und `mult_{(0,0)}(H*) = w(H) ≥ b` gelten. Aus der freien Rang-2-Erweiterung folgt
```text
2 · I((0, 0); F, H) = 2 · dim_{F_bar} F_bar[[X, Y]] / (F, H)
                     = dim_{F_bar} F_bar[[u, v]] / (F*, H*)
                     = I((0, 0); F*, H*) ≥ a · b,
```
also `I((0, 0); F, H) ≥ ⌈a · b / 2⌉`.

**Hilfssatz 14b (Lineare Abhängigkeit der Grad-5-Minoren bei teilerfremden `Q_3, Q̃_3`) — hergeleitet (Prosa).**
*Sei `{ℓ_1, ℓ_2, ℓ_3}` eine Basis von `P_1(F_bar)` mit `ℓ_3 = L_{12} / L_∞` (`L_{12}` die Verbindungsgerade durch `q_1, q_2`), und seien `v_k := ℓ_k(A) v^{(2)}`, `w_k := ℓ_k(A) v^{(1)}` (`k = 1, 2, 3`) mit `C_{v_3} = L_{12} Q_3`, `C_{w_3} = L_{12} Q̃_3` (`Q_3, Q̃_3 ∈ I_2*` linear unabhängig). Definiere die beiden Grad-5-Minoren*
```text
M̃_1 := C_{v_2} Q̃_3 + Q_3 C_{w_2},     M̃_2 := C_{v_1} Q̃_3 + Q_3 C_{w_1}.
```
*Gilt `c_1 M̃_1 + c_2 M̃_2 ≡ 0` für ein `(c_1, c_2) ∈ F_bar² \ {0}`, so ist **`gcd(Q_3, Q̃_3)` nicht konstant** (hat also Grad `1`).*

*Herleitung.* Setze `ℓ := c_2 ℓ_1 + c_1 ℓ_2 ≠ 0`, `C_v := C_{ℓ(A) v^{(2)}}` und `C_w := C_{ℓ(A) v^{(1)}}`. Dann gilt `C_v Q̃_3 = Q_3 C_w` identisch. Wäre `gcd(Q_3, Q̃_3) = 1`, so existierte eine Linearform `P ≠ 0` mit `C_v = P Q_3` und `C_w = P Q̃_3`. Da `v_3, ℓ(A) v^{(2)}` in `H_7 / ⟨w*⟩` linear unabhängig sind (Korollar 5b), sind `P` und `L_{12}` linear unabhängig. Nach der Zuordnung `L · R ↦ L(A)² h_R` (vgl. `-3.md` §0.2) liegen die vier Elemente `P(A)² h_{Q_3}, L_{12}(A)² h_{Q_3}, P(A)² h_{Q̃_3}, L_{12}(A)² h_{Q̃_3}` sämtlich in `H_7 = ker λ`. Damit enthält `ker λ_P ∩ ker λ_{L_{12}}` den 2-dim Unterraum `span{h_{Q_3}, h_{Q̃_3}} ⊆ H_Y` (`dim H_Y = 3`), sodass die Funktionale `λ_P(h) := λ(P(A)² h)` und `λ_{L_{12}}(h) := λ(L_{12}(A)² h)` proportional sind. Folglich gilt `r_λ ≤ 2` — Widerspruch zu Satz 8 (`r_λ = 3`).

---

## 2. Ausschluss des kollinearen Falls `p*, q_1, q_2 ∈ L_0` für `E* = diag_3` — hergeleitet (Prosa)

**Satz 14 (Ausschluss von `N_2 = 3`, `E* = diag_3`, `p*, q_1, q_2` kollinear — beide Lagen von `q_3`) — hergeleitet (Prosa).**
*Über keinem Körper `F` der Charakteristik `2` existiert eine Konfiguration im Restzweig `(R1)–(R9)` mit `N_2 = 3`, `E*` vom Typ `diag_3` und kollinearen Punkten `p*, q_1, q_2` — weder für `q_3 ∉ P_1` (`|S| = 11`) noch für `q_3 ∈ P_1` (`|S| = 10`).*

*Herleitung.* Wähle projektive `diag_3`-Koordinaten `P' = (Z', X', Y')ᵀ` mit `q_1 = [1:0:0]`, `q_2 = [0:1:0]`, `q_3 = [0:0:1]`, `L_0 = {Y' = 0}`, `p* = [1:1:0]`, `E'* = diag(0, 1, μ)` (`μ ∈ F_bar \ {0, 1}`) und `Q'* = ((μ + 1) X' Y', μ Y' Z', X' Z')ᵀ`, `I_2* = span{X' Y', Y' Z', X' Z'}`. Die Ferngerade hat Gleichung `L_∞ = α Z' + β X' + γ Y'` mit `α, β ≠ 0` und `α ≠ β` (da `q_1, q_2, p*` affin sind); setze `c_3 := γ` falls `γ ≠ 0` und `c_3 := 1` falls `γ = 0`. Dann bildet `{ℓ_1, ℓ_2, ℓ_3} := {α Z'/L_∞, β X'/L_∞, c_3 Y'/L_∞}` eine Basis von `P_1(F_bar)` mit `ℓ_1(q_2) = ℓ_2(q_1) = ℓ_3(q_1) = ℓ_3(q_2) = ℓ_3(p*) = 0`.

Nach §1.1 gilt **`P_1 ∩ {Y' = 0} = ∅`**, sodass `S := P_1 \ Z(E*) ⊆ {Y' ≠ 0}` Größe **`|S| = 11`** (falls `q_3 ∉ P_1`) bzw. **`|S| = 10`** (falls `q_3 ∈ P_1`) hat. Für eine Basis `{w*, v^{(1)}, v^{(2)}}` von `U_0` mit `v^{(2)}|_{p*} = 0` und `v_k := ℓ_k(A) v^{(2)}`, `w_k := ℓ_k(A) v^{(1)}` gilt nach §1.1:
```text
C_{v_1} = Y' M_1,     C_{v_2} = Y' M_2,     C_{v_3} = Y' Q_3,     C_{w_3} = Y' Q̃_3,
```
mit linear unabhängigen `Q_3, Q̃_3 ∈ I_2*` sowie Quadriken `M_1, M_2` mit `M_1(q_2) = M_1(q_3) = 0` (da `v_1|_{q_2} = 0 ⇒ mult_{q_2}(C_{v_1}) ≥ 2` und `C_{v_1}(q_3) = 0`) und `M_2(q_1) = M_2(q_3) = 0`. Ferner gilt `mult_{q_2}(C_{w_1}) ≥ 2` und `mult_{q_1}(C_{w_2}) ≥ 2`.

Auf **jedem** Punkt `P ∈ S` (`Y'(P) ≠ 0`) verschwinden daher nach Kürzen von `Y'` bzw. `Y'²` die vier homogenen **Grad-5-Polynome**:
```text
M̃_1 := Y' M_2 Q̃_3 + Q_3 C_{w_2}     (mults bei (q_1, q_2, q_3): ≥ (3, 2, 2)),
M̃_2 := Y' M_1 Q̃_3 + Q_3 C_{w_1}     (mults bei (q_1, q_2, q_3): ≥ (2, 3, 2)),
Φ̂_2 := c_3 Y' M_1² + α Z' Q_3²      (mults bei (q_1, q_2, q_3): ≥ (1, 3, 2);  ∂_{X'} Φ̂_2 = 0),
Φ̂_3 := c_3 Y' M_2² + β X' Q_3²      (mults bei (q_1, q_2, q_3): ≥ (3, 1, 2);  ∂_{Z'} Φ̂_3 = 0).
```
Wegen `∂_{Z'} Φ̂_2 = α Q_3² ≠ 0` und `∂_{X'} Φ̂_3 = β Q_3² ≠ 0` gilt `Φ̂_2, Φ̂_3 ≢ 0`. Ebenso verschwinden `Φ̃_2^{(1)} := c_3 C_{w_1}² + α Z' Y' Q̃_3²` (Grad `6`, `mult_{q_2} ≥ 4`, `∂_{X'} Φ̃_2^{(1)} = 0`) und `Φ̃_3^{(1)} := c_3 C_{w_2}² + β X' Y' Q̃_3²` (Grad `6`, `mult_{q_1} ≥ 4`, `∂_{Z'} Φ̃_3^{(1)} = 0`) auf ganz `S`.

---

### 2.1 Schritt 1: Ausschluss von `c_1 M̃_1 + c_2 M̃_2 ≡ 0` — hergeleitet (Prosa)

Angenommen, `c_1 M̃_1 + c_2 M̃_2 ≡ 0` für ein `(c_1, c_2) ≠ (0, 0)`. Nach Satz 9 sind `M̃_1, M̃_2` nicht beide identisch null, und nach Hilfssatz 14b hat `D := gcd(Q_3, Q̃_3)` Grad `1`. Da `Q_3, Q̃_3 ∈ I_2* = span{X' Y', Y' Z', X' Z'}` linear unabhängig sind, gilt notwendig `D ∈ {Y', Z', X'}`. Schreibe `Q_3 = D L_3`, `Q̃_3 = D L̃_3` (`L_3, L̃_3` linear unabhängig), `ℓ := c_2 ℓ_1 + c_1 ℓ_2 = L / L_∞` (`L = c_2 α Z' + c_1 β X'`), `C_v = C_{ℓ(A) v^{(2)}} = L_3 P` und `C_w = C_{ℓ(A) v^{(1)}} = L̃_3 P` (`deg P = 2`). Aus `c_3 Y' C_v² = L C_{v_3}²` und `c_3 Y' C_w² = L C_{w_3}²` folgen `L_3² K = L̃_3² K = 0` auf `S` mit `K := c_3 P² + L Y' D²` (Grad `4`, `K ≢ 0` da `L` und `Y'` linear unabhängig sind). Da `V(L_3, L̃_3) ∈ {q_1, q_2, q_3}` außerhalb `S` liegt, verschwindet `K` auf ganz `S`. Zudem teilt `Y'` das Produkt `C_v = L_3 P`.

1. **Fall `D = Y'` (`L_3, L̃_3 ∈ F_bar[Z', X']_1`):** Hier teilt `Y'` nicht `L_3`, also `P = Y' L_P` (`deg L_P = 1`), und `K = Y'² (c_3 L_P² + L Y')` liefert den Kegelschnitt `K_2 := c_3 L_P² + L Y' = 0` durch ganz `S`. Da `Y' ∣ Q_3`, hat `Φ̌_2 := Φ̂_2 / Y' = c_3 M_1² + α Z' Y' L_3²` Grad `4` (mit `∂_{X'} Φ̌_2 = 0`), ebenso `Φ̌_3 := Φ̂_3 / Y'` Grad `4` (mit `∂_{Z'} Φ̌_3 = 0`).
   - Ist `K_2` irreduzibel, so teilt `K_2` nicht `Φ̌_2` (bei `∂_{X'} K_2 ≠ 0`, sonst `L ∥ Z'` und `∂_{Z'} K_2 ≠ 0 ⇒ K_2 ∤ Φ̌_3`), also `|S| ≤ 2 · 4 = 8 < 10`, Widerspruch.
   - Ist `K_2` reduzibel (`K_2 = Y' · (…)` oder `K_2 = L · (c_3 c² L + Y')`), so trägt `Y' = 0` null Punkte von `S`, und jede der höchstens zwei Geraden `≠ Y'` trägt höchstens `4` Punkte (via `Φ̌_2` bzw. `Φ̌_3`), also `|S| ≤ 4 + 4 = 8 < 10`, Widerspruch.

2. **Fall `D = Z'` (und symmetrisch `D = X'`):** Hier liegen `L_3, L̃_3 ∈ F_bar[X', Y']_1`, und `Z'` teilt sowohl `M̃_1` als auch `M̃_2`, sodass für ein `i ∈ {1, 2}` das nichtnullige Grad-4-Polynom `N := M̃_i / Z'` mindestens die Vielfachheiten `(3, 1, 1)` (bei `i = 1`) bzw. `(2, 2, 1)` (bei `i = 2`) in `(q_1, q_2, q_3)` besitzt.
   - *Unterfall `Y' ∣ P` (`P = Y' L_P`):* Da `C_v = L_3 Y' L_P` und `C_w = L̃_3 Y' L_P` in `q_3 = [0:0:1]` verschwinden und `L_3, L̃_3` nicht beide in `q_3` verschwinden, gilt `L_P(q_3) = 0`, also `L_P ∈ F_bar[Z', X']_1`. Dann hat `K_3 := K / Y' = c_3 Y' L_P(Z', X')² + L(Z', X') Z'²` Grad `3` mit `mult_{q_3}(K_3) ≥ 2` und `mult_{q_2}(K_3) ≥ 1`.
     - Teilt `K_3` nicht `N`, und ist `K_3` irreduzibel: Bézout gibt `|S| ≤ 3 · 4 − (2 · 1 + 1 · 1) = 9 < 10`, Widerspruch.
     - Ist `K_3` reduzibel (`Z' ∣ L_P` oder `L_P ∣ L`): bei `Z' ∣ L_P` ist `K_3 = Z'² (c_3 a² Y' + L)` (`≤ 2` Punkte auf `Z'`, siehe Schritt 2, und `≤ 5` auf `c_3 a² Y' + L` via `Φ̂_2`, Summe `≤ 7 < 10`); bei `L = a L_P` ist `K_3 = L_P (c_3 Y' L_P + a Z'²)` (`≤ 5 − 2 = 3` Punkte auf `L_P` via `Φ̂_2`, und `≤ 2 · 4 − 2 = 6` auf dem Kegelschnitt via `N`, Summe `≤ 9 < 10`).
     - Ist `K_3` irreduzibel und teilt `N`, so gilt `N = K_3 · L'` mit einer Linearform `L'`. Da `mult_{q_1}(K_3) ≤ 1` (sonst zerfiele die Kubik `K_3` mit Doppelpunkt `q_3`), scheidet `i = 1` (`mult_{q_1}(N) ≥ 3`) sofort aus; bei `i = 2` (`mult_{q_1}(N) ≥ 2`, `mult_{q_2}(N) ≥ 2`) muss `L' = Y'` gelten und zudem `q_1 ∈ K_3` liegen. Dann liefert Bézout von `K_3` mit `Φ̂_3` (`deg 5`, `mults ≥ (3, 1, 2)`): `|S| ≤ 3 · 5 − (1 · 3 + 1 · 1 + 2 · 2) = 7 < 10`, Widerspruch.
   - *Unterfall `Y' ∣ L_3` (`L_3 = Y'`, also `Q_3 = Y' Z'`):* Dann teilt `Y'` sowohl `Φ̂_2` als auch `Φ̂_3`, sodass `Φ̌_2 := c_3 M_1² + α Z'³ Y'` und `Φ̌_3 := c_3 M_2² + β X' Y' Z'²` beide Grad `4` haben (mit Vielfachheiten `≥ (1, 2, 2)` bzw. `≥ (2, 1, 2)` in `(q_1, q_2, q_3)`). Sind sie teilerfremd, liefert Bézout `|S| ≤ 4 · 4 − (1 · 2 + 2 · 1 + 2 · 2) = 8 < 10`. Da `∂_{X'} Φ̌_2 = 0` und `∂_{Z'} Φ̌_3 = 0`, kann ein gemeinsamer Teiler nur `Z'` (`≤ 2` Punkte, und `Z' ∣ M_1 ⇒ Φ̌_2 / Z'²` hat Grad `2`, also `|S| ≤ 2 + 2 · 4 − 2 = 8 < 10`) oder `Y'` (`0` Punkte) sein. Widerspruch.

Damit sind `M̃_1` und `M̃_2` linear unabhängig, und `G := gcd(M̃_1, M̃_2)` hat Grad `d ∈ {0, 1, 2, 3, 4}`. Schreibe `M̃_1 = G A`, `M̃_2 = G B` mit `gcd(A, B) = 1` und `deg A = deg B = 5 − d`.

---

### 2.2 Schritt 2: Klassifikation aller irreduziblen Teiler von `Φ̂_2, Φ̂_3` und scharfe Schranken — hergeleitet (Prosa)

Sei `F ≠ Y'` ein irreduzibler Teiler von `Φ̂_2 = c_3 Y' M_1² + α Z' Q_3²` (wegen `∂_{X'} Φ̂_2 = 0`, `∂_{Z'} Φ̂_2 = α Q_3²`):
- Ist `∂_{X'} F = 0`, so ist `F = a Z' + b Y'` (`a ≠ 0`), also entweder `F = Z'` oder eine Gerade `L_{q_2} = Z' + s Y'` (`s ≠ 0`) durch `q_2`.
- Ist `∂_{X'} F ≠ 0`, so gilt `F² ∣ Φ̂_2`, also `F ∣ ∂_{Z'} Φ̂_2 = α Q_3²`, mithin `F ∣ Q_3`, sodass `F` gleich `X'`, eine Gerade `L_{q_1} = X' + t Y'` (`t ≠ 0`) durch `q_1` oder `Q_3` (irreduzibel) ist.

Symmetrisch liefert `Φ̂_3` (`∂_{Z'} Φ̂_3 = 0`) genau dieselbe vollständige Liste `{Z', X', L_{q_2}, L_{q_1}, Q_3}`. Für jeden dieser Faktoren gelten folgende scharfe Schranken an `|S ∩ {F = 0}|`:

1. **Koordinatenseiten `Z' = 0` und `X' = 0`:** Auf `Z' = 0` (`X' Y' ≠ 0`) gilt `C_w(0, X', Y') = (μ + 1) X' Y' (e'_{01} X' + e'_{02} Y')`, wobei `e'_{01}(v_3) = e'_{01}(w_3) = 0`. Aus `(E3)` (`c_3 Y' C_{v_2}² = β X' C_{v_3}²`) folgt auf `Z' = 0` die quadratische Gleichung `c_3 e'_{01}(v_2)² X'² + β e'_{02}(v_3)² X' Y' + c_3 e'_{02}(v_2)² Y'² = 0` (und analog für `w_2, w_3`). Verschwinden alle sechs Koeffizienten, so erzwingt `(E2)` auch `C_{v_1} = C_{w_1} = 0` auf `S ∩ {Z' = 0}`, also `H_7|_{S ∩ {Z'=0}} = 0` im Widerspruch zu Satz 8(3). Daher gilt **`|S ∩ {Z' = 0}| ≤ 2`**, und wegen `mult_{q_2}(Φ̂_2) + mult_{q_3}(Φ̂_2) ≥ 3 + 2 = 5 = deg Φ̂_2` impliziert `|S ∩ {Z' = 0}| ≥ 1` zwingend **`Z' ∣ Φ̂_2`**. Symmetrisch gilt **`|S ∩ {X' = 0}| ≤ 2`**, und `|S ∩ {X' = 0}| ≥ 1` impliziert **`X' ∣ Φ̂_3`**.

2. **Irreduzibles `Q_3`:** Wäre `Q_3 ∣ Φ̂_2` und `Q_3 ∣ Φ̂_3`, so folgten (wegen `∂_{X'} Q_3, ∂_{Z'} Q_3 ≠ 0`) `Q_3 ∣ M_1` und `Q_3 ∣ M_2`, also `Q_3 ∣ C_{v_1}, C_{v_2}, C_{v_3}` und damit `h_{Q_3}, A_1² h_{Q_3}, A_2² h_{Q_3} ∈ H_7 = ker λ ⇒ r_λ ≤ 2`, Widerspruch zu Satz 8. Also teilt `Q_3` o. B. d. A. nicht `Φ̂_3`; auf `Q_3 = 0` reduziert sich `Φ̂_3 = 0` auf `M_2 = 0` (`deg M_2 = 2`, `M_2(q_1) = M_2(q_3) = 0`), also **`|S ∩ {Q_3 = 0}| ≤ 2 · 2 − 2 = 2`**.

3. **Gerade `L = Z' + s Y'` (`s ≠ 0`) durch `q_2` mit `L ∣ G` (und symmetrisch `L = X' + t Y'` durch `q_1`):**
   Teilt `L` nicht `Φ̂_2`, so gibt Bézout `|S ∩ L| ≤ 5 − 3 = 2`; teilt `L` nicht `Φ̃_2^{(1)}`, so gibt Bézout `|S ∩ L| ≤ 6 − 4 = 2`. Sei nun `L ∣ Φ̂_2` und `L ∣ Φ̃_2^{(1)}`. Auf `L` (`Z' = s Y'`, `Y' = 1`, `x := X' / Y'`) haben `Q_3(s, x, 1), Q̃_3(s, x, 1)` Grad `≤ 1` und `M_2(s, x, 1), C_{w_2}(s, x, 1)` Grad `≤ 2` (da `[X'³] C_{w_2} = 0`), und `L ∣ M̃_1` liefert die Identität `M_2(s, x, 1) Q̃_3(s, x, 1) = Q_3(s, x, 1) C_{w_2}(s, x, 1)` in `F_bar[x]`.
   - *Fall (a): `Q_3(s, x, 1)` und `Q̃_3(s, x, 1)` sind in `F_bar[x]` teilerfremd.* Dann existiert `a x + b` mit `M_2(s, x, 1) = (a x + b) Q_3(s, x, 1)` und `C_{w_2}(s, x, 1) = (a x + b) Q̃_3(s, x, 1)`. Einsetzen in `Φ̂_3|_L = 0` und `Φ̃_3^{(1)}|_L = 0` ergibt `Q_3² (c_3 (a x + b)² + β x) = Q̃_3² (c_3 (a x + b)² + β x) = 0`, also für jeden Punkt in `S ∩ L` die nichtnullige Quadrik `c_3 a² x² + β x + c_3 b² = 0` (`β ≠ 0`), mithin **`|S ∩ L| ≤ 2`**.
   - *Fall (b): `Q_3(s, x, 1)` und `Q̃_3(s, x, 1)` sind in `F_bar[x]` proportional.* Dann existiert `0 ≠ v_0 ∈ span{v^{(1)}, v^{(2)}}` mit `Q_0 := C_{v_0, 3} / Y' = c X' L` (`c ≠ 0`). Da `L ∣ Φ̂_2` und `L ∣ Φ̃_2^{(1)}`, teilt `L` auch `Φ̃_2^{(v_0)} = c_3 C_{v_0, 1}² + α Z' Y' Q_0²`, also `L ∣ C_{v_0, 1}`. Teilt `L` nicht `C_{v_0, 2}`, so gibt `Φ̃_3^{(v_0)}|_L = c_3 C_{v_0, 2}(s, x, 1)² = 0` sofort **`|S ∩ L| ≤ 2`**. Teilt `L` auch `C_{v_0, 2}`, so teilt `L` alle drei Kubiken von `v_0`:
     - Aus `mult_{q_2}(C_{v_0, 1}) ≥ 2` und `C_{v_0, 1}(q_1) = C_{v_0, 1}(q_3) = 0` folgt `C_{v_0, 1} = L P_1` mit `P_1 = u X' Y' + v Y' Z' + w X' Z' ∈ I_2*`.
     - Aus `mult_{q_1}(C_{v_0, 2}) ≥ 2` und `C_{v_0, 2}(q_3) = 0` (`q_1, q_3 ∉ L`) folgt `C_{v_0, 2} = L X' (a X' + b Y')`.
     - Dann lautet `Φ̃_3^{(v_0)} / (L² X'²) = c_3 (a X' + b Y')² + β c² X' Y' = 0` auf `S \ ({L = 0} ∪ {X' = 0})`. Diese nichtnullige Quadrik in `(X', Y')` zerfällt in höchstens `2` Geraden `Y' = t_j X'` (`t_j ≠ 0`); auf jeder solchen Geraden hat `Φ̃_2^{(v_0)} / (L² X'²) = c_3 (u_j Z' + v_j X')² + α c² t_j Z' X' = 0` (`α c² t_j ≠ 0`) höchstens `2` Lösungen, also `|S \ ({L = 0} ∪ {X' = 0})| ≤ 4`. Zudem trägt `{X' = 0}` höchstens `2` Punkte und `{L = 0}` höchstens `4` Punkte (über `Φ̂_3|_L` bzw. `Φ̃_3^{(1)}|_L`, da nicht beide `Q_3, Q̃_3` durch `L` teilbar sind).
       - **Bei `q_3 ∉ P_1` (`|S| = 11`):** Sofort `|S| ≤ 4 + 2 + 4 = 10 < 11`, Widerspruch!
       - **Bei `q_3 ∈ P_1` (`|S| = 10`):** Die 1-dim Faserbedingung `v_0,2|_{q_3} = ν_0 d'_{02} + ν_1 d'_{12} = 0` (`(ν_0, ν_1) ≠ (0, 0)`) lautet wegen `[X' Y'²] C_{v_0, 2} = s b = (μ + 1) e'_{02}` und `[Y'² Z'] C_{v_0, 2} = 0 = μ e'_{12}` genau `ν_0 (s b / (μ + 1))² = 0`, also `b = 0` oder `ν_0 = 0`.
         - Bei `b = 0` spaltet `c_3 a² X'² + β c² X' Y'` den Faktor `X'` ab und liefert außerhalb `X' = 0` nur noch **eine** Gerade, also `|S| ≤ 2 + 2 + 4 = 8 < 10`, Widerspruch!
         - Bei `ν_0 = 0` (`ν_1 ≠ 0`) erzwingt `v_0,1|_{q_3} = 0` entsprechend `e'_{12}(v_0, 1) = s v / μ = 0`, also `v = 0` und `X' ∣ P_1`. Dann teilt `Q_0 = c X' L ∈ I_2*` alle drei Kubiken von `v_0`, was `r_λ ≤ 2` im Widerspruch zu Satz 8 ergibt!

Damit gilt in allen verbleibenden Fällen **`|S ∩ L| ≤ 2`** für jede Gerade `L ∈ {L_{q_2}, L_{q_1}}` mit `L ∣ G`.

---

### 2.3 Schritt 3: Elementare Grad- und Vielfachheitsungleichung für `d ∈ {0, 1, 2, 3, 4}` — hergeleitet (Prosa)

Zerlege `G = G_0 · G_{bad}` (`deg G = d = d_0 + d_b`), wobei `G_0` zu `Φ̂_2` und `Φ̂_3` teilerfremd ist und jeder irreduzible Faktor `F` von `G_{bad}` in `{Y', Z', X', L_{q_2}, L_{q_1}, Q_3}` liegt. Bezeichne `m_i(H) := mult_{q_i}(H)` (`i = 1, 2, 3`) und `m_i := m_i(G)`. Setze `ε_Z := 1` falls `Z' ∣ G` und `|S ∩ {Z' = 0}| ≥ 1` (sonst `0`), analog `ε_X`.

Für `G_0` gibt Bézout mit `Φ̂_2` (`mults ≥ (1, 3, 2)`) und `Φ̂_3` (`mults ≥ (3, 1, 2)`):
```text
|S ∩ {G_0 = 0}| ≤ min(5 d_0 − m_1(G_0) − 3 m_2(G_0) − 2 m_3(G_0),
                      5 d_0 − 3 m_1(G_0) − m_2(G_0) − 2 m_3(G_0))
                ≤ 5 d_0 − 2 m_1(G_0) − 2 m_2(G_0) − 2 m_3(G_0).
```
Für jeden irreduziblen Faktor `F` von `G_{bad}` prüft man dieselbe lineare Schranke `5 deg F − 2 m_1(F) − 2 m_2(F) − 2 m_3(F)` direkt anhand von Schritt 2:
- `Y'` (`m = (1, 1, 0)`): `0 ≤ 5 − 4 = 1`;
- `L_{q_2}` (`(0, 1, 0)`) und `L_{q_1}` (`(1, 0, 0)`): `2 ≤ 5 − 2 = 3`;
- `Q_3` irreduzibel (`(1, 1, 1)`): `2 ≤ 10 − 6 = 4`;
- `Z'` (`(0, 1, 1)`) und `X'` (`(1, 0, 1)`): `2 ≤ (5 − 4) + 1 = 2` (höchstens einmaliger Überschuss `+1` für `Z'` und `+1` für `X'`; wiederholte Faktoren tragen `0 ≤ 1` bei).

Addition über `G_0` und alle Faktoren von `G_{bad}` liefert
```text
|S ∩ {G = 0}| ≤ 5 d − 2 m_1 − 2 m_2 − 2 m_3 + ε_X + ε_Z.
```
Andererseits gibt Bézout für die teilerfremden Faktoren `A, B` vom Grad `5 − d`:
```text
|S \ {G = 0}| ≤ (5 − d)² − f_1(m_1) − f_2(m_2) − f_3(m_3),
```
mit `f_1(m) = f_2(m) := max(0, 3 − m) max(0, 2 − m)` und `f_3(m) := max(0, 2 − m)²`. Elementares Nachrechnen liefert für alle `m ≥ 0`:
- `2 m + f_1(m) ≥ 4` (gleich `6` bei `m = 0`, gleich `4` bei `m ∈ {1, 2}`, `≥ 6` bei `m ≥ 3`),
- `2 m + f_3(m) ≥ 3` (gleich `4` bei `m = 0`, gleich `3` bei `m = 1`, gleich `4` bei `m = 2`, `≥ 6` bei `m ≥ 3`).

Summieren beider Schranken ergibt die Grundungleichung
```text
|S| ≤ 25 − 5 d + d² − (2 m_1 + f_1(m_1)) − (2 m_2 + f_2(m_2)) − (2 m_3 + f_3(m_3)) + ε_X + ε_Z
    ≤ 14 − 5 d + d² + ε_X + ε_Z.
```
Wir prüfen alle fünf Werte `d ∈ {0, 1, 2, 3, 4}`:

- **`d = 0`:** `m_1 = m_2 = m_3 = 0`, `ε_X = ε_Z = 0`, also `|S| ≤ 25 − (6 + 6 + 4) = 9 < 10`.
- **`d = 1`:** Eine Gerade trifft höchstens zwei der drei nicht kollinearen Punkte `q_1, q_2, q_3`, also verschwindet mindestens ein `m_i`:
  - `m_1 = 0`: `2 m_1 + f_1(0) = 6` (`+2` Reserve) und `ε_X = 0`, also `|S| ≤ (14 − 5 + 1) − 2 + ε_Z ≤ 9 < 10`.
  - `m_2 = 0`: symmetrisch `|S| ≤ 9 < 10`.
  - `m_3 = 0`: dann `G = Y'`, also `ε_X = ε_Z = 0`, `2 m_3 + f_3(0) = 4` und `on(Y') = 0` (`+1` weitere Reserve), mithin `|S| ≤ 10 − 1 − 1 = 8 < 10`.
- **`d = 2`:** `14 − 10 + 4 = 8`. Bei `ε_X + ε_Z ≤ 1` gilt `|S| ≤ 9 < 10`; bei `ε_X = ε_Z = 1` ist `G = X' Z'`, also `m_3 = 2` (`2 m_3 + f_3(2) = 4`, `+1` Reserve), mithin `|S| ≤ 8 − 1 + 2 = 9 < 10`.
- **`d = 3`:** `14 − 15 + 9 = 8`. Bei `ε_X + ε_Z ≤ 1` gilt `|S| ≤ 9 < 10`; bei `ε_X = ε_Z = 1` gilt `X' Z' ∣ G ⇒ m_3 ≥ 2` (`+1` Reserve), also `|S| ≤ 8 − 1 + 2 = 9 < 10`.
- **`d = 4`:** Da `deg A = deg B = 1` gilt, erzwingen `mult_{q_i}(A), mult_{q_i}(B) ≤ 1` sofort **`m_1 ≥ 2`, `m_2 ≥ 2`, `m_3 ≥ 1`**.
  - *Fall `ε_X = ε_Z = 0`:* Die Grundungleichung gibt `|S| ≤ 14 − 20 + 16 = 10` — für `q_3 ∉ P_1` (`|S| = 11`) bereits ein Widerspruch! Bei `q_3 ∈ P_1` (`|S| = 10`) erfordert Gleichheit `10` zwingend `m_1 = m_2 = 2`, `m_3 = 1` und `G = G_0` (jeder Faktor aus `G_{bad}` hat mindestens Reserve `1`). Aus `mult_{q_1}(M̃_1) ≥ 3`, `mult_{q_2}(M̃_2) ≥ 3` und `mult_{q_3}(M̃_1), mult_{q_3}(M̃_2) ≥ 2` folgen dann `A = X'` und `B = Z'`, also `M̃_1 = X' G_0` und `M̃_2 = Z' G_0`. Bei `q_3 ∈ P_1` verschwinden `v_1, v_2, w_1, w_2` in `q_3`, sodass `L_ν := (μ + 1) √ν_1 X' + μ √ν_0 Z'` die führenden Quadriken von `M̃_1` und `M̃_2` in `q_3` teilt. Wegen `gcd(X', Z') = 1` ist die Tangente `T_{q_3}(G_0)` daher gleich `L_ν`. In `q_3` hat `Φ̂_2 = c_3 Y' M_1² + α Z' Q_3²` entweder Multiplizität `2` mit Tangentialkegel `L_ν²` (falls `s_1 ≠ 0`) oder Multiplizität `≥ 3` (falls `s_1 = 0`). In beiden Fällen gilt `I(q_3; G_0, Φ̂_2) ≥ 3` (statt `2`), was `|S| ≤ 20 − (2 + 6 + 3) = 9 < 10` liefert — Widerspruch!
  - *Fall `ε_Z = 1, ε_X = 0` (symmetrisch `ε_X = 1, ε_Z = 0`):* Nach Schritt 2 teilt `Z'` das Polynom `Φ̂_2`, sodass `Φ̌_2 := Φ̂_2 / Z'` Grad `4` mit Vielfachheiten `≥ (1, 2, 1)` hat. Schreibe `G = Z' G'` (`deg G' = 3`, `m_1(G') = m_1 ≥ 2`, `m_2(G') = m_2 − 1 ≥ 1`, `m_3(G') = m_3 − 1 ≥ 0`). Jeder irreduzible Faktor `F` von `G'` (teilerfremd oder aus `{Y', Z', L_{q_2}, L_{q_1}, Q_3}`, sowie `X'` mit `on = 0`) erfüllt sowohl `on(F) ≤ 4 deg F − m_1(F) − 2 m_2(F) − m_3(F)` (aus `Φ̌_2`) als auch `on(F) ≤ 5 deg F − 3 m_1(F) − m_2(F) − 2 m_3(F)` (aus `Φ̂_3`), jeweils ohne Überschuss!
    - Ist `m_3 ≥ 2` (`m_3(G') ≥ 1`), liefert die `Φ̂_3`-Schranke `|S ∩ {G' = 0}| ≤ 15 − 3 · 2 − 1 · 1 − 2 · 1 = 6`, also `|S| ≤ 1 + 2 + 6 = 9 < 10`, Widerspruch!
    - Ist `m_3 = 1` (`off_G = 1 − f_3(1) = 0`), liefert die `Φ̌_2`-Schranke `|S ∩ {G' = 0}| ≤ 12 − 2 − 2 · 1 − 0 = 8`, also `|S| ≤ 0 + 2 + 8 = 10` — für `q_3 ∉ P_1` (`|S| = 11`) bereits ein Widerspruch! Bei `q_3 ∈ P_1` (`|S| = 10`) erzwingt Gleichheit `m_1 = m_2 = 2, m_3 = 1` (`G'(q_3) ≠ 0`), also wieder `A = X', B = Z'`, `M̃_2 = Z'² G'`. Da `L_ν` die führende Quadrik `G'(q_3) Z'²` von `M̃_2` in `q_3` teilt, gilt `L_ν ∥ Z'`, also `ν_1 = 0, ν_0 ≠ 0`. Dann erzwingt `v_2|_{q_3} = 0` genau `e'_{02}(v_2) = 0`, sodass `(E3)` auf `Z' = 0` zur **linearen** Gleichung `c_3 e'_{01}(v_2)² X' = β e'_{02}(v_3)² Y'` degeneriert: entweder `|S ∩ {Z' = 0}| ≤ 1` (also `|S| ≤ 0 + 1 + 8 = 9 < 10`), oder `e'_{01}(v_2) = e'_{02}(v_3) = 0 ⇒ Z' ∣ Q_3 ⇒ Z'² ∣ Φ̂_2` (dann hat `Φ̂_2 / Z'²` Grad `3` und `|S ∩ {G' = 0}| ≤ 5`, also `|S| ≤ 0 + 2 + 5 = 7 < 10`). Widerspruch!
  - *Fall `ε_X = ε_Z = 1`:* Hier teilt `Z'` das Polynom `Φ̂_2` (`Φ̌_2` vom Grad `4`, Vielfachheiten `≥ (1, 2, 1)`) und `X'` das Polynom `Φ̂_3`. Schreibe `G = X' Z' G''` (`deg G'' = 2`, `m_1(G'') = m_1 − 1 ≥ 1`, `m_2(G'') = m_2 − 1 ≥ 1`). Dieselbe `Φ̌_2`-Schranke gibt `|S ∩ {G'' = 0}| ≤ 8 − 1 − 2 = 5`, also `|S| ≤ 1 + 2 + 2 + 5 = 10` — für `q_3 ∉ P_1` (`|S| = 11`) bereits ein Widerspruch! Bei `q_3 ∈ P_1` (`|S| = 10`) folgen aus `Z' ∣ Φ̂_2` und `X' ∣ Φ̂_3` sofort `Z' ∣ M_1 = Z' L_1 + s_1 Y' L_ν` und `X' ∣ M_2 = X' L_2 + s_2 Y' L_ν`. Da `L_ν ≠ 0` nicht gleichzeitig durch `Z'` und `X'` teilbar ist, gilt `s_1 = 0` oder `s_2 = 0`. Ist `s_2 = 0` (symmetrisch `s_1 = 0`), so gilt `e'_{02}(v_2) = 0`, was wie oben auf `Z' = 0` entweder `|S ∩ {Z' = 0}| ≤ 1` (also `|S| ≤ 9 < 10`) oder `Z'² ∣ Φ̂_2` (`|S ∩ {G'' = 0}| ≤ 3`, also `|S| ≤ 8 < 10`) erzwingt. Widerspruch!

Damit ist Satz 14 für beide Lagen von `q_3` hergeleitet.

---

## 3. Ausschluss des kollinearen Falls `p*, q_1, q_2 ∈ L_0` für `E* = jordan_2+1` — hergeleitet (Prosa)

**Satz 15 (Ausschluss von `N_2 = 3`, `E* = jordan_2+1`, `p*, q_1, q_2` kollinear) — hergeleitet (Prosa).**
*Über keinem Körper `F` der Charakteristik `2` existiert eine Konfiguration im Restzweig `(R1)–(R9)` mit `N_2 = 3`, `E*` vom Typ `jordan_2+1` und kollinearen Punkten `p*, q_1, q_2`.*

*Herleitung.* Wähle projektive `jordan_2+1`-Koordinaten `P = (Z, X, Y)ᵀ` mit `E* P = (X, 0, Y)ᵀ`, `Q* = (X Y, X Y + Y Z, X²)ᵀ`, `I_2* = span{X Y, Y Z, X²}`, `Z(E*) = {q_1, q_2}` mit `q_1 = [1:0:0]`, `q_2 = [0:0:1]`, und `L_0 = {X = 0}`. Die Ferngerade hat Gleichung `L_∞ = α Z + β X + γ Y` mit `α, γ ≠ 0` (da `q_1, q_2` affin sind). Setze `{ℓ_1, ℓ_2, ℓ_3} := {α Z / L_∞, γ Y / L_∞, X / L_∞}` (`ℓ_1(q_2) = ℓ_2(q_1) = ℓ_3(q_1) = ℓ_3(q_2) = ℓ_3(p*) = 0`).

Nach §1.1 gilt `P_1 ∩ {X = 0} = ∅`, also `S = P_1 ⊆ {X ≠ 0}` mit **`|S| = 11`**, sowie für `v_k := ℓ_k(A) v^{(2)}`, `w_k := ℓ_k(A) v^{(1)}`:
```text
C_{v_1} = X M_1,     C_{v_2} = X M_2,     C_{v_3} = X Q_3,     C_{w_3} = X Q̃_3,
```
mit linear unabhängigen `Q_3, Q̃_3 ∈ I_2*`. Mit der gewichteten Ordnung `w_1(H) := w_{q_1}(H)` in `q_1 = [1:0:0]` (`Z = 1`, `w(X) = 1`, `w(Y) = 2`) und der gewöhnlichen Vielfachheit `m_2(H) := mult_{q_2}(H)` in `q_2 = [0:0:1]` (`Y = 1`) prüfen wir direkt:
- Für jedes `Q ∈ I_2* = span{X Y, Y Z, X²}` gilt `w_1(Q) ≥ 2` und `m_2(Q) ≥ 1`.
- Für jedes `C ∈ I_3*` (fehlende Monome `Z³, X Z², Y³`) gilt `w_1(C) ≥ 2` und `m_2(C) ≥ 1`.
- Aus `v_2|_{q_1} = w_2|_{q_1} = 0` (`e_{10} = e_{20} = 0`) folgt `C_w(1, X, Y) = (e_{00} + e_{01} X + e_{02} Y) X Y + (e_{11} X + e_{12} Y)(X Y + Y) + (e_{21} X + e_{22} Y) X²`, also `w_1(C_{v_2}) ≥ 3`, `w_1(C_{w_2}) ≥ 3` und `w_1(M_2) ≥ 2`.
- Aus `v_1|_{q_2} = w_1|_{q_2} = 0` (`e_{02} = e_{12} = 0`) folgt `m_2(C_{v_1}) ≥ 2`, `m_2(C_{w_1}) ≥ 2`, also `m_2(M_1) ≥ 1` (und `w_1(M_1) ≥ 1`).

Damit verschwinden auf ganz `S` (`X ≠ 0`) die vier homogenen **Grad-5-Polynome**:
```text
M̃_1 := X M_2 Q̃_3 + Q_3 C_{w_2}     (w_1 ≥ 5,  m_2 ≥ 2),
M̃_2 := X M_1 Q̃_3 + Q_3 C_{w_1}     (w_1 ≥ 4,  m_2 ≥ 3),
Φ̂_2 := X M_1² + α Z Q_3²           (w_1 ≥ 3,  m_2 ≥ 3;  ∂_Y Φ̂_2 = 0,  ∂_Z Φ̂_2 = α Q_3² ≠ 0),
Φ̂_3 := X M_2² + γ Y Q_3²           (w_1 ≥ 5,  m_2 ≥ 1;  ∂_Z Φ̂_3 = 0,  ∂_Y Φ̂_3 = γ Q_3² ≠ 0).
```

### 3.1 Schritt 1: Ausschluss von `c_1 M̃_1 + c_2 M̃_2 ≡ 0` — hergeleitet (Prosa)

Angenommen, `c_1 M̃_1 + c_2 M̃_2 ≡ 0` für ein `(c_1, c_2) ≠ (0, 0)`. Nach Satz 9 sind `M̃_1, M̃_2` nicht beide null, und nach Hilfssatz 14b hat `D := gcd(Q_3, Q̃_3)` Grad `1`. Die einzigen Linearformen, die zwei linear unabhängige Elemente aus `I_2* = span{X Y, Y Z, X²}` teilen, sind **`D = X`** und **`D = Y`**. Schreibe `Q_3 = D L_3`, `Q̃_3 = D L̃_3`, `ℓ = L / L_∞` (`L = c_2 α Z + c_1 γ Y`), `C_v = L_3 P`, `C_w = L̃_3 P` (`deg P = 2`), `K := P² + L X D² = 0` auf `S` (da `V(L_3, L̃_3) ∈ {q_1, q_2} ∩ S = ∅`). Zudem teilt `X` das Produkt `C_v = L_3 P`.

1. **Fall `D = X` (`L_3, L̃_3 ∈ F_bar[X, Y]_1`):**
   - *`X ∣ P` (`P = X L_P`):* Dann liefert `K / X² = L_P² + L X = 0` einen Kegelschnitt durch `S`, während `Φ̂_2 / X` und `Φ̂_3 / X` Grad `4` haben (`∂_Y = 0` bzw. `∂_Z = 0`), was wie in Satz 14 (Fall `D = Y'`) sofort `|S| ≤ 8 < 11` erzwingt.
   - *`X ∣ L_3` (`L_3 = X`, `Q_3 = X²`):* Dann teilen `X²` sowohl `M̃_1` als auch `M̃_2`, sodass ein nichtnulliges Grad-3-Polynom `N := M̃_i / X²` (`w_1(N) ≥ 2`) entsteht, während `Φ̌_3 := Φ̂_3 / X = M_2² + γ Y X³` Grad `4` (`w_1 ≥ 4`, `∂_Z = 0`) hat. Nach Hilfssatz 14a folgt `I(q_1; N, Φ̌_3) ≥ ⌈2 · 4 / 2⌉ = 4`, also bei Teilerfremdheit `|S| ≤ 3 · 4 − 4 = 8 < 11`; jeder gemeinsame Teiler `F ≠ X` von `N` und `Φ̌_3` ist eine Gerade `a Y + b X` durch `q_1` (`≤ 3` Punkte via `Φ̂_2 / X`), sodass `|S| ≤ 3 + 2 · 4 − 2 = 9 < 11`. Widerspruch.

2. **Fall `D = Y` (`L_3, L̃_3 ∈ F_bar[Z, X]_1`):**
   - *`X ∣ P` (`P = X L_P`):* Da `L_3, L̃_3` nicht beide `[Z] = 0` haben und `[X Z²] C_v = [X Z²] C_w = 0` (`I_3*`) gilt, folgt `[Z] L_P = 0`, also `L_P ∈ F_bar[X, Y]_1` (`w_1(L_P) ≥ 1`). Damit hat `K_3 := K / X = X L_P² + L Y²` Grad `3` und `w_1(K_3) ≥ 3`, während `N := M̃_i / Y` (`i ∈ {1, 2}` nichtnullig) Grad `4` und `w_1(N) ≥ 2` besitzt. Nach Hilfssatz 14a gilt `I(q_1; K_3, N) ≥ ⌈3 · 2 / 2⌉ = 3`, also `|S| ≤ 3 · 4 − 3 = 9 < 11` bei Teilerfremdheit; zerfällt `K_3` (`Y ∣ L_P`), so liefert `K_3 = Y² (a² X + L)` höchstens `2 + 4 = 6 < 11` Punkte; teilt ein irreduzibles `K_3` den Faktor `N`, so liefert Schnitt mit `Φ̂_2` (`deg 5`, `w_1 ≥ 3`): `|S| ≤ 3 · 5 − ⌈3 · 3 / 2⌉ = 10 < 11`. Widerspruch.
   - *`X ∣ L_3` (`L_3 = X`, `Q_3 = X Y`):* Dann teilt `X Y` sowohl `M̃_1` als auch `M̃_2` (da `Q̃_3 = Y L̃_3` und `X ∣ C_{v_1}, C_{v_2}`), sodass ein nichtnulliges Grad-3-Polynom `N := M̃_i / (X Y)` (`w_1(N) ≥ 1`) entsteht, während `Φ̌_3 := Φ̂_3 / X = M_2² + γ X Y³` Grad `4` und `w_1 ≥ 4` hat. Nach Hilfssatz 14a folgt `|S| ≤ 3 · 4 − ⌈1 · 4 / 2⌉ = 10 < 11` (und bei einem gemeinsamen Faktor `a Y + b X` höchstens `3 + 2 · 4 − 2 = 9 < 11`). Widerspruch.

Damit hat `G := gcd(M̃_1, M̃_2)` Grad `d ∈ {0, 1, 2, 3, 4}` (`M̃_1 = G A`, `M̃_2 = G B`, `gcd(A, B) = 1`).

### 3.2 Schritt 2: Klassifikation der Teiler von `Φ̂_2, Φ̂_3` und Grundungleichung — hergeleitet (Prosa)

Wegen `∂_Y Φ̂_2 = 0`, `∂_Z Φ̂_2 = α Q_3²` und `∂_Z Φ̂_3 = 0`, `∂_Y Φ̂_3 = γ Q_3²` liegen alle irreduziblen Faktoren `F ≠ X` von `Φ̂_2` oder `Φ̂_3` in der vollständigen Liste:
1. **`F = Y`** (`w_1 = 2, m_2 = 0`): Auf `Y = 0` (`X ≠ 0`) gilt `Q*(Z, X, 0) = (0, 0, X²)ᵀ`, `C_w(Z, X, 0) = X² (e_{20} Z + e_{21} X)` mit `e_{20}(v_2) = e_{20}(v_3) = 0`. Aus `(E3)` folgt `C_{v_2} = C_{w_2} = 0` auf `S ∩ {Y = 0}`, und `(E2)` (`X C_{v_1}² = α Z C_{v_3}²`) liefert `e_{20}(v_1)² Z² + α e_{21}(v_3)² Z X + e_{21}(v_1)² X² = 0` (analog für `v^{(1)}`). Nach Satz 8(3) folgt **`|S ∩ {Y = 0}| ≤ 2`**, und wegen `I(q_1; Y, Φ̂_3) ≥ ⌈2 · 5 / 2⌉ = 5 = deg Φ̂_3` impliziert `|S ∩ {Y = 0}| ≥ 1` zwingend **`Y ∣ Φ̂_3`**.
2. **`F = L_{q_2} = Z + s X`** (Gerade durch `q_2`, `w_1 = 0, m_2 = 1`): Teilt `L_{q_2}` nicht `Φ̂_2` oder nicht `Φ̃_2^{(1)}` (`deg 6, m_2 ≥ 4`), so gilt `|S ∩ L_{q_2}| ≤ 2`. Andernfalls liefert `L_{q_2} ∣ M̃_1` in der Variablen `y = Y / Z` auf `L_{q_2}` wie in Satz 14 entweder `|S ∩ L_{q_2}| ≤ 2` (teilerfremde `Q_3, Q̃_3` auf `L_{q_2}`) oder ein `0 ≠ v_0 ∈ span{v^{(1)}, v^{(2)}}` mit `Q_0 = c Y L_{q_2}` und `L_{q_2} ∣ C_{v_0, 1}, C_{v_0, 2}, C_{v_0, 3}`. Dann hat `P_2 := C_{v_0, 2} / L_{q_2}` Grad `2` und `w_1(P_2) ≥ 3`, also zwingend `P_2 = Y L_2(X, Y)` (die einzigen Grad-2-Monome mit `w_1 ≥ 3` sind `X Y` und `Y²`), und `P_1 := C_{v_0, 1} / L_{q_2}` liegt wegen `w_1 ≥ 2, P_1(q_2) = 0` in `I_2*`. Damit liefert `Φ̃_3^{(v_0)} / (L_{q_2}² Y²) = L_2(X, Y)² + γ c² X Y = 0` höchstens `2` Geraden `Y = t_j X` (`t_j ≠ 0`), jede mit höchstens `2` Punkten auf `Φ̃_2^{(v_0)} / (L_{q_2}² X²) = 0` (`≤ 4` Punkte außerhalb `L_{q_2} ∪ {Y = 0}`), plus `≤ 2` auf `{Y = 0}` und `≤ 4` auf `L_{q_2}` (via `Φ̂_3` bzw. `Φ̃_3^{(1)}`): insgesamt `|S| ≤ 4 + 2 + 4 = 10 < 11`, Widerspruch! Also gilt stets **`|S ∩ L_{q_2}| ≤ 2`**.
3. **`F = L_{q_1} = a Y + b X`** (`a b ≠ 0`, Gerade durch `q_1`, `w_1 = 1, m_2 = 0`): Da keine solche Gerade ein Element von `I_2* = span{X Y, Y Z, X²}` teilt, gilt `F ∤ Φ̂_2`, also nach Hilfssatz 14a **`|S ∩ L_{q_1}| ≤ 5 − ⌈3 · 1 / 2⌉ = 3`**.
4. **`F = Q_3` irreduzibel** (`deg = 2, w_1 = 2, m_2 = 1`): Wie in Satz 14 teilt `Q_3` nicht beide `Φ̂_2, Φ̂_3` (sonst `r_λ ≤ 2`); auf `Q_3 = 0` liefert `M_2 = 0` (`w_1 ≥ 2`) bzw. `M_1 = 0` (`w_1 ≥ 1, m_2 ≥ 1`) sofort **`|S ∩ {Q_3 = 0}| ≤ 2 · 2 − 2 = 2`**.

Für den zu `Φ̂_2, Φ̂_3` teilerfremden Anteil `G_0` (`deg d_0`) gibt Hilfssatz 14a:
```text
|S ∩ {G_0 = 0}| ≤ min(5 d_0 − ⌈3 w_1(G_0) / 2⌉ − 3 m_2(G_0),
                      5 d_0 − ⌈5 w_1(G_0) / 2⌉ − m_2(G_0))
                ≤ 5 d_0 − 2 w_1(G_0) − 2 m_2(G_0).
```
Für jeden Faktor aus `G_{bad}` prüft man `on(F) ≤ 5 deg F − 2 w_1(F) − 2 m_2(F)` direkt: `X`: `0 ≤ 1`; `L_{q_2}`: `2 ≤ 3`; `L_{q_1}`: `3 ≤ 3`; `Q_3`: `2 ≤ 4`; einzig `Y` (`w_1 = 2, m_2 = 0`) hat den einmaligen Überschuss `+1` (`2 ≤ 1 + 1`, markiert durch `ε_Y ∈ {0, 1}`). Mit `w_1 := w_1(G)`, `m_2 := m_2(G)`, `g_1(w_1) := 2 w_1 + ⌈max(0, 5 − w_1) max(0, 4 − w_1) / 2⌉ ≥ 7` und `g_2(m_2) := 2 m_2 + max(0, 2 − m_2) max(0, 3 − m_2) ≥ 4` folgt:
```text
|S| ≤ 25 − 5 d + d² − g_1(w_1) − g_2(m_2) + ε_Y ≤ 14 − 5 d + d² + ε_Y.
```
Prüfung aller `d ∈ {0, 1, 2, 3, 4}`:
- **`d = 0`:** `w_1 = m_2 = 0, ε_Y = 0 ⇒ |S| ≤ 25 − (10 + 6) = 9 < 11`.
- **`d = 1`:** Bei `ε_Y = 0` gilt `|S| ≤ 10 < 11`; bei `ε_Y = 1` ist `G = Y` (`w_1 = 2, m_2 = 0`), also `g_2(0) = 6` (`+2` Reserve) und `|S| ≤ 10 − 2 + 1 = 9 < 11`.
- **`d = 2` und `d = 3`:** `14 − 10 + 4 + 1 = 9 < 11` bzw. `14 − 15 + 9 + 1 = 9 < 11`.
- **`d = 4`:** Bei `ε_Y = 0` gilt `|S| ≤ 14 − 20 + 16 = 10 < 11`. Bei `ε_Y = 1` gilt `Y ∣ G` und `Y ∣ Φ̂_3`; schreibe `G = Y G'` (`deg G' = 3`, `w_1(G') = w_1 − 2`, `m_2(G') = m_2`) und `Φ̌_3 := Φ̂_3 / Y` (Grad `4`, `w_1 ≥ 3`, `m_2 ≥ 1`). Jeder Faktor `F` von `G'` erfüllt das Mittel aus `Φ̂_2` und `Φ̌_3`:
  `on(F) ≤ (9/2) deg F − (3/2) w_1(F) − 2 m_2(F)`
  ohne Überschuss (`X`: `0 ≤ 1`; `Y` wiederholt: `0 ≤ 1.5`; `L_{q_2}`: `2 ≤ 2.5`; `L_{q_1}`: `3 ≤ 3`; `Q_3`: `2 ≤ 4`). Wegen `deg A = deg B = 1` gilt `m_2 ≥ 2` und `w_1 ≥ 3` (da für Linearformen `w_1(A) ≤ 2`). Damit folgt:
  - für `w_1 = 3`: `off_G = 1 − ⌈2 · 1 / 2⌉ = 0` und `|S ∩ {G' = 0}| ≤ ⌊13.5 − 1.5 − 4⌋ = 8`, also `|S| ≤ 0 + 2 + 8 = 10 < 11`;
  - für `w_1 ≥ 4`: `off_G ≤ 1` und `|S ∩ {G' = 0}| ≤ ⌊13.5 − 3 − 4⌋ = 6`, also `|S| ≤ 1 + 2 + 6 = 9 < 11`.

In allen Fällen ergibt sich ein Widerspruch zu `|S| = 11`, was Satz 15 herleitet.

---

## 4. Nicht-kollinearer Fall `p* ∉ L_{12}` bei `N_2 = 3` — offen

Nach den Sätzen 14 und 15 verbleibt bei `N_2 = 3` nur noch der Fall, dass `p*, q_1, q_2` ein Dreieck bilden (`p* ∉ L_{12}`). Die Grad-5-Minoren-Technik schließt auch hier den Hauptfall und alle zu `Φ̃_2, Φ̃_3` teilerfremden Faktorisierungen aus (§4.1), lässt aber schmale entartete Zweige offen (§4.2).

### 4.1 Teilausschlüsse über die Grad-5-Minoren `M̃_1, M̃_2` — hergeleitet (Prosa)

**Satz 16 (Teilausschlüsse im nicht-kollinearen Fall von `N_2 = 3`) — hergeleitet (Prosa).**
*Sei `N_2 = 3` mit `p* ∉ L_{12}` (`E* ∈ {diag_3, jordan_2+1}`). Mit denselben Koordinaten wie in §§2–3 (`L_{12} = {Y' = 0}` für `diag_3` bzw. `{X = 0}` für `jordan_2+1`) gelten über jedem Körper `F` der Charakteristik `2`:*
1. *Auf der Geraden `L_{12}` liegt höchstens ein Punkt von `S`: **`|S ∩ L_{12}| ≤ 1`**. Für `S' := S \ L_{12}` gilt daher `|S'| ≥ 9` (`diag_3`, `q_3 ∈ P_1`) bzw. `|S'| ≥ 10` (`diag_3`, `q_3 ∉ P_1`, sowie `jordan_2+1`).*
2. *Für `v_k = ℓ_k(A) v^{(2)}` (`v^{(2)}|_{p*} = 0`) und `w_k = ℓ_k(A) v^{(1)}` gelten `C_{v_3} = L_{12} Q_3` (`Q_3 ∈ I_2*`, `Q_3(p*) = 0`), `C_{w_3} = L_{12} Q̃_3` (`Q̃_3 ∈ I_2*` linear unabhängig von `Q_3`), und auf ganz `S'` verschwinden die Grad-5-Minoren `M̃_1 = C_{v_2} Q̃_3 + Q_3 C_{w_2}`, `M̃_2 = C_{v_1} Q̃_3 + Q_3 C_{w_1}` sowie die Grad-6-Polynome `Φ̃_2, Φ̃_3` (mit `M̃_1(p*) = M̃_2(p*) = 0` und `mult_{p*}(Φ̃_2), mult_{p*}(Φ̃_3) ≥ 2`).*
3. *Folgende Zweige sind ausgeschlossen:*
   - *(a) der teilerfremde Hauptfall **`gcd(M̃_1, M̃_2) = 1`** (`|S'| ≤ 8 < 9`),*
   - *(b) jeder gemeinsame Faktor `G = gcd(M̃_1, M̃_2)` vom Grad `d ∈ {1, 2, 3, 4}`, der zu **`Φ̃_2` und `Φ̃_3` teilerfremd** ist (`|S'| ≤ 8 < 9` für `diag_3`, `|S'| ≤ 9 < 10` für `jordan_2+1`),*
   - *(c) jede lineare Abhängigkeit `c_1 M̃_1 + c_2 M̃_2 ≡ 0` mit **`gcd(Q_3, Q̃_3) = 1`** (`r_λ ≤ 2`).*

*Herleitung.*
1. Für `diag_3` gilt auf `Y' = 0` (`Z' X' ≠ 0`): `C_{v_1} = √(v|_{q_1, h'_2}) X' Z'²`, `C_{v_2} = √(v|_{q_2, h'_2}) X'² Z'`, `C_{v_3} = 0` für jedes `v ∈ U_0`. Aus `(E1)` folgt `β v|_{q_1, h'_2} Z' + α v|_{q_2, h'_2} X' = 0`. Nach Satz 8(3) können nicht beide Koeffizienten für beide `v^{(1)}, v^{(2)}` verschwinden, falls `S ∩ {Y' = 0} ≠ ∅`, also `|S ∩ {Y' = 0}| ≤ 1`. Für `jordan_2+1` auf `X = 0` (`Z Y ≠ 0`) gilt analog `Q*(Z, 0, Y) = (0, Y Z, 0)ᵀ`, `C_{v_1} = √(v|_{q_1, h_1}) Y Z²`, `C_{v_2} = √(v|_{q_2, h_1}) Y² Z`, `C_{v_3} = 0`, und `(E1)` gibt `γ v|_{q_1, h_1} Z + α v|_{q_2, h_1} Y = 0`, also wieder `|S ∩ {X = 0}| ≤ 1`.
2. Aus `v_3|_{q_1} = v_3|_{q_2} = w_3|_{q_1} = w_3|_{q_2} = 0` folgen `C_{v_3} = L_{12} Q_3` und `C_{w_3} = L_{12} Q̃_3` mit `Q_3, Q̃_3 ∈ I_2*` direkt durch Einsetzen in `C_w = (E P) · Q*`. Für jedes `w = w_D ∈ W_even` mit `w|_{p*} = 0` gilt `D p*^{[2]} ∥ p*^{[2]}`, also `E p* ∥ p*` und `C_w(p*) = (E p*) · (p* × E* p*) = 0`; wegen `L_{12}(p*) ≠ 0` folgt `Q_3(p*) = 0`, mithin `M̃_1(p*) = M̃_2(p*) = 0` und `mult_{p*}(Φ̃_2), mult_{p*}(Φ̃_3) ≥ 2`.
3. - *Zu (a):* Bei `gcd(M̃_1, M̃_2) = 1` liefert Bézout (`deg = 5 × 5 = 25`):
     - für `diag_3`: `I(q_1) ≥ 6`, `I(q_2) ≥ 6`, `I(q_3) ≥ 4`, `I(p*) ≥ 1`, also `|S'| ≤ 25 − 17 = 8 < 9`;
     - für `jordan_2+1` (mit Hilfssatz 14a): `I(q_1) ≥ ⌈5 · 4 / 2⌉ = 10`, `I(q_2) ≥ 6`, `I(p*) ≥ 1`, also `|S'| ≤ 25 − 17 = 8 < 10`.
   - *Zu (b):* Ist `G` (`deg d ∈ {1, 2, 3, 4}`) zu `Φ̃_2` und `Φ̃_3` teilerfremd (`deg Φ̃_2 = deg Φ̃_3 = 6`):
     - für `diag_3` (`Φ̃_2`: `mults ≥ (2, 4, 2, 2)`, `Φ̃_3`: `(4, 2, 2, 2)`):
       `|S'| ≤ (5 − d)² + 6 d − (3 m_1 + f_1(m_1)) − (3 m_2 + f_2(m_2)) − (2 m_3 + f_3(m_3)) − (2 m_p + f_p(m_p)) ≤ 25 − 4 d + d² − (5 + 5 + 3 + 1) = 11 − 4 d + d²`,
       was für `d ∈ {1, 2, 3}` sofort `≤ 8 < 9` gibt; bei `d = 4` erzwingt `deg A = deg B = 1` die Schranken `m_1, m_2 ≥ 2` und `m_3 ≥ 1` (sowie `m_3 ≥ 2` oder `m_p ≥ 1` für `off_G ≥ 0`), also Summe `≥ 6 + 6 + 3 + 2 = 17` und `|S'| ≤ 25 − 17 = 8 < 9`;
     - für `jordan_2+1` (`Φ̃_2`: `w_1 ≥ 4, m_2 ≥ 4, m_p ≥ 2`, `Φ̃_3`: `w_1 ≥ 6, m_2 ≥ 2, m_p ≥ 2`):
       `|S'| ≤ (5 − d)² + 6 d − (5/2 · w_1 + ⌈max(0, 5 − w_1) max(0, 4 − w_1) / 2⌉) − (3 m_2 + f_2(m_2)) − (2 m_p + f_p(m_p))`,
       was wegen `5/2 · w_1 + ⌈…/2⌉ ≥ 8`, `3 m_2 + f_2(m_2) ≥ 5` und `2 m_p + f_p(m_p) ≥ 1` für alle `d ∈ {1, 2, 3}` sofort `≤ 11 − 4 d + d² ≤ 8 < 10` und bei `d = 4` (`w_1 ≥ 3, m_2 ≥ 2`) `≤ 9 < 10` liefert.
   - *Zu (c):* Gilt unmittelbar nach Hilfssatz 14b.

### 4.2 Genaue fehlende Aussagen je nicht-kollinearem Unterfall — offen

Für den vollständigen Ausschluss des nicht-kollinearen Falls bei `N_2 = 3` fehlen noch die folgenden klar abgegrenzten entarteten Zweige:

1. **`E* = diag_3`, nicht kollinear, `q_3 ∈ P_1` (`|S| = 10`, `|S'| ≥ 9`):**
   Analog zu Satz 14 fallen auch hier alle Zerlegungen `G = G_0 · G_{bad}` mit `d ∈ {0, 1, 2, 3, 4}` (da bei `q_3 ∈ P_1` erneut `L ∣ C_{v_0, k}` ausgeschlossen ist und die `L_ν`-Tangente in `q_3` alle `d = 4`-Grenzwerte von `9` auf `8` drückt). Die fehlende Aussage betrifft ausschließlich den Proportionalitätszweig **`M̃_2 = λ M̃_1` (`λ ≠ 0`) mit `D = gcd(Q_3, Q̃_3) ∈ {Z', X'}`** (etwa `D = Z'`, `C_{ℓ v^{(2)}} = L_3 P`, `C_{ℓ v^{(1)}} = L̃_3 P` mit `P(q_1) ≠ 0`), bei dem die beiden Grad-4-Kurven `K = c_3 P² + L Y' Z'²` und `M̃_1 / Z'` nach Abzug von `I(q_2) ≥ 4` und `I(q_3) ≥ 3` noch genau `16 − 7 = 9 = |S'|` Schnittpunkte zulassen.

2. **`E* = diag_3`, nicht kollinear, `q_3 ∉ P_1` (`|S| = 11`, `|S'| ≥ 10`):**
   Über Satz 16 hinaus fallen noch alle Faktoren `G` vom Grad `d ≤ 2`. Die fehlende Aussage betrifft (i) den Fall einer Geraden `L = Z' + s Y'` (bzw. `X' + t Y'`) mit `p* ∉ L ∪ {X' = 0}`, die alle drei Kubiken eines `0 ≠ v_0 ∈ span{v^{(1)}, v^{(2)}}` teilt (die obige Abschätzung ergibt `|S'| ≤ 4 + 2 + 4 = 10`, exakt gleich der Schwelle `10`), sowie (ii) den Proportionalitätszweig `M̃_2 = λ M̃_1` mit `D ∈ {Z', X'}`.

3. **`E* = jordan_2+1`, nicht kollinear (`|S| = 11`, `|S'| ≥ 10`):**
   Über Satz 16 hinaus fallen noch alle Faktoren `G` vom Grad `d ≤ 2`. Die fehlende Aussage betrifft (i) Zerlegungen vom Grad `d ∈ {3, 4}`, bei denen eine Gerade `L = Z + s X` (`p* ∉ L ∪ {Y = 0}`) alle drei Kubiken eines `0 ≠ v_0 ∈ span{v^{(1)}, v^{(2)}}` teilt (wieder `|S'| ≤ 4 + 2 + 4 = 10`), sowie (ii) den Proportionalitätszweig `M̃_2 = λ M̃_1` mit `D ∈ {X, Y}`.

---

## 5. Rechnerprüfung (Verifikation expliziter Identitäten und Ungleichungen) — hergeleitet (Prosa)

*(Die nachstehenden Rechnerläufe über `GF(16)` und `GF(64)` prüfen ausschließlich explizite algebraische Einzelschritte, Vielfachheiten, Resultanten-Zerlegungen und ganzzahlige Ungleichungen aus §§0–4; sie werden an keiner Stelle als Argument für allgemeine Körper der Charakteristik `2` herangezogen.)*

Skript: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4-pruefung.py` (nur Python-Standardbibliothek: `math`, `random`, `time`).

- **Befehl:** `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4-pruefung.py`
- **Exitcode:** `0`
- **Laufzeit:** `0.118 s`
- **sha256:** `b27de7635afa838522fde95a5170ae6fb9d38e902a5d20a279a7dd5ea627985f`

Vollständige Ausgabe:

```text
=== Part 0: Hilfssatz 2(1) (dim(H x (l*P_1) + <R>) = 10 => Sigma_{P in L} d_P <= 8) ===
  0a) dim(H x (l*P_1)) = 9 and R not in H x (l*P_1) => dim ker(ev_{2,L}) >= 10, dim W_L <= 8 (30/30 lines)

=== Part 1: N_2 = 3, E* = diag_3, collinear (Satz 14) ===
  1a) GF(64) diag_3 col: mults & d_X(Phi2h)=d_Z(Phi3h)=0 verified; Res deg=25, {'q1': 6, 'q2': 6, 'q3': 4}, rem=9 (<=9<10)
  1b) Exhaustive factor bound: q_3 not in P_1 (thr=11) -> 0 survivors; q_3 in P_1 (thr=10) -> exactly 4 d=4 cases
  1c) GF(16) q_3 in P_1: L_nu divides leading quadratics of both M1t and M2t at q_3 (20/20 trials)

=== Part 2: N_2 = 3, E* = jordan_2+1, collinear (Satz 15) ===
  2a) GF(64) jordan_2+1 col: weighted orders & d_Y(Phi2h)=d_Z(Phi3h)=0 verified; Res deg=25, {'q1': 10, 'q2': 6}, rem=9 (<=9<11)
  2b) Exhaustive integer inequality verified: |S| <= 10 < 11 for all d in {0..4} (both eps_Y=0 and eps_Y=1)

=== Part 3: N_2 = 3, non-collinear partial exclusions (Satz 16) ===
  3a) GF(64) diag_3 non-collinear coprime: Res deg=25, {'q1': 6, 'q2': 6, 'q3': 4, 'p*': 1}, rem=8 (<=8<9)
  3b) GF(64) jordan_2+1 non-collinear coprime: Res deg=25, {'q1': 10, 'q2': 6, 'p*': 1}, rem=8 (<=8<10)
  3c) Clean-factor inequalities verified for all d in {0..4}: diag_3 (<=8<9) and jordan_2+1 (<=9<10)

All assertions passed. Total runtime: 0.118 s
```
