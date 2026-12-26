Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Lemma R und dem binären Abschluss von H6 (`antigravity-gegenlesung-lemma-r`)

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-lemma-r.md`. Lesestand: `main` bei `b2d170c` (Merge von Pull Request #2132).

Gegengelesen wurden `erkundung/char2-allgemein/opus-14-3-h6-rest.md` und der Ordner `erkundung/char2-allgemein/opus-14-3-h6-rest/` (vollständig: `core.hpp`, `search.cpp`, `scalar_h6.py`, `gen.py`, `regsub.py`, `par2.sh`, `run.sh`, `README.md`, `ref/`). Zum Abgleich wurden herangezogen: `opus-14-3-h6-ungesaettigt.md` (OUG) samt Ordner, `opus-14-3-h6-theta-zwei.md` (OTZ) samt `src/core.hpp` und `src/search.cpp`, `chatgpt-14-3-theta-zwei-binaer.md` (TZB), `chatgpt-14-3-h6.md` (H6), `opus-14-3-normalen.md`, `opus-14-3-kappa.md`, `opus-gegenlesung-h5-kette.md` (OGH5), `chatgpt-14-3-h5-ungesaettigt.md` (H5U), `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` (KD §§2.4–3.7), `antigravity-gegenlesung-h6-ungesaettigt.md` (AGH6) und `versuche/V-OH6R-h6-rest-nichtbinaer.md`.

Kennzeichnung jeder Aussage: *hergeleitet*, *nachgerechnet* oder *übernommen*; in Teil 2 zusätzlich *vermutet*.

---

## Teil 1: Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | §2: Korrektur beider Fehler und Bestand der Ausschlüsse von OTZ und OUG | **trägt mit Präzisierung** |
| (b) | §2.3: Beschleunigungen und θ = 4-Gegenrechnung | **trägt** |
| (c) | §3.2: Lemma R (Teile 1–3) | **trägt mit Präzisierung** |
| (d) | §3.3: Ausschlüsse der 24 θ = 3- und der 9 θ = 4-Zeilen aus Lemma R | **trägt mit Präzisierung** |
| (e) | §4: Skalarer Filter auf Typebene und Hängestelle §4.4 | **trägt mit Präzisierung** |
| (f) | Kodierung (`core.hpp`, `search.cpp`, `scalar_h6.py`) als Stichprobe | **trägt mit Präzisierung** |

Eine Lücke wurde nicht gefunden. Beide Fehler aus AGH6 sind korrekt behoben, die drei Beschleunigungen sind exakt (und alle neun θ = 4-Zeilen liegen in einer einzigen `S₃ × GL₂(F₂)`-Bahn um die unbeschleunigt gegengerechnete Zeile `37276`), Lemma R trägt mathematisch unter den angegebenen Eingängen (mit einer kleinen Notationspräzisierung in Schritt 2), und die 33 binären Restzeilen fallen korrekt unter Modus 1. Der nichtbinäre skalare Filter stimmt mit `ref/scalar.txt` überein, und die Hängestelle in §4.4 ist zutreffend benannt.

---

### (a) §2: Fehlerbehebung und Bestand früherer Ausschlüsse — trägt mit Präzisierung

- **Behebung der beiden Fehler (*hergeleitet* / *nachgerechnet*):**
  1. In `opus-14-3-h6-rest/src/core.hpp` Z. 111 ergänzt `if(b.full&&!a.full)continue;` die Dominanzprüfung in `models()`. Wegen der vorhergehenden Sortierung nach `(a.k, a.g)` und der Deduplizierung in `map<Graph,bool> all` (Z. 67, 92, mit `it->second = it->second && full`) bleibt jedes Modell mit `full = false` erhalten, wenn nur ein kleineres Modell mit `full = true` (engere Kappe `D_c − 11` statt `D_c − 6`) vorliegt. Eigener C++-Test am Gegenbeispiel aus AGH6 (`L = slot(1,1) | slot(2,1)`, `gap = 1`, `budget = 5`, `mode = 0`, `D = 9..14`): Die fehlerhafte Fassung in `opus-14-3-h6-ungesaettigt` liefert für `D ∈ {11,12,13,14}` nur `1` Modell `(k=0, full=1)`, die korrigierte Fassung liefert jeweils `28` Modelle (`(k=0, full=1)`, drei `(k=2, full=0)` und vierundzwanzig `(k=4, full=0)`).
  2. Der Zwischenspeicherschlüssel `b2cache` (Z. 288, 291) enthält `array<bool,3>{a[0]->full, a[1]->full, a[2]->full}` sowie `canonTriple(a), D, md, bud, O, cm`. Alle übrigen Felder von `Model` (`k, ker, im, lk, ld, li`) sind durch `g` eindeutig bestimmt, und `b2feasible`, `b2rec`, `b2eval`, `kcutok` und `wdim` lesen von `a[c]` sonst nichts.
- **Ergebnisgleichheit für OUG (*nachgerechnet*):** Ein eigener Lauf des korrigierten (beschleunigten) Programms auf den 312 Zeilen mit θ ≤ 3 ohne `R1STRICT` (2 Prozesse, 99 s) liefert `result_fast.txt` mit SHA-256 `74825ca7b525a1cc64155697ed4c353e82555cead2af9df564c93c2770d7850f`, identisch zu `ref/sha256-result.txt`.
- **Präzisierung 1 — Transitivität der Dominanz in §2.2 Punkt 2 (*hergeleitet*):** Dass die korrigierte Modellliste eine Obermenge der fehlerhaften ist, sollte ausdrücklich über die Transitivität der Grapheninklusion begründet werden: Wird ein Modell `b` (`full = false`) in der fehlerhaften Liste von einem kleineren `c` (`c.k < b.k`, `c.g ≤ b.g`, `c.full = true`) verdrängt, so kann das neu erhaltene `b` kein altes Überlebendes `a` (`b.k < a.k`, `b.g ≤ a.g`) aus der fehlerhaften Liste entfernen, weil `c` bereits vor `b` in `small` stand und `a` wegen `c.k < a.k`, `c.g ≤ a.g` schon in der fehlerhaften Liste entfernt hätte. Damit ist die neue Liste echt eine Obermenge der alten, und jedes neue `a` besitzt ein kleineres `b` in der alten Liste (`b.k < a.k`, `b.g ≤ a.g`).
- **Präzisierung 2 — Sättigungsfall bei OTZ in §2.2 Punkte 3–4 (*hergeleitet*):** Geprüft gegen `opus-14-3-h6-theta-zwei/src/core.hpp` Z. 111 und 131–165. OTZ bricht nach `if(ksum<bud){return true;}` ab und wendet `B'` nur bei Sättigung `ksum == bud` an. Kommt durch die Korrektur ein neues Tripel mit `a` (statt eines alten `b` mit `b.k < a.k`, `b.g ≤ a.g`) hinzu, das alle monotonen K-Schnitt- und Budgetbedingungen erfüllt, so erfüllt das alte Tripel mit `b` dieselben Bedingungen und hat eine echt kleinere Kernsumme (`ksum < bud`). OTZ hätte die Maske also bereits über `b` angenommen. Jeder OTZ-Ausschluss bleibt daher bestehen, ohne dass `B'` überhaupt noch verglichen werden muss. (Für den Vergleich OTZ vs. OUG bei Sättigung stimmt §2.2 Punkt 4 ebenfalls: `smax(u) = max(0, (2u−12)/9)` liefert bei `Σu_c = 24` und `6 ≤ u_c ≤ 16` stets `min_c 2(u_c + smax(u_c)) ≤ 16` — *nachgerechnet* für alle Tripel —, und bei `u_c < 6` verwirft OUG wegen `smax = -1`, während OTZ `max(0, …)` benutzt; OUG ist also durchweg strenger.)

---

### (b) §2.3: Beschleunigungen und θ = 4-Gegenrechnung — trägt

- **Symmetrie im Zwischenspeicherschlüssel (*hergeleitet* / *nachgerechnet*):** `SYM[1008][64]` und `canonTriple` (`core.hpp` Z. 272–287) lassen `GL₃(F₂)` (168 Abbildungen auf `A`) × `GL₂(F₂)` (6 Abbildungen auf `K`) simultan über `g ⊗ h` auf `(A ⊗ K)` in allen drei Farben wirken und halten die Labelkomponenten fest. Ein eigener C++-Test prüft erschöpfend: `nsym = 1008`, alle `1008` Abbildungen sind paarweise verschieden, linear und bijektiv auf `F₂⁶`, bilden die Menge der 21 Rang-eins-Tensoren `{tn(p, k)}` auf sich ab (`bad_bij = 0`, `bad_lin = 0`, `bad_r1 = 0`), und `canonTriple` liefert auf einem Testtripel unter allen `1008` Abbildungen exakt denselben kanonischen Vertreter (`0` Fehler). Alle von `b2feasible` ausgewerteten Größen (`k, ker, im`, Direktheit `B.d == bdim`, `classes`, `wdim`, `boundB2`, Menge der Rang-eins-Erweiterungen, `C.cap`) bleiben invariant; `lk[k]` und `li[k]` werden durch `h ∈ GL(K)` nur permutiert, und `kcutok` sowie Z. 260 quantifizieren symmetrisch über alle `k ∈ {1,2,3}`. Die Kontextgrößen `(D, md, bud, O, cm, full)` stehen unverändert im Schlüssel.
- **Memo gescheiterter Zustände (*hergeleitet*):** `fail` (`core.hpp` Z. 220, 238–241, 293) ist streng lokal zu einem einzelnen Aufruf von `b2feasible` (fester Kontext `C`). Der Farbindex `c` ist durch die Invariante `ext[0..c−1] = 0` eindeutig durch `ext` bestimmt (nur `ext[c]` am ersten Nichtnull-Index wird dekrementiert). `m` wird bei Rückkehr vollständig restauriert (`m[c] = keep`), und `m[c].full` wird in `b2rec`/`b2eval` nicht mehr gelesen (`C.cap[c]` ist fest in `C`).
- **Frühes Verwerfen über `kcutok` (*hergeleitet*):** Alle vier Bedingungen in `kcutok` (`core.hpp` Z. 203–215) sind unter Teilräumen erblich: direkte Summe der reinen K-Räume (`B.d == bdim`), `bdim + ctz(classes(a, cm, 0)) ≤ 3`, `ctz(classes(a, cm, k)) + sum lk[k] ≤ 1` und `lk[k] ≤ 1`. Weil `(0,0,0) ∈ cm` und `0 ∈ g[0]`, gilt `classes ≥ 1` immer (kein `ctz(0)`).
- **Unabhängige Gegenrechnungen ohne Beschleunigungen (*nachgerechnet*):** Ein aus `opus-14-3-h6-ungesaettigt/src/` erzeugtes Programm mit ausschließlich den beiden Fehlerkorrekturen aus §2.1 (`search_nospeed`) liefert zeichengleich dieselbe Ausgabe wie `search_fast`:
  - alle `24` θ = 3-Zeilen unter `R1STRICT`: identisch (323 s, 2 Prozesse);
  - alle `150` θ = 2-Zeilen ohne `R1STRICT`: identisch (18 s, 2 Prozesse).
- **Die acht übrigen θ = 4-Zeilen (*hergeleitet* / *nachgerechnet*):** Alle neun θ = 4-Zeilen (`31159, 31250, 31341, 32764, 32845, 32926, 37214, 37245, 37276`) haben identisches `cm = (0, 21, 42, 63)` (Diagonale) und `nat = (0, 0, 0)` und unterscheiden sich nur in der Position der `(13, 2, 7)`-Farbe neben zwei `(9, 0, 2)`-Farben sowie in der Wahl der `trans`-Maske aus `{6, 10, 12}` (einzeln freies Label `3, 2` bzw. `1`). Per Python-Skript nachgerechnet: Alle `9` Zeilen bilden **eine einzige Bahn** der Größe `9` unter `S₃` (Farbpermutation) × `GL₂(F₂)` (simultaner Labelbasiswechsel auf `D = F₂²`, der `cm` erhält). Die unbeschleunigte Gegenrechnung auf `37276` (*übernommen* aus Opus §8: `37276 EXCL 27653`) deckt mathematisch also alle neun θ = 4-Zeilen ab. Zudem ergab ein eigener beschleunigter Nachlauf auf `31159` und `37276` unter `R1STRICT` (467 s, 2 Prozesse):
  - `31159 EXCL 27653` (`jcalls 3651`, `nodes 27653`, `b2calls 6698`, `localtypes 826`),
  - `37276 EXCL 27653` (`jcalls 3651`, `nodes 27653`, `b2calls 6698`, `localtypes 2340`).

  (Die unterschiedliche Zahl `localtypes` spiegelt nur die Reihenfolge der `Lin`-Basisvektoren für `trans = 12` vs. `6` wider.)

---

### (c) §3.2: Lemma R — trägt mit Präzisierung

Eingänge (*übernommen*): binärer Zweig (`ℰ: X → A ⊗ M` binär und surjektiv, `M = F₂⁴`, `K = ker ℰ`, `dim K = 2`), Normalenungleichung `(N)`: `12 ≤ 2u_c − 9s_c` (aus `opus-14-3-kappa.md` §4.1 Z. 141, Herleitung *hergeleitet*: `dim(Σ_p p^⊥ ⊗ M_{c,p}) ≤ 3s_c + 2 Σ_p (dim M_{c,p} − s_c) = 3s_c + 2(u_c + s_c − 7s_c) = 2u_c − 9s_c`), Satz L aus TZB §2.1–2.2, sowie Lemma P aus KD §3.5 (Gestalt einer vollen reinen Punktrelation).

- **Teil (1) `α(R_L) ⊂ ⟨a⟩` (*hergeleitet*):** Eine volle reine Punktrelation `ρ̃ = (p ⊗ w_p)_{p ≠ 0}` mit `w_p ∈ W_{c,p}`, `Σ_p p ⊗ w_p = 0` liefert nach `id ⊗ ℰ` die Gleichung `Σ_p p² ⊗ α_p = 0`, wegen der einzigen Relation `Σ p² = 0` in `S` also eine konstante Richtung `a ≠ 0` mit `a ∈ M_{c,p}` für alle sieben `p ≠ 0`. Gäbe es `r ∈ R_L` mit `a′ = α(r) ∉ ⟨a⟩`, so lieferte dessen Realisierung `p ⊗ v_p(r) ∈ D_c` (rein in `B_c ⊂ D_c` bei `t_p = 0`, einfacher Vertreter in `D_c` bei `t_p ≠ 0`) ebenso `a′ ∈ M_{c,p}` für alle `p ≠ 0`. Damit wäre `⟨a, a′⟩ ⊆ ⋂_p M_{c,p}`, also `s_c ≥ 2`. Aus `(N)` folgt `12 ≤ 2u_c − 18`, also `u_c ≥ 15`, im Widerspruch zu `u_c = dim D_c − κ_c ≤ dim D_c ≤ 14`. (Direkte Gegenkontrolle: `S ⊗ ⟨a, a′⟩` hat Dimension `12`; modulo `⟨a, a′⟩` hat der Normalenspann in `A^* ⊗ (M/⟨a, a′⟩)` Dimension `6` und braucht mindestens `3` weitere Dimensionen in `U_c`, also `u_c ≥ 15`.)
- **Teil (2) Verschiebung um Vielfache der reinen Relation (*hergeleitet*):** Nach (1) existiert eine lineare Form `φ: R_L → F₂` mit `α(r) = φ(r)·a`. Setze `v′_p(r) := v_p(r) + φ(r)·w_p` für alle `p ≠ 0`. Dann gilt:
  1. `r ↦ v′_p(r)` ist linear in `r`;
  2. `p ⊗ v′_p(r) ∈ D_c`, da `p ⊗ v_p(r) ∈ D_c` und `p ⊗ w_p ∈ B_c ⊂ D_c`;
  3. `[p ⊗ v′_p(r)] = [p ⊗ v_p(r)] + φ(r)·[p ⊗ w_p] = t_p + 0 = t_p` in `T_c = D_c / B_c` (unverändertes Labelmuster);
  4. `Σ_p p ⊗ v′_p(r) = Σ_p p ⊗ v_p(r) + φ(r)·Σ_p p ⊗ w_p = 0`;
  5. `ℰ(v′_p(r)) = p ⊗ (α(r) + φ(r)·a) = 0`, also `v′_p(r) ∈ K` für alle `p ≠ 0`.

  Damit lässt sich die Konstruktion aus TZB §2.2 auf ganz `C_L = R_L` (`h = 0`) anwenden: Für jedes `t ∈ J_p = pr_p(R_L)` liefert ein `r ∈ R_L` mit `r_p = t` einen einfachen `K`-Vertreter `p ⊗ v′_p(r) ∈ D_c ∩ (A ⊗ K)`. Linear gewähltes `j_p: J_p → K` ist injektiv (`t ≠ 0 ⇒ j_p(t) ≠ 0`). Für jedes `r ∈ R_L` liegt die Differenz `p ⊗ (j_p(t_p) + v′_p(r))` in `B_c` und hat zweites Argument in `K`, ist also ein einfacher Tensor in `B_c^K = span{q ⊗ k : q ⊗ k ∈ B_c, k ∈ K}`; Summieren über `p` ergibt `Σ_p p ⊗ j_p(t_p) ∈ B_c^K`. Die Räume `D_c`, `U_c`, `E_c = D_c ∩ (A ⊗ K)` und `B_c` selbst bleiben unverändert, sodass der K-Graph `G_c` weiterhin ein echter unterer Raum des tatsächlichen `K`-Anteils ist und K-Schnitt sowie `B″` unverändert gelten.
- **Teil (3) Modus 1 genügt (*hergeleitet*):** Aus `s_c ≥ 1` und `(N)` folgt `12 ≤ 2u_c − 9`, also `u_c ≥ 11` und `κ_c = dim D_c − u_c ≤ dim D_c − 11`. Zusammen mit `h = 0` aus (2) ist dies exakt Modus 1.
- **Präzisierung (Notation und Voraussetzung, *hergeleitet*):** Im Beweistext (Z. 116–120) steht „Ersetze jede Labelrelation `r` durch `r′ = r + φ(r)·ρ̃`“ und „`α(ρ̃) = a`“. Streng genommen ist `r ∈ R_L` ein Labeltupel und `ρ̃` eine reine Tensorrelation (mit Labeltupel `0`); ersetzt wird nicht das Labeltupel `r`, sondern seine *Tensorrealisierung* `(p ⊗ v_p(r))_{p ≠ 0} ↦ (p ⊗ (v_p(r) + φ(r)w_p))_{p ≠ 0}`. Außerdem ist `α` nur auf `R_L` definiert; „`α(ρ̃) = a`“ meint die konstante `M`-Richtung von `ρ̃`. In der Satzformulierung sollte zudem explizit vermerkt sein, dass `(N)` (Normalenrang 12) gilt und `ρ̃` eine volle reine Punktrelation in `B_c` im Sinne von KD §3.5 Lemma P ist (dies deckt sich mit dem Prüfhinweis Z. 131).

---

### (d) §3.3: Ausschlüsse der 24 θ = 3- und der 9 θ = 4-Zeilen — trägt mit Präzisierung

- **Struktur der 33 Zeilen und Variantenwahl (*nachgerechnet* / *hergeleitet*):** Alle 24 Überlebenden von OUG bei θ = 3 haben `dim D` als Permutation von `(9, 8, 13)` und `gap = (0, 0, 2)` an derselben Position (`ref/survivors.txt`, `ref/register.txt`). Alle 9 θ = 4-Zeilen haben `dim D` als Permutation von `(9, 9, 13)` und `gap = (0, 0, 2)`. Es treten weder `gap ≥ 4`, `ρ = 2` noch `dim D_c ≥ 15` auf. Die einzigen Varianten in `search.cpp` Z. 58–73 sind `ρ = 0` und `ρ = 1` auf der `(13, 2)`-Farbe. Mit `R1STRICT` setzt `search.cpp` Z. 66–67 `puremode(c) = 1` für `r.D[c] ≤ 14`. In `models()` (`core.hpp` Z. 62, 68, 70) bedeutet das `hmax = 1` (nur `h = 0`) und `cap = min(budget, D − 11)`, in `b2feasible` (Z. 295–296) `full = true` und `C.cap[c] = D[c] − 11`. Das setzt Lemma R exakt um.
- **Nachrechnungen (*nachgerechnet*):**
  - Alle `312` Zeilen mit θ ≤ 3 unter `R1STRICT`: `312 EXCL`, `0 SURV` (93 s, 2 Prozesse).
  - Verfälschte Gegenprobe (a) (`R1STRICT` mit `b2mode = 1` auf den 24 θ = 3-Zeilen): `24/24 SURV`, also erkannt.
  - θ = 4 unter `R1STRICT` auf `31159` und `37276`: beide `EXCL 27653` (467 s, 2 Prozesse), was über die Bahn aus (b) alle 9 θ = 4-Zeilen abdeckt. Die übrigen sieben Zeilen und `ref/sha256-strict.txt` habe ich nicht separat neu berechnet.
- **Präzisierung 1 — Handrechnung zu θ = 4, Z. 145–150 (*nachgerechnet*):** Die `B″`-Werte stimmen exakt: Bei `κ = (2, 2, 0)`, `u = (7, 7, 13)`, `ε = 3` liefert `EVTAB[3]` das Maximum `18 < 19 = |Ω|` (über `(4, 4, 4)`); bei `κ = (2, 2, 1)`, `u = (7, 7, 12)`, `ε = 2` liefert `EVTAB[2]` das Maximum `17 < 19` (über `(3, 3, 3)`). Bei `κ₂ = 1` und `k₀ ≠ k₁` gilt tatsächlich `dim W_{p,q} ≤ 1` für jedes Paar `(p, q)`. Präzisierend ist festzuhalten, dass dies allein `d = Σ dim W_{p,q} ≥ 2` über zwei verschiedene Paare `(p, q)` mit demselben `p + q` noch nicht ausschließt; der Ausschluss ruht, wie im Text auch gesagt, auf der Suche.
- **Präzisierung 2 — Querverweis in der Folgerung, Z. 154 (*übernommen*):** Dort steht „OUG §5 (θ = 2 und (R0), (R1) bei θ = 3)“. In `opus-14-3-h6-ungesaettigt.md` stehen diese Ergebnisse in **§4** (§4.1, §4.2, §4.4); §5 behandelt dort die übrigen Werkzeuge und den bedingten `R1STRICT`-Lauf.
- **Geltungsbereich (*übernommen*):** Wie im Bericht offengelegt, gelten die Ausschlüsse relativ zu TZB (Satz L, L1, K-Schnitt), `(IH₁₄)`, KD Satz D / Lemma P, `(N)` aus `opus-14-3-normalen.md` / H6 und dem Zeilengenerator aus OTZ.

---

### (e) §4: Skalarer Filter auf Typebene und Hängestelle §4.4 — trägt mit Präzisierung

- **Formeln aus §4.1 (*hergeleitet*):** Bei H6 (`π′ = 2`, `m = 14`, `β = 25`) tritt `β − m = 11` an die Stelle von `10` in H5 (`π′ = 3`, `β = 24`), sodass `dim R_* = s_* − q_* = (β − b) − (m − j) = 11 − t` und `δ = 11 − g` in `(D2)`. Die vier Bedingungen (i)–(iv) aus OGH5 P6 sind korrekt wiedergegeben.
- **Nachrechnung von `scalar_h6.py` und §4.4 (*nachgerechnet*):**
  - `python3 -I erkundung/char2-allgemein/opus-14-3-h6-rest/src/scalar_h6.py` reproduziert `ref/scalar.txt` (67 Zeilen) zeichengleich (`Y11`: 9 Typen, `0` Einzelslots, `108` Paare, `ω = 3`; `Y12`: 9 Typen, `12` Einzelslots `4567`, `174` Paare, `ω = 13`; `u = 1`: 18 Typen, `18` Einzelslots `234567`, `207` Paare, `ω = 19`; `u = 2`: 31 Typen, `21` Einzelslots, `210` Paare, `ω = 21`).
  - Gegenprobe `--drop-tau4`: Alle 9 `Y11`-Zeilen erhalten `6` Einzelslots (`points 23`, `pairs 141`, `omega 8`). Eigener Test zeigt ein Beispiel für `τ(1), τ(2)`: Slot `(0, 2)` mit `n₁ = (0, 0, 0)`, `n₂ = (1, 0, 0)`. Das Verbot bei `Y11` entsteht erst an `τ(4)`.
  - Die Zahlen aus §4.4 wurden unabhängig in C++/Python nachgerechnet: universeller Einzelslottest für `(0, 1)` ergibt `1368 / 262144` zulässige Referenzpaare; bei `δ = (2, 2, 0)` (mit `K₂ = D`) ergeben sich `408` für Slot `(0, 1)` und `768` für Slot `(2, 1)`.
- **Hängestelle §4.4 (*hergeleitet* / *übernommen*):** Die drei benannten fehlenden Eingänge treffen genau den Kern: (1) fehlendes Sättigungs- bzw. Schlüsselregister des nichtbinären H6 (also unbekanntes `t` und `g`), (2) fehlendes `P1` (`β_c − w_c ≤ 1`, im binären H6 bereits verletzt durch `(β_c, w_c) = (11, 9)`) und fehlendes `P2` (keine Ausrichtung ohne `K(C)`), sowie (3) Satz M (FTZ), wonach ein Ausschluss die Länge `m = 14` benutzen muss.
- **Präzisierung 1 — Paarzählung ohne Schleifen (*hergeleitet*):** `scalar_h6.py` Z. 152 zählt mit `itertools.combinations(pos, 2)` nur Paare *verschiedener* Slots (ohne Selbstpaare `(s, s)`). Bei `Y11` ist der Graph ohnehin schleifenfrei (keine Einzelslots, vgl. OGH5 P6), sodass `ω = 3` und `108` exakt sind. Bei `Y12`, `u = 1` und `u = 2` (mit Einzelslots) gibt die Spalte `pairs` hingegen nur Paare verschiedener Slots an (höchstens `210`).
- **Präzisierung 2 — Offenlegung Punkt 2 und Unabhängigkeit von Bedingung 5 bei `Y11` (*hergeleitet* / *nachgerechnet*):** Dass die Übertragbarkeit von Punkt 2 (`ν(d) + σ` für jedes Produkt der Klasse `d`) auf H6 offen ist, kennzeichnet §4.2 korrekt als **[V]**. Ergänzend: Für `Y11` ist Bedingung 5 (Labeltyp `K_c`) für das Einzelslotverbot nicht einmal nötig; ein eigener Test ganz ohne Labeltypbedingung findet über alle 21 Einzelslots und alle `Y11`-Referenzpaare keinen einzigen Treffer für `τ(1), τ(2), τ(4)`. Ferner ist `(x, y) = (0, 0)` in `ALLREF` und `yval` (`scalar_h6.py` Z. 91–92, 146) absichtlich eingeschlossen (eine Referenz darf auf Breite eins verschwinden), was den Filter sicher macht.

---

### (f) Kodierung als Stichprobe — trägt mit Präzisierung

**Geprüft:**
- `opus-14-3-h6-rest/src/core.hpp`: vollständig gelesen, gegen `opus-14-3-h6-ungesaettigt/src/core.hpp` gedifft, Bug-1-Gegenbeispiel sowie `SYM`, `canonTriple` und `boundB2raw == boundB2` (für `6 ≤ u₀ ≤ u₁ ≤ u₂ ≤ 16`, `ε ≤ 5`, `0` Abweichungen) in einem eigenen C++-Test geprüft.
- `opus-14-3-h6-rest/src/search.cpp`: vollständig gelesen, gegen OUG `search.cpp` gedifft; `R1STRICT`, `puremode` und Variantenliste geprüft; ausgeführt auf den 312 Zeilen (θ ≤ 3) mit und ohne `R1STRICT`, auf den 24 θ = 3-Zeilen mit `b2mode = 1` sowie auf `31159` und `37276` mit `R1STRICT`.
- `opus-14-3-h6-rest/src/scalar_h6.py`: vollständig gelesen, gegen die Beschreibung in §4.2 sowie gegen `scalar_own.py` aus OGH5 abgeglichen und mit sowie ohne `--drop-tau4` ausgeführt.
- `opus-14-3-h6-rest/src/gen.py`, `regsub.py`, `par2.sh`, `run.sh`, `README.md`: gelesen; `gen.py` ausgeführt (SHA-256 `f9fa1c5f…`, identisch zu `ref/sha256-rows.txt`); `diff -q` von `gen.py`, `evtab.cpp`, `ev.hpp`, `mkev.py`, `lines.py`, `types.py`, `regsub.py`, `par2.sh` sowie den sieben von OUG übernommenen `ref/`-Dateien ergab byteweise Gleichheit.
- `opus-14-3-h6-theta-zwei/src/core.hpp` (Z. 90–166) und `src/search.cpp`: zum Abgleich von §2.2 herangezogen.

**Befund:** Keine funktionale Abweichung zwischen Bericht und Code.
- **Präzisierung (veralteter Kommentar in `core.hpp` Z. 51–52):** Dort steht noch „`1 colour carries a full pure relation (dim D_c <= 12: no label comparison besides it)`“. Tatsächlich lässt `models()` in Modus 1 (`hmax = 1`, `cap = D − 11`) *billige* Labelvergleiche (`h = 0`) zu. Für `D ≤ 12` bleibt dafür kein Raum (`cap ≤ 1`), für `D ∈ {13, 14}` unter `R1STRICT` (Lemma R) ist dies jedoch gerade das beabsichtigte Verhalten (in `search.cpp` Z. 62–65 ist es korrekt beschrieben).

**Nicht erneut ausgeführt:** `run.sh` als Ganzes mit `FULL=1` (`evtab`, `lines`, `types` sind byte-identisch zu OUG und bereits in AGH6 nachgerechnet), sowie die übrigen sieben θ = 4-Zeilen unter `R1STRICT` (wegen der Äquivalenz zu `37276` aus (b); `ref/sha256-strict.txt` selbst wurde nicht neu gehasht).

---

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet — `u = 0, Y11` als erster Angriffspunkt für ein nichtbinäres H6-Schlüsselregister:** Da die Lage `u = 0` mit beiden Y am selben Punkt als einzige der vier nichtbinären Lagen bereits ohne Typbedingung alle Einzelslots verbietet (`ω = 3`), lässt sich der Ansatz aus `chatgpt-14-3-h5-saettigung.md` und H5U dort am ehesten ansetzen. Voraussetzung wäre zuerst ein Schlüssel- und Sättigungsregister für `Y11` sowie die Klärung, ob eine Punktdirektheit (als Ersatz für `P1`/`P2`) bei Keilrang `r_σ = 1` über den Keilpunkt `a₀` (FTZ Lemma S1, gültig für `θ ≤ 2`) trägt.
2. **Vermutet — Schärfung des skalaren Filters für `Y12`, `u = 1` und `u = 2` durch mehr Struktur:** Auf Typebene lassen diese drei Lagen 12, 18 bzw. 21 Einzelslots zu, weil weder aktive Schlüsselbedingungen (wie `(S1)` in H5U) noch die Länge `m = 14` eingehen. Ein erster, günstiger Test vor einem vollen Schlüsselregister wäre, im Breite-1-Filter feste lokale Relationen aus den `2 − u` Y-Referenzen (bzw. bei `u = 1` eine feste Y-Gerade) oder einen Breite-2-Test zu erzwingen, um zu sehen, ob die Einzelslots dort überhaupt ohne aktive Schlüssel schrumpfen.
3. **Vermutet — `S₃ × GL₂(F₂)`-Kanonisierung der Zeilendaten:** Bei θ = 4 bildeten alle neun Zeilen eine einzige Bahn unter Farbpermutation und Labelbasiswechsel auf `D`. Eine entsprechende Kanonisierung vor dem Suchlauf (neben der bereits vorhandenen `GL₃(F₂)`-Kanonisierung der Punktmasken) könnte künftige Läufe ähnlicher Struktur (etwa in anderen Profilen oder bei `m = 15`) deutlich verkürzen, ohne die Suche zu verändern.

---

## Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, Auftrag, `opus-14-3-h6-rest.md` samt Ordner (wie in (f)), OUG samt `src/` und `ref/`-Diff, OTZ samt `src/core.hpp` und `src/search.cpp`, TZB, H6, `opus-14-3-normalen.md` (§§0–10), `opus-14-3-kappa.md`, OGH5, H5U (§§0–7), KD (§§2.4–3.7), AGH6, `versuche/V-OH6R-h6-rest-nichtbinaer.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` wurden nicht gelesen (Auftrag außerhalb der Stufen).
- **Projektgedächtnis:** Nichts eingeblendet, nichts hineingeschrieben.
- **Verbrauch:** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeiten (je unter 30 Minuten, auf bis zu 4 Kernen): `scalar_h6.py` samt `--drop-tau4` (< 1 min), C++-Tests zu Bug 1 / `SYM` / `canonTriple` / `boundB2` / `1368` (< 1 min), `search_fast` auf 312 Zeilen ohne `R1STRICT` (99 s) und mit `R1STRICT` (93 s), `b2mode = 1` auf 24 Zeilen (< 5 s), `search_nospeed` auf 24 θ = 3-Zeilen mit `R1STRICT` (323 s) und auf 150 θ = 2-Zeilen (18 s), `search_fast` mit `R1STRICT` auf `31159` und `37276` (467 s).
