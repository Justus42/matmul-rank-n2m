Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r₀ = 7`: `V₊ ≠ 0` bzw. `dim P₀ ≥ 2` über das Vektorpaar

## 0. Ergebnis vorab, Lesestand, Marken

**hergeleitet (Prosa).** Ein Ausschluss des schädlichen Zweigs gelingt nicht. Es fehlt genau eine Aussage, die Nichtentartungsaussage (V) aus §6. Sie betrifft die tatsächlichen Daten `E(v¹), E(v²)` des Paars und hat drei Teile, je einen für die Fälle (a), (b) und (c) aus §2.3. Was hier steht:

1. **Reduktion (§§2–5).** Der schädliche Zweig zerfällt nach der Form `q = Q/Ψ₀` in drei Fälle. Jeder Fall wird zu einem Gleichungssystem in den `T`-Daten des Paars, mit `E(v¹), E(v²)` als Parametern:
   - (c) `Q ≡ 0` auf `U₀`: ein `K`-lineares System `Λ_Q` in 27 Unbekannten (§3);
   - (a) zwei isotrope Richtungen: ein additives System `A y^{[2]} + τ B y = 0` in `y ∈ K¹²` (§4);
   - (b) eine isotrope Richtung: ein additives System derselben Bauart (§5).
2. **Ein `τ`-freies Kriterium (§4.3).** Für (a) und (b) liegt jede Lösung, für jedes `τ ≠ 0` in `K̄`, in einem `K`-linearen Raum `M_∞`, der nicht von `τ` abhängt und in endlich vielen linearen Schritten berechnet wird. Liegt `M_∞` in `{Tv|_{p*} = 0}` oder (bei `N₂ = 2`) in `{θ_a = θ_b}`, so ist der Fall für dieses Paar ausgeschlossen.
3. **Rechnung (Skript, §8).** Für jedes gerechnete Paar sind (a), (b) und (c) ausgeschlossen. Die Paare sind Zufallsdaten über GF(2⁸): allgemeine Paare und Paarmodelle mit `|S| = 6` (mit `q`) bzw. `|S| = 8` (ohne `q`), in allen drei Normalformen und beiden Lagen von `q`.
4. **Wer die Arbeit tut.** In (a) und (b) leistet der Ausschluss die Konstantenfreiheit `[Tv²]₀ = [T²v²]₀ = 0` zusammen mit der Kopplung der beiden Vektoren. Das Identitätssystem allein hat in Modellen für jedes `τ` Lösungen mit den richtigen Charakteren auf `S`, in `p*` und in `q` (§4.2). Die Überbestimmtheit auf `|S| ≥ 11` wird nicht benutzt. Sie geht nur über die Lage der Paardaten ein.
5. **Warum das kein Ausschluss für das tatsächliche Paar ist (§6).** Die Kriterien versagen auf einer echten Zariski-abgeschlossenen Teilmenge der Paardaten. In den Modellen mit `q` ist sie sichtbar: Etwa 3 % der Modelle haben einen nichtnullen Kern von `Λ_Q`. In allen gerechneten Fällen fällt sie in `{Tv¹|_{p*} = 0}` und wird damit vom Eingang `J₀|_{p*} ≠ 0` erledigt. Dass das für die tatsächlichen Daten so ist, ist genau (V).

**übernommen (Auftrag).** Gegenstand ist die schwächere Aussage aus C39 §5: bei `N₂ = 2` und nichtskalarem `T′` die Aussage `dim P₀ ≥ 2`, das heißt `V₊ = ker L_q ≠ 0`; bei `N₂ = 2` und skalarem `T′` die Aussage `P₀ ≠ 0`; bei `N₂ = 1` die Aussage `dim P₀ ≥ 2`. Dabei ist `P₀ = span(Ψ₁, …, Ψ₄)`. Nicht Gegenstand ist (F2).

**übernommen (Auftrag).** Bezeichnungen, alle Dateien in `erkundung/steigung-150-31/quadratisch/`:

- Z: `claudecode-char2-r0-sieben-zweige.md`;
- F2: `claudecode-char2-r0-sieben-f2.md` und sein Skript;
- C38: `chatgpt-38-char2-hebel-lesung.md`;
- C39: `chatgpt-39-char2-zweige-lesung.md`;
- A1, A2, A3: `antigravity-char2-r0-sieben.md`, `-2.md`, `-3.md`.

**hergeleitet (Prosa).** Lesestand am 5.12.2026, Zweig `main`, Commit `a139f90f3c1771549e91cce37c6d0f02a2ba1e94`:

- F2 vollständig, mit Skript;
- C39 §§1.3–1.5, §3.3, §5;
- Z §§2.1–2.6;
- C38 §§1–2;
- A1 §§1.1–1.2; A3 §0.2, §1.1.

**hergeleitet (Prosa).** Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, A2 über die in F2 zitierten Stellen hinaus.

**hergeleitet (Prosa).** Marken: „hergeleitet (Prosa)“ heißt, ich habe den Schritt hier selbst aufgeschrieben. „übernommen (Quelle)“ heißt, der Schritt stammt aus der genannten Quelle. „offen“ heißt, der Schritt fehlt. Das Skript ist kein Argument. Zahlen aus dem Skript sind als Rechnung an Zufallsdaten gekennzeichnet.

## 1. Rahmen und Ziele

### 1.1 Eingänge

**übernommen (F2 §1.1, §1.3, §2.1–2.4; Z §2.1–2.2; C38 §2.2; A2 Satz 8).** Es gelten die Eingänge aus F2 §1.1 und die Daten eines Vektors aus F2 §1.3. Insbesondere:

- `U₀ = ⟨w*, v¹, v²⟩` mit `ker T = K w*`, `v²|_{p*} = 0`, und `v¹|_{p*}, w*|_{p*}` bilden eine Basis von `W_{p*}`;
- `T_{p*} x = φ*(x) e` mit `ker φ* = K w*|_{p*}` (Z §2.2);
- Konstantenfreiheit `[Tv²]₀ = [T²v²]₀ = 0` (A3 Satz 11, C38 (38.5), F2 §4.4);
- `E(v) = (E₀, E₁, E₂)` mit `C_k(v) = (E_kP)·Q*`, `[Tv]_k = g_k`, `[T²v]_k = g′_k`;
- `Q(v) = rep(Tv) + Σ_k [T²v]_k C_k(v)`;
- `Q(v) ≡ 0` genau dann, wenn (Par) für `g′` gilt und `Tv = Σ_i f_i(A) h_i`, mit `g_{k,i} = √φ_{k,i}`, wobei `φ_{k,i}` der Koeffizient von `ℓ_k` in `f_i` ist (F2 §2.4);
- für `h = Σ_k ℓ_k(A) h_{G_k}` gilt `h|_{p*} = f_{p*}(g₀)` mit einer Frobenius-semilinearen Bijektion `f_{p*} : K³/Kp̂* → W_{p*}` (F2 §3.4 Punkt 5).

**hergeleitet (Prosa).** Aus dem letzten Punkt folgt: `Tv|_{p*} = 0` genau dann, wenn `g₀ ∈ K p̂*`. Quadriert heißt das `φ₀ × p̂*^{[2]} = 0`, mit `φ₀ = g₀^{[2]}`. Das ist eine `K`-lineare Bedingung in `φ`, also in `g′`, `α`, `β`.

**hergeleitet (Prosa).** Nichtentartung in `p*`: Für `v = a v¹ + b v² + c w*` mit `a ≠ 0` ist `v|_{p*} = a v¹|_{p*} + c w*|_{p*} ∉ K w*|_{p*} = ker T_{p*}`. Also gilt `Tv|_{p*} ≠ 0` für jedes `v ∉ K v² + K w*`. Außerdem ist `Tv ≠ 0` für jedes `v ∉ K w*`. Diese beiden Aussagen sind die einzigen Ungleichungen, die die Ausschlüsse unten benutzen, neben `θ_a ≠ θ_b` in §4.

### 1.2 Ziele über `K̄`

**übernommen (C39 §1.4 (39.8), §1.5, §5).** Alle Aussagen gelten nach Skalarerweiterung auf `K = F̄`. Mit `P₀ = span(Ψ₁, …, Ψ₄)` und `L_q : P₀ → K[x, y]_{2b}` (gewichteter Teil in `q`) ist `V₊ = ker L_q`. Bei nichtskalarem `T′` ist `im L_q = K B₀`, also `V₊ = 0 ⇔ dim P₀ = 1 ⇔ P₀ = KΨ₁`. Bei skalarem `T′` ist `L_q = 0`, also `V₊ = P₀`. Der schädliche Zweig D heißt also:

```text
N₂ = 2, T′ nichtskalar:  P₀ = K Ψ₁   (Ψ₁ ≠ 0, weil [Ψ₁] = Δ B₀ ≠ 0);
N₂ = 2, T′ skalar:       P₀ = 0;
N₂ = 1:                  dim P₀ ≤ 1.
```

**übernommen (C39 §3.3).** Der Hebel, der nach `V₊ ≠ 0` bzw. `dim P₀ ≥ 2` zählt, verwendet (Z8′), also (39.18), statt (Z8). Diese Datei berührt die Zählung nicht.

**hergeleitet (Prosa).** Verhältnis zu (F2_K): (F2_K) schließt jedes `v` mit `Q(v) ≡ 0` aus und ist stärker. In den Fällen (a), (b) und (c) unten kommt jeweils ein solches `v` vor, aber die Ausschlüsse benutzen mehr als dieses eine `v`: die Kopplung beider Vektoren über `Ψ^{T²}` und `Ψ^T`. F2 §3.4 (Einzelvektor-Hilfssatz) wird dadurch nicht berührt.

## 2. Paarstruktur

### 2.1 Identitäten

**hergeleitet (Prosa).** Für fasertreue `O` setze `Ψ^O(v, v′) = Σ_k ([Ov]_k C_k(v′) + [Ov′]_k C_k(v))`. Wegen `C_k(cv) = √c C_k(v)`, `[O(cv)]_k = √c [Ov]_k` und der Additivität gelten:

```text
Ψ^{cO} = √c Ψ^O,    Q(cv) = c Q(v),    Q(v + v′) = Q(v) + Q(v′) + Ψ^{T²}(v, v′).
```

**hergeleitet (Prosa).** Mit der verdrehten Skalarwirkung `c ∗ v = c² v` auf `U′ = U₀ / K w*` ist `Q` eine quadratische Form auf `U′` mit Polarform `Ψ^{T²}`. `Ψ^T` ist alternierend, denn `Ψ^T(v, v) = 2 Σ_k [Tv]_k C_k(v) = 0`. Mit `Ψ₁ = Ψ^T(v¹, v²)`, `Ψ₂ = Q(v²)`, `Ψ₃ = Q(v¹)` und `Ψ₄ = Ψ^{T²}(v¹, v²)` gilt

```text
Q(x² v¹ + y² v²) = x² Ψ₃ + y² Ψ₂ + x y Ψ₄,      Ψ^T(x² v¹ + y² v², x′² v¹ + y′² v²) = (x y′ + x′ y) Ψ₁,
```

**hergeleitet (Prosa).** Insbesondere gilt `Q(v¹ + c v²) = Ψ₃ + c Ψ₂ + √c Ψ₄`. Es folgt `P₀ = K Ψ₁ + span Q(U₀)`, denn `span Q(U₀)` enthält `Ψ₂`, `Ψ₃` und `Q(v¹ + v²) − Ψ₂ − Ψ₃ = Ψ₄`. Das Skript kontrolliert alle drei Identitäten an Zufallsdaten (Teil A, 20 von 20).

### 2.2 Die Form `q`

**hergeleitet (Prosa).** Im Zweig D gilt `span Q(U₀) ⊆ K Ψ₀` für ein `Ψ₀`. Dabei ist `Ψ₀ = Ψ₁` bei `N₂ = 2` und nichtskalarem `T′`. Bei `N₂ = 1` ist `Ψ₀ = Ψ₁`, falls `Ψ₁ ≠ 0`, sonst ein Erzeuger von `span Q(U₀)`. Dann ist `Q = q·Ψ₀` mit einer quadratischen Form `q` auf `U′`.

**hergeleitet (Prosa), Eingang übernommen (C39 (39.6), (39.7), §1.5).** Bei `N₂ = 2` und nichtskalarem `T′` ist `q(x) = det(x, T′x)/Δ` im Wurzelwert `x`. Die isotropen Richtungen sind also genau die Eigenrichtungen von `T′`. Für Eigenvektoren `x_a, x_b` zu `θ_a, θ_b` gilt `[Ψ^{T²}(v_a, v_b)]_{2b} = (θ_a + θ_b) det(x_a, x_b) B₀` und `[Ψ^T(v_a, v_b)]_{2b} = det(x_a, x_b) B₀`. Weil beide Vielfache von `Ψ₁` sind, gilt

```text
Ψ^{T²}(v_a, v_b) + τ Ψ^T(v_a, v_b) = 0      mit τ = θ_a + θ_b = tr T′.
```

### 2.3 Fälle

**hergeleitet (Prosa).** Nach der Polarform von `q` zerfällt D in drei Fälle:

- **(a) Polarform ≠ 0.** Es gibt zwei isotrope Richtungen `v_a, v_b` mit `U′ = ⟨v_a, v_b⟩`, und es gilt
  `Q(v_a) = Q(v_b) = 0`, `Ψ^{T²}(v_a, v_b) + τ Ψ^T(v_a, v_b) = 0` mit `τ ∈ K̄^*`. Dazu gehören: `N₂ = 2` nichtskalar mit `tr T′ ≠ 0`; `N₂ = 1` mit `Ψ₁ ≠ 0` (i-a). Bei `N₂ = 1` mit `Ψ₁ = 0` (ii-a) ist `Ψ^T ≡ 0`; das ist der Fall `τ = ∞`, also `Ψ^T(v_a, v_b) = 0` ohne Bedingung an `Ψ^{T²}(v_a, v_b)`.
- **(b) Polarform = 0, `q ≠ 0`.** Es gibt genau eine isotrope Richtung `v_a`. Für jedes Komplement `v_b` gilt
  `Q(v_a) = 0`, `Ψ^{T²}(v_a, ·) ≡ 0` auf `U₀`, `Q(v_b) = c Ψ^T(v_a, v_b)` mit `c ∈ K̄^*`. Dazu gehören: `N₂ = 2` nichtskalar mit `tr T′ = 0` (ein Jordanblock); `N₂ = 1` mit `Ψ₁ ≠ 0` (i-b). Bei `N₂ = 1` mit `Ψ₁ = 0` (ii-b) ist `c = ∞`, also `Ψ^T(v_a, v_b) = 0`.
- **(c) `q = 0`.** Es gilt `Q ≡ 0` auf `U₀`, also `Ψ₂ = Ψ₃ = Ψ₄ = 0`. Dazu gehören: `N₂ = 2` skalar (dort zusätzlich `Ψ₁ = 0`); `N₂ = 1` (i-c) und (iii).

**hergeleitet (Prosa).** Liegt eine isotrope Richtung in `K v² + K w*`, so ist sie `v²`. Die übrigen Richtungen enthalten einen Vektor vom Typ `v¹` und haben `Tv|_{p*} ≠ 0` (§1.1). In (b) wählt man `v_b = v²`, falls `v_a ≠ v²`, sonst `v_b` vom Typ `v¹`. In (a) mit `v_a, v_b ≠ v²` ist `v²` eine Kombination `x v_a + y v_b` (in `E`-Koordinaten), mit `x = C₀(v_b)(p*)`, `y = C₀(v_a)(p*)`, und die Konstantenfreiheit wird über diese Kombination aufgelegt.

### 2.4 Charaktere

**hergeleitet (Prosa), Eingang übernommen (Z §2.2).** In (a) seien `v_a, v_b` isotrop. Auf `S` gilt `C_k(v)(P) = √ℓ_k(P) C₀(v)(P)`, also `Q(v)(P) = rep(Tv)(P) + C₀(v)(P) √rep(T²v)(P)`. Mit `t_v(P) := rep(Tv)(P)/C₀(v)(P)²` folgt aus `Q(v_a)(P) = 0` die Gleichung `rep(T²v_a)(P) = t_a² C₀(v_a)(P)²`, ebenso für `v_b`. Eingesetzt:

```text
Ψ^{T²}(v_a, v_b)(P) = C₀(v_a) C₀(v_b) (t_a + t_b),    Ψ^T(v_a, v_b)(P) = C₀(v_a) C₀(v_b) (√t_a + √t_b),
```

**hergeleitet (Prosa).** Also gilt `(t_a + t_b)(t_a + t_b + τ²) = 0` auf `S`. Ebenso folgt aus Z §2.2 (`Ψ^O(v, v′)(p*)² = φ*(Ov)φ*(v′) + φ*(Ov′)φ*(v)`) mit `λ_v := φ*(Tv)/φ*(v)` die Gleichung `(λ_a + λ_b)(λ_a + λ_b + τ²) = 0`, wo `φ*(v_a) φ*(v_b) ≠ 0`. In `q` folgt aus (39.6) für die Leitteilverhältnisse `θ_v` die Gleichung `(θ_a + θ_b)(θ_a + θ_b + τ) = 0`.

**hergeleitet (Prosa).** Alle drei Summen sind auf der Lösungsmenge `G_τ` (§4.1) additiv. Normiert man auf `{0, 1}`, so sind es `F₂`-wertige Charaktere `χ_P` (für `P ∈ S`), `ε` (in `p*`) und `δ` (in `q`). Die tatsächliche Konfiguration verlangt:

- `χ_P = 0`: `T` wirkt auf der eindimensionalen Faser `W_P` als Skalar `t_P`, und mit `w|_P = κ_P C_w(P)²`, `h|_P = κ_P rep(h)(P)` (Z §2.2, A3 §0.2; in der Karte `H = 1` ist `C_v(P) = C₀(v)(P)`) folgt `t_v(P) = t_P` für jedes `v`;
- `ε = 0`, weil `φ*(Tv) = φ*(e) φ*(v)`;
- `δ = 1`, weil `θ_a + θ_b = τ`.

**hergeleitet (Prosa).** Auf der Zusammenhangskomponente `G_τ⁰` der Null ist jeder Charakter null, insbesondere `δ = 0`. Lösungen der tatsächlichen Konfiguration liegen also außerhalb von `G_τ⁰`.

## 3. Fall (c): `Q ≡ 0` auf `U₀`

### 3.1 Linearisierung

**hergeleitet (Prosa).** Unbekannte `z ∈ K²⁷`: `g′(v¹)` (9), `α¹, β¹` (6), `g′(v²)` mit `g′₀(v²) = 0` (6), `α², β²` (6). Nach §1.1 ist `Q(v^j) ≡ 0` gleichwertig mit (Par) für `v^j`, und `Tv^j` ist dann durch `φ^j = f(g′, α, β)` linear in `z` bestimmt. Das System `Λ_Q` besteht aus:

- `par1`, `par2`: (Par) für `v¹` und `v²` (je 9 Gleichungen);
- `r0`: `[Tv²]₀ = 0`, also `φ²₀ = 0` (3 Gleichungen);
- `psi4`: `Ψ^{T²}(v¹, v²) = Σ_k (g′_k(v¹) C_k(v²) + g′_k(v²) C_k(v¹)) = 0` (21 Koeffizienten).

**hergeleitet (Prosa).** Für `N₂ = 2` skalar kommt `psi1` dazu: das Frobenius-Quadrat von `Ψ^T(v¹, v²) = 0`. Es ist linear in `φ¹, φ²`, also in `z`, mit quadrierten Koeffizienten der `C_k`.

**hergeleitet (Prosa).** `Λ_Q` ist ein notwendiges System. Die Kette `T(Tv) = T²v` und die Bedingungen auf `S` und in `q` für `Tv` sind nicht aufgelegt. Ist `z` in `ker Λ_Q` und gilt dort `φ¹₀ × p̂*^{[2]} = 0`, so ist `Tv¹|_{p*} = 0`, im Widerspruch zu §1.1. Für `z = 0` ist `Tv¹ = 0`, ebenso ein Widerspruch. **Fall (c) ist also für das Paar ausgeschlossen, sobald `ker Λ_Q ⊆ {φ¹₀ × p̂*^{[2]} = 0}`.**

### 3.2 Befunde

**hergeleitet (Prosa), Zahlen aus Skript Teil B und C (Zufallsdaten).** An allgemeinen Paaren (je 20 in sieben Varianten: diag mit `q = e₀`, `jordan₂₊₁` mit `q = J` und `q = s`, `jordan₃` mit `q = J`, und alle drei ohne `q`) gilt:

- `ker Λ_Q = 0` in allen 140 Fällen, ebenso mit `psi1` und ohne `r0`;
- das Teilsystem für `v²` allein (`par2`, `r0`) hat einen eindimensionalen Kern über den Unbekannten von `v²`. Das ist F2 §4.4, hier wiederholt. Die Kopplung `psi4` mit `v¹` beseitigt ihn.

**hergeleitet (Prosa), Zahlen aus Skript Teil C (Zufallsdaten).** In Paarmodellen mit `S`-Relationen (150 Modelle je Variante mit `q`, `|S| = 6`; 40 je Variante ohne `q`, `|S| = 8`) hat `Λ_Q` in 4, 4, 6 bzw. 3 von 150 Modellen mit `q` einen eindimensionalen Kern, ohne `q` nie. **In allen 17 Fällen gilt `Tv¹|_{p*} = 0` auf dem ganzen Kern.** Fall (c) ist also für jedes gerechnete Paar ausgeschlossen.

**offen.** Warum der Kern in den Modellen nur zusammen mit `Tv¹|_{p*} = 0` auftritt, habe ich nicht hergeleitet.

## 4. Fall (a): zwei isotrope Richtungen

### 4.1 Das additive System

**hergeleitet (Prosa).** Für `v_a` bildet der (Par)-Raum zu `E(v_a)` mit `(α, β)` einen 6-dimensionalen Raum mit Basis `Par_j` (F2 §2.4; im Skript in allen Instanzen 6). Ansatz `T²v_a = Σ_j y_j² Par_j` für `j = 1, …, 6`, ebenso `T²v_b` mit `y_7, …, y_12`. Dann ist `[Tv_a]_k = Σ_j y_j √φ(Par_j)`, also linear in `y`. `Q(v_a) = Q(v_b) = 0` ist durch den Ansatz erfüllt. Es bleibt

```text
A y^{[2]} + τ B y = 0,       A, B : K¹² → K[Z,X,Y]_5 ≅ K²¹,
```

**hergeleitet (Prosa).** Dabei ist `A y^{[2]} = Ψ^{T²}(v_a, v_b)` und `B y = Ψ^T(v_a, v_b)`. Die Konstantenfreiheit von `v²` gibt `B₀ y = 0` und `A₀ y^{[2]} = 0` (je 3 Zeilen; §2.3).

**hergeleitet (Prosa), Ränge aus Skript Teil D (Zufallsdaten).** Mit `q` gilt `rank A = rank B = rank [A | B] = 10`. Ohne `q` sind alle drei Ränge 12, außer in 2 von 48 Modellen mit `rank B = 11`. In allen Fällen mit vollem Rang gibt es 10 bzw. 12 Koordinaten, auf denen `A` und `B` beide invertierbar sind. Mit `B₀`, `A₀` ist der Rang 12.

**hergeleitet (Prosa).** Die Lösungsmenge `G_τ` ist eine `F₂`-Vektorgruppe, weil `(y + y′)^{[2]} = y^{[2]} + y′^{[2]}`. Mit `q` gilt: Auf 10 Koordinaten, auf denen `A′` und `B′` invertierbar sind, ist die Faser über den übrigen zwei Koordinaten durch `y′^{[2]} + τ M y′ = (Rest)` gegeben. Sie ist étale vom Grad `2¹⁰`. Also ist `G_τ` glatt und zweidimensional, und `π₀(G_τ)` hat `F₂`-Rang höchstens 10. Ohne `q` und bei Rang 12 ist `G_τ` endlich mit `2¹²` Punkten.

**offen.** Den Rangabfall auf 10 mit `q` erkläre ich so: Unter (Par) ist der Leitteil in `q` der beiden Quintiken in Richtung `a` bzw. `b` festgelegt. Ausgeschrieben habe ich das nicht.

### 4.2 Rationale Lösungen und Charaktere

**hergeleitet (Prosa), Zahlen aus Skript Teil E (Zufallsdaten, alle 255 Werte `τ ∈ GF(2⁸)^*`).**

- Auf allen rationalen Lösungen nehmen die drei Charaktere Werte in `{0, 1}` an, und die Identitäten aus §2.4 gelten.
- Mit `q`, `|S| = 6`: `G_τ(GF(2⁸))` hat `F₂`-Dimension 24. Der gemeinsame Kern der Charaktere auf `S` und in `p*` hat Dimension 17. Für jedes `τ` gibt es dort eine Lösung mit `δ = 1`.
- Ohne `q`, `|S| = 8`: Dimension 9, gemeinsamer Kern 1 bzw. 2.
- **Mit der Konstantenfreiheit von `v²` gibt es in allen Varianten und für alle `τ` nur `y = 0`.**

**hergeleitet (Prosa).** Das Identitätssystem samt Charakteren schließt (a) also nicht aus. Den Ausschluss leistet die Konstantenfreiheit. Teil E zählt nur rationale Punkte über GF(2⁸). Über `K̄` leistet das der folgende Abschnitt.

### 4.3 Das absteigende Kriterium

**hergeleitet (Prosa).** Setze

```text
M₀ := ker B₀ ∩ (ker A₀)^{[1/2]},      I_k := A(M_k^{[2]}) ∩ B(M_k),
M_{k+1} := {y ∈ M_k : B y ∈ I_k  und  A y^{[2]} ∈ I_k}.
```

**hergeleitet (Prosa).** Alle `M_k` sind `K`-lineare Räume, denn der Frobenius ist auf `K̄` bijektiv und semilinear, und Urbilder linearer Räume unter `y ↦ A y^{[2]}` sind linear. Die Folge fällt und wird stationär bei `M_∞`. **Schritt.** Jede Lösung `y` von `A y^{[2]} + τ B y = 0`, `B₀ y = 0`, `A₀ y^{[2]} = 0` mit `τ ∈ K̄^*` liegt in `M_∞`. Induktion: Liegt `y` in `M_k`, so liegt `A y^{[2]} = τ B y` in `A(M_k^{[2]})` und in `B(M_k)`, also in `I_k`. Wegen `τ ≠ 0` liegt dann auch `B y` in `I_k`, also `y ∈ M_{k+1}`. `M_∞` hängt nicht von `τ` ab.

**hergeleitet (Prosa).** Für `τ = ∞` (Fall (ii-a)) ist die Bedingung `B y = 0`. Dort tritt `M₀ ∩ ker B` an die Stelle von `M_∞`.

**hergeleitet (Prosa).** Ausschlussregel: Fall (a) ist für das Paar ausgeschlossen, wenn eine der folgenden Aussagen gilt.

1. `M_∞ = 0`. Dann ist `Tv_a = 0`, im Widerspruch zu `v_a ∉ K w*`.
2. `M_∞ ⊆ {Tv_a|_{p*} = 0}` mit `v_a ≠ v²`, oder dasselbe für `v_b`. In `y` ist das die Bedingung, dass `y ↦ Σ_j y_j² (φ₀(Par_j) × p̂*^{[2]})` auf `M_∞` verschwindet (§1.1).
3. Nur bei `N₂ = 2`: `M_∞ ⊆ {θ_a = θ_b}`. Dann wäre `T′` skalar, gegen `tr T′ = τ ≠ 0`. Im Skript heißt das: Für jedes `y` in einer Basis von `M_∞` gibt es ein gemeinsames `λ` mit `Σ_k s_k [Tv_a]_k ≡ λ a` und `Σ_k s_k [Tv_b]_k ≡ λ b` modulo `Kq`. Dabei sind `a`, `b` die Wurzelwerte von `v_a`, `v_b`. Das gilt dann auf ganz `M_∞`, wegen der Linearität.

**hergeleitet (Prosa).** Über einem unendlichen Körper liegt ein linearer Raum in einer endlichen Vereinigung linearer Räume nur, wenn er in einem davon liegt. Die drei Regeln sind daher zusammen gleichwertig mit „jedes `y ∈ M_∞` verletzt eine der Ungleichungen“.

**hergeleitet (Prosa), Zahlen aus Skript Teil F (Zufallsdaten).** Gerechnet sind 168 Paare: sieben Varianten, `|S| = 0` und `|S| = 6` bzw. `8`, `v_b` allgemein und `v_b = v²`, je 6 Paare. Es gilt `dim M₀ = 7` in allen 168 Paaren. Ferner ist `M_∞ = 0` in 165 Paaren. Die drei Ausnahmen:

- `jordan₂₊₁`, `q = J`, `|S| = 0`, `v_b` allgemein: `dim M_∞ = 1`, erledigt durch Regel 2;
- `jordan₂₊₁`, `q = s`, `|S| = 6`, `v_b` allgemein: `dim M_∞ = 2`, erledigt durch Regel 2;
- `jordan₂₊₁`, `q = s`, `|S| = 6`, `v_b = v²`: `dim M_∞ = 1`, erledigt durch Regel 3.

**hergeleitet (Prosa), Zahlen aus Skript Teil F (Zufallsdaten).** Für `τ = ∞` ist `M₀ ∩ ker B = 0`, außer in dem zweiten Ausnahmepaar (Dimension 1, Regel 2). **Fall (a) ist für jedes gerechnete Paar ausgeschlossen.**

## 5. Fall (b): eine isotrope Richtung

**hergeleitet (Prosa).** `v_a` ist isotrop, also `T²v_a = Σ_j x_j Par_j(v_a)` mit `x ∈ K⁶`. `v_b` ist das Komplement aus §2.3. Erster Schritt, `K`-linear: `Ψ^{T²}(v_a, v_b) = 0` in den Unbekannten `x` und `g′(v_b)`, mit der Konstantenfreiheit am jeweiligen `v²`. (`Ψ^{T²}(v_a, v_a) = 0` gilt von selbst.) Der Raum der zulässigen `x` hat Dimension 2 mit `q` und 1 ohne `q`, in allen gerechneten Fällen (Skript Teil G). **Der lineare Schritt allein schließt (b) also nicht aus.**

**hergeleitet (Prosa).** Zweiter Schritt: Die Lösungen des ersten Schritts haben die Basis `(x^{(i)}, g′^{(i)})`, `i = 1, …, d`. Setze `T²v_a = Σ_i w_i² (…)`, `T²v_b = Σ_i w_i² g′^{(i)}` und nimm `[Tv_b] = U_b` als freie Unbekannte (mit `[Tv²]₀ = 0`). Dann ist `[Tv_a]` linear in `w`. Die Gleichung `Q(v_b) = c Ψ^T(v_a, v_b)` hat die Form `A′ z^{[2]} = c B′ z` in `z = (U_b, w)`. Dabei ist `A′ z^{[2]} = rep(U_b) + Σ_k [T²v_b]_k C_k(v_b)` und `B′ z = Ψ^T(v_a, v_b)`. Das Kriterium aus §4.3 gilt wörtlich mit `A′`, `B′` und `c` an Stelle von `τ`. Für `c = ∞` ist die Bedingung `B′ z = 0`. Ausschlussregeln: `w = 0` auf `M_∞` (dann `Tv_a = 0`), oder `Tv_a|_{p*} = 0` bzw. `Tv_b|_{p*} = 0` auf `M_∞` für den Vektor vom Typ `v¹`.

**hergeleitet (Prosa), Zahlen aus Skript Teil G (Zufallsdaten).** 168 Paare wie in Teil F, mit `v_a` allgemein bzw. `v_a = v²`. `M_∞ = 0` in 164 Paaren. Die vier Ausnahmen sind alle erledigt: dreimal mit `dim M_∞ = 1` durch `w = 0`, einmal (`jordan₃`, `q = J`, `|S| = 6`, `v_a = v²`) mit `dim M_∞ = 2` durch `Tv_b|_{p*} = 0`. Für `c = ∞` ist `ker B′ = 0`, außer in diesem einen Paar (Dimension 1, ebenso erledigt). **Fall (b) ist für jedes gerechnete Paar ausgeschlossen.**

## 6. Die fehlende Aussage — offen

**offen.** Für das tatsächliche Paar fehlt die folgende Aussage über `K̄`:

```text
(V)  Für die tatsächlichen Daten E(v¹), E(v²) gilt:
     (V_c)  ker Λ_Q ⊆ {Tv¹|_{p*} = 0}                                                   (§3.1);
     (V_a)  für jedes Paar verschiedener Richtungen v_a, v_b ∈ ℙ(U′):
            M_∞ ⊆ {Tv_a|_{p*} = 0} oder M_∞ ⊆ {Tv_b|_{p*} = 0} (für den Vektor ≠ v²)
            oder, bei N₂ = 2, M_∞ ⊆ {θ_a = θ_b};  dasselbe für M₀ ∩ ker B bei N₂ = 1     (§4.3);
     (V_b)  für jede Richtung v_a ∈ ℙ(U′) mit Komplement v_b wie in §2.3:
            M_∞(A′, B′) ⊆ {w = 0} oder ⊆ {T v|_{p*} = 0} für den Vektor vom Typ v¹;
            dasselbe für ker B′ bei N₂ = 1                                            (§5).
```

**hergeleitet (Prosa).** (V) schließt D in allen drei Lagen aus. Es folgt also `V₊ ≠ 0` bei `N₂ = 2` und `dim P₀ ≥ 2` bei `N₂ = 1`:

- `N₂ = 2`, nichtskalar: D ist (a) mit `τ = tr T′` oder (b) (§2.3);
- `N₂ = 2`, skalar: D ist (c), ausgeschlossen durch (V_c) ohne `psi1`;
- `N₂ = 1`: D ist einer der Fälle (i-a), (ii-a), (i-b), (ii-b), (i-c), (iii), und jeder ist durch (V_a), (V_b) oder (V_c) gedeckt.

**hergeleitet (Prosa).** Warum (V) nicht aus den Rechnungen folgt:

1. Die gerechneten Paare sind allgemein oder Modelle mit `|S| ≤ 8`. Die tatsächlichen Daten erfüllen die `S`-Relationen auf `|S| ≥ 11` Punkten und liegen nach F2 §5 in spezieller Lage. Genau dort kann ein Rang abfallen.
2. Die Richtungen `v_a, v_b` sind nicht vorgegeben. Sie hängen von `T` ab und durchlaufen `ℙ¹(K̄)` bzw. Paare daraus. (V_a) und (V_b) sind Aussagen für alle Richtungen. Ihre Ausnahmemenge ist Zariski-abgeschlossen, aber ein Parameter kann eine Ausnahme von der Kodimension 1 treffen.
3. In den Modellen mit `q` zeigt (c) Ausnahmen der Größenordnung 3 % (§3.2). Reine Abzählung reicht also nicht.

**offen.** Eine Fassung, die nicht von `S` abhängt, wäre stärker und vielleicht leichter: (V) für **alle** Paardaten, die nur die Bedingungen in `p*` und in `q` erfüllen. In allen gerechneten Fällen trifft sie zu, auch an den 17 Ausnahmen in (c) und den 7 Ausnahmen in (a) und (b). Ein Weg dorthin müsste den Ausnahmeort der Kriterien explizit beschreiben und zeigen, dass er in `{Tv|_{p*} = 0}` bzw. `{θ_a = θ_b}` liegt. Das habe ich nicht versucht.

**offen.** Nicht benutzt sind:

- die `Ω`-Seite;
- die Eigenfasern in `P₁`;
- die Kette `T(Tv) = T²v` auf `S` und in `p*` (die Charaktere `χ_P`, `ε`);
- die Parallelität `det(g₀, g′₀, p̂*) = 0` in `p*` (F2 §3.4 (b)).

**offen.** Sie können die Ausnahmemengen weiter verkleinern. Bei der Konstantenfreiheit waren sie in den gerechneten Paaren nicht nötig.

## 7. Prüfliste aus dem Bauplan, angewandt

**übernommen (Bauplan §4), angewandt hergeleitet (Prosa).**

1. **Semilineare Skalare.** `C_k(cv) = √c C_k(v)`, `Q(cv) = cQ(v)`, `Ψ^{cO} = √c Ψ^O`, die verdrehte Wirkung `c ∗ v = c² v` und die Wurzeln `[Tv] = √φ` sind ausgeschrieben (§§1.1, 2.1, 4.1). In §4.3 sind die Frobenius-Urbilder als `K`-lineare Räume begründet.
2. **Teilerliste, Teilerfremdheit, Bézout.** Nicht berührt. Die Zählung in §4.1 ist eine Aussage über étale Fasern, nicht über Schnittzahlen.
3. **Reduzible binäre Zweige.** Ein Jordanblock von `T′` ist Fall (b) und eigens behandelt.
4. **Buchung, Restquotienten, Ordnungen je Polynom, größter GCD-Grad.** Nicht berührt.
5. **Übertragung zwischen Lagen und Normalformen.** Alle Normalformen und beide Lagen von `q` sind einzeln gerechnet. Es gibt keine Übertragung.
6. **Skript und Prosa am selben Stand.** Die Zahlen in §§2–5 sind die Ausgabe des Laufs in §8.

## 8. Skript

**hergeleitet (Prosa).** Datei `claudecode-char2-r0-sieben-vplus.py`, nur Standardbibliothek, ohne Abhängigkeit von anderen Skripten. Befehl im Verzeichnis der Datei:

    python3 -I -B claudecode-char2-r0-sieben-vplus.py

**hergeleitet (Prosa).** Python 3.13.18, Exitcode `0`, Laufzeit 50.7 s (Ausgabe des Skripts), letzte Zeile vor der Laufzeit `violations: 0`. SHA-256: `a9ff4a0b4f4e12fdf0f8a27cd0303e713774feec3ed94a8916d7c9fd7e1498fb`.

| Teil | Inhalt | Ergebnis |
|---|---|---|
| A | Identitäten aus §2.1 an Zufallsdaten | 20 von 20 |
| B | `Λ_Q` und Teilsysteme an allgemeinen Paaren, sieben Varianten, je 20 | `ker Λ_Q = 0` überall; `v²` allein: Kern 1 |
| C | dasselbe in Paarmodellen (`|S| = 6` mit `q`, 150 je Variante; `|S| = 8` ohne `q`, 40 je Variante) | Kern 1 in 4, 4, 6, 3 Modellen mit `q`, sonst 0; in allen 17 Fällen `Tv¹|_{p*} = 0` auf dem Kern |
| D | Ränge des additiven Systems | `(10, 10, 10)` mit `q`; `(12, 12, 12)` ohne `q`, zweimal `rank B = 11`; mit `B₀`, `A₀` Rang 12 |
| E | rationale Lösungen über GF(2⁸), alle 255 `τ` | Charaktere in `{0, 1}`, Identitäten gelten; Lösungen mit `δ = 1` für jedes `τ`; mit Konstantenfreiheit nur `y = 0` |
| F | Fall (a), Kriterium aus §4.3, 168 Paare | `dim M₀ = 7`; `M_∞ = 0` in 165; drei Ausnahmen, alle erledigt |
| G | Fall (b), §5, 168 Paare | Raum der `x`: 2 bzw. 1; `M_∞ = 0` in 164; vier Ausnahmen, alle erledigt |

**hergeleitet (Prosa).** Die Zufallszahlen haben feste Startwerte. Die Modelle haben ein kleineres `S` als die tatsächliche Konfiguration und modellieren weder die Eigenfasern in `P₁` noch die Kette auf `S`, `J₀`, `r_λ` oder `Ω`. Die Teile F und G rechnen für jedes Paar exakt über `K̄`, weil das Kriterium `τ`-frei und linear ist. Die Paare selbst sind Zufallsdaten. Ein Argument für das tatsächliche Paar ist das Skript nicht.
