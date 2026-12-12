Außerhalb der Stufen, ungeprüft, kein Status.

# GKS bei vier Gewichten und 27 Termen: 500 Kandidaten und ein geradenübergreifender Defekt

**Ergebnis (exakte Rechnung, kein Treffer).** Über GF(11) wurden 500 neue Kandidaten mit $e=4$, $\ell=27$, $D=33$ vollständig B1- und H-geprüft. 124 verletzen GKS auf Rang-3-Flats und wurden **vor** der x-Rechnung verworfen. Die verbleibenden **376 haben sämtlich $x=3$, $\sigma_f=0$**, also $\dim W=48$, $\dim U=72$ statt 75. Es gibt keinen Kandidaten mit $x=0$ und damit kein neues Verfahren mit 123 Produkten. Das feste Budget wurde erreicht.

**Der GKS-unsichtbare Mechanismus ist exakt identifiziert:** In allen 376 Überlebenden liegt eine gemeinsame Gewichtslinie in sämtlichen neun Geradenräumen. Das skalare Inzidenzsystem der drei Geraden je Punkt hat Rang 6 statt 9. Es erzeugt auf dieser Gewichtslinie drei unabhängige geradenübergreifende Schlupfformen, die den ganzen Defekt ausmachen. In einem besonders kleinen defekten Teilkern gilt $B=9$, $\sum L_C=9$, sogar $\sum s_C=9$, aber $s=10$. Der fehlende Rang ist also nicht auf die Abschätzung $h_C\ge h_0(C)$ zurückzuführen: Er ist eine zusätzliche, mehrere verschiedene Geraden verbindende Schlupfform.

**Wesentliche Einschränkung:** Alle 500 vollständig geprüften Kandidaten stammen aus unmutierten Neun-Geraden-Netzen. Keine der neu gezogenen Vorlagen mit zusätzlichen Mutationspunkten überstand den Strukturfilter. Der Lauf ist deshalb eine gute Diagnose des Netzes, aber kein breit gestreuter Ersatz für Methode D. Die früheren x=1-Beinahetreffer werden numerisch nicht verbessert. Das neue Ergebnis betrifft die Unzulänglichkeit des GKS-Filters, nicht eine neue Tensor-Ranguntergrenze.

## 1. Lesestand, Ziel und feste Grenzen

**übernommen (Quelle)** — Gelesener Commit: [`1874e8e5fd5a4b2918eb661ae4df9c2f83c6fdb3`](https://github.com/Justus42/matmul-rank-n2m/commit/1874e8e5fd5a4b2918eb661ae4df9c2f83c6fdb3), nur lesend. Lesebasis unter `erkundung/steigung-fuenf/pappus/`:

| Datei | Blob-SHA | Verwendeter Inhalt |
|---|---|---|
| [chatgpt-whiteley-geradenkomponenten.md](https://github.com/Justus42/matmul-rank-n2m/blob/1874e8e5fd5a4b2918eb661ae4df9c2f83c6fdb3/erkundung/steigung-fuenf/pappus/chatgpt-whiteley-geradenkomponenten.md) | `5cbd3f440cbaf3ac99cdf6ff846c802600a75f0c` | §§2,4,5; GKS, Schnittbudgets, bisherige Kollapszeugen |
| [chatgpt-g2-e4-unter-28.md](https://github.com/Justus42/matmul-rank-n2m/blob/1874e8e5fd5a4b2918eb661ae4df9c2f83c6fdb3/erkundung/steigung-fuenf/pappus/chatgpt-g2-e4-unter-28.md) | `5211b369a672a60e676eede0acafd6051c82125d` | Methode D, Strukturfilter, exakte H-Prüfung, Q-Relationen |
| [chatgpt-g2-e4-coupled-11-27.json](https://github.com/Justus42/matmul-rank-n2m/blob/1874e8e5fd5a4b2918eb661ae4df9c2f83c6fdb3/erkundung/steigung-fuenf/pappus/chatgpt-g2-e4-coupled-11-27.json) | `53ca57b60c748806e733ed397aaebbf5d313598c` | Kontrollzeuge und erste neun Termtripel als geometrische Ausgangsvorlage |

**hergeleitet (Prosa)** — Zielbilanz: $D=33$, $\widetilde D=66$, $\operatorname{rk}N=29$, $m=54-29=25$, $\sigma_f=54-66+12=0$. Der volle Block soll $\dim W=3\ell-D=48$, $\dim U=4\ell-D=75$ besitzen. Ein ergänzbarer Block hätte $6m-\ell=123$ Produkte. Die tatsächliche Kodimension von U ist hier x, nicht $\sigma_f$. Es werden keine Kandidaten bei anderen e, anderen Breiten oder anderen Körpern gesucht. Insbesondere keine e=2-Suche als Zwischenstufe.

**hergeleitet (Prosa)** — Vorab festgelegt: GF(11), Seed `202612121827`, höchstens 500 vollständig B1-/H-geprüfte Kandidaten, zusätzlicher Sicherheitsdeckel von 25.000 Vorlagenziehungen, sofortiger Abbruch beim ersten x=0. Erreicht wurde der Kandidatendeckel bei Ziehung 1320. Danach ausschließlich Diagnose bereits geprüfter Kandidaten. Keine zusätzliche Kernsuche nach Budgetende.

## 2. Suchraum und Prüfkette

### 2.1 Neue Rangprofile statt Wiederbelegung des alten x=1-Zeugen

**hergeleitet (Prosa; exakte Rechnung)** — Die ersten neun verschiedenen Tripel des Kontrollzeugen bilden ein Neun-Geraden-Netz. Jeder der drei farbigen Punkte einer Farbe liegt auf drei geometrischen Geraden; jede der neun Geraden trägt im Grundnetz genau ein gefärbtes Tripel. Daraus werden direkt vierdimensionale Gewichts-Rangprofile erzeugt. Die Gewichtsmatrix des alten Beinahetreffers wird dabei nicht verwendet. Drei Vorlagenfamilien:

- **N:** Rangsummen-Defizit 3 gegenüber neun Rang-4-Punkten. Wähle eine Farbe und an ihren drei Punkten eine Permutation von (3,3,3), (2,3,4) oder (1,4,4). Alle sechs anderen Punkte haben Rang 4. Wähle die Unterräume direkt in K⁴ und auf jeder Geraden eine zufällige Basis des vorgegebenen Raums. So gibt es 27 Terme. Gerade die gemeinsame Belegung durch eine Basis statt paralleler Einzelspalten soll übermäßigen Kollaps vermeiden.
- **M:** An einer, zwei oder drei Paaren verschiedener geometrischer Geraden wird je ein Term an einem farbigen Schnittpunkt umgehängt. Der neue Punkt soll Rang 1 haben; beide Terme erhalten denselben Vektor aus dem Schnitt der vier verbleibenden lokalen Räume. Die neun alten Punkte erhalten Ränge mit Summe 33 minus Zahl der neuen Punkte. Es werden allgemeine Unterräume, Flaggen und Koordinatenunterräume einer gemeinsamen Zufallsbasis ausprobiert. Die Restmultiplizitäten werden nach den Kapazitäten der dreifachen Schnitte gewählt. Kein Rückgriff auf einen kleinen e=2-Kern und keine Mutation innerhalb des alten gekoppelten Rangprofils.
- **V:** Wie M, aber ohne neue Punkte; das Defizit 3 kann sich auf verschiedene Farben verteilen. In den neun Zellen werden unabhängige Spalten aus den dreifachen Schnitten gewählt, bis die Gesamtzahl 27 erreicht ist.

**offen** — Die Familienwahl und Verteilung sind eine von mir getroffene Suchentscheidung, kein aus GKS hergeleiteter vollständiger Klassifikationssatz. Das Ziel war, GKS-freundliche lokale Profile zu ziehen; nicht jedes erzeugte Profil garantiert GKS. Insbesondere gelang keine erfolgreiche Erweiterung der Grundgeometrie in M. Die geometrische Vielfalt des akzeptierten Samples ist deshalb beschränkt.

### 2.2 Strukturfilter

**hergeleitet (Prosa; exakte Rechnung)** — Vor H:

1. Drei verschiedene kollineare projektive Punkte pro Term, Farbe Bestandteil der Punktidentität; alle Gewichtsspalten ungleich null, Rang A=4.
2. $k_c=\operatorname{rk}(A|_{\Omega_c})$, $\sum k_c=33$, $2k_c\le |\Omega_c|$.
3. B1 direkt: $\operatorname{rk}(a_t\otimes\eta_t:t\in\Omega_c)=2k_c$ an jedem Punkt. Keine bloße Annahme aus der Vorgabe der Unterräume.
4. Unabhängigkeit der Spalten auf jedem Paar verschiedenfarbiger Punkte.
5. Formale Fächermatrix in $K^{54}$ mit Eckzeilen $s_t,-\rho_t,\rho_t-s_t$. Rang N=29 (tatsächliche Gewichtsdimension $D-\operatorname{rk}N=4$) und jeder rechte Termraum im Quotienten zweidimensional.
6. H exakt, auf **allen** Teilmengen. Erst danach GKS auf allen Rang-3-Flats. Erst nach Bestehen dieses harten Filters wird W+Q im formalen Quotienten aufgebaut und x bestimmt.

### 2.3 Vollständige H-Prüfung ohne 2²⁷-Einzelschleife

**hergeleitet (Prosa)** — Zur Beschleunigung wird jede Teilmenge T nicht notwendig einzeln besucht. Der folgende Verzweigungsbeweis deckt trotzdem sämtliche Teilmengen ab. Schreibe $f(T)=\sum_c r_c(T)-|T|$. H lautet $f(T)\ge\lceil 3r(T)/2\rceil$. In einem Knoten seien L bereits enthaltene Terme und R noch verfügbare Terme. Zu prüfen sind alle $L\subseteq T\subseteq L\cup R$. Sei $h=\lceil3r(L\cup R)/2\rceil$. Wähle disjunkte Teilmengen $J_c\subseteq R\cap\Omega_c$, jeweils unabhängig modulo dem lokalen Spann von L. Dann gilt für jedes T in diesem Intervall

$$f(T)\ge f(L)-|R|+\sum_c |J_c|.$$

Denn jeder ausgewählte Term von T außerhalb L liefert in genau einem lokalen Rang mindestens eine zusätzliche Dimension; für alle nicht ausgewählten Terme kann man im schlechtesten Fall nur den Abzug −1 ansetzen. Erreicht die rechte Seite h, ist das ganze Intervall zertifiziert. Die Auswahl geschieht gierig und mit Austauschpfaden im lokalen Matroid. Korrektheit hängt nicht von der Optimalität dieser Auswahl ab, nur von der disjunkten Unabhängigkeit der tatsächlich gefundenen Mengen. Wird kein Zertifikat gefunden, wird vollständig nach dem kleinsten aufgenommenen freien Term verzweigt. H wird also weder probabilistisch noch lediglich auf Flats geprüft.

**hergeleitet (Prosa; exakte Rechnung)** — Alle lokalen Ränge werden in `checks.cpp` für sämtliche lokalen Teilmasken gespeichert. Die Verzweigung über alle 500 Kandidaten besuchte 1.804.131 Knoten (pro Kandidat zwischen 3.253 und 4.733). Zusätzlich wurde die vollständige Einzelschleife über 134.217.728 Teilmengen unabhängig vom Verzweigungsweg auf vier Instanzen ausgeführt: dem alten Kontrollzeugen und den neuen Kandidaten 2, 41, 234. Alle vier bestätigen H. Die Brute-Force-Kontrolle benutzt dieselben modularen lokalen Rangtabellen, ist also eine Gegenprüfung des Verzweigungsalgorithmus, keine vollständig unabhängige Implementierung der Feldarithmetik.

### 2.4 GKS und x

**übernommen (Quelle)** — Für einen Rang-3-Flat T ist $r(T)=3$, $S=\Omega\setminus T$ und

$$B(T)=2(\sum_c r_c(T)-|T|)-9.$$

Partitioniere S nach geometrischer Gerade und dann nach Zusammenhang des farbigen Inzidenzgraphs. Für jede nichtleere Komponente C ist $h_0(C)=1$ (da T ein Rang-3-Flat ist),

$$q_{c,C}=r_c(T\cup C)-r_c(T),\qquad L_C=\max(0,2|C|-\sum_c q_{c,C}+1).$$

Verworfen wird, sobald $\sum L_C>B$. In der Messung wurden auch bei einem Verstoß alle weiteren Rang-3-Flats gezählt. Über GF(11) werden alle 1464 projektiven Linearformen in $(K^4)^*$ enumeriert; behalten werden genau deren Nullträger vom Rang 3. Damit werden sämtliche Rang-3-Flats der konkreten Spaltenmatrix erfasst, nicht nur zufällige Hyperplaneschnitte.

**hergeleitet (Prosa; exakte Rechnung)** — Nach Bestehen von GKS wird ein Nullraum der Fächermatrix als rechter Quotientenraum konstruiert. Die drei Eckgeneratoren und Q werden in $K^3\otimes K^{25}$ modular eliminiert. Die verwendeten linken Punkte sind projektiv normiert; die dadurch von der Rahmenkonvention $g+h$ abweichenden nichtnull Skalare ändern W- und Q-Spann nicht. Es gilt $x=108-33-\dim U$. Die separate Schlupfformmatrix wird erst in der anschließenden Diagnose verwendet.

## 3. Messergebnis

**hergeleitet (Prosa; exakte Rechnung)** — Feste Stichprobe von 500 Kandidaten:

| Stufe | Anzahl |
|---|---:|
| Vorlagenziehungen | 1320 |
| Davon Vorlagenfamilie N / M / V (versucht) | 330 / 660 / 330 |
| Geometrie und Gewichtsmatrix erzeugt | 816 |
| Alle Strukturfilter B1, D, tatsächliches e, rechte Termräume, Paarunabhängigkeit bestanden | 500 |
| H vollständig bestanden | 500 |
| H verletzt | 0 |
| Rang-3-Flats insgesamt (mit Wiederholung über Kandidaten) | 287099 |
| GKS verletzt: Kandidaten | 124 |
| GKS verletzt: einzelne Rang-3-Flats | 175 |
| GKS auf sämtlichen Rang-3-Flats bestanden | 376 |
| Davon x=0 / x=1 / x=2 / x=3 / x>3 | 0 / 0 / 0 / 376 / 0 |

| Familie | B1/H bestanden | GKS verletzt | GKS bestanden, x=3 |
|---|---:|---:|---:|
| N | 329 | 108 | 221 |
| M | 0 | 0 | 0 |
| V | 171 | 16 | 155 |
| Summe | 500 | 124 | 376 |

Maximaler GKS-Überschuss pro Kandidat (nur Rang-3-Flats):

| max(ΣL−B) | −2 | −1 | 0 | +1 |
|---|---:|---:|---:|---:|
| Anzahl | 14 | 136 | 226 | 124 |

Bei 87 der verworfenen Kandidaten ist genau ein Flat verletzt, bei 25 sind es zwei, bei 10 drei, bei 2 vier. Die 376 Überlebenden haben alle $D=33$, $\widetilde D=66$, tatsächliches e=4, $\dim W=48$, $\dim U=72$. Die Farbränge summieren sich zu 48. Es liegt bei ihnen nur ein Q-Defekt vor, nicht bereits eine zusätzliche Farbabhängigkeit.

**offen** — GKS wurde wie gefordert vor x als harter Filter verwendet. Bei den 124 Verworfenen wurde x nicht nachgemessen; nur $x\ge1$ folgt aus der verletzten GKS unter den Strukturvoraussetzungen. Keine Aussage über die tatsächliche x-Verteilung der Verworfenen. Wiederholungen und isomorphe Kandidaten sind möglich; die 500 sind keine 500 Isomorphieklassen. Die gemessenen Anteile gelten für diese Stichprobe, nicht als universelle Wahrscheinlichkeiten.

## 4. Der neue Mechanismus: gemeinsame Gewichtslinie und geradenübergreifender Triadenraum

### 4.1 Exakte kleine Matrix für das Neun-Geraden-Netz

**hergeleitet (Prosa)** — Dieser Schritt ist eine Erklärung der Messdaten, keine allgemeine Klassifikation aller Vier-Gewichts-Blöcke. Für ein unmutiertes Netz bezeichne $W_\tau$ den Spann der Gewichtsspalten auf der geometrischen Geraden τ. In der Stichprobe sind die Spalten je Gerade unabhängig und alle Terme derselben Geraden tragen dasselbe gefärbte Tripel. An jedem farbigen Punkt c treffen genau drei verschiedene Geraden mit Normalen $\eta_\tau$ zusammen. Die drei Normalen spannen den zweidimensionalen Raum $x_c^\perp$; es gibt genau eine skalare Relation $(\kappa_{c,\tau})$ zwischen ihnen, mit allen drei Koeffizienten von null verschieden. Setze

$$I_c=\bigcap_{\tau\ni c}W_\tau,\qquad J=\bigcap_{\tau}W_\tau.$$

Eine Schlupfform kann über Vektoren $w_{\tau,c}=\sum_{t\in\tau}a_t\lambda_{t,c}$ ausgedrückt werden. Die Punktgleichung lautet $\sum_{\tau\ni c} w_{\tau,c}\otimes\eta_\tau=0$. Wegen der eindeutigen skalaren Relation und des unabhängigen Spaltenrahmens auf der Geraden ist sie äquivalent zu

$$w_{\tau,c}=\kappa_{c,\tau}z_c,\qquad z_c\in I_c.$$

Die Termgleichungen sind dann genau $\sum_{c\in\tau}\kappa_{c,\tau}z_c=0$ an jeder Geraden. Das ergibt die **exakte komprimierte Schlupfformmatrix** für diese Geometrie:

$$s(\Omega)=\dim\ker\Bigl(\bigoplus_c I_c\longrightarrow\bigoplus_\tau W_\tau\Bigr),\quad (z_c)\longmapsto(\sum_{c\in\tau}\kappa_{c,\tau}z_c)_\tau.$$

Sei C die skalare 9×9-Matrix mit Einträgen $\kappa_{c,\tau}$ an den Inzidenzen. Für jeden $j\in J$ und $u\in\ker C$ liefert $z_c=u_cj$ eine Schlupfform. Die Abbildung $(\ker C)\otimes J$ in den Schlupfformraum ist injektiv: auf jeder Geraden sind die Spalten unabhängig und die nichtnull Inzidenzkoeffizienten erlauben das Wiedergewinnen der z_c. Damit folgt für einen straffen Kern dieser Geometrie die notwendige Bedingung

$$x=s(\Omega)\ge (9-\operatorname{rk} C)\dim J.$$

Das ist ein globaler, geradenübergreifender Rangtest; er zählt nicht die auf einzelnen Geraden getragenen Formen.

### 4.2 Warum die aktuellen Rangprofile systematisch scheitern

**hergeleitet (Prosa; exakte Rechnung)** — Bei allen 376 Überlebenden wurde gemessen:

- $\operatorname{rk} C=6$ über GF(11).
- $\dim(\bigcap_c V_c)=1$ und $\dim J=1$.
- Auf jeder der neun Geraden gilt tatsächlich $W_\tau=\bigcap_{c\in\tau}V_c$ (Sättigung der dreifachen Schnitte; separat geprüft).
- Die drei aus einer Basis von $\ker C$ und der gemeinsamen Gewichtslinie konstruierten Schlupfformen wurden an allen Term- und Punktgleichungen direkt geprüft und sind unabhängig. Dies erklärt den gesamten direkt gemessenen Defekt x=3.

Die Existenz der gemeinsamen Gewichtslinie ist in diesem gesättigten Profil nicht überraschend: neun lokale Räume in K⁴ haben mit $\sum k_c=33$ zusammen nur Kodimension 3. Folglich

$$\dim\bigcap_c V_c\ge 4-\sum_c(4-k_c)=1.$$

Wenn die dreifachen Schnitte alle ausgeschöpft sind, liegt diese Linie in jedem $W_\tau$. Damit ist der Defekt in der vorliegenden Geometrie **erzwungen**, und bloßes Umskalieren oder Neubewichten innerhalb derselben gesättigten Profile kann ihn nicht beheben. Das ist eine konkret überprüfbare Erklärung, warum die Neun-Geraden-Variante der neuen Suche keinen x=0-Kern liefern konnte.

**offen** — Der frühere Suchbericht hatte x=3 in der großen T4-Netzklasse bereits häufig gemessen. Neu hier sind der Nachweis, dass viele solche Kerne **alle** Rang-3-GKS-Tests bestehen, und die explizite gemeinsame-Linie-Diagnose samt dreidimensionalem Stressraum. Kein Anspruch, dass die zugrunde liegende Triadenrechnung in der Literatur oder in allen älteren Repo-Notizen neu wäre. Es ist auch nicht gezeigt, dass jeder x>0-Kern außerhalb dieser Geometrie den gleichen Mechanismus besitzt.

## 5. Kleinste Teilkerne — exakte Kardinalität, nicht nur Greedy

**hergeleitet (Prosa; exakte Rechnung)** — Für jeden der 376 Überlebenden ist in `diagnosis.jsonl` ein **kardinalitätsminimaler** Teilkern mit x>0 angegeben, mit Termindizes ab 0, seinem D, e, Budget, s und den genauen Geradenteilräumen. Verteilung:

| Kleinste Anzahl Terme | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zahl Kerne | 1 | 12 | 65 | 91 | 121 | 78 | 8 |

Alle diese kleinsten Teilkerne haben x=1 und tatsächliche verkürzte Gewichtsdimension e(S)=1. Jede einzelne weitere Löschung wurde separat mit x=0 bestätigt. Die Differenz $s(S)-\sum_C s_C$ ist bei den Minimalzeugen 1 (181 Fälle), 2 (138), 3 (56) oder 4 (1). Sie ist also in allen 376 Fällen positiv. Die Minimalzeugen werden nicht als neue e=1-Suche erzeugt: Es sind nur Verkürzungen der 27-Term-Eingaben.

### 5.1 Verfahren und entscheidende Vorsicht beim Quotienten

**hergeleitet (Prosa)** — Da im Gesamtblock W den Sollrang besitzt, ist die Projektion des dreidimensionalen Rel/Fan auf die Q-Koeffizienten injektiv. Jede nichttriviale Relation eines Teilkerns gibt nach Satz A eine nichttriviale volle Q-Klasse, deren Q-Träger im Teilkern enthalten sein muss. Der volle Quotient besitzt über GF(11) genau $11^2+11+1=133$ projektive Klassen. Für jede Klasse werden alle möglichen Löschmengen T innerhalb der Nullstellen ihres Q-Vektors betrachtet, soweit sie die aktuelle beste Größe noch unterbieten könnten. Zudem kann die Klasse außerhalb S nur verschwinden, wenn ihre formalen Eckkoeffizienten an jedem Punkt auf den gelöschten Termen durch eine lokale Fächerkombination annulliert werden können. Dies wird durch einen lokalen Rangtest geprüft. Ist dieser notwendige Test erfüllt, folgt **die echte verkürzte Schlupfformrechnung**: lokaler Code wird über den Annihilator von $V_c^T$ verkürzt, und die gesamte neue Schlupfformmatrix wird eliminiert. Nur x(S)>0 in dieser letzten Rechnung aktualisiert die Bestgröße. Weil jeder tatsächliche Defekt durch Satz A in mindestens einer der 133 Klassen erscheint, ist die Suche über alle potenziell kleineren Träger vollständig. Kein Greedy-Argument als Ersatz für die Kardinalitätsminimalität.

**hergeleitet (Prosa; exakte Rechnung)** — Die zunächst erprobte Abkürzung, nach Prüfung der vollen Q-/Fächerkoeffizienten direkt auf x(S)>0 zu schließen, ist **nicht korrekt**. Sie liefert nur eine Obergrenze auf x(S); ein im vollen Quotienten lokalisierbarer Relationsvektor muss im neu aus verkürzten Fächern aufgebauten Quotienten keine Relation mehr sein (der rechte Zeilenquotient wird neu aufgebaut). Insbesondere liefert Kandidat 150 minimalen vollen Q-Träger 18, aber echte minimale Teilkerngröße 19. Der erste Diagnoseversuch brach an dieser Gegenprobe ab. Die endgültige Diagnose wurde mit echter Verkürzung vollständig neu durchgeführt. In der Minimalisierung gab es 524 getestete Löschmengen/Klassen-Kombinationen, in denen der notwendige volle Koeffiziententest erfüllt war, aber x(S)=0; bei Hyperplane-Flats gab es 157 Abweichungen zwischen dieser Obergrenze und der echten x-Rechnung. Es wäre falsch, aus dem Q-Träger alleine auf einen defekten verkürzten Kern zu schließen. 375 der 376 tatsächlichen Minimalgrößen stimmen numerisch mit dem kleinsten Q-Gewicht überein, nicht aber Kandidat 150. Die Ausgaben `min_false_upper` und `hyper_false_upper` machen diese Unterscheidung nachprüfbar.

### 5.2 Nicht nur ein Defekt außerhalb der Hyperplaneschnitte

**hergeleitet (Prosa; exakte Rechnung)** — Von den 218337 Rang-3-Flats der 376 Überlebenden haben 200535 echte verkürzte x=0, **17802 echte verkürzte x=1**, keiner x>1. Jeder der 376 Kandidaten besitzt mindestens einen solchen defekten Hyperplaneschnitt (zwischen 10 und 96 pro Kandidat). Alle diese Flats bestanden GKS. Zur Beschleunigung wird der volle Koeffizienten-Obertest benutzt, um x=0-Fälle zu zertifizieren; wenn er positiv ist, wird der echte verkürzte Schlupfformraum eliminiert. Die vollständige Diagnose deckt alle Rang-3-Flats ab; die exakte x-Rechnung ist nicht auf den auffälligsten Flat beschränkt.

Das beantwortet Frage 2 präziser als nur „GKS kann etwas übersehen“: Der Defekt ist auf einem Hyperplaneschnitt tatsächlich vorhanden, aber die **Summe der lokalen Geradenräume** erfasst den geradenübergreifenden Anteil nicht. Ein Ausbau des Filters von h₀ auf h_C kann dieses Problem nicht allgemein beheben.

## 6. Zwei ausführliche Zeugen

### 6.1 Kandidat 234, kleinster Kern (13 Terme)

**hergeleitet (Prosa; exakte Rechnung)** — Datei `pass-234.json` (auch separat als `chatgpt-gks27-best-smallcore.json`), Ziehung 615. Voller Block e=4, D=33, x=3, σ_f=0; Farbränge (17,16,15), dim W=48, dim U=72. 556 Rang-3-Flats, keine GKS-Verletzung, maximaler GKS-Überschuss 0. Vollständige GKS-Prüfung **aller** Flats der Ränge 0–4: 1,26,262,556,1 Flats, keine Verletzung. H zusätzlich per 2²⁷-Einzelschleife geprüft.

Ein Rang-3-Flat ist der Nullträger von $\beta=(7,7,0,1)$ über GF(11):

```
T = {3,6,7,9,12,14,15,16,18,20,21,22,24,26}
S = {0,1,2,4,5,8,10,11,13,17,19,23,25}
```

$\rho(T)=23$, $D(S)=10$, e(S)=1, $B=2\cdot13-2\cdot10+3=9$. Die auf S getragenen lokalen Geradenräume sind:

| Termmenge C | q-Werte (Farben 1,2,3) | h₀ | L_C | exaktes s_C |
|---|---|---:|---:|---:|
| {0,19} | 2,1,1 | 1 | 1 | 1 |
| {1,11,23} | 3,1,1 | 1 | 2 | 2 |
| {2} | 1,1,1 | 1 | 0 | 0 |
| {4,8,17} | 3,1,1 | 1 | 2 | 2 |
| {5,10,25} | 1,1,1 | 1 | 4 | 4 |
| {13} | 1,1,1 | 1 | 0 | 0 |
| Summe | | | 9 | 9 |

Der volle Schlupfformraum auf S hat **Dimension 10**. GKS hält mit Gleichheit und auch die stärkstmögliche Summe der auf einer Gerade getragenen Räume ist nur 9. Eine explizite zusätzliche Schlupfform (Normalen η auf erste Nichtnullkoordinate 1 normiert; übrige λ gleich null) lautet:

| Term | λ in Farbfolge 1,2,3 |
|---:|---|
| 0 | (10,0,1) |
| 4 | (6,0,5) |
| 8 | (2,0,9) |
| 11 | (4,0,7) |
| 17 | (4,0,7) |
| 19 | (1,0,10) |
| 23 | (1,0,10) |

An jedem Term ist die Summe null. Die Punktbedingungen werden über die Geraden hinweg erfüllt. Beispielsweise sind am Punkt der Farbe 1 `(1,0,0)` die Beiträge der drei verschiedenen geometrischen Geraden in der ersten Gewichtskoordinate `(0,7,7)`, `(0,0,6)`, `(0,4,9)`: einzeln nichtnull, Summe null modulo 11. Die Form kann also nicht als Summe der drei getrennt geradenlokalen Schlupfformen dargestellt werden. Der Rang der Vereinigung der neun lokalen Basisformen mit dieser Form ist exakt zehn.

Die direkte, unabhängig von der Schlupfformmatrix aufgebaute verkürzte Fächerquotientenrechnung bestätigt: $m(S)=17$, $\dim W(S)=29$, $\dim U(S)=41$, $4|S|-D(S)-\dim U(S)=1$. Alle 13 rechten Termräume haben Rang 2. Unter den 133 vollen Q-Klassen beträgt das kleinste Q-Gewicht 13; damit ist die gefundene Größe auch unmittelbar kardinalitätsminimal.

**Gemeinsame Gewichtslinie des vollen Kerns:** $J=\langle(2,1,10,1)\rangle$. In der im Programm verwendeten Reihenfolge der Punkte und Geraden ist die skalare Matrix C:

```
10  9  7  0  0  0  0  0  0
 7  0  0  6  9  0  0  0  0
 0 10  0  0 10  6  0  0  0
 1  0  0  0  0  0  8 10  0
 0  0 10  0  0  4 10  0  0
 0  0  0 10  0  1  0 10  0
 0  1  0  0  0  0  0  1  1
 0  0  1  1  0  0  0  0  9
 0  0  0  0  1  0  1  0  1
```

Eine Nullraumbasis besteht aus `(3,0,2,9,10,9,1,0,0)`, `(1,10,3,8,0,9,0,1,0)`, `(0,10,6,7,10,7,0,0,1)`. Die konkreten Punkte, Normalen und alle drei vollen Schlupfformvektoren stehen in `verification.json`. So ist nicht lediglich ein fehlender Rang gemeldet, sondern der ihn verursachende Raum reproduzierbar beschrieben.

### 6.2 Kandidat 41, strikt GKS-freundlicher Zeuge

**hergeleitet (Prosa; exakte Rechnung)** — Datei `pass-041.json` (auch separat `chatgpt-gks27-best-strict.json`), Ziehung 112. Alle 581 Rang-3-Flats erfüllen sogar $\sum L_C\le B-2$; das ist der beste (kleinste) maximale Überschuss der Stichprobe. GKS auf allen Flats der Ränge 0–4 ebenfalls bestanden: 1,26,272,581,1 Flats. Trotzdem x=3. Von den strikt mit Abstand 2 bestandenen 14 Kandidaten ist dies ein Zeuge mit kleinstem defektem Teilkern (17 Terme). Sein Minimalzeuge:

```
T = {1,9,10,11,12,13,14,15,16,17}
S = {0,2,3,4,5,6,7,8,18,19,20,21,22,23,24,25,26}
β = (10,3,4,1)
```

Der Schnitt hat Rang 3. D(S)=11, e(S)=1, B=15, ΣL=13, Σs_C=13, s=16, x(S)=1. Somit gibt es drei zusätzliche geradenübergreifende Richtungen, obwohl der GKS-Count einen scheinbaren Puffer von zwei hat. Die direkte verkürzte Fächerquotientenrechnung bestätigt $m(S)=24$, W-Rang 40, U-Rang 56, x=1. Kein kleinerer Teilkern hat x>0, wie die vollständige 133-Klassen-Prüfung bestätigt. Die gemeinsame Gewichtslinie im vollen Kern ist $J=\langle(3,4,3,1)\rangle$.

**Kontrollzeuge:** Der alte gekoppelte x=1-Block wurde außerhalb des 500er-Budgets erneut geprüft: 287 Rang-3-Flats, genau eine GKS-Verletzung mit Überschuss 1, W=48, U=74, x=1. Damit reproduziert der neue harte Filter die Ausgangsdiagnose des Whiteley-Berichts. Er wurde nicht unter den neu erzeugten Kandidaten mitgezählt und nicht als neue Suchvorlage mit seinen alten Gewichten wiederbelegt.

## 7. Konsequenz für die nächste Suche, Abbruch

**hergeleitet (Prosa)** — Vor einer weiteren Wiederholung von Methode D oder T4 sollte für die gesättigte Neun-Geraden-Geometrie der **gemeinsame-Linie-Filter** benutzt werden: Falls $\dim J>0$ und $\operatorname{rk} C<9$, ist ein straffer Block unmöglich. Allgemeiner kann bei genau drei Geraden je Punkt die komprimierte Matrix auf den $I_c$ direkt geprüft werden. Der kleine Inzidenztest liegt logisch neben GKS; selbst GKS mit exakt berechneten geradenlokalen Räumen ist hier nicht hinreichend. Die Daten empfehlen daher nicht mehr, gesättigte vollständige Neun-Geraden-Profile zufällig neu zu belegen.

**offen — nächster gezielter Ansatz, nicht in diesem Lauf ausgeführt:** Eine 27-Term-Geometrie mit mindestens einem wirksamen neuen farbigen Punkt oder nichtgesättigten Geradenräumen erzeugen, die B1 und tatsächliches e=4 beibehält, aber die gemeinsame Gewichtslinie beziehungsweise den globalen Triadenraum zerstört. Hier wäre eine lokale Ersetzung aus einer bereits B1-tauglichen Vier-Gewichts-Vorlage wesentlich sinnvoller als erneute breite Zufallswahl der Punktunterräume. Die Erweiterungsfamilie M dieses Laufs hat null tragende Ausgangsprofile geliefert; es muss also zunächst die Erzeugung B1-tauglicher Profile verbessert werden. Ein konkretes 123er-Verfahren ist dadurch noch nicht konstruiert.

**Abbruch:** 500 vollständig B1-/H-geprüfte Kandidaten erreicht. Keine weiteren Kandidaten gezogen. Kein Treffer, kein Tensorzertifikat, kein Lift, kein Lean, keine Änderung im Repository, kein Statuswechsel. Eine unabhängige Gegenlesung der strukturellen Erklärung und der Minimalträger-Zertifizierung ist erwünscht.

## 8. Reproduktion und Lieferumfang

Die ZIP-Datei enthält:

- `seed.json`: inhaltlich aus der Repo-Eingabe übernommener Kontrollzeuge, kompakt neu serialisiert; keine Behauptung bytegleicher Dateiformatierung.
- `search.py`, `checks.cpp`: deterministische Vier-Gewichts-Suche, lokale Rangtabellen, vollständige H-Verzweigung, harte GKS-Prüfung, direkte W/U-Ränge.
- `diagnose.py`: vollständige Minimalträger-Diagnose der 376 Überlebenden, echte verkürzte Schlupfformrechnung, 133 Q-Klassen, sämtliche Rang-3-Flats, expliziter gemeinsame-Linie-Stressraum.
- `verify.py`: Brute-Force-H-Gegenkontrollen, direkte verkürzte Fächerquotienten, sämtliche Flats für die beiden ausgewählten Zeugen, zusätzliche Schlupfformbasis.
- `run.log`, `run.jsonl`, `summary.json`, `diagnose.log`, `diagnosis.jsonl`, `diagnosis-summary.json`, `verify.log`, `verification.json`: die tatsächlichen Ausgaben der abgeschlossenen Läufe.
- `pass-*.json`: alle 376 GKS-Überlebenden im Eingabeformat des gekoppelten 27ers. Unter ihnen die beiden hervorgehobenen Zeugen `pass-234.json` und `pass-041.json`. `best-pass.json` ist der erste erreichte beste x-Wert (3), nicht ein besserer Block.

Ausführung in einem Verzeichnis mit den Dateien (Python 3, NumPy, Numba, C++-Compiler; C++-Rangtabellen verwenden BMI2):

```sh
g++ -O3 -march=native -shared -fPIC checks.cpp -o checks.so
OPENBLAS_NUM_THREADS=1 python -u search.py 500 > run.log
OPENBLAS_NUM_THREADS=1 python -u diagnose.py > diagnose.log
OPENBLAS_NUM_THREADS=1 python -u verify.py > verify.log
```

Der Zufallsgenerator ist explizit gesät. Die in Logs enthaltenen Zeiten sind Messwerte der konkreten Ausführung, kein Reproduktionskriterium. Alle Feldrechnungen sind exakt modulo 11; keine Fließkomma-Rangtoleranz. Bei den ZIP-Ausgaben werden zurückgewiesene Kandidaten durch ihre Ziehungsnummer und Filterstatistik dokumentiert; ihre vollständigen JSONs werden nicht gespeichert, können aber durch deterministischen Wiederlauf reproduziert werden. Die 376 neuen Kandidaten sind vollständig als JSON erhalten. Die Namen der ausgewählten JSON-Dateien enthalten keinen behaupteten Tensoralgorithmus.
