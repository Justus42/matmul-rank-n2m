# S8-03: Unabhängige Nachrechnung der Zahlen und Glieder für k = 2 (⟨3,2,12⟩, Länge 58)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Alles hier ist eine Rechnung eines Agenten und hat höchstens den Status, den der Orchestrator vergibt. Kein Lean, keine Änderung unter `lean/`, keine Konstruktion eines Verfahrens.

- Auftrag: S8-03, Stufe 8, Runde 1 (Teil von Punkt 4 des Tors). Rolle: Nachrechnung ohne Sicht auf den Bauplan der Familie.
- Stand der gelesenen Dateien: `main` bei `16c7aa3`.
- Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-4gbuhy`.
- Keine Subagenten, kein Fremdmodell.

---

## 0. Ergebnis in Kürze

1. **Restfall.** Für m = 12, r = 58 lassen die allgemeinen Ungleichungen genau ein Tupel zu: **(dim Q, rk L, rk H, dim N, Δ, dim Ŝ) = (10, 10, 6, 6, 2, 4)**. Daraus dim J = 12, dim K′ = 22, dim f_0(N) = 6, dim J³_0 = 14, dim V_0 = dim f_0(Ŝ) = 4. Allgemein für m = 5k + 2, r = 24k + 10: (4k+2, 4k+2, 2k+2, 3k, 2, 3k−2). Von Hand (Abschnitt 3) und mit einem eigenen Programm für k = 1 bis 30 (Abschnitt 3.3) gleich.
2. **Glieder.** Alle elf Glieder aus Abschnitt 5 der Einschätzung folgen bei mir für k = 2 mit den Zahlen der Tabelle (Abschnitt 5). **Ich habe keine Stelle gefunden, an der ein Glied für k = 2 nicht folgt, und keine Zahl, die anders herauskommt** als die Zahlen, die in der Liste der elf Glieder stehen (|Y| = 18k + 8 = 44, |Ω| = 6k + 2 = 14, dim K″|_Y = 9k + 4 = 22, Zählung 3·3k − (3k − 2) = 6k + 2 = 14).
3. **(★)** lautet für k = 2: dim K″ + 36 ≤ 66 + 6, also dim K″ ≤ 36. Mit dim K″ ≥ 3m = 36 (Zerlegungssatz) ist dim K″ = 36. Mein Beweis von (★) braucht nur (SC) und die Brent-Gruppe (A), weder (SN2) noch den Restfall (Abschnitt 4.3).
4. **Anmerkungen ohne Lückencharakter** (Abschnitt 6): (G4′) braucht keine Interpolation; die alten Wortlaute G-05 („w bis auf einen Faktor eindeutig“) und G-19 („T_{ξ(z)} = {z}“) kann ich für k = 2 nicht herleiten, sie werden auf dem Weg auch nicht gebraucht; dim V_0·P_2 ist für k = 2 nicht festgelegt (zwischen 8 und 12), ebenfalls nicht gebraucht.

---

## 1. Was ich gelesen habe und was mir eingeblendet war

**Gelesen:** `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 1 bis 7 (davon Abschnitt 3 mit Stufe 7 und Stufe 8 ganz); `STATUS.md` ganz; `LOG.md` die letzten etwa 9000 Zeichen (Abschluss Stufe 7, Protokoll 0.10, Start Stufe 8, Literaturwache, Anfragetext der Wegprüfung); von `erkundung/s7-einschaetzung.md` nur Abschnitt 5 (Zeilen 111 bis 154); `lean/prosa/s5_327_kette.md` Zeilen 1 bis 729 (Begriffe, K-1 bis K-40 bis Schritt 2); `lean/prosa/s6_327_bauplan.md` ganz; unter `lean/YangBounds/` die Signaturen aller Dateien `K327*.lean` (Liste der `theorem`/`def`-Zeilen), `K327Restfall.lean` ganz, Auszüge aus `K327Local.lean`, `K327SatzG.lean`, `K327SatzG4.lean`, `K327Operators.lean`, `K327Kern.lean`, `K327Decomp.lean`, `K327Closing.lean`, `K327Frame.lean`, `K327Endsatz.lean`, die Signaturen von `lemma_B`, `φ0_injective`, `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`, `yang_n3_of_stronglyNormalized` in `YangN3Teil3.lean`, `yang_n3_infinite` in `YangN3.lean`, `le_tensorRank_of_infinite` in `YangN3Teil1.lean`. `lean/MatMulRank/` habe ich nur als Dateiliste gesehen. `versuche/`: Dateiliste gesichtet (Regel 7); dort liegt nichts zu Stufe 7 oder 8.

**Nicht gelesen:** `lean/prosa/s8_familie_bauplan.md`, Zweige und Pull Requests zu S8-01, S8-02, S8-04, der Zweig `stufe8`, die Berichte `erkundung/s7-01` bis `s7-08` und ihre Unterordner, `erkundung/s8-wegpruefung/`.

**Offenlegung, was ich trotzdem gesehen habe:**

- Beim Auflisten der Überschriften von `erkundung/s7-einschaetzung.md` (`grep "^#"`) erschienen auch vier Zeilen aus deren Abschnitt 8.1, die mit `#` beginnen: „accepted Z files in table: 126“, „analysed (file, seed) pairs: 378, skipped: 3“, „(*) violated: 0“, „slack histogram …“, „tight (slack 0) / total: length 5m 126/309, other lengths 0/69“. Dazu die Überschriften der Abschnitte 1 bis 10.
- `LOG.md` nennt die Rechnung des Chats außerhalb des Projekts „3·13 − 3·7 + 3 = 21 für m = 7“ zu (★). Den Wortlaut von (★) aus Abschnitt 6 der Einschätzung habe ich nicht gelesen; ich habe (★) aus dem Auftrag („dim K″ + 3·dim J ≤ 3·dim K′ + dim f_0(N)“) genommen.
- Die Dateinamen `erkundung/s7-0x-…` (Verzeichnisliste von `erkundung/`).
- **Eingeblendet aus dem Projektgedächtnis:** der Index (`MEMORY.md`, Regeln und Vorgaben von Justus, keine Befunde zur Familie) und zwei Einzeleinträge, `aussagen-abgleich-n3` (Bridge und lokaler Lean-Bau) und `gemini-bridge` (Bridge-Freigabe, Zeitlimit). Nichts davon betrifft die Rechnung.

---

## 2. Lage und Bezeichnungen für k = 2

Wie Lage (L) im Bauplan zu 3×2×7 (Abschnitt 1.2) mit 7 → 12, 34 → 58: K ist ein beliebiger Körper, V̂ = (α̂_t, β̂_t, Ĉ_t)_{t=1..58} ein Verfahren der Länge 58 für ⟨3,2,12⟩ über K mit (SC) α̂_t(e_00) = 1, (SN2) und (FE). Alle Bezeichnungen aus 1.2 und 1.4 der Kette werden für V̂ gebildet, mit Indizes t ∈ {1, …, 58} und k ∈ {1, …, 12}. Y := {t : α̂_t hat Rang 1}, Ω := {t : α̂_t hat Rang 2}; wegen (SC) zerlegen sie {1, …, 58}.

**V_0 := f_0(Ŝ)** (an der Stelle des Vektors w). Für v ∈ K^58 und d ≥ 0 ist v·P_d wie in der Kette, und V_0·P_d := Σ_{v∈V_0} v·P_d = {Σ_l f_l·v_l : v_l ∈ V_0, f_l ∈ P_d}. Ist v_1, …, v_s eine Basis von V_0, dann V_0·P_d = Σ_l v_l·P_d, und V_0·P_{d+1} = V_0·P_d + a_1·(V_0·P_d) + a_2·(V_0·P_d).

**δ** : f_0(N)³ → K^58 × K^58 × K^58, (n_01, n_02, n_12) ↦ (a_1n_01 + a_2n_02, −n_01 + a_2n_12, −n_02 − a_1n_12). Das ist die Koszul-Abbildung aus dem Beweis von K-3, mit Elementen von f_0(N) an der Stelle der Linearformen ψ_ik·w.

Grundtatsachen, die ich aus der Kette für allgemeines m, r übernehme (dort für ein beliebiges Verfahren mit (SN1) oder (SC) mit Beweis ausgeschrieben, ohne Gebrauch von 7 oder 34): K-7, K-12 (Kernteil: a_0 = 1, f_0 = ℬ, f_i = a_i·f_0), K-13 bis K-17, K-22 ((A) bis (D) mit 3m = 36 Vektoren b_iq_k, κ, (C′)), K-25 (b), (c), K-26, K-6, K-2. In den Beweisen dieser Glieder kommt m = 7 nur als Zahl der Indizes k vor; ich habe jede Stelle mit m = 12 nachgelesen.

---

## 3. Der Restfall (Glied 2)

### 3.1 Die Ungleichungen in der Form des Lean-Bestands

Für ein Verfahren der Länge r für ⟨3,2,m⟩ mit (SN1), (SN2) (`YangN3Teil3.lean`, alle mit allgemeinem m, r):

| Name | Ungleichung |
|---|---|
| `finrank_Kbar` | dim Q + 4m = r |
| `rank_L_le_q` | rk L ≤ dim Q |
| `ineq_G` (G) | 2m + rk H ≤ rk L + 2·dim Q |
| `lemma_H` | dim N + rk L ≤ dim Ŝ + 2·rk H, also dim Ŝ ≥ dim N − Δ |
| `lemma_I` | rk L + min(2, dim N) ≤ 2·rk H, also Δ ≥ min(2, dim N) |
| `restfall_Ssub_add_two_le` (Lemma B für X = Ŝ) | Ŝ ≠ 0 ⇒ dim Ŝ + 2 ≤ dim N |
| Rangsatz für H | dim N + rk H = m |

### 3.2 Von Hand, m = 12, r = 58

1. dim Q = 58 − 48 = **10**.
2. (G): 24 + rk H ≤ rk L + 20, also **rk H ≤ rk L − 4**.  (1)
3. rk L ≤ 10, also rk H ≤ 6 und dim N = 12 − rk H ≥ 6 ≥ 2. Lemma I gibt Δ ≥ 2, also **rk L + 2 ≤ 2·rk H**.  (2)
4. (1) und (2): rk L + 2 ≤ 2·rk H ≤ 2·rk L − 8, also rk L ≥ 10. Mit rk L ≤ 10: **rk L = 10**.
5. (1): rk H ≤ 6. (2): 2·rk H ≥ 12, rk H ≥ 6. Also **rk H = 6**, **dim N = 6**, **Δ = 12 − 10 = 2**.
6. Lemma H: dim Ŝ ≥ 6 − 2 = 4, also Ŝ ≠ 0. Lemma B für X = Ŝ: dim Ŝ + 2 ≤ dim(f_0(Ŝ) + f_1(Ŝ) + f_2(Ŝ)) ≤ dim f_0(N) = dim N = 6 (f_0 injektiv, (T4)). Also **dim Ŝ = 4**.

Ergebnis: **(dim Q, rk L, rk H, dim N, Δ, dim Ŝ) = (10, 10, 6, 6, 2, 4)**, genau ein Tupel.

Allgemein (gleiche Schritte, m = 5k + 2, r = 24k + 10): dim Q = 4k + 2; (G) gibt rk H ≤ rk L − 2k; rk H ≤ 2k + 2, dim N ≥ 3k ≥ 2; Lemma I; rk L ≥ 4k + 2; also (4k+2, 4k+2, 2k+2, 3k, 2, 3k−2). Für k = 1 ist das (6, 6, 4, 3, 2, 1), der Restfall K-19.

**Folgerungen** (K-21 mit m = 12, Beweise dort ohne Gebrauch von 7):

- dim J = m = **12** (q_1, …, q_12 linear unabhängig, (T4)).
- dim K′ = r − 3m = **22** ((T3)).
- rk L = dim Q: L ist surjektiv, also **K′ = J + a_1·J + a_2·J** (K-21 (b)).
- **f_0(N) = {j ∈ J : a_1j ∈ J, a_2j ∈ J}**, dim **6** (K-21 (c)).
- **V_0 = f_0(Ŝ) = {j ∈ f_0(N) : a_1j ∈ f_0(N), a_2j ∈ f_0(N)}**, dim **4** (K-21 (d)).
- J³ → K′, (j_0, j_1, j_2) ↦ j_0 + a_1j_1 + a_2j_2, ist surjektiv, also **dim J³_0 = 36 − 22 = 14** (K-25 (a)).

### 3.3 Mit dem eigenen Programm

`erkundung/s8-03/restfall.py` (Python 3, nur ganze Zahlen, ohne Abhängigkeiten) zählt alle ganzzahligen Tupel in den Bereichen 0 ≤ rk L ≤ 2m, 0 ≤ rk H ≤ m, 0 ≤ dim Ŝ ≤ dim N ab, die die sieben Zeilen aus 3.1 erfüllen. Aufruf `python3 erkundung/s8-03/restfall.py`, Laufzeit unter 1 Sekunde. Ausgabe wörtlich:

```
== k = 2: m = 12, r = 58 ==
tuple (dimQ, rkL, rkH, dimN, Delta, dimS) = (10, 10, 6, 6, 2, 4)
  derived: {'dimJ': 12, 'dimKp': 22, 'dimf0N': 6, 'dimV0': 4, 'dimJ30': 14, 'Kpp_upper': 36, 'Kpp_lower': 36, 'delta_image': 14}
number of tuples: 1

== drop one inequality at a time (k = 2) ==
without G: 265 tuples (more than 8)
without Lq: 38 tuples (more than 8)
without H: 5 tuples [(10, 10, 6, 6, 2, 0), (10, 10, 6, 6, 2, 1), (10, 10, 6, 6, 2, 2), (10, 10, 6, 6, 2, 3), (10, 10, 6, 6, 2, 4)]
without I: 1 tuples [(10, 10, 6, 6, 2, 4)]
without B: 3 tuples [(10, 10, 6, 6, 2, 4), (10, 10, 6, 6, 2, 5), (10, 10, 6, 6, 2, 6)]

== k = 1..30: compare with closed forms ==
1 7 34 [(6, 6, 4, 3, 2, 1)] OK
2 12 58 [(10, 10, 6, 6, 2, 4)] OK
3 17 82 [(14, 14, 8, 9, 2, 7)] OK
4 22 106 [(18, 18, 10, 12, 2, 10)] OK
all k = 1..30 match closed forms: True

== other lengths near 24k+10 for m = 12 (for orientation) ==
r = 56 tuples: []
r = 57 tuples: []
r = 58 tuples: [(10, 10, 6, 6, 2, 4)]
r = 59 tuples: 27 tuples
r = 60 tuples: 82 tuples
r = 61 tuples: 156 tuples
```

Gefolgert wird nur: Das Programm stimmt mit 3.2 überein, für k = 1 bis 30 mit der geschlossenen Form. „without I: 1 tuple“ heißt: Lemma I folgt hier schon aus Lemma H und Lemma B für Ŝ (so lautet auch der Beweis von K-17). Die Spalten `Kpp_upper`, `Kpp_lower`, `delta_image` sind die Zahlen aus (★), dem Zerlegungssatz und (KS′) (Abschnitt 4).

---

## 4. Die elf Glieder für k = 2

Zu jedem Glied: Wortlaut mit den Zahlen für k = 2, Beweis oder die Stelle, an der ich ihn nicht führen kann, benutzte Glieder der Kette und Lean-Sätze. „Lean, allgemein“ heißt: Der Satz hat in `lean/YangBounds/` schon die Parameter `{m r : ℕ}` (nach Signatur, Beweise nicht im Einzelnen gelesen). „Lean, 7/34“ heißt: Der Satz ist für `BilinearAlgorithm K 3 2 7 34` geschrieben; er wäre auf m = 12, r = 58 umzuschreiben.

### 4.1 Glied 1: Rahmen (G-23 bis G-28) mit m = 12, r = 58

**Wortlaut.** Ist K unendlich und alg ein Verfahren der Länge 58 für ⟨3,2,12⟩ über K, dann gibt es ein Verfahren alg′ der Länge 58 für ⟨3,2,12⟩ über K mit (SC), (SN2) und (FE).

**Beweis.** Wie G-28 (Bauplan 3.6, Schritt 2). Die einzige Stelle mit Zahlen ist G-27 (keine Nullform): Wäre α_t = 0, gäbe K-9 ein Verfahren der Länge ≤ 57; `yang_n3_infinite` (m = 12 ≥ 2) verlangt 24·12 + 2 = 290 ≤ 5·57 = 285, Widerspruch. Allgemein: 24(5k+2) + 2 = 120k + 50 = 5(24k + 10), also ist 24k + 10 genau Yangs Schranke und 24k + 9 liegt darunter. Die übrigen Schritte (Polynom aus den Minoren für alle ungeordneten Paare ohne (I), (II), K-11 mit Zusatzfaktor, Skalierung, (FE) aus K-33 (iv), (v)) hängen nicht von m und r ab.

**Benutzt:** K-1, K-8, K-9, K-10, K-11, K-12, K-18 (b) in der Fassung „Yangs Schranke“, K-32, K-33 (iv), (v). **Lean:** allgemein `lemmaA_with_factor`, `scale_props`, `apoint_change`, `pair_forms`, `yang_n3_infinite`, `removeZeroAlpha`; 7/34 `no_zero_forms`, `frame`.

### 4.2 Glied 2: Restfall

Abschnitt 3. **Wortlaut.** Für ein Verfahren der Länge 58 für ⟨3,2,12⟩ über einem beliebigen Körper mit (SN1), (SN2): dim Q = 10, rk L = 10, rk H = 6, dim N = 6, dim Ŝ = 4 (also Δ = 2). **Benutzt:** K-13, K-14 (i), K-15, K-16, K-17, (T4). **Lean:** allgemein `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`, `restfall_Ssub_add_two_le`, `φ0_injective`; 7/34 `restfall` (der Beweis schließt mit `omega` aus festen Zahlen; mit m = 12, r = 58 geht dieselbe Rechnung, siehe 3.2).

### 4.3 Glied 3: die Dimensionsschranke (★)

**Wortlaut für k = 2.** In Lage (L) gilt dim K″ + 3·dim J ≤ 3·dim K′ + dim f_0(N), also **dim K″ + 36 ≤ 66 + 6, dim K″ ≤ 36**. Mit dem Zerlegungssatz (K^58 = K″ + b_0·K′, dim K″ ≥ 3m = 36) folgt **dim K″ = 36**, und **K^58 = K″ ⊕ b_0·K′** mit dim b_0·K′ = 22 (Multiplikation mit b_0 ist auf K′ injektiv).

**Beweis von (★)** (nur (SC) und (A) werden gebraucht, nicht (SN2) und nicht der Restfall; die Schranke gilt für jedes skalierte Verfahren). Nach (A) und a_0 = 1 ist J + a_1·J + a_2·J ⊆ K′. Die Abbildung

  μ : K′³ → K″, (x_0, x_1, x_2) ↦ x_0 + a_1·x_1 + a_2·x_2,

ist nach Definition von K″ surjektiv, also dim K″ = 3·dim K′ − dim ker μ. Die Abbildung

  ψ : J³ → K′³, (j, j′, j″) ↦ (a_1j + a_2j′, −j + a_2j″, −j′ − a_1j″)

ist erklärt (alle Komponenten liegen in J + a_1J + a_2J ⊆ K′), und ihr Bild liegt in ker μ: μ(ψ(j, j′, j″)) = a_1j + a_2j′ − a_1j + a_1a_2j″ − a_2j′ − a_2a_1j″ = 0. Kern von ψ: Aus ψ(j, j′, j″) = 0 folgt j = a_2j″, j′ = −a_1j″ (die erste Komponente ist dann a_1a_2j″ − a_2a_1j″ = 0 von selbst). Also ist ker ψ = {(a_2j″, −a_1j″, j″) : j″ ∈ J, a_1j″ ∈ J, a_2j″ ∈ J}, und j″ ↦ (a_2j″, −a_1j″, j″) bildet {j ∈ J : a_1j, a_2j ∈ J} = f_0(N) (K-21 (c)) bijektiv darauf ab. Also dim ψ(J³) = 3·dim J − dim f_0(N), und

  dim ker μ ≥ dim ψ(J³) = 3·dim J − dim f_0(N),

also dim K″ ≤ 3·dim K′ − 3·dim J + dim f_0(N). ∎

Für k = 2: 3·22 − 3·12 + 6 = 36. Allgemein: 3(9k+4) − 3(5k+2) + 3k = 15k + 6 = 3m. Für k = 1: 3·13 − 21 + 3 = 21. Die Schranke ist in der Familie genau so scharf, dass sie mit dem Zerlegungssatz zusammenfällt.

**Probe (kein Teil des Beweises).** `erkundung/s8-03/stern_probe.py` prüft (★) über GF(10007) an 379 zufälligen, strukturierten Beispielen (Diagonalvektoren a_1, a_2 mit wiederholten Punkten, J = V·P_2 + Zufallsvektoren, K′ ⊇ J + a_1J + a_2J), dazu die Zählung von δ aus 4.5. Ausgabe: `trials: 379, with N0 != 0: 305, (STAR) tight: 112, failures: 0` (Laufzeit etwa 33 Sekunden).

**Benutzt:** K-12 (a_0 = 1, f_i = a_i·f_0), K-21 (c) für allgemeines m, K-22 (A). Für die Gleichheit: K-24 (allgemein: (D) mit 36 Vektoren, (C′), dim K′ = 22). **Lean:** allgemein `decomp_finrank_Kprime`, `decomp_J_le_Kprime`, `decomp_mul_mem_Kpp`, `decomp_Kprime_sup_span`; 7/34 `spaces` (f_0(N)-Beschreibung), `brent_groups`, `decomposition`.

### 4.4 Glied 4: (E1) f_0(N) = V_0·P_1 und V_0·P_2 ⊆ J

**Wortlaut für k = 2.** dim V_0 = 4, **V_0·P_1 = V_0 + a_1·V_0 + a_2·V_0 = f_0(N)** (dim 6), **V_0·P_2 ⊆ J** (dim J = 12) und V_0·P_3 ⊆ K′.

**Beweis.** Nach K-21 (d) ist a_iV_0 ⊆ f_0(N) für i = 1, 2, und V_0 ⊆ f_0(N); also V_0·P_1 ⊆ f_0(N). Nach Lemma B (K-13) für X = Ŝ ≠ 0 ist dim(f_0(Ŝ) + f_1(Ŝ) + f_2(Ŝ)) ≥ dim Ŝ + 2 = 6, und f_i(Ŝ) = a_i·V_0 (K-12). Also dim V_0·P_1 ≥ 6 = dim f_0(N), Gleichheit. Dann V_0·P_2 = f_0(N) + a_1f_0(N) + a_2f_0(N) ⊆ J nach K-21 (c), und V_0·P_3 = V_0·P_2 + a_1·V_0·P_2 + a_2·V_0·P_2 ⊆ J + a_1J + a_2J = K′. ∎ Für jedes v ∈ V_0 folgt v·P_2 ⊆ J und v·P_3 ⊆ K′.

Allgemein: dim V_0 + 2 = 3k − 2 + 2 = 3k = dim f_0(N); das ist genau die Gleichheit im letzten Schritt des Restfalls.

**Benutzt:** K-12, K-13, K-19 in der Fassung 3.2, K-21 (c), (d). **Lean:** allgemein `lemma_B`, `φ0_injective`; 7/34 `spaces` (`spaces_f0N_eq`, `spaces_f0S_eq`), `vector_w` (dessen Teil w·P_1 = f_0(N) ist die Raumfassung hier mit dim V_0 = 1).

### 4.5 Glied 5: (E2) (KS′) J³_0 = δ(f_0(N)³)

**Wortlaut für k = 2.** δ(f_0(N)³) = J³_0, und **dim δ(f_0(N)³) = 3·6 − 4 = 14 = dim J³_0**. Gleichwertig (KS′): Zu jedem (j_0, j_1, j_2) ∈ J³_0 gibt es n_01, n_02, n_12 ∈ f_0(N) mit j_0 = a_1n_01 + a_2n_02, j_1 = −n_01 + a_2n_12, j_2 = −n_02 − a_1n_12. Insbesondere **J³_0 ⊆ (V_0·P_2)³**.

**Beweis.** *Bild in J³_0:* a_in ∈ J für n ∈ f_0(N) (K-21 (c)) und f_0(N) ⊆ J, also liegen die Komponenten in J; die Summe j_0 + a_1j_1 + a_2j_2 ist a_1n_01 + a_2n_02 − a_1n_01 + a_1a_2n_12 − a_2n_02 − a_2a_1n_12 = 0. *Kern:* δ(n) = 0 heißt n_01 = a_2n_12, n_02 = −a_1n_12 mit n_01, n_02 ∈ f_0(N); also ker δ ≅ {n ∈ f_0(N) : a_1n ∈ f_0(N), a_2n ∈ f_0(N)} = V_0 (K-21 (d)), dim 4. *Zählung:* dim δ(f_0(N)³) = 18 − 4 = 14 = dim J³_0 (3.2). Also Gleichheit. *Inklusion:* Die Komponenten von δ(n) liegen in f_0(N) + a_1f_0(N) + a_2f_0(N) = V_0·P_2 (4.4). ∎

Allgemein: 3·3k − (3k − 2) = 6k + 2 = 3(5k+2) − (9k+4). Für k = 1: 9 − 1 = 8, und mit f_0(N) = w·P_1 ist δ(f_0(N)³) genau die Menge aus (KS).

**Benutzt:** K-21 (c), (d), K-25 (a) (Surjektivität J³ → K′ aus K-21 (b)), 4.4. Nicht gebraucht: K-3, K-28 bis K-31 (Gestalt, Koszul). **Lean:** fehlt; Bausteine `J30`, `syzMap`, `KS` (Definition mit w, für V_0 umzuschreiben), 7/34 `condition_D'` (dim J³_0 = 8).

### 4.6 Glied 6: (E3) und (GM) für die Familie

**Wortlaut für k = 2.** (a) Θ(J³_0) ⊆ K″, Θ ist auf J³_0 injektiv, Θ(J³_0) ∩ K′ = 0, dim Θ(J³_0) = 14. (b) **K″ = K′ ⊕ Θ(J³_0)** (22 + 14 = 36). (c) **K″ ist ein 𝒜-Modul.** (GM) zusammen: dim K″ = 36, K″ 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (V_0·P_2)³, K^58 = K″ ⊕ b_0·K′.

**Beweis.** (a) Für j = δ(n): Θ(j) = b_0(a_1n_01 + a_2n_02) + b_1(−n_01 + a_2n_12) + b_2(−n_02 − a_1n_12) = (a_1b_0 − b_1)·n_01 + (a_2b_0 − b_2)·n_02 + (a_2b_1 − a_1b_2)·n_12 = −ω_01·n_01 − ω_02·n_02 − ω_12·n_12. Nach K-26 (allgemein: ω_ik·J ⊆ K″, Beweis aus (C) ohne Zahlen) liegt das in K″. Injektivität und Θ(J³_0) ∩ K′ = 0: K-25 (b), (d) (aus (D): die 36 Vektoren b_iq_k sind modulo K′ unabhängig). dim 14 nach 4.5. (b) K′ + Θ(J³_0) ⊆ K″ direkt, Dimension 22 + 14 = 36 = dim K″ (4.3). (c) a_l·K′ ⊆ K″ nach Definition. Für j = δ(n) ist a_l·Θ(j) = −Σ ω_ik·(a_l·n_ik), und a_l·n_ik ∈ a_l·f_0(N) ⊆ J, also nach K-26 in K″. Mit (b): a_l·K″ ⊆ K″. (GM) sammelt (a) bis (c), 4.3, 4.5. ∎

**Benutzt:** K-22, K-24, K-25 (b) bis (d), K-26, (★), 4.4, 4.5. Statt K-27 bis K-31. **Lean:** allgemein `closing_Theta_eq` (Θ(j) = −Σ ψ_ik·ω_ik·w, mit w-Form, für V_0 umzuschreiben); 7/34 `condition_D'`, `omega_mul_J`, `closing_lemma`, `satzG_GM`.

### 4.7 Glied 7: Satz G (G0) bis (G3) mit |Y| = 44, |Ω| = 14

**Wortlaut für k = 2.** (G0) Jede Faser liegt ganz in Y oder ganz in Ω; auf einer Faser in Ω ist α̂_t konstant, also a, b, b_0, c_1, c_2. (G1) c_1 = c_2 = 0 auf Y, (c_1(z), c_2(z)) ≠ (0, 0) für z ∈ Ω. (G2) Für jede Faser T_ξ ⊆ Y ist |T_ξ| = 2·d_ξ, Σ_{T_ξ⊆Y} d_ξ = 22, **|Y| = 44, |Ω| = 14**. (G3) K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.

**Beweis.** (G0): (FE) für t ∈ Y, t′ ∈ Ω in einer Faser: α̂_t = α̂_t′ unmöglich (verschiedener Rang), „beide Rang 1“ unmöglich. Für t, t′ ∈ Ω in einer Faser: „beide Rang 1“ falsch, also α̂_t = α̂_t′. (G1): K-33 (i) in der Kernfassung (Rang 1 ⇔ c = 0, aus (SC)). (G2), (G3): K-35 Schritte 3 und 4 mit den neuen Zahlen. K″ ist ein 𝒜-Modul (4.6), K-6 (ii) gibt K″ = ⊕ M_ξ, Σ d_ξ = 36. Aus K^58 = K″ + b_0K′: |T_ξ| ≤ 2d_ξ; auf Fasern in Ω ist b_0 konstant, also d_ξ = |T_ξ|. Summe: **22 = 58 − 36 = Σ_{T_ξ⊆Y}(|T_ξ| − d_ξ) ≤ |Y|/2**, also |Y| ≥ 44, |Ω| ≤ 14. Θ(J³_0) = {c_1j_1 + c_2j_2} (K-25 (c)) liegt in K″ ∩ K^Ω = ⊕_{T_ξ⊆Ω} K^{T_ξ} = K^Ω, also **14 = dim Θ(J³_0) ≤ |Ω|**. Also |Ω| = 14, |Y| = 44, Θ(J³_0) = K^Ω, Gleichheit in jeder Faser von Y, Σ_Y d_ξ = 22, K″ = K′ ⊕ K^Ω (aus 4.6 (b)), K′ ∩ K^Ω = 0. ∎

Allgemein: r − dim K″ = 9k + 4 = dim K′, |Y| = 2(9k + 4) = 18k + 8, |Ω| = r − |Y| = 6k + 2 = dim J³_0. Dass die obere Schranke für |Ω| aus der Zählung und die untere aus dim Θ(J³_0) zusammenfallen, liegt an r − 2·dim K′ = 24k + 10 − 18k − 8 = 6k + 2 = dim J³_0; das ist dieselbe Gleichung wie dim K″ = dim K′ + dim J³_0.

**Benutzt:** (FE), K-2, K-6, K-25 (c), (d), K-33 (i), 4.3, 4.6. Kein w. **Lean:** allgemein `fiber_decomposition`, `interpolation`, `g4_mem_Om_of_fiber`, `g4_cVec_eq_of_alpha_eq`; 7/34 `satzG_G0_G3` (nimmt noch `hw : IsW alg w` als Annahme; in der Familie entfällt sie oder wird durch V_0 ersetzt).

### 4.8 Glied 8: (G4′)

**Wortlaut für k = 2.** Zu jedem z ∈ Ω (|Ω| = 14) gibt es v ∈ V_0 (dim 4) mit v(z) ≠ 0.

**Beweis.** Angenommen v(z) = 0 für alle v ∈ V_0. Jedes Element von V_0·P_2 ist Σ_l f_l·v_l mit v_l ∈ V_0, an z also Σ_l f_l(ξ(z))·v_l(z) = 0. Nach 4.5 ist J³_0 ⊆ (V_0·P_2)³, nach K-25 (c) ist Θ(j) = c_1·j_1 + c_2·j_2, also Θ(j)(z) = c_1(z)j_1(z) + c_2(z)j_2(z) = 0 für jedes j ∈ J³_0. Nach (G3) ist aber Θ(J³_0) = K^Ω ∋ e_z, und e_z(z) = 1. Widerspruch. ∎

Anmerkung: Der Beweis braucht keine Interpolation (K-2) und kein Konstantsein von c_1, c_2 auf Fasern, anders als K-35 Schritt 5. Er braucht nur (G3) Θ(J³_0) = K^Ω, K-25 (c) und 4.5.

**Benutzt:** K-25 (c), 4.5, 4.7 (G3). **Lean:** fehlt; Muster 7/34 `satzG_G4`, `g4_KOn_le`, `g4_w_ne_zero`.

### 4.9 Glied 9: Operatoren (G-20) mit dim K″|_Y = 22

**Wortlaut für k = 2.** (a) Y ist eine Vereinigung von Fasern, K″|_Y = ⊕_{T_ξ⊆Y} M_ξ, **dim K″|_Y = 22**, und jedes g ∈ 𝒜 wirkt auf M_ξ als Skalar g(ξ). (b) Für jede Faser T_ξ ⊆ Y ist K^{T_ξ} = M_ξ ⊕ b_0·M_ξ, b_0 auf M_ξ injektiv, und es gibt eindeutige τ_ξ, ν_ξ mit b_0²·m = b_0·τ_ξ(m) − ν_ξ(m). (c) κ(j)|_Y = −τ(j|_Y), (b_0·π(j))|_Y = −ν(j|_Y) für alle j ∈ J; τ, ν vertauschen mit 𝒜.

**Beweis.** Wortgleich K-36, mit (G0), (G2) aus 4.7, (GM) aus 4.6 und K-22 ((B), κ(j) ∈ K′, π(j) = b_0j + κ(j)). Die einzige Zahl ist dim K″|_Y = Σ_Y d_ξ = 22 (G2). ∎ Wichtig für Glied 10: dim K″|_Y = 22 = dim K′, und die Einschränkung K′ → K″|_Y ist injektiv (Kern K′ ∩ K^Ω = 0, (G3)), also bijektiv.

**Benutzt:** K-6, K-22, 4.6, 4.7. **Lean:** allgemein `split_operators`, `onSet_*`, `finrank_KOn`; 7/34 `operators` (Zahl 13 im Wortlaut, `hw` als Annahme).

### 4.10 Glied 10: (G21′)

**Wortlaut für k = 2.** Für jedes v ∈ V_0 und jedes z ∈ Ω ist v(z) = 0.

**Beweis.** K-37 mit v an der Stelle von w. Ich schreibe die Stellen aus, an denen w vorkommt, und prüfe, was für v gilt.

*Fortsetzung.* E : K″|_Y → K′ sei die Umkehrung der Einschränkung (bijektiv nach 4.9), η(y) := E(y)(z). Für x ∈ K′ ist x(z) = η(x|_Y). Hier kein w.

*(P_i), (Q_0), (Q_i)* für alle j ∈ J: wörtlich K-37, benutzt (C′), (B), κ(j) ∈ K′, (G1), τ, ν. Kein w. Wahl von ε mit ε_1c_1(z) + ε_2c_2(z) = 1 nach (G1); ℓ* := ε_1(a_1 − z_1) + ε_2(a_2 − z_2) ∈ P_1, ℓ*(ξ(z)) = 0. Daraus (P) η(j_Y) = η(ℓ*·τ(j_Y)) und (Q) η((β_z − τ)(j_Y)) + η(ℓ*·ν(j_Y)) = 0.

*Einsetzen von j = v·G mit G ∈ P_2.* Das ist erlaubt, weil v·P_2 ⊆ J (4.4). Sei ω_v := v|_Y ∈ K″|_Y (v ∈ J ⊆ K′ ⊆ K″). Für G ∈ P_2 ist v·G ∈ J ⊆ K′ und (v·G)|_Y = G·ω_v, also η(G·ω_v) = (v·G)(z) = v(z)·G(ξ(z)). Mit 𝔱(g) := η(τ(g·ω_v)), 𝔫(g) := η(ν(g·ω_v)) für g ∈ 𝒜 und weil τ, ν mit 𝒜 vertauschen und K″|_Y unter 𝒜 abgeschlossen ist:
 (P′) 𝔱(ℓ*·G) = v(z)·G(z),
 (Q′) β_z·v(z)·G(z) − 𝔱(G) + 𝔫(ℓ*·G) = 0,
 (Q_0′) β_z²·v(z)·G(z) − β_z·𝔱(G) + 𝔫(G) = 0,
für alle G ∈ P_2 (G(z) := G(ξ(z))).

*Vier Werte* (alle eingesetzten G liegen in P_2: ℓ*, ℓ*², 1):
1. (P′), G = ℓ*: 𝔱(ℓ*²) = v(z)·ℓ*(z) = 0.
2. (Q_0′), G = ℓ*²: 0 − β_z·0 + 𝔫(ℓ*²) = 0, also 𝔫(ℓ*²) = 0.
3. (Q′), G = ℓ*: β_z·v(z)·0 − 𝔱(ℓ*) + 𝔫(ℓ*²) = 0, also 𝔱(ℓ*) = 0.
4. (P′), G = 1: 𝔱(ℓ*) = v(z).
Also v(z) = 0. ∎

Was von w gebraucht wurde, ist nur: v ∈ J und v·P_2 ⊆ J. Das gilt für jedes v ∈ V_0 (4.4). K-37 benutzt weder (G4) noch e noch die Eindeutigkeit von w.

**Benutzt:** K-12, K-22, 4.4, 4.6 (GM), 4.7 (G0) bis (G3), 4.9. **Lean:** allgemein `local_exists_eta`, `local_onSet_mul`, `local_onSet_mul_eq_zero`; 7/34 `local_contradiction` (Annahme `hw : IsW alg w`, benutzt daraus nach dem gelesenen Auszug `hwJ` und `hw2`, also w ∈ J und w·P_2 ⊆ J).

### 4.11 Glied 11: Kern mit vertauschten Quantoren

**Wortlaut für k = 2.** Über keinem Körper gibt es ein Verfahren der Länge 58 für ⟨3,2,12⟩ mit (SC), (SN2), (FE).

**Beweis.** |Ω| = 14 (4.7), wähle z ∈ Ω. Nach (G4′) (4.8: ∀ z ∈ Ω ∃ v ∈ V_0) gibt es v ∈ V_0 mit v(z) ≠ 0. Nach (G21′) (4.10: ∀ v ∈ V_0 ∀ z ∈ Ω) ist v(z) = 0. Widerspruch. ∎ Die Reihenfolge ist zulässig: (G21′) gilt für alle v und z, also auch für das v, das (G4′) zu diesem z liefert. Anders als in `kern` wird kein w vorab gewählt.

**Endsatz für k = 2** (nicht Teil der elf Glieder, zur Vollständigkeit): Mit Glied 1 gibt es über keinem unendlichen Körper ein Verfahren der Länge 58. `le_tensorRank_of_infinite` mit c = 59: Über unendlichem L hat jedes Verfahren der Länge r nach `yang_n3_infinite` 290 ≤ 5r, also r ≥ 58, und r = 58 ist ausgeschlossen. Also **59 = 24·2 + 11 ≤ tensorRank K 3 2 12** für jeden Körper K, wie in `lower_bound_35`.

**Lean:** 7/34 `kern`, `no_algorithm_34`, `lower_bound_35`.

---

## 5. Tabelle aller Zahlen auf dem Weg

| Größe | k = 1 (3×2×7) | k = 2 | allgemein | woher |
|---|---|---|---|---|
| m | 7 | 12 | 5k + 2 | |
| r (Länge, ausgeschlossen) | 34 | 58 | 24k + 10 | |
| Ziel: untere Schranke | 35 | 59 | 24k + 11 | |
| Yang: 24m + 2 = 5r | 170 = 170 | 290 = 290 | 120k + 50 | G-27, Endsatz |
| dim Q = r − 4m | 6 | 10 | 4k + 2 | `finrank_Kbar` |
| rk L | 6 | 10 | 4k + 2 | Restfall |
| rk H | 4 | 6 | 2k + 2 | Restfall |
| dim N | 3 | 6 | 3k | Restfall |
| Δ = 2 rk H − rk L | 2 | 2 | 2 | Restfall |
| dim Ŝ = dim V_0 | 1 | 4 | 3k − 2 | Restfall |
| (G) umgeformt | rk H ≤ rk L − 2 | rk H ≤ rk L − 4 | rk H ≤ rk L − 2k | 3.2 |
| dim J = m | 7 | 12 | 5k + 2 | (T4) |
| dim K′ = r − 3m | 13 | 22 | 9k + 4 | (T3) |
| dim f_0(N) = dim V_0·P_1 | 3 | 6 | 3k | K-21 (c), 4.4 |
| dim V_0·P_2 | 5 oder 6 (= e + 3) | zwischen 8 und 12, nicht festgelegt | zwischen 3k + 2 und 5k + 2 | Lemma B für X = N; nicht gebraucht |
| dim J³ = 3m | 21 | 36 | 15k + 6 | |
| dim J³_0 = 3m − dim K′ | 8 | 14 | 6k + 2 | K-25 (a) |
| dim f_0(N)³ | 9 | 18 | 9k | |
| dim ker δ = dim V_0 | 1 | 4 | 3k − 2 | 4.5 |
| dim δ(f_0(N)³) | 8 | 14 | 6k + 2 | 4.5 |
| 3·dim K′ | 39 | 66 | 27k + 12 | (★) |
| 3·dim J | 21 | 36 | 15k + 6 | (★) |
| (★): 3 dim K′ − 3 dim J + dim f_0(N) | 21 | 36 | 15k + 6 | 4.3 |
| untere Schranke dim K″ ≥ 3m | 21 | 36 | 15k + 6 | K-24 |
| dim K″ | 21 | 36 | 15k + 6 = 3m | 4.3 |
| dim b_0·K′ = r − dim K″ | 13 | 22 | 9k + 4 | 4.3 |
| dim Θ(J³_0) = dim K^Ω | 8 | 14 | 6k + 2 | 4.6, 4.7 |
| \|Y\| | 26 | 44 | 18k + 8 | 4.7 |
| \|Ω\| | 8 | 14 | 6k + 2 | 4.7 |
| Σ_{T_ξ⊆Y} d_ξ = dim K″\|_Y | 13 | 22 | 9k + 4 | 4.7, 4.9 |
| \|T_ξ\| für T_ξ ⊆ Y | 2d_ξ | 2d_ξ | 2d_ξ | 4.7 |
| \|T_ξ\| für T_ξ ⊆ Ω | 1 (G4) | ≤ 4, nicht festgelegt | ≤ 3k − 2 | Anmerkung 6.2 |
| eingesetzte Grade in Glied 10 | P_2 | P_2 | P_2 | 4.10 |

Zur Zeile „(G)“: 2m + rk H ≤ rk L + 2·dim Q mit 2m = 10k + 4 und 2·dim Q = 8k + 4.

Probe der Gleichungen, die den Weg schließen (für jedes k ≥ 1): dim K″ = dim K′ + dim J³_0 (15k + 6 = 9k + 4 + 6k + 2); r = 2·dim K′ + |Ω| (24k + 10 = 18k + 8 + 6k + 2); dim J³_0 = 3·dim f_0(N) − dim V_0 (6k + 2 = 9k − 3k + 2); dim f_0(N) = dim V_0 + 2.

---

## 6. Befunde und Anmerkungen

### 6.1 Befund

Keine Stelle, an der ein Glied für k = 2 nicht folgt, und keine Zahl, die anders herauskommt als in der Liste der elf Glieder (Abschnitt 5 der Einschätzung). Das ist eine Aussage über meine Rechnung, kein Prüfurteil.

### 6.2 Anmerkungen (ohne Lückencharakter)

1. **(★) braucht weniger als gedacht.** Der Beweis in 4.3 benutzt nur (SC), (A) und die Beschreibung f_0(N) = {j ∈ J : a_1j, a_2j ∈ J}; er gilt für jedes skalierte Verfahren jeder Länge. Das passt zu Punkt 1 des Tors (Lean-Satz ohne Restfall).
2. **(G4′) ohne Interpolation.** 4.8 kommt mit (G3), K-25 (c) und J³_0 ⊆ (V_0·P_2)³ aus. K-2 und das Konstantsein von c_i auf Fasern (K-35 Schritt 5) werden für (G4′) nicht gebraucht, nur noch in K-6 (über χ_ξ) für Satz G und die Operatoren.
3. **Alte Wortlaute, die für k = 2 nicht herleitbar sind und nicht gebraucht werden.** (a) G-05 „w ist bis auf einen Faktor eindeutig“: dim V_0 = 4. (b) G-19 / K-35 (G4) „T_{ξ(z)} = {z}“: Mit dem Schluss aus K-35 Schritt 5 bekomme ich nur K^{T_ξ} ⊆ χ_ξ·(𝒜·V_0), also |T_ξ| ≤ dim V_0 = 4 für Fasern in Ω. Weder Glied 10 noch Glied 11 braucht einelementige Fasern. (c) Die Zahl e und die Gestaltsätze K-28 bis K-31: dim V_0·P_2 liegt nur zwischen 8 und 12; (KS′) ersetzt sie.
4. **Annahme `hw : IsW alg w` im Lean-Bestand.** `satzG_G0_G3`, `operators` und `local_contradiction` nehmen ein w mit `IsW` als Annahme. In der Familie hängen (G0) bis (G3) und die Operatoren nicht von w ab; `local_contradiction` braucht von w nur w ∈ J und w·P_2 ⊆ J. Wer die Sätze überträgt, kann die Annahme durch „v ∈ V_0“ ersetzen oder bei Satz G und Operatoren streichen. Das ist eine Beobachtung zum Wortlaut, keine Lücke.
5. **Lemma I** folgt bei k = 2 schon aus Lemma H und Lemma B für Ŝ (Programm: „without I: 1 tuple“). Für den Restfall in Lean genügt also die Kombination, die `restfall` schon benutzt.

---

## 7. Rechenbelege und Verbrauch

- `erkundung/s8-03/restfall.py`: Abzählung des Restfalls, Ausgabe in 3.3. Laufzeit unter 1 Sekunde.
- `erkundung/s8-03/stern_probe.py`: Zufallsprobe zu (★), zur Zählung von δ und zu dim J³_0, über GF(10007), fester Startwert 20261129. Ausgabe in 4.3. Laufzeit etwa 33 Sekunden.
- Kein Rechenblock über eine Minute. Keine Subagenten, kein Fremdmodell, kein Lean-Lauf.
