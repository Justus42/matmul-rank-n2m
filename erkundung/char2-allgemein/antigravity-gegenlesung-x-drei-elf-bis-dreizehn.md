Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Teile XI, XII und XIII

- Auftrag: [auftrag-antigravity-gegenlesung-x-drei-elf-bis-dreizehn.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-x-drei-elf-bis-dreizehn.md)
- Gegenstand:
  - Teil XI: [chatgpt-f2-x-drei-elf.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf.md), Prüferordner `chatgpt-f2-x-drei-elf/`
  - Teil XII: [chatgpt-f2-x-drei-zwoelf.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf.md), Prüferordner `chatgpt-f2-x-drei-zwoelf/`
  - Teil XIII: [chatgpt-f2-x-drei-dreizehn.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn.md), Prüferordner `chatgpt-f2-x-drei-dreizehn/`
- Lesestand: `main` bei `ca24f1e`.
- Vorbericht: [antigravity-gegenlesung-x-drei-acht-bis-zehn.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/antigravity-gegenlesung-x-drei-acht-bis-zehn.md).

Kennzeichnung jeder Aussage: **hergeleitet**, **nachgerechnet**, **übernommen** oder **vermutet**.

---

## Teil 1: Urteil

### Übersicht

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | XI: T11 (Transversaltransport) und G11 (gemeinsame Blockkarte, affine Koeffizienten in Y/ν) | trägt mit Präzisierung |
| (b) | XI: R11 und Symmetriereduktion über `GL(J)` | trägt mit Präzisierung |
| (c) | XII: Lemma N12 (Normalenpreis) und acht Normalzertifikate für `k₂ = 1` | trägt |
| (d) | XII: S12, M12 (insbesondere M12.2) und Slot-DP | trägt |
| (e) | XII: Br12 (Äquivalenz für die gemeinsame Kreuzbasis) | trägt mit Präzisierung |
| (f) | XIII: Br13 (oberer Ausgangsspann) und 58 Wurzel-Normalzertifikate | trägt mit Präzisierung |
| (g) | XIII: J13, C13 und K13 (insbesondere K13.2 mit unsichtbaren Referenzbits) | trägt mit Präzisierung |
| (h) | XIII §6.1: Strukturaussage R13 (Hyperebene mit Rang-eins-Normale, `dim J = 4`) | trägt |
| (i) | Die Kette: Übergaben `153 → 41 → 21 → 9` und Behandlung gedeckelter Zeilen | trägt mit Präzisierung |
| (j) | Prüferordner: Läufe der drei `run.sh`, Referenzen und Gegenproben | trägt |

Keiner der Punkte (a)–(j) erhält das Urteil „trägt nicht“. Die gesamte Kette `153 → 41 → 21 → 9` ist **geprüft** relativ zu den aus VIII–X (und den dortigen Vorquellen inkl. NR/GNR) **übernommenen** Eingängen. Alle drei `run.sh` liefen mit Rückgabecode `0` durch und reproduzierten sämtliche Referenzen byteidentisch. Keine gedeckelte Zeile wird als Ausschluss gezählt.

---

### (a) XI: T11 und G11 — trägt mit Präzisierung

**T11 (Transversaltransport):**
- **hergeleitet:** Für jede Farbe `c` ist `L_c` der Raum der sichtbaren Labelbits (`dim L_c = 2 − j_c`). Die Ortsbedingungen in `(L)` erzwingen, dass die an einem festen Punkt `P` repräsentierbaren Labels einen Unterraum bilden und zwei gleiche Labels an `P` eine reine Differenz in `W'_{cP}` haben. Der Quotient `η: L_c → A ⊗ (Ŵ_c / W_c)` annihiliert `N_c` (Spann aller an mindestens zwei Punkten repräsentierten Labels, da sich zwei verschiedene binäre Geraden in `0` schneiden). Daraus folgen `t ≤ dim L_c − dim N_c` und zusammen mit `(Q)` `t ≥ max(0, ⌈(17 − j_c − 2β_c + 3g_c)/3⌉)`.
- **hergeleitet:** Bei `dim L_c = 2, dim N_c = 1, t = 1` liegen alle nicht in `N_c` enthaltenen Labels in derselben nichtnulligen Nebenklasse und haben dasselbe nichtnullige `η`-Bild `P ⊗ v` mit eindeutigem linken Punkt `P`. Das nachträgliche Abschließen je Punkt (`localclosed`) vergrößert ggf. `N_c`, bevor `GL10` erneut angewandt wird.
- **nachgerechnet:** [closure.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/closure.py#L3-L22) implementiert `localclosed` und `checkclosed` exakt. [audit_xi.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/audit_xi.py#L6-L56) bestätigt alle `722` negativen Entscheidungen unabhängig (`('gap', 8), ('right quotient', 528), ('transporter point', 186)`), samt Mutant für Form `35`, Farbe `2`.

**G11 (gemeinsame Blockkarte und affine Rekonstruktion):**
- **hergeleitet:** Die Zerlegung von `(A ⊗ W_c)/B_c` in Einpunktblöcke `Q_R = A/⟨R⟩` und ggf. einen Relationsblock `Q_S` (`|S| ≥ 3` wegen `f₁ ≤ 1`, `ρ′ = 0`) sowie die Kopplung aller vier gemeinsamen `Y`-Verschiebungen und aller `ne` gemeinsamen `ν`-Verschiebungen sind konsistent. Für `t = 1` wird ein tatsächliches transversales Auftreten als Komplement fixiert; alle anderen liegen nach T11 am selben Punkt, und ihre Differenzen liegen in `N_c` und damit bereits in den Ortsgleichungen.
- **nachgerechnet:** In [prep.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/prep.py#L25) erzwingt `assert L.solve(); assert all((x.bit_length()-1)>n0 for x in L.B) and len(L.B)==L.n-n0`, dass sämtliche `L.n − n0` lokalen Koeffizientenvariablen (`ζ`, `μ`, `α`) eigene Pivots strikt oberhalb von `n0` besitzen und keine Gleichung allein die `n0` gemeinsamen `Y/ν`-Bits einschränkt. Damit sind alle lokalen Koeffizienten eindeutig affine Funktionen der gemeinsamen `Y/ν`-Bits. `ref/prepare3.txt` enthält exakt `343` eindeutige `(i, ix, jx)`-Zeilen mit den in XI §2 angegebenen `n0`-Häufigkeiten (`k₂=1`: `30:56, 33:8`; `k₂=0`: `34:171, 37:20, 40:79, 44:9`).
- **Präzisierungen:**
  1. In [glue.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/glue.py#L82-L84) liefert `relation_maps(r, sig, g)` bei `r = 0, g = 1` `(None,)` (gültige Lockerung ohne beschränktes Label). [prep.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/prep.py#L21-L45) prüft nicht per `assert`, dass pro `(i, ix, jx)` höchstens eine `(ts, rels)`-Kombination existiert (bei mehreren würde `data/{i}_{ix}_{jx}.txt` überschrieben); `343` Zeilen in `ref/prepare3.txt` belegen die Eindeutigkeit jedoch für das vorliegende Register.
  2. In [localblock.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/localblock.py#L38-L47) setzt `dec` bei `t = 1` voraus, dass `trans` mit dem ersten Repräsentanten `xs[0]` aus [glue.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/glue.py#L74) übereinstimmt (sonst `KeyError`); auf allen `343` Zeilen tritt kein Fehler auf.
  3. In [ranksearch.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/ranksearch.cpp#L40-L48) (und XI §3) sind die farbweisen aktiven Kreuzvektoren `e_0` und `e_1` nicht modulo `B_0` bzw. `B_1`, sondern erst modulo `B^E` gleich `E_j` (`e_0 = E_j + g_1(active_j)` mit `g_1 ∈ B_1`, `e_1 = E_j + g_0 + g_2`). Die lineare Abbildung `A ⊗ U ⊕ F₂² → (A ⊗ U)/B^E`, die die Hilfskoordinate `45 + a` für unsichtbares `Y_a` auf `ten(Yq[a], Yx[a]) mod B^E` (für `c = 0`) bzw. `ten(Yp[a], Yy[a]) mod B^E` (für `c = 1`) schickt, bildet `B_c` auf `0` und jedes `v_j` auf `E_j mod B^E` ab. Die Schranke `L.n − br ≥ ne − 3k₂` bleibt damit gültig.

---

### (b) XI: R11 und Symmetriereduktion über `GL(J)` — trägt mit Präzisierung

- **hergeleitet (R11):** [prep.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/prep.py#L4-L12) (`symbolic_basis`) und [ranksearch.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/ranksearch.cpp#L19-L67) verwenden ausschließlich monotone notwendige Bedingungen: erzwungene Unterräume `F_{cP} ⊆ M_{cP}` aus Variablenelimination, `E8` (`o_P ≤ k₂`, `Σ o_P + j₀ ≤ 3k₂`, Unabhängigkeit bei `k₂ = 1`), rechten Relationspreis `≤ g_c + k₂`, `a_min = Σ o_P + j₀` (`E8b`, `ρ′ = 0`), blockweisen Sättigungspreis mit *allen* einzeln kompatiblen Inaktiven gleichzeitig und obere Brent-Schranke `R.n + bmissing ≥ 3 dim U`.
- **hergeleitet (`GL(J)`-Bahnreduktion — kein Verlust von Normalformen):**
  - In [prep.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/prep.py#L63-L70) beginnt `Jb` mit `basis(E)` (`E = J ∩ span(1, 2)`) und ergänzt zu `J`; `Cb` wählt anschließend gierig aus `(1, 2, 4, 8, 16)`. Weil `1` und `2` zuerst geprüft werden und alles in `span(1, 2)` außerhalb `E` außerhalb `J` liegt, gilt stets `span(1, 2) ⊆ E ⊕ C₀`.
  - Jedes `g ∈ GL(J)`, das `E` und `C₀` punktweise festhält, fixiert daher `EPS = (1, 2, 3)` punktweise, erhält jedes `M_P` (da `J ⊆ M_P`), erhält `U` (da `A ⊗ J ⊆ U`) und erhält jede affine Verschiebungsklasse `a0_h + B_h` (da `J ⊆ B_h` sowohl für `B_h = M_P` als auch für `B_h = M_p ∩ M_q`).
  - In [ranksearch.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/ranksearch.cpp#L69) enthält `gs` initial `E` (`Emask`, inkl. `0` an Bit 0) und danach den Spann aller bisher gewählten `J`-Projektionen. Der Stabilisator von `gs ⊕ C₀` in `GL(J)` wirkt transitiv auf `J \ gs`, sodass die Beschränkung neuer Werte `v ∈ J \ gs` auf `rep = low(Jmask & ~gs)` unter Beibehaltung aller `v ∈ gs` keine Normalform verliert.
- **nachgerechnet:** `XI/ref/ungauge.txt` reproduziert das negative Ergebnis auf `181_0_0` ohne Symmetriereduktion (`2.622.689` Knoten, `3.072` Blätter, `pass=0, cap=0`). Eigene Nachrechnung der vollen affinen Kartenäquivarianz analog `gauge13.py` über `106_2_0` (`dim J = 2`, `|aut| = 6`), `220_0_0` (`dim J = 2`, `|aut| = 6`), `231_1_0`, `231_2_0`, `231_11_0` und `101_3_0` (`dim J = 4`, `|aut| = 1.344`) ergab durchweg exakte Invarianz des `n`-dimensionalen Richtungsraums und der Konstanten modulo Richtungsraum.
- **Präzisierung:** Anders als `makeaut()` in XII/XIII enthält `ranksearch.cpp` keinen Laufzeit-`assert`, dass `E` tatsächlich in `J` liegt oder dass die erzeugende Gruppe `1` und `2` fixiert; diese Eigenschaft stützt sich allein auf die Konstruktionsreihenfolge in [prep.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf/prep.py#L63-L68).

---

### (c) XII: Lemma N12 und die acht Normalzertifikate für `k₂ = 1` — trägt

- **hergeleitet (Lemma N12):** Aus `(Q)`/`OST` folgt `dim(T_c / E_17) = σ_c`. Die Projektion `T_c → D_c = ⊕_P D_{cP}` mit `D_{cP} = (A/⟨P⟩) ⊗ (H_P / ⟨μ_P⟩)` ist surjektiv (Verwerfen von Relationsblock, Transversalkomplement, unsichtbaren Koordinaten und Projektion `π`). Deshalb ist die Bild-Kodimension von `E_17` in `D_c` höchstens `σ_c`. Jede Linearform `λ ∈ (A ⊗ C)^*`, die `P ⊗ C`, `A ⊗ μ_P`, sämtliche möglichen inaktiven Beiträge am Slot `(c, P)` und alle aktiven Blockvektoren annihiliert, aber auf `A ⊗ F_P(u)` nicht verschwindet, induziert eine nichtnullige Linearform auf `D_{cP} / im(E_17)`. Unabhängige solche Normalen auf den einzelnen Slots summieren sich daher höchstens zu `σ_c`.
- **nachgerechnet (acht Normalzertifikate):** In [normal12.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/normal12.py#L11-L29) gilt für alle `64` Zeilen (`8` Formen × `8` Zeilen) `σ_c = 0` und `μ_P ≡ 0`. Jede angegebene `15`-Bit-Normale (Formen `51, 55, 58, 60, 67, 71, 74, 76` mit den exakten Werten `4132, 4225, 4260, 4229, 4196, 4227, 4324, 4231`) annihiliert `P ⊗ C`, alle Inaktivregistereinträge am Slot und alle `n + 1` affinen Koeffizienten der aktiven Blockvektoren `B[c]`. Eine eigene Prüfung von `XII/ref/normal12.txt` bestätigt, dass `direct` in **allen `64` Fällen** exakt `(1, 0)` oder `(2, 0)` ist (also eine einzige feste linke Richtung `Q ∈ {1, 2}` und der erste Erzeuger `j = 0` mit konstanter Identität `⟨λ, Q ⊗ f_0(u)⟩ ≡ 1`).
- **nachgerechnet (zweiter Weg und Gegenprobe):** [audit12.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/audit12.py#L35-L62) zählt je Zeile alle `374` Unterräume `H ⊆ M_P` am Einzelslot auf (`118` affin unmöglich, gesamt `7.552`; `256` affin möglich, gesamt `16.384`, alle mit `loss = 1 > 0`). Ohne aktiven Rangpreis passieren `64/64` Zeilen.

---

### (d) XII: S12, M12 (insbesondere M12.2) und Slot-DP — trägt

- **hergeleitet (S12 und Slot-DP):** In [matchsolve.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/matchsolve.cpp#L61-L124) (und analog `treesolve.cpp`, `symsolve.cpp`) koppelt `contain` die Gleichungen `(S12.1)` (`⟨w, f(u)⟩ = 0` für `w ∈ H_P^⊥`) sowie die Wahl `μ ∈ H_P` (`μ ≠ 0` bei `k₂ = 0` und aktivem Relationsblock) in dasselbe globale affine System `L`. `forced` reduziert alle symbolischen Erzeuger modulo `L` und übernimmt nur konstante Linearkombinationen (`assert(g.size() <= 12)`). `activebound` ([matchsolve.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/matchsolve.cpp#L68-L82)) nimmt das Minimum aus symbolischem Funktionsrang und Spannenrang aller Koeffizientenvektoren nach Projektion modulo `P, μ, inactive`. Der Faltungs-DP über `P = 1..7` addiert `best[d]` bis zur exakten Farbsumme `b[c]` (bzw. `min(dp[b[c]], dp[b[c]-1])` für `k₂ = 1`) und lockert damit die Kreuzverträglichkeit zwischen verschiedenen Punkten.
- **hergeleitet (M12.1):** Für `k₂ = 0` erzwingt `I(H) ⊆ I_all` und `B_F ⊆ B^E` notwendig `rank(B_F + I_all) − rank(B_F) ≥ 17 − ne` ([matchsolve.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/matchsolve.cpp#L92-L98)).
- **hergeleitet (M12.2):** Auf dem Quotienten `⊕_P (D_{cP} / I_{H_P})` der Dimension `Σ_P d_H` verschwinden sämtliche inaktiven Beiträge, und nur aktive Spalten aus `∪_P A_H` können nichtnullig sein; deren Bild hat Rang höchstens `|∪_P A_H|`. Aus N12.1 folgt notwendig `Σ_P d_H ≤ |∪_P A_H| + σ_c`. In [matchsolve.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/matchsolve.cpp#L126-L135) faltet der DP über `(Dimensionssumme, Aktivmasken-Vereinigung)` und behält je `(d, mask)` das kleinste `idef`; das ist wegen Additivität und Monotonie von `idef` exakt zulässig. Das Weglassen der `j_c` unsichtbaren Referenzkoordinaten in `T_c → D_c` ist eine gültige Abschwächung (später durch K13.1/K13.2 verschärft).
- **nachgerechnet:** Im Diff zwischen `treesolve.cpp`, `symsolve.cpp` und `matchsolve.cpp` sind genau die dokumentierten Erweiterungen (Stabilisator-Bahnenreduktion mit `makeaut()`, danach M12.2-DP) enthalten. Alle negativen Baumläufe in `tree50`, `deeper`, `deeper2`, `sym150` und `match2000` haben `cap=0` (`110 + 6 + 5 + 18 + 2`, davon `40` im `certout.txt`-Satz nicht schon durch `normal12`/`normalclauses` gedeckt).

---

### (e) XII: Br12 (gemeinsame Kreuzbasis) — trägt mit Präzisierung

- **hergeleitet:** Unter `k₂ = 0`, festem `u` und vollständig gewählten `H_{cP}` mit (i) exakten `β_c, g_c` und `pure.n == 25` (zusammen mit `Σ β_c = 25` erzwingt dies über `Σ_{P=1}^7 P ⊗ P = 0` in `F₂³ ⊗ F₂³` automatisch sowohl `o_P = 0` an jedem Punkt als auch `j₀ = 0`), (ii) Sättigung `H_{cP} = {v ∈ M_P : P ⊗ P ⊗ v ∈ B_c}` ([complete.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/complete.cpp#L142-L145)), (iii) von null verschiedenen, paarweise ungleichen aktiven Rechten mit Pfadkorrekturen in `B_c` ([complete.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/complete.cpp#L147-L151)) und (iv) `ne` modulo `B^E` unabhängigen aktiven korrigierten Kreuzen gilt:
  `rank(B^E + E_active + span I(H)) = 3 dim U = 42` genau dann, wenn `17 − ne` Vektoren aus `I(H)` die Menge `B^E + E_active` zu einer Basis von `T = A ⊗ U` ergänzen (elementare Basisergänzung, gieriges Hinzufügen in [complete.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf/complete.cpp#L152-L158)).
- **nachgerechnet:** Sämtliche `253` ersten positiven XI-Parameterpunkte fallen unter den neuen Tests (`225` bereits in `fixed.txt`, die übrigen `28` injektiven in `fixedcomplete.txt`/`fixedcomplete2.txt`, alle mit `cap=0`).
- **Präzisierung:** Wie XII §3.3 selbst hervorhebt, gilt die Äquivalenz ausschließlich für die **lineare Brent-Kreuzbasis** in `T = A ⊗ U` bei festem `(H_{cP}, u)`. Sie prüft nicht die Rahmen-Eindeutigkeit (etwa ob zwei gewählte Inaktive dasselbe `(p, q)` teilen oder mit einem aktiven `(p, q)` kollidieren), nicht `f₁ ≤ 1` und nicht die unprojizierte Faktorisierung über `X = F₂¹⁴`.

---

### (f) XIII: Br13 und 58 Wurzel-Normalzertifikate — trägt mit Präzisierung

- **hergeleitet (Br13):** Ist `O_{cP}` eine zulässige Obermenge aller möglichen `(H_{cP}, μ_{cP})` unter `L` und `V_{cP} = ⋃_{(H, μ) ∈ O_{cP}} H`, so gilt `B^E ⊆ B_max`, `I(H) ⊆ I_max` (exakter Schnitt `V_{0p} ∩ V_{1q} ∩ V_{2,p+q}` der Vereinigungsmengen, stärker als der Schnitt ihrer Spänne) und `D = B_max + span I_max ⊆ T`. Jede tatsächliche Auswertung der `ne` affinen aktiven Ausdrücke `Ē_a(u)` in `T/D` ist eine einzige lineare Abbildung auf dem Funktionenraum; ihr Rang ist daher `≤ min(r_f, r_v)`. Mit `OST` folgt `dim D + min(r_f, r_v) ≥ dim T = 42`.
- **nachgerechnet (58 Wurzel-Normalzertifikate):** In [summary13.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/summary13.py#L26-L48) werden alle `58` Zeilen (Formen `106, 117, 119, 121, 156, 164, 168, 174`) unabhängig aus den `21` Vereinigungsmasken rekonstruiert: `4` Zeilen mit `(dim D, dim Spann) = (36, 40)` und `54` Zeilen mit `(37, 40)`, jeweils `5` Annullatoren mit `3`-dimensionalem Schnitt in `T^⊥` (also `2` fehlende Normalrichtungen in `T`). Der Mutant mit vollen `M_P` erreicht in `58/58` Fällen Rang `42`. [independent13.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/independent13.py#L20-L86) baut die Optionsmengen für `106_2_0.txt` und `174_3_0.txt` ohne C++-Code neu auf und reproduziert exakt `pot = 37`, `coeffspan = 40` und die Normalen `1100589564930` bzw. `142807669826`. [probes13.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/probes13.py#L62-L71) bestätigt die Zugehörigkeit aller Inaktiven und aller affinen Koeffizienten von `EC` zu `T` für sämtliche `142` Karten.
- **Präzisierung:** [xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L453-L459) setzt `k₂ = 0` für `Br13`, `C13`, `J13` und `K13.1/K13.2` voraus, ohne ein explizites `assert(k == 0)` auszuführen. Eine eigene Nachprüfung über alle `142` Karten in `remaining.txt` ergab durchgängig `k = 0`.

---

### (g) XIII: J13, C13 und K13 (insbesondere K13.2) — trägt mit Präzisierung

- **hergeleitet / nachgerechnet (J13):** [xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L230-L282) (`mode & 8` und `mode & 512`) prüft die Existenz direkter Tripel `(H_0, H_1, H_2)` je Punkt mit Summen `(β_0, β_1, β_2)`. Der Brent-Arc ([xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L283-L319), `mode & 16`) verlangt für eine Option `H` an `(P, c)` paarweise Disjunktheit `H′ ∩ H = 0` mit den beiden anderen Farben an `P` (gültige Lockerung der Dreifachdirektheit) und nutzt volle Optionsvereinigungen an den übrigen sechs Punkten. In `XIII/ref/root.txt` fallen die Zeilen `220_2_0, 220_5_0, 220_7_0` schon an `joint` (`mode & 8`) und `220_0_0, 220_1_0, 220_3_0, 220_4_0` an `br` (`mode & 16`), jeweils am Ursprung (`nodes=1, dead=1, cap=0`).
- **hergeleitet / nachgerechnet (C13):** Aus `T = B^E + E_17 ⊆ (A ⊗ Ŵ_c) + B_{≠c} + span{j_c unsichtbare ψ_a}` und `B_c ⊆ A ⊗ Ŵ_c` folgt exakt `dim(B_{≠c} ∩ (A ⊗ Ŵ_c)) ≤ 2β_c − 3g_c + 3t_c + j_c − (dim T − Σ β) = σ_c`. [xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L63-L76) (`wrange`, `crossprice`) nutzt sichere Unterräume `W′ ⊆ Ŵ_c` (erzwungene Gruppen plus konstant gewordene sichtbare `Y`-Rechte) und direkte `B′_{≠c}` (`k₂ = 0`). Auf dem realen 79er (`probes13.txt`) sind die Verluste exakt `(5, 5, 1)` gleich den Schlupfwerten.
- **hergeleitet / nachgerechnet (K13.1 und K13.2):**
  - Für `K13.1`: Auf `⊕_{H ∈ S} (D_{cP}/I_H) ⊕ F₂^{j_c}` verschwinden alle Inaktiven; Aktive außerhalb `M = ⋃_{H ∈ S} A_H` sind nur in den `j_c` unsichtbaren Koordinaten über `T_c` sichtbar, sodass `Σ_{H ∈ S} d_H + j_c ≤ |M| + rank(T_c|_{a ∉ M}) + σ_c`. Die in [xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L202-L219) genutzte Ersetzung von `M` durch eine Obermenge `mask` ist gültig, weil Hinzufügen von `|Δ|` Spalten `|M|` um `|Δ|` erhöht und `rank(T_c|_{a ∉ M})` um höchstens `|Δ|` senkt.
  - Für `K13.2`: [activebound](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L97-L108) verfolgt die Provenienz (`prow`, `relations`) der Elimination über den `ne` affinen Vektorfunktionen und erzeugt exakt das `K128`-Bitset von `K_H = {z ∈ F₂^{ne} : Σ_a z_a e_a(u) ≡ 0 mod I_H, L}`. Da `K_H` als Identität affiner Funktionen gilt, enthält der Kern jeder wahren Auswertung `ker T_c ∩ ⋂_{H ∈ S} K_H`, woraus `Σ_{H ∈ S} d_H + j_c ≤ ne − dim(ker T_c ∩ ⋂_{H ∈ S} K_H) + σ_c` folgt. Der DP ([xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L162-L201)) schaltet den Filter bei `> 30.000` Zuständen gefahrlos ab (`capped = true`). `probes13.txt` bestätigt `1.536` positive Kontrollen am 79er (`j_c = 0`) sowie beide Mutanten (gleiche aktive Spalten, weggelassenes unsichtbares Bit).
  - Die drei Einzelbäume (`212_2_0, 224_0_0, 234_0_0`) terminieren mit `251, 252, 248` Knoten und `cap=0`; [gauge13.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/gauge13.py#L6-L50) prüft sämtliche `1.344` verwendeten Automorphismen auf dem `2.635`-koordinatigen affinen Raum.
- **Präzisierungen:**
  1. In [xiii.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn/xiii.cpp#L163) und Zeile `203` speichert die Variable `vis` tatsächlich die *unsichtbaren* Referenzbits (`P_c == 0`), nicht die sichtbaren; die Rechnung selbst ist korrekt.
  2. `K128` (`__uint128_t`) trägt exakt bis `ne ≤ 7` (im Register gilt `ne ∈ {6, 7}`, bei `ne = 7` gibt `__builtin_ctz(64 + 64) = 7`), ein explizites `assert(ne <= 7)` fehlt jedoch ebenso wie `assert(k == 0)`.

---

### (h) XIII §6.1: Strukturaussage R13 — trägt

- **hergeleitet:** Für `U ⊂ A ⊗ C` (`dim A = 3, dim C = 5, dim U = 14`) ist `J = ∩_P M_P` der größte Unterraum mit `A ⊗ J ⊆ U`. Bei `dim J = 4` ist `U / (A ⊗ J)` zweidimensional in `A ⊗ (C/J) ≅ A`, liefert also für beliebiges `e ∉ J` eine eindeutige Ebene `L₀ ⊂ A` mit `U = (A ⊗ J) ⊕ (L₀ ⊗ ⟨e⟩)`, `M_P = C` für `P ∈ L₀ \ {0}` und `M_P = J` für `P ∉ L₀`. Die bis auf Skalar eindeutige Hyperebenennormale ist ein einfacher Tensor `α ⊗ η` mit `ker α = L₀` und `ker η = J` (Rang `1`). Allgemein gilt für jede Hyperebene `U^⊥ = ⟨Φ⟩` (`3 × 5`-Matrix) `dim J = 5 − rank(Φ)`.
- **nachgerechnet:** Eigene Nachrechnung über alle `133` Formen mit `k₂ = 0` bestätigt `dim J = 5 − rank(U^⊥)` ausnahmslos. Die `(k₂, dim J)`-Verteilung entlang der Kette lautet:
  - `153` (Rest X): `(0, 2): 99`, `(0, 3): 7`, `(0, 4): 27`, `(1, 3): 20`;
  - `41` (Rest XI): `(0, 2): 19`, `(0, 3): 1`, `(0, 4): 13`, `(1, 3): 8`;
  - `21` (Rest XII): `(0, 2): 9`, `(0, 4): 12` (der Rang-zwei-Normalentyp `(0, 3)` war vor XIII bereits leer);
  - `9` (Rest XIII): `(0, 4): 9` (alle `65` Zeilen mit `dim J = 2` fallen in XIII, außerdem die `3` Einzelzeilen `212, 224, 234` mit `dim J = 4`).
- **nachgerechnet:** `XIII/ref/structure13.txt` stimmt Zeile für Zeile mit der Tafel in XIII §6.1 überein: `64` Zeilen mit gleicher `Y`-Nullfarbe (Formen `101, 108, 113, 114, 157, 169, 176, 177`) und `10` Zeilen mit verschiedenen `Y`-Nullfarben (Form `231`); in sämtlichen `74` Zeilen liegen beide `Y`-Punkte außerhalb `L₀` und ihre Summe in `L₀`.

---

### (i) Die Kette `153 → 41 → 21 → 9` und gedeckelte Zeilen — trägt mit Präzisierung

- **nachgerechnet (Übergaben und Bytegleichheit):**
  - `X → XI`: `X/ref/rest.txt == XI/ref/rest.txt` (byteidentisch); `153` Formen (`20` mit `k₂ = 1`, `133` mit `k₂ = 0`), `1.065` Budgetzeilen (`88 + 977`).
  - `XI`: `closure.py` streicht `78` Formen (`12` `k₂=1`, `66` `k₂=0`), `722` Zeilen (`24 + 698`) → `75` Formen, `343` Zeilen (`64 + 279`). `ranksearch.cpp` streicht `34` `k₂=0`-Formen (`38` Zeilen in diesen `34` Formen plus `1` geschlossene Zeile `231_0_0` innerhalb einer Restform, alle `cap=0`) → **`41` Formen** (`8` `k₂=1`, `33` `k₂=0`). **Keine** Form bleibt allein wegen eines Rechendeckels stehen. In den `41` Restformen verbleiben `64` (`k₂=1`) + `189` (`k₂=0`) positive und `51` (`k₂=0`) gedeckelte Zeilen = `304` Übergabezeilen.
  - `XI → XII`: Alle sieben Dateien in `XII/inherited/` sind byteidentisch zu `XI/ref/`. `jobs.txt` umfasst exakt die `304` positiven/gedeckelten Zeilen der `41` Restformen.
  - `XII`: Streicht `20` Formen (`8` `k₂=1`, `12` `k₂=0`) und `162` Zeilen (`64` via `normal12.py`/`audit12.py`, `58` via `normalclauses.py`, `40` via Slotbaum-Zertifikate; alle negativen Baumzeilen mit `cap=0`). Von den `51` in XI gedeckelten Zeilen fallen `47` mit `cap=0`, **`4` bleiben in XII im Rest** (`119_19_0, 220_2_0, 220_5_0, 220_7_0`). Rest: **`21` Formen** (alle `k₂=0`), **`142` Zeilen**.
  - `XII → XIII`: Die gepinnten Hashlisten `repo-xii.sha`, `repo-cards.sha256` und `repo-summary12.txt` stimmen byteidentisch mit XII überein; `remaining.txt` enthält exakt die `142` Restzeilen aus XII.
  - `XIII`: Streicht `12` Formen (`8` über `Br13`-Wurzelnormalen = `58` Zeilen, `220` über `J13`/`Brent-Arc` = `7` Zeilen, `212, 224, 234` über Einzelbäume = `3` Zeilen; alle `cap=0`), darunter sämtliche `4` noch aus XII gedeckelten Zeilen. Rest: **`9` Formen** (alle `k₂=0, dim J=4`), **`74` Zeilen**.
- **nachgerechnet (gedeckelte Zeilen):** Weder in XI (`51` gedeckelte mitgeführt) noch in XII (`4` gedeckelte mitgeführt) noch in XIII (alle `68` Ausschlüsse mit `cap=0`, DP-Deckel `30.000` schaltet Filter nur ab) wird je eine gedeckelte Zeile als Ausschluss gezählt.
- **Präzisierung:** Alle Aussagen bleiben bedingt auf die aus VIII–X **übernommene** Kette (insbesondere die in der Vor-Gegenlesung präzisierte Abhängigkeit von VIII §3 → IX `minact = 7` an NR/GNR für `k = 0`, Fall I).

---

### (j) Prüferordner, Referenzen und Gegenproben — trägt

Alle drei `run.sh` wurden unverändert ausgeführt:

| Prüferordner | Rückgabecode | Wandzeit | Benutzer-/Systemzeit | Referenzen |
|---|---:|---:|---:|---|
| `chatgpt-f2-x-drei-elf/` | **`0`** | `2m31.775s` | `2m22.302s` / `0m5.899s` | **15 von 15** byteidentisch (`all checks OK`) |
| `chatgpt-f2-x-drei-zwoelf/` | **`0`** | `5m44.935s` | `6m31.354s` / `0m10.726s` | **12 `cmp`-Vergleiche + `cards.sha256` (304 Hashes) + 40 Baumzertifikate** byteidentisch (`all checks OK`) |
| `chatgpt-f2-x-drei-dreizehn/` | **`0`** | `1m28.920s` | `1m46.679s` / `0m5.308s` | **9 von 9** byteidentisch (`all checks OK`) |

(Die drei Läufe wurden parallel angestoßen; daher liegen die Wandzeiten über den Einzellauf-Angaben der Berichte.)

- **nachgerechnet (Gegenproben):**
  - *Teil XI:* `audit_xi.py` (`722` unabhängige Negativprüfungen, Mutant Form `35`, Farbe `2`); `ungauge.txt` (`181_0_0` ohne Symmetriereduktion: `2.622.689` Knoten, `pass=0, cap=0`); `positive.txt` (79er mit Quotienten `3, 3, 4`, `V`-Quotienten `9, 15, 16`, Brent erfüllt); `witness.txt` (aktiver Teilzeuge `83_4_0` mit `(6, 9, 5)`/`(6, 8, 5)`, kein H6-Zeuge).
  - *Teil XII:* `audit12.py` (`16.384` affin mögliche Optionen mit `loss = 1`, Mutant lässt `64/64` passieren); `positive12.txt` (realer 79er: Verluste `5, 5, 1` exakt gleich den Schlupfwerten, Rang `31 + 17 = 48`, `192` Brent-Koeffizienten); `fixed.txt`/`fixedcomplete*.txt` (alle `253` ersten XI-Positivpunkte verworfen, `cap=0`).
  - *Teil XIII:* `independent13.py` (`106_2_0` und `174_3_0` unabhängig neu aufgebaut); `gauge13.py` (alle `1.344` Automorphismen auf `212, 224, 234`); `probes13.py` (79er `cross-price` `5, 5, 1`, `1.536` `K13.2`-Teilmengentests, beide Mutanten für gleiche Spalten und fehlendes unsichtbares Bit, Zielraum-Prüfung aller `142` Karten); `summary13.py` (`58/58`-Normalenwiedergabe, Mutant mit vollen `M_P` erreicht Rang `42` in `58/58` Fällen).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[vermutet] Quotientenpreis auf `L₀ ⊗ ⟨e⟩` modulo `A ⊗ J` für die `8` gleichnullfarbigen R13-Formen:** Bei allen `74` Restzeilen gilt `U = (A ⊗ J) ⊕ (L₀ ⊗ ⟨e⟩)` mit `M_P = J` außerhalb `L₀` und `M_P = C` nur auf den drei Punkten von `L₀`. Da die beiden `Y`-Punkte außerhalb `L₀` liegen, hängt die `e`-Komponente sämtlicher `H_{cP}` ausschließlich an den drei Punkten von `L₀`. Ein gemeinsamer Quotienten- oder Annullatorpreis für die `e`-Richtungen (getrennt von `J`) könnte die `8` gleichnullfarbigen Formen `101–177` (alle `β = (8, 10, 7)` bzw. `(8, 7, 10)`, `g = (0, 1, 0)` bzw. `(0, 0, 1)`) geschlossen treffen.
2. **[vermutet] Verzweigung zuerst auf den äußeren `J`-Slots unter `|GL(J)| = 1.344`:** Bei `dim J = 4` ist der Stabilisator in `GL(J)` deutlich größer als bei `dim J = 2` (`|aut| = 1.344` statt `6`), und die beiden `Y`-Punkte liegen beide außerhalb `L₀` (sodass dort `H_{cP} ⊆ J`). Eine Suchordnung, die zuerst die äußeren `J`-Slots (insbesondere die beiden `Y`-Punkte) fixiert, um große Bahnreduktionen in `J` zu erzwingen, könnte sowohl die `64` gleichnullfarbigen Zeilen als auch die `10` Zeilen von Form `231` deutlich verkleinern.
3. **[vermutet] Kopplung von `K13.2` mit der `e`-Parität der aktiven Pfade und Lean-Reihenfolge:** In den `10` Zeilen von `231` (`g = (0, 0, 0)`, drei direkte Farben) sind aktive Pfade außerhalb `L₀` auf `J` beschränkt, sodass `e`-Anteile nur über `L₀` abgetragen werden können; eine Kopplung dieser `e`-Projektion mit den affinen `K13.2`-Kernen wäre ein naheliegender Test vor tieferen Bäumen. Für eine Lean-Formalisierung empfiehlt es sich, die kurzen, breitenunabhängigen Bausteine (`N12`, `Br13.1`, `C13`, `K13.2`, `R13`) zuerst aufzunehmen, bevor die `74` Restzeilen einzeln zerlegt werden.
