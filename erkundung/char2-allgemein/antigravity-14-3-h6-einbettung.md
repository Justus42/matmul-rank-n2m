Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, ρ′ = 0, h = 5: Direkte Einbettung bei κ₀ = 12, s_* = 0 (u = 0 und u = 1, θ = 2)

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-einbettung.md` (Auftragsnummer `antigravity-14-3-h6-einbettung`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-einbettung/`. Zweig: `antigravity-14-3-h6-einbettung` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind `(IH₁₄)` und die Berichte zu 14.3. `R₂(14)` ist kein Eingang. Alle Ausschlüsse sind **relativ zu diesen Eingängen** und erfolgen **ohne Suchgrenze** (`toomany = 0, bigimg = 0, toolong = 0, ERR = 0`).

**Abhängigkeit von nicht gegengelesenen Berichten und Bezug zur Gegenlesung (#2177):**
- Die Reduktion des `κ₀ = 12`-Restes bei `ρ′ = 0, h = 5` auf `s_* = 0, j = 14, b = 25, sorted(B) ∈ {(7, 9, 9), (8, 8, 9)}` hängt an den nicht gegengelesenen Berichten `antigravity-14-3-h6-fuenf.md` (AGF), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-saettigt.md` (OHS), `chatgpt-14-3-h6.md` (H6) und `chatgpt-14-3-h5-saettigung.md` (SAT).
- Die `u = 0, s_* = 0`-Fälle werden aus OHS §§3–5 (**[Ü]**, nicht gegengelesen) übernommen; dieser Bericht belegt zusätzlich den exakten 8-für-8-Histogramm-Abgleich der `37 396` OHS-Inaktivmodelle mit AGF `ref/h6_sat_enum.txt` (`k = 1, j = 14, dim = 5`).
- Die hier durchgeführte **maskenfreie** direkte Einbettung für `u = 1, θ = 2, ρ′ = 0, κ₀ = 12, s_* = 0` benutzt **weder** `H5NB §5` **noch** `UC1`/`KMC`/`D1` **noch** `Satz P` (insbesondere nicht `(P-c)`, vgl. Gegenlesung `opus-gegenlesung-h6-antigravity.md`, #2177). Sie hängt ausschließlich an der Vollständigkeit der `37 396` Inaktivmodelle (OHS §3 / AGF §3.1), dem Brent-Spanntest (`τ(E) ⊆ span(Produkte)`) und den homogenen Labelgleichungen `(L)`.

---

## 1. Ergebnis in Kürze

**Hängestelle 1 (`ρ′ = 0, κ₀ = 12, s_* = 0, j = 14, b = 25`) aus AGF §3.3 wird geschlossen** — bei `u = 1, θ = 2` sogar **maskenfrei** (für beliebige `n`, Masken und Muster `(k, v, dim U_C)`):

| Fall (`ρ′ = 0, κ₀ = 12, s_* = 0`) | Modelle (bis `GL₃(F₂) × S₃`) | Geprüfte Instanzen | `noref` | `sup` | Flachtest `excl` | Funde / Abbrüche | Belegart |
|---|---:|---:|---:|---:|---:|---:|---|
| `u = 0, P = Q` (`n = 1` u. alle anderen) | `37 396` | `1 570 632` | — | `1 253 280` | `317 352` | `0 / 0` | **[Ü]** (OHS §5.1), **[N]** |
| `u = 0, P ≠ Q` (`n = 1` u. alle anderen) | `37 396` | `7 067 844` | — | `2 523 636` | `4 544 208` | `0 / 0` | **[Ü]** (OHS §5.2), **[N]** |
| `u = 1, θ = 2, ktype = 0` (`δ ∈ {022, 202, 220}`, `3` `K`-Tripel) | `37 396` | `16 491 636` | `6 418 608` | `7 526 781` | `2 546 247` | **`0 / 0`** | **[H]**, **[N]** (`run.sh` voll) |
| `u = 1, θ = 2, ktype = 1` (`δ ∈ {112, 121, 211}`, `6` `K`-Tripel) | `37 396` | `65 966 544` | `25 674 432` | `28 087 980` | `12 204 132` | **`0 / 0`** | **[H]**, **[N]** (`FULL=1`, `run.sh` Stichpr.) |
| `u = 1, θ = 2, ktype = 2` (`δ ∈ {112, 121, 211}`, `6` `K`-Tripel) | `37 396` | `65 966 544` | `7 247 616` | `52 659 984` | `6 058 944` | **`0 / 0`** | **[H]**, **[N]** (`FULL=1`, `run.sh` Stichpr.) |
| **Summe `u = 1, θ = 2, s_* = 0` (`15` `K`-Tripel)** | **`37 396`** | **`148 424 724`** | **`39 340 656`** | **`88 274 745`** | **`20 809 323`** | **`0 / 0`** | **[H]**, **[N]** |

Summenprüfung über alle `u = 1, θ = 2`-Fälle: `39 340 656 + 88 274 745 + 20 809 323 = 148 424 724` (exakt). Besuchte Flachstellen: `73 589 960` (`ktype = 0`), `195 962 874` (`ktype = 1`), `129 809 415` (`ktype = 2`), gesamt `399 362 249` (davon `391 317 170` = `97,99 %` durch die Potenzialschranke `Pot < 5` verworfen).

**Gesamtfazit für `ρ′ = 0, κ₀ = 12` (unter den genannten 14.3-Eingängen):**
- Bei `u = 0, n = 1` (`126` Masken) und bei `u = 1, θ = 2, n = 1` (`828` Masken) ist **`ρ′ = 0, κ₀ = 12` vollständig ausgeschlossen** (`s_* = 1` durch AGF §3.2, `s_* = 0` durch OHS §5 bzw. diesen Bericht).
- Das Restregister bei `ρ′ = 0, h = 5` reduziert sich damit in beiden Registern ausschließlich auf **`κ₀ ≤ 11`** (Hängestelle 2).

---

## 2. Übereinstimmung der Inaktivmodelle und `u = 0`

**[Ü]** In OHS §3 (`opus-14-3-h6-saettigt.md`, nicht gegengelesen) werden bei `ρ′ = 0, κ₀ = 12, s_* = 0` (`j = 14, b = 25`) alle `12` inaktiven `Ω` mit eindeutiger Gruppenrelation `M` vom Gewicht `m ∈ {9, 10, 11, 12}` bis auf `GL₃(F₂) × S₃` aufgezählt (`37 396` Modelle). Diese Struktur benutzt den Wert von `u` nicht; sie gilt identisch für `u = 0` und `u = 1`.

**[N]** (`src/verify_models_and_ktypes.py`, `ref/verify_models_and_ktypes.txt`):
1. Die von `opus-14-3-h6-saettigt/src/stage_bc.py` aus `ref/A9.txt..A12.txt` erzeugte Datei `models.txt` reproduziert das SHA-256 `f0fa87b9602b85fb0b17b22a6bde06417a437b8190edcfb5c73bbbae0c688385` aus OHS.
2. In **sämtlichen `37 396` Modellen** gilt `dc = (0, 0, 0)` (`β_c = w_c` farbweise). Die acht `(m, sorted(B), dc)`-Klassen stimmen **exakt** mit `HIST k=1 ... j=14 dim=5` aus AGF `ref/h6_sat_enum.txt` überein (`m = 9`: `3 504 + 13 732`, `m = 10`: `2 882 + 11 749`, `m = 11`: `976 + 3 905`, `m = 12`: `136 + 512`, Summe `37 396`). Die `10 026` Modelle bei `k = 0` in AGF bilden die entsprechende Teilmenge derselben Modellklasse.
3. Für **`u = 0, n = 1`** (`126` Masken) greifen die maskenfreien Vollläufe aus OHS §5 direkt (ebenfalls in `ref/verify_models_and_ktypes.txt` vermerkt):
   - `P = Q` (`e0.summary.txt`): `37 396 × 7 × 6 = 1 570 632` Instanzen, `every instance excluded: yes`, SHA-256 `21b9a4041507a6d870b39f264dd9f49926a7083045a2aa4aff36c890eff4dc31`.
   - `P ≠ Q` (`e1.summary.txt`): `37 396 × 21 × 9 = 7 067 844` Instanzen, `every instance excluded: yes`, SHA-256 `fbf4c567b78bc05fb662793482e853df7f73601a11a56065e3efcb69d7a16c06`.
   *(Vorbehalt: OHS ist nicht gegengelesen; `e1` wird in OHS `run.sh` erst mit `FULL=1` voll nachgerechnet.)*

---

## 3. Direkte Einbettung für `u = 1, θ = 2, ρ′ = 0, κ₀ = 12, s_* = 0`

### 3.1 Satz 1 für `u = 1` und die `K`-Bedingung `U₀`

**[H]** Im Fall `u = 1` (`|Ω| = 18`, `dim D_Y = 1`) bilden die Klassen `[Y₁]` (Label `1`) und `[Ω_ref]` (Label `2`) eine Basis von `D = V/B ≅ F₂²`. Bei `κ₀ = 12` gibt es `12` inaktive `Ω` und `6` aktive `Ω`, nämlich `Ω_ref` (am Tripel `(Q₀, Q₁, Q₂ = Q₀ + Q₁)` mit Rechten `(x_ref, y_ref) ∈ X²`) sowie fünf weitere aktive `Ω₁, …, Ω₅` mit Schlüsseln `(p_j, q_j; t_j)`, `t_j = (t_{j,1}, t_{j,2}) ∈ F₂² \ {0}`.

Nach einer geeigneten Farbpermutation `cp ∈ S₃` liegt die Nullfarbe von `Y₁` in Farbe `0`: `Y₁ = (0, P, P; a₁, b₁)` mit `ψ(Y₁) = P ⊗ (a₁ + b₁)` und `ψ(Ω_ref) = Q₁ ⊗ (x_ref + y_ref)`. Mit `B^E` (`dim = 25`), `C_in = ⟨q_i ⊗ x_i⟩` (`dim = 12`) und `Q = E / (B^E + C_in)` (`dim = 5`) erfüllen die aktiven `Ω_j` die homogenen Labelgleichungen `(L)`:
$$\ell_c \otimes v_c + t_{j,1} P \otimes u_{1,c} + t_{j,2} Q_c \otimes v_{\text{ref},c} \in B_c \qquad (c = 0, 1, 2),$$
wobei `u₁ = (0, b₁, a₁ + b₁)` und `v_ref = (x_ref, y_ref, x_ref + y_ref)`. Daraus folgen:
$$e_j := \psi(\Omega_j + t_{j,1} Y_1 + t_{j,2} \Omega_{\text{ref}}) = q_j \otimes (x_j + y_j) + t_{j,1} P \otimes (a_1 + b_1) + t_{j,2} Q_1 \otimes (x_{\text{ref}} + y_{\text{ref}}) \in Q.$$
Für `Ω_ref` selbst (`t = (0, 1)`) gilt **`e_ref = 0`**. Analog zu OHS §4.3 liefert `τ(E) ⊆ σ(B) + τ(B^E + C_in) + ⟨τ(e₁), …, τ(e₅)⟩ + ⟨Y₁, Ω_ref⟩` zusammen mit der linearen Unabhängigkeit von `[Y₁], [Ω_ref]` in `D`:
**Die fünf Vektoren `e₁, …, e₅` müssen den fünfdimensionalen Raum `Q` aufspannen (`TARGET = 5`).**

Zudem ist `B^E + C_in` unter `S₃` invariant (weil `q_i ⊗ x_i ≡ r_i ⊗ y_i ≡ p_i ⊗ (x_i + y_i) mod B^E`), sodass `Q` beim Farbtausch festbleibt (`S3_AND_SWAP_SYM ok=1` in `ref/verify_models_and_ktypes.txt`).

**[H] Alle `15` gültigen `K`-Tripel (`u = 1, θ = 2`):** Ein gültiges Tripel `K = (K₀, K₁, K₂)` mit `K₀ ∩ K₁ ∩ K₂ = 0`, `θ = Σ(2 − dim K_c) − 2 = 2`, Trägergröße `2` für `Y₁` (Label `1`) und `≥ 2` für Labels `2, 3` zerfällt unter `S₃` in genau drei Bahnen (`KTYPES_COVERED ok=1 total=15 ktype0=3 ktype1=6 ktype2=6`, `ref/verify_models_and_ktypes.txt`; die in ONB §3.1 genannten `18` enthalten die drei Fälle, in denen Label `1` in allen drei Farben sichtbar ist, was für ein `Y` ausgeschlossen ist):
- **`ktype = 0` (`δ = 022`, `3` Permutationen):** `K = ({0,1,2,3}, {0}, {0})`. Wegen `2 ∈ K₀` gilt `Q₀ ⊗ x_ref ∈ B₀`. Da `dc = (0, 0, 0)` in allen `37 396` Modellen (`B₀ = ⊕_r r ⊗ W_{0,r}` rechtsdirekt), erzwingt dies **`x_ref ∈ W_{0, Q₀}`**; da `x_ref ≠ 0`, ist **`dim W_{0, Q₀} = 0`** unmöglich (`noref`). Ferner halbiert die Symmetrie `swap(c₁, c₂)` (`(Q₀, Q₁) ↔ (Q₀, Q₀ + Q₁)`) die `42` geordneten Paare auf **`21` Paare mit `Q₁ < Q₀ + Q₁`** (`pairs_covered=42`).
- **`ktype = 1` (`δ = 112`, `6` Permutationen):** `K = ({0,1}, {0,2}, {0})`. Wegen `2 ∈ K₁` gilt `Q₁ ⊗ y_ref ∈ B₁`, also **`y_ref ∈ W_{1, Q₁}`**; **`dim W_{1, Q₁} = 0`** ist `noref`.
- **`ktype = 2` (`δ = 112`, `6` Permutationen):** `K = ({0,1}, {0,3}, {0})`. Wegen `3 ∈ K₁` gilt `1 ≡ 2 (mod K₁)`, also **`P ⊗ b₁ + Q₁ ⊗ y_ref ∈ B₁`**. Für `P ≠ Q₁` bedeutet dies bei `dc = (0, 0, 0)`, dass `b₁ = w_P + w` und `y_ref = w_{Q₁} + w` mit `w_P ∈ W_{1,P}, w_{Q₁} ∈ W_{1,Q₁}, w ∈ W_{1, P+Q₁}`; somit ist **`P ≠ Q₁ ∧ dim W_{1, Q₁} = 0 ∧ dim W_{1, P+Q₁} = 0`** sicher `noref`.

Für `u = (a₁, b₁, x_ref, y_ref) ∈ U₀` (definiert durch die obige `K`-Bedingung) ist das rohe System `(L)` **exakt äquivalent** zum modulo `K_c` reduzierten System `(L)` (`brent_u1_ref.py` prüft beide Varianten parallel und erhält identische Ergebnisse in allen `39` Vergleichsfällen).

### 3.2 Algorithmus und Volllauf (`src/brent_u1.cpp`)

**[H]** Wie in OHS §4.4 wird zu jedem der `42 · 3 − 1 = 125` zulässigen Aktivschlüssel `κ ≠ Ω_ref` der Lösungsgraph `G_κ = {(u, e) : u ∈ U₀, (L)}` gebildet (`U_κ` Projektion auf `u`, `M_κ` Faser über `u = 0`). Erlaubt werden beliebige Schlüssel (auch wiederholt, maskenfrei). Das Flachverband-Verfahren über den Schnitten der `U_κ` entscheidet exakt, ob ein `u ∈ U₀` existiert mit `S(u) = Q`.

Beschleunigungen (mathematisch äquivalent zur Direktfassung):
1. Einmalige Vor-Elimination `PairElim` der `28` `(x, y)`-Spalten je Paar `(p, q)` pro `(M, cp)`.
2. Exaktes Caching der `t = 1`-Halbgraphen `hgY[P][pi]` und der `t = 2`-Halbgraphen `hgO[pi]`; `t = 3` entsteht durch direkten Join von `hgY` und `hgO` ohne erneute `PE.reduce`-Schleife.
3. Für `ktype = 2`: `a₁`- und `xref`-Halbgraphen (`14` Bit) plus gekoppeltes `U_by = {(b₁, y_ref) : P ⊗ b₁ + Q₁ ⊗ y_ref ∈ B₁}`, sowie reine `sup`-Vorprüfung (`sup_add_by`), die `~80 %` der Fälle ohne `Ech`-Allokation verwirft.
4. `SubKey`-Hashing zur Flachstellen-Deduplizierung und kompaktes `Ech5` auf `Q`.

**[N]** Vollständige Läufe über **alle `37 396` Modelle** (`ref/k0_full.txt`, `ref/k1_full.txt`, `ref/k2_full.txt`, überall `extra_lines = 0`, `TARGET = 5`):
- `ktype = 0` (`3 × 7 × 21 = 441` Fälle/Modell): `16 491 636` Fälle, `noref = 6 418 608`, `sup = 7 526 781`, `excl = 2 546 247`, `flats = 73 589 960`, `pruned = 70 218 010`, **`0` Funde, `0` Abbrüche**.
- `ktype = 1` (`6 × 7 × 42 = 1 764` Fälle/Modell): `65 966 544` Fälle, `noref = 25 674 432`, `sup = 28 087 980`, `excl = 12 204 132`, `flats = 195 962 874`, `pruned = 193 485 141`, **`0` Funde, `0` Abbrüche**.
- `ktype = 2` (`6 × 7 × 42 = 1 764` Fälle/Modell): `65 966 544` Fälle, `noref = 7 247 616`, `sup = 52 659 984`, `excl = 6 058 944`, `flats = 129 809 415`, `pruned = 127 614 019`, **`0` Funde, `0` Abbrüche**.

*(Auf vier Kernen benötigten die Vollläufe ca. `5,5 min` für `ktype = 0`, `15,5 min` für `ktype = 1` und `30,5 min` in vier Batches à `step = 16` für `ktype = 2`.)*

### 3.3 Bemerkung zu Hängestelle 2 (`κ₀ ≤ 11`)

**[V]** Bei `κ₀ ≤ 11` ist `dim ker T ≥ 2`, sodass die Ein-Relations-Struktur `X = F₂²⁴ / K` wegfällt. Die hier verwendete `K`-Einschränkung `U₀` (`x_ref ∈ W_{0, Q₀}`, `y_ref ∈ W_{1, Q₁}`, `P ⊗ b₁ + Q₁ ⊗ y_ref ∈ B₁`) überträgt sich unmittelbar, sobald ein Inaktivmodell vorliegt; sie liefert jedoch kein neues Gegenstück zu `S*` für ungesättigte Lagen (`t ≥ 10`). Hängestelle 2 bleibt daher unverändert offen.

---

## 4. Reproduktion, Gegenproben und Offenlegung

**[N]** Standardlauf `taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-einbettung/run.sh` (POSIX `sh`, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, schreibt nur in `mktemp -d`, maximal zwei parallele Jobs, **Rückgabecode `0`**, Wandzeit: **`17 min 55 s` (`1 075 s`)**):
- erzeugt `models.txt` aus `opus-14-3-h6-saettigt/ref/A{9,10,11,12}.txt` und prüft das SHA-256;
- prüft `src/verify_models_and_ktypes.py` gegen `ref/verify_models_and_ktypes.txt`;
- rechnet **`ktype = 0` vollständig** über alle `37 396` Modelle gegen `ref/k0_full.txt`;
- rechnet `ktype = 1` und `ktype = 2` auf der festen Stichprobe `step = 20` (`1 870` Modelle) gegen `ref/k1_sample.txt` und `ref/k2_sample.txt` (mit `FULL=1` werden auch alle `37 396` Modelle gegen `ref/k1_full.txt` und `ref/k2_full.txt` nachgerechnet);
- vergleicht C++ gegen die unabhängige Python-Referenz `src/brent_u1_ref.py` (`ref/brent_u1_ref.txt`, **alle `39/39` Prüfungen `bad=0`** auf Modell `0, target = 2` und Modell `10 000, target = 5`, inklusive `FOUND`, `excl`, `sup`, `noref`, `P = Q₁` sowie roh vs. reduziert modulo `K_c`).

**Drei Gegenproben in `run.sh` (einschließlich verfälschter Bedingungen):**
- (a) **verfälscht:** abgeschwächtes Ziel `target = 2` auf Modell `0` liefert `FOUND`-Treffer in allen drei `K`-Typen (`ktype = 0: 27`, `ktype = 1: 84`, `ktype = 2: 96`, durch `brent_u1_ref.py` unabhängig bestätigt). Der Test ist also nicht leer wahr.
- (b) **verfälscht:** `--no-brent` (Abschalten des Flachverband-Tests) lässt auf `step = 1000` in allen drei `K`-Typen `FOUND_NOBRENT`-Überlebende durch (`k0 = 2 795`, `k1 = 13 055`, `k2 = 6 336`).
- (c) eine manipulierte Referenz (`excl=` → `FOUND=1 excl=` in `ref/k0_full.txt`) wird von `cmp` abgelehnt.

**Fehlerfunde und Korrekturen während der Sitzung:**
1. Im ersten Prototyp `brent_u1_proto.cpp` war die `swap(c₁, c₂)`-Bedingung für `ktype = 0` versehentlich `Q₀ > Q₁` statt `Q₁ > (Q₀ ^ Q₁)`; vor dem ersten Lauf korrigiert und in `verify_models_and_ktypes.py` (`pairs_covered = 42`) bestätigt.
2. In einer Zwischenfassung `brent_u1_fast.cpp` wurde für `ktype = 2, P ≠ Q₁` fälschlich `dim W_{1, Q₁} == 0` als `noref` behandelt; wegen der Relation `P ⊗ w + Q₁ ⊗ w + (P + Q₁) ⊗ w = 0` liegt `y_ref` in `W_{1, Q₁} + W_{1, P + Q₁}`, sodass beide Dimensionen null sein müssen (`gdim[1][Q₁] == 0 && gdim[1][P ^ Q₁] == 0`). Korrigiert und gegen den Prototyp ohne diesen Skip (`flats = 128 119, excl = 6 336, noref + sup = 60 696`) sowie `brent_u1_ref.py` bestätigt.
3. In einem isolierten Zeitmess-Patch für `ktype = 2` brach ein vorzeitiges `break` den Aufbau von `rc1[pi]` ab; nicht in `src/brent_u1.cpp` übernommen.
4. `stage_a` erwartet den Ausgabepfad als zweites Argument (`argv[2]`), nicht über stdout; `run.sh` nutzt direkt `ref/A9.txt..A12.txt` aus OHS mit SHA-256-Abgleich auf `models.txt`.

**Offenlegung:**
- Gelesen: `CLAUDE.md`, `versuche/V-OH6ST-h6-saettigt.md`, `versuche/V-OH6UN-h6-u-null-gesaettigt.md`, `versuche/V-OH6UNG-h6-u-null-gesaettigt.md`, `auftrag-antigravity-14-3-h6-einbettung.md`, `antigravity-14-3-h6-fuenf.md` (samt `src/h6_sat_enum.cpp`, `src/h6_quot_s1.py`, `ref/h6_sat_enum.txt`), `opus-gegenlesung-h6-antigravity.md`, `opus-14-3-h6-saettigt.md` (samt `run.sh`, `src/{brent.cpp,model.py,stage_bc.py}`, `ref/{e0,e1}.summary.txt`), `opus-14-3-h6-budget.md`, `opus-14-3-h6-nichtbinaer.md`, `chatgpt-14-3-h6.md` (§1–5), `antigravity-14-3-h6-endrest.md` (§3–6), `antigravity-14-3-h6-n-eins/src/feed_u1_n1.py`, `opus-14-3-h6-theta-zwei.md` (§0–4), `opus-14-3-h6-u-null-gesaettigt-b.md` (§1–3).
- Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.
