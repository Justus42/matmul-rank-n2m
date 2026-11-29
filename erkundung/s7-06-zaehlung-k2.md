# S7-06: Nachrechnung der Zählung für K″ aus S7-02 Abschnitt 4.3

> **Hinweis vorab.** Erkundung nach Protokoll 0.9, Abschnitt 3, Stufe 7. Diese Datei ist kein Prüfurteil im Sinn von Abschnitt 5 und setzt keinen Status. Nichts hier ist bewiesen. Was als „folgt“ markiert ist, ist eine Rechnung von Hand in diesem Auftrag, ungeprüft. Nichts davon ist öffentlich als Ergebnis zu bezeichnen.

- Auftrag: S7-06, Stufe 7, Runde 2. Gegenstand: die Zählung in `erkundung/s7-02-restfall-m12.md` Abschnitt 4.3 (dim K″ = 36 ohne Fallunterscheidung nach e) und der Unterschied zu `erkundung/s7-03-restfall-m12.md` Abschnitt 4 (Aussage (R36), „kein Ersatz sichtbar“).
- Grundlage: `main` bei f225272.
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` Abschnitt 3 (Stufe 7 im Wortlaut), `STATUS.md`, `LOG.md`, beide Berichte der Runde 1 ganz, `lean/prosa/s5_327_kette.md` Abschnitte 1.2 bis 1.4 und K-21 bis K-31, in Lean `K327Defs.lean` (Definitionen `Kpp`, `J30`, `KS`), die Satzköpfe von `K327Spaces.lean`, `K327Decomp.lean`, `K327CaseE3Shape.lean`, `K327CaseE2Shape.lean` und `K327SatzGM.lean`. `versuche/`: nur die eine Datei, auf die S7-02 verweist, nicht neu gelesen; ein eigener gescheiterter Ansatz ist nicht entstanden.
- Nicht gelesen: Zweige, Pull Requests und Dateien von S7-05, S7-07, S7-08. `archiv/`.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen. Eingeblendet war der Index des Projektgedächtnisses; er enthält nichts zum Inhalt dieser Rechnung.
- Kein Lean: In der Umgebung sind weder `elan` noch `lake` noch `lean` installiert. Ich habe keinen Download versucht. Die Lean-Angaben unten sind aus den Dateien abgelesen, nicht gebaut.

Kennzeichnung: **[gerechnet]** = Ausgabe von `erkundung/s7-06/zaehlung.py`; **[abgelesen]** = aus Kette, Lean-Datei oder Bericht übernommen; **[hergeleitet]** = eigene Rechnung von Hand in diesem Auftrag, ungeprüft; **[Vermutung]** = nicht belegt.

---

## 0. Ergebnis in fünf Sätzen

1. Die Zählung in S7-02 Abschnitt 4.3 geht nach meiner Nachrechnung Schritt für Schritt durch: Sie zeigt für jedes skalierte Verfahren dim K″ ≤ 3·dim K′ − 3m + dim f_0(N), und im Restfall für m = 12, r = 58 ist die rechte Seite 66 − 36 + 6 = 36 **[hergeleitet]**.
2. Sie braucht nur J ⊆ K′, a_i·J ⊆ K′ (K-22 (A)), dim J = m, f_0(N) = {g ∈ J : a_1g, a_2g ∈ J} (K-21 (c)), die Definition K″ = K′ + a_1K′ + a_2K′ und dim N = 6 aus dem Restfall; nichts davon hängt an m = 7, an w, an (SN2) oder an der Fallunterscheidung nach e **[hergeleitet, Voraussetzungen abgelesen]**.
3. Für m = 7, r = 34 gibt dieselbe Formel 39 − 21 + 3 = 21, das ist der Wert `finrank K (Kpp alg) = 21` aus `shape_e3` und `shape_e2` in Lean; an zwei künstlichen Beispielen in der Gestalt von K-28 und K-30 wird die Schranke genau erreicht **[abgelesen, gerechnet]**.
4. Die Berichte gehen auseinander, weil S7-03 in seiner gleichwertigen Fassung von (R36) nur Kernvektoren aus f_0(N)³ und Koszul-Vektoren mit Einträgen in f_0(N) betrachtet hat; die Vektoren (j_1, j_2, 0) und (0, j_1, j_2) für (j_0, j_1, j_2) ∈ J³_0 liegen ebenfalls im Kern und geben genau die fehlende Dimension 2·14 − 6 = 22 **[hergeleitet, gerechnet]**.
5. An dieser Stelle trägt nach meiner Rechnung S7-02: (R36) aus S7-03 folgt, ein Ersatz für G-10 bis G-13 ist für die Schranke dim K″ ≤ 36 vorhanden; was nach K″ kommt, habe ich nicht nachgerechnet.

---

## 1. Die Zählung, wie S7-02 sie aufschreibt

Bezeichnungen wie in der Kette, Abschnitt 1.2 und 1.4, mit 7 → m und 34 → r. Produkte von Vektoren in K^r sind punktweise, also kommutativ. Wörtlich aus S7-02 Abschnitt 4.3 **[abgelesen]**:

> Sei σ : K′³ → K^58, (x_0, x_1, x_2) ↦ x_0 + a_1·x_1 + a_2·x_2. Ihr Bild ist K″. Dieselbe Formel κ wie in 4.2, jetzt auf ganz J³ […] Also dim ker σ ≥ dim κ(J³) = 36 − 6 = 30 und dim K″ ≤ 3·22 − 30 = 36.

Mit κ(h) := (a_1·h_01 + a_2·h_02, −h_01 + a_2·h_12, −h_02 − a_1·h_12) für h = (h_01, h_02, h_12) ∈ J³.

## 2. Schritt für Schritt

| Nr. | Schritt | folgt? | benutzt | für m = 12, r = 58 vorhanden? |
|---|---|---|---|---|
| S1 | Bild von σ ist K″ | ja, Definition | K″ := K′ + a_1·K′ + a_2·K′ (Kette 1.4; Lean `Kpp` ist genau diese Summe) | ja, die Definition hängt nicht an m, r |
| S2 | κ(J³) ⊆ K′³ | ja | J ⊆ K′ (K-14; Lean `decomp_J_le_Kprime`) und a_i·J ⊆ K′ (K-22 (A)) | ja: K-22 (A) ist eine Brent-Gleichung, die für jedes m gilt (S7-02 und S7-03 Tabelle G-04: trägt) |
| S3 | σ ∘ κ = 0 | ja | Ausmultiplizieren: a_1h_01 + a_2h_02 − a_1h_01 + a_1a_2h_12 − a_2h_02 − a_2a_1h_12 = 0; nur Kommutativität | ja |
| S4 | ker κ = {(a_2g, −a_1g, g) : g ∈ J, a_1g ∈ J, a_2g ∈ J} | ja | aus den Komponenten 2 und 3 folgt h_01 = a_2h_12, h_02 = −a_1h_12, dann ist Komponente 1 von selbst null; die Bedingungen a_ig ∈ J kommen daher, dass h_01, h_02 in J liegen; g ↦ (a_2g, −a_1g, g) ist injektiv | ja |
| S5 | {g ∈ J : a_1g, a_2g ∈ J} = f_0(N), Dimension dim N | ja | K-21 (c): f_i = a_i·f_0 (Skalierung, K-12), J = f_0(U), N = ker F_1 ∩ ker F_2, f_0 injektiv auf U (T4) | ja: der Beweis von K-21 (c) benutzt m und r nicht. In Lean steht `spaces_f0N_eq` nur für `Fin 7`, der Beweis ist nach dem Wortlaut der Kette allgemein **[abgelesen, nicht in Lean versucht]** |
| S6 | dim κ(J³) = 3·dim J − dim N | ja | Rangsatz; dim J = m (K-14 (i), K-21 (a)) | ja: dim J = 12 |
| S7 | dim K″ = dim K′³ − dim ker σ ≤ 3·dim K′ − dim κ(J³) | ja | Rangsatz für σ, κ(J³) ⊆ ker σ (S2, S3) | ja: dim K′ = r − 3m = 22 (T3) |
| S8 | Einsetzen: dim K″ ≤ 66 − (36 − 6) = 36 | ja | dim N = 6 aus dem Restfall (G-01) | ja: beide Berichte rechnen (10, 10, 6, 6, 2, 4); die Programme beider Berichte habe ich wiederholt, Ausgabe wie dort |
| S9 | dim K″ = 36 | ja | untere Schranke dim K″ ≥ r − dim K′ = 36 aus K-24 | ja: K-24 benutzt K-21 (b) (K′ = J + a_1J + a_2J, gilt wegen rk L = dim Q) und K-22 (C′); beide Berichte: G-06 trägt |

**Allgemeine Form [hergeleitet].** S2 bis S7 benutzen vom Restfall nichts. Für jedes skalierte Verfahren der Länge r für ⟨3,2,m⟩ mit dim J = m gilt

  dim K″ ≤ 3·dim K′ − 3m + dim f_0(N).  (★)

Im Gleichheitsfall m = 5k + 2, r = 24k + 10 mit dim N = 3k ist die rechte Seite 3(9k + 4) − 3(5k + 2) + 3k = 15k + 6 = 3m, gleich der unteren Schranke r − dim K′ aus K-24 **[gerechnet, Teil B des Programms für k = 1 bis 10]**.

**Was die Zählung nicht braucht [hergeleitet].** Keinen Vektor w, kein (SN2), kein K-13, kein K-3, keine Zahl e, keine Gestalt von V_0·P_d. Auch K′ = J + a_1J + a_2J wird für die obere Schranke nicht gebraucht, nur für die untere (K-24). Das erklärt, warum sie für m = 12 genauso durchgeht wie für m = 7.

**Bedenken, die ich geprüft habe.**

- Kann ker σ kleiner sein als κ(J³)? Nein, κ(J³) ist ein Unterraum von ker σ (S2, S3). Die Ungleichung ist nur in dieser Richtung behauptet und nur in dieser Richtung gebraucht.
- Hängt S4 daran, dass h_12 in f_0(N) liegt? Nein, h_12 läuft über ganz J, und die Bedingung g ∈ f_0(N) ergibt sich aus h_01, h_02 ∈ J. Der Kern ist deshalb genau so groß wie f_0(N), nicht wie f_0(Ŝ) (der Kern von κ auf f_0(N)³ in S7-02 4.2 ist ein anderer, dort ≅ f_0(Ŝ)).
- Die Formel κ in 4.2 und 4.3 ist dieselbe, nur auf verschiedenen Definitionsbereichen (f_0(N)³ in 4.2, J³ in 4.3). Das Ziel ist in 4.2 J³_0, in 4.3 K′³. Beides ist in S7-02 richtig auseinandergehalten.

## 3. Gegenprobe am Fall m = 7, r = 34

**Gegen Lean [abgelesen].** In `lean/YangBounds/K327Defs.lean` ist `Kpp alg = Kprime alg ⊔ (Kprime alg).map (mulLeft (aVec alg 1)) ⊔ (Kprime alg).map (mulLeft (aVec alg 2))`, also das Bild von σ. `spaces` (G-03) gibt `finrank K (Kprime alg) = 13` und f_0(N) = J ⊓ a_1^{-1}J ⊓ a_2^{-1}J mit Dimension 3; dim J = 7. (★) gibt 3·13 − 21 + 3 = **21**. Lean beweist `finrank K (Kpp alg) = 21` in `shape_e3` (G-10) und in `shape_e2` (G-12), jeweils über die Gestalt K″ = w·P_4 ⊕ u·P_2. Dieselbe Zahl, ohne Widerspruch.

**Wofür Lean die Gestaltsätze braucht [abgelesen].** `shape_e3` und `shape_e2` werden nur in `K327CaseE3SatzR.lean` und `K327CaseE2SatzR.lean` benutzt, und deren Ergebnis nur in `satzG_GM` (G-17). Dort werden genau zwei Dinge entnommen: `KS alg w` und `finrank K (Kpp alg) = 21`. Für die Dimension gibt (★) zusammen mit `decomposition` (dim K″ ≥ 21) dasselbe ohne Fallunterscheidung. (KS) ist nicht Gegenstand dieses Auftrags; beide Berichte erhalten es aus der Zählung κ(f_0(N)³) = J³_0 (S7-02 4.2, S7-03 3.2 (KS′)) und sind sich darin einig.

**An künstlichen Beispielen [gerechnet].** Das Programm baut zu zufälligen a-Punkten über GF(1000003) die Gestalt von K-28 (J = w·P_2 ⊕ K·u) und von K-30 (Träger von w auf dem Kegelschnitt a_1² + a_2² = 1, dim w·P_2 = 5, J = w·P_2 ⊕ K·u_1 ⊕ K·u_2), jeweils mit r = 34, und setzt K′ := J + a_1J + a_2J. Ausgabe wörtlich:

```
{'name': 'shape e=3 (K-28) m=7 r=34', 'm': 7, 'r': 34, 'dimJ': 7, 'dimKp': 13, 'dimN': 3, 'dimKpp': 21, 'bound': 21, 'k1': True, 'k2': True, 'k3': True, 'k4': True, 'dimJ30': 8, 'kerpsi_lower': 13, 'rkpsi': 8, 'p1': True, 'p2': True, 'p3': True}
{'name': 'shape e=2 (K-30) m=7 r=34', 'm': 7, 'r': 34, 'dimJ': 7, 'dimKp': 13, 'dimN': 3, 'dimKpp': 21, 'bound': 21, 'k1': True, 'k2': True, 'k3': True, 'k4': True, 'dimJ30': 8, 'kerpsi_lower': 13, 'rkpsi': 8, 'p1': True, 'p2': True, 'p3': True}
```

In beiden Gestalten stimmen dim K′ = 13, dim f_0(N) = 3 und dim K″ = 21 mit K-28 und K-30 überein, und (★) wird mit Gleichheit erreicht. Das sind keine Verfahren (es gibt keines der Länge 34), sondern nur die linearen Räume in der Gestalt, die die Kette beschreibt.

**An gespeicherten Verfahren.** S7-02 hat (★) an `verfahren/3x2x{5,6,7}-r*-hk71.json` nach zufälligem Basiswechsel nachgerechnet (15 ≤ 16, 18 ≤ 18, 21 ≤ 22). Ich habe `python3 erkundung/s7-02/linalg_check.py` wiederholt; die Ausgabe stimmt mit `erkundung/s7-02/linalg_check-ausgabe.txt` überein **[gerechnet]**.

## 4. Worin die Berichte auseinandergehen

**Gemeinsam [abgelesen].** Beide Berichte haben denselben Restfall, denselben ersten Bruch bei G-05, denselben Ersatz V_0 = 𝒲 = f_0(Ŝ) und dieselbe Herleitung von (KS′) aus dim κ(f_0(N)³) = 3·6 − 4 = 14 = dim J³_0. Beide sagen, dass von G-10 bis G-13 nur die Zahl dim K″ = 36 gebraucht wird.

**Der eine Unterschied.** S7-02 4.3 gibt die Zählung (★). S7-03 Abschnitt 4 schreibt die gebrauchte Schranke als (R36) und findet keinen Ersatz. S7-03 nennt zwei gleichwertige Fassungen; die zweite lautet wörtlich:

> Die Abbildung J³ → K^58/K′, (x, y, z) ↦ [a_1²x + a_1a_2y + a_2²z], hat höchstens Rang 14. […] Ihr Kern enthält f_0(N)³ (Dimension 18, weil a_i·f_0(N) ⊆ J), und er müsste mindestens Dimension 22 haben.

Die Fassung ist richtig (K″/K′ ist das Bild dieser Abbildung ψ, weil a_l·J ⊆ K′). Im Kern liegen aber mehr Vektoren, als S7-03 betrachtet hat **[hergeleitet]**:

- Für (j_0, j_1, j_2) ∈ J³_0 ist j_0 + a_1j_1 + a_2j_2 = 0. Mit a_1 multipliziert: a_1²j_1 + a_1a_2j_2 = −a_1j_0 ∈ a_1J ⊆ K′. Also liegt **(j_1, j_2, 0) im Kern von ψ**. Mit a_2 multipliziert: **(0, j_1, j_2) liegt im Kern von ψ**.
- (j_0, j_1, j_2) ↦ (j_1, j_2) ist auf J³_0 injektiv (j_0 ist durch j_1, j_2 bestimmt). Jede der beiden Familien hat also Dimension 14.
- Schnitt der beiden Familien: (j_1, j_2, 0) = (0, j_1′, j_2′) heißt j_1 = 0, j_2′ = 0, j_2 = j_1′, mit (j_0, 0, j_2) ∈ J³_0 und (j_0′, j_2, 0) ∈ J³_0, also a_2j_2 = −j_0 ∈ J und a_1j_2 = −j_0′ ∈ J, also j_2 ∈ f_0(N). Umgekehrt gibt jedes g ∈ f_0(N) so ein Paar. Der Schnitt hat Dimension 6.
- Zusammen: dim ker ψ ≥ 14 + 14 − 6 = **22**, also Rang ψ ≤ 36 − 22 = 14 und dim K″ ≤ 22 + 14 = 36. Das ist (R36), in der Fassung von S7-03.

Die Vektoren aus f_0(N)³, die S7-03 nennt, liegen in diesem Raum (etwa (g, 0, 0) mit g ∈ f_0(N) kommt von (−a_1g, g, 0) ∈ J³_0). Der Ansatz, den S7-03 am Ende von Abschnitt 4 skizziert (Koszul-Vektoren mit j, j′ ∈ f_0(N)), sucht die fehlenden 4 Dimensionen innerhalb von f_0(N)²; die nötigen Kernvektoren haben aber Einträge in ganz J. Allgemein gibt diese Zählung dim K″ ≤ dim K′ + 3m − 2·dim J³_0 + dim N, und mit dim J³_0 = 3m − dim K′ (K-25 (a), braucht K′ = J + a_1J + a_2J) ist das wieder (★). Die beiden Zählungen sind dieselbe Rechnung in zwei Schreibweisen: S7-02 zählt Relationen in K′³, die hier gezählten Kernvektoren sind ihre Bilder modulo K′.

S7-03 begründet „kein Ersatz sichtbar“ damit, dass der Weg von m = 7 die Gestalt von w·P_d für einen einzigen Erzeuger braucht. Das stimmt für den Weg über K-28 bis K-31, aber (★) braucht diese Gestalt nicht (Abschnitt 2).

**Rechnung dazu [gerechnet].** Das Programm prüft für jedes Beispiel mit K′ = J + a_1J + a_2J: (p1) die Vektoren (j_1, j_2, 0) und (0, j_1, j_2) liegen im Kern von ψ, (p2) sie spannen einen Raum der Dimension 2·dim J³_0 − dim f_0(N) auf, (p3) Rang ψ = dim K″ − dim K′. Alle Prüfungen sind wahr, auch an drei Beispielen mit m = 12, r = 58 und dim f_0(N) = 6 (J = w_1·P_2 + w_2·P_2, J = w·P_3 + zwei Zufallsvektoren, und eine Variante mit Fasern der Größe 2). Dort wird (★) jeweils mit Gleichheit erreicht (30 ≤ 30, 33 ≤ 33, 30 ≤ 30). Diese Beispiele haben nicht die Zahlen des Restfalls (dim K′ ist 20 oder 21 statt 22, weil sie nicht aus einem Verfahren kommen); sie zeigen nur, dass die Identitäten an Daten mit großem f_0(N) stimmen.

## 5. Antwort auf den Auftrag

- **Folgt jeder Schritt?** Ja, nach meiner Rechnung (Abschnitt 2, S1 bis S9). **[hergeleitet]**
- **Welche Voraussetzungen?** Definition von K″, K-14 (J ⊆ K′), K-22 (A), K-21 (c), dim J = m, (T3), der Restfall dim N = 6 (G-01) und für die Gleichheit K-24 (G-06). **[abgelesen]**
- **Stehen sie für m = 12 zur Verfügung?** Ja. Beide Berichte der Runde 1 führen G-01, G-03, G-04 und G-06 für m = 12 als tragend, und die benutzten Teile (K-21 (c), K-22 (A)) hängen nach dem Wortlaut der Kette nicht an m. In Lean sind `spaces` und `decomposition` für `3 2 7 34` formuliert; die Hilfssätze in `K327Decomp.lean` stehen für allgemeines m und r. **[abgelesen]**
- **Gegenprobe m = 7?** (★) gibt 21, Lean beweist 21. **[abgelesen, gerechnet]**
- **Welcher Bericht trägt an dieser Stelle?** S7-02. Die Schranke dim K″ ≤ 36, die S7-03 als (R36) offen lässt, folgt aus (★), auch in der eigenen Fassung von S7-03 (Abschnitt 4 oben). **[hergeleitet]**
- **Nebenbefund [hergeleitet]:** Für m = 7 ersetzt (★) zusammen mit K-24 die Dimensionsaussagen von K-28 (b) und K-30 (d). Ob der Lean-Beweis dadurch kürzer würde, ist nicht Gegenstand dieser Stufe; Stufe 7 ändert nichts unter `lean/`.

## 6. Was offen bleibt

- Alles ist Rechnung von Hand ohne Prüfung nach Abschnitt 5. Ein Prüfer müsste S2 bis S7 (Abschnitt 2) ohne diese Zusammenfassung lesen. Eine Lean-Fassung von (★) wäre klein (zwei Rangsätze); sie war hier nicht möglich, weil Lean in der Umgebung fehlt.
- Was nach K″ kommt (K-35 bis K-37 mit V_0, G4′, G21′, besonders ob irgendwo mehr als dim K″ = 36 aus K-28 bis K-31 gebraucht wird), gehört zu einem anderen Auftrag. In Lean entnimmt G-17 den Gestaltsätzen nur (KS) und die Dimension **[abgelesen]**; ob die Kette in K-37 noch die Abbildung ε aus K-28 (c) benutzt, habe ich nicht nachgesehen.
- Ob der Restfall für m = 12 überhaupt eintreten kann, sagt diese Rechnung nicht.

## 7. Dateien

- `erkundung/s7-06-zaehlung-k2.md` (diese Datei)
- `erkundung/s7-06/zaehlung.py` (Python 3, exakte Arithmetik in GF(1000003), ohne Abhängigkeiten, Saat 20261129, SHA-256 `42f259047d3c3048452dc3c9fef02469a773c5c95f34de0da4f0a236d9e493cc`). Aufruf `python3 erkundung/s7-06/zaehlung.py`, Laufzeit unter 1 Sekunde, Rückgabewert 0, wenn alle Prüfungen wahr sind.
- `erkundung/s7-06/zaehlung-ausgabe.txt` (Ausgabe wörtlich, SHA-256 `64ab8bcff50bc1c43202c73373790382eedffa7b234533973a67a610a4f1d0e7`)

Prüfungen im Programm (Teil A, an jedem Beispiel): (k1) κ(J³) ⊆ K′³, (k2) σ ∘ κ = 0, (k3) dim κ(J³) = 3m − dim f_0(N), (k4) (★); bei K′ = J + a_1J + a_2J zusätzlich (p1) bis (p3) aus Abschnitt 4. Teil B: Tabelle der oberen und unteren Schranke im Gleichheitsfall für k = 1 bis 10.
