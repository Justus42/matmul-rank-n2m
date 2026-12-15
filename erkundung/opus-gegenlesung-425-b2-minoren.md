Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Minorenargument für Satz B2 (⟨4,2,5⟩)

**Urteil: trägt mit Reparatur.** Die Reparaturen R1 bis R4 stehen in §5. Keine Reparatur ändert Dots Kern: die 29 Pivots der festen Zweiebene, die identisch verschwindende Spalte zu $\mu_D$ und die Spalte „fester Vektor mal lineares Polynom“. Zu reparieren sind die beiden Übergänge, die Dot selbst als offen markiert. Übergang (1) gilt nicht wörtlich: Die Ideale stimmen nur bis auf Potenzen der Chartkoordinate überein. Das genügt aber für den ggT. Übergang (2) gilt, aber nicht von selbst. Für die obere Gradschranke braucht man ihn nicht, für die untere braucht man ein eigenes, rein polynomiales Lemma (Resultante). Die Aussage, die B3 braucht („auf Π generisch genau zweidimensional“), folgt nicht aus „ggT linear“ allein. Sie folgt aus derselben Blockform mit den 29er-Minoren (R4).

**Lesestand.** Erster Commit auf `main`, der den Auftrag enthält: `2f934131ab6e8aa57e77c34c03e894e79790ab3e`. Gelesen habe ich auf `a7497919e5036885e2937b6ff02d1ab969fb47a0`. Die gelesenen Dateien sind zwischen beiden Commits unverändert (`git diff` leer).

**Gelesen:** `CLAUDE.md`, `erkundung/auftrag-opus-gegenlesung-425-b2-minoren.md`, `erkundung/dot-vorschlag-425-b2.md`, `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §§1, 2, 4, 5, 6, 7.1, 7.2 (B1 bis B7). §§1, 5, 6 und 7.1 habe ich nur gelesen, um Bezeichnungen, Körperkonvention und Spektralprojektion nachzuschlagen. Andere Dateien habe ich nicht gelesen. Auch `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt und nur die genannten Dateien vorgibt.

**Rechnung:** ein Rechenblock, wenige Sekunden, ein sympy-Spielzeugmodell (§6). Es wurden keine Fremdmodelle angefragt und kein Lean geschrieben.

Bezeichnungen wie in der Beweisfassung: $k=\overline F$, $X=k^4$, $\mathcal B=b(Y)\subseteq k^{31}$ mit $\dim\mathcal B=5$, $\mathfrak M(V)=\{\mu:\mu\odot a(V)\subseteq\mathcal B\}$, $\mathfrak M(X)=k\mu_D$ mit $\mu_D\ne0$.

## 1. Das Argument, ausgeschrieben

### 1.1 Die Matrix

Wähle eine Basis $\ell_1,\dots,\ell_{26}$ von $\mathcal B^\perp\subseteq(k^{31})^*$. Für $x\in X$ sei $\Phi(x)$ die $26\times31$-Matrix der Abbildung $\mu\mapsto(\ell_r(\mu\odot a(x)))_r$. Ihre Einträge sind linear in $x$, und $\Phi(x)\mu=0\iff\mu\odot a(x)\in\mathcal B$.

**Kartenfreie Koszulmatrix.** Für $\xi=(\xi_1,\dots,\xi_4)$ (Koordinaten von $X^*$ in einer festen Basis $e_1,\dots,e_4$) und $i<j$ sei $v_{ij}(\xi)=\xi_je_i-\xi_ie_j$. Setze

$$
N(\xi)=\begin{pmatrix}\Phi(v_{12}(\xi))\\ \vdots\\ \Phi(v_{34}(\xi))\end{pmatrix}\in k[\xi]^{156\times31}.
$$

Die Einträge sind homogen linear in $\xi$. Für $\xi\ne0$ spannen die sechs $v_{ij}(\xi)$ den Raum $\ker\xi$ auf, also gilt $\ker N(\xi)=\mathfrak M(\ker\xi)$. Daher

$$
\mathcal S=\{[\xi]:\dim\mathfrak M(\ker\xi)\ge2\}=V(I_{30}(N)),
$$

wobei $I_{30}(N)$ das Ideal der $30\times30$-Minoren ist; sie sind homogen vom Grad 30. Nach B1 ist $\dim\mathfrak M(\ker\xi)=1$ für generisches $\xi$, also $I_{30}(N)\ne0$. Sei $g\in k[\xi]$ der ggT der 30er-Minoren. Er ist homogen, ungleich null und bis auf eine Einheit bestimmt.

**Kartenmatrix.** Auf der Karte $\xi_i\ne0$ benutzt Dot (so lese ich den „Zeilenwechsel“) nur die drei Vektoren $v_{ij}$ mit festem $i$, also eine $78\times31$-Matrix $N_i$. Zu ihr siehe §2.

### 1.2 Die feste Zweiebene und die Gerade

Eine Gerade in $\mathbb P(X^*)$ ist $L=\mathbb P(P_2^\perp)$ mit $P_2=\ker\alpha\cap\ker\beta$ für unabhängige $\alpha,\beta\in X^*$, parametrisiert durch $\xi=s\alpha+t\beta$. Wähle $p_1,p_2$ als Basis von $P_2$ und $x_3,x_4$ mit $\alpha(x_3)=\beta(x_4)=1$ und $\alpha(x_4)=\beta(x_3)=0$. Dann ist $\ker(s\alpha+t\beta)=P_2+k(tx_3-sx_4)$. Das gilt nicht nur punktweise, sondern auch als Modul über $k[s,t]$, siehe Lemma 2.2.

**Geradenmatrix:**

$$
N_L(s,t)=\begin{pmatrix}\Phi(p_1)\\ \Phi(p_2)\\ \Phi(tx_3-sx_4)\end{pmatrix}\in k[s,t]^{78\times31}.
$$

Die ersten 52 Zeilen sind konstant, die letzten 26 linear in $(s,t)$.

### 1.3 Die 29 Pivots und die beiden übrigen Spalten

$L$ sei B1-generisch. Das heißt: $\dim\mathfrak M(P_2)=2$, und die Paarung $(X/P_2)\times(\mathfrak M(P_2)/k\mu_D)\to k^{31}/\mathcal B$ ist nicht null und hat ihr Bild in einer Geraden $k\theta$, $\theta\ne0$. Das ist der Inhalt von B1 mit dem Profilwert $\delta=1$.

Die konstante $52\times31$-Matrix $C_0=\binom{\Phi(p_1)}{\Phi(p_2)}$ hat den Kern $\mathfrak M(P_2)$, also Rang 29. **Das sind die 29 Pivots.**

Wähle eine Basis von $k^{31}$, deren letzte zwei Vektoren $\mu_1,\mu_D$ sind ($\mathfrak M(P_2)=\langle\mu_1,\mu_D\rangle$). Das ist eine konstante, invertierbare Spaltenoperation $V$. Dann ist $C_0V=(C\mid0\mid0)$ mit $\operatorname{rk}C=29$. Mit einer konstanten, invertierbaren Zeilenoperation auf den 52 konstanten Zeilen wird $C$ zu $\binom{I_{29}}{0}$. Danach zieht man von jeder der 26 linearen Zeilen $k[s,t]$-Vielfache der 29 Pivotzeilen ab. Das ist eine unimodulare Zeilenoperation über $k[s,t]$. Übrig bleibt in den 26 linearen Zeilen ein $26\times2$-Block in den Spalten $\mu_1,\mu_D$. In Koordinaten von $k^{31}/\mathcal B\cong k^{26}$ ist er

* Spalte $\mu_D$: $[\mu_D\odot a(tx_3-sx_4)]=0$, weil $\mu_D\in\mathfrak M(X)$. **Sie verschwindet identisch.**
* Spalte $\mu_1$: $[\mu_1\odot a(tx_3-sx_4)]=t\,w_3-s\,w_4$ mit $w_i=[\mu_1\odot a(x_i)]\in k\theta$, also $w_i=c_i\theta$. Damit ist die Spalte gleich $\lambda(s,t)\,\theta$ mit $\lambda=c_3t-c_4s$. Wegen B1 ist $(c_3,c_4)\ne0$, also $\lambda\ne0$. **Das ist „fester Vektor mal lineares Polynom“.**

Ergebnis: $N_L$ ist über $k[s,t]$ äquivalent zu

$$
\begin{pmatrix} I_{29}&0&0\\0&0&0\\ 0&\lambda\theta&0\end{pmatrix}
\quad(\text{Spalten: }29\text{ Pivots},\ \mu_1,\ \mu_D).
$$

Minorenideale (Fittingideale) sind unter unimodularen Zeilen- und Spaltenoperationen invariant. Ein 30er-Minor dieser Blockmatrix ist nur dann ungleich null, wenn er die Spalte $\mu_D$ auslässt, alle 29 Pivots nimmt und eine Zeile aus $\lambda\theta$. Daher

$$
I_{30}(N_L)=(\lambda)\cdot(\theta_1,\dots,\theta_{26})=(\lambda),\qquad I_{29}(N_L)=(1).
$$

Das stimmt in jeder Charakteristik, weil nirgends durch eine ganze Zahl geteilt wird. **Dots Kernaussage ist richtig, aber für $N_L$, nicht für die Einschränkung $N|_L$ der globalen Matrix.** Den Übergang zwischen beiden regelt Lemma 2.2.

## 2. Übergang (1): Erzeugt der Zeilenwechsel dasselbe Minorenideal?

**Antwort: Nein, nicht wörtlich. Die Ideale stimmen nur nach Invertieren der Chartkoordinate überein. Für den ggT genügt das, wenn man es richtig verbucht.**

**Lemma 2.1 (Karten).** Es gilt $I_r(N_i)\subseteq I_r(N)$ und $\xi_i^{\,r}I_r(N)\subseteq I_r(N_i)$. Also ist $\operatorname{ggT}(I_r(N_i))=\xi_i^{e_i}\operatorname{ggT}(I_r(N))$ für ein $e_i\ge0$.

*Beweis.* Die Zeilen von $N_i$ sind Zeilen von $N$. Umgekehrt gilt die Polynomidentität

$$
\xi_i\,v_{jk}=\xi_k\,v_{ij}-\xi_j\,v_{ik}
$$

(nachgerechnet, Vorzeichen in der Konvention $v_{ij}=\xi_je_i-\xi_ie_j$, ohne Ordnungsbedingung). Mit der Linearität von $\Phi$ ist $\xi_i$ mal jede Zeile von $N$ eine $k[\xi]$-Kombination von Zeilen von $N_i$. Ein $r$-Minor ist multilinear in seinen Zeilen. Multipliziert man jede seiner $r$ Zeilen mit $\xi_i$, entsteht eine $k[\xi]$-Kombination von $r$-Minoren von $N_i$. ∎

Das Spielzeugmodell in §6 zeigt, dass die Potenz echt auftritt: Die Kartenmatrizen haben die ggT $\xi_1^2\xi_4$, $\xi_2^2\xi_4$, $\xi_3^2\xi_4$, $\xi_4^3$, die Koszulmatrix dagegen $\xi_4$. Wer chartweise arbeitet, muss also den Faktor $\xi_i^{e_i}$ abspalten. Das geht, weil die vier Chartkoordinaten paarweise teilerfremd sind. Einfacher ist, gleich mit der kartenfreien Matrix $N$ zu arbeiten (**Reparatur R1**).

**Lemma 2.2 (Gerade).** Sei $\xi|_L=s\alpha+t\beta$, und $N|_L$ entstehe durch Einsetzen. Dann gilt

$$
I_{30}(N|_L)\subseteq I_{30}(N_L)=(\lambda)\quad\text{und}\quad \xi_i|_L^{\,30}\,(\lambda)\subseteq I_{30}(N|_L)\quad(i=1,\dots,4).
$$

Daraus folgt $\operatorname{ggT}(I_{30}(N|_L))=\lambda$ bis auf eine Einheit. Ebenso gilt $\xi_i|_L^{\,29}\in I_{29}(N|_L)$.

*Beweis.* (a) Der Kern von $k[s,t]^4\to k[s,t]$, $x\mapsto(s\alpha+t\beta)(x)$, ist der freie Modul mit Basis $p_1,p_2,tx_3-sx_4$. Schreibe $x=ap_1+bp_2+cx_3+dx_4$. Dann ist $sc+td=0$ in $k[s,t]$. Weil $s,t$ teilerfremd sind, folgt $(c,d)=f\cdot(t,-s)$. Also ist jedes $v_{ij}(s\alpha+t\beta)$ eine $k[s,t]$-Kombination von $p_1,p_2,tx_3-sx_4$. Jede Zeile von $N|_L$ ist damit eine Kombination von Zeilen von $N_L$, und es folgt $I_{30}(N|_L)\subseteq I_{30}(N_L)$.

(b) Für einen konstanten Vektor $p$ mit $\xi(p)=0$ auf $L$ gilt $\xi_i\,p=\sum_jp_j(\xi_ie_j-\xi_je_i)+\xi(p)\,e_i=\sum_jp_j(\xi_ie_j-\xi_je_i)$. Für $tx_3-sx_4$ gilt dasselbe. Also ist $\xi_i|_L$ mal jede Zeile von $N_L$ eine Kombination von Zeilen von $N|_L$. Multilinearität wie in Lemma 2.1 gibt $\xi_i|_L^{30}I_{30}(N_L)\subseteq I_{30}(N|_L)$.

(c) Aus (a) folgt, dass $\lambda$ den ggT $h_L$ teilt. Aus (b) folgt $h_L\mid\xi_i|_L^{30}\lambda$ für alle $i$. Die vier Linearformen $\xi_i|_L=s\alpha_i+t\beta_i$ sind nicht alle proportional, weil $\alpha,\beta$ unabhängig sind. Ihr ggT ist deshalb 1, also $h_L\mid\lambda$. Für $I_{29}$ läuft es genauso, mit $I_{29}(N_L)=(1)$. ∎

## 3. Übergang (2): Bleibt der ggT bei der Substitution erhalten?

**Antwort: Ja für generische Geraden, aber nicht von selbst. Die beiden Richtungen sind verschieden schwer.**

**3.1 Obere Schranke, ohne Übergang (2).** $g$ teilt jeden 30er-Minor von $N$, also teilt $g|_L$ jedes Element von $I_{30}(N|_L)$ und damit $h_L=\lambda$. Außerdem ist $g|_L\ne0$: Sonst wären alle Minoren auf $L$ null, aber $\xi_i|_L^{30}\lambda\ne0$ liegt nach Lemma 2.2 in $I_{30}(N|_L)$. Ein homogenes Polynom vom Grad $d$, das nach Einsetzen von $s\alpha+t\beta$ nicht null ist, ist eine binäre Form vom Grad $d$. Also

$$
\deg g=\deg g|_L\le\deg\lambda=1 .
$$

**3.2 Untere Schranke, mit Übergang (2).** Zu zeigen ist $\deg g\ge1$, also dass $\mathcal S$ überhaupt eine Fläche enthält. Schreibe die Minoren als $m_j=g\,m'_j$ mit $\operatorname{ggT}(m'_j)=1$. Dann ist $h_L=g|_L\cdot\operatorname{ggT}(m'_j|_L)$. Zu zeigen bleibt: Für generisches $L$ ist $\operatorname{ggT}(m'_j|_L)=1$. Das ist die eigentliche Aussage von Dots Punkt (2). Sie ist richtig, aber ein eigener Satz (**Reparatur R2**). Geometrisch sagt sie: $V(m'_j)$ hat Kodimension mindestens 2, und eine generische Gerade verfehlt diese Menge. Rein polynomial lässt sie sich so beweisen:

* **(a) Zwei teilerfremde Kombinationen.** Sei $m'_1\ne0$ mit den irreduziblen Faktoren $\pi_1,\dots,\pi_r$. Für jedes $\rho$ ist $\{c:\pi_\rho\mid\sum_jc_jm'_j\}$ ein echter Unterraum, sonst teilte $\pi_\rho$ alle $m'_j$. Über dem unendlichen $k$ meidet ein $c$ alle $r$ Unterräume. Dann sind $f=m'_1$ und $f'=\sum_jc_jm'_j$ teilerfremd. Es genügt also $\operatorname{ggT}(f|_L,f'|_L)=1$.
* **(b) Resultante.** Wähle $\alpha$ mit $f(\alpha)f'(\alpha)\ne0$ und ein Komplement $W$ von $k\alpha$. In $k[W][s]$ haben $f(s\alpha+w)$ und $f'(s\alpha+w)$ die konstanten Leitkoeffizienten $f(\alpha)$ und $f'(\alpha)$. Nach Gauß sind sie in $k(W)[s]$ teilerfremd. Also ist $R(w)=\operatorname{Res}_s(f(s\alpha+w),f'(s\alpha+w))$ ein homogenes Polynom auf $W$, das nicht null ist. Für $\beta\in W$ mit $R(\beta)\ne0$ ist die Resultante der binären Formen $f|_L,f'|_L$ auf $L=\langle\alpha,\beta\rangle$ bis auf den Faktor $t^{\deg f\deg f'}$ gleich $R(\beta)\ne0$. Bei konstantem Leitkoeffizienten vertauscht die Resultante mit der Spezialisierung $w\mapsto t\beta$. Daher sind $f|_L,f'|_L$ teilerfremd.
* **(c) Zusammenlegen der Generizitätsbedingungen.** Auf den Geradenkoordinaten $(\alpha,\beta)\in k^8$ sind „$f(\alpha)f'(\alpha)\ne0$ und $R_\alpha(\beta)\ne0$“ und die B1-Generizität jeweils Nichtverschwinden eines Polynoms, das nicht null ist. Das Produkt ist nicht null, und über dem unendlichen $k$ hat es eine Nichtnullstelle. Dass „$R_\alpha(\beta)\ne0$“ polynomial in $(\alpha,\beta)$ ist, zeigt man mit der Resultante der binären Formen in $(s,t)$, deren Leitkoeffizient $f(\alpha)$ ist. Diese Resultante ist ein Polynom in $(\alpha,\beta)$, und an einem Paar aus (b) ist sie nicht null.

Damit gilt für eine Gerade $L$, die zugleich B1-generisch ist und (c) erfüllt, $h_L=g|_L$ bis auf eine Einheit. Also $\deg g=\deg h_L=1$.

**Abhängigkeit, nicht nachgeprüft:** Die B1-Generizität („$\dim\mathfrak M(P_2)=2$, Produktbild modulo $\mathcal B$ ist genau eine Gerade“) muss eine nichtleere Zariski-offene Bedingung in $(\alpha,\beta)$ sein, gegeben durch Nichtverschwinden polynomialer Minoren. Das behaupten §2 (L1) und §3 der Beweisfassung. §3 (Profilliste) habe ich nicht gelesen. Für die Lean-Fassung muss es als eigene Voraussetzung oder eigenes Lemma erscheinen (**Reparatur R3**).

Beide Richtungen brauchen weder Glattheit noch Tangentialräume noch Transversalität noch Schnittmultiplizität. Sie gelten über jedem unendlichen Körper, auf dem die Daten und B1 leben, insbesondere in Charakteristik 2. Die algebraische Abgeschlossenheit von $k$ benutzt das Argument nicht mehr; sie kommt nur über die Formulierung von B1 herein.

## 4. Folgt aus „ggT linear“ die Ebene Π und das, was B3 braucht?

**4.1 Die Ebene.** $g$ ist eine Linearform auf $X^*$, die nicht null ist. Jede solche ist $\xi\mapsto\xi(x_\infty)$ für genau ein $x_\infty\in X\setminus\{0\}$. Das gilt in jeder Charakteristik, es ist nur Bidualität. $g$ teilt alle 30er-Minoren, also verschwinden sie auf $\Pi=\mathbb P(x_\infty^\perp)$, und es gilt $\Pi\subseteq\mathcal S$. Weil die $m'_j$ teilerfremd sind, hat $\mathcal S\setminus\Pi$ keine weitere Flächenkomponente. Das ist schärfer als B2, wird aber nicht gebraucht. Weil $\deg g=1$ ist, kommt Π mit Vielfachheit 1 vor.

**4.2 „Auf Π generisch genau zweidimensional“ folgt nicht aus „ggT linear“ allein.** „ggT linear“ sagt nur $\dim\ge2$ auf Π. Für die Gleichheit braucht man, dass nicht alle 29er-Minoren von $N$ auf Π verschwinden (**Reparatur R4**). Dafür nimmt man die Gerade $L$ aus §3.2. Ihr Schnittpunkt mit Π ist die Nullstelle $\xi^*$ von $\lambda$, denn $g|_L=c\lambda$. Nach Lemma 2.2 ist $\xi_i|_L^{29}\in I_{29}(N|_L)$ für alle $i$. Am Punkt $\xi^*$ ist ein $\xi_i$ ungleich null, also auch ein 29er-Minor $m^{(29)}$ von $N$. Damit ist $m^{(29)}|_\Pi$ ein Polynom auf $x_\infty^\perp\cong k^3$, das nicht null ist. Die Menge $\{\xi\in\Pi:\dim\mathfrak M(\ker\xi)\ge3\}$ ist echt abgeschlossen in Π, und $\dim\mathfrak M(\ker\xi)=2$ auf $\Pi\setminus V(m^{(29)})$.

**4.3 Was B3 und B6 davon benutzen.** B3 braucht, dass für generisches $x_0$ die Gerade $\mathbb P(\langle x_0,x_\infty\rangle^\perp)\subseteq\Pi$ an generischen Punkten zweidimensionale Transporter hat, die $\mu_D$ enthalten. $\mu_D\in\mathfrak M(X)\subseteq\mathfrak M(\ker\xi)$ ist trivial. „Zweidimensional an generischen Punkten“ heißt: $m^{(29)}$ verschwindet nicht identisch auf dieser Geraden. Das ist wieder eine polynomiale, nichtleere offene Bedingung an $x_0$. Mehr zieht B3 aus B2 nicht. B6 benutzt dieselbe Ebene. Die Aussage „Kleinere Komponenten sind unschädlich“ aus B2 wird mit dem ggT-Argument gegenstandslos, weil sie nicht mehr auftreten.

## 5. Reparaturen

* **R1 (Übergang 1).** Arbeite mit der kartenfreien Koszulmatrix $N$ ($156\times31$). Sonst ersetze „dasselbe Minorenideal“ durch „dasselbe Ideal nach Invertieren von $\xi_i$“ und den ggT durch „ggT bis auf $\xi_i^{e}$“ (Lemma 2.1). Auf der Geraden erzeugen die Minoren von $N|_L$ **nicht** das Ideal $(\lambda)$, sondern ein Ideal zwischen $(\xi_i^{30}\lambda)_i$ und $(\lambda)$. Ihr ggT ist aber $\lambda$ (Lemma 2.2).
* **R2 (Übergang 2).** „ggT bleibt erhalten“ ist kein Formalismus, sondern das Lemma in §3.2: Teilerfremde Polynome bleiben auf einer generischen Geraden teilerfremd, bewiesen mit zwei Kombinationen und einer Resultante. Gebraucht wird es nur für $\deg g\ge1$. Die Schranke $\deg g\le1$ ist reine Teilbarkeit (§3.1).
* **R3 (Generizität).** Die B1-Generizität und die Bedingung aus R2 müssen als Nichtverschwinden von Polynomen, die nicht null sind, auf den Geradenkoordinaten formuliert und gemeinsam erfüllt werden. Das stützt sich auf L1 aus §2 der Beweisfassung und ist hier nicht nachgeprüft.
* **R4 (B3-Zusatz).** „Generisch genau zweidimensional auf Π“ kommt aus $I_{29}(N_L)=(1)$ und Lemma 2.2, nicht aus dem ggT der 30er-Minoren.

Ein Fehler, der das Argument kippt, ist mir nicht begegnet.

## 6. Kontrollrechnung (ein Block)

Das Spielzeugmodell in sympy, über ℚ und über GF(2), hat $\Phi(x)\mu=\mu_1x_1+\mu_2x_2+\mu_3x_3$ auf $k^4$. Die vierte Spalte ist identisch null und spielt die Rolle von $\mu_D$. Der Transporter springt genau auf der Ebene $\xi_4=0$. Maximal sind hier die 3er-Minoren.

| Matrix | ggT der 3er-Minoren (ℚ und GF(2) gleich) |
|---|---|
| Koszul, 6 Zeilen | $\xi_4$ |
| Karte $i=1,2,3$ | $\xi_i^2\,\xi_4$ |
| Karte $i=4$ | $\xi_4^3$ |
| Koszul auf der Geraden $\alpha=(1,2,0,1)$, $\beta=(0,1,1,3)$ | $s+3t$ (über GF(2): $s+t$) $=\xi_4|_L$ |

Das bestätigt Lemma 2.1 (Kartenpotenzen treten echt auf) und Lemma 2.2 (der ggT auf der Geraden ist die Ebenengleichung). Das Skript lag im Scratchpad und gehört nicht zum Bericht. Ein Modell der echten 31er-Daten ist das nicht, denn eine Zerlegung der Länge 31 gibt es nicht als Beispiel.

## 7. Lemma-Liste für einen Lean-Auftrag B2

Über einem Körper $k$, der unendlich ist, wo nötig. Polynomringe `MvPolynomial (Fin 4) k` und `MvPolynomial (Fin 2) k`.

1. **Koszulspann.** Für $\xi\ne0$ spannen die $v_{ij}(\xi)=\xi_je_i-\xi_ie_j$ den Raum $\ker\xi$ auf. Daraus folgt $\ker N(\xi)=\mathfrak M(\ker\xi)$.
2. **Kartenidentität.** $\xi_iv_{jk}=\xi_kv_{ij}-\xi_jv_{ik}$ als Polynomidentität. Für konstantes $p$ gilt $\xi_ip=\sum_jp_j(\xi_ie_j-\xi_je_i)+\xi(p)e_i$.
3. **Minoren und Zeilenkombinationen.** Ist jede Zeile von $A$ eine $R$-Kombination von Zeilen von $B$, so gilt $I_r(A)\subseteq I_r(B)$. Ist sie das erst nach Multiplikation mit $u$, so gilt $u^rI_r(A)\subseteq I_r(B)$. Dazu kommen die Invarianz von $I_r$ unter unimodularen Zeilen- und Spaltenoperationen und die Minoren einer Blockmatrix mit einem invertierbaren Block.
4. **Kern über $k[s,t]$.** Der Kern von $(c,d)\mapsto sc+td$ wird von $(t,-s)$ erzeugt. Daraus folgt Lemma 2.2(a).
5. **Blockform auf der Geraden.** Aus $\operatorname{rk}C_0=29$, $\mu_D\in\ker\Phi(x)$ für alle $x$ und $[\mu_1\odot a(x)]\in k\theta$ folgen $I_{30}(N_L)=(\lambda)$ und $I_{29}(N_L)=(1)$, wobei $\lambda\ne0$ linear ist.
6. **ggT auf der Geraden.** $\operatorname{ggT}(I_{30}(N|_L))=\lambda$, nach Lemma 2.2 und weil die vier Linearformen $\xi_i|_L$ den ggT 1 haben.
7. **Homogenität.** Teiler homogener Polynome sind homogen. Eine homogene Form vom Grad $d$, die nach Einsetzen von $s\alpha+t\beta$ nicht null ist, behält den Grad $d$.
8. **Obere Schranke.** $g\mid m_j$ für alle $j$, $g|_L\ne0$ und $g|_L\mid\lambda$ ergeben $\deg g\le1$.
9. **Zwei teilerfremde Kombinationen.** Hat eine endliche Familie den ggT 1, so gibt es über unendlichem $k$ zwei teilerfremde Kombinationen.
10. **Resultantenlemma.** Sind $f,f'$ teilerfremd, so ist das Polynom $P(\alpha,\beta)$ nicht null, und aus $P(\alpha,\beta)\ne0$ folgt, dass $f|_L$ und $f'|_L$ teilerfremd sind.
11. **Gemeinsame Generizität.** Endlich viele Polynome, die nicht null sind, haben über unendlichem $k$ eine gemeinsame Nichtnullstelle. In Mathlib ist das das Nichtverschwinden eines Produkts. Eingang ist R3, also die B1-Generizität als polynomiale Bedingung.
12. **Untere Schranke und Ebene.** Aus 6 und 8 bis 11 folgt $\deg g=1$, also $g=\xi\mapsto\xi(x_\infty)$ mit $x_\infty\ne0$. Alle 30er-Minoren verschwinden auf $x_\infty^\perp$.
13. **Genau zweidimensional.** Aus 5 und 3 folgt, dass ein 29er-Minor auf $x_\infty^\perp$ nicht identisch verschwindet. Darauf gestützt formuliert man das B3-Generizitätslemma: Für generisches $x_0$ verschwindet dieser Minor nicht auf der Geraden $\langle x_0,x_\infty\rangle^\perp$.

Eingänge von außerhalb, nicht Teil dieses Auftrags: B1 (einschließlich $\delta=1$ und $\mathfrak M(X)=k\mu_D$), die polynomiale Fassung der Generizität aus L1 (R3) und die Definition von $\Phi$ aus den Daten $a$, $\mathcal B$.
