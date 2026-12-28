Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, ρ′ = 0 und u = 0: Nullgrenzenfreier Abschluss von (1, 4, 1) und (2, 3, 3), eigenständige Herleitung von D1 sowie gekoppelte Bildraumhebung bei u = 0

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-endrest.md` (Auftragsnummer `antigravity-14-3-h6-endrest`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-endrest/`. Zweig: `antigravity-14-3-h6-endrest` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind `(IH₁₄)` und die Berichte zu 14.3. `R₂(14)` ist kein Eingang. Aus einer Suchgrenze folgt kein Ausschluss (die beiden `lim`-Fälle `id = 144, 349` in `u = 0, n = 2, dim J = 0` sowie `lim = 8` je `δ ∈ {112, 121, 211}` in `u = 0, n = 2, dim J = 1` werden konservativ beibehalten).

**Abhängigkeit von nicht gegengelesenen Berichten:** Die folgenden Schlüsse bauen auf den nicht gegengelesenen Berichten `antigravity-14-3-h6-n-eins.md` (AG1), `antigravity-14-3-h6-rho-null.md` (AGRN), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-nichtbinaer.md` (ONB), `chatgpt-14-3-h5-nichtbinaer.md` (H5NB), `chatgpt-14-3-h5.md` (H5), `chatgpt-14-3-h6.md` (H6) und `opus-theta-zwei-allgemein.md` (OTZ) auf. Insbesondere:
- stammen die Budgetzeilen (`options`, `colour_cap`, `kappa_max`), die `Satz P`-Auswahlen und `V_vis = C` aus H6 §1, OBU §§3, 5 und AG1 §§2–3;
- stammen `KM.1` (`A ⊗ f(U) ⊆ U + Δ_f`), die Keilvektor-Zerlegung `KV` und die Linearität der Keilsummengleichung auf `Π(R)` aus OTZ §§1–2;
- wird **`D1`** (`f(U) = N` bzw. `A ⊗ C ⊆ U_C + Δ_f` für jede Ebene `f` durch beide `Y`-Referenzen `P, Q` bei `u = 0`) in **§3 dieses Berichts eigenständig für H6 hergeleitet** und hängt damit **nicht** mehr an der ungeprüften Behauptung aus H5 §5.

## 1. Ergebnis in Kürze

| Teil | Register | Eingang (AG1 §4) | neu (dieser Bericht) | Suchgrenze | Belegart |
|---|---|---:|---:|---|---|
| **1** | `u = 1, ρ′ = 0, θ = 2, n = 1, δ ∈ {022, 202, 220}`, `(1, 4, 1)` & `(2, 3, 3)` | `lim = 84` je `δ` | **`0 / 108` je `δ`** (ohne `u1-d1`) | **`lim = 0`** | **[H], [N]** |
| **1** | `u = 1, ρ′ = 0, θ = 2, n = 1` gesamt (`6` `δ`-Typen) | `828` (nur `h=5, k≤1` sicher, `2` Muster offen) | **`828`**, **nur noch `(0, 3, 5)` & `(1, 3, 4)`** | **`lim = 0`** | **[H], [N]** |
| **2** | `D1` für H6 (`u = 0`: alle `f` mit `f(P) = f(Q) = 0`; `u = 1`: `f = ⟨Q₀, Q₁⟩⊥` falls `P ∈ ⟨Q₀, Q₁⟩`) | bedingt (H5 §5) | **unbedingt hergeleitet** (§3) | — | **[H], [N]** |
| **3a** | `u = 0, n = 1` (`126` Masken, alle `ρ′ ∈ {0, 1, 2}`, mit `D1`) | `126` (`(0,4,2): 36`, `(1,4,1): 24`, `(2,3,3): 126`) | **`126`**, **alle `h = 6` = `0`**, `(2, 3, 3): 126 → 36` (`P = Q`: **`0 / 54`**) | **`lim = 0`** | **[H], [N]** |
| **3b** | `u = 0, n = 2, P = Q` (`225` Masken, mit `D1`) | `0` (bedingt) | **`0 / 225` (unbedingt)** | `lim = 0` | **[H], [N]** |
| **3b** | `u = 0, n = 2, P ≠ Q, dim J = 0` (`UC1 + D1`) | `72` (`KMC-f + D1`) | **`72 → 36`** | `lim = 0` auf allen `36` Verworfenen (`lim = 2` auf `id=144,349`) | **[H], [N]** |
| **3b** | `u = 0, n = 2, P ≠ Q, dim J = 1`, `δ ∈ {022, 202, 220}` (gek. Hebung) | `12` (`4` je `δ`) | **`0 / 84` (`0 / 28` je `δ`)** | **`lim = 0`** | **[H], [N]** |
| **3b** | `u = 0, n = 2, P ≠ Q, dim J = 1`, `δ ∈ {112, 121, 211}` (gek. Hebung) | `24` (`8` je `δ`) | `0` Treffer (`max_exam = 50 000`) | `lim = 24` (`8` je `δ`) | **[N]** |

*(Hinweis: Auf `u = 1, θ = 2, n = 1` bleiben alle `828` Masken im `h = 5`-Teil `(0, 3, 5)` und `(1, 3, 4)` offen; alle `h = 6`- und alle `k ≥ 2`-Muster sind nun auf sämtlichen neun `(θ, δ)`-Typen bei `u = 1, ρ′ = 0, n = 1` erschöpfend `0` (`lim = 0`).)*

## 2. Teil 1: Nullgrenzenfreie Klärung von `(1, 4, 1)` und `(2, 3, 3)` bei `u = 1, θ = 2, n = 1`

### 2.1 Verlustfreie Reduktionen

**[H]** Zwei exakte, suchgrenzenfreie Reduktionen (`src/part1_u1_022_nolim.cpp`):
1. **`GL₃(F₂)`-Bahnenbildung und Stabilisator-Deduplizierung:** `GL₃(F₂)` wirkt auf die linken Punkte `A` und kontragredient auf `A*` (`det = 1` über `F₂`). Kanonisiert man `(θ, δ, Referenzen, yk, Schlüssel mit e[c])`, schrumpfen die `108` Masken von `δ = 022` auf **`6` Bahnen** (`id = 0, 12, 14, 16, 17, 18`) und die `360` Masken von `δ = 112` auf **`18` Bahnen**. Innerhalb jeder Bahn werden `Satz P`-Auswahlen und `(U_C, fx_mask, need)`-Zustände zusätzlich unter dem Stabilisator der Bahn dedupliziert.
2. **Exakte Reinheitsprojektion auf `S_L / Scherungen`:** Bei `n = 1, C ⊆ N, h = 2 + v, dim U = 14 − k = dim U_C + 3v` verlangt `pure-width` (`W = X`), dass `pure(U) := span{p ⊗ ν ∈ U}` ganz `U` ausschöpft. Unter der Projektion `π: U → A ⊗ (N/C)` mit Kern `U_C` folgt `π(pure(U)) = A ⊗ (N/C)`. Mit
   - `R_p = { L ∈ S_L / Scherungen : L(p) ∈ (p ⊗ C + U_C) / U_C }` und
   - `K_all = span_{p=1..7} (p ⊗ R_p) ≤ A ⊗ (S_L / Scherungen)`
   erzwingt `π(pure(U)) = A ⊗ (N/C)` für den Lift `T ≤ S_L / Scherungen` exakt **`span_{p=1..7} (p ⊗ (T ∩ R_p)) = A ⊗ T`**, und insbesondere **`T ≤ S_pure_all := { L ∈ S_L / Scherungen : ∀ a ∈ {1, 2, 4}, a ⊗ L ∈ K_all }`**.

> **Wichtige Abgrenzung (abgefangener Fehler):** Es wird **ausdrücklich nicht** angenommen, dass `U_C` selbst von reinen Vektoren aufgespannt wird (`dim(pure(U_C)) = dim U_C`). Die unabhängige Gegenprüfung `src/verify_indep_endrest.py` deckte auf `400` zufälligen `(U_C, T)`-Instanzen `4` Gegenbeispiele unter `146` nicht-reinen `U_C` auf, bei denen eine Summe reiner Vektoren außerhalb `U_C` in `U_C` landet und `pure(U) = U` trotzdem gilt (`nonpure_uc_with_full_pureU = 4`). Die Projektionsbedingung `span_p(p ⊗ (T ∩ R_p)) = A ⊗ T` hingegen zeigte `0` falsche Ausschlüsse (`114` positive Fälle, alle erfüllt). Alle C++-Programme dieses Berichts laufen **ohne** `is_uc_pure`.

### 2.2 Ergebnisse ohne Suchgrenze (`max_exam = 0`)

**[N]** (`ref/part1_022_nolim.txt`, `ref/part1_112fam.txt`, `ref/verify_color_sym.txt`, alle **ohne** `u1-d1`):

| `θ` | `δ` | Bahnen | geprüfte Muster | Ergebnis (`surv / in`) | `lim` |
|---|---|---:|---|---|---:|
| 2 | `022` | 6 | `(1, 4, 1)` & `(2, 3, 3)` | **`0 / 108`** | **0** |
| 2 | `202`, `220` | 6 je `δ` | `(1, 4, 1)` & `(2, 3, 3)` | **`0 / 108` je `δ`** (Einzelläufe + Farbsymmetrie) | **0** |
| 2 | `112`, `121`, `211` | 18 je `δ` | alle `7` Muster | **`(0, 3, 5): 192`, `(1, 3, 4): 144`**, alle übrigen **`0`** | **0** |

Im Einzelnen prüfte der Lauf auf `δ = 022` (`3 min 24,7 s`, `max_exam = 0`, `u1-d1 = 0`) alle `6` Bahnen erschöpfend:
- `id = 0` (`ref = (1, 2, 3)`): `(1, 4, 1)`: `1 247 284` Liftversuche (`0` Treffer); `(2, 3, 3)`: `6 360 408` (`0`);
- `id = 12` (`ref = (2, 1, 3)`): `(1, 4, 1)`: `2 505 612` (`0`); `(2, 3, 3)`: `21 255 958` (`0`);
- `id = 14` (`ref = (2, 3, 1)`): identisch zu `id = 12`;
- `id = 16` (`ref = (2, 4, 6), yk = (0, 2, 2)`): `(1, 4, 1)`: `629 164` (`0`); `(2, 3, 3)`: `5 857 696` (`0`);
- `id = 17` (`ref = (2, 4, 6), yk = (0, 4, 4)`): `0` / `0` (bereits an `UC1–UC3` leer);
- `id = 18` (`ref = (2, 4, 6), yk = (0, 6, 6)`): identisch zu `id = 16`.

Die tragende Bedingung für `(2, 3, 3)` ist erneut der `Brent`-Bildspann: `--no-brent` lässt auf `δ = 112` `144 / 360` Schein-Überlebende durch (`lim = 0`; auf `δ = 022`: `48 / 108`). Die exakte Farbsymmetrie über `{022, 202, 220}` und `{112, 121, 211}` ist durch `verify_color_sym.py` (`ref/verify_color_sym.txt`) bestätigt. *(Vorläufe mit `--u1-d1` auf `δ = 022`, `3 min 02,9 s`, sowie ohne `u1-d1` auf `δ = 202, 220`, je `~3,4 min`, bestätigten ebenso `0 / 108, lim = 0`. In `run.sh` wird `δ = 022` nullgrenzenfrei ausgeführt und `{202, 220}` durch `verify_color_sym.py` abgedeckt.)*

**Versuch zur weiteren Leerung von `(0, 3, 5)` und `(1, 3, 4)` (Abbruch nach zwei Ansätzen):**
1. **`u1-d1` für Bahnen mit `P ∈ ⟨Q₀, Q₁⟩` (§3):** Auf `δ = 022` (`id = 0, 12, 14`) eliminiert `u1-d1` `(1, 4, 1)` sofort (`exam = 0`), lässt aber `(0, 3, 5)` (`exam = 1..20`) und `(1, 3, 4)` (`exam = 421..1 233`) auf allen `5` überlebenden Bahnen passieren; ebenso auf `δ = 112` (`192` und `144`).
2. **Inspektion der passierenden `h = 5`-Zeugen (`δ = 022`):** Alle passierenden `(0, 3, 5)`- und `(1, 3, 4)`-Zeugen haben `nr = 15, cap_alive = 8, nav = 8` und bestehen den gelockerten `Brent`-Test (der den gesamten affinen `vs_k`-Raum und alle `7` `P_p` zugleich aufnimmt) nach wenigen Liftversuchen. Ein Ausschluss der `828` `h = 5`-Masken erfordert daher wie in H5NB §6 den **Längenpreis mit tatsächlicher Einzelwahl** von `18` `Ω` und `25` reinen Gruppenpfaden (§5).

## 3. Teil 2: Eigenständige Prüfung von `D1` für H6

**[H] Satz (`D1` für H6 bei `u = 0`):** Sei `u = 0` in H6 (`r = 69, β = 25, dim V = 27, π′ = 2, a_Y = 2`, zwei aktive `Y`-Referenzen `b_{Y₁}` am Punkt `P` und `b_{Y₂}` am Punkt `Q`, `B = ⊕ B_c` erzeugt von reinen Pfaden, `τ(E) ⊆ R`). Für jede von null verschiedene binäre Form `f ∈ A* ∖ 0` mit **`f(P) = f(Q) = 0`** gilt:
1. `f(U) = N` (`= Σ_{g ∈ A* ∖ 0} g(U)`),
2. `A ⊗ N ⊆ U + Δ_f`, und wegen `C ⊆ N` sowie `Δ_f ⊆ A ⊗ C` folgt **`D1`: `A ⊗ C ⊆ U_C + Δ_f`**.

*Beweis (benutzt weder `β = 24`, noch `ρ′ = 0`, noch `k ≤ 2`, noch H5 §5):*
1. **`f(D_c) = f(B_c)`:** Wegen `dim V = 27, dim B = 25` und der Unabhängigkeit der beiden `Y`-Referenzen in `V / B` gilt `V = B + ⟨Π(b_{Y₁}), Π(b_{Y₂})⟩`. Jede Farbkomponente einer `Y`-Referenz am Punkt `P` hat linken Faktor `P` oder `0` (für `(P, P)`, `(P, 0)` und `(0, P)` gleichermaßen), analog `Q` oder `0` für `b_{Y₂}`. Wegen `f(P) = f(Q) = 0` verschwindet `(f ⊗ id)` auf beiden Referenzen; damit gilt `f(D_c) = f(B_c)` für alle `c ∈ {0, 1, 2}`.
2. **`W_out := f(B₀) + f(B₁) + f(B₂) = X`:** Betrachte die lineare Abbildung `π: A² ⊗ X² → F₂² ⊗ (X / W_out)²`, `(p, q) ⊗ (x, y) ↦ (f(p), f(q)) ⊗ (x̄, ȳ)`. Für jeden Rang-1-Erzeuger `b = (p, q) ⊗ (x, y) ∈ 𝔅` liegt `Π(b) = (p ⊗ x, q ⊗ y, (p+q) ⊗ (x+y))` in `D₀ ⊕ D₁ ⊕ D₂`, also liegen `f(p)x, f(q)y, f(p+q)(x+y)` sämtlich in `W_out`. Alle vier Fälle von `(f(p), f(q)) ∈ F₂²` liefern `π(b) = 0`:
   - `(0, 0)`: erster Faktor null;
   - `(0, 1)`: `ȳ = 0` und `x̄ + ȳ = 0 ⇒ x̄ = ȳ = 0`;
   - `(1, 0)`: `x̄ = 0` und `x̄ + ȳ = 0 ⇒ x̄ = ȳ = 0`;
   - `(1, 1)`: `x̄ = 0` und `ȳ = 0`.
   Somit `π(R) = 0`. Wähle `a ∈ A` mit `f(a) = 1`. Wegen `τ(E) ⊆ R` gilt für jedes `z ∈ X`: `0 = π(τ(a ⊗ z)) = (1, 0) ⊗ (0, z̄) + (0, 1) ⊗ (z̄, 0)`, also `z̄ = 0` und damit `W_out = X`.
3. **Ausrichtung reiner Pfade (`r ⊗ w ∈ B_c ⇒ ℰ(w) = r ⊗ α_w`):** Für jeden Vektor `v ∈ R` ist `Σ_c λ_c (wedge ∘ (id ⊗ φ))(Π(v)_c)` linear in `Π(v)` und verschwindet auf jedem `b ∈ 𝔅`, also auf ganz `R` (für `φ ∈ H_v`). Ist `r ⊗ w ∈ B_c`, so gibt es `v ∈ R` mit `Π(v) = ι_c(r ⊗ w)`; daraus folgt `λ_c (r ∧ φ(w)) = 0` und wegen `λ_c ≠ 0` in `F = F₂(z)` sofort `r ∧ ℰ(w) = 0`, also `ℰ(w) = r ⊗ α_w`.
4. **`f(U) = N` und `D1`:** Da `B_c` von reinen Pfaden erzeugt ist, spannen die Rechten `w` mit `r ⊗ w ∈ B_c` und `f(r) = 1` ganz `W_out = X`. Für jedes solche `w` gilt `ℰ(w) = r ⊗ α_w` mit `α_w = f(r) α_w = f(ℰ(w)) ∈ f(U)`. Somit `U = ℰ(X) ⊆ A ⊗ f(U)`, also `g(U) ⊆ f(U)` für jedes `g ∈ A* ∖ 0` und folglich `f(U) = N`. Einsetzen in `KM.1` (`A ⊗ f(U) ⊆ U + Δ_f`, OTZ §2.3) ergibt `A ⊗ N ⊆ U + Δ_f`; Schneiden mit `A ⊗ C` (mit `C ⊆ N` und `Δ_f ⊆ A ⊗ C`) ergibt `A ⊗ C ⊆ U_C + Δ_f`. ∎

**[H] Bemerkung zu `u = 1`:** Derselbe Beweis trägt bei `u = 1` genau dann, wenn eine Ebene `f` sowohl den `Y`-Referenzpunkt `P` als auch beide linken Punkte `Q₀, Q₁` (und damit `Q₂ = Q₀ + Q₁`) der `Ω`-Referenz annihiliert, also `P ∈ ⟨Q₀, Q₁⟩` mit der eindeutigen Pflichtebene `f = ⟨Q₀, Q₁⟩⊥`.

**[N]** Die unabhängige Python-Prüfung `src/verify_d1_h6.py` (`ref/verify_d1_h6.txt`) bestätigt:
- Linearität der Keilsummengleichung in `Π(v)` und `Π(τ(a ⊗ x)) = 0` für alle `254` Werte `z ∈ GF(256) ∖ {0, 1}` (`1 016` Prüfungen; *Hinweis: die korrekten Gewichte mit `ε₀ + ε₁ + ε₂ = 0` sind `λ = (z + z², 1 + z, z)`, nicht `(1 + z, z + z², z)` wie in einer kurzen Schreibweise in OTZ §1*);
- alle vier Fälle der `π`-Kontraktion auf allen `7` Ebenen `f` (`784` Prüfungen);
- ein **explizites Gegenmodell bei verletzter Bedingung** (`f(P) = 0, f(Q) = 1`), in dem `f(D_c) ≠ f(B_c)` und `f(U) ⊊ N` gilt;
- die Pflichtebenen `f ∈ {2, 4, 6}` auf `u = 0, n = 2, id = 411` (`mand_ranks = [4, 4, 8]` gegen `non_mand_ranks = [8, 8, 8, 8]`) sowie die `u = 1`-Bonus-Pflichtebene `f = 4` auf `ref ∈ {(1,2,3),(2,1,3),(2,3,1)}` (leer bei `(2,4,6)`).

**Folge:** Alle `u = 0`-Ergebnisse **mit `D1`** — insbesondere der komplette Ausschluss von **`u = 0, n = 2, P = Q` (`0 / 225`)** — sind unter `(IH₁₄)` und den genannten 14.3-Eingängen **unbedingt**.

## 4. Teil 3: Gekoppelte Bildraumhebung bei `u = 0` (`|Ω| = 17`, `β = 25`, zwei `Y`-Referenzen)

### 4.1 `u = 0, n = 1` (`126` Masken, `ρ′ ∈ {0, 1, 2}`, `max_exam = 0`)

**[H]** `src/coupled_u0_n1.cpp` überträgt die gekoppelte Bildraumhebung (`h ∈ {5, 6}`, `β = 25`, `|Ω| = 17`, `rank_F(U_C) ≥ 3` bei `v = 3`, `D1` unbedingt, `Satz P` farbweise bei `gap_c ≤ 1` mit profilabhängigem `need ∈ {5, 3, 2}`) auf **beide** `Y`-Referenzen (`src/feed_u0_full.py` streamt beide `wval(Sb[0], c, a)`; Ausrichtung auf allen `126` `n = 1`- und `594` `n = 2`-Masken unabhängig bestätigt in `ref/verify_indep_endrest.txt`).

**[N]** (`ref/u0_n1_022.txt`, `ref/u0_n1_112.txt`, `ref/verify_color_sym.txt`, **ohne `is_uc_pure`**, **`max_exam = 0`**):

| `δ` (Repräsentant) | `sameY` | Bahnen | `in` | `(0, 3, 5)` | `(1, 3, 4)` | `(2, 3, 3)` | `(0, 4, 2)` | `(1, 4, 1)` | `(2, 4, 0)` | `lim` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `022` | 0 | 3 | 8 | 8 | 8 | **4** | **0** | **0** | **0** | **0** |
| `022` | 1 | 1 | 6 | 6 | 6 | **0** | **0** | **0** | **0** | **0** |
| `112` | 0 | 6 | 16 | 16 | 16 | **8** | **0** | **0** | **0** | **0** |
| `112` | 1 | 2 | 12 | 12 | 12 | **0** | **0** | **0** | **0** | **0** |
| **Gesamt (alle `6` `δ`, Farbsymmetrie)** | **0** | | **72** | **72** | **72** | **36** | **0** | **0** | **0** | **0** |
| **Gesamt (alle `6` `δ`, Farbsymmetrie)** | **1** | | **54** | **54** | **54** | **0** | **0** | **0** | **0** | **0** |
| **Summe `u = 0, n = 1`** | | | **126** | **126** | **126** | **36** | **0** | **0** | **0** | **0** |

Gegenüber AG1 (`(0, 4, 2): 36`, `(1, 4, 1): 24`, `(2, 3, 3): 126`) sind damit bei `u = 0, n = 1` **sämtliche `h = 6`-Muster erschöpfend `0` (`lim = 0`)**, und bei **`P = Q`** ist zusätzlich **`(2, 3, 3)` vollständig leer (`0 / 54`)**.

### 4.2 `u = 0, n = 2` (`465` Masken, `ρ′ ∈ {0, 1, 2}`, `D1` unbedingt)

**[H]** Nach §3 ist **`P = Q` (`225` Masken) unbedingt leer (`0 / 225`)**. Auf den verbleibenden **`72` `P ≠ Q`-Masken** sind beide Beziehungstypen `dim J ∈ {0, 1}` (beide `h = 6`, `36h = 216 ≤ 256` Bit in `Vec256`) getrennt untersucht:

1. **`dim J = 0` (`d = 4, v = 2, A ⊗ C ≅ F₂¹², dim U_C = 8 − k ∈ {6, 7, 8}`):**
   Auf allen `864` `KMC-f + D1`-passierenden Auswahlen der `72` Masken ist `min_f dim Δ_f ∈ {1, 2, 3}` (`1:288, 2:480, 3:96`), also `dim W = dim f₀(U_C) ≤ 3`. Das Programm `src/u0_n2_dj0_uc1.cpp` prüft `UC1 + D1` über die exakte Zerlegung `K₀ ≤ A ⊗ W`, `U_C = K₀ + Q ≤ H` (`max_exam = 5 000 000`, `16,6 s`):

   | `δ` (`sameY = 0`) | `in` | `KMC-f + D1` | `UC1 + D1` (`surv`) | `lim` |
   |---|---:|---:|---:|---:|
   | `022` | 28 | 8 | **4** | 0 |
   | `202` | 28 | 8 | **4** | 0 |
   | `220` | 28 | 8 | **4** | 0 |
   | `112` | 52 | 16 | **8** | 0 |
   | `121` | 52 | 16 | **8** | 1 (`id = 349`) |
   | `211` | 52 | 16 | **8** | 1 (`id = 144`) |
   | **Summe (`sameY = 0`)** | **240** | **72** | **36** | **2** |
   | **Summe (`sameY = 1`)** | **225** | **0** | **0** | **0** |

   Alle `36` eliminierten Masken fallen mit **`lim = 0`**. Alle `34` übrigen Überlebenden finden einen `UC1 + D1`-Zeugen (`k = 0, dU = 8, dW = 3, dK₀ = 8, dQ = 0`); die beiden `lim`-Fälle `id = 144, 349` sind Farbpermutationen des bestätigten Überlebenden `id = 299`.

2. **`dim J = 1` (`d = 3, v = 3, A ⊗ C ≅ F₂⁹, dim U_C = 5 − k ≤ 5`):**
   `src/coupled_u0_n2.cpp` führt die volle gekoppelte Bildraumhebung (`h = 6`, beide `Y`-Referenzen in `F₂⁴ / J`, exakte `(U_C, fx_mask, need)`-Deduplizierung, exakte Reinheitsprojektion auf `S_L / Scherungen`) durch (`ref/u0_n2_dj1_022fam.txt`, `ref/u0_n2_dj1_112fam_50k.txt`):
   - **`δ ∈ {022, 202, 220}`, `max_exam = 0`:** **`0 / 84` (`0 / 28` je `δ`, `lim = 0`)**! Je `δ` werden `6 952 896` `U_C`, `42 368` eindeutige `(U_C, fx_mask, need)`-Zustände und `2 945 472` `T`-Unterräume in nur `~36 s` erschöpfend ausgeschlossen.
   - **`δ ∈ {112, 121, 211}`, `max_exam = 50 000`:** **`0` Treffer**, konservativ **`lim = 24` (`8` je `δ`)** (in einem Vorlauf mit `max_exam = 0` fielen bereits die ersten beiden `δ = 211`-Masken `id = 24, 26` mit `surv = 0, lim = 0`, bevor eine spätere Maske mit `red_qb = 7..8` das 10-Minuten-Zeitlimit überschritt).

**Gesamtbild `u = 0, n = 2` (`465` Masken, `D1` unbedingt):**
- `P = Q` (`225` Masken): **`0` (`lim = 0`)**.
- `P ≠ Q` (`240` Masken): **von `72` auf `36` halbiert** (dieselben `36` Masken überleben `UC1 + D1` bei `dim J = 0`; bei `dim J = 1` ist die gesamte `{022, 202, 220}`-Familie bereits nullgrenzenfrei leer (`0 / 84, lim = 0`), die `{112, 121, 211}`-Familie hat `0` Treffer bei `max_exam = 50 000`).

## 5. Hängestelle und Wiedereinstieg

**Aktuelles Restregister für H6, `ρ′ = 0` (`u = 1`) und `u = 0` [H]:**
1. **`u = 1, ρ′ = 0, κ₀ ≤ 11`:** Ausschließlich **`θ = 2, n = 1` (`828` Masken)**, dort **nur noch `h = 5, k ∈ {0, 1}`** (`(0, 3, 5)` und `(1, 3, 4)`), `lim = 0` überall.
2. **`u = 0, n = 1` (`126` Masken):** **nur noch `h = 5`**:
   - `P = Q` (`54` Masken): nur `(0, 3, 5)` und `(1, 3, 4)` (`k ∈ {0, 1}`), `lim = 0`.
   - `P ≠ Q` (`72` Masken): `(0, 3, 5): 72`, `(1, 3, 4): 72`, `(2, 3, 3): 36`, `lim = 0`.
3. **`u = 0, n = 2` (`465` Masken, `D1` unbedingt):** **`P = Q` leer (`0 / 225`)**, **`P ≠ Q`: `36` Masken** (`dim J = 0`: `36` nach `UC1 + D1`, davon `34` mit `UC1 + D1`-Zeugen, `2` `lim`; `dim J = 1`: `{022, 202, 220}` leer `0 / 84, lim = 0`, `{112, 121, 211}` `0` Treffer bei `50k, lim = 24`).

**Wiedereinstieg [V]:**
- Bei **`u = 0, n = 2`**: Die `36` verbliebenen `dim J = 0`-Masken (alle mit `UC1 + D1`-Zeugen `k = 0, dU = 8, dW = 3, dK₀ = 8, dQ = 0`) mit `UC23 + gekoppelter Bildraumhebung` (`h = 6, d = 4, v = 2, t ≤ 2` passt in `Vec256`!) testen; und auf `dim J = 1, δ ∈ {112, 121, 211}` die `red_qb = 7..8`-Fälle durch `GL₃(F₂)`-Kanonisierung von `J` und `U_C` ohne Suchgrenze leeren.
- Bei **`u = 1, θ = 2, n = 1` (`h = 5, k ≤ 1`)** und **`u = 0, n = 1` (`h = 5`)**: Übergang von der maximalen affinen Relaxation (`act_vs` gesamt) auf den **tatsächlichen Längenpreis** (`18` bzw. `17` `Ω` mit Einzelwahl von `ν_b ∈ vs_k` und `25` reinen Gruppenpfaden, bzw. `S*`-Sättigung und Slotcode bei `ρ′ = 0, κ₀ = 12`).

## 6. Reproduktion, Gegenproben und Offenlegung

**[N]** `taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-endrest/run.sh` (POSIX `sh`, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, schreibt ausschließlich in `mktemp -d`, höchstens zwei parallele Jobs, **Rückgabecode `0`**, Wandzeit: **`7 min 20,6 s`** (`7m20.612s` real, `12m39.880s` user, `0m4.181s` sys)).

Byteweise verglichen werden die zehn Referenzen in `ref/` (`verify_d1_h6.txt`, `verify_indep_endrest.txt`, `verify_color_sym.txt`, `part1_022_nolim.txt`, `part1_112fam.txt`, `u0_n1_022.txt`, `u0_n1_112.txt`, `u0_n2_dj0_uc1.txt`, `u0_n2_dj1_022fam.txt`, `u0_n2_dj1_112fam_50k.txt`).

**Sieben Gegenproben (einschließlich verfälschter Bedingungen):**
- (a) `part1_u1_022_nolim --only-141-233 --no-pure-red` auf `δ = 112`: bestätigt `0 / 360, lim = 0` ohne Reinheitsprojektion.
- (b) **verfälscht:** `part1_u1_022_nolim --only-141-233 --no-brent` auf `δ = 112`: Weglassen des `Brent`-Bildspanns lässt `144 / 360` Schein-Überlebende in `(2, 3, 3)` durch (`lim = 0`).
- (c) **verfälscht (`verify_indep_endrest.py`):** Die unzulässige Abkürzung `dim(pure(U_C)) = dim U_C` wird an `4 / 146` nicht-reinen `U_C` widerlegt (`nonpure_uc_with_full_pureU = 4`).
- (d) **verfälscht:** `coupled_u0_n1 --no-d1 --max-exam 50000` auf `δ = 022`: Weglassen von `D1` lässt `(1, 4, 1)` und `sameY = 1, (2, 3, 3)` zurückkehren (`lim = 10`).
- (e) **verfälscht:** `u0_n2_dj0_uc1 --no-d1 --max-exam 50000`: Weglassen von `D1` hebt `u = 0, n = 2, dim J = 0` von `36 / 465` auf `174 / 465`.
- (f) **verfälscht:** `coupled_u0_n2 --no-brent --max-exam 50000` auf `δ = 220`: Weglassen von `Brent` erzeugt `surv = 4, lim = 4` (statt `0 / 28, lim = 0`).
- (g) Eine verfälschte Referenz (`surv=0` → `surv=1` in `ref/part1_022_nolim.txt`) wird von `cmp` abgelehnt.
*(Zusätzlich enthält `verify_d1_h6.py` das explizite Gegenmodell `f(P) = 0, f(Q) = 1`, das die Notwendigkeit von `f(P) = f(Q) = 0` für `W_out = X` und `f(U) = N` belegt.)*

**Offenlegung und Verbrauch:**
- Gelesen: `CLAUDE.md`, der Auftrag, `antigravity-14-3-h6-n-eins.md` (samt `src/coupled_u1_n1.cpp`, `src/feed_u0.py`, `src/feed_u1_n1.py`, `src/satzp_h6.hpp`, `src/u0_n1.cpp`, `src/u0_n2.cpp`, `ref/`), `chatgpt-14-3-h5.md`, `chatgpt-14-3-h5-nichtbinaer.md`, `chatgpt-14-3-h6.md` (§1), `opus-14-3-h6-budget.md` (§§1–5, `src/budget.py`, `src/masks.py`), `opus-14-3-h6-nichtbinaer.md` (`src/kmc.py`), `opus-gegenlesung-h5-kette.md` (§1), `opus-theta-zwei-allgemein.md` (§§1–3), `opus-satz-k-d-allgemein.md` (Auszüge).
- Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.
- Fehlerfunde und Korrekturen während der Sitzung:
  1. `is_uc_pure(U_C)` wurde von `verify_indep_endrest.py` als zu stark erkannt (`4 / 146` Gegenbeispiele) und sofort aus allen drei C++-Programmen entfernt; alle Tabellen und Referenzen sind vollständig ohne `is_uc_pure` neu gerechnet.
  2. In `u0_n2_dj0_uc1.cpp` wurden zwei frühe Entwurfsfehler korrigiert (`comp` relativ zu `K₀` in `H` statt nur `compAW`, sowie Zurücksetzen von `sel_lim` je `Satz P`-Auswahl).
  3. In `verify_d1_h6.py` wurden die Gewichte `λ = (z + z², 1 + z, z)` mit `ε₀ + ε₁ + ε₂ = 0` verwendet.
- Abgebrochene Vorläufe: ein erster `--write-ref`-Lauf über alle drei `δ ∈ {022, 202, 220}` erreichte kurz vor dem 10-Minuten-Tool-Limit bereits Wave 4 und wurde durch die gestraffte `run.sh`-Fassung ersetzt; ein unbegrenzter `dim J = 0`-Lauf und ein unbegrenzter `δ = 211`-Lauf (`dim J = 1`) wurden nach Zeitüberschreitung abgebrochen.
