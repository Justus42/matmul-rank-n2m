Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Der Frobenius-Schritt im Vierer-Zweig (⟨4,2,m⟩)

**Autor:** Antigravity (Gemini 4 Helium)  
**Auftrag:** `erkundung/moonshots/astra-konstruktion/auftrag-antigravity-gegenlesung-frobenius-42m.md`  
**Gegenstand:** Ausschließlich der Beweis-Abschnitt in `erkundung/moonshots/astra-konstruktion/chatgpt-42m-koerperabstand-frobenius.md` im Rahmen von `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md` §§1 und 3.

## Urteil

**Urteil: trägt.**  
**Erste Lücke:** keine.

Der Frobenius-Schritt trägt bei `⟨4,2,m⟩` für jede Primzahlpotenz `q ≥ 2` (einschließlich Charakteristik `2`). Beide Teilfragen sind mit „ja“ zu beantworten:

1. Für eine feste Richtung `u ∈ F⁴ \ F v₀` (insbesondere für `0 ≠ u ∈ V₀`, da `v₀ ∉ F V₀`) kostet jeder Rückkehrschritt in der eindimensionalen Kette `D^{(j)} = {b ∈ D : E_u^i(b) ∈ D für 0 ≤ i ≤ j}` höchstens `t/2 + κ` Dimensionen; nach `q − 1` Rückkehren gilt `dim_F D^{(q−1)} ≥ dim_F D − (q − 1)(t/2 + κ)`.
2. Aus `T_u^q f_{v₀}(b) = f_{v₀}(b′)` für `b ∈ D^{(q−1)}` folgt allein über die `F_q`-Koeffizienten der linken Faktoren `A_j` und die volle Brent-Identität `(z^q − z) · u^{[q]} ⊗ b = (z^q − z) · v₀^{[q]} ⊗ b′` und daraus `b = 0` (sowie `b′ = 0`), also `D^{(q−1)} = {0}` und `dim_F D ≤ (q − 1)(t/2 + κ)`.

In Dots sehr knapper Darstellung bleiben mehrere Routine-Schritte implizit (insbesondere die Quotienten-Injektion für die Schritte `j ≥ 1`, die Begründung der Unabhängigkeit von `u^{[q]}, v₀^{[q]}` über `F`, die Skalarerweiterung der bilinearen Zerlegung nach `F` sowie eine kleine Buchstabenkollision bei `u`). Diese werden unten vollständig ausgeschrieben und stellen keine Lücken dar.

---

## Rahmen und Notation (übernommen)

**übernommen (Quelle: `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md` §§1 und 3).**  
Es sei `K = F_q` (`q = p₀^k`, `k ≥ 1`), `F = K(z)` und `AB = Σ_{j=1}^r α_j(A) β_j(B) C_j` eine Zerlegung von `⟨4,2,m⟩` über `K` ohne Nullterme, mit `α_j(A) = tr(A_jᵀ A)` für `A_j ∈ K^{4×2}`, `β_j : K^{2×m} → K` und `W(c) = Σ_{j=1}^r c_j C_j ∈ F^{4×m}`.

*(Notationshinweis: In §1 bezeichnet `u = (1, z)` die innere Zeile, in §3 und im Vierer-Beweis bezeichnet `u` eine äußere Richtung in `V₀`. Zur klaren Trennung schreiben wir hier `p = (1, z) ∈ F^{1×2}` für die innere Zeile — passend zu `p^{[q]} = (1, z^q)` —, `y = (−z, 1)ᵀ ∈ F²` für die innere Spalte mit `p y = 0`, und `u ∈ F⁴ \ F v₀` für die feste äußere Richtung.)*

Für `v ∈ F⁴` und `b ∈ Y = F^m` ist `f_v(b) = diag(vᵀ A_j pᵀ)_j · β(y bᵀ) ∈ F^r`. Es gilt `W(f_v(b)) = 0`, und jedes `f_v` mit `v ≠ 0` ist injektiv (§1). Man wählt:

- einen festen dreidimensionalen `K`-Unterraum `V₀ ⊂ K⁴` und `v₀ ∈ F⁴ \ F V₀` mit `v₀ᵀ A_j pᵀ ≠ 0` für alle `j ∈ {1, …, r}`,
- `J = f_{v₀}(Y)` (`dim_F J = m`), `Q = ker W / J`, `F_v = f_v mod J : Y → Q` (linear in `v`, mit `F_{v₀} = 0`),
- `T_v := diag((vᵀ A_j pᵀ) / (v₀ᵀ A_j pᵀ))_j`, sodass `T_v f_{v₀}(b) = f_v(b)` für alle `b ∈ Y`,
- `ρ = max_{v ∈ F⁴} rk F_v`, `l = dim_F(Σ_{v ∈ F⁴} im F_v)` (`= rk L`), `t = 3ρ − l ≥ 0`,
- `D = ∩_{v ∈ F⁴} ker F_v`, `κ = (m − ρ) − dim_F D`. (Für jeden Schnitt `w ∈ F⁴` mit `rk F_w = ρ` gilt `D ⊆ ker F_w`, `dim_F ker F_w = m − ρ` und daher `dim_F((ker F_w)/D) = κ`.)

---

## Prüfung von Teilfrage 1: Kosten je Rückkehrschritt bei festem `u`

**hergeleitet.** Fixiere eine Richtung `0 ≠ u ∈ V₀` (tatsächlich genügt jedes `u ∈ F⁴ \ F v₀`). Wegen `v₀ ∉ F V₀` sind `u` und `v₀` linear unabhängig über `F`, also ist die Restklasse von `u` in `F⁴ / F v₀` ungleich `0`.

### 1.1 Der Operator `E_u` und die Kommutationsidentität

Für `b ∈ D` ist `F_u(b) = 0`, also `f_u(b) ∈ J = f_{v₀}(Y)`. Da `f_{v₀} : Y → J` injektiv ist (§1), definiert `f_{v₀}(E_u(b)) = f_u(b) = T_u f_{v₀}(b)` eindeutig eine lineare Abbildung `E_u : D → Y`. Analog gibt es für jedes `w ∈ F⁴` die lineare Abbildung `E_w : D → Y` mit `f_{v₀}(E_w(b)) = f_w(b)`. Weil die Diagonalmatrizen `T_u, T_w` kommutieren, gilt für alle `b ∈ D`:

```text
f_w(E_u(b)) = T_w f_{v₀}(E_u(b)) = T_w T_u f_{v₀}(b)
            = T_u T_w f_{v₀}(b) = T_u f_w(b)
            = T_u f_{v₀}(E_w(b)) = f_u(E_w(b)).
```

Reduktion modulo `J` ergibt `F_w(E_u(b)) = F_u(E_w(b)) ∈ I_u ∩ I_w` mit `I_v := im F_v`.

### 1.2 Zwei Maximalrangpartner und die Schranke `dim(I_u ∩ I_w) ≤ t/2`

Da `v ↦ F_v` linear in `v ∈ F⁴` ist, sind die `ρ×ρ`-Minoren einer Matrixdarstellung von `F_v` homogene Polynome vom Grad `ρ` in `v` über `F`. Nach Definition von `ρ` ist mindestens ein solcher Minor `P(v)` nicht das Nullpolynom. *(Im Randfall `ρ = 0` sind `F_v = 0` für alle `v`, `l = t = κ = 0`, `D = Y`, und Schritt 1.3 liefert trivial Kosten `0`.)*

Über dem unendlichen Körper `F = F_q(z)` wählt man nacheinander:
- `w₁ ∈ F⁴` mit `P(w₁) ≠ 0` und `w₁ ∉ span_F(v₀, u)` (Produkt von `P` mit einer nichttrivialen Linearform auf `F⁴`, die auf `span_F(v₀, u)` verschwindet),
- `w₂ ∈ F⁴` mit `P(w₂) ≠ 0` und `w₂ ∉ span_F(v₀, u, w₁)`.

Dann haben `w₁, w₂` Maximalrang `rk F_{w₁} = rk F_{w₂} = ρ`, und `v₀, u, w₁, w₂` bilden eine Basis von `F⁴` (also `u, w₁, w₂` eine Basis von `F⁴ / F v₀`).

Das Bild der Additionsabbildung `add : I_u ⊕ I_{w₁} ⊕ I_{w₂} → Q` ist wegen `F_{v₀} = 0` gleich `Σ_{v ∈ F⁴} im F_v = im L` und hat Dimension `l`. Daher gilt (ohne dass `u` selbst Maximalrang haben muss):

```text
dim_F ker(add) = dim_F I_u + dim_F I_{w₁} + dim_F I_{w₂} − l
               = rk F_u + 2ρ − l ≤ 3ρ − l = t.
```

Die beiden Unterräume

```text
R₁ = {(s, −s, 0) : s ∈ I_u ∩ I_{w₁}},     R₂ = {(s′, 0, −s′) : s′ ∈ I_u ∩ I_{w₂}}
```

liegen in `ker(add)` und haben trivialen Schnitt: Aus `(s, −s, 0) = (s′, 0, −s′)` folgt unmittelbar `s = 0` und `s′ = 0` (dies gilt in jeder Charakteristik, auch für `char K = 2` mit `−s = s`). Folglich ist

```text
dim_F(I_u ∩ I_{w₁}) + dim_F(I_u ∩ I_{w₂}) = dim_F(R₁ ⊕ R₂) ≤ dim_F ker(add) ≤ t.
```

Für mindestens einen der beiden Partner `w ∈ {w₁, w₂}` gilt daher `dim_F(I_u ∩ I_w) ≤ t/2`.

### 1.3 Kosten des ersten und jedes weiteren Rückkehrschritts

Definiere die Rückkehrkette `D^{(0)} = D` und für `j ≥ 0`

```text
D^{(j)} = {b ∈ D : E_u^i(b) ∈ D für 0 ≤ i ≤ j}.
```

*(Hierbei wird `E_u^i(b)` induktiv nur dort angewandt, wo `E_u^{i−1}(b) ∈ D` bereits gilt.)*

- **Erster Schritt (`D^{(0)} / D^{(1)}`).** Wähle `w ∈ {w₁, w₂}` mit `rk F_w = ρ` und `dim_F(I_u ∩ I_w) ≤ t/2`. Nach §1.1 hat `F_w ∘ E_u : D → Q` sein Bild in `I_u ∩ I_w`, also Rang höchstens `t/2`. Sein Kern `D′ := {b ∈ D : E_u(b) ∈ ker F_w}` erfüllt daher `dim_F D′ ≥ dim_F D − t/2`. Weil `D ⊆ ker F_w` und `dim_F((ker F_w)/D) = (m − ρ) − dim_F D = κ`, hat der Kern `D^{(1)} = {b ∈ D : E_u(b) ∈ D}` der Komposition `D′ → ker F_w → (ker F_w)/D` höchstens Kodimension `κ` in `D′`. Zusammen:
  ```text
  dim_F(D^{(0)} / D^{(1)}) ≤ t/2 + κ.
  ```
- **Weitere Schritte (`D^{(j)} / D^{(j+1)}` für `j ≥ 1`).** *(In Dots Text nur kurz vorausgesetzt; hier vollständig ausgeschrieben.)* Die Einschränkung `E_u : D^{(j)} → D^{(j−1)}` ist wohldefiniert und bildet `D^{(j+1)}` nach `D^{(j)}` ab. Umgekehrt folgt aus `b ∈ D^{(j)}` und `E_u(b) ∈ D^{(j)}`, dass `E_u^i(b) ∈ D` für `0 ≤ i ≤ j` und `E_u^{j+1}(b) = E_u^j(E_u(b)) ∈ D`, also `b ∈ D^{(j+1)}`. Daher ist die induzierte Abbildung `D^{(j)} / D^{(j+1)} → D^{(j−1)} / D^{(j)}` injektiv (unabhängig davon, ob `E_u` oder `T_u` Nullkoordinaten bzw. einen Kern besitzt). Per Induktion folgt `dim_F(D^{(j)} / D^{(j+1)}) ≤ dim_F(D^{(0)} / D^{(1)}) ≤ t/2 + κ` für alle `j ≥ 0`.

Aufsummieren über `j = 0, …, q − 2` (für `q ≥ 2`) liefert:

```text
dim_F D^{(q−1)} ≥ dim_F D − (q − 1)(t/2 + κ).
```

---

## Prüfung von Teilfrage 2: Frobenius-Wechsel, volle Brent-Identität und `b = 0`

**hergeleitet.** Sei `b ∈ D^{(q−1)}`.

### 2.1 Der `q`-te Schritt und `T_u^q f_{v₀}(b) = f_{v₀}(b′)`

Aus `b ∈ D^{(q−1)}` folgt `E_u^i(b) ∈ D` für alle `0 ≤ i ≤ q − 1` und induktiv `T_u^i f_{v₀}(b) = f_{v₀}(E_u^i(b))`. Insbesondere liegt `E_u^{q−1}(b)` in `D ⊆ ker F_u`, sodass `f_u(E_u^{q−1}(b)) ∈ J = f_{v₀}(Y)` gilt. Es existiert also ein (eindeutiges) `b′ ∈ Y` mit

```text
T_u^q f_{v₀}(b) = T_u f_{v₀}(E_u^{q−1}(b)) = f_u(E_u^{q−1}(b)) = f_{v₀}(b′).
```

Ausgeschrieben lautet das koordinatenweise für jedes `j ∈ {1, …, r}`:

```text
((uᵀ A_j pᵀ) / (v₀ᵀ A_j pᵀ))^q · (v₀ᵀ A_j pᵀ) · β_j(y bᵀ) = (v₀ᵀ A_j pᵀ) · β_j(y (b′)ᵀ).
```

Weil `v₀ᵀ A_j pᵀ ≠ 0` für alle `j`, liefert Kürzen durch `v₀ᵀ A_j pᵀ` und Multiplikation mit `(v₀ᵀ A_j pᵀ)^q`:

```text
(uᵀ A_j pᵀ)^q · β_j(y bᵀ) = (v₀ᵀ A_j pᵀ)^q · β_j(y (b′)ᵀ).
```

Dabei wird nicht durch `uᵀ A_j pᵀ` oder `T_u` geteilt; etwaige Nullkoordinaten von `T_u` stören nicht.

### 2.2 Frobenius nur auf den linken Termwerten

Für jede Primzahlpotenz `q = p₀^k` (`k ≥ 1`) ist der iterierte Frobenius-Endomorphismus `Φ : F → F`, `c ↦ c^q`, ein Ringhomomorphismus, der `F_q` punktweise fixiert. Da alle Einträge der Matrizen `A_j` in `K = F_q` liegen, gilt für **jedes** `v ∈ F⁴` (auch wenn `v = v₀` von `z` abhängt):

```text
(vᵀ A_j pᵀ)^q = (Σ_{a=1}^4 Σ_{c=1}^2 v_a (A_j)_{ac} p_c)^q
              = Σ_{a=1}^4 Σ_{c=1}^2 v_a^q (A_j)_{ac} p_c^q
              = (v^{[q]})ᵀ A_j (p^{[q]})ᵀ
```

mit `p^{[q]} = (1, z^q)`. Auf die rechten Termwerte `β_j(y bᵀ)` und `β_j(y (b′)ᵀ)` wird `Φ` nicht angewandt. Damit gilt koordinatenweise für alle `j ∈ {1, …, r}`:

```text
((u^{[q]})ᵀ A_j (p^{[q]})ᵀ) · β_j(y bᵀ) = ((v₀^{[q]})ᵀ A_j (p^{[q]})ᵀ) · β_j(y (b′)ᵀ).
```

### 2.3 Volle Brent-Identität und Folgerung `b = 0`

Die Zerlegungsidentität `AB = Σ_{j=1}^r α_j(A) β_j(B) C_j` ist bilinear in `(A, B)` und gilt auf den Basis-Matrizen von `F_q^{4×2}` und `F_q^{2×m}`. Durch Skalarerweiterung gilt sie daher für **alle** `A ∈ F^{4×2}` und **alle** `B ∈ F^{2×m}` (unabhängig von der Endlichkeit von `F_q` und ohne Kernbedingung an `p^{[q]} y`).

Anwenden von `W(c) = Σ_{j=1}^r c_j C_j` auf beide Seiten — links mit `A = u^{[q]} p^{[q]}`, `B = y bᵀ`, rechts mit `A = v₀^{[q]} p^{[q]}`, `B = y (b′)ᵀ` — liefert:

```text
(u^{[q]} p^{[q]})(y bᵀ) = (v₀^{[q]} p^{[q]})(y (b′)ᵀ).
```

Wegen `p^{[q]} y = (1, z^q) · (−z, 1)ᵀ = z^q − z` ergibt das in Tensor-Schreibweise (`F^{4×m} ≅ F⁴ ⊗_F F^m`):

```text
(z^q − z) · u^{[q]} ⊗ b = (z^q − z) · v₀^{[q]} ⊗ b′.
```

Nun gilt:
1. Da `z` transzendent über `F_q` und `q ≥ 2` ist, ist `z^q − z ≠ 0` in `F = F_q(z)`. Kürzen ergibt `u^{[q]} ⊗ b = v₀^{[q]} ⊗ b′`.
2. Da `u` und `v₀` über `F` linear unabhängig sind, sind auch `u^{[q]}` und `v₀^{[q]}` über `F` linear unabhängig: Jeder `2×2`-Minor der `4×2`-Matrix `(u^{[q]}, v₀^{[q]})` lautet `u_a^q (v₀)_c^q − u_c^q (v₀)_a^q = (u_a (v₀)_c − u_c (v₀)_a)^q`, und in dem Körper `F` ist die `q`-te Potenz eines von `0` verschiedenen Minors wiederum von `0` verschieden.
3. Wähle `λ ∈ (F⁴)*` mit `λ(u^{[q]}) = 1` und `λ(v₀^{[q]}) = 0`. Anwenden von `λ ⊗ id_Y : F⁴ ⊗_F Y → Y` auf `u^{[q]} ⊗ b = v₀^{[q]} ⊗ b′` liefert `b = 0` (und symmetrisch `b′ = 0`).

Also ist `D^{(q−1)} = {0}`. Zusammen mit Teil 1 folgt `dim_F D ≤ (q − 1)(t/2 + κ)`.

---

## Offene Punkte / Nicht geprüft

**offen (nicht Gegenstand dieser Gegenlesung; Abbruch nach der einen Frage).**

- Die Bilanz `2m ≤ e + t + 3 dim D + 3κ`, `κ ≤ t`, `t + κ ≤ 6e` und die Umformung zu `2m ≤ ((27q − 1)/2) e` (sowie `§§1, 2, 4` in `chatgpt-koerperabstand-allgemein.md`, abgesehen von den hier genutzten Definitionen aus `§§1, 3`).
- Der Transfer per Zeilenelimination auf feste `n ≥ 4` bei innerer Dimension `2`.
- Der Vergleich mit Astras Oberseite und jede Aussage über Optimalität der Konstanten.
