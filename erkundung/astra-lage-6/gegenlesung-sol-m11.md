Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der beiden Tupel bei m elf

Unter SC, FE und $2\ne0$ tragen (5)–(8). Im festen Block endet die Rechnung für alle drei betrachteten Tupel an der Injektivität von $\Theta$. Im bewegten Block erhält man auf $H$ ein gemeinsames erstes Fehlerfunktional. Bei A widerspricht sein Rang der unteren Schranke zwei. Bei B und bei $m=10$ widerspricht seine Existenz (A15.2). Für $m=10$ lässt sich sogar der Eingang $t_{\rm all}>0$ vor jeder Aufteilung nach $t_\lambda$ gewinnen.

Die Abschnittsbezeichnungen folgen Sols Herleitung. C mit einer Nummer bezeichnet die entsprechende Datei der [Quellenliste](bericht.md). Alle Produkte von Koordinatenvektoren sind punktweise. Eine Einschränkung auf $\Omega$ oder einen Block wird bei der Einbettung in den Gesamtraum durch null fortgesetzt.

## Teil eins · Gegenstand und Rahmen — nachgerechnet, kein Einwand

Die Tupel stehen in der Reihenfolge $(v,g,d,e,h_*,n,s)$. DIM1 ergibt $x=3+1+2=6$ für A und $x=3+2+1=6$ für B. Es gilt $\lceil266/5\rceil=54$, $5\cdot54-24\cdot11=6$, bei $r=55$ dagegen $x=11$. Mit $k=r-3m$, $\dim S=k-g$, $\dim Z=3m-\dim S$ und $\dim K''=k+\dim Z+d$ ergeben sich die folgenden Dimensionen.

| Tupel | $k$ | $\dim S$ | $\dim Z$ | $\dim K''$ | $\dim H$ | $\dim V_0$ | $h_*$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| A bei $m=11$ | 21 | 20 | 13 | 35 | 5 | 2 | 0 |
| B bei $m=11$ | 21 | 21 | 12 | 34 | 4 | 1 | 1 |
| Fall 2 bei $m=10,\ r=49$ | 19 | 19 | 11 | 31 | 4 | 1 | 0 |

Wir rechnen über dem Funktionenkörper der Scherung. $\lambda=(1,T)$ hat bezüglich $z$ konstantes, generisches $T$. Daher ist $c_\lambda=c_1+Tc_2$ an jeder Rang-zwei-Stelle ungleich null. Auf $Y$ verschwinden beide $c_i$. $H=\{h\in J:a_1h,a_2h\in J\}$ und $V_0$ ist der entsprechende Abschluss in $H$. Für $h\in H_\rho$ gilt $a_\rho h\in J$. Damit sind

$$
 u_\rho=\pi(a_\rho h)-a_\rho\pi(h)+c_\rho h,\qquad
 w_\rho=b_0\pi(a_\rho h)-b_\rho\pi(h)
$$

dort definiert. Das Tripel $(-a_\rho h,\rho_1h,\rho_2h)$ gehört zu $\ker\sigma=J^3_0$. Sein Fehlerpaar ist $-(u_\rho,w_\rho)$, sein $\Theta$-Bild ist $c_\rho h$. Subtraktion gibt $b_0u_\rho-w_\rho=c_\rho(\pi(h)+b_0h)=c_\rho\psi(h)$ mit $\psi(h)=(\pi(h)+b_0h)|_\Omega$. Das ist D2* auf dem benötigten größeren Raum. [Übergabe §§1–1.2, 2.2, 5.1](../steigung-150-31/uebergabe-chatgpt.md)

## Eingänge · Tupel A — nachgerechnet, kein Einwand

Für eine Basis $h_1,h_2$ von $V_0$ ist $h_iP_2\subseteq J$. K35 gibt injektive Auswertung bis Grad drei auf jedem $h_i$. Die dreidimensionalen Räume $h_iP_1$ schneiden sich in mindestens einer Dimension, da sie in $H$ liegen. Zwei unabhängige Schnittpaare ergäben durch Kreuzmultiplikation eine formale quadratische Gleichheit auf $h_1$. Zwei teilerfremde Linearformen auf derselben Seite zwängen die gegenüberliegenden Formen zu demselben skalaren Verhältnis. Eine nichttriviale Linearkombination von $h_1,h_2$ in $J$ würde durch eine Linearform annulliert, entgegen K35. Also ist der Schnitt eine Gerade und $V_0P_1=H$. Schreibe $h_1 f=h_2 g$ mit unabhängigen Linearformen. Für $h_1 A=h_2 B$ in Grad zwei gilt formal $gA=fB$ durch K35 in Grad drei. Somit $(A,B)=(fD,gD)$ für $D\in P_1$. Der Schnitt in Grad zwei hat Dimension drei. Es folgt $\dim HP_1=6+6-3=9$, $\rho_H=3n-9=6$ und wegen $h_*=0$ nach Q14 $\dim HP_2=30-(3\cdot6-2)=14$. [C15 B2](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C4 §3, K35](../steigung-150-31/quadratisch/chatgpt-4-kette.md) · [C2 §5](../steigung-150-31/quadratisch/chatgpt-2-606-125.md)

Für die Multiplikationen $H/V_0\to HP_1/H$ sind der Rang der Paarabbildung drei und die Dimension der Bildsumme vier. R3 liefert $7\le3r_P$, mithin generischen Rang drei und $D_\lambda(H)=V_0$. Weil $3n-s=13=\dim J^3_0$, stammt jede Syzygie von $J$ aus den drei Koszul-Familien auf $H$. In Koordinaten $(1,\ell,a_\perp)$ hat insbesondere $(-\ell x,x,0)$ eine solche Darstellung. Die letzte Komponente null zwingt den gemischten Koeffizienten in $D_\lambda(H)$, die zweite gibt $x\in H+a_\perp D_\lambda(H)=H$. Daher $H_\lambda=H$. Auch die zweite in B2 angegebene Sättigung hat die passenden Zahlen $3m-n=28=3k-\dim K''$. Hier braucht man nur die erste. [C3 §4, R3](../steigung-150-31/quadratisch/chatgpt-3-ausrichtung.md) · [C18 A1.2](../steigung-150-31/quadratisch/chatgpt-18-m10-korrektur-fehlerzweige-graph.md)

D1b verwendet vor Einsetzen der oberen Schranke für $\varepsilon$ den Verlust $6n-\dim HP_2\le12\varepsilon+h_*-2\nu$. In der Tat kosten die drei $\Omega$-Zeilen in Q18 höchstens $3\dim E_e\le6r_e$, während $b_e+r_e\le\varepsilon+\omega$, $\omega\le\varepsilon-\nu$ und $q_Y\le4\nu+h_*$. Damit ist $16=30-14\le12\varepsilon$. Astra (4) gibt $\varepsilon\le d_\Omega+t_\lambda$, (4c) gibt $t_\lambda\le d_\Omega+g$. Bei $d_\Omega=0$ ergäbe (4a) zusammen mit FE $E=0$. Also $d_\Omega=1$, $\varepsilon\ge2$ und $1\le t_\lambda\le2$. Folglich $t_{\rm all}>0$. D1a greift mit $g=1<3$. Das ist genau der Eingang, an dem die ältere Gegenlesung die Projektion von $\kappa(H_\mu)$ offenließ. [C12 §§1–2](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md) · [Astra-Lage drei (3)–(4c)](../astra-lage-3/antwort.md) · [Astra-Lage fünf, C20 §5](../astra-lage-5/gegenlesung-m10-fall2.md)

## Eingänge · Tupel B — nachgerechnet, kein Einwand

Für $0\ne h_0\in V_0$ hat $h_0P_1$ nach K35 Dimension drei. Also $H=h_0P_1\oplus Fh'$ und $\dim HP_2\le\dim h_0P_3+\dim h'P_2=10+6=16$. Die Kettenbedingungen sind $h_0P_2\subseteq J,\ h'P_1\subseteq J$. Bei $d_\Omega=0$ wäre $M=U\oplus Z$ unter beiden $a_i$ stabil, damit nach FE auch unter $b_0$. Es folgt $B(E)=P(b_0Z)=0$ und aus (4) $E=0$. L4, D2* und Q18 gäben $24\le\dim S=21$. Somit $d_\Omega=1$. Für die Positivität von $\varepsilon_H=\operatorname{rk}(u_\lambda|_H)$ genügt L3a, $\dim E\le2g+3d=3$. Wäre $\varepsilon_H=0$, so ergäbe der Koeffizientenvergleich in $T$ auf einer richtungsunabhängigen Basis $u_1(H)=u_2(H)=0$. Die gleichzeitige Ableitung in den ursprünglichen Koordinaten gibt $2w_i(h)=-u_i(h^d)=0$ mit demselben $h^d\in H$. D2* liefert $\psi(H)=0$. Also $H_e=H$, $E_e=0$ und Q18 würde $24\le16+q_Y\le19$ verlangen. Das gilt auch vor jeder Aussage über $R$. [C15 B1](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C6 §§4.1–4.2](../steigung-150-31/quadratisch/chatgpt-6-m10.md) · [C3 §3, R1](../steigung-150-31/quadratisch/chatgpt-3-ausrichtung.md)

**Der Nullzweig.** Sei $t_{\rm all}=0$. L2 und L1 geben $E\subseteq L=S\cap\ker B$, $\dim L=d=1$. Wegen $\varepsilon_H>0$ gilt $E=L=Fv_0$. Schreibe $u_i|_H=\varphi_i v_0$. Abhängigkeit der Funktionale ergäbe die unten nachgerechnete Konfiguration (A15.2). Sind sie unabhängig, so nimmt $(\varphi_1,\varphi_2)$ sowohl $(1,0)$ als auch $(0,1)$ an. Der dritte Koszul-Fehler $a_2u_1-a_1u_2$ liegt in $E$. Damit $a_i v_0\in Fv_0$, also liegt $I=\operatorname{supp}v_0$ auf einem gemeinsamen Niveau von $(a_1,a_2)$. Hier genügt die Inklusion der drei Koszul-Bilder in $E$ trotz der zusätzlichen Syzygie bei $h_*=1$.

Wähle zwei unabhängige, bezüglich $z$ konstante Richtungen $\rho,\rho'$ mit $c_\rho,c_{\rho'}$ auf $\Omega$ nirgends null. Das ist nach konstanter transzendenter Erweiterung möglich, weil nur endlich viele Richtungen ausfallen. Die zugehörigen Kernhyperräume in $H$ sind verschieden, da die $\varphi_i$ unabhängig sind. Auf jedem Kern liegt $w_\rho$ nach L4 in $u_\rho(H_\rho)\cap U\subseteq Fv_0\cap U$. D2* gibt $\psi=-w_\rho/c_\rho$ auf $\Omega$, also Träger in $I\cap\Omega$, auch wenn $v_0|_Y\ne0$ (dann ist der Schnitt mit $U$ null). Die beiden Kerne spannen $H$. Aus

$$
 c_i h_0=a_i\psi(h_0)-\psi(a_i h_0)+u_i(h_0)|_\Omega
$$

folgt derselbe Träger für $c_i h_0$. Auf $Y$ sind beide Produkte null, auf $I\cap\Omega$ sind sie nach FE jeweils ein skalares Vielfaches von $h_0|_{I\cap\Omega}$. Ihr Spann hat Dimension höchstens eins. T7 bildet aber die unabhängigen Tripel $(-a_1h_0,h_0,0)$ und $(-a_2h_0,0,h_0)$ injektiv auf diese beiden Produkte ab. Das schließt $t_{\rm all}=0$ aus, auch bei leerem $I\cap\Omega$. [C2 §3, Q20](../steigung-150-31/quadratisch/chatgpt-2-606-125.md) · [C10 §1](../steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md) · [Übergabe §§4.3, 5.2–5.4](../steigung-150-31/uebergabe-chatgpt.md)

**Positiver Gesamtrang.** Nun liefert D1a $R=1$. Für $j\in J^3_0$ gilt $b_0u(j)-Q(j)=-\sum_i c_i(\pi(j_i)+b_0j_i)$, denn $\Theta(j)=\sum_i c_i j_i$. Jeder Term $c_i\pi(j_i)$ liegt nach Brent in $K''$. Mit $\pi(j_i)+b_0j_i=2\pi(j_i)-\kappa(j_i)$ folgt P1, $B(u(j))=\sum_iP(c_i\kappa(j_i))$. Hier ist $\kappa(J)\subseteq K'=S$. Schreibt man jedes $\kappa(j_i)$ in $JP_1$, vertauscht T17 die Produkte modulo $K''$. Da $c_kJ\subseteq M$, folgt $B(E)\subseteq P(a_1 M)+P(a_2 M)$. Dieser Raum hat Dimension $R=1$, und $E\cap\ker B\subseteq L$. Damit $t_{\rm all}=1$ und $\dim E\le2$. Die Rechnung lässt $t_\lambda=0$ zu. Für B1 gibt $\dim HP_1\in\{8,9\}$ aus dem Schnitt in C6 §4.2 (K35 und $n=4,s=1$) in R3 den gemeinsamen Rang drei und eine mindestens vierdimensionale Bildsumme. Daher $D_\lambda(H)=V_0$. Die Abbildung $x\mapsto(-\ell x,x,0)$ in den Koszul-Quotienten von $J^3_0$ hat aus demselben Komponentenargument wie bei A den Kern $H$. Hier hat der Quotient Dimension $h_*=1$, also $\dim H_\lambda/H\le1$. C18 §0 korrigiert ausdrücklich den Schluss $E=v_0P_1$ außerhalb des Nullzweigs. Keine der beiden Aussagen wird für den Rang auf $H$ gebraucht. [C12 §1](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md) · [C18 §0](../steigung-150-31/quadratisch/chatgpt-18-m10-korrektur-fehlerzweige-graph.md)

## Der verwendete Satz aus C15 A1, (A15.2) — nachgerechnet, kein Einwand

C15 A1 betrachtet $H=h_0P_1\oplus Fh'$ mit $n=4,s=1,\dim E\le2$. Angenommen, für zwei unabhängige Richtungen gilt $(u_\lambda,u_\mu)=\varphi(p,q)$ mit $p\ne0$ und $\operatorname{rk}\varphi=1$. Auf $C=\ker\varphi$ verschwinden beide Koordinatenfehler. R1 gibt durch gemeinsame Ableitung $w_i=-u_i(h^d)/2$ mit $h^d\in H$. Daher auf $C$ zugleich $(w_\lambda,w_\mu)\in F(p,q)$ und $w_\rho=-c_\rho\psi$. Für eine symmetrische Relation $(h_{ij})$ mit Einträgen in $C$ ist die $i$-te Q17-Zeile $\sum_j a_j\psi(h_{ij})$, wie Einsetzen von $u_j(h_{ij})=0$ zeigt. Die vierte Komponente ist $u(j)|_Y$ für die Kontraktion $j_i=\sum_l a_lh_{il}$. Bei verschwindendem Zeilenfehler und verschwindender vierter Komponente gilt $u(j)=-2\Theta(j)$ global. $K'\cap Z=0$ und T7 geben $j=0$. Dann ist das $\Theta$-Bild jeder Zeile auf $\Omega$ wegen des Zeilenfehlers null und auf $Y$ wegen $j_i=0$ null. Nochmals T7 gibt die Nullmatrix.

In $C\cap h_0P_1$ liegen zwei unabhängige Elemente $h_0f,h_0g$. Die lineare Relation $g(h_0f)-f(h_0g)$ hat drei unabhängige formale Vielfache in Grad zwei. Wäre $\psi(C)=0$, müsste Q17 diesen mindestens dreidimensionalen Raum allein nach $E|_Y$ der Dimension höchstens zwei injizieren. Also $\psi(C)=F(p/c_\lambda)$ auf $\Omega$, $p,q\in U$ und $q=(c_\mu/c_\lambda)p$ dort. Die Aussagen über $q$ folgen durch Auswerten des gemeinsamen Paars an einem $h$ mit $\psi(h)\ne0$.

* Sind $p,q$ unabhängig, gibt der Kommutator $u_\lambda(m_0h_0)-u_\mu(\ell h_0)=m_0u_\lambda(h_0)-\ell u_\mu(h_0)$ die Gleichung (A15.1). Für $\varphi(h_0)=0$ wäre $C=h_0P_1$, $\dim K_2(C)=18-10=8$. Dann $E=Fp+Fq\subset U$, also $q_Y=0$, und die sechs symmetrischen Einträge mit Werten in der Geraden $\psi(C)$ gäben in Q17 Rang höchstens sechs. Sonst setze $f=\ell-\varphi(\ell h_0)/\varphi(h_0)$ und $g=m_0-\varphi(m_0 h_0)/\varphi(h_0)$. Dann $x=h_0f,\ y=h_0g\in C$ und $gp=fq$. Auf $\operatorname{supp}p$ folgt $\psi(y)=(c_\mu/c_\lambda)\psi(x)$ aus der Produktformel für $\psi$. Der Quotient ist dort nicht konstant, weil $p,q$ unabhängig sind. Da beide Werte in $F(p/c_\lambda)$ liegen, sind sie null. Die formale Nichtnullrelation $X_0(gx-fy)$ hat somit alle Zeilenfehler null. Ihre Kontraktion ist $\tfrac12 h_0(f(a)\mathbf g-g(a)\mathbf f)$, mit den Koeffizientenvektoren der homogenisierten Formen. Das ist eine Kombination der Koszul-Tripel auf $h_0$. Q20 gibt für sie Y-Fehler null, da $u_i(h_0)|_Y=0$. Widerspruch zu Q17.
* Bei proportionalen $p,q$ kann man durch Subtraktion eines Vielfachen von $\lambda$ die Richtung $\mu$ so wählen, dass $q=0$. Daher ist $c_\mu=0$ auf $\operatorname{supp}p$. Falls $\varphi(h_0)=0$, folgt aus dem Kommutator $\varphi(m_0h_0)=0$. Die Produktformel für $\psi$ zwingt $c_\mu h_0$ zum Träger von $p$, wo es verschwindet. Das widerspricht T7. Sonst gibt der Kommutator $m_0p=t p$ mit $t=\varphi(m_0h_0)/\varphi(h_0)$. Für $D=m_0-t$ ist $x=h_0D\ne0$ nach K35, $x\in C$ und $\psi(x)=0$, da $D=c_\mu=0$ auf dem Träger von $p$. Ergänze $x$ durch $y=h_0g$ in $C\cap h_0P_1$. Die Nichtnullrelation $yD^2-xDg$ hat Zeilenfehler null wegen $D\psi(y)=0=\psi(x)$. Ihre Kontraktion ist $\tfrac{x}{2}(g(a)\mathbf D-D(a)\mathbf g)$. Die Koszul-Fehler auf $x$ verschwinden auf $Y$. Q17 gibt denselben Widerspruch.

So ist insbesondere der Fall eines identisch verschwindenden zweiten Funktionals erfasst. Der Nachweis für $h_*=1$ benutzt bei den speziellen Relationen nur ihre ausdrücklichen Koszul-Kontraktionen. Die Zusatzsyzygie darf weiterhin einen Y-Fehler haben. [C15 A1.1–A1.3](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C2 §§1, 3](../steigung-150-31/quadratisch/chatgpt-2-606-125.md)

## Gemeinsame Blockrechnung · Quotienten und Kopplung (1), (2) — nachgerechnet, kein Einwand

Setze $P:F^r\to F^r/K''$, $B(x)=P(b_0x)$ auf $K'$, $M=K''\cap F^\Omega$, $N=U\oplus Z$ mit $U=K'\cap F^\Omega$. Nach T7 zerlegt sich jedes $y$ eindeutig als $k'+\Theta(j)$, denn die $3m$ Bilder der $b_iq_k$ bilden eine Basis modulo $K'$. $\Xi(y)=\sigma(j)$ ist surjektiv auf $S$ mit Kern $K'\oplus Z$. Auf $\ker\sigma$ ist $\Theta(j)=\sum c_i j_i$ auf $\Omega$ getragen. Für $x=\sigma(j)$ liegt $\Theta(j)-b_0 x=\sum c_i j_i$ nach T17 in $K''$. Weil $\ker\Xi\subseteq K''$ (K1), ist $B(x)=0$ genau für $x\in\Xi(K'')$. Dies gibt L1, $L=\Xi(K'')$ mit $\dim L=d=1$. Auch L2 hat hier keine Profilvoraussetzung. Die totale Ableitung von $\sum_i A_i(z)q_z\xi_i=0$ gibt nach Division durch $D_z=A_0(z)$ genau $u(j)=\sum_i a_i q_z\dot\xi_i\in S$. [Übergabe §§1.1, 4.3, 5.2](../steigung-150-31/uebergabe-chatgpt.md)

Auf $M$ gilt $\ker\Xi=N$, da $Z$ auf $\Omega$ getragen ist. Aus $\dim M/N=d_\Omega=d=1$ folgt $\Xi(M)=L$. Für $y\in K''$ kann man daher ein $m'\in M$ mit $\Xi(y)=\Xi(m')$ abziehen. Es bleibt $y-m'\in K'\oplus Z$, wobei $Z\subset M$. Das gibt $K''=K'+M$ auch bei $g=1$. Äquivalent hat $K''|_Y/K'|_Y$ Dimension $d-d_\Omega=0$. Dagegen hat $\ker B$ auf ganz $K'$ nach T8 Dimension $g+d$, bei A also zwei.

**Warum ein einziger Block genügt.** $T_i:M/N\to F^\Omega/M$ ist durch $[x]\mapsto[a_i x]$ definiert, da $a_iN\subseteq M$. Der Zielquotient bettet sich unter $P$ ein. Bei $R=0$ wäre $M$ unter den $a_i$ stabil, durch Interpolation nach FE auch unter $b_0$. Dann ergäbe (4a) $t_{\rm all}=0$. Bei $R=2$ wären $T_1\eta,T_2\eta$ für einen Klassenerzeuger unabhängig. Für $x\in N$ ergibt Kommutativität aus $[a_i x]=b_i(x)\eta$ in $M/N$ die Gleichung $b_2(x)T_1\eta=b_1(x)T_2\eta$. Damit stabilisieren $a_i$ den Raum $N$. Ebenso gibt T17 $T_1[c_2 j]=T_2[c_1 j]$, mithin $c_iJ\subseteq N$. Interpolation auf den Fasern, auch für $1/c_\lambda$, liefert $S|_\Omega,\Theta(J^3)|_\Omega\subseteq N$. T7 lässt höchstens $g$ Dimensionen außerhalb $N$ in $F^\Omega$, gebraucht würden $\dim M/N+\dim F^\Omega/M\ge1+2$. Für die drei vorliegenden $g$ gilt $g<3$. Dies ist die Einschränkung, unter der wir D1a verwenden.

Bei $R=1$ gibt es eine Nullrichtung $\mu$ und $T_\lambda\ne0$ für generisches $\lambda$. Jetzt ist $N$ genau der gemeinsame Kern der Multiplikationsbedingung in $M$ (Inklusion und Kodimension eins). Die Blockprojektoren aus FP3 stabilisieren $M$ und kommutieren mit den $a_i$, also zerlegen sie auch $N$. Genau ein Block $B_*$ trägt $M/N$. Auf jedem anderen Block ist $N_B=M_B$ stabil unter $a_1,a_2$ und daher unter sämtlichen Faserfunktionen durch Interpolation, insbesondere unter $b_0,c_i$ nach FE. Auf $B_*$ ist $m_0=a_\mu=t_*$ konstant, da $m_0$ im Stabilisator von $M$ liegt. Wäre $b_0$ dort affin in $a$, so läge auch $b_0Z|_{B_*}$ in $M_{B_*}$ nach K1 und Blockprojektion. Das ergäbe wieder $P(b_0Z)=0$. Es gibt also mindestens drei kollineare Faserpunkte. Für diese Geometrie liefert FP5 die Grade null und eins. Das Kreuzprodukt zweier Rohspalten hat Grad höchstens zwei. Bei Grad zwei und Koeffizientenspann höchstens zwei erzwingt die teilerfremde Darstellung $(p,q,0)$ Rang höchstens eins der linearen Spalten. Bei Koeffizientenspann drei hat die Normale die Form $(1,z,z^2)$ in konstanten Koordinaten. Die Spalten sind dann $(-zA,A-zB,B)$, sodass sämtliche Rohableitungszeilen im Zeilenspann liegen und $b_0$ affin wäre. D1a liefert also die Blockhypothesen von FP5 auch ohne $t_\lambda>g_\lambda$. [C8 §§B.3–B.4.1](../steigung-150-31/quadratisch/chatgpt-8-rangschranke.md) · [C12 §1](../steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md)

Wähle $\Xi(\eta)=v_0$ in $M$. Dann $\zeta=P(\ell\eta)=T_\lambda[\eta]\ne0$, $\ell=a_\lambda$. Bei $\Xi(y)=qv_0$ liegt $y-q\eta\in K'\oplus Z$. Multiplikation mit $\ell$ führt diesen Kern nach K1 in $K''$. Das gibt **(1)**. Für $x=\sum a_i j_i\in S$ definiert $\Xi(\sum c_i j_i)=\gamma v_0$ einen Skalar. Wegen $b_0x=\Theta(j)-\sum c_i j_i$ ist $\Xi(b_0 x)=x-\gamma v_0$, also $\gamma$ darstellungsunabhängig. T17 folgt durch Subtraktion der beiden Brent-Produkte $a_i(a_k\pi(j)-b_kj)$ und $a_k(a_i\pi(j)-b_ij)$. Daher $P(c_\rho a_i j_i)=P(a_\rho c_i j_i)$, auch bei $i=0$ (beide null). Summation und (1) liefern $P(c_\lambda x)=\gamma\zeta$. Für $\rho=\mu$ liegt $m_0 M\subseteq M$, also $P(c_\mu x)=0$. Damit gilt **(2)** auf $S$, mit $L=S\cap\ker B$ für beide Tupel. [C19 §2.1](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md) · [C21 §4.1](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Projektion in der Nullrichtung · (3) bis (5) — nachgerechnet, kein Einwand

Die Normale wird primitiv als $n=(-t_*,\mu_1,\mu_2)$ gewählt. Im festen Fall annulliert sie beide Koeffizienten von $A+zB_{\rm roh}$ jeder Spalte. Wegen $n\cdot a=0$ folgt $c_\mu=n\cdot b=0$ auf $B_*$. Im bewegten Fall seien $n=n_0+zn_1$ mit unabhängigen konstanten Koeffizienten. Es gilt $n_0 A=n_1 B_{\rm roh}=0$, $n_0 B_{\rm roh}=-n_1 A$. Bei $n B_{\rm roh}=0$ lägen beide Rohvektoren in $\ker n_0\cap\ker n_1$ der Dimension eins. Jede Stelle in $B_*\subseteq\Omega$ hat aber Rang zwei. Folglich $c_\mu=n B_{\rm roh}/D_z\ne0$ an jeder solchen Stelle.

Aus $a'=c$, $b'=-b_0b$ und $b_0'=-b_0^2$ folgt $c'=-2b_0c$. Differenziert man $n\cdot a=0$ zweimal, erhält man $n_1a=-c_\mu$, $2n_1c=2b_0c_\mu$. Mit $\mu'=\alpha\mu+\beta\lambda$ ist dies **(3)**, $b_0c_\mu=\alpha c_\mu+\beta c_\lambda$ auf $B_*$. Bei $\beta=0$ wäre $b_0$ dort konstant. Damit sind die räumlichen Teile von $n_0,n_1$ unabhängig und haben einen eindeutigen gemeinsamen affinen Nullpunkt $P_*$ der beiden vollen Gleichungen. Wegen $n_1(a-P_*)=-c_\mu$ und $\mu(a_{\rm sp}-P_{*,{\rm sp}})=0$ ist $c_\mu=-\beta(\ell-\ell_*)$. Einsetzen in (3) liefert $b_0(\ell-\ell_*)=\alpha(\ell-\ell_*)-c_\lambda$, also **(4)**. [C19 §1.2](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md) · [C20 §1](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md) · [C21 §2](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

**Der globale Schritt in (5).** Für jedes $j\in J$ sind $c_\mu j,c_\lambda j\in M$ nach T17 mit Index null und wegen $c_i|_Y=0$. Für jeden Block $D$ liegt also $(c_\mu j)|_D$ in $M_D$. Für $D\ne B_*$ stabilisiert $b_0$ diesen Raum. Auf $B_*$ ist $(b_0c_\mu j)|_{B_*}$ im festen Fall null, im bewegten Fall nach (3) die Linearkombination $\alpha(c_\mu j)|_{B_*}+\beta(c_\lambda j)|_{B_*}$ in $M_{B_*}$. Die Blocksumme ist direkt und der Y-Anteil ist null. Also $b_0c_\mu j\in M$ global. Die Brent-Gruppen geben separat $b_\mu\pi(j),b_0\pi(j)\in K'$, daher $c_\mu\pi(j)=b_\mu\pi(j)-m_0b_0\pi(j)\in K''$. Subtraktion ergibt $P(c_\mu\kappa(j))=0$ auf **ganz $J$**. Hier wird weder $j|_D\in J$ noch $\kappa(j)\in S$ verlangt.

Für $h\in H_\mu$ gibt D2* nach Projektion $B(u_\mu(h))=P(c_\mu(2\pi(h)-\kappa(h)))=-P(c_\mu\kappa(h))$. Das ist die gerichtete Form P2 mit ihrem Minuszeichen. L2 auf dem gerichteten Tripel liefert $u_\mu(H_\mu)\subseteq S$, zusammen also **(5)**. Bei $g=0$ gibt auch $\kappa(J)\subseteq S$ zusammen mit (2) die Projektion. Bei $g=1$ erfasst die Blockrechnung den zusätzlichen Anteil von $K'/S$.

Für $h\in H$ liegt $Q_3=b_\mu\pi(\ell h)-b_\lambda\pi(m_0h)$ nach Brent in $K'$. In $Q_3-m_0 w_\lambda+\ell w_\mu$ lauten die Koeffizienten von $\pi(\ell h),\pi(m_0 h),\pi(h)$ der Reihe nach $c_\mu,-c_\lambda,m_0c_\lambda-\ell c_\mu$. Das ist $c_\mu u_\lambda-c_\lambda u_\mu$, da sich die Produkte $c_\mu c_\lambda h$ aufheben. Die linke Seite liegt in $K''$. Nach (2) und L2 verschwindet $P(c_\mu u_\lambda)$. Für $f=u_\mu(h)\in L$ folgt $P(c_\lambda f)=0$, mithin $\gamma(f)=0$, $\Xi(b_0f)=f$. Ist $u_\mu(H)\ne0$, so gilt dies auf ganz $L$ und wegen des $\Omega$-Trägers $c_\lambda v_0\in M$. Das ist die benutzte Reichweite von (19.5)–(19.6). [Übergabe §§1.1, 2.2, 4.1–4.2](../steigung-150-31/uebergabe-chatgpt.md) · [C19 §2.4](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md)

## Fester Block — nachgerechnet, kein Einwand

Für $f=u_\mu(h)$ liefert D2* den Vektor $r=b_0f-w_\mu=c_\mu\psi(h)$. Die linke Seite liegt in $K''$, die rechte hat Träger in $\Omega$ und verschwindet auf $B_*$. Somit $r\in M$ und sogar $r\in N$, denn $M_D=N_D$ auf jedem übrigen Block. Andererseits $\Xi(r)=\Xi(b_0 f)=f$. Also $u_\mu(H)=0$.

Die konstante Normale hat nichtverschwindenden räumlichen Teil ($a_0=1$). In dieser Skalierung ist $\mu$ konstant bezüglich $z$. L4 ist anwendbar auf $H\subseteq\ker(u_\mu|_{H_\mu})$, also $w_\mu(H)\subseteq u_\mu(H_\mu)\cap U\subseteq L\cap U$. Für $0\ne v\in L\cap U$ ist $v\in N$. Wäre seine Komponente auf $B_*$ null oder auf nur einer Faser getragen, wirkten dort $b_0,c_\lambda$ auf $v$ skalar. Zusammen mit den übrigen Blöcken ergäbe dies $b_0v\in N,\ c_\lambda v\in M$. Dann gibt (2) zugleich $\gamma(v)=0$ und $0=\Xi(b_0v)=v$. Nach D2* ist $w_\mu=-c_\mu\psi$ auf $B_*$ null. Das Trägerargument erzwingt $w_\mu(H)=0$ und $c_\mu\psi(H)=0$.

Für jedes $0\ne h_0\in V_0$ liegen $h_0,m_0h_0$ in $H$. Die $\psi$-Identität von C10 §1, multipliziert mit $c_\mu$, ergibt $c_\mu^2h_0=0$ und damit koordinatenweise $c_\mu h_0=0$. Dies ist das $\Theta$-Bild des Nichtnulltripels $(-m_0h_0,\mu_1h_0,\mu_2h_0)$. T7 widerspricht. Die Schritte aus C20 §§2.1–2.3 brauchen nach (5) lediglich $s>0$. [C19 §2.2](../steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md) · [C20 §2](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md)

## Bewegter Block · Totale Ableitung (6) — nachgerechnet, kein Einwand

Sei $C_\mu=\ker(u_\mu|_H)$, $h=q_z\xi\in C_\mu$ und $q_z\eta_i=a_i h$. Hier existieren **beide** $\eta_i$, weil $h\in H$. Setze $R_i(X)=A_0(X)q_X\eta_i-A_i(X)q_X\xi$ mit $q_X=q-Xp_\beta$. Der Strich an $R_i$ hält $\xi,\eta_i$ fest. $R_i(z)=0$. Der lineare Taylorwert ist $B_0q_z\eta_i-D_zp_\beta\eta_i-B_iq_z\xi+A_i(z)p_\beta\xi=-D_z u_i(h)$. Der Koeffizient von $X^2$ ist $-B_0p_\beta\eta_i+B_i p_\beta\xi=-D_z w_i(h)$.

Schreibe $R_i^{d}$ für dasselbe Polynom mit $\dot\xi,\dot\eta_i$. Die erste totale Ableitung lautet

$$
 0=\sum_i\mu_i'R_i(z)+\sum_i\mu_i R_i'(z)+\sum_i\mu_iR_i^d(z).
$$

Die ersten beiden Summen sind null. Damit $q_z\sum_i\mu_i\dot\eta_i=m_0q_z\dot\xi$, also $h^d=q_z\dot\xi\in H_\mu$. Die totale Ableitung von $\sum_i\mu_i R_i'(z)=0$ hat die drei Summen

$$
 \sum_i\mu_i'R_i'(z)=-D_z u_{\mu'}(h),\quad
 \sum_i\mu_iR_i''(z)=-2D_z w_\mu(h),\quad
 \sum_i\mu_i(R_i^d)'(z)=-D_z u_\mu(h^d).
$$

Für die dritte Summe gilt die gerichtete Formel mit der gerade konstruierten kombinierten Fortsetzung. Eine einzelne $\dot\eta_i$ braucht keine Fortsetzung für $a_i h^d$ zu sein. Division durch $-D_z$ gibt $2w_\mu(h)+u_{\mu'}(h)=-u_\mu(h^d)$. Auf $C_\mu$ gilt $u_{\mu'}=\beta u_\lambda$. (5) gibt die Zugehörigkeit von $2w_\mu+\beta u_\lambda$ zu $L$. $w_\mu\in K'$ und $w_\mu|_Y=b_0u_\mu|_Y=0$ geben $w_\mu\in U$. Das ist **(6)**. [Übergabe §5.4](../steigung-150-31/uebergabe-chatgpt.md) · [C21 §3](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Bewegter Block · Der Abzug auf Y und der Kern in (7), (8) — nachgerechnet, kein Einwand

Setze $g_1=-2w_\mu(h)/\beta\in U$, $l=u_\lambda(h)-g_1\in L$ nach (6). Der Vektor $r_\lambda=b_0l-w_\lambda(h)$ liegt in $K''$, weil $l\in\ker B$ und $w_\lambda\in K'$. Auf $Y$ gilt $w_\lambda=b_0u_\lambda=b_0l$, da $g_1|_Y=c_\lambda|_Y=0$. Erst damit erhält man $r_\lambda\in M$, auch für $l|_Y\ne0$.

Auf $B_*$ gilt $-w_\mu=c_\mu\psi(h)$ und $c_\mu$ ist dort invertierbar. D2* und (3) liefern

$$
\begin{aligned}
w_\lambda
 &= b_0(l+g_1)+(c_\lambda/c_\mu)w_\mu\\
 &= b_0l+\bigl(b_0-\tfrac12\beta c_\lambda/c_\mu\bigr)g_1
  = b_0l+\tfrac12(b_0+\alpha)g_1 .
\end{aligned}
$$

Dies ist **(7)** einschließlich des Minuszeichens für $r_\lambda$. Es folgt $(b_0g_1)|_{B_*}=(-2r_\lambda-\alpha g_1)|_{B_*}\in M_{B_*}$. Auf den anderen Blöcken liegt das Produkt durch die $b_0$-Invarianz in $M_D$, auf $Y$ ist es null. Somit $b_0g_1\in M\subseteq K''$. Da $g_1\in U\subseteq K'$, ist $B(g_1)=0$ definiert. Außerdem ist $g_1=u_\lambda(h)-l\in S$ durch L2 und $L\subseteq S$. Also $g_1\in L\cap U$, $u_\lambda(h)=l+g_1\in L$ und $w_\mu(h)=-\beta g_1/2\in L\cap U$. Dies gibt **(8)** für jedes $h\in C_\mu$. Die Einschränkung von (21.11) auf $l=0$ entfällt genau durch den Abzug $b_0l$. [C21 §5.3](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Bewegter Block · Gemeinsames Funktional — nachgerechnet, kein Einwand

Wenn $u_\mu(H)\ne0$, spannt sein Bild $L$. Aus der Kopplung nach (5) folgen $c_\lambda v_0\in M$ und $\Xi(b_0v_0)=v_0$. Angenommen $0\ne v_0\in U$. Dann liegen $v_0,b_0v_0,\ell v_0$ in $M$ (Träger, $\ker B$, beziehungsweise $\ell K'\subseteq K''$). Auf $B_*$ liegt nach (4) auch

$$
 \ell b_0v_0=\ell_* b_0v_0+\alpha(\ell-\ell_*)v_0-c_\lambda v_0
$$

in $M_{B_*}$ nach Einschränkung. Außerhalb stabilisiert $\ell$ den jeweiligen Block. Das widerspricht $P(\ell b_0v_0)=\zeta\ne0$ aus (1). Also $L\cap U=0$.

Damit gilt auf $C_\mu$ nach (8) $w_\mu=0$ und $e=u_\lambda(h)\in L$. D2* ergibt $\psi(h)|_{B_*}=0$. Nun liegt $r=c_\lambda\psi(h)=b_0e-w_\lambda(h)$ in $M$ und verschwindet auf $B_*$, also $r\in N$. Andererseits $\Xi(r)=\Xi(b_0e)=e$. Folglich $u_\lambda(C_\mu)=0$. Schreibe $u_\mu=\varphi v_0$ auf $H$ und wähle $h_1$ mit $\varphi(h_1)=1$. Für jedes $h$ liegt $h-\varphi(h)h_1$ in $C_\mu$, folglich $u_\lambda(h)=\varphi(h)u_\lambda(h_1)$. Die beiden Fehler teilen das Funktional, auch wenn ihre Bildvektoren unabhängig sind.

Wenn $u_\mu(H)=0$, ist $C_\mu=H$. Nach (8) liegt $u_\lambda(H)\subseteq L$. Bei positivem Rang kann man $u_\lambda=\varphi v_0$ schreiben, $u_\mu=\varphi\,0$. Damit ist in beiden Alternativen $\operatorname{rk}(u_\lambda|_H)\le1$. Alle Anwendungen mit (A15.2) haben positiven Rang auf $H$. [C21 §§4.2, 5.2](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Abschlüsse und Reichweite · Tupel A — nachgerechnet, kein Einwand

Der feste Block endet an T7. Im bewegten Block gilt $H_\lambda=H$, also $\varepsilon\le1$ entgegen $16\le12\varepsilon$. Die Kombinationen aus B2 vor dem Widerspruch sind $(t_\lambda,\varepsilon)=(1,2),(2,2),(2,3)$. Die Rechnung für $S$ erfasst alle drei.

Sols Vergleichstabelle trifft die Grenzen der Vorlagen. C18 (18.2) benutzt den Abstieg eines zweidimensionalen $E$ nach $V_0$ der Dimension eins. Hier ist $\dim V_0=2$. C20 §2.1 benutzt $\kappa(J)\subseteq K'=S$, hier übernimmt (5) den Schritt. C20 §§2.2–2.3 brauchen (5) auf $H_\mu$ und ein einziges $h_0\ne0$. Der in C20 §3 und C21 §1 aus (18.9) gewonnene Y-Zeuge setzt den speziellen Kern bei $m=10$ voraus. C21 (21.9) identifiziert eine Bildgerade mithilfe eines Operators auf $E$ und $\dim B(E)=1$. In Sols Rechnung genügen die normierte Klasse $\eta$ in (1), die lokale Rohidentität (4) und der Träger von $r_\lambda$ in (7). Der Schluss nutzt weder den Y-Zeugen noch die Eigenraumgrenze oder die Falltrennung aus C21 §5. [C18 A2.1](../steigung-150-31/quadratisch/chatgpt-18-m10-korrektur-fehlerzweige-graph.md) · [C20 §§2–3, 5](../steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md) · [C21 §§1, 4–5](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Abschlüsse und Reichweite · Tupel B — nachgerechnet, kein Einwand

Nach T7 bleibt nur der bewegte Block zu betrachten. Hier ist $0<\varepsilon_H\le1$ und die beiden Fehler faktorisieren auf $H$ wie in C15 A1. Da $n=4,s=1,\dim E\le2$, widerspricht das (A15.2). Der Fall $u_\mu(H)=0$ enthält insbesondere den in C21 §7 mit Zusatzannahmen beschriebenen Zweig $\nu=1,A=0$. Bei $u_\mu(H)\ne0$ ergibt die Kernrechnung dasselbe Funktional. Auch bei $t_\lambda=0<t_{\rm all}$ sowie bei einer zusätzlichen Richtung in $H_\lambda/H$ bleiben alle verwendeten Gleichungen auf ihren angegebenen Definitionsräumen gültig. [C15 B1 und A1](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [C21 §7](../steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md)

## Offene Reste — nicht nachgerechnet

Die weiteren Zeilen der Liste für $m=11$ und ihre Vollständigkeit liegen außerhalb des Auftrags. Sols Verweis auf die Landkarte wurde nicht verfolgt. Keiner der obigen Widersprüche braucht die Enumeration.

## Quellen für die Übertragung und Sols Begleitbericht — nachgerechnet, kein Einwand

Die verwendeten Stellen sind bei den Rechnungen genannt. Der Hinweis der älteren Gegenlesung bei C20 §5 betrifft genau den Quotienten $K'/S$ in (5). Die übernommenen Aussagen aus C19–C21 wurden mit den Voraussetzungen ihrer jeweiligen Verwendung verglichen. Sols SHA-256 der Herleitung und der gemeinsam benutzten Quelldateien stimmen mit den Git-Blobs überein. Das Urteil hier betrifft diesen Quellenabgleich. Sols historische Befehlsausführungen sind Angaben seines Berichts. Den eigenen Leseumfang mit den beiden Quellständen dokumentiert der [Begleitbericht](bericht.md).

## Teil zwei · Kontrollrechnung bei m zehn, Fall zwei — nachgerechnet, kein Einwand

Man kann beim Tupel $(3,0,1,0,0,4,1)$ selbst anfangen. $H=h_0P_1\oplus Fh'$, $\dim HP_2\le16$ nach C6 §4.1. Wie bei B ergibt (4a) im Fall $d_\Omega=0$ die unmögliche Ungleichung $24\le19$. Bei $\varepsilon_H=0$ sind $u_i(H)=w_i(H)=0$, $H_e=H$, $E_e=0$. Q18 und L3a würden $24\le16+3$ liefern. Hier ergäbe Q20 wegen $h_*=0$ sogar $q_Y=0$ durch die drei Koszul-Familien. Also $\varepsilon_H>0$.

Der Nullzweig von B lässt sich wortgleich auf seinen Voraussetzungen anwenden. Bei $t_{\rm all}=0$ ist $E=L$ eine Gerade. Abhängige Funktionale auf $H$ widersprechen (A15.2). Unabhängige erzwingen $a_i v_0\in Fv_0$, dann über zwei konstante Richtungen den Faserträger beider $c_i h_0$ und schließlich den Widerspruch zu T7. Damit $t_{\rm all}>0$. D1a liefert den Ausnahmeblock mit $R=1$, denn $g=0$. Wegen $K'=S$ geben P1/T17 und L1 wie bei B $\dim E\le 1+1=2$. Jetzt sind alle Eingänge für (1)–(8) unabhängig von den Paaren $(\nu,\omega)$ verfügbar.

* **Fester Block.** (5), (2) und $r_\mu|_{B_*}=0$ liefern $u_\mu(H)=0$. Konstantes $\mu$ und L4 liefern $w_\mu(H)=0$. Wegen $s=1$ existiert $h_0$ und $\Theta(-m_0h_0,\mu_1h_0,\mu_2h_0)=c_\mu h_0=0$ widerspricht T7.
* **Bewegter Block.** (6)–(8) und der anschließende Kernschluss liefern ein gemeinsames Funktional vom Rang eins auf dem vierdimensionalen $H$. Der unmittelbare Widerspruch ist **(A15.2)**. In dieser Fassung benötigt man weder $H_\lambda=H$ noch einen früheren Ausschluss von $\varepsilon=1$.
* **Mit dem historischen Eingang.** C14 §4 liefert im positiven gerichteten Zweig $H_\lambda=H$ und Faktorisierung. Mit (A15.2) schließt C15 A1 dort $\varepsilon=1$ aus und $t_\lambda>0$ schließt null aus, sodass C18 A1 bereits $\varepsilon=2$ ansetzt. Wer an dieser Stelle beginnt, erhält den gleichwertigen Zahlenwiderspruch $\varepsilon=2$ und $\varepsilon\le1$. In der Teilalternative $u_\mu(H)=0$ widerspricht (8) mit $H_\lambda=H$ sogar unmittelbar $t_\lambda=1$, weil $B(L)=0$.

Die kurze Blockrechnung braucht einen **positiven Gesamtrang** und **positiven ersten Rang auf $H$**. Der erste sichert den nichtinvarianten Block, der zweite den Einsatz von (A15.2). Beide Eingänge stehen oben aus den Tupeldaten und früheren allgemeinen Sätzen zur Verfügung. Kein Schritt braucht eine erst in C18–C21 durch Ausscheiden eines Paares hergestellte Voraussetzung, etwa $\dim HP_2=13$, $\dim\ker(u_\lambda|_H)=2$, den globalen Zeugen $e_{\mathcal R}$ oder die beiden verbleibenden Y-Ränge. Die lokalen Identitäten aus C19–C21 werden dabei ausdrücklich weiterverwendet. [C6 §4](../steigung-150-31/quadratisch/chatgpt-6-m10.md) · [C14 §4](../steigung-150-31/quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md) · [C18 A1](../steigung-150-31/quadratisch/chatgpt-18-m10-korrektur-fehlerzweige-graph.md)
