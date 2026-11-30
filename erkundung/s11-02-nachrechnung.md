# S11-02: Unabhängige Nachrechnung der Restfälle für ⟨3,2,5k+3⟩, r = 24k + 15

> Diese Datei setzt keinen Status und enthält kein Prüfurteil. Sie ist eine Rechnung, keine Prüfung nach Abschnitt 5 des Protokolls. Es entsteht kein Lean. Den Status setzt nur der Orchestrator.

Kennzeichnung: **[L]** = gedeckt durch den genannten Lean-Satz (für allgemeines m, r, wie in der Datei formuliert); **[H]** = meine eigene Rechnung; **[L7]** = in Lean nur für m = 7, r = 34 formuliert.

## 0. Offenlegung

**Eingeblendetes Projektgedächtnis (CLAUDE.md Regel 12).** Zu Beginn war mir der Index `MEMORY.md` des Projektgedächtnisses eingeblendet: Projektrahmen, Rechte und Grenzen des Orchestrators, Rahmen der Stufe 11 mit den Vorgaben von Justus (unter anderem: Runde 1 mit Bauplan, unabhängiger Nachrechnung, Wegprüfung und Karte der Restklassen; der Subagent der Nachrechnung sieht weder Bauplan noch Fremdmodell-Texte), Angaben zum Fremdmodell, Domainfreigaben und Verweise auf `verfahren-datenformat` und `lean-project-ci`. Später wurden mir zusätzlich die Einzeleinträge `hk-verfahren-a10`, `verfahren-datenformat`, `pruefer-python-s1-07`, `pruefer-rust` und `pruefer-abgleich-s1-20` eingeblendet (Verfahrensdateien, Datenformat, Prüfprogramme). Keiner dieser Einträge enthält Zahlen oder Aussagen zu den Restfällen von ⟨3,2,5k+3⟩; ich habe nichts daraus für die Rechnung benutzt. Ich habe nichts ins Projektgedächtnis geschrieben. Die Meldung an den Orchestrator nannte zuerst nur den Index; die Einzeleinträge kamen danach und stehen hier.

**Gelesene Dateien.** `CLAUDE.md`; aus `lean/prosa/s8_familie_bauplan.md` die Abschnitte 1.1, 1.3 und in 1.4 Glied 2 und Glied 3 (beim Lesen von 1.4 standen zwangsläufig auch Glied 1, 4 und 5 auf dem Bildschirm, weil ich die Zeilen 92 bis 130 am Stück ausgegeben habe; ich habe sie nicht benutzt, außer dass meine Bemerkung zu δ in 2.4 dieselbe Rechnung wie Glied 5 ist; außerdem die Titelzeile und der Hinweis vorab); `lean/YangBounds/K327Defs.lean`, `S4BedingterAusschluss.lean` (Abschnitt `Alg` und Kopf von `Main`), `FamDefs.lean`, `FamBasics.lean`, `K327Decomp.lean`, `YangN3Teil3.lean` (die genannten Sätze und ihr Umfeld), `S8KppDimBound.lean` (Schluss), `S8KppAnwendung.lean`. Nach der Ausnahmeregel des Auftrags zusätzlich geöffnet: `lean/YangBounds/K327Restfall.lean` (enthält `restfall_Ssub_add_two_le`) und `lean/YangBounds/YangN3.lean` (enthält `yang_n3_infinite`, gelesen Zeilen 55 bis 90). Zum Auffinden der Sätze habe ich mit `grep` nach `theorem <Name>` über alle Dateien in `lean/YangBounds/` gesucht; dabei erschien als Trefferzeile auch die Kopfzeile von `finrank_Kbar` in `YangN4Haupt.lean` (anderer Namensraum, Fall n = 4). Diese Datei habe ich nicht geöffnet. Keine gesperrte Datei geöffnet.

## 1. Lage und Zahlen

k ≥ 0, m = 5k + 3, r = 24k + 15. Es ist 5r = 120k + 75 = 24m + 3, also liegt r um 1/5 über Yangs Schranke (24m + 2)/5 (eine Einheit Spielraum in 5r, anders als bei der Familie m = 5k + 2, wo Gleichheit gilt). Verfahren V̂ der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SC), (SN2), (FE), Bezeichnungen wie Bauplan 1.1.

Abkürzungen: q = dim Q, l = rk L, h = rk H, n = dim N, s = dim Ŝ.

Grundtatsachen:

- (SC) ⇒ (SN1): `Fam.scaled_basics_gen` [L]. Damit sind alle Sätze aus `YangN3Teil3` mit Voraussetzung `SN1` anwendbar.
- q + 4m = r: `YangN3Teil3.finrank_Kbar` [L]. Also **q = 4k + 3**.
- n + h = m: Rangsatz für H, N = ker H (in Lean als `LinearMap.finrank_range_add_finrank_ker (H alg)`, so in den Beweisen von `ineq_G` und `yang_n3_of_stronglyNormalized` benutzt) [L].
- dim K′ + 3m = r: `K327.decomp_finrank_Kprime` [L, allgemein]. Also **dim K′ = 9k + 6**.
- dim f_0(N) = n und dim V_0 = s: `Fam.basics_f0N_eq`, `Fam.basics_f0S_eq`, `Fam.basics_finrank_map` (zusammen in `Fam.spaces_gen`) [L].
- dim J = m: `S8.finrank_Jspace` [L].

Benutzte Ungleichungen (alle [L], allgemeines m, r):

| Nr. | Lean-Satz | Aussage |
|---|---|---|
| (G) | `YangN3Teil3.ineq_G` (SN1) | 2m + h ≤ l + 2q |
| (Lq) | `YangN3Teil3.rank_L_le_q` | l ≤ q |
| (I) | `YangN3Teil3.lemma_I` (SN1, SN2) | l + min(2, n) ≤ 2h |
| (H) | `YangN3Teil3.lemma_H` (SN1) | n + l ≤ s + 2h |
| (S) | `K327.restfall_Ssub_add_two_le` (SN1, SN2) | Ŝ ≠ 0 ⇒ s + 2 ≤ n |
| (Ŝ⊆N) | Definition `Ssub` (Durchschnitt mit N) | s ≤ n |

`lemma_B` geht über (I) und (S) ein; `lemma_G` (l ≤ 2h) ist schwächer als (I). `yang_n3_infinite` wird in Teil A nicht gebraucht; er gibt hier nur 24m + 2 ≤ 5r, was für r = 24k + 15 erfüllt ist.

## 2. Teil A: die Restfälle

### 2.1 Rechnung für k ≥ 1 [H, aus den Ungleichungen oben]

Einsetzen von q = 4k + 3, m = 5k + 3:

- (G): 10k + 6 + h ≤ l + 8k + 6, also **h ≤ l − 2k**.
- (Lq): l ≤ 4k + 3, also h ≤ 2k + 3 und **n = m − h ≥ 3k ≥ 3**. Damit min(2, n) = 2.
- (I): l + 2 ≤ 2h ≤ 2l − 4k, also **l ≥ 4k + 2**. Mit (Lq): l ∈ {4k + 2, 4k + 3}.

**Fall l = 4k + 3.** h ≤ 2k + 3 aus (G); 2h ≥ 4k + 5 aus (I), also h ≥ 2k + 3. Damit h = 2k + 3, n = 3k. (H): 3k + 4k + 3 ≤ s + 4k + 6, also s ≥ 3k − 3. (S): ist s ≥ 1, dann s ≤ 3k − 2. Für k ≥ 1 ist 3k − 3 ≥ 0; also s ∈ {3k − 3, 3k − 2} (für k = 1: s ∈ {0, 1}, und s = 0 ist zulässig, weil (S) nur für Ŝ ≠ 0 greift).

**Fall l = 4k + 2.** h ≤ 2k + 2 aus (G); 2h ≥ 4k + 4 aus (I). Damit h = 2k + 2, n = 3k + 1. (H): 3k + 1 + 4k + 2 ≤ s + 4k + 4, also s ≥ 3k − 1 ≥ 2. Also Ŝ ≠ 0, und (S) gibt s ≤ 3k − 1. Damit s = 3k − 1.

Weitere Werte sind durch die genannten Sätze nicht ausgeschlossen; umgekehrt erfüllt jedes der drei Tupel alle Ungleichungen der Tafel (nachgerechnet von Hand und mit dem Programm in 2.5).

### 2.2 Die Restfälle für k ≥ 1

| Fall | rk L | rk H | dim N = dim f_0(N) | dim V_0 = dim Ŝ | dim K′ | dim J³_0 |
|---|---|---|---|---|---|---|
| R1 | 4k + 3 | 2k + 3 | 3k | 3k − 2 | 9k + 6 | 6k + 3 |
| R2 | 4k + 3 | 2k + 3 | 3k | 3k − 3 | 9k + 6 | 6k + 3 |
| R3 | 4k + 2 | 2k + 2 | 3k + 1 | 3k − 1 | 9k + 6 | 6k + 4 |

In R1 und R2 ist rk L = dim Q, in R3 ist rk L = dim Q − 1.

### 2.3 dim J³_0, woraus

**Allgemein [H]: dim J³_0 = 2m − rk L.** Begründung:

1. J³_0 ist der Kern der Abbildung J³ → K^r, (j_0, j_1, j_2) ↦ j_0 + a_1j_1 + a_2j_2 (Definition `K327.J30`, `syzMap` [L]). Ihr Bild ist J + a_1J + a_2J, dim J³ = 3m (`S8.finrank_Jspace` [L]). Rangsatz: dim J³_0 = 3m − dim(J + a_1J + a_2J) [H].
2. Unter (SC) ist φ_i = a_i·φ_0 (`Fam.basics_phi_eq'` [L]) und Bild φ_0 = J (`Fam.basics_J_eq` [L]). L ist π ∘ (φ_1 ⊕ φ_2) mit π : K^r → K^r/J (so im Beweis von `rank_L_le_q` [L]). Also ist das Bild von L gleich π(a_1J + a_2J) = π(J + a_1J + a_2J), und weil J ⊆ J + a_1J + a_2J, ist dim(J + a_1J + a_2J) = dim J + rk L = m + l [H].
3. Zusammen dim J³_0 = 3m − m − l = 2m − l [H].

Werte: R1, R2: 10k + 6 − (4k + 3) = **6k + 3**. R3: 10k + 6 − (4k + 2) = **6k + 4**.

In R1, R2 (rk L = dim Q) gibt es den kürzeren Weg: `Fam.basics_Kprime_eq` [L] liefert K′ = J + a_1J + a_2J, also dim J³_0 = 3m − dim K′ = 15k + 9 − 9k − 6 = 6k + 3. Das ist dieselbe Zahl. Die Rangsatz-Rechnung in Schritt 1 steht in Lean nur für m = 7 im Beweis von `K327.condition_D'` [L7].

### 2.4 Nebenbemerkung zu δ(f_0(N)³) [H]

Wie in Glied 3 (3a) des Bauplans ist der Kern von δ auf f_0(N)³ zu V_0 isomorph, also dim δ(f_0(N)³) = 3n − s, und δ(f_0(N)³) ⊆ J³_0 (Komponenten in J nach 0-b (iii), Syzygie nach 0-e (i)). Werte: R1: 9k − (3k − 2) = 6k + 2, das ist um 1 kleiner als dim J³_0 = 6k + 3. R2: 9k − (3k − 3) = 6k + 3 = dim J³_0. R3: 9k + 3 − (3k − 1) = 6k + 4 = dim J³_0. In R1 ist also J³_0 ≠ δ(f_0(N)³). Für den Weg in Teil C wird das nicht gebraucht; ich erwähne es, weil eine Gleichung J³_0 = δ(f_0(N)³) wie bei der Familie 5k + 2 hier nicht in jedem Restfall gilt.

### 2.5 Programm

`erkundung/s11-02/restfaelle.py` zählt für jedes k alle ganzzahligen Tupel (l, h, n, s) mit den Ungleichungen aus Abschnitt 1 auf (ohne die Rechnung in 2.1 zu benutzen) und wertet Teil B und C aus. Aufruf `python3 erkundung/s11-02/restfaelle.py 60`: für jedes k von 1 bis 60 kommen genau die drei Tupel aus 2.2 heraus, für k = 0 die drei Tupel aus 5.1. Laufzeit unter einer Sekunde.

## 3. Teil B: dim K″

### 3.1 Obere Schranke aus (★) [L]

`S8.kpp_dim_bound_alg` (nur (SC)): dim K″ + 3m ≤ 3·dim K′ + dim f_0(N). Mit dim K′ = 9k + 6 und dim f_0(N) = n [H, Einsetzen]:

dim K″ ≤ 3(9k + 6) + n − 3(5k + 3) = **12k + 9 + n**.

- R1, R2 (n = 3k): dim K″ ≤ 15k + 9 = 3m.
- R3 (n = 3k + 1): dim K″ ≤ 15k + 10 = 3m + 1.

### 3.2 Untere Schranke aus K′ ⊕ Θ(J³_0) ⊆ K″ (als Annahme genommen)

dim K″ ≥ dim K′ + dim J³_0, weil Θ auf J³_0 injektiv ist und die Summe direkt ist:

- R1, R2: dim K″ ≥ 9k + 6 + 6k + 3 = 15k + 9.
- R3: dim K″ ≥ 9k + 6 + 6k + 4 = 15k + 10.

### 3.3 Ergebnis

| Fall | untere Schranke | obere Schranke | dim K″ | dim K′ + dim J³_0 |
|---|---|---|---|---|
| R1 | 15k + 9 | 15k + 9 | **15k + 9** | 15k + 9 |
| R2 | 15k + 9 | 15k + 9 | **15k + 9** | 15k + 9 |
| R3 | 15k + 10 | 15k + 10 | **15k + 10** | 15k + 10 |

In allen drei Restfällen liegt dim K″ fest, und es gilt **dim K″ = dim K′ + dim J³_0**, also die Voraussetzung von (K). Zur Kontrolle: Die Zerlegung K^r = K″ + b_0·K′ (Bauplan 0-d (i)) gibt dim K″ ≥ r − dim K′ = 15k + 9; das widerspricht keinem Wert. Diese Zerlegung ist in Lean nur als `K327.decomposition` [L7] formuliert; ihr Beweis benutzt die Zahlen 7, 34 nur am Ende. Für Teil B brauche ich sie nicht.

### 3.4 Ist die Inklusion K′ ⊕ Θ(J³_0) ⊆ K″ für allgemeines m, r in Lean gedeckt?

Teilweise. In den Dateien der Positivliste:

- **K′ ⊆ K″**: `K327.decomp_Kprime_le_Kpp` [L, allgemein].
- **Θ(J³_0) ∩ K′ = 0 und Θ injektiv auf J³_0**: Der Kern steht allgemein als `K327.decomp_W_Theta_eq_zero` [L, allgemein]: Liegen alle j_i in J und ist W(Σ b_i j_i) = 0, dann ist j = 0. Daraus folgen Injektivität von Θ auf J³ (also auf J³_0) und Θ(J³_0) ∩ K′ = 0 in zwei Zeilen [H]. Als fertige Aussagen (`Set.InjOn`, `Disjoint`) stehen sie nur in `K327.condition_D'` [L7].
- **Θ(J³_0) ⊆ K″**: In den Dateien der Positivliste **nicht** als Satz vorhanden, weder allgemein noch für m = 7 (`condition_D'` sagt nur Θ(j) = c_1j_1 + c_2j_2 auf J³_0; `omega_mul_J` [L7] betrifft ω_{ik}·j). Die Rechnung ist kurz [H], mit allgemeinen Bausteinen:
  1. Für j ∈ J³_0 ist Θ(j) = c_1j_1 + c_2j_2 (setze j_0 = −a_1j_1 − a_2j_2 ein; braucht (SC)) [H; für m = 7 als Teil von `condition_D'` L7].
  2. Für j = Σ y_k q_k ∈ J und π = Σ y_k p_k: a_i·π − b_i·j ∈ K′ (`S4BedingterAusschluss.C_mem_Kprime` [L, allgemein]). Für i = 0 und a_0 = 1 (`K327.decomp_aVec_zero` [L]): π − b_0·j ∈ K′, also κ(j) ∈ K′.
  3. c_i·j − a_i·κ(j) = b_i·j − a_i·b_0·j − a_i·π + a_i·b_0·j = −(a_i·π − b_i·j) ∈ K′ [H].
  4. a_i·κ(j) ∈ K″ (`K327.decomp_mul_mem_Kpp` [L, allgemein]) und K′ ⊆ K″, also c_i·j ∈ K″, also Θ(j) ∈ K″ [H].
- Dass K′ + Θ(J³_0) dann die Dimension dim K′ + dim J³_0 hat, ist Linearalgebra aus den beiden vorigen Punkten [H].

Ein Lean-Satz „K′ ⊕ Θ(J³_0) ⊆ K″ für allgemeines m, r“ liegt in den mir zugänglichen Dateien also nicht vor; alle Bausteine dafür liegen allgemein vor, und die fehlenden Schritte sind die Rechnungen 1, 3, 4 oben.

## 4. Teil C: der Weg über (K)

(K): Ist dim K″ = dim K′ + dim J³_0, dann dim V_0 + 12m ≤ 4·dim K″. Voraussetzung nach 3.3 in jedem Restfall erfüllt (k ≥ 1). 12m = 60k + 36.

**R1** (dim V_0 = 3k − 2, dim K″ = 15k + 9):
(K) verlangt 3k − 2 + 60k + 36 ≤ 60k + 36, also 63k + 34 ≤ 60k + 36, also 3k ≤ 2, also k = 0.
Für **jedes k ≥ 1** ist das falsch: Widerspruch. R1 wird für alle k ≥ 1 geschlossen.

**R2** (dim V_0 = 3k − 3, dim K″ = 15k + 9):
(K) verlangt 63k + 33 ≤ 60k + 36, also 3k ≤ 3, also k ≤ 1.
Widerspruch für **k ≥ 2**. Für k = 1 gilt (K) mit Gleichheit (96 ≤ 96): kein Widerspruch.

**R3** (dim V_0 = 3k − 1, dim K″ = 15k + 10):
(K) verlangt 3k − 1 + 60k + 36 ≤ 4(15k + 10), also 63k + 35 ≤ 60k + 40, also 3k ≤ 5, also k ≤ 1.
Widerspruch für **k ≥ 2**. Für k = 1 gilt (K) (98 ≤ 100): kein Widerspruch.

**Ergebnis [H, unter den Annahmen (K) und K′ ⊕ Θ(J³_0) ⊆ K″]:** Für jedes k ≥ 2 führt jeder der drei Restfälle zum Widerspruch; der Weg schließt dann alle Restfälle. Für k = 1 schließt er nur R1. Das Programm bestätigt das für k = 2 bis 60 (je drei Restfälle, alle mit Widerspruch).

Der Abstand 4·dim K″ − (dim V_0 + 12m) ist R1: 2 − 3k, R2: 3 − 3k, R3: 5 − 3k; er wird bei k = 2 in allen drei Fällen negativ (−4, −3, −1). R3 ist der knappste Fall.

## 5. Teil D: Gegenproben

### 5.1 k = 0: m = 3, r = 15

Zahlen: q = 15 − 12 = 3, dim K′ = 15 − 9 = 6, 12m = 36.

Teil A für k = 0 [H, Ungleichungen aus Abschnitt 1; die Rechnung 2.1 gilt hier nicht, weil n ≥ 2 nicht folgt]: (G) gibt 6 + h ≤ l + 6, also h ≤ l ≤ 3, n = 3 − h. Durchgehen aller (l, h) mit h ≤ l ≤ 3 und (I) l + min(2, n) ≤ 2h:

| l | h | n | (I) | zulässig |
|---|---|---|---|---|
| 0 | 0 | 3 | 2 ≤ 0 | nein |
| 1 | 0 | 3 | 3 ≤ 0 | nein |
| 1 | 1 | 2 | 3 ≤ 2 | nein |
| 2 | 0, 1 | 3, 2 | 4 ≤ 0, 4 ≤ 2 | nein |
| 2 | 2 | 1 | 3 ≤ 4 | ja |
| 3 | 0, 1 | 3, 2 | 5 ≤ 0, 5 ≤ 2 | nein |
| 3 | 2 | 1 | 4 ≤ 4 | ja |
| 3 | 3 | 0 | 3 ≤ 6 | ja |

In allen drei zulässigen Fällen ist n ≤ 1, also wegen (S) s = 0 ((H) ist dann erfüllt: 3 ≤ 4, 4 ≤ 4, 3 ≤ 6).

| Fall | rk L | rk H | dim N | dim V_0 | dim K′ | dim J³_0 = 6 − l | (★): dim K″ ≤ 9 + n | K′ ⊕ Θ(J³_0): dim K″ ≥ | dim K″ | (K): 36 ≤ 4·dim K″ |
|---|---|---|---|---|---|---|---|---|---|---|
| a | 2 | 2 | 1 | 0 | 6 | 4 | 10 | 10 | 10 | 36 ≤ 40, gilt |
| b | 3 | 2 | 1 | 0 | 6 | 3 | 10 | 9 | 9 oder 10 | Voraussetzung folgt nicht; bei dim K″ = 9: 36 ≤ 36, gilt |
| c | 3 | 3 | 0 | 0 | 6 | 3 | 9 | 9 | 9 | 36 ≤ 36, gilt |

**Ergebnis k = 0: Der Weg liefert in keinem Fall einen Widerspruch.** In Fall b folgt die Voraussetzung von (K) aus A und B nicht (dim K″ ∈ {9, 10}); falls dim K″ = 9, gilt (K) ohne Widerspruch, falls dim K″ = 10, ist (K) nicht anwendbar. Das verträgt sich damit, dass es Verfahren der Länge 15 für ⟨3,2,3⟩ gibt. Ich habe kein konkretes Verfahren der Länge 15 in die Lage (SC), (SN2), (FE) gebracht und nachgesehen, in welchen Fall es fällt; die Gegenprobe ist rein zahlenmäßig. Sie zeigt nur, dass der Weg aus den Zahlen allein keinen Widerspruch für k = 0 erzeugt; über die Richtigkeit von (K) sagt sie nichts.

### 5.2 k = 1: m = 8, r = 39

Zahlen: q = 39 − 32 = 7, dim K′ = 39 − 24 = 15, 3m = 24, 12m = 96. Rechnung 2.1 gilt (n ≥ 3).

| Fall | rk L | rk H | dim N | dim V_0 | dim K′ | dim J³_0 = 16 − l | (★): dim K″ ≤ 21 + n | untere Schranke 15 + dim J³_0 | dim K″ | (K): dim V_0 + 96 ≤ 4·dim K″ | Ergebnis |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 7 | 5 | 3 | 1 | 15 | 9 | 24 | 24 | 24 | 97 ≤ 96, falsch | Widerspruch |
| R2 | 7 | 5 | 3 | 0 | 15 | 9 | 24 | 24 | 24 | 96 ≤ 96, gilt | kein Widerspruch |
| R3 | 6 | 4 | 4 | 2 | 15 | 10 | 25 | 25 | 25 | 98 ≤ 100, gilt | kein Widerspruch |

Probe der Ungleichungen für k = 1: R1: (G) 16 + 5 ≤ 7 + 14 = 21 ✓, (I) 7 + 2 ≤ 10 ✓, (H) 3 + 7 ≤ 1 + 10 ✓, (S) 1 + 2 ≤ 3 ✓. R2: wie R1 mit s = 0, (H) 10 ≤ 10 ✓, (S) greift nicht. R3: (G) 16 + 4 ≤ 6 + 14 ✓, (I) 6 + 2 ≤ 8 ✓, (H) 4 + 6 ≤ 2 + 8 ✓, (S) 2 + 2 ≤ 4 ✓.

**Ergebnis k = 1: Der Weg schließt R1 und schließt R2 und R3 nicht.** In R2 und R3 ist die Voraussetzung von (K) erfüllt, aber (K) gilt dort ohne Widerspruch.

## 6. Zusammenfassung

- Restfälle für k ≥ 1 (aus `finrank_Kbar`, `ineq_G`, `rank_L_le_q`, `lemma_I`, `lemma_H`, `restfall_Ssub_add_two_le`, Rechnung [H]): R1 = (rk L, rk H, dim N, dim V_0) = (4k + 3, 2k + 3, 3k, 3k − 2), R2 = (4k + 3, 2k + 3, 3k, 3k − 3), R3 = (4k + 2, 2k + 2, 3k + 1, 3k − 1). Überall dim K′ = 9k + 6 (`decomp_finrank_Kprime`); dim J³_0 = 2m − rk L, also 6k + 3 in R1, R2 und 6k + 4 in R3 [H].
- dim K″ liegt aus (★) und der Inklusion fest: 15k + 9 in R1, R2, 15k + 10 in R3, jeweils = dim K′ + dim J³_0.
- Die Inklusion K′ ⊕ Θ(J³_0) ⊆ K″ ist in den Dateien der Positivliste für allgemeines m, r nur in Bausteinen gedeckt; die Aussage Θ(J³_0) ⊆ K″ fehlt als Satz (Rechnung in 3.4).
- Mit (K): R1 schließt für alle k ≥ 1, R2 und R3 für k ≥ 2. Der Weg schließt alle Restfälle genau für k ≥ 2.
- k = 0: kein Widerspruch in keinem der drei Fälle (in einem davon folgt die Voraussetzung von (K) nicht). k = 1: nur R1 geschlossen, R2 und R3 offen.

## 7. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit des Programms unter einer Sekunde. Dauer aus den Git-Zeitstempeln ablesbar.
