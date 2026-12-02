# Übergabe an Claude — Brent-Kopplung, bewegter Rahmen und neue Steigung 150/31

**Datum:** 02.12.2026  
**Herkunft:** Gemini (Schritt 1 und 2.1, zwei abgebrochene Fortsetzungen), ChatGPT (Rekonstruktion, neue Prosabeweise).  
**Repository:** [Justus42/matmul-rank-n2m](https://github.com/Justus42/matmul-rank-n2m).  
**Gelesener Stand:** `main` bei `3752a5beaac9ba47ab58b1de0ab779fa77dd262e`; PR 380 und 381 gemergt, PR 382 bei Abruf offen, Kopf `eb170c5cbe43233d3f0cb1b14d0362b21091c5f9`.  
**Projektstatus:** Außerhalb der Stufen, ungeprüft, kein Status. Neue Aussagen sind Prosabeweise zur isolierten Prüfung, keine nach Protokoll geprüften Ergebnisse. Keine Repo-Änderung, kein neuer Lean-Lauf, keine Neuheitsbehauptung.

## 0. Kurzfassung und Prüfauftrag

Die bisherige E2-Linie wurde durch Gemini auf beliebige Defekte ausgedehnt. Gemini fand eine exakte Identifikation des Brent-Fehlerraums mit dem transponierten Abflachungsdefekt sowie die Master-Ungleichung (M2). Der Übergang zu $d>0$ blieb dort wegen des Nicht-Enthaltenseins-Defekts $\tau$ offen. Zwei weitere Modellläufe brachen ab; die Denkprotokolle enthalten Hinweise, aber keinen vollständigen Beweis der dort angedeuteten Steigung $4{,}8318$.

ChatGPT hat die Fortsetzung neu hergeleitet. Der wichtigste Schritt ist nicht eine Abschätzung von $\tau$, sondern die Kombination zweier Beobachtungen:

1. Im generischen Spaltenrahmen liegt der erste Brent-Fehler auf dem gesamten Syzygienraum in $S=JP_1$ (nicht nur in $K'$).
2. Auf $S$ hat die Abbildung $v\mapsto b_0v\bmod K''$ exakt Kerndimension $d$ (nicht $g+d$).

Damit und mit einer gerichteten Verbesserung der Projektionsabschätzung folgt im generischen Rahmen charakteristikfrei

$$\varepsilon_\lambda=\operatorname{rk}(u_\lambda|_{H_\lambda})\le g+2d.$$

Für $2\ne0$ liefert die bewegte quadratische Relation zusätzlich eine Kontrolle des zweiten Fehlers. Die beiden unabhängigen Koszul-Familien auf $V_0\cap H_e$ führen dann zu

$$\boxed{s\le3(g+2d).}$$

Aus den beiden bereits im Erkundungs-Dateilauf von PR 370 geprüften Defektidentitäten folgt

$$\boxed{6m+15v+60e+25h_*+5g\le31x},\qquad x=5r-24m,$$

und damit der neue Kandidat für eine allgemeine Tensorrangschranke

$$\boxed{150m\le31R_K(\langle3,2,m\rangle)\quad(2\ne0).}$$

Das entspricht der Steigung $150/31=4{,}838709677\ldots$ statt $423/88=4{,}80681818\ldots$ aus PR 370. Die neue Herleitung benötigt weder FE, SN2, FB, $d=0$, $p=0$ noch eine Kontrolle von $\tau$. Es wird nur ein generischer Rahmen über einer Körpererweiterung benötigt. Für Charakteristik zwei gibt es eine neue notwendige Bedingung, aber noch keine neue allgemeine Steigung.

**Bitte Claude:** Zuerst §§4–8 isoliert nachrechnen. Insbesondere (L1), (L2), (L3), (L5) und (L6) prüfen. Die Beweiskette zur neuen Steigung benutzt weder die Abflachungsvermutung noch Geminis unbewiesene Schranken bei positivem $\tau$. Wenn der Prosabeweis hält, bietet sich ein kleiner Folgeauftrag zur Formalisierung in einer separaten Projektkopie nach dem Muster von PR 370 an. Kein Statuswechsel, keine Einreichung und keine Änderung geschützter Dateien ohne Freigabe.

---

## 1. Notation und vorhandene Bausteine

Sei eine skalierte Zerlegung der Länge $r$ von $\langle3,2,m\rangle$ gegeben. Alle Koordinatenprodukte im Raum $K^r$ sind punktweise. Es gilt $a_0=1$, die beiden Spalten des ersten Faktors sind $a=(1,a_1,a_2)$ und $b=(b_0,b_1,b_2)$. Setze $c_i=b_i-a_i b_0$, also $c_0=0$.

- $Y$: Rang-eins-Stellen von $A_t$; $\Omega$: Rang-zwei-Stellen. Auf $Y$ verschwinden $c_1,c_2$; auf $\Omega$ sind sie nicht beide null.
- $K'=\ker W_{\rm out}$, $k=\dim K'=r-3m$, $K''=K'+a_1K'+a_2K'$.
- $J=\operatorname{im}q$, $q:K^m\to K^r$ die zweite Zeile der $\beta$-Koeffizienten; $\pi(q\xi)=p_{\beta}\xi$ die erste Zeile. $q$ ist injektiv und $\dim J=m$. Das Symbol $p_{\beta}$ bezeichnet hier eine Koeffizientenabbildung, **nicht** den Defekt $p=\dim D$.
- $P_1=\langle1,a_1,a_2\rangle$, $S=JP_1\subseteq K'$, $g=k-\dim S$.
- $J^3_0=\ker(\sigma:J^3\to S)$, wobei $\sigma(j)=\sum_i a_i j_i$. $\Theta:J^3\to K^r$ ist $\Theta(j)=\sum_i b_i j_i$; $Z=\Theta(J^3_0)$; $z_J=\dim Z=3m-\dim S=6m-r+g$. (Der Index $z_J$ unterscheidet diese Dimension vom späteren Scherparameter $z$.)
- $d=\dim K''-k-z_J$, $\delta=g+d$. Also $\dim K''=3m+\delta$.
- $H=D_N=\{h\in J:a_1h,a_2h\in J\}$, $n=\dim H$. $V_0=\{h\in H:a_1h,a_2h\in H\}$, $s=\dim V_0$, $v=n-s$.
- $e=3k-3m+n-\dim K''$, $h_*=z_J-3n+s$.
- $D=\{(u,w)\in K'\times K':(b_0u-w)|_Y=0\}$, $p=\dim D$; $U=K'\cap K^\Omega$.
- $x=5r-24m$, $\tau=\dim K^\Omega-\dim(K^\Omega\cap K'')$.

### 1.1 Bestand: Brent-Gruppen, K1 und T8

Für jedes $j\in J$ gelten

$$a_i j\in K',\qquad b_i\pi(j)\in K',\qquad a_i\pi(j)-b_i j\in K',$$

$$\kappa(j):=\pi(j)-b_0j\in K',$$

und die $3m$ Produkte $b_iq_k$ bilden eine Basis modulo $K'$. Genauer liefert die Ausgabe $W_{\rm out}(b_i q_k)=E_{ik}$. Daher gilt

$$K^r=K'\oplus\Theta(J^3),\qquad \Theta:J^3\longrightarrow K^r\text{ injektiv}.$$

Ferner

$$K^r=K''+b_0K'\quad\text{(T8)},$$

$$(a_l b_i-a_i b_l)J\subseteq K''\quad\text{(T17)}.$$

Auf $J^3_0$ gilt $\Theta(j)=c_1j_1+c_2j_2$, daher $Z\subseteq K^\Omega$. K1 liefert $K'\oplus Z\subseteq K''$ und $a_lZ\subseteq K''$. Folglich wirkt jedes $a_i$ auf $K''$ modulo $K''$ mit Rang höchstens $d$, weil $K'+Z$ im Kern dieser Abbildung liegt.

Diese Bausteine sind in [`FamBrent.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/lean/YangBounds/FamBrent.lean) (`brent_groups_gen`, `decomp_gen`) und [`Fam3K1.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/lean/YangBounds/Fam3K1.lean) (`k1`) vorhanden. D1 liefert $p=2k-|Y|$.

### 1.2 Bestand: Quotienten- und Dimensionsrechnung

Definiere $P:K^r\to K^r/K''$ und $B:K'\to K^r/K''$, $B(v)=P(b_0v)$. T8 gibt Surjektivität und

$$\dim L_0=g+d,\qquad L_0:=\ker B.$$

Paket D aus PR 370 liefert ferner

$$\dim(P(c_1K')+P(c_2K'))\le2(g+d).$$

Quelle: [`SlopeErrorSpace.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean), `projected_b_surjective`, `projected_c_span_bound`, `error_projection_identity`, `error_space_dimension`.

Die Defektidentitäten lauten exakt

$$x=v+g+2d+2e+h_*,\tag{DIM1}$$
$$5s=3m-8x+10g+15d+15e+5h_*,\tag{DIM2}$$
$$5n=3m-3x+5(g+d+e).\tag{DIM3}$$

Alle fünf Defektgrößen $v,g,d,e,h_*$ sind nichtnegativ. DIM3 folgt aus DIM1/2 und $n=s+v$. Die beiden ersten Gleichungen und die Nichtnegativität stehen ausdrücklich in [`SlopeDimensionsIntegrated.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean), `slope_dimension_identities`, `koszul_defects_nonneg`. **Insbesondere wird SN2 für diese Gleichungen nicht gebraucht.**

### 1.3 Bisheriger formaler Erkundungsstand

- [PR 370](https://github.com/Justus42/matmul-rank-n2m/pull/370): gemeinsame Lean-Ausarbeitung der Pakete A–F, Bericht erfolgreicher Teilbauten und Standardaxiome im Lösungsbeweis; Satz `MatMulRank.rank_three_two_slope_lower_bound`: `2115 * m ≤ 440 * tensorRank K 3 2 m` für `(2 : K) ≠ 0`. Kein vollständiger Projektbau, kein Comparator/leanchecker-Zweitlauf, keine permanente Einbindung. Der separate Challenge-Satzplatz enthält absichtlich `sorry`; der Lösungsbeweis laut Bericht nicht.
- [PR 372](https://github.com/Justus42/matmul-rank-n2m/pull/372): [`R328E2.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/defektklassifikation/e2-lean/R328E2.lean). `e2` verlangt SC, $2\ne0$, $|Y|=2k$ (äquivalent $p=0$), **nicht** $d=0$, FE, SN2 oder FB. Es beweist $6n\le\dim S=k-g$. N1/N3 und `e2_m12` ebenfalls im erfolgreichen gezielten Dateilauf. Projektstatus unverändert.

---

## 2. Geminis Schritt 1: exakte Beziehung zwischen Abflachung und D

**Status:** Geminis Prosabeweis, hier zusammengefasst und algebraisch gegengehalten; kein Lean-Lauf. Quelle ist der vollständige vom Benutzer übermittelte Text `Eingefügter Text.txt`, §§1–3. Dieser Abschnitt ist unabhängig vom neuen Steigungsbeweis, aber erklärt dessen Forschungsherkunft.

Faktorisiere jede $A_t=X_tY_t$ mit innerer Dimension $\rho_t=\operatorname{rk}A_t$. Unter SC wähle auf $Y$ die Faktoren $X_t=(1,a_1,a_2)^T$, $Y_t=(1,b_0)$, auf $\Omega$ die Faktoren $X_t=A_t,Y_t=I_2$. Die Abflachung hat $LR=\Pi$ mit einer Permutationsmatrix $\Pi$ der Größe $6m$; $\widetilde R=R\Pi^{-1}$, also $L\widetilde R=I_{6m}$. Der Zwischenraum besitzt $N=|Y|+2|\Omega|=6m+p$ Koordinaten. Das Komplement

$$\mathcal E=I_N-\widetilde R L$$

ist idempotent vom Rang $p$. Seine drei Indexblöcke sind $Y$, $(\Omega,0)$ und $(\Omega,1)$ (kurz $Y,0,1$). Die $(t,u)$-Blöcke des Rückprodukts sind $Y_t B_u C_t X_u$, wobei $C_t$ die transponierte Ausgabematrix ist, also $m\times3$.

### 2.1 Kanonische Einbettung und exakte Teilränge

Definiere $\iota:K^N\hookrightarrow K^r\times K^r$ durch $u(t)=\xi_{t,0}$, $w(t)=b_0(t)\xi_{t,0}$ auf $Y$ und $w(t)=\xi_{t,1}$ auf $\Omega$. Das Bild ist die Menge der Paare mit $w=b_0u$ auf $Y$.

Da $R^T\xi$ aus den beiden Ausgabevektoren $W_{\rm out}(u)$ und $W_{\rm out}(w)$ besteht, folgt

$$\boxed{\iota(\operatorname{im}\mathcal E^T)=D.}\tag{GEM-1}$$

Dies ist eine Isomorphie. Der Kern der Projektion entspricht den Paaren $(\sum_i a_i f_i,\sum_i b_i f_i)$ mit $f_i\in J+\pi(J)$, wie direkt aus $L^T$ folgt. Somit ist die Projektion nicht nur ein abstrakter Rangvergleich.

Für jedes $v\in K^\Omega$ existiert nach T7 genau ein Tripel $j\in J^3$ mit $v-\Theta(j)\in K'$. Durch Ausmultiplizieren der beiden Blockeinbettungen erhält man

$$\iota(\mathcal E_{0,\bullet}^T v)=(v-\sigma_\pi(j),-Q(j)),$$
$$\iota(\mathcal E_{1,\bullet}^T v)=(-\sigma(j),v-\Theta(j)),$$

wobei $\sigma_\pi(j)=\sum_i a_i\pi(j_i)$, $Q(j)=\sum_i b_i\pi(j_i)$. Hier und unten bedeutet $v$ in einer Blockformel die entsprechende Einbettung, nicht eine Matrixmultiplikation unterschiedlicher Dimensionen.

Die zweite Formel liefert $\ker(\mathcal E_{1,\bullet}^T)=Z$ und

$$\operatorname{rk}\mathcal E_{1,\bullet}=|\Omega|-z_J=p-g.$$

Insbesondere $p\ge g$ ohne FE. Für $v\in U$ ist $j=0$; also $\mathcal E^T$ Identität auf den beiden eingebetteten Kopien von $U$. Da $U\cap Z=0$, gilt $\dim U\le p-g$. Die Auswertung des ersten Partners von $D$ auf $Y$ hat Kern $U\times U$; die Auswertung auf allen Koordinaten hat Kern $0\times U$. Damit

$$\operatorname{rk}\mathcal E_{\bullet,Y}=p-2\dim U,\quad
\operatorname{rk}\mathcal E_{\bullet,0}\le p-\dim U.$$

### 2.2 Faktorisierung der Fehlerabbildungen

Für $j\in J^3_0$ setze

$$u(j)=\sigma_\pi(j)-\Theta(j),\qquad \Phi_D(j)=(u(j),Q(j)).$$

Die beiden Partner liegen in $K'$ nach den Brent-Gruppen, und $b_0u=Q$ auf $Y$, also $\Phi_D(j)\in D$. Weil $\Theta(j)$ unterstützt auf $\Omega$ liegt, gilt exakt

$$\iota^{-1}\Phi_D(j)=-\mathcal E_{0,\bullet}^T\Theta(j).\tag{GEM-2}$$

Für $\lambda=(\lambda_1,\lambda_2)$ schreibe $\ell=\lambda_1a_1+\lambda_2a_2$, $c_\lambda=\lambda_1c_1+\lambda_2c_2$, $b_\lambda=\lambda_1b_1+\lambda_2b_2$. Auf $H$ und sogar auf $H_\lambda=\{h\in J:\ell h\in J\}$ setze

$$u_\lambda(h)=\pi(\ell h)-\ell\pi(h)+c_\lambda h,$$
$$w_\lambda(h)=b_0\pi(\ell h)-b_\lambda\pi(h),\qquad F_\lambda(h)=(u_\lambda(h),w_\lambda(h)).$$

Direkt ausmultipliziert ergibt sich die Beziehung zum Koszul-Tripel $j_\lambda(h)=(-\ell h,\lambda_1h,\lambda_2h)$:

$$F_\lambda(h)=-\Phi_D(j_\lambda(h)),\qquad \Theta(j_\lambda(h))=c_\lambda h,$$
$$G(F_\lambda(h)):=b_0u_\lambda(h)-w_\lambda(h)=c_\lambda(\pi(h)+b_0h).\tag{D2*}$$

Damit gehört $F_\lambda(h)$ auch für $h\in H_\lambda$ zu $D$. Die Erweiterung auf $H_\lambda$ benötigt keinen Aufruf von `R328.d2` mit unzulässigem Definitionsbereich: Man beweist sie unmittelbar mit dem obigen Tripel und den Brent-Gruppen. Wichtig für die spätere Formalisierung.

### 2.3 Geminis verfeinerte Fehlermaße

$\psi:H\to K^\Omega$ sei $\psi(h)=(\pi(h)+b_0h)|_\Omega$; $H_e=\ker\psi$. $H_{N3}$ ist der Raum, auf dem $\pi(a_i h)|_\Omega=-b_i h|_\Omega$ für alle drei $i$ gilt. Setze $b_e=\operatorname{codim}_H H_e$, $b_{N3}=\operatorname{codim}_H H_{N3}$ und

$$r_{0,Z}=\operatorname{rk}(\mathcal E_{0,\Omega}^T|_Z),\quad
q_{\rm err}=\operatorname{rk}(u|_\Omega),\quad
g_{\rm err}=\operatorname{rk}(G\circ\Phi_D|_\Omega).$$

In der letzten Formel ist die Restriktion auf die Ausgabe auf $\Omega$ gemeint, nicht die Definitionsmenge $J^3_0$. Die gleichwertigen Blockformeln stehen in Geminis Schritt 1.2/2.2.

Aus GEM-2 und D2* folgt

$$b_e\le g_{\rm err}\le r_{0,Z},\qquad r_{0,Z}\le g_{\rm err}+q_{\rm err},$$
$$b_{N3}\le2r_{0,Z}-g_{\rm err},\qquad q_{\rm err}\le p-\dim U.$$

Begründung: Für eine generische Richtung $\lambda=(1,T)$ über $K(T)$ ist $c_\lambda$ überall auf $\Omega$ nichtnull. Daher injiziert $\psi(H)$ nach Multiplikation mit $c_\lambda$ in das $g_{\rm err}$-dimensionale Fehlerbild. Auf $H_e$ landen beide $F_i|_\Omega$ im Kern von $G$ auf dem $r_{0,Z}$-dimensionalen Bild; dieser Kern hat Dimension $r_{0,Z}-g_{\rm err}$ und projiziert injektiv auf die erste Komponente. Dies liefert alle angegebenen Ränge durch Rang-Nullität. Auf $H_{N3}$ gelten Astras lineare und quadratische Auswertungsargumente:

$$3(n-b_{N3})\le m,\qquad6(n-b_{N3})\le k-g+q_{\rm err}\quad(2\ne0).\tag{G2}$$

Für die zweite Aussage: Eine symmetrisch geschriebene quadratische Nullrelation liefert $j\in J^3_0$ und $u(j)|_\Omega=-2\Theta(j)$; ihr Kern injiziert in den Fehlerraum, da die lineare Auswertung auf $H_{N3}^3$ injektiv ist. Diese Injektivität folgt aus Anwenden von $\pi$ auf eine lineare Relation und anschließender $\Theta$-Injektivität; auf $Y$ verschwindet $\Theta$ ohnehin.

Auf $H_e$ gilt schwächer (aber charakteristikfrei):

$$3(n-g_{\rm err})\le m+\min(q_{\rm err},p-2\dim U).\tag{G1e}$$

Denn für eine lineare Nullrelation $j\in H_e^3$ gilt $u(j)|_\Omega=-\Theta(j)$ und somit $\mathcal E_{0,0}^T\Theta(j)=\Theta(j)$. Diese Eigenvektoren sind unabhängig von $U$, liegen im Bild des $q_{\rm err}$-dimensionalen Teilblocks und kosten höchstens $p-2\dim U$ Dimensionen nach der Teilrangrechnung in §2.1. Die Dimension des Relationenkerns ist damit entsprechend beschränkt.

Bei $p_\Omega=\operatorname{rk}\mathcal E_{\Omega,\Omega}=0$ verschwinden $b_{N3}$ und $q_{\rm err}$; dann gelten E0 und E2 auf diesem Teil der Verfahren ohne Voraussetzung $d=0$ und sogar ohne $p=0$. Dies bleibt ein bedingtes Korollar.

---

## 3. Geminis Schritt 2.1: Master-Ungleichung und ihre Grenze

**Status:** Prosabeweis von Gemini (im Chat vollständig übermittelt), hier algebraisch nachgerechnet. Kein formaler Lauf. Für (M1)/(M2) wird $2\ne0$ benötigt.

Die Kombination $2\,(G1e)+(G2)$ unter $b_{N3}\le2r_{0,Z}-g_{\rm err}$ eliminiert $g_{\rm err}$:

$$12n\le r-m-g+12r_{0,Z}+q_{\rm err}+2\min(q_{\rm err},p-2\dim U).\tag{M1}$$

### 3.1 Der Parameter $\tau$

Setze $M_\Omega=K^\Omega\cap K''$, $\tau=|\Omega|-\dim M_\Omega$. Weil $(K'\oplus Z)\cap M_\Omega=U\oplus Z$ und $K'\oplus Z$ Kodimension $d$ in $K''$ besitzt,

$$p-g-d-\tau\le\dim U.$$

Andererseits $\dim(K''|_Y)=k+g+d-p+\tau$. T8 nach Einschränkung auf $Y$ liefert $K^Y=K''|_Y+(b_0K')|_Y$, daher $\dim U\le g+d+\tau$. Zusammen (charakteristikfrei):

$$p-g-d-\tau\le\dim U\le g+d+\tau,\quad p\le2(g+d+\tau).$$

In M1 darf man $r_{0,Z}\le p$, $q_{\rm err}\le p-\dim U\le g+d+\tau$ und $p-2\dim U\le2(g+d+\tau)-p$ einsetzen. Es folgt $12n\le r-m+24g+25d+25\tau$ und mittels DIM3

$$\boxed{17m+60e\le37x+60g+65d+125\tau.}\tag{M2}$$

Für $d=0$ und FE folgt aus der Modul- und Faserstruktur $K^\Omega\subseteq K''$, also $\tau=0$. M2 ergibt dann $17m\le97x$ und $r\ge(469/97)m$. Ohne diese Voraussetzung bleibt $\tau$ offen. Eine universelle Schranke $\tau\le C_\tau x$ würde die alte Steigung von PR 370 verbessern, falls $C_\tau<241/75$. Dies war die Sperre, an der der erste weitere Gemini-Lauf abbrach.

### 3.2 Spezialfall $p=g$ und Einzelprofile

Bei $p=g$ ist $U=0$, unabhängig von $d,\tau$. M1 ergibt $12n\le r-m+14g$. Damit

$$17m+60d+60e\le37x+10g\le47x,$$
$$r\ge(229/47)m\qquad(p=g,\ 2\ne0).\tag{M2'}$$

Bei $m=12,r=59$ und $m=13,r=64$ gilt jeweils $n=3+g+d+e$. Für $m=12,p=g=0$ folgt $n\le3$ aus E2. Für $p=g=1$ ergibt der Fall $g_{\rm err}=0$ aus G1e $3n\le13$; bei $g_{\rm err}=1$ folgt $b_{N3}\le1$ und G2 $6(n-1)\le23$. Beide liefern $n\le4$. Für $p=g=2$ liefert G1e bei $g_{\rm err}=0,1$ und G2 bei $g_{\rm err}=2$ jeweils $n\le5$. So entfallen bestimmte **p-Zweige**, nicht alle zugehörigen Kerntupel. Für $m=13$ lässt E2 beide $g=d=0$-Profile bestehen.

Kleine Korrekturen zur ursprünglichen Zusammenfassung von Gemini:

- Bei $d=0$, $b_{N3}\le3g$, $q_{\rm err}\le g$ ergibt $6b_{N3}+q_{\rm err}\le19g$, nicht $12g$. Die daneben angegebene Steigung $381/79$ ist mit der 19 vereinbar.
- Bei $m=13$ gibt es zwei, nicht vier, Restprofile mit $g=d=0$ (vier insgesamt für beide Zielgrößen).
- Alle Vergleiche von Defektprofilen müssen sich auf denselben Rahmen beziehen. Insbesondere darf eine generische Scherung nicht stillschweigend mit einer früheren SN2/FB-Enumeration gleichgesetzt werden.

---

## 4. Rekonstruktion und Verbesserung der Projektionsargumente

**Status:** Prosabeweise. Die allgemeine Schranke (P1) stammt aus ChatGPTs vorheriger Antwort. Die gerichtete Verschärfung (P2) wurde in Geminis abgebrochener Denkspur angedeutet und hier vollständig rekonstruiert. Die exakte Kerndimension (L1) ist die neue Fortsetzung.

### 4.1 Gesamter erster Brent-Fehler (P1)

Für $j\in J^3_0$ gilt

$$b_0u(j)-Q(j)=-\sum_i c_i(\pi(j_i)+b_0j_i).$$

Hier ist $c_i\pi(j_i)=b_i\pi(j_i)-a_i b_0\pi(j_i)\in K''$ nach den Brent-Gruppen. Ferner $Q(j)\in K'$ und $\pi(j_i)+b_0j_i=2\pi(j_i)-\kappa(j_i)$. Also

$$B(u(j))=\sum_i P(c_i\kappa(j_i))\in P(c_1K')+P(c_2K').$$

Aus §1.2 folgt charakteristikfrei in jedem skalierten Rahmen

$$\dim u(J^3_0)\le3(g+d),\qquad q_{\rm err}\le3(g+d).\tag{P1}$$

### 4.2 Gerichtete Projektion: eine d-Kopie statt zwei (P2)

Für beliebiges $\lambda\in K^2$ und $j\in J$ gilt

$$ (a_i c_\lambda-\ell c_i)j
 =\sum_{l=1}^2\lambda_l(a_i b_l-a_l b_i)j\in K''.$$

Dies ist genau T17; entscheidend ist die volle Minorenidentität, nicht bloß $c_iJ\subseteq K''$. Somit

$$P(c_\lambda(a_i j))=P(\ell c_i j)\in P(\ell K'')$$

für alle $i$ (auch $i=0$, da $c_\lambda J\subseteq K''$). Also $P(c_\lambda S)\subseteq P(\ell K'')$. Der letzte Raum hat Dimension höchstens $d$, da $\ell(K'+Z)\subseteq K''$. Mit einem Ergänzungsraum $G_0$ von $S$ in $K'$ der Dimension $g$ folgt

$$\boxed{\dim P(c_\lambda K')\le g+d.}\tag{P2}$$

Das gilt ohne generischen Rahmen und in beliebiger Charakteristik. Auf $H_\lambda$ gilt ferner aus D2* und $c_\lambda\pi(h)\in K''$:

$$B(u_\lambda(h))=-P(c_\lambda\kappa(h)).$$

Das Vorzeichen ist gegenüber P1 negativ, da $F_\lambda=-\Phi_D\circ j_\lambda$. Mit der Kerndimension $g+d$ erhält man bereits in jedem Rahmen

$$\operatorname{rk}(u_\lambda|_{H_\lambda})\le2(g+d).\tag{P3}$$

Die bisherige Abschätzung $2g+3d$ kann also durch $2g+2d$ ersetzt werden. Die neue Verbesserung im nächsten Abschnitt geht noch darüber hinaus.

### 4.3 Exakte Kerndimension auf S (L1)

**Lemma L1 (jeder skalierte Rahmen, charakteristikfrei).** Es gilt

$$\boxed{\dim(S\cap L_0)=d,\quad L_0=\{v\in K':b_0v\in K''\}.}$$

*Beweis.* Definiere die lineare Abbildung $\Xi:K^r\to S$ wie folgt. Zu $w\in K^r$ wähle das eindeutige $j\in J^3$ mit $w-\Theta(j)\in K'$ (T7). Setze $\Xi(w)=\sigma(j)=\sum_i a_i j_i$. Die Abbildung ist wohldefiniert, linear und surjektiv. Ihr Kern ist **exakt** $K'\oplus Z$. Folglich

$$\dim\Xi(K'')=\dim K''-\dim(K'\oplus Z)=d.$$

Für $v\in S$ wähle $j$ mit $v=\sigma(j)$. Aus T17, speziell $c_iJ\subseteq K''$, folgt

$$\Theta(j)-b_0v=\sum_i c_i j_i\in K''.$$

Somit ist $b_0v\in K''$ genau dann, wenn $\Theta(j)\in K''$. Dies ist wiederum äquivalent zu $v\in\Xi(K'')$: Die Rückrichtung folgt, weil zwei Urbilder unter $\Xi$ sich nur um einen Vektor aus $K'\oplus Z\subseteq K''$ unterscheiden. Also

$$S\cap L_0=\Xi(K'').$$

Die behauptete Dimension folgt. $\square$

**Bedeutung:** Der Kern $L_0$ kostet insgesamt $g+d$ Dimensionen. Sobald ein Fehlerbild aber in $JP_1$ liegt, kostet sein Schnitt mit diesem Kern höchstens $d$. Der nächste Schritt zeigt genau diese Inklusion im bewegten Rahmen.

---

## 5. Bewegter Rahmen und verbesserte Fehlerränge

**Status:** neue Prosabeweise. Die Rahmenkonstruktion und die elementare Ableitungsformel sind Bestand aus PR 370; die Inklusion in $S$ und ihre Kombination mit L1 sind neu. Alle Ableitungen sind formale Ableitungen rationaler Funktionen; keine Analysis und keine Annahme der Charakteristik null.

### 5.1 Rahmen und Notation

Beginne mit einem skalierten Ausgangsverfahren über $K$. Entferne nötigenfalls Nullformen und wähle über einer unendlichen Körpererweiterung einen skalierbaren Ausgangsrahmen wie in PR 370. Bezeichne die unskalierten Koeffizientenspalten mit $A_i,B_i$ und die beiden festen Koeffizientenabbildungen mit $q,p_\beta$. Über $F=K(z)$ setze

$$A_i(X)=A_i+XB_i,\quad q_X=q-Xp_\beta,$$
$$a_i=A_i(z)/A_0(z),\quad b_i=B_i/A_0(z),\quad J=\operatorname{im}q_z,\quad \pi(q_z\xi)=p_\beta\xi.$$

Die Division erfolgt koordinatenweise; $A_0(z)$ ist auf jeder Stelle invertierbar. Der durch Skalierung der Ausgabekoeffizienten kompensierte Rahmen ist ein echtes Verfahren gleicher Länge und Größe. $q_z$ ist injektiv. Alle Defekte $g,d,e,s,\ldots$ in §§5–9 sind die Defekte **dieses** generischen Verfahrens. Die Scherung erhält die Ränge der einzelnen $A_t$ und damit die Indexmengen $Y,\Omega$.

Die formale Derivation $\partial_z$ lässt $K$ konstant und hat $\partial_z z=1$. Für die Richtungswahl darf zusätzlich $T$ transzendent adjungiert werden; dann ist $T$ bei $\partial_z$ konstant. $\lambda=(1,T)$ sorgt dafür, dass $c_\lambda$ auf allen $\Omega$-Stellen nichtnull ist. Die Räume und Dimensionen, die nicht von $\lambda$ abhängen, bleiben bei dieser rein transzendenten Erweiterung unverändert.

Quelle: [`SlopeFrame.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-b/SlopeFrame.lean) (`exists_moving_frame`), die Pakete A/E und der [Bericht von PR 370](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-f/bericht.md). Eine bloße Auswertung bei einem festen $z$ ist für die folgenden Aussagen nicht zulässig.

### 5.2 Erster Fehler liegt in S (L2)

**Lemma L2 (generischer Rahmen, charakteristikfrei).**

$$\boxed{u(J^3_0)\subseteq S.}$$

*Beweis.* Für $j=(j_0,j_1,j_2)\in J^3_0$ schreibe $j_i=q_z\xi_i$ mit $\xi_i\in F^m$. Die Relation lautet nach Multiplikation mit $A_0(z)$

$$0=\sum_i A_i(z)q_z\xi_i.$$

Differenziere diese Identität insgesamt nach $z$ (Punkt bezeichnet die Ableitung der Koeffizientenvektoren):

$$0=\sum_i B_i q_z\xi_i-\sum_i A_i(z)p_\beta\xi_i+\sum_i A_i(z)q_z\dot\xi_i.$$

Division durch $A_0(z)$ und Verwendung der Definition von $u$ ergibt exakt

$$u(j)=\sum_i a_i q_z\dot\xi_i\in S.$$

$\square$

Es wird keine Injektivität der Ableitungsabbildung benötigt. Auch die Ableitung von $A_0(z)^{-1}$ muss nicht betrachtet werden: Wir differenzieren die unskalierte Nullrelation. Das ist der Grund für den einfachen Beweis.

### 5.3 Scharfe Fehlerränge (L3)

Sei $E_{\rm all}=u(J^3_0)$, $E_\lambda=u_\lambda(H_\lambda)$, $\varepsilon_\lambda=\dim E_\lambda$. Aus der Projektionsformel in P1, L2 und L1 folgt

$$\boxed{\dim E_{\rm all}\le2g+3d,\qquad q_{\rm err}\le2g+3d.}\tag{L3a}$$

Denn das projizierte Bild kostet höchstens $2(g+d)$, der Kern auf $E_{\rm all}\subseteq S$ höchstens $d$.

Für die gerichtete Abbildung gilt nach der Koszul-Identität in §2.2 ebenfalls $E_\lambda\subseteq S$. P2 und L1 geben nun

$$\boxed{\varepsilon_\lambda\le g+2d.}\tag{L3b}$$

Diese beiden Aussagen gelten auch in Charakteristik zwei. Insbesondere ist L3b stärker als die aus Geminis Denkspur rekonstruierte allgemeine Schranke P3.

### 5.4 Zweiter Fehler auf dem Kern des ersten (L4)

**Lemma L4 (generischer Rahmen, $2\ne0$).**

$$Q(\ker(u|_{J^3_0}))\subseteq E_{\rm all}\cap U.$$

Für jede Richtung gilt entsprechend

$$w_\lambda(\ker(u_\lambda|_{H_\lambda}))\subseteq E_\lambda\cap U.$$

*Beweis, erste Aussage.* Zu den Koeffizienten $\xi_i$ von §5.2 definiere mit einer **unabhängigen** formalen Variablen $X$

$$R(X;\xi)=\sum_i A_i(X)q_X\xi_i.$$

Die Striche bezeichnen Ableitung nur nach $X$, die Punkte die Ableitung der Koeffizienten nach $z$. Ausmultiplizieren gibt

$$R(z;\xi)=0,\quad R'(z;\xi)=-A_0(z)u(j),\quad R''(z;\xi)=-2A_0(z)Q(j).$$

Liegt $j$ im Kern von $u$, ist $R'(z;\xi)=0$. Differenziere die erste Gleichung insgesamt: $R(z;\dot\xi)=0$, also $j_i'=q_z\dot\xi_i$ ein neues Tripel aus $J^3_0$. Differenziere die zweite Nullgleichung insgesamt:

$$0=R''(z;\xi)+R'(z;\dot\xi)=-A_0(z)(2Q(j)+u(j')).$$

Daraus $Q(j)=-u(j')/2\in E_{\rm all}$. Weil $(u(j),Q(j))\in D$ und $u(j)=0$, ist $Q(j)$ außerdem unterstützt auf $\Omega$ und liegt in $K'$, also in $U$.

*Beweis, gerichtete Aussage.* Für $h=q_z\xi\in H_\lambda$ sei $q_z\eta=\ell h$. Setze $A_\lambda(X)=\lambda_1A_1(X)+\lambda_2A_2(X)$ und

$$R_\lambda(X;\xi,\eta)=A_0(X)q_X\eta-A_\lambda(X)q_X\xi.$$

Direkt ausmultipliziert:

$$R_\lambda(z)=0,\qquad R_\lambda'(z)=-A_0(z)u_\lambda(h),\qquad
R_\lambda''(z)=-2A_0(z)w_\lambda(h).$$

Insbesondere stimmt das Minuszeichen in der zweiten Ableitung: Der Koeffizient von $X^2$ ist $-B_0p_\beta\eta+B_\lambda p_\beta\xi=-A_0(z)w_\lambda(h)$.

Ist $u_\lambda(h)=0$, ergibt Differenzieren von $R_\lambda(z)=0$, dass $q_z\dot\xi\in H_\lambda$ mit Fortsetzung $q_z\dot\eta=\ell q_z\dot\xi$. Differenzieren von $R_\lambda'(z)=0$ ergibt daher

$$2w_\lambda(h)=-u_\lambda(q_z\dot\xi).$$

Also $w_\lambda(h)\in E_\lambda$. Aus D2* und $F_\lambda(h)\in D$ folgt wie zuvor $w_\lambda(h)\in U$. $\square$

**Achtung für Lean:** Es wird hier **nicht** behauptet, die Abbildung $\xi\mapsto\dot\xi$ sei $F$-linear. Die Identität wird für jeden Kernvektor einzeln hergeleitet. $w_\lambda$ und $Q$ sind selbst lineare Abbildungen; die Bildinklusion genügt für Rang-Nullität. Das vermeidet einen unnötigen Linearitätsbeweis über die Derivation.

### 5.5 Direkte Antwort auf Geminis Unterschritt 2.2

Aus L4 und Rang-Nullität für die erste Projektion des Bildes von $\Phi_D$ folgt

$$\dim\Phi_D(J^3_0)=\dim E_{\rm all}+\dim Q(\ker u)
\le \dim E_{\rm all}+\dim(E_{\rm all}\cap U)\le2\dim E_{\rm all}.$$

Damit gelten für $2\ne0$ im generischen Rahmen **ohne $p$ oder $\tau$**:

$$\boxed{r_{0,Z}\le4g+6d,\quad g_{\rm err}\le4g+6d,\quad q_{\rm err}\le2g+3d.}\tag{RANK}$$

Die erste Ungleichung benutzt GEM-2, denn $r_{0,Z}$ ist der Rang des auf $\Omega$ eingeschränkten Fehlerpaares. Analog

$$\dim F_\lambda(H_\lambda)\le\varepsilon_\lambda+\dim(E_\lambda\cap U)\le2\varepsilon_\lambda.\tag{PAIR}$$

Dies ist stärker als eine bloße Kontrolle des ersten Fehlers. Sie löst den in 2.2 formulierten Rangabschätzungs-Teil im generischen Rahmen für $2\ne0$. Keine Aussage über die Größe dieser Ränge in einem *beliebigen festen* SN2-Rahmen. Für Charakteristik zwei bleiben L1–L3 gültig, L4 benötigt aber ausdrücklich $2\ne0$.

---

## 6. Neue Steigung: zwei Koszul-Familien und gemeinsamer Ranghaushalt

**Status:** neue vollständige Prosaherleitung, von Claude isoliert zu prüfen. Dies ist der Kern des neuen Ergebnisses.

Sei jetzt $2\ne0$ und $\lambda=(1,T)$ die generische Richtung im bewegten Rahmen. Behalte $H_e=\ker\psi$, $b_e=\operatorname{codim}_H H_e$. Definiere

$$r_e=\operatorname{rk}(u_\lambda|_{H_e}),\qquad
E_e=u_1(H_e)+u_2(H_e).$$

Die Abbildungen $u_1,u_2$ bezeichnen die beiden Koordinatenrichtungen. $H_e$ ist bereits über $K(z)$ definiert und unabhängig von $T$. Daher hat die generische Kombination $u_1+T u_2$ auf $H_e$ Rang mindestens so groß wie jede Einzelabbildung: Für einen nichtverschwindenden Minor von $u_1$ ist der konstante Koeffizient des entsprechenden Minors der Kombination nichtnull, für $u_2$ der führende Koeffizient. Somit

$$\dim E_e\le2r_e.\tag{E-e}$$

Außerdem liegt $E_e\subseteq S\cap L_0$ und hat daher Dimension höchstens $d$: Auf $H_e$ ist $c_i(\pi(h)+b_0h)=0$ auf allen Stellen (auf $\Omega$ wegen Definition, auf $Y$ wegen $c_i=0$). D2* gibt $b_0u_i=w_i\in K'\subseteq K''$, also $u_i\in L_0$, und L2 liefert die Inklusion in $S$. Insgesamt gilt sogar $\dim E_e\le\min(d,2r_e)$.

### 6.1 Exakter gemeinsamer Ranghaushalt (L5)

**Lemma L5.**

$$\boxed{b_e+r_e=\operatorname{rk}(F_\lambda|_H)\le2\varepsilon_\lambda.}$$

*Beweis.* Für $h\in H$ gilt $F_\lambda(h)=0$ genau dann, wenn $u_\lambda(h)=0$ und $\psi(h)=0$. Denn wenn beide Partner verschwinden, liefert D2* wegen der Nichtnullheit von $c_\lambda$ an jeder $\Omega$-Stelle $\psi(h)=0$. Umgekehrt gilt bei $u_\lambda(h)=0$ und $\psi(h)=0$ auch $w_\lambda(h)=0$, wieder wegen D2* (auf $Y$ verschwindet $c_\lambda$). Also

$$\ker(F_\lambda|_H)=\ker(u_\lambda|_{H_e}).$$

Rang-Nullität ergibt $\dim H-\dim\ker(u_\lambda|_{H_e})=b_e+r_e$. Die Ungleichung folgt aus PAIR, da $H\subseteq H_\lambda$. $\square$

Insbesondere $b_e\le2(g+2d)$; die Gleichung mit $r_e$ ist aber stärker als diese isolierte Schranke. Genau das simultane Budget ermöglicht die nächste Verbesserung.

### 6.2 Die beiden Koszul-Familien (L6)

**Lemma L6.** Sei $W=V_0\cap H_e$. Dann

$$\boxed{2\dim W\le b_e+\dim E_e\le b_e+\min(d,2r_e).}$$

*Beweis.* Für $h\in V_0$ liegen $a_1h,a_2h$ in $H$. Daher ist $\psi(a_i h)$ definiert. Auf $\Omega$ lautet die Definition des Fehlers

$$u_i(h)|_\Omega=\psi(a_i h)-a_i\psi(h)+c_i h|_\Omega.$$

Für $h\in W$ verschwindet $\psi(h)$, also

$$c_i h|_\Omega=u_i(h)|_\Omega-\psi(a_i h).$$

Somit liegen beide Familien $c_1W$ und $c_2W$ (unterstützt auf $\Omega$) im gemeinsamen Raum $E_e|_\Omega+\psi(H)$, dessen Dimension höchstens $\dim E_e+b_e$ ist.

Die Summe der beiden Familien ist direkt, und jede Familie hat Dimension $\dim W$. Beweis: Für $h_1,h_2\in W$ mit $c_1h_1+c_2h_2=0$ ist

$$j=(-a_1h_1-a_2h_2,h_1,h_2)\in J^3_0.$$

Sein $\Theta$-Bild ist die fragliche Summe. Die Injektivität von $\Theta$ auf $J^3_0$ ergibt $j=0$ und damit $h_1=h_2=0$. Es genügt dieselbe Relation auf $\Omega$, weil die $c_i$ auf $Y$ verschwinden. Der Dimensionsvergleich liefert die Behauptung. $\square$

**Bemerkung:** Es werden hier nicht drei Koszul-Kopien als unabhängig ausgegeben. Gerade für $s>0$ hätte die volle Koszul-Abbildung einen Kern. Die zwei verwendeten Kopien sind ohne weitere Voraussetzungen unabhängig, wie das explizite Tripel zeigt.

### 6.3 Kombination (L7)

Aus $\dim W\ge s-b_e$ und L6 folgt

$$2s\le3b_e+\min(d,2r_e)\le3b_e+2r_e.$$

L5 liefert $b_e\le2\varepsilon_\lambda-r_e$. Daher

$$2s\le6\varepsilon_\lambda-r_e\le6\varepsilon_\lambda.$$

Zusammen mit L3b:

$$\boxed{s\le3\varepsilon_\lambda\le3g+6d.}\tag{L7}$$

Dies ist die neue globale Fehlerabschätzung im generischen Rahmen. Für das erste Ungleichheitszeichen wird die gemeinsame Rangrechnung L5 benötigt; die bloßen Einzelabschätzungen $b_e\le2\varepsilon_\lambda$ und $\dim E_e\le d$ wären schwächer.

Zum Vergleich der Zwischenstände:

- Ursprünglicher PR 370: $s\le6\varepsilon\le18(g+d)$ mit gemeinsamem Fehlerraum auf $H$.
- Nach Rekonstruktion der gerichteten Schranke und L1–L3: Der frühere Zweierkettenbeweis ließe sich allein mit einer Richtung durchführen und gäbe $s\le4\varepsilon_\lambda\le4g+8d$. Dazu müssten vier gerichtete Fehlerbedingungen gestellt werden.
- Der neue Beweis verwendet stattdessen L5/L6 und kommt auf $s\le3\varepsilon_\lambda$. Die Quadratrelation wird nicht zweimal hintereinander bis zur Identität erzwungen; es genügt, ihren zweiten Fehler auf dem Kern des ersten zu kontrollieren.

---

## 7. Allgemeine Tensorrangschranke und genaue Arithmetik

Setze L7 in DIM2 ein:

$$3m-8x+10g+15d+15e+5h_* = 5s\le15g+30d.$$

Also

$$3m+15e+5h_*\le8x+5g+15d.\tag{S1}$$

Verdopple und benutze DIM1:

$$\begin{aligned}
6m+30e+10h_*&\le16x+10g+30d\\
&=16x+15(g+2d)-5g\\
&=31x-15v-30e-15h_*-5g.
\end{aligned}$$

Damit

$$\boxed{6m+15v+60e+25h_*+5g\le31x.}\tag{S2}$$

Wegen Nichtnegativität aller zusätzlichen Terme folgt $6m\le31x=31(5r-24m)$, also

$$750m\le155r\quad\Longleftrightarrow\quad150m\le31r.$$

**Neuer Kandidatensatz:** Über jedem Körper mit $2\ne0$ gilt für jedes bilineare Verfahren $150m\le31r$. Für den Übergang von einem beliebigen Verfahren zu einem skalierten generischen Rahmen entfernt man Null-$\alpha$-Summanden, wählt wie in PR 370 eine Basis und erweitert den Körper. Die Länge steigt dadurch nicht; der gesamte Beweis benutzt dann nur SC und die beiden freien transzendenten Parameter. Man braucht keine Gleichheit des Tensorrangs unter Körpererweiterung: Das ursprüngliche Verfahren liefert ein Verfahren derselben oder kleineren Länge über dem Erweiterungskörper. Anwendung auf eine Zerlegung minimaler Länge ergibt

$$\boxed{R_K(\langle3,2,m\rangle)\ge\left\lceil\frac{150m}{31}\right\rceil.}$$

Für $m=0$ gilt die Ungleichung trivial. Alle Defektrechnungen können in $\mathbb Z$ durchgeführt werden, wie bei `length_of_dimension_bounds` in PR 370.

### 7.1 Numerische Auswertung (exakte rationale Arithmetik)

| Schranke | Koeffizient | Dezimalwert | $m=12$ | $m=13$ | $m=1000$ | $m=10000$ |
|---|---:|---:|---:|---:|---:|---:|
| PR 370 | $423/88$ | 4.8068181818 | 58 | 63 | 4807 | 48069 |
| Vorheriger ChatGPT-Ansatz (A6) | $332/69$ | 4.8115942029 | 58 | 63 | 4812 | 48116 |
| Neuer Beweis mit nur $\dim E_e\le d$, ohne gemeinsamen Ranghaushalt | $324/67$ | 4.8358208955 | 59 | 63 | 4836 | 48359 |
| **L7/S2** | **$150/31$** | **4.8387096774** | **59** | **63** | **4839** | **48388** |
| Geminis M2, nur $d=0$ + FE | $469/97$ | 4.8350515464 | 59 | 63 | 4836 | 48351 |
| Geminis M2', nur $p=g$ | $229/47$ | 4.8723404255 | 59 | 64 | 4873 | 48724 |

Die Tabellenwerte sind Aufrundungen. Die Differenz zur PR-370-Steigung ist exakt $87/2728$. Die L7-Herleitung ist für beliebige Defekte, aber nur im generischen Rahmen; die anderen bedingten Schranken bleiben als solche interessant. Die im letzten Gemini-Denkprotokoll genannte Steigung $4{,}8318$ wird nicht als bewiesen behandelt.

Die Zwischenstufe $324/67$ folgt aus $b_e\le2g+4d$ und $2s\le3b_e+d$, also $2s\le6g+13d$. DIM2 ergibt $6m\le16x+10g+35d\le(67/2)x$. Dies ist ein unabhängiger einfacherer Zwischencheck innerhalb der neuen Argumentation.

Die neue **allgemeine** Schranke liefert keinen neuen exakten Rang bei $m=12$ oder $m=13$: Die bereits vorhandenen Familiensätze liefern 59 bzw. 64. Die offenen Möglichkeiten bleiben 59/60 und 64/65. S2 ist allerdings stärker als die bloße Steigung und kann bei späterer Strukturarbeit verwendet werden. Keine alten normalisierten Kerntupel mit neuen generischen Rängen vermischen.

Reproduktion der Zahlentabelle (Python-Standardbibliothek, im Chat ausgeführt):

```python
from fractions import Fraction as F
from math import ceil
for q in (F(423,88), F(332,69), F(324,67), F(150,31), F(469,97), F(229,47)):
    print(q, float(q), [ceil(q*m) for m in (12,13,1000,10000)])
print(F(150,31)-F(423,88), 5*F(150,31)-24)
```

Dies prüft nur die Arithmetik, nicht die mathematischen Voraussetzungen.

---

## 8. Weitere Folgerungen und Einordnung der früheren ChatGPT-Analyse

### 8.1 Lineare Auswertung auf $H_e$ (charakteristikfrei)

Schon im festen Rahmen hat eine Relation $j\in H_e^3\cap J^3_0$ die Eigenschaft $u(j)|_\Omega=-\Theta(j)$. Außerdem $G(\Phi_D(j))=0$, da $\pi(j_i)+b_0j_i$ auf $\Omega$ verschwindet und $c_i$ auf $Y$. Daher liegt $u(j)\in L_0$. Das liefert, über die Injektivität von $\Theta$ auf diesen Relationen,

$$3\dim H_e\le m+g+d.$$

Im bewegten Rahmen liegt $u(j)$ zusätzlich in $S$, weshalb L1 die Schranke noch verbessert:

$$3\dim H_e\le m+d.$$

Noch genauer: Wendet man $\pi$ direkt auf $j_0+a_1j_1+a_2j_2=0$ an, erhält man auf $\Omega$ $\Theta(j)=u_1(j_1)+u_2(j_2)$. Also ist die Kerndimension auch höchstens $\dim E_e\le2r_e$, und insgesamt

$$3(n-b_e)\le m+\min(d,2r_e).$$

In $2\ne0$ folgt mit L5/L3b beispielsweise $3n\le m+6g+13d$. Diese Folgerung allein ist schwächer als S2; sie kann jedoch bei gekoppelten Defektrangtests nützlich sein.

### 8.2 Allgemeine quadratische Auswertung auf $H_{N3}$

Geminis und Astras G2 bleibt anwendbar. Da auf $H_e$ die beiden Fehlerabbildungen durch ihre ersten Partner bestimmt sind, gilt

$$b_{N3}\le b_e+\operatorname{rk}\big((u_1,u_2)|_{H_e}\big)\le b_e+2r_e.$$

Zusammen mit L3a ergibt sich

$$6(n-b_e-2r_e)\le k-g+q_{\rm err}\le k+g+3d\quad(2\ne0).$$

Auch diese Ungleichung ist eine notwendige Bedingung, kein selbständiger Abschluss der Rangfrage. Bei $g=d=0$ ergibt sich $b_e=r_e=q_{\rm err}=0$ im generischen Rahmen, was den E2-Mechanismus widerspiegelt. Im festen Rahmen bleibt PR 372 mit seiner Minimalvoraussetzung $p=0$ das geeignete Resultat.

### 8.3 Was gegenüber der vorigen Antwort ersetzt wird

Die vorherigen A1/A2 ($q_{\rm err},\dim u(J^3_0)\le3(g+d)$) bleiben als **feste-Rahmen-Schranken** gültig. A4 ($\varepsilon_\lambda\le2g+3d$) wird durch P3 in jedem Rahmen und L3b im bewegten Rahmen verbessert. A5 ($b_e\le4g+6d$) wird durch $b_e+r_e\le2(g+2d)$ ersetzt. Die alte Steigung $332/69$ ist damit überholt, sofern der neue Beweis hält.

---

## 9. Charakteristik zwei: verbesserte notwendige Bedingung, kein Rangabschluss

**Status:** neue Prosaherleitung, als separater Auftrag zu prüfen. Kein Bestandteil des Beweises von S2. Hier wird ausschließlich der charakteristikfreie Teil L1–L3 verwendet, kombiniert mit Astras Zwei-Rahmen-Argument aus `erkundung/astra-erweiterung-7/openrouter/antwort.md`, §4.

Die Division durch zwei in L4 ist in Charakteristik zwei nicht möglich. Die folgenden Aussagen ersetzen sie nicht, sondern verbessern nur den Maßstab für den bekannten fehlenden Rangsatz.

Sei über dem Ausgangskörper die feste Abbildung

$$F_0=B_0q-A_0p_\beta:K^m\to K^r,\qquad k_0=\dim\ker F_0.$$

Wähle zwei unabhängige generische Scherparameter $z,w$ und eine gemeinsame generische Richtung $\lambda=(1,T)$, arbeite über $K(z,w,T)$. Die beiden Scherrahmen haben durch Austausch der freien Variablen dieselben Defektdimensionen. Für jeden Rahmen definiere einen Koeffizientenraum von $\xi$, dessen $h=q_z\xi$ bzw. $q_w\xi$ in $V_0$ liegt und für den

$$u_\lambda(h)=u_\lambda(\ell h)=0$$

gilt. Da $h,\ell h\in H_\lambda$, kosten diese beiden linearen Bedingungen höchstens $2\varepsilon_\lambda\le2g+4d$ Dimensionen. Folglich hat jeder der beiden Koeffizientenräume Dimension mindestens

$$s-2g-4d=\frac{3m-8x}{5}-d+3e+h_*\ge\frac{3m}{5}-\frac{21x}{10}.$$

Der Schnitt im gemeinsamen $m$-dimensionalen Koeffizientenraum besitzt mindestens $m/5-21x/5$ Dimensionen.

Für einen Vektor im Schnitt gibt es die Fortsetzungen $\eta_z,\zeta_z$ bzw. $\eta_w,\zeta_w$ mit $q_z\eta_z=\ell_z q_z\xi$, $q_z\zeta_z=\ell_z q_z\eta_z$ usw. In Charakteristik zwei ist die $X$-Ableitung der bewegten Relation unabhängig von $X$:

$$R_\lambda'(X;\xi,\eta)=F_0\eta-F_\lambda^{\rm raw}\xi,
\quad F_\lambda^{\rm raw}=B_\lambda q-A_\lambda p_\beta.$$

Damit liegen $\eta_z-\eta_w$ in $\ker F_0$. Forderung der Gleichheit der beiden ersten Fortsetzungen kostet höchstens $k_0$ Dimensionen. Danach liegen auch $\zeta_z-\zeta_w$ in $\ker F_0$ und deren Gleichheit kostet höchstens nochmals $k_0$.

Für ein verbleibendes gemeinsames Tupel $(\xi,\eta,\zeta)$ haben beide quadratischen Relationspolynome doppelte Nullstellen bei $z$ und $w$; wegen des Grades höchstens zwei sind sie identisch null. Aus der Elimination folgt koordinatenweise

$$A_0(X)^2 q_X\zeta=A_\lambda(X)^2 q_X\xi.$$

Homogenisiere in zwei Variablen. Auf $\Omega$ sind $A_0(X)$ und $A_\lambda(X)$ teilerfremde Linearformen (deren Koeffizientendeterminante ist nichtnull wegen $c_\lambda$). Also müsste $A_0^2$ die homogene Linearform $q_X\xi$ teilen, die deshalb dort identisch null ist. Es folgt $h|_\Omega=0$. Da $c_\lambda h=\Theta(j_\lambda(h))$ und das Tripel in $J^3_0$ liegt, liefert $\Theta$-Injektivität $h=0$ und $q_z$-Injektivität $\xi=0$. Der gemeinsame Koeffizientenraum war also nach Abzug der beiden Rangkosten null.

Damit gilt die neue notwendige Bedingung

$$\boxed{k_0\ge\frac{m}{10}-\frac{21x}{10}\qquad(2=0).}\tag{CHAR2}$$

Astra hatte zuvor $k_0\ge m/10-28x/5$ erhalten. CHAR2 ist eine Verbesserung des Koeffizienten von $x$, aber kein unbedingter Steigungssatz: Es fehlt noch eine geeignete obere Schranke für $k_0$ bei kurzen Verfahren. Beispielsweise würde $k_0\le (1/10-\gamma)m+Cx$ mit $\gamma>0$ nun $x\ge\gamma m/(C+21/10)$ liefern.

Ein einfacher charakteristikfreier Test für diese obere Schranke: Im festen skalierten Rahmen ist $\ker F_0$ unter $q$ der Kern von $\kappa|_J$ (bis auf Skalierung/Vorzeichen). Er schneidet $H_\lambda$ trivial für jede Richtung mit $c_\lambda$ wie oben: Wenn $\kappa(h)=0$, dann $c_\lambda h\in K'$, aber $c_\lambda h=\Theta(j_\lambda(h))\in Z$ und die Injektivität erzwingt $h=0$. Das liefert nur $k_0\le m-\dim H_\lambda$, nahe Yang im Allgemeinen nicht genug. Kein Anspruch auf den fehlenden oberen Satz.

---

## 10. Strang B: jüngster Repository-Stand und Literaturhinweis

Strang B wurde in dieser Fortsetzung nicht neu angegriffen; die konkrete allgemeine Verbesserung im Strang A hat Vorrang. Beim aktuellen Repo-Abgleich sind jedoch zwei neue PRs zu berücksichtigen.

- [PR 380](https://github.com/Justus42/matmul-rank-n2m/pull/380) ist inzwischen gemergt. Körperunabhängiger Prosabeweis $\ell\le5$ bei $m=5$ für isolierte exakte Rang-zwei-Blöcke; vollständige Suche für $m=6,\mathbb F_2$ mit 0 verträglichen 7er-Bahnen unter 339450930 getesteten. Der körperunabhängige Fall $m=6$ bleibt offen. Quellen: [`m5/beweis.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/abflachung-bloecke/m5/beweis.md), `m5/rechnung.md`.
- [PR 381](https://github.com/Justus42/matmul-rank-n2m/pull/381) (gemergt) enthält Geminis Literaturbericht und Claudes Einordnung. **Neuheit:** Die Abflachungs-/Gram-Defektidentität ist laut der Einordnung ein bereits bekanntes Werkzeug (Tomar, arXiv:2610.11823, §4.2; Yang u.a., arXiv:2609.18722, Prop. 5.3, Sättigungsfall). Sie darf nicht als neue mathematische Entdeckung der Chats ausgegeben werden. Ob die konkreten Brent-Fehlerkorrespondenzen bzw. die neue Steigung in der Literatur vorhanden sind, wurde nicht geprüft. Quelle: [`literatur/einordnung.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/abflachung-bloecke/literatur/einordnung.md). Den PDF-Bericht und die genannten Literaturvolltexte habe ich in dieser Fortsetzung nicht unabhängig geprüft.
- [PR 382](https://github.com/Justus42/matmul-rank-n2m/pull/382) war offen. Der Bericht [`allgemein/antwort.md`](https://github.com/Justus42/matmul-rank-n2m/blob/eb170c5cbe43233d3f0cb1b14d0362b21091c5f9/erkundung/abflachung-bloecke/allgemein/antwort.md) enthält ein Gegenbeispiel zur vermuteten Untergrenze $\dim W_0\ge2\ell$: Bei $m=\ell=6$ über $\mathbb F_2$ gibt es exakte Blöcke mit $\dim W_0=11$; Kopien liefern beliebig große additive Lücken. Die Spurdualität selbst bleibt gültig. Der Beweis für $m=4$ lässt sich direkt aus der quadratischen Schranke ablesen. Ein kürzerer Rang-drei-Ausschluss liefert $\ell-1\le2(m-3)$, der bei $m=6,\ell=7$ nicht widersprüchlich ist. Für Defekt eins gibt es einen isolierten Sechserkern bei $m=4$ über $\mathbb F_2$ mit zwei Rang-eins-$B_u$, der nicht zu einer vollständigen Abflachung ergänzt werden kann; vollständige Suchen schließen bei $m=3,4$ über $\mathbb F_2$ mehr als $m+1$ Rang-zwei-Blöcke in einem vollständigen Defekt-eins-Verfahren aus. Allgemeine Schranken bleiben offen. Die Rechnungen wurden hier nicht wiederholt.

Somit ist der Ansatz $\dim W_0\ge2\ell$ als allgemeiner Hebel erledigt. Für die geometrische Linie bleiben die Block- und Ergänzungsstruktur interessant; sie ist aber **keine Voraussetzung** der neuen Steigungsherleitung L1–L7. Auch die Behauptung $\ell\le m+p$ ist weiterhin eine offene Forschungsfrage, kein bewiesener Satz.

---

## 11. Empfohlener Lean-Bauplan nach unabhängiger Prosaprüfung

Die folgende Liste ist ein Vorschlag, keine ausgeführte Formalisierung. Wiederverwendung des bestehenden bewegten Rahmens und des integrierten Pakets F spart die erneute Entwicklung der Körpererweiterungsbrücke.

| Paket | Ziel | Bestand / Hinweise |
|---|---|---|
| F1 | $\Xi:K^r\to S$, Kernel $K'\oplus Z$; $\dim(S\cap\ker B)=d$ | `FamBrent.decomp_gen`, `syzygy_dimension`, `Wmap`, K1; Quotient über $K'$ oder die T7-Direktsumme |
| F2 | Gerichtete Projektionsschranke $\dim P(c_\lambda K')\le g+d$ | `projected_c_span_bound` als Vorlage; verwende T17 für $a_i c_\lambda-\ell c_i$; keine SN2-Annahme |
| F3 | $H_\lambda$ und seine gerichtete Fehlerabbildung; Brent-Paar auf diesem Raum | Nicht `Fl` aus `R328D` auf einen zu großen Raum anwenden. Definiere die Erweiterung über die zwei $J$-Vektoren oder über $j_\lambda(h)\in J30$ und beweise Kompatibilität auf `f0N`. |
| F4 | Im bewegten Rahmen $u(J30)\subseteq S$, $\varepsilon_\lambda\le g+2d$ | L2/L3; `SlopeFrame`, Parameterderivation. Nur die Nullrelation insgesamt differenzieren. |
| F5 | Zweiter Fehler auf Kern des ersten: $w_\lambda(\ker u_\lambda)\subseteq E_\lambda\cap U$ bei $2\ne0$ | L4; formale zweite Ableitung; kein linearer Ableitungsoperator über $K(z)$ nötig. |
| F6 | Generische Richtung $\lambda$ und gemeinsamer Ranghaushalt | Entweder zusätzlicher `RatFunc`-Parameter $T$ mit $\partial_z T=0$, oder **zuerst** über einem unendlichen konstanten Körper einen Skalar $T$ mit allen Nichtnullbedingungen und maximalem Richtungsrang wählen. Beim letzteren Weg muss begründet werden, dass $T$ konstant gewählt werden kann (siehe unten). |
| F7 | Zwei unabhängige Koszul-Kopien auf $V_0\cap H_e$, L6/L7 | `Fam.decomp_gen` für die Injektivität von $\Theta$; $H_e$ als Kern der $\Omega$-Auswertung. |
| F8 | S2 und $150m\le31r$, allgemeine Rangbrücke | Arithmetik aus `SlopeBound.lean`; Nichtnegativität und DIM1/DIM2; separater Satzplatz und Lösung falls gewünscht. |

**Zur konstanten Richtungswahl (F6):** Man kann den Ausgangskörper vor der Scherung rein transzendent und unendlich machen. Über $K(z)$ sind die Nichtnullbedingungen an $T$ endlich viele nichtverschwindende Polynome (die linearen $c_1(t)+T c_2(t)$ und zwei ausgewählte Minoren für $u_1,u_2$ auf $H_e$). Jedes solche Polynom hat endlich viele Nullstellen in $K(z)$; der konstante unendliche Unterkörper $K$ enthält daher einen gemeinsamen zulässigen Wert. Das ist ein alternativer Weg, die zweite RatFunc-Derivation zu vermeiden. Die beiden Minoren dürfen separat gewählt werden und werden als Polynome der generischen Kombination nachgewiesen. $H_e$ muss vor dieser Wahl definiert werden; es hängt nicht von $T$ ab.

**Vorgeschlagener minimaler Endsatz** (nur mathematisch, Lean-Typen/Namespaces an Bestand anpassen):

```lean
-- Entwurf, nicht ausgeführt
 theorem rank_three_two_slope_150_31 (K : Type u) [Field K]
     (hTwo : (2 : K) ≠ 0) (m : ℕ) :
     150 * m ≤ 31 * tensorRank K 3 2 m := by
   -- Beweis über generischen Rahmen und neue L7-Ungleichung
```

Für den Erkundungsstatus genügen zunächst eine separate Projektkopie, genaue Befehle, Prüfsummen, Versionsangaben und `#print axioms`. Der hier notierte Satzkopf ist ein Vorschlag, kein existierender Lean-Satz. Kein `sorry` im Lösungsbeweis, keine neuen Axiome, kein `native_decide`. Ein absichtlicher Challenge-Satzplatz ist davon zu unterscheiden. Projektprotokoll und Eigentümerfreigabe bleiben maßgeblich.

---

## 12. Prüfcheckliste, Grenzen und nächste Entscheidung

### 12.1 Isolierte Beweisprüfung

1. **L1:** Verifiziert T7 die volle direkte Summe $K'\oplus\Theta(J^3)$? Ja nach den Aussagen zu $b_iq_k$ modulo $K'$. Stimmt $\ker\Xi=K'\oplus Z$? Hier muss die vollständige T7-Zerlegung, nicht nur Injektivität von $\Theta$ auf $J^3_0$, benutzt werden. Ist die Rückrichtung der Gleichheit $S\cap L_0=\Xi(K'')$ korrekt? Der Unterschied zweier Urbilder liegt in $K'\oplus Z\subseteq K''$.
2. **P2:** Die Minorenidentität $a_i c_\lambda-\ell c_i$ hat korrektes Vorzeichen. T17 wird nur auf $J$ angewandt. $P(\ell K'')$ hat Rang höchstens $d$, weil $\ell(K'+Z)\subseteq K''$.
3. **L2:** Differenziert wird die **unskalierte** Relation. $\xi_i$ sind rationale Funktionsvektoren. Es gibt keinen Schluss von einem festen Rahmen auf die generische Relation ohne Körpererweiterung.
4. **L3b:** Der gerichtete Fehler ist genau das negative erste Fehlerbild des Koszul-Tripels in $J^3_0$; also in $S$. $\kappa(h)\in K'$ gilt für alle $h\in J$. Die Kerndimension ist $d$, nicht $g+d$.
5. **L4:** Zweite Ableitung $-2A_0(z)w_\lambda(h)$; für $h$ im Kern der ersten Abbildung liegt $q_z\dot\xi$ wirklich in $H_\lambda$. Die Division durch 2 erfolgt nur hier und ist ausdrücklich beschränkt. Keine falsche Behauptung der $F$-Linearität der Derivation.
6. **L5/L6:** $H_e$ ist unabhängig von der Richtungswahl; $c_\lambda$ überall auf $\Omega$ nichtnull; generischer Rang von $u_1+Tu_2$ mindestens beide Einzelränge. Die Kosten $b_e$ und $r_e$ werden über denselben gerichteten Fehlerraum gezählt. Für $W\subset V_0$ liegen $a_i h$ in $H$, daher ist $\psi(a_i h)$ definiert. Die Injektivität der **zwei** Koszul-Kopien folgt aus dem expliziten Syzygientripel.
7. **S2:** Algebra und Nichtnegativität in genau demselben generischen Rahmen; keine SN2/Faser-Voraussetzung.
8. **Rangbrücke:** Körpererweiterung und Entfernen von Nullsummanden führen nie zu einer größeren Länge. Der Satz behauptet keine Invarianz des Rangs bei Körpererweiterung.

### 12.2 Was hier nicht getan wurde

- Kein neuer Lean-Bau, keine unabhängige Prüfung nach Projektprotokoll, kein Literatur-/Neuheitsnachweis. Die vorhandenen Dateilauf-Berichte und Satzsignaturen wurden im Repo gelesen.
- Keine neue Suche nach Rang-zwei-Blöcken, keine Wiederholung der HK- oder endlichen Bahnsuchen. Ein Test an HK-Verfahren mit $p=0$ wäre ohnehin nur ein Nullfehler-Test. Sinnvoll als unabhängige numerische Gegenprobe wären echte positive-Defekt-Verfahren mit nichttrivialem $H_\lambda$ und $V_0$ im generischen Rahmen.
- Keine Rekonstruktion der exakten unbekannten Beweiskette hinter Geminis Denkspur $4{,}8318$. Die Verschärfung P2 ist konkret rekonstruiert; L1–L7 sind eine neue zusammenhängende Herleitung. Die abgebrochene spätere Denkspur spricht einen möglichen Gegenfall mit Dummy-Term an, ohne Matrizen oder vollständige Herleitung; kein überprüfbares Gegenbeispiel. Der generische Rahmen ist essentiell, und der Beweis oben lässt Null-$\alpha$-Summanden vorher entfernen.
- Keine universelle Kontrolle von $\tau$, keine Aussage zur vollen Modulstabilität bei $d>0$. Die neue Route umgeht diese Forderung vollständig.
- Keine neue allgemeine Schranke in Charakteristik zwei, kein Schluss $R(\langle3,2,12\rangle)=60$ oder $R(\langle3,2,13\rangle)=65$. Kein Eingriff ins Repository.

### 12.3 Entscheidungsempfehlung

Zuerst die kurze Kette L1–L7 unabhängig prüfen und, falls sie hält, eine isolierte Lean-Ausarbeitung beauftragen. Das ist deutlich wertvoller als weitere Resttupel-Filter: Der neue Kandidat gilt für alle $m$ und beliebige Defekte. Erst danach weitere Optimierungen des Koeffizienten oder den Charakteristik-zwei-Zweig angehen. Strang B bleibt interessant, ist aber für die neue Steigung nicht erforderlich. Bei der Literaturprüfung zwischen der bereits bekannten Gram-Defektidentität und den konkret neuen Kopplungsabschätzungen unterscheiden.

## Quellenregister

Alle Repo-Pfade beziehen sich auf den oben genannten gelesenen Stand, sofern nicht explizit der Kopf von PR 382 angegeben ist.

- [PR 370: Längen- und Tensorrangschranke aus dem bewegten Rahmen](https://github.com/Justus42/matmul-rank-n2m/pull/370), [`paket-f/bericht.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-f/bericht.md), [`SlopeBound.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-f/SlopeBound.lean).
- [PR 372: Quadratische Defektschranke](https://github.com/Justus42/matmul-rank-n2m/pull/372), [`e2-lean/bericht.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/defektklassifikation/e2-lean/bericht.md).
- [PR 376: Astras allgemeine Kopplung](https://github.com/Justus42/matmul-rank-n2m/pull/376), [`astra-lage/antwort.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/astra-lage/antwort.md).
- [`FamBrent.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/lean/YangBounds/FamBrent.lean), [`Fam3K1.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/lean/YangBounds/Fam3K1.lean), [`R328D.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/lean/YangBounds/R328D.lean).
- [`astra-erweiterung-7/openrouter/antwort.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/astra-erweiterung-7/openrouter/antwort.md), bewegter Rahmen und Zwei-Rahmen-Idee für Charakteristik zwei.
- Gemini, vom Benutzer im Chat übermittelter vollständiger Schritt 1 (`Eingefügter Text.txt`) und Schritt 2.1 (Chatnachricht). Abgebrochene Denkspur 2.2 (`Eingefügter Text (2).txt`); abgebrochene Folgeprüfung (`Eingefügter Text(1).txt`). Die Denkspuren sind Anregungen und keine Belegstellen für ausgeführte Beweise.
- ChatGPT, vorherige Antwort A1–A6 (im Chat), sowie vorliegende Fortsetzung L1–L7, S2 und CHAR2.
