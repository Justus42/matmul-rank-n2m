Außerhalb der Stufen, ungeprüft, kein Status.

# (LR) bei überlappenden Relationen: Reparatur bis zum ersten offenen Pakettyp

**offen — Urteil (drei Sätze):** Teilfrage 1 schließt nicht allgemein; neben Astras Einrelationsfall lassen sich sämtliche Pakete mit höchstens vier Termen und auch bestimmte Pakete mit zwei unabhängigen Relationen rangbudgettreu reparieren. **hergeleitet (Prosa)** — Der erste von diesen Argumenten nicht erfasste Typ hat fünf Terme, drei unabhängige α-Richtungen und zwei überlappende Relationen; selbst bei beidseitig nichtverschwindenden Kreuzanteilen kann die gemeinsame Faktorrichtung beider Kreuzmatrixfamilien im selben Summanden liegen, so dass der andere Summand ein Rang-drei-Produktbasisproblem behält. **offen** — Es fehlt die unten präzisierte Reparatur dieses lokalen Rang-drei-Projektors unter den exakten Kerngleichungen; ich habe keinen Gegenzeugen zur Existenzlokalisierung und beginne Teilfrage 2 nicht.

**übernommen (Quelle) — Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`b43cfdf6eb94b9e0b0d2665303afc752e488f98b`](https://github.com/Justus42/matmul-rank-n2m/commit/b43cfdf6eb94b9e0b0d2665303afc752e488f98b), Merge PR #791. Auftrag `erkundung/steigung-fuenf/auftrag-chatgpt-lr-ueberlappend.md`.

## 1. Das exakte Budget gilt auch paketweise

**übernommen (Quelle)** — Astra, `openrouter/astra-biorthogonalitaet.md` §1 und §4: Die Rangkosten sind in den ursprünglichen drei Faktoren zu messen. Die Resttensoren $F_i$ entstehen durch Abziehen der vorgeschriebenen Rang-zwei-Terme vom jeweiligen Multiplikationstensor. Es gilt $F=F_1\oplus F_2$ in den beiden letzten Faktoren, bei gemeinsamem ersten Faktor. Ein Rahmen gibt eine Darstellung mit $n_i=6m_i-2\ell_i$ als lokalem Sollbudget und $n_1+n_2$ globalen Rang-eins-Termen. Eine neue lokale Darstellung von $F_i$ durch höchstens $n_i$ Rang-eins-Terme hat wegen der Split-Abflachung genau dieses Budget und liefert einen Rahmen. Neuetikettierung ist zulässig. Die gemeinsame erste Faktorrichtung darf nicht mit einer echten Dreifaktor-Direktsumme verwechselt werden.

**hergeleitet (Prosa)** — Für die folgende paketweise Analyse arbeite ich mit der Split-Abflachung, aber ausschließlich mit Spalten und Zeilen, die aus den Originalfaktoren stammen. Schreibe für einen globalen Rahmenterm $s$

$$\alpha_s=x_sy_s,\quad b_{si}=\operatorname{vec}B_{si},\quad c_{si}=\operatorname{vec}C_{si},$$

$$p_{si}=x_s\otimes b_{si},\qquad d_{si}=y_s\otimes c_{si}^{T}.$$

Die Vektorisierung des C-Faktors enthält die zur Spurpaarung passende Indexordnung. Die Schreibweise meint die volle lokale Split-Abflachung der Dimension $6m_i$; die Spalten liegen im komplementären Raum $V_i=K^2\otimes X_i$, und die Zeilen annullieren die Kernspalten. Die globalen Spalten $p_s$ und Zeilen $d_s$ erfüllen $d_s(p_t)=\delta_{st}$.

Sei $J$ ein kreuzsummenfreies Paket, $k=|J|$. Setze

$$D_i(J)=\sum_{s\in J}\alpha_s\otimes b_{si}\otimes c_{si},\qquad E_J=\sum_{s\in J}p_sd_s.$$

Die Kreuzsumme in den ursprünglichen Faktoren ist

$$\sum_{s\in J}\alpha_s\otimes(b_{s1}c_{s2}^T,b_{s2}c_{s1}^T)=0.\tag{1}$$

Die Umordnung der Tensorindizes in die Split-Abflachung ist bijektiv. Daher ist $E_J=E_1\oplus E_2$ blockdiagonal, wobei $E_i=\sum_{s\in J}p_{si}d_{si}$ die Split-Abflachung von $D_i(J)$ ist.

**hergeleitet (Prosa)** — Weil das Paket aus einer biorthogonalen Basis stammt, ist $E_J$ ein Projektor vom Rang $k$. Folglich sind auch $E_i$ Projektoren und

$$h_i:=\operatorname{rk}E_i,\qquad h_1+h_2=k.\tag{2}$$

Mehr noch: $\operatorname{im}E_i=\operatorname{span}_{s\in J}p_{si}$ und $\operatorname{row}E_i=\operatorname{span}_{s\in J}d_{si}$. Denn global sind Bild und Zeilenraum von $E_J$ die Spanns der ausgewählten Basisspalten und Dualzeilen; die Projektion einer blockdiagonalen Matrix auf eine Gruppe hat genau die entsprechende lokale Bild- bzw. Zeilenraumprojektion. Im Folgenden heißen diese beiden Räume $L_i(J)$ und $R_i(J)$ (nicht zu verwechseln mit den y-etikettierten Räumen).

**hergeleitet (Prosa)** — Jeder Rang-eins-Term mit Rang-eins-α hat Split-Rang eins. Eine lokale Darstellung von $D_i(J)$ benötigt also mindestens $h_i$ Terme dieses Typs. Insbesondere wäre eine Reparatur zum gemeinsamen Preis $k$ automatisch eine Reparatur mit genau $h_i$ Termen in jeder Gruppe. Der Preis ist nicht frei zwischen den beiden Gruppen verschiebbar. Diese Feststellung gilt nur für ein Paket aus einem vollständigen Rahmen, nicht für beliebige Relationen zwischen beliebigen Tensoren.

### 1.1 Wo die exakten Kerne eingehen

**hergeleitet (Prosa)** — Schreibe die Kernmatrizen in Gruppe $i$ als $(A_{it},B_{it},C_{it})$. Es gelten

$$B_{iu}C_{it}A_{iu}=\delta_{tu}I_2.\tag{3}$$

Für alle Rahmenterme gelten lokal die gemischten Gleichungen

$$B_{si}C_{it}x_s=0,\qquad y_sB_{it}C_{si}A_{it}=0.\tag{4}$$

Die globalen gemischten Gleichungen reduzieren sich wegen der getrennten Träger auf genau diese Gleichungen. In der Zeilenfassung aus der Begleitdatei (§3–4) entspricht die zweite Gleichung der Konikbindung nach dem eindeutigen Lift. Die Räume $L_i(J)$ und $R_i(J)$ liegen deshalb in den Annullatoren der lokalen Kernzeilen bzw. Kernspalten. Die Paarung zwischen ihnen ist nichtausgeartet, weil $E_i$ ein Projektor ist.

Wenn man $E_i$ als Summe von genau $h_i$ Produkten aus reinen Spalten und reinen Zeilen faktorisieren kann, gehören die neuen Faktoren zwangsläufig zu $L_i(J)$ bzw. $R_i(J)$: Die Ranggleichheit erzwingt beide Spanns. Damit bleiben (4) erhalten. Auch die Paarungen mit den anderen Paketen bleiben erhalten, da deren Projektoren global und, sofern kreuzsummenfrei, auch lokal paarweise orthogonal sind. Alternativ genügt am Ende Astras Argument über die lokale Tensoridentität, (3) und das exakte Budget. Das ist der Grund, weshalb eine lokale Faktorisierung des Paketprojektors hier tatsächlich eine Reparatur im Sinne von (LR) ergibt und nicht bloß eine gewöhnliche Matrix-Rangfaktorisierung ohne Konikbindung ist.

**hergeleitet (Prosa) — Charakteristik / Körpergröße:** (1)–(4) und das Projektorargument gelten über jedem Körper, insbesondere bei $2=0$. Keine Division durch die Paketgröße oder eine Spur von $I_2$ wird benutzt.

## 2. Zwei Reparaturregeln und kleine Pakete

### 2.1 Eine reine Seite genügt

**hergeleitet (Prosa)** — **Paketlemma P.** Sei $E_i$ ein lokaler Paketprojektor wie in §1. Ist entweder jeder Nichtnullvektor von $L_i(J)$ eine reine Spalte oder jeder Nichtnullvektor von $R_i(J)$ eine reine Zeile, dann lässt sich $D_i(J)$ mit genau $h_i$ Rang-eins-Termen lokal darstellen.

Ist beispielsweise $L_i(J)$ ganz rein, wähle aus den projizierten ursprünglichen Zeilen eine Basis von $R_i(J)$. Diese Zeilen sind rein und erfüllen (4). Wegen der nichtausgearteten Paarung gibt es eindeutig dazu duale Spalten in $L_i(J)$, die nach Voraussetzung rein sind. Die Summe der entsprechenden $h_i$ Produkte ist $E_i$: Sie wirkt identisch auf $L_i(J)$ und verschwindet auf dem Annullator von $R_i(J)$. Umkehrung der Split-Abflachung gibt die gewünschte Darstellung. Der andere Fall ist dual.

Anwendbar ist P insbesondere, wenn sämtliche nichtverschwindenden $b_{si}$ in derselben Faktorrichtung liegen (dann $L_i(J)\subset K^3\otimes Kb_i$), wenn sämtliche $c_{si}$ dieselbe Richtung haben, oder wenn alle $x_s$ bzw. alle $y_s$ des Pakets dieselbe Richtung haben. Die Kernannullierung ist dabei automatisch nach §1.1 erhalten; man behauptet nicht, dass der gesamte Umgebungsraum eines solchen Faktors die Kerngleichungen erfüllt.

**hergeleitet (Prosa)** — P ist keine Behauptung über beliebige Unterraumfamilien. Es benutzt die ursprünglichen Produktformen, die aus (3)–(4) stammenden gemischten Annullatoren und die Projektoreigenschaft aus der globalen Biorthogonalität. Die Wahl der neuen Etiketten erfolgt durch die dualen Faktoren. Die Konstruktion braucht keine zusätzliche rationale Richtung und gilt auch in Charakteristik 2.

### 2.2 Höchstens zwei erste Faktorrichtungen im linearen Spann

**hergeleitet (Prosa)** — Setze $a=\dim\operatorname{span}\{\alpha_s:s\in J\}$ und $d=k-a$ (Relationendimension; Wiederholungen mitzählen). Ist $a=1$, sind alle α proportional; damit sind beide Faktoren x und y jeweils fest, und P gilt auf beiden Summanden.

Ist $a=2$, gibt es zwei Möglichkeiten. Enthält die projektive Gerade der α-Matrizen mindestens drei verschiedene Rang-eins-Punkte, so liegt sie ganz in einer Regelfamilie der Rang-eins-Matrizen: Zwei unabhängige Rang-eins-Matrizen mit unabhängigen linken und unabhängigen rechten Faktoren haben jede Linearkombination mit beiden Koeffizienten ungleich null von Rang zwei (auf die beiden unabhängigen Richtungen beschränken). Der dritte Rang-eins-Punkt erzwingt daher eine gemeinsame linke oder rechte Richtung. Alle α teilen diese Richtung; P greift in beiden Gruppen.

Gibt es nur zwei verschiedene projektive α-Punkte, sind sie linear unabhängig. Gleichung (1) trennt sich nach den beiden Punkten, also in zwei kreuzsummenfreie Unterpakete mit konstantem α. Diese lassen sich getrennt mit P reparieren. Da die Unterpakete aus disjunkten Teilmengen der globalen Basis bestehen, summieren sich ihre Budgets genau.

**hergeleitet (Prosa)** — Damit sind alle Pakete mit $a\le2$ reparierbar, unabhängig von der Anzahl ihrer Relationen. Zusammen mit Astra §4 ($d=1$) sind insbesondere alle kreuzsummenfreien Pakete mit höchstens vier Termen erfasst. Bei $d=0$ gibt es keine nichtnull Kreuzmatrix: (1) erzwingt das einzeln. Ein Term mit beiden Kreuzanteilen null hat höchstens einen nichtnull Diagonalbeitrag; die globale Biorthogonalität schließt einen bloß außerdiagonalen Term aus. Solche Terme werden vorab getrennt behandelt.

**übernommen (Quelle)** — Für $d=1$ benutze ich Astras Reparatur §4: beide Kreuzfamilien liegen je in einer festen Richtung; wenn beide nichtnull sind, fixiert dies alle vier Faktorrichtungen, und die beiden lokalen α-Matrizen kosten zusammen höchstens vier Ränge, bei zwei oder drei Termen höchstens zwei. Bei einer verschwundenen Kreuzfamilie kostet jeder Diagonalbeitrag einzeln höchstens einen Rang. P gibt im vollen Rahmen dieselbe Budgetkontrolle bei festen Faktoren. Es wird keine neue Annahme an den Körper gemacht.

## 3. Zwei überlappende Relationen: was noch geht

**hergeleitet (Prosa)** — Sei jetzt $d=2$, und jeder Term im Paket habe einen nichtnull Kreuzanteil $z_s=(b_{s1}c_{s2}^T,b_{s2}c_{s1}^T)$. Wähle eine Basis $u,v$ des Relationenraums der α-Liste und schreibe $a_s=(u_s,v_s)\in K^2$. Aus (1) folgt koordinatenweise die Existenz linearer Abbildungen $T_{12},T_{21}$ mit

$$b_{s1}c_{s2}^T=T_{12}(a_s),\qquad b_{s2}c_{s1}^T=T_{21}(a_s).\tag{5}$$

Insbesondere $a_s\ne0$. Die $a_s$ spannen $K^2$. Für die beiden Kreuzfamilien gibt es also jeweils höchstens zwei unabhängige Matrizen; das ist eine Aussage über ihre linearen Spanns, nicht bereits über gemeinsame Faktoren.

### 3.1 Zwei Richtungen der Relationskoeffizienten: vollständige Reparatur

**hergeleitet (Prosa)** — Haben die $a_s$ genau zwei projektive Richtungen, so wähle Repräsentanten dieser zwei unabhängigen Richtungen. Die Identität $\sum_s\alpha_s\otimes a_s=0$ trennt sich in zwei Relationen, jede auf einer der Richtungsgruppen. In (5) ist $T_{ij}$ linear, also ist jede Gruppe für sich kreuzsummenfrei. Ihr Relationenraum hat Dimension eins: Je eine nichtnull Relation existiert auf beiden disjunkten Gruppen, und die Summe ihrer Relationendimensionen kann die Gesamtdimension zwei nicht überschreiten. Astra §4 repariert beide Pakete. Dieser Fall braucht keine neue Induktion über Relationen.

### 3.2 Mindestens drei Richtungen, beide Kreuzanteile an jedem Index nichtnull

**hergeleitet (Prosa)** — Nehme zusätzlich an, dass $b_{s1},b_{s2},c_{s1},c_{s2}$ für alle $s$ nichtnull sind. Wenn ein $T_{ij}$ Rang eins hat, liegen seine nichtnull Bilder in einer festen Rang-eins-Matrixrichtung; das fixiert beide beteiligten Faktorrichtungen. Hat $T_{ij}$ Rang zwei, ist es injektiv. Mindestens drei projektive $a_s$ liefern dann mindestens drei verschiedene Rang-eins-Punkte auf einer projektiven Geraden im entsprechenden rechteckigen Matrizenraum. Derselbe Rang-zwei-Einwand wie in §2.2 zeigt, dass diese Gerade eine gemeinsame linke oder rechte Faktorrichtung besitzt. Also gilt für jede Kreuzfamilie mindestens eine der Alternativen

$$\begin{array}{c|c}
T_{12}& b_{s1}\parallel b_1\ \text{für alle }s\quad\text{oder}\quad c_{s2}\parallel c_2\ \text{für alle }s\\
T_{21}& b_{s2}\parallel b_2\ \text{für alle }s\quad\text{oder}\quad c_{s1}\parallel c_1\ \text{für alle }s.
\end{array}\tag{6}$$

Hier bedeutet $\parallel$ dieselbe nichtnull projektive Richtung. Auch in größeren rechteckigen Matrizenräumen gilt der Rang-zwei-Einwand, indem man geeignete Links- und Rechtsinversen für zwei unabhängige Faktoren verwendet.

**hergeleitet (Prosa)** — Sobald man die festen Richtungen in (6) so wählen kann, dass jeder Summand mindestens eine feste Richtung erhält, greift P zweimal. Insbesondere geht dies, wenn eine Kreuzabbildung Rang eins hat, denn sie liefert je eine feste Richtung in beiden Gruppen. Gehen beide festen Richtungen aus (6) dagegen in dieselbe Gruppe, bekommt man nur dort P. Bei zwei Rang-zwei-Abbildungen ist das eine echte andere algebraische Möglichkeit. In der anderen Gruppe können sowohl die β- als auch die γ-Richtungen variieren. Das ist der nicht von P oder Astra §4 erfasste Fall.

**offen** — Die Zusatzannahme beidseitig nichtnull ist nicht harmlos. Wenn $T_{ij}$ Rang eins hat, kann es an einer projektiven Relationsrichtung verschwinden; dort lässt die Nullmatrix die sonst festgelegte Faktorrichtung frei. Dann folgt (6) für alle Terme nicht mehr. Die zwei-Richtungs-Zerlegung aus §3.1 bleibt gültig, aber für mindestens drei Richtungen ist auch dieser einseitige Fall nicht allgemein repariert. Einen Nullanteil isoliert zu projizieren und anschließend die duale Basis anzupassen, kann wieder die Produktform zerstören. Kein Rückgriff auf den falschen unveränderten Projektionsschluss aus dem Vorbericht.

**hergeleitet (Prosa) — Charakteristik / Körpergröße:** Die Argumente in §2–3 sind charakteristikfrei. Sie brauchen nur die vorhandenen projektiven Richtungen; insbesondere funktionieren sie bei $|K|=4$. Die Voraussetzung mindestens drei Richtungen ist ein Fallkriterium, keine Körpererweiterung.

## 4. Erster offener Pakettyp: fünf Terme und zwei Relationen

**hergeleitet (Prosa)** — Alle Pakete mit $k\le4$ sind nach §2 erfasst. Der kleinste Typ mit $d\ge2$, der weder $a\le2$ noch $d=1$ erfüllt, ist

$$k=5,\qquad a=3,\qquad d=2.\tag{7}$$

Das ist die kleinste offene Paketgröße *für die Reparaturmethode*, nicht die Größe eines Gegenbeispiels zu (LR). Im Folgenden präzisiere ich schon den beidseitig nichtnullen Fall aus §3.2, in dem die beiden festen Richtungen in Gruppe 2 liegen. Die übrigen Fälle mit Nullanteilen sind damit nicht stillschweigend abgedeckt.

### 4.1 Die konzentrierte Alternative zwingt lokale Ränge 3 und 2

**hergeleitet (Prosa)** — Seien $b_{s2}=\lambda_s b_2$, $c_{s2}=\mu_s c_2$ mit $\lambda_s,\mu_s\ne0$, und beide Kreuzabbildungen hätten Rang zwei. Dann gilt nach §1

$$h_2=\dim\operatorname{span}\{x_s\}=\dim\operatorname{span}\{y_s\}\le2.$$

Die beiden Gleichheiten folgen aus der Beschreibung von Bild und Zeilenraum: die Faktoren $b_2,c_2$ sind fest und alle Skalare nichtnull. $h_2=1$ würde alle x und alle y proportional machen und $a=1$ erzwingen. Folglich $h_2=2$, und (2) liefert $h_1=3$. Die α-Liste liegt in einem $2\times2$-Faktorraum und spannt darin einen dreidimensionalen Unterraum. Für Gruppe 2 ist P anwendbar; übrig bleibt exakt ein lokaler Projektor vom Rang drei in Gruppe 1.

**hergeleitet (Prosa)** — Normiere die beiden Abbildungen aus (5) in den festen Richtungen $b_2,c_2$:

$$T_{12}(a)=f(a)c_2^T,\qquad T_{21}(a)=b_2g(a)^T,$$

mit injektiven linearen Abbildungen $f:K^2\to K^{2m_1}$ und $g:K^2\to K^{3m_1}$. Die beiden Faktoren in Gruppe 1 lauten dann zwingend

$$b_{s1}=\mu_s^{-1}f(a_s),\qquad c_{s1}=\lambda_s^{-1}g(a_s).\tag{8}$$

Für die Diagonalbeiträge erhält man

$$D_1=\sum_{s=1}^{5}(\lambda_s\mu_s)^{-1}\alpha_s\otimes f(a_s)\otimes g(a_s),\qquad
D_2=\left(\sum_{s=1}^{5}\lambda_s\mu_s\alpha_s\right)\otimes b_2\otimes c_2.\tag{9}$$

Die zweite Summe kostet genau zwei Ränge. In der ersten Summe sind beide variierenden Faktoren an dieselben Relationskoeffizienten gebunden. Astras Schluss $D_1=D\otimes b\otimes c$ ist nicht mehr verfügbar. Die neue Struktur ist ein Paar von dreidimensionalen Spanns, die durch Produktvektoren der Form $x_s\otimes f(a_s)$ und $y_s\otimes g(a_s)^T$ erzeugt sind. Aus fünf Erzeugern lassen sich jeweils drei unabhängige wählen; dass eine Wahl gleichzeitig eine reine Dualbasis liefert, folgt daraus nicht.

### 4.2 Warum die Relationsgleichung allein die konzentrierte Alternative nicht ausschließt

**hergeleitet (Prosa) — Körpergröße:** Für einen rein symbolischen Test der Relationsgeometrie betrachte einen Körper mit mindestens fünf affinen Elementen (oder einen unendlichen Körper) und fünf verschiedene $t_s$. Die Matrizen $\alpha_s=(1,t_s,0)^T(1,t_s)$ haben Spann drei, und ihre Relationendimension ist zwei. Mit $\eta_s=\prod_{j\ne s}(t_s-t_j)^{-1}$ liefert Lagrange-Interpolation die beiden Relationen mit Koeffizienten $\eta_s$ bzw. $t_s\eta_s$ (die Momente bis Grad drei verschwinden). Also besitzen die $a_s=\eta_s(1,t_s)$ fünf verschiedene projektive Richtungen. Wählt man beliebige injektive $f,g$ und feste nichtnull $b_2,c_2$, so sind (5), (8) und die Kreuzsummen (1) formal mit beliebigen nichtnull $\lambda_s,\mu_s$ erfüllt. Keine gemeinsame Richtung in Gruppe 1 folgt aus (1) allein. Diese symbolische Beobachtung setzt keine Charakteristik voraus, benötigt aber die fünf affinen Punkte; sie ist ausdrücklich kein Rahmenzeuge über F₄. Über F₄ gibt es fünf projektive Punkte, doch wurde hier keine Projektivierung dieses Beispiels auf (3)–(4) oder auf Biorthogonalität kontrolliert.

**offen** — Dieser Test stellt nur fest, dass die Überlappungsgeometrie die konzentrierte Alternative nicht verbietet. Er erfüllt nicht nachgewiesenermaßen die vollständigen Rahmengleichungen mit exakten Kernen. Insbesondere ist weder ein nichtreparierbarer Rang-drei-Projektor noch ein Kernpaar ohne lokale Rahmen daraus hergeleitet. Die exakten Bedingungen dürfen bei der nächsten Implikation nicht weggelassen werden.

## 5. Der genau fehlende Satz

**offen — Paketlemma LR(5,2), konzentrierter Typ:** Gegeben seien zwei exakte Kerne (3) über $K$ mit $|K|\ge4$ und ein kreuzsummenfreies Fünferpaket eines vollständigen Konik-Rahmens. Seine α-Liste habe Spann drei, Relationsbasis $u,v$ und mindestens drei projektive Richtungen $[a_s]$. Alle vier lokalen Faktoren seien nichtnull, beide Kreuzabbildungen hätten Rang zwei, und die festen Richtungen lägen wie in §4.1 in Gruppe 2. Dann soll der Rang-drei-Projektor $E_1$ eine Produktfaktorisierung mit genau drei Termen in den ursprünglichen Faktoren besitzen; Neuetikettierung ist erlaubt.

**hergeleitet (Prosa)** — Die konkrete Form des fehlenden Schlusses lautet wie folgt. Setze

$$U=\operatorname{span}_{s}\{x_s\otimes f(a_s)\},\qquad D=\operatorname{span}_{s}\{y_s\otimes g(a_s)^T\}.$$

Diese Räume haben nach §4.1 Dimension drei und sind in der ursprünglichen Split-Paarung nichtausgeartet gepaart. Sie erfüllen wegen (4) die gemischten Annullierungsbedingungen. Gesucht sind $p'_j\in U$, $d'_j\in D$ für $j=1,2,3$ mit

$$p'_j=x'_j\otimes b'_j,\qquad d'_j=y'_j\otimes(c'_j)^T,\qquad d'_j(p'_k)=\delta_{jk}.\tag{10}$$

Genau dann ist $E_1=\sum_{j=1}^3p'_jd'_j$. Die drei neuen Terme und die zwei lokalen Terme aus Gruppe 2 reparieren das Paket bei Kosten fünf. Die reine Spalten- und Zeilenbasis muss sich nicht aus derselben Teilmenge der fünf alten Indizes ergeben. (10) ist deshalb wesentlich schwächer als eine geforderte Auswahl eines gemeinsamen Minors, aber stärker als bloße volle Spanns.

**hergeleitet (Prosa) — Nichtdegenerations- und Kernvoraussetzungen:** Für einen fixierten Kern und ein fixiertes Paket kann man die fehlende Implikation ohne eine Inversionsrechnung als System aufschreiben. Die Eingangsbedingungen sind (3), (4), (5), (7)–(8), die Relation $\sum_s\alpha_s\otimes a_s=0$ und

$$\sum_{i=1}^{2}y_sB_{ti}C_{si}x_t=\delta_{st}\qquad(1\le s,t\le5).\tag{11}$$

Die Kreuzsummen und (11) reichen bereits, um $E_J$ als blockdiagonalen Rang-fünf-Projektor zu erhalten. Für eine Behauptung nur über vollständige Rahmen ist zusätzlich vorauszusetzen, dass dieses Paket in einem Rahmen des exakten Kerns enthalten ist; (11) allein erzwingt keine Ergänzbarkeit des Restes. Im Ausgang stehen (10) oder, gleichwertig, die ursprüngliche Tensoridentität

$$\sum_{j=1}^{3}(x'_jy'_j)\otimes b'_j\otimes c'_j=D_1.\tag{12}$$

Wegen Rang drei der Split-Abflachung von $D_1$ folgt aus (12) mit drei Termen automatisch die Spanntreue und damit (10) sowie (4) für die neuen Faktoren. Umgekehrt folgt (12) aus (10) durch Umkehrung der Split-Abflachung. Für endliches K ist dies ein endliches Gleichungs- und Rangbedingungssystem; es ist nur aufgeschrieben, nicht ausgewertet.

**offen — Reichweite des fehlenden Satzes:** Eine Herleitung von LR(5,2) für die konzentrierte Alternative allein würde noch nicht die Fünferpakete mit einseitigen Nullanteilen oder größere Pakete mit mehreren Relationen erledigen. Der vollständige Reparatursatz müsste für jedes kreuzsummenfreie Paket eines exakten Rahmens die lokalen Faktorisierungen der $E_i$ mit genau $h_i$ reinen Paaren liefern (oder alternativ die gleichzeitige Reparatur aller Diagonalbeiträge zum Gesamtbudget ermöglichen). Ein Scheitern von (10) an einem tatsächlich auftretenden Paket wäre ein Gegenzeuge gegen die *paketweise* Reparatur, aber noch kein Gegenzeuge gegen das globale (LR): Andere Pakete dürften bei einer globalen Neuetikettierung mitrepariert werden. Diese beiden Aussagen sind strikt zu trennen.

## 6. Abbruch und Lesebasis

**hergeleitet (Prosa)** — Erreicht: die paketweise exakte Rangbilanz (2), die Reparatur bei einer vollständig reinen Seite, sämtliche Fälle mit α-Spann höchstens zwei, zwei Relationen auf getrennten Relationsrichtungen und die Zwei-Relationen-Reparatur mit auf beide Gruppen verteilten festen Faktorrichtungen unter den in §3.2 genannten Nichtnullvoraussetzungen. Die kleinste nicht abgedeckte Kombination von Termzahl und Relationendimension ist (7). Der Büschel-Sonderfall der Literaturdatei §1.2 und §2.3 motiviert die Beachtung des exakten Budgets, liefert aber nicht (10): Hier müssen zugleich zwei Produktformen erhalten werden, nicht nur die Diagonalisierbarkeit einer Matrix.

**offen** — Keine allgemeine Reparatur für zwei überlappende Relationen, kein Gegenbeispiel zur Existenzlokalisierung, keine Herleitung des allgemeinen (LR). Der kleinste genannte Typ ist die erste Grenze der vorliegenden Argumente; dass eine tatsächliche Instanz an (10) scheitert, ist nicht gezeigt. Der Gemini-Hinweis wurde für diese Herleitungen nicht benötigt und nicht geprüft; insbesondere wird weder eine Endomorphismus-Äquivalenz noch eine Erhaltung der Summanden behauptet. Teilfrage 2 nicht begonnen. Keine Suche, keine numerische Rechnung, kein Lean, keine Repo-Änderung.

**übernommen (Quelle) — Lesebasis am oben genannten Commit:**

- `erkundung/steigung-fuenf/auftrag-chatgpt-lr-ueberlappend.md` (ganz).
- `CLAUDE.md` (ganz).
- `erkundung/steigung-fuenf/openrouter/astra-biorthogonalitaet.md` (ganz).
- `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md` (§1, §2, §4).
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` (ganz).
- `erkundung/literatur/chatgpt-direktsummen.md` (§1.2, §2.3; nur zur Einordnung der Büschel-Analogie).

Die abschnittsweise freigegebenen Dateien wurden technisch zur Bestimmung der Abschnittsgrenzen abgerufen; inhaltlich verwendet wurden nur die freigegebenen Abschnitte. Keine gesperrte Datei oder zusätzliche Literatur geöffnet. Automatisch eingeblendete Zusammenfassungen früherer Projektgespräche waren verfügbar, wurden jedoch nicht als mathematische Lesebasis verwendet. Keine Subagenten oder Fremdmodell-Anfragen. Abbruchregel eingehalten.
