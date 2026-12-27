Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, nichtbinärer Teil: Leerung von u = 1, θ = 3, n = 1 über die gekoppelte Bildraumhebung sowie KMC-f, Satz P und D1 bei u = 0

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-n-eins.md` (Auftragsnummer `antigravity-14-3-h6-n-eins`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-n-eins/`. Zweig: `antigravity-14-3-h6-n-eins` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind `(IH₁₄)` und die Berichte zu 14.3. `R₂(14)` ist kein Eingang. Aus einer Suchgrenze folgt kein Ausschluss (die beiden Muster `(1, 4, 1)` und `(2, 3, 3)` in `u = 1, θ = 2, δ ∈ {022, 202, 220}` erreichen die Grenze `max_exam = 5 000` und werden konservativ beibehalten).

**Abhängigkeit von nicht gegengelesenen Berichten:** Die folgenden Schlüsse bauen auf den nicht gegengelesenen Berichten `antigravity-14-3-h6-rho-null.md` (AGRN), `antigravity-14-3-h6-u-eins-zwei-rest.md` (AG2), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-nichtbinaer.md` (ONB), `chatgpt-14-3-h5-nichtbinaer.md` (H5NB), `chatgpt-14-3-h5.md` (H5) und `chatgpt-14-3-h6.md` (H6) auf. Insbesondere:
- stammen die Budgetzeilen (`options`, `colour_cap`, `kappa_max`) aus H6 §1 und OBU §§3, 5, die `KMC-f`-Ungleichung aus AGRN §2.2, `Satz P` aus AG2 §4 sowie die gekoppelte Bildraumhebung (`UC2`, Scherungsquotient, `normal_check`, `Brent`-Bildspann) aus H5NB §5;
- hängt die **optionale** Zusatzbedingung **`D1`** (`A ⊗ C ⊆ U_C + Δ_f` für jede Ebene `f` durch `P, Q` bei `u = 0`) zusätzlich an der Behauptung `f(U) = N` aus H5 §5 und H5NB §3. Alle `u = 0`-Ergebnisse werden deshalb **getrennt ohne `D1` und mit `D1`** ausgewiesen.

## 1. Ergebnis in Kürze

### Teil 1: `u = 1, ρ′ = 0, κ₀ ≤ 11, n = 1` (gekoppelte Bildraumhebung, H5NB §5 für H6)

| Register (`u = 1, ρ′ = 0, κ₀ ≤ 11, n = 1`) | Eingang (`UC1`) | nach AGRN (`T3 + Satz P`) | neu (dieser Bericht) | Suchgrenze | Belegart |
|---|---:|---:|---:|---|---|
| **`θ = 3, n = 1`** (`δ ∈ {122, 212, 221}`) | 2 484 | 2 268 (`nur (0,3,5)`) | **0** (`0 / 828` je `δ`) | `lim = 0` | **[H], [N]** |
| **`θ = 2, n = 1`** (`δ ∈ {112, 121, 211}`) | 1 080 | 576 (`ohne (1,4,1)`) | **576** (`nur (0,3,5), (1,3,4)`) | `lim = 0` | **[H], [N]** |
| **`θ = 2, n = 1`** (`δ ∈ {022, 202, 220}`) | 324 | 252 (`alle 6 Muster`) | **252** (`(0,4,2), (3,3,2)` = **0**) | `lim = 84` je `δ` bei `(1,4,1),(2,3,3)` | **[H], [N]** |
| **Summe** | **3 888** | **3 096** | **828** (nur noch `θ = 2, n = 1`) | | **[H], [N]** |

Zusammen mit AGRN (`n = 2, 3` leer) ist damit der **gesamte `θ = 3`-Teil bei `u = 1, ρ′ = 0, κ₀ ≤ 11` vollständig leer** (`n ∈ {1, 2, 3, 4}: 0`). Die treibende Bedingung auf `θ = 3, n = 1` ist allein der `Brent`-Bildspann-Test (`--no-brent` lässt auf `δ = 122` wieder `756` Masken durch; `--no-y`, `--no-pure` und `--no-cover` liefern je weiterhin `0`).

### Teil 2: `u = 0, n = 2` (`465` Masken) und `u = 0, n = 1` (`126` Masken), alle `ρ′ ∈ {0, 1, 2}`

| Register (`u = 0`) | OBU (Ausgang) | `KMC-f / T3 + Satz P` (ohne `D1`) | zusätzlich mit `D1` (H5 §5) | `UC1–UC3 + D1` auf `dim J = 1` | Belegart |
|---|---:|---:|---:|---:|---|
| **`n = 2, P = Q`** (`sameY = 1`) | 225 | **90** (`60 %` weg) | **0** (`0 / 225`) | **0** | **[H], [N]** |
| **`n = 2, P ≠ Q`** (`sameY = 0`) | 240 | **84** (`65 %` weg) | **72** (`70 %` weg) | **36** (aber `dim J = 0`: **72**) | **[H], [N]** |
| **`n = 2` gesamt** | **465** | **174** (`62,6 %` weg) | **72** (`84,5 %` weg) | `dim J = 0`: 72; `dim J = 1`: 36 | **[H], [N]** |
| **`n = 1`** (`126` Masken) | 126 | **126** (`(1,4,1)`: `90 → 54`) | **126** (`(0,4,2)`: `126 → 36`, `(1,4,1)`: `90 → 24`) | — | **[H], [N]** |

Auf allen `465` `u = 0, n = 2`-Masken wurde direkt `V_vis = C` (`vvis_not_full = 0`) bestätigt. Bemerkenswert: `ρ′ = 0` (`need = 5`) allein liefert bei `u = 0, n = 2` (ohne `D1`) bereits dieselben `174` Überlebenden wie alle `ρ′ ∈ {0, 1, 2}` zusammen (`ρ′ ≥ 1` fügt keine weitere überlebende Maske hinzu).

## 2. Teil 1: Gekoppelte Bildraumhebung für `u = 1, ρ′ = 0, n = 1`

### 2.1 Anpassung von H5NB §5 auf H6

**[H]** Für `n = 1` ist `C = ⟨γ, z′γ⟩ ≅ F₂²`, `V_vis = C ⊆ N` (`h = dim N = 2 + v ∈ {5, 6}`), `U_C = U ∩ (A ⊗ C)` von Dimension `14 − k − 3v` und `U` ein `14 − k`-dimensionaler Unterraum von `A ⊗ N ≅ F₂^{3h}`. Nach `UC1` und dem `UC2`/`UC3`-Fixpunkt (`Satz P`-Auswahlen, `need = 7`, `C ⊆ N`, `F`-Rang `≥ 2` bei `v = 3`) wird `S_L` modulo dem Scherungsraum `{p ↦ [p ⊗ ν_C] : ν_C ∈ C}` gebildet. Bis auf `GL(N / C)` und Scherungen ist jedes zulässige `U` über `U_C` eindeutig durch einen Unterraum `T ≤ S_L / (Scherungen)` der Dimension `t ≤ min(v, dim(S_L / Scherungen))` gegeben.

Gegenüber H5NB §5 werden exakt die H6-Parameter eingesetzt (`β = 25`, `|Ω| = 18`, genau eine `Y`-Referenz am Punkt `1` mit Nullfarbe `c₀` und Keilwerten `w_c(1) ⊗ ε_c`, `ε = (1, 2, 3)`):
1. **Normalenrang:** `dim(A ∧ U) ≤ 18`.
2. **Reine Punktbilder (`W = X`, `β = 25`):** Mit `P_p = {ν ∈ N : p ⊗ ν ∈ U}` muss `dim(span{p ⊗ ν : ν ∈ P_p}) = dim U` (`pure-width`) und `dim(span{p ⊗ p ⊗ ν : ν ∈ P_p}) ≥ 25 − 3k` (`pure-price`) gelten.
3. **Sichtbare `Y`-Referenz:** Für die beiden sichtbaren Farben `c₁, c₂ ≠ c₀` müssen `p ∧ x = w_{c₁}(1) ⊗ ε_{c₁}` und `p ∧ y = w_{c₂}(1) ⊗ ε_{c₂}` in `U` lösbar sein (gesamter affiner Lösungsraum für den folgenden Bildspann).
4. **Aktive Schlüssel und Fixpunkt:** Aus der `UC23`-Fixpunktmenge werden alle Schlüssel gestrichen, deren Affinraum `vs_k = {ν ∈ N : p⊗ν + ε₀ N_b ∈ U, q⊗ν + ε₁ N_b ∈ U}` leer ist. Die `Ω`-Referenz muss überleben, die verbleibende Kapazität muss `≥ 7` bleiben, und `UC1` muss auf den überlebenden Schlüsseln bestehen bleiben.
5. **Normalenüberdeckung:** Mit `I = span{(p ∧ q) ⊗ ν : ν ∈ P_p ∩ P_q}` muss `dim I + cap(alive) ≥ dim(A ∧ U)` und `dim(I + span(active)) = dim(A ∧ U)` gelten.
6. **Bild-Brent-Inklusion:** Der maximale Produktspann `R` in `(A²) ⊗ (U²)` (Dimension `36h ≤ 216`, exakt in 4×`uint64_t` mit `tensAh64`) aus reinen `Y`, affiner `Y`-Referenz, inaktiven `Ω` und affinen überlebenden `Ω`-Familien muss `τ(A ⊗ U)` enthalten.

*(Hinweis zur Umsetzung: Die `Y`-Konvention `w_c(1) ⊗ ε_c` mit `ε = (1, 2, 3)` und `placeY` stimmt bitweise mit `kmc.py` und H5NB `plane.py` überein. Eine zwischenzeitliche 32-Bit-Abschneidung in `tensAh` wurde durch die unabhängige Python-Gegenprüfung in `verify_indep_py.py` sofort entdeckt und durch `tensAh64` behoben, siehe §5.)*

### 2.2 Ergebnisse nach `(θ, δ)` und Muster

**[N]** (`src/coupled_u1_n1.cpp`, `ref/coupled_u1_th3.txt`, `ref/coupled_u1_th2.txt`, `--max-exam 5000` je `(Maske, Muster)`):

| `θ` | `δ` | `UC1`-Eingang | `surv` | `lim` | überlebende Muster `(k, v, dim U_C)` |
|---|---|---:|---:|---:|---|
| 3 | `122` | 828 | **0** | 0 | **keine** |
| 3 | `212` | 828 | **0** | 0 | **keine** |
| 3 | `221` | 828 | **0** | 0 | **keine** |
| 2 | `112` | 360 | **192** | 0 | `(0,3,5): 192` (`lim=0`); `(1,3,4): 144` (`lim=0`); alle übrigen **0** |
| 2 | `121` | 360 | **192** | 0 | `(0,3,5): 192` (`lim=0`); `(1,3,4): 144` (`lim=0`); alle übrigen **0** |
| 2 | `211` | 360 | **192** | 0 | `(0,3,5): 192` (`lim=0`); `(1,3,4): 144` (`lim=0`); alle übrigen **0** |
| 2 | `022` | 108 | **84** | 84 | `(0,3,5): 84` (`lim=0`), `(1,3,4): 84` (`lim=0`), `(1,4,1): 84` (`lim=84`), `(2,3,3): 84` (`lim=84`); `(0,4,2),(3,3,2)`: **0** (`lim=0`) |
| 2 | `202` | 108 | **84** | 84 | identisch zu `022` |
| 2 | `220` | 108 | **84** | 84 | identisch zu `022` |

In `θ = 2, δ ∈ {112, 121, 211}` fallen damit **erschöpfend (`lim = 0`)**:
- `(0, 4, 2)`: `432 → 0`,
- `(2, 3, 3)`: `432 → 0`,
- `(3, 3, 2)`: `432 → 0`,
- `(1, 3, 4)`: `576 → 432` (`48` je `δ` eliminiert).

Es verbleiben dort **ausschließlich `h = 5, k ∈ {0, 1}`** (`(0, 3, 5)` und `(1, 3, 4)`). In `θ = 2, δ ∈ {022, 202, 220}` fallen erschöpfend (`lim = 0`) `(0, 4, 2)` (`252 → 0`) und `(3, 3, 2)` (`252 → 0`).

**Unabhängiges Python-Zertifikat für `θ = 3, δ = 122, id = 0`** (`src/verify_indep_py.py`, `ref/indep_py.txt`): Für die Hyperebene `U = ker(φ)` mit `φ = (1, 0, 4)` in `A ⊗ N ≅ F₂¹⁵` (`dim U = 14, dim(A ∧ U) = 15, pure_w = 14, pure_p = 26 ≥ 25`, `Y`-Referenz lösbar, `|alive| = 7 = need`, `dim I = 12`, `dim(I + active) = 15`) hat der volle maximale Produktspann `R` die Dimension `121` (`104` rein, `116` mit `I`, `117` mit `Y`, `121` mit den `7` Aktiven) und verfehlt `τ(A ⊗ U)` in **`4` Richtungen (`tau_miss = 4`)**.

## 3. Teil 2: `u = 0, n = 2` (`465` Masken) und `u = 0, n = 1` (`126` Masken)

### 3.1 Rahmenkorrektur für `u = 0`

**[H]** Bei `u = 0` gilt `|Ω| = 17`, `ρ′ ∈ {0, 1, 2}` und nach Lemma B (`OBU §3.2`) `κ₀ ≤ 12, 14, 15`, also `need = 5, 3, 2`. `Satz P` wird farbweise **ausschließlich** in Farben mit `gap_c ≤ 1` (`ρ′_c = 0`, sodass `P1` und `P2` gelten) angewendet; zwischen maximalen `(Auswahl, need)`-Paaren gilt strikte Pareto-Dominanz (`m₁ ⊆ m₂` und `need₂ ≤ need₁`).

Für `u = 0, n = 2` gilt nach H5NB §3 automatisch `C ⊆ N` (`V_vis = C` wird auf allen `465` Masken direkt bestätigt: `vvis_not_full = 0`). Damit gilt nach dem Wachstumslemma `h ≥ 4 + d − r_max = 6` für **beide** `dim J ∈ {0, 1}` (**Berichtigung** gegenüber dem kurzen Einschätzungsabsatz in AGRN §6, der für `dim J = 1` noch `v ∈ {2, 3}` nannte):
- `dim J = 0` (`d = 4, r_max = 2`): `h = 6, v = 2`, `dim U_C = 8 − k ≤ 8` in `A ⊗ C ≅ F₂¹²`.
- `dim J = 1` (`d = 3, r_max = 1`): `h = 6, v = 3`, `dim U_C = 5 − k ≤ 5` in `A ⊗ C ≅ F₂⁹`.

### 3.2 Ergebnisse für `u = 0, n = 2` (`465` Masken)

**[N]** (`src/u0_n2.cpp`, `ref/u0_n2_kmcf.txt`, `ref/u0_n2_kmcf_d1.txt`, `ref/u0_n2_dj1_d1.txt`):

| `δ` | `sameY` | OBU | `Satz P` | `KMC-f + Satz P` (ohne `D1`) | `KMC-f + Satz P + D1` (H5 §5) | `UC1–UC3 + D1` (`dim J = 1`) |
|---|---:|---:|---:|---:|---:|---:|
| `022` | 0 | 28 | 26 | **12** | **8** | 4 |
| `022` | 1 | 27 | 27 | **18** | **0** | 0 |
| `112` | 0 | 52 | 52 | **16** | **16** | 8 |
| `112` | 1 | 48 | 48 | **12** | **0** | 0 |
| `121` | 0 | 52 | 52 | **16** | **16** | 8 |
| `121` | 1 | 48 | 48 | **12** | **0** | 0 |
| `202` | 0 | 28 | 26 | **12** | **8** | 4 |
| `202` | 1 | 27 | 27 | **18** | **0** | 0 |
| `211` | 0 | 52 | 52 | **16** | **16** | 8 |
| `211` | 1 | 48 | 48 | **12** | **0** | 0 |
| `220` | 0 | 28 | 26 | **12** | **8** | 4 |
| `220` | 1 | 27 | 27 | **18** | **0** | 0 |
| **Summe** | | **465** | **459** | **174** (`−62,6 %`) | **72** (`−84,5 %`) | **36** (`skipped_uc = 0`) |

- **Ablationen (Vorläufe):** Ohne `f`-Kontraktion (`--no-f`) überleben `459 / 465` Masken (`run.sh`). Ohne `Satz P` (`--no-satzp`) überleben ebenfalls `174 / 465` (die `6` von `Satz P` allein eliminierten Masken fallen also auch unter `KMC-f`). Mit `--max-rho 0` überleben ebenfalls genau `174 / 465` (`ρ′ ≥ 1` liefert keinen zusätzlichen Überlebenden).
- **Abhängigkeit von `D1` (H5 §5 / H5NB §3):** Der komplette Ausschluss von `u = 0, n = 2, P = Q` (`225 → 0`) sowie die Absenkung von `174 → 72` und `UC1–UC3` auf `dim J = 1` (`72 → 36`) benutzen `f(U) = N` für Pflichtebenen `f` durch `P, Q`, also `A ⊗ C ⊆ U_C + Δ_f`. **Ohne `D1`** lautet das gesicherte Zwischenregister `174` Masken (`90` mit `P = Q`, `84` mit `P ≠ Q`).
- **Unabhängige Python-Zertifikate (`ref/indep_py.txt`):**
  1. `id = 0` (`δ = 220, P = Q = 1, nk = 6`, **alle 6 erlaubten Schlüssel**, ohne `Satz P`, ohne `D1`): fällt unter `KMC-f` über alle `7` Typen `J` (`surv_dJ = []`); mit `--false-no-f` überleben alle `7` Typen (`[1, 1, 1, 1, 1, 0, 1]`).
  2. `id = 411` (`δ = 022, P = Q = 1`, alle `8` `ρ′ = 0`-Budgetauswahlen, `need = 5`): besteht `KMC-f` allein (`pass_no_d1 = 8`), fällt unter `KMC-f + D1` über alle `8` Auswahlen (`pass_d1 = 0`).

### 3.3 Ergebnisse für `u = 0, n = 1` (`126` Masken)

**[N]** (`src/u0_n1.cpp`, `ref/u0_n1_t3.txt`, `ref/u0_n1_t3_d1.txt`, `F`-Rang `≥ 3` bei `v = 3` wie in OBU §6.1):

| Muster `(k, v, dim U_C)` | OBU (`T3`) | `T3 + Satz P` (ohne `D1`) | `T3 + Satz P + D1` (H5 §5) |
|---|---:|---:|---:|
| `(0, 3, 5)` | 126 | **126** | **126** |
| `(1, 3, 4)` | 126 | **126** | **126** |
| `(2, 3, 3)` | 126 | **126** | **126** |
| `(0, 4, 2)` | 126 | **126** | **36** (`0` bei `P = Q`; `4/8` in `022,202,220`, `8/16` in `112,121,211` bei `P ≠ Q`) |
| `(1, 4, 1)` | 90 | **54** (`0` bei `P = Q, δ ∈ {112,121,211}`; halbiert bei `P ≠ Q`) | **24** (`0` bei `P = Q` und bei `022,202,220`; `8/16` in `112,121,211` bei `P ≠ Q`) |
| `(2, 4, 0)` | 0 | **0** | **0** |

Ohne `Satz P` (`--no-satzp`, Gegenprobe in `run.sh`) bleibt `(1, 4, 1)` bei `90` (`9` `PAT`-Zeilen statt `6`).

## 4. Hängestelle und Wiedereinstieg

**Offene Restregister [H]:**
1. **`u = 1, ρ′ = 0, κ₀ ≤ 11`:** Ausschließlich **`θ = 2, n = 1` (`828` Masken)**:
   - `δ ∈ {112, 121, 211}`: `576` Masken (`192` je `δ`), nur noch `(0, 3, 5)` (`192` je `δ`) und `(1, 3, 4)` (`144` je `δ`), `lim = 0`.
   - `δ ∈ {022, 202, 220}`: `252` Masken (`84` je `δ`), `(0, 3, 5)` und `(1, 3, 4)` sicher überlebend (`84` je `δ`, `lim = 0`), `(0, 4, 2)` und `(3, 3, 2)` leer (`0`, `lim = 0`), `(1, 4, 1)` und `(2, 3, 3)` offen durch Suchgrenze (`lim = 84` je `δ`).
   - **`θ = 3` (`n = 1, 2, 3, 4`) ist vollständig leer (`0`).**
2. **`u = 0` (`n = 2` und `n = 1`):**
   - `n = 2`: `174` Masken ohne `D1` bzw. **`72` Masken (`P ≠ Q` nur; `P = Q` leer) mit `D1`** (alle `72` bestehen `KMC-f + D1` bei `dim J = 0`, `36` auch `UC1–UC3 + D1` bei `dim J = 1`).
   - `n = 1`: `126` Masken (reduzierte Musterzahlen oben).

**Wiedereinstieg [V]:**
- Bei **`u = 1, θ = 2, n = 1`**: Auf den verbleibenden `h = 5`-Mustern (`(0, 3, 5)`, `(1, 3, 4)`) bei `δ ∈ {112, 121, 211}` (`192` Masken bis `S₃`) analog zum `θ = 3`-Beleg prüfen, ob eine **direkte** Wahl der reinen Gruppen `W_{c,p}` oder eine `Brent`-Verschärfung (ohne den vollen `P_p`-Spann `R_pure`, oder mit exakter Einzelwahl von `ν_b ∈ vs_k` statt des ganzen affinen Raums) greift; bei `δ ∈ {022, 202, 220}` die `GL₃(F₂)`-Kanonisierung von `U_C` nutzen, um `(2, 3, 3)` und `(1, 4, 1)` ohne Suchgrenze zu klären.
- Bei **`u = 0`**: Zunächst die Pflichtebenen-Bedingung `D1` (`f(U) = N` für `f` durch `P, Q`, H5 §5) eigenständig für H6 gegenprüfen (sie leert `u = 0, n = 2, P = Q` sofort); danach die gekoppelte Bildraumhebung (`coupled_u1_n1`, angepasst auf `u = 0` mit zwei `Y`-Referenzen und `|Ω| = 17`) auf die `126` `n = 1`-Masken anwenden, wo der `Brent`-Bildspann bereits bei `u = 1, θ = 3` alle `2 484` Masken geleert hat.

## 5. Reproduktion und Gegenproben

**[N]** `taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-n-eins/run.sh` (POSIX `sh`, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, schreibt ausschließlich in `mktemp -d`, höchstens zwei parallele Jobs, **Rückgabecode `0`**, Wandzeit: **`4 min 59,2 s`** (`4m59.233s` real, `5m56.761s` user, `0m0.936s` sys)).

Geprüft werden:
1. Bau von `coupled_u1_n1`, `u0_n2`, `u0_n1`.
2. Erzeugung aller Eingangsströme und `verify_indep_py.py` byteweise gegen `ref/indep_py.txt`.
3. `coupled_u1_n1` (alle neun `(θ, δ)`-Typen) byteweise gegen `ref/coupled_u1_th3.txt` und `ref/coupled_u1_th2.txt`.
4. `u0_n2` und `u0_n1` byteweise gegen `ref/u0_n2_kmcf.txt`, `ref/u0_n2_kmcf_d1.txt`, `ref/u0_n2_dj1_d1.txt`, `ref/u0_n1_t3.txt` und `ref/u0_n1_t3_d1.txt`.
5. **Sechs absichtlich verfälschte Gegenproben:**
   - (a) `coupled_u1_n1 --no-brent` auf `u = 1, θ = 3, δ = 122`: Weglassen des `Brent`-Bildspanns lässt `756` Schein-Überlebende übrig (statt `0`).
   - (b) `u0_n2 --no-uc --no-f` auf `u = 0, n = 2`: Weglassen der `f`-Kontraktion lässt `459` Masken überleben (statt `174`).
   - (c) `u0_n1 --no-satzp` auf `u = 0, n = 1`: Abschalten von `Satz P` erhält `(1, 4, 1)` in `9` Zeilen (`90` Masken) statt `6` (`54` Masken).
   - (d) `verify_indep_py.py --false-no-f`: Weglassen von `f` lässt `u = 0, n = 2, id = 0` über alle `7` Typen `J` passieren.
   - (e) `verify_indep_py.py --false-no-d1`: Weglassen von `D1` lässt `u = 0, n = 2, id = 411` in allen `8` Auswahlen passieren.
   - (f) Eine verfälschte Referenz (`surv=0` → `surv=1` in `ref/coupled_u1_th3.txt`) wird von `cmp` abgelehnt.

## 6. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `STATUS.md` (Anfang), der Auftrag, `versuche/V-OH6BU-h6-budget.md`, `antigravity-14-3-h6-rho-null.md` (samt `README.md`, `run.sh`, `src/rho0_satzp.hpp`, `src/feed_rho0_raw.py`, `src/kmcf_n23.cpp`, `src/uc123_n2.cpp`, `src/t3_satzp_n1.cpp`, `ref/t3_satzp_n1.txt`), `chatgpt-14-3-h5-nichtbinaer.md` (samt `src/plane.py`, `src/uone.py`, `src/check.py`), `chatgpt-14-3-h5.md` (§5), `chatgpt-14-3-h6.md` (§1), `opus-14-3-h6-budget.md` (samt `src/budget.py`, `src/masks.py`, `src/sol.py`, `src/kmc.py`, `src/uc1.py`, `src/t3.py`, `src/uc23.py`), `opus-14-3-h6-nichtbinaer.md` (§§1–3, 5).
- Keine Subagenten, keine Fremdmodell-Anfragen, nichts ins Projektgedächtnis geschrieben.
- Fehlerfund durch unabhängige Gegenprüfung: Im ersten Entwurf von `coupled_u1_n1.cpp` schnitt der `uint32_t`-Rückgabetyp von `tensAh` in `prod_vec` und `tau_vec` bei `3h ≥ 15` die oberen Bits des `A`-Faktors ab, wodurch `θ = 3, δ = 122` zunächst scheinbar überlebte. Das unabhängige reine Python-Zertifikat `verify_indep_py.py` (beliebig genaue Integer) deckte dies an `id = 0, φ = (1, 0, 4)` sofort auf (`tau_miss = 4` statt `0`). Nach Einführung von `tensAh64` (`uint64_t`) wurden sämtliche `(θ, δ)`-Typen vollständig neu gerechnet und alle Referenzen neu erzeugt.
- Rechenzeit: Alle Einzelläufe und der abschließende `run.sh`-Lauf (`4 min 59,2 s` auf zwei Kernen) deutlich unter 30 Minuten. *(Abgebrochene Vorläufe: ein erster unoptimierter `u0_n2`-Vollauf ohne Frühausstieg, ein langsamer `022`-Vollauf mit `max_exam = 100 000` vor dem `tensAh64`-Fix.)*
