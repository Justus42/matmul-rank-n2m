Außerhalb der Stufen, ungeprüft, kein Status.

# Ausschluss der Gleichheitsfamilie ρ = 5, δ = 0 bei ⟨4,2,m⟩

## 0. Ergebnis und Reichweite

**[hergeleitet] Satz.** Für jeden Körper $K$ und jedes $m\ge8$ kann ein Verfahren der Länge $6m+1$ für $\langle4,2,m\rangle$ in der beschriebenen generischen Normalform kein Profil mit $\rho=5,\delta=0$ besitzen. Der Beweis verwendet (Br) mittelbar durch (SN), $(S_y)$ und (QS), ferner die Mehrkernschranke $(P_s)$ sowie die Rangbudgets (1) und (S). Es ist kein neuer direkter Einsatz von (R) erforderlich.

**[hergeleitet]** Der neue Hebel ist die Kommutativität der Rückkehrprodukte im fünfdimensionalen Quotienten $Y/D$. Sie liefert einen mindestens $s-d$-dimensionalen Unterraum im Kern der auf diesen Quotienten reduzierten alternierenden Augmentation $H$, wobei $d$ die Dimension eines zweiten, inneren Kerns ist. Das Yang-Budget und (S) erzwingen $d\ge s-3$. Sobald $s\ge4$, widerspricht der Quadrikenschluss nach Verkürzung diesem inneren Kern. Für $s=3$ schließt die Gleichheit in der Sternabschätzung den verbleibenden Fall aus.

**[offen]** Der Beweis ist noch nicht unabhängig gegengelesen. Er schließt nur die verlangte Profilfamilie aus, nicht die gesamte hypothetische Länge. Teilfrage 2 entfällt, da Teilfrage 1 vollständig geschlossen wird.

## 1. Lesestand und Eingänge

**[übernommen (Quelle: Abstieg §1, Gesamtfassung §§2–4)]** Repo `Justus42/matmul-rank-n2m`, fixierter Lesestand `fef2a9f83e1770a636088250ce1951c0042231ac`, Abruf 14.12.2026. Die vier angeforderten Dateien wurden an diesem Commit gelesen (Abstieg §1; Gesamtfassung §§2–4; Lesenotiz insbesondere „Neue Schnittstelle“; Mehrkernbericht). Die rechteckige Reichweite der Identitäten wird wie im Abstieg §1 und in der Aufgabenstellung übernommen. Keine neue Analyse des Formats mit $m=5$.

**[übernommen (Quelle: Abstieg §1, Gesamtfassung §§2–4)]** Sei $F=K(z)$ mit $z$ transzendent, $X=F^4$, $Y=F^m$, $r=6m+1$. Die ursprünglichen Faktoren stammen aus einem hypothetischen Verfahren über $K$. Mit $p=(1,z)$, $v=(-z,1)^T$ und $W(c)=\sum_t c_t C_t$ seien

$$
a(x)_t=\alpha_t(xp),\qquad b(y)_t=\beta_t(vy^T),\qquad \Psi(x,y)=a(x)\odot b(y).
$$

Die Brent-Identität ist

$$
W((\alpha_t(xq)\beta_t(wy^T))_t)=(qw)xy^T.\tag{Br}
$$

Für einen generischen Basispunkt $x_0$ ist $u=a(x_0)$ eine koordinatenweise Einheit. Setze $J=u\odot b(Y)$, $Q=\ker W/J$ und $F_x(y)=\Psi(x,y)\bmod J$. Ergänze $x_0$ um $x_1,x_2,x_3$ mit generisch maximalrangigem $F_1=F_{x_1}$; schreibe auch $F_i=F_{x_i}$ für $i=2,3$. Setze

$$
D=\bigcap_{i=1}^3\ker F_i,\qquad
\rho=\operatorname{rk} F_1,\qquad
\delta=\dim(F_2(\ker F_1)+F_3(\ker F_1)).
$$

Die relevanten Rangabbildungen sind

$$
\begin{aligned}
L(u_1,u_2,u_3)&=F_1u_1+F_2u_2+F_3u_3,\\
H(p_1,p_2,p_3)&=(F_2p_1+F_3p_2,-F_1p_1+F_3p_3,-F_1p_2-F_2p_3),\\
l&=\operatorname{rk}L,\qquad h=\operatorname{rk}H.
\end{aligned}
$$

**[übernommen (Quelle: Abstieg §1, Gesamtfassung §3)]** Yangs Gleichung (1) und die Sternabschätzung (S) lauten hier

$$
\rho\le l\le m+1,\qquad h\le l+3,\qquad 2h\ge3\rho+l+2\delta.\tag{1,S}
$$

Der gemeinsame Kern ist bei $\delta=0$ gleich $\ker F_1$. (SN) sichert die Injektivität von $a,b$ und die Nichtentartung der Produkte. Für $y\in D$ gibt es die eindeutig bestimmte Rückkehrabbildung $E_y:X\to Y$, mit $E_0=0$, linear in $y$, so dass

$$
b(E_y x)=\mu_y\odot a(x),\qquad \mu_y=b(y)\oslash u,\qquad E_y x_0=y.\tag{S_y}
$$

**[übernommen (Quelle: Gesamtfassung §4; Abstieg §1)]** (Br) liefert die Identitäten (8) und daraus die polare Rückkehridentität

$$
W((\partial\mu_y)\odot a(x)\odot a(x'))=-x'(E_y x)^T-x(E_y x')^T.\tag{R}
$$

Für jeden $0\ne y\in D$ ist infolgedessen die gewichtete Auswertung

$$
\operatorname{Sym}^2 X\longrightarrow F^r,\qquad xx'\longmapsto\mu_y\odot a(x)\odot a(x')\tag{QS}
$$

injektiv. Dies gilt auch in Charakteristik 2. Die Herleitung von (QS) aus (R), den aktiven Formen und der Injektivität von $E_y$ wird nicht neu bewiesen; sie ist ein ausdrücklich übernommener Eingang. Im Folgenden wird keine zusätzliche Ableitung von normalisierten Faktoren verwendet.

**[übernommen (Quelle: Mehrkernbericht §2, Lesenotiz „Neue Schnittstelle“)]** Mit $\mathcal A=a(X)\oslash u$, $\mathcal B=b(Y)$ gilt $\mathbf1\in\mathcal A$, $\mathcal A\odot b(D)\subseteq\mathcal B$. Das Produkt von Teilräumen bedeutet den linearen Spann aller koordinatenweisen Produkte. Für $s=\dim D\ge2$ gilt

$$
\dim(\mathcal A\odot b(D))\ge s+5.\tag{P_s}
$$

## 2. Ausschluss: Reduktion auf den fünfdimensionalen Quotienten

**[hergeleitet]** Nehme im gesamten restlichen Beweis $\rho=5,\delta=0,m\ge8$ an. Dann ist $s=m-5\ge3$ und $(P_s)$ ergibt

$$
\mathcal A\odot b(D)=\mathcal B,\qquad Y=\sum_{y\in D}E_y(X).\tag{G}
$$

Die zweite Gleichheit folgt aus $(S_y)$ und der Injektivität von $b$. Aus (1,S) erhält man

$$
15+l\le2h\le2l+6,\quad l\ge9,\quad h\ge12.\tag{B}
$$

**[hergeleitet]** Setze $U=Y/D$, mit Quotientenabbildung $\pi:Y\to U$. Es gilt $\dim U=5$. Da $D\subseteq\ker F_i$, existieren eindeutig $f_i:U\to Q$ mit $F_i=f_i\pi$. Insbesondere ist $f_1$ injektiv, da $D=\ker F_1$. Für $i=1,2,3$ definiere die linearen Abbildungen

$$
G_i:D\to U,\qquad G_i(y)=\pi(E_y x_i).
$$

Die Linearität folgt aus $(S_y)$ und der Injektivität von $b$. Aus (G) und $E_y x_0=y\in D$ folgt

$$
U=G_1(D)+G_2(D)+G_3(D).\tag{Gspan}
$$

**[hergeleitet] Lemma (Kommutative Kopplung).** Für jedes $y\in D$ und alle $i,j\in\{1,2,3\}$ gilt

$$
f_iG_j(y)=f_jG_i(y).\tag{C}
$$

**[hergeleitet] Beweis.** In $Q$ gilt wegen $(S_y)$

$$
f_iG_j(y)=F_i(E_y x_j)
=[a(x_i)\odot b(E_y x_j)]
=[\mu_y\odot a(x_i)\odot a(x_j)].
$$

Die rechte Seite ist symmetrisch in $i,j$. Es wird keine möglicherweise verschwindende Produktkoordinate dividiert. $\square$

## 3. Innerer Kern und alternierende Augmentation: Ausschluss für m ≥ 9

**[hergeleitet]** Definiere den inneren Kern

$$
D_0=\bigcap_{i=1}^3\ker G_i
=\{y\in D:E_y(X)\subseteq D\},\qquad d=\dim D_0.
$$

Die zweite Beschreibung gilt, weil $E_y x_0=y$ und $x_0,x_1,x_2,x_3$ eine Basis bilden. Äquivalent ist $\mathcal A\odot b(y)\subseteq b(D)$. Insbesondere hängt diese Bedingung nicht von der Wahl der Ergänzungsbasis ab (bei festem $x_0$).

**[hergeleitet] Lemma (H-Kern).** Es gilt $s-d\le15-h$, insbesondere $d\ge s-3$.

**[hergeleitet] Beweis.** Da alle $F_i$ auf $D$ verschwinden, faktorisiert $H$ durch die surjektive Abbildung $\pi^3:Y^3\to U^3$. Die induzierte Abbildung ist

$$
\widetilde H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).
$$

Sie hat denselben Rang $h$ wie $H$, also $\dim\ker\widetilde H=3\dim U-h=15-h$. Betrachte die lineare Abbildung

$$
\Gamma:D\to U^3,\qquad \Gamma(y)=(G_3(y),-G_2(y),G_1(y)).
$$

Direktes Einsetzen liefert

$$
\widetilde H\Gamma(y)=(f_2G_3(y)-f_3G_2(y),-f_1G_3(y)+f_3G_1(y),f_1G_2(y)-f_2G_1(y))=0
$$

nach (C). Die Abbildung $\Gamma$ hat exakt den Kern $D_0$, also Rang $s-d$. Folglich

$$
s-d\le15-h\le3
$$

nach (B). Damit ist $d\ge s-3$ gezeigt. Die Vorzeichen entsprechen exakt der übernommenen alternierenden Augmentation; auch in Charakteristik 2 ist die Rechnung gültig. $\square$

**[hergeleitet] Lemma (quadratische Verkürzung).** Falls $d>0$, gilt

$$
\dim(\mathcal A^2\odot b(D_0))\ge d+9,\tag{Qshort}
$$

wobei $\mathcal A^2=\mathcal A\odot\mathcal A$.

**[hergeleitet] Beweis.** Setze $V=\mathcal A^2\odot b(D_0)$. Da $\mathbf1\in\mathcal A$, gilt $b(D_0)\subseteq V$. Wähle $d-1$ Koordinaten $Z$, auf welche $b(D_0)$ surjektiv projiziert (für $d=1$: $Z=\varnothing$). Solche Koordinaten existieren nach der Injektivität von $b$ und der Rang-Majorantenbeschreibung einer Matrix über $F$. Genauer: Eine Matrix für eine Basis von $b(D_0)$ hat Rang $d$ und damit $d$ unabhängige Zeilen, von denen $d-1$ gewählt werden. Die Projektion auf $Z$ ist dann auch auf $V$ surjektiv. Ihr Kern in $b(D_0)$ ist eindimensional; wähle $0\ne y\in D_0$ mit $b(y)|_Z=0$.

**[hergeleitet]** Die aus (QS) bekannte zehn-dimensionale Bildmenge ist genau $u\odot(\mathcal A^2\odot b(y))$: Denn für alle $x,x'\in X$ gilt

$$
\mu_y\odot a(x)\odot a(x')=u\odot b(y)\odot(a(x)\oslash u)\odot(a(x')\oslash u).
$$

Multiplikation mit der Einheit $u$ ist ein Isomorphismus; daher $\dim(\mathcal A^2\odot b(y))=\dim\operatorname{Sym}^2 X=10$. Alle diese Produkte verschwinden auf $Z$ und liegen in $V$. Folglich hat der Kern der Projektion auf $Z$ in $V$ Dimension mindestens zehn, und

$$
\dim V\ge(d-1)+10=d+9.
$$

Dies beweist (Qshort). $\square$

**[hergeleitet]** Nach der Definition von $D_0$ gilt $\mathcal A\odot b(D_0)\subseteq b(D)$, somit

$$
\mathcal A^2\odot b(D_0)\subseteq\mathcal A\odot b(D)=\mathcal B.
$$

Ist $m\ge9$, so ist $s=m-5\ge4$ und das H-Kern-Lemma liefert $d\ge s-3\ge1$. Damit darf (Qshort) angewandt werden und ergibt den Widerspruch

$$
\boxed{m=\dim\mathcal B\ge d+9\ge(s-3)+9=s+6=m+1.}
$$

Die ganze Familie $\rho=5,\delta=0$ ist damit für $m\ge9$ ausgeschlossen, ohne Fallunterscheidung nach $l,h$.

## 4. Grenzfall m = 8: Sternwiderspruch

**[hergeleitet]** Hier ist $s=3$, $\dim U=5$, und (B) mit $l\le m+1=9$ erzwingt $l=9$, $h=12$. Der vorherige Ansatz garantiert nur $d\ge0$, nicht $d>0$. Tatsächlich würde $d>0$ bereits nach (Qshort) gegen $\dim\mathcal B=8$ verstoßen. Wir benutzen nun die Gleichheit in der Sternabschätzung. Der folgende Beweis benötigt keine Voraussetzung über $d$.

**[hergeleitet]** Setze $I=f_1(U)$ (Dimension fünf) und schreibe $\bar f_i:U\to Q/I$ für die Quotientierung von $f_i$. Betrachte die Projektion $P:Q^3\to(Q/I)^2$ auf die zweite und dritte Komponente modulo $I$. Der Stern $v_3=0$ in $\operatorname{im}\widetilde H$ hat Dimension zehn: Die Projektion auf die zweite und dritte Komponente in $Q^2$ liefert $(-f_1v_1,-f_1v_2)$ und ist auf den Sternparametern injektiv. Zugleich liegt das ganze Sternbild in $\ker P$. Also gilt für

$$
t=\operatorname{rk}\big(U\to(Q/I)^2,\ v\mapsto(\bar f_3v,-\bar f_2v)\big)
$$

wegen $P\widetilde H(v_1,v_2,v_3)=(\bar f_3v_3,-\bar f_2v_3)$:

$$
t\le h-10=2.\tag{T2}
$$

**[hergeleitet]** Andererseits ist die Summe der Bilder von $\bar f_2,\bar f_3$ exakt $(\operatorname{im}L)/I$ und hat Dimension $l-5=4$. Da beide Einzelränge höchstens $t\le2$ sind, folgt zwingend

$$
\operatorname{rk}\bar f_2=\operatorname{rk}\bar f_3=t=2,
\qquad \operatorname{im}\bar f_2\cap\operatorname{im}\bar f_3=0.\tag{T3}
$$

Ferner besitzen beide Abbildungen denselben Kern $M$: Der Kern der gestapelten Abbildung ist der Schnitt ihrer Kerne und hat Dimension $5-t=3$, genau wie jeder Einzelkern. Also

$$
M=\ker\bar f_2=\ker\bar f_3,\qquad \dim M=3.\tag{T4}
$$

**[hergeleitet]** Nun kommt die Gleichheitsfamilie über (Gspan) und (C) ins Spiel. Für alle $y\in D$ gilt

$$
\bar f_2G_1(y)=\overline{f_1G_2(y)}=0,\qquad
\bar f_3G_1(y)=\overline{f_1G_3(y)}=0.
$$

Also $G_1(D)\subseteq M$. Weiter ist

$$
\bar f_2G_3(y)=\bar f_3G_2(y).
$$

Wegen der disjunkten Bilder aus (T3) müssen beide Seiten null sein. Mit (T4) folgt $G_3(D)\subseteq M$ und $G_2(D)\subseteq M$. Damit

$$
\boxed{U=G_1(D)+G_2(D)+G_3(D)\subseteq M,\qquad 5=\dim U>\dim M=3.}
$$

Das ist der Widerspruch für $m=8$. Alle Schlüsse sind linear-algebraisch; es gibt keine Division durch zwei und keine Spezialannahme an die Charakteristik. $\square$

## 5. Schluss, Prüfstellen und Abbruch

**[hergeleitet]** Der Ausschluss für alle $m\ge8$ ist damit relativ zu den Eingängen bewiesen. Zwei Stellen sind für eine unabhängige Gegenlesung besonders wichtig: erstens die korrekten Vorzeichen und der Rang von $\Gamma$ in $\ker\widetilde H$, zweitens die Anwendung von (QS) auf den verkürzten inneren Kern $D_0$ (nicht auf einen beliebigen Unterraum von $Y$). Die Kopplung (C) ist die unmittelbare Folge von $(S_y)$, keine zusätzliche Annahme. Der Grenzfall verwendet ausschließlich die exakten Ranggleichheiten von (1,S) und (Gspan).

**[hergeleitet]** Die Entscheidung, (R) nur über (QS) zu verwenden und stattdessen (1,S) mit der alternierenden Augmentation zu verbinden, ist durch den Auftrag ausdrücklich zugelassen. Das Polynommodell der Mehrkernvorarbeit wird nicht als tatsächliche Normalform angenommen. Dass es (SN), $(S_y)$, (QS) und (G) erfüllt, steht nicht im Widerspruch zum vorliegenden Beweis: Es muss mindestens eine zusätzliche Voraussetzung des Yang-/Stern-Rangbudgets verfehlen. Ein Ausgabekanal für dieses Modell wird nicht separat untersucht, da Teilfrage 1 geschlossen ist und Teilfrage 2 nur bei deren Scheitern verlangt war.

**[offen]** Keine unabhängige Gegenlesung dieses Berichts; keine Aussage über andere Profilfamilien oder den Gesamtrang. Kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an $m=5$, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.

## 6. Quellen

**[übernommen (Quellenliste)]** Alle nachstehenden Dateien wurden am 14.12.2026 am fixierten Commit `fef2a9f83e1770a636088250ce1951c0042231ac` lesend abgerufen:

- [chatgpt-n4-mehrkern.md](https://github.com/Justus42/matmul-rank-n2m/blob/fef2a9f83e1770a636088250ce1951c0042231ac/erkundung/n2n/chatgpt-n4-mehrkern.md), insbesondere §2 $(P_s)$, §3 Schärfemodell. Blob `19b088f90782e5fedab102f7faa39cba1a0571e6`.
- [begleitchat-lesenotiz-n4-mehrkern.md](https://github.com/Justus42/matmul-rank-n2m/blob/fef2a9f83e1770a636088250ce1951c0042231ac/erkundung/n2n/begleitchat-lesenotiz-n4-mehrkern.md), Abschnitt „Neue Schnittstelle: die Gleichheitsfamilie ρ = 5“. Blob `d5af1c90615569907f97b0605db4b92d647fc9e7`.
- [chatgpt-n4-abstieg.md](https://github.com/Justus42/matmul-rank-n2m/blob/fef2a9f83e1770a636088250ce1951c0042231ac/erkundung/n2n/chatgpt-n4-abstieg.md), §1, rechteckige Normalform und Gültigkeit (QS). Blob `872bd4c1c41e4798ff5b856167d0a8f5bb80915d`.
- [chatgpt-425-geschlossene-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/fef2a9f83e1770a636088250ce1951c0042231ac/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §§2–4, insbesondere Definition von $H$, (Br), (8), (R), (QS). Blob `54db187a7918c9e9687abadb7b7c56429e03b42c`.

**[übernommen (Quelle: Abstieg §1 und Gesamtfassung §3)]** Jason Yang, arXiv:2609.14393v3, Gleichung (1), wird in der rechteckigen Form des Abstiegberichts übernommen. Die Originalarbeit wird in diesem Auftrag nicht nochmals direkt abgerufen; die Herkunft des Rangbudgets ist dort dokumentiert.

**[hergeleitet]** Die Kopplung (C), das H-Kern-Lemma, die quadratische Verkürzung und der Grenzfallwiderspruch wurden hier symbolisch hergeleitet.
