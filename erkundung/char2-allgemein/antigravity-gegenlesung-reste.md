Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Restberichte (`antigravity-gegenlesung-reste`)

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-reste.md`. Lesestand: `main` bei `4a44ff8` (Merge von Pull Request #2111).

Gegengelesen wurden:
- **Teil A:** `erkundung/char2-allgemein/chatgpt-14-3-h4-nichtbinaer.md` sowie der zugehörige Ordner `chatgpt-14-3-h4-nichtbinaer/`.
- **Teil B:** `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei.md` sowie der zugehörige Ordner `opus-14-3-h6-theta-zwei/`.
- **Teil C:** `erkundung/char2-allgemein/chatgpt-m15-u-vier.md` sowie der zugehörige Ordner `chatgpt-m15-u-vier/`.
- **Bezüge:** `chatgpt-14-3-theta-zwei-binaer.md`, `antigravity-gegenlesung-theta-zwei.md`, `chatgpt-14-3-h6-sechzehn.md`, `chatgpt-14-3-h4.md` (§8) und `opus-theta-zwei-allgemein.md` (§§2–3).

Kennzeichnung jeder Aussage: *hergeleitet* (eigene Herleitung), *nachgerechnet* (eigener Programm- oder Datenabgleich), *übernommen* (aus dem Repo ohne Neubeweis übernommen), *vermutet* (nur in Teil 2).

## Übersicht der Urteile

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | Teil A §§1.1, 2: stärkerer Codepreis nichtbinär, Koeffiziententypen inkl. Grad ≥ 2 | **trägt mit Präzisierung** |
| (b) | Teil A §3: affine Rechtskarten und beide Preise für reine Punktwerte | **trägt mit Präzisierung** |
| (c) | Teil A §4: Verdrehungsschnitt (D1)/(D2), Kreuzdefekte, gemeinsamer Schnitt | **trägt mit Präzisierung** |
| (d) | Teil A §§5–6: Lift bei `h = 5, k = 0`, Symmetrien, Bilanz und LIMIT-Behandlung | **trägt** |
| (e) | Teil B §§3.1–3.2: Übertrag von Satz L, K-Schnitt, B′ auf H6, Zahl aktiver Ω | **trägt mit Präzisierung** |
| (f) | Teil B §§4.1–4.2: ausgeschlossener Labeltyp und Restregister („ungesättigt“) | **trägt mit Präzisierung** |
| (g) | Teil B §5: nichtbinärer Teil und Abgrenzung | **trägt mit Präzisierung** |
| (h) | Teil C §2: gemeinsamer Preis (R4) und Signaturen der Ω | **trägt** |
| (i) | Teil C §§3–4: Preis reiner Teilräume und vollständiger Lift bei `B* = 26, 28` | **trägt mit Präzisierung** |
| (j) | Teil C §5: Zielrangtest bei `B* = 27` und Vollständigkeitsgrenze | **trägt mit Präzisierung** |
| (k) | Stichprobenprüfung der Programme und Daten (A, B, C) | **trägt** |

Keine der drei Untersuchungen weist eine sachliche Lücke auf, die einen der berichteten Ausschlüsse oder das Restregister umwerfen würde. Die Präzisierungen betreffen genaue Geltungsbereiche, eine Begriffstrennung (`Σ k_c` vs. `Σ κ_c`), eine zu weit gefasste Berufung auf Satz M, kleinere Formulierungen und einen konservativen bzw. implizit geschützten Programm-Randfall.

---

## Teil 1: Urteil

### Teil A: `chatgpt-14-3-h4-nichtbinaer.md`

#### (a) Stärkerer Codepreis (§1.1) und Koeffiziententypen (§2) — trägt mit Präzisierung

- **Stärkerer Codepreis nichtbinär (hergeleitet).** Für jede reine Punktrelation `Σ_p p ⊗ w_p = 0` in Farbe `c` gilt `p ∧ ℰ(w_p) = 0` über `F = F₂(z)`, also `ℰ(w_p) = p ⊗ α_p` mit `α_p ∈ N` (wegen `U ⊆ A ⊗ N` aus `M_f = N`). Da die sieben `p²` über `F₂` (und damit auch über `F`) nur die eine Relation `Σ_p p² = 0` erfüllen, stimmen alle `α_p` mit einem gemeinsamen `α ∈ N` überein.
  - Falls `α ≠ 0`: Aus `p ⊗ α ∈ ℰ(X)` für alle sieben `p` folgt `A ⊗ ⟨α⟩ ⊆ U`. Mit einer linearen Sektion `j: A ⊗ ⟨α⟩ → X` gilt `w_p = j(p ⊗ α) + k_p` (`k_p ∈ K₂`). Wegen `Σ_{p≠0} p_i p_l = 0` über `F₂` folgt `Σ_p p ⊗ k_p = 0`, also ist `k_p = k_* + T(p)` affin (vier Parameter über `K₂`). Somit hat `{w_p}` Rang höchstens vier, während sechs der sieben `p ⊗ w_p` unabhängig sind; Ergänzung zur reinen Basis erzwingt `β_c - w_c ≥ 2`. Diese Herleitung nutzt weder Binarität von `ℰ` noch eine Modulstruktur von `U`.
  - Falls `α = 0`: Alle nichtnulligen `w_p` liegen in `K₂` (`k = dim K₂ ≤ 2` aus `k_H = 12, m = 14`, übernommen). Lemma S (`f₁ ≤ 1`) gilt unabhängig von der Binarität von `ℰ`, verbietet also zwei verschiedene Punkte mit demselben `k ∈ K₂ \ {0}`. Höchstens drei paarweise verschiedene Nichtnullwerte aus `K₂` summieren sich höchstens als `k₁ + k₂ + (k₁ + k₂) = 0`, was `p₁ = p₂ = p₃` erzwingen würde. Folglich existiert keine nichttriviale gruppierte reine Punktrelation, und mit `0 ≤ β_c - w_c ≤ 1` in allen Eingangszeilen (übernommen) folgt `ρ = 0`.
  - Der Griesmer-Schluss (`Δ = β + ρ - 14 = 9`, Mindestgewicht ≥ 9, `g(2, 9) = 14 > 11`) liefert `κ₀ ≤ 10`, also mindestens sieben aktive Ω. **Nachgerechnet:** `g(2, 7) = 11`, `g(2, 9) = 14`, `g(3, 9) = 17`, `g(4, 9) = 19`.
- **Vollständigkeit der Koeffiziententypen ohne Gradannahme (hergeleitet).** Sei `γ ∈ M_σ \ {0}` (beliebiger Grad in `F₂(z)`). Wegen `1/λ₀ + 1/λ₁ + 1/λ₂ = 0` spannen `γ/λ₀, γ/λ₁, γ/λ₂` eine binäre Ebene `H_γ ⊆ N`. Eine zweite `F₂`-unabhängige Richtung `δ ∈ M_σ` (laut `chatgpt-14-3-h4.md` §8, nachgerechnet in `input/masks.jsonl`: `d1, d2 ∈ {0,1,2,3}` kodieren höchstens eine zusätzliche binäre Richtung `δ` neben `γ`) liefert eine weitere Ebene `H_δ ⊆ N`.
  - `H_γ = H_δ` ist unmöglich, weil `μ = δ/γ ∈ F₂(z) \ {0, 1}` die drei Nichtnullpunkte `{1/λ_c}` permutieren müsste; `F₂(z)` hat keine nichttrivialen Einheitswurzeln der Ordnung 2 (`(μ+1)² = 0`) oder 3 (`x² + x + 1` ist irreduzibel über `F₂` und damit über der rein transzendenten Erweiterung `F₂(z)`).
  - `dim₂(H_γ ∩ H_δ) = 1` heißt `δ/λ_c = γ/λ_d` für eines der sechs geordneten Paare `(c, d)` mit `c ≠ d`; dann ist `δ ∈ F·γ`, also `rank_F M_σ = 1`, `n₀ = 4 - 1 = 3`, `dim₂ H ≥ 3`, und mit `h ≤ 6` genau `h = 6, dim₂ H = 3`.
  - `H_γ ∩ H_δ = 0` erzwingt bei `rank_F M_σ = 1` (`n₀ = 3`) `h ≥ 3 + 4 = 7` (ausgeschlossen); bei `rank_F M_σ = 2` (`n₀ = 2`) ergibt sich mit `h ≤ 6` genau `h = 6, dim₂ H = 4` (`disjoint`).
  - Bei nur einer Richtung (`max(d1, d2) < 2`) gilt `M_σ = F·γ`, `n₀ = 3`, `h ∈ {5, 6}`. Alle diese Fälle hängen nirgends an Grad 1.
- **Präzisierung 1 (`one`, `h = 6`, hergeleitet / nachgerechnet).** Bei `h = 6` und `max(d1, d2) < 2` ist `tw = h - n₀ = 3`, und in `src/relations.py` Z. 22 sowie Z. 64 bleibt das dritte Bit (`4`) von `H` tatsächlich vollständig frei; es wird nicht als Nullkoordinate gesetzt.
- **Präzisierung 2 (`src/independent.py` Z. 27–33, nachgerechnet).** Der Test `triple overlap ordered types` gibt alle neun geordneten Paare `(c, d)` inkl. der trivialen Diagonale `c = d` (`γ' = γ`) aus. Die Hauptrechnung in `src/relations.py` Z. 27 iteriert korrekt nur über die sechs nichtdiagonalen Fälle `itertools.permutations(range(3), 2)`.

#### (b) Affine Rechtskarten und beide Preise für reine Punktwerte (§3) — trägt mit Präzisierung

- **Affine Rechtskarten und Sektion (hergeleitet).** Die sieben Vektoren `v_p(r)` erfüllen `Σ_p p ⊗ v_p(r) = 0` und `p ∧ ℰ(v_p(r)) = σ(t_p)/λ_c`. Wie in `antigravity-gegenlesung-theta-zwei.md` (c) ist der Kern von `(u_p)_{p≠0} ↦ Σ_p p ⊗ u_p` über `F₂` exakt der Raum der affinen Karten `A → X` (Dimension `4 dim X`). Auf einer skalaren Koeffizientenkoordinate gibt es `8⁴ = 4 096` affine Karten `A → A`; der Kern von `r ↦ (p ∧ r_p)_{p≠0}` besteht nur aus `{0, p↦p}` (Dimension 1). Die Bedingung `r[0] & 1 == 0` in `src/relations.py` Z. 13 liefert somit eine eindeutige lineare Sektion (`2 048` Keilmuster, `assert len(AFF) == 2048`). Der allgemeine Lift hat die Form `v^0_p + p ⊗ n` mit linearem `n: R_L → N`.
- **Normalisierung in Farbe `c = 2` (hergeleitet).** Da alle Koeffizienten `C[t]` ausschließlich in `H` liegen, haben alle `N₀`-Bits von `v^0` den Wert 0; der `N₀`-Anteil von `v_p` ist rein `p ⊗ const`. Eine `GL(N₀)`-Transformation, die `H` punktweise festhält, wirkt daher gleichmäßig auf alle Relationen und Farben, erhält Nullstellen (`nz`), alle Ränge (`pd, rd, rank(RV)`) sowie `W_f ⊆ A ⊗ H`. Die Normalisierung nur in `c = 2` bei unnormalisierten Farben `0, 1` (`src/coupled.py` Z. 38, 67) ist exakt.
- **Beide Preise für reine Punktwerte (hergeleitet).**
  1. Für jede Relation `r` sind die reinen Tensoren `{p ⊗ v_p(r) : p ∈ P₀, ℰ(v_p) ≠ 0}` wegen `ρ_c = 0` linear unabhängig. Ihr Rechtsspann hat Dimension höchstens `rank{(p, 1) : p ∈ P₀}`, was `β_c - w_c ≥ |P₀| - rank{(p, 1) : p ∈ P₀}` ergibt.
  2. Für mehrere Relationen wähle pro Punkt `p` einen Urbildraum `U_p' ⊆ B_{c,p}` isomorph zu `F_{c,p}` (`dim U_p' = dim F_{c,p}`). Wegen direkter Gruppensumme gilt `Σ_p dim F_{c,p} ≤ β_c`. Aus `dim(Σ_p U_p') ≤ dim(Σ_p F_{c,p}) + k` und Ergänzen auf `β_c` folgt `w_c ≤ dim(Σ_p F_{c,p}) + k + (β_c - Σ_p dim F_{c,p})`, also `β_c - w_c ≥ Σ_p dim F_{c,p} - dim Σ_p F_{c,p} - k`. Beide Schranken gelten auch für `h = 6` und nichtbinäres `ℰ`.
- **Präzisierung (`src/relations.py` Z. 92, hergeleitet).** In `relations.py` wird `tdim = rank(tn(p, v, 3*h) for p, v in pure)` anstelle von `Σ_p dim F_{c,p}` benutzt. Weil für `p² ⊗ α` an allen sieben Punkten `tdim = 6 < 7` gilt, kann `tdim ≤ Σ_p dim F_{c,p}` strikt sein; der Vorfilter in `relations.py` wird dadurch ausschließlich konservativer (kein falscher Ausschluss). `src/coupled.py` Z. 48 verwendet dann exakt `pd = sum(rank(P) for P in pure)`.

#### (c) Verdrehungsschnitt (D1)/(D2) (§4) — trägt mit Präzisierung

- **Kreuzdefekte aus tatsächlichen Schlüsseln (hergeleitet / nachgerechnet).** `src/defect.py` Z. 8–25 (`twists`, `key_twist`, `three_twists`) löst für jeden Schlüssel `(p, q, p+q; t₀, t₁, t₂)` das lineare System `ℓ_c ∧ N_b = σ(t_c)` komponentenweise in den abstrakten Richtungen `γ, δ` (Abbruch bei Nichteindeutigkeit) und bildet `v[c] = N_b / λ_c ∈ A ⊗ H`. `cutrank` (Z. 34–35) nimmt genau die Schlüssel mit `⟨p, q⟩ ⊄ ker f` (`len(zc) == 1`) und ihre innere Farbe `c` gemäß Satz KM (`opus-theta-zwei-allgemein.md` §2.2). Inaktive Ω und Ω in `ker f` tragen 0 bei; Y-Produkte verschwinden modulo `U`.
- **Gemeinsamer Schnitt (D1)/(D2) (hergeleitet).** Mit `dim(A ⊗ H) = 3(h - n₀)` und `dim U_σ = 14 - k - 3n₀` folgt `codim_{A⊗H}(U_σ) = 3h - 14 + k` (`n₀` kürzt sich heraus). Aus `L_low = R_low ∩ (A ⊗ H) ⊆ U_σ` und `U_σ + W_f = A ⊗ H` folgen exakt `dim L_low ≤ 3(h - n₀) - cod` und `dim(W_f mod L_low) ≥ cod` (`src/globaltest.py` Z. 63–66).
- **Zusatztests (hergeleitet / nachgerechnet).** `pure_overlap` (`dd - rank(VV) ≤ 3k`, `globaltest.py` Z. 39–43) folgt aus `dim ker(id_A ⊗ ℰ) = 3k` und der Direktheit von `B^E`. Die Schnittpreise `cutdim(Ds, cut, h) ≤ fbound(len(cut) + k)` nutzen `fbound(12) = 24` und `fbound(13) = 26` (konservativ gegenüber 22 bzw. 24 aus `(IH₁₄)`).
- **Präzisierung (`globaltest.py` Z. 58, hergeleitet).** Die Berechnung `omega = sum(key_twist(...) not in (0, tn(a0, 1, 2)) for j in s)` prüft nur Bit 0 der Verdrehung (`a₀ ⊗ 1`), was genau im Zweig `name == 'one'` (`gb = (0, 0, 0)`) exakt ist, weil `key_twist` dort keine Komponente in Bit 1 besitzt. Die P-Zusatzbilanz (`stats['P']`) liefert laut Bericht (übernommen) ohnehin keinen Ausschluss.

#### (d) Lift bei `h = 5, k = 0` (§5), Symmetrien und Bilanz (§6) — trägt

- **Inaktiv-Lift und Normalenbudget (hergeleitet).** Bei `h = 5, k = 0` ist `ℰ` injektiv (`dim N = 5`), und jede der `32 767` nichtnulligen Karten `ζ: F₂⁵ → A` hat Keilabbildungsrang ≥ 2 (nachgerechnet via `independent.gf_check()`: `{4: 217, 8: 32550}`), sodass Normalenrang 15 erzwungen ist. Alle in `S.P[c][p-1]` eingefügten Vektoren sind ausgerichtet (`t = 0` oder Differenz zweier Vertreter desselben Labels). Das Normalenbudget `T.n + 2*(beta[c] - pd) + rem ≥ 15` (`src/lift.cpp` Z. 28) ist exakt, da jeder verbleibende reine Punktfaktor höchstens zwei Normalenrichtungen (`p^⊥ ⊗ ⟨ν⟩`) liefert und jedes verbleibende aktive Ω höchstens eine. Ebenso ist `S.N.n + rem ≥ nact - 2` (Z. 30) exakt (`17 - nact` inaktive Ω liefern höchstens `17 - nact` Normalendimensionen). Die K4-Prüfung und die Monotonie der Ausschlussbedingungen stimmen.
- **Normalisierung im Aktivlift (hergeleitet).** `cs` in `src/lift.cpp` Z. 31 sammelt die `N₀`-Komponenten aller bisher in `S.R` liegenden Vektoren. Der Stabilisator von `cs ⊕ H` in `GL(N)` (mit Identität auf `H`) lässt alle bisherigen `P, L, R, N_old, W_f` fest und wirkt transitiv auf `N \ (cs ⊕ H)`; eine Scherung einer neuen Konstantenrichtung in `H` setzt deren `H`-Anteil auf 0 (`ch.push_back(z*4)`). Das ist exakt.
- **Exakte Symmetrien (hergeleitet).** In `src/orbits.py` Z. 17–34 (`canonical`) normiert `GL₃` mit `A[1] = 1` bei gleichen Paketpunkten `P = Q = 1` und nutzt `T[t] = norm[sig[t]] >> 1` als Labelbasiswechsel (sodass `σ_new(1) = (0,1,0)`, `σ_new(2) = (0,0,1)`). In `src/prepare_lift.py` Z. 8–22 (`canonical_dist`) werden bei verschiedenen Punkten nur der Stabilisator von `{1, 2}` (ggf. mit gleichzeitigem Tausch `P ↔ Q` und Label `1 ↔ 2`) sowie Farbpermutationen mit der eindeutig induzierten `GL₂(H)`-Karte genutzt. `type_normal` klassifiziert Paare in `(F₂²)²` genau nach ihren fünf `GL₂(F₂)`-Bahnen. Beide Reduktionen sind auf dem relaxierten Modell exakt.
- **Bilanz und `LIMIT`-Fälle (nachgerechnet).** `src/summarize.py` Z. 13 und 19–20 setzen jeden nicht-`OUT`-Lauf ausdrücklich auf `OPEN` / `offen`; ein Zweig entfällt nur, wenn *alle* Rohmodelle `OUT` sind. Die Referenzdateien bestätigen:
  - `ref/pilot-full.out`: `145 OUT`, `633 LIMIT`, `0 PASS`;
  - `ref/recheck.out`: `145 OUT`, `1 LIMIT`;
  - `ref/equal-python.out`: `2` Orbits à `144` Mitglieder, beide `OUT` (3 649 bzw. 16 645 Knoten);
  - `ref/summary.out` und `ref/rest-branches.jsonl`: `196` Restmasken (alle `P ≠ Q`, `h = 5`), `8 336` Zweige (`k = 0: 6 884`, `k = 1: 1 292`, `k = 2: 160`), `ω_L ∈ {1, …, 6}`.

---

### Teil B: `opus-14-3-h6-theta-zwei.md`

#### (e) Übertrag von Satz L, K-Schnitt, B′ auf H6 (§3.1) und Zahl aktiver Ω (§3.2) — trägt mit Präzisierung

- **Übertrag auf `gap ≥ 2` (hergeleitet).** Das vom Autor in §3.1 genannte Risiko („TZB hatte nur Zeilen mit Lücke ≤ 1“) besteht sachlich nicht: In `chatgpt-14-3-theta-zwei-binaer.md` §§2.1–2.3 und §3 wird `β_c - w_c ≤ 1` nirgends benutzt. Linearität von `α: R_L → M`, die Ungleichung `12 ≤ 2u_c - 9s_c`, `dim D_c < 15 ⇒ rank α ≤ 1` (Farben mit `dim D_c ≥ 15` setzt `src/search.cpp` Z. 56 auf `mode = 2`, frei), der billige Kern `C_L`, der affine Preis `L1` (`purecost(R[i]) ≤ gap`), der gemeinsame K-Schnitt `V_K^0`, Sättigung und `B′` gelten für beliebige Lücke `gap ≥ 0`.
- **Sättigung und `mode = 2` (hergeleitet).** Liefert `models()` für eine freie Farbe (`mode = 2`) den Nullgraphen `{0}` mit `k_c = 0`, so erzwingt `ksum == bud = θ + 3 ≥ Σ κ_c` trotzdem `κ_c = 0` in dieser Farbe (`F_c = {0} = D_c ∩ (A ⊗ K)` vollständig) und `Σ u_c = 24` (Farbdirektheit). Auch die Schranke `Omax = min(16, min_c 2(u_c + s_c))` (`src/core.hpp` Z. 146–148) gilt bei `u_0 ≥ 15` weiter (`u_1 + u_2 ≤ 9 ⇒ min ≤ 4 ⇒ Omax ≤ 8 ≤ 16`).
- **Dominanz bei `mode = 2` (hergeleitet).** In `src/drive.py` Z. 15–16 dominiert ein `mode = 2`-Eintrag einen `mode ∈ {0, 1, 3}`-Eintrag selbst an der Sättigungsschwelle: Ist ein Graph `(G₀, G₁, G₂)` mit `k₂ > 0` saturiert, so ist `(G₀, G₁, {0})` im `mode = 2`-Modell ungesättigt und zulässig.
- **Zahl der aktiven Ω (hergeleitet / nachgerechnet).** Aus `Δ = β + ρ - 14 = 11 + ρ`, Mindestgewicht ≥ 9 und `g(b, 9) = 9, 14, 17, 19, …` (nachgerechnet) folgen `κ₀ ≤ 12` (`ρ = 0`), `κ₀ ≤ 14` (`ρ = 1`) und `κ₀ ≤ 15` (`ρ = 2`). Eine direkte Auswertung von `gen.rows()` über alle `62 217` Zeilen ergibt `max Σ ⌊(β_c - w_c)/2⌋ = 2` (`162` Zeilen erreichen 2), sodass `ρ ≥ 3` nicht auftritt.
- **Präzisierung 1 (`mode = 1`, hergeleitet).** Dass eine volle reine Relation in einer Farbe mit `dim D_c ≤ 12` jeden vollen Labelvergleich ausschließt (`src/core.hpp` Z. 68, `hmax = 1`), lässt sich direkt auch bei `θ ≥ 2` bestätigen: Bei `a_pure = a_label` ist `u_c ≥ 11`, also `κ_c ≤ 1`. Die Summe der vollen reinen Relation und des vollen Labelvergleichs liefert eine affine Karte `p ↦ k_p + k'_p ∈ K`, die auf den `≥ 2` Stellen mit `t_p ≠ 0` nicht null sein kann; eine nichtnullige affine Karte `A → ⟨k₀⟩` erzwingt entweder mindestens zwei reine `k₀`-Orte (gegen `f₁ ≤ 1`) oder `dim span{p ⊗ k₀ : t_p ≠ 0} ≥ 2` (gegen `κ_c ≤ 1`).
- **Präzisierung 2 (`src/gen.py` Z. 49–54, nachgerechnet).** Die Prüfung auf Singletonlabels ist nach Z. 48 (`len(ss[a]) < 2`) toter Code (harmlos).

#### (f) Ausgeschlossener Labeltyp (§4.1) und Restregister (§4.2) — trägt mit Präzisierung

- **Ausgeschlossener Typ (nachgerechnet / übernommen).** Für `(2,1,1), θ = 2, δ = (0,2,2)`, keine Y, ergeben alle `1 197` Zeilen aus `gen.rows()` `max D = 13 < 15` (keine `mode = 2`-Farbe) und `max gap = 3` (`1 089` Zeilen mit `ρ_max = 0`, `108` mit `ρ_max = 1`, keine mit `ρ_max = 2`). Unter den Eingängen aus §3 (einschließlich TZB) trägt der Ausschluss.
- **Restregister und „ungesättigt, also greift B′ nicht“ (nachgerechnet / hergeleitet).** In `ref/survivors.txt` (`321` Zeilen) tragen sämtliche Zeugen `joint = 1` und `ksum = 4` (`285`) bzw. `ksum = 5` (`36`), also tatsächlich `ksum < 3 + θ`.
- **Präzisierung (`Σ κ_c` vs. `Σ k_c`, hergeleitet).** Der Bericht schreibt in §0 Z. 38 und §4.2 Z. 147 `Σ κ_c < 3 + θ` für die Kernsumme des Zeugen und folgert „die Farbhüllen sind also nicht direkt“. Tatsächlich ist `ksum` nur die Kernsumme `Σ k_c` des gefundenen *unteren* Graphenzeugen (`G₀, G₁, G₂`), nicht zwingend die tatsächliche Kernsumme `Σ κ_c` des Verfahrens. Die Begründung „ungesättigt, also greift `B′` nicht“ trägt trotzdem: Bei `ksum < 3 + θ` erzwingt dieser Zeuge weder `F_c = D_c ∩ (A ⊗ K)` noch Farbdirektheit, sodass `B′` in `joint()` tatsächlich nicht anwendbar ist. Offen bleibt aber, ob hinter einer überlebenden Zeile nicht auch eine *saturierte* Realisierung (`Σ κ_c = 3 + θ`) mit größerem K-Graphen stecken könnte.

#### (g) Nichtbinärer Teil (§5) — trägt mit Präzisierung

- **Strukturskizze `r_σ = 1, θ = 2, δ = (0, 2, 2)` (hergeleitet).** In der Farbe `c` mit `δ_c = 0` ist `σ_c = 0`, also `σ_a(l_a(d)) = σ_b(l_b(d))`. Ist diese Abbildung ein Isomorphismus, ordnet sie jedem `d ≠ 0` eine eindeutige Gerade `L_d` durch `a₀` zu; aus `p_a ∧ σ_a = p_b ∧ σ_b = 0` folgen `p_a, p_b ∈ L_d` (und damit `p_c = p_a + p_b ∈ L_d`), also höchstens `3 · 2 = 6` geordnete linke Matrizen je Klasse. Die Skizze ist korrekt.
- **Präzisierung 1 (Reichweite von Satz M, übernommen / hergeleitet).** Die Aussage in §0 Z. 43 und §5 Z. 159 („Nach Satz M muss jeder Ausschluss die Länge benutzen; ein solcher Eingang liegt für H6 nicht vor“) greift zu weit: `Satz M` (`fable-theta-zwei.md`, vgl. `antigravity-gegenlesung-theta-zwei.md` (g)) gilt nur für `r_σ = 1`, Typ `(3, 1)`, `K₂ = 0`, nicht für `r_σ ≥ 2`, Typ `(2, 2)` oder `K₂ ≠ 0`. Zudem muss ein Ausschluss nur irgendeine Eigenschaft nutzen, die im Maximalmodell scheitert (neben `m = 14` auch `dim V = 27`, `(IH₁₄)`, `θ ≤ 3` oder `|Ω| ∈ {17, 18, 19}`), und die Werkzeuge `KM` und `Q.3` aus `opus-theta-zwei-allgemein.md` stehen auch ohne Y-Pakete zur Verfügung.
- **Präzisierung 2 (Satz P, übernommen / hergeleitet).** In §5 Z. 173 wird `Σ κ ≤ 1 + ω_L` aus `OTZL` Satz P genannt, ohne die Brücke von `δ + dim(𝒰 ∩ 𝔗) = 1` zu `Σ κ` auszuführen; bei `u > 0` fehlt zudem die Y-Paketstruktur von H4. Am Ergebnis (kein Ausschluss im nichtbinären Teil) ändert sich nichts.

---

### Teil C: `chatgpt-m15-u-vier.md`

#### (h) Gemeinsamer Preis (R4) und Signaturen der Ω (§2) — trägt

- **Preis (R4) (hergeleitet).** Die Auswertung `ε: Y + O₀ → E_Y + E₀` hat Kern `Z ∩ (Y + O₀)`. Mit `dim Y = 50`, `dim E_Y = 25`, `dim O₀ = dim W₀ + dim E₀` und `τ(P ∩ W₀) ⊆ Y ∩ O₀` folgt:
  `45 = dim Z ≤ dim(Y + O₀) - dim(E_Y + E₀) = 25 + dim W₀ - dim(Y ∩ O₀) + dim(E_Y ∩ E₀) ≤ D₀ + dim(E_Y ∩ E₀)`.
  Daraus folgen `r_max = D₀ - 20 ≥ dim(E_Y mod E₀)` und (wegen Injektivität von `Σ` auf `E_Y` sowie `E_Y ∩ E₀ ⊆ E₀ ∩ P³`) `D₀ + dim S ≥ 45`.
  Für `S₀ ⊇ Σ(E₀ ∩ P³)` faktorisiert `Σ: E_Y → P / S₀` über `E_Y mod E₀`, hat Bilddimension `25 - dim(P ∩ S₀)` und daher Kerndimension höchstens `(D₀ - 20) - (25 - dim(P ∩ S₀)) = D₀ - 45 + dim(P ∩ S₀)`. Für jedes `C' ≤ E_Y` folgt somit `0 ≤ dim(C' mod E₀) - dim(Σ C' mod S₀) ≤ D₀ - 45 + dim(P ∩ S₀)`.
- **Signaturen der Ω (hergeleitet / nachgerechnet).** Die Signatur `s(o) = (χN, ε(o) mod (P*)³)` ist linear auf dem Rohraum (unabhängig von `η`), verschwindet auf `E_Y` und auf allen `χ = 0`-Produkten, sodass ihr Spann Dimension höchstens `dim(E_R / E_Y) = 4` besitzt. `O₀(W)` ist eine gültige Oberraumrelaxation. Die Ebenenparameter in `input/models.txt` nehmen nur die Werte `{0: 174, 2: 30, 4: 24}` an (nachgerechnet), konsistent mit `upper.py` Z. 22 und `p27target.cpp` Z. 133.

#### (i) Exakter Preis reiner Teilräume (§3) und vollständiger Lift bei `B* = 26, 28` (§4) — trägt mit Präzisierung

- **Reine Teilräume (hergeleitet).** Aus `D₀ + dim S ≥ 45`, `D₀ ≤ D_max` und `S ⊆ ker(θ|_{S₀})` folgt `rank(θ|_{S₀}) ≤ dim S₀ - (45 - D_max)`. Ist dies kleiner als `codim_{P*}(P)`, gibt es ein `f ∈ (P*)* \ {0}` mit `P + S₀ ⊆ ker f`, und Reinheit erzwingt `P ⊆ B_f = span{p² ⊗ η : f(p² ⊗ η) = 0}`.
- **Reine Hyperebenen bei `B* = 26` (hergeleitet).** Aus `P* = (⊕_p p² ⊗ L_p) / ⟨Σ_p p² ⊗ η : η ∈ I⟩` folgt für jedes `θ: P* → F₂^c` mit `r_p = rank θ_p` und `m_f = Σ r_p` allgemein `codim_{P*}(ker θ) = m_f - rank{θ_p|_I}`. Bei `c = 1` und `dim I = 1` ergibt das exakt `m_f - rank{f_p|_I} = 1`, `Σ f_p|_I = 0`, `m_f ≤ 2` (`src/hyper1.py` Z. 22–27).
- **Lift bei `B* = 26` (hergeleitet).** `src/cases.py` prüft die `GL₂`-Äquivalenz explizit durch Vergleich der vollständig transformierten rohen Ω-Menge (Z. 50–62). In `src/lift.cpp` (`I.r = 4`, `bud = 0`, `rem = D - 45 + Scap`) sind `s.all.rk - s.ss.rk = dim(P_cur ∩ S₀) ≤ Scap`, `s.er.rk ≤ D - 20` und `s.er.rk - s.ss.rk ≤ rem` exakt. Der `pre`-Filter (Z. 209–214) nutzt die `Σ`-Summen der Farben, die wegen `Σ_{p≠0} p² = 0` unabhängig von der `I`-Verschiebung sind.
- **Lift bei `B* = 28` (hergeleitet / nachgerechnet).** Bei festem `P` (25-dimensional, `dim Ymax(P) = 100`) verschwindet die verschärfte Signatur `(χN, ε(o) mod P³)` inkl. `χ = 0`-Produkten auf `Y`; die `168` konstanten `GL₃`-Karten in `src/fixedprep.py` erhalten `T` und `pfull` (assertiert in Z. 39–40). `ref/fixedfull.out` enthält alle `52` Orbits mit Summe `6 079 688` Signaturunterräumen und `0` Zieltreffern (nachgerechnet).
- **Präzisierung (`symmetry` und `I.known` in `lift.cpp` Z. 180–181 / `lift27cut.cpp` Z. 196–197, nachgerechnet).** Die `GL₃`-Normalisierung auf den drei Konstantenbits prüft nicht explizit `!I.known`, obwohl `I.forms` dabei nicht mittransformiert wird. Im vorliegenden Lauf tritt kein Fehler auf, da die drei `B* = 26`-Vertreter mit `I.known = true` (`T = (8800, 1024, 32768)`) tatsächlich `symmetry = false` liefern und `case 3` (`B* = 27`, `T = (32, 1024, 32768)`, `symmetry = true`) `I.known = false` hat.

#### (j) `B* = 27` (§5): Zielrangtest (§5.2) und Vollständigkeitsgrenze (§5.3) — trägt mit Präzisierung

- **Alle reinen 25er (hergeleitet / nachgerechnet).** Mit `codim = 2`, `dim I = 3` liefert `m_f - ρ_I = 2` sofort `m_f ≤ 5`. Surjektivität von `θ` erfordert `rank(a, b) = 2` (`p27target.cpp` Z. 323), sodass die Einbettung `I → span(a, b)^⊥` (`dim = m_f - 2`) surjektiv und bis `GL₃(I)` eindeutig ist. Die Erweiterungszählung mit Verlustdimension `λ` gibt `(Π_{j=0}^{λ-1}(2^e - 2^j)) · 2^{(r_p - λ)e}`. Eine unabhängige Ausführung der Zählformel liefert exakt `1 205 670` (nachgerechnet).
- **Exaktheit des Zielrangtests (§5.2, hergeleitet / nachgerechnet).** Entscheidend ist, dass `Σ_{p=1}^7 representative(p, v, e) = 0` für alle `v ∈ {0, 1, 2}` und alle `e` identisch gilt (nachgerechnet). Dadurch ist die Sektion `λ` eine wohldefinierte bilineare Abbildung auf `P*` (unabhängig von der Basiswahl in `co`) und bildet *jeden* reinen Tensor `p² ⊗ η ∈ P` direkt nach `Ymax(P)` ab, also `λ(P³) ⊆ Ymax(P)` für jeden reinen Teilraum `P`.
  - Somit gilt `o ∈ O₀ ∩ Ymax(P) ⇔ (θ³e = 0 ∧ o - λ(e) ∈ Ymax(P) ∩ Z = τ(P)) ⇔ (w_⊥ = 0, θ(w_P) = 0, θ³e = 0)`.
  - Ebenso gilt `θ³e = 0 ⇔ e ∈ P³ ⇔ o ∈ Z + Ymax(P)`.
  - Daher misst `rank(w_⊥, θ(w_P), θ³e) - rank(θ³e)` exakt `dim(((O₀ + Ymax(P)) ∩ (Z + Ymax(P))) / Ymax(P))`, und `= 20` ist äquivalent zu `Z ⊆ O₀ + Ymax(P)`.
- **Präzisierung (Formulierung §5.2 Z. 133, hergeleitet).** Dort steht „der Rang aller drei Koordinatengruppen minus `rank(θ³e)`“; gemeint ist `rank(w_⊥, θ(w_P), θ³e) - rank(θ³e)`. Der Code in `src/p27target.cpp` Z. 296 berechnet dies korrekt als `fixedrank + rankUV(all) - rankUV(ee)` (weil `resrels` modulo der `fixedrank = 18`-Basis von `w_⊥` reduziert ist).
- **Vollständigkeitsgrenze (§5.3, hergeleitet / nachgerechnet).** In `src/lift27cut.cpp` Z. 206 sind die `(IH₁₅)`-Schnitte exakt (`2j - 1` für `j ≤ 12`, `24` für `j = 13`, `26` für `j = 14`; `rawcap = 74 - low`). Für `mov == true` enthält `U` den bewegten Spann `span(8, 16, 32)` (`eta % 8 == 0`), sodass jedes gewählte Ω mit `seleta[k] ∈ U` ganz in `X_U` liegt. `s.cd[j]` zählt `dim(P_cut)` wegen der Direktheitsprüfung `s.all.add(w)` (Z. 234) ohne Doppelzählung. Der Abbruch bei `1 000 001` Knoten ist in `ref/full-run.txt` und allen sechs Zeilen von `ref/rest.jsonl` als `LIMIT` / `open` geführt; kein Ausschluss beruht auf diesem Abbruch.

---

#### (k) Stichprobenprüfung der Programme und Daten (A, B, C) — trägt

Geprüft wurden (jeweils durch Lesen des Quellcodes und eigene gezielte Python-Kontrollen ohne Repo-Änderung; keine Vollwiederholung der langen C++-Läufe, deren Nachlauf durch den Begleitchat laut Auftrag bereits vorlag):
- **Teil A:** Gelesen `src/{pilot.py, relations.py, coupled.py, defect.py, globaltest.py, orbits.py, prepare_lift.py, lift.py, lift.cpp, independent.py, summarize.py, recheck.py}` sowie `ref/{full-run.txt, summary.out, equal-python.out}`. Nachgerechnet: `sha256sum -c ref/input.sha256` (`OK`), Parameterverteilung aller `1 040` Zeilen in `input/masks.jsonl`, `independent.gf_check()`, Griesmer-Werte `(2,7)/(2,9)/(3,9)/(4,9)`, Zählung von `ref/pilot-full.out` (`145 OUT / 633 LIMIT`), `ref/recheck.out` (`145 OUT / 1 LIMIT`), `ref/equal-python-models.jsonl` (je `1` Graphmodell) und `ref/rest-branches.jsonl` (`196` Masken, `8 336` Zweige, `h = 5`, `k ∈ {0,1,2}`, `ω_L ∈ [1, 6]`).
- **Teil B:** Gelesen `src/{core.hpp, search.cpp, gen.py, drive.py, gamma.py}` sowie `ref/{register.txt, sha256.txt}`. Nachgerechnet: Vollauf von `gen.rows()` (`62 217` Zeilen, `max Σ ⌊gap/2⌋ = 2`, `162` Zeilen mit `ρ_max = 2`), Struktur des ausgeschlossenen Typs `(2,1,1), θ=2, δ=(0,2,2)` (`1 197` Zeilen, `max D = 13`, `max gap = 3`), Auswertung von `ref/survivors.txt` (`321` Zeilen, `joint = 1`, `ksum = 4: 285`, `ksum = 5: 36`), Variantenverteilung in `ref/register.txt` und Standalone-Lauf von `src/gamma.py` (`dim = 16`, `35` Wörter vom Gewicht `6`).
- **Teil C:** Gelesen `src/{gf2.py, upper.py, pure.py, hyper1.py, fixed.py, fixedprep.py, cases.py, tightprep.py, lift.cpp, p27target.cpp, lift27cut.cpp, fixedsig.cpp}`, `check/independent.py` sowie `ref/{full-run.txt, rest.jsonl, summary.out, tightsig.out}`. Nachgerechnet: `Σ_{p=1}^7 representative(p, v, e) == 0` (für alle `v ∈ {0,1,2}` und `e ∈ {1,2,4,8,16,32,63}`), Ebenenwerte in `input/models.txt` (`{0: 174, 2: 30, 4: 24}`), `symmetry`-Flag für `T = (8800, 1024, 32768)` (`False`) vs. `T = (32, 1024, 32768)` (`True`), Zählformel `count27` (`1 205 670`), Zeilenzahl von `ref/p27-remaining.txt` (`368 293`), Summe in `ref/fixedfull.out` (`52` Orbits, `6 079 688` Räume, `0` Zieltreffer) und Kopfzeile von `ref/p27target.out`.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet — gemeinsame Hängestelle der Reste:** Die `196` H4-Reste (A), die `321` überlebenden H6-Zeilen (B) und die `6` Modelle bei `u = 4` (C) hängen strukturell an demselben Engpass: Die lokalen Bedingungen und Quotientenbudgets sind jeweils ausgeschöpft; offen bleibt die simultane Kopplung einer globalen Teilraumwahl (gesamter Lift in den `15`-dimensionalen Raum bzw. gemeinsames `K₂` in A, nicht-direkte Farbhüllen jenseits von `Σ u_c = 24` in B, reines `P` samt eindimensionalem Zusatzkanal in C) mit den konkreten Rohvertretern.
2. **Vermutet — 9-Bit-Signaturkreuzung für `B* = 27` in C:** Die in Teil C §5.3 skizzierte 9-Bit-Signatur könnte vor einem erneuten Rohlift die beiden vorhandenen Register (`368 293` reine `P25`-Masken in `ref/p27-remaining.txt` und `471 768` Signaturunterräume in `p26forms.txt`) direkt kreuzen und den Suchbaum ähnlich stark vorbeschneiden wie der gemeinsame Schnitt `lowtw` in Teil A.
3. **Vermutet — `(D1)/(D2)`-Variante für den nichtbinären Teil von B:** Da Satz KM und Folgerung Q.3 keine Y-Paketstruktur benötigen, könnte ein gemeinsamer Verdrehungsschnitt im Stil von Teil A §4 — insbesondere in den `δ = (0, 2, 2)`-Typen bei `θ = 2`, wo `σ_a = σ_b` alle linken Punkte einer aktiven Klasse auf eine gemeinsame Gerade `L_d` durch `a₀` zwingt — auch im nichtbinären Teil von H6 erste Einschränkungen liefern.

---

## Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, Auftrag, die drei Zielberichte samt genannten Quelldateien und die aufgeführten Bezüge.
- **Projektgedächtnis:** Nichts eingeblendet, nichts hineingeschrieben.
- **Verbrauch:** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, keine Rechenläufe über wenige Sekunden.
