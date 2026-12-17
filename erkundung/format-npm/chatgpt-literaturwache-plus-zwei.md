Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturwache: R(⟨4,4,m⟩) ≥ 8m + 4 und R(⟨6,3,m⟩) ≥ 9m + 6

**Stand: 17.12.2026.** Auftrag: [auftrag-chatgpt-literaturwache-plus-zwei.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/auftrag-chatgpt-literaturwache-plus-zwei.md), `main`, Blob `d2cd113076391db8a9eafe2496756d4c2a812a63`. Kontext gelesen: [L2-Bericht, §3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-l2-restprofile.md) (Blob `a4222f52e8fcb5cbfbb51769c85f29ad5a0238c8`), [Opus, §3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/opus-ch-luecken.md) (Blob `97d6c225893d7abc73eae7390156536b0ccc8021`) und die vorherigen Literaturberichte zu 445 und Stapleton +1. Keine Prüfung der internen Beweise in diesem Auftrag.

## 0. Ergebnis zuerst

| Teilfrage | Ergebnis | Einschränkung |
|---|---|---|
| 1. Erreicht eine bekannte Vergleichsschranke einen der Zieleinträge, auch nur über einem bestimmten Körper oder für ein einzelnes m? | **Kein Treffer in den quantitativ auswertbaren Quellen.** Stapleton beansprucht 8m+2 bzw. 9m+4, jeweils zwei darunter. Die ältere Literatur bleibt weiter zurück. Binär folgt für 445 der Wert 43, einer unter 44. | Die endliche-Körper-Arbeit Nazarovs (2023) konnte nicht numerisch ausgewertet werden; deshalb ist die umfassende Existenzfrage offen, nicht mit einem absoluten Nein beantwortet. |
| 2. Beste identifizierte externe Untergrenzen für fünf Formate? | Über jedem Körper ohne den unverifizierten Stapleton-Anspruch: **41, 49, 57, 57, 66**. Mit Stapleton: **42, 50, 58, 58, 67**. Über F₂ ohne Stapleton: **43, 49, 57, 57, 66**. | Werte zum Teil per nachgewiesener elementarer Substitution hergeleitet, nicht als wörtliche Einzelsätze publiziert. Keine Weltbestmarken-Garantie. |
| 3. Neue Arbeiten seit 1.12.2026 mit p≥3? | **Ja:** Stapleton (1.12.), Sun (3.12.), Wu–Peng (4./5.12.), Peng–Wu (9.12.). Kein daraus ermittelter Wert erreicht die fünf Zielwerte. Lee (4.12.) behandelt eine andere dünne Familie und verbessert dort die Obergrenze. | Öffentliche Preprints/Repos sind nicht mit abgeschlossener Begutachtung gleichzusetzen. Keine erneute Lean-Verifikation. |

Damit wäre ein tragfähiger Allfeldsatz für die **beiden gesamten Familien** gegenüber den hier gefundenen externen Vergleichssätzen jeweils um zwei Produkte stärker als Stapletons veröffentlichte Behauptung, um drei gegenüber Yang v3 plus Substitution. Bei 445 würde er auch den derzeit identifizierten binären Wert 43 verbessern, um eins. Das ist eine positive **Neuheitseinschätzung**, kein Neuheitsnachweis. Der Auftrag zählt auch einzelne Körper und einzelne m; gerade hierfür ist der noch nicht ausgewertete Nazarov-Satz ernst zu nehmen.

## 1. Teilfrage 1: Vergleich der Literatur nach Formel und Körper

### 1.1 Notation, Permutationen und Substitution

Sei R_K(a,b,c) der exakte Tensorrang, und seien a≤b≤c die sortierten physischen Dimensionen. Alle sechs Permutationen sind zulässig; insbesondere ist 636 dasselbe Format wie 366, aber eine Voraussetzung an den mittleren Parameter eines Satzes bleibt bestehen.

Für die Übertragung auf größere Formate benutze ich ausschließlich die elementare Substitution

$$R_K(u,v,w)\ge R_K(u-1,v,w)+\max(v,w),\qquad u\ge2.\tag{Sub}$$

Begründung: In einer Zerlegung des Produktes einer u×v- und einer v×w-Matrix spannen die linearen Formen der ersten Eingabe deren Dualraum, da keine nichtnull linke Eingabe mit allen rechten Eingaben zu null multipliziert. Auf der letzten Zeile spannen ihre Einschränkungen also einen v-dimensionalen Raum. Man kann v unabhängige Formen zu null setzen, indem man diese Zeile linear durch die übrigen ersetzt. Nach Weglassen der letzten Ausgabezeile bleibt genau die kleinere Matrixmultiplikation. Damit verschwinden mindestens v Summanden; mit Permutationssymmetrie ebenso w. Der Schluss gilt über jedem Körper. Für eine publizierte Formulierung vgl. Sun, Corollary 2 [S03], das sich auf Tomar, Lemma 3.3 [T2], stützt.

Es wird keine Additivität des Tensorrangs unter direkten Summen oder Multiplikativität einer Ranguntergrenze bei Tensorprodukten angenommen. Eine untere Randrangschranke ist wegen Randrang ≤ Rang auch eine Ranguntergrenze, jedoch nur über dem jeweils gültigen Körper. Bei Skalarerweiterung K⊆L gilt R_L≤R_K. Eine über ℂ bewiesene Schranke gilt auch über Körpern der Charakteristik null (eine hypothetische endliche Zerlegung lebt in einem nach ℂ einbettbaren endlich erzeugten Unterkörper). Eine Aussage über F₂ allein gilt hingegen nicht automatisch über F₄, über beliebigen Körpern der Charakteristik zwei oder über ℚ. Reduktion mod 2 erfasst nur ganzzahlige bzw. 2-integrale rationale Algorithmen.

### 1.2 Bläser 1999 und 2003

**[B1] Markus Bläser, 1999.** *Lower bounds for the multiplicative complexity of matrix multiplication*, Computational Complexity 8, 203–226. [Original/DOI](https://doi.org/10.1007/s000370050028), [Verlagsabstract](https://link.springer.com/article/10.1007/s000370050028). Originalabstract mit Formel gelesen, Volltext hinter Zugangsschranke nicht gelesen. Voraussetzung und Körperangabe zusätzlich in Wang [W], §1.1, direkt nachgelesen.

$$R(\langle l,m,n\rangle)\ge lm+mn+l-m+n-3,\quad n\ge l\ge2.$$

Körper: laut Wang über algebraisch abgeschlossenen Körpern; daher über jedem Körper durch Erweiterung zur algebraischen Abschließung. Die Körperangabe ist hier aus der Sekundärwiedergabe, nicht aus Bläsers Volltext.

Maximum nach Permutation: $(a+b-1)c+a+b-3$. Denn eine Vergrößerung der als mittlere Dimension eingesetzten Zahl von b auf c ändert die Schranke um $(a-2)(c-b)\ge0$, analog beim Tausch mit a.

- 44m: **7m+5**, Abstand zum Ziel m−1 > 0 für m≥5.
- 63m: **8m+6**, Abstand m > 0 für m≥6.

Keine Überschneidung. Auch Substitution aus kleineren Formaten verbessert diese Formel nicht: Bei a,b≥2 steigt das Permutationsmaximum bei Vergrößerung einer Dimension mindestens um das Maximum der beiden anderen Dimensionen.

**[B2] Markus Bläser, FOCS 1999.** *A 5/2 n²-Lower Bound for the Rank of n×n Matrix Multiplication over Arbitrary Fields*, 45–50. [Bibliographie](https://dblp.org/rec/conf/focs/Blaser99.html). Originalvolltext nicht gelesen; Satzformel in Wang [W], §1.1, und Landsberg [L1] eingesehen:

$$R_K(t,t,t)\ge\left\lceil\frac52t^2-3t\right\rceil.$$

Körper: jeder Körper. Die Zielformate enthalten höchstens das Quadrat 444 bzw. 333; daraus ergeben sich höchstens 28 bzw. 14 als quadratische Ausgangsschranken. Kein Vorteil gegenüber [B1]–[B3], auch nach (Sub).

**[B3] Markus Bläser, 2003.** *On the complexity of the multiplication of matrices of small formats*, J. Complexity 19, 43–60. [Originalabstract](https://www.sciencedirect.com/science/article/pii/S0885064X02000079), [DOI](https://doi.org/10.1016/S0885-064X(02)00007-9). Originalabstract mit Formel gelesen; Volltextabruf in dieser Runde nicht erfolgreich. Körperangabe durch [W], §1.1, bestätigt.

$$R_K(\langle n,t,n\rangle)\ge2nt+2n-t-2,\quad t\ge n\ge3.$$

Körper: jeder Körper.

- 44m: direkt **7m+6**, Abstand m−2 > 0 für m≥5.
- 63m: für m>6 keine zwei gleichen Dimensionen; für m=6 zwar zwei Sechsen, aber t=3<6, somit **nicht direkt anwendbar**. Die falsche Einsetzung n=6,t=3 ist kein gültiger Literaturvergleich.
- Aus 33m via drei Substitutionsschritte zu 63m folgt (5m+4)+3m=8m+4 < 9m+6. Für 44m ist die direkte Formel besser als die analoge Folgerung 7m+4 aus 33m.

### 1.3 Landsberg und spätere geometrische Schranken

**[L1] J. M. Landsberg, 2014.** *New Lower Bounds for the Rank of Matrix Multiplication*, SIAM J. Comput. 43, 144–149. [Original-PDF arXiv:1206.1530](https://arxiv.org/pdf/1206.1530), [DOI](https://doi.org/10.1137/120880276). Original Theoreme 1.1/1.2, Einleitung und Körperangabe gelesen; keine vollständige Beweisprüfung. Für 1≤k≤s−1:

$$R_{\mathbb C}(s,s,t)\ge
\left\lceil\frac{2k+1}{k+1}st+s^2-
\left(1+2k\binom{2k}{k-1}\right)s\right\rceil.$$

Körper: ℂ, damit als Ranguntergrenze auch Charakteristik null; keine pauschale Übertragung auf positive Charakteristik. Der Artikel weist ausdrücklich auf einen Fehler im älteren Preprint hin; benutzt wird die korrigierte Formel.

Für s=4 ist die Steigung höchstens 7, und der konstante Term höchstens 4 (bei k=1). Daher höchstens 7m+4 und stets unter 8m+4. Bei m=5,6,7 erhält man nach Maximum über k genau 34, 40, 46. Für 636 setzt man s=6,t=3 ein: k=1 liefert 45, höhere k sind schwächer. Dies gilt auch für dessen Permutationen; bei 637 kommt man aus 636 per (Sub) auf höchstens 51 aus diesem direkten Ausgangssatz. Für allgemeines m≥6 ist derselbe Weg 6m+9, unter 9m+6. Andere kleinere wiederholte Formate (3,3,t) oder (s,s,t) mit kleinen s) bringen ebenfalls keinen Vorteil.

**[L2] A. Massarenti und E. Raviolo, 2012–2014.** *On the rank of n×n matrix multiplication*, [arXiv:1211.6320](https://arxiv.org/abs/1211.6320). Originalabstract gelesen, nicht Vollbeweis. Formel im Abstract:
$$R_{\mathbb C}(s,s,s)\ge (3-1/(k+1))s^2-
[2\binom{2k}{k+1}-\binom{2k-2}{k-1}+2]s.$$
Geometrischer Charakteristik-null-Kontext, keine Allfeldbehauptung. Der ältere Artikel *The rank of n×n matrix multiplication is at least 3n²−2√2 n^{3/2}−3n*, [DOI](https://doi.org/10.1016/j.laa.2013.01.031), Originalabstract gelesen, bedarf laut Landsberg der Korrektur seines Fehlerterms. Diese quadratischen Resultate bringen für die kleinen enthaltenen Quadrate 444 bzw. 333 keinen Vorteil.

**[L3] J. M. Landsberg und G. Ottaviani, 2015.** *New Lower Bounds for the Border Rank of Matrix Multiplication*, ToC 11, 285–298. [Original-PDF](https://theoryofcomputing.org/articles/v011a011/v011a011.pdf), Abstract gelesen; ergänzend rechteckige Formel in [L1] nachgelesen:
$$\underline R_{\mathbb C}(s,s,t)\ge(2s-1)t.$$
Bei 44m: 7m; bei 636: 33. Randrang über ℂ, kein neuer exakter Zielwert.

**[L4] J. M. Landsberg und M. Michałek, 2016/2018.** *A 2n²−log₂(n)−1 Lower Bound for the Border Rank of Matrix Multiplication*, [arXiv:1608.07486, Original-PDF](https://arxiv.org/pdf/1608.07486), [publizierter Artikel](https://doi.org/10.1093/imrn/rnx025). Theorem 1.1 der zugänglichen Vorabfassung und Originalabstract der Zeitschriftenfassung gelesen, nicht Vollbeweis. Die rechteckige Vorab-Satzformel ist (1≤k<s):
$$\underline R_{\mathbb C}(s,s,t)\ge
(2s-1)t+k-\left\lfloor\frac{t\binom{s-1+k}{k-1}}{\binom{2s-2}{s-1}}\right\rfloor.$$
Die publizierte quadratische Abstractformel lautet $2s^2-\lceil\log_2 s\rceil-1$. Körper: ℂ. Bei 44m ist die rechteckige Formel höchstens 7m+3, unter dem Ziel. Bei 636 höchstens 33+5=38; nach (Sub) höchstens 6m+2. Keine Verwechslung von Randrang und exaktem Rang.

**[L5] A. Conner, A. Harper, J. M. Landsberg, 2023.** *New lower bounds for matrix multiplication and det₃*, Forum Math. Pi, [DOI](https://doi.org/10.1017/fmp.2023.14), [Originalmanuskript](https://people.tamu.edu/~jml/BapolarI-11-18.pdf). Abstract und Einleitung gelesen, nicht vollständiger Beweis. Komplexer Randrang, u.a. $\underline R(3,t,t)\ge t^2+1.6t$ für t≥18 in der Vorabfassung (außerdem kleine spezielle Formate). Der Geltungsbereich t≥18 passt nicht zu 636, und bei m>6 sind die beiden größten Dimensionen verschieden. 333≥17 (Randrang) ist gegenüber neueren exakten Ranguntergrenzen schwach. Keine bessere Zielschranke aus den eingesehenen Satzaussagen.

### 1.4 Stapleton und Yang

**[S] M. Drake Stapleton, 1.12.2026.** *Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds*, Paper 68, [Zenodo 24732045](https://zenodo.org/records/24732045), [DOI](https://doi.org/10.5281/zenodo.24732045), [Autoren-README](https://interplane.io/drakestapleton/paper68-matmul-universal-lb). Das Autoren-README einschließlich Satzformulierungen und Verifikationsbehauptungen war als indexierter Originaltext zugänglich; Zenodo-Record, PDF und Lean-Code nicht abrufbar bzw. nicht geprüft. Folglich hier **öffentlich beanspruchte**, nicht unabhängig bestätigte Schranke. Die Verifikationsangaben des Autors wurden nicht reproduziert.

Theorem A behauptet $R_K(3,3,m)\ge6m+1$ für m≥1. Theorem B behauptet:
$$R_K(n,p,m)\ge(n+p)m+n-2,\quad n\ge4,\ p\ge3,\ n-1\le(p-1)m.$$

Körper laut Autor: jeder Körper, ausdrücklich auch endliche und Charakteristik zwei. Das Maximum von B über zulässige Permutationen bei 3≤a≤b≤c, b≥4, ist $(a+b)c+b-2$. Bei festem c als letzter Dimension ist b als n günstiger; Vertauschung der letzten mit einer kleineren Dimension kann den Wert nicht erhöhen. Die optimale Orientierung (n,p,m)=(b,a,c) ist zulässig.

- 44m: **8m+2**.
- 63m: **9m+4**.

Beide liegen für **jedes** m im Zielbereich genau zwei Produkte darunter. Auch unter (Sub) wird diese Differenz nicht geschlossen: Das optimierte B steigt in jeder Dimension mindestens um die maximale der anderen Dimensionen. A liefert beispielsweise 6m+1+2m=8m+1 für 44m und 6m+1+3m=9m+1 für 63m.

**[Y] Jason Yang, v3 vom 12.10.2026.** *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, [arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393v3), [Abstract der Revision gespiegelt](https://www.alphaxiv.org/id/abs/2609.14393). Autorenabstract in v3 über den Spiegel gelesen, direkter arXiv-PDF-Abruf in dieser Runde nicht erfolgreich; Satz auch im Original-TeX von [PW] unten bestätigt. Ältere Abstracts ohne additiven Term kommen weiterhin in Suchtreffern vor; sie sind nicht die aktuelle v3-Formel.

$$R_K(n,2,m)\ge(n+2)m+n-3\quad(m\ge n\ge4),$$
$$R_K(3,2,m)\ge\left\lceil(24m+2)/5\right\rceil\quad(m\ge3).$$

Körper: jeder Körper. Daraus mit (Sub), indem man die Dimension 2 um zwei bzw. eins erhöht:
$$R_K(4,4,m)\ge8m+1,\qquad R_K(6,3,m)\ge9m+3.$$
Beide Zielwerte liegen stets drei höher. Insbesondere wäre plus zwei gegenüber Stapleton nicht nur gegenüber Yang, sondern auch gegenüber seiner indirekten Übertragung neu.

### 1.5 Computerbeweise, finite Körper, Dezember-Preprints

Die stärkste in dieser Recherche gefundene **binäre** Ausgangsschranke für die erste Familie stammt von Wu–Peng. Für die zweite Familie lässt sich aus keiner dieser kleinen binären Aussagen per (Sub) eine Verbesserung gegenüber Yang herleiten.

| ID, Quelle mit Link | Original gelesen? | Formel / Körper |
|---|---|---|
| [W] Chengu Wang, *Automated Lower Bounds for Small Matrix Multiplication Complexity over Finite Fields*, [arXiv:2603.07280v6](https://arxiv.org/html/2603.07280v6), 17.5.2026 | Ja, Original §§1.1–1.2, Theoreme 1–4; keine Zertifikatsprüfung | Über F₂: 333≥20, 234≥19, 334≥25, 344≥29. Über F₃ nennt er reproduzierte ältere Werte 222≥7, 223≥10, 233≥14. |
| [T1] T. S. Tomar, *The rank of 3x3 matrix multiplication over F2 is 23*, [arXiv:2610.11823v3](https://arxiv.org/abs/2610.11823), 19.10.2026 | Originalabstract gelesen; Lean-Nachprüfung hier nicht wiederholt | F₂: R(333)=23, ebenso minimale Länge ganzzahliger Algorithmen. |
| [T2] T. S. Tomar, *The rank of 4×4 matrix multiplication over F2 is at least 35*, [Hexagon 2611.00372v2](https://hexagonmath.org/2611.00372v2), Nov. 2026 | Originalabstract und Theorem 1.1 (PDF-S.1) gelesen | F₂: 334≥27, 344≥31, 444≥35. |
| [S03] Wusiyuan Sun, *A lower bound of 28 for binary 3×3 by 3×4 matrix multiplication*, 3.12.2026, [TeX-Original](https://github.com/Lotus-in-Igne/rank334-f2/blob/main/paper/rank334.tex), [Repo](https://github.com/Lotus-in-Igne/rank334-f2) | Original Theorem 1 und Corollary 2 einschließlich Substitutionsbeweis gelesen, Blob `a0bd0f064e2806345c58623d5a737c1a6995ecd3`; kein Lean-Build | F₂: 334≥28, 344≥32, 444≥36. |
| [WP] Peiwei Wu, Qian Peng, *Lower bounds of 32 and 39 for binary matrix multiplication*, [Hexagon 2612.00461v1](https://hexagonmath.org/2612.00461v1), [Zenodo 24836644](https://doi.org/10.5281/zenodo.24836644), 4.12./Manuskript v1.1.0 am 5.12.2026 | Originalabstract und erste Manuskriptseite sowie öffentliche Methodenbeschreibung gelesen; keine vollständige Beweis-/Verifikationsprüfung | F₂: 344≥32, 444≥39. Auch für ganzzahlige und rationale Algorithmen mit ungeraden Nennern. |
| [PW] Qian Peng, Peiwei Wu, *All-field lower bounds for three small matrix multiplication tensors*, 9.12.2026, [TeX-Original](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex) | Ja, Originalabstract, Theorem `th:main`, Einleitung/Kontexttabelle sowie Anfang der Beweiswerkzeuge gelesen, Blob `1eb4b385dd975e35203656366f738895ee974683`. Nicht vollständige Gegenlesung. | **Jeder Körper:** 334≥26, 344≥32, 444≥37. |

Konsequenzen für 44m: [WP] plus (Sub) liefert $39+4(m-4)=4m+23$, also 43 bei m=5, 47 bei m=6, 51 bei m=7. Der Abstand zum Ziel ist $4m-19$, bei m=5 genau eins, danach mindestens fünf. Über jedem Körper liefert [PW] entsprechend $4m+21$. Beide Steigungen sind nur 4; der additive Vorsprung auf kleinen Quadraten überträgt sich nicht auf große Breiten. [S03] und [T1–T2] sind für 44m nach (Sub) schwächer als [WP].

Für 63m kann 444 gar nicht als Unterformat dienen (kleinste Dimension ist 3). Aus 344≥32 folgt bei optimaler Reihenfolge der Dimensionserhöhungen erst 34m≥32+4(m−4) und dann 36m≥32+4(m−4)+2m=6m+16. Das ist schon für m=6 lediglich 52 statt 60. Die übrigen hier aufgeführten binären Ausgangssätze sind nach (Sub) nicht stärker als dieser Weg. Die Schranke von Yang gilt ohnehin binär und ist stärker.

**[N] A. A. Nazarov, 2023 — ausdrücklicher offener Recherchepunkt.** *A Lower Bound for Bilinear Complexity of Matrix Multiplication over a Finite Field*, Moscow University Computational Mathematics and Cybernetics 47(4), 218–231, [englische Original-Verlagsangabe](https://www.pleiades.online/cgi-perl/search.pl?name=cmatcmgu&number=4&page=218&type=abstract&year=23), [DOI](https://doi.org/10.3103/S0278641923040155). Russisches Original: *О нижней оценке билинейной сложности умножения матриц над конечным полем*, Вестник Московского университета, Serie 15, Nr. 4, 41–53, [russische Originalseite](https://vestnikcmc.ru/articles/article/20967/), [englische Seite des russischen Journals](https://www.vestnikcmc.ru/en/articles/article/20967/). Die beiden Abstracts sprechen explizit von einer verbesserten Schranke für beliebige Matrixformate über endlichen Körpern. **Genaue Formel: nicht zugänglich. Körper: endliche Körper; weitere Einschränkungen nicht aus dem Abstract ersichtlich. Original: Abstracts gelesen, Volltext nicht gelesen.** Der russische Eintrag weist einen PDF-Download aus, aber Web-Abruf und Browserzugriff auf die Originalseite scheiterten (Browser: HTTP/2-Protokollfehler). Auch die Suche unter dem russischen Titel führte nur zu Metadaten/Abstracts. Es wäre unzulässig, daraus eine konkrete Zahl zu erfinden oder zu schließen, dass Nazarov die Ziele nicht erreicht. Dies ist die wichtigste verbliebene externe Prüflücke.

## 2. Teilfrage 2: fünf konkrete Formate

Alle Tabellenwerte sind Untergrenzen für den exakten Rang. Spalte „ohne S“ bedeutet Maximum der quantitativ ausgewerteten externen Satzaussagen einschließlich Substitutionsfolgen und jüngerer Preprints, ohne den nicht unabhängig verifizierten Stapleton-Anspruch. Sie bedeutet **nicht** ausschließlich begutachtete Literatur. Spalte „mit S“ nimmt Stapletons Anspruch als gegeben hinzu. Die internen Zielbeweise und andere noch explorative Aussagen des eigenen Repos sind nicht als unabhängige externe Vorläufer gezählt.

| Format | Bläser 1999 | Bläser 2003 direkt | Landsberg 2014 direkt (ℂ) | Allfeld ohne S | F₂ ohne S | Allfeld mit S (beansprucht) | F₂ mit S (beansprucht) | Ziel |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ⟨4,4,5⟩ | 40 | 41 | 34 | 41 | **43** | 42 | **43** | **44** |
| ⟨4,4,6⟩ | 47 | 48 | 40 | 49 | 49 | 50 | 50 | **52** |
| ⟨4,4,7⟩ | 54 | 55 | 46 | 57 | 57 | 58 | 58 | **60** |
| ⟨6,3,6⟩ | 54 | – | 45 | 57 | 57 | 58 | 58 | **60** |
| ⟨6,3,7⟩ | 62 | – | – | 66 | 66 | 67 | 67 | **69** |

Die Allfeldwerte ohne S sind genau die Zahlen aus [Y] und (Sub); der Wert 41 wird außerdem von [B3] und [PW]+(Sub) erreicht. [WP]+(Sub) ist die Quelle für 43 über F₂ bei 445, und nicht eine explizite Computerberechnung des Formats 445. Die übrigen F₂-Werte ohne S werden durch [Y] erreicht. Für F₂, wenn man auch S zählt, ist bei 445 weiterhin 43 stärker. Für die anderen vier Formate sind es die Werte der Stapleton-Formel.

**Kontrollrechnung.** Für sortierte Tripel wurde ein kleines dynamisches Maximum aus den Formeln [B1–B3], [Y], [PW], der elementaren Flattening-Schranke bc und (Sub) berechnet, getrennt mit/ohne die binären Ausgangswerte [T1], [S03], [WP], und getrennt mit/ohne beide Stapleton-Formeln. Ergänzend wurden [L1] und die rechteckige Vorabformel [L4] über ℂ als Ausgangswerte aufgenommen. Die Zahlen oben wurden reproduziert, und für 5≤m≤100 bzw. 6≤m≤100 trat in diesem Vergleich kein Zieltreffer auf. Die Rekursion an einer Dimension u lautet: Maximum aus dem direkten Ausgangswert und dem Wert der sortierten Vorgängerdimension u−1 zuzüglich max(v,w), mit allen drei möglichen Vorgängern. Das ist nur eine Kontrolle der angegebenen Formeln, keine neue Rangsatzberechnung oder Suche nach Zerlegungen. Die symbolischen Vergleiche in §1 geben die entsprechenden Abstände für allgemeines m, nicht nur bis 100.

**Katalogabgleich [K], sekundär, ausschließlich ℂ:** *Leaps in Bounds* listet [445](https://leapsinbounds.org/constants/matmul-rank-4-4-5/) mit 41, [446](https://leapsinbounds.org/constants/matmul-rank-4-4-6/) mit 48 und [366](https://leapsinbounds.org/constants/matmul-rank-3-6-6/) mit 54. Diese drei Seiten bzw. deren vollständige Suchansichten gelesen. Bei 445 und 446 ist Bläser 2003, bei 366 Bläser 1999 die letzte gelistete Untergrenzenverbesserung. Die direkten Seiten zu 447 und 367 waren beim Abruf nicht zugänglich; die Werte 55 und 62 stammen deshalb aus den klassischen Formeln, nicht aus behaupteter Katalogverifikation. Die älteren dort genannten Brockett–Dobkin-Werte 38,45,53 sind sekundäre Einzelformatwerte aus 1978, nicht selbst im Original geprüft; [Originalbibliographie](https://www.sciencedirect.com/science/article/pii/0024379578900125) aus der vorherigen Literaturwache. Kataloge hinken neuen Preprints nach: Sie belegen nicht, dass die hier stärkeren aus Yang gewonnenen Schranken fehlen oder falsch wären.

**Zum eigenen Projekt, separat:** Im gelesenen L2-Bericht wird 44m≥8m+4 für m≥6 relativ zu den Vorarbeiten und der vollständigen Restliste hergeleitet; m=5 ist Gegenstand der früheren 445-Literaturwache. Opus §3 behauptet 63m≥9m+6 für m≥6 relativ zu S1/S2, (CH) und (K-DG). Diese Aussagen sind der Gegenstand des Vergleichs; ihr Beweisstatus wurde hier nicht aufgewertet. Eine externe Quelle, die eine dieser Familien bereits vollständig abdeckt, habe ich nicht gefunden.

## 3. Teilfrage 3: neue Arbeiten seit Anfang Dezember 2026

**Direkt relevant** sind vier neue Arbeiten, alle in §1 mit Links, exakter Formel, Körper und Lektüregrad dokumentiert:

1. **1.12.: Stapleton [S]**, allgemeiner Anspruch für p≥3. Der engste universelle Vergleich: in beiden Familien genau Ziel minus zwei. Manuskript/Lean mangels Zugriffs nicht geprüft.
2. **3.12.: Sun [S03]**, exakte binäre 334-Untergrenze 28, Folgerungen 344≥32 und 444≥36. Direkte Originallektüre.
3. **4./5.12.: Wu–Peng [WP]**, exakter binärer Rang 344≥32 und 444≥39 als Untergrenzen; über Substitution 445≥43. Neue Kreuzslot-Zählung disjunkter Träger und Quotiententabellen, nicht mit Randrang zu verwechseln. Die [AI Proof Watch-Einordnung vom 16.12.](https://aiproofwatch.com/updates/lower-bounds-of-32-and-39-for-binary-matrix-multiplication-72852a8d) ist eine Sekundärbeurteilung desselben Satzes, kein weiterer Rekord; sie bezeichnet Teile der technischen Prüfung als partiell.
4. **9.12.: Peng–Wu [PW]**, 334≥26, 344≥32, 444≥37 über jedem Körper. Zwei Konduktoren und Symmetrisierer; Original im TeX gefunden. Methodisch sehr relevant für p≥3, quantitativ noch nicht hinreichend für die Zielwerte.

**Geprüfte angrenzende Treffer:**

- **[Lee] Keewoo Lee, 4.12.2026**, *Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication*, [arXiv:2612.07975](https://arxiv.org/abs/2612.07975), [Originalmanuskript, S. 2](https://zga-arxiv.unionpdf.com/pdf/2612.07975#page=2). Originalabstract und Theorem 1.1 gelesen. Für jeden Körper und festes $0\le\alpha<2/(5\log5)$ gilt $N^2\le R_K(N,N,\lfloor N^\alpha\rfloor)\le C_\alpha N^2$. Der Neuigkeitsgehalt ist die konstruktive obere Seite, die weitere logarithmische Faktoren entfernt, nicht eine verbesserte exakte Untergrenze der angefragten Formate. Die untere Seite ist die Flattening-Schranke; keine Zielüberschneidung.
- **[E] Lluis Eriksson, 10.12.2026**, *Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of <3, 2, m>*, [AIRR v1](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/). Originalabstract auf der Veröffentlichungsseite gelesen, Vollbeweis/Lean nicht geprüft. Behauptet über jedem Körper für m=13(2t+1) die Schranke $r\ge126t+64$, für char K≠2 außerdem $46r\ge223m$ (sowie spezielle Paritätssprünge), bedingt mit Zusatzhypothese $125r\ge606m$. Verarbeitet Daten des eigenen Repos. **Innere Dimension 2**, keine direkte Veröffentlichung für p≥3. Selbst die triviale maximal mögliche Ausgangslänge 5m für 32m kann durch drei weitere innere/äußere Schritte nur zu 8m für 44m gelangen (3→4 und 2→4); für 63m wären es 5m+4m=9m. Somit können die untersuchten unteren 32m-Schranken nach bloßer (Sub) keines der beiden Ziele erreichen, ohne einen zusätzlichen neuen Satz.
- **[OAI] OpenAI, 24.11.2026**, *The matrix multiplication exponent is nine fourths*, [Original-TeX](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex). Relevante Originalpassage gelesen: über jedem Körper geometrischer Randrang des Quadrats mindestens $n^{9/4}$, asymptotischer Rang gleich $n^{9/4}$. Das ist älter als das Dezemberfenster. Durch Symmetrisierung des Tensorprodukts dreier permutierter Rechtecke ergibt sich zwar die exakte Ranguntergrenze $(abc)^{3/4}$, die aber etwa für 445 nur 27 (aufgerundet) und für 636 nur 34 (aufgerundet) gibt; sie wächst in m unterlinear. Auch die neu diskutierte rechteckige Exponentenformel, wie sie in [Pokutta, 27.11.2026](https://lemmata.iol.berlin/complete-graph-tensor-rank/) als externer Input angegeben wird, liefert keinen Zieltreffer. Für sortierte logarithmische Größen x≥y≥z>0 lautet der dort zitierte Exponent $x+y+\max((x+y)z-xy,0)^2/(4xyz)$. Zusatzterm ≤ z/4, also höchstens die Vergleichszahl bc·a^(1/4) bei Verwendung nur dieser Exponentenuntergrenze, unter 8m+4 bzw. 9m+6. Pokuttas Originalseite und Formel gelesen, nicht ein eigener neuer Rangrekord für diese Formate.
- **[Eigene 32m-Registrierung]** J. Jeserigk, 10.12.2026, [Palomar-Eintrag, indexierter Abstract](https://aixiv.online/abs/2612.03337): über jedem Körper $5R\ge24m+7$ für m≥12 und $13R\ge63m$ für alle m. Original-Autorenabstract auf der Indexseite gelesen, Lean hier nicht erneut ausgeführt. Gleicher Ausschluss wie bei Eriksson für bloße Substitution; keine unabhängige externe Untergrenze mit p≥3.

Die Recherche umfasste klassische DOI-/Originalseiten, arXiv einschließlich Volltextsuche, Hexagon, Zenodo/Interplane-Index, GitHub-Originale, AIRR, AI Proof Watch, Leaps in Bounds und Suchanfragen zu allen fünf Einzelformaten sowie permutierten/verschiedenen Schreibweisen, bis 17.12.2026. Die Suchtreffer zu schnellen Algorithmen, Upper-Bound-Katalogen und Exponenten sind nicht mit exakten Ranguntergrenzen gleichgesetzt. Die neuen Quellen in §3 zeigen, dass das Gebiet derzeit schnell voranschreitet; ein erneuter Literaturabgleich unmittelbar vor einer möglichen Registrierung wäre sinnvoll.

## 4. Abbruch und Fazit

Die drei Teilfragen sind bearbeitet; Abbruch jetzt, unter der Grenze von etwa 30 inhaltlich ausgewerteten Literaturarbeiten/Katalogen (Mehrfach-URLs einer Arbeit nicht als eigene Arbeiten gezählt). Kein Versuch einer mathematischen Verallgemeinerung über die beiden Zielschranken hinaus, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

**Fazit:** Kein quantitativ ausgewerteter externer Literaturtreffer erreicht eines der Ziele für ein m im jeweiligen Bereich. Der nächstliegende externe Anspruch ist Stapleton +0, der hier auf 8m+2 bzw. 9m+4 führt. Die fünf Zielzahlen 44,52,60,60,69 wären in den untersuchten Vergleichen echte Verbesserungen, auch für F₂. Offen bleibt die endliche-Körper-Literatur insbesondere Nazarov 2023; darüber hinaus ist kein exhaustiver weltweiter Neuheitsbeweis möglich. Die Angabe „jeder Körper“ wäre weiterhin als solche neuheitsrelevant, selbst wenn eine künftige Prüfung einen prioritären Einzelkörper-Treffer findet. 

