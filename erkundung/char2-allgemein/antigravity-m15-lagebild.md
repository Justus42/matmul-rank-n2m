Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,2,15⟩ über F₂: Lagebild und erster Angriff mit den Werkzeugen aus 14.3

Auftrag: [auftrag-antigravity-m15-lagebild.md](auftrag-antigravity-m15-lagebild.md). Basisstand: `main` bei `55e2f9b` (Merge #2135). Programme und Referenzen: [antigravity-m15-lagebild/](antigravity-m15-lagebild/).

**Kennzeichnung:** *hergeleitet* (hier selbst hergeleitet), *nachgerechnet* (durch Programme in [antigravity-m15-lagebild/](antigravity-m15-lagebild/) oder direkte Datenabfrage bestätigt), *übernommen* (aus dem genannten Bericht ohne Neubegründung), *vermutet*. Als Statuswörter werden ausschließlich `vermutet`, `behauptet`, `geprüft`, `widerlegt`, `aufgegeben` verwendet; kein Satz dieses Berichts trägt einen Status.

**Eingänge und Grenzen:** (IH₁₅) sowie die zitierten Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Keine Subagenten, keine Fremdmodelle, keine Lean-Läufe. Außer diesem Bericht und dem Ordner [antigravity-m15-lagebild/](antigravity-m15-lagebild/) wurden keine Dateien geändert.

---

## 0. Ergebnisse in Kürze

| Ergebnis | Art | Geltungsbereich |
|---|---|---|
| Vollständiges Lagebild aller fünf Restprofile (`15.1`, `15.2`, `15.3`, `15.9`, `15.10`) und aller 51 lokalen Zeilen von `{15.9, 15.10}` aus `chatgpt-m15-theta/rows.json`, getrennt nach Stand der Gegenlesung | nachgerechnet, übernommen | m = 15, r = 74, (IH₁₅) |
| Werkzeug-Matrix für alle neun 14.3-Werkzeuge (gegengelesen vs. nicht gegengelesen) mit `β − m`, `P1`, `P2`, `W = X`, `Punktdirektheit`, `Satz D`, `B″` und `Lemma R` | hergeleitet, übernommen | §2 |
| **Ausschluss von `15.10, k_H = 14, (4,2,2), dim K₀ = 1`** (alle 24 Modelle / 60 Markierungen in `direct4-rest.txt`): `KS` mit `(χN, ξ)` senkt auf 30 Markierungen (`B* = 27`: 0/12; `B* = 26`: 30/48, 138 Teilmengen); über alle 138 Teilmengen gilt `D_max + S₀ ≤ 44 < 45` (`R4`), also `alive = 0` | hergeleitet, nachgerechnet | `R3h` rein, D = 4, ε = 0, unter `theta-drei` §5 (nicht gg) und `R4` (gg Helium #2112); §3 |
| **Verkleinerung von `15.10, k_H = 15, (3,1,2), dim K₀ = 1`** (66 → 42 Modelle): `Y_all = Y_pair` (`dim = 4B*`) auf allen 11 Tafelvertretern nachgerechnet; der farbfreie Signaturtest `KS` (`rang ≤ 3`) streicht alle 24 Modelle von `T = (8,5152,32768), B* = 27, σ = 1` | hergeleitet, nachgerechnet | `Qp`, ε = 2, u = 3, unter `fable-m15-q-merkmal` (gg Opus #2103); §4 |
| **Verallgemeinertes Ein-Normalen-Lemma** für reine `Qp`-Zeilen (`k_H = 15`): für jedes `u ≥ 3` und `dim K₀ ∈ {u − 1, u}` enthält `K₀` eine nichtnullige Ein-Normalen-Richtung; unter `Lemma E` (`k0-zwei` §2, nicht gg) folgt `h ≤ 4 + dim K₀` (statt `5 + dim K₀`). Für `u = 4, dim K₀ = 2` gibt es ein explizites Gegenbeispiel (`min_normals = 3`) | hergeleitet, nachgerechnet | `15.10 (3,1,2), (3,2,1)` (`dim K₀ = 3 ⇒ h ≤ 7`) und `(4,2,2)` (`dim K₀ = 4 ⇒ h ≤ 8`, `dim K₀ = 3 ⇒ h ≤ 7`); §5 |
| Schranke für den Transfer von `Satz R` auf `ε > 0`: `dim ker(Σ | E_Y) ≤ 2T_b + S_b ≤ 2ε` | hergeleitet | §4.3 |

---

## 1. Vollständiges Lagebild für m = 15

### 1.1 Straffer Zweig und `15.3` (ohne `R₂(15)`)

**Übernommen** aus `opus-m15-f2-lage.md` (nicht gegengelesen) und `opus-m15-f2-lage/ref/bilanz15.txt`:

| Lage | Größe / Register | Stand | Quelle & Gegenlesung | Genaue Hängestelle |
|---|---|---|---|---|
| `15.1 = (3,0,0,0,7,3,0)` | Zweirelationenfall + Einrelationenrest (65 Datensätze nach (Q), 62 nach opus56 §6 offen) | ausgeschlossen | `opus-m15-f2-lage.md` §3 (nicht gg); `typ-3000` (bei 14 gg Opus #1967) | relativ zu den übernommenen Eingängen E3–E7 |
| `15.2 = (4,0,0,1,4,4,0)` | straff | ausgeschlossen | `opus-m15-f2-lage.md` Tafel (nicht gg) | wie `15.1` |
| `15.3 = (4,0,1,0,4,4,0), θ = 0` | straff nach (H5) | ausgeschlossen | `opus-m15-f2-lage.md` Tafel (nicht gg) | wie `15.1` |
| `15.3, θ ≥ 1` | n = 4, `k_H ∈ {11, 12}`, `L ∈ {21, 23, 24}`, 18 lokale Tupel (`k_H = 11`: 2; `k_H = 12`: 16), `d + e = 1`, **kein Register** | **offen** | `opus-m15-f2-lage.md` §4 & `bilanz15.txt` (nicht gg) | `(0,0,1)`-Bilanz Spielraum `−1` (braucht 25, hat `β = 26`); `π′ = 5`-Normalenpreis Spielraum `−2` (braucht 28, Hülle 30); `ker F ≥ 5`; `ℰ: F₂¹⁵ → F₂¹²` (`ker ℰ ≥ 3`); `f₁ ≤ 1` braucht `14.3 (θ ≥ 1)` oder `R₂(14) = 70` |

### 1.2 Die 51 lokalen Zeilen der Klasse `{15.9, 15.10}`

**Nachgerechnet** (`src/audit_rows.py` auf `chatgpt-m15-theta/rows.json`): 51 Zeilen insgesamt (`15.9`: 9; `15.10`: 42; davon `k_H = 14`: 2 + 16, `k_H = 15`: 7 + 26). Klassenzählung:

- `15.9`: `R3e` 2, `D1u1` 2, `Q1c` 2, `Qp` 1, `Qm` 2.
- `15.10`: `R3l` 6, `R3h` 10, `D1u1` 2, `Q1c` 2, `Qp` 6, `Qm` 16.

Davon sind nach allen Vorberichten **16 Zeilen vollständig ausgeschlossen** (über alle Vorberichte inklusive nicht gegengelesener; *allein* durch gegengelesene Berichte ist nur **1 volle Zeile** ausgeschlossen: `15.10 (2,2,0)`, unter der übernommenen Voraussetzung aus Fable §2.3, dass dort `dim K₀ = 1` erzwungen ist) und **35 Zeilen offen** (davon mehrere durch Teil-Ausschlüsse verkleinert).

*(Tupel stets `(u, d_Ω, q)`; Werte `D, ℓ₀, B, ε` direkt aus `chatgpt-m15-theta/rows.json` übernommen.)*

#### A. Vollständig in Vorberichten ausgeschlossene Zeilen (16 von 51)

| Nr. | Profil | `k_H` | `(u, d_Ω, q)` | Klasse | `D`, `ℓ₀`, `B`, `ε` | Stand | Quelle & Gegenlesung |
|---:|---|---:|---|---|---|---:|---|
| 0 | `15.9` | 14 | `(1,1,1)` | `R3e` | `2, 1, 27, 1` | ausgeschlossen | `chatgpt-m15-theta-drei.md` §6 (nicht gg) |
| 1 | `15.9` | 14 | `(2,1,1)` | `R3e` | `2, 0, 27, 0` | ausgeschlossen | `chatgpt-m15-theta-drei.md` §§4–6 (nicht gg) |
| 5 | `15.9` | 15 | `(1,0,1)` | `D1u1` | `1, 0, 27, 2` | ausgeschlossen | `chatgpt-m15-theta.md` §3 (nicht gg) |
| 6 | `15.9` | 15 | `(1,1,0)` | `D1u1` | `1, 0, 28, 0` | ausgeschlossen | `chatgpt-m15-theta.md` §3 (nicht gg) |
| 8 | `15.9` | 15 | `(2,1,1)` | `Qp` | `2, 0, 27, 0` | ausgeschlossen | `dim K₀ = 1`: `qp-rest` (gg Opus #2103); `dim K₀ = 2` und `dim K₀ ≤ 2`: `k0-zwei` (nicht gg) |
| 9 | `15.10` | 14 | `(1,0,2)` | `R3l` | `2, 1, 25, 5` | ausgeschlossen | `chatgpt-m15-theta-zwei.md` (nicht gg) |
| 10 | `15.10` | 14 | `(1,1,1)` | `R3l` | `2, 1, 26, 3` | ausgeschlossen | `chatgpt-m15-theta-zwei.md` (nicht gg) |
| 12 | `15.10` | 14 | `(1,2,0)` | `R3l` | `2, 1, 27, 1` | ausgeschlossen | `chatgpt-m15-theta-zwei.md` (nicht gg) |
| 15 | `15.10` | 14 | `(2,0,2)` | `R3l` | `2, 0, 25, 4` | ausgeschlossen | `chatgpt-m15-theta-zwei.md` (nicht gg) |
| 16 | `15.10` | 14 | `(2,1,1)` | `R3l` | `2, 0, 26, 2` | ausgeschlossen | `chatgpt-m15-theta-zwei.md` (nicht gg) |
| 18 | `15.10` | 14 | `(2,2,0)` | `R3l` | `2, 0, 27, 0` | ausgeschlossen | `chatgpt-m15-theta-zwei.md` (nicht gg) |
| 21 | `15.10` | 14 | `(3,1,2)` | `R3h` rein | `3, 0, 25, 2` | ausgeschlossen | `chatgpt-m15-theta-drei.md` §§2–5 (nicht gg) |
| 22 | `15.10` | 14 | `(3,2,1)` | `R3h` rein | `3, 0, 26, 0` | ausgeschlossen | `chatgpt-m15-theta-drei.md` §§2–5 (nicht gg) |
| 33 | `15.10` | 15 | `(1,0,1)` | `D1u1` | `1, 0, 26, 4` | ausgeschlossen | `chatgpt-m15-theta.md` §3 (nicht gg) |
| 35 | `15.10` | 15 | `(1,1,0)` | `D1u1` | `1, 0, 27, 2` | ausgeschlossen | `chatgpt-m15-theta.md` §3 (nicht gg) |
| 44 | `15.10` | 15 | `(2,2,0)` | `Qp` | `2, 0, 27, 0` | ausgeschlossen* | `qp-rest` (gg Opus #2103); *sofern `dim K₀ = 1` erzwungen (Fable §2.3, übernommen) |

#### B. Nach Vorberichten offene oder nur teilweise verkleinerte Zeilen (35 von 51)

| Nr. | Profil | `k_H` | `(u, d_Ω, q)` | Klasse | `D, ℓ₀, B, ε` | `h_max`, `K₀max` | Stand nach diesem Bericht | Register / Größe / genaue Hängestelle / Quelle (gg?) |
|---:|---|---:|---|---|---|---:|---|---|
| 24 | `15.10` | 14 | `(4,2,2)` | `R3h` rein | `4, 0, 25, 0` | `9, 4` (`j(ℒ) ≤ 2` n. `theta-drei` §8) | **verkleinert** (`dim K₀ = 1` **ausgeschlossen**) | `dim K₀ = 1`: 24 Modelle / 60 Markierungen in `direct4-rest.txt` **ausgeschlossen** (§3, `KS + R4`, `max D_max + S₀ = 44 < 45`). **Offen:** `dim K₀ = 2` (`h ≤ 7`, kein Ein-Kanal-Register). Quelle: `theta-drei` §8 (nicht gg) |
| 11 | `15.10` | 14 | `(1,1,2)` | `R3h` gem. | `3, 2, 25, 4` | `8, 0` | offen | 61 (`m'=14`) / 138 (`m'=15`: `B*=25`: 133, `26`: 5) T-Modelle; `mixed1-rest.txt`; Y-Pfade nur universell geprüft (`paths.py`). Hängestelle: gemeinsame Y-Pfad-Kopplung an `T(z)|Y` und `Ω`-Merkmale. Quelle: `theta-drei` §7 (nicht gg) |
| 13 | `15.10` | 14 | `(1,2,1)` | `R3h` gem. | `3, 2, 26, 2` | `8, 0` | offen | 0 (`m'=14`) / 5 (`m'=15`, `B*=26`) T-Modelle, je 1 `ξ`-Gerade. Hängestelle: gesättigter 26er-Potentialraum, fehlende gemeinsame Y-Pfadhebung. Quelle: `theta-drei` §7 (nicht gg) |
| 17 | `15.10` | 14 | `(2,1,2)` | `R3h` gem. | `3, 1, 25, 3` | `9, 1` | offen | 62 (`m'=14`) / 189 (`m'=15`: `B*=25`: 175, `26`: 14) T-Modelle; 916 / 2121 Raum-Markierungen (`mixed2-rest.txt`). Hängestelle: wie Nr. 11. Quelle: `theta-drei` §7 (nicht gg) |
| 19 | `15.10` | 14 | `(2,2,1)` | `R3h` gem. | `3, 1, 26, 1` | `9, 1` | offen | 0 (`m'=14`) / 14 (`m'=15`, `B*=26`) T-Modelle, 84 Raum-Markierungen. Hängestelle: wie Nr. 13. Quelle: `theta-drei` §7 (nicht gg) |
| 14 | `15.10` | 14 | `(1,2,2)` | `R3h` gem. | `4, 3, 25, 3` | `9, 0` | offen | Kein Register; nur `1 ≤ dim K₁ ≤ 3, c ≥ 2, h ≤ 8`. Hängestelle: polynomiale `K₁`-Abbildung nach Abspalten von `Q_R`. Quelle: `theta-drei` §9 (nicht gg) |
| 20 | `15.10` | 14 | `(2,2,2)` | `R3h` gem. | `4, 2, 25, 2` | `10, 1` | offen | Kein Register; `j(ℒ) ≤ 3, j(U) = 0`, zwei `Ω`-Relationen. Hängestelle: wie Nr. 14. Quelle: `theta-drei` §9 (nicht gg) |
| 23 | `15.10` | 14 | `(3,2,2)` | `R3h` gem. | `4, 1, 25, 1` | `12, 3` | offen | Kein Register; `dim K₁ ≤ 4, c ≥ 1, h ≤ 9`. Hängestelle: wie Nr. 14. Quelle: `theta-drei` §9 (nicht gg) |
| 41 | `15.10` | 15 | `(2,0,2)` | `Qp` | `2, 0, 25, 4` | `6, 1` | offen | `dim K₀ = 1` (nach `K0max = 1` in `rows.json`; `theta` nicht gg): nach `fable-m15-q-merkmal` §2.3 (gg Opus #2103) noch 30 Modelle (`B* = 28`: 6 `c = 4`, 24 `c = 3`) in `ref/models.txt`; `qp-rest` behandelte nur `ε = 0`. Hängestelle: `ε = 4 > 0`, `Σ` nicht injektiv auf `E_Y` (§4.3) |
| 42 | `15.10` | 15 | `(2,1,1)` | `Qp` | `2, 0, 26, 2` | `6, 1` | offen | Wie Nr. 41: dieselben 30 Modelle (`B* = 28`); `ε = 2 > 0`. Hängestelle: `Σ` nicht injektiv auf `E_Y` (§4.3). Quelle: `fable` §2.3 (gg Opus #2103) |
| 47 | `15.10` | 15 | `(3,1,2)` | `Qp` | `3, 0, 25, 2` | `8, 3` | **verkleinert** (`dim K₀ = 1`: 66 → 42; `dim K₀ = 3`: `h ≤ 7`) | `dim K₀ = 1`: 24 Modelle `T = (8,5152,32768), B* = 27, σ = 1` **ausgeschlossen** (§4). Offen: 42 Modelle (`6 + 6` `σ = 0` + `30` `B* = 28, σ = 1`) mit `ε = 2 > 0`. Ferner `dim K₀ = 2` (`h = 6`, `k0-zwei` §6, nicht gg) und `dim K₀ = 3` (**neu `h ≤ 7`** statt `≤ 8`, §5) |
| 48 | `15.10` | 15 | `(3,2,1)` | `Qp` | `3, 0, 26, 0` | `8, 3` | **verkleinert** (`dim K₀ = 3`: `h ≤ 7`) | `dim K₀ = 1` ausgeschlossen (`u-drei`, gg Opus #2103). Offen: `dim K₀ = 2` (`h = 6`, `k0-zwei` §6, nicht gg) und `dim K₀ = 3` (**neu `h ≤ 7`** statt `≤ 8`, §5). Hängestelle: kein Mehrkanal-Sechser-/Siebenerregister für `u = 3` |
| 50 | `15.10` | 15 | `(4,2,2)` | `Qp` | `4, 0, 25, 0` | `9, 4` | **verkleinert** (`dim K₀ ∈ {3,4}`: `h ≤ 4 + dim K₀`) | `dim K₀ = 1`: 222/228 ausgeschlossen (`u-vier`, gg Helium #2112); letzte 6 Modelle ausgeschlossen (`u-vier-rest`, nicht gg). Offen: `dim K₀ = 2` (`h ≤ 7`, §5 Gegenbeispiel), `dim K₀ = 3` (**neu `h ≤ 7`**), `dim K₀ = 4` (**neu `h ≤ 8`**). Hängestelle: kein Mehrkanal-Register für `u = 4` |
| 2 | `15.9` | 15 | `(0,0,1)` | `Q1c` | `1, 1, 27, 3` | `6, 0` | offen | Kein geschlossenes Register; konstanter Fall: binärer Quadrikstift (`theta` §5.3, nicht gg); fehlende Sättigung bei `q = 1` |
| 3 | `15.9` | 15 | `(0,1,0)` | `Q1c` | `1, 1, 28, 1` | `6, 0` | offen | `theta` §§5.2–5.4 (nicht gg): konstante Einzelvariante fällt; 1 von 44 `I = 0`-Modellen ausgeschlossen, **43/44 treffen Suchgrenze 300** (kein Ausschluss!), 23 `I > 0`-Markierungen nicht als `I = 0` getestet; bewegliche Rang-1-Variante offen |
| 25 | `15.10` | 15 | `(0,0,1)` | `Q1c` | `1, 1, 26, 5` | `5, 0` | offen | Wie Nr. 2 (`c_min = h_max = 5`, `H` konstant); kein Register (`theta` §5.3, §6, nicht gg) |
| 27 | `15.10` | 15 | `(0,1,0)` | `Q1c` | `1, 1, 27, 3` | `5, 0` | offen | Wie Nr. 25 (`c_min = h_max = 5`, `H` konstant); kein Register (`theta` §5.3, §6, nicht gg) |
| 4, 7 | `15.9` | 15 | `(0,1,1), (1,1,1)` | `Qm` | `2, 2, 27, 2`; `2, 1, 27, 1` | `7, 0`; `8, 1` | offen | Kein Register; gemischter `k_H = 15`-Quotient (`θ`-Zweig mit `ℓ₀ ≥ 1`). Quelle: `theta` §6 (nicht gg) |
| 26, 28–32, 34, 36–40, 43, 45, 46, 49 | `15.10` | 15 | 16 gemischte Tupel (`ℓ₀ ≥ 1, D ≥ 2`) | `Qm` | `B ∈ {25,26,27}`, `ε ∈ {1..6}` | `6..12, 0..3` | offen | Im Einzelnen (Nr., Tupel, `D, ℓ₀, B, ε`): `26:(0,0,2) 2,2,25,6`; `28:(0,1,1) 2,2,26,4`; `29:(0,1,2) 3,3,25,5`; `30:(0,2,0) 2,2,27,2`; `31:(0,2,1) 3,3,26,3`; `32:(0,2,2) 4,4,25,4`; `34:(1,0,2) 2,1,25,5`; `36:(1,1,1) 2,1,26,3`; `37:(1,1,2) 3,2,25,4`; `38:(1,2,0) 2,1,27,1`; `39:(1,2,1) 3,2,26,2`; `40:(1,2,2) 4,3,25,3`; `43:(2,1,2) 3,1,25,3`; `45:(2,2,1) 3,1,26,1`; `46:(2,2,2) 4,2,25,2`; `49:(3,2,2) 4,1,25,1`. Kein Register. Quelle: `theta` §6 (nicht gg) |

*(Die 16 `Qm`-Zeilen von `15.10` und die 2 `Qm`-Zeilen von `15.9` ergeben zusammen 18 Zeilen; `rows.json`-Gesamtsumme: 16 + 1 + 7 + 5 + 4 + 18 = 51. Nachgerechnet.)*

---

## 2. Prüfung der neuen 14.3-Werkzeuge auf m = 15

**Hergeleitet und übernommen.** Die folgende Tafel prüft für alle neun im Auftrag genannten 14.3-Werkzeuge, welche Voraussetzungen erfüllt sein müssen (`d_J = β − m` ersetzt `10` bei `m = 14`, sowie `P1`, `P2`, `W = X`, `Punktdirektheit`, `Satz D`) und ob sie auf den offenen `m = 15`-Lagen greifen.

| Werkzeug (Quelle, gg?) | Erforderliche Voraussetzungen | Lage bei `m = 15` | Ergebnis |
|---|---|---|---|
| **Sättigungslemma S\*** (`h5-saettigung`, gg Opus `opus-gegenlesung-h5-kette.md` (c)) | `W = X`, `P1` (`β_c − w_c ≤ 1`), `P2` (Ausrichtung), `Satz D` (`κ₀ ≤ 13`), `d_J = β − m` statt `10` (mit `b − j = d_J`, `w_c = v_c + (β_c − b_c)`) | In `15.3 (θ ≥ 1)` fehlt jedes Schlüsselregister; `β` liegt laut `bilanz15.txt` in `24..28` (`d_J = 9..13`). In `Q1c/Qm/R3h` gemischt existiert kein `H`-/`D_c`-Schlüsselregister, an dem `P1`, `P2`, `W = X` prüfbar wären. In `Qp`/`R3h` rein arbeitet man bereits im dualen `X′ = T⊥`-Raum ohne `β_c`-Split. | strukturell übertragbar auf `15.3`, **noch nicht anwendbar** (kein Register) |
| **Slotcode & Farb-Koeffizientenpreis (D1)–(D3)** (`h5-ungesaettigt`, gg Opus `opus-gegenlesung-h5-kette.md` (d)) | wie S\*, zusätzlich `P4`–`P8`, ungesättigtes `κ₀` im Schlüsselregister | wie S\*; setzt das Schlüssel-/Slotregister aus `h5-nichtbinaer` voraus, das für `m = 15` nicht existiert | **nicht direkt anwendbar** (Register fehlt) |
| **Zweifarbenlemmas / Sättigungsstarre** (`antigravity-saettigungsstarre.md`, gg Opus `opus-gegenlesung-starre-astra.md` Teil 1A) | Präzisierte Eingänge: `|U| ≥ 6` braucht nur `K4` und `f₁ ≤ 1`; `|U| ≥ 8` bei `k = 0` braucht zusätzlich Ausrichtung, `Satz D` (bis Gewicht 8), `Lemma S` (`j ≤ 6`) und Punktdirektheit; Hauptsatz braucht Sättigung `κ₀ = d_J + 1 ≤ 13` und `W = X` | `|U| ≥ 6` ist in `15.3 (θ ≥ 1)` bedingt auf `f₁ ≤ 1` (braucht `14.3 θ ≥ 1` oder `R₂(14) = 70`!). Für den Hauptsatz fehlt bei `15.3 (θ ≥ 1)` und `{15.9, 15.10}` jedes gesättigte Schlüsselregister | **noch nicht anwendbar** (`f₁ ≤ 1` / Register offen) |
| **B″** (`opus-14-3-h6-ungesaettigt.md`, `opus-14-3-h6-rest.md`, gg `antigravity-gegenlesung-lemma-r.md`) | binärer Zweig (`ℰ` binär, `M = F₂⁴`, `dim K = 2`), `Σ U_c = S ⊗ M`, `r_σ = 0` | Strukturell übertragbar auf den binären Zweig von `15.3 (θ ≥ 1)` (`n = 4`, `ℰ: F₂¹⁵ → F₂¹²`, `ker ℰ ≥ 3`, `Σ dim D_c = 29 + θ`). Ein binäres Maskenregister existiert für `15.3` noch nicht | strukturell übertragbar, **noch nicht anwendbar** (kein Register) |
| **Lemma R** (`opus-14-3-h6-rest.md` §3.2, gg `antigravity-gegenlesung-lemma-r.md` (c)) | wie B″, zusätzlich `(N): 12 ≤ 2u_c − 9s_c` und `dim D_c ≤ 14` (damit `s_c ≥ 2` Widerspruch `u_c ≥ 15` liefert) | Strukturell übertragbar auf den binären Zweig von `15.3 (θ ≥ 1)` unter Prüfung von `dim D_c ≤ 14` und `ε = Σ u_c − 24`. Kein Register vorhanden | strukturell übertragbar, **noch nicht anwendbar** (kein Register) |
| **Dots Einzelgruppenpreis** (`chatgpt-14-3-h4-rest.md`, nicht gg) | nicht gegengelesen; H4-Schlüsselregister mit `P1`, `P2`, `W = X` | wie H5: für `m = 15` existiert kein entsprechendes Register | **nicht direkt anwendbar** (nicht gg, kein Register) |
| **Fix-U-Transporter** (`chatgpt-14-3-h4-transporter.md`, nicht gg) | nicht gegengelesen; spezifisch für die zwei Dreierpakete und das feste kanonische `U` in H4 | spezifische H4-Geometrie, nicht an `m = 15` angedockt | **nicht direkt anwendbar** |
| **K₃,₂-Kern / Gruppencode** (`chatgpt-14-3-h4-gruppencode.md`, nicht gg) | nicht gegengelesen; spezifisch für den asymmetrischen Neunerrand `κ₀ = 9, g = t = 9, s* = 1, k = 1, β = (6,7,10), w = (6,7,9)` | für `m = 15` kein entsprechendes Register; außerdem nicht gegengelesen | **nicht direkt anwendbar** |
| **Nichtbinäres H6-Register** (`opus-14-3-h6-nichtbinaer.md`, Commit `90aff65`, nicht gg) | liegt auf `main`, hier nur der Berichtskopf eingesehen; `P1`/`P2` bis `k = 4` (Satzteil zu gesättigten Gruppen `[V]`) | nicht Gegenstand der vorliegenden Rechnungen | zur Kenntnis genommen, nicht eingesetzt |

**Übertrag aus den bereits gegengelesenen `m = 15`-Werkzeugen (der hier tatsächlich trägt!):**
Während die neun `14.3`-Werkzeuge am fehlenden `15.3`-/`Q1c`-/`Qm`-Schlüsselregister hängen, tragen die **bereits vorhandenen `m = 15`-Werkzeuge `KS` (`u-drei` §3) und `R4` (`u-vier` §2.1, gg Helium #2112)** unmittelbar auf zwei bisher offenen `m = 15`-Resten — genau das leisten §§3–4 unten.

---

## 3. Ausschluss von `15.10, k_H = 14, (4,2,2), dim K₀ = 1`

### 3.1 Herleitung (hergeleitet)

Ausgangslage ist Zeile Nr. 24 von `rows.json`: Profil `15.10`, `k_H = 14`, `(u, d_Ω, q) = (4, 2, 2)`, `D = 4`, `ℓ₀ = 0` (`pure`), `B = 25`, `ε = 0`, `y = 58 − 2u = 50`. Nach `chatgpt-m15-theta-drei.md` §8 (nicht gg) gilt im Zweig `dim K₀ = 1` das reine Sechserraummodell mit `c = 3` und genau den **24 Modellen / 60 Markierungen** in `chatgpt-m15-theta-drei/ref/rank15/direct4-rest.txt` (`12` mit `B* = 27`, `48` mit `B* = 26`).

1. **Lemma P und Farbzerlegung.** `Lemma P` (`fable-m15-q-merkmal.md` §1.2) benutzt ausschließlich `S = K′`, `dim K = 29`, `dim U_r = u` und `ℓ₀ = 0` (nicht `k_H = 15`). Daher gilt `dim P = 29 − u = 25`. Wegen `ε = 0`, `B = 25` und `y = 50` zerfällt `Y` in 25 Graphpaare (`P_b = 25, T_b = S_b = 0`); die Auswertung `E_Y = ε(Y)` hat Dimension 25, liegt in `P³ ⊂ (P*)³`, und `Σ: E_Y → P` ist ein Isomorphismus.
2. **Kombinierte Signatur `KS`.** Für jedes `Ω`-Produkt `o` sei
   `sig(o) = (ε(o) mod (P*)³, χN(o), ξ(o)) ∈ (E_R / (P*)³) ⊕ F₂³ ⊕ F₂²`.
   Dabei stammen `(χN, ξ) ∈ F₂⁵` aus `chatgpt-m15-theta-drei.md` §5 (nicht gg; `ξ` ist die `F₄`-Frobeniusrelation an `v = (1, ω)`). Jede Koordinate von `sig` ist eine auf `Y` verschwindende Linearform in `K`, liegt also in `U_r` (für `ε(o) mod (P*)³` folgt dies aus `Lemma B` und `E_Y ⊂ P³ ⊂ (P*)³`; für `χN` aus `K₀ ⊂ U_r³`; für `ξ` aus `theta-drei` §5). Wegen `u = 4` muss der Spann von `sig` auf den tatsächlich verwendeten `χ = 1`-Vertretern **Dimension höchstens 4** haben. Auf allen `χ = 0`-Produkten (`Q_raw`) gilt `χN = 0`, `ξ = 0` und `ε(o) ∈ (P*)³` (im Prüfer per Assertion geprüft), also `sig = 0`.
3. **Gemeinsamer Preis `R4`.** Für jede `KS`-zulässige Auswahl `sel` von `χ = 1`-Vertretern, die den Zielrest `Z mod (Y_max(P*) + Q_raw)` abdeckt, liegt jeder `Ω`-Anteil eines `z ∈ Z ⊂ Y + Ω_used` im Raum
   `O₀ = Q_raw + ker(sig | sel)`.
   Mit `W₀ = τ⁻¹(Z ∩ O₀)`, `E₀ = ε(O₀) ⊂ (P*)³`, `D_max = dim(P* + W₀)` und `S₀ = Σ(E₀)` folgt aus `R4` (`chatgpt-m15-u-vier.md` §2.1, gg Helium #2112) notwendig:
   `D_max + S₀ ≥ D₀ + dim S ≥ 45`.

### 3.2 Rechnung und unabhängige Gegenkontrolle (nachgerechnet)

- **C++17 (`src/r3h_422_close.cpp`)** prüft sämtliche 60 Markierungen aus `direct4-rest.txt`:
  - `B* = 27` (12 Modelle): `b27_ks = 0` (alle 12 fallen bereits an `KS`).
  - `B* = 26` (48 Markierungen): `b26_ks_markings = 30`, zusammen `ks_cases = 138` `KS`-überlebende Teilmengen.
  - Auf **allen 138** `KS`-überlebenden Teilmengen gilt **`max_r4_sum = 44 < 45`**, also `r4_cases = 0` und **`alive = 0`**. (Eine Aufzählung reiner Hyperebenen ist nicht mehr nötig.)
  - Die Grenze `44` wird genau in den vier Markierungen `row = 15, 23, 28, 35` (`B* = 26`, jeweils `ps = 330, 267, 102, 110`, `opts = 14, tr = 7, ks = 7`) angenommen.
- **Unabhängige Python-Kontrolle (`src/u3_eps_ks.py`, kein gemeinsamer Code mit C++):** prüft `row = 0` (`B* = 27`) sowie die vier straffen Fälle `row = 15, 23, 28, 35` exakt nach und stimmt auf jeder Zeile mit C++ überein (`max_r4_sum = 44, r4 = 0`).
- **Gegenproben (alle Rückgabecode 7):**
  - `--false-u5` (lockert `KS` von `4` auf `5`): `b27_ks = 12`, `b26_ks_markings = 48`, `ks_cases = 2760`, `alive = 2760`.
  - `--false-r4-44` (lockert `R4` von `45` auf `44`): `r4_cases = 6`, `alive = 6` (legt die engen Fälle bei Summe `44` frei).

**Ehrliche Notiz:** Eine erste Entwurfsfassung von `r3h_422_close.cpp` enthielt einen Schleifenfehler (`if (added) break;` innerhalb der inneren `while`-Schleife bei der `W₀`-Reduktion), der `D_max = 30, r4 = 1` vortäuschte; die unabhängige Python-Kontrolle hat diesen Fehler sofort aufgedeckt. Alle Zahlen oben stammen aus der korrigierten, abgeglichenen Fassung (`assert(E0.rk + W0.rk() == O0_span.rk)`).

**Ergebnis:** `15.10, k_H = 14, (4,2,2), dim K₀ = 1` ist unter `theta-drei` §5/§8 (nicht gg) und `R4` (gg Helium #2112) **ausgeschlossen**. Offen bleibt in Zeile Nr. 24 allein `dim K₀ = 2` (`h ≤ 7`).

---

## 4. Verkleinerung von `15.10, k_H = 15, (3,1,2), dim K₀ = 1` (66 → 42 Modelle)

### 4.1 `Y_all = Y_pair` für beliebiges `ε ≥ 0` (nachgerechnet)

In `fable-m15-q-merkmal/ref/models.txt` (228 Modelle in 11 Tafelvertretern) erzeugt `src/u3_eps_ks.py` für alle **11 Tafelvertreter** sowohl den vollen `Y`-Produktspann `Y_all` (alle Graphpaare, Dreier und Einzelblöcke) als auch den reinen Graphpaarspann `Y_pair`. In allen 11 Fällen gilt **`Y_all = Y_pair`** mit `dim = 4B*`. Insbesondere bleibt `E_Y ⊂ (P*)³` und `Y_max(P*)` für `ε > 0` unverändert.

### 4.2 Farbfreier `KS`-Filter auf `T = (8,5152,32768), B* = 27, σ = 1` (hergeleitet, nachgerechnet)

Die 54 Modelle mit `σ = 1` aus `fable-m15-q-merkmal.md` §3 (gg Opus #2103) wurden dort für `u = 3` noch nicht weiter getestet. In `chatgpt-m15-theta-vier.md` §4 (nicht gg) gilt für jedes `σ = 1`-Modell `χN ∈ {N_j = 0}` unabhängig von `u` und `ε`. Die kombinierte Signatur `s_τ = (N, ε(o) mod (P*)³)` verschwindet auf `Y_all = Y_pair` (da `E_Y ⊂ (P*)³` und `χ = 0` auf `Y`) und hat sämtliche Zeilen in `U_r` (`u = 3`). Also muss `rang(s_τ) ≤ 3` gelten.

- **Nachgerechnet (`src/u3_eps_ks.py`):** Auf allen **24 Modellen** von `T = (8,5152,32768), B* = 27, σ = 1` (`12` `χ = 1`-Optionen je Modell) findet `KS` mit `u_bound = 3` keine einzige zielabdeckende Auswahl (`killed = 24, max_good = 0, hist = [(0, 24)]`).
- **Gegenprobe `--false-u4` (Rückgabecode 7):** Lockert man `u_bound` auf `4`, überleben 12 von 24 Modellen (`killed = 12, max_good = 96, hist = [(0, 12), (96, 12)]`).

Damit reduziert sich `15.10, k_H = 15, (3,1,2), dim K₀ = 1` (Zeile Nr. 47) von **66 auf 42 Modelle**: `6 + 6` mit `σ = 0` sowie `30` mit `B* = 28, σ = 1`.

### 4.3 Hindernis für `Satz R` bei `ε > 0` (hergeleitet)

In einer reinen Zeile (`ℓ₀ = 0`) gilt `y = 2B + ε = 2(P_b + T_b) + (T_b + S_b)`. Ein Graphpaar trägt `dim E_Y = dim P = 1` (`ker Σ = 0`), ein Dreierblock (`T_b`) trägt `dim E_Y ≤ 3` bei `dim Σ = 1` (`dim ker Σ ≤ 2`), ein Einzelblock (`S_b`) trägt `dim E_Y = 1` bei `dim ker Σ ≤ 1`. Folglich gilt

`dim ker(Σ | E_Y) ≤ 2T_b + S_b ≤ 2(T_b + S_b) = 2ε`.

Für `ε = 0` ist `Σ: E_Y → P` ein Isomorphismus; für `ε > 0` (`(2,0,2): ε = 4`, `(2,1,1): ε = 2`, `(3,1,2): ε = 2`) bricht genau diese Injektivität zusammen, sodass `S`-basiertes `Satz R` / `R4` nicht unmittelbar übertragbar ist (man muss auf `E_Y` selbst statt auf `P` arbeiten).

---

## 5. Verallgemeinertes Ein-Normalen-Lemma für `u ≥ 3`

**Hergeleitet** (Verallgemeinerung von `chatgpt-m15-k0-zwei.md` §6, wo `u = 3, dim K₀ = 2` behandelt wurde):

**Satz.** Sei `u ≥ 3`, und sei jedem `ε ∈ F₂^u \ {0}` ein Unterraum `L_ε ≤ F₂³` mit `dim L_ε ≤ 1` zugeordnet. Hat `K₀ = {f ∈ Hom(F₂^u, F₂³) : f(ε) ∈ L_ε ∀ε}` die Dimension `u − 1` oder `u`, so enthält `K₀` ein von null verschiedenes Ein-Normalen-Feld (Bildrang 1).

**Herleitung.** Wähle eine Basis `e₁, …, e_u` von `F₂^u`. Die Auswertungsabbildung `ev: K₀ → ⊕_{i=1}^u L_{e_i}`, `f ↦ (f(e₁), …, f(e_u))`, ist injektiv. Wegen `dim L_{e_i} ≤ 1` gilt `u − 1 ≤ dim K₀ ≤ dim(⊕_i L_{e_i}) ≤ u`.

- **Fall `dim(⊕_i L_{e_i}) = dim K₀`:** Dann ist `ev` ein Isomorphismus (das umfasst `dim K₀ = u` sowie `dim K₀ = u − 1` mit genau einem `L_{e_i} = 0`). Für jeden Index `j` mit `L_{e_j} = ⟨N_j⟩ ≠ 0` liegt das Feld `f_j` mit `f_j(e_j) = N_j` und `f_j(e_k) = 0` (`k ≠ j`) in `K₀`; es hat `f_j(ε) = ε_j N_j ∈ {0, N_j}`, also Bildrang 1.
- **Fall `dim K₀ = u − 1` und `dim(⊕_i L_{e_i}) = u`:** Schreibe `L_{e_i} = ⟨N_i⟩` (`N_i ≠ 0`). Das Bild `ev(K₀)` entspricht einer Hyperebene `H = {c ∈ F₂^u : Σ_{i∈S} c_i = 0}` mit `S ≠ ∅`, wobei `f_c(e_i) = c_i N_i`.
  - Ist `|S| < u`, wähle `j ∉ S`. Dann liegt `e_j ∈ H`, und `f_{e_j} ∈ K₀` hat Bild `{0, N_j}` (Bildrang 1).
  - Ist `|S| = u` (also `S = {1, …, u}` mit `u ≥ 3`):
    - Gilt `N_i = N_j` für zwei verschiedene Indizes `i, j`, so liegt `e_i + e_j ∈ H`, und `f_{e_i+e_j}(ε) = (ε_i ⊕ ε_j) N_i ∈ {0, N_i}` hat Bildrang 1.
    - Wären `N₁, …, N_u` paarweise verschieden, betrachte `ε = e₁ + e₂`. Wegen `u ≥ 3` liegen sowohl `c = e₁ + e₃` als auch `c' = e₂ + e₃` in `H`. Dann liefert `f_c(ε) = N₁ ∈ L_ε` und `f_{c'}(ε) = N₂ ∈ L_ε`, also `⟨N₁, N₂⟩ ⊆ L_ε`, im Widerspruch zu `dim L_ε ≤ 1`.

In allen Fällen enthält `K₀` ein von null verschiedenes Ein-Normalen-Feld.

**Nachgerechnet (`src/one_normal.py`):** Ergänzend prüft das Skript erschöpfend für `u = 3, 4, 5, 6, 7`, dass bei paarweise verschiedenen `N_i` für kein `S` mit `|S| ≥ 2` die Wertemenge `{f_c(S) : c ∈ H}` in einer einzelnen Geraden liegt (`distinct_Ni_full_eq_bad = 0` für alle fünf `u`). Für `u = 4, dim K₀ = 2` wird das explizite Gegenbeispiel `N = [1, 4, 2, 3]` mit `K₀ = {0, 0b101, 0b1010, 0b1111}` verifiziert (`size = 4, min_normals = 3`).

**Folgerung (unter `Lemma E`, `chatgpt-m15-k0-zwei.md` §2, nicht gg):**
Da `W(V_H) ⊂ K₀ ⊗ P₂(z)` und `h = 5 + dim K₀` surjektiv auf `K₀ ⊗ F` wäre, ist `h = 5 + dim K₀` in allen reinen `Qp`-Zeilen mit `u ≥ 3` und `dim K₀ ∈ {u − 1, u}` ausgeschlossen. Damit gilt **`h ≤ 4 + dim K₀`**:
- `15.10 (3,1,2), (3,2,1)`: `dim K₀ = 3 ⇒ h ≤ 7` (vorher `≤ 8`).
- `15.10 (4,2,2)`: `dim K₀ = 4 ⇒ h ≤ 8` (vorher `≤ 9`); `dim K₀ = 3 ⇒ h ≤ 7` (vorher `≤ 8`).
- `15.10 (4,2,2), dim K₀ = 2`: `h ≤ 7` bleibt offen (Gegenbeispiel `min_normals = 3`).

**Gegenprobe (`--false-u2`, Rückgabecode 7):** Bei `u = 2, dim K₀ = 1` scheitert die Bedingung (`FALSE_U2 bad=21`), genau wie erwartet.

---

## 6. Abgebrochene Ansätze (`Abbruchregel`)

- **`15.10, k_H = 14, (4,2,2), dim K₀ = 2`:** Ohne Ein-Kanal-Gleichung greift weder `KS` mit `F₂⁵` noch `direct4-rest.txt`; es fehlt ein Zweikanal-Register (`h ≤ 7`). Nach Sichtung der Hängestelle gestoppt.
- **`15.10, k_H = 15, (2,0,2), (2,1,1), (3,1,2)` mit `ε > 0`:** Nachweis von `dim ker(Σ | E_Y) ≤ 2ε` (§4.3) zeigt, dass `Satz R`/`R4` über `P` nicht direkt übertragbar ist; bei `(3,1,2)` fällt immerhin `B* = 27, σ = 1` direkt durch `KS` (§4.2).
- **`15.3 (θ ≥ 1)`, `Q1c`, `Qm`, `R3h` gemischt:** Für keine dieser Lagen existiert ein Schlüsselregister, auf dem die neuen 14.3-Werkzeuge (`S*`, Slotcode, Starre, `B″`, `Lemma R`) direkt ausführbar wären (§2).

---

## 7. Nachlauf, Gegenproben und Dateien

Ordner [antigravity-m15-lagebild/](antigravity-m15-lagebild/):
- `run.sh` (POSIX `sh`, `set -eu`, `LC_ALL=C`, `PYTHONSAFEPATH=1`, `mktemp`, `python3 -I`, Rückgabecode `0`, Vergleich gegen `ref/expected.txt`).
- `src/audit_rows.py`: Prüft alle 51 Zeilen von `chatgpt-m15-theta/rows.json` (`16` in Vorberichten ausgeschlossen, `35` offen, `1` volle Zeile allein gegengelesen).
- `src/one_normal.py`: Erschöpfende Prüfung des Ein-Normalen-Lemmas für `u = 3..7`, Gegenbeispiel `u = 4, dim K₀ = 2`, Gegenprobe `--false-u2` (`bad = 21`, Exit `7`).
- `src/r3h_422_close.cpp`: C++17-Exaktprüfer für alle 60 Markierungen in `direct4-rest.txt` (`KS + R4`), Gegenproben `--false-u5` und `--false-r4-44` (beide Exit `7`).
- `src/u3_eps_ks.py`: Unabhängige Python-Kontrolle (kein gemeinsamer Code mit C++) für `Y_all = Y_pair` (11 Tafeln), `KS` auf allen 24 Modellen von `T = (8,5152,32768), B* = 27, σ = 1` (Gegenprobe `--false-u4`, Exit `7`) und die Zeilen `0, 15, 23, 28, 35` aus `direct4-rest.txt`.
- `ref/expected.txt`: Referenzprotokoll (`sh run.sh --write-ref`).

**Voller Nachlauf (nachgerechnet):** gestartet aus `/tmp` mit
```sh
PYTHONSAFEPATH=1 taskset -c 0,1 sh /home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/antigravity-m15-lagebild/run.sh
```
Ergebnis: `REFERENCE_MATCH_OK`, Rückgabecode `0`, Wandzeit `9,878 s` (`user 9,495 s`, `sys 0,366 s`).
