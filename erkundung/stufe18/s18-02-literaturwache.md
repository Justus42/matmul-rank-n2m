# S18-02 — Literaturwache (Stufe 18)

**Datum:** 20.12.2026 (Europe/Berlin)  
**Attribution:** OpenAI ChatGPT (genaue Modellversion nicht verifiziert)

**Gegenstand:** R_K(⟨3,2,9⟩) = 45 für jeden Körper K, mit exaktem bilinearem Tensorrang, nicht Grenzrang, Exponent oder beliebiger arithmetischer Schaltkreiskomplexität.

**Befund zur Zusatzfrage:** In den unten dokumentierten Suchen fand ich keine fremde Arbeit, die R_K(⟨3,2,9⟩) ≥ 45 über jedem Körper oder über einem bestimmten Körper zeigt. Hopcroft–Kerr geben R_K ≤ 45; die stärkste einschlägige fremde Untergrenze, die ich in den gelesenen Quellen fand, ergibt 44 (Yang bzw. Tsyganov–Parkina–Samsonov–Rakhuba). Die Gleichheit 45 war im Rahmen der Hopcroft–Kerr-Vermutung vermutet. Die Abbruchregel 3 wird durch keinen Fund ausgelöst. Das ist eine Abgrenzung anhand der genannten Quellen, keine Behauptung vollständiger Neuheit.

Grundlage: [PROTOKOLL.md, main](https://github.com/Justus42/matmul-rank-n2m/blob/main/PROTOKOLL.md), Version 0.22, Abschnitt 3 Stufe 18 und Abschnitt 7; [lit/WACHE.md, main](https://github.com/Justus42/matmul-rank-n2m/blob/main/lit/WACHE.md), letzter Eintrag **17.12.2026, S17-05**, Abfragen 08:22–08:39 UTC (Dateiblob `47b1ba42010d86743a54be7837f5a29fd7c08f0f`). Beide Dateien unmittelbar gelesen. Nur lesende Abrufe; keine Änderung am Repo, kein Einreichen. Kein Gegenstand dieses Berichts ist der Beweis der Stufe.

## 1. Zusatzfrage: Quellen und Vergleich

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

## 2. Pflichtpunkte nach Abschnitt 7

### 2.1 arXiv:2609.14393 und arXiv:2609.22054

- [Yang, aktuelle Eintragsseite](https://arxiv.org/abs/2609.14393): direkt abrufbar, v1 13.09.2026, v2 28.09.2026, **v3 12.10.2026**, keine weitere Fassung gegenüber 17.12.2026. Aktuelles PDF v3, Theoreme 1–2 wie oben.
- [Tsyganov et al., aktuelle Eintragsseite](https://arxiv.org/abs/2609.22054): direkt abrufbar, **v1 18.09.2026**, keine weitere Fassung gegenüber 17.12.2026. Original-PDF gelesen.

### 2.2 fallnlove/mm325_proof

[Repo](https://github.com/fallnlove/mm325_proof), GitHub-API `/repos/fallnlove/mm325_proof/commits?per_page=1` und [Compare](https://github.com/fallnlove/mm325_proof/compare/759cf4a8524d4212e7832046204c90b9361ba2bb...HEAD): HEAD **`759cf4a8524d4212e7832046204c90b9361ba2bb`**, 0 Commits voraus, 0 zurück. Identisch mit letzter Wache.

### 2.3 Neue arXiv-Arbeiten in cs.CC

Direkt [cs.CC recent, alle Einträge](https://arxiv.org/list/cs.CC/recent?skip=0&show=2000) (20.12.2026, Sonntag), mit 96 Einträgen für 14.–18.12.2026: Die zehn Titel vom Freitag, 18.12., und die 17 Titel vom Donnerstag, 17.12. (Überlappung am Stichtag), gelesen. Neu seit dem letzten Listentag 17.12. sind zehn Titel. Keiner trägt einen Satz zur Zielschranke; der neue einschlägig klingende „A Tight Dimension Bound for Counting Weisfeiler–Leman on Finite Groups“ ([2612.27922](https://arxiv.org/abs/2612.27922), 17.12. eingereicht/18.12. gelistet) behandelt logische Dimension und Beweiskomplexität, nicht bilinearen Rang.

Weitere Suche in der [arXiv Export-API](https://export.arxiv.org/api/query), Abfragen am 20.12.2026, `sortBy=lastUpdatedDate&sortOrder=descending&max_results=30`:

| Suchausdruck | Gesamttreffer | Einträge aktualisiert seit 17.12. (inkl.) |
|---|---:|---|
| `cat:cs.CC AND all:"tensor rank"` | 64 | keine unter den 30 neuesten |
| `cat:cs.CC AND all:"matrix multiplication"` | 270 | keine unter den 30 neuesten |
| `cat:cs.CC AND all:"lower bound"` | 2842 | 2612.26900v2 (orthogonale Fourierrechnung), 2612.00720v6 (Schaltkreise/inneres Produkt), 2612.25490v2 (Hyperkontraktivität), 2612.27922v1 (Weisfeiler–Leman), 2603.26286v4 (CDCL-Solver); kein Titel zum Ziel |
| `all:"matrix multiplication" AND (all:"tensor rank" OR all:"bilinear complexity")` (alle arXiv-Fächer) | 41 | keine der 30 neuesten; Keewoo Lee 12.12. und Fan/Wang 06.12. als jüngste Treffer zum Thema im Volltext gesichtet, s. Tabelle |

Zusätzlich Datumsfilter `cat:cs.CC AND (all:"tensor rank" OR all:"matrix multiplication" OR all:"lower bound") AND submittedDate:[202612170000 TO 202612202359]` → 1 Treffer ([2612.27922v1](https://arxiv.org/abs/2612.27922v1)). Mit Beginn 15.12. (Überlappung, weil Einreichung und öffentliche Listenaufnahme unterschiedlich sein können) → 9 Treffer, darunter [2612.27001v1](https://arxiv.org/abs/2612.27001v1), approximate slice rank, und [2612.26900v2](https://arxiv.org/abs/2612.26900v2), Orthogonalrechnung; keine Untergrenze für den exakten Rang des Zielformats. Die Zusammenfassungen dieser Treffer sind über die API gelesen. Negative Aussage nur für diese Abfrage und diese Listen.

### 2.4 openai/math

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

### 2.5 Register Palomar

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

#### Eigene Einträge (alle acht laut Repo-Filter, Version 1)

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

#### Fremde Einträge zum Matrixmultiplikationsrang, verwandten Aussagen und Algorithmen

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

## 3. Grenzen der Erhebung

- Volltexte der drei ausdrücklich verlangten älteren Bläser-Veröffentlichungen nicht vollständig zugänglich: Springer-1999-Artikel und Springer-2001-Kapitel als Verlagsabstract, IEEE-1999-Seite robot/JS-Sperre (DOI-Metadaten zugänglich), ScienceDirect-2003 über den Suchindex als Verlagsabstract (direkter Abruf HTTP 403). Die jeweiligen Körperbedingungen sind oben mit Herkunft angegeben; keine weitergehende Aussage über ihre Beweisdetails. Hopcroft–Kerr 1971 ebenfalls nur Verlagsabstract; der zugehörige technische Bericht von 1969 wurde separat im Originalscan an den einschlägigen Stellen gelesen. JáJá–Takche und Nazarov: Verlagsseite bzw. Metadaten direkt nachgesehen, Formeln aus den bezeichneten Sekundärquellen, kein Originalvolltext.
- Palomar: Aussagen, Zusammenfassungen und Quell-Commits gelesen, keine Wiederholung von Lean-Bauten oder Comparator-Läufen. Die Registry-Abfragen erfolgten ohne Anmeldung, ohne Formular, nur lesend. Der Eintrag von AIV5/mmfield wurde zusätzlich im Original-TeX und in der Aussagen-Datei gelesen.
- arXiv-API und cs.CC-Listen können nicht indexierte, nicht veröffentlichte oder anders verschlagwortete Arbeiten übersehen. Die konkrete Aussage über R(3,2,9)≥45 wurde in den beschriebenen Suchwegen nicht gefunden. Alle Zahlenvergleiche betreffen exakten bilinearen Rang, soweit die jeweilige Quelle ihn behandelt.
- Keine Beurteilung einer Argumentation der Stufe 18.


### Suchprotokoll der unfiltrierten Registry-Liste (Ergänzung zu 2.5)

Die JSON-Liste wurde bei derselben Revision 3514 mit dem opaken `next`-Cursor auf **142 Seiten vollständig bis `next=null`** abgerufen. 3541 Datensätze, 3541 verschiedene IDs, keine Meldung über ausgelassene Datensätze; 674 Datensätze haben `published_at` nach 17.12.2026 08:39 UTC. (Das ist eine Datumszählung, nicht die Differenz der Bestandszahlen.) Über jeden JSON-Datensatz, nicht nur den Titel, lief zusätzlich folgender regulärer Ausdruck (Python, ohne Beachtung der Groß-/Kleinschreibung):

```text
matrix[ -_]?multiplication|matrix.?mult|matmul|hopcroft|tensor[ -_]?rank|bilinear[ -_]?rank|bilinear[ -_]?complexity|(?:3\s*[,x×]\s*2\s*[,x×]\s*9)
```

31 Treffer. Davon 29 bereits in der Vereinigung der API-Textabfragen, zwei zusätzliche fachfremde Treffer: [PALOMAR-2026-12-06-000007](https://palomar-registry.org/entry?id=PALOMAR-2026-12-06-000007&version=1) (nichtkommutative Multinomialungleichungen) und [PALOMAR-2026-12-20-000057](https://palomar-registry.org/entry?id=PALOMAR-2026-12-20-000057&version=1) (Hopcroft im Kontext eines Graphalgorithmus für chemische Graphen). Ebenfalls ausgeschieden: [PALOMAR-2026-09-01-000006](https://palomar-registry.org/entry?id=PALOMAR-2026-09-01-000006&version=1) (Hadamardmatrizen), [PALOMAR-2026-12-19-000144](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000144&version=1) (Sunflower-Kapazität) und [PALOMAR-2026-12-20-000001](https://palomar-registry.org/entry?id=PALOMAR-2026-12-20-000001&version=1) (Entropie/Polynomextraktoren). Zwei der registrierten Einträge haben gekürzte Anzeige-Felder; die separate Textsuche erfasst laut API-Dokumentation den vollständigen Suchtext. Für die einschlägigen Einträge waren die Anzeige-Felder nicht gekürzt.

Damit neu seit der Wache vom 17.12. für den Matrixmultiplikationsrang im engeren Sinne: der fremde Eintrag **PALOMAR-2026-12-19-000146** und der eigene Eintrag **PALOMAR-2026-12-19-000180**. Beide sind oben abgesetzt. Keine Registeraussage wurde gefunden, die die Abbruchregel 3 auslöst.
