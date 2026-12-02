Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesen zum bewegten Rahmen

Gegenstand ist die Herleitung von $150m\le31r$ für $2\ne0$. Die Abschnittsangaben beziehen sich auf die [Übergabe, §§1–7](https://github.com/Justus42/matmul-rank-n2m/blob/a8f5c9f5b7d8d527696b9858b06218088b5db53e/erkundung/steigung-150-31/uebergabe-chatgpt.md). Die Prüfung von L1 bis S2 ist eine Rechnung am Prosabeweis. Ein eigener Lean-Lauf wurde nicht durchgeführt.

## Der bewegte Rahmen

**hält** (§§1.1–1.2 und 5.1). Für ein skaliertes Ausgangsverfahren hat $A_0(z)=1+zB_0$ an jeder Stelle konstanten Term eins. Jede dieser Koordinaten ist also in $F=K(z)$ invertierbar. Die Scherung mit Zeilen $(1,z),(0,1)$ liefert die Alpha-Spalten $A_i(z),B_i$. Ihre Inverse liefert auf der Beta-Seite $p_\beta,q_z=q-zp_\beta$. Die anschließende Skalierung dividiert jede Alpha-Form durch ihre Koordinate $A_0(z)$ und multipliziert den zugehörigen Ausgabeterm mit demselben Faktor. Damit gibt `exists_moving_frame` ein Verfahren $M$ derselben Länge mit $a_0=1$, $a_i=A_i(z)/A_0(z)$ und $b_i=B_i/A_0(z)$. Nach `moving_frame_coordinates` ist $q_z$ injektiv mit Bild $J$ und $\pi(q_z\xi)=p_\beta\xi$. [SlopeFrame.lean](https://github.com/Justus42/matmul-rank-n2m/blob/add548ab90664e97f0e729c83d7a702df314acea/erkundung/steigung-bauplan/paket-b/SlopeFrame.lean)

T7 gilt für das so skalierte $M$. Die $3m$ Produkte der $b_i$ mit den Basisvektoren von $J$ bilden modulo $K'$ eine Basis. Das gibt die volle Zerlegung $F^r=K'\oplus\Theta(J^3)$, wie sie L1 verlangt. K1 gibt $K'\oplus Z\subseteq K''$ und $a_iZ\subseteq K''$. Beide Aussagen verwenden die Ausgabekerne von $M$. [FamBrent.lean, `brent_groups_gen`](https://github.com/Justus42/matmul-rank-n2m/blob/add548ab90664e97f0e729c83d7a702df314acea/lean/YangBounds/FamBrent.lean) · [Fam3K1.lean, `k1`](https://github.com/Justus42/matmul-rank-n2m/blob/add548ab90664e97f0e729c83d7a702df314acea/lean/YangBounds/Fam3K1.lean)

Für dasselbe $M$ hat `slope_dimension_identities` als einzige zusätzliche Voraussetzung `Scaled M` und liefert DIM1 und DIM2. DIM3 folgt durch Addition von $5v$ zu DIM2 und Einsetzen von DIM1, denn $n=s+v$. Das ergibt $5n=3m-3x+5(g+d+e)$. [SlopeDimensionsIntegrated.lean](https://github.com/Justus42/matmul-rank-n2m/blob/add548ab90664e97f0e729c83d7a702df314acea/erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean)

## Die Ableitung nach dem Scherparameter

**hält** (§§5.2 und 5.4). Schreibe $C_i(X)=A_i(X)q_X$ und $R(X;\xi)=\sum_i C_i(X)\xi_i$. Die Variable $X$ ist unabhängig von $z$. Für $\xi_i\in F^m$ gilt deshalb
$$
\partial_z R(z;\xi)=R_X(z;\xi)+R(z;\dot\xi).
$$
Bei einer Syzygie verschwindet die linke Seite und $R_X(z;\xi)=-A_0(z)u(j)$. Division liefert L2 in der Form $u(j)=\sum_i a_iq_z\dot\xi_i\in S$. Insbesondere wäre das Weglassen des letzten Kettenregelterms bei veränderlichem $\xi$ unzulässig.

Für L4 nehme zusätzlich $u(j)=0$ an. Dann verschwinden sowohl $R(z;\dot\xi)$ als auch $R_X(z;\xi)$. Die erste Gleichung macht $j'=(q_z\dot\xi_i)_i$ zur Syzygie. Die totale Ableitung der zweiten ergibt $0=R_{XX}(z;\xi)+R_X(z;\dot\xi)=-A_0(z)(2Q(j)+u(j'))$. Hier ist $Q(j)=\sum_i b_i\pi(j_i)$ der zweite Fehler der Übergabe.

Gerichtet ergibt dieselbe Rechnung für $R_\lambda=A_0(X)q_X\eta-A_\lambda(X)q_X\xi$ auf $\ker u_\lambda$ zunächst $q_z\dot\eta=\ell q_z\dot\xi$. Damit ist $h'=q_z\dot\xi$ tatsächlich in $H_\lambda$. Der quadratische Koeffizient ist $-B_0p_\beta\eta+B_\lambda p_\beta\xi=-A_0(z)w_\lambda(h)$. Also $2w_\lambda(h)=-u_\lambda(h')$. Wegen $2\ne0$ liegt $w_\lambda(h)$ im gerichteten Bild. Auf $Y$ verschwindet dieser zweite Partner wegen $F_\lambda(h)\in D$ und $u_\lambda(h)=0$. Diese Rechnung gilt für jeden einzelnen Kernvektor und benötigt keine $F$-Linearität der Derivation.

## Die generische Richtung

**hält** (§§2.2, 4.2–4.3, 5.3 und 6.1). Erweitere $F$ zu $L=F(T)$ mit $\partial_zT=0$. Beispielsweise ist $H$ der Kern von $h\mapsto(a_1h\bmod J,a_2h\bmod J)$ auf $J$. Entsprechend ist $V_0$ durch die beiden Bedingungen modulo $H$ definiert und $H_e$ durch $\psi(h)=(\pi(h)+b_0h)|_\Omega=0$ auf $H$. Diese linearen Gleichungen haben Koeffizienten in $F$. Ihre Kerne gehen durch Skalarerweiterung in die jeweiligen Kerne über. In diesem Sinn bleiben die Räume erhalten und $s,b_e$ behalten ihre Werte. Auf $\Omega$ ist jeweils mindestens eines von $c_1,c_2$ ungleich null, also ist $c_1+Tc_2$ dort überall ungleich null.

Für L3b und L5 zählt derselbe Rang $\varepsilon_\lambda=\dim_L E_\lambda$ mit $E_\lambda=u_\lambda(H_\lambda)$ und $H_\lambda=\{h\in J:\ell h\in J\}$. Dieser größere Definitionsbereich darf von $T$ abhängen. Das Tripel $(-\ell h,h,Th)$ liefert $E_\lambda\subseteq S$ nach L2. Für $B(v)=P(b_0v)$ mit $P$ der Projektion modulo $K''$ ergibt D2* die Identität $B(u_\lambda(h))=-P(c_\lambda\kappa(h))$. Dabei liegt $c_\lambda\pi(h)$ nach den Brent-Gruppen in $K''$. T17 gibt $P(c_\lambda a_i j)=P(\ell c_i j)$ für $j\in J$. Da $c_iJ\subseteq K''$ und $\ell(K'+Z)\subseteq K''$, kostet $P(c_\lambda S)$ höchstens $d$ Dimensionen. Ein Komplement von $S$ in $K'$ kostet weitere $g$.

Auch der Kernanteil lässt sich genau lokalisieren. Die T7-Projektion $\Xi(k'+\Theta j)=\sigma(j)$ hat Kern $K'\oplus Z\subseteq K''$. Wegen $\Theta j-b_0\sigma(j)\in K''$ gilt $\Xi(K'')=S\cap\ker B$, also hat dieser Schnitt Dimension $d$. Rang-Nullität auf $E_\lambda$ gibt damit $\varepsilon_\lambda\le(g+d)+d$.

## Die Rangzählung

**hält** (§§5.5 und 6.1–6.3). Die erste Projektion des Paarbildes $F_\lambda(H_\lambda)$ hat Bild $E_\lambda$ und Kern $0\times w_\lambda(\ker u_\lambda)$. L4 beschränkt auch dessen Dimension durch $\varepsilon_\lambda$. Auf $H$ liefert D2* wegen der Nichtnullheit von $c_\lambda$ auf $\Omega$ die Kerngleichheit $\ker(F_\lambda|_H)=\ker(u_\lambda|_{H_e})$. Folglich
$$
b_e+r_e=\operatorname{rk}(F_\lambda|_H)\le2\varepsilon_\lambda,\qquad
r_e=\operatorname{rk}(u_\lambda|_{H_e}).
$$
Die Summe links ist die Kodimension einer einzigen Kernkette in $H$.

Auf dem bereits über $F$ definierten $H_e$ ist $u_\lambda=u_1+Tu_2$. Ein nichtverschwindender Minor von $u_1$ bleibt im konstanten Term erhalten, einer von $u_2$ im höchsten Koeffizienten des entsprechenden Minors. Daher hat $E_e=u_1(H_e)+u_2(H_e)$ Dimension höchstens $2r_e$, auch bei überlappenden Bildern. Zudem gilt auf $H_e$ nach D2* $b_0u_i=w_i\in K'$, also $E_e\subseteq S\cap\ker B$.

Für $W=V_0\cap H_e$ liegen $a_iW$ in $H$. Aus $c_i h|_\Omega=u_i(h)|_\Omega-\psi(a_i h)$ folgt, dass beide Bilder $c_iW|_\Omega$ im selben Raum $E_e|_\Omega+\psi(H)$ liegen. Die Abbildung $(h_1,h_2)\mapsto(c_1h_1+c_2h_2)|_\Omega$ ist injektiv. Eine Nullrelation gilt auch auf $Y$, wo beide $c_i$ verschwinden. Dann hat die Syzygie $(-a_1h_1-a_2h_2,h_1,h_2)$ das $\Theta$-Bild null, und T7 erzwingt $h_1=h_2=0$. Also $2\dim W\le b_e+\dim E_e$. Mit $\dim W\ge s-b_e$ folgt
$$
2s\le3b_e+2r_e=3(b_e+r_e)-r_e\le6\varepsilon_\lambda.
$$
Alle Ränge in dieser Rechnung sind über $L$ genommen.

## Der Schluss auf die Länge

**hält** (§7). Man kann die Arithmetik direkt am verbleibenden Abstand prüfen. Für die Defekte des einen skalierten Verfahrens über $L$ ergeben DIM1 und DIM2 die Identität
$$
31x-(6m+15v+60e+25h_*+5g)=10(3g+6d-s).
$$
Die rechte Seite ist nach L7 und L3b nichtnegativ. Das ist S2. Wegen der Nichtnegativität von $v,e,h_*,g$ folgt $6m\le31x$. Mit $x=5r-24m$ ergibt sich $750m\le155r$ und damit $150m\le31r$.

Für ein beliebiges Ausgangsverfahren kann man über einem unendlichen Erweiterungskörper die Null-Alpha-Summanden entfernen und einen skalierbaren Rahmen wählen. Hat dieser Länge $r'\le r$, wird die Rechnung mit $x'=5r'-24m$ geführt und liefert $150m\le31r'\le31r$. Für $m=0$ ist die Ungleichung unmittelbar. Der Übergang verwendet nur die Länge des mitgenommenen Verfahrens. [SlopeBound.lean, `algorithm_length_bound`](https://github.com/Justus42/matmul-rank-n2m/blob/add548ab90664e97f0e729c83d7a702df314acea/erkundung/steigung-bauplan/paket-f/SlopeBound.lean)
