Außerhalb der Stufen, ungeprüft, kein Status.

# Stapleton + 2: determinantielles Dualrestbudget und eine unendliche Formatfamilie

15. Dezember 2026. Nur lesend. Lesestand: [`fd41949fc6487404c5564b9aac3fbd6d3ffb2025`](https://github.com/Justus42/matmul-rank-n2m/tree/fd41949fc6487404c5564b9aac3fbd6d3ffb2025), Kopf von `main` beim Abruf.

## 0. Ergebnis

**hergeleitet (Beweisentwurf, relativ zum gegengelesenen S+1-Eingang).** Für jeden Körper K gilt

$$ R_K(\langle n,p,m\rangle)\ge (n+p)m+n \tag{S+2-Teil} $$

in folgenden Bereichen:

- $m\ge n\ge6$, $\lfloor (n-1)/2\rfloor+3\le p\le n$;
- $n=p=5$, $m\ge5$.

Insbesondere erhält man $R_K(\langle n,n,m\rangle)\ge 2nm+n$ für alle $m\ge n\ge5$. Das ist die optimal orientierte Aussage für diese Formate, nicht ein Gewinn durch eine ungünstige Orientierung. Beispielsweise ergibt sich $R_K(\langle5,5,10\rangle)\ge105$ statt 104 aus S+1 und 103 aus Stapletons angegebener Formel. Der Beweis benutzt keinen der Kleinformatwerte von Peng–Wu als Eingang.

**hergeleitet (weiteres Teilergebnis).** Am unmittelbar benachbarten Rand $n=d+1$, $p=d/2+2$, $d\ge6$ gerade, $m\ge n$, bleibt nach den neuen notwendigen Bedingungen genau ein äußeres Profil $(\rho,\delta,q,k,h,j-m)$ übrig, siehe §5.1. Es wird nicht ausgeschlossen.

**offen.** Der allgemeine Satz S+2 ist nicht bewiesen. Insbesondere werden weder die ganze Familie $p=3$ noch $n=p=4$ geschlossen. §5 beschreibt die übrigen notwendigen Profile durch einen charakteristikunabhängigen Ungleichungsfilter (für gegebene n,p,m eine endliche Liste). Keine behauptete Existenz einer Zerlegung aus einem numerisch zulässigen Profil. Keine Lean-Formalisierung und keine unabhängige Gegenlesung dieses Berichts.

## 1. Eingänge und Normalform

**übernommen (Quellen am obigen Lesestand).**

- `erkundung/format-npm/auftrag-chatgpt-stapleton-plus-zwei.md`.
- `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, §§3–7, im Folgenden S1; die Nummern (1)–(13) beziehen sich darauf.
- `erkundung/format-npm/opus-gegenlesung-stapleton-plus-eins.md`, insbesondere §§2–6: trägt für den S1-Beweis. Das Urteil ist kein formaler Status.
- `erkundung/n2n/chatgpt-4215-letztes-profil.md`, §3, und `erkundung/n2n/opus-gegenlesung-4215.md`, Prüfpunkte 1–2: (HK) und Mehrkernschranke auf dem inneren Kern für n=4. Der Transfer auf allgemeines n wird in §5.2 unten hergeleitet.
- `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`, insbesondere §§1–3, zum Vergleich, nicht als Beweisgrundlage.

**übernommen (S1, §§3–5).** Setze $a=p-1$, $d=n-1$, $b=am$, $F=K(z_1,\ldots,z_a)$, $X=F^n$, $Y=F^m$, $U=Y^a$. Wir betrachten die nächste Länge

$$r=(n+p)m+d.$$

Im Geltungsbereich von S1 ist jede kürzere Länge bereits ausgeschlossen. Im Widerspruchsbeweis kann daher eine minimale Zerlegung dieser Länge angesetzt werden, mit nichtnull Faktoren. Die SN-Normalform liefert die Koordinatenräume $\mathcal A=q_X$ mit $1\in\mathcal A$, den injektiven Eingabecode $B=B(U)$ und den surjektiven Ausgabekanal $\widehat W$. Dabei $\dim B=b$, $P=\mathcal A B\subset\mathcal K=\ker\widehat W$, $\dim\mathcal K=b+m+d$. Alle Produkte von Koordinatenräumen sind Hadamard-Produkte mit anschließender linearer Spannbildung.

Für $x\ne0,\eta\ne0$ gilt $q_x B_\eta\ne0$, auch nach jeder Skalarerweiterung von F (SN). Die generische Wahl der inneren Zeile erfolgt über F, nicht über dessen algebraischem Abschluss. Ableitungen in S1 werden nur über F benutzt.

Setze $l=\dim(P/B)$, $F_i:\eta\mapsto q_{x_i}B_\eta\bmod B$ für eine Basis $x_0,\ldots,x_d$, $q_{x_0}=1$, und $\rho=\mathrm{rk} F_1=\max_x\mathrm{rk} F_x$. Der äußere Kern $D_R=\bigcap_i\ker F_i$ hat Dimension s, $k=b-s$, $U'=U/D_R$, $f_i:U'\to P/B$. Ferner $I=\operatorname{im} f_1$, $N=\ker f_1$, $\delta=\dim\sum_{i\ge2}f_i(N)$, $q=l-\rho$. Das Zeichen q ist hier **keine Feldordnung**. Die alternierende Augmentation H hat Rang h. Der Dualraum R aus S1 §4.3 hat Dimension j und liegt in $(X\otimes Y)^*$; $R^{\oplus a}\subset\operatorname{row} M$ für $M(x\otimes\eta)=q_x B_\eta$.

**übernommen (S1 (1), (2), (4)–(8), (10)).**

$$\rho\ge d,\quad \rho\le k\le\rho+(d-1)\delta,\qquad
h\ge(d-1)\rho+\delta+\tfrac{d-2}{2}q,$$
$$j\ge m-d^2+h,\qquad B_*=b+l-aj\ge0,$$
$$j+B_*\ge m+d+a-1\quad(j\le m+d-1),$$
$$s\ge2\Longrightarrow k\ge2d-1.$$

S1 (9) und §5.1 geben außerdem die gewichtete Quadrikeninjektivität für jeden nichtnullen Vektor $\eta\in D_R$, in jeder Charakteristik. S1 §5.2 gibt die Zweikernbarriere, ebenfalls für jeden zweidimensionalen Teilraum von $D_R$. Die zugrundeliegenden Beweise werden nicht nochmals vollständig gegengelesen.

## 2. Ansatz I: Profilbudget und determinantieller Dualrest

### 2.1 Was wird aus (12), (13), (7), (8)?

**hergeleitet.** Schreibe $u=\rho-d\ge0$, $w=j-m$, $L=a(d-1)-1$ und $C=a(d-2)/2-1$. Dann lautet (12) bei $e=d$:

$$Lu+a\delta+Cq\le d(a+1). \tag{12+}$$

Denn $ad^2-Ld=d(a+1)$. Gegenüber dem S1-Gleichheitsfall ist das Restbudget bei $u=0$ nicht mehr d, sondern $d(a+1)$. (13) darf also nicht unverändert weiterbenutzt werden. Die Sonderkonstellation $(d,a)=(3,2)$ hat $C=0$; hier begrenzt (12+) q überhaupt nicht. Stets gilt $l=d+u+q\le m+d$ aus $P\subset\mathcal K$.

**hergeleitet.** (4), (6), (7), (8) in der neuen Länge entsprechen insbesondere

$$h-d^2\le w\le\lfloor l/a\rfloor,\qquad B_*=l-aw,$$
$$ l\ge d+a-1+(a-1)w\quad(w\le d-1),\tag{G1}$$
$$ l\ge ad\quad(w\ge d).$$

Im ersten Zweig ergibt Einsetzen des Sternbudgets die explizite Spielraumgrenze

$$[(a-1)(d-1)-1]u+(a-1)\delta+
[(a-1)(d-2)/2-1]q\le(a-1)(d-1).\tag{G-alt}$$

Diese rechte Seite ist zu groß für den direkten S1-Ausschluss. Der zweite Zweig bleibt außerhalb der unten bewiesenen Familie grundsätzlich möglich. Die schärfere Geometrie im nächsten Abschnitt benutzt dieselbe Mehrschnitt-Inklusion, aber nicht nur die Faser aus proportionalen $y_i$.

### 2.2 Lemma (DG): determinantieller Mehrschnitt

**hergeleitet (neues Lemma).** In der S1-Normalform sei $v$ eine ganze Zahl mit

$$1\le v\le m,\qquad w+v\ge0,\qquad c=v(w+v)\le d.$$

Dann gilt

$$\boxed{\quad l\ge d+(a-v)(w+v).\quad} \tag{DG}$$

**Beweis.** Arbeite für diesen Schritt über einem algebraischen Abschluss $\overline F$ von F. Wähle eine Basis $r_1,\ldots,r_j$ von R. Für $x\in X$ definiere die lineare Auswertungsmatrix

$$T(x):Y\longrightarrow\overline F^{\,j},\qquad y\longmapsto(r_\nu(x\otimes y))_{\nu=1}^j.$$

Ihre Einträge hängen linear und homogen von x ab. Die Bedingung $\dim\ker T(x)\ge v$ ist $\operatorname{rk}T(x)\le m-v$. Im Raum der $j\times m$-Matrizen hat die entsprechende Determinantenvarietät Kodimension

$$ (j-(m-v))(m-(m-v))=v(w+v)=c. $$

Hier ist $0\le m-v\le j$ gerade wegen der Voraussetzungen; der Fall $c=0$ ist erlaubt. Die Formel für die Kodimension folgt beispielsweise durch Parametrisierung des Rang-$m-v$-Stratums: Wahl seines Bildraums und einer surjektiven Abbildung darauf ergibt Dimension $(m-v)(j+m-(m-v))$. Der Abschluss ist die Rang-höchstens-Varietät. Für $m-v=0$ ist sie der Nullpunkt, und für $m-v=j$ der ganze Matrizenraum.

Der Urbildkegel unter der linearen Abbildung $x\mapsto T(x)$ hat Dimension mindestens $d+1-c$. Dies benötigt keine generische Auswertungsmatrix: Schneide den Graphen der linearen Abbildung im affinen Raum $X\times\operatorname{Mat}_{j,m}$ mit $X\times\{T:\operatorname{rk}T\le m-v\}$. Der Schnitt enthält den Ursprung. Der affine Dimensionssatz ergibt die genannte untere Dimension; der Schnitt ist isomorph zum Urbildkegel. Damit ist der projektive Rangabfallort $Z_v\subset\mathbb P(X)$ nichtleer, mit einer Komponente der Dimension mindestens $d-c$. Der Schluss gilt auch wenn $x\mapsto T(x)$ nicht injektiv ist.

Über jedem $[x]\in Z_v$ liegt die projektive Faser

$$\mathbb P\big((\ker T(x))^{\oplus a}\big)$$

von Dimension mindestens $av-1$. Betrachte die abgeschlossene Inzidenz in $\mathbb P(X)\times\mathbb P(U)$, gegeben durch $[x]\in Z_v$ und $T(x)y_i=0$ für alle Komponenten $\eta=(y_i)$. Über einer dichten offenen Menge einer Komponente von $Z_v$ ist der Rang konstant und der Kern ein Vektorbündel. Die Inzidenz (bzw. der Abschluss dieser offenen Bündelkomponente) hat daher Dimension mindestens $d-c+av-1$. Die Segre-Einbettung in $\mathbb P(X\otimes U)$ bewahrt diese Dimension. Auf ihrem Bild verschwindet $R^{\oplus a}$ vollständig.

Ergänzt man eine Basis von $R^{\oplus a}$ zu einer Basis von $\operatorname{row}M$, bleiben $B_*$ Linearformen. Sie dürfen auf dieser projektiven Varietät keinen gemeinsamen Nullpunkt haben, da ein solcher Punkt ein nichtnuller zerlegbarer Tensor im Kern von M wäre, im Widerspruch zu (SN) nach Skalarerweiterung. Der projektive Dimensionssatz liefert deshalb

$$ B_*\ge d-c+av. $$

Setze $B_*=l-aw$, $c=v(w+v)$ ein, und (DG) folgt. □

**hergeleitet (Vergleich).** Für $w\ge0$, $v=1$, liefert DG genau (G1), sofern $w+1\le d$. Für negatives w ist das ganze Bündel der nicht unbedingt proportionalen $y_i$ entscheidend. Speziell $v=1-w$ mit $w\le0$ liefert $c=1-w$ und $l\ge d+a+w-1$. Es ist nicht zulässig, diese Wahl über $c>d$ hinweg zu verwenden. Der Dimensionsbeweis ist charakteristikfrei, und es wird über $\overline F$ nicht differenziert.

### 2.3 Ein kompakter neuer Filter im optimal orientierten Bereich

**hergeleitet.** Im Folgenden $m\ge n=d+1$, $2\le a\le d$. Zunächst ist stets $w\ge-d$ durch $h\ge(d-1)d$. Wäre $w=-d$, müssten $\rho=d$, $\delta=q=0$ und $h=d(d-1)$ gelten. Dann $k=d$, $s=am-d\ge2$, im Widerspruch zu (10). Also

$$ w\ge1-d. \tag{W}$$

Falls zusätzlich $l<ad$, ist $w\le d-1$. Für $1-d\le w\le0$ wählen wir $v=1-w\le d<m$, für $0\le w\le d-1$ wählen wir $v=1$. Beide Fälle von DG implizieren

$$ l\ge d+a+w-1. \tag{G+}$$

Im zweiten Fall folgt dies aus $d+(a-1)(w+1)\ge d+a+w-1$. Kombiniert mit $w\ge -d+(d-1)u+\delta+(d-2)q/2$ ergibt sich

$$\boxed{\delta+(d-2)u+\tfrac{d-4}{2}q\le d-a+1.}\tag{P+}$$

Das ist der neue Profilfilter. Für $d=3$ ist der q-Koeffizient negativ; für $d=4$ ist er null. Der Ausschluss in §4 setzt ihn dort nicht fälschlich positiv.

## 3. Ansatz II: Rückkehrkern und quadratischer Preis

### 3.1 Äußerer quadratischer Preis (Q-out)

**hergeleitet (Transfer der QS-Verkürzung aus S1).** Setze

$$ Q_n=\binom{n+1}{2}=\binom{d+2}{2}. $$

Für jeden nichtnullen Teilraum $T\subset D_R$ gilt

$$\dim\mathcal A^2 B(T)\ge\dim T+Q_n-1. \tag{Q-sub}$$

Beweis: Wähle $\dim T-1$ auf $B(T)$ unabhängige Koordinatenzeilen. Die Koordinatenprojektion hat auf $\mathcal A^2B(T)$ vollen Rang, da $1\in\mathcal A$. Ihr Kern enthält $\mathcal A^2 B(\eta)$ für einen nichtnullen Vektor $\eta$ der durch Verkürzung verbleibenden Linie in T. Dieser Raum hat Dimension $Q_n$ durch die gewichtete Quadrikeninjektivität aus S1 §5.1: $q_x=A_x/u_{\rm norm}$, und $B_\eta q_x q_{x'}=u_{\rm norm}^{-1}\mu_\eta A_x A_{x'}$, wobei $u_{\rm norm}=A_{x_0}$ koordinatenweise nichtnull ist (nicht mit der Profilzahl u verwechseln). Der Faktor $u_{\rm norm}^{-1}$ ändert die Dimension nicht. Die Dimensionsformel ergibt Q-sub. Für $\dim T=1$ ist keine Verkürzung nötig. □

**hergeleitet.** Für $T=D_R$ folgt $\mathcal A^2B(D_R)\subset\mathcal A B=P$, weil $\mathcal A B(D_R)\subset B$. Daher

$$\boxed{s>0\ \Longrightarrow\ k+l\ge Q_n-1=\tfrac{d(d+3)}2.}\tag{Q-out}$$

Hier ist ausdrücklich **nicht** $\mathcal A^2B(D_R)\subset B$ behauptet. Dieser äußere Preis benutzt keine Annahme über den inneren Kern. Er ist der für S+2-Teil entscheidende zweite Schritt neben DG.

### 3.2 Mehrkernschranke auf Teilräumen

**übernommen (S1 §5.2; die Verkürzung wurde für n=4 auch in der 4215-Gegenlesung geprüft).** Die Rückkehrbilder $E_\eta X$ für zwei unabhängige Kernvektoren haben Schnittdimension höchstens eins. S1 beweist dies für allgemeines n mittels QS und SN.

**hergeleitet.** Derselbe Koordinatenverkürzungsbeweis wie in S1 (10), nun auf einem beliebigen $T\subset D_R$ der Dimension mindestens zwei, liefert

$$\dim \mathcal A B(T)\ge\dim T+2d-1.\tag{P-sub}$$

Definiere den inneren Kern $D_0=\{\eta\in D_R: E_\eta X\subset D_R\}$ und $d_0=\dim D_0$. Dann $\mathcal A B(D_0)\subset B(D_R)$. Setze $p_* =\dim\mathcal A B(D_R)-s$. Somit

$$d_0\ge2\Rightarrow s\ge d_0+2d-1,\qquad d_0=1\Rightarrow s\ge d+1,$$
$$d_0>0\Rightarrow d_0+Q_n-1\le s+p_*\le b.\tag{Q-inner}$$

Der letzte Schluss folgt aus Q-sub und $\mathcal A^2B(D_0)\subset\mathcal A B(D_R)$. Er überträgt exakt die in 4215 benutzte innere Schranke, ohne $D_0=0$ anzunehmen.

## 4. Ausschluss einer ganzen Familie durch DG und Q-out

### 4.1 $d\ge5$, $\lfloor d/2\rfloor+2\le a\le d$, $m\ge d+1$

**hergeleitet.** Hier $a\ge4$. Wegen $L\ge C>0$ aus §2.1 gilt $C(u+q)\le d(a+1)$. Ferner

$$6C-d(a+1)=(2a-1)d-6a-6>0.$$

Die letzte Ungleichung gilt bereits für $a\ge3,d\ge5$: am kleinsten Punkt $(a,d)=(3,5)$ ist der Ausdruck 1, und in beiden Variablen wächst er. Somit $u+q<6$, also $l\le d+5<ad$. Der kleine-j-Zweig von §2.3 ist erzwungen. Setze $D=d-a+1$ (nur eine Zahl, kein Kern). Nach der Wahl von a gilt $D<d/2$. (P+) liefert

$$ \delta+(d-2)u+\tfrac{d-4}2q\le D. $$

Da $d-2>D$ und u ganzzahlig ist, folgt $u=0$, also $\rho=d$. Aus (1) folgt $k\le d+(d-1)\delta\le d+(d-1)D$. Insbesondere ist der äußere Kern nichtnull:

$$s=am-k\ge a(d+1)-[d+(d-1)(d-a+1)]
=d(2a-d-1)+1>0.$$

Der Koeffizient $(d-1)(d-4)/2$ ist mindestens 1. Daher

$$\begin{aligned}
k+l&\le2d+(d-1)\delta+q\\
&\le 2d+(d-1)D\\
&<2d+\tfrac{d(d-1)}2=Q_n-1.
\end{aligned}$$

Das widerspricht Q-out. □

### 4.2 $d=a=4$, $m\ge5$ (also $n=p=5$)

**hergeleitet.** (12+) ist $11u+4\delta+3q\le20$. Also $u+q\le6$, $l\le10<ad=16$. (P+) ergibt $\delta+2u\le1$, daher $u=0$, $\delta\le1$. Dann $k\le4+3\delta\le7$ und $s=4m-k\ge13$. (10) erzwingt $k=7,\delta=1$.

Q-out besagt $7+(4+q)\ge14$, also $q\ge3$. Das Sternbudget ergibt $w\ge h-16\ge q-3\ge0$. Aus $w\le\lfloor l/4\rfloor\le2$ folgt, dass DG mit $v=1$ anwendbar ist. Es liefert

$$4+q=l\ge4+3(w+1)\ge4+3(q-2),$$

also $q\le3$. Somit $q=3$, $l=7$; dieselbe Ungleichung erzwingt $w=0$. Jetzt DG mit **v=2**: $c=2(0+2)=4=d$, also $l\ge4+(4-2)\cdot2=8$. Widerspruch zu $l=7$. □

**hergeleitet (Schluss).** In beiden Bereichen existiert keine Zerlegung der Länge $(n+p)m+n-1$. Zusammen mit S1 folgt S+2-Teil. Alle verwendeten Ungleichungen sind ganzzahlig bzw. rational über den Dimensionen; keine Division im Grundkörper, keine Einschränkung der Charakteristik. Der Beweis gilt nicht automatisch bei $m<n$ oder bei $p$ unter der genannten Schwelle.

## 5. Verbleibende Profile und Reichweite der inneren Kopplung

### 5.1 Scharfer Rand der bewiesenen Familie

**hergeleitet.** Sei $d\ge6$ gerade, $a=d/2+1$, $m\ge d+1$. Die Rechnung $l\le d+5<ad$ aus §4.1 gilt weiterhin. Jetzt $D=d/2$, und (P+) erzwingt wiederum $u=0$. Wegen $s\ge d(2a-d-1)+1=d+1$ ist Q-out anwendbar. Die obere und untere Schranke für $k+l$ aus §4.1 sind nun gleich, statt einen Widerspruch zu geben. Da $(d-1)(d-4)/2>1$, kann die Gleichheit nur bei $q=0$, $\delta=d/2$ und $k=d+(d-1)d/2$ eintreten. Aus (G+) folgt $w\le 1-a=-d/2$, aus dem Sternbudget $w\ge h-d^2\ge-d/2$. Es bleibt also genau

$$\boxed{(\rho,\delta,q,k,h,w)=
\left(d,\frac d2,0,\frac{d(d+1)}2,d^2-\frac d2,-\frac d2\right).} \tag{Rand}$$

Dabei $l=d$, $s=am-d(d+1)/2$, $j=m-d/2$, $B_*=d+ad/2$. Die äußere quadratische Verkürzung ist scharf: $\mathcal A^2B(D_R)=P$. Die Abbildung $N\to (\sum_{i\ge2}f_i(N))^{d-1}$ aus (1) ist wegen der Dimensionsgleichheit bijektiv. Für DG sind nur $v=d/2,d/2+1$ zulässig, und beide liefern lediglich $l\ge d$. Damit ist Rand kein von DG ausgeschlossener Zahlenfall.

**offen.** Ob diese scharfe quadratische Expansion und das gesättigte Sternprofil für eine echte Brent-Zerlegung gleichzeitig realisierbar sind. §5.2 präzisiert, was die innere Kopplung daran noch leistet.

### 5.2 Allgemeine HK-Übertragung und Büschelfilter

**hergeleitet.** Schreibe $G_i:D_R\to U'$, $G_i\eta=E_\eta x_i\bmod D_R$. S1 (11) ist für diese Abbildungen auch ohne den dort zusätzlich behandelten Gleichheitsfall gültig: Beide Seiten sind $q_{x_i}q_{x_j}B_\eta$ modulo B. Das gemeinsame Bild der $G_i$ hat Dimension $p_*$ (gemeint ist der Spann aller Bilder). Der Kern der gestapelten Abbildung $(G_1,\ldots,G_d)$ ist genau $D_0$; $E_\eta x_0=\eta$ liegt schon in $D_R$. Definiere die lineare Kopplungsabbildung

$$\mathscr C:(U')^d\to(P/B)^{\binom d2},\quad (u_i)\mapsto(f_i u_j-f_j u_i)_{i<j}.$$

Es folgt

$$s-d_0\le\dim\ker\mathscr C,\qquad p_*\le\min(k,d(s-d_0)).\tag{HK-gen}$$

Für $d=3$ ist $\mathscr C$ bis auf Umordnung und Vorzeichen die alternierende Augmentation H; genauer bildet die Zuordnung $(u_1,u_2,u_3)\mapsto(u_3,-u_2,u_1)$ in den Paarblöcken $(12,13,23)$ die drei Ausgabeblöcke von H auf die Kopplungsbedingungen ab (gegebenenfalls mit Vorzeichen/Permutation). Deshalb $s-d_0\le3k-h$, wie in 4215. Für $d>3$ sind die beiden Abbildungen im Allgemeinen von unterschiedlichen Dimensionen: $dk-h$ darf dort nicht als HK-Obergrenze eingesetzt werden.

**hergeleitet (Büschel).** Mit $U'=U_0\oplus N$, $I\simeq U_0$ und $f_1=\left[\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\right]$ gilt für jede Kombination f der übrigen $f_i$ in den Blöcken $(A_f,B_f;C_f,D_f)$ die Schur-Komplementidentität aus S1 §7.1. Die Koeffizienten von Ordnung 1, 2 und 3 liefern $D_f=0$, $C_fB_f=0$, $C_fA_fB_f=0$. Daher liegt $T=\sum_{i\ge2}f_i(N)$ in I, und $\delta\le\rho$. Setze $t=\operatorname{rk}(\bar f_2,\ldots,\bar f_d)$ für die gestapelte Abbildung modulo I auf $U'$ (nicht die Dimension des Summenbildes). Dann

$$q\le(d-1)t,\qquad t\le\min(\rho,(d-1)q),$$

und falls $\delta=1$, sogar $t\le\rho-1$: Für die dichte offene Menge der Kombinationen mit $B_f\ne0$ ist $\operatorname{im}B_f=T$, sodass $C_fT=0$, und diese lineare Bedingung setzt sich auf alle Kombinationen fort. Für $d=3$ gilt aus S1 das verstärkte Sternbudget $h\ge2\rho+\delta+t$.

**hergeleitet.** Ist $(u_i)\in\ker\mathscr C$, so liegt $u_1$ in dem gemeinsamen Kern der $\bar f_i$, Dimension $k-t$. Im Kern der Projektion auf $u_1$ gilt $u_1=0$ und $u_i\in N$ für $i\ge2$. Die verbleibenden Kopplungsbedingungen sind $f_i u_j=f_j u_i$ für $i,j\ge2$. Weil $N\to T^{d-1}$ injektiv ist, bettet sich dieser Projektionskern in den Raum symmetrischer $(d-1)\times(d-1)$-Matrizen mit Einträgen in T ein. Dessen Dimension ist $\delta d(d-1)/2$, auch in Charakteristik 2 (es wird nur Symmetrie, keine alternierende Diagonale verlangt). Ebenso ist der Kern höchstens $(d-1)(k-\rho)$-dimensional. Also

$$\kappa=k-t+\min\{(d-1)(k-\rho),\delta\tbinom d2\},\qquad
 s-d_0\le\kappa.\tag{HK+}$$

Für d=3 kann $\kappa$ durch $\min(\kappa,3k-h)$ ersetzt werden. Dies ist eine dimensionsallgemeine, charakteristikfreie notwendige Bedingung. Die übrigen strukturellen Büschelschlüsse aus S1 §7 verlangen beispielsweise $k=2d-1$, $\delta=1$ und ein sehr enges q-Budget; sie dürfen nicht auf alle neuen Restprofile übertragen werden.

**offen (Rand).** Rand hat $q=t=0$, $\delta=d/2$, $k=d(d+1)/2$. Die Schur-Bedingungen $C_fB_f=C_fA_fB_f=0$ liefern hier nichts weiter, weil $C_f=0$. Der Zahlenfilter HK+ allein erzwingt keinen Widerspruch: $\kappa=k+(d/2)\binom d2$, und es ist beispielsweise numerisch möglich, $d_0=\max(0,s-\kappa)$, $p_*=k$ zu wählen, sofern $p_*\le d(s-d_0)$; letzteres gilt hier, da $s\ge d+1$, $k=d(d+1)/2$. Bei $d_0>0$ ist $s-d_0=\kappa$, womit auch P-sub auf $D_0$ und Q-inner erfüllt sind. Für $d_0=0$ werden diese inneren Bedingungen leer. Dies sind lediglich kompatible Dimensionen, kein Bau einer Rückkehrstruktur.

### 5.3 Parameterliste der restlichen Zahlenfälle

**hergeleitet.** Die folgende Liste gibt die Profile, die nach den in diesem Bericht benutzten numerischen Filtern noch in Frage kommen. Sie ist eine symbolische Beschreibung für beliebige Eingabedimensionen, keine Behauptung, dass alle darin enthaltenen Profile algebraisch möglich sind. Alle Variablen außer den aus ihnen berechneten rationalen Koeffizienten sind ganze Zahlen. Vorausgesetzt sind $n\ge4,p\ge3,m\ge4,am\ge d$ wie in S1; (W) und (P+) werden nur im hier vorrangigen Bereich $m\ge n, a\le d$ eingesetzt.

1. Wähle $\rho=d+u$ mit $u\ge0$, $q\ge0$, $l=\rho+q\le m+d$, $\rho\le k\le\min(am,\rho+(d-1)\delta)$, $s=am-k$, $0\le\delta\le\min(\rho,(d-1)(k-\rho))$. Es muss (12+) gelten; bei $s=1$ gilt $k\ge d$ durch die injektive Rückkehr einer Linie, bei $s\ge2$ gilt $k\ge2d-1$. Bei $s>0$ gilt Q-out.
2. Wähle $t$ mit $0\le t\le\min(\rho,(d-1)q)$, $q\le(d-1)t$; bei $\delta=1$ gilt $t\le\rho-1$. Wähle h zwischen $\lceil(d-1)\rho+\delta+(d-2)q/2\rceil$ und $\min(dl,\binom d2 k)$; bei $d=3$ zusätzlich $h\ge2\rho+\delta+t$.
3. Wähle $w$ zwischen $\max(-m,h-d^2)$ und $\lfloor l/a\rfloor$, mit $m+w\le nm$. Teste (G1), falls $w\le d-1$, und (DG) für jedes $v\in\{1,\ldots,m\}$ mit $0\le w+v$ und $v(w+v)\le d$. Im Bereich $m\ge n,a\le d$ gilt (W) sowie (P+) falls $l<ad$.
4. Berechne $\kappa$ aus HK+ (mit dem d=3-Zusatz). Es muss ein $d_0\in[0,s]$ existieren mit $s-d_0\le\kappa$, $d_0=1\Rightarrow s\ge d+1$, $d_0\ge2\Rightarrow s\ge d_0+2d-1$. Ferner muss ein ganzes $p_*\in[0,\min(k,d(s-d_0))]$ existieren, bei $s=0$ gleich null, bei $s=1$ mindestens d, bei $s\ge2$ mindestens $2d-1$, und bei $d_0>0$ mit $d_0+Q_n-1\le s+p_*$. Das sind HK-gen, P-sub und Q-inner.

Alle Mengen in diesen vier Schritten sind für feste n,p,m endlich. Die Bedingungen sind direkt als Schleifen implementierbar; es wird keine Programmenumeration als Beweisgrundlage verwendet. Nicht genannte zusätzliche strukturelle Bedingungen aus den echten Brent-Gleichungen können die Liste noch verkürzen.

**hergeleitet (Beispiel eines Restprofils).** Für $d=3,a=2,m\ge4$ bleibt etwa $\rho=3,\delta=2,q=0,l=3,k=6,s=2m-6,h=8,w=-1,t=0$ nach diesen Filtern möglich. Es gilt $k+l=9=Q_4-1$. (DG) testet $v=1,2$ und ergibt nur $l\ge3$. Es gilt $\kappa=\min(12,18-8)=10$; wähle als Dimensionszeugen $d_0=\max(0,s-10)$, $p_*=6$, womit auch die inneren Bedingungen erfüllt sind (bei $m=4$, $s=2$, reicht $d(s-d_0)=6$ gerade). Somit schließt der Bericht nicht einmal diesen einen Zahlenfall der 43m-Familie. In diesem Zweig begrenzt (12+) q nicht direkt; aus $3\rho+2\delta\le18$ und $q\le2t\le2\rho$ folgt aber $q\le12$ (zusätzlich $l\le m+d$). Der Filter ist also auch hier in den äußeren Profilzahlen gleichmäßig beschränkt, nur nicht auf die zwei alten S1-Profile reduziert.

**offen.** Vollständige algebraische Ausschlüsse in den nicht bewiesenen Bereichen, insbesondere bei $p\le\lfloor(n-1)/2\rfloor+2$ und den kleinen n außerhalb §4. Die bloße Vergrößerung von S1 §7 durch Schleifen über Zahlenprofile wäre noch kein Beweis.

## 6. Literaturvergleich, Prüfpunkte, Abbruch

**übernommen (Literaturwache, §§2–3).** Bei optimaler Orientierung $p\le n\le m$ lauten die dort dokumentierten Vergleichswerte u.a.:

- Stapleton (behaupteter Satz B, nicht vollständig unabhängig bestätigt): $(n+p)m+n-2$.
- Bläser 1999, rechteckiger Satz: $(p+n)m+p+n-m-3$; bei $n=p$ zusätzlich Bläser 2003: $2nm+2n-m-2$.
- Bläser 1999, quadratisch: $\lceil(5/2)n^2-3n\rceil$; diese Schranke kann für große Quadrate stärker sein als S+2-Teil.
- Landsberg 2014, über $\mathbb C$, bei zwei festen gleichen Dimensionen s und wachsendem m: für jedes zulässige feste k die Steigung $(2k+1)s/(k+1)<2s$.
- Peng–Wu 9.12.2026: 334 mindestens 26, 344 mindestens 32, 444 mindestens 37 über allen Körpern.

**hergeleitet (Beispielvergleich).** Für 5,5,10 ergibt S+2-Teil 105. Stapleton liefert 103, S1 104, die angegebenen rechteckigen Bläser-Formeln direkt 97 und 98. Landsbergs zitierte Formel (k=1,...,4) liefert maximal 85. Die einfache Substitution aus den Peng–Wu-Werten allein, mit dem pro Dimensionsschritt garantierten Gewinn der jeweils größeren anderen Dimension (Literaturwache §3.4), erreicht 105 nicht: Vom Ausgang 334 können die beiden später auf 5 fixierten Dimensionen zusammen um höchstens vier erhöht werden, jeder solche Schritt liefert höchstens 10, und die auf 10 wachsende Dimension liefert pro Schritt höchstens 5. Bei Ausgang 4 in dieser Dimension beträgt die so grob nach oben abgeschätzte Substitutionsfolge höchstens $26+4\cdot10+6\cdot5=96$; bei Ausgang 3 höchstens $26+3\cdot10+7\cdot5=91$. Entsprechend ergeben sich für 344 höchstens 92 bzw. 87, für 444 höchstens 87. Das sind Obergrenzen für die **durch diese spezielle Substitutionsregel erzielbaren Untergrenzen**, keine Obergrenzen des Tensorrangs. In der Familie mit festen $n=p\ge5$ und wachsendem m ist die Steigung von S+2-Teil $2n$, während die direkt genannten rechteckigen Bläser-Formeln und Landsberg darunter liegen. Der Gewinn gegenüber Stapletons Formel betrifft den konstanten Term.

**offen (Neuheitsprüfung).** Der externe Vergleich ist aus der Projekt-Literaturwache übernommen und für das neue Beispiel arithmetisch fortgeführt. Es erfolgte keine neue vollständige Suche, kein unabhängiger Volltextabgleich aller Bläser-/Landsberg-/Peng–Wu-Beweise und keine Prüfung sämtlicher anderer Substitutionsketten oder körperabhängiger Resultate. Insbesondere bleibt Nazarov (2023) ein Recherchepunkt. Nicht jeder neue Anwendungsfall von S+2-Teil ist notwendig ein neuer Bestwert. Die Neuheit des determinantiellen Lemmas als solche ist ebenfalls nicht bibliographisch zertifiziert.

**offen (Prüfpflicht, in dieser Reihenfolge).**

1. DG: exakte Orientierung der Auswertungsmatrix, Determinantenkodimension, Dimension des linearen Urbildkegels auch bei nichtinjektiver Auswertung, Inzidenzfaser mit beliebigen $y_i$, und Anwendung von SN auf den Segre-Schnitt. Dies ist die entscheidende Neuerung. Ein Fehler hier würde den neuen Familiensatz betreffen.
2. Q-out: gewichtete QS auf dem äußeren Rückkehrkern aus S1 §5.1; Verkürzung ohne Annahme eines inneren Kerns; die Zielinklusion ist in P, nicht B.
3. Ganzzahlige Fallrechnung §4, insbesondere DG mit v=2 für $\langle5,5,m\rangle$, und die Schwellengrenze §5.1. Eingangs-S1 gilt nur unter den dort genannten Voraussetzungen, die in §4 sämtlich erfüllt sind.
4. Die zusätzliche HK-gen/HK+-Übertragung und Profilbeschreibung §5.2–5.3 sind nicht notwendig für den bewiesenen Familiensatz. Ein Fehler dort betrifft die Restliste, nicht den Ausschluss in §4. Keine Folgerung $D_0=0$ benutzt.

**hergeleitet (Abbruch und Offenlegung).** Zwei Ansätze: (I) Budget und determinantieller Dualrest; (II) quadratische Verkürzung und innere Kopplung. Der Teilbereich §4 ist geschlossen im Sinne dieses ungeprüften Beweisentwurfs; die offenen Bereiche werden nicht weiter angegriffen. Eine explorative numerische Profilsichtung diente nur zum Finden der Familie; ihre Zählwerte werden ausdrücklich nicht als Beweis oder vollständige Restliste übernommen. Die tragenden Rechnungen sind symbolisch und vollständig ausgeschrieben. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Lean-Lauf, kein Statuswechsel.
