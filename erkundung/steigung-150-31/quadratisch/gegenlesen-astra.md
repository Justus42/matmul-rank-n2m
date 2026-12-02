Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesen zur quadratischen Rangkopplung

Gegenstand ist der Prosabeweis von $606m\le 125r$ ($2\ne 0$) in `chatgpt-2-606-125.md` §§1–4 auf Grundlage von `chatgpt-1-339-70.md` §§1, 5, `pruefnotiz.md` sowie `uebergabe-chatgpt.md` §§1, 5–6. Die Prüfung ist eine gegnerische algebraische Kontrolle am Prosabeweis; es wurde kein eigener Lean-Lauf durchgeführt, und es wird keine Neuheitsbehauptung erhoben. Die im Text zitierten Vorlaufschritte Q2, Q3 und Q6 wurden direkt aus den Definitionen in `uebergabe-chatgpt.md` §1 und `chatgpt-2-606-125.md` §1 neu hergeleitet.

## 1. Q17: Anwendung von $K'\cap Z=0$ und Schluss $j=0\Rightarrow M=0$

**hält** (`chatgpt-2-606-125.md`, §1).

Sei $M=(h_{il})_{0\le i,l\le 2}\in\mathcal K_2(H)$ symmetrisch ($h_{il}=h_{li}\in H$) mit $\sum_{i,l=0}^2 a_i a_l h_{il}=0$. (Wird $\mathcal K_2(H)$ über 6-Tupel $(q_{il})_{0\le i\le l\le 2}$ mit $\sum_{i\le l} a_i a_l q_{il}=0$ parametrisiert, liefert $M_{ii}=2q_{ii}$, $M_{il}=M_{li}=q_{il}$ für $i<l$ wegen $2\ne 0$ einen linearen Isomorphismus.) Für die Zeilenkontraktion $j_i=\sum_{l=0}^2 a_l h_{il}$ liegen wegen $h_{il}\in H$ alle Summanden $a_l h_{il}$ in $J$, also $j_i\in J$; daher ist $\pi(j_i)$ definiert. Wegen $\sum_i a_i j_i=\sum_{i,l} a_i a_l h_{il}=0$ gilt $j=(j_0,j_1,j_2)\in J^3_0$.

Für die Zeilenfehlerabbildung $\mathcal A_i(M)=\big(\pi(j_i)+\sum_{l=0}^2 b_l h_{il}\big)|_\Omega$ ergibt die Symmetrie $h_{il}=h_{li}$ zunächst $\sum_{i,l} a_i b_l h_{il}=\sum_l b_l\sum_i a_i h_{li}=\sum_l b_l j_l=\Theta(j)$. Mit $u(j)=\sum_i a_i\pi(j_i)-\Theta(j)$ gilt damit auf $\Omega$ exakt (Q2):
$$
\sum_{i=0}^2 a_i\mathcal A_i(M)-u(j)|_\Omega = 2\Theta(j)|_\Omega.
$$

Liegt $M$ im Kern von $M\mapsto(\mathcal A(M),u(j)|_Y)$, so gelten $\mathcal A(M)=0$ und $u(j)|_Y=0$. Aus Q2 folgt $u(j)|_\Omega=-2\Theta(j)|_\Omega$. Wegen $j\in J^3_0$ und $a_0=1$ gilt $\Theta(j)=c_1 j_1+c_2 j_2$, also $\Theta(j)|_Y=0$ ($Z\subseteq K^\Omega$). Da $Y$ und $\Omega$ die Koordinatenmenge zerlegen, gilt die Gleichheit global:
$$
u(j)=-2\Theta(j).
$$
Nach den Brent-Gruppen liegt $a_i\pi(j_i)-b_i j_i\in K'$, also $u(j)\in K'$. Andererseits liegt $-2\Theta(j)\in Z=\Theta(J^3_0)\subseteq\Theta(J^3)$. Aus der T7-Zerlegung $K^r=K'\oplus\Theta(J^3)$ folgt $K'\cap Z=\{0\}$. Daher verschwinden $u(j)$ und $-2\Theta(j)$; mit $2\ne 0$ und der Injektivität von $\Theta$ auf $J^3$ folgt $j=0$. Die Anwendung von $K'\cap Z=0$ ist damit lückenlos.

Zum Schluss $j=0\Rightarrow M=0$: Allein aus $j=0$ folgt $M=0$ nicht, sondern zunächst nur, dass jede Zeile $m^{(i)}=(h_{i0},h_{i1},h_{i2})\in H^3\subseteq J^3$ in $J^3_0$ liegt. Benutzt werden zusätzlich die bereits vorausgesetzte Kernbedingung $\mathcal A_i(M)=0$, die Linearität von $\pi$ ($\pi(j_i)=\pi(0)=0$) und erneut die Stützbedingung $Z\subseteq K^\Omega$: Aus $\mathcal A_i(M)=(\pi(j_i)+\Theta(m^{(i)}))|_\Omega=0$ folgt $\Theta(m^{(i)})|_\Omega=0$; wegen $m^{(i)}\in J^3_0$ ist automatisch $\Theta(m^{(i)})|_Y=0$, also global $\Theta(m^{(i)})=0$. Erst darauf greift die $\Theta$-Injektivität und erzwingt $m^{(i)}=0$ für alle $i=0,1,2$, also $M=0$. Weitere Annahmen wie $H_e$ oder $H_{N3}$ werden nicht benötigt; der Verweis in `chatgpt-2-606-125.md` auf den Beweis von Q3 zieht diese Schritte mit ein, ohne dass eine mathematische Lücke entsteht.

## 2. Q18: $\mathcal A_i(M)\in E_e$ auf $\Omega$ für alle Einträge, auch Spalte und Zeile $0$

**hält** (`chatgpt-2-606-125.md`, §1; Q6 aus dem Vorlauf).

Sei $M=(h_{il})\in\mathcal K_2(H_e)$, sodass alle Einträge $h_{il}$ in $H_e=\ker\psi\subseteq H$ liegen mit $\psi(h)=(\pi(h)+b_0 h)|_\Omega$. Wegen der Linearität von $\pi$ und $a_l h_{il}\in J$ gilt für jede Zeile $i\in\{0,1,2\}$ (einschließlich $i=0$):
$$
\mathcal A_i(M)
=\left(\pi\!\left(\sum_{l=0}^2 a_l h_{il}\right)+\sum_{l=0}^2 b_l h_{il}\right)\Big|_\Omega
=\sum_{l=0}^2\big(\pi(a_l h_{il})+b_l h_{il}\big)\Big|_\Omega.
$$
- **Spalte $l=0$:** Wegen $a_0=1$ lautet der Beitrag von $h_{i0}$ exakt $(\pi(h_{i0})+b_0 h_{i0})|_\Omega=\psi(h_{i0})=0$, weil $h_{i0}\in H_e=\ker\psi$.
- **Spalten $l=1,2$:** Aus $u_l(h)=\pi(a_l h)-a_l\pi(h)+(b_l-a_l b_0)h$ folgt identisch
  $$
  \pi(a_l h)+b_l h = u_l(h)+a_l\big(\pi(h)+b_0 h\big).
  $$
  Einschränkung auf $\Omega$ ergibt für $h_{il}\in H_e$:
  $$
  \big(\pi(a_l h_{il})+b_l h_{il}\big)\Big|_\Omega
  = u_l(h_{il})|_\Omega + a_l|_\Omega\cdot\psi(h_{il})
  = u_l(h_{il})|_\Omega.
  $$

Summation über $l=0,1,2$ liefert für alle drei Zeilen $i=0,1,2$:
$$
\mathcal A_i(M)=u_1(h_{i1})|_\Omega+u_2(h_{i2})|_\Omega\in E_e|_\Omega.
$$
Die Inklusion gilt also für sämtliche Einträge, einschließlich der Spalte $l=0$ (die auf $\Omega$ verschwindet) und der Zeile $i=0$. Mit $\dim(E_e|_\Omega)\le\dim E_e$ und der Injektivität aus Q17 folgt
$$
\dim\mathcal K_2(H_e)\le q_Y+3\dim(E_e|_\Omega)\le q_Y+3\dim E_e.
$$
(`chatgpt-2-606-125.md` verweist hierfür nur knapp auf Q6, rechnerisch ist der Schritt lückenlos.)

## 3. Q20: $\operatorname{rk}(u_i(H)|_Y)\le\nu_\lambda$ für dieselbe Richtung und Syzygienrest $\le h_*$

**hält** (`chatgpt-2-606-125.md`, §§2–3; `uebergabe-chatgpt.md`, §§5–6).

Für $h\in H$ liegen $a_1 h,a_2 h\in J$, also liegen $j^{(1)}(h)=(-a_1 h,h,0)$, $j^{(2)}(h)=(-a_2 h,0,h)$ und $j^{(12)}(h)=(0,-a_2 h,a_1 h)$ in $J^3_0$. Direktes Ausmultiplizieren von $u(j)=\sum_{i=0}^2(a_i\pi(j_i)-b_i j_i)$ mit $c_i=b_i-a_i b_0$ ergibt:
- $u(j^{(1)}(h))=-\pi(a_1 h)+a_1\pi(h)-c_1 h=-u_1(h)$,
- $u(j^{(2)}(h))=-\pi(a_2 h)+a_2\pi(h)-c_2 h=-u_2(h)$,
- $u(j^{(12)}(h))=a_2\pi(a_1 h)-a_1\pi(a_2 h)+(a_2 b_1-a_1 b_2)h=a_2 u_1(h)-a_1 u_2(h)$ (die Terme $\pm a_1 a_2\pi(h)$ und $\pm a_1 a_2 b_0 h$ kürzen sich exakt).

Sei $F=K_1(z)$ der Körper des bewegten Rahmens und $L=F(T)$ mit transzendentem $T$ ($\partial_z T=0$) sowie $\lambda=(1,T)$, also $\ell=a_1+T a_2$ und $c_\lambda=c_1+T c_2$. Für genau dieses $\lambda$ gelten L3b ($\varepsilon_\lambda\le g+2d$), L4 ($w_\lambda(\ker(u_\lambda|_{H_\lambda}))\subseteq E_\lambda\cap U$), L5 ($b_e+r_e=\operatorname{rk}(F_\lambda|_H)$) und Q19: Wegen $E_\lambda\subseteq S\subseteq K'$ und $U=K'\cap L^\Omega$ gilt $E_\lambda\cap U=\ker(E_\lambda\to E_\lambda|_Y)$, also exakt $\dim_L(E_\lambda\cap U)=\varepsilon_\lambda-\nu_\lambda$ und damit $b_e+r_e\le\dim_L F_\lambda(H_\lambda)\le 2\varepsilon_\lambda-\nu_\lambda\le 2g+4d-\nu_\lambda$.

Für dieselbe Richtung $\lambda=(1,T)$ gilt $H_L=H\otimes_F L\subseteq H_\lambda=\{h\in J_L:(a_1+T a_2)h\in J_L\}$. Auf $H_L$ gilt $u_\lambda|_Y=u_1|_Y+T u_2|_Y$. Da $H$, $Y$, $u_1$ und $u_2$ bereits über $F$ definiert sind, haben die Darstellungsmatrizen $M_1,M_2$ von $u_1|_H|_Y$ und $u_2|_H|_Y$ Einträge in $F$ (unabhängig von $T$). Jeder nichtverschwindende $k\times k$-Minor von $M_1$ ist der konstante Term des entsprechenden Minors von $M_1+T M_2\in F[T]^{|Y|\times n}$; jeder nichtverschwindende $k\times k$-Minor von $M_2$ ist dessen $T^k$-Koeffizient. Weil $T$ über $F$ transzendent ist, verschwindet keines dieser Polynome in $L=F(T)$. Somit gilt gleichzeitig für $i=1$ und $i=2$:
$$
\dim_L(u_i(H_L)|_Y)\le\operatorname{rk}_L\big((u_\lambda|_{H_L})|_Y\big)\le\dim_L(u_\lambda(H_\lambda)|_Y)=\nu_\lambda.
$$

Da auf $Y$ die punktweise Multiplikation mit $a_1|_Y$ bzw. $a_2|_Y$ linear ist, liegt $u(j^{(12)}(H_L))|_Y$ in $(a_2|_Y)\cdot(u_1(H_L)|_Y)+(a_1|_Y)\cdot(u_2(H_L)|_Y)$ und hat Dimension höchstens $2\nu_\lambda$. Zusammen mit $u(j^{(1)}(H_L))|_Y$ und $u(j^{(2)}(H_L))|_Y$ kostet der Koszul-Unterraum $K_{\rm Kos}=j^{(1)}(H_L)+j^{(2)}(H_L)+j^{(12)}(H_L)$ auf $Y$ höchstens $4\nu_\lambda$ Dimensionen.

Zum Rest des Syzygienraums: Es ist $K_{\rm Kos}=\delta(H_L^3)$ für die Koszul-Abbildung $\delta(h_0,h_1,h_2)=(a_1 h_0+a_2 h_1,-h_0+a_2 h_2,-h_1-a_1 h_2)=-j^{(1)}(h_0)-j^{(2)}(h_1)-j^{(12)}(h_2)$. Ein Tripel $(h_0,h_1,h_2)\in H_L^3$ liegt genau dann in $\ker(\delta|_{H_L^3})$, wenn $h_0=a_2 h_2$ und $h_1=-a_1 h_2$ gelten (die erste Komponente $a_1 a_2 h_2-a_2 a_1 h_2=0$ folgt automatisch), also genau für $h_2\in V_{0,L}$. Die Abbildung $V_{0,L}\to\ker(\delta|_{H_L^3})$, $h\mapsto(a_2 h,-a_1 h,h)$, ist ein linearer Isomorphismus; folglich gilt $\dim_L\ker(\delta|_{H_L^3})=s$ und $\dim_L K_{\rm Kos}=3n-s$. Mit $\dim_L J^3_{0,L}=z_J$ (wegen der $\Theta$-Injektivität) ist die Kodimension exakt
$$
\dim_L(J^3_{0,L}/K_{\rm Kos})=z_J-(3n-s)=h_*.
$$
Jeder Komplementärraum $C$ zu $K_{\rm Kos}$ in $J^3_{0,L}$ hat Dimension $h_*$, erzeugt also auf $Y$ höchstens $h_*$ weitere Fehlerdimensionen. Insgesamt folgt charakteristikfrei $q_Y\le 4\nu_\lambda+h_*$ (Q20).

## 4. Gemeinsamer Rahmen und gemeinsame Richtung

**hält** (`chatgpt-2-606-125.md`, §§1–4; `chatgpt-1-339-70.md`, §§1, 5; `uebergabe-chatgpt.md`, §§1, 5–6).

Für ein beliebiges bilineares Verfahren der Länge $r$ von $\langle 3,2,m\rangle$ über $K$ ($2\ne 0$) entfernt man Null-$\alpha$-Summanden (Länge $r'\le r$), erweitert $K$ zu einem unendlichen Körper $K_1$, wählt einen skalierbaren Ausgangsrahmen und bildet über $K_0=K_1(T)$ den bewegten skalierten Rahmen $M_{\rm mov}$ über $L=K_0(z)=K_1(T,z)$ mit $\partial_z|_{K_0}=0$, $\partial_z z=1$ (insbesondere $\partial_z T=0$). Alle Größen und Ungleichungen der Beweiskette beziehen sich auf dieses eine skalierte Verfahren $M_{\rm mov}$ über $L$ und die eine Richtung $\lambda=(1,T)$:

- **Richtungsunabhängige Räume und Defekte:** $Y,\Omega,K',K'',J,\pi,S,J^3_0,Z,H,V_0,H_e,E_e,HP_2,\mathcal K_2(H_e)$ sowie $m,r',x,k,g,d,e,n,s,v,h_*,b_e,q_Y$ sind bereits über $F=K_1(z)$ durch lineare Gleichungen definiert. Die rein transzendente Skalarerweiterung $F\hookrightarrow L=F(T)$ erhält sämtliche Dimensionen; wegen $A_0(z)^2 c_i=A_0 B_i-A_i B_0\in K_1^r$ bleibt auch die Zerlegung $Y\sqcup\Omega$ unverändert.
- **Richtungsabhängige Größen für $\lambda=(1,T)$:** $\ell,c_\lambda,H_\lambda,E_\lambda,\varepsilon_\lambda,\nu_\lambda,r_e$ gehören alle zu demselben $\lambda=(1,T)$ über $L$. Gleichzeitig gelten $c_\lambda(t)=c_1(t)+T c_2(t)\ne 0$ für alle $t\in\Omega$ (L5/Q19), $\partial_z T=0$ (L2 auf $E_\lambda$ und L4 auf $H_\lambda$), das Minorenargument auf $H_{e,L}$ für $\dim_L E_e\le 2r_e$ sowie das Minorenargument auf $H_L\subseteq H_\lambda$ für Q20.
- **Zielraumschranke Q12 und Defektidentitäten im selben Rahmen:** In `chatgpt-1-339-70.md` §§1, 5 faktorisieren $h\mapsto a_i h\bmod H$ ($i=1,2$) über $H/V_0$, also $\dim HP_1\le n+2v$ (Q8); für $h\in V_0$ liegen $a_1 h,a_2 h\in H$ und daher $a_1^2 h,a_1 a_2 h,a_2^2 h\in a_1 H+a_2 H\subseteq HP_1$, sodass die drei quadratischen Multiplikationen modulo $HP_1$ ebenfalls über $H/V_0$ faktorisieren und $\dim HP_2\le n+5v$ (Q12, charakteristikfrei) liefern. Rang-Nullität auf $\operatorname{Sym}_3(H_{e,L})\to HP_2$ (mit $\dim\operatorname{Sym}_3(H_{e,L})=6(n-b_e)$), Q17, Q18 sowie DIM1, DIM2, DIM3 und $v,g,d,e,h_*\ge 0$ gelten alle für dasselbe skalierte Verfahren $M_{\rm mov}$ über $L$. (Nebenbemerkung zu `pruefnotiz.md`: L3a wird für Q21 und $606m\le 125r$ nicht gebraucht.)

## 5. Arithmetik bis Q21 und $606m\le 125r$

**hält** (`chatgpt-2-606-125.md`, §4).

Aus Rang-Nullität auf $\operatorname{Sym}_3(H_e)\to HP_2$, Q12 ($\dim HP_2\le n+5v$) und Q18 ($\dim\mathcal K_2(H_e)\le q_Y+3\dim E_e$) folgt
$$
6(n-b_e)\le n+5v+q_Y+3\dim E_e
\iff
5n\le 5v+6b_e+q_Y+3\dim E_e.
$$
Einsetzen von $6b_e\le 12g+24d-6\nu_\lambda-6r_e$ (Q19), $q_Y\le 4\nu_\lambda+h_*$ (Q20) und $3\dim E_e\le 6r_e$ ergibt (mit exakter Aufhebung von $\pm 6r_e$)
$$
5n\le 5v+12g+24d+h_*-2\nu_\lambda,
$$
äquivalent (wegen $s=n-v$) $5s\le 12g+24d+h_*-2\nu_\lambda$. Mit DIM3 ($5n=3m-3x+5g+5d+5e$, aus DIM1 und DIM2 über $5n=5s+5v$) folgt
$$
3m+5e+2\nu_\lambda\le 3x+5v+7g+19d+h_*.
$$
Verdoppeln und Eliminieren von $2d=x-v-g-2e-h_*$ (DIM1) liefert
$$
6m+10e+4\nu_\lambda
\le 6x+10v+14g+19(x-v-g-2e-h_*)+2h_*
= 25x-9v-5g-38e-17h_*,
$$
also exakt Q21:
$$
6m+9v+5g+48e+17h_*+4\nu_\lambda\le 25x.
$$
Als direkte Gegenprobe aus DIM1 und DIM2 besteht die exakte algebraische Identität
$$
25x-(6m+9v+5g+48e+17h_*+4\nu_\lambda)
= 2(12g+24d+h_*-2\nu_\lambda-5s)\ge 0.
$$
Wegen $v,g,e,h_*\ge 0$ und $\nu_\lambda=\dim_L(E_\lambda|_Y)\ge 0$ folgt $6m\le 25x=25(5r'-24m)=125r'-600m$, somit
$$
606m\le 125r'\le 125r.
$$
Für $m=0$ ist die Ungleichung trivial. Alle Koeffizienten bis Q21 und zur Endschranke stimmen exakt.
