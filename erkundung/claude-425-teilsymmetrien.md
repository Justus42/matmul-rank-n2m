Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,5⟩: Teilsymmetrien, eine Nullteilerschranke und die drei offenen Sternprofile

## 0. Ergebnis, Reichweite, Lesestand

**[hergeleitet] Ergebnis in Kürze.** Für die drei offenen Profile einer hypothetischen Zerlegung von $\langle4,2,5\rangle$ der Länge 31 ergibt sich je ein Widerspruch:

- **Satz A** (§4): $\rho=3$, $\delta=1$, $\dim D=0$ ist unmöglich. Das trifft 5-4b und 5-6b mit $D=0$.
- **Satz B** (§5): $\rho=3$, $\delta=1$, $\dim D=1$ ist unmöglich. Das trifft 5-4b mit $\dim D=1$ und noch einmal 5-6b mit $\dim D=1$.
- **Satz C** (§6): $\dim D\ge1$ zusammen mit $l=6$ ist bei Länge 31 unmöglich. Das trifft 5-7.

Die Sätze A und B benutzen weder die Länge 31 noch $l$ oder $h$. Sie gelten für jede Zerlegung von $\langle4,2,5\rangle$ beliebiger Länge, sobald die generische Scheibe das genannte Profil hat. Kein Schritt teilt durch 2.

**[hergeleitet] Die beiden neuen Werkzeuge.** Erstens *Transporterräume* $\mathfrak M(X')=\{\mu:\mu\odot a(X')\subseteq b(Y)\}$ für Teilräume $X'\subseteq X$ (§2). Sie machen aus den Kernen $\ker F_x$ basispunktfreie Objekte und zeigen: In den Profilen mit $\rho=3$ und Kern höchstens 1 gibt es zwar keine zwei vollen Symmetrien, aber eine lineare Familie von *Teilsymmetrien auf Hyperebenen*. Zweitens eine *Nullteilerschranke* (Satz Z, §3): Ein Raum $\widehat{\mathfrak M}$ von Multiplikatoren mit $\widehat{\mathfrak M}\odot a(X)\subseteq b(Y)+F\vartheta$ hat Dimension höchstens $m-n+2$. Sie folgt aus der starken Normalisierung (SN) über dem algebraischen Abschluss und der Tatsache, dass nichtsinguläre bilineare Abbildungen $k^p\times k^q\to k^N$ über einem algebraisch abgeschlossenen Körper $N\ge p+q-1$ brauchen. Für $(n,m)=(4,5)$ ist die Schranke 3; die Teilsymmetrien liefern Dimension 4.

**[hergeleitet] Zu 5-7.** Satz C ist kurz und kombiniert zwei Dinge, die im Repo schon getrennt stehen: den Quadrikenschluss aus der Rückkehridentität (R) (keine Quadrik durch die aktiven Punkte) und die Koszul-Rechnung, nach der die drei $2\times2$-Minoren einer $2\times3$-Matrix nie einen eindimensionalen Raum spannen. Der Quadrikenschluss wird dabei nicht als Zählung „10 Quadriken gegen $\dim P$“ benutzt, sondern als Unabhängigkeitsaussage: Er legt $Q\cong\operatorname{Sym}^2(X/Fx_0)$ fest, und damit ist $h\in\{8,10,11\}$, nie 9.

**[offen] Was daraus folgen würde.** Zusammen mit den übernommenen Eingängen (Yangs Satz 2 und Gleichung (1), Sternabschätzung, Profiltabelle, Dreierkette) bliebe in der Profilliste kein Fall übrig. Das ergäbe $R_K(\langle4,2,5\rangle)\ge32$ über jedem Körper und mit dem abgelegten 32er-Verfahren Gleichheit, wo dieses gilt (es hat Nenner 2). Diese Folgerung steht unter dem Vorbehalt der Gegenlese aller Teile, der neuen wie der übernommenen. Ich beanspruche hier nur die Herleitungen der §§2–6.

**[übernommen] Lesestand.** `Justus42/matmul-rank-n2m`, `main`, Commit `f213d4923e379dc99abbe16e1299b56af62d5f90`, gelesen am 14.12.2026:

- `erkundung/chatgpt-425-sternprofile.md` (Profile, (S), Koszul-Bedingung),
- `erkundung/chatgpt-425-dreierkette.md` ((SN), (R), Ausschluss $\dim D\ge2$),
- `erkundung/n2n/chatgpt-rechteck-dreierkette.md` (§§1–3, insbesondere §3.1),
- `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`,
- `erkundung/chatgpt-425-uebergabe.md` (§§1–5 ganz, Rest nur nach Stichworten; §2.2 für den Abgleich in §6.4),
- Jason Yang, arXiv:2609.14393v3, Quelltext vollständig gelesen (Satz 2, Lemmas 6–14, Gleichung (1)).

**[hergeleitet] Arbeitsumfang.** Handrechnungen, dazu exakte Rechenkontrollen modulo Primzahlen (§8). Keine Subagenten, keine Fremdmodell-Anfrage, keine Verfahrenssuche, kein Lean. Geändert wird nur diese Datei.

## 1. Eingänge und Notation

**[übernommen] Scheibe.** Sei $K$ ein Körper und $AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)C_t$ eine Zerlegung von $\langle n,2,m\rangle$; in den §§4–7 ist $(n,m)=(4,5)$. Über $F=K(z)$ mit $p=(1,z)$, $v=(-z,1)^T$, $X=F^n$, $Y=F^m$ setze

$$
a(x)_t=\alpha_t(xp),\qquad b(y)_t=\beta_t(vy^T),\qquad W(c)=\sum_tc_tC_t,\qquad \Psi(x,y)=a(x)\odot b(y).
$$

Schreibe $a(x)_t=A_t(x)$, $b(y)_t=B_t(y)$ mit Linearformen $A_t\in X^*$, $B_t\in Y^*$. Keine von ihnen ist null (sonst könnte man den Term streichen; bei Länge 31 verbietet das Yangs Schranke). Es gilt $W\Psi=0$.

**[übernommen] (SN).** Aus $\Psi(x,y)=0$ folgt $x=0$ oder $y=0$. Das gilt auch für $x\in\bar F^n$, $y\in\bar F^m$ über dem algebraischen Abschluss $\bar F$. Kontrolle für $\bar F$: Sei $y\ne0$ und $I$ der Träger von $b(y)$. Für die konstante Zeile $q=(0,1)$ ist $qv=1$, und aus $\alpha_t(xq)=0$ für alle $t\in I$ folgt mit der Zerlegungsidentität $x\,y^T=(xq)(vy^T)=0$, also $x=0$. Die Matrix $(\alpha_t(e_iq))_{t\in I,i}$ hat also bei $q=(0,1)$ einen nichtverschwindenden maximalen Minor. Er ist ein homogenes Polynom in $q$ mit Koeffizienten in $K$ und bleibt deshalb bei $q=(1,z)$ ungleich null. Insbesondere sind $a$, $b$ und alle $y\mapsto\Psi(x,y)$, $x\ne0$, injektiv.

**[übernommen] Profilgrößen.** Wähle $x_0\in X$ mit $a(x_0)_t\ne0$ für alle $t$ (kurz: $a(x_0)$ ist eine Einheit). Setze $J=\Psi(x_0,Y)$ und für $x\in X$

$$
F_x:Y\to F^r/J,\qquad F_x(y)=\Psi(x,y)\bmod J .
$$

$F_x$ ist linear in $x$, und $F_{x_0}=0$. Die Bilder liegen in $Q=\ker W/J$. Mit einer Basis $x_0,x_1,\dots,x_{n-1}$ ist $F_i=F_{x_i}$; $l$, $h$, $\rho$ sind wie in der Sternprofildatei erklärt. Für $x\notin Fx_0$ sei $N_x=\ker F_x$ und

$$
\delta_x=\dim\sum_{x'\in X}F_{x'}(N_x),\qquad D=\bigcap_{x\in X}\ker F_x .
$$

Für generisches $x$ ist $\operatorname{rk}F_x=\rho$, und $\delta$ der Sternprofildatei ist $\delta_x$ für eine Richtung maximalen Rangs.

**[übernommen] Länge 31.** Dann ist $\dim\ker W=11$, $\dim Q=6$, und es gelten Yangs Gleichung (1) in der Form $h\le l+3$ sowie die Sternabschätzung $2h\ge3\rho+l+2\delta$ für jede Richtung maximalen Rangs. Daraus die Tabelle der Sternprofildatei: $\rho\in\{3,4\}$; bei $\rho=3$ ist $\delta\le1$; bei $\rho=4$ ist $l=6$, $h=9$, $\delta=0$.

**[übernommen] Dreierkette.** In der generischen Scheibe einer Zerlegung von $\langle4,2,5\rangle$ ist $\dim D\le1$ (425-Dreierketten-Datei, §4, Absatz „Präzise für spätere Übernahme“).

**[übernommen] (R) und Quadrikenschluss (QS).** Sei $0\ne y_D\in D$, $\mu=b(y_D)\oslash a(x_0)$ und $E:X\to Y$ durch $b(Ex)=\mu\odot a(x)$ erklärt. $E$ ist injektiv, und mit $\partial=d/dz$ gilt

$$
W\big((\partial\mu)\odot a(x)\odot a(x')\big)=-\,x'(Ex)^T-x(Ex')^T.\tag{R}
$$

Daraus (Rechteckdatei §3.1): *Ist $q$ eine quadratische Form auf $X^*$ mit $\mu_t\,q(A_t)=0$ für alle $t$, so ist $q=0$.* Kontrolle: Aus $\mu_tq(A_t)=0$ folgt $(\partial\mu_t)q(A_t)=0$, also mit (R) für $q=\sum_{i\le j}q_{ij}x_ix_j$ die Gleichung $S\,E^T=0$ mit der symmetrischen Matrix $S$, $S_{ij}=q_{ij}$ für $i\ne j$, $S_{ii}=2q_{ii}$. $E^T$ hat vollen Zeilenrang, also $S=0$. In Charakteristik 2 bleibt $q=\sum q_{ii}x_i^2$; diese Form ist additiv, verschwindet auf den aktiven $A_t$ ($\mu_t\ne0$), und diese spannen $X^*$, weil sonst $\mu\odot a(x)=0$ für ein $x\ne0$ wäre. Also $q=0$. Gleichwertig: Die Abbildung $\operatorname{Sym}^2X\to F^r$, $xx'\mapsto\mu\odot a(x)\odot a(x')$, ist injektiv.

## 2. Transporterräume und drei Hilfssätze

**[hergeleitet] Definition.** Für einen Teilraum $X'\subseteq X$ sei

$$
\mathfrak M(X')=\{\mu\in F^r:\ \mu\odot a(x)\in b(Y)\ \text{für alle }x\in X'\}.
$$

Zu $\mu\in\mathfrak M(X')$ gehört die lineare Abbildung $E_\mu:X'\to Y$ mit $b(E_\mu x)=\mu\odot a(x)$: eine *Teilsymmetrie auf $X'$*. Die Definition enthält keinen Basispunkt. Offenbar ist $\mathfrak M(X'+X'')=\mathfrak M(X')\cap\mathfrak M(X'')$.

**[hergeleitet] Lemma 2.1.** Enthält $X'$ ein $x_0$, für das $a(x_0)$ eine Einheit ist, so ist

$$
\mathfrak M(X')\to N_{X'}:=\bigcap_{x\in X'}\ker F_x,\qquad \mu\mapsto b^{-1}(\mu\odot a(x_0)),
$$

ein Isomorphismus. Insbesondere $\mathfrak M(X)\cong D$ und $\mathfrak M(\langle x_0,x\rangle)\cong\ker F_x$. *Begründung.* Die Abbildung ist injektiv, weil $a(x_0)$ Einheit und $b$ injektiv ist. Für $y=b^{-1}(\mu\odot a(x_0))$ und $x\in X'$ ist $\Psi(x,y)=a(x_0)\odot\mu\odot a(x)\in a(x_0)\odot b(Y)=J$. Umgekehrt liegt zu $y\in N_{X'}$ der Vektor $\mu=b(y)\oslash a(x_0)$ in $\mathfrak M(X')$, denn $\mu\odot a(x)=\Psi(x,y)\oslash a(x_0)\in J\oslash a(x_0)=b(Y)$. Unter diesem Isomorphismus entspricht $F_{x'}(y)$ der Klasse von $\mu\odot a(x')$ modulo $b(Y)$ (Multiplikation mit $a(x_0)$).

**[hergeleitet] Folgerung.** $\dim D$ hängt nicht von $x_0$ ab, und $\dim\mathfrak M(P_2)=m-\rho$ für jede generische Ebene $P_2\subseteq X$. Die Zahl $\delta_x$ ist die Dimension des Spanns aller $\mu\odot a(x')$ modulo $b(Y)$, $\mu\in\mathfrak M(\langle x_0,x\rangle)$, $x'\in X$.

**[hergeleitet] Lemma 2.2 (Linearität).** Sei $k$ algebraisch abgeschlossen, $N\ge2$, und $f:\mathbb P^N\dashrightarrow\mathbb P^R$ eine rationale Abbildung, deren Einschränkung auf eine generische Gerade ein linearer Isomorphismus auf eine Gerade ist. Dann wird $f$ von einer linearen Abbildung $k^{N+1}\to k^{R+1}$ induziert. *Begründung.* Schreibe $f=(f_0:\dots:f_R)$ mit Formen vom Grad $d$ ohne gemeinsamen Faktor. Der Basisort hat Kodimension mindestens 2; eine generische Gerade $\Lambda$ trifft ihn nicht. Dann ist $f|_\Lambda:\mathbb P^1\to\mathbb P^R$ ein Morphismus mit $f^*\mathcal O(1)=\mathcal O(d)$. Ein Isomorphismus auf eine Gerade hat $d=1$.

**[hergeleitet] Lemma 2.3 (Spur).** Sei $V'\subseteq X^*$ ein Teilraum, $U$ ein Vektorraum und $\beta:V'\times X\to U$ bilinear mit $\beta(\xi,x)=0$, sobald $\xi(x)=0$. Dann gibt es $u_0\in U$ mit $\beta(\xi,x)=\xi(x)\,u_0$. *Begründung.* Für festes $\xi\ne0$ verschwindet $\beta(\xi,\cdot)$ auf $\ker\xi$, also $\beta(\xi,x)=\xi(x)u(\xi)$. Für unabhängige $\xi_1,\xi_2\in V'$ wähle $x$ mit $\xi_1(x)=1$, $\xi_2(x)=-1$. Dann $0=\beta(\xi_1+\xi_2,x)=u(\xi_1)-u(\xi_2)$. Für proportionale Formen ist $u$ ohnehin gleich.

**[hergeleitet] Lemma 2.4 (Nullstellen bilinearer Abbildungen).** Sei $k$ algebraisch abgeschlossen und $\beta:k^p\times k^q\to k^N$ bilinear mit $N\le p+q-2$. Dann gibt es $u\ne0$, $w\ne0$ mit $\beta(u,w)=0$. *Begründung.* Der Kegel der Tensoren vom Rang höchstens 1 in $k^p\otimes k^q$ ist irreduzibel von Dimension $p+q-1$ und enthält 0. Der Kern der zugehörigen linearen Abbildung $k^p\otimes k^q\to k^N$ hat Kodimension höchstens $N$ und enthält 0. Der Durchschnitt hat in 0 Dimension mindestens $p+q-1-N\ge1$.

## 3. Satz Z: Nullteilerschranke

**[hergeleitet] Satz Z.** Sei $n\ge3$ und $a,b$ die generische Scheibe einer Zerlegung von $\langle n,2,m\rangle$. Sei $\widehat{\mathfrak M}\subseteq\bar F^r$ ein Teilraum und $\vartheta\in\bar F^r$ mit

$$
\mu\odot a(x)\in b(Y)+\bar F\vartheta\qquad\text{für alle }\mu\in\widehat{\mathfrak M},\ x\in X.
$$

Dann ist $\dim\widehat{\mathfrak M}\le m-n+2$. Liegt $\vartheta$ in $b(Y)$, so ist sogar $\dim\widehat{\mathfrak M}\le m-n+1$.

*Herleitung.* Alle Räume werden nach $\bar F$ erweitert; (SN) gilt dort.

**(Z0) Fall $\vartheta\in b(Y)$.** Dann ist $(\mu,x)\mapsto b^{-1}(\mu\odot a(x))$ bilinear $\widehat{\mathfrak M}\times X\to Y$. Sie ist nichtsingulär: Aus $\mu\odot a(x)=0$ mit $x\ne0$ folgt für jedes $x'$, dass $a(x)\odot b(y')=0$ für $b(y')=\mu\odot a(x')$, nach (SN) also $\mu\odot a(x')=0$ für alle $x'$ und damit $\mu=0$, weil kein $A_t$ null ist. Lemma 2.4 gibt $m\ge\dim\widehat{\mathfrak M}+n-1$.

**(Z1) Zerlegung.** Sei nun $\vartheta\notin b(Y)$ und, zum Widerspruch, $\dim\widehat{\mathfrak M}=k=m-n+3$ (einen größeren Raum verkleinere man). Schreibe eindeutig

$$
\mu\odot a(x)=b(E(\mu,x))+\tau(\mu,x)\,\vartheta
$$

mit bilinearen $E:\widehat{\mathfrak M}\times X\to Y$ und $\tau:\widehat{\mathfrak M}\times X\to\bar F$.

**(Z2) Ein Nullteiler ist auf einen Punkt konzentriert.** Sei $\mu^*\ne0$, $x^*\ne0$ mit $\mu^*\odot a(x^*)=0$. Dann ist $\tau(\mu^*,x^*)=0$. Setze $\xi^*=\tau(\mu^*,\cdot)\in X^*$. Für $x\in\ker\xi^*$ ist $\mu^*\odot a(x)=b(y_x)$ und $a(x^*)\odot b(y_x)=a(x)\odot\mu^*\odot a(x^*)=0$; nach (SN) ist $y_x=0$. Also $\mu^*\odot a(\ker\xi^*)=0$. Wäre $\xi^*=0$, so wäre $\mu^*\odot a(X)=0$, also $\mu^*=0$. Somit $\xi^*\ne0$, und für jedes $t$ im Träger $T^*$ von $\mu^*$ verschwindet $A_t$ auf $\ker\xi^*$: $A_t=c_t\xi^*$ mit $c_t\ne0$. Mit $\nu=\mu^*\odot c$ (außerhalb $T^*$ null) gilt

$$
\mu^*\odot a(x)=\xi^*(x)\,\nu\quad(x\in X),\qquad \operatorname{supp}\nu=T^*,\qquad a(x)|_{T^*}=0\ \text{für }x\in\ker\xi^* .
$$

Einsetzen eines $x$ mit $\xi^*(x)=1$ in (Z1) gibt $\nu-\vartheta\in b(Y)$.

**(Z3) Existenz und Normierung.** Die bilineare Abbildung $\widehat{\mathfrak M}\times X\to b(Y)\oplus\bar F\vartheta$ hat Ziel der Dimension $m+1=k+n-2$. Nach Lemma 2.4 gibt es einen Nullteiler $(\mu^*,x^*)$. Ersetze $\vartheta$ durch das zugehörige $\nu$ aus (Z2); dabei ändert sich $\tau$ nicht, und $E$ ändert sich um $\tau\cdot y_0$ mit festem $y_0$. Danach ist $E(\mu^*,x)=0$ für alle $x$, und $\tau(\mu^*,\cdot)=\xi^*$.

**(Z4) Eindeutigkeit.** Sei $(\mu',x')$ ein weiterer Nullteiler mit $\mu'\notin\bar F\mu^*$. Nach (Z2) gehören dazu $\xi'=\tau(\mu',\cdot)\ne0$, der Träger $T'$ von $\mu'$ und $\nu'$ mit $\nu'-\nu\in b(Y)$. Ist $\xi'=\lambda\xi^*$, so hat $\mu''=\mu'-\lambda\mu^*\ne0$ Träger in $T'\cup T^*$, und dort sind alle $A_t$ proportional zu $\xi^*$. Also ist $\mu''\odot a(x)=0$ für $0\ne x\in\ker\xi^*$, aber $\tau(\mu'',\cdot)=0$; das widerspricht (Z2). Sind $\xi',\xi^*$ unabhängig, so ist $T'\cap T^*=\varnothing$, also $\nu'-\nu=b(y'')\ne0$ mit Träger in $T'\cup T^*$. Wegen $n\ge3$ gibt es $0\ne x'''\in\ker\xi'\cap\ker\xi^*$; $a(x''')$ verschwindet auf $T'\cup T^*$, also $\Psi(x''',y'')=0$ gegen (SN). Jeder Nullteiler hat demnach $\mu\in\bar F\mu^*$.

**(Z5) Nichtsinguläre Restabbildung.** Wegen $E(\mu^*,\cdot)=0$ ist

$$
\bar E:\ (\widehat{\mathfrak M}/\bar F\mu^*)\times X\to Y,\qquad(\bar\mu,x)\mapsto E(\mu,x)
$$

wohldefiniert. Sei $E(\mu',x)=0$ mit $\mu'\notin\bar F\mu^*$ und $x\ne0$, also $\mu'\odot a(x)=\tau(\mu',x)\nu$. Ist $\tau(\mu',x)=0$, so ist $(\mu',x)$ ein Nullteiler gegen (Z4). Ist $\tau(\mu',x)\ne0$ und $\xi^*(x)\ne0$, so ist $\mu''=\mu'-\frac{\tau(\mu',x)}{\xi^*(x)}\mu^*\notin\bar F\mu^*$ ein Nullteiler mit $x$, wieder gegen (Z4). Ist $\tau(\mu',x)\ne0$ und $\xi^*(x)=0$, so verschwindet die linke Seite auf $T^*$ (dort ist $a(x)=0$), die rechte ist ein Vielfaches ungleich null von $\nu$ mit Träger $T^*$; Widerspruch. Also ist $\bar E$ nichtsingulär.

**(Z6) Schluss.** Nach Lemma 2.4 verlangt eine nichtsinguläre Abbildung $\bar F^{k-1}\times\bar F^n\to\bar F^m$, dass $m\ge k+n-2=m+1$. Widerspruch. $\square$

**[hergeleitet] Schärfe im Momentenmodell.** Für $A_t=(1,\tau_t,\dots,\tau_t^{n-1})$, $B_t=(1,\tau_t,\dots,\tau_t^{m-1})$ mit genügend vielen verschiedenen $\tau_t$ gilt (SN), und die Polynome vom Grad höchstens $m-n+1$ bilden ein $\widehat{\mathfrak M}$ der Dimension $m-n+2$ mit $\vartheta=(\tau_t^m)_t$. Die Schranke ist also nicht durch ein offensichtliches Modell verletzt, und sie ist in diesem Modell scharf. Das Modell ist keine Scheibe eines Verfahrens; es hat für $(4,5)$ einen zweidimensionalen gemeinsamen Kern und fällt unter die Dreierkette.

**[hergeleitet] Einordnung.** Der Fall (Z0) ist die bekannte Schranke $\dim D\le m-n+1$. Die Dreierkette verschärft sie für $(4,5)$ mit (R) um eins. Satz Z ist das Gegenstück für Multiplikatoren, die $a(X)$ nur bis auf *eine* Zusatzrichtung nach $b(Y)$ tragen; er braucht (R) nicht.

## 4. Satz A: ρ = 3, δ = 1, kein gemeinsamer Kern

**[hergeleitet] Satz A.** Die generische Scheibe einer Zerlegung von $\langle4,2,5\rangle$ (beliebige Länge, beliebiger Körper) kann nicht zugleich $\rho=3$, $D=0$ und $\delta_x=1$ für generisches $x$ haben.

*Herleitung.* Angenommen doch. Nach Lemma 2.1 ist $\mathfrak M(X)=0$.

**(A1) Hyperebenen durch eine generische Ebene.** Sei $P_2\subseteq X$ eine generische Ebene. Dann ist $\dim\mathfrak M(P_2)=2$, und die Klassen $\mu\odot a(x')\bmod b(Y)$ mit $\mu\in\mathfrak M(P_2)$, $x'\in X$ spannen eine Gerade ($\delta=1$). Nach Wahl eines Erzeugers ist

$$
\varphi:(X/P_2)\times\mathfrak M(P_2)\to F,\qquad \mu\odot a(x')\equiv\varphi(x',\mu)\cdot\text{Erzeuger}\pmod{b(Y)}
$$

eine Bilinearform auf zwei zweidimensionalen Räumen. Ein $\mu$ im rechten Kern liegt in $\mathfrak M(X)=0$. Also ist $\varphi$ nicht ausgeartet. Für $0\ne\xi\in P_2^\perp$ ist $\mathfrak M(\ker\xi)$ der Annullator der Geraden $\ker\xi/P_2$, also eindimensional, und $\xi\mapsto\mathfrak M(\ker\xi)$ ist ein projektiver Isomorphismus $\mathbb P(P_2^\perp)\to\mathbb P(\mathfrak M(P_2))$.

**(A2) Linearität.** Die Zuordnung $\xi\mapsto\mathfrak M(\ker\xi)$ ist eine rationale Abbildung $\mathbb P(X^*)\dashrightarrow\mathbb P(F^r)$ (Lösungsraum eines linearen Systems, dessen Koeffizienten polynomial von $\xi$ abhängen; generisch eindimensional nach (A1)). Die generischen Geraden von $\mathbb P(X^*)$ sind die $\mathbb P(P_2^\perp)$ zu generischen Ebenen $P_2$. Nach Lemma 2.2 gibt es eine lineare Abbildung $M:X^*\to F^r$ mit $\mathfrak M(\ker\xi)=F\,M(\xi)$ für generisches $\xi$. Die Bedingung „$M(\xi)\odot a(x)\in b(Y)$“ ist abgeschlossen und gilt auf einer dichten Teilmenge der irreduziblen Inzidenzmenge $\{\xi(x)=0\}$, also

$$
M(\xi)\odot a(x)\in b(Y)\qquad\text{für alle }\xi\in X^*,\ x\in\ker\xi .
$$

**(A3) Injektivität.** Nach (A1) ist $M$ auf generischen zweidimensionalen Teilräumen injektiv. Wäre $M(\xi_1)=0$ für ein $\xi_1\ne0$, so läge für generisches $\xi$ der Vektor $M(\xi)=M(\xi+\xi_1)$ in $\mathfrak M(\ker\xi)\cap\mathfrak M(\ker(\xi+\xi_1))=\mathfrak M(X)=0$, während er $\mathfrak M(\ker\xi)\ne0$ erzeugt. Also ist $M$ injektiv.

**(A4) Schluss.** Lemma 2.3 mit $V'=X^*$ und $\beta(\xi,x)=M(\xi)\odot a(x)\bmod b(Y)$ gibt ein $\vartheta$ mit

$$
M(\xi)\odot a(x)\in b(Y)+\xi(x)\,\vartheta\qquad\text{für alle }\xi,x.\tag{M}
$$

$\widehat{\mathfrak M}=M(X^*)$ hat Dimension 4 und erfüllt die Voraussetzung von Satz Z. Dessen Schranke ist $m-n+2=3$. Widerspruch. $\square$

**[hergeleitet] Anwendung.** Bei Länge 31 und $\rho=3$ ist $\delta\le1$ für die generische Richtung. $\delta=0$ hieße $N_x\subseteq D$, also $\dim D\ge2$. Bei $D=0$ ist daher $\delta=1$, und Satz A schließt 5-4b und 5-6b mit $D=0$ aus. Die linearen Modelle A und B der Sternprofildatei haben genau die Gestalt (M) auf der Ebene der $F_i$ ($F_i(y_j)=\delta_{ij}p_1$); der Widerspruch entsteht erst durch (SN), also durch die diagonale Struktur.

## 5. Satz B: ρ = 3, δ = 1, gemeinsamer Kern der Dimension 1

**[hergeleitet] Satz B.** Die generische Scheibe einer Zerlegung von $\langle4,2,5\rangle$ (beliebige Länge, beliebiger Körper) kann nicht zugleich $\rho=3$, $\dim D=1$ und $\delta_x=1$ für generisches $x$ haben.

*Herleitung.* Angenommen doch. Dann ist $\mathfrak M(X)=F\mu_D$ eindimensional, und es gelten (R) und (QS) für $\mu_D$. Geometrische Aussagen werden über $\bar F$ gelesen; die Dimensionen ändern sich dabei nicht.

**(B1) Genau eine Hyperebene pro Ebene.** Für eine generische Ebene $P_2$ ist $\mathfrak M(P_2)$ zweidimensional und enthält $\mu_D$. Die Form $(X/P_2)\times(\mathfrak M(P_2)/F\mu_D)\to F$ wie in (A1) ist eine $2\times1$-Form und nicht null, sonst wäre $\mathfrak M(P_2)\subseteq\mathfrak M(X)$. Ihr linker Kern ist eine Gerade. Also gibt es in $\mathbb P(P_2^\perp)$ genau ein $\xi$ mit $\mathfrak M(\ker\xi)=\mathfrak M(P_2)$; für alle anderen ist $\mathfrak M(\ker\xi)=F\mu_D$.

**(B2) Eine feste Ebene von Hyperebenen.** Die Menge $\mathcal S=\{\xi\in\mathbb P(X^*):\dim\mathfrak M(\ker\xi)\ge2\}$ ist abgeschlossen und trifft nach (B1) eine generische Gerade in genau einem Punkt. Ihre zweidimensionalen Komponenten bilden eine reduzierte Fläche; eine generische Gerade trifft sie in so vielen verschiedenen Punkten, wie ihr Grad angibt, und verfehlt alle kleineren Komponenten. Also enthält $\mathcal S$ genau eine Ebene $\Pi=\mathbb P(x_\infty^\perp)$ mit einem festen $x_\infty\in X$, und für generisches $\xi\in\Pi$ ist $\dim\mathfrak M(\ker\xi)=2$.

**(B3) Die Richtung $x_\infty$ hat kleinen Rang.** Sei $x_0$ generisch, $P_2^\infty=\langle x_0,x_\infty\rangle$ und $s=\operatorname{rk}F_{x_\infty}$, also $\dim\mathfrak M(P_2^\infty)=5-s$. Die Formen $\xi\in(P_2^\infty)^\perp$ bilden eine generische Gerade von $\Pi$. Wäre $\dim\mathfrak M(P_2^\infty)=2$, so wäre $\mathfrak M(\ker\xi)=\mathfrak M(P_2^\infty)$ für zwei verschiedene solche $\xi,\xi'$, also $\mathfrak M(P_2^\infty)\subseteq\mathfrak M(\ker\xi+\ker\xi')=\mathfrak M(X)$. Somit $s\le2$. Andererseits ist $s\ge1$: Bei $s=0$ wäre $b(Y)$ unter dem Diagonaloperator $g=a(x_\infty)\oslash a(x_0)$ stabil und enthielte einen Eigenvektor $b(y)$, also $(a(x_\infty)-\lambda a(x_0))\odot b(y)=0$ gegen (SN).

**(B4) Fall $s=1$: eine Quadrik durch die aktiven Punkte.** Setze $\mathcal B=b(Y)$; es ist $\dim(\mathcal B+g\mathcal B)=6$. Mit $\mathcal B_0=\mathcal B$ und $\mathcal B_j=\{\beta\in\mathcal B_{j-1}:g\beta\in\mathcal B_{j-1}\}$ ist $\dim\mathcal B_1=4$, und weil $\beta\mapsto g\beta\bmod\mathcal B_{j-1}$ von $\mathcal B_{j-1}$ nach $\mathcal B_{j-2}/\mathcal B_{j-1}$ Rang höchstens 1 hat, ist $\dim\mathcal B_j\ge5-j$. Für $0\ne w\in\mathcal B_4$ liegen $w,gw,g^2w,g^3w,g^4w$ in $\mathcal B$. Sie sind unabhängig, sonst gäbe es einen $g$-stabilen Teilraum von $\mathcal B$ und wieder einen Eigenvektor gegen (SN). Also

$$
b(Y)=w\odot\langle1,g,g^2,g^3,g^4\rangle .
$$

Für jedes $x$ ist $\mu_D\odot a(x)\in b(Y)$, also $\mu_D\odot a(x)=w\odot p_x(g)$ mit einem Polynom $p_x$ vom Grad höchstens 4, linear in $x$ wählbar. Die zehn Produkte $p_{e_i}p_{e_j}$ haben Grad höchstens 8 und sind deshalb linear abhängig: Es gibt eine quadratische Form $q\ne0$ mit $q(p_{e_1},\dots,p_{e_4})=0$. Für jedes aktive $t$ ist $A_t$ proportional zu $(p_{e_i}(g_t))_i$, also $q(A_t)=0$. Das widerspricht (QS).

**(B5) Fall $s=2$: eine nicht ausgeartete Paarung.** Jetzt ist $\mathfrak M(P_2^\infty)$ dreidimensional. Für $x'\in X/P_2^\infty$ betrachte

$$
\varphi_{x'}:\ \mathfrak M(P_2^\infty)/F\mu_D\to F^r/b(Y),\qquad\mu\mapsto\mu\odot a(x')\bmod b(Y).
$$

Der Kern ist $\mathfrak M(P_2^\infty+Fx')/F\mu_D$, nach (B2) für generisches $x'$ eindimensional. Die $\varphi_{x'}$ bilden also eine lineare Familie von Abbildungen aus einem zweidimensionalen Raum, alle vom Rang höchstens 1. Eine solche Familie hat einen gemeinsamen Kernvektor oder eine gemeinsame Bildgerade. Ein gemeinsamer Kernvektor läge in $\mathfrak M(X)/F\mu_D=0$. Also gibt es eine gemeinsame Bildgerade, die Paarung $(X/P_2^\infty)\times(\mathfrak M(P_2^\infty)/F\mu_D)\to F$ ist eine nicht ausgeartete $2\times2$-Form, und $\xi\mapsto\mathfrak M(\ker\xi)/F\mu_D$ ist ein projektiver Isomorphismus von $\mathbb P((P_2^\infty)^\perp)$ auf $\mathbb P(\mathfrak M(P_2^\infty)/F\mu_D)$.

**(B6) Linearität auf $\Pi$.** Die Geraden $\mathbb P((P_2^\infty)^\perp)$ zu generischem $x_0$ sind die generischen Geraden von $\Pi$. Nach Lemma 2.2 gibt es eine lineare Abbildung $\bar M:x_\infty^\perp\to F^r/F\mu_D$ mit $\mathfrak M(\ker\xi)/F\mu_D=F\,\bar M(\xi)$ für generisches $\xi\in x_\infty^\perp$. Sie ist injektiv: Nach (B5) ist sie es auf generischen Ebenen von $x_\infty^\perp$, und aus $\bar M(\xi_1)=0$, $\xi_1\ne0$, folgte für generisches $\xi$ die Gleichheit $\mathfrak M(\ker\xi)=\mathfrak M(\ker(\xi+\xi_1))$ zweier zweidimensionaler Räume, die dann in $\mathfrak M(X)$ lägen.

**(B7) Schluss.** Sei $M:x_\infty^\perp\to F^r$ eine lineare Hochhebung von $\bar M$ und $\widehat{\mathfrak M}=M(x_\infty^\perp)+F\mu_D$, von Dimension 4. Wie in (A2) gilt $M(\xi)\odot a(x)\in b(Y)$ für $\xi\in x_\infty^\perp$, $x\in\ker\xi$. Lemma 2.3 mit $V'=x_\infty^\perp$ gibt $M(\xi)\odot a(x)\in b(Y)+\xi(x)\vartheta$, und $\mu_D\odot a(X)\subseteq b(Y)$. Satz Z verlangt $\dim\widehat{\mathfrak M}\le3$. Widerspruch. $\square$

**[hergeleitet] Anwendung.** Bei Länge 31, $\rho=3$ und $\dim D=1$ ist $\delta=1$ (wie in §4: $\delta\le1$, und $\delta=0$ gäbe $\dim D=2$). Satz B schließt 5-4b mit $\dim D=1$ aus und, unabhängig von der älteren Transfernotiz, 5-6b mit $\dim D=1$.

## 6. Satz C: gemeinsamer Kern und l = 6 (enthält 5-7)

**[hergeleitet] Satz C.** Die generische Scheibe einer Zerlegung von $\langle4,2,5\rangle$ der Länge 31 kann nicht zugleich $\dim D\ge1$ und $l=6$ haben.

*Herleitung.* Nach der Dreierkette ist $\dim D=1$. Sei $\mu$, $E$ wie in §1, also $b(Ex)=\mu\odot a(x)$ und $D=F\cdot Ex_0$.

**(C1) Der Quadrikenraum ist voll.** Setze $\mathfrak Q=\Psi(X,EX)=\langle\mu\odot a(x)\odot a(x')\rangle\subseteq P:=\langle\Psi(X,Y)\rangle$. Nach (QS) ist $\operatorname{Sym}^2X\to\mathfrak Q$, $xx'\mapsto\mu\odot a(x)\odot a(x')$, ein Isomorphismus; $\dim\mathfrak Q=10$.

**(C2) Die fünfte Richtung.** Wähle $y'\in Y\setminus EX$, $\beta=b(y')$. Dann $P=\mathfrak Q+a(X)\odot\beta$, und $\dim P=5+l=11=\dim\ker W$. Also ist $P=\ker W$, und $X'=\{x:a(x)\odot\beta\in\mathfrak Q\}$ ist dreidimensional. Für $x\in X'$ gibt es genau ein $q_x\in\operatorname{Sym}^2X$ mit $a(x)\odot\beta=\mu\odot q_x(a)$, linear in $x$. $X'$ hängt nicht von $x_0$ ab ($\mu$ ist bis auf einen Skalar eindeutig, $EX=b^{-1}(\mu\odot a(X))$ ebenso, und $y'$ zählt nur modulo $EX$). Ein generisches $x_0$ liegt daher nicht in $X'$.

**(C3) Der Quotient.** Es ist $J=\mu\odot a(x_0)\odot a(X)\ \oplus\ F\,a(x_0)\odot\beta$ und $\ker W=\mathfrak Q\oplus F\,a(x_0)\odot\beta$. Mit $\bar X=X/Fx_0$ und den Bildern $\bar x_1,\bar x_2,\bar x_3$ der Basisvektoren folgt

$$
Q=\ker W/J\ \cong\ \operatorname{Sym}^2X/(x_0\cdot X)=\operatorname{Sym}^2\bar X ,
$$

und unter dieser Identifikation

$$
F_i(Ex)=\bar x_i\,\bar x,\qquad F_i(y')=\bar q_i ,
$$

wobei $\bar q_i$ die Klasse von $q_{x_i-c_ix_0}$ ist ($c_i$ so, dass $x_i-c_ix_0\in X'$). Auf $Y/D\cong\bar X\oplus F\bar y'$ sind die $F_i$ damit vollständig durch die lineare Abbildung $\bar q:\bar X\to\operatorname{Sym}^2\bar X$ beschrieben.

**(C4) Der Rang von $H$.** Für $c_{ij}=Ew_{ij}+s_{ij}y'$ ist $H$ die Summe aus dem Koszul-Differential

$$
\Lambda^2\bar X\otimes\bar X\to\bar X\otimes\operatorname{Sym}^2\bar X,\qquad e_i\wedge e_j\otimes\bar w\mapsto e_i\otimes\bar x_j\bar w-e_j\otimes\bar x_i\bar w,
$$

und dem Anteil der $s_{ij}$. Das Koszul-Differential hat Rang $9-1=8$, und sein Kokern ist über die Multiplikation $e_i\otimes q\mapsto\bar x_iq$ gleich $\operatorname{Sym}^3\bar X$ (Exaktheit des Koszul-Komplexes, in jeder Charakteristik). Das Bild von $s_{ij}$ im Kokern ist der Minor $M_{ij}=\bar x_i\bar q_j-\bar x_j\bar q_i$ der Matrix $\begin{pmatrix}\bar x_1&\bar x_2&\bar x_3\\\bar q_1&\bar q_2&\bar q_3\end{pmatrix}$. Also

$$
h=8+\dim\langle M_{12},M_{13},M_{23}\rangle .
$$

**(C5) Rang 9 kommt nicht vor.** Es gilt identisch $\bar x_1M_{23}-\bar x_2M_{13}+\bar x_3M_{12}=0$ (Determinante mit zwei gleichen Zeilen). Wären alle drei Minoren Vielfache $\gamma_{ij}C$ einer Kubik $C\ne0$, nicht alle $\gamma_{ij}=0$, so wäre $(\gamma_{23}\bar x_1-\gamma_{13}\bar x_2+\gamma_{12}\bar x_3)\,C=0$ im Polynomring, also $C=0$. Somit $h\in\{8,10,11\}$.

**(C6) Schluss.** $h\ge10$ widerspricht Yangs (1), $h\le l+3=9$. Bei $h=8$ verschwinden alle Minoren; dann teilt $\bar x_i$ die Form $\bar q_i$, und $\bar q_i=\bar x_i\bar v$ mit einem gemeinsamen $\bar v$. Dann liegt $y'-Ev$ in $D$, aber nicht in $F\cdot Ex_0$, also $\dim D\ge2$ gegen die Dreierkette. $\square$

**[hergeleitet] Anwendung auf 5-7.** In 5-7 ist $\rho=4$, $\delta=0$, also $D=N_x$ eindimensional, und $l=6$. Satz C schließt das Profil aus. Er trifft auch 5-6b mit $\dim D=1$.

**[übernommen / hergeleitet] 6.4 Abgleich mit der Übergabe.** Die Übergabe §2.2 nennt die Zahl $b$ der unabhängigen homogenen quadratischen Produkte modulo $J$. Im Absatz zum älteren Zweig 5-6 vermerkt sie, dass der Zweig $b=6$ „an der Koszul-Relation der drei kubischen Komponenten (Rang 1 wäre unmöglich)“ scheitert; das ist (C5). Für 5-7 arbeitet Transfer T mit Rang 3 dieser Produkte, also mit drei quadratischen Relationen $f(a)w=\ell(a)w$. In der Sprache hier sind das drei Quadriken durch die aktiven Punkte. Genau diese verbietet (QS), und (C1)–(C3) zeigen, dass (QS) bei $l=6$ den Wert $b=6$ erzwingt. Nach meinem Lesestand steht diese Kombination in keiner der gelesenen Dateien; für Kern höchstens 1 erscheint der Quadrikenschluss dort und in der Aufgabenstellung nur als Zählung, die nicht reicht. Wer Satz C liest, sollte deshalb zuerst kontrollieren, ob ich Transfer T und (QS) richtig aufeinander beziehe.

## 7. Fallbilanz

**[hergeleitet]** Zuordnung der neun Zahlenprofile bei Länge 31. „übernommen“ heißt: Ausschluss aus den genannten Repo-Dateien, hier nicht neu hergeleitet.

| Profil | $(\rho,l,h,\delta)$ | $\dim D$ | Ausschluss |
|---|---|---:|---|
| 5-1, 5-2, 5-3, 5-4a, 5-5 | $\delta=0$, $\rho=3$ | 2 | Dreierkette (übernommen) |
| 5-6a | $(3,6,9,0)$ | 2 | Koszul-Bedingung (übernommen); auch Dreierkette |
| 5-4b | $(3,5,8,1)$ | 0 | Satz A |
| 5-4b | $(3,5,8,1)$ | 1 | Satz B |
| 5-6b | $(3,6,9,1)$ | 0 | Satz A |
| 5-6b | $(3,6,9,1)$ | 1 | Satz B; unabhängig davon Satz C |
| 5-7 | $(4,6,9,0)$ | 1 | Satz C |

**[offen]** Die Zeilen stehen und fallen mit den Eingängen aus §1. Ich habe (SN), (R), (QS), die Sternabschätzung und die Profilaufzählung nachgerechnet und Yangs Gleichung (1) am Quelltext gelesen, aber weder Yangs Beweis noch die Dreierkette Zeile für Zeile neu hergeleitet.

## 8. Rechenkontrollen

**[hergeleitet]** Alle Rechnungen exakt modulo einer Primzahl, jede unter einer Minute. Die Skripte liegen nicht im Repo; das kürzeste steht im Anhang.

1. **Koszul-Rang (C4)–(C5).** Für die Abbildungen $F_i:\bar X\oplus F\to\operatorname{Sym}^2\bar X$ aus (C3) wurde der Rang von $H$ über GF(2) für alle $2^{18}$ Wahlen von $\bar q$ berechnet: Rang 8 in 8 Fällen (genau die $\bar q_i=\bar x_i\bar v$), Rang 10 in 3528, Rang 11 in 258608 Fällen. Über GF(3), GF(5), GF(7), GF(101) je 40000 Zufallswahlen verschiedener Dichte: nur die Ränge 8, 10, 11.
2. **(R) und (QS) an echten Verfahren.** Für die Hopcroft-Kerr-Verfahren $\langle3,2,5\rangle$, $\langle3,2,7\rangle$, $\langle3,2,8\rangle$ aus `verfahren/` (sie haben $\dim D=1$) an je zwei zufälligen Stellen $z$ modulo $2^{31}-1$: $\dim\mathfrak M(X)=1$; $E$ hat Rang 3; (R) gilt auf allen Basispaaren, mit der exakten Ableitung von $\mu$ nach $z$ (implizites Differenzieren des linearen Systems); $\dim\mu\odot\operatorname{Sym}^2(a)=6$, also keine Quadrik durch die aktiven Punkte.
3. **Profile echter Verfahren.** Das 32er-Verfahren (umgerechnet nach $\langle4,2,5\rangle$, Brent-Gleichungen über $\mathbb Z[1/2]$ exakt erfüllt) hat $(\rho,l,h)=(5,7,13)$, $D=0$. Unter allen verfügbaren Verfahren und ihren direkten Summen und Transponierten (Formate $\langle3,2,m\rangle$, $\langle4,2,m\rangle$, $\langle m,2,3\rangle$, $\langle5,2,4\rangle$) hat keines $\delta=1$ bei $\dim N_x=n-2$. Die Sätze A und B lassen sich deshalb an echten Daten weder stützen noch erschüttern.
4. **Synthetische Diagonalmodelle für (A1)–(A4) und (B1)–(B2).** $n=4$, $r=60$ zufällige Punkte $A_t$, $C_t$, $M(\xi)_t=\xi(C_t)$, $b(Y)$ der Spann der spurfreien Produkte ($m=15$). Modell 1: Profil $\dim N_x=2$, $\delta=1$, $D=0$; für zufällige $\xi$ ist $\dim\mathfrak M(\ker\xi)=1$ und $M(\xi)$ liegt darin. Modell 2 (zusätzlich ein $\mu_D$, $M$ nur auf $x_\infty^\perp$): $\dim D=1$; $\dim\mathfrak M(\ker\xi)=2$ für $\xi(x_\infty)=0$ und $=1$ sonst. Diese Modelle erfüllen (SN) nicht nachweislich und testen nur die linearen Schritte vor Satz Z.

**[offen]** Satz Z selbst ist nicht numerisch getestet; er ist ein reines Schlussargument. Die Momentenmodell-Rechnung in §3 zeigt nur, dass die Schranke dort angenommen wird.

## 9. Was nicht trug

**[hergeleitet]** Kurz, damit es niemand wiederholt. Ich habe dafür keine Dateien unter `versuche/` angelegt, weil der Auftrag genau eine Datei vorsieht.

- **Ableiten von Relationen zwischen Produkten.** Jede Relation $\sum_i\Psi(x_i,y_i)=0$ liefert nach Ableiten und Anwenden von $W$ nur $0=0$; so auch die Relation $a(x)\odot\beta=\mu\odot q_x(a)$ aus (C2). Neue Information geben nur Multiplikatorgleichungen $b(Ex)=\mu\odot a(x)$, also Elemente von Transporterräumen. Das war der Anlass für §2.
- **Transponierte Seite.** Für 5-7 hat die Scheibe von $\langle5,2,4\rangle$ in meiner Rechnung $\rho'=4$ und $D'=0$; Yangs Ungleichung lässt dort Spielraum und gibt keinen Widerspruch.
- **Gradbilanz in $z$.** Die Kerne der Scheibe als Bündel auf der $z$-Geraden zu lesen, gibt Gradschranken, aus denen ich nichts Verwertbares gezogen habe.
- **Sättigungsargumente.** Nach meiner Lesart sehen Argumente im Stil von Yangs Lemma 10 nur das $(1,1)$-Ideal der Punkte $(A_t,B_t)$ nach Lokalisierung an $a(x_0)$ und nutzen Reduziertheit (verschiedene Punkte, volle Träger) nicht. (R) und (SN) nutzen sie; alle drei Sätze hier hängen an genau diesen beiden.

## 10. Offen, und was ein Prüfer zuerst kontrollieren sollte

**[offen] Offen bleibt:**

1. Die unabhängige Gegenlese der §§2–6. Nichts davon ist formalisiert.
2. Die Eingänge aus §1, soweit hier nur übernommen: Yangs Satz 2, Lemma 14 und Gleichung (1); die Dreierkette für $\dim D\ge2$.
3. Profile mit $\rho=3$ und $\delta\ge2$ schließt bei Länge 31 nur die Sternabschätzung aus; die Sätze A und B sagen über sie nichts. Für eine von der Länge unabhängige Aussage fehlt dieser Fall.
4. Andere Formate. Satz Z gilt für alle $n\ge3$. Die Schritte (A1)–(A4) sollten für $n\ge4$ und $\dim N_x=n-2$, $\delta=1$, $D=0$ ein $\widehat{\mathfrak M}$ der Dimension $n$ liefern, also einen Widerspruch für $m\le2n-3$; das ist nicht ausgeführt. Für $\langle4,2,m\rangle$, $m\ge6$, gibt Satz Z allein nichts.
5. Ob es irgendein echtes Verfahren mit einer Teilsymmetrie auf Hyperebenen gibt, an dem man (M) an Daten sehen könnte.

**[hergeleitet] Reihenfolge für die Kontrolle.** Vom kürzesten und folgenreichsten Schritt zum längsten:

1. **Satz C, (C1)–(C3).** Stimmt $Q\cong\operatorname{Sym}^2\bar X$? Dafür braucht man genau: (QS) für den einen Multiplikator $\mu$; $\dim P=11$ bei $l=6$; $x_0\notin X'$. Danach sind (C4)–(C5) reine lineare Algebra (Rechenkontrolle 1). Dazu der Abgleich 6.4 mit Transfer T.
2. **Satz Z, (Z2), (Z4), (Z5).** Jeder dieser Schritte benutzt (SN) über $\bar F$ für Vektoren, die erst durch den Nullteiler entstehen. Zu kontrollieren: die Kontrolle von (SN) über $\bar F$ in §1; in (Z2) der Schluss von $a(x^*)\odot b(y_x)=0$ auf $y_x=0$; in (Z4) der Fall proportionaler $\xi$; in (Z5) die drei Unterfälle. Dazu Lemma 2.4.
3. **Lemma 2.2 und seine beiden Anwendungen (A2), (B6).** Ist $\xi\mapsto\mathfrak M(\ker\xi)$ wirklich eine rationale Abbildung, und sind die benutzten Geraden generisch in $\mathbb P(X^*)$ beziehungsweise in $\Pi$?
4. **Satz B, (B2)–(B5).** Der Schluss von „eine generische Gerade trifft $\mathcal S$ einmal“ auf eine Ebene; die Fallunterscheidung $s\in\{1,2\}$; in (B4) das Kettenlemma und die Gradzählung $10>9$; in (B5) die Alternative gemeinsamer Kern oder gemeinsames Bild.
5. **Die Zuordnung in §7.** Insbesondere: $\delta$ der Profiltabelle ist das $\delta_x$ der generischen Richtung, und $\delta=0$ erzwingt $N_x\subseteq D$.

**[offen]** Kein Status, keine Prioritätsaussage, keine Einreichung. Über Übernahme, Prüfung und alles Weitere entscheidet Justus.

## Anhang: Rechenkontrolle 1

```python
# Rank of the skew augmentation H for F_i : Xbar + F y' -> Sym^2(Xbar),
# F_i(xbar_j) = xbar_i * xbar_j, F_i(y') = qbar_i.  Expected ranks: 8, 10, 11 (never 9).
def rank_mod(M, p):
    M = [[v % p for v in row] for row in M]
    r, rows, cols = 0, len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], p - 2, p)
        M[r] = [(v * iv) % p for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r

mon = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]   # basis of Sym^2(Xbar)
idx = {m: k for k, m in enumerate(mon)}

def prod(i, j):
    v = [0] * 6
    v[idx[tuple(sorted((i, j)))]] = 1
    return v

def hrank(q, p):
    F = []
    for i in range(3):
        cols = [prod(i, j) for j in range(3)] + [list(q[i])]
        F.append([[cols[c][r] for c in range(4)] for r in range(6)])
    Z = [[0] * 4 for _ in range(6)]
    neg = lambda A: [[-v for v in row] for row in A]
    # H(u, v, w) = (F2 u + F3 v, -F1 u + F3 w, -F1 v - F2 w)
    blocks = [[F[1], F[2], Z], [neg(F[0]), Z, F[2]], [Z, neg(F[0]), neg(F[1])]]
    return rank_mod([b[0][r] + b[1][r] + b[2][r] for b in blocks for r in range(6)], p)

count = {}
for bits in range(1 << 18):                              # all qbar over GF(2)
    q = [[(bits >> (6 * i + k)) & 1 for k in range(6)] for i in range(3)]
    h = hrank(q, 2)
    count[h] = count.get(h, 0) + 1
print(sorted(count.items()))                             # [(8, 8), (10, 3528), (11, 258608)]
```
