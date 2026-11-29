# S7-05: Literatur zu Rangprofilen und Schranken für ⟨n,2,m⟩

> **Hinweis vorab.** Erkundung nach Protokoll 0.9, Abschnitt 3, Stufe 7, Frage 4. Diese Datei setzt keinen Status, enthält kein Prüfurteil und beweist nichts. Nichts hier hat einen Status über „behauptet“. Eigene Beobachtungen sind ungeprüft. Den Status setzt nur der Orchestrator.

- Auftrag: S7-05, Stufe 7, Runde 2. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-2hux81`.
- Gelesen im Repo: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3 „Stufe 7“ im Wortlaut, Abschnitte 1, 2, 7, 11.3, 11.4), `STATUS.md`, `LOG.md`, `lit/QUELLEN.md`, `versuche/README.md`, aus Runde 1 `erkundung/s7-01-uebertragbarkeit.md` (Abschnitte 1, 4.1, 4.2) und `erkundung/s7-04-gegenprobe.md` (Abschnitte 1 und 5). Nichts von S7-06 bis S7-08. `archiv/` nicht gelesen.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen (nur lesende Abrufe). Kein Beweisangriff, keine Suche nach Verfahren.
- Ein eigenes Hilfsskript unter `erkundung/s7-05/` (Abschnitt 6), Laufzeit unter einer Sekunde.

**Kennzeichen:**

- **[V]** im Volltext selbst gelesen (Stelle angegeben),
- **[A]** nur aus Abstract, Metadaten oder Suchtreffer,
- **[Z]** nur als Zitat in einer anderen Arbeit gesehen (zitierende Stelle angegeben),
- **[H]** eigene Beobachtung oder Herleitung, ungeprüft,
- **[R]** mit eigenem Programm nachgerechnet.

---

## 1. Antwort auf Frage 4 in Kürze

1. **Untere Schranken über Rangprofile der Faktoren.** Gefunden in drei Arbeiten, alle 2026, alle über endlichen Körpern:
   - **arXiv:2609.18722v1** (Yang, Zhao u. a., „Qiushi Engine“, ⟨3,3,3⟩ über F_2, R ≥ 21) [V]. Kern: eine „split flattening“ des ganzen Tensors gibt **Σ_t rank A_t ≥ 27** (Gl. (1.2), (4.2)); endliche Kapazitätsschranken erzwingen bei Länge 20 das Profil (16,1,3) mit Summe genau 27 (Satz 4.4); im Gleichheitsfall („saturated“) folgt aus Lemma 5.1 (über **jedem** Körper formuliert) eine Zerlegung in paarweise annullierende Idempotente, und das widerspricht dem Profil (Satz 5.3). Folgerung 6.1 schränkt gesättigte Zerlegungen der Länge 22 auf die Profile (17,5,0) und (18,3,1) ein.
   - **arXiv:2609.06725v2** (Wang, ⟨3,3,3⟩ über F_2 ≥ 21 und **R_{F_3}(⟨2,3,3⟩) = 15**) [V, Abschnitte 1, 2.1, 4, 5]. „Profil“ heißt dort die Liste der ersten Faktoren unter Kapazitätsungleichungen (Lemma 2.1); die Ränge der Faktoren gehen über die Tabelle L ein.
   - **D'Ambrosio, Zenodo 10.5281/zenodo.21895176** (v1, 11.08.2026, **R_{F_2}(⟨2,3,4⟩) = 20**) [V, ganz]. Das ist ein Glied unserer Familie: ⟨2,3,4⟩ ist eine Umordnung von ⟨3,2,4⟩, und seine ersten Faktoren sind 2×3-Matrizen, also bis auf Transposition unsere Formen α_t. Er zeigt: eine Zerlegung der Länge 19 hätte paarweise verschiedene erste Faktoren und **höchstens einen vom Rang 2** (Satz 4), und schließt die vier verbleibenden Bahnen mit Zeilen-Einschränkungen aus (Abschnitt 5).
2. **Steht Σ_t rang(α_t) ≥ 6m in der Literatur?** Für ⟨3,2,m⟩ wörtlich: **nicht gefunden.** Dieselbe Ungleichung für ⟨3,3,3⟩ (Σ rank A_t ≥ 27) steht in arXiv:2609.18722v1, Gl. (1.2) und (4.2), mit einem Beweis, der nur benutzt, dass die split flattening eine Permutationsmatrix ist und rank M(A,B,C) = rank A gilt. Derselbe Beweis gibt für jedes Format ⟨n,p,m⟩ die Schranke Σ rank A_t ≥ npm, für ⟨3,2,m⟩ also 6m [H, und Rang der Matrix für fünf Formate nachgerechnet [R]]. Das ist genau „Weg 2“ in `erkundung/s7-01-uebertragbarkeit.md`, Abschnitt 4.1. Der Gleichheitsfall Σ = 6m ist dort der Fall (FE) und (R1), und in ihm greift Lemma 5.1 aus 2609.18722 wörtlich (es ist über beliebigem Körper und beliebiger Matrixgröße formuliert).
3. **Aussagen für die ganze Familie ⟨3,2,m⟩ oder für m ≡ 2 mod 5, die über Yangs Schranke hinausgehen:** **keine gefunden.** Die stärkste gefundene allgemeine untere Schranke ist Yang, arXiv:2609.14393v3, Satz 1: R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ für m ≥ 3, über jedem Körper [V]. Daneben Tsyganov u. a., arXiv:2609.22054v1, Satz 1: R > 24m/5 für m ≥ 1 [V]; für m ≡ 2 mod 5 geben beide denselben Wert (24m+2)/5. Ältere Schranken (Bläser 1999: 4m+2; Ja'Ja'–Takche 1985 über F_2: ⌈105m/23⌉) sind schwächer. Exakte Werte in der Literatur nur für m = 3, 4, 5, 6 (Abschnitt 3).
4. **Für die Einschätzung (ohne Wertung):** Der Mechanismus „Profil erzwingt Gleichheit in Σ rank ≥ npm, Gleichheit erzwingt Idempotent-Identitäten“ ist in 2609.18722 für ⟨3,3,3⟩ über F_2 ausgeführt; die Endlichkeit von F_2 geht dort nur in die Kapazitätsschranken (Abschnitt 3 der Arbeit) ein, nicht in Lemma 5.1 und Lemma 5.2. Für ⟨3,2,m⟩ sind die bekannten Verfahren der Länge 5m nach S7-01 [R] und S7-04 gesättigt (Σ = 6m); ein eigener Kontrollblick auf D'Ambrosios Verfahren der Länge 20 für ⟨2,3,4⟩ gibt ebenfalls Profil 16 × Rang 1, 4 × Rang 2, Summe 24 = 6·4 [R]. Die Literatur verwendet die Sättigung bisher nur als **Widerspruchsquelle bei kurzer Länge**, nicht als Familienaussage.
5. **Nebenbefund [H]:** Die split-flattening-Schranke allein würde die Profilausschlüsse bei D'Ambrosio (⟨2,3,4⟩, Länge 19, höchstens ein Faktor vom Rang 2: Σ ≤ 18 + 2 = 20 < 24) und bei Wang (⟨2,3,3⟩ über F_3, Länge 14, alle Faktoren vom Rang 1: Σ = 14 < 18) sofort erledigen. Beide Arbeiten benutzen sie nicht; die erste gefundene Arbeit, die sie benutzt, ist 2609.18722 (16.09.2026). Das ist eine Beobachtung, kein geprüfter Befund.

---

## 2. Rangprofile in unteren Schranken: was in den Quellen steht

### 2.1 arXiv:2609.18722v1 (⟨3,3,3⟩ über F_2) [V]

Shuxing Yang, Rui Zhao, Junyao Wu u. a. (16 Autoren, Zhejiang University, „Qiushi Engine Team“), *A Structural Proof of the Lower Bound 21 for 3×3 Matrix Multiplication over F_2*, arXiv:2609.18722, einzige Fassung v1 vom 16.09.2026, 36 KB (arXiv-Seite). Volltext v1 gelesen: Abschnitte 1 bis 8 (S. 1–16) und die Literaturliste; Anhänge A bis D nur bis Tabelle 2 überflogen.

- **Satz 1.1** (S. 1): R_{F_2}(⟨3,3,3⟩) ≥ 21; mit dem Verfahren aus Anhang C also 21 ≤ R ≤ 23.
- **Split flattening** (Abschnitt 4.1, S. 8): Φ_A(T)[(i,b),(j,c)] = T[3i+j, b, c]; für ⟨3,3,3⟩ ist P = Φ_A(T) eine 27×27-Permutationsmatrix, M(A,B,C) = A ⊗ vec(B)vec(C)^T hat Rang rank A bei B, C ≠ 0. Daraus **27 ≤ Σ_t rank A_t** (Gl. (4.2); schon Gl. (1.2), S. 2). Der Text sagt ausdrücklich: „This lower bound on the sum of matrix ranks is not by itself a lower bound of 21 on the number of terms. Its role is to combine with occupation geometry.“ (S. 2).
- **Profil** (Satz 4.4, S. 10): Bei Länge 20 erzwingen die endlichen Quotientenschranken (Satz 3.1, Folgerung 3.3) und die affine Geometrie (Lemma 4.2, 4.3) das Matrixrang-Profil (n_1,n_2,n_3) = (16,1,3) der ersten Faktoren, also Σ rank A_t = 27, Gleichheit.
- **Lemma 5.1** (Rank-additive saturation, S. 10): Ist P invertierbar, P = Σ M_t und Σ rank M_t = n, dann M_t P^{-1} M_s = δ_{ts} M_t. Wörtlich: „The lemma allows zero summands and arbitrary fields.“ (S. 11).
- **Lemma 5.2** (Product formula, S. 10): M(A,B,C) P^{-1} M(A',B',C') = M(A B' C^T A', B, C'), für ⟨3,3,3⟩ in der Konvention (2.1) bewiesen.
- **Satz 5.3** (S. 11): In einer Zerlegung von ⟨3,3,3⟩ mit Σ rank A_t = 27 ist höchstens ein A_t invertierbar. Aus (5.3) A_t B_t C_t^T A_t = A_t und (5.4) A_t B_s C_t^T A_s = 0 für t ≠ s.
- **Folgerung 6.1** (S. 11): Gesättigte Zerlegungen der Länge 22 mit A_t ≠ 0 haben Profil (17,5,0) oder (18,3,1). Gleichung (6.2): Der Überschuss Δ_A = Σ rank A_t − 27 ist die Dimension des Kerns der Summenabbildung. Abschnitt 6.1: Bei Länge 21 bricht die Argumentation, weil die Kapazitäten wachsen und Lemma 5.1 bei Δ_A > 0 nicht greift.
- Abschnitt 6 (S. 12): Dieselben Aussagen gelten getrennt in den B- und C-Slots; „Saturation in one slot does not imply saturation in either other slot.“
- Lean-Formalisierung nach Abschnitt 7; nicht angesehen.

**Bezug zu ⟨3,2,m⟩ [H]:** Für ⟨n,p,m⟩ hat die analog gebildete Matrix (Zeilen (i, (j',k)), Spalten (j, (i',k'))) Format npm × npm und ist eine Permutationsmatrix; für ⟨3,2,m⟩ ergibt das Σ_t rank α_t ≥ 6m und, über den B-Slot, Σ_t rank β_t ≥ 6m. Rang für ⟨2,3,3⟩, ⟨3,2,3⟩, ⟨3,2,4⟩, ⟨3,2,7⟩, ⟨2,3,4⟩ nachgerechnet [R, Abschnitt 6]. Lemma 5.2 ist in der Arbeit nur für 3×3 formuliert; ob die Rechnung für rechteckige Faktoren gleich lautet und was Satz 5.3 dort ersetzt („invertierbar“ hat für 3×2-Matrizen keinen Sinn), ist hier **nicht untersucht** (kein Beweisangriff).

### 2.2 arXiv:2609.06725v2 (Wang: ⟨3,3,3⟩ über F_2, ⟨2,3,3⟩ über F_3) [V]

Chengu Wang, *A Lower Bound of 21 for 3×3 Matrix Multiplication over F_2*, arXiv:2609.06725, v1 06.09.2026, v2 11.09.2026 (API-Metadaten „published“ und „updated“). Volltext v2 gelesen: Abschnitte 1, 2.1, 4, 5 und Literatur.

- **Satz 1.1**: R_{F_2}(⟨3,3,3⟩) ≥ 21. **Satz 1.2**: R_{F_3}(⟨2,3,3⟩) = 15 (S. 2). ⟨2,3,3⟩ ist eine Umordnung von ⟨3,2,3⟩.
- **Lemma 2.1** (Kapazitätsungleichung, „after D'Ambrosio [6, Section 4]“, S. 3): m(E) ≤ r − L(E^⊥). Ein „admissible profile“ ist eine Multimenge von r projektiven ersten Faktoren, die alle Kapazitäten erfüllt.
- Abschnitt 4 (S. 7): Für ⟨2,3,3⟩ über F_3, r = 14, gilt L(ker U) = 13 bei rank U = 1 und 14 bei rank U = 2, also besteht jedes zulässige 14-Profil aus **paarweise verschiedenen Faktoren vom Rang 1**. Drei Bahnen bleiben, ausgeschlossen durch Lemma 4.1 und Folgerung 4.2 (Spalten-Einschränkungen, Abflachung vom Rang 6).
- Abschnitt 5 (S. 9–10): „A surviving profile need not lift to a tensor decomposition“; bei r = 21 macht die Arbeit keine Aussage.
- Die Arbeit benutzt die split flattening nicht (Volltextsuche nach „split“ und „flatten“: nur die gewöhnlichen Abflachungen der Einschränkungen) [V].

### 2.3 D'Ambrosio, R_{F_2}(⟨2,3,4⟩) = 20 (Zenodo) [V]

Ian D'Ambrosio, *The Exact F_2-Rank of 2×3 by 3×4 Matrix Multiplication*, Zenodo, Version v1, 11.08.2026, doi:10.5281/zenodo.21895176 (Konzept-DOI 21895175 leitet um), Lizenz laut Metadaten CC-BY-4.0. PDF (5 Seiten) ganz gelesen.

- **Satz 1**: R_{F_2}(⟨2,3,4⟩) = 20 (S. 1). Die obere Schranke 20 stammt von Hopcroft–Kerr; die untere 19 von Wang (arXiv:2603.07280v10, zitiert).
- **Satz 4** (S. 3): In einer Zerlegung der Länge 19 sind die ersten Faktoren paarweise verschieden, **höchstens einer hat Matrixrang 2**, und der Träger liegt in einer von vier Bahnen (Tabelle 1: Typen (7,7,5), (7,6,6) zweimal, (6,6,6) mit einem Faktor vom Rang 2). Rechnergestützt (CNF/DRAT/LRAT).
- Abschnitt 5 (S. 3–4): Ausschluss der vier Bahnen mit „tight“ und „one-excess“ Zeilen-Einschränkungen (Lemma 2, 3; Abflachung vom Rang 12).
- Anhang A (S. 5): Verfahren der Länge 20 als Hex-Masken. Eigene Kontrolle [R]: Das Verfahren erfüllt alle 576 Tensorgleichungen über F_2; die ersten Faktoren U_s (2×3) haben Ränge 16 × 1 und 4 × 2, Summe 24 = 2·3·4. Das Prüfskript liegt nicht im Repo, weil es die Koeffizienten der Arbeit enthält (Lizenz CC-BY-4.0, nicht in der Liste von Abschnitt 11.3; im Zweifel keine Kopie).
- Bezug: ⟨2,3,4⟩ und ⟨3,2,4⟩ haben denselben Rang; Wang, 2609.06725v2, S. 10, spricht von der „transposed ⟨3,2,4⟩ instance“ [V]. Die ersten Faktoren U_s entsprechen bis auf Transposition den Formen α_t eines Verfahrens für ⟨3,2,4⟩ [H].

### 2.4 Was diese drei Quellen nicht enthalten

- Keine Aussage für allgemeines m, keine Aussage über beliebigen Körpern außer Lemma 5.1 in 2609.18722.
- Keine Zählung der Form „mindestens npm − r Faktoren vom Rang 2“ als eigene Aussage; in 2609.18722 steht nur die Rangsumme und, bei Länge 20, „Σ (rank A_t − 1) ≥ 7“ (Gl. (4.2)).

### 2.5 Nebenbefund [H, ungeprüft]

Mit Σ rank ≥ npm aus 2.1:

- D'Ambrosio, Satz 4: Länge 19, höchstens ein Faktor vom Rang 2 ⇒ Σ rank U_s ≤ 18 + 2 = 20 < 24. Die vier Bahnen wären also ohne Abschnitt 5 der Arbeit ausgeschlossen.
- Wang, Abschnitt 4: Länge 14, alle Faktoren vom Rang 1 ⇒ Σ = 14 < 18. Die drei Profile wären ohne Lemma 4.1 ausgeschlossen.

Dafür wäre nur nachzusehen, dass die Konventionen (welcher Faktor „erster“ ist) zur Abflachung passen; das ist hier nicht im Einzelnen geprüft.

---

## 3. Was für ⟨n,2,m⟩ und ⟨3,2,m⟩ bekannt ist

### 3.1 Untere Schranken für die Familie ⟨3,2,m⟩

| Schranke | Körper | Fundstelle | Kennz. |
|---|---|---|---|
| R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉, m ≥ 3 | jeder | Yang, arXiv:2609.14393v3 (12.10.2026), Satz 1, S. 1; Beweis Abschnitt 4.1, S. 5–6 | [V] |
| R(⟨3,2,m⟩) > 24m/5, m ≥ 1 | jeder | Tsyganov, Parkina, Samsonov, Rakhuba, arXiv:2609.22054v1 (18.09.2026), Satz 1, S. 2 und S. 5; Lean: fallnlove/mm325_proof | [V] |
| R(⟨2,n,m⟩) ≥ nm + n + m − 1, also 4m + 2 für n = 3 | jeder (bewiesen für algebraisch abgeschlossene, überträgt sich) | Bläser, Comput. Complexity 8 (1999) 203–226; Folgerung zitiert in Yang v3, S. 1, und Wang 2609.06725v2, S. 1 | [Z] |
| R_{F_2}(⟨3,2,m⟩) ≥ ⌈105m/23⌉ | F_2 | Ja'Ja', Takche, Inform. Process. Lett. 21 (1985) 123–127; zitiert in TPSR v1, S. 1, und Wang, arXiv:2603.07280v11, S. 1 | [Z] |

Methoden: Yang und TPSR arbeiten mit einer Normalform (α_i(E_11) ≠ 0 bzw. = 1), Kernen und Bildern linearer Abbildungen in ker W und einer Dimensionszählung (Yang Lemma 10–12, TPSR Lemma 2), also im Sinn der Substitutionsmethode, ohne Abflachung und ohne Rangprofil [V]. TPSR, Lemma 1 (S. 2–3), benutzt den Matrixrang der Formen α_i = [a_i b_i] an einer Stelle: In einer Klasse mit gleicher erster Spalte (nach Normierung) sind alle Formen proportional, sobald eine davon Rang 2 hat; sonst spannen sie höchstens zwei Dimensionen auf (Ungleichung (2)) [V]. Eine Zählung der Formen nach Rang steht dort nicht.

Für m ≡ 2 mod 5 (m = 5k+2) geben Yang v3 und TPSR v1 beide (24m+2)/5 = 24k + 10; **eine Verschärfung für diese Restklasse oder für alle m wurde nicht gefunden.** Yang v3 (S. 6) erreicht den Wert +2 im Zähler über die Fallunterscheidung Δ ≥ 2 oder dim N ≤ 2; TPSR schließen nur Gleichheit 5r = 24m aus (Lemma 2, Gleichheitsfall).

### 3.2 Exakte Werte im Format 3×2×m

| m | Wert | Fundstelle | Kennz. |
|---|---|---|---|
| 3 | 15 | über F_2: Hopcroft–Kerr (Technischer Bericht TR 69-44, Satz 6, laut `lit/QUELLEN.md`, Zeile HK71); über jedem kommutativen Ring: Burichenko, Diskretn. Mat. 36(1) (2024) 15–45, doi:10.4213/dm1804; über F_3: Wang 2609.06725v2, Satz 1.2; über jedem Körper: Yang v3, S. 1 | HK, Wang, Yang [V]; Burichenko [A] (nur Suchtreffer, mathnet.ru gesperrt) |
| 4 | 20 | über F_2: D'Ambrosio (Zenodo, 11.08.2026); über jedem Körper: Yang v3, S. 1 | [V] |
| 5 | 25 | TPSR v1, Folgerung 1 (Lean); Yang v3 | [V] |
| 6 | 30 | Yang v3, S. 1 (nicht formalisiert gefunden, siehe Protokoll Abschnitt 2) | [V] |
| 7 | 35 | keine Literaturquelle; projekteigen (B-035) | – |

Obere Schranke für alle m: Hopcroft–Kerr ⌈(3nm + max(n,m))/2⌉, für n = 3, m ≥ 3 also 5m (Protokoll Abschnitt 2; `lit/QUELLEN.md`, Zeile HK71).

### 3.3 Nachbarfamilien

- **⟨2,2,m⟩**: R = ⌈7m/2⌉ über jedem Körper nach Shitov 2026 (ResearchGate, doi:10.13140/RG.2.2.29432.61441), Beweis wiedergegeben in Yang v3, Abschnitt 2 (Lemma 3) [V über Yang]. Über GF(2) nach Alekseev und Nazarov (Moscow Univ. Comput. Math. Cybern., Artikel 176320 auf journals.rcsi.science) [A, nur Suchtreffer]. Alekseev 2015 (Chebyshevskii Sbornik, mathnet.ru cheb433): R(⟨m,2,2⟩) ≥ 3m + 2 für m ≥ 3 über jedem Körper [A, nur Suchtreffer]. Alekseev, Smirnov 2013 (mathnet.ru spm47) zu 4×2 mal 2×2 [A, nur Titel im Suchtreffer].
- **⟨n,2,m⟩, n ≥ 4**: Yang v3, Satz 2: R ≥ (n+2)m + n − 3 für m ≥ n ≥ 4 [V]; damit R(⟨4,2,4⟩) ≥ 25, R(⟨4,2,5⟩) ≥ 31 (S. 1).
- **Über F_2 klein**: Wang, arXiv:2603.07280v11, Tabelle 3 (Anhang A): ⟨2,2,3⟩ 11, ⟨2,2,4⟩ 14, ⟨2,3,3⟩ 15, ⟨2,3,4⟩ ≥ 19 (dort noch ohne D'Ambrosio) [V]. Seine Techniken (Abschnitt 5): gewöhnliche Abflachungen, „degenerate reduction“, „forced product“ (Hopcroft–Kerr Lemma 2), Substitution mit Backtracking; keine split flattening [V].

### 3.4 Border Rank, Abflachungen, Koszul-Abflachungen

- ⟨n,2,2⟩: 3n ≤ R̲ ≤ 3n + ⌈n/7⌉, vermutlich 3n + 1 (Landsberg, Ryder, arXiv:1509.08323v1, Abschnitt 1; untere Schranke aus Strassens Gleichungen) [V, nur Abschnitt 1].
- R̲(⟨2,2,3⟩) = 10, R̲(⟨2,3,3⟩) = 14, Koszul-Abflachungen geben R̲(⟨2,2,n⟩) ≥ 3n, Smirnov: R̲(⟨2,2,n⟩) ≤ 3n + 1 für n ≤ 7 (Conner, Harper, Landsberg, arXiv:1911.07981v1, Satz 1.3 und 1.4) [V, nur Abschnitt 1]. Für ⟨3,2,3⟩ liegt der Border Rank 14 also eins unter dem Rang 15.
- Landsberg, Ottaviani, arXiv:1112.6007v3, Satz 1.1: R̲(⟨m,n,l⟩) ≥ nl(n+m−1)/m für n ≤ m [V, nur Satz]. Für ⟨3,2,m⟩ (n = 2, m = 3, l = m) gibt das 8m/3, schwächer als die gewöhnliche Abflachung 3m [H, Einsetzen].
- Landsberg, arXiv:1206.1530v2: Rangschranken für ⟨n,n,m⟩ (Satz 1.1) [V, nur Abschnitt 1]; nicht für ⟨n,2,m⟩.
- **Für ⟨3,2,m⟩ mit allgemeinem m wurde keine Border-Rank-Aussage gefunden.** Alle gefundenen Border-Rank-Schranken liegen weit unter 5m; Border-Rank-Methoden können eine Lücke von 1 im Rang nur dort schließen, wo Rang und Border Rank zusammenfallen, und bei ⟨3,2,3⟩ tun sie das nicht [H].
- Friedman, „Inner rank“, arXiv:1706.04225 [A]: PDF über `arxiv.org/pdf/1706.04225` lieferte 404, nur der Abstract (API) gelesen.

### 3.5 Hopcroft–Kerr, Alekseyev, Bläser

- Hopcroft–Kerr: vom Projekt im Technischen Bericht TR 69-44 gelesen (`lit/QUELLEN.md`, Zeile HK71): obere Formel (Satz 1), untere Schranken nur für 2×2×n und 3×2×3 über F_2, Vermutung der Optimalität (S. 27–28). In dieser Runde nicht neu gelesen.
- Alekseyev/Alekseev: nur Suchtreffer auf mathnet.ru (gesperrt, Abschnitt 5), alle zu ⟨m,2,2⟩ bzw. ⟨2,2,m⟩, nichts zu ⟨3,2,m⟩ gefunden [A].
- Bläser: 1999 (rechteckige Schranke, oben), 2003 (J. Complexity 19, 43–60: R(⟨n,m,n⟩) ≥ 2mn + 2n − m − 2 für m ≥ n ≥ 3, nicht auf n = 2 anwendbar) [Z, Wang 2609.06725v2, S. 1].

---

## 4. Einordnung der Beobachtung aus Runde 1

- **Σ_t rang(α_t) ≥ 6m** (S7-01, Abschnitt 4.1; S7-04, Abschnitt 5): Die Ungleichung ist die split-flattening-Schranke aus arXiv:2609.18722v1, Gl. (1.2)/(4.2), auf das Format ⟨3,2,m⟩ übertragen. In der Literatur gefunden nur für ⟨3,3,3⟩; für ⟨3,2,m⟩ nicht ausgeschrieben gefunden. Der Beweis in 2609.18722 hängt nicht an F_2 oder an 3×3 [H].
- **Gleichheitsfall Σ = 6m** (S7-01, Abschnitt 4.2: unter (FE) und (R1) genau 4m und m bei r = 5m): In der Sprache von 2609.18722 ist das ein „im A-Slot gesättigtes“ Verfahren (Abschnitt 6, Δ_A = 0) [H]. Lemma 5.1 liefert dann die Identitäten M_t P^{-1} M_s = δ_{ts} M_t über jedem Körper [V für das Lemma, H für die Anwendung].
- **Profil 4m/m** der Hopcroft–Kerr-Verfahren (Protokoll, Stufe 7, Ausgangslage): in der Literatur nicht als Zählung gefunden. D'Ambrosios Verfahren für ⟨2,3,4⟩ hat dasselbe Profil 16/4 [R].
- **Abweichende Profile bei Länge 5m** (S7-04: mehr als m Formen vom Rang 2 bei m = 3, 6, 7, 10, 11, 13 bis 16): Solche Verfahren sind im A-Slot nicht gesättigt (Δ_A > 0). 2609.18722, Abschnitt 6.1, sagt dazu nur, dass Lemma 5.1 dann nicht greift und Gl. (6.2) den Überschuss als Kerndimension deutet [V].

---

## 5. Nicht erreichbar oder nicht gelesen

- `mathnet.ru` / `www.mathnet.ru`: „HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)“. Betroffen: Burichenko 2024 (dm1804), Alekseev 2015 (cheb433), Alekseev–Smirnov 2013 (spm47), uzku1262.
- `geodesic.mathdoc.fr`: 403 vom Proxy (gleiche Meldung). Betroffen: Burichenko 2024.
- `journals.rcsi.science`: nicht versucht (nicht freigegeben), nur Suchtreffer.
- `arxiv.org/pdf/1706.04225`: 404 (Friedman), nur Abstract.
- Nicht gesucht, weil nicht freigegeben: Verlagsseiten (SIAM, Springer, Elsevier) für Hopcroft–Kerr 1971, Bläser 1999/2003, Ja'Ja'–Takche 1985, Smirnov 2013.
- Nicht gelesen: Anhänge von 2609.18722, Lean-Dateien aller Arbeiten, Abschnitte 2.2 bis 3 und Anhänge von 2609.06725v2.

---

## 6. Rechenbeleg

`erkundung/s7-05/split_flattening_rank.py` (eigenes Programm, keine fremde Vorlage): baut für ⟨n,p,m⟩ die Matrix mit Zeilen (i,(j',k)) und Spalten (j,(i',k')), Eintrag T[(i,j),(j',k),(i',k')], und bestimmt ihren Rang über ℚ. Ausgabe am 29.11.2026:

```
(2, 3, 3) size 18 x 18 rank 18 npm 18
(3, 2, 3) size 18 x 18 rank 18 npm 18
(3, 2, 4) size 24 x 24 rank 24 npm 24
(3, 2, 7) size 42 x 42 rank 42 npm 42
(2, 3, 4) size 24 x 24 rank 24 npm 24
```

Die Kontrolle von D'Ambrosios Verfahren (Abschnitt 2.3) lief mit einem Skript außerhalb des Repos; Ergebnis: „tensor ok: True“, Ränge der U_s „[1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1] sum 24 #rank2 4“.

---

## Anhang: Suchprotokoll (wörtlich)

Alle Abrufe am 29.11.2026 aus dieser Umgebung, in dieser Reihenfolge.

1. `curl https://arxiv.org/abs/2609.18722`, `…/2609.14393`, `…/2609.22054`: je 200. Versionslisten: 2609.18722 nur v1 (16.09.2026); 2609.14393 v1 13.09., v2 28.09., v3 12.10.2026; 2609.22054 nur v1 (18.09.2026).
2. `curl -L https://arxiv.org/pdf/2609.18722v1`, `…/2609.14393v3`, `…/2609.22054v1`: je 200, mit `pdftotext -layout` gelesen.
3. arXiv-API `http://export.arxiv.org/api/query`, sortiert nach Einreichdatum absteigend:
   - `abs:"rank profile" AND abs:"matrix multiplication"` → 5 Treffer, einschlägig nur 2609.18722
   - `abs:"split flattening"` → 1 Treffer: 2609.18722
   - `ti:"matrix multiplication" AND abs:"lower bound" AND abs:"tensor rank"` → 3 Treffer (2609.06725, 1711.04427, 1601.08229)
   - `abs:"Hopcroft-Kerr"` → 2 Treffer (2609.22054, 2609.14393)
   - `abs:"Hopcroft" AND abs:"Kerr" AND abs:"lower bound"` → 1 Treffer (1209.2184, nicht einschlägig)
   - `abs:"matrix multiplication" AND abs:"lower bound" AND abs:"rank"` → 50 Treffer, Titel gesichtet
   - `abs:"bilinear complexity" AND abs:"lower bound"` → 4 Treffer
   - `abs:"border rank" AND abs:"matrix multiplication" AND abs:"lower bound"` → 18 Treffer
   - `abs:"Koszul flattening"` → 8 Treffer
   - `abs:"2 x 2" AND abs:"matrix multiplication" AND abs:"border rank"` → 2 Treffer (1509.08323, 1305.0779)
   - `abs:"rectangular matrix multiplication" AND abs:"lower bound" AND abs:"rank"` → 0 Treffer
4. arXiv-API `id_list=2603.07280,2609.06725,2610.01639,2505.09824,2609.12121,1509.08323,1206.1530,1211.6320,1112.6007,1706.04225,1911.07981,1601.08229,2610.08504`: Abstracts gelesen.
5. `curl -L https://arxiv.org/pdf/2609.06725v2`, `…/2603.07280v11`: 200.
6. `curl https://zenodo.org/api/records/21895175` → 302 (Konzept-DOI); `…/21895176` → 200; `…/files/exact-f2-rank-of-2x3-by-3x4-matrix-multiplication.pdf/content` → 200 (115837 Bytes).
7. Websuche (Suchwerkzeug der Umgebung, Modus „standard“):
   - `Burichenko bilinear complexity multiplication 3x2 matrix by 2x3 matrix Diskretnaya Matematika` → Treffer mathnet.ru/eng/dm1804, geodesic.mathdoc.fr/item/DM_2024_36_1_a1, arXiv 2609.22054, 2609.06725 u. a.
   - `Alekseyev bilinear complexity multiplication n x 2 by 2 x 2 matrices exact rank` → Treffer mathnet.ru cheb433, uzku1262, spm47, journals.rcsi.science 176320, arXiv math/0407224 u. a.
   - `matrix multiplication lower bound "sum of ranks" factors flattening tensor rank n x 2 by 2 x m` → Treffer arXiv 2603.07280, 2609.18722, 1608.07486, 1911.07981, 2610.08504, 2411.14344; keiner zu ⟨n,2,m⟩ mit Rangsumme.
8. `curl https://www.mathnet.ru/eng/dm1804` → 000; mit `-v`: „HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)“. `curl https://geodesic.mathdoc.fr/` → dieselbe Meldung.
9. `curl -L https://arxiv.org/pdf/1706.04225v2` → 404; `…/1706.04225` → 404 (HTML statt PDF).
10. `curl -L https://arxiv.org/pdf/1509.08323v1`, `…/1206.1530v2`, `…/1911.07981v1`, `…/1112.6007v3` → je 200; nur Einleitungen und Hauptsätze gelesen.
11. arXiv-API:
    - `abs:"border rank" AND (abs:"2 x n" OR abs:"2xn" OR abs:"n x 2")` → 1 Treffer (1509.08323)
    - `abs:"bilinear complexity" AND abs:"matrix"` → 9 Treffer, einschlägig nur 2609.22054, 2609.06725, 2603.07280
    - `all:"Hopcroft" AND all:"Kerr" AND cat:cs.CC` → 3 Treffer (2609.22054, 2609.14393, 1209.2184)
    - `abs:"matrix multiplication" AND abs:"2 x m"` → 0 Treffer
    - `abs:"rank" AND abs:"3 x 2" AND abs:"matrix multiplication"` → 0 Treffer
    - `abs:"matrix multiplication" AND abs:"lower bound" AND submittedDate:[202609010000 TO 202611292359]` → 18 Treffer, Titel gesichtet; neu angesehen 2611.23622 (Abstract, nicht einschlägig: Schaltkreise mit unbeschränktem Fan-in)
    - `abs:"tensor rank" AND abs:"lower bound" AND submittedDate:[202609010000 TO 202611292359]` → 4 Treffer, einschlägig nur 2609.06725
12. arXiv-API `id_list=2611.23622,2607.02241`: Abstracts gelesen, nicht einschlägig.
13. `curl -A "Mozilla/5.0" "https://mathoverflow.net/search?q=Hopcroft+Kerr+rank+matrix+multiplication"` → 200; Treffer nur zu Strassens Verfahren (Fragen 126164, 57725), nicht einschlägig.

Nicht benutzt: Semantic Scholar, ECCC, FMM-Lille (Frage 3 betrifft Verfahren, nicht Gegenstand dieses Auftrags).
