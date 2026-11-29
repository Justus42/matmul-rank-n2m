# S7-01: Übertragbarkeit der Aussagen G-01 bis G-32 auf ⟨3,2,m⟩ und Länge r

> **Hinweis vorab.** Diese Datei ist eine Erkundung nach Protokoll 0.9, Abschnitt 3, Stufe 7, Frage 1. Sie setzt keinen Status, enthält kein Prüfurteil und beweist nichts. Nichts hier hat einen Status über „behauptet“. Eigene Herleitungen sind ungeprüft. Den Status setzt nur der Orchestrator.

- Auftrag: S7-01, Stufe 7, Runde 1. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-un9ni7`.
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 7 im Wortlaut), `STATUS.md`, `LOG.md`, `lean/prosa/s6_327_bauplan.md` (ganz), `lean/prosa/s5_327_kette.md` (Abschnitte 1 bis 8, Glieder K-1 bis K-37), die Aussagen und Kopfkommentare aller Dateien `lean/YangBounds/K327*.lean`, dazu `YangN3.lean` (Aussage `yang_n3_infinite`), `verfahren/README.md`, `versuche/README.md`, `erkundung/s3-05-uebertragung.md` (Abschnitt 1). Nichts von S7-02 bis S7-04 gelesen. `archiv/` nicht gelesen.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen. Keine Lean-Versuche. Unter `lean/` nichts geändert.
- Zwei Hilfsrechnungen unter `erkundung/s7-01/` (Abschnitt 5), Laufzeit je unter einer Sekunde.

**Kennzeichen** in dieser Datei:

- **[A]** abgelesen aus Bauplan, Kette oder Lean-Wortlaut,
- **[R]** nachgerechnet mit einem Programm aus `erkundung/s7-01/`,
- **[H]** eigene Herleitung, ungeprüft (kurz angegeben, damit sie nachgelesen werden kann),
- **[V]** Vermutung ohne Herleitung.

---

## 1. Antwort auf Frage 1 in Kürze

1. **Einteilung der 32 Aussagen** (Tabelle in Abschnitt 3):
   - **7 gelten nach ihrem Lean-Wortlaut schon für jedes m und r** oder enthalten m und r gar nicht: G-14, G-15, G-16, G-23, G-24, G-25, G-26 [A].
   - **7 gelten mit kleiner Änderung** (Typ `Fin 7`, `Fin 34` allgemein, Zahlen durch Ausdrücke in m und r ersetzt, keine neue Voraussetzung): G-02, G-04, G-06, G-07, G-08, G-27, G-28 [A, H].
   - **7 gelten mit geänderten Zahlen unter einer neuen Voraussetzung**, die bei m = 7, r = 34 aus den Aussagen der letzten Gruppe kommt: G-09, G-17, G-18, G-19, G-20, G-21, G-22 [H]. Die Voraussetzung heißt unten (R1) und (R2) (Abschnitt 2.3).
   - **11 hängen an m = 7 und r = 34**: G-01, G-03, G-05, G-10, G-11, G-12, G-13 (Zahlen des Restfalls und der Gestalt) sowie G-29 bis G-32 (Zusammensetzung zum Endsatz) [A].
2. **Woran genau:** Der Restfall G-01 liefert bei 7/34 dim Q = 6, rk L = 6, dim N = 3, dim Ŝ = 1. Daraus kommen ein einziger Vektor w (G-05) und die Gestaltsätze G-10 bis G-13, die nur über Zahlengleichheiten aufgehen: dim J = 7 = 6 + 1 = 5 + 2, dim K′ = 13 = 10 + 3 = 7 + 6, dim K″ = 21 = 15 + 6 = 9 + 12. Aus ihnen folgt „Satz R“ (G-09, G-11, G-13, G-17). Alles danach (Zählung, Operatoren, lokaler Widerspruch) braucht nur noch (R1) und (R2), nicht die Zahlen.
3. **Zahl der Formen, ohne neue Voraussetzung** [H]: In jedem Verfahren der Länge r für ⟨3,2,m⟩ haben mindestens **6m − r** der Formen α_t Rang 2. Ohne Nullformen heißt das |Y| ≤ 2r − 6m, gleichwertig **Σ_t rk α_t ≥ 6m**. Das folgt aus den allgemeinen Teilen von G-02, G-04 und G-07 und auch unmittelbar aus einer Abflachung des Tensors (Abschnitt 4.1). Bei 7/34 sind das mindestens 8, bei r = 5m mindestens m.
4. **Zahl der Formen unter (FE) und (R1)** [H]: Dann gilt genau **|Y| = 2r − 6m und |Ω| = 6m − r**, also Σ rk α_t = 6m, und rk L = dim Q folgt mit. Für 7/34 ist das 26 und 8 (G-18), für r = 5m ist es **4m und m**. Das ist genau das Profil, das das Protokoll in den drei gespeicherten Verfahren beobachtet. Die Hilfsrechnung zeigt [R]: Die drei gespeicherten Verfahren nach Hopcroft und Kerr erfüllen nach zufälligem Basiswechsel (SN1), (SN2), (FE) **und (R1)**.
5. **Woran der Widerspruch hängt** [H]: Aus (FE), (R1) und (R2) folgt Ω = ∅, also r = 6m. Für r < 6m schließen sich die drei also aus. (R2) verlangt Ŝ ≠ 0. In den gespeicherten Verfahren ist Ŝ = 0 [R]. Dort fehlt also (R2), nicht (R1). Das ist die Stelle, an der ein Verfahren der Länge 5m dem Kern entgeht.
6. **Für welche Familie die Ungleichungen Ŝ ≠ 0 erzwingen** [R, H]: Nur im Gleichheitsfall von Yangs Schranke, m = 5k + 2 und r = 24k + 10 (geprüft für m ≤ 40). Dort bleibt genau ein Restfall: rk L = dim Q = 4k + 2, rk H = 2k + 2, dim N = 3k, Δ = 2, dim Ŝ = 3k − 2. Für k = 1 ist das G-01. Für k ≥ 2 ist dim Ŝ ≥ 4, es gibt also keinen eindeutigen Vektor w mehr, und G-05 und G-10 bis G-13 tragen in ihrer Form nicht. Bei anderen m oder größerem r lassen die Ungleichungen Fälle mit Ŝ = 0 zu.

---

## 2. Allgemeine Zahlen und die Voraussetzungen (R1), (R2)

### 2.1 Was für jedes m und r gilt

Sei V̂ ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SC), also α̂_t(e_00) = 1 für alle t. Bezeichnungen wie in Kette 1.2 und 1.4, mit 34 durch r und 7 durch m ersetzt. Dann gilt [A, aus K-7, K-12, K-14, K-21 (a), K-22, K-24, K-25, K-26 mit allgemeinem m, r gelesen; Lean: `decomp_finrank_Kprime` ist schon allgemein]:

| Größe | allgemein | bei m = 7, r = 34 |
|---|---|---|
| dim J (q_1, …, q_m unabhängig) | m | 7 |
| dim K′ | r − 3m | 13 |
| dim Q = dim K′/J | r − 4m | 6 |
| dim(J + a_1J + a_2J) | m + rk L | 13 (rk L = 6) |
| dim J³_0 | 3m − (m + rk L) = 2m − rk L ≥ 6m − r | 8 |
| dim Θ(J³_0), Θ(J³_0) ∩ K′ | = dim J³_0, ∩ = 0 | 8, 0 |
| K^r = K″ + b_0·K′ | ja | ja |
| dim K″ | ≥ 3m | ≥ 21 |
| ω_ik·J ⊆ K″ | ja | ja |

Zwei Zusätze, beide [H]:

- **Θ lebt auf Ω.** Für j ∈ J³_0 ist Θ(j) = c_1·j_1 + c_2·j_2 (K-25 (c), allgemein), und c_1 = c_2 = 0 auf Y (G-02, allgemein). Also Θ(J³_0) ⊆ K^Ω. Das braucht weder (FE) noch (SN2).
- **W_2 = f_0(Ŝ).** Sei W_2 := {v ∈ K^r : v·P_2 ⊆ J}. Nach K-21 (c), (d) (allgemein) ist f_0(N) = {j ∈ J : a_1j, a_2j ∈ J} und f_0(Ŝ) = {j ∈ f_0(N) : a_1j, a_2j ∈ f_0(N)}. v·P_2 ⊆ J heißt v ∈ J, a_iv ∈ J und a_ia_kv ∈ J, also v ∈ f_0(N) und a_iv ∈ f_0(N), also v ∈ f_0(Ŝ). Umgekehrt ebenso. Also W_2 = f_0(Ŝ) und dim W_2 = dim Ŝ. Bei 7/34 ist W_2 = K·w (K-23 (a)).

### 2.2 Der Restfall für allgemeines m und r

Die Ungleichungen, die der Beweis von G-01 benutzt (K-13 bis K-17), liegen in Lean schon für allgemeines m und r vor (`YangN3Teil3.lemma_B`, `ineq_G`, `lemma_H`, `lemma_I`, `rank_L_le_q`, `finrank_Kbar`; `K327Restfall.restfall_Ssub_add_two_le` mit `{m r}`) [A]. Ihre ganzzahligen Lösungen zählt Rechnung 1 (Abschnitt 5.1) [R]:

- **Gleichheitsfall** m = 5k + 2, r = (24m + 2)/5 = 24k + 10: genau ein Fall, (rk L, rk H, dim N, Δ, dim Ŝ) = (4k + 2, 2k + 2, 3k, 2, 3k − 2), und rk L = dim Q. Programm für m = 7, 12, …, 37; Formel [H] durch dieselbe Rechnung wie in K-19: (G) gibt rk H ≤ rk L − 2k, Lemma I gibt rk L + 2 ≤ 2 rk H, zusammen rk L ≥ 4k + 2 = dim Q.
- **Sonst** mehrere Fälle, rk L = dim Q nicht erzwungen, und Ŝ = 0 ist zugelassen. Beispiele [R]: m = 8, r = 39: 3 Fälle, darunter (7, 5, 3, 3, 0). r = 5m: 6 Fälle bei m = 5, 82 Fälle bei m = 12.
- Unter Yangs Schranke ⌈(24m + 2)/5⌉ bleibt kein Fall (Programm, m = 3 bis 12). Das ist nur eine Kontrolle; `YangN3.yang_n3_infinite` gilt in Lean für jedes m ≥ 2 [A].

### 2.3 Die Voraussetzungen (R1) und (R2)

Für ein Verfahren mit (SC) und (FE):

- **(R1)** K″ ist ein 𝒜-Modul, Θ(J³_0) ⊆ K″, und dim K″ = 3m.
- **(R2)** J³_0 ⊆ (W_2·P_2)³, das heißt, jede Komponente jedes j ∈ J³_0 liegt in W_2·P_2 = f_0(Ŝ)·P_2.

Bei 7/34 sind beide der Inhalt von (GM) in G-17: dim K″ = 21 = 3·7, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (w·P_2)³ [A]. Dort kommen sie aus dem Restfall über G-05, G-10 bis G-13 und G-09. Eine allgemeine Fassung von G-09 [H]: Gilt für jedes j ∈ J³_0 eine Darstellung j_i = Σ_l w_l·(Σ_k ψ^{(l)}_{ik}·a_k) mit w_l ∈ W_2, ψ^{(l)} ∈ P_1 schiefsymmetrisch, und ist dim K″ = dim K′ + dim J³_0, dann gelten (R1) und (R2). Der Beweis von K-27 geht wörtlich durch, weil er von w nur w·P_2 ⊆ J benutzt.

---

## 3. Die 32 Aussagen einzeln

Spalte „Gruppe“: **A** gilt nach dem Lean-Wortlaut für jedes m, r (oder enthält sie nicht); **B** gilt mit kleiner Änderung ohne neue Voraussetzung; **C** gilt mit geänderten Zahlen unter (R1) bzw. (R1) und (R2); **D** hängt an m = 7, r = 34. Spalte „Lean-Typ“: wie die Aussage in `lean/YangBounds/K327*.lean` auf `main` (d2b1757) steht.

| Nr. | Name | Lean-Typ | Gruppe | Woran es hängt, allgemeine Fassung | Kennz. |
|---|---|---|---|---|---|
| G-01 | `restfall` | `BilinearAlgorithm K 3 2 7 34` | D | Die Zahlen dim Q = 6, rk L = 6, rk H = 4, dim N = 3, dim Ŝ = 1 sind die einzige Lösung der Ungleichungen bei 7/34. Hängt an dim Q = r − 4m = 6 und daran, dass die Kette (G), Lemma I genau aufgeht. Allgemein nur im Gleichheitsfall eindeutig, mit (4k+2, 2k+2, 3k, 2, 3k−2) (Abschnitt 2.2) | A, R, H |
| G-02 | `scaled_basics` | 7, 34 im Typ, `Fin 7` in x, y | B | Inhalt ohne Zahl: (SN1) aus (SC), f_i = a_i·ℬ, f_0(emb y) = Σ y_k q_k, Rang 1 oder 2, Rang 1 genau bei c = 0. Hilfslemmata (`cVec_apply`, `emb_eq_sum`) haben schon `{m r}` | A |
| G-03 | `spaces` | 7, 34 | D (teils B) | Allgemein: J = Jspace, q_k unabhängig, dim K′ = r − 3m, f_0(N) und f_0(Ŝ) wie in 2.1. An 7/34: dim K′ = 13, dim f_0(N) = 3, dim f_0(Ŝ) = 1 (aus G-01), und K′ = J + a_1J + a_2J, das gleichwertig zu rk L = dim Q ist. Das gilt im Gleichheitsfall (2.2) und unter (R1) (4.2), sonst nicht erzwungen | A, H |
| G-04 | `brent_groups` | 7, 34, `Fin 3 × Fin 7` | B | `Fin 7` → `Fin m`, „21 Vektoren“ → 3m. (A) bis (D), κ, (C′) folgen nur aus den Brent-Gleichungen und (SC) | A |
| G-05 | `vector_w` | 7, 34 | D | Allgemein bleibt [H]: f_0(Ŝ)·P_2 ⊆ J, f_0(Ŝ)·P_3 ⊆ K′, W_2 = f_0(Ŝ). An 7/34: Existenz und Eindeutigkeit von w brauchen dim Ŝ = 1; f_0(N) = w·P_1 braucht dim N = 3 = dim P_1; e ∈ {2, 3} braucht dim P_2 = 6 und Lemma B für N mit dim N = 3. Im Gleichheitsfall k ≥ 2 ist dim Ŝ = 3k − 2 ≥ 4 und dim f_0(N) = 3k > 3 | A, H |
| G-06 | `decomposition` | 7, 34 | B | K^r = K″ + b_0·K′ und 3m ≤ dim K″ (21 = 34 − 13 = 3·7). Hilfslemmata in `K327Decomp` schon mit `{m r}` | A |
| G-07 | `condition_D'` | 7, 34 | B | dim J³_0 = 8 wird zu dim J³_0 = 2m − rk L ≥ 6m − r. Formel für Θ, Injektivität, Θ(J³_0) ∩ K′ = 0 und dim Θ(J³_0) = dim J³_0 allgemein. Die 8 hängt an rk L = 6 = dim Q | A, H |
| G-08 | `omega_mul_J` | 7, 34 | B | nur der Typ; Beweis aus (C) und a_0 = 1 | A |
| G-09 | `closing_lemma` | 7, 34 | C | 21 = 13 + 8 wird zu dim K′ + dim J³_0. (KS) mit einem w wird zu (KS) mit Vektoren aus W_2 (2.3). Schluss: (R1) und (R2) | A, H |
| G-10 | `shape_e3` | 7, 34 | D | dim J = 7 = 6 + 1, dim K′ = 13 = dim P_3 + dim P_1, dim K″ = 21 = dim P_4 + dim P_2, ein w | A |
| G-11 | `satzR_e3` | 7, 34 | D | aus G-10 und G-14; die Zahlen von G-10 | A |
| G-12 | `shape_e2` | 7, 34 | D | dim J = 7 = 5 + 2, dim K′ = 13 = 7 + 6, dim K″ = 21 = 9 + 12, Kern der Auswertung g_0·P_d, ein w | A |
| G-13 | `satzR_e2` | 7, 34 | D | aus G-12 und G-14; die Zahlen von G-12 | A |
| G-14 | `koszul_deg2` | kein m, r | A | Polynomaussage über jedem Körper | A |
| G-15 | `interpolation` | `{r}` | A | schon allgemein | A |
| G-16 | `fiber_decomposition` | `{r}` | A | schon allgemein | A |
| G-17 | `satzG_GM` | 7, 34 | C | Als Aussage ist (GM) = (R1) + (R2) mit 21 → 3m. Ihr Beweis (über G-05, G-11, G-13) ist an 7/34 gebunden | A, H |
| G-18 | `satzG_G0_G3` | 7, 34 | C | (G0), (G1) allgemein unter (SC), (FE). (G2), (G3) unter (R1): \|Y\| = 2r − 6m, \|Ω\| = 6m − r, \|T_ξ\| = 2d_ξ auf Y, Σ_Y d_ξ = r − 3m, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω, dazu rk L = dim Q (Abschnitt 4.2). Benutzt w nur, um (GM) zu bekommen | A, H |
| G-19 | `satzG_G4` | 7, 34 | C | Benutzt K^Ω = Θ(J³_0) ⊆ 𝒜·w, also (R2) mit dim W_2 = 1. Allgemein unter (R1), (R2) [H]: Jede Faser in Ω hat höchstens dim W_2 Elemente, und W_2 verschwindet auf keiner Faser in Ω ganz. „T_ξ(z) = {z}“ hängt an dim W_2 = 1 | A, H |
| G-20 | `operators` | 7, 34 | C | Unter (R1), mit 13 → r − 3m: K″\|_Y hat Dimension r − 3m = dim K′, τ und ν wie in K-36. Braucht nur (G0), (G2), (GM-Teil R1) und (B), κ | A, H |
| G-21 | `local_contradiction` | 7, 34 | C | Unter (R1) gilt der Schluss für **jeden** Vektor v ∈ W_2 = f_0(Ŝ): v verschwindet auf Ω. Der Lean-Beweis benutzt von w nur w·P_2 ⊆ J und weder dim K′ = 13 noch dim K″\|_Y = 13 (Kopfkommentar von `K327Local.lean`) | A, H |
| G-22 | `kern` | 7, 34 | C | Allgemeines Gerüst [H]: (SC), (FE), (R1), (R2) ⇒ Ω = ∅ ⇒ r = 6m. Für r < 6m also kein solches Verfahren (Abschnitt 4.4) | H |
| G-23 | `scale_props` | `{m r}` | A | schon allgemein | A |
| G-24 | `pair_forms` | kein m, r | A | Aussage über zwei Formen auf K^{3×2} | A |
| G-25 | `lemmaA_with_factor` | `{m r}` | A | schon allgemein | A |
| G-26 | `apoint_change` | `{m r}` | A | schon allgemein | A |
| G-27 | `no_zero_forms` | 7, 34 | B | Beweis: Nullform streichen gibt Länge 33 < 34 (`yang_n3_infinite`). Allgemein gilt es für jedes r, zu dem es keine Länge r − 1 gibt, etwa r = ⌈(24m+2)/5⌉; sonst Nullformen mit `removeZeroAlpha` streichen | A |
| G-28 | `frame` | 7, 34 | B | Ohne Nullformen allgemein: (SC), (SN2), (FE) nach generischem Basiswechsel und Skalierung. Benutzt nur G-23 bis G-27 | A |
| G-29 | `no_algorithm_34` | 7, 34 | D | Zusammensetzung von G-28 und G-22 | A |
| G-30 | `lower_bound_35` | 7 | D | Yangs Schranke (allgemein in Lean) gibt r ≥ 34, G-29 schließt r = 34 aus. Eine Länge über dem Minimum deckt das nicht | A |
| G-31 | `rank_eq_35` | 7 | D | obere Schranke aus `Upper3x2x7`; für allgemeines m liegt die obere Schranke 5m nicht in Lean (nur m = 6, 7) | A |
| G-32 | Lösung `Challenge327` | 7 | D | Aussagen-Datei zu 3×2×7 | A |

Zählung: A 7, B 7, C 7, D 11, zusammen 32.

---

## 4. Was daraus über die Zahl der Formen vom Rang 1 und vom Rang 2 folgt

Y = {t : α_t hat Rang 1}, Ω = {t : α_t hat Rang 2}. Der Rang ändert sich bei Körpererweiterung, Basiswechsel und Skalierung nicht (K-8, K-10, K-12, G-23, G-26) [A]. Die Aussagen gelten also für jedes Verfahren, nicht nur für eines in Normalform.

### 4.1 Ohne neue Voraussetzung: mindestens 6m − r Formen vom Rang 2

**Aussage** [H]: Jedes Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper hat mindestens 6m − r Formen α_t vom Rang 2. Hat es keine Nullform, dann ist gleichwertig |Y| ≤ 2r − 6m und Σ_t rk α_t ≥ 6m.

**Weg 1 (aus den übertragbaren Aussagen).** Nullformen streichen, über einen unendlichen Körper gehen, so dass α_t(e_00) ≠ 0 (G-25), skalieren (G-23). Dann ist Θ(J³_0) ⊆ K^Ω (2.1), Θ ist auf J³_0 injektiv (G-07), und dim J³_0 ≥ 6m − r (2.1). Also |Ω| ≥ 6m − r. Weder (FE) noch (SN2) werden gebraucht.

**Weg 2 (Abflachung, unabhängig von der Kette).** Zerlegt man jedes α_t in rk α_t Produkte x ⊗ y, wird ein Verfahren zu einer Zerlegung des Tensors ⟨3,2,m⟩ als Tensor mit vier Faktoren K³ ⊗ K² ⊗ K^{2×m} ⊗ K^{3×m} in Σ_t rk α_t Summanden vom Rang 1. Fasst man die Faktoren 1 und 3 (Dimension 3·2m) gegen 2 und 4 zusammen, hat ⟨3,2,m⟩ den Rang 6m (die Abbildung e_i ⊗ e_{jl} ↦ e_j ⊗ e_{il} ist injektiv), jeder Summand Rang 1. Also Σ rk α_t ≥ 6m.

Beide Wege geben dieselbe Zahl. Bei 7/34: |Ω| ≥ 8; bei r = 5m: |Ω| ≥ m. Mehr über die Ränge folgt aus den Aussagen der Gruppen A und B allein nicht [H]: Eine obere Schranke für |Ω| braucht die 𝒜-Modul-Eigenschaft von K″.

### 4.2 Unter (FE) und (R1): genau 2r − 6m und 6m − r

**Aussage** [H]: Erfüllt ein skaliertes Verfahren der Länge r für ⟨3,2,m⟩ (FE) und (R1), dann gilt |Y| = 2r − 6m, |Ω| = 6m − r, |T_ξ| = 2·dim χ_ξK″ für jede Faser in Y, Θ(J³_0) = K^Ω, K″ = K′ ⊕ K^Ω, und rk L = dim Q.

**Herleitung**, die Schritte 3 und 4 von K-35 mit allgemeinen Zahlen: K″ ist ein 𝒜-Modul, also K″ = ⊕ M_ξ (G-16). Aus K^r = K″ + b_0·K′ (G-06) folgt |T_ξ| ≤ 2d_ξ, und auf Fasern in Ω ist b_0 nach (FE) konstant, also d_ξ = |T_ξ|. Summe: r − dim K″ = r − 3m ≤ |Y|/2. Andererseits Θ(J³_0) ⊆ K″ ∩ K^Ω = K^Ω, also |Ω| ≥ dim J³_0 = 2m − rk L ≥ 6m − r. Addiert: r = |Y| + |Ω| ≥ (2r − 6m) + (2m − rk L) ≥ r. Also überall Gleichheit, insbesondere rk L = r − 4m = dim Q.

**Mit Spielraum** [H]: Gilt nur „K″ ist ein 𝒜-Modul und Θ(J³_0) ⊆ K″“ mit dim K″ = 3m + δ, dann liegt |Ω| zwischen 6m − r und 6m − r + 2δ.

**Gleichwertig:** Unter (FE) und (R1) ist das Verfahren „randscharf“ in 4.1: Σ rk α_t = 6m. Für 7/34 ist das 26·1 + 8·2 = 42 = 6·7. Für r = 5m ist es 4m·1 + m·2 = 6m. Im Gleichheitsfall m = 5k + 2, r = 24k + 10 gäbe es |Y| = 18k + 8 und |Ω| = 6k + 2, für m = 12 also 44 und 14 (reine Arithmetik aus der Formel; ob (R1) dort gilt, ist Frage 2 und hier nicht untersucht).

### 4.3 Abgleich mit den gespeicherten Verfahren

Rechnung 2 (Abschnitt 5.2) nimmt die drei gespeicherten Verfahren `verfahren/3x2x5-r25-hk71.json`, `3x2x6-r30-hk71.json`, `3x2x7-r35-hk71.json` (vorher mit `pruefer/python/pruefer.py` nachgerechnet: dreimal ANGENOMMEN), macht einen zufälligen Basiswechsel modulo p = 2³¹ − 1, skaliert und berechnet die Größen des Kerns [R]:

| Verfahren | (SN1), (SN2), (FE) | \|Y\|, \|Ω\| | dim Q, rk L, rk H, dim N, dim Ŝ | dim K′, dim K″, 𝒜-Modul | dim J³_0, Θ ⊆ K″, Θ ⊆ K^Ω | Fasern in Ω | dim W_2 |
|---|---|---|---|---|---|---|---|
| 3×2×5, r = 25 | ja, ja, ja | 20, 5 | 5, 5, 4, 1, 0 | 10, 15, ja | 5, ja, ja | 1,1,1,1,1 | 0 |
| 3×2×6, r = 30 | ja, ja, ja | 24, 6 | 6, 6, 6, 0, 0 | 12, 18, ja | 6, ja, ja | 2,2,2 | 0 |
| 3×2×7, r = 35 | ja, ja, ja | 28, 7 | 7, 7, 6, 1, 0 | 14, 21, ja | 7, ja, ja | 1,1,1,1,1,1,1 | 0 |

Gleiche Werte bei drei Zufallszahlen. Lesart [H]: In allen drei gilt (R1) mit dim K″ = 3m, und die Zählung aus 4.2 stimmt (4m und m). (R2) gilt nicht, weil Ŝ = 0 und damit W_2 = 0 ist. Die Beobachtung des Protokolls (4m und m) ist also genau der Fall Σ rk α_t = 6m, und sie ist mit (R1) verträglich. Grenzen: Die Rechnung läuft über einem großen endlichen Körper mit zufälligem (S, T). Sie zeigt das Verhalten einer generischen Normalform nur mit hoher Wahrscheinlichkeit, nicht sicher. Sie zählt nichts für Frage 3 und sucht kein Verfahren.

### 4.4 Wo der Widerspruch herkommt, und was an m = 7 hängt

**Gerüst** [H]: (SC), (FE), (R1) und (R2) zusammen ergeben r = 6m. Begründung: Unter (R1) gelten (G0) bis (G3) mit den Zahlen aus 4.2 (G-18), es gibt τ und ν (G-20), und jeder Vektor aus W_2 verschwindet auf Ω (G-21 allgemein). Nach (R2) ist K^Ω = Θ(J³_0) ⊆ 𝒜·W_2 (Schritt 5 von K-35: c_1, c_2 sind auf Fasern konstant, also Polynome in a_1, a_2 nach G-15). Also verschwindet K^Ω auf Ω, Ω = ∅ und 6m − r = |Ω| = 0. Für r < 6m schließen sich (FE), (R1), (R2) aus. Bei m = 7, r = 34 ist das der Kern G-22 (dort ist W_2 = K·w, und Ω ≠ ∅ kommt aus |Ω| = 8).

**Was davon an m = 7, r = 34 hängt:** nur der Weg vom Restfall zu (R1) und (R2), also G-01, G-03 (Zahlen), G-05, G-10 bis G-13 und die Zusammensetzung G-17. Der übrige Kern (G-18, G-20, G-21, G-22) und der ganze Rahmen (G-23 bis G-28) tragen mit geänderten Zahlen [H].

**Folgerungen für eine Familie** [H, R]:

- (R2) verlangt für r < 6m, dass Ŝ ≠ 0 ist (sonst J³_0 = 0, also rk L = 2m ≤ dim Q, also r ≥ 6m).
- Die Ungleichungen von G-01 erzwingen Ŝ ≠ 0 nur im Gleichheitsfall m = 5k + 2, r = 24k + 10 (Rechnung 1, m ≤ 40). Für r = 5m lassen sie Ŝ = 0 zu, und die gespeicherten Verfahren haben Ŝ = 0.
- Im Gleichheitsfall mit k ≥ 2 ist dim Ŝ = 3k − 2 ≥ 4 und dim N = 3k. Statt eines Vektors w gibt es einen Raum W_2, und die Gestaltsätze G-10 bis G-13 müssten durch eine Aussage über den Modul 𝒜·W_2 ersetzt werden (Dimension von W_2·P_d). Ob (R1) und (R2) dort aus dem Restfall folgen, ist offen [V].

---

## 5. Hilfsrechnungen

Beide Programme liegen unter `erkundung/s7-01/`, Python 3, ohne Abhängigkeiten, nur ganze Zahlen bzw. Arithmetik modulo p. Aufruf aus der Wurzel des Repos.

### 5.1 Rechnung 1: Restfälle für allgemeines m und r

- `erkundung/s7-01/restfaelle_allgemein.py`, SHA-256 `66f5e464737fd3cf96ed7b105f9ac55ef5310f49e8a89e57b70422b22b471e22`.
- Aufruf `python3 erkundung/s7-01/restfaelle_allgemein.py`, Ausgabe wörtlich in `erkundung/s7-01/restfaelle_allgemein-ausgabe.txt`. Laufzeit 0,02 s.
- Bedingungen: genau die im Beweis von G-01 benutzten (Kopfkommentar des Programms). Nicht benutzt: die Bedingungen aus Yangs Abschnitt 4.1 zu ρ (K-20).
- Ausschnitt der Ausgabe:

```
7  34  6  1       True          [(6, 4, 3, 2, 1)]
7  35  7  15      False         [(2, 2, 5, 2, 3), (3, 3, 4, 3, 1), ...]
8  39  7  3       False         [(6, 4, 4, 2, 2), (7, 5, 3, 3, 0), (7, 5, 3, 3, 1)]
12 58  10 1       True          [(10, 6, 6, 2, 4)]
12 60  12 82      False         [(2, 2, 10, 2, 8), (3, 3, 9, 3, 6), ...]
```

  Spalten: m, r, dim Q, Zahl der Fälle, „rk L = dim Q erzwungen“, Fälle als (rk L, rk H, dim N, Δ, dim Ŝ). Die Zeile 7/34 stimmt mit G-01 überein.
- Zusatzlauf (Einzeiler im Bericht, nicht im Repo als Datei): für m = 3 bis 40 bei r = ⌈(24m+2)/5⌉ ist „ein einziger Fall mit rk L = dim Q“ genau bei m = 7, 12, 17, 22, 27, 32, 37, jeweils (4k+2, 2k+2, 3k, 2, 3k−2).

### 5.2 Rechnung 2: Größen des Kerns an den gespeicherten Verfahren

- `erkundung/s7-01/hk_invarianten.py`, Ausgabe für die Zufallszahlen 1, 2, 3 wörtlich in `erkundung/s7-01/hk_invarianten-ausgabe.txt`. Laufzeit 0,2 s je Lauf.
- Schritte: Verfahren lesen, Brent-Gleichungen modulo p prüfen, zufälliges (S, T) wie in K-10, Brent-Gleichungen erneut prüfen, Skalierung wie in K-12, erneut prüfen. Dann (SN1); (SN2) über das Kriterium „für jede Gerade durch zwei verschiedene a-Punkte ist ℬ auf den Indizes außerhalb der Geraden injektiv“ (eigene Umformung von (SN2) für skalierte Verfahren [H]: f_i = a_i·ℬ, also ist Σγ_if_i(x) = 0 genau dann, wenn ℬ(x) auf {t : γ_0 + γ_1a_1(t) + γ_2a_2(t) = 0} getragen ist); (FE) paarweise; danach die Räume J, K′, J + a_1J + a_2J, f_0(N), f_0(Ŝ), W_2, K″, J³_0, Θ(J³_0) durch Gauß-Elimination modulo p.
- `erkundung/s7-01/hk_invarianten.py`, SHA-256 `10bd38b73d6eae20df539935ec9762da10705bcd61056524346cbdfe2038e94c`. Das Programm wurde nach dem ersten Lauf um vier Ausgaben ergänzt (Fasern in Ω, |T_ξ| = 2d_ξ, K′ ∩ K^Ω, K″ = K′ ⊕ K^Ω). Die Ausgabedatei stammt vom ergänzten Stand.

---

## 6. Was nicht untersucht ist

- Frage 2 (m = 12, Länge 58) ist nicht gerechnet. Abschnitt 2.2 nennt nur die Zahlen des Restfalls, die aus den Ungleichungen folgen.
- Die Herleitungen [H] in 2.1, 4.1, 4.2, 4.4 und in den Zeilen der Gruppe C sind nicht in Lean geschrieben und von niemandem gegengelesen.
- Ob (R1) für jedes Verfahren mit (FE) gilt, also auch ohne Restfall, ist offen. Die drei gespeicherten Verfahren erfüllen es (Rechnung 2); das ist eine Beobachtung an drei Beispielen.
- Keine Literatur gelesen (Frage 4), keine Verfahren gesucht oder gezählt (Frage 3).

## 7. Verbrauch

- Subagenten: keine. Fremdmodell-Anfragen: keine.
- Rechenzeit: zusammen unter einer Sekunde auf einem Kern.
- Dauer: aus den Git-Zeitstempeln des Zweigs.
