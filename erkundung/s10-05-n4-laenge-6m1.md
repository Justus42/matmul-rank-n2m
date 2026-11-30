# S10-05: ⟨4,2,m⟩ bei Länge 6m + 1 für m = 4 und m = 5 (Frage 3 der Stufe 10)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Nichts hier hat einen Status über „behauptet“. Die Schritte habe ich in diesem Auftrag von Hand nachgerechnet und, wo angegeben, mit zwei Programmen nachgerechnet. Das ist keine Prüfung nach Abschnitt 5 des Protokolls. Es wurde kein Verfahren gesucht, nichts unter `lean/` geändert, kein Lean gebaut, kein Fremdmodell gefragt.

- Auftrag: S10-05, Stufe 10, Frage 3, eine der beiden unabhängigen Rechnungen. Rolle: Erkundung.
- Grundlage: `main` bei `ce0c348`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` (Abschnitt 3 mit Stufe 10, Abschnitte 4 und 5 überflogen); `STATUS.md` (Kopf) und das Ende von `LOG.md` (Einträge zu Stufe 10); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu ⟨4,2,m⟩, Z_2 oder zur Schranke mit Z_2); `erkundung/gemini-frage/antwort/schritt-5.txt` (ganz), `schritt-6.txt` (Zeilen 280 bis 340), `schritt-7.txt` (ganz), nur um die Definitionen zu finden; `erkundung/s10-01-lemma-ungleichung.md` (ganz); `erkundung/s3-01-restfaelle-425.md` (ganz); `lean/prosa/yang_n4.md` (ganz); `lean/prosa/s8_familie_bauplan.md` Abschnitt 1.3 bis Glied 7; `behauptungen/B-008.md` bis `B-016.md` und `B-034.md` (jeweils der Kopf); `erkundung/s10-01/gegenprobe.py` (Kopf, nur das Einleseformat); `verfahren/4x2x4-r26-s001.json`.
- Nicht gelesen: `erkundung/s3-02-restfaelle-425.md`, `erkundung/s10-02-literatur.md`, `erkundung/s10-03-pruefbericht.md`, `erkundung/astra-erweiterung/`, die Lean-Dateien außer der Definition von `SN2` in `lean/YangBounds/YangN4Haupt.lean` (übrige Lean-Namen unten nur aus `s10-01`, `s3-01` und den Behauptungsdateien übernommen), `archiv/`, `pruefvermerke/`.
- **Offenlegung.** (1) Eine Suche mit `grep` nach „Z_2“ zeigte mir je eine Zeile aus `erkundung/gemini-frage/openrouter/antwort-sol.md` (Zeilen 59, 62, 72: „folgt“ zu Schritt 5 Weg 2 und „δ_1(Z_2) ist wie geschrieben nicht definiert“) und Zeilenanfänge aus `LOG.md` (Zeilen 519, 532). Das sind Urteile eines anderen Modells; ich habe die Datei nicht weiter gelesen und meine Rechnung nicht darauf gestützt. (2) Eingeblendet waren der Index des Projektgedächtnisses und die Einträge `verfahren-datenformat`, `hk-verfahren-a10`, `verfahren-randfaelle-s1-04`; benutzt habe ich daraus nur das Dateiformat der Verfahren. (3) Nichts mit S10-06 im Namen habe ich gesehen.
- Programme: `erkundung/s10-05/restfaelle_n4.py` (Ausgabe `restfaelle_n4-ausgabe.txt`, unter 1 Sekunde) und `erkundung/s10-05/invarianten_n4.py` (Aufruf `python3 erkundung/s10-05/invarianten_n4.py 8 20261130`, Ausgabe `invarianten_n4-ausgabe.txt`, etwa 6 Sekunden). Python 3, nur Standardbibliothek.

**Kennzeichen:** **[H]** in diesem Auftrag von Hand nachgerechnet; **[R]** mit einem der beiden Programme nachgerechnet; **[Ü]** aus einer Datei des Repos übernommen und nicht nachgerechnet; **[V]** vermutet.

---

## 0. Ergebnis in Kürze

1. **Schranke mit Z_2:** Die Definitionen aus `erkundung/gemini-frage/` sind wohldefiniert (Abschnitt 1.4), und dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2 **folgt** Schritt für Schritt (Abschnitt 2.1). Gebraucht werden nur J ⊆ K′ und a_i·J ⊆ K′. Dazu kommt eine zweite, untere Schranke, die ich hier hergeleitet habe: dim K″ ≥ dim K′ + 3m − rk L (Abschnitt 2.2). Zusammen ergeben sie für jedes Verfahren mit (SC) das Fenster
   **dim Q − rk L ≤ δ ≤ 4r − 23m − rk H** (δ = dim K″ − 4m).
   Die Breite des Fensters ist genau der Spielraum in Yangs Ungleichung (1). Dass das Fenster nicht leer ist, ist gleichwertig zu Yangs Ungleichung (2). Neue Restfälle schließt es nicht aus.
2. **Restfälle:** m = 4, Länge 25: **4** Restfälle (ρ; rk L, rk H) = (3;3,6), (3;4,7), (3;5,7), (3;5,8). m = 5, Länge 31: **7** Restfälle (3;3,6), (3;4,7), (3;5,7), (3;5,8), (3;6,8), (3;6,9), (4;6,9). Beide Listen mit zwei Rechenwegen im eigenen Programm; sie stimmen mit `s3-01` und B-008 überein.
3. **(a)** Bei Länge 6m + 1 ist immer dim Z_2 ≥ 2m − 4. „dim Z_2 ≤ 2m − 4“ heißt also dim Z_2 = 2m − 4, gleichwertig rk H = m + 4. Das gilt nur in (3;5,8) für m = 4 und in (3;6,9), (4;6,9) für m = 5; dort ist δ = 0 erzwungen. In (3;5,7) für m = 4 und (3;6,8) für m = 5 ist δ ∈ {0, 1}, nicht entschieden. **In allen übrigen Restfällen ist δ ≥ 1 erzwungen** (m = 4: δ = 2 in (3;3,6), δ = 1 in (3;4,7); m = 5: δ = 3, 2, 1 oder 2, 1 in den Fällen 1 bis 4). Dort ist (a) nicht nur offen, sondern falsch.
4. **(b)** Wo δ = 0 ist, gilt K′ = J·P_1, K″ = J·P_2 = K′ ⊕ Θ(J⁴_0), und (b) ist gleichwertig zu **J·P_3 = J·P_2**. In keinem Restfall kann ich (b) entscheiden. Der Weg aus n = 3 (Glied 5 und 6 des Bauplans: J⁴_0 aus Koszul-Rändern von Vektoren aus D_N) trägt in (3;5,8) für m = 4 und (4;6,9) für m = 5 aus Dimensionsgründen nicht (dim D_N ≤ 1). In (3;6,9) für m = 5 bliebe er nur bei dim D_N = 2 möglich.
5. **(c)** Aus (ρ, rk L, rk H) allein ist (c) in keinem Restfall erzwungen. Hinreichend ist ein ℓ ≠ 0 mit rk F_ℓ < m/2. Für (3;5,8) bei m = 4 liefert die Struktur aus B-013 (Unterfall B: rk F_{γ*} = 1) ein solches ℓ, wenn sich die Generizitätswahl dort auf die (SC)-Form überträgt. Das habe ich nicht nachgerechnet [V].
6. **Gegenprobe m = 4: Befund.** Der Weg führt in **keinem** der vier Restfälle für sich zum Widerspruch. In (3;3,6) und (3;4,7) ist δ ≥ 1 erzwungen. Dann kann die Kette dim V_1(ℓ) ≤ 2e ≤ 4δ + 4η nie einen Widerspruch geben, weil dim V_1(ℓ) ≤ m − 2 = 2 ist (Abschnitt 4.4). In (3;5,7) hängt er an (a), in (3;5,8) an (b). Das Projekt schließt diese Fälle in B-034 mit Satz B und Satz C (Symmetrie) und mit Lemma P, Satz E und Satz F. Für m = 5 sind die Fälle 1 bis 4 aus demselben Grund für den Weg verschlossen.
7. **Rechnung an Verfahren [R]:** 144 Rechnungen an sechs Verfahren für ⟨4,2,m⟩ (m = 2, 4, 5, keines der Länge 6m + 1) und daraus gebauten längeren, exakt über 𝔽_p mit p = 2³¹ − 1: Alle 25 Einzelprüfungen je Zeile halten, kein Verstoß (Abschnitt 7). Das stützt die Rechnungen nur schwach (Grenzen in 7.3).

---

## 1. Definitionen

### 1.1 Verfahren und (SC)

K ist ein Körper, m ≥ 1, r ≥ 0. Ein Verfahren der Länge r für ⟨4,2,m⟩ besteht aus Linearformen α_t auf K^{4×2}, β_t auf K^{2×m} und C_t ∈ K^{4×m} mit AB = Σ_t α_t(A)β_t(B)C_t. Vektoren in K^r werden punktweise multipliziert. Bezeichnungen wie in `erkundung/s10-01-lemma-ungleichung.md` Abschnitt 5.1 mit n = 4:

| Zeichen | Bedeutung |
|---|---|
| (SC) | α_t(e_00) = 1 für alle t |
| a_i, b_i (i = 0, …, 3) | a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}); unter (SC) a_0 = 1 |
| c_i (i = 1, 2, 3) | c_i = b_i − a_i·b_0 |
| ω_ij | a_i·b_j − a_j·b_i = a_i·c_j − a_j·c_i (i, j ≥ 1) |
| p_k, q_k | p_k(t) = β_t(e_{0k}), q_k(t) = β_t(e_{1k}) |
| W, K′ | W(v) = Σ_t v(t)C_t, K′ = ker W, dim K′ = r − 4m |
| J | span{q_1, …, q_m}, dim J = m, J ⊆ K′, a_i·J ⊆ K′ |
| Q | K′/J, q := dim Q = r − 5m |
| F_i (i = 1, 2, 3) | F_i : J → Q, j ↦ [a_i·j]; für γ ∈ K³: ℓ_γ := Σ γ_i a_i, F_γ := Σ γ_i F_i, j ↦ [ℓ_γ·j] |
| L | L : J³ → Q, (j_1, j_2, j_3) ↦ [Σ a_i j_i] |
| H | H : J³ → Q³, (h_12, h_13, h_23) ↦ ([a_2h_12 + a_3h_13], [−a_1h_12 + a_3h_23], [−a_1h_13 − a_2h_23]) |
| ρ | max_γ rk F_γ |
| **Z_2** | {(h_12, h_13, h_23) ∈ J³ : a_2h_12 + a_3h_13 ∈ J, −a_1h_12 + a_3h_23 ∈ J, −a_1h_13 − a_2h_23 ∈ J} = ker H |
| **K″** | K′ + a_1K′ + a_2K′ + a_3K′; δ := dim K″ − 4m |
| σ | σ : K′⁴ → K″, (x_0, …, x_3) ↦ x_0 + Σ a_i x_i (surjektiv nach Definition von K″) |
| δ_1 | δ_1 : J⁶ → K′⁴, (h_01, h_02, h_03, h_12, h_13, h_23) ↦ (a_1h_01 + a_2h_02 + a_3h_03, −h_01 + a_2h_12 + a_3h_13, −h_02 − a_1h_12 + a_3h_23, −h_03 − a_1h_13 − a_2h_23) |
| J⁴_0, Θ | J⁴_0 = {(j_0, …, j_3) ∈ J⁴ : j_0 + Σ a_i j_i = 0}; Θ(j) = Σ_{i=0}^{3} b_i j_i |
| P_d, X·P_d | P_d: Polynome in a_1, a_2, a_3 vom Grad ≤ d; X·P_d = Summe der Räume μ·X über alle Monome μ vom Grad ≤ d |
| M, η | M = 𝒜·K′ = K′·P_∞; η = dim M − dim K″ |
| D_N | {g ∈ J : a_i g ∈ J für i = 1, 2, 3} |
| D_ℓ, V_1(ℓ) | D_ℓ = J ∩ ℓ^{-1}J = ker F_ℓ; V_1(ℓ) = {v ∈ J : ℓv ∈ J, ℓ²v ∈ J} = D_ℓ ∩ ℓ^{-1}D_ℓ |
| Y, e | Y = {t : rk α_t = 1}; e = Σ_t rk α_t − 8m = 2·dim K′ − |Y| |
| (FE), (SN2) | (FE) wie in `s10-01` Abschnitt 1.2 und 5.1; (SN2) ist Yangs (N2), in `lean/YangBounds/YangN4Haupt.lean` als `SN2` erklärt (für v ≠ 0 sind f_0(v), …, f_3(v) linear unabhängig) |

Grundtatsachen G1 bis G7 aus `s10-01` Abschnitt 1.4 gelten mit n = 4 (dort Abschnitt 5.3) [Ü, die für diesen Auftrag gebrauchten Teile G3 (i) bis (v) und G4 habe ich für n = 4 von Hand nachgerechnet, H].

### 1.2 Anschluss an Yangs Normalform

Yangs Größen (`lean/prosa/yang_n4.md` Abschnitt 4) sind für eine Zerlegung mit (N1) erklärt. Skaliert man α_t durch α_t(e_00) und C_t mit demselben Faktor, entsteht (SC). Dabei wird ker W und Yangs J = f_0(U) mit derselben invertierbaren Diagonalmatrix abgebildet, alle Dimensionen bleiben. Unter (SC) ist f_0 auf U die Abbildung „Zeile 1 = y ↦ Σ y_k q_k“, f_i = a_i·f_0, also Yangs J = span{q_k}, Yangs F_i (über U ≅ J) das F_i oben, Yangs L das L oben. Yangs H ist die schiefe Erweiterung von L mit d = 3: H(c)_i = L(c_{i,:}). Mit c_12, c_13, c_23 als freien Einträgen ist das
H(c)_1 = L(0, c_12, c_13) = [a_2c_12 + a_3c_13], H(c)_2 = L(−c_12, 0, c_23) = [−a_1c_12 + a_3c_23], H(c)_3 = L(−c_13, −c_23, 0) = [−a_1c_13 − a_2c_23].
Das ist H aus 1.1 [H]. Also **Z_2 = ker H und dim Z_2 = 3m − rk H** [H, R: in allen 144 Zeilen stimmen rk L, rk H, ρ in Yangs unskalierter Form und in der (SC)-Form überein, und dim Z_2 = 3m − rk H].

Die Restfälle in Abschnitt 3 setzen K algebraisch abgeschlossen und (N1), (N2) voraus; Dimensionen ändern sich bei Körpererweiterung nicht. Für die Ungleichung (B_4) braucht man zusätzlich (FE). Eine Normalform mit (SC), (SN2) und (FE) zugleich liefert für n = 3 der Lean-Satz `frame` [Ü, nach `s8_familie_bauplan.md`, Glied 1]. Für n = 4 gibt es diese Aussage nicht; ich nehme an, dass dasselbe Polynomargument trägt [V].

### 1.3 Länge 6m + 1

dim K′ = 2m + 1, q = dim Q = m + 1, dim J = m. m = 4: dim K′ = 9, q = 5. m = 5: dim K′ = 11, q = 6.

### 1.4 Sind die Definitionen in `erkundung/gemini-frage/` wohldefiniert?

- σ und δ_1 (schritt-5.txt, Weg 2): wohldefiniert. δ_1 hat Werte in K′⁴, weil J ⊆ K′ und a_i·J ⊆ K′ (G3 (iii)) [H].
- Z_2: wohldefiniert, ein Unterraum von J³ [H].
- H_4 in schritt-7.txt: stimmt mit H aus 1.1 überein [H].
- „δ_1(Z_2) ⊆ J⁴_0“ (schritt-5.txt, letztes Lemma): **nicht wohldefiniert**, weil Z_2 ⊆ J³ ist und δ_1 auf J⁶ erklärt ist. Gemeint sein kann δ_1 auf {h ∈ J⁶ : δ_1(h) ∈ J⁴}; dieses Bild liegt in J⁴_0 (σ∘δ_1 = 0). Für diesen Auftrag wird das nicht gebraucht.
- „f_0(N)³ ⊊ Z_2“ (schritt-5.txt): D_N³ ⊆ Z_2 gilt (alle drei Bedingungen sind dann erfüllt) [H]; dass die Inklusion „im Allgemeinen“ echt ist, habe ich nicht geprüft.
- Das „Lemma“ in schritt-5.txt mit r_4(m) und m_0 hat offene Platzhalter und ist so keine Aussage. Für diesen Auftrag ist r = 6m + 1 fest, dann ist dort 26m − 4r = 2m − 4 [H].

---

## 2. Die Schranke mit Z_2 und das Fenster für δ

### 2.1 Schranke mit Z_2: dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2

Voraussetzung: J ⊆ K′ Unterräume von K^r, a_1, a_2, a_3 ∈ K^r, a_i·J ⊆ K′. Kein (SC), (SN2) oder (FE) nötig; K″ und σ wie in 1.1.

**S1.** σ : K′⁴ → K″ ist linear und surjektiv, also dim K″ = 4·dim K′ − dim ker σ. *Folgt aus:* Definition von K″, Rangsatz [H].

**S2.** δ_1 bildet J⁶ in K′⁴ ab. *Folgt aus:* J ⊆ K′, a_i·J ⊆ K′ [H].

**S3.** σ∘δ_1 = 0. *Rechnung [H]:* x_0 + a_1x_1 + a_2x_2 + a_3x_3 =
(a_1h_01 + a_2h_02 + a_3h_03) + a_1(−h_01 + a_2h_12 + a_3h_13) + a_2(−h_02 − a_1h_12 + a_3h_23) + a_3(−h_03 − a_1h_13 − a_2h_23).
Die h_0i-Glieder heben sich paarweise auf, ebenso a_1a_2h_12, a_1a_3h_13, a_2a_3h_23. Ergebnis 0. [R: auf jeder Basis von J⁶ in allen 144 Zeilen.]

**S4.** δ_1(J⁶) ⊆ ker σ, also dim ker σ ≥ dim δ_1(J⁶). *Folgt aus:* S3 [H].

**S5.** ker(δ_1 auf J⁶) ≅ Z_2, also dim δ_1(J⁶) = 6·dim J − dim Z_2. *Rechnung [H]:* δ_1(h) = 0 heißt in den Komponenten 2 bis 4: h_01 = a_2h_12 + a_3h_13, h_02 = −a_1h_12 + a_3h_23, h_03 = −a_1h_13 − a_2h_23. Die erste Komponente ist dann a_1a_2h_12 + a_1a_3h_13 − a_2a_1h_12 + a_2a_3h_23 − a_3a_1h_13 − a_3a_2h_23 = 0 von selbst. Weil h_0i ∈ J verlangt ist, liegt (h_12, h_13, h_23) genau dann in der Projektion des Kerns, wenn die drei Ausdrücke in J liegen, das ist Z_2. Die h_0i sind durch (h_12, h_13, h_23) festgelegt, also ist die Projektion injektiv. [R: 6m − rk δ_1 = dim Z_2 in allen Zeilen.]

**S6.** Einsetzen: dim K″ = 4·dim K′ − dim ker σ ≤ 4·dim K′ − 6·dim J + dim Z_2. *Folgt aus:* S1, S4, S5 [H].

**Befund 2.1:** Die Schranke folgt; ich habe keinen Schritt gefunden, der nicht folgt. Für ein Verfahren mit (SC) ist dim J = m und dim Z_2 = 3m − rk H (1.2), also
 **dim K″ ≤ 4·dim K′ − 3m − rk H = 4r − 19m − rk H**, d. h. **δ ≤ 4r − 23m − rk H.** [R: in allen Zeilen.]

### 2.2 Untere Schranke über Θ: dim K″ ≥ dim K′ + 3m − rk L

Voraussetzung: Verfahren mit (SC). Diese Schranke steht nicht in den Texten der Fremdmodelle; ich brauche sie für (a).

**T1.** dim J⁴_0 = 3m − rk L. *Rechnung [H]:* (j_1, j_2, j_3) ↦ [Σ a_i j_i] ist L; (j_0, …, j_3) ∈ J⁴_0 genau dann, wenn (j_1, j_2, j_3) ∈ ker L und j_0 = −Σ a_i j_i. [R]

**T2.** Für j ∈ J⁴_0 ist Θ(j) = Σ_{i≥1} c_i j_i. *Rechnung [H]:* Σ b_i j_i = b_0j_0 + Σ_{i≥1}(c_i + a_ib_0)j_i = b_0(j_0 + Σ a_i j_i) + Σ c_i j_i. [R]

**T3.** Θ ist auf J⁴_0 injektiv und Θ(J⁴_0) ∩ K′ = 0. *Folgt aus:* G3 (v) für n = 4 (die Klassen der b_i q_k in K^r/K′ sind linear unabhängig, Brent mit W(b_i q_k) = e_{ik}) [H]. [R]

**T4.** c_i·J ⊆ K″ für i = 1, 2, 3, also Θ(J⁴_0) ⊆ K″. *Rechnung [H]:* Für j ∈ J ist κ(j) = π(j) − b_0 j ∈ K′ und a_iπ(j) − b_i j ∈ K′ (Brent-Gruppe (C) und G4); a_iπ(j) − b_i j = a_iκ(j) − c_i j, also c_i j ∈ a_i K′ + K′ ⊆ K″ (das ist (C′)). [R]

**T5.** dim K″ ≥ dim K′ + dim Θ(J⁴_0) = (r − 4m) + 3m − rk L, d. h. **δ ≥ q − rk L.** *Folgt aus:* T1 bis T4 [H]. [R: in allen Zeilen.]

Weil rk L ≤ q, ist q − rk L ≥ 0. T5 enthält also die Schranke dim K″ ≥ 4m aus K^r = K″ + b_0K′ (B1 in `s10-01`).

### 2.3 Das Fenster und Yangs Ungleichung

Aus 2.1 und 2.2: **q − rk L ≤ δ ≤ 4r − 23m − rk H.** [H, R]

- Breite: (4r − 23m − rk H) − (r − 5m − rk L) = rk L + 3q − 3m − rk H. Das ist der Spielraum in Yangs Ungleichung (1), 3m + rk H ≤ rk L + 3q [H].
- Das Fenster ist genau dann nicht leer, wenn rk H − rk L ≤ 3(r − 6m), Yangs Ungleichung (2) [H]. Schranke mit Z_2 und Θ-Schranke zusammen beweisen also Yangs (2) noch einmal, über einen anderen Weg als Lemma 10. Sie liefern aber keine neue Bedingung an (ρ, rk L, rk H) und streichen keinen Restfall.

Bei r = 6m + 1: **m + 1 − rk L ≤ δ ≤ m + 4 − rk H.**

### 2.4 Was (a) bedeutet

Bei r = 6m + 1 gibt 2.1: 4m ≤ dim K″ ≤ 2m + 4 + dim Z_2, also **immer dim Z_2 ≥ 2m − 4**. „dim Z_2 ≤ 2m − 4“ heißt also dim Z_2 = 2m − 4, gleichwertig rk H = m + 4. Dann ist δ = 0. Umgekehrt folgt aus δ = 0 nicht dim Z_2 = 2m − 4 (die Schranke kann locker sein). Nach Yangs (2) ist rk H ≤ rk L + 3 ≤ q + 3 = m + 4, also verlangt rk H = m + 4 auch rk L = q [H].

---

## 3. Restfälle

### 3.1 Herleitung

Ein Restfall ist ein Tripel (ρ; rk L, rk H), das alle Ungleichungen aus Yangs Beweis für n = 4 erfüllt (Fundstellen in `lean/prosa/yang_n4.md`; Lean-Namen nach `erkundung/s3-01-restfaelle-425.md` Abschnitt 2 [Ü]). d = 3, q = r − 5m:

| Nr. | Bedingung | Quelle |
|---|---|---|
| (Q) | rk L ≤ q | Lemma 4.1 (iii) |
| (1) | 3m + rk H ≤ rk L + 3q | Lemma 10 |
| (13) | 2·rk H ≥ 3ρ + rk L | Lemma 13 |
| (11) | 2·rk H ≥ 2·rk L | Lemma 11 |
| (14) | ρ ≥ 3 (m ≥ 3) | Lemma 14 |
| (8′) | rk L ≥ 3 | Lemma 8′ |
| (15a) | rk L ≤ 3ρ | Lemma 15 (a) |
| (15b) | rk L = 3ρ ⇒ ρ = m und rk L = 3m | Lemma 15 (b), K algebraisch abgeschlossen |
| (box) | 0 ≤ ρ ≤ m, 0 ≤ rk H ≤ min(3m, 3q) | Dimensionen |

Von Hand [H], r = 6m + 1, q = m + 1: (1) gibt rk H ≤ rk L + 3. Mit (13): 2 rk L + 6 ≥ 3ρ + rk L, also rk L ≥ 3ρ − 6. (14) gibt ρ ≥ 3.

- **m = 4, q = 5:** rk L ≤ 5 und rk L ≥ 3ρ − 6 geben ρ ≤ 3, also ρ = 3, rk L ∈ {3, 4, 5}, ⌈(9 + rk L)/2⌉ ≤ rk H ≤ rk L + 3. (15b) greift nie (rk L = 9 > 5). Ergebnis (3;3,6), (3;4,7), (3;5,7), (3;5,8).
- **m = 5, q = 6:** ρ ≤ 4. ρ = 4: rk L ≥ 6, also rk L = 6, rk H ≥ ⌈18/2⌉ = 9 und ≤ 9. ρ = 3: rk L ∈ {3, …, 6}, ⌈(9 + rk L)/2⌉ ≤ rk H ≤ rk L + 3. Ergebnis sieben Tripel.

Programm [R]: `restfaelle_n4.py` zählt einmal durch volle Aufzählung und einmal über die von Hand gelösten Intervalle für rk H und bricht bei Abweichung ab. Selbsttest: Bei r = 6m ist die Liste für m = 1, …, 12 leer (Yangs Satz 2 für n = 4). Die Zusatzbedingungen ρ ≤ rk L und rk H ≤ 3 rk L ändern keine der beiden Listen.

### 3.2 Liste mit den Größen aus Abschnitt 2

s_max und „N ≠ 0 erzwungen“ wie in `s3-01` (Lemma 13′, B-009) [Ü, im Programm nachgerechnet]. dim D_N = dim N ≤ m − ρ, weil N im Kern jedes F_γ liegt [H].

**m = 4, r = 25** (dim K′ = 9, q = 5, 2m − 4 = 4):

| Nr. | ρ | rk L | rk H | dim Z_2 | Spielraum (1) | δ erzwungen | s_max | N ≠ 0 erzwungen | dim D_N ≤ |
|---|---|---|---|---|---|---|---|---|---|
| 4-1 | 3 | 3 | 6 | 6 | 0 | **δ = 2** | 0 | ja | 1 |
| 4-2 | 3 | 4 | 7 | 5 | 0 | **δ = 1** | 0 | ja | 1 |
| 4-3 | 3 | 5 | 7 | 5 | 1 | δ ∈ {0, 1} | 0 | ja | 1 |
| 4-4 | 3 | 5 | 8 | 4 | 0 | **δ = 0** | 1 | nein | 1 |

**m = 5, r = 31** (dim K′ = 11, q = 6, 2m − 4 = 6):

| Nr. | ρ | rk L | rk H | dim Z_2 | Spielraum (1) | δ erzwungen | s_max | N ≠ 0 erzwungen | dim D_N ≤ |
|---|---|---|---|---|---|---|---|---|---|
| 5-1 | 3 | 3 | 6 | 9 | 0 | **δ = 3** | 0 | ja | 2 |
| 5-2 | 3 | 4 | 7 | 8 | 0 | **δ = 2** | 0 | ja | 2 |
| 5-3 | 3 | 5 | 7 | 8 | 1 | δ ∈ {1, 2} | 0 | ja | 2 |
| 5-4 | 3 | 5 | 8 | 7 | 0 | **δ = 1** | 1 | nein | 2 |
| 5-5 | 3 | 6 | 8 | 7 | 1 | δ ∈ {0, 1} | 0 | ja | 2 |
| 5-6 | 3 | 6 | 9 | 6 | 0 | **δ = 0** | 1 | nein | 2 |
| 5-7 | 4 | 6 | 9 | 6 | 0 | **δ = 0** | 0 | ja (dim N ≥ 1) | 1, also dim D_N = 1 |

„δ erzwungen“ ist das Fenster aus 2.3 [H, R].

---

## 4. Werkzeuge für (b) und (c)

### 4.1 Lage bei δ = 0

Sei r = 6m + 1, (SC), und δ = 0. Dann [H]:

1. rk L = q = m + 1 (aus δ ≥ q − rk L, 2.2).
2. K′ = J·P_1: J + Σ a_i J ⊆ K′ und hat Dimension m + rk L = 2m + 1 = dim K′.
3. K″ = K′ + Σ a_i K′ = J·P_2.
4. K″ = K′ ⊕ Θ(J⁴_0): Inklusion nach T3, T4; Dimensionen (2m + 1) + (3m − m − 1) = 4m.
5. K^r = K″ ⊕ b_0K′ (dim 4m + (2m + 1) = r, B1).
6. M = 𝒜·K′ = 𝒜·J, also **η = 0 ⟺ K″ abgeschlossen unter a_1, a_2, a_3 ⟺ J·P_3 = J·P_2.**

[R: an den Verfahren mit rk L = q gilt K′ = J·P_1 und K″ = J·P_2, Zeilen mit „q“ = „rkL“.]

### 4.2 Hinreichende Bedingung für (b) (Weg wie bei n = 3)

Für h ∈ J⁶ gilt Θ(δ_1(h)) = −Σ_i c_i h_0i − Σ_{i<j} ω_ij h_ij [H, ausmultipliziert wie 0-e (ii) im Bauplan]. Für g ∈ J liegen c_i g und ω_ij g in K″ [H]: c_i g ∈ K″ ist T4. Für ω_ij schreibe c_j g = a_jκ(g) + k_j mit k_j ∈ K′ (T4); dann ist ω_ij g = a_i c_j g − a_j c_i g = a_ia_jκ(g) + a_ik_j − a_ja_iκ(g) − a_jk_i = a_ik_j − a_jk_i ∈ K″. Gilt also **J⁴_0 ⊆ δ_1(D_N⁶)**, dann ist a_l·Θ(J⁴_0) ⊆ K″ (a_l h ∈ J für h ∈ D_N) und mit 4.1 (4) a_l K″ ⊆ K″, also η = 0. Das ist das Gegenstück zu Glied 5 und 6 in `lean/prosa/s8_familie_bauplan.md`.

Notwendig dafür ist 6·dim D_N ≥ dim J⁴_0 = 2m − 1, also dim D_N ≥ 2 für m = 4 und m = 5. Mit dim D_N ≤ m − ρ (3.2):

- 4-4 (m = 4, ρ = 3): dim D_N ≤ 1. **Der Weg aus n = 3 trägt nicht.**
- 5-7 (ρ = 4): dim D_N = 1. **Trägt nicht.**
- 5-6 (ρ = 3): nur bei dim D_N = 2 und dim δ_1(D_N⁶) ≥ 9 möglich. Nicht entschieden.
- 4-3, 5-5 (falls δ = 0): dim D_N ≤ 1 bzw. ≤ 2; wie 4-4 bzw. 5-6.

Das heißt nur: dieser Weg zu (b) ist zu; ob K″ abgeschlossen ist, bleibt offen.

### 4.3 Schranken für V_1(ℓ)

Für ℓ = ℓ_γ, γ ≠ 0 [H]:

1. dim D_ℓ = m − rk F_ℓ.
2. **dim V_1(ℓ) ≥ 2·dim D_ℓ − m ≥ m − 2·rk F_ℓ.** V_1(ℓ) ist das Urbild von D_ℓ unter ℓ· : D_ℓ → J, und D_ℓ hat in J die Kodimension m − dim D_ℓ. Keine Voraussetzung außer (SC). [R: in allen Zeilen für ℓ = a_1, a_2, a_3 und drei zufällige ℓ.]
3. Mit (SN2) und K algebraisch abgeschlossen: rk F_ℓ ≥ 1 und **dim V_1(ℓ) ≤ max(0, m − 2).** Ist ℓ·X ⊆ X für einen Unterraum X ≠ 0, so hat ℓ· auf X einen Eigenvektor v, ℓv = λv, und das widerspricht Yangs Folgerung 7 mit dem Koeffizientenvektor (−λ, γ) ≠ 0. Mit X = J folgt D_ℓ ≠ J, also dim D_ℓ ≤ m − 1. Mit X = D_ℓ (falls ≠ 0) folgt V_1(ℓ) ≠ D_ℓ, also dim V_1(ℓ) ≤ dim D_ℓ − 1.
4. Folgerung: **(c) gilt, wenn ein ℓ ≠ 0 mit rk F_ℓ < m/2 existiert**, d. h. rk F_ℓ ≤ 1 bei m = 4, rk F_ℓ ≤ 2 bei m = 5. Für ℓ mit rk F_ℓ = ρ = m − 1 (m = 4, ρ = 3) ist dim D_ℓ = 1 und nach 3. V_1(ℓ) = 0.

### 4.4 Wann der Weg überhaupt einen Widerspruch geben kann

Der Weg ist: (A_4) in der Fassung mit ℓ (`s10-01` A-Z2 und Abschnitt 5) gibt dim V_1(ℓ) ≤ 2e; (B_4) gibt mit (FE) e ≤ 2δ + 2η. Also

 **dim V_1(ℓ) ≤ 4δ + 4η.**

Nach 4.3 (3) ist dim V_1(ℓ) ≤ m − 2. Ein Widerspruch entsteht nur, wenn 4δ + 4η < dim V_1(ℓ) ≤ m − 2 [H]:

- m = 4: nur bei δ = η = 0 und V_1(ℓ) ≠ 0.
- m = 5: 4δ + 4η < 3, also nur bei δ = η = 0 und V_1(ℓ) ≠ 0.

**In jedem Restfall mit erzwungenem δ ≥ 1 kann diese Kette also keinen Widerspruch liefern, gleich wie (b) und (c) ausgehen.**

---

## 5. Antworten je Restfall

Abkürzungen: „erzwungen“ = folgt aus (ρ, rk L, rk H) und Abschnitt 2 bis 4; „offen“ = von mir weder gezeigt noch widerlegt.

### 5.1 m = 4, Länge 25

| Nr. | (a) dim Z_2 ≤ 4, dim K″ = 16? | (b) K″ abgeschlossen? | (c) v, ℓ mit ℓv, ℓ²v ∈ J? |
|---|---|---|---|
| 4-1 (3;3,6) | **nein**: dim Z_2 = 6, δ = 2 erzwungen | offen, für den Weg ohne Belang | offen, für den Weg ohne Belang |
| 4-2 (3;4,7) | **nein**: dim Z_2 = 5, δ = 1 erzwungen | offen, ohne Belang | offen, ohne Belang |
| 4-3 (3;5,7) | **nicht erzwungen**: dim Z_2 = 5, δ ∈ {0, 1} | bei δ = 0: gleichwertig J·P_3 = J·P_2, offen; Weg aus 4.2 zu | offen; hinreichend rk F_ℓ ≤ 1 für ein ℓ |
| 4-4 (3;5,8) | **ja**: dim Z_2 = 4 = 2m − 4, δ = 0, rk L = q = 5 | gleichwertig J·P_3 = J·P_2; **offen**; Weg aus 4.2 zu (dim D_N ≤ 1 < 2) | aus den Invarianten nicht erzwungen. Mit B-013, Unterfall B (rk F_{γ*} = 1 [Ü]): dim D_{ℓ*} = 3, dim V_1(ℓ*) ≥ 2, also **ja** [V, Übertragung der Generizitätswahl nicht nachgerechnet] |

Begründungen: (a) aus 2.3 und 2.4; (b) aus 4.1 und 4.2; (c) aus 4.3.

### 5.2 m = 5, Länge 31

| Nr. | (a) dim Z_2 ≤ 6, dim K″ = 20? | (b) | (c) |
|---|---|---|---|
| 5-1 (3;3,6) | **nein**: dim Z_2 = 9, δ = 3 | ohne Belang | ohne Belang |
| 5-2 (3;4,7) | **nein**: dim Z_2 = 8, δ = 2 | ohne Belang | ohne Belang |
| 5-3 (3;5,7) | **nein**: dim Z_2 = 8, δ ∈ {1, 2} | ohne Belang | ohne Belang |
| 5-4 (3;5,8) | **nein**: dim Z_2 = 7, δ = 1 | ohne Belang | ohne Belang |
| 5-5 (3;6,8) | **nicht erzwungen**: dim Z_2 = 7, δ ∈ {0, 1} | bei δ = 0 gleichwertig J·P_3 = J·P_2, offen; Weg aus 4.2 nur bei dim D_N = 2 | offen; hinreichend rk F_ℓ ≤ 2 für ein ℓ |
| 5-6 (3;6,9) | **ja**: dim Z_2 = 6, δ = 0 | gleichwertig J·P_3 = J·P_2, **offen**; Weg aus 4.2 nur bei dim D_N = 2 und dim δ_1(D_N⁶) ≥ 9 | offen; für allgemeines ℓ ist rk F_ℓ = 3, dim D_ℓ = 2, 2 + 2 < 5, also nicht erzwungen; hinreichend rk F_ℓ ≤ 2 für ein ℓ |
| 5-7 (4;6,9) | **ja**: dim Z_2 = 6, δ = 0 | gleichwertig J·P_3 = J·P_2, **offen**; Weg aus 4.2 zu (dim D_N = 1) | offen; für allgemeines ℓ ist D_ℓ = D_N (dim 1) und V_1(ℓ) = 0 (4.3 (3)); nötig ist ein besonderes ℓ |

„Ohne Belang“: In diesen Fällen ist δ ≥ 1 erzwungen, und nach 4.4 gibt der Weg dort keinen Widerspruch, wie (b) und (c) auch ausgehen. Die Fragen selbst habe ich dort nicht untersucht.

---

## 6. Gegenprobe für m = 4

Nach B-034 gibt es kein Verfahren der Länge 25 für ⟨4,2,4⟩ [Ü]. Jeder Restfall ist also leer. Die Frage ist, ob der Weg dort aus eigener Kraft zum Widerspruch kommt.

| Restfall | Widerspruch über den Weg? | wo er hängt | womit B-034 den Fall schließt [Ü, nach den Behauptungsdateien] |
|---|---|---|---|
| (3;3,6) | **nein** | an (a): δ = 2 erzwungen; nach 4.4 ist kein Widerspruch aus (A_4), (B_4) möglich | Satz B (Symmetrie im Fall (3,6)), dann Satz C (keine symmetrische Zerlegung) |
| (3;4,7) | **nein** | an (a): δ = 1 erzwungen; wie oben | Satz B (Lemma 13′, Lemma V, Lemma S) |
| (3;5,7) | **nein** | an (a): δ ∈ {0, 1} offen; bei δ = 1 wie oben, bei δ = 0 zusätzlich (b) und (c) offen | Satz B |
| (3;5,8) | **nein**, nur bedingt | an (b): η = 0 (J·P_3 = J·P_2) ist offen. (a) gilt. (c) gilt, wenn sich B-013 überträgt | Satz C, Lemma P, Satz E, Satz F (mit Transponierter) |

**Befund:** Der Weg „(a) δ = 0, (b) η = 0, (c) V_1(ℓ) ≠ 0, dann Widerspruch mit (A_4) und (B_4)“ führt bei m = 4 in keinem Restfall allein zum Widerspruch. In zwei Restfällen ist er nachweislich verschlossen (δ ≥ 1 erzwungen). Im Fall (3;5,8) reduziert er sich auf die eine offene Aussage J·P_3 = J·P_2. Dort gilt bedingt auch: Mit B-013 (Unterfall B, also V_1(ℓ*) ≠ 0), (A_4) und (B_4) folgt e ≥ 1 und η ≥ 1. Weil der Fall leer ist, ist das kein Widerspruch zu irgendetwas, zeigt aber: Ein Beweis von (b) wäre dort schon der ganze Ausschluss, kein leichterer Zwischenschritt.

Für m = 5 sind die Fälle 5-1 bis 5-4 aus demselben Grund für den Weg verschlossen. Ein Angriff über diesen Weg brauchte für sie ein anderes Werkzeug, so wie Satz B und Satz C bei m = 4. Für 5-5 bis 5-7 bliebe der Weg möglich, braucht aber (b), und dafür gibt es keinen Beweisansatz außer 4.2, der in 5-7 nicht trägt.

---

## 7. Rechnung an Verfahren

### 7.1 Vorgehen

`invarianten_n4.py`, exakt über 𝔽_p, p = 2³¹ − 1. Alle benutzten Verfahren haben ganzzahlige Koeffizienten und sind daher Verfahren über 𝔽_p; alle geprüften Aussagen gelten über jedem Körper. 𝔽_p ist also ein eigener Prüfkörper, keine Näherung von ℚ. Jedes Verfahren wird mit zufälligen S ∈ GL_4, T ∈ GL_2 (Einträge in [−3, 3]) umgeformt, bis alle α_t(e_00) ≠ 0 sind, dann skaliert. Die Brent-Gleichungen werden vorher, nach der Umformung und nach der Skalierung nachgerechnet.

Verfahren (je 8 Umformungen, zusammen 144 Zeilen): `verfahren/4x2x4-r26-s001.json`; ⟨4,2,2⟩ aus zwei Strassen-Blöcken (r = 14); ⟨4,2,4⟩ aus vier Strassen-Blöcken (r = 28); ⟨4,2,5⟩ als Summe aus dem 26er und dem Standardverfahren für ⟨4,2,1⟩ (r = 34); ⟨4,2,5⟩ aus 2 × ⟨4,2,2⟩-Strassen und Standard ⟨4,2,1⟩ (r = 36); Standardverfahren ⟨4,2,2⟩ (r = 16). Dazu jeweils einmal und dreimal „aufgespalten“ (ein Produkt α_tβ_tC_t wird durch (α_t + γ)β_tC_t und (−γ)β_tC_t ersetzt), damit e > 0.

Geprüft je Zeile: Brent; dim K′ = r − 4m; dim J = m; J, a_iJ ⊆ K′; rk L, rk H, ρ in Yangs unskalierter Form = in der (SC)-Form; dim Z_2 = 3m − rk H; σ∘δ_1 = 0; dim ker(δ_1|J⁶) = dim Z_2; Schranke mit Z_2; δ_1(J⁶) passt dimensional in ker σ; dim J⁴_0 = 3m − rk L; Θ = Σ c_i j_i auf J⁴_0; Θ injektiv; Θ(J⁴_0) ⊆ K″; Θ(J⁴_0) ∩ K′ = 0; Θ-Schranke; K^r = K″ + b_0K′; das Fenster aus 2.3; bei rk L = q: K′ = J·P_1, K″ = J·P_2; e = 2·dim K′ − |Y|; (B_4) bei (FE); für sechs ℓ: dim V_1(ℓ) ≤ 2e und die untere Schranke aus 4.3 (2).

### 7.2 Ergebnis (Auszug; in allen Umformungen eines Verfahrens gleich)

| Verfahren | m | r | (ρ; rk L, rk H) | dim Z_2 | δ | Fenster | η | e | dim J·P_d, d = 0, 1, … |
|---|---|---|---|---|---|---|---|---|---|
| 4x2x4-r26-s001 | 4 | 26 | (4;6,11) | 1 | 1 | [0, 1] | 1 | 0 | 4, 10, 17, 18 |
| Strassen ⟨4,2,4⟩ | 4 | 28 | (4;8,12) | 0 | 0 | [0, 8] | 0 | 0 | 4, 12, 16 |
| 26er ⊕ ⟨4,2,1⟩ | 5 | 34 | (5;9,14) | 1 | 1 | [0, 7] | 1 | 0 | 5, 14, 21, 22 |
| Strassen ⟨4,2,2⟩ | 2 | 14 | (2;4,6) | 0 | 0 | [0, 4] | 0 | 0 | 2, 6, 8 |

Kein Verstoß in 144 Zeilen („TOTAL violations: 0“). (FE) gilt in allen Zeilen. Beim 26er Verfahren ist das Fenster eng ([0, 1]) und δ = 1 liegt am oberen Rand: Dort ist die Schranke mit Z_2 scharf. Die Invarianten (4;6,11) des 26er Verfahrens stimmen mit `s3-01` Abschnitt 1 überein.

### 7.3 Grenzen

- Keines der Verfahren hat die Länge 6m + 1 (solche gibt es für m = 4 nach B-034 nicht, für m = 5 ist keines bekannt; gesucht habe ich keines). Die Rechnung prüft nur die allgemeinen Ungleichungen und Gleichungen aus Abschnitt 2 und 4.1, nicht die Aussagen über Restfälle.
- In allen Zeilen ist dim D_N = 0 und V_1(ℓ) = 0. Die Prüfungen zu (A_4) und zur unteren Schranke in 4.3 (2) haben dort keinen Biss.
- ρ ist als Höchstwert über 25 zufällige γ ∈ 𝔽_p³ bestimmt. Das ist der Wert für allgemeines γ; ein kleinerer Rang für besondere γ (wichtig für (c)) wird nicht gesucht.

---

## 8. Was gerechnet und was nur vermutet ist

**Von Hand nachgerechnet [H], an Verfahren gestützt [R]:**
- Die Schranke mit Z_2 (2.1), die Θ-Schranke (2.2), das Fenster und seine Gleichwertigkeit zu Yangs (2) (2.3), dim Z_2 ≥ 2m − 4 bei Länge 6m + 1 (2.4).
- dim Z_2 = 3m − rk H (1.2).
- Die Lage bei δ = 0 (4.1), die Schranken für V_1(ℓ) (4.3 (1), (2)).

**Von Hand nachgerechnet [H], ohne Biss in der Rechnung:**
- 4.2 (der n = 3-Weg zu (b) und warum er in 4-4 und 5-7 nicht trägt), 4.3 (3) (braucht (SN2) und Yangs Folgerung 7, die ich aus `yang_n4.md` übernehme [Ü]), 4.4.

**Mit Programm gezählt [R] und von Hand [H]:** die Restfall-Listen für m = 4 (4 Fälle) und m = 5 (7 Fälle).

**Übernommen [Ü]:** Yangs Lemmata und ihre Lean-Fassungen; Lemma 13′ und s_max; (A_4) und (B_4) aus `s10-01` (dort ohne Status über „behauptet“, für allgemeines n nicht in Lean); die Struktur von B-013 (Unterfall B, rk F_{γ*} = 1) und die Zuordnung der Restfälle zu den Sätzen von B-034.

**Vermutet [V]:**
- Eine Normalform mit (SC), (SN2) und (FE) zugleich gibt es auch für n = 4 (1.2). Ohne (FE) entfällt (B_4), und der Weg hat keinen Schluss.
- Die Generizitätswahl aus B-013 lässt sich mit (SC), (FE) vereinbaren, sodass (c) in 4-4 gilt (5.1).

**Offen:** (a) in 4-3 und 5-5; (b) in jedem Fall mit δ = 0; (c) in jedem Fall außer bedingt 4-4.

---

## 9. Dateien und Verbrauch

- `erkundung/s10-05-n4-laenge-6m1.md` (diese Datei)
- `erkundung/s10-05/restfaelle_n4.py`, `erkundung/s10-05/restfaelle_n4-ausgabe.txt`
- `erkundung/s10-05/invarianten_n4.py`, `erkundung/s10-05/invarianten_n4-ausgabe.txt`

Ein Thread, keine Subagenten, kein Fremdmodell, kein Lean-Bau. Zwei Rechenblöcke unter 10 Sekunden, dazu kurze Probeläufe. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-y4modr`.

Ein Eintrag unter `versuche/` entsteht nicht: Der Auftrag erlaubt nur diese Datei und den Ordner `erkundung/s10-05/`. Ob der Befund aus Abschnitt 6 als gescheiterter Ansatz abgelegt wird, entscheidet der Orchestrator.
