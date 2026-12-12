Außerhalb der Stufen, ungeprüft, kein Status.

# Zwei Kerne im Paarraum und die Steigung 228/47

**Ungeprüfte Herleitung in Prosa.** Für jedes bilineare Verfahren der Länge $r$ für $\langle3,2,m\rangle$ über einem Körper der Charakteristik zwei erhalte ich

$$
\boxed{47r\ge228m},\qquad
\frac{228}{47}=\frac{354}{73}+\frac{6}{3431}
              =\frac{1722}{355}+\frac{6}{16685}.
$$

Die neue Strukturbedingung im bewegten Rahmen ist

$$
\boxed{2s+B+R+2A\le 2D_S+u_S+\epsilon+3\nu.}\tag{1}
$$

Gegenüber N0+ ersetzt sie ein $D_S$ durch $u_S+\epsilon$. Der Gewinn am alten Rand beträgt $6m/73+v/2$, sobald die für Verfahren verfügbare schärfere RET-Zeile eingesetzt ist. Die Zeile enthält kein $\delta$. Der Beweis zählt zwei Unterräume im Kern **einer** Summenabbildung. Der erste kommt von der gemischten Koszul-Syzygie, der zweite vom zweiten Brent-Fehler auf einem gemeinsamen Kern.

## 1. Lesestand und Abhängigkeiten

Die ursprüngliche Untersuchung begann nach #998. Der Draft basiert auf [main nach #1001](https://github.com/Justus42/matmul-rank-n2m/commit/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde). Die neue Herleitung ist weder unabhängig gegengelesen noch in Lean formalisiert. Keine Rangesuche und kein Lean-Bau. Das [Zertifikat](zertifikat_228_47.py) prüft die Rechnung ab den angegebenen Zeilen. Das [Lemma zur Unabhängigkeit](#lemma-kernbeitraege) ist separat zu prüfen.

| Quelle | Gelesener Stand und Umfang |
|---|---|
| [main nach #998](https://github.com/Justus42/matmul-rank-n2m/tree/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d) | `5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d`, beim ersten Abruf Spitze von main. Fable, Sätze A–C und §§2, 4–5, Randnotiz, Paarraum und unten genannte Lean-Quellen. Der zugehörige PR-Head war `4d732929309dea0b42344cd699f2757e897685a3`. |
| [#999](https://github.com/Justus42/matmul-rank-n2m/pull/999) | Gelesener Head `d2cd83b8ac1c001222e6b1654512b5bcefd873e8`, C1 einschließlich Gegenpunkt zu $\nu=0$. |
| [#1000](https://github.com/Justus42/matmul-rank-n2m/pull/1000) | Gelesener Head `6e90865b3c4525c728d748e1623d0dfd8cd6020a`, insbesondere `wD0_eq_c`, `finrank_Mw_le_six_v`, `weighted_Z1722` und Geltungsbereich der Endaussage. |
| [#995](https://github.com/Justus42/matmul-rank-n2m/pull/995), [#997](https://github.com/Justus42/matmul-rank-n2m/pull/997) | Nur Kontrollangaben der PRs und Diff-Auszüge, Heads `ae7f0666da85eca706d033cba2167cc1efe48698` und `3e83a7838d48904cfdc6aa0a53b501ca7e46822c`. |

### Was aus den drei PRs eingeht

* [#999](https://github.com/Justus42/matmul-rank-n2m/pull/999), Merge `6e0b69d259eb0266a83d850d68ea33b803242303`. Die C1-Korrektur ist für §§3 und 6 relevant. Die 14 alten Ungleichungen lassen bei $S=0$ auch $\nu>0$ zu. §5.2 begründet die zusätzlich verwendete Form von RET direkt aus den älteren Sätzen.
* [#1000](https://github.com/Justus42/matmul-rank-n2m/pull/1000), Merge `9d257103837bef8c7167b971ce3464c9f6a88f3c`. §3 verwendet L1 und L2 für die Ecke. L3 liefert den Vergleichswert außerhalb der Charakteristik zwei. Die Herleitung in §§4–5 benötigt weder L3 noch die Eckenaussage. Das Rechenskript verwendet wie das Skript aus #1000 die Zeilendefinitionen des Pakets 354-73.
* [#1001](https://github.com/Justus42/matmul-rank-n2m/pull/1001), Head `9f8a7641eb39f5f219a06ed4125223c01667b2ae`, Merge `0bd8d8ae499808c22db4b4e80fefa9f0647d7fde`. LOG-Teil 420 und die Übergabe dokumentieren den damaligen Stand einschließlich der Sichtung von #1000. Das ist die redaktionelle Basis. Die Gegenlesung des Verklebungssatzes in #1001 geht in keinen Beweisschritt ein.

Die zwei maßgeblichen Prosaquellen sind [Fables Notiz](https://github.com/Justus42/matmul-rank-n2m/blob/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d/erkundung/steigung-150-31/claude/fable-354-73-hebel.md) und [die Randreduktion](https://github.com/Justus42/matmul-rank-n2m/blob/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d/erkundung/steigung-150-31/chatgpt-354-73-d0-rand.md). Die Lean-Namen beziehen sich auf [lean/YangBounds](https://github.com/Justus42/matmul-rank-n2m/tree/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d/lean/YangBounds) und [SlopePairSpacePlus.lean im Paket 354-73](https://github.com/Justus42/matmul-rank-n2m/blob/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d/erkundung/steigung-150-31/lean/paket-354-73/SlopePairSpacePlus.lean).

## 2. Rahmen eines echten Verfahrens

Wie in `slope_354_73_algorithm_length` darf man den Körper transzendent erweitern, Summanden mit verschwindendem linken Faktor entfernen, skalieren und zum bewegten Rahmen $F=k(z)$ übergehen. Bis zum Schluss bezeichnet $r$ die so erhaltene Länge. Alle Produkte im Raum $V=F^r$ sind punktweise. Es gelten

$$
D=A_0+zB_0,\quad a_i=(A_i+zB_i)/D,\quad b_i=B_i/D,\quad
a_0=1,\quad c_i=b_i+a_ib_0\quad(i=1,2).
$$

Auf $\Omega$ ist $(c_1,c_2)\ne(0,0)$, auf $Y$ sind beide null. Sei $Q=q_{\rm raw}-zp$, $J=\operatorname{im}Q$, $\pi(Q\xi)=p\xi$, $\Gamma$ die Ausgabe und $K'=\ker\Gamma$. Die Brent-Gleichungen lauten

$$
\Gamma(a_iQ\xi)=\Gamma(b_ip\xi)=0,\qquad
\Gamma(b_iQ\xi)=\Gamma(a_ip\xi)=e_i\otimes\xi .
$$

Insbesondere ist $Q$ injektiv. Schreibe

$$
\mathscr S=J+a_1J+a_2J\subset K',\quad
H=\{h\in J:a_1h,a_2h\in J\},\quad
W=\{h\in H:a_1h,a_2h\in H\}.
$$

Es seien $n=\dim H$, $s=\dim W$, $v=n-s$. Für $j=(j_i)\in J^3$ mit $\sum a_i j_i=0$ setze

$$
\Theta(j)=\sum b_i j_i,\qquad
u_B(j)=\sum a_i\pi(j_i)+\Theta(j),\qquad
w_B(j)=\sum b_i\pi(j_i).
$$

$\Gamma\Theta(j)$ hat die drei Eingaben $Q^{-1}j_i$ als Zeilen. Insbesondere

$$
c_1h_1+c_2h_2\in K',\quad h_i\in H
\quad\Longrightarrow\quad h_1=h_2=0 .\tag{2}
$$

Man nimmt $j=(a_1h_1+a_2h_2,h_1,h_2)$. Dies ist `c_comb_Kprime`. Insbesondere ist $H\to F^\Omega$ injektiv. Auch $c_i^2h=0$ impliziert $c_i h=0$ und damit $h=0$ auf ganz $\{1,\ldots,r\}$.

Für eine Richtung $\rho=(\rho_1,\rho_2)$ schreibe $a_\rho=\rho_1a_1+\rho_2a_2$, analog für $b,c$. Auf $H_\rho=\{h\in J:a_\rho h\in J\}$ setze

$$
u_\rho(h)=\pi(a_\rho h)+a_\rho\pi(h)+c_\rho h,\qquad
w_\rho(h)=b_0\pi(a_\rho h)+b_\rho\pi(h).
$$

Sie sind die Fehler der Syzygie $(a_\rho h,\rho_1h,\rho_2h)$. Indizes 1 und 2 stehen für die Koordinatenrichtungen. Mit Nullfortsetzung von $\Omega$ sei $\psi(h)=(\pi(h)+b_0h)|_\Omega$ auf $H$, $B=\operatorname{rk}\psi$, $E=\ker\psi$, $N=n-B$ und $E_0=E\cap\ker u_1\cap\ker u_2$.

Wähle $\lambda=(1,t)$ mit $t\ne0$ wie in `exists_good_direction'`. Dann ist $c_\lambda$ auf $\Omega$ nirgends null. Setze

$$
\epsilon=\operatorname{rk}(u_\lambda|_{H_\lambda}),\quad
\nu=\operatorname{rk}(h\in H_\lambda\mapsto u_\lambda(h)|_Y),\quad
R=\operatorname{rk}(u_\lambda|_E).
$$

Die gute Richtung garantiert insbesondere $\operatorname{rk}(h\in H\mapsto u_2(h)|_Y)\le\nu$ und $r_i=\dim u_i(E)\le R$. Im Folgenden wird zwischen $H$ und $H_\lambda$ unterschieden.

## 3. Erster Angriff auf den konstanten Kern

### 3.1 Was an der Ecke tatsächlich folgt

In `SlopeSixtyThreeCharTwo.lean` und `SlopeConstantInputs.lean` ist $\mathcal D_0$ der Raum der $f\in E_0^3$ mit $\sum a_i^2 f_i=0$ und $u_B(j(f))=0$, wobei $j(f)=(f_0,a_1f_1,a_2f_2)$. Dabei entsteht $\mathcal D'$ aus denselben Bedingungen mit $f\in E^3$ und $u_1(f_1)=u_2(f_2)=0$ anstelle von $f\in E_0^3$. Hier ist $w=w_B\circ j$ und $\kappa_w=\dim\ker w$. Die Richtungsfehler $w_\rho$ aus §2 haben eine andere Domäne.

Die Bezeichnung „konstant“ betrifft die Eingaben. Nach `LiftSys` und `mem_E0V_iff` besitzt $Q\xi\in E_0$ Lifts $\eta_i$ mit $\eta_0=\xi$ und auf $\Omega$

$$
p\eta_i=B_i\phi(\xi),\qquad q_{\rm raw}\eta_i=A_i\phi(\xi),\qquad Q\xi=D\phi(\xi).
$$

$\phi$ wählt stellenweise $p/B_0$ oder bei $B_0=0$ die andere Darstellung $q_{\rm raw}/A_0$. Auf $Y$ skalieren beide Rohwerte mit den konstanten $a_i|_Y$. Für $f_i=Q\xi_i$ liefern `D0_omega_eq` und `D_mul_w_omega` auf dem Kern die zwei konstanten Gleichungen $\sum A_i^2\phi(\xi_i)=\sum B_i^2\phi(\xi_i)=0$. Auf $Y$ kommen $\sum a_i^2 p\xi_i=\sum a_i^2 q_{\rm raw}\xi_i=0$ hinzu (`D0_Y_eqs`). Umgekehrt geben diese Gleichungen die Diagonalrelation und den verschwindenden ersten Fehler auf $Y$, damit überall nach `brentU_jDiag_eq_zero`, sowie $w=0$ nach `D_mul_w_omega` und `w_Y`. Das System samt Lifts ist über $k$ definiert. Sein Lösungsraum und seine Projektion entstehen durch Skalarerweiterung.

Für den skalaren Rest $S=73r-354m$ liefert die alte Zertifikatsrechnung bei $S=0$ zunächst zwei Parameter $v,\nu$ (#999). Für Verfahren folgt zusätzlich $2\nu\le S$ aus der in §5 begründeten RET-Form. An der Ecke $S=v=0$ sind daher $R=0$, $E_0=E$, $N=\delta=9m/73$, $\mathcal D_0=\mathcal D'$ und $\dim w(\mathcal D_0)\le6v=0$ (#1000). Also $\kappa_w=N$.

Nach `wD0_eq_c` aus #1000 gilt auf allen Stellen

$$
c_1^2f_1=c_2^2f_2\qquad(f\in\ker w).
$$

Auf $\Omega$ heißt das $f=\tau((a_1c_2+a_2c_1)^2,c_2^2,c_1^2)$. Die Projektionen auf $f_2$ und $f_1$ sind **jeweils injektiv** nach (2) und der Diagonalrelation. Bei $\kappa_w=N$ sind also beide surjektiv auf $E$.

Sei $I\subseteq\Omega$ der vereinigte Träger von $E|_\Omega$. Bei $c_1=0$ auf $\Omega$ verschwindet jedes $f_2$, also nach Surjektivität ganz $E$ an dieser Stelle. Analog für $c_2=0$. Auf $I$ ist daher
$$
p_*=\frac{c_2}{c_1}=\frac{A_0 B_2+A_2 B_0}{A_0 B_1+A_1 B_0}
$$
definiert. $E|_I$ ist unter $p_*^2$ stabil. Die endlich vielen verschiedenen Werte von $p_*$ bleiben beim Quadrieren verschieden. Lagrange-Interpolation in $p_*^2$ gibt die Projektionen auf alle Niveaumengen. Diese Zerlegung gilt für die **Einschränkung**. Über die Werte der gehobenen Stücke auf $Y$ wird keine Trägeraussage gebraucht.

Für $m>0$ ist $N>0$. Hebe ein nichtverschwindendes Stück zum Wert $\beta$ zu $h\in E$. Dann $(c_2+\beta c_1)h=0$ überall, auch auf $Y$. Nach (2) angewandt auf $(\beta h,h)$ ist das unmöglich. In Ausgabekoordinaten müsste die dritte Zeile zugleich $Q^{-1}h$ und null sein. Bereits ein Stück verletzt die Ausgabegleichungen.

### 3.2 Grenze der Interpolation, nur ein algebraisches Modell

Bei fast voller Projektion ist selbst ohne Nennernullstellen die Multiplikation mit $p_*^2$ nur auf einem Teilraum als Abbildung zurück nach $E|_I$ gesichert. Für die Interpolation können unbeschränkt viele Iterationen nötig sein. Sogar beide quadratischen Quotienten können fast ohne Verlust wirken.

Wähle über einem unendlichen Körper der Charakteristik zwei ein Gitter in den Variablen $X,T,C$ mit je $2b+1$ paarweise verschiedenen Werten aus $k^\times$, $b\ge2$. Setze $a_1=zC$, $a_2=T+zCX$, $b_0=0$, $b_1=C$, $b_2=CX$. Dann sind $c_1=C$, $c_2=CX$ und $a_1c_2+a_2c_1=CT$. Auf dem Auswertungsraum
$$
E_{\rm mod}=H_{\rm mod}=\langle X^{2i}T^{2j}:0\le i,j<b\rangle
$$
ist die Paarabbildung $(h,g)\mapsto C(h+Xg)$ injektiv, sogar modulo $H_{\rm mod}$, nach Unabhängigkeit der Monome auf dem Gitter. Für $0\le i,j<b-1$ liefern $f=X^{2i}T^{2j}$ die Tripel $(T^2f,X^2f,f)$ mit beiden Quadratgleichungen. So hat jede Projektion mindestens $(b-1)^2$ von $b^2$ Dimensionen. Das Modell prüft nur die beiden Quadratgleichungen und die angegebene Separation. Es enthält keine vollständige Brent-Ausgabe und kein Liftsystem. Es widerlegt (K) für Verfahren nicht.

Damit endet der direkte Kernansatz. Für eine proportionale Aussage wechsle ich zum Paarraum.

## 4. Neue Kopplung für echte Verfahren

### 4.1 Eingänge aus den vollständigen Identitäten

Seien $V_\Omega$ die auf $\Omega$ getragenen Vektoren, $U=K'\cap V_\Omega$, $U_S=\mathscr S\cap U$, $u=\dim U$ und $u_S=\dim U_S$. Die Paare aus `SlopePairSpace.lean` bilden den Raum

$$
\mathscr D_S=\{(f,g)\in\mathscr S\times K':(b_0 f+g)|_Y=0\},\qquad
\mathcal P=\{b_0f+g:(f,g)\in\mathscr D_S\}.
$$

Setze $D_S=\dim\mathscr D_S$, $A=\dim\{f\in\mathscr S:b_0f\in K'\}$. Dann $\dim\mathcal P=D_S-A$ und $U_S\subseteq U\subseteq\mathcal P$ über $(0,g)$. $\mathcal P$ ist `Mcal` im Lean-Text, verschieden von `Mw`.

Verwendet werden folgende Tatsachen für alle Syzygien aus §2.

* $(u_B(j),w_B(j))\in\mathscr D_S$ nach `brent_pair_mem` und `moving_brent_range`. Insbesondere liegt jeder erste Fehler mit verschwindendem $Y$-Teil in $U_S$.
* $u_B(j)=0\Rightarrow w_B(j)\in U_S$ nach `moving_second_brent_range'` in `SlopeHasse.lean`, Z. 337–390. Hier ist die Zugehörigkeit zu $\mathscr S$ wesentlich. Bei $j_i=Q\xi_i$ liefert `second_hasse_relation` eine Syzygie $j'$ mit $w_B(j)=\sum a_iQ(\xi_i^{[2]})-u_B(j')$. Beide Summanden liegen in $\mathscr S$. Das Paar liefert den Träger und $K'$. Diese Folgerung verlangt keine Division durch zwei.
* Aus den Formeln für die Richtungen folgt auf $H$
  $$
  b_0u_\rho(h)+w_\rho(h)=c_\rho\psi(h)\in\mathcal P .\tag{3}
  $$
  Auf $W$ gilt für $u_\lambda(h)|_Y=0$
  $$
  c_\lambda h=\psi(a_\lambda h)+a_\lambda\psi(h)+u_\lambda(h).\tag{4}
  $$
  Dies folgt durch Einsetzen auf $\Omega$ und Nullfortsetzung. Die entsprechenden Lean-Stellen sind `directional_factor`, `Gmap_pair` und `lift_mem`.

Für $h\in H$ ist $j_\times(h)=(0,a_2h,a_1h)$ eine Syzygie. Ihre erste Komponente im Fehlerpaar ist nach `brentU_mix_eq`

$$
u_B(j_\times(h))=a_\lambda u_2(h)+a_2u_\lambda(h).\tag{5}
$$

Tatsächlich fallen beim Ausmultiplizieren die beiden $a_\lambda a_2\pi(h)$ und alle $t$-Terme weg. Es bleibt $a_1\pi(a_2h)+a_2\pi(a_1h)+(a_1b_2+a_2b_1)h$.

### 4.2 Untere Schranke für das Bild

Betrachte die lineare Abbildung auf einer **äußeren** direkten Summe

$$
\Phi:\mathcal P\oplus\mathcal P\oplus U_S\oplus U_S\longrightarrow V,\qquad
(x,y,f,g)\longmapsto x+a_\lambda y+c_\lambda f+c_2g .
$$

Setze $W'=\{h\in W:u_\lambda(h)|_Y=0\}$. Es gilt $\dim W'\ge s-\nu$. Multipliziere (4) mit $c_\lambda$ bzw. $c_2$. Für $d'\in\{c_\lambda,c_2\}$ liegen nach (3) sowohl $d'\psi(a_\lambda h)$ als auch $d'\psi(h)$ in $\mathcal P$. Weiter ist $u_\lambda(h)\in U_S$. Somit enthält das Bild

$$
c_\lambda(c_\lambda W'+c_2 W')\quad\text{und}\quad c_\lambda U_S.
$$

Wie in N0+ hat ihre Summe Dimension $2\dim W'+u_S$. Denn nach Kürzen von $c_\lambda$ auf $\Omega$ würde eine Relation $c_\lambda h+c_2g\in U_S$ ergeben. Sie gilt auch auf $Y$, wo beide Seiten null sind. Wegen $U_S\subset K'$ gibt (2) für $(h,th+g)$ die Nullrelation. Also

$$
\operatorname{rk}\Phi\ \ge\ 2s-2\nu+u_S.\tag{6}
$$

<a id="lemma-kernbeitraege"></a>

### 4.3 Lemma zur Unabhängigkeit der beiden Kernbeiträge

**Lemma (ungeprüft).** Es gelten die Voraussetzungen aus §§2 und 4.1. Sei $\Phi$ die Abbildung aus §4.2 auf der äußeren direkten Summe $\mathcal P^2\oplus U_S^2$. Setze

$$
P=\{h\in H:u_\lambda(h)=0,\ u_2(h)|_Y=0\},\qquad
P_0=P\cap\ker u_2 .
$$

Dann ist die folgende Abbildung wohldefiniert und injektiv.

$$
\begin{aligned}
\iota: u_2(P)\oplus\psi(P_0)&\longrightarrow\ker\Phi,\\
(f,p)&\longmapsto(a_\lambda f,f,c_2p,c_\lambda p).
\end{aligned}
$$

Insbesondere gilt

$$
\dim\ker\Phi\ge\dim u_2(P)+\dim\psi(P_0)=\dim P-\dim E_0 .
$$

**Beweis.** Die beiden Urbilder, mit denen man $f$ und $p$ darstellt, dürfen unabhängig voneinander gewählt werden.

1. **Erster Beitrag.** Wähle $h\in P$ mit $u_2(h)=f$. Dann $f\in U_S$. Wegen $u_\lambda(h)=0$ ist $a_\lambda f=u_B(j_\times(h))$ nach (5). Auch dieser erste Brent-Fehler verschwindet auf $Y$. Daher $a_\lambda f\in U_S\subseteq\mathcal P$. Das Tupel $(a_\lambda f,f,0,0)$ liegt in der Quelle und sein Bild ist $2a_\lambda f=0$.
2. **Zweiter Beitrag.** Wähle $k\in P_0$ mit $\psi(k)=p$. Beide ersten Fehler $u_\lambda(k),u_2(k)$ verschwinden global. Nach `moving_second_brent_range'` und (3) liegen $w_2(k)=c_2p$ und $w_\lambda(k)=c_\lambda p$ in $U_S$. Das Tupel $(0,0,c_2p,c_\lambda p)$ liegt damit ebenfalls in der Quelle. Sein Bild ist $c_\lambda c_2p+c_2c_\lambda p=0$.
3. **Unabhängigkeit.** Die beiden Tupel hängen nur von $f$ bzw. $p$ ab. Die Projektion auf die zweite und vierte Koordinate ihrer Summe ergibt $(f,c_\lambda p)$. Verschwindet die Summe, folgt $f=0$ und $p=0$, denn $p$ ist auf $\Omega$ getragen und $c_\lambda$ dort nirgends null. Hier wird weder durch $a_\lambda$ noch durch $c_2$ dividiert. Gezählt wird in der Quelle von $\Phi$, auch wenn die beteiligten Unterräume in $V$ überlappen.
4. **Dimension.** Es gilt $\dim u_2(P)=\dim P-\dim P_0$. Wegen $\lambda=(1,t)$ ist $P_0\cap E=E_0$, also $\dim\psi(P_0)=\dim P_0-\dim E_0$. Addition gibt die Behauptung. $\square$

### 4.4 Folgerung für den Paarraum

Der Schnitt mit $\ker u_\lambda$ kostet auf $H$ höchstens $\epsilon$, die Bedingung $u_2(h)|_Y=0$ danach höchstens $\nu$. Somit ist $\dim P\ge n-\epsilon-\nu$. Setze $a_*=\dim\{(u_1(h),u_2(h)):h\in E\}$. Dann ist $a_*\ge R$ und $\dim E_0=N-a_*$. Das Lemma liefert mit $N=n-B$

$$
\dim\ker\Phi\ge B+a_*-\epsilon-\nu,\qquad
\operatorname{rk}\Phi\le 2(D_S-A)+2u_S-B-a_*+\epsilon+\nu .
$$

Mit (6) folgt sogar

$$
\boxed{2s+B+a_*+2A\le 2D_S+u_S+\epsilon+3\nu.}\tag{7}
$$

Das beweist (1). Entscheidend ist die Wahl von $P_0$ als Kern der Abbildung, deren Bild im ersten Beitrag gezählt wurde. Eine Disjunktheit von $c_1^2H$ und $c_2^2H$ wird an keiner Stelle vorausgesetzt.

## 5. Steigungsgewinn für alle Randlagen

### 5.1 Verwendete Größen und bisherige Zeilen

Schreibe $Z=\Theta(J^3_0)$ für das Bild der Syzygien und $K''=K'+a_1K'+a_2K'$ wie in `K327Defs.lean`. Die folgenden Größen sind die aus `SlopeDimensions.lean`, `SlopeErrorSpace.lean`, `SlopeSixteen.lean` und `SlopePairSpace.lean`.

$$
\begin{aligned}
g&=\dim K'-\dim\mathscr S,&
d&=\dim K''-\dim K'-\dim Z,\\
q&=\dim[(V_\Omega+K'')/K''],&
\ell&=\dim\{f\in K'|_Y:b_0f\in K''|_Y\},\\
e&=3\dim K'-3m+n-\dim K'',&
h_*&=\dim Z-3n+s .
\end{aligned}
$$

Hier bezeichnet $\ell$ die Größe aus `ell_eq`. Mit $x=5r-24m$ lauten die Dimensionsidentitäten

$$
x=v+g+2d+2e+h_*,\qquad
5s=3m-8x+10g+15d+15e+5h_*,\qquad
\ell=g+d+q-u .
\tag{8}
$$

Die Defekte $v,g,d,e,h_*$ sind nichtnegativ (`koszul_defects_nonneg`). Aus `qOm_le`, `uS_add_nu_le`, `dS_le`, `dS_le_u_add_uS_add_ell`, `eps_le_nu_add_uS` und `rE_le_aS` übernehmen wir

$$
q\le g+d,\quad u_S+\nu\le d+q,\quad
D_S\le u+d+q,\quad D_S\le u+u_S+\ell,\quad
\epsilon\le u_S+\nu,\quad R\le A .
\tag{9}
$$

Es gilt ferner $B+R\le\epsilon+u_S$. Tatsächlich hat $(u_\lambda,w_\lambda)$ auf $H$ nach (3) den Kern $E\cap\ker u_\lambda$, also Rang $B+R$. Die erste Projektion kostet höchstens $\epsilon$, die zweite auf deren Kern höchstens $u_S$ nach §4.1. Mit (9) folgt

$$
B+R\le 2g+4d-\nu .\tag{10}
$$

### 5.2 Die Stelle, an der die C1-Korrektur zählt

Setze $T=\dim(u_1(E)+u_2(E))$, $\delta=\dim\mathcal D'$, $k_0=\dim\mathcal D_0$, $q_Y=\operatorname{rk}(j\mapsto u_B(j)|_Y)$ auf $J^3_0$ und $L=\dim HP_2$ für das Produkt mit den Monomen bis Grad zwei in $a_1,a_2$.

Aus `ret20`, `ret21` in `SlopeSixtyThreeFinal.lean` und `ret0_v` in `SlopeQuadraticReturn.lean` folgt für $p_r=r_1+r_2\le2R$

$$
\delta+p_r\le k_0+3a_*,\qquad
a_*+T\le R+p_r,\qquad
k_0\le N-a_*+4v+q_Y .
$$

Der letzte Eingang verwendet `H2_of_moves` aus `SlopeQuotientKappa.lean`. Dort folgt die Injektivität von $h\mapsto[\pi(h)-b_0h]\bmod J$ auf $H$ aus $c_i h-a_i(\pi(h)-b_0h)\in K'$ und (2). Für $h\in w(\mathcal D_0)\cap H$ liegt dieses Bild nach `nabla_w` und `kappa_w_sub_w_sharp_mem_J` im Bild von $w(\mathcal D_0)$ modulo $J$. Über `ret12` kostet es höchstens $2\alpha$, $\alpha=\dim E_0-\dim(E_0\cap W)\le v$. Genau dies geht über `ret19` in `ret0_v` ein.

Zusammen ergibt sich

$$
\delta\le N+4v+q_Y+2a_*-p_r
\le N+4v+q_Y+4R-2T .\tag{11}
$$

Damit ist der Rest der alten Zeile 11 mindestens $2\nu$. Er tritt mit Gewicht eins im durch fünf geteilten Zertifikat für $S$ auf. Das erklärt $2\nu\le S$ für **Verfahren**. Im ursprünglichen LP lässt #999 bei $S=0$ etwa $v=0,\nu=m/73$ zu.

Für die Steigungsrechnung verwenden wir (11) direkt. Mit `quadratic_budget_two`, `quadratic_target_bound`, `qY_le_ell` und $T\le 2R$ erhält man

$$
6N\le L+q_Y+3T+\delta
\le n+5v+q_Y+3T+N+4v+q_Y+4R-2T ,
$$
$$
5N\le n+9v+2\ell+6R,\qquad
\boxed{4s\le5B+5v+2\ell+6R.}\tag{12}
$$

### 5.3 Kurze Elimination

Aus (8)–(9) folgt $u_S\le g+2d-\nu$ sowie

$$
D_S\le 3g+4d-\ell,\qquad D_S\le 3g+4d-\nu .
$$

Die erste Schranke benutzt $u+d+q$, die zweite $u+u_S+\ell$. In (1) je eine Kopie einsetzen und $u_S+\epsilon\le2u_S+\nu$ benutzen. Das ergibt

$$
\boxed{2s+B+R+2A\le8g+12d+\nu-\ell.}\tag{13}
$$

Zweimal (13) plus (12) eliminiert $\ell$. Danach genügen (10) und $R\le A$.

$$
\begin{aligned}
8s&\le16g+24d+2\nu+3B+4R-4A+5v\\
  &\le22g+36d+5v-\nu-3A .
\end{aligned}
$$

Mit (8) erst $5s$, dann $g+2d$ ersetzen. Es folgt

$$
\begin{aligned}
24m&\le64x+30g+60d+25v-120e-40h_*-5\nu-15A,\\
94x-24m&\ge5v+180e+70h_*+5\nu+15A .
\end{aligned}
$$

Also ist

$$
\boxed{2(47r-228m)\ge v+36e+14h_*+\nu+3A\ge0.}\tag{14}
$$

Die ganze Rechnung gilt bei beliebigen $v,\nu$. Insbesondere ergibt sich $S\ge6m/47$ für die ursprüngliche Länge, da das Entfernen von Nullsummanden die Länge nur senken kann. Für $m=0$ ist die Behauptung unmittelbar.

**Ganzzahlige Kontrolle.** In der Reihenfolge von `zertifikat_354_73.py` verwende rechts minus links, für die Gleichungen ausdrücklich $(v+g+2d+2e+h_*-x,\ 3m-8x+10g+15d+15e+5h_*-5s,\ n-s-v,\ g+d+q-u-\ell)$. Ersetze Zeile 11 durch (11) und hänge (1) als Zeile 15 an. Für diese neue Rechnung sind die Gewichte

```text
Gleichungen      -30  -8  20  20
Zeilen 1 bis 15    5  15  15  75  45  10  5  10  5  5  5  0  25  10  10
```

Ihre Summe ist exakt $94x-24m-5v-180e-70h_*-5\nu-15A$. Die bisherige Zeile N0+ hat Gewicht null. Der direkte Beweis oben benötigt keine Optimalitätsannahme.

### 5.4 Exakte Rechnung ausführen

Im Wurzelverzeichnis des Repos mit Python ab 3.10 und der Standardbibliothek ausführen.

```sh
python3 -I erkundung/steigung-150-31/zertifikat_228_47.py
```

Das Skript lädt die alten Zeilen aus [zertifikat_354_73.py](lean/paket-354-73/zertifikat_354_73.py), ändert Zeile 11 im Speicher und ergänzt (1). Es prüft die Vorzeichen der Gewichte, die Koeffizientenidentität, die Rangsubstitution, den LP-Punkt und die affine Randrechnung an beiden Endpunkten. Die geometrischen Eingänge (1) und (11) bleiben Voraussetzungen der Rechnung.

```text
Summe {'aS': -15, 'e': -180, 'h': -70, 'm': -24, 'nu': -5, 'v': -5, 'x': 94}
LP unter den angegebenen Voraussetzungen, dual=228/47, primal=228/47
Gewinn gegenüber 354/73 6/3431
Alter Rand m=73, v=0, Rest von (1)=-6
Alter Rand m=73, v=8, Rest von (1)=-10
```

## 6. Kontrollen und Reichweite

* **Alter LP-Rand mit der zusätzlichen Folgerung (11).** Bei $S=0$ gilt $\nu=0$. Auf der ganzen Strecke aus #999 hat man $D_S=42m/73-3v/2$ und $u_S=\epsilon=18m/73-v$. N0+ ist scharf. Der Rest von (1) ist daher $u_S+\epsilon-D_S=-6m/73-v/2$. Auch der Endpunkt $v=8m/73$ wird ausgeschlossen. Die quantitative Kontrolle abseits der Strecke leistet (14).
* **Neuer LP-Punkt.** In Einheiten $m/47$ setze $x=12$, $g=6$, $d=3$, $n=s=L=D_S=30$, $B=24$, $\epsilon=\sigma=u_S=12$, $\delta=6$, $u=18$, $q=9$ und $v=e=h_*=\nu=R=T=A=\ell=q_Y=0$. Hier ist $\sigma$ der Rang des zweiten Richtungsfehlers auf dem Kern des ersten in $H_\lambda$. Die vier Gleichungen und alle 15 Zeilen der Kontrolle sind erfüllt. Nur N0+ hat positiven Rest $6$. Der Punkt erreicht $228/47$ in dieser Relaxation. Seine Realisierbarkeit wird nicht behauptet.
* **Echte Kontrollverfahren.** Für $(m,r)=(14,69)$ in Charakteristik zwei mit einem Element außerhalb von $\{0,1\}$ und $(16,79)$ über $\mathbb F_2$ ergibt $47r-228m$ die Werte $51$ und $65$. Das ist eine Kontrolle der Endzahl anhand #995 und #997. Keine Pappus- oder Fano-Struktur geht in den Beweis ein.

**(K) als Folgerung.** Aus (14) folgt $73v\le94S-12m$. Da die Projektion aus §3 stets $\kappa_w\le N$ liefert, folgt sogar

$$
\boxed{\kappa_w+2v\le N-\frac{24}{73}m+\frac{188}{73}S.}
$$

Diese Fassung von (K) ist eine Konsequenz der neuen Paarraumzeile und der Steigungsrechnung. Sie liefert keine eigenständige Stabilitätsaussage über die Interpolation. Die Beweisrichtung für den festen Abstand ist (7) $\Rightarrow$ (13) $\Rightarrow$ (14), jeweils mit den angegebenen bisherigen Schranken.
