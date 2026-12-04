Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r_0 = 7`, Fall `N_2 = 3`: Reparatur der Teilerklassifikation in den Sätzen 14–16

## Überblick: Befund und Reparaturübersicht — übernommen (antigravity-char2-r0-sieben-4.md §§2–4, pruefung-char2-r0-sieben-4.md)

Die Lesung `pruefung-char2-r0-sieben-4.md` zu `antigravity-char2-r0-sieben-4.md` (PR 459) benennt eine Lücke in der Klassifikation der irreduziblen Teiler von `Φ̂_2` und `Φ̂_3` in §2.2 (Satz 14) und §3.2 (Satz 15): In Charakteristik `2` erzwingt das Verschwinden **einer** partiellen Ableitung (etwa `∂_{X'} F = 0`) nicht `F ∈ F_bar[Z', Y']`, sondern lediglich `F ∈ F_bar[Z', Y', X'²]` (z. B. die irreduzible Quadrik `X'² + Z' Y'`, und analog `Y² + Z X` bei `jordan_2+1`). Darüber hinaus benennt die Lesung eine kleinere Begründungslücke in §2.1 (`D = Y'`, reduzibles `K_2`) und lässt offen, ob Satz 16 (§4) von derselben Teilerklassifikationslücke betroffen ist.

Im Folgenden wird die Lücke für alle drei Punkte vollständig aufgearbeitet (über jedem Körper `F` der Charakteristik `2`, unter Beibehaltung der Notation aus `antigravity-char2-r0-sieben-4.md`, ohne Änderungen an der alten Datei):

| Gegenstand | Befund / Reparatur | Marke |
|---|---|---|
| Satz 14 (§2, `diag_3`, kollinear, `q_3 ∉ P_1` und `q_3 ∈ P_1`) | Vollständige Klassifikation über `deg_{X'}(Φ̂_2) ≤ 2`, `deg_{Z'}(Φ̂_3) ≤ 2`; alle neuen Faktoren (`deg F ∈ {2, 3, 4}`, `m_2(F) = k − 2` bzw. `m_1(F) = k − 2`) erhalten scharfe Schranken; Grundungleichung und alle Fälle `d = 0..4` liefern weiter `|S| < 11` bzw. `< 10` (§1.1–1.2); kleinere Lücke in §2.1 (`D = Y'`, reduzibles `K_2`) ergänzt (§1.3). | hergeleitet (Prosa) |
| Satz 15 (§3, `jordan_2+1`, kollinear, `|S| = 11`) | Vollständige Klassifikation über `deg_Y(Φ̂_2) ≤ 2`, `deg_Z(Φ̂_3) ≤ 2`; beide neuen Typen A (`m_2(F) = k − 2`) und B (`w_1(F) ∈ [k − 2, 2(k − 2)]`) liefern weiter `|S| ≤ 10 < 11` für alle `d = 0..4` inkl. `d = 4, ε_Y = 1` (§2.1–2.2); ergänzende Reparaturen zu §3.1 (`D = X`, `D = Y`) und §3.2 Punkt 3 (`L_{q_1} ∣ Q_3`) eingefügt (§2.1, §2.3). | hergeleitet (Prosa) |
| Satz 16 (§4, nicht kollinear) | Satz 16 (§4.1) selbst hat die Lücke **nicht** (Satz 16(3b) setzt Teilerfremdheit zu `Φ̃_2, Φ̃_3` voraus); zudem gelten dieselben Gradbeschränkungen `deg ≤ 2`, sodass Satz 16(3b) auf die neuen Faktoren erweitert wird (`|S'| ≤ 8 < 9` für `diag_3`, `|S'| ≤ 9 < 10` für `jordan_2+1`) und die Bemerkung in §4.2 Punkt 1 bestehen bleibt (§3). Die in §4.2 benannten Restzweige bleiben `offen`. | hergeleitet (Prosa) |

---

## 1. Reparatur von Satz 14 (`N_2 = 3`, `E* = diag_3`, kollinear) — hergeleitet (Prosa)

Wir arbeiten in den `diag_3`-Koordinaten `(Z', X', Y')` aus `-4.md` §2 mit `q_1 = [1:0:0]`, `q_2 = [0:1:0]`, `q_3 = [0:0:1]`, `L_0 = {Y' = 0}`, `I_2* = span{X' Y', Y' Z', X' Z'}` und den Grad-5-Polynomen
```text
Φ̂_2 = c_3 Y' M_1² + α Z' Q_3²     (mults ≥ (1, 3, 2), ∂_{X'} Φ̂_2 = 0, ∂_{Z'} Φ̂_2 = α Q_3² ≠ 0),
Φ̂_3 = c_3 Y' M_2² + β X' Q_3²     (mults ≥ (3, 1, 2), ∂_{Z'} Φ̂_3 = 0, ∂_{X'} Φ̂_3 = β Q_3² ≠ 0),
M̃_1 = Y' M_2 Q̃_3 + Q_3 C_{w_2}   (mults ≥ (3, 2, 2)),
M̃_2 = Y' M_1 Q̃_3 + Q_3 C_{w_1}   (mults ≥ (2, 3, 2)).
```
Hier gilt `|S| = 11` bei `q_3 ∉ P_1` und `|S| = 10` bei `q_3 ∈ P_1`.

### 1.1 Vollständige Teilerklassifikation von `Φ̂_2` und `Φ̂_3` — hergeleitet (Prosa)

**Beobachtung (Gradbeschränkung in `X'` bzw. `Z'`).**
Da `M_1` eine Quadrik mit `M_1(q_2) = 0` ist, gilt `[X'²] M_1 = 0`, also `deg_{X'}(M_1) ≤ 1` und `deg_{X'}(M_1²) ≤ 2`. Da `Q_3 ∈ I_2* = span{X' Y', Y' Z', X' Z'}` gilt, folgt ebenso `deg_{X'}(Q_3) ≤ 1` und `deg_{X'}(Q_3²) ≤ 2`. Mithin gilt
```text
deg_{X'}(Φ̂_2) ≤ 2     und symmetrisch     deg_{Z'}(Φ̂_3) ≤ 2.
```

**Satz 14-Ergänzung A (Vollständige Klassifikation der irreduziblen Teiler von `Φ̂_2` und `Φ̂_3`).**
*Jeder irreduzible homogene Faktor `F ≠ Y'` von `Φ̂_2` (Grad `k ∈ {1, 2, 3, 4, 5}`) gehört zu genau einer der folgenden drei Klassen:*
1. *`∂_{X'} F ≠ 0`: Dann gilt `F² ∣ Φ̂_2` (aus `0 = ∂_{X'}(F H) = (∂_{X'} F) H + F (∂_{X'} H)` wegen Irreduzibilität von `F`), also `F ∣ ∂_{Z'} Φ̂_2 = α Q_3²` und damit `F ∣ Q_3`. Folglich ist `F ∈ {X', L_{q_1}, Q_3 (irreduzibel)}`.*
2. *`∂_{X'} F = 0` und `deg_{X'} F = 0`: Dann liegt `F` in `F_bar[Z', Y']` und ist als irreduzibles homogenes Polynom in zwei Variablen linear, also `F ∈ {Z', L_{q_2}}`.*
3. *`∂_{X'} F = 0` und `deg_{X'} F > 0` (**Typ `F_2`**): Da `∂_{X'} F = 0` in Charakteristik `2` ausschließlich gerade `X'`-Exponenten zulässt und `deg_{X'}(Φ̂_2) ≤ 2` gilt, erzwingt dies **`deg_{X'} F = 2`**. Daher hat `F` die eindeutige Gestalt*
   ```text
   F = X'² A_{k-2}(Z', Y') + B_k(Z', Y')
   ```
   *mit `k ∈ {2, 3, 4, 5}`, homogenen Polynomen `A_{k-2}, B_k ≠ 0` (Grade `k − 2` und `k`) und `gcd(A_{k-2}, B_k) = 1`. Insbesondere enthält `Φ̂_2` wegen `deg_{X'}(Φ̂_2) ≤ 2` **höchstens einen** Faktor vom Typ `F_2` (und diesen höchstens einfach).*

*Für jeden irreduziblen Faktor `F` vom Typ `F_2` gelten:*
- *(i) Exakte Vielfachheit in `q_2 = [0:1:0]`: **`m_2(F) = k − 2`**.*
- *(ii) **`∂_{Z'} F ≠ 0`** und **`F ∤ Φ̂_3`**.*
- *(iii) **`|S ∩ {F = 0}| ≤ 5 k − 3 m_1(F) − m_2(F) − 2 m_3(F)`**.*

*Symmetrisch besteht die vollständige Liste der irreduziblen Faktoren `F ≠ Y'` von `Φ̂_3` aus `{Z', X', L_{q_2}, L_{q_1}, Q_3}` zusammen mit höchstens einem Faktor **`F` vom Typ `F_3`**: `F = Z'² A_{k-2}(X', Y') + B_k(X', Y')` (`k ∈ {2, 3, 4, 5}`, `deg_{Z'} F = 2`), für den gelten: **`m_1(F) = k − 2`**, **`∂_{X'} F ≠ 0`**, **`F ∤ Φ̂_2`** und **`|S ∩ {F = 0}| ≤ 5 k − m_1(F) − 3 m_2(F) − 2 m_3(F)`**.*

*Herleitung von (i)–(iii).*
- Zu (i): Dehomogenisieren bei `q_2 = [0:1:0]` (`X' = 1`) ergibt `F(Z', 1, Y') = A_{k-2}(Z', Y') + B_k(Z', Y')`. Da `A_{k-2} ≠ 0` homogen vom Grad `k − 2` und `B_k` homogen vom Grad `k > k − 2` ist, lautet der kleinste homogene Anteil genau `A_{k-2}(Z', Y') ≠ 0`, also `m_2(F) = k − 2`.
- Zu (ii): Wäre `∂_{Z'} F = 0` zusätzlich zu `∂_{X'} F = 0`, so enthielte jedes Monom von `F` nur gerade Exponenten von `Z'` und `X'`. Bei geradem `k ∈ {2, 4}` wäre dann auch jeder `Y'`-Exponent gerade, also `F` ein Quadrat über `F_bar` (reduzibel); bei ungeradem `k ∈ {3, 5}` wäre jeder `Y'`-Exponent ungerade, also `Y' ∣ F` im Widerspruch zur Irreduzibilität von `F ≠ Y'`. Somit gilt `∂_{Z'} F ≠ 0`. Teilte nun `F` das Polynom `Φ̂_3`, so erzwänge `∂_{Z'} Φ̂_3 = 0` wie oben `F² ∣ Φ̂_3`, also `F ∣ ∂_{X'} Φ̂_3 = β Q_3²` und damit `F ∣ Q_3`. Das ist unmöglich, weil `deg_{X'} F = 2 > 1 ≥ deg_{X'} Q_3` gilt. Also `F ∤ Φ̂_3`.
- Zu (iii): Da `F` irreduzibel ist und `Φ̂_3` (Grad `5`, Vielfachheiten `≥ (3, 1, 2)`) nicht teilt, liefert der Satz von Bézout unmittelbar `|S ∩ {F = 0}| ≤ 5 k − 3 m_1(F) − m_2(F) − 2 m_3(F)`.

Die symmetrische Aussage für `Φ̂_3` folgt durch Vertauschen von `(Z', q_1, M_1, α)` mit `(X', q_2, M_2, β)`.

*(Hinweis: Für Teiler von `G = gcd(M̃_1, M̃_2)` vom Grad `d ≤ 4` treten ausschließlich Faktoren mit `k ∈ {2, 3, 4}` auf.)*

---

### 1.2 Schranken, Grundungleichung und alle Fälle `d ∈ {0, 1, 2, 3, 4}` — hergeleitet (Prosa)

Sei `G = G_0 · G_{bad}` (`deg G = d ∈ {0, 1, 2, 3, 4}`) mit den alten Faktoren `{Y', Z', X', L_{q_2}, L_{q_1}, Q_3}` (unveränderte Schranken aus `-4.md` §2.2) sowie nun möglichen Faktoren vom Typ `F_2` und/oder Typ `F_3` (`k ∈ {2, 3, 4}`).

Wir vergleichen die Schranke (iii) eines Faktors `F` vom Typ `F_2` mit dem Term der Grundungleichung `5 k − 2 m_1(F) − 2 m_2(F) − 2 m_3(F)`:
```text
on(F) ≤ 5 k − 3 m_1(F) − m_2(F) − 2 m_3(F)
      = (5 k − 2 m_1(F) − 2 m_2(F) − 2 m_3(F)) + Δ(F),
```
mit dem Überschuss
```text
Δ(F) := m_2(F) − m_1(F) = (k − 2) − m_1(F).
```
*(Wiederholte Faktoren in `G`: Wegen `deg F = k ≥ 2` und `deg G ≤ 4` kann `F² ∣ G` nur für `k = 2, d = 4` mit `G = F²` eintreten. Dort gilt `m_2(F) = 0`, also `m_2(G) = 0 < 2`, was bei `d = 4` unmöglich ist; zudem ist `5 k − 2(m_1 + m_2 + m_3) ≥ 10 − 2(1 + 0 + 1) = 6 > 0`.)*

Wir werten `Δ(F)` für alle `k ∈ {2, 3, 4}` aus (symmetrisch `Δ(F) = (k − 2) − m_2(F)` für Typ `F_3`):
1. **`k = 2`:** `m_2(F) = 0`, also **`Δ(F) = −m_1(F) ≤ 0`** (kein Überschuss).
2. **`k = 3`:** `m_2(F) = 1`, also `Δ(F) = 1 − m_1(F)`:
   - Bei `m_1(F) ≥ 1` gilt **`Δ(F) ≤ 0`** (kein Überschuss).
   - Bei **`m_1(F) = 0`** gilt `Δ(F) = +1`. Wegen `deg F = 3` kommt nur `d ∈ {3, 4}` in Betracht:
     - Bei `d = 4` (`G = F · L`, `deg L = 1`) gilt `m_1(G) = 0 + m_1(L) ≤ 1 < 2`, Widerspruch zu `m_1(G) ≥ 2` (aus `deg A = deg B = 1`, `mult_{q_1}(M̃_1) ≥ 3`).
     - Bei `d = 3` ist `G = F` irreduzibel, also `ε_X = ε_Z = 0` und kein Faktor `F_3`. Wegen `m_1(G) = 0` liefert `2 m_1 + f_1(0) = 6` eine Reserve `+2` gegenüber dem Minimum `4`, sodass die Grundungleichung **`|S| ≤ (14 − 15 + 9) − 2 + 1 = 7 < 10`** ergibt!
3. **`k = 4`:** Dann gilt `d = 4`, `G = F` irreduzibel (`ε_X = ε_Z = 0`), also zwingend `m_1(F) = m_1(G) ≥ 2`, `m_2(F) = 2`, `m_3(F) = m_3(G) ≥ 1`. Damit gilt **`Δ(F) = 2 − m_1(F) ≤ 0`** (kein Überschuss)!

**Folgerung für `d = 0, 1, 2, 3`:**
Abgesehen von dem bereits ausgeschlossenen Einzelfall `G = F` (`k = 3`, `m_1 = 0` bzw. `m_2 = 0`, `|S| ≤ 7 < 10`) tragen sämtliche Faktoren vom Typ `F_2` und `F_3` **Überschuss `≤ 0`** zur Grundungleichung bei. Alle Schranken für `d ∈ {0, 1, 2, 3}` aus `-4.md` §2.3 bleiben daher wörtlich gültig (`|S| ≤ 9 < 10`).

**Prüfung aller Unterfälle bei `d = 4` (`m_1 ≥ 2`, `m_2 ≥ 2`, `m_3 ≥ 1`):**

- **Fall `ε_X = ε_Z = 0`:**
  Da jeder Faktor vom Typ `F_2` oder `F_3` mit `d = 4` Überschuss `Δ ≤ 0` besitzt, liefert die Grundungleichung wie in `-4.md` §2.3 **`|S| ≤ 14 − 20 + 16 = 10`**.
  - Für **`q_3 ∉ P_1`** (`|S| = 11`) ist dies bereits ein Widerspruch (`10 < 11`).
  - Für **`q_3 ∈ P_1`** (`|S| = 10`) erfordert Gleichheit `10` zwingend `m_1(G) = 2`, `m_2(G) = 2`, `m_3(G) = 1` (also `off_G = 1 − f_3(1) = 0`, `A = X'`, `B = Z'`, `M̃_1 = X' G`, `M̃_2 = Z' G` und `T_{q_3}(G) = L_ν`) sowie **Reserve `0` in jedem Faktor von `G`**.
    - Ein Faktor `F_2` mit `k = 2` (`m_2(F_2) = 0`) erzwänge für den Grad-2-Kofaktor `H = G / F_2` entweder `m_2(H) = 2` (für irreduzibles `F_3` unmöglich, da `m_2(F_3) ≤ 1`; sonst erzwingt `m_1(H) + m_2(H) ≥ 3` mit `m_2(H) = 2` entweder `Y' ∣ H` mit Reserve `≥ 1` oder `L_{q_2} ∣ H` mit Reserve `≥ 1`, sodass `|S| ≤ 9 < 10`).
    - Ein Faktor `F_2` mit `k = 3` (`m_2(F_2) = 1`) und `Δ(F_2) = 0` hat `m_1(F_2) = 1`, sodass die Restgerade `L = G / F_2` zwingend `m_1(L) ≥ 1, m_2(L) ≥ 1` erfüllt, also `L = Y'` mit `on(Y') = 0` (Reserve `+1` ⇒ `|S| ≤ 9 < 10`).
    - Symmetrisch entfallen `F_3` mit `k ∈ {2, 3}` bei Gleichheit `10`.
    - Es verbleiben genau drei Gleichheitsfälle: `G = G_0` (bereits in `-4.md` §2.3 über `I(q_3; G_0, Φ̂_2) ≥ 3` ausgeschlossen), **`G = F_2` (`k = 4`, `m = (2, 2, 1)`)** und symmetrisch **`G = F_3` (`k = 4`, `m = (2, 2, 1)`)**.
    - **Ausschluss von `G = F_2` (`k = 4`, `m = (2, 2, 1)`, `F_2 ∤ Φ̂_3`):** Da `q_3 ∈ P_1` eine 1-dim Faser mit Linearform `L_ν = (μ + 1) √ν_1 X' + μ √ν_0 Z'` ist, hat `M_2(Z', X', 1) = C_{v_2}(Z', X', 1)` bei `q_3` den linearen Anteil `s_2 L_ν` (`s_2 ∈ F_bar`). In `Φ̂_3 = c_3 Y' M_2² + β X' Q_3²` hat `β X' Q_3²` bei `q_3` Multiplizität `≥ 3`, sodass `Φ̂_3` bei `q_3` entweder Multiplizität `2` mit Tangentialkegel `L_ν²` (falls `s_2 ≠ 0`) oder Multiplizität `≥ 3` (falls `s_2 = 0`) besitzt. Da `T_{q_3}(F_2) = L_ν` mit der Richtung von `L_ν²` übereinstimmt, folgt in beiden Fällen **`I(q_3; F_2, Φ̂_3) ≥ 3`** (statt `2`), also `on(F_2) ≤ 20 − 3 · 2 − 1 · 2 − 3 = 9` und **`|S| = off_G + on(F_2) ≤ 0 + 9 = 9 < 10`**.
    - **Ausschluss von `G = F_3` (`k = 4`, `m = (2, 2, 1)`, `F_3 ∤ Φ̂_2`):** Symmetrisch liefert `I(q_3; F_3, Φ̂_2) ≥ 3` sofort `on(F_3) ≤ 20 − 1 · 2 − 3 · 2 − 3 = 9`, also **`|S| ≤ 9 < 10`**.

- **Fall `ε_Z = 1, ε_X = 0` (und symmetrisch `ε_X = 1, ε_Z = 0`):**
  Hier gilt `Z' ∣ Φ̂_2` (`Φ̌_2 := Φ̂_2 / Z'` hat Grad `4`, Vielfachheiten `≥ (1, 2, 1)`), und `G = Z' G'` (`deg G' = 3`, `m_1(G') = m_1 ≥ 2`, `m_2(G') = m_2 − 1 ≥ 1`, `m_3(G') = m_3 − 1 ≥ 0`).
  - **Kein Faktor vom Typ `F_3` kann `G'` teilen:** Für `k = 3` (`G' = F_3`) wäre `m_1(G') = 3 − 2 = 1 < 2`; für `k = 2` (`G' = F_3 · L`) wäre `m_1(G') = 0 + m_1(L) ≤ 1 < 2` — beides unmöglich.
  - **Faktor `F_2` teilt `G'` (`F_2 ∤ Φ̂_3`):**
    - Ist `m_3 ≥ 2` (`m_3(G') ≥ 1`), so erfüllt `F_2` ebenso wie jeder alte Faktor von `G'` die `Φ̂_3`-Schranke `5 deg H − 3 m_1(H) − m_2(H) − 2 m_3(H)` ohne Überschuss. Das gibt `|S ∩ {G' = 0}| ≤ 15 − 3 · 2 − 1 · 1 − 2 · 1 = 6`, also **`|S| ≤ 1 + 2 + 6 = 9 < 10`**.
    - Ist `m_3 = 1` (`m_3(G') = 0`, `off_G = 1 − f_3(1) = 0`):
      - Bei `deg F_2 = 2` (`G' = F_2 · L`, `deg L = 1`): Da `m_2(F_2) = 0` und `F_2` irreduzibel vom Grad `2` ist (`m_1(F_2) ≤ 1`), erzwingen `m_1(G') ≥ 2` und `m_2(G') ≥ 1` sofort `m_1(L) ≥ 1, m_2(L) ≥ 1`, also `L = Y'` (`on(Y') = 0`) und `m_1(F_2) = 1`. Die `Φ̂_3`-Schranke liefert `on(F_2) ≤ 10 − 3 · 1 = 7`, also **`|S| ≤ 0 + 2 + 0 + 7 = 9 < 10`**.
      - Bei `deg F_2 = 3` (`G' = F_2`): Es gilt `m_1(F_2) ≥ 2`, `m_2(F_2) = 1`, `m_3(F_2) = 0`, also nach der `Φ̂_3`-Schranke `on(F_2) ≤ 15 − 3 · 2 − 1 · 1 = 8`, mithin **`|S| ≤ 0 + 2 + 8 = 10`** — für **`q_3 ∉ P_1`** (`|S| = 11`) bereits ein Widerspruch! Für **`q_3 ∈ P_1`** (`|S| = 10`) erzwingt Gleichheit `m_1 = m_2 = 2, m_3 = 1`, `A = X'`, `B = Z'`, `M̃_2 = Z'² F_2` mit `F_2(q_3) ≠ 0`, also wie in `-4.md` §2.3 zwingend `L_ν ∥ Z'` (`ν_1 = 0, ν_0 ≠ 0`) und `e'_{02}(v_2) = 0`. Damit degeneriert `(E3)` auf `Z' = 0` zu `c_3 e'_{01}(v_2)² X' = β e'_{02}(v_3)² Y'`:
        - Entweder gilt `|S ∩ {Z' = 0}| ≤ 1`, also **`|S| ≤ 0 + 1 + 8 = 9 < 10`**.
        - Oder es gilt `e'_{01}(v_2) = e'_{02}(v_3) = 0` (neben `e'_{02}(v_2) = 0`). Dann verschwinden `C_{v_2}` und `Q_3` identisch auf `Z' = 0`, also `Z' ∣ M_2` und `Z' ∣ Q_3`, mithin **`Z'² ∣ Φ̂_3`**! Der Quotient `Φ̂_3 / Z'²` hat Grad `3` und in `q_1` Multiplizität `≥ 3` (da `Z'(q_1) ≠ 0`). Da `F_2` irreduzibel vom Grad `3` ist und `Φ̂_3` nicht teilt, folgt durch Bézout von `F_2` mit `Φ̂_3 / Z'²`: `on(F_2) ≤ 3 · 3 − 2 · 3 = 3`, also **`|S| ≤ 0 + 2 + 3 = 5 < 10`**!

- **Fall `ε_X = ε_Z = 1`:**
  Hier ist `G = X' Z' G''` mit `deg G'' = 2` und `m_1(G'') = m_1 − 1 ≥ 1`, `m_2(G'') = m_2 − 1 ≥ 1`. Ein irreduzibler Kegelschnitt `G'' = F_2` hätte `m_2(G'') = 0 < 1`, ein `G'' = F_3` hätte `m_1(G'') = 0 < 1` — beides unmöglich! Es verbleibt nur der bereits in `-4.md` §2.3 behandelte Fall ohne `F_2, F_3`.

Damit ist Satz 14 über jedem Körper der Charakteristik `2` für beide Lagen von `q_3` vollständig repariert.

---

### 1.3 Schließung der kleineren Begründungslücke in §2.1 (`D = Y'`, reduzibles `K_2`) — hergeleitet (Prosa)

In `-4.md` §2.1, Fall `D = Y'` (`Q_3 = Y' L_3`, `Q̃_3 = Y' L̃_3` mit `L_3, L̃_3 ∈ F_bar[Z', X']_1`), liefert `P = Y' L_P` den Kegelschnitt `K_2 = c_3 L_P² + L Y' = 0` sowie die beiden Grad-4-Polynome `Φ̌_2 = Φ̂_2 / Y' = c_3 M_1² + α Z' Y' L_3²` (`∂_{X'} Φ̌_2 = 0`, `∂_{Z'} Φ̌_2 = α Y' L_3²`) und `Φ̌_3 = Φ̂_3 / Y' = c_3 M_2² + β X' Y' L_3²` (`∂_{Z'} Φ̌_3 = 0`, `∂_{X'} Φ̌_3 = β Y' L_3²`).

Ist `K_2` reduzibel, so ist jede Komponente `ℓ ≠ Y'` von `K_2` eine Gerade. Wir ergänzen den in `pruefung-char2-r0-sieben-4.md` angemerkten fehlenden Ausschluss, dass `ℓ` beide Polynome `Φ̌_2` und `Φ̌_3` teilt:
- Wegen `ℓ ≠ Y'` gilt `(∂_{X'} ℓ, ∂_{Z'} ℓ) ≠ (0, 0)`.
- Bei `∂_{X'} ℓ ≠ 0` erzwingt `ℓ ∣ Φ̌_2` wegen `∂_{X'} Φ̌_2 = 0` zunächst `ℓ² ∣ Φ̌_2`, also `ℓ ∣ ∂_{Z'} Φ̌_2 = α Y' L_3²` und damit `ℓ = L_3` (da `ℓ ≠ Y'`). Bei `∂_{Z'} ℓ ≠ 0` erzwingt `ℓ ∣ Φ̌_3` symmetrisch `ℓ = L_3`.
- Teilt `ℓ = L_3` sowohl `Φ̌_2` als auch `Φ̌_3`, so folgt unmittelbar `L_3 ∣ M_1` und `L_3 ∣ M_2`. Damit teilt `Q_3 = Y' L_3 ∈ I_2*` alle drei Kubiken `C_{v_1} = Y' M_1`, `C_{v_2} = Y' M_2` und `C_{v_3} = Y' Q_3`, was `h_{Q_3}, A_1² h_{Q_3}, A_2² h_{Q_3} ∈ H_7 = ker λ` und somit `r_λ ≤ 2` ergibt — Widerspruch zu Satz 8 (`r_λ = 3`).

Folglich teilt keine Gerade `ℓ ≠ Y'` beide Polynome `Φ̌_2, Φ̌_3`, sodass jede der höchstens zwei Komponenten `ℓ ≠ Y'` von `K_2` höchstens `4` Punkte von `S` trägt (`|S| ≤ 4 + 4 = 8 < 10`).

*(Prüfung des zweiten Unterfalls in §2.1, `D = Z', Y' ∣ L_3`: Dort können `Φ̌_2` und `Φ̌_3` keinen gemeinsamen irreduziblen Faktor `F ≠ Y'` mit `∂_{X'} F = 0, deg_{X'} F = 2` bzw. `∂_{Z'} F = 0, deg_{Z'} F = 2` besitzen, da nach §1.1(ii) `∂_{Z'} F ≠ 0` gilt und `F ∣ Φ̌_3` sofort `F ∣ ∂_{X'} Φ̌_3 = β Y' Z'²` im Widerspruch zu `deg F ≥ 2` erzwänge. Die Aussage in `-4.md` §2.1 Zeile 134 bleibt daher unverändert gültig.)*

---

## 2. Reparatur von Satz 15 (`N_2 = 3`, `E* = jordan_2+1`, kollinear) — hergeleitet (Prosa)

Wir arbeiten in den `jordan_2+1`-Koordinaten `(Z, X, Y)` aus `-4.md` §3 mit `q_1 = [1:0:0]`, `q_2 = [0:0:1]`, `L_0 = {X = 0}`, `I_2* = span{X Y, Y Z, X²}`, `|S| = 11`, der gewichteten Ordnung `w_1` in `q_1` (`w(X) = 1`, `w(Y) = 2`), der Vielfachheit `m_2` in `q_2` sowie den Grad-5-Polynomen
```text
Φ̂_2 = X M_1² + α Z Q_3²     (w_1 ≥ 3, m_2 ≥ 3, ∂_Y Φ̂_2 = 0, ∂_Z Φ̂_2 = α Q_3² ≠ 0),
Φ̂_3 = X M_2² + γ Y Q_3²     (w_1 ≥ 5, m_2 ≥ 1, ∂_Z Φ̂_3 = 0, ∂_Y Φ̂_3 = γ Q_3² ≠ 0),
M̃_1 = X M_2 Q̃_3 + Q_3 C_{w_2}   (w_1 ≥ 5, m_2 ≥ 2),
M̃_2 = X M_1 Q̃_3 + Q_3 C_{w_1}   (w_1 ≥ 4, m_2 ≥ 3).
```

### 2.1 Vollständige Teilerklassifikation von `Φ̂_2` und `Φ̂_3` (einschl. Korrektur zu `L_{q_1}`) — hergeleitet (Prosa)

**Beobachtung (Gradbeschränkung in `Y` bzw. `Z`).**
- Aus `m_2(M_1) ≥ 1` folgt `[Y²] M_1 = 0`, also `deg_Y(M_1) ≤ 1`; ebenso hat jedes `Q_3 ∈ span{X Y, Y Z, X²}` Grad `deg_Y(Q_3) ≤ 1`. Mithin gilt **`deg_Y(Φ̂_2) ≤ 2`**.
- Aus `w_1(M_2) ≥ 2` folgt `[Z²] M_2 = 0` (und sogar `[Z X] M_2 = 0`), also `deg_Z(M_2) ≤ 1`; ebenso gilt `deg_Z(Q_3) ≤ 1`. Mithin gilt **`deg_Z(Φ̂_3) ≤ 2`**.

**Satz 15-Ergänzung A (Vollständige Klassifikation der irreduziblen Teiler von `Φ̂_2` und `Φ̂_3`).**
*Jeder irreduzible homogene Faktor `F ≠ X` von `Φ̂_2` oder `Φ̂_3` (Grad `k ∈ {1, 2, 3, 4, 5}`) gehört zu genau einer der folgenden Klassen:*
1. *Die alten Faktoren `{Y, L_{q_2}, L_{q_1}, Q_3 (irreduzibel)}` (aus `∂_Y F ≠ 0` bzw. `∂_Z F ≠ 0` via `F ∣ Q_3`, sowie aus `deg_Y F = 0` bzw. `deg_Z F = 0`).*
   *(Korrektur einer Ungenauigkeit in `-4.md` §3.2 Punkt 3: Eine Gerade `L_{q_1} = a Y + b X` mit `a b ≠ 0` kann das Element `Q_3 = c X (a Y + b X) ∈ I_2*` sehr wohl teilen, sodass `L_{q_1} ∣ Φ̂_2` nicht per se ausgeschlossen ist. Die Schranke **`|S ∩ L_{q_1}| ≤ 3`** gilt dennoch uneingeschränkt: Teilt `L_{q_1}` nicht `Φ̂_2`, gibt Hilfssatz 14a `|S ∩ L_{q_1}| ≤ 5 − ⌈3 · 1 / 2⌉ = 3`. Teilt `L_{q_1}` hingegen `Φ̂_2`, so folgt `L_{q_1} ∣ Q_3` — also `Q_3 = c X L_{q_1}` — und `L_{q_1} ∣ M_1`. Teilte `L_{q_1}` auch `Φ̂_3`, so folgte zudem `L_{q_1} ∣ M_2`, und `Q_3 = c X L_{q_1}` teilte alle drei Kubiken `C_{v_1}, C_{v_2}, C_{v_3}`, was `r_λ ≤ 2` im Widerspruch zu Satz 8 ergäbe. Also gilt in diesem Fall `L_{q_1} ∤ Φ̂_3`, und Hilfssatz 14a mit `Φ̂_3` — bzw. bei `Y ∣ Φ̂_3` mit `Φ̌_3 = Φ̂_3 / Y` — liefert sogar `|S ∩ L_{q_1}| ≤ 5 − ⌈5 · 1 / 2⌉ = 2` bzw. `≤ 4 − ⌈3 · 1 / 2⌉ = 2 ≤ 3`!)*
2. ***Typ A (`F ∣ Φ̂_2`, `∂_Y F = 0`, `deg_Y F > 0`, höchstens ein solcher Faktor in `Φ̂_2`):***
   *Wegen `deg_Y(Φ̂_2) ≤ 2` gilt **`deg_Y F = 2`**, also*
   ```text
   F = Y² A_{k-2}(Z, X) + B_k(Z, X)     (k ∈ {2, 3, 4, 5}, A_{k-2}, B_k ≠ 0, gcd(A_{k-2}, B_k) = 1).
   ```
   *Für `F` gelten:*
   - *(A1) **`m_2(F) = k − 2`** (aus `F(Z, X, 1) = A_{k-2}(Z, X) + B_k(Z, X)`).*
   - *(A2) **`∂_Z F ≠ 0`** und **`F ∤ Φ̂_3`** (wie in §1.1: `∂_Y F = ∂_Z F = 0` erzwänge Quadrat bei geradem `k` bzw. `X ∣ F` bei ungeradem `k`, und `F ∣ Φ̂_3 ⇒ F ∣ Q_3` scheitert an `deg_Y F = 2 > 1 ≥ deg_Y Q_3`).*
   - *(A3) Nach Hilfssatz 14a mit `Φ̂_3` (`deg 5`, `w_1 ≥ 5`, `m_2 ≥ 1`): **`|S ∩ {F = 0}| ≤ 5 k − ⌈5 w_1(F) / 2⌉ − m_2(F)`**.*
3. ***Typ B (`F ∣ Φ̂_3`, `∂_Z F = 0`, `deg_Z F > 0`, höchstens ein solcher Faktor in `Φ̂_3`):***
   *Wegen `deg_Z(Φ̂_3) ≤ 2` gilt **`deg_Z F = 2`**, also*
   ```text
   F = Z² A_{k-2}(X, Y) + B_k(X, Y)     (k ∈ {2, 3, 4, 5}, A_{k-2}, B_k ≠ 0, gcd(A_{k-2}, B_k) = 1).
   ```
   *Für `F` gelten:*
   - *(B1) **`k − 2 ≤ w_1(F) ≤ 2 (k − 2)`** (also **`w_1(F) = 0`** für `k = 2`, **`w_1(F) ∈ {1, 2}`** für `k = 3`, **`w_1(F) ∈ {2, 3, 4}`** für `k = 4`): Dehomogenisieren bei `q_1 = [1:0:0]` (`Z = 1`) ergibt `F(1, X, Y) = A_{k-2}(X, Y) + B_k(X, Y)`. Jedes Monom in `A_{k-2}` hat Gewicht in `[k − 2, 2(k − 2)]`, jedes Monom in `B_k` hat Gewicht `≥ k`, und wegen verschiedener Totalgrade `k − 2 ≠ k` in `(X, Y)` heben sich Monome aus `A_{k-2}` und `B_k` nie auf. Da `A_{k-2} ≠ 0` gilt, liegt das kleinste auftretende Gewicht in `[k − 2, 2(k − 2)]`.*
   - *(B2) **`∂_Y F ≠ 0`** und **`F ∤ Φ̂_2`** (analog: `∂_Z F = ∂_Y F = 0` widerspricht Irreduzibilität von `F ≠ X`, und `F ∣ Φ̂_2 ⇒ F ∣ Q_3` scheitert an `deg_Z F = 2 > 1 ≥ deg_Z Q_3`).*
   - *(B3) Nach Hilfssatz 14a mit `Φ̂_2` (`deg 5`, `w_1 ≥ 3`, `m_2 ≥ 3`): **`|S ∩ {F = 0}| ≤ 5 k − ⌈3 w_1(F) / 2⌉ − 3 m_2(F)`**.*

---

### 2.2 Schranken, Grundungleichung und alle Fälle `d ∈ {0, 1, 2, 3, 4}` — hergeleitet (Prosa)

Wir vergleichen die Schranken (A3) und (B3) für `k ∈ {2, 3, 4}` direkt mit dem Term `5 k − 2 w_1(F) − 2 m_2(F)` aus der Grundungleichung von `-4.md` §3.2 (`|S| ≤ 25 − 5 d + d² − g_1(w_1) − g_2(m_2) + ε_Y ≤ 14 − 5 d + d² + ε_Y`, mit `g_1(w_1) ≥ 7`, `g_1(0) = 10`, `g_2(m_2) ≥ 4`, `g_2(0) = 6`):

*(Wiederholte Faktoren in `G`: Wie in §1.2 wäre `F² ∣ G` nur bei `k = 2, d = 4` (`G = F²`) möglich; dann wäre bei Typ A `m_2(G) = 0 < 2` und bei Typ B `w_1(G) = 0 < 3` — beides im Widerspruch zu `deg A = deg B = 1`.)*

1. **Überschuss von Typ A:** Wegen `⌈5 w_1 / 2⌉ = 2 w_1 + ⌈w_1 / 2⌉` gilt
   ```text
   on(F) ≤ (5 k − 2 w_1(F) − 2 m_2(F)) + Δ_A(F),     Δ_A(F) := (k − 2) − ⌈w_1(F) / 2⌉.
   ```
   - `k = 2`: `Δ_A = −⌈w_1 / 2⌉ ≤ 0` (kein Überschuss).
   - `k = 3`: `Δ_A = 1 − ⌈w_1 / 2⌉ ≤ 0` für alle `w_1 ≥ 1`. Nur **`w_1(F) = 0`** ergibt `Δ_A = +1`:
     - Bei `d = 4` (`G = F · L`) wäre `w_1(G) = 0 + w_1(L) ≤ 2 < 3`, unmöglich.
     - Bei `d = 3` ist `G = F` irreduzibel (`ε_Y = 0`, `w_1(G) = 0`), sodass `g_1(0) = 10` (`+3` Reserve) sofort **`|S| ≤ (14 − 15 + 9) − 3 + 1 = 6 < 11`** ergibt.
   - `k = 4` (`G = F`, `d = 4`, `ε_Y = 0`, `w_1(F) ≥ 3`, `m_2(F) = 2`): Wegen `⌈w_1(F) / 2⌉ ≥ 2` gilt **`Δ_A(F) = 2 − ⌈w_1(F) / 2⌉ ≤ 0`** (kein Überschuss!), also **`|S| ≤ 14 − 20 + 16 = 10 < 11`**.

2. **Überschuss von Typ B:** Wegen `2 w_1 − ⌈3 w_1 / 2⌉ = ⌊w_1 / 2⌋` gilt
   ```text
   on(F) ≤ (5 k − 2 w_1(F) − 2 m_2(F)) + Δ_B(F),     Δ_B(F) := ⌊w_1(F) / 2⌋ − m_2(F).
   ```
   - `k = 2`: Wegen `w_1(F) = 0` gilt `Δ_B = −m_2(F) ≤ 0` (kein Überschuss).
   - `k = 3`: Wegen `w_1(F) ∈ {1, 2}` gilt `⌊w_1(F) / 2⌋ ∈ {0, 1}`, also `Δ_B ≤ 0` außer im Einzelfall **`w_1(F) = 2, m_2(F) = 0`** (`Δ_B = +1`):
     - Bei `d = 4` (`G = F · L`) wäre `m_2(G) = 0 + m_2(L) ≤ 1 < 2`, unmöglich.
     - Bei `d = 3` ist `G = F` irreduzibel (`ε_Y = 0`, `m_2(G) = 0`), sodass `g_2(0) = 6` (`+2` Reserve) sofort **`|S| ≤ (14 − 15 + 9) − 2 + 1 = 7 < 11`** ergibt.
   - `k = 4` (`G = F`, `d = 4`, `ε_Y = 0`, `w_1(F) ≤ 4`, `m_2(F) ≥ 2`): Wegen `⌊w_1(F) / 2⌋ ≤ 2 ≤ m_2(F)` gilt **`Δ_B(F) ≤ 0`** (kein Überschuss!), also **`|S| ≤ 10 < 11`**.

3. **Fall `d = 4` mit `ε_Y = 1`:**
   Hier gilt `Y ∣ Φ̂_3`, `Φ̌_3 := Φ̂_3 / Y` (Grad `4`, `w_1 ≥ 3`, `m_2 ≥ 1`) und `G = Y G'` (`deg G' = 3`, `w_1(G') = w_1 − 2 ≥ 1`, `m_2(G') = m_2 ≥ 2`). Wir prüfen das Zielfunktional `(9/2) k − (3/2) w_1(F) − 2 m_2(F)` aus `-4.md` §3.2 für jeden Faktor `F` (`deg F = k ∈ {2, 3}`) von `G'` vom Typ A oder Typ B:
   - **Typ A (`F ∤ Φ̂_3`, also `F ∤ Φ̌_3`, `m_2(F) = k − 2`):** Hilfssatz 14a mit `Φ̌_3` gibt
     ```text
     on(F) ≤ 4 k − ⌈3 w_1(F) / 2⌉ − m_2(F) ≤ 4 k − (3/2) w_1(F) − (k − 2)
           = ((9/2) k − (3/2) w_1(F) − 2 (k − 2)) + (k − 4) / 2.
     ```
     Wegen `(k − 4) / 2 ≤ 0` für `k ∈ {2, 3}` entsteht **kein Überschuss**!
   - **Typ B (`F ∤ Φ̂_2`):** Hilfssatz 14a mit `Φ̂_2` gibt
     ```text
     on(F) ≤ 5 k − ⌈3 w_1(F) / 2⌉ − 3 m_2(F) ≤ ((9/2) k − (3/2) w_1(F) − 2 m_2(F)) + (k / 2 − m_2(F)).
     ```
     - Bei `k = 3` (`G' = F`) gilt `m_2(F) = m_2(G') ≥ 2`, also `k / 2 − m_2(F) ≤ −1/2 < 0` (**kein Überschuss**).
     - Bei `k = 2` (`G' = F · L`, `deg L = 1`) erzwingen `m_2(F) + m_2(L) ≥ 2` und `m_2(L) ≤ 1` zwingend `m_2(F) ≥ 1`, also `k / 2 − m_2(F) ≤ 0` (**kein Überschuss**).

   Daher gelten die Schranken `|S| ≤ 10 < 11` (für `w_1 = 3`) und `|S| ≤ 9 < 11` (für `w_1 ≥ 4`) aus `-4.md` §3.2 unverändert fort.

Damit ist Satz 15 über jedem Körper der Charakteristik `2` vollständig repariert.

---

### 2.3 Analoge Ergänzungen zu §3.1 (`D = X` und `D = Y`) — hergeleitet (Prosa)

Die Durchsicht von `-4.md` §3.1 zeigt dieselben zwei Stellen wie in §2.1 bzw. §3.2; beide schließen sich mit denselben Schranken:
1. **Fall `D = X`, `X ∣ P`, reduzibles `K_2 = L_P² + L X` (`Φ̌_2 = Φ̂_2 / X = M_1² + α Z X L_3²`, `Φ̌_3 = Φ̂_3 / X = M_2² + γ Y X L_3²`, `L_3 ∈ F_bar[X, Y]_1`, `L_3 ≠ X`):** Jede lineare Komponente `ℓ ≠ X` von `K_2`, die sowohl `Φ̌_2` (`∂_Y = 0`, `∂_Z = α X L_3²`) als auch `Φ̌_3` (`∂_Z = 0`, `∂_Y = γ X L_3²`) teilt, hat `(∂_Y ℓ, ∂_Z ℓ) ≠ (0, 0)`, was `ℓ = L_3`, `L_3 ∣ M_1, M_2` und damit `Q_3 = X L_3 ∣ C_{v_1}, C_{v_2}, C_{v_3} ⇒ r_λ ≤ 2` im Widerspruch zu Satz 8 erzwingt. Also `|S| ≤ 4 + 4 = 8 < 11`.
2. **Fall `D = X`, `Q_3 = X²` (Zeile 252) und Fall `D = Y`, `Q_3 = X Y` (Zeile 256):** Dort trat ein gemeinsamer irreduzibler Teiler `F ≠ X` von `N` (`deg 3`) und `Φ̌_3 = Φ̂_3 / X` (`deg 4`, `∂_Z Φ̌_3 = 0`, `deg_Z Φ̌_3 ≤ 2`) auf. Neben einer Geraden durch `q_1` kann `F` auch ein Faktor vom **Typ B** (`deg_Z F = 2`, `k ∈ {2, 3}`) sein. In beiden Fällen gilt wie in §2.1(B2) `F ∤ Φ̌_2 := Φ̂_2 / X` (`deg 4`, `w_1 ≥ 2`, `m_2 ≥ 2`, da `∂_Y Φ̌_2 = 0` und `∂_Z Φ̌_2 ∈ {α X³, α X Y²}` keinen Faktor vom Grad `≥ 2` besitzt):
   - Bei **`D = X, Q_3 = X²`** (`N = M̃_i / X²`, `w_1(N) ≥ 2`): Für `k = 3` (`N = F`) gilt `w_1(F) ≥ 2`, sodass Bézout mit `Φ̌_2` sofort `|S| ≤ 3 · 4 − ⌈2 · 2 / 2⌉ = 10 < 11` liefert. Für `k = 2` (`N = F · L`) erzwingt `w_1(F) = 0` sofort `w_1(L) ≥ 2`, also `L = Y` (`≤ 2` Punkte), und `|S ∩ {F = 0}| ≤ 2 · 4 = 8`, zusammen `|S| ≤ 2 + 8 = 10 < 11`.
   - Bei **`D = Y, Q_3 = X Y`** (`N = M̃_i / (X Y)`, also `(w_1(N), m_2(N)) ≥ (2, 1)` bei `i = 1` bzw. `≥ (1, 2)` bei `i = 2`): Für `k = 3` (`N = F`) liefert Bézout mit `Φ̌_2` entsprechend `|S| ≤ 12 − 2 − 2 = 8 < 11` bzw. `≤ 12 − 1 − 4 = 7 < 11`. Für `k = 2` (`N = F · L`) gilt `w_1(F) = 0`, also `w_1(L) = w_1(N) ≥ 1`:
     - Bei `L = Y` gilt `|S| ≤ 2 + 8 = 10 < 11`; bei `L = X` gilt `|S| ≤ 0 + 8 = 8 < 11`;
     - Bei `L = a Y + b X` (`a b ≠ 0`, `m_2(L) = 0`) gilt `m_2(F) = m_2(N) ≥ 1`, also `|S ∩ {F = 0}| ≤ 8 − 2 = 6` und `|S ∩ L| ≤ 3` (via `Φ̌_2` bzw. `Φ̌_3`), zusammen `|S| ≤ 3 + 6 = 9 < 11`.

---

## 3. Prüfung und Ergänzung von Satz 16 (§4, nicht-kollinearer Fall) — hergeleitet (Prosa)

### 3.1 Befund zu Satz 16 (§4.1 von `-4.md`) — hergeleitet (Prosa)

**Satz 16 (§4.1 von `-4.md`) enthält die Teilerklassifikationslücke nicht:**
- Satz 16(1) nutzt nur `(E1)` auf `L_{12}` und Satz 8(3).
- Satz 16(2) nutzt nur das Verschwinden der Kubiken in `q_1, q_2, p*`.
- Satz 16(3a) behandelt den teilerfremden Hauptfall `gcd(M̃_1, M̃_2) = 1`.
- Satz 16(3b) setzt ausdrücklich voraus, dass `G = gcd(M̃_1, M̃_2)` **zu `Φ̃_2` und `Φ̃_3` teilerfremd** ist, verwendet also keine Teilerklassifikation von `Φ̃_2` oder `Φ̃_3`.
- Satz 16(3c) ist eine direkte Anwendung von Hilfssatz 14b.

Betroffen war im Abschnitt §4 ausschließlich die Bemerkung in **§4.2 Punkt 1** (`diag_3`, nicht kollinear, `q_3 ∈ P_1`: „Analog zu Satz 14 fallen auch hier alle Zerlegungen `G = G_0 · G_{bad}` mit `d ∈ {0, 1, 2, 3, 4}`“) sowie die entsprechenden Hinweise in §4.2 Punkte 2–3 (`d ≤ 2`), die sich stillschweigend auf die unvollständige Teilerliste aus §§2.2/3.2 stützten.

### 3.2 Erweiterung von Satz 16(3b) auf Faktoren mit einer verschwindenden partiellen Ableitung — hergeleitet (Prosa)

Dieselben Gradbeschränkungen wie in §§1–2 gelten auch für die nicht-kollinearen Grad-6-Polynome `Φ̃_2, Φ̃_3`:
- **`E* = diag_3`:** Aus `mult_{q_2}(C_{v_1}) ≥ 2` folgt `deg_{X'}(C_{v_1}) ≤ 1`, aus `mult_{q_1}(C_{v_2}) ≥ 2` folgt `deg_{Z'}(C_{v_2}) ≤ 1`, und mit `deg_{X'}(Q_3), deg_{Z'}(Q_3) ≤ 1` gilt **`deg_{X'}(Φ̃_2) ≤ 2`** (`Φ̃_2 = c_3 C_{v_1}² + α Z' Y' Q_3²`, `∂_{X'} Φ̃_2 = 0`) sowie **`deg_{Z'}(Φ̃_3) ≤ 2`** (`Φ̃_3 = c_3 C_{v_2}² + β X' Y' Q_3²`, `∂_{Z'} Φ̃_3 = 0`).
- **`E* = jordan_2+1`:** Aus `m_2(C_{v_1}) ≥ 2` folgt `deg_Y(C_{v_1}) ≤ 1`, aus `w_1(C_{v_2}) ≥ 3` folgt `[Z³] C_{v_2} = [Z² X] C_{v_2} = [Z² Y] C_{v_2} = 0`, also `deg_Z(C_{v_2}) ≤ 1`, und daher **`deg_Y(Φ̃_2) ≤ 2`** (`Φ̃_2 = C_{v_1}² + α Z X Q_3²`, `∂_Y Φ̃_2 = 0`) sowie **`deg_Z(Φ̃_3) ≤ 2`** (`Φ̃_3 = C_{v_2}² + γ X Y Q_3²`, `∂_Z Φ̃_3 = 0`).

**Satz 16-Ergänzung (Erweiterung von Satz 16(3b) auf die neuen Teilertypen).**
*In Satz 16(3b) bleibt der Ausschluss (`|S'| ≤ 8 < 9` für `diag_3`, `|S'| ≤ 9 < 10` für `jordan_2+1`) unverändert gültig, wenn `G = gcd(M̃_1, M̃_2)` (`deg G = d ∈ {1, 2, 3, 4}`) neben zu `Φ̃_2, Φ̃_3` teilerfremden Faktoren auch irreduzible Faktoren vom Grad `k ∈ {2, 3, 4}` mit einer verschwindenden partiellen Ableitung enthält (`deg_{X'} F = 2` bzw. `deg_{Z'} F = 2` bei `diag_3`; Typ A `deg_Y F = 2` bzw. Typ B `deg_Z F = 2` bei `jordan_2+1`).*

*Herleitung.* Wie in §§1.1 und 2.1 teilt kein solcher Faktor `F` (Grad `k ≥ 2`) das jeweils andere Polynom `Φ̃_3` bzw. `Φ̃_2`, da `∂_{X'} Φ̃_3 = β Y' Q_3²` bzw. `∂_Y Φ̃_3 = γ X Q_3²` (und symmetrisch) keinen irreduziblen Faktor `F` mit `deg_{X'} F = 2` (bzw. `deg_Y F = 2`, `deg_Z F = 2`) besitzt.

1. **`E* = diag_3` (`Φ̃_2`: `mults ≥ (2, 4, 2, 2)`, `Φ̃_3`: `(4, 2, 2, 2)` bei `(q_1, q_2, q_3, p*)`):**
   Für `F ∣ Φ̃_2` (`deg_{X'} F = 2`, `m_2(F) = k − 2`, `F ∤ Φ̃_3`) gibt Bézout mit `Φ̃_3`:
   ```text
   on(F) ≤ 6 k − 4 m_1(F) − 2 m_2(F) − 2 m_3(F) − 2 m_p(F)
         = (6 k − 3 m_1(F) − 3 m_2(F) − 2 m_3(F) − 2 m_p(F)) + ((k − 2) − m_1(F)).
   ```
   Der Überschuss `Δ(F) = (k − 2) − m_1(F)` ist `≤ 0` für `k = 2`, für `k = 3` mit `m_1(F) ≥ 1`, sowie für `k = 4` (`G = F ⇒ m_1(F) ≥ 2`). Einzig `k = 3, m_1(F) = 0` liefert `Δ(F) = +1`: bei `d = 4` unmöglich (`m_1(G) ≤ 1 < 2`); bei `d = 3` (`G = F`, `m_1(G) = 0`) kompensiert `3 m_1 + f_1(0) = 6` (`+1` Reserve über dem Minimum `5`) den Überschuss exakt, sodass **`|S'| ≤ (11 − 12 + 9) − 1 + 1 = 8 < 9`** folgt. Symmetrisch für `F ∣ Φ̃_3` (`deg_{Z'} F = 2`). *(Treten bei `d = 4` beide mit `k = 2` auf, gilt zudem `Δ ≤ 0` und ohnehin `m_2(G) ≤ 1 < 2`.)*

2. **`E* = jordan_2+1` (`Φ̃_2`: `w_1 ≥ 4, m_2 ≥ 4, m_p ≥ 2`, `Φ̃_3`: `w_1 ≥ 6, m_2 ≥ 2, m_p ≥ 2`):**
   - **Typ A (`F ∣ Φ̃_2`, `m_2(F) = k − 2`, `F ∤ Φ̃_3`):** Hilfssatz 14a mit `Φ̃_3` gibt `on(F) ≤ 6 k − 3 w_1(F) − 2 m_2(F) − 2 m_p(F)`, also Überschuss `Δ_A(F) = (k − 2) − (1/2) w_1(F)` gegenüber `6 k − (5/2) w_1 − 3 m_2 − 2 m_p`:
     - `k = 2`: `Δ_A ≤ 0`.
     - `k = 3`: `Δ_A ≤ 0` für `w_1 ≥ 2`. Bei `w_1(F) ∈ {0, 1}` ist `d = 4` (`G = F · L`) unmöglich, denn `m_2(F) = 1` und `m_2(G) ≥ 2` erzwingen `m_2(L) = 1` (`L ∈ F_bar[Z, X]_1`), also `w_1(L) ≤ 1` und `w_1(G) ≤ 1 + 1 = 2 < 3`! Bei `d = 3` (`G = F`) gilt `11 − 12 + 9 = 8`: für `w_1 = 0` (`Δ_A = +1`) gibt `g̃_1(0) = 10` (`+2` Reserve über `8`) sofort `|S'| ≤ 7 < 10`; für `w_1 = 1` (`Δ_A = +1/2`) gibt `⌊8.5⌋ = 8 < 10`.
     - `k = 4` (`G = F`, `m_2(F) = 2`, `w_1(F) ≥ 3`): Bei `w_1(F) ≥ 4` gilt `Δ_A ≤ 0` (`|S'| ≤ 9 < 10`). Bei `w_1(F) = 3` haben die Linearformen `A, B` (`gcd(A, B) = 1`) gewichtete Ordnungen `w_1(A) ≥ 2, w_1(B) ≥ 1`, also `I(q_1; A, B) ≥ ⌈2 · 1 / 2⌉ = 1 = deg A · deg B`; folglich kann nicht zusätzlich `A(p*) = B(p*) = 0` gelten, was **`m_p(F) ≥ 1`** und `off_G = 0` erzwingt. Damit gibt die `Φ̃_3`-Schranke `on(F) ≤ 24 − 9 − 4 − 2 = 9`, also **`|S'| ≤ 0 + 9 = 9 < 10`**.
   - **Typ B (`F ∣ Φ̃_3`, `w_1(F) ∈ [k − 2, 2(k − 2)]`, `F ∤ Φ̃_2`):** Hilfssatz 14a mit `Φ̃_2` gibt `on(F) ≤ 6 k − 2 w_1(F) − 4 m_2(F) − 2 m_p(F)`, also Überschuss `Δ_B(F) = (1/2) w_1(F) − m_2(F)`:
     - `k = 2` (`w_1 = 0`): `Δ_B ≤ 0`.
     - `k = 4` (`w_1 ≤ 4`, `m_2 ≥ 2`): `Δ_B ≤ 2 − 2 = 0` (`|S'| ≤ 9 < 10`).
     - `k = 3` (`w_1 ∈ {1, 2}`): `Δ_B ≤ 0` für `m_2 ≥ 1`. Bei `m_2(F) = 0` ist `d = 4` unmöglich (`m_2(G) ≤ 1 < 2`); bei `d = 3` (`G = F`) kompensiert `3 m_2 + f_2(0) = 6` (`+1` Reserve über `5`) den Überschuss `Δ_B ≤ 1`, also **`|S'| ≤ 8 − 1 + 1 = 8 < 10`**.

Damit ist auch die Bemerkung in `-4.md` §4.2 Punkt 1 (sowie die `d ≤ 2`-Reduktion in §4.2 Punkte 2–3) gegenüber den neuen Teilertypen abgesichert; die in `-4.md` §4.2 benannten Restzweige bleiben weiterhin **offen**.

---

## 4. Rechnerprüfung (Verifikation der Gradbeschränkungen und Ungleichungen) — hergeleitet (Prosa)

*(Die nachstehenden Rechnerläufe über `GF(64)` sowie die ganzzahligen Erschöpfungsprüfungen prüfen ausschließlich explizite algebraische Gradbeschränkungen und die Ungleichungen aus §§1–3; sie werden an keiner Stelle als Argument für allgemeine Körper der Charakteristik `2` herangezogen.)*

Skript: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-5-pruefung.py` (nur Python-Standardbibliothek: `math`, `random`, `time`).

- **Befehl:** `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-5-pruefung.py`
- **Exitcode:** `0`
- **Laufzeit:** `0.046 s`
- **sha256:** `8dbcf314d5623edc908cd117dd50eec0848577c0d9cb82beab3ed8c32ce1cede`

Vollständige Ausgabe:

```text
=== Part 1: Satz 14 repair (N_2 = 3, diag_3, collinear) ===
  1a) GF(64) diag_3 col: deg_{X'}(Phi2h) <= 2 and deg_{Z'}(Phi3h) <= 2 verified (25/25 trials)
  1b) Exhaustive check with F2_k, F3_k: q_3 not in P_1 (thr=11) -> 0 survivors; q_3 in P_1 (thr=10) -> 8 d=4 cases (all with tot=10 and either X&Z or m_3=1)

=== Part 2: Satz 15 repair (N_2 = 3, jordan_2+1, collinear) ===
  2a) GF(64) jordan_2+1 col: deg_Y(Phi2h) <= 2 and deg_Z(Phi3h) <= 2 verified (25/25 trials)
  2b) Exhaustive check with Type A & Type B factors: 0 survivors (|S| <= 10 < 11 for all d in {0..4})

=== Part 3: Satz 16 audit & extension (N_2 = 3, non-collinear) ===
  3a) GF(64) non-collinear: deg_{X'}(Phi2t), deg_{Z'}(Phi3t) <= 2 (diag_3) and deg_Y, deg_Z <= 2 (jordan_2+1)
  3b) Non-collinear Satz 16(3b) + new factors verified: diag_3 (<=8<9) and jordan_2+1 (<=9<10)

All assertions passed. Total runtime: 0.046 s
```
