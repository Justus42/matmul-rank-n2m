Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der kleineren Eingänge der Wegdatei und zweite Lesung von Dots 14.8-Reparatur

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-weg-siebzig-b.md`. Lesestand: `main` bei `921c591` (Merge #2239). Alle Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (Prüferlauf oder eigenes Skript in dieser Sitzung), **[Ü]** übernommen (mit Quelle, nicht neu hergeleitet), **[V]** vermutet. In Urteilsspalten stehen ausschließlich „trägt“, „trägt mit Präzisierung“ und „trägt nicht“.

Umgebung: Remote Linux-VM (Ubuntu 24.04), 4 CPU-Kerne, 15 GiB RAM, `python3` (Standardbibliothek), `g++`, `PYTHONSAFEPATH=1` bzw. `python3 -I -B`. Einzelne Werkzeugaufrufe haben ein Zeitlimit von etwa `600 s`; wo ein `run.sh` dieses Limit bei Parallellast erreichte, ist der abgeschlossene Rest separat vermerkt.

---

## Teil 1: Urteil

### 1.0 Urteilstafel

| Rang | Gegenstand | Urteil | Belegart |
|---|---|---|---|
| 3 | LÜ: `chatgpt-f2-14-8-luecke.md` mit Prüferordner (zweite Lesung: `W₀`-Quotient, Hebungswechsel samt RHS, Vollständigkeit von `key.cpp`) | trägt mit Präzisierung | [H], [N], [Ü] |
| 7 | E51: `opus-14-3-h6-u-null-rest.md` §3 (`κ₀ = 12, ρ′ = 0, s_* = 1`, `FULL=1`-Einschätzung) | trägt mit Präzisierung | [H], [N], [Ü] |
| 8 | E45: `opus-14-3-h6-nichtbinaer.md` §3.1 (`15` `K`-Typen, Herleitung der Liste) | trägt mit Präzisierung | [H], [N] |
| 10 | E53: `opus-14-3-h6-fall-zwei/ref/register.txt` (`13` offene Zeilen), Abgleich mit dem Bericht | trägt mit Präzisierung | [N], [Ü] |

Kein Gegenstand trägt nicht.

---

### 1.1 Rang 3, LÜ: `chatgpt-f2-14-8-luecke.md` (zweite Lesung)

**Urteil:** trägt mit Präzisierung

**Prüferlauf [N]:** `time sh erkundung/char2-allgemein/chatgpt-f2-14-8-luecke/run.sh`: Rückgabecode `0`, Wandzeit `5m28,1s` (`328,1 s`), User-Zeit `8m2,2s` (zwei parallele Einzelthread-Jobs, temporäres Arbeitsverzeichnis). `SHA256SUMS` stimmt; alle 14 Referenzvergleiche (`h6search`, `h6ypure`, `normalcheck`, `counter`, `phitest`, `phi`, `sat8`, `fullgen`, `full0`, `full1`, `refine`, `key`, `mutant`, `witness`) sind `identisch`; Ausgabe `Referenzvergleich identisch; korrigierter Endrest leer.`

#### (a) Quotient nach `W₀` (`base.hpp`, `sat8.py`) — [H], [N]

- **[H]** `Model` in `chatgpt-f2-14-8-luecke/base.hpp` (Z. 38–60) konstruiert `W₀` exakt für die beiden Zeilentypen:
  - Für Rang-zwei-`A` (`cross(a₀, a₁) ≠ 0`, `Ω`-Zeile): `cols` enthält genau `(a₀ << 3i, a₁ << 3i)` für `i = 0, …, f − 1`, also `F_i ρ = λ_i ℓ` bei projizierten Koordinaten `0`. Über `F₂` ist dies die vollständige Lösungsmenge von `ℓ × F_i ρ = 0` (`a₀ × x = 0 ⇒ x = λ a₀`, `a₁ × y = 0 ⇒ y = μ a₁`, `a₀ × y + a₁ × x = (μ + λ)(a₀ × a₁) = 0 ⇒ μ = λ`).
  - Für Rang-eins-`A` (`cross(a₀, a₁) = 0`, `Y`-Zeile an Punkt `p`): `cols` enthält `(p << 3i, 0)` und `(0, p << 3i)` für alle `F_i` sowie `(1 << (shift+i), 0)` und `(0, 1 << (shift+i))` für jede projizierte Koordinate `φ_i`, bei der `pts[j] = p` für alle `j` mit `ids[j] = i` gilt.
  - `H.ker` behält genau die Vektoren mit `val(x, y) = 0` (alle Relationszeilen erfüllt). `X.ker` hat `assert(X.ker.size() == 14)`.
- **[H]** Bitbreiten und Überläufe: maximal `nx = 3·5 + 2 = 17` (`D₂`), also maximal `2·nx·6 = 204` Bits (`Bas` hat `204` Einträge, `V` fasst `256` Bits); in `ten()` gilt für `s = 0` stets `s + 2·nx ≤ 34 ≤ 64` (kein Shift-UB); `cols.size() ≤ 14 < 64`; `2·nr ≤ 6`.
- **Präzisierung (unsichtbare `φ_i`-Koordinaten in `rowdata()`):** **[H]** In `base.hpp` Z. 81 enthält `cols` im Rang-eins-Fall (`else`, Modus `31`) die unsichtbaren `φ_i`-Spalten nicht, und `fullgen.py` Z. 54–55 setzt diese Bits in `b` auf `0`. Die Rechnung bleibt dennoch exakt für alle sieben Formen, weil sich jede beliebige Verschiebung `φ_j` (mit `p = pts[j]`) durch eine reine `p`-Verschiebung in `F_i` kompensieren lässt, deren Gesamtvektor in `W₀` liegt:
  - `D₂` (`same`, `diff22`, `diff23`): `φ_j` ist nur für `p = pts[j]` unsichtbar; `fullmodels()` setzt ein RHS-Bit `(i, j)` nur bei `pts[j] >> i & 1 = 1`. Also kompensiert `F_i ← F_i + choice_{i,j} · p` jedes `choice_{i,j}`, und der Differenzvektor hat `val = 0` und liegt in `W₀`.
  - `D₃-3`: `T = e₀^T F₀ + e₁^T F₁ + e₂^T F₂`; für jedes `p ∈ {1, 2, 4}` löst das passende `F_i = p` das RHS-Bit `c_j φ_j`.
  - `D₃-2-3` (`n₀ = 3`, Basis `vv = [3, 4]` von `n₀^⊥`): `dot(3,1) = 1`, `dot(3,2) = 1`, `dot(4,4) = 1`. `D₃-2-7` (`n₀ = 7`, `⟨vv⟩ = ⟨3, 5, 6⟩`): für jedes `p ∈ {1, 2, 4}` existiert `i ∈ {0, 1}` mit `dot(vv[i], p) = 1`.
  - `shared` (`pts = [1, 2], ids = [0, 0]`): wegen `1 ≠ 2` existiert keine unsichtbare `φ`-Koordinate.
- **[H]** In `sat8.py` (Z. 87–105, 113–130) ist `W₀` analog exakt gebildet (`Y` ist bei `u = 4` rein, daher `φρ = 0` auf `Y`); `assert D[0] == CC[3] and D[1] == CC[0]` sichert die Eichung `F_i → F_i + aφ` mit `2^{10} = 1024` verbleibenden Tafeln.

#### (b) Hebungswechsel samt RHS (`fullgen.py`, `full.cpp`, `refine.py`) — [H], [N], [Ü]

- **[H]** `fullmodels()` (`fullgen.py` Z. 106–125) deckt unter jedem Hebungswechsel `F_i → F_i + Σ_j c_{i,j} G_{5+j}` sämtliche erreichbaren RHS-Kombinationen ab: bei `D₂` genau die Bits `(i, j)` mit `pts[j] >> i & 1 = 1` (`6`, `4` bzw. `5` Bits, also `64`, `16` bzw. `32` Modelle), bei `D₃` alle `8` Kombinationen (`c in range(8)`), bei `shared` alle `4` (`c in range(4)`). Die `F_3, F_4` (bzw. `F_2, F_3` in `D₃-2-*`) treten in den Relationen nicht auf; ihre Verschiebung wird vollständig durch das Komplement `cb` abgedeckt. Auch bei binär abhängigen `D`-Fehlercodes bleibt `(Komplementvertreter cb, alle RHS)` eine sichere Obermenge.
- **[N]** `normalcheck.py` (Z. 25–33) bestätigt die sieben `D₂`-Residualtafeln aus `DV §6.3`; nur `same(7,7)`, `diff22(3,5)` und `diff23(3,7)` mit `α = β = 0` erreichen `B* = 23`.
- **[H]** `GL₂`-Normierung von `L` (`fullgen.py` Z. 51–52, 60–61) und Normierung von `M` (`M ~ M + L` in Modus `31/40`, `M ~ M + t L` mit `t ∈ P₁` in Modus `41`, Z. 73–76) sind zulässige Äquivalenzen. In Modus `41` passt `pm2` (`z₀², z₀z₁, z₁²`) zu `err` und `f4eval` (`i mod 3` für `(1, ω, ω²)`).
- **[H]** Eindeutigkeit von `raw[(a, b)]` (`fullgen.py` Z. 88, 101): `ok(L, M)` erzwingt `det(L_i, M_i; L_j, M_j)(1, ω) ≠ 0` in `GF(4)`. In Modus `31/40` (`deg 1`) wie in Modus `41` (`t` Grad `1`, `t₂` Grad `0`) folgt aus `L_i Δt + M_i Δt₂ = 0` bei `z = (1, ω)` sofort `Δt(1, ω) = 0` und `Δt₂ = 0`, also `Δt = 0` wegen der `F₂`-Unabhängigkeit von `1, ω`. Keine Überschreibung eines Schlüssels in `raw`.
- **[H]** `full.cpp` Z. 15 (`k ∈ {4, 8}` wegen `ok(L, M) ⇒ rk(codes) = 2`) und Z. 21 (`max 8^5 = 32 768`) sind überlaufsicher. `refine.py` Z. 97–102 übergibt alle `7424` `PASS`-Zeilen ohne Filterung nach `spec()`.
- **Präzisierung (wie in `opus-gegenlesung-14-8-luecke.md` P1–P6 [Ü]):** Geltungsbereich nur `b < j(U)` (nicht `b = j(U)`, also insbesondere bleibt die Naht `B23` offen); der Klammerzusatz „bereits `K₁ = K₁^Ω`“ in LÜ §1.1 ist nicht begründet und entbehrlich (gebraucht wird nur `W(V) ⊂ P₁K₁^Ω`); `DV §2` (`1784` Masken), die geometrische Herleitung der drei `D₃`-Normalformen (`DVR §3.1`, `E28`), `D §§2–3` und die Identifikation normierter und roher Syzygien (`DV §4, §6.2`) bleiben übernommene Eingänge.

#### (c) Vollständigkeit der Schlüsselsuche in `key.cpp` — [H], [N]

- **[H]** `seen.insert(sp)` (`key.cpp` Z. 43) ist zulässig, weil `B`, `dim Z = gen.size()` und die Ränge in `local(gen, sp)` basisunabhängig sind (nur von `sp = Z` abhängen).
- **Präzisierung zur Pivot-Begründung (`base.hpp` Z. 14, `key.cpp` Z. 50–61):** **[H]** `Bas` speichert obere Dreiecksform (nicht reduzierte Zeilenstufenform), sodass ein einzelnes Koordinatenbit allein `span(B)` nicht notwendig annihiliert. Der Code verwendet aber `f_j(v) := (B.red(v) >> j) & 1` (`key.cpp` Z. 55). Da `Bas::red` deterministisch absteigend reduziert, ist `B.red` `F₂`-linear mit Kern `span(B)`. Somit gilt exakt `f_j(b) = 0` für alle `b ∈ span(B)` und `f_j(t) = 1`, weshalb jede erfolgreiche Erweiterung `Z′ ⊃ Z` mindestens einen Schlüssel `k ∈ Z′ \ Z` mit `f_j(rows[i].p) = 1` enthalten muss. Keine Such-, Knoten- oder Zeitkappe vor `dim Z = u`; bei `pass && !local()` (Z. 49) werden alle `k ∈ ks \ sp` verzweigt.
- **[H]** `local()` (`key.cpp` Z. 19–40): `active` verlangt `k >> 6 ≠ 0` (`T′ ≠ 0` bzw. `k ≠ 0`). Die `K₀`-Untergrenze `3m − B.rk` ist gültig: Die Hülle enthält alle wirklichen `Ω`-Bedingungen (`key = 0` liefert `c = 0`, keine Restriktion auf `Λ`), `Λ ↦ Λ ∘ z` ist injektiv wegen `Z = ⟨wirkliche Schlüssel⟩`, und in Modus `31` projiziert `red(t, ybasis)` (`refine.py` Z. 110–111) entlang `d ⊗ P₁`, tötet also den `Y`-Anteil `κd`, sodass `Λ ∘ z` in `U_r³` liegt. `GF(8192)` (`0x201b`, Irreduzibilität in `counter.py` nachgerechnet) ist generisch für Minorengrade `≤ 3u ≤ 12 < 13`.
- **[N]** `key weak-b` und `witness.py` liefern identisch zur Referenz den Zeugen (Tafel 36, Modell 26, Ergänzung 23, sichtbares `b = 1`).

**Blätter (Rang 3):** `B15, B19, B21, B22`: **Keines** dieser Blätter ist danach vollständig frei von ungelesenen Teilen (`E11` FA und `E17` GP bleiben offen; für `B19, B22` zusätzlich die geometrische Ableitung der drei `D₃`-Normalformen aus `DVR §3.1`/`E28`, für `B23` weiterhin die Naht `DV §§6.1–7.3`). Innerhalb von `LÜ` selbst (einschließlich der `G1`-Übertragung in `E30` für `B15`) verbleiben nach dieser zweiten Lesung keine ungelesenen neuen Schritte.

---

### 1.2 Rang 7, E51: `opus-14-3-h6-u-null-rest.md` §3 (`FULL=1`)

**Urteil:** trägt mit Präzisierung

#### Mathematische Durchsicht (§§3.1, 3.3, `stage_bc1.py`, `brent1.cpp`) — [H]

- **[H]** §3.1: Bei `ρ′ = 0, κ₀ = 12, s_* = 1` (`j = 13, b = 24`) gilt `Σ dim L_c = 12`, `dim ker Φ = 11`, `dim X_in = 13`, `dim G = 25`, also genau eine fehlende reine Richtung `p_* ⊗ z` mit `z ∉ X_in` und `X = X_in ⊕ ⟨z⟩`. Direktheit (`B^E = B_in ⊕ ⟨p_* ⊗ z⟩`) und `K4` (`(A ⊗ X_in) ∩ (B_in + ⟨p_* ⊗ z⟩) = B_in`) bleiben erhalten.
- **[H]** `stage_bc1.py`: Da `Σ_c n_c ≤ 12` (`need ∈ {0, 1, 2}`), zählt `ext_codes` alle lokalen Codes ohne Gewicht-1-Wort mit `1` oder `2` Zusatzdimensionen (in einer oder zwei Gruppen) vollständig auf; die Stabilisatornormierung in `stab` wirkt auf die `12 − m` Ergänzungslinien bei festgehaltenem `M`.
- **[H]** §3.3 und `brent1.cpp`: `Q = Q_in ⊕ Q_z` (`3 + 2`). `In`-Projektion (`z` in alle `B_c`, `QD = 3, TARGET = 3`) und `z`-Vortest (`zpre()`, unabhängig in `zpre_ref.py`) sind notwendige Bedingungen. Im Produktionsmodus (`-3`, Z. 270–299) werden für alle Überlebenden der `In`-Projektion sämtliche `21` Lagen und alle überlebenden `ū ∈ F₂⁴` auf `V_ū = X_in⁴ + ⟨ū z⟩` (`53` Bit, bei `ū = 0` `52` Bit) durchsucht. Die Flachverbandsuche (Z. 166–221) ist exakt: `u = 0` wird vorab über `Ech Z` abgedeckt (Z. 166); `Pot(F)` enthält alle `E_κ(u)` für `u ∈ F \ {0}`; Abbruchmarken `toomany`, `bigimg`, `toolong` werden von `summary1.py` (Z. 27) als Fehler gewertet. `ψ(Y)` (`nc != 1`, Z. 117) stimmt mit der Tabelle in `OHS §4.2` überein (`σ₀, σ₁, σ₂, τ, ψ([w₁,w₂,w₃,w₄]) = w₃ + w₄`).

#### Prüferlauf und `FULL=1`-Laufzeitschätzung — [N], [Ü]

Alle Schritte des Standardlaufs wurden in Scratch-Verzeichnissen (außerhalb des Repos) ausgeführt; der Gesamtlauf wurde in zwei Abschnitten gefahren, da `stage_a 12` allein bereits über `8` Minuten lief und das `600 s`-Zeitlimit der Einzelaufrufe berührte:

| Abschnitt | Ergebnis | Laufzeit |
|---|---|---|
| Stufe A (`m = 9..12`, `stage_a`) | `OK stage A counts`, alle `A9..A12.txt` bytegleich zu `OHS/ref/A*.txt` (anschließend Zeitlimit in `stage_bc1.py`) | `~10 min` (bis Zeitlimit) |
| Stufe B/C (`stage_bc1.py` auf `OHS/ref/A9..A12.txt`) | Rückgabecode `0`; `ref/stage_bc1.txt` und `ref/models1.sha256` identisch (`61 914` Modelle) | `165 s` |
| `rows_u0.py`, `zpre_ref.py` | Rückgabecode `0`; identisch zu `ref/rows_u0.txt` (`max rho bound at u=0: 1`) und `ref/zpre.txt` (`2016 of 3969`) | `< 10 s` |
| Schritt 4 (`brent1`, `620` Modelle `≡ 0 mod 100`, 2 Jobs) | Rückgabecode `0`; identisch zu `ref/e1.sample.summary.txt`; `every instance excluded: yes`; `zpre` C++ = Python (`2016 of 3969`) | **`194 s`** |
| Schritt 5 (`refcheck.py` auf Modellen `0, 30000, 50000`) | Rückgabecode `0`; `refcheck agree: yes` (`231` Lagenfälle) | `224 s` |
| Schritt 6 (Gegenproben (a)–(d)) | Rückgabecode `0`; alle vier erkannt (`C++ 4, Python 4`; `5762` In-Überlebende; `61480` Flachverband-Lagenfälle) | `33 s` |

- **[N]** Rechenkontrolle der abgelegten `ref/e1.summary.txt`: `20696 + 25904 + 12786 + 2528 = 61 914`, `61 914 × 21 × 9 = 11 701 746`, `× 21 = 245 736 666`, `3 535 596 + 7 595 343 + 570 807 = 11 701 746`, `570 807 × 21 = 11 986 947 = 5 895 715 + 6 091 232` (exakt).
- **Präzisierung (`FULL=1`-Laufzeitschätzung, [N]):** Die geschichtete `1 %`-Stichprobe (`620` von `61 914` Modellen, `≡ 0 mod 100`) benötigte **`194 s` Wandzeit auf 2 Kernen** (`≈ 388 s` Kernzeit, `0,626 s/Modell`). Linear hochgerechnet auf alle `61 914` Modelle ergibt das:
  - **ca. `38 750 s ≈ 10,8` Kernstunden**,
  - **ca. `2,7 h` Wandzeit** auf allen `4` Kernen dieser VM (bzw. **ca. `5,4 h`** mit den `2` parallelen Jobs in `run.sh`).
  - (Zum Vergleich: Opus nennt im Bericht `4,8` Kernstunden; diese VM ist dementsprechend etwa `2,2×` langsamer pro Kern, konsistent mit den `328 s` gegen `138 s` bei Rang 3.)
  - **`FULL=1` ist damit in `30` Minuten nicht möglich** und wurde nicht gestartet. Das Gesamturteil über alle `61 914` Modelle (`ref/e1.summary.txt`, SHA-256 `c1947d32...`) bleibt für die `99 %` außerhalb der Stichprobe **[Ü]**.

**Blätter (Rang 7):** `B40`: **nicht** frei von ungelesenen Teilen (der `FULL=1`-Volllauf von `E51` selbst bleibt offen; zudem stehen `E11` FA und `E9` noch in der Restliste).

---

### 1.3 Rang 8, E45: `opus-14-3-h6-nichtbinaer.md` §3.1 (`15` `K`-Typen)

**Urteil:** trägt mit Präzisierung

#### Eigene Herleitung der Liste — [H], [N]

`D = F₂² = {0, 1, 2, 3}` besitzt genau `5` Unterräume: `{0}` (`δ = 2`), `⟨1⟩, ⟨2⟩, ⟨3⟩` (`δ = 1`) und `D` (`δ = 0`). Bedingungen für `K = (K₀, K₁, K₂)`:
1. `θ = δ₀ + δ₁ + δ₂ − 2 ≥ 2 ⇔ Σ dim K_c ≤ 2`.
2. Jeder Nichtnullvektor `a ∈ {1, 2, 3}` hat Trägergröße `≥ 2`, liegt also in höchstens einem `K_c` (daraus folgt `K_i ∩ K_j = {0}` für `i ≠ j`).
3. Jedes `Y`-Label `a ∈ {1, …, 2 − u}` hat Trägergröße genau `2`, liegt also in genau einem `K_c`.

Vollständige Fallunterscheidung über alle `(δ₀, δ₁, δ₂)` mit `Σ dim K_c ≤ 2`:

| Muster `(δ₀, δ₁, δ₂)` | `θ` | Farbanordnungen | `u = 0` | `u = 1` | `u = 2` |
|---|---:|---:|---:|---:|---:|
| `(0, 2, 2)`: `(D, 0, 0)` | 2 | 3 | 3 | 3 | 3 |
| `(1, 1, 2)`: `(⟨x⟩, ⟨y⟩, 0)`, `x ≠ y` | 2 | 3 | `3·2 = 6` (`{x,y}={1,2}`) | `3·4 = 12` (`1 ∈ {x,y}`) | `3·6 = 18` |
| `(1, 2, 2)`: `(⟨x⟩, 0, 0)` | 3 | 3 | 0 | `3·1 = 3` (`x = 1`) | `3·3 = 9` |
| `(2, 2, 2)`: `(0, 0, 0)` | 4 | 1 | 0 | 0 | 1 |
| **Summen** | | | `θ=2: 9` | **`θ=2: 15`**, `θ=3: 3` | `θ=2: 21`, `θ=3: 9`, `θ=4: 1` |

#### Präzisierungen (genaue Stellen) — [N], [H]

1. **`opus-14-3-h6-nichtbinaer.md` §3.1, Z. 51:** Die Tabelle druckt für `u = 1, θ = 2` die Zahl **`18`** statt **`15`** (`src/sol.py` erzeugt korrekt **`15`** Tripel für `θ = 2` und **`3`** für `θ = 3`, Summe `18`). Das nachgelagerte Register (`kmc.txt`, `uc1.txt`, `AG-E`) benutzt die richtigen `15` Tripel; nur die Tabellenzelle in Z. 51 ist fehlerhaft.
2. **`antigravity-14-3-h6-einbettung.md` Z. 66 (Nebenbefund):** Die Klammererklärung für die `18` in ONB §3.1 („die drei Fälle, in denen Label `1` in allen drei Farben sichtbar ist“) ist zahlenmäßig ungenau: Es gibt **`6`** solche ausgeschlossenen `(1, 1, 2)`-Tripel (`{x, y} = {2, 3}`, beide Reihenfolgen × `3` Farbanordnungen), nicht `3`; `15 + 6 = 21` (die `u = 2, θ = 2`-Anzahl).
3. **`opus-14-3-h6-theta-zwei/src/gen.py` Z. 49–54:** Die Abfrage `if len(ss[a]) == 1:` ist toter Code, da Z. 48 bereits `len(ss[a]) >= 2` erzwingt.

**Prüferlauf [N]:** `opus-14-3-h6-nichtbinaer/run.sh` in einer Scratch-Kopie: `OK relation types 1 7 225`, `OK point directness at k = 4 (maps 40320 min excess 2)`, `OK kmc`, `OK kmc.free`, `OK uc1`, `OK u = 0 independent of the capacity filter`, `OK F-rank condition carries no exclusion`. Der Gesamtlauf traf unter Parallellast durch Rang 10 in Schritt 4 das `600 s`-Zeitlimit; Schritt 4 wurde sofort einzeln nachgeholt: Rückgabecode `0`, `~88 s`, `OK falsified claim (a) detected (1912 versus 0 excluded)`, `OK falsified claim (b) detected (771 versus 591 survive at u = 0)`, `OK falsified claim (c) detected`.

**Blätter (Rang 8):** `B41`: **nicht** frei von ungelesenen Teilen (`E11` FA, `E49` Vollständigkeit der AG-Hebung, `E47` Volllauf `ktype 1, 2` und `E9` bleiben offen).

---

### 1.4 Rang 10, E53: Register `opus-14-3-h6-fall-zwei/ref/register.txt`

**Urteil:** trägt mit Präzisierung

#### Abgleich mit dem Bericht, `ORA` und `E52` — [N]

- **`register.py` gegen `ref/register.txt`:** bytegleich reproduziert aus `opus-14-3-h6-r-alpha/ref/register.txt` (`86` offene Zeilen) und `ref/fall2_9_10.err`, `ref/fall2_11_12.err` (keines enthält `models=` oder `bigker`). `SHA256SUMS`: Rückgabecode `0`.
- **Formelprobe über alle `86` Datenzeilen:** `Tot = 2κ₀ − j + k − e_min` und `slackS = f(j) − (j + κ₀ − k + e_min − [Fall I])` (mit `e_min = r` in Fall I, `0` in Fall II, `f(12) = 22, f(13) = 24, f(14) = 27`, sonst `2j − 1`) ergeben **`0` Abweichungen**.
- **Summenzeilen gegen `opus-14-3-h6-fall-zwei.md` §§1, 3.2, 6:**
  - `4` geschlossene Zeilen: `Lemma F (i), k = 0`: `1` (`(9,0,3,I,14)`), `Lemma P`: `2` (`(6,0,3,I,9)`, `(7,0,3,I,11)`), `Lemma Z₂ / fall2.py`: `1` (`(12,1,1,II,13)`).
  - `82` offene Zeilen: `r = 0: 0`, `r = 1: 5`, `r = 2: 26`, `r = 3: 51`; `k = 0, Fall I: 4`, `k = 0, Fall II: 50`, `k = 1, Fall I: 0`, `k = 1, Fall II: 28` (Fall II gesamt `78` vs vorher `79`).
  - `6` offene Zeilen mit `slackS = 0, j ∈ {12, 13}`: `(8,0,3,I,12)`, `(9,0,3,I,13)`, `(10,0,2,I,13)`, `(10,0,2,II,12)`, `(11,1,1,II,12)`, `(11,1,2,II,12)` — exakt wie in §6 Z. 246–248.
- **Die `13` offenen Zeilen mit `k = 1, r = 2` gegen `E52` (`opus-14-3-h6-codewort-inzidenz.md` §0):** Alle `13` liegen in Fall II (`(9,1,2,II,9..14)` mit `Tot = 10..5`, `(10,1,2,II,11..14)` mit `Tot = 10..7`, `(11,1,2,II,12..14)` mit `Tot = 11..9`) und stimmen in allen `Tot`-Werten überein. Die `7` Fall-I-Zeilen mit `(k = 1, r = 2)` waren bereits im Vorregister `ORA` geschlossen.

**Prüferlauf [N]:** `opus-14-3-h6-fall-zwei/run.sh`:
- Schritte 1–4 (`SHA256SUMS`, `brent_n`-Regression gegen `brent.cpp`, `fall2 m = 9..12` ohne Modell, verfälschte Läufe `NA=1`/`WMIN=0`, `control_f2.py`, alle `5` Stichproben, `77` gespeicherte Modelle `(10,0,2,I,13)` mit `0 fail`): sämtlich `OK` vor dem `600 s`-Zeitlimit (parallel zu Rang 8).
- Schritte 5–6 im selben Ausgabeverzeichnis (`/tmp/tmp.nGS2Pnvltn`): Rückgabecode `0`, `~8m20s` (`ALL STEPS 5-6 PASSED`: Brent-Test mit Slot für `(9,0,3,I,13)` und `(10,0,2,I,13)` identisch zu `ref/`, keine überlebende Instanz, verfälschtes Ziel `3` statt `7`: `26` Funde, `remainder register` identisch, verfälschte Referenz erkannt).

**Präzisierung (Abgrenzung):** **[Ü]** Gegenstand ist hier der Register-Abgleich (plus der Lauf des Prüferordners). Die Beweise von `Lemma P`, `Lemma F (i)`, `Lemma Z₂`, die Vollständigkeit von `fall2.py` sowie das Vorregister `ORA` (`opus-14-3-h6-r-alpha/ref/register.txt`) wurden in dieser Lesung nicht inhaltlich neu hergeleitet. Für `E52` (und darüber `B40`) gehen allerdings nur die `13` unverändert aus `ORA` übernommenen offenen `(k = 1, r = 2)`-Zeilen ein.

**Blätter (Rang 10):** `B40`: **nicht** frei von ungelesenen Teilen (`E11` FA, `E51` `FULL=1` und `E9` bleiben offen).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[V] Kleines Zusatzlemma für `LÜ` in Lean.** Die in §1.1 (a) nachvollzogene Eigenschaft, dass eine gelöschte unsichtbare `φ_j`-Koordinate im Rang-eins-Fall (`mode = 31`) in allen sieben Formen durch eine reine `p`-Verschiebung in `W₀` kompensiert wird, lässt sich vermutlich als kurzes eigenständiges Lemma vor `rowdata()` formulieren, sodass man die `φ_i`-Spalten im Quotiententest nicht stillschweigend weglassen muss.
2. **[V] Einzeilige Errata bei `E45` und `AG-E`.** Der Tippfehler `18` statt `15` in `opus-14-3-h6-nichtbinaer.md` §3.1 Z. 51 und die daraus entstandene ungenaue Klammerbemerkung in `antigravity-14-3-h6-einbettung.md` Z. 66 (`3` statt `6` ausgeschlossene Tripel) betreffen vermutlich nur den Prosatext; alle Programme und Register (`sol.py`, `kmc.txt`, `uc1.txt`, `AG-E`) scheinen unverändert auf den korrekten `15` Tripeln zu laufen.
3. **[V] Beschleunigung für `E51` `FULL=1`.** Die `570 807` Überlebenden der `In`-Projektion (`~4,9 %` der Instanzen) und die `6 091 232` Flachverbandtests dürften den Hauptteil der `10,8` Kernstunden ausmachen. Eine Übersetzung mit `-O3` oder eine Aufteilung der `62` Blöcke auf eine stärkere Recheninstanz (bzw. ein zweites getrenntes `FULL=1`-Zertifikat für die `570 807` Überlebenden nach Vorfilterung) könnte den Lauf vermutlich deutlich unter `30` Minuten auf einem Mehrkernrechner drücken.

---

## Offenlegung und Verbrauch

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Gelesen: der Auftrag; `erkundung/weg-siebzig.md` ganz; `chatgpt-f2-14-8-luecke.md` ganz sowie alle relevanten Quelltexte in `chatgpt-f2-14-8-luecke/` (`base.hpp`, `fullgen.py`, `full.cpp`, `key.cpp`, `sat8.py`, `mu.py`, `phi.py`, `phitest.cpp`, `normalcheck.py`, `refine.py`, `witness.py`, `counter.py`, `h6ypure.cpp`, `field.py`, `run.sh`); `opus-gegenlesung-14-8-luecke.md` ganz; `opus-14-3-h6-u-null-rest.md` ganz sowie `README.md`, `run.sh`, `src/brent1.cpp`, `src/stage_bc1.py`, `src/zpre_ref.py`, `src/rows_u0.py`, `src/summary1.py`, `src/refcheck.py` und `ref/e1.summary.txt`, `ref/e1.sample.summary.txt`, `ref/stage_bc1.txt`, `ref/zpre.txt`; `opus-14-3-h6-saettigt.md` §§4.1–4.4; `opus-14-3-h6-nichtbinaer.md` ganz sowie `README.md`, `run.sh`, `src/sol.py`, `src/masks.py`, `src/kmc.py`, `src/uc1.py`, `src/kmcrun.py`, `src/uc1run.py`; `opus-14-3-h6-theta-zwei/src/gen.py`; `antigravity-14-3-h6-einbettung.md` (Auszüge zu `ktype` und Z. 66); `opus-14-3-h6-fall-zwei.md` ganz sowie `README.md`, `run.sh`, `src/register.py`, `ref/register.txt`, `ref/fall2_*.err`; `opus-14-3-h6-r-alpha/ref/register.txt` (Auszug `(1,2)` und Summen); `opus-14-3-h6-codewort-inzidenz.md` ganz; `antigravity-gegenlesung-opus-eingaenge-siebzig.md` (Auszüge zu `register.txt`).
- Mir wurden keine fremden Prüfurteile zu diesen vier Gegenständen außerhalb der genannten Repo-Dateien eingeblendet.
- Nur die Zieldatei `erkundung/char2-allgemein/antigravity-gegenlesung-weg-siebzig-b.md` wird im Repo angelegt. Keine Änderung an `stand.yml`, `STATUS.md` oder anderen Dateien.
