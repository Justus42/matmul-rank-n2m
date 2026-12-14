Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturwache: Unter- und Obergrenzen für ⟨2,4,m⟩, m = 6 bis 9

Abrufstand: 14.12.2026. Nur Recherche, keine Beweisarbeit, keine Kontaktaufnahme, keine Repo-Änderung.

## 0. Ergebnis

**[übernommen (Quelle: Yang, v3, Satz 2; Sedoglavic, Einzelformatseiten; Kauers–Moosbauer 2023; AlphaEvolve 2025)]** Stärkste im Suchlauf identifizierte veröffentlichte Untergrenzen und kleinste identifizierte konstruktive Obergrenzen:

| Format (alle Permutationen) | Externe Untergrenze, alle Körper | Interne Zielmarke (ungeprüft) | Externe Obergrenze | Geltungsbereich der Obergrenze |
|---|---:|---:|---:|---|
| ⟨2,4,6⟩ | 37 | 38 | 39 | alle Charakteristiken; Kauers–Moosbauer 2023 |
| ⟨2,4,7⟩ | 43 | 44 | 45 | ℤ, alle Körper |
| ⟨2,4,8⟩ | 49 | 50 | 51 | ℤ, alle Körper |
| ⟨2,4,9⟩ | 55 | 56 | 58 | ℤ[1/2], Charakteristik ≠ 2; für Char. 2 jedenfalls 59 über ℤ durch Blockzerlegung 51+8 |

**[offen]** Keine unabhängige Veröffentlichung oder Ankündigung mit einer Untergrenze von 38, 44, 50 beziehungsweise 56 für das jeweilige Format gefunden, auch keine entsprechend starke körperabhängige Schranke. Ebenso kein exaktes Verfahren gefunden, das unter einer dieser vier Zielmarken liegt. Das ist ein negativer Suchbefund, kein Nachweis der Nichtexistenz oder der Priorität. Insbesondere wird die interne Beweiskette weder geprüft noch hier als bewiesener Satz verwendet. Bei ⟨2,4,9⟩ bleibt eine gleich gute Konstruktion in Charakteristik 2 offen.

## 1. Repo-Abgleich

**[übernommen (Quelle: Begleitchat-Lesenotiz)]** [Lesenotiz n4 kleine Kerne](https://github.com/Justus42/matmul-rank-n2m/blob/812e67dc8389bf00db2baaf5bc69b83a1ddfa413/erkundung/n2n/begleitchat-lesenotiz-n4-kleine-kerne.md), Commit `812e67dc8389bf00db2baaf5bc69b83a1ddfa413`, Blob `2229be0e4fe5e012d16258866989bb116a1f3a39`, Abruf 14.12.2026, Abschnitte „Abgleich mit bekannten Obergrenzen“ und „Stand ⟨4,2,m⟩“. Die Zielmarken sind 38, 44, 50, 56. Die dort aufgeführten Konstruktionen 39, 45, 51, 58 stimmen mit Lille überein. Die folgenden Quellen präzisieren die Körperabhängigkeit. Die Repo-Lesenotiz ist keine unabhängige Prioritätsquelle.

## 2. Untergrenzen

### 2.1 Yang: alle drei arXiv-Fassungen

**[übernommen (Quelle: Jason Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393)]** Die Versionshistorie nennt v1 vom 13.09.2026, v2 vom 28.09.2026, v3 vom 12.10.2026. Abruf sämtlicher Versionsseiten am 14.12.2026. Die einschlägigen Aussagen betreffen exakten Tensorrang, nicht Grenzrang.

- [v1](https://arxiv.org/abs/2609.14393v1), Abstract und Hauptsatz: für n≥4, m≥n die Schranke (n+2)m, hier 36, 42, 48, 54.
- [v2](https://arxiv.org/abs/2609.14393v2), Abstract: dieselbe Schranke für n≥4, die zusätzliche Verbesserung betrifft n=3. Der vollständige v2-Text war im Suchlauf nicht zugänglich; Aussage hier auf den Abstract beschränkt.
- [v3](https://arxiv.org/html/2609.14393v3), Satz 2: R_K(⟨n,2,m⟩) ≥ (n+2)m+n−3 für n≥4, m≥n, beliebiger Körper K. Für n=4 somit 6m+1. Dies ergibt exakt 37, 43, 49, 55. Keine spätere Fassung im Versionsverzeichnis gefunden.

**[offen]** Keine stärkere Aussage für die vier Formate in der eingesehenen aktuellen Fassung gefunden. Keine Behauptung, den vollständigen Beweis von Yang geprüft zu haben.

### 2.2 Ältere Untergrenzen und Grenzrang

**[übernommen (Quelle: Markus Bläser, *Lower bounds for the multiplicative complexity of matrix multiplication*, Computational Complexity 8 (1999); Yang v3, §1)]** [Bibliographischer Nachweis](https://dblp.uni-trier.de/rec/journals/cc/Blaser99.html), Abruf 14.12.2026. Yang v3 referiert für das Format ⟨2,n,m⟩ die Untergrenze nm+n+m−1. Hier ist das 5m+3, also 33, 38, 43, 48. Es handelt sich um eine Tensorrang-Untergrenze; die allgemeine Körperreichweite wird hier aus Yangs Darstellung übernommen, nicht durch Prüfung des historischen Volltextes bestätigt. Sie verbessert Yang v3 in keinem der vier Fälle.

**[übernommen (Quelle: J. M. Landsberg, *New lower bounds for the rank of matrix multiplication*, SIAM J. Comput. 43 (2014), 144–149)]** [DOI](https://doi.org/10.1137/120880276), [zugängliche Textwiedergabe](https://studylib.net/doc/10440745/new-lower-bounds-for-the-rank-of-matrix-multiplication), Abruf 14.12.2026, Sätze 1.1–1.2. Die dortigen Hauptaussagen betreffen Formate mit zwei gleichen Dimensionen beziehungsweise quadratische Matrixmultiplikation im komplexen Kontext. Kein direkter stärkerer Satz für die vier paarweise verschieden dimensionierten Formate identifiziert.

**[übernommen (Quelle: J. M. Landsberg und G. Ottaviani, *New Lower Bounds for the Border Rank of Matrix Multiplication*)]** [arXiv:1112.6007](https://arxiv.org/abs/1112.6007), Abruf 14.12.2026, Abstract und Satz 1.1 in zugänglicher Textfassung. Gegenstand ist Grenzrang. Kein Ergebnis identifiziert, das eine der vier Zielmarken erreicht. Auch Landsberg–Michałek, *On the geometry of border rank decompositions for matrix multiplication*, [DOI](https://doi.org/10.1093/imrn/rnx025), Abruf 14.12.2026, Abstract (quadratische Formate), ergab keinen entsprechenden Nachweis.

**[offen]** Es wird keine vollständige Rang- und Grenzrangtabelle für sämtliche Körper beansprucht. Insbesondere sind Grenzrang-Obergrenzen keine exakten Verfahren und wären für sich kein Widerspruch zur internen Kette. Die besten hier gefundenen unteren Zahlen sind exakte Rang-Untergrenzen von Yang; für Grenzrang wurde keine stärkere einschlägige Zahl gefunden.

### 2.3 Kataloge und laufende Register

**[übernommen (Quelle: *Leaps in Bounds*, Eintrag [matmul-rank-2-4-6](https://leapsinbounds.org/constants/matmul-rank-2-4-6/))]** Abruf 14.12.2026. Literatur-Untergrenze 37, Yang v3; älterer Eintrag 33 (Brockett–Dobkin); oberes Zertifikat 39. Das Register bestätigt den recherchierten Stand für m=6, liefert dort keine Verbesserung gegenüber Yang. Das Datum des jüngeren Zertifikats ist 11.12.2026.

**[offen]** Für die drei weiteren Formate ließen sich die entsprechenden Einzelansichten von Leaps in Bounds im Suchlauf nicht verlässlich abrufen bzw. finden. Deshalb kein Anspruch, deren aktuellen Registerstand vollständig geprüft zu haben. Insbesondere wird daraus kein Nichtvorhandensein eines Eintrags gefolgert.

**[übernommen (Quelle: Alexandre Sedoglavic, *Yet another catalogue of fast matrix multiplication algorithms*, Lille)]** Abruf 14.12.2026, jeweils Abschnitt „Algorithm definition“ der vier Einzelansichten (Links §3). Der Katalog dokumentiert konstruktive Obergrenzen. Daraus folgen keine unteren Schranken oder Optimalitätsbehauptungen.

### 2.4 Neuere Arbeiten, Zitate von Yang und endliche Körper

**[übernommen (Quelle: A. Tsyganov, U. Parkina, S. Samsonov, M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, 18.09.2026)]** [arXiv:2609.22054](https://arxiv.org/abs/2609.22054), Abruf 14.12.2026, Abstract und Einleitung. Die Verbesserung betrifft die Dimensionen 3,2,m, nicht 4,2,m. Von Yang v3 zitiert. Kein Zielwert für die vier gefragten Formate identifiziert.

**[übernommen (Quelle: Lluis Eriksson, *Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of <3, 2, m>*, AIRR.SCIENCE, v1, 10.12.2026)]** [Versionsseite](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/), Abruf 14.12.2026, Abstract, Theoreme 1–5 in der Webübersicht und Referenz 5 (Yang). Das KI-gesichtete, nicht peer-reviewte Manuskript behandelt Moving-Frame-Schranken für ⟨3,2,m⟩. Keine der vier Zielmarken für ⟨2,4,m⟩ angekündigt. Keine Beweisprüfung durchgeführt.

**[übernommen (Quelle: Chengu Wang, *Complexity Lower Bounds of Small Matrix Multiplication over Finite Fields via Backtracking and Substitution*)]** [arXiv:2603.07280](https://arxiv.org/abs/2603.07280), Abruf 14.12.2026, Abstract und Resultatübersicht. Kleine Formate über endlichen Körpern; kein direktes Ergebnis für die vier gesuchten Formate gefunden. Ebenso Wang, *A Lower Bound of 21 for 3×3 Matrix Multiplication over F2*, [arXiv:2609.06725](https://arxiv.org/abs/2609.06725), 06.09.2026, Abstract, Abruf 14.12.2026: andere Formate. Shuxing Yang et al., [arXiv:2609.18722](https://arxiv.org/abs/2609.18722), 16.09.2026, Abstract, Abruf 14.12.2026: strukturelle Untergrenze für quadratische 3×3-Multiplikation über F₂, nicht für die Zielformate.

**[übernommen (Quelle: A. Shpilka, *Lower Bounds for Matrix Product*; N. H. Bshouty, *A Lower Bound for Matrix Multiplication*)]** [arXiv:cs/0201001](https://arxiv.org/abs/cs/0201001), [Bshouty DOI](https://doi.org/10.1137/0218052), Abruf 14.12.2026, Abstracts. Die recherchierten speziellen Schranken für endliche Körper bzw. F₂ betreffen quadratische Matrixmultiplikation. Kein stärkerer Spezialfall für die vier Formate identifiziert.

**[übernommen (Quelle: Fan und Wang, *Exact Rank of the One-Layer Boundary of Matrix Multiplication*, Dezember 2026)]** [arXiv:2612.09548](https://arxiv.org/abs/2612.09548), Abruf 14.12.2026, Abstract und Gegenstandsabgrenzung. Randtensor statt vollständigem Matrixmultiplikationstensor; kein Nachweis einer Zielmarke. Keewoo Lee, *Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication*, [arXiv:2612.07975](https://arxiv.org/abs/2612.07975), Dezember 2026, Abstract, Abruf 14.12.2026: asymptotisches anderes Regime; keine der vier konkreten Zielzahlen identifiziert.

**[offen]** Suchumfang: arXiv seit Juli 2026, allgemeine Websuche, wörtliche Suche nach Yangs arXiv-ID 2609.14393 und Titel, Suchvarianten mit n,2,m und allen Permutationen der vier Dimensionstripel (auch x-Schreibweise), den Zielzahlen, rank, lower bound, border rank, finite field, GF(2), F₂. Kein vollständiger Zitationsgraph stand zur Verfügung. Auch nicht indexierte Manuskripte, Vorträge, neuere private Ankündigungen und anderssprachige Quellen können entgangen sein. Es wurde keine Autorin und kein Autor kontaktiert. Der Befund ist eine Literaturwache und keine systematische Vollerhebung.

## 3. Obergrenzen und Koeffizientenringe

### 3.1 ⟨2,4,6⟩: 39

**[übernommen (Quelle: John E. Hopcroft, Leslie R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, SIAM J. Appl. Math. 20 (1971), 30–36)]** [DOI](https://doi.org/10.1137/0120004), [Cornell-Bericht 1969](https://hdl.handle.net/1813/5902), Abruf 14.12.2026, bibliographische Angaben und Zusammenfassung. Historische Konstruktion 39 gemäß [Lille ⟨2,4,6⟩](https://fmm.univ-lille.fr/2x4x6.html), Abschnitt „Algorithm definition“, Abruf 14.12.2026. Die Original-PDF des historischen Berichts war im Suchlauf nicht vollständig einsehbar.

**[übernommen (Quelle: *Leaps in Bounds*, [Zertifikatsdatei matmul-rank-2-4-6-upper-39.yml](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/matmul-rank/matmul-rank-2-4-6-upper-39.yml))]** Abruf 14.12.2026, Blob `d8ac40b87a81aff482f3b8668587babe13a6ab8c`, Abschnitte `witness`, `source`, `notes`. Das konkrete Zertifikat vom 11.12.2026 stammt laut Notiz aus einer Parameterspezialisierung der Lille-Konstruktion. Die gelesenen Koeffizienten sind ganzzahlig oder dyadisch (Nenner 2 bzw. 4); damit ℤ[1/2], nicht unmittelbar charakteristik-2-tauglich. Dies ist eine Aussage über das konkrete Zertifikat und keine Beschränkung der gesamten Hopcroft–Kerr-Familie.

**[übernommen (Quelle: Manuel Kauers, Jakob Moosbauer, *Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)*, 01.06.2023)]** [arXiv:2306.00882](https://arxiv.org/abs/2306.00882), Abruf 14.12.2026, §3 Tabelle (Zeile (2,4,6): naiv 48, bisher 39, eigene Konstruktion 39), Erläuterung zu Sternchen und Bemerkungen zur Charakteristik. Der Artikel bestätigt 39 ohne Einschränkung der Charakteristik; die eigenen Flip-Graph-Konstruktionen werden aus dem Standardalgorithmus gewonnen und als ganzzahlige, charakteristikunabhängige Schemata beschrieben. Dies ist die Literaturstütze für 39 auch in Charakteristik 2, unabhängig vom dyadischen Leaps-Zertifikat. Die Koeffizienten des dortigen 39er-Schemas wurden nicht separat heruntergeladen oder nachgerechnet.

### 3.2 ⟨2,4,7⟩: 45 und ⟨2,4,8⟩: 51

**[übernommen (Quelle: Alexander Novikov et al., *AlphaEvolve: A coding agent for scientific and algorithmic discovery*, 2025)]** [arXiv:2506.13131](https://arxiv.org/html/2506.13131), Abruf 14.12.2026, §3.1 und Appendix A, Tabelle 3. Dort werden 45 und 51 als exakte Zerlegungen angegeben, nicht Grenzrang.

**[übernommen (Quelle: Google DeepMind, *alphaevolve_results*, [mathematical_results.ipynb](https://github.com/google-deepmind/alphaevolve_results/blob/main/mathematical_results.ipynb))]** Abruf 14.12.2026, Branch main, Blob `1a33a2510b43f87366d564c72b89b02ea989b276`. Das Originalnotebook wurde direkt lesend abgerufen. Abschnitte `Rank-45 decomposition of <2,4,7> over Z` (Zellen 8–10, nullbasiert) und `Rank-51 decomposition of <2,4,8> over Z` (Zellen 11–13) geben die Koeffizientenarrays und Verifikationsaufrufe an. Die dokumentierten ganzzahligen Zerlegungen gelten über allen Körpern einschließlich Charakteristik 2. Die Notebook-Verifikation wurde nicht erneut ausgeführt (Rechercheauftrag, keine eigene Zertifikatsprüfung).

**[übernommen (Quelle: Lille, [⟨2,4,7⟩](https://fmm.univ-lille.fr/2x4x7.html), [⟨2,4,8⟩](https://fmm.univ-lille.fr/2x4x8.html))]** Abruf 14.12.2026, „Algorithm definition“: 45 und 51, jeweils AlphaEvolve. Damit stimmen Primärdaten und Katalog überein.

### 3.3 ⟨2,4,9⟩: 58

**[übernommen (Quelle: Lille, [⟨2,4,9⟩](https://fmm.univ-lille.fr/2x4x9.html))]** Abruf 14.12.2026, „Algorithm definition“. Explizite Blockzerlegung in [⟨2,4,4⟩:26](https://fmm.univ-lille.fr/2x4x4.html) (Hopcroft–Kerr, 1971) und [⟨2,4,5⟩:32](https://fmm.univ-lille.fr/2x4x5.html) (AlphaEvolve). Diese beiden Seiten ebenfalls am 14.12.2026 abgerufen; einschlägiger Abschnitt jeweils „Algorithm definition“. Das sind 26+32=58 Produkte.

**[übernommen (Quelle: AlphaEvolve-Originalnotebook, Abschnitt `Rank-32 decomposition of <2,4,5> over 0.5*Z`, Zellen 5–7)]** Abruf 14.12.2026, Blob wie §3.2. Die 32er-Konstruktion enthält Halbzahlen. Der 58er-Aufbau ist daher über ℤ[1/2] bzw. über Körpern der Charakteristik ungleich 2 belegt; aus diesem Aufbau folgt keine 58er-Schranke für Charakteristik 2. Die ganzzahlige 51er-Konstruktion des Formats ⟨2,4,8⟩ zusammen mit den acht gewöhnlichen Produkten für die zusätzliche Spalte ergibt als elementare Blockzusammensetzung jedenfalls 59 auch in Charakteristik 2. Das ist keine neue Rekordsuche, sondern eine unmittelbare Anwendung der katalogüblichen Blockzerlegung auf bekannte Schemata.

**[offen]** Kein exaktes 57er- oder kleineres Verfahren für ⟨2,4,9⟩ gefunden; auch kein kleineres als 39, 45 bzw. 51 für die übrigen Formate. Keine Aussage, dass 59 in Charakteristik 2 der beste weltweit bekannte Wert sein muss. Keine eigenständige Prüfung der Brent-Gleichungen der veröffentlichten Algorithmen.

## 4. Schluss für den Begleitchat

**[übernommen (Quelle: §2 Yang v3; §3 Quellen der Verfahren)]** Die vier gefundenen Literaturintervalle für den exakten Rang in Charakteristik ungleich 2 lauten [37,39], [43,45], [49,51], [55,58]. Für Charakteristik 2 sind die ersten drei ebenso belegt, für m=9 jedenfalls [55,59]. Alle vier internen Zielmarken liegen innerhalb dieser Intervalle und genau eins über Yang v3.

**[offen]** Die Recherche findet keinen externen Vorrang für die vier beanspruchten Verbesserungen und keinen konstruktiven Gegenbeleg. Das rechtfertigt eine weitere unabhängige Prüfung der internen Beweiskette und später eine erneute Prioritätsrecherche, aber noch keine Aussage „erstmals bewiesen“, keinen Statuswechsel und keine Einreichung. Bei den Katalogen und jüngeren Zitationsquellen bestehen die oben ausdrücklich vermerkten Abruf- und Vollständigkeitsgrenzen.
