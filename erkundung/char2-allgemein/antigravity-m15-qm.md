Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15, Schlüsselregister und erste Filter für die Qm-Zeilen

Auftrag: [auftrag-antigravity-m15-qm.md](auftrag-antigravity-m15-qm.md). Basisstand: `main` bei `ca2e026` (Merge #2137). Programme, Register und Referenz: [antigravity-m15-qm/](antigravity-m15-qm/).

**Kennzeichnung:** *hergeleitet* (hier selbst hergeleitet), *nachgerechnet* (durch Programme in [antigravity-m15-qm/](antigravity-m15-qm/) bestätigt), *übernommen* (aus dem genannten Bericht ohne Neubegründung), *vermutet*. Als Statuswörter werden ausschließlich `vermutet`, `behauptet`, `geprüft`, `widerlegt`, `aufgegeben` verwendet; kein Satz dieses Berichts trägt einen Status.

**Eingänge und Grenzen:** (IH₁₅) sowie die zitierten Berichte zu m = 15 und 14.3. `R₂(15)` ist kein Eingang. Keine Subagenten, keine Fremdmodelle, keine Lean-Läufe. Außer diesem Bericht und dem Ordner [antigravity-m15-qm/](antigravity-m15-qm/) wurden keine Dateien geändert. Alle Schlüsse auf Basis nicht gegengelesener Vorberichte (`chatgpt-m15-theta.md`, `opus-m15-f2-lage.md`, `opus-14-3-h6-nichtbinaer.md`, `antigravity-m15-lagebild.md`, sowie die dort jeweils nur übernommenen Eingänge `theta-vier`, `Satz D`) sind ausdrücklich als solche markiert.

---

## 0. Ergebnisse in Kürze

| Ergebnis | Art | Geltungsbereich |
|---|---|---|
| Vollständiges Zeilen- und Voraussetzungsregister für alle **18 Qm-Zeilen** (`15.9`: 2, `15.10`: 16), inkl. aller 70 `(P_b, T_b, S_b)`-Blockzerlegungen, Syzygienschranken und `Lemma S`-/`Satz D`-Prüfung | hergeleitet, nachgerechnet | `k_H = 15`, `ℓ₀ ≥ 1`, `D ≥ 2`; §1–§2 |
| **Neues Register für den linearen Sechserraum** (`c = 4, h = 6, K₀ = 0, dim K₁ = 1, k_H = 15`): alle `1395` `Q`-Räume (`11` exakte `GL₃ × GL₂`-Bahnen), alle `573 163` Tafeln (`5301` mit `B* ≥ 25`), `GL₂(F₂)`-Invarianz auf Bahn 0 kontrolliert | hergeleitet, nachgerechnet | alle **sechs** `15.10, D = 2`-Zeilen (`nr 26, 28, 30, 34, 36, 38`); §3 |
| **Starke Verkleinerung des Zweigs `h = 6, c = 4` in allen sechs `15.10, D = 2`-Zeilen:** `u = 1, ℓ₀ = 1`: `nr 38 (B = 27)` `151 → 5` Tafeln (`21` `(T, n, u₀, u₁)`-Paare), `nr 36 (B = 26)` `914 → 17` Tafeln, `nr 34 (B = 25)` `5301 → 127` Tafeln. `u = 0, ℓ₀ = 2`: `nr 30` `151 → 82`, `nr 28` `914 → 114`, `nr 26` `5301 → 404`. Über alle `3015` `univ45`-Tafeln gilt `om0 = 0` und `pure45 = 0` | hergeleitet, nachgerechnet | §3.2; unabhängig in Python gegengecheckt (`qm_verify.py`) |
| **Weitere Verkleinerung von `nr 38 (1,2,0), h = 6, c = 4`** durch `Satz R / R4` mit exakter `Γ`-Bedingung `O₀^Γ = ker(r | O₀)`: von `21` `(T, n, u₀, u₁)`-Paaren fallen **6 unbedingt** (beide Blocktypen `(27,0,1)` und `(26,1,0)`, Summe `44 < 45`) und **9 im Einzelblock-Zweig `(27,0,1)`** (Summe `43` oder `44 < 45`). Alle 5 überlebenden Tafeln enthalten `G₄ = e₀ ⊗ φ₄` (Rang-1-Transporter) | hergeleitet, nachgerechnet | `nr 38 (1,2,0)`, `h = 6, c = 4`; §3.3 |
| **Vollständiges Register konstanter binärer Quadrikstifte `(Q₀, Q₁)`** für `B* ≥ 27` (`174` Bahnen, ohne Einschränkung `4 ∈ t`): `B* = 28`: `105 → 78` (Polarrang 3) → `73` (Normalenrang 15); `B* = 27`: `3257 → 3006 → 2916`; keine rein-diagonale Kombination (`square`) überlebt | hergeleitet, nachgerechnet | `h = 5, c = 5` bei `nr 30 (0,2,0)` und `nr 4 (0,1,1)`; §4 |
| **Unabhängige Prüfung von `Satz D` für `m = 15`** mit gemeinsamem `η_i` (`Q_τ(η_i)`): `0012345 → max 6`, `00112345 → max 7` (gleich wie im allgemeinen Fall; Gegenprobe ohne Gruppengleichungen gibt `7`). Exakter Unterschied zu `Qp (ε = 0)`: bei `ℓ₀ ≥ 1` liegen die Endpunkte in `P`, nicht notwendig in `P₀`, mit `s_P = dim(P/P₀) ∈ [ℓ₀, 2ℓ₀]` | hergeleitet, nachgerechnet | §2.2 |

**Keine der 18 Zeilen ist als Ganzes ausgeschlossen.** Sechs `15.10, D = 2`-Zeilen sind im beweglichen Sechserzweig (`h = 6, c = 4`) stark verkleinert (besonders `nr 38`: `5` Tafeln / `12` bzw. `15` Paare); die übrigen 12 Zeilen (`15.9`: 2, `15.10, D ≥ 3`: 10) sind im Voraussetzungs- und Parameterregister erfasst, ohne geschlossenes Mehrkanal-`K₁`-Register.

---

## 1. Vorbild, Aufbau des Schlüsselregisters und alle 18 Qm-Zeilen

### 1.1 Strukturunterschied zu 14.3 und Aufbauprinzip (hergeleitet, übernommen)

Im Vorbild `opus-14-3-h6-nichtbinaer.md` §3 (nicht gg) und `chatgpt-14-3-h5.md` §§5–6 arbeiten `KMC`, `UC1`, `S*`, Slotcode und Farbpreis im `n = 4`-Rahmen (`m = 14, β = 24, D = V/B, 3` feste Farben, `ℰ: X → A_F ⊗ M`, `w_c(d)` im skalaren Keilraum). In der Klasse `{15.9, 15.10}` gilt dagegen (`chatgpt-m15-theta.md` §0, §1.2, §2.2, §5.1, nicht gg):

- `m = 15, r = 74, k = 1, n = 5, g = s = 0, h* = 1, d + e = 2` (`15.9`: `d = 1, e = 1`; `15.10`: `d = 2, e = 0`).
- `A = F₂³, X = F₂¹⁵, E = A ⊗ X` (`dim = 45`), `S = K′` (`dim = 29`), `dim C = 45 + d`, `k_H = 15`, `L = dim HP₂ = 29`.
- Eindeutige primitive `H`-Quadrik `Q ∈ H ⊗ P₂` vom Polarrang 3.
- `D = d_Ω + q = dim ℒ`, `u = dim U`, `ℓ₀ = D − u ≥ 1`, `|Ω| = 16 + u + D`, `dim W_Ω = 16 + D`, `y = 58 − u − D`, `dim C_Y = 29 + d − u − d_Ω`.
- `Y`-Blockzerlegung (D₄-Köcher, `gegenlesung-paarzahl.md` §4, gg; `theta` §5.1, nicht gg): `P_b` Graphpaare, `T_b` Dreier, `S_b` Einzelblöcke mit `P_b + T_b = B = 29 − d − q` und `T_b + S_b = ε = 2d − u − d_Ω + q`.

**Hergeleitete Bilanzidentitäten (nachgerechnet in `qm_audit.py`):**
- `dim P₀ = dim(Ziel ∩ Y-Spann) = 29 − D` (`P₀ = {w ∈ A ⊗ X : τ(w) ∈ Y-Spann}`).
- `dim E_Y = dim(K|_Y) = 29 − u = y − dim P₀`.
- `dim C_Y − dim E_Y = dim P₀ − B = d − d_Ω ∈ {0, 1, 2}`: genau die Zahl unabhängiger Relationen zwischen den `Y`-Blöcken in `E_Y` (direkt in `E_Y` genau dann, wenn `d = d_Ω`, das gilt bei **11** der 18 Zeilen).
- **Verallgemeinerung von `Lemma P` auf `ℓ₀ ≥ 1` (hergeleitet):** Mit `𝒵 = P^⊥` (`F₂`) und `𝒵_v = {Φ ∈ 𝔅 ⊗ F : Φ(p_t, ρ_t(v)) = 0 ∀ t ∈ Y}` gilt `𝒵 ⊗ F ⊆ 𝒵_v`, `dim_F 𝒵_v = 45 − (29 − u) = 16 + u` und `𝒵_v / (𝒵 ⊗ F) ↪ 𝔤 ⊗ F` (`dim 𝔤 = ℓ₀`). Daraus folgt
  `dim P₀ = 29 − u − ℓ₀ ≤ 29 − u ≤ dim P ≤ 29 − u + ℓ₀`,
  also `s_P := dim(P / P₀) ∈ [ℓ₀, 2ℓ₀]`. Insbesondere ist **`P ≠ P₀`** in allen 18 Qm-Zeilen.

Das Schlüsselregister für die Qm-Zeilen ersetzt daher die `14.3`-Labelmasken durch vier koordinierte Ebenen:
1. **Zeilen- und Blockregister** (`src/qm_audit.py`): alle 18 Zeilen mit `(P_b, T_b, S_b)` (70 Tripel), Syzygienschranken `(K₀, K₁, h, c)` und Voraussetzungsflags.
2. **Relationentafel `𝒯 ⊂ A* ⊗ V`** (`dim 𝒯 = 3, m′ = 15, det M(v) ≢ 0`) und **`B*`** für den beweglichen Sechserraum (`c = 4, h = 6, K₀ = 0, dim K₁ = 1`; `src/qm_linear6.cpp`), analog zu `theta-vier` §1.
3. **Merkmalsraum auf `Ω` und `Y`**: `(n, u₀, u₁)` bei `u = 1, ℓ₀ = 1` bzw. Ebene `a ∈ A* \ {0}` bei `u = 0, ℓ₀ ≥ 1` (§3.1) und `Γ`-Unterraum `O₀^Γ` (§3.3).
4. **Konstante Quadrikstift-Masken `(Q₀, Q₁)`** für `u = 0, h = 5, c = 5` (`src/qm_const_pencil.py`, §4).

### 1.2 Die 18 Qm-Zeilen (sortiert nach `ε`, dann `ℓ₀, D, u`; nachgerechnet)

Quelle der Grundzeilen: `chatgpt-m15-theta/rows.json` (nicht gg). Alle abgeleiteten Werte (`D, ℓ₀, B, ε, y, |Ω|, dim P₀, dim E_Y, d − d_Ω, K₀, K₁, h, c`) werden von `src/qm_audit.py` nachgerechnet.

| Nr. | Profil | `(u, d_Ω, q)` | `D, ℓ₀` | `B, ε` | `y, \|Ω\|` | `dim P₀ / E_Y` | `d − d_Ω` | `K₀≤, K₁≤, h≤, c≥` | `W_{P₀}` | `s_P` | Blocktypen |
|---:|---|---|---|---:|---:|---|---:|---|---|---|---:|
| 7 | `15.9` | `(1,1,1)` | `2, 1` | `27, 1` | `55, 19` | `27 / 28` | 0 | `1, 3, 8, 2` | `= 15` | `[1,2]` | 2 |
| 38 | `15.10` | `(1,2,0)` | `2, 1` | `27, 1` | `55, 19` | `27 / 28` | 0 | `0, 1, 6, 4` | `= 15` | `[1,2]` | 2 |
| 45 | `15.10` | `(2,2,1)` | `3, 1` | `26, 1` | `53, 21` | `26 / 27` | 0 | `1, 4, 9, 1` | `≥ 14` | `[1,2]` | 2 |
| 49 | `15.10` | `(3,2,2)` | `4, 1` | `25, 1` | `51, 23` | `25 / 26` | 0 | `3, 7, 12, 0` | `≥ 14` | `[1,2]` | 2 |
| 4 | `15.9` | `(0,1,1)` | `2, 2` | `27, 2` | `56, 18` | `27 / 29` | 0 | `0, 2, 7, 3` | `= 15` | `[2,4]` | 3 |
| 30 | `15.10` | `(0,2,0)` | `2, 2` | `27, 2` | `56, 18` | `27 / 29` | 0 | `0, 1, 6, 4` | `= 15` | `[2,4]` | 3 |
| 39 | `15.10` | `(1,2,1)` | `3, 2` | `26, 2` | `54, 20` | `26 / 28` | 0 | `0, 3, 8, 2` | `≥ 14` | `[2,4]` | 3 |
| 46 | `15.10` | `(2,2,2)` | `4, 2` | `25, 2` | `52, 22` | `25 / 27` | 0 | `1, 5, 10, 0` | `≥ 14` | `[2,4]` | 3 |
| 36 | `15.10` | `(1,1,1)` | `2, 1` | `26, 3` | `55, 19` | `27 / 28` | 1 | `0, 1, 6, 4` | `= 15` | `[1,2]` | 4 |
| 43 | `15.10` | `(2,1,2)` | `3, 1` | `25, 3` | `53, 21` | `26 / 27` | 1 | `1, 4, 9, 1` | `≥ 14` | `[1,2]` | 4 |
| 31 | `15.10` | `(0,2,1)` | `3, 3` | `26, 3` | `55, 19` | `26 / 29` | 0 | `0, 3, 8, 2` | `≥ 14` | `[3,6]` | 4 |
| 40 | `15.10` | `(1,2,2)` | `4, 3` | `25, 3` | `53, 21` | `25 / 28` | 0 | `0, 4, 9, 1` | `≥ 14` | `[3,6]` | 4 |
| 28 | `15.10` | `(0,1,1)` | `2, 2` | `26, 4` | `56, 18` | `27 / 29` | 1 | `0, 1, 6, 4` | `= 15` | `[2,4]` | 5 |
| 37 | `15.10` | `(1,1,2)` | `3, 2` | `25, 4` | `54, 20` | `26 / 28` | 1 | `0, 3, 8, 2` | `≥ 14` | `[2,4]` | 5 |
| 32 | `15.10` | `(0,2,2)` | `4, 4` | `25, 4` | `54, 20` | `25 / 29` | 0 | `0, 4, 9, 1` | `≥ 14` | `[4,8]` | 5 |
| 34 | `15.10` | `(1,0,2)` | `2, 1` | `25, 5` | `55, 19` | `27 / 28` | 2 | `0, 1, 6, 4` | `= 15` | `[1,2]` | 6 |
| 29 | `15.10` | `(0,1,2)` | `3, 3` | `25, 5` | `55, 19` | `26 / 29` | 1 | `0, 3, 8, 2` | `≥ 14` | `[3,6]` | 6 |
| 26 | `15.10` | `(0,0,2)` | `2, 2` | `25, 6` | `56, 18` | `27 / 29` | 2 | `0, 1, 6, 4` | `= 15` | `[2,4]` | 7 |

---

## 2. Prüfung der Werkzeug-Voraussetzungen auf allen 18 Qm-Zeilen

### 2.1 Voraussetzungsmatrix (hergeleitet, übernommen, nachgerechnet)

| Voraussetzung / Werkzeug | Befund auf den 18 Qm-Zeilen | Quelle (gg?) |
|---|---|---|
| **`f₁ ≤ 1`** | **Gilt unbedingt** in allen 18 Zeilen (ohne `R₂(14) = 70` und ohne `14.8`), da `k_H = 15 > 14`. | `opus-m15-f2-lage.md` §4 (nicht gg) |
| **`W_{P₀} = X` (`dim = 15`)** | Aus `Lemma S` mit `(IH₁₅)` (`R₂(1) = 6, R₂(2) = 11`) folgt `f₁₃ = 24`, `f₁₄ = 26`. Auf allen **8 Zeilen mit `D = 2`** gilt `dim P₀ = 27 > 26 = f₁₄`, also **`W_{P₀} = X`**. Auf den 10 Zeilen mit `D ∈ {3, 4}` gilt `dim P₀ ∈ {25, 26} > 24`, also nur `dim W_{P₀} ≥ 14`. | hergeleitet, nachgerechnet (`qm_audit.py`) |
| **`P1`, `P2`, Punktdirektheit** | Nicht direkt erfüllt: in `15.9/15.10` fehlt ein festes Drei-Farben-Breitenbudget mit `β_c − w_c ≤ 1` (`opus-gegenlesung-h5-kette.md` (a), gg); außerdem gilt stets `ε ≥ 1` (Dreier oder Einzelblöcke auf `Y`), und in 7 Zeilen ist `d − d_Ω ≥ 1`. | hergeleitet, übernommen |
| **`Satz D` mit `β − m` statt `10`** | Die kombinatorische Kreuzrang-Aussage (Mindestgewicht ≥ 9) gilt auch für das `m = 15`-Muster `Q_τ(η)` (§2.2). Griesmer liefert `κ₀ ≤ 11, 12, 14` für `δ = B − 15 = 10, 11, 12`. **Aber:** Wegen `ℓ₀ ≥ 1` gilt `P ≠ P₀`, die Endpunkte liegen nur in `P`, nicht notwendig in `P₀`. `K4` (`w ∉ P₀`) sichert Mindestgewicht ≥ 9 nur auf dem Untercode `R_in′ = ker(R_in → P/P₀)` der Kodimension `≤ s_P ∈ [ℓ₀, 2ℓ₀]`. | hergeleitet, nachgerechnet (§2.2) |
| **`KMC` / `UC1`** (`14.3` H5NB/H6NB) | **Nicht direkt ausführbar:** setzt die `n = 4`-Keilzerlegung `ℰ(x) = p ⊗ ν_b + ε₀ N_b` und `β_c`-Labeltypen voraus (`opus-gegenlesung-h5-kette.md` (a), gg). An ihre Stelle tritt in den sechs `15.10, D = 2`-Zeilen der **`K₁`-Merkmalsfilter** (§3.1). | hergeleitet |
| **Normalenpreis / `KS` / `Satz R`** (`m = 15`) | Im Zweig `h = 6, c = 4, K₀ = 0, dim K₁ = 1` **übertragbar und scharf** (liefert `u = 0`: 7 Ebenen; `u = 1`: 112 Tripel `(n, u₀, u₁)`; `nr 38`: `O₀^Γ` + `Satz R / R4` mit `+1` bzw. `+2`). Im Zweig `h = 5, c = 5` bei `u = 0` greift der Quadrikstift `Q₀ + z Q₁` mit Normalenrang 15 (§4). | hergeleitet, nachgerechnet (§3–§4) |
| **`S*`, Slotcode, Farbpreis** (`14.3` H5C/D) | **Nicht direkt anwendbar** in Qm: setzt `P1`, `P2`, `P = P₀`, `W = X` und ungestörte `K4`-Sättigung (`ker T` dim ≤ 1) voraus (`opus-gegenlesung-h5-kette.md` (c)–(d), gg). Bei `B = 27` (`δ = 12`) erlaubt Griesmer ohnehin `κ₀ ≤ 14` (Code-Dimension bis 2), und die `s_P`-Relaxation aus `ℓ₀ ≥ 1` hebt die mögliche Relationsdimension weiter an. | hergeleitet |
| **`B″`, `Lemma R`** (`14.3` H6) | **Nicht anwendbar:** spezifisch für den binären `n = 4`-Zweig (`M = F₂⁴`, `dim K = 2`, `dim D_c ≤ 14`, `Σ U_c = S ⊗ M`). | übernommen |

### 2.2 Unabhängige Prüfung von `Satz D` für `m = 15` (nachgerechnet, `src/qm_satz_d_check.py`)

Für inaktive `Ω`-Stellen `Q_τ(η_i) = (a_{i,0}, a_{i,1}; a_{i,1} ⊗ η_i, a_{i,0} ⊗ η_i)` sind die drei Farb-Endpunkte `p_{i,c}² ⊗ η_i` (mit gemeinsamem `η_i` in allen drei Farben `v ∈ {(1,0), (0,1), (1,1)}`) und der Kreuztensor `(a_{i,0} ⊗ a_{i,1}) ⊗ η_i`. Nachgerechnet (`qm_satz_d_check.py`, kombinierte Pivotbasis für Endpunkte und Kreuztensoren):

- `0012345` (`m = 7`, 6 Orientierungen ohne Einzelgruppe): `max_cross_gen = 6`, **`max_cross_eta = 6`** (`< 7`).
- `00112345` (`m = 8`, 12 Orientierungen): `max_cross_gen = 7`, **`max_cross_eta = 7`** (`< 8`).
- **Gegenprobe (`--no-group-eqs`, Exit 7):** Ohne die Punkt-Farb-Gruppengleichungen steigen beide Werte auf `0012345` auf `7`.

**Beobachtung (hergeleitet):** In einer früheren Entwurfsfassung von `qm_satz_d_check.py` stand eine getrennte Reduktion modulo Endpunktbasis ohne vollständige kombinierte Pivotbasis, was fälschlich `7` statt `6` lieferte (analog zu `V-QM-q-merkmal-m15.md` §5). Nach Umstellung auf eine gemeinsame Pivotbasis stimmen alle Werte exakt mit `chatgpt-14-3-h5.md` §3 überein.

**Griesmer-Werte (`qm_audit.py`):** `δ = 10 ⇒ κ₀ ≤ 11` (`g(2,9) = 14 > 12`); `δ = 11 ⇒ κ₀ ≤ 12` (`g(2,9) = 14 > 13`); `δ = 12 ⇒ κ₀ ≤ 14` (`g(3,9) = 17 > 15`).

---

## 3. Vollständiges Register für `c = 4, h = 6, K₀ = 0, dim K₁ = 1, k_H = 15` (die sechs `15.10, D = 2`-Zeilen)

In den sechs `15.10`-Zeilen mit `D = 2` (`nr 26, 28, 30, 34, 36, 38`) ist der kubische Modul `M = P⁵ / ⟨Q⟩` torsionsfrei (`chatgpt-m15-theta.md` §1.2, nicht gg). Aus `u ≤ 1` und `D = 2` folgt `j(U) = 0 ⇒ K₀ = 0` und `j(ℒ) ≤ 1 ⇒ dim K₁ ≤ 1`. Daher gibt es genau **zwei Fälle**:
- **`h = 5, c = 5`** (`H` konstant, `K₁ = 0`): für `u = 0` siehe §4; für `u = 1` siehe §5.
- **`h = 6, c = 4`** (`K₀ = 0, dim K₁ = 1`): `V = H₀ ⊕ ⟨G₄, G₅⟩`, `W_{G_i} = 0` (`i = 0..3`), `W_{G₄}(z) = z₁ T(z)`, `W_{G₅}(z) = z₀ T(z)` mit einem binären Erzeuger `T(z) ∈ K³ ⊗ P₁(z)`.

### 3.1 Herleitung der Filter und von `B* ≥ B` (hergeleitet)

1. **`m′ = 15`, `dim 𝒯 = 3`, `det M(v) ≢ 0`.** Wie in `chatgpt-m15-theta-vier.md` §1.1 (übernommen in `opus-gegenlesung-m15-qp.md` §0.3, nicht selbst gg), mit linearer Familie `(p₄, p₅) = (z₁, z₀)`. Da `GL₂(F₂)` auf den geordneten Basen von `P₁(z)` transitiv wirkt und alle 63 linken Faktoren `A_t` festlässt, genügt `(p₄, p₅) = (z₁, z₀)` auf den 11 `GL₃ × GL₂`-Bahnen der 1395 `Q`-Räume. (Geprüft auf Bahn 0, alle 9 Tafeln mit `B* ≥ 27`, alle 6 geordneten Basen: `GL2_CHECK orbit0 checked=9 OK`.)
2. **Gleichungen auf `Ω` und `Y`.** Auf `Ω` gilt `T_t(z) = (ξ_{t,0} z₀ + ξ_{t,1} z₁) N_t` (`ξ_t ∈ F₂²`). Auf `Y` (`ℓ_t(z) = κ_t(z) p_t`) gilt `T_t(z) = κ_t(z) g_t` mit `g_t ∈ p_t^⊥ ⊂ A`.
3. **`B* ≥ B` gilt auch bei `g_t ≠ 0` auf Dreiern/Einzelblöcken (hergeleitet):**
   - Auf jedem Graphpaar `{t, t′}` (`κ_t ≠ κ_{t′}`) erzwingt die Gleichheit aller `K`-Werte `κ_t g_t = κ_{t′} g_{t′}`, also `g_t = g_{t′} = 0` und somit `p² ⊗ ξ ∈ B*`.
   - Auf jedem Dreier `{t₀, t₁, t₂}` am Punkt `p` mit `κ₀ ρ₀ + κ₁ ρ₁ + κ₂ ρ₂ = 0` (also `a₀ + a₁ = b₀ + b₁`) liefern `p × G₄(a_s) = g_s, p × G₄(b_s) = 0` und `p × G₅(a_s) = 0, p × G₅(b_s) = g_s` zusammen `g₀ = g₁ = g₂ = g` und damit `p × G₄(a₀ + a₁) = g + g = 0` sowie `p × G₅(a₀ + a₁) = p × G₅(b₀ + b₁) = g + g = 0`. Die reine `τ`-Richtung `p² ⊗ (a₀ + a₁)` des Dreiers liegt also **trotz `g ≠ 0` in `B*`**.
   - Folglich gilt **`B* ≥ B = P_b + T_b`** in allen sechs Zeilen (`nr 30, 38`: `≥ 27`; `nr 28, 36`: `≥ 26`; `nr 26, 34`: `≥ 25`).
4. **Exakter `K₁`-Filter bei `u = 0, ℓ₀ ≥ 1` (`nr 26, 28, 30`):** Da `U_r = 0`, liegen die drei Koordinaten von `g_Y` in `𝔤` (`dim 𝔤 = ℓ₀ ≤ 2`). Der Spann `M_Y = span{g_t : t ∈ Y} ⊂ A` hat also Dimension `≤ 2`. Es existiert eine von null verschiedene Linearform `a ∈ M_Y^⊥ ⊂ A*` (7 Möglichkeiten) mit **`a · g_t = 0` auf `Y`** und **`a · ξ_{t,0} N_t = a · ξ_{t,1} N_t = 0` auf `Ω`** (d. h. `ξ_t ≠ 0 ⇒ N_t ∈ a^⊥`).
5. **Exakter `K₁`-Filter bei `u = 1, ℓ₀ = 1` (`nr 34, 36, 38`):** Hier ist `dim 𝔤 = 1`, `𝔤 = ⟨γ⟩`, also **`g_t = γ_t n`** mit **einem** festen `0 ≠ n ∈ A` (`n ≠ 0`, sonst `T|_Y = 0 ⇒ T ∈ K₀ = 0`). Wegen `p_t · g_t = 0` folgt **`γ_t = 1 ⇒ p_t ∈ n^⊥`** auf `Y`. Mit `U_r = ⟨r⟩` und Lifts `R₀, R₁ ∈ K` von `κ₀ γ, κ₁ γ` gilt `T_0 = n ⊗ R₀ + u₀ ⊗ r`, `T_1 = n ⊗ R₁ + u₁ ⊗ r` für feste `u₀, u₁ ∈ A / ⟨n⟩` (`7 × 16 = 112` Tripel `(n, u₀, u₁)`). Auf `Ω` gilt dann: es gibt `r_t ∈ {0, 1}` mit **`ξ_{t,0} N_t ≡ r_t u₀ (mod n)`** und **`ξ_{t,1} N_t ≡ r_t u₁ (mod n)`**.

### 3.2 Rechnung und unabhängige Gegenkontrolle (nachgerechnet, `src/qm_linear6.cpp`, `src/qm_verify.py`)

Das C++17-Programm `qm_linear6.cpp` zählt alle `1395` `Q`-Räume (`11` Bahnen, volle Bahnüberdeckung geprüft) und alle `573 163` Tafeln `𝒯` (`573 162` injektiv, `5301` mit `B* ≥ 25`) vollständig auf (Laufzeit `3,9 s` für `B* ≥ 25`):

- **Histogramm `B* ≥ 25`:** `B` (`B* ≥ 25`): `25:4336, 26:814, 27:121, 28:30` (Summe `5301`).
- **Nach `det M(v) ≢ 0`:** `25:3669, 26:721, 27:111, 28:29` (Summe `4530`).
- **Nach universellem 45/45-Zielspann:** `25:2377, 26:523, 27:86, 28:29` (Summe `3015`). Histogramm: `37:56, 38:42, 39:9, 40:1, 41:449, 42:259, 43:355, 44:344, 45:3015`.
- **Diagnostik:** Über alle `3015` Modelle gilt **`pure45 = 0`** (`T = 0` überall unmöglich) und **`om0 = 0`** (`ξ = 0` auf `Ω` unmöglich, auch bei freiem `g_t` auf `Y`).
- **Nach `u = 0`-Ebenenfilter (`7` Ebenen):** `25:290, 26:32, 27:53, 28:29` (Summe `404`; davon `266` mit `kosz > 0`).
- **Nach `u = 1, ℓ₀ = 1`-Filter (`112` Tripel):** `25:110, 26:12, 27:4, 28:1` (Summe `127`).

| Zeile | `(u, d_Ω, q)` | `B, ε` | `B* ≥ B` | `det ≠ 0` | `univ 45` | **Überlebende `h = 6, c = 4`** |
|---|---|---:|---:|---:|---:|---:|
| `nr 38` | `(1, 2, 0)` | `27, 1` | 151 | 140 | 115 | **5** (`28:1, 27:4`; 21 `(T, n, u₀, u₁)`-Paare) |
| `nr 36` | `(1, 1, 1)` | `26, 3` | 914 | 861 | 638 | **17** (`28:1, 27:4, 26:12`) |
| `nr 34` | `(1, 0, 2)` | `25, 5` | 5301 | 4530 | 3015 | **127** (`28:1, 27:4, 26:12, 25:110`) |
| `nr 30` | `(0, 2, 0)` | `27, 2` | 151 | 140 | 115 | **82** (`28:29, 27:53`) |
| `nr 28` | `(0, 1, 1)` | `26, 4` | 914 | 861 | 638 | **114** (`28:29, 27:53, 26:32`) |
| `nr 26` | `(0, 0, 2)` | `25, 6` | 5301 | 4530 | 3015 | **404** (`28:29, 27:53, 26:32, 25:290`) |

**Unabhängige Gegenkontrolle (`src/qm_verify.py`, kein gemeinsamer Code mit C++, `0,85 s`):**
- Positivprobe `ξ = 0`-Kernformel: Auf allen 42 `Ω`-Typen aller 5 überlebenden `nr 38`-Tafeln stimmt der `ξ = 0`-Kern exakt mit `{(a₁ ⊗ η, a₀ ⊗ η) : η ∈ L_{a₀} ∩ L_{a₁}}` überein (`XI0_FORMULA_OK tables=5`).
- Alle 5 `u = 1, B* ≥ 27`-Überlebenden reproduzieren exakt ihre Paarzahlen (`3, 4, 4, 4, 6`); alle 5 geprüften abgelehnten `B* = 27`-Stichproben haben `u1_ok = 0`.
- `u = 0`-Ebenenfilter stimmt auf Positiv- und Negativzeuge exakt überein (`pass_mask = 64, fail_mask = 0`).

**Gegenproben (C++ `mode 1, 2, 3` bei `minB = 27` und Python `--false-u1-relax`):**
- `mode 1` (ohne `det M(v) ≢ 0`): `det` steigt `140 → 151`, `univ45` bleibt `115` (alle 11 `det ≡ 0`-Tafeln fallen schon an `univ45`).
- `mode 2` (ohne `J₂`-Tausch in `ρ`): `univ45` fällt `115 → 0`, `u0 = u1 = 0`.
- `mode 3` (ohne `Y`-Bedingung `g_t ∈ {0, n}` im `u = 1`-Test): `u1` springt **`5 → 82`** (identisch mit `u0`!). Der Schärfengewinn von `82` auf `5` stammt also vollständig aus der Kopplung von `T|_Y = κ_t g_t` an den einen `𝔤`-Normalenvektor `n`.
- Python `--false-u1-relax` (Exit 7): 4 der 5 abgelehnten Stichproben springen von `0` auf `6`.

### 3.3 `nr 38 (1,2,0), h = 6, c = 4`: `Satz R / R4` mit exakter `Γ`-Bedingung (hergeleitet, nachgerechnet)

Alle 5 überlebenden Tafeln von `nr 38` liegen in Bahn `qi = 3` und haben `T[1] = 1024 = e₁* ⊗ G₄`, `T[2] = 65536 = e₂* ⊗ G₄`, also **`G₄ = e₀ ⊗ φ₄`** (Rang-1-Transporter):
- `B* = 28`: `T = (32, 1024, 65536)` (`3` Paare: `(2,4,4), (4,2,2), (6,2,2)`).
- `B* = 27`: `T = (96, 1024, 65536)` (`4` Paare), `(4192, 1024, 65536)` (`4`), `(4128, 1024, 65536)` (`4`), `(8288, 1024, 65536)` (`6`).

In allen 21 Paaren gilt `n ∈ {2, 4, 6}` (weil `T(z)_0 ≡ 0`), `u₀ ≠ 0 (mod n)` und `u₁ ∈ {0, u₀} (mod n)`. Wegen `u₀ ≠ 0 (mod n)` ist `r_t` auf dem zulässigen `Ω`-Raum `O₀` eine eindeutige Linearform (im Skript per Assertion geprüft), sodass der exakte `Γ`-Unterraum **`O₀^Γ = ker(r | O₀)`** Kodimension 1 in `O₀` hat.

Für `nr 38` (`y = 55, dim P₀ = 27, dim E_Y = 28, ε = 1`) gilt mit `Y_max = Y_{g=0} + Y_{g=n}`, `Dmax = dim(τ⁻¹(Ziel ∩ Y_max) + τ⁻¹(Ziel ∩ O₀^Γ))` und `S₀ = dim Σ(ε(O₀^Γ) ∩ (P*)³)` nach `Satz R` (`opus-m15-qp-farben.md` §2, gg `opus-gegenlesung-m15-qp.md`):
- **Einzelblock-Zweig `(P_b, T_b, S_b) = (27, 0, 1)`:** Die 27 Graphpaare haben `g = 0`, liegen in `(P*)³` und sind dort `Σ`-injektiv; der eine Einzelblock liegt außerhalb `(P*)³`. Daher **`Dmax + S₀ + 1 ≥ 45`**.
- **Dreierblock-Zweig `(P_b, T_b, S_b) = (26, 1, 0)`:** Die 26 Graphpaare sind `Σ`-injektiv in `(P*)³`; der eine Dreier trägt höchstens 2 Dimensionen zu `E_Y / (E_Y ∩ (P*)³)` bei. Daher **`Dmax + S₀ + 2 ≥ 45`**.

**Nachgerechnet (`src/qm_u1_r4.py`):**

| Tafel (`B*`) | `(n, u₀, u₁)` | `Dmax` | `S₀` | `single` (`+1`) | `triple` (`+2`) | Urteil |
|---|---|---:|---:|---:|---:|---|
| `(32,1024,65536)` (28) | `(2,4,4), (4,2,2), (6,2,2)` (3×) | 30 | 16 | 47 | 48 | offen |
| `(96,1024,65536)` (27) | `(4,2,0), (6,2,0)` (2×) | 27 | 15 | **43** | **44** | **beide fallen** |
| `(96,1024,65536)` (27) | `(4,2,2), (6,2,2)` (2×) | 29 | 15 | 45 | 46 | offen |
| `(4192,1024,65536)` (27) | `(2,4,0), (4,2,0)` (2×) | 27 | 15 | **43** | **44** | **beide fallen** |
| `(4192,1024,65536)` (27) | `(2,4,4), (4,2,2)` (2×) | 29 | 15 | 45 | 46 | offen |
| `(4128,1024,65536)` (27) | `(2,4,0), (6,2,0)` (2×) | 27 | 15 | **43** | **44** | **beide fallen** |
| `(4128,1024,65536)` (27) | `(2,4,4), (6,2,2)` (2×) | 29 | 15 | 45 | 46 | offen |
| `(8288,1024,65536)` (27) | `(2,4,0), (4,2,0), (6,2,0)` (3×) | 28 | 15 | **44** | 45 | **`single` fällt**, `triple` offen |
| `(8288,1024,65536)` (27) | `(2,4,4), (4,2,2), (6,2,2)` (3×) | 30 | 15 | 46 | 47 | offen |

**Ergebnis (`nr 38, h = 6, c = 4`):** **6 von 21** Paaren fallen unbedingt (`triple = 44 < 45`); im Einzelblock-Zweig `(27,0,1)` fallen **9 von 21** Paaren (`single = 43, 44 < 45`). Es bleiben **12 Paare** für `(27,0,1)` und **15 Paare** für `(26,1,0)` in den 5 Tafeln.
**Gegenprobe (`--false-r4-44`, Exit 7):** Senkt man die Schwelle auf `44`, fallen `0` Tripel- und nur noch `6` Einzelblock-Paare (die sechs bei `single = 43`).

---

## 4. Register konstanter binärer Quadrikstifte `(Q₀, Q₁)` für `B* ≥ 27` (`u = 0, h = 5, c = 5`)

Für `u = 0` und konstantes `H` (`h = 5, c = 5`) gilt unabhängig von `ℓ₀ = 1` der Satz aus `chatgpt-m15-theta.md` §5.3 (nicht gg): `Q(v) = Q₀ + z Q₁` ist ein binärer linearer Stift unabhängiger Quadriken in `Sym² A* ⊗ H₀`. Mit `E_p = span{Q₀(p), Q₁(p)}` und `R_E = dim Σ_p E_p` gilt `B* = 30 − Σ_p dim E_p + R_E ≥ B` (dies gilt auch mit Dreiern, da `a₀ + a₁ = b₀ + b₁ ∈ ann(Q₀(p), Q₁(p))`, hergeleitet).

**Nachgerechnet (`src/qm_const_pencil.py`, `174` `GL₃ × GL₂`-Bahnen mit `Σ_p dim E_p ≤ 8`, ohne die Einschränkung `4 ∈ t` aus `constant.py`):**

- **`B* = 28` (`dim ker = 2`):** `105` gültige lokale Modelle → `78` Polarrang 3 (`polar_1: 4, polar_2: 23`) → **`73` Normalenrang 15** (`norm15_14: 5`; erweiterter Rang `norm17`: `16: 12, 17: 61`).
- **`B* = 27` (`dim ker = 3`, Quotientierung um je eine 1-dim Gerade `⟨r⟩` im freien Raum, dedupliziert modulo `GL₅(H₀)` je Bahnvertreter):** `3257` gültige lokale Modelle → `3006` Polarrang 3 (`polar_1: 3, polar_2: 248`) → **`2916` Normalenrang 15** (`norm15_13: 2, norm15_14: 88`; erweiterter Rang `norm17`: `15: 12, 16: 180, 17: 2724`).
- **Rein-diagonale Kombinationen (`square`):** `0` bei `B* = 28` und `0` bei `B* = 27` (`SQ_RANKS_B27 = {}`).
- **Gegenprobe (`--false-polar2`, Exit 7):** Lockert man Polarrang 3 auf Polarrang ≥ 2, steigen die überlebenden Modelle von `78` auf `101` (`B* = 28`) bzw. von `3006` auf `3254` (`B* = 27`).

*(Hinweis: Bei `B* = 27` sind die `2916` Vertreter modulo `GL₅(H₀)` je `GL₃ × GL₂`-Bahnvertreter des Rangmusters `t` gezählt, also eine vollständige Obermenge der `GL₃ × GL₂ × GL₅`-Bahnen.)*

---

## 5. Ergebnis je Qm-Zeile (alle 18 Zeilen)

| Nr. | Profil | `(u, d_Ω, q)` | `B, ε` | Stand | Genaue Stelle / Hängestelle |
|---:|---|---|---:|---|---|
| 38 | `15.10` | `(1,2,0)` | `27, 1` | **verkleinert** (`h = 6, c = 4`) | `h = 6, c = 4`: **`5` Tafeln** (`B*=28`: 1, `27`: 4; **`12` Paare** `(27,0,1)`, **`15` Paare** `(26,1,0)` nach `O₀^Γ + Satz R`). Offen: `h = 5, c = 5` (konstantes `H` mit `U_r ≠ 0`, `E = R₀ + zR₁ + α(z)r` nicht registriert) |
| 36 | `15.10` | `(1,1,1)` | `26, 3` | **verkleinert** (`h = 6, c = 4`) | `h = 6, c = 4`: **`17` Tafeln** (`B*=28`: 1, `27`: 4, `26`: 12). Offen: `h = 5, c = 5` wie `nr 38` und `d − d_Ω = 1` |
| 34 | `15.10` | `(1,0,2)` | `25, 5` | **verkleinert** (`h = 6, c = 4`) | `h = 6, c = 4`: **`127` Tafeln** (`28:1, 27:4, 26:12, 25:110`). Offen: `h = 5, c = 5` wie `nr 38` und `d − d_Ω = 2` |
| 30 | `15.10` | `(0,2,0)` | `27, 2` | **verkleinert** (`h = 6, c = 4` und `h = 5, c = 5`) | `h = 6, c = 4`: **`82` Tafeln** (`28:29, 27:53`); `h = 5, c = 5`: **`73 + 2916` Quadrikstifte** (§4). Offen: `Y`-Blocklift für `ε = 2` (`(27,0,2), (26,1,1), (25,2,0)`) |
| 28 | `15.10` | `(0,1,1)` | `26, 4` | **verkleinert** (`h = 6, c = 4`) | `h = 6, c = 4`: **`114` Tafeln** (`28:29, 27:53, 26:32`). Offen: `h = 5, c = 5` (`B* ≥ 26` Stiftregister nicht aufgezählt) |
| 26 | `15.10` | `(0,0,2)` | `25, 6` | **verkleinert** (`h = 6, c = 4`) | `h = 6, c = 4`: **`404` Tafeln** (`28:29, 27:53, 26:32, 25:290`). Offen: `h = 5, c = 5` (`B* ≥ 25` Stiftregister nicht aufgezählt) |
| 4 | `15.9` | `(0,1,1)` | `27, 2` | **verkleinert** (Teilzweig `h = 5, c = 5`) | `h = 5, c = 5`: **`73 + 2916` Quadrikstifte** (§4). Offen: `h ∈ {6, 7}` (`K₁ ≤ 2`, `e = 1`), kein Register |
| 7 | `15.9` | `(1,1,1)` | `27, 1` | offen | Register/Voraussetzungen §1.2–§2 (`W_{P₀} = X`, `s_P ∈ [1,2]`). `h ∈ {5..8}`, `K₀ ≤ 1, K₁ ≤ 3`, `e = 1`; kein Mehrkanal-`K₁`-Register (Teilzweig `h = 6, c = 4, K₀ = 0` fällt unter die 5 Tafeln von `nr 38`) |
| 45, 39, 31, 43, 37, 29 | `15.10` | `D = 3` | `25..26, 1..5` | offen | `W_{P₀} ≥ 14` (nicht `= 15` aus `Lemma S`), `K₁ ≤ 3..4`, `h ≤ 8..9`, `s_P ∈ [ℓ₀, 2ℓ₀]`; kein Mehrkanal-`K₁`-Register |
| 49, 46, 40, 32 | `15.10` | `D = 4` | `25, 1..4` | offen | `W_{P₀} ≥ 14`, `K₁ ≤ 4..7`, `h ≤ 9..12`, `s_P ∈ [ℓ₀, 2ℓ₀]`; kein Mehrkanal-`K₁`-Register |

---

## 6. Abbruchregel und gescheiterte Zwischenschritte

- **`nr 38 (1,2,0), h = 6, c = 4`:** Drei Ansätze geführt: (1) vollständiges `𝒯`-/`det`-/`univ45`-Register (`151 → 115`), (2) `K₁`-Kopplung `(n, u₀, u₁)` (`115 → 5`, `21` Paare), (3) `O₀^Γ + Satz R / R4` (`21 → 15` bzw. `12`). Danach gestoppt; der verbleibende Rest erfordert eine gemeinsame `Y`-/`Ω`-Farb- und Einzel-/Dreier-Wahl auf den 5 Tafeln.
- **Direkte Übertragung von `S*`, Slotcode, Farbpreis (`14.3`) auf `Qm`:** Nach Prüfung der Voraussetzungen (§2.1) gestoppt, da `P ≠ P₀` (`s_P ≥ ℓ₀ ≥ 1`), `P1`/`P2` fehlen und bei `B = 27` `κ₀ ≤ 14` gilt.
- **Zwei korrigierte Programmfehler (offengelegt):** (a) In `qm_satz_d_check.py` reduzierte die erste Fassung Kreuztensoren nicht in einer kombinierten Pivotbasis (`7` statt `6`, korrigiert); (b) in `qm_const_pencil.py` übersprang die erste Fassung den `dim ker = 3`-Fall (`B* = 27`, korrigiert durch Quotientierung nach jeder 1-dim Geraden `⟨r⟩` im freien Raum). In `qm_verify.py` iterierte `check_xi0_formula` zuerst über dict-Keys statt `.values()`.

---

## 7. Nachlauf, Gegenproben und Dateien

Ordner [antigravity-m15-qm/](antigravity-m15-qm/):
- `run.sh` (POSIX `sh`, `set -eu`, `LC_ALL=C`, `PYTHONSAFEPATH=1`, `mktemp`, `python3 -I`, Vergleich gegen `ref/expected.txt`, Rückgabecode `0`).
- `src/qm_audit.py`: Zeilen-/Voraussetzungsregister aller 18 Qm-Zeilen + Gegenprobe `--false-f14` (Exit `7`).
- `src/qm_satz_d_check.py`: `Satz D` für `m = 15` + Gegenprobe `--no-group-eqs` (Exit `7`).
- `src/qm_linear6.cpp`: Vollständiges `c = 4, h = 6, K₀ = 0, dim K₁ = 1`-Register (`mode 0..5`, inkl. `GL₂`-Check und Gegenproben).
- `src/qm_verify.py`: Unabhängige Python-Kontrolle + Gegenprobe `--false-u1-relax` (Exit `7`).
- `src/qm_u1_r4.py`: `O₀^Γ + Satz R / R4` auf allen 21 `nr 38`-Paaren + Gegenprobe `--false-r4-44` (Exit `7`).
- `src/qm_const_pencil.py`: Konstantes Quadrikstift-Register `B* ≥ 27` + Gegenprobe `--false-polar2` (Exit `7`).
- `ref/expected.txt` und `README.md`.

**Voller Nachlauf (nachgerechnet):** gestartet aus `/tmp` mit
```sh
PYTHONSAFEPATH=1 taskset -c 0,1 sh /home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/antigravity-m15-qm/run.sh
```
Ergebnis: `REFERENCE_MATCH_OK`, Rückgabecode `0`, Wandzeit `52,287 s` (`user 49,977 s`, `sys 1,863 s`). SHA-256 von `ref/expected.txt`: `bb6adc34f1133537953267d1879ba35d2231e7c27be8f3da8fed099695326dd8`.
