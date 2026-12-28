Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots einheitlicher x.3-Teilsatz (Satz X3-T)

**Auftrag:** `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-x-drei.md` (`antigravity-gegenlesung-x-drei`).
**Gegenstand:** `erkundung/char2-allgemein/chatgpt-f2-x-drei-satz.md` und der Prüferordner `erkundung/char2-allgemein/chatgpt-f2-x-drei-satz/` (`check.py`, `run.sh`, `ref/check.txt`, `ref/sources.txt`).
**Lesestand:** `main` bei `cda3db5`.
**Kennzeichnung:** **[H]** selbst hergeleitet / Schritt für Schritt nachvollzogen, **[N]** mit eigenem Aufruf oder Skript nachgerechnet, **[Ü]** aus den im Gegenstand benannten Quellen übernommen.

## Kurzübersicht

| Punkt | Abschnitt | Urteil | Kernbemerkung |
|---|---|---|---|
| (a) | §1 Rahmen & vier Strukturen | trägt mit Präzisierung | Basiswechsel in die Paarbasis, Formulierung bei π′ = 2 (Zeile 47), Abgrenzung zu `gegenlesung-paarzahl.md` §3 |
| (b) | §2 Satz SKl, (1), (2), Tafel, (3) | trägt mit Präzisierung | Beweis und Zahlen stimmen; Schreibfehler in der Übersichtstafel (Zeile 12) |
| (c) | §3 Keilform (4), Ebenenargument (5) | trägt mit Präzisierung | Alle drei Nullfarben bei Y in Φ/Ψ und B_c-Verschwinden von τ_c präzisieren |
| (d) | §4 (6), (7), Satz Kt (8), Kollinearität, (9) | trägt | Eine Klarstellung: 42 geordnete Paare (p, q) in (9) |
| (e) | §5 Verdrehter Zweig, (10), α = 0, neun Slots | trägt | Vollständig schlüssig einschließlich direkter Summenzerlegung |
| (f) | §6 Satz O, κ_out ≤ i + 2 Σ_c dim T_c | trägt | Vollständig schlüssig ohne Beschränkung auf m = 15 |
| (g) | §7 Satz L, Aufzählung & Tafel | trägt | Vollständigkeit der 𝔽₂³-Relaxation und DP-Zustandskollaps stimmen |
| (h) | `check.py` & Gegenproben | trägt mit Präzisierung | Referenzausgabe identisch reproduziert; ungenutzte Variable `selected` (Zeile 133); Zeugen unabhängig nachgerechnet |

---

## Teil 1: Urteil

### (a) §1: Rahmen, vier Strukturen (π′ = 2…5) und Herleitung aus dem Paketgerüst

**Urteil: trägt mit Präzisierung.**

- **[Ü]/[H] Grundrahmen und Zählgrößen:** `dim V = 2m − 1`, `r = 5m − 1`, `τ(E) = ker Π ⊂ R`, `π′ = 2m − 1 − β`, `θ = Σ δ_c − π′` stimmen. Aus `g = 0` folgt die Direktheit von `B^E = ⊕_c B_c` (`fable-beweisarchitektur-m13.md` K1). Ein Paar zu einem reinen Pfad `P ⊗ z` in Farbe 0 besteht aus `(P, 0) ⊗ (z, z)` und `(P, P) ⊗ (z, 0)` (analog für Farben 1, 2); ihre Summe ist `τ_0(P ⊗ z)`. Daher gilt `dim P_a = 2β`, `Π(P_a) = B`, `dim(P_a ∩ τ(E)) = β = dim τ(B^E)` und somit `P_a ∩ τ(E) = τ(B^E)`.
- **[H] Lemma S:** Unter `(IH_m)` (`R₂(j) ≥ 5j` für `3 ≤ j < m`, sowie `6, 11` für `j = 1, 2`) liefert `f(T) ≤ r − 3j − R₂(m − j)` für `1 ≤ j ≤ m − 3` tatsächlich `f(T) ≤ 2j − 1` (`fable-beweisarchitektur.md` §3). Für `j ≤ 3` und `m ∈ {13, 14, 15}` gilt `j ≤ m − 3` stets.
- **[H] Rahmenidentitäten für (u, d_Ω, q) = (0, 0, 1), θ = 1:** Aus S1 und T1/T2 (`opus-sechzehner-theta-karte.md` §1) folgt `θ + σ₃ = 1`, also `σ₃ = 0` und `|Ω| = m + 2`, damit `a_Y = r − 2β − |Ω| = 2π′ − 1`. Aus `dim U = 2m − 1 − u` und `dim M = 2m − u − d_Ω` folgt `dim M − dim U = 1 − d_Ω ≤ 1` unabhängig von `m`; der Verweis auf `gegenlesung-paarzahl.md` §3 trägt. Mit `y = 4m − 2 − u − d_Ω − q` ergibt sich `t = (y − β) − dim M = π′ − 1 − q = π′ − 2`, `dim D_Y = π′` und aus `p = 2m − 2 − q − c`, `c ≤ ε = 2 − u − d_Ω + q` die Schranke `π′ ≤ 5`.
- **[H] Paketdefektrang:** `D_Pakete` ist das Bild von `{(u_0, u_1, u_2) ∈ T³ : Σ u_c = 0}` unter `(F_0, F_1, F_2)`. Der Kern ist `{(u_c) ∈ ∏ L_c : Σ u_c = 0}` von Dimension `Σ dim L_c − dim L`. Somit `dim D_Pakete = 2t − Σ dim L_c + dim L` und `θ_Pakete = t − dim L`.
- **[H] Kollision und `ŵ_c ≤ w_c + δ_c − 1`:** Gilt `P ⊗ x ≡ Q ⊗ y (mod B_c)` mit `P ≠ Q` (also linear unabhängig über `𝔽₂`), so folgt wegen `B_c ⊆ A ⊗ W_c` modulo `A ⊗ W_c` sofort `x, y ∈ W_c`. Die Kollisionsklasse liegt daher in `(A ⊗ W_c + B_c)/B_c`, sodass höchstens `δ_c − 1` zusätzliche Rechtsrichtungen in `Ŵ_c / W_c` bleiben.
- **[H] Vier Strukturen (Tafel für π′ = 2, 3, 4, 5):**
  - `π′ = 2` (`t = 0, a_Y = 3, dim D = 2`): Alle drei Nullfarben treten genau einmal auf, `a = (1, 1, 1)`, `δ = (1, 1, 1)`. Die Summe der drei Klassen ist null, was paarweise Kollisionen in jeder Farbe erzwingt.
  - `π′ = 3` (`t = 1, a_Y = 5, dim D = 3`): Ein Paket bei `P` spannt eine Ebene `Π_P ⊂ D`. Kein weiteres aktives `Y` liegt in `Π_P` (einziges Element mit Nullkomponente `c` wäre das Paket-`Y` selbst, gegen die Nullfarben-Injektivität). Zwei zusätzliche `Y` gleicher Nullfarbe `c` gäben drei unabhängige Vektoren in `ker(D → D_c/B_c)` der Dimension 2 — unmöglich. Also verschiedene Nullfarben (`a = (1, 2, 2)`). Ihre Summe kann weder `p_1` noch `p_2` sein (sonst wäre ein Einzel-`Y` ein einfarbiger einfacher Defekt in `B`), also gleich `p_0`. Das erzwingt `δ = (2, 1, 1)`, `Q, R ≠ P` und bei `Q ≠ R` drei verschiedene Kollisionspaare (mit nativer Klasse `d_0` am dritten Punkt `P`).
  - `π′ = 4` (`t = 2, a_Y = 7, dim D = 4`): Weil `L` keinen Basisvektor enthält, gilt `dim L ≤ 1` und `Σ dim L_c = dim L`, also `dim D_Pakete = 4 = dim D`. Aus `θ = 2 − dim L = 1` folgt `L = ⟨e_1 + e_2⟩` in genau einer Farbe `c = 0`, also `δ = (1, 2, 2)` und `P ≠ Q`. Die siebte `Y` kann nicht Nullfarbe `1` oder `2` haben (`dim ker(D → D_j/B_j) = 2`), also Nullfarbe `0` (`a = (3, 2, 2)`). Wegen der Paritätsgleichung `a + b_1 + b_2 + c_1 + c_2 = 0` und Ausschluss von Parität 0 bei einer einfachen Komponente (wäre in `B_j`) sowie Ausschluss gleicher Paketindizes (sonst in `span(p_{1,0}, p_{2,0})`) hat sie bis auf `P ↔ Q` die Form `(0, e_1, f_2)`. Bei `R = P` oder `R = Q` wäre ihre Differenz mit `p_{1,0}` bzw. `p_{2,0}` ein nichtreiner einfacher Tensor in `B`. Also drei verschiedene Punkte und drei Kollisionen.
  - `π′ = 5` (`t = 3, a_Y = 9, dim D = 5`): Alle aktiven `Y` liegen in den drei Paketen (`a = (3, 3, 3)`). Aus `Σ dim L_c − dim L = 1`, paarweise trivialen Schnitten und Verbot von `e_i ∈ L` folgt `dim L = 2` (die gerade Paritätsebene) und `dim L_c = 1` für alle `c`, also `θ = 1`, `δ = (2, 2, 2)`. Injektivität von `F_c` auf `T_P` erzwingt paarweise verschiedene Paketpunkte.

**Präzisierungen:**
1. *Paarbasis und Tupel `(0, 0, 1)` (Zeile 27):* Die Hypothese `(u, d_Ω, q) = (0, 0, 1)` wird in §1 *für die gewählte Paarbasis* angesetzt. Geht man von einer beliebigen Basis mit `(0, 0, 1)` (wo `β > p` möglich wäre) zu einer Paarbasis über, so bleiben `|Ω| = m + 2`, `θ = 1`, `σ₃ = 0` und `u + d_Ω + q = 1` erhalten (da `Y`-Paare in `R` ersetzt werden und S1 `|Ω| ≥ m + 2` erzwingt). Theoretisch könnte sich `(u, d_Ω, q)` dabei nach `(0, 1, 0)` verschieben. Für `π′ ≥ 3` ist `(0, 1, 0)` ausgeschlossen (`t = π′ − 1`, `3t ≤ a_Y = 2π′ − 1 ⇒ π′ ≤ 2`), für `π′ = 2` gibt `(0, 1, 0)` ein einzelnes Dreierpaket (`t = 1, a_Y = 3`), also keine drei verschiedenen Punkte. Diese Begründung sollte ausdrücklich stehen.
2. *Formulierung bei `π′ = 2` (Zeile 47):* „die dritte wäre ebenfalls in dieser Nullfarbe, gegen deren Injektivität“ ist unscharf formuliert. Wenn zwei aktive `Y` derselben Nullfarbe `c` den ganzen zweidimensionalen Raum `D` erzeugen, verschwindet `D_c / B_c`; eine dritte aktive `Y` einer *anderen* Nullfarbe hätte dann ebenfalls Nullkomponente in Farbe `c` und damit nur eine aktive Farbkomponente (also rein in `B`, Widerspruch zur Aktivität). Der Schluss selbst stimmt.
3. *Bezeichnung „native Klasse am dritten Punkt“ (Zeile 37):* Für `π′ = 3` (`δ_0 = 2`) ist die Kollision in Farbe 0 bei `(Q, R)` und die weitere Klasse `d_0` liegt bei `P`; das deckt sich mit den anderen drei Fällen.

### (b) §2: Satz SKl, Folge (1), Ungleichungen (SKl) und (2), Tafel und Schluss (3) bei m = 15

**Urteil: trägt mit Präzisierung.**

- **[H] Wohldefiniertheit von `N_c`:** Auf dem Produktraum ist `N_0(b) = q ⊗ x` die Projektion auf den `(2, 1)`-Block (analog `N_1(b) = p ⊗ y`, `N_2(b) = p ⊗ (x + y)`). Auf `τ(e)` ist `N_c(τ(e)) = e`. Auf allen sechs Paarpartner-Typen eines reinen Pfads `P ⊗ z` der Farbe `d` liegt `N_c` in `{0, P ⊗ z} ⊆ B_d ⊆ B^E`: für `c = 0` etwa liefern `(P, 0) ⊗ (z, z) ↦ 0` und `(P, P) ⊗ (z, 0) ↦ P ⊗ z` (Farbe 0), `(0, P) ⊗ (z, z) ↦ P ⊗ z` und `(P, P) ⊗ (0, z) ↦ 0` (Farbe 1), `(P, 0) ⊗ (0, z) ↦ 0` und `(0, P) ⊗ (z, 0) ↦ P ⊗ z` (Farbe 2). Also `N_c(P_a) ⊆ B^E`.
- **[H] Exakte Folge (1):** `Π : R → V` hat Kern `τ(E)` und bildet `P_a` auf `B` ab. Der induzierte Surjektor `R / P_a → V / B = D` hat Kern `(τ(E) + P_a)/P_a ≅ τ(E)/(τ(E) ∩ P_a) = τ(E)/τ(B^E) ≅ E/B^E`. Dimensionskontrolle: `(3m − β) + π′ = 5m − 1 − 2β = r − 2β`.
- **[H] `C_vis` und (SKl):** Für jeden sichtbaren Basisvektor in `C_vis` (alle `Ω` und alle aktiven `Y` mit `ℓ_c ≠ 0`) gilt `ℓ_c ⊗ ρ_c ∈ D_c`, also `ρ_c ∈ Ŵ_c`, und damit `N_c(b) = ℓ_{c′} ⊗ ρ_c ∈ A ⊗ Ŵ_c` (auch falls `ρ_c = 0` bei rechtem Rang 1). Da die `a_c` Basisglieder mit `ℓ_c = 0` ausgelassen werden, gilt `dim C_vis = r − 2β − a_c = 3m − β − a_c + π′`. Der Schnitt `C_vis ∩ (E / B^E)` hat Dimension `3m − β − a_c + π′ − r_c^{vis}`. Darauf wirkt `N_c` als Identität (also injektiv) ins Bild `(A ⊗ Ŵ_c + B^E)/B^E`, dessen Dimension `3 ŵ_c − dim(B^E ∩ (A ⊗ Ŵ_c)) ≤ 3 ŵ_c − β_c` ist (wegen `B_c ⊆ B^E ∩ (A ⊗ Ŵ_c)`).
- **[H] Rechtsdirektheit `w_c ≤ β_c`:** Nimmt man eine reine Basis `{P_j ⊗ x_j}_{j=1}^{β_c}` von `B_c`, so liefert jedes `P ⊗ w = Σ c_j P_j ⊗ x_j` nach Anwendung eines Funktionals `φ ∈ A*` mit `φ(P) = 1` die Beziehung `w ∈ span(x_j)`. Also `w_c ≤ β_c`. Bei Gleichheit `w_c = β_c` sind die `x_j` linear unabhängig; für jedes `P ⊗ w ∈ B_c` muss dann für `c_j ≠ 0` notwendig `P_j = P` gelten (sonst `ψ ∈ A*` mit `ψ(P) = 0, ψ(P_j) = 1`). Somit steht `Σ_P W_{c,P}` direkt.
- **[N]/[H] Tafel und Schluss (3):** Alle 12 Zeilen von (2) stimmen (`3m − β = m + 1 + π′`):
  - `m = 13`: Minima `(8,8,8), (7,8,8), (8,7,7), (7,7,7)`, Summe überall `β + 1` (sofortiger Ausschluss ohne `ℰ`).
  - `m = 14`: alle `rhs_c − 3(δ_c − 1)` sind gerade `(16, 17, 14) → (16, 14, ...)`, Minima unverändert, Summe `β − 1`.
  - `m = 15`: alle `rhs_c − 3(δ_c − 1)` sind ungerade (`17` oder `15`), Minima `(9,9,9), (8,9,9), (9,8,8), (8,8,8)`, Summe überall `β`. Der Schlupf je Farbe beträgt `1`. Sinkt `w_c` oder `ŵ_c − w_c` um `1`, verliert `3 ŵ_c − β_c` mindestens `3`, Widerspruch. Also zwingend `w_c = β_c` und `ŵ_c = w_c + δ_c − 1` für alle drei Farben.

**Präzisierung:** In der einleitenden **Tafel** (Zeile 12) steht der Tippfehler `3 hat w_c−β_c` (fehlender Backslash für `\hat w_c`) und „die Dimension des ganzen Farbrechtsraums“ — gemeint ist `Ŵ_c` (der rechte Trägerspann von `D_c`), nicht `W_c`. Im Haupttext §2 sind (SKl), (2) und (3) korrekt.

### (c) §3: Keilform (4), Ebenenargument (5) und die drei verbleibenden Fälle

**Urteil: trägt mit Präzisierung.**

- **[H] Gewichtete Keilbedingung und (4):** Für `(λ_0, λ_1, λ_2) = (1 + z, z(1 + z), z)` gilt `Σ 1/λ_c = (z + 1 + 1 + z)/(z(1+z)) = 0`; die `ε_c = 1/λ_c` sind paarweise verschieden und über `𝔽₂` linear unabhängig. Aus `u = 0` und Lemma D folgt `k_H = 12`, also Surjektivität von `ℰ : X → A_F ⊗ M` über `F`. Bei `θ = 1` schneidet eine einzige Paritätsform `Σ τ_c = 0` den Raum `V` aus `∏ D_c` aus. Eine einfarbige Komponente mit `τ_c = 0` liegt allein in `V`, ist also rein (in `B_c`); daher faktorisiert `τ_c` über `D_c/B_c`, und `ℓ_c ∧ ℰ(ρ_c)` verschwindet auf `ker τ_c`. Jede der drei Farben hat eine Kollisionsklasse außerhalb `B_c`, also `τ_c ≠ 0`. Gleichzeitiges Realisieren zweier Paritätseinsen ergibt `λ_0 σ_0 = λ_1 σ_1 = λ_2 σ_2 =: σ`, also (4).
- **[H] `σ ≠ 0` und Lage in `L`:** Für jede aktive einfache Komponente (`τ_c = 1`) gilt `R ∧ σ = 0`. Die drei Kollisionspaare enthalten drei verschiedene Punkte. Entweder sie sind nicht kollinear (`σ = 0`), oder sie liegen in einer eindeutigen binären Ebene `L = ker f`. Dann liegt `σ` in `∩_{R ∈ L} ker(R ∧ −) = Λ²L_F ⊗ M`, also `σ = (P ∧ Q) ⊗ γ` mit `γ ≠ 0`. Alle aktiven Produkte haben alle linken Werte in `L` (bei `Ω` als Summe zweier `L`-Punkte, bei `Y` gleich) und alle `ℰ`-Bilder ihrer Rechten in `L_F ⊗ M` (aus `ℓ ∧ ℰ(ρ) ∈ Λ²L_F ⊗ M` für ungerade Komponenten, aus Ausrichtung für gerade, und per Addition für die unsichtbare `Y`-Rechte).
- **[H] Ebenenargument (5):** Mit `M_f = (f ⊗ id)ℰ(X)` (`h = dim₂ M_f`) bildet der binäre Kreuzwert `Φ((p, q) ⊗ (x, y)) = q ⊗ (f ⊗ id)ℰ(x)` den Unterraum `τ(E)` surjektiv auf `A ⊗ M_f` ab, jedes ausgerichtete `Ω` nach `f(p)ℰ(y) ∈ ℰ(X)`, jedes ausgerichtete `Y` nach `0` (`q = 0`) oder `f(P)ℰ(x) ∈ ℰ(X)` (bei `p = 0` ist `ℰ(x) = ℰ(y) + ℰ(x+y)` parallel zu `P = q`), und jedes nichtausgerichtete Produkt nach `0`. Also `A ⊗ M_f ⊆ ℰ(X)`. Umgekehrt bildet `Ψ((p, q) ⊗ (x, y)) = f(q)x` den Raum `τ(E)` surjektiv auf `X` ab, tötet alle nichtausgerichteten Produkte und liefert auf ausgerichteten Produkten nur Linearkombinationen sichtbarer Rechter an Punkten außerhalb `L` (die bei `σ ≠ 0` sogar rein sind). Wegen `ℰ(r) = P ⊗ (f ⊗ id)ℰ(r)` für `f(P) = 1` folgt `ℰ(X) ⊆ A ⊗ M_f`, also (5): `ℰ(X) = A ⊗ M_f`, `3h = m − dim₂ ker ℰ`, `dim_F(F M_f) = 4`.
- **[H] Die drei verbleibenden Fälle:** Aus `4 ≤ h ≤ ⌊m/3⌋` bleibt nur `h = 4` (`m = 13, 14, 15`) oder `h = 5` (`m = 15, K = 0`). Wäre `σ ≠ 0` und `h = 4`, so wäre eine `𝔽₂`-Basis von `M_f` eine `F`-Basis von `M`. Aus einer Kollisionskomponente bei `P ∈ L ∖ 0` folgt `P ∧ ℰ(ρ_c) = ε_c(P ∧ Q) ⊗ γ ∈ Λ²L_F ⊗ M`, also `γ_c = ε_c γ ∈ M_f`. Zwei verschiedene `F`-proportionale Nichtnullvektoren können in der `𝔽₂`-Spanne einer `F`-Basis nicht liegen (der eindeutige Proportionalitätsfaktor müsste in `𝔽₂^× = {1}` liegen). Somit bleiben genau die drei genannten Fälle.

**Präzisierung:** Die Begründung in Zeile 96 („verschwindet auch der gewichtete Keil (Einzelfarbvektor in V)“) gilt genau genommen für *einfache* Tensoren (und damit auf dem ganzen von einfachen Tensoren erzeugten `ker τ_c ⊆ D_c`); das passt für `τ_c`. Bei der Gegenrichtung `Ψ(R) = X` in (5) sollte kurz angemerkt werden, dass auch bei `Y` mit `p = 0, q ∉ L` der Wert `x = y + (x + y)` Summe der beiden sichtbaren äußeren Rechten ist (wie im Text bereits summarisch erwähnt).

### (d) §4: Normalenpreise (6) und (7), Satz Kt (8), Kollinearität und Punktpreis (9)

**Urteil: trägt.**

- **[H] (6) und (7):** Bei `σ = 0` ist `N = M_f` ein binärer Raum der Dimension `h ∈ {4, 5}`, und `U_c = (id ⊗ ℰ)(D_c)` wird von Tensoren `R² ⊗ α` (`R² = R ⊗ R ∈ S`, `α ∈ N`) erzeugt (auch bei `h = 5`, da `(ℓ_c ⊗ M) ∩ (A ⊗ N) = ℓ_c ⊗ N`). Die sieben `R²` spannen `S` (Dimension 6) mit einziger Relation `Σ R² = 0`, also `u_c = Σ_R dim M_{c,R} − s_c`. Die Kreuzkeilabbildung `NW_c(b) = (ℓ_{c′} ∧ ℓ_c) ⊗ α` bildet `τ(E)` surjektiv auf `Λ²A ⊗ N` (Dimension `3h`) ab, tötet alle `Y` (auch bei `ℓ_c = 0`, da `ℰ(x) = P ⊗ (α_1 + α_2)` parallel zu `q = P`) und schickt jedes `Ω` in `ℓ_c^⊥ ⊗ M_{c,ℓ_c}`. Mit Komplementen zu `I_c = ∩_R M_{c,R}` folgt `3h ≤ 3s_c + 2 Σ_R (dim M_{c,R} − s_c) = 3s_c + 2(u_c − 6s_c) = 2u_c − 9s_c` (6). Eine volle Kollision (`α ≠ 0`) legt `S ⊗ ⟨α⟩` (Dimension 6) in `U_c`; der Quotient nach `α` ergibt `3(h − 1) ≤ 2(u_c − 6)`, also (7) (`11` für `h = 4`, `12` für `h = 5`).
- **[H]/[N] Ausschluss voller Kollisionen:** Für `h = 5` (`m = 15, K = 0`) ist jede Kollision voll, `36 > 30` (sogar `12 + 12 + 8 = 32 > 30`). Für `h = 4` (`m = 14, 15`) erhöht eine volle Farbe `c` die Schranke `β_c ≥ 11 − δ_c` um `2` (`m = 14`, Gesamtschlupf `1`) bzw. `1` (`m = 15`, Schlupf `0`) über das Minimum aus §2. Also haben alle drei Kollisionen `α = 0`.
- **[H] Satz Kt (8):** `V` hat Kodimension `θ` in `V̂ = ∏ D_c`, also verliert der Schnitt mit `(A ⊗ T)³` höchstens `θ` Dimensionen: `Σ dim(D_c ∩ (A ⊗ T)) ≤ f(T) + θ`. Drei Null-Kollisionen liefern je zwei unabhängige einfache Tensoren `P_c ⊗ w_{P_c}, Q_c ⊗ w_{Q_c} ∈ D_c ∩ (A ⊗ K)`, also Summe `≥ 6`. Für `m = 13, 14` liefert (S) `f(K) + 1 ≤ 2` bzw. `4 < 6`. Bei `m = 15` (`dim K = 3`) gilt Gleichheit: `f(K) = 5` und `dim(D_c ∩ (A ⊗ K)) = 2` für alle `c`.
- **[H] Kollinearität und Unabhängigkeit von `k_0, k_1, k_2`:** In einer zweidimensionalen Fläche `D_c ∩ (A ⊗ K) = ⟨P ⊗ w_P, Q ⊗ w_Q⟩` muss ein weiterer Nichtnullterm `R ⊗ w_R` (`R ∉ {P, Q}`) gleich `P ⊗ w_P + Q ⊗ w_Q` sein. Für unabhängige `P, Q` ist das genau dann ein einfacher Tensor, wenn `w_P = w_Q =: k_c ≠ 0` und `R = P + Q`. Damit ist `D_c ∩ (A ⊗ K) = ⟨P, Q⟩ ⊗ ⟨k_c⟩`. Nochmalige Anwendung von (8) auf `T = span(k_0, k_1, k_2)` gibt `6 ≤ f(T) + 1 ≤ 2 dim T`, also `dim T = 3`: die `k_c` sind linear unabhängig.
- **[H] Direktheit von `U_0 ⊕ U_1 ⊕ U_2 = S ⊗ N` und Punktpreis (9):** Die Identität `p² + q² + (p + q)² = p ⊗ q + q ⊗ p` identifiziert `Λ²A` mit dem diagonalfreien Unterraum `W ⊂ S` (Dimension 3). Aus dem vollen Normalenspann folgt `W ⊗ N ⊆ Σ U_c`. Auf dem Quotienten `S/W ≅ A` (`R² ↦ R`) würde eine verschwindende Linearform `T : N → A*` für jedes `Ω` erfüllen `⟨Tα, p⟩ = ⟨Tα, q⟩ = 0`, also `n(p, q) ∧ Tα = 0`; wegen vollem Normalenspann ist `T = 0`. Somit `Σ U_c = S ⊗ N` (Dimension 24). Da `Σ dim U_c = Σ (dim D_c − 2) = 30 − 6 = 24`, ist die Summe direkt.
- **[H] Injektivität für (9):** Bei festem `p` führt `Σ_{q ≠ 0, p} n(p, q) ⊗ α_q = 0` über die Identifikation `Λ²A ≅ W` zu `p² ⊗ (Σ α_q) + Σ q² ⊗ α_q + Σ (p+q)² ⊗ α_q = 0` in `U_0 ⊕ U_1 ⊕ U_2`. Der mittlere Summand verschwindet separat; es fehlt `p`, also sind die sechs übrigen `q²` unabhängig und alle `α_q = 0`. Summiert über die 7 Punkte `p` folgt `O = Σ dim Z_{p,q} ≤ 2 Σ_p dim M_{0,p} = 2(u_0 + s_0)` und symmetrisch `O ≤ 2 min_c(u_c + s_c)`. Bei `Σ u_c = 24` und (6) ist das `≤ 16`: sind alle `s_c = 0`, gilt `min u_c ≤ 8`; ist etwa `s_0 ≥ 1`, erzwingt `12 ≤ 2u_0 − 9s_0` schon `u_0 ≥ 11` (höchstens eine solche Farbe, sonst `u_2 ≤ 2 < 6`), also `min(u_1, u_2) ≤ 6`. Schließlich ist `α` auf den `Ω`-Rechten an jeder festen linken Matrix `(p, q)` injektiv (`α = 0 ⇒ x ∈ ⟨k_0⟩, y ∈ ⟨k_1⟩, x+y ∈ ⟨k_2⟩ ⇒ x = y = 0`), also `O ≥ |Ω| = 17 > 16`.

*Kleine Klarstellung:* In (9) laufen die `Z_{p,q}` über die **42 geordneten Paare** `(p, q)` mit `p, q ≠ 0, p ≠ q`; genau deshalb landen `(p, q)` und `(p, p+q)` in verschiedenen `q²`-Summanden des mittleren Terms.

### (e) §5: verdrehter Zweig, Affinität (10), α = 0 und neun Slots

**Urteil: trägt.**

- **[H] Affinität (Lemma H) und (10):** Bei `m = 15, h = 5, σ ≠ 0, K = 0` ist `ℰ : X → A ⊗ M_f` eine binäre Bijektion. Die Abbildung `(w_R)_{R ≠ 0} ↦ Σ R ⊗ w_R` auf `A ⊗ X` ist surjektiv mit Kern der Dimension `4 dim X`; die affinen Abbildungen `w_R = J(R) + k_*` liegen darin (wegen `Σ R = 0` und `Σ R² = 0`) und sind auf den sieben Punkten injektiv, erschöpfen also den Kern. An den vier äußeren Punkten `s ∉ L` gilt `w_s = s ⊗ α_s` und `Σ_{s ∉ L} w_s = 0` (da `Σ_{s ∉ L} s = 0` und `4k_* = 0`); die einzige Relation der vier Punkte ist ihre Summe, also `α_s = α`. Differenzen äußerer Punkte erzeugen `L`, sodass `w_R − R ⊗ α` auf `L ∖ 0` konstant gleich `b` ist. Reinheit und Ausrichtung an `R_c` erzwingen `b = R_c ⊗ γ_c`; die Keilbedingung an einem Endpunkt `P ∈ L ∖ {0, R_c}` liefert `(P ∧ R_c) ⊗ γ_c = (P ∧ Q) ⊗ ε_c γ`, also `γ_c = ε_c γ ∈ M_f` (10).
- **[H] `α = 0`:** Wäre `α ≠ 0`, wären die vier äußeren reinen Tensoren `s ⊗ (s ⊗ α) ∈ B_c` linear unabhängig (vier verschiedene Punkte `s`), während ihre Rechten `s ⊗ α` die nichttriviale Summe `0` erfüllen — gegen `w_c = β_c` (3). Damit `α = 0`, vier äußere Vertreter null, `w_{R_c} = w_P = w_Q = k_c = R_c ⊗ γ_c ∈ W_{c, R_c}`.
- **[H] Binäre Unabhängigkeit der `k_c`:** Aus `ε_0 + ε_1 + ε_2 = 0` und `ε_c ∈ F^×` paarweise verschieden liegen `γ_0, γ_1, γ_2` als die drei Nichtnullpunkte in einer binären Ebene `Γ ⊂ M_f`. Mit `R_0, R_1, R_2` als den drei Nichtnullpunkten von `L` ergibt die Zerlegung in der Basis `(γ_0, γ_1)` sofort die Paar- und Dreierunabhängigkeit (`k_0 + k_1 + k_2 = (R_0 + R_2) ⊗ γ_0 + (R_1 + R_2) ⊗ γ_1 ≠ 0`, da `R_0, R_1, R_2` nicht alle gleich sind).
- **[H] Zulässige lokale Labels:** Die Kollisionsklasse `[P ⊗ k_c]` ist an keinem `S ∉ {P, Q}` einfach: Aus `S ⊗ v + P ⊗ k_c ∈ B_c = ⊕_T T ⊗ W_{c,T}` folgt erst `v ∈ W_c` (`S ≠ P`), dann durch Projektion auf die `k_c`-Basisrichtung in `W_{c, R_c}` (direkt nach (3)) `λS + P ∈ ⟨R_c⟩`, also `S ∈ {P, P + R_c} = {P, Q}`. Bei `δ_c = 2` liegt die native Richtung `z_c ∈ Ŵ_c ∖ W_c` in `L ⊗ M_f` und ist modulo `A ⊗ W_c` nur am Punkt `R_c` einfach; auch die Mischklasse kann an `R_c` nicht einfach sein (sonst wäre die Kollisionsklasse an `R_c` einfach). Damit höchstens ein Nichtnulllabel je `(c, R)`, alle von Parität 1; innere `Ω` haben genau zwei oder null aktive Farben.

### (f) §6: Satz O und die Schranke κ_out ≤ i + 2 Σ_c dim T_c

**Urteil: trägt.**

- **[H] (11):** Die Kontraktion `a ∧_f b = f(a)b + f(b)a` induziert `Λ²A → L` mit Kern `Λ²L`. Auf `N_0(b) = q ⊗ x` schickt sie `τ(E)` surjektiv auf `L ⊗ M_f` (Dimension `2h`), tötet alle inneren Produkte, alle Paarprodukte und alle äußeren `Y` (da ausgerichtet), und liefert auf einem äußeren (inaktiven) `Ω` mit innerem Punkt `R` und Farbe `c` den Wert `R ⊗ α = ℰ(ρ_c)` mit `ρ_c ∈ W_{c,R}`. Somit `i = Σ_{c, R ∈ L} dim W_{c,R} ≥ 2h = 10`. Zusammen mit `o ≥ m = 15` (§3) fällt `π′ = 5` (`β = 24 < 25`) sofort.
- **[H] Injektivität in `T_c`:** `T_c` ist kanonisch `X_d^{out} ∩ X_e^{out}` (für `{c, d, e} = {0, 1, 2}`). Für eine Relation `λ ∈ ker(𝔽_2^{Ω_{c,R}} → W_{c,R})` gilt `u_d(λ) + u_e(λ) = Σ λ_b(x(b) + y(b)) = Σ λ_b z(b) = 0`, also `v(λ) := u_d(λ) = u_e(λ) ∈ T_c`. Ist `v(λ) = 0`, so verschwinden nach Direktheit (3) alle gruppierten `x_s(λ) ∈ W_{d,s}` und `y_t(λ) ∈ W_{e,t}` einzeln. Da `s = ℓ_d(b)` den zweiten äußeren Punkt `s + R = ℓ_e(b)` und damit die ganze linke Matrix festlegt, verschwindet die Kombination in `R` je linker Matrix, also `λ = 0`. Daher `|Ω_{c,R}| ≤ dim W_{c,R} + dim T_{c,R}`.
- **[H] Trivialer Gesamtschnitt `⋂_R T_{c,R} = 0`:** Ein gemeinsames `v ∈ T_{c,R} ∩ T_{c,R′}` (`R ≠ R′`) erzwingt nach (3) dieselben gruppierten äußeren Rechten `x_s, y_t`. Damit `z_R(s) = x_s + y_{s+R} ∈ W_{c,R}` und `z_{R′}(s) = x_s + y_{s+R′} ∈ W_{c,R′}`. Translation um `a = R + R′` zerlegt die vier äußeren Punkte in zwei Paare; mit je einem Vertreter `s_1, s_2` durchlaufen `{s_1 + R, s_1 + R′, s_2 + R, s_2 + R′}` alle vier äußeren Punkte genau einmal, also `Σ_{j=1}^2 (z_R(s_j) + z_{R′}(s_j)) = Σ_{t ∉ L} y_t = v ∈ W_{c,R} + W_{c,R′}`. Läge `v` in allen drei `T_{c,R}`, so läge es in allen drei paarweisen Summen der nach (3) direkten Summe `⨁_{R ∈ L ∖ 0} W_{c,R}`, also `v = 0`.
- **[H] Kodimensionsschranke und `e = 0, 1, 2`:** Aus `T_{c,R_0} ∩ T_{c,R_1} ∩ T_{c,R_2} = 0` folgt `dim T_c ≤ Σ codim(T_{c,R}) = 3 dim T_c − Σ dim T_{c,R}`, also `Σ dim T_{c,R} ≤ 2 dim T_c` und summiert (O). Die `T_c` schneiden sich im äußeren Relationsraum (Dimension `e = o − 15`) paarweise trivial; für `e = 0, 1, 2` folgt tatsächlich `Σ dim T_c ≤ 0, 1, 3` (bei `e = 2`: entweder eine ganze Ebene oder höchstens drei verschiedene Geraden).

### (g) §7: Satz L, Vollständigkeit der Aufzählung und Tafel

**Urteil: trägt.**

- **[H] Formales Modell und die drei Relationsbedingungen:** Im formalen Summenraum `F_I = ⊕_{c, R ∈ L ∖ 0} W_{c,R}` (Dimension `i`) hat der Kern `H` der Summation nach `L ⊗ M_f` die Dimension `t = i − 10 ≤ 2`. Für jedes `l ∈ H ∖ {0}` gilt:
  1. mindestens 3 nichtnullige Slotkomponenten (1 unmöglich, da jeder Slot in `L ⊗ M_f` injektiv; 2 in derselben Farbe gegen (3), in verschiedenen Farben gegen `f₁ ≤ 1`);
  2. mindestens 2 beteiligte Farben (gegen (3));
  3. `l ∉ span(k̂_0, k̂_1, k̂_2)` (sonst nichttriviale binäre Abhängigkeit unter `k_0, k_1, k_2`, gegen §5).
- **[H] Bedingung (L) und Kapazität (einschließlich inaktiver innerer Ω):** An jeder der sechs Permutationen `f = (p_0, p_1, p_2)` von `L ∖ {0} = {1, 2, 3}` (Symmetrie `GL₂(𝔽₂) ≅ S₃` normiert die drei verschiedenen `R_c` auf `(1, 2, 3)`) liegt ein aktives `Ω` mit Label `a` genau dann in `R`, wenn `a + Σ b_j l_j ∈ ⊕_c W_{c, p_c}` für ein `b ∈ 𝔽₂^t`. Für die Summe aus aktiven und inaktiven Basis-`Ω` an `f` liefert der Rang-Nullitäts-Satz auf die Labelabbildung tatsächlich die Obergrenze `min(2, Zahl realisierbarer Nichtnulllabels) + dim(H ∩ ⊕_c W_{c, p_c})` (da die erlaubten lokalen Labels in jeder Farbe höchstens eindimensional sind und in der geraden Paritätsebene liegen; für `a = 0` bestimmt `H ∩ ⊕_c W_{c, p_c}` den Tensor in `R` eindeutig).
- **[H] Vollständigkeit der `𝔽₂³`-Relaxation und der DP:** In den sechs Hauptfällen `(π′, t) ∈ {(2,0),(2,1),(2,2),(3,0),(3,1),(4,0)}` gilt stets `t + |singletons| ≤ 2`. In jedem Slot `(c, p)` spannen die beteiligten Vektoren (`l_1, …, l_t`, die nativen Lifts `z_d`, und für `p = R_c` zusätzlich `k_c ≠ 0`) daher höchstens 3 Dimensionen, sodass sie nach Wahl einer lokalen Einbettung in `𝔽₂³` (mit `k_c ↦ 1`) vollständig durch `values ∈ range(8)^(t+|singletons|)` abgedeckt werden. Die slotsweise Maske prüft `x == ls[b]` auf allen nichtfreien Slots; ein Lift `z_d` darf frei auf allen neun Slots liegen (eine eventuelle Lift-Mehrdeutigkeit liegt in `H` und ist über `Σ b_j l_j` erfasst). Da die neun Slotwahlen im direkten Summenraum `F_I` unabhängig sind und alle Endbedingungen nur von `(a, s, cs, g)` abhängen (wobei `s, cs, g` alle `2^t − 1` Nichtnullvektoren von `H` überwachen), verliert das Zusammenführen gleicher Zustände nichts.
- **[N] Tafel:** Alle sechs Summen aus Satz O und Satz L sind `≤ 16 < 17 = |Ω|` (`16, 15, 16, 13, 14, 13`). Die Übergangszahlen `9, 637, 352228, 38, 6897, 549` (Summe `360.358`) und `24.701` Endzustände bei `(2, 2)` wurden reproduziert.

### (h) Kodierung: Prüfung von `check.py` und Wiederholung der Gegenproben

**Urteil: trägt mit Präzisierung.**

- **[N] Reproduktion:** `PYTHONSAFEPATH=1 sh run.sh` in `erkundung/char2-allgemein/chatgpt-f2-x-drei-satz/` läuft mit Exitcode 0 (ca. 2,1 s in dieser VM), `diff -u ref/check.txt` ist leer (byteweise identisch).
- **[H]/[N] Code-Durchsicht von `check.py`:**
  - `arithmetic()` (Zeilen 39–57): Prüft genau die Tafel von §2 für `m = 13, 14, 15`, `π′ = 2…5`, die Überschreitung bei einer vollen Farbe (`≥ 11 − δ_c`) für `m = 14, 15` und den Schlupf `≤ 1` (Zeile 56: `2*lo[c] + 3*(d-1) - 3 < rhs[c]`) für `m = 15`.
  - `affine()` (Zeilen 60–73): Prüft alle `8⁴ = 4096` affinen Karten `A → A` für `P = 1, Q = 2, R_c = 3` und bestätigt die Formel (10) je `γ`-Bit (`[(0, 2), (1, 2)]`).
  - `local_dp()` (Zeilen 100–123): Die Schlüsselgenerierung `keys(singletons)` erzeugt `9, 11, 14` aktive Schlüssel für `π′ = 2, 3, 4`. In Zeile 114 ist `lab[c] == 1` und `lab[c] == 2` disjunkt (da `lab[c] == 2` nur bei `ps[c] == R[c]` entsteht, `lab[c] == 1` nur bei `ps[c] != R[c]`); für einen nichtfreien Slot `(c, p)` mit `lab[c] == 2` ist `p != R[c]`, also `k = 0`, und `zs[c]` geht korrekt ein. In Zeile 117 prüft `l not in (0, k)` genau, ob der Vektor in diesem Slot außerhalb von `span(k̂_0, k̂_1, k̂_2)` liegt (`k = 1` bei `p = R[c]`, sonst `k = 0`). Für `t = 0` ist `ls[1:]` leer und `g == 0 == (1 << 0) - 1`.
  - `exact_one_dim()` und `counterprobes()` (Zeilen 125–178): `462` gültige 1D-Relationen (Maximum `2`), plus Zeuge `273 = 2⁰ + 2⁴ + 2⁸` (`k̂_0 + k̂_1 + k̂_2`, gibt `4`: inaktives `Ω` auf `(1, 2, 3)`, je ein aktives `Ω` auf `(1, 3, 2)`, `(3, 2, 1)`, `(2, 1, 3)`). Die Positivkontrolle in Breite 3 hat 15 unabhängige Produkte und enthält alle 9 `τ`-Vektoren.
  - Was `check.py` *nicht* prüft (und §7 auch nicht behauptet): Die Herleitungen aus §§3, 4 und 6 sind reine Handbeweise ohne eigenen Programmtest.
- **[N] Eigene Gegenproben (ohne DP):**
  - Unabhängige direkte Auswertung aller `462` gültigen 1D-Relationen für `π′ = 2, t = 1` stimmt in jedem einzelnen Fall mit `check.exact_one_dim` überein; der Zeuge `273` scheitert korrekt an Bedingung 3.
  - Konstruktive Zeugen (direkt ausgewertet, ohne DP) belegen die Schärfe aller fünf nichttrivialen Obergrenzen in der Tafel:
    - `(π′ = 2, t = 1)` → `2`: `l = (0,1):1, (1,2):1, (2,3):2`.
    - `(π′ = 2, t = 2)` → `4`: sogar eindimensional mit `l_1 = k̂_1 + k̂_2 + e_{(2,2)}`, `l_2 = k̂_0 + k̂_1 + e_{(2,1)} + e_{(2,2)}` (je ein aktives `Ω` auf `(1,3,2), (2,3,1), (3,1,2), (3,2,1)`).
    - `(π′ = 3, t = 0)` → `1`: `z_0 = k̂_1`.
    - `(π′ = 3, t = 1)` → `3`: `l = (0,1):2, (1,2):1, (2,3):1`, `z_0 = k̂_1` (`z_rk = 1` bei `(1,2,3)`, `act = 2` bei `(1,3,2)`).
    - `(π′ = 4, t = 0)` → `3`: `z_1 = z_2 = k̂_0` (`act = 1` auf `(1,2,3), (3,2,1), (2,1,3)`).
  - Stichprobenartige direkte Auswertung von 3.000 zufälligen 3D-Slot-Instanzen für `(2, 2)`, `(3, 1)` und `(4, 0)` ergab keine Überschreitung der DP-Obergrenzen.

*Präzisierung:* In `check.py` Zeile 133 ist die Variable `selected` ungenutzt (harmlos). Bei `(π′ = 4, t = 0)` ist `range(8)` für Slots mit `p ≠ R_c` leicht redundant (`range(4)` würde genügen, für `p = R_c` ist `range(8)` nötig); die Aussage bleibt exakt.

---

## Teil 2: Was sich ergibt

1. **Vermutet (Schärfung von SKl am Rand `m = 15, π′ = 3, Q = R`, §8.1):** Im offenen Beispiel `δ = (2, 1, 1), a = (1, 2, 2), β = (6, 10, 10)` hat Farbe 0 bei `a_0 = 1` (ein fehlendes Paket-`Y`; die beiden Einzel-`Y` sind sichtbar am gemeinsamen Punkt `Q = R`) und `w_0 = 6, ŵ_0 = 8` (keine Kollision zwischen verschiedenen Punkten in Farbe 0, also `δ_0` statt `δ_0 − 1`) bereits in der groben Ungleichung `3 ŵ_0 − β_0 = 18 = 3m − β − a_0` keinerlei Schlupf. Die exakte erste Zeile von `(SKl)` mit `r_0^{vis}` und dem echten Schnitt `B^E ∩ (A ⊗ Ŵ_0)` könnte hier (und analog bei den übrigen Farben mit `β_c = 10`) schon eine direkte Unverträglichkeit liefern.
2. **Vermutet (geometrische Bindung `W_{c,R} ⊆ R ⊗ M_f` in Satz L):** §7 und `check.py` relaxieren alle neun Slots frei auf `𝔽₂³` und nutzen die bereits aus §5 folgende Bindung `W_{c,R} ⊆ R ⊗ M_f` (sowie `k_c ∈ R_c ⊗ M_f`) gar nicht. Falls für spätere Restzweige (oder für eine kleinere Lean-Formalisierung des `(2, 2)`-Falls mit 24.701 DP-Zuständen) eine niedrigere Schranke als `4` bzw. `16` gebraucht wird, dürfte diese Ausrichtungsbindung der naheliegendste Hebel sein.
3. **Vermutet (Bausteine für `θ ≥ 2`, §8.3):** Da weder `SKl` (§2) noch `O` (§6) an `θ = 1` oder `m = 15` hängen, könnten beide zusammen mit einem zweidimensionalen Keilraum (`T = 𝔽₂²`, etwa bei `π′ = 4, (0, 1, 1)`) daraufhin untersucht werden, ob zwei unabhängige Keilrichtungen entweder eine gemeinsame Ebene erzwingen oder in den Normalen einen zu (9) analogen Punktpreis erzeugen.

---

## Verbrauch

Ein Agent, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.
