Außerhalb der Stufen, ungeprüft, kein Status.

# Herleitung zu $\dim D_{\rm inv}\ge12$ bei m = 11, Tupel (3,0,0,0,3,3,0), Verteilung (11,14)

## §0. Lesestand und Ergebnis

**übernommen (Quelle)** — Lesestand: `main` bei a580461. Gelesen wurden `CLAUDE.md`, der eigene Bericht `claudecode-m11-a910-erkundung.md` samt Skript, A9 §4 (`erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md`) und `chatgpt-36-m11-a910.md` §1 mit (36.2). Nicht gelesen wurden `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/` und `stand.md`.

**offen** — Ergebnis: Mit $u=\dim U_{\max}\in\{3,4\}$ gilt die Formel $\dim D_{\rm inv}=3u+\operatorname{rk}\rho$ (§3). Sie verwendet eine Abbildung $\rho$ zwischen Räumen der Dimension 9 und 15. Bei $u=4$ ist $\rho=0$, und $D_{\rm inv}$ ist genau der Koszul-Raum $\mathcal H$ der Dimension 12 (§4). Damit ist die Gleichheit im Fall $u=4$ erklärt, und $\dim D_{\rm inv}\ge12$ ist dort hergeleitet. Bei $u=3$ ist $\dim D_{\rm inv}=9+\operatorname{rk}\rho$, gebraucht wird also $\operatorname{rk}\rho\ge3$. Diese Ungleichung habe ich nicht hergeleitet. §5 nennt hinreichende Kriterien, beschreibt den Kern von $\rho$ in jeder Richtung durch ein lineares System und gibt die genaue Lage eines möglichen Gegenbeispiels an. Die gezielte Suche fand kein Gegenbeispiel: In 712 zulässigen Instanzen ist stets $\operatorname{rk}\rho\ge4$ bei $u=3$ (§6). Eingänge aus C29 oder C31 werden nicht gebraucht (§7).

## §1. Voraussetzungen und Bezeichnungen

**übernommen (Quelle)** — Voraussetzungen von (A9.10) nach A9 §4 und C36 §1: zwölf Stellen $\omega$ mit Paaren $A^\omega,B^\omega\in F^3$, jeweils linear unabhängig. Ferner $V\subset F^{12}$ mit $\dim V=8$ und bijektiver Paarabbildung $\mathcal L:V^3\to F^{24}$, $\mathcal L(f)=(\sum_iA_if_i,\sum_iB_if_i)$. Weiter $U_H\subset F^{12}$, $\dim U_H=3$, mit $A_iU_H,B_iU_H\subseteq V$. Die neun Vektoren $n_iu_l$ sind unabhängig. Produkte sind stellenweise, $n=A\times B$ stellenweise. Aus C36: $\mathcal L^{-1}(x,y)_i=P_ix+Q_iy$, $\Theta_i(w)=(P_iw,Q_iw)$, $D_{\rm inv}=\sum_i\operatorname{im}\Theta_i\subseteq V\oplus V$; (36.4) $\mathcal D(U_H)=D_{\rm inv}$ und (36.2) $\mathcal D(U_H)\subseteq W_I$ mit $\dim W_I\le11$ im vollständigen Verfahren.

**übernommen (Quelle)** — Aus dem eigenen Bericht §1.2 (PR 484): $U_{\max}=\{x:A_jx,B_jx\in V\ \forall j\}\supseteq U_H$ und $U^{(i)}=\{x:A_jx,B_jx\in V\ \forall j\ne i\}\supseteq U_{\max}$. Ferner $\dim U_{\max}\le4$ und, falls $n_i$ keine Nullkoordinate hat, $\ker\Theta_i=n_iU^{(i)}$, also $\operatorname{rk}\Theta_i=12-\dim U^{(i)}$. Für $u\in U_H$ gilt $\Theta_{i+2}(n_iu)=(-B_{i+1}u,A_{i+1}u)$ und $\Theta_{i+1}(n_iu)=-(-B_{i+2}u,A_{i+2}u)$. Diese Aussagen sind dort in Prosa hergeleitet und ungeprüft.

**hergeleitet (Prosa)** — Weitere Bezeichnungen. Das Punktprodukt $a\cdot b=\sum_ka_kb_k$ und das Kreuzprodukt für Tripel in $(F^{12})^3$ sind stellenweise erklärt. Ein konstantes $c\in F^3$ wirkt als Tripel konstanter Vektoren. $u:=\dim U_{\max}$, $U:=U_{\max}$. Für $x\in F^{12}$ und $j$ sei $H(j,x)=(-B_jx,A_jx)$ und $H(j,U)=\{H(j,x):x\in U\}$. Für $s\in(F^{12})^3$ sei $\mathsf h(s)=(-s\cdot B,\,s\cdot A)\in F^{12}\oplus F^{12}$. Stellenweise ist $\ker\mathsf h=\{s:s\perp A,s\perp B\}=nF^{12}:=\{(n_0y,n_1y,n_2y):y\in F^{12}\}$, weil $A^\omega,B^\omega$ unabhängig sind und $n^\omega\ne0$ ist. Die Charakteristik wird nirgends gebraucht.

## §2. Umformulierung durch den Raum $\mathcal T$

**hergeleitet (Prosa)** — Für $w\in F^{12}$ seien $g=\mathcal L^{-1}(w,0)$ und $h=\mathcal L^{-1}(0,w)$. Dann gilt $A\cdot g=w$, $B\cdot g=0$, $A\cdot h=0$, $B\cdot h=w$. Das Paar $(g,h)$ liegt also in
$$\mathcal X=\{(g,h)\in V^3\times V^3:\ B\cdot g=0,\ A\cdot h=0,\ A\cdot g=B\cdot h\}.$$
Die Abbildung $\mathcal X\to F^{12}$, $(g,h)\mapsto A\cdot g$, ist bijektiv. Die Umkehrung ist $w\mapsto(\mathcal L^{-1}(w,0),\mathcal L^{-1}(0,w))$. Zur Injektivität: Aus $A\cdot g=0$ folgt $\mathcal L(g)=0$, also $g=0$; dann ist $B\cdot h=A\cdot g=0$, also $\mathcal L(h)=0$ und $h=0$. Nach Definition von $\Theta_i$ ist $D_{\rm inv}=\operatorname{span}\{(g_i,h_i):(g,h)\in\mathcal X,\ i=0,1,2\}$.

**hergeleitet (Prosa)** — Stellenweise ist die Lösungsmenge von $g\perp B$, $h\perp A$, $A\cdot g=B\cdot h$ in $F^3\times F^3$ dreidimensional, denn die drei Linearformen $(B,0)$, $(0,A)$, $(A,-B)$ sind unabhängig. Die Abbildung $t\mapsto(-t\times B,\,t\times A)$ von $F^3$ dorthin ist injektiv: Aus $t\times A=t\times B=0$ folgt $t\parallel A$ und $t\parallel B$, also $t=0$. Sie ist also bijektiv. Mit $A\cdot(t\times B)=-t\cdot n$ und $B\cdot(t\times A)=t\cdot n$ folgt: Jedes $(g,h)\in\mathcal X$ ist eindeutig $(-t\times B,\,t\times A)$ mit
$$t\in\mathcal T:=\{t\in(F^{12})^3:\ t\times A\in V^3,\ t\times B\in V^3\},\qquad w=A\cdot g=n\cdot t .$$
Insbesondere ist $n\cdot:\mathcal T\to F^{12}$ bijektiv und $\dim\mathcal T=12$.

**hergeleitet (Prosa)** — Es gilt $(t\times B)_i=(e_i\times t)\cdot B$ und $(t\times A)_i=(e_i\times t)\cdot A$. Die Zeile $(g_i,h_i)$ ist daher $\mathsf h(e_i\times t)$. Für konstantes $c$ ist $\mathsf h(c\times t)=\sum_ic_i\mathsf h(e_i\times t)$. Daraus folgt
$$\operatorname{im}\Theta_i=\mathsf h(e_i\times\mathcal T),\qquad D_{\rm inv}=\mathsf h(\mathcal C),\qquad \mathcal C:=\sum_{i}e_i\times\mathcal T=\operatorname{span}\{c\times t:c\in F^3,\ t\in\mathcal T\}.$$

**hergeleitet (Prosa)** — Nebenbei: $\tilde{\mathcal L}(f)=(A\cdot f,B\cdot f)$ auf ganz $(F^{12})^3$ hat den Kern $nF^{12}$ der Dimension 12. Daher ist $\mathcal L=\tilde{\mathcal L}|_{V^3}$ genau dann bijektiv, wenn $V^3\cap nF^{12}=0$ gilt, wenn also kein $y\ne0$ mit $n_jy\in V$ für alle $j$ existiert. Dual dazu ist $\mathcal L$ genau dann bijektiv, wenn $\kappa:(V^\perp)^3\to F^{12}$, $\zeta\mapsto\sum_jn_j\zeta_j$, bijektiv ist. Das Skript prüft $\operatorname{rk}\kappa=12$ als unabhängige Kontrolle der Bijektivität.

## §3. Koszul-Raum und Dimensionsformel

**hergeleitet (Prosa)** — $U^3\subseteq\mathcal T$: Für $t=xe_j$ mit $x\in U$ sind die Komponenten von $t\times A$ und $t\times B$ von der Form $\pm A_kx$, $\pm B_kx$ oder 0, liegen also in $V$. Es folgt $3u=\dim U^3\le\dim\mathcal T=12$, weil $n\cdot$ auf $\mathcal T$ injektiv ist; das ist die Schranke $u\le4$ aus PR 484 in neuer Form. Ferner gilt $c\times U^3\subseteq U^3$ für konstantes $c$. Wegen $xe_j=e_{j+1}\times(xe_{j+2})$ gilt auch $U^3\subseteq\mathcal C$. Daher liegt
$$\mathcal H:=\mathsf h(U^3)=\operatorname{span}\{H(j,x):x\in U,\ j=0,1,2\}$$
in $D_{\rm inv}$.

**hergeleitet (Prosa)** — $U^3\cap nF^{12}=0$, also $\dim\mathcal H=3u$. Sei $x\in U^3$ mit $x=ny$. Dann ist $A\cdot x=B\cdot x=0$. Für jedes $k$ liegt das Tripel $A_kx=(A_kx_0,A_kx_1,A_kx_2)$ in $V^3$, und es gilt $\mathcal L(A_kx)=(A_k(A\cdot x),A_k(B\cdot x))=0$. Also ist $A_kx=0$ und ebenso $B_kx=0$ für alle $k$. An einer Stelle mit $x^\omega\ne0$ wären dann $A^\omega=B^\omega=0$. Folglich ist $x=0$.

**hergeleitet (Prosa)** — Dimensionsformel. Setze $\mathcal K=U^3\oplus nF^{12}\subseteq(F^{12})^3$, also $\dim\mathcal K=3u+12$. Sei
$$\rho:(\mathcal T/U^3)\otimes F^3\longrightarrow(F^{12})^3/\mathcal K,\qquad [t]\otimes c\mapsto c\times t\bmod\mathcal K .$$
$\rho$ ist wohldefiniert, weil $c\times U^3\subseteq U^3$. Wegen $\ker\mathsf h=nF^{12}$ ist $\dim\mathsf h(\mathcal C)=\dim(\mathcal C+nF^{12})-12$. Wegen $U^3\subseteq\mathcal C$ ist $\mathcal C+nF^{12}=\mathcal K+\operatorname{span}\{c\times t\}$, also $\dim(\mathcal C+nF^{12})=3u+12+\operatorname{rk}\rho$. Damit gilt
$$\dim D_{\rm inv}=3u+\operatorname{rk}\rho,\qquad \dim\big((\mathcal T/U^3)\otimes F^3\big)=3(12-3u),\qquad \dim\big((F^{12})^3/\mathcal K\big)=24-3u .$$

## §4. Fall $u=4$

**hergeleitet (Prosa)** — Bei $u=4$ ist $\dim U^3=12=\dim\mathcal T$, also $\mathcal T=U^3$. Dann ist $\mathcal C=U^3$, $\rho=0$ und
$$D_{\rm inv}=\mathcal H=\operatorname{span}\{H(j,x):x\in U_{\max},\ j\},\qquad\dim D_{\rm inv}=12 .$$
Das erklärt die in PR 484 beobachtete Gleichheit: $D_{\rm inv}$ besteht dann nur aus H-Paaren zu $U_{\max}$. Die zwölf Vektoren $n_jx$ mit $x\in U_{\max}$ füllen $F^{12}$ ganz aus. Jedes $w$ ist also Koszul-Bild, und nach §1 sind seine $\Theta_i$-Bilder H-Paare. Die Bedingung $\dim D_{\rm inv}\ge12$ gilt hier mit Gleichheit. Sie hängt nur an $\dim\mathcal H=3u$ (§3).

**hergeleitet (Prosa)** — Da $u\ge\dim U_H=3$ und $u\le4$, bleibt nur $u=3$ (dann $U_{\max}=U_H$). Dort ist $\dim D_{\rm inv}=9+\operatorname{rk}\rho$ mit $\rho$ von $F^9$ nach $F^{15}$, und $\dim D_{\rm inv}\ge12$ ist gleichwertig mit $\operatorname{rk}\rho\ge3$.

## §5. Fall $u=3$

### 5.1 Invarianz und Nullkoordinaten

**hergeleitet (Prosa)** — Für konstantes $G\in GL_3(F)$ bilden $A'=GA$, $B'=GB$ (stellenweise) wieder zulässige Daten mit denselben $V$ und $U_H$. Es gilt $\mathcal L'(f)=\mathcal L(G^{\mathsf T}f)$, und $G^{\mathsf T}$ wirkt bijektiv auf $V^3$. Die Komponenten von $\mathcal L'^{-1}(x,y)$ sind konstante Linearkombinationen derer von $\mathcal L^{-1}(x,y)$, und umgekehrt. Daraus folgen $D'_{\rm inv}=D_{\rm inv}$ und $U'_{\max}=U_{\max}$, weil $\operatorname{span}(A'_j,B'_j)=\operatorname{span}(A_j,B_j)$. Ferner gilt $(Ga)\times(Gb)=\det G\cdot G^{-\mathsf T}(a\times b)$, also $n'=\det G\cdot G^{-\mathsf T}n$, $\mathcal T'=G\mathcal T$ und $\mathcal K'=G^{-\mathsf T}\mathcal K$, weil $U^3$ unter konstanten Matrizen invariant ist. Für konstantes $c$ gilt daher $c\times t\in\mathcal K$ genau dann, wenn $(Gc)\times(Gt)\in\mathcal K'$; die Abbildung $L_c$ aus 5.3 für die alten Daten entspricht $L_{Gc}$ für die neuen. Ebenso sind $\dim D_{\rm inv}$, $\mathcal T$ und $U_{\max}$ mit Erweiterung des Grundkörpers verträglich, denn alle sind Kerne oder Spanne linearer Systeme über $F$.

**hergeleitet (Prosa)** — Für konstantes $c\ne0$ sei $n_c:=c\cdot n=\sum_kc_kn_k$. Es gilt $n_c^\omega=\det(c,A^\omega,B^\omega)$. Die Nullkoordinaten von $n_c$ sind daher genau die Stellen, deren Ebene $\operatorname{span}(A^\omega,B^\omega)$ den Vektor $c$ enthält. Die Nullkoordinaten der einzelnen $n_i$ sind somit Koordinatenartefakte. Nach Erweiterung zu einem unendlichen Körper und Wahl einer Basis $c_0,c_1,c_2$ außerhalb der zwölf Ebenen hat keines der neuen $n_i$ eine Nullkoordinate. Dann gilt die Formel $\operatorname{rk}\Theta_i=12-\dim U^{(i)}$ aus PR 484 für alle drei $i$. Invariant bedeutsam bleibt, wie viele Ebenen eine gemeinsame Richtung $c$ enthalten (5.4).

### 5.2 Schnitte der Bilder $\operatorname{im}\Theta_i$

**hergeleitet (Prosa)** — Nach den Koszul-Formeln aus §1 liegt $H(k,U)$ in $\operatorname{im}\Theta_i$ für jedes $i\ne k$, also $H(k,U)\subseteq\operatorname{im}\Theta_i\cap\operatorname{im}\Theta_j$ für $\{i,j,k\}=\{0,1,2\}$, und $\dim H(k,U)=u$ nach §3. Die Formeln aus PR 484 sind für $U_H$ formuliert; bei $u=3$ ist $U=U_H$. In Koordinaten wie in 5.1 hat $\operatorname{im}\Theta_i$ die Dimension $12-\dim U^{(i)}\le12-u$. Daher gilt
$$\dim(\operatorname{im}\Theta_i+\operatorname{im}\Theta_j)\le2(12-u)-u=24-3u .$$
Im 𝒯-Bild: $\ker\Theta_i$ entspricht $\{t\in\mathcal T:e_i\times t\in nF^{12}\}$. Bei $n_i$ ohne Nullkoordinate ist das $U^{(i)}e_i$, passend zu $\ker\Theta_i=n_iU^{(i)}$.

**offen** — Eine Herleitung über zwei Bilder bräuchte $\dim(\operatorname{im}\Theta_i\cap\operatorname{im}\Theta_j)\le\dim\operatorname{im}\Theta_i+\dim\operatorname{im}\Theta_j-12$. Bei $U^{(i)}=U^{(j)}=U$ heißt das: Der Schnitt ist höchstens sechsdimensional, also höchstens drei Dimensionen größer als das sicher enthaltene $H(k,U)$. Gemessen wurde $\dim(\operatorname{im}\Theta_i+\operatorname{im}\Theta_j)\in\{12,\dots,15\}$ bei $u=3$, mit dem Wert 12 in zwei Instanzen über GF(3) und GF(5) (§6). Dieser Weg hätte also keine Reserve. Gemessen wurde ferner stets $H(i,U)\cap\operatorname{im}\Theta_i=0$; hergeleitet ist das nicht.

### 5.3 Hinreichende Kriterien

**hergeleitet (Prosa)** — Jedes der folgenden Kriterien liefert $\operatorname{rk}\rho\ge3$, also $\dim D_{\rm inv}\ge12$:

- (E) Einzel-t: Es gibt $t\in\mathcal T$, für das $e_0\times t,\ e_1\times t,\ e_2\times t$ modulo $\mathcal K$ linear unabhängig sind.
- (L) Richtung: Für ein $c\ne0$ ist $L_c:\mathcal T/U^3\to(F^{12})^3/\mathcal K$, $[t]\mapsto c\times t$, injektiv.

Umgekehrt gilt bei $\operatorname{rk}\rho\le2$, dass $\ker\rho$ mindestens siebendimensional in einem neundimensionalen Raum ist. Er schneidet dann jeden dreidimensionalen Teilraum $[t]\otimes F^3$ und jeden Teilraum $(\mathcal T/U^3)\otimes c$ nichttrivial. Ein Gegenbeispiel verletzt also (E) für **jedes** $t$ und (L) für **jedes** $c$.

### 5.4 Der Kern von $L_c$ als lineares System

**hergeleitet (Prosa)** — Nach 5.1 genügt $c=e_0$: Man wählt $G$ mit $Gc=e_0$. Für die neuen Daten ist dann $n'_0=\det G\cdot n_c$, und $U'^{(0)}$ ist gleich $U^{(c)}:=\{x:(\ell\cdot A)x,(\ell\cdot B)x\in V\ \forall\ell\perp c\}$, weil die Zeilen 1 und 2 von $G$ den Raum $c^\perp$ aufspannen. Sei $t\in\mathcal T$ mit $e_0\times t=(0,-t_2,t_1)=x+ny$, wobei $x\in U^3$. Dabei ist $y$ eindeutig, da $U^3\cap nF^{12}=0$. Die nullte Komponente liefert $n_0y=-x_0\in U$. Es folgt $t\equiv t':=(t_0,\ n_2y,\ -n_1y)=t_0e_0-y\,(e_0\times n)\pmod{U^3}$. Mit $(e_0\times n)\times A=A_0n-e_0(n\cdot A)=A_0n$ ist
$$t'\times A=t_0\,(0,-A_2,A_1)-yA_0\,n,\qquad t'\times B=t_0\,(0,-B_2,B_1)-yB_0\,n .$$
Wegen $n_0y\in U$ liegen $A_0n_0y$ und $B_0n_0y$ schon in $V$. Daher ist $t'\in\mathcal T$ gleichwertig mit dem System
$$(S_0)\qquad n_0y\in U,\quad t_0A_2+yA_0n_1\in V,\quad t_0B_2+yB_0n_1\in V,\quad t_0A_1-yA_0n_2\in V,\quad t_0B_1-yB_0n_2\in V$$
in den Unbekannten $(t_0,y)\in F^{12}\times F^{12}$. Umgekehrt liegt für jede Lösung $e_0\times t'=ny-(n_0y,0,0)$ in $\mathcal K$. Es gilt $t'\in U^3$ genau dann, wenn $y=0$ und $t_0\in U$. Denn sonst wären $n_0y,n_1y,n_2y\in U$, also $ny\in U^3\cap nF^{12}=0$. Ergebnis:
$$\dim\ker L_{e_0}=\dim\operatorname{Sol}(S_0)-3 ,$$
und $\operatorname{Sol}(S_0)$ enthält stets $U\times0$.

**hergeleitet (Prosa)** — Zwei Arten von Kernelementen:

- $y=0$: $(S_0)$ sagt $t_0\in U^{(0)}$. Kernelemente dieser Art gibt es genau dann, wenn $U^{(0)}\supsetneq U_{\max}$ gilt, für allgemeines $c$ also genau dann, wenn $U^{(c)}\supsetneq U_{\max}$.
- $y\ne0$: Dann ist $n_cy\in U$ mit $y\ne0$. Hat $n_c$ keine Nullkoordinate, so liegt $y$ im dreidimensionalen Raum $n_c^{-1}U$. Verschwindet $n_c$ auf einer Stellenmenge $S$, so erfüllt jedes auf $S$ getragene $y$ die erste Bedingung mit $n_cy=0$.

**offen** — Zählung, nicht hergeleitet: $(S_0)$ hat 24 Unbekannte. Bei $n_0$ ohne Nullkoordinate stehen dem $9+4\cdot4=25$ lineare Bedingungen gegenüber, und die Lösungen enthalten den dreidimensionalen Raum $U\times0$. Allgemein erwartet man $\operatorname{Sol}(S_0)=U\times0$, also (L) für $c=e_0$. Dass die Bedingungen für zulässige Daten so unabhängig sind, habe ich nicht gezeigt. Zulässige Daten sind selbst Sonderlagen (PR 484, §1.1).

### 5.5 Lage eines möglichen Gegenbeispiels

**hergeleitet (Prosa)** — Ein Datensatz mit $\dim D_{\rm inv}\le11$ erfüllt notwendig alle folgenden Bedingungen:

1. $u=3$, also $U_{\max}=U_H$.
2. $\operatorname{rk}\rho\le2$, also $\dim\ker\rho\ge7$.
3. Für **jede** Richtung $c\ne0$ hat $(S_c)$, das System 5.4 nach Übergang zu Daten mit $Gc=e_0$, einen Lösungsraum der Dimension mindestens 4. Außerdem liegen die Bilder von $L_{e_0},L_{e_1},L_{e_2}$ gemeinsam in einem höchstens zweidimensionalen Raum.
4. Für jede Richtung $c$ gilt dabei entweder $U^{(c)}\supsetneq U_{\max}$, oder es gibt $y\ne0$ mit $n_cy\in U_H$ und Lösung von $(S_c)$.
5. Für jedes $t\in\mathcal T\setminus U^3$ gibt es ein $c\ne0$ mit $c\times t\in U^3\oplus nF^{12}$.

Die Sonderlagen mit $U^{(c)}\supsetneq U_{\max}$ (Teil B in §6) verletzen (L) nur für die eine Richtung $c$. Da 3. für alle $c$ verlangt wird, reicht eine einzelne solche Richtung nicht. Ein Gegenbeispiel bräuchte eine Lösungsschar über ganz $\mathbb P^2$. Sie entsteht entweder aus Multiplikatorüberschuss in allen Richtungen oder aus Lösungen mit $y\ne0$. Letztere werden durch viele Ebenen $\operatorname{span}(A^\omega,B^\omega)$ durch gemeinsame Richtungen begünstigt, also durch Nullkoordinaten von $n_c$ (5.1).

**offen** — Ob eine solche Lage mit den Voraussetzungen aus §1 verträglich ist, ist nicht entschieden. Die gezielte Suche in §6 fand sie nicht: Über GF(3) traten Instanzen mit bis zu 16 Nullkoordinaten der $n_j$ und Fälle mit $U^{(0)},U^{(1)}$ beide vierdimensional auf. Auch dort war $\operatorname{rk}\rho\ge4$.

## §6. Kontrollen und gezielte Suche

**offen** — Kontrollen sind kein Argument. Befehl, im Ordner `erkundung/steigung-150-31/quadratisch/`:

```
python3 -I -B claudecode-m11-dinv.py
```

Exitcode 0, Laufzeit 5 min 14 s, sha256 der Skriptdatei `eb179a525226e8e48f3e831cf059ebda992903b977c5bdfd7d7ac173273b21f4`. Nur Standardbibliothek, feste Startwerte, exakte Arithmetik über GF(p).

**offen** — Inhalt. Teil A: elf Familien aus PR 484 über GF($2^{31}-1$), je 25 Instanzen. Teil B: Kurvenmodelle mit niedrigen Graden von $A_1,A_2,B_1,B_2$. Diese Sonderlagen erzwingen $U^{(0)}\supsetneq U_{\max}$ bei $u=3$, je 25 Instanzen. Teil C: zufällige Schnitte der Segre-Varietät über GF(3), GF(5), GF(7); 6000, 3000 und 900 Versuche, Zulässigkeit wie in PR 484 geprüft.

In jeder zulässigen Instanz prüft das Skript:
- $\operatorname{rk}\kappa=12$,
- $\dim\mathcal T=12$ und $n\cdot$ bijektiv,
- der Spann der Zeilen $\mathsf h(e_i\times t)$ ist gleich dem aus $\mathcal L^{-1}$ berechneten $D_{\rm inv}$,
- $\dim\mathcal H=3u$ und $\mathcal H\subseteq D_{\rm inv}$,
- $\dim\mathcal K=3u+12$,
- $\dim D_{\rm inv}=3u+\operatorname{rk}\rho$,
- $H(k,U)\subseteq\operatorname{im}\Theta_i$ für $i\ne k$,
- $\operatorname{rk}\Theta_i=12-\dim U^{(i)}$ für jedes $n_i$ ohne Nullkoordinate,
- bei $u=4$ die Gleichheit $D_{\rm inv}=\mathcal H$.

Bei $u=3$ misst es zusätzlich (L) für $c=e_0,e_1,e_2$ und ein zufälliges $c$. Es misst ferner (E): über kleinen Körpern für alle rationalen Klassen in $\mathcal T/U^3$, sonst für vier zufällige $t$. Dazu kommen $\dim U^{(i)}$, die Zahl der Nullkoordinaten der $n_j$ und die Paarsummen $\dim(\operatorname{im}\Theta_i+\operatorname{im}\Theta_j)$.

**offen** — Befund:
- Alle Kontrollen trafen in allen 712 zulässigen Instanzen zu.
- Die Verteilung von $(u,\dim D_{\rm inv},\operatorname{rk}\rho)$ war $(4,12,0)$: 316, $(3,13,4)$: 7, $(3,14,5)$: 35, $(3,15,6)$: 129, $(3,16,7)$: 225.
- Ein Fall mit $\dim D_{\rm inv}\le11$ trat nicht auf.
- Bei $u=3$ galt (E) in jeder Instanz.
- (L) scheiterte für einzelne Koordinatenrichtungen, bis zu drei der vier geprüften: in Teil B genau für $c=e_0$, in Teil C bei Instanzen mit $U^{(i)}\supsetneq U_{\max}$ oder vielen Nullkoordinaten.
- Der kleinste Wert $\operatorname{rk}\rho=4$ trat nur über GF(3) und GF(5) auf, bei 7 bis 13 Nullkoordinaten.
- Die Paarsummen der Θ-Bilder lagen bei $u=4$ stets bei 12 und bei $u=3$ zwischen 12 und 15.

Rohausgabe:

```
Teil A: Familien aus PR 484, p = 2147483647

G2
  Versuche: {'zulaessig': 25}
  dim U_max=4 dim D_inv=12 rk rho=0 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75, 'u=4: D_inv = H': 25}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(4, (12, 12, 12), (0, 0, 0)): 25}
  dim D_inv <= 11: 0

G3a
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=15 rk rho=6 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(6, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

G3b
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=15 rk rho=6 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(6, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

G4
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

R526
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

R525
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

R435
  Versuche: {'zulaessig': 25}
  dim U_max=4 dim D_inv=12 rk rho=0 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75, 'u=4: D_inv = H': 25}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(4, (12, 12, 12), (0, 0, 0)): 25}
  dim D_inv <= 11: 0

R425
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

R434
  Versuche: {'zulaessig': 25}
  dim U_max=4 dim D_inv=12 rk rho=0 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75, 'u=4: D_inv = H': 25}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(4, (12, 12, 12), (0, 0, 0)): 25}
  dim D_inv <= 11: 0

R324
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (15, 15, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(3, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (3, 3, 3), 0): 25}
  dim D_inv <= 11: 0

R162
  Versuche: {'zulaessig': 25}
  dim U_max=4 dim D_inv=12 rk rho=0 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75, 'u=4: D_inv = H': 25}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(4, (12, 12, 12), (0, 0, 0)): 25}
  dim D_inv <= 11: 0

Teil B: gezielte Sonderlagen mit U^(i) groesser als U_max, p = 2147483647

Grade (A_0,A_1,A_2,B_0,B_1,B_2) = (5, 4, 4, 5, 4, 4)
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (14, 14, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(False, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(4, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (4, 3, 3), 0): 25}
  dim D_inv <= 11: 0

Grade (A_0,A_1,A_2,B_0,B_1,B_2) = (5, 3, 4, 5, 4, 3)
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (14, 14, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(False, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(4, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (4, 3, 3), 0): 25}
  dim D_inv <= 11: 0

Grade (A_0,A_1,A_2,B_0,B_1,B_2) = (4, 4, 4, 5, 4, 4)
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (14, 14, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(False, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(4, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (4, 3, 3), 0): 25}
  dim D_inv <= 11: 0

Grade (A_0,A_1,A_2,B_0,B_1,B_2) = (5, 4, 3, 5, 3, 4)
  Versuche: {'zulaessig': 25}
  dim U_max=3 dim D_inv=16 rk rho=7 : 25
  Kontrollen: {'kappa=12': 25, 'dim T=12, n.t bijektiv': 25, 'Zeilen von T = D_inv': 25, 'dim H = 3u': 25, 'H in D_inv': 25, 'dim K = 3u+12': 25, 'd = 3u + rk rho': 25, 'H(k,U) in im Theta_i fuer i != k': 25, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 75}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (14, 14, 15), (0, 0, 0)): 25}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(False, True, True, True): 25}
  u=3, Einzel-t-Rang: {3: 25}
  u=3, dim U^(i): {(4, 3, 3): 25}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(7, (4, 3, 3), 0): 25}
  dim D_inv <= 11: 0

Teil C: Zufallsschnitte der Segre-Varietaet ueber kleinen Koerpern

GF(3), k in [2, 3, 4, 5, 6]
  Versuche: {'n_i u_l abhaengig': 1992, 'Paar abhaengig': 3538, 'dim U_H != 3': 206, 'L nicht bijektiv': 225, 'zulaessig': 39}
  dim U_max=3 dim D_inv=13 rk rho=4 : 6
  dim U_max=3 dim D_inv=14 rk rho=5 : 4
  dim U_max=3 dim D_inv=15 rk rho=6 : 1
  dim U_max=4 dim D_inv=12 rk rho=0 : 28
  Kontrollen: {'kappa=12': 39, 'dim T=12, n.t bijektiv': 39, 'Zeilen von T = D_inv': 39, 'dim H = 3u': 39, 'H in D_inv': 39, 'dim K = 3u+12': 39, 'd = 3u + rk rho': 39, 'H(k,U) in im Theta_i fuer i != k': 39, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 23, 'u=4: D_inv = H': 28}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (12, 13, 13), (0, 0, 0)): 1, (3, (13, 13, 13), (0, 0, 0)): 5, (3, (14, 13, 14), (0, 0, 0)): 1, (3, (14, 14, 14), (0, 0, 0)): 3, (3, (15, 15, 15), (0, 0, 0)): 1, (4, (12, 12, 12), (0, 0, 0)): 28}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(False, True, True, True): 1, (True, True, True, True): 7, (True, True, False, True): 1, (False, False, True, False): 1, (True, True, True, False): 1}
  u=3, Einzel-t-Rang: {3: 11}
  u=3, dim U^(i): {(3, 3, 3): 10, (4, 4, 3): 1}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(4, (3, 3, 3), 7): 1, (4, (3, 3, 3), 8): 2, (4, (3, 3, 3), 9): 1, (4, (3, 3, 3), 13): 1, (4, (4, 4, 3), 9): 1, (5, (3, 3, 3), 11): 1, (5, (3, 3, 3), 12): 1, (5, (3, 3, 3), 14): 1, (5, (3, 3, 3), 16): 1, (6, (3, 3, 3), 8): 1}
  dim D_inv <= 11: 0

GF(5), k in [2, 3, 4, 5, 6]
  Versuche: {'n_i u_l abhaengig': 1733, 'Paar abhaengig': 774, 'dim U_H != 3': 84, 'L nicht bijektiv': 218, 'zulaessig': 191}
  dim U_max=3 dim D_inv=13 rk rho=4 : 1
  dim U_max=3 dim D_inv=14 rk rho=5 : 26
  dim U_max=3 dim D_inv=15 rk rho=6 : 42
  dim U_max=4 dim D_inv=12 rk rho=0 : 122
  Kontrollen: {'kappa=12': 191, 'dim T=12, n.t bijektiv': 191, 'Zeilen von T = D_inv': 191, 'dim H = 3u': 191, 'H in D_inv': 191, 'dim K = 3u+12': 191, 'd = 3u + rk rho': 191, 'H(k,U) in im Theta_i fuer i != k': 191, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 158, 'u=4: D_inv = H': 122}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (13, 12, 14), (0, 0, 0)): 1, (3, (13, 13, 13), (0, 0, 0)): 1, (3, (13, 14, 13), (0, 0, 0)): 1, (3, (13, 14, 14), (0, 0, 0)): 3, (3, (13, 15, 14), (0, 0, 0)): 1, (3, (13, 15, 15), (0, 0, 0)): 1, (3, (14, 13, 13), (0, 0, 0)): 2, (3, (14, 13, 14), (0, 0, 0)): 1, (3, (14, 14, 13), (0, 0, 0)): 2, (3, (14, 14, 14), (0, 0, 0)): 16, (3, (14, 14, 15), (0, 0, 0)): 1, (3, (14, 15, 14), (0, 0, 0)): 2, (3, (14, 15, 15), (0, 0, 0)): 4, (3, (15, 14, 14), (0, 0, 0)): 3, (3, (15, 14, 15), (0, 0, 0)): 2, (3, (15, 15, 14), (0, 0, 0)): 2, (3, (15, 15, 15), (0, 0, 0)): 26, (4, (12, 12, 12), (0, 0, 0)): 122}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 52, (True, True, True, False): 4, (True, True, False, True): 5, (False, True, True, True): 2, (False, False, True, True): 1, (False, True, False, True): 1, (True, False, True, True): 4}
  u=3, Einzel-t-Rang: {3: 69}
  u=3, dim U^(i): {(3, 3, 3): 61, (3, 3, 4): 5, (3, 4, 3): 3}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(4, (3, 3, 3), 7): 1, (5, (3, 3, 3), 3): 2, (5, (3, 3, 3), 4): 2, (5, (3, 3, 3), 5): 3, (5, (3, 3, 3), 7): 4, (5, (3, 3, 3), 8): 6, (5, (3, 3, 3), 9): 4, (5, (3, 3, 4), 3): 1, (5, (3, 3, 4), 4): 1, (5, (3, 3, 4), 8): 1, (5, (3, 3, 4), 9): 1, (5, (3, 4, 3), 7): 1, (6, (3, 3, 3), 2): 1, (6, (3, 3, 3), 3): 4, (6, (3, 3, 3), 4): 4, (6, (3, 3, 3), 5): 3, (6, (3, 3, 3), 6): 8, (6, (3, 3, 3), 7): 4, (6, (3, 3, 3), 8): 4, (6, (3, 3, 3), 9): 10, (6, (3, 3, 3), 12): 1, (6, (3, 3, 4), 3): 1, (6, (3, 4, 3), 8): 2}
  dim D_inv <= 11: 0

GF(7), k in [2, 3, 4, 5, 6]
  Versuche: {'n_i u_l abhaengig': 581, 'zulaessig': 107, 'Paar abhaengig': 119, 'dim U_H != 3': 16, 'L nicht bijektiv': 77}
  dim U_max=3 dim D_inv=14 rk rho=5 : 5
  dim U_max=3 dim D_inv=15 rk rho=6 : 36
  dim U_max=4 dim D_inv=12 rk rho=0 : 66
  Kontrollen: {'kappa=12': 107, 'dim T=12, n.t bijektiv': 107, 'Zeilen von T = D_inv': 107, 'dim H = 3u': 107, 'H in D_inv': 107, 'dim K = 3u+12': 107, 'd = 3u + rk rho': 107, 'H(k,U) in im Theta_i fuer i != k': 107, 'rk Theta_i = 12 - dim U^(i) (n_i ohne Null)': 105, 'u=4: D_inv = H': 66}
  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)): {(3, (13, 14, 14), (0, 0, 0)): 1, (3, (13, 15, 15), (0, 0, 0)): 2, (3, (14, 14, 13), (0, 0, 0)): 1, (3, (14, 14, 14), (0, 0, 0)): 3, (3, (14, 15, 15), (0, 0, 0)): 4, (3, (15, 13, 15), (0, 0, 0)): 1, (3, (15, 14, 15), (0, 0, 0)): 2, (3, (15, 15, 14), (0, 0, 0)): 4, (3, (15, 15, 15), (0, 0, 0)): 23, (4, (12, 12, 12), (0, 0, 0)): 66}
  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig: {(True, True, True, True): 40, (True, False, True, False): 1}
  u=3, Einzel-t-Rang: {3: 41}
  u=3, dim U^(i): {(3, 3, 3): 41}
  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j): {(5, (3, 3, 3), 1): 1, (5, (3, 3, 3), 3): 1, (5, (3, 3, 3), 6): 1, (5, (3, 3, 3), 8): 2, (6, (3, 3, 3), 1): 2, (6, (3, 3, 3), 2): 3, (6, (3, 3, 3), 3): 6, (6, (3, 3, 3), 4): 9, (6, (3, 3, 3), 5): 6, (6, (3, 3, 3), 6): 5, (6, (3, 3, 3), 7): 4, (6, (3, 3, 3), 8): 1}
  dim D_inv <= 11: 0

Gesamt (dim U_max, dim D_inv, rk rho): {(3, 13, 4): 7, (3, 14, 5): 35, (3, 15, 6): 129, (3, 16, 7): 225, (4, 12, 0): 316}
Instanzen mit dim D_inv <= 11: 0
exit 0
```

## §7. Benötigte Eingänge

**hergeleitet (Prosa)** — Benutzt werden nur Voraussetzungen von (A9.10) aus §1:
- Unabhängigkeit von $A^\omega,B^\omega$ an jeder Stelle,
- $\dim V=8$ und Bijektivität von $\mathcal L$,
- $U_H\subseteq U_{\max}$ mit $\dim U_H=3$, nur in der Form $u\ge3$.

Die Unabhängigkeit der neun $n_iu_l$ folgt bereits aus §3. Eingänge aus C29 oder C31 werden nicht gebraucht. Die Charakteristik geht nicht ein. Aus C36 werden nur die Definitionen von $\Theta_i$ und $D_{\rm inv}$ verwendet. Aus PR 484 werden die Koszul-Formeln und die Kernformel für $\Theta_i$ übernommen, beide ungeprüft. §3 und §4 hängen nicht von ihnen ab, §5.2 schon.

**übernommen (Quelle)** — Für die Anwendung auf $(11,14)$ werden zusätzlich (36.4) und (36.2) aus C36 §1 gebraucht. (36.2) beruht auf A9 §4 und den Eingängen von C34; dort stehen $t=8$ und die bijektive Paarabbildung.

## §8. Schluss

**offen** — Im Fall $\dim U_{\max}=4$ ist $D_{\rm inv}$ genau der Koszul-Raum der Dimension 12 (§4), was mit (36.4) der Inklusion (36.2) in einen höchstens elfdimensionalen Raum widerspricht. Dieser Zweig von $(11,14)$ entfällt also unter den Eingängen A9, C34 und C36 ohne weitere Rang-eins-Argumente. Im Fall $\dim U_{\max}=3$ fehlt die Ungleichung $\operatorname{rk}\rho\ge3$. Ein Gegenbeispiel müsste dafür in jeder Richtung $c$ einen Kern von $L_c$ haben (§5.5), und die gezielte Suche fand keines. Ein Ausschluss von $(11,14)$ folgt daher noch nicht; alle Teile sind ungeprüft, ebenso A9, C34 und C36.
