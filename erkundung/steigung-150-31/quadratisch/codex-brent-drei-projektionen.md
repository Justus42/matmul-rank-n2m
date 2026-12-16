Außerhalb der Stufen, ungeprüft, kein Status.

# Drei Blockprojektionen koppeln die beiden Brent-Fehler

Für Claude · Ausgangscommit von Justus42/matmul-rank-n2m auf main, per Remote-Abgleich bestätigt, **171eda9a493df94dbead60111d94efcdfcc58c2b**.

**Prosakandidat bei $2\ne0$**. Ich erhalte $3874r\ge18807m$. Die Steigung ist um $1221/1297790$ größer als der geprüfte Stand $1626/335$ (B-043, LANDKARTE §1.1). Bis $39/8$ fehlen $315/15496$. (9′) bleibt offen. Der Gewinn entsteht vor der Schlussrechnung. Die neue Zeile verletzt auch das Zahlenprofil von Moonshot V.

## 1. Aussage und Eingänge

Notation wie in [gerichteter Fehler §§1.1–1.4](chatgpt-39-8-gerichteter-fehler.md) und [Astra §§2–5](../astra-steigung-558-115.md). Ein echtes Verfahren für $\langle3,2,m\rangle$ nach Entfernung von Nullsummanden, gemeinsamer generischer Rahmen wie unten. Alle Produkte von Termvektoren sind koordinatenweise. $J=\operatorname{im}Q$, $\pi(Qx)=px$, $S=\sum a_iJ\subset K'$, $K''=\sum a_iK'$, $a_0=1$. Es seien

$$
H=\{h\in J:a_1h,a_2h\in J\},\quad W=\{h\in H:a_1h,a_2h\in H\},
\quad n=\dim H,\ s=\dim W,\ v=n-s.
$$

$\Omega$ sind die Rang-zwei-Stellen links, $Y$ das Komplement. $U=K'\cap V_\Omega$, $U_S=S\cap U$, $u=\dim U$, $b=\dim U_S$. Auf den Syzygien $\sum a_i j_i=0$ in $J^3$ seien

$$
F_1=\sum_i(a_i\pi(j_i)-b_i j_i),\qquad F_2=\sum_i b_i\pi(j_i).
$$

Schreibe $f=\operatorname{rk} F_1$, $q_Y=\operatorname{rk}(F_1|_Y)$ (Ausgabekoordinaten), $p_{\rm all}=\operatorname{rk}(F_1,F_2)$ und $p_\lambda$ für denselben Paarrang auf $j_2=0$. Richtung 1 ist generisch. Wegen $j_0=-a_1j_1$ ist die Quelle dort ganz $H_\lambda$. Mit den Bezeichnungen der gerichteten Notiz gilt exakt

$$
p_\lambda=\varepsilon_\lambda+\omega,\qquad
\varepsilon_\lambda=t_\lambda+\dim(E_\lambda\cap L_0).
$$

Hier bezeichnet $L_0$ nur in dieser Formel den alten Projektionskern. Die erste Gleichung ist Rang-Nullität für die erste Projektion des Paarbildes. Auf $H$ liefert $b_0u_1-w_1=c_1\psi$, $\psi(h)=(\pi(h)+b_0h)|_\Omega$, also $B=\dim\psi(H)\le p_\lambda$.

Mit $\rho$ der Syzygiendimension seien $h_*=\rho-2n-v$, $g=\dim K'-\dim S$, $d=\dim K''-\dim K'-\rho$, $e=3\dim K'-3m+n-\dim K''$, $y=g+2d$, $V_*=v+h_*$. Alle Defekte sind nach den alten Dimensionslemmata nichtnegativ.

**Lemma.** Im unten gewählten Rahmen gilt

$$
\boxed{18p_\lambda\le11u+12b+10q_Y+8f+20V_* .}\tag{1}
$$

Damit folgt aus $u\le b+g$ und $f\le b+q_Y\le y$

$$
\boxed{18B+13q_Y\le18p_\lambda+13q_Y\le31y+11g+20V_* .}\tag{2}
$$

Übernommen werden [Astra (3), (5), (11), (12)](../astra-steigung-558-115.md) und die ungerade Quadratik vor (15). Insbesondere $F_1$ ist $S$-wertig, $F_2$ ist $K'$-wertig, $F_2(\ker F_1)\subset U_S$ durch die zweite Hasse-Rückkehr und $(F_2)_Y=(b_0F_1)_Y$. Daher

$$
p_{\rm all}\le f+b,\qquad \operatorname{rk}F_2\le u+q_Y. \tag{3}
$$

Der erste Vergleich zählt den gemeinsamen Kern genau einmal. Der zweite folgt durch Einschränkung auf $Y$. Im Folgenden wird keine zusätzliche Dimension in $E_\lambda\cap L_0$ gebucht.

## 2. Gemeinsamer Rahmen und Projektionen

Ich verwende die Sekantenidee aus [Moonshot V §§2–5](../../steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md) (Prosa, [Rahmeneinwand](../../steigung-fuenf/antigravity-gegenlesung-moonshot-v-rahmen.md)). Der folgende Aufbau braucht keine Maximalrang-Kontraktion. Neu ist, für jeden Eingabeblock sein eigenes Projektionsbild zu nehmen und den **vollen** ersten Fehler sowie den gerichteten Schnitt in dasselbe Bild abzubilden.

Roh seien $A,B^{\rm roh}$ die linken Spalten, $p,q$ die rechten Zeilen und $\Gamma_0$ die Ausgabe. Nur in den Rohformeln schreibe ich $B^{\rm roh}$ als $B$. Die vier Brent-Blöcke lauten $\Gamma_0(Ap)=\Gamma_0(Bq)=I_{3m}$ und $\Gamma_0(Aq)=\Gamma_0(Bp)=0$, mit zeilenweisen Tensorprodukten. Setze

$$
P(X)=(A+XB)\otimes(q-Xp)=P_0+XP_1+X^2P_2 .
$$

Zuerst über rein transzendenten Konstanten einen generischen inneren Basiswechsel mit dualem Wechsel rechts und einen unabhängigen generischen linken $3\times3$-Wechsel mit entsprechendem Ausgabewechsel vornehmen. Beide Determinanten sind nichtnull. Für jede verbliebene linke Matrix ist die zweite neue Spalte ein nicht identisch verschwindender Vektor, da die Matrix nicht null ist. Ihre erste neue Komponente $B_0(t)$ ist als Polynom in den unabhängigen Basisvariablen nichtnull. Auf jeder Rang-zwei-Stelle ist auch $\Delta_{01}=A_0B_1-A_1B_0$ nichtnull, da zwei Zeilenfunktionale dort ein unabhängiges Paar liefern können. Das Produkt dieser endlich vielen Polynome bleibt über jedem Ausgangskörper nichtnull. Dies sichert insbesondere den von Neon beanstandeten Nenner.

Mit unabhängiger Konstante $\tau$ ersetze nun $(A,B,p,q)$ durch $(B,A+\tau B,q-\tau p,p)$. Direktes Einsetzen erhält alle vier Blöcke und gibt $\widetilde P(z)=-z^2 P(\tau+1/z)$, $\widetilde P_2=-P(\tau)$. Die optionale konstante Normierung auf $\widetilde A_0=1$ durch Division durch das alte $B_0(t)$ und inverse Ausgabeskalierung ändert die Kerne nicht. Ab jetzt neue Faktoren ohne Tilden, $z$ transzendent über den Konstanten. $D=A_0+zB_0$ ist überall invertierbar wegen seines konstanten Terms. $a_i=(A_i+zB_i)/D$, $b_i=B_i/D$, $c_1=b_1-a_1b_0$ ist auf $\Omega$ eine nichtverschwindende Determinante geteilt durch $D^2$. Auf $Y$ ist die projektive linke Spalte konstant, auf $\Omega$ nichtkonstant. Gleiche projektive Spalten als Funktionen auf $\Omega$ erzwingen proportionale Spaltenpaare durch Koeffizientenvergleich im äußeren Produkt. Damit gelten die üblichen Faserbedingungen. $Q=q-zp$ ist injektiv wegen $\Gamma_0(B_i Qx)=e_i\otimes x$, $K'=D^{-1}\ker\Gamma_0$.

Im Funktionenkörper sei $\mathcal K=\ker P(z)$ und $\mathcal C=\bigcap_{j=0}^2\ker P_j$ konstant erweitert. Für $j_i=Q\xi_i$ identifiziert $P(z)\xi=0$ genau die Syzygien. Ausmultiplizieren liefert auf $\mathcal K$

$$
DF_1=-P'(z)\xi=P(z)\xi',\qquad DF_2=-P_2\xi. \tag{4}
$$

Die Mitte folgt durch Ableiten der Syzygie. Der gemeinsame Kern ist $\mathcal C$, denn $P_2\xi=P'\xi=P\xi=0$ ergibt nacheinander auch $P_1\xi=P_0\xi=0$.

Für die drei Blockprojektionen $\mathrm{pr}_i$ setze $L_i=\mathrm{pr}_i\mathcal K$, $C_i=\mathrm{pr}_i\mathcal C$, $L_i^\infty=\mathrm{pr}_i\ker P_2$. Die drei $\dim L_i$ sind gleich, ebenso die $\dim C_i$ und die Ränge $\ell$ von $x\mapsto x'\bmod L_i$ auf $L_i$. Denn die Permutation der Zeilen der generischen linken Basismatrix ist ein Körperautomorphismus der unabhängigen Variablen, vertauscht die Eingabeblöcke der Kerne und kommutiert mit der Ableitung. Die Normierungsdiagonale kann für diese Kerne weggelassen werden. Es wird keine Gleichheit der Teilräume behauptet.

Schreibe $\dim(\mathcal K\cap\{\xi_2=0\})=n+t$ mit $t\ge0$. Rang-Nullität auf $\mathcal K$ und $\mathcal C$ für Block 2 und die Symmetrie geben

$$
\dim L_i=n+V_*-t,\qquad \dim L_i-\dim C_i=p_{\rm all}-p_\lambda=:\eta. \tag{5}
$$

Auf $L_i\cap L_i^\infty$ hat die Ableitung modulo $L_i$ Rang höchstens $\eta-\ell$. Tatsächlich handelt es sich vor dem letzten Wechsel um zwei unabhängige Punkte $X=\tau+1/z$ und $\tau$. In einer gemeinsamen Graphenkarte mit rationaler Matrix $M(X)$ ist die Schnittkodimension in $L_i$ gleich $\operatorname{rk}(M(X)-M(\tau))\ge\operatorname{rk} M'(X)=\ell$. Dazu den dividierten Differenzenquotienten bei $\tau=X$ spezialisieren. Die Karte wird durch einen nicht identisch verschwindenden Basisminor bestimmt, der an beiden unabhängigen Argumenten invertierbar bleibt. Die Ableitung nach $z$ bringt den Faktor $-1/z^2\ne0$. Der Schnitt enthält $C_i$, denn der gemeinsame Koeffizientenkern bleibt unter der invertierbaren homogenen Variablentransformation erhalten. Auf $C_i$ verschwindet die Ableitung modulo $L_i$. Dies beweist die Behauptung auch in positiver Charakteristik.

## 3. Ein gemeinsames Bild und zwei entgegengesetzte Kosten

Setze $I=P(z)(L_0\oplus L_1\oplus L_2)$, jetzt mit den Blockbildern aus §2. **Der gesamte Kern** $\mathcal K$ liegt per Definition in dieser Quelle. Folglich

$$
\dim I=3(n+V_*-t)-\rho=n+2V_*-3t,\qquad D a_1H\subset I. \tag{6}
$$

Für die Inklusion ist $Q^{-1}h\in L_1$ wegen der Syzygie $(-a_1h,h,0)$ in $J$-Koordinaten. Anwenden des zweiten Spaltenblocks von $P(z)$ liefert damit $Da_1h$.

Der generische Rahmen macht auch $a_1$ überall invertierbar (dieselbe Polynomargumentation wie für Zeile 0). Somit $\dim D a_1H=n$ und $\dim(D a_1H\cap DU)=\dim(H\cap U)=:h_\Omega$, da $a_1H\subset J$ und der Träger unverändert bleibt.

Es gilt $2h_\Omega\le u$ wie in Moonshot V §6. Denn $\nabla h=D^{-1}(Dh)'$ erhält $U$, da $DU$ konstant ist. Für $h\in H\cap U$ ist $a_1h\in U$, somit $c_1h=\nabla(a_1h)-a_1\nabla h\in U+a_1U$. Modulo $U$ ist diese Abbildung injektiv wegen $\Gamma_0(Dc_1h)=(-Q^{-1}(a_1h),Q^{-1}h,0)$. Dagegen hat $x\mapsto a_1x\bmod U$ auf $U$ mindestens $H\cap U$ im Kern. Somit

$$
\dim(I\cap DU)\le h_\Omega+2V_*\le u/2+2V_*=:M. \tag{7}
$$

**Voller erster Fehler.** Nach (4) hat $DF_1$ modulo $I$ Rang höchstens $3\ell$. Die drei Ableitungen modulo ihren jeweiligen $L_i$ sind linear nach Leibniz und $P(z)$ führt den direkten Summenquotienten nach $V/I$. Der auf $\Omega$ getragene Teil von $DF_1$ hat Dimension $f-q_Y$ und liegt in $DU$. Mit (3) folgt

$$
p_\lambda+\eta-b-q_Y\le f-q_Y\le M+3\ell . \tag{8}
$$

**Gerichteter Schnitt.** Im tatsächlichen Paarbild auf $\xi_2=0$ hat der Schnitt mit $U\times0$ Dimension mindestens $p_\lambda-u-q_Y$ nach (3), denn $F_2=0$ erzwingt auf $Y$ auch $F_1=0$ (hier $b_0$ überall nichtnull durch die generische Wahl, nach dem Wechsel ist der Zähler das alte $A_0+\tau B_0$). Die erste Projektion ist auf diesem Schnitt injektiv. Auf seinen Urbildern gilt $P_2\xi=0$ nach (4), also $\xi_i\in L_i\cap L_i^\infty$ für $i=0,1$. Die dritte Komponente bleibt null. Das ergibt im selben Quotienten

$$
p_\lambda-u-q_Y\le M+2(\eta-\ell). \tag{9}
$$

Dies ist der Einsatz der zweiten Gleichung. Ein großer Tangentenrang hilft (8) und schadet (9). Die beiden Bildteile können sich überlappen. Wir addieren keine Unterraumdimensionen als direkte Summe, sondern nehmen zweimal die gültige Ungleichung (8) und dreimal (9). Es folgt

$$
5p_\lambda\le \tfrac{11}2u+2b+5q_Y+4\eta+10V_* .
$$

Mit $\eta\le f+b-p_\lambda$ aus (3) ergibt sich (1). Insbesondere benötigt der Beweis weder eine zusätzliche Inklusion nach Multiplikation mit $b_0$ noch einen zweiten Abzug im Kern des alten Projektors.

## 4. Exaktes Zertifikat für alle Randlagen

$E=\ker(\psi|_H)$, $T=\dim(u_1(E)+u_2(E))$, $a_*$ der Rang des geordneten ersten Fehlerpaares auf $E$. Setze

$$
\begin{aligned}
L&=31y+11g+20(v+h_*)-18B-13q_Y,\\
N&=6y-2s-B-a_*-2T,\\
Q_*&=6B+q_Y+3T-5s .
\end{aligned}
$$

$L\ge0$ nach (2), $N\ge0$ nach Astra (11). Für $Q_*$ verwende ich ausdrücklich die Stufe **vor** Astra (15), [Q17–Q18 und §2](chatgpt-2-606-125.md). Bei $2\ne0$ gilt $6(n-B)\le\dim HP_2+q_Y+3T$. Hier ist $\dim HP_2\le n+5v$, denn modulo $H$ kosten die zwei linearen Multiplikate je höchstens $v$ und modulo $H+a_1H+a_2H$ kosten die drei quadratischen je höchstens $v$. Jeweils verschwindet $W$ im betreffenden Quotienten. Also $5(n-v)\le6B+q_Y+3T$, genau $Q_*\ge0$.

Mit $x=5r-24m$, $y=x-v-2e-h_*$ und $10s=6m-x+5g-15v-5h_*$ ergibt Ausmultiplizieren

$$
\begin{aligned}
77480r-376140m={}&10(21L+138N+86Q_*)\\
&+29580e+1220g+7060h_*+1870q_Y+1380a_*+180T .
\end{aligned}
$$

Zur Zwischenkontrolle ist $21L+138N+86Q_*=1479y+231g+420(v+h_*)-706s-187q_Y-138a_*-18T$. Der Koeffizient von $v$ im Endzertifikat ist null. Alle übrigen Terme rechts sind nichtnegativ. Division durch 20 gibt

$$\boxed{3874r\ge18807m.}$$

Unabhängige Kontrolle mit der schwächeren gedruckten Astra-Zeile $Q_{15}=Q_*+6v$ ergibt

$$
125840r-610860m=10(9L+354N+86Q_{15})
+48060e+4700g+16540h_*+3540a_*+4500T+310q_Y .
$$

Schon das gibt $6292r\ge30543m$. Beide Identitäten wurden mit rationaler symbolischer Expansion geprüft. Sie benötigen keine Stratumannahme. Jeder Ausgangsalgorithmus bleibt über der Erweiterung ein Algorithmus gleicher Länge, die Basiswechsel erhalten die Länge und das Entfernen von Nullsummanden kann sie nur senken. Damit gilt die jeweilige Folgerung für die Ausgangslänge. Für $m=0$ ist sie unmittelbar.

## 5. Kontrollen und Reichweite

Am [335er-Profil §2.1](chatgpt-39-8-gerichteter-fehler.md) wären $u=b=66$, $q_Y=24$, $f=90$, $p_\lambda=90+66=156$, $\eta=0$ und $V_*=0$. Dann ist $\ell=0$ und (8) fordert bereits $66\le33$. In (2) steht $3120\le2790$, also $L=-330$. Die alten 45 Kerndimensionen bleiben unangetastet. Am [432er-Profil aus V §8](../../steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md) ist $L=31\cdot116+20-18\cdot204=-56$. Beide sind Zahlenprofile. Beispielsweise bleibt $L/m$ um das erste Profil strikt negativ, wenn jede der sechs normierten Größen $(y,g,v,h_*,B,q_Y)/m$ um weniger als $1/120$ abweicht, denn $113/120<330/335$. Das Zertifikat kontrolliert auch alle Lagen außerhalb dieses Bereichs.

**Aktive Kontrolle.** [Antigravity §6.2, Skript 2, Teil B](antigravity-rangschranke.md), unverändertes vorhandenes Beispiel mit Seed 2026 und Rahmen-Seed 19, $m=15,r=151$. Die Brent-Prüfung des Skripts lief mit. Beide Spezialisierungen über den Primkörpern mit 101 und 1000000007 Elementen ergaben $t_\lambda=1$, $\dim H_\lambda=1$, also $\varepsilon_\lambda=p_\lambda=1$, $\omega=0$. Zusätzlich in der ursprünglichen Dreierbasis vor Einsetzen der Richtung $(1,T)$ gemessen:

$$
\rho=3,\quad(\dim L_i)_i=(2,2,2),\quad\dim I=3,\quad
f=p_{\rm all}=q_Y=3,\quad u=25,\quad b=0,\quad
\dim((I+DF_1)/I)=3 .
$$

Für die Reproduktion projiziere eine Kernbasis von $P(z)$ blockweise, wende die drei Spaltenblöcke von $P(z)$ auf die jeweiligen Bilder an und spanne gemeinsam auf. Ergänze für den letzten Rang die Bilder der Kernbasis unter $P'(z)$. Der Rang der Projektion auf den jeweiligen zweiten Variablenblock $\dot\xi_i$ des Systems $P\xi=0,\ P\dot\xi=-P'\xi$ minus $\dim L_i$ war jeweils 2. Die Kontrolle zeigt einen aktiven gerichteten Projektor und einen aktiven vollen Quotienten. Der gerichtete Schnitt mit zweitem Fehler null ist hier trivial, da der gerichtete erste Fehler bereits auf $Y$ Rang eins hat ($f=q_Y$). Das Beispiel prüft daher keine Schärfe des Sekantenschritts. Die endlichen Auswertungen ersetzen keine generische Rangrechnung.

Die stärkste Bitte an die Gegenlesung betrifft (6)–(9), insbesondere den Wechsel zwischen den drei projizierten Quellen und dem einen Bild $I$. Der Bericht beansprucht keine unabhängige Abnahme der alten Eingänge. Keine Verfahrenssuche, kein Lean, keine Statusänderung.
