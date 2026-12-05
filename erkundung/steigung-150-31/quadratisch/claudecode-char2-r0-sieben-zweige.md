Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r₀ = 7`: die offenen Zweige des Hebels für `N₂ = 2` und `N₂ = 1`

## 0. Rahmen, Lesestand, Ergebnis vorab, Marken — übernommen (Auftrag)

Gegenstand sind die offenen Zweige des Hebels aus der Erkundung H und ihrer Lesung C38, vor jeder GCD-Aufzählung. Alle Ränder gelten nur bei `d = 0`, also für nichtnullige, teilerfremde Paare. Eine GCD-Aufzählung für `d > 0` enthält diese Datei nicht. Bezeichnungen:

- H: `claudecode-char2-r0-sieben-hebel.md`;
- C38: `chatgpt-38-char2-hebel-lesung.md`;
- Plan: `claudecode-char2-r0-sieben-n2-zwei-bauplan.md`;
- A1, A2, A3: `antigravity-char2-r0-sieben.md`, `-2.md`, `-3.md`;
- A8: `claudecode-char2-r0-sieben-8.md`.

Alle Dateien liegen in `erkundung/steigung-150-31/quadratisch/`.

**Lesestand am 5.12.2026, Zweig `main`, Commit `a580461ff0663fddc1eec8f1a42e62ea50e22e6b`:**

- H, C38 und der Plan vollständig;
- A1: Überblick, §§1.1–1.2 (Hilfssätze 0a–0c), §2 (Satz 1), §3 (Sätze 2–4, Satz 3), §4 (Satz 5, Korollare 5a, 5b);
- A2: Überblick, §§1–5 (Sätze 7–10, Hilfssätze 8a, 8b, 9a);
- A3: §0.2, §§1.1–1.2 (Satz 11), §§4–5;
- vom Skript zu H nur Kopf und Hilfsfunktionen.

A8 habe ich nicht gelesen. Was ich aus A8 brauche (Faserfunktional an eindimensionalen Eigenfasern, §8.4; Hilfssatz 14a, §3.2), übernehme ich in der Fassung von H §1.2 und C38 §3 bzw. (38.16). Nicht geöffnet: `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `stand.md`.

**Marken:**

- „hergeleitet (Prosa)“: Ich habe den Schritt hier selbst aufgeschrieben.
- „übernommen (Quelle)“: Der Schritt stammt aus der genannten Quelle.
- „offen“: Der Schritt fehlt.

**Ergebnis vorab.**

1. **Zweig (a), `N₂ = 2`.** Neben `Ψ_{Ω,1}`, `Ψ_{Ω,2}` verschwinden auf `S` mindestens drei weitere Quintiken aus `(I*²)₅`: `Ψ₃ = Q(v^{(1)})`, `Ψ₄ = Ψ^{T²}(v^{(1)}, v^{(2)})` und `Ψ₅ = Ψ^{(S₀+T²)T}(v^{(1)}, v^{(2)})` (§2.1). Ihre Leitteile in `q` sind wieder Vielfache von `B₀` (§2.3). Der Zweig `Ψ₊ ≡ 0` ist daher nur gefährlich, wenn alle diese Quintiken proportional sind (Zweig D). In D gibt es ein `v ∈ U₀ \ K w*` mit der Polynomidentität `Q(v) ≡ 0` (§2.5). Außerhalb von D tritt ein Ersatzelement `Ψ′` mit denselben Ordnungen wie `Ψ₊` ein. Die Zahlen von H gelten dann unverändert. **D ist offen.** Die fehlende Aussage ist (F2) in §2.6.
2. **Zweig (b), kollineare Lagen.** Ohne `Ψ` und ohne die Invarianz (38.18) gilt `|S ∩ L| ≤ 1`, und `S ∩ L = ∅`, außer im Unterzweig `Σ_L` (§3.1). Aus `S ∩ L ≠ ∅` folgt die Invarianz (38.18), nicht umgekehrt. Mit `b_L ≤ 1` und H4 an den Eigenpunkten abseits von `L` ist der Rand in jeder kollinearen Lage mindestens +1 (§3.4). **Die Invarianz (38.18) selbst ist nicht ausgeschlossen, wird für die Zählung aber nicht mehr gebraucht.**
3. **`N₂ = 1`.** Der Proportionalitätszweig ist ebenfalls in (F2) enthalten (§4.1). H4 überträgt sich auf den gewichteten Eigenpunkt `J` (§4.2): `I_J ≥ ⌈(ab+1)/r⌉`. Mit (F2) ist der Rand bei `d = 0` in jeder Normalform +2 (§4.3).
4. Kleinster Rand bei `d = 0` für `N₂ = 2` außerhalb von D: +1. In D bleibt der Rand bei −1.

**Vorbehalte**, für alle Ränder dieser Datei: Die eingesetzten Formen müssen nichtnullig und teilerfremd sein. Insbesondere wird `M_q ≢ 0` vorausgesetzt (Plan §5 Punkt 4, offen, hier nicht behandelt).

Das Skript `claudecode-char2-r0-sieben-zweige.py` ist kein Argument. Es leistet drei Dinge:

- Teil A prüft Polynomidentitäten exakt über GF(2).
- Die Teile B und C sind Kontrollen an Zufallsdaten.
- Teil D ist Zählarithmetik.

## 1. Teil 1: Korrekturen aus C38 — übernommen (C38 §§2.2, 2.3, 3, 4.2), Fassung hergeleitet (Prosa)

1. **Untere statt exakter Ordnungen (H §1.3).**
   - `U_k`, `R_k`, `W_k` haben in `q` nur `ord_q ≥ b(q)`. Ein Koeffizientenvektor kann in `Kq` liegen oder null sein.
   - Die Kubiken `C_k^{(i)}` haben `ord_q ≥ b(q)` mit Leitteil `s_k ι(a)` bzw. `s_k ι(b)`. Bei `s_k = 0` ist die Ordnung mindestens `b(q) + 1`.
   - In `p*` ist für die Quadriken nur Ordnung `≥ 0` gesichert.
   - Zusätzlich gelten `Δ := det(a, b) ≠ 0` (38.11) und `C_0^{(1)}(p*) ≠ 0` (C38 §2.2, aus A2 Satz 8(2)).
   - H §1.4 benutzt ohnehin nur die unteren Schranken. Die Zahlen von H bleiben.
2. **Der Zweig `Ψ₊ ≡ 0` (H §1.4).**
   - Der Koeffizientenvektor `(det(T′b, b), Δ)` von `Ψ₊` ist wegen `Δ ≠ 0` nie null.
   - Es gilt `B₀ = 0 ⇔ T′ skalar` (38.14).
   - Bei nichtskalarem `T′` ist `Ψ_{Ω,1} ≢ 0`. Dann ist `Ψ₊ ≡ 0` genau der Proportionalitätszweig `Ψ_{Ω,2} = α Ψ_{Ω,1}`, einschließlich `Ψ_{Ω,2} ≡ 0`.
   - Bei skalarem `T′` haben beide `Ψ_{Ω,i}` schon die Zusatzordnung, und schädlich ist nur der gemeinsame Nullzweig.
   - Der Satz in H §1.4, im Zweig `Ψ₊ ≡ 0` bleibe nur die Ordnung `2b(q)`, gilt also nur im nichtskalaren Proportionalitätszweig.
3. **Rückfall je `k` (H §1.4).** Im nichtskalaren Proportionalitätszweig gibt das Rückfallpaar `M_q × Ψ_{Ω,1}` in jeder nicht kollinearen Lage die Bézout-Zahl 13 (Skript Teil D2). Die Ränder sind:
   - diag mit `k = 0 / 1 / 2`: −1 / −2 / −3;
   - `jordan₂₊₁` (beide Wahlen von `q`) mit `k = 0 / 1`: −1 / −2;
   - `jordan₃`: −1.

   Mit H4 sind es durchweg −1. Der Rand fällt also nicht nur auf −1, wie H §1.4 für `k = 0` sagt.
4. **„Keine weiteren erzwungenen Teilbarkeiten“ (H §1.5 Punkt 4, §5 Punkt 3).**
   - Belegt ist nur: Aus den benutzten unteren Ordnungsschranken folgt auf den abgefragten Geraden keine weitere Geradenteilbarkeit.
   - Weitere gemeinsame Faktoren aus anderen Identitäten sind nicht ausgeschlossen, auch längs nicht abgefragter Kurven. Sie gehören in die GCD-Aufzählung (`d > 0`).
5. **H4 nach Teilung durch `L` (C38 §3).**
   - In einem Eigenpunkt `e ∉ L` ist `L` eine Einheit des lokalen Rings. `F/L` und `F` haben dort denselben Keim. H4 gilt dort also unverändert auch für die gekürzten Polynome.
   - In Eigenpunkten auf `L` ist H4 für gekürzte Polynome nicht hergeleitet und wird hier nicht benutzt.
6. **Ergänzung zu H §1.5 Punkt 2.** Die Alternative „`S ∩ L = ∅` oder `L` teilt das Büschel“ wird durch §3.1 ersetzt: `|S ∩ L| ≤ 1` gilt ohne Fallunterscheidung nach dem Büschel.

## 2. Teil 2: Zweig (a), `N₂ = 2` — hergeleitet (Prosa), Eingänge übernommen

### 2.1 Eine Familie von Quintiken auf `S` — hergeleitet (Prosa), Eingänge übernommen (A1 §1.1 Punkte 5–6, A2 Satz 7, A3 §0.2, Satz 11)

**Eingänge, übernommen:**

- `U₀ = ⟨w*, v^{(1)}, v^{(2)}⟩ ⊆ V_inv` mit `v^{(2)}|_{p*} = 0`;
- `J₀ = T(U₀) = ⟨j^{(1)}, j*⟩ ⊆ H_Y·P₁`;
- `T(J₀) ⊆ H_Y·P₁` und `(S₀ + T²)(J₀) ⊆ H_Y·P₁` (A1 §1.1 Punkt 6);
- `T` und `S₀` sind fasertreu und kommutieren mit den `A_i` ((V2));
- `ker T = K w*` (A1 Satz 5, A2 §2.2).

Basis der Linearformen: `ℓ₀ = H` und `ℓ₁, ℓ₂` mit `ℓ₁(p*) = ℓ₂(p*) = 0` (Karte `H = 1`, `p*` im Ursprung).

**Darstellungen.**

- Jedes `h ∈ H_Y·P₁` schreibt sich eindeutig als `h = Σ_k ℓ_k(A) h_{G_k}` mit Quadriken `G_k ∈ I₂*`. Die Eindeutigkeit folgt, weil `H ⊗ P₁ → H_Y·P₁` injektiv ist, und `R ↦ h_R` ist bijektiv nach A3 §0.2. Ich schreibe `[h]_k := G_k` und
  ```text
  rep(h) := Σ_k ℓ_k G_k²  ∈ K[Z, X, Y]₅ .
  ```
  `rep` ist additiv und `K`-linear, denn `h_{√c G} = c h_G`. Es hängt nicht von der Basis `ℓ_k` ab: Ein Basiswechsel `ℓ′ = Mℓ` ändert die `G_k` semilinear und lässt `Σ ℓ_k G_k²` fest.
- Für `v ∈ U₀` liegt `ℓ_k(A)v` in `W_even`. Sei `C_k(v) := C_{ℓ_k(A)v} ∈ I₃*` die Kubik nach A2 Satz 7. Diese Zuordnung ist Frobenius-semilinear: `C_k(cv) = √c C_k(v)`.

**Definition.** Sei `𝒪` die Menge der fasertreuen, mit den `A_i` kommutierenden Operatoren `O` mit `O(U₀) ⊆ H_Y·P₁` und `O(w*) = 0`. Dazu gehören `T`, `T²` und `(S₀ + T²)T`. Für `O ∈ 𝒪` und `v, v′ ∈ U₀` setze

```text
(Z1)  Ψ^O(v, v′) := Σ_k [Ov]_k C_k(v′) + Σ_k [Ov′]_k C_k(v),
(Z2)  Q(v)       := rep(Tv) + Σ_k [T²v]_k C_k(v).
```

Beide Ausdrücke sind homogen vom Grad 5 oder null.

- `Ψ^O` ist biadditiv, alternierend (`Ψ^O(v, v) = 0`) und erfüllt `Ψ^O(cv, v′) = √c Ψ^O(v, v′)`.
- `Q(cv) = c Q(v)` und `Q(v + v′) = Q(v) + Q(v′) + Ψ^{T²}(v, v′)`.
- Wegen `Ow* = 0` und `C_k(w*) = 0` sind `Ψ^O` und `Q` auf `U₀ / K w*` wohldefiniert.

Die Familie:

| Name | Definition | Quelle |
|---|---|---|
| `Ψ₁ := Ψ^T(v^{(1)}, v^{(2)})` | `Ψ_{Ω,1}` | A3 Satz 11 |
| `Ψ₂ := Q(v^{(2)})` | `Ψ_{Ω,2}` (wegen `[j*]₀ = [Tj*]₀ = 0`) | A3 Satz 11 |
| `Ψ₃ := Q(v^{(1)})` | `Z U₀² + X U₁² + Y U₂² + Σ_k V_k C_k^{(1)}` | neu |
| `Ψ₄ := Ψ^{T²}(v^{(1)}, v^{(2)})` | `Σ_k W_k C_k^{(1)} + Σ_k V_k C_k^{(2)}` | neu |
| `Ψ₅ := Ψ^{(S₀+T²)T}(v^{(1)}, v^{(2)})` | analog | neu |

Hier ist `V_k := [Tj^{(1)}]_k`, also `T j^{(1)} = T² v^{(1)} = Σ_k ℓ_k(A) h_{V_k}`. Setze `𝒫₀ := span{Ψ₁, …, Ψ₄}` und `𝒫 := 𝒫₀ + KΨ₅`. Die Identität

```text
(Z5)  Q(v^{(1)} + c v^{(2)}) = Ψ₃ + c Ψ₂ + √c Ψ₄
```

folgt aus den Rechenregeln oben.

### 2.2 Verschwinden auf `S` und Ordnungen außerhalb von `q` — hergeleitet (Prosa)

**Auf `S`.** In `P ∈ S` ist die Faser eindimensional, und jedes `O ∈ 𝒪` wirkt als Skalar `o_P`. Ebenso wirkt `T` als `t_P`. Mit `w|_P = κ_P C_w(P)²` für `w ∈ W_even` und `h_G|_P = κ_P G(P)²` (A3 §0.2) gilt in der Karte `H = 1`:

- `C_k(v)(P)² = ℓ_k(P) C₀(v)(P)²`;
- `h|_P = κ_P rep(h)(P)` für `h ∈ H_Y·P₁`.

Daraus folgen:

- `κ_P² Ψ^O(v, v′)(P)² = (Ov)|_P·v′|_P + (Ov′)|_P·v|_P = o_P(v v′ + v′ v) = 0`;
- `κ_P² Q(v)(P)² = ((Tv)|_P)² + v|_P·(T²v)|_P = t_P² v² + t_P² v² = 0`.

Alle Elemente von `𝒫` verschwinden also auf `S`. Das ist die Rechnung von A3 Satz 11(2), C38 (38.6)–(38.7), für jedes `O`.

**In Eigenpunkten.** Jeder Summand liegt in `ℓ·(I₂*)²` oder `I₂*·I₃*`. Daher gilt `ord_e ≥ 2b(e)` (gewichtet in `J`; H §1.2, C38 (38.8)).

**In `p*`.** Sei `φ*` das lineare Funktional auf `W_{p*}` mit `φ*(w|_{p*}) = C_w(p*)²` für `w ∈ W_even`. Sein Kern ist `K w*|_{p*}`, wegen A2 Satz 7 und `C_w(p*) = 0 ⇔ w|_{p*} ∈ K w*|_{p*}`. Für `h = Σ_k ℓ_k(A) h_{G_k}` gilt `φ*(h|_{p*}) = G₀(p*)²`, wegen `C_{h_G} = H·G`. Weil `ℓ_k(p*) = 0` für `k = 1, 2`, ist auch `C_k(v)(p*) = 0` für `k = 1, 2`. Also gilt

```text
Ψ^O(v, v′)(p*)² = φ*(Ov) φ*(v′) + φ*(Ov′) φ*(v),        Q(v)(p*)² = φ*(Tv)² + φ*(T²v) φ*(v).
```

Wegen `ker T_{p*} = K w*|_{p*} = ker φ*` und `T_{p*} ≠ 0` ist `T_{p*} x = φ*(x) e` mit einem festen `e ∈ W_{p*}`. Jedes `O ∈ 𝒪` hat in `p*` die Form `O_{p*} = X ∘ T_{p*}`. Einsetzen gibt in beiden Ausdrücken `2·(…) = 0`. **Jedes Element von `𝒫` hat `ord_{p*} ≥ 1`.** Für `Ψ₁`, `Ψ₂`, `Ψ₄` ist das auch direkt sichtbar, für `Ψ₃` braucht es den Rang 1 von `T_{p*}`.

### 2.3 Leitteile in `q` — hergeleitet (Prosa), Eingänge übernommen (C38 (38.8)–(38.14))

Für `O ∈ 𝒪` sei `O′ := f_q⁻¹ O_q f_q`. Wie bei (38.9) ist `O′` linear auf `K³/Kq`. Sei `x̂` der Wurzelvektor von `v|_q`, also `x̂ = a` für `v^{(1)}` und `x̂ = b` für `v^{(2)}`. Wie (38.10) folgt aus `(Ov)|_q = Σ_k ℓ_k(q) h_{[Ov]_k}|_q = f_q(Σ_k s_k c_{[Ov]_k})`:

```text
Σ_k s_k c_{[Ov]_k} ≡ O′x̂  (mod Kq),        [C_k(v)]_{b(q)} = s_k ι(x̂).
```

Für `rep(Tv)` ist der Teil vom Gewicht `2b(q)` gleich `Σ_k ℓ_k(q) ι(c_{[Tv]_k})² = ι(T′x̂)²`. Mit `B_{O′}(x, y) := ι(O′x)ι(y) + ι(x)ι(O′y)` ergibt sich

```text
[Ψ^O(v, v′)]_{2b} = B_{O′}(x̂, x̂′),        [Q(v)]_{2b} = B_{T′}(x̂, T′x̂).
```

`B_{O′}` ist alternierend, also gilt `B_{O′}(x, y) = det(x, y) B_{O′,0}`. Für `O′ = cT′ + d` gilt `B_{O′} = c B_{T′}`. Nach Cayley–Hamilton in Charakteristik 2 ist `T′² = tr(T′) T′ + det(T′)`, also `B_{T′²} = tr(T′) B_{T′}`. Schreibe `T′a = t₁₁a + t₂₁b` und `T′b = t₁₂a + t₂₂b`. Dann:

```text
(Z3)  [Ψ₁] = Δ B₀,   [Ψ₂] = t₁₂ Δ B₀,   [Ψ₃] = t₂₁ Δ B₀,   [Ψ₄] = (t₁₁ + t₂₂) Δ B₀,
      [Ψ₅] = Δ B_{O′,0}  mit  O′ = (S₀′ + T′²)T′.
```

Die Klammer bezeichnet jeweils den Teil vom Gewicht `2b(q)`. Exakt über GF(2) kontrolliert: Skript Teil A. Kontrolle an einem Zufallsmodell in allen drei Normalformen, mit skalarem und nichtskalarem `T′`: Skript Teil B, keine Abweichung.

`[Ψ₅]` ist nur dann ein Vielfaches von `B₀`, wenn `O′ ∈ span{1, T′}` gilt. Das ist etwa der Fall, wenn `S₀′` mit `T′` kommutiert. Ob das gilt, habe ich nicht untersucht. Deshalb rechne ich unten mit `𝒫₀`.

### 2.4 Ersatzelement und Reduktion des Zweigs (a) — hergeleitet (Prosa)

Nach (Z3) liegt `[Ψ]_{2b}` für jedes `Ψ ∈ 𝒫₀` in `K B₀`. Sei `λ_q : 𝒫₀ → K` der Koeffizient und

```text
(Z4)  V₊ := ker λ_q ⊆ 𝒫₀ .
```

Jedes `0 ≠ Ψ′ ∈ V₊` hat dieselben unteren Schranken wie `Ψ₊` in H §1.4:

- `ord_q ≥ 2b(q) + 1`;
- `2b(e)` in den übrigen Eigenpunkten;
- `≥ 1` in `p*`.

In jeder kollinearen Lage folgt wie in H §1.5 `L | Ψ′`, weil `Ψ′|_L` mindestens 6 Nullstellen hat. Beispiele für Elemente von `V₊`: `Ψ₊ = Δ(t₁₂Ψ₁ + Ψ₂)`, `t₂₁Ψ₁ + Ψ₃` und `(t₁₁ + t₂₂)Ψ₁ + Ψ₄`. Bei skalarem `T′` ist `B₀ = 0` und `V₊ = 𝒫₀`.

**Folgerung.** `V₊ ≠ 0` gilt außerhalb des Zweigs

```text
D:  dim 𝒫₀ ≤ 1 (nichtskalares T′; dann 𝒫₀ = KΨ₁ wegen Ψ₁ ≢ 0)   bzw.   𝒫₀ = 0 (skalares T′).
```

Außerhalb von D tritt ein `Ψ′ ∈ V₊ \ 0` an die Stelle von `Ψ₊`. Alle Zahlen aus H §1.6 und aus §3.4 unten gelten dann wörtlich. Der Zweig (a) aus C38 §5(a) schrumpft damit auf D:

- Im nichtskalaren Fall heißt D: `Ψ₂ = t₁₂Ψ₁`, `Ψ₃ = t₂₁Ψ₁` und `Ψ₄ = (t₁₁ + t₂₂)Ψ₁` als Polynome. Die Faktoren sind durch (Z3) erzwungen.
- Im skalaren Fall heißt D: `Ψ₁ = … = Ψ₄ = 0`.

Hat `V₊` sogar Dimension `≥ 2`, so gibt ein Paar aus `V₊` im Diagonalfall bei allgemeiner Lage `25 − (9 + 4 + 4 + 1) = 7` gegen zulässige `12 − k`. Ich benutze das nicht.

### 2.5 Zweig D erzwingt `Q(v) ≡ 0` — hergeleitet (Prosa)

In D gibt es `α₂, α₃, α₄` mit `Ψ_i = α_i Ψ₀` für ein festes `Ψ₀`. Im nichtskalaren Fall ist `Ψ₀ = Ψ₁`, im skalaren Fall `0`. Nach (Z5) gilt

```text
Q(v^{(1)} + c v^{(2)}) = (α₃ + c α₂ + √c α₄) Ψ₀ .
```

- Ist `α₂ ≠ 0` oder `α₄ ≠ 0`, so hat `α₂γ² + α₄γ + α₃ = 0` eine Lösung `γ = √c ∈ K̄`.
- Sonst ist `Q(v^{(2)}) = Ψ₂ = 0`.

In beiden Fällen gibt es also `v ∈ U₀ \ K w*` mit

```text
(Z6)  Q(v) ≡ 0,   d. h.   Σ_k ℓ_k [Tv]_k²  =  Σ_k [T²v]_k C_k(v)   in K[Z, X, Y]₅ .
```

Im nichtskalaren Fall sind das nach (Z3) genau die `v` mit `det(x̂, T′x̂) = 0`, also die `v`, deren Wurzelwert in `q` ein Eigenvektor von `T′` ist. Die Gleichung `t₁₂γ² + (t₁₁ + t₂₂)γ + t₂₁ = 0` ist die Eigenvektorgleichung (Skript Teil A).

### 2.6 Was im Zweig D bleibt — offen

**Fehlende Aussage (F2).** *Es gibt kein `v ∈ U₀ \ K w*` mit `Q(v) ≡ 0`, also mit `rep(Tv) = Σ_k [T²v]_k C_k(v)` als Polynomidentität vom Grad 5.*

(F2) schließt D aus, im skalaren wie im nichtskalaren Fall (§2.5), und damit den ganzen Zweig (a). Was ich über (Z6) herleiten kann, schließt nicht:

1. **Parität (hergeleitet).**
   - In Charakteristik 2 zerfällt `K[Z, X, Y]₅` in den 18-dimensionalen Raum `E = span{ℓ·G²}` und drei Monome mit lauter ungeraden Exponenten. Der Raum `E` hängt nicht von den Koordinaten ab.
   - `E` ist der gemeinsame Kern von `∂_X∂_Y`, `∂_Y∂_Z` und `∂_Z∂_X`.
   - (Z6) verlangt daher `∂_i∂_j(Σ_k [T²v]_k C_k(v)) = 0` für `i ≠ j`. Danach muss der `E`-Anteil gleich `rep(Tv)` sein.
   - Das sind lineare Bedingungen an Polynome, die sonst nur über `S` gekoppelt sind. Allein widersprechen sie nichts.
2. **In `q` (hergeleitet).** Der Wurzelwert von `v` ist ein Eigenvektor von `T′`, `T′x̂ = θx̂`. Dann liegt `(Tv)|_q = f_q(θx̂)` in `K·v|_q`. Die Bedingungen vom Gewicht `2b + 1` betreffen Daten erster Ordnung der Kubiken in `q`. Die Faser in `q` legt diese Daten nicht fest. So ergibt sich kein Widerspruch.
3. **In `p*` (hergeleitet).**
   - Der Konstantterm von (Z6) gilt automatisch (§2.2).
   - Der Linearteil gibt `x [Tv]₁(p*)² + y [Tv]₂(p*)² = Σ_k [T²v]_k(p*) dC_k(v) + C₀(v)(p*) d[T²v]₀`.
   - Das ist eine lineare Bedingung an Ableitungen in `p*`. Die zweidimensionale Faser in `p*` legt diese nicht fest.
4. **Der Weg aus C38 §5(a).**
   - Die Relationen aus Satz 10(2) (`a₁u₁ + a₂u₂ = 0`, `Δu_k = a_{3−k} L(j*)` auf `Ω`) sind Bedingungen an die Werte `u_k(ω) = λ_ω (c_{R_k}·n_ω)²` auf `Ω`.
   - Der einzige Übergang zur `Y`-Seite läuft über `χ∘M`, `χ∘N` und `ψ_b`. Diese sind in `p*` getragen bzw. werden dort ausgewertet.
   - In `p*` verschwinden aber alle Elemente von `𝒫` schon aus Rangsgründen (§2.2). Auf Ordnung 0 entsteht so keine neue Bedingung.
   - Die Unabhängigkeit der sechs Kubiken modulo `w*` (`dim H₇ = 7`) wird von (Z6) nicht berührt. (Z6) betrifft nur ein `v`, und dessen Kubiken `C₀(v), C₁(v), C₂(v)` bleiben unabhängig.
5. **`Ψ₅`.** Liegt `Ψ₅` nicht in `KΨ₁` und hat es einen zu `B₀` proportionalen Leitteil, so ist D verlassen. Liegt `Ψ₅ ∉ KΨ₁`, aber `[Ψ₅] ∉ K B₀`, so gibt `Ψ₁ × Ψ₅` im Diagonalfall `25 − 13 = 12`, Rand 0. Das reicht nicht.

**Rückfall in D** (Skript Teil D2, nicht kollineare Lagen, Paar `M_q × Ψ₁`): Bézout-Zahl 13 überall, Rand mit H4 durchweg −1. D muss also wirklich ausgeschlossen werden.

**Einschätzung.** Am aussichtsreichsten scheint mir ein Paritätsargument nach dem Vorbild von A2 Hilfssatz 8b und Satz 8. (Z6) ist eine Identität vom Typ „gerader Anteil gleich Quadratsumme“, und Satz 8 hat aus solchen Identitäten `r_λ`-Widersprüche gezogen. Ein Ansatz: (Z6) über die Zuordnung `L·R ↦ L(A)²h_R` (A3 §0.2) in eine Aussage über `H₇` übersetzen und mit `r_λ = 3` koppeln. Durchgeführt habe ich das nicht.

## 3. Teil 3: Zweig (b), `N₂ = 2`, kollineare Lagen — hergeleitet (Prosa), Eingänge übernommen

### 3.1 Interpolation auf `L` — hergeleitet (Prosa), Eingänge übernommen (C38 §5(b), A2 §4, Plan §1.3)

Sei `L` eine `E*`-invariante Gerade durch `q` und `p*`.

**Einschränkung auf `L`.** Nach C38 §5(b) ist `Q*|_L = D_L·n_L`. Dabei ist `n_L` ein fester Normalenvektor der Ebene `L̂`, und `D_L ≠ 0` ist eine binäre Quadrik, die genau in den Eigenpunkten auf `L` verschwindet. Für `w ∈ W_even` folgt

```text
C_w|_L = D_L · m_w,     m_w(P) := n_L · E_w P   (Linearform auf L̂).
```

`m_w` hängt nicht vom Vertreter `E_w + μI + νE*` ab, weil `n_L·P = n_L·E*P = 0` auf `L̂`. Schreibe `m_k(v) := m_{ℓ_k(A)v}`.

**Bedingungen auf `S ∩ L`.** In `P ∈ S ∩ L` ist `D_L(P) ≠ 0`. Die Relationen `C_k(v)(P)² = ℓ_k(P) C₀(v)(P)²` (A2 §4) werden zu

```text
(Z7)  m_k(v)(P)² = ℓ_k(P) · m₀(v)(P)²     (k = 1, 2, Karte H = 1).
```

**Werte in `p*` und `q`.**

- In `p*`: `m_k(v^{(2)})(p*) = 0` für alle `k`, und `m_k(v^{(1)})(p*) = 0` für `k = 1, 2`. Dagegen ist `m₀(v^{(1)})(p*) =: γ ≠ 0`, wegen `C₀^{(1)}(p*) ≠ 0` und `D_L(p*) ≠ 0`.
- In `q`: `m_k(v)(q) = s_k n_L·x̂`, nach (38.10) und `n_L·q̂ = 0`.

**Parametrisierung.** Sei `P(t) = p̂* + t d̂` mit `d̂ = (0, d₁, d₂)`, `q̂ = P(t_q)`, `t_q ≠ 0`. Dann gilt `ℓ_k(P(t)) = t λ_k` mit `λ_k := ℓ_k(d̂)` für `k = 1, 2`, und `(λ₁, λ₂) ≠ 0`. Sonst lägen beide `ℓ_k` in `K ℓ_L`, im Widerspruch zu ihrer Unabhängigkeit. Außerdem `s_k² = ℓ_k(q) = t_q λ_k`.

**(i) Das Tripel zu `v^{(2)}`.** Es gilt `m_k(t) = μ_k t` mit `μ_k t_q = s_k n_L b`, also `μ_k² = t_q λ_k μ₀²`. (Z7) gibt für `t ≠ 0`, dass `μ_k² = t λ_k μ₀²`. Zusammen folgt `(t + t_q) λ_k μ₀² = 0` für `k = 1, 2`. **Ist `n_L·b ≠ 0`, so ist `μ₀ ≠ 0` und `t = t_q`, also `P = q ∉ S`. Dann ist `S ∩ L = ∅`.**

**(ii) Der Fall `n_L·b = 0`.** Dann verschwinden alle `m_k(v^{(2)})` in `p*` und `q`, sind also null. `L` teilt `C₀^{(2)}`, `C₁^{(2)}` und `C₂^{(2)}`.

**(iii) Das Tripel zu `v^{(1)}`.** Es gilt `m₀(t) = γ + δt` und `m_k(t) = μ_k t` mit `μ_k² = λ_k (n_L a)²/t_q`. (Z7) gibt `λ_k (t (n_L a)²/t_q + (γ + δt)²) = 0`. Mit `λ_k ≠ 0` folgt

```text
t_q δ² t² + (n_L a)² t + t_q γ² = 0 .
```

Für `n_L a ≠ 0` ist das nicht die Nullgleichung. Die Wurzeln sind `t_q` und höchstens noch `γ²/(δ² t_q)`. **Also gilt `|S ∩ L| ≤ 1`, falls `n_L a ≠ 0`.**

**(iv) Zusammen.** `n_L a` und `n_L b` sind nicht beide null, weil `a, b` eine Basis bilden (38.11). Also gilt **`|S ∩ L| ≤ 1` immer**, und `S ∩ L = ∅` außer bei `n_L b = 0`.

**(v) Der Unterzweig.** Ist `n_L b = 0`, so gilt nach (38.18) `Ψ₂|_L = D_L² l₂` mit `l₂(q) = (n_L T′b)²`. Ist `n_L T′b ≠ 0`, so ist `l₂` eine von null verschiedene Linearform mit Nullstelle `p*`. Dann hat `Ψ₂` auf `L` außer in Eigenpunkten und `p*` keine Nullstelle, und `S ∩ L = ∅`. Damit:

```text
S ∩ L ≠ ∅   ⟹   Σ_L :  n_L b = 0  und  n_L T′b = 0
            ⟹   b ∈ K p̂* (mod q)  und  T′b ∈ K b
            ⟹   ker n_L = K b ist T′-invariant  ⟹  n_L T′ ∈ K n_L   (38.18).
```

Der vorletzte Schritt gilt, weil `n_L` auf dem zweidimensionalen Raum `K³/Kq` nicht null ist.

Kontrolle (Skript Teil C, diag, `L = qq₂`, 40 Zufallsinstanzen über GF(2⁸), alle Punkte von `L` durchlaufen):

- das Tripel zu `v^{(2)}` mit `n_L b ≠ 0`: nie ein weiterer Punkt;
- das Tripel zu `v^{(1)}`: genau ein weiterer Punkt, wie die Rechnung zulässt;
- bei `n_L b = 0`: stets `L | C_k^{(2)}`.

Das ist die Interpolation, die der Plan in §2 als vorläufig „höchstens ein weiterer Punkt je `v`“ führte. Für `v^{(2)}` ist der weitere Punkt `q` selbst.

### 3.2 Folgerung für `b_L` — hergeleitet (Prosa)

Es gilt `b_L := |S ∩ L| ≤ 1` in jeder kollinearen Lage, und `b_L = 0` außerhalb von `Σ_L`. Weder `Ψ` noch die Frage, ob `L` das Büschel teilt, wird dafür gebraucht.

Die Eigenpunkte auf `L`, die in `P₁` liegen, gehören nicht zu `S`. Sie sind in `k` gezählt (`|S| = 13 − k`).

### 3.3 Die Invarianz (38.18) selbst — offen

**Umformung, hergeleitet.** `ker n_L` ist auf `K³/Kq` die Gerade durch `p̂*`. Mit `p̂* = (1, 0, 0)` in der Basis `(H, X, Y)` gilt `f_q(p̂*) = h₀|_q`. Daher

```text
n_L T′ ∈ K n_L   ⟺   T_q(h₀|_q) ∈ K h₀|_q .
```

Im Unterzweig `Σ_L` gelten zusätzlich `v^{(2)}|_q ∈ K h₀|_q` und `j*|_q ∈ K v^{(2)}|_q`.

**Kein Ausschluss.** Einen Ausschluss dieser Invarianz habe ich nicht gefunden. Die beiden vorgeschlagenen Wege tragen nicht:

- Über `r_λ = 3`: Das Argument von (38.11) braucht ein Funktional auf `W_q`, das `H₇` annulliert. Hier geht es um ein Eigenvektor-Kriterium für `T_q`, und `T_q` ist von `H₇` unabhängig.
- Über die `Ω`-Gleichungen: Diese erreichen die Faser `q` nicht (§2.6 Punkt 4).

Für die Zählung ist die Invarianz nach §3.2 nicht mehr nötig. Gebraucht wird nur `b_L ≤ 1`.

### 3.4 Zählung in den kollinearen Lagen mit gezähltem `b_L` — hergeleitet (Prosa), Ordnungen übernommen (H §1.4, C38 §2.3, §4)

Paar `M_q/L × Ψ′/L` (Grad 5 und 4) mit `Ψ′ ∈ V₊ \ 0`. Wo D nicht eintritt, ist `Ψ′ = Ψ₊`. Die Ordnungen nach Teilung sind die Ordnungen von `M_q` und `Ψ′` minus die von `L`. Gewichtete Ordnungen sind additiv, weil die Bewertung monomial ist. `L` hat folgende Ordnungen:

- `L = X` hat in `J` das Gewicht 1;
- die Tangente `Y` hat in `J` (`jordan₂₊₁`) das Gewicht 2;
- die Tangente `Y = T + X²` hat in `J` (`jordan₃`) das Gewicht 2.

| Lage | `|S \ L|` ≤ | Rechnung |
|---|---|---|
| diag, `L = qq₂` | 9 | `20 − (3·2 + 1·1 + 2·2 + 0)` |
| `jordan₂₊₁`, `q = J`, `L = X` | 9 | `20 − (⌈5·4/2⌉ + 1·1 + 0)` |
| `jordan₂₊₁`, `q = J`, `L = Y` | 10 | `20 − (⌈4·3/2⌉ + 2·2 + 0)` |
| `jordan₂₊₁`, `q = s`, `L = X` | 9 | `20 − (3·2 + ⌈3·3/2⌉ + 0)` |
| `jordan₃`, `L = Y` | 10 | `20 − (⌈6·5/3⌉ + 0)` |

Das stimmt mit H §1.6 (dort mit `b_L = 4`) und C38 (38.17) überein. Dazu kommen `b_L ≤ 1` (§3.2) und H4 in Eigenpunkten aus `P₁` abseits von `L` (§1 Punkt 5). Der ungünstigste Eigenpunkt in `P₁` wird zuerst auf `L` gelegt.

| Lage | `k` | zulässig | Rand `b_L = 0` | Rand `b_L ≤ 1` |
|---|---|---|---|---|
| diag kollinear | 0 / 1 / 2 | 12 / 11 / 10 | +3 / +2 / +2 | +2 / +1 / +1 |
| `jordan₂₊₁`, `q = J`, `L = X` | 0 / 1 | 12 / 11 | +3 / +2 | +2 / +1 |
| `jordan₂₊₁`, `q = J`, `L = Y` | 0 / 1 | 12 / 11 | +2 / +2 | +1 / +1 |
| `jordan₂₊₁`, `q = s`, `L = X` | 0 / 1 | 12 / 11 | +3 / +2 | +2 / +1 |
| `jordan₃`, `L = Y` | 0 | 12 | +2 | +1 |

Zwei Zeilen brauchen H4 abseits von `L`, um von 0 auf +1 zu kommen:

- diag kollinear mit `k = 2`: H4 in `q₃ ∉ L`;
- `jordan₂₊₁`, `q = J`, `L = Y` mit `k = 1`: H4 in `s ∉ L`.

Der kleinste Rand in den kollinearen Lagen ist +1 (Skript Teil D). Gegenüber H §1.6 entfällt die Zusatzregel „`L` teilt das Büschel nicht“.

## 4. Teil 4: `N₂ = 1` — hergeleitet (Prosa), offen

### 4.1 Der Proportionalitätszweig — hergeleitet (Prosa), offen

Bei `N₂ = 1` gibt es kein `q`. Die Familie aus §2.1 ist trotzdem definiert, mit denselben Eingängen: `U₀`, `J₀`, (R5), `ker T = K w*`, `v^{(2)}|_{p*} = 0`. Jedes Element von `𝒫₀` hat `ord_e ≥ 2b(e)` und `ord_{p*} ≥ 1` (§2.2).

- Ist `dim 𝒫₀ ≥ 2`, so gibt es zwei unabhängige Quintiken mit diesen Ordnungen. Das ist das Paar `Ψ × Ψ′` aus H §3.
- Ist `dim 𝒫₀ ≤ 1`, so liefert (Z5) wörtlich wie in §2.5 ein `v ∈ U₀ \ K w*` mit `Q(v) ≡ 0`.

**Der Zweig „`Ψ_{Ω,1} ∥ Ψ_{Ω,2}`“ ist also in (F2) enthalten.** Ohne Leitteilkontrolle sehe ich keinen anderen Weg als (F2). Bei `N₂ = 1` ist auch `Ψ₁ ≢ 0` nicht gesichert. Unter (F2) wird das nicht gebraucht.

### 4.2 H4 im gewichteten Eigenpunkt `J` — hergeleitet (Prosa), Eingänge übernommen (H §1.2, C38 (38.8), (38.15), (38.16))

Sei `J ∈ P₁` der Jordanpunkt von `jordan₂₊₁` (`r = 2`) bzw. `jordan₃` (`r = 3`). Lokale Koordinaten sind `(x, y)` mit den Gewichten `(1, r)`, wobei `y = Y` bzw. `y = T = Y + X²/Z`. Das Bild von `ι_J` ist `V_J = span{y, x^r}` (C38 (38.8)).

**Faserfunktional.** Die Faser ist eindimensional. Die Auswertung ist `w|_J ↔ (n·E_w Ĵ)²` mit `n·Ĵ = 0` (H §1.2, übernommen nach A8 §8.4). Die Herleitung dort benutzt nicht, dass der Punkt gewöhnlich ist. Also ist `η(x) := n·x` ein von null verschiedenes lineares Funktional auf `K³/KĴ`.

**Gewichtete Richtung.** `η ∘ ι_J⁻¹` ist ein von null verschiedenes Funktional auf `V_J`. Bis auf einen Faktor ist es die Auswertung in genau einer gewichteten Richtung `τ`:

- Ist `η(ι⁻¹x^r) ≠ 0`, so ist `τ = (1, μ)` mit `μ = η(ι⁻¹y)/η(ι⁻¹x^r)`.
- Sonst ist `τ = (0, 1)`.

Die Auswertung in `τ` ist ein Ringhomomorphismus von `K[x, y]`.

**Leitteile verschwinden in `τ`.** Die gewichteten Leitteile vom Gewicht `2r` von `M_x`, `Φ_{u,x}`, `Φ_{w,x}` und von jedem Element von `𝒫` sind Summen von Produkten zweier Elemente von `V_J`. Ihr Wert in `τ` ist die Rechnung aus H §1.7 bzw. (38.15), mit den Fasergleichungen in `J`:

- `η(E_{C_k(v)}Ĵ) = √ℓ_k(J)·A_v`;
- `Σ_k √ℓ_k(J) η(c_{[Ov]_k}) = √o_J·A_v`.

Diese Rechnung gibt 0. Für `Q(v)` ist der Wert `(√t_J A_v)² + t_J A_v·A_v = 0`. Eine gewichtete Form vom Gewicht `2r`, die in `τ` verschwindet, ist durch `y + μx^r` bzw. durch `x^r` teilbar.

**Zurückziehen.** Sei `π : K[[x, y]] → K[[u, v]]` gegeben durch `x ↦ u`, `y ↦ v^r`. Diese Erweiterung ist frei vom Rang `r`, und `I_J(F, G) = I₀(πF, πG)/r` (C38 (38.16)). Gewichtete Ordnungen und Leitformen gehen über in gewöhnliche Ordnungen und Leitformen. Der gemeinsame Faktor wird zu

- `v^r + μu^r`, also `(v + √μ u)²` für `r = 2` und ein Produkt dreier verschiedener Linearfaktoren für `r = 3`, `μ ≠ 0`;
- bzw. zu `v³` oder `u^r`.

In jedem Fall haben `πF` und `πG` eine gemeinsame Tangente. Nach einer Aufblasung treffen sich die strikten Transformierten im zugehörigen Punkt der Ausnahmekurve, also `I₀ ≥ ab + 1`. Damit

```text
(Z8)  I_J(F, G) ≥ ⌈(ab + 1)/r⌉   für nichtnullige, teilerfremde, ungekürzte F, G aus der Liste.
```

Für `a = b = 2r` (zwei Elemente von `𝒫₀`) ergibt das `4r + 1` statt `4r`. **Jedes Paar gewinnt in `J` also 1**, genau wie in einem gewöhnlichen Eigenpunkt. (Z8) ist neu und nur hier hergeleitet. Es sollte gegengelesen werden, bevor es trägt.

### 4.3 Zahlen `N₂ = 1` — hergeleitet (Prosa), Skript Teil D3

Paar aus zwei unabhängigen Elementen von `𝒫₀`, Bézout-Zahl 12 in jeder Normalform (H §3). Zulässig ist `14 − k`.

| Normalform | `k` | ohne H4 | H4 nur gewöhnlich | H4 auch in `J` (Z8) |
|---|---|---|---|---|
| diag | 0 / 1 / 2 / 3 | +2 / +1 / 0 / −1 | +2 durchweg | +2 durchweg |
| `jordan₂₊₁` | 0 / 1 / 2 | +2 / +1 / 0 | +2 / +1 / +1 | +2 durchweg |
| `jordan₃` | 0 / 1 | +2 / +1 | +2 / +1 | +2 durchweg |

### 4.4 Einschätzung — hergeleitet (Prosa)

H4 in `J` halte ich mit (Z8) für erledigt, vorbehaltlich einer Lesung. Damit ist der Rand bei `N₂ = 1` und `d = 0` überall +2. Das ist mehr als bei `N₂ = 2`.

Der Proportionalitätszweig hängt ganz an (F2). Ich halte (F2) für lösbar, aber nicht mit lokalen Mitteln. Weder `q` noch `p*` noch die Eigenpunkte geben Bedingungen an die Daten erster Ordnung, die (Z6) betreffen. Nötig ist eine globale Kopplung, am ehesten die Paritätsmethode von A2 §3 mit `r_λ = 3`. Bei `N₂ = 1` ist (F2) zugleich die einzige fehlende Aussage vor der GCD-Aufzählung.

## 5. Teil 5: Tabelle — hergeleitet (Prosa)

Rand bei `d = 0`. Bedeutung des Status:

- „geschlossen“: Im teilerfremden Fall mit nichtnulligen Formen folgt `|S| ≤` zulässige Höchstzahl, also ein Widerspruch.
- „offen“: Die genau fehlende Aussage steht dabei.

Für jede Zeile mit Status „geschlossen“ gilt zusätzlich:

- Vorausgesetzt sind `M_q ≢ 0` (Plan §5 Punkt 4, offen) und die Teilerfremdheit. Beide sind Gegenstand der GCD-Aufzählung, die hier nicht beginnt.
- Bei `N₂ = 2` gilt die Zeile in den Zweigen „`Ψ₊ ≢ 0`“ und „(a) außerhalb D“ gemeinsam, mit `Ψ′ ∈ V₊ \ 0`.

**`N₂ = 2`.**

| Lage | Zweig | Paar | Rand (`k = 0, 1, 2`) | Status |
|---|---|---|---|---|
| diag, allgemein / Gegenseite | nicht D | `M_q × Ψ′` | +3 / +3 / +3 mit H4 (+3 / +2 / +1 ohne) | geschlossen |
| diag, kollinear | nicht D, außerhalb `Σ_L` | `M_q/L × Ψ′/L`, `b_L = 0` | +3 / +2 / +2 | geschlossen |
| diag, kollinear | nicht D, `Σ_L` | dto., `b_L ≤ 1` | +2 / +1 / +1 | geschlossen |
| `jordan₂₊₁`, `q = J`, allgemein | nicht D | `M_J × Ψ′` | +2 / +2 mit H4 in `s` | geschlossen |
| `jordan₂₊₁`, `q = J`, `p*` auf `X` | nicht D | `M_J/L × Ψ′/L`, `b_L ≤ 1` | +2 / +1 | geschlossen |
| `jordan₂₊₁`, `q = J`, `p*` auf `Y` | nicht D | dto. | +1 / +1 (H4 in `s`) | geschlossen |
| `jordan₂₊₁`, `q = s`, allgemein / Gegenseite `Y` | nicht D | `M_s × Ψ′` | +3 / +2 ohne (Z8), +3 / +3 mit (Z8) | geschlossen |
| `jordan₂₊₁`, `q = s`, `p*` auf `X` | nicht D | `M_s/L × Ψ′/L`, `b_L ≤ 1` | +2 / +1 | geschlossen |
| `jordan₃`, allgemein | nicht D | `M_J × Ψ′` | +2 | geschlossen |
| `jordan₃`, `p*` auf `Y` | nicht D | `M_J/L × Ψ′/L`, `b_L ≤ 1` | +1 | geschlossen |
| jede Lage | D, `T′` nichtskalar (`𝒫₀ = KΨ₁`) | Rückfall `M_q × Ψ₁` | −1 mit H4 | **offen: (F2)** |
| jede Lage | D, `T′` skalar (`𝒫₀ = 0`) | Rückfall Plan + H §2.2 | ≤ 0 | **offen: (F2)** |
| kollinear | Invarianz (38.18) | — | wird nach §3.2 nicht gebraucht | offen, entbehrlich |

**`N₂ = 1`.**

| Normalform | Zweig | Paar | Rand (`k = 0, …`) | Status |
|---|---|---|---|---|
| diag | `dim 𝒫₀ ≥ 2` | zwei Elemente von `𝒫₀` | +2 durchweg (H4) | geschlossen |
| `jordan₂₊₁` | `dim 𝒫₀ ≥ 2` | dto. | +2 / +1 / +1 mit H4; +2 durchweg mit (Z8) | geschlossen (mit (Z8) ohne Rest) |
| `jordan₃` | `dim 𝒫₀ ≥ 2` | dto. | +2 / +1; +2 / +2 mit (Z8) | geschlossen (mit (Z8) ohne Rest) |
| jede | `dim 𝒫₀ ≤ 1` | — | — | **offen: (F2)** |

**Genau fehlende Aussagen:**

- **(F2)** aus §2.6: Kein `v ∈ U₀ \ K w*` erfüllt `rep(Tv) = Σ_k [T²v]_k C_k(v)`. Das deckt Zweig D bei `N₂ = 2` und den Proportionalitätszweig bei `N₂ = 1`.
- Eine Lesung von (Z8). Ohne (Z8) bleiben bei `N₂ = 1` die Ränder +1 in `jordan₂₊₁` mit `k = 1, 2` und in `jordan₃` mit `k = 1`. Auch diese Ränder sind positiv.

## 6. Prüfliste aus Plan §4, angewandt — hergeleitet (Prosa), Liste übernommen (Plan §4)

1. **Semilineare Skalare.**
   - `C_k(cv) = √c C_k(v)`, `h_{√c G} = c h_G` und `rep(ch) = c·rep(h)` sind in §2.1 ausgeschrieben.
   - Die Faktoren in (Z5) (`c` und `√c`) und in (Z3) (`t_{ij}` ohne Wurzeln, weil `T′` linear ist) sind nachgerechnet, im Skript Teil A exakt.
   - Erfüllt.
2. **Teilerliste.** Nicht aufgestellt. **Offen**, gehört zur GCD-Aufzählung.
3. **Teilerfremdheit vor Bézout.** Alle Ränder gelten nur bei `d = 0`. Die Teilerfremdheit von `M_q` und `Ψ′` ist **offen**, ebenso die zweier Elemente von `𝒫₀` bei `N₂ = 1`.
4. **Reduzible binäre Zweige.** `B₀` kann ein Quadrat sein. Das senkt keine der benutzten Schranken. In (Z8) ist der doppelte Faktor `(v + √μu)²` ausdrücklich zugelassen. Sonst **offen**.
5. **Buchung (7.1).** Bei `d = 0` nicht nötig.
6. **Restquotienten komponentenweise.** In §3.4 wird `L` aus `M_q` und `Ψ′` einzeln geteilt, mit eigenen Restordnungen. `b_L` wird getrennt gezählt. Erfüllt.
7. **Ordnungen je Polynom hergeleitet.**
   - Für `Ψ₃`, `Ψ₄`, `Ψ₅` sind sie in §2.2 hergeleitet.
   - In `p*` ist für `Ψ₃` ein eigenes Argument nötig (Rang 1 von `T_{p*}`). Es ist nicht aus `Ψ₁` übernommen.
   - Die Ordnungen von `M_q` und `Ψ₊` sind übernommen (H, C38) und durch `Ψ′ ∈ V₊` ersetzt.
   - Erfüllt.
8. **Übertragung zwischen Lagen.**
   - §3.1 ist für jede kollineare Lage gleich, weil nur die Werte in `p*` und `q` und die `S`-Relationen eingehen.
   - Die Ordnungen von `L` in `J` sind je Lage einzeln angegeben (§3.4).
   - H4 abseits von `L` ist begründet (§1 Punkt 5), auf `L` nicht benutzt.
   - Erfüllt.
9. **Größter GCD-Grad.** Er ist `min(6, 5) = 5` bzw. 4 nach Teilung durch `L`, bei `N₂ = 1` gleich 5. Nicht gerechnet, **offen**.
10. **Skript und Prosa am selben Stand.** Der Originallauf steht in §7. Die Zahlen in §§1, 2.6, 3.4, 4.3 und 5 sind die Ausgabe von Teil D. Erfüllt.

## 7. Skript — hergeleitet (Prosa)

Datei: `claudecode-char2-r0-sieben-zweige.py`, nur Standardbibliothek, ohne Abhängigkeit von anderen Skripten. Befehl im Verzeichnis der Datei:

    python3 -I -B claudecode-char2-r0-sieben-zweige.py

Python 3.13.18, Exitcode `0`, Laufzeit 0.3 s (Ausgabe des Skripts), letzte Zeile vor der Laufzeit `violations: 0`. SHA-256: `1cd572e9f5a23a243c061329a5c1b5287d543f6f92febd1d6d8443da9b065d60`.

| Teil | Inhalt | Ergebnis |
|---|---|---|
| A | Exakte Polynomidentitäten über GF(2): `B₀`-Formel, `B(a,b) = Δ B₀`, Cayley–Hamilton, `B_{T′²} = tr(T′) B_{T′}`, `B_{cT′+d} = c B_{T′}`, die vier Leitteile (Z3), die Eigenvektorgleichung zu (Z5) | 11 Identitäten, keine Abweichung |
| B | Zufallsmodell über GF(2⁸): Leitteile von `Ψ₁ … Ψ₄` in `q` für diag, `jordan₂₊₁` (`q = J`) und `jordan₃`, jeweils mit skalarem und nichtskalarem `T′`, je 30 Instanzen; Ordnung der Elemente von `V₊` | Leitteile wie (Z3) in allen 180 Instanzen; `V₊`-Ordnung `≥ 2b + 1`, in allen 540 Kombinationen genau `2b + 1` |
| C | Zufallsmodell über GF(2⁸), diag, `L = qq₂`: Lösungen der `S`-Relationen auf `L` | `v^{(2)}`, `n_L b ≠ 0`: 0 weitere Punkte; `v^{(1)}`: genau 1; `n_L b = 0`: stets `L \| C_k^{(2)}` |
| D | Zählarithmetik der unteren Schranken: `N₂ = 2` mit `b_L ∈ {0, 1}` und H4; Rückfall in D; `N₂ = 1` mit und ohne (Z8) | Tabellen §§3.4, 4.3, 5, Rückfall §1 Punkt 3 |

Die Zufallszahlen haben feste Startwerte. Die Teile B und C legen nur die hergeleiteten lokalen Bedingungen auf. Dass das Modell die Formeln erfüllt, zeigt nur deren innere Stimmigkeit. Ein Argument ist es nicht.
