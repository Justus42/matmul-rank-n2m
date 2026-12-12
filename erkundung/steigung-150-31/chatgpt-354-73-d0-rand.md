Außerhalb der Stufen, ungeprüft, kein Status.

# 354/73: Randreduktion auf den gemeinsamen Rückkehrkern in Charakteristik 2

**Lesestand:** `Justus42/matmul-rank-n2m`, `main` beim Abruf: [`1d1f6e750b02c7be2d538f4b3985073f5f3edf74`](https://github.com/Justus42/matmul-rank-n2m/commit/1d1f6e750b02c7be2d538f4b3985073f5f3edf74). Sämtliche folgenden Dateiverweise beziehen sich auf diesen Commit. Nur lesend gearbeitet; keine Repo-Änderung, kein Lean-Bau, keine neue LP-Optimierung, keine Verfahrenssuche.

**Ergebnis:** Die vorgegebene δ-Rechnung ist richtig. Es gelten sogar die gemeinsame Randabschätzung

$$
2\nu\le S,\qquad
\dim D_0\ge \frac9{73}m+\frac{23v+15\nu}{4}-\frac{939}{292}S.
$$

Der eine geprüfte geometrische Hebel ist der zusätzliche Rang der zweiten Koordinatenrückkehr modulo dem Bild der ersten, beide unter demselben Hasse-/Brent-Fehler `wD0`. Der Abzug lässt sich exakt in die RET-Kette einsetzen. Ein proportionaler unterer Rangnachweis für diese Quotientenabbildung gelingt jedoch nicht. Damit keine neue Steigung; Abbruch an der ausdrücklich bezeichneten Dimensionsaussage am Ende.

## Hergeleitet

### 1. Notation und gewichtete Reste

Wir arbeiten im bewegten, skalierten Rahmen über $F=k(z)$, $\operatorname{char} k=2$, mit guter Richtung $(1,t)$, $t\ne0$, wie in `slope_354_73_moving_two`. Schreibe

- $S=73r-354m$, $x=5r-24m=(18m+5S)/73$;
- $N=n-B=\dim E$, $N_0=\dim E_0$, $a_*=\dim A_{12}$, $k_0=\dim D_0$;
- $R=r_E(1,t)$, $r_1=r_E(1,0)$, $r_2=r_E(0,1)$, $P=r_1+r_2$, $T=\dim EE$;
- $\delta=\dim\mathcal D'$ (`DEprime`). **Nicht** $\Delta_A$;
- $A=a''_S$ (`aS`), $h=h_*$, $D_S=\dim\mathcal D_S$, $L=\dim HP_2$.

Die übrigen Größen entsprechen den Lean-Namen aus `zertifikat_354_73.py`. Insbesondere ist $s=\dim W$, $v=n-s\ge0$, $\ell=\dim M_Y=g+d+q-u$. Das Zeichen $S$ in dieser Notiz meint ausschließlich den skalaren Steigungsrest, nicht den gleichnamigen Raum im bewegten Rahmen.

Quelle: [`SlopePairSpacePlus.lean`, Z. 353–391](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/erkundung/steigung-150-31/lean/paket-354-73/SlopePairSpacePlus.lean#L353-L391), [`zertifikat_354_73.py`](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/erkundung/steigung-150-31/lean/paket-354-73/zertifikat_354_73.py) und [`bericht-354-73.md`](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/erkundung/steigung-150-31/lean/paket-354-73/bericht-354-73.md). Es wird die tatsächliche Lean-Form mit $\ell$ benutzt, nicht die Prosaform mit $\ell_0$ und $d_\Omega$.

Definiere die nichtnegativen Reste $t_i=$ rechte Seite minus linke Seite der 14 Ungleichungen des Zertifikats in dessen Reihenfolge. Die Gewichte $w_i$ sind bereits durch 5 geteilt. Die letzte Spalte $b_i$ ist der Koeffizient des Rests in der unten stehenden δ-Identität.

| $i$ | Zeile | $t_i$ | $w_i$ | $b_i$ |
|---:|---|---|---:|---:|
|1|`rank_EE_le`|$2R-T$|1|1/2|
|2|`bE_add_rE_le_eps_add_sig`|$\epsilon+\sigma-B-R$|4|−21/4|
|3|`nu_add_sigma_le`|$g+2d-\nu-\sigma$|4|−21/4|
|4|`qOm_le`|$g+d-q$|10|−51/4|
|5|`uS_add_nu_le`|$d+q-u_S-\nu$|5|−5|
|6|`dS_le`|$u+d+q-D_S$|2|−4|
|7|`rE_le_aS`|$A-R$|1|−5/2|
|8|`qY_le_ell`|$\ell-q_Y$|2|−4|
|9|`quadratic_target_bound`|$n+5v-L$|1|−3/2|
|10|LPQ|$L+q_Y+3T+\delta-6(n-B)$|1|−3/2|
|11|RET-v|$N+4v+q_Y+4R-2T+2\nu-\delta$|1|−5/2|
|12|N0+|$3D_S+3\nu-2s-B-R-2A$|1|−5/4|
|13|`eps_le_nu_add_uS`|$\nu+u_S-\epsilon$|4|−21/4|
|14|`dS_le_u_add_uS_add_ell`|$u+u_S+\ell-D_S$|1|1/4|

Die vier Gleichungen im Zertifikat sind

$$x=v+g+2d+2e+h,\qquad 5s=3m-8x+10g+15d+15e+5h,$$
$$v=n-s,\qquad \ell=g+d+q-u.$$

Einsetzen in die vorhandene gewichtete Summe gibt exakt

$$\boxed{S=28e+11h+A+\sum_{i=1}^{14} w_i t_i.}\tag{1}$$

Denn die unnormierte Summe der Ungleichungsreste ist $73x-18m-140e-55h-5A$, und $73x-18m=5S$. Alle Summanden in (1) sind nichtnegativ. Insbesondere $R+t_1\le A+t_1\le S$.

### 2. Die δ-Rechnung

Mit den obigen vier Gleichungen und den Definitionen der Reste (also ausschließlich Gleichungsumformung, kein LP) erhält man

$$\boxed{\delta=\frac9{73}m+\frac{23v+15\nu}{4}+\frac{375}{292}S-36e-\frac{57}{4}h+\sum_i b_i t_i.}\tag{2}$$

Zur Reproduzierbarkeit: Man löst die vier Gleichungen zusammen mit $73x=18m+5S$ und den 14 Restdefinitionen nach $x,g,d,n,s,B,T,\epsilon,\sigma,\delta,u,q,u_S,\ell,D_S,q_Y,L,R,A$ auf; frei bleiben $m,S,v,\nu,e,h$ und die $t_i$. Die letzte Spalte der Tabelle gibt die δ-Komponente dieser exakten linearen Substitution wieder. Die Identität wurde mit rationaler symbolischer Rechnung geprüft. Es wurde keine Optimierung durchgeführt.

Für jeden Rest gilt $b_i\ge -(5/2)w_i$; außerdem $36\le(5/2)28$ und $57/4\le(5/2)11$. Somit folgt aus (1) und (2), selbst ohne einen Abzug über $A$,

$$\delta\ge \frac9{73}m+\frac{23v+15\nu}{4}+\left(\frac{375}{292}-\frac52\right)S
=\boxed{\frac9{73}m+\frac{23v+15\nu}{4}-\frac{355}{292}S}.\tag{3}$$

Die im Auftrag genannte Rechnung stimmt.

### 3. RET ohne $2\nu$ und Übergang zu $D_0$

Quelle: [`SlopeSixtyThreeFinal.lean`, Z. 43–106, 117–173, 177–227, 231–246](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/lean/YangBounds/SlopeSixtyThreeFinal.lean#L43-L246).

`finrank_HE_add_bE_n` und `finrank_E0V_add_aStar` geben $N=n-B$ und $N_0=N-a_*$. Die Paarabbildung $E\to V^2$, $f\mapsto(u_1f,u_2f)$, hat Bilddimension $a_*$, also $a_*\le P$. Die gute Richtung liefert $r_i\le R$.

`ret20` schneidet nacheinander die drei Komponenten von $\mathcal D'$ mit den Kernen der Paarabbildung. Die Kosten sind höchstens $a_*,a_*-r_1,a_*-r_2$: die beiden letzten Komponenten besitzen bereits je eine Nullbedingung. Es folgt

$$\delta+P\le k_0+3a_*.$$

`ret21` benutzt auf $A_{12}$ die Abbildung $(x,y)\mapsto x+ty$. Deren Kern injiziert mittels $(x,y)\mapsto y$ in $I_1\cap I_2$, da $t\ne0$. Deshalb

$$a_*+T\le R+P.$$

`ret0_v` gibt $k_0\le N_0+4v+q_Y$. Zusammen:

$$\begin{aligned}
\delta&\le k_0+3a_*-P\\
&\le N+4v+q_Y+2a_*-P\\
&\le N+4v+q_Y+2R+P-2T\\
&\le N+4v+q_Y+4R-2T.
\end{aligned}\tag{4}$$

Das ist exakt `ret_v` **ohne** $+2\nu$. Die einzige Benutzung von $\nu$ in dessen Schluss ist die Nichtnegativität in Z. 245; die Zeile wird nur zum Anschluss an das alte Zertifikat in dieser schwächeren Form geführt. Folglich $t_{11}\ge2\nu$, und (1) liefert

$$\boxed{2\nu\le S}.\tag{5}$$

Für die untere Abschätzung des gemeinsamen Kerns kann man `ret21` nochmals direkt auswerten:

$$a_*\le R+P-T\le3R-T=R+t_1.$$

Da $P\ge a_*$, gilt

$$\delta-k_0\le3a_*-P\le2a_*\le2(R+t_1)\le2S.$$

Damit (3):

$$\boxed{k_0\ge\frac9{73}m+\frac{23v+15\nu}{4}-\frac{939}{292}S.}\tag{6}$$

Die Konstante ist $939/292=3.21575\ldots$. Insbesondere erzwingt $S=o(m)$ einen gemeinsamen Kern von Dimension mindestens $(9/73-o(1))m$; der zusätzliche nichtnegative Beitrag in $v$ darf nicht unterschlagen werden, wenn man schärfer argumentiert. Aus (1) und (4) folgt hingegen nicht $v=O(S)$.

### 4. Die konkrete Hasse-/Brent-Kette hinter `ret0_v`

Lesestellen (alle zum festgehaltenen Commit):

- [`SlopeSixtyThreeCharTwo.lean`, Z. 41–132](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/lean/YangBounds/SlopeSixtyThreeCharTwo.lean#L41-L132): `jDiag`, `DEprime`, `brentU_jDiag_eq_zero`.
- [`SlopeConstantInputs.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/lean/YangBounds/SlopeConstantInputs.lean): Z. 258–298 (`LiftSys`, `E0`, `E0V`), 440–545 (`mem_E0V_iff`, Hasse-Stabilität), 610–614 (`D0`), 702–835 (Y- und Ω-Gleichungen, `sharp_mem_D0`), 854–929 (`Q0V`, `w_formula`), 968 ff. (`nabla_w`).
- [`SlopeHasse.lean`, Z. 337–372](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/lean/YangBounds/SlopeHasse.lean#L337-L372): `second_hasse_relation`.
- [`SlopeQuotientKappa.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/lean/YangBounds/SlopeQuotientKappa.lean): Z. 45–89 (`kappaJ`, `kj`), 145–227 (Hasse-Relation und Quotienteninjektion), 244–312 (`alphaE`, `ret12`, `H2_of_moves`).
- [`SlopeQuadraticReturn.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/1d1f6e750b02c7be2d538f4b3985073f5f3edf74/lean/YangBounds/SlopeQuadraticReturn.lean): Z. 175–288 (`ret15`–`ret17`), 293–436 (Rückkehr, `w_ret`, `ret18`), 440–462 (`ret19`, `ret0`, `ret0_v`).

**Gemeinsamer Kern.** $H=f_0(\mathcal N)$, $E=\ker(\psi|_H)$, $E_0=E\cap\ker u_1\cap\ker u_2$ (in $H$, bzw. `E0V` als Bild in $V=F^r$). $\mathcal D'$ besteht aus den diagonalen Relationen in $E^3$ mit $u_1 f_1=u_2 f_2=0$ und $u_B(j(f))=0$, wobei $j(f)=(f_0,a_1 f_1,a_2 f_2)\in J^3_0$. `D0` ist genau $\mathcal D'\cap E_0^3$. Insbesondere $f_0+a_1^2f_1+a_2^2f_2=0$. Der zusätzliche erste Brent-Fehler ist auf Ω wegen `triangle_coupling` und der verschwindenden diagonalen Ableitung in Charakteristik 2 bereits null, sobald die Y-Bedingung erfüllt ist (`brentU_jDiag_eq_zero`).

**Hasse-Struktur.** Die Eingaben $f_i=q_z\xi_i$ erfüllen für $E_0$ ein konstantes Liftsystem. Auf Ω hat die Diagonalgleichung die Form $\sum_i(A_i+zB_i)^2\phi_\Omega(\xi_i)=0$; auf Y sind die beiden Gleichungen mit $p$ und $q_{\rm raw}$ konstant. Die erste Hasse-Ableitung tötet die Quadrate als Faktoren. Daher bleibt $f^\sharp=(q_z\xi_i^{[1]})_i$ in $D_0$. Auf dem Kern des ersten Brent-Fehlers liefert `second_hasse_relation` den zweiten Fehler ohne Division durch 2: $w_B(j)=\sum_i a_i q_z\zeta_i^{[2]}-u_B(j')$. In `w_formula` ist $j'=j(f^\sharp)$; sein erster Fehler verschwindet. Die Lifts für $a_i f_i$ kommutieren in Eingabekoordinaten mit Hasse-Ableitungen. Also gilt für $w=w_B\circ j$ auf $D_0$:

$$w(f)=\sum_{i=0}^2 a_i^2q_z\xi_i^{[2]},\qquad w(f)^{[1]}+b_0w(f)=w(f^\sharp).$$

Hier ist $a_0=1$. $w$ selbst ist F-linear (`wD0`), auch wenn die Hasse-Darstellung Ableitungen enthält. Setze $\mathcal M=w(D_0)$, $\mathcal Q_0=E_0+a_1^2E_0+a_2^2E_0$, $r_w=\dim\mathcal M$, $r_H=\dim(\mathcal M\cap H)$ und $\alpha=N_0-\dim(E_0\cap W)\le v$.

**Wo die Hasse-/Brent-Struktur bereits bezahlt ist.** $\mathcal M\subset\mathcal Q_0$ folgt aus `w_formula`. Für $h\in\mathcal M\cap H\subset J$ ist die Quotientenabbildung

$$h\longmapsto[\kappa(h)]\in V/J,\qquad \kappa(h)=\pi(h)-b_0h,$$

injektiv (`kj`, aus $c_i h-a_i\kappa(h)\in K'$ und der Brent/Θ-Separation). Die Hasse-Relation zeigt $[\kappa(w(f))]=[w(f^\sharp)]$, wenn $w(f)\in J$. Das Bild der Injektion liegt daher in $[\mathcal M]\subset[\mathcal Q_0]$. Für $f\in E_0\cap W$ gilt $a_i^2 f\in J$, also $\dim[\mathcal Q_0]\le2\alpha$. Somit $r_H\le2\alpha$ (`H2_of_moves`).

**Rückkehrrechnung.** Für den festen Index $i=1$ definiert der Beweis

$$F_i=\{f\in E_0\cap W:a_if\in W\},\qquad M_i=\{f\in F_i:a_i^2f\in E_0\},$$

$$M_i^0=\{f\in M_i:u_B(j(\mathfrak F_i(f)))|_Y=0\},\qquad \mathfrak F_1(f)=(a_1^2f,f,0).$$

Die Diagonalabbildung $E_0^3\to\mathcal Q_0$ mit $D_0$ im Kern gibt $\dim\mathcal Q_0+k_0\le3N_0$ (`ret15`). Weil $\mathcal M\subset\mathcal Q_0$ und $E_0\subset\mathcal Q_0\cap H$, ergibt `ret16` die Schranke $\dim(\mathcal Q_0\cap H)+r_w\le\dim\mathcal Q_0+r_H$. Der Schnitt $a_i f\in W$ kostet höchstens $v$; der Schnitt $a_i^2 f\in E_0$ höchstens $\dim(\mathcal Q_0\cap H)-N_0$. Zusammen (`ret17`):

$$k_0-N_0-\alpha-v+r_w-r_H\le\dim M_1.$$

Die Y-Restriktion kostet höchstens $q_Y$ (`Mret0_cost`). Auf $M_1^0$ liegt $\mathfrak F_1(f)$ tatsächlich in $D_0$ und `w_ret` liefert

$$w(\mathfrak F_1(f))=c_1^2 f,$$

punktweise auf Ω; beide Seiten verschwinden auf Y. Die Multiplikation mit $c_1^2$ ist auf $H$ injektiv, da $c_1^2f=0\Rightarrow c_1f=0$ und die Θ-Separation gilt. Also $\dim M_1^0\le r_w$ (`ret18`). Der Term $r_w$ kürzt sich und ergibt

$$k_0\le N_0+\alpha+v+q_Y+r_H\le N_0+3\alpha+v+q_Y\le N_0+4v+q_Y.$$

Dies ist genau die Kette `ret19` → `ret0` → `ret0_v`. Insbesondere liefert die Hasse-Quotienteninjektion alleine nur den bereits enthaltenen oberen Fehler $2\alpha$; ihn als negativen linearen Term zu zählen wäre falsch.

## Bedingt

### 5. Einziger geprüfter Hebel: gemeinsames Bild zweier Koordinatenrückkehren

Der Rückkehrbeweis benutzt in `ret18` nur $i=1$, obwohl der Kern selbst beide Richtungen umfasst. Der geometrische Test ist deshalb **nicht** ein zweiter LP-Durchgang, sondern die zusätzliche Bilddimension der zweiten Rückkehr im selben Raum $\mathcal M$.

Definiere $F_2,M_2,M_2^0$ mit $a_2$ statt $a_1$ und $\mathfrak F_2(f)=(a_2^2 f,0,f)$. Es gelten die beiden Rückkehrabbildungen

$$U_i=c_i^2M_i^0\subset\mathcal M,\qquad \dim U_i=\dim M_i^0\quad (i=1,2).\tag{7}$$

Für $i=2$ ist dies die mathematisch symmetrische Fassung von `ret_mem_D0` und `w_ret`, nicht ein bereits neu formalisiertes Lemma: $j(\mathfrak F_2(f))=(a_2^2 f,0,a_2 f)$ liegt in $J^3_0$, weil die Diagonalsumme $2a_2^2f=0$ ist. Die drei Komponenten sind in $E_0$, also verschwinden die beiden Richtungsfehler; der Y-Schnitt definiert gerade $M_2^0$, und `brentU_jDiag_eq_zero` erledigt Ω. Aus `w_omega` folgt $b_0^2a_2^2 f+b_2^2 f=(b_2-a_2 b_0)^2 f=c_2^2 f$, aus `w_Y` das Verschwinden auf Y. Injektivität folgt aus derselben Θ-Separation für $c_2$ wie für $c_1$. Hier wird kein neuer geometrischer Träger eingeführt.

Die konkrete F-lineare Abbildung für den möglichen Abzug ist

$$\Gamma:M_2^0\longrightarrow\mathcal M/U_1,\qquad f\longmapsto[c_2^2 f].$$

Setze $G=\operatorname{rank}\Gamma=\dim(U_1+U_2)-\dim U_1\ge0$. Aus (7) folgt exakt $\dim M_1^0+G\le r_w$. Einsetzen in denselben Beweis von `ret19` liefert den echten zusätzlichen Abzug

$$\boxed{k_0\le N_0+\alpha+v+q_Y+r_H-G\le N_0+4v+q_Y-G.}\tag{8}$$

Diese Folgerung ist hergeleitet; **nur** eine skalierende Untergrenze für $G$ bleibt bedingt/offen. Es ist wichtig, nicht $\dim M_2^0$ ungeprüft als Zusatzrang zu addieren.

Die direkte quantitative Beziehung zur vorhandenen Randbilanz lautet, mit genau denselben Schritten wie in (4),

$$\delta\le N+4v+q_Y+4R-2T-G.$$

Deshalb $t_{11}\ge2\nu+G$, also

$$\boxed{G+2\nu\le S.}\tag{9}$$

Eine robust positive Ranguntergrenze für $\Gamma$ würde die bisherige Randlage tatsächlich ausschließen, nicht nur den Fall $S=0$. Es genügte für eine Steigungsverbesserung bereits $G\ge\eta' m-C'S$ mit festen $\eta'>0,C'\ge0$: dann wäre bedingt $r\ge(354/73+\eta'/[73(1+C')])m$.

### 6. Was derselbe Hebel für die ausdrücklich gewünschte D0-Schranke leisten müsste

Aus der Definition von $t_{11}$ und $t_1$ folgt $N+4v+q_Y=\delta-2t_1-2\nu+t_{11}$. Einsetzen der exakten Identität (2) zeigt, dass in der Restspalte nur $b_{14}=1/4$ positiv bleibt (der Koeffizient von $t_1$ wird −3/2 und der von $t_{11}$ −3/2). Mit (1), (5) und $N_0\le N$ liefert (8)

$$\begin{aligned}
k_0&\le \frac9{73}m+\frac{23}4 v+\frac74\nu+\left(\frac{375}{292}+\frac14\right)S-G\\
&\le \boxed{\frac9{73}m+\frac{23}4 v+\frac{1407}{584}S-G}.\tag{10}
\end{aligned}$$

Insbesondere wäre für die im Auftrag geforderte Form die folgende stärkere Rangabschätzung hinreichend:

$$G\ge \frac{23}4 v+\eta m-C_0 S\quad(\eta>0,\ C_0\ge0\text{ fest}).\tag{11, offen}$$

Dann folgte aus (10) $k_0\le(9/73-\eta)m+(C_0+1407/584)S$. Ohne den positiven $v$-Term zu kontrollieren, darf man von (8) nicht unmittelbar auf diese absolute D0-Obergrenze schließen.

Allgemein hätte jede bewiesene Schranke der verlangten Form $k_0\le(9/73-\eta)m+CS$ zusammen mit (6) zur Folge

$$\eta m+\frac{23v+15\nu}{4}\le (C+939/292)S,$$

also (für $C\ge0$) die bedingte Steigung

$$\boxed{r\ge\left(\frac{354}{73}+\frac{\eta}{73(C+939/292)}\right)m.}$$

Das ist keine behauptete neue Untergrenze, sondern die algebraische Wirkung der offenen Dimensionsaussage. Weder $\eta$ noch $C$ wurden aus der Geometrie gewonnen.

## Offen

### 7. Erste konkret unbewiesene Dimensionsaussage; Abbruch

Der Versuch, die beiden Rückkehrbilder über die vorhandene Θ-Separation zu trennen, scheitert an der **Quadratstufe**. Brent liefert die Injektivität von $(f,g)\mapsto c_1 f+c_2 g$ auf $H\times H$ und damit die Injektivität der einzelnen Quadrat-Multiplikationen. Daraus folgt jedoch nicht die nötige quantitative Aussage über

$$\ker\Gamma=\{f\in M_2^0:c_2^2 f\in c_1^2M_1^0\}.$$

Ein skalierender Abzug (auch nur in der schwächeren, für eine Steigungsverbesserung schon ausreichenden Form) erforderte

$$\boxed{\dim M_2^0-\dim\{f\in M_2^0:\exists g\in M_1^0,\ c_2^2 f=c_1^2g\}\ \ge\ \eta' m-C'S.}\tag{O}$$

Das ist die erste unbewiesene Dimensionsaussage dieses einen Hebels. Für die absolute obere Schranke auf $D_0$ via (10) wäre die stärkere Version (11) ausreichend. Die tatsächlich im Repo benutzte Hasse-Relation ist mit einer großen Überlappung der Quadratbilder vereinbar, soweit die vorhandenen Rangargumente reichen: die Injektion `T` kontrolliert $\mathcal M\cap H$ durch $[\mathcal M]$ modulo $J$, nicht $U_2$ modulo $U_1$. Auch $w(\mathfrak F_2(f)-\mathfrak F_1(g))=0$ ist bei einer Überlappung nur die Aussage, dass dieses Tripel im Kern von $w$ liegt; daraus folgt bisher weder $f=g=0$ noch eine globale Schranke für solche Tripel. Eine Hasse-Ableitung der Gleichheit allein gibt keine lineare Unabhängigkeit der ursprünglichen, unquadrierten Bilder.

**Algebraische Kontrollrechnung der Schlusslücke (kein Gegenbeispiel zur Matrixmultiplikation).** Für jedes $b\ge1$ wähle in einem hinreichend großen Körper der Charakteristik 2 (oder $F_2(z)$) $2b$ verschiedene von null verschiedene Skalare $\lambda_j$. Setze $c_1=1$, $c_2=(\lambda_j)_j$ und $H=\operatorname{span}\{(\lambda_j^{2d})_j:0\le d<b\}$. Die Vektoren mit Exponenten $0,1,\dots,2b-1$ bilden eine Vandermonde-Basis. Daher $H\cap c_2H=0$ und $(f,g)\mapsto c_1f+c_2g$ ist injektiv auf $H^2$. Dagegen enthält $H\cap c_2^2H$ alle $b-1$ unabhängigen Vektoren mit Exponenten $2,4,\dots,2b-2$. Der Zusatzrang von $c_2^2H$ modulo $H$ beträgt höchstens eins (für $b\ge2$ genau eins, da die $b+1$ geraden Potenzen auf mindestens $b+1$ verschiedenen $\lambda_j^2$ unabhängig sind). Die unquadrierte Trennung alleine impliziert also selbst bei großen Räumen keinen proportionalen Zusatzrang auf der Quadratstufe. Dieses Beispiel reproduziert nicht das vollständige Liftsystem, nicht die Brent-Ausgaben eines Algorithmus und nicht die konkrete Definition der $M_i^0$. Es zeigt lediglich, weshalb der direkte Schluss aus der bekannten Separation nicht gültig ist. Einen Nachweis, dass die tatsächlichen $M_i^0$ diese Überlappung robust verhindern, habe ich nicht.

**Abbruch gemäß Auftrag.** Die geprüfte Reduktion (3)–(6) und die Rückkehrabbildung (7)–(9) stehen. Eine skalierende Untergrenze (O) für ihren Quotientenrang oder die stärkere (11) ist nicht hergeleitet. Es wird keine andere geometrische Route, keine weitere LP-Runde, kein Lean und keine Einzelwert-Parität verfolgt.
