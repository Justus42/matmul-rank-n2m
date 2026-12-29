Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Opus' Lemma K (14.3, H6, Fall I)

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-lemma-k.md` (Auftragsnummer `antigravity-gegenlesung-lemma-k`). Gegenstand: `erkundung/char2-allgemein/opus-14-3-h6-gleichheit.md` (OGL), §7 (Lemma K mit Folgerungen) und §3 (Lemma E), mit Abgleich gegen `opus-14-3-h6-rho-eins-rest.md` (ORR: Lemma G, Lemma Z), `opus-14-3-h6-fall-zwei.md` (OFZ §§1–3) und `chatgpt-f2-normalen-relationspreis.md` (Dot §4 und §6). Lesestand `main` bei `cebf557`.

Kennzeichnung: **[H]** von Hand nachvollzogen, **[N]** nachgerechnet, **[Ü]** übernommen (mit Quelle), **[V]** vermutet.

## 0. Kurzfassung

| Punkt | Urteil |
|---|---|
| (a) Lemma K: Definition von `r_α`, `e ≥ r` in Fall I, `K = K_loc + span{(r_α, 0)}` | trägt mit Präzisierung |
| (b) Lemma E: `slackS = 0` in den drei Zeilen und Schluss `e = r` | trägt |
| (c) Anwendung in Dots Bericht §4 (`K`-Gleichung) und §6 (Tafel der vier Zeilen) | trägt mit Präzisierung |
| (d) Programm im Prüferordner von OGL | trägt (kein eigenes Programm zu Lemma K vorhanden; bestehendes `run.sh` vollständig gelaufen, alle Referenzen gleich) |

Die Aussage von Lemma K, die für alle vier Fall-I-Zeilen in Dots Bericht benötigt wird, trägt in der Summenform `K = K_loc + span{(r_α, 0) : α ∈ A*}`. In OGL §7 (und OFZ) steht dafür das Symbol `⊕`, was für `r < 3` (insbesondere Zeile 4 mit `r = 2`) ungenau ist; Dot §4 schreibt bereits richtig `+`.

## 1. Teil 1: Urteile

### 1.1 (a) Lemma K (OGL §7) — trägt mit Präzisierung

**[H] Kanonische Einbettung zur Gegenkontrolle.** Jedes Inaktive `i ∈ {1, …, κ₀}` liegt auf genau einer orientierten Geraden `(p_i, q_i, r_i)` mit `r_i = p_i + q_i` und trägt `a_i` in `(0, p_i)`, `b_i` in `(1, q_i)` sowie `a_i + b_i` in `(2, r_i)`. Über die surjektive Abbildung
$$
  \Psi: \mathbb{F}_2^{3\kappa_0} \twoheadrightarrow G'_{\mathrm{in}}, \quad
  (x, y, z) \mapsto \bigl((x_i a_i)_{(0,p_i)},\ (y_i b_i)_{(1,q_i)},\ (z_i(a_i+b_i))_{(2,r_i)}\bigr)
$$
mit `ker Ψ = L₀ ⊕ L₁ ⊕ L₂` und den Quotienten `F₂^{3κ₀} → F₂^{2κ₀}`, `(x, y, z) ↦ (x + z, y + z)`, dessen Kern genau `diag₃(F₂^{κ₀}) = {(t, t, t)}` (Urbild von `Im T`) ist, gelten in Charakteristik 2:
- `s ∘ Ψ(x, y, z) = Σ x_i a_i + Σ y_i b_i + Σ z_i (a_i + b_i) = Σ (x_i + z_i) a_i + Σ (y_i + z_i) b_i = Θ(x + z, y + z)`;
- das Bild von `ker Ψ = L₀ ⊕ L₁ ⊕ L₂` ist `{(l₀ + l₂, l₁ + l₂)} = K_loc`;
- es entsteht ein kanonischer Isomorphismus `(J′ ∩ G′_in)/Im T ≅ K/K_loc`;
- ein `R_α ∈ J′ ∩ G′₀ ⊂ J′ ∩ G′_in` mit Darstellung `(r_α, 0, 0)` unter `Ψ` bildet auf `(r_α, 0) ∈ K` ab.

**[H] Einzelprüfung von Lemma K:**
- **Definition von `r_α`:** In Fall I gilt `w_P ∈ W^in_{0,P}` für alle `P ∈ A \ {0}`, also existieren Teilmengen `S_P ⊂ (0, P)` mit `w_P = Σ_{i ∈ S_P} a_i` für alle `P`. Da die Gruppen `(0, P)` eine Partition von `{1, …, κ₀}` bilden, ist `r_α = Σ_P α(P) 1_{S_P} ∈ F₂^{κ₀}` wohldefiniert und linear in `α ∈ A*`.
- **Teil (1) `(r_α, 0) ∈ K`:** `Θ(r_α, 0) = Σ_P α(P) Σ_{i ∈ S_P} a_i = Σ_P α(P) w_P = (α ⊗ id)(Σ_P P ⊗ w_P) = 0`. Richtig.
- **Teil (2) `(r_α, 0) ∈ K_loc ⟺ R_α ∈ Im T ⟺ α ∈ ker r̄`:**
  - Die zweite Äquivalenz ist die Definition von `r̄: A* → J′/Im T`, `α ↦ R_α + Im T`.
  - „⟹“: Aus `(r_α, 0) = (l₀ + l₂, l₁ + l₂)` mit `l_c ∈ L_c` folgt in Charakteristik 2 `l := l₁ = l₂ ∈ L₁ ∩ L₂` und `l = r_α + l₀` mit `l₀ ∈ L₀`. In `T(l)` sind die Komponenten in Farbe 1 und 2 null (`l ∈ L₁ ∩ L₂`), und in `(0, P)` steht `Σ_{i ∈ (0,P)} (r_α + l₀)_i a_i = Σ_{i ∈ (0,P)} (r_α)_i a_i + 0 = α(P) w_P`. Also `T(l) = R_α`.
  - „⟸“: Aus `R_α = T(l)` folgen `l ∈ L₁ ∩ L₂` (Farben 1 und 2) und `Σ_{i ∈ (0,P)} (r_α + l)_i a_i = α(P) w_P + α(P) w_P = 0` (Farbe 0), also `r_α + l ∈ L₀`. Damit ist `(r_α, 0) = (r_α + l, 0) + (l, l) + (0, l) ∈ K_loc`.
- **`e ≥ r` in Fall I:** Wegen `w ∈ G′_in` liegt `R_α ∈ J′ ∩ G′_in` für alle `α ∈ A*`. Die Abbildung `r̄` faktorisiert also über `(J′ ∩ G′_in)/Im T ↪ J′/Im T`, mithin `r = rank r̄ ≤ dim((J′ ∩ G′_in)/Im T) = e` (ORR Lemma G (3); ebenso direkt aus Teil (2) und `dim K/K_loc = e`). Richtig.
- **Teil (3), Rang `r`:** Die lineare Abbildung `φ: A* → K/K_loc`, `α ↦ [(r_α, 0)]`, hat nach (2) den Kern `ker r̄`. Mit `dim A* = 3` und `dim ker r̄ = 3 − r` hat ihr Bild Dimension `r`.
- **Teil (3), Summengleichheit bei `e = r`:** Wegen `dim(K/K_loc) = e = r = dim Im φ` ist `φ` surjektiv, also `K = K_loc + span{(r_α, 0) : α ∈ A*}`. Das trägt.

**Präzisierungen:**
1. **`⊕` statt `+` in OGL §7 (Z. 206, §1 Z. 32) und OFZ ((E4), §3.3 Z. 105):** Die Schreibweise `K = K_loc ⊕ ⟨(r_α, 0) : α ∈ A*⟩` ist **nur für `r = 3`** eine direkte Summe (`ker r̄ = 0`). Für `r < 3` existiert `α₀ ∈ ker r̄ \ {0}`, für das nach (2) `(r_{α₀}, 0) ∈ K_loc` gilt. Unter AGU Hilfssatz 2 (`w_P ≠ 0` an mindestens 6 Punkten) gibt es unter den 4 Punkten mit `α₀(P) = 1` mindestens 3 mit `w_P ≠ 0`, also `S_P ≠ ∅`, sodass `(r_{α₀}, 0) ≠ 0` ist. Dann gilt `K_loc ∩ ⟨(r_α, 0) : α ∈ A*⟩ ≠ 0`. Insbesondere hat dieser Schnitt in Zeile 4 `(10, 0, 2, I, 13)` (`r = 2`) Dimension 1. Eine direkte Summe entsteht erst, wenn `α` auf ein `r`-dimensionales Komplement von `ker r̄` in `A*` eingeschränkt wird; für alle `α ∈ A*` gilt nur die Summe `+`. (Die Prosa in OGL Z. 206 „Außer den lokalen Relationen und den `r_α` gibt es keine Relationen…“ trifft mit `+` zu.)
2. **Zitat `(ORR Lemma Z)` für `S_P` auf allen `P` (OGL §7 Z. 203):** ORR Lemma Z (4) wählt `S_P` nur für `P ∉ V_r` und setzt `S_P = ∅` für `P ∈ V_r`. Für Lemma K (1) bei `α ∉ ker r̄` wird `w_P = Σ_{i ∈ S_P} a_i` aber auf *allen* `P` einschließlich `V_r` gebraucht. Die Existenz folgt nicht aus Lemma Z (4), sondern direkt aus der Voraussetzung Fall I (`w ∈ G′_in`). Zudem ist `S_P` nur modulo `L_{0,P}` eindeutig; ein anderer Vertreter verschiebt `(r_α, 0)` um ein Element `(l₀, 0) ∈ K_loc`, lässt also die Restklasse `[(r_α, 0)] ∈ K/K_loc` (und damit `K_loc + span{(r_α, 0)}`) unverändert.
3. **Kleine Auslassung im Beweis und Eingänge:** In der Richtung `⟹` von (2) (OGL Z. 210) fehlt in der Formel der Summand `l₀` (`l = r_α + l₀`, der Beitrag `Σ_{i ∈ (0,P)} (l₀)_i a_i` verschwindet wegen `l₀ ∈ L₀`). Die Aussage „Die `r_α` sind dort gerade die nichtlokalen Relationen“ (OGL Z. 216) gilt streng nur bei `e = r` und modulo `ker r̄`. Lemma K übernimmt außerdem `ρ′ = 1` und die Lage der Punktrelation in einer einzigen Farbe (o. B. d. A. Farbe 0, ORR §2 / OPR §2).

### 1.2 (b) Lemma E (OGL §3), `slackS = 0` in den drei Zeilen und `e = r` — trägt

**[H] Lemma E (1)–(5):**
- **(1)** `G′ → B` ist surjektiv mit Kern `⟨w⟩` (`ρ′ = 1`), sodass `dim B_in = b′_in − [Fall I]`. Da `B_in ⊂ V ∩ (A ⊗ X_in)³`, liefert Lemma S `j + rank T + e_min − [Fall I] ≤ j + rank T + e − [Fall I] = dim B_in ≤ dim(V ∩ (A ⊗ X_in)³) ≤ f_j`. Bei `slackS = 0` steht links `f_j`, also herrscht überall Gleichheit: `e = e_min`, `dim B_in = f_j` und `V ∩ (A ⊗ X_in)³ = B_in`.
- **(2)** Mit `φ: V → (A ⊗ Q̄)³` (`Q̄ = X/X_in`, `d = 14 − j`) und (1) gilt `B ∩ (A ⊗ X_in)³ = B_in`, also `dim φ(B) = 25 − f_j =: s_B` und `dim φ(V) = 27 − f_j = s_B + 2`. Somit sind `φ(Y₁), φ(Y₂)` modulo `φ(B)` unabhängig. Zudem ist `Σ dim Ŝ_{c,P} = Σ (dim W′_{c,P} − dim(W′_{c,P} ∩ X_in)) ≤ 26 − b′_in`, was in Fall I (`b′_in = f_j + 1`) gleich `s_B` und in Fall II (`b′_in = f_j`) gleich `s_B + 1` ist. `Σ Ŝ_{c,P} = Q̄` folgt aus `pure-width`.
- **(3)** Für `Q′ ⊂ Q̄` mit Urbild `U ⊃ X_in` gilt `ker(φ|_V) ⊂ V ∩ (A ⊗ U)³ = φ|_V⁻¹((A ⊗ Q′)³)`. Nach dem Rangsatz und Lemma S ist `f_j + dim(φ(V) ∩ (A ⊗ Q′)³) = dim(V ∩ (A ⊗ U)³) ≤ f_{j + dim Q′}`.
- **(4)** In Fall I schließt `s_B = dim φ(B) ≤ Σ_c dim φ(B_c) ≤ Σ_{c,P} dim Ŝ_{c,P} ≤ 26 − b′_in = s_B` die Ungleichungskette: `W′_{c,P} ∩ X_in = W^in_{c,P}` überall und Direktheit von `Σ_P P ⊗ Ŝ_{c,P}` in jeder Farbe (sogar über die Farben).
- **(5)** `Θ: F₂^{2κ₀} → X_in` ist surjektiv (`X_in = span{a_i, b_i, a_i + b_i} = span{a_i, b_i}`), also `dim K = 2κ₀ − j`. Die Summenabbildung `L₀ ⊕ L₁ ⊕ L₂ → K_loc`, `(l₀, l₁, l₂) ↦ (l₀ + l₂, l₁ + l₂)`, hat Kern `{(l, l, l) : l ∈ L₀ ∩ L₁ ∩ L₂ = ker T}` der Dimension `k`. Mit ORR Lemma G (1) (`Σ_c dim L_c = 2κ₀ − j + k − e`) folgt `dim K_loc = 2κ₀ − j − e` und `dim K/K_loc = e`. (Hinweis: Teil (5) gilt bereits ohne `slackS = 0`.)

**[H]+[N] Nachrechnung der vier Fall-I-Zeilen** (mit `k = 0`, also `rank T = κ₀`, `e_min = r`, `f₁₂ = 22`, `f₁₃ = 24`):

| Zeile `(κ₀, k, r, Fall, j)` | `f_j` | `j + rank T + e_min − 1` | `slackS` | obere Schranke für `e` | Schluss |
|---|---:|---:|---:|---|---|
| `(8, 0, 3, I, 12)` | 22 | `12 + 8 + 3 − 1 = 22` | 0 | `e ≤ 3` (Lemma S) | `slackS = 0`, Lemma E (1) ⇒ `e = 3 = r` |
| `(9, 0, 3, I, 13)` | 24 | `13 + 9 + 3 − 1 = 24` | 0 | `e ≤ 3` (Lemma S) | `slackS = 0`, Lemma E (1) ⇒ `e = 3 = r` |
| `(10, 0, 2, I, 13)` | 24 | `13 + 10 + 2 − 1 = 24` | 0 | `e ≤ 2` (Lemma S) | `slackS = 0`, Lemma E (1) ⇒ `e = 2 = r` |
| `(8, 0, 3, I, 13)` | 24 | `13 + 8 + 3 − 1 = 23` | 1 | `e ≤ 3` (`Tot = 2·8 − 13 − e ≥ 0`) | `e ≥ r = 3` und `e ≤ 3` ⇒ `e = 3 = r` |

Die drei Zeilen mit `slackS = 0` und der Schluss `e = r` in allen vier Zeilen stimmen mit `opus-14-3-h6-gleichheit/ref/register.txt` (Z. 43, 44, 56, 83) sowie `opus-14-3-h6-fall-zwei/ref/register.txt` (Z. 38, 39, 49, 68) und OFZ §3.3 (Z. 107) überein. Übernommen (nicht hier neu hergeleitet) sind ORR Lemma G und die Werte `f₁₂ = 22`, `f₁₃ = 24` (Lemma S / OK E6).

### 1.3 (c) Anwendung in Dots Bericht §4 und §6 — trägt mit Präzisierung

**[H] Abgleich von §4 (`K`-Gleichung, Z. 156–164):**
- `m = 14, β = 25, u = 0, ρ′ = 1, k = 0` stimmt mit OGL §2 und OFZ §2, §3.3 überein.
- `K_loc = (L₀, 0) + (0, L₁) + diag L₂`, `K = K_loc + span{(r_α, 0) : α ∈ A*}`, `r_α = Σ_P α(P) indicator(S_P)`, `dim K/K_loc = r` und `dim X_in = j` stimmen mit OGL Lemma E (5) und Lemma K überein. Dot verwendet in Z. 159 bereits die korrekte Summe `+` statt OGLs `⊕`.
- Der Verweis auf `slackS = 0` in drei Zeilen und `Tot ≥ 0, e ≥ r` in `(8, 0, 3, I, 13)` als Beleg für `e = r` entspricht OFZ §3.3 Z. 107.
- In Dot §4.3 (Zeile 4, `r = 2`) werden Lemma K (1)–(3) korrekt verwendet (die Existenz von `α₀ ≠ 0` mit `(r_{α₀}, 0) ∈ K_loc`).

**[H]+[N] Abgleich von §6 (Tafel der vier Zeilen, Z. 228–236):**
Aus ORR Lemma G in Fall I folgt `β_in := dim B_in = b′_in − 1 = 3κ₀ − (Σ_c dim L_c) − 1`. Mit `e = e_min = r` gilt `Σ_c dim L_c = Tot = 2κ₀ − j + k − r`, also `β_in = 3κ₀ − Tot − 1`, sowie `s = 25 − β_in` und `v = 14 − j`:

| Zeile | `Tot` (Dot / OGL / OFZ) | `β_in = 3κ₀ − Tot − 1` | `s = 25 − β_in` | `v = 14 − j` | `s_B = 25 − f_j` (OGL) | Abgleich |
|---|---:|---:|---:|---:|---:|---|
| `(8, 0, 3, I, 12)` | `1 / 1 / 1` | `22` | `3` | `2` | `3` | gleich |
| `(8, 0, 3, I, 13)` | `0 / 0 / 0` | `23` | `2` | `1` | – (`slackS = 1`) | gleich (`s` = Komplement in `B^E`) |
| `(9, 0, 3, I, 13)` | `2 / 2 / 2` | `24` | `1` | `1` | `1` | gleich (auch OFZ §4) |
| `(10, 0, 2, I, 13)` | `5 / 5 / 5` | `24` | `1` | `1` | `1` | gleich (auch OFZ §4) |

Auch die Folgezahlen in der Spalte „erforderlicher Ausschluss“ von Dot §6 stimmen arithmetisch: `(8,0,3,I,12)`: `8 − 3 = 5`, `5 + 14 − 12 = 7`; `(8,0,3,I,13)`: `8 − 0 = 8`, `8 + 7 − 8 = 7`; `(9,0,3,I,13)`: `9 − 6 = 3`; `(10,0,2,I,13)`: `10 − 7 = 3`.

**Präzisierungen:**
1. **`dim K_loc = Tot` (§4 Z. 158) und `β_in = 3κ − Tot − 1` (§6 Z. 228):** Allgemein liefert ORR Lemma G nur `dim K_loc = 2κ₀ − j − e ≤ Tot` und `β_in = 3κ₀ − Σ_c dim L_c − 1 ≥ 3κ₀ − Tot − 1`. Gleichheit gilt wegen `k = 0` und **`e = e_min = r`**; in den vier Zeilen trifft beides zu.
2. **Verhältnis `s` zu `s_B`:** In den drei Zeilen mit `slackS = 0` gilt `β_in = f_j` und `s = s_B = 25 − f_j`. In `(8, 0, 3, I, 13)` (`slackS = 1`) ist `s_B` in OGL Lemma E nicht definiert; `s = 25 − 23 = 2` ist dort die richtige Zahl fehlender reiner Basispfade in `B^E` (da `B^E` direkt ist mit `dim B^E = 25` und `dim B_in = 23`).
3. **Schreibweise `K = K_loc + span{(r_α, 0)}` und `S_P`:** Dot §4 übernimmt die Summenform `+` ohne Hinweis auf das `⊕` in OGL §7 und nennt die Bedingung `w_P = Σ_{i ∈ S_P} a_i` (für *alle* `P`) erst implizit im übernächsten Satz.

### 1.4 (d) Programm im Prüferordner von OGL — trägt

`erkundung/char2-allgemein/opus-14-3-h6-gleichheit/` enthält **kein** Programm, das Lemma K (`r_α`, `K`, `K_loc`) selbst rechnet oder prüft. Vorhanden sind `src/quot.cpp`, `src/verify.py` und `src/register.py` (Satz Q unter Lemma E (2)/(3), Bahnenreduktion, Gegenproben und Restregister).

Ich habe `sh run.sh` in diesem Ordner laufen lassen (Umgebung: 4× `Intel(R) Xeon(R) CPU @ 2.00GHz`, `g++ -O2 -std=c++17`, `python3 -I -B`):
- **Gesamtlauf `time sh run.sh`:** nach ~593 s Wandzeit (16:54:26Z–17:04:19Z) durch das Werkzeug-Zeitlimit (600 s) mit Rückgabecode `-1` abgebrochen, nachdem Schritte 1–4 vollständig bestanden waren:
  - `OK matches ref/d1.txt`, `ref/d2.txt`, `ref/d3_p0.txt`, `ref/d3_p1.txt`
  - `OK j = 11: no slot configuration passes`
  - `OK verify.py confirms all 3 passing configurations for d = 1` und `all 65 passing configurations for d = 2`
  - `OK d = 1 rep 0, 1, 2: dump shapes checked 441 mismatches 0`
  - `OK d = 2 rep 0: dump shapes checked 39 mismatches 0`, `rep 7: dump shapes checked 23 mismatches 0`
- **Restschritte 5–10 getrennt ausgeführt (beide Läufe Rückgabecode `0`):**
  - Schritt 5 (`noqsym`, `verify.py sym`): Rückgabecode `0`, Laufzeit `2m0.270s` (`sym reps 654 survivors 306 full-orbit survivors 65 inconsistent 0`).
  - Schritte 6–10: Rückgabecode `0`, Gesamtlaufzeit `2m52s` (17:04:25Z–17:07:17Z), davon `quot 3 1 part=44/426 slack=1 list=1` `0m55.939s`:
    - `OK matches ref/slack1_rep44.txt`
    - `verify.py surv 3`: `span 4 of 5`, `surv lines 1 br 0 ind 1 ls 1`
    - `OK true condition: rep 44 fails`
    - `nobr part=0/40`: `survivors=11`
    - `OK matches ref/register.txt`
    - `OK falsified reference rejected`
    - `sha256sum -c SHA256SUMS`: alle 11 Dateien `OK`.

Alle sechs Referenzdateien (`ref/d1.txt`, `ref/d2.txt`, `ref/d3_p0.txt`, `ref/d3_p1.txt`, `ref/slack1_rep44.txt`, `ref/register.txt`) stimmen byteweise überein.

## 2. Teil 2: Was sich ergibt (vermutet)

1. **[V] Lean-Fassung von Lemma K:** In einer Formalisierung sollte Lemma K direkt als `K = K_loc + span{(r_α, 0) : α ∈ A*}` (mit `+`, oder `⊕` nur über einem Komplement von `ker r̄`) und mit `S_P` aus der Definition von Fall I (statt aus ORR Lemma Z (4)) formuliert werden; das erspart eine Sonderbehandlung für `r < 3` und für `P ∈ V_r`.
2. **[V] Kürzerer Anschluss über den Quotientenisomorphismus:** Der kanonische Isomorphismus `(J′ ∩ G′_in)/Im T ≅ K/K_loc` aus §1.1 bündelt ORR Lemma G (3), OGL Lemma E (5) und Lemma K (1)–(3) in einem kurzen Schritt ohne `slackS = 0` als Zwischenvoraussetzung.
3. **[V] Verbleibende nicht fremd gegengelesene Eingänge der vier Fall-I-Zeilen:** Mit dieser Gegenlesung von Lemma K und Lemma E liegen die nächsttieferen ungeprüften Eingänge der vier Zeilen bei `ORR Lemma G` (samt `Satz D`), `OPR §2` (Punktrelation in einer Farbe bei `ρ′ = 1`) und den Zahlenwerten `f₁₂ = 22`, `f₁₃ = 24` (`Lemma S` / `OK E6`).

## 3. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `opus-14-3-h6-gleichheit.md` ganz, `opus-gegenlesung-normalen-relationspreis.md` ganz, `chatgpt-f2-normalen-relationspreis.md` ganz, `opus-14-3-h6-rho-eins-rest.md` ganz, `opus-14-3-h6-fall-zwei.md` ganz, `opus-14-3-h6-saettigt.md` §§1–4, `antigravity-14-3-h6-u-eins-zwei-rest.md` §§1–5, sowie `run.sh`, `README.md`, `SHA256SUMS`, `src/register.py`, Kopf von `src/quot.cpp`, `ref/register.txt`, `ref/d3_p0.txt`, `ref/d3_p1.txt` aus `opus-14-3-h6-gleichheit/`, `ref/cases.txt` (Auszüge) aus `opus-14-3-h6-rho-eins-rest/` und `ref/register.txt` aus `opus-14-3-h6-fall-zwei/`.
- Nicht geändert: alle bestehenden Dateien im Repo. Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.
- Rechenzeit: `run.sh` (Teilabbruch nach ~593 s), Schritt 5 (`2m0.270s`), Schritte 6–10 (`2m52s`) sowie eine kurze Python-Prüfung der Tafelwerte (< 1 s).
