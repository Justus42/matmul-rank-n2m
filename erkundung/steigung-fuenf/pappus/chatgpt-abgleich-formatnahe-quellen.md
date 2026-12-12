Außerhalb der Stufen, ungeprüft, kein Status.

# Abgleich von vier formatnahen Quellen mit den n2m-Aussagen

**Stand:** 12. Dezember 2026. Nur Literatur- und Inhaltsvergleich, keine Beweisprüfung, keine Rangberechnung, keine Lean-Ausführung. Alle Vergleiche beziehen sich auf den exakten Tensor-/bilinearen Rang, sofern nicht ausdrücklich anders bezeichnet.

## 0. Ergebnis und Reichweite

**Der wichtigste Befund ist eine direkte externe Weiterverwendung des Projekts:** Eriksson nennt in AIRR v1, Abstract, Einleitung und Referenz [6] ausdrücklich `Justus42/matmul-rank-n2m`, Commit `f7252d9a`, dessen 32-Variablen-Zustand `MovingFrameState` und die Datei `SlopeQuadraticBound.lean`. Die Arbeit ist daher keine unabhängige Entdeckung von 63/13 oder Claim A. Sie berichtet zusätzliche Paritätssprünge sowie die Untergrenzen 223/46 (char ≠ 2) und bedingt 606/125. Beide Steigungen sind schwächer als die aktuell mitgeteilte char-≠-2-Steigung 1626/335. Die universelle Untergrenze 63/13 ist als projektseitiger Eingang genannt. Die Paritätssprünge sind gesondert zu würdigen: Sie verbessern punktuell 63/13 und Claim A, auch wenn sie keine höhere asymptotische Steigung liefern. [E]

**MMC:** Im tatsächlich ausgelesenen JSON-Manifest stehen für sämtliche 24 Formate m=9,…,32 die besten expliziten bilinearen Verfahren mit 5m Produkten, einschließlich 90 bei m=18 und 125 bei m=25; die jeweiligen Einträge weisen F₂, F₃, ℤ, ℚ, ℝ, ℂ aus. Das ist erheblich aussagekräftiger als die unvollständige generierte Coverage-Markdowntabelle, die nur bis m=16 reicht. Die separaten kommutativen Katalogwerte (Islam/Rosowski) liegen unter 5m, zählen aber Produkte in einem anderen algebraischen Modell und sind keine Tensorzerlegungen. [M2–M5]

**Yang und Tsyganov et al.:** In den abrufbaren bibliografischen Angaben und Abstract-Auszügen stehen die bereits bekannten Schranken mit Steigung 24/5. Keine der höheren aktuellen Steigungen und kein unter 5m liegendes bilineares Verfahren sind dort gefunden worden. Die Volltexte waren jedoch nicht abrufbar. [Y], [T]

**Grenze des Ergebnisses:** Keine Prioritätsaussage über nicht gelesene Volltexte, keine mathematische Validierung der externen Aussagen und keine erschöpfende Suche. Insbesondere ist das externe Paritätsergebnis nicht als verifiziertes Projektergebnis zu übernehmen.

### Projektbezug und tatsächlicher Stand

- [P1] [Alter Palomar-Entwurf](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/palomar-entwurf-pappus.md), gelesen, Blob `9e3f861b6ba5023d44736b2e84f90025fead57cf`, datiert 12.12.2026. §§1–3 nennen 69/14, 79/16, 1722/355, Claim A und 63/13. Der Entwurf nennt als Referenzcommit `1d8802111fd9ae588da694fb7a0eb8dac891b205`.
- [P2] [Lesenotiz §§19–20, main](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md), gelesen, Blob `e1181df27bf1441ae589f774573655493d378382`. GF(11), ℤ[1/6], GF(4)/F₂(t) werden dort dokumentiert.
- [P3] [PR #1032](https://github.com/Justus42/matmul-rank-n2m/pull/1032) war beim API-Abruf als **offen, nicht gemergt** gemeldet (base `9e5a75007c340ce1e5d43536f8e8efb094f12d63`, head `11f245b9f3e1f751455c8921e71cb2951975b5d0`; angelegt 12.12.2026, 21:44:37 UTC). Deshalb wurde §21 zusätzlich aus dem abrufbaren Merge-Ref `383e267d9ab6987943edbce64df77127232e913c` gelesen, nicht als bereits auf main bestätigter Inhalt: [Lesenotiz §21](https://github.com/Justus42/matmul-rank-n2m/blob/383e267d9ab6987943edbce64df77127232e913c/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md), Blob `351b0c1932fe1fa609034e234d4bc8b0d6441b37`. Dort stehen die GF(3)-/GF(9)-Zertifikate und die Abdeckung aller Körper außer F₂ für den 123er, ausdrücklich vorbehaltlich der projektspezifischen Prüfung. Die zusätzliche Familienschranke mit floor(2m/25) wird dort nur als getestet, nicht als bewiesen bezeichnet und ist nicht Teil dieses Auftrags.
- Als verbindliche **Vergleichsliste** dient die ausdrücklich im Auftrag genannte aktuelle Liste (63/13; 558/115; 1626/335; Claim A; R(13)–R(18); Familienschranke; R(25)). Die zugehörigen aktuellen Lean-Theoreme wurden nicht erneut einzeln überprüft. Die zeitliche Einordnung der späteren Projektresultate stützt sich auf die angegebenen Projektquellen, nicht auf eine vollständige Git-Historie.

## 1. Lluís Eriksson: AIRR

**[E] Quelle:** [Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3, 2, m⟩, AIRR, ARR-2026-2RB6E9VZMG86RT9Z, v1](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/). [Stabiler Record](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/).

**Datum und Herkunft:** 10.12.2026, 05:56:35 UTC (Versionshistorie). Namentlicher Autor Lluís Eriksson. Laut AI assistance statement arbeitete Google Antigravity an mathematischer Synthese, Lean-Formalisierung und Prüfungen unter Erikssons Leitung und Verifikation. AIRR kennzeichnet die Version als gescreent, nicht peer-reviewed. Keine Gleichsetzung mit dem Projektkoordinator Justus Jeserigk. Die dokumentierte Beziehung ist eine Quellenabhängigkeit, keine nachgewiesene personelle Identität.

**Zugriff:** Direkter Seitenabruf scheiterte auch beim Versionslink. Die Suchmaschine lieferte jedoch den indexierten Abstract, die Einleitung mit Satznummern, den Versions-/Provenienzblock, einen Abschnitt zu Theorem 5 und die Referenzliste. Das Folgende ist daraus entnommen; der vollständige 3212-Wörter-Text und das kanonische PDF wurden nicht vollständig gelesen. Kein Nachvollzug der Beweise.

### 1.1 Inhaltsinventar aus den zugänglichen Abschnitten

| Externe Aussage | Körper / Voraussetzung | Fundstelle |
|---|---|---|
| 63m ≤ 13r | alle Körper; übernommen | Abstract, Einleitung, Ref. [6] |
| r ≥ ceil((24m+7)/5), m≥12 (Claim A) | alle Körper; übernommen | Einleitung, Ref. [6]; genauer Geltungsbereich auch [P1] |
| r ≥ 126t+64 für m=13(2t+1), t≥0 | alle Körper | Thm. 3.1 |
| 223m ≤ 46r | char ≠2, D′=0, vorhandener Moving Frame | Thm. 3.2 |
| Paritätssprung für m=46(2t+1): r ≥ 446t+224; ferner m=79: r≥384 | char ≠2, D′=0 | Abstract, Einleitung, Screening-Zusammenfassung zu Thm. 3.2 |
| 606m ≤ 125r; m=79: r≥384 | char ≠2, zusätzlich Q20: q_Y≤4ν+h_* | Thm. 3.3; **bedingt**, Q20 als nicht formalisiert beschrieben |
| LP-Optimalität 63/13, 223/46, 606/125 in drei entsprechenden Relaxationen | jeweilige Relaxationsannahmen; keine Tensor-Rangobergrenzen | Thm. 4.1, Einleitung |
| Exakte ganzzahlige Polyederminima für 3≤m≤95 in drei Regimen | Moving-Frame-System, nicht Existenz von Tensoren | Thm. 4.1 / Einleitung; Einzeltabelle nicht zugänglich |
| R_K(m) ≤ 5m, m≥3; m=2: ≤11 | alle Körper bzw. unital-assoziative Ringe | Thm. 5.1 / Seitenzusammenfassung Theorem 5 |

Die angegebenen primalen LP-Zeugen bei m=130,460,1250 sind zulässige Punkte eines Ungleichungssystems, keine bilinearen Algorithmen. Daher ist das behauptete LP-No-Go nicht mit einer Schranke für zusätzliche Strukturbedingungen oder mit einer asymptotischen Tensor-Rangobergrenze gleichzusetzen. [E, Abstract und Einleitung Thm. 4.1]

### 1.2 Abgleich der Technik

Kurzes wörtliches Zitat aus dem Abstract: „MovingFrameState formalized in Justus42/matmul-rank-n2m“. Als Ausgangscommit ist `f7252d9a` angegeben. Referenz [6] führt Justus42 als Quelle, Referenzen [4] und [5] Tsyganov et al. und Yang. Die Einleitung identifiziert explizit `SlopeQuadraticBound.lean` als Quelle für D′=0. Thm. 3.2 wird als duales Zertifikat aus vorhandenen Ungleichungen beschrieben, Thm. 3.3 als Erweiterung unter Q20. [E]

**Einordnung:** Dasselbe projektspezifische Moving-Frame-System als Ausgangspunkt; nicht nur eine ähnliche Namensgebung. Die zusätzlichen Zertifikate und Paritätssprünge werden von Eriksson als eigene Weiterentwicklung dieses Ausgangspunkts präsentiert. Ob die einzelnen Ungleichungen exakt den heutigen `Slope*`-/`YangBounds`-Dateien entsprechen und welche Resultate im Repo bereits vor dem AIRR-Zeitstempel existierten, wurde nicht anhand der vollständigen Commit-Historie geprüft. Kein Nachweis einer gemeinsamen Person, keiner für eine formelle Zusammenarbeit. Die explizite Zitierung ist hingegen eindeutig.

**Vergleich:** 63/13 und Claim A werden ausdrücklich als vorgelagerte Projektresultate verwendet. Die Paritätsschranke liefert nach der Einleitung für m=13 einen unteren Wert 64 und für m=39,65,91,… einen punktuellen Gewinn gegenüber Claim A. Das ist ein Zusatz zur Publikationsgeschichte der Projektmethodik, nicht eine frühere Konstruktion eines 64er-Algorithmus. 223/46 ist schwächer als 1626/335; auch die bedingte 606/125-Schranke ist schwächer. Die beiden aktuellen Steigungen 558/115 (char 2) und 1626/335 (char ≠2) wurden im zugänglichen Material nicht gefunden. Es gibt dort keine bilineare Obergrenze unter 5m für m≥3. [E, P1, Vergleichsliste]

## 2. Jason Yang: arXiv:2609.14393

**[Y] Quellen:** [arXiv-ID](https://arxiv.org/abs/2609.14393), [bibliografischer arXiv-Spiegel](https://borowiecki.dev/abs/2609.14393), [Abstract-Index SciRate](https://scirate.com/?date=2026-09-15&page=56&range=182), [alphaXiv](https://www.alphaxiv.org/id/abs/2609.14393). Zusätzlich als projektseitige Sekundärquelle [Palomar-Eintrag vom 10.12.2026](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-12-10-000009), der Thm. 1 konkret nennt.

**Datum:** v1 13.09.2026; v3 12.10.2026. Die Titelreihenfolge erscheint in den Indizes in Varianten (2,n,m) bzw. (n,2,m). Die ID und der Autor Jason Yang sind übereinstimmend.

**Herkunft:** namentlicher Autor Jason Yang; GPT-6-Mitwirkung im Titel ausdrücklich angegeben. Weitergehende Aufteilung des mathematischen Beitrags aus dem verfügbaren Material nicht belastbar.

**Zugriff:** arXiv-Abstractseite, HTML und mehrere direkt geöffnete Spiegel waren nicht abrufbar. Bibliografie und Formel sind aus den indexierten Abstracts entnommen; kein vollständiger Text, keine vollständige Satzliste.

| Im Abstract belegte Aussage | Bereich | Fundstelle |
|---|---|---|
| R_K(m) ≥ ceil((24m+2)/5) | m≥3, beliebiger Körper | Abstract; Thm. 1 laut Palomar-Sekundärquelle |
| R_K(⟨n,2,m⟩) ≥ (n+2)m+n−3 | m≥n≥4, beliebiger Körper | Abstract; nicht die gesuchte n=3-Familie |

**Vergleich:** zeitlich früher als die Dezember-Projektangaben; asymptotische Steigung 24/5, schwächer als 63/13, 558/115, 1626/335. Für m≥12 ist die zitierte Yang-Schranke schwächer als Claim A. Die exakten Ränge 13–16, das Intervall bei 17 und die neuen oberen Schranken werden im zugänglichen Abstract nicht genannt. Keine Unter-5m-Konstruktion gefunden. Die Projektbezeichnung „Yang's bound +1“ ist daher bibliografisch angemessen, sofern die Version v3 und der entsprechende Satz korrekt zitiert werden. [Y, P1]

## 3. Tsyganov, Parkina, Samsonov, Rakhuba: arXiv:2609.22054

**[T] Quellen:** [arXiv-ID](https://arxiv.org/abs/2609.22054), [alphaXiv](https://www.alphaxiv.org/abs/2609.22054), [DBLP](https://dblp.org/rec/journals/corr/abs-2609-22054.html), [Abstract-Index](https://papers.cool/arxiv/2609.22054), [SciRate](https://scirate.com/?date=2026-09-24&page=17&range=31), [bibliografischer Index Pith](https://pith.science/paper/2609.22054).

**Datum:** v1 eingereicht am 18.09.2026, in SciRate am 21.09.2026 angekündigt. **Autoren:** Askar Tsyganov, Uliana Parkina, Sergey Samsonov, Maxim Rakhuba. Kein belastbarer KI-Provenienzvermerk aus dem zugänglichen Originalmaterial; die Namen allein sind kein Beleg über den Anteil menschlicher oder KI-Arbeit. Ein Sekundärindex erwähnt Lean-Formalisierung; diese wurde nicht geprüft.

**Zugriff:** arXiv-Abstract und HTML direkt nicht abrufbar, ebenso direkt geöffnete Spiegel. Nur indexierte Abstract-Aussagen und bibliografische Angaben gelesen.

| Aussage | Körper / Bereich | Fundstelle |
|---|---|---|
| R_K(m)>24m/5 | beliebiger Körper; m≥1 laut [P1] bzw. Palomar-Sekundärquelle; Abstract nennt die allgemeine Familie | Abstract |
| R_K(5)=25 | beliebiger Körper | Abstract, zusammen mit klassischer Hopcroft–Kerr-Obergrenze |

**Vergleich:** früherer Untergrenzenkontext; die Steigung ist schwächer als alle drei aktuellen Projektsteigungen. Claim A ist für seinen Geltungsbereich stärker. Das exakte Ergebnis bei m=5 betrifft eine andere Breite als die aktuellen endlichen exakten Werte. Kein R(13)–R(18), kein R(25) und kein bilineares Verfahren unter 5m im zugänglichen Material gefunden. Kein nachgewiesener Bezug zu euren späteren Moving-Frame-Dateien aus den verfügbaren Ausschnitten; die zeitliche Reihenfolge und der Methodenbezug dürfen nicht aus einem Titel abgeleitet werden. [T, P1]

## 4. MMC — Matrix Multiplication Catalog

**[M1] Paper:** Benoit Chatain Lacelle (im HTML-Manuskript Benoit Lacelle), [arXiv:2606.13408](https://arxiv.org/abs/2606.13408), v1 11.06.2026, v2 15.06.2026; [HTML v2](https://arxiv.org/html/2606.13408v2). **Herkunft:** §13 beschreibt Arbeitsteilung zwischen menschlichem Autor und Claude Code (Anthropic); Leitung und Bewertung durch den Autor, umfangreiche Implementierung und Teile der Theorie durch KI. Gelesen: relevante HTML-Abschnitte Abstract, §§3, 8–9, 11, 13 in Ausschnitten, nicht lückenlos der gesamte Volltext. §11.2 verweist statt einer gedruckten Rangliste ausdrücklich auf den laufend aktualisierten Katalog. §9 und §9.4 dokumentieren die konstruktive Realisierung der klassischen Hopcroft–Kerr-Formel, einschließlich der verketteten Fälle bis 32. Die dort angeführten Erfolge für andere zweite Dimensionen sind keine Verbesserungen der hier untersuchten Familie.

**[M2] Explizite Verfahren:** [Repository](https://github.com/solven-eu/matmulcatalog), [Browser](https://www.solven.eu/matmulcatalog/), [docs/catalog.json](https://github.com/solven-eu/matmulcatalog/blob/master/docs/catalog.json). Das JSON-Manifest wurde per GitHub-Lesezugriff vollständig als JSON eingelesen (Blob `28d5fff102c1abab4f2c303d277e02cdf43d523f`). Alle Einträge mit sortiertem Format [2,3,m], 9≤m≤32 wurden herausgefiltert (73 Einträge, einschließlich Varianten und abgeleiteter Verfahren). Es wurden ausschließlich gespeicherte Ränge gelesen, nicht nachgerechnet. Die folgende Tabelle gibt jeweils den kleinsten gelisteten Rang an. Jede Zeile besitzt mindestens ein als `verified:true` markiertes konstruktives Hopcroft–Kerr-Verfahren mit Felderliste `F2,F3,Z,Q,R,C`. Diese Kennzeichnung stammt aus dem Katalog, nicht aus einer eigenen Brent-Prüfung.

**[M3] Separater kommutativer Zweig:** [docs/cited-bounds.json](https://github.com/solven-eu/matmulcatalog/blob/master/docs/cited-bounds.json), Blob `7bbf2fc4410a31d27b4fc9e73a046353e4f985f0`. Für dieselben 24 Formate je ein Eintrag mit `commutative:true`, `field:R/Q/Z`, `scheme_provided:false`, Islam 2009, Kapitel 6 Proposition 3. [docs/derived-from-cited-bounds.json](https://github.com/solven-eu/matmulcatalog/blob/master/docs/derived-from-cited-bounds.json), Blob `d95e8f63f3f6c531036c94c40c3ae398fd270280`: dieselben kommutativen Zahlen für Rosowski 2019, Thm. 2/3, dort als `verified:false` verzeichnet. Der unten notierte kommutative Wert ist jeweils die tatsächlich gespeicherte Zahl; kein selbst berechnetes Verfahren.

| m | Bester expliziter bilinearer Rang [M2], F₂/F₃/ℤ/ℚ/ℝ/ℂ | Kommutativer Wert [M3], nicht Tensor-Rang | HK-Datei (Manifest-Feld `file`, unter `constructed/`) |
|---:|---:|---:|---|
| 9 | 45 | 38 | section9/2x3x9-r45-hk71-433fd2f.json |
| 10 | 50 | 42 | section10/2x3x10-r50-hk71-1d07fb5.json |
| 11 | 55 | 46 | section11/2x3x11-r55-hk71-361efac.json |
| 12 | 60 | 50 | section12/2x3x12-r60-hk71-461f817.json |
| 13 | 65 | 54 | section13/2x3x13-r65-hk71-4b88a1f.json |
| 14 | 70 | 58 | section14/2x3x14-r70-hk71-780d789.json |
| 15 | 75 | 62 | section15/2x3x15-r75-hk71-35657e7.json |
| 16 | 80 | 66 | section16/2x3x16-r80-hk71-ba131e5.json |
| 17 | 85 | 70 | section17/2x3x17-r85-hk71-46b9f8f.json |
| 18 | 90 | 74 | section18/2x3x18-r90-hk71-fa1b146.json |
| 19 | 95 | 78 | section19/2x3x19-r95-hk71-b666fc3.json |
| 20 | 100 | 82 | section20/2x3x20-r100-hk71-f52e2db.json |
| 21 | 105 | 86 | section21/2x3x21-r105-hk71-d6188ea.json |
| 22 | 110 | 90 | section22/2x3x22-r110-hk71-2b41aa1.json |
| 23 | 115 | 94 | section23/2x3x23-r115-hk71-48353b1.json |
| 24 | 120 | 98 | section24/2x3x24-r120-hk71-76f74c8.json |
| 25 | 125 | 102 | section25/2x3x25-r125-hk71-fa883e5.json |
| 26 | 130 | 106 | section26/2x3x26-r130-hk71-4df5909.json |
| 27 | 135 | 110 | section27/2x3x27-r135-hk71-8a211ac.json |
| 28 | 140 | 114 | section28/2x3x28-r140-hk71-7e246c9.json |
| 29 | 145 | 118 | section29/2x3x29-r145-hk71-54f2e91.json |
| 30 | 150 | 122 | section30/2x3x30-r150-hk71-ed4fe56.json |
| 31 | 155 | 126 | section31/2x3x31-r155-hk71-42f4685.json |
| 32 | 160 | 130 | section32/2x3x32-r160-hk71-9196845.json |

### 4.1 Warum die kleineren kommutativen Zahlen nicht die Projektresultate überholen

**[M4] Modellabgrenzung:** [MMC, REFERENCES.md, Eintrag [68] Islam](https://github.com/solven-eu/matmulcatalog/blob/master/REFERENCES.md) nennt die MSc-Arbeit von Md. Nazrul Islam, University of Western Ontario, 2009, Kapitel 6 Proposition 3, als Verallgemeinerung von Waksman. [MMC, Rosowski-Algorithmen, insbesondere Theorem 2](https://github.com/solven-eu/matmulcatalog/blob/master/references/rosowski-algorithms.md) wurde gelesen. Dort werden die Produkte mit gemischten A-/B-Einträgen und rein B-internen Produkten ausgeschrieben. Der Artikel [Rosowski, arXiv:1904.07683](https://arxiv.org/abs/1904.07683) wurde im Abstract gelesen, nicht vollständig; v1 16.04.2019, v2 27.07.2020. Laut Katalogdokumentation liefert Thm. 2 von Rosowski eine divisionsfreie Realisierung über beliebigen kommutativen Ringen, einschließlich F₂. Die Islam- und Rosowski-Originalbeweise wurden hier nicht vollständig gelesen.

Der Unterschied liegt nicht darin, dass Körper nicht kommutativ seien. Auch über einem kommutativen Körper verlangt eine Tensor-Rangzerlegung Produkte mit genau einem linearen Faktor in A und einem linearen Faktor in B. Gemischte Faktoren und Produkte innerhalb eines Eingabeblocks zählen im allgemeineren quadratischen/multiplikativen Modell, nicht als einzelne Rang-eins-Tensorterme. Die Katalogbezeichnung `commutative` bzw. `bilinear-commutative` darf daher nicht als Aussage über den exakten Tensor-Rang verstanden werden. MMC selbst unterscheidet diese Modelle; in seinem Rosowski-Exzerpt sind solche gemischten Faktoren ausdrücklich ausgewiesen. [M1 §3, M3, M4]

**Konsequenz für die Formulierung:** „Keine früheren Verfahren mit weniger als 5m Multiplikationen“ ohne Einschränkung wäre zu weit. Die kleineren kommutativen Werte sind früher dokumentiert. „Keine früheren exakten bilinearen Tensorzerlegungen mit weniger als 5m Produkten in den geprüften Katalogeinträgen gefunden“ ist die passende eingeschränkte Aussage. Insbesondere sind 74 und 102 bei m=18 bzw. 25 keine Gegenbeispiele zum Projekt-Tensorrang, obwohl sie im allgemeineren Modell weniger Produkte zählen.

### 4.2 Weitere Katalogdateien und Stand

**[M5]** [generated/COVERAGE.md](https://github.com/solven-eu/matmulcatalog/blob/master/generated/COVERAGE.md), Blob `5ad29c14c6cbd25049e2c8a7aaed2d07511ac24a`, weist für die gesuchte Familie nur m=9–16 aus (Zeilen 142,180,226,284,350,432,524,631). Einige F₂-Zellen fehlen dort, obwohl [M2] für dieselben Formate F₂-Verfahren ausweist. Die Tabelle ist daher nicht als vollständiger aktueller Nachweis geeignet. Das JSON-Manifest ist für diesen Abgleich maßgeblich; die Dateiversionen wurden per Blob-SHA dokumentiert. Einzelne Veröffentlichungsdaten aller Manifestzeilen wurden nicht separat verifiziert, daher keine Rückdatierung aller Katalogdaten auf den Juni-Preprint.

**[M6]** [docs/lower-bounds.json](https://github.com/solven-eu/matmulcatalog/blob/master/docs/lower-bounds.json), Blob `35a578d0791883e4f38d68e39ba5adade4e72c18`, wurde als JSON eingelesen. Für [2,3,m] mit 9≤m≤32 gab es keine direkt entsprechenden numerischen Einträge. Keine der Projektsteigungen wurde dort als familienbezogene Untergrenze gefunden. Das ist ein Datenbankbefund, keine Aussage über die gesamte Literatur. Die zusätzlichen höheren Varianten im Manifest sind keine Verbesserung; insbesondere 46 bei m=9, 56 bei m=11, 66 bei m=13 und 71 bei m=14.

## 5. Vergleichsmatrix je Projektaussage

Lesart: „schwächer/stärker“ bezeichnet die externe Aussage gegenüber der Projektaussage auf gemeinsamem Geltungsbereich; bei exakten Rängen wird zwischen Unter- und Obergrenzenseite unterschieden. „Nicht gefunden“ bedeutet ausschließlich in den beschriebenen zugänglichen Teilen. „Unabhängig“ bezeichnet hier einen anderen Gegenstand, nicht unabhängig bewiesene Mathematik. Für die zeitliche Priorität gelten die Einschränkungen in §0; keine Gleichsetzung von Dokumentdatum und Entdeckungsdatum.

| Projekt (Auftragsliste) | Eriksson 10.12.2026 [E] | Yang, Sep/Okt [Y] | Tsyganov et al., Sep [T] | MMC [M1–M6] |
|---|---|---|---|---|
| 63/13, alle Körper | gleich als übernommener Eingang; punktuell stärkere Parität, nicht höhere universelle Steigung | früher, schwächere Steigung | früher, schwächere Steigung | keine entsprechende Untergrenze gefunden |
| 558/115, char 2 | nicht gefunden; universelles 63/13 schwächer asymptotisch | früher, schwächer asymptotisch | früher, schwächer asymptotisch | nicht gefunden |
| 1626/335, char ≠2 | 223/46 und bedingt 606/125 schwächer asymptotisch; separate Paritätssätze | früher, schwächer asymptotisch | früher, schwächer asymptotisch | nicht gefunden |
| Claim A: 24m+7≤5R, m≥12 | gleich als übernommener Eingang; Thm. 3.1 punktuell stärker | früherer, schwächerer Ausgangssatz | früher, schwächer | nicht gefunden |
| R(13)=64, \|K\|≥3 | Unterseite 64 aus Thm. 3.1, für alle Körper; keine passende Oberseite gefunden | frühere schwächere Unterseite; keine passende Oberseite gefunden | frühere schwächere Unterseite; keine passende Oberseite gefunden | Oberseite 65, schwächer; keine exakte 64 gefunden |
| R(14)=69, \|K\|≥3 | 5m-Oberseite schwächer; kein exakter Rang 69 gefunden | frühere schwächere Unterseite; kein exakter 69 gefunden | frühere schwächere Unterseite; kein exakter 69 gefunden | Oberseite 70, schwächer |
| R(15)=74, \|K\|≥3 | 5m-Oberseite schwächer; kein exakter Rang 74 gefunden | frühere schwächere Unterseite; kein exakter 74 gefunden | frühere schwächere Unterseite; kein exakter 74 gefunden | Oberseite 75, schwächer |
| R(16)=79, alle Körper | 5m-Oberseite schwächer; kein exakter Rang 79 gefunden | frühere schwächere Unterseite; kein exakter 79 gefunden | frühere schwächere Unterseite; kein exakter 79 gefunden | Oberseite 80, schwächer |
| 83≤R(17)≤84 (Oberseite char 2) | 5m-Oberseite schwächer; exakter LP-Einzelwert nicht zugänglich | frühere Untergrenze; keine 84er-Oberseite gefunden | frühere Untergrenze; keine 84er-Oberseite gefunden | Oberseite 85, schwächer |
| R≤5m−floor(m/13), \|K\|≥3 | nur 5m, schwächer bei den relevanten Breiten; gilt dort über mehr Körpern | unabhängig von Obergrenze, Untergrenzenarbeit | unabhängig von Obergrenze, Untergrenzenarbeit | 5m im geprüften Bereich, schwächer ab m=13 |
| R(18)≤89, F₂ | 5m, schwächer | unabhängig von Obergrenze | unabhängig von Obergrenze | 90, schwächer |
| R(25)≤123, K≠F₂ | 5m, schwächer | unabhängig von Obergrenze | unabhängig von Obergrenze | 125, schwächer |

Die Matrix gibt keine berechneten Einzelwerte der unteren Formeln für m=13–25 wieder. Ein genauer Vergleich aller integergerundeten Untergrenzen bei jeder Breite war nicht Gegenstand dieses reinen Literaturauftrags; die Charakterisierungen „schwächer asymptotisch“ sind nicht als punktweise strikte Ungleichung bei jeder Breite zu lesen. Für die Eriksson-LP-Einzeltabellen wäre ohne Volltext eine feinere Rangvergleichsmatrix spekulativ.

## 6. Konsequenz für die Einreichung und Abbruch

1. Eriksson ausdrücklich als Weiterverwendung und Ausarbeitung des früheren Justus42-Moving-Frame-Systems zitieren, mit Version und Commit. Es ist eine belegte externe Rezeption. Die Thm. 3.1–3.3 und 4.1 sind eigenständig berichtete externe Zusätze; nicht als bloße Wiederholung von Claim A/B abtun. Ihre Korrektheit ist hier nicht beurteilt.
2. Yang und Tsyganov et al. bereits im Entwurf als frühere Untergrenzenquellen belassen; vor einer detaillierten Prioritätsbehauptung die Originalvolltexte beschaffen. Yang v3, nicht nur den ersten Titel-/Versionsstand, zitieren.
3. MMC neben Sedoglavic als jüngeren, konkret abgefragten Katalog zitieren. Insbesondere sind die Werte 65,70,75,80,85,90,125 direkt in [M2] belegt. Die getrennte kommutative Komplexität ausdrücklich ausschließen.
4. Kein Beleg für eine frühere exakte bilineare Unter-5m-Konstruktion in den ausgelesenen MMC-Daten m=9,…,32 oder den zugänglichen Ausschnitten von [E], [Y], [T]. Kein Beleg für eine externe Steigung ≥558/115 in char 2 oder ≥1626/335 in char ≠2 in diesen Ausschnitten. Die Aussage 63/13 erscheint dagegen ausdrücklich in AIRR als übernommen. Keine globale Neuheitsbehauptung.

**Abbruchregel angewandt:** Nach den vier beauftragten Quellen und der gezielten Prüfung der unmittelbar dazugehörenden Katalogdateien Schluss. Die nicht zugänglichen Volltexte wurden nicht ersetzt durch eine angebliche vollständige Lektüre. Keine Beweisbewertung, kein numerischer Test von Algorithmen, keine Repo-Änderung, kein Push, kein PR.
