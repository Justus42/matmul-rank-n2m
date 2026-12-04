Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r₀ = 7`: Erkundung eines Hebels für `N₂ = 2` und Zahlenübersicht für `N₂ = 1`

## 0. Rahmen, Ergebnis vorab, Lesestand, Marken — übernommen (Auftrag)

Die Abbruchregel greift nicht. Mit dem Hebel H2 (`Ψ_{Ω,1}`, `Ψ_{Ω,2}` aus Satz 11) ist der Rand bei `d = 0` für `N₂ = 2` in jeder Lage positiv. Das gilt in den allgemeinen Lagen und auf der Gegenseite ohne Zusatzregel. In den kollinearen Lagen gilt es nur im Zweig „`L` teilt das Büschel nicht“. Der kleinste Rand ist +1. Teil 2 liefert ein Beispiel ohne `Ψ`, das den Rand der besten Lage von 0 auf +1 hebt. Für `N₂ = 1` ist der kleinste Rand −1 ohne und +1 mit der Tangentenregel H4.

Gegenstand ist eine Erkundung, keine Ausarbeitung eines Ausschlusses. Alle Ränder gelten nur bei `d = 0`, also für teilerfremde Paare. Ob die beteiligten Paare teilerfremd sind, ist nicht untersucht (§5). Bezeichnungen wie im Bauplan:

- A1, A2, A3: `antigravity-char2-r0-sieben.md`, `-2.md`, `-3.md`;
- A8: `claudecode-char2-r0-sieben-8.md`;
- „Plan“: `claudecode-char2-r0-sieben-n2-zwei-bauplan.md` mit Skript `.py`.

Alle Dateien liegen in `erkundung/steigung-150-31/quadratisch/`.

**Lesestand am 4.12.2026, Zweig `main`:**

- Plan `.md` vollständig, Plan `.py` in den Teilen, die das Skript lädt (`lagen`, `candidates`, `bez`, `inter`);
- A1 §§1–4;
- A2 §§1–5;
- A3 §§0–1 und §§4–5;
- A8 §§3–4 und §9.3.

Nicht gelesen: `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `stand.md`.

**Marken:**

- „hergeleitet (Prosa)“: Ich habe den Schritt hier selbst aufgeschrieben.
- „übernommen (Quelle)“: Der Schritt stammt aus der genannten Quelle.
- „offen“: Der Schritt fehlt.

Das Skript `claudecode-char2-r0-sieben-hebel.py` ist nur eine Kontrolle an Zufallsdaten und eine Zählhilfe. Es ist kein Argument.

## 1. Teil 1: Hebel H2 (`Ψ_Ω`-Kurven) — hergeleitet (Prosa)

### 1.1 Prüfung von Satz 11 — hergeleitet (Prosa), Eingänge übernommen (A1 Satz 5, §1.1, §7.1; A2 Satz 7, Satz 10)

Ich habe Satz 11 (A3 §1.1) Schritt für Schritt nachgerechnet. **Er trägt.** Teil 1 wird deshalb fortgesetzt. Im Einzelnen:

1. **Normierung `v^{(2)}|_{p*} = 0`.** Sie ist möglich, weil `ker T_{p*} = ⟨w*|_{p*}⟩` gilt (Satz 5) und `w* ∈ U₀ ∩ ker T`. Das ist richtig.
2. **Teil (1), `T(j*)` ohne Konstantterm.**
   - Die Rechnung `N(j*) = b₀^Ω L(j*)` in Charakteristik 2 stimmt Zeile für Zeile.
   - Nicht nachgerechnet, sondern übernommen sind die Eingänge `χ ∘ N` auf `W_{p*}` (Korollar 5a), `(R5)`, die Injektivität von `T` auf `H_Y·P₁` und das Funktional `ψ_b` aus Satz 10(2).
   - Daraus folgen `c₁ = c₂ = 0` (lineare Unabhängigkeit von `h₁₁|_{p*}`, `h₂₂|_{p*}`) und `c₀ = 0` in zwei Zeilen.
3. **Teil (2), die Grad-5-Identitäten.**
   - Auf `P ∈ S` ist `W_P` eindimensional, und `T_P` wirkt als Skalar `t_P`.
   - Daraus folgen die drei Fasergleichungen `j^{(1)}|_P = t_P v^{(1)}|_P`, `j*|_P = t_P v^{(2)}|_P` und `T(j*)|_P = t_P j*|_P`.
   - Die Elimination von `t_P` ist auch für `t_P = 0` richtig, weil beide Identitäten dann trivial gelten.
   - Mit `w|_P = κ_P C_w(P)²` und `(ℓ(A)w)|_P = ℓ(P)·w|_P` gilt `C_{ℓ(A)w}(P)² = ℓ(P)·C_w(P)²`. Das gibt die beiden Quadrate. Wurzelziehen ist in Charakteristik 2 eindeutig.
   - `X R₁²` ist vom Grad 5, und jeder Summand liegt in `(I*²)₅`.
   - Kontrolle: Skript Teil B, 2000 Zufallswerte, keine Verletzung.
4. **Einschränkung.** Satz 11 sagt nichts darüber, ob `Ψ_{Ω,1}` oder `Ψ_{Ω,2}` identisch null sein kann oder ob beide proportional sind. Diese Zweige sind **offen** (§5).

Basis wie in A3: `ℓ₀ = Z` (bzw. eine Form `H` mit `H(q) ≠ 0`), dazu `ℓ₁` und `ℓ₂` mit `ℓ₁(p*) = ℓ₂(p*) = 0`. Damit ist `R₀ = W₀ = 0`. Ich schreibe `C_k^{(i)}` für die Kubik zu `ℓ_k(A)v^{(i)}`, und `U_k`, `R_k`, `W_k` wie in Satz 11.

### 1.2 Bausteine in einem Eigenpunkt — hergeleitet (Prosa)

Sei `e` ein Eigenpunkt von `E*` mit Gewicht `b(e)`: 1 für gewöhnliche Punkte, 2 für `J` bei `jordan₂₊₁` (Gewichte `X:1`, `Y:2`), 3 für `J` bei `jordan₃` (`X:1`, `T:3`, `T = Y + X²/Z`).

**Leitteil `ι_e`.** Der Leitteil vom Gewicht `b(e)` von `c·Q*` hängt nur von `c mod e` ab. Er hängt linear und injektiv davon ab. Damit ist eine lineare Bijektion `ι_e : F³/⟨e⟩ → V_e` gegeben, wobei `V_e` zweidimensional ist:

| Normalform | Punkt | Leitteil von `c·Q*` |
|---|---|---|
| diag | gewöhnlicher Punkt | Linearteil |
| `jordan₂₊₁` | `J` | `c₁Y + c₂X²` (`Q* = (XY, XY+ZY, X²)`) |
| `jordan₃` | `J` | `c₁X³ + c₂T` (`Q* = (Y², XY, ZY+X²)`) |

Für eine Kubik `C_w = (EP)·Q*` ist der Leitteil `ι_e(E_w ê)`, weil `P = ê + …`. Daraus folgt:

- Jedes Element von `I₂*` und `I₃*` hat in `e` die gewichtete Ordnung `≥ b(e)`.
- Jedes Produkt zweier solcher Elemente hat die gewichtete Ordnung `≥ 2b(e)`.

**Fasern.** Der Fasermaßstab ist `w|_e ↔ (E_w ê)^{[2]} mod ê^{[2]}` (Plan §1.3). Die Semilinearität `(ℓ(A)w)|_e = ℓ(e)·w|_e` gibt `E_{ℓ(A)w} ê ≡ √ℓ(e)·E_w ê (mod ê)`.

- **`e = q ∈ P₂`.** `W_q` ist zweidimensional. `T_q` überträgt sich zu einem **linearen** Endomorphismus `T'` von `F³/⟨q⟩`: `T'x := √(T_q(x^{[2]}))`, komponentenweise. Die Frobenius-Konjugation macht die Semilinearität rückgängig.
- **`e ∈ P₁`.** Die Faser ist eindimensional und durch eine Richtung `ν` gegeben (A8 §8.4). Die Auswertung ist `w|_e ↔ (n·E_w ê)²` mit `n = √ν`, `n·ê = 0`.

### 1.3 Ordnungen von `U_k`, `R_k`, `W_k` in `q` und `p*` — hergeleitet (Prosa)

Setze `a := E_{v^{(1)}} q̂ mod q` und `b := E_{v^{(2)}} q̂ mod q`, beide in `F³/⟨q⟩`, und `s_k := √ℓ_k(q)` (`s₀ = 1`). Seien `c_{U_k}`, `c_{R_k}`, `c_{W_k}` die Vektoren mit `U_k = c_{U_k}·Q*` usw.

**In `q`.** Die drei Fasergleichungen in `q` lauten in der Wurzelform:

```text
(Q1)  s₀ c_{U₀} + s₁ c_{U₁} + s₂ c_{U₂} ≡ T'a        (j^{(1)} = T v^{(1)})
(Q2)  s₁ c_{R₁} + s₂ c_{R₂} ≡ T'b                   (j* = T v^{(2)})
(Q3)  s₁ c_{W₁} + s₂ c_{W₂} ≡ T'²b                  (T(j*) = T(T v^{(2)}))
(Q4)  E_{C_k^{(1)}} q̂ ≡ s_k a,   E_{C_k^{(2)}} q̂ ≡ s_k b     (Semilinearität)
```

Alle Kongruenzen gelten modulo `q`. Folgerungen:

- **`U_k`, `R_k`, `W_k` haben in `q` einzeln nur die Ordnung `b(q)`**, also 1, 2 bzw. 3, und keine höhere. (Q1) bis (Q3) legen nur je eine Linearkombination ihrer Leitteile fest, nicht die einzelnen Leitteile.
- Kontrolle: Im Modell treten in allen elf Fällen genau die Ordnungen `b(q)` auf (Teil A, Zeilen `ord_q U0/R1/W1`).
- Die Kubiken `C_k^{(i)}` haben in `q` die Ordnung `b(q)`. Ihre Leitteile sind `s_k ι(a)` und `s_k ι(b)`.

**In `p*`.** `p*` ist kein Eigenpunkt.

- Für die Quadriken gibt es in `p*` keine Bedingung. Die Fasergleichungen in `p*` binden `c_{U₀}` nur über `T_{p*}`, und `R_k`, `W_k` kommen dort wegen `ℓ_k(p*) = 0` nicht vor. **`U_k`, `R_k`, `W_k` haben in `p*` im Allgemeinen die Ordnung 0.** Das Modell zeigt fast immer 0.
- Für die Kubiken gilt nach Plan §1.3 Punkt 3:
  - `C_k^{(2)}(p*) = 0` für alle `k`, wegen `v^{(2)}|_{p*} = 0`;
  - `C_k^{(1)}(p*) = 0` genau für `k = 1, 2`, wegen `ℓ_k(p*) = 0`.

### 1.4 Ordnungen von `Ψ_{Ω,1}`, `Ψ_{Ω,2}` und das Element `Ψ₊` — hergeleitet (Prosa)

**Untere Schranken.**

- In jedem Eigenpunkt `e` liegt jeder Summand in `I₂*·I₃*` bzw. `ℓ·(I₂*)²`. Also gilt `ord_e Ψ_{Ω,i} ≥ 2b(e)`.
- In `p*` verschwindet jeder Summand (§1.3):
  - `U_k C_k^{(2)}` und `W_k C_k^{(2)}` über `C_k^{(2)}(p*) = 0`;
  - `R_k C_k^{(1)}` und `ℓ_k R_k²` (`k = 1, 2`) über `ℓ_k(p*) = 0`.

  Also gilt `ord_{p*} Ψ_{Ω,i} ≥ 1`.

**Leitteile in `q`.** Setze `B(x, y) := ι(T'x)·ι(y) + ι(x)·ι(T'y)`. Das ist eine symmetrische Bilinearabbildung von `F³/⟨q⟩` in die Formen vom Gewicht `2b(q)`. Wegen `B(x, x) = 2ι(T'x)ι(x) = 0` ist sie **alternierend**. Auf einem zweidimensionalen Raum folgt `B(x, y) = det(x, y)·B₀` mit einer festen Form `B₀`. Mit (Q1)–(Q4) ergibt sich:

```text
Leitteil Ψ_{Ω,1} = Σ ι(c_{U_k}) s_k ι(b) + Σ ι(c_{R_k}) s_k ι(a) = ι(T'a)ι(b) + ι(T'b)ι(a) = B(a, b)
Leitteil Ψ_{Ω,2} = Σ s_k² ι(c_{R_k})² + Σ ι(c_{W_k}) s_k ι(b)  = ι(T'b)² + ι(T'²b)ι(b)  = B(T'b, b)
```

Für `Ψ_{Ω,2}` habe ich `ℓ_k(q) = s_k²` und `Σ s_k² ι(c_{R_k})² = (Σ s_k ι(c_{R_k}))²` benutzt. Beide Leitteile sind Vielfache von `B₀`. Daher hat das Büschelelement

```text
Ψ₊ := det(T'b, b)·Ψ_{Ω,1} + det(a, b)·Ψ_{Ω,2}
```

in `q` die gewichtete Ordnung `≥ 2b(q) + 1`. Sind beide Koeffizienten null, so haben `Ψ_{Ω,1}` und `Ψ_{Ω,2}` selbst diese Ordnung. Der Zweig `Ψ₊ ≡ 0` ist **offen**. Er tritt etwa ein, wenn `Ψ_{Ω,2}` ein Vielfaches von `Ψ_{Ω,1}` ist und die Koeffizienten passen. In diesem Zweig bleibt nur die Ordnung `2b(q)`, und der Rand der allgemeinen Lage fällt auf −1 (`M_q × Ψ_{Ω,1}`: `30 − 8 − 4 − 4 − 1 = 13`).

Ordnungen in der Reihenfolge (`q`, übrige Eigenpunkte, `p*`). Gewichtet heißt: in `J` gewichtete Ordnung.

| Normalform, `q` | `U_k, R_k, W_k` in `q` / `p*` | `Ψ_{Ω,i}` (jedes Büschelelement) | `Ψ₊` |
|---|---|---|---|
| diag, `q = q₁` | 1 / 0 | `(2; 2, 2; 1)` | `(3; 2, 2; 1)` |
| `jordan₂₊₁`, `q = J` | 2 / 0 | `(4; s: 2; 1)` | `(5; 2; 1)` |
| `jordan₂₊₁`, `q = s` | 1 / 0 | `(2; J: 4; 1)` | `(3; 4; 1)` |
| `jordan₃`, `q = J` | 3 / 0 | `(6; —; 1)` | `(7; —; 1)` |

Diese Zahlen sind untere Schranken für jede Lage von `p*`. Die Lage ändert in `q` und `p*` nichts, nur die Teilbarkeit in §1.5. Kontrolle: Teil A an elf Fällen (jede Lage aus Plan §1.5, jede Normalform, beide Wahlen von `q`), je 40 Zufallsinstanzen. Dabei:

- keine Verletzung;
- die Leitteile sind in allen 440 Instanzen proportional;
- die Schranken werden durchweg angenommen, bis auf vereinzelte Instanzen mit zufällig höherer Ordnung.

### 1.5 Kollineare Lagen: Teilbarkeit und `S ∩ L` — hergeleitet (Prosa)

Liegt `p*` auf einer invarianten Geraden `L` durch `q` (Plan §1.5), so zählt man die Nullstellen von `Ψ|_L` an den Sonderpunkten von `L`. Für eine Form der gewichteten Ordnung `w` in einem Punkt von `L` hat die Einschränkung auf `L` mindestens folgende Ordnung:

- in einem gewöhnlichen Punkt: `w`;
- in `J` von `jordan₂₊₁`: `⌈w/2⌉` auf `X = 0` (Parameter `Y` vom Gewicht 2), `w` auf der Tangente `Y = 0`;
- in `J` von `jordan₃`: `w − ⌊w/3⌋` auf der Tangente `Y = 0` (dort ist `T = X²/Z`, also `XᵃTᵇ ↦ X^{a+2b}`), `⌈w/3⌉` auf einer Transversalen.

Daraus ergeben sich die Summen:

| Lage | `Ψ₊|_L` | `Ψ_{Ω,1}|_L` |
|---|---|---|
| diag, `L = qq₂` | `3 + 2 + 1 = 6` | `2 + 2 + 1 = 5` |
| `jordan₂₊₁`, `q = J`, `L = X` | `⌈5/2⌉ + 2 + 1 = 6` | `2 + 2 + 1 = 5` |
| `jordan₂₊₁`, `q = J`, `L = Y` | `5 + 1 = 6` | `4 + 1 = 5` |
| `jordan₂₊₁`, `q = s`, `L = X` | `3 + ⌈4/2⌉ + 1 = 6` | `2 + 2 + 1 = 5` |
| `jordan₃`, `L = Y` | `(7 − 2) + 1 = 6` | `(6 − 2) + 1 = 5` |

Folgerungen:

1. **`L | Ψ₊`**, denn `6 > 5`. Man rechnet mit `Ψ₊/L` vom Grad 4. Kontrolle: Teil A, in allen 200 kollinearen Instanzen.
2. **`S ∩ L = ∅` oder `L` teilt das ganze Büschel.** `Ψ_{Ω,1}|_L` hat genau so viele Nullstellen an den Sonderpunkten, wie ihr Grad zulässt. Ein Punkt von `S` auf `L` wäre eine sechste Nullstelle. Also folgt `L | Ψ_{Ω,1}`, und ebenso `L | Ψ_{Ω,2}`, weil `Ψ_{Ω,2}` dieselben Ordnungen hat. Das ist das Gegenstück zu Satz 13, also zum Hebel H3 des Plans. Man erhält es hier ohne Interpolation. Im Zweig „`L` teilt nicht beide“ ist `b_L = 0` statt 4. Der Zweig `L | Ψ_{Ω,1}` und `L | Ψ_{Ω,2}` ist **offen**. Im Modell trat er in 1 von 200 Instanzen auf.
3. Dasselbe Zählargument gilt für die Gegenseite (diag: `q₂q₃` mit `2 + 2 + 1 = 5`). Es schließt auch dort Punkte von `S` aus, außer die Seite teilt das Büschel. Ich benutze das in den Zahlen nicht.
4. Eine weitere erzwungene Teilbarkeit gibt es nicht. Das Skript prüft jede Gerade durch zwei Sonderpunkte gegen jedes Kandidatenpolynom und meldet keine weitere.

### 1.6 Zahlenübersicht `N₂ = 2` bei `d = 0` — hergeleitet (Prosa), Skript Teil C

**Kandidaten.**

- Die Kandidaten des Plans werden mit dessen eigenem Code geladen (Hash geprüft), unverändert.
- Dazu kommen `Ψ` (jedes Büschelelement, Grad 5, Ordnungen aus §1.4) und `Ψ₊`.
- In den kollinearen Lagen werden `Ψ₊/L` (Grad 4) und `Ψ_{Ω,1}` geführt.

**Zählung.** Die Schnittzahlen in `J` sind `⌈ab/2⌉` bzw. `⌈ab/3⌉` (Plan §1.2, Hilfssatz 14a). Rand ist zulässige Höchstzahl minus Bézout-Zahl. Die Spalte „H4 / `b_L = 0`“ zählt in den nicht kollinearen Lagen mit der Tangentenregel aus §1.7, in den kollinearen mit `b_L = 0` aus §1.5.

**Bestes Paar je Lage, `k = |P₁ ∩ Z(E*)|`:**

| Lage | `k` | zulässig | Plan bestes | `Ψ` bestes (Paar) | Rand | H4 / `b_L = 0` |
|---|---|---|---|---|---|---|
| diag, `p*` allgemein | 0 / 1 / 2 | 12 / 11 / 10 | 12 | 9 (`M_q × Ψ₊`) | +3 / +2 / +1 | 9 / 8 / 7 (+3) |
| diag, Gegenseite | 0 / 1 / 2 | 12 / 11 / 10 | 12 | 9 (`M_q × Ψ₊`) | +3 / +2 / +1 | 9 / 8 / 7 (+3) |
| diag, kollinear | 0 / 1 / 2 | 12 / 11 / 10 | 16 / 16 / 15 | `M_q × Ψ₊/L`, 13 / 13 / 12 mit `b_L` | −1 / −2 / −2 | 9 (+3 / +2 / +1) |
| `jordan₂₊₁`, `q = J`, allgemein | 0 / 1 | 12 / 11 | 15 | 10 (`M_J × Ψ₊`) | +2 / +1 | 10 / 9 (+2) |
| `jordan₂₊₁`, `q = J`, `p*` auf `X` | 0 / 1 | 12 / 11 | 16 / 15 | `M_J × Ψ₊/L`, 13 / 12 | −1 / −1 | 9 (+3 / +2) |
| `jordan₂₊₁`, `q = J`, `p*` auf `Y` | 0 / 1 | 12 / 11 | 18 | `M_J × Ψ₊/L`, 14 | −2 / −3 | 10 (+2 / +1) |
| `jordan₂₊₁`, `q = s`, allgemein | 0 / 1 | 12 / 11 | 12 | 9 (`M_s × Ψ₊`) | +3 / +2 | 9 (+3 / +2) |
| `jordan₂₊₁`, `q = s`, `p*` auf `Y` (Gegenseite) | 0 / 1 | 12 / 11 | 12 | 9 (`M_s × Ψ₊`) | +3 / +2 | 9 (+3 / +2) |
| `jordan₂₊₁`, `q = s`, `p*` auf `X` | 0 / 1 | 12 / 11 | 17 / 16 | `M_s × Ψ₊/L`, 13 / 12 | −1 / −1 | 9 (+3 / +2) |
| `jordan₃`, allgemein | 0 | 12 | 16 | 10 (`M_J × Ψ₊`) | +2 | 10 (+2) |
| `jordan₃`, `p*` auf `Y` | 0 | 12 | 19 | `M_J × Ψ₊/L`, 14 | −2 | 10 (+2) |

**Handrechnung der Kernzahl** (diag allgemein): `M_q` hat Grad 6 und Ordnungen `(4, 2, 2, 1)`, `Ψ₊` hat Grad 5 und Ordnungen `(3, 2, 2, 1)`. Das gibt `30 − (12 + 4 + 4 + 1) = 9`. Für `jordan₂₊₁` mit `q = J`:

```text
30 − (⌈6·5/2⌉ + 2·2 + 1) = 30 − 20 = 10
```

**Kleinster Rand.**

- In allen nicht kollinearen Lagen: +1, ohne H4. Mit H4 an gewöhnlichen Eigenpunkten in `P₁`: +2.
- In allen Lagen, kollineare im Zweig `b_L = 0` eingeschlossen: +1.
- Ohne die Regel `b_L = 0` bleiben die kollinearen Lagen negativ (−1 bis −3). Die `Ψ`-Kurven heben sie also erst über §1.5 Punkt 2.

H4 rechnet das Skript im ungünstigsten Fall: Die Eigenpunkte in `P₁` werden zuerst unter die gewichteten Punkte gelegt, wo H4 nicht hergeleitet ist. Bei `jordan₂₊₁` mit `q = s` ist der einzige weitere Eigenpunkt `J`. Dort gilt H4 nicht, und der Rand bleibt +2.

### 1.7 Tangentenregel H4 an gewöhnlichen Eigenpunkten in `P₁` — hergeleitet (Prosa)

Sei `e ∈ P₁` ein gewöhnlicher Eigenpunkt mit Faserrichtung `n` (§1.2). Weil `ι_e : F³/⟨e⟩ → T_e*` bijektiv ist und `x ↦ n·x` auf `F³/⟨e⟩` wohldefiniert ist (`n·ê = 0`), gibt es genau eine Tangentialrichtung `τ` mit `ι_e(x)(τ) = n·x` für alle `x`. Für die Polynome auf `S` bedeutet das:

- **Teile vom Grad 2 bei `τ`.** Alle betrachteten Polynome haben in `e` die Ordnung `≥ 2`. Ihre Teile vom Grad 2 verschwinden bei `τ`:
  - `M_x`: `(n·E_{u_F}ê)(n·E_{w_G}ê) + (n·E_{u_G}ê)(n·E_{w_F}ê)`. Mit `n·E_{u_F}ê = √F(e)·α` und `n·E_{w_F}ê = √F(e)·β` ist das null.
  - `Φ_{u,x}`, `Φ_{w,x}`: `G(e)F(e)α² + F(e)G(e)α² = 0`.
  - `Ψ_{Ω,1}`, `Ψ_{Ω,2}`: die Fasergleichungen in `e` mit dem Skalar `t_e`, wörtlich wie in Satz 11(2), nur in der Wurzelform.
- **Gemeinsame Tangente.** Zwei Kurven mit Ordnung 2 in `e` und gemeinsamer Tangente `τ` im Tangentenkegel haben `I_e ≥ 2·2 + 1 = 5`. Hat eine der Kurven die Ordnung `≥ 3`, so gilt `I_e ≥ 6`. **Jedes Paar gewinnt in `e` also 1.**

Das ist die Verallgemeinerung von Regel T (A8 §8.4). Sie gleicht den Verlust je Eigenpunkt in `P₁` genau aus, wie im Plan §4 vermutet. Kontrolle: Teil A2, diag und `jordan₂₊₁`, jeweils mit und ohne `q`, je 40 Instanzen, keine Verletzung. **Offen:** H4 in einem gewichteten Eigenpunkt `J ∈ P₁`.

## 2. Teil 2: Hebel H1 (drei Kurven) in der besten Lage des Plans — hergeleitet (Prosa)

Beste Lage des Plans: diag, `p*` allgemein, `k = 0`. Dort ist `|S| = 13`, zulässig 12, bestes Paar `M_q × Φ_{u,q}` mit 12, Rand 0.

### 2.1 Plücker-Verknüpfung: kein Gewinn — hergeleitet (Prosa)

`S` liegt im Ausartungsort der `2×3`-Matrix aus Kubiken

```text
( C_{u_{ℓ₀}}  C_{u_{ℓ₁}}  C_{u_{ℓ₂}} )
( C_{w_{ℓ₀}}  C_{w_{ℓ₁}}  C_{w_{ℓ₂}} )
```

Ihre Minoren sind die `N_k` vom Grad 6, und die Plücker-Relation `Σ C_{u_{ℓ_k}} N_k = 0` ist die Hilbert–Burch-Struktur. Ist der Ort nulldimensional, so hat er den Grad `3·3² = 27` (Eagon–Northcott, alle Spaltengrade 3, also `3·3 + 3·3 + 3·3`).

**Lokale Längen** nach der lokalen Fassung derselben Formel. Bei Spaltenordnungen `a₀, a₁, a₂` ist die Länge `≥ a₀a₁ + a₀a₂ + a₁a₂`.

- **In `q`.** Spaltenoperationen mit den Konstanten `s_k` (Q4) heben die Leitteile der Spalten 1 und 2 weg. Die Spaltenordnungen werden `(1, 2, 2)`, die Länge `≥ 2 + 2 + 4 = 8`.
- **In `q₂`, `q₃`.** Spaltenordnungen `(1, 1, 1)`, Länge `≥ 3`.
- **In `p*`.** Die `w`-Zeile hat eine Einheit (`C_{w_{ℓ₀}}(p*) ≠ 0`), Länge `≥ 1`.

Rest: `27 − 15 = 12`, genau der Wert des besten Paares. **Das Netz aller Minoren zusammen bringt nichts gegenüber dem Paar.**

### 2.2 Ableitungsstruktur in `p*`: Rand +1 — hergeleitet (Prosa)

Seien `F`, `G` mit Schnittpunkt `x`, und `γ := C_{v^{(1)}}(p*) ≠ 0` (Normierung `H(p*) = 1`).

- **Linearteile.** Weil `C_{u_F}(p*) = 0` für alle `F` (§1.3), hat `C_{u_F}` in `p*` einen Linearteil `λ_F`. Aus `C_{w_F}(p*)² = F(p*)·γ²` folgen:

  ```text
  Linearteil von M_x in p*:      γ·(√G(p*)·λ_F + √F(p*)·λ_G) =: γ·λ_x
  Teil vom Grad 2 von Φ_{u,x}:   G(p*)·λ_F² + F(p*)·λ_G² = λ_x²
  ```

  Die Terme mit dem Linearteil von `F` bzw. `G` haben die Ordnung `≥ 3`.
- **Tangente.** Der Tangentenkegel von `Φ_{u,x}` in `p*` ist die doppelte Tangente von `M_x`.
- **Schnittzahl.** Ist `M_x` in `p*` glatt, so liefert eine Parametrisierung `t ↦ p* + t·d + O(t²)` mit `λ_x(d) = 0`, eingesetzt in `Φ_{u,x}`, die Ordnung `≥ 3`. Ist `M_x` in `p*` singulär, so gilt `I ≥ 2·2`. In beiden Fällen ist **`I_{p*}(M_x, Φ_{u,x}) ≥ 3`** statt 2.

Für `x = q` gibt das

```text
42 − (20 + 4 + 4 + 3) = 11 < 12
```

Das ist kleiner als jedes Paar des Plans, also **Rand +1 statt 0**, ohne `Ψ`. Kontrolle: Teil A, Zeile „tangency M_q/Phi_u,q at p*“, alle Instanzen der nicht kollinearen Fälle.

### 2.3 Korrekturen an den unteren Schranken des Plans — hergeleitet (Prosa)

Die folgenden Schranken des Plans sind zu niedrig. Keine davon ändert das beste Paar des Plans.

- **`M_x` und `Φ_{u,x}`, `x ≠ q`, haben in `q` die Ordnung `≥ 3`.** Die Teile vom Grad 2 heben sich weg, wie in §1.7 mit `ι(u_F) = √F(q)·ι(b)`. Der Plan führt bei `x` außerhalb der Geraden durch `q` zum Teil 2.
- **`Φ_{w,x}(p*) = 0` für jedes `x`.** Es gilt `G(p*)F(p*)γ² + F(p*)G(p*)γ² = 0`. Der Plan führt 0, wenn nicht beide Geraden durch `p*` gehen.

Der Zusatzgewinn durch eine dritte Kurve über die Ableitung `∂_{Z'}Φ_{u,q} = 0` greift erst bei `d > 0`, im Ableitungslemma der Teilerliste. Bei `d = 0` bringt er nichts. **Offen.**

## 3. Teil 3: grobe Zahlenübersicht `N₂ = 1` — hergeleitet (Prosa), Eingänge übernommen (Plan §1.1, A3 §5), Skript Teil D

**Ausgangslage.** Es gilt `N₁ = 17 − 2 = 15` und `P₂ = {p*}`, wobei `p*` kein Eigenpunkt ist. Kein Eigenpunkt liegt in `P₂`, es gibt also kein `q` und kein `Ψ₊`. Mit `k = |P₁ ∩ Z(E*)|` ist `|S| = 15 − k`, die zulässige Höchstzahl also `14 − k`.

**Normalformen und Lagen.**

- diag mit `k = 0, …, 3`;
- `jordan₂₊₁` mit `k = 0, 1, 2`;
- `jordan₃` mit `k = 0, 1`;
- `p*` allgemein oder auf einer invarianten Geraden.

**Ordnungen.** Die Ordnungen aus §1.4 gelten ohne `q`: `2b(e)` in jedem Eigenpunkt, 1 in `p*`. Das Paar `Ψ_{Ω,1} × Ψ_{Ω,2}` (Grad 5, 5) gibt in jeder Normalform 12:

| Normalform | Bézout-Zahl |
|---|---|
| diag | `25 − (3·4 + 1) = 12` |
| `jordan₂₊₁` | `25 − (⌈4·4/2⌉ + 4 + 1) = 12` |
| `jordan₃` | `25 − (⌈6·6/3⌉ + 1) = 12` |

Die Paare des Plans geben 22 bis 23. Im Modell sind `Ψ_{Ω,1}` und `Ψ_{Ω,2}` nie proportional (Teil A2).

| Normalform | `k` | zulässig | `Ψ₁ × Ψ₂` | Rand | mit H4 |
|---|---|---|---|---|---|
| diag (beide Lagen von `p*`) | 0 / 1 / 2 / 3 | 14 / 13 / 12 / 11 | 12 | +2 / +1 / 0 / −1 | +2 durchweg |
| `jordan₂₊₁` (alle drei Lagen) | 0 / 1 / 2 | 14 / 13 / 12 | 12 | +2 / +1 / 0 | +2 / +1 / +1 |
| `jordan₃` (beide Lagen) | 0 / 1 | 14 / 13 | 12 | +2 / +1 | +2 / +1 |

Bei `jordan₂₊₁` und `jordan₃` liegt im ungünstigsten Fall zuerst `J` in `P₁`, und H4 ist dort offen. Kleinster Rand: −1 ohne H4 (diag, `k = 3`), +1 mit H4. Schwerste Lagen: `jordan₂₊₁` mit `k ≥ 1` und `jordan₃` mit `k = 1`, solange H4 in `J` fehlt.

**Offen:**

- der Zweig `Ψ_{Ω,1} ∥ Ψ_{Ω,2}`, einschließlich `Ψ_{Ω,i} ≡ 0`;
- die Teilerfremdheit.

Ein Gegenstück zu `M_q` gibt es nicht. Die Minoren `M_x` haben in keinem Punkt eine Zusatzordnung.

## 4. Teil 4: Einschätzung — hergeleitet (Prosa)

Mit H2 ist der Rand bei `d = 0` für `N₂ = 2` in jeder Lage mindestens +1, in den kollinearen Lagen allerdings nur im Zweig „`L` teilt das `Ψ`-Büschel nicht“; für `N₂ = 1` ist er +1 mit H4 und −1 ohne. Das liegt in der Größenordnung von A8 (1 bis 2 bei `d = 0`), und die besten Paare `M_q × Ψ₊` (Grad 6 und 5) und `Ψ_{Ω,1} × Ψ_{Ω,2}` (Grad 5 und 5) sind kleiner als die des Plans, was die Teilerliste kürzer machen dürfte. Am schwersten bleiben bei `N₂ = 2` die Lagen `jordan₂₊₁` mit `q = J`, `p*` auf der Tangente `Y` und `k = 1` sowie diag kollinear mit `k = 2` (je Rand +1), bei `N₂ = 1` diag mit `k = 3` und jeder gewichtete Eigenpunkt in `P₁`, solange H4 dort fehlt. Vor jeder Zählung sind zwei Zweige zu schließen: `Ψ₊ ≡ 0` bzw. `Ψ_{Ω,1} ∥ Ψ_{Ω,2}` (dann bleibt in `q` nur die Ordnung `2b(q)` und der Rand fällt auf −1) und „`L` teilt das Büschel“, das Gegenstück zum Proportionalitätszweig aus A8 §§9–10. Ein Rand von +1 bei `d = 0` hat in A8 erst mit drei Zusatzregeln für `d = 4` gereicht; ob das hier geht, sagt diese Erkundung nicht, weil `d > 0` nicht gerechnet ist. Realistisch halte ich den Abschluss der geraden Charakteristik mit diesen Hebeln für möglich, aber nicht für sicher, weil der Rand knapp ist und an offenen Zweigen hängt. Grobe Größe für `N₂ = 2` und `N₂ = 1` zusammen: etwa 1500 bis 2500 Zeilen Prosa und ein Skript von etwa 2500 Zeilen, dazu mindestens zwei Lesungen; die Hauptlast liegt in der Teilerliste für `M_q × Ψ₊`, den beiden Zweigen und H4 in `J`.

## 5. Prüfliste aus Plan §4, angewandt — hergeleitet (Prosa), Liste übernommen (Plan §4)

1. **Semilineare Skalare.** Sie gehen über `s_k = √ℓ_k(q)` und `√F(e)` ein. `Ψ₊` ist eine lineare Kombination zweier fester Polynome, mit Koeffizienten `det(·,·)` ohne Wurzeln. Im Skript laufen alle Kubiken zu `F(A)v` über `Cform` mit Quadratwurzeln. Erfüllt.
2. **Teilerliste.** Nicht aufgestellt, **offen**.
3. **Teilerfremdheit vor Bézout.** Nur `d = 0` ist gerechnet. Die Teilerfremdheit von `M_q` und `Ψ₊` sowie von `Ψ_{Ω,1}` und `Ψ_{Ω,2}` ist **offen**. Erzwungene gemeinsame Geradenteiler sind ausgeschlossen (§1.5 Punkt 4).
4. **Reduzible binäre Zweige.** **Offen.** Gemeint ist etwa `B₀` als Quadrat. Das senkt keine Schranke, betrifft aber spätere Klassen.
5. **Buchung (7.1).** Bei `d = 0` nicht nötig, für `d > 0` **offen**.
6. **Restquotienten komponentenweise.** In den kollinearen Lagen wird `L` aus `Ψ₊` und aus den Kandidaten des Plans einzeln herausgeteilt, mit eigenen Restordnungen. Erfüllt für `d = 0`.
7. **Ordnungen je Polynom hergeleitet.** §§1.3–1.5 und §2. Nicht übernommen: die Ordnung von `U_k`, `R_k`, `W_k` in `p*` ist 0, nicht positiv. Die Ordnung in `p*` von `Ψ` und `Φ_{w,x}` ist hergeleitet, nicht angenommen. Erfüllt.
8. **Übertragung zwischen Lagen.** Jede Lage ist im Skript einzeln gezählt, und die Teilbarkeit in jeder kollinearen Lage einzeln. Die gewichteten Fälle haben je eine eigene Rechnung des Leitteils (§1.2). H4 ist nur für gewöhnliche Eigenpunkte übertragen. Erfüllt mit dem genannten offenen Punkt.
9. **Größter GCD-Grad.** Nicht gerechnet, **offen**. Er ist `min(6, 5) = 5` bzw. 4 nach Teilung durch `L`.
10. **Skript und Prosa am selben Stand.** Der Originallauf mit Hash steht in §6. Das Skript lädt die Kandidaten des Plans aus dessen Datei und prüft deren Hash. Erfüllt.

## 6. Skript — hergeleitet (Prosa)

Datei: `claudecode-char2-r0-sieben-hebel.py`, nur Standardbibliothek. Es lädt `claudecode-char2-r0-sieben-n2-zwei-bauplan.py` aus demselben Verzeichnis und bricht ab, wenn dessen SHA-256 nicht `874d93c012f5bb51ccda303c99bced5bc4f47ff49f783f8ff85f4d651a871704` ist. Befehl im Verzeichnis der Datei:

    python3 -I -B claudecode-char2-r0-sieben-hebel.py

Python 3.13.18, Exitcode `0`, Laufzeit 2.5 s. SHA-256: `5e219143676667d2b434f3ed7ab2fa0d184348de2120105acc6aefc6ba077362`.

| Teil | Inhalt |
|---|---|
| A | Zufälliges lineares Modell über GF(2⁸), elf Fälle zu je 40 Instanzen. Auferlegt sind nur die Bedingungen (Q1)–(Q4) und die Bedingungen in `p*`. Kontrolliert werden die unteren Schranken (§1.4), die Proportionalität der Leitteile, `Ψ₊`, die Teilbarkeit in kollinearen Lagen (§1.5) und die Tangenz in `p*` (§2.2). Keine Verletzung. |
| A2 | Tangentenregel H4 (§1.7) und das Modell ohne `q` (§3). Keine Verletzung. |
| B | Wertidentität von Satz 11(2), 2000 Instanzen. Keine Verletzung. |
| C | Zahlenübersicht `N₂ = 2` (§1.6). |
| D | Zahlenübersicht `N₂ = 1` (§3). |

Die Zufallszahlen haben feste Startwerte. Der Lauf ist wiederholbar, ein zweiter Lauf gab dieselbe Ausgabe bis auf die Laufzeit. Das Modell legt nur die hergeleiteten Bedingungen auf. Dass die Schranken dort angenommen werden, zeigt nur, dass sie ohne weitere Bedingungen nicht besser werden. Es ist kein Argument.
