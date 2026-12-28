Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3: Vollständige Leerung von u = 0, n = 2 sowie S*-Sättigungsstarre und s_* = 1-Ausschluss bei h = 5

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-fuenf.md` (Auftragsnummer `antigravity-14-3-h6-fuenf`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-fuenf/`. Zweig: `antigravity-14-3-h6-fuenf` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind `(IH₁₄)` und die Berichte zu 14.3. `R₂(14)` ist kein Eingang. Aus einer Suchgrenze folgt kein Ausschluss; im hier vorgelegten Abschluss von `u = 0, n = 2` steht überall **`lim = 0`** (`max_exam = 0`). Alle C++-Programme laufen **ohne** `is_uc_pure`.

**Abhängigkeit von nicht gegengelesenen Berichten:** Die Schlüsse bauen auf den nicht gegengelesenen Berichten `antigravity-14-3-h6-endrest.md` (ER), `antigravity-14-3-h6-n-eins.md` (AG1), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-nichtbinaer.md` (ONB), `chatgpt-14-3-h5-saettigung.md` (SAT), `chatgpt-14-3-h5-nichtbinaer.md` (H5NB), `chatgpt-14-3-h6.md` (H6) und `opus-theta-zwei-allgemein.md` (OTZ) auf. Insbesondere:
- stammen die Budgetzeilen, `Satz P`-Auswahlen, `V_vis = C` und `s_* = 0` für `u = 0, P = Q, κ₀ = 12` aus H6 §1, OBU §§3–5 und AG1 §§2–3;
- stammt `D1` für H6 (unbedingt bei `u = 0`) aus ER §3;
- stammen `S*`, die Orientierungsaufzählung (`pattern{9,10,11}.txt`) und der Breite-eins-Quotienten-Brent-Test aus SAT §§1–3, übertragen auf H6 (`β = 25, dim J_s = 11, κ₀ = 12`).

---

## 1. Ergebnis in Kürze

| Register | Eingang (ER §5) | Neu (dieser Bericht) | Suchgrenze | Belegart |
|---|---|---|---:|---|
| `u = 0, n = 2, P = Q` | `0 / 225` (ER §3) | **`0 / 225`** | `lim = 0` | **[Ü]**, **[H]** |
| `u = 0, n = 2, P ≠ Q, dim J = 1` | `{022,202,220}: 0/84`, `{112,121,211}: lim=24` | **`0 / 240`** (alle `6` `δ`) | **`lim = 0`** | **[H]**, **[N]** |
| `u = 0, n = 2, P ≠ Q, dim J = 0` | `36` nach `UC1 + D1` (`2` `lim`: `id = 144, 349`) | **`0 / 240`** (alle `6` `δ`) | **`lim = 0`** | **[H]**, **[N]** |
| **`u = 0, n = 2` gesamt (`465` Masken)** | **`36` offen (`dim J = 0`), `24` `lim` (`dim J = 1`)** | **vollständig leer (`0 / 465`)** | **`lim = 0`** | **[H]**, **[N]** |
| `h = 5`, `ρ′ = 0, κ₀ = 12, k ∈ {0, 1, 2}` | `s_* ≤ 1`, `dc ∈ {0, 1}³` | **`dc = (0, 0, 0)` in allen `503 686` Modellen** | `skipped_e = 0` | **[H]**, **[N]** |
| `u = 0, n = 1, P ≠ Q`, `κ₀ = 12, s_* = 1` | offen (`72` Masken) | **`0 / 72`** (alle `6` `δ`, auch ohne Ranggrenze) | **`lim = 0`** | **[H]**, **[N]** |
| `u = 1, θ = 2, n = 1`, `κ₀ = 12, s_* = 1` | offen (`828` Masken) | **`0 / 108` (`δ = 022`), `0 / 360` (`δ = 112`)** (Farbsym.: `0 / 1 404`) | **`lim = 0`** | **[H]**, **[N]** |
| `u = 0, n = 1` (`126`) & `u = 1, θ = 2, n = 1` (`828`) gesamt | `h = 5` offen | `h = 5` bleibt offen; bei `κ₀ = 12` **nur noch `s_* = 0, j = 14, b = 25, sorted(B) ∈ {(7, 9, 9), (8, 8, 9)}`** (ca. `82–85 %` der `ρ′ = 0`-Budgetzeilen fallen) | — | **[H]**, **[N]** |

---

## 2. Teil 1: Vollständige Leerung von `u = 0, n = 2` (`465` Masken, `lim = 0`)

### 2.1 Exakte Symmetrie- und Bahnzerlegung (`src/verify_n2_sym.py`)

**[H]** Auf `u = 0, n = 2, P ≠ Q` wirken `GL₃(F₂)` (kontragredient auf `A*`), die Farbvertauschung `c₀ ↔ c₁` (mit `p ↔ q`, `e₀ ↔ e₁`) und der Basiswechsel `swap(ε₀, ε₁)` auf `C = F₂⁴`.

**[N]** (`ref/verify_n2_sym.txt`):
1. `swap(ε₀, ε₁)` lässt die sechselementige Menge der `dim J = 1`-Typen `{6, 7, 9, 11, 13, 14}` sowie `J = 0` invariant (`J_SWAP_INV ok=1`).
2. Alle `16` `kmcf`-Masken von `δ = 112, sameY = 0` (lokale IDs aus `feed_u0_full.py n2 --delta 112 --same-y 0`) zerfallen unter `(GL₃(F₂), swap c₀↔c₁, swap ε₀↔ε₁)` in genau drei Bahnen:
   - Bahn A (`8` Masken): `[24, 28, 35, 39, 74, 78, 85, 89]` (Repräsentant lokal `id = 24`),
   - Bahn B (`4` Masken): `[26, 37, 76, 87]` (Repräsentant lokal `id = 26`),
   - Bahn C (`4` Masken): `[30, 33, 80, 83]` (Repräsentant lokal `id = 30`).
   Die explizite 1-zu-1-Bijektion `24 ↔ 74` durch `(swap c₀↔c₁, swap ε₀↔ε₁)` (ohne `GL₃(F₂)`-Anteil) ist einzeln bestätigt (`EXACT_ISO_24_74 ok=1`).
3. Alle drei globalen `endrest`-Fälle `id = 144` (`δ = 211`), `id = 299` (`δ = 112`, lokal `39`) und `id = 349` (`δ = 121`) liegen unter exakter Farb- und `ε`-Transformation in Bahn A (Repräsentant lokal `id = 24`, `ENDREST_LIM_IDS_IN_ORB24 ok=1`).
4. Auf `δ = 022, sameY = 0` bilden die vier `UC1 + D1`-Überlebenden (`[27, 31, 38, 42]`) eine einzige `GL₃(F₂)`-Bahn (`N2_022_DJ0_SURV_ORBIT ok=1`).
5. Die in den C++-Programmen eingesetzten Beschleuniger `solve_act_affine` (`600` Zufallsinstanzen, `322` lösbar, `278` leer, `0` Abweichungen) und `intersect_sub8` (`300` Zufallsinstanzen, `0` Abweichungen) sind unabhängig gegen Brute-Force (`0..63`) geprüft.
6. `verify_color_sym.py` (`ref/verify_color_sym.txt`) sichert die exakte Farbsymmetrie über `{022, 202, 220}` und `{112, 121, 211}`.

### 2.2 `dim J = 1`: alle `24` offenen Suchgrenzen geschlossen (`src/u0_n2_dj1_fast.cpp`)

**[H]** `u0_n2_dj1_fast.cpp` führt die volle gekoppelte Bildraumhebung (`h = 6, d = 3, v = 3`, ohne `is_uc_pure`, mit `GL₃(F₂)`-Bahnenkanonisierung, Stabilisator-Deduplizierung, `O(1)`-`intersect_sub8` und 6-Schritt-`solve_act_affine`) ohne Suchgrenze (`max_exam = 0`) aus.

**[N]** (`ref/dj1_112_id24_a.txt`, `ref/dj1_112_id24_b.txt`, `ref/dj1_112_rest.txt`):
- `id = 26, 30, 76, 80` (`δ = 112`): sämtlich `uc_seen = 148 136, uc_fx = 0, exam = 0, surv = 0, lim = 0`.
- `id = 24` (`δ = 112`, alle `6` `J`-Typen, `max_exam = 0`, `~7 min 24 s` Einkernzeit bzw. `~3 min 45 s` auf zwei Kernen):
  - `J = 13`: `exam = 23 036 624, surv = 0, lim = 0`
  - `J = 6`: `exam = 23 140 228, surv = 0, lim = 0`
  - `J = 11`: `exam = 23 036 624, surv = 0, lim = 0`
  - `J = 14`: `exam = 23 080 040, surv = 0, lim = 0`
  - `J = 7`: `exam = 23 080 040, surv = 0, lim = 0`
  - `J = 9`: `exam = 15 789 684, surv = 0, lim = 0`
  - Summe auf `id = 24`: **`exam = 131 163 240, surv = 0, lim = 0`** (`uc_seen = 9 109 600, uc_fx = 31 404`).

Zusammen mit ER §4.2 (`δ ∈ {022, 202, 220}: 0 / 84, lim = 0`) und §2.1 ist **`u = 0, n = 2, P ≠ Q, dim J = 1` vollständig leer (`0 / 240, lim = 0`)**.

### 2.3 `dim J = 0`: dualer `UC1`-Abschluss und monotoner Reinheitsschnitt (`src/u0_n2_dj0_dual.cpp`)

**[H] Dualer `UC1`-Satz:** Sei `V := U_C^⊥ ≤ A* ⊗ C*` (`dim V = 4 + k ∈ {4, 5, 6}`, `d = 4, v = 2`). Dann ist `UC1(U_C) + D1(U_C)` äquivalent zu:
1. `V ∩ D_q^⊥ = 0` und `V ∩ Δ_{f_mand}^⊥ = 0` für die Pflichtebene `f_mand` durch `P, Q`;
2. für jede Ebene `f ∈ 1..7` und jedes `ψ = (ψ₀, ψ₁, ψ₂) ∈ V ∩ Δ_f^⊥` liegen `f ⊗ ψ₀, f ⊗ ψ₁, f ⊗ ψ₂` in `V`.

Dies liefert einen unter Teilraumeinschluss monotonen Abschlussoperator `close_dual(V)` und erzwingt `V ∩ Δ_f^⊥ ≤ A* ⊗ V_f` mit `V_f := {α ∈ C* : f ⊗ α ∈ V}` und `dim V_f ≥ max(0, dim V − dim Δ_f)`. Die Auswahl der beiden Ebenen `f₁, f₂` mit kleinstem `dim Δ_f` umgeht die Engstelle `D_q = 8, dim Δ_f = [3, 3, 6, 6, 6, 6, 6]` der primalen `K₀/Q`-Aufzählung (`src/u0_n2_dj0_coupled.cpp`).

**[H] Exakter monotoner Reinheitsschnitt (`pure_sum_ok`):** Aus `pp.r ≥ 25 − 3k` (mit `k = dim V − 4`) und `dim(N / C) = 6 − 4 = 2` folgt `dim(Pp[p]) ≤ dim(PpC[p]) + 2` für alle `p ∈ 1..7`, also `sum_{p=1..7} dim(PpC[p]) ≥ (25 − 3k) − 14 = 23 − 3 · dim V`. Mit `PpC[p] = p(V)^⊥` in `C = F₂⁴` gilt `dim(PpC[p]) = 4 − dim p(V)`, und somit:
$$\sum_{p=1}^{7} \dim p(V) \le 5 + 3 \cdot \dim V.$$
Die Bedingung ist unter Inklusion von `V` monoton und wird direkt am Fixpunkt von `close_dual(V)` geprüft (zusätzlich gegen `normal_check_dj0` per `assert` abgesichert). Analog wird innerhalb `pure_width_T_ok_d4` die exakte Schranke `ppC_sum + 7(2 − t) + sum_p dim(T ∩ R_p) ≥ 25 − 3k` geprüft (da `dim(Pp[p] / PpC[p]) = (2 − t) + dim(T ∩ R_p)`).

**[N] Primale vs. duale Gegenprüfung (`δ = 022, sameY = 0, max_exam = 0`):**
- Primale Fassung (`u0_n2_dj0_coupled.cpp`, `1 min 21,6 s`): `TOTAL in=28 kmcf=8 uc1=4 fx=4 surv=0 lim=0 uc1_ok=708752 uc_fx=238720 exam=4270912`.
- Duale Fassung ohne `pure_sum_ok` (`1 min 5,8 s`): **bitgenau identische** Zahlen (`uc1_ok=708752 uc_fx=238720 exam=4270912`, inklusive jeder Einzelauswahl).
- Duale Fassung mit `pure_sum_ok` (`ref/dj0_022.txt`, `24,4 s`): `TOTAL in=28 kmcf=8 uc1=4 fx=4 surv=0 lim=0 uc1_ok=213808 uc_fx=72532 exam=1696732`.

**[N] `δ = 112, sameY = 0, max_exam = 0` (`ref/dj0_112_26_30.txt`, `ref/dj0_112_id24_r0.txt`, `ref/dj0_112_id24_r1.txt`):**
- `id = 26, 30`: beide `kmcf = 1, uc1 = 0, fx = 0, surv = 0, lim = 0`.
- `id = 24` (`24` Auswahlen, `12` mit `D_q = 6` und `12` mit `D_q = 8`; aufgeteilt über `--sel-mod 2 --sel-rem {0, 1}`):
  - `r0` (`ref/dj0_112_id24_r0.txt`): `uc1_ok = 279 400, uc_fx = 113 010, exam = 50 889 582, surv = 0, lim = 0`.
  - `r1` (`ref/dj0_112_id24_r1.txt`): `uc1_ok = 298 388, uc_fx = 123 920, exam = 51 131 480, surv = 0, lim = 0`.
  - Summe: `uc1_ok = 577 788, uc_fx = 236 930, exam = 102 021 062, surv = 0, lim = 0` (identisch zum ungeteilten Vorlauf ohne `sum_trp`-Schnelltest in `9 min 6,6 s`).

**Ergebnis:** `u = 0, n = 2` (`465` Masken, `P = Q` und `P ≠ Q`, `dim J = 0` und `dim J = 1`) ist unter `(IH₁₄)` und den genannten 14.3-Eingängen **vollständig leer (`0 / 465, lim = 0`)**.

---

## 3. Teil 2: `h = 5`-Reste (`u = 0, n = 1` und `u = 1, θ = 2, n = 1`)

### 3.1 Ansatz 1: Vollständige `S*`-Sättigungsaufzählung für H6 (`ρ′ = 0, κ₀ = 12, k ∈ {0, 1, 2}`)

**[H]** In H6 (`r = 69, β = 25, dim X = 14, dim J_s = 11`) gilt bei `ρ′ = 0, κ₀ = 12` nach OBU §4: `dim ker T = 1`, `T: F₂¹² → J_s` surjektiv, eindeutige Gruppenrelation vom Gewicht `m ∈ {9, 10, 11, 12}`, `b − j = 11`, `j ∈ {13, 14}` (wegen Lemma S: `f₁₂ = 22 < 23`), `b ∈ {24, 25}`, `s_* = 25 − b ∈ {1, 0}` und `β_c − w_c = b_c − v_c`.

**[N]** (`src/rel_h6.cpp`, `src/h6_sat_enum.cpp`, `ref/rel12_sum.txt`, `ref/h6_sat_enum.txt`):
- `rel_h6 12` liefert `814 167` Orientierungen ohne Einzelgruppe, `939` rohrangvolle Orientierungen und `90` Träger-/Erweiterungsbahnen. Zusammen mit `chatgpt-14-3-h5-saettigung/ref/pattern{9,10,11}.txt` ergeben sich `(2 294, 2 090, 669, 90)` erweiterte Bahnen für `m = (9, 10, 11, 12)`.
- `h6_sat_enum` prüft alle Koeffizientenkerne (`dim N_in ≤ 5`, `j_img ≥ 11`) und sämtliche `k ∈ {0, 1, 2}`-Rohkernel-Hebungen (`max_e = 4, skipped_e = 0`):
  - **Gesamt:** **`503 686`** passierende Inaktivmodelle (`K4: 436 558`, `f1: 210 619`, `group: 373 418`, `image-width: 52 311`, `nu-zero: 1 070 347`, `sat: 56 831 499`).
  - **Sättigungsstarre:** **In sämtlichen `503 686` Modellen gilt `dc = (0, 0, 0)`**, also `β_c = w_c` in allen drei Farben!
  - Zulässige `(j, dim N_in, sorted(b))`:
    - `k = 0` (`10 026`): `(j = 14, dim = 5)`, `sorted(b) ∈ {(7, 9, 9), (8, 8, 9)}` (`10 026`).
    - `k = 1` (`67 632`): `(j = 13, dim = 4)`, `sorted(b) ∈ {(6, 9, 9), (7, 8, 9), (8, 8, 8)}` (`30 236`), oder `(j = 14, dim = 5)`, `sorted(b) ∈ {(7, 9, 9), (8, 8, 9)}` (`37 396`).
    - `k = 2` (`426 028`): `(j = 13, dim = 4)` (`59 944`), `(j = 14, dim = 4)` (`328 688`) oder `(j = 14, dim = 5)` (`37 396`), stets mit `sorted(b) ∈ {(6, 9, 9), (7, 8, 9), (8, 8, 8)}` (`j = 13`) bzw. `{(7, 9, 9), (8, 8, 9)}` (`j = 14`).

### 3.2 Ansatz 2: Vollständiger `s_* = 1`-Quotienten-Brent-Test (`src/h6_quot_s1.py`)

**[H]** Übertragung von SAT §3 auf H6 (`j = 13, b = 24, s_* = 1, Z = X / X_in = F₂¹`): Wegen `dc = (0, 0, 0)` liegt der einzige fehlende reine Basisvektor `p₀ ⊗ v` in genau einer Farbe `c₀ ∈ {0, 1, 2}`. Die Produktspann-Schranke in `Z` beträgt `69 − 3 · 13 − 24 = 6` mit `τ(A ⊗ Z) ⊆ span(pair + y + act)`. Für die `Y`-Referenzen wird die schwächere 2-Produkt-Bündel-Relaxation zugelassen (unabhängige Rang-1-Realisierungen beider sichtbaren Farbkomponenten).

**[N]** (`ref/h6_quot_s1.txt`):
- **`u = 0, n = 1, P ≠ Q` (`need = 5`):** **`0 / 72`** über alle sechs `δ`-Typen (`022, 202, 220`: je `0 / 8`; `112, 121, 211`: je `0 / 16`). Der Ausschluss gilt sogar **ohne** Ranggrenze (`--no-limit`: `0 / 72`; das maximale `cap` mit `TARGET` liegt bei `3` für `δ = 022` und `4` für `δ = 112`).
- **`u = 1, θ = 2, n = 1` (`need = 6`):** **`0 / 108`** auf `δ = 022` und **`0 / 360`** auf `δ = 112` (auch ohne Ranggrenze; per `verify_color_sym.py` über alle `6` `δ`-Typen: **`0 / 1 404`**, damit auch alle `828` verbliebenen `h = 5`-Masken).

**Folge für `ρ′ = 0, κ₀ = 12` [H]:** Zusammen mit OBU §4 (`s_* = 0` für `u = 0, P = Q`) verbleibt bei `κ₀ = 12` in **sämtlichen drei** `h = 5`-Restregistern ausschließlich **`s_* = 0, j = 14, b = 25, gap = (0, 0, 0), sorted(B) ∈ {(7, 9, 9), (8, 8, 9)}`**. Dadurch schrumpft die Zahl der `ρ′ = 0`-Budgetzeilen bei `κ₀ = 12` um `81,9–85,4 %`:
- `u = 0, θ = 2, δ = 112`: `707 → 200 (s_* ≤ 1, dc = 0) → 108 (s_* = 0)`
- `u = 0, θ = 2, δ = 022`: `994 → 279 → 145`
- `u = 1, θ = 2, δ = 112`: `525 → 162 → 86`
- `u = 1, θ = 2, δ = 022`: `802 → 279 → 145`

### 3.3 Ansatz 3 und genaue Hängestelle für `h = 5` (Abbruchregel)

**[N]** Eine Diagnose auf `u = 0, n = 1, P = Q, δ = 022, ρ′ = 0` (`need = 5`) liefert die überlebenden Zeugen `k = 0: nr = 15, cap = 8, nav = 8, vs = [16..16], rpy = 108, ry = 2, tau_mod_py = 15, r_pp = 363` sowie `k = 1: vs = [4..4], rpy = 92, ry = 2, tau_mod_py = 16, r_pp = 75`.

**Hängestelle [H]:**
1. **Bei `ρ′ = 0, κ₀ = 12, s_* = 0`:** Wegen `j = 14, b = 25` ist `Z = X / X_in = 0`, sodass ein Quotienten-Brent-Test leer ist (`69 − 42 − 25 = 2 = dim D`). Ein Ausschluss erfordert die direkte Einbettung der `5` (bzw. `6`) aktiven `Ω` und der `Y`-Referenzen in die expliziten `10 026` (`k = 0`) bzw. `37 396` (`k = 1`) Inaktivmodelle mit `j = 14, b = 25` (bei denen `N_in = N` festliegt und `C ⊂ N` nur `155` `2`-Ebenen zulässt).
2. **Bei `ρ′ = 0, κ₀ ≤ 11` (`need = 6` bei `u = 0`, `need = 7` bei `u = 1`):** Eine naive Einzelwahl `ν_b ∈ vs_k` (`16^8` bei `k = 0`) ist nicht erschöpfend durchzählbar; es fehlt das strukturelle Äquivalent zu `S*` für ungesättigte Lagen (`t ≥ 10`), das den Längenpreis (`25` reine Gruppenpfade, `17` bzw. `18` `Ω`) direkt mit `dim U_C` koppelt.

**Aktuelles Restregister nach diesem Bericht [H]:**
- `u = 0, n = 2`: **leer (`0 / 465, lim = 0`)**.
- `u = 0, n = 1` (`126` Masken): nur `h = 5` (`P = Q`: `54` Masken, `(0, 3, 5), (1, 3, 4)`; `P ≠ Q`: `72` Masken, `(0, 3, 5), (1, 3, 4)` sowie `(2, 3, 3): 36`); bei `ρ′ = 0, κ₀ = 12` nur noch `s_* = 0, j = 14, b = 25, sorted(B) ∈ {(7, 9, 9), (8, 8, 9)}`.
- `u = 1, θ = 2, n = 1` (`828` Masken): nur `h = 5, k ≤ 1` (`(0, 3, 5), (1, 3, 4)`); bei `ρ′ = 0, κ₀ = 12` nur noch `s_* = 0, j = 14, b = 25, sorted(B) ∈ {(7, 9, 9), (8, 8, 9)}`.

---

## 4. Reproduktion, Gegenproben und Offenlegung

**[N]** `taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-fuenf/run.sh` (POSIX `sh`, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, schreibt nur in `mktemp -d`, maximal zwei parallele Läufe, **Rückgabecode `0`**, Wandzeit: **`9 min 45,1 s`** (`9m45.070s` real, `17m9.769s` user, `0m2.744s` sys)).

Byteweise verglichen werden die zwölf Dateien in `ref/`: `dj0_112_id24_r0.txt`, `dj0_112_id24_r1.txt`, `dj1_112_id24_a.txt`, `dj1_112_id24_b.txt`, `rel12_sum.txt`, `h6_sat_enum.txt`, `dj0_022.txt`, `dj0_112_26_30.txt`, `dj1_112_rest.txt`, `verify_n2_sym.txt`, `verify_color_sym.txt`, `h6_quot_s1.txt`.

**Sieben Gegenproben in `run.sh` (einschließlich verfälschter Bedingungen):**
- (a) **verfälscht:** `u0_n2_dj0_dual --no-brent --max-exam 50000` auf `δ = 022`: liefert `surv=4 lim=4` (statt `0, lim=0`).
- (b) **verfälscht:** `u0_n2_dj0_dual --no-d1 --max-exam 50000` auf `δ = 022`: liefert `kmcf=12 uc1=12 fx=12 surv=12 lim=12` (statt `8, 4, 4, 0, 0`).
- (c) **verfälscht:** `u0_n2_dj1_fast --no-brent --only-id 24 --only-j 13 --max-exam 50000` auf `δ = 112`: liefert `surv=1 lim=1`.
- (d) **verfälscht:** `u0_n2_dj1_fast --no-d1 --only-id 24 --only-j 13 --max-exam 50000` auf `δ = 112`: liefert `surv=1 lim=1`.
- (e) **verfälscht:** `h6_quot_s1.py --no-target`: lässt `72 / 72` (`u = 0, P ≠ Q`) und `468 / 468` (`u = 1, θ = 2`) passieren.
- (f) **verfälscht:** `h6_quot_s1.py --min-act 3`: lässt `35 / 72` (`u = 0, P ≠ Q`) und `19 / 468` (`u = 1, θ = 2`) passieren.
- (g) Eine manipulierte Referenz (`surv=0` → `surv=1` in `ref/dj0_022.txt`) wird von `cmp` abgelehnt.

**Fehlerfunde und Korrekturen während der Sitzung:**
1. In `h6_sat_enum.cpp`: 32-Bit-Überlauf in `tn32` bei `3 · full_d > 32` vor dem ersten Lauf erkannt und auf `tn64` / `Basis64` umgestellt; bei Erweiterung auf `k = 2` (`full_d = 17`) verursachte `bm[1024]` einen Speicherzugriffsfehler (`exit 139`, korrigiert auf `bm[2048]` mit `assert(full_d <= 17)`), und die Vorprüfung `j_img < 12` wurde auf `j_img < 11` gelockert (von `473 978` auf `503 686` Modelle, `max_e = 4`, weiterhin `dc = (0, 0, 0)` überall).
2. In `verify_n2_sym.py`: `swap(ε₀, ε₁)` tauschte anfangs fälschlich `m = 0 ↔ m = 1` in `yk`; korrigiert, danach `EXACT_ISO_24_74 ok=1` und alle Bahnenprüfungen bestanden.
3. In `h6_quot_s1.py`: frühe Entwürfe hatten eine fehlerhafte `b = 3`-Maskierung in `key_lab` sowie einen konservativen `dim4`-Rücksprung ohne `TARGET`-Prüfung; beide korrigiert und durch Gegenproben sowie manuelle Nachprüfung der Schlüsselmenge belegt.
4. `u0_n2_dj0_coupled.cpp` lief auf `id = 24, D_q = 8, Df = [3, 3, 6, 6, 6, 6, 6]` in eine Zeitüberschreitung; ersetzt durch den dualen `UC1`-Abschluss (`u0_n2_dj0_dual.cpp`) plus `pure_sum_ok` und `sum_trp`-Schnelltest.

**Offenlegung:**
- Gelesen: `CLAUDE.md`, `STATUS.md` (Anfang), `versuche/V-OH6RER-h6-rho-eins-rest.md`, `auftrag-antigravity-14-3-h6-fuenf.md`, `antigravity-14-3-h6-endrest.md` (samt `run.sh`, `src/`, `ref/`), `antigravity-14-3-h6-n-eins/src/{satzp_h6.hpp,feed_u1_n1.py}`, `opus-14-3-h6-budget.md` (samt `src/{budget.py,masks.py,kmc.py}`), `chatgpt-14-3-h5-nichtbinaer.md`, `chatgpt-14-3-h5-saettigung.md` (samt `src/{relations.cpp,saturation.py,quotient.py}`), `chatgpt-14-3-h6.md` (§1).
- Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.
