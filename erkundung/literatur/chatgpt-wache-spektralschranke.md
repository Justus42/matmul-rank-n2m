Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturwache: Untergrenzen für ⟨n,2,m⟩ über endlichen Körpern

**Stichtag und Abrufdatum:** 14. Dezember 2026. Nur Literaturrecherche und Vergleich publizierter Aussagen; keine eigenen Rangbeweise, keine Kontaktaufnahme, keine Repo-Änderung. Neun Arbeiten berücksichtigt (drei davon nur über bibliographische bzw. sekundäre Angaben); danach Abbruch.

## Ergebnis vorweg

**übernommen (Quelle [1]):** Für jeden Körper K und m ≥ n ≥ 4 gilt nach Yang (arXiv:2609.14393v3, Satz 2)

$$R_K(\langle n,2,m\rangle)\ge (n+2)m+n-3.$$

**hergeleitet (Literaturvergleich):** Unter den untersuchten Quellen ist dies die stärkste identifizierte allgemeine, direkt einschlägige Familienuntergrenze. Keine der untersuchten Arbeiten liefert nachweislich für festes n ≥ 4 und festes q eine asymptotische Steigung strikt größer als n+2 für ⟨n,2,m⟩. Insbesondere wurde weder die vorgelegte Spektralschranke noch eine sie asymptotisch erreichende oder übertreffende Untergrenze gefunden. Das ist ein negativer Recherchebefund, kein Neuheitsbeweis.

**offen:** Die wichtigste historische Restunsicherheit betrifft Ja’Ja’–Takche (1985), deren Originalvolltext nicht zugänglich war. Besonders wichtig als methodischer Vorläufer ist Shpilka (2003), dessen veröffentlichte q⁻³-Korrektur jedoch quadratische Matrixmultiplikation betrifft. Die vorgelegte Spektralschranke selbst wurde nicht auf ihre Richtigkeit geprüft.

## 1. Bekannte Untergrenzen und ihre Reichweite

Notation: R bezeichnet exakten Tensorrang, nicht Border Rank. Alle Permutationen der drei Formatparameter bezeichnen dasselbe Rangproblem. Wegen dieser Symmetrie und zum Vergleich mit Yang wird m ≥ n ≥ 4 zugrunde gelegt. Der asymptotische Vergleich lässt m bei festem n und festem q gegen unendlich gehen.

### 1.1 Direkt einschlägige allgemeine Schranken

**übernommen (Quelle [1], [2]):** Bläser (1999) gibt die allgemeine Untergrenze

$$R_K(\langle a,b,c\rangle)\ge ab+bc+a-b+c-3\qquad(2\le a\le c).$$

Die Formel und der Einsatz über beliebigen Körpern werden in Yangs Einleitung wiedergegeben (Bläser wird bei Wang für algebraisch abgeschlossene Körper angegeben; eine solche Ranguntergrenze gilt auch über dem Grundkörper). Der Originalartikel war nicht vollständig zugänglich; die genaue Aussage wird hier nach Yang zitiert. Für die Orientierung (a,b,c)=(2,n,m) lautet sie

$$R_K(\langle n,2,m\rangle)\ge nm+n+m-1.$$

**hergeleitet:** Bei festem n ist ihre Steigung n+1. Sie liegt für m ≥ n ≥ 4 strikt unter Yangs Satz 2 (Differenz m−2). Keine positive Korrektur oberhalb n+2.

**übernommen (Quelle [1]):** Yangs Satz 2, Version 3 vom 12.10.2026, liefert (n+2)m+n−3 über beliebigen Körpern. Insbesondere gilt dies für F₂ und sämtliche F_q. Beispiele: R(⟨4,2,4⟩) ≥ 25, R(⟨4,2,5⟩) ≥ 31. Die Version 3 ist für den Vergleich maßgeblich; ältere Fassungen enthielten schwächere Aussagen.

### 1.2 Endliche Körper, Codes und quadratische Formate

**übernommen (Quelle [3]):** Bshouty (1989), Satz 1, beweist für quadratische Algorithmen über F₂ bei quadratischer Matrixmultiplikation der Größe s

$$R_{\mathbb F_2}(\langle s,s,s\rangle)\ge \tfrac52s^2-\tfrac12s\log_2 s-O(s).$$

Dies gilt erst recht für bilineare Algorithmen. Wichtig: Die Arbeit behandelt auch rechteckige Formate ausdrücklich, in Lemma 6 und Satz 2. In der dortigen Notation (a,b,c), für b ≥ a ≥ c, enthält Satz 2 im Zweig cb ≥ 2^{c−1} die Untergrenze

$$ab+cb-\frac{cb}{2^{c-1}}.$$

Die Codeabschätzungen benutzen die binäre Griesmer-Schranke. Der Online-Volltext ist eine typographisch beschädigte Extraktion; die Bruchnotation ist anhand des Kontexts (Lemma 2 und Lemma 6) gelesen, nicht anhand eines sauber gesetzten Original-PDFs.

**hergeleitet (Einsetzen, kein neuer Rangbeweis):** Für (a,b,c)=(n,m,2) ergibt der genannte Zweig (n+1)m. Die andere asymptotische Fallunterscheidung log b=o(c) ist bei c=2 und m→∞ nicht erfüllt. Auch die übrigen zulässigen Permutationen in Satz 2 liefern keine Steigung oberhalb n+2: bei großem äußeren Parameter ist der wachsende Beitrag höchstens nm, bei großem mittleren Parameter bleibt die kleinere äußere Dimension 2. Bshoutys rechteckige Resultate sind somit nicht als Vorwegnahme einer positiven Steigungskorrektur identifiziert.

**übernommen (Quelle [4]):** Shpilka (FOCS 2001 / SIAM J. Comput. 2003; arXiv:cs/0201001) zeigt für zwei s×s-Matrizen über F₂

$$R_{\mathbb F_2}(\langle s,s,s\rangle)\ge 3s^2-O(s^{5/3}),$$

und in Satz 4 des Preprints für GF(p) die bilineare Schranke

$$R_{\mathbb F_p}(\langle s,s,s\rangle)\ge \left(\frac52+\frac{3}{2(p^3-1)}\right)s^2-O(s^{7/4}).$$

Die Zeitschriftenzusammenfassung verwendet allgemeines q statt p und o(s²). Das q⁻³-Glied ist der auffälligste methodische Berührungspunkt: §5, Lemmata 9–13, kombinieren verschwindende Linearformen auf drei Matrizen mit einem invertierbaren Kommutator. Lemma 7 im binären Teil verbindet das Hamminggewicht des Codes mit dem Matrixrang.

**hergeleitet (Reichweitenabgleich):** Shpilkas Satz 4 setzt quadratische Matrizen und eine gemeinsame Matrixgröße s voraus. Er gibt keinen Satz für festes n und wachsende dritte Dimension bei mittlerer Dimension 2. Der gemeinsame q⁻³-Maßstab allein ist keine Übereinstimmung der Resultate. Eine Übertragung seines Arguments wäre neue mathematische Arbeit und wurde hier nicht vorgenommen.

**übernommen (Quelle [5], sekundär nach [6], §1.1, und [9], Einleitung):** Ja’Ja’ und Takche (1985) wird über F₂ die Schranke

$$R_{\mathbb F_2}(\langle 3,2,m\rangle)\ge\left\lceil105m/23\right\rceil$$

zugeschrieben. Wang nennt außerdem R_F₂(⟨3,3,m⟩) ≥ ⌈91m/16⌉ sowie eine quadratische Familienuntergrenze. Die Originalarbeit konnte über DOI nicht abgerufen werden.

**offen:** Die genannten Familien haben nicht das geforderte Format n ≥ 4 mit einem Faktor 2. Ob der Originaltext darüber hinaus eine allgemeinere, einschlägige parametrisierte Schranke enthält, ist nicht abschließend geprüft. Dies ist der wichtigste verbleibende historische Prioritätsvorbehalt. Eine künstliche Addition von Ranguntergrenzen für Teilblöcke wird nicht verwendet.

**übernommen (Quelle [7], auch [6], §1.2):** Kaminski–Bshouty, *Multiplicative complexity of polynomial multiplication over finite fields* (1989), betrifft Polynommultiplikation und deren endliche-Körper-Effekte. Der in Wang wiedergegebene Satz für zwei Polynome der Länge N, q/2 < N−1 ≤ q+1, lautet R_Fq(P_N)=3N−2−⌊q/2⌋. Kein direkt einschlägiger Matrixmultiplikationssatz wurde dort identifiziert; der Artikel wurde über Metadaten und die Sekundärdarstellung eingeordnet.

### 1.3 Weitere rechteckige und aktuelle Ergebnisse

**übernommen (Quelle [8]):** Landsberg, arXiv:1206.1530v2, Satz 1.1, beweist für 1 ≤ p ≤ s−1

$$R_{\mathbb C}(\langle s,s,t\rangle)\ge \frac{2p+1}{p+1}st+s^2-\left(1+2p\binom{2p}{p-1}\right)s.$$

Zwei Formatparameter sind gleich; der Grundkörper ist C. Dies liefert weder die gesuchte allgemeine Familie noch eine veröffentlichte Übertragung auf endliche Körper. Auch eine Beschränkung auf s=2 ergibt nur eine Aussage für ⟨2,2,t⟩.

**übernommen (Quelle [6]):** Wang, arXiv:2603.07280v11 (29.08.2026), Satz 1, zertifiziert über F₂ die unteren Grenzen 20, 25 und 29 für die Formate ⟨3,3,3⟩, ⟨3,3,4⟩ und ⟨3,4,4⟩. Tabelle 3 enthält als dünne Formate nur ⟨2,2,2⟩, ⟨2,2,3⟩, ⟨2,2,4⟩, ⟨2,3,3⟩ und ⟨2,3,4⟩ mit den unteren Grenzen 7, 11, 14, 15, 19. Die Methode ist allgemein, aber die konkret ausgewiesenen Zertifikate liefern keine gesuchte Familie n ≥ 4. Die August-Tabelle ist vor Yang v3 erschienen; ihre 19 für ⟨2,3,4⟩ ist inzwischen durch Yangs 20 überholt.

**übernommen (Quelle [9]):** Tsyganov–Parkina–Samsonov–Rakhuba, arXiv:2609.22054, Satz 1, beweisen für jeden Körper K und m ≥ 1

$$R_K(\langle 3,2,m\rangle)>24m/5.$$

Die Arbeit zitiert Yangs frühere allgemeine (n+2)m-Schranke, verbessert aber nur n=3. Keine Aussage zu einer verbesserten asymptotischen Steigung für n≥4.

## 2. Vergleich mit der vorgelegten Spektralschranke

**übernommen (Auftragsvorgabe; kein Literaturbeleg und kein verifizierter Beweis):**

$$S_{n,q}(m)=(n+2+\varepsilon_{n,q})m,$$

$$\varepsilon_{n,q}=\begin{cases}\dfrac{2}{18q^3+19}&n=4,\\[3pt]\dfrac{n-3}{(n-1)q^3}&n\ge5.\end{cases}$$

**hergeleitet (reiner Zahlenvergleich):** Yangs rechte Seite Y_n(m)=(n+2)m+n−3 erfüllt

$$S_{n,q}(m)-Y_n(m)=\varepsilon_{n,q}m-(n-3).$$

Daraus folgen die exakten reellen Schnittpunkte:

| n | Schnittpunkt m* | Erster ganzzahliger m mit ⌈S⌉ > Y |
|---|---:|---:|
| 4 | (18q³+19)/2 | 9q³+10 |
| ≥5 | (n−1)q³ | (n−1)q³+1 |

Für m < m* ist Yangs reelle rechte Seite stärker; bei m=m* gleich; für m>m* ist die Spektralschranke stärker. Wegen Ganzzahligkeit des Rangs kann die aufgerundete Spektralschranke bereits vor dem Schnittpunkt gleich stark sein. Die Tabelle gibt den ersten **strikten** Gewinn an.

| n | ε über F₂ | Erster strikter Gewinn gegenüber Yang |
|---:|---:|---:|
| 4 | 2/163 ≈ 0,012270 | m=82 |
| 5 | 1/16 = 0,0625 | m=33 |
| 6 | 3/40 = 0,075 | m=41 |
| 7 | 1/12 ≈ 0,083333 | m=49 |
| 8 | 5/56 ≈ 0,089286 | m=57 |
| 10 | 7/72 ≈ 0,097222 | m=73 |

**hergeleitet:** Für jedes feste n≥4 und q≥2 ist ε positiv. Daher übertrifft S die Steigung aller in dieser Wache unmittelbar einschlägigen expliziten Familienuntergrenzen. Yang kann dennoch im endlichen Bereich stärker sein. Falls beide Sätze gelten, ist die geeignete Vergleichsuntergrenze max{Y_n(m),⌈S_{n,q}(m)⌉}. Diese Rechnung setzt voraus, dass die vorgelegte Formel im betreffenden m-Bereich tatsächlich bewiesen wird.

**offen (Priorität und Geltungsbereich):** Keine der geprüften Quellen erreicht oder übertrifft die vorgelegte Steigung für festes n≥4 über F₂ bzw. F_q. Das rechtfertigt als vorsichtige Formulierung lediglich „In der bis 14.12.2026 geprüften Literatur fanden wir keine explizite positive asymptotische Steigungsverbesserung für diese Familie.“ Nicht gerechtfertigt sind „erste Schranke überhaupt“, ein Ausschluss aller impliziten Folgerungen historischer allgemeiner Lemmata oder eine Aussage über sämtliche nicht indexierten Arbeiten. Der nicht zugängliche Originaltext [5] ist der konkreteste offene Punkt. Keine Gegenlese der Spektralkette und kein Statuswechsel.

## Quellen (neun Arbeiten; alle Abrufe bzw. Abrufversuche 14.12.2026)

[1] Jason Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393v3, 12.10.2026. Volltext, Einleitung und Satz 2: https://arxiv.org/html/2609.14393v3

[2] Markus Bläser, *Lower bounds for the multiplicative complexity of matrix multiplication*, Computational Complexity 8 (1999), 203–226. DOI https://doi.org/10.1007/S000370050028 ; bibliographischer Nachweis https://dblp.org/rec/journals/cc/Blaser99 ; genaue Aussage sekundär nach [1] und [6].

[3] Nader H. Bshouty, *A Lower Bound for Matrix Multiplication*, SIAM J. Comput. 18 (1989), 759–765. https://doi.org/10.1137/0218052 ; vom Autor bereitgestellter extrahierter Volltext, Satz 1, Lemma 6 und Satz 2: https://www.researchgate.net/publication/2769212_A_Lower_Bound_for_Matrix_Multiplication

[4] Amir Shpilka, *Lower Bounds for Matrix Product*, SIAM J. Comput. 32 (2003), DOI https://doi.org/10.1137/S0097539702405954 ; Preprint https://arxiv.org/pdf/cs/0201001 (Satz 4, §5, insbesondere Lemmata 9–13; PDF visuell kontrolliert).

[5] Joseph Ja’Ja’, Jean Takche, *Improved lower bounds for some matrix multiplication problems*, Information Processing Letters 21 (1985), 123–127. https://doi.org/10.1016/0020-0190(85)90016-X (Abruf fehlgeschlagen; sekundär [6], [9]).

[6] Chengu Wang, *Automated Lower Bounds for Bilinear Complexity over Finite Fields*, arXiv:2603.07280v11, 29.08.2026. https://arxiv.org/html/2603.07280v11 (§1.1–1.3, Satz 1, Anhang A/Tabelle 3).

[7] Michael Kaminski, Nader H. Bshouty, *Multiplicative complexity of polynomial multiplication over finite fields*, J. ACM 36 (1989), 150–170. Bibliographie und Satz sekundär nach [6], §1.2 und Referenz 23.

[8] J. M. Landsberg, *New lower bounds for the rank of matrix multiplication*, arXiv:1206.1530v2, 29.10.2013. https://arxiv.org/pdf/1206.1530 (Satz 1.1; Grundkörper auf S. 2; PDF visuell kontrolliert).

[9] Askar Tsyganov, Uliana Parkina, Sergey Samsonov, Maxim Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054. https://arxiv.org/html/2609.22054 (Einleitung und Satz 1).

**Abbruch:** Neun Arbeiten inhaltlich bzw. bibliographisch berücksichtigt. Keine weiteren Beweisversuche oder Kontaktaufnahme.
