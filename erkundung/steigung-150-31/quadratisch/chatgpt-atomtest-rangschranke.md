Außerhalb der Stufen, ungeprüft, kein Status.

# Atomtest der projizierten Rangschranke (9)

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`a8c9f1e2820f0dd558de3037b92083ad12ef4536`](https://github.com/Justus42/matmul-rank-n2m/commit/a8c9f1e2820f0dd558de3037b92083ad12ef4536). Auftrag: `erkundung/steigung-150-31/auftrag-chatgpt-atomtest-rangschranke.md`, Blob `a1971bf4ef1a04db042a7f07d8a68468f6c4acb0`. Die zunächst vollständig auf `main` gelesene Auftragsdatei stimmt mit der Datei am fixierten Commit überein. Alle weiteren Quellen beziehen sich auf diesen Commit. Datum: 07.12.2026.

## 0. Urteil

**offen** — Der Satz

$$d=d_\Omega=1,\qquad g=d_Y=0\quad\Longrightarrow\quad t_\lambda=0$$

bleibt sowohl bei $2\ne0$ als auch bei $2=0$ offen. Ich habe kein vollständiges Brent-Gegenverfahren gefunden. Es gibt jedoch eine zusätzliche, charakteristikfreie notwendige Bedingung, die die lokale Blockgeometrie erheblich verengt:

**hergeleitet (Prosa)** — **Sieben-Faser-Test.** Angenommen, in diesem Profil gilt $t_\lambda>0$. Dann gibt es auf der Ausnahmegeraden aus FP4 eine Menge $E$ von mindestens sieben verschiedenen $a$-Fasern, bestehend aus Fasern des Ausnahmeblocks $B\subseteq\Omega$ und gegebenenfalls $Y$-Fasern auf derselben Geraden. Auf $E$ sind die sieben Funktionen

$$\boxed{1,\ x,\ x^2,\ x^3,\ c_\lambda,\ xc_\lambda,\ b_0c_\lambda} \tag{AT}$$

linear unabhängig, wobei in diesem Bericht $x=\ell=a_1+Ta_2$ die **lokale Faserkoordinate** bezeichnet (nicht den skalaren Rangdefekt $5r-24m$). Die beiden letzten Produkte mit $c_\lambda$ und $c_\lambda$ selbst sind auf $Y$ null. Die Aussage verwendet SC, FE, die Brent-Identitäten einschließlich $b_i\pi(J)\subseteq K'$, den reinen Defekt $g=0$ sowie die tatsächliche Relation $h,\ell h\in J$. Kein Schritt benötigt $2\ne0$.

**hergeleitet (Prosa)** — Folglich gilt $t_\lambda=0$, wenn die Ausnahmegerade einschließlich aller dort liegenden $Y$-Fasern höchstens sechs verschiedene relevante Fasern trägt. Im FP5-Grad 1 kann höchstens eine $Y$-Faser auf der Ausnahmegeraden liegen; daher muss ein Gegenverfahren in diesem Zweig mindestens sechs verschiedene $\Omega$-Fasern im Ausnahmeblock besitzen. Insbesondere entfällt der in AG §5 vorgeschlagene Drei-Faser-Block für Grad 1 vollständig. Im Grad 0 braucht ein Gegenverfahren mit genau drei $\Omega$-Fasern im Ausnahmeblock mindestens vier verschiedene $Y$-Fasern auf seiner Geraden.

**offen** — Die Restlücke ist nun einerseits die zweite Iteration einer durch Brent erzeugten Linearformrelation (AT3 unten), andererseits die Realisierbarkeit der sieben unabhängigen Momentenfunktionen (AT) zusammen mit den vollständigen Brent-Gleichungen. FE allein schließt die letztere Konstellation nicht aus; ein exakt gerechnetes lokales Testobjekt in §6 zeigt dies. Es ist ausdrücklich kein Gegenverfahren.

## 1. Rahmen und Rückführung auf die tatsächliche Bildmenge

**übernommen (Quelle)** — Notation aus Fable §1–2.4, R8 B.1–B.4 und AG §1. Über dem rationalen Funktionenkörper $F=F_0(z)$, nach der vorgesehenen Konstantenkörpererweiterung bei Bedarf, seien

$$D=A_0+zB_0,\quad A_i(z)=A_i+zB_i,\quad q_z=q-zp,\quad J=\operatorname{im}q_z,$$
$$a_i=A_i(z)/D,\qquad b_i=B_i/D,\qquad c_i=b_i-a_ib_0.$$

Es ist $a_0=1$, $c_0=0$ und $\pi(q_z\xi)=p\xi$. In Rohkoordinaten sei $C=\ker W_{\rm out}$, in skalierten Koordinaten $K'=D^{-1}C$ und $K''=K'P_1=D^{-2}\mathcal Q$. Alle Multiplikationen mit Koordinatenvektoren sind diagonal. SC sichert, dass $D$ auf sämtlichen Stellen invertierbar ist. Mit $S=JP_1$ und $g=0$ gilt $K'=S$ und somit

$$K''=JP_2. \tag{AT0}$$

Die vollständigen vier Brent-Familien lauten

$$W_{\rm out}(A_i p\xi)=W_{\rm out}(B_iq\xi)=e_i\otimes\xi,$$
$$W_{\rm out}(A_i q\xi)=W_{\rm out}(B_i p\xi)=0.$$

Insbesondere ist $q_z$ injektiv. Für $j\in J$ folgen die drei skalierten Inklusionen

$$a_i j\in K',\qquad b_i j-a_i\pi(j)\in K',\qquad b_i\pi(j)\in K'. \tag{Br}$$

Sie gelten auch in Charakteristik 2: Der bei der Scherung auftretende Term $-2zB_ip$ liegt ohnehin in $C$. FE besagt hier insbesondere, dass $b_i$ auf den $a$-Fasern in $\Omega$ konstant sind und dass $c_i|_Y=0$; es gibt keine gemischte $a$-Faser aus $\Omega$ und $Y$.

**hergeleitet (Prosa)** — (Brent/SC) Schreibe $\kappa(j)=\pi(j)-b_0j\in K'$. Aus (Br) folgt für **jedes** $j\in J$

$$c_i j-a_i\kappa(j)=b_i j-a_i\pi(j)\in K'. \tag{AT1a}$$

Ferner gilt für jedes $j\in J$

$$c_i\pi(j)=b_i\pi(j)-a_i b_0\pi(j)\in K'+a_iK'\subseteq K''.$$

Mit $P:F^r\to F^r/K''$, $\ell=a_1+Ta_2$ und $c_\lambda=c_1+Tc_2$ ergibt sich unmittelbar, ohne Ableitung,

$$P(b_0c_\lambda j)=-P(c_\lambda\kappa(j)). \tag{AT1b}$$

Insbesondere ist (AT1b) auf $H_\lambda=\{h\in J:\ell h\in J\}$ die gesuchte Rangidentifikation. Hier wird die dritte Inklusion in (Br) ausdrücklich benutzt; sie ist nicht bloß die Büschelsymmetrie.

**hergeleitet (Prosa)** — (Brent/FE) Für eine Syzygie $\sum_{i=0}^2 a_i j_i=0$ ist $\zeta=\sum b_i j_i\in Z\subseteq F^\Omega$. Die Brent-Ausgabeidentitäten liefern $K'\cap Z=0$, und die in R8 B.1 angegebene Minorenrechnung liefert $a_iZ\subseteq K''\cap F^\Omega$. Zur Erinnerung: Ist $j_i=q_z\xi_i$ und $v=D\zeta$, so ist

$$A_l(z)v=\sum_i(A_lB_i-A_iB_l)q_z\xi_i\in\mathcal Q,$$

wobei die Inklusion aus den beiden Roh-Brent-Familien $B_i p\subseteq C$ und $B_i q_z-A_i(z)p\subseteq C$ folgt. Setze $U=K'\cap F^\Omega$, $M_\Omega=K''\cap F^\Omega$. Damit gilt $a_i(U\oplus Z)\subseteq M_\Omega$. Im vorliegenden Profil

$$K''=K'\oplus Z\oplus F\omega,\qquad \omega\in M_\Omega,\qquad M_\Omega/(U\oplus Z)=F[\omega].$$

Für $h\in H_\lambda$ ist $(-\ell h,h,Th)$ eine Syzygie mit Bild $c_\lambda h\in Z$. (AT1a) und die Inklusion $a_i(K'\oplus Z)\subseteq K''$ liefern

$$\ell\kappa(h)\in K'+Z,\qquad \ell^2\kappa(h)\in K''. \tag{AT1c}$$

Keine dieser Aussagen setzt $H_\lambda=0$ voraus.

### 1.1 Fables zwei Formen und eine zusätzliche Identität

**hergeleitet (Prosa)** — (Symmetrie/Brent) Auf $V_d=M_\Omega/(U\oplus Z)$ seien $T_i([v])=P(a_iv)$ und $C_i(j)=[c_ij]$. Diese sind wohldefiniert durch die eben genannten Inklusionen und $c_iJ\subseteq K''\cap F^\Omega$. Die Symmetrie folgt aus

$$(a_ic_k-a_kc_i)j=a_i(b_kj-a_k\pi(j))-a_k(b_ij-a_i\pi(j))\in K''.$$

Angenommen $t_\lambda>0$. Aus (AT1b), $K'=JP_1$ und $P(c_\lambda J)=0$ folgt, dass $T_\lambda= T_1+TT_2\ne0$ und mindestens eines der $C_i$ nicht null ist. Die Symmetrie und $\dim V_d=1$ geben wie in Fable §2.4

$$T_i[\omega]=\tau_i w,\qquad C_i(j)=\tau_i\phi(j),\qquad w\ne0,\qquad \tau_\lambda=\tau_1+T\tau_2\ne0.$$

Wegen der Symmetrie von $P(a_la_ia_kj)$ und $a_l(K'\oplus Z)\subseteq K''$ gilt auch

$$[a_ia_kj]_{K''/(K'\oplus Z)}=\tau_i\tau_k\psi(j)[\omega].$$

Die Form $\psi$ ist nicht null: Andernfalls läge ganz $JP_2$ in $K'+Z$, entgegen $d=1$ und (AT0).

**hergeleitet (Prosa)** — (Brent, nicht nur Symmetrie) Wähle eine lineare Hebung der Darstellung

$$\kappa(j)=j_0+a_1j_1+a_2j_2,\qquad j_i\in J,$$

und setze $Kj=\tau_1j_1+\tau_2j_2$ (hier ist $K:J\to J$ eine Hilfsabbildung, kein Körper). Eine solche Hebung existiert wegen $K'=S$; sie muss nicht kanonisch sein. Die Gleichung (AT1a), modulo $K'\oplus Z$ gelesen, liefert für jedes $i$

$$\tau_i\phi(j)=\tau_i\psi(Kj).$$

Da mindestens ein $\tau_i\ne0$ ist, folgt auf ganz $J$ die Identität

$$\boxed{\phi=\psi\circ K.} \tag{AT2}$$

Dies ist keine Proportionalität der Formen $\phi,\psi$, sondern eine Aussage über die tatsächliche Hebung von $\kappa$. Die rechte Seite ist von der Wahl der Hebung unabhängig, weil die linke Seite feststeht.

**hergeleitet (Prosa)** — (Brent/Symmetrie) Für $h\in H_\lambda$ gilt $\psi(h)=0$, weil $\ell^2h\in K'$, und $\phi(h)=0$, weil $c_\lambda h\in Z$. Aus (AT2) folgt $\psi(Kh)=0$. Die Rangformel (AT1b) und die Symmetrie liefern

$$P(b_0c_\lambda h)=-\tau_\lambda\phi(Kh)w=-\tau_\lambda\psi(K^2h)w.$$

Damit lautet die genaue verbleibende Formfrage

$$\boxed{\psi(K^2H_\lambda)=0.} \tag{AT3}$$

Dies ist äquivalent zur geforderten Kerninklusion auf der tatsächlichen Bildmenge $K(H_\lambda)$. Insbesondere ist der Wert $\psi(K^2h)=\phi(Kh)$ auf $H_\lambda$ unabhängig von der Wahl der Hebung, wie auch direkt aus der Rangformel ersichtlich. Ein hypothetisches aktives $h$ erfüllt $\psi(h)=\psi(Kh)=0$, aber $\psi(K^2h)\ne0$; dann sind $h,Kh,K^2h$ unabhängig. Denn eine Relation hätte nach Anwendung von $\psi$ keinen $K^2h$-Anteil; eine Abhängigkeit von $h,Kh$ würde $\psi(K^2h)=0$ nach sich ziehen.

**offen** — Die erste Brent-Relation (AT2) liefert also eine erste Iterationsstufe, aber keine Stabilität des Kerns unter einer weiteren Iteration. Gerade diese zweite Stufe ist noch zu rechtfertigen. Ich setze weder $\phi$ proportional zu $\psi$ noch $K(H_\lambda)\subseteq H_\lambda$ voraus.

## 2. Die Ausnahmegerade im gesamten Koordinatenraum

**übernommen (Quelle)** — R8 FP3/FP4: Für $d_\Omega=1$ und positiven gerichteten Rang gibt es genau einen beitragenden Stabilisatorblock $B\subseteq\Omega$ mit $\delta_B=1$. Die anderen Blockräume sind unter beiden $a_i$ invariant und tragen wegen FE nichts zu $P(b_0Z)$ bei. Auf $B$ liegen die $a$-Punkte auf einer affinen Geraden, mit mindestens drei unterschiedlichen Fasern und nichtaffinem $b_0$. Die Stabilisatorindikatoren stabilisieren $M_\Omega$, nicht ohne Weiteres $K'$ oder $T_0$.

**hergeleitet (Prosa)** — (Brent/Symmetrie) Die stabilisierende Richtung aus FP4 stabilisiert sogar das **gesamte** $K''$ in diesem Profil. Wähle $\mu=(\mu_1,\mu_2)\ne0$ mit $\mu_1\tau_1+\mu_2\tau_2=0$ und schreibe $a_\mu=\mu_1a_1+\mu_2a_2$. Auf $K'$ und $Z$ ist $P(a_\mu\cdot)=0$ nach den Inklusionen aus §1. Auf $\omega$ ist $P(a_\mu\omega)=0$ nach Definition von $\mu$. Da $K''=K'+Z+F\omega$, folgt

$$a_\mu K''\subseteq K''. \tag{AT4}$$

Hier ist kein Wechsel der Normalisierungszeile nötig. Insbesondere bleibt SC auf $Y$ erhalten. Die Koeffizienten von $\mu$ dürfen in $F$ liegen; ich differenziere diese Richtung nicht.

**hergeleitet (Prosa)** — (FE/FP3/lineare Algebra) Wähle $h_0\in H_\lambda$ mit $P(b_0c_\lambda h_0)\ne0$. Da alle anderen $\Omega$-Blöcke keinen Beitrag haben und $c_\lambda|_Y=0$, gibt es eine Linearform $L_B$ auf $F^B$, die $M_B$ annulliert, aber auf $(b_0c_\lambda h_0)|_B$ nicht null ist. Setze $L_B$ auf den anderen $\Omega$-Stellen mit null fort. Diese Form annulliert $M_\Omega=K''\cap F^\Omega$ und erweitert sich daher zu einer Linearform $L$ auf $F^r$, die ganz $K''$ annulliert: Man erweitert die induzierte Form vom Bild $P(F^\Omega)$ auf $F^r/K''$.

Sei $a_\mu|_B=\theta$. Da $a_\mu$ diagonal ist, ist der Koordinatenprojektor $e_\theta$ auf sämtliche Stellen mit $a_\mu=\theta$ ein Polynom in $a_\mu$ (Interpolation auf den endlich vielen verschiedenen Eigenwerten). Nach (AT4) gilt $e_\theta K''\subseteq K''$. Ersetze $L$ durch $L\circ e_\theta$. Dadurch bleiben sein Wert auf $b_0c_\lambda h_0$ und seine Restriktion auf $\Omega$ unverändert. Wir haben nun

$$L(K'')=0,\qquad L(b_0c_\lambda h_0)\ne0,\qquad
\operatorname{supp}L\subseteq B\cup\{t\in Y:a_\mu(t)=\theta\}. \tag{AT5}$$

Insbesondere ist $L(w)\ne0$ im Sinne der induzierten Form auf dem Quotienten, da der Wert auf $P(b_0c_\lambda h_0)$ nicht null ist und dieser Vektor ein Vielfaches von $w$ ist.

**hergeleitet (Prosa)** — (Lineare Algebra/FE) Die Richtungen $\lambda=(1,T)$ und $\mu$ sind unabhängig wegen $\tau_\lambda\ne0$. Auf dem Träger aus (AT5) gilt daher mit $x=\ell$ die affine Darstellung

$$a_i=r_i+s_ix\quad (i=1,2),\qquad s_i=\tau_i/\tau_\lambda.$$

Verschiedene $a$-Fasern auf dieser Geraden besitzen verschiedene $x$-Werte. Es sei $E$ die Menge der $a$-Fasern, auf denen die Restriktion von $L$ nicht identisch null ist; $N_E=|E|$. Nur diese Fasern müssen gezählt werden. Im Folgenden schreibe ich $c=c_\lambda$ und $b=b_0$. Nach FE sind die Funktionen $c,xc,bc$ auf $E$ wohldefiniert: Auf $\Omega$ sind die Faktoren faserkonstant, auf $Y$ ist $c=0$, auch wenn $b_0$ dort innerhalb einer Faser variiert. Es wird nicht angenommen, dass $b_0$ auf $Y$ faserkonstant ist.

## 3. Herleitung des Sieben-Faser-Tests

### 3.1 Zwei unabhängige Momente auf J

**hergeleitet (Prosa)** — (Brent/SC/FE, AT0) Für $j\in J$ definiere die beiden Momente

$$M_3(j)=L(x^3j),\qquad M_{xc}(j)=L(xcj).$$

Es gilt $L(x^kj)=0$ für $k=0,1,2$ und $L(cj)=0$ (wegen $cJ\subseteq K''$). Die Form $M_3$ ist nicht null: $\omega\in JP_2$ und $L(x\omega)=\tau_\lambda L(w)\ne0$. Auf dem Träger von $L$ sind alle $a_i$ affin in $x$; folglich ist $L(x\omega)$ eine Summe von Momenten höchstens dritten Grades auf $J$, von denen die Grade bis zwei null sind. Das ergibt $M_3\ne0$. Äquivalent folgt dies aus $M_3=\tau_\lambda^3L(w)\psi$.

**hergeleitet (Prosa)** — (Brent, tatsächliche $\kappa$-Bildmenge) Wähle für $h_0$ die in §1.1 verwendete Darstellung von $\kappa(h_0)$. Auf dem Träger von $L$ gilt

$$\kappa(h_0)=j'_0+xj'_1,\quad j'_0=j_0+r_1j_1+r_2j_2,\quad j'_1=s_1j_1+s_2j_2=Kh_0/\tau_\lambda.$$

Hier ist die Gleichung nur auf dem Träger von $L$ gemeint; beide $j'_i$ sind tatsächliche Elemente von $J$. Wegen $x^2\kappa(h_0)\in K''$ ergibt sich

$$0=L(x^2\kappa(h_0))=M_3(j'_1).$$

Dagegen folgt aus (AT1b) und (AT5)

$$M_{xc}(j'_1)=L(c\kappa(h_0))=-L(bch_0)\ne0,$$

weil $L(cj'_0)=0$. Somit sind $M_3$ und $M_{xc}$ als Linearformen auf $J$ unabhängig. Genau hier geht das zusätzliche Brent-Produkt $c\pi(J)\subseteq K''$ ein. Ein beliebiger Vektor aus dem abstrakten Quotienten $S/J$ genügt für diese Argumentation nicht; benutzt wird $\kappa(h_0)$.

### 3.2 Fasermomente und sieben unabhängige Zeilen

**hergeleitet (Prosa)** — (FE) Schreibe $L(v)=\sum_t L_t v_t$. Definiere die lineare Faseraggregation $G:F^r\to F^{E}$ durch

$$G(v)_e=\sum_{t\in e}L_t v_t.$$

Für jede auf $E$ wohldefinierte Faserfunktion $f$ gilt $L(fv)=\sum_{e\in E} f(e)G(v)_e$. Setze $V=G(J)\subseteq F^E$. Folgende Zeilen (als Linearformen auf $F^E$ verstanden) annullieren $V$:

$$1,\ x,\ x^2,\ c. \tag{AT6}$$

Die ersten drei Zeilen folgen aus $JP_2=K''$ bzw. $L(K'')=0$, die vierte aus $cJ\subseteq K''$. Auf $V$ haben die beiden Zeilen $x^3$ und $xc$ nach §3.1 unabhängige Restriktionen.

**hergeleitet (Prosa)** — (Lineare Algebra) Die vier Zeilen in (AT6) sind unabhängig. Wären weniger als drei verschiedene $x$-Werte vorhanden, läge $x^3$ im Spann von $1,x,x^2$ und $M_3=0$. Bei mindestens drei Werten sind $1,x,x^2$ unabhängig. Wäre $c=\alpha_0+\alpha_1x+\alpha_2x^2$ auf $E$, so wäre $M_{xc}=\alpha_2M_3$ auf $J$, entgegen §3.1. Die sechs Zeilen

$$1,\ x,\ x^2,\ x^3,\ c,\ xc$$

sind folglich unabhängig: Die vier aus (AT6) annullieren $V$, während $x^3$ und $xc$ dort unabhängig sind.

**hergeleitet (Prosa)** — (Brent, gerichtete Syzygie) Sei $u=G(h_0)\in V$. Weil $xh_0\in J$ und $x$ faserkonstant ist, gilt auch $xu=G(xh_0)\in V$. Daher annullieren sämtliche sechs eben genannten Zeilen den Vektor $u$: Die vier aus (AT6) annullieren $u$ selbst, und $x^3,xc$ annullieren ihn wegen $x^2(xu)=0$ bzw. $c(xu)=0$ in der jeweiligen Paarung mit den Zeilen. Explizit sind dies die Gleichungen $L(x^3h_0)=L(x^2(xh_0))=0$ und $L(xch_0)=L(c(xh_0))=0$. Andererseits gilt

$$\langle bc,u\rangle=L(bch_0)\ne0.$$

Damit kann die siebte Zeile $bc$ nicht im Spann der vorherigen sechs liegen. Das liefert (AT) und

$$\boxed{t_\lambda>0\ \Longrightarrow\ N_E\ge7.} \tag{AT7}$$

Alle Schritte sind charakteristikfrei. Insbesondere ist nirgends durch 2 dividiert worden; auch die gewöhnliche zweite Ableitung und die bei $2=0$ problematische zweite Fehlerkopplung L4 werden nicht verwendet.

**hergeleitet (Prosa)** — Eine direkt prüfbare notwendige Bedingung für ein Gegenverfahren ist demnach, dass die siebenzeilige Matrix in (AT) auf den Fasern der gesamten Ausnahmegeraden Rang sieben besitzt. Man darf hierfür die ganze Gerade einschließlich aller dort liegenden $Y$-Fasern statt nur $E$ verwenden: Rang kleiner sieben auf der größeren Menge impliziert Rang kleiner sieben auf $E$. Eine weitere ausreichende Bedingung für $t_\lambda=0$ ist unabhängig von der Faserzahl eine Relation

$$b_0c_\lambda=p_3(x)+q_1(x)c_\lambda \quad\text{auf dieser Geraden},\qquad \deg p_3\le3,\quad\deg q_1\le1. \tag{AT8}$$

Denn sie widerspricht der Unabhängigkeit in (AT). Ebenso genügt $c_\lambda\in F[x]_{\le2}$ auf dieser Geraden. Bei beiden Tests muss $c_\lambda=0$ auf den dortigen $Y$-Fasern mitgetestet werden.

### 3.3 Konsequenzen für die beiden FP5-Normalformen

**übernommen (Quelle)** — R8 B.4.1 (FP5) schließt einen primitiven linken Nullvektor vom Grad zwei auf dem Ausnahmeblock aus. Die Normalformen haben Grad null (feste linke Ebene) oder Grad eins (bewegte linke Ebene). Ich verwende diesen Satz nur im bestehenden SC/FE-Rahmen; die Spezialnormierung aus FP5 oder AG §2.2 wird nicht vollzogen.

**hergeleitet (Prosa)** — (FE/FP5) Bei Grad eins hat der primitive linke Nullvektor die Form $\rho(z)=\rho_0+z\rho_1$, wobei $\rho_0,\rho_1\in F_0^3$ unabhängig sein müssen (sonst wäre er nicht primitiv vom Grad eins). Ein $Y$-Punkt ist in Rohkoordinaten projektiv konstant, weil seine beiden Rohspalten proportional sind. Liegt er auf der Ausnahmegeraden, muss sein konstanter Vertreter $y$ beide Gleichungen $\rho_0^{\mathsf t}y=\rho_1^{\mathsf t}y=0$ erfüllen. Der gemeinsame Kern ist eindimensional; folglich gibt es höchstens einen solchen projektiven Punkt und somit höchstens eine $Y$-Faser auf der Geraden. Hier reicht die Transzendenz von $z$, kein Differenzieren.

Mit $b_B$ als Zahl verschiedener $\Omega$-Fasern im Ausnahmeblock und $b_Y$ als Zahl der $Y$-Fasern auf der Ausnahmegeraden folgt aus (AT7)

$$t_\lambda>0\ \Longrightarrow\ b_B+b_Y\ge7;\qquad
\text{Grad 1: } b_B\ge6. \tag{AT9}$$

Für Grad null folgt bei $b_B=3$ die notwendige Bedingung $b_Y\ge4$. Wenn der betreffende Block von $Y$ geometrisch getrennt ist, folgt in beiden Normalformen sogar $b_B\ge7$ für einen positiven Rang. Wiederholungen von Summanden innerhalb einer Faser vergrößern diese Zahlen nicht.

**offen** — Die Zahl der Fasern auf einer festen Ausnahmegeraden ist durch FP4/FP5 bisher nicht nach oben beschränkt. Insbesondere wäre es unzulässig, $E=B$ zu setzen, nur weil $M_\Omega$ nach Stabilisatorblöcken zerfällt. Die Erweiterung in (AT5) kann $Y$-Anteile benötigen. Eine Trennung der $Y$-Kopplung ist eine zusätzliche Aufgabe, kein Teil der bisherigen Herleitung.

## 4. Prüfstein Charakteristik 2 und Prüfung der früheren Ansätze

**übernommen (Quelle)** — AG-Kurzverfahren §3.2 meldet die folgenden tatsächlich gemessenen gekoppelten Profile mit $g=d_Y=0$ und $d=d_\Omega=1$:

| Profil | Häufigkeit | $m$ | $r$ | $n$ | $\dim H_\lambda$ | $t_\lambda$ |
|---|---:|---:|---:|---:|---:|---:|
| #3 | 15 | 5 | 26 | 1 | 1 | 0 |
| #6 | 1 | 6 | 31 | 0 | 1 | 0 |
| #8 | 1 | 6 | 32 | 1 | 1 | 0 |
| #16 | 15 | 8 | 41 | 2 | 2 | 0 |

Die Reproduktionskennungen lauten `F_2:HK+St2(m=5):seed=1503:R=0:S=10`, `F_2:HK+HK(m=6):seed=1503:R=5:S=0`, `F_2:HK+St3(m=6):seed=1503:R=1:S=10` und `F_2:HK2+St2(m=8):seed=1503:R=0:S=20`. Dies sind übernommene Daten aus der erlaubten §3-Lektüre, keine von mir erneut ausgeführten Verfahrenstests. Die genannten separaten Skriptdateien waren nicht auf der Leseliste und wurden nicht geöffnet.

**hergeleitet (Prosa)** — Kompatibilität: Die Herleitung benötigt weder $H_\lambda=0$ noch $n>0$. Der Vektor $h_0$ wird ausschließlich unter der Annahme $t_\lambda>0$ ausgewählt. Bei allen vier gemeldeten Profilen fehlt genau diese Annahme; auch die Unabhängigkeit der beiden Formen in §3.1 wird für diese Profile nicht behauptet. Insbesondere ist Profil #6 mit $n=0$, $\dim H_\lambda=1$ uneingeschränkt zulässig. Keine der in der Wegekarte §5 aufgelisteten nur bei $2\ne0$ verfügbaren Ungleichungen wird hier zur Charakteristik 2 übertragen. Die Rechnung ist damit logisch mit den vier Positivkontrollen verträglich, aber kein neuer numerischer Nachvollzug ihrer Brent-Faktoren.

**übernommen (Quelle)** — Fable §2.6 und `versuche/V-R9-relativer-rangverlust.md` dokumentieren, warum die Symmetrie, gewöhnliches Weiterdifferenzieren und reine Modulwachstumsargumente keinen relativen Verlust geben. `versuche/V-Q1-diagonalkern-rang-drei.md` betrifft einen anderen Kern (Rang-zwei-Tripel in Charakteristik 2), warnt aber ebenfalls vor dem Wegfall eines Faktors 2 und vor unzulässigen Körpererweiterungsschlüssen. Ich benutze keinen dieser gescheiterten Schlüsse. Die Rechnung hier arbeitet direkt mit den Brent-Produkten und einer Faseraggregation.

**hergeleitet (Prosa)** — Zwei Abgrenzungen für die weitere endliche Blocksuche in AG §5: (i) Bei $g=0,d=1$ ist die Soll-Dimension von $\mathcal Q$ genau $3m+1$, nicht eine zusätzliche Summe mit $r-3m$; (ii) aus $U\cap Z=0$ folgt nicht ohne einen weiteren Satz $\chi_B U\cap\chi_B Z=0$. Die Blockdimensionen $\dim M_B=2$ und $\dim\widehat N_B=1$ für den Drei-Stellen-Block schließen allein deshalb $\chi_B U\ne0$ nicht aus. Dies betrifft die Begründung der in AG §5 notierten lokalen Aussage $U_B=0$, nicht die ganze FP4-Reduktion. Der Sieben-Faser-Test setzt keine Trennung der projizierten Räume $\chi_B U$ und $\chi_B Z$ voraus.

## 5. Bilanz und genaue Restlücke

| Kontrollpunkt | Ergebnis |
|---|---|
| 1: $\phi(j^*)=0$ auf der tatsächlichen Bildmenge | **offen** — zusätzliche Identität (AT2), äquivalente zweite Iteration (AT3); notwendiger Sieben-Faser-Test (AT7) aus Brent und FE |
| 2: vollständiges Gegenverfahren | **offen** — keines gefunden; §6 ist nur ein lokales Rohgeometrie-/Momentenobjekt |
| 3: Charakteristik-2-Prüfstein | **hergeleitet (Prosa)** — die bedingten Aussagen sind charakteristikfrei und lassen alle vier gemeldeten $H_\lambda\ne0,t_\lambda=0$-Profile zu; Daten nicht neu gemessen |
| 4: Ausblick auf $d_\Omega=2$/summierbare Schranke | **offen** — entsprechend der Bedingung des Auftrags nicht bearbeitet, da Kontrollpunkt 1 nicht vollständig erreicht wurde |

**offen** — Die neue notwendige lokale Bedingung (AT) ist nicht bereits eine Unverträglichkeit mit vollständigem Brent. Für eine vollständige Entscheidung fehlt entweder die Herleitung der Kerninklusion (AT3) oder ein Ausschluss der Fälle $N_E\ge7$ mit sieben unabhängigen Momentenzeilen **unter den übrigen Brent- und Rangbedingungen**. Das Testobjekt im Anhang zeigt, dass die sieben Zeilen an sich auch in einem SC/FE-kompatiblen Grad-0-Rohblock unabhängig sein können. Insbesondere genügt ein reiner lokaler Interpolationstest ohne $J,\pi,W_{\rm out}$ nicht.

**hergeleitet (Prosa)** — Abbruchkriterium der Wegekarte §7 Punkt 2: Der erhaltene Satz beschränkt nur hypothetische Gegenverfahren in der Einzeldefektschicht. Er ist ein bedingtes Kleinfallresultat, weder eine allgemeine Erledigung von $d_\Omega=1$ noch ein Steigungserfolg. Es gibt keine neue globale Ranguntergrenze aus dieser Arbeit. Für $2\ne0$ bleibt (9) weiterhin der in der Wegekarte bezeichnete Weg zu $39/8$, nicht eine jetzt verfügbare neue Zeile. Für $2=0$ bleiben daneben die dort genannten gesonderten Fehler- und Diagonalkernbudgets erforderlich.

## 6. Anhang: getrenntes lokales Testobjekt, Code und Rohausgabe

**hergeleitet (Prosa)** — Dies ist bewusst **kein Bilinearverfahren, kein Gegenbeispiel zur atomaren Aussage und kein vollständiges Modell aller abstrakten Relationen**. Der Zweck ist nur, zu prüfen, ob der Sieben-Faser-Test schon der Rohgeometrie einer festen linken Ebene widerspricht. Über $\mathbb Q$ wähle sieben Stellen mit $t=0,\dots,6$ und

$$A_t=(1,t,0)^{\mathsf t},\qquad B_t=(t^2,t^3+t^4+1,0)^{\mathsf t}.$$

Die Rohspalten haben Rang zwei, denn der nichtverschwindende Minor ist $1+t^4$. Bei $z=0$ sind $D=1$, $x=a_1=t$ (die zweite normierte Richtung ist null), $c=1+t^4$, $b_0=t^2$. SC gilt über $\mathbb Q(z)$, da $D_t=1+zt^2$ nicht das Nullpolynom ist. Die sieben Faserpunkte sind verschieden, wie schon ihre Spezialisierung bei null zeigt. FE gilt auf diesem Rohblock; der primitive linke Nullvektor ist konstant $(0,0,1)^{\mathsf t}$. Nichtaffinität von $b_0$ und die Unabhängigkeit der sieben Zeilen folgen bereits bei $z=0$.

Die sieben Zeilen in der Reihenfolge von (AT) sind dort aus $1,t,t^2,t^3,t^4,t^5,t^6$ durch eine unitrianguläre Zeilenoperation gewonnen: $c=1+t^4$, $xc=t+t^5$, $bc=t^2+t^6$. Der Vandermonde-Determinant ist nicht null. Das ist zugleich eine exakte Kontrolle über $\mathbb Q(z)$, da alle verwendeten Nenner bei $z=0$ nicht verschwinden.

**hergeleitet (Prosa)** — Zur Illustration der Momentenlücke setze in diesem lokalen Test $L=(1,\dots,1)$, $G=\operatorname{id}$ und $V=\ker(1,x,x^2,c)$, **nicht** ein tatsächliches $J=\operatorname{im}q_z$ eines Brent-Verfahrens. Die unten ausgegebenen Vektoren $h,j^*$ bei $z=0$ erfüllen

$$h,xh,j^*\in V,\quad x^3\cdot j^*=0,\quad (xc)\cdot j^*\ne0,\quad (bc)\cdot h\ne0,$$
$$(xc)\cdot j^*+(bc)\cdot h=0.$$

Die Punkte belegen damit lediglich die algebraische Verträglichkeit der **Momentenbedingungen** aus §3. Sie lassen sich auch über $\mathbb Q(z)$ aufrechterhalten: Die invertierbare siebenzeilige Momentenmatrix erlaubt, $h$ durch die rechte Seite $(0,0,0,0,0,0,1)^{\mathsf t}$ und $j^*$ durch $(0,0,0,0,0,-1,0)^{\mathsf t}$ zu definieren. Dann ist $h,xh,j^*\in V$ und gelten die analogen Momentengleichungen. Es ist damit weder eine konstante Koeffizientenabbildung $p,q$ noch ein Ausgabekern mit den verlangten globalen Dimensionen konstruiert worden. Insbesondere wird $j^*$ nicht als tatsächliche Hebung einer $\kappa(h)$ ausgegeben.

### 6.1 Ausgeführtes Python-Skript (SymPy, exakte rationale Arithmetik)

```python
import sympy as s
x = list(range(7))
c = [1+t**4 for t in x]
b = [t*t for t in x]
rows = [[1]*7, x, [t**2 for t in x], [t**3 for t in x], c,
        [t*d for t,d in zip(x,c)], [t*d for t,d in zip(b,c)]]
R = s.Matrix(rows)
M = R[[0,1,2,4],:]
M6 = R[:6,:]
h = M6.nullspace()[0]
h = h*s.ilcm(*[v.q for v in h])
h = h/s.gcd_list(list(h))
J0 = M.col_join(R[3,:])
j = next(v for v in J0.nullspace() if (R[5,:]*v)[0])
j = j*(-(R[6,:]*h)[0]/(R[5,:]*j)[0])
print('x =',x,'\nc =',c,'\nb0 =',b)
print('rank M =', M.rank(), 'rank M6 =', M6.rank(),
      'rank R =',R.rank(),'det R =',R.det())
print('h =',list(h),'R*h =',list(R*h))
print('M*diag(x)*h =',list(M*s.diag(*x)*h))
print('j* =',list(j),'R*j* =',list(R*j))
print('M*j* =',list(M*j),'c(xj*) + (b0c)h =',
      (R[5,:]*j)[0]+(R[6,:]*h)[0])
```

### 6.2 Tatsächliche Rohausgabe

```text
x = [0, 1, 2, 3, 4, 5, 6]
c = [1, 2, 17, 82, 257, 626, 1297]
b0 = [0, 1, 4, 9, 16, 25, 36]
rank M = 4 rank M6 = 6 rank R = 7 det R = 24883200
h = [1, -6, 15, -20, 15, -6, 1] R*h = [0, 0, 0, 0, 0, 0, 720]
M*diag(x)*h = [0, 0, 0, 0]
j* = [6, -30, 60, -60, 30, -6, 0] R*j* = [0, 0, 0, 0, 0, -720, -10800]
M*j* = [0, 0, 0, 0] c(xj*) + (b0c)h = 0
```

**hergeleitet (Prosa)** — Die Rohausgabe bestätigt die sieben unabhängigen Zeilen des lokalen Testobjekts exakt. Sie ist keine Brent-Rechnung; kein numerischer Befund in diesem Anhang entscheidet die atomare Aussage. Die Herleitungen AT1–AT9 sind Prosa, nicht von der Rechnung abhängig.

## 7. Leseprotokoll und Offenlegung

**übernommen (Quelle)** — Nach der Auftragsdatei wurden die folgenden erlaubten Texte bzw. Abschnitte gelesen. Alle Links sind relativ zum oben genannten Commit zu verstehen; R8, Fable, AG, AG-Kurz und GA beziehen sich auf `erkundung/steigung-150-31/quadratisch/`.

| Datei | Umfang |
|---|---|
| `CLAUDE.md` | vollständig |
| `versuche/README.md` | vollständig |
| `versuche/V-R9-relativer-rangverlust.md` | vollständig |
| `versuche/V-Q1-diagonalkern-rang-drei.md` | vollständig |
| `erkundung/chatgpt-wegekarte-steigung-fuenf.md` | §§1.3, 5, 6.1 und das ausdrücklich verlangte Abbruchkriterium §7 Punkt 2 |
| `fable-rangschranke.md` | §§1–2.6 |
| `chatgpt-8-rangschranke.md` | B.1–B.5 |
| `antigravity-rangschranke.md` | §§1–3, 5 |
| `antigravity-kurzverfahren-tlambda.md` | §3 |
| `chatgpt-grenzanalyse-steigung.md` | optional hinzugezogen: §§0, 1, 5.1 |

**hergeleitet (Prosa)** — Zur Orientierung über die Abschnittsgrenzen wurden bei den längeren erlaubten Dateien zunächst ihre Überschriften und danach die genannten Zeilenbereiche abgerufen; die vollständigen Dateien wurden technisch für die Überschriftenliste geladen, aber inhaltlich nur die erlaubten Bereiche ausgegeben und ausgewertet. Keine Datei der Sperrliste wurde geöffnet. `PROTOKOLL.md` wurde ebenfalls nicht nachgeladen, weil es nicht zur Positivliste des konkreten Auftrags gehört. Es erfolgte kein Schreibzugriff auf GitHub, kein Statuswechsel, kein Fremdmodellaufruf. Der Nutzer legt die vorliegende einzelne Markdown-Datei ab.

**übernommen (Quelle)** — Offenlegung im Sinn von `CLAUDE.md`: Aus früheren Gesprächen war allgemeiner Projektkontext verfügbar. Er wurde nicht als mathematische Voraussetzung benutzt; maßgeblich sind ausschließlich die oben dokumentierten freigegebenen Texte und die ausgewiesenen eigenen Rechnungen. Keine nicht freigegebene Prüfnotiz oder Statusdatei wurde als Quelle herangezogen.
