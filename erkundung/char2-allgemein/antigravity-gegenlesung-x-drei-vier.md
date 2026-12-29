Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Satz, Teil IV

**Auftrag:** `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-x-drei-vier.md` (`antigravity-gegenlesung-x-drei-vier`).
**Gegenstand:** `erkundung/char2-allgemein/chatgpt-f2-x-drei-vier.md` samt Prüferordner `erkundung/char2-allgemein/chatgpt-f2-x-drei-vier/` (`palette.cpp`, `triple.cpp`, `five.cpp`, `inner.py`, `twist_collision.py`, `cheap.py`, `twistmodel.py`, `probe.py`, `run.sh`, `README.md`, `SHA256SUMS`, `ref/`).
**Lesestand:** `main` bei `cebf557` (Merge #2198).
**Eingänge zum Nachschlagen:**
- Teile I bis III (`chatgpt-f2-x-drei-satz.md`, `-zwei.md`, `-drei.md`) mit den drei Antigravity-Gegenlesungen (`antigravity-gegenlesung-x-drei.md`, `-zwei.md`, `-drei.md`);
- `chatgpt-14-3-h6-sechzehn.md` samt Opus’ Gegenlesung `opus-gegenlesung-dot-h6-theta-eins.md` (#2098);
- `opus-14-3-h6-abgleich-x-drei.md`;
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md`, `chatgpt-13-3-pi-zwei-schluss.md`, `chatgpt-13-3-pi-drei.md`, `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`, `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`.

**Kennzeichnung:** **[H]** selbst Schritt für Schritt nachvollzogen, **[N]** mit eigenem Aufruf nachgerechnet, **[Ü]** aus den genannten Quellen übernommen.
**Statuswörter:** Es werden ausschließlich die zugelassenen Statuswörter (`vermutet`, `behauptet`, `geprüft`, `widerlegt`, `aufgegeben`) verwendet. In Teil 2 steht ausschließlich Vermutetes.

---

## Kurzübersicht

| Punkt | Abschnitt | Urteil | Kernbemerkung |
|---|---|---|---|
| (a) | §1: maximale `Y`-Paarbasis (§1.1), Tupeltafel (§1.2) | trägt mit Präzisierung | Alle 9 Rest-2-Kombinationen und die `δ`-Typen sind vollständig; kurze Klärungen zu `(1, 0, 1)` bei `π′ = 3, 4` sowie zu `dim D_Y = π′ − u` und `t_Y = π′ − 1 − q` |
| (b) | §2: Satz `K12`, exakter `H`-Raum, Werkzeug-Audit | trägt mit Präzisierung | `K12` und exakter `H_v`-Raum tragen; `dim L = 2` gilt bei `σ ≠ 0` bereits direkt, und bei `σ = 0` sollte `ℓ_c ∧ φ(ρ_c) = 0` für *alle* `φ ∈ H_v` explizit genannt werden |
| (c) | §3: Paletten, `QK`, Vollständigkeit des Palettenscans | trägt | Bahnnormierung unter `GL₃(𝔽₂) × S₂`, `maps`-Aufzählung, Bitlayout von `qr` und `(QK)` stimmen ohne Lücke |
| (d) | §4.1: Kernanteile, kombinierter Mindestpreis, reine `K`-Relation | trägt mit Präzisierung | Alle Schranken tragen einschließlich `ρ_K ≤ 1` bei `dim K = 3`; Präzisierung zu nichtidentischen Vertretern bei `maxocc ≥ 3` und zu `k_c^D ≥ 3` bei `ncoll = 2`, gleichem `α` |
| (e) | §4.2: Satz `N(11,7,8)`, Reduktion, `triple.cpp` und `five.cpp` | trägt | Quotient `N′ = N/⟨a⟩`, Bahnüberdeckung `730.541`/`91`, Pruning (`t == 1 \|\| b.r > 0`) und Sättigungsvergleich in `five.cpp` sind schlüssig |
| (f) | §4.3: Griesmer-Anschluss und Nullpreis | trägt mit Präzisierung | `capGr`, direkter `O_α`-Preis, `α`-Nullpreis und `no-n2r`-Entbehrlichkeit stimmen; kurzer Verweis auf `(d).2` für `kkmin ≥ 2, ks = 2` und auf `k ≥ 1` bei `5k − 1` |
| (g) | §5: ebenes Paarpaket, maximaler lokaler Quotient, `inner.py` | trägt | Zehn-Slot-Quotient, Vorab-Einprägung der `zeros`, `GL(H)`-Normierung (`f == g` bei `zneed = 2`, drei verschiedene Rahmen bei `zneed = 3`) und Zählungen `1 / 384 / 884.736` sind exakt |
| (h) | §6: `O_f`, affine Verdrehungsrelation, `Inner0` | trägt mit Präzisierung | `O_f`, `twist_collision.py` (abgeglichen mit `tc` in `palette.cpp`) und `Inner0` tragen; Begriffskorrektur „Ausgabetensoren“ → `τ(E)` bei `twistmodel.py` und kurzer Verweis zu `O2` |
| (i) | §7: Umsetzung in `palette.cpp` und Tafel bei `m = 13, 14` | trägt | Vollständige Umsetzung der notwendigen Bedingungen aus §§3–6; `no-n2r` bytegleich; alle Tafelwerte, `58` `SIG14`- und `16` `PAL15`-Zeilen stimmen mit `ref/` überein |
| (j) | §8: Reduktion auf vier Sechzehnertypen, Anschluss an F, G, H | trägt mit Präzisierung | Alle `58` `SIG14`-Zeilen reduzieren sich auf die vier Typen, deren Voraussetzungen für F, G, H erfüllt sind; Aktualisierungshinweis auf Opus’ Gegenlesung #2098 (`R5`–`R7`) |
| (k) | Prüferordner `run.sh`, Referenzen, Gegenproben | trägt | Rückgabecode `0`, Laufzeit `5 min 28,879 s`, `SHA256SUMS` ok, alle 9 Referenzvergleiche und `no-n2r` identisch; Gegenproben zeigen das im Bericht Gesagte (kleiner Begriffshinweis zu `twistmodel.py`) |

---

## Teil 1: Urteil

### (a) §1: maximale `Y`-Paarbasis (§1.1), Tupeltafel (§1.2)

**Urteil: trägt mit Präzisierung.**

- **[H] Maximale `Y`-Paarbasis (§1.1, Zeilen 47–51):** Die Wahl der `2β` Paarglieder, maximale Erweiterung im Raum aller Rang-eins-`Y`-Produkte `R_Y` und anschließende Auffüllung durch `Ω` bei maximaler Zahl inaktiver `Ω` ist zulässig, weil `R` von Rang-eins-Produkten erzeugt wird und alle Paarglieder selbst `Y` sind. Damit spannen die gewählten `Y` zusammen mit `P_a` den gesamten Raum `R_Y` auf, sodass `D_Y = Π(R_Y)/B` das Bild *aller* möglichen `Y` enthält. Auf einem festen `Ω`-Rahmen `(p, q)` ergibt jede nichttriviale Relation aktiver `Ω`-Klassen eine inaktive `Ω` im selben Rahmen, was die Basis ohne Änderung von `Y` und `|Ω|` vergrößern würde (`K6` ohne `K5`). Der Basiswechsel lässt `B`, `g = 0`, `n = 4`, `d + e = 1` und `θ = 1` unverändert; ein möglicher Wechsel nach Rest 1 `(0, 0, 1)` wird sauber als bedingt auf Teil III markiert.
- **[Ü]/[H] Rahmenidentitäten (Zeilen 28–45):** Mit `β = 2m − 1 − π′`, `θ = Σδ_c − π′ = 1`, `|Ω| = m + 1 + u + d_Ω + q` und `a_Y = 2π′ − u − d_Ω − q` gilt `dim D_Y = dim(U/B) = (2m − 1 − u) − (2m − 1 − π′) = π′ − u`. Aus der Paarzahl-Gegenlesung (`gegenlesung-paarzahl.md` §4, dort `ε = 2 − u − d_Ω + q = s + c`, `a_Y = s + 3c`) folgt in jeder Paarbasis exakt `c = (a_Y − ε)/2 = π′ − 1 − q = t_Y`, `s = 3 + 2q − u − d_Ω − π′ ≥ 0` (also `π′ ≤ 3 + 2q − u − d_Ω`) sowie `a_Y − 2t_Y = ε`. Da jedes der `t_Y` Dreierpakete je ein `Y` aller drei Nullfarben enthält, gilt `a_c ≤ a_Y − 2t_Y` und `a_c ≥ t_Y`. Die Randwerte `f_{m−1} ≤ 2m − 4` und `f_{m−2} ≤ 2m − 6` aus `R₂(1) = 6, R₂(2) = 11` unter `(IH_m)` liefern `dim W_Σ = m` (`π′ ≤ 2`) bzw. `≥ m − 1` (`π′ ≤ 4`).
- **[H]/[N] Vollständigkeit der Tupeltafel (§1.2, Zeilen 53–67):** Eine unabhängige Python-Aufzählung aller `(π′, u, d_Ω, q)` mit `0 ≤ d_Ω, q ≤ 1`, `0 ≤ u ≤ d_Ω + q`, `u + d_Ω + q ≥ 1`, `(u, d_Ω, q) ≠ (0, 0, 1)`, `π′ ≤ 3 + 2q − u − d_Ω`, `t_Y ≥ 0`, `a_Y ≥ 3t_Y` und `dim D_Y ≥ 2` (falls `t_Y > 0`) ergibt nach Ausschluss von `(1, 0, 1)` bei `π′ = 2, 3, 4` exakt die **neun** Tupel der Tafel:
  - `π′ = 1`: `(0,1,0)`, `(1,1,0)` (bei `q = 1` ist `t_Y = −1 < 0`); `δ = (1,1,0)`.
  - `π′ = 2`: `(0,1,0)` (erzwingt `1` Paket, also `δ = (1,1,1)`) sowie `(0,1,1)`, `(1,1,1)`, `(2,1,1)` mit `δ ∈ {(1,1,1), (2,1,0)}`. Bei `(1,0,1)` fallen zwei aktive `Y` in einen eindimensionalen `D_Y` (ein Vektor mit zwei ungeraden Farben legt seine Nullfarbe eindeutig fest; Widerspruch zur Injektivität auf fester Nullfarbe).
  - `π′ = 3`: `(0,1,1)`, `(1,1,1)` (`q = 0` verletzt `u + d_Ω + q ≥ 1`); `1` Paket erzwingt alle drei Farben, also `δ = (2,1,1)`. Bei `(1,0,1)` liegt ein zusätzliches `Y` in dem zweidimensionalen Paketraum `D_Y`, dessen Vektoren bereits jede Nullfarbe eindeutig belegen.
  - `π′ = 4`: `(0,1,1)` (`q = 1`, `u + d_Ω ≤ 1`, Rest 1 abgetrennt); `2` unabhängige Pakete spannen `D_Y = D` auf (`dim D = 4`), jedes Paket hat Rang `1` je Farbprojektion, also `δ_c ≤ 2` und `δ = (2,2,1)`. Die beiden Paketpunkte sind verschieden (je Punkt existiert höchstens ein ungerades einfaches Label je Farbe), und in beiden Doppelfarben müssen ihre Labels verschieden sein (sonst wäre `δ_c ≤ 1`). Bei `(1,0,1)` schneiden sich zwei Paketebenen in `dim D_Y = 3` nichttrivial; ein gemeinsamer Nichtnullvektor erzwingt in seiner Nullfarbe zwei verschiedene `Y` derselben Klasse.
  - `π′ = 5`: nur `(0,0,1)` (Rest 1); `π′ ≥ 6` unmöglich.
- **Präzisierungen:**
  1. In §1.2 (Zeile 57) wäre ein Einzeiler hilfreich, warum bei `π′ = 4, (1, 0, 1)` der Schnitt zweier Paketebenen `dim(D₁ ∩ D₂) ≥ 1` die Injektivität auf fester Nullfarbe verletzt (jeder Nichtnullvektor einer Paketebene legt seine Nullfarbe eindeutig fest); analog bei `π′ = 3, (1, 0, 1)`.
  2. `dim D_Y = π′ − u` wurde in `gegenlesung-paarzahl.md` §5 noch als vermutet geführt, folgt hier aber unmittelbar aus `dim U = 2m − 1 − u` und `B ⊆ U`; das kurz anzugeben schließt die Quellenlücke. Ebenso lohnt der Hinweis, dass `t_Y = π′ − 1 − q` für `d_Ω = 0` um `1` kleiner als `a_Y − dim D_Y = π′ − d_Ω − q` ist (`dim M − dim U = 1 − d_Ω`).

---

### (b) §2: Satz `K12`, exakter `H`-Raum, Werkzeug-Audit

**Urteil: trägt mit Präzisierung.**

- **[H] Satz `K12` (Zeilen 71–77):** Bei `θ = 1` und `u ∈ {0, 1, 2}` gilt `k_H ≥ 12 − u ≥ 10`. Aus `ℓ_c ∧ ℰ(ρ_c) = ε_c σ τ_c(ℓ_c ⊗ ρ_c)` (`ε_c` paarweise verschieden, `ε₀ + ε₁ + ε₂ = 0`) folgt für `σ ≠ 0`, dass jedes aktive Produkt mit zwei ungeraden Farben alle nichtnullen linken Werte im Annullator `L = {r ∈ A : r ∧ σ = 0}` hat. Damit gilt `(KL)` aus `opus-satz-k-d-allgemein.md` Satz `K(A)`, also `ℰ(X) = A ⊗ M_f` und `k_H = 3 dim_F(F·M_f)`. Wegen `10 ≤ k_H ≤ 12` ist `k_H = 12` und `h = dim_{𝔽₂} M_f ≥ 4`. Aus `3h ≤ m` folgt für `m ≤ 14` genau `h = 4`, also eine binäre Form `M_f`, im Widerspruch zu `σ ≠ 0` nach Satz `K(B)`. Bei `m = 15` verbleibt für `σ ≠ 0` genau `h = 5, K₂ = 0`.
- **[H] Ausrichtung und exakter `H`-Raum (Zeilen 79):** Nach der normierungsfreien Definition (`opus-gegenlesung-produktspann.md` Teil 1 §1, `chatgpt-13-3-pi-zwei-schluss.md` §3) ist `H_v` der *volle* `F`-Lösungsraum der Minorbedingungen an `φ: X_F → A_F`. Im Fall `σ = 0` gilt `ℓ_c ∧ ℰ(ρ_c) = 0`, also `φ(ρ_c) ∥ ℓ_c` für jedes `φ ∈ H_v` und jede sichtbare einfache Komponente `ℓ_c ⊗ ρ_c`. Umgekehrt erfüllt jede Lösung dieses über `𝔽₂` definierten linearen Gleichungssystems die Minorbedingungen (bei einem `Ω` an unabhängigen `p, q` erzwingt Linearität `φ(x+y) = φ(x) + φ(y)` denselben Skalar `α`, auch bei `α = 0`; bei einem `Y` an `P` liegt die unsichtbare Rechte als Summe der beiden sichtbaren ebenfalls im Bild `⟨P⟩`). Daher ist `H_v = F ⊗_{𝔽₂} H_bin` mit `dim_{𝔽₂} H_bin = dim_F H_v = 4`. Eine binäre Basis macht `ℰ: X → A ⊗ N` (`N ≅ 𝔽₂⁴`) binär und surjektiv (`rk_{𝔽₂} ℰ = rk_F ℰ_F = 12`), mit `dim K₂ = m − 12` (also auch bei `m = 15` genau `dim K₂ = 3`).
- **[H] Werkzeug-Audit (Zeilen 81–93):** Alle Einordnungen (`SKl`, `L-SKl`, `Kt`, `NP`, `N2R`, `O/O2`, `Affinlemma I/II`, Präzisierungen `II(c)`, `II(d)`, `II(i)`) sind zutreffend und sauber gegen den verdrehten Zweig bzw. gegen fehlende Voraussetzungen abgegrenzt.
- **Präzisierungen:**
  1. In Zeile 77 hat `0 ≠ σ ∈ Λ²A ⊗ M` (wegen `dim A = 3` ist jedes von `0` verschiedene `ω ∈ Λ²A` zerlegbar, `σ = ω ⊗ γ`) bereits einen Annullator `L` der Dimension *exakt* `2` — eine Ebene muss nicht erst „darum gewählt“ werden.
  2. In Zeile 79 ausdrücklich notieren, dass `σ = 0` in `Λ²A ⊗ H_v^*` gerade bedeutet, `ℓ_c ∧ φ(ρ_c) = 0` gelte für *jedes* `φ ∈ H_v` (und dass `rk_{𝔽₂} ℰ = rk_F ℰ_F = 12` die `𝔽₂`-Surjektivität von `ℰ` liefert).

---

### (c) §3: Paletten, `QK` und Vollständigkeit des Palettenscans

**Urteil: trägt.**

- **[H] Paletten und `Y`-Schlüssel (§3.1, Zeilen 97–110):** Bei `δ = 1` gibt es `1` ungerade Klasse (`1`), bei `δ = 2` genau `2` ungerade Klassen (`1, 2`, deren Summe `3` das eindeutige gerade Nichtnullelement ist; diese bilden eine `𝔽₂²`-Basis von `D_c/B_c`, sodass `key = (x << sh[d]) ^ (y << sh[e])` in `palette.cpp` Zeile 39 die Klassen exakt addiert). Jedes `Y`-Paar an einem Punkt `P` ist über `R = Π⁻¹(V)` tatsächlich realisierbar; die `Ω`-Schlüssel über den `42` geordneten Rahmen liefern mit `max(0, n − 1)` (wegen `K6`) eine gültige Obergrenze `C_act` (`I.cap`). `I.dy = π′ − u`, `Σ I.yc[c] ≥ a_Y`, `#Dreierpunkte ≥ t_Y` und `a_c ≤ min(r_c^Y, a_Y − 2t_Y)` sind notwendige Bedingungen; bei `π′ = 4` wird die Paketstruktur aus §1.2 exakt geprüft (`palette.cpp` Zeile 138).
- **[H] Kreuzklassenpreis `(QK)` (§3.2, Zeilen 112–129):** Im Quotienten `X/W_c` verschwindet jedes Label mit `nr[i] > 1` (aus `P ⊗ x + Q ⊗ y ∈ B_c ⊆ A ⊗ W_c` mit `P ≠ Q` folgt `x, y ∈ W_c`). Die Aufzählung `maps` (`palette.cpp` Zeilen 24–26) erfasst bis auf Basiswechsel in `Ŵ_c/W_c` alle linearen Abbildungen `⟨1, ..., d⟩ → Ŵ_c/W_c` (für `d = 2` und `nr[1] = nr[2] = 1` genau `(0,0), (0,1), (1,0), (1,1), (1,2)`). In `qr` (Zeile 45) liefern `Ω` mit Nullfarbe `c` den Querwert `0` (weil `ρ_c ∈ W_c`), `Y` mit Nullfarbe `d = (c+1)%3` den Querwert `0` (weil `ℓ_{c'} = 0`), und `Y` mit Nullfarbe `c` werden übersprungen und in `(QK)` durch `+ a_c` abgedeckt. Das Bitlayout (`≤ 5` Labelbits + `6` Querbits in `tensor(p, x) << 6`) ist kollisionsfrei. Die Ungleichung `π′ + max(0, 3m − β + β_c − 3w_c) ≤ q_c^vis + min(r_c^Y, a_Y − 2t_Y)` entspricht Zeile 56 (`sd + b - 3*(b - l) = 3m - β + β_c - 3w_c`).
- **[H]/[N] Vollständigkeit des Palettenscans (§3.3, Zeilen 131–135):** Die Gesamtzahlen `1`, `127 = 2⁷ − 1`, `1932 = 3⁷ − 2·2⁷ + 1` und Bahnanzahlen `1, 9, 22` (`ref/aligned.txt`) stimmen. `stabilizes` (`palette.cpp` Zeile 32) prüft Invarianz bis auf Labeltausch `3 − x` in `d = 2`; `g0` und `g1` sind geschachtelte Untergruppen von `GL₃(𝔽₂)`, sodass `rep[d₀] × reps(all[d₁], g0) × reps(all[d₂], g1)` jede Bahn unter `GL₃(𝔽₂) × S₂^{#\{c:d_c=2\}}` trifft. Die `δ`-Sortierung `dims ∈ {(1,1,0), (1,1,1), (2,1,0), (2,1,1), (2,2,1)}` deckt alle `δ`-Typen der Tafel ab, und sämtliche Prüfungen in `opts` und `main` sind farbsymmetrisch.

---

### (d) §4.1: Kernanteile, kombinierter Mindestpreis, reine `K`-Relation

**Urteil: trägt mit Präzisierung.**

- **[H] Grundformeln und Kollisionsdichotomie (Zeilen 141–148):** Aus `(Kt)` folgt `Σ k_c^D ≤ 2 dim K`, aus `(NP)` folgt `12 ≤ 2u_c − 9s_c`, und `Σ U_c = S ⊗ N` (Rang `24`) liefert `d_U = 2m − 24 − Σ k_c^D`. Die Schranke `6v + ⌈3(4 − v)/2⌉` ergibt exakt `6, 11, 15, 20, 24` für `v = 0..4` (`palette.cpp` Zeile 149). Eine Labelkollision ergibt über die affine Karte `w_R = J(R) + k_*` entweder `α ≠ 0` (`S ⊗ α ⊆ U_c`, `u_c ≥ 11`, und `5` unabhängige reine Tensoren in einem `≤ 4`-dimensionalen Rechtsraum, also `ℓ_c ≥ 1`) oder `α = 0` (`w_R ∈ K`, also zwei unabhängige nichtreine Endpunkte in `D_c^K`, `k_c^D ≥ 2`).
- **[H] Kombinierter Mindestpreis (Zeilen 150–156):**
  - `maxocc ≥ 3`, alle Vergleiche billig: Bei `k_c^D ≤ 3` lässt die Affintabelle aus Teil II §2 nur den kollinearen Rangtyp `(2, 1)` zu. Zwei Vergleiche `(P, Q₁)` und `(P, Q₂)` (`Q₁ ≠ Q₂`) haben wegen `f₁ ≤ 1` (an `(P + Q₁) ⊗ k₁` und `(P + Q₂) ⊗ k₂`) verschiedene `k₁ ≠ k₂`; ihre beiden Zweiräume in `D_c^K` sind direkt, also `k_c^D ≥ 4`. Bei `ℓ_c = 0` gilt `maxocc ≤ 2` nach Teil III §3 (derselbe Koeffizientenvergleich gilt je Label auch bei `δ = 2`).
  - `ncoll = 2`, beide Vergleiche billig: Die beiden reinen Summen `s₁, s₂ ∈ B_c^K` sind verschieden (`rk(s) = 2` lässt höchstens `3` Punkte in einer Ebene statt `4` verschiedenen Endpunkten; `rk(s) = 1` liefert `4` Endpunkte über derselben Rechten `k`, gegen `(Kt)`). Zusammen mit den beiden unabhängigen Labelwerten ergibt das `k_c^D ≥ 4`.
  - Mindestens ein voller Vergleich plus zweiter erzwungener Vergleich: Entweder zwei verschiedene `α` (`u_c ≥ 15`), oder ein billiger zweiter Vergleich (`u_c ≥ 11, k_c^D ≥ 2`), oder zwei volle Vergleiche mit gleichem `α`, deren Differenz in `K` liegt und am Endpunkt des zweiten bzw. ersten Vergleichs zwei unabhängige nichtreine `K`-Vertreter liefert (`u_c ≥ 11, k_c^D ≥ 2`). Entsprechend `palette.cpp` Zeilen 61–65.
  - Bei `dim D_c ≤ 12` und `ncoll > 0` kann keine volle reine Punktrelation auftreten (`palette.cpp` Zeile 149): billige Kollision liefert `u_c + k_c^D ≥ 13`, anderes `α′` liefert `u_c ≥ 15`, gleiches `α` liefert nach Differenzbildung `2` nichtreine `K`-Vertreter an `P, Q`, also wieder `≥ 13`.
- **[H] Höchstens eine reine `K`-Relation bei `dim K = 3` (Zeile 158):** Aus `f₁ ≤ 1` gibt es in `K = 𝔽₂³` insgesamt höchstens `7` reine `K`-Pfade über alle drei Farben (`Σ dim(W_{c,P} ∩ K) ≤ 7`). In einer reinen `K`-Relation `w_R = J(R) + k_*` erzwingt `f₁ ≤ 1` genau `rk J = 3` (`rk J ∈ {0, 1, 2}` erzeugt eine nichtnullige Faser der Größe `≥ 2`), also `6` oder `7` nichtnullige Punktorte. In einer vereinigten Basis der `W_{c,P} ∩ K` hat der binäre Relationscode Länge `≤ 7` und Mindestgewicht `≥ 6`. Zwei unabhängige Wörter `u, v` hätten `wt(u + v) = 2|supp(u) ∪ supp(v)| − wt(u) − wt(v) ≤ 14 − 12 = 2 < 6`, also `ρ_K ≤ 1`. Bei Existenz hat eine Farbe `≥ 5` reine `K`-Tensoren (Rangtypen `(5, 3)` oder `(6, 3)`), also `k_c^D ≥ 5` und `ℓ_c ≥ 2` (`palette.cpp` Zeile 149).
- **Präzisierungen:**
  1. Bei `maxocc ≥ 3` und zwei kollinearen billigen Vergleichen `(P, Q₁)`, `(P, Q₂)` (Zeile 150) können die beiden Vertreter `P ⊗ k₁` und `P ⊗ k₂` an `P` verschieden sein (ihre Differenz `P ⊗ (k₁ + k₂)` ist rein); die vier Vektoren `P ⊗ k₁, Q₁ ⊗ k₁, P ⊗ k₂, Q₂ ⊗ k₂ ∈ D_c^K` bleiben wegen `k₁ ≠ k₂` trotzdem linear unabhängig.
  2. Bei `ncoll = 2` und zwei vollen Vergleichen mit *gleichem* `α` (Zeile 154) liefert die Differenz `u_R = w_R^{(1)} + w_R^{(2)} ∈ K` sogar `k_c^D ≥ 3` (die beiden Zweiräume zu Label `1` und Label `2` schneiden sich höchstens in einer eindimensionalen geraden Geraden). Dies explizit festzuhalten rechtfertigt direkt die Abfrage `ks[c] == 2 && kkmin[c] >= 2` in `palette.cpp` Zeile 155 (siehe (f).1).

---

### (e) §4.2: Satz `N(11,7,8)`, Reduktion, `triple.cpp` und `five.cpp`

**Urteil: trägt.**

- **[H] Reduktion auf das kleine Modell (Zeilen 162–178):** Im Quotienten `N′ = N/⟨a⟩` (`dim = 3`) hat `Ū_f` Rang `11 − 6 = 5` und vollen Normalenrang `9` (Projektion von `A* ⊗ N`). `(NP)` liefert `9 ≤ 10 − 9s′`, also `s′ = 0` und `Σ dim L_p = 5`. Wegen `S ⊗ ⟨a⟩ ⊆ U_f` ist `M_{f,p}` genau das Urbild `π⁻¹(L_p)` (`triple.cpp` Zeile 21, `a = 1`). Für `u_b ≤ 7` und `u_a ≤ 8` gibt `(NP)` jeweils `s = 0`, also `Σ dim M_{b,r} ≤ 7` und `Σ dim M_{a,s} ≤ 8`. Die lokalen Defizitgrenzen `Σ δ_r ≤ 14 − 12 = 2` und `Σ δ_s ≤ 16 − 12 = 4` folgen direkt aus `dim(r^⊥ ⊗ T) = 2 dim T` und Gesamtrang `12`.
- **[H]/[N] `triple.cpp`:**
  - `GL₃(A) × GL₃(N′)` (je Ordnung `168`) hebt sich zu einer auf `a = 1` festen Wirkung in `GL₄(N)` und erhält alle Dimensions- und Normalenrangbedingungen. `assert(np == seen.size())` belegt die vollständige Überdeckung aller `730.541` Tupel durch `91` Bahnen.
  - Das Pruning `t == 1 || b.r > 0` (Zeile 17) ist auch für die dritte Farbe zulässig: Gilt `V_r(T_r) = 0`, so ist `M_{f,p} ∩ T_r = 0` für alle `p ≠ r` (denn `n(p, s) = n(p, p + s)`), also trägt `T_r` auch zu keinem Dreischnitt `M_{f,p} ∩ T_{p+s} ∩ M_{a,s}` bei.
  - Die Restschranke `U.r + 2*(limit − cost) < 12` ist exakt (`dim r^⊥ = 2`). Ergebnis: `bcand = 15.168` Paarmodelle mit Rang `12`, `hits = 0` nach dem Dreifarbtest.
- **[H]/[N] `five.cpp`:** Bei `u_b = 6` erzwingt `(NP)` Sättigung jeder Gruppe `M_{b,r}` (`Σ dim M_{b,r} = 6`, Rang `12`). Die Projektion nach `N′` erhält diese Sättigung (`d = 0`), weil `π(M_{f,p} ∩ M_{b,r}) ⊆ L_p ∩ T_r`. Die Rechnung über alle `91` Bahnen liefert Maximum `6 < 9` bei `slack = 0` (selbst bis `cost ≤ 16`), `7 < 9` bei `slack = 1` (`cost ≤ 7`) und `9` bei `slack = 2` (`WIT slack 2 cost 6 L 1 1 1 1 3 85 105`). Das vorzeitige `if (witness[slack]) return;` greift erst ab `U.r == 9`, also nur bei `slack = 2`; `maxr[0] = 6` und `maxr[1] = 7` sind vollständig erschöpft.

---

### (f) §4.3: Griesmer-Anschluss und Nullpreis

**Urteil: trägt mit Präzisierung.**

- **[H] Griesmer-Anschluss (Zeilen 190–194):** `capGr(D, om)` (`palette.cpp` Zeile 46) berechnet exakt das größte `κ₀ ≤ om` mit `κ₀ ≤ Δ` oder `κ₀ ≥ Σ_{j < κ₀ − Δ} ⌈9/2^j⌉`, wobei `(9 + (1<<j) - 1) >> j = ⌈9/2^j⌉` und `Δ = β + ρ − j` mit der gültigen Untergrenze `j` aus §1 (`m` bzw. `m − 1`). Alle Teilmengen `pm ∈ {0..7}` der Farben mit positiver voller Relationsrichtung werden getestet; dabei schaltet `pm >> c & 1` korrekt `lower[c] = max(11, lower[c])` ein (löst `N(11,7,8)` bzw. `N2R` aus), während `kernrho = 1` (`α = 0`) keine volle Linie erzwingt.
- **[H] Direkter `O_α`-Preis und `α`-Nullpreis (Zeilen 196–203):** Bei `d_U = 0` (`Σ k_c^D = 2k`) sind die `U_c` direkt und `O_α ≤ 2 min_c(u_c + s_c)` mit `s_c ≤ ⌊(2u_c − 12)/9⌋`. Für `k ≥ 1` gilt `dim(R ∩ Produkt_K) = 3k + f(K) ≤ 5k − 1`. Ist eine Farbe `K`-frei (`k_{i₀}^D = 0`), gilt die Paritätszählung `≤ 2^{r−1}` (`0` bei `r = 0`) für `r = min(k_{c′}^D, k_{c″}^D)`. Hat eine Farbe mit `k_c^D = 2` einen billigen kollinearen Vergleich, sättigt `D_c^K = ⟨P, Q⟩ ⊗ ⟨k_c⟩` die Gerade `⟨k_c⟩`, also `nullcap = 0`. Bei `k = (2, 2, 2)` mit je billigem Vergleich erzwingt `(Kt)` die lineare Unabhängigkeit der drei `k_c` in `K = 𝔽₂³`, also ebenfalls `nullcap = 0`.
- **[H] `N2R`-Zweig (Zeilen 204–208):** Sauber an Teil III gebunden und durch `no-n2r` als für alle Ergebnisse dieses Berichts entbehrlich nachgewiesen.
- **Präzisierungen:**
  1. In `palette.cpp` Zeile 155–156 wird `ks[c] == 2 && kkmin[c] >= 2` als Zeichen für einen billigen kollinearen Zweierkern genutzt. Nach Präzisierung (d).2 ist dies auch für `ncoll = 2` gültig (zwei volle Vergleiche mit gleichem `α` und verschiedenen Labels schließen `ks[c] = 2` aus); ein kurzer Querverweis von §4.3 auf §4.1 macht das sofort prüfbar.
  2. In Zeile 200 sollte `dim(R ∩ Produkt_K) ≤ 5 dim K − 1` kurz auf `dim K ≥ 1` eingeschränkt werden (bei `k = 0` ist der Nullpreis `0`; `palette.cpp` fängt dies über `k0 == 0` ab).

---

### (g) §5: ebenes Paarpaket, maximaler lokaler Quotient, `inner.py`

**Urteil: trägt.**

- **[H] Reduktion auf `L = ⟨P, Q⟩` und Tafel (Zeilen 212–225):** `t₀ = t₁ = 2` lässt in beiden Doppelfarben je Label nur einen Punkt zu, also nur `{P, Q}`; in der Kollisionsfarbe liefert `ℓ₂ = 0` nach Teil III §3 ebenfalls nur `{P, Q}` und denselben Vertreter `k ≠ 0` im Slot `(2, R)`. Damit `o ≥ m`, `j ≥ 2h`, `i + o = β = 2m − 5`. Alle sechs Zeilen der Tafel (`(13,4):(8,0)`, `(14,4):(9,0),(8,1)`, `(15,4):(8,2),(9,1),(10,0)`, `(15,5):(10,0)`) stimmen; bei `(15,4):(8,2)` greift `O2` aus Teil II §3 wegen globaler Rechtsdirektheit (`ℓ = 0`) und `t = i − j = 0`.
- **[H]/[N] Maximaler lokaler Quotient und Vollständigkeit von `inner.py` (Zeilen 227–241):**
  - Jeder Slot `s ∈ {0..9}` (`9` innere plus `1` externer Restslot ohne `k` und `H`) wird separat durch die nichtfreien Gleichungen aller gewählten aktiven Rahmen und vorab eingeprägten inaktiven `zeros` quotientiert. Jede echte Realisierung faktorisiert durch die direkte Summe der zehn Quotienten.
  - Die notwendigen Bedingungen `rank(HH) == t`, `rank(HH + [k]) == t + 1`, `|supp(h)| ≥ 3` (aus `f₁ ≤ 1`), mindestens zwei Farben je `0 ≠ h ∈ H` (aus `ℓ_c = 0`) sowie Unabhängigkeit von `Z[2c], Z[2c+1]` modulo `H` und den eigenen inneren reinen Slots (schwächer als modulo `W_c`) sind monoton unter weiterem Quotientieren.
  - Die Basisnormierung der `zeros` (`inner.py` Zeilen 81–84) ist vollständig: für `zneed = 2` ist `f == g` in `product(range(6), repeat=2)` enthalten; für `zneed = 3` (`t = 2`) müssen die drei Nichtnullvektoren in drei *verschiedenen* Rahmen liegen, weil sich zwei verschiedene Permutationen von `{1, 2, 3}` in höchstens `1 < 3` Slots treffen.
  - Die Zählungen `1` (`t = 0, req = 6`), `64 · 6 = 384` (`t = 1, req = 7`) und `4096 · 36 + 6 · 1024 · 120 = 147.456 + 737.280 = 884.736` (`t = 2, req = 8`) stimmen exakt mit `ref/inner.txt`; überall `0` Überlebende.
  - In `palette.cpp` (Zeilen 117, 167) wird genau diese Teilklasse abgezogen (`C.pi == 4`, `ℓ = 0`, `t₀ = t₁ = 2`, gleiche Zweipunktmaske in allen drei Farben).

---

### (h) §6: `O_f`, affine Verdrehungsrelation, `Inner0`

**Urteil: trägt mit Präzisierung.**

- **[H] Formaler Außenpreis `O_f` (§6.1, Zeilen 251–261):** Die Injektivität von `H_{c,R} ↪ H_out^f` (`K₂ = 0`, jedes äußere `S` tritt in fester `(c, R)`-Gruppe in genau einem Paar auf) und die Disjunktheit der Farbträger für verschiedene `c` tragen. Vorkommen in zwei Gruppen `R, R′` derselben Farbe erzwingt Periodizität unter `R + R′`; Vorkommen in allen drei Gruppen erzwingt eine konstante Liste `α ≠ 0`, deren zwei einzelne Farbkonstantenlisten (wegen `Σ_{S ∉ L} S = 0`) unabhängig in `H_out^f` liegen (`dim H_out^f ≥ 2`). Daraus folgen exakt `0` (`e = 0`), `2` (`e = 1`), `6` (`e = 2`, mit Konstantenpaarliste sogar `≤ 3`) und `9e` (`e ≥ 3`). Im rechtsdirekten Fall (`ℓ = 0`) gelten `O` (`2 * tricap(e)`) und bei `i = 10, e = 2` auch `O2` (`4`).
- **[H]/[N] Affine Verdrehungsrelation (§6.2, Zeilen 263–270, `twist_collision.py`):** Für `s ∉ L` liefert die Affinrelation `w_s = s ⊗ α` (`K₂ = 0`), für `s ∈ L` folgt `w_s = s ⊗ α + k_*`; Reinheit an `R = p + q` und die Keilgleichung an `p, q` erzwingen `k_* = R ⊗ γ_c`. Alle `32` bzw. `32³ = 32.768` Wahlen sind für `n = 2, 3` (`L` hat nur `3` Punkte, also `n ≤ 3`) durchgerechnet; Differenzen zweier Vertreter am selben Punkt ergeben `pure[p]` (Zeile 27 prüft die Ausrichtung). Der Außenpreis `Σ o_f ≤ 4e` ist exakt, weil die Viererrelationen verschiedener Farben in `F_out` disjunkte Slots belegen. Ein eigener Abgleich bestätigt, dass das fest eingetragene Array `tc` in `palette.cpp` Zeile 77 wertgleich zu allen `3` bzw. `13` Typen in `ref/twist-collision.txt` ist. Insbesondere gilt `maxocc = 3 ⇒ loss ≥ 1` (`palette.cpp` Zeile 59).
- **[H] Gemeinsamer Innenlift bei `t_I = 0` (§6.3, Zeilen 272–278, `Inner0` in `palette.cpp` Zeilen 81–101):** Für `i = 10` und (`e = 0` oder `ℓ = 0`) erzwingt die Verdrehungstabelle `α = 0` für jeden Vergleich, also `maxocc ≤ 2` (sonst `(3,1,1,3,0,0)` mit `t_I ≥ 1`) und Ausschluss von `ncoll == 3 && same` (wegen `γ₀ + γ₁ + γ₂ = 0`). Der monotone Zehn-Slot-Quotient über höchstens `5` Labelvariablen (`k_j` nur in `slot[j]`, nichtkollidierende Labels frei in `0..9`) und höchstens `6` Rahmen (`normal[f].size() ∈ {0, 1, 3}`, Rang `0, 1, 2`) ist vollständig und notwendig; das Hinzufügen weiterer Rahmen kann `test(sel)` nur verschärfen.
- **Präzisierungen:**
  1. In §6.2 (Zeile 268) werden die `18` Vektoren `out = [(1<<j+18) ^ (1<<j+36) for j in range(18)]` in `twistmodel.py` als „Ausgabetensoren“ bezeichnet; tatsächlich sind es die `18` Basisvektoren von `τ(E) = ker Π` (in `ref/twistmodel.txt` gilt entsprechend `rk(R) = rk(V) + 18`: `56 = 38 + 18`, `55 = 37 + 18`, `54 = 36 + 18`).
  2. In `palette.cpp` Zeile 113 sollte kurz vermerkt werden, dass `O2` bei `direct && i == 10 && e == 2` ohne `(Jout)` allein aus `ℓ = 0` und `t_I = 0` folgt (wie in Teil II §3, Zeile 104).

---

### (i) §7: Umsetzung in `palette.cpp` und Tafel bei `m = 13, 14`

**Urteil: trägt.**

- **[H] Vollständigkeit von `palette.cpp` (Zeilen 1–178):** Alle notwendigen Bedingungen aus §§3–6 sind ohne heuristische Begrenzung umgesetzt. Das Zusammenfassen in `best` (Zeile 57), bei dem für `(b, k, U, tr, l > 0)` nur der größte Wert `l` behalten wird (außer bei `m = 14, q = 0`, wo alle `l` einzeln verbleiben), ist eine zulässige Relaxation, weil alle nachgeschalteten Bedingungen in `l` (bei festem `l > 0`) monoton sind (`rmax = min(r, l/2)`, `kernrho` bei `l ≥ 2`, `t[c][1] ≤ v[c].l`). In `twistcase` werden alle Paletten auf `L = {1, 2, 3}` ohne Gruppenreduktion durchlaufen.
- **[N] Abgleich der Tafel mit `ref/aligned.txt` und `ref/twist.txt`:** Alle neun Zeilen der Tafel in §7 stimmen exakt mit den `CASE`- und `TWIST`-Zeilen der Referenzen überein:
  - Bei `m = 13` sind alle `9` Einträge (einschließlich `210`-Spalten: alle `13` Zeilen) **`0`**.
  - Bei `m = 14` sind alle Einträge **`0`** außer `1010, 110` (`21`) und `2010, 111` (`36`).
  - Bei `m = 15` verdreht stimmen die Nullen (`1110`, `2111`, `2211`, `3111`, `4011`) und die übrigen Werte (`34`, `102`, `162/24`, `162`).
  - `ref/aligned.txt` enthält genau **`58`** `SIG14`-Zeilen (`22` zu `1010`, `36` zu `2010`) und genau **`16`** `PAL15`-Zeilen (`12` mit je zwei Orten in beiden Doppelfarben, `4` mit einem dritten Ort in einer der beiden Doppelfarben).
  - Der Lauf `palette no-n2r` ist byteidentisch zu `palette` (`aligned.txt`).

---

### (j) §8: Reduktion auf die vier Sechzehnertypen und Anschluss an F, G, H

**Urteil: trägt mit Präzisierung.**

- **[H]/[N] Vier Typen aus `SIG14` (Zeilen 56–64):** Die `58` `SIG14`-Zeilen in `ref/aligned.txt` ergeben bis auf Farbpermutation genau:
  1. `1010`: `(9, 9, 8)`, `w = β`, `t = (0, 0, 0)`, `k = (2, 2, 0)`, `maxocc = (2, 2, 0)`;
  2. `1010`: `(7, 11, 8)`, `w = (7, 9/10, 8)`, `t = (1, 0, 0)`, `k = (0, 4, 0)`, `maxocc = (1, 3..7, 0)`;
  3. `2010`: `(9, 9, 7)`, `w = β`, `t = (0, 0, 1)`, `k = (2, 2, 0)`, `maxocc = (2, 2, 1)`;
  4. `2010`: `(11, 7, 7)`, `w = (9/10, 7, 7)`, `t = (0, 1, 1)`, `k = (4, 0, 0)`, `maxocc = (3..7, 1, 1)`.
  In allen vier Typen gilt `|Ω| = 16`, `ρ = 0`, `Σ k_c^D = 4 = 2 dim K` (also `d_U = 0`, direkte `U_c`).
- **[H] Voraussetzungen von Satz F, G, H (Zeilen 65–75):**
  - *Satz F:* Die `α`-Injektivität (zwei `K`-freie Farben bzw. zwei billige `K`-Linien, die wegen `f₁ ≤ 1` verschieden sind) erzwingt `O_α = 16 ≤ 2 min_c(u_c + s_c)`. Ein `s_c ≥ 1` gäbe `u_c ≥ 11`, sodass eine andere Farbe `u ≤ 6` (`s = 0`) hätte, im Widerspruch zu `u + s ≥ 8`. Also `s = (0, 0, 0)`, `u = (8, 8, 8)` und Isomorphie jedes `F_{c, P}` — sämtliche Voraussetzungen von Satz F (`chatgpt-14-3-h6-sechzehn.md` §§1–2).
  - *Satz G:* In den `k_c^D = 4`-Typen erzwingt `u_c = 8 < 11`, dass alle Vergleiche billig sind; damit existieren `3` unabhängige reine `K`-Pfade (entweder Rangtyp `(4, 2)` oder zwei kollineare Vergleiche an `P` mit `k₁ ≠ k₂` plus Differenz `P ⊗ (k₁ + k₂)`), die `B_c^K` wegen `f(K) ≤ 3` aufspannen. Alle einfachen Vertreter des Mehrfachlabels liegen in einem einzigen Koset `D_c^K/B_c^K` (ein Vertreter mit `α ≠ 0` ergäbe einen vollen Vergleich, `u_c ≥ 11`). `cheap.py` ergibt `len(P) = 3` in allen `336` kollinearen und `4032` nichtkollinearen kodierten Vertretern. Alle übrigen Voraussetzungen von Satz G (reine `K`-Pfade in nur einer Farbe, `f₁ ≤ 1`) sind erfüllt.
  - *Satz H und transversale Rahmen:* In jeder fixen transversalen Farbe (`t_c = 1, k_c^D = 0`) definiert das Label eine nichtnullige Linearform `ℓ_c: M_{c, P} → 𝔽₂`. Die Sättigung `F_{c, P}` muss surjektiv auf `P^⊥ ⊗ (M_{c, P}/ker ℓ_c)` (Dimension `2`) projizieren. Da jeweils genau zwei Partnerrahmen mit `P` möglich sind (bei `(7,11,8)` die beiden Fremdorte `Q₁, Q₂` der Mehrfachfarbe; bei `(9,9,7)` je ein Rahmen mit Farbe `0` und `1`; bei `(11,7,7)` für beide transversalen Farben je die beiden Fremdorte der Mehrfachfarbe, da `P = P` keine `Ω`-Matrix bildet), müssen *alle* diese Rahmen aktiv und `P` mit den beiden Fremdorten nichtkollinear sein. Das streicht die `336` kollinearen Fälle und erfüllt sämtliche Voraussetzungen von `chatgpt-14-3-h6-sechzehn.md` §§6.1–6.4 (bei `(9,9,8)` sind `R = S` und Kollinearität in Satz H enthalten). Griesmer liefert überdies `κ₀ ≤ 14` (`π′ = 1`) bzw. `κ₀ ≤ 12` (`π′ = 2`).
- **Präzisierungen:**
  1. *Aktualisierungshinweis:* Zeile 71 sagt, die Fremdgegenlesung von F, G, H sei nicht ersetzt. Am aktuellen Stand von `main` (`cebf557`) liegt Opus’ Gegenlesung #2098 (`opus-gegenlesung-dot-h6-theta-eins.md`) bereits vor: Satz F (`trägt`), Satz G (`trägt mit Präzisierung R5`: Paarprodukte reiner Vertreter liegen durch Linearität im Basis-Paarspann), Satz H (`trägt mit Präzisierung R6`: auch eine einzelne Komponente mit Residuum `0` widerspricht der Unabhängigkeit, wesentlich bei `R = S` und Kollinearität in `(9,9,8)`) und §6 (`trägt mit Präzisierung R7`: Erhalt der `21` Räume, Parität und Reinheit an `P` bei Umbasierung innerhalb desselben Zyklus).
  2. In Zeile 69 wird die Erzwingung beider Normalendimensionen an einer transversalen Farbe noch präziser, wenn der Quotient `M_{c, P}/ker ℓ_c` ausdrücklich genannt wird.

---

### (k) Prüferordner `chatgpt-f2-x-drei-vier/`

**Urteil: trägt.**

- **[N] Integrität:** `sha256sum -c SHA256SUMS` meldet für alle `20` Dateien `OK`.
- **[N] Lauf:** `time PYTHONSAFEPATH=1 sh erkundung/char2-allgemein/chatgpt-f2-x-drei-vier/run.sh` (POSIX `/bin/sh`) endet mit Rückgabecode **`0`**, Laufzeit **`real 5m28,879s`** (`user 6m8,419s`, `sys 0m2,166s`; im Bericht `135,492 s` auf zwei gepinnten Kernen; hier lief `inner.py` als Hauptanteil in Python 3.12). Abschlusszeile: `Rest 2: alle 9 Referenzvergleiche identisch; auch ohne N2R identisch.` (alle `diff -u` leer).
- **[H]/[N] Prüfung der Gegenproben:**
  1. *`five.cpp` (Sättigung gelockert):* `max 6 7 9`, `WIT slack 2 cost 6 L 1 1 1 1 3 85 105`. Zeigt exakt, dass exakte Sättigung (`slack = 0`) höchstens Normalenrang `6 < 9` erlaubt, während `slack = 2` (bei `cost = 6 ≤ 7`) bereits Rang `9` erreicht — `u_b = 7` darf also nicht wie `u_b = 6` behandelt werden.
  2. *`probe.py` (Paarrelaxation `(11, 7)` und positiver Skalarzyklus):* `pair relaxation (11,7), normal rank 12` (mit `L = (1, 1, 1, 1, 3, 85, 105)`, `T = (1, 85, 85, 4097, 8193, 1, 3)`) belegt, dass die dritte Farbe in `N(11,7,8)` wesentlich ist. Die vierfache Skalarzykluskopie (`rank 12`, `color dims [8, 8, 8]`) ist eine korrekte Positivkontrolle des Grundtyps (nicht der Vollständigkeit von Satz F, wie der Bericht selbst anmerkt).
  3. *`inner.py` (ohne transversale Unabhängigkeit):* `negative control no transverse independence: 0 vs None`. Zeigt exakt, dass alle `6` aktiven Rahmen im `t = 0`-Modell ohne `trans` überleben und erst durch die transversale Unabhängigkeit ausgeschlossen werden.
  4. *`twistmodel.py` (naive KW-Gegenprobe):* `(1, 1, 1) 657 56 38 56 54` und `(1, 1, 0) 513 55 37 55 54`. Zeigt korrekt, dass KW-Parität und `τ(E)`-Inklusion allein `σ ≠ 0` bei Breite `6` nicht ausschließen (Terminologiehinweis zu `out = τ(E)` siehe (h).1).
  5. *`no-n2r` (`palette.cpp`):* byteidentisch zu `aligned.txt`; zeigt, dass `N2R` für kein Ergebnis dieses Berichts benötigt wird.

---

## Teil 2: Was sich ergibt (vermutet)

Alle drei Punkte sind **vermutet** (keine ausgeführten Rechnungen oder Herleitungen).

1. **Symbolischer Zehn-Slot-Quotient mit einem vollen Vergleich für `π′ = 4` ausgerichtet bei `m = 15` (vermutet).**
   Die `16` verbleibenden `PAL15`-Paletten tragen winzige Labelstrukturen (`12` mit je genau zwei Orten in beiden Doppelfarben, `4` mit einem zusätzlichen Ort). Wenn `ℓ_c = 1` in der Kollisionsfarbe den direkten Anschluss an §5 umgeht, könnte ein erweiterter symbolischer Quotient analog zu `inner.py` — ergänzt um einen vollen Vergleich (`w_s = s ⊗ α + k_*` mit Variable `α ∈ N`) und gekoppelt an `O_f` — diesen Rest bereits vor einer allgemeinen Überschuss-Zyklenzerlegung weiter verkleinern oder ausdünnen.

2. **Paletten- und Kreuzklassenpreis `(QK)` für `θ ≥ 2` bei `m = 14` (vermutet).**
   Nach `opus-14-3-h6-abgleich-x-drei.md` liegen die `82` verbleibenden H6-Zeilen bei `m = 14` sämtlich in `θ = 2, π′ = 2, (0, 1, 1)` mit den Labeltypen `δ = (0, 2, 2)` und `δ = (1, 1, 2)`. Das Prinzip aus §3 (siebenpunktige Palette plus gemeinsamer `(label, Kreuzwert)`-Rang `QK`) nutzt `θ = 1` wesentlich nur über die Eindeutigkeit des ungeraden Labels je Punkt; eine Verallgemeinerung auf das Paritätspaar aus `ONB` (mit bis zu drei erlaubten nichtreinen Klassen an einem Punkt) könnte dieselbe kompakte Filterform auf `θ = 2` übertragen.

3. **Dreifarb-Normalentest analog zu `N(11,7,8)` für `d_U ≤ 2` und den verdrehten Fall `dim N = 5` bei `m = 15` (vermutet).**
   Der scharfe Abstand in `triple.cpp` (`15.168` Paarmodelle mit Rang `12` gegenüber `0` Dreifarb-Modellen) legt nahe, dass isolierte Paar-Normalenbudgets bei `m = 15` ähnlich zu schwach sind. Analog gebaute kleine Dreifarb-Abfragen für die Überschusslagen `(8, 8, 9)` bzw. `(8, 8, 10)` (bei `dim N = 4`) sowie für `dim N = 5` im verdrehten Zweig (etwa nach Quotientieren nach `γ_c` oder `L ⊗ N`) könnten insbesondere die verbleibenden `π′ = 1, 2, 3`-Paletten bei `m = 15` ohne Faktorregister eingrenzen.
