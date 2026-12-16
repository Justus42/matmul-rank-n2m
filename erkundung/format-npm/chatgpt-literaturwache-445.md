Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturwache: R(⟨4,4,5⟩) ≥ 44 und Stapleton + 2

**Stand: 16. Dezember 2026.** Auftrag: `erkundung/format-npm/auftrag-chatgpt-literaturwache-445.md` auf `main` (Justus42/matmul-rank-n2m). Nur lesender Zugriff. Exakter Tensorrang, nicht Randrang, nicht Exponent und nicht minimale Länge eines auf eine besondere Koeffizientenmenge beschränkten Suchproblems.

## 1. Tabelle der Schranken und Urteil

Die Zahlen in der Tabelle sind Untergrenzen für dasselbe Format ⟨4,4,5⟩, einschließlich seiner Permutationen. „Folgerung“ bedeutet, dass die Quelle einen Satz für ein anderes Format oder eine Familie angibt und die Zahl hieraus folgt. „Behauptung“ bedeutet keine von mir bestätigte Beweisprüfung. Ein Preprint ist eine öffentliche Quelle, aber nicht notwendig eine begutachtete Publikation.

| Körper / Ring | Untergrenze | Jahr | Quelle, Methode, Evidenz |
|---|---:|---:|---|
| ℂ (Katalogeintrag) | 38 | 1978 | Brockett–Dobkin, *On the optimal evaluation of a set of bilinear forms*, LAA 19, 207–235. Rang-eins-Erzeugung von Matrixräumen. Zahl ausdrücklich **aus zweiter Hand**, aus [Leaps in Bounds](https://leapsinbounds.org/constants/matmul-rank-4-4-5/); [Originalabstract](https://www.sciencedirect.com/science/article/pii/0024379578900125) selbst gesehen, nicht der numerische Originalspezialfall. |
| Jeder Körper | 40 | 1999 | Bläser, *Lower bounds for the multiplicative complexity of matrix multiplication*, Comput. Complexity 8, 203–226. Verallgemeinerte Substitutions-/Multiplikativkomplexitätsschranke. Formel **aus zweiter Hand** anhand Gl. (1) der eingesehenen [Bläser-Arbeit 2003](https://www.sciencedirect.com/science/article/pii/S0885064X02000079) und Zahl im [Katalog](https://leapsinbounds.org/constants/matmul-rank-4-4-5/); [Metadaten 1999](https://dblp.uni-trier.de/rec/journals/cc/Blaser99.html). |
| **Jeder Körper** | **41** | **2003** | Bläser, *On the complexity of the multiplication of matrices of small formats*, J. Complexity 19, 43–60. [Original, Abstract und Einleitung](https://www.sciencedirect.com/science/article/pii/S0885064X02000079) einschließlich Satzformel eingesehen. Substitutionsmethode, direkt auf ⟨4,5,4⟩. |
| ℂ | 34 (nicht rekordfähig) | 2014 | Landsberg, *New Lower Bounds for the Rank of Matrix Multiplication*, Theorem 1.1 mit Parameter 1, [Original-PDF v2](https://arxiv.org/pdf/1206.1530), [Journal](https://doi.org/10.1137/120880276). Koszul-/Strassen-Gleichungen des Randrangs plus Substitution. |
| Jeder Körper | 41 | 2026 | Yang, [arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393), Satz für ⟨n,2,m⟩, hier 31 für ⟨4,2,5⟩; zweimal Substitution mit Gewinn 5. Originalabstract eingesehen; keine Verbesserung von Bläser 2003. |
| Jeder Körper | 41 | 2026 | Peng–Wu, *All-field lower bounds for three small matrix multiplication tensors*, 9.12.2026, [TeX-Original](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex), Theorem 1.1 (`th:main`): R(⟨4,4,4⟩) ≥ 37; Substitution +4. Original-TeX über GitHub gelesen (Blob `1eb4b385dd975e35203656366f738895ee974683`). Zwei koordinatenweise Konduktoren, Symmetrisierer und ein symmetrisches Büschel im quadratischen Fall. |
| Jeder Körper — **öffentlich beansprucht, nicht verifiziert** | **42** | **2026** | M. Drake Stapleton, Paper 68, 1.12.2026, [Interplane-README](https://interplane.io/drakestapleton/paper68-matmul-universal-lb), [Zenodo 24732045](https://zenodo.org/records/24732045). Theorem B laut öffentlich indexiertem Autoren-README; Mehrzeilen-Masterungleichung mit kommutierenden Diagonaloperatoren. Haupttext/Lean nicht eingesehen; Zenodo und direkter Interplane-Abruf schlugen fehl. **Kein bestätigter Satz in diesem Bericht.** |
| F₂ | 39 (überholt) | 2026 | Tejasvi Singh Tomar, [Hexagon 2611.00372v2](https://hexagonmath.org/2611.00372v2), R(⟨4,4,4⟩) ≥ 35 aus Quotientenabschätzungen und Lean-geprüfter Suche; Substitution +4. Autorenabstract eingesehen. |
| **F₂** | **43** | **2026** | Wu–Peng, *Lower bounds of 32 and 39 for binary matrix multiplication*, [Hexagon 2612.00461v1](https://hexagonmath.org/2612.00461v1), Manuskript-Version 1.1.0, 5.12.2026. R_F₂(⟨4,4,4⟩) ≥ 39, daher +4 per Substitution. Originalabstract und Methodenbeschreibung eingesehen: Zählung disjunkter termweiser Träger über verschiedenen Slots, Sylvester-Rangungleichung, Quotientenschranken; Vollbeweis nicht nachgerechnet. |
| ℤ und ℤ_(2) (nur Koeffizienten mit ungeradem Nenner) | 43 | 2026 | Dieselbe Wu–Peng-Schranke durch Reduktion mod 2. Die Aussage für Ringe ist **keine** Aussage für beliebige rationale oder komplexe Koeffizienten. |
| Sonstige Körper, insbesondere F_q für q ≠ 2 | 41; 42 beansprucht | 2003/2026 | Bläser 2003 bzw. Stapleton wie oben. Nazarov 2023 bleibt offen; kein stärkerer numerischer Beleg in den eingesehenen Quellen. |
| Jeder Körper — internes Explorationsresultat S1 | 43 | 2026 | Interner Satz (n+p)m+n−1, nicht als externer Literaturrekord gewertet. |
| Jeder Körper — **Zielkandidat** | **44** | **2026** | Antigravity, (K-DG) mit Δ=1 und S1 §7.3; Opus-Gegenlesung trägt den Schluss relativ zu den Vorarbeiten. Noch nicht nach dem Projektprotokoll abgenommen. |

### Urteil: **NEU nach dem derzeit eingesehenen Stand, mit Vorbehalt.**

- **Jeder Körper:** 41 ist die beste in einer eingesehenen Original-Satzaussage belegte externe Untergrenze. Ein öffentlich beanspruchter allfeldiger Vorläufer 42 existiert (Stapleton), ist aber nicht gleichwertig belegt. Ein bewiesenes 44 wäre +3 gegenüber 41 bzw. +2 gegenüber dem Anspruch 42.
- **ℂ / Charakteristik 0:** 41 bleibt in diesem Abgleich die beste belegte Schranke; Leaps in Bounds führt explizit 41. Kein Beleg für 44 gefunden.
- **F₂:** 43 ist die beste belegte Ableitung aus einer gefundenen externen Quelle. 44 wäre eine Verbesserung um 1.
- **Andere endliche Körper:** Neuheit einer *körperspezifischen* Verbesserung bleibt **unklar**, da Nazarovs genaue Schranke nicht verifiziert wurde. Die Möglichkeit einer früheren endlichen-Körper-Schranke ≥44 widerlegt nicht allein die Neuheit eines Satzes über *jeden* Körper.
- Intern 43 → 44 ist +1. Der Bericht ist **kein Neuheitszertifikat** und keine Abnahme des Beweises. Keine Quelle mit einer nachgewiesenen allfeldigen Untergrenze ≥44 für das Zielformat gefunden.

## 2. Quellenabgleich im Detail

### 2.1 Kataloge und ältere Literatur

**Leaps in Bounds.** [Direkte Formatseite](https://leapsinbounds.org/constants/matmul-rank-4-4-5/), abgerufen am 16.12.2026. Der Gegenstand des Eintrags ist ausdrücklich der Rang über ℂ. Historie der Untergrenzen: 38 (Brockett–Dobkin 1978), 40 (Bläser 1999), 41 (Bläser 2003). Angezeigte Obergrenze 61; diese ist für die Neuheitsfrage der Untergrenze irrelevant. Der Eintrag ist eine nützliche unabhängige Bestätigung der klassischen 41, enthält aber nicht notwendig alle neuen Preprints oder körperabhängigen Resultate.

**Lille / Sedoglavic.** [Haupttabelle](https://fmm.univ-lille.fr/) und [Formatseite 4x4x5](https://fmm.univ-lille.fr/4x4x5.html) tatsächlich eingesehen. Haupttabelle beschreibt explizite Algorithmen und ist ausdrücklich eine Sammlung von Obergrenzen. Die Formatseite zeigt 61 (Novikov et al., AlphaEvolve 2025). Keine Untergrenze, kein Beleg für Optimalität. Die Beobachtung stimmt mit Opus überein.

**Bläser 1999, rechteckige Schranke.** Das Original von 2003 führt seine ältere Ungleichung (1) an:

$$R(\langle \ell,m,n\rangle)\ge \ell m+mn+\ell-m+n-3,\qquad n\ge \ell\ge 2.$$

Wähle (ℓ,m,n)=(4,5,4). Dann erhält man 20+20+4−5+4−3=40. Die DOI-Seite [1999](https://doi.org/10.1007/s000370050028) war nicht abrufbar; die Formel ist daher sekundär anhand der späteren Originalarbeit desselben Autors verifiziert. Nicht mit dem separaten FOCS-Satz für quadratische Formate verwechseln.

**Bläser 2003.** Die Originalseite nennt ausdrücklich

$$R_K(\langle n,m,n\rangle)\ge 2mn+2n-m-2 \quad(m\ge n\ge3).$$

Für n=4, m=5: 40+8−5−2=41. Die Einleitung behandelt allgemein beliebige Körper, die Verbesserung gilt für die bilineare Komplexität. Keine Unklarheit bei Orientierung oder Auswertung. Bezug: Gleichung und anschließende Diskussion in §1; Beweis in §5 der Arbeit. [Original](https://www.sciencedirect.com/science/article/pii/S0885064X02000079).

**Landsberg 2014.** [Original-PDF](https://arxiv.org/pdf/1206.1530) S. 1–2: ausschließlich komplexe Zahlen im Beweis. Theorem 1.1 lautet (Parameter k, um Verwechslung mit der inneren physischen Dimension p zu vermeiden)

$$R_{\mathbb C}(\langle n,n,m\rangle)\ge
\frac{2k+1}{k+1}nm+n^2-\left(1+2k\binom{2k}{k-1}\right)n,\qquad 1\le k\le n-1.$$

Bei n=4,m=5,k=1 liefert das 30+16−12=34. k=2,3 liefern deutlich weniger; das beste dieser drei Werte ist 34. Auch die in derselben Einleitung genannte Randrangschranke 2nm−m=35 ergibt nur R≥35. Kein Konkurrent von 41 oder 44. Die starke asymptotische Schranke ist bei so kleinem n nicht besser. Ein Rang-Untergrenzenresultat über ℂ für einen Tensor mit ganzzahligen Einträgen gilt auch über sämtlichen Körpern der Charakteristik 0: andernfalls hätten die endlichen Brent-Gleichungen einen Lösungspunkt über einem Körper der Charakteristik 0 und damit einen algebraischen Lösungspunkt über ℂ. (Alternativ endlich erzeugten Koeffizientenkörper in ℂ einbetten.)

### 2.2 Aktuelle Arbeiten und die Substitution

**Peng–Wu.** Das tatsächliche TeX-Manuskript vom 9.12.2026 mit `th:main` bestätigt 26 für ⟨3,3,4⟩, 32 für ⟨3,4,4⟩ und 37 für ⟨4,4,4⟩, jeweils für jedes Feld. Es bezeichnet die Theorie ausdrücklich als unabhängig von endlichen Orbitklassifikationen. Die Einleitung verwendet selbst Substitution beim Übergang von ⟨2,4,4⟩ zu ⟨3,4,4⟩ (Gewinn 4). [Originalquelle](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex). Ich habe den Hauptsatz und die Einleitung gelesen, nicht die Beweise unabhängig geprüft.

**Wu–Peng.** Das [Autorenabstract auf Hexagon](https://hexagonmath.org/2612.00461v1) bestätigt R_F₂(344)≥32 und R_F₂(444)≥39 sowie die Übertragbarkeit auf ganzzahlige und ungerade Nenner. Die Zahl 43 ist eine elementare Folgerung, keine Behauptung, dass im Paper ein eigener Satz zum Format 445 steht.

**Warum 37+4 bzw. 39+4 gerechtfertigt ist (eigene Kontrolle):** Schreibe das Produkt einer 4×4- mit einer 4×5-Matrix als die ersten vier Ausgabespalten und die fünfte. Bezeichne die vier Variablen der fünften B-Spalte mit y∈K⁴, die restlichen B-Variablen mit z. Die Einschränkungen der r B-Linearformen auf K⁴ spannen dessen Dualraum: andernfalls gäbe es ein y≠0, dessen Produkt mit jedem A gleich null wäre (A=I widerspricht). Wähle vier Formen mit unabhängigen y-Koeffizienten und löse ihre Nullgleichungen nach y als lineare Funktionen von z auf. Dadurch verschwinden mindestens vier Rang-eins-Summanden. Projektion der Ausgabe auf die ersten vier Spalten ergibt unabhängig vom gewählten y weiterhin das gewöhnliche 4×4-Produkt. Also

$$R_K(\langle4,4,5\rangle)\ge R_K(\langle4,4,4\rangle)+4.$$

Das Argument benötigt keine Erweiterung des Körpers und keine Rangadditivitätsvermutung. Dieselbe Konstruktion gewinnt allgemein beim Vergrößern einer physischen Dimension um eins wenigstens das Maximum der beiden übrigen Dimensionen (durch die freie Permutation des Matrixmultiplikationstensors und Wahl der eliminierten Variablen).

**Stapleton.** Das öffentlich indexierte [Autoren-README Paper 68](https://interplane.io/drakestapleton/paper68-matmul-universal-lb) nennt explizit Theorem B:

$$R_K(\langle n,p,m\rangle)\ge(n+p)m+n-2,\qquad n\ge4,\ p\ge3,\ (p-1)m\ge n-1.$$

Für 445: 3·5≥3, also 42. Das ist eine öffentliche Prioritätsbehauptung, unabhängig davon, ob die Beweisquellen später akzeptiert werden. Direkter Zenodo-/Interplane-Textabruf nicht gelungen; die vom Autor bereitgestellte indexierte Beschreibung enthält Formel und Methode, aber kein von mir geprüftes Beweiszertifikat. Antigravity §4.1 meldet intern einen nicht reproduzierten Build. Das ist eine aus dem Repo übernommene Feststellung, keine eigene Lean-Prüfung. Daher im Bericht bewusst sowohl 41 (belegt) als auch 42 (beansprucht) ausweisen.

**Tomar–Rousseau–Rudich.** [arXiv:2612.19539v1, *Optimal 3×3 Matrix Multiplication over ℤ*, 12.12.2026](https://arxiv.org/html/2612.19539v1), Abstract, Einleitung und Beitragsübersicht eingesehen. Das gemeinsame Manuskript hat drei Autoren (nicht lediglich Rudich–Rousseau). Es bestätigt 22 und anschließend 23 für 333 über F₂, insbesondere exakten Rang 23 über F₂ und über ℤ, durch substitutionstheoretische Quotientenklassifikation, Suche und Lean-Zertifikate. Die einfache Substitution von 333 zu 335, dann 435 und 445 liefert 23+3+3+5+5=39 (vier Dimensionsschritte). Auch die übrigen Reihenfolgen dieser vier Schritte liefern keinen höheren Wert. Kein stärkerer 445-Satz aus der Quelle. Tomars gesondertes [Hexagon-Manuskript zu 444](https://hexagonmath.org/2611.00372v2) (November 2026) liefert ≥35, also ≥39 für 445. Wu–Peng ist stärker.

**Andere Treffer seit 2024.** Gezielte Abfragen zu 445, 4×4×5, rechteckigen Rang-Untergrenzen, arXiv seit 2024 einschließlich Volltextrecherche:
- [Yang, arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393): innerer Faktor 2, hier 31 plus zwei Schritte je 5, also 41.
- [Tsyganov–Parkina–Samsonov–Rakhuba, arXiv:2609.22054](https://arxiv.org/abs/2609.22054): Abstract zur Allfeldschranke bei ⟨3,2,m⟩; kein Satz für das Zielformat.
- [Wang, arXiv:2609.06725](https://arxiv.org/abs/2609.06725): Abstract zu 333 über F₂ und 233 über F₃; kein 445-Resultat.
- [Fan–Wang, arXiv:2612.09548v1](https://arxiv.org/html/2612.09548v1): Theorem 1.1 tatsächlich eingesehen; exakter Rang einer **separaten Randdifferenz**. Dies ist nicht der Rang des vollen Matrixmultiplikationstensors. Insbesondere wäre ein simples Addieren dieses Werts zum Rang des Kerns als Untergrenze unzulässig.
- [Kauers–Wood, *Consequences of the Moosbauer-Poole Algorithms*](https://doi.org/10.1145/3832046.3832048): Autorenabstract und Publikationsseite gesehen; Flip-Graph-Konstruktionen sind Obergrenzen.
- Weitere Treffer zu asymptotischem Rang, ω und schnellen Algorithmen sind keine konkrete neue Untergrenze für 445. Das Ausbleiben eines Treffers ist kein Ausschluss nicht indexierter Arbeiten.

### 2.3 Nazarov: ein konkreter neuer Zugangshinweis, aber keine Zahl

A. A. Nazarov, *A Lower Bound for Bilinear Complexity of Matrix Multiplication over a Finite Field*, Moscow Univ. Comput. Math. Cybern. 47(4), 218–231 (2023), DOI [10.3103/S0278641923040155](https://doi.org/10.3103/S0278641923040155).

Im [englischen Originalabstract](https://www.pleiades.online/cgi-perl/search.pl?name=cmatcmgu&number=4&page=218&type=abstract&year=23) steht nur, dass eine verbesserte Schranke für beliebige Matrixformate über endlichen Körpern erreicht werde. Keine Formel, keine Zahl, keine ausreichenden Voraussetzungen.

**Neu gegenüber der im Repo beschriebenen erfolglosen Volltextsuche:** Die russische Originalpublikation ist bibliographisch identifiziert:

А. А. Назаров, «О нижней оценке билинейной сложности умножения матриц над конечным полем», Вестник Московского университета, серия 15, 2023, № 4, с. 41–53. DOI 10.55959/MSU/0137–0782–15–2023–47–4–41–53. [Russische Artikelseite des Journals](https://vestnikcmc.ru/articles/article/20967/); [englische Parallelseite](https://www.vestnikcmc.ru/en/articles/article/20967/). Die indexierten Verlagsseiten nennen den 28.11.2023 als Publikationsdatum und bieten ausdrücklich einen RU-PDF-Download an. Leider lieferte der direkte Abruf der Seite per Textwerkzeug einen Fehler, im Browser scheiterte die russische Seite am HTTP/2-Protokoll. Weder der PDF-Link selbst noch der Volltext konnten deshalb tatsächlich gelesen werden.

Das ist ein konkreter Anschluss für eine spätere separat beauftragte Literaturprüfung, kein Zahlenbefund. **Keine** Spekulation über den Wert bei q=2,3,4,… oder über die Methode aus dem bloßen Titel. Die Lücke betrifft endlichkörper-spezifische Priorität, nicht direkt die allgemeine Aussage über alle Körper.

## 3. Nebenfrage: (n+p)m+n in (KD)/(K-DG)

Es lohnt sich, nicht nur den Fall p=n zu vergleichen. Im Folgenden verwende ich die sortierte Orientierung 3≤p≤n≤m. Die Symmetrie des Tensors erlaubt es, klassische Schranken und Substitution in der jeweils günstigsten Orientierung zu nutzen.

### 3.1 Bekannte Familien, die die Zielschranke nicht erreichen

Zielwert Z=(n+p)m+n.

- **Bläser 1999 (rechteckige Formel, zitiert in 2003):** L=(n+p)m+n+p−m−3. Abstand Z−L=m−p+3≥3.
- **Bläser 2003**, aus ⟨n,n,m⟩ für p=n: 2nm+2n−m−2, Abstand m−n+2≥2. Allgemeiner darf man auch ⟨p,p,m⟩ als Subformat benutzen und die n-Dimension anschließend erhöhen; L ≥ 2pm+2p−m−2+(n−p)m = (n+p)m+2p−m−2. Abstand n+m−2p+2≥2.
- **Yang 2026 v3** für n≥4, m≥n: (n+2)m+n−3 (für ⟨n,2,m⟩). Nach p−2 Substitutionsschritten erhält man (n+p)m+n−3, also drei Einheiten unter Z.
- **Stapleton 2026 (Anspruch):** Z−2. Die Formel selbst ist im gesamten überlappenden Bereich schwächer als Z; Beweissicherheit hiervon getrennt.

### 3.2 Klassischer Überlappungsbereich — auch bei p<n!

**Bläser 1999 (FOCS):** [Bibliographischer Eintrag mit Allfeld-Titel](https://dblp.org/rec/conf/focs/Blaser99.html); Formel direkt sekundär in Bläser 2003 §1 und in Landsberg 2014, S. 1. Der Satz lautet R_K(⟨p,p,p⟩)≥ceil((5/2)p²−3p) für beliebige Körper. Original-FOCS-Volltext nicht eingesehen. Benutze Substitution:

1. Vergrößere die dritte Dimension p→m: Gewinn p(m−p).
2. Vergrößere die verbleibende p-Dimension p→n: Gewinn m(n−p).

Die Kombination ergibt die **körperunabhängige** klassische Folgerung

$$L_{B}(n,p,m)=nm+\left\lceil\frac32p^2-3p\right\rceil.$$

Damit ist Z schon erreicht, wenn

$$\left\lceil\frac32p^2-3p\right\rceil\ge pm+n.$$

Bei p=n und m=n: Gleichstand ab n=8, strikte Verbesserung für n≥9; bei p=n, m≥n ist die hinreichende ungerundete Bedingung m≤3n/2−4 (strikt bei striktem kleiner als). **Aber auch echt rechteckige Formate liegen in der Überlappung.** Beispiel (n,p,m)=(12,11,12):

- Bläser auf 11³: ceil((5/2)·121−33)=270.
- Substitution: 270+11+12=293.
- Z=(12+11)·12+12=288.

Also ist bereits 293≥288 aus Literatur von 1999 plus Substitution ableitbar, obwohl p<n und das Beispiel im KD-Streifen liegt (p=11≥floor(11/2)+2=7). Das ist eine Korrektur der zu weit gefassten Negativaussage „im gesamten echt rechteckigen Bereich p<n kein Vorläufer“ in AG §4.2. Die korrigierte Aussage muss jedenfalls diesen klassischen Überlappungsbereich ausnehmen. Kein Einwand gegen den Beweis von (KD) selbst.

**Landsberg 2014, über ℂ:** Anwendung von Theorem 1.1 zunächst auf ⟨p,p,m⟩, dann Substitution beim Erhöhen der zweiten p-Dimension auf n, bringt für jeden ganzen 1≤k≤p−1

$$L_{L,k}(n,p,m)=\left\lceil (n-p)m+\frac{2k+1}{k+1}pm +p^2-\left(1+2k\binom{2k}{k-1}\right)p\right\rceil.$$

Mit k=1:

$$L_{L,1}=\left\lceil nm+\tfrac12pm+p^2-3p\right\rceil.$$

Dieser Wert erreicht Z, sobald die aufgerundete Differenz hinreichend ist; eine einfache hinreichende ungerundete Bedingung lautet p²−3p≥pm/2+n. Im selben Beispiel 12,11,12:

- R_C(⟨11,11,12⟩)≥(3/2)·132+121−33=286.
- +12=298 > 288.

Für p=n ergibt sich die in AG genannte Schwelle m≤2n−8 (Gleichheit an der Grenze). **Für größere Dimensionen müssen auch k>1 und verbesserte quadratische asymptotische Schranken berücksichtigt werden**, nicht nur k=1. Beispielsweise hat [Massarenti–Raviolo, arXiv:1211.6320](https://arxiv.org/abs/1211.6320) eine verbesserte quadratische Konstante; Abstract gesehen, nicht jede Versionsformel geprüft. Auch solche quadratischen Resultate können mit Substitution in echt rechteckige Formate übertragen werden.

### 3.3 Konsequenz für die Neuheitsformulierung des allgemeinen Satzes

- (KD): Für m≥n≥5 und floor((n−1)/2)+2≤p≤n ist **die gesamte neue Beweisfamilie** als solche ein möglicher Beitrag, aber nicht jede einzelne Schranke ist neu.
- (K-DG): analog für die in AG §2 und Opus §1 angegebenen Schwellen (p≥4,n≥5,m≥m₀ bzw. p=3,n≥7,m≥m₀). Insbesondere für kleine p, moderate n und große m sind die klassischen genannten Schranken schwächer, sobald die obigen Überlappungsbedingungen nicht vorliegen. Für festes n,p und m→∞ haben die quadrierungsbasierten Schranken geringere Steigung, während Yang bzw. der Stapleton-Anspruch konstante Lücken lassen.
- Beispiel der echten Zielregion: (n,p)=(5,4). Bei m≥5 liefert Yang+Substitution 9m+2, Stapleton beansprucht 9m+3 und Ziel ist 9m+5. Aus Bläser 1999 (4³) folgt über die obige Substitution nur 5m+12, aus Bläser 2003 (⟨4,4,m⟩) plus Substitution 8m+6, also jeweils unter 9m+5. Diese Vergleiche allein schließen andere, nicht gefundene Schranken nicht aus.
- Nazarov 2023 kann die Prioritätsfrage für einzelne endliche Körper verändern. Ohne genaue Formel kein abschließendes Urteil in diesem Teilbereich.

**Empfohlene Formulierung:** „Wir erhalten eine einheitliche allfeldige Schranke, die insbesondere die bisher bekannten unteren Schranken in bestimmten echt rechteckigen Regionen und kleinen Festformaten verbessert; im nahezu quadratischen Bereich überlappt sie mit klassischen stärkeren Resultaten.“ Die Verbesserungsregion vor einer Veröffentlichung anhand der Maxima aller Vergleichsformeln und tatsächlich eingesehenen Spezialresultate ausdrücklich definieren, nicht pauschal p<n behaupten.

## 4. Provenienz, Suchprotokoll und Abbruch

Repo-Lesestand: Auftrag (Blob `cc02965f2d5bff22981c9def98e4702a345e3868`), [Antigravity-Potential](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/antigravity-stapleton-potential.md) §§2,4 (Blob `9362b597790ad200bd55fd3dd41e72b056cc88e0`), [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/opus-gegenlesung-stapleton-kdg.md) §§1,4 (Blob `b7b5f6433992cb58112bb61378a34c304552b749`). Die separat abgefragte jüngste Commit-ID beim Zugriff war `969e374b2322e3942b94d656e6e22cea3b621cc3`; die genannten Blob-IDs identifizieren die direkt gelesenen Versionen unabhängig von allfälligen zwischenzeitlichen Änderungen auf main.

Suchrunde 1: gezielte Sammelsuche für das Festformat, Kataloge, die genannten Autorengruppen und die klassischen Untergrenzen. Suchrunde 2: parallele gezielte Quellensuche und Öffnung der Originalseiten/PDFs; arXiv- und Volltextsuche nach Ergebnissen seit 2024; nach einer unterbrochenen Toolausgabe Fortsetzung der ausstehenden Originalabrufe. Direktzugriff auf Peng–Wu-TeX über GitHub. Nachverfolgung der in Runde 2 gefundenen russischen Nazarov-Artikelseite ohne weitere Suchrunde; HTTP/2-Fehler. Abbruch gemäß Auftrag.

**Prüfstatus:** Literatur-/Aussagenvergleich und eigene Formelauswertungen/Substitutionsfolgerungen. Keine Lean-Prüfung, keine unabhängige Gegenlesung der inneren 445-Herleitung, kein Repo-Eingriff. Keine Behauptung vollständiger bibliographischer Erfassung. Insbesondere Stapletons Originalbeweismaterial und Nazarovs Volltext bleiben offen.

**Übergabe an Claude:** Für 445 die drei Werte 41 (belegt über alle Körper), 42 (Stapleton-Anspruch), 43 (belegt über F₂) sauber unterscheiden. 44 nach der aktuellen begrenzten Recherche ein aussichtsreicher neuer Allfeld-Satz. Bei der allgemeineren Familie die beiden Überlappungsformeln L_B und L_L,k aufnehmen; die Neuheitsbehauptung auch im echt rechteckigen Bereich entsprechend einschränken.
