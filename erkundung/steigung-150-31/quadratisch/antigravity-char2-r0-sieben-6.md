Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r_0 = 7`, Fall `N_2 = 3`: Vollständiger Ausschluss des nicht-kollinearen Falls `p* ∉ L_{12}`

## Überblick: Einordnung und Leitidee — übernommen (antigravity-char2-r0-sieben-3.md §§0, 2, antigravity-char2-r0-sieben-4.md §§1, 4, antigravity-char2-r0-sieben-5.md §§1–3)

Diese Arbeit schließt an `antigravity-char2-r0-sieben-4.md` (§4.2) und `antigravity-char2-r0-sieben-5.md` (vollständige Teilerklassifikation in Charakteristik `2`) an. Nach den Sätzen 14 und 15 (repariert in `-5.md` §§1–2) war im Fall `N_2 = 3` (`|P_2| = 3`, `|P_1| = 11`, `P_2 = {p*, q_1, q_2}` mit `q_1, q_2 ∈ Z(E*)`, `E* ∈ {diag_3, jordan_2+1}`) nur noch der nicht-kollineare Fall **`p* ∉ L_{12}`** offen, mit `|S ∩ L_{12}| ≤ 1` und `S' := S \ L_{12}` der Größe `|S'| ≥ 9` (`diag_3`, `q_3 ∈ P_1`) bzw. `|S'| ≥ 10` (`diag_3`, `q_3 ∉ P_1` sowie `jordan_2+1`; Satz 16).

**Leitidee:** Ein einziges elementares Hilfsmittel — das nichtnullige Linearfunktional `φ_{p*}(w|_{p*}) := C_w(p*)²` auf der 2-dim Faser `W_{p*}` (Hilfssatz 16a) — liefert gleichzeitig:
1. **`Q̃_3(p*) ≠ 0`** (via Satz 8(2), `U_0|_{p*} = W_{p*}`) und **`Φ̃_2^{(v)}(p*) = Φ̃_3^{(v)}(p*) = 0`** für **jedes** `v ∈ U_0` (insbesondere auch für `v^{(1)}` und `v_0 ∈ span{v^{(1)}, v^{(2)}}`),
2. im Proportionalitätszweig `c_1 M̃_1 + c_2 M̃_2 ≡ 0` sowohl **`D(p*) ≠ 0`**, **`L_3(p*) = 0`**, **`K(p*) = 0`** als auch (bei `c_1 c_2 ≠ 0`) die automatische Teilbarkeit **`L_{12} ∣ M̃_1`** aus den vereinigten Vielfachheiten von `M̃_1` und `M̃_2` (was `|S'| ≤ 8 < 9` für `diag_3` bzw. `|S'| ≤ 9 < 10` für `jordan_2+1` ergibt; Satz 17),
3. in den Grenzfällen `4 + 2 + 4 = 10` aus `-4.md` §4.2 Punkt 2(i) und Punkt 3(i), dass `p*` eine der Nullstellen der jeweiligen Quadrik bzw. Gerade aufbraucht (`4 + 2 + 4 → 3 + 2 + 4 = 9 < 10`, bzw. `4 + 2 + 3 = 9` bei `p* ∈ L`, bzw. `4 + 1 + 4 = 9` bei `p* ∈ {X' = 0}` bzw. `{Y = 0}`),
4. zusammen mit der vollständigen Teilerliste aus `-5.md` (einschließlich der Faktoren mit genau einer verschwindenden partiellen Ableitung `F_2, F_3` bzw. `F_A, F_B`) den Ausschluss aller drei offenen Zweige aus `-4.md` §4.2 über jedem Körper `F` der Charakteristik `2` (Satz 18).

---

## 1. Gemeinsames Werkzeug: Das Funktional `φ_{p*}` und das Verschwinden in `p*` — hergeleitet (Prosa)

Wir verwenden dieselben Koordinaten und Bezeichnungen wie in `-4.md` §§2–4:
- Für **`E* = diag_3`**: projektive Koordinaten `P' = (Z', X', Y')ᵀ`, `q_1 = [1:0:0]`, `q_2 = [0:1:0]`, `q_3 = [0:0:1]`, `L_{12} = {Y' = 0}`, `Q'*(P') = ((μ + 1) X' Y', μ Y' Z', X' Z')ᵀ`, `I_2* = span{X' Y', Y' Z', X' Z'}`, `L_∞ = α Z' + β X' + γ Y'` (`α, β ≠ 0`), `c_3 = γ` (falls `γ ≠ 0`, sonst `1`), `{ℓ_1, ℓ_2, ℓ_3} = {α Z'/L_∞, β X'/L_∞, c_3 Y'/L_∞}`. Da `p* ∉ L_{12} ∪ Z(E*)`, gilt `Y'(p*) ≠ 0` und `(Z'(p*), X'(p*)) ≠ (0, 0)`.
- Für **`E* = jordan_2+1`**: projektive Koordinaten `P = (Z, X, Y)ᵀ`, `q_1 = [1:0:0]`, `q_2 = [0:0:1]`, `L_{12} = {X = 0}`, `Q*(P) = (X Y, X Y + Y Z, X²)ᵀ`, `I_2* = span{X Y, Y Z, X²}`, `L_∞ = α Z + β X + γ Y` (`α, γ ≠ 0`), `{ℓ_1, ℓ_2, ℓ_3} = {α Z/L_∞, γ Y/L_∞, X/L_∞}`, gewichtete Ordnung `w_1` in `q_1` (`w(X) = 1, w(Y) = 2`) und Vielfachheit `m_2` in `q_2`. Da `p* ∉ L_{12}`, gilt `X(p*) ≠ 0`.

Für beliebiges `v ∈ U_0` schreiben wir `u_k := ℓ_k(A) v ∈ W_even` (`k = 1, 2, 3`), mit `C_{u_3} = L_{12} Q_v` (`Q_v ∈ I_2*`) sowie den auf `S'` verschwindenden Grad-6-Polynomen
```text
diag_3:       Φ̃_2^{(v)} := c_3 C_{u_1}² + α Z' Y' Q_v²,     Φ̃_3^{(v)} := c_3 C_{u_2}² + β X' Y' Q_v²,
jordan_2+1:   Φ̃_2^{(v)} := C_{u_1}² + α Z X Q_v²,           Φ̃_3^{(v)} := C_{u_2}² + γ X Y Q_v².
```
Für die Basis `{w*, v^{(1)}, v^{(2)}}` von `U_0` mit `v^{(2)}|_{p*} = 0` schreiben wir wie in `-4.md` `v_k := ℓ_k(A) v^{(2)}`, `w_k := ℓ_k(A) v^{(1)}`, `Q_3 := Q_{v^{(2)}}`, `Q̃_3 := Q_{v^{(1)}}`, `Φ̃_j := Φ̃_j^{(v^{(2)})}`, `Φ̃_j^{(1)} := Φ̃_j^{(v^{(1)})}`.

**Hilfssatz 16a (Das Linearfunktional `φ_{p*}` und Folgerungen bei `p* ∉ L_{12}`) — hergeleitet (Prosa).**
*Sei `N_2 = 3`, `p* ∉ L_{12}`, `E* ∈ {diag_3, jordan_2+1}`. Dann gelten über jedem Körper `F` der Charakteristik `2`:*
1. *Es existiert ein nichtnulliges Linearfunktional `φ_{p*} : W_{p*} → F_bar` mit `φ_{p*}(w|_{p*}) = C_w(p*)²` für alle `w ∈ W_even`.*
2. *Es gilt `φ_{p*}(v^{(1)}|_{p*}) ≠ 0` und daher **`Q̃_3(p*) ≠ 0`**.*
3. *Für **jedes** `v ∈ U_0` gelten **`Φ̃_2^{(v)}(p*) = 0`** und **`Φ̃_3^{(v)}(p*) = 0`**.*
4. *Für Koordinatenseiten durch `p*` gilt schärfer: bei `diag_3` gilt `|S' ∩ {Z' = 0}| ≤ 2 − m_p(Z')` und `|S' ∩ {X' = 0}| ≤ 2 − m_p(X')`; bei `jordan_2+1` gilt `|S' ∩ {Y = 0}| ≤ 2 − m_p(Y)` (wobei `m_p(H) := mult_{p*}(H)`).*
5. *Teilt eine Koordinatenseite sowohl `Q_3` als auch `Q̃_3`, so gilt sogar **`|S' ∩ {Z' = 0}| ≤ 1`** (bei `diag_3`, `Z' ∣ Q_3, Q̃_3`, symmetrisch `X'`) bzw. **`|S' ∩ {Y = 0}| ≤ 1`** (bei `jordan_2+1`, `Y ∣ Q_3, Q̃_3`).*

*Herleitung.*
1. In den jeweiligen homogenen Koordinaten entspricht die Grundrelation `R` bei `p*` dem 1-dim Unterraum `⟨p*^{[2]}⟩ ⊂ F_bar³`, sodass `W_{p*} ≅ F_bar³ / ⟨p*^{[2]}⟩` und `w_D|_{p*} = (D p*^{[2]}) mod ⟨p*^{[2]}⟩` gilt. Da `Q*(P) = P × E* P` die Identität `p* · Q*(p*) = 0` erfüllt (direkt prüfbar: `((μ + 1) + μ + 1) X' Y' Z' = 0` für `diag_3` und `(Z X Y + Z X Y) + (X² Y + X² Y) = 0` für `jordan_2+1`), folgt durch Quadrieren in Charakteristik `2`: `p*^{[2]} · Q*(p*)^{[2]} = (p* · Q*(p*))² = 0`. Daher definiert `v ↦ v · Q*(p*)^{[2]}` ein wohldefiniertes Linearfunktional `φ_{p*} : W_{p*} → F_bar`. Wegen `p* ∉ Z(E*)` ist `Q*(p*) ≠ 0`, also `Q*(p*)^{[2]} ≠ 0` und `φ_{p*} ≠ 0`. Für jedes `w_D ∈ W_even` (`D = E^{[2]}`) gilt in Charakteristik `2`:
   ```text
   φ_{p*}(w_D|_{p*}) = (D p*^{[2]}) · Q*(p*)^{[2]} = ((E p*) · Q*(p*))² = C_{w_D}(p*)².
   ```
2. Auf `U_0 = span{w*, v^{(1)}, v^{(2)}}` verschwindet `φ_{p*}` auf `w*|_{p*}` (da `C_{w*} ≡ 0`) und auf `v^{(2)}|_{p*}` (da `v^{(2)}|_{p*} = 0`). Nach Satz 8(2) gilt `U_0|_{p*} = W_{p*}`. Da `φ_{p*} ≠ 0` auf `W_{p*}` ist, folgt `φ_{p*}(v^{(1)}|_{p*}) ≠ 0`. Wegen `p* ∉ L_{12}` gilt `ℓ_3(p*) ≠ 0` und `L_{12}(p*) ≠ 0`, sodass
   ```text
   L_{12}(p*)² · Q̃_3(p*)² = C_{w_3}(p*)² = φ_{p*}(w_3|_{p*}) = ℓ_3(p*) · φ_{p*}(v^{(1)}|_{p*}) ≠ 0,
   ```
   mithin `Q̃_3(p*) ≠ 0`.
3. Für jedes `v ∈ U_0` wirkt `A_i` auf `W_{p*}` als Skalar `p*_i`, also gelten in `W_{p*}` die Identitäten `ℓ_3(p*) u_1|_{p*} = ℓ_1(p*) u_3|_{p*}` und `ℓ_3(p*) u_2|_{p*} = ℓ_2(p*) u_3|_{p*}`. Anwendung des Linearfunktionals `φ_{p*}`, Multiplikation mit `L_∞(p*) ≠ 0`, Einsetzen von `C_{u_3} = L_{12} Q_v` und Division durch `L_{12}(p*) ≠ 0` ergeben unmittelbar `Φ̃_2^{(v)}(p*) = 0` und `Φ̃_3^{(v)}(p*) = 0`.
4. Für `diag_3` auf `Z' = 0` (`X' Y' ≠ 0`) liefern `Φ̃_3^{(v)}|_{Z'=0} = 0` (`v ∈ {v^{(2)}, v^{(1)}}`) nach Division durch `((μ + 1) X' Y')²` die homogenen Quadriken `c_3 (e'_{01}(u_2) X' + e'_{02}(u_2) Y')² + β e'_{02}(u_3)² X' Y' = 0`. Nach Satz 8(3) ist mindestens eine der beiden Quadriken ungleich null, falls `S' ∩ {Z' = 0} ≠ ∅`, was `≤ 2` Lösungen liefert. Liegt zudem `p* ∈ {Z' = 0}` (`m_p(Z') = 1`, `X'(p*) Y'(p*) ≠ 0`), so ist `p*` nach Punkt 3 eine dieser `≤ 2` Nullstellen, gehört aber zu `P_2` (`p* ∉ S'`), sodass höchstens `2 − 1 = 1` Punkt von `S'` verbleibt. Symmetrisch für `X' = 0` und für `Y = 0` bei `jordan_2+1` (über `Φ̃_2^{(v)}|_{Y=0} = 0`).
5. Teilt `Z'` sowohl `Q_3` als auch `Q̃_3` (bei `diag_3`), so gilt `C_{v_3}|_{Z'=0} = C_{w_3}|_{Z'=0} ≡ 0`. Damit erzwingen `(E2)` und `(E3)` auf `S' ∩ {Z' = 0}` das Verschwinden aller vier Kubiken `C_{v_1}, C_{v_2}, C_{w_1}, C_{w_2}`. Da `C_u(0, X', Y') = (μ + 1) X' Y' (e'_{01}(u) X' + e'_{02}(u) Y')` nach Division durch `X' Y'` linear in `(X', Y')` ist und nach Satz 8(3) nicht alle vier verschwinden können (falls `S' ∩ {Z' = 0} ≠ ∅`), folgt `|S' ∩ {Z' = 0}| ≤ 1`. Analog für `X'` und bei `jordan_2+1` für `Y` (`C_u(Z, X, 0) = X² (e_{20}(u) Z + e_{21}(u) X)`).

---

## 2. Ausschluss des Proportionalitätszweigs `c_1 M̃_1 + c_2 M̃_2 ≡ 0` (Satz 17) — hergeleitet (Prosa)

**Satz 17 (Ausschluss von `c_1 M̃_1 + c_2 M̃_2 ≡ 0` im nicht-kollinearen Fall) — hergeleitet (Prosa).**
*Über keinem Körper `F` der Charakteristik `2` existiert eine nicht-kollineare Konfiguration (`N_2 = 3`, `p* ∉ L_{12}`, `E* ∈ {diag_3, jordan_2+1}`), für die eine nichttriviale lineare Abhängigkeit `c_1 M̃_1 + c_2 M̃_2 ≡ 0` (`(c_1, c_2) ∈ F_bar² \ {0}`) besteht.*

### 2.1 Gemeinsame Struktur: `D(p*) ≠ 0`, `L_3(p*) = 0`, `K(p*) = 0` und Teilbarkeit durch `L_{12}` — hergeleitet (Prosa)

Angenommen, `c_1 M̃_1 + c_2 M̃_2 ≡ 0` mit `(c_1, c_2) ≠ (0, 0)`. Nach Satz 9 verschwinden `M̃_1, M̃_2` nicht beide identisch (sonst bildeten die Kofaktoren von `C_{v_k}, C_{w_k}` einen 3-dim Unterraum in `K_2(L_3, L̃_3)`, der `I_2*` in Dimension `≥ 2` schneidet ⇒ `r_λ ≤ 2`). Setze `ℓ := c_2 ℓ_1 + c_1 ℓ_2 = L / L_∞` (`L = c_2 α Z' + c_1 β X'` bei `diag_3`, `L = c_2 α Z + c_1 γ Y` bei `jordan_2+1`), `v := ℓ(A) v^{(2)}`, `w := ℓ(A) v^{(1)}`. Aus `C_v Q̃_3 = Q_3 C_w` und Hilfssatz 14b folgt, dass `D := gcd(Q_3, Q̃_3)` Grad `1` hat (`D ∈ {Z', X', Y'}` bei `diag_3`; `D ∈ {X, Y}` bei `jordan_2+1`). Schreibe
```text
Q_3 = D L_3,     Q̃_3 = D L̃_3     (L_3, L̃_3 linear unabhängig),
C_v = L_3 P,     C_w = L̃_3 P     (deg P = 2).
```
Da `V(L_3, L̃_3) ⊂ Z(E*)` außerhalb `S'` liegt, verschwindet auf ganz `S'` das nichtnullige homogene Grad-4-Polynom (`c_3 = 1` bei `jordan_2+1`):
```text
K := c_3 P² + L · L_{12} · D²     (deg K = 4, K ≢ 0 da L ∦ L_{12}).
```

**Aus Hilfssatz 16a folgen drei unmittelbare Verschärfungen:**
1. Wegen `Q̃_3(p*) = D(p*) L̃_3(p*) ≠ 0` und `Q_3(p*) = D(p*) L_3(p*) = 0` gelten zwingend **`D(p*) ≠ 0`**, **`L̃_3(p*) ≠ 0`** und **`L_3(p*) = 0`**. Insbesondere liegt `p*` nie auf `{D = 0}`.
2. Anwendung von `φ_{p*}` auf `ℓ_3(p*) w|_{p*} = ℓ(p*) w_3|_{p*}` liefert nach Multiplikation mit `L_∞(p*) ≠ 0`:
   ```text
   L_{12}(p*) · L̃_3(p*)² · K(p*) = c_3 L_{12}(p*) C_w(p*)² + L(p*) L_{12}(p*)² Q̃_3(p*)² = 0,
   ```
   also wegen `L_{12}(p*) ≠ 0` und `L̃_3(p*) ≠ 0` stets **`K(p*) = 0`** (`m_p(K) ≥ 1`).
3. **Automatische Teilbarkeit durch `L_{12}` bei `c_1 c_2 ≠ 0` (`M̃_2 = λ M̃_1`, `λ ≠ 0`):**
   - Bei `diag_3` hat `M̃_1` dann sowohl `mult_{q_1}(M̃_1) ≥ 3` (von `M̃_1`) als auch `mult_{q_2}(M̃_1) ≥ 3` (von `M̃_2 = λ M̃_1`). Wegen `3 + 3 = 6 > 5 = deg M̃_1` erzwingt Bézout mit `L_{12} = {Y' = 0}` zwingend **`Y' ∣ M̃_1`**!
   - Bei `jordan_2+1` hat `M̃_1` entsprechend sowohl `w_1(M̃_1) ≥ 5` (von `M̃_1`) als auch `m_2(M̃_1) ≥ 3` (von `M̃_2`). Nach Hilfssatz 14a gilt `I(q_1; X, M̃_1) + I(q_2; X, M̃_1) ≥ ⌈1 · 5 / 2⌉ + 1 · 3 = 6 > 5 = deg M̃_1`, also zwingend **`X ∣ M̃_1`**!

Für gemeinsame Faktoren `H` von `K` und einem Quotienten `N` (bzw. `N_3`) von `M̃_i` verwenden wir im Folgenden die vollständige Liste der irreduziblen Teiler von `Φ̃_2, Φ̃_3` aus `-5.md` §3.2 zusammen mit den in §3.3 (unabhängig vom Proportionalitätszweig) hergeleiteten Geradenschranken `on(L_{q_2}) ≤ 2 − m_p(L_{q_2})`, `on(L_{q_1}) ≤ 2 − m_p(L_{q_1})` (bei `diag_3`; für `M̃_1 ≡ 0` gilt `M̃_1|_L ≡ 0` trivialerweise fort) bzw. `on(L_{q_2}) ≤ 2 − m_p`, `on(L_{q_1}) ≤ 4 − 2 m_p` (bei `jordan_2+1`).

---

### 2.2 Fall `E* = diag_3` (`D ∈ {Z', X', Y'}`, alle `(c_1, c_2) ≠ (0, 0)`; `|S'| ≤ 8 < 9`) — hergeleitet (Prosa)

Wir verwenden das lineare Funktional `L_d(F) := 6 deg F − 3 m_1(F) − 3 m_2(F) − 2 m_3(F) − 2 m_p(F)`. Wie in `-5.md` §3.2 und §3.3 unten erfüllen `H_0` (teilerfremd zu `Φ̃_2, Φ̃_3`), `Y'`, `L_{q_2}`, `L_{q_1}`, `Q_3` (irreduzibel) sowie die neuen Faktoren `F_2` (`deg_{X'} F_2 = 2`, `m_2 = k − 2`, `Δ(F_2) = (k − 2) − m_1`) und `F_3` (`deg_{Z'} F_3 = 2`, `m_1 = k − 2`, `Δ(F_3) = (k − 2) − m_2`) sämtlich `on(F) ≤ L_d(F)` ohne Überschuss — mit genau zwei Ausnahmen:
- `Z'` bzw. `X'` haben Überschuss `+1` (falls `p* ∉ {Z' = 0}` bzw. `{X' = 0}`) oder `+2` (falls `p*` auf der Seite liegt; dann liefert `m_p(H) ≥ 1` zugleich `+1` Reserve im `p*`-Term `2 m_p + max(0, 1 − m_p)²`, sodass der **Nettoüberschuss** je Koordinatenseite stets **`≤ 1`** beträgt);
- `F_2` mit `k = 3, m_1 = 0` bzw. `F_3` mit `k = 3, m_2 = 0` hat `Δ = +1`.

#### (1) `D = Z'` (und symmetrisch `D = X'`), `c_1 c_2 ≠ 0` (`M̃_2 = λ M̃_1`, `λ ≠ 0`) — hergeleitet (Prosa)
Hier gelten `Z'(p*) ≠ 0`, `|S' ∩ {Z' = 0}| ≤ 1` (Hilfssatz 16a(5)), `P(q_2) = P(q_3) = 0` (da `L_3, L̃_3 ∈ span{X', Y'}` nicht beide in `q_2` oder `q_3` verschwinden), also `K = c_3 P² + L Y' Z'²` mit Vielfachheiten `≥ (0, 2, 2, 1)` bei `(q_1, q_2, q_3, p*)`. Nach §2.1(3) teilen sowohl `Z'` als auch `Y'` das Polynom `M̃_1`, sodass **`N_3 := M̃_1 / (Z' Y')`** Grad **`3`** und Vielfachheiten **`≥ (2, 1, 1, 1)`** bei `(q_1, q_2, q_3, p*)` hat.

- **Unterfall `Z' ∣ P` (`P = Z' L_P`):** Dann ist `K = Z'² K_2` mit dem Kegelschnitt `K_2 := c_3 L_P² + L Y'` (`K_2(p*) = 0`), und außerhalb `{Z' = 0}` (`≤ 1` Punkt) liegt `S'` auf `{K_2 = 0}`:
  - *`gcd(K_2, N_3) = 1`:* Bézout gibt `|S' ∩ K_2| ≤ 2 · 3 − 1 = 5`, also `|S'| ≤ 1 + 5 = 6 < 9`.
  - *`K_2` irreduzibel und `K_2 ∣ N_3`:* Dann `N_3 = K_2 · L'` (`deg L' = 1`). Wegen `mult_{q_1}(N_3) ≥ 2` und `mult_{q_1}(K_2) ≤ 1` gilt `K_2(q_1) = 0`. Da `∂_{Z'} K_2 = c_2 α Y' ≠ 0`, während `∂_{Z'} Φ̃_3 = 0` und `∂_{X'} Φ̃_3 = β Y' Z'² L_3²` nur lineare Faktoren besitzt, gilt `K_2 ∤ Φ̃_3`. Bézout mit `Φ̃_3` (`deg 6, mults ≥ (4, 2, 2, 2)`) liefert `|S' ∩ K_2| ≤ 12 − 4 − 2 = 6`, also `|S'| ≤ 1 + 6 = 7 < 9`.
  - *`K_2` reduzibel:* Schreibe `L_P = a L + b Y' + c Z'` (`{L, Y', Z'}` Basis wegen `c_1 ≠ 0`). Bei `c ≠ 0` ist `K_2` glatt (einziger kritischer Punkt `L = Y' = 0` hat `K_2 = c_3 c² Z'² ≠ 0`), also irreduzibel. Mithin gilt `c = 0`, und `K_2 = c_3 a² L² + L Y' + c_3 b² Y'²` zerfällt über `F_bar` in zwei verschiedene Geraden `ℓ_1, ℓ_2 ∈ F_bar[L, Y']_1`:
    - Ist `ℓ_2 = Y'` (`b = 0`), trägt `Y'` null Punkte und `ℓ_1` (`ℓ_1(p*) = 0`, `∂_{Z'} ℓ_1 = c_2 α ≠ 0 ⇒ ℓ_1 ∤ Φ̃_3`) höchstens `6 − 2 = 4` Punkte, also `|S'| ≤ 1 + 4 = 5 < 9`.
    - Andernfalls lauten beide Komponenten `ℓ_j = L + t_j Y'` (`t_1 ≠ t_2`, mit `ℓ_1(p*) = 0`). Wegen `∂_{Z'} ℓ_j = c_2 α ≠ 0` und `L_3 ∈ F_bar[X', Y']_1` gilt `ℓ_1, ℓ_2 ∤ Φ̃_3`. Wegen `ℓ_j(q_1) = c_2 α ≠ 0` und `mult_{q_1}(N_3) ≥ 2` (`deg N_3 = 3`) teilt höchstens eine der beiden Geraden das Polynom `N_3`:
      - Teilt `ℓ_2` nicht `N_3`, geben `Φ̃_3` auf `ℓ_1` (`≤ 6 − 2 = 4`) und `N_3` auf `ℓ_2` (`≤ 3`) zusammen `|S'| ≤ 1 + 4 + 3 = 8 < 9`.
      - Teilt `ℓ_2` das Polynom `N_3` (dann `ℓ_1 ∤ N_3`), gibt `N_3` auf `ℓ_1` (`ℓ_1(p*) = 0`) sofort `|S' ∩ ℓ_1| ≤ 3 − 1 = 2`. Ist `t_2 = 0` (`ℓ_2 = L`, also `ℓ_2(q_3) = 0`), gibt `Φ̃_3` auf `ℓ_2` höchstens `6 − 2 = 4` Punkte, also `|S'| ≤ 1 + 2 + 4 = 7 < 9`. Ist `t_2 ≠ 0`, verfehlt `ℓ_2` alle vier Punkte `q_1, q_2, q_3, p*`, sodass `Q := N_3 / ℓ_2` ein Kegelschnitt mit `mult_{q_1}(Q) ≥ 2`, `Q(q_2) = Q(q_3) = Q(p*) = 0` ist; das erzwingt `Q = c X' Y'` und damit `p* ∈ {X' = 0}`! Dann aber erzwingt `Q_3(p*) = 0` zusätzlich `X' ∣ Q_3` (`Q_3 = c_0 X' Z'`), und `mult_{q_1}(C_{v_2}) ≥ 2, C_{v_2}(q_3) = C_{v_2}(p*) = 0` erzwingt `X' ∣ C_{v_2}`, mithin **`X'² ∣ Φ̃_3`**! Bézout von `ℓ_2` mit `Φ̃_3 / X'²` (`deg 4`) liefert `|S' ∩ ℓ_2| ≤ 4`, also `|S'| ≤ 1 + 2 + 4 = 7 < 9`.

- **Unterfall `Z' ∤ P` (also `Z' ∤ K`):** Sei `H := gcd(K, N_3)` (`deg H = h ∈ {0, 1, 2, 3}`, `Z' ∤ H`). Mit `u_2(m) := 3 m + max(0, 2 − m) max(0, 1 − m) ≥ 2`, `u_3(m) := 2 m + max(0, 2 − m) max(0, 1 − m) ≥ 2` und `u_p(m) := 2 m + max(0, 1 − m)² ≥ 1` folgt aus `L_d(H)`:
  ```text
  |S'| ≤ (4 − h)(3 − h) + 6 h − (3 m_1 + 2 + 2 + 1) + net_excess(H)
       = 7 − h + h² − 3 m_1 + net_excess(H).
  ```
  *Prüfung der neuen Faktoren aus `-5.md`:* `F_2` (`k = 3, m_1 = 0`) oder `F_3` (`k = 3, m_2 = 0`) könnte nur bei `h = 3` (`H = N_3`) mit `Δ = +1` auftreten, was an `m_1(N_3) ≥ 2, m_2(N_3) ≥ 1` scheitert. Da `Z' ∤ H`, ist `net_excess(H) ≤ 1` (nur bei `X' ∣ H`, wobei dann `m_1 ≥ 1`).
  - `h = 0`: `|S'| ≤ 7 < 9`.
  - `h = 1`: bei `X' ∤ H` gilt `|S'| ≤ 7 < 9`; bei `H = X'` gilt `m_1 = 1`, also `|S'| ≤ 7 − 3 + 1 = 5 < 9`.
  - `h = 2`: `deg(N_3 / H) = 1` erzwingt `m_1 ≥ 2 − 1 = 1`, also `|S'| ≤ 9 − 3 + 1 = 7 < 9`.
  - `h = 3` (`H = N_3`): `m_1 ≥ 2` und `m_2 ≥ 1` (`u_2(m_2) ≥ 3`, `+1` Reserve), also `|S'| ≤ 13 − 6 − 1 + 1 = 7 < 9`.

#### (2) `D = Y'`, `c_1 c_2 ≠ 0` (`M̃_2 = λ M̃_1`, `λ ≠ 0`) — hergeleitet (Prosa)
Hier gelten `P(q_1) = P(q_2) = 0`, `K = c_3 P² + L Y'³` (`mults ≥ (2, 2, 0, 1)`) und `N := M̃_1 / Y'` (`deg 4`, `mults ≥ (2, 2, 2, 1)`). In `q_3 = [0:0:1]` hat `P²` ausschließlich gerade Monomgrade, während `L Y'³` den nichtnulligen Grad-1-Term `L(Z', X')` beiträgt; folglich gilt **`mult_{q_3}(K) ≤ 1 < 2 ≤ mult_{q_3}(N)`**, also `N ≠ c K` und `H := gcd(K, N)` hat Grad `h ∈ {0, 1, 2, 3}` mit `m_3(H) ≤ 1`. Insbesondere kann höchstens **eine** der beiden Seiten `Z', X'` den Faktor `H` teilen, und falls dies geschieht, gilt `m_3(H) = 1`, sodass `−2 m_3(H) + net_excess(H) ≤ −2 + 1 = −1 ≤ 0`. Bei `h = 3` erzwingt `deg(K/H) = deg(N/H) = 1` ferner `m_1, m_2 ≥ 1` (so dass weder `F_2` mit `k = 3, m_1 = 0` noch `F_3` mit `k = 3, m_2 = 0` auftritt) und `off_H = 1 − ((2 − m_1)² + (2 − m_2)² + f_p) ≥ 0` erzwingt sogar **`m_1 ≥ 2, m_2 ≥ 2`** (`+4` Reserve in `v_1, v_2`). Mit `v_1(m) = v_2(m) := 3 m + max(0, 2 − m)² ≥ 4` und `v_p(m) ≥ 1` folgt
```text
|S'| ≤ (4 − h)² + 6 h − (4 + 4 + 1) − 2 m_3 + net_excess(H)
     ≤ 7 − 2 h + h²     (für h ∈ {0, 1, 2}: ≤ 7 < 9;  für h = 3: ≤ 10 − 4 = 6 < 9).
```

#### (3) Randfälle `c_1 = 0` oder `c_2 = 0` (`M̃_2 ≡ 0` oder `M̃_1 ≡ 0`) — hergeleitet (Prosa)
- **`D = Y'`, `c_2 = 0` (`M̃_1 ≡ 0`, symmetrisch `c_1 = 0`):** Da `L_3, L̃_3 ∈ span{Z', X'}` linear unabhängig sind und `mult_{q_1}(C_{v_2}), mult_{q_1}(C_{w_2}) ≥ 2` gilt, folgt `mult_{q_1}(P) ≥ 2`; zusammen mit `P(q_2) = 0` erzwingt dies `Y' ∣ P` (`P = Y' (a X' + b Y')`). Dann spaltet `K = Y'² K_2` den Kegelschnitt `K_2 = c_3 (a X' + b Y')² + c_1 β X' Y'` ab, der über `F_bar` in zwei Geraden `L_1, L_2` durch `q_1` (`L_1(p*) = 0`) zerfällt. Jede Komponente `L_j ≠ Y', X'` erfüllt `∂_{X'} L_j ≠ 0` und `L_j ≠ L_3` (da `L_3 ∈ F_bar[Z', X']_1`), also `L_j ∤ Φ̃_2` (`deg 6, mult_{q_1} ≥ 2, mult_{p*} ≥ 2`), mithin `|S' ∩ L_1| ≤ 6 − 2 − 2 = 2`, `|S' ∩ L_2| ≤ 6 − 2 = 4` (und `≤ 2` falls `L_j = X'`). Insgesamt `|S'| ≤ 2 + 4 = 6 < 9`.
- **`D = Z'`, `c_1 = 0` (`M̃_2 ≡ 0`, symmetrisch `D = X', c_2 = 0`):** Hier erzwingt `mult_{q_2}(C_{v_1}), mult_{q_2}(C_{w_1}) ≥ 2` zusammen mit `P(q_3) = 0` zwingend `Z' ∣ P` (`P = Z' (a Z' + b Y')`), sodass `K = Z'² K_2` mit `K_2 = c_3 (a Z' + b Y')² + c_2 α Z' Y'` in zwei Geraden `L_1, L_2` durch `q_2` (`L_1(p*) = 0`) zerfällt. Keine Gerade `L_j ≠ Y', Z'` teilt `Φ̃_3` (`∂_{Z'} L_j ≠ 0`, `L_3 ∈ F_bar[X', Y']_1`), sodass `Φ̃_3` sofort `|S' ∩ L_1| ≤ 6 − 2 − 2 = 2` und `|S' ∩ L_2| ≤ 6 − 2 = 4` liefert; zusammen mit `|S' ∩ {Z' = 0}| ≤ 1` folgt `|S'| ≤ 1 + 2 + 4 = 7 < 9`.
- **`D = Z'`, `c_2 = 0` (`M̃_1 ≡ 0`, symmetrisch `D = X', c_1 = 0`):** Aus `mult_{q_1}(C_{v_2}) ≥ 2` folgt `P(q_1) = 0`, also `P ∈ I_2*`.
  - Bei `Z' ∣ P` (`P = Z' (a X' + b Y')`) zerfällt `K_2 = c_3 (a X' + b Y')² + c_1 β X' Y'` in zwei Geraden `L_1, L_2` durch `q_1` (`L_1(p*) = 0`). Teilt `L_j` nicht `Φ̃_2`, gilt `|S' ∩ L_j| ≤ 4 − 2 m_p(L_j)`. Teilt `L_j` hingegen `Φ̃_2` (`∂_{X'} Φ̃_2 = 0, ∂_{Z'} Φ̃_2 = α Z'² Y' L_3²`), so ist `L_j = L_3` (`= L_1` da `L_3(p*) = 0`): ist `L_3 = X'`, gilt `|S' ∩ X'| ≤ 2 − m_p(X') ≤ 1`; ist `L_3 ≠ X'`, gibt `C_{v_1}|_{L_3} = 0` höchstens `3 − 1 − 1 = 1` Punkt (teilt `L_3` auch `C_{v_1}`, erzwingt `mult_{q_2}(C_{v_1}) ≥ 2` mit `C_{v_1}(q_3) = 0` sogar `Z' ∣ C_{v_1}`, also `Q_3 = Z' L_3 ∣ C_{v_1}, C_{v_2}, C_{v_3} ⇒ r_λ ≤ 2`, Widerspruch zu Satz 8). Zusammen folgt `|S'| ≤ 1 + 2 + 4 = 7 < 9`.
  - Bei `Z' ∤ P` (`Z' ∤ K`) haben `K` die Vielfachheiten `(2, 2, 2, 1)` und `N := M̃_2 / Z'` (`deg 4`) die Vielfachheiten `(2, 2, 1, 1)`. Für `H := gcd(K, N)` (`deg H = h ∈ {0, 1, 2, 3, 4}`, `Z' ∤ H`) liefert `L_d(H)` mit `v_1, v_2 ≥ 4`, `u_3 ≥ 2`, `v_p ≥ 1` (Summe `≥ 11`, `net_excess(X') ≤ 1`; `F_2, F_3` haben bei `h ∈ {3, 4}` wegen `m_1, m_2 ≥ 1` keinen Überschuss):
    ```text
    |S'| ≤ (4 − h)² + 6 h − 11 + net_excess(X') = 5 − 2 h + h² + net_excess(X').
    ```
    Für `h ∈ {0, 1, 2}` gilt `|S'| ≤ 6 < 9`; für `h = 3` erzwingt `off_H ≥ 0` sofort `m_1, m_2 ≥ 2` (`+4` Reserve), also `|S'| ≤ 8 − 4 + 1 = 5 < 9`; für `h = 4` (`H = K = N`) gelten `m_1, m_2, m_3 ≥ 2, m_p ≥ 1` (`+7` Reserve), also `|S'| ≤ 13 − 7 + 1 = 7 < 9`.

---

### 2.3 Fall `E* = jordan_2+1` (`D ∈ {Y, X}`, alle `(c_1, c_2) ≠ (0, 0)`; `|S'| ≤ 9 < 10`) — hergeleitet (Prosa)

Wir verwenden das lineare Funktional `L_j(F) := 6 deg F − (5/2) w_1(F) − 3 m_2(F) − 2 m_p(F)`. Nach `-5.md` §3.2 und §3.3 unten erfüllen `H_0`, `X`, `L_{q_2}`, `Q_3` (irreduzibel) sowie Typ A (`Δ_A = (k − 2) − w_1/2`) und Typ B (`Δ_B = w_1/2 − m_2`) für `k = 2` (und `k ∈ {3, 4}` mit `w_1 ≥ 2, m_2 ≥ 1`) sämtlich `on(F) ≤ L_j(F)` ohne Überschuss; lediglich `Y` (Nettoüberschuss `≤ 1`, da bei `p* ∈ {Y = 0}` die Reserve `+1` in `m_p ≥ 1` den Überschuss `+2` auf `+1` senkt) und jede Gerade `L_{q_1}` (`w_1 = 1, m_2 = 0`, Überschuss `+0.5`) tragen positiven Überschuss bei.

#### (1) `D = Y`, `c_1 c_2 ≠ 0` (`M̃_2 = λ M̃_1`, `λ ≠ 0`) — hergeleitet (Prosa)
Nach Hilfssatz 16a gelten `Y(p*) ≠ 0`, `K(p*) = 0` und `|S' ∩ {Y = 0}| ≤ 1`. Aus `C_v = L_3 P, C_w = L̃_3 P ∈ I_3*` (`L_3, L̃_3 ∈ span{Z, X}`) folgt nach `-3.md` §0.1 `P ∈ K_2(Z, X) = span{X Y, Y Z, X², Y²}`, also `w_1(P) ≥ 2` und `K = P² + L X Y²` (`deg 4`, `(w_1, m_2, m_p) ≥ (4, 0, 1)`). Nach §2.1(3) teilen `X` und `Y` das Polynom `M̃_1`, sodass **`N_3 := M̃_1 / (X Y)`** Grad **`3`** und **`(w_1, m_2, m_p) ≥ (2, 2, 1)`** besitzt.

- **Unterfall `Y ∣ P` (`P = Y L_P`):** Dann `K = Y² K_2` mit `K_2 := L_P² + L X` (`K_2(p*) = 0`):
  - *`gcd(K_2, N_3) = 1`:* `|S'| ≤ 1 + (2 · 3 − 1) = 6 < 10`.
  - *`K_2` irreduzibel und `K_2 ∣ N_3`:* `N_3 = K_2 L'` mit `m_2(N_3) ≥ 2` erzwingt `m_2(K_2) = 1`. Wegen `∂_Z K_2 = c_2 α X ≠ 0` und `∂_Z Φ̃_3 = 0, ∂_Y Φ̃_3 = γ X Y² L_3²` (nur lineare Faktoren) gilt `K_2 ∤ Φ̃_3`. Bézout mit `Φ̃_3` (`deg 6, m_2 ≥ 2, m_p ≥ 2`) liefert `|S' ∩ K_2| ≤ 12 − 2 − 2 = 8`, also `|S'| ≤ 1 + 8 = 9 < 10`.
  - *`K_2` reduzibel:* Wie in §2.2(1) zerfällt `K_2` in `ℓ_1, ℓ_2 ∈ F_bar[L, X]_1` (`ℓ_1(p*) = 0`). Ist `ℓ_2 = X`, gilt `|S'| ≤ 1 + 0 + (6 − 2) = 5 < 10`. Sonst gilt `ℓ_j = L + t_j X`, `∂_Z ℓ_j = c_2 α ≠ 0 ⇒ ℓ_j ∤ Φ̃_3`, und wegen `ℓ_j(q_2) = c_1 γ ≠ 0`, `m_2(N_3) ≥ 2` teilt höchstens eine Komponente `N_3`:
    - bei `ℓ_2 ∤ N_3`: `|S' ∩ ℓ_1| ≤ 4` (via `Φ̃_3`) und `|S' ∩ ℓ_2| ≤ 3` (via `N_3`), also `|S'| ≤ 1 + 4 + 3 = 8 < 10`;
    - bei `ℓ_2 ∣ N_3` (`ℓ_1 ∤ N_3`): `|S' ∩ ℓ_1| ≤ 3 − 1 = 2` (via `N_3`) und `|S' ∩ ℓ_2| ≤ 6` (via `Φ̃_3`), also `|S'| ≤ 1 + 2 + 6 = 9 < 10`.

- **Unterfall `Y ∤ P` (`Y ∤ K`):** Sei `H := gcd(K, N_3)` (`deg H = h ∈ {0, 1, 2, 3}`, `Y ∤ H`). Mit `u_1(w) := (5/2) w + ⌈max(0, 4 − w) max(0, 2 − w) / 2⌉ ≥ 4`, `u_p(m) ≥ 1` und `k_1` Faktoren `L_{q_1}` (`k_1 ≤ h − m_2` wegen `m_2(L_{q_1}) = 0`) folgt (Typ A/B haben bei `h = 3` wegen `w_1(N_3) ≥ 2, m_2(N_3) ≥ 2` Überschuss `≤ 0`):
  ```text
  |S'| ≤ (4 − h)(3 − h) + 6 h − (4 + 3 m_2 + 1) + 0.5 k_1 = 7 − h + h² − 3 m_2 + 0.5 k_1.
  ```
  - `h = 0`: `|S'| ≤ 7 < 10`; `h = 1`: `⌊7.5⌋ = 7 < 10`;
  - `h = 2`: `deg(N_3 / H) = 1` erzwingt `m_2 ≥ 1`, `k_1 ≤ 1`, also `⌊9 − 3 + 0.5⌋ = 6 < 10`;
  - `h = 3` (`H = N_3`): `m_2 ≥ 2`, `k_1 ≤ 1`, also `⌊13 − 6 + 0.5⌋ = 7 < 10`.

#### (2) `D = X`, `c_1 c_2 ≠ 0` (`M̃_2 = λ M̃_1`, `λ ≠ 0`) — hergeleitet (Prosa)
Aus `-3.md` §0.1 folgt `P ∈ K_2(X, Y) = span{X Y, Y Z, X², Z X}`, also `w_1(P) ≥ 1, m_2(P) ≥ 1`, sodass `K = P² + L X³` die Ordnungen `(w_1, m_2, m_p) ≥ (2, 2, 1)` hat, während `N := M̃_1 / X` (`deg 4`) die Ordnungen `(4, 2, 1)` besitzt. In `q_1 = [1:0:0]` hat `P²` ausschließlich **gerade** Gewichte, während `L X³` wegen `c_2 α ≠ 0` das Gewicht-3-Monom `c_2 α X³` enthält; daher gilt **`w_1(K) ≤ 3 < 4 ≤ w_1(N)`**, also `N ≠ c K` und `H := gcd(K, N)` hat Grad `h ∈ {0, 1, 2, 3}`. Mit `v_1(w) := (5/2) w + ⌈max(0, 2 − w) max(0, 4 − w) / 2⌉ ≥ 4`, `v_2(m) ≥ 4`, `v_p(m) ≥ 1` folgt
```text
|S'| ≤ (4 − h)² + 6 h − 9 + net_excess(H) = 7 − 2 h + h² + net_excess(H).
```
- `h = 0`: `7 < 10`; `h = 1`: `6 + 1 = 7 < 10`; `h = 2`: `⌊7 + 1.5⌋ = 8 < 10` (`Y` + `L_{q_1}`);
- `h = 3`: `off_H ≥ 0` erzwingt entweder `m_2 ≥ 2` (`v_2 ≥ 6`, `+2` Reserve, `k_1 ≤ 1`, also `|S'| ≤ 10 − 2 + 1 = 9 < 10`) oder `m_2 = 1` mit `w_1 ≥ 2` (`v_1 ≥ 5`, `+1` Reserve) und `m_p ≥ 1` (`v_p ≥ 2`, `+1` Reserve, also `+2` Reserve): bei `Y ∣ H` ist `m_2(H / Y) ≥ 1 ⇒ k_1 ≤ 1`, also `⌊10 − 2 + 1.5⌋ = 9 < 10`, und bei `Y ∤ H` ist `k_1 ≤ 2`, also `10 − 2 + 1 = 9 < 10`. (Für Typ A/B bei `h = 3` gilt ebenfalls `w_1 ≥ 2, m_2 ≥ 1 ⇒ Δ_A, Δ_B ≤ 0`.)

#### (3) Randfälle `c_1 = 0` oder `c_2 = 0` (`M̃_2 ≡ 0` oder `M̃_1 ≡ 0`) — hergeleitet (Prosa)
- **`D = Y`, `c_2 = 0` (`M̃_1 ≡ 0`):** Aus `w_1(C_{v_2}), w_1(C_{w_2}) ≥ 3` und linearer Unabhängigkeit von `L_3, L̃_3 ∈ span{Z, X}` folgt `w_1(P) ≥ 3`. Da in `K_2(Z, X) = span{X Y, Y Z, X², Y²}` nur `X Y` und `Y²` Gewicht `≥ 3` haben, gilt zwingend **`Y ∣ P`** (`P = Y (a X + b Y)`), sodass `K = Y² K_2` mit `K_2 = (a X + b Y)² + c_1 γ X Y` in zwei Geraden `L_1, L_2` durch `q_1` (`L_1(p*) = 0`) zerfällt. Mit `|S' ∩ {Y = 0}| ≤ 1`, `|S' ∩ L_1| ≤ 4 − 2 = 2` und `|S' ∩ L_2| ≤ 4` folgt `|S'| ≤ 1 + 2 + 4 = 7 < 10`.
- **`D = X`, `c_1 = 0` (`M̃_2 ≡ 0`):** Aus `m_2(C_{v_1}), m_2(C_{w_1}) ≥ 2` und linearer Unabhängigkeit von `L_3, L̃_3 ∈ span{X, Y}` folgt `m_2(P) ≥ 2`. In `K_2(X, Y) = span{X Y, Y Z, X², Z X}` erzwingt dies **`X ∣ P`** (`P = X (a Z + b X)`), sodass `K = X² K_2` mit `K_2 = (a Z + b X)² + c_2 α Z X` in zwei Geraden `L_1, L_2` durch `q_2` (`L_1(p*) = 0`) zerfällt. Da `∂_Z L_j ≠ 0` und `L_3 ∈ F_bar[X, Y]_1`, gilt `L_j ∤ Φ̃_3`, also `|S'| ≤ (6 − 2 − 2) + (6 − 2) = 6 < 10`.
- **`D = Y`, `c_1 = 0` (`M̃_2 ≡ 0`) und `D = X`, `c_2 = 0` (`M̃_1 ≡ 0`):** In beiden Fällen erzwingen die Bedingungen an `P` (nämlich `m_2(P) ≥ 1` in `K_2(Z, X)` bzw. `w_1(P) ≥ 2` in `K_2(X, Y)`), dass **`P ∈ I_2*`** liegt; damit hat `K` jeweils die Ordnungen `(4, 2, 1)` und `N = M̃_1 / Y` bzw. `N = M̃_2 / X` (`deg 4`) jeweils die Ordnungen `(3, 2, 1)`! Mit `v_1(w) := (5/2) w + ⌈max(0, 4 − w) max(0, 3 − w) / 2⌉ ≥ 5.5`, `v_2(m) ≥ 4`, `v_p(m) ≥ 1` (Summe `≥ 10.5`) folgt für `H = gcd(K, N)` (`h ∈ {0..4}`):
  ```text
  |S'| ≤ (4 − h)² + 6 h − 10.5 + net_excess(H) = 5.5 − 2 h + h² + net_excess(H).
  ```
  Für `h ∈ {0, 1, 2}` gilt `|S'| ≤ ⌊7⌋ = 7 < 10`; für `h = 3` erzwingt `off_H ≥ 0` sofort `w_1 ≥ 2` (`v_1 ≥ 6`, `+0.5` Reserve) und `m_2 ≥ 1` (daher `Δ_A, Δ_B ≤ 0` und `k_1 ≤ 2 − ε_Y`), also `|S'| ≤ ⌊8.5 − 0.5 + 1.5⌋ = 9 < 10`; für `h = 4` (`H = K = N`) gelten `w_1 ≥ 4, m_2 ≥ 2, m_p ≥ 1` (`+7.5` Reserve), also `|S'| ≤ ⌊13.5 − 7.5 + 2⌋ = 8 < 10`.

Damit ist Satz 17 über jedem Körper der Charakteristik `2` hergeleitet.

---

## 3. Ausschluss der Grenzfälle `4 + 2 + 4 = 10` in Fall (b) und scharfe Geradenschranken — hergeleitet (Prosa)

Wir schließen nun die beiden Grenzfälle aus `-4.md` §4.2 Punkt 2(i) und Punkt 3(i) aus und gewinnen damit für jede Gerade `L = Z' + s Y'` bzw. `X' + t Y'` (`diag_3`) und `L = Z + s X` (`jordan_2+1`) mit `L ∣ M̃_1` (bzw. `L ∣ M̃_2`) die scharfe Schranke **`|S' ∩ L| ≤ 2 − m_p(L)`**.

### 3.1 `E* = diag_3`: Ausschluss von `L ∣ C_{v_0, 1}, C_{v_0, 2}, C_{v_0, 3}` für `L = Z' + s Y'` (`s ≠ 0`, symmetrisch `X' + t Y'`) — hergeleitet (Prosa)

Angenommen, `L = Z' + s Y'` (`s ≠ 0`, Gerade durch `q_2`) teilt alle drei Kubiken eines `0 ≠ v_0 ∈ span{v^{(1)}, v^{(2)}}`, mit `C_{v_0, 3} = Y' Q_0`, `Q_0 = c X' L` (`c ≠ 0`), `C_{v_0, 1} = L P_1` (`P_1 = u X' Y' + v Y' Z' + w X' Z' ∈ I_2*`) und `C_{v_0, 2} = L X' (a X' + b Y')` (wie in `-4.md` §2.2, Fall (b)). Dann gilt auf `S'`:
```text
Φ̃_3^{(v_0)} = L² X'² · Q_{XY} = 0     mit Q_{XY} := c_3 (a X' + b Y')² + β c² X' Y',
Φ̃_2^{(v_0)} = L² · (c_3 P_1² + α c² Z' Y' X'²) = 0.
```
Da `Q_3` und `Q̃_3` linear unabhängig sind, teilt `L` mindestens eine der beiden nicht (o. B. d. A. `L ∤ Q̃_3`, sonst ersetze `v^{(1)}` durch `v^{(2)}`), sodass `L ∤ Φ̃_3^{(1)}` (`deg 6, mult_{q_2} ≥ 2`, `Φ̃_3^{(1)}(p*) = 0` nach Hilfssatz 16a(3)) und mithin **`|S' ∩ L| ≤ 6 − 2 − m_p(L) = 4 − m_p(L)`** gilt.

1. **Bei `q_3 ∈ P_1` (`|S'| ≥ 9`):** Exakt wie in `-4.md` §2.2 Zeilen 160–162 erzwingt `v_{0, 2}|_{q_3} = 0` entweder `b = 0` (dann spaltet `Q_{XY}` den Faktor `X'` ab und lässt außerhalb `L ∪ {X' = 0}` nur noch eine Gerade `Y' = t X'` mit `≤ 2` Punkten zu, also `|S'| ≤ 2 + 2 + 4 = 8 < 9`) oder `ν_0 = 0`, was via `v_{0, 1}|_{q_3} = 0` sofort `X' ∣ P_1` und damit `Q_0 = c X' L ∣ C_{v_0, 1}, C_{v_0, 2}, C_{v_0, 3} ⇒ r_λ ≤ 2` im Widerspruch zu Satz 8 ergibt.

2. **Bei `q_3 ∉ P_1` (`|S'| ≥ 10`):** Wir unterscheiden die drei erschöpfenden Lagen von `p*` zu `L ∪ {X' = 0}`:
   - **Lage (i): `p* ∉ L ∪ {X' = 0}` (`L(p*) ≠ 0`, `X'(p*) ≠ 0`):** Nach Hilfssatz 16a(3) gelten `Φ̃_3^{(v_0)}(p*) = 0` und `Φ̃_2^{(v_0)}(p*) = 0`. Wegen `L(p*) X'(p*) ≠ 0` erzwingt dies **`Q_{XY}(p*) = 0`**, sodass `p*` auf einer der höchstens zwei Geraden `Y' = t_1 X'`, `Y' = t_2 X'` von `Q_{XY} = 0` liegt — o. B. d. A. auf `Y' = t_1 X'` mit `t_1 := Y'(p*) / X'(p*) ≠ 0` (da `Y'(p*) ≠ 0`). Auf der Geraden `Y' = t_1 X'` gilt `P_1(Z', X', t_1 X') = X' ((v t_1 + w) Z' + u t_1 X')`, und `Φ̃_2^{(v_0)} / (L² X'²) = 0` lautet
     ```text
     c_3 ((v t_1 + w) Z' + u t_1 X')² + α c² t_1 Z' X' = 0.
     ```
     In Charakteristik `2` ist der `Z' X'`-Koeffizient des Quadrats null, also der `Z' X'`-Koeffizient dieser Quadrik genau `α c² t_1 ≠ 0`! Sie ist daher ungleich null, hat höchstens `2` Lösungen in `P¹(F_bar)`, und **`p*` ist eine davon** (`p* ∉ S'`). Auf `Y' = t_1 X'` liegt somit **`≤ 1` Punkt von `S'`**, auf `Y' = t_2 X'` höchstens `2` Punkte (insgesamt `≤ 3` Punkte außerhalb `L ∪ {X' = 0}`), auf `{X' = 0}` höchstens `2` und auf `L` höchstens `4`:
     ```text
     |S'| ≤ 3 + 2 + 4 = 9 < 10,     Widerspruch!
     ```
   - **Lage (ii): `p* ∈ L` (`m_p(L) = 1`):** Wegen `Q_0(p*) = 0` gilt `v_0 ∝ v^{(2)}` (Hilfssatz 16a(2)), also `L ∤ Q̃_3` und `|S' ∩ L| ≤ 4 − 1 = 3` (via `Φ̃_3^{(1)}`). Zusammen mit `≤ 4` außerhalb `L ∪ {X' = 0}` und `≤ 2` auf `{X' = 0}` folgt `|S'| ≤ 4 + 2 + 3 = 9 < 10`, Widerspruch!
   - **Lage (iii): `p* ∈ {X' = 0}` (`m_p(X') = 1`):** Nach Hilfssatz 16a(4) gilt `|S' ∩ {X' = 0}| ≤ 2 − 1 = 1`, also `|S'| ≤ 4 + 1 + 4 = 9 < 10`, Widerspruch!

Damit ist `L ∣ C_{v_0, 1}, C_{v_0, 2}, C_{v_0, 3}` im nicht-kollinearen `diag_3`-Fall für beide Lagen von `q_3` ausgeschlossen.

---

### 3.2 `E* = jordan_2+1`: Ausschluss von `L ∣ C_{v_0, 1}, C_{v_0, 2}, C_{v_0, 3}` für `L = Z + s X` (`s ≠ 0`) — hergeleitet (Prosa)

Angenommen, `L = Z + s X` (`s ≠ 0`, Gerade durch `q_2`) teilt alle drei Kubiken eines `0 ≠ v_0 ∈ span{v^{(1)}, v^{(2)}}`, mit `C_{v_0, 3} = X Q_0`, `Q_0 = c Y L` (`c ≠ 0`), `C_{v_0, 1} = L P_1` (`P_1 = u X Y + v Y Z + w X² ∈ I_2*`) und `C_{v_0, 2} = L Y L_2(X, Y)` (wie in `-4.md` §3.2 Punkt 2). Dann gelten auf `S'` (`|S'| ≥ 10`):
```text
Φ̃_3^{(v_0)} = L² Y² · Q_{XY} = 0     mit Q_{XY} := L_2(X, Y)² + γ c² X Y,
Φ̃_2^{(v_0)} = L² · (P_1² + α c² Z X Y²) = 0,
```
und wieder gilt `|S' ∩ L| ≤ 4 − m_p(L)` (via `Φ̃_3^{(1)}` bzw. `Φ̃_3`, mit `Φ̃_3^{(1)}(p*) = 0` nach Hilfssatz 16a(3)). Die drei Lagen von `p*` zu `L ∪ {Y = 0}` ergeben:
- **Lage (i): `p* ∉ L ∪ {Y = 0}` (`L(p*) ≠ 0`, `Y(p*) ≠ 0`):** Nach Hilfssatz 16a(3) gelten `Φ̃_3^{(v_0)}(p*) = Φ̃_2^{(v_0)}(p*) = 0`, also `Q_{XY}(p*) = 0`, sodass `p*` auf einer der höchstens zwei Geraden `Y = t_1 X`, `Y = t_2 X` liegt, etwa `Y = t_1 X` mit `t_1 := Y(p*) / X(p*) ≠ 0`. Auf `Y = t_1 X` ist `P_1(Z, X, t_1 X) = X (v t_1 Z + (u t_1 + w) X)`, sodass `Φ̃_2^{(v_0)} / (L² X²) = 0` lautet:
  ```text
  (v t_1 Z + (u t_1 + w) X)² + α c² t_1² Z X = 0.
  ```
  Der `Z X`-Koeffizient beträgt exakt `α c² t_1² ≠ 0`; diese nichtnullige Quadrik hat höchstens `2` Lösungen, wovon `p* ∉ S'` eine ist, also **`≤ 1` Punkt von `S'`** auf `Y = t_1 X` und `≤ 2` auf `Y = t_2 X` (`≤ 3` außerhalb `L ∪ {Y = 0}`). Mit `≤ 2` auf `{Y = 0}` und `≤ 4` auf `L` folgt
  ```text
  |S'| ≤ 3 + 2 + 4 = 9 < 10,     Widerspruch!
  ```
- **Lage (ii): `p* ∈ L` (`m_p(L) = 1`):** `|S' ∩ L| ≤ 4 − 1 = 3` liefert `|S'| ≤ 4 + 2 + 3 = 9 < 10`, Widerspruch!
- **Lage (iii): `p* ∈ {Y = 0}` (`m_p(Y) = 1`):** Hilfssatz 16a(4) gibt `|S' ∩ {Y = 0}| ≤ 2 − 1 = 1`, also `|S'| ≤ 4 + 1 + 4 = 9 < 10`, Widerspruch!

---

### 3.3 Folgerung: Vollständige Liste der Teilerschranken im nicht-kollinearen Fall — hergeleitet (Prosa)

Aus §§3.1–3.2, Hilfssatz 16a und `-5.md` §§2.1, 3.2 folgt die vollständige Liste aller irreduziblen Teiler `F` von `Φ̃_2` oder `Φ̃_3` (die auch `G = gcd(M̃_1, M̃_2)` teilen, mit `deg G ≤ 4`):

1. **Bei `E* = diag_3`** (Vergleichsfunktional `L_d(F) = 6 deg F − 3 m_1 − 3 m_2 − 2 m_3 − 2 m_p`):
   - `Y'` (`(1, 1, 0, 0)`): `on(Y') = 0 ≤ 0`;
   - `Z'` (`(0, 1, 1, m_p)`): `on(Z') ≤ 2 − m_p` (`on(Z') ≥ 1 ⇒ Z' ∣ Φ̃_2`; bei `p* ∈ {Z' = 0}` gilt sogar `Z' ∣ Q_3, C_{v_1} ⇒ Z'² ∣ Φ̃_2` automatisch); symmetrisch `X'`;
   - `L_{q_2} = Z' + s Y'` (`(0, 1, 0, m_p)`): teilt `L_{q_2}` nicht `Φ̃_2` oder nicht `Φ̃_2^{(1)}`, folgt `on(L_{q_2}) ≤ 6 − 4 − m_p = 2 − m_p`; andernfalls gibt Fall (a) (wegen `Q̃_3(p*) ≠ 0` und `Φ̃_3^{(1)}(p*) = 0` aus Hilfssatz 16a(2–3)) eine Quadrik, die bei `m_p = 1` in `p*` verschwindet, und Fall (b) mit `L_{q_2} ∤ C_{v_0, 2}` gibt `C_{v_0, 2}|_{L_{q_2}} = 0` (bei `m_p = 1` verschwindend in `p*`), während `L_{q_2} ∣ C_{v_0, 2}` nach §3.1 entfällt. Stets **`on(L_{q_2}) ≤ 2 − m_p ≤ 3 − 2 m_p`** (Überschuss `≤ 0`); symmetrisch `L_{q_1}`;
   - `Q_3` irreduzibel (`deg 2, (1, 1, 1, 1)`): teilt o. B. d. A. nicht `Φ̃_3` (sonst `r_λ ≤ 2`); `C_{v_2} = 0` (`deg 3, (2, 0, 1, 1)`) gibt `on(Q_3) ≤ 6 − (2 + 1 + 1) = 2 ≤ 2` (Überschuss `≤ 0`);
   - **`F_2`** (`deg k ∈ {2, 3, 4}`, `deg_{X'} F_2 = 2`, `m_2 = k − 2`, `F_2 ∤ Φ̃_3`, aus `-5.md` §3.2): `on(F_2) ≤ L_d(F_2) + ((k − 2) − m_1)`; symmetrisch **`F_3`** (`m_1 = k − 2`, `F_3 ∤ Φ̃_2`).

2. **Bei `E* = jordan_2+1`** (Vergleichsfunktional `L_j(F) = 6 deg F − (5/2) w_1 − 3 m_2 − 2 m_p`):
   - `X` (`(1, 1, 0)`): `on(X) = 0 ≤ 0.5`;
   - `Y` (`(2, 0, m_p)`): `on(Y) ≤ 2 − m_p` (`on(Y) ≥ 1 ⇒ Y ∣ Φ̃_3`);
   - `L_{q_2} = Z + s X` (`(0, 1, m_p)`): nach §3.2 und Hilfssatz 16a genau wie oben **`on(L_{q_2}) ≤ 2 − m_p ≤ 3 − 2 m_p`** (Überschuss `≤ 0`);
   - `L_{q_1} = a Y + b X` (`a b ≠ 0`, `(1, 0, m_p)`): teilt `L_{q_1}` nicht `Φ̃_2`, folgt `on(L_{q_1}) ≤ 6 − 2 − 2 m_p = 4 − 2 m_p`; teilt `L_{q_1}` hingegen `Φ̃_2`, so ist `Q_3 = c X L_{q_1}` und `L_{q_1} ∤ Φ̃_3` (wie `-5.md` §2.1, sonst `r_λ ≤ 2`), was `on(L_{q_1}) ≤ 6 − 3 − 2 m_p = 3 − 2 m_p ≤ 4 − 2 m_p` ergibt (Überschuss `≤ +0.5` gegenüber `3.5 − 2 m_p`);
   - `Q_3` irreduzibel (`deg 2, (2, 1, 1)`): über `C_{v_2} = 0` (`deg 3, w_1 ≥ 3, m_p ≥ 1`) bzw. `C_{v_1} = 0` (`deg 3, w_1 ≥ 2, m_2 ≥ 2, m_p ≥ 1`) folgt `on(Q_3) ≤ 2 ≤ 2` (Überschuss `≤ 0`);
   - **Typ A (`F_A`)** (`deg k ∈ {2, 3, 4}`, `deg_Y F_A = 2`, `m_2 = k − 2`, `F_A ∤ Φ̃_3`, aus `-5.md` §3.2): `on(F_A) ≤ L_j(F_A) + ((k − 2) − w_1 / 2)`; **Typ B (`F_B`)** (`deg_Z F_B = 2`, `w_1 ∈ [k − 2, 2(k − 2)]`, `F_B ∤ Φ̃_2`): `on(F_B) ≤ L_j(F_B) + (w_1 / 2 − m_2)`.

---

## 4. Vollständiger Ausschluss aller Zerlegungen `G = gcd(M̃_1, M̃_2)` (Satz 18) — hergeleitet (Prosa)

**Satz 18 (Vollständiger Ausschluss des nicht-kollinearen Falls von `N_2 = 3`) — hergeleitet (Prosa).**
*Über keinem Körper `F` der Charakteristik `2` existiert eine Konfiguration im Restzweig `(R1)–(R9)` mit `N_2 = 3` und nicht kollinearen Punkten `p*, q_1, q_2` — in keinem der drei Unterfälle aus `-4.md` §4.2 (`diag_3` mit `q_3 ∈ P_1`, `diag_3` mit `q_3 ∉ P_1`, und `jordan_2+1`).*

Nach Satz 17 sind `M̃_1` und `M̃_2` linear unabhängig, sodass `G := gcd(M̃_1, M̃_2)` Grad `d ∈ {0, 1, 2, 3, 4}` besitzt (`M̃_1 = G A`, `M̃_2 = G B`, `gcd(A, B) = 1`). Der Fall `d = 0` ist bereits durch Satz 16(3a) ausgeschlossen (`|S'| ≤ 8 < 9`). Wir schließen nun alle `d ∈ {1, 2, 3, 4}` mit der vollständigen Teilerliste aus §3.3 (inkl. `F_2, F_3` bzw. `F_A, F_B`).

### 4.1 `E* = diag_3`, nicht kollinear (`q_3 ∉ P_1` mit `|S'| ≥ 10` und `q_3 ∈ P_1` mit `|S'| ≥ 9`) — hergeleitet (Prosa)

Aus §3.3 und Satz 16(3b) folgt die Grundungleichung (`f_1(m) = f_2(m) = max(0, 3 − m) max(0, 2 − m)`, `f_3(m) = max(0, 2 − m)²`, `f_p(m) = max(0, 1 − m)²`; Minima von `3 m + f_1(m)`, `2 m + f_3(m)`, `2 m + f_p(m)` sind `5, 3, 1`, Summe `14`):
```text
|S'| ≤ 25 − 4 d + d² − (3 m_1 + f_1) − (3 m_2 + f_2) − (2 m_3 + f_3) − (2 m_p + f_p) + excess(G)
     ≤ 11 − 4 d + d² + net_excess(G).
```
Dabei tragen `Z'` und `X'` (markiert durch `ε_Z, ε_X ∈ {0, 1}`) jeweils **Nettoüberschuss `≤ 1`** bei (da bei `p* ∈ {Z' = 0}` der Überschuss `+2` von `Z'` durch die Reserve `+1` aus `2 m_p + f_p(m_p) ≥ 2` auf `+1` sinkt; symmetrisch `X'`), und jeder neue Faktor `F_2, F_3` hat nach `-5.md` §3.2 Überschuss `≤ 0` (außer `k = 3` mit `m_1 = 0` bzw. `m_2 = 0`, der bei `d = 4` entfällt und bei `d = 3` durch die Reserve `+1` in `3 · 0 + f_1(0) = 6` exakt ausgeglichen wird).

- **`d = 1` (`11 − 4 + 1 = 8`):** Bei `ε_X = ε_Z = 0` gilt `|S'| ≤ 8 < 9`. Bei `G = Z'` (symmetrisch `X'`) gilt `m_1 = 0` (`3 · 0 + f_1(0) = 6`, `+1` Reserve), also `|S'| ≤ 8 − 1 + 1 = 8 < 9`.
- **`d = 2` (`11 − 8 + 4 = 7`):** Bei `ε_X + ε_Z ≤ 1` gilt `|S'| ≤ 7 + 1 = 8 < 9`. Bei `ε_X = ε_Z = 1` ist `G = X' Z'`, also `m_3 = 2` (`2 · 2 + f_3(2) = 4`, `+1` Reserve), mithin `|S'| ≤ 7 − 1 + 2 = 8 < 9`.
- **`d = 3` (`11 − 12 + 9 = 8`):** Das Minimum `14` der vier Terme wird nur bei `(m_1, m_2, m_3, m_p) = (1, 1, 1, 0)` angenommen, wo jedoch `off_G = 2² − (2 + 2 + 1 + 1) = −2 < 0` unmöglich ist! Daher liefert `off_G ≥ 0` stets mindestens **`+1` Reserve** über `14` (bei `m_1 = m_2 = 1` sogar `+2` Reserve aus `m_3 ≥ 2, m_p ≥ 1`, bei `m_1, m_2 ≠ 1` ebenfalls `+2` Reserve). Folglich:
  - bei `ε_X + ε_Z ≤ 1`: `|S'| ≤ 8 − 1 + 1 = 8 < 9`;
  - bei `ε_X = ε_Z = 1` (`G = X' Z' L`, `m_3 ≥ 2`): ist `m_1 ≥ 2` oder `m_2 ≥ 2`, geben `m_1 / m_2` (`+1`) und `m_3 ≥ 2` (`+1`) zusammen `+2` Reserve ⇒ `|S'| ≤ 8 − 2 + 2 = 8 < 9`; ist `m_1 = m_2 = 1`, gilt `off_G = 0`, und `Z' ∣ Φ̃_2`, `X' ∣ Φ̃_3` senken `on(L)` auf `≤ 5` (`deg(Φ̃_2 / Z') = 5`), also `|S'| ≤ 0 + (2 − m_p(Z')) + (2 − m_p(X')) + 5 − m_p(L)`: wegen `m_p(G) ≥ 1` (erzwungen durch `off_G = 4 − (2 + 2 + 0 + f_p) ≥ 0`) gilt stets `|S'| ≤ 8 < 9`!
- **`d = 4` (`m_1 ≥ 2, m_2 ≥ 2, m_3 ≥ 1`, zudem `m_3 ≥ 2` oder `m_p ≥ 1` aus `off_G ≥ 0`, Basiswert `25 − 17 = 8`):**
  - *`ε_X = ε_Z = 0`:* Nach §3.3 und `-5.md` §3.2 gilt `excess(G) ≤ 0`, also **`|S'| ≤ 8 < 9`** (sofortiger Widerspruch für **beide** Lagen von `q_3`!).
  - *`ε_Z = 1, ε_X = 0` (symmetrisch `ε_X = 1, ε_Z = 0`):* Schreibe `G = Z' G'` (`deg G' = 3`, `m_1(G') ≥ 2`, `m_2(G') ≥ 1`, `m_3(G') = m_3 − 1`, `Z' ∣ Φ̃_2`, `Φ̌_2 := Φ̃_2 / Z'` von Grad `5` mit Vielfachheiten `≥ (2, 3, 1, 2 − m_p(Z'))`). Wie in `-5.md` §1.2 kann kein Faktor `F_3` (`m_1(F_3) = k − 2`) das Polynom `G'` teilen (sonst `m_1(G') ≤ 1 < 2`).
    - *Fall `p* ∉ {Z' = 0}` (`m_p(Z') = 0`, `on(Z') ≤ 2`):* Bei `m_3 ≥ 2` gibt `Φ̃_3` (gültig auch für `F_2 ∣ G'`) `on(G') ≤ 18 − 8 − 2 − 2 − 2 m_p = 6 − 2 m_p` und `off_G ≤ 1 − f_p(m_p)`, also `|S'| ≤ (1 − f_p) + 2 + (6 − 2 m_p) ≤ 8 < 9`. Bei `m_3 = 1` erzwingt `off_G = 1 − 1 − f_p ≥ 0` sofort `m_p(G') = m_p ≥ 1` und `off_G = 0`: dann gibt `Φ̃_3` (falls `F_2 ∣ G'`) bzw. `Φ̌_2` (falls `F_2 ∤ G'`) stets `on(G') ≤ 6`, also **`|S'| ≤ 0 + 2 + 6 = 8 < 9`**!
    - *Fall `p* ∈ {Z' = 0}` (`m_p(Z') = 1`, `on(Z') ≤ 1`, `Z' ∣ Q_3`, `Z'² ∣ Φ̃_2`):* Bei `m_3 ≥ 2` gibt `Φ̃_3` sofort `on(G') ≤ 6`, also `|S'| ≤ 1 + 1 + 6 = 8 < 9`. Bei `m_3 = 1` (`off_G = 0`) gibt `Φ̃_3` (auch für `F_2 ∣ G'`) `on(G') ≤ 18 − 8 − 2 = 8`, also **`|S'| ≤ 0 + 1 + 8 = 9`** — für **`q_3 ∉ P_1`** (`|S'| ≥ 10`) bereits ein Widerspruch! Für **`q_3 ∈ P_1`** (`|S'| ≥ 9`) erzwingt Gleichheit `9` sofort `m_1 = m_2 = 2, m_3 = 1`, `G'(q_3) ≠ 0`, `A = X', B = Z'`, `M̃_2 = Z'² G'`, also wie in Satz 14 `L_ν ∥ Z'` und `e'_{02}(v_2) = 0`. Da `p* ∈ {Z' = 0}` zudem `C_{v_2}(p*) = (μ + 1) X'(p*) Y'(p*) (e'_{01}(v_2) X'(p*) + e'_{02}(v_2) Y'(p*)) = 0` erfüllt, folgt auch `e'_{01}(v_2) = 0`, also `Z' ∣ C_{v_2}` und (wegen `Z' ∣ Q_3`) **`Z'² ∣ Φ̃_3`**! Der Quotient `Φ̃_3 / Z'²` hat Grad `4` und `mult_{q_1} ≥ 4`; Bézout mit `G'` (`deg 3, m_1 ≥ 2`, einschließlich `F_2` vom Grad `3` oder `Y' F_2` vom Grad `2`) ergibt `on(G') ≤ 4 · 3 − 4 · 2 = 4`, also **`|S'| ≤ 0 + 1 + 4 = 5 < 9`**!
  - *`ε_X = ε_Z = 1` (`G = X' Z' G''`, `deg G'' = 2`, `m_1(G'') ≥ 1, m_2(G'') ≥ 1`):* Kein Faktor `F_2` (`m_2 = 0`) oder `F_3` (`m_1 = 0`) kann `G''` teilen. Über `Φ̌_2 = Φ̃_2 / Z'` gilt `on(G'') ≤ 10 − 2 − 3 − (2 − m_p(Z')) m_p(G'') ≤ 5 − (2 − m_p(Z')) m_p(G'')`.
    - Ist `p* ∉ {Z' = 0} ∪ {X' = 0}`, folgt für `m_p = 0` (`off_G = 0`) `|S'| ≤ 0 + 2 + 2 + 5 = 9` und für `m_p ≥ 1` `|S'| ≤ 1 + 2 + 2 + 3 = 8 < 9`.
    - Ist `p* ∈ {Z' = 0}` (`on(Z') ≤ 1`, symmetrisch `p* ∈ {X' = 0}`), folgt `|S'| ≤ 1 + 1 + 2 + 5 = 9`.
    - Für **`q_3 ∉ P_1`** (`|S'| ≥ 10`) ist `9 < 10` bereits ein Widerspruch! Für **`q_3 ∈ P_1`** (`|S'| ≥ 9`) erzwingen `Z' ∣ C_{v_1}` und `X' ∣ C_{v_2}` wie in Satz 14 `s_1 = 0` oder `s_2 = 0`: bei `s_2 = 0` (symmetrisch `s_1 = 0`) gilt `e'_{02}(v_2) = 0`, was auf `{Z' = 0}` entweder `on(Z') ≤ 1` (bei `p* ∉ {Z' = 0}`, also `|S'| ≤ 8 < 9`) oder `Z' ∣ C_{v_2}, Q_3 ⇒ Z'² ∣ Φ̃_3` (sofort erzwungen bei `p* ∈ {Z' = 0}` über `C_{v_2}(p*) = 0`!) nach sich zieht; dann hat `Φ̃_3 / (X' Z'²)` Grad `3` und `mult_{q_1} ≥ 3`, also `on(G'') ≤ 6 − 3 = 3` und **`|S'| ≤ 1 + 2 + 2 + 3 = 8 < 9`**!

---

### 4.2 `E* = jordan_2+1`, nicht kollinear (`|S'| ≥ 10`) — hergeleitet (Prosa)

Aus §3.3 und Satz 16(3b) folgt die Grundungleichung (`g̃_1(w_1) := (5/2) w_1 + ⌈max(0, 5 − w_1) max(0, 4 − w_1) / 2⌉ ≥ 8`, `g̃_2(m_2) := 3 m_2 + max(0, 2 − m_2) max(0, 3 − m_2) ≥ 5`, `g̃_p(m_p) := 2 m_p + max(0, 1 − m_p)² ≥ 1`, Summe `≥ 14`):
```text
|S'| ≤ 25 − 4 d + d² − g̃_1(w_1) − g̃_2(m_2) − g̃_p(m_p) + excess(G)
     ≤ 11 − 4 d + d² + net_excess(G).
```
Hier hat `Y` (`ε_Y ∈ {0, 1}`) Nettoüberschuss `≤ 1` (bei `p* ∈ {Y = 0}` senkt `g̃_p(m_p) ≥ 2` den Überschuss `+2` auf `+1`), jede Gerade `L_{q_1}` (`w_1 = 1, m_2 = 0`, Anzahl `k_1`) hat Überschuss `+0.5`, und die neuen Faktoren `F_A, F_B` aus `-5.md` §3.2 haben für `k = 2` Überschuss `≤ 0` (und liefern als `G = F_A, F_B` für `d ∈ {3, 4}` bereits `|S'| ≤ 9 < 10`).

- **`d = 1` (`8`):** `net_excess ≤ 1` (`Y` oder `L_{q_1}`), also `|S'| ≤ 8 + 1 = 9 < 10`.
- **`d = 2` (`7`):** `net_excess ≤ 1 + 0.5 = 1.5` (`Y` + `L_{q_1}`), also `|S'| ≤ ⌊8.5⌋ = 8 < 10`.
- **`d = 3` (`8`):**
  - Tritt `F_A` oder `F_B` auf: für `k = 3` (`G = F_A, F_B`) gilt nach `-5.md` §3.2 `|S'| ≤ 8 < 10`; für `k = 2` (`G = F · L`) hat `F` Überschuss `≤ 0` und `L` Nettoüberschuss `≤ 1`, also `|S'| ≤ 9 < 10`.
  - Sonst ist `net_excess ≤ ε_Y + 0.5 k_1`: für `ε_Y + 0.5 k_1 ≤ 1.5` folgt `|S'| ≤ ⌊9.5⌋ = 9 < 10`. Die einzige Kombination mit `ε_Y + 0.5 k_1 = 2` ist `G = Y L_1 L_2` (`k_1 = 2`, `ε_Y = 1`), wo `m_2(G) = 0` (`g̃_2(0) = 6`, `+1` Reserve) und `w_1(G) = 4` (`g̃_1(4) = 10`, `+2` Reserve) sofort `|S'| ≤ 8 − 3 + 2 = 7 < 10` ergeben!
- **`d = 4` (`w_1 ≥ 3`, `m_2 ≥ 2`):** Wie in `-5.md` §3.2 erzwingt `w_1 = 3` über `off_G ≥ 0` zwingend `m_p ≥ 1`, sodass `g̃_1 + g̃_2 + g̃_p ≥ 8.5 + 6 + 2 = 16.5` (und bei `w_1 ≥ 4`: `≥ 10 + 6 + 1 = 17`), der Basiswert also stets **`≤ 25 − 16.5 = 8.5`** beträgt.
  - *`ε_Y = 0`:* Für `G = F_A` (`k = 4, w_1 = 3`) gilt nach `-5.md` §3.2 bereits `|S'| ≤ 9 < 10`; `F_A` mit `k = 3, w_1 ≤ 1` und `F_B` mit `k = 3, m_2 = 0` sind bei `d = 4` unmöglich (ebd.), sodass alle neuen Faktoren Überschuss `≤ 0` besitzen. Wegen `m_2(G) ≥ 2` und `m_2(L_{q_1}) = 0` treten höchstens `k_1 ≤ 2` Geraden `L_{q_1}` auf (Überschuss `≤ 1`), also **`|S'| ≤ ⌊8.5 + 1⌋ = 9 < 10`**!
  - *`ε_Y = 1` (`G = Y G'`, `deg G' = 3`, `w_1(G') = w_1 − 2 ≥ 1`, `m_2(G') = m_2 ≥ 2`, `Y ∣ Φ̃_3`, `Φ̌_3 := Φ̃_3 / Y` von Grad `5` mit `(w_1, m_2, m_p) ≥ (4, 2, 2 − m_p(Y))`):*
    Für jeden Faktor `F` von `G'` vergleichen wir `on(F)` mit dem Mittel `(1/2) Φ̃_2 + (1/2) Φ̌_3`:
    ```text
    L̃_j(F) := (11/2) deg F − 2 w_1(F) − 3 m_2(F) − (2 − m_p(Y) / 2) m_p(F).
    ```
    Geprüft je Teilertyp: `G_0`, `X` (`0 ≤ 0.5`), `Y` wiederholt (`0 ≤ 1.5 − (2 − m_p/2) m_p`), `Q_3` (`2 ≤ 2 + m_p(Y)/2`), `F_B` (`Φ̃_2`-Überschuss `k/2 − m_2(F_B) ≤ 0`, da `m_2(F_B) ≥ 2` für `k = 3` und `m_2(F_B) ≥ 1` für `k = 2`), `F_A` (`Φ̌_3`-Überschuss `(k − 4)/2 + (m_p(Y)/2) m_p(F_A) ≤ 0` für `k = 2`, da `m_p(F_A) ≤ 1`, während `k = 3` wegen `m_2(F_A) = 1 < 2 ≤ m_2(G')` unmöglich ist!) haben sämtlich **Überschuss `≤ 0`**! Nur höchstens ein `L_{q_1}` (da `m_2(G') ≥ 2 ⇒ k_1 ≤ 1`) oder `L_{q_2, p}` (`m_p(Y) = 0`, `m_p(G') ≥ 1`) hat Überschuss `+0.5`!
    Damit folgt mit `L̃_j(G') ≤ 16.5 − 2 w_1(G') − 3 · 2 − (2 − m_p(Y)/2) m_p(G')`:
    - *`w_1 = 3` (`w_1(G') = 1`, `off_G = 0`, `m_p(G) ≥ 1`):*
      - Bei `p* ∉ {Y = 0}` (`on(Y) ≤ 2`, `m_p(G') ≥ 1`): `L̃_j(G') ≤ 8.5 − 2 = 6.5`; tritt höchstens einer der beiden `+0.5`-Faktoren (`L_{q_1}` oder `L_{q_2, p}`) auf, gilt `|S'| ≤ 0 + 2 + ⌊6.5 + 0.5⌋ = 9 < 10`; treten beide zugleich auf (`G' = L_{q_1} L_{q_2, p} L_3` mit `m_2(L_3) = 1`, also `L_3 ∈ {X, L_{q_2}}`), gilt direkt `on(G') ≤ 4 + 1 + 2 = 7`, mithin `|S'| ≤ 0 + 2 + 7 = 9 < 10`.
      - Bei `p* ∈ {Y = 0}` (`on(Y) ≤ 1`, `m_p(Y) = 1`, daher `L_{q_2, p} ∤ G'`): ist `k_1 = 0`, gilt `|S'| ≤ 0 + 1 + ⌊8.5⌋ = 9 < 10`; ist `k_1 = 1` (`G' = L_{q_1} H`, `deg H = 2`), erzwingen `w_1(G') = 1` und `m_2(G') ≥ 2` sofort `w_1(H) = 0, m_2(H) = 2`, sodass `H` aus zwei Geraden `L'_{q_2}, L''_{q_2}` besteht (`on ≤ 2` je Gerade), also `|S'| ≤ 0 + 1 + 4 + 2 + 2 = 9 < 10`!
    - *`w_1 ≥ 4` (`w_1(G') ≥ 2`, `L̃_j(G') ≤ 6.5 − (2 − m_p(Y)/2) m_p(G')`):*
      - Bei `p* ∈ {Y = 0}` (`on(Y) ≤ 1`, `off_G ≤ 1`): `|S'| ≤ 1 + 1 + ⌊6.5 + 0.5⌋ = 9 < 10`.
      - Bei `p* ∉ {Y = 0}` (`on(Y) ≤ 2`): bei `m_p(G) = 0` ist `off_G = 0` und `L_{q_2, p} ∤ G'`, also `|S'| ≤ 0 + 2 + ⌊6.5 + 0.5⌋ = 9 < 10`; bei `m_p(G) ≥ 1` ist `m_p(G') ≥ 1`, was `L̃_j(G')` auf `≤ 4.5` drückt, also `|S'| ≤ 1 + 2 + ⌊4.5 + 1⌋ = 8 < 10`!

In allen Fällen entsteht ein Widerspruch, was Satz 18 herleitet.

---

## 5. Rechnerprüfung — hergeleitet (Prosa)

*(Die nachstehenden Rechnerläufe über `GF(64)` sowie die ganzzahligen Erschöpfungsprüfungen kontrollieren ausschließlich explizite algebraische Identitäten und die Ungleichungen aus §§1–4; sie werden an keiner Stelle als Argument für allgemeine Körper der Charakteristik `2` verwendet.)*

Skript: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-6-pruefung.py` (nur Python-Standardbibliothek: `math`, `random`, `time`).

- **Befehl:** `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-6-pruefung.py`
- **Exitcode:** `0`
- **Laufzeit:** `0.530 s`
- **sha256:** `5d7a3fc0672c4e275beec679c99d7cba1b1c4c2c020f7410ca1f9309957dbf1b`

Vollständige Ausgabe:

```text
=== Part 1: Hilfssatz 16a (phi_{p*} and vanishing at p*) ===
  1a) GF(64) verified: phi_{p*}(w|_{p*}) = (D p*^[2]).Q*(p*)^[2] == C_w(p*)^2 (diag_3 & jordan_2+1)

=== Part 2: Proportionality branch c_1 M1t + c_2 M2t == 0 (all D & gcd(K, N)) ===
  2a) diag_3 proportionality (D=Z', D=Y', c1*c2!=0 and c2=0): 0 survivors >= 9 (all <= 8 < 9)
  2b) jordan_2+1 proportionality (D=Y, D=X, all (c1,c2)): 0 survivors >= 10 (all <= 9 < 10)

=== Part 3: Non-collinear G = G_0 * G_bad (complete -5.md divisor list) ===
  3a) diag_3 non-collinear: q_3 not in P_1 (thr=10) -> 0 survivors; q_3 in P_1 (thr=9) -> only d=4 cases resolved by L_nu / s1*s2=0
  3b) jordan_2+1 non-collinear (thr=10): 0 survivors (all <= 9 < 10 for p* off and on Y=0)

=== Part 4: Fall (b) boundary 4 + 2 + 4 -> 3 + 2 + 4 = 9 < 10 (GF(64)) ===
  4a) GF(64) verified: on Y'=t_1 X' (resp. Y=t_1 X), nonzero quadric has Z'X' (ZX) coeff != 0 and vanishes at p* (25/25 each)

All assertions passed. Total runtime: 0.530 s
```

---

## 6. Ergebnistabelle der drei Zweige aus §4.2 — hergeleitet (Prosa)

| Zweig aus `antigravity-char2-r0-sieben-4.md` §4.2 | Schwelle `|S'|` | Ergebnis über jedem Körper `F` (`char F = 2`) | Tragende Abschnitte (inkl. `-5.md`-Teiler) | Marke |
|---|---|---|---|---|
| 1. `E* = diag_3`, nicht kollinear, `q_3 ∈ P_1` | `≥ 9` | **Ausgeschlossen:** Proportionalitätszweig `|S'| ≤ 8 < 9` (`Y' ∣ M̃_1`, `K(p*) = 0`, `N_3 = M̃_1 / (Z' Y')`), Fall (b) `|S'| ≤ 8 < 9` (`b = 0` oder `r_λ ≤ 2`), alle `G` (`d = 0..4`) `|S'| ≤ 8 < 9` (bei `d = 4` über `L_ν / s_1 s_2 = 0`, `Z'² ∣ Φ̃_3`). Keine fehlende Aussage. | Hilfssatz 16a, §2.2, §3.1, §4.1 | hergeleitet (Prosa) |
| 2. `E* = diag_3`, nicht kollinear, `q_3 ∉ P_1` | `≥ 10` | **Ausgeschlossen:** Proportionalitätszweig `|S'| ≤ 8 < 10`, Fall (b)-Grenzfall `4 + 2 + 4 → 3 + 2 + 4 = 9 < 10` (bzw. `4 + 2 + 3 = 9`, `4 + 1 + 4 = 9` via `φ_{p*}`), alle `G` (`d = 0..4`) `|S'| ≤ 9 < 10`. Keine fehlende Aussage. | Hilfssatz 16a, §2.2, §3.1, §4.1 | hergeleitet (Prosa) |
| 3. `E* = jordan_2+1`, nicht kollinear (`Z(E*) ∩ P_1 = ∅`) | `≥ 10` | **Ausgeschlossen:** Proportionalitätszweig `|S'| ≤ 9 < 10` (`X ∣ M̃_1`, `K(p*) = 0`, `N_3 = M̃_1 / (X Y)`), Fall (b)-Grenzfall `4 + 2 + 4 → 3 + 2 + 4 = 9 < 10` (bzw. `4 + 2 + 3 = 9`, `4 + 1 + 4 = 9` via `φ_{p*}`), alle `G` (`d = 0..4`, inkl. `d = 4, ε_Y = 1`) `|S'| ≤ 9 < 10`. Keine fehlende Aussage. | Hilfssatz 16a, §2.3, §3.2, §4.2 | hergeleitet (Prosa) |

Zusammen mit den Sätzen 14 und 15 (in der reparierten Fassung aus `antigravity-char2-r0-sieben-5.md`) ist damit der gesamte Fall `N_2 = 3` im Restzweig `r_0 = 7` über jedem Körper der Charakteristik `2` ausgeschlossen; im Restzweig verbleiben `N_2 ∈ {1, 2}`.
