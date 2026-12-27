Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15, die sechs Qm-Zeilen mit D = 2: Q-Formfilter, verallgemeinerter Satz R und θ-Register

Auftrag: [auftrag-antigravity-m15-qm-d-zwei.md](auftrag-antigravity-m15-qm-d-zwei.md). Basisstand: `main` bei `380d7fa` (Merge #2141). Programme, Referenz und Prüflauf: [antigravity-m15-qm-d-zwei/](antigravity-m15-qm-d-zwei/).

**Kennzeichnung:** *hergeleitet* (hier selbst hergeleitet), *nachgerechnet* (durch Programme in [antigravity-m15-qm-d-zwei/](antigravity-m15-qm-d-zwei/) bestätigt), *übernommen* (aus dem genannten Bericht ohne Neubegründung), *vermutet*. Als Statuswörter werden ausschließlich `vermutet`, `behauptet`, `geprüft`, `widerlegt`, `aufgegeben` verwendet; kein Satz dieses Berichts trägt einen Status.

**Eingänge und Grenzen:** `(IH₁₅)` sowie die zitierten Berichte zu `m = 15` und `14.3` (`R₂(15)` ist kein Eingang). Keine Subagenten, keine Fremdmodelle, keine Lean-Läufe. Außer diesem Bericht und dem Ordner [antigravity-m15-qm-d-zwei/](antigravity-m15-qm-d-zwei/) wurden keine Dateien geändert. Alle Schlüsse, die auf nicht gegengelesenen Vorberichten beruhen (`chatgpt-m15-theta.md`, `fable-m15-q-merkmal.md`, `antigravity-m15-qm.md`, sowie die dort jeweils übernommenen Eingänge `theta-vier`, `Satz D`), sind ausdrücklich gekennzeichnet; `opus-m15-qp-farben.md` ist laut `antigravity-m15-qm.md` gegengelesen durch `opus-gegenlesung-m15-qp.md`.

---

## 0. Ergebnisse in Kürze

| Ergebnis | Art | Geltungsbereich |
|---|---|---|
| **Dichotomie des alternierenden Raums `𝔅_alt = span{c × G : c ∈ A, G ∈ V}`** im Zweig `h = 6, c = 4`: Auf allen `B* ∈ {27, 28}`-Tafeln (`u = 1`: `4 + 1`; `u = 0`: `53 + 29`) gilt `dim(𝔅_alt) = 17` und `dim_F(𝔅_alt ∩ 𝒦(v)) = 15`, also `Φ_Q(v) ∉ 𝔅_alt ⊗ F` unbedingt. Auf allen `B* ∈ {25, 26}`-Tafeln (`u = 1`: `110 + 12`; `u = 0`: `290 + 32`) gilt `dim(𝔅_alt) = 18` und (`u = 1`, nachgerechnet über `F₈`) `dim_F(𝔅_alt ∩ 𝒦(v)) = 16` mit Polarrang 3 von `c_* × G₄` (`B* = 26`: alle `18/18` Paare). | hergeleitet, nachgerechnet | alle sechs `15.10, D = 2`-Zeilen, `h = 6, c = 4`; §1 |
| **Vollständiger Ausschluss des Einzelblock-Zweigs `B* = 27, (27, 0, 1)` von `nr 38 (1,2,0), h = 6, c = 4`** durch den verallgemeinerten `Q`-Formfilter (`P*^⊥ / 𝔅_alt`, `dim = 1`): **4 von 4 Tafeln (`96, 4192, 4128, 8288`), 18 von 18 Paaren ausgeschlossen** (`max_rk ∈ {43, 44} < 45`, selbst ohne Filterung von `Y_n`). | hergeleitet, nachgerechnet | `nr 38`, `h = 6, c = 4`, `B* = 27`, `(27,0,1)`; §2.1 |
| **Vollständiger Ausschluss von `u₁ = 0` im Dreierblock-Zweig `B* = 27, (26, 1, 0)` von `nr 38 (1,2,0), h = 6, c = 4`:** Alle `9` Paare mit `u₁ = 0` fallen vollständig (`96, 4192, 4128`: 6 Paare bereits durch `Satz R`; `8288 (2,4,0), (4,2,0), (6,2,0)`: **0 von 3657 `θ`-Klassen** sowohl mit `Q`-Filter als auch schon durch `Satz R` mit `S₀(ker θ)` allein). | hergeleitet, nachgerechnet | `nr 38`, `h = 6, c = 4`, `B* = 27`, `(26,1,0)`; §2.2 |
| **Starke Verkleinerung des verbleibenden Rests von `nr 38 (1,2,0), h = 6, c = 4`** (über `GL₂(⟨e₁,e₂⟩)`-Symmetrie `96 ≅ 4192 ≅ 4128`): `B* = 27, (26,1,0), u₁ = u₀`: `8288 (2,4,4)` **`3657 → 654`** `θ`-Klassen, `96 (4,2,2)` **`2067 → 406`** `θ`-Klassen. `B* = 28, T = (32,1024,65536)`: `544 → 259` (`Q`-Filter) → **`123`** (`(27,0,1)`) bzw. **`239`** (`(26,1,0)`) `θ`-Klassen. | hergeleitet, nachgerechnet | `nr 38`, `h = 6, c = 4`; §2.2–§2.3 |
| **Vollständiger Ausschluss des reinen Einzelzweigs `(27, 0, 2), B* = 27` von `nr 30 (0,2,0), h = 6, c = 4`** durch den `u = 0`-`Q`-Formfilter (`q_r = 0`): **53 von 53 `B* = 27`-Tafeln ausgeschlossen** (`max_rk ∈ {43, 44} < 45`, selbst ohne Filterung von `Y_g`). Für `B* = 28, T = (32,1024,65536), (27,0,2)`: `544 → 361` `θ`-Klassen (ohne `Y_g`-Filter). | hergeleitet, nachgerechnet | `nr 30`, `h = 6, c = 4`; §3.1 |
| **Universelle Verschärfung von `Satz R`** (`Dmax + S₀ + (29 − u − P_b) ≥ 45`, unabhängig von `d − d_Ω` und von `g = 0` vs. `g = n` auf Dreiern/Einzelblöcken) über alle **295 `u = 1`-Paare (`127` Tafeln)** und alle **404 `u = 0`-Tafeln**: `nr 36, (26,0,3)`: **`17 → 5`** Tafeln (`B* = 26`: `12/12` tot); `nr 34, (25,0,5)`: **`127 → 5`** Tafeln (`B* = 25`: `110/110` tot, `B* = 26`: `12/12` tot); `nr 34, (24,1,4)`: `127 → 32`; `nr 28, (26,0,4)`: `114 → 96`; `nr 26, (25,0,6)`: `404 → 321`. | hergeleitet, nachgerechnet | alle sechs Zeilen, `h = 6, c = 4`; §3.2 |
| **Präzisierung / Korrektur für den Zweig `h = 5, c = 5` (konstantes `H`):** Bei `ℓ₀ = 2` (`u = 0`: `nr 26, 28, 30`) erzwingt `dim 𝔤 = 2` nur `Q(v) = (Q₁₀ + z Q₁₁) + μ(v)(Q₂₀ + z Q₂₁)` mit `μ(v) ∈ F`, **nicht** zwingend einen einzelnen binären Stift `Q₀ + z Q₁` (sofern `μ(v) ∉ F₂`). Das Stiftregister aus `antigravity-m15-qm.md` §4 deckt daher nur `μ(v) ∈ F₂` ab. Bei `u = 1, ℓ₀ = 1` (`nr 34, 36, 38`) gilt `E = R₀ + z R₁ + α(z)r`, `F = R₁ + β(z)r`. | hergeleitet | alle sechs Zeilen, `h = 5, c = 5`; §4 |

**Keine der sechs `15.10, D = 2`-Zeilen ist als Ganzes ausgeschlossen.** Im Zweig `h = 6, c = 4` sind mehrere Teilzweige vollständig ausgeschlossen (`nr 38`: alle `B* = 27`-Einzelblöcke und alle `u₁ = 0`-Paare; `nr 30`: alle `53` `B* = 27`-Tafeln im Zweig `(27,0,2)`; `nr 36`: alle `12` `B* = 26`-Tafeln in `(26,0,3)` und `(25,1,2)`; `nr 34`: alle `122` `B* ≤ 26`-Tafeln in `(25,0,5)`). Für jede Zeile ist in §5 die genaue Reststelle benannt.

---

## 1. Verallgemeinerter Q-Formfilter (`Satz Z / Q3`) für `h = 6, c = 4, ℓ₀ ≥ 1`

### 1.1 Herleitung der `Φ_Q`-Reduktion (hergeleitet; Eingänge aus `fable-m15-q-merkmal.md` und `chatgpt-m15-theta.md`, beide nicht gg)

Im linearen Sechserraummodell `V = H₀ ⊕ ⟨G₄, G₅⟩` (`dim V = 6`, `c = 4`, `k_H = 15`, `W_{G_i} = 0` für `i = 0..3`, `W_{G₄}(z) = z₁ T(z)`, `W_{G₅}(z) = z₀ T(z)`) ist `H(v) = H₀ ⊕ ⟨G(v)⟩` mit `G(v) = v₀ G₄ + v₁ G₅`. Nach `fable-m15-q-merkmal.md` §1.1 (nicht gg) gilt:

- `𝔅 = A* ⊗ X*` hat Dimension `45` (dargestellt in `A* ⊗ A* ⊗ V` modulo `A* ⊗ T`, `54 − 9 = 45`).
- Für jedes `Φ ∈ 𝔅` liegt `Ψ(Φ) = (Φ(ℓ_t(z), ρ_t(z)))_t` in `K ⊗ P₂(z)` (`Lemma B`).
- `𝒦(v) = {Φ ∈ 𝔅 ⊗ F : Φ(ℓ_t(v), ρ_t(v)) = 0 ∀ t}` hat Dimension `16 = 45 − 29` und enthält den `15`-dimensionalen Raum `A × H(v) = span{c × G : c ∈ A, G ∈ H(v)}` sowie eine Bilinearhebung `Φ_Q(v)` der eindeutigen primitiven `H(v)`-Quadrik `Q ∈ H(v) ⊗ P₂` (Polarrang 3).
- Definiere `𝔅_alt := span{c × G : c ∈ A, G ∈ V} ⊂ P*^⊥` (`dim 𝔅_alt = 18 − dim ker Λ`).

**Fall `u = 1, ℓ₀ = 1` (`nr 34, 36, 38`):** Hier ist `𝔤 = ⟨γ⟩`, `U_r = ⟨r⟩`, und auf `Y` gilt `g_t = γ_t n` mit festem `0 ≠ n ∈ A`.
1. Für `Φ_Q(v) ∈ 𝒦(v)` folgt auf `Y`, dass `Φ_Q(v)(p_t, ρ_t(z)) = det(v, z) · g_t(v)` mit `κ₀ g, κ₁ g ∈ K|_Y ⊗ F`, also `g(v) = μ(v) · γ` für ein `μ(v) ∈ F`.
2. Wähle `c₀ ∈ A` mit `c₀ · n = 1`. Dann gilt `Ψ(c₀ × G(v))|_Y = det(v, z) · κ_t(z) γ_t`. Folglich erfüllt `Φ(v) := Φ_Q(v) − μ(v)(c₀ × G(v))` sowohl `Ψ(Φ(v))|_Y = 0` als auch `Ψ(Φ(v)) ∈ K ⊗ P₂(z) ⊗ F`, also:
   - **`Φ(v) ∈ P_{g=0}^⊥ ⊗ F`** (`P_{g=0}` = Spann aller `g = 0`-Graphpaare) und
   - **`Ψ(Φ(v))|_Ω = q_r(v, z) · r`** mit `q_r(v, z) ∈ P₂(z) ⊗ F`.
3. Für `c ⊥ n` gilt `Ψ(c × G₄)|_Y = Ψ(c × G₅)|_Y = 0` und auf `Ω` wegen `c · T_t(z) = r_t (c · (u₀ z₀ + u₁ z₁))` exakt `Ψ(c × G₄)_t = z₁ (c · (u₀ z₀ + u₁ z₁)) r_t` (entsprechend `z₀` für `G₅`). Diese Beiträge sind bereits von `q_r(v, z) · r` absorbiert.
4. Gilt `dim_F(𝔅_alt ∩ 𝒦(v)) = 15`, so ist `Φ_Q(v) ∉ 𝔅_alt ⊗ F` und damit auch `Φ(v) ∉ 𝔅_alt ⊗ F`. Schreibt man `P_{g=0}^⊥ = 𝔅_alt ⊕ ⟨Φ_i⟩`, skaliert durch den führenden `F`-Koeffizienten von `Φ(v)` und wendet ein `F₂`-lineares Funktional `π : F → F₂` mit `π(1) = 1` an, so erhält man eine **binäre** Form
   `Φ = Φ_b + a₄ (c₀ × G₄) + a₅ (c₀ × G₅)` (`0 ≠ Φ_b ∈ span{Φ_i}`, `a₄, a₅ ∈ F₂`)
   und ein binäres `q_r ∈ P₂(z)` mit `Ψ(Φ)|_{Y_n} = 0` und `Ψ(Φ)|_Ω = q_r(z) · r`.

**Fall `u = 0, ℓ₀ = 2` (`nr 26, 28, 30`):** Hier ist `U_r = 0` und `M_Y = span{g_t : t ∈ Y} ⊂ a^⊥` für eine Linearform `a ∈ A* \ {0}`. Auf allen `82` `B* ≥ 27`-Tafeln überlebt genau eine Ebene `a` (`pl.bit_count() == 1`). Wäre `dim M_Y ≤ 1` (`M_Y = ⟨n⟩`), so folgte aus `U_r = 0` auch `ξ_t N_t ∈ ⟨n⟩` auf `Ω`, sodass alle drei Ebenen `a ⊥ n` den Ebenenfilter bestehen müssten — Widerspruch. Daher ist `dim M_Y = 2`, die Abbildung `c ↦ (c · g_t)` bildet `A` surjektiv auf `𝔤` (`dim 2`) ab mit Kern `⟨a⟩`. Subtraktion einer Kombination der `c₁, c₂ × G(v)` (`c₁, c₂` Basis von `a^⊥`) liefert `Φ(v) ∈ P_{g=0}^⊥ ⊗ F` mit **`Ψ(Φ(v)) = 0` identisch auf ganz `Y ∪ Ω`** (`q_r = 0`). Nach Projektion `π : F → F₂` bleibt eine binäre Verschiebung aus `span{c_j × G_k : j ∈ {1,2}, k ∈ {4,5}}` (`16` Möglichkeiten).

### 1.2 Scharfe Dichotomie `B* ≥ 27` vs. `B* ≤ 26` (nachgerechnet, `src/qm_d2_qfilter.py`)

Das unabhängige Python-Programm `qm_d2_qfilter.py` prüft `dim(𝔅_alt)` und `dim_{F₈}(𝔅_alt ∩ 𝒦(v))` (am generischen Punkt `v = (1, t) ∈ F₈ = F₂[t]/(t³+t+1)`):

- **`B* = 28, u = 1` (`3` Paare):** `dim(𝔅_alt) = 17`, **`dim_{F₈}(𝔅_alt ∩ 𝒦(v)) = 15`**.
- **`B* = 27, u = 1` (`18` Paare):** `dim(𝔅_alt) = 17`, **`dim_{F₈}(𝔅_alt ∩ 𝒦(v)) = 15`**.
- **`B* = 26, u = 1` (`18` Paare):** `dim(𝔅_alt) = 18`, **`dim_{F₈}(𝔅_alt ∩ 𝒦(v)) = 16`**.
  Für jedes der `18` Paare existiert ein eindeutiges `c_* ∈ ⟨n, u₀, u₁⟩^⊥`, sodass `c_* × G₄` in `𝒦(v)` liegt. Die explizite Umrechnung von `c_* × G₄` in `H(v) ⊗ P₂` über `F₈` ergibt **Polarrang 3 auf allen 18 von 18 Paaren** (`B26_POLAR_RK {3: 18}`).
- *(Auf allen `404` `u = 0`-Tafeln im Erkundungsschritt analog: `B* ∈ {27, 28}` hat `dim(𝔅_alt) = 17` und `dim(a × ⟨G₄,G₅⟩ mod H₀) = 1`, also `dim_F(𝔅_alt ∩ 𝒦(v)) = 15`; `B* ∈ {25, 26}` hat `dim(𝔅_alt) = 18` und `dim = 2`.)*

**Konsequenz (hergeleitet):** Der Schluss `Φ_Q(v) ∉ 𝔅_alt ⊗ F` gilt **nur** für `B* ∈ {27, 28}`, nicht für `B* ∈ {25, 26}`. Eine direkte Anwendung des `P*^⊥ / 𝔅_alt`-Filters auf `B* = 26` ergab im Vortest zwar `0/12`, wäre aber wegen `c_* × G₄ ∈ 𝒦(v)` (Polarrang 3) unzulässig gewesen und wird daher **nicht** als Ausschluss gewertet.

---

## 2. `nr 38 (1,2,0), h = 6, c = 4` (`B = 27, ε = 1`, 5 Tafeln, 21 Paare)

### 2.1 `B* = 27`, Einzelblock `(27, 0, 1)`: vollständig ausgeschlossen (hergeleitet, nachgerechnet)

In `(27, 0, 1)` liegen alle `27` Graphpaare in `P_{g=0} = P*` (`dim P* = 27 = B*`). Für alle `4` `B* = 27`-Tafeln (`96, 4192, 4128, 8288`) gilt `dim(P*^⊥ / 𝔅_alt) = 1`, also ist `Φ_b = Φ₀` eindeutig festgelegt. Der unabhängige Python-Prüfer `qm_d2_qfilter.py` testet alle `4 × 8 = 32` Kombinationen `(a₄, a₅, q_r)` — **sogar ohne jede `Y_n`-Filterung** (`Ψ(Φ)|_{Y_n}` frei):

- `Q_FILTER_NR38_B27_SINGLE total=18 kill=18 max_rk_hist {43: 12, 44: 6} OK`.
- **Gegenprobe (`--false-drop-q`, Exit `7`):** Lässt man die `Q`-Bedingung weg, springt `T = (96, 1024, 65536), (4, 2, 2)` von `43/45` auf **`45/45`**.

Damit ist **`nr 38, h = 6, c = 4, B* = 27, (27, 0, 1)` vollständig ausgeschlossen** (alle `4/4` Tafeln, alle `18/18` Paare).

### 2.2 `B* = 27`, Dreierblock `(26, 1, 0)`: `u₁ = 0` vollständig ausgeschlossen, Rest verkleinert (hergeleitet, nachgerechnet)

In `(26, 1, 0)` spannen die `26` Graphpaare eine **reine Hyperebene** `P_{pair} = ker θ ⊂ P*` (`dim = 26`, `pureDim(θ) = 26`) auf. Es gilt `P_{pair}^⊥ = 𝔅_alt ⊕ ⟨Φ₀, Φ_θ⟩`, also `Φ = Φ_θ + α Φ₀ + a₄ (c₀ × G₄) + a₅ (c₀ × G₅)` (`α ∈ {0, 1}`; der Fall `Φ_θ = 0` ist bereits durch §2.1 ausgeschlossen).

- **Symmetrie (`nachgerechnet`, `GL2_ORBIT_CHECK`):** `GL₂(⟨e₁, e₂⟩)` bildet `(96, 1024, 65536)` exakt auf `{96, 4128, 4192}` ab und überführt die `(n, u₀, u₁)`-Paare ineinander. Es genügen daher die drei Vertreter `8288 (2,4,0)`, `8288 (2,4,4)` und `96 (4,2,2)`.
- **Vollständige `θ`-Bahnüberdeckung (`nachgerechnet`, `THETA_BRUTE_CHECK`):** Wie `qmerk.cpp` (`ThetaEnum`, nur mit `GL(V / T_Σ)` auf den freien Indizes, die `T, n, u₀, u₁` nicht berühren):
  - `T₀ = 8288` (`T_Σ = ⟨0,1,4,5⟩`, `d = 2`): `3657` Vertreter, Bahnsumme **`20521`** = Brute-Force `20521`.
  - `T₀ = 96` (`T_Σ = ⟨0,4,5⟩`, `d = 3`): `2067` Vertreter, Bahnsumme **`252963`** = Brute-Force `252963`.
  - Alle Vertreter erfüllen `pureDim(θ) = 26` (per Assertion geprüft).
- **Ergebnis (`qm_d2_theta.cpp`, `S₀ = dim Σ(ε(O₀^Γ) ∩ (ker θ)³)`, `add = 2`, konservative Schranke ohne `Y_n`-Filter):**
  - `8288 (2,4,0)` (und symmetrisch `(4,2,0), (6,2,0)`): `3657 → 1356` (`Q`-Pass) → **`0` (`Satz R`)**. **Auch ohne `Q`-Filter (`noQ = 1`)** gilt `3657 → 2330 →` **`0` (`Satz R` mit `S₀(ker θ)`)**!
  - `8288 (2,4,4)` (und `(4,2,2), (6,2,2)`): `3657 → 1454` (`Q`-Pass) → **`654`**.
  - `96 (4,2,2)` (und `6` symmetrische Paare auf `96, 4128, 4192`): `2067 → 864` (`Q`-Pass) → **`406`**.
- **Gegenproben (`qm_d2_theta.cpp`, Exit `7`):**
  - `--false-r4-44`: Senkt man die `Satz R`-Schwelle auf `44`, springt `8288 (2,4,0)` von `0` auf **`792`**.
  - `--false-no-q`: Lässt man den `Q`-Filter weg, springt `8288 (2,4,4)` von `654` auf **`2330`**.

Zusammen mit den `6` bereits in `antigravity-m15-qm.md` §3.3 ausgeschlossenen `u₁ = 0`-Paaren (`96, 4128, 4192`) sind damit **alle `9/9` `u₁ = 0`-Paare von `nr 38, h = 6, c = 4` in beiden Blocktypen vollständig ausgeschlossen**.

### 2.3 `B* = 28`, `T = (32, 1024, 65536)` (nachgerechnet, `qm_d2_theta.cpp`)

Hier ist `P*^⊥ = 𝔅_alt` (`dim = 17`), und `P_pair = ker θ ⊂ P*` ist eine reine Hyperebene (`pureDim(θ) = 27`). `ThetaEnum` mit `GL₄(⟨0,1,2,3⟩)` (lässt `e₀, e₁, e₂, φ₄, φ₅, n, u₀, u₁` fest) liefert exakt **`544` Vertreter** (Bahnsumme `3 898 579`, wie in `fable-m15-q-merkmal.md` §2.3, nicht gg). Per Assertion ist `dim(y0_ker) = 4 × 27 = 108` geprüft. Für `Y_n` an `p = 5` wird die exakte `p₅ ⊗ L₅`-Verschiebung (`κ_s · P₁(z)` für `kap ∈ {1, 2, 3}`, sobald `θ₅ ≠ 0`) zugelassen.

- **`544 → 259`** (`Q`-Pass) → **`123`** (`single (27,0,1)`, Histogramm `43:20 44:116 45:9 46:114`) bzw. **`239`** (`triple (26,1,0)`, Histogramm `44:20 45:116 46:9 47:114`).
- Alle drei `B* = 28`-Paare `(2,4,4), (4,2,2), (6,2,2)` sind durch `GL₂(⟨e₁, e₂⟩)` äquivalent.

---

## 3. Die übrigen fünf Zeilen im Zweig `h = 6, c = 4` (`nr 26, 28, 30, 34, 36`)

### 3.1 `nr 30 (0,2,0), h = 6, c = 4` (`B = 27, ε = 2`, 82 Tafeln; nachgerechnet)

- **`B* = 27, (27, 0, 2)` (`53` Tafeln):** `P_{g=0} = P*` (`dim = 27 = B*`), `dim(P*^⊥ / 𝔅_alt) = 1`. Der unabhängige `u = 0`-`Q`-Filter (`q_r = 0`, 16 Verschiebungen aus `a^⊥ × ⟨G₄, G₅⟩`) in `qm_d2_qfilter.py` schließt **alle 53 von 53 Tafeln** aus (`max_rk_hist {43: 45, 44: 8}`, selbst ohne `Y_g`-Filterung).
- **`B* = 28, (27, 0, 2)` (`29` Tafeln):** Auf dem Vertreter `T = (32, 1024, 65536)` (`a = 1`) bleiben **`361` von `544`** `θ`-Klassen (konservative Schranke ohne `Y_g`-Filterung). Die übrigen `28` `B* = 28`-Tafeln sind hier noch nicht in `θ`-Klassen aufgespalten.
- **Dreierblock-Zweige `(26, 1, 1)` und `(25, 2, 0)`:** `Satz R` allein lässt alle `82/82` Tafeln bestehen (`B* = 27: 44:45 45:8`, `B* = 28: 46:29`).

### 3.2 Universeller `Satz R` über alle `295` `u = 1`-Paare und alle `404` `u = 0`-Tafeln (hergeleitet, nachgerechnet)

**Herleitung (unabhängig von `d − d_Ω` und von `g = 0` vs. `g = n` auf Dreiern/Einzelblöcken):**
Sei `G := span{e_k : k = 1..P_b} ⊆ E_Y ∩ (P*)³` der Spann der `P_b` Graphpaare. Nach `chatgpt-m15-theta.md` §5.1 (nicht gg) sind die `B = P_b + T_b` reinen `τ`-Richtungen in `A ⊗ X` linear unabhängig. Da `Σ(e_k) = p_k² ⊗ ξ_k` genau diese `τ`-Richtungen sind, ist `dim G = P_b` und `Σ|_G` injektiv (also `G ∩ ker Σ = 0`). Damit folgt `dim(G ∩ e₀) ≤ dim Σ(e₀ ∩ (P*)³) = S₀` und:
`dim(E_Y ∩ e₀) ≤ dim(G ∩ e₀) + dim(E_Y / G) ≤ S₀ + (29 − u − P_b)`.
Zusammen mit `dim(Ziel ∩ 𝒴 + Ziel ∩ O₀^Γ) ≤ Dmax` liefert `Satz R`:

> **`Dmax + S₀ + (29 − u − P_b) ≥ 45`.**

*(Ein eventueller `ker Σ`-Anteil von Einzel- oder Dreierblöcken innerhalb `E_Y ∩ (P*)³` kürzt sich in `dim(E_Y ∩ (P*)³) + dim(E_Y / (E_Y ∩ (P*)³))` identisch heraus.)*

**Nachgerechnet (`qm_d2_satz_r.cpp`, Rückgabecode `0`; Gegenprobe `--false-r4-44`, Exit `7`):**

| Zeile | `(u, d_Ω, q)` | `B, ε` | Blocktyp `(P_b, T_b, S_b)` | `add` | Tafeln (vorher → nachher) | Paare (`u = 1`) |
|---|---|---:|---|---:|---|---|
| `nr 38` | `(1,2,0)` | `27, 1` | `(27,0,1)` | 1 | `5 → 5` (danach `B*=27` tot durch §2.1 → **`1`**) | `21 → 12` (danach **`3`**) |
| `nr 38` | `(1,2,0)` | `27, 1` | `(26,1,0)` | 2 | `5 → 5` | `21 → 15` (danach **`12`**, §2.2) |
| `nr 36` | `(1,1,1)` | `26, 3` | `(26,0,3)` | 2 | `17 →` **`5`** (`B*=26`: `12/12` tot) | `39 → 15` |
| `nr 36` | `(1,1,1)` | `26, 3` | `(25,1,2)` | 3 | `17 →` **`5`** (`B*=26`: `12/12` tot) | `39 → 21` |
| `nr 36` | `(1,1,1)` | `26, 3` | `(24,2,1)` | 4 | `17 →` **`8`** | `39 → 27` |
| `nr 36` | `(1,1,1)` | `26, 3` | `(23,3,0)` | 5 | `17 → 17` | `39 → 39` |
| `nr 34` | `(1,0,2)` | `25, 5` | `(25,0,5)` | 3 | `127 →` **`5`** (`B*=25`: `110/110`, `B*=26`: `12/12` tot) | `295 → 21` |
| `nr 34` | `(1,0,2)` | `25, 5` | `(24,1,4)` | 4 | `127 →` **`32`** | `295 → 57` |
| `nr 34` | `(1,0,2)` | `25, 5` | `(23,2,3)` | 5 | `127 →` **`80`** | `295 → 141` |
| `nr 30` | `(0,2,0)` | `27, 2` | `(27,0,2)` | 2 | `82 → 82` (danach `B*=27` tot durch §3.1 → **`29`**) | — |
| `nr 30` | `(0,2,0)` | `27, 2` | `(26,1,1), (25,2,0)` | 3, 4 | `82 → 82` | — |
| `nr 28` | `(0,1,1)` | `26, 4` | `(26,0,4)` | 3 | `114 →` **`96`** (`B*=26`: `18/32` tot) | — |
| `nr 28` | `(0,1,1)` | `26, 4` | `(25,1,3)` | 4 | `114 →` **`108`** (`B*=26`: `6/32` tot) | — |
| `nr 28` | `(0,1,1)` | `26, 4` | `(24,2,2)` | 5 | `114 → 114` | — |
| `nr 26` | `(0,0,2)` | `25, 6` | `(25,0,6)` | 4 | `404 →` **`321`** (`B*=25`: `83/290` tot) | — |
| `nr 26` | `(0,0,2)` | `25, 6` | `(24,1,5)` | 5 | `404 →` **`396`** (`B*=25`: `8/290` tot) | — |
| `nr 26` | `(0,0,2)` | `25, 6` | `(23,2,4)` | 6 | `404 → 404` | — |

---

## 4. Der Zweig `h = 5, c = 5` (konstantes `H`): Präzisierung und Korrektur (hergeleitet)

Eine genaue Prüfung der Herleitung in `chatgpt-m15-theta.md` §5.3 (nicht gg) für die sechs `D = 2`-Zeilen zeigt eine wesentliche Einschränkung gegenüber `antigravity-m15-qm.md` §4 (nicht gg):

1. **Fall `u = 0, ℓ₀ = 2` (`nr 26, 28, 30`):** Mit `v = (1, z)`, `w = (0, 1)` liegen `E_t = B_Q(ℓ_t(v), ρ_t(w)) + B_Q(ℓ_t(w), ρ_t(v))` und `F_t = B_Q(ℓ_t(w), ρ_t(w))` in `K ⊗ F`. Auf `Y` gilt `E_t = κ_t(v) g_t`, `F_t = κ_t(w) g_t` mit `g(v) ∈ 𝔤 ⊗ F`. Bei `ℓ₀ = 1` liefert eine einzige Umskalierung `g(v) = γ` (binär) und damit `Q(v) = Q₀ + z Q₁`. **Bei `ℓ₀ = 2` (`𝔤 = ⟨γ₁, γ₂⟩`)** liefert Umskalierung aber nur `g(v) = γ₁ + μ(v) γ₂` mit `μ(v) ∈ F`, also
   `E = (R₁₀ + z R₁₁) + μ(v)(R₂₀ + z R₂₁)`, `F = R₁₁ + μ(v) R₂₁`,
   und damit **`Q(v) = (Q₁₀ + z Q₁₁) + μ(v)(Q₂₀ + z Q₂₁)`** (bis zu vier binäre Quadriken statt zwei, sobald `μ(v) ∉ F₂`). Das Stiftregister `73 + 2916` in `antigravity-m15-qm.md` §4 gilt daher **nur** für den Teilfall `μ(v) ∈ F₂`, nicht für ganz `nr 30, h = 5, c = 5`.
2. **Fall `u = 1, ℓ₀ = 1` (`nr 34, 36, 38`):** Hier ist `dim 𝔤 = 1`, `dim U_r = 1`, also (nach Umskalierung für `g ≠ 0`) `E = R₀ + z R₁ + α(z) r`, `F = R₁ + β(z) r` mit `α(z), β(z) ∈ F`. Aus `Q(v)(a₀ + z a₁) η_t = 0` folgt in Charakteristik 2:
   `Polar(Q(v)) · (N_t ⊗ η_t) = R₀,t + z R₁,t + α(z) r_t`,
   `Q(v)(A_{t,1}) η_t = R₁,t + β(z) r_t`,
   `Q(v)(A_{t,0}) η_t = z R₀,t + (z α(z) + z² β(z)) r_t`.
   Auf dem Kern `r = 0` (Kodimension 1 in `A* ⊗ H₀^*`) bleibt `Q(v)` also ein binärer linearer Stift `Q₀ + z Q₁`. Im Sonderfall `g = 0` gilt `Polar(Q(v)) = P_r` (binär eindeutig durch `r_t = P_r · (N_t ⊗ η_t)` festgelegt) und `Q(v)(A_{t,1}) η_t = λ(z) r_t`, `Q(v)(A_{t,0}) η_t = (z + z² λ(z)) r_t`. Für `nr 38` (`B = 27, dim P₀ = 27`) liegt `Q(v)` in `P₀^⊥ ⊗ F` (`dim P₀^⊥ = 3`). Eine vollständige Aufzählung dieses `3`-dimensionalen Raums wurde in diesem Auftrag nicht ausgeführt.

---

## 5. Ergebnis je Zeile (alle sechs `15.10, D = 2`-Zeilen)

| Nr. | `(u, d_Ω, q)` | `B, ε` | Zweig `h = 6, c = 4` | Zweig `h = 5, c = 5` (konstantes `H`) |
|---:|---|---|---|
| `38` | `(1,2,0)` | `27, 1` | **stark verkleinert:** `(27,0,1)`: `B*=27` **ausgeschlossen** (`0/4` Tafeln, `0/18` Paare), bleibt `B*=28` (`1` Tafel, `123/544` `θ`-Klassen). `(26,1,0)`: alle `9/9` `u₁=0`-Paare **ausgeschlossen**, bleiben `B*=28` (`239/544` `θ`-Klassen) und `B*=27, u₁=u₀` (`8288 (2,4,4)`: `654/3657`, `96 (4,2,2)`: `406/2067` `θ`-Klassen, `GL₂`-Vertreter für `4128, 4192`) | offen (`E = R₀+zR₁+α(z)r`, `Q(v) ∈ P₀^⊥ ⊗ F`, `dim P₀^⊥ = 3`, nicht aufgezählt; §4) |
| `36` | `(1,1,1)` | `26, 3` | **stark verkleinert:** `(26,0,3)` und `(25,1,2)`: `17 →` **`5`** Tafeln (`B*=26`: `12/12` tot); `(24,2,1)`: `17 →` **`8`**; `(23,3,0)`: `17` (§3.2) | offen wie `nr 38` (zusätzlich `d − d_Ω = 1`) |
| `34` | `(1,0,2)` | `25, 5` | **stark verkleinert:** `(25,0,5)`: `127 →` **`5`** Tafeln (`B*=25`: `110/110`, `B*=26`: `12/12` tot); `(24,1,4)`: `127 →` **`32`**; `(23,2,3)`: `127 →` **`80`**; `P_b ≤ 22`: `127` (§3.2) | offen wie `nr 38` (zusätzlich `d − d_Ω = 2`) |
| `30` | `(0,2,0)` | `27, 2` | **stark verkleinert:** `(27,0,2)`: `B*=27` **ausgeschlossen** (`0/53` Tafeln, §3.1), bleibt `B*=28` (`29` Tafeln; für `T=32`: `361/544` `θ`-Klassen). `(26,1,1), (25,2,0)`: `82` Tafeln (§3.2) | offen: `μ(v) ∈ F₂` hat `73 + 2916` Stifte (`antigravity-m15-qm.md` §4); `μ(v) ∉ F₂` (4-Quadriken-Raum) nicht aufgezählt (§4) |
| `28` | `(0,1,1)` | `26, 4` | **verkleinert:** `(26,0,4)`: `114 →` **`96`** Tafeln; `(25,1,3)`: `114 →` **`108`**; `P_b ≤ 24`: `114` (§3.2) | offen (4-Quadriken-Raum `B* ≥ 26`, nicht aufgezählt) |
| `26` | `(0,0,2)` | `25, 6` | **verkleinert:** `(25,0,6)`: `404 →` **`321`** Tafeln; `(24,1,5)`: `404 →` **`396`**; `P_b ≤ 23`: `404` (§3.2) | offen (4-Quadriken-Raum `B* ≥ 25`, nicht aufgezählt) |

---

## 6. Abbruchregel und korrigierte Zwischenschritte

- **Drei Ansätze auf `nr 38, h = 6, c = 4`:** (1) Verallgemeinerter `Q`-Formfilter (`𝔅_alt`-Dichotomie → `B*=27, (27,0,1)` vollständig tot, `0/18`), (2) `ThetaEnum` + `Q` + `Satz R` mit `S₀(ker θ)` (`B*=27, (26,1,0), u₁=0` vollständig tot, `0/3657`, Rest `654` bzw. `406` und `B*=28`: `123` bzw. `239`). Der verbleibende Rest erfordert eine gemeinsame rohe `Y`/`Ω`-Färbung und Labelhebung auf diesen `θ`-Klassen; nach diesen Ansätzen gestoppt.
- **Drei abgefangene Fehler (offengelegt):**
  1. In einer ersten Fassung des `B* = 28`-`θ`-Tests wurde `y0_ker` mit Rang `27` statt `4 × 27 = 108` angesetzt; zusätzlich waren in `y0_items` zunächst `b₀, b₁` gegenüber `targets` vertauscht (`HIST 25..32`). Eine explizite `assert(y0_ker.rk == 108)` hat beides sofort aufgedeckt und korrigiert.
  2. Eine unbedachte Übertragung von `Φ_Q ∉ 𝔅_alt` auf `B* = 26` ergab `0/12`, wurde aber durch den unabhängigen `F₈`-Test widerlegt (`dim_{F₈}(𝔅_alt ∩ 𝒦(v)) = 16`, Polarrang 3 von `c_* × G₄` auf allen `18` Paaren) und verworfen (§1.2).
  3. Im Bericht `antigravity-m15-qm.md` §4 war `Q(v) = Q₀ + z Q₁` für `u = 0, ℓ₀ = 2` ohne Einschränkung übernommen worden; die Nachrechnung von `chatgpt-m15-theta.md` §5.3 zeigt den zusätzlichen `μ(v) ∈ F`-Term (§4).
- **Ein technischer Anpassungsbefund:** In `qm_d2_theta.cpp` schlug die erste Gegenprobe `--false-no-q` auf `8288 (2,4,0)` fehl (`r = 0`), weil `Satz R` mit `S₀(ker θ)` dort alle `3657` Klassen bereits *ohne* `Q`-Filter ausschließt. Das wird jetzt explizit mit `assert(r0_noq == 0)` festgehalten, und `--false-no-q` prüft `8288 (2,4,4)` (`654 → 2330`).

---

## 7. Nachlauf, Gegenproben und Dateien

Ordner [antigravity-m15-qm-d-zwei/](antigravity-m15-qm-d-zwei/):
- `run.sh` (POSIX `sh`, `set -eu`, `LC_ALL=C`, `PYTHONSAFEPATH=1`, `mktemp`, `g++ -O2 -std=c++17`, `python3 -I`, Abgleich gegen `ref/expected.txt`).
- `src/qm_d2_tables.cpp`: Vollzählung `c = 4, h = 6, K₀ = 0, dim K₁ = 1, B* ≥ 25` (`1395` `Q`-Räume, `11` Bahnen, `295` `u = 1`-Paare / `127` Tafeln, `404` `u = 0`-Tafeln).
- `src/qm_d2_satz_r.cpp`: Universeller `Satz R` auf allen `295` `u = 1`-Paaren und `404` `u = 0`-Tafeln + Gegenprobe `--false-r4-44` (Exit `7`).
- `src/qm_d2_theta.cpp`: `ThetaEnum` + `Q` + `Satz R` für `nr 38 B* = 28`, `nr 38 B* = 27` Dreier und `nr 30 B* = 28` + Gegenproben `--false-r4-44` und `--false-no-q` (je Exit `7`).
- `src/qm_d2_qfilter.py`: Unabhängige Python-Kontrolle (kein gemeinsamer Code mit C++): `B_alt`/`F₈`-Dichotomie, Polarrang 3 auf `B* = 26`, `Q`-Filter für `nr 38 B* = 27 (27,0,1)` und `nr 30 B* = 27 (27,0,2)`, `GL₂`-Bahn `96 → {96, 4128, 4192}`, Brute-Force-Überdeckung `ThetaEnum` (`8288`: `20521`, `96`: `252963`) + Gegenprobe `--false-drop-q` (Exit `7`).
- `ref/expected.txt` und `README.md`.

**Voller Nachlauf (nachgerechnet):** gestartet aus `/tmp` mit
```sh
PYTHONSAFEPATH=1 taskset -c 0,1 sh /home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/antigravity-m15-qm-d-zwei/run.sh
```
Ergebnis: `REFERENCE_MATCH_OK`, Rückgabecode `0`, Wandzeit `42,044 s` (`user 40,358 s`, `sys 1,050 s`). Alle vier Gegenproben beendeten mit Rückgabecode `7`. SHA-256 von `ref/expected.txt`: `0be7e72943b393280f421c3ab6cfd3d43a7dbc6a9f1ef60ee33bbd2159fa6223`.
