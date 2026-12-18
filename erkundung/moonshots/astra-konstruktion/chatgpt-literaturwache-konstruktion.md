Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturwache: Konstruktion zur asymptotischen Rangschranke (n+p)m + o(m)

**Autor:** OpenAI ChatGPT (genaue Modellversion nicht verifiziert).  
**Datum:** 18. Dezember 2026  
**Repo:** Justus42/matmul-rank-n2m, main, Stand `f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59` (nur gelesen).

| Frage | Befund | Quelle | Lesetiefe |
|---|---|---|---|
| 1. Produktregelkonstruktion / exakter Rang mit Steigung n+p | Kein unmittelbarer Literaturtreffer für die konkrete Konstruktion oder die allgemeine Schranke über unendlichen Körpern. Nahe Methoden sind polynomiale Interpolation, gemeinsame-Tensorbein-Separation und approximative bilineare Algorithmen; keine identifizierte Quelle liefert damit genau diese Aussage. Die Konstruktion selbst trägt. | Astra; Bläser, BCS, Huang–Pan; OpenAI und Lü (2026) | Repo-Original; Survey-Original in einschlägigen Abschnitten; neuere Arbeiten abschnittsweise; BCS nur Inhaltsverzeichnis |
| 2. Grenzrang und sublinearer Übergang | Für einzelne Formate bekannt; kein allgemeiner charakteristikfreier O(1)-Satz in der Wache gefunden. In positiver Charakteristik lässt sich ein solcher Grenzrang-Satz direkt aus einem abgeschnittenen Polynomalgebra-Modell herleiten (eigene Rechnung, kein Literaturfund). Generische Umwandlung von Grenzrang in Rang mit additiv o(m) ist **falsch**, bereits für (2,2). | Bini et al. (1979); Conner–Harper–Landsberg, Thm. 1.3; Shitov (2026); Bläser §6–7 | Originale einschlägige Stellen gelesen; Bini (1980) nur Abstract, Survey-Behandlung gelesen |
| 3. Exakter Grenzwert außerhalb (1,p), (2,2) | Keine bereits veröffentlichte allgemeine Gleichheit für ein weiteres festes Paar identifiziert. Mit der Astra-Obergrenze folgt jedoch L=n+p für min(n,p)≥2, max(n,p)≥4 schon aus Yang und elementarer Rangsubstitution. Für (3,3) zusätzlich aus der B-044-Untergrenze (bzw. Stapletons öffentlich behaupteter Untergrenze). (2,3) bleibt davon unberührt. | Yang (2026); Shitov (2026); Stapleton (2026); Repo B-044 | Yang v1 Satzstelle, v3 Abstract; Shitov Satzstelle; Stapleton Autorenseite, nicht Vollbeweis; Repo-Status, B-044 nicht in main |
| 4. Konsistenz | Ja. (3,2) und (2,2) haben bessere bekannte Obergrenzen als n+p; endliche Untergrenzen (n+p)m+c widersprechen wegen des wachsenden Fehlerterms nicht. Kein Konflikt mit geprüften Katalogbeispielen. | Hopcroft–Kerr, Yang, Tsyganov et al., Shitov, Lacelle, FMM Lille, Repo Pappus | Satzstellen, Abstracts und konkrete Katalogeinträge, Körperbedingungen einzeln ausgewiesen |

## 0. Auftrag, Abgrenzung und zitierter Stand

Die angegebene Datei `erkundung/moonshots/astra-konstruktion/auftrag-chatgpt-literaturwache-konstruktion.md` war auf dem abgefragten main-Stand nicht vorhanden (404 bei main und beim festgehaltenen SHA; auch im rekursiven Baum fehlend). Deshalb sind die vier im Chat vollständig angegebenen Fragen der maßgebliche Auftrag. Es wurde nichts im Repo geändert.

Gelesene Primärdateien des Repos:

- [Astra, astra-steigung-n2m.md, §§1–2, gepinnter Stand](https://github.com/Justus42/matmul-rank-n2m/blob/f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59/erkundung/moonshots/openrouter/astra-steigung-n2m.md) (Blob `b6f17ae2eb6279124926da6d202f03b4f925545b`).
- [Begleitchat-Prüfung, gepinnter Stand](https://github.com/Justus42/matmul-rank-n2m/blob/f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59/erkundung/moonshots/astra-konstruktion/begleitchat-pruefung.md) (Blob `a09eb548f0938900d490453ee557335281ac663a`).
- [STATUS.md](https://github.com/Justus42/matmul-rank-n2m/blob/f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59/STATUS.md), [lit/QUELLEN.md](https://github.com/Justus42/matmul-rank-n2m/blob/f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59/lit/QUELLEN.md), [Pappus-Eintragstext, insbesondere Grenzwert](https://github.com/Justus42/matmul-rank-n2m/blob/f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59/erkundung/stufe16/eintragstext-pappus.md).

**Statusdisziplin:** B-044 wird im STATUS auf Zweig stufe17 (de32433) gemeldet, nicht als Bestandteil des gepinnten main. Ich habe den Status gelesen, aber weder diesen Zweig formal nachgebaut noch Lean erneut ausgeführt. Die Testrechnungen im Begleitchat habe ich gelesen, nicht wiederholt. Aussagen anderer Autoren und des Repos werden als solche kenntlich gemacht; kein neuer Repo-Status.

Notation: R_K(n,p,m) ist der exakte bilineare Tensorrang der Multiplikation einer n×p- mit einer p×m-Matrix. BR bezeichnet den geometrischen Grenzrang (über algebraischem Abschluss, wenn der Grundkörper nicht algebraisch abgeschlossen ist; im ausdrücklich reellen Beispiel genügt eine reelle Degeneration). L_K(n,p)=lim_{m→∞} R_K(n,p,m)/m. Es geht um zwei festgehaltene Dimensionen und eine wachsende Dimension, nicht um den rechteckigen Matrixmultiplikationsexponenten mit mehreren wachsenden Dimensionen.

Recherche: Suchkombinationen zu matrix multiplication, tensor/bilinear rank, fixed dimensions, long rectangular matrices, amortized rank, common left factor, asymptotic rank per column, Leibniz/product rule, partial derivative, commutator, homogeneous polynomial multiplication, evaluation/interpolation, border rank, direct sums/shared leg; Autoren- und Titelabfragen zu Hopcroft–Kerr, Strassen, Schönhage, Bini, Pan, Bläser, Bürgisser–Clausen–Shokrollahi; außerdem gezielte Abfragen neuer arXiv-Arbeiten und Kataloge. Nachstehend werden die tatsächlich erreichbaren Textstellen und die Zugriffslücken getrennt. **Ein Nichtfund ist ausdrücklich kein Neuheitsnachweis.**

## 1. Welche Aussage muss die Literatur tatsächlich enthalten?

### 1.1 Eigenständige Kurzprüfung der Astra-Aussage

Sei s=np, P_d der Raum homogener Polynome vom Grad d in den s unabhängigen Variablen X_ij, N_d=binom(d+s−1,s−1). Identifiziere die p Zeilen von B mit beliebigen f_j∈P_d. Setze die gemeinsame Linearform und die zeilenweise Ableitungsabbildung

    a = Σ_(i,j) A_ij X_ij,
    D_i(f_1,…,f_p) = Σ_j ∂_(ij) f_j.

Berechne für jedes j das Produkt af_j (p Multiplikationen P_1×P_d→P_(d+1)), danach für jedes i das Produkt a D_i(f_1,…,f_p) (n Multiplikationen P_1×P_(d−1)→P_d). Dann

    Σ_j ∂_(ij)(af_j) − a Σ_j ∂_(ij)f_j = Σ_j A_ij f_j.

Über einem unendlichen K hat die Multiplikationsabbildung P_1×P_e→P_(e+1) Rang höchstens N_(e+1): wähle N_(e+1) Punkte, deren Auswertungsfunktionale auf P_(e+1) eine Basis bilden. Die Existenz folgt daraus, dass ein Polynom, das auf ganz K^s verschwindet, null ist. Punktweise Produkte und lineare Interpolation genügen.

Alle Rechenoperationen außer den skalaren Auswertungsprodukten sind lineare Abbildungen mit konstanten Koeffizienten. Somit genau die angekündigte obere Schranke

    R_K(n,p,N_d) ≤ p N_(d+1) + n N_d.

Für d=0 versteht man die Ableitung als null (und kann direkt die gewöhnliche Multiplikation benutzen). Die Produktregel gilt in jeder Charakteristik; die Interpolation benutzt Invertierbarkeit einer festen Auswertungsmatrix, keine Division durch d oder durch Eingabedaten. Es ist **exakter** Rang, keine Degeneration.

Für s≥2 gilt

    N_(d+1)/N_d = (d+s)/(d+1) = 1 + (s−1)/(d+1).

Wähle zu m den kleinsten Grad d mit N_d≥m und ergänze B um Nullspalten. Dann ist N_d−m=O(d^(s−2)); ferner N_d=Θ(d^(s−1)). Also

    R_K(n,p,m) ≤ (n+p)m + O_(n,p)(m^(1−1/(np−1))).

Bei np=2 ist der Fehler O(1); bei np=1 ist die Frage trivial. Rangsubadditivität in m (Spaltenblockzerlegung, gemeinsame linke Matrix) liefert per Fekete L_K(n,p)=inf_m R_K(n,p,m)/m. Damit L_K≤n+p. Auch ohne quantitative Auffüllung reicht die Folge N_d und Subadditivität.

**Körper:** Jeder unendliche Körper, einschließlich unendlicher Körper positiver Charakteristik. Auf einem festen endlichen Körper ist die beliebig große Auswertungsbasis nicht automatisch verfügbar. Die genügend große Bedingung |K|>d+1 funktioniert über endlichen Körpern für den einzelnen Grad; das liefert noch keinen Grenzwertsatz bei festem |K|.

### 1.2 Literaturbefund: kein identifizierter direkter Vorläufer

Die entscheidenden Erkennungsmerkmale eines echten Vorläufers wären (i) die allgemeine gemeinsame Linearform in np Variablen und die Ableitungsdifferenz, (ii) ein Rangmodell, nicht allgemeine multiplikative Komplexität mit gemischten Operanden, (iii) linearer Leitkoeffizient n+p bei zwei beliebigen festen n,p, (iv) exakter Rang über unendlichen Körpern. Eine Quelle, die diese Merkmale oder auch nur die allgemeine Rangschranke als Satz eindeutig enthält, wurde nicht gefunden.

Die bekannten Verfahren sind durchaus nah: Polynomprodukte sind mit Auswertung/Interpolation bilinear billig; Degenerationen und polynomiale Substitution sind Standard; gemeinsame Faktoren kann man über zusätzliche Tensorbeine trennen oder zusammenfügen. Neuheitsrelevant wäre daher nicht die Produktregel oder Interpolation einzeln, sondern die spezifische Kombination zum exakten Rang und der feste Leitkoeffizient.

## 2. Literatur zu Frage 1

Lesetiefe: „Original“ bedeutet die angegebenen Stellen im Originaltext, nicht notwendig den vollständigen Beweis oder die gesamte Arbeit. „Abstract“, „Snippet“ bzw. „TOC“ sind bewusst schwächere Belege.

| Fundstelle / Link | Genaue Stelle und Aussage / Relevanz | Körper | Lesetiefe |
|---|---|---|---|
| M. Bläser, [Fast Matrix Multiplication, Theory of Computing Graduate Surveys 5 (2013)](https://theoryofcomputing.org/articles/gs005/gs005.pdf) | §4.2 (Def. 4.4, bilineare Komplexität), §5.2, §6 (approximate algorithms; Lemma 6.4, Remark 6.5), §7 (asymptotic sum inequality, Lemma 7.1). Trennt gewöhnlichen Rang, approximate rank und exponentielle Anwendungen; keine hier identifizierte Produktregel-Konstruktion für n+p. | Allgemeiner Grundkörper; bei Interpolation die jeweilige Größenbedingung; Rem. 6.5 insbesondere unendlich | Original, genannte Abschnitte |
| P. Bürgisser, M. Clausen, M. A. Shokrollahi, [Algebraic Complexity Theory (1997)](https://doi.org/10.1007/978-3-662-03338-8) | Kapitel über efficient polynomial arithmetic (S. 27–59), Differential methods (S. 161–168), bilineare Komplexität (S. 351–374) und asymptotische Matrixmultiplikation (S. 375–423). Dies ist eine wichtige offene Nachlesestelle; aus dem Inhaltsverzeichnis lässt sich weder ein Treffer noch das Fehlen eines Treffers folgern. | Nicht für einen konkreten unbekannten Satz feststellbar | Verlag, Inhaltsverzeichnis/Preview; **kein Volltext** |
| X. Huang, V. Y. Pan, [Fast Rectangular Matrix Multiplication and Applications (1998)](https://people.csail.mit.edu/virgi/6.890/papers/huangpan.pdf), [DOI](https://doi.org/10.1006/jcom.1998.0476) | §2.1, Gleichungen (2.1)–(2.6), S. 261 im erschlossenen PDF-Auszug. Ränge und Exponenten rechteckiger Multiplikation, u.a. mit zwei oder drei wachsenden Dimensionen; andere asymptotische Fragestellung. | Abhängig vom jeweiligen Algorithmus; kein allgemeiner Körperbefund für Astra ableitbar | Original-PDF-Ausschnitt, Verlagsabstract; nicht Vollbeweis |
| R. W. Brockett, D. Dobkin, [On the Number of Multiplications Required for Matrix Multiplication](https://doi.org/10.1137/0205041) | Verlagsabstract: u.a. Multiplikation n×p mit p×n bei relativ kleinem p; hier wachsen beide äußeren Dimensionen, nicht eine einzige. Älteres einschlägiges Umfeld, kein eindeutiger n+p-Satz aus dem Abstract. | Modell- und Körperannahmen (u.a. Division durch 2) nicht vollständig geprüft | Abstract |
| J. Laderman, V. Y. Pan, X.-H. Sha, [On practical algorithms for accelerated matrix multiplication (1992)](https://www.sciencedirect.com/science/article/pii/002437959290393O); J.-G. Dumas, V. Y. Pan, [Fast Matrix Multiplication and Symbolic Computation (2016)](https://arxiv.org/abs/1612.05766) | Pan-Verlagsseite bzw. Survey-Zusammenfassung: trilineare Aggregation, polynomial-algebraische Verfahren, Exponenten und Anwendungen. Kein nachgewiesener fester Leitkoeffizient in dieser Wache. | Laderman–Pan–Sha: endliche Körper/Ringe sowie Vergleich mit C, R, Q; kein Astra-spezifischer Satz geprüft | Abstract bzw. Abstract/Suchauszüge; keine vollständige Pan-Werkschau |
| V. Strassen, [Relative bilinear complexity and matrix multiplication (1987)](https://doi.org/10.1515/crll.1987.375-376.406), [The asymptotic spectrum of tensors (1988)](https://doi.org/10.1515/crll.1988.384.102) | Fundament der relativen/asymptotischen Komplexität; kein unmittelbarer Fund zur Fragestellung. Tensorpotenzen und Präordnungen sind nicht dasselbe wie die Folge n,p,m bei festem n,p. | Kein konkret einschlägiger Satz im Original verifiziert | Bibliographisch; Original nicht zugänglich; Survey-Kontext gelesen |
| OpenAI, [Matrix Multiplication in Nine Fourths (2.10.2026), Preprint-Quellordner](https://github.com/openai/math/tree/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026) | §3, Prop. 3.1: gemeinsame Tensorbeine trennen mittels Degeneration; §4, Gl. (4.1)–(4.2): Rangschranke a+b−1 für homogene binäre Polynomprodukte durch Auswertung. Besonders nahes methodisches Motiv; nicht die Ableitungsdifferenz und nicht die konkrete n+p-Aussage. | In den betrachteten Stellen u.a. Existenz benötigter Einheitswurzeln; insbesondere komplexe Zahlen | Original-PDF-Suchauszüge an den genannten Stellen; nicht vollständiger Beweis |
| Lü, [arXiv:2610.18914](https://arxiv.org/abs/2610.18914) | Einleitung, Prop. 2.1: Separation über polynomiale Interpolation/lokale Substitution, mit M+n−1 Quellkopien für eine direkte Summe von Zielblöcken. Eng verwandt mit der Separation gemeinsamer Tensorbeine, aber andere Abbildung und Degenerationsrichtung. | Algebraischer Abschluss / hinreichend viele Auswertungspunkte; kein mit Astra identischer Satz | Originaltext, Einleitung und Proposition |
| Uznański, [arXiv:2610.10494](https://arxiv.org/abs/2610.10494) | v1, Thm. 1.1 und §§2,5: rechteckige Exponenten, insbesondere Aussagen vom Typ ω(1,k,1)≤2. Zwei Dimensionen wachsen; nicht R(n,p,m) mit zwei konstanten Dimensionen. | Die im Satz verwendete algebraische Umgebung; kein allgemeiner Astra-Körpersatz daraus | v1 Original, einschlägige Stellen; spätere Fassung nur Abstract |
| Solomonik–Bläser, [arXiv:2610.26563](https://arxiv.org/abs/2610.26563) | v1 Abstract und Thm. 2 im Suchauszug: amortisierte Schranken für unabhängige Matrixmultiplikationen, z.B. direkte Summen quadratischer Formate. Unabhängige linke Faktoren ≠ gemeinsame linke Matrix. | Komplexe Zahlen in der erschlossenen Stelle | Abstract und Original-Snippet, nicht Beweis |

**Prioritätshinweis:** Die aussichtsreichsten noch nicht vollständig erschlossenen Altquellen sind die entsprechenden BCS-Kapitel sowie ältere Arbeiten zur bilinearen Komplexität von Mengen linearer/bilinearer Formen. Eine Suche nach „asymptotic matrix multiplication“ allein ist wegen des andersartigen Exponentenbegriffs zu unspezifisch.

## 3. Frage 2: Grenzrang-Schranke und Übergang zum exakten Rang

### 3.1 Was tatsächlich bekannt ist

| Fundstelle / Link | Genaue Stelle und Befund | Körper | Lesetiefe |
|---|---|---|---|
| D. Bini, M. Capovani, F. Romani, G. Lotti, [O(n^2.7799) complexity for n×n approximate matrix multiplication (1979)](https://doi.org/10.1016/0020-0190(79)90113-3), [Original-Reprint](https://www.researchgate.net/publication/265439907_On27799_complexity_for_n_n_approximate_matrix_multiplication) | §§1–2, S. 234–235: approximatives Verfahren für einen partiellen 2×2-Block und vollständige ⟨2,2,3⟩ mit 10 Produkten. Nicht eine exakte 10-Produkte-Konstruktion. | Reelle arithmetische Approximation, somit auch über C | Original-Reprint einschlägige Stellen |
| D. Bini, [Relations between exact and approximate bilinear algorithms. Applications (1980)](https://doi.org/10.1007/BF02575865) | Abstract: exakte/approximative Algorithmen, Grad d und approximative Produktzahl t₀ liefern exakt (1+d)t₀ im dortigen Modell. Kein additiver o(m)-Übergang; vgl. Bläser §6. | Originalabstract allein spezifiziert nicht alle Varianten; Survey klärt unendliche Körper | Abstract, kein eigener Volltextzugriff |
| A. Schönhage, [Partial and Total Matrix Multiplication (1981)](https://doi.org/10.1137/0210032) | Asymptotic sum inequality / τ-theorem: Konsequenzen für Exponenten aus (partiellen und) direkten Summen. Kein linearer Rang-Leitkoeffizient für gemeinsamen linken Faktor. | Verlagsabstract: beliebige Körper für die Exponentenaussage | Abstract; Survey Bläser §7 im Original |
| A. Conner, A. Harper, J. M. Landsberg, [New lower bounds for matrix multiplication and the 3x3 determinant](https://people.tamu.edu/~jml/BapolarI-11-18.pdf) | §1.2, Thm. 1.3–1.4 und Diskussion: BR(2,2,3)=10, BR(2,3,3)=14; Smirnovs BR(2,4,4)≤24. Die weitergehende Form 3m+1 für (2,2,m) wird dort als vermutet beschrieben und nicht als allgemeiner Satz verwendet. | C | Original, Satzstellen |
| A. V. Smirnov, [The bilinear complexity and practical algorithms for matrix multiplication (2013)](https://doi.org/10.1134/S0965542513120129) | Numerische/explizite Rang- und Grenzrangalgorithmen; den konkreten BR(2,4,4)≤24 verwende ich ausschließlich über die zitierte Originalstelle bei Conner–Harper–Landsberg. | Für die genannten Grenzrangwerte C als dortiger Grundkörper | Smirnov: Abstract; konkrete Angabe sekundär belegt |
| J. M. Landsberg, G. Ottaviani, [New Lower Bounds for the Border Rank of Matrix Multiplication (2015)](https://theoryofcomputing.org/articles/v011a011/v011a011.pdf) | Thm. 1.1, Cor. 1.2: für gleich große feste erste Dimensionen d eine Grenzrang-Untergrenze (2d−1)m (spezialisiert). Verträglich mit einer Obergrenze 2dm+o(m). | C im betreffenden geometrischen Modell | Original-Satz-Suchauszug |

Durch Spaltenblockzerlegung folgen daraus über C beispielsweise

    BR(2,2,m) ≤ (10/3)m + O(1),
    BR(2,3,m) ≤ (14/3)m + O(1),
    BR(2,4,m) ≤ 6m + O(1).

Hier kann man den Restblock direkt multiplizieren; die Konstanten hängen nur vom festen Blocktyp ab. Für beliebige n,p in Charakteristik null habe ich keinen allgemeinen Satz BR≤(n+p)m+O(1) aufgespürt. Astra liefert sofort BR≤R≤(n+p)m+o(m), aber das ist nicht notwendigerweise O(1).

### 3.2 Eigenrechnung: positiver-charakteristischer O(1)-Grenzrang (kein Literaturfund)

Diese kurze Folgerung beantwortet einen Teil der Frage 2 konstruktiv; sie wird nicht als externer Literaturtreffer verbucht.

Sei char K=ℓ>0, s=np und

    H=K[X_1,…,X_s]/(X_1^ℓ,…,X_s^ℓ),     M=ℓ^s.

Alle gewöhnlichen partiellen Ableitungen steigen zu Derivationen auf H ab, weil ∂_i X_j^ℓ=0. Identifiziere jede Eingabezeile f_j mit einem beliebigen Element von H. Die Identität aus §1.1 funktioniert unverändert in H:

    Σ_j ∂_(ij)(af_j) − a Σ_j ∂_(ij)f_j = Σ_j A_ij f_j.

Nun hat die Multiplikation der endlichdimensionalen Algebra H Grenzrang höchstens M. Beweis: über K[t] betrachte

    H_t=K[t][X_1,…,X_s]/
        ( ∏_(c∈F_ℓ)(X_i−tc) : i=1,…,s ).

Die Monome mit allen Exponenten <ℓ bilden eine freie Basis von Rang M (Division durch monische univariate Polynome in den einzelnen Variablen). Die Strukturkonstanten der Multiplikation sind Polynome in t. Über K(t) zerfällt H_t durch Auswertung am Gitter (tF_ℓ)^s in M Kopien von K(t), weil die Wurzeln paarweise verschieden sind. Bei t=0 ist H_0=H. Somit ist die Multiplikation auf H eine Spezialisierung von Rang-M-Multiplikationen; im geometrischen Grenzrangmodell folgt BR(μ_H)≤M.

Lineare Ein- und Ausgabemaps in der Produktregelkonstruktion bleiben bei der Degeneration fest. Insbesondere müssen die Ableitungen für t≠0 keine Derivationen von H_t sein; die Identität wird nur bei t=0 gebraucht. Die p+n Multiplikationen in H können daher mit insgesamt höchstens (n+p)M Grenzrang berechnet werden. Folglich

    BR_K(n,p,M) ≤ (n+p)M,
    BR_K(n,p,m) ≤ (n+p)m + O_(n,p,ℓ)(1).

Der zweite Schritt ist wieder Blockzerlegung (gleiche linke Matrix). Der konstante Rest kann durch die Schulmethode behandelt werden. Auch für endliche K gilt diese Aussage im geometrischen Grenzrangmodell nach Grundkörpererweiterung. Sie ist **kein** Satz über exakten Rang auf einem festen endlichen Körper.

Warum nicht unverändert in Charakteristik null? In einem endlichdimensionalen nichttrivialen Raum sind Endomorphismen D und Multiplikation M_X mit [D,M_X]=I unmöglich: die Spur des Kommutators ist null, die der Identität nicht. Die abgeschnittene Algebra ist daher dort keine unmittelbare Lösung. Das ist keine Widerlegung anderer charakteristik-null-Grenzrangansätze.

### 3.3 Der allgemeine additive sublineare Übergang ist falsch

Verwendet wird Shitovs 2026 veröffentlichte Formel (siehe §4):

    R_C(2,2,m) = ceil(7m/2).

Bini/Conner–Harper–Landsberg geben BR_C(2,2,3)=10. Für m=3k:

    BR_C(2,2,3k) ≤ 10k,
    R_C(2,2,3k) = ceil(21k/2) ≥ 10.5k.

Also R−BR≥k/2=m/6. Hier ist der Abstand linear. Das reicht aus, um eine allgemeine Behauptung R≤BR+o(m) für diese Art wachsender Rechtecke zu widerlegen.

Selbst bei unabhängigen Summen ist die Hoffnung nicht allgemein richtig: Der Tensor T_k aus k unabhängigen Kopien von ⟨2,2,3⟩ hat BR(T_k)≤10k. Durch Gleichsetzen sämtlicher linker Matrizen erhält man per linearer Restriktion ⟨2,2,3k⟩. Deshalb R(T_k)≥ceil(21k/2). Auch hier bleibt mindestens k/2 Abstand.

Ein zweites Beispiel, sofern Yangs Untergrenze verwendet wird:

    BR_C(3,2,3k) ≤ 14k,
    R_C(3,2,3k) ≥ (24/5)·3k.

Die Steigungen 14/3 und 24/5 unterscheiden sich um 2/15. Kein Schluss von einer guten Grenzrangsteigung auf dieselbe exakte Rangsteigung ist also zulässig.

**Bini richtig lesen:** Bei einem polynomialen approximativen Algorithmus mit Fehler-/Interpolationsgrad h kann man durch Auswertung und Interpolation einen exakten Algorithmus mit einem vom Grad abhängigen *multiplikativen* Aufwand gewinnen (Bläser Lemma 6.4, Remark 6.5, für die dortige Approximation etwa 1+2h über unendlichen Körpern). Auf Tensorpotenzen wird dessen Zusatzfaktor gegenüber dem exponentiellen Rangwachstum asymptotisch unerheblich. Bei m→∞ mit n,p fest ist der relevante Vergleich dagegen mit m, nicht mit dem Logarithmus einer wachsenden Tensorpotenz. Aus Bini oder Schönhage folgt daher nicht die von Frage 2 erhoffte additive o(m)-Aussage. Das schließt format- und konstruktionsspezifische exakte Übergänge natürlich nicht aus; Astra braucht einen solchen Übergang gerade nicht.

## 4. Frage 3: Welche Grenzwerte sind bestimmt?

### 4.1 Externe Literatur

| Fundstelle / Link | Genaue Stelle, Formel | Körper | Lesetiefe |
|---|---|---|---|
| J. E. Hopcroft, L. R. Kerr, [On Minimizing the Number of Multiplications Necessary for Matrix Multiplication (1971)](https://doi.org/10.1137/0120004), [technischer Bericht Cornell](https://hdl.handle.net/1813/5902) | Rechteckige Algorithmen für mittlere Dimension 2. Klassische Obergrenze R(n,2,m)≤ceil((3nm+max(n,m))/2), in neueren Quellen bestätigt. Die alten Optimalitätsaussagen nicht ungeprüft als Untergrenze für beliebige bilineare Algorithmen interpretieren. | K beliebig für die obere Konstruktion, nach Lacelle §7; historische Untergrenzen modellabhängig | Cornell-Abstract; Original-PDF nicht erreichbar; Formel in Lacelle/Yang geprüft |
| Y. Shitov, [Determining the tensor rank of ⟨2,2,m⟩ matrix multiplication with GPT-5.6 Sol (2026)](https://www.researchgate.net/publication/413758894_Determining_the_tensor_rank_of_2_2_m_matrix_multiplication_with_GPT-56_Sol), [DOI](https://doi.org/10.13140/RG.2.2.29432.61441) | §1, Gl. (1.2), (1.4), §2, Thm. 2: R(2,2,m)=ceil(7m/2), deshalb L=7/2. Der Autor charakterisiert dies in der Einleitung als nach seinem Kenntnisstand erste solche unendliche Folge exakter Werte jenseits der trivialen Fälle. | Jeder Körper | Original-Reprint, Satzstellen und einschlägiger Beweisbeginn; kein vollständiger unabhängiger Beweischeck |
| Yang, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393) | v1 Einleitung, Thm. 1–2: für n≥4 R(n,2,m)≥(n+2)m und R(3,2,m)≥ceil(24m/5) im Satzbereich. [v3 Abstract](https://borowiecki.dev/abs/2609.14393): verschärft auf (n+2)m+n−3 (m≥n≥4) bzw. ceil((24m+2)/5) (m≥3). Für L reicht bereits v1. | Jeder Körper | v1 Originaltext/Satzstellen; v3 nur Abstract direkt, Repo hat frühere v3-Nachlese |
| Tsyganov et al., [arXiv:2609.22054](https://arxiv.org/abs/2609.22054) | Abstract: R(3,2,m)>24m/5 im betrachteten Bereich; insbesondere R(3,2,5)=25. Keine Gleichheit der Grenzwertsteigung. | Jeder Körper | Abstract, keine Vollbeweislesung |
| Drake Stapleton, [Universal Lower Bounds for Matrix Multiplication](https://interplane.io/drakestapleton/paper68-matmul-universal-lb), [Zenodo-DOI](https://doi.org/10.5281/zenodo.24732045) | Technisches Abstract der Autorenseite: R(3,3,m)≥6m+1 und R(n,p,m)≥(n+p)m+n−2 für n≥4, p≥3, n−1≤(p−1)m. Autor behauptet formale Absicherung; Seite trägt zugleich den Hinweis „Unfinished: not checked yet“. | Jeder Körper laut Autorenseite | Technisches Abstract/Autorenseite, kein unabhängiger Original-/Lean-Beweischeck; Zenodo-Volltext nicht erreichbar |

Im trivialen Fall R(1,p,m)=pm: die B-Flattening-Ranguntergrenze pm (injektive Abbildung jedes B-Eintrags auf die entsprechenden A- und Ausgabebeine) und die pm Einzelskalarprodukte stimmen überein. Das gilt über jedem Körper. Für (2,2) ist Shitovs stärkere Gleichheit der ganzen Folge einschlägig.

Die Wache hat **keinen bereits eigenständig publizierten exakten weiteren Grenzwert L(n,p)** für zwei feste Dimensionen identifiziert. Dies ist wegen der genannten Zugriffslücken und des begrenzten Rechercheumfangs keine Aussage, dass solche Ergebnisse nicht existieren. Insbesondere sind Yangs und Stapletons Untergrenzen keine schon vor Astra nachgewiesenen Gleichheiten des Grenzwertes.

### 4.2 Konsequenz aus Astra + Yang allein (eigene kurze Absenkung, kein Literaturfund)

Für die wesentliche Familie braucht man B-044 bzw. Stapleton nicht zwingend.

Behauptung über jedem K:

    R_K(n,p,m) ≥ R_K(n,p−1,m) + m      (p≥2).

Beweis: In einer Rang-r-Zerlegung schreibe die rechten Linearformen als β_1,…,β_r auf K^(p×m). Der gemeinsame Kern der β_s ist null (B-Flattening der Matrixmultiplikation ist injektiv). Ihre Einschränkungen auf die letzte Zeile von B spannen daher den Dualraum dieser m-dimensionalen Zeile auf. Wähle m Terme, deren eingeschränkte β_s linear unabhängig sind. Setze die letzte Zeile von B als feste lineare Funktion der übrigen Zeilen so, dass die m ausgewählten β_s verschwinden. Das ist lösbar, weil der Koeffizientenblock auf der letzten Zeile invertierbar ist. Setze zugleich die letzte Spalte von A null. Das Produkt AB ist dann genau das Produkt des verkleinerten n×(p−1)- mit dem (p−1)×m-Format. Die verbleibenden r−m Terme sind eine bilineare Darstellung dieses Produkts. Behauptung folgt.

Iteriert ergibt sich aus der älteren Yang-Schranke für n≥4 und m≥n:

    R_K(n,p,m) ≥ R_K(n,2,m)+(p−2)m ≥ (n+p)m      (p≥2).

Die Symmetrie zwischen n und p ist die entsprechende Tensorbeinpermutation (bzw. Transposition und Dualisierung); die Rangfunktion der Matrixmultiplikation ist symmetrisch in ihren drei Dimensionen. Man darf deshalb die größere der beiden festen Dimensionen als n wählen.

Somit gilt, **wenn die in §1.1 nachgerechnete Astra-Konstruktion verwendet wird**:

    L_K(n,p)=n+p
    für jeden unendlichen K, min(n,p)≥2, max(n,p)≥4.

Der Schritt benutzt nur Yang v1, Rangsubstitution und Astra. Kein neuer unterer Schrankenbeweis jenseits dieser Folgerung.

Für (3,3) reicht zusätzlich jede bewiesene Untergrenze R(3,3,m)≥6m−o(m); das Repo meldet in B-044 sogar 6m+2 für m≥5, Stapleton behauptet unabhängig davon 6m+1. Mit einer solchen Untergrenze folgt L_K(3,3)=6 über unendlichen K. B-044 ist laut gepinntem STATUS nicht auf main; ich behandle diese Erweiterung als konditional auf die Gültigkeit der jeweiligen Untergrenze. Ich habe hier keinen der beiden Beweise unabhängig verifiziert.

Für (2,3) kann die Steigung nicht 5 sein, da bessere obere Steigungen bekannt sind. Die exakte Grenzwertsteigung bleibt in dieser Wache unbestimmt. Für feste endliche Körper darf die obere Astra-Aussage nicht ohne weitere Argumente übernommen werden.

## 5. Frage 4: Prüfung gegen Werte und Untergrenzen

### 5.1 Grenzwertvergleich

- (1,p): L=p < 1+p, exakt und über jedem Körper.
- (2,2): L=7/2 < 4, nach Shitov über jedem Körper.
- (3,2): Yang liefert L≥24/5; die im Repo angegebenen neueren Steigungsschranken sind noch besser. Für unendliche K, insbesondere |K|≥3, liefert der Pappus-Eintrag mit den 486 Produkten bei Breite 99 die obere Steigung 486/99=54/11<5 (entsprechende allgemeine Körperaussage im Pappus-Eintrag). Der Eintrag nennt außerdem 165/34 als allgemeine untere Steigung und 1626/335 für char≠2 sowie 79/16 als allgemeine obere Steigung. Diese repo-eigenen Angaben habe ich hier nicht unabhängig nachgeprüft. Insbesondere ist 54/11 eine Steigung, keine Behauptung R(m)≤54m/11 für jedes einzelne m.
- (n,2) für n≥4: die klassische Hopcroft–Kerr-Obersteigung (3n+1)/2 ist größer als n+2 um (n−3)/2. Beispiel n=4: 6,5 statt 6. Die neue Astra-Schranke verbessert daher asymptotisch die klassische HK-Obergrenze. Yangs Untersteigung n+2 stimmt mit ihr überein.
- (n,p) mit max≥4, min≥2: Yang und der Substitutionsschritt geben genau die benötigte Untersteigung. Die von B-044 und Stapleton berichteten additiven positiven Konstanten sind kein Widerspruch.

Wichtig: Bei m=N_d ist die obere Astra-Schranke

    (n+p)m + p(np−1)m/(d+1).

Für np≥3 wächst dieser Zusatz mit d; er ist sublinear in m, aber nicht O(1). Ein konstanter positiver Untergrenzenzuschlag widerspricht also weder dem endlichen oberen Ausdruck noch der Grenzwertgleichheit.

### 5.2 Stichproben aus Katalogen

| Fundstelle / Link | Genaue Stelle / Wert und Konsistenz | Körper | Lesetiefe |
|---|---|---|---|
| Lacelle, [arXiv:2606.13408](https://arxiv.org/abs/2606.13408) | §§2, 4.1 (Achsenkonkatenation), 4.8, 7 (Hopcroft–Kerr), 10; katalogisiert feldabhängige Schranken und trennt Komplexitätsmodelle. Die endlichen Formatdaten liefern nicht von sich aus die allgemeine n+p-Asymptotik. | Getrennte Daten u.a. für Q, Z, R, C, F₂; HK-Konstruktion beliebige Körper | Original, einschlägige Abschnitte |
| FMM Lille, [2×3×11](https://fmm.univ-lille.fr/2x3x11.html) | Eintrag Rangobergrenze 55 = 35+20 durch Blockkombination; konsistent mit einer besseren asymptotischen Steigung. | Eintrag allein erlaubt keinen pauschalen Schluss auf jeden Körper | Original-Katalogeintrag |
| FMM Lille, [2×4×5](https://fmm.univ-lille.fr/2x4x5.html) | 32 Produkte (AlphaEvolve). Hier ist 6m=30, aber Astra ist eine Schranke mit Zusatzterm, nicht R≤6m. Der Repo-Kontext nennt 32 char≠2; 33 als Obergrenze char 2. | Katalogalgorithmus bzw. Repo unterscheidet Charakteristik; nicht als universeller 32er verwendet | Original-Katalogeintrag, Körperzusatz aus Repo |
| FMM Lille, [3×3×6](https://fmm.univ-lille.fr/3x3x6.html) | 40 Produkte; 6m=36. Wieder kein Konflikt mit positivem sublinearem Zusatzterm. | Kein all-fields-Zertifikat aus dem bloßen Eintrag | Original-Katalogeintrag |
| Justus42, [Pappus-Eintragstext, Grenzwertabschnitt](https://github.com/Justus42/matmul-rank-n2m/blob/f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59/erkundung/stufe16/eintragstext-pappus.md) | Steigung für (3,2), insbesondere 486/99=54/11 für mindestens drei Körperelemente. Kein Konflikt mit Astra. | Je nach Teilbehauptung verschiedene Körper; siehe §5.1 | Repo-Original, keine unabhängige Wiederholung der Zertifikate |

Die Katalogprüfung ist eine Stichprobe, kein automatisierter Abgleich aller Formate und Körper. Beispielsweise liegt bei np=8 bereits N_1=8 und N_2=36; die daraus entstehende Schranke ist für viele kleine Katalogformate deutlich gröber. Die Konstruktion ist asymptotisch, nicht als Konkurrent zu optimalen kleinen Algorithmen zu interpretieren.

### 5.3 Vorsicht vor scheinbaren Widersprüchen aus anderen Komplexitätsmodellen

J. JáJá, [On the Complexity of Bilinear Forms with Commutativity](https://doi.org/10.1137/0209056), Verlagsabstract: eine kleinere multiplikative Komplexität (unter Ausnutzung der Kommutativität bzw. gemischter Linearformen) für Matrixmultiplikation mit erster Dimension 2; die im Abstract genannten 3m+2 dürfen nicht als bilinearer Tensorrang eingesetzt werden. Körper-/Modellbedingungen aus dem Original nicht vollständig geprüft; Lesetiefe Abstract.

D. Bini, [On commutativity and approximation (1983)](https://doi.org/10.1016/0304-3975(83)90068-3), Abstract: ebenfalls anderes arithmetisches Modell. Diese Warnung ist wesentlich: Ein Produkt, dessen beide Operanden lineare Kombinationen aus A- *und* B-Eingaben enthalten, ist kein einzelner Rang-eins-Term im ursprünglich gefragten Tensor. Bini-Grenzrang, kommutative multiplikative Komplexität und exakter bilinearer Rang sind getrennte Größen.

## 6. Schluss und Abbruch der Wache

**Literaturbefund:** Kein unmittelbarer Vorläufer für die spezifische allgemeine exakte Astra-Schranke gefunden; kein Neuheitsnachweis. Es gibt nahe bekannte Komponenten, gerade polynomial-algebraische Interpolation, Separation und approximative bilineare Algorithmen. Die BCS-Differential- und Bilinear-Kapitel sowie ältere einschlägige Literatur waren nicht vollständig zugänglich. Auch deshalb ist eine kategorische Prioritätsbehauptung nicht gerechtfertigt.

**Mathematischer Befund der Wache:**

1. Die gemeinsame Linearform und der Kommutator der partiellen Ableitungen liefern die exakte Schranke; über unendlichen Körpern der angegebene sublineare Fehler.
2. Ein allgemeiner Grenzrang→Rang-Übergang mit additiv o(m) ist falsch. Der Gegencheck (2,2) reicht. Astra vermeidet dieses Problem durch eine exakte Konstruktion.
3. Der O(1)-Grenzrang-Satz in positiver Charakteristik folgt aus der vorstehenden kurzen H_t-Degeneration (eigene Ableitung; kein externer Literaturfund). Charakteristik null allgemein nicht geklärt.
4. Die Gleichheit L=n+p für alle unendlichen Körper bei min(n,p)≥2, max(n,p)≥4 folgt bereits aus Astra + der früheren Yang-Untergrenze + elementarer Substitution; (3,3) zusätzlich mit gültiger entsprechender Untergrenze. Für (2,3) ist damit keine genaue Steigung bewiesen.
5. Die überprüften Katalogwerte und die kleineren Steigungen der Ausnahmeformate sind konsistent.

**Empfehlung zur Formulierung in einem späteren Manuskript:** Als exakt bilineare Obergrenzenkonstruktion über unendlichen Körpern beschreiben, nicht als Konsequenz von Bini. Die Literaturwache erlaubt derzeit nur „we have not located this general bound/construction in the literature“, nicht „first known“ ohne Einschränkung. Insbesondere Yang als explizite Quelle für die untere Steigung nennen; die einfache Reduktion in p eröffnet die große Rechteckfamilie auch ohne den repo-eigenen B-044-Status. Für (3,3) die Herkunft und den Prüfstatus der verbleibenden Untergrenze separat behandeln.

Abbruch nach Beantwortung der vier Fragen. Kein Repo-Edit, kein Lean-Status, kein Anspruch auf eine abschließende Prioritätsprüfung.
