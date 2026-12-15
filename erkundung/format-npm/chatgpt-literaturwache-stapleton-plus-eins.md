Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturwache: Stapleton + 1 für ⟨n,p,m⟩

15. Dezember 2026. Nur Literaturvergleich, kein Beweisreview.

Lesestand des Repos `Justus42/matmul-rank-n2m`: [`07615bd2d610973a0576eb24402b2f47307f96ac`](https://github.com/Justus42/matmul-rank-n2m/tree/07615bd2d610973a0576eb24402b2f47307f96ac), Merge #1296, 15.12.2026, 19:16:18 UTC. Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/07615bd2d610973a0576eb24402b2f47307f96ac/erkundung/format-npm/auftrag-chatgpt-literaturwache-stapleton-plus-eins.md), [Beweisentwurf](https://github.com/Justus42/matmul-rank-n2m/blob/07615bd2d610973a0576eb24402b2f47307f96ac/erkundung/format-npm/chatgpt-stapleton-plus-eins.md) (insbesondere §§0, 8), [Lesenotiz des Begleitchats](https://github.com/Justus42/matmul-rank-n2m/blob/07615bd2d610973a0576eb24402b2f47307f96ac/erkundung/format-npm/begleitchat-lesenotiz-stapleton-plus-eins.md).

## 0. Ergebnis

**Ja**, es gibt bereits zahlreiche Fälle im Geltungsbereich, in denen eine bekannte Untergrenze mindestens (S+1) erreicht. Das gilt sogar über jedem Körper und bei optimaler Orientierung des Formats. Beispielsweise liefert Bläsers quadratischer Satz von 1999 für ⟨8,8,8⟩ mindestens 136 statt 135. Peng–Wu liefern für ⟨3,4,4⟩ über jedem Körper mindestens 32 statt 31. Für ⟨4,4,5⟩ folgt aus der binären Arbeit von Wu–Peng vom 4./5. Dezember 2026 durch elementare Substitution mindestens 43 über F₂, genau der Zielwert von (S+1).

**Aber:** Eine frühere körperunabhängige allgemeine Schranke, die (S+1) in dessen gesamtem Geltungsbereich impliziert, wurde nicht gefunden. In den fünf angefragten Formaten liegen die Werte 38, 44, 52, 43, 45 jeweils um eins über der stärksten in dieser Recherche identifizierten *behaupteten* allgemeinen externen Schranke (Stapleton, noch nicht unabhängig verifiziert). Gegenüber den ohne Stapleton ermittelten allgemeinen Vergleichswerten ist der Vorsprung größer. Beim binären Format 445 besteht keine Verbesserung.

**Wichtig:** Das ist eine positive Einordnung der möglichen Reichweite des Entwurfs, kein Neuheitsnachweis. Ein besonders relevanter offener Recherchepunkt bleibt Nazarov (2023), allgemeine Untergrenzen über endlichen Körpern; sein genauer Satz war nicht zugänglich. Die externen neuen Beweise wurden nicht vollständig gegengelesen. Auch (S+1) selbst wird in diesem Bericht nicht als bewiesen behandelt.

## 1. Notation und Permutationsmaxima

Der zu vergleichende Entwurf lautet

$$S_1(n,p,m)=(n+p)m+n-1,\qquad n\ge4,\ p\ge3,\ m\ge4,\ (p-1)m\ge n-1.$$

Schreibe die sortierten physischen Dimensionen als $a\le b\le c$. Für jedes Format im Geltungsbereich gilt $a\ge3,b\ge4,c\ge4$. Wegen Permutationsinvarianz des Rangs muss man sämtliche zulässigen Orientierungen maximieren. Die Orientierung $(n,p,m)=(b,a,c)$ ist zulässig und maximiert $S_1$:

- Vertauschen von $m$ mit $n$ zugunsten eines größeren $m$ verbessert die Formel um $(m-n)(p-1)$.
- Vertauschen von $m$ mit $p$ zugunsten eines größeren $m$ verbessert die Formel um $n(m-p)$.
- Bei festem $m$ ist die größere der beiden anderen Dimensionen als $n$ günstiger.

Damit ist das optimale Ergebnis

$$S_1^*(a,b,c)=(a+b)c+b-1.$$

Analog ist Stapletons optimaler Wert $S_0^*=(a+b)c+b-2$. Dieses Maximum ist der faire Maßstab für Formatvergleiche. Eine Schranke kann eine unvorteilhaft orientierte Aussage schlagen, ohne das Formatmaximum zu erreichen. Beide Fälle werden unten getrennt.

Skalarerweiterung: $R_L(T_L)\le R_K(T)$ für $L/K$. Eine Untergrenze über algebraisch abgeschlossenen Körpern **jeder** Charakteristik liefert daher eine Untergrenze über jedem Körper. Eine komplexe Untergrenze liefert eine solche über Charakteristik null (bei beliebigem Körper: eine hypothetische Zerlegung lebt in einem endlich erzeugten Unterkörper, der nach C eingebettet werden kann). Eine Untergrenze über F₂ allein überträgt sich hingegen nicht auf seine Erweiterungskörper oder allgemein auf Charakteristik zwei. Für ganzzahlige bzw. 2-integrale rationale Algorithmen ist Reduktion mod 2 möglich; das ist keine Schranke für uneingeschränkten rationalen Rang.

## 2. Klassische Vergleichsschranken

### 2.1 Bläser 1999: rechteckiger Satz

Quelle [B1]: M. Bläser, *Lower bounds for the multiplicative complexity of matrix multiplication*, Computational Complexity 8 (1999), 203–226, [DOI](https://doi.org/10.1007/s000370050028), [Verlagsabstract](https://link.springer.com/article/10.1007/s000370050028). Originalabstract gelesen, Volltext nicht zugänglich. Die genaue Rangfassung mit Voraussetzung und Körperangabe steht in [Wang 2026, §1.1](https://arxiv.org/html/2603.07280v6), Originalabschnitt gelesen:

$$R(\langle l,m,n\rangle)\ge lm+mn+l-m+n-3,\qquad n\ge l\ge2.$$

Körper: laut Wang algebraisch abgeschlossene Körper; via Skalarerweiterung alle Körper. Diese Körpervoraussetzung stammt aus der Sekundärwiedergabe, nicht aus einer eigenständigen Prüfung des Bläser-Volltexts.

Das Optimum über Permutationen ist

$$B_1^*(a,b,c)=(a+b)c+a+b-c-3.$$

Denn bei Vergleich der Wahl der mittleren Dimension $c$ mit $b$ ist die Differenz $(c-b)(a-2)\ge0$, analog für die Wahl $a$. Folglich

$$S_1^*-B_1^*=c-a+2\ge2.$$

**Der rechteckige Satz von 1999 allein erreicht niemals das optimierte (S+1) im betrachteten Geltungsbereich.** Er kann aber einzelne nichtoptimierte Orientierungen schlagen: $(n,p,m)=(4,8,4)$ liefert nur 51, während $B_1^*(4,4,8)=61$ ist. Das optimale (S+1) liefert hier 67.

### 2.2 Bläser 1999: separater quadratischer Satz

Quelle [B2]: M. Bläser, *A 5/2 n²-Lower Bound for the Rank of n×n-Matrix Multiplication over Arbitrary Fields*, FOCS 1999, 45–50, [Bibliographie](https://dblp.org/rec/conf/focs/Blaser99.html). Originalvolltext nicht gelesen; Formel aus [Wang, §1.1](https://arxiv.org/html/2603.07280v6) und Landsbergs Original (unten [L1]).

$$R_K(\langle t,t,t\rangle)\ge\left\lceil\frac52t^2-3t\right\rceil \quad\text{für jeden Körper }K.$$

Die reellwertige Differenz zu $S_1^*=2t^2+t-1$ ist $t^2/2-4t+1$. Ab $t=8$ ist Bläser strikt stärker; bei $t=8$ konkret 136 gegenüber 135. Damit ist die Existenzfrage aus dem Auftrag bereits positiv entschieden, sogar ohne die 2026er Preprints. Auch nahe quadratische Formate können durch diese Schranke und Substitution erfasst werden (vgl. §3).

### 2.3 Bläser 2003: zwei gleiche Dimensionen

Quelle [B3]: M. Bläser, *On the complexity of the multiplication of matrices of small formats*, J. Complexity 19 (2003), 43–60, [Verlagsabstract](https://www.sciencedirect.com/science/article/pii/S0885064X02000079). Originalabstract gelesen, kein Volltext; Körperangabe zusätzlich in Wang §1.1 und Peng–Wu 2026.

$$R_K(\langle s,t,s\rangle)\ge2st+2s-t-2,\qquad t\ge s\ge3.$$

Körper: jeder Körper. Bei $s\ge4$ ist $S_1^*(s,s,t)=2st+s-1$ um $t-s+1$ größer. Bei $s=3$ hat das Format zwei Dreien und gehört nicht zur Auftragsdomäne. **Die direkte Schranke von 2003 ist somit im gemeinsamen Geltungsbereich stets schwächer als das optimal orientierte (S+1).** Wichtig: Die Richtung $t\ge s$ darf man nicht streichen, um etwa 355 mit $s=5,t=3$ zu behandeln.

Bei nichtoptimaler Orientierung ist wieder ein Überholen möglich: $(4,8,4)$ ergibt 51, Bläser gibt 62, das optimierte (S+1) 67.

### 2.4 Landsberg 2014: echter Rang, rechteckige Formen

Quelle [L1]: J. M. Landsberg, *New Lower Bounds for the Rank of Matrix Multiplication*, SIAM J. Comput. 43 (2014), [DOI](https://doi.org/10.1137/120880276), [Original, arXiv:1206.1530v2](https://arxiv.org/pdf/1206.1530). Original Theoreme 1.1/1.2 und Körperangabe in der Einleitung gelesen, Seiten 1–2 auch visuell kontrolliert. Nicht die fehlerhafte ältere arXiv-Fassung benutzen.

Für $1\le k\le s-1$ (hier $k$ als Hilfsparameter, nicht innere Dimension):

$$R_{\mathbb C}(\langle s,s,t\rangle)\ge\left\lceil\frac{2k+1}{k+1}st+s^2-\left(1+2k\binom{2k}{k-1}\right)s\right\rceil.$$

Körper: Original arbeitet über C; damit auch Charakteristik null wie in §1. Keine pauschale Übertragung auf positive Charakteristik.

Für $k=1$ erhält man $\lceil 3st/2+s^2-3s\rceil$. Wenn $t\ge s\ge4$, beträgt die Differenz vor Rundung zum optimierten (S+1)

$$s(s-t/2-4)+1.$$

Beispiel: $s=10,t=12$ ergibt 250 gegenüber 249. Für $s\ge t\ge3$ und $s\ge4$ ist die Differenz dagegen $s(t/2-4)+1$ (weil das Optimum jetzt $S_1^*(t,s,s)=(s+t)s+s-1$ lautet). Beispiel $s=10,t=8$: 190 gegenüber 189. In beiden Beispielen schlägt Landsberg also auch bei optimierter Orientierung einen nichtquadratischen Fall. Der allgemeine quadratische Satz liefert zudem asymptotisch $3s^2-o(s^2)$ statt $2s^2+s-1$.

**Aber:** Bei zwei festen gleichen kleinen Dimensionen $s$ und wachsendem $t$ hat jede feste Landsberg-Schranke Steigung $2s-s/(k+1)<2s$. Sie ersetzt (S+1) dort nicht. Für die drei angefragten Formate mit paarweise verschiedenen Dimensionen ist Theorem 1.1 nicht direkt anwendbar; für 355 und 445 ergeben die zulässigen Parameter höchstens 33 bzw. 34 und sind damit unterhalb der klassischen Vergleichswerte.

### 2.5 Weitere Rang- und Randrangliteratur

- [L2] A. Massarenti, E. Raviolo, *On the rank of n×n matrix multiplication*, [arXiv:1211.6320](https://arxiv.org/abs/1211.6320). Originalabstract gelesen, Vollbeweis nicht geprüft. Für $1\le k\le t$ wird die Rangschranke $(3-1/(k+1))t^2-[2\binom{2k}{k+1}-\binom{2k-2}{k-1}+2]t$ angegeben. Geometrischer Charakteristik-null-Kontext; nicht als Allfeldsatz verwendet. Die frühe publizierte asymptotische Formel ist wegen eines Rechenfehlers nicht ungeprüft zu zitieren; siehe [Corrigendum 2014](https://iris.unife.it/retrieve/e309ade4-bb98-3969-e053-3a05fe0a2c94/1-s2.0-S0024379513000955-mainext.pdf#page=12) und Landsberg, S. 2. Corrigendum nur als Suchauszug gesehen. Für die kleinen Formate bringt diese quadratische Quelle keine direkte Verbesserung.
- [L3] J. M. Landsberg, G. Ottaviani, *New Lower Bounds for the Border Rank of Matrix Multiplication*, Theory of Computing 11 (2015), [Originalseite](https://tocmirror.cs.uchicago.edu/articles/v011a011/). Abstract und die in [L1] zitierte Formel gelesen, nicht Vollbeweis. Komplexer Randrang: insbesondere $\underline R(\langle s,s,t\rangle)\ge (2-1/s)st$; gültige Ranguntergrenze über C, aber nicht mit dem stärkeren echten Rangtheorem [L1] zu verwechseln. Diese Schranke bleibt unterhalb des optimierten (S+1) bei zwei gleichen Dimensionen.
- [L4] J. M. Landsberg, M. Michałek, *A 2n²−log₂(n)−1 Lower Bound for the Border Rank of Matrix Multiplication*, IMRN (2018), online 2017, [DOI/Originalabstract](https://doi.org/10.1093/imrn/rnx025). Komplexer Randrang mindestens $2t^2-\lceil\log_2 t\rceil-1$. Unterhalb (S+1) für quadratische Formate; Originalabstract, kein Vollbeweis.
- [L5] J. Buczyński et al., *New lower bounds for matrix multiplication and det₃* (2019), [Original-PDF](https://people.tamu.edu/~jml/BapolarI-11-18.pdf). Nur bibliographischer Suchauszug/Abstract, nicht PDF geprüft. Komplexe Randrangschranken, u. a. 333 mindestens 17; keine Quelle für einen stärkeren Allfeld-Rangsatz in den fünf Zielgrößen.

Die Aufnahme von Randrangquellen erfolgt nur zur Abgrenzung. Aus einer unteren Randrangschranke folgt zwar dieselbe Ranguntergrenze, nicht jedoch umgekehrt. Ein oberer Randrang oder eine Exponentenschranke ist kein oberer bzw. unterer exakter Einzelrang.

## 3. Neue Quellen und Substitutionsfolgen

### 3.1 Stapleton, Dezember 2026

Quelle [S]: M. Drake Stapleton, *Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds*, datiert 1.12.2026, [Interplane Originalbeschreibung](https://interplane.io/drakestapleton/paper68-matmul-universal-lb), [Zenodo 24732045](https://zenodo.org/records/24732045), [DOI](https://doi.org/10.5281/zenodo.24732045).

Theorem A: $R_K(\langle3,3,m\rangle)\ge6m+1$.

Theorem B: $R_K(\langle n,p,m\rangle)\ge(n+p)m+n-2$ für $n\ge4,p\ge3,n-1\le(p-1)m$.

Körper: laut Originalbeschreibung jeder Körper einschließlich Charakteristik zwei. Autorenbeschreibung direkt gesehen; Zenodo-Record war beim Abruf nicht zugänglich, Manuskript und Lean-Code nicht erneut gelesen oder gebaut. Die bereits im Projekt festgehaltene fehlende Reproduzierbarkeit des vollständigen Beweises bleibt bestehen. Hier wird ausschließlich die veröffentlichte Satzaussage verglichen, nicht ihre Korrektheit attestiert.

Theorem B liegt direkt und nach Permutationsmaximum genau eine Einheit unter (S+1). Auch eine Kette von Substitutionen aus Theorem B bringt in den fünf Zielformaten keinen höheren Wert (siehe Tabelle). Theorem A betrifft 33m und damit eine andere Familie; daraus folgende kleine Rechteckwerte sind schwächer.

### 3.2 Peng–Wu, alle Körper

Quelle [PW]: Q. Peng, P. Wu, *All-field lower bounds for three small matrix multiplication tensors*, datiert 9.12.2026, [TeX-Original](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex), [Repo](https://github.com/zxcipo753/all-field-matmul-lower-bounds). Originalsatz `th:main`, Kontexttabelle und Literaturabschnitt direkt aus TeX gelesen (Blob-SHA `1eb4b385dd975e35203656366f738895ee974683`); keine vollständige Beweisprüfung.

$$R_K(334)\ge26,\quad R_K(344)\ge32,\quad R_K(444)\ge37.$$

Körper: jeder Körper. 344 liefert bereits ein weiteres Beispiel, bei dem eine frühere Schranke das optimal orientierte (S+1) übertrifft (32 > 31). Für 444 ergibt (S+1) nur 35, also ebenfalls kein neuer Einzelwert. In der Auftragsdomäne ist 334 selbst nicht zulässig (zwei Dreien).

### 3.3 Wu–Peng, binär

Quelle [WP]: P. Wu, Q. Peng, *Lower bounds of 32 and 39 for binary matrix multiplication*, [Hexagon 2612.00461v1](https://hexagonmath.org/2612.00461v1), [Zenodo 24836644](https://doi.org/10.5281/zenodo.24836644), [getaggter Quellstand v1.1.0](https://github.com/zxcipo753/binary-matmul-lower-bounds/tree/v1.1.0). Hexagon-Eintrag vom 4.12.2026, Manuskriptversion 1.1.0 vom 5.12.2026. Originalabstract und Angaben zur Beweisstrategie gelesen, nicht der vollständige Beweis oder die Verifier.

$$R_{\mathbb F_2}(344)\ge32,\qquad R_{\mathbb F_2}(444)\ge39.$$

Zusätzlich 333 mindestens 22 über F₂. Körperbedingung F₂; ebenso Untergrenzen für Algorithmen mit ganzen bzw. 2-integralen rationalen Koeffizienten durch Reduktion. Kein Satz für alle Körper der Charakteristik zwei.

### 3.4 Elementare Substitution: Konsequenzen auch ohne neuen Computerbeweis

Für jeden Körper und $u\ge2$ gilt

$$R_K(\langle u,v,w\rangle)\ge R_K(\langle u-1,v,w\rangle)+\max(v,w).\tag{Sub}$$

Kurzer Beweis: Die linken Koeffizientenformen einer Zerlegung spannen den vollen Dualraum der linken Matrix, da keine nichtnull linke Eingabe mit sämtlichen rechten Eingaben zu Null multipliziert. Auf der letzten Zeile der linken Matrix spannen die eingeschränkten Formen somit einen $v$-dimensionalen Raum. Wähle $v$ unabhängige Pivotformen, setze sie zu Null und löse nach dieser letzten Zeile auf, als lineare Funktionen der übrigen Zeilen. Die entsprechenden $v$ Produkte verschwinden. Projektion der Ausgabe auf die ersten $u-1$ Zeilen gibt exakt die kleinere Matrixmultiplikation, unabhängig von der gelösten letzten Zeile. Damit gewinnt man $v$ Produkte. Permutationssymmetrie erlaubt denselben Beweis mit $w$ statt $v$. Iteration ergibt (Sub) für beliebige physische Dimensionen. Keine Annahme der Additivität des Tensorrangs.

Insbesondere:

- aus [PW] 344 ≥ 32: 345 ≥ 36; 346 ≥ 40; 355 ≥ 41; 356 ≥ 46, über jedem Körper;
- aus [PW] 444 ≥ 37: 445 ≥ 41 über jedem Körper;
- aus [WP] 444 ≥ 39: **445 ≥ 43 über F₂**, ohne neue Suche. Dasselbe für Algorithmen über Z bzw. mit ungeraden Nennern. Dies ist ein hergeleiteter Vergleichswert, kein in [WP] ausdrücklich als 445 formulierter Satz;
- aus [B2] 888 ≥ 136: 889 ≥ 144, während (S+1) hier 151 liefert (dieses Beispiel zeigt auch, dass ein Vorteil auf dem Quadrat nicht automatisch auf das benachbarte Rechteck übergeht). Bei 999 liefert [B2] mindestens 176, und daraus 9,9,10 mindestens 185 gegenüber (S+1) 188. Bei 10,10,10 liefert [B2] 220 und daraus 10,10,11 mindestens 230 gegenüber 229, ein Allfeld-Beispiel mit nichtquadratischem Format und optimiertem (S+1).

### 3.5 Yang und weitere kleine Formate

Quelle [Y]: Jason Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, [arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393v3), revidiert 12.10.2026. Originalabstract (v3) gelesen; Vollbeweis hier nicht erneut geprüft. Für $m\ge n\ge4$ gilt über jedem Körper $R(\langle n,2,m\rangle)\ge(n+2)m+n-3$; für $m\ge n=3$ mindestens $\lceil(24m+2)/5\rceil$. Mit (Sub) auf die innere Dimension 3 angehoben liefert der erste Satz $R(\langle n,3,m\rangle)\ge(n+3)m+n-3=S_1(n,3,m)-2$. Er erreicht bei p=3 also den Zielwert nicht.

Weitere Quellen (Vollbeweise/Computerzertifikate hier nicht überprüft):

- [W] Chengu Wang, [arXiv:2603.07280v6](https://arxiv.org/html/2603.07280v6), 17.5.2026. Original §§1.1, 1.2, 7 gelesen. F₂: 333 ≥ 20, 234 ≥ 19, 334 ≥ 25, 344 ≥ 29. Alle für diesen Vergleich mittlerweile durch stärkere Quellen überholt.
- [T] T. S. Tomar, [arXiv:2610.11823](https://arxiv.org/abs/2610.11823), binär 333 = 23; [Hexagon 2611.00372v2](https://hexagonmath.org/2611.00372v2), binär 334 ≥ 27, 444 ≥ 35 (Angaben aus Peng–Wu und [MathWorld](https://mathworld.wolfram.com/MatrixMultiplication.html), Originale in diesem Lauf nicht vollständig gelesen).
- [Sun] W. Sun, [rank334-f2](https://github.com/Lotus-in-Igne/rank334-f2): binär 334 ≥ 28, aus [PW], Original nicht erneut geöffnet. Mit (Sub) ergibt dies 344 ≥ 32 und keine weitere Verbesserung gegenüber den oben genannten Vergleichswerten.
- [I] A. Ivanov, [mmrank21](https://github.com/AIV5/mmrank21): 333 ≥ 21 über jedem Körper; nach [PW], Original nicht erneut geprüft. Durch Substitution nicht stärker als [PW] für die Zielgrößen.

Interne neue n2m-Schranken sind für einen vollständigen Projekt-internen Vergleich gesondert relevant. Sie sind aber nicht als unabhängige externe Literatur behandelt. Insbesondere würde ein tragfähiges internes 525 ≥ 39 mit (Sub) bereits 535 ≥ 44 ergeben. Das ist eine bedingte Konsequenz, keine Behauptung, dass 525 ≥ 39 schon bewiesen oder publiziert sei. Allgemein liefert ein interner Satz $R(\langle n,2,m\rangle)\ge(n+2)m+n-2$ nur Stapleton-Niveau nach (Sub); ein weiterer Punkt liefert (S+1)-Niveau bei p=3.

## 4. Die fünf Einzelformate: Tabelle

Alle Zahlen sind Untergrenzen (keine exakten Ränge). Klassische Werte nach maximaler Permutation, gegebenenfalls Aufrundung. „Ohne S“ bedeutet Maximum der hier nachgewiesenen Vergleichsformeln und unmittelbar hergeleiteten Substitutionsketten, nicht garantierte weltweite Bestmarke. In „inkl. S“ steht das Maximum einschließlich Stapletons noch nicht unabhängig bestätigter Satzaussage; bei F₂ zusätzlich [WP] und [Sun].

| Format | Bläser 1999 rechteckig | Bläser 2003 direkt | Allfeld ohne S | F₂ ohne S | Allfeld inkl. S (behauptet) | F₂ inkl. S (behauptet) | (S+1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 345 | 34 | – | 36 | 36 | 37 | 37 | **38** |
| 355 | 40 | – | 42 | 42 | 43 | 43 | **44** |
| 356 | 47 | – | 50 | 50 | 51 | 51 | **52** |
| 445 | 40 | 41 | 41 | 43 | 42 | 43 | **43** |
| 346 | 40 | – | 43 | 43 | 44 | 44 | **45** |

Die Allfeld-Werte ohne S enthalten insbesondere Yang plus (Sub): 345 ≥ 36, 355 ≥ 42, 356 ≥ 50, 346 ≥ 43. Bei 445 liefert Bläser 2003 bereits 41.

Auch aus Yang plus zwei physische Schritte 2→4 folgt bei 445 mindestens $(4+2)5+4-3+2\cdot5=41$, nicht 43. Die höheren Allfeld-Werte aus dem noch nicht gegengelesenen (S+1)-Entwurf sind nicht in den Vergleichswerten enthalten.

Unabhängiger Katalogabgleich: Die fünf aktuell abrufbaren Seiten von *Leaps in Bounds* nennen für den **komplexen** Rang genau die älteren Werte [345: 34](https://leapsinbounds.org/constants/matmul-rank-3-4-5/), [355: 40](https://leapsinbounds.org/constants/matmul-rank-3-5-5/), [356: 47](https://leapsinbounds.org/constants/matmul-rank-3-5-6/), [445: 41](https://leapsinbounds.org/constants/matmul-rank-4-4-5/), [346: 40](https://leapsinbounds.org/constants/matmul-rank-3-4-6/). Alle fünf Seiten und ihre Literaturhistorie gelesen; diese Kataloge enthalten bereits Konstruktionseinträge vom 11.12.2026, aber offenbar nicht alle neueren Untergrenzen bzw. deren Substitutionsfolgen. Der Katalog ist daher ein Indiz, kein Beweis des aktuellen Bestwerts. Er verweist auch auf Brockett–Dobkin 1978 mit Werten 33, 39, 46, 38, 39 (Original nicht gelesen; hier nur Sekundärdaten, komplexe Vergleichswerte).

Im zweiten Katalog [solven-eu/matmulcatalog, docs/lower-bounds.json](https://github.com/solven-eu/matmulcatalog/blob/master/docs/lower-bounds.json) wurden die fünf konkreten sortierten Formate nicht als eigene Einträge gefunden. Katalogdatei direkt gelesen; kein Beweis der Nicht-Existenz anderer Quellen.

**Antwort auf Teilfrage 2:** In allen fünf Formaten wäre (S+1), falls korrekt, eine Verbesserung gegenüber dem in dieser Recherche gefundenen körperunabhängigen Vergleich einschließlich Stapleton. Bei 445 ist 43 über F₂ dagegen schon eine einfache Konsequenz von [WP]. Bei den anderen vier wurde keine gleich starke feldspezifische Schranke gefunden; wegen Nazarov ist diese Aussage ausdrücklich vorläufig. Die in manchen Katalogen niedrigeren Werte dürfen nicht als tatsächlich beste bekannte Werte ausgegeben werden.

## 5. Literatur seit 1. Dezember 2026 (Teilfrage 3)

Recherchiert wurde am 15.12.2026, u. a. über gezielte Suchabfragen zu exaktem Tensorrang, rechteckiger Matrixmultiplikation, beliebigen und endlichen Körpern, Stapleton, Peng/Wu, den fünf Formaten, arXiv, Hexagon, Palomar/Delphi, GitHub und Interplane; Querverweise der gefundenen Originale und Kataloge wurden abgeglichen. Berücksichtigt wurden auch ältere Primärquellen. Fundstellen wurden nach Inhalt und tatsächlichem Veröffentlichungsdatum statt bloß Crawldatum eingeordnet.

| Datum | Quelle | Ergebnis für die Frage |
|---|---|---|
| 1.12.2026 | [Stapleton, Paper 68](https://interplane.io/drakestapleton/paper68-matmul-universal-lb) | Ja, allgemeine behauptete Schranke für p≥3, wie §3.1. |
| 1.12.2026 | [Stapleton, Paper 102](https://interplane.io/drakestapleton/paper102-matmul-tensor-rank-and-lower-bound-breakthrough) | Autorenbeschreibung/Suchauszug: Koszul-, Bläser- und Paper-68-Vergleich sowie binäre Konstruktionen; keine separat nachgewiesene stärkere allgemeine (S+1)-Schranke gefunden. Originalvolltext nicht geöffnet; genaue Formeln daraus nicht bestätigt. |
| 4./5.12.2026 | [Wu–Peng](https://hexagonmath.org/2612.00461v1) | Binäre Kleinformatuntergrenzen 32 und 39, §3.3, keine allgemeine neue npm-Formel. |
| 9.12.2026 | [Peng–Wu](https://github.com/zxcipo753/all-field-matmul-lower-bounds) | Kleinformate 334, 344, 444 über jedem Körper, §3.2; keine allgemeine neue npm-Formel. |
| 10.12.2026 | [Eriksson, AIRR](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/) | Abstract/Suchtext: 32m-Untergrenzen, u. a. 223m≤46r für char≠2 (im angegebenen Rahmen). Innere Dimension 2, nicht eine allgemeine p≥3-Schranke. Kein Volltextreview. |
| 11.12.2026 | [OpenAI, Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) | Suchauszug zu Cut-Rank und arithmetischen Tensorinvarianten. Keine einschlägige exakte npm-Schranke daraus verifiziert; keine Volltextprüfung, daher kein abschließender Ausschluss. |

Die projektinterne [Palomar-Einreichung vom 10.12.](https://delphi.science/r/palomar/PALOMAR-2026-12-10-000009) behandelt 32m, nicht allgemein p≥3. Die neueren OpenAI-Matrixmultiplikationsexponentenarbeiten sind zudem nicht mit einer expliziten Untergrenze des exakten Rangs der hier untersuchten Kleinformate zu verwechseln.

**Ergebnis:** Seit 1.12. wurde mit Stapleton genau die unmittelbar konkurrierende allgemeine Allfeld-Satzaussage gefunden. Darüber hinaus sind Peng–Wu und Wu–Peng wegen ihrer konkreten Rangwerte wichtig. Keine weitere einschlägige, verifizierbare allgemeine p≥3-Formel auf oder über (S+1) für dessen gesamten Geltungsbereich gefunden. Das Suchergebnis ist keine vollständige systematische Datenbankabfrage aller Preprints und keine Garantie, dass andere Arbeiten nicht existieren.

## 6. Offene Quelle: Nazarov 2023

Quelle [N]: A. A. Nazarov, *A Lower Bound for Bilinear Complexity of Matrix Multiplication over a Finite Field*, Moscow University Computational Mathematics and Cybernetics 47(4), 218–231 (2023), [englisches Verlagsabstract](https://www.pleiades.online/cgi-perl/search.pl?name=cmatcmgu&number=4&page=218&type=abstract&year=23), [russische Originalpublikationsseite](https://vestnikcmc.ru/articles/article/20967/), [englische Seite](https://www.vestnikcmc.ru/en/articles/article/20967/). Russische Bezeichnung: *О нижней оценке билинейной сложности умножения матриц над конечным полем*.

Abstract/Suchauszüge bestätigen eine verbesserte Untergrenze für die Multiplikation beliebiger Matrizen über endlichen Körpern. **Die Formel, ihre genauen Dimensionsvoraussetzungen und Abhängigkeit von der Feldordnung konnten nicht aus dem Volltext ermittelt werden.** Die russische Seite war beim direkten Öffnen nicht zugänglich; auch die englische Verlagsseite lieferte nur Abstractdaten. Kein Wert für die fünf Kleinformate darf deshalb Nazarov zugeschrieben oder aus der Arbeit ausgeschlossen werden. Relevant insbesondere für feldspezifische Neuheit und den separaten internen Steigungssatz (F+). Keine Kontaktaufnahme veranlasst.

## 7. Empfehlung und Abbruch

1. Den möglichen neuen Satz als **Verbesserung von Stapletons allgemeiner Allfeld-Satzaussage** einordnen, nicht als eine allgemeine Verbesserung des jeweils besten bekannten Rangs jedes Formats. Das sind zwei verschiedene Behauptungen.
2. Nach positiver unabhängiger Gegenlesung die fünf kleinen Beispiele als mögliche Allfeld-Verbesserungen nennen; 445 ausdrücklich mit dem bereits verfügbaren F₂-Wert 43 kennzeichnen. 344 und 444 nicht als neue numerische Resultate ausgeben.
3. Die klassische Dominanz bei großen (nahezu) quadratischen Formaten ausdrücklich erwähnen. Der Mehrwert liegt insbesondere bei festem kleinen n,p und wachsendem m sowie bei den noch wenig erforschten kleinen nichtquadratischen Formaten; für festes n,p handelt es sich um einen additiven, nicht um einen asymptotischen Steigungsgewinn gegenüber Stapleton.
4. Nazarovs Originalsatz beschaffen, bevor feldspezifische Bestwert- oder Neuheitsbehauptungen für F₂ oder andere endliche Körper sowie für (F+) gemacht werden. Bei Stapleton und Paper 102 bleibt die fehlende erneute Volltext-/Lean-Prüfung sichtbar.
5. Abbruch nach den drei Teilfragen im vorgegebenen Umfang (unter bzw. ungefähr 30 eigenständige Literatur- und Katalogquellen, mit einigen zusätzlichen Suchverweisen). Teilfrage 1 positiv entschieden; Teilfrage 2 mit stärksten hier ermittelten konkreten Vergleichswerten und einer expliziten Feldlücke beantwortet; Teilfrage 3 mit identifizierten aktuellen Arbeiten und begrenztem Nichtfund beantwortet. Kein Neuheitszertifikat, keine externe oder interne vollständige Beweisprüfung, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
