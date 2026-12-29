Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Teile VI und VII

- Auftrag: [auftrag-antigravity-gegenlesung-x-drei-sechs-sieben.md](auftrag-antigravity-gegenlesung-x-drei-sechs-sieben.md)
- Gegenstand: [chatgpt-f2-x-drei-sechs.md](chatgpt-f2-x-drei-sechs.md) (im Folgenden **VI**) mit Prüferordner `chatgpt-f2-x-drei-sechs/`, und [chatgpt-f2-x-drei-sieben.md](chatgpt-f2-x-drei-sieben.md) (im Folgenden **VII**) mit Prüferordner `chatgpt-f2-x-drei-sieben/`.
- Lesestand: `main` bei `a7f28ef` (Merge #2204).
- Nachschlagequellen: [opus-gegenlesung-x-drei-fuenf.md](opus-gegenlesung-x-drei-fuenf.md) und [opus-theta-zwei-allgemein.md](../moonshots/claude/opus-theta-zwei-allgemein.md).

## Teil 1: Urteil

### Übersicht

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | VI §2: Satz PH und Satz NKern (einschl. P + Q = P₁ + P₂) | trägt mit Präzisierung |
| (b) | VI §3: a gegen f_B, h ≤ 6, c ≥ n + r_F, Satz NK6 mit Tafel | trägt mit Präzisierung |
| (c) | VI §4: VP mit gewählter Paarhülle, χ = 2ρ′ und (VP6) | trägt mit Präzisierung |
| (d) | VI §5: Normalformen bei h = 5 (§5.1) und gemeinsamer dualer Abschluss (§5.2) | trägt |
| (e) | VII §2: SP7, (Q7), (N7) und reine Gegenmodelle | trägt mit Präzisierung |
| (f) | VII §3.1: Satz FS (Frobenius-Sättigung) | trägt mit Präzisierung |
| (g) | VII §3.2–3.3: IP7, statische Keilspalten und UQ7 | trägt mit Präzisierung |
| (h) | VII §4: P2 (162 Lagen) und Gesamtschluss für h = 6 | trägt mit Präzisierung |
| (i) | VII §5: neue Fünferkerne, Tafel und §5.1 | trägt mit Präzisierung |
| (j) | Prüferordner beider Teile (`run.sh`, Referenzen, Gegenproben) | geprüft |

Keiner der Punkte (a)–(i) bricht. Die Gesamtaussage „unter den ausgewiesenen Rahmenbedingungen von Teil VI und den übernommenen Sätzen bleibt h = 5, n = 1“ trägt. Die Präzisierungen betreffen implizite Zwischenschritte, kleine Bezeichnungsungenauigkeiten und eine Differenz zwischen Tabellenangabe und Hilfsskriptausgabe.

---

### (a) VI §2: Satz PH und Satz NKern — trägt mit Präzisierung

**Satz PH.**
- Mit der Volumenformidentifikation Λ²A ≅ A\* ist `T = Ann V_U` tatsächlich der Raum der Karten `Z: N → A` mit `Z(M_P) ⊂ ⟨P⟩` für alle `P`. Aus `S_U ⊂ ker(A ⊗ U → Λ²A ⊗ N)` folgt `b_U ≤ 3u_U − v = 3u_U − 3h + l`.
- *Erste Schranke (`ell ≥ 2l`):* Die Basis `μ₁, …, μ_h` aus `∪_P M_P` existiert wegen `N = Σ_P M_P`. Auf den `l` Informationskoordinaten liefert `{a × Z_j : a ∈ A}` den Zweierraum `P_j^⊥` in Block `j` und null in den übrigen Blöcken; jedes `a × Z_j` liegt in `L`, weil `P · (a × Z_j(μ)) = 0` für `Z_j(μ) ∈ ⟨P⟩`. Daraus `ell ≥ 2l` und `b_U ≤ 2u_U − ⌈(3h − u_U)/2⌉` (äquivalent zu `3u_U − 3h + ⌊(3h − u_U)/2⌋` in der Tafel).
- *Zweite Schranke (`d_n^U ≥ #{j : n(P_j) = 0}`, `D_N^U ≥ 3l`):* Wegen `f(P)² = f(P)` über `F₂` ist `q_j(P) = (1 + n(P))f_j(P)` homogen vom Grad 2 und null für `n(P) = 1`; eine zugehörige Bilinearform lässt sich direkt als `Q_j(u, v) = f_j(u)f_j(v) + n(u)f_j(v)` angeben. Die Funktionale `P ⊗ μ ↦ Q_j(P, Z_j(μ))` verschwinden auf `W_n^U` und liefern an `P_i ⊗ μ_i` die Einheitsmatrix (`δ_{ij}`). Das gilt auch bei wiederholten Punkten `P_j = P_k`. Summation über alle sieben `n ≠ 0` ergibt `D_N^U ≥ 3l`.

**Satz NKern.**
- Aus `3l ≤ D_N^U ≤ D_N ≤ 6` folgt `l ≤ 2`.
- Gibt es drei verschiedene Trägerpunkte `P₁, P₂, P₃` mit `Z(μ_i) = P_i` (`μ_i ∈ M_{P_i}`), so ist der Rang von `{(f(P_k))_{k : n(P_k)=0} : f ∈ A\*}` gleich `dim span{P_k : n(P_k) = 0}`. Über alle sieben `n` summiert sich `#{k : n(P_k) = 0}` zu 9; genau eine Normale trifft alle drei genau dann, wenn sie kollinear sind (`P₁ + P₂ + P₃ = 0`), dort fällt der Rang von 3 auf 2. Daher `D_N^U ≥ 8 > 6`.
- Bei zwei verschiedenen Trägerpunkten `P, Q` können `P` und `Q` nicht zusammen mit `P + Q` als Trägerpunkte auftreten; Projektion auf `⟨P⟩` und `⟨Q⟩` liefert zwei Rang-eins-Karten in `T`.
- Mit `d_n ≤ n(P₁) + n(P₂)`: Eine Rang-eins-Karte `P ⊗ ζ ≠ 0` in `T` hat `ζ|_{M_P} ≠ 0` und erzwingt `d_n ≥ 1` für alle drei `n` mit `n(P) = 0`, also `P₁ ≠ P₂` und `P ∉ ⟨P₁, P₂⟩`. Bei `l = 2` schließen `i_n ≤ 1` für die Ebene `⟨P, P₁⟩` denselben Punkt und die Verschwindung auf allen `M_R` dieselbe Koeffizientenform aus. Auf `n` mit `ker n = ⟨P, Q⟩` sind die beiden Beiträge unabhängig (`d_n ≥ 2`), erzwingen `n(P₁) = n(P₂) = 1`, damit `P₁ + P₂ ∈ ⟨P, Q⟩ ∩ ⟨P₁, P₂⟩`, und wegen `P, Q ∉ ⟨P₁, P₂⟩` genau `P + Q = P₁ + P₂`. Aus `D_N ≥ Σ_n (1_{n(P)=0} + 1_{n(Q)=0}) = 6` und `D_N ≤ 6` folgt Gleichheit für jedes `n`.

**Präzisierungen:**
1. Die Einbettung `Ann_U(W_n^U) ↪ Z_n` gilt, weil `ℰ(W_n) ⊂ W_n^U` und `ℰ: X → U` surjektiv ist; der Rückzug `f ↦ f ∘ ℰ` ist daher injektiv.
2. In der Rang-eins-Zerlegung eines `Z ∈ T` meint „die beiden unabhängigen Bildgeraden“ die Geraden der beiden tatsächlich *angenommenen* Trägerpunkte (nicht eine beliebige Basis von `im Z`, da sonst ein dritter Trägerpunkt `P + Q` auftreten könnte).
3. Die explizite Bilinearform `Q_j(u, v) = f_j(u)f_j(v) + n(u)f_j(v)` erspart den Verweis auf Diagonal- und Mischmonome.

---

### (b) VI §3: a gegen f_B, h ≤ 6, c ≥ n + r_F und Satz NK6 — trägt mit Präzisierung

- **Trennung `a` gegen `f_B`:** Das Gegenbeispiel `K = ⟨d⟩`, `B₀ = ⟨P ⊗ x⟩`, `B₁ = ⟨P ⊗ (x + d)⟩` liefert `f_B = 0`, `a = 1` und zeigt, dass `a ≤ f(K₂)` unzulässig ist.
- **Schranke `h ≤ 6`:** `dim ℰ_E(B^E) = 25 − a` und `ℰ_E(B^E) ⊂ S_U` ergeben `25 − a ≤ 3(14 − k₂) − 3h + l`; mit `a ≤ 3k₂` und `l ≤ 2` folgt `25 ≤ 44 − 3h`, also `h ≤ 6`.
- **Keilwachstum `c ≥ n + r_F`:** Die Quotientenabbildung `· z′: S_i / S_{i−1} → S_{i+1} / S_i` (für `S_i = G + z′G + … + (z′)^i G`) ist surjektiv, da `S_{i+1} = S_i + z′S_i`, somit fallen die Zuwächse `d_i` monoton. Für `r_F` `F`-unabhängige Elemente aus `G` sind die `(i + 1)r_F` Monomvielfachen über `F₂` unabhängig (weil `z′` transzendent ist). Aus `n + i · d₁ ≥ (i + 1)r_F` für alle `i` folgt `c − n = d₁ ≥ r_F`. Damit `h ≥ c + 4 − r_F ≥ 4 + n`, also `n ≤ 2`; für `h = 5` zwingend `(n, r_F, c) = (1, 1, 2)`, für `n = 2` zwingend `h = 6` und `(c, r_F) ∈ {(3, 1), (4, 2)}`.
- **Satz NK6 und Tafel:** Bei `h = 6` ist `ell = 18 − (14 − k₂) = 4 + k₂`, und PH gibt `25 − a ≤ 24 − 3k₂ + l`, also `a ≥ 1 + 3k₂ − l`, `3k₂ − a ≤ l − 1` und `l ∈ {1, 2}`. Alle sechs Zeilen der Tafel stimmen. Bei `l = 1` ist `a = 3k₂` und `dim B_U^E = 25 − 3k₂ = 24 − 3k₂ + 1 = dim ker(A ⊗ U → V_U)`, also `B_U^E = S_U = ker`. Bei `l = 2, a = 3k₂ − 1` gilt ebenso Gleichheit. Die 17 korrigierten `Ω`-Keilspalten spannen `V_U` auf und haben exakt Rang `18 − l` (auch bei `l = 2, a = 3k₂`: dort hat `(A ⊗ U)/B_U^E` Dimension 17 und bildet surjektiv auf das 16-dimensionale `V_U` ab).

**Präzisierungen:**
1. Im Keilwachstum ist `z′ = ε₁/ε₀` im Standardrahmen `λ = (1 + z, z + z², z)` konkret `λ₀/λ₁ = 1/z`, also tatsächlich transzendent über `F₂`.
2. `C ⊂ N` folgt durch Entwicklung von `ε_c W_c(Y_j) = ℓ_c ∧ ℰ(ρ_c) ∈ Λ²A ⊗ N` in einer binären Basis von `Λ²A`; dass bei `n = 1` beide `Y` nichtnullige Keile mit verschiedenen binären Normalen tragen, ruht auf dem übernommenen Satz `K(A, B)`.
3. Kleine Diskrepanz zum Skript: `chatgpt-f2-x-drei-sechs/ref/aggregate.txt` (Zeile für `k₂ = 0, l = 2`) druckt als Obergrenze der verlorenen Kreuzklassen `1` (weil [aggregate.py](chatgpt-f2-x-drei-sechs/aggregate.py#L11) pauschal `t − 1` ausgibt). Die Tafel in VI §3 gibt richtig `0` an, da `a ≤ 3k₂ = 0`.

---

### (c) VI §4: VP mit gewählter Paarhülle, χ = 2ρ′ und (VP6) — trägt mit Präzisierung

- Die allgemeinen Relationen `η = dim R_K − dim S_K = s_Q − r_Q − χ = b + p` und `r_R ≥ r_Q + R₂(dim K) + p − b` folgen für jede gewählte rang-eins-erzeugende Fasersumme, da jede fehlende reine Zielklasse durch zwei Produkte ergänzt werden kann (`R₂(dim K) ≤ dim S_K + 2b`).
- Die gewählten Fasern (beide Paarkopien aller gesättigten reinen Punktgruppen plus die 19 Nichtpaarglieder) haben Gesamtdimension `2(β + ρ′) + 19 = 69 + 2ρ′` und spannen `R` (Dimension 69) auf; ihre Relationensumme hat Rang `2ρ′`.
- Alle drei Gleichungen stimmen: `s_Q = 2(25 + ρ′ − k_sum) + 19 − loss`, `ρ_Q = ρ′ + f_B − k_sum` und `r_Q = 3u_U + 25 + ρ′ − k_sum − ρ_Q + 2`. Einsetzen mit `r_R = 69` und `χ = 2ρ′` liefert `(VP6)`: `loss ≤ 2ρ_Q − (R₂(k₂) + 6u_U − 84 + 2ρ′)`, wobei sich `−2k_sum` auf beiden Seiten kürzt. Die Zahlenwerte bei `ρ′ = 1` (`k₂ = 1`: `2ρ_Q − loss ≥ 2`; `k₂ = 2`: `≥ 1`) stimmen.

**Präzisierungen:**
1. In `η = s_Q − r_Q − χ` steht allgemein `χ_proj = χ − χ_K`, wobei `χ_K` der Rang der Relationen ist, deren sämtliche Komponenten unter `π` verschwinden. Im vorliegenden Rahmen `ρ′ ≤ 1` ist `χ_K = 0` (für `ρ′ = 0` trivial; für `ρ′ = 1` haben die beiden Kopien von `Σ_P P ⊗ w_P = 0` disjunkte linke Typmengen, und `ℰ(w_P) = P ⊗ α` mit `α ≠ 0` nach `PR⁺`). Damit ist `χ = 2ρ′` hier exakt.
2. Die Gleichheit `r_Q = 3u_U + 25 − f_B + 2` beruht darauf, dass die drei projizierten Farben `ℰ_E(B_c)` in disjunkten Blöcken von `(A ⊗ U)³` liegen (`dim B^U = 25 − f_B`) und `dim(Π(R_Q)/B^U) = 2` gilt (`≤ 2` wegen `dim(V/B) = 2`, `≥ 2` wegen der vorausgesetzten Injektivität der Keilabbildung auf den beiden Klassen).
3. Im Sonderfall `k₂ = 1, f_B = 0, ρ′ = 1` erzwingt `ρ_Q = 1 − k_sum ≤ 1` zusammen mit `2ρ_Q − loss ≥ 2` und `loss ≥ 0` neben `loss = 0, ρ_Q = 1` zugleich `k_sum = 0`.

---

### (d) VI §5: Normalformen bei h = 5 (§5.1) und gemeinsamer dualer Abschluss (§5.2) — trägt

- *Normierung bei `h = 5`:* Der Stabilisator von `n₁ = (1, 0, 0)`, `n₂ = (0, 1, 0)` in `GL₃(F₂)` besteht aus den Matrizen mit Zeilen `(1, 0, 0)`, `(0, 1, 0)`, `(a, b, 1)`. Er hält `4 = (0, 0, 1)` fest und vertauscht `{2, 6}` unabhängig von `{1, 5}`. Die vier Ankerlagen `(2, 1), (2, 4), (4, 1), (4, 4)` sowie die Nullfarbennormierung `(0, 0)/(0, 1)` sind vollständig.
- *Bedingtheit:* Die zusätzliche Voraussetzung `a ≤ 1` (`k₂ = 1`) bzw. `a ≤ 3` (`k₂ = 2`) ist an allen maßgeblichen Stellen klar ausgewiesen (Tafel, Überschrift von §5.1, Einleitungssatz von §5.1, §7). Wie VII §5 präzisiert, hängt die Rechnung tatsächlich nur an `b_U ≥ 24` bzw. `b_U ≥ 22`.
- *Klassifikation in §5.1:* `b_U = 6h − Σ_P l_P + s_L` stimmt (die sieben `P ⊗ P` haben Rang 6 und Gesamtsumme 0). Bei `k₂ = 1, ell = 2, b_U ≥ 24` stimmen `s_L + 2n₀ + n₁ ≥ 8`, `3n₀ + n₁ = Σ_{Z ∈ L∖0}(2^{3 − rank Z} − 1)` und der Ausschluss aller Tripel mit weniger als zwei Rang-eins-Zeilen einschließlich `(1, 2, 2)`. Bei `k₂ = 2, ell = 3, b_U ≥ 22` stimmen `l = 1`, `Σ l_P = 14 − 2^{3 − r_Z} − e + e′`, `b_U = 17 + 2^{3 − r_Z} + r_Z + e − e′`, sowie `r_Z = 1, e = e′`. [model.py](chatgpt-f2-x-drei-sechs/model.py#L8-L29) deckt alle zugehörigen Normalformen ab (einschließlich `d = 3` bei gleicher Restriktion auf `C`).
- *Abschluss §5.2:* [joint.py](chatgpt-f2-x-drei-sechs/joint.py#L4-L72) implementiert die monotone duale Iteration auf `U_core ⊕ (⊕ X_n)` als echte Lockerung mit unabhängiger Zielinklusionskontrolle nach Stationarität. Die Tafelwerte stimmen exakt mit `chatgpt-f2-x-drei-sechs/ref/aggregate.txt` überein (`48, 4, 2, 2, 2, 1`). Die Folgerung bei `k₂ = 2, d = 3`, gleicher Nullfarbe, `ρ′ = 1, r ≥ 2, a ≤ 3` auf `κ = 11, k = 1, r = 2` (und Ausschluss bei verschiedener Nullfarbe) ist rechnerisch richtig (`cap = 6` erzwingt `a_Ω = 6` wegen `r ≤ 12 − κ + k` und SR1; `cap = 5` erzwingt `κ ≥ 12`, also `r ≤ 1`).

---

### (e) VII §2: SP7, (Q7), (N7) und reine Gegenmodelle — trägt mit Präzisierung

- **SP7 und exakte Normalenzerlegung:** `f ⊗ z` (`z ∈ Z_f`) annulliert `B^E`; Restriktion auf `A ⊗ K₂` landet in `Ann_{A ⊗ K₂}(B^E ∩ A ⊗ K₂)` der Dimension `3k₂ − a`, also `a ≤ 3k₂ − d_res`. Die Identität `d_f = d_f^U + u_f + e_f` mit `u_f = dim(f ⊗ id)(S_U) − dim(f ⊗ id)(B_U^E) ∈ [0, g]` und `e_f = dim res_{K₂}(Z_f)` stimmt exakt.
- **(Q7) und (N7):** Für jedes `f ≠ 0` spannen die vier Punkte mit `f(P) = 1` den Raum `A` auf und haben die eindeutige Gesamtsummenrelation; damit `∩_{f(P)=1} M_P = (Σ_P L_P)^⊥` (Dimension `h − s_L`), woraus `d_f^U = −ell − s_L + Σ_{f(P)=1} l_P`. Summation über alle sieben `f` (jeder Punkt liegt viermal außerhalb) und Einsetzen von `(Q7)` sowie `b_U = 6h − 3ell + l − delta` liefert `D_N^U = 5ell − 3s_L − 4l + 4delta`.
- **Reine Gegenmodelle:** Sowohl `toy7` (`m = 7, a = 2, f_B = 0, D_N = 0`, alle `29.211` echten Schnitte geprüft) als auch `toy14` (`m = 14, h = 5, k₂ = 2, β = 25, a = 4, f_B = 0, d_n = (1, 1, 2, 2, 0, 0, 0), D_N = 6, r_normal = 1, ρ′ = 0, W = X`) wurden nachgerechnet. Die Faltungsabschätzung `f_B(T) ≤ f_{B₁}(T ∩ X₁) + f_{B₂}(pr₂ T)` gilt exakt via Projektion `pr₂: B_c ∩ (A ⊗ T) → B_{2,c} ∩ (A ⊗ pr₂ T)`. In beiden Modellen fehlen `Y`/`Ω`-Faktoren, `DK`, `KW` und `K4`; sie zeigen daher genau die Grenze von SP7 (reine Farbdirektheit, Normalenschranken, `k_H = 12` und Lemma S erzwingen allein noch kein `a ≤ 1` bzw. `a ≤ 3`).

**Präzisierung:**
In [sumcut_full.py](chatgpt-f2-x-drei-sieben/sumcut_full.py#L25-L41) wird der generische `F`-Rang `k_H = 12` von `toy14` nicht programmatisch geprüft, sondern im Text begründet. Eine eigene Kontrolle ergibt ihn (die zugehörige `12 × 12`-Matrix über `F₂(t)` hat Diagonal­determinante `t ≠ 0`). Die übrigen Größen von `toy14` lauten nach eigener Rechnung: `u_U = 12, b_U = 22, g = 1, d_n^U = (1, 1, 1, 2, 0, 0, 0), e_f = (0, 0, 1, 0, 0, 0, 0), u_f = (0, …, 0), L = (16, 512, 8192), l = 1, delta = 0, s_L = 2`. Die beiden Siebener summieren sich korrekt mit je `(a, f_B) = (2, 0)`.

---

### (f) VII §3.1: Satz FS (Frobenius-Sättigung) — trägt mit Präzisierung

Alle Beweisschritte wurden einzeln von Hand (und ergänzend symbolisch für `h = 3, 4, 5`) geprüft:

1. **Dualgleichung:** Unter Sättigung gilt `S_U = (A ⊗ U) ∩ ker(wedge: A ⊗ A ⊗ N → Λ²A ⊗ N)`. Dualisieren in `A\* ⊗ A\* ⊗ N\*` gibt exakt `Ann(S_U) = A\* ⊗ L + im(wedge\*)`.
2. **Kern der Polynomabbildung `Φ`:** Für `B = (b_{ij})` ist `Φ(B)(t) = Σ_i t_i² b_{ii} + Σ_{i < j} t_i t_j (b_{ij} + b_{ji})`. In Charakteristik 2 gilt `Φ(B) = 0` genau dann, wenn `b_{ii} = 0` und `b_{ij} = b_{ji}` — genau das Bild von `wedge\*` (auch separat über `F₂` geprüft: beide Räume haben Dimension 3 und stimmen überein).
3. **Schluss (F):** Für `Z = Σ_i e_i\* ⊗ Z_i ∈ L` verschwindet die Diagonalhebung `D(Z) = Σ_i e_i\* ⊗ e_i\* ⊗ Z_i` auf jedem Erzeuger `P ⊗ P ⊗ μ` von `S_U`, weil `p_i² = p_i` in `F₂`. Also `D(Z) ∈ Ann(S_U)`. Anwendung von `Φ` tötet `im(wedge\*)` identisch als formales Polynom und liefert `Sq(Z) = Φ(D(Z)) ∈ A\* · L`.
4. **Gleichheit `W(t²) = W(t)` über `G = F₂(t₁, t₂, t₃)`:** Aus (F) folgt `W(t²) ⊂ W(t)`. Da die `Z_j` Koeffizienten in `F₂` haben, entsteht die Koeffizientenmatrix `M(t²)` aus `M(t)` durch komponentenweises Quadrieren. Der Frobenius-Endomorphismus `Frob: x ↦ x²` ist auf `G` ein injektiver Körperendomorphismus; für jeden Minor gilt `det(S(t²)) = det(S(t))²`, also `dim_G W(t²) = dim_G W(t)` und damit `W(t²) = W(t)`.
5. **Reduzierte Zeilenstufenform (RREF):** Gilt `R = P M(t)` und `M(t) = Q R` über `G`, so folgt durch Anwendung des Ringhomomorphismus `Frob` direkt `R^{(2)} = Frob(P) M(t²)` und `M(t²) = Frob(Q) R^{(2)}`, also `rowspan_G(R^{(2)}) = W(t²) = W(t)`. Da Quadrieren Nullen und Nichtnullen erhält sowie `1² = 1`, bleibt `R^{(2)}` in RREF. Aus der Eindeutigkeit der RREF folgt `R^{(2)} = R`; im Körper `G` hat `r² = r` nur die Lösungen `0, 1 ∈ F₂`.
6. **Gleichheit mit `s_L`:** Bezeichne `V₀ ⊂ N\*` den Zeilenraum von `R` über `F₂` (`dim₂ V₀ = r`). Aus `W(t) ⊂ G ⊗ C_L` folgt `V₀ ⊂ C_L`, also `r ≤ s_L`. Umgekehrt erzwingt `Z(t) = Σ_i t_i Z_i ∈ G ⊗ V₀` für jedes `φ ∈ Ann(V₀)` die Polynomidentität `Σ_i t_i φ(Z_i) = 0`; wegen der `F₂`-Unabhängigkeit von `t₁, t₂, t₃` verschwinden alle `φ(Z_i)`, also `Z_i ∈ V₀` und `s_L ≤ r`.
7. **Generischer Auswertungskern und Schluss:** Für eine Basis `Z₁, …, Z_l` von `T` liegt jedes `t × Z_i` in `L_G = G ⊗ L` (weil `P · (t × Z_i(μ)) = t · (P × Z_i(μ)) = 0` für `μ ∈ M_P`) und im Kern der Auswertung bei `t` (weil `t · (t × v) = 0` in Charakteristik 2). Auf den Informationskoordinaten `μ_j ∈ M_{P_j}` mit `Z_i(μ_j) = δ_{ij} P_j` (`P_j ∈ F₂³ ∖ {0}`) zeigt `t × P_j ≠ 0` in `G³` die `G`-Unabhängigkeit. Somit `s_L = rank(ev_t) ≤ ell − l`. Einsetzen in `(N7)` bei `delta = 0` ergibt `D_N^U ≥ 5ell − 3(ell − l) − 4l = 2ell − l`.

**Präzisierung (sprachlich, keine Lücke):** Es ist hilfreich, explizit festzuhalten, dass `Frob` ein Ringhomomorphismus von `G` ist (damit `rowspan_G(R^{(2)}) = W(t²)` unmittelbar steht) und dass die Hilfsvariablen `t₁, t₂, t₃` von `G = F₂(t₁, t₂, t₃)` unabhängig von der Transportervariablen `z` in `F = F₂(z)` sind.

---

### (g) VII §3.2 und §3.3: IP7, statische Keilspalten und UQ7 — trägt mit Präzisierung

- **IP7:** Für `Z ∈ L` und `μ ∈ M_p ∩ M_q` (`p, q` unabhängig) steht `Z(μ)` senkrecht auf `p` und `q`, also `Z(μ) ∈ ⟨p × q⟩`, womit `a × Z` jede Richtung `(p ∧ q) ⊗ μ` von `V_in^max` annulliert. Für die Einschränkung `Φ: A\* ⊗ L → Sym²(A\*) ⊗ N\*` gilt `ker(Φ) ≅ {W ∈ (Λ²A)\* ⊗ N\* : wedge\*(W) ∈ A\* ⊗ L} = T` (Dimension `l`), also `dim im(Φ) = 3ell − l`. Die Projektion auf die gemischten Monome `t_i t_j` (`i < j`) trifft in Charakteristik 2 exakt `A\* × L` (Koeffizient `a_i Z_j + a_j Z_i`). Ihr Kern in `im(Φ)` besteht aus reinen Quadraten `Σ_i t_i² v_i`, die sich über `P ⊗ P ⊗ μ ∈ A ⊗ U` und `p_i² = p_i` wegen reiner Erzeugung injektiv nach `L` abbilden (`dim ≤ ell`). Daher `dim(A\* × L) ≥ 2ell − l` (Gleichheit unter Sättigung) und `dim V_in^max ≤ 3h − 2ell + l`.
- **Statische Keilspalten:** Aus Lemma KV folgt `wedge(ℰ_E e_b) = (p ∧ q) ⊗ ν_b + W_b`. Mit `⟨(u ∧ v) ⊗ μ, f × Z⟩ = Z(i_f(u ∧ v) ⊗ μ)` (zyklische Symmetrie und `a × (b × c) = (a · c)b + (a · b)c` in `F₂³`) sowie Ersatz von `p ⊗ ν_b = ℰ(x_b) + ε₀N_b` und `q ⊗ ν_b = ℰ(y_b) + ε₁N_b` modulo `U` entsteht exakt `⟨wedge(ℰ_E e_b), f × Z⟩ = Z(C_{b,f})`. Die Rangverteilung in `chatgpt-f2-x-drei-sieben/ref/keilcolumns.txt` stimmt mit VII §3.2 überein (`70` mit Rang 8, `4` mit Rang 7).
- **UQ7 (`h = c + 4 − r_F`):** Für jedes binäre `ζ ∈ N\*` mit `ζ(C) = 0` definiert `φ_ζ = (id ⊗ ζ) ∘ ℰ: X → A` eine binäre Abbildung mit `ℓ_c ∧ φ_ζ(ρ_c) = (id ⊗ ζ)(ε_c W_c(b)) = 0` für alle Produkte und Farben, also `φ_ζ ∈ H_bin = H_al ∩ Hom_{F₂}(X, A)`. Wegen `N = Σ_P M_P` ist `ζ ↦ φ_ζ` injektiv. Mit `dim₂ H_bin = dim_F H_al = 4 − r_F` folgt `h − c ≤ 4 − r_F`; zusammen mit `h ≥ c + 4 − r_F` aus VI §3 steht `h = c + 4 − r_F`.

**Präzisierungen:**
1. In UQ7 liegt `φ_ζ` konkret in `H_bin = H_al ∩ Hom_{F₂}(X, A)`, sodass neben Satz Q von [opus-theta-zwei-allgemein.md](../moonshots/claude/opus-theta-zwei-allgemein.md#L119-L137) präzise dessen Folgerung Q.1 für `dim₂ H_bin = dim_F H_al = 4 − r_F` zu zitieren ist. Zudem beruht `M_σ = F G_K` auf `KW` und `dim(V/B) = 2`.
2. Bei den statischen Keilspalten nutzt `f × Z` stillschweigend die Skalarprodukt-Identifikation `A ≅ A\*` (wie in [keilcolumns.py](chatgpt-f2-x-drei-sieben/keilcolumns.py#L22-L24)).

---

### (h) VII §4: P2 (162 Lagen) und Gesamtschluss für h = 6 — trägt mit Präzisierung

- **Normierung:** Aus VI NKern (`P₁ ≠ P₂`, `P, Q ∉ ⟨P₁, P₂⟩`, `P ≠ Q`, `P + Q = P₁ + P₂`) bildet `(P₁, P₂, P)` eine Basis von `F₂³` und lässt sich per `GL₃(F₂)` auf `(1, 2, 4)` abbilden, wodurch `Q = 7` festliegt. Farbtausch normiert `(c₁, c₂)` auf `(0, 0)` oder `(0, 1)`.
- **Punktquotienten:** Für `P ⊗ ζ ∈ T` verschwindet `ζ` auf jedem `M_R` mit `R ≠ P`; wegen reiner Erzeugung gilt `π_ζ(x) = φ_ζ(x) P` mit einer binären Linearform `φ_ζ ∈ X\*`, und alle reinen Pfade landen in `B_max(P) = span{(P, 0, 0), (0, P, 0), (0, 0, P)}`. Analog für `Q ⊗ η`.
- **Nichtnullige `Y`-Bitpaare:** Für `n = 1` gilt `n(P) = n(P₂) = 0, n(P₁) = 1`; nach VI NKern ist `d₁ = 1`, also `Z₁ = ⟨φ_ζ⟩`. Im induzierten Quotienten `q₁ = (n, n) ⊗ φ_ζ` verschwinden alle reinen Paare, alle inaktiven `Ω` (wegen `p ≠ q` liegen nicht beide in `{P}`) und `Y₂` (wegen `n(P₂) = 0`). Wäre `b₁ = (0, 0)`, so wäre `q₁(Y₁) = 0` und `Π₁(Y₁) = 0`, damit für jedes aktive `Ω` auch `Π₁(b) = 0` und folglich `q₁(b) = 0`, also `q₁(R) = 0` gegen `R1` (`q₁(τ(P₁ ⊗ x)) ≠ 0` für `φ_ζ(x) = 1`). Analog erzwingen `n = 2, 5, 6` die übrigen drei nichtnulligen Bitpaare.
- **Maskentest:** [pointmask.py](chatgpt-f2-x-drei-sieben/pointmask.py#L6-L39) prüft alle `2 · 3⁴ = 162` Lagen doppelt (Gauss-Reduktion und komponentenweiser Vergleich) mit übereinstimmenden Kapazitätszahlen (`ref/pointmask.txt`), Maximum 3 < 5.
- **Gesamtschluss `h = 6`:** VI NK6 gibt `l ∈ {1, 2}`. Für `l = 2` greift P2. Für `l = 1` erzwingt VI NK6 Sättigung (`a = 3k₂`, `delta = 0`), und VII FS liefert `D_N^U ≥ 2(4 + k₂) − 1 = 7 + 2k₂ ≥ 7 > 6` für alle `k₂ ∈ {0, 1, 2}`, unabhängig von `n` und `ρ′` (`n = 1` fällt zudem aus UQ7).

**Präzisierungen:**
1. Die Begründung für `b_i ≠ (0, 0)` in VII §4 lässt sich wie oben in zwei Zeilen über `q_n(R) = 0` vollständig schließen.
2. Der Ausschluss von `h = 6` gilt wie im Bericht selbst ausgewiesen relativ zu Teil VI und den übernommenen Rahmensätzen (`IH_m`, `NK`, `OST Satz 1′`, `K4`, `K(A, B)`, `W = X`, `u = 0`, `k_H = 12`, `β = 25`, mindestens fünf aktive `Ω`).

---

### (i) VII §5: Neue Fünferkerne, Tafel und §5.1 — trägt mit Präzisierung

- **Parameterfenster:** Bei `h = 5` (nach UQ7 `n = 1`) ist `ell = 1 + k₂`, `l ≤ 1`, `b_U = 27 − 3k₂ + l − delta`, `a ≥ −2 + 3k₂ − l + delta`. Bei `k₂ = 1, l = 1` gilt `b_U = 25` (schon in VI §5.1), neue Formen (`b_U < 24`) haben also `l = 0`. Bei `k₂ = 2` liefert `(N7)` zusammen mit `s_L ≤ h = 5` und `D_N^U ∈ [0, 6]` genau die genannten Fälle (`l = 0`: `(delta, s_L) ∈ {(0, 3), (1, 5)}`, `delta ≥ 2` unmöglich; `l = 1, b_U < 22`: `delta ∈ {1, 2}`, bei `delta = 2` zwingend `s_L = 5`).
- **DK-Aufzählung und generischer `F`-Rang:** [h5prepare.py](chatgpt-f2-x-drei-sieben/h5prepare.py) und [h5.cpp](chatgpt-f2-x-drei-sieben/h5.cpp#L48-L149) durchlaufen alle `q`-dimensionalen Unterräume (`0 ≤ q ≤ 3`, also `d ≤ 5`) von `G/I` in kanonischer RREF. Die `5 − d` freien Koordinaten sind für `pure.r`, `coeff.r`, `s_L`, `b_U`, `d_f^U` und den Zielspanntest exakt neutral. In [pencil.py](chatgpt-f2-x-drei-sieben/pencil.py#L17-L19) prüft `rankfull(L, d)` über `F₂[t]` tatsächlich exakt die Bedingung `k_H = 12`: Wegen `dim_F(ker(F ⊗ N → M)) = 1` (erzeugt von `t · ε₀γ + ε₁γ`) entspricht `(F ⊗ L) ∩ (A_F ⊗ M)\* = 0` genau vollem Zeilenrang `ell` der `ell × 3`-Matrix `Z_i(e_a ⊗ (tε₀γ + ε₁γ))`.
- **Tafelabgleich:** Summation über die `H5`-Zeilen in `chatgpt-f2-x-drei-sieben/ref/h5.txt` reproduziert die Tafel in VII §5 exakt (`160, 448, 157, 1714`, Summe `2.479`; `8, 2, 10`, Summe `20`; gesamt `2.499`). Alle `2.499` bestehen `pencil.py`.
- **§5.1 ([h5joint.py](chatgpt-f2-x-drei-sieben/h5joint.py#L19-L36)):** Die aus SP7 abgeleiteten Filter (`excess = max(0, d_f − d_f^U − gap)`, `resmax = 3k₂ − a`, bei `resmax = 0` kein Exzess, bei `resmax = 1` Summe ≤ 1, allgemein `max(excess) ≤ resmax` und `rank{f : excess_f > 0} ≤ resmax`) sind gültige notwendige Bedingungen. Eigene Auswertung von `ref/h5joint.txt` reproduziert Tafel und Schranken exakt:
  - `(gleich, l = 0, delta = 1, s_L = 5, D_N^U = 4, Kap 8)`: `8 → 8`, `D_N ≤ 4` für `a_Ω = 5..8`.
  - `(gleich, l = 1, delta = 1, s_L = 4, D_N^U = 3, Kap 12)`: `6 → 6`, `D_N ≤ 4` für `a_Ω = 5..10`, `D_N ≤ 3` für `a_Ω = 11, 12`.
  - `(verschieden, l = 1, delta = 1, s_L = 4, D_N^U = 3, Kap 12)`: `4 → 4`, `D_N ≤ 5` für `a_Ω = 5..10`, `D_N ≤ 4` für `a_Ω = 11, 12`.
  - `(verschieden, l = 1, delta = 1, s_L = 3, D_N^U = 6, Kap 10)`: `2 → 0` für alle `a ∈ {4, 5, 6}` und `a_Ω = 5..10`.

**Präzisierung:** In VII §5.1 (Zeile 219) bezeichnet „Viererunterklasse `l = 0`“ wohl `D_N^U = 4`; die Unterklasse enthält 8 Modelle, nicht 4. Außerdem testet `h5joint.py` nur `need ≤ min(cap, 12)`, was hier jedoch alle Kapazitäten abdeckt (`cap ≤ 12`).

---

### (j) Prüferordner beider Teile — geprüft

Beide `run.sh` wurden mit `PYTHONSAFEPATH=1 sh run.sh` im jeweiligen Prüferordner ausgeführt (zeitlich überlappend):

| Ordner | Rückgabecode | Laufzeit (Wandzeit) | Angabe in `LAUF.txt` | Referenzen |
|---|---:|---:|---:|---|
| `chatgpt-f2-x-drei-sechs/` | `0` | `189,945 s` | `73,765 s` | 7 von 7 byteidentisch |
| `chatgpt-f2-x-drei-sieben/` | `0` | `230,255 s` | `106,258 s` | 14 von 14 byteidentisch |

`sha256sum -c SHA256SUMS`: Sämtliche Dateien in beiden Prüferordnern sind unverändert; die jeweiligen `.md`-Dateien liegen eine Ebene höher und stimmen dort ebenfalls bitgenau mit ihren Einträgen in `SHA256SUMS` überein (`9ff9e86bec13e40cf1b8dfd6801caa617754d9addd0ea88a2beb452a5cf54a20` und `2211eac2afb3a30d03731cec1d4094233464dac8c39916366198d918e3c4901b`).

**Prüfung der genannten Gegenproben:**
- *Teil VI:* fehlende reine Erzeugung ([pureprice.py](chatgpt-f2-x-drei-sechs/pureprice.py#L44-L48), `S = 0 > −1`); falsche Summenschnittübertragung (`pureprice.py`, `f_B = 0, a = 1`); 79er-Brenttest (192 Einträge, 79 Produkte) und VP mit `b = 1, p = 0, η = 1`; konkreter Punkt-VP-Zeuge (`ref/pointvp.txt`: `k₂ = 2, d = 3, L = (365, 8, 1)`, 6 Schlüssel, `r_Q = 8, s_Q = 12`). Alle vorhanden und wie beschrieben.
- *Teil VII:* fehlende reine Erzeugung (`pureprice.py`); weggelassener `l`-Term bei IP7 ([planeprice.py](chatgpt-f2-x-drei-sieben/planeprice.py#L36-L38)); fehlende Sättigung bei FS (`planeprice.py`, Rang-2-Annullator mit `s_L > ell − l` und Rang-3-Annullator mit `D_N^U < 2ell − l`); falsche Vereinigung der Punktmasken ([pointmask.py](chatgpt-f2-x-drei-sieben/pointmask.py#L35-L39), bis 24 Schlüssel); 79er gegen direkte Abspaltung und gegen `a ≤ f_B` ([sumcut.py](chatgpt-f2-x-drei-sieben/sumcut.py#L62-L68), `a = 1, f_B = 0`); reine `m = 7`- und `m = 14`-Modelle (`sumcut.py`, `sumcut_full.py`); Rangabfall bei Spezialisierung `z = 0` ([pencil.py](chatgpt-f2-x-drei-sieben/pencil.py#L31-L33)). Alle vorhanden und wie beschrieben.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Strukturfolge von UQ7 im Rest `h = 5, n = 1` (vermutet):** Da die Injektion `Ann_{N\*}(C) ↪ H_bin` zwischen zwei dreidimensionalen Räumen ein Isomorphismus ist, lässt sich `N` in `C ⊕ N_bin` zerlegen, wobei sämtliche `F`-Abhängigkeit von `U` auf dem zweidimensionalen Kern `C = ⟨ε₀γ, ε₁γ⟩` sitzt. Ein nächster Test könnte diese feste Aufspaltung nutzen, um die `3`-dimensionale binäre Hülle `N_bin` direkt als gewöhnliche Rechtskoordinaten gegen `C` zu koppeln.
2. **Kopplung von SP7 mit der Farbdirektheit statt bloßem `B_U` (vermutet):** Im Rest `h = 5, n = 1` bleibt die Trennung `B^E = B₀ + B₁ + B₂` in den bisherigen DK-Lockerungen ungenutzt. Gerade bei großem `a` (etwa `k₂ = 2, a ∈ {5, 6}`, wo SP7 höchstens eine Zusatzrestriktion auf `K₂` zulässt) könnte die Verbindung von SP7, `(VP6)` und der Aufspaltung `N = C ⊕ N_bin` den Spielraum für `f_B` und die tatsächlichen Summenschnitte deutlich stärker einschränken.
3. **Fast gesättigtes Frobenius-Argument für `delta = 1` (vermutet):** In VII §5.1 überleben bei `k₂ = 2` nur noch `delta = 1`-Kerne. Weil `ker(A ⊗ U → V_U) / S_U` dort nur eindimensional ist, verfehlt `A\* ⊗ L + im(wedge\*)` den Raum `Ann(S_U)` um höchstens eine Dimension; eventuell liefert eine analoge Polynom- bzw. Frobenius-Bindung auf einer Hyperebene von `L` eine obere Schranke für `s_L`, die `l = 0, delta = 1, s_L = 5` (und entsprechend `k₂ = 1, delta = 1`) strukturell trifft.
