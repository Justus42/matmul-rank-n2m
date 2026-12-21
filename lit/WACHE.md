# Literaturwache

Ein Eintrag pro Sitzung, auch wenn nichts Neues da ist. Neueste Einträge unten.

---

## 25.11.2026 (Einrichtung)

Geprüft: Websuche und arXiv zu unteren Schranken für kleine Formate.

- arXiv:2609.14393 (Yang): letzte gesehene Fassung v3 vom 12.10.2026
- arXiv:2609.22054 (Tsyganov u. a.): Fassung v1 vom 18.09.2026 gesehen
- Repo fallnlove/mm325_proof: nicht erreichbar gewesen, Stand unbekannt
- Keine Arbeit gefunden, die 4×2×4, 4×2×5 oder 3×2×7 schließt
- Keine Lean-Fassung von Yang v3 gefunden

Einschränkung: Das war eine Suche über Suchmaschine, kein vollständiger Durchgang der arXiv-Listen in cs.CC. Der erste reguläre Wachdurchgang holt das nach.

---

## 25.11.2026 (Beginn Runde 2, Stufe 0)

Rolle: Literaturwächter. Durchgang nach Protokoll Abschnitt 7. Werkzeuge: arXiv-Abstract-Seiten (über Abruf, da arxiv.org per curl aus der Umgebung gesperrt ist), alphaXiv-Suche mit Filter ab 01.09.2026, Websuche, `git clone` des Lean-Repos.

### Ergebnis für die Abbruchregel 3

**Keines der Ziele ist anderswo gelöst gefunden worden.** Weder der Rang von 4×2×4, 3×2×7 oder 4×2×5 noch eine Lean-Fassung von R(⟨3,2,6⟩) = 30 tauchte auf. Status: behauptet (Suche eines Agenten, keine Vollständigkeit garantiert).

### Beobachtete Quellen

- **arXiv:2609.14393 (Yang):** aktuelle Fassung weiterhin **v3 vom 12.10.2026**, eingereicht 13.09.2026. Keine neue Fassung. Die Abstract-Seite zeigte nur „Submitted“ und „This version“, die Daten von v1 und v2 blieben unausgelesen.
- **arXiv:2609.22054 (Tsyganov u. a.):** weiterhin nur **v1 vom 18.09.2026**.
- **Repo fallnlove/mm325_proof:** jetzt erreichbar (öffentlicher `git clone`). Genau **ein Commit**: `759cf4a8524d4212e7832046204c90b9361ba2bb`, 18.09.2026, „first commit“. Keine neuen Commits seit Erscheinen des Papers.
- **arXiv:2603.07280 (Wang):** aktuelle Fassung **v11 vom 29.08.2026**. Der Titel auf der Abstract-Seite lautet jetzt „Automated Lower Bounds for Bilinear Complexity over Finite Fields“ (in `lit/QUELLEN.md` steht der ältere Titel mit „Tensor Rank“). Die Ergebnisse betreffen über 𝔽₂ u. a. ⟨2,3,4⟩ (≥ 19), ⟨3,4,4⟩ (≥ 29), ⟨3,3,3⟩ (≥ 20). Keine Aussage zu unseren vier Formaten gefunden (Abschnittsende nur in Zusammenfassung gelesen).

### Neue Arbeiten seit dem letzten Eintrag (Thema tensor rank / matrix multiplication / lower bound)

Keine davon betrifft ⟨n,2,m⟩ mit n ≥ 3. Zur Übersicht die nächstliegenden:

| arXiv | Titel (gekürzt) | Datum | Bezug zu uns |
|---|---|---|---|
| 2609.06725 | A Lower Bound of 21 for 3×3 Matrix Multiplication over 𝔽₂ | 06.09.2026 | kein Ziel (3×3) |
| 2609.18722 | A Structural Proof of the Lower Bound 21 for 3×3 over 𝔽₂ | 16.09.2026 | kein Ziel |
| 2610.01639 | Lower Bound of 22 for 3×3 Matrix Multiplication over the Integers | 01.10.2026 | kein Ziel |
| 2610.11823 | The rank of 3×3 matrix multiplication over F2 is 23 | 08.10.2026 | kein Ziel; Methode evtl. lesenswert für Stufe 2 (vermutet) |
| 2609.05648 | Maximal rank of 4×4×4 and k×4×3 tensors over 𝔽₂ | 04.09.2026 | kein Ziel (Maximalrang, nicht Matrixmultiplikation) |
| 2611.31155 | So Many Ways to Multiply 3×3 Matrices: Rank-23 Schemes | 23.11.2026 | kein Ziel |
| 2611.09716, 2611.04175, 2610.30054, 2610.28627 | Darstellungen des Ergebnisses ω ≤ 9/4 | Okt./Nov. 2026 | Asymptotik, Nicht-Ziel |

Zusätzlich gesichtet, ohne Bezug: Alman/Li, *Asymptotic Rank Speedup Theorems, Revisited*, CCC 2026 (LIPIcs 383, Art. 36), nur asymptotischer Rang. Für obere Schranken: keine neue Arbeit gefunden, die ⟨2,4,4⟩ mit 25, ⟨2,3,7⟩ mit 34 oder ⟨2,4,5⟩ mit 31 erreicht.

### Einschränkungen

- Kein vollständiger Durchgang der arXiv-Listen von cs.CC: Die Listenseiten sind aus der Umgebung nicht direkt abrufbar. Gesucht wurde über alphaXiv (nach Datum gefiltert) und Websuche.
- Die Seite caisc2026.github.io/verifiable-problems (Problem „matrix-multiplication-tensor-rank“) lädt ihren Inhalt erst im Browser und war nicht lesbar. Beim nächsten Durchgang erneut versuchen oder Justus fragen lassen.
- Kataloge FMM-Lille und Perminov (offene Frage aus `lit/QUELLEN.md` zu 32 über ℤ oder 𝔽₂) wurden in diesem Durchgang nicht eingesehen.

---

## 25.11.2026 (vor Beginn von Stufe 2)

Rolle: Literaturwächter. Durchgang nach Protokoll Abschnitt 7, ergänzt um eine gezielte Suche für Stufe 2 (Rang von ⟨4,2,4⟩, gleichwertig ⟨2,4,4⟩ und ⟨4,4,2⟩). Werkzeuge: alphaXiv (Suche und Volltexte), Websuche, Abruf der arXiv-Abstract-Seiten und der FMM-Lille-Seiten über einen Abruf-Agenten, `git clone` öffentlicher Repos. arxiv.org ist per curl aus der Umgebung weiter gesperrt. Alle Befunde dieses Eintrags haben den Status **behauptet** (Suche eines Agenten, keine Vollständigkeit garantiert, keine Prüfung nach Abschnitt 5).

### Ergebnis für die Abbruchregel 3

**Der Rang von ⟨4,2,4⟩ ist nirgends als bestimmt gefunden worden.** Kein Verfahren mit 25 Multiplikationen und keine untere Schranke 26 tauchte auf, weder über beliebigen Körpern noch über 𝔽₂, ℤ oder ℚ. Abbruchregel 3 greift nach diesem Durchgang nicht. Ebenso nicht gefunden: eine Lösung von 3×2×7 oder 4×2×5.

### Pflichtpunkte nach Abschnitt 7

- **arXiv:2609.14393 (Yang):** weiterhin **v3 vom 12.10.2026**. Abstract-Seite zeigt „This version: v3 2026-10-12“, alphaXiv liefert dieselbe Fassung. Die Versionsliste mit den Daten von v1 und v2 war wieder nicht auslesbar.
- **arXiv:2609.22054 (Tsyganov u. a.):** weiterhin nur **v1 vom 18.09.2026**.
- **Repo fallnlove/mm325_proof:** weiterhin genau ein Commit, `759cf4a8524d4212e7832046204c90b9361ba2bb` vom 18.09.2026. Keine neuen Commits.
- **arXiv:2603.07280 (Wang):** weiterhin **v11 vom 29.08.2026**. Code-Repo github.com/wcgbg/tensor-rank-lower-bound: letzter Commit `9db3d21` vom 29.10.2026, Lizenz MIT.
- **Neue Arbeiten in cs.CC zu „tensor rank“, „matrix multiplication“, „lower bound“ seit dem letzten Eintrag (heute früher):** nur eine neue, ohne Bezug zu unseren Formaten: *The Matrix Multiplication Exponent Is Nine Fourths* (OpenAI, auf alphaXiv mit Datum 25.11.2026). Asymptotik, Nicht-Ziel. Außerdem bereits bekannt und ohne Bezug: 2611.09716, 2611.04175, 2611.31155.

### Für Stufe 2

#### Bekannte Verfahren für ⟨2,4,4⟩ mit 26 oder weniger

| Quelle | Rang | Zahlbereich | Bemerkung |
|---|---|---|---|
| Hopcroft und Kerr 1971 (HK71) | 26 | jeder Körper (Formel ⌈(3·4·4 + 4)/2⌉ = 26) | Original nicht gelesen. Lacelle26 (arXiv:2606.13408, Abschn. 7) baut die HK-Verfahren maschinell geprüft mit ganzzahligen Koeffizienten nach, auch ⟨2,4,4⟩ (Familie „square ⟨2,n,n⟩, n ≤ 16“: 14 von 14 erreichen die Formel) |
| FMM-Lille (fmm.univ-lille.fr/2x4x4.html) | 26 | auf der Seite nicht angegeben | einziger Eintrag für 2×4×4, Quelle HK71. Keine untere Schranke genannt |
| Perminov, github.com/dronperminov/FastMatrixMultiplication (Stand Commit `f70078c` vom 16.11.2026, MIT-Lizenz) | 26 | ZT (Koeffizienten −1, 0, 1), damit über jedem Ring | `docs/ranks.md`: ⟨2,4,4⟩ bester Rang 26 über ZT, ℤ **und** ℚ. Mehrere Verfahren mit 26 (u. a. `schemes/results/ZT/2x4x4_m26_ZT.json`, additionsreduziert mit 81 Additionen). Kein Verfahren mit 25 in irgendeinem Unterordner |
| AlphaTensor (Fawzi u. a. 2022) | 26 | ZT | bei Perminov als `schemes/known/alpha_tensor/2x4x4_m26_ZT.json` abgelegt, also keine Verbesserung durch AlphaTensor |
| AlphaEvolve (AE25, Tabelle 3) | 26 | – | laut `lit/QUELLEN.md`: bester bekannter Rang 26, AlphaEvolve erreicht 26, keine Verbesserung |

Zum Vergleich aus derselben Tabelle bei Perminov: ⟨2,4,5⟩ hat über ℚ Rang 32, über ZT und ℤ nur 33. Das ist das Muster, das schon A-05 für 4×2×5 festgestellt hat. Für ⟨2,4,4⟩ gibt es diesen Unterschied nicht: 26 überall.

Flip-Graph- und verwandte Suchen ohne Fortschritt bei ⟨2,4,4⟩: Kauers und Moosbauer (Flip-Graph 2023), Kauers und Wood (Meta-Flip-Graph, arXiv:2510.19787), Perminov (ternärer Meta-Flip-Graph, arXiv:2511.20317; Serendipitous Product, arXiv:2606.02480), GPU-Suche über 𝔽₂ (Medley u. a., arXiv:2609.17533 v2 vom 26.10.2026, nur quadratische Formate). Keine dieser Arbeiten meldet 25 für ⟨2,4,4⟩. Ob sie das Format überhaupt gezielt durchsucht haben, ist bei Kauers/Moosbauer und Kauers/Wood nicht nachgelesen worden. Lacelle26 verwendet ⟨2,4,4⟩ = 26 als Baustein und nennt keine Verbesserung (Stand 12.07.2026).

**Folgerung für Spur B (vermutet):** Ein Verfahren mit 25 ist in keinem öffentlichen Katalog. Die großen Flip-Graph-Suchen laufen meist über 𝔽₂ oder ZT. Wenn es ein Verfahren mit 25 gibt, dann vermutlich nur mit Koeffizienten außerhalb von ℤ₍₂₎, etwa mit ½ wie bei ⟨2,4,5⟩ : 32. Siehe auch den nächsten Abschnitt: Eine untere Schranke 26 über 𝔽₂ würde genau das erzwingen.

#### Bekannte untere Schranken für ⟨2,4,4⟩

| Schranke | Körper | Quelle | Bemerkung |
|---|---|---|---|
| 23 | algebraisch abgeschlossen, damit jeder Körper | Bläser 1999 (Bl99): R(⟨k,l,m⟩) ≥ kl + lm + k − l + m − 3, hier R(⟨2,n,m⟩) ≥ nm + n + m − 1 = 23 | so zitiert in Yang26 S. 1 und Wang26 |
| 23 | 𝔽₂ | Ja'Ja' und Takche 1985 | in Wangs Repo `summary/prev_results_matrix/prev_results.csv` als bisher beste 𝔽₂-Schranke für `n244` eingetragen |
| **25** | **jeder Körper** | Yang26 v3, Satz 2 mit n = m = 4: 6·4 + 1 = 25 | beste gefundene untere Schranke, auch über 𝔽₂ (Rang über 𝔽₂ ist mindestens der Rang über dem algebraischen Abschluss). In Stufe 1 formalisiert, Status dort behauptet |

Hopcroft und Kerr haben passende untere Schranken nur für ⟨2,2,n⟩ und ⟨2,3,3⟩ (über 𝔽₂) bewiesen, laut Lacelle26 Abschn. 7.5 und Wang26. Für ⟨2,4,4⟩ gibt es von ihnen keine.

Alekseev und Smirnov haben die exakten Ränge kleiner Formate mit einem Faktor 2×2 bestimmt (u. a. *On the exact and approximate bilinear complexities of multiplication of 4×2 and 2×2 matrices*, also ⟨4,2,2⟩; Alekseev zu m×2 mal 2×2 und über endlichen Körpern). Nur über Suchtreffer (mathnet.ru, MaRDI) gesehen, nicht gelesen. Diese Arbeiten betreffen ⟨n,2,2⟩, nicht ⟨4,2,4⟩.

#### Zertifikatsmethoden über 𝔽₂: Stand der Technik im Herbst 2026

Über 𝔽₂ hat sich 2026 eine Werkzeugkette gebildet, die kleine Formate exakt löst:

1. **Wang, arXiv:2603.07280** (v11): Unterraum-Tabelle über Orbits der ersten Faktoren, dynamische Programmierung mit vier Techniken, Zertifikat mit unabhängigem Prüfer. Code MIT-lizenziert.
2. **D'Ambrosio, Zenodo 2026** (doi:10.5281/zenodo.21895176, nur zitiert gesehen): Kapazitäten und Profile der ersten Faktoren. Ergebnis: **R_{𝔽₂}(⟨2,3,4⟩) = 20**.
3. **Wang, arXiv:2609.06725** (v2, 11.09.2026): R_{𝔽₂}(⟨3,3,3⟩) ≥ 21, außerdem **R_{𝔽₃}(⟨2,3,3⟩) = 15**. Code: github.com/wcgbg/matrix-multiplication-n333r21f2 (MIT).
4. **Rudich und Rousseau, arXiv:2610.01639**: R_{𝔽₂}(⟨3,3,3⟩) ≥ 22, **in Lean**, mit formalisierter Übertragung auf Verfahren mit ganzzahligen Koeffizienten.
5. **Tomar, arXiv:2610.11823** (v3, 19.10.2026): **R_{𝔽₂}(⟨3,3,3⟩) = 23**, Zertifikate in Lean 4 geprüft, eine Fassung nur mit den drei Standard-Axiomen. Das ist der 3×3-Fall aus dem Nachbarfeld, den `lit/QUELLEN.md` noch als „Preprint mit der Behauptung“ führt.

**Bezug zu ⟨2,4,4⟩:**

- Für ⟨2,4,4⟩ ist der Raum der ersten Faktoren 𝔽₂^{2×4}. Wangs Tabelle 9 zählt dafür nur **86 Orbits** von Unterräumen über 𝔽₂ (91 über 𝔽₃). Zum Vergleich: ⟨3,3,3⟩ hat 496, und dort hat die Kette den Rang über 𝔽₂ exakt bestimmt. Das Format liegt also rechnerisch weit im machbaren Bereich der Methode.
- Wang hat ⟨2,4,4⟩ in seinem Repo **nicht** zertifiziert: In `certs/matrix/` fehlt `n244`, es gibt nur den Eintrag der alten Schranke 23. Warum, steht nirgends. Vermutet: Die reine Tabelle kam nicht über bekannte Schranken hinaus, oder das Format wurde nicht versucht.
- **Was eine 𝔽₂-Schranke leisten würde:** R_{𝔽₂}(⟨2,4,4⟩) ≥ 26 schlösse jedes Verfahren mit 25 aus, dessen Koeffizienten in ℤ (oder allgemeiner in ℤ₍₂₎, also mit ungeraden Nennern) liegen, und zwar durch Reduktion modulo 2 (Hopcroft-Kerr-Argument, bei Rudich und Rousseau in Lean). **Für das Ziel des Protokolls (Rang über beliebigen Körpern) reicht das nicht**, weil ein Verfahren mit 25 über ℚ mit ½ in den Koeffizienten möglich bliebe. Für Spur A wäre es ein Teilergebnis, für Spur B ein Wegweiser (nur Charakteristik ≠ 2 oder Nenner 2 durchsuchen).
- Ebenso denkbar (vermutet): dieselbe Kette über 𝔽₃, wie bei R_{𝔽₃}(⟨2,3,3⟩) = 15.

#### Frühere Versuche, 25 zu erreichen oder 26 zu beweisen

Gezielt gesucht (Websuche, alphaXiv) nach Arbeiten, die ⟨4,2,4⟩, ⟨2,4,4⟩ oder ⟨4,4,2⟩ mit 25 oder eine Schranke 26 behandeln. **Nichts gefunden** außer den oben genannten Katalogeinträgen mit 26 und Yangs Schranke 25. Yang26 nennt 4×2×4 ausdrücklich „one away from the current upper bounds“. Keine Notiz, kein Preprint und kein Repo zu einer Lean-Fassung von Yang v3 außerhalb dieses Projekts gefunden.

### Einschränkungen

- Kein vollständiger Durchgang der arXiv-Listen von cs.CC, sondern Suche über alphaXiv und Websuche.
- Die FMM-Lille-Startseite wurde nur bis zu den Zeilen 2×21×31 ausgelesen. Die Zeilen 4×2×4 und 4×4×2 wurden dort nicht gesehen, die Detailseite 2×4×4 schon.
- D'Ambrosio (Zenodo), Alekseev/Smirnov, HK71 und Ja'Ja'/Takche wurden nicht im Original gelesen.
- Ob Kauers/Moosbauer, Kauers/Wood oder AlphaEvolve ⟨2,4,4⟩ über ℚ mit gebrochenen Koeffizienten gezielt durchsucht haben, ist offen.
- Die Seite caisc2026.github.io/verifiable-problems wurde in diesem Durchgang nicht erneut versucht.

---

## 25.11.2026 (Stufe 2, Runde 2, Auftrag S2-07)

Rolle: Literaturwächter. Durchgang nach Protokoll Abschnitt 7, dazu die gezielte Frage aus Runde 1 nach dem Grenzrang (border rank) von ⟨2,4,4⟩ = ⟨4,2,4⟩. Werkzeuge: alphaXiv (Suche und Volltexte), Websuche, `git ls-remote`, Abruf von Webseiten über einen Abruf-Agenten. Alle Befunde haben den Status **behauptet** (Suche eines Agenten, keine Prüfung nach Abschnitt 5). Bei jeder Aussage steht, ob ich die Stelle selbst gelesen habe („gelesen“) oder sie nur aus einer Zusammenfassung oder einem Zitat kenne („zitiert“).

### Ergebnis für die Abbruchregel 3

**Keines der Ziele ist anderswo gelöst gefunden worden.** Kein Verfahren mit 25 Produkten und keine Schranke 26 für ⟨4,2,4⟩, keine Lösung von 3×2×7 oder 4×2×5. Abbruchregel 3 greift nicht.

### Pflichtpunkte nach Abschnitt 7

- **Repo fallnlove/mm325_proof:** `git ls-remote` zeigt weiter genau `759cf4a8524d4212e7832046204c90b9361ba2bb` auf `main`. Keine neuen Commits.
- **arXiv:2609.14393 (Yang)** und **arXiv:2609.22054 (Tsyganov u. a.):** keine neue Fassung bei alphaXiv gefunden. Die arXiv-Versionsliste habe ich in diesem Durchgang nicht ausgelesen (arxiv.org per curl gesperrt). Der Stand v3 bzw. v1 aus dem Eintrag von heute früh gilt also nur als nicht widerlegt.
- **Wangs Repo** github.com/wcgbg/tensor-rank-lower-bound: `HEAD` weiter `9db3d215267932ba3e8801a10655a2d538ed13d8`.
- **Neue Arbeiten seit dem letzten Eintrag (alphaXiv, ab 20.11.2026):** nichts zu unseren Formaten. Gesichtet ohne Bezug: 2611.31155 (Rang-23-Verfahren 3×3, schon bekannt), „The Matrix Multiplication Exponent Is Nine Fourths“ (schon bekannt), „VP and VNP Are Different“ (24.11.2026, Schaltkreiskomplexität), 2611.30721 (Partitionsrang über endlichen Körpern).

### Gezielte Frage: Grenzrang von ⟨2,4,4⟩

**Antwort: Der Grenzrang ist nicht bestimmt. Die Literatur gibt 22 ≤ R̲(⟨2,4,4⟩) ≤ 24.** Damit liegt der Grenzrang sicher **unter** dem Rang, denn der Rang ist mindestens 25 (Yang v3, im Projekt B-007). Für ⟨4,2,4⟩ gilt also R̲ ≤ 24 < 25 ≤ R ≤ 26, eine Lücke von mindestens 1 und höchstens 4.

| Aussage | Quelle und Stelle | gelesen? |
|---|---|---|
| R̲(⟨2,4,4⟩) ≤ 24 | Smirnov, *The bilinear complexity and practical algorithms for matrix multiplication*, Comput. Math. Math. Phys. 53(12) (2013) 1781–1795 | **zitiert**: Original nicht gelesen (nicht erreichbar). Zitiert in Conner, Harper, Landsberg, arXiv:1911.07981, S. 3, Absatz nach Satz 1.4: „Smirnov [28] … also proved R̲(M⟨244⟩) ≤ 24, and R̲(M⟨255⟩) ≤ 38“ (**gelesen**). Ebenso Dumitriu u. a., arXiv:2610.13905, Tabelle 1, Zeile ⟨2,4,4⟩, Spalte „vs. [56–58]“: 24 (**gelesen**), und README von github.com/nliskij/border-rank, Tabelle „Stored bounds“: „(2,4,4) \| 26 \| 1 \| 25 \| 24 \| 1“ (über Abruf-Agenten gelesen) |
| R̲(⟨2,4,4⟩) ≤ 25 durch eigenes APA-Verfahren (Grad 6, Restglieder nur in ε³ und ε⁶), gewonnen aus einem exakten 26er mit einem nilpotenten Glied | Dumitriu, Holtz, Hsu, Liskij, Moran, Schneider, Schwartz, Yuan, *Fast and Stable Arbitrary Precision Approximate Matrix Multiplication*, arXiv:2610.13905 v1 (09.10.2026), Tabelle 1 und Abschn. 2.1–2.2 (Satz 2.1, 2.2, Algorithmus 1) | **gelesen**. Schlechter als Smirnov |
| **R̲(⟨2,4,4⟩) ≥ 22** | Conner, Harper, Landsberg, *New lower bounds for matrix multiplication and det₃*, arXiv:1911.07981 v1, Satz 1.4 (2), Tabelle, Zeile n = 4: „22 = 4² + 6“; Beweis durch erschöpfende Rechnersuche mit Grenz-Apolarität (Abschn. 7.3, letzter Satz) | **gelesen** (Satzaussage; die Rechnung selbst nicht nachvollzogen). Später als Forum Math. Pi 11 (2023) e17 erschienen (Angabe aus arXiv:2609.12121, Lit. [9]) |
| vorher nur R̲(⟨2,n,n⟩) ≥ n² + 1, hier 17 | Lickteig 1984, so in arXiv:1911.07981, S. 3 | zitiert |
| Koszul-Flattenings geben für ⟨2,4,4⟩ nur ≥ 14 | Landsberg, Ottaviani, arXiv:1112.6007, Satz 1.1: R̲(M⟨m,n,l⟩) ≥ nl(n+m−1)/m für n ≤ m; beste Einsetzung m = n = 4, l = 2 ergibt 14 (eigene Rechnung) | **gelesen** |

**Lücke zwischen Rang und Grenzrang bei ⟨2,n,n⟩ und ⟨2,2,n⟩ (soweit gefunden):**

| Format | Rang | Grenzrang | Quellen |
|---|---|---|---|
| ⟨2,2,2⟩ | 7 | 7 | Landsberg 2006; arXiv:1911.07981 (**gelesen**) |
| ⟨2,2,3⟩ | 11 | 10 | Rang: Hopcroft–Kerr 1971 (zitiert in arXiv:2610.13905 S. 2, **gelesen**); Grenzrang: Bini u. a. 1979/80 oben, arXiv:1911.07981 Satz 1.3 unten (**gelesen**) |
| ⟨2,2,n⟩ | 7n/2 aufgerundet (Shitov, laut Yang v3, zitiert) | 3n ≤ R̲ ≤ 3n + 1 für n ≤ 7 | arXiv:1911.07981 nach Satz 1.3 (**gelesen**), obere Schranke Smirnov |
| ⟨2,3,3⟩ | 15 | 14 | Rang: Yang v3 bzw. Hopcroft–Kerr; Grenzrang: arXiv:1911.07981 Satz 1.4 (1) (**gelesen**) |
| ⟨2,4,4⟩ | 25 oder 26 | 22 bis 24 | siehe oben |
| ⟨2,5,5⟩ | ≥ 35 (Yang), ≤ 40 (HK-Formel) | 32 ≤ R̲ ≤ 38 | arXiv:1911.07981 Satz 1.4 (2) und S. 3 (**gelesen**) |

Ab ⟨2,2,3⟩ ist in jedem Fall mit bekanntem Rang der Grenzrang echt kleiner. Eine allgemeine Aussage über die Größe der Lücke bei ⟨n,2,m⟩ habe ich nicht gefunden.

Zu unseren anderen Zielen nebenbei (alle aus arXiv:2610.13905 Tabelle 1, **gelesen**): R̲(⟨2,3,7⟩) ≤ 33 (Smirnov), R̲(⟨2,4,5⟩) ≤ 31 (neu in dieser Arbeit, Anhang B), R̲(⟨2,3,6⟩) ≤ 28 (Smirnov).

**Folgerung für Spur B (vermutet):** Die numerische Probe in `versuche/s2-spurB-r1.md` Abschnitt 3 (Näherungen mit 25 Gliedern und wachsenden Koeffizienten) passt zur Literatur, sagt aber nichts Neues: Wegen R̲ ≤ 24 gibt es sogar Näherungsfolgen mit 24 Gliedern. Gleitkommasuchen über ℝ mit 25 Gliedern werden deshalb fast sicher in solche Grenzfolgen laufen. Ein Hinweis auf ein exaktes 25er-Verfahren lässt sich aus kleinen Residuen nur gewinnen, wenn die Koeffizienten beschränkt bleiben. Für exakte Suchen empfiehlt sich, Koeffizienten zu beschränken oder über endlichen Körpern zu suchen.

**Folgerung für Spur A (vermutet):** Jede Schranke R(⟨4,2,4⟩) ≥ 26 muss eine Methode benutzen, die Rang und Grenzrang unterscheidet (Substitution wie bei Yang, Zertifikate über endlichen Körpern). Methoden, die nur den Grenzrang beschränken (Flattenings, Grenz-Apolarität), kommen höchstens bis 24.

### Veröffentlichte SAT- oder Flip-Graph-Ergebnisse mit 25 Produkten für ⟨2,4,4⟩

**Kein exaktes Verfahren mit 25 gefunden.** Die einzige Arbeit, die gezielt Flip-Graphen für ⟨2,4,4⟩ mit Ziel 25 einsetzt, ist arXiv:2610.13905 (Abschn. 2.2: Perminovs Flip-Graph-Programm über 𝔽₂ oder 𝔽₃, Hensel-Anhebung, eine Woche auf 23 Threads). Sie sucht exakte 26er mit einem nilpotenten Glied und erhält daraus **nur ein Näherungsverfahren** mit 25, kein exaktes (**gelesen**). Keine SAT-Arbeit zu ⟨2,4,4⟩ mit 25 gefunden. Stand der Kataloge wie im Eintrag „vor Beginn von Stufe 2“.

### Einschränkungen

- Smirnov 2013 nicht im Original gelesen. Die Zahl 24 stützt sich auf drei unabhängige Zitate (CHL 2019, Dumitriu u. a. 2026, README nliskij). Der Abruf von mathnet.ru unter `zvmmf10181` lieferte eine andere Smirnov-Arbeit (⟨2,7,2⟩ mit 22, Zh. Vychisl. Mat. Mat. Fiz. 55:4, 2015). Ob Smirnovs 24er-Verfahren explizit veröffentlicht ist, bleibt offen.
- Die Rechnung hinter R̲ ≥ 22 (arXiv:1911.07981, Code unter math.tamu.edu/~jml/bapolaritycode.html) nicht nachvollzogen. Neuere Grenzrang-Schranken für ⟨2,4,4⟩ (nach 2019) nicht gefunden; arXiv:2609.12121 (Mańdziuk, Grenz-Apolarität jenseits der schwachen Form) behandelt ⟨2,4,4⟩ nicht (**gelesen**, Einleitung und Abschn. 6).
- Der Dateibaum von github.com/nliskij/border-rank war für den Abruf gesperrt (robots), nur das README wurde gelesen.

---

## 25.11.2026 (Stufe 2, Runde 3, Auftrag S2-13)

Rolle: Literaturwächter. Durchgang nach Protokoll Abschnitt 7, dazu die Nachprüfung des Hinweises von Justus vom 25.11.2026 zu den Veröffentlichungen im Repo openai/math. Werkzeuge: `git clone` und `git ls-remote` öffentlicher Repos, `pdftotext`, LaTeX-Quellen aus openai/math, alphaXiv-Suche. Alle Befunde haben den Status **behauptet** (Suche eines Agenten, keine Prüfung nach Abschnitt 5). Bei jeder Aussage steht, ob ich die Stelle selbst gelesen („gelesen“) oder nur per Textsuche durchsucht habe („durchsucht“). ω = 9/4 selbst wurde nicht nachgeprüft, das Projekt baut nicht darauf auf.

### Ergebnis für die Abbruchregel 3

**Keines der Ziele ist anderswo gelöst gefunden worden.** Kein Verfahren mit 25 Produkten und keine Schranke 26 für ⟨4,2,4⟩, keine Lösung von 3×2×7 oder 4×2×5, auch nicht in openai/math. Abbruchregel 3 greift nicht.

### Pflichtpunkte nach Abschnitt 7

- **Repo fallnlove/mm325_proof:** `git ls-remote` zeigt weiter `759cf4a8524d4212e7832046204c90b9361ba2bb`. Keine neuen Commits.
- **arXiv:2609.14393 (Yang)** und **arXiv:2609.22054 (Tsyganov u. a.):** in der alphaXiv-Suche ab 24.11.2026 keine neue Fassung aufgetaucht. Versionslisten nicht ausgelesen (arxiv.org per curl gesperrt). Stand v3 bzw. v1 gilt weiter nur als nicht widerlegt.
- **Wangs Repo** github.com/wcgbg/tensor-rank-lower-bound: `HEAD` weiter `9db3d215267932ba3e8801a10655a2d538ed13d8`.
- **Neue Arbeiten seit dem letzten Eintrag (alphaXiv ab 24.11.2026, Stichworte tensor rank, matrix multiplication, lower bound, border rank, bilinear complexity):** nichts zu unseren Formaten. Gesichtet ohne Bezug: „The Matrix Multiplication Exponent Is Nine Fourths“ (schon bekannt, siehe unten), „VP and VNP Are Different“ (schon bekannt), 2611.31963 (nichtkommutativer Rang), 2611.31807 (rangerhaltende lineare Abbildungen).

### Neue beobachtete Quelle: Repo openai/math

Auf Entscheidung von Justus vom 25.11.2026 wird das Repo **github.com/openai/math** ab jetzt bei jedem Durchgang mitgeprüft: neue Commits, neue Familien in `CONTENTS.md`, neue Verzeichnisse in `preprints/`.

- Geprüfter Stand: Commit `3344da59991ed94f9ba711217b29c1d760badfa6` vom 24.11.2026, 16:18 (UTC−8), „Merge pull request #6 from openai/codex/update-11-24“. Das ist zugleich `HEAD` laut `git ls-remote` am 25.11.2026 um 11:50 UTC, also derselbe Stand, den Justus angibt.
- Lizenz: Apache-2.0 (Datei `LICENSE` gelesen), eingetragen in `lit/LIZENZEN.md`.
- **Hinweis an den Orchestrator:** Die verbindliche Liste der beobachteten Quellen steht nur in `PROTOKOLL.md` Abschnitt 7. `lit/WACHE.md` hat keine eigene Quellenliste. Die Aufnahme ist deshalb nur hier vermerkt. `PROTOKOLL.md` habe ich nicht geändert.

### Nachprüfung des Hinweises von Justus (Status dort: behauptet)

Grundlage: vollständiger Klon (ohne Blobs) von openai/math am Commit `3344da5`, daraus `CONTENTS.md`, die LaTeX-Quellen und die PDFs der unten genannten Arbeiten.

#### Punkt 1: Umfang des Repos und Treffer

| Angabe von Justus | Befund | wie geprüft |
|---|---|---|
| rund 760 Verzeichnisse in `preprints/` | **stimmt**: 761 | `git ls-tree` gezählt |
| 375 Familien in `CONTENTS.md` | **stimmt**: 375 nummerierte Familien, Nummern 001 bis 380, es fehlen 045, 061, 070, 123, 163 | gezählt |
| Bezug zu Matrixmultiplikation, Tensorrang, Grenzrang, bilinear haben nur Familie 107 und 379 | **stimmt im Kern, mit einer Ergänzung**: Ein Stichworttreffer „matrix multiplication“ ist auch **Familie 135** („Homogeneous depth-five lower bounds for iterated matrix multiplication“, Schaltkreise der Tiefe fünf für iterierte Produkte, kein Tensorrang). Weitere Treffer auf „bilinear“ und „tensor“ (z. B. Familie 130 „Finite tensor savings and exact Fourier circuits“, Familie 108 Grenz-Determinantenkomplexität) betreffen keine Matrixmultiplikation. Ohne Bezug zu unseren Zielen | Stichwortsuche in `CONTENTS.md` und Verzeichnisnamen (durchsucht) |
| Familie 107: ω ≤ 9/4 über ℂ, ω < 2,258 in Charakteristik 0, rechteckige Exponenten, ω < 2,3711 über jedem Körper | **stimmt**: Kurzfassung nennt ω ≤ 9/4 über ℂ, α > 0,465 in Charakteristik 0, ω < 2,258 außer in endlich vielen positiven Charakteristiken, ω < 2,371054886006746 über jedem Körper | `CONTENTS.md` Familie 107 (gelesen) |
| „die vier Arbeiten der Familie 107“ | **weicht ab**: In `CONTENTS.md` stehen unter Familie 107 **drei** Arbeiten: „An Upper Bound of 9/4 for the Matrix Multiplication Exponent“ (02.10.2026), „Complex Matrix Multiplication Below 2.258 and Rectangular Bounds“ (24.09.2026, als „secondary writeup“), „Staggered extraction for exact matrix multiplication over every field“ (24.09.2026). Vermutlich hat Justus die 9/4-Arbeit vom 24.11. mitgezählt | gelesen |
| Familie 379: untere Schranke 9/4 und Begleitarbeit „Euclidean geometry in the asymptotic spectrum of tensors“ | **stimmt, ist aber unvollständig**: Familie 379 („Euclidean tensor geometry and its applications to complexity and combinatorics“) umfasst **sieben** Arbeiten. Die übrigen fünf (Valiant-Hierarchie, Hamiltonkreis und Permanente, Fourier-Transformation, Ganzzahlmultiplikation auf Bändern, Sunflowers) haben laut Titel und Kurzfassung keinen Bezug zum Rang fester Formate | gelesen (Titel und Kurzfassungen), Volltexte der fünf nicht durchsucht |
| keine Arbeit bestimmt den exakten Rang eines festen kleinen Formats, zu ⟨n,2,m⟩ steht nichts | **stimmt für die durchsuchten Arbeiten**. Gesucht in den LaTeX-Quellen der drei Arbeiten von Familie 107, der 9/4-Arbeit, der Begleitarbeit und von „Finite tensor savings“ nach ⟨a,b,c⟩ mit festen Zahlen, „a×b×c“, „border rank of“, „tensor rank of“, Hopcroft, Smirnov, Alekseev, Laderman, Bläser. Einzige Treffer mit festen Formaten: Strassens 7 für 2×2 (Einleitungen), triviale Formate wie ⟨1,m,1⟩, ⟨5,1,5⟩ und ein Hilfstensor mit Grenzrang 3 (Coppersmith-Winograd), alles als Baustein der Asymptotik | durchsucht |
| keine expliziten Verfahren für kleine Formate | **stimmt** für dieselben Arbeiten | durchsucht |

#### Punkt 2: Was die 9/4-Arbeit für feste Formate sagt

Arbeit: „The matrix multiplication exponent is nine fourths“, OpenAI, Ausgabe vom 24.11.2026, `preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf`. Gelesen: Abschnitt 1.1 und 1.5 sowie Abschnitt 2.4 (Beweise beider Korollare). Abschnitt 1.2 bis 1.4 nur überflogen.

- **Korollar 1.2 (gelesen, stimmt):** Für jedes n ≥ 2 und jeden Körper F ist der geometrische Grenzrang von T_n mindestens n^(9/4), der asymptotische Rang über F gleich n^(9/4), und jeder formale arithmetische Schaltkreis braucht mindestens ⌈n^(9/4)/2⌉ nichtskalare Multiplikations- oder Divisionsgatter. **Kleine Ungenauigkeit bei Justus:** Die Aussage „ein exaktes bilineares Verfahren braucht mindestens ⌈n^(9/4)⌉ Produkte“ steht nicht im Korollar selbst, sondern im Satz direkt danach („In particular …“). Inhaltlich stimmt sie.
- **Korollar 1.3 (gelesen, stimmt):** Für alle positiven ganzen a, b, c sind geometrischer Grenzrang und asymptotischer Rang über F von T_{a,b,c} mindestens max{ab, bc, ca, (abc)^(3/4)}. Dazu 1/2 ≤ α_F ≤ 2/3. Beweis in Abschnitt 2.4: ab, bc, ca sind die Ränge der drei Abflachungen; (abc)^(3/4) kommt aus T_{a,b,c} ⊗ T_{b,c,a} ⊗ T_{c,a,b} ≅ T_{abc} und Korollar 1.2.
- **Rechnung von Justus für unsere Formate (nachgerechnet, stimmt):**

| Format | ab, bc, ca | (abc)^(3/4) | Maximum | bekannte untere Schranke für den Rang |
|---|---|---|---|---|
| ⟨4,2,4⟩ | 8, 8, 16 | 32^(3/4) ≈ 13,45 | 16 | 25 (Yang v3, B-007) |
| ⟨3,2,7⟩ | 6, 14, 21 | 42^(3/4) ≈ 16,53 | 21 | 34 (Yang v3, ⌈(24·7+2)/5⌉) |
| ⟨4,2,5⟩ | 8, 10, 20 | 40^(3/4) ≈ 15,91 | 20 | 31 (Yang v3, (4+2)·5+4−3) |

  In allen drei Fällen ist das Maximum die Abflachungsschranke ca = n·m. Der Vergleich mit Bläser (23), Conner/Harper/Landsberg (Grenzrang ≥ 22) und Yang (25) bei ⟨4,2,4⟩ stimmt mit den Einträgen oben überein.
- Weitere Angaben zu festen Größen in der Arbeit (gelesen, ohne Bezug zu uns): Abschnitt 1.5 nennt Bläsers Rangschranke 5/2·n² − 3n für T_n und Landsberg/Michałek; Abschnitt 2.4 sagt, Korollar 1.2 widerspreche bei n = 2^8 einer Grenzrang-Abschätzung aus Suns Preprint (Fassung 1). Nur quadratische Formate.

#### Punkt 3: Folgerung für Spur A (vermutet)

**Stimmt.** Die Methode der Arbeit beschränkt nur Grenzrang und asymptotischen Rang. Für ⟨2,4,4⟩ gilt asymptotischer Rang ≤ Grenzrang ≤ 24 (Smirnov, zitiert, siehe Eintrag S2-07). Keine Schranke dieser Art kann daher über 24 hinaus, also weder 25 noch 26 für den Rang liefern. Das deckt sich mit der Folgerung aus S2-07. Ein Leseauftrag für Spur A lohnt nicht.

#### Punkt 4: Folgerung für Spur B

**Stimmt.** Keine expliziten Verfahren für kleine Formate in den durchsuchten Arbeiten.

#### Punkt 5: Prüfstand der Quelle

**Stimmt.** Die Arbeiten sind Preprints im Repo, ohne Peer-Review. Das README der 9/4-Arbeit sagt wörtlich, die Lean-Entwicklung beweise den Exponenten 9/4 „for division-free circuits computing formal polynomial identities over every field“ (gelesen). Kleine Auffälligkeit: Das README verweist für den Formalisierungsumfang auf `lean/docs/107.md`, obwohl die Arbeit zu Familie 379 gehört; es gibt auch `lean/docs/379.md`. Für uns ohne Folgen.

### Ergänzung zum bisherigen Eintrag „Asymptotik, Nicht-Ziel“

Die Einordnung bleibt richtig. Die 9/4-Arbeit liefert für feste Formate nur Korollar 1.3, und das ist bei allen drei Zielen schwächer als die längst bekannten Schranken. Der Volltext ist jetzt in den maßgeblichen Stellen gelesen (Abschnitt 1.1, 1.5, 2.4).

### Abweichungen von den Angaben von Justus, zusammengefasst

1. Familie 107 hat drei Arbeiten, nicht vier.
2. Familie 379 hat sieben Arbeiten. Für uns zählen nur die zwei, die Justus nennt.
3. Familie 135 ist ein weiterer Stichworttreffer „matrix multiplication“ (iterierte Produkte, Tiefe-5-Schaltkreise), ohne Bezug zu Tensorrang.
4. Die Schranke ⌈n^(9/4)⌉ für bilineare Verfahren steht im Text nach Korollar 1.2, nicht im Korollar.

Alles andere, insbesondere die Tabelle und die Folgerungen für Spur A und B, stimmt.

### Einschränkungen

- Familie 107 und die Begleitarbeit nur per Textsuche in den LaTeX-Quellen durchsucht, nicht gelesen. Die fünf übrigen Arbeiten der Familie 379 nur nach Titel und Kurzfassung.
- Kein vollständiger Durchgang der arXiv-Listen von cs.CC, sondern alphaXiv-Suche.

---

## 25.11.2026, 21:38 bis 21:55 UTC (Stufe 2, Runde 12, Auftrag S2-58)

Auftrag: Punkt 5 der Nachricht von Justus vom 25.11.2026, 21:37 UTC. Gezielte Suche, ob der Rang von ⟨4,2,4⟩ (gleichwertig ⟨2,4,4⟩, ⟨4,4,2⟩) schon als 26 bewiesen oder eine untere Schranke 26 veröffentlicht ist. Dazu die Pflichtpunkte nach Abschnitt 7. Keine Fremdmodell-Anfrage.

### Ergebnis

**Nicht gefunden.** Keine Quelle beweist R(⟨4,2,4⟩) ≥ 26 oder R(⟨4,2,4⟩) = 26, und keine Quelle widerspricht der Schranke 26 (kein Verfahren mit 25 Produkten). Bester veröffentlichter Stand außerhalb dieses Repos unverändert:

| | Wert | Quelle |
|---|---|---|
| untere Schranke | 25, über beliebigen Körpern | Yang26 (arXiv:2609.14393 v3), Satz 2 mit n = m = 4: (4+2)·4 + 4 − 3 = 25 |
| obere Schranke | 26 | HK71; FMM-Lille führt ⟨2×4×4:26⟩ mit Quelle Hopcroft und Kerr 1971 |

Die einzigen Treffer mit „26“ zu diesem Format sind **Eigentreffer**: das öffentliche Repo Justus42/matmul-rank-n2m und dessen Pull Request #65 („S2-36: Endsatz R(<4,2,4>) ≥ 26 …“), beide von der Websuche indexiert. Sie zählen nicht als Fremdquelle. Status dieses Eintrags: behauptet (Suche eines Agenten, keine Vollständigkeit garantiert).

### Suchbegriffe

- alphaXiv (Sortierung nach Aktualität, ohne Datumsgrenze): „tensor rank“, „matrix multiplication“, „<2,4,4>“, „4x2x4“, „lower bound“; zweite Suche „(n,2,m) matrix multiplication“ ab 20.11.2026; dritte Suche „border rank“, „<2,4,4>“ (Sortierung nach Bedeutung)
- Websuche: `tensor rank "4x2x4" OR "<2,4,4>" matrix multiplication rank 26 lower bound`; `"2x4x4" OR "4x4x2" matrix multiplication rank 26 Hopcroft Kerr optimal bilinear`; `Lean formal proof tensor rank matrix multiplication 4×2×4 26 lower bound 2026`; `"matrix multiplication" "is 26" rank "⟨2,4,4⟩" OR "(4,2,4)" OR "4 × 2 × 4" tensor rank exact`; `fmm.univ-lille.fr 2x4x4 26 Sedoglavic catalogue`
- GitHub-Suche (Repos und Code): „matrix multiplication tensor rank lower bound“, `tensorRank "4 2 4" language:lean`, `"26 ≤" tensorRank`

### Gesichtete Quellen

- **Yang26**, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393): Abstract-Seite zeigt weiter „This version: v3 2026-10-12“. Keine neue Fassung. Abstract nennt (n+2)m + n − 3 für m ≥ n ≥ 4, also 25 bei ⟨4,2,4⟩.
- **TPSR26**, [arXiv:2609.22054](https://arxiv.org/abs/2609.22054): nur ⟨3,2,m⟩, in alphaXiv weiter nur v1.
- **Wang26**, [arXiv:2603.07280](https://arxiv.org/html/2603.07280v6) (HTML v6 gelesen): Tabelle enthält 2,2,2 bis 3,4,4, aber **kein ⟨2,4,4⟩**. Hauptkörper 𝔽₂.
- **FMM-Lille (Sedoglavic)**, [fmm.univ-lille.fr](https://fmm.univ-lille.fr/) und [2x4x4.html](https://fmm.univ-lille.fr/2x4x4.html): Zeile „<2×4×4:26> 26 32 Hopcroft and Kerr 1971“. Keine Spalte und keine Aussage zu unteren Schranken oder Optimalität. Kein Datum, Version `9aa936f7ba6c86ddcbd7b192420bfbe097198481`, Hinweis „underlying data are currently reconstructed“. Kein Koeffizientenring genannt.
- **Lacelle26**, [arXiv:2606.13408 v3](https://arxiv.org/html/2606.13408v3) (Katalog, 14.08.2026): keine Aussage zu ⟨2,4,4⟩ gefunden. Nur die ersten rund 40 000 Zeichen wörtlich gelesen, Rest nur als Zusammenfassung.
- **Bläser, Landsberg, Conner/Harper/Landsberg, Alekseyev, Hopcroft-Kerr:** keine neue Arbeit dieser Autoren zu ⟨2,4,4⟩ in den Suchen. Neue Treffer zu Grenzrang (z. B. [arXiv:2609.12121](https://www.alphaxiv.org/abs/2609.12121), Grenzrang jenseits der schwachen Border-Apolarity) nennen in der Kurzfassung kein ⟨2,4,4⟩. Grenzrang ist ohnehin höchstens 24 (siehe Eintrag S2-07) und kann 26 nicht liefern.
- **Repo [Oxelra-AI/Qiushi-Engine-Matmul-Research](https://github.com/Oxelra-AI/Qiushi-Engine-Matmul-Research)** (Treffer der GitHub-Suche, Commit `4649c03201e1974ee2f97b7de53c5f96e17cf3a8` vom 17.09.2026): nur 3×3 über 𝔽₂ (≥ 21). Kein Bezug zu ⟨2,4,4⟩.
- **Neue Arbeiten seit dem letzten Eintrag (alphaXiv ab 20.11.2026):** nur schon bekannte Treffer (9/4-Arbeit, VP ≠ VNP, 2611.31155, 2611.31963) sowie 2611.30757 (Semidefinite Optimierung) und 2611.30721 (Partition-Rang). Nichts zu ⟨n,2,m⟩.

### Pflichtpunkte nach Abschnitt 7

`git ls-remote` am 25.11.2026 um 21:38 UTC:

- **fallnlove/mm325_proof:** `759cf4a8524d4212e7832046204c90b9361ba2bb`, unverändert.
- **openai/math:** `3344da59991ed94f9ba711217b29c1d760badfa6`, unverändert seit dem Eintrag S2-13. Damit keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`; die Durchsicht aus S2-13 (kein ⟨n,2,m⟩, keine feste Rangschranke) gilt weiter.
- **wcgbg/tensor-rank-lower-bound:** `9db3d215267932ba3e8801a10655a2d538ed13d8`, unverändert.
- **arXiv:2609.14393** v3, **arXiv:2609.22054** v1, siehe oben.

### Einschränkungen

- arxiv.org und fmm.univ-lille.fr sind aus der Umgebung per curl gesperrt. Beide Seiten wurden über einen Abruf-Agenten gelesen; die Angaben oben stammen aus dessen Bericht mit wörtlichen Zitaten.
- Die Seite [caisc2026.github.io/verifiable-problems](https://caisc2026.github.io/verifiable-problems/?problem=matrix-multiplication-tensor-rank) zeigt beim Abruf nur „Loading…“ (Inhalt per JavaScript). Wie schon in Runde 2 nicht gelesen. Ob dort ⟨2,4,4⟩ als offen oder gelöst geführt wird, ist unbekannt.
- FMM-Lille-Startseite nur bis etwa ⟨2×21×31⟩ gelesen, die Zeile ⟨2×4×4⟩ war enthalten.
- Shitov26 (ResearchGate) nicht erneut gesucht; betrifft nur ⟨2,2,m⟩.
- Kein vollständiger Durchgang der arXiv-Listen von cs.CC, sondern alphaXiv- und Websuche.

---

## 25.11.2026, Wiederholung der Wache zu R(⟨4,2,4⟩) = 26 (Bedingung von Justus vom 25.11.2026, 22:42 UTC)

Zeiten nicht hier, sondern aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-edc0bv` (Start-Commit `14638c1`). Vollständiges wörtliches Suchprotokoll: [WACHE-WIEDERHOLUNG-2026-11-25.md](WACHE-WIEDERHOLUNG-2026-11-25.md). Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Ein Abruf-Subagent, keine Fremdmodell-Anfrage.

### Ergebnis

**Nicht gefunden:** kein Beweis von R(⟨4,2,4⟩) ≥ 26 oder = 26 (alle Permutationen, jeder Körper) und kein Verfahren mit 25 Multiplikationen.

**Gefunden, ausdrücklich zu melden:** eine unbelegte Behauptung „`R(⟨2,4,4⟩) ≥ 26` (Hopcroft-Kerr), UB 26 → tight“ in `docs/LOWER_BOUNDS.md`, Zeile 90, des öffentlichen Repos solven-eu/matmulcatalog (Lacelle), Commit `0a9f83a0` vom 16.06.2026, HEAD `5ed2ee97`. Ohne Beweis, mit nach Lacelles eigenem Artikel (arXiv:2606.13408 v3, Abschnitt 7.5) falscher Zuschreibung an HK71, im selben Repo widersprochen (`paper/theory/RANK_KNOWLEDGE.md`: „open lower bound“), nicht in der maschinenlesbaren Schrankenliste `docs/lower-bounds.json`. Einzelheiten: Protokoll, Befund G1.

Bester veröffentlichter Stand: untere Schranke 25 über beliebigen Körpern (Yang26 v3), obere Schranke 26 (HK71). Status dieses Eintrags: behauptet.

### Suchbegriffe (Auswahl, vollständig im Protokoll)

`rank of 2x4x4 matrix multiplication tensor`; `"<2,4,4>" matrix multiplication rank lower bound`; `"4x2x4" matrix multiplication 26 multiplications optimal`; `"25 multiplications" 4x4 by 4x2 matrix multiplication`; `"⟨4,2,4⟩" OR "<4,2,4>" tensor rank matrix multiplication`; `"<4,4,2>" OR "4x4x2" …`; `2x4x4 matrix multiplication border rank 24 Smirnov`; `papers citing "New lower bounds on tensor rank of (n,2,m) matrix multiplication"`; `flip graph SAT search matrix multiplication 2x4x4 rank 25 scheme`; `site:mathoverflow.net …`; alphaXiv `<2,4,4>`, `(n,2,m)`, `Hopcroft-Kerr`, `lower bound`; GitHub-Code `"⟨2,4,4⟩"`, `"<4,2,4>" rank`, `tensorRank … language:Lean`. 31 Suchanfragen.

### Quellen (25 geöffnet)

Yang26 v3, TPSR26 v1, Wang26 v11, Lacelle26 v3, Tomar 2610.11823 v3, Rudich/Rousseau 2610.01639, Kauers/Wood 2510.19787, Kauers/Moosbauer 2212.01175, AlphaEvolve 2506.13131, Alman/Li CCC 2026; FMM-Lille 2x4x4, caisc2026 (nicht lesbar), pith.science, IACR 2026/849; Repos solven-eu/matmulcatalog, dronperminov/FastMatrixMultiplication, mkauers/matrix-multiplication, wcgbg/tensor-rank-lower-bound, tungsten-lang/tungsten, openai/math.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: v3 vom 12.10.2026, keine neuere Fassung gesehen. arXiv:2609.22054: v1.
- fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, wcgbg/tensor-rank-lower-bound `9db3d215`: alle unverändert gegenüber Wache S2-58. In openai/math kein ⟨n,2,m⟩.
- Neue Arbeiten cs.CC seit dem letzten Eintrag (alphaXiv ab 10.10.2026): nur 9/4-Expositionen und 3×3-Arbeiten, nichts zu ⟨n,2,m⟩.

### Einschränkungen

arXiv, Google Scholar, Semantic Scholar, MathOverflow und FMM-Lille vom Proxy per curl gesperrt; arXiv-Listings nicht Seite für Seite, Scholar-Zitationslisten nicht abgefragt, MathOverflow nur über Suchmaschine (kein Treffer). caisc2026 nicht lesbar (JavaScript). Keine Vollständigkeit garantiert.

---

## 25.11.2026, Angabe von Justus (the repository owner) zu einer unabhängigen Recherche

Nach Angabe von Justus in seiner Nachricht vom 25.11.2026, 23:08 UTC: Eine unabhängige Recherche mit Gemini Deep Research vom 25.11.2026 fand ebenfalls keinen Beweis für R(⟨4,2,4⟩) ≥ 26. Der Bericht liegt nicht im Repo. Nicht abgedeckt waren dort ECCC, Zenodo, Zulip und MathOverflow.

Eingetragen als Angabe von Justus, von diesem Thread nicht nachgeprüft. Status: behauptet.

---

## 26.11.2026 (Beginn der Sitzung, vor Runde 1 der Stufe 4)

Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-rz4lhh` (Start-Commit `7aaa039`). Vollständiges wörtliches Suchprotokoll: [WACHE-2026-11-26.md](WACHE-2026-11-26.md). Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** kein Beweis von R(⟨3,2,7⟩) ≥ 35 (alle Permutationen, jeder Körper) und kein Verfahren mit 34 Multiplikationen. Die Ranglisten FMM-Lille-Digest (Stand 24.11.2026), Perminov (16.11.2026), Perminovs `known_ranks.cpp` und Lacelles Katalog führen ⟨2,3,7⟩ einheitlich mit 35. Bester veröffentlichter Stand: untere Schranke 34 über beliebigen Körpern (Yang26 v3), obere Schranke 35 (HK71). Abbruchregel 3 greift nicht. Status: behauptet.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: keine neue Fassung gefunden (letzte bekannte v3 vom 12.10.2026). arXiv:2609.22054: keine neue Fassung gefunden (v1). arXiv-Seiten selbst gesperrt, Befund aus Websuche und alphaXiv.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien oder Verzeichnisse in `preprints/`.
- Neue Arbeiten seit dem letzten Eintrag (alphaXiv ab 20.11.2026): neu 2611.34814, 2611.34052, 2611.34664, alle ohne Bezug zu ⟨n,2,m⟩ oder zu Rangschranken fester Formate.

### Nebenergebnis: Verfahren mit 35 für ⟨2,3,7⟩

- **Perminov**, github.com/dronperminov/FastMatrixMultiplication, Commit `f70078cd`, `schemes/results/ZT/2x3x7_m35_ZT.json`: 35 Produkte, Koeffizienten aus {−1, 0, 1}, Lizenz **MIT**. Übernahme nach 11.3 möglich, mit Eintrag in `lit/LIZENZEN.md`. Kein Originalverfahren von HK71, sondern eines gleicher Länge.
- **Lacelle**, github.com/solven-eu/matmulcatalog, Commit `5ed2ee97`, `src/main/resources/schemes/constructed/section7/2x3x7-r35-hk71-d048b18.json`: konstruktive HK-Fassung, laut Datei gültig über 𝔽₂, 𝔽₃, ℤ, ℚ, ℝ, ℂ. **Keine Lizenz**, also keine Kopie.
- FMM-Lille 2x3x7.html (⟨2×3×7:35⟩) nicht erreichbar.

Nichts davon nachgerechnet. Status: behauptet.

### Einschränkungen

arXiv, FMM-Lille und die GitHub-REST-API für fremde Repos aus der Umgebung gesperrt. Keine Durchsicht der cs.CC-Listen Seite für Seite, kein Scholar, MathOverflow, ECCC oder Zenodo. Keine Vollständigkeit garantiert.

---

## 26.11.2026 (Beginn der Sitzung, vor Runde 3 der Stufe 4)

Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-t2kvsv` (Start-Commit `8468ba8`). Vollständiges wörtliches Suchprotokoll: [WACHE-2026-11-26-R3.md](WACHE-2026-11-26-R3.md). Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** kein Beweis von R(⟨3,2,7⟩) ≥ 35 (alle Permutationen, jeder Körper), kein Verfahren mit 34 Multiplikationen, keine neue Schranke für das Format. Bester veröffentlichter Stand unverändert: untere Schranke 34 (Yang26 v3), obere Schranke 35 (HK71). Abbruchregel 3 greift nicht. Status: behauptet.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393 und arXiv:2609.22054: keine neue Fassung gefunden (v3 bzw. v1). Befund aus Websuche und alphaXiv, arXiv selbst gesperrt.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien oder Verzeichnisse in `preprints/`.
- Neue Arbeiten (alphaXiv ab 24.11.2026): nichts nach dem 25.11.2026 im Index; einzige bisher nicht genannte Arbeit 2611.31807 (rangerhaltende lineare Abbildungen), ohne Bezug.

### Erneuter Versuch der gesperrten Quellen

arXiv (Abstract-, Listen-, API- und OAI-Seiten), FMM-Lille sowie Scholar, Semantic Scholar, ECCC, Zenodo und MathOverflow: weiter Code 000. GitHub-REST-API für fremde Repos: weiter 403, auch über `gh api`. Rechner von Justus: nicht verbunden. Erreichbar: GitHub über git, raw.githubusercontent.com, alphaXiv-Werkzeug, Websuche, GitHub-Codesuche. Die Ranglisten (FMM-Lille-Digest, Perminov, Lacelle, Kauers) haben denselben Commit wie heute früh und führen ⟨2,3,7⟩ weiter mit 35.

### Einschränkungen

Keine Vollständigkeit garantiert, kein Durchgang der cs.CC-Listen, sehr neue Einreichungen eventuell noch nicht indexiert.

---

## 26.11.2026 (vor Runde 4 der Stufe 4)

Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-o46ufv` (erster Commit `c422348`). Vollständiges wörtliches Suchprotokoll: [WACHE-2026-11-26-R4.md](WACHE-2026-11-26-R4.md). Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage. Anlass: Die Umgebung lässt nach Angabe des repository owner seit 26.11.2026 arxiv.org, fmm.univ-lille.fr, eccc.weizmann.ac.il, zenodo.org, mathoverflow.net und api.semanticscholar.org durch.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** kein Beweis von R(⟨3,2,7⟩) ≥ 35 (alle Permutationen, jeder Körper), kein Verfahren mit 34 Multiplikationen, keine neue Schranke für das Format. Bester veröffentlichter Stand unverändert: untere Schranke 34 (2609.14393 v3), obere Schranke 35 (HK71). Die FMM-Lille-Haupttabelle (Stand 24.11.2026) führt das Format in allen Einträgen mit 35. Abbruchregel 3 greift nicht. Status: behauptet.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v1 13.09., v2 28.09., v3 12.10.2026, keine neue Fassung. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien oder Verzeichnisse in `preprints/`.
- cs.CC direkt gelesen (Liste vom 26.11.2026 und Wochenliste ab 20.11.2026, 64 Einträge, dazu 10 Ersetzungen): keine Arbeit zu ⟨n,2,m⟩ oder zur Rangschranke eines festen Formats. arXiv-API-Suchen über alle Kategorien ebenfalls ohne neuen Treffer.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API, OAI) | ja |
| fmm.univ-lille.fr (2x3x7.html und Haupttabelle) | ja |
| eccc.weizmann.ac.il | ja, nur mit Browser-Kennung im User-Agent |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | durchgelassen, ohne Schlüssel meist 429 (2 von 9 Anfragen beantwortet) |
| Google Scholar | nein |
| GitHub-REST-API für fremde Repos | nein (403); git und raw.githubusercontent.com ja |

### Einschränkungen

Keine Vollständigkeit garantiert. Semantic-Scholar-Stichwortsuche unbeantwortet. Von Zenodo und MathOverflow nur die neuesten zehn Treffer je Anfrage gesichtet.

---

## 26.11.2026 (vor Beginn von Stufe 5)

Auftrag S5-LW. Durchgeführt am 26.11.2026 zwischen 14:36 und 14:50 UTC; maßgeblich sind die Git-Zeitstempel der Commits auf dem Zweig `claude/project-thread-phlypo`. Vollständiges Suchprotokoll: [WACHE-2026-11-26-S5.md](WACHE-2026-11-26-S5.md). Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** kein Beweis von R(⟨3,2,7⟩) ≥ 35, kein Verfahren mit 34 Multiplikationen, keine Veröffentlichung der unteren Schranke 26 für ⟨4,2,4⟩ durch Dritte, kein Eintrag im Register Palomar zu ⟨4,2,4⟩, ⟨3,2,6⟩ oder ⟨3,2,7⟩ (soweit über die Archiv-Kopien feststellbar). Abbruchregel 3 greift nicht. Status: behauptet.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien oder Verzeichnisse in `preprints/`.
- cs.CC: seit Wache R4 keine neue Tagesliste; arXiv-API-Suchen ohne neuen Treffer.
- Register Palomar: palomar-registry.org und alle Unterdomains gesperrt. Ersatzweise die 1155 öffentlichen Archiv-Kopien eingereichter Repos (Organisation PalomarArchive) und die GitHub-Codesuche nach `formalization.yaml` durchgesehen: Zur Matrixmultiplikation nur ⟨3,3,3⟩ ≥ 21, ω ≤ 9/4 (zweimal), ⟨9,10,11⟩ ≤ 640, ⟨9,11,11⟩ ≤ 708. Nichts zu ⟨n,2,m⟩.

### Sonst neu

- solven-eu/matmulcatalog neu auf `409563ec`: Import neuer Verfahren, für ⟨2,3,7⟩ weiter nur Rang 35, für ⟨2,4,4⟩ nur 26.
- Zenodo 24561737 (26.11.2026): Verfahren mit Rang 32 für ⟨2,4,5⟩ mit Koeffizienten in ½ℤ hat kein 2-adisch ganzzahliges Äquivalent. Betrifft 4×2×5, kein Ziel von Stufe 5.
- ECCC TR26-346 ohne Bezug.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, API) | ja |
| fmm.univ-lille.fr | ja |
| eccc.weizmann.ac.il | ja, nur mit Browser-Kennung (ohne: `curl: (52) Empty reply from server`) |
| zenodo.org, mathoverflow.net | ja |
| api.semanticscholar.org | gedrosselt (429), Zitier-Abfrage beantwortet |
| palomar-registry.org, www.palomar-registry.org, data.palomar-registry.org, palomarregistry.org | nein: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)` bzw. `curl: (56) CONNECT tunnel failed, response 403`; über http `curl: (6) Could not resolve host: palomar-registry.org` |
| github.com/PalomarRegistry (Organisationsseite und -API) | nein: 403 „This GitHub API path is not available: sessions are bound to their configured repositories.“ Die öffentlichen Repos PalomarPolicy, PalomarSubmission, PalomarReviewer, PalomarWeb und PalomarArchive sind über git und die GitHub-Suche lesbar |
| Google Scholar | nein |

Offenlegung: Ein einzelner GET ohne Daten an `https://submit.palomar-registry.org/` lief versehentlich in der Erreichbarkeitsschleife mit und wurde vom Proxy abgewiesen (403). Nichts angezeigt, nichts abgesendet, nicht wiederholt.

### Einschränkungen

Register Palomar nur mittelbar geprüft. Keine Vollständigkeit garantiert.

---

## 29.11.2026 (zu Beginn von Stufe 6)

Auftrag S6-LW (Rolle Literaturwächter), außerhalb der Runden. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-9hmwc2` (Ausgangspunkt `45a9c02`). Das wörtliche Suchprotokoll steht in diesem Eintrag, weil der Auftrag nur `lit/WACHE.md` freigibt. Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage.

Vergleichsstand aus den letzten Einträgen: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, cs.CC zuletzt direkt gelesen am 26.11.2026.

### Suchprotokoll

Alle Abfragen am 29.11.2026 ab 08:23 UTC aus der Umgebung des Threads, mit curl über den Proxy der Umgebung, ohne geänderte Browser-Kennung.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten**

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB)“, „[v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB)“, „[v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. fallnlove/mm325_proof und weitere Repos (über git, nicht über die REST-API)**

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber letztem Stand |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | unverändert |
| dronperminov/FastMatrixMultiplication | `f70078cd9d1674cbc9c27e71011d4d6dff771d40` | unverändert |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `4a63ff16e773b190b96f4ea067d9ffb7867e4b49` | neu (zuletzt `409563ec`) |

solven-eu/matmulcatalog: `git fetch --filter=blob:none --shallow-since=2026-11-25 … HEAD`, dann `git log` und `git diff --stat 409563ec..4a63ff1`. Zwei neue Commits: `0966ca5` (26.11.2026 14:45 UTC, „Regenerate docs/*.json + upstream comparison reports“) und `4a63ff1` (28.11.2026 21:04 UTC, „Sync reference catalogs + import upstream schemes [skip ci]“). Geändert nur `docs/catalog.json` und `references/catalogs/upstream-repo-ranks.json`, keine neue Verfahrensdatei mit 2x3x7 oder einer Permutation im Namen. In `docs/catalog.json` (Stand `4a63ff1`) stehen zum Format fünf Einträge, alle mit Rang 35: `bud-bases/section7/2x3x7-r35-perminov_serbase_Q-6b81da2.json` (Q, R, C), `known/section7/2x3x7-r35-perminov_cr99_cn140_ZT_reduced-44379d2.json`, `known/section7/2x3x7-r35-perminov_ZT_v2-129ebee.json`, `constructed/section7/2x3x7-r35-hk71-d048b18.json`, `derived/section7/7x2x3-r35-derived-b590361.json` (je F2, F3, Z, Q, R, C), jeweils mit `"fmm_lille": {"best_rank": 35, …}`. `upstream-repo-ranks.json` enthält keine Zeile zu 2x3x7.

**3. openai/math**

HEAD `3344da59` wie im letzten Eintrag. Damit keine neuen Commits, keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`. Nach dem letzten Eintrag steht dort nichts zu ⟨n,2,m⟩.

**4. cs.CC und arXiv-Suche**

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Thursday, 26 November 2026“ (7 neue, 10 Querlistungen, 10 Ersetzungen). Diese Liste war schon Gegenstand der Wache R4 vom 26.11.2026. Seither keine neue Tagesliste.
- `curl -s "https://arxiv.org/list/cs.CC/recent?skip=0&show=500"` → 200, Tage 26., 25., 24., 23. und 20.11.2026 (17, 13, 14, 11, 9 Einträge, 64 zusammen), gleiche Zählung wie in Wache R4.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=submittedDate&sortOrder=descending&max_results=6` (über http zuerst 301, dann über https 200):
  - `cat:cs.CC AND abs:"tensor rank"`: neuester Treffer 2611.01055 (31.10.2026), danach 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179. Nichts Neues.
  - `cat:cs.CC AND abs:"matrix multiplication"`: 2611.34814 und 2611.34664 (25.11.2026), 2611.09764, 2611.09716, 2611.07786, 2611.06608. Alle schon in früheren Wachen genannt oder ohne Bezug.
  - `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"`: 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092. Nichts zu ⟨n,2,m⟩.
  - `abs:"tensor rank" AND abs:"matrix multiplication"` (alle Kategorien): 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2. Nichts Neues.
  - `all:"2x3x7" OR all:"3x2x7" OR all:"2x7x3"`: kein Treffer.
- Dieselbe API mit `sortBy=lastUpdatedDate&max_results=8`:
  - `abs:"matrix multiplication" AND abs:rank`: neueste 2611.34814, 2611.34664 (25.11.), 2611.31963, 2611.31869, 2611.31155 (3×3, Rang 23), 2602.21797v2 (Ersetzung 23.11.), 2611.25826, 2610.27508v3. Kein Bezug zu ⟨n,2,m⟩.
  - `ti:"matrix multiplication"`: 2601.07508v3, 2609.39816v2, 2611.31937 (alle 24.11.), 2602.21797v2, 2611.30275, 2405.06121v3, 2611.07622v2, 2610.42012v2. Kein Bezug.

**5. Register Palomar**

- `curl -sS https://palomar-registry.org/` → `curl: (56) CONNECT tunnel failed, response 403`
- `curl -sS https://www.palomar-registry.org/` → dasselbe
- `curl -sS https://data.palomar-registry.org/recent.json` → dasselbe; mit `-v`: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)`
- `curl -sS "https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000064&version=1"` → dasselbe

Das Register war nicht erreichbar. Nach dem Auftrag kein Ausweichen auf Umwege; die Archiv-Kopien bei GitHub (Wache S5) wurden diesmal nicht durchgesehen. Der projekteigene Eintrag PALOMAR-2026-11-26-000064 (4×2×4) ist nach Angabe von Justus registriert (LOG.md, 29.11.2026); gesehen hat ihn dieser Thread nicht.

**6. FMM-Lille**

- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`. Überschrift „Description of fast matrix multiplication algorithm: ⟨2×3×7:35⟩“, Zerlegung ⟨2×3×7:35⟩ = ⟨2×3×3:15⟩ + ⟨2×3×4:20⟩.
- `curl -s https://fmm.univ-lille.fr/` → 200, `Last-Modified: Tue, 24 Nov 2026 12:04:40 GMT` (wie in Wache R4). Zeile `id="2x3x7"`: fast_tensor_rank 35, classical_tensor_rank 42.

**7. Weitere Quellen (nicht im Auftrag verlangt)**

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest`: `"matrix multiplication" AND rank` → 200, neueste 24645022 (29.11.), 24631521 (28.11., Storm, „Unit-ZERO … Exact Matrix-Multiplication Constructions“, Beschreibung gelesen: Strassen-Atome und ein rationales Verfahren mit 48 Produkten, kein Bezug), 24616008, 24539185, 24404332 (4×4), weiter ältere. `"2x3x7" OR "3x2x7" OR "2x7x3"` → 0 Treffer. `"tensor rank" AND "lower bound"` → 27 Treffer, neueste 24645831 (29.11., „The rank of 4×4 matrix multiplication over F2 is at least 35“), 24642439, 24629394, 24612511, 24583539; kein Bezug zu ⟨n,2,m⟩.
- ECCC: `curl -s https://eccc.weizmann.ac.il/reports/` ohne Browser-Kennung → `000`. Ein Abruf mit Browser-Kennung wurde von der Freigabeprüfung der Umgebung abgelehnt und nicht wiederholt. ECCC ist deshalb nicht gesichtet.
- MathOverflow und Semantic Scholar: nicht abgefragt.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** kein Beweis von R(⟨3,2,7⟩) ≥ 35 (in keiner Permutation, über keinem Körper), kein Verfahren mit 34 Multiplikationen, keine Bestimmung des Rangs. FMM-Lille (Haupttabelle Stand 24.11.2026 und 2x3x7.html) und solven-eu/matmulcatalog (`4a63ff1`, 28.11.2026) führen das Format weiter mit 35. Bester veröffentlichter Stand unverändert: untere Schranke 34 (2609.14393 v3), obere Schranke 35 (HK71). Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen; das Register Palomar war nicht erreichbar. Status: behauptet.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien oder Verzeichnisse in `preprints/`.
- cs.CC: seit der Liste vom 26.11.2026 keine neue Tagesliste; arXiv-API-Suchen ohne neuen Treffer zu ⟨n,2,m⟩ oder zu einer Rangschranke eines festen Formats ⟨n,2,m⟩.
- Register Palomar: nicht erreichbar (palomar-registry.org, www.palomar-registry.org, data.palomar-registry.org am Proxy gesperrt). Nicht geprüft.
- FMM-Lille 2x3x7: erreichbar, ⟨2×3×7:35⟩ unverändert.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja |
| zenodo.org (API) | ja |
| palomar-registry.org, www.palomar-registry.org, data.palomar-registry.org | nein: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)` |
| eccc.weizmann.ac.il | ohne Browser-Kennung nein (`000`); mit Browser-Kennung nicht versucht, weil von der Freigabeprüfung der Umgebung abgelehnt |
| mathoverflow.net, api.semanticscholar.org, Google Scholar | nicht abgefragt |

### Einschränkungen

Keine Vollständigkeit garantiert. Register Palomar und ECCC nicht gesichtet. Von Zenodo nur die neuesten Treffer je Anfrage gesichtet. Sehr neue Einreichungen bei arXiv erscheinen erst mit der nächsten Tagesliste.

### Nachtrag S6-LW-N: Register Palomar

Auftrag S6-LW-N (Rolle Literaturwächter), Nachtrag nur zum Punkt Register Palomar, nachdem Justus die Domains freigegeben hat (Nachricht 29.11.2026, 08:35 UTC). Zweig `claude/project-thread-mwgqyf`, Ausgangspunkt `21137a7`. Zeiten aus den Git-Zeitstempeln. Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl über den Proxy der Umgebung, ohne geänderte Browser-Kennung. Kein Formular, keine Anmeldung, keine Einreichung, kein Aufruf von submit.palomar-registry.org.

#### Suchprotokoll (ab 08:36 UTC)

**1. Erreichbarkeit**

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte, `text/html`. Startseite „Palomar — Lean-verified mathematics“, „Registry of Lean-verified mathematics“. Die Liste lädt per JavaScript; Verweise auf `https://data.palomar-registry.org/recent.json`, `…/feed.xml`, `/llms.txt`.
- `curl -sS https://www.palomar-registry.org/` → `curl: (56) CONNECT tunnel failed, response 403`; mit `-v`: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)`. Weiter gesperrt, kein Umweg genommen.
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 454432 Byte, `application/json`. `schema_version` 2, 200 Einträge, von PALOMAR-2026-11-29-000049 bis PALOMAR-2026-11-27-000058, `published_at` von 2026-11-27T18:23:25Z bis 2026-11-29T08:27:50Z. Der Eintrag PALOMAR-2026-11-26-000064 steht nicht (mehr) in dieser Liste, weil sie nur die 200 neuesten enthält.
- `curl -sS https://palomar-registry.org/llms.txt` → 200, 3589 Byte. Nennt die Such-Schnittstelle `https://data.palomar-registry.org/api/v1/results` (Parameter `q`, `arxiv`, `msc`, `id`, `cursor`, höchstens 25 Einträge je Antwort) und die Pfade `/versions/<ID>.json` und `/entries/<ID>-vN.json`.
- `curl -sS https://data.palomar-registry.org/feed.xml` → 200, 291009 Byte, 200 `<item>`, `lastBuildDate` „Sun, 29 Nov 2026 08:27:50 +0000“. Enthält PALOMAR-2026-11-26-000064 nicht.

**2. recent.json durchsucht**

Alle 200 Einträge (Titel, Zusammenfassung, Satznamen, Klassifikation) mit dem regulären Ausdruck `matri|tensor|strassen|bilinear|3x2x7|2x3x7|2x7x3|3,2,7|matmul` (ohne Groß-/Kleinschreibung). Treffer nur auf „matri…“ oder „tensor“ in fachfremdem Zusammenhang, darunter PALOMAR-2026-11-28-000095 „Generic Rank of Complex Cubic Tensors (Lickteig 1985) in Lean 4“. Kein Eintrag zur Matrixmultiplikation, keiner zu ⟨3,2,7⟩.

**3. Such-Schnittstelle `https://data.palomar-registry.org/api/v1/results?q=<q>`** (alle 200; `totals` jeweils `{"results": 1674, "projects": 1269}`)

| q | Treffer (ID, Version, Titel gekürzt) |
|---|---|
| `matrix multiplication` | 17, ohne `next`: 2026-11-26-000064 v1 „The tensor rank of 4x2x4 matrix multiplication is 26 over every field“; 2026-11-21-000007 v2 (planar separator); 2026-11-21-000018 v1 „Strassen's algorithm, inversion in O(M(n)) …“; 2026-11-14-000019 (so(3,1)); 2026-11-14-000006 „Multiplying 9 × 11 by 11 × 11 matrices with 708 multiplications“; 2026-11-14-000005 „Multiplying 9 × 10 by 10 × 11 matrices with 640 multiplications“; 2026-11-02-000018; 2026-10-28-000017 (Set Cover, tensor powers); 2026-10-22-000030; 2026-10-15-000017; 2026-10-13-000009 „A lower bound of 21 for 3 × 3 matrix multiplication over every field“; 2026-10-11-000007 „omega at most 9/4 over every ring“; 2026-10-08-000005 „exponent at most 9/4 over arbitrary fields“; 2026-10-07-000007 „LeanMMBound: … below 2.3710449“; 2026-09-30-000014 (red-blue pebble game); 2026-09-02-000004; 2026-09-01-000006 |
| `tensor rank` | 17: zusätzlich zu den obigen u. a. 2026-11-28-000095 (Lickteig), 2026-11-27-000017, 2026-11-21-000005, 2026-11-16-000011, 2026-11-10-000007; nichts zu ⟨n,2,m⟩ außer 2026-11-26-000064 |
| `matrix multiplication rank` | 11, Teilmenge der ersten Zeile |
| `bilinear complexity` | 2026-09-21-000005 v2 (Boolesche Polynommultiplikation), 2026-10-17-000016, 2026-10-13-000009 |
| `border rank` | 2026-10-28-000017, 2026-10-13-000009, 2026-09-20-000012 |
| `Strassen` | 2026-11-21-000018, 2026-10-28-000017, 2026-10-28-000015 |
| `3x2x7`, `2x3x7`, `2x7x3` | je 0 Treffer |
| `3 x 2 x 7`, `3×2×7`, `2 × 3 × 7`, `⟨3,2,7⟩`, `n x 2 x m` | je 0, Meldung „Enter a searchable word; common words are ignored.“ |
| `35 multiplications`, `34 multiplications`, `rectangular matrix multiplication` | je 0 |
| `MatMulRank`, `Hopcroft Kerr`, `multiplications lower bound` | je nur 2026-11-26-000064 |
| `matmul` | 2026-11-26-000064, 2026-09-30-000014 |
| `multiplication tensor` | 10, nur schon genannte oder fachfremde |
| `tensor rank lower bound` | 7, nur schon genannte |
| `rank 35` | 2026-11-21-000005, 2026-10-19-000002 (beide fachfremd) |

Dieselbe Schnittstelle mit `msc=<Code>`: `68Q17` → 22 Einträge ohne `next`, zur Matrixmultiplikation nur 2026-11-26-000064, 2026-10-13-000009, 2026-10-08-000005, 2026-10-07-000007, 2026-09-30-000014. `15A69` → 12, dieselben wie oben. `68W30` → 6, darunter 2026-11-14-000005/-000006. `68Q25` → erste Seite mit 25 Einträgen und `next` (nicht weiter verfolgt, siehe Punkt 5).

**4. Eigener Eintrag PALOMAR-2026-11-26-000064 im Rohtext** (Abfragen 08:37 UTC)

- `curl -sS https://data.palomar-registry.org/versions/PALOMAR-2026-11-26-000064.json` → 200, 332 Byte: eine Version, `"path": "entries/PALOMAR-2026-11-26-000064-v1.json"`, `"status": "registered"`, `"title": "The tensor rank of 4x2x4 matrix multiplication is 26 over every field"`, `"version": 1`.
- `curl -sS https://data.palomar-registry.org/entries/PALOMAR-2026-11-26-000064-v1.json` → 200, 15173 Byte, `schema_version` 5. Wörtlich aus dem Rohtext:
  - `"status": "registered"`, `"version": 1`, `"first_registered_on": "2026-11-26"`
  - `"registered_at": "2026-11-26T23:15:51Z"`
  - `"verification"`: `"verified_at": "2026-11-26T22:26:12Z"`, `"repository": "PalomarRegistry/PalomarSubmission"`, `"run_id": 45904241069`, `"workflow_run_attempt": 1`, Kerne `nanoda` und `con-ron`
  - `"challenge_render"`: `"rendered_at": "2026-11-26T22:45:59Z"`
  - `"review"`: `"outcome": "neutral"`, `"reviewed_at": "2026-11-26T23:11:57Z"`, `"reviewer_models": ["codex:gpt-6-sol"]`, `"warnings": []`
  - `"preservation"`: `"archive_owner": "PalomarArchive"`, `"archived_at": "2026-11-26T23:16:12Z"`, Archiv-Repo `PalomarArchive/Justus42--matmul-rank-n2m--2ed839fcfc64`
  - `"source"`: `"repository": "Justus42/matmul-rank-n2m"`, `"commit": "53e9608398bbeaaa7b9306d5b732f23ff6997171"`, `"project_path": "lean"`, Lizenz `Apache-2.0`
  - `"formalization"`: `"theorem_names": ["MatMulRank.rank_four_two_four_eq_26"]`, `"challenge_path": "lean/MatMulRank/Challenge.lean"`, `"solution_path": "lean/MatMulRank/Solution.lean"`, `"lean_toolchain": "leanprover/lean4:v4.36.0"`, `"permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]`
  - `"trust"`: `"level": "high"`, `"reasons": []`, `"challenge_lines": 97`
  - `"classification"`: arXiv `cs.CC`, `math.AG`, `math.RA`; MSC `68Q17`, `15A69`, `14N07`
  - `"submission"`: `"authorization": {"relationship": "maintainer"}`
- `curl -sS "https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-11-26-000064"` → 200, ein Eintrag, `"published_at":"2026-11-26T23:15:51Z"`, `"abbreviated": false`.
- Die Zeichenfolge `23:18` kommt in keiner der drei Antworten und nicht in `feed.xml` vor. Ein Feld mit dem Wert 23:18:25 steht im Rohtext nicht.
- `curl -sS "https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000064&version=1"` → 200, 2386 Byte, nur die Hülle „Reading registry entry…“ (Inhalt lädt per JavaScript), ohne Daten des Eintrags.

**5. Gesamtes Register über die Such-Schnittstelle**

`curl -sS https://data.palomar-registry.org/api/v1/results` ohne Filter, dann den `next`-Verweisen gefolgt (`?cursor=…`): 67 Seiten, 1675 Einträge, alle IDs verschieden (`totals` auf der ersten Seite `{"results": 1675, "projects": 1270}`, `revision` 1556; ein Eintrag mehr als bei den Abfragen unter 3). Ein Eintrag war gekürzt (`"abbreviated": true`): PALOMAR-2026-11-27-000016; dessen Volltext `…/entries/PALOMAR-2026-11-27-000016-v1.json` (200, „Tensor stability and flat orthogonal optimization“) ohne Bezug.

Über alle 1675 Einträge zwei reguläre Ausdrücke (ohne Groß-/Kleinschreibung):
- Fach: `matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|<d,d,d>|⟨d,d,d⟩|(d,2,d)|d x d x d` (auch mit ×). Treffer zur Matrixmultiplikation: 2026-11-26-000064 (4×2×4), 2026-11-21-000018 (Strassen), 2026-11-14-000006 (9×11×11 ≤ 708), 2026-11-14-000005 (9×10×11 ≤ 640), 2026-10-28-000017, 2026-10-13-000009 (3×3 ≥ 21), 2026-10-11-000007 und 2026-10-08-000005 (ω ≤ 9/4), 2026-10-07-000007 (ω < 2.3710449), 2026-09-30-000014 (I/O-Schranken), 2026-09-01-000006. Sonst nur fachfremd: 2026-11-29-000023 („2 x 2 x 2“ bei Gitterfärbungen), 2026-11-28-000095 (Lickteig), 2026-11-26-000003 („(3, 2, 3)“ bei Booleschen Funktionen), 2026-10-28-000015.
- Format: jede Anordnung von 3, 2, 7 mit `x`, `×` oder Komma als Trenner. Treffer nur 2026-11-29-000005 und 2026-10-17-000018, beide „2, 3, 7“ als Dreiecksgruppe bzw. Graphentheorie, ohne Bezug zur Matrixmultiplikation.

#### Befund

Im Register steht kein Eintrag zu ⟨3,2,7⟩ in irgendeiner Schreibweise: keine untere Schranke 35, kein Verfahren mit 34, keine Bestimmung des Rangs. Zu einem Format ⟨n,2,m⟩ steht dort nur der projekteigene Eintrag PALOMAR-2026-11-26-000064 (4×2×4). Die Einträge zur Matrixmultiplikation sind die unter 5 genannten. Für den eigenen Eintrag zeigt der Rohtext `"registered_at": "2026-11-26T23:15:51Z"` und in der Such-Schnittstelle `"published_at":"2026-11-26T23:15:51Z"`; der Wert 23:18:25 UTC kommt im Rohtext nicht vor.

Für die Abbruchregel 3: Was das Register zeigt, enthält keinen Eintrag, der das Ziel zu ⟨3,2,7⟩ löst. Den Status setzt der Orchestrator.

#### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| palomar-registry.org (Startseite, llms.txt, assets/app.js, entry.html) | ja (200) |
| data.palomar-registry.org (recent.json, feed.xml, api/v1/results, versions/, entries/) | ja (200) |
| www.palomar-registry.org | nein: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)` |
| submit.palomar-registry.org | nicht abgefragt (nach Auftrag ausgeschlossen) |

#### Einschränkungen

Gelesen wurde nur, was die Schnittstelle zum Stand `revision` 1556 (29.11.2026, zwischen 08:37 und 08:39 UTC) liefert: je ID die neueste aktive Version. Ältere Versionen fremder Einträge und zurückgezogene Einträge sind nicht durchgesehen. Die Suche über reguläre Ausdrücke erfasst nur die von der Schnittstelle gelieferten Felder (Titel, Zusammenfassung, Autoren, Satznamen, Klassifikation), nicht die Lean-Quellen der Einträge.

## 29.11.2026 (zu Beginn von Stufe 7)

Auftrag S7-LW (Rolle Literaturwächter), außerhalb der Runden. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-bjpgqc` (Ausgangspunkt `2ad75cc`). Das wörtliche Suchprotokoll steht in diesem Eintrag, weil der Auftrag nur `lit/WACHE.md` freigibt. Ausführender Thread meldet als Modellbezeichnung claude-opus-5-5. Keine Subagenten, keine Abruf-Agenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne geänderte Browser-Kennung. Kein Formular, keine Anmeldung, keine Einreichung.

Vergleichsstand aus den Einträgen vom 29.11.2026 (S6-LW und Nachtrag S6-LW-N): arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, solven-eu/matmulcatalog `4a63ff16`, cs.CC-Tagesliste vom 26.11.2026, Register Palomar Stand `revision` 1556.

Zusätzlich zu Abschnitt 7 hat der Auftrag verlangt, auf neue Arbeiten zu unteren Schranken für ⟨3,2,m⟩ oder ⟨n,2,m⟩ und zu R(⟨3,2,7⟩) zu achten. Die Literaturfrage 4 der Stufe 7 (Rangprofile) ist nicht Gegenstand dieser Wache.

### Suchprotokoll

Alle Abfragen am 29.11.2026 ab 14:00 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (14:00 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB)“, „[v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB)“, „[v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. Repos über git (nicht über die REST-API)**

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber letztem Stand |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | unverändert |
| dronperminov/FastMatrixMultiplication | `f70078cd9d1674cbc9c27e71011d4d6dff771d40` | unverändert |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `b6f31a8763b71b0e71ee1d26eea4ef77204abd30` | neu (zuletzt `4a63ff16`) |

solven-eu/matmulcatalog: `git clone --filter=blob:none --no-checkout --shallow-since=2026-11-27`, dann `git log` und `git diff --stat 4a63ff1 HEAD`. Ein neuer Commit: `b6f31a8` (29.11.2026 12:05 UTC, „Sync reference catalogs + import upstream schemes [skip ci]“). Geändert nur `references/catalogs/fmm-lille-catalog.json` (33 Zeilen hinzu, 33 weg). Die geänderten Einträge betreffen die Formate 4×11×15 bis 4×11×32, 4×12×12, 11×16×31, 11×16×32, 11×17×17, 11×18×21 bis 11×18×23, 7×22×30 bis 7×22×32, 8×22×30 bis 8×24×24 (Ränge gesenkt, etwa ⟨4×11×16⟩ von 480 auf 477, Quelle „Sidebottom 2026“). Kein Format mit einer 2 unter den geänderten Einträgen, keine Zeile zu 2x3x7.

**3. openai/math**

HEAD `3344da59` wie im letzten Eintrag. Damit keine neuen Commits, keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`.

**4. cs.CC und arXiv-Suche** (ab 14:00 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Thursday, 26 November 2026“ (7 neue, 10 Querlistungen, 10 Ersetzungen). Seit der Wache S6-LW keine neue Tagesliste (27.11. ohne Ankündigung, dann Wochenende).
- `curl -s "https://arxiv.org/list/cs.CC/recent?skip=0&show=500"` → 200, Tage 26., 25., 24., 23. und 20.11.2026 (17, 13, 14, 11, 9 Einträge), gleiche Zählung wie in S6-LW.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 54 | 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179, 2607.02241v2, 2605.21738v2 | wie S6-LW |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 252 | 2611.34814, 2611.34664 (25.11.), 2611.09764, 2611.09716, 2611.07786, 2611.06608, 2611.05082, 2611.04680 | wie S6-LW |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 90 | 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363, 2606.03975 | wie S6-LW |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 31 | 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2, 2603.07280v11, 2602.11975 | wie S6-LW |
| `all:"2x3x7" OR all:"3x2x7" OR all:"2x7x3"` | submittedDate | 0 | – | – |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 325 | 2611.34814, 2611.34664, 2611.31963, 2611.31869, 2611.31155, 2602.21797v2, 2611.25826, 2610.27508v3 | wie S6-LW |
| `ti:"matrix multiplication"` | lastUpdatedDate | 660 | 2601.07508v3, 2609.39816v2, 2611.31937, 2602.21797v2, 2611.30275, 2405.06121v3, 2611.07622v2, 2610.42012v2 | wie S6-LW |

Zusätzliche Anfragen für Stufe 7 (⟨3,2,m⟩, ⟨n,2,m⟩, Rangschranken), gleiche Schnittstelle, sortBy=lastUpdatedDate:

| q | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|
| `abs:"(n,2,m)" OR abs:"n x 2 x m" OR abs:"(3,2,m)" OR abs:"3 x 2 x m"` | 292 | 2611.34661, 2611.33216, 2505.14865v4, 2611.26732, 2611.20832, 2609.16914v2, 2611.20275, 2611.17484 | Phrasensuche greift nicht genau (Klammern und „x“ werden zerlegt), alle Treffer fachfremd |
| `abs:"rectangular matrix multiplication" AND abs:"lower bound" AND abs:rank` | 0 | – | – |
| `abs:"bilinear complexity" AND abs:"lower bound"` | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | nichts Neues |
| `abs:"substitution method" AND abs:"matrix multiplication"` | 5 | 2610.11823v3 (3×3 über F_2 ist 23, Ersetzung 19.10.), 2209.11040, 1705.09652, 1608.07486, 1601.08229 | nichts zu ⟨n,2,m⟩ |
| `abs:"Hopcroft" AND abs:"Kerr"` | 3 | 2609.14393v3, 2609.22054, 1209.2184 | nichts Neues |
| `au:Tsyganov OR au:Shitov` | 233 | acht Einträge zu Euclid DR1 (Astronomie) | kein neuer Eintrag zur Matrixmultiplikation |
| `au:Yang AND abs:"matrix multiplication"` | 131 | 2609.39816v2, 2611.32057, 2611.21049, 2611.18972, 2611.18275, 2611.08399, 2611.02154, 2610.20678v2 | keine neue Arbeit von J. Yang zu ⟨n,2,m⟩ |

**5. FMM-Lille** (14:02 UTC)

- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`. Überschrift „Description of fast matrix multiplication algorithm: ⟨2×3×7:35⟩“. Unverändert.
- `curl -s https://fmm.univ-lille.fr/` → 200, 3487735 Byte, `Last-Modified: Sun, 29 Nov 2026 09:59:10 GMT` (neu gegenüber 24.11.2026). Zeilen der Familie ⟨2,3,m⟩ aus der Haupttabelle (Format, bester Rang, klassischer Rang, Herkunft):

| Format | Rang | klassisch | Herkunft laut Tabelle |
|---|---|---|---|
| 2x3x3 | 15 | 18 | Hopcroft and Kerr 1971 |
| 2x3x4 | 20 | 24 | Hopcroft and Kerr 1971 |
| 2x3x5 | 25 | 30 | Hopcroft and Kerr 1971 |
| 2x3x6 | 30 | 36 | ⟨1×1×2:2⟩ ⊗ ⟨2×3×3:15⟩ |
| 2x3x7 | 35 | 42 | ⟨2×3×3:15⟩ + ⟨2×3×4:20⟩ |
| 2x3x8 | 40 | 48 | ⟨1×1×2:2⟩ ⊗ ⟨2×3×4:20⟩ |
| 2x3x9 | 45 | 54 | ⟨1×1×3:3⟩ ⊗ ⟨2×3×3:15⟩ |
| 2x3x10 | 50 | 60 | ⟨1×1×2:2⟩ ⊗ ⟨2×3×5:25⟩ |
| 2x3x11 | 55 | 66 | ⟨2×3×7:35⟩ + ⟨2×3×4:20⟩ |
| 2x3x12 | 60 | 72 | (⟨1×1×2:2⟩ ⊗ 2) ⊗ ⟨2×3×…⟩ |

Für m von 3 bis 12 steht überall 5m. Die Änderung der Haupttabelle vom 29.11.2026 betrifft nach dem Abgleich mit solven-eu/matmulcatalog `b6f31a8` (Punkt 2) Formate wie 4×11×16, nicht die Familie ⟨2,3,m⟩. Zur Kontrolle: 2x4x4 26 (Hopcroft and Kerr 1971), 2x4x5 32 (Novikov et ali, AlphaEvolve 2025), wie bisher.

**6. Register Palomar** (ab 14:02 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`; mit `-v`: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)`. Weiter gesperrt, kein Umweg.
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 450655 Byte, `schema_version` 2, 200 Einträge von PALOMAR-2026-11-29-000077 (`published_at` 2026-11-29T13:46:54Z) bis PALOMAR-2026-11-27-000086 (2026-11-27T22:51:39Z).
- `curl -sS https://data.palomar-registry.org/feed.xml` → 200, 285590 Byte. `curl -sS https://palomar-registry.org/llms.txt` → 200, 3589 Byte.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter, den `next`-Verweisen gefolgt (`?cursor=…`): 69 Seiten, 1702 Einträge, alle IDs verschieden, `totals` `{"results": 1702, "projects": 1295}`, `revision` 1584 (Nachtrag S6-LW-N: 1675 Einträge, `revision` 1556). Gekürzt wie zuvor nur PALOMAR-2026-11-27-000016.
- Neu seit dem Nachtrag S6-LW-N (`published_at` nach 2026-11-29T08:27:50Z): 29 Einträge, PALOMAR-2026-11-29-000050 bis -000077 und eine neue Version von PALOMAR-2026-11-28-000040. Titel durchgesehen: Erdős-Probleme, Graphentheorie, Kombinatorik, Zahlentheorie, Quanten-Zeno-Effekt, QUBO-Kodierungen u. a. Keiner zur Matrixmultiplikation oder zum Tensorrang.
- Über alle 1702 Einträge (ganzer JSON-Datensatz je Eintrag) zwei reguläre Ausdrücke, ohne Groß-/Kleinschreibung:
  - Fach: `matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)`. Treffer: 2026-11-28-000095 (Lickteig), 2026-11-26-000064 (projekteigen, 4×2×4), 2026-11-21-000018, 2026-11-14-000006, 2026-11-14-000005, 2026-10-28-000017, 2026-10-28-000015, 2026-10-13-000009, 2026-10-11-000007, 2026-10-08-000005, 2026-10-07-000007, 2026-09-30-000014, 2026-09-01-000006. Dieselbe Liste wie im Nachtrag S6-LW-N, kein neuer Treffer.
  - Format: jede Anordnung von 3, 2, 7 mit `x`, `×` oder Komma als Trenner. Treffer nur 2026-11-29-000005 und 2026-10-17-000018 („2, 3, 7“, Kreispackung und Moore-Graphen), wie zuvor.
- Such-Schnittstelle `?q=<q>` (alle 200): `matrix multiplication` 17 (dieselben IDs wie im Nachtrag), `tensor rank` 17 (dieselben), `3x2x7` 0, `2x3x7` 0, `MatMulRank` 1 (2026-11-26-000064), `Hopcroft Kerr` 1 (dieselbe), `matmul` 2 (2026-11-26-000064, 2026-09-30-000014), `Justus42` 1 (2026-11-26-000064).
- `curl -sS https://data.palomar-registry.org/versions/PALOMAR-2026-11-26-000064.json` → 200: weiter eine Version, `"status": "registered"`, `"version": 1`.
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**7. Weitere Quellen** (ab 14:03 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=6` (alle 200):
  - `"matrix multiplication" AND rank` → 102 Treffer, neueste 24649271 (29.11., „OZIP / FZIP: Kernel-Verified Lean 4 Formalization of Zero-Stabilizer Algebra and Tensor Rank Separation“), 24645022, 24631521, 24616008, 24539185, 24404332. Beschreibung von 24649271 gelesen: eigene nicht-distributive Algebra, nichts zu ⟨n,2,m⟩.
  - `"2x3x7" OR "3x2x7" OR "2x7x3"` → 0.
  - `"tensor rank" AND "lower bound"` → 29, neueste 24649271, 22919848, 24647528 (29.11., „Lower bounds on the asymptotic rank of the tripartitioning tensors P_d“), 24645831 (4×4 über F_2 mindestens 35, schon in S6-LW), 24642439, 24629394. Beschreibung von 24647528 gelesen: asymptotischer Rang von P_d, nichts zu ⟨n,2,m⟩.
  - `"(n,2,m)" OR "<3,2,m>" OR "3x2xm"` → 167, alle neuesten fachfremd (Zerlegung der Phrase).
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` → 200, eine zitierende Arbeit: arXiv:2609.22054 (18.09.2026). Dieselbe Abfrage zu arXiv:2609.22054 → 429 („Too Many Requests“), nach 20 s → 504. Nicht weiter versucht.
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Neueste Fragen: 518174 (⟨3,3,3⟩, S_4-äquivariant, geschlossen), 518171 (3×3-Verfahren), 518080 (Jacobi-Kerne bei Rang 23 für ⟨3,3,3⟩), danach 151058 (alt). Nichts zu ⟨n,2,m⟩.
- ECCC: `curl -s https://eccc.weizmann.ac.il/reports/` ohne Browser-Kennung → `000`. Nach dem Auftrag kein Versuch mit Browser-Kennung. Nicht gesichtet.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** keine neue Fassung von 2609.14393 oder 2609.22054, keine neue Arbeit zu unteren Schranken für ⟨3,2,m⟩ oder ⟨n,2,m⟩, keine Arbeit und kein Registereintrag zu R(⟨3,2,7⟩) in irgendeiner Permutation, kein Verfahren unter 5m für ⟨2,3,m⟩ mit m von 3 bis 12 (FMM-Lille, Stand 29.11.2026 09:59 UTC). Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien oder Verzeichnisse in `preprints/`.
- cs.CC: seit der Liste vom 26.11.2026 keine neue Tagesliste; arXiv-API-Suchen ohne neuen Treffer zu ⟨n,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 1702 Einträge durchgesehen, nichts zu ⟨3,2,7⟩ und außer dem projekteigenen Eintrag nichts zu ⟨n,2,m⟩. www.palomar-registry.org weiter gesperrt.
- FMM-Lille 2x3x7: erreichbar, ⟨2×3×7:35⟩ unverändert; Haupttabelle am 29.11.2026 geändert, Familie ⟨2,3,m⟩ nicht betroffen.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)` |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | erste Abfrage ja, zweite 429 und 504 (gedrosselt) |
| eccc.weizmann.ac.il | ohne Browser-Kennung nein (`000`), mit Browser-Kennung nicht versucht |

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC nicht gesichtet, Semantic Scholar nur für 2609.14393. Von Zenodo und MathOverflow nur die neuesten Treffer je Anfrage gesichtet. Palomar nur, was die Schnittstelle zum Stand `revision` 1584 liefert (je ID die neueste aktive Version, Felder ohne Lean-Quellen). Sehr neue Einreichungen bei arXiv erscheinen erst mit der nächsten Tagesliste (Montag, 30.11.2026).

## 29.11.2026 (zu Beginn von Stufe 8)

Auftrag S8-LW (Rolle Literaturwächter), außerhalb der Runden. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-b2iho9` (Ausgangspunkt `186646d`, Protokoll 0.10). Das wörtliche Suchprotokoll steht in diesem Eintrag, weil der Auftrag nur `lit/WACHE.md` freigibt. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne geänderte Browser-Kennung (außer wo vermerkt). Kein Formular, keine Anmeldung, keine Einreichung.

Vergleichsstand aus dem Eintrag S7-LW vom selben Tag: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, solven-eu/matmulcatalog `b6f31a87`, cs.CC-Tagesliste vom 26.11.2026, FMM-Lille Haupttabelle `Last-Modified` 29.11.2026 09:59:10 GMT, Register Palomar 1702 Einträge, `revision` 1584.

Besonderer Blick nach dem Auftrag: untere Schranken für ⟨3,2,m⟩ über Yang (⌈(24m+2)/5⌉) hinaus, Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ (etwa 58 für 3×2×12), FMM-Lille zu 2×3×12.

### Suchprotokoll

Alle Abfragen am 29.11.2026 ab 14:59 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (14:59 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. cs.CC und arXiv-Suche** (15:00 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Thursday, 26 November 2026“ (New submissions 7, Cross submissions 10, Replacement submissions 10). Keine neue Tagesliste seit S7-LW.
- `curl -s "https://arxiv.org/list/cs.CC/recent?skip=0&show=500"` → 200, Tage „Thu, 26 Nov 2026 (17)“, „Wed, 25 Nov 2026 (13)“, „Tue, 24 Nov 2026 (14)“, „Mon, 23 Nov 2026 (11)“, „Fri, 20 Nov 2026 (9)“, wie in S7-LW.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 54 | 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179, 2607.02241v2, 2605.21738v2 | wie S7-LW |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 252 | 2611.34814, 2611.34664, 2611.09764, 2611.09716, 2611.07786, 2611.06608, 2611.05082, 2611.04680 | wie S7-LW |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 90 | 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363, 2606.03975 | wie S7-LW |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 31 | 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2, 2603.07280v11, 2602.11975 | wie S7-LW |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 325 | 2611.34814, 2611.34664, 2611.31963, 2611.31869, 2611.31155, 2602.21797v2, 2611.25826, 2610.27508v3 | wie S7-LW |
| `ti:"matrix multiplication"` | lastUpdatedDate | 660 | 2601.07508v3, 2609.39816v2, 2611.31937, 2602.21797v2, 2611.30275, 2405.06121v3, 2611.07622v2, 2610.42012v2 | wie S7-LW |
| `all:"3x2x12" OR all:"2x3x12" OR all:"12x2x3"` | lastUpdatedDate | 0 | – | – |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | 2609.14393v3, 2609.22054, 1209.2184 | wie S7-LW |
| `abs:"bilinear complexity" AND abs:"lower bound"` | lastUpdatedDate | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | wie S7-LW |
| `au:Tsyganov AND abs:"matrix multiplication"` | lastUpdatedDate | 2 | 2609.32505, 2609.22054 | 2609.32505 („Fast Differentiable SVD on GPU via Polar Decomposition“, 26.09.2026) fachfremd |
| `au:Yang AND abs:"tensor rank"` | lastUpdatedDate | 19 | 2609.14393v3, 2609.18722, 2604.18785, 2601.01877, 2502.19578v3, 2411.14676, 2406.19995, 2305.06563v4 | keine neue Arbeit zu ⟨n,2,m⟩ |
| `abs:"substitution method" AND abs:"matrix multiplication"` | lastUpdatedDate | 5 | 2610.11823v3, 2209.11040, 1705.09652, 1608.07486, 1601.08229 | wie S7-LW |

**3. Repos über git (nicht über die REST-API)** (15:01 UTC)

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber S7-LW |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | unverändert |
| dronperminov/FastMatrixMultiplication | `f70078cd9d1674cbc9c27e71011d4d6dff771d40` | unverändert |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `b6f31a8763b71b0e71ee1d26eea4ef77204abd30` | unverändert |

openai/math: HEAD wie in S7-LW, damit keine neuen Commits, keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`. fallnlove/mm325_proof: keine neuen Commits.

**4. FMM-Lille** (15:01 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487735 Byte, `Last-Modified: Sun, 29 Nov 2026 09:59:10 GMT`, gleiche Größe und gleiches Datum wie in S7-LW.
- `curl -s https://fmm.univ-lille.fr/2x3x12.html` → 200, 4215 Byte, `Last-Modified: Fri, 29 May 2026 18:30:59 GMT`. Wörtlich: „Description of fast matrix multiplication algorithm: ⟨2×3×12:60⟩“, „The algorithm ⟨2×3×12:60⟩ is the (Kronecker) tensor product of ⟨1×1×2:2⟩ with ⟨2×3×6:30⟩“.
- `curl -s https://fmm.univ-lille.fr/3x2x12.html` → 404 (236 Byte). Der Katalog führt die Familie nur als 2x3xm.
- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`, ⟨2×3×7:35⟩ unverändert.
- Zeilen der Familie aus der Haupttabelle (Format: bester Rang / klassischer Rang): 2x3x3 15/18, 2x3x4 20/24, 2x3x5 25/30, 2x3x6 30/36, 2x3x7 35/42, 2x3x8 40/48, 2x3x9 45/54, 2x3x10 50/60, 2x3x11 55/66, 2x3x12 60/72, 2x3x13 65/78, 2x3x14 70/84, 2x3x15 75/90, 2x3x16 80/96, 2x3x17 85/102. Für m von 3 bis 17 überall 5m. Für m = 5k + 2 (7, 12, 17) also 35, 60, 85, kein Verfahren der Länge 24k + 10 (34, 58, 82).

**5. Register Palomar** (ab 15:01 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`, „curl: (56) CONNECT tunnel failed, response 403“; mit `-v`: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)`. Weiter gesperrt, kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter, den `next`-Verweisen gefolgt (`?cursor=…`): 69 Seiten, 1708 Einträge, alle IDs verschieden, `totals` `{"results": 1708, "projects": 1298}`, `revision` 1590 (S7-LW: 1702, `revision` 1584). Gekürzt wie zuvor nur PALOMAR-2026-11-27-000016.
- Neu seit S7-LW (`published_at` nach 2026-11-29T13:46:54Z): sechs Einträge, PALOMAR-2026-11-29-000078 („Counting major star triples in marked Spectre subdivisions (A400813)“), -000079 („A cubic differential equation for pattern-avoiding labelled binary trees (A258969)“), -000080 („The Erdős similarity problem in the large“), -000081 („Selection, resonance and start-up in nanofluid boundary-layer energy equations“), -000082 („Generating function for square arrays with prescribed 2-by-2 sums (A159225)“), -000083 („A Counterexample to Wooley's L^1 Question for Beatty Sequences in Lean 4“). Keiner zur Matrixmultiplikation oder zum Tensorrang.
- Über alle 1708 Einträge (ganzer JSON-Datensatz je Eintrag), ohne Groß-/Kleinschreibung:
  - Fach: `matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)`. Treffer: 2026-11-28-000095, 2026-11-26-000064 (projekteigen, 4×2×4), 2026-11-21-000018, 2026-11-14-000006, 2026-11-14-000005, 2026-10-28-000017, 2026-10-28-000015, 2026-10-13-000009, 2026-10-11-000007, 2026-10-08-000005, 2026-10-07-000007, 2026-09-30-000014, 2026-09-01-000006. Dieselbe Liste wie in S7-LW.
  - Format: drei ein- oder zweistellige Zahlen mit `x`, `×`, Komma oder `\times` als Trenner, als Menge {2,3,7}, {2,3,12} oder {2,3,17}. Treffer nur 2026-11-29-000005 und 2026-10-17-000018 („2, 3, 7“, fachfremd wie zuvor). Nichts zu {2,3,12} oder {2,3,17}.
- Such-Schnittstelle `?q=<q>` (alle 200, Zahl der gelieferten Einträge): `matrix multiplication` 17, `tensor rank` 17, `3x2x12` 0, `2x3x12` 0, `3x2x7` 0, `MatMulRank` 1 (2026-11-26-000064), `Hopcroft Kerr` 1 (dieselbe), `matmul` 2 (2026-11-26-000064, 2026-09-30-000014), `Justus42` 1 (2026-11-26-000064), `lower bound tensor` 10 (2026-11-28-000095 „Generic Rank of Complex Cubic Tensors (Lickteig 1985) in Lean 4“, 2026-11-27-000017, 2026-11-27-000016, 2026-11-26-000064, 2026-11-26-000043, 2026-11-17-000016, 2026-11-16-000011, 2026-10-21-000012, 2026-10-11-000007, 2026-10-08-000005; nach Titeln keiner zu ⟨3,2,m⟩).
- `curl -sS https://data.palomar-registry.org/versions/PALOMAR-2026-11-26-000064.json` → 200: weiter eine Version, `"status": "registered"`, `"version": 1`.
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. Weitere Quellen** (ab 15:02 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=6` (alle 200):
  - `"matrix multiplication" AND rank` → 103 Treffer (S7-LW: 102), neueste sechs wie in S7-LW (24649271, 24645022, 24631521, 24616008, 24539185, 24404332). Nachgefasst mit `created:[2026-11-29T00:00:00 TO *]` → 12 Treffer vom 29.11.2026. Beschreibungen der nach S7-LW angelegten oder dort nicht genannten gelesen: 24653429 (14:03 UTC, „Exact-Z/Q Strassen Spectral Interpolation, Flattening-Rank Interval Bounds, and Border-Rank Separation Certificates for the Asymptotic Spectrum of Tensors“, zu arXiv:2611.34664), 24652452 („… Border-Rank Witness Certificates, and Derandomized Matrix Product Complexity“, zu arXiv:2611.34814), 24651611 („Constructive Lean 4 Kernel and Exact Zero-Float Certificates for OpenAI's Matching Matrix Multiplication Lower Bound omega_F = 9/4“, bezieht sich laut Beschreibung auf „A November 24, 2026 companion preprint from OpenAI“ zum Exponenten ω, also Asymptotik), 24651271 („we-star: Machine-Verified Mathematical, Quantum, and Scientific Discovery Packages“). Keine nennt ⟨n,2,m⟩, ⟨3,2,m⟩, 3×2×… oder 2×3×….
  - `"2x3x12" OR "3x2x12" OR "12x2x3"` → 0. `"2x3x7" OR "3x2x7"` → 0.
  - `"tensor rank" AND "lower bound"` → 29, neueste sechs wie in S7-LW (24649271, 22919848, 24647528, 24645831, 24642439, 24629394).
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Neueste Fragen 518174, 518171, 518080 (alle ⟨3,3,3⟩), dann 492800, 458779 (alt). Wie in S7-LW, nichts zu ⟨n,2,m⟩.
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.22054/citations?fields=title,externalIds,publicationDate&limit=50` → 200, `{"offset": 0, "data": []}`: keine zitierende Arbeit verzeichnet. (2609.14393 nicht erneut abgefragt, wegen der Drosselung.)
- ECCC: `curl -s https://eccc.weizmann.ac.il/reports/` ohne Browser-Kennung → `000` (Proxy-Tunnel steht, „HTTP/1.1 200 Connection Established“, dann keine Antwort). Ein Abruf derselben Adresse mit Browser-Kennung → 200, 15800 Byte, Inhalt aber „ECCC - 404 page not found“. Der nächste Versuch (`/year/2026/` mit Browser-Kennung) wurde in der Umgebung vom Berechtigungssystem abgelehnt („Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Unauthorized Access]“). Nicht umgangen. ECCC nicht gesichtet.
- openai/math: HEAD unverändert (Punkt 3). Das bei Zenodo genannte „companion preprint from OpenAI“ vom 24.11.2026 betrifft den Exponenten ω (Nicht-Ziel nach Abschnitt 1) und liegt nicht als neues Verzeichnis in `preprints/` vor, weil seit S7-LW kein Commit dazukam.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** keine neue Fassung von 2609.14393 oder 2609.22054; keine neue Arbeit, kein Registereintrag und kein Repo-Commit zu unteren Schranken für ⟨3,2,m⟩ über Yang (⌈(24m+2)/5⌉) hinaus, insbesondere nichts zu 24k + 11 ≤ R(⟨3,2,5k+2⟩) oder R(⟨3,2,12⟩) ≥ 59; kein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩. FMM-Lille führt für 2x3x7, 2x3x12 und 2x3x17 die Ränge 35, 60 und 85 (5m), für 2x3x12 als Kronecker-Produkt ⟨1×1×2:2⟩ ⊗ ⟨2×3×6:30⟩, Seite unverändert seit 29.05.2026. Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien in `CONTENTS.md` oder Verzeichnisse in `preprints/`.
- cs.CC: seit der Liste vom 26.11.2026 keine neue Tagesliste; arXiv-API-Suchen ohne neuen Treffer zu ⟨n,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 1708 Einträge durchgesehen, sechs neue seit S7-LW, alle fachfremd; außer dem projekteigenen Eintrag nichts zu ⟨n,2,m⟩. www.palomar-registry.org weiter gesperrt.
- FMM-Lille: Haupttabelle, 2x3x7 und 2x3x12 direkt gelesen, unverändert, für m von 3 bis 17 überall 5m.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja (3x2x12.html gibt 404, die Seite heißt 2x3x12.html) |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)` |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | ja (eine Abfrage) |
| eccc.weizmann.ac.il | ohne Browser-Kennung nein (`000`); mit Browser-Kennung `/reports/` 200 mit 404-Seite, weiterer Abruf vom Berechtigungssystem der Umgebung abgelehnt |

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC nicht gesichtet. Von Zenodo und MathOverflow nur die neuesten Treffer je Anfrage gesichtet. Palomar nur, was die Schnittstelle zum Stand `revision` 1590 liefert. Sehr neue Einreichungen bei arXiv erscheinen erst mit der nächsten Tagesliste (Montag, 30.11.2026).

## 30.11.2026 (zu Beginn von Stufe 10)

Auftrag S10-LW (Rolle Literaturwächter), außerhalb der Runden. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-k78xti` (Ausgangspunkt `683f34b`, Protokoll 0.12). Das wörtliche Suchprotokoll steht in diesem Eintrag, weil der Auftrag nur `lit/WACHE.md` freigibt. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung, auch nicht bei ECCC). Kein Formular, keine Anmeldung, keine Einreichung.

Stichtag ist der letzte Eintrag dieser Datei (S8-LW, 29.11.2026, Abfragen ab 14:59 UTC). Vergleichsstand von dort: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, cs.CC-Tagesliste vom 26.11.2026, FMM-Lille Haupttabelle `Last-Modified` 29.11.2026 09:59:10 GMT, Register Palomar 1708 Einträge, `revision` 1590.

Besonderer Blick nach dem Auftrag: Arbeiten, Einträge oder Repos, die eine der geprüften Aussagen B-034 (R(⟨4,2,4⟩) = 26), B-035 (R(⟨3,2,7⟩) = 35), B-036 (24k + 11 ≤ R(⟨3,2,5k+2⟩)) oder die Fragen der Stufe 10 berühren: ein Lemma über V_0 für ⟨3,2,m⟩ und ⟨n,2,m⟩, untere Schranken für ⟨4,2,m⟩ über 6m + 1 hinaus (m = 4, 5), Hilbert-Funktionen, Koszul-Homologie oder Betti-Tabellen bei unteren Schranken für den Tensorrang. Dazu der dritte Eintrag bei Palomar (nur lesen).

### Suchprotokoll

Alle Abfragen am 30.11.2026 ab 00:35 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (00:35 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. cs.CC und arXiv-Suche** (00:36 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Thursday, 26 November 2026“ (New submissions 7, Cross submissions 10, Replacement submissions 10). Keine neue Tagesliste seit S8-LW; die Liste für Montag, 30.11.2026, war um 00:36 UTC noch nicht erschienen (Nachschau in Punkt 7).
- `curl -s "https://arxiv.org/list/cs.CC/recent?skip=0&show=500"` → 200, Tage „Thu, 26 Nov 2026 (17)“, „Wed, 25 Nov 2026 (13)“, „Tue, 24 Nov 2026 (14)“, „Mon, 23 Nov 2026 (11)“, „Fri, 20 Nov 2026 (9)“, wie in S8-LW.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 54 | 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179, 2607.02241v2, 2605.21738v2 | wie S8-LW |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 252 | 2611.34814, 2611.34664, 2611.09764, 2611.09716, 2611.07786, 2611.06608, 2611.05082, 2611.04680 | wie S8-LW |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 90 | 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363, 2606.03975 | wie S8-LW |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 31 | 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2, 2603.07280v11, 2602.11975 | wie S8-LW |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 325 | 2611.34814, 2611.34664, 2611.31963, 2611.31869, 2611.31155, 2602.21797v2, 2611.25826, 2610.27508v3 | wie S8-LW |
| `ti:"matrix multiplication"` | lastUpdatedDate | 660 | 2601.07508v3, 2609.39816v2, 2611.31937, 2602.21797v2, 2611.30275, 2405.06121v3, 2611.07622v2, 2610.42012v2 | wie S8-LW |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | 2609.14393v3, 2609.22054, 1209.2184 | wie S8-LW |
| `abs:"bilinear complexity" AND abs:"lower bound"` | lastUpdatedDate | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | wie S8-LW |
| `au:Yang AND abs:"tensor rank"` | lastUpdatedDate | 19 | 2609.14393v3, 2609.18722, 2604.18785, 2601.01877, 2502.19578v3, 2411.14676, 2406.19995, 2305.06563v4 | wie S8-LW |
| `abs:"substitution method" AND abs:"matrix multiplication"` | lastUpdatedDate | 5 | 2610.11823v3, 2209.11040, 1705.09652, 1608.07486, 1601.08229 | wie S8-LW |
| `all:"4x2x5" OR all:"2x4x5" OR all:"4x5x2" OR all:"2x5x4"` | lastUpdatedDate | 0 | – | neu in dieser Wache |
| `abs:"Hilbert function" AND abs:"tensor rank"` | lastUpdatedDate | 1 | 1609.00123 („Effective criteria for specific identifiability of tensors and forms“, 2016) | neu in dieser Wache; Identifizierbarkeit, nicht Matrixmultiplikation |
| `abs:"Koszul" AND abs:"matrix multiplication"` | lastUpdatedDate | 6 | 2602.12762 („Nonlinear methods for tensors: determinantal equations for secant varieties beyond cactus“, 13.02.2026), 2411.14344v2, 2405.05895, 2105.08171, 1705.03866v2, 1608.07486 („A 2n²−log(n)−1 lower bound for the border rank of matrix multiplication“, 2016) | neu in dieser Wache; alle vor dem Stichtag, Grenzrang bzw. Sekantenvarietäten, nichts zu ⟨n,2,m⟩ |
| `abs:"Betti" AND abs:"tensor rank"` | lastUpdatedDate | 0 | – | neu in dieser Wache |

Titel der Treffer der drei neuen Anfragen über `https://export.arxiv.org/api/query?id_list=1609.00123,2602.12762,2411.14344,2405.05895,2105.08171,1705.03866,1608.07486` → 200. Keine dieser Arbeiten ist nach dem Stichtag erschienen oder geändert.

**3. Repos über git (nicht über die REST-API)** (00:37 UTC)

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber S8-LW |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | unverändert |
| dronperminov/FastMatrixMultiplication | `f70078cd9d1674cbc9c27e71011d4d6dff771d40` | unverändert |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `b6f31a8763b71b0e71ee1d26eea4ef77204abd30` | unverändert |

openai/math: HEAD wie in S8-LW, damit keine neuen Commits, keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`. fallnlove/mm325_proof: keine neuen Commits.

**4. FMM-Lille** (00:37 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487735 Byte, `Last-Modified: Sun, 29 Nov 2026 09:59:10 GMT`, gleiche Größe und gleiches Datum wie in S8-LW.
- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`, ⟨2×3×7:35⟩ unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x12.html` → 200, 4215 Byte, `Last-Modified: Fri, 29 May 2026 18:30:59 GMT`, ⟨2×3×12:60⟩ unverändert.
- Neu in dieser Wache wegen Frage 3 der Stufe 10 (⟨4,2,m⟩): `curl -s https://fmm.univ-lille.fr/2x4x4.html` → 200, 5218 Byte, `Last-Modified: Fri, 29 May 2026 18:33:26 GMT`, wörtlich „Description of fast matrix multiplication algorithm: ⟨2×4×4:26⟩“. `curl -s https://fmm.univ-lille.fr/2x4x5.html` → 200, 5336 Byte, `Last-Modified: Fri, 29 May 2026 18:33:32 GMT`, wörtlich „Description of fast matrix multiplication algorithm: ⟨2×4×5:32⟩“. `4x2x4.html` und `4x2x5.html` → 404 (236 Byte); der Katalog führt die Familie nur als 2x4xm.
- Zeilen aus der Haupttabelle (bester Rang, klassischer Rang, Quelle laut Tabelle): 2x3x7 35/42, 2x3x12 60/72 (Kronecker-Produkt mit ⟨1×1×2:2⟩), 2x4x4 26/32 „Hopcroft and Kerr 1971“, 2x4x5 32/40 „Novikov et ali (AlphaEvolve 2025)“, 2x4x6 39/48 „Hopcroft and Kerr 1971“, 2x4x7 45/56 und 2x4x8 51/64 „Novikov et ali (AlphaEvolve 2025)“. Für ⟨4,2,5⟩ ist damit die beste bekannte obere Schranke 32, eins über der Länge 6m + 1 = 31 aus Frage 3; die Tabelle nennt keine untere Schranke. Gegenüber S8-LW nichts geändert (Haupttabelle mit gleichem Datum und gleicher Größe).

**5. Register Palomar** (ab 00:37 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`, „curl: (56) CONNECT tunnel failed, response 403“. Weiter gesperrt wie in S8-LW, kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter, den `next`-Verweisen gefolgt: 71 Seiten, alle 200, 1774 Einträge, alle IDs verschieden, `totals` `{"results": 1774, "projects": 1342}`, `revision` 1660, `dropped` leer (S8-LW: 1708, `revision` 1590). Gekürzt wie zuvor nur PALOMAR-2026-11-27-000016.
- Mit `published_at` nach 2026-11-29T15:01Z: 70 Einträge, von PALOMAR-2026-11-29-000084 (15:08:18Z) bis PALOMAR-2026-11-30-000005 (00:25:33Z), darunter vier mit älterer Kennung (2026-11-28-000087, 2026-11-22-000018, 2026-11-29-000018, 2026-11-28-000089). Titel alle gelesen. Zur Matrixmultiplikation oder zum Tensorrang nur einer: **PALOMAR-2026-11-29-000120**, `published_at` 2026-11-29T20:25:32Z, `status` „registered“, Titel „The tensor rank of 3x2x7 matrix multiplication is 35 over every field“, `source` `{"commit": "5880fa6fa84c4462b3fe8c2f993aaf220c37ff89", "project_path": "lean", "repository": "Justus42/matmul-rank-n2m"}`, `theorem_names` `["MatMulRank.rank_three_two_seven_eq_35"]`, `preview.version` 1. Das ist der projekteigene zweite Eintrag; er ist damit aus dem Repo heraus erstmals in den Daten des Registers selbst gelesen. Die Zahl 70 ist größer als der Zuwachs von 66, die Ursache (etwa ersetzte oder zurückgezogene Einträge) habe ich nicht verfolgt.
- Über alle 1774 Einträge (ganzer JSON-Datensatz je Eintrag), ohne Groß-/Kleinschreibung:
  - Fach: `matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)|⟨4, ?2, ?m⟩|5k ?\+ ?2|24k`. Treffer: 2026-11-29-000120 (projekteigen, neu), 2026-11-28-000095, 2026-11-26-000064 (projekteigen), 2026-11-22-000031 (nur „3k^2 + 5k + 2“, Permutationsmuster, fachfremd), 2026-11-21-000018, 2026-11-14-000006, 2026-11-14-000005, 2026-10-28-000017, 2026-10-28-000015, 2026-10-13-000009, 2026-10-11-000007, 2026-10-08-000005, 2026-10-07-000007, 2026-09-30-000014, 2026-09-01-000006. Außer 000120 und dem Fehltreffer 000031 dieselbe Liste wie in S8-LW.
  - Format: drei ein- oder zweistellige Zahlen mit `x`, `×`, Komma oder `\times` als Trenner, als Menge {2,3,7}, {2,4,4}, {2,4,5} oder {2,4,6}. Treffer: 2026-11-29-000120 („3,2,7“, projekteigen), 2026-11-26-000064 („4,2,4“, projekteigen), sonst nur fachfremde Zahlentripel (2026-11-29-000005, 2026-11-26-000008, 2026-11-20-000009, 2026-10-17-000018). Nichts zu {2,4,5}.
  - Commit `34e45d2` oder Satzname `MatMulRank.lower_bound_family`: kein Eintrag.
- Such-Schnittstelle `?q=<q>` (alle 200, Zahl der gelieferten Einträge): `matrix multiplication` 18, `tensor rank` 18, `MatMulRank` 2 (2026-11-29-000120, 2026-11-26-000064), `Justus42` 2 (dieselben), `Hopcroft Kerr` 2 (dieselben), `4x2x5` 0, `5k+2` 3 (2026-11-22-000031, 2026-11-26-000065, 2026-11-02-000013; nach Titeln fachfremd), `lower_bound_family` 21 (Wortsuche nach „lower“, „bound“, „family“; keiner mit dem Satznamen, siehe oben).
- `curl -sS https://data.palomar-registry.org/versions/PALOMAR-2026-11-26-000064.json` → 200: eine Version, `"status": "registered"`, `"version": 1`. `…/versions/PALOMAR-2026-11-29-000120.json` → 200: eine Version, `"status": "registered"`, `"version": 1`.
- `curl -sS https://data.palomar-registry.org/recent.json` → 200; neuester Eintrag PALOMAR-2026-11-30-000005 (wie oben).
- **Dritter Eintrag (Familie, eingereicht von Justus am 30.11.2026 um 00:26:44 UTC, Commit 34e45d2):** In den öffentlichen Daten des Registers um 00:38 UTC nicht zu sehen, weder über Commit, Satznamen, Repo noch Suche. Das ist nach der Einreichung zu erwarten, weil die Daten nur veröffentlichte Einträge führen. Nichts Neues daran zu sehen. Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. Weitere Quellen** (ab 00:39 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=6` (alle 200):
  - `"matrix multiplication" AND rank` → 104 Treffer (S8-LW: 103). Neuester 24658627 (29.11.2026, 17:38, „OZIP / FZIP: Kernel-Verified Lean 4 Formalization of Zero-Stabilizer Algebra and Tensor Rank Separation“), dann 24645022, 24631521, 24616008, 24539185, 24404332 (wie zuvor). Nachgefasst mit `"matrix multiplication" AND created:[2026-11-29T15:00:00 TO *]` (`size=25`) → 4 Treffer: 24658627 (s. o.), 24662710 (20:41, „Conjectures: computer-assisted and formally verified results on open problems in mathematics“, laut Beschreibung „the rank of structured matrix multiplication“ und „Bilinear algorithms for structured 6×6 matrix products“), 24657434 (16:42, „Exact Unbounded Fan-In Arithmetic Complexity C_inf(M_2) = 7 over Fields of Characteristic != 2“), 24655873 (fachfremd). Beschreibungen gelesen und nach ⟨3,2 / ⟨4,2 / 3×2× / 4×2× / 2×3× / 2×4× / n,2,m / V_0 / Hopcroft durchsucht: kein Treffer.
  - `"tensor rank" AND "lower bound"` → 29 (S8-LW: 29). Neueste sechs: 24658627 (s. o.), 22919848, 24647528, 24645831, 24642439, 24629394; außer 24658627 wie in S8-LW.
  - `"2x4x5" OR "4x2x5" OR "4x5x2"` → 2, beide fachfremd (24360092 „Ranunculus parnassifolius L.“, 8023289 zu Phosphor im Boden).
  - `"tensor rank" AND ("Hilbert function" OR Koszul OR Betti)` → 7: 24662710, 24642011, 24637760, 24418562, 23652770, 23523736 (Titel zu Jordan-Algebren, Fano-Quasigruppe, monomialen Algebren, 4×4-Verfahren, Kontraktionen); nach Titeln keiner zu ⟨n,2,m⟩.
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Neueste Fragen 518174, 518171, 518080 (alle ⟨3,3,3⟩), dann 492800, 458779, 421890 (alt). Wie in S8-LW, nichts Neues.
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` → 200, eine zitierende Arbeit: arXiv:2609.22054 („A lower bound for ⟨3,2,m⟩ matrix multiplication“, 18.09.2026), schon bekannt. `…/arXiv:2609.22054/citations…` → 200, `{"offset": 0, "data": []}`.
- ECCC: `curl -sS https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent → `000`, „curl: (52) Empty reply from server“ (Proxy-Tunnel steht: „HTTP/1.1 200 Connection Established“, dann leere Antwort). Kein zweiter Versuch mit anderer Kennung (Entscheidung von Justus), kein Umweg. ECCC nicht gesichtet.

**7. Nachschau cs.CC** (00:40 bis 01:20 UTC)

- Von 00:40 bis 01:20 UTC einmal je Minute `curl -s https://arxiv.org/list/cs.CC/new` abgefragt, ob die Liste für Montag, 30.11.2026, erscheint. Letzte Abfrage um 01:20:15 UTC → 200, Kopf weiter „Showing new listings for Thursday, 26 November 2026“ (7, 10, 10). Die Montagsliste war bis dahin nicht erschienen; ich habe nicht länger gewartet.
- `https://export.arxiv.org/api/query?search_query=cat:cs.CC&sortBy=submittedDate&sortOrder=descending&max_results=12` → 200. Neueste Einreichung 2611.34921 (25.11.2026, 18:58 UTC), dann 2611.34897, 2611.34814 („Deterministic Verification and Computation of Real Matrix Products Have the Same Arithmetic …“, schon in S7-LW und S8-LW), 2611.34803, 2611.34740, 2611.34734, 2611.34728, 2611.34664 („The asymptotic spectrum of tensors is connected“, schon bekannt), 2611.34501, 2611.34242, 2611.34138, 2611.34107. `…search_query=cat:cs.CC AND submittedDate:[202611260000 TO 202612010000]` → 200, 0 Treffer. In den öffentlichen Daten von arXiv ist damit seit dem Stichtag keine neue Arbeit in cs.CC erschienen.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** keine neue Fassung von 2609.14393 oder 2609.22054; kein neuer Commit in fallnlove/mm325_proof oder openai/math; keine neue arXiv-Arbeit in cs.CC seit dem Stichtag; keine Arbeit, kein Registereintrag, kein Zenodo-Datensatz und kein Repo-Commit, der B-034 (R(⟨4,2,4⟩) = 26), B-035 (R(⟨3,2,7⟩) = 35) oder B-036 (24k + 11 ≤ R(⟨3,2,5k+2⟩)) bestätigt, widerspricht oder überholt; nichts zu einem Lemma über V_0, zu unteren Schranken für ⟨4,2,m⟩ über 6m + 1 hinaus oder zu Hilbert-Funktionen, Koszul-Homologie oder Betti-Tabellen bei Schranken für Matrixmultiplikations-Formate nach dem Stichtag. FMM-Lille unverändert; dort steht für ⟨2×4×5⟩ die obere Schranke 32 (AlphaEvolve 2025), schon vor dem Stichtag. Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

**Palomar:** Der zweite projekteigene Eintrag PALOMAR-2026-11-29-000120 (3×2×7, Commit `5880fa6f…`, `MatMulRank.rank_three_two_seven_eq_35`, Version 1, `registered`) steht jetzt in den Daten des Registers. Der dritte Eintrag (Familie, Commit `34e45d2`) ist um 00:38 UTC in den öffentlichen Daten nicht zu sehen; daran ist nichts Neues. Nur gelesen, nichts eingereicht, kein Formular aufgerufen.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien in `CONTENTS.md` oder Verzeichnisse in `preprints/`.
- cs.CC: keine neue Tagesliste seit der vom 26.11.2026 (bis 01:20 UTC), keine neue Einreichung laut API; Suchen ohne neuen Treffer zu ⟨n,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 1774 Einträge durchgesehen; neu und fachlich einschlägig nur der projekteigene Eintrag 000120. www.palomar-registry.org weiter gesperrt.
- FMM-Lille: Haupttabelle, 2x3x7, 2x3x12, 2x4x4 und 2x4x5 direkt gelesen, unverändert.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja (4x2x4.html und 4x2x5.html geben 404, die Seiten heißen 2x4x4.html und 2x4x5.html) |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: „curl: (56) CONNECT tunnel failed, response 403“ |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | ja (zwei Abfragen) |
| eccc.weizmann.ac.il | nein: ohne gesetzten User-Agent `000`, „curl: (52) Empty reply from server“; kein Versuch mit anderer Kennung |

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC nicht gesichtet. Von Zenodo und MathOverflow nur die neuesten Treffer je Anfrage gesichtet. Palomar nur, was die Schnittstelle zum Stand `revision` 1660 liefert. Die arXiv-Liste für Montag, 30.11.2026, war bis 01:20 UTC nicht erschienen und ist nicht gesichtet.

## 30.11.2026 (zu Beginn von Stufe 11)

Auftrag S11-LW (Rolle Literaturwächter), Runde 1 der Stufe 11. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-p3jtrl` (Ausgangspunkt `c194805`, Protokoll 0.13). Das wörtliche Suchprotokoll steht in diesem Eintrag, weil der Auftrag nur `lit/WACHE.md` freigibt. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung, auch nicht bei ECCC oder mathnet.ru). Kein Formular, keine Anmeldung, keine Einreichung.

Stichtag ist der letzte Eintrag dieser Datei (S10-LW, 30.11.2026, Abfragen von 00:35 bis 01:20 UTC). Vergleichsstand von dort: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, cs.CC-Tagesliste vom 26.11.2026 (die Liste vom 30.11.2026 war bis 01:20 UTC nicht erschienen), FMM-Lille Haupttabelle `Last-Modified` 29.11.2026 09:59:10 GMT mit 3487735 Byte, Register Palomar 1774 Einträge, `revision` 1660.

Besonderer Blick nach dem Auftrag: alles, was untere Schranken für ⟨3,2,m⟩ oder das Ziel der Stufe 11 berührt, also 24k + 16 ≤ R(⟨3,2,5k+3⟩) für k ≥ 2 (m = 13, 18, 23, …), dazu ⟨3,2,8⟩ und Lean-Formalisierungen zum Tensorrang. Ein Fund des Ziels anderswo wäre Abbruchregel 3.

### Suchprotokoll

Alle Abfragen am 30.11.2026 ab 08:16 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (08:16 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. cs.CC und arXiv-Suche** (08:16 bis 08:17 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Monday, 30 November 2026“ (New submissions 13, Cross submissions 11, Replacement submissions 11). Das ist die in S10-LW noch fehlende Liste. Alle 35 Titel gelesen. Zum Tensorrang oder zur Matrixmultiplikation nur:
  - 2611.36285 „The Asymptotic Rank of the Five-Cycle Tensor“ (26.11.2026; cs.CC, math.AG, math.CO, math.MG, quant-ph): asymptotischer Rang von Graphtensoren, Fünfeck zwischen n⁴ und n^{25/6}. Asymptotik, nicht ⟨n,2,m⟩.
  - 2611.37796 „Three-Block Bounds for the Asymptotic Rank of Weighted Graph Tensors“ (27.11.2026; cs.CC): asymptotischer Rangexponent gewichteter Graphtensoren, Schranke über rechteckige Matrixmultiplikation (Exponent). Asymptotik, nicht ⟨n,2,m⟩.
  - 2602.20023v2 „Fast and simple multiplication of bounded twin-width matrices“ (Ersetzung vom 27.11.2026; cs.DS): Algorithmen für Matrizen beschränkter Twin-Width, kein Tensorrang.
  - Sonst fachfremd (u. a. 2611.36181 „Rank Bounds for Half-Duplex Communication …“, Kommunikationskomplexität; 2611.36120 „Graphical stability conditions for sparse matrix spaces …“, Hurwitz-Stabilität). Zusammenfassungen dieser fünf über `https://export.arxiv.org/api/query?id_list=2611.36285,2611.37796,2602.20023,2611.36181,2611.36120&max_results=10` → 200 gelesen.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 56 | 2611.37796, 2611.36285, 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179 | neu nur 2611.37796 und 2611.36285 (s. o.) |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 253 | 2611.37796, 2611.36285, 2611.34814, 2611.34664, 2611.09764, 2611.09716, 2611.07786, 2611.06608 | neu nur die beiden (s. o.) |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 91 | 2611.37796, 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363 | neu nur 2611.37796 |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 33 | 2611.37796, 2611.36285, 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2 | neu nur die beiden |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 328 | 2611.37796, 2611.36285, 2611.36027, 2611.34814, 2611.34664, 2611.31963, 2611.31869, 2611.31155 | neu 2611.36027 „Fisher-Rao Geodesic Attention …“ (cs.LG, über `id_list=2611.36027` → 200 gelesen), fachfremd |
| `ti:"matrix multiplication"` | lastUpdatedDate | 660 | 2601.07508v3, 2609.39816v2, 2611.31937, 2602.21797v2, 2611.30275, 2405.06121v3, 2611.07622v2, 2610.42012v2 | wie S10-LW |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | 2609.14393v3, 2609.22054, 1209.2184 | wie S10-LW |
| `abs:"bilinear complexity" AND abs:"lower bound"` | lastUpdatedDate | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | wie S10-LW |
| `au:Yang AND abs:"tensor rank"` | lastUpdatedDate | 19 | 2609.14393v3, 2609.18722, 2604.18785, 2601.01877, 2502.19578v3, 2411.14676, 2406.19995, 2305.06563v4 | wie S10-LW |
| `abs:"substitution method" AND abs:"matrix multiplication"` | lastUpdatedDate | 5 | 2610.11823v3, 2209.11040, 1705.09652, 1608.07486, 1601.08229 | wie S10-LW |
| `all:"3x2x8" OR all:"2x3x8" OR all:"3x8x2" OR all:"2x8x3"` | lastUpdatedDate | 0 | – | neu in dieser Wache |
| `abs:"5k+3" AND abs:"matrix multiplication"` | lastUpdatedDate | 0 | – | neu in dieser Wache |
| `abs:"tensor rank" AND abs:"Lean"` | lastUpdatedDate | 2 | 2609.18722, 2608.16649 | neu in dieser Wache; beide vor dem Stichtag |
| `abs:"matrix multiplication" AND abs:"formal verification"` | lastUpdatedDate | 4 | 2605.08938v2, 2507.19010, 2301.04060, 1301.0040 | neu in dieser Wache; alle vor dem Stichtag |
| `cat:cs.CC AND submittedDate:[202611260000 TO 202612010000]` | submittedDate | 22 | 2611.37796, 2611.37771, 2611.37642, 2611.37552, 2611.37549, 2611.37170, 2611.37024, 2611.36843 | die Einreichungen der Montagsliste (s. o.) |

**3. Repos über git (nicht über die REST-API)** (08:17 UTC)

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber S10-LW |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | unverändert |
| dronperminov/FastMatrixMultiplication | `f70078cd9d1674cbc9c27e71011d4d6dff771d40` | unverändert |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `aa0294a56cea2a869892ae33cfb0bbf820d77e21` | neu (vorher `b6f31a87`) |

openai/math: HEAD wie in S10-LW, damit keine neuen Commits, keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`. fallnlove/mm325_proof: keine neuen Commits.

solven-eu/matmulcatalog (08:17 UTC): `git fetch --filter=blob:none https://github.com/solven-eu/matmulcatalog HEAD` in ein leeres Verzeichnis. Ein neuer Commit seit `b6f31a8`: `aa0294a` (30.11.2026 04:11:46 UTC, github-actions[bot], „Regenerate docs/*.json + upstream comparison reports“). `git diff --stat b6f31a8 aa0294a`: vier Dateien (`docs/catalog.json`, `docs/comparison/fmm-gap-report.md`, `references/fmm-cross-check.md`, `references/reference-comparison.md`), 83 Zeilen hinzu, 116 weg. Kein geänderter Dateiname enthält 2x3x, 3x2x, 2x4x oder 4x2x; im Diff von `docs/catalog.json` keine Zeile dazu. Die Berichte nennen neue Abstände zu FMM-Lille nur bei großen Formaten (⟨11,16,32⟩, ⟨11,18,22⟩, ⟨4,11,m⟩, ⟨8,22,32⟩ u. a.). Nichts zu ⟨n,2,m⟩.

**4. FMM-Lille** (08:17 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487678 Byte, `Last-Modified: Mon, 30 Nov 2026 07:38:35 GMT`. Gegenüber S10-LW geändert (vorher 29.11.2026 09:59:10 GMT, 3487735 Byte). Eine alte Fassung liegt mir nicht vor; die Änderung selbst habe ich nicht eingegrenzt. Die Abstände im Bericht von matmulcatalog (Punkt 3) deuten auf Änderungen bei großen Formaten.
- Zeilen der Haupttabelle für ⟨2×3×m⟩, m = 3 bis 32, gelesen: bester Rang überall 5m (klassisch 6m). Quellen: m = 3, 4, 5 „Hopcroft and Kerr 1971“, sonst Summen oder Kronecker-Produkte daraus, z. B. 2x3x13 65 „⟨2×3×3:15⟩ + ⟨2×3×10:50⟩“, 2x3x18 90 „⟨1×1×2:2⟩ ⊗ ⟨1×1×3:3⟩ ⊗ ⟨2×3×3:15⟩“, 2x3x23 115 „⟨2×3×3:15⟩ + ⟨2×3×20:100⟩“, 2x3x8 40 „⟨1×1×2:2⟩ ⊗ ⟨2×3×4:20⟩“. Für m = 5k + 3 mit k ≥ 2 liegt die beste bekannte obere Schranke damit bei 5m = 25k + 15, über dem Zielwert 24k + 16 der Stufe 11; kein Verfahren mit weniger als 24k + 16.
- Zeilen für ⟨2×4×m⟩, m = 4 bis 8, wie in S10-LW: 26, 32, 39, 45, 51.
- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x8.html` → 200, 4583 Byte, `Last-Modified: Fri, 29 May 2026 18:30:30 GMT`, wörtlich „Description of fast matrix multiplication algorithm: ⟨2×3×8:40⟩“, „The algorithm ⟨2×3×8:40⟩ is the (Kronecker) tensor product of ⟨2×3×4:20⟩ with ⟨1×1×2:2⟩“. Neu in dieser Wache.
- `curl -s https://fmm.univ-lille.fr/2x3x12.html` → 200, 4215 Byte, `Last-Modified: Fri, 29 May 2026 18:30:59 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/3x2x8.html` → 404 (236 Byte); der Katalog führt die Familie als 2x3xm.

**5. Register Palomar** (08:18 bis 08:20 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`, „curl: (56) CONNECT tunnel failed, response 403“. Weiter gesperrt wie in S10-LW, kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter. Der Verweis `next` ist jetzt ein undurchsichtiger Zeiger, keine Adresse; `?after=` und `?page_token=` → 400 „Unknown or repeated query parameter“, `?cursor=<next>` → 200. Damit allen Seiten gefolgt: 73 Seiten, alle 200, 1812 Einträge, alle IDs verschieden, `totals` `{"results": 1812, "projects": 1370}`, `revision` 1700, `dropped` leer (S10-LW: 1774, `revision` 1660). Gekürzt wie zuvor nur PALOMAR-2026-11-27-000016.
- Mit `published_at` nach dem neuesten Eintrag aus S10-LW (PALOMAR-2026-11-30-000005, 00:25:33Z): 40 Einträge, von PALOMAR-2026-11-30-000006 (00:36:23Z) bis PALOMAR-2026-11-30-000043 (05:58:59Z), darunter zwei mit älterer Kennung (2026-11-28-000108, 2026-11-29-000116). Titel alle gelesen. Zur Matrixmultiplikation oder zum Tensorrang nur einer: **PALOMAR-2026-11-30-000043**, `published_at` 2026-11-30T05:58:59Z, `status` „registered“, `version` 1, Titel „A lower bound 24k+11 for the tensor rank of 3x2x(5k+2) matrix multiplication over every field“, `source` `{"commit": "34e45d2a0e24d2a855e5a5e1efa89273cc0d42a5", "project_path": "lean", "repository": "Justus42/matmul-rank-n2m"}`, `formalization.theorem_names` `["MatMulRank.lower_bound_family"]`, `trust.level` „high“, `classification` arXiv cs.CC, math.AG, math.RA, MSC 68Q17, 15A69, 14N07. Das ist der projekteigene dritte Eintrag; er steht damit jetzt in den öffentlichen Daten des Registers, mit der Kennung, die Justus genannt hat. Fachfremd unter den 40, aber dem Wort nach nah: 2026-11-30-000028 „Gerstenhaber's theorem on two commuting matrices“ (kein Tensorrang). Die Zahl 40 ist größer als der Zuwachs von 38; die Ursache habe ich nicht verfolgt.
- Über alle 1812 Einträge (ganzer JSON-Datensatz je Eintrag), ohne Groß-/Kleinschreibung:
  - Fach: `matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)|<3, ?2, ?m>|⟨4, ?2, ?m⟩|5k ?\+ ?[23]|24k|3x2x|2x3x|3×2×|2×3×`. Treffer: 2026-11-30-000043 (projekteigen, neu), dann dieselben 15 wie in S10-LW (2026-11-29-000120, 2026-11-28-000095, 2026-11-26-000064, 2026-11-22-000031, 2026-11-21-000018, 2026-11-14-000006, 2026-11-14-000005, 2026-10-28-000017, 2026-10-28-000015, 2026-10-13-000009, 2026-10-11-000007, 2026-10-08-000005, 2026-10-07-000007, 2026-09-30-000014, 2026-09-01-000006).
  - Ziel der Stufe 11: `lower_bound_family3|5 \* k \+ 3|24 \* k \+ 16|24k ?\+ ?16` → kein Eintrag.
  - Format: drei ein- oder zweistellige Zahlen mit `x`, `×`, Komma oder `\times` als Trenner, als Menge {2,3,7}, {2,3,8}, {2,3,13}, {2,3,18}, {2,4,4} oder {2,4,5}. Treffer: 2026-11-30-000043 ({2,3,7} und {2,4,4}, projekteigen), 2026-11-29-000120 und 2026-11-26-000064 (projekteigen), sonst nur fachfremde Zahlentripel (2026-11-29-000005, 2026-10-17-000018). Nichts zu {2,3,8}, {2,3,13} oder {2,3,18}.
- Such-Schnittstelle `?q=<q>` (alle 200, Zahl der gelieferten Einträge): `matrix multiplication` 19, `tensor rank` 19, `MatMulRank` 3 (2026-11-30-000043, 2026-11-29-000120, 2026-11-26-000064), `Justus42` 3 (dieselben), `5k+3` 5 (2026-11-30-000043, 2026-11-30-000017 „Erdős problem #757 …“, 2026-11-22-000031, 2026-11-26-000065, 2026-11-02-000013; außer 000043 nach Titeln fachfremd), `3x2x8` 0, `lower_bound_family3` 0.
- `curl -sS https://data.palomar-registry.org/versions/<id>.json` → 200 für PALOMAR-2026-11-30-000043, PALOMAR-2026-11-29-000120 und PALOMAR-2026-11-26-000064: je eine Version, `"status": "registered"`, `"version": 1`.
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 458161 Byte; neuester Eintrag PALOMAR-2026-11-30-000043 (05:58:59Z).
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. Weitere Quellen** (08:19 bis 08:20 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=<n>` (alle 200):
  - `"matrix multiplication" AND rank` (6) → 105 Treffer (S10-LW: 104). Neu nur 24666967 (30.11.2026 00:50, „QUANTUM ERROR CORRECTION AND AUTONOMOUS COMPUTATIONAL RECOVERY FAMILY 02 …“), fachfremd; danach 24658627, 24645022, 24631521, 24616008, 24539185 wie zuvor.
  - `"tensor rank" AND "lower bound"` (6) → 29, dieselben neuesten sechs wie in S10-LW.
  - `"3x2x8" OR "2x3x8" OR "3x2x13" OR "2x3x13"` (6) → 0.
  - `"matrix multiplication" AND created:[2026-11-30T00:39:00 TO *]` (25) → 4: 24667239 und 24666967 (Photonik bzw. Fehlerkorrektur, fachfremd), 24669297 (03:16, „Conjectures: computer-assisted and formally verified results on open problems in mathematics“, Version 1.4.0 des Konzepts 24588312, zu dem auch 24662710 aus S10-LW gehört), 24669081 (03:03, „Exact Local Dimensions of the Brent Varieties V(4,4,4 | 47) and V(4,4,4 | 48) …“, ⟨4,4,4⟩).
  - `"tensor rank" AND created:[2026-11-30T00:39:00 TO *]` (25) → 3: 24667757 (Hodge-Theorie), 24669297 (s. o.), 24668142 („… Tseitin Phase Transition and Weak-Parity Nonnegative Rank …“).
  - Die sechs neuen Datensätze einzeln über `https://zenodo.org/api/records/<id>` (alle 200) gelesen und die Beschreibung nach `⟨3,2` / `⟨4,2` / `3×2×` / `4×2×` / `2×3×` / `2×4×` / `n,2,m` / `V_0` / `Hopcroft` / `5k` / `24k` durchsucht: kein Treffer.
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Fragen 518174, 518171, 518080 (alle ⟨3,3,3⟩), 492800, 458779, 421890, 151058. Wie in S10-LW, nichts Neues.
- ECCC: `curl -sS https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent → `000`, „curl: (52) Empty reply from server“, zweimal (08:20:22 und 08:20:26 UTC). Kein Versuch mit anderer Kennung (Entscheidung von Justus), kein Umweg. ECCC nicht gesichtet.
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` und dasselbe für arXiv:2609.22054 (08:20 UTC) → je 429 „Too Many Requests. Please wait and try again or apply for a key for higher rate limits.“ Nachschau in Punkt 7.

**7. Nachschau Semantic Scholar** (08:21 UTC)

- `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` → 200, eine zitierende Arbeit: arXiv:2609.22054 („A lower bound for ⟨3,2,m⟩ matrix multiplication“, 18.09.2026), schon bekannt.
- `…/paper/arXiv:2609.22054/citations…` → 200, keine zitierende Arbeit.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** keine neue Fassung von 2609.14393 oder 2609.22054; kein neuer Commit in fallnlove/mm325_proof oder openai/math; in der cs.CC-Liste vom 30.11.2026 (in S10-LW noch nicht erschienen) nur zwei Arbeiten zum asymptotischen Rang von Graphtensoren (2611.36285, 2611.37796), nichts zu ⟨n,2,m⟩; keine Arbeit, kein Registereintrag, kein Zenodo-Datensatz und kein Repo-Commit zu einer unteren Schranke für ⟨3,2,m⟩, zu ⟨3,2,8⟩ oder zum Ziel der Stufe 11 (24k + 16 ≤ R(⟨3,2,5k+3⟩), k ≥ 2). FMM-Lille hat die Haupttabelle am 30.11.2026 um 07:38 GMT geändert; für ⟨2×3×m⟩ steht dort weiter überall 5m, also für m = 5k + 3 die obere Schranke 25k + 15 und kein Verfahren unter 24k + 16. Der neue Commit in solven-eu/matmulcatalog betrifft nur große Formate. Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

**Palomar:** Der dritte projekteigene Eintrag steht jetzt in den öffentlichen Daten des Registers: PALOMAR-2026-11-30-000043, Version 1, `registered`, `published_at` 2026-11-30T05:58:59Z, Commit `34e45d2a…`, Satz `MatMulRank.lower_bound_family`. Kennung und Commit stimmen mit der Angabe von Justus im Logbuch überein. Nur gelesen, nichts eingereicht, kein Formular aufgerufen. Die Zeile zu B-036 in `pruefvermerke/README.md` habe ich nicht geändert; das liegt außerhalb dieses Auftrags.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien in `CONTENTS.md` oder Verzeichnisse in `preprints/`.
- cs.CC: Tagesliste vom 30.11.2026 gelesen (13 neu, 11 übernommen, 11 ersetzt); Suchen ohne Treffer zu ⟨n,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 1812 Einträge durchgesehen; neu und fachlich einschlägig nur der projekteigene Eintrag 000043. www.palomar-registry.org weiter gesperrt.
- FMM-Lille: Haupttabelle (geändert am 30.11.2026), 2x3x7, 2x3x8 und 2x3x12 direkt gelesen.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja (3x2x8.html gibt 404, die Seite heißt 2x3x8.html) |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: „curl: (56) CONNECT tunnel failed, response 403“ |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | ja, nach einer Drosselung (429) beim ersten Versuch |
| eccc.weizmann.ac.il | nein: ohne gesetzten User-Agent `000`, „curl: (52) Empty reply from server“; kein Versuch mit anderer Kennung |

mathnet.ru gehört nicht zu den Pflichtquellen und wurde nicht abgefragt.

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC nicht gesichtet. Von Zenodo und MathOverflow nur die neuesten Treffer je Anfrage gesichtet. Palomar nur, was die Schnittstelle zum Stand `revision` 1700 liefert. Die Änderung der FMM-Haupttabelle vom 30.11.2026 ist nicht eingegrenzt, nur die Zeilen zu ⟨2×3×m⟩ (m = 3 bis 32) und ⟨2×4×m⟩ sind gelesen.

## 30.11.2026 (zu Beginn von Stufe 12)

Auftrag S12-LW (Rolle Literaturwächter), Runde 1 der Stufe 12. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-s9ma87` (Ausgangspunkt `47f56d7`, Protokoll 0.14). Das wörtliche Suchprotokoll steht in diesem Eintrag, weil der Auftrag nur `lit/WACHE.md` freigibt. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung, auch nicht bei ECCC oder mathnet.ru). Kein Formular, keine Anmeldung, keine Einreichung.

Stichtag ist der letzte Eintrag dieser Datei (S11-LW, 30.11.2026, Abfragen von 08:16 bis 08:21 UTC). Vergleichsstand von dort: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, dronperminov/FastMatrixMultiplication `f70078cd`, solven-eu/matmulcatalog `aa0294a5`, cs.CC-Tagesliste vom 30.11.2026, FMM-Lille Haupttabelle `Last-Modified` 30.11.2026 07:38:35 GMT mit 3487678 Byte, Register Palomar 1812 Einträge, `revision` 1700.

Besonderer Blick nach dem Auftrag: alles zum Rang von ⟨3,2,8⟩ (untere Schranke 40, obere Schranke 40, Verfahren mit 39 Produkten) und zum Ziel der Stufe 12 (Lean-Satz R(⟨3,2,8⟩) = 40 über jedem Körper). Ein Fund des Ziels anderswo, gelöst oder widerlegt, wäre Abbruchregel 3.

### Suchprotokoll

Alle Abfragen am 30.11.2026 ab 15:49 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (15:49 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. cs.CC und arXiv-Suche** (15:49 bis 15:51 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Monday, 30 November 2026“ (New submissions 13, Cross submissions 11, Replacement submissions 11). Dieselbe Liste wie in S11-LW, dort vollständig gelesen; die Liste für Dienstag, 01.12.2026, erscheint erst nach dem Stichtag dieser Wache.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 56 | 2611.37796, 2611.36285, 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179 | wie S11-LW |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 253 | 2611.37796, 2611.36285, 2611.34814, 2611.34664, 2611.09764, 2611.09716, 2611.07786, 2611.06608 | wie S11-LW |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 91 | 2611.37796, 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363 | wie S11-LW |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 33 | 2611.37796, 2611.36285, 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2 | wie S11-LW |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 328 | 2611.37796, 2611.36285, 2611.36027, 2611.34814, 2611.34664, 2611.31963, 2611.31869, 2611.31155 | wie S11-LW |
| `ti:"matrix multiplication"` | lastUpdatedDate | 660 | 2601.07508v3, 2609.39816v2, 2611.31937, 2602.21797v2, 2611.30275, 2405.06121v3, 2611.07622v2, 2610.42012v2 | wie S11-LW |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | 2609.14393v3, 2609.22054, 1209.2184 | wie S11-LW |
| `abs:"bilinear complexity" AND abs:"lower bound"` | lastUpdatedDate | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | wie S11-LW |
| `au:Yang AND abs:"tensor rank"` | lastUpdatedDate | 19 | 2609.14393v3, 2609.18722, 2604.18785, 2601.01877, 2502.19578v3, 2411.14676, 2406.19995, 2305.06563v4 | wie S11-LW |
| `abs:"substitution method" AND abs:"matrix multiplication"` | lastUpdatedDate | 5 | 2610.11823v3, 2209.11040, 1705.09652, 1608.07486, 1601.08229 | wie S11-LW |
| `all:"3x2x8" OR all:"2x3x8" OR all:"3x8x2" OR all:"2x8x3"` | lastUpdatedDate | 0 | – | wie S11-LW |
| `abs:"tensor rank" AND abs:"Lean"` | lastUpdatedDate | 2 | 2609.18722, 2608.16649 | wie S11-LW |
| `abs:"matrix multiplication" AND abs:"formal verification"` | lastUpdatedDate | 4 | 2605.08938v2, 2507.19010, 2301.04060, 1301.0040 | wie S11-LW |
| `cat:cs.CC AND submittedDate:[202611300000 TO 202612020000]` | submittedDate | 0 | – | keine cs.CC-Einreichung seit Montag, 00:00 UTC, in der Schnittstelle sichtbar |
| `abs:"rank 40" AND abs:"matrix multiplication"` | lastUpdatedDate | 1 | 2104.05323 | neu in dieser Wache; von 2021, vor dem Stichtag |
| `abs:"(3,2,m)" OR abs:"(n,2,m)" OR abs:"<3,2,m>"` | lastUpdatedDate | 293 | 2604.28096v2, 2611.34661, 2611.33216, 2505.14865v4, 2611.26732, 2611.20832, 2609.16914v2, 2611.20275 | neu in dieser Wache; die Schnittstelle zerlegt die Klammern in Einzelzeichen, die Abfrage ist unscharf. Titel der fünf neuen 2611er über `id_list=2611.34661,2611.33216,2611.26732,2611.20832,2611.20275` → 200 gelesen: Potenzgraphen endlicher Gruppen, Dirichlet-Räume, Mannigfaltigkeits-Index-Modell, lineare Zellularautomaten über F_2, numerische Halbgruppen. Alle fachfremd |

**3. Repos über git (nicht über die REST-API)** (15:49 bis 15:51 UTC)

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber S11-LW |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | unverändert |
| dronperminov/FastMatrixMultiplication | `2cf5f1dd5e77d69f4ee3234116724dfd6a5e117a` | neu (vorher `f70078cd`) |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `b6dcdcfef5f37c41654dc7b3fd6ad50d3ff4e31b` | neu (vorher `aa0294a5`) |

openai/math: HEAD wie in S11-LW, damit keine neuen Commits, keine neuen Familien in `CONTENTS.md` und keine neuen Verzeichnisse in `preprints/`. fallnlove/mm325_proof: keine neuen Commits.

dronperminov/FastMatrixMultiplication (15:51 UTC): `git fetch --filter=blob:none https://github.com/dronperminov/FastMatrixMultiplication HEAD` in ein leeres Verzeichnis. Vier neue Commits seit `f70078c`, alle 30.11.2026 von dronperminov: `861f422` (13:55 +0300, „add fmm-oblique-records schemes“), `92f9542` (14:13 +0300, „add new gsidebottom's schemes“), `72f3c15` (17:17 +0300, „add new addition reduced schemes and missed 3x12x16_m431 in ZT“), `2cf5f1d` (18:25 +0300, „add new addition reduced schemes“). 39 Dateien, 126214 Zeilen hinzu, 102 weg. Neue Verfahren nur für große Formate (u. a. 9x11x16 mit 987, 3x12x16 mit 431, 4x11x13 bis 4x13x14) und additionsreduzierte Fassungen von 2x4x12 (77), 2x4x14 (90), 2x4x15 (96), 2x4x16 (102), 2x5x11, 2x5x12, 2x6x10, 3x6x8, 4x6x10, 4x7x9. Kein Dateiname enthält 2x3x oder 3x2x; im Diff von `schemes/status.json` keine Zeile zu 2x3x, 3x2x, 4x2x oder 2x4x4 bis 2x4x8.

solven-eu/matmulcatalog (15:51 UTC): ebenso geholt. Zwei neue Commits seit `aa0294a`: `5c425ad` (30.11.2026 12:05:33 UTC) und `b6dcdcf` (15:06:44 UTC), beide github-actions[bot], „Sync reference catalogs + import upstream schemes [skip ci]“. Vier Dateien (`docs/catalog.json`, `references/catalogs/fmm-lille-catalog.json`, `references/catalogs/perminov-catalog.json`, ein importiertes Verfahren 3x12x16 mit 431), 5335 Zeilen hinzu, 66 weg. Im Diff keine Zeile zu 2x3x, 3x2x, 4x2x oder 2x4x4 bis 2x4x8.

**4. FMM-Lille** (15:51 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487678 Byte, `Last-Modified: Mon, 30 Nov 2026 07:38:35 GMT`, MD5 `4d91df22c7fdda40811fb37648470b0b`. Größe und Datum wie in S11-LW, also seither unverändert.
- Zeile `2x3x8` der Haupttabelle wörtlich (Tags entfernt): „⟨2×3×8:40⟩ 40 48 ⟨1×1×2:2⟩ ⊗ ⟨2×3×4:20⟩ … D 4 ×C 2“. Zeile `2x3x7`: „⟨2×3×7:35⟩ 35 42 ⟨2×3×3:15⟩ + ⟨2×3×4:20⟩“. Kein Verfahren mit 39 Produkten für ⟨2×3×8⟩.
- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x8.html` → 200, 4583 Byte, `Last-Modified: Fri, 29 May 2026 18:30:30 GMT`, unverändert; wörtlich „The algorithm ⟨2×3×8:40⟩ is the (Kronecker) tensor product of ⟨2×3×4:20⟩ with ⟨1×1×2:2⟩“.
- `curl -s https://fmm.univ-lille.fr/2x3x12.html` → 200, 4215 Byte, `Last-Modified: Fri, 29 May 2026 18:30:59 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/3x2x8.html` → 404 (236 Byte); der Katalog führt die Familie als 2x3xm.

**5. Register Palomar** (15:52 bis 15:53 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`, „curl: (56) CONNECT tunnel failed, response 403“. Weiter gesperrt wie in S11-LW, kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter, weiter mit `?cursor=<next>` bis kein `next` mehr kam: 73 Seiten, alle 200, 1815 Einträge (Feld `entries`), alle IDs verschieden, `totals` `{"results": 1815, "projects": 1373}`, `revision` 1703, `dropped` leer (S11-LW: 1812, `revision` 1700). Gekürzt wie zuvor nur PALOMAR-2026-11-27-000016.
- Mit `published_at` nach dem neuesten Eintrag aus S11-LW (PALOMAR-2026-11-30-000043, 05:58:59Z): 3 Einträge, alle `registered`, Version 1, Titel gelesen, alle fachfremd:
  - PALOMAR-2026-11-30-000044 (08:40:48Z) „Toads and Frogs: Thanatipanonda's Conjectures T1 and T2, and partial progress on Erickson's Conjecture 5“
  - PALOMAR-2026-11-30-000045 (11:13:00Z) „A set of 80 points in the plane with no orthogonal 4-partition“
  - PALOMAR-2026-11-30-000046 (14:12:32Z) „Compact Rank-6 Non-Log-Concave Matroid Z-Polynomial Counterexample (705,931,771 Elements)“
- Über alle 1815 Einträge (ganzer JSON-Datensatz je Eintrag), ohne Groß-/Kleinschreibung:
  - Fach: dasselbe Muster wie in S11-LW (`matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)|<3, ?2, ?m>|⟨4, ?2, ?m⟩|5k ?\+ ?[23]|24k|3x2x|2x3x|3×2×|2×3×`). Treffer: dieselben 16 wie in S11-LW (2026-11-30-000043, 2026-11-29-000120, 2026-11-22-000031, 2026-11-28-000095, 2026-11-26-000064, 2026-11-21-000018, 2026-11-14-000006, 2026-11-14-000005, 2026-10-28-000017, 2026-10-28-000015, 2026-10-13-000009, 2026-10-11-000007, 2026-10-08-000005, 2026-10-07-000007, 2026-09-30-000014, 2026-09-01-000006). Kein neuer.
  - Ziel der Stufe 12: `rank_three_two_eight|three_two_eight|eq_40|R\(⟨3,2,8⟩\)|⟨3, ?2, ?8⟩|\(3, ?2, ?8\)|<3, ?2, ?8>|3x2x8|2x3x8|3×2×8|2×3×8|rank 40|= ?40\b`. Treffer nur über `= 40` in sechs fachfremden Einträgen (Fundstellen gelesen): 2026-11-29-000098 (Partitionskongruenzen, „a=40“), 2026-11-29-000006 (Flussrekonfiguration, „k = 40“), 2026-11-22-000030 (Hyperwürfel, „39 <= f(5) <= 40“), 2026-11-26-000006 (Giuga, „10^40747“), 2026-11-21-000018 (Strassen-Algorithmus und Inversion, „T = 40 (1062 (D + 1)^2 + 1)“, eine Operationszahl, nicht ⟨3,2,8⟩), 2026-10-17-000014 (numerische Halbgruppen, „w <= 40“). Nichts zu ⟨3,2,8⟩.
- Such-Schnittstelle `?q=<q>` (alle 200, Zahl der gelieferten Einträge): `matrix multiplication` 19, `tensor rank` 19, `MatMulRank` 3 (2026-11-30-000043, 2026-11-29-000120, 2026-11-26-000064), `Justus42` 3 (dieselben), `3x2x8` 0, `2x3x8` 0, `rank_three_two_eight_eq_40` 0.
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 460769 Byte; neuester Eintrag PALOMAR-2026-11-30-000046 (14:12:32Z).
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. Weitere Quellen** (15:53 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=<n>` (alle 200):
  - `"matrix multiplication" AND rank` (6) → 105, dieselben neuesten sechs wie in S11-LW (24666967, 24658627, 24645022, 24631521, 24616008, 24539185).
  - `"tensor rank" AND "lower bound"` (6) → 29, neueste sechs 24658627, 22919848, 24647528, 24645831, 24642439, 24629394, alle vor dem Stichtag.
  - `"3x2x8" OR "2x3x8" OR "3x2x13" OR "2x3x13"` (6) → 0.
  - `"matrix multiplication" AND created:[2026-11-30T08:00:00 TO *]` (25) → 3: 24688832 (15:36, „Verified Arithmetic, Audited Inference: Ternary Language Models on an Edge FPGA“), 24688884 (15:31, „Machina Mathematica: computer-assisted and formally verified results on open problems in mathematics“, Version 1.6.0 des Konzepts 24588312, zu dem auch 24669297 aus S11-LW gehört), 24682430 (11:39, „R̲(⟨5,5,5⟩) ≤ 88“, Grenzrang von ⟨5,5,5⟩).
  - `"tensor rank" AND created:[2026-11-30T08:00:00 TO *]` (25) → 2: 24688884 (s. o.), 24682377 (11:49, „OPTIMAL DIVERGENCE IN TENSOR APPROXIMATION: a complete classification for matrix pencils“).
  - Die vier neuen Datensätze einzeln über `https://zenodo.org/api/records/<id>` (alle 200) gelesen und der ganze Datensatz nach `⟨3, ?2` / `⟨4, ?2` / `3×2×` / `4×2×` / `2×3×` / `2×4×` / `3x2x` / `2x3x` / `n, ?2, ?m` / `V_0` / `Hopcroft` / `5k` / `24k` / `⟨3,2,8` / `3,2,8` / `rank_three_two` durchsucht: kein Treffer.
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Fragen 518174, 518171, 518080, 492800, 458779, 421890, 151058. Wie in S11-LW, nichts Neues.
- ECCC: `curl -sS https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent → `000`, „curl: (52) Empty reply from server“ (15:53 UTC). Kein Versuch mit anderer Kennung (Entscheidung von Justus), kein Umweg. ECCC nicht gesichtet.
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` → 200, eine zitierende Arbeit: arXiv:2609.22054, schon bekannt. Dasselbe für arXiv:2609.22054 → 200, keine zitierende Arbeit.

### Ergebnis für die Abbruchregel 3

**Nicht gefunden:** keine neue Fassung von 2609.14393 oder 2609.22054; kein neuer Commit in fallnlove/mm325_proof oder openai/math; keine neue cs.CC-Liste seit S11-LW und keine neue cs.CC-Einreichung in der Schnittstelle; keine Arbeit, kein Registereintrag, kein Zenodo-Datensatz und kein Repo-Commit zum Rang von ⟨3,2,8⟩, zu einem Verfahren mit 39 Produkten oder zu einem Lean-Satz R(⟨3,2,8⟩) = 40. FMM-Lille ist seit S11-LW unverändert und führt für ⟨2×3×8⟩ weiter 40 (Kronecker-Produkt ⟨2×3×4:20⟩ ⊗ ⟨1×1×2:2⟩). Die neuen Commits in dronperminov/FastMatrixMultiplication und solven-eu/matmulcatalog betreffen andere Formate. Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `3344da59`: unverändert, also keine neuen Commits, Familien in `CONTENTS.md` oder Verzeichnisse in `preprints/`.
- cs.CC: Tagesliste weiter die vom 30.11.2026 (in S11-LW gelesen); Suchen ohne neuen Treffer zu ⟨n,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 1815 Einträge durchgesehen; drei neue, alle fachfremd. www.palomar-registry.org weiter gesperrt.
- FMM-Lille: Haupttabelle (unverändert seit 30.11.2026 07:38 GMT), Zeilen 2x3x7 und 2x3x8, Seiten 2x3x7, 2x3x8 und 2x3x12 direkt gelesen.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja (3x2x8.html gibt 404, die Seite heißt 2x3x8.html) |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: „curl: (56) CONNECT tunnel failed, response 403“ |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | ja |
| eccc.weizmann.ac.il | nein: ohne gesetzten User-Agent `000`, „curl: (52) Empty reply from server“; kein Versuch mit anderer Kennung |

mathnet.ru gehört nicht zu den Pflichtquellen und wurde nicht abgefragt.

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC nicht gesichtet. Von Zenodo und MathOverflow nur die neuesten Treffer je Anfrage gesichtet. Palomar nur, was die Schnittstelle zum Stand `revision` 1703 liefert. Die cs.CC-Liste für Dienstag, 01.12.2026, war zur Zeit der Wache nicht erschienen und ist nicht gesichtet. Zwischen S11-LW und dieser Wache liegen nur gut sieben Stunden.

## 06.12.2026 (zu Beginn von Stufe 13)

Auftrag S13-R1-C (Rolle Literaturwächter), Runde 1 der Stufe 13, Tor-Punkt 5. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-mhzh8l` (Ausgangspunkt `8c51d69`, Protokoll 0.15). Das wörtliche Suchprotokoll steht in diesem Eintrag. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung, auch nicht bei ECCC oder mathnet.ru). Kein Formular, keine Anmeldung, keine Einreichung, kein Kontakt nach außen.

Stichtag ist der letzte Eintrag dieser Datei (S12-LW, 30.11.2026, Abfragen von 15:49 bis 15:53 UTC). Vergleichsstand von dort: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `3344da59`, dronperminov/FastMatrixMultiplication `2cf5f1dd`, wcgbg/tensor-rank-lower-bound `9db3d215`, mkauers/matrix-multiplication `12c26b29`, solven-eu/matmulcatalog `b6dcdcfe`, cs.CC-Tagesliste vom 30.11.2026, FMM-Lille Haupttabelle `Last-Modified` 30.11.2026 07:38:35 GMT mit 3487678 Byte, Register Palomar 1815 Einträge, `revision` 1703.

Zusatzfrage aus Stufe 13 (Protokoll Abschnitt 3, Tor-Punkt 5): Ist für ⟨3,2,m⟩ oder ⟨n,2,m⟩ eine untere Schranke für den Rang bekannt, deren Steigung in m über 24/5 liegt? Nennt eine fremde Arbeit eine Steigung von mindestens 402/83 (≈ 4,8434), gilt Abbruchregel 3. Vorarbeit ohne Status, nur gelesen: `erkundung/radar/radar-2026-12-06.md`, `erkundung/literatur/literatur-nachpruefung.md`, `erkundung/literatur/gemini-literatur-32m-notiz.md`. Was dort steht, gilt hier nicht als gegeben; es dient nur als Liste von Stellen, die nachzusehen sind.

### Suchprotokoll

Alle Abfragen am 06.12.2026 ab 19:06 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (19:06 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. cs.CC und arXiv-Suche** (19:06 bis 19:08 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Friday, 4 December 2026“ (New submissions 10, Cross submissions 9, Replacement submissions 8).
- `curl -s "https://arxiv.org/list/cs.CC/pastweek?skip=0&show=500"` → 200. Alle Titel der Tage seit dem Stichtag gelesen: Di 01.12.2026 (21 Einträge), Mi 02.12.2026 (21), Do 03.12.2026 (6), Fr 04.12.2026 (19); Mo 30.11.2026 (24) war schon in S12-LW gelesen. Zum Gegenstand nahe Titel, Zusammenfassung über `https://export.arxiv.org/api/query?id_list=2612.03901,2612.00999,2611.38525,2612.05835` → 200 gelesen:
  - 2612.03901 „Flip Graphs in Higher Dimensions: Searching for One-Step Multiplication Algorithms“: Verfahrenssuche (obere Schranken) für Produkte mehrerer Eingaben über GF(2), Tensoren der Ordnung bis 8. Keine untere Schranke für ⟨n,2,m⟩.
  - 2612.00999 „Coefficient-space computation and arithmetic tensor complexity …“: Identitätstests, asymptotischer Rang über Ringen. Nichts zu ⟨n,2,m⟩.
  - 2611.38525 „Asymptotic Spectral Geometry and the Complexity of Tensors“ (v2): asymptotischer Rang. Nichts zu ⟨n,2,m⟩.
  - 2612.05835 „New Perspectives on Depth-2 Linear Circuits“: fachfremd (Kompatibilitätsmatrizen).
  - Die übrigen Titel sind fachfremd (Beweiskomplexität, Graphen, Spiele, Quanten, Schaltkreise).
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 56 | 2611.37796, 2611.36285, 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179 | wie S12-LW |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 256 | 2612.03901v2, 2612.02236, 2612.02080, 2611.37796, 2611.36285, 2611.34814, 2611.34664, 2611.09764 | drei neu, s. o. bzw. fachfremd (Stabilisatorrang, Schiebe-Additions-Folgen) |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 91 | 2611.37796, 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363 | wie S12-LW |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 33 | 2611.37796, 2611.36285, 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2 | wie S12-LW |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 330 | 2612.05934, 2602.23105v2, 2612.02236, 2611.31869v2, 2611.37796, 2611.36285, 2611.36027, 2611.34814 | neue Treffer fachfremd (Homologie, Empfehlungssysteme, Stabilisatorrang, Serving) |
| `ti:"matrix multiplication"` | lastUpdatedDate | 663 | 2612.05729, 2611.40250, 2611.38484, 2601.07508v3, 2609.39816v2, 2611.31937, 2602.21797v2, 2611.30275 | 2612.05729 (ACL2-Formalisierung des Zusammenhangs des Flip-Graphen über F₂, Zusammenfassung gelesen): keine Rangschranke. Übrige neue Treffer: Kommunikation, GEMM |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | 2609.14393v3, 2609.22054, 1209.2184 | wie S12-LW |
| `abs:"bilinear complexity" AND abs:"lower bound"` | lastUpdatedDate | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | wie S12-LW |
| `au:Yang AND abs:"tensor rank"` | lastUpdatedDate | 19 | 2609.14393v3, 2609.18722, 2604.18785, 2601.01877, 2502.19578v3, 2411.14676, 2406.19995, 2305.06563v4 | wie S12-LW |
| `abs:"substitution method" AND abs:"matrix multiplication"` | lastUpdatedDate | 5 | 2610.11823v3, 2209.11040, 1705.09652, 1608.07486, 1601.08229 | wie S12-LW |
| `abs:"tensor rank" AND abs:"Lean"` | lastUpdatedDate | 2 | 2609.18722, 2608.16649 | wie S12-LW |
| `cat:cs.CC AND submittedDate:[202611301600 TO 202612070000]` (max_results=50) | submittedDate | 49 | alle 49 Titel gelesen; dieselben wie in den Tageslisten oben | keine weitere |

Zusatzfrage, weitere Abfragen derselben Schnittstelle (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `abs:"lower bound" AND abs:"rectangular matrix multiplication" AND abs:rank` | lastUpdatedDate | 1 | 2611.37796 | asymptotischer Rang, keine Rangschranke für ⟨n,2,m⟩ |
| `ti:"lower bound" AND abs:"matrix multiplication"` | lastUpdatedDate | 58 | 2612.02236, 2611.39095v2, 2611.40250, 2610.24377, 2609.14393v3, 2610.15426, 2610.01639, 2609.38835 | zu ⟨n,2,m⟩ nur Yang (2609.14393v3) |
| `abs:"rank" AND abs:"2 x m" AND abs:"matrix multiplication"` | lastUpdatedDate | 0 | – | – |
| `abs:"multiplicative complexity" AND abs:"matrix"` | lastUpdatedDate | 16 | 2610.32987, 2607.02241v2, 2603.02398, 2501.08889, 2411.14601, 2401.17968, 2208.01078, 2107.08564 | keine Rangschranke für ⟨n,2,m⟩ |
| `abs:"tensor rank" AND abs:"lower bound"` | lastUpdatedDate | 52 | 2509.11834v16, 2612.02956, 2611.37796, 2611.01028v2, 2611.01055, 2609.33025, 2411.11729v5, 2609.06725v2 | neue Treffer fachfremd (Topologie, Hopf-Algebren) |
| `abs:"bilinear" AND abs:"matrix multiplication" AND abs:"lower bound"` | lastUpdatedDate | 11 | 2611.34814, 2609.06725v2, 2603.07280v11, 2511.17236v2, 2107.09834v4, 1707.04618v2, 2105.08171, 1711.04427v2 | keine Rangschranke für ⟨n,2,m⟩ |
| `all:Alekseyev AND abs:"matrix multiplication"` | lastUpdatedDate | 0 | – | – |
| `abs:"Ja'Ja'" OR abs:"JaJa"` | lastUpdatedDate | 2 | 2402.09117v4, 1611.01559 | fachfremd bzw. allgemein |
| `abs:"rank" AND abs:"3 x 2" AND abs:"multiplication"` | lastUpdatedDate | 0 | – | – |

**3. Repos über git (nicht über die REST-API)** (19:08 bis 19:09 UTC)

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber S12-LW |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `231fff3d84657fd4e36282e32c099d048bbe6b68` | neu (vorher `3344da59`) |
| dronperminov/FastMatrixMultiplication | `b9778e84aaeb0e145ad3c873a47235975b3bc52a` | neu (vorher `2cf5f1dd`) |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `703a136b2aa1aaeb130e30acad681b3e64af660e` | neu (vorher `b6dcdcfe`) |

openai/math: `git fetch --filter=blob:none https://github.com/openai/math HEAD` in ein leeres Verzeichnis. Zwei neue Commits seit `3344da5`: `14ea6ca` (04.12.2026 16:56:16 −0800, dr-openai, „Add six manuscripts on exotic four-spheres and the accompanying Lean formalization“) und der Merge `231fff3` (17:03:54 −0800, James R Lee, „Merge pull request #7 from openai/codex/update-12-04“). 2669 Dateien geändert, davon 2545 unter `lean/OAI`. `CONTENTS.md`: Kopfzeile von „730 manuscripts covering 375 result families“ auf „736 manuscripts covering 376 result families“; eine neue Familie, Nr. 381 „Exotic four-spheres and the smooth Poincaré conjecture“. Sechs neue Verzeichnisse in `preprints/`, alle vom 04.12.2026: `A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-…`, `Exotic-four-spheres-detected-by-Khovanov-homology-…`, `Gluing-sweep-operators-and-skein-width-in-dimension-four-…`, `Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-…`, `The-connected-sum-monoid-of-smooth-homotopy-four-spheres-…`, `The-exact-Yamabe-invariant-of-an-exotic-four-sphere-…`. Alle fachfremd (vierdimensionale Topologie). Im Diff von `CONTENTS.md`, `README.md` und `history.md` keine hinzugefügte Zeile mit „matrix multiplication“, „tensor rank“, „matmul“, „bilinear“ oder „Hopcroft“; die 23 geänderten Dateinamen mit „matri“, „tensor“ oder „rank“ liegen alle unter `lean/OAI/Yamabe/` oder `lean/OAI/Analysis/Sard/`.

fallnlove/mm325_proof: keine neuen Commits.

dronperminov/FastMatrixMultiplication: ebenso geholt. Neun neue Commits seit `2cf5f1d`, 01.12. bis 04.12.2026, alle von dronperminov: `b0c1311` „add minimumnz's schemes“, `cb61011` „add 2x3x11_m55 scheme with 135 additions“, `8f3d3e9` „add Mizar-107's schemes“, `c5b36d2` „add 4x7x9_m187 scheme with 655 additions“, `0cb9907` „add reduced forms for some old decompositions“, `eaaeea0` „add viftode4's schemes“, `2741de2` „add 3x6x7_m96 scheme by viftode4 and it improved version“, `20a379e` „add 2x3x10_m50_cr119, 2x3x13_m65_cr151 and 2x4x15_m96_cr290 schemes by viftode4“, `b9778e8` „add new viftode4's schemes“. 40 Dateien, 18672 Zeilen hinzu, 46 weg. Neue Dateien zu 2x3x: `2x3x10_m50` (zwei Fassungen), `2x3x11_m55` (zwei), `2x3x13_m65` (zwei), alle mit 5m Produkten und weniger Additionen (`ZT_reduced`); dazu 2x2x10_m35, 2x2x11_m39, 2x2x14_m49, 2x2x15_m53. Kein Verfahren für ⟨2,3,m⟩ mit weniger als 5m Produkten. Obere Schranken, für die Zusatzfrage ohne Belang.

solven-eu/matmulcatalog: ebenso geholt. Drei neue Commits, alle github-actions[bot]: `e91feec` (01.12.2026 04:11:51 UTC, „Regenerate docs/*.json + upstream comparison reports“), `714257e` (01.12.2026 09:05:27 UTC, „Sync reference catalogs + import upstream schemes [skip ci]“), `703a136` (02.12.2026 04:10:54 UTC, „Regenerate docs/*.json + upstream comparison reports“). Fünf Dateien, 215 Zeilen hinzu, 108 weg; kein Dateiname mit 2x3x, 3x2x, 4x2x oder 2x2x.

**4. FMM-Lille** (19:08 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487367 Byte, `Last-Modified: Tue, 01 Dec 2026 10:29:32 GMT`, MD5 `9821513288ffbdaba5c34b1ea4eea97e`. Gegenüber S12-LW geändert (vorher 3487678 Byte, 30.11.2026 07:38:35 GMT).
- Zeile `2x3x7` der Haupttabelle wörtlich (Tags entfernt): „⟨2×3×7:35⟩ 35 42 ⟨2×3×3:15⟩ + ⟨2×3×4:20⟩ … C 1“. Unverändert.
- Alle Einträge der Haupttabelle mit den Kanten 2 und 3 (in jeder Reihenfolge) ausgelesen: von ⟨2×3×3:15⟩ bis ⟨2×3×32:160⟩ und alle Permutationen, jeweils genau 5m Produkte, keiner darunter.
- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x8.html` → 200, 4583 Byte, `Last-Modified: Fri, 29 May 2026 18:30:30 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x12.html` → 200, 4215 Byte, `Last-Modified: Fri, 29 May 2026 18:30:59 GMT`, unverändert.

**5. Register Palomar** (19:09 bis 19:10 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`, „curl: (56) CONNECT tunnel failed, response 403“. Weiter gesperrt, kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter, weiter mit `?cursor=<next>` bis kein `next` mehr kam: 89 Seiten, alle 200, 2202 Einträge, alle IDs verschieden, `totals` `{"results": 2202, "projects": 1670}`, `revision` 2126, `dropped` leer (S12-LW: 1815, `revision` 1703).
- Mit `published_at` nach dem neuesten Eintrag aus S12-LW (PALOMAR-2026-11-30-000046, 14:12:32Z): 406 Einträge.
- Über alle 2202 Einträge (ganzer JSON-Datensatz je Eintrag), ohne Groß-/Kleinschreibung, dasselbe Fachmuster wie in S12-LW (`matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)|<3, ?2, ?m>|⟨4, ?2, ?m⟩|5k ?\+ ?[23]|24k|3x2x|2x3x|3×2×|2×3×`): 19 Treffer, davon 16 wie in S12-LW und drei neu:
  - PALOMAR-2026-12-03-000032 (09:15:06Z) „The tensor rank of 3x2x8 matrix multiplication is 40 over every field“ und PALOMAR-2026-12-03-000060 (13:01:38Z) „A lower bound 24k+16 for the tensor rank of 3x2x(5k+3) matrix multiplication over every field“: beide mit `source.repository` = `Justus42/matmul-rank-n2m`, Commit `f67037ce`, also Einträge zu diesem Repo. Keine Steigung über 24/5.
  - PALOMAR-2026-12-04-000034 (09:15:00Z) „Zero-Mathlib Lean 4.35.0 Formalization of Blaser's 5/2 m^2 - 3m Matrix-Multiplication Rank Bound, Strassen-Winograd Rank 7, …“ (fremdes Repo `0thernes/coded-pir-mlwe-complexity-lab`): Zusammenfassung gelesen; quadratische Formate ⟨m,m,m⟩, ⟨2,2,2⟩ und Substitutionsschranken 2m² − m. Nichts zu ⟨n,2,m⟩.
- Muster zur Zusatzfrage über alle 2202 Einträge: `402 ?/ ?83|402 ?\\?cdot ?m|402\s*\*\s*m|slope_402|24/5|4\.8\b|606 ?/ ?125|150 ?/ ?31|rank_three_two_slope|asymptotic (lower )?bound.*\(?3, ?2`. Treffer nur über „4.8“ in Satznummern fachfremder Einträge (2026-11-29-000143, 2026-11-28-000066, 2026-11-22-000002, 2026-11-17-000005, 2026-10-19-000003, 2026-10-14-000005; Fundstellen gelesen, etwa „Lemma 4.8“, „Remark 4.8“). Nichts zu ⟨n,2,m⟩.
- Such-Schnittstelle `?q=<q>` (alle 200, Zahl der gelieferten Einträge): `matrix multiplication` 23, `tensor rank` 22 (neu gegenüber S12-LW jeweils nur die drei oben und 2026-12-02-000005, „Determine A217990(20) …“, Boolesche Matrixpotenzen, fachfremd), `MatMulRank` 5, `Justus42` 5, `Hopcroft Kerr` 5 (jeweils die fünf Einträge zu diesem Repo), `3x2xm` 0, `402/83` 0, `lower bound slope` 4 (2026-12-06-000012 Sendov, 2026-12-04-000012 und 2026-12-03-000105 Mischnetze, 2026-11-29-000083 Beatty-Folgen; fachfremd), `24/5` 25 mit weiterer Seite (unscharfe Volltextsuche; nicht einzeln gelesen, die Musterprüfung über alle Einträge oben deckt sie ab).
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 522287 Byte; neuester Eintrag PALOMAR-2026-12-06-000061 (18:32:57Z).
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. Weitere Quellen** (19:10 bis 19:13 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=<n>` (alle 200; ohne Schlüssel höchstens 25 je Seite, eine Anfrage mit `size=100` → 400):
  - `"matrix multiplication" AND rank` (6) → 156, neueste 24808628, 24798718, 24776315, 24658627, 24631521, 24539185.
  - `"tensor rank" AND "lower bound"` (6) → 41, neueste 24699561, 24658627, 22919848, 24902423, 24877807, 24866756.
  - `"3x2x" OR "2x3x" OR "<3,2,m>" OR "(3,2,m)"` (6) → 143, die gelieferten sechs fachfremd (Bauwesen, Landwirtschaft, Geodaten, Folgen).
  - `"Hopcroft" AND "Kerr"` (6) → 3: 13268071 und 3342161 (Meeresbiologie), 21895176 („The Exact F2-Rank of 2x3 by 3x4 Matrix Multiplication“, 11.08.2026, vor dem Stichtag, nur ⟨2,3,4⟩ über F₂).
  - Alle Datensätze seit dem Stichtag zu drei Anfragen vollständig seitenweise geholt: `"matrix multiplication" AND created:[2026-11-30T15:00:00 TO *]` (106), `"tensor rank" AND created:[…]` (64), `"bilinear" AND "rank" AND created:[…]` (76); zusammen 151 verschiedene Datensätze. Ganze Metadaten je Datensatz durchsucht nach `⟨ ?[34n] ?, ?2 ?,|<[34n] ?, ?2 ?,|\([34n] ?, ?2 ?, ?[m0-9]|\b[34n] ?[x×] ?2 ?[x×]|\b2 ?[x×] ?[34n] ?[x×] ?[m0-9]|n2m|Hopcroft|24 ?/ ?5|402 ?/ ?83|24m|slope`. Drei Treffer:
    - 24732045 (01.12.2026), Stapleton, „Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds: R_K(<3,3,m>) >= 6m + 1 and R_K(<n,l,m>) >= (n+l)m + n - 2“. Beschreibung gelesen: Satz A betrifft ⟨3,3,m⟩, Satz B gilt wörtlich nur „for all n >= 4, l >= 3, n-1 <= (l-1)m“. Der Fall l = 2, also ⟨n,2,m⟩, ist ausgeschlossen. Eine Schranke für ⟨3,3,m⟩ gibt keine untere Schranke für ⟨3,2,m⟩. Für die Zusatzfrage ohne Belang. Nicht weiter geprüft.
    - 24731850 und 24806674: „slope“ in fachfremdem Zusammenhang (Irrfahrten, Billard).
  - Außerdem Beschreibungen gelesen: 24836644 („Lower bounds of 32 and 39 for binary matrix multiplication“, ⟨3,4,4⟩ und ⟨4,4,4⟩ über F₂), 24874614 (strukturierte Produkte 3×3 und 4×4), 24793763 (strukturierte Matrixmultiplikation), 24829787 (De-Groote-Äquivalenz), 24776315 (⟨3,3,3⟩ mit 25 Termen), 24891762 („AI and Mathematics Research: Monthly Report, November 2026“, Musterprüfung ohne Treffer). Nichts zu ⟨n,2,m⟩.
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Fragen 518174, 518171, 518080, 492800, 458779, 421890, 151058, wie in S12-LW. `…search?q=%22Hopcroft%22+%22Kerr%22&tab=newest` → 200: 126164, 57725 (Strassen, alt). Nichts Neues.
- ECCC: `curl -sS https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent → `000`, „curl: (52) Empty reply from server“ (19:11 UTC). Kein Versuch mit anderer Kennung, kein Umweg. ECCC nicht gesichtet.
- mathnet.ru (keine Pflichtquelle, für die Zusatzfrage versucht): `curl -sS https://www.mathnet.ru/` → 403; `https://www.mathnet.ru/php/search.phtml?…` → 403 (11485 Byte); `https://mathnet.ru/` → 301. Ohne gesetzten User-Agent; kein Versuch mit anderer Kennung, kein Umweg. Nicht gesichtet.
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` → 200, eine zitierende Arbeit: arXiv:2609.22054, schon bekannt. Dasselbe für arXiv:2609.22054 → 200, keine zitierende Arbeit. Die Stichwortsuche `…/paper/search?query=…` → zweimal 429 (gedrosselt, ohne Schlüssel); nicht gesichtet.
- hexagonmath.org und cairn-commons.com (im Radar unter `erkundung/radar/` genannt, keine Pflichtquellen): `curl -sS https://hexagonmath.org/search?advanced=1&msc=15A69` und `curl -sS https://cairn-commons.com/problems/matmul-3x3-rank` → `000`, der Proxy der Umgebung lehnt die Verbindung ab (403). Kein Umweg, nicht gesichtet.
- Allgemeine Websuche (Suchwerkzeug der Sitzung, keine Seite abgerufen), wörtlich: „lower bound tensor rank <3,2,m> matrix multiplication slope better than 24/5“ und „"(n,2,m)" OR "3x2xm" matrix multiplication rank lower bound 2026 new“. Treffer nur arXiv:2609.14393 (Fassungen v1 und aktuell), arXiv:2609.22054, fallnlove/mm325_proof, arXiv:2603.07280, 1206.1530, 1706.04225, 2610.01639, 1804.09124, 1102.0072. Keine Arbeit mit einer Steigung über 24/5 für ⟨3,2,m⟩ oder ⟨n,2,m⟩.

### Zusatzfrage: Steigung über 24/5

**Nicht gefunden.** In den erreichbaren Quellen (arXiv bis zur cs.CC-Liste vom 04.12.2026 und der API, Register Palomar mit 2202 Einträgen, Zenodo seit dem Stichtag, openai/math, FMM-Lille, MathOverflow, Semantic Scholar über Zitate, allgemeine Websuche) nennt keine fremde Arbeit eine untere Schranke für den Rang von ⟨3,2,m⟩ oder ⟨n,2,m⟩, deren Steigung in m über 24/5 liegt, also auch keine mit Steigung von mindestens 402/83 ≈ 4,8434.

Was sich fand, nur zur Einordnung, nicht geprüft:

- Yang, arXiv:2609.14393 v3: ⌈(24m+2)/5⌉ für ⟨3,2,m⟩, Steigung 24/5; (n+2)m + n − 3 für m ≥ n ≥ 4, Steigung n + 2 in m für festes n. Für n = 3 wäre n + 2 = 5, die Formel gilt aber erst ab n ≥ 4 und betrifft ⟨3,2,m⟩ nicht.
- Tsyganov u. a., arXiv:2609.22054 v1: R(⟨3,2,m⟩) > 24m/5, Steigung 24/5 (Gewinn nur in der Konstante).
- Zenodo 24732045: (n+l)m + n − 2 nur für l ≥ 3; ⟨n,2,m⟩ ausgeschlossen.
- Einträge dieses Repos bei Palomar (24k+11, 24k+16, m = 7, 8): Steigung 24/5. Sie sind keine fremden Arbeiten.
- Die Vorarbeit unter `erkundung/literatur/` nennt weitere ältere Schranken (Ja'Ja'–Takche ⌈105m/23⌉ nur über F₂, Nazarov 2023 mit 4(1 + q⁻³)·m über F_q, Grenzrangschranken um 18m/5), alle unter 24/5. Diese Quellen wurden in dieser Wache nicht selbst nachgesehen.

Für ⟨n,2,m⟩ mit n ≥ 4 ist die Steigung in m schon bei Yang n + 2 > 24/5. Die Zusatzfrage ist hier nach dem Ziel der Stufe gelesen (strengere Lesart wäre: jede Steigung über 24/5 für irgendein n). Für n ≥ 4 ist das bekannt (Yang) und berührt das Ziel der Stufe 13 für ⟨3,2,m⟩ nicht, weil eine Schranke für ⟨n,2,m⟩ mit größerem n keine untere Schranke für ⟨3,2,m⟩ gibt. Den Fall stelle ich dem Orchestrator zur Entscheidung, Abbruchregel 3 sehe ich darin nicht.

### Ergebnis für die Abbruchregel 3

Nicht gefunden: keine neue Fassung von 2609.14393 oder 2609.22054; kein neuer Commit in fallnlove/mm325_proof; in openai/math nur eine fachfremde neue Familie (Nr. 381, vierdimensionale Topologie) und sechs fachfremde neue Verzeichnisse in `preprints/`; keine cs.CC-Arbeit zu ⟨n,2,m⟩ seit S12-LW; kein Registereintrag, kein Zenodo-Datensatz und kein Repo-Commit mit einer Steigung über 24/5 für ⟨3,2,m⟩, und keiner mit einer Steigung von mindestens 402/83. Die neuen Verfahren in dronperminov/FastMatrixMultiplication für ⟨2,3,10⟩, ⟨2,3,11⟩, ⟨2,3,13⟩ haben 5m Produkte. Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math: neu `231fff3d` (zwei Commits vom 04.12.2026), eine neue Familie in `CONTENTS.md` (Nr. 381), sechs neue Verzeichnisse in `preprints/`, alle fachfremd.
- cs.CC: Tageslisten vom 01.12. bis 04.12.2026 vollständig nach Titeln gelesen (die neueste Liste ist die vom Freitag, 04.12.2026); nichts zu ⟨n,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 2202 Einträge durchgesehen; drei neue Fachtreffer, zwei davon Einträge zu diesem Repo, einer zu quadratischen Formaten. www.palomar-registry.org weiter gesperrt.
- FMM-Lille: Haupttabelle (geändert am 01.12.2026 10:29 GMT, alle ⟨2×3×m⟩ bis m = 32 weiter mit 5m), Seiten 2x3x7, 2x3x8 und 2x3x12 direkt gelesen, unverändert.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: „curl: (56) CONNECT tunnel failed, response 403“ |
| zenodo.org (API) | ja (ohne Schlüssel höchstens 25 Datensätze je Seite) |
| mathoverflow.net | ja |
| api.semanticscholar.org | Zitate ja; Stichwortsuche nein (429, gedrosselt) |
| eccc.weizmann.ac.il | nein: ohne gesetzten User-Agent `000`, „curl: (52) Empty reply from server“; kein Versuch mit anderer Kennung |
| www.mathnet.ru | nein: 403 ohne gesetzten User-Agent; kein Versuch mit anderer Kennung |
| hexagonmath.org, cairn-commons.com | nein: vom Proxy der Umgebung abgelehnt (403) |

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC, mathnet.ru, hexagonmath.org und cairn-commons.com nicht gesichtet. Von Zenodo nur Datensätze, die die drei Anfragen liefern; von MathOverflow nur die neuesten Treffer. Palomar nur, was die Schnittstelle zum Stand `revision` 2126 liefert. Die Volltexte von Yang und Tsyganov u. a. wurden in dieser Wache nicht neu gelesen; die Einordnung ihrer Steigung stammt aus den Zusammenfassungen und früheren Einträgen dieser Datei. Die cs.CC-Liste für Montag, 07.12.2026, war zur Zeit der Wache nicht erschienen.

---

## 07.12.2026 (zu Beginn von Stufe 14)

Auftrag S14-R1-D (Rolle Literaturwächter), Runde 1 der Stufe 14, Tor-Punkt 5. Zeiten aus den Git-Zeitstempeln der Commits auf dem Zweig `claude/project-thread-dk8d92` (Ausgangspunkt `331e17b`, Protokoll 0.16). Das wörtliche Suchprotokoll steht in diesem Eintrag. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung, auch nicht bei ECCC oder mathnet.ru). Kein Formular, keine Anmeldung, keine Einreichung, kein Kontakt nach außen.

Stichtag ist der letzte Eintrag dieser Datei (S13-R1-C, 06.12.2026, Abfragen von 19:06 bis 19:13 UTC). Vergleichsstand von dort: arXiv:2609.14393 v3 (12.10.2026), arXiv:2609.22054 v1 (18.09.2026), fallnlove/mm325_proof `759cf4a8`, openai/math `231fff3d`, dronperminov/FastMatrixMultiplication `b9778e84`, wcgbg/tensor-rank-lower-bound `9db3d215`, mkauers/matrix-multiplication `12c26b29`, solven-eu/matmulcatalog `703a136b`, cs.CC-Tagesliste vom 04.12.2026, FMM-Lille Haupttabelle `Last-Modified` 01.12.2026 10:29:32 GMT mit 3487367 Byte, Register Palomar 2202 Einträge, `revision` 2126, neuester Eintrag PALOMAR-2026-12-06-000061 (18:32:57Z).

Zusatzfrage aus Stufe 14 (Protokoll Abschnitt 3, Tor-Punkt 5): Ist für das Format ⟨3,2,m⟩ eine untere Schranke für den Rang bekannt, die für ein m ≥ 12 über ⌈(24m+2)/5⌉ liegt oder deren Steigung in m über 24/5 liegt, und über welchen Körpern? Maßstab für Abbruchregel 3 (Stufe 14): eine fremde Arbeit, die für ⟨3,2,m⟩ selbst 24m + 7 ≤ 5·R für jedes m ≥ 12 über jedem Körper oder eine Steigung von mindestens 1647/340 (≈ 4,8441) über jedem Körper enthält, oder eine Aussage, aus der das für n = 3 folgt; ein Teilfund (einzelne m, bestimmte Körper) ist sofort zu melden. Vorarbeit ohne Status, nur gelesen: `erkundung/literatur/literatur-nachpruefung.md`, `erkundung/literatur/gemini-deep-research-barrieren-notiz.md`, `erkundung/literatur/chatgpt-nazarov-lesung.md` (Anfang). Was dort steht, gilt hier nicht als gegeben; es dient nur als Liste von Stellen, die nachzusehen sind.

### Suchprotokoll

Alle Abfragen am 07.12.2026 ab 07:35 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (07:35 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200. Submission history: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200. Submission history: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. cs.CC und arXiv-Suche** (07:35 bis 07:37 UTC)

- `curl -s https://arxiv.org/list/cs.CC/new` → 200, Kopf „Showing new listings for Monday, 7 December 2026“ (New submissions 6, Cross submissions 5, Replacement submissions 7). Alle 18 Titel gelesen:
  - neu: 2612.06348 (temporale Homomorphismen), 2612.06725 (Raz, „Exponential Lower Bounds for Non-Commutative Circuits“), 2612.07561 (lokal korrigierbare Codes), 2612.07697 (Sparsität von Faktoren), 2612.07749 (Bin Packing), 2612.07975 (Lee, „Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication“);
  - Querverweise: 2612.06342, 2612.07293, 2612.07629, 2612.07662, 2612.07873 (Optimierung, Spiele, Packungen, Quanten);
  - Ersetzungen: 2602.10948, 2612.04069, 2507.03687, 2607.03278, 2609.21567, 2611.13347, 2611.31831 (fachfremd).
- Zusammenfassungen über `https://export.arxiv.org/api/query?id_list=2612.07975,2612.06725,2612.07697` → 200 gelesen:
  - 2612.07975 (Keewoo Lee, eingereicht 04.12.2026 18:58:18Z, v1): bilinearer Rang Θ_α(N²) für N×N mal N×⌊N^α⌋ über jedem Körper, für festes 0 ≤ α < 2/(5 log 5). Obere Schranke in der Asymptotik, die untere ist die triviale N². Nichts zu ⟨3,2,m⟩.
  - 2612.06725 (Raz): nichtkommutative Schaltkreise. Fachfremd.
  - 2612.07697: Sparsität von Faktoren. Fachfremd.
- arXiv-API `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8` (alle 200):

| q | sortBy | Gesamtzahl | neueste Treffer | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 56 | 2611.37796, 2611.36285, 2611.01055, 2609.18722, 2609.14393v3, 2609.06725v2, 2608.16649, 2608.10179 | wie S13-R1-C |
| `cat:cs.CC AND abs:"matrix multiplication"` | submittedDate | 256 | 2612.03901v2, 2612.02236, 2612.02080, 2611.37796, 2611.36285, 2611.34814, 2611.34664, 2611.09764 | wie S13-R1-C |
| `cat:cs.CC AND abs:"lower bound" AND abs:"matrix multiplication"` | submittedDate | 91 | 2611.37796, 2611.34814, 2611.06608, 2611.02684, 2610.01639, 2609.06725v2, 2608.19092, 2606.08363 | wie S13-R1-C |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 33 | 2611.37796, 2611.36285, 2609.18722, 2609.14393v3, 2609.06725v2, 2607.02241v2, 2605.21738v2, 2604.01386v2 | wie S13-R1-C |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 330 | 2612.05934, 2602.23105v2, 2612.02236, 2611.31869v2, 2611.37796, 2611.36285, 2611.36027, 2611.34814 | wie S13-R1-C |
| `ti:"matrix multiplication"` | lastUpdatedDate | 664 | 2612.07975, 2606.04652v2, 2612.05729, 2611.40250, 2611.38484, 2601.07508v3, 2609.39816v2, 2611.31937 | neu: 2612.07975 (s. o.), 2606.04652v2 (Kommunikation im Niedrigbandbreiten-Modell, fachfremd) |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | 2609.14393v3, 2609.22054, 1209.2184 | wie S13-R1-C |
| `abs:"bilinear complexity" AND abs:"lower bound"` | lastUpdatedDate | 4 | 2609.06725v2, 2603.07280v11, 2402.04134, 1003.4679 | wie S13-R1-C |
| `au:Yang AND abs:"tensor rank"` | lastUpdatedDate | 19 | 2609.14393v3, 2609.18722, 2604.18785, 2601.01877, 2502.19578v3, 2411.14676, 2406.19995, 2305.06563v4 | wie S13-R1-C |
| `abs:"substitution method" AND abs:"matrix multiplication"` | lastUpdatedDate | 5 | 2610.11823v3, 2209.11040, 1705.09652, 1608.07486, 1601.08229 | wie S13-R1-C |
| `abs:"tensor rank" AND abs:"Lean"` | lastUpdatedDate | 2 | 2609.18722, 2608.16649 | wie S13-R1-C |
| `ti:"lower bound" AND abs:"matrix multiplication"` | lastUpdatedDate | 58 | 2612.02236, 2611.39095v2, 2611.40250, 2610.24377, 2609.14393v3, 2610.15426, 2610.01639, 2609.38835 | wie S13-R1-C; zu ⟨n,2,m⟩ nur Yang |
| `abs:"tensor rank" AND abs:"lower bound"` | lastUpdatedDate | 52 | 2509.11834v16, 2612.02956, 2611.37796, 2611.01028v2, 2611.01055, 2609.33025, 2411.11729v5, 2609.06725v2 | wie S13-R1-C |
| `abs:"bilinear" AND abs:"matrix multiplication" AND abs:"lower bound"` | lastUpdatedDate | 11 | 2611.34814, 2609.06725v2, 2603.07280v11, 2511.17236v2, 2107.09834v4, 1707.04618v2, 2105.08171, 1711.04427v2 | wie S13-R1-C |
| `abs:"multiplicative complexity" AND abs:"matrix"` | lastUpdatedDate | 16 | 2610.32987, 2607.02241v2, 2603.02398, 2501.08889, 2411.14601, 2401.17968, 2208.01078, 2107.08564 | wie S13-R1-C |
| `abs:"rectangular matrix multiplication" AND abs:"lower bound"` | lastUpdatedDate | 8 | 2606.04652v2, 2611.37796, 2609.24780, 2003.03019v2, 2307.09258v2, 2209.07016, 1708.05622v2, 1209.2184 | keine Rangschranke für ⟨3,2,m⟩ |
| `abs:"rank" AND abs:"3 x 2" AND abs:"multiplication"` | lastUpdatedDate | 0 | – | – |
| `abs:"bilinear rank" AND abs:"lower bound"` | lastUpdatedDate | 1 | 2612.07975 | s. o., nichts zu ⟨3,2,m⟩ |
| `cat:cs.CC AND submittedDate:[202612041900 TO 202612080000]` (max_results=50) | submittedDate | 0 | – | die Montagsliste oben deckt den Zeitraum ab |

**3. Repos über git (nicht über die REST-API)** (07:37 UTC)

| Befehl `git ls-remote https://github.com/<repo> HEAD` | Ergebnis | gegenüber S13-R1-C |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `231fff3d84657fd4e36282e32c099d048bbe6b68` | unverändert |
| dronperminov/FastMatrixMultiplication | `b9778e84aaeb0e145ad3c873a47235975b3bc52a` | unverändert |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `703a136b2aa1aaeb130e30acad681b3e64af660e` | unverändert |

openai/math: HEAD unverändert, also keine neuen Commits, keine neue Familie in `CONTENTS.md` und kein neues Verzeichnis in `preprints/` seit S13-R1-C (dort: 736 Manuskripte, 376 Familien). fallnlove/mm325_proof: keine neuen Commits.

**4. FMM-Lille** (07:37 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487367 Byte, `Last-Modified: Tue, 01 Dec 2026 10:29:32 GMT`, MD5 `9821513288ffbdaba5c34b1ea4eea97e`. Unverändert gegenüber S13-R1-C.
- Zeile `2x3x7` der Haupttabelle wörtlich (Tags entfernt): „⟨2×3×7:35⟩ 35 42 ⟨2×3×3:15⟩ + ⟨2×3×4:20⟩ .8333333333 2.853661579 C 1“. Unverändert.
- Alle 30 Einträge der Haupttabelle mit den Kanten 2 und 3 ausgelesen (m bis 32): jeweils genau 5m Produkte, keiner darunter.
- `curl -s https://fmm.univ-lille.fr/2x3x7.html` → 200, 8754 Byte, `Last-Modified: Fri, 29 May 2026 18:30:16 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x8.html` → 200, 4583 Byte, `Last-Modified: Fri, 29 May 2026 18:30:30 GMT`, unverändert.
- `curl -s https://fmm.univ-lille.fr/2x3x12.html` → 200, 4215 Byte, `Last-Modified: Fri, 29 May 2026 18:30:59 GMT`, unverändert.

**5. Register Palomar** (07:37 bis 07:38 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte.
- `curl -sS https://www.palomar-registry.org/` → `000`, „curl: (56) CONNECT tunnel failed, response 403“. Weiter gesperrt, kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` ohne Filter, weiter mit `?cursor=<next>` bis kein `next` mehr kam: 90 Seiten, alle 200, 2250 Einträge, alle IDs verschieden, `totals` `{"results": 2250, "projects": 1704}`, `revision` 2176, `dropped` leer (S13-R1-C: 2202, `revision` 2126).
- Mit `published_at` nach dem neuesten Eintrag aus S13-R1-C (PALOMAR-2026-12-06-000061, 18:32:57Z): 50 Einträge, von PALOMAR-2026-12-06-000062 bis PALOMAR-2026-12-07-000024 (07:02:51Z). Alle 50 Titel gelesen; fachfremd (Erdős-Probleme, Tannaka-Kategorien, Codes, Quantenkatalyse, Geometrie, TSP u. a.). Keiner zu Matrixmultiplikation oder Tensorrang.
- Über alle 2250 Einträge (ganzer JSON-Datensatz je Eintrag), ohne Groß-/Kleinschreibung, dasselbe Fachmuster wie in S13-R1-C (`matrix multiplication|matrix-multiplication|matmul|tensor rank|bilinear (algorithm|complexity)|multiplication tensor|strassen|hopcroft|border rank|\(n, ?2, ?m\)|⟨n, ?2, ?m⟩|⟨3, ?2, ?m⟩|\(3, ?2, ?m\)|<3, ?2, ?m>|⟨4, ?2, ?m⟩|5k ?\+ ?[23]|24k|3x2x|2x3x|3×2×|2×3×`): 19 Treffer, dieselben 19 wie in S13-R1-C, kein neuer. Darunter die fünf Einträge zu diesem Repo (4x2x4, 3x2x7, 24k+11, 3x2x8, 24k+16), keine fremden Arbeiten.
- Muster zur Zusatzfrage über alle 2250 Einträge: `1647 ?/ ?340|1647 ?\\?cdot ?m|1647\s*\*\s*m|slope_1647|402 ?/ ?83|24 ?m ?\+ ?7|yang_plus_one|24/5|4\.8\b|4\.84|606 ?/ ?125|150 ?/ ?31|rank_three_two_slope|asymptotic (lower )?bound.*\(?3, ?2`. Sechs Treffer, dieselben wie in S13-R1-C, nur über „4.8“ in Satznummern fachfremder Einträge (2026-11-29-000143, 2026-11-28-000066, 2026-11-22-000002, 2026-11-17-000005, 2026-10-19-000003, 2026-10-14-000005; Fundstellen gelesen, etwa „Lemma 4.8“, „Remark 4.8“, „Theorem 24.8“). Nichts zu ⟨3,2,m⟩.
- Such-Schnittstelle `?q=<q>` (alle 200, Zahl der gelieferten Einträge): `matrix multiplication` 23, `tensor rank` 22 (jeweils dieselben wie in S13-R1-C), `MatMulRank` 5, `Justus42` 5, `Hopcroft Kerr` 5 (jeweils die fünf Einträge zu diesem Repo), `3x2xm` 0, `1647/340` 0, `yang plus one` 0, `lower bound slope` 4 (dieselben fachfremden wie in S13-R1-C), `bilinear rank` 12 (die fünf Einträge zu diesem Repo und sieben ältere, darunter 2026-10-13-000009 ⟨3,3,3⟩ ≥ 21 und die Verfahren 9×10×11, 9×11×11; nichts zu ⟨3,2,m⟩ von fremder Hand).
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 522161 Byte.
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. Weitere Quellen** (07:39 bis 07:41 UTC)

- Zenodo-API `https://zenodo.org/api/records?q=<q>&sort=newest&size=<n>` (alle 200):
  - `"matrix multiplication" AND rank` (6) → 157, neueste 24808628, 24798718, 24776315, 24658627, 24631521, 24539185 (wie S13-R1-C).
  - `"tensor rank" AND "lower bound"` (6) → 43, neueste 24699561, 24658627, 22919848, 24905754 (neu), 24910429 (neu), 24902423.
  - `"3x2x" OR "2x3x" OR "<3,2,m>" OR "(3,2,m)"` (6) → 143, fachfremd.
  - `"Hopcroft" AND "Kerr"` (6) → 3, wie S13-R1-C.
  - Alle Datensätze seit dem Stichtag zu vier Anfragen vollständig seitenweise geholt (je `created:[2026-12-06T18:00:00 TO *]`): `"matrix multiplication"` (8), `"tensor rank"` (3), `"bilinear" AND "rank"` (5), `"lower bound" AND "matrix"` (30); zusammen 37 verschiedene Datensätze, alle Titel gelesen. Ganze Metadaten je Datensatz durchsucht nach `⟨ ?[34n] ?, ?2 ?,|<[34n] ?, ?2 ?,|\([34n] ?, ?2 ?, ?[m0-9]|\b[34n] ?[x×] ?2 ?[x×]|\b2 ?[x×] ?[34n] ?[x×] ?[m0-9]|n2m|Hopcroft|24 ?/ ?5|402 ?/ ?83|1647|24 ?m|slope|Yang`. Drei Treffer, alle fachfremd: 24907301 und 24914207 („slopes“ in Analysis und Tomographie), 24914061 („Yang and Shi“, Quantenphysik).
  - Beschreibungen gelesen: 24905754 (07.12.2026, Marszałek, LRAT-Beweisarchiv zu Rangschranken „small structured matrix products“: ⟨2,2,2⟩ = 7 und ⟨2,2,3⟩ = 11 über F₂, strukturierte Varianten kleiner Formate, Kerne wie 4x5x6), 24910429 (Multiplikationsrang von Ordnungen über Hauptidealringen), 24915831 (Nachrechnungsbericht zu endlichen Zertifikaten), 24902423 (⟨3,3,3⟩ über GF(4), lokale Vervollständigung). Nichts zu ⟨3,2,m⟩.
- MathOverflow: `curl -s "https://mathoverflow.net/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest"` → 200. Fragen 518174, 518171, 518080, 492800, 458779, 421890, 151058, wie in S13-R1-C. `…search?q=%22Hopcroft%22+%22Kerr%22&tab=newest` → 200: 126164, 57725, wie in S13-R1-C. Nichts Neues.
- ECCC: `curl -sS https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent → `000`, „curl: (52) Empty reply from server“ (07:39 UTC). Kein Versuch mit anderer Kennung, kein Umweg. ECCC nicht gesichtet.
- mathnet.ru (keine Pflichtquelle, für die Zusatzfrage versucht): `curl -sS https://www.mathnet.ru/` → 403 (318 Byte); `https://mathnet.ru/` → 301. Ohne gesetzten User-Agent; kein Versuch mit anderer Kennung, kein Umweg. Nicht gesichtet.
- Semantic Scholar: `https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.14393/citations?fields=title,externalIds,publicationDate&limit=50` → erst 429, nach 20 Sekunden 200: eine zitierende Arbeit, arXiv:2609.22054, schon bekannt. Dasselbe für arXiv:2609.22054 → 200, keine zitierende Arbeit. Stichwortsuche `…/paper/search?query=…` → 429 (gedrosselt, ohne Schlüssel); nicht gesichtet.
- hexagonmath.org: `curl -sS https://hexagonmath.org/` → `000`, vom Proxy der Umgebung abgelehnt (403). Kein Umweg, nicht gesichtet.
- Volltexte für die Zusatzfrage: `curl -s https://arxiv.org/pdf/2609.14393v3` → 200 (110075 Byte) und `curl -s https://arxiv.org/pdf/2609.22054v1` → 200 (367805 Byte), mit `pdftotext` gelesen (Sätze, Einleitung, Schluss von Abschnitt 4.1).
- Allgemeine Websuche (Suchwerkzeug der Sitzung, keine Seite abgerufen), wörtlich: „lower bound tensor rank <3,2,m> matrix multiplication 24m+7 every field“ und „"3x2xm" OR "(3,2,m)" matrix multiplication rank lower bound slope December 2026“. Treffer nur arXiv:2609.14393, 2609.22054, 2603.07280, 2609.06725, 1705.09652, 1706.04225, 2611.09716, 1102.0072, 2210.01183, 2610.01639, 1206.1530, 1210.8368, 2609.18722. Keine Arbeit nach dem 04.12.2026, keine mit einer Schranke über ⌈(24m+2)/5⌉ oder einer Steigung über 24/5 für ⟨3,2,m⟩. Die Zusammenfassung des Suchwerkzeugs nannte zu 2609.14393 eine Zeile „r ≥ 5m by integrality“ als mögliche Steigung 5; im Volltext ist das der zweite Zweig einer Fallunterscheidung im Beweis von Satz 1 (Abschnitt 4.1: im ersten Zweig r ≥ (24m+2)/5, im zweiten r ≥ 5m), also keine Schranke mit Steigung 5. Der Satz selbst lautet „Theorem 1. For m ≥ 3, R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉“.

### Zusatzfrage: Schranke über ⌈(24m+2)/5⌉ für ein m ≥ 12 oder Steigung über 24/5

**Nicht gefunden.** In den erreichbaren Quellen (arXiv bis zur cs.CC-Liste vom 07.12.2026 und der API, Register Palomar mit 2250 Einträgen, Zenodo seit dem Stichtag, openai/math, FMM-Lille, MathOverflow, Semantic Scholar über Zitate, allgemeine Websuche) nennt keine fremde Arbeit für ⟨3,2,m⟩ eine untere Schranke, die für ein m ≥ 12 über ⌈(24m+2)/5⌉ liegt, über keinem Körper, und keine mit einer Steigung in m über 24/5. Also auch keine mit 24m + 7 ≤ 5·R für jedes m ≥ 12 und keine mit Steigung von mindestens 1647/340 ≈ 4,8441. Ein Teilfund (einzelne m oder bestimmte Körper) liegt ebenfalls nicht vor.

Was sich fand, nur zur Einordnung, nicht geprüft:

- Yang, arXiv:2609.14393 v3 (Volltext gelesen): Satz 1, ⌈(24m+2)/5⌉ für m ≥ 3 über jedem Körper, Steigung 24/5. Für m ≥ 12 ist das genau die Vergleichsgröße der Frage, nicht darüber. Satz 2, (n+2)m + (n − 3) für m ≥ n ≥ 4, betrifft ⟨3,2,m⟩ nicht.
- Tsyganov u. a., arXiv:2609.22054 v1 (Volltext gelesen): Satz 1, R_K(⟨3,2,m⟩) > 24m/5 für jeden Körper K und m ≥ 1. Schreibt man 24m = 5q + s mit 0 ≤ s ≤ 4, gibt das R ≥ q + 1, Yang gibt q + 1 für s ≤ 3 und q + 2 für s = 4. Die Schranke liegt also für kein m über ⌈(24m+2)/5⌉ (Gewinn gegenüber ⌈24m/5⌉ nur bei 5 | m).
- Ja'Ja'–Takche 1985 (zitiert in 2609.22054): ⌈105m/23⌉ nur über F₂. Wegen 105/23 < 24/5 liegt sie für jedes m ≥ 1 höchstens bei ⌈(24m+2)/5⌉, also nicht darüber.
- Bläser 1999 (zitiert in 2609.22054): für m = 5 nur 22.
- Die Vorarbeit unter `erkundung/literatur/` nennt dazu Nazarov 2023 mit ⌈4m(1 + q⁻³)⌉ über F_q (über F₂ 4,5·m) und Grenzrangschranken um 18m/5 bzw. die Decke 14m/3 + 4/3 für den Grenzrang über ℂ, alle unter 24/5. Diese Quellen wurden in dieser Wache nicht selbst nachgesehen.
- Die Einträge dieses Repos bei Palomar (24k+11, 24k+16, m = 7, 8) sind keine fremden Arbeiten.

Schranken für ⟨n,2,m⟩ mit n ≥ 4 (Yang, Satz 2, Steigung n + 2) sind nach Abbruchregel 3 der Stufe 14 kein solcher Fall.

### Ergebnis für die Abbruchregel 3

Nicht gefunden: keine neue Fassung von 2609.14393 oder 2609.22054; kein neuer Commit in fallnlove/mm325_proof, openai/math, dronperminov/FastMatrixMultiplication, wcgbg/tensor-rank-lower-bound, mkauers/matrix-multiplication, solven-eu/matmulcatalog; in cs.CC am 07.12.2026 nur 2612.07975 zu Matrixmultiplikation (Asymptotik dünner Rechteckformate, keine Schranke für ⟨3,2,m⟩); kein neuer Registereintrag und kein Zenodo-Datensatz zu ⟨3,2,m⟩. Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: Versionsliste direkt gelesen, v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `231fff3d`: unverändert, also keine neuen Commits, keine neue Familie in `CONTENTS.md`, keine neuen Verzeichnisse in `preprints/`.
- cs.CC: Tagesliste vom Montag, 07.12.2026 (die erste nach der vom 04.12.2026), alle 18 Einträge nach Titeln gelesen, drei Zusammenfassungen; nichts zu ⟨3,2,m⟩.
- Register Palomar: erreichbar (Startseite und Daten), 2250 Einträge durchgesehen, 50 neue seit S13-R1-C, kein neuer Fachtreffer. www.palomar-registry.org weiter gesperrt.
- FMM-Lille: Haupttabelle unverändert (01.12.2026 10:29 GMT, alle ⟨2×3×m⟩ bis m = 32 weiter mit 5m), Seiten 2x3x7, 2x3x8 und 2x3x12 direkt gelesen, unverändert.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, pdf, export-API über https) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja |
| palomar-registry.org, data.palomar-registry.org | ja (200) |
| www.palomar-registry.org | nein: „curl: (56) CONNECT tunnel failed, response 403“ |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | Zitate ja (nach einem 429 beim ersten Versuch); Stichwortsuche nein (429, gedrosselt) |
| eccc.weizmann.ac.il | nein: ohne gesetzten User-Agent `000`, „curl: (52) Empty reply from server“; kein Versuch mit anderer Kennung |
| www.mathnet.ru | nein: 403 ohne gesetzten User-Agent; kein Versuch mit anderer Kennung |
| hexagonmath.org | nein: vom Proxy der Umgebung abgelehnt (403) |

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC, mathnet.ru und hexagonmath.org nicht gesichtet. Von Zenodo nur Datensätze, die die Anfragen liefern; von MathOverflow nur die neuesten Treffer. Palomar nur, was die Schnittstelle zum Stand `revision` 2176 liefert. Die Volltexte von Yang und Tsyganov u. a. wurden nur an den Sätzen, der Einleitung und der genannten Beweisstelle gelesen, nicht im Ganzen geprüft. Die cs.CC-Liste für Dienstag, 08.12.2026, war zur Zeit der Wache nicht erschienen.

## 13.12.2026 (Stufe 16, Auftrag S16-06)

Auftrag S16-06 (Literaturwache, Nachtrag in der YAML, Schlusslauf), Schritt 1. Grundlage: `PROTOKOLL.md` Version 0.20, Abschnitt 7 und Abschnitt 3, Stufe 16 (Literaturwache mit Zusatzfrage, Abbruchregel 3). Eine Claude-Code-Sitzung, Zweig `claude/pensive-brown-vifjx2` aus `main` bei `38d0274`. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl und git über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung). Kein Formular, keine Anmeldung, keine Einreichung, kein Kontakt nach außen. Uhrzeiten sind Ausgaben von `date -u` in der Sitzung. Diese Wache setzt keinen Status; den Status setzt Justus.

Stichtag und Vergleichsstand ist die letzte Wache, `lit/LESUNG-2026-12-08-S15.md` (S15-R1-D, 08.12.2026, Abfragen 13:55 bis 14:01 UTC): arXiv:2609.14393 v3, arXiv:2609.22054 v1, fallnlove/mm325_proof `759cf4a8`, openai/math `231fff3d` (736 Manuskripte, 376 Familien), dronperminov/FastMatrixMultiplication `d57975dc`, wcgbg/tensor-rank-lower-bound `9db3d215`, mkauers/matrix-multiplication `12c26b29`, solven-eu/matmulcatalog `703a136b`, Sergio280/lean-kronecker-tensor-rank `39799dfb`, cs.CC-Liste vom 08.12.2026, FMM-Lille Haupttabelle `Last-Modified` 01.12.2026 10:29:32 GMT mit 3487367 Byte, Register Palomar 2342 Einträge, `revision` 2270, neuester Eintrag PALOMAR-2026-12-08-000052 (13:22:18Z).

Vorarbeit ohne Status, nur als Liste nachzusehender Stellen gelesen: `erkundung/stufe16/chatgpt-gegenlesung-eintragstext.md` (Abschnitt 2, Prioritätssuche, Stand 13.12.2026), `erkundung/literatur/gemini-deep-research-3-2-m-2026-12-13.pdf` (per Stichwortsuche), `erkundung/literatur/` und `erkundung/radar/` nur dem Namen nach. Was dort steht, gilt hier nicht als gegeben.

**Zusatzfrage** (Abschnitt 3, Stufe 16): Ist ein bilineares Verfahren für ⟨3,2,m⟩ oder eine Permutation des Formats mit weniger als 5m Produkten für ein m ≥ 3 bekannt, und über welchen Körpern?

**Maßstab Abbruchregel 3** (Stufe 16): Sie greift, wenn eine fremde Arbeit ein Verfahren für ⟨3,2,m⟩ mit weniger als 5m Produkten enthält, oder eine fremde Untergrenze mit Steigung von mindestens 165/34 (≈ 4,8529) über jedem Körper. Eriksson (Lesenotiz §25) ist nach Abschnitt 3 kein solcher Fall.

### Suchprotokoll

Alle Abfragen am 13.12.2026 (Sonntag), 16:51 bis 16:58 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (16:51:03 UTC)

- `curl -s https://arxiv.org/abs/2609.14393` → 200, 37942 Byte. Submission history wörtlich: „[v1] Sun, 13 Sep 2026 09:06:39 UTC (5 KB) [v2] Mon, 28 Sep 2026 08:46:13 UTC (7 KB) [v3] Mon, 12 Oct 2026 02:22:15 UTC (9 KB)“. Keine neue Fassung.
- `curl -s https://arxiv.org/abs/2609.22054` → 200, 39128 Byte. Submission history wörtlich: „[v1] Fri, 18 Sep 2026 17:46:25 UTC (8 KB)“. Keine neue Fassung.

**2. Repos über git** (16:51:05 UTC), `git ls-remote https://github.com/<repo> HEAD`, neue Stände mit `git clone --filter=blob:none --no-checkout` in leere Verzeichnisse des Arbeitsbereichs, nur gelesen:

| Repo | HEAD | gegenüber S15-R1-D |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `0a7d702ba75db81ba09de7600adeefcd637588c1` | **neu** (s. u.) |
| dronperminov/FastMatrixMultiplication | `7f37bf8c87bc4cba5f0ab3a0a426ee5b833d6ee7` | **neu** (s. u.) |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `3b41d77f62787aae42dfdc69f1a612226647bea5` | **neu** (s. u.) |
| Sergio280/lean-kronecker-tensor-rank | `39799dfb39af60d3c99516583c45628256d00f96` | unverändert |

- **openai/math:** zwei neue Commits, `2c4c41b` („Add December 12 mathematics manuscripts and Lean formalizations“, 12.12.2026) und der Merge `0a7d702`. `CONTENTS.md`: „748 manuscripts covering 379 result families“ (vorher 736 und 376). Neue Familien 382 („Arithmetic tensor geometry, periods and transcendence“), 383 („Diophantine problems“), 384 („The extended Riemann hypothesis for Dedekind zeta functions“). Zwölf neue Verzeichnisse in `preprints/`, alle mit Datum 11.12.2026: Adelic comparison for tensors and Hodge filtrations; Algebraic independence of odd zeta values; Arithmetic tensor geometry; Effective Zilber–Pink for mixed Shimura varieties; Monodromy and algebraic relations among periods; Schanuel's conjecture; The Mumford–Tate conjecture for abelian varieties; The abc conjecture; The conjectures of Leopoldt and Gross–Kuzmin; The extended Riemann hypothesis for Dedekind zeta functions; The p-adic Schanuel conjecture; Vojta's conjecture and strong Bombieri–Lang. Die `main.tex` aller neuen Manuskripte nach `matrix multiplication|tensor rank|hopcroft|langle 3,2` durchsucht: Treffer nur in Literaturangaben und Beispielen zum Exponenten ω und zum asymptotischen Spektrum, nichts zu ⟨3,2,m⟩. Die neuen Lean-Dateien (fast nur `lean/OAI/NumberTheory`, `Geometry`, `AlgebraicGeometry`, `CategoryTheory`) enthalten nach Dateinamen nichts zu Matrixmultiplikation oder Tensorrang. Die neuen Familien in `CONTENTS.md` nennen keine Matrixmultiplikation.
- **dronperminov/FastMatrixMultiplication:** zwölf neue Commits vom 08.12. und 12.12.2026 (neue Verfahren anderer Formate, darunter 2x5x8, 2x5x9, 2x6x7, 11x13x14, 14x14x16, „avivorly“- und „aviv-stack“-Verfahren). `docs/ranks.md` bei `7f37bf8c87bc4cba5f0ab3a0a426ee5b833d6ee7` gelesen: Zeilen `2x3x3` bis `2x3x16` in den Spalten ZT, Z und Q wörtlich 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, also überall genau 5m. Über alle 131 Verfahrensdateien des Baums mit einem Format aus {2, 3, m} im Namen: keine mit weniger als 5m Produkten.
- **solven-eu/matmulcatalog:** 289 Commits im aktuellen Verlauf, laufende automatische Abgleiche bis 13.12.2026, 15:21 UTC. Der frühere Stand `703a136b` ist nach eigenem Abruf vorhanden, aber kein Vorfahr des neuen HEAD (Verlauf neu geschrieben). Gelesen bei `3b41d77`: `docs/catalog.json` (11853 Verfahren) hat 107 Verfahren der Form (2,3,m) mit 3 ≤ m ≤ 32, das Minimum je m ist genau 5m. `docs/cited-bounds.json` und `docs/derived-from-cited-bounds.json` nennen für (2,3,m), 3 ≤ m ≤ 32, Werte 4m + 2 („Islam 2009“, „Generalised Waksman; commutative-only“, und „Rosowski 2019 Thm 2/3 … commutative-only“, `commutative: true`). Das sind Verfahren im kommutativen Modell, keine bilinearen Verfahren im Sinn der Zusatzfrage. `docs/lower-bounds.json` nennt für (2,3,m) nur 15 bei m = 3 (Hopcroft–Kerr), 20 und über F₂ 19 bei m = 4, 14 über F₃ bei m = 3 (Bläser); keine Schranke mit Steigung in m.

**3. Sedoglavics Tabelle (FMM-Lille)** (16:52:24 UTC)

- `curl -s https://fmm.univ-lille.fr/` → 200, 3487367 Byte, `Last-Modified: Tue, 01 Dec 2026 10:29:32 GMT`, MD5 `9821513288ffbdaba5c34b1ea4eea97e`. Unverändert gegenüber S15-R1-D.
- `curl -s https://fmm.univ-lille.fr/algo_32.html` → 200, 3479116 Byte, `Last-Modified: Wed, 04 Nov 2026 09:37:50 GMT`.
- In beiden Seiten alle Tabellenzeilen ⟨a×b×c:r⟩ ausgelesen: je 30 Formate der Form (2,3,m), m = 3 bis 32, Minimum je m genau 5m (15, 20, …, 160). Keines darunter.
- Einzelseiten → je 200: `2x3x7.html` (8754 Byte, 29.05.2026 18:30:16 GMT), `2x3x8.html` (4583 Byte, 18:30:30), `2x3x12.html` (4215 Byte, 18:30:59), `2x3x13.html` (10444 Byte, 18:31:05), `2x3x16.html` (4215 Byte, 18:31:24). Unverändert seit Mai 2026.

**4. cs.CC** (16:52:39 UTC)

- Sonntag, keine neue Tagesliste. Statt `…/list/cs.CC/new` die Wochenliste `curl -s "https://arxiv.org/list/cs.CC/pastweek?skip=0&show=2000"` → 200, 129223 Byte: Mo 07.12. (11), Di 08.12. (39), Mi 09.12. (20), Do 10.12. (11), Fr 11.12. (8) Einträge, alle Titel gelesen. Neu seit der Liste vom 08.12.2026 sind die 39 Einträge vom 09. bis 11.12. Zu Matrixmultiplikation nur 2612.16272 (Xu, Quantenalgorithmen zur Verifikation von Matrixprodukten; fachfremd). Zum Rang nur 2612.14818 (Orakelgrad; fachfremd). Nichts zu ⟨3,2,m⟩.

**5. arXiv-Suche über die API** (16:52:53 bis 16:53:46 UTC), `https://export.arxiv.org/api/query?search_query=<q>&sortBy=<s>&sortOrder=descending&max_results=8`, alle 200:

| q | sortBy | Gesamt | neu gegenüber S15-R1-D | Bewertung |
|---|---|---|---|---|
| `cat:cs.CC AND abs:"tensor rank"` | submittedDate | 57 | – | wie S15-R1-D |
| `abs:"tensor rank" AND abs:"matrix multiplication"` | submittedDate | 33 | – | wie S15-R1-D |
| `abs:"matrix multiplication" AND abs:rank` | lastUpdatedDate | 334 | 2612.16476, 2612.16414, 2611.31963v2, 2612.14593 | s. u.; die übrigen fachfremd |
| `ti:"matrix multiplication"` | lastUpdatedDate | 670 | 2612.16272, 2612.14593, 2612.13422, 2612.13042 | s. u.; 2612.13422 und 2612.13042 (dünne Matrizen, fehlende Daten) fachfremd |
| `abs:"Hopcroft" AND abs:"Kerr"` | lastUpdatedDate | 3 | – | 2609.14393v3, 2609.22054, 1209.2184 |
| `abs:"tensor rank" AND abs:"lower bound"` | lastUpdatedDate | 54 | 2612.14642 | s. u. |
| `abs:"bilinear complexity"` | lastUpdatedDate | 22 | – | neueste 2609.22054 |
| `abs:"flip graph"` | lastUpdatedDate | 123 | 2612.14593, 2612.12239 | 2612.12239 fachfremd |
| `abs:"matrix multiplication" AND abs:"scheme" AND abs:"rectangular"` | lastUpdatedDate | 7 | – | neueste 2609.05419v2, 2606.02480v2 |
| `au:Perminov` | lastUpdatedDate | 65 | – | neueste 2611.31155 (23.11.2026) |
| `au:Kauers AND abs:"matrix multiplication"` | lastUpdatedDate | 6 | – | neueste 2602.11041v3 (21.05.2026) |
| `abs:"matrix multiplication" AND abs:"lower bound" AND abs:"rank"` | lastUpdatedDate | 51 | – | wie S15-R1-D |
| `abs:"bilinear rank"` | lastUpdatedDate | 6 | – | neueste 2612.07975 |
| `abs:"3x2" AND abs:"matrix multiplication"` | lastUpdatedDate | 1 | – | 1603.01372 |
| `abs:"moving frame" AND abs:"tensor"` | lastUpdatedDate | 26 | – | fachfremd |
| `abs:"AlphaEvolve" AND abs:"matrix multiplication"` | lastUpdatedDate | 4 | – | neueste 2608.16884, 2606.13408v3 |

Zusammenfassungen über `…/api/query?id_list=2612.14593,2612.14642,2612.05729,2612.03901,2612.16272` → 200 (16:53:55 UTC) gelesen:

- 2612.14593 v1 (Fu, Mortazavi, 09.12.2026, „Applying Reinforcement Learning to Fast Matrix Multiplication via Flip Graphs“): Rangreduktion durch Flip-Graph-Wege, übertragen auf T2,3,3, T2,3,4 und T3,3,3. Volltext `https://arxiv.org/pdf/2612.14593v1` → 200 (612540 Byte), mit `pdftotext` gelesen: Tabelle der erreichten Endränge „18 17 16 15“ für T2,3,3 und „24 23 22 21 20“ für T2,3,4. Also 15 und 20, genau 5m, nichts darunter.
- 2612.14642 v1 (Ragel, 09.12.2026): Tensorrang der Determinante und Permanente n×n über F₂. Anderes Objekt.
- 2612.05729 v1 (Luu, Medley, Manolios, 03.12.2026): ACL2-Formalisierung des Zusammenhangs des Flip-Graphen über F₂. Kein Rang für (2,3,m).
- 2612.03901 v2 (Koyfman): Flip-Graphen für Produkte mehrerer Eingaben. Kein Rang für (2,3,m).
- 2612.16272 v1: s. Punkt 4.

**6. Register Palomar** (16:54:08 bis 16:54:54 UTC)

- `curl -sS https://palomar-registry.org/` → 200, 6683 Byte. `https://www.palomar-registry.org/` → `000`, vom Proxy der Umgebung abgelehnt (403). Kein Umweg.
- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` mit `?cursor=<next>` bis kein `next` mehr kam (16:54:12 bis 16:54:30 UTC): 108 Seiten, alle 200, 2691 Einträge, alle IDs verschieden, `totals` `{"results": 2691, "projects": 1994}`, `revision` 2642, `dropped` leer (S15-R1-D: 2342, `revision` 2270). 367 Einträge mit `published_at` nach 2026-12-08T13:22:18Z (darunter neue Fassungen älterer Einträge).
- Dasselbe Fachmuster wie in S15-R1-D über den ganzen JSON-Datensatz jedes Eintrags: 22 Treffer, die 20 aus S15-R1-D und zwei neue:
  - PALOMAR-2026-12-10-000009 (`registered`, Version 1, Autor Justus Jeserigk): der frühere Eintrag dieses Repos (24m + 7 ≤ 5R für m ≥ 12, 63m ≤ 13R). Keine fremde Arbeit.
  - PALOMAR-2026-12-09-000002 (Yassir Essai): Spurinvarianten einer Zerlegung von ⟨3,3,3⟩. Nicht ⟨3,2,m⟩.
- Muster zur Zusatzfrage und zur Steigung über alle 2691 Einträge (`165 ?/ ?34|1626 ?/ ?335|79 ?/ ?16|54 ?/ ?11|63 ?/ ?13|1647 ?/ ?340|402 ?/ ?83|24 ?m ?\+ ?7|24/5|4\.85|4\.84|606 ?/ ?125|223 ?/ ?46|150 ?/ ?31|fewer than 5 ?m|below 5 ?m|5m products|Pappus` u. a.): zwei Treffer. PALOMAR-2026-12-10-000009 (eigener Eintrag; „below 5m“ dort im Satz „The statements stay below 5m …“ über Untergrenzen) und PALOMAR-2026-11-21-000018 („fewer than 5 M(2^…) operations“ bei Matrixinversion; fachfremd).
- Such-Schnittstelle `?q=<q>` (alle 200; gelieferte Einträge, davon neu seit S15-R1-D): `matrix multiplication` 25 (12-10-000009, 12-09-000002), `tensor rank` 25 (dazu 12-12-000026, 12-11-000067, 12-10-000055, alle fachfremd: Erreichbarkeit linearer Abbildungen, T-Count über F₂, Abstiegspolynome), `bilinear rank` 15 (dazu 12-13-000038, Ramsey-Multiplizität; fachfremd), `Hopcroft Kerr` 6, `3x2xm` 1, `Justus42` 7 (je nur 12-10-000009 neu), `flip graph` 7 (nichts neu).
- `curl -sS https://data.palomar-registry.org/recent.json` → 200, 663366 Byte.
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**7. Zenodo** (16:55:06 bis 16:56:40 UTC)

- `https://zenodo.org/api/records?q=<q> AND created:[2026-12-08T13:00:00 TO *]&sort=newest&size=25`, seitenweise vollständig, alle 200: `"matrix multiplication"` 37, `"tensor rank"` 35, `"bilinear" AND "rank"` 39, `"lower bound" AND "matrix"` 273, `"Hopcroft" AND "Kerr"` 0; zusammen 351 verschiedene Datensätze, alle Titel gelesen. Ganze Metadaten nach dem Muster aus S15-R1-D, erweitert um `165 ?/ ?34|1626|79 ?/ ?16|54 ?/ ?11|5 ?m products|fewer than 5`, durchsucht. Treffer nur fachfremd („slope“, „Yang“ in Physik und Analysis, „(3,2,5“ in einem Code-Datensatz 25041034, „24M“ in 25107465 zu Permanenten).
- Beschreibungen gelesen (`https://zenodo.org/api/records/<id>`, 200; 25152468 erst beim zweiten Abruf, vorher 500):
  - 24979807 (Peng, Wu, 08.12.2026 15:43 UTC, „All-field lower bounds for three small matrix multiplication tensors“): R(⟨3,3,4⟩) ≥ 26, R(⟨3,4,4⟩) ≥ 32, R(⟨4,4,4⟩) ≥ 37 über jedem Körper, mit Yangs R(⟨2,3,4⟩) = 20 als Eingabe. Keine Schranke mit Steigung für ⟨3,2,m⟩, kein Verfahren.
  - 25108742 (Rudich, Rousseau): Software zu ⟨3,3,3⟩ über F₂. Nicht ⟨3,2,m⟩.
  - 25081107 (Demin): strukturierte Matrixmultiplikation im Strassen-Bereich. Nicht ⟨3,2,m⟩.
  - 25152468: Text vorwiegend auf Persisch, zum Exponenten ω. Nicht ⟨3,2,m⟩.
  - Die übrigen Titel zu Matrixmultiplikation (Verfahren 5x7x25, 7x7x22, 4x17x22, 4x12x17, 6x16x19, 6x8x24, 6x12x17; Jet-Algebren; Oktonionen über F₂; Kreuzprodukt) betreffen andere Formate oder Algebren.

**8. Weitere Quellen** (16:57:11 UTC)

- MathOverflow: `…/search?q=%22tensor+rank%22+%22matrix+multiplication%22&tab=newest` → 200, Fragen 518171, 518080, 492800, 458779, 421890, 151058 (518174 aus S15-R1-D steht nicht mehr in der Liste). `…/search?q=%22Hopcroft%22+%22Kerr%22&tab=newest` → 200, 126164, 57725. Nichts Neues.
- ECCC: `curl -sS https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent → `000`, „curl: (52) Empty reply from server“. Kein Versuch mit anderer Kennung. Nicht gesichtet.
- Semantic Scholar, Zitate: arXiv:2609.14393 → 200, eine zitierende Arbeit (arXiv:2609.22054, bekannt); arXiv:2609.22054 → 200, keine.
- Allgemeine Websuche (Suchwerkzeug der Sitzung, Modus standard, keine Seite abgerufen), wörtlich:
  1. „"3x2" OR "2x3x" matrix multiplication bilinear algorithm fewer than 5m multiplications December 2026“ → Treffer arXiv:2609.22054, 2106.08090, 1904.07683, 1508.01110, 2609.18722, 2610.01639, 2601.05272, 2603.07280, 2609.32388, 2609.06725. Die Zusammenfassung des Werkzeugs nennt kein neues Verfahren für dieses Format.
  2. „tensor rank <3,2,m> matrix multiplication lower bound slope 165/34 OR 1626/335 OR "4.85"“ → Treffer 2609.22054, 1112.6007, 2609.14393, 2603.07280, 2306.01718, 2410.20538, LIPIcs CCC 2026, 1102.0072 u. a. Keine Quelle mit 165/34, 1626/335 oder einer Steigung über 24/5 für ⟨3,2,m⟩.
- Nicht versucht: airr.science (Eriksson; nicht in der Freigabeliste der Umgebung), mathnet.ru, hexagonmath.org.

### Zusatzfrage: bilineares Verfahren für ⟨3,2,m⟩ oder eine Permutation mit weniger als 5m Produkten

**In den erreichbaren Quellen nicht gefunden.** Für kein m ≥ 3 und über keinem Körper nennt eine fremde Quelle ein exaktes bilineares Verfahren für ⟨3,2,m⟩ oder eine Permutation mit weniger als 5m Produkten. Durchgesehen:

- Sedoglavics Tabelle (Haupttabelle und `algo_32.html`, m = 3 bis 32);
- Perminovs `docs/ranks.md` bei `7f37bf8c87bc4cba5f0ab3a0a426ee5b833d6ee7` (m = 3 bis 16, ZT, Z, Q) und sein ganzer Verfahrensbaum;
- solven-eu/matmulcatalog bei `3b41d77` (m = 3 bis 32);
- arXiv seit dem 08.12.2026 (Wochenliste cs.CC, API-Suche), darunter 2612.14593 mit 15 und 20 bei m = 3 und 4;
- das Register Palomar, Zenodo seit dem 08.12.2026, openai/math, MathOverflow, die Websuche.

Unter 5m liegen nur Zählungen in anderen Modellen: 4m + 2 im kommutativen Modell (Rosowski, arXiv:1904.07683; „Islam 2009“ im Katalog solven-eu als „commutative-only“). Sie sind keine bilinearen Verfahren im Sinn der Frage. Die Prioritätssuche der Vorarbeit (ChatGPT, 13.12.2026) kam zum selben Ergebnis; ihre Restlücken (AlphaTensor-Archive, Meta-Flip-Archiv von Kauers–Wood, Dumitriu u. a., nicht digitalisierte Literatur) hat diese Wache nicht geschlossen.

### Fremde Untergrenze mit Steigung von mindestens 165/34 über jedem Körper

**Nicht gefunden.** Die höchste fremde Steigung über jedem Körper bleibt 24/5 (Yang, arXiv:2609.14393 v3; Tsyganov u. a., arXiv:2609.22054 v1; beide ohne neue Fassung). Körperabhängige fremde Schranken (Ja'Ja'–Takche über F₂, Nazarov über F_q, nach S15-R1-D) liegen darunter. Die Steigung 63/13 im Register stammt aus diesem Repo (PALOMAR-2026-12-10-000009), ist keine fremde Arbeit und liegt unter 165/34.

### Ergebnis für Abbruchregel 3

**Abbruchregel 3 greift nicht**, soweit die erreichbaren Quellen reichen: kein fremdes Verfahren für ⟨3,2,m⟩ mit weniger als 5m Produkten, keine fremde Untergrenze mit Steigung von mindestens 165/34 über jedem Körper. Den Status setzt Justus.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert, keine neuen Commits.
- openai/math `0a7d702`: zwei neue Commits (12.12.2026), drei neue Familien (382 bis 384) in `CONTENTS.md`, zwölf neue Verzeichnisse in `preprints/`; nichts zu ⟨3,2,m⟩.
- cs.CC: Wochenliste bis Freitag, 11.12.2026; nichts zu ⟨3,2,m⟩.
- Register Palomar: 2691 Einträge, `revision` 2642; neu zum Fach nur der Eintrag dieses Repos und einer zu ⟨3,3,3⟩.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, pdf, export-API) | ja |
| github.com über git | ja |
| fmm.univ-lille.fr | ja |
| palomar-registry.org, data.palomar-registry.org | ja |
| www.palomar-registry.org | nein (Proxy, 403) |
| zenodo.org (API) | ja (ein 500, beim zweiten Abruf 200) |
| mathoverflow.net | ja |
| api.semanticscholar.org | ja (Zitate) |
| eccc.weizmann.ac.il | nein: `000`, „Empty reply from server“ |
| airr.science, mathnet.ru, hexagonmath.org | nicht versucht |

### Einschränkungen

Keine Vollständigkeit garantiert. ECCC, airr.science, mathnet.ru und hexagonmath.org nicht gesichtet. Von Zenodo nur, was die Anfragen liefern. Palomar nur, was die Schnittstelle zum Stand `revision` 2642 liefert. Bei 2612.14593 nur die Tabellen zu den Endrängen gelesen. Die Websuche gibt Zusammenfassungen des Suchwerkzeugs wieder, keine gelesenen Seiten. Nicht digitalisierte Literatur und nicht veröffentlichte Verfahren sind nicht erfasst.

## 17.12.2026 (Stufe 17, Auftrag S17-05)

Auftrag S17-05 (Literaturwache und Abhängigkeitsliste), Schritt 1. Grundlage: `PROTOKOLL.md` Version 0.21, Abschnitt 7 und Abschnitt 3, Stufe 17 (Literaturwache mit Zusatzfrage zur Neuheitsabgrenzung, Abbruchregel 3). Eine Claude-Code-Sitzung, Zweig `claude/gifted-gauss-wahzj3` aus `main`. Keine Subagenten, keine Fremdmodell-Anfrage. Nur lesende GET-Abfragen mit curl, git und `gh api` über den Proxy der Umgebung, ohne gesetzten User-Agent (keine geänderte Browser-Kennung). Kein Formular, keine Anmeldung, keine Einreichung, kein Kontakt nach außen. Uhrzeiten sind Ausgaben von `date -u` in der Sitzung. Die Hosts hexagonmath.org und interplane.io hat Justus während der Sitzung für die Umgebung freigegeben (08:35 UTC); vorher lehnte der Proxy sie ab. Diese Wache setzt keinen Status; den Status setzt Justus.

Stichtag und Vergleichsstand ist der letzte Eintrag oben (13.12.2026, S16-06, Abfragen 16:51 bis 16:58 UTC): arXiv:2609.14393 v3, arXiv:2609.22054 v1, fallnlove/mm325_proof `759cf4a8`, openai/math `0a7d702`, dronperminov/FastMatrixMultiplication `7f37bf8c`, wcgbg/tensor-rank-lower-bound `9db3d215`, mkauers/matrix-multiplication `12c26b29`, solven-eu/matmulcatalog `3b41d77`, Sergio280/lean-kronecker-tensor-rank `39799dfb`, cs.CC-Wochenliste bis 11.12.2026, FMM-Lille Haupttabelle `Last-Modified` 01.12.2026, Register Palomar 2691 Einträge, `revision` 2642.

Vorarbeit ohne Status, nur als Liste nachzusehender Stellen gelesen: `erkundung/stufe17-vorbereitung/begleitchat-lesenotiz-literatur.md` (mit Nachtrag zu Peng–Wu und Sun), `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`, `erkundung/format-npm/chatgpt-literaturwache-445.md`, `erkundung/opus-grenzverschiebung.md` §§ 0 bis 5, `erkundung/literatur/begleitchat-lesung-nazarov-2023.md` (Formel nach Nazarov) und `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`. Was dort steht, gilt hier nicht als gegeben. Jede Quelle unten ist selbst nachgesehen; wo nur eine zweite Hand erreichbar war, steht es dabei.

**Die Sätze** (Wortlaut in `lean/MatMulRank/ChallengePlusOne.lean` auf `stufe17`, Kopf `553a14a`). R(⟨n,p,m⟩) ist der Tensorrang (bilineare Komplexität) des Produkts einer n×p- mit einer p×m-Matrix.

- Satz 1 (`yang_plus_one_all`): (n+2)m + n − 2 ≤ R(⟨n,2,m⟩) für 4 ≤ n ≤ m, über jedem Körper.
- Satz 2 (`stapleton_plus_one_all`): (n+p)m + n − 1 ≤ R(⟨n,p,m⟩) für 4 ≤ n ≤ m und p ≥ 3, über jedem Körper.
- Satz 4 (`three_three_plus_one_ge_five`): 6m + 2 ≤ R(⟨3,3,m⟩) für m ≥ 5, über jedem Körper.
- Satz 5 (`rank_four_two_five_eq_32`): R(⟨4,2,5⟩) = 32, wenn 2 im Körper nicht null ist. Hier nur die Frage nach Zerlegungen in Charakteristik 2.

**Zusatzfrage** (Abschnitt 3, Stufe 17): Wo sind bekannte Schranken in Teilbereichen gleich stark oder stärker als die Sätze 1, 2 und 4, und über welchen Körpern?

**Maßstab Abbruchregel 3** (Stufe 17): Sie greift nur, wenn eine fremde Arbeit einen der Sätze 1, 2 oder 4 in seinem ganzen Bereich über jedem Körper beweist.

**Kennzeichnung der Lesung** in den Tabellen: *Original* = Volltext oder Quelltext der Quelle selbst gelesen; *zweite Hand* = nur in einer anderen Arbeit zitiert gelesen, Original nicht erreichbar; *Rechnung* = in dieser Wache aus fremden Schranken abgeleitet (Permutation, Substitution), keine fremde Aussage.

### Suchprotokoll

Alle Abfragen am 17.12.2026 (Donnerstag), 08:22 bis 08:39 UTC.

**1. arXiv:2609.14393 und arXiv:2609.22054, Versionslisten** (08:22:43 UTC)

- `https://arxiv.org/abs/2609.14393` → 200. Fassungen v1 (13.09.2026), v2 (28.09.2026), v3 (12.10.2026). Keine neue Fassung. v3 als PDF gelesen (SHA-256 `d556d15c…`): Theorem 1 „For m ≥ 3, R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉“, Theorem 2 „For m ≥ n ≥ 4, R(⟨n,2,m⟩) ≥ (n+2)m + (n − 3)“, Zusammenfassung „over arbitrary fields“. Zitiert Bläser 1999 als R(⟨k,l,m⟩) ≥ kl + lm + k − l + m − 3 für 2 ≤ k ≤ m.
- `https://arxiv.org/abs/2609.22054` → 200. Nur v1 (18.09.2026). Keine neue Fassung.

**2. Repos über git** (08:23:17 UTC), `git ls-remote https://github.com/<repo> HEAD`, neue Stände mit `git clone --filter=blob:none` in leere Verzeichnisse des Arbeitsbereichs, nur gelesen:

| Repo | HEAD | gegenüber 13.12.2026 |
|---|---|---|
| fallnlove/mm325_proof | `759cf4a8524d4212e7832046204c90b9361ba2bb` | unverändert |
| openai/math | `d8a83e95f2784780115951f4e26343f0de305676` | **neu** (s. u.) |
| dronperminov/FastMatrixMultiplication | `b764e5cabd3f215af00368b3f06a16319b82cae9` | **neu** (s. u.) |
| wcgbg/tensor-rank-lower-bound | `9db3d215267932ba3e8801a10655a2d538ed13d8` | unverändert |
| mkauers/matrix-multiplication | `12c26b29a5458e173813911fb4f2c2865fba841e` | unverändert |
| solven-eu/matmulcatalog | `799a6601d63140ade55dc92b874e9770026f0ccf` | **neu** (s. u.) |
| Sergio280/lean-kronecker-tensor-rank | `39799dfb39af60d3c99516583c45628256d00f96` | unverändert |
| zxcipo753/all-field-matmul-lower-bounds (Peng, Wu) | `46e9f514059d7604095c854c0616513a5dc93d13` (09.12.2026) | erstmals in dieser Datei |
| zxcipo753/binary-matmul-lower-bounds (Wu, Peng) | `82f799d1eafba087d35d9af66ea36a0067ac3538` (Tag `v1.1.0`, 05.12.2026) | erstmals in dieser Datei |
| Lotus-in-Igne/rank334-f2 (Sun) | `dfe6a837ff7ca1937fbbf09309558c938ba2ded5` (03.12.2026) | erstmals in dieser Datei |
| AIV5/mmrank21 (Ivanov) | `bcb9b1d3cfb03a7286d5494b4a1fdafe027d2777` (16.10.2026) | erstmals in dieser Datei |
| wbeni95/complexity-pairs-dataset | `d454bf648a8de7ab2845c197cba8661c87a79a57` | erstmals in dieser Datei |
| daniel-munro/leaps-in-bounds | `8c54c102b7c0d1c073725987d04f6acb4a871903` | `matmul-rank.csv` gegenüber `d169b4c` unverändert |

- **openai/math:** neuer Commit `b114a05` („Add December 14 …“) und Merge `d8a83e95`. `CONTENTS.md`: 752 Manuskripte, 380 Familien (vorher 748 und 379); neue Familie 385 (Beal). Vier neue Verzeichnisse in `preprints/` vom 14.12.2026. Die neuen `main.tex` nach `matrix multiplication|tensor rank|bilinear` durchsucht: Treffer nur in einer Literaturangabe zum Exponenten ω und in „Matrix multiplication by M_l“ (fachfremd). Nichts zum Tensorrang von Matrixmultiplikation.
- **dronperminov/FastMatrixMultiplication:** neue Verfahren anderer Formate. `docs/ranks.md` bei `b764e5ca`: Zeile `2x4x5` mit ZT 33, Z 33, Q 32. Keine Datei für ⟨2,4,5⟩ mit 32 Produkten über ℤ oder 𝔽₂.
- **solven-eu/matmulcatalog:** laufende automatische Abgleiche bis 17.12.2026. `docs/catalog.json` bei `799a6601`: ⟨2,4,5⟩ mit 32 Produkten nur über 𝔽₃, ℚ, ℝ, ℂ (AlphaEvolve, „derived“); über 𝔽₂ nur Einträge mit 33 (AlphaTensor 𝔽₂, Hopcroft–Kerr, Kauers–Moosbauer). `docs/lower-bounds.json`: nur Wang (⟨3,3,4⟩ ≥ 25, ⟨3,4,4⟩ ≥ 29 über 𝔽₂) und ⟨4,4,4⟩ ≥ 34 über ℝ.

**3. Die Quellen der Zusatzfrage, einzeln**

- **Peng, Wu, „All-field lower bounds …“** (Repo oben, `all-field-matmul-lower-bounds.tex`, Blob `1eb4b385dd975e35203656366f738895ee974683`, Release `v1.0.0`; Original). Theorem 1.1 wörtlich: „For every field K, R(334) ≥ 26, R(344) ≥ 32, R(444) ≥ 37.“ Ihre Vergleichstabelle nennt als frühere Werte über jedem Körper 24 [Blä03], 30 [Jes], 34 [Blä03], über 𝔽₂ 28 [Sun], 32 [WP, Sun], 39 [WP]. Laut `README.md` nutzen die drei Hauptschranken Yangs R(⟨2,3,4⟩) = 20 und R(⟨2,4,4⟩) ≥ 25; eine getrennte Proposition zur Länge 32 nutzt den Rang 26 für ⟨2,4,4⟩ aus diesem Repo (Verweis auf `lean/MatMulRank/Challenge.lean` bei `53e9608`). Keine Lean-Formalisierung im Repo, ein Python-Prüfskript `verify_all_field_bounds.py`.
- **Wu, Peng, „Lower bounds of 32 and 39 for binary matrix multiplication“** (Zenodo 24836644, Version 1.1.0). Zenodo antwortete in dieser Sitzung mit 403 (s. Punkt 7). Gelesen über das Repo `zxcipo753/binary-matmul-lower-bounds`, Tag `v1.1.0` (laut `README.md` derselbe Stand wie Zenodo 1.1.0), und die Seite `hexagon:2612.00461v1` (200, 08:36 UTC), die dieselbe DOI und den Tag nennt. Aussage: R_𝔽₂(⟨3,4,4⟩) ≥ 32 und R_𝔽₂(⟨4,4,4⟩) ≥ 39. Original (Repo).
- **Sun, „A lower bound of 28 for binary 3 × 3 by 3 × 4 matrix multiplication“** (Repo oben; Original). R_𝔽₂(⟨3,3,4⟩) ≥ 28, in Lean `Lower28.bilinear_rank_ge_28`; Korollar 2 (eine bzw. zwei Substitutionen): ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 36 über 𝔽₂.
- **Ivanov, „A lower bound of 21 for 3 × 3 matrix multiplication over every field“** (Repo oben; Original, `README.md`): R_K(⟨3,3,3⟩) ≥ 21 für jeden Körper K, in Lean `MMRank.matrix_multiplication_length_ge_twenty_one`.
- **Stapleton, Paper 68** („Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds: R_K(⟨3,3,m⟩) ≥ 6m + 1 and R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2“, Zenodo 24732045). Zenodo antwortete mit 403. Gelesen über interplane.io (08:35:48 bis 08:36:13 UTC): die Seite `https://interplane.io/drakestapleton/paper68-matmul-universal-lb` (200) nennt dieselbe DOI 10.5281/zenodo.24732045 und das Datum 01.12.2026; das zugehörige Git-Repo (`https://interplane.io/projects/paper68-matmul-universal-lb/repo.git`, Commit `f7d9f356c8f9c26343098b96ca6c73c1c2800d04`, 01.12.2026, Lizenz Apache 2.0) enthält `paper/matmul_universal_lb.tex` (SHA-256 `5653a585effd146a222fe32c383ab3c7fd9d27eb0733f8406a1c7c487c806455`) und `paper/matmul_universal_lb.pdf` (SHA-256 `8b5ae8f68062715e05317370128f6743488ff1edc06a81cb1759c07b6709897c`). Den TeX-Text gelesen (Original):
  - Theorem A wörtlich: „For every field K (finite or infinite, arbitrary characteristic) and every integer m ≥ 1, R_K(⟨3,3,m⟩) ≥ 6m + 1.“
  - Theorem B wörtlich: „For every field K, every n ≥ 4, every l ≥ 3, and every m ≥ 1 satisfying n − 1 ≤ (l − 1)m, R_K(⟨n,l,m⟩) ≥ (n + l)m + n − 2.“ Dabei ist l die mittlere Dimension (α_t ∈ (K^{n×l})*, β_t ∈ (K^{l×m})*), wie p bei uns.
  - Der Text nennt eine Lean-Formalisierung (29 Sätze, Lean 4.36.0) unter `proofs/MatmulUniversalLB/`; die Seite listet `Defs.lean`, `Main.lean`, `MasterBound.lean`, `SkewAug.lean`, `StrongNorm.lean` als Zenodo-Dateien. Das Git-Repo auf interplane.io enthält keine Lean-Datei (nur TeX, PDF, `.om`-Quellen, Kapsel, Belege). Die Lean-Dateien sind in dieser Sitzung nicht gelesen.
  - Der Text schließt bei Theorem A die Fälle m = 4 und 5 ausdrücklich als nicht neu aus (gegen Ivanov plus Substitution).
  - Weitere Arbeiten Stapletons auf interplane.io zum Thema (Liste `https://interplane.io/drakestapleton`, 200, Seiten mit „mat“, „tensor“, „rank“ im Namen gesichtet): Paper 102 (Repo-Commit `39304826100cd19817addfd0979c289ee766aa53`, 01.12.2026, `…breakthrough.tex` SHA-256 `f11b4558…`) nennt keine neue Untergrenze für Matrixmultiplikation über Paper 68 hinaus (nur Vergleiche Bläser – Landsberg–Ottaviani – Paper 68 auf dem Würfel ⟨n,n,n⟩ und Verfahren über 𝔽₂); Papers 40, 71, 175, 192, 195, 201, 204, 237, 262, 279, 281, 524 betreffen Verfahren, andere Tensoren (Dreiecksmatrizen, quadratische Algebren) oder Grenzrang. Keine weitere Untergrenze für ⟨n,p,m⟩ mit n ≥ 3.
- **Tomar, hexagon:2611.00372v2** („The rank of 4 × 4 matrix multiplication over F2 is at least 35“, Fassung vom 12.11.2026). `https://hexagonmath.org/pdf/2611.00372v2` → 200, SHA-256 `59b560a375e63befeed3e96c69810272acc66527a65b668afef1d42f631a9bad`, mit `pdftotext` gelesen (Original). Theorem 1.1: über 𝔽₂ R(⟨3,3,4⟩) ≥ 27, R(⟨3,4,4⟩) ≥ 31, R(⟨4,4,4⟩) ≥ 35, auch für ganzzahlige Koeffizienten. Zitiert Bläser 2003 als R(⟨n,m,n⟩) ≥ 2mn + 2n − m − 2 für m ≥ n ≥ 3. Die Substitution (dort Lemma 3.3) erhöht eine Dimension um 1 und den Rang um das Maximum der beiden anderen Dimensionen (aus 23 werden 26, 30, 34).
- **Tomar, arXiv:2610.11823 v3** (19.10.2026; Original): R_𝔽₂(⟨3,3,3⟩) = 23. Dazu **arXiv:2612.19539 v1** (Rudich, Rousseau, Tomar, 12.12.2026; Original, Zusammenfassung): ⟨3,3,3⟩ = 23 über 𝔽₂ und ℤ.
- **Wang, arXiv:2603.07280 v11** (29.08.2026, „Automated Lower Bounds for Bilinear Complexity over Finite Fields“; Original). Theorem 1: R_𝔽₂(⟨3,3,3⟩) ≥ 20, R_𝔽₂(⟨3,3,4⟩) ≥ 25, R_𝔽₂(⟨3,4,4⟩) ≥ 29. Tabelle 3 reicht nur bis ⟨3,4,4⟩; nichts zu ⟨3,3,5⟩, ⟨3,3,6⟩ oder ⟨n,2,m⟩ mit n ≥ 4. Die Einleitung nennt Ja'Ja'–Takche über 𝔽₂ (⟨3,2,n⟩ ≥ ⌈105n/23⌉, ⟨3,3,n⟩ ≥ ⌈91n/16⌉, ⟨n,n,n⟩ ≥ 2n² + ⌈3n/46⌉ − 2), Bshouty (𝔽₂, 5/2 n² − o(n²)), Shpilka (𝔽₂, 3n² − o(n²); 𝔽_p mit (5/2 + 3/(2(p³−1)))n² − o(n²)) und Bläser 1999 und 2003 über beliebigen Körpern. Auch arXiv:2609.06725 v2 (Wang, ⟨3,3,3⟩ ≥ 21 über 𝔽₂) gelesen.
- **Bläser 1999 und 2003.** Die Originale sind aus der Umgebung nicht erreichbar (doi.org, Springer, ScienceDirect nicht freigegeben). Semantic Scholar (08:38:20 UTC, 200) bestätigt Titel und Ort: FOCS 1999, „A 5/2n²-lower bound for the rank of n×n-matrix multiplication over arbitrary fields“ (DOI 10.1109/SFFCS.1999.814576); Comput. Complexity 8 (1999), „Lower bounds for the multiplicative complexity of matrix multiplication“ (DOI 10.1007/s000370050028); J. Complexity 19 (2003), „On the complexity of the multiplication of matrices of small formats“ (DOI 10.1016/S0885-064X(02)00007-9). Die Formeln nur in zweiter Hand: R(⟨n,n,n⟩) ≥ 5/2 n² − 3n über beliebigen Körpern (Wang v11, Landsberg arXiv:1206.1530, Stapleton Paper 102); R(⟨k,l,m⟩) ≥ kl + lm + k − l + m − 3 für 2 ≤ k ≤ m (Yang v3 ohne Körperangabe, Stapleton „universal“, Wang v11 „over algebraically closed fields“); R(⟨n,m,n⟩) ≥ 2mn + 2n − m − 2 für m ≥ n ≥ 3 über beliebigen Körpern (Tomar, Wang v11, Stapleton). Im Register steht die quadratische Schranke als Lean-Aussage über jedem Körper: PALOMAR-2026-12-04-000034 (Donahue, `0thernes/coded-pir-mlwe-complexity-lab` Commit `87187302…`, Aussage `T3m_BlaserFiveHalvesMatMulBound`, „5*m*m − 6*m ≤ 2*r“); den Beweis dort nicht nachgesehen.
- **Landsberg 2014** (arXiv:1206.1530 v2, PDF SHA-256 `b50c9362…`; Original). Theorem 1.1 über ℂ: R(M⟨n,n,m⟩) ≥ (2p+1)/(p+1)·nm + n² − (1 + 2p·C(2p,p−1))n für 1 ≤ p ≤ n − 1. Dazu **Landsberg–Ottaviani** (arXiv:1112.6007 v3; Original), Grenzrang über ℂ: R(M⟨m,n,l⟩) ≥ nl(n+m−1)/m für n ≤ m.
- **Weitere über 𝔽₂ und 𝔽_q** (zweite Hand, nicht neu gelesen): Ja'Ja'–Takche wie oben; Nazarov 2023 über 𝔽_q nach `erkundung/literatur/begleitchat-lesung-nazarov-2023.md` (Formel ohne Status in die Rechnung übernommen, nur zum Vergleich).

**4. ⟨4,2,5⟩ mit höchstens 32 Produkten in Charakteristik 2** (08:22 bis 08:30 UTC)

- FMM-Lille: `https://fmm.univ-lille.fr/` → 200, 3478692 Byte, `Last-Modified: Wed, 16 Dec 2026 19:13:22 GMT` (neu gegenüber 01.12.2026). Formate {2,4,5}: ⟨2×4×5:32⟩. `2x4x5.html` → 200, `Last-Modified` 29.05.2026: Verfahren von AlphaEvolve (Novikov u. a. 2025). Die Datei `2x4x5_tensor.mpl.bz2` (SHA-256 `f9cb044f…`) enthält 364 Vorkommen von 1/2; in dieser Form nicht über 𝔽₂ gültig.
- wbeni95/complexity-pairs-dataset bei `d454bf64`: Vermerk „No integer equivalent form for two ℤ[1/2] schemes“, darunter AlphaEvolve ⟨2,4,5;32⟩ (Status dort „pending“; Bezug arXiv:2602.13171, Moran–Schwartz–Yuan).
- Perminov (Z 33, ZT 33, Q 32), matmulcatalog (über 𝔽₂ 33), Arai–Ichikawa–Hukushima (arXiv:2312.16960, Tabelle: (2,4,5) 33), Kauers–Moosbauer (arXiv:2212.01175, (2,4,5) über jedem Körper 33).
- **Ergebnis:** In den erreichbaren Quellen keine Zerlegung von ⟨4,2,5⟩ oder einer Permutation mit höchstens 32 Produkten in Charakteristik 2. Das kleinste bekannte Verfahren dort hat 33 Produkte.

**5. Register Palomar** (08:24:29 bis 08:24:45 UTC)

- Gesamtes Register über `https://data.palomar-registry.org/api/v1/results` mit `?cursor=<next>`: 117 Seiten, alle 200, 2907 Einträge, alle IDs verschieden, `totals` `{"results": 2907, "projects": 2164}`, `revision` 2873, `dropped` leer (13.12.2026: 2691, `revision` 2642). 228 Einträge mit `published_at` nach dem neuesten Stand der letzten Wache; neuester Eintrag PALOMAR-2026-12-16-000062 (20:43:31Z).
- Fachmuster über den ganzen JSON-Datensatz jedes Eintrags (Tensorrang, Matrixmultiplikation, bilinear, Formatangaben): 23 Treffer, neu seit der letzten Wache zwei:
  - PALOMAR-2026-12-16-000036 (Paul Miller, `futurepaul/math` Commit `39f716c2…`): multiplikative Komplexität Boolescher Schaltkreise über 𝔽₂, MC(F2MM_{p,k,q}) ≥ pq + (k−1)·min(p,q). Anderes Modell (Schaltkreise mit UND-Gattern), kein Tensorrang; zahlenmäßig unter allen drei Sätzen.
  - PALOMAR-2026-12-16-000056: der Eintrag dieses Repos zu ⟨3,2,m⟩. Keine fremde Arbeit.
- Für die Zusatzfrage einschlägig, aber älter als der Stichtag: PALOMAR-2026-12-04-000034 (Bläser quadratisch als Lean-Aussage, s. Punkt 3).
- Kein Aufruf von submit.palomar-registry.org, kein Formular.

**6. cs.CC und arXiv-Suche** (08:27:27 bis 08:27:38 UTC)

- `https://arxiv.org/list/cs.CC/pastweek?skip=0&show=2000` → 200, 136486 Byte: 11.12. (8), 14.12. (9), 15.12. (44), 16.12. (16), 17.12. (17) Einträge, alle Titel gelesen. Zusammenfassungen gelesen von 2612.22834 (multiplikative Komplexität Boolescher Funktionen), 2612.21447 (Präzisionskomplexität), 2612.27001 (approximativer Slice-Rang), 2612.23453 (Permanente), 2612.22408 (Graphen), 2612.19539 (⟨3,3,3⟩ = 23, s. o.). Nichts zu den Sätzen 1, 2, 4.
- API-Suchen `https://export.arxiv.org/api/query?search_query=<q>` (alle 200, Gesamtzahl): `abs:"tensor rank" AND abs:"matrix multiplication"` 33; `abs:"matrix multiplication" AND abs:"lower bound"` 237; `abs:"bilinear complexity"` 22; `abs:"matrix multiplication" AND abs:rank` 340; `abs:"substitution method" AND abs:matrix` 15; `abs:"rectangular matrix multiplication" AND abs:rank` 10; `au:Stapleton` 156; `au:Peng` 34; `au:Tomar` 18; `au:Wang_Chengu` 10; `au:Blaser` 84. Die neuesten Treffer je Suche gelesen: keine neue Untergrenze für ⟨n,2,m⟩, ⟨n,p,m⟩ oder ⟨3,3,m⟩.
- hexagonmath.org, Liste MSC 15A69 (`https://hexagonmath.org/search?advanced=1&msc=15A69`, 200, 08:35:48 UTC, 50 Arbeiten vom 01.11. bis 17.12.2026, alle Titel gelesen): zum Fach nur 2612.00461 (Wu–Peng, s. o.) und 2612.03138 (Tunc, 17.12.2026, „Optimal bilinear rank and fast circuits for thin matrix products“: Rang Θ_δ(mn) für dünne Produkte, asymptotisch ohne ausgeschriebene Konstanten; nur die Zusammenfassung gelesen). Keine Schranke über einem der drei Sätze.
- Websuche (Suchwerkzeug der Sitzung, Modus standard, zwei Abfragen nach Stapletons Titel und nach „6m+2“ bzw. „(n+p)m“): nichts Zusätzliches.

**7. Zenodo**

- `https://zenodo.org/api/records/24732045`, `…/24836644`, `…/24979807` (08:23:42 UTC) und erneut 08:29 und 08:35:15 UTC → 403 von Zenodo selbst („Access to this resource has been restricted due to unusual traffic from your network“). Kein Umweg über eine andere Kennung. Die Inhalte von 24732045 und 24836644 über interplane.io bzw. GitHub und hexagonmath.org gelesen (Punkt 3).

### Rechnung zur Neuheitsabgrenzung (keine fremde Aussage)

Ein Python-Skript im Arbeitsbereich der Sitzung (exakte Ganzzahl- und Bruchrechnung, Laufzeit unter einer Sekunde) hat für alle Formate mit Dimensionen bis 30 die bekannte Schranke gebildet und mit den Sätzen verglichen. Eingaben je Körperklasse:

- **jeder Körper:** Bläser 1999 rechteckig und quadratisch, Bläser 2003, Yang Theorem 1 und 2, Shitov ⟨2,2,m⟩ ≥ ⌈7m/2⌉ (nach Yang v3), Peng–Wu, Ivanov; wahlweise Stapletons Theoreme A und B;
- **Charakteristik 0** zusätzlich Landsberg 2014 (alle p) und Landsberg–Ottaviani;
- **𝔽₂** zusätzlich Tomar/Rudich–Rousseau (23), Wang, Wu–Peng, Sun, Ja'Ja'–Takche, Nazarov mit q = 2. Tomars Hexagon-Werte liegen unter Sun und Wu–Peng und ändern nichts.

Jede Schranke gilt für alle sechs Permutationen des Formats. Dazu die Substitution R(⟨u,v,w⟩) ≥ R(⟨u−1,v,w⟩) + max(v,w) (in dieser Form bei Tomar, Lemma 3.3, und bei Stapleton als „ChainStep“), als Hülle über alle Formate bis 30 iteriert. Shpilka und Bshouty (asymptotisch, ohne ausgeschriebene Konstanten) sind nicht in der Rechnung.

Satz 2 ist für ein Format in mehreren Orientierungen anwendbar. Für sortierte Dimensionen a ≤ b ≤ c gibt die Orientierung n = b, p = a, m = c den größten Wert (a + b)c + b − 1 („beste Orientierung“); bei p > n ist der wörtliche Wert schwächer und liegt oft unter Bekanntem (Bläser 2003 bei ⟨n,p,n⟩, Substitution). Gezählt: Von den 10584 wörtlichen Tripeln des Bereichs bis 30 liegt die bekannte Schranke über jedem Körper bei 6583 gleich oder darüber, davon 305 mit p ≤ n, 3002 mit n < p ≤ m und 3276 mit p > m.

### Satz 1: (n+2)m + n − 2 ≤ R(⟨n,2,m⟩), 4 ≤ n ≤ m, jeder Körper

| Quelle | Aussage | Körper | Bereich | Verhältnis zu Satz 1 | Lesung |
|---|---|---|---|---|---|
| Yang, arXiv:2609.14393 v3, Theorem 2 | R(⟨n,2,m⟩) ≥ (n+2)m + n − 3 | jeder | m ≥ n ≥ 4 | im ganzen Bereich um 1 schwächer | Original |
| Bläser 1999, rechteckig | kl + lm + k − l + m − 3, 2 ≤ k ≤ m | jeder bzw. alg. abgeschl. (Quellen uneinig) | alle Orientierungen von ⟨n,2,m⟩ | höchstens nm + n + m − 1, schwächer | zweite Hand |
| Bläser 2003 | 2mn + 2n − m − 2 für ⟨n,m,n⟩ | jeder | nur ⟨n,2,n⟩-Formen mit m ≥ n ≥ 3; hier nicht anwendbar (mittlere Dimension 2 < n) | – | zweite Hand |
| Stapleton, Theorem B | (n+l)m + n − 2 mit l ≥ 3 | jeder | keine Orientierung von ⟨n,2,m⟩ mit mittlerer Dimension 2; andere Orientierungen geben höchstens 3m + 2n − 2 | schwächer | Original |
| Landsberg 2014, Landsberg–Ottaviani | s. o. | ℂ (Char. 0) | nur ⟨2,2,m⟩ bzw. Grenzrang 2m(n+1)/n | schwächer | Original |
| Nazarov (q = 2); Ja'Ja'–Takche | Nazarov für ⟨2,n,m⟩: Steigung in m unter n + 2 (bei n = 4 etwa 5,2); Ja'Ja'–Takche nur für ⟨3,2,m⟩, ⟨3,3,m⟩, ⟨n,n,n⟩ | 𝔽₂ | ⟨2,n,m⟩ | schwächer bzw. nicht anwendbar | zweite Hand |
| Substitution aus allen obigen | – | jede Klasse | Formate bis 30 | **in keinem Format gleich oder stärker** | Rechnung |

Steigungsargument (Rechnung): Für festes n haben alle fremden Formeln für ⟨n,2,m⟩ in m höchstens die Steigung n + 2; mit Steigung n + 2 nur Yang, mit Achsenabschnitt n − 3. Ein Substitutionsschritt in m-Richtung bringt nur n. Damit erreicht keine bekannte Schranke Satz 1, auch für Formate über 30 hinaus.

**Ergebnis Satz 1:** In den erreichbaren Quellen keine Schranke, die Satz 1 in einem Teilbereich gleich kommt oder übertrifft, über keinem Körper. Die stärkste fremde Schranke ist Yangs, überall um 1 schwächer.

### Satz 2: (n+p)m + n − 1 ≤ R(⟨n,p,m⟩), 4 ≤ n ≤ m, p ≥ 3, jeder Körper

| Quelle | Aussage | Körper | Bereich | Verhältnis zu Satz 2 | Lesung |
|---|---|---|---|---|---|
| Stapleton, Paper 68, Theorem B | (n+l)m + n − 2 | jeder | n ≥ 4, l ≥ 3, n − 1 ≤ (l − 1)m; umfasst unseren Bereich | im ganzen Bereich um 1 schwächer | Original (TeX); Lean nicht gelesen |
| Peng–Wu, Theorem 1.1 | ⟨3,3,4⟩ ≥ 26, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 37 | jeder | ⟨4,3,4⟩: Satz 2 gibt 31; ⟨4,4,4⟩: Satz 2 gibt 35 | **stärker** bei ⟨4,3,4⟩ (32 > 31) und ⟨4,4,4⟩ (37 > 35) | Original |
| Bläser 1999, quadratisch | ⌈5/2 n² − 3n⌉ | jeder | ⟨n,n,n⟩ | **stärker** ab n = 8 (⟨8,8,8⟩: 136 > 135; ⟨9,9,9⟩: 176 > 170) | zweite Hand |
| Bläser 1999 quadratisch + Substitution | ⌈3a²/2 − 3a⌉ + bc ≥ … | jeder | sortiert a ≤ b ≤ c, Band um die Diagonale | **gleich oder stärker** genau dann, wenn ⌈3a²/2 − 3a⌉ ≥ ac + b − 1 (bis 30 mit der Hülle abgeglichen); z. B. ⟨10,10,11⟩ 230 > 229, ⟨10,11,11⟩ 241 = 241, ⟨12,13,14⟩ 362 = 362, ⟨16,16,20⟩ 656 > 655 | Rechnung |
| Bläser 2003 | 2mn + 2n − m − 2 für ⟨n,m,n⟩, m ≥ n ≥ 3 | jeder | ⟨n,p,n⟩ mit p > n | nur gegen den wörtlichen Wert bei p > n stärker; in der besten Orientierung nicht | zweite Hand |
| Landsberg 2014, Theorem 1.1 (p = 1 und höher) | s. o. | ℂ, also jeder Körper der Char. 0 | ⟨m,n,n⟩ mit 8 ≤ m ≤ n, alle n; dazu Substitutionsnachbarn | **stärker** (für p = 1: 3/2·nm + n² − 3n ≥ n² + mn + n − 1 ⇔ m ≥ 8 − 2/n), z. B. ⟨8,9,9⟩ 162 > 161, ⟨8,30,30⟩ 1170 > 1169; ⟨n,n,m⟩ mit n ≤ m nur für m ≤ 2n − 8 + 2/n. Bis 30: 1080 Formate gleich oder stärker (17 gleich) | Original + Rechnung |
| Wu–Peng | ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 39 | 𝔽₂ | ⟨4,3,4⟩, ⟨4,4,4⟩, mit Substitution ⟨4,4,5⟩ ≥ 43 | **stärker** bei ⟨4,3,4⟩, ⟨4,4,4⟩; **gleich** bei ⟨4,4,5⟩ (43 = 43) | Original + Rechnung |
| Tomar, hexagon:2611.00372v2 | ⟨3,4,4⟩ ≥ 31, ⟨4,4,4⟩ ≥ 35 | 𝔽₂ (und ℤ) | ⟨4,3,4⟩, ⟨4,4,4⟩ | **gleich** (31 = 31, 35 = 35); von Wu–Peng übertroffen | Original |
| Sun | ⟨3,3,4⟩ ≥ 28, ⟨3,4,4⟩ ≥ 32 | 𝔽₂ | ⟨4,3,4⟩ | **stärker** (32 > 31) | Original |
| Ivanov, Yang, Shitov + Substitution | – | jeder | – | sonst nirgends gleich oder stärker | Rechnung |

Über jedem Körper sind bis 30 in der besten Orientierung 305 Formate gleich oder stärker (7 gleich): ⟨3,4,4⟩, ⟨4,4,4⟩ und das Bläser-Band ab a = 8. Stapletons Theoreme A und B ändern diese Liste nicht. Über 𝔽₂ kommt ⟨4,4,5⟩ (gleich) hinzu, in Charakteristik 0 die Landsberg-Familie.

**Ergebnis Satz 2:** Satz 2 ist nicht im ganzen Bereich neu. Bekannte Schranken sind gleich oder stärker (a) über jedem Körper bei ⟨3,4,4⟩ und ⟨4,4,4⟩ (Peng–Wu) und im Band um die Diagonale ab der kleinsten Dimension 8 (Bläser 1999 mit Substitution, Rechnung); (b) in Charakteristik 0 zusätzlich für ⟨m,n,n⟩ mit 8 ≤ m ≤ n und Nachbarn (Landsberg 2014); (c) über 𝔽₂ zusätzlich bei ⟨4,4,5⟩ (gleich). Außerhalb dieser Teilbereiche fand diese Wache keine gleich starke Schranke. Bei p > n ist der wörtliche Wert von Satz 2 oft schwächer als Bekanntes; neu ist er höchstens in der Orientierung p ≤ n.

### Satz 4: 6m + 2 ≤ R(⟨3,3,m⟩), m ≥ 5, jeder Körper

| Quelle | Aussage | Körper | Bereich | Verhältnis zu Satz 4 | Lesung |
|---|---|---|---|---|---|
| Stapleton, Paper 68, Theorem A | R(⟨3,3,m⟩) ≥ 6m + 1 | jeder | m ≥ 1 | im ganzen Bereich um 1 schwächer | Original (TeX); Lean nicht gelesen |
| Bläser 2003 | ⟨3,m,3⟩ ≥ 5m + 4 | jeder | m ≥ 3 | schwächer | zweite Hand |
| Bläser 1999, rechteckig | ⟨3,m,3⟩ ≥ 5m + 3; ⟨3,3,m⟩ ≥ 4m + 6 | jeder bzw. alg. abgeschl. | – | schwächer | zweite Hand |
| Ivanov + Substitution | 21 + 3(m − 3) | jeder | – | schwächer | Original + Rechnung |
| Peng–Wu + Substitution | 26 + 3(m − 4) | jeder | – | schwächer (m = 5: 29 < 32) | Original + Rechnung |
| Landsberg–Ottaviani; Landsberg 2014 | 5m (Grenzrang); Landsberg 2014 mit n = 3 darunter (p = 1: 4,5m) | ℂ | – | schwächer | Original + Rechnung |
| Ja'Ja'–Takche | ⌈91m/16⌉ | 𝔽₂ | – | schwächer (Steigung ≈ 5,69) | zweite Hand |
| Nazarov, q = 2 | Steigung 245/44 ≈ 5,57 | 𝔽₂ | – | schwächer | zweite Hand |
| Sun, Wu–Peng, Tomar, Rudich–Rousseau + Substitution | z. B. Sun 28 + 3 = 31 bei ⟨3,3,5⟩, 34 bei ⟨3,3,6⟩ | 𝔽₂ | – | schwächer (31 < 32, 34 < 38) | Original + Rechnung |
| Wang, arXiv:2603.07280 v11 | nichts zu ⟨3,3,5⟩, ⟨3,3,6⟩ | 𝔽₂ | – | – | Original |

**Ergebnis Satz 4:** In den erreichbaren Quellen keine Schranke, die Satz 4 in einem Teilbereich gleich kommt oder übertrifft, über keinem Körper, auch nicht über 𝔽₂ bei ⟨3,3,5⟩ und ⟨3,3,6⟩. Die stärkste fremde Schranke ist Stapletons Theorem A, überall um 1 schwächer.

### Ergebnis für Abbruchregel 3

**Abbruchregel 3 greift nicht**, soweit die erreichbaren Quellen reichen. Keine fremde Arbeit zeigt Satz 1, 2 oder 4 in seinem ganzen Bereich über jedem Körper. Die nächsten fremden Schranken mit vollem Bereich sind je um 1 schwächer: Yang (n − 3 statt n − 2), Stapleton Theorem B (n − 2 statt n − 1) und Stapleton Theorem A (6m + 1 statt 6m + 2). Bei Satz 2 sind bekannte Schranken nur in Teilbereichen gleich oder stärker (s. o.). Den Status setzt Justus.

### Pflichtpunkte nach Abschnitt 7

- arXiv:2609.14393: v3 vom 12.10.2026 bleibt die neueste. arXiv:2609.22054: nur v1 vom 18.09.2026.
- fallnlove/mm325_proof `759cf4a8`: unverändert.
- openai/math `d8a83e95`: ein neuer Commit (14.12.2026), eine neue Familie (385), vier neue Verzeichnisse in `preprints/`; nichts zum Tensorrang von Matrixmultiplikation.
- cs.CC: Wochenliste bis Donnerstag, 17.12.2026; nichts Neues zu den Sätzen.
- Register Palomar: 2907 Einträge, `revision` 2873; neu zum Fach nur ein Eintrag zu Booleschen Schaltkreisen (anderes Modell) und der Eintrag dieses Repos.

### Erreichbarkeit

| Quelle | erreichbar |
|---|---|
| arXiv (abs, list, pdf, export-API) | ja |
| github.com über git und `gh api` | ja |
| fmm.univ-lille.fr | ja |
| palomar-registry.org, data.palomar-registry.org | ja |
| zenodo.org | nein: 403 von Zenodo selbst (08:23:42, 08:29, 08:35:15 UTC) |
| interplane.io | ja, nach Freigabe in der Sitzung (vorher Proxy, 403) |
| hexagonmath.org | ja, nach Freigabe in der Sitzung (vorher Proxy, 403) |
| api.semanticscholar.org | ja (Metadaten) |
| eccc.weizmann.ac.il | nein: „curl: (52) Empty reply from server“ (08:25:16 UTC) |
| doi.org, Springer, ScienceDirect, IEEE | nicht freigegeben, nicht versucht |
| mathoverflow.net, mathnet.ru, airr.science | nicht versucht |

### Einschränkungen

Keine Vollständigkeit garantiert. Bläsers Originale nicht gelesen; seine Formeln und ihr Körperbereich stammen aus zweiter Hand (die Quellen sind beim rechteckigen Satz uneinig: „over algebraically closed fields“ bei Wang, „universal“ bei Stapleton). Stapletons Lean-Dateien und die Zenodo-Fassungen von Stapleton und Wu–Peng nicht gelesen, nur die Fassungen auf interplane.io bzw. GitHub und hexagonmath.org. Bei Tunc (hexagon:2612.03138) nur die Zusammenfassung. Die Substitutionsfolgerungen sind eigene Rechnung, nicht fremde Aussagen; das Skript liegt nicht im Repo. Shpilka und Bshouty sind nicht in der Rechnung. ECCC nicht gesichtet. Nicht digitalisierte Literatur und nicht veröffentlichte Ergebnisse sind nicht erfasst.

## 20.12.2026 (Stufe 18, Auftrag S18-02)

Bericht des Auftrags S18-02 (Literaturwache mit Zusatzfrage, ChatGPT in eigenem Chat), übertragen im Auftrag S18-06 aus `erkundung/stufe18/s18-02-literaturwache.md` (auf `main`, Pull Request 1753). Der Text unten ist der Bericht ohne inhaltliche Änderung; nur seine Titelzeile ist durch diese Überschrift ersetzt und die übrigen Überschriften sind um eine Ebene herabgesetzt. Die Quelldatei bleibt unverändert. Diese Wache setzt keinen Status; den Status setzt Justus.

**Datum:** 20.12.2026 (Europe/Berlin)  
**Attribution:** OpenAI ChatGPT (genaue Modellversion nicht verifiziert)

**Gegenstand:** R_K(⟨3,2,9⟩) = 45 für jeden Körper K, mit exaktem bilinearem Tensorrang, nicht Grenzrang, Exponent oder beliebiger arithmetischer Schaltkreiskomplexität.

**Befund zur Zusatzfrage:** In den unten dokumentierten Suchen fand ich keine fremde Arbeit, die R_K(⟨3,2,9⟩) ≥ 45 über jedem Körper oder über einem bestimmten Körper zeigt. Hopcroft–Kerr geben R_K ≤ 45; die stärkste einschlägige fremde Untergrenze, die ich in den gelesenen Quellen fand, ergibt 44 (Yang bzw. Tsyganov–Parkina–Samsonov–Rakhuba). Die Gleichheit 45 war im Rahmen der Hopcroft–Kerr-Vermutung vermutet. Die Abbruchregel 3 wird durch keinen Fund ausgelöst. Das ist eine Abgrenzung anhand der genannten Quellen, keine Behauptung vollständiger Neuheit.

Grundlage: [PROTOKOLL.md, main](https://github.com/Justus42/matmul-rank-n2m/blob/main/PROTOKOLL.md), Version 0.22, Abschnitt 3 Stufe 18 und Abschnitt 7; [lit/WACHE.md, main](https://github.com/Justus42/matmul-rank-n2m/blob/main/lit/WACHE.md), letzter Eintrag **17.12.2026, S17-05**, Abfragen 08:22–08:39 UTC (Dateiblob `47b1ba42010d86743a54be7837f5a29fd7c08f0f`). Beide Dateien unmittelbar gelesen. Nur lesende Abrufe; keine Änderung am Repo, kein Einreichen. Kein Gegenstand dieses Berichts ist der Beweis der Stufe.

### 1. Zusatzfrage: Quellen und Vergleich

Es sei R_K(a,b,c) = R_K(⟨a,b,c⟩). Permutationen der drei Dimensionen erhalten den Rang. Bei einem Körperwechsel K ⊂ L gilt R_L ≤ R_K, sodass eine Untergrenze über algebraisch abgeschlossenen Körpern mit allen Charakteristiken auch für ihre jeweiligen Teilkörper gilt. In der Spalte „Aussage“ stehen die Aussagen der Literatur; Zahlen in der Vergleichsspalte sind Einsetzungen bzw. Substitutionsfolgerungen dieser Wache. „Volltext“ bedeutet, dass der relevante Satz im Original-PDF bzw. Original-TeX gelesen wurde, nicht eine Nachprüfung seines Beweises.

| Quelle und Lesung | Aussage | Körper | Verhältnis zu R(3,2,9) = 45 |
|---|---|---|---|
| J. Yang, [arXiv:2609.14393v3](https://arxiv.org/pdf/2609.14393v3), 12.10.2026, Theoreme 1, 2 (Original-PDF, S. 1) | R(3,2,m) ≥ ⌈(24m+2)/5⌉ für m ≥ 3; für m ≥ n ≥ 4: R(n,2,m) ≥ (n+2)m+n−3 | jeder | ⌈218/5⌉ = **44**. Der zweite Satz gilt nicht für n=3; andere Orientierung mit n=9,m=3 erfüllt m≥n nicht. Yang gibt Gleichheit 5m nur für 3≤m≤6 an. |
| A. Tsyganov, U. Parkina, S. Samsonov, M. Rakhuba, [arXiv:2609.22054v1](https://arxiv.org/pdf/2609.22054v1), 18.09.2026, Theorem 1 (Original-PDF) | R(3,2,m) > 24m/5 für m≥1; insbesondere R(3,2,5)=25 mit der Obergrenze | jeder | R > 216/5 = 43,2, also **44**, nicht 45. |
| J. E. Hopcroft, L. R. Kerr, [SIAM J. Appl. Math. 20 (1971), 30–36](https://doi.org/10.1137/0120004), Verlagsabstract; Vorfassung [Cornell TR 69-44 (1969)](https://hdl.handle.net/1813/5902), [Scan des Originals](https://ecommons.cornell.edu/server/api/core/bitstreams/85a69e16-f009-4cd9-bc67-c5208131d051/content), Abstract und S. 27–28 (OCR) | R(p,2,n) ≤ ⌈(3pn+max(p,n))/2⌉; Optimalität im allgemeinen Format im technischen Bericht vermutet. Untergrenzen im Abstract nur für p=1,2 bzw. p=n=3 im nichtkommutativen Modell. | Obergrenze unabhängig vom Körper | ⌈(81+9)/2⌉=45. **Nur Obergrenze** bei m=9. Die Vermutung ist keine Untergrenze. |
| M. Bläser, [Comput. Complexity 8 (1999), 203–226](https://link.springer.com/article/10.1007/s000370050028), Verlagsabstract; Yang v3, S. 1, und Wang v11, §1.1 | R(k,l,m) ≥ kl+lm+k−l+m−3 für 2≤k≤m (Bereich aus Yang); Verlagsabstract gibt die Formel, nicht den Körperbereich | Yang und Tsyganov wenden sie beliebig an; Wang formuliert sie über algebraisch abgeschlossenen Körpern. Volltext nicht zugänglich. | Beste Permutation (2,3,9) ergibt 38; ebenso (2,9,3). Schwächer als 44, unabhängig von der Lesart der Körperbedingung. |
| M. Bläser, [FOCS 1999, 45–50](https://doi.org/10.1109/SFFCS.1999.814576); [STACS-Fassung 2001](https://link.springer.com/chapter/10.1007/3-540-44693-1_9), Verlagsabstract | R(n,n,n) ≥ (5/2)n²−3n | jeder | Quadrat-Satz; auf das gegebene Format nicht direkt anwendbar, nur auf eingebettete Würfel n≤2. Deren Schranken mit Substitution bleiben weit unter 44. |
| M. Bläser, [J. Complexity 19 (2003), 43–60](https://www.sciencedirect.com/science/article/pii/S0885064X02000079), DOI [10.1016/S0885-064X(02)00007-9](https://doi.org/10.1016/S0885-064X(02)00007-9); Verlagsabstract (Suchindex), Körperbereich auch bei Wang v11 §1.1 | R(n,m,n) ≥ 2mn+2n−m−2, m≥n≥3 | jeder | Zwei gleiche Dimensionen ≥3 erforderlich; 2,3,9 verschieden, kleinste 2. Auch kein passendes kleineres Format. |
| Burichenko, [Diskr. Mat. 36 (2024), 15–45](https://www.mathnet.ru/eng/dm1804), [englische Ausgabe 07.12.2026](https://doi.org/10.1515/dma-2026-0015) (Abstracts) | R(3,2,3)=15 | jeder Körper, im Abstract kommutative Ringe | m=3, nicht 9. Spaltenblöcke geben eine Obergrenze, nicht Additivität der Untergrenze. |
| Y. Shitov, [Original-Preprint 30.08.2026](https://doi.org/10.13140/RG.2.2.29432.61441), [Autor-Volltext](https://www.researchgate.net/publication/413758894_Determining_the_tensor_rank_of_2_2_m_matrix_multiplication_with_GPT-56_Sol) (Abstract und Satz; auch Yang §2) | R(2,2,m)=⌈7m/2⌉ | jeder | Aus R(2,2,9)=32 und einem Substitutionsschritt mit +9 folgt ≥41, nicht 45. |
| J. JáJá, J. Takche, [IPL 21 (1985), 123–127](https://doi.org/10.1016/0020-0190(85)90016-x); bibliographische Daten direkt, Formel aus Wang v11 §1.1 und Tsyganov et al. §1 | R_F₂(3,2,m) ≥ ⌈105m/23⌉ | F₂ | ⌈945/23⌉=42. Originalvolltext nicht erreichbar. |
| A. A. Nazarov, [russische Ausgabe 2023](https://www.vestnikcmc.ru/en/articles/article/20967/), [englische Ausgabe](https://link.springer.com/article/10.3103/S0278641923040155), nur Verlagsabstract; Formel aus [Lesenotiz vom 15.12.2026](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/literatur/begleitchat-lesung-nazarov-2023.md) | R_FQ(2,3,m) ≥ 4(1+1/Q³)m, Q = Anzahl der Körperelemente; Formel laut Lesenotiz aus §§2,4 | endliche Körper | Maximum bei Q=2: ⌈(9/2)·9⌉=41; andere Permutationen schwächer. Volltext nicht erreichbar, Formel deshalb aus zweiter Hand. |
| Chengu Wang, [arXiv:2603.07280v11](https://arxiv.org/pdf/2603.07280v11), 29.08.2026, Theorem 1 und Tabelle 3 (Original-PDF) | R(3,3,3)≥20; R(3,3,4)≥25; R(3,4,4)≥29; Tabelle 3 außerdem R(2,3,3)=15 und 19≤R(2,3,4)≤20 | F₂ | Keine Zeile (3,2,9) oder andere Permutation; die drei Hauptformate sind nicht in (2,3,9) eingebettet. Der Wert 19 für m=4 kann mit Substitution um 3 je Spalte erhöht werden, ergibt 34, schwächer als Yang. |
| Chengu Wang, [arXiv:2609.06725v2](https://arxiv.org/abs/2609.06725v2), [Autor-Repo](https://github.com/wcgbg/matrix-multiplication-n333r21f2), README | R(3,3,3)≥21 über F₂; R(2,3,3)=15 über F₃ | F₂, F₃ wie angegeben | Keine Schranke 45 bei m=9. |
| Wusiyuan Sun, [paper/rank334.tex](https://github.com/Lotus-in-Igne/rank334-f2/blob/main/paper/rank334.tex), 03.12.2026, Theorem 1 und Korollar (Original-TeX) | R(3,3,4)≥28, R(3,4,4)≥32, R(4,4,4)≥36 | F₂ | Andere Formate, alle drei Dimensionen ≥3: nicht per Restriktion/Substitution auf (2,3,9) übertragbar. |
| Qian Peng, Peiwei Wu, [All-field lower bounds](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex), 09.12.2026, Theorem 1.1 (Original-TeX) | R(3,3,4)≥26, R(3,4,4)≥32, R(4,4,4)≥37 | jeder | Wie Sun, keine Dimension 2. |
| Peiwei Wu, Qian Peng, [Lower bounds of 32 and 39](https://github.com/zxcipo753/binary-matmul-lower-bounds/blob/main/binary-matmul-lower-bounds.tex), v1.1.0, 05.12.2026, [DOI](https://doi.org/10.5281/zenodo.24836644) (Original-TeX) | R(3,4,4)≥32, R(4,4,4)≥39; auch Beweis R(3,3,3)≥22 | F₂, durch Reduktion auch für ganzzahlige Koeffizienten (nicht für beliebige rationale Koeffizienten) | Keine einschlägige Dimension 2. |
| T. S. Tomar, [arXiv:2610.11823v3](https://arxiv.org/pdf/2610.11823v3) (19.10.2026); [hexagon:2611.00372v2](https://hexagonmath.org/pdf/2611.00372v2) (12.11.2026), Theorem 1.1; Tomar, Rousseau, Rudich, [arXiv:2612.19539v1](https://arxiv.org/pdf/2612.19539v1) (12.12.2026), Original-PDFs | R(3,3,3)=23; R(3,3,4)≥27, R(3,4,4)≥31, R(4,4,4)≥35; zuletzt R(3,3,3)=23 auch mit ganzzahligen Koeffizienten | F₂ (und für die genannten ganzzahligen Aussagen Z) | Andere Formate, keine Dimension 2. |
| A. Ivanov, [Distinguishing fields by matrix multiplication rank](https://github.com/AIV5/mmfield/blob/bc810e8e43669350aeabc5fea2554a55907694b2/pdf/field_and_rank.tex), [Challenge.lean](https://github.com/AIV5/mmfield/blob/bc810e8e43669350aeabc5fea2554a55907694b2/Challenge.lean), Palomar 19.12.2026 (TeX und Aussagen-Datei) | Für endliches K mit Q Elementen R_K(p,2,m)/m ≥ p+p^(1/Q), p≥2,m≥1. Explizite zweiseitige Restabschätzungen bei p,q≥2,p+q≥6; Grenzwert für (3,2) ausdrücklich ausgenommen. | endliche bzw. bei den Restabschätzungen auch unendliche Körper | F₂: R(3,2,9)≥⌈9(3+√3)⌉=43. Q>2 schwächer. Orientierung (9,2,3) ergibt höchstens 36 aus dieser Formel; Restabschätzungen in anderen Orientierungen geben einen kleinen Zuschlag zu 33 bzw. 24 (höchstens 34 bzw. 25 nach Aufrundung). Keine 45. |
| M. Drake Stapleton, [Paper 68, Autor-Projektseite](https://interplane.io/drakestapleton/paper68-matmul-universal-lb), [Zenodo 24732045](https://doi.org/10.5281/zenodo.24732045), 01.12.2026 (direkte Autor-Zusammenfassung) | R(3,3,m)≥6m+1; R(n,l,m)≥(n+l)m+n−2 für n≥4,l≥3,n−1≤(l−1)m | jeder | Erste Familie hat zwei Dimensionen 3; bei der zweiten wäre nur n=9,l=3,m=2 in Betracht zu ziehen, aber 8≤4 ist falsch. Kein Satz für das Zielformat. |
| S. Fan, Z. Wang, [arXiv:2612.09548v1](https://arxiv.org/pdf/2612.09548v1), 06.12.2026, Theorem 1.1 (Original-PDF) | Rang des Rands nach Entfernung des alten a×b×c-Kerns: ab+bc+ca+max(a+b,b+c,c+a)+1, gewöhnlicher Rand | jeder | Ein Randtensor, nicht der volle Matrixmultiplikationstensor; kein Satz R(3,2,9)≥45. |
| K. Lee, [arXiv:2612.07975v2](https://arxiv.org/pdf/2612.07975v2), 12.12.2026 (Original-PDF) | R(N,N,⌊N^α⌋)=Θ_α(N²) für 0≤α<2/(5 log 5) | jeder | Asymptotisches anderes Format, keine konkrete Untergrenze 45. |

**Anmerkung zur Substitution:** Der Schritt R(a+1,b,c)≥R(a,b,c)+max(b,c) (und seine Permutationen) steht z.B. bei Tomar, hexagon:2611.00372v2, Lemma 3.3. Er kann in der Breite m bei festem (3,2) lediglich +3 je zusätzlicher Spalte liefern. Die fremden exakten Werte 15,20,25,30 bei m=3,4,5,6 führen dadurch bei m=9 zu 33,35,37,39; nicht zu 45. Die Untergrenze 44 von Yang ist stärker. Eine Obergrenze für einen größeren Tensor, eine Grenzrang- oder Exponentenaussage kann nicht als entsprechende exakte untere Schranke umgedeutet werden.

**Zusätzliche zielgenaue Suche:** Websuche mit `"3,2,9" "tensor rank" matrix multiplication 45`, `"3, 2, 9" matrix multiplication "45" lower bound`, `"2,3,9" matrix multiplication tensor rank lower bound`, `matrix multiplication bilinear rank "3x2x9" OR "2x3x9" OR "3×2×9" lower bound`, `"3 × 2" "2 × 9" matrix multiplication rank lower bound`, `Hopcroft Kerr conjecture "9" matrix multiplication rank 3 2 2026`. Kein zusätzlicher Fund einer Untergrenze 45. Das [Lille-Katalogblatt 2×3×9](https://fmm.univ-lille.fr/2x3x9.html), direkt gelesen, gibt die **Zerlegung mit 45 Produkten**, als Tensorprodukt der 15er-Zerlegung mit einer 3er-Zerlegung; kein Nachweis der Minimalität. Die [aiXiv-Problemseite Hopcroft–Kerr](https://aixiv.online/problems/hopcroft-kerr-conjecture-on-p-2-n-matrix-multiplication), direkt gelesen, enthielt zwölf Ergebniszeilen (neueste Einträge 16.12.2026), ausschließlich Beiträge zu anderen Breiten bzw. Steigungen, darunter Beiträge dieses Repos. Keine Zeile mit der Untergrenze 45 bei m=9. Die Suchresultate zu den älteren Quellen wurden jeweils auf Originalseiten oder DOI-Seiten zurückgeführt, soweit zugänglich.

### 2. Pflichtpunkte nach Abschnitt 7

#### 2.1 arXiv:2609.14393 und arXiv:2609.22054

- [Yang, aktuelle Eintragsseite](https://arxiv.org/abs/2609.14393): direkt abrufbar, v1 13.09.2026, v2 28.09.2026, **v3 12.10.2026**, keine weitere Fassung gegenüber 17.12.2026. Aktuelles PDF v3, Theoreme 1–2 wie oben.
- [Tsyganov et al., aktuelle Eintragsseite](https://arxiv.org/abs/2609.22054): direkt abrufbar, **v1 18.09.2026**, keine weitere Fassung gegenüber 17.12.2026. Original-PDF gelesen.

#### 2.2 fallnlove/mm325_proof

[Repo](https://github.com/fallnlove/mm325_proof), GitHub-API `/repos/fallnlove/mm325_proof/commits?per_page=1` und [Compare](https://github.com/fallnlove/mm325_proof/compare/759cf4a8524d4212e7832046204c90b9361ba2bb...HEAD): HEAD **`759cf4a8524d4212e7832046204c90b9361ba2bb`**, 0 Commits voraus, 0 zurück. Identisch mit letzter Wache.

#### 2.3 Neue arXiv-Arbeiten in cs.CC

Direkt [cs.CC recent, alle Einträge](https://arxiv.org/list/cs.CC/recent?skip=0&show=2000) (20.12.2026, Sonntag), mit 96 Einträgen für 14.–18.12.2026: Die zehn Titel vom Freitag, 18.12., und die 17 Titel vom Donnerstag, 17.12. (Überlappung am Stichtag), gelesen. Neu seit dem letzten Listentag 17.12. sind zehn Titel. Keiner trägt einen Satz zur Zielschranke; der neue einschlägig klingende „A Tight Dimension Bound for Counting Weisfeiler–Leman on Finite Groups“ ([2612.27922](https://arxiv.org/abs/2612.27922), 17.12. eingereicht/18.12. gelistet) behandelt logische Dimension und Beweiskomplexität, nicht bilinearen Rang.

Weitere Suche in der [arXiv Export-API](https://export.arxiv.org/api/query), Abfragen am 20.12.2026, `sortBy=lastUpdatedDate&sortOrder=descending&max_results=30`:

| Suchausdruck | Gesamttreffer | Einträge aktualisiert seit 17.12. (inkl.) |
|---|---:|---|
| `cat:cs.CC AND all:"tensor rank"` | 64 | keine unter den 30 neuesten |
| `cat:cs.CC AND all:"matrix multiplication"` | 270 | keine unter den 30 neuesten |
| `cat:cs.CC AND all:"lower bound"` | 2842 | 2612.26900v2 (orthogonale Fourierrechnung), 2612.00720v6 (Schaltkreise/inneres Produkt), 2612.25490v2 (Hyperkontraktivität), 2612.27922v1 (Weisfeiler–Leman), 2603.26286v4 (CDCL-Solver); kein Titel zum Ziel |
| `all:"matrix multiplication" AND (all:"tensor rank" OR all:"bilinear complexity")` (alle arXiv-Fächer) | 41 | keine der 30 neuesten; Keewoo Lee 12.12. und Fan/Wang 06.12. als jüngste Treffer zum Thema im Volltext gesichtet, s. Tabelle |

Zusätzlich Datumsfilter `cat:cs.CC AND (all:"tensor rank" OR all:"matrix multiplication" OR all:"lower bound") AND submittedDate:[202612170000 TO 202612202359]` → 1 Treffer ([2612.27922v1](https://arxiv.org/abs/2612.27922v1)). Mit Beginn 15.12. (Überlappung, weil Einreichung und öffentliche Listenaufnahme unterschiedlich sein können) → 9 Treffer, darunter [2612.27001v1](https://arxiv.org/abs/2612.27001v1), approximate slice rank, und [2612.26900v2](https://arxiv.org/abs/2612.26900v2), Orthogonalrechnung; keine Untergrenze für den exakten Rang des Zielformats. Die Zusammenfassungen dieser Treffer sind über die API gelesen. Negative Aussage nur für diese Abfrage und diese Listen.

#### 2.4 openai/math

[Repo](https://github.com/openai/math), [Vergleich seit dem letzten Kopf](https://github.com/openai/math/compare/d8a83e95f2784780115951f4e26343f0de305676...25d68c071b4859f800ddbe07a3d51f37830104d2), GitHub-API und Originaldateien gelesen.

- Alter Stand `d8a83e95f2784780115951f4e26343f0de305676` (15.12.2026).
- Neu: [`da599f2cecbc41da346df8a6f7af76ef37f27771`](https://github.com/openai/math/commit/da599f2cecbc41da346df8a6f7af76ef37f27771), 20.12.2026 01:14:40 UTC, Dezember-19-Manuskripte und Lean-Dateien.
- Neuer HEAD: [`25d68c071b4859f800ddbe07a3d51f37830104d2`](https://github.com/openai/math/commit/25d68c071b4859f800ddbe07a3d51f37830104d2), 20.12.2026 01:19:35 UTC (Merge #10). Vergleich: +2 Commits.
- [Alte CONTENTS.md](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/CONTENTS.md) und [neue CONTENTS.md](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/CONTENTS.md) direkt verglichen. 752 → 756 Manuskripte, 380 → 381 Familien. Neue Familie **386**, Birch–Swinnerton-Dyer und Tate–Shafarevich-Gruppen.
- Zwei GitHub-API-Listen `/repos/openai/math/contents/preprints?ref=<SHA>` verglichen (783→787 Verzeichniseinträge), genau vier neue Namen:
  1. [On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026)
  2. [Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026)
  3. [The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026)
  4. [The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026)

Die vier neuen Inhaltsbeschreibungen betreffen Zahlentheorie und algebraische Geometrie, keine Schranken für den Tensorrang von Matrixmultiplikation. Die rekursive GitHub-Tree-API war gekürzt; darum wurde für die Verzeichnisse die vollständige unmittelbare Inhaltsliste verwendet.

#### 2.5 Register Palomar

[Registry](https://palomar-registry.org/), [API-Dokumentation](https://palomar-registry.org/llms.txt), [direkte JSON-API](https://data.palomar-registry.org/api/v1/results). Stand 20.12.2026: **3541 Einträge, 2681 Projekte, Revision 3514**, gegenüber 2907/Revision 2873 am 17.12.2026. Neuester Eintrag PALOMAR-2026-12-20-000114 (15:53:51 UTC). Die API umfasst die gegenwärtige Fassung jedes Eintrags, ihre Suche durchsucht auch nicht angezeigte Textteile. Abfragen über `q` jeweils bis `next=null`:

| Query | Anzahl |
|---|---:|
| matrix multiplication | 31 |
| tensor rank | 34 |
| matmul | 10 |
| tensorRank | 3 |
| bilinear complexity | 3 |
| Hopcroft Kerr | 8 |
| matrix multiplication tensor | 16 |
| bilinear rank | 19 |
| matrix_multiplication | 31 |
| matrixMultiplication | 0 |
| multiplicative complexity | 2 |
| 3,2,9 | 0 |
| 2,3,9 | 0 |

Zusätzlich `repo=Justus42/matmul-rank-n2m` → 8 Einträge; `id=PALOMAR-2026-12-16-000056` und `id=PALOMAR-2026-12-19-000180` je 1. Vereinigung nach IDs: 56 Treffer aus allen obigen Abfragen, einschließlich fachfremder Treffer. Alle Antworten Revision 3514. Die thematisch einschlägigen Einträge sind unten einzeln aufgeführt; Registeraussagen und Versionsangaben wurden direkt aus dem JSON gelesen, nicht aus früheren Zusammenfassungen. Ferner wurden alle 142 Seiten der unfiltrierten Liste mit 3541 verschiedenen IDs zusätzlich durchsucht (Suchprotokoll am Schluss).

##### Eigene Einträge (alle acht laut Repo-Filter, Version 1)

| Eintrag (direkter Link, v1) | Aussage und Körper | Bezug zum Ziel |
|---|---|---|
| [PALOMAR-2026-11-26-000064](https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000064&version=1), `53e96083` | R(4,2,4)=26, jeder Körper | anderes Format |
| [PALOMAR-2026-11-29-000120](https://palomar-registry.org/entry?id=PALOMAR-2026-11-29-000120&version=1), `5880fa6f` | R(3,2,7)=35, jeder | mit Substitution 41 bei m=9, nicht 45 |
| [PALOMAR-2026-11-30-000043](https://palomar-registry.org/entry?id=PALOMAR-2026-11-30-000043&version=1), `34e45d2a` | R(3,2,5k+2)≥24k+11, k≥1, jeder | m=9 nicht dieser Restklasse |
| [PALOMAR-2026-12-03-000032](https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000032&version=1), `f67037ce` | R(3,2,8)=40, jeder | mit Substitution 43 bei m=9 |
| [PALOMAR-2026-12-03-000060](https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000060&version=1), `f67037ce` | R(3,2,5k+3)≥24k+16, k≥2, jeder | m=9 nicht dieser Restklasse |
| [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009&version=1), `4578e6e7` | 5R≥24m+7 (m≥12); 13R≥63m (alle m), jeder | erste Aussage nicht bei 9; zweite ⌈567/13⌉=44 |
| [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry?id=PALOMAR-2026-12-16-000056&version=1), `0599b77ac64d9c50a2ed6e82860221038c405ffc` | 9 Aussagen: R(16)=79, R(13,14,15)=64,69,74 bei ≥3 Körperelementen; UBs 5m−⌊m/16⌋ (jeder), 5m−⌊2m/25⌋ (≥3 Elemente), m≥3; 34R≥165m (jeder), 335R≥1626m (char≠2); Intervalle bei 25,99 und Grenzwert-Schranken | beide UBs bei m=9 gleich 45, beide LB ⌈1485/34⌉=⌈14634/335⌉=44 |
| [PALOMAR-2026-12-19-000180](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000180&version=1), `8b2ee0288343be4470f21c7d3177c7a513337194`, 19.12. 13:38:13 UTC | (n+2)m+n−2≤R(n,2,m), 4≤n≤m; (n+p)m+n−1≤R(n,p,m), 4≤n≤m,p≥3; Bündel dieser Aussagen; R(3,3,m)≥6m+2 für m≥5, je jeder Körper; R(4,2,5)=32 bei char≠2 | Keine der fünf Aussagen ist auf (2,3,9) in einer zulässigen Permutation anwendbar. |

Die eigenen Einträge sind keine fremden Arbeiten im Sinne der Abbruchregel 3.

##### Fremde Einträge zum Matrixmultiplikationsrang, verwandten Aussagen und Algorithmen

| Eintrag | Aussage laut Register, Körper bzw. Modell | Vergleich |
|---|---|---|
| [PALOMAR-2026-10-07-000007](https://palomar-registry.org/entry?id=PALOMAR-2026-10-07-000007&version=1) v1 | Exponent ω<2.3710449, kommutative Ringe | asymptotische obere Schranke |
| [PALOMAR-2026-10-08-000005](https://palomar-registry.org/entry?id=PALOMAR-2026-10-08-000005&version=1) v1 | ω≤9/4, jeder Körper | ebenso |
| [PALOMAR-2026-10-11-000007](https://palomar-registry.org/entry?id=PALOMAR-2026-10-11-000007&version=1) v1 | ω≤9/4, alle Ringe | ebenso |
| [PALOMAR-2026-10-13-000009](https://palomar-registry.org/entry?id=PALOMAR-2026-10-13-000009&version=1) v1 | Ivanov, R(3,3,3)≥21, jeder Körper | andere Dimensionen |
| [PALOMAR-2026-11-14-000005](https://palomar-registry.org/entry?id=PALOMAR-2026-11-14-000005&version=1) v1 | R(9,10,11)≤640 über Q, Charakteristik 0 | obere Schranke, anderes Format |
| [PALOMAR-2026-11-14-000006](https://palomar-registry.org/entry?id=PALOMAR-2026-11-14-000006&version=1) v1 | R(9,11,11)≤708 über Q, Charakteristik 0 | ebenso |
| [PALOMAR-2026-11-21-000018](https://palomar-registry.org/entry?id=PALOMAR-2026-11-21-000018&version=1) v1 | Strassen-Zerlegung mit 7^k Produkten für 2^k×2^k-Matrizen, Operationenzahlen, Ringe | obere Schranke |
| [PALOMAR-2026-12-04-000034](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000034&version=1) v1 | Bläsers 5m²−6m≤2R(m,m,m), R(2,2,2)=7 und rechteckige/quadratische Substitutionsschranken; SimpleField, inklusive F₂ | keine Schranke 45 für (2,3,9); kein neuer Satz dieses Zielformats |
| [PALOMAR-2026-12-09-000002](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000002&version=1) v1 | Existenz einer speziellen 30-Term-Zerlegung von (3,3,3) mit Integraleigenschaften, Q; Separierung bestimmter Invarianten | kein rangminimaler unterer Rang |
| [PALOMAR-2026-12-19-000146](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000146&version=1) v1 | Ivanov, Unterscheidung endlicher Körper durch Matrixmultiplikationsränge; Restabschätzungen für p+q≥6, s. Tabelle 1; Quelle [AIV5/mmfield](https://github.com/AIV5/mmfield/tree/bc810e8e43669350aeabc5fea2554a55907694b2), Commit `bc810e8e43669350aeabc5fea2554a55907694b2` | **Neuer fremder Eintrag seit 17.12.**; stärker in anderen Bereichen, nicht 45 bei m=9, auch nicht F₂. |

Nahe Treffer anderer Modelle (direkte Registerseiten, jeweils v1 außer wo anders angegeben):
- [PALOMAR-2026-09-30-000014](https://palomar-registry.org/entry?id=PALOMAR-2026-09-30-000014&version=1): Hong–Kung-E/A-Komplexität, kein Tensorrang.
- [PALOMAR-2026-10-28-000017](https://palomar-registry.org/entry?id=PALOMAR-2026-10-28-000017&version=1): Gruppen-Konstruktionen und Set Cover, Bezug zur Cohn–Umans-Methode, keine Zielschranke.
- [PALOMAR-2026-11-21-000007](https://palomar-registry.org/entry?id=PALOMAR-2026-11-21-000007&version=2), v2: planare Separatoren/Nested Dissection; nicht exakter Matrixmultiplikationsrang.
- [PALOMAR-2026-12-16-000036](https://palomar-registry.org/entry?id=PALOMAR-2026-12-16-000036&version=1): Boolesche multiplikative Komplexität von Matrix-/Polynomprodukten, nicht exakter bilinearer Tensorrang. Keine entsprechende untere Schranke.
- [PALOMAR-2026-12-19-000160](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000160&version=1): Graph-Schaltkreise und Rechteck-Exponenten, nicht der konkrete Rang.
- [PALOMAR-2026-11-28-000095](https://palomar-registry.org/entry?id=PALOMAR-2026-11-28-000095&version=1), [PALOMAR-2026-12-07-000053](https://palomar-registry.org/entry?id=PALOMAR-2026-12-07-000053&version=1), [PALOMAR-2026-12-18-000149](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000149&version=1), [PALOMAR-2026-12-19-000098](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000098&version=1): generischer/maximaler Rang bzw. obere Schranken für allgemeine komplexe Tensoren, nicht der Matrixmultiplikationstensor des Zielformats.

### 3. Grenzen der Erhebung

- Volltexte der drei ausdrücklich verlangten älteren Bläser-Veröffentlichungen nicht vollständig zugänglich: Springer-1999-Artikel und Springer-2001-Kapitel als Verlagsabstract, IEEE-1999-Seite robot/JS-Sperre (DOI-Metadaten zugänglich), ScienceDirect-2003 über den Suchindex als Verlagsabstract (direkter Abruf HTTP 403). Die jeweiligen Körperbedingungen sind oben mit Herkunft angegeben; keine weitergehende Aussage über ihre Beweisdetails. Hopcroft–Kerr 1971 ebenfalls nur Verlagsabstract; der zugehörige technische Bericht von 1969 wurde separat im Originalscan an den einschlägigen Stellen gelesen. JáJá–Takche und Nazarov: Verlagsseite bzw. Metadaten direkt nachgesehen, Formeln aus den bezeichneten Sekundärquellen, kein Originalvolltext.
- Palomar: Aussagen, Zusammenfassungen und Quell-Commits gelesen, keine Wiederholung von Lean-Bauten oder Comparator-Läufen. Die Registry-Abfragen erfolgten ohne Anmeldung, ohne Formular, nur lesend. Der Eintrag von AIV5/mmfield wurde zusätzlich im Original-TeX und in der Aussagen-Datei gelesen.
- arXiv-API und cs.CC-Listen können nicht indexierte, nicht veröffentlichte oder anders verschlagwortete Arbeiten übersehen. Die konkrete Aussage über R(3,2,9)≥45 wurde in den beschriebenen Suchwegen nicht gefunden. Alle Zahlenvergleiche betreffen exakten bilinearen Rang, soweit die jeweilige Quelle ihn behandelt.
- Keine Beurteilung einer Argumentation der Stufe 18.


#### Suchprotokoll der unfiltrierten Registry-Liste (Ergänzung zu 2.5)

Die JSON-Liste wurde bei derselben Revision 3514 mit dem opaken `next`-Cursor auf **142 Seiten vollständig bis `next=null`** abgerufen. 3541 Datensätze, 3541 verschiedene IDs, keine Meldung über ausgelassene Datensätze; 674 Datensätze haben `published_at` nach 17.12.2026 08:39 UTC. (Das ist eine Datumszählung, nicht die Differenz der Bestandszahlen.) Über jeden JSON-Datensatz, nicht nur den Titel, lief zusätzlich folgender regulärer Ausdruck (Python, ohne Beachtung der Groß-/Kleinschreibung):

```text
matrix[ -_]?multiplication|matrix.?mult|matmul|hopcroft|tensor[ -_]?rank|bilinear[ -_]?rank|bilinear[ -_]?complexity|(?:3\s*[,x×]\s*2\s*[,x×]\s*9)
```

31 Treffer. Davon 29 bereits in der Vereinigung der API-Textabfragen, zwei zusätzliche fachfremde Treffer: [PALOMAR-2026-12-06-000007](https://palomar-registry.org/entry?id=PALOMAR-2026-12-06-000007&version=1) (nichtkommutative Multinomialungleichungen) und [PALOMAR-2026-12-20-000057](https://palomar-registry.org/entry?id=PALOMAR-2026-12-20-000057&version=1) (Hopcroft im Kontext eines Graphalgorithmus für chemische Graphen). Ebenfalls ausgeschieden: [PALOMAR-2026-09-01-000006](https://palomar-registry.org/entry?id=PALOMAR-2026-09-01-000006&version=1) (Hadamardmatrizen), [PALOMAR-2026-12-19-000144](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000144&version=1) (Sunflower-Kapazität) und [PALOMAR-2026-12-20-000001](https://palomar-registry.org/entry?id=PALOMAR-2026-12-20-000001&version=1) (Entropie/Polynomextraktoren). Zwei der registrierten Einträge haben gekürzte Anzeige-Felder; die separate Textsuche erfasst laut API-Dokumentation den vollständigen Suchtext. Für die einschlägigen Einträge waren die Anzeige-Felder nicht gekürzt.

Damit neu seit der Wache vom 17.12. für den Matrixmultiplikationsrang im engeren Sinne: der fremde Eintrag **PALOMAR-2026-12-19-000146** und der eigene Eintrag **PALOMAR-2026-12-19-000180**. Beide sind oben abgesetzt. Keine Registeraussage wurde gefunden, die die Abbruchregel 3 auslöst.
