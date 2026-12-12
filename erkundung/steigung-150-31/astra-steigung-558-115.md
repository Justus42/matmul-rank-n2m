Außerhalb der Stufen, ungeprüft, kein Status.

# Astra · Der zweite Brent-Fehler modulo dem gemeinsamen Trägerraum

**Ungeprüfte Herleitung in Prosa, 12.12.2026.** Für die Länge $r$ eines beliebigen bilinearen Verfahrens für $\langle3,2,m\rangle$ erhalte ich die folgenden Kandidaten.

| Charakteristik | Kandidat für $r/m$ bei $m>0$ | Gewinn gegenüber der jeweiligen Lean-Erkundung auf main |
|---|---:|---:|
| $2$ | $558/115\approx4{,}852174$ | $24/8395$ gegenüber $354/73$ |
| $\ne 2$ | $1626/335\approx4{,}853731$ | $72/23785$ gegenüber $1722/355$ |

Damit wäre $115r\ge558m$ körperunabhängig. **Bedingter Vergleich mit #1002.** Sollte der dortige Kandidat $228/47$ tragen, beträgt der weitere Gewinn in Charakteristik zwei $6/5405$.

Der zweite Brent-Fehler modulo $U_S$ hängt nur vom ersten Fehler ab. Die daraus entstehende Abbildung $\beta$ ist auf dem gesamten Bild des ersten Fehlers definiert. Für die Zählung verwende ich $\gamma(x)=[b_0 x]-\beta(x)$. Diese Abbildung $\gamma$ vernichtet den ganzen Raum $u_1(E)+u_2(E)$. Das ergibt zusammen mit einer Dimensionsrechnung auf $W^2$ die beiden Zeilen

$$
\boxed{\begin{aligned}
2s+B+a_*+2T&\le6(g+2d),\\
B+T+q_Y&\le2(g+2d).
\end{aligned}}\tag{A}
$$

Beide gelten nach der folgenden Rechnung in jeder Charakteristik. Die §§2–5 verwenden keinen Satz aus #1002 als Voraussetzung. Die Idee der gemischten Syzygie und der gemeinsamen Rückkehr ist mit §4 von #1002 verwandt. §4 unten führt den betreffenden Schritt im Quotienten vollständig neu aus. Damit bleibt die Stelle für eine unabhängige Gegenlesung sichtbar.

## 1. Lesestand, Rand und Wahl des Angriffs

### Gelesene Revisionen

Basis ist [main nach Merge #1001](https://github.com/Justus42/matmul-rank-n2m/tree/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde) bei `0bd8d8ae499808c22db4b4e80fefa9f0647d7fde`. Die PR-Stände wurden über ihre Heads abgeglichen.

| PR | Gelesener Head | Merge auf main | Verwendeter Inhalt |
|---|---|---|---|
| [#999](https://github.com/Justus42/matmul-rank-n2m/pull/999) | `d2cd83b8ac1c001222e6b1654512b5bcefd873e8` | `6e0b69d259eb0266a83d850d68ea33b803242303` | C1, insbesondere die freie zweite Randvariable $\nu$ |
| [#1000](https://github.com/Justus42/matmul-rank-n2m/pull/1000) | `6e90865b3c4525c728d748e1623d0dfd8cd6020a` | `9d257103837bef8c7167b971ce3464c9f6a88f3c` | $1722/355$ bei $2\ne0$, LP-Punkt und der Deckel $6v$ bei $2=0$ |
| [#1001](https://github.com/Justus42/matmul-rank-n2m/pull/1001) | `9f8a7641eb39f5f219a06ed4125223c01667b2ae` | `0bd8d8ae499808c22db4b4e80fefa9f0647d7fde` | LOG-Teil 420 und Übergabe, einschließlich der Statusunterscheidung |
| [#1002](https://github.com/Justus42/matmul-rank-n2m/pull/1002) | `ceb3c413d10a62c74fd7f61a453c944fb9e36d02` | offener Draft beim Abruf | [Bericht §§4–6](https://github.com/Justus42/matmul-rank-n2m/blob/ceb3c413d10a62c74fd7f61a453c944fb9e36d02/erkundung/steigung-150-31/steigung-228-47.md) und [Zertifikat](https://github.com/Justus42/matmul-rank-n2m/blob/ceb3c413d10a62c74fd7f61a453c944fb9e36d02/erkundung/steigung-150-31/zertifikat_228_47.py) |

Die Übergabe in #1001 unterscheidet in Charakteristik zwei $63/13$ als geprüft und $354/73$ als Erkundung. Das [Paket 354-73](https://github.com/Justus42/matmul-rank-n2m/tree/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/erkundung/steigung-150-31/lean/paket-354-73) enthält den körperunabhängigen Lean-Satz. Das [Paket 1722-355](https://github.com/Justus42/matmul-rank-n2m/tree/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/erkundung/steigung-150-31/lean/paket-1722-355) setzt für diese Steigung $2\ne0$ voraus. L1 und L2 desselben Pakets betreffen den anderen Zweig. Ich übernehme die genannten Repositoriumsresultate mit ihren Hypothesen und habe keinen Lean-Bau ausgeführt.

### Wo die Zahlenrechnung Information verliert

**Bedingte Randanalyse zu #1002.** Das dortige Python-Zertifikat reproduziert unter seinen Voraussetzungen den LP-Wert $228/47$. Im Punkt aus §6 sind alle vier Gleichungen und alle Ungleichungen bis auf N0+ scharf. N0+ hat Rest $6m/47$ und Gewicht null. In Einheiten $m/47$ gelten

$$
v=e=h_*=\nu=q_Y=T=R=A=0,\quad
s=n=L=30,\quad B=24,\quad N=\delta=6,
$$
$$
g=6,\quad d=3,\quad q=9,\quad u_S=\epsilon=\sigma=12,\quad u=18,\quad D_S=30 .
$$

Die erste und die zweite Projektion des Richtungspaars kosten zusammen $24$. Der umgebende Paarraum stellt hingegen $30$ Dimensionen bereit. Die sechs Differenzdimensionen kommen aus $u-u_S$. Ob sie für die benötigten Auswertungen überhaupt zugänglich sind, wird in der Rechnung mit dem ganzen Paarraum nicht geprüft.

**Rand bei $2\ne0$.** Der LP-Punkt aus #1000 hat in Einheiten $m/355$ die Werte $s=n=L=216$, $B=180$, $N=36$, $g=24$, $d=33$, $u_S=90$, $u=114$, $D_S=204$ und $q_Y=\nu=R=T=0$. Das quadratische Budget $6N=L$ ist ausgeschöpft. Hier gibt es denselben Unterschied von $24$ Dimensionen zwischen $D_S$ und $2u_S$. Beide Punkte sind Zahlenmodelle.

Drei Möglichkeiten bieten sich an.

1. Bei $v=0$ wäre $H$ unter den Diagonaloperatoren $a_1,a_2$ stabil. Eine gemeinsame Eigenrichtung kollidiert mit der linearen Unabhängigkeit der drei Multiplikate eines nichtverschwindenden $H$-Vektors. Fast stabile Unterräume können aber einen relativ winzigen Rand haben, etwa die Auswertungen von Monomen eines wachsenden Gradquadrats. Ein rein spektraler Ausschluss liefert daher noch keinen festen Gewinn.
2. Die Überlappung quadratischer Minorenbilder ist in Charakteristik zwei interessant. Im Zweig $2\ne0$ wird der Fehlerparameter bereits mit null eingesetzt. Diese Route erreicht den Engpass dort nicht.
3. **Gewählter Angriff.** Das Hasse-Lemma für den zweiten Fehler gilt in beiden Zweigen. Ich wende es auf Differenzen beliebiger Syzygien an und bestimme, welchen Teil des Paarraums die Liftidentitäten wirklich benötigen. Die Kosten der $Y$-Anteile bleiben in der Rechnung erhalten.

## 2. Rahmen und charakteristikfreie Eingänge

Wir gehen wie bei `slope_354_73_algorithm_length` nach Körpererweiterung, Entfernen von Nullsummanden und Skalierung zum bewegten Rahmen $F=k(z)$ über. Bis zum Rückschluss ist $r$ die verbliebene Länge. Alle Dimensionen sind über $F$. Produkte in $V=F^r$ sind koordinatenweise. Die Notation entspricht den in §7 genannten [Lean-Dateien auf main](https://github.com/Justus42/matmul-rank-n2m/tree/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds).

Seien $a_0=1$, $c_i=b_i-a_ib_0$, $\Omega$ der Rang-zwei-Teil, $Y$ sein Komplement und $V_\Omega$ der auf $\Omega$ getragene Unterraum. Auf $Y$ verschwinden $c_1,c_2$. Für die rechte Eingabe $Q=q_{\rm raw}-zp$ seien $J=\operatorname{im}Q$, $\pi(Q\xi)=p\xi$, $\Gamma$ die Ausgabe und $K'=\ker\Gamma$. Es gelten die Brent-Gleichungen

$$
\Gamma(a_iQ\xi)=\Gamma(b_ip\xi)=0,\qquad
\Gamma(b_iQ\xi)=\Gamma(a_ip\xi)=e_i\otimes\xi .
$$

Daraus folgt insbesondere die Injektivität von $Q$. Setze

$$
\begin{aligned}
\mathscr S&=J+a_1J+a_2J\subseteq K',&
K''&=K'+a_1K'+a_2K',\\
H&=\{h\in J:a_1h,a_2h\in J\},&
W&=\{h\in H:a_1h,a_2h\in H\},\\
U&=K'\cap V_\Omega,&
U_S&=\mathscr S\cap V_\Omega .
\end{aligned}
$$

Schreibe $n=\dim H$, $s=\dim W$, $v=n-s$, $b=\dim U_S=u_S$. Der Kleinbuchstabe $b$ ohne Index bezeichnet hier nur diese Dimension.

Auf $\mathcal J=J^3_0=\{j\in J^3:\sum_i a_i j_i=0\}$ verwenden wir die **vollen** Brent-Fehler

$$
\Theta(j)=\sum_i b_i j_i,\qquad
u_B(j)=\sum_i a_i\pi(j_i)-\Theta(j),\qquad
w_B(j)=\sum_i b_i\pi(j_i).
$$

Die Ausgabe von $\Theta(j)$ hat die Zeilen $Q^{-1}j_i$. Mit $j=(-a_1h_1-a_2h_2,h_1,h_2)$ folgt

$$
h_1,h_2\in H,\quad c_1h_1+c_2h_2\in K'
\quad\Longrightarrow\quad h_1=h_2=0 .\tag{2}
$$

Setze $G(j)=b_0u_B(j)-w_B(j)$. Wir verwenden

$$
u_B(\mathcal J)\subseteq\mathscr S,\qquad w_B(\mathcal J)\subseteq K',
\qquad G(\mathcal J)\subseteq V_\Omega,\qquad
w_B(\ker u_B)\subseteq U_S .\tag{3}
$$

Die erste Inklusion folgt im bewegten Rahmen aus der ersten Ableitung der Syzygie. Die mittleren beiden folgen aus dem Brent-Paar und $c_i|_Y=0$. Für die letzte Inklusion gibt `second_hasse_relation` bei $j_i=Q\xi_i$ und $u_B(j)=0$ eine Syzygie $j'$ mit

$$
w_B(j)=\sum_i a_i Q(\xi_i^{[2]})-u_B(j')\in\mathscr S .
$$

Der Träger folgt aus $G(j)=-w_B(j)$ in diesem Fall. Das ist `moving_second_brent_range'` mit Strich, ohne Division durch zwei.

Für eine Richtung $\rho=(\rho_1,\rho_2)$ verwende $a_\rho=\rho_1a_1+\rho_2a_2$ und analog $b_\rho,c_\rho$. Indizes $1,2$ stehen auch für die beiden Richtungen der Standardbasis. Auf $H$ seien

$$
\begin{aligned}
u_\rho(h)&=\pi(a_\rho h)-a_\rho\pi(h)+c_\rho h,\\
w_\rho(h)&=b_0\pi(a_\rho h)-b_\rho\pi(h),\\
\psi(h)&=(\pi(h)+b_0h)|_\Omega
\end{aligned}
$$

mit Nullfortsetzung bei $\psi$. Das Richtungspaar ist das **Negative** des Brent-Paars zu $(-a_\rho h,\rho_1h,\rho_2h)$. Insbesondere

$$
b_0u_\rho(h)-w_\rho(h)=c_\rho\psi(h).\tag{4}
$$

Wähle $\lambda=(1,t)$ mit $c_\lambda$ nirgends null auf $\Omega$. Das geht über dem unendlichen $F$ durch Ausschluss endlich vieler Werte. Wir benötigen keine Maximalität eines Richtungsrangs. Schreibe

$$
B=\dim\psi(H),\quad E=\ker\psi,\quad N=n-B,\quad
E_0=E\cap\ker u_1\cap\ker u_2,
$$
$$
a_*=N-\dim E_0,\qquad T=\dim(u_1(E)+u_2(E)),\qquad
q_Y=\operatorname{rk}(j\mapsto u_B(j)|_Y).
$$

$a_*$ ist der Rang des geordneten Paars auf $E$, $T$ die Dimension der Summe seiner Komponentenbilder.

## 3. Der tatsächlich benötigte Raum

### 3.1 Zwei Schranken für die ersten Fehler

Seien $\mathcal F=u_B(\mathcal J)$, $f=\dim\mathcal F$, $Z=\Theta(\mathcal J)$ und

$$
g=\dim K'-\dim\mathscr S,\qquad d=\dim K''-\dim K'-\dim Z,\qquad y=g+2d .
$$

Für die Projektion $\mathrm{pr}:V\to V/K''$ gelten nach `finrank_S_inf_L0` und `omega_projection_bound`

$$
\dim\{x\in\mathscr S:b_0x\in K''\}=d,\qquad
q:=\dim\mathrm{pr}(V_\Omega)\le g+d .
$$

Betrachte auf $\mathscr S$ die Abbildung $x\mapsto\mathrm{pr}(b_0x)$. Sie schickt $\mathcal F+U_S$ nach $\mathrm{pr}(V_\Omega)$. Für $U_S$ ist dies klar, für $u_B(j)$ folgt es aus $b_0u_B(j)=G(j)+w_B(j)$ und (3). Der Kern auf $\mathscr S$ kostet $d$. Andererseits ist der Kern der $Y$-Restriktion auf $\mathcal F+U_S$ genau $U_S$, und ihr Bild hat Dimension $q_Y$. Folglich

$$
\boxed{f\le\dim(\mathcal F+U_S)=b+q_Y\le d+q\le y.}\tag{5}
$$

Damit ist der volle $Y$-Rang bezahlt. Wir werden keine Annahme $\nu=0$ oder $q_Y=0$ machen.

<a id="faktorisierung"></a>

### 3.2 Lemma über den zweiten Fehler modulo $U_S$

Definiere

$$
\mathcal M=U_S+G(\mathcal J),\qquad \mu=\dim\mathcal M .
$$

Dieser Raum enthält die in (4) auftretenden $c_\rho\psi(H)$. Er kann kleiner sein als das Bild des gesamten formal zulässigen Paarraums. Er ist auch von `Mw` auf dem Diagonalkern zu unterscheiden.

**Lemma.** Es gilt

$$
B\le\mu\le b+f-T .\tag{6}
$$

**Geltungsbereich der Faktorisierung.** Auf $\mathcal F=u_B(\mathcal J)$ ist

$$
\beta:\mathcal F\longrightarrow V/U_S,\qquad
\beta(u_B(j))=[w_B(j)]
$$

wohldefiniert. In der Tat liefert (3) für die Differenz zweier Urbilder mit demselben ersten Fehler $w_B(j-j')\in U_S$. Linearität folgt aus der Linearität von $u_B,w_B$. Das gilt für alle $j\in\mathcal J$, auch wenn $u_B(j)|_Y\ne0$. Es wird weder eine Fortsetzung auf $\mathscr S$ noch eine Faktorisierung über die bloße $\Omega$-Restriktion von $u_B$ behauptet.

**Beweis von (6).** Für $x\in\mathcal F$ setze $\gamma(x)=[b_0 x]-\beta(x)$. Das ergibt die Zuordnung

$$
\gamma:\mathcal F\longrightarrow V/U_S,\qquad
u_B(j)\longmapsto [G(j)]
$$

mit Bild $\mathcal M/U_S$. Für die folgende Kernaussage ist der Term $[b_0 x]$ in $\gamma$ wesentlich.

Für $h\in E$ und $i=1,2$ liefert (4) $\gamma(u_i(h))=[c_i\psi(h)]=0$. Beide Vorzeichen beim Übergang vom Brent-Paar zum Richtungspaar wechseln gemeinsam. Daher liegt $u_1(E)+u_2(E)$ im Kern. Der Rangsatz liefert die obere Schranke. Für die untere liegt $c_\lambda\psi(H)$ in $\mathcal M$ und hat Dimension $B$, da $c_\lambda$ auf $\Omega$ invertierbar ist. $\square$

Aus (5) und (6) folgt bereits

$$
B+T+q_Y\le 2y .\tag{7}
$$

**Was gegenüber dem Paarraum gewonnen wird.** Bei einem beliebigen Paar $(u,w)\in\mathscr S\times K'$ mit $(b_0u-w)|_Y=0$ kann man bei festem $u$ jedes Element von $U$ zu $w$ addieren. Bei zwei echten Brent-Paaren mit demselben $u$ liegt die Differenz der zweiten Komponenten in $U_S$. Am Zahlenpunkt aus #1002 ergibt (6) höchstens $24$ anstelle von $30$, am Punkt aus #1000 höchstens $180$ anstelle von $204$. Noch fehlt der Nachweis, dass dieser kleinere Raum für die gesamte Zählung genügt.

## 4. Zwei Dimensionsverluste im Quotienten

Die folgende Rechnung verwendet Unterräume von $U_S$ und eine Projektion des Liftbildes. Insbesondere wird keine Aussage über die Nullität der Abbildung $\Phi$ aus #1002 angenommen.

Setze

$$
D_a=\{x\in U_S:a_\lambda x\in U_S\},\qquad
D_c=\{x\in U_S:c_2x\in c_\lambda U_S\},\qquad
i_a=\dim D_a,\quad i_c=\dim D_c .
$$

### 4.1 Die Fehler auf $H$ erzwingen große Urbilder

Für $h\in H$ ist $j_\times=(0,a_2h,-a_1h)\in\mathcal J$. Ausmultiplizieren ergibt in jeder Charakteristik

$$
\begin{aligned}
u_B(j_\times)
&=a_1\pi(a_2h)-a_2\pi(a_1h)-(b_1a_2-b_2a_1)h\\
&=a_\lambda u_2(h)-a_2u_\lambda(h).
\end{aligned}\tag{8}
$$

Setze $P=\{h\in H:u_\lambda(h)=0,\ u_2(h)|_Y=0\}$. Weil $u_\lambda(H)\subseteq\mathcal F$ und $u_2(H)|_Y\subseteq\mathcal F|_Y$, ist $\dim P\ge n-f-q_Y$.

Auf $P$ liegt $u_2(h)$ in $U_S$, und (8) zeigt $a_\lambda u_2(h)\in U_S$. Tatsächlich handelt es sich um einen ersten Fehler in $\mathscr S$, der auf $Y$ verschwindet. Daher hat $u_2|_P$ Rang höchstens $i_a$. Auf seinem Kern $P_0$ verschwinden beide ersten Richtungsfehler auf allen Stellen. Nach (3) und (4) liegen $c_\lambda\psi(h)=-w_\lambda(h)$ und $c_2\psi(h)=-w_2(h)$ in $U_S$. Also ist

$$
c_\lambda\psi(P_0)\subseteq D_c,
$$

denn $c_2c_\lambda\psi(h)=c_\lambda(c_2\psi(h))$. Der Kern von $c_\lambda\psi$ auf $P_0$ ist $E_0$, weil die Richtungen $\lambda,2$ eine Basis bilden. Zweimaliger Rangsatz ergibt

$$
n-f-q_Y\le\dim P\le i_a+\dim P_0\le i_a+i_c+N-a_* .
$$

Damit

$$
\boxed{i_a+i_c\ge B+a_*-f-q_Y.}\tag{9}
$$

Es ist möglich, dass $D_a$ und $D_c$ in $U_S$ überlappen. (9) zählt einen Rang auf $P$ und einen weiteren auf dem Kern der ersten Abbildung. Die Summe misst keine Dimension von $D_a+D_c$.

### 4.2 Dasselbe Paar von Dimensionen begrenzt das Liftbild

Sei $W'=\{h\in W:u_\lambda(h)|_Y=0\}$. Dann $\dim W'\ge s-q_Y$. Betrachte die lineare Abbildung

$$
W'\times W'\longrightarrow V/(c_\lambda U_S),\qquad
(h,k)\longmapsto [c_\lambda(c_\lambda h+c_2k)] .
$$

Sie ist injektiv. Bei Bild null kann man auf $\Omega$ durch $c_\lambda$ teilen und erhält $c_\lambda h+c_2k\in U_S$. Die Gleichheit mit dem entsprechenden Element von $U_S$ gilt auch auf $Y$, da beide Seiten dort verschwinden. Aus (2) für $(h,th+k)$ folgt $h=k=0$.

Auf $W'$ hat man aus der Definition von $u_\lambda$ die Liftgleichung

$$
c_\lambda h=a_\lambda\psi(h)-\psi(a_\lambda h)+u_\lambda(h).
$$

Hier liegt $a_\lambda h\in H$ und $u_\lambda(h)\in U_S$. Multipliziert man diese Gleichung für $h$ mit $c_\lambda$ und für $k$ mit $c_2$, so liegt das Bild im Quotienten im Bild von

$$
\mathcal M + a_\lambda\mathcal M + c_2 U_S .
$$

Denn alle vier $\psi$-Produkte ohne den äußeren Faktor $a_\lambda$ liegen nach (4) in $\mathcal M$. Der Summand $c_\lambda u_\lambda(h)$ verschwindet im Quotienten. Nun kann man den Bildzuwachs in drei Schritten abrechnen.

| Schritt | Höchstens | Begründung |
|---|---:|---|
| Bild von $\mathcal M$ | $\mu$ | Projektion |
| Hinzufügen von $a_\lambda\mathcal M$ | $\mu-i_a$ | Für $x\in D_a\subseteq U_S\subseteq\mathcal M$ liegt $a_\lambda x$ bereits in $U_S\subseteq\mathcal M$. |
| Hinzufügen von $c_2U_S$ | $b-i_c$ | Für $x\in D_c$ ist $c_2x$ im Quotienten null. |

Die beiden Abzüge betreffen unterschiedliche lineare Abbildungen. Beim zweiten Schritt zählt der Kern der Abbildung von $\mathcal M$ in den Quotienten nach dem ersten Schritt. Beim dritten Schritt ist die Quelle $U_S$. Somit

$$
2s-2q_Y\le 2\dim W'\le 2\mu+b-i_a-i_c .\tag{10}
$$

Einsetzen von (9), (6), (5) in dieser Reihenfolge ergibt

$$
\begin{aligned}
2s+B+a_* &\le 2\mu+b+f+3q_Y,\\
2s+B+a_*+2T &\le 3(b+q_Y)+3f\le6y .
\end{aligned}\tag{11}
$$

Zusammen mit (7) ist (A) bewiesen. Diese Herleitung benutzt nur die in (3) genannte Hasse-Rückkehr. Der Vorzeichenwechsel in (8) und derjenige in der Liftgleichung sind für $2\ne0$ wesentlich.

## 5. Zwei getrennte Steigungsrechnungen

Setze $x=5r-24m$, $e=3\dim K'-3m+n-\dim K''$ und $h_*=\dim\mathcal J-3n+s$. Die bekannten Dimensionsgleichungen sind

$$
\begin{aligned}
x&=v+y+2e+h_*,\\
5s&=3m-8x+10g+15d+15e+5h_* .
\end{aligned}\tag{12}
$$

Es gilt $v,g,d,e,h_*\ge0$. Ferner ist $L=\dim HP_2\le n+5v$ für die Auswertung der Monome bis Grad zwei auf $H$.

### 5.1 Charakteristik zwei

Mit $\delta=\dim\mathcal D'$ aus `SlopeSixtyThreeCharTwo.lean`, $k_0=\dim\mathcal D_0$ und $r_i=\dim u_i(E)$ geben `quadratic_budget_two`, `ret20` und `ret0_v` auf main

$$
6N\le L+q_Y+3T+\delta,\qquad
\delta+r_1+r_2\le k_0+3a_*,\qquad
k_0\le N-a_*+4v+q_Y .
$$

Die Dimension des geordneten Paarbildes ist höchstens $r_1+r_2$. Daher $\delta\le N+a_*+4v+q_Y$. Nach Einsetzen bleiben

$$
5N\le n+9v+2q_Y+3T+a_*,
\qquad 4s\le5B+5v+2q_Y+3T+a_* .\tag{13}
$$

Hier wird weder die RET-Form aus #1002 noch der Wert $228/47$ vorausgesetzt. Insbesondere wird $\nu$ nicht auf null gesetzt.

Dreimal (11) in seiner letzten Form plus zweimal (7) plus (13) gibt

$$
10s+2a_*+5T\le22y+5v .
$$

Mit (12) folgt

$$
\boxed{115r-558m=23x-6m
\ \ge\ 5g+2v+44e+17h_*+2a_*+5T.}\tag{14}
$$

### 5.2 Charakteristik ungleich zwei

Hier gilt unmittelbar `quadratic_dimension_budget`, also $6N\le L+q_Y+3T$. Damit

$$
5s\le6B+6v+q_Y+3T .\tag{15}
$$

Fünfmal (11) in seiner letzten Form plus einmal (7) plus (15) gibt

$$
15s+5a_*+8T\le32y+6v .
$$

Verdoppeln und (12) einsetzen liefert

$$
\boxed{335r-1626m=67x-18m
\ \ge\ 15g+7v+128e+49h_*+10a_*+16T.}\tag{16}
$$

Dieser Zweig benötigt keine der drei charakteristisch-zwei-spezifischen Ungleichungen aus §5.1. Die Hasse-Rückkehr in §2 bleibt gültig.

### 5.3 Rückschluss und Robustheit

Die Defekte auf den rechten Seiten gehören zum bewegten Rahmen des verkürzten Verfahrens. Die ursprüngliche Länge ist mindestens so groß. Damit gelten die beiden reinen Längenschranken über dem Ausgangskörper, auch über endlichen Körpern. Für $m=0$ ist die Aussage trivial.

* Im Punkt aus §6 von #1002 beträgt der Rest $6y-2s-B-a_*-2T$ der ersten Zeile von (A) höchstens $(72-60-24)m/47=-12m/47$.
* Im Punkt aus #1000 beträgt er höchstens $(540-432-180)m/355=-72m/355$.

Die beiden Werte prüfen zunächst nur Zahlenpunkte. Für alle echten Verfahren liefert (14) in Charakteristik zwei sogar $47r-228m\ge 6m/115$. Aus (16) folgt im anderen Zweig $355r-1722m\ge72m/67$. Beides ist für jedes $m$ quantitativ und erfordert keine Gleichheitsannahme. Die Verwendung von $228/47$ als bloßem Vergleichswert setzt seine Gültigkeit nicht voraus.

## 6. Exakte Kontrollen und verbleibende Grenze

Die folgenden Punkte erfüllen das **reduzierte** System (A), (12), je nach Zweig (13) oder (15), $x=5r-24m$, $y=g+2d$ und die Nichtnegativitäten. Es gilt jeweils $n=s$ und $v=e=h_*=a_*=T=0$.

| Zweig | $m$ | $r$ | $x$ | $g$ | $d$ | $s$ | $B$ | $q_Y$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $2=0$ | 115 | 558 | 30 | 0 | 15 | 66 | 48 | 12 |
| $2\ne0$ | 335 | 1626 | 90 | 0 | 45 | 192 | 156 | 24 |

Alle genannten Dimensionszeilen sind scharf. Das zeigt, wie weit diese reduzierte Rechnung reicht. Die Punkte sind weder algebraische Modelle der Brent-Identitäten noch Verfahren. Insbesondere würde eine Folgerechnung, die $q_Y=0$ annimmt, beide Randlagen übergehen.

Die bekannten Verfahren aus der Übergabe sind mit den Endzahlen vereinbar. Für das binäre Beispiel $(16,79)$ ist $115r-558m=157$. Für $(14,69)$ ist $335r-1626m=351$ im Zweig $2\ne0$ und $115r-558m=123$ in Charakteristik zwei. Diese Kontrollen benutzen lediglich die Längen.

### Reproduzierbare Zertifikatsrechnung

Das ausführbare [Python-Skript](zertifikat_558_115.py) verwendet nur die Standardbibliothek. Vom Wurzelverzeichnis des Repos aus genügt

```sh
python3 -I erkundung/steigung-150-31/zertifikat_558_115.py
```

Die Auswertung auf allen 17 Einheitsvektoren prüft die Koeffizienten der homogenen linearen Identitäten einzeln. Für jeden reduzierten LP-Punkt stehen die fünf Reste in der Reihenfolge der beiden Gleichungen (12), der beiden Zeilen (A) und der jeweiligen quadratischen Schranke (13) oder (15). Die anschließenden Vergleiche verwenden ganze Zahlen und exakte Brüche. Die geometrischen Eingänge, insbesondere die Faktorisierung, bedürfen der Gegenlesung.

## 7. Prüfreihenfolge und Herkunft der Voraussetzungen

Für die Gegenlesung würde ich zuerst die Faktorisierung in §3.2 und danach die beiden Quotientenschritte in §4.2 prüfen. Besonders wichtig sind die Verwendung des vollen ersten Fehlers bei der Definition von $\gamma$, die Trägerbedingung für $D_a$ und die separate Behandlung von $q_Y$.

### Übernommene Sätze

Alle in dieser Tabelle verlinkten Eingänge sind am [Basiscommit `0bd8d8ae499808c22db4b4e80fefa9f0647d7fde`](https://github.com/Justus42/matmul-rank-n2m/tree/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde) nach #1001 nachlesbar. Sie liegen bereits im [Stand nach #998](https://github.com/Justus42/matmul-rank-n2m/tree/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d) bei `5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d` vor. Der [Vergleich der beiden Stände](https://github.com/Justus42/matmul-rank-n2m/compare/5396b3d4cc0d8e181a2f72c83cb3b1b82ca3c19d...0bd8d8ae499808c22db4b4e80fefa9f0647d7fde) zeigt keine Änderungen an den hier verwendeten Lean-Dateien. Die Commits bezeichnen nachgeprüfte Quellstände, keine Datierung der Erstveröffentlichung.

| Eingang | Datei und Satz am Commit `0bd8d8ae` |
|---|---|
| Brent-Paare und Richtungsvorzeichen | `SlopeBrentFixed.lean`, [`brent_pair_mem`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeBrentFixed.lean#L334), [`directional_factor`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeBrentFixed.lean#L377), [`directional_d2`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeBrentFixed.lean#L414) |
| Bewegter Rahmen und zweite Hasse-Ableitung | `SlopeBrentMoving.lean`, [`moving_brent_range`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeBrentMoving.lean#L170), sowie `SlopeHasse.lean`, [`second_hasse_relation`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeHasse.lean#L339) und [`moving_second_brent_range'`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeHasse.lean#L376) |
| Separation, Lift und gemischte Syzygie | `SlopeTwentyOne.lean`, [`c_comb_Kprime`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeTwentyOne.lean#L150) und [`psi_liftH_eq`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeTwentyOne.lean#L117), sowie `SlopePairSpace.lean`, [`brentU_mix_eq`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopePairSpace.lean#L123) und [`Gmap_pair`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopePairSpace.lean#L248) |
| Projektion in (5) | `SlopeBrentFixed.lean`, [`finrank_S_inf_L0`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeBrentFixed.lean#L176) und `SlopeOmega.lean`, [`omega_projection_bound`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeOmega.lean#L178) |
| Dimensionen und quadratisches Ziel | `SlopeDimensions.lean`, [`slope_dimension_identities`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeDimensions.lean#L56) und [`koszul_defects_nonneg`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeDimensions.lean#L65), sowie `SlopeQuadratic.lean`, [`quadratic_target_bound`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeQuadratic.lean#L148) und Definitionen von [`EE`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeQuadratic.lean#L51), [`qY`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeQuadratic.lean#L54) |
| Charakteristik zwei | `SlopeSixtyThreeCharTwo.lean`, [`quadratic_budget_two`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeSixtyThreeCharTwo.lean#L240), `SlopeSixtyThreeFinal.lean`, [`ret20`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeSixtyThreeFinal.lean#L120), [`finrank_E0V_add_aStar`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeSixtyThreeFinal.lean#L68), `SlopeQuadraticReturn.lean`, [`ret0_v`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeQuadraticReturn.lean#L458) |
| Übrige Charakteristiken | `SlopeQuadraticBound.lean`, [`quadratic_dimension_budget`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/lean/YangBounds/SlopeQuadraticBound.lean#L20) |
| Skalierung und Rückschluss auf beliebige Verfahren | [`slope_354_73_algorithm_length`](https://github.com/Justus42/matmul-rank-n2m/blob/0bd8d8ae499808c22db4b4e80fefa9f0647d7fde/erkundung/steigung-150-31/lean/paket-354-73/SlopePairSpacePlus.lean#L443) als Vorlage für den Rahmenwechsel |

### Rolle der späteren PRs

* **#999** (`6e0b69d259eb0266a83d850d68ea33b803242303`) liefert die Warnung zu $\nu$ im alten LP. Hier werden die $Y$-Anteile in (5), (9) und (10) mit ihrem vollen Rang $q_Y$ berücksichtigt.
* **#1000** (`9d257103837bef8c7167b971ce3464c9f6a88f3c`) liefert den Vergleichswert und den LP-Punkt für $2\ne0$. Die Ungleichung (15) verwendet direkt `quadratic_dimension_budget` aus dem älteren Bestand. Der Deckel für `Mw` aus #1000 dient zur Einordnung.
* **#1001** (`0bd8d8ae499808c22db4b4e80fefa9f0647d7fde`) dokumentiert in LOG und Übergabe den damaligen Stand. Die Gegenlesung der Verklebung liefert keinen Eingang für (A).
* **#1002** (Draft-Head `ceb3c413d10a62c74fd7f61a453c944fb9e36d02`) liefert den Prüfpunkt und die Anregung zur gemischten Syzygie. Der Vergleich mit $228/47$ als gültiger Schranke bleibt bedingt. Der Beweis von (7) geht direkt über (5) und (6). Für (11) rechnet §4 die benötigten Ränge auf $P$, $P_0$ und im Quotienten $V/(c_\lambda U_S)$ aus. Damit wird weder das Lemma über $\ker\Phi$ noch die Paarraumzeile oder die Steigung aus #1002 als Satz verwendet. Die verwandten Argumente in §4 bleiben eigenständig zu prüfen. Auch (13) folgt aus den drei verlinkten Sätzen auf main.

**Neue, ungeprüfte Schritte dieses Entwurfs** sind die Verwendung von $\beta$ und $\gamma$ auf dem ganzen ersten Fehlerbild für (6), die gemeinsame Rechnung (5)–(11) und die beiden Steigungsfolgerungen. Keine neue endliche Rangesuche und kein Lean-Bau.

## 8. Rohausgabe der exakten Prüfung

```text
17 Einheitsvektoren, Identitäten (7), (11), (14), (16) OK
char = 2, reduzierter LP-Punkt r/m=558/115, Reste=(0, 0, 0, 0, 0)
char != 2, reduzierter LP-Punkt r/m=1626/335, Reste=(0, 0, 0, 0, 0)
#1002, m=47, Rest von (11)=-12
#1000, m=355, Rest von (11)=-72
558/115 - 354/73 = 24/8395
558/115 - 228/47 = 6/5405
1626/335 - 1722/355 = 72/23785
```
