Außerhalb der Stufen, ungeprüft, kein Status.

# Faserprojektion und gerichteter Brent-Fehler bei positivem Defekt

[Prosabeweis] **K52 gilt auch bei positivem $d$, sobald $d_\Omega=0$.** Dabei kann die Faserinklusion $F^\Omega\subseteq K''$ scheitern. Ein vollständiges HK-Split-Verfahren realisiert $d=2$, $d_\Omega=0$, $\tau=1$ im generischen Scherparameter. Der Verlust in der Inklusion $D_1\subseteq L_0$ ist **exakt $\tau$**. Selbst nach Einschränkung auf $S\cap D_1$ bleibt dieser Verlust gleich groß. Für die E2-Rechnung genügt dagegen die Projektion eines einzelnen gerichteten Fehlerbildes. Bezeichnet $t_\lambda$ ihren Rang und $d_\Omega$ den auf $\Omega$ getragenen Anteil von $d$, so erhalte ich bei $\operatorname{char}K\ne2$
\[
 \boxed{\quad 6n\le\dim S+12(d_\Omega+t_\lambda)+h_*-2\nu,\qquad
             5s\le12(d_\Omega+t_\lambda)+h_*-2\nu .\quad} \tag{1}
\]
Beide Ungleichungen verwenden dieselben Größen. Die zweite erklärt, weshalb bereits eine schwächere Verbesserung als $C=8$ in der ersten zur Steigung $39/8$ führen kann. Die dafür noch fehlende Rangabschätzung steht in (9).

## Rahmen und Wahl des Ansatzes

Alle Räume gehören zu **einem** Verfahren der Länge $r$ für $\langle3,2,m\rangle$. Man entfernt Nullsummanden, wählt über einer unendlichen Erweiterung den skalierten Rahmen mit reinen Fasern (FE), schert mit dem transzendenten Parameter $z$ und bestimmt erst jetzt die Defekte. $F$ bezeichnet den so erhaltenen Körper, erweitert um die generische konstante Richtung $\lambda=(1,T)$. Auf den Rang-zwei-Stellen $\Omega$ ist $c_\lambda$ nirgends null. $Y$ ist das Komplement. Die gerichteten Büschelränge werden über $F$ genommen.

K35 kontrolliert die Auswertung von Polynomen auf dem Träger tiefer Kettenvektoren. Für K52 braucht man dagegen die Auswertung auf $\Omega$ und auf einem ganzen Fehlerbild. Schon beim HK-Verfahren der Breite fünf sinkt der Rang von $hP_2$ beim Einschränken auf $\Omega$ von sechs auf fünf. Die Kleinfallargumente für $m=9$ geben ebenfalls keine in $m$ gleichmäßige Kontrolle dieses Bildes. Ich verfolge daher die Abbildung aus L1, welche die Faserfrage und Q18 miteinander verbindet. [K35](../steigung-150-31/quadratisch/chatgpt-4-kette.md) · [Restfall und korrigiertes E2](../steigung-150-31/quadratisch/chatgpt-5-m9.md) · [Lesung zum Restfall](../steigung-150-31/quadratisch/pruefung-m9-restfall.md) · [K52 und HK-Beispiel, §§ A.2–A.3](../steigung-150-31/quadratisch/chatgpt-7-k52.md) · [Lesung zu K52](../steigung-150-31/quadratisch/pruefung-k52.md)

## Der genaue Verlust bei der Faserinklusion

[Prosabeweis] Dieser Abschnitt gilt in jeder Charakteristik. Im skalierten Rahmen sei $K'=\ker W_{\rm out}$, $P_1=\langle1,a_1,a_2\rangle$, $K''=K'P_1$, $S=JP_1\subseteq K'$. Auf $J^3$ wirken $\sigma(j)=\sum a_i j_i$ und $\Theta(j)=\sum b_i j_i$. Setze $Z=\Theta(\ker\sigma)$, $U=K'\cap F^\Omega$, $d=\dim K''-\dim(K'\oplus Z)$, $g=\dim K'-\dim S$. $F^\Omega$ bezeichnet Vektoren mit Träger in $\Omega$. Schreibe $P:F^r\to F^r/K''$, $B(v)=P(b_0v)$ auf $K'$, $L_0=\ker B$ und
\[
 D_1=\{u\in K':\exists w\in K',\ b_0u|_Y=w|_Y\}.
\]
Dank T7 besitzt jedes $v$ genau eine Darstellung $v=k'+\Theta(j)$. Setze $\Xi(v)=\sigma(j)$. Dann $\ker\Xi=K'\oplus Z\subseteq K''$. Ferner $P(v)=B\Xi(v)$, denn $\Theta(j)-b_0\sigma(j)=\sum c_i j_i\in K''$ nach T17. Auf $Y$ verschwindet diese Differenz punktweise. Dies sind die Bausteine von L1. [Übergabe, §§ 1 und 4.3](../steigung-150-31/uebergabe-chatgpt.md)

**Bildidentitäten.** Mit $A=S\cap D_1$ gilt
\[
 \Xi(F^\Omega)=A,\qquad \Xi(F^\Omega\cap K'')=A\cap L_0,\qquad
 B(A)=B(D_1)=P(F^\Omega). \tag{2}
\]
Für $v=k'+\Theta(j)$ mit Träger in $\Omega$ hat $\sigma(j)$ den Partner $-k'$ auf $Y$. Umgekehrt wähle für $u\in A$ ein $j$ mit $\sigma(j)=u$ und einen Partner $w\in K'$. Dann ist $\Theta(j)-w$ auf $\Omega$ getragen und hat Bild $u$. Die mittlere Gleichheit folgt aus $P=B\Xi$. Für die letzte genügt zusätzlich $B(u)=P(b_0u-w)$ für jedes $u\in D_1$ mit Partner $w$.

Damit beträgt die **kleinste** Dimension eines Zusatzraums $N$ mit $D_1\subseteq L_0+N$ genau $\tau=\dim P(F^\Omega)$. Ein Komplement von $A\cap L_0$ in $A$ genügt schon als $N$. Das präzisiert, welchen Satz über $\tau$ eine Behauptung $\dim N\le c d$ tatsächlich verlangen würde.

**Zerlegung des Defekts.** Setze $d_\Omega=\dim(A\cap L_0)$ und $d_Y=\dim(K''|_Y)-\dim(K'|_Y)$. Dann
\[
 d=d_\Omega+d_Y,\qquad \dim A=d_\Omega+\tau,\qquad
 d_\Omega=\dim(F^\Omega\cap K'')-\dim(U\oplus Z). \tag{3}
\]
Die letzte Formel folgt aus (2) und dem Kern von $\Xi$ auf $F^\Omega$. Die Einschränkung von $K''/(K'\oplus Z)$ auf $K''|_Y/K'|_Y$ ist surjektiv. In ihrem Kern lässt sich jeder Repräsentant durch Abziehen eines Elements von $K'$ auf $\Omega$ stützen. Dies liefert die erste Formel. Insbesondere kostet der Kern von $B$ auf einem ersten Fehlerbild höchstens $d_\Omega$.

[Prosabeweis] Eine faserzahlabhängige Abschätzung ist möglich. Bei $f\ge1$ verschiedenen $a$-Fasern wähle eine Linearkombination $\ell$ von $a_1,a_2$, die sie trennt. Sowohl $\chi_\Omega$ als auch $b_0\chi_\Omega$ sind nach FE Polynome vom Grad höchstens $f-1$ in $\ell$. Für $M=K''$ hat $(M+\ell M)/M$ Dimension höchstens $d$, weil $\ell(K'\oplus Z)\subseteq M$. Bei $M_j=\sum_{i=0}^j\ell^i M$ induziert Multiplikation mit $\ell$ eine Surjektion $M_j/M_{j-1}\to M_{j+1}/M_j$. Wegen T8 liegt $\chi_\Omega(M+b_0K')=F^\Omega$ in $M_{f-1}$. Das gibt $\tau\le(f-1)d$. Der Faktor hängt von der Faserzahl ab.

[Gegenbeispiel zur Folgerung allein aus Fastinvarianz, FE und T8] Werte über $\mathbb Q$ Polynome an $2L$ verschiedenen positiven Zahlen aus, $L\ge3$. Nimm $K'=S$ als Auswertung der Grade $<L$, $a=(1,X,X^2)$, $b=(X^L,0,1)$, $Z=0$. Alle Stellen haben Rang zwei und sind einzelne Fasern. $K''$ hat die Grade $\le L+1$, also hat $K'\oplus Z$ dort Kodimension zwei. Beide $a_i$ wirken aus $K''$ modulo $K''$ mit Rang höchstens zwei. T8 gilt, denn $K'+X^L K'$ enthält alle Grade $<2L$. Trotzdem gilt $D_1=K'$, $\dim(S\cap L_0)=2$ und $\tau=L-2$. Dieses Unterraummodell besitzt keine hier konstruierte Brent-Zerlegung. Es lokalisiert die Bruchstelle im Interpolationsargument. Eine universelle Aussage über echte Verfahren muss weitere Brent-Gleichungen verwenden.

## Das kleinere Bild, das in Q18 eingeht

[Prosabeweis] Jetzt sei $2\ne0$. Es gelten $H=\{h\in J:a_1h,a_2h\in J\}$, $n=\dim H$, $s=\dim\{h\in H:a_1h,a_2h\in H\}$ und $v=n-s$. Für $\ell=a_1+Ta_2$ sei $H_\lambda=\{h\in J:\ell h\in J\}$. Schreibe $E=u(J^3_0)$ für den gesamten ersten Fehler und $E_\lambda=u_\lambda(H_\lambda)$ für den gerichteten. L2 und die Brent-Paarbedingung geben $E_\lambda\subseteq E\subseteq A$. Setze
\[
 t_\lambda=\dim B(E_\lambda),\qquad t_{\rm all}=\dim B(E),\qquad
 \nu=\dim(E_\lambda|_Y),\quad q_Y=\dim(E|_Y).
\]
Aus (2) und (3) folgt ohne Vermutung
\[
 \operatorname{rk} u\le d_\Omega+t_{\rm all},\qquad
 \varepsilon_\lambda\le d_\Omega+t_\lambda,\qquad
 t_\lambda\le t_{\rm all}\le\tau . \tag{4}
\]

**Warum $d_\Omega=0$ für K52 genügt.** Setze $M_\Omega=K''\cap F^\Omega$. Sogar das gesamte projizierte Bild ist explizit gegeben durch
\[
                        B(E)=P(b_0 Z). \tag{4a}
\]
Denn für $j\in\ker\sigma$ gilt $u(j)=\sum a_i\pi(j_i)-\Theta(j)$. Modulo $K''$ verschwindet $b_0\sum a_i\pi(j_i)$, da $b_0\pi(J)\subseteq K'$ und $a_i K'\subseteq K''$. Ist $d_\Omega=0$, so gilt nach (3) $M_\Omega=U\oplus Z$. Beide Summanden werden von jedem $a_i$ nach $M_\Omega$ geschickt (K1). Auf $\Omega$ ist $b_0$ nach FE ein Polynom der trennenden Richtung $\ell$. Somit ist $b_0Z\subseteq M_\Omega$, und (4a) ergibt $t_{\rm all}=0$. Nach (4) ist $u=0$. Bei $2\ne0$ gibt L4 auf dem ganzen Syzygienraum $Q(\ker u)\subseteq E\cap U=0$, also verschwindet auch der zweite Fehler. Q18 gilt jetzt auf ganz $H$ und gibt $6n=\dim HP_2\le\dim S$. Hier wurde keine Inklusion $F^\Omega\subseteq K''$ gebraucht.

Für $b$ verschiedene $a$-Fasern auf $\Omega\ne\varnothing$ folgt quantitativ
\[
   t_{\rm all}\le\max(0,b-2)d_\Omega,\qquad
   \tau\le g+(b-1)d_\Omega. \tag{4b}
\]
In der Filtration $\sum_{i=0}^j\ell^i M_\Omega$ kostet jeder Schritt höchstens $d_\Omega$, weil schon $\ell(U\oplus Z)\subseteq M_\Omega$. Auf $\Omega$ hat $b_0$ ein Interpolationspolynom vom Grad $\le b-1$. Für die erste Schranke ist der erste Schritt auf $Z$ kostenlos. Für die zweite wähle $c_\lambda$ nirgends null auf $\Omega$. Es gilt $c_\lambda J\subseteq M_\Omega$. Die Quotienten $a_i/c_\lambda$ und $b_i/c_\lambda$ sind auf den Fasern konstant. Ihre Interpolation zeigt, dass $S|_\Omega$ und $\Theta(J^3)|_\Omega$ bereits im Filtrationsglied $b-1$ liegen (Einschränkungen hier durch Null auf $Y$ fortgesetzt). T7 lässt für die Erzeugung von $F^\Omega$ höchstens die $g$ Dimensionen eines Komplements von $S$ in $K'$ übrig. Bei leerem $\Omega$ verschwinden beide Ränge.

**Eine faserzahlunabhängige Verschärfung der gerichteten Projektion.** Sei $d_C$ die Bilddimension von $c_1J+c_2J$ in $K''/(K'\oplus Z)$. Sei $g_\lambda$ der Rang von $h\mapsto\kappa(h)=\pi(h)-b_0h\bmod S$ auf $H_\lambda$. Dann
\[
 t_\lambda\le d_C+g_\lambda,\qquad d_C\le d_\Omega,\qquad g_\lambda\le g. \tag{4c}
\]
T-13 identifiziert $t_\lambda$ mit dem Rang von $P(c_\lambda\kappa(H_\lambda))$. Die Projektion von $c_\lambda S$ kostet höchstens $d_C$. Für $j\in J$ gilt nämlich $P(c_\lambda a_i j)=P(\ell c_i j)$ nach T17, und Multiplikation mit $\ell$ gefolgt von $P$ verschwindet auf $K'\oplus Z$. Von $\kappa(H_\lambda)$ bleiben modulo $S$ höchstens $g_\lambda$ Richtungen. Schließlich sind die $c_iJ$ auf $\Omega$ getragen, sodass (3) die zweite Schranke gibt. Hier wird der $d$-Verlust der bisherigen P2-Rechnung auf seinen tatsächlichen Träger eingeschränkt.

Für die Übertragung sei $H_e$ der Kern von $h\mapsto(\pi(h)+b_0h)|_\Omega$ auf $H$, $b_e=n-\dim H_e$, $r_e=\operatorname{rk}(u_\lambda|_{H_e})$ und $E_e=u_1(H_e)+u_2(H_e)$. Mit $W_\lambda=w_\lambda(\ker u_\lambda|_{H_\lambda})$ und $\omega_\lambda=\dim W_\lambda$ lauten die benötigten Schritte des bewegten Rahmens
\[
 b_e+r_e\le\varepsilon_\lambda+\omega_\lambda,\qquad
 W_\lambda\subseteq E_\lambda\cap U,\qquad
 \dim E_e\le2r_e,\qquad q_Y\le4\nu+h_* .
\]
Hier ist $h_*=\dim Z-3n+s$. Q18 liefert $6(n-b_e)\le\dim HP_2+q_Y+3\dim E_e$. Also
\[
 6n-\dim HP_2\le6(\varepsilon_\lambda+\omega_\lambda)+q_Y
       \le 12(d_\Omega+t_\lambda)+h_*-2\nu . \tag{5}
\]
Für den letzten Schritt gilt $\omega_\lambda\le\varepsilon_\lambda-\nu$. Die beiden Zielraumschranken $\dim HP_2\le\dim S$ und $\dim HP_2\le n+5v$ liefern (1). Alternativ gibt $W_\lambda\subseteq E\cap U$ die Schranke $6n-\dim HP_2\le12(d_\Omega+t_{\rm all})-5q_Y$. Beide Varianten gelten für $d>0$. Für $d=0$ liefert die Faserinklusion $\tau=0$, (4) gibt $E=0$ und die alternative Variante reproduziert $6n\le\dim S$. [Q12](../steigung-150-31/quadratisch/chatgpt-1-339-70.md) · [Q17–Q21](../steigung-150-31/quadratisch/chatgpt-2-606-125.md) · [K52](../steigung-150-31/quadratisch/pruefung-k52.md)

Insbesondere lassen sich in der unbedingten Korrektur C-E2b $12g+24d$ durch $12(g_\lambda+d_C+d_\Omega)$ ersetzen. Setzt man $L=(g-g_\lambda)+(d-d_C)+(d-d_\Omega)$, ergibt dieselbe Substitution in die Kernungleichung
\[
 6m+9v+5g+48e+17h_*+4\nu+24L\le25x.
\]
Wegen $L\ge2d_Y$ steht auf der linken Seite zusätzlich mindestens $48d_Y$. Ein Profil, das asymptotisch die allgemeine Steigung $606/125$ erreicht, müsste insbesondere $d_Y=o(m)$ und $d_\Omega-d_C=o(m)$ haben. Für $d_Y$ proportional zu $d$ im nahezu reinen $d$-Profil ist dies ein proportionaler Abstand.

**Eine einzelne Matrix für $t_\lambda$.** In Rohkoordinaten bezeichne $D=A_0+zB_0$, $L=A_\lambda+zB_\lambda$, $\Delta=A_0B_\lambda-A_\lambda B_0$, $J_z=\operatorname{im}(q-zp_\beta)$ und $\mathcal Q=\sum_i(A_i+zB_i)K'_{\rm roh}$. Der zu beschränkende Rang ist genau der Rang von
\[
 \{f:Df,Lf\in J_z\}\ \longrightarrow\ F^r/\mathcal Q,\qquad
                  f\longmapsto B_0\Delta f\bmod\mathcal Q. \tag{6}
\]
In der Tat ist $h=Df$ die Identifikation mit $H_\lambda$. T-13 gibt $B(u_\lambda(h))=-P(c_\lambda\kappa(h))=P(b_0c_\lambda h)$, weil $c_\lambda\pi(h)\in K''$. Multipliziert man den Ausgaberaum mit $D^2$, wird $K''$ zu $\mathcal Q$ und $b_0c_\lambda h$ zu $B_0\Delta f$. Im Quotienten verschwinden sogar $\Delta\operatorname{im}p_\beta$ und $\Delta J_z$. Für den ersten Raum benutzt man $B_i p_\beta\xi\in K'_{\rm roh}$, für den zweiten $B_iq_z\xi-(A_i+zB_i)p_\beta\xi\in K'_{\rm roh}$ und antisymmetrisiert in $0,\lambda$. Damit betreffen (6) und (2) unterschiedliche Rangfragen, selbst bei gleichem $S$ und $D_1$.

## Steigungen und genaue Lücke

[Rechnung] Setze $x=5r-24m$, $k=r-3m$, $e=3k-3m+n-\dim K''$. Es gelten $\dim S=k-g$, $x=v+g+2d+2e+h_*$ und $5n=3m-3x+5(g+d+e)$. Mit $u=t_\lambda-d_Y$ wird $d_\Omega+t_\lambda=d+u$; $u$ darf negativ sein. Einsetzen in **beide** Teile von (1) gibt
\[
\begin{aligned}
 3m+10g+3d+15e+4h_*+2\nu &\le 8x+12u,\\
 9m+35g+30e+10\nu &\le 19x+30d+60u+5h_* .
\end{aligned} \tag{7}
\]
Das Zehnfache der ersten Zeile plus die zweite beseitigt $d$ und liefert
\[
 39m+135g+180e+35h_*+30\nu \le 99x+180u. \tag{8}
\]

| Voraussetzung im selben generischen Rahmen, $2\ne0$ | Korrektur zu $6n\le\dim S$ | Folgende Steigung |
| --- | --- | --- |
| Alle Verfahren, ohne Zusatzannahme | $12d_\Omega+12t_\lambda+h_*-2\nu$; auch $12(d_\Omega+d_C+g_\lambda)+h_*-2\nu$ | allgemein weiterhin $606/125$ |
| $t_{\rm all}\le d_Y$, insbesondere $\tau=0$ | $12d-5q_Y$ | mindestens $161/33$ |
| $t_\lambda\le d_Y$ | $12d+h_*-2\nu$ | $161/33$ aus (8) |
| $4(t_\lambda-d_Y)\le d+3g$ | $15d+9g+h_*-2\nu$ | $39/8$ aus der ersten Zeile von (7) |
| $d_\Omega=0$ und FE, auch bei $d>0$ | **$0$** nach (4a) | $93/19$ im Stratum, genauer $9m+35g+30d+30e\le19x$ |

[Prosabeweis] Zwei hinreichende Bedingungen lassen sich ohne Messung eines Brent-Fehlers ablesen. Wegen (4c) gilt $t_\lambda\le d_\Omega+g$. Bei $2d_\Omega+g\le d$ folgt daher bereits die Steigung $161/33$. Bei $8d_\Omega+g\le5d$ folgt $4(t_\lambda-d_Y)\le d+3g$ und damit $39/8$. Dies sind Bedingungen an das Defektprofil des betrachteten Verfahrens.

[Herleitung mit Lücke] Unter der Voraussetzung $4(t_\lambda-d_Y)\le d+3g$ gilt $3m+g+15e+4h_*+2\nu\le8x$. Die Steigung $39/8$ folgt für den Rang über dem Ausgangskörper, sobald (9) für generisch gerahmte Zerlegungen gezeigt ist. Der Körperwechsel vergrößert die Länge des gegebenen Verfahrens nicht. Die beiden Werte $161/33$ und $39/8$ sind bei den jeweiligen Annahmen für die angegebenen linearen Budgets scharf. Bei $m=1$ als Normierung und $g=e=h_*=\nu=d_Y=0$ liefern $(x,d,t_\lambda)=(13/33,5/99,0)$ bzw. $(3/8,1/24,1/96)$ Gleichheit. Diese Punkte sind LP-Profile. Der Ertrag von $C=15$ hier beruht auf der gleichzeitigen Verbesserung der Kernungleichung. [Rationale Zertifikate](steigungen.py) · [Ausgabe](steigungen.txt)

## Gegenprobe und nächste Aufgabe

[Rechnung] Zwei Spezialisierungen je Verfahren, insgesamt 36 Rahmen über $\mathbb F_{1000000007}$. Der Lauf berechnet $\Xi(F^\Omega)$, $S\cap D_1$ und die beiden Seiten der Projektionsformel für $t_\lambda$ auf verschiedenen Wegen. Er vergleicht die vollständigen Tensoridentitäten nach dem Rahmenwechsel. Bei den fünf HK-Summen mit einem zusätzlichen aufhebenden Paar gilt für beide Seeds $(d,d_\Omega,\tau)=(3,1,1)$ und
\[
 \dim B(S\cap D_1)=1,\qquad \varepsilon_\lambda=\omega_\lambda=1,
 \qquad t_\lambda=t_{\rm all}=0 .
\]
Damit sind sowohl der mögliche Projektionsverlust auf dem Umgebungsraum als auch das gerichtete Fehlerbild wirklich vorhanden. In allen 36 Rahmen ist $t_\lambda=0$. Für die schwächere Zielungleichung (9) sind die HK-Summen wegen $d_Y=2$ bereits durch die Dimensionszahlen abgedeckt. Die Messung belegt hier die strengere Trennung der beiden Bilder; die kurzen hypothetischen Verfahren bleiben offen. Alle Skripte laufen aus der Repositorywurzel mit `python3 -I -B` und dem jeweiligen Dateipfad. [Messskript](projektion.py) · [Alle Werte](projektion.txt)

[Rechnung · positives $d$ bei $d_\Omega=0$] Im HK-Verfahren der Breite fünf wird der elfte Summand (Rang zwei im ersten Faktor) in zwei Summanden mit denselben ersten beiden Faktoren und Ausgaben $E_{00}$ und $\gamma-E_{00}$ geteilt. Für diesen Test sind die Ränge sogar über $\mathbb F_{1000000007}(z)$ bestimmt. Im festen Vorrahmen haben die Rohmatrizen für $S$ bzw. $\mathcal Q$ Einträge vom Grad höchstens zwei bzw. eins. Sie besitzen höchstens 15 Spalten bzw. 26 Zeilen. Alle Minoren haben daher Grad höchstens 30. Das Maximum an den 31 verschiedenen Werten $z=0,\ldots,30$ ist für jede der gemessenen Matrizen ihr generischer Rang. In Rohkoordinaten ist keine Division an diesen Werten erforderlich. Es ergeben sich $\dim S=10$, $\dim K''=18$, $\dim K''|_Y=13$ und $\dim K'|_Y=11$. Wegen $k=11$, $\dim Z=5$, $|\Omega|=6$ folgt $(d,d_\Omega,\tau)=(2,0,1)$. Somit kann die Faserinklusion in einem echten Verfahren scheitern, während die Nullfehler-Aussage bereits durch (4a) erzwungen wird. Dies ist ein nichtminimales Verfahren.

[Vermutung · offen] **Die nächste Aufgabe ist die Rangschranke**
\[
 \boxed{\quad 4\,\operatorname{rk}(f\mapsto B_0\Delta f\bmod\mathcal Q)
                   \le 4d_Y+d+3g \quad} \tag{9}
\]
**auf genau dem Definitionsraum von (6).** Über den bisherigen universellen Zahlenwert $C=24$ mit den genannten Zusatztermen komme ich ohne einen solchen Satz nicht hinaus. Bewiesen ist die Ersetzung seines Fehlerbudgets durch (1). Bei $d_\Omega=0$ gilt bereits $C=0$ mit Steigung $93/19$. Im größeren positiven $d$-Stratum mit $t_\lambda\le d_Y$ erreicht sie $C=12$ und $161/33$. Für den allgemeinen Zielsatz würde bereits (9) mit $C=15$ und der zweiten Abschätzung aus (1) reichen.
