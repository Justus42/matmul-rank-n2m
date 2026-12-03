Außerhalb der Stufen, ungeprüft, kein Status.

# Die beiden Tupel bei m elf

## Gegenstand

**hergeleitet (Prosa)** — Die Formel im Auftrag ergibt bei $m=11$ die Länge $\lceil266/5\rceil=54$. Beide Tupel haben nach DIM1 den Wert $x=v+g+2d+2e+h_*=6$, also $5r=24\cdot11+6=270$. Die Rechnung unten schließt beide Tupel bei $r=54$ aus. Bei $r=55$ ergibt sich $x=11$, womit schon DIM1 beide Tupel ausschließt. [Übergabe, §1.2](../steigung-150-31/uebergabe-chatgpt.md)

**übernommen (Quelle)** — Die beiden Tupel sind Teil der Liste für $r=54$. Wir arbeiten im gemeinsamen generischen Scherrahmen $F=F_0(z)$ mit SC, FE und $2\ne0$. Die generische Richtung $\lambda$ bleibt bei der Ableitung nach $z$ konstant und $c_\lambda$ ist auf $\Omega$ nirgends null. $a_0=1,\ c_i=b_i-a_i b_0$. $J$ ist der Raum der zweiten Koeffizientenzeile, $\pi$ gibt die erste Zeile, $S=JP_1\subseteq K'$ und $K''=K'P_1$. $H$ und $V_0$ sind die beiden aufeinanderfolgenden gemeinsamen Abschlüsse in $J$. Für eine einzelne Richtung $\rho$ sei $H_\rho=\{h\in J:a_\rho h\in J\}$. Die gerichteten Fehler $u_\rho,w_\rho$ haben den Definitionsbereich $H_\rho$. $E=u(J^3_0)$, $E_\lambda=u_\lambda(H_\lambda)$, $q_Y=\dim(E|_Y)$, $t_{\rm all}=\dim B(E)$, $t_\lambda=\dim B(E_\lambda)$. Hier und unten bedeutet $B(x)=P(b_0x)$ mit $P$ der Projektion modulo $K''$. [Landkarte, §2](../steigung-150-31/stand.md) · [Übergabe, §§1, 2.2, 5](../steigung-150-31/uebergabe-chatgpt.md) · [Astra-Lage drei, (4)](../astra-lage-3/antwort.md)

## Eingänge der beiden Tupel

### Tupel A $(3,1,1,0,0,5,2)$

**übernommen (Quelle)** — C15 B2 liefert $d_\Omega=R=1$, $t_{\rm all}>0$, $H_\lambda=H$ und $\varepsilon=\dim E_\lambda\ge2$. Dabei ist $H=V_0P_1$, $\dim V_0=2$, $\dim HP_1=9$, $\dim HP_2=14$. Für $R=1$ und $t_{\rm all}>0$ liefert D1a den Ausnahmeblock samt FP5. Die Gegenlesung zu C20 §5 identifiziert $P(c_\mu\kappa(H_\mu))$ als fehlende Kontrolle. [C15 B2](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C12 §1](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md) · [Gegenlesung, C20 §5](../astra-lage-5/gegenlesung-m10-fall2.md)

**hergeleitet (Prosa)** — Der Zahlenwiderspruch bei Rang höchstens eins benutzt die Produktraumdimension aus B2. Die Verlustschranke in D1b gibt bei $h_*=0$ die Ungleichung $6n-\dim HP_2\le12\varepsilon$. Ihre linke Seite ist $30-14=16$. [C12 §2](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md) · [C15 B2](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md)

### Tupel B $(3,0,1,0,1,4,1)$

**übernommen (Quelle)** — K52 in der Form (4a) schließt $d_\Omega=0$ aus, weil $6n=24>\dim S=21$. C15 B1 liefert $\dim HP_2\le16$, $H=h_0P_1\oplus Fh'$ für $0\ne h_0\in V_0$, sowie $\varepsilon_H=\operatorname{rk}(u_\lambda|_H)>0$. Für den letzten Schluss würden bei $\varepsilon_H=0$ die beiden $u_i$ auf $H$ verschwinden. Die gemeinsame Ableitung liefert dann $w_i(H)=0$, also $H_e=H$ und $E_e=0$ in Q18. Das widerspricht $24\le16+q_Y$ schon mit $q_Y\le3$ aus L3a. C15 (A15.2) verbietet ein gemeinsames Fehlerfunktional vom Rang eins auf $H$, wenn $\dim E\le2$. Es verwendet $H$ als Definitionsraum und lässt $h_*=1$ zu. [C15 A1 und B1](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [Astra-Lage drei, (4a)](../astra-lage-3/antwort.md) · [Übergabe, L3–L4](../steigung-150-31/uebergabe-chatgpt.md) · [C2 Q18](../steigung-150-31/quadratisch/chatgpt-2-606-125.md)

**hergeleitet (Prosa)** — Im Nullzweig $t_{\rm all}=0$ liegt $E$ nach L1–L2 in der Geraden $S\cap\ker B$. Es ist eine Gerade, weil $\varepsilon_H>0$. Schreiben wir die beiden ersten Fehler auf $H$ als skalare Funktionale mit Bild in $Fv_0=E$, erzwingt (A15.2) deren Unabhängigkeit. Die dritte Koszul-Familie hat auf $H$ den ersten Fehler $a_2u_1-a_1u_2\in E$ bis auf das Vorzeichen. Durch getrennte Vorschrift der zwei Funktionswerte folgt $a_i v_0\in E$ für $i=1,2$. Somit liegt $\operatorname{supp}v_0$ in einer einzigen $a$-Faser. Für zwei unabhängige generische konstante Richtungen $\rho$ mit $c_\rho|_\Omega$ nirgends null liefern L4 und D2* auf $\ker(u_\rho|_H)$, dass $\psi=(\pi+b_0\,\mathrm{id})|_\Omega$ dort auf $\operatorname{supp}v_0\cap\Omega$ getragen ist. Denn $w_\rho$ hat dort Werte in $u_\rho(H_\rho)\cap U\subseteq Fv_0\cap U$, wobei $U=K'\cap F^\Omega$. Die beiden Kernhyperräume spannen $H$. Also ist $\psi(H)$ auf demselben Träger. Die Identität $\psi(a_i h_0)=a_i\psi(h_0)-c_i h_0+u_i(h_0)|_\Omega$ zeigt dasselbe für die Produkte $c_i h_0$. FE macht $c_1,c_2$ auf diesem einen Faserträger konstant. Die Produkte sind linear abhängig, während T7 auf den beiden Koszul-Tripeln von $h_0\ne0$ ihre Unabhängigkeit verlangt. Damit ist $t_{\rm all}>0$. [C15 B1](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C10 §1](../steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md) · [C2 Q20](../steigung-150-31/quadratisch/chatgpt-2-606-125.md)

**hergeleitet (Prosa)** — D1a gibt für B nun ebenfalls $d_\Omega=R=1$ und den Ausnahmeblock. Wegen $g=0$ ist $K'=S$. P1 und T17 geben $B(E)\subseteq P(a_1M)+P(a_2M)$ mit $M=K''\cap F^\Omega$, da $c_iJ\subseteq M$. Dieser Bildraum hat Dimension $R=1$, und $\ker B\cap S$ hat nach L1 Dimension eins. Zusammen folgt $\dim E\le2$. Für den Block ist $t_{\rm all}>0$ ausreichend, auch wenn $t_\lambda=0$ zugelassen wird. [C12 §1](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md) · [Übergabe, P1 und L1–L2](../steigung-150-31/uebergabe-chatgpt.md)

## Gemeinsame Blockrechnung

### Quotienten und Kopplung

**übernommen (Quelle)** — $Z=\Theta(J^3_0)$ liegt in $F^\Omega$ und $N=U\oplus Z$. Die Räume $M$ und $N$ zerfallen nach den Stabilisatorblöcken. Es gilt $\dim M/N=1$; nur der Ausnahmeblock $B_*$ trägt diese Dimension. Auf jedem anderen Block ist $M_B=N_B$ unter den Faserfunktionen invariant, also unter $a_i,b_0,c_i$ nach FE. Die Nullrichtung $\mu$ von $T_\rho\colon [w]\mapsto P(a_\rho w)$ auf $M/N$ erfüllt $m_0=a_\mu=t_*$ auf $B_*$. Die Normale des Rohbüschels ist dort fest oder von Grad eins, und $b_0|_{B_*}$ ist außerhalb des Spanns von $1,a_1,a_2$. Schreibe $\ell=a_\lambda$; $T_\lambda\ne0$. [C8 FP3–FP5](../steigung-150-31/quadratisch/chatgpt-8-rangschranke.md) · [C12 D1a](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md)

**hergeleitet (Prosa)** — Definiere $\Xi(k'+\Theta(j))=\sigma(j)$ durch T7. Der Kern ist $K'\oplus Z$. Da $d=d_\Omega=1$, gilt $K''=K'+M$ und $\Xi(M)=\Xi(K'')=S\cap\ker B=:L=Fv_0$ nach L1. Auf $M$ ist $\ker\Xi=N$. Für $\eta\in M$ mit $\Xi(\eta)=v_0$ sei $\zeta=P(\ell\eta)\ne0$. Aus K1 folgt für $y\in K''$ mit $\Xi(y)=qv_0$

$$
P(\ell y)=q\zeta. \tag{1}
$$

**hergeleitet (Prosa)** — Für $x=\sum_i a_i j_i\in S$ setze $\sum_i\Xi(c_i j_i)=\gamma(x)v_0$. Aus $b_0x=\Theta(j)-\sum_i c_i j_i$, T17 und (1) folgen

$$
\Xi(b_0x)=x-\gamma(x)v_0,\qquad P(c_\lambda x)=\gamma(x)\zeta,\qquad P(c_\mu x)=0.
\tag{2}
$$

**hergeleitet (Prosa)** — Die Projektionsformeln in (2) benutzen $P(c_\rho a_i j_i)=P(a_\rho c_i j_i)$. Für $\rho=\lambda$ gilt (1), für $\rho=\mu$ stabilisiert $a_\mu$ den Raum $M$. Die erste Gleichung in (2) bestimmt $\gamma(x)$ unabhängig von der Wahl der $j_i$. Damit gelten C19 (19.1) und C21 (21.8) mit der Geraden $L$ auch bei $g=1$. [Übergabe, T7, T17 und L1](../steigung-150-31/uebergabe-chatgpt.md) · [C19 §2.1](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md) · [C21 §4.1](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

### Projektion in der Nullrichtung

**hergeleitet (Prosa)** — Im festen Block wähle $\mu$ aus dem räumlichen Teil einer konstanten Rohnormalen. Ihr Skalarprodukt mit den Rohspalten verschwindet identisch in $z$, also $c_\mu|_{B_*}=0$. Im bewegten Block sei die primitive Normale $n=n^{(0)}+zn^{(1)}=(-t_*,\mu_1,\mu_2)$. Die beiden konstanten Koeffizienten von $n$ sind unabhängig. Für eine Rohspalte $A+zB_{\rm roh}$ gilt $n^{(0)}A=n^{(1)}B_{\rm roh}=0$ und $n^{(0)}B_{\rm roh}+n^{(1)}A=0$. Würde $nB_{\rm roh}=0$ gelten, lägen $A,B_{\rm roh}$ im gemeinsamen eindimensionalen Kern, entgegen Rang zwei auf $\Omega$. Also ist $c_\mu=n\cdot c$ auf $B_*$ nirgends null. Aus $a'=c,\ c'=-2b_0c,\ n\cdot a=0$ folgen $n^{(1)}\cdot a=-c_\mu$ und $n^{(1)}\cdot c=b_0c_\mu$. Mit $\mu'=\alpha\mu+\beta\lambda$ ergibt sich

$$
b_0c_\mu=\alpha c_\mu+\beta c_\lambda\quad\text{auf }B_*.
\tag{3}
$$

**hergeleitet (Prosa)** — $\beta\ne0$ folgt aus der Nichtaffinität von $b_0$ auf $B_*$. Somit sind die räumlichen Teile der beiden konstanten Normalen unabhängig. Ihr gemeinsamer affiner Nullpunkt $P_*$ liefert mit $\ell_*=\ell(P_*)$ auf $B_*$ die Identitäten aus C21 (21.4)–(21.5). In der ersten wird $n^{(1)}\cdot(a-P_*)=-c_\mu$ und $\mu\cdot(a_{\rm sp}-P_{*,{\rm sp}})=0$ verwendet, in der zweiten (3):

$$
c_\mu=-\beta(\ell-\ell_*),\qquad
b_0(\ell-\ell_*)=\alpha(\ell-\ell_*)-c_\lambda.
\tag{4}
$$

**hergeleitet (Prosa)** — Für jedes $j\in J$ liegen $c_\lambda j,c_\mu j\in M$ nach T17. Außerhalb von $B_*$ stabilisiert $b_0$ die Räume $M_B$. Im festen Block verschwindet $b_0c_\mu j$ auf $B_*$; im bewegten Block gehört seine Einschränkung nach (3) zu $M_{B_*}$. In beiden Fällen liegt also $b_0c_\mu j$ in $M$. Die Brent-Gruppen geben $c_\mu\pi(j)=b_\mu\pi(j)-a_\mu b_0\pi(j)\in K''$. Daher folgt mit $\kappa(j)=\pi(j)-b_0j$ die verlangte Projektion sogar auf ganz $J$:

$$
\boxed{P(c_\mu\kappa(J))=0,\qquad u_\mu(H_\mu)\subseteq L.}
\tag{5}
$$

**hergeleitet (Prosa)** — Für die Bildinklusion in (5) liefert P2 $B(u_\mu(h))=-P(c_\mu\kappa(h))=0$ auf $H_\mu$, und L2 liefert $u_\mu(H_\mu)\subseteq S$. Damit wird für A der Beitrag aus $K'/S$ über die Blockgleichung kontrolliert. Für B folgt die Projektion auch direkt aus $K'=S$ und (2). [Übergabe, Brent-Gruppen, T17, P2 und L2](../steigung-150-31/uebergabe-chatgpt.md) · [C20 §§1–2](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md) · [C21 §2](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

**hergeleitet (Prosa)** — Für $h\in H$ gilt C19 (19.5) direkt. Mit $Q_3(h)=b_\mu\pi(\ell h)-b_\lambda\pi(m_0h)\in K'$ ergibt Ausmultiplizieren

$$
Q_3(h)-m_0w_\lambda(h)+\ell w_\mu(h)
=c_\mu u_\lambda(h)-c_\lambda u_\mu(h)\in K''.
$$

**hergeleitet (Prosa)** — $P(c_\mu u_\lambda(h))=0$ aus (2) und L2. Für $f=u_\mu(h)\in L$ folgen also $P(c_\lambda f)=0$ und $\Xi(b_0 f)=f$ aus (2). Bei $u_\mu(H)\ne0$ füllt das Bild die Gerade $L$; dann gelten $c_\lambda v_0\in M$ und $\Xi(b_0v_0)=v_0$. [C19 §2.4](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md)

### Fester Block

**hergeleitet (Prosa)** — C20 §2.1 trägt mit (5) auf $H_\mu$. Für $h\in H$ liegt $r_\mu=b_0u_\mu(h)-w_\mu(h)=c_\mu\psi(h)$ wegen $u_\mu(h)\in L$ in $M$. Die Produkte mit $\psi$ werden auf $Y$ durch null fortgesetzt. Auf $B_*$ verschwindet $r_\mu$, also liegt $r_\mu\in N$. Zugleich ist $\Xi(r_\mu)=u_\mu(h)$ nach der Kopplung und $w_\mu(h)\in K'$. Somit $u_\mu(H)=0$. [C20 §2.1](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md)

**hergeleitet (Prosa)** — C20 §2.2 trägt mit der konstanten Wahl von $\mu$. L4 und (5) geben $w_\mu(H)\subseteq L\cap U$. Für $0\ne v\in L\cap U$ kann der Anteil auf $B_*$ weder null noch auf eine einzige $a$-Faser beschränkt sein. Sonst ergäben FE und Blockinvarianz $b_0v\in N$ und $c_\lambda v\in M$, im Widerspruch zu (2). Da $w_\mu=-c_\mu\psi$ auf $B_*$ verschwindet, folgt $w_\mu(H)=0$, also $c_\mu\psi(H)=0$. [C19 §2.2](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md) · [C20 §2.2](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md)

**hergeleitet (Prosa)** — C20 §2.3 trägt mit jedem $0\ne h_0\in V_0$. Es gilt $m_0h_0\in H$. Multiplikation von $\psi(m_0h_0)=m_0\psi(h_0)-c_\mu h_0+u_\mu(h_0)|_\Omega$ mit $c_\mu$ liefert $c_\mu^2h_0=0$, also punktweise $c_\mu h_0=0$. Das Tripel $(-m_0h_0,\mu_1h_0,\mu_2h_0)$ ist ein Nichtnullvektor in $J^3_0$ mit $\Theta$-Bild null. T7 schließt den festen Block für A und B aus. Die Kette verwendet allein $s>0$; für A ist $s=2$. [C20 §2.3](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md) · [C10 §1](../steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md)

### Bewegter Block

**hergeleitet (Prosa)** — Sei $h=q_z\xi\in H$ mit $u_\mu(h)=0$. Schreibe $a_i h=q_z\eta_i$ und verwende die quadratischen Polynome $R_i(X)=A_0(X)q_X\eta_i-A_i(X)q_X\xi$ aus C21 §3. Mit eingefrorenen $\xi,\eta_i$ sind die drei Taylorwerte $R_i(z)=0,\ R_i'(z)=-D_zu_i(h),\ R_i''(z)=-2D_zw_i(h)$. Totales Ableiten von $\sum_i\mu_i R_i(z)=0$ liefert $h^d=q_z\dot\xi\in H_\mu$, mit der Fortsetzung $q_z\sum_i\mu_i\dot\eta_i$. Die totale Ableitung von $\sum_i\mu_i R_i'(z)=0$ gibt $2w_\mu(h)+u_{\mu'}(h)=-u_\mu(h^d)$. Wegen (5) und $\mu'=\alpha\mu+\beta\lambda$ folgt

$$
2w_\mu(h)+\beta u_\lambda(h)\in L,\qquad w_\mu(h)\in U
\quad (h\in\ker(u_\mu|_H)).
\tag{6}
$$

**hergeleitet (Prosa)** — Die zweite Inklusion in (6) folgt aus D2* und $c_\mu|_Y=0$. Damit ist der Ableitungsschritt von C21 §3 auf beiden Tupeln verfügbar, einschließlich des Korrekturterms für die bewegte Richtung. [Übergabe, L4](../steigung-150-31/uebergabe-chatgpt.md) · [C21 §3](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

**hergeleitet (Prosa)** — Für jedes $h$ aus (6) schreibe $u_\lambda(h)=l+g_1$ mit $g_1=-2w_\mu(h)/\beta\in U$ und $l\in L$. Der Vektor $r_\lambda=b_0l-w_\lambda(h)$ liegt in $K''$, da $l\in\ker B$. Auf $Y$ ist $w_\lambda(h)=b_0u_\lambda(h)=b_0l$, also $r_\lambda\in M$. Auf $B_*$ ergeben D2* und $c_\mu\ne0$ zunächst $w_\lambda(h)=b_0(l+g_1)+(c_\lambda/c_\mu)w_\mu(h)$. Mit (3) folgt dann

$$
r_\lambda=-\tfrac12(b_0+\alpha)g_1\quad\text{auf }B_*.
\tag{7}
$$

**hergeleitet (Prosa)** — Auf $B_*$ ergibt (7) $b_0g_1|_{B_*}\in M_{B_*}$, da $r_\lambda,g_1\in M$. Auf den anderen Blöcken folgt dieselbe Inklusion aus der Invarianz unter $b_0$. Damit ist $g_1\in\ker B$. Außerdem gehört $g_1$ zu $S$, weil $g_1=u_\lambda(h)-l$ und L2 gilt. Folglich

$$
u_\lambda(\ker(u_\mu|_H))\subseteq L,\qquad
w_\mu(\ker(u_\mu|_H))\subseteq L\cap U.
\tag{8}
$$

**hergeleitet (Prosa)** — (7) verallgemeinert C21 (21.11) durch den Abzug von $b_0l$. Die Y-Werte fallen in $r_\lambda$ genau weg. (8) verwendet nur $L=S\cap\ker B$, die Ableitung und die Blockinvarianz. [C21 §5.3, (21.11)](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

**hergeleitet (Prosa)** — Falls $u_\mu(H)\ne0$, folgt $L\cap U=0$ wie in C21 §5.2. Läge $v_0$ in $U$, so gehörten $b_0v_0,v_0,\ell v_0,c_\lambda v_0$ zu $M$, der letzte Vektor nach der Kopplung (2). Auf $B_*$ läge dann nach (4) auch $\ell b_0v_0=\ell_* b_0v_0+\alpha(\ell-\ell_*)v_0-c_\lambda v_0$ in $M_{B_*}$. Auf den übrigen Blöcken gilt das durch $\ell$-Invarianz. Es folgte $P(\ell b_0v_0)=0$, während (1) wegen $\Xi(b_0v_0)=v_0$ das Bild $\zeta\ne0$ gibt. [C21 §5.2](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

**hergeleitet (Prosa)** — Für $u_\mu(H)\ne0$ gilt nun auf $\ker(u_\mu|_H)$ nach (8) $w_\mu=0$ und $u_\lambda(h)\in L$. Dann verschwindet $\psi(h)$ auf $B_*$ nach D2*. Für $e=u_\lambda(h)$ liegt $c_\lambda\psi(h)=b_0 e-w_\lambda(h)$ in $M$ und verschwindet auf $B_*$, also liegt der Vektor in $N$. Sein $\Xi$-Bild ist $e$, weil $\Xi(b_0 v_0)=v_0$. Daher $e=0$, wie im Hilfswiderspruch C21 §4.2. Beide ersten Fehler laufen dann über dasselbe Funktional vom Rang eins auf $H$, sobald $u_\lambda|_H\ne0$. Falls $u_\mu(H)=0$, gibt (8) unmittelbar $u_\lambda(H)\subseteq L$, ebenfalls mit einem gemeinsamen Funktional vom Rang eins bei $u_\lambda|_H\ne0$. [C21 §4.2](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Abschlüsse und Reichweite

### Tupel A

**hergeleitet (Prosa)** — Der feste Block ist ausgeschlossen. Im bewegten Block widerspricht der so erhaltene Rang $\operatorname{rk}(u_\lambda|_H)\le1$ dem Eingang $H_\lambda=H$ und $\varepsilon\ge2$ aus C15 B2. Das erfasst $t_\lambda=1,2$ sowie $\varepsilon=2,3$ in den dortigen zulässigen Kombinationen. Innerhalb des gemeinsamen Rahmens bleibt für das Tupel kein Blockzweig übrig. [C15 B2](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md)

| Stelle | Wirkung von $g=1$ oder $s=2$ gegenüber C18–C21 |
|---|---|
| **hergeleitet (Prosa)** — C18 A1–A2 und C20 §0 | $S\subsetneq K'$, $\dim\ker B=2$, $\dim(S\cap\ker B)=1$. Die gerichtete Projektion kann nach C15 B2 Rang zwei haben. Die Rechnung verwendet weder $\dim E=2$ noch $E_\lambda=E$. Die Rolle von $H=h_0P_1\oplus Fh'$ übernehmen $H=V_0P_1$ und der generische Abschluss aus B2. Der Abstieg aus (18.2) hätte mit $\dim V_0=2$ keinen Widerspruch der Form $2>1$. |
| **hergeleitet (Prosa)** — C19 §2 und C20 §2.1 | Die Kopplung (2) ist auf $S$ definiert. Für $\kappa(H_\mu)\subseteq K'$ schließt erst (5) die Projektionslücke. Die $\Xi$- und Trägerrechnungen verwenden die Gerade $S\cap\ker B$. |
| **hergeleitet (Prosa)** — C20 §2.2–§2.3 | L4 gilt auf $H_\mu$ mit konstanter Richtung. Für die Schlusskette genügt ein Nichtnullvektor in dem jetzt zweidimensionalen $V_0$. |
| **hergeleitet (Prosa)** — C20 §1, §3 und C21 §1 | Die Rohidentitäten des bewegten Blocks bleiben verfügbar. Die Rangzweige mit $\omega=1$, die zweidimensionale Kernnormalform (18.9) und der daraus gewonnene Zeuge $e_{\mathcal R}$ hängen an den Daten für $m=10$ und werden hier durch (6)–(8) umgangen. A hat $\dim HP_2=14$ und $\dim H=5$. |
| **hergeleitet (Prosa)** — C21 §§2–3 und §4.1 | (21.3)–(21.6) gelten mit (5). Die Folgerung auf die Projektionsgerade aus (21.9) braucht in der Vorlage $\dim B(E)=1$ und einen Operator $A$ auf $E$. Hier genügt (1) aus $K''=K'+M$ und dem Quotienten $M/N$; (6)–(8) arbeiten ohne diese beiden zusätzlichen Eingänge. |
| **hergeleitet (Prosa)** — C21 §§4.2–5 | §4.2 und §5.2 tragen mit $L$ und der Kopplung (2). (7) übernimmt die Multiplikation aus §5.3 auch bei einem $L$-Anteil von $u_\lambda(h)$. Daher genügen (8) und der Rang aus C15 B2 anstelle der Falltrennung nach $\nu$, der Eigenraumgrenze, des Y-Zeugen und der Punktbedingung aus §5.3. |

### Tupel B

**hergeleitet (Prosa)** — Der feste Block ist ausgeschlossen. Im bewegten Block liefert (8) im verlangten Zweig $\nu=1,\ A=0$, also $u_\mu(H)=0$, den Rang $\varepsilon_H\le1$. Wegen $\varepsilon_H>0$ ist das ein gemeinsames Funktional vom Rang eins und widerspricht (A15.2). Damit entfällt der Zweig auch bei $h_*=1$. Die Rechnung benutzt den Rang auf $H$; $\dim(H_\lambda/H)\le1$ aus C15 B1 spielt darin keine Rolle. [C15 A1 und B1](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C21 §§5.1, 5.3 und 7](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

**hergeleitet (Prosa)** — Auch wenn $u_\mu(H)\ne0$, liefert die gemeinsame Blockrechnung ein gemeinsames Funktional vom Rang eins und damit denselben Widerspruch. Das erfasst die in C15 B1 beschriebenen Möglichkeiten mit $\varepsilon_H=1$ oder $2$, einschließlich $t_\lambda=0<t_{\rm all}$. Die Voraussetzungen $E_\lambda=u_\lambda(H)=E$ und Faktorisierung aus C21 §7 werden für den Ausschluss durch die neue Rangfolgerung ersetzt. Innerhalb des gemeinsamen Rahmens bleibt für B kein Blockzweig übrig. [C15 B1, „Was beim ersten Tupel verbleibt“](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C21 §7](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

### Offene Reste

**offen** — Die beiden anderen Zeilen für $m=11$ in der Landkarte liegen außerhalb dieser Herleitung. Eine unabhängige Lesung der neuen Projektionsrechnung (5) und der Verallgemeinerung (7)–(8) steht aus. [Landkarte, §2.2](../steigung-150-31/stand.md)

## Quellen für die Übertragung

**übernommen (Quelle)** — Für A sind C15 B2, C20 §5 und das Urteil zu C20 §5 maßgeblich; die feste Rechnung verwendet C19 §2 und C20 §2, die bewegte C21 §§2–5. Für B sind C15 A1, B1 samt Restabschnitt, C20 §§2 und 5 sowie C21 §§3–5 und 7 maßgeblich. Die Fassungen mit den Lesungen sind im Begleitbericht auf den gemeinsamen Quellstand festgelegt. [Begleitbericht](bericht.md)
