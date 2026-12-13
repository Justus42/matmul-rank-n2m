Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot II – Konstante Ausgabelokalisierung und der Preis gemischter Y-Terme

**Außerhalb der Stufen, ungeprüft, kein Status.** 13.12.2026. Nur lesend, keine Repo-Änderung, kein Lean, keine neue Verfahrenssuche, kein LP-Sweep. Schwerpunkt Charakteristik ≠ 2. Die linearen Lemmas in §§2–4 gelten auch ohne diese Charakteristikannahme; die quantitative Randanwendung benutzt das ungerade Zertifikat.

## 0. Ergebnis

**Hergeleitet (Prosa):** Die Polgradbilanz des vorigen Durchgangs hat eine neue, wesentlich stärkere geometrische Konsequenz. Nicht bloß die Fehlerpaare, sondern die **konstanten Koeffizienten der linearen Brent-Syzygien** lokalisieren die Ausgabefaktoren der Rang-zwei-Summanden. Nahe der unteren Steigung 1626/335 müssen sämtliche Ω-Ausgaben nach einer gemeinsamen Spaltenbasiswahl in einem Block der Breite

$$b=(192/335)m+o(m)$$

liegen. Auch sämtliche Syzygieneingaben liegen in demselben konstanten Spaltenraum. Die Lokalisierung wird aus den vollen Brent-Gleichungen hergeleitet, nicht aus einer angenommenen Pappus-Bauform oder einer angenommenen Rangadditivität.

**Hergeleitet (Prosa):** Eine konkrete Eliminierung mittels der A-Split-Abflachung führt zu einer gültigen Zerlegung des lokalisierten Formats 3×2×b. Dabei verschwinden 6(m−b) ausgewählte Y-Terme. Die übrigen Y-Terme kosten höchstens zwei Produkte je Term, da ihre projizierten Split-Ausgaben höchstens Rang zwei haben. Am dokumentierten formalen Rand m=335 bleiben 540 Ω-Terme und 228 Y-Terme; die Obergrenze für den lokalisierten Rang lautet 996. Die bereits vorhandene Untergrenze für Breite 192 verlangt mindestens 932. Folglich dürften höchstens 64 Produkte gegenüber der pauschalen Zweierkostenrechnung eingespart werden. Mindestens 164 der 228 verbliebenen Y-Terme müssten nach jeder solchen Projektion tatsächlich zwei Produkte kosten. Dies ist ein neues, quantitatives Hindernis für den Grenztyp, kein Widerspruch.

**Hergeleitet (Prosa):** Die konstante Eingabestruktur von Paket 21 lässt sich mit einer generischen Polwahl koppeln: Kein nichtnulliger **konstanter** fehlerfreier Eingabevektor kann eine zweite Liftstufe besitzen. Rationale scherabhängige Kombinationen sind damit noch nicht ausgeschlossen. Deren Minimalgradmasse muss mindestens ihre Dimension erreichen.

**Gerechnet:** Nachrechnung der neuen Koeffizientenraum-Inklusionen am GF(3)-64er und an der bereits beschriebenen aktiven Kontrolle mit zwei aufhebenden Produkten. Ein skalierbares rationales Gegenmodell aus einem reinen Produktvektorrahmen zeigt, dass die Rang-eins-Erhaltung beim Eliminieren nicht allein aus der Produktform und der vollen Quotientenrangzahl folgen kann.

**Offen:** Keine neue unbedingte untere Steigung. Der konkrete nächste Satz muss die gekoppelten Eingabe- und Ausgabespalten der Y-Terme nutzen, um eine extensive Anzahl der verdoppelten Terme zu vermeiden. Die hierfür erforderliche Größenordnung ist nun bestimmt.

## 1. Lesestand und Eingänge

Repo Justus42/matmul-rank-n2m, main, fixierter aktueller Lesestand [`22f39e1cba0de4802fc09370e515b3e83a9443f1`](https://github.com/Justus42/matmul-rank-n2m/tree/22f39e1cba0de4802fc09370e515b3e83a9443f1). Die vorigen beiden privaten Berichte `chatgpt-39-8-gerichteter-fehler.md` und `chatgpt-moonshot-polgrad-ab-kopplung.md` (letzterer auf Commit 8c6f1d4a2d9db31880f600da7bd4161d2148c9f5) sind die direkten Eingänge. Keine vollständige Wiederprüfung aller früheren Lemmata oder Neuheit im gesamten Repo beansprucht.

Am aktuellen Commit kontrollierte Dateien:

- `lean/YangBounds/SlopeDimensions.lean`, Blob 3eb9387932ffa7e7ac5c539e7d095b801b163299, insbesondere `hStar`, die DIM-Identitäten und Nichtnegativität.
- `erkundung/steigung-150-31/lean/paket-558-115/Slope558.lean`, Blob 4305ed0853beaf61de6edd50c8be3ab9042f3558, `slope_1626_moving`; ferner Satzköpfe in `SlopeBrentImage.lean`.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, Blob 10ebea5591342bb266e09d2c31850e46e205096a, §0 und §3, Koszul-Rang und Ω-/Y-Abrechnung.
- `erkundung/steigung-150-31/lean/paket-21/bericht-21.md`, Blob 375889bb97057f2e2f775f1530262574efd81e5a, charakteristikfreies konstantes Liftsystem; insbesondere `mem_E0V_iff`, `liftSys_Q`.
- Für die Kontrolle `erkundung/steigung-fuenf/pappus/3x2x13-r64-gf3-new.json`, Blob fda3a7b56f4956cb33a35d65bc7ac203eedb946e.

Der ältere Befund zur Rahmenlokalisierung (`erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md`, voriger Lesestand) wird ausdrücklich respektiert: eine beliebige Projektion eines biorthogonalen Produktrahmens erhält weder die Produktform noch seine Biorthogonalität. §4 unten bezahlt den Verlust der Produktform explizit und setzt keine direkte Summenadditivität voraus.

### Notation

$K$ ist der Konstantenkörper (bei Bedarf erweitert), $F=K(z)$. Für den Term t seien $A_t,B_t\in K^3$ die beiden Spalten seiner linken Linearform, $p_t,q_t\in K^m$ die beiden Zeilen seiner rechten Linearform, $C_t\in K^3\otimes K^m$ sein Ausgabefaktor. Alle Terme seien nichtnull. $X\in K^3\otimes K^m$ ist die konstante Eingabekoeffizientenmatrix der Brent-Syzygie, identifiziert mit dem Ausgabe-Koordinatenraum durch die Matrixeinheiten.

$\Gamma:K^r\to K^{3m}$ ist die konstante Ausgabeabbildung, $C_0=\ker\Gamma$, $k=r-3m$. Die Abkürzungen $A p(X),A q(X),B p(X),B q(X)$ meinen Vektoren in $K^r$ mit t-ter Koordinate $A_t^T X p_t$ usw. Die vollen Brent-Gleichungen liefern

$$\Gamma A p=\Gamma B q=I_{3m},\qquad \Gamma A q=\Gamma B p=0.$$

$$P(z)=P_0+zP_1+z^2P_2,\quad P_0=Aq,\ P_1=Bq-Ap,\ P_2=-Bp,$$

$\mathcal K=\ker_F P(z)$, $\rho=\dim\mathcal K=6m-r+g$, $\mathcal K_0=\ker_K(P_0,P_1,P_2)$. Die rechten Minimalindizes seien $\epsilon_i$, $M_R=\sum\epsilon_i$, $p=\#\{i:\epsilon_i>0\}$, $H_{\rm hi}=M_R-p$. Das skalare p ist nicht die rechte Eingabezeile. Nach P4/P5 des vorigen Berichts gilt $p=\operatorname{rk}(u_B,w_B)$, $M_R\le\Delta_A$, $\dim\mathcal K_0=\rho-p$.

$Y=Y_A$, $\Omega=\Omega_A$ sind die Rang-eins-/Rang-zwei-Stellen der linken Linearform; $Y_B,\Omega_B$ entsprechend für rechts. $\Delta_A=r+|\Omega|-6m$, $u=\dim(C_0\cap K^\Omega)$, $\ell_0=\Delta_A-2u$. $B=\dim\psi(H)$, $T=\dim EE$, $n=\dim H$, $s=\dim W$, $v=n-s$, $h_*=\rho-3n+s$ wie bisher. $B$ als dimensionsskalare Zahl ist nicht der rohe linke Spaltenvektor. Der Schlupf des bisherigen ungeraden Zertifikats heißt $\mathcal S=335r-1626m$.

Die aus dem vorigen Bericht übernommenen, hier benutzten Konsequenzen sind

$$\Delta_A-B\le\mathcal S/2,\quad B\le p\le M_R\le\Delta_A,$$

und die stärkere Kostenzeile P8. Zur Erinnerung: aus den Zeilen N7, N11, N15 mit Schlupfen $L_7,L_{11},L_{15}$ folgt

$$\mathcal S=15g+7v+128e+49h_*+10a_*+16T+2L_7+10L_{11}+2L_{15}.$$

RP §3 ergibt $\Delta_A-B\le2g+T+L_7$, also die angegebene Kappe. Sie gilt in **jedem** zulässigen generischen bewegten Rahmen; ich werde B-Zahlen aus verschiedenen Rahmen nicht gleichsetzen, sondern nur diese gemeinsame obere Schlupfkappe verwenden.

## 2. Hergeleitet: Koeffizienten der linearen Syzygien liegen in beiden Ω-Ausgaberäumen

### 2.1 Die Ausgaberekonstruktion (neues Lemma L1)

Wähle die gemeinsame innere Basis so, dass bei jeder Rang-eins-Linearform links und rechts beide inneren Komponenten nichtnull sind. Über einer unendlichen Konstantenkörpererweiterung ist dies für die endlich vielen Terme möglich. Eine solche konstante Sandwich-Symmetrie erhält die Brent-Gleichungen, Rangzahlen und die projektiv-homogenen Minimalindexgrade.

Sei $a+zb\in\ker P(z)$ eine lineare polynomiale Syzygie, a,b konstant. Setze $F_0=P_0b$, $F_1=P_1b$. Der Koeffizientenvergleich gibt

$$P_0a=0,\quad P_1a=-F_0,\quad P_2a=-F_1,\quad P_2b=0.$$

Mit $x=Bq(a)$, $y=Ap(b)$ erhält man termweise die beiden 2×2-Matrizen der vollständigen vier Slot-Auswertungen

$$M_t(a)=\begin{pmatrix}x_t+F_{0,t}&0\\F_{1,t}&x_t\end{pmatrix},\qquad M_t(b)=\begin{pmatrix}y_t&F_{0,t}\\0&y_t+F_{1,t}\end{pmatrix}.\tag{L1a}$$

Dabei $\Gamma x=a$, $\Gamma y=b$ und $\Gamma F_0=\Gamma F_1=0$.

- An einem Y_A-Term sind die beiden linken Spalten proportional mit nichtnulligen Proportionalitätskoeffizienten. Aus $Aq(a)=0$ folgt $Bq(a)=0$, und aus $Bp(b)=0$ folgt $Ap(b)=0$. Also $x_Y=y_Y=0$.
- An einem Y_B-Term sind die rechten Zeilen proportional. Aus $Aq(a)=0$ folgt $Ap(a)=0$, also $x+F_0=0$ dort. Aus $Bp(b)=0$ folgt $Bq(b)=0$, also $y+F_1=0$ dort. Wegen $\Gamma F_i=0$ rekonstruieren auch $x+F_0$ und $y+F_1$ dieselben a,b.

Somit

$$\boxed{a,b\in E_A\cap E_B,\qquad E_A:=\Gamma(K^{\Omega_A}),\quad E_B:=\Gamma(K^{\Omega_B}).}\tag{L1}$$

Für konstante Syzygien $a\in\mathcal K_0$ ist die lokale Slotmatrix ein skalares Vielfaches von $I_2$. Auf jeder Stelle mit mindestens einem Rang-eins-Faktor muss dieser Skalar null sein. Daher sogar $\mathcal K_0\subseteq\Gamma(K^{\Omega_A\cap\Omega_B})$.

**Zusatz:** Auf $Y_A\cap Y_B$ verschwindet das ganze lineare Paar $(F_0,F_1)$. Dies folgt aus beiden obigen Aussagen zusammen (x=y=0 und x+F0=y+F1=0). Die doppelte Rang-eins-Stützung darf also bei linearen Syzygien keine Fehleramplitude tragen. Dieser Zusatz folgt unmittelbar auch daraus, dass die betreffende P-Zeile zwei lineare Faktoren besitzt.

### 2.2 Dimension des linearen Koeffizientenraums (neues Lemma L2)

$\mathscr T_1$ ist der konstante Raum der Paare $(F_0,F_1)$ aus allen linearen Syzygien, wie zuvor. Schreibe $t_1=\dim\mathscr T_1=\#\{i:\epsilon_i=1\}$ (P9 im vorigen Bericht). Sei $V_1$ der **konstante** Spann aller Koeffizienten der Syzygien vom Grad ≤1. Definiere

$$L=\{w:(w,0)\in\mathscr T_1,\ (0,w)\in\mathscr T_1\},\qquad \ell=\dim L.$$

Aus der konstanten Paarraumgleichung $B_0F_0=A_0F_1$ auf Y_A und der Nichtnullheit von $(A_0,B_0)$ folgt $L\subseteq C_0\cap K^{\Omega_A}$, also $\ell\le u$. Aus den B-Polbedingungen folgt auch Stützung in Ω_B.

Betrachte die konstante Abbildung $X\mapsto(P_0X,P_1X,P_2X)$ mit Kern $\mathcal K_0$. Die Koeffizienten a bzw. b haben Bilder $(0,-F_0,-F_1)$ bzw. $(F_0,F_1,0)$. Jede dieser beiden Bildfamilien hat Dimension $t_1$. Ihr Schnitt besteht genau aus den Vektoren $(0,w,0)$ mit $w\in L$ (Vorzeichen ändern den Raum nicht). Da $\mathcal K_0\subset V_1$, folgt exakt

$$\boxed{\dim V_1=\rho-p+2t_1-\ell.}\tag{L2}$$

Nach RP (14) ist $|\Omega|=\rho+u+d_\Omega+q$, und $\Delta_A=g+u+d_\Omega+q$. Also $\dim E_A=|\Omega|-u=\rho+\Delta_A-g-u$. L1 und L2 liefern die neue **exakte Kodimension**

$$\boxed{c_A:=\dim E_A-\dim V_1=(\Delta_A-p)+2(p-t_1)-g-(u-\ell)\ge0.}\tag{L3}$$

Insbesondere

$$0\le c_A\le (\Delta_A-p)+2H_{\rm hi}\le3(\Delta_A-B)\le3\mathcal S/2.$$

Denn $p-t_1$ ist die Anzahl höherer Minimalindizes und höchstens ihre Mehrgradmasse. Dies ist eine neue qualitative Aussage: Am Zahlenrand erzwingt die volle Sättigung **Gleichheit von V_1 und dem gesamten Ω_A-Ausgabespann**, nicht bloß eine große gemeinsame Dimension eines Fehlerquotienten. Zugleich liegt fast der ganze Ω_A-Ausgabespann im Ω_B-Ausgabespann, da $V_1\subseteq E_B$.

## 3. Hergeleitet: ein gemeinsamer konstanter Spaltenraum (neues Lemma L4)

### 3.1 Elementare Minimalbasis-Projektionsrechnung

Für einen rationalen Unterraum $Z\subset F^m$ sei $\operatorname{env}(Z)$ sein kleinster konstanter Spaltenraum in $K^m$, dessen Skalenerweiterung Z enthält. Er ist der Spann aller Koeffizienten einer beliebigen polynomialen F-Basis von Z. Beweis: Die Koeffizienten ihrer F-linearen Kombinationen, soweit diese polynomial sind, liegen wieder in der Skalenerweiterung dieses konstanten Spanns; umgekehrt muss jeder konstante Raum, der die Polynome enthält, alle ihre Koeffizienten enthalten.

Sei $\pi:K^3\otimes K^m\to K^m$ eine konstante Zeilenkontraktion. Schreibe $\mathcal K_\pi=\mathcal K\cap\ker\pi$, $p_\pi=\dim\mathcal K_\pi-\dim_K(\mathcal K_0\cap\ker\pi)$. Rang-Nullität gibt

$$\dim_F\pi\mathcal K-\dim_K\pi\mathcal K_0=p-p_\pi.\tag{L4a}$$

Wähle eine Minimalbasis der ganzen $\mathcal K$ mit $\rho-p$ konstanten und p positiven Basisvektoren. Ihre konstanten Vektoren bilden eine Basis von $\mathcal K_0$. Eine polynomiale F-Basis von $\pi\mathcal K$ erhält man durch eine konstante Basis von $\pi\mathcal K_0$ und eine Auswahl von $p-p_\pi$ projizierten positiven Basisvektoren. Die Summe der Grade dieser Auswahl ist höchstens $(p-p_\pi)+H_{\rm hi}=M_R-p_\pi$. Denn die über eins hinausgehenden Grade einer Teilmenge können nicht größer als die gesamte Mehrgradmasse sein. Somit

$$\dim_K\operatorname{env}(\pi\mathcal K)\le\dim_F\pi\mathcal K+M_R-p_\pi.\tag{L4b}$$

Kein Satz über Vektorbündel oder Schnitt-Minimalindizes wird gebraucht. Insbesondere wird nicht unterstellt, dass eine beliebige Projektion eine Minimalbasis erhält.

### 3.2 Drei gute Kontraktionen und ihr gemeinsamer Spann

Wähle drei unabhängige konstante Zeilenkontraktionen $\pi_i$, so dass die zugehörigen komplementären zweidimensionalen Koeffizientenebenen jeweils von zwei zulässigen generischen linken Richtungen aufgespannt sind. Dies ist möglich: nach Skalenerweiterung wähle eine generische linke GL3-Basis; die Nichtnullheitsbedingungen der ersten Zeile und der 2×2-Determinanten auf Ω für die endlich vielen verwendeten Paare sind offene nichtleere Bedingungen. Für die B-Schranke genügt jeweils eine gute Richtung im betreffenden bewegten Rahmen, deren Existenz aus der bisherigen Rechnung folgt. Die gerichtete Syzygie in der jeweiligen Ebene hat auf H Paar-Rang mindestens $B_i=\dim\psi_i(H_i)$, denn ihr Delta-Bild ist $c_\lambda\psi_i(H_i)$ mit invertierbarem $c_\lambda$ auf Ω. Der globale Paarfehlerkern ist genau $\mathcal K_0\otimes F$. Damit $p_{\pi_i}\ge B_i$.

Wichtig: Die $B_i$ werden **nicht** mit der B-Zahl des Ausgangsrahmens identifiziert. Für jeden dieser Rahmen gilt einzeln $M_R-B_i\le\Delta_A-B_i\le\mathcal S/2$. Die Größen $M_R,\Delta_A,\mathcal S$ sind unter dem konstanten linken Basiswechsel invariant.

Setze

$$R_{\rm tot}=\pi_0\mathcal K+\pi_1\mathcal K+\pi_2\mathcal K\subset F^m,\qquad G=\operatorname{env}(R_{\rm tot}).$$

Der Summenraum ist unabhängig von der Wahl der drei unabhängigen Kontraktionen. Wähle die drei polynomialen Basen wie in §3.1 und daraus eine F-Basis des Summenraums. Ihre Gesamtgradsumme ist höchstens die Summe der drei oberen Gradbudgets. Deshalb

$$\dim G\le\dim R_{\rm tot}+\sum_i(M_R-B_i)\le\dim R_{\rm tot}+3\mathcal S/2.\tag{L4c}$$

Im ursprünglichen bewegten Rahmen identifiziert die injektive Eingabeabbildung $Q_z=q-zp$ die drei Komponenten mit J. Die Koszul-Syzygien auf H haben Spann der Dimension $3n-s=\rho-h_*$. Alle ihre Komponenten liegen in $H+a_1H+a_2H$, dessen Dimension höchstens $n+2v$ beträgt, weil $a_iW\subseteq H$ und $\dim H/W=v$. Ein Ergänzungsraum von h_* Dimensionen kann den Summenspann seiner drei Komponenten um höchstens $3h_*$ vergrößern. Also

$$n\le\dim R_{\rm tot}\le n+2v+3h_*.$$

Die untere Schranke folgt schon aus der Projektion einer gerichteten Koszul-Familie auf h. Zusammen ergibt dies

$$\boxed{n\le\dim G\le n+2v+3h_*+3\mathcal S/2.}\tag{L4}$$

Nach Definition $\mathcal K\subset F^3\otimes(G\otimes F)$ und $V_1\subset K^3\otimes G$. Insbesondere ist G wirklich ein **konstanter** gemeinsamer Raum der m-dimensionalen Eingabekomponenten, kein raumabhängiger Scherquotient.

### 3.3 Ausgabelokalisierung mit kontrolliertem Rest (neuer Satz L5)

Wegen L3 kann man $E_A$ durch Ergänzung von höchstens $c_A$ Ausgabematrizen zu $V_1$ erzeugen. Jede zusätzliche Matrix hat höchstens drei Zeilenvektoren in $K^m$. Erweitere G um deren Spann und nenne das Ergebnis $\widehat G$, $b=\dim\widehat G$. Dann

$$\boxed{\mathcal K\subset F^3\otimes\widehat G_F,\quad E_A\subset K^3\otimes\widehat G,\quad n\le b\le\min\{m,n+2v+3h_*+3\mathcal S/2+3c_A\}.}\tag{L5}$$

Insbesondere $b\le n+2v+3h_*+6\mathcal S$. Alle Ω-Ausgabefaktoren liegen tatsächlich in $K^3\otimes\widehat G$. Eine gemeinsame konstante Spaltenbasiswahl macht dies zu einem wirklichen horizontalen Block. Es wird **nicht** behauptet, dass auch ihre rechten Linearformen oder die Y-Terme sich in eine direkte Blocksumme zerlegen.

### 3.4 Asymptotische Konsequenz

Schreibe $c=1626/335$. Für eine hypothetische Folge tatsächlicher Zerlegungen mit $r/m\to c$ ist $\mathcal S=o(m)$. Das bekannte Zertifikat erzwingt $g,v,e,h_*,T,a_*,L_7,L_{11},L_{15}=o(m)$. DIM1–DIM3 sowie N7/N11 ergeben

$$d/m\to45/335,\quad n/m,s/m\to192/335,\quad B/m\to156/335,\quad q_Y/m\to24/335.$$

Ferner $\Delta_A=B+o(m)$, $u/m\to66/335$ (aus RP $\Delta_A=g+u+d_\Omega+q$, $q_Y\le g+d_\Omega+q-u$, $d_\Omega\le d$, $q\le g+d$). Daher

$$|\Omega|/m\to540/335,\quad |Y|/m\to1086/335,\quad \dim E_A/m\to474/335,$$

$$p/m,t_1/m\to156/335,\quad \dim\mathcal K_0/m\to228/335.$$

Und insbesondere

$$\boxed{b/m\to192/335.}$$

Das ist eine Aussage über sämtliche hypothetischen asymptotischen Sättigungsfolgen, nicht nur den exakten bereits aus anderen Gründen unmöglichen Zahlenpunkt v=0.

## 4. Hergeleitet: konkrete Eliminierung im lokalisierten Block (neuer Satz L6)

Hier sei eine beliebige Zerlegung mit Ω-Ausgaben in $K^3\otimes G'$ gegeben, $\dim G'=b$. Eine gemeinsame Spaltenbasiswahl lässt $G'$ als ersten Block schreiben. Das Argument braucht nicht, dass die Zerlegung minimal ist oder dass ihre B-Faktoren in diesem Block liegen.

### 4.1 Die richtige Split-Abflachung

Die A-Split-Abflachung identifiziert den Matrixmultiplikationstensor mit der Identität auf dem Raum $\mathcal V=K^2\otimes K^3\otimes K^m$ (bis auf die feste Indexpermutation). Die linke Seite der Abflachung wird als Ausgaberaum mit innerem Index geschrieben. Ein Y-Term hat linke Linearform $x_t y_t^T$, daher Split-Ausgabespalte $y_t\otimes C_t$ und Split-Eingabezeile $x_t\otimes\beta_t$ (mit der entsprechenden festen Umordnung). Für einen Ω-Term liegen beide Split-Ausgabespalten in $K^2\otimes C_t$.

Setze $\mathcal V_b=K^2\otimes K^3\otimes G'$. Im Quotienten $\mathcal V/\mathcal V_b$ verschwinden alle Ω-Ausgaben. Da die Zielabflachung eine Identität ist, müssen die Y-Split-Ausgabespalten den ganzen Quotienten spannen. Wähle eine Teilmenge J von genau $6(m-b)$ Y-Termen, deren Quotientenbilder eine Basis sind. Insbesondere $|Y|\ge6(m-b)$.

Ihre Split-Ausgabespalten spannen einen direkten Komplementärraum zu $\mathcal V_b$. Sei $\Pi_J:\mathcal V\to\mathcal V_b$ die Projektion längs dieses Komplements. Diese Projektion ist im Allgemeinen **keine** gewöhnliche Matrixausgabeprojektion (sie kann den inneren 2-Index mischen).

### 4.2 Warum die resultierende Rechnung trotzdem eine echte Zerlegung ist

Beschränke die B-Eingabe auf den Block $G'$. Die Zielabflachung ist jetzt die Identität auf $\mathcal V_b$; $\Pi_J$ lässt diese Identität unverändert. Alle Ω-Split-Ausgaben werden ebenfalls unverändert gelassen, also bleibt jeder nichtnullige Ω-Term ein Produkt. Die J-Terme verschwinden vollständig.

Für jeden übrigen Y-Term ist die neue Split-Ausgabe $\Pi_J(y_t\otimes C_t)\in K^2\otimes (K^3\otimes G')$. Sie hat gewöhnlichen Matrixrang $\kappa_t\le2$ bezüglich dieser beiden Faktoren. Zerlege sie in $\kappa_t$ reine Tensoren $y_{t,j}\otimes C_{t,j}$. Die Split-Eingabezeile ist weiterhin $x_t\otimes(\beta_t|_{G'})$. Jedes der $\kappa_t$ Produkte mit linker Linearform $x_t y_{t,j}^T$, rechter Linearform $\beta_t|_{G'}$ und Ausgabe $C_{t,j}$ ist damit zulässig. Ist die rechte Einschränkung null, kostet der Term null Produkte. Die Umkehrung der festen Split-Abflachung liefert exakt den Tensor des Formats 3×2×b, nicht bloß eine Rangzahl einer Abflachung.

Schreibe $k_Y=|Y|-6(m-b)$. Für den effektiven Preis $\kappa_t$ setze bei verschwindender B-Einschränkung ebenfalls null. Sei $i_\Omega$ die Anzahl der nach B-Einschränkung verschwindenden Ω-Terme (oder sonst erkennbar entfallenden Ω-Terme). Setze

$$s_{\rm proj}(J)=i_\Omega+\sum_{t\in Y\setminus J}(2-\kappa_t).$$

Dann ist eine wirkliche Zerlegung der Länge höchstens $|\Omega|+2k_Y-s_{\rm proj}(J)$ konstruiert (rein existenziell, kein Zertifikat erzeugt). Also

$$\boxed{R_K(b)\le |\Omega|+2k_Y-s_{\rm proj}(J),\quad k_Y=|Y|-6(m-b).}\tag{L6}$$

Mit der vorhandenen ungeraden Untergrenze $cb\le R_K(b)$, $c=1626/335$, ergibt sich die neue notwendige Zeile

$$\boxed{3r\ge18m+\Delta_A-(12-c)b+s_{\rm proj}(J).}\tag{L7}$$

Sie gilt für **jede** solche Quotientenbasiswahl J. Der Ausdruck $s_{\rm proj}$ zählt die realen Einsparungen gegenüber einer pauschalen Verdopplung aller nicht eliminierten Y-Terme, nicht einen neuen Split-Defekt. Ohne zusätzlichen Satz darf man ihn nicht durch die Anzahl unabhängiger Quotientenvektoren oder durch $\ell_0$ ersetzen.

### 4.3 Weitere unmittelbare Konsequenzen

Sei $N_2(J)$ die Zahl der effektiven Rang-zwei-Projektionsausgaben der verbliebenen Y-Terme. Ihre Gesamtkosten sind höchstens $k_Y+N_2(J)$. Somit

$$N_2(J)\ge R_K(b)-|\Omega|-k_Y\ge (6-c)(m-b)+cm-r.\tag{L8}$$

Jeder ursprüngliche Y-Term mit $C_t\in K^3\otimes G'$ liegt außerhalb J; seine Split-Ausgabe bleibt unter $\Pi_J$ rein. Er spart mindestens ein Produkt gegenüber dem Zweierpreis (zwei, wenn seine B-Einschränkung verschwindet). Also ist die Anzahl dieser bereits blocklokalen Y-Terme höchstens $s_{\rm proj}(J)$.

Eine zweite, einfachere Zählung ohne Split-Projektionsverdopplung: Eine gewöhnliche Ausgabeprojektion auf $G'$ und B-Einschränkung liefert ein Verfahren, dessen Y-Terme mit Ausgabe im Block höchstens $|Y|-6(m-b)$ an Zahl sind (die übrigen Y-Ausgabespalten müssen den Quotienten spannen). Daher müssen mindestens $R_K(b)-|\Omega|-k_Y$ ursprüngliche Y-Terme mit Ausgabe außerhalb des Blocks eine nichtnullige B-Einschränkung besitzen. Solche Terme werden hier **gemischt** genannt. Diese notwendige Zahl ist keine Behauptung, dass alle gemischten Terme unter jeder Projektion als Produkte erhalten bleiben.

Schließlich ist der Quotient nach $E_A$ selbst besonders straff: Die Y-Split-Ausgabespalten spannen $K^2\otimes(K^{3m}/E_A)$, und der exakte Überschuss ihrer Anzahl über dessen Dimension lautet

$$|Y|-2(3m-\dim E_A)=\Delta_A-2u=\ell_0.$$

An der asymptotischen Ecke ist dieser Überschuss nur $24m/335+o(m)$. Das legt eine gezielte Untersuchung der Produktvektor-Abhängigkeiten modulo dem lokalisierten Ω-Ausgabespann nahe.

## 5. Gerechnet: die alte Ecke und die neue quantitative Abbruchschwelle

Verwende den bereits dokumentierten, reduzierten ungeraden Zahlenrand (keine neue LP-Rechnung, keine Behauptung seiner Realisierbarkeit):

| Größe | Wert |
|---|---:|
| m, r | 335, 1626 |
| n=s, B, q_Y | 192, 156, 24 |
| d, u, Δ_A | 45, 66, 156 |
| Ω, Y | 540, 1086 |
| ρ, p=t_1, dim K_0 | 384, 156, 228 |
| dim V_1=dim E_A | 474 |
| lokalisierte Breite b | 192 |
| eliminierbare Y-Terme 6(m−b) | 858 |
| verbleibende Y-Terme k_Y | 228 |
| Ω+2k_Y | 996 |
| vorhandene Untergrenze für R(192) | ceil(312192/335)=932 |
| maximal zulässige Projektionseinsparung | 64 |
| minimal erforderliche effektive Rang-2-Projektionsausgaben | 164 |

Die alten v=0-Bedingungen schließen den exakten Punkt schon aus. Die **neue** asymptotische Aussage aus L5–L8 ist dagegen homogen: Jede Folge mit r/m→c müsste für jede der Quotientenbasiswahlen J mindestens

$$\frac{54912}{112225}m-o(m)=0{,}4893027400\,m-o(m)$$

Rang-zwei-Projektionsausgaben besitzen; sie dürfte höchstens

$$\frac{21468}{112225}m+o(m)=0{,}1912942749\,m+o(m)$$

Produkte gegenüber der Zweierkappe sparen. Die zweite Zahl folgt aus $[540+2\cdot228]/335-c\cdot192/335$. L7 ohne den neuen Einsparungsterm ist am reduzierten Rand nicht verletzt. Es gibt daher **keine** unbedingte Verbesserung der numerischen Steigung. Die erste hinreichende neue Aufgabe ist, einen gleichmäßig größeren Einsparungsanteil als 0,1912943 m zu erzwingen (oder eine andere extensive Verletzung der Lokalisation). Im 335er Zahlenmodell bedeutet das mindestens 65 eingesparte Produkte, bei Skalierung ist eine proportional positive Überschreitung nötig.

## 6. Hergeleitet: der konstante fehlerfreie Liftraum und seine Pole

Dieser Teil greift den konkreten Wiedereinstieg aus dem vorigen Bericht auf; er ist von L1–L8 unabhängig. Die charakteristikfreie Aussage `mem_E0V_iff` von Paket 21 beschreibt

$$E_0=\ker\psi|_H\cap\ker u_1\cap\ker u_2$$

durch einen konstanten Eingaberaum $G_0\subset K^m$: $h=Q_z\xi\in E_0$ genau dann, wenn $\xi\in G_0\otimes F$. Für jeden solchen Input gibt es eindeutige erste Lifte $\xi_i$, die für konstante ξ ebenfalls konstant gewählt werden können, weil das Liftsystem eine konstante lineare Gleichung ist. Auf Ω gilt mit einer konstanten linearen Funktion φ(ξ) und $D_i=A_i+zB_i$, $D=D_0$:

$$p\xi_i=B_i\phi,\quad q\xi_i=-A_i\phi,\quad Q_z\xi_i=-D_i\phi.$$

Auf Y gelten die konstanten Multiplikatoren $\lambda_i$ für p und q gleichermaßen.

### 6.1 Verbotene Polstützung (neues Lemma L9)

Wähle die erste linke Zeilenfunktion generisch. Die endlichen Nullstellen des linearen Polynoms D_t(z) auf Ω fallen genau in Klassen proportionaler linker Rang-zwei-Matrizen zusammen. Begründung: Für zwei Rang-zwei-Terme kann die Gleichheit der Quotienten $f(A_t)/f(B_t)=f(A_s)/f(B_s)$ für generisches f nur gelten, wenn die beiden Paare proportional sind. Das folgt aus eindeutiger Faktorisierung der linearen Polynome in den drei f-Koordinaten und der Nichtproportionalität der beiden Spalten innerhalb jedes Terms. Alle übrigen Gleichheiten sowie die Gleichheiten mit den konstanten Y-Polquotienten werden durch eine generische Wahl vermieden. Wähle auch alle $f(B_t)\ne0$ auf Ω.

Für jede solche Ω-Polklasse bei z=ρ sind alle linken Spalten in einer gemeinsamen zweidimensionalen Ebene. Kein nichtnulliger $Q_\rho\xi$ darf allein auf dieser Klasse getragen sein: Wähle eine nichtnullige linke Linearform L, die diese Ebene annulliert. Aus der vollen Brent-Identität folgt für jedes ρ die konstante Rückgewinnung

$$\Gamma(B_L Q_\rho\xi)=L\otimes\xi,$$

wobei die linke Linearform L in ihren Koordinaten als Vektor der linken Ausgabeindizes erscheint. Die linke Seite wäre null, die rechte bei ξ≠0 nicht. Insbesondere ist $Q_\rho$ bei jedem ρ injektiv. Dieselbe Identität gibt einen konstanten Links-Inversen für $Q_z$ (wähle eine beliebige nichtnullige linke Koordinatenfunktion und projiziere auf ihre Ausgabezeile).

Sei jetzt ξ∈G_0 konstant und h=Q_zξ∈W∩E_0. Dann müssen $a_i^2h$ für i=1,2 in J liegen. Auf Ω lautet dieser Vektor $-D_i^2\phi/D$, auf Y hat er keinen Pol. An jedem Ω-Pol hat er höchstens einen einfachen Pol, dessen Residuum auf der zugehörigen Ω-Klasse getragen ist. Da er in J liegt, hat er eine rationale Eingabe; mittels des konstanten Links-Inversen hat diese höchstens einen einfachen Pol. Das Residuum des Vektors ist folglich von der Form $Q_\rho\eta$, also nach der vorstehenden verbotenen Stützung null.

An jedem Ω-Term t ist bei $D_t(\rho)=0$ mindestens eines von $D_{1,t}(\rho),D_{2,t}(\rho)$ nichtnull, weil seine beiden linken Spalten unabhängig sind. Aus dem Verschwinden der entsprechenden Residuen folgt $\phi_t=0$. Also $h|_\Omega=0$. Die kombinierte c-Injektivität auf H (schon die einzelne gute Richtung) erzwingt h=0 und damit ξ=0.

$$\boxed{\{\xi\in G_0:Q_z\xi\in W\}=0.}\tag{L9}$$

### 6.2 Was hier nicht folgt

Der Schnitt $Z_0:=\{\xi\in G_0\otimes F:Q_z\xi\in W\}$ darf rationale Eingabekoeffizienten besitzen, die an den verschiedenen Polen jeweils die betroffenen Koordinaten von φ verschwinden lassen. L9 besagt nicht $Z_0=0$. Es besagt lediglich, dass Z0 keinen nichtnulligen konstanten Vektor enthält; seine polynomialen Minimalindizes sind daher alle positiv und seine Gradmasse mindestens $\dim Z_0$.

Aus Rang-Nullität ist $\dim E_0\ge n-B-2T$ (jede der beiden Fehlerabbildungen auf E hat Rang höchstens T), und $\dim Z_0\ge n-B-2T-v$. Am asymptotischen Zahlenrand muss die neue Gradmasse also mindestens $36m/335-o(m)$ betragen. Dies ist nicht ohne weiteres ein Teil der Mehrgradmasse $H_{\rm hi}$ der vollen Brent-Syzygien. Ein Schnitt oder eine Nebenbedingung in einem polynomialen Modul kann selbst höhere Minimalindizes erzeugen, obwohl die umgebenden Basisindizes alle ≤1 sind. Eine entsprechende Gradübertragung auf die volle Syzygienmatrix ist offen; die beiden Gradzahlen werden nicht addiert. Der exakte Rand v=0 würde durch L9 ausgeschlossen, aber dieser Ausschluss allein liefert keine asymptotische Rangverbesserung.

## 7. Gerechnet: echte Kontrolle und ein abstraktes Hindernis für die Elimination

### 7.1 GF(3)-Kontrollen für L1/L2

Exakt modulo 3, auf derselben vorhandenen Pappus-Datei und demselben sich aufhebenden Zusatzpaar wie im vorigen Bericht. Keine neuen kürzeren Verfahren. Die vollen Brent-Gleichungen des Originals wurden im vorigen Durchgang über alle 6084 Koeffizienten nachgerechnet; das Zusatzpaar hat identische Eingaben und entgegengesetzte Ausgaben und hebt sich daher algebraisch auf. Diesmal wurde nur die neue konstante Koeffizientenraum-Aussage gerechnet.

| Größe | GF(3)-64er | mit aufhebendem Paar (66) |
|---|---:|---:|
| dim K_0 | 14 | 12 |
| dim polynomialer Syzygien Grad ≤1 | 28 | 25 |
| t_1 | 0 | 1 |
| dim V_1 | 14 | 14 |
| dim E_A | 14 | 15 |
| dim E_B | 14 | 15 |
| V_1 ⊆ E_A∩E_B | ja | ja |
| Spann aller Zeilen der V_1-Koeffizienten | 13 | 13 |

Reproduktion: bilde P0,P1,P2 aus den vier Slots. Gauß-Elimination modulo 3 gibt K0 als Kern ihrer vertikalen Verkettung. Für K≤1 löse das Blocksystem

```
[P0  0 ] [a] = 0
[P1  P0] [b]
[P2  P1]
[0   P2]
```

Extrahiere aus einer Kernbasis alle a- und b-Vektoren und bilde deren Spann. Berechne die Ω_A- bzw. Ω_B-Ausgabespanns aus den tatsächlichen Ausgabevektoren der jeweiligen Rang-zwei-Terme; prüfe Inklusion durch unveränderten Rang beim Hinzufügen der V_1-Basis. Für den letzten Tabellenwert zerlege jeden Koeffizientenvektor in seine drei m-dimensionalen Zeilen und berechne den gemeinsamen Rang. Diese Kontrolle bestätigt L1 auch in einem Beispiel mit positivem Minimalindex, testet aber nicht die Nähe zur asymptotischen Ecke (b=m in beiden Beispielen).

### 7.2 Warum Produktform und Quotientenrang allein die 65 Einsparungen nicht liefern

**Hergeleitet (abstraktes Gegenmodell, kein Brent-Verfahren):** Über Q sei $V=Q^3$, $D=\operatorname{span}(e_2,e_3)$. Wähle sechs verschiedene positive rationale Zahlen $t_i$, z.B. 1,…,6, und die reinen Tensoren

$$y_i=(1,t_i^3),\quad q_i=(1,t_i,t_i^2),\quad v_i=y_i\otimes q_i\in Q^2\otimes V.$$

Die sechs v_i bilden eine Basis: ihre Koordinaten sind (bis auf Reihenfolge) $1,t_i,t_i^2,t_i^3,t_i^4,t_i^5$, also Vandermonde. Im Quotienten nach $Q^2\otimes D$ entsprechen ihre Bilder den y_i; je zwei davon sind unabhängig. Wähle beliebige zwei i,j als Quotientenbasis, projiziere längs ihrer v_i,v_j auf $Q^2\otimes D$. Für jeden verbleibenden k schreibe $y_k=a y_i+b y_j$, mit a,b≠0. Der projizierte Vektor ist

$$a y_i\otimes(q_k-q_i)+b y_j\otimes(q_k-q_j).$$

Die beiden Differenzen in D sind unabhängig: ihre Determinante in den letzten zwei Koordinaten ist bis auf Vorzeichen $(t_k-t_i)(t_k-t_j)(t_j-t_i)\ne0$. Deshalb hat **jeder** der vier verbliebenen Vektoren Rang zwei, gleichgültig, welche Quotientenbasis gewählt wurde. Die maximale pauschale Verdopplung ist also im abstrakten Produktvektorproblem unvermeidbar.

Direkte Summen solcher Blöcke vervielfältigen das Hindernis. Das widerlegt keine behauptete Schranke für echte Brent-Verfahren; die Eingabe-/Ausgabekopplung fehlt in diesem Modell. Es zeigt jedoch, dass die nächste Behauptung nicht als reines Auswahllemma für Produktvektorbasen mit vollem Quotientenrang formuliert werden sollte. Gerade die zusätzliche Brent-Struktur muss benutzt werden.

## 8. Offen: nächster Angriff und Entscheidung

Der Polgradstrang hat jetzt eine neue Brücke zur alten LR-/Konik-Rahmen-Frage gebaut: Der problematische Rand erzwingt einen **kleinen konstanten Ω-Ausgabeblock** mit fast vollständiger linearer Syzygiennormalform. Der noch fehlende Kostenabschlag lässt sich als konkrete Eliminierungsfrage formulieren:

> Für tatsächliche Zerlegungen mit dem aus L1–L5 erzwungenen nahezu extremalen Rahmen finde eine Quotientenbasis J aus den Y-Split-Ausgabespalten, so dass der Einsparungsterm in L6 um einen festen proportionalen Betrag über 21468/112225·m liegt. Oder liefere eine andere quantitative Unverträglichkeit der gekoppelten Split-Eingabezeilen $x_t\otimes\beta_t$ mit den Split-Ausgabespalten $y_t\otimes C_t$.

Am 335er Zahlenrand sind dafür 65 Einsparungen statt 64 nötig; die Zahl muss bei Skalierung proportional wachsen. Die bloße Lokalisierung und die Produktform genügen dafür nicht (Vandermonde-Zeuge). Naheliegend ist, die konstanten Liftquellen von Paket 21 und die linearen Paarbedingungen auf Y_A∩Y_B gerade in die gemischten Quotientenrelationen einzusetzen. Der zusätzliche reine-Y-Fehlerabzug und die alte (9′)-Projektion wurden in diesem Durchgang nicht neu angegriffen. Eine zweite mögliche Route wäre, die in L9 erzwungene Minimalgradmasse von Z0 gegen das gemeinsame Polbudget abzurechnen; dafür fehlt ein gradtreuer Übergang in die volle Brent-Syzygienmatrix.

**Selbstkritische Bilanz:** L1–L8 sind neue Prosaherleitungen und ein echter struktureller Fortschritt; L9 schließt nur konstante Eingaben in der zweiten Liftstufe aus. Kein allgemeiner Gewinn in r/m bewiesen, kein Ausschluss des gesamten asymptotischen Rands. Die Quellen aus dem vorigen Bericht werden übernommen; eine unabhängige Gegenlesung insbesondere der drei Rahmenwahlen in §3.2 und der Indexidentifikation der Split-Abflachung in §4 ist erforderlich. Das abstrakte Modell ist kein reales Matrixmultiplikationsverfahren. Keine Änderungen an der laufenden Einreichung oder am Repository.
