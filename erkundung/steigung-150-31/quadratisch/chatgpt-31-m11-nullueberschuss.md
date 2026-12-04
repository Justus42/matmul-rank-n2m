Außerhalb der Stufen, ungeprüft, kein Status.

# C31 · m=11, t=8: Nullüberschuss, Steigungskomponenten und Ω-Kopplung

## 0. Lesestand, Ergebnis und Abbruchpunkt

**offen** — Kein vollständiger allgemeiner Ranghaushalt fällt; der in C30 §2.4 bezeichnete Spezialfall mit vierzehn eindimensionalen Steigungsgruppen und einundzwanzig eindimensionalen a-Fasern fällt jedoch vollständig. Die eine für den Kompressionsweg noch fehlende Aussage ist (31.18): Die allgemeine gemischte Relations- und Graphstruktur müsste eine Steigungskomponente erzwingen, deren komprimierte Länge die allgemeine Ranguntergrenze unterschreitet. Für den Spezialfall ist das unten hergeleitet; für beliebige höhere lokale Dimensionen nicht. Ein vollständiges Gegenmodell zu dieser Aussage wird nicht beansprucht.

**übernommen (Quelle)** — Main beim Abruf: `6d53af868294d4166313068ba403f15cb1ef6fd3` (Stand nach dem bezeichneten Merge). Benutzt: `erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md` (C29), insbesondere §§1, 2.4–2.7, 3.2–3.3, 4; `chatgpt-30-m11-rohsteigungen.md` (C30), insbesondere §§1.2–1.6, 2.2–2.4 und 3; `erkundung/astra-lage-8/m10-fall1.md` (A8); `erkundung/steigung-150-31/uebergabe-chatgpt.md` (Übergabe), §§1.1, 5.1 und 7 (S2). Die zusätzliche kleine Ranguntergrenze in §1.4 ist die allgemeine, nicht an d=0 gebundene Ungleichung aus Übergabe §7. Die ausgeschlossenen Dateien wurden nicht aufgerufen. Derselbe generische Scherrahmen SC, FE, $2\ne0$, $F=F_0(z)$; keine Änderung der Normierung des Ausgangsverfahrens, kein Lean, keine Repository-Änderung. Die Teilverfahren in §1.4 sind Einschränkungen und lineare Kompressionen, keine Änderung des Rahmens zur erneuten Berechnung der Defektzahlen.

**hergeleitet (Prosa)** — In den für diese Rechnung verwendeten Eingängen (29.7)–(29.16), (29.23), (30.2), (30.5), (30.14)–(30.20) finde ich keinen weiteren algebraischen Fehler. Insbesondere wird (30.19) auf allen Teilmengen beachtet. Ein Vollaudit sämtlicher früherer Abschnitte ist nicht Gegenstand der Rechnung. Der neue Ausschluss verwendet über die Kapazitätszahlen hinaus die vollständige rechte Eingabe und die Injektivität der Ω-Ausgabe. Die allgemeine Kopplung wird in §2 als exakte Faktorisierung ausgeschrieben; sie zeigt, warum der Spezialfall trägt und an welcher Stelle der Schluss für höhere Faserdimensionen nicht mehr folgt.

## 1. Teil 1: Ausschluss des kubischen Spezialgraphen

### 1.1 Ausgangsraum und die lineare Auswertung an einer Kante

**übernommen (Quelle)** — C29 §1, §2.1; C30 §§1.1, 2.4: $m=11$, $r=54$, $t=8$, $\epsilon_C=0$, $|Y|=42$, $|\Omega|=12$, $\dim W=21$, $U=K'\cap F^\Omega=0$, $K''=K'\oplus F^\Omega$, $F^Y=W\oplus\beta W$. Der konstante rechte Eingaberaum ist $I=F_0^{11}$. Schreibe $p=p_\beta$, $Q(s,v)=sq-vp$, $D(s,v)=sA_0+vB_0$. Der rohe Graphraum auf Y heißt $W^0$, sein Graphoperator $\Gamma^0$. Die Matrix $X=(DQ)|_Y$ hat generischen Spaltenrang elf und ihre drei Koeffizientenräume erzeugen $C_J\subseteq W^0$. Alle Rohsteigungsgruppen sind gesättigt: $N_\theta=3k_\theta$, $\sum_\theta k_\theta=14$. Die rechte Kerneingabe auf Ω ist genau die direkte Summe der Gruppenkerne $(-v_\theta,s_\theta)\otimes E_\theta$ (C30 (30.2), (30.5)).

**übernommen (Quelle)** — C30 (30.14), (30.16), (30.20): Im hier zuerst behandelten Spezialfall gilt $k_\theta=1$ auf vierzehn Gruppen, $d_P=1$ auf einundzwanzig Faserpunkten. Die Gruppe θ besitzt genau drei nichtkollineare Punkte, auf jedem eine Stelle. Jede Faser P besitzt zwei Stellen verschiedener Steigungen. Alle vierzehn Eingabelinien $E_\theta$ sind verschieden. Wir betrachten den Graphen mit den Steigungen als Knoten und den a-Fasern als Kanten; Parallelkanten sind zugelassen, Schleifen ausgeschlossen. Jeder Knoten hat Grad drei. Wähle $0\ne e_\theta\in E_\theta$ konstant. Für θ sei $D_\theta(s,v)$ eine nichtnullige konstante Linearform mit Nullpunkt θ; jede Rohzeile $D_y$ der Gruppe θ ist ein Nichtnullvielfaches von $D_\theta$.

**hergeleitet (Prosa)** — Für eine Kante $P=\{\alpha,\beta\}$ besitzt $W_P^0$ eine konstante Basisspalte $G_P=(g_1,g_2)^t$. Beide Einträge sind nichtnull: Andernfalls hätte die Paarmatrix $[D_A G_P,D_B G_P]$ aus (29.14) eine Nullzeile. In dieser Basis ist $X_P(s,v)$ eine quadratische Zeile mit Werten in $I^*$. Der erste Eintrag von $G_P X_P$ ist durch $D_\alpha$ teilbar, der zweite durch $D_\beta$. Weil $g_1g_2\ne0$ und $D_\alpha,D_\beta$ nicht proportional sind, gilt exakt

$$ X_P(s,v)=D_\alpha(s,v)D_\beta(s,v)\,\ell_P,\qquad \ell_P\in I^*\text{ konstant}.\tag{31.1} $$

**hergeleitet (Prosa)** — Ist θ kein Endknoten der Kante P, so folgt aus $X_P(\theta)e_\theta=0$ und (31.1) sofort $\ell_P(e_\theta)=0$. Ist θ Endknoten, beispielsweise $\theta=\alpha$, so ist für die Stelle y der Gruppe α auf P die Zeile $Q_y(s,v)$ ein Nichtnullvielfaches von $D_\beta(s,v)\ell_P$. Wegen der Sättigung ist $Q_y(\alpha)e_\alpha\ne0$: Die zugehörige Zeile der quadratischen Identitätsfaktorisierung aus C30 §2.2 kann nicht null sein. Da $D_\beta(\alpha)\ne0$, folgt $\ell_P(e_\alpha)\ne0$. Ebenso für β. Damit steht die genaue Stützmatrix, nicht nur eine Schranke für ihre Zeilenanzahl, fest:

$$\boxed{\ell_P(e_\theta)\ne0\quad\Longleftrightarrow\quad\theta\in\{\alpha,\beta\}=P.}\tag{31.2}$$

**hergeleitet (Prosa)** — Die Funktionale $\ell_P$ spannen ganz $I^*$ auf. Denn (31.1) beschreibt alle Y-Spalten der Matrix X bei generischem z als nichtnullige zeilenweise Skalierungen dieser Funktionale; X hat Rang elf. Dies verwendet die volle Injektivität des rechten J-Eingaberaums, nicht bloß den Rang der auf Ω eingeschränkten Eingabe. (31.1) ist genau der Spezialfall von C29 (29.14)–(29.15) für $d_P=1$.

### 1.2 Die Relation zerfällt tatsächlich nach Graphkomponenten

**hergeleitet (Prosa)** — Bezeichne den Raum der linearen Relationen der vierzehn gewählten Eingabevektoren mit

$$ \mathcal D=\{(a_\theta)\in F_0^{14}:\ \sum_\theta a_\theta e_\theta=0\}. $$

**hergeleitet (Prosa)** — Er hat Dimension mindestens drei. Für jede Kante $P=\{\alpha,\beta\}$ erzwingt (31.2) die Gleichung

$$ \ell_P(e_\alpha)a_\alpha+\ell_P(e_\beta)a_\beta=0.\tag{31.3} $$

**hergeleitet (Prosa)** — Beide Koeffizienten sind nichtnull. Innerhalb einer zusammenhängenden Komponente bestimmt der Wert an einem Knoten sämtliche anderen Werte über die Kanten eines Spannbaums. Die Zyklen können zusätzliche Nullbedingungen erzwingen, aber keine weiteren Freiheitsgrade erzeugen. Also hat der lokale Raum der Lösungen von (31.3) höchstens Dimension eins. Jede Nichtnulllösung ist auf allen Knoten der betreffenden Komponente nichtnull.

**hergeleitet (Prosa)** — Wichtig ist, dass nicht nur die Kantenbedingungen, sondern die tatsächliche Relation nach Komponenten zerfällt. Sei $a\in\mathcal D$ und $\mathcal C$ eine Komponente. Setze $u_{\mathcal C}=\sum_{\theta\in\mathcal C}a_\theta e_\theta$. Für eine Kante innerhalb der Komponente gilt $\ell_P(u_{\mathcal C})=0$ nach (31.3); für eine Kante außerhalb gilt es nach (31.2). Da die $\ell_P$ ganz $I^*$ aufspannen, folgt $u_{\mathcal C}=0$. Somit

$$ \boxed{\mathcal D=\bigoplus_{\mathcal C}\mathcal D_{\mathcal C},\qquad \dim\mathcal D_{\mathcal C}\le1,\quad I_*:=\sum_\theta E_\theta=\bigoplus_{\mathcal C}I_{\mathcal C},\quad I_{\mathcal C}:=\sum_{\theta\in\mathcal C} E_\theta.}\tag{31.4} $$

**hergeleitet (Prosa)** — Ohne den Aufspannschritt für $I^*$ wäre der Schluss (31.4) nicht zulässig: Relationen könnten dann lediglich in den lokalen Auswertungen verschwinden, ohne dass die Teilsummen der Eingabevektoren null wären. Hier ist dieser mögliche Fehler ausgeschlossen.

**hergeleitet (Prosa)** — In einer Komponente mit $n_{\mathcal C}$ Knoten gibt es wegen Grad drei genau $3n_{\mathcal C}/2$ Kanten; $n_{\mathcal C}$ ist also gerade und mindestens zwei. Eine Komponente mit $\dim\mathcal D_{\mathcal C}=1$ hat mindestens vier Knoten. Denn auf zwei Knoten wären die beiden Eingabelinien identisch, was (30.20) verbietet. Mit vierzehn Knoten gibt es daher höchstens drei abhängige Komponenten. Da $\dim\mathcal D\ge3$, folgt Gleichheit, $\dim\mathcal D=3$, $\dim I_*=11$. Insbesondere ist $I_*=I$. Die drei abhängigen Komponenten haben die Knotengrößen 4,4,6 oder 4,4,4. Im letzteren Fall ist der Rest eine unabhängige Zweiknotenkomponente. Es bleiben exakt die beiden Verteilungen

$$\begin{array}{c|c|c}
(n_{\mathcal C})& (\dim\mathcal D_{\mathcal C})&(m_{\mathcal C}:=\dim I_{\mathcal C})\\\hline
(4,4,6)&(1,1,1)&(3,3,5)\\
(4,4,4,2)&(1,1,1,0)&(3,3,3,2)
\end{array}\tag{31.5}$$

**hergeleitet (Prosa)** — Kontrolle von (30.19) für alle Teilmengen, nicht nur für die ganze Knotenmenge: Für $\mathcal I$ eine Teilmenge der Knoten ist $b_{\mathcal I,P}=1$ genau dann, wenn beide Enden der Kante P in $\mathcal I$ liegen, sonst null. Sei $u(\mathcal I)$ die Zahl der ganzen abhängigen Komponenten, die in $\mathcal I$ enthalten sind. Nach (31.4) und dem vollen Träger jeder Komponentenrelation gilt $K_{\mathcal I}-e_{\mathcal I}=u(\mathcal I)$. Für die Zahl $i(\mathcal I)$ der inneren Kanten lautet (30.19) damit

$$3u(\mathcal I)\le i(\mathcal I)-\mathbf1_{i(\mathcal I)>0}.\tag{31.6}$$

**hergeleitet (Prosa)** — Diese Ungleichung ist für jede Teilmenge erfüllt: Bei $u=0$ ist die rechte Seite nichtnegativ; bei $u>0$ enthält jede vollständig eingeschlossene abhängige Komponente mindestens sechs Kanten, somit $i\ge6u$ und $i-1\ge3u$. Die reinen Überlappungszahlen schließen die Verteilungen (31.5) also noch nicht aus. Insbesondere wäre ein Ausschluss allein durch erneute Summation von (30.19) nicht gerechtfertigt.

### 1.3 Die Ω-Beiträge lassen sich nach Eingabekomponenten komprimieren

**hergeleitet (Prosa)** — Schreibe $T_{\rm out}$ für die konstante rohe Ausgabeabbildung. Aus $U=0$ folgt die Injektivität ihrer Einschränkung $T_\Omega$ auf $F_0^\Omega$: Die Normierungsmultiplikation $D_z$ erhält den Träger Ω, somit ist auch $C^{out}\cap F_0^\Omega=0$. Dies ist unabhängig von $b_g,c_V,h_K$. [C29 §1, §2.7; C30 §2.2.]

**hergeleitet (Prosa)** — Beschränke die rechte Eingabe auf $I_{\mathcal C}\oplus I_{\mathcal C}$ einer Komponente. An einer Y-Stelle außerhalb von $\mathcal C$ verschwinden beide rechten Koeffizientenformen auf $I_{\mathcal C}$: Nach (31.1) sind $q_y,p_y$ Vielfache des Funktionals $\ell_P$, das alle Eingabelinien dieser Komponente annulliert. An den Y-Stellen innerhalb von $\mathcal C$ liegen die Ausgabespalten nach der exakten Sättigung (30.15) in $F_0^3\otimes I_{\mathcal C}$. Auch das tatsächliche Matrixprodukt liegt in diesem Raum. Die Differenz zwischen dem Produkt und dem Y-Beitrag, also die Ω-Ausgabe, liegt folglich ebenfalls in $F_0^3\otimes I_{\mathcal C}$.

**hergeleitet (Prosa)** — Definiere $\mathcal A_{\mathcal C}\subseteq F_0^\Omega$ als lineare Spanne aller rohen Ω-Summandenwertvektoren bei beliebiger linker Eingabe und rechter Eingabe in $I_{\mathcal C}\oplus I_{\mathcal C}$, und $a_{\mathcal C}=\dim\mathcal A_{\mathcal C}$. Nach dem vorigen Absatz ist $T_\Omega(\mathcal A_{\mathcal C})\subseteq F_0^3\otimes I_{\mathcal C}$. Die Ausgaberäume zu verschiedenen Komponenten sind nach (31.4) direkt, und $T_\Omega$ ist injektiv. Daher

$$ \sum_{\mathcal C}\mathcal A_{\mathcal C}=\bigoplus_{\mathcal C}\mathcal A_{\mathcal C},\qquad \sum_{\mathcal C}a_{\mathcal C}\le12.\tag{31.7} $$

**hergeleitet (Prosa)** — Hieraus entsteht eine echte Kompression von bilinearen Verfahren, nicht nur eine Schätzung der Ausgabedimension. Wähle auf $\mathcal A_{\mathcal C}$ eine Menge $S_{\mathcal C}\subseteq\Omega$ von $a_{\mathcal C}$ Koordinaten, deren Restriktion $L_{\mathcal C}:\mathcal A_{\mathcal C}\to F_0^{S_{\mathcal C}}$ ein Isomorphismus ist (nichtnulliger Maximalminor einer Basismatrix). Für jeden tatsächlichen Ω-Wertvektor $w$ der eingeschränkten Eingaben gilt dann $T_\Omega(w)=T_\Omega L_{\mathcal C}^{-1}(w|_{S_{\mathcal C}})$. Jede ausgewählte Koordinate bleibt das Produkt zweier ursprünglicher linearer Eingabeformen, jetzt auf den eingeschränkten Eingaberaum bezogen. Nur ihre Ausgabespalte wird durch die lineare Rekonstruktion ersetzt. Somit gibt es für die Breite $m_{\mathcal C}$ ein Teilverfahren der Länge höchstens $3n_{\mathcal C}+a_{\mathcal C}$. Diese Rekonstruktion verwendet den Rang der Summandenwertspanne, nicht bloß den Rang beliebiger Ausgabespalten, und erhält deshalb den Rang-eins-Charakter jedes Terms.

### 1.4 Rangwiderspruch in beiden Komponentenverteilungen

**übernommen (Quelle)** — Übergabe §7, S2 und die unmittelbar folgende allgemeine Schranke: Für jedes bilineare Verfahren zu $\langle3,2,m'\rangle$ über einem Körper mit $2\ne0$ gilt unter der dortigen Herleitung $150m'\le31r'$. Diese allgemeine Ungleichung verlangt für das eingeschränkte Verfahren weder FE noch $d=0$ noch dieselben Defektzahlen. Sie wird hier als Quellenbaustein benutzt; keine neue Herleitung von S2 beansprucht.

**hergeleitet (Prosa)** — Für die Komponenten in (31.5) ergibt dies, mit exakter ganzzahliger Aufrundung:

| Marke | Komponente | Breite $m_{\mathcal C}$ | Y-Terme $3n_{\mathcal C}$ | $\lceil150m_{\mathcal C}/31\rceil$ | nötiges $a_{\mathcal C}$ |
|---|---|---:|---:|---:|---:|
| hergeleitet (Prosa) | vier Knoten, abhängig | 3 | 12 | 15 | ≥3 |
| hergeleitet (Prosa) | sechs Knoten, abhängig | 5 | 18 | 25 | ≥7 |
| hergeleitet (Prosa) | zwei Knoten, unabhängig | 2 | 6 | 10 | ≥4 |

**hergeleitet (Prosa)** — In der ersten Verteilung braucht die Summe der Ω-Kompressionsdimensionen mindestens $3+3+7=13$. In der zweiten braucht sie mindestens $3+3+3+4=13$. Beides widerspricht (31.7). Der Spezialfall mit $k_\theta=1$ auf vierzehn Gruppen und $d_P=1$ auf einundzwanzig Punkten ist damit ausgeschlossen, für jede der fünf Rangzeilen aus C29 §4.

**hergeleitet (Prosa)** — Einordnung der im Auftrag genannten übrigen Filter: (29.8) und (29.10) betreffen die Dimension bzw. die Konkurrenzzahl einzelner a-Fasern; sie sind zusätzliche Einschränkungen, die in (31.1)–(31.7) nicht abgeschwächt oder durch eine neue Konkurrenzannahme ersetzt werden. (29.23) unterscheidet dünne gute Blöcke nach $c_V$; der Kompressionswiderspruch benötigt keine dünne Faser und gilt auch ohne vollständiges (V1). Die volle Paarabbildung samt Drittminor-Rangbedingung wird in §2.2 zur unabhängigen, exakten Bestimmung der Kompressionsdimensionen benutzt. Ein Ausschluss bereits aus einer Teilmenge der verlangten Gleichungen schließt selbstverständlich auch ihr gemeinsames System aus. Insbesondere gibt es hier kein Modell, das alle (29.8)–(29.16), (29.23), die Drittminor-Rangbedingung und (30.19) realisiert.

## 2. Teil 2: exakte Kopplung der gesättigten Gruppen an die Ω-Zeilen und Grenze

### 2.1 Die linearen Quotienten der rohen J-Quadriken

**hergeleitet (Prosa)** — Dieser Abschnitt lässt die Bedingungen $d_P=1$, $k_\theta=1$ fallen. Es bleibt $t=8,\epsilon_C=0$, also die Sättigung aller Steigungsgruppen. Für jede Gruppe θ und jeden Eingabevektor $e\in E_\theta$ gilt wegen $X(\theta)e=0$ die komponentenweise Teilbarkeit durch $D_\theta$. Setze

$$ X(s,v)e=D_\theta(s,v)(s L_{\theta,0}e+v L_{\theta,1}e),\qquad Q(s,v)e|_\Omega=D_\theta(s,v)c_\theta(e).\tag{31.8} $$

**hergeleitet (Prosa)** — Dabei sind $L_{\theta,i}:E_\theta\to W^0$ und $c_\theta:E_\theta\to V$ konstante lineare Abbildungen. Die zweite Teilbarkeit folgt aus C30 (30.2): $Q(\theta)e$ ist ganz auf $Y_\theta$ getragen. Für die erste Aussage liegen die Quotientenkoeffizienten sogar in $C_J$, da die drei ursprünglichen Koeffizienten in diesem konstanten Unterraum liegen; Division durch die konstante Linearform drückt die beiden Quotientenkoeffizienten als konstante Linearkombinationen der drei Koeffizienten aus. Keine Ableitung in positiver Charakteristik wird zur Konstanz benötigt.

**hergeleitet (Prosa)** — Schreibe $D_\theta=a_\theta s+b_\theta v$, wobei diese beiden Skalare nicht mit den normierten Richtungen a,b verwechselt werden. Für $e\in E_\theta$ liefert (30.4) aus $C_0e=a_\theta L_{\theta,0}e$, $C_1e=a_\theta L_{\theta,1}e+b_\theta L_{\theta,0}e$, $C_2e=b_\theta L_{\theta,1}e$ den vollständigen Koeffizientenblock

$$\begin{array}{c|cc}&L_{\theta,0}&L_{\theta,1}\\\hline R_0&0&c_\theta\\ R_1&-c_\theta&0\end{array}\tag{31.9}$$

**hergeleitet (Prosa)** — Zum Nachvollziehen: $R(s,v)X(s,v)=0$ impliziert $R(s,v)(sL_{\theta,0}+vL_{\theta,1})=0$, also $R_0L_{\theta,0}=R_1L_{\theta,1}=0$ und $R_0L_{\theta,1}=-R_1L_{\theta,0}$. Aus $R_0C_1=q_\Omega$ oder $R_0C_2=-p_\Omega$ folgt mit mindestens einem der beiden Nichtnullskalare $a_\theta,b_\theta$ der Wert $c_\theta$. Damit funktioniert (31.9) auch an der unendlichen Steigung. Es wird nicht angenommen, dass $R_i$ auf dem ganzen W definiert oder V-wertig sind; nur $C_J$ wird gebraucht.

**hergeleitet (Prosa)** — Die entscheidende Verbindung zur vollen Ω-Zeile, einschließlich der gemischten Relationsdaten, entsteht aus C29 (29.15): Setze $A^Y(x)=\sum_i x_i A_i^Y$ für $x\in F_0^3$, mit $A_0^Y=1$. Teile die rohe Graphidentität für den Eingabevektor e durch $D_\theta$ und vergleiche die zwei Koeffizienten. Für alle θ, e und i=0,1,2 gilt

$$\boxed{\begin{aligned}
\Gamma^0(A_i^Y L_{\theta,0}e)&=A_i^{\rm roh}|_\Omega\,c_\theta(e),\\
\Gamma^0(A_i^Y L_{\theta,1}e)&=B_i^{\rm roh}|_\Omega\,c_\theta(e).
\end{aligned}}\tag{31.10}$$

**hergeleitet (Prosa)** — Die Gleichung (31.10) ist eine tatsächliche Kopplung von $E_\theta$ und sämtlichen Ω-Zeilen, nicht die bloße Zählung zweier verschiedener Inzidenzsysteme. Sie gilt auch für nicht vollständig gute Blöcke, weil sie aus den vollständigen Brent-Graphidentitäten (29.15) und nicht aus (V1) stammt. Die gemischten Relationen (29.3), (29.5), (29.8) sind in diesen Graphdaten weiterhin zu erfüllen; sie werden durch (31.10) nicht ersetzt.

### 2.2 Die gesättigte Gruppenbasis und die volle Paarabbildung

**hergeleitet (Prosa)** — Definiere die konstante Abbildung

$$\begin{aligned}
\mathcal B:\bigoplus_\theta(F_0^3\otimes E_\theta)&\longrightarrow W^0\oplus W^0,\\
x\otimes e\text{ in Gruppe }\theta&\longmapsto(A^Y(x)L_{\theta,0}e,\ A^Y(x)L_{\theta,1}e).
\end{aligned}\tag{31.11}$$

**hergeleitet (Prosa)** — Sie ist ein Isomorphismus. Dazu verwende die lokale lineare Wurzel-Auswertung $\mathrm{ev}:(W^0)^2\to F_0^Y$, die an einer Stelle y der Gruppe θ die Komponente $s_\theta(w_0)_y+v_\theta(w_1)_y$ nimmt. Auf einer Faser P hat ihre $2d_P\times 2d_P$-Matrix in der Basis $G_P$ die y-te Zeile $[s_\theta (G_P)_y\mid v_\theta (G_P)_y]$. Da $(s_\theta,v_\theta)$ proportional zu $(-B_{0,y},A_{0,y})$ ist, ist diese Matrix zeilenweise proportional zu $[-D_B G_P,D_A G_P]$, invertierbar nach (29.14). Die ganze Auswertung ist folglich bijektiv. [C22 (22.9)–(22.10); C29 §2.7.]

**hergeleitet (Prosa)** — Für y außerhalb der Gruppe θ ist $Q_y(s,v)e$ durch $D_\theta$ teilbar, also verschwindet die y-te Zeile des dividierten X bei der eigenen Nullstelle von $D_y$. Für y innerhalb der Gruppe gilt $D_y=d_y D_\theta$ mit $d_y\ne0$ und der dortige Wert des dividierten X ist $d_y Q_y(\theta)e$. Somit hat $\mathrm{ev}\,\mathcal B$ die Blockdiagonalform mit θ-Block

$$ x\otimes e\longmapsto (d_y P_y(x)Q_y(\theta)e)_{y\in Y_\theta}. $$

**hergeleitet (Prosa)** — Jeder Block ist eine invertierbare $3k_\theta\times3k_\theta$-Matrix genau nach der gesättigten Identitätsfaktorisierung C30 §2.2, (30.15)–(30.16). Damit ist $\mathcal B$ bijektiv (beide Seiten haben Dimension 42). Diese Rechnung erfasst auch mehrfache Steigungen innerhalb einer Faser, solange die lokalen Kapazitäten erfüllt sind.

**hergeleitet (Prosa)** — Schreibe $\mathcal C_0:\bigoplus_\theta E_\theta\to V$ für die Summe der Abbildungen $c_\theta$. Mit der rohen Paarabbildung $\mathcal L_{\rm roh}$ aus C29 §2.1 lautet (31.10) auf dem gesamten Raum exakt

$$\boxed{(\Gamma^0\oplus\Gamma^0)\,\mathcal B=\mathcal L_{\rm roh}\, (\operatorname{id}_{F_0^3}\otimes\mathcal C_0).}\tag{31.12}$$

**hergeleitet (Prosa)** — Bei $t=8$ ist $\mathcal L_{\rm roh}:V^3\to(F_0^\Omega)^2$ ein Isomorphismus (C29 §2.1, §4). Die vollständige dritte-Minor-Bedingung ist hierbei wesentlich: Der Kern der vollen Paarmatrix ist null, während der Zweiminerkern (29.12) noch Dimension vier besitzt; die Drittminor-Projektion ist nach C29 §4 ein Isomorphismus auf $F^\Omega/V$. Nur die Zweiminerbedingungen würden die nachfolgende exakte Rangrechnung nicht rechtfertigen. (31.12) koppelt die gesättigten Gruppen über die volle Paarmatrix, statt aus der bloßen Konkurrenzzahl (29.10) eine nicht hergeleitete Zuordnung von Ω- und Steigungszeilen zu folgern.

### 2.3 Allgemeine Steigungskomponenten und exakte Kompressionslänge

**hergeleitet (Prosa)** — Verbinde im allgemeinen Fall zwei verschiedene Steigungsgruppen, wenn sie einen a-Faserpunkt gemeinsam besitzen; die Zusammenhangskomponenten heißen wieder $\mathcal C$. Eine Faser kann jetzt mehr als zwei Gruppen treffen. Es gilt weiterhin: Für θ, das keine Stelle auf P besitzt, ist $X_P(s,v)|_{E_\theta}=0$ identisch. Denn der Quotient durch $D_\theta$ ist eine lineare Vektorform, die an allen lokalen Wurzel-Auswertungsstellen null ist; die invertierbare lokale Matrix aus §2.2 erzwingt null. Damit zerfallen tatsächliche Relationen zwischen verschiedenen Komponenten durch denselben Aufspannschluss wie in (31.4): Die partielle Eingabesumme hat X-Wert null auf allen P und ist wegen des generischen Spaltenrangs elf null. Es folgt $I_* = \bigoplus_\mathcal C I_{\mathcal C}$. Anders als in §1.2 folgt nicht $I_*=I$ und nicht eine höchstens eindimensionale Relation innerhalb einer Komponente.

**hergeleitet (Prosa)** — Setze für eine Komponente $K_{\mathcal C}=\sum_{\theta\in\mathcal C}k_\theta$, $m_{\mathcal C}=\dim I_{\mathcal C}$, $V_{\mathcal C}=q_\Omega I_{\mathcal C}+p_\Omega I_{\mathcal C}$. Dann ist $\dim W^0_{\mathcal C}=3K_{\mathcal C}/2$ (alle ihre Faserpunkte haben zusammen $3K_{\mathcal C}$ Stellen); insbesondere ist $K_{\mathcal C}$ gerade. Die rechte Kerneingabe auf Ω zerfällt nach (30.2),(30.5) in die direkten Gruppenräume. Wegen der direkten Eingabekomponenten hat ihr Schnitt mit $I_{\mathcal C}\oplus I_{\mathcal C}$ exakt Dimension $K_{\mathcal C}$. Also $\dim V_{\mathcal C}=2m_{\mathcal C}-K_{\mathcal C}$. Die Spanne der $c_\theta(E_\theta)$ für θ in dieser Komponente ist genau $V_{\mathcal C}$ nach (31.8).

**hergeleitet (Prosa)** — Die Abbildung (31.11) beschränkt sich für die Komponente auf einen Isomorphismus auf $(W^0_{\mathcal C})^2$, da die invertierbare Wurzel-Auswertung dort genau ihre gesättigten Gruppen isoliert. Aus (31.12) und der Injektivität der vollen Paarabbildung folgt

$$\begin{aligned}
\mathcal L_{\rm roh}(V_{\mathcal C}^3)&=(\Gamma^0 W^0_{\mathcal C})^2,\\
2\dim\Gamma^0 W^0_{\mathcal C}&=3\dim V_{\mathcal C}=3(2m_{\mathcal C}-K_{\mathcal C}).
\end{aligned}\tag{31.13}$$

**hergeleitet (Prosa)** — Der Ω-Summandenwertraum der auf $I_{\mathcal C}^2$ eingeschränkten Eingabe ist gerade $\sum_i A_i^{\rm roh} V_{\mathcal C}+B_i^{\rm roh} V_{\mathcal C}$, also nach der ersten Gleichung (31.13) genau $\Gamma^0 W^0_{\mathcal C}$. Außerhalb ihrer Komponente verschwinden die Y-Rechtsformen nach §2.3, und die Y-Ausgabespalten innerhalb der Komponente liegen in $F_0^3\otimes I_{\mathcal C}$ nach (30.15). Die Kompression aus §1.3 ist daher auch jetzt zulässig, selbst wenn $I_*$ nur ein Teilraum von I sein sollte. Sie liefert für die Breite $m_{\mathcal C}$ die Länge höchstens

$$\boxed{r_{\mathcal C}^{\rm kompr}=3K_{\mathcal C}+\dim\mathcal A_{\mathcal C}=3m_{\mathcal C}+\tfrac32K_{\mathcal C}.}\tag{31.14}$$

**hergeleitet (Prosa)** — Unabhängige Kontrolle des Spezialfalls unter Einbezug der vollen Paarabbildung: Für die Komponenten (Knotenanzahl, Eingabedimension) (4,3), (6,5), (2,2) ergibt (31.13) die exakten Ω-Spannendimensionen 3,6,3, also aus (31.14) die Längen 15,24,9. Jede Verteilung (31.5) enthält entweder die unmögliche Länge 24 bei Breite fünf oder die unmögliche Länge 9 bei Breite zwei. Dies ist derselbe Ausschluss wie §1.4, nun mit der Drittminor-Rangbedingung und dem ganzen Rohgraphen ausdrücklich in der Rechnung.

### 2.4 Wo die Verallgemeinerung scheitert: exakte lokale Gegenrechnung

**hergeleitet (Prosa)** — In §1.2 war die entscheidende zusätzliche Aussage die Eindeutigkeit der Relationsfortsetzung längs einer Kante. Sie beruhte auf dem eindimensionalen Quotientenraum (31.1). Diese Aussage kann man nicht allein mit (29.8), (29.14), (30.14), (30.16) für beliebige höhere Fasern ersetzen. Die folgende exakte lokale Rechnung zeigt den Unterschied. Sie ist eine Gegenkonfiguration zu der lokalen Fortsetzungsbehauptung, kein vollständiges Modell des Nullüberschusszweigs.

**hergeleitet (Prosa)** — Über $\mathbb Q$ wähle eine Faser mit $d_P=2$, vier verschiedenen Steigungen $\theta_i=[1:i]$ für $i=1,2,3,4$, jeweils eine Stelle. Setze $D_i=v-is$, $D_A=\operatorname{diag}(-1,-2,-3,-4)$, $D_B=I_4$ und

$$G=\begin{pmatrix}1&0\\0&1\\1&1\\1&2\end{pmatrix},\qquad E=[G,\operatorname{diag}(1,2,3,4)G]=\begin{pmatrix}1&0&1&0\\0&1&0&2\\1&1&3&3\\1&2&4&8\end{pmatrix}.\tag{31.15}$$

**hergeleitet (Prosa)** — $\det E=5$, $\det[D_A G,D_B G]=5$. Somit ist die direkte Paarzerlegung der Faser vorhanden. Der Raum $Q_P$ aus (29.14) ist der Kern der 4×6-Matrix

$$M=\begin{pmatrix}1&0&1&0&1&0\\0&1&0&2&0&4\\1&1&3&3&9&9\\1&2&4&8&16&32\end{pmatrix},\qquad \dim\ker M=2.$$

**hergeleitet (Prosa)** — Sei $Z_i(s,v)=s z_{i,0}+v z_{i,1}$ die eindeutige lineare Zweiervektorform, deren i-te lokale Wurzel-Auswertung eins ist und deren drei andere Wurzel-Auswertungen null sind. Ihre Koeffizientenspalten sind die Spalten von $E^{-1}$:

$$5E^{-1}=\begin{pmatrix}8&2&-4&1\\-2&7&6&-4\\-3&-2&4&-1\\1&-1&-3&2\end{pmatrix}.$$

**hergeleitet (Prosa)** — Setze $X_i=D_i Z_i\in Q_P$. Die Spaltenmatrix ihrer quadratischen Koeffizienten, mit Stapelreihenfolge $s^2,sv,v^2$ und jeweils zwei Komponenten, ist

$$5X_{\rm coeff}=\begin{pmatrix}
-8&-4&12&-4\\2&-14&-18&16\\11&6&-16&5\\-3&9&15&-12\\-3&-2&4&-1\\1&-1&-3&2
\end{pmatrix}.\tag{31.16}$$

**hergeleitet (Prosa)** — Direkte Matrixmultiplikation ergibt $M X_{\rm coeff}=0$, $\operatorname{rk}X_{\rm coeff}=2$. Der Kern besitzt die Basis

$$ (2,-1,1,0)^t,\qquad (-1,1,0,1)^t.\tag{31.17}$$

**hergeleitet (Prosa)** — Diese Ränge, Determinanten und Kernspalten wurden mit exakter rationaler SymPy-Arithmetik berechnet. Man kann die Eingabelinien in diesem lokalen Zweierraum als $e_1,e_2,-2e_1+e_2,e_1-e_2$ wählen und die Abbildung durch ihre ersten beiden Spalten in (31.16) definieren. Alle vier Linien sind verschieden. Für jede Steigung ist die entsprechende X-Spalte an ihrer eigenen Wurzel null, und nach Division durch $D_i$ ist gerade ihre lokale Wurzelzeile nichtnull. Die Kapazitäten $n_{\theta P}=1\le k_\theta=1$ und $1\le d_P=2$ sind erfüllt; $d_P=2$ liegt auch innerhalb der regulären Faserdimension aus (29.8). Hier existieren jedoch zwei unabhängige lokale Relationen, jede mit einer Nullkomponente, obwohl alle vier Gruppen an derselben Faser zusammentreffen. Die Fortsetzungsaussage aus (31.3)–(31.4) innerhalb einer Komponente folgt daher nicht aus dem lokalen Paar- und Quadrikmodell. Insbesondere darf eine Faser der Dimension zwei nicht ohne weiteren Satz in zwei voneinander unabhängige eindimensionale Kanten zerlegt werden.

**offen** — Die Gegenrechnung erfüllt nicht beanspruchtermaßen die vollständigen globalen Bedingungen: Es sind weder 42 Y- und zwölf Ω-Stellen mit vollem Θ-Rang konstruiert, noch eine globale gemischte Matrix $\mathscr R$ mit ihren Momentgleichungen und Ranglisten, noch alle Teilmengenbedingungen (30.19) für einen vollständigen Haushalt. Insbesondere ist die lokale Vierergruppe kein Gegenmodell zur globalen Ausschlussbehauptung. Sie lokalisiert lediglich den Verlust des eindeutigen Relationsfortsetzungsschritts. Ein Modell, das sämtliche globalen Bedingungen erfüllt und dennoch die benötigte Komponentenaussage verletzt, ist hier nicht gefunden.

### 2.5 Eine fehlende Aussage, nicht eine neue Liste von Filtern

**offen** — Die exakte Ω-Kopplung (31.12) ist hergeleitet und liefert (31.14) für jede abgeschlossene Steigungskomponente. Sie ersetzt die reine Inzidenzzählung, liefert aber noch keine ausreichende globale Zerlegung der Eingabelinien bzw. Eingaberäume. Präzise genügt für den hier verfolgten Weg folgende eine Aussage über das noch nicht ausgeschlossene globale System:

$$\boxed{\text{Es existiert eine Steigungskomponente }\mathcal C\text{ mit }3m_{\mathcal C}+\tfrac32 K_{\mathcal C}<\left\lceil\tfrac{150m_{\mathcal C}}{31}\right\rceil.}\tag{31.18}$$

**offen** — Gesucht wäre dieser Zwang aus der vollständigen gemischten Relationsmatrix (29.3)–(29.10), den Graphgleichungen (29.15)–(29.16), der vollen Paarabbildung, (29.23) und allen Überlappungsbedingungen. (31.18) ist hier ausdrücklich ein hinreichendes Ziel, nicht eine behauptete notwendige Eigenschaft beliebiger Zerlegungen. Im Spezialgraphen gilt es durch (31.5). Im allgemeinen System kann die eine nicht getrennte Komponente mit $K_{\mathcal C}=14$, $m_{\mathcal C}=11$ durch die Kompressionsrechnung allein nicht ausgeschlossen werden: Ihre Länge in (31.14) ist 54 und $\lceil1650/31\rceil=54$. Die lokale Rechnung (31.15)–(31.17) erklärt, warum man nicht einfach die frühere höchstens eindimensionale Fortsetzung voraussetzen darf. Es fehlt ein globaler Strukturzwang aus $\mathscr R$ und dem Ω-Graphen, nicht eine weitere Summation der schon vorhandenen Kapazitätszahlen.

## 3. Abbruch, Status und Quellen

**hergeleitet (Prosa)** — Teil 1 ist abgeschlossen im ausdrücklich vorgegebenen Spezialfall. Teil 2 liefert die genaue Faktorisierung (31.12) und die Kompression (31.14), jedoch nicht den für einen allgemeinen Haushalt nötigen Zwang (31.18). Gemäß Abbruchregel wird daher Teil 3 nicht als weitere Suche nach bloßen notwendigen Bedingungen ausgeführt. Die Spezialfallausschlüsse gelten für alle fünf Ranghaushalte mit $t=8,\epsilon_C=0$ und auch für $h_K=12,l=0$. Keiner dieser fünf allgemeinen Haushalte wird als ausgeschlossen bezeichnet. Insbesondere bleiben höhere lokale Faserdimensionen oder größere Gruppen-Eingabedimensionen zu behandeln. Die Fälle $t=9,10$ und $\epsilon_C=1$ sind außerhalb dieses Auftrags.

**übernommen (Quelle)** — Fundstellen am Main-SHA aus §0: `chatgpt-29-m11-zweites-tupel.md`, §1 (29.1), §2.1 (volle Paarabbildung), §§2.4–2.5 (29.7)–(29.11), §§2.6–2.7 (29.12)–(29.16), §3.3 (29.21)–(29.23), §4 (Rangliste und Drittminor-Isomorphismus); `chatgpt-30-m11-rohsteigungen.md`, §§1.1–1.4 (30.1)–(30.8), §2.2 (30.15)–(30.16), §2.3 (30.17)–(30.20), §2.4 (30.21)–(30.22), §3 (Aufgabenstellung für die fehlende Kopplung); `erkundung/astra-lage-8/m10-fall1.md`, insbesondere rechte Eingabe und Sättigungsbudget; `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §§1.1, 5.1 und 7 (S2, allgemeine Schranke). C22 (22.9)–(22.10) wird in der ausgeschriebenen Fassung C29 (29.14) benutzt. Keine ausgeschlossenen Dateien aufgerufen. Kein Lean, keine Repo-Änderung, kein Feldstichprobenlauf; die kleine rationale Matrixrechnung ist keine vollständige Suche.

| Marke | t | $h_K$ | $(b_g,c_V)$ | $\epsilon_C$ | Ergebnis |
|---|---:|---:|---|---:|---|
| hergeleitet (Prosa) | 8 | 11 oder 12 | alle fünf Zeilen | 0 | Spezialfall $14\times k_\theta=1$, $21\times d_P=1$ ausgeschlossen durch (31.5)–(31.7) und S2; Kontrolle (31.13)–(31.14). |
| offen | 8 | 11 | (0,2) | 0 | Allgemein offen; (31.18) aus der vollen Kopplung fehlt. |
| offen | 8 | 11 | (1,1) | 0 | Allgemein offen; derselbe fehlende Strukturzwang. |
| offen | 8 | 11 | (2,0) | 0 | Allgemein offen; derselbe fehlende Strukturzwang, (29.23) bleibt zusätzlich in Kraft. |
| offen | 8 | 12 | (0,1) | 0, $l=0$ | Allgemein offen; derselbe fehlende Strukturzwang. |
| offen | 8 | 12 | (1,0) | 0, $l=0$ | Allgemein offen; derselbe fehlende Strukturzwang, (29.23) bleibt zusätzlich in Kraft. |
