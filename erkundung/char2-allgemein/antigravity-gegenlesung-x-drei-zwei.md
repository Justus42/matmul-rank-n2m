Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Teil II und Astras Verdrehungsbericht

**Auftrag:** `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-x-drei-zwei.md` (`antigravity-gegenlesung-x-drei-zwei`).
**Gegenstände:**
1. `erkundung/char2-allgemein/chatgpt-f2-x-drei-zwei.md` (Dot, x.3 Teil II) samt Prüferordner `erkundung/char2-allgemein/chatgpt-f2-x-drei-zwei/` (`check.py`, `non_direct.py`, `inner_loss.py`, `run.sh`, `ref/`).
2. `erkundung/moonshots/astra-verdrehung.md` (Astra, binäre Hülle der Transporter).

**Lesestand:** `main` bei `77119dc` (Merge #2190).
**Kennzeichnung:** **[H]** selbst hergeleitet / Schritt für Schritt nachvollzogen, **[N]** mit eigenem Aufruf oder Skript nachgerechnet, **[Ü]** aus den im Gegenstand benannten Quellen übernommen.
**Hinweis:** Keine Subagenten, keine Fremdmodell-Anfragen. In Teil 2 steht nur Vermutetes.

## Kurzübersicht

| Punkt | Gegenstand / Abschnitt | Urteil | Kernbemerkung |
|---|---|---|---|
| (a) | Dot §1: beide Lagen, `r_c^{vis} = π′`, (1) | trägt | Punktträger, Parität, exakter sichtbarer Rang und (1) stimmen vollständig |
| (b) | Dot §1: L-SKl (2) | trägt mit Präzisierung | Ungleichung (2) und Schnittgleichheit stimmen; in der Anwendung auf `c = 0` muss ausdrücklich begründet werden, dass auch kein `Ω` mit `ρ_0 ∉ W_0` und `ℓ_0 ∉ {P, Q}` auftritt |
| (c) | Dot §2: Ein-Keil, voller Verlust, affine Kernrechnung, P2, Kt, (3) | trägt mit Präzisierung | Alle Aussagen tragen; bei `k_* ∈ K` in `𝔽₂` sollte die Dreipunkt-Summe (`3k_* = k_*`) statt der Vierer-Summe (`4k_* = 0`) genannt werden |
| (d) | Dot §3: O, O2 und schärferer verdrehter Anschluss | trägt mit Präzisierung | O, O2 und `κ_out ≤ i + 2e′` stimmen; bei `α = 0`-Ausschluss (ausgerichtet) kurz zeigen, warum die vier äußeren reinen Tensoren Rang 4 haben und außerhalb `span((P+Q)⊗k_1, (P+Q)⊗k_2)` liegen |
| (e) | Dot §4: Slot-Test L2s mit K2s und Vollständigkeit | trägt | Lokale Kernrelaxation, `Kt`-/`g`-/`nn`-Masken und DP-Zustandszusammenführung sind vollständig |
| (f) | Dot §5: X3-ZW samt nichtdirekten Fällen | trägt | Budget, alle drei Defekttypen (gemischt/direkt, rein äußerlich, rein innerlich) und `π′ = 3` (auch `missing = 1, 2` sogar ≤ 5) schließen sämtlich `< 17` |
| (g) | Dot §6: X3-ZA | trägt | Beide voll, beide billig (große und kleine Kernanteile), `m = 14/15`, alle Budgets stimmen |
| (h) | Dot §§7–8: gemischte Ränder & drei gleiche Punkte | trägt | Alle Unterrand-Schlüsse, `k_*`-Abgrenzungen, Gegenbeispiel für Kernanteil ≥ 4 und §8 (`(9,8,8)` / `(9,9,9)`) stimmen |
| (i) | Dot Kodierung: `check.py`, `non_direct.py`, `inner_loss.py` & Gegenproben | trägt mit Präzisierung | `run.sh` reproduziert alle drei Referenzen bytegleich (Exitcode 0, 2m5,7s); kleinere Hinweise zu `assert` und `n_override`-Ausgabekopf |
| (j) | Astra §§1–3: `a ≥ 2` bei Verdrehung; `a = 2, h* = 0 ⇒ j = 1` & Dichotomie | trägt mit Präzisierung | Vollständig schlüssig; explizite Erwähnung von `h* ≤ 1`, des `rk C_G = 3`-Falls bei `j ≤ 3`, der Einbettung `s ↦ t` und der Unabhängigkeit des Büschels auf `P` präzisiert die Darstellung |
| (k) | Astra §§2–4: binäre Hülle `T`, `j ≤ 3`, `n − n_0 ≤ 2j`, unverdrehter Rest | trägt mit Präzisierung | Alle Ungleichungen und die Profiltafel (nur 15.10) stimmen; bei `dim D ≤ a − u` und `K_0 = K_1` je ein kurzer Zwischensatz hilfreich |
| (l) | Astra §5: Gruppendefekt und Zusatzterm | trägt mit Präzisierung | `e_c ≤ t_c + 4c_0`, `6t_c ≤ r_c` und `6(e_tot − dim Σ_c ⋂_P H_{P,c}) ≤ θ` stimmen; die letzte Schranke gilt sogar `≤ θ − e_0 ≤ θ` wegen `D(s) ⊆ (V_0)_K` |

---

## Teil 1: Urteil

### Zu 1: Dot (`erkundung/char2-allgemein/chatgpt-f2-x-drei-zwei.md`)

#### (a) §1: die beiden Lagen, exakte sichtbare Dimension, Ungleichung (1)

**Urteil: trägt.**

- **[Ü]/[H] Übernommener Rahmen:** `A = 𝔽₂³`, `X = 𝔽₂^m`, `dim V = 2m − 1`, `g = 0`, `B^E = ⊕_c B_c` direkt, `β = 2m − 1 − π′`, `θ = Σ δ_c − π′ = 1`, Paarbasis mit `2β` Paargliedern, `m + 2` `Ω` und `2π′ − 1` aktiven `Y`, sowie Lemma S (`f(T) ≤ 2 dim T − 1` für `dim T ≤ 3`) aus X3 §1.
- **[H] Normalisierung der beiden Lagen:**
  - `π′ = 3`: `δ = (2, 1, 1)`, `a_Y = (1, 2, 2)`, `dim D = 3`. Das Dreierpaket bei `P` spannt eine Ebene `Π_P = ⟨p_0, p_1, p_2⟩` (`p_0 + p_1 + p_2 = 0`, `p_c` mit Nullfarbe `c`). Die Einzel-`Y` `y_1, y_2` bei `Q ≠ P` haben Nullfarben `1, 2`. In `D_1/B_1` und `D_2/B_2` (je Dimension 1) tragen sie die eindeutigen Nichtnullklassen `1_c, 2_c`, daher hat `y_1 + y_2 + p_0` nur eine Farbe-`0`-Komponente `b + b′`. Aus `V ∩ (D_0 × 0 × 0) = B_0` folgt `b = b′` und `y_1 + y_2 = p_0`. Die Farbe-`0`-Bilder von `{p_0, p_1, p_2, y_1, y_2}` sind `{0, a, a, b, b}`, sodass `{a, b}` eine Basis von `D_0/B_0` bildet (`a` bei `P`, `b` bei `Q`).
  - `π′ = 2`: `δ = (1, 1, 1)`, `a_Y = (1, 1, 1)`, `dim D = 2`, drei Einzel-`Y` `y_0, y_1, y_2` mit `y_0 + y_1 + y_2 = 0`. Liegen `y_1, y_2` bei `P` und `y_0` bei `Q ≠ P`, so liegt die Nichtnullklasse von Farbe `0` einfach bei `P`, jene von Farbe `1` einfach bei `P` (`y_2`) und `Q` (`y_0`), und jene von Farbe `2` einfach bei `P` (`y_1`) und `Q` (`y_0`).
  - Parität: Jede einfache Nichtnullklasse hat `τ_c = 1` (ein einfacher Tensor mit `τ_c = 0` läge allein in `V`, wäre also rein in `B_c`). Zwei verschiedene ungerade Klassen können keinen gemeinsamen einfachen Punktort haben, sonst wäre ihre Summe einfach, gerade und nichtnull — Widerspruch. Insbesondere ist `τ_0(a + b) = 0`, also ist `a + b` nicht einfach darstellbar.
- **[H] Exakte sichtbare Dimension `r_c^{vis} = π′`:**
  - `π′ = 2`: Entfernt man eine Nullfarbe, spannen die verbleibenden zwei `Y` wegen `y_0 + y_1 + y_2 = 0` ganz `D` (Rang 2).
  - `π′ = 3`: Entfernt man Farbe `0`, bleiben `p_1, p_2, y_1, y_2` mit einziger Relation `y_1 + y_2 + p_1 + p_2 = 0` (Rang 3). Entfernt man Farbe `1`, bleiben `p_0, p_2, y_2` (unabhängig, da `y_2 ∉ Π_P`, Rang 3). Farbe `2` ist symmetrisch. `Ω` können nicht über `dim D = π′` erhöhen.
- **[H] Ungleichung (1):** Mit `r_c^{vis} = π′`, `s_c = 3m − β − a_c`, `t_c = ŵ_c − w_c` und `ℓ_c = β_c − w_c` wird X3 (SKl) zu `s_c ≤ 3ŵ_c − β_c = 3(β_c − ℓ_c + t_c) − β_c = 2β_c + 3t_c − 3ℓ_c`. Für `c = 1, 2` erzwingt die Kollision `P ⊗ x ≡ Q ⊗ y (mod B_c)` (`P ≠ Q`) modulo `A ⊗ W_c` bereits `x, y ∈ W_c`, also `t_c = 0`. Für `c = 0` gilt `t_0 ≤ δ_0`, da `D_0/B_0` von einfachen Tensoren aufgespannt wird.

#### (b) §1: L-SKl (2)

**Urteil: trägt mit Präzisierung.**

- **[H] Kernungleichung (2):** Hat jedes sichtbare Produkt `b` in Farbe `c` mit `ρ_c(b) ∉ W_c` seinen Kreuzpunkt `ℓ_{c′}(b)` in einer festen Ebene `L` (`dim L = 2`), so liegt `N_c(C_vis)` in `A ⊗ W_c + L ⊗ Ŵ_c + B^E`. Wegen `W_c ⊆ Ŵ_c` hat `A ⊗ W_c + L ⊗ Ŵ_c` Dimension `3w_c + 2t_c`. Da `B_c ⊆ B^E ∩ (A ⊗ W_c) ⊆ B^E ∩ (A ⊗ W_c + L ⊗ Ŵ_c)`, folgt (2):
  `s_c ≤ 3w_c + 2t_c − dim(B^E ∩ (A ⊗ W_c + L ⊗ Ŵ_c)) ≤ 3w_c + 2t_c − β_c = 2β_c + 2t_c − 3ℓ_c`.
  Bei Gleichheit in der letzten Ungleichung gilt `dim(B^E ∩ (A ⊗ W_c + L ⊗ Ŵ_c)) = β_c = dim B_c`, also insbesondere `B^E ∩ (A ⊗ W_c) = B_c`.

**Präzisierung (Anwendung auf `c = 0`, Zeile 53):**
Die Formulierung *„sofern der transversale Punkt `P` bzw. `Q` ist, hat auch der Kreuzpunkt in `L` zu liegen. Alle sichtbaren `Y`, die den Preis erzeugen können, liegen an `P, Q`“* lässt offen, warum kein `Ω`-Produkt `b` mit `ρ_0(b) ∉ W_0` und `ℓ_0(b) = S ∉ {P, Q}` auftreten kann (bei fest gewählter Kreuzabbildung `N_0 = ℓ_1 ⊗ ρ_0` wäre bei `(τ_0, τ_1, τ_2) = (1, 0, 1)` mit `ℓ_2(b) ∈ L` und `ℓ_0(b) ∉ L` tatsächlich `ℓ_1(b) = ℓ_0(b) + ℓ_2(b) ∉ L`). In den beiden Lagen aus §1 gilt `ℓ_0(b) ∈ {P, Q}` jedoch tatsächlich immer für jedes Produkt `b` mit `ρ_0(b) ∉ W_0`:
- Wäre `τ_0(S ⊗ ρ_0) = 0`, wäre `S ⊗ ρ_0 ∈ B_0 ⊆ A ⊗ W_0`, also `ρ_0 ∈ W_0`.
- Wäre `τ_0(S ⊗ ρ_0) = 1`, müsste es eine ungerade Klasse von `D_0/B_0` vertreten. Sowohl bei `π′ = 2` (nur eine Nichtnullklasse, an `P`) als auch bei `π′ = 3` (nur `a` an `P` und `b` an `Q`, da `τ_0(a + b) = 0`) hat jede ungerade Klasse bereits einen einfachen Vertreter an einem Punkt `P′ ∈ {P, Q}`. Mit `S ≠ P′` entstünde eine Kollision `S ⊗ ρ_0 ≡ P′ ⊗ z (mod B_0)`, die `ρ_0 ∈ W_0` erzwingt.
Damit folgt aus `ρ_0(b) ∉ W_0` stets `ℓ_0(b) ∈ {P, Q} ⊂ L`, und zusammen mit dem zweiten aktiven Punkt `ℓ_{c′}(b) ∈ L` liegt auch `ℓ_1(b) ∈ L` (sogar für die feste Wahl `N_0 = ℓ_1 ⊗ ρ_0`). Dieser Dreizeiler sollte ausdrücklich stehen.

#### (c) §2: Ein-Keil mit zwei Punkten, voller Rechtsverlust, affine Kernrechnung, P2, Kt und (3)

**Urteil: trägt mit Präzisierung.**

- **[H] Ein-Keil mit zwei Punkten:** In X3 §3 reicht es für `σ = (P ∧ Q) ⊗ γ` (`γ ≠ 0`), dass zwei verschiedene aktive Punkte `P, Q` vorliegen (`ker(P ∧ −) ∩ ker(Q ∧ −) = Λ²L_F` für `L = ⟨P, Q⟩`). Jeder aktive einfache Punkt erfüllt `R ∧ σ = 0`, liegt also in `L`; für aktive `Ω` liegt damit auch der dritte Punkt in `L`. Der Ausschluss von `σ ≠ 0, h = 4` nutzt nur zwei Farben mit verschiedenen `ε_c` (`ε_1 ≠ ε_2`), da deren `γ_c = ε_c γ` in `M_f` liegen müssten, was in der `𝔽₂`-Spanne einer `F`-Basis von `M` unmöglich ist.
- **[H] Normalenpreis:** `u_c ≥ ⌈3h/2⌉` (`6` für `h = 4`, `8` für `h = 5`); eine volle Linie `S ⊗ α` liefert `6 + ⌈3(h − 1)/2⌉` (`11` für `h = 4`, `12` für `h = 5`); zwei unabhängige volle Linien bei `h = 4` liefern `12 + ⌈3(h − 2)/2⌉ = 15`. Alle Werte stimmen.
- **[H] Voller Rechtsverlust:** In einer vollen Kollision `Σ_{R ≠ 0} R ⊗ w_R = 0` (`w_R = J R + k_*`, `ℰ(w_R) = R ⊗ α`, `α ≠ 0`) sind die fünf reinen Tensoren `R ⊗ w_R` (`R ≠ P, Q`) unabhängig (ihre `ℰ`-Bilder sind fünf verschiedene `R² ⊗ α`, die einzige Relation der sieben Quadrate braucht alle sieben), ihre fünf rechten Vektoren spannen jedoch höchstens Dimension 4. Verlängern zu einer reinen Basis von `B_c` ergibt `w_c ≤ 4 + (β_c − 5) = β_c − 1`, also `ℓ_c ≥ 1`. Bei `ℓ_c = 1` muss `k_* ≠ 0` sein (sonst Rechte ≤ 3, `ℓ_c ≥ 2`), die Viererrelation der äußeren Punkte ist die einzige Relation unter den fünf reinen Rechten, und für ein äußeres `s ∉ L` liefert die Gerade `{P + Q, s, s + P + Q}` sofort `k_* = w_{P+Q} + w_s + w_{s+P+Q} ∈ W_c`.
- **[N]/[H] Affine Kernrechnung (`dim K ≤ 3`):** Die Zählung in `check.py` (Zeilen 12–30) erschöpft alle affinen Karten `A → K` (`16, 256, 4096` Stück) und alle `21` Paare `(P, Q)` mit `w_P, w_Q ≠ 0`, paarweise verschiedenen reinen Nichtnullwerten (`f_1 ≤ 1`) und Nichtreinheit beider Endpunkte. Die Ränge `(2, 1)` (21), `(2, 1)/(4, 2)` (63, 504) und `(2, 1)/(4, 2)/(5, 3)/(6, 3)` (147, 3528, 17640, 3528) wurden reproduziert. Da `dim(D_c ∩ (A ⊗ K)) ≥ d_0`, bleibt bei Kernanteil `≤ 3` ausschließlich der kollineare Typ `(2, 1)` (`w_P = w_Q = w_{P+Q} = k ≠ 0`, sonst `0`).
- **[H] Punktträgerlemma P2:**
  - *Voll (`δ_c = 1, dim D_c ≤ 12, h = 4`):* Eine zusätzliche billige Kollision gäbe `dim D_c ≥ 11 + 2 = 13 > 12`; zwei verschiedene volle `α` gäben `≥ 15 > 12`. Bei einem dritten einfachen Ort `S ∉ {P, Q}` addiert man die rohen Relationen `(P, Q)` und `(P, S)`: beide haben dasselbe `α`, die Differenz an `P` ist rein, die `ℰ`-Bilder verschwinden überall (`α + α = 0`), und an `Q` sowie `S` bleiben nichtreine Vertreter (jeweils Summe aus nichtrein und rein). Das erzeugt eine billige Kollision `(Q, S)` — Widerspruch. Auswertungsinjektivität auf `D_c` wird nicht benötigt.
  - *Billig (`δ_c = 1, dim D_c ≤ 12`, Kernanteil `≤ 3`):* Wegen Kernanteil `≥ 2` gilt `u_c ≤ 10 < 11`, keine volle Kollision. Jede Kollision hat Typ `(2, 1)`. Zwei verschiedene Linien `k ≠ k′` ergäben direkte Zweiräume der Gesamtdimension `4 > 3`. Ein dritter Ort `S = P + Q` wäre bereits rein (`(P + Q) ⊗ k ∈ B_c`); ein `S ∉ ⟨P, Q⟩` lieferte `dim(D_c ∩ (A ⊗ ⟨k⟩)) = 3`, also (wegen `θ = 1` und `δ_c = 1`) `f(⟨k⟩) ≥ dim(B_c ∩ (A ⊗ ⟨k⟩)) ≥ 2`, gegen `f_1 ≤ 1`.
- **[H] Kt für beliebiges `T` und (3):** Aus `codim_{∏ D_c}(V) = θ = 1` folgt `Σ_c dim(D_c ∩ (A ⊗ T)) ≤ f(T) + 1` für jeden Unterraum `T ⊆ X`. Zwei kollineare/degenerierte Kollisionen haben unabhängige `k_1, k_2` (sonst zwei reine Pfade über derselben Rechten gegen `f_1 ≤ 1`); mit `T = span(k_1, k_2)` (`dim T = 2`) ergibt `f(T) + 1 ≤ 4` sofort (3): `D_0 ∩ (A ⊗ T) = 0`. Analog sind drei degenerierte `k_0, k_1, k_2` unabhängig.

**Präzisierung (Zeile 64):**
Für `k_* ∈ K` in `𝔽₂` sollte nicht nur auf `ℰ(w_R) = R ⊗ α` zusammen mit der Viererrelation verwiesen werden (in der Vierersumme fällt `4k_* = 0` weg). Der direkte Schluss nutzt eine beliebige Gerade `{R_1, R_2, R_1 + R_2}`: `w_{R_1} + w_{R_2} + w_{R_1+R_2} = 3k_* = k_*`, dessen `ℰ`-Bild `(R_1 + R_2 + (R_1 + R_2)) ⊗ α = 0` ergibt.

#### (d) §3: O und O2 samt dem schärferen verdrehten Anschluss

**Urteil: trägt mit Präzisierung.**

- **[H] Innerer Rechtsspann `j`:** `j ≥ 2h` durch Kontraktion des äußeren Keils auf `N_0(b)`. Bei zwei billigen kollinearen Kollisionen (`h = 4`) liegen die unabhängigen `k_1, k_2` zusätzlich in `ker ℰ`, also `j ≥ 2h + 2 = 10`. Im verdrehten Fall (`h = 5`) liegen `k_1, k_2` in `L ⊗ N`, also `j ≥ 2h = 10`.
- **[H]/[N] `β = i + o` bei `ℓ_c ≤ 1`:** Eine Relation `Σ_{R ≠ 0} R ⊗ w_R = 0` mit `w_R ∈ W_{c,R}` erzwingt nach `ℰ` ein konstantes `α`: für `α ≠ 0` ist Tensorrang ≥ 6 gegen Rechtsrang ≤ 4 (`ℓ_c ≥ 2`); für `α = 0` liefert `check.py` (Zeilen 218–227, reproduziert) bei `dim K ≤ 2` keine und bei `dim K = 3` nur Typen `(5, 3)` und `(6, 3)` (stets `ℓ_c ≥ 2`). Im verdrehten Fall (`K = 0`) entfällt `α = 0` sofort. Damit ist `Σ_R R ⊗ W_{c,R}` direkt, `β = i + o`, `e = o − m`.
- **[H] O und O2:** Die Gruppenabbildung in den *formalen* äußeren Relationsraum `H_out` ist stets injektiv. Sind die inneren und äußeren Rechte je Farbe rechts direkt (insbesondere auch bei einer bloß gemischten Abhängigkeit), gilt (O) unverändert. Bei `t = 0, e = 2` und `Σ_c dim T_c > 2` sind die drei `T_c` die drei verschiedenen Geraden einer Ebene `H_out` mit Erzeugern `r_0 + r_1 + r_2 = 0`. Schreiben in physischen Farbkomponenten `r_0 = (0, v_0, v_0)`, `r_1 = (v_1, 0, v_1)`, `r_2 = (v_2, v_2, 0)` erzwingt `v_0 = v_1 = v_2 =: v ≠ 0` (`v = 0` widerspräche der äußeren Direktheit je Farbe). Käme `v` in zwei verschiedenen Farben jeweils in zwei Gruppen vor, läge `v` im Schnitt zweier Farbinnenräume, gegen `t = 0`. Also `Σ_{c,R} dim T_{c,R} ≤ 2 + 1 + 1 = 4`, d. h. `κ_out ≤ i + 4` (O2).
- **[H] Innere und äußere Abhängigkeit (`e′ = e − 1`):**
  - *Innerlich:* äußere Rechte je Farbe direkt, für die defekte Farbe trivial `Σ_R dim T_{d,R} ≤ 3 dim T_d`, also `κ_out ≤ i + 3e` (bei `e ≤ 1`).
  - *Äußerlich, verdreht:* `ℰ` injektiv, also hat die einzige äußere Einfarbenrelation `ρ_out` die Form `s ⊗ α` (`s ∉ L`) mit `α ≠ 0`.
  - *Äußerlich, ausgerichtet (gemischt voll/billig):* `ρ_out` ist direkt die affine Viererrelation der vollen Kollision mit `α ≠ 0`.
  - *Physische Injektivität:* Eine Gruppe in `c ≠ d` mit physischem Wert `0` müsste die formale Relation `ρ_out` in `d` allein liefern, also für `s ∉ L` den Wert `s ⊗ α` in `W_{c,R} ⊆ R ⊗ N` (`R ∈ L`) erzwingen — unmöglich bei `α ≠ 0`. Für `c = d` tragen die beiden anderen Außenfarben keine Abhängigkeit. Also `κ_out ≤ i + 3e′` bei `e′ ≤ 1`.
- **[H] Schärfer im verdrehten Fall (`κ_out ≤ i + 2e′`):** Aus `ρ_out` folgt `A ⊗ ⟨α⟩ ⊆ W_d` (die vier `s ∉ L` spannen `A`). Unterscheiden sich die formalen Lifts zweier Gruppen `R ≠ R′` in `c ≠ d` mit demselben physischen `v ∈ T′_{c,R} ∩ T′_{c,R′}` um `ρ_out` (`x′_s = x_s + s ⊗ α`, `y′_t = y_t`), so ergibt das Vertauschen eines Vertreters `s_1 ↦ s_1 + R + R′` in den beiden Gruppensummen `w_R + w̃_R ∈ W_{c,R} ⊆ R ⊗ N` und `w_{R′} + w̃_{R′} ∈ W_{c,R′} ⊆ R′ ⊗ N` die Identität `(w_R + w̃_R) + (w_{R′} + w̃_{R′}) = (R + R′) ⊗ α`. Wegen Unabhängigkeit von `R, R′` und Injektivität von `ℰ` folgt `w_R + w̃_R = R ⊗ α` und `w_{R′} + w̃_{R′} = R′ ⊗ α`. Beide liegen in `B_c ∩ (A ⊗ W_d)`, gegen `B^E ∩ (A ⊗ W_d) = B_d`. Der alte (O)-Dreischnitt trägt somit physisch und liefert `κ_out ≤ i + 2e′`.

**Präzisierung (Zeile 110, `α = 0`-Ausschluss bei zwei billigen ausgerichteten Kollisionen):**
Nach `Kt` für `T = span(k_1, k_2)` liegt kein äußeres reines `K`-Recht irgendeiner Farbe in `T` (sonst `f(T) + 1 ≥ 5 > 4`). Eine äußere Einfarbenrelation mit `α = 0` braucht wegen `f_1` mindestens drei (und wegen Parität in `K/T`, `dim ≤ 1`, genau vier) äußere reine Tensoren `s_i ⊗ (k_3 + t_i)` mit paarweise verschiedenen `t_i ∈ T` und `Σ t_i = 0`. Der Bericht springt direkt zu *„es gibt höchstens drei weitere reine `K`-Pfade“* — hier lohnt der kurze Zusatz, dass diese vier Tensoren tatsächlich **Rang 4** haben und von `⟨(P+Q)⊗k_1, (P+Q)⊗k_2⟩` unabhängig sind: `Σ_{i=1}^4 s_i ⊗ (k_3 + t_i) = (s_2 + s_4) ⊗ k_1 + (s_3 + s_4) ⊗ k_2 ≠ 0` (da die `s_i` verschieden und `k_1, k_2` unabhängig sind), und dieser Vektor in `B_d ∩ (A ⊗ T)` liegt nicht in `⟨(P+Q)⊗k_1, (P+Q)⊗k_2⟩` (für `d = 0` ist `D_0 ∩ (A ⊗ T) = 0`; für `d = 1, 2` ist `B_d ∩ (A ⊗ T) = ⟨(P+Q)⊗k_d⟩`). Damit ergibt sich wirklich Dimension `≥ 2 + 4 = 6 > 5 ≥ f(K)`. (Alternativ liefert `y_0` bzw. `p_0` bereits eine dritte unabhängige Dimension in `V ∩ (A ⊗ T)^3`, sodass für `A ⊗ (K/T)` von Dimension 3 nur noch höchstens zwei Dimensionen blieben.)

#### (e) §4: Slot-Test L2s mit K2s und seine Vollständigkeit

**Urteil: trägt.**

- **[H] Modell und Sonderformen:** Die Normierung der fehlenden Punkte auf `(0, 3, 3)` (`weak`) bzw. `(2, 3, 3)` (`extra`) deckt alle direkten verdrehten Lagen ab: bei `π′ = 2, extra` ist `(3, 3, 3)` wegen `γ_0 + γ_1 + γ_2 = 0 ⇒ k_0 + k_1 + k_2 = 0` gegen `Kt` verboten; bei `π′ = 3, extra` liegt die zweite ungerade Klasse an `Q = 2`, sodass der zusätzliche Punktort einer nichttransversalen Klasse nur `R = 3` (fehlend `Q = 2`) sein kann (bis auf `P ↔ Q`). In der ausgerichteten Lage (§6) werden drei billige Kollisionen (einschließlich `(3, 3, 3)`) bereits direkt durch `Kt` und X3 §4 geschlossen.
- **[H] Lokale Kernrelaxation und DP-Vollständigkeit:** In jedem Slot `(c, p)` hat der Raum der lokalen formalen Variablen (`l_1, …, l_t`, die nativen Lifts `z_d` und ggf. `k_c`) Dimension `≤ 4` (`t + n + special ≤ 4` in allen Aufrufen von `check.py`). Das Durchlaufen aller Unterräume `ker` von `𝔽₂^{t+n+special}` (mit `kbit ∉ ker` an Spezialslots) erschöpft alle möglichen linearen Abhängigkeiten im Slot. Alle Bedingungen — Frame-Zulässigkeit `M`, Mindestslotzahl 3 (`ss`), Mindestfarbzahl 2 bzw. 1 bei `onecolor` (`cs`), Unabhängigkeit von `H` modulo den speziellen `k_c` (`g`), Transversalität (`nn`) und `K2s`/Nichtreinheit (`zw`) — werden exakt als Bitmasken mitgeführt; die Zustandszusammenführung verliert keine Information.
- **[N] Tabelle und Gegenzeugen:** Alle fünf Zeilen der Tabelle in §4 stimmen exakt mit `ref/main.txt` überein (`weak`: `1, 2, 3, 2, 3`; `extra`: `0, 2, 4, 1, 3`; `onecolor`: `1, 3, 2`). Der direkte Quotienten-Gegenzeuge (`l = 292 = 4 ⊕ 32 ⊕ 256`, `z = 4`, `k_1 = 32`, `k_2 = 256`, Kapazitäten `[1, 1, 0, 0, 1, 1]`, Summe 4) verletzt (3) exakt (`z = k_1 + k_2 + l ∈ D_0 ∩ (A ⊗ span(k_1, k_2))`).

#### (f) §5: X3-ZW einschließlich der nichtdirekten Fälle

**Urteil: trägt.**

- **[H]/[N] Budget (`m = 15, h = 5`):** `π′ = 2`: `β = 27`, `s = (17, 17, 17)`, Minimalvektor `(8, 9, 9)` aus (1)/(2), Schlupf 1. Nichtdirekt: `(9, 9, 9)` mit `ℓ_0 = 1, t_0 = 1` (Gleichheit in (2): `18 + 2 − 3 = 17`) oder `(8, 10, 9)/(8, 9, 10)` mit `ℓ_{1/2} = 1, t_0 = 1` (Gleichheit in (1): `3·9 − 10 = 17`). `π′ = 3`: `β = 26`, `s = (18, 17, 17)`, Minimalvektor `(7, 9, 9)`, Schlupf 1. Nichtdirekt nur `(7, 10, 9)/(7, 9, 10)` mit `ℓ_{1/2} = 1, t_0 = 2` (Gleichheit in (1)). In allen nichtdirekten Fällen gilt damit `B^E ∩ (A ⊗ W_d) = B_d`, und `c_0` ist voll transvers. Im direkten `π′ = 3`-Fall ist `t_0 ≥ 1` erzwungen (`t_0 = 0 ⇒ β_0 ≥ 9 ⇒ β ≥ 27 > 26`).
- **[H] Drei einfache Orte einer verdrehten Klasse:** Die drei Kollisionskoeffizienten `α_i` liegen im eindimensionalen äußeren Relationsraum `{0, α}` und summieren sich zu `0`; somit gibt es entweder drei degenerierte Paare (Einfarbenrelation innen) oder genau ein degeneriertes Paar und zwei mit `α`. Ein rein gemischter Defekt kann daher keine dreipunktige Klasse besitzen.
- **[H] Direkt oder bloß gemischt:** Alle drei Linien `t = 0, 1, 2` (`π′ = 2`, außen `14, 13, 12`, innen `≤ 1, 2, 4`) und `t = 0, 1` (`π′ = 3`, außen `12, 11`, innen `≤ 2, 3`) bleiben `≤ 16 < 17`.
- **[H]/[N] Rein äußerer Defekt:**
  - `π′ = 2`: Schärferes `O2` gibt außen `≤ 12` (`t = 0, e′ = 1`) bzw. `≤ 11` (`t = 1, e′ = 0`). Defekt in `0`: bereits `L2s` genügt. Defekt in `1`: `non_direct.py` ergibt innen `4, 2, 2, 3` (`t = 0`) und `5, 4, 4, 4` (`t = 1`), also gesamt `≤ 16 < 17`.
  - `π′ = 3` (`t = 0, e = 1`, außen `≤ 10`): Bei zwei Orten der defekten Farbe `1` ist in jedem der sechs Frames höchstens ein Paar möglich (innen `≤ 6`). Bei drei Orten mit einem degenerierten Paar: bei fehlendem `R = 3` fallen `(3, 1, 2)` und `(3, 2, 1)` (Summe `0 + 0 + 1 + 2 + 1 + 2 = 6`); bei fehlendem `Q = 2` (oder symmetrisch `P = 1`) fällt `(3, 1, 2)` und im Frame `(1, 3, 2)` (und sogar `(2, 3, 1)`) schließen sich `(0, 1)` und `(0, 2)` gegenseitig aus, sodass die eigene Nachrechnung **[N]** sogar `≤ 5` (`1 + 1 + 1 + 1 + 0 + 1`) liefert — noch schärfer als die angegebenen `≤ 6`. Gesamt überall `≤ 16 < 17`.
- **[H]/[N] Rein innerer Defekt:** Außen `i + 3e`. Bei zwei Orten in `c_1, c_2` liefern die `onecolor`-Läufe `1 + 14 = 15`, `3 + 12 = 15` (`π′ = 2`) und `2 + 11 = 13` (`π′ = 3`). Bei drei Orten in `c_1` und `t = 1` liegt die einzige innere Relation `l_0 = k_{1,P} + k_{1,Q} + k_{1,R}` ganz in Farbe `1`, passt also in keinen Frame und lässt Paar `(1, 2)` nirgends schließen; da `c_0` voll transvers ist, verbleiben höchstens `2` (`π′ = 2`, nur `p_0 = 1`) bzw. `4` (`π′ = 3`, `p_0 ∈ {1, 2}`) innere `Ω` — gesamt `≤ 16` bzw. `≤ 15`. Bei `t = 2` (`π′ = 2, e = 0`) liefert `inner_loss.py` innen `3`, außen `12`, gesamt `15 < 17`.

#### (g) §6: X3-ZA

**Urteil: trägt.**

- **[H] `h = 5`:** `K = 0`, zwei volle Kollisionen kosten `12 + 12 + 8 = 32 > 30`.
- **[H] Beide voll (`h = 4`):** `m = 13, 14` fallen unmittelbar an (1) + `β_1, β_2 ≥ 10`. Bei `m = 15` erzwingt die Summe `(7, 10, 10)` (`π′ = 2`) bzw. `(6, 10, 10)` (`π′ = 3`). Wegen `dim D_c = 11 ≤ 12` fixiert `P2` beide Orte auf `{P, Q} ⊂ L`. L-SKl (2) (mit Präzisierung aus (b)) ergibt `s_0 = 17 > 2·7 + 2 = 16` bzw. `s_0 = 18 > 2·6 + 4 = 16` — insbesondere fällt `(6, 10, 10)`.
- **[H] Beide billig, große Kernanteile:** `m = 13` scheitert an `Kt` (`4 > f(K) + 1 ≤ 2`). Bei `m = 14` sind beide Anteile genau `2`. Bei `m = 15` erzwingt ein Anteil `≥ 4` exakt Kernanteile `(0, 4, 2)`: `Σ dim D_c = 30`, `Σ dim U_c = 24 = dim(S ⊗ N)`, also gilt X3 (9) (`O ≤ 16`). Wäre `α = 0` an einem festen `Ω`-Rahmen, folgte aus `D_0 ∩ (A ⊗ K) = 0` erst `r_0 = 0`, dann `r_1 = r_2 ∈ ⟨k_2⟩`, was über `Kt` an `T = ⟨k_2⟩` (`1 + 2 = 3 > 2`) auf `r_1 = r_2 = 0` führt; also `|Ω| = 17 ≤ O ≤ 16`.
- **[H]/[N] Beide billig, Anteile `≤ 3`:** Beide kollinear, `P2` gibt `{P, Q} ⊂ L`. Farbe `0` hat `dim D_0 ≤ 10 < 11` (keine volle Kollision); eine billige Kollision in `0` führte auf drei billige Farben, ausgeschlossen bei `m = 14` (`6 > 4`) und `m = 15` (X3 §4 mit drei unabhängigen `k_c` aus `Kt`, unabhängig von der Lage der fehlenden Punkte). Die Minimalvektoren `(7, 8, 8)` (`m = 14`) und `(8, 9, 9)/(7, 9, 9)` (`m = 15`) erlauben höchstens eine Nichtdirektheit `ℓ_c = 1`, also `β = i + o`. `j ≥ 2h + 2 = 10` und `j ≤ 2h + dim K` (`10` für `m = 14`, `10/11` für `m = 15`). Die Behandlung wegfallender nativer Lifts (`n = 0, 1` bei `m = 15, j = 10`) und des `weak`-Tests bei Einfarbenverlust ist korrekt. Die vier Maxima `13, 12, 15, 14` stimmen exakt mit `budget()` in `ref/main.txt` überein.

#### (h) §§7–8: gemischte Ränder und die Lage mit drei gleichen Punkten

**Urteil: trägt.**

- **[H] §7, `m = 13` und `m = 14, π′ = 3`:** `m = 13` fällt an `6 + 10 + 8 > 23` bzw. `5 + 10 + 8 > 22`. Bei `m = 14, π′ = 3` bleibt nur `(6, 10, 8)` (billiger Kernanteil `≤ dim K = 2 ≤ 3`), `P2` und (2) geben `s_0 = 17 > 2·6 + 4 = 16`.
- **[H] §7, `m = 14, π′ = 2`:** Nur `(7, 10, 8)`, `ℓ_1 = 1` (äußere Viererrelation, `k_* ∈ K ∖ 0`), `j ∈ {9, 10}`, `e ≥ 1`, höchstens 4 aktive innere Paarwerte (`p_0 = 2` ist tot). Für `j = 10, e = 1` gilt `≤ 14`; für `j = 9, i = 10, e = 1` gilt `≤ 15`; für `j = i = 9, e = 2` ist `V_inner ∩ K = ⟨k⟩`, sodass `k_* ≠ k` wegen `w_P + w_Q = w_R + k_* ∉ V_inner` mindestens einen `(1, 2)`-Paarwert kostet (`≤ 15`). Es bleibt tatsächlich nur `j = i = 9, e = 2, k_* = k`.
- **[H] §7, `m = 15` mit billigem Kernanteil `≤ 3`:** `(7, 10, 9)` bzw. `(8, 10, 9)`, volle Farbe mit exakter SKl-Gleichheit `17 = 3·9 − 10`, also `B^E ∩ (A ⊗ W_voll) = B_voll`, woraus `k_* ≠ k` folgt (`k_* ∈ W_voll`, während `k` den reinen Pfad in der billigen Farbe liefert).
  - `π′ = 3`: `j = 10` gibt `i = 10, t = 0, e = 1`, `≤ 10 + 6 = 16`. Bei `j = 9` ist `k_* ∉ V_inner`, etwa `w_P ∉ V_inner`; dann fällt `(3, 1, 2)`, und `(2, 1, 3)` (erzwingt `z_b ∉ V_inner`) sowie `(2, 3, 1)` (erzwingt `z_b ∈ V_inner`) schließen sich aus; höchstens 4 aktive Paarwerte (`≤ 16` für `t = 0, e = 2`; `≤ 15` für `t = 1, e = 1`).
  - `π′ = 2`: `j = 11` (`≤ 15`), `j = 10, i = 11` (`≤ 16`), `j = i = 10, e = 2, k_* ∉ V_inner` (`≤ 16`). Bei `j = 9, t = 2, e = 1` (`outer ≤ 11, inner_active ≤ 3`) können zwei verschiedene `S_3`-Frames höchstens einen Slot teilen, also hat die Summe zweier 3-Slot-Relationen mindestens vier Slots; damit trägt die zweidimensionale `H` höchstens Rang 2 über alle Frames (`inner ≤ 5`, gesamt `≤ 16`). Offen bleiben exakt `j = i = 10, e = 2` (`k_* ∈ V_inner`) und `j = 9, (t, e) ∈ {(0, 3), (1, 2)}`.
- **[N]/[H] §7, `m = 15` mit billigem Kernanteil `≥ 4`:** Die drei offenen Tripel `(6, 10, 10), (6, 11, 9), (7, 10, 9)` bzw. `(7, 10, 10), (7, 11, 9), (8, 10, 9)` stimmen mit `ref/main.txt` überein. Das Gegenbeispiel `w = (1, 0, 0, 3, 3, 2, 2)` bei `dim K = 2, P = 4, Q = 6` wurde unabhängig nachgerechnet: gültige affine Relation, paarweise verschiedene reine Werte `[1, 3, 2]`, einfache Orte exakt `{1, 4, 6}` mit `1 ∉ span(4, 6)`.
- **[H] §8 (drei gleiche `Y`-Punkte, `π′ = 2`):** Liegt der einzige einfache Nichtnullort aller drei Farben bei demselben `P`, sind alle `Ω` inaktiv (`ρ_c ∈ W_c`). Da die zwei sichtbaren `Y` bereits eine Basis von `D` bilden, hat jedes Element von `C_vis ∩ ker` Koeffizient `0` auf beiden `Y` und besteht nur aus `Ω`. Daher `3m − β − 1 ≤ 3w_c − β_c ≤ 2β_c`, was `m = 13` ausschließt (`24 > 23`) und für `m = 14/15` exakt `(9, 8, 8)` bzw. `(9, 9, 9)` mit `w_c = β_c` erzwingt.

#### (i) Kodierung: `check.py`, `non_direct.py`, `inner_loss.py` und Gegenproben

**Urteil: trägt mit Präzisierung.**

- **[N] Vollständige Reproduktion:** `PYTHONSAFEPATH=1 sh erkundung/char2-allgemein/chatgpt-f2-x-drei-zwei/run.sh` läuft in dieser VM mit Exitcode 0 (Laufzeit `real 2m5.730s`, `user 2m1.877s`, ein Kern) und liefert `Referenzvergleich: alle identisch` für `main.txt`, `outer.txt` und `inner.txt`.
- **[H] Übereinstimmung Code ↔ Bericht:**
  - `check.py`: `cheap()` prüft `f_1` auf den fünf reinen Werten und Nichtreinheit beider Endpunkte; `locus_stats(2)` prüft alle sieben Punkte auf einfache Repräsentierbarkeit modulo `pu`; `twist()` kodiert die lokalen Kerne (`subspaces(t + n + special)`), `M`, `nn`, `sp`, `cs`, `g` und `zw` exakt wie in §4 beschrieben; `budget()` bildet `I`, `J` und alle drei Defektarten (`direct_or_mixed`, `inner`, `outer`) korrekt ab; `one_dim_counter()` prüft unabhängig den `K2s`-Gegenzeugen `l = 292, z = 4`.
  - `non_direct.py`: importiert die Hilfsfunktionen sauber per `exec` aus dem ersten Block von `check.py`. Bei `cheapR = 0` (`t = 1`) wird `subspaces(5)` durchlaufen (vollständig bis Dimension 5); `nn` prüft nur `z_0` (Bit `1 << t`), `zw` prüft Nichtreinheit für alle beliebigen Lifts sowie `K2s` für `z_0` und `c_0`-Slots bei `cheapR ∈ {1, 2, 3}`. `outer bound` ist korrekt `12` (`t = 0`) bzw. `11` (`t = 1`).
  - `inner_loss.py`: kodiert `H_0 = 14 = k_{1,P} + k_{1,Q} + k_{1,R}` korrekt (`c == 1 and b & 1` schaltet `kbit = 4`), `g` schließt `l_1 ∈ span(k_{1,P}, k_{1,Q}, k_{1,R}, k_2)` aus, `Ts` enthält alle neun Nichtnullvektoren aus den drei Zweiräumen `span(k_{1,p}, k_2)`.
- **[N] Gegenproben:** Alle drei Gegenproben im Lauf reproduziert:
  1. `cheap(1, True)` (ohne `f_1`) → `[((2, 1), 21), ((3, 1), 42)]`.
  2. `twist(2, 1, "weak", True, False)` (ohne `K2s`) → `inner 4, outer 13, total 17`.
  3. `one_dim_counter()` → `292, 4, inner capacity 4, [1, 1, 0, 0, 1, 1]`.

**Präzisierungen (Codestil, ohne Einfluss auf das Ergebnis):**
1. Zahlreiche Prüfungen (`check.py:16,153,188,213,225,240`, `non_direct.py:77`, `inner_loss.py:58`) nutzen `assert`, würden also unter `python3 -O` entfallen (`run.sh` nutzt normales `python3`).
2. In `check.py:165–168` (`n_override` für `n = 0, 1`) wird für `t = 0, 1` mit `pi = 3` aufgerufen, sodass die ausgegebenen `outer`/`total`-Spalten nur für `π′ = 3` gelten (die nach `budget()` übertragenen `inner`-Werte sind unabhängig von `pi`).

---

### Zu 2: Astra (`erkundung/moonshots/astra-verdrehung.md`)

#### (j) §§1–3: `a ≥ 2` auch bei Verdrehung, sowie `a = 2, h* = 0 ⇒ j = 1` und Dichotomie

**Urteil: trägt mit Präzisierung.**

- **[H] Keine Rang-1-Matrix in `(S_s)_{K̄}` (§2):** Die Zerlegung der Stellen in `I_1 = {w · (p + sq) = 0}` und `I_2 = {ξ(u + sv) = 0}` liefert nach Einführung einer unabhängigen Variablen `t` (mit Kontraktion `(w_s, s w_s)` links und `(t ξ_t, ξ_t)` rechts, passend zur Reihenfolge `(v_i^T, u_i^T)` in `B_i`) links `0` und rechts `(s + t)(w_s ⊗ ξ_t) ≠ 0`. Folglich hat jedes nonzero `G ∈ (M_s)_{K̄}` Rang 3 (bei Rang 2 liefert `[w]_× G` für `0 ≠ w ∈ im G` Rang 1; bei Rang 1 ein `w` außerhalb `im G`).
- **[H] Kernlemma (§2):** Aus `[w]_× G = Σ_i [v_i]_× G_i` folgt nach Linksmultiplikation mit `w^T` in Charakteristik 2 `Σ_i (w × v_i)^T G_i = 0`. Bei `ρ = 0` sind alle `v_i ∥ w`; bei `ρ = 1` gilt dies außerhalb von `(span{r_i})^⊥`, das höchstens eine Gerade ist (bei `dim span{r_i} = 1` hätte eine nichttriviale Kombination in `M_s` einen Linkskern, gegen Rang 3). In jeder gewöhnlichen Richtung ist `G ≡ w ⊗ ξ (mod M_s)` mit `w^⊥ ⊗ ξ ⊆ L_{K̄}`, das `(S_s)_{K̄}` trivial trifft; daher `rk C_G = rk π_G = 2`. Insbesondere gilt immer `rk C_G ≥ 2`.
- **[H] `a ≥ 2` (§2):** Bei `a ≤ 1` gilt `ρ = 0` (aus `ρ > 0 ⇒ ρ < a`) und `dim(L_K / B_s) = a + h* ≤ 2` (für die sechs Profile mit `h* ≤ 1`). Jedes `G ∈ T \ M_s` hätte `rk C_G = 2`, also eine gewöhnliche Kerngerade, gegen `a ≤ 1`. Somit `j = 0`, `n = n_0`, `6n_0 = 2(m + 1 − h*) ≥ 2m > 2m − 1`, gegen AZ §5 (`a ≥ 3`).
- **[H] `j ≤ 2` bei `h* ρ = 0` und `j ≤ 3` bei `h* = 1, ρ = 1` (§3):** Das Eigenwertargument für einen Raum aus `2 × 3`-Matrizen konstanten Ranges 2 über `K̄` ist vollständig schlüssig. Bei `h* = 1, ρ = 1` ist `D = ker(G ↦ C_G(w_0))`, die Abbildung `[G] ↦ (w_0 × v_i)_i` ist wegen `dim Kos = 3n` wohldefiniert in die eindimensionale Relation `K̄ · (r_i)_i`, ihr Kern `D_0` hat Kodimension `≤ 1` in `D` und Dimension `≤ 1` (Eigenwertargument auf `2 × 2`). Fortsetzung einer Linearform auf `Q = T_{K̄}/(M_s)_{K̄}` gibt `Q′` der Kodimension `≤ 1` mit `Q′ ∩ D = D_0`, worauf überall `rk π_G = 2` gilt ⇒ `dim Q′ ≤ 2 ⇒ j ≤ 3`.
- **[H] `a = 2, h* = 0 ⇒ j = 1` (§3):** Bei `j ≥ 2` hat `ψ : A_{K̄} ⊗ U_lift → L_{K̄}` Kerndimension `3(n + 2) − (3n + 2) = 4`. Zwei unabhängige Klassen können keine Kerngerade teilen (`2 × 2`-Argument). Die drei quadratischen Minoren des Büschels sind linear unabhängig (sonst lägen alle Kerngeraden in einer festen Ebene `P = α^⊥`; die Einschränkung wäre ein Rang-1-Büschel ohne gemeinsamen Kern, also mit gemeinsamem Bild `⟨u⟩`, wodurch die dritte Spalte modulo `⟨u⟩` für einen Parameter verschwände). Nach Basiswechsel `w(t) = (1, t, t²)`; die fünf Vandermonde-Potenzen `1, t, t², t³, t⁴` in `w(t) w(t)^T` bleiben nach Tensorieren mit beliebigen `ξ_t ≠ 0` unabhängig (für alle bis auf höchstens einen Ausnahmewert `t` existiert `G̃_t = w(t) ⊗ ξ_t ∈ U_lift`), Widerspruch zu `dim ker ψ = 4`.
- **[H] Dichotomie (§3):** Die Kerngerade `⟨κ⟩ ⊆ A ⊗ T` ist binär (`3j − 2 = 1`). Existiert ein Rang-1-Element `w ⊗ ξ ∈ T_{K̄}`, liefert `w ⊗ w ⊗ ξ ∈ K̄ · κ` eine binäre Rang-1-Matrix. Sonst hat `κ` `A`-Rang 3 (Rang 1 gäbe Rang-1-Matrix; Rang 2 gäbe nach Basiswechsel zwei Matrizen mit dritter Zeile null, deren Spann die Hyperebene `M_s` nichttrivial schnitte, gegen Rang 3), sodass `Z(x) = [G_1 x, G_2 x, G_3 x]` symmetrisch ist. `span(G_1, G_2, G_3) ∩ M_s` entspricht einer Ebene `b^⊥` (nicht ganz `A_K`, gegen `dim Kos = 3n`). Für `l ∦ b` und Dualbasis mit `l^T = e_1^T, b^T = e_2^T` annulliert `l^⊥ × b^⊥` die Einträge `(2, 1), (2, 3), (3, 1), (3, 3)`, und Symmetrie erzwingt auch `(1, 2) = (3, 2) = 0`; es bleiben exakt `⟨l l^T, b b^T⟩` (auch in Charakteristik 2).

**Präzisierungen:**
1. (§2, Zeile 33) Bei `w, ξ` über einer algebraischen Erweiterung `L/𝔽₂(s)` sollte kurz benannt werden, dass `L` über `s ↦ s` und `s ↦ t` zweimal in einen gemeinsamen Körper über `𝔽₂(s, t)` eingebettet wird.
2. (§2, Zeile 54) Explizit `h* ≤ 1` als Voraussetzung für `a + h* ≤ 2` nennen (beim 79er mit `h* = 2` ist `a = 0` möglich).
3. (§3, Zeile 62) Kurz festhalten, dass für `[G] ∈ Q′ \ D` (`C_G(w_0) ≠ 0`) nicht nur `rk C_G = 2` mit gewöhnlicher Kerngerade, sondern auch `rk C_G = 3` (surjektiv auf `L/B_s`, also auch auf `L/S_s`) `rk π_G = 2` liefert.
4. (§3, Zeile 68) Bei `M_1 = C_{G_1}|_P` und `M_2 = C_{G_2}|_P` kurz erwähnen, dass sie linear unabhängig sind (sonst verschwände `C_{G_1 + λ G_2}|_P`, also `rk ≤ 1`).

#### (k) §§2–4: binäre Hülle `T`, `j ≤ 3`, `n − n_0 ≤ 2j` und unverdrehter Rest (nur 15.10)

**Urteil: trägt mit Präzisierung.**

- **[H] `T` und `n − n_0 ≤ 2j` (§2):** `T` (Spanne der Polynomkoeffizienten einer nennerfreien Basis von `M_s`) erfüllt `[A]_× T ⊆ L` und `j = 0 ⇔ n = n_0`. Wählt man aus den Gleichungen `(p + sq) × G(u_i + sv_i) = 0` (Polynome vom Grad `≤ 2` in `s`) genau `j` über `K` unabhängige skalare Zeilen, die `M_s` in `T_K` ausschneiden, so schneiden deren höchstens `3j` binäre Koeffizientenzeilen auf `T` genau `T ∩ M_s = M_0` aus. Daher `(n + j) − n_0 ≤ 3j`, also `n − n_0 ≤ 2j`.
- **[H] `dim D ≤ a − u` (§4):** Aus `|Y_c| ≤ dim W − dim W_c` und `|Y| = 2 dim W − a + u` folgt `Σ_c dim W_c − dim W ≤ a − u`. Die Summenabbildung `σ` auf `W̄_0 ⊕ W̄_1 ⊕ W̄_2` (nach `ξ`) hat Bild `D` und tötet `W̄`.
- **[H] `a = u = 3` (§4):** `D = 0`, also verschwinden alle `Y`-Produkte; jedes `Ω` hat exakt zwei aktive Kanäle, die sein Produkt in `⟨3, 2, 1⟩` eindeutig bestimmen (`R = 6`, also `≥ 6` aktive Nichtnullpfade, `dim V̄ = 3`). Keine Kanalprojektion ist null (sonst alle rechten Faktoren gleich, Rang `≤ 3`). Es braucht mindestens zwei zweidimensionale Kerne `K_c`; diese sind verschieden (sonst drei inaktive Vektoren, nur `4 < 6` aktiv) und schneiden sich in einem inaktiven Nichtnullvektor. Also liefert jeder höchstens `2` aktive Vektoren, sodass auch der dritte Kern eine Ebene ist. Alle drei Kanalbilder sind Geraden, womit in `⟨a_0⟩ × ⟨a_1⟩ × ⟨a_2⟩ ≅ 𝔽₂³` nur `3 < 6` Vektoren genau zwei aktive Kanäle haben.
- **[H] `a = 3, u = 2` (§4):** Erzwingt `dim D = 1` und `dim V̄ = 2` (`⟨2, 2, 1⟩`, Rang 4). Ein Nullpfad erzeugt kein Produkt. Zwei Einzeleinträge sind nötig: hätte nur `z_1` Gewicht 1 und `z_2, z_3 = z_1 + z_2` Gewicht 2, hätten `z_2, z_3` denselben Zweierträger, und die Differenz ihrer Produkte (sowohl für Träger `{0, 1}` als auch für `{0, 2}` geprüft) wäre bereits eines der beiden Produkte zu `z_1` — Gesamtrang `≤ 3 < 4`. Unabhängigkeit der Außenwerte der zwei Einzeleinträge ist ebenfalls korrekt.
- **[H]/[N] Unverdreht ⇒ `3n ≤ m` und Profiltafel:** Aus `Σ_j w_j^T G_j = 0` folgt `(p_i × q_i) × Σ_j η_j w_j = 0` auf ganz `Ω`; nach AZ §5 Schritt 1 spannt `(p_i × q_i) ⊗ η_i` ganz `A ⊗ H_0`, also alle `w_j = 0`, d. h. `3n_0 ≤ m`. Damit fallen `E₁₁, 14.7, 14.8` (`h* = 0 ⇒ 3n = m + 1 > m`). Für `C₁₂, 15.9` (`h* = 1, d = 1 ⇒ a ≤ 2`) schließt AZ §5 (`a ≥ 3` bei `6n_0 = 2m > 2m − 1`) den unverdrehten Fall aus. Für `15.10` (`h* = 1, d = 2 ⇒ a ≤ 4`) bleiben wegen `u ≥ 2`, `a ≥ 3`, `u ≤ a` und Ausschluss von `(3, 3)` exakt `(a, u) = (3, 2)` oder `a = 4, 2 ≤ u ≤ 4`.

**Präzisierungen:**
1. (§4, Zeile 86) Kurz begründen, warum `dim(W̄_0 ⊕ W̄_1 ⊕ W̄_2) − dim W̄ ≤ dim(W_0 ⊕ W_1 ⊕ W_2) − dim W`: die Surjektion `W_0 ⊕ W_1 ⊕ W_2 ↠ W̄_0 ⊕ W̄_1 ⊕ W̄_2` induziert eine Surjektion auf den Quotienten modulo `W` bzw. `W̄`.
2. (§4, Zeile 90) Kurz ausschließen, dass zwei zweidimensionale Kerne gleich sind (`K_0 = K_1` ergäbe drei inaktive Vektoren, also höchstens vier aktive).

#### (l) §5: Gruppendefekt als gemeinsame Belegung aller sieben Punkte und Schranke mit Zusatzterm

**Urteil: trägt mit Präzisierung.**

- **[H] `e_c ≤ t_c + 4c_0` und `6t_c ≤ r_c`:** Nach §4 hat `F : X → A ⊗ H_0` vollen Zeilenrang `3n_0`, also `c_0 = dim ker F = m − 3n_0`. Auf `Ω`-Gruppen gilt `F(G_{P,c}) = P ⊗ H_{P,c}`. Eine Relation `Σ_P P ⊗ x_P = 0` (`x_P ∈ G_{P,c}`) geht unter `id_A ⊗ F` in `Σ_P (P P^T) ⊗ h_P = 0` in `Sym_3(𝔽₂) ⊗ H_0` über. Da die sieben Quadrate `P P^T` `Sym_3(𝔽₂)` (Dimension 6) aufspannen mit einziger Relation ihrer Gesamtsumme, sind alle `h_P = h ∈ ⋂_P H_{P,c}` gleich. Der Kern dieser Zuordnung besteht aus `{(x_P) ∈ (ker F)^7 : Σ_P P ⊗ x_P = 0}`, der Dimension `(7 − 3) c_0 = 4c_0` (die sieben Punkte spannen `A` auf). Damit `e_c ≤ t_c + 4c_0`. Ferner enthält `Σ_P P P^T ⊗ H_{P,c}` den Raum `Sym_3(𝔽₂) ⊗ ⋂_P H_{P,c}` der Dimension `6t_c`, also `6t_c ≤ r_c`. Bei `c_0 = 0` ist `F` bijektiv und jedes `h ∈ ⋂_P H_{P,c}` hebt sich eindeutig zu `x_P = F⁻¹(P ⊗ h)`, also `e_c = t_c`.
- **[H]/[N] `6e_tot ≤ 2m − 1 + θ` und `6(e_tot − dim Σ_c ⋂_P H_{P,c}) ≤ θ` (unverdreht, `m = 3n`):** Die erste Ungleichung folgt direkt aus Summieren von `6t_c ≤ r_c ≤ dim D_c`. Für die zweite gilt: ist `H_c = ⋂_P H_{P,c}` und `I_c = Sym_3(𝔽₂) ⊗ H_c ⊆ D_c` (nach Identifikation über das bijektive `F`), so hat der Kern der Summenabbildung `σ : D_0 × D_1 × D_2 → V_0 = D_0 + D_1 + D_2` die Dimension `Σ dim D_c − dim V_0 = (dim V + θ) − (dim D_s + e_0) = θ + g − e_0` (da `D_s ⊆ (V_0)_K`). Bei `g = 0` ist das `θ − e_0 ≤ θ`. Die Einschränkung auf `I_0 × I_1 × I_2` hat Kerndimension `6(Σ dim H_c − dim Σ H_c) = 6(e_tot − dim Σ H_c) ≤ θ − e_0 ≤ θ`. (Stichprobe am 79er `3x2x16-r79-gf2.json` **[N]**: `g = 0, θ = 0, dim V = 31, dim(D_0 + D_1 + D_2) = 31, dim ker σ = 0`.)

**Präzisierung (Zeile 104):**
Der Grund, warum der Kern der Summenabbildung `σ : D_0 × D_1 × D_2 → E` bei `g = 0` Dimension `≤ θ` hat, sollte kurz ausgeschrieben werden (`D(s) ⊆ (D_0 + D_1 + D_2)_K = (V_0)_K ⇒ dim V_0 ≥ dim V − g ⇒ dim ker σ = θ + g − e_0 ≤ θ`), damit die Summenabbildung `d_0 + d_1 + d_2` nicht mit der generischen Auswertung `(1 + s)d_0 + (s + s²)d_1 + s d_2` verwechselt wird.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Dots `SKl`, `L-SKl` und `Kt` sind direkt auf Astras Seite `h* ≤ 1` anwendbar (vermutet).**
   `SKl` und `L-SKl` verlangen weder `n = 4` noch `h* ≥ 2`, sondern nur `g = 0` und eine Paarbasis; sie greifen daher in allen sechs Profilen `E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10` unabhängig von `n − n_0`. Auch `Kt` (`Σ dim(D_c ∩ (A ⊗ T)) ≤ f(T) + θ`) gilt für beliebige `n`. In Astras `a = 2, h* = 0, j = 1`-Dichotomie erzeugt die erste Alternative (`w ⊗ ξ ∈ T`) eine feste Zweierfläche `w^⊥ ⊗ ξ ⊆ L \ S_s`, die als rechtsgebundener Defekt gegen `O`/`O2` bzw. die `Ω`-Gruppendimensionen laufen könnte.

2. **Brücke zwischen Astras symmetrischer Familie (`j = 1`) und Dots affiner Kollisionsanalyse (vermutet).**
   In der zweiten Alternative von Astra §3 (`Z(u_i + s v_i) ∈ ⟨l l^T, b b^T⟩` für `l ∦ b`) ist auf jeder `Y`-Stelle `l = P ∈ A ∖ {0}` konstant. Eine Kombination mit Dots affinem Konstantenvektor `k_*` (bzw. mit der Punktträgerreduktion `P2`) könnte die symmetrische Familie in den Profilen `E₁₁, 14.7, 14.8` stärker einschränken als die bloße Transporterzählung.

3. **Astras `Sym_3(𝔽₂) ⊗ H_0`-Gruppenrechnung gegen Dots verbleibende `Rest 1`-Ränder (vermutet).**
   Im offenen Rand `m = 14, π′ = 2, β = (7, 10, 8), j = i = 9, e = 2, k_* = k` (nur eine fehlende Einheit) ist `h = 4`, `c_0 = 2`, und `ℰ` ist vollständig ausgerichtet. Die gemeinsame Einbettung der sieben äußeren Gruppenräume in `Sym_3(𝔽₂) ⊗ H_0` aus Astra §5 könnte zusammen mit der exakten `SKl`-Schnittgleichung der vollen Farbe die fehlende Bindung im `e = 2`-Außenraum liefern (analog für `m = 15, π′ = 2, e = 3` mit `c_0 = 3`).
