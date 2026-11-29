# S7-03: Restfall für ⟨3,2,12⟩ bei Länge 58

- Auftrag: S7-03, Stufe 7, Runde 1 (Protokoll 0.9, Abschnitt 3, Frage 2). Eine von zwei unabhängigen Rechnungen.
- Erkundung. Nichts hier hat einen Status über **behauptet**, und diese Datei setzt keinen Status. Kein Beweisangriff, keine Suche nach Verfahren.
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 7), `STATUS.md`, `LOG.md`, `lean/prosa/s6_327_bauplan.md` (G-01 bis G-32), `lean/prosa/s5_327_kette.md` (Wortlaute und Beweise von K-13 bis K-37), `erkundung/s3-04-restfaelle-327.py` (Stufe 3). Keine Datei anderer Aufträge der Stufe 7, keine Abstimmung mit anderen.
- Rechnung: `erkundung/s7-03/restfall_m12.py` (Python 3, ohne Abhängigkeiten, SHA-256 `451babc223ee15293f1f5b43ec364fa99a08b01f4a1c0ec5cf5f60ee63d41af0`), Ausgabe wörtlich in `erkundung/s7-03/ausgabe.txt`. Aufruf `python3 erkundung/s7-03/restfall_m12.py`, Laufzeit unter 1 Sekunde.
- Kennzeichnung: **[gerechnet]** = von mir hier gerechnet oder hergeleitet, nicht geprüft; **[abgelesen]** = aus den genannten Dateien übernommen; **[Vermutung]** = nicht hergeleitet.
- Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-c2nz1z`.

---

## 0. Antwort in Kürze

1. **Restfall.** Für ⟨3,2,12⟩ bei Länge 58 lassen die Ungleichungen, die K-19 benutzt, genau einen Fall übrig: dim Q = 10, rk L = 10, rk H = 6, dim N = 6, Δ = 2, dim Ŝ = 4. Dazu dim J = 12, dim K′ = 22. **[gerechnet]**
2. **Erster Bruch: G-05 (K-23, der Vektor w).** G-01 bis G-04 gehen mit neuen Zahlen durch. In G-05 ist f_0(Ŝ) 4-dimensional statt 1-dimensional. Es gibt deshalb kein bis auf einen Faktor eindeutiges w, und **f_0(N) = w·P_1 ist falsch**: links Dimension 6, rechts 3. **[gerechnet]**
3. **Ersatz für G-05: sichtbar.** Statt der Geraden K·w nimmt man den Raum V_0 := f_0(Ŝ) (Dimension 4). Dann gilt f_0(N) = V_0·P_1 (aus K-13), V_0·P_2 ⊆ J und V_0·P_3 ⊆ K′. Mit diesem Ersatz gehen auch die Bedingung (KS) aus K-27, die Zählung aus Satz G (|Y| = 44, |Ω| = 14) und der lokale Widerspruch K-37 Wort für Wort durch. K-37 gilt dann für jedes v ∈ V_0. **[gerechnet]**
4. **Zweiter Bruch, ohne sichtbaren Ersatz: G-10 bis G-13 (K-28 bis K-31, die Gestalt bei e = 3 und e = 2).** Von diesen Gliedern braucht der übrige Weg nur die obere Schranke **dim K″ ≤ 36**. Bei m = 7 kommt sie aus der Zählung dim P_d für einen einzigen Erzeuger w. Bei vier Erzeugern trägt diese Zählung nicht, und die Fallunterscheidung e ∈ {2, 3} wird zu dim V_0·P_2 ∈ {8, …, 12}. Ein Ersatz ist nicht sichtbar. **[gerechnet; ob es einen Ersatz gibt: offen]**
5. Daraus folgt: Für m = 12 hängt der ganze Weg an einer einzigen Aussage (R36) (Abschnitt 4). Alles andere überträgt sich nach dieser Rechnung. **[gerechnet, bedingt]**

---

## 1. Der Restfall (Gegenstück zu G-01, K-19)

Bezeichnungen wie in der Kette, Abschnitt 1.2. Für ⟨3,2,m⟩ bei Länge r ist dim K′ = r − 3m (K-7 (T3)), dim J = m und dim Q = r − 4m (K-14 (i)). **[abgelesen]**

Für m = 12 und r = 58: dim K′ = 22, dim J = 12, dim Q = 10.

Der Beweis von K-19 Schritt für Schritt mit diesen Zahlen **[gerechnet]**:

- (G) aus K-15: 2m + rk H ≤ rk L + 2·dim Q, also 24 + rk H ≤ rk L + 20, also **rk H ≤ rk L − 4**.
- rk L ≤ dim Q = 10 gibt rk H ≤ 6, also dim N = 12 − rk H ≥ 6.
- K-17 gibt Δ ≥ 2, also **rk L + 2 ≤ 2·rk H**.
- Zusammen: rk L + 2 ≤ 2 rk H ≤ 2 rk L − 8, also rk L ≥ 10. Mit rk L ≤ 10 folgt **rk L = 10**, dann rk H ≤ 6 und rk H ≥ 6, also **rk H = 6**, **dim N = 6**, **Δ = 2**.
- K-16: dim Ŝ ≥ dim N − Δ = 4. Also Ŝ ≠ 0, und K-13 für X = Ŝ gibt dim Ŝ + 2 ≤ dim f_0(N) = 6. Also **dim Ŝ = 4**.

Bei Länge 57 bleibt kein Fall (das ist Yangs Schranke ⌈(24·12+2)/5⌉ = 58).

**Kontrolle durch Programme** (kein Teil der Herleitung):

- `restfall_m12.py`, Teil 1, zählt alle ganzzahligen (rk L, rk H, dim Ŝ) mit genau den Ungleichungen von K-19 ab. Ausgabe: `<3,2,12> r=58 dimQ=10: 1 case(s)` mit `rkL=10 rkH=6 dimN=6 Delta=2 dimS=4`, bei r = 57 kein Fall. Für m = 7, r = 34 kommt wie in K-19 `rkL=6 rkH=4 dimN=3 Delta=2 dimS=1` heraus.
- Das Programm aus Stufe 3, `python3 erkundung/s3-04-restfaelle-327.py 3 12 58`, gibt wörtlich:
  ```
  <3,2,12> r=58 q=10 d=2: 1 residual (rho,rkL,rkH) cases
    rho=6 rkL=10 rkH=6 s in [0]  dimN=6 Delta=2 dimS in [4]
  ```
  Es benutzt mehr Bedingungen als K-19, auch K-20, das nicht zum kurzen Weg gehört. Es nennt zusätzlich ρ = 6 (bei m = 7 war es ρ = 4).

**Die ganze Familie des Gleichheitsfalls.** Für m = 5k + 2 ist r = (24m + 2)/5 = 24k + 10. Dieselbe Rechnung ergibt rk L = dim Q = 4k + 2, rk H = 2k + 2, dim N = 3k, dim Ŝ = 3k − 2 **[gerechnet; Teil 2 des Programms für k = 1 bis 6]**. Der Unterschied zu m = 7 ist also nicht zufällig. dim Ŝ = 1 gilt nur für k = 1.

| k | m | r | dim Q = rk L | rk H | dim N | dim Ŝ | dim J | dim K′ |
|---|---|---|---|---|---|---|---|---|
| 1 | 7 | 34 | 6 | 4 | 3 | 1 | 7 | 13 |
| 2 | 12 | 58 | 10 | 6 | 6 | **4** | 12 | 22 |
| 3 | 17 | 82 | 14 | 8 | 9 | 7 | 17 | 31 |

**Zur Lean-Fassung.** G-01 lautet in Lean für `BilinearAlgorithm K 3 2 7 34`. Das Gegenstück für m = 12 ist dieselbe Aussage mit `3 2 12 58` und den Werten 10, 10, 6, 6, 4. Der Beweis nach K-19 überträgt sich mit den anderen Zahlen. Er benutzt nur `finrank_Kbar`, `ineq_G`, `lemma_H`, `lemma_I`, `lemma_B` und `G4_f0_injective`, und diese sind laut Bauplan für allgemeines m und r formuliert. **[abgelesen aus dem Bauplan; nicht in Lean versucht]**

---

## 2. Glied für Glied

„geht durch“ heißt: Wortlaut und Beweis der Kette gelten mit den neuen Zahlen. Die Begründung steht jeweils dabei. **[gerechnet]**, wenn nichts anderes steht.

| Aussage | Glied | m = 12, r = 58 |
|---|---|---|
| G-01 | K-19 | geht durch mit Q = 10, L = 10, H = 6, N = 6, **Ŝ = 4** (Abschnitt 1) |
| G-02 | K-12, K-33 (i) | geht durch. Es ist eine reine Aussage über skalierte Verfahren und benutzt m und r nicht |
| G-03 | K-21 | geht durch: q_1, …, q_12 unabhängig, dim K′ = 22, K′ = J + a_1J + a_2J (weil rk L = 10 = dim Q, L also surjektiv), dim f_0(N) = 6, **dim f_0(Ŝ) = 4** |
| G-04 | K-22 | geht durch. Die Brent-Gruppen (A) bis (D) und (C′) sind allgemein. In (D) sind es 36 Vektoren b_i·q_k, und 22 + 36 = 58 |
| **G-05** | **K-23** | **bricht**, siehe Abschnitt 3 |
| G-06 | K-24 | geht durch: K^58 = K″ + b_0·K′, dim K″ ≥ 58 − 22 = **36** |
| G-07 | K-25 | geht durch: dim J³_0 = 3·12 − 22 = **14**, Θ injektiv, Θ(J³_0) ∩ K′ = 0 |
| G-08 | K-26 | geht durch, allgemein |
| G-09 | K-27 | geht mit dem Ersatz durch, wenn dim K″ = 36 bekannt ist (Abschnitt 3.2) |
| G-10 bis G-13 | K-28 bis K-31 | **brechen, kein Ersatz sichtbar** (Abschnitt 4) |
| G-14, G-15, G-16 | K-3, K-2, K-6 | gehen durch. Sie sind allgemein (K-3 wird mit dem Ersatz nicht mehr gebraucht, Abschnitt 3.2) |
| G-17 | K-35 (GM) | folgt mit dem Ersatz aus G-09, wenn (R36) gilt |
| G-18 | K-35 (G0) bis (G3) | geht durch, wenn (GM) gilt: **\|Y\| = 44, \|Ω\| = 14**, Σ_{T_ξ ⊆ Y} d_ξ = 22 (Abschnitt 3.3) |
| G-19 | K-35 (G4) | geht mit dem Ersatz in abgeschwächter Form durch: Für z ∈ Ω gibt es v ∈ V_0 mit v(z) ≠ 0, und die Fasern in Ω haben höchstens 4 Elemente (Abschnitt 3.3) |
| G-20 | K-36 | geht durch, wenn (GM) gilt: dim K″\|_Y = 22 = dim K′ |
| G-21 | K-37 | geht mit dem Ersatz durch: v(z) = 0 für alle v ∈ V_0 und z ∈ Ω (Abschnitt 3.4) |
| G-22 | Kern | Widerspruch aus G-19 und G-21 wie bei m = 7, wenn (R36) gilt |
| G-23 bis G-27 | Rahmen | G-23 bis G-26 sind für allgemeines m und r formuliert **[abgelesen]**. G-27 braucht „kein α_t ist null bei Länge 58“. Das folgt wie bei m = 7 aus R ≥ 58 (Yang) und K-9 **[gerechnet]** |

Der Rahmen ist nicht Gegenstand dieser Rechnung. Ich habe ihn nur so weit angesehen, wie die Tabelle sagt.

---

## 3. Der Bruch bei G-05 und der Ersatz

### 3.1 Was bricht

K-23 beginnt mit „sei v ∈ Ŝ, v ≠ 0, w := f_0(v)“. Bei m = 7 ist dim Ŝ = 1. Daran hängen:

- (a) „w ist bis auf einen Faktor eindeutig“. Das ist **falsch** bei dim Ŝ = 4.
- (b) „f_0(N) = w·P_1“. Das ist **falsch**: dim w·P_1 = 3 nach (SN2), aber dim f_0(N) = 6. Bei m = 7 schließt der Beweis aus w·P_1 ⊆ f_0(N) und 3 = 3 auf Gleichheit. Hier steht 3 < 6.
- (c) „w·P_2 ⊆ J, w·P_3 ⊆ K′“: gilt weiter für jedes einzelne w ∈ f_0(Ŝ). Es ist a_i·w ∈ f_0(N), also w·P_2 ⊆ f_0(N)·P_1 ⊆ J.
- (e) „dim w·P_2 ∈ {5, 6}“: gilt weiter für jedes einzelne w (K-13 auf das Urbild von w·P_1). Diese Zahl verliert aber ihren Sinn, weil J nicht mehr von w·P_2 und ein bis zwei weiteren Vektoren erzeugt wird.

In Lean ist das der Teil `(N alg).map (φ alg 0) = wP alg w 1` von G-05 und die Eindeutigkeit `∃ c ≠ 0, w' = c • w`. Das ist die erste Stelle, an der eine Gleichung zwischen Dimensionen nicht mehr aufgeht: 6 ≠ 3. **[gerechnet]**

### 3.2 Ersatz: der Raum V_0 = f_0(Ŝ)

Setze V_0 := f_0(Ŝ), dim V_0 = 4, und V_0·P_d := Σ_{v ∈ V_0} v·P_d. **[gerechnet]**

- **(b′) f_0(N) = V_0·P_1.** Nach K-21 (d) ist a_i·V_0 ⊆ f_0(N), also V_0·P_1 ⊆ f_0(N). K-13 für X = Ŝ gibt dim V_0·P_1 ≥ 4 + 2 = 6 = dim f_0(N).
- **(c′) V_0·P_2 ⊆ J, V_0·P_3 ⊆ K′.** Wie bei m = 7: a_i·f_0(N) ⊆ J (K-21 (c)), und J·P_1 = K′ (K-21 (b)).
- **(e′) 8 ≤ dim V_0·P_2 ≤ 12.** Untere Schranke aus K-13 für X = N, obere aus V_0·P_2 ⊆ J. Bei m = 7 waren es 5 und 6. Dort kam die obere Schranke aus dim P_2 = 6.

**(KS) in der Form mit V_0.** Bei m = 7 verlangt (KS): j_i = w·Σ_k ψ_{ik}a_k mit ψ_{ik} ∈ P_1 schief. Mit h_{ik} := w·ψ_{ik} ∈ w·P_1 = f_0(N) ist das j_i = Σ_k a_k·h_{ik} mit h_{ik} ∈ f_0(N), h schief. In dieser Form heißt die Bedingung für m = 12:

> (KS′) Jedes (j_0, j_1, j_2) ∈ J³_0 ist j_i = Σ_k a_k·h_{ik} (a_0 = 1) mit h_{ik} ∈ f_0(N), h_{ii} = 0, h_{ki} = −h_{ik}.

(KS′) gilt im Restfall schon aus Dimensionsgründen, ohne K-3 und ohne K-28 bis K-31 **[gerechnet]**:

- Die Abbildung δ : f_0(N)³ → J³, (h_{01}, h_{02}, h_{12}) ↦ (a_1h_{01} + a_2h_{02}, −h_{01} + a_2h_{12}, −h_{02} − a_1h_{12}) landet in J³_0. Die Komponenten liegen in J, weil a_i·f_0(N) ⊆ J, und Σ_i a_i·j_i = 0 ergibt sich durch Ausmultiplizieren.
- ker δ: Aus der zweiten und dritten Komponente folgt h_{01} = a_2h_{12} und h_{02} = −a_1h_{12}. Dann ist die erste Komponente von selbst 0. Dabei muss a_1h_{12}, a_2h_{12} ∈ f_0(N) gelten, also h_{12} ∈ f_0(Ŝ) (K-21 (d)). Also ker δ ≅ f_0(Ŝ) und dim ker δ = dim Ŝ.
- dim Bild δ = 3·dim N − dim Ŝ = 18 − 4 = 14 = dim J³_0 (G-07). Also ist δ surjektiv auf J³_0, und das ist (KS′).
- Dieselbe Rechnung gilt für die ganze Familie: 3·3k − (3k − 2) = 6k + 2 = 3m − (r − 3m). Bei m = 7 ist das 9 − 1 = 8. **[gerechnet; Programm Teil 2, Spalten `J30` und `3N-S`]**
- Teil 3 des Programms prüft die Aussage dim ker δ = dim f_0(Ŝ) an 30 Zufallsbeispielen über GF(10007) (beliebige diagonale a_1, a_2, beliebiges J). Alle stimmen. Das ist eine Probe der zwei Zeilen oben, kein Beweis.

Mit (KS′) gehen die Teile (a) bis (d) von K-27 wörtlich durch, wenn man w·ψ_{ik} durch h_{ik} ersetzt **[gerechnet]**:

- (a) Θ(j) = −Σ_{i<k} ω_{ik}·h_{ik}.
- (b) Θ(J³_0) ⊆ K″ (K-26, h_{ik} ∈ J), und mit K-25: K′ ⊕ Θ(J³_0) ⊆ K″, Dimension 22 + 14 = 36.
- (c) a_l·Θ(j) = −Σ ω_{ik}·(a_l h_{ik}) ∈ K″, weil a_l·h_{ik} ∈ J.
- (d) J³_0 ⊆ (V_0·P_2)³.

**Was K-27 dabei weiter voraussetzt:** dim K″ = 36. Das ist (R36) in Abschnitt 4. Gilt sie, dann ist K″ = K′ ⊕ Θ(J³_0), und K″ ist ein 𝒜-Modul (a_l·K′ ⊆ K″ nach Definition, a_l·Θ(J³_0) ⊆ K″ nach (c)).

**Nebenbefund für m = 7** (nicht geprüft, ändert nichts am Bestand): Dieselbe Zählung gibt bei m = 7 die Bedingung (KS) direkt, ohne den Koszul-Schritt (K-3) in K-29 und K-31. Von K-28 bis K-31 bliebe dort nur dim K″ = 21 nötig. **[gerechnet]**

### 3.3 Satz G mit dem Ersatz (G-18, G-19)

Voraussetzung: (GM) für m = 12, also dim K″ = 36, K″ ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), K^58 = K″ + b_0K′. Dann gilt **[gerechnet, bedingt]**:

- (G0), (G1): unverändert. Sie hängen nur an (FE) und am Rang der α̂_t.
- (G2): Σ_ξ (|T_ξ| − d_ξ) = 58 − 36 = 22 ≤ |Y|/2, also |Y| ≥ 44. Wegen Θ(J³_0) ⊆ K^Ω ist |Ω| ≥ 14. Also **|Y| = 44, |Ω| = 14**, |T_ξ| = 2d_ξ auf Y und Σ_{T_ξ ⊆ Y} d_ξ = 22.
- (G3): K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.
- (G4′): Θ(j) = C_1·j_1 + C_2·j_2 mit j_i ∈ V_0·P_2 (K-27 (d) mit Ersatz). Also K^Ω ⊆ 𝒜·V_0. Mit K-6 (iv), angewandt auf jedes v einer Basis von V_0, folgt für eine Faser T_ξ ⊆ Ω: K^{T_ξ} ⊆ span{χ_ξ·v : v ∈ V_0}. Daraus folgt **|T_ξ| ≤ 4**, und **zu jedem z ∈ Ω gibt es v ∈ V_0 mit v(z) ≠ 0**. Das ist schwächer als (G4) bei m = 7 (|T_ξ| = 1, w(z) ≠ 0), reicht aber für den Widerspruch.

Allgemein für m = 5k + 2: |Y| = 2·dim K′ = 18k + 8 und |Ω| = dim J³_0 = 6k + 2 **[gerechnet; Programm Teil 2]**. Bei k = 1 ist das 26 und 8 wie in K-35.

### 3.4 Der lokale Widerspruch (G-20, G-21)

- K-36 braucht (G0), (G2), (GM) und K-22. Mit den Zahlen oben ist dim K″|_Y = 22 = dim K′. τ und ν entstehen wie bei m = 7. **[gerechnet, bedingt]**
- K-37: Die Einschränkung K′ → K″|_Y ist bijektiv (Kern K′ ∩ K^Ω = 0, beide Dimension 22). η, (P_i), (Q_0), (Q_i) und ℓ* entstehen wie bei m = 7. Der Schritt „Einsetzen von j = w·G“ benutzt von w nur w·P_2 ⊆ J und w·P_3 ⊆ K′. Das gilt für **jedes** v ∈ V_0 (3.2 (c′)). Die vier Werte ergeben dann **v(z) = 0 für jedes v ∈ V_0 und jedes z ∈ Ω**. **[gerechnet, bedingt]**
- Zusammen mit (G4′) und Ω ≠ ∅ (|Ω| = 14) ist das ein Widerspruch, genau wie im Kern G-22.

---

## 4. Der zweite Bruch: G-10 bis G-13 und die Aussage (R36)

Von K-28 bis K-31 braucht der Weg mit Ersatz nur eines **[gerechnet]**:

> **(R36)** In Lage (L) für ⟨3,2,12⟩ bei Länge 58 (skaliert, (SN2), Restfall aus Abschnitt 1) ist dim K″ ≤ 36.

Mit K-24 (dim K″ ≥ 36) heißt das dim K″ = 36. Gleichwertige Fassungen **[gerechnet]**:

- a_1·K′ + a_2·K′ ⊆ K′ ⊕ Θ(J³_0).
- Die Abbildung J³ → K^58/K′, (x, y, z) ↦ [a_1²x + a_1a_2y + a_2²z], hat höchstens Rang 14. K″/K′ ist ihr Bild, weil a_l·J ⊆ K′. Ihr Kern enthält f_0(N)³ (Dimension 18, weil a_i·f_0(N) ⊆ J), und er müsste mindestens Dimension 22 haben.

**Warum der Weg von m = 7 hier nicht trägt.** Bei m = 7 wird J zerlegt als J = w·P_2 ⊕ (ein oder zwei Vektoren u). Dann zählt man K″ = w·P_4 + u·P_2 mit dim P_4 = 15, dim P_2 = 6 und gegebenenfalls dem Kern g_0·P_2. Das ergibt genau 21. Der Beweis benutzt, dass w·P_d das Bild des Polynomraums P_d unter **einem** Erzeuger ist. Bei m = 12 ist J = V_0·P_2 ⊕ U′ mit dim U′ = 12 − dim V_0·P_2 ∈ {0, …, 4}, und V_0 hat vier Erzeuger mit sechs linearen Beziehungen schon im Grad 1 (4·3 = 12 gegen dim V_0·P_1 = 6). Die triviale Schranke dim V_0·P_4 ≤ 4·15 ist weit von dem entfernt, was gebraucht wird. Statt zweier Fälle e ∈ {2, 3} gibt es fünf Werte von dim V_0·P_2 (8 bis 12) und dahinter die unbekannte Struktur des Moduls, den V_0 erzeugt. **[gerechnet]**

**Ersatz sichtbar?** Nein. Ich sehe kein Argument für (R36), das nicht die Gestalt von V_0·P_d im Einzelnen kennt. Bei m = 7 liefert diese Gestalt die Fallunterscheidung e ∈ {2, 3}. Ob (R36) überhaupt gilt, weiß ich nicht. Ich habe kein Beispiel und keine Rechnung, die sie stützt oder widerlegt. Gegenbeispiele zu suchen hieße, Verfahren der Länge 58 zu bauen, und das ist in Stufe 7 ausgeschlossen. **[Vermutung: offen]**

**Ein Ansatz, den ich gesehen, aber nicht verfolgt habe** (kein Beweisangriff): Der Kern der Abbildung oben enthält neben f_0(N)³ die Koszul-Vektoren (a_2j, −a_1j + a_2j′, −a_1j′) für j, j′ ∈ f_0(N). Modulo f_0(N)³ geben sie höchstens 12 − 8 = 4 neue Dimensionen, weil f_0(Ŝ)² sie zu null macht. Genau 4 würden 18 + 4 = 22 ergeben, also (R36). Dafür müsste der Raum {(j, j′) ∈ f_0(N)² : a_2j, a_1j′, a_2j′ − a_1j ∈ f_0(N)} gleich f_0(Ŝ)² sein, und weitere Kernvektoren dürfte es nicht geben. Schon bei m = 7 im Fall e = 2 ist mir nicht klar, ob die erste Bedingung gilt. Das ist eine Beobachtung, keine Aussage. **[Vermutung]**

---

## 5. Zusammenfassung für die Einschätzung

- Der Restfall für m = 12, r = 58 ist eindeutig: dim Q = rk L = 10, rk H = 6, dim N = 6, Δ = 2, **dim Ŝ = 4**, dim J = 12, dim K′ = 22, dim J³_0 = 14, Zielwert dim K″ = 36, |Y| = 44, |Ω| = 14.
- **Erster Bruch: G-05 (K-23)**. f_0(N) = w·P_1 gilt nicht (6 gegen 3), und w ist nicht eindeutig. **Ersatz sichtbar:** V_0 = f_0(Ŝ). Mit ihm gehen K-27 (in der Form (KS′), die schon aus der Zählung folgt), K-35, K-36 und K-37 durch.
- **Zweiter Bruch: G-10 bis G-13 (K-28 bis K-31)**. Gebraucht wird von ihnen nur (R36) dim K″ ≤ 36. **Kein Ersatz sichtbar.**
- Für eine Zielaussage der ganzen Familie m = 5k + 2 hieße das (Vorschlag, ungeprüft): Die Ränge und Dimensionen hängen linear von k ab (Tabelle in Abschnitt 1 und Programm Teil 2). Der einzige Schritt ohne Übertragung ist dim K″ ≤ 3m im Restfall.

Nicht gemacht: kein Lean-Versuch (die Aussagen G-01 bis G-21 stehen für `3 2 7 34` und müssten erst neu parametrisiert werden), keine Prüfung des Rahmens über die Tabelle hinaus, keine Literatur.
