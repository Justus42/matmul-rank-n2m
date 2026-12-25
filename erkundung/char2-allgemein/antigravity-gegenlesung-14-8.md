Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-gegenlesung-14-8 · Gegenlesung der Kette zu Profil 14.8

**Übernommen.** Lesestand: `main` bei Commit `e465cb1` (Merge #2072). Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-14-8.md`. Geändert wird nur diese Datei. Keine Fremdmodelle, keine Subagenten.

## Teil 1: Urteil

### Kurzübersicht

| Bericht | Urteil | Kernbefund |
|---|---|---|
| `opus-14-8-siebener.md` | **trägt mit Präzisierung** | Schlüsse und Code stimmen; DV §6.3 ist übernommen (steht unter `u=4`, nutzt `u=4` dort aber faktisch nicht). `binary.py`-Fehler und `ρ`-Konventionsabweichung zu Dots Text bestätigt. |
| `opus-14-8-sat8.md` | **trägt** (unter den in §0 genannten Eingängen) | Binäre Normalform, Bahnenklassifikation und Abgleich mit den 328 Masken eigenständig schlüssig und nachgerechnet; zwei unabhängige Fassungen des universellen Spanns stimmen überein, `c=3` und `c=4` beide erfasst. |
| `opus-14-8-d2.md` | **trägt mit Präzisierung** | Gemeinsame Auswahl, exakter Stufe-5-Preis, `base[p]` inkl. Dreiern und `search.hpp` (inkl. `Bound 2`, `forbid`, Memoization) sind exakt. Präzisierungen: Übernahme der 20 in DV §8.2 ausgeschlossenen `u=1`-Bahnen, `count≥1` bei `h=6`, und `simrank`-Gegenprobe (nur für vollen Rang garantiert vollständig). |
| `opus-14-8-kopplung.md` | **trägt** (unter den in §0 genannten Eingängen) | `(K1)` und `(K2)` folgen aus `U_r = ker C_Ω` und Brent an jedem Punkt; Fallteilung `B(p_j, φ)` / `R`, Bit-Layouts und `f*`/`z*`-Konstruktionen sind exakt und im Test bestätigt. |

---

### 1. `opus-14-8-siebener.md` (`h = 7`, `D₃` und `c = 4`)

**Urteil:** **trägt mit Präzisierung** (relativ zu den übernommenen Eingängen in §0).

- **(a) Vollständigkeit der Fallaufteilung.**
  - **Übernommen / hergeleitet:** Für `h = 7` und `dim V_sat = 7` zerfallen die 1456 `F₄`-Masken aus `chatgpt-14-8-d-vier/register/f4-high.txt` (Sättigungszuwachs 2) in 1312 `D₃`-Masken, 8 `D₂`-Masken (gleicher Außenpunkt) und 136 `D₂`-Masken (verschiedene Außenpunkte); Summe `1312 + 8 + 136 = 1456`. **Nachgerechnet:** `f4-high.txt` enthält genau 1456 Zeilen mit Zuwachs 2 und 328 mit Zuwachs 3.
  - **Hergeleitet:** `c ≥ 3` folgt bei `h = 7` aus der Injektivität von `L(z) = z₀L₀ + z₁L₁ : V/H₀ → (F₂²)²`, also `dim(V/H₀) ≤ 4` und `c = dim H₀ ≥ 7 − 4 = 3`. Für `u = 1` wird `c = 4` unter Rückgriff auf `codex-14-8-schluss.md` §2 ausgeschlossen; für `u = 2` laufen `c = 3` und `c = 4` durch.
  - **Nachgerechnet (eigene Probe):** Für alle sieben Residualtafeln von DV (7) wurde `B*` direkt aus `ker(eq)` und `p × Gx = 0` neu bestimmt:
    - `same-7-7 (0,0)`: `B* = 23`;
    - `diff-3-5 (0,0)`: `B* = 23`, `(4,0)`: `B* = 22`, `(0,2)`: `B* = 22`, `(4,2)`: `B* = 21`;
    - `diff-3-7 (0,0)`: `B* = 23`, `(4,0)`: `B* = 22`.
    Damit fallen die vier Residualtafeln mit `α ≠ 0` oder `β ≠ 0` tatsächlich unter `B* < 23`.
  - **Präzisierung (übernommene Vorgängerstelle):** Wie `siebener` §0 selbst offenlegt, steht DV §6.3 unter der Überschrift `u = 4`. Bei der Gegenlesung von DV §6.3 zeigt sich allerdings, dass die Herleitung der Normalform (7) dort nur `V_H = V_sat`, `dim V_sat = 7`, `D₂`, `canonical.py` und die Basisverschiebungen `F_i → F_i + G₅/G₆` benutzt, also faktisch nicht `u = 4`. Dennoch bleibt die Vollständigkeit von DV §6.2–6.3 und des `F₄`-Registers `f4-high.txt` ein übernommener Eingang.
  - **Hergeleitet:** Die `A1`/`A2`-Aufteilung in §2 ist vollständig: Da `K₀ = 0`, sind die `δ_b : F₂² → p_b^⊥` über alle Zusatzblöcke gemeinsam injektiv. Entweder hat ein Block Rang 2 (`A1`), oder zwei Blöcke haben Rang 1 mit verschiedenen Kernen (`A2`). Da der `2×2`-Minor von `L` auf den Rang-eins-Erzeugern bei `ω` nicht verschwindet, gibt es `i ≠ j` mit `L₁(G_i) ≠ 0` und `L₂(G_j) ≠ 0`. Das erzwingt `p_b ≠ a_i, d_b = p_b × a_i`, `p_c ≠ a_j, d_c = p_c × a_j`. Das innere `GL₂` normiert `L₁(G_i) = z₀`, sein Stabilisator `{I, (z₀, z₁) ↦ (z₀, z₀+z₁)}` schickt `L₂(G_j)` auf `{z₀, z₁}`. Für `w ∈ F₂³` mit `p ⊥ d ≠ 0` ist `p × w ∈ {0, d}` äquivalent zu `w ⊥ d`.

- **(b) Herleitung der Filter.**
  - **Hergeleitet:** Im universellen Zielspann (`lift.cpp`, §4(a)) werden alle reinen Produkte, alle verträglichen Blockprodukte und alle `Ω`-Kandidaten der Zweikanalform aufgespannt; das ist notwendig unabhängig von Blockanzahl, `u` und `j`. Die Redundanz von `ℓ·T₂ = 0` (§10, `lT`) ist korrekt: Da `L(z)` über `F₂(z)` Rang 2 hat, erzwingt `ℓ·(L₁T₁ + L₂T₂) = 0` für alle `G ∈ V_H` sowohl `ℓ·T₁ = 0` als auch `ℓ·T₂ = 0`.
  - **Hergeleitet:** Die Normalenkonsistenz (`normal-inconsistent`, §4(b)) bei `r_τ = 19` ist notwendig, weil auf `Y` stets `p_t × p_t = 0` gilt und daher `∑_{t∈Ω} N_t η_t(G_k(v*)) C_t[(j, x)] = e_j × G_k(v*) e_x` gilt; jede lineare Relation der `s(τ_{j,x})` muss also die rechten Seiten mitannullieren.
  - **Präzisierung (`lift.cpp`):** Im Konstruktor von `Lifter` wird `xi_ok` nur gesetzt, wenn die 15 Zeilenformen von `H(v*)` bei `v* = (1, α)` Rang 14 haben; andernfalls wird der `ξ`-Test sicher abgeschwächt. Außerdem erlaubt `lift.cpp` den Blocktyp `ty = 3` (Dreier) auch bei leerem `W_p*`, was eine zulässige Relaxation ist.
  - **Hergeleitet:** Die Verschiebungsreduktion `C.shiftred(M) != M` in `gen.cpp` (Zeilen 101 und 135) ist korrekt: Alle erlaubten Modellverschiebungen lassen die Rang-eins-Erzeuger `G_j` (`j ≥ k`) unverändert, sodass `shiftvec(M') = shiftvec(M)` gilt; die Verschiebungsorbits sind affine Unterräume und Automorphismen des Modells, die `A1` und `A2` erhalten.
  - **Hergeleitet (Bestätigung §7.1 und §7.3):**
    - In `codex-14-8-schluss/binary.py` Zeilen 104–113 iteriert `for col, value in enumerate(v):` weiter über die alte Listenreferenz `v`, nachdem `v = [...]` neu zugewiesen wurde. `twopoint.py` Zeile 266–267 liest korrekt `v[col]` über `range(width)`. (Ohne Auswirkung auf `codex`' `linear.py`-Ausschlüsse, da der Syzygientest dort ohnehin keinen Raum entfernte.)
    - In `chatgpt-a2-webs-f2.md` §5 lauten `(F2)` und `χ` tatsächlich `φ(B_{t,0}) ≠ 0 ⇒ A_{t,1} ∈ ⟨p⟩`, `φ(B_{t,1}) ≠ 0 ⇒ A_{t,0} ∈ ⟨q⟩` und `χ_t = φ(B_{t,0})(N·A_{t,0}) + φ(B_{t,1})(N·A_{t,1})`. Wegen `ρ_t(z) = B_tᵀ J₂ z = B_{t,1} z₀ + B_{t,0} z₁` sind die Indizes gegenüber `ρ_t(z) = B₀ z₀ + B₁ z₁` vertauscht; `twopoint.py` Zeilen 242 und 247 verwenden die in `(B₀, B₁)` korrekte Paarung.

- **(c) Kodierung und Stichproben.**
  - Gelesen: `models.py`, `common.hpp`, `gen.cpp`, `lift.cpp`, `twopoint.py`, `ref/summary.txt`, `ref/gegenproben.txt`, dazu `codex-14-8-schluss/binary.py`.
  - **Nachgerechnet:**
    - `PYTHONSAFEPATH=1 python3 -B twopoint.py` (0,15 s): zeichengleich mit `ref/twopoint.txt`.
    - `PYTHONSAFEPATH=1 python3 -B twopoint.py -codex` (0,27 s): zeichengleich mit `ref/twopoint-codex.txt`.
    - Auswertung aller `c = 4`-Einträge in `ref/lift-*.txt`: `diff-3-5` (4), `diff-3-7` (8), `same-7-7` (72) — zusammen 84 Tafeln, alle 84 erreichen den universellen Spann und den `u=2`-Ausgaberang, 0 bestehen den Punktpreis bei `u=2` oder `u=1`.

---

### 2. `opus-14-8-sat8.md` (`h = 7`, `dim V_sat = 8`)

**Urteil:** **trägt** (unter den in §0 offengelegten Eingängen: DV §2, `siebener` §2/`A1`–`A2` und §4(a)).

- **(a) Vollständigkeit der Fallaufteilung.**
  - **Hergeleitet:** Aus `ker φ = ∑ B_p` (dim 13), `V_sat ∩ (A⊗φ) = A⊗φ` und `H(v) ∩ (A⊗φ⊗F) = 0` folgt `W₅ := V_sat|X₀` (dim 5), `H(v)|X₀ = W₅ ⊗ F` und `dim T₀ = 15 − 13 = 2` (binär). Die Koordinatenabbildung `x ↦ (F₀x, …, F₄x, φ(x))` bettet `X` als `{(y, s) ∈ A⁵ × F₂ : τ_k(y) = c_k s}` ein. Bei `h = 7` gilt `dim(V_H ∩ (A⊗φ)) = 7 − 5 = 2`, also `E ⊗ φ`, mit Residuum `c ∈ F₂² / τ(E⁵)`. Das ist vollständig für `h = 7`, `dim V_sat = 8`, und deckt `j = 2` und `j = 3` zugleich ab.
  - **Hergeleitet:** Die Formel `dim B* = 30 + dim M − ∑_p dim(pᵀM)` stimmt: `dim B_p = 5 − dim(pᵀM)`, die eindeutige Fano-Quadrikrelation gibt `dim B* = ∑_p dim B_p − dim(⋂_p B_p)`, und `⋂_p B_p` ist der Kern der `6×5`-Matrix zu `M`, hat also Dimension `5 − dim M`.
  - **Hergeleitet:** Der Test auf generischen Rang 3 über `τ₁ + z τ₂` bei einer Nullstelle von `z⁷ + z + 1 = 0` ist exakt, weil die `3×3`-Minoren Grad `≤ 3` haben.
  - **Hergeleitet:** In `gen.cpp` werden für `I-5-0` (44) und `II-2-0` (56) auch die `c = 4`-Tafeln erzeugt und mitgeprüft; der Ausschluss am universellen Spann hängt also weder an `u`, `c = 3` noch an Dots `(F2)`/`χ` (und damit auch nicht an der Indexkonvention aus `siebener` §7.3). Die Rank-eins-Minorbedingung bei `ω` für `ro = {5, 6}` gilt, weil `span(G₅, G₆) = E ⊗ φ` nur Operatoren vom Rang `≤ 1` enthält und `H(ω)` keinen Nichtnulloperator vom Rang `≤ 2` besitzt.

- **(b) Herleitung der Filter.**
  - **Hergeleitet:** Die Modellverschiebungen in `models8.py` Zeilen 65–76 (`b ∈ E⁵` mit `τ_k(b) = 0`) erhalten `τ(y + bs) = cs` und lassen `G₅ = e₁φ, G₆ = e₂φ` fest; wie bei `siebener` ist `shiftred(M) != M` damit exakt.
  - **Übernommen / nachgerechnet:** Der Ausschluss beruht schon allein auf dem universellen Spann (11276 Tafeln, `ref/compare.txt`: volle Übereinstimmung zwischen `lift.cpp -ulog` in 14 Koordinaten und der unabhängigen Fassung `universal.py` in 16 Koordinaten mit `A₂`-Parametrisierung).

- **(c) Kodierung und Stichproben.**
  - Gelesen: `normal.py`, `dvcheck.py`, `ec.py`, `models8.py`, `universal.py`, `ref/summary.txt`, `ref/compare.txt`.
  - **Nachgerechnet:**
    - `PYTHONSAFEPATH=1 python3 -B normal.py` (49,14 s): zeichengleich mit `ref/normal.txt` (Bahnen I und II bestätigt).
    - `PYTHONSAFEPATH=1 python3 -B ec.py` (0,09 s): zeichengleich mit `ref/ec.txt` (7 Klassen von `(M, E, c)`).
    - `PYTHONSAFEPATH=1 python3 -B dvcheck.py ../chatgpt-14-8-d-vier/register/f4-high.txt` (2,79 s): zeichengleich mit `ref/dvcheck.txt` (328 Masken: 8 in I, 320 in II, 0 außerhalb).

---

### 3. `opus-14-8-d2.md` (`h = 7` mit `D₂`, `h = 6` mit `(2,2,1)` und Rest `(2,2,2)`)

**Urteil:** **trägt mit Präzisierung** (relativ zu `codex-14-8-schluss.md`, `opus-14-8-siebener.md` und dem `h6-orbits.tsv`-Register).

- **(a) Vollständigkeit der Fallaufteilung.**
  - **Nachgerechnet (Abgleich):** `codex-14-8-schluss/ref/linear.txt` testet für `u = 2` alle 47 Bahnen aus `h6-orbits.tsv` (35 scheitern schon ohne Suchgrenze an `output_spaces`, 0 haben `passing_block_sets > 0` und `passing_point_prices == 0`). Genau die 12 verbleibenden `u = 2`-Bahnen werden in `opus-14-8-d2/ref/h6-tables.txt` getestet. Für `u = 1` enthält `h6-orbits.tsv` 27 Bahnen mit `u1 = 1`, die alle 27 getestet werden.
  - **Präzisierung 1 (`h = 6, u = 1`):** Die übrigen 20 Bahnen von `h6-orbits.tsv` werden für `u = 1` nicht in `d2` neu gerechnet, sondern aus DV §8.2 (gelockerter lokaler Preis mit `Y_all`, laut DV ohne getroffene Zustandskappe) übernommen.
  - **Präzisierung 2 (`count ≥ 1`):** `h6inst.py` Zeile 393 startet bei `count = 1` (`range(1, 5 - u)`), verlangt also mindestens einen nichtreinen Zusatzblock. Das ist konsistent mit DV §§5 und 8.1 (der reine lineare `h = 6`-Zweig ist ausgeschlossen), bleibt aber ein übernommener Eingang.
  - **Hergeleitet:** Für `h = 7, D₂` decken die Passlisten aus `siebener` (`same-7-7`: 1872, `diff-3-5`: 252, `diff-3-7`: 240) alle Tafeln ab, die überhaupt eine `PASS`-Zeile bei `u = 2` oder `u = 1` hatten.

- **(b) Herleitung der Filter (insbesondere Punktpreis und gemeinsame Auswahl).**
  - **Hergeleitet (gemeinsame Auswahl, `d2` §1):** Für jedes `S ⊆ Ω` gilt: `W_p(cl(S)) = W_p(S)` (da `W_p(S)` von Kandidaten in `S ⊆ cl(S)` erzeugt wird), sodass das Ersetzen von `S` durch `cl(S)` die Kostenbedingung unverändert lässt und den `v`-Rang höchstens erhöht. Die Bedingung 3 (Produktrang `≥ 19 + u`) wird in der Suche weggelassen (Relaxation).
  - **Hergeleitet (exakter Punktpreis und Buchführung, `d2` §§1, 4):** Aus `d_p ≤ h_p + u` und `h_p ≥ 0` folgt `lower_p := max(0, d_p − u) ≤ h_p`, also `∑_p lower_p ≤ ∑_p h_p = 27 − u`. Aus `h_p ≤ dim W_p* + b_p + frei_p` mit `∑_p frei_p = 4 − u − |Blocksatz| = padding` folgt `∑_p max(0, lower_p − dim W_p* − b_p) ≤ padding` und `d_p ≤ dim W_p* + b_p + padding + u`.
  - **Grenzfall (hergeleitet, Dreier `C₃` in `base[p]`):** In `h6inst.py` Zeile 352 und `simul.cpp` Zeile 378 steht `base[p] = dim W_p* + b_p`, obwohl ein Dreier zwei nichtreine Kosets (`first`, `second`) zu `Y'` beisteuert. Die Formel ist dennoch exakt: Haben ein Punkt `p` genau `k_P` Graphpaare, `k_C` Dreier und `k_S` Einzelblöcke, so liefern Graphpaare und Dreier zusammen `k_P + k_C` unabhängige reine Richtungen in `B_p ⊆ W_p*` (also `k_P + k_C ≤ dim W_p*`). Jeder Graphpaarblock trägt 1, jeder Dreier 2 und jeder Einzelblock 1 zur lokalen Pfaddimension `dim π(Y_p)` bei. Daher `dim(π(Y_p) mod O_p) ≤ dim π(Y_p) ≤ k_P + 2 k_C + k_S = (k_P + k_C) + (k_C + k_S) ≤ dim W_p* + b_p + frei_p`.
  - **Hergeleitet (`search.hpp`, Exaktheit der Suche):**
    - *Verzweigung und verbotene Geschwister:* Solange `rk(v(C)) < need = I.N`, gibt es `φ ≠ 0` mit `φ(v) = 0` auf `C`; jede Lösung mit vollem Rang `N` trifft `{t : φ(v_t) = 1}`. Nach Abarbeiten von `cl(C ∪ {t})` darf `t` in späteren Geschwistern verboten werden (`F`).
    - *Memoization:* Zeile 120 speichert `key(s.C) + key(F)`. Da `s.d[p]` für `p ∈ cpts` durch `C` eindeutig bestimmt ist (und `0` für `p ∉ cpts`), ist der Zustand `(C, F)` eindeutig; im Entscheidungsmodus `mode = 0` bricht die Suche bei der ersten Lösung ab.
    - *Schranke 1:* Wegen Monotonie von `cost` muss jeder spätere Kandidat schon allein von `C` aus bezahlbar sein.
    - *Schranke 2 (`Bound 2`, Zeilen 139–164):* `rem = limit − cst` und `top = min(cap_p, max(max(d_p, lp_p), u) + rem)` sind eine gültige Obergrenze für `d*_p`. Wichtig bei der Codeprüfung: `L2` in Zeilen 156–158 bildet den **Spann aller** bezahlbaren Kandidaten mit demselben Restwert `w` modulo `base` (nicht bloß eines einzelnen Kandidaten!). Deshalb greift Subadditivität der Dimension: `dim v(S*) ≤ rk(base) + ∑_{w ∈ R} dim(span{v_i : res_p(i)=w} mod base)` für `|R| ≤ 2^room − 1`.
  - **Präzisierung 3 (`simrank`):** Wie `opus-14-8-kopplung.md` §5 bereits korrekt anmerkt, senkt `-fault=simrank` in `search.hpp` den Zielrang auf `N − 1`; die Verzweigung über `ker(v(C))` ist aber nur für vollen Rang `N` vollständig. Die regulären Läufe rechnen alle mit vollem Rang `N`, kein Ausschluss ist betroffen.
  - **Hergeleitet (`h6inst.py`):** Die Deduplizierung der Zweierschlüsselräume (`a ^ b > b or a ^ b not in groups`, Zeile 279–280) trifft jeden 2D-Raum genau einmal. Die `error`-Kodierung für `first`, `second`, `first ^ second` und Dreier stimmt mit `right_equations(p, p)` und `quadratic` überein (`z₀ W₄ = z₁ W₅` liefert `p × G₄(y) = p × G₅(x)`).

- **(c) Kodierung und Stichproben.**
  - Gelesen: `search.hpp`, `h6inst.py`, `h6sim.cpp`, `simul.cpp`, `ref/h7-summary.txt`, `ref/h6-summary.txt`, `ref/h6-tables.txt`, `ref/h6-codex.txt`, `ref/gegenproben.txt`, dazu `codex-14-8-schluss/linear.py` und `ref/linear.txt`.
  - **Nachgerechnet:**
    - `PYTHONSAFEPATH=1 python3 -B h6inst.py ../codex-14-8-schluss/data/h6-orbits.tsv ref/h6sim.txt` (19,53 s): zeichengleich mit `ref/h6-verify.txt` (alle 11 Zeugen bestätigt).
    - Eigenständiger Brute-Force-Vergleich gegen `search.hpp` auf zufälligen kleinen Instanzen (alle nichtleeren Teilmengen durchprobiert; `n ∈ [7,12]`, `N ∈ [3,6]`, `dim_loc ∈ [2,4]`, enge `cap`/`base`/`padding`/`lp`, sowohl Paar- als auch 7-Punkt-Masken): `mode2`: 2100/2100 identisch; `mode0`: 218/218 identisch (78 pass, 140 fail).

---

### 4. `opus-14-8-kopplung.md` (`h = 6`, `(2,2,2)`, gemeinsame zweite Relation `μ`)

**Urteil:** **trägt** (unter den in §0 genannten Eingängen: `codex-14-8-schluss.md` §§3–4 und `opus-14-8-d2.md` §§1, 3–6).

- **(a) Vollständigkeit der Fallaufteilung.**
  - **Hergeleitet:** Alle 11 Ausgaberäume mit `d2`-Zeugen haben `k = dim⟨z⟩ = 1 < u = 2` und `N = r_τ + 1 = 19`. Die übrigen 49 der 60 Ausgaberäume in den drei offenen Tafeln fallen schon bei `d2`. Die vier Duplikat-Räume (`12, 31` wie `11`; `25` wie `9`; `29` wie `7`) erben die Entscheidung aus identischen verdoppelten Instanzen.
  - **Hergeleitet (Vollständigkeit von `cases()`):** Für jedes Paar `(S, μ)` mit `U_r = ⟨z, μ⟩` gibt es genau einen ersten Kettenpunkt `p_j`, an dem `μ` lokal auf `S` ist (d. h. `μ_t = φ(ρ_{p_j}(t))` für ein `φ ∈ L_{p_j}*`), oder keinen solchen Punkt (Fall `R`). Wegen `(K1)` können `μ = 0` und `μ = z` auf `S` nicht vorkommen; `canon = min(mu, mu ^ keys)` und `not any(canon)` in `kopplung.py` Zeilen 164–166 streichen exakt nur `μ = 0` und `μ = z` auf dem gesamten Kandidatensatz und identifizieren `μ` mit `μ + z` (was `(K1)`, `(K2)` und Lokalität an jedem Punkt erhält, da `z` in `v` und allen lokalen Zeilen steht).

- **(b) Herleitung der Filter: folgen `(K1)` und `(K2)` an jedem Punkt aus der Lage von `U_r`?**
  - **Hergeleitet — ja.** Sei `U_r = ker C_Ω` (`dim U_r = 2`). Für jeden Vektor `λ ∈ U_r^⊥ = im(C_Ω)` gibt es `M ∈ E` mit `λ_t = C_t(M)` für `t ∈ Ω`.
    - Aus Brent `∑_{t∈Ω} λ_t P_t + ∑_{t∈Y} C_t(M) P_t = τ(M)` folgt nach Zielprojektion modulo `Y'` und wegen `λ·z = λ·μ = 0` für `λ ∈ U_r^⊥`: `dim⟨(s_t, z_t, μ_t) : t ∈ Ω⟩ = r_τ + dim U_r = r_τ + 2 = N + 1` — das ist **`(K1)`**.
    - Nach Anwendung der Pfadabbildung `π` (mit `ker π = τ(E)`) gilt `∑_{t∈Ω} λ_t π(P_t) = ∑_{t∈Y} C_t(M) π(P_t) ∈ π(Y)`. Projektion modulo `O_p` (alle vollen reinen Pfade und gewählten Blockpfade an `q ≠ p`) schickt das Bild von `U_r^⊥` in `(π(Y_p) + O_p)/O_p`, dessen Dimension `h_p := dim(π(Y_p) mod O_p)` erfüllt:
      - `∑_p h_p ≤ dim π(Y) = 27 − u` (denn eine Vereinigung lokaler Basen von `π(Y_p)` modulo `O_p` ist in `π(Y)` linear unabhängig: verschwindet eine Linearkombination, liegt ihr `p₀`-Anteil in `O_{p₀}`, also verschwinden seine Koeffizienten);
      - `h_p ≤ dim π(Y_p) ≤ dim W_p* + b_p + frei_p` (wie oben bei `d2`, auch mit Dreiern).
    - Da die lineare Abbildung `A_p : F₂^Ω → V_p × F₂²`, `λ ↦ (∑_t λ_t Pfad_p(t), λ·z, λ·μ)`, auf `U_r^⊥` (Kodimension 2 in `F₂^Ω`) den zweiten und dritten Anteil zu null schickt und im ersten Anteil höchstens Dimension `h_p` erreicht, liefert der Rangsatz:
      $$\operatorname{rk}(A_p) = \dim\langle (\operatorname{Pfad}_p(t), z_t, \mu_t) : t \in \Omega \rangle \le h_p + \dim(F_2^\Omega / U_r^\perp) = h_p + 2$$
      mit **demselben** `μ` an allen sieben Punkten — das ist **`(K2)`**.
  - **Hergeleitet (Nicht-Lokalitäts-Gadget `f*` und Fall `R`):** Ist `μ` an `p ∈ forced` auf `S` nicht lokal, so liegt die Spalte `(μ_t)_{t∈S}` nicht im Spaltenraum der Matrix `[ρ_p(t)]_{t∈S}`, also erhöht sich die lokale Dimension um genau 1; das Weglassen des `μ`-Bits und Hinzufügen von `f*` (neues Ausgabebit `1 << (n_out + 1)`, neues lokales Bit `1 << 170` genau an `p ∈ forced`) erzwingt exakt `dim⟨ρ_p(t) : t ∈ S⟩ + 1`. In Fall `R` (`len(forced) == 7`) erhält `S` mit genulltem `μ`-Bit bereits Rang `n_out` (Projektion von `(K1)`), und `z* = (1 << n_out, 1 << mubit, …, 1 << mubit)` hebt den Rang auf `n_out + 1` und jede der sieben lokalen Dimensionen um genau 1.
  - **Kleine Anmerkung (keine Lücke):** `kopplung.py` kodiert `mubit = 162 + visible` (= `163` für `visible = 1`) und `newbit = 170` fest ein; in `h6inst.py` nutzt `path(word)` genau die Bits `0..161` und der Schlüssel (`visible = 1`) Bit `162`. Eine Bitkollision tritt nicht auf.

- **(c) Kodierung und Stichproben.**
  - Gelesen: `kopplung.py`, `kopplsim.cpp`, `ref/summary.txt`, `ref/tables.txt`, `ref/witness.txt`, `ref/check.txt`, `ref/gegenproben.txt`.
  - **Nachgerechnet:**
    - `PYTHONSAFEPATH=1 KOPPLUNG_MODE=check python3 -B kopplung.py ../codex-14-8-schluss/data/h6-orbits.tsv ../opus-14-8-d2/ref/h6sim.txt` (3,21 s): zeichengleich mit `ref/check.txt` (alle 11 Zeugenhüllen scheitern an einem einzelnen Punkt, unabhängig von `search.hpp`).
    - Eigenständiger Zufallstest von `kopplung.cases()` auf synthetischen Instanzen (`n_out = 5`, `visible = 1`, `n ≤ 10`): 103 von 103 zufällig gezogenen `(S, μ)`-Paaren mit `(K1)` wurden von mindestens einem Fall aus `cases()` mit denselben oder kleineren lokalen Dimensionen reproduziert.

---

## Teil 2: Was sich ergibt

1. **Übertragung der Kopplung auf `fable-m15-q-merkmal.md` §4 (`H2′`) — vermutet.** In `H2′` (`u = 3`, 54 Modelle mit `σ = 1`) ist `U_r` der zweidimensionale Spann der `K₀`-Zeilen plus eine unbekannte dritte Zeile `f ∈ F₂^Ω`, und `𝒵 / Λ(A⊗V)` hat Dimension 2. Formal spielt `f` dieselbe Rolle wie `μ` in `kopplung` §1: Dieselbe Zeile `f` muss `C_Ω f = 0` erfüllen, *beide* neuen Formklassen auf den `χ = 0`-Stellen über `m_1(z)·f_t, m_2(z)·f_t` speisen und in einem anschließenden lokalen Preis an allen sieben Punkten gemeinsam erscheinen (`dim⟨Pfad_p, K₀, f⟩ ≤ h_p + 3`). **Wichtiger Unterschied:** Da `fable-m15-q-merkmal.md` bisher nur einen universellen Zielspanntest (ohne Stellenauswahl) benutzt, greift die bloße Kandidatenverdopplung `(t, 0), (t, 1)` dort noch nicht. Die übertragbare Idee ist eher das Gegenstück zur Fallteilung `B(p_j, φ)`: `m_1(z), m_2(z)` vorab als feste Kopplungsparameter zu wählen, die `f_t` auf den `χ = 0`-Stellen eindeutig festlegen (mit linearer Unabhängigkeit von `f` gegen `K₀`), oder das `Q`-Merkmal erst mit einer Stellenauswahl und lokalem Pfadpreis zu kombinieren.

2. **Exakter Stufe-5-Preis als billiger Vorfilter bei `m = 15` (`H1′`) — vermutet.** Bei `14.8` entfernte allein der Übergang vom gekappten zum exakten Punktpreis sieben der 27 `u = 1`-Tafeln und zwei der 12 `u = 2`-Tafeln (`d2` §4) sowie alle 84 `c = 4`-Tafeln (`siebener` §4(c)). Bei den zwei offenen `B* = 28`-Tafeln von `m = 15` (`H1′`) könnte die Verbindung der in `fable-m15-q-merkmal.md` §4 vermuteten Farbzerlegung `P = ⊕ P^{(v)}` mit der Sucharchitektur `search.hpp` (samt `Bound 2` und verbotenen Geschwistern) früher trennen als der reine Zielspanntest.

3. **Engster verbliebener Prüfstein für 14.8 — vermutet.** Die vier Opus-Berichte tragen innerhalb ihrer übernommenen Rahmen. Um die Gesamtaussage für 14.8 ohne ungeprüfte Vorgänger zu festigen, wären die gezieltesten nächsten Gegenlesungen: (i) die Vollständigkeit von DV §2 (`1456 + 328` `F₄`-Masken) und DV §6.3 (Gültigkeit von `canonical.py` / Normalform (7) ohne `u = 4`), sowie (ii) `codex-14-8-schluss.md` §2 (`c = 4` bei `u = 1`, `h = 7`) und der in DV §8.2 liegende Ausschluss der 20 nicht in `d2` wiederholten `h = 6, u = 1`-Bahnen.

---

## Nachweis der durchgeführten Läufe

Alle Stichproben liefen am 25.12.2026 mit `PYTHONSAFEPATH=1` und endeten mit Rückgabecode 0:

- `opus-14-8-siebener`: `twopoint.py` (0,15 s) und `twopoint.py -codex` (0,27 s) — zeichengleich mit `ref/`.
- `opus-14-8-sat8`: `normal.py` (49,14 s), `ec.py` (0,09 s), `dvcheck.py` (2,79 s) — zeichengleich mit `ref/`.
- `opus-14-8-d2`: `h6inst.py ... ref/h6sim.txt` (19,53 s) — zeichengleich mit `ref/h6-verify.txt`.
- `opus-14-8-kopplung`: `KOPPLUNG_MODE=check kopplung.py ...` (3,21 s) — zeichengleich mit `ref/check.txt`.
- Eigene Kurzskripte (ohne Repo-Änderung): `B*` für alle 7 `D₂`-Residualtafeln von DV (7), Abgleich von `codex-14-8-schluss/ref/linear.txt` gegen `opus-14-8-d2/ref/h6-tables.txt`, Auswertung der 84 `c = 4`-Tafeln in `opus-14-8-siebener/ref/lift-*.txt`, Brute-Force-Vergleich gegen `search.hpp` (2100 `mode2`, 218 `mode0`) und Vollständigkeitstest von `kopplung.cases()` (103/103 gültige `(S, μ)`-Paare).

Nicht neu ausgeführt wurden die langlaufenden Gesamtläufe (`run.sh` der vier Ordner), die laut Auftrag bereits vom Begleitchat reproduziert wurden.
