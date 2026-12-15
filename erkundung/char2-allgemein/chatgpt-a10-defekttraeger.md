Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — weiterer Angriff: statischer Rahmen und Nichtinzidenzbarriere

## 0. Ergebnis zuerst

**hergeleitet. Neuer Teilausschluss (Chart F der A₁₀-Landkarte).** Für jede hypothetische A₁₀-Zerlegung der Länge 49 im Haushalt U8, also mit eindimensionalem Operatordefekt $D_{\rm op}=Fk$, gilt für jede nichtinzidente Ω-Stelle:

$$\boxed{|\operatorname{supp}z_\omega|\ge 5.}$$

Ein nichtinzidenter Vierpunktträger ist unmöglich, **ohne Annahmen an die Regularität der Y-Punkte, die Reinheit der Träger, die Sondergeraden oder die Primitivität von $\kappa$**. Bisher waren in der Chart-Landkarte für Nichtinzidenz die Trägergrößen ab vier offen. Der neue Beweis benutzt die symmetrischen Quadrate der Punktvektoren und deren Kontraktion mit der Rohgeradennormalen. Es ist keine Enumeration.

**hergeleitet.** Ist ein nichtinzidenter Träger genau fünfpunktig, so gilt noch wesentlich mehr:

1. Der gemeinsame Defektträger $K=\operatorname{supp}k$ besteht genau aus drei verschiedenen kollinearen Punkten auf einer Geraden $L_D$. Keiner liegt auf der Rohgeraden $L_\omega$ der betreffenden Stelle.
2. Die übrigen zwei Trägerpunkte liegen auf $L_\omega$ und sind vom Schnittpunkt $Q=L_D\cap L_\omega$ verschieden.
3. Es gibt eine gemeinsame Nichtnullrichtung $h_D\in F^3$ und eine Linearform $G_D$ auf $L_D$. Für die beiden gemischten Relationen gilt die binäre Identität $F_i|_{L_D}\cdot h_D=\ell_i|_{L_D}G_D$. Die H-Richtung $h_\omega$ der Fünfpunktstelle ist proportional zu $h_D$.
4. **$Tk\in Fk$ und $Nk\in Fk$.** Insbesondere ist der Operatordefekt eine gemeinsame Eigenlinie. Ist diese Invarianz nicht gegeben, hat jede nichtinzidente Stelle mindestens sechs Trägerpunkte.
5. Falls $\kappa\cdot h_D$ nicht die Nullkubik ist (insbesondere bei $K_0=0$), gibt es insgesamt höchstens zwei nichtinzidente Fünfpunktstellen, darunter höchstens eine auf einer gewöhnlichen Rohgeraden. Diese Schranke zählt Stellen, nicht nur verschiedene Geraden.

**hergeleitet.** Ein weiterer Hebel für den Dreierdefekt: Sind die drei Defektblöcke eindimensional, so spannen sie einen dreidimensionalen, unter $T,N$ skalar wirkenden binären Quadrikraum. Dieser lässt sich in der hypothetischen Zerlegung durch drei beliebige verschiedene Punkte derselben Geraden neu zerlegen, ohne die elf Ω-Daten zu verändern. Ist $L_D$ von allen Rohgeraden verschieden, müssen mindestens drei verschiedene aktive Schnittpunkte mit $L_D$ vorkommen. Bei genau drei kann der Nichtinzidenzanteil vollständig in Geradenlage überführt werden. §4 formuliert die exakten Bedingungen und eine weitere Ausschlussfolge.

**hergeleitet.** Der daneben verfolgte Astra-Anschluss ergibt, dass der Syzygienraum in ursprünglichen rechten Koordinaten über dem Konstantenkörper definiert ist. Auch der gemeinsame Sternkern und seine freie Rückkehrabbildung können in einem konstanten Rahmen beschrieben werden. Das hilft bei der Trennung wirklicher Pencils von künstlichen Modellen, schließt aber den gemischten Ergänzungskanal nicht aus.

**offen.** Dies ist ein neuer Ausschluss innerhalb des bislang offenen Nichtinzidenzbereichs, **kein vollständiger Ausschluss von U8 oder A₁₀**. Die Rangaussage $R_K(\langle3,2,10\rangle)=50$ für $2\ne0$ bleibt offen. Der vorliegende Beweis ist noch unabhängig gegenzulesen. Keine neue Verfahrenssuche, kein Lean-Lauf, keine Repo-Änderung.

## 1. Lesestand, Rahmen und Quellen

**übernommen (Quelle: GitHub, main).** Lesestand: [`82d2ea04d90b893e079d1b0da918b00162bd7b7c`](https://github.com/Justus42/matmul-rank-n2m/commit/82d2ea04d90b893e079d1b0da918b00162bd7b7c), erneut als Kopf von `main` bestätigt. Alle Repo-Verweise beziehen sich auf diesen Commit. Der Bericht setzt die vorangegangene lokale Datei `chatgpt-a10-neue-werkzeuge.md` fort, insbesondere deren §3 (Dualspalt null). Die ältere Normalform und ihre Eingänge werden nicht erneut vollständig aus Brent bewiesen.

**übernommen (Quelle: Repo, folgende Abschnitte).** AF = [A-Familie](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), §§1.1–1.3, 2.1–2.4, 3.1–3.4, 4.1–4.2, 7.1. U = [A₁₀ ungerade](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), §§1, 2.1–2.5, 3.1 (insbesondere (19),(20)). GO = [Globale Operatorstarrheit](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md), §§1–3 und §4.3; Q7–Q13. CL = [Chart-Landkarte](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md), §§1–5. BR = [A₁₀-Brücke](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/chatgpt-a10-bruecke.md), §§1–4. Die Abschnitte zur Restriktion wurden benutzt, um eine Wiederholung der erfolglosen 44er-Brücke bei $L=18$ zu vermeiden. Die ältere Datei BR hat stellenweise beim Kopieren verlorene Formeln; die mathematischen Eingänge dazu sind direkt in AF (35)–(38) nachgelesen.

**übernommen (Quelle: AF §§0–3; U §§1,2.1–2.3,3.1).** Im Folgenden ist $A=F^3$ der linke Punktvektorraum, $H_c=F^3$ der H-Koeffizientenraum und $W=A\otimes H_c\oplus Fg$ der zehn-dimensionale rechte Zeilenraum. $g$ bezeichnet die eine Ergänzungsrichtung. Alle Rechnungen finden über einem unendlichen gemeinsamen Körper $F$ statt (generische Koordinatenwahl nach Erweiterung zulässig; ein Algorithmus über K wäre auch ein Algorithmus über F). Die beiden gemischten Relationen sind $R_i=(F_i,-\ell_i)$, $i=1,2$, mit $F_i$ H-wertigen Quadriken und unabhängigen Linearformen $\ell_i$. Es sei

$$\kappa=\ell_2F_1-\ell_1F_2,\qquad P_*=\{\ell_1=\ell_2=0\}.$$

**übernommen (Quelle: AF (13),(18)–(23); U (3),(5),(19),(20)).** Der Raum $\mathcal V\subset A\otimes W$ hat Dimension 19, ist das Annihilatorbild des elf-dimensionalen Syzygienraums und zerfällt direkt:

$$\mathcal V=\bigoplus_P X_P,\qquad X_P\subseteq\{P\otimes(P\otimes h,x):F_i(P)h=\ell_i(P)x\ (i=1,2)\}.$$

Die Y-Punkte werden in der affinen Karte $P_0=1$ normiert. Die beiden Endomorphismen $T,N$ sind blocktreu. Für jede Ω-Stelle gilt $a_0=1$, $a,b$ unabhängig, $h_\omega\ne0$, und

$$q=(a\otimes h_\omega,x),\quad p=(-b\otimes h_\omega,y),\quad z_\omega=a\otimes q,\quad Tz_\omega=l_\omega=b\otimes q-a\otimes p,\quad Nz_\omega=n^{\rm row}_\omega=-b\otimes p.$$

$\pi_f$ bedeutet Kontraktion des ersten A-Faktors mit $f\in A^*$, $\pi_0=\pi_{e_0^*}$. Der lineare Operator $A_f$ multipliziert auf $X_P$ mit $f(P)$; es gilt $\pi_f=\pi_0 A_f$. Für die Normale $n_\omega$ von $L_\omega=\mathbb P(\operatorname{span}(a,b))$ hat man

$$A_{n_\omega}z_\omega\in D_{\rm op}:=\ker(\pi_0,\pi_0T,\pi_0N).$$

U9 hat $\dim D_{\rm op}=0$, U8 hat $\dim D_{\rm op}=1$. Wir schreiben im zweiten Fall $D_{\rm op}=Fk$ und $A_{n_\omega}z_\omega=s_\omega k$. Nichtinzidenz bedeutet $s_\omega\ne0$. Achtung: $D_{\rm op}$ ist weder der gemeinsame Sternkern D (Dimension 3) noch dessen innerer Rückkehrkern $D_0=0$ noch der Kubikkern $K_0$.

## 2. Ansatz 1 — statischer Syzygienraum und Ergänzungskanal

**hergeleitet.** Die vollständige Invarianz im vorangegangenen Bericht erlaubt einen zusätzlichen Schluss über den bewegten Rahmen. Arbeite zunächst in den ursprünglichen konstanten Eingabekoordinaten, vor dem rationalen rechten Basiswechsel in die A-Normalform. Wähle die linke Normierungsrichtung $x_0$ konstant, nach Bedarf über einer Konstantenkörpererweiterung. Der generische Parameter sei $z$. Auf Y hat jede ursprüngliche linke Zeile Rang eins; ihre normierte Richtung $P$ ist also statisch. Die beiden ursprünglichen rechten Koeffizientenzeilen seien $p_t^0,q_t^0$, so dass die bewegte rechte Zeile $q_t(z)=q_t^0-zp_t^0$ und ihre Begleitzeile $p_t(z)=p_t^0$ sind (einheitliche Vorzeichenkonvention). Auf einem Y-Punktblock ist $X_P(z)=P\otimes W_P(z)$, wo $W_P(z)$ die Spanne der $q_t(z)$ dieses Blocks ist.

**hergeleitet.** AF (20),(25) und die Blocktreue von $T$ implizieren $P\otimes p_t(z)=\beta_t(P\otimes q_t(z))-T(P\otimes q_t(z))\in X_P(z)$. Somit liegen in $W_P(z)$ außer allen $q_t(z)$ auch alle $p_t^0$. Da $q_t^0=q_t(z)+zp_t^0$, folgt in ursprünglichen rechten Koordinaten

$$W_P(z)=\operatorname{span}_F\{p_t^0,q_t^0:t\in Y_P\}.$$

Die Inklusion in beiden Richtungen ist wichtig: Es genügt nicht, dass die rechten Zeilen selbst auf der Punktklasse projektiv statisch wären; das wäre im Allgemeinen falsch. Vielmehr ist der gesamte rechte Blockraum statisch. Der Syzygienannihilator $\mathcal V(z)=\bigoplus_P P\otimes W_P(z)$ ist daher konstant, und folglich ist auch sein Annihilator $\mathcal X(z)=\ker M'_z$ konstant. Der Wechsel zurück zu den ursprünglichen Koordinaten wirkt nur als invertierbare Basisänderung; die Aussage betrifft den Raum vor dieser Änderung.

**hergeleitet.** Der gemeinsame Sternkern lässt sich aus $\mathcal X$ ohne Auswertungskoordinaten rekonstruieren:

$$D=\{y\in Y_{\rm Eingabe}:\forall x\in A\ \exists y'\in Y_{\rm Eingabe}\ :\ x\otimes y-x_0\otimes y'\in\mathcal X\}.$$

Die Existenzbedingungen können auf einer konstanten Basis von A als lineares System geschrieben werden. Die Lösung $y'$ ist eindeutig, weil $\mathcal X\cap(x_0\otimes Y_{\rm Eingabe})=0$ (Injektivität des normierten rechten Auswertungsraums). Damit sind D und $E_y(x)=y'$ über dem Konstantenkörper definiert, ebenso die Rückkehrabbildung $\mu_D$. Aus dem vorangegangenen Bericht ist $\mu_D$ injektiv mit Bilddimension neun. Man kann also eine konstante Basis des dreidimensionalen D wählen, daraus die neun konstanten Rückkehrkoordinaten gewinnen und einen konstanten Ergänzungsvektor hinzufügen.

**hergeleitet.** In diesem festen Rahmen kann man auf Ω sogar die H-Anteile der ursprünglichen rechten Koeffizientenzeilen direkt abgleichen. Schreibe die nichtnormierte linke Zeile als $A_t+zB_t$, wobei $A_t,B_t$ unabhängig sind. Der normalisierte H-Anteil der rechten Zeile hat die Form $(A_t+zB_t)\otimes h_t(z)/u_t(z)$ mit $u_t(z)=(A_t+zB_t)(x_0)$. Kontraktion mit zwei konstanten dualen Richtungen, welche $A_t,B_t$ trennen, zeigt, dass sowohl $h_t(z)/u_t(z)$ als auch $z h_t(z)/u_t(z)$ linear-polynomiale Vektoren in z sind. Daher ist $h_t(z)/u_t(z)$ konstant. Dies ist der direkte Pencil-Abgleich, kein Veronese-Modell.

**offen.** Diese Starrheit fixiert den gemeinsamen linearen H-Rahmen, nicht die beiden gemischten Relationen als reine H-Relationen. Der eindimensionale Ergänzungskanal bleibt bestehen. Für die Restriktion auf neun Rückkehrkoordinaten liefert AF (37) bei $L=18$ nur $R(\langle3,2,9\rangle)\le45+\delta_H$, selbst bei verschwindendem Mischrang also keinen Widerspruch. Der konstante Rahmen ist zudem mit der alten binären Normalform vereinbar. Es ist hier nicht gezeigt, dass er eine neue Ausschlussbedingung jenseits der bereits vorhandenen AF-Geometrie erzwingt. Ansatz 1 endet an dieser Stelle; kein erneuter Abstieg auf Länge 44 behauptet.

## 3. Ansatz 2 — eine neue allgemeine Nichtinzidenzbarriere

### 3.1 Defektträger, Kontraktion und Trägergröße

**hergeleitet.** Schreibe $K=\{P:k_P\ne0\}$ mit $k=\sum_{P\in K} k_P$ und $k_P=P\otimes(P\otimes h_P,x_P)$, $P_0=1$. Aus $\pi_0 k=0$ folgt

$$\sum_{P\in K}P\otimes h_P=0,\qquad \sum_{P\in K}x_P=0.\tag{D1}$$

Sind die Punktvektoren von K unabhängig, so ist jedes $h_P=0$. Dann erzwingen die lokalen gemischten Gleichungen $\ell_i(P)x_P=0$. Ein Nichtnullwert $x_P$ ist also nur am einzigen Punkt $P_*$ möglich, und die zweite Gleichung in (D1) verbietet auch diesen. Somit sind die Punktvektoren von K abhängig. Insbesondere $|K|\ge3$, und bei $|K|=3$ sind die drei Punkte notwendig kollinear. Dieser Beweis gilt auch bei $P_*$ als einem der Punkte. Er braucht keinen A₉-Abstieg.

**hergeleitet. Lemma (Nichtinzidenz-Rang).** Setze $k_c=|K|$, $d=\dim\langle P:P\in K\rangle\in\{2,3\}$ und $t_\omega=|\operatorname{supp}z_\omega\cap L_\omega|$. Für eine nichtinzidente Stelle gilt

$$r_\omega=|\operatorname{supp}z_\omega|=k_c+t_\omega,\qquad \boxed{r_\omega\ge d+3}.\tag{D2}$$

Ist K kollinear, gilt darüber hinaus

$$\boxed{t_\omega\ge2,\qquad r_\omega\ge k_c+2}.\tag{D3}$$

**hergeleitet. Beweis.** Setze $n=n_\omega$. Aus $n(P)z_{\omega,P}=s_\omega k_P$ mit $s_\omega\ne0$ folgt: K liegt vollständig außerhalb $L_\omega$, die Nichtnullkomponenten außerhalb $L_\omega$ sind genau die K-Komponenten, und dort gilt $z_{\omega,P}=s_\omega k_P/n(P)$. Wegen der Blocktreue von $T,N$ sind auch die Träger von $l_\omega,n^{\rm row}_\omega$ im Träger von $z_\omega$ enthalten.

**hergeleitet.** Projiziere auf den H-Teil $A\otimes A\otimes H_c$ und kontrahiere den letzten Faktor mit einem Funktional, das $h_\omega$ auf 1 abbildet. Die drei Bilder von $z_\omega,l_\omega,n^{\rm row}_\omega$ sind exakt

$$a\otimes a,\qquad b\otimes a+a\otimes b,\qquad b\otimes b.\tag{D4}$$

Sie spannen den dreidimensionalen symmetrischen Quadrat-Tensorraum der Rohgerade (symmetrische Tensoren, nicht eine stillschweigende Identifikation mit einem Quotienten in kleiner Charakteristik). Alle drei werden durch Kontraktion des ersten Faktors mit n annulliert. Das gilt auch für die Beiträge der inzidenten Y-Punkte einzeln. Folglich liegen die Beiträge der außerhalb liegenden Punkte K sämtlich in

$$\ker(c_n|_{S_K}),\qquad S_K=\operatorname{span}\{P\otimes P:P\in K\},\quad c_n=n\mathbin{\lrcorner}(-).$$

**hergeleitet.** Weil $c_n(P\otimes P)=n(P)P$ und jedes $n(P)\ne0$, hat $c_n|_{S_K}$ Rang genau d. Daher hat sein Kern Dimension $\dim S_K-d\le k_c-d$. Die $t_\omega$ inzidenten Punkte tragen höchstens $t_\omega$ weitere Quadrat-Richtungen bei. Aus (D4) folgt

$$3\le \dim S_K-d+t_\omega\le k_c-d+t_\omega=r_\omega-d.$$

Das beweist (D2). Sind die K-Punkte kollinear, so ist $\dim S_K\le3$, während d=2; damit $3\le1+t_\omega$. Das ist (D3). □

**hergeleitet. Korollar.** Nichtinzidente Vierpunktträger sind ausgeschlossen: Nach (D1) ist $d\ge2$, also $r_\omega\ge5$. Falls $r_\omega=5$, kann K nicht nichtkollinear sein (d=3 würde $r_\omega\ge6$ ergeben). Im kollinearen Fall gibt (D3) $k_c\le3$, also $k_c=3$ und $t_\omega=2$. Damit ist jeder nichtinzidente Fünfpunktträger ein Zweipunktträger auf seiner eigenen Rohgeraden plus genau derselbe kollineare Dreierdefekt außerhalb. Diese Schlussfolgerung gilt für alle Blockdimensionen und Singularitäten.

### 3.2 Drei Defektpunkte: binäre Interpolation

**hergeleitet.** Es seien nun $K=\{P_1,P_2,P_3\}$ drei kollineare Punkte auf $L_D$. Es gibt bis auf gemeinsamen Faktor genau eine lineare Abhängigkeit $\sum_{i=1}^3\lambda_i P_i=0$, alle $\lambda_i\ne0$. Aus (D1) folgt $h_{P_i}=\lambda_i h_D$ mit einem gemeinsamen $h_D\ne0$ (sonst wieder der Widerspruch des reinen Ergänzungsträgers). Aus $\sum_i x_{P_i}=0$ folgt, dass $x_{P_i}=\lambda_i G_D(P_i)$ für eine eindeutige Linearform $G_D$ auf dem zweidimensionalen Vektorraum der Geraden $L_D$: Die drei gewichteten Werte erfüllen genau die eine lineare Abhängigkeit der Auswertungen an $P_i$. Die lokalen Relationen liefern an allen drei Punkten

$$F_j(P_i)\cdot h_D=\ell_j(P_i)G_D(P_i),\quad j=1,2.$$

Eine binäre homogene Quadrik mit drei verschiedenen projektiven Nullstellen ist null. Also gelten die beiden Gleichungen auf ganz $L_D$. Insbesondere teilt die Geradengleichung von $L_D$ die Kubik $\kappa\cdot h_D$, falls diese nicht null ist. Dies ist ein **Defektgeradenfaktor**: $L_D$ muss keine tatsächliche Ω-Rohgerade sein.

**hergeleitet.** Dasselbe Argument ist auf jeden $k'\in\ker\pi_0$ mit Träger enthalten in K anwendbar, auch auf $Tk$ und $Nk$ (Blocktreue und Definition von $D_{\rm op}$). Es liefert $k'_{P_i}=\lambda_i P_i\otimes(P_i\otimes h',G'(P_i))$, wobei $h'=0$ genau dann, wenn $k'=0$. Die zu $h'$ gehörige Linearform $G'$ ist eindeutig: Mindestens eine der beiden unabhängigen $\ell_j$ ist auf $L_D$ nicht identisch null; man kann sie im binären Polynomring kürzen.

**hergeleitet.** Für eine nichtinzidente Stelle mit Normale n ist $n$ auf dem Vektorraum von $L_D$ nicht null. Für $k'=k,Tk,Nk$ setze

$$w(k')=s_\omega\sum_{i=1}^3\frac{k'_{P_i}}{n(P_i)}.$$

Dies sind exakt die drei außerhalb $L_\omega$ gelegenen Beiträge zu $z_\omega,l_\omega,n^{\rm row}_\omega$, denn $T,N$ kommutieren mit $A_n$. Jeder erfüllt $\pi_n w(k')=s_\omega\pi_0 k'=0$. Der H-Teil von $w(k')$ liegt in den symmetrischen Quadrat-Tensoren auf $L_D$, tensoriert mit der einen Richtung $h'$. Der Kern der Kontraktion mit n auf dem binären symmetrischen Quadrat ist die Linie $F(Q\otimes Q)$ für $Q=L_D\cap L_\omega$. (Wähle eine Basis $Q,R$ des Geradenraums mit $n(R)\ne0$; die Kontraktionen der beiden übrigen Basisquadrate sind unabhängige Vielfache von Q und R.) Der H-Teil hat folglich die Form eines Vielfachen von $Q\otimes Q\otimes h'$. Für $k'\ne0$ ist der Vielfache nicht null, da die drei verschiedenen Punktquadrate $P_i\otimes P_i$ unabhängig sind und alle $\lambda_i/n(P_i)$ ungleich null sind. Der Ergänzungsanteil ist ebenso ein Vielfaches von Q im ersten Faktor; aus der binären Identität ergibt sich insgesamt

$$w(k')\in F\bigl(Q\otimes(Q\otimes h',G'(Q))\bigr).\tag{D5}$$

Hier darf Q homogen gewählt werden. Eine nichtnormierte Darstellung ändert nur den Vielfachen. Auch ein Schnittpunkt im Unendlichen ist zulässig. Aussage (D5) lässt sich alternativ aus der expliziten Interpolation der drei Vektoren und der Injektivität ihres H-Teils ablesen.

### 3.3 Fünfpunktträger erzwingen den gemeinsamen Eigenkanal

**hergeleitet. Satz.** Wenn auch nur eine nichtinzidente Stelle genau fünf Trägerpunkte hat, dann sind $Tk$ und $Nk$ proportional zu k.

**hergeleitet. Beweis.** Nach §3.1 besteht ihr Träger aus K und zwei verschiedenen Punkten $U,V$ ihrer Rohgeraden. Nach (D5) können die drei außerhalb gelegenen Beiträge in den drei H-Gleichungen durch den einen virtuellen Punkt Q ersetzt werden. Die drei symmetrischen Quadrate in (D4) müssen daher von den Punktquadraten von $Q,U,V$ getragen werden. Fiele Q mit U oder V zusammen, gäbe es nur zwei Quadrat-Richtungen, Widerspruch. Die drei Punktquadrate sind also unabhängig und bilden eine Basis des binären symmetrischen Quadrat-Tensorraums.

**hergeleitet.** Betrachte die unkontrahierte H-Gleichung für $z_\omega$, also $a\otimes a\otimes h_\omega$. Wende auf den ersten beiden Faktoren diejenige lineare Form an, welche den Q-Basiskoeffizienten extrahiert und die Quadrate von U,V annulliert. Nach (D5) ist dieser Koeffizient ein Nichtnullvielfaches von $h_D$. Auf der linken Seite ist er ein Vielfaches von $h_\omega$. Somit $Fh_D=Fh_\omega$. Wende dieselbe Koeffizientenprojektion auf $l_\omega$ und $n^{\rm row}_\omega$ an. Die H-Koeffizienten von $Tk,Nk$ müssen ebenfalls in $Fh_\omega$ liegen; falls sie null sind, sind die betreffenden Vektoren nach §3.2 null. Die Eindeutigkeit von $G'$ zu $h'$ zeigt $Tk,Nk\in Fk$. □

**hergeleitet.** Die Eigenlinienfolgerung ist stärker als die bloße Geradenlage des Defekts. Im Dreierdefekt gilt sie außerdem schon dann, wenn mindestens einer der drei Defektblöcke $X_{P_i}$ eindimensional ist: Auf diesem Block ist $T$ beziehungsweise $N$ skalar; die gemeinsame H-Richtung von $Tk$ beziehungsweise $Nk$ ist durch diesen einen Block festgelegt. Die Eindeutigkeit des binären G liefert die gleiche Skalarwirkung auf dem ganzen k. Dagegen folgt ohne diese Zusatzannahmen keine simultane Invarianz aus der Kollinearität allein.

**hergeleitet.** Für jede gemeinsame Eigenlinie $Fk$ sind ihre nichtnulligen Blockanteile gemeinsame Eigenrichtungen mit denselben Eigenwerten $\tau,\nu$ von $T,N$. Das folgt durch Projektion der beiden Eigenvektorgleichungen. Das zugehörige Polynom $\beta^2-\tau\beta+\nu$ hat zwei verschiedene Nullstellen im gemeinsamen Zerfällungskörper: Die Begleitmatrix auf $X_P^2$ ist diagonalisierbar und erhält den zweidimensionalen Raum $(Fk_P)^2$, dessen eingeschränkte 2×2-Begleitmatrix nicht skalar ist. Eine doppelte Nullstelle wäre unvereinbar mit Diagonalisierbarkeit. Eine gemeinsame Eigenlinie bedeutet hier nicht notwendig ein gemeinsames invariantes Komplement in einem größeren Block.

### 3.4 Kubikbudget: höchstens zwei nichtinzidente Fünfpunktstellen

**hergeleitet.** Alle nichtinzidenten Fünfpunktstellen haben dieselbe H-Richtung $Fh_D$ aus dem einzigen k. Jede ihrer Rohgeraden teilt $k_D=\kappa\cdot h_D$ nach AF (13). Dazu kommt der Faktor $L_D$, der von sämtlichen Rohgeraden solcher Stellen verschieden ist. Ist $k_D\ne0$, kann es daher höchstens zwei verschiedene Rohgeraden solcher Stellen geben.

**hergeleitet.** Auf einer festen Rohgeraden kann dieselbe H-Richtung höchstens einer Ω-Stelle gehören. Zum Beweis benutze die eindeutige binäre Linearform G zu h (wie in §3.2) und schreibe $\eta_h(P)=(P\otimes h,G(P))$ auf dem Rohgeradenraum. AF (13) erzwingt $q=\eta_h(a)$, $p=-\eta_h(b)$, bei konsistenter Skalierung. Die Abbildung $(v,w)\mapsto [v\otimes\eta_h(w)]$ nach $(A\otimes W)/\mathcal V$ ist auf diesem zweidimensionalen Raum alternierend, denn $v\otimes\eta_h(v)\in\mathcal V$ nach der binären Identität. Ihr Bild ist höchstens eindimensional (sie faktorisiert über das äußere Quadrat). Die Klasse $[b\otimes q]$ zweier Stellen mit gleicher Geraden- und H-Richtung wäre daher proportional, entgegen der Θ-Basisbedingung. Skalierungen von h ändern dies nicht. Es gibt also höchstens zwei **Stellen**, nicht nur zwei Geraden.

**hergeleitet.** Unter diesen höchstens zwei Fünfpunktstellen kann höchstens eine gewöhnliche Rohgerade vorkommen. Falls $L_D$ gewöhnlich ist, würden zwei weitere gewöhnliche Geraden die Kubik $k_D$ vollständig faktorisieren, aber keiner ihrer drei Faktoren ginge durch $P_*$, entgegen $k_D(P_*)=0$. Falls $L_D$ eine Sondergerade ist, liefert die binäre Gleichung $F_i(P_*)\cdot h_D=0$. Wegen $\ell_1(P_*)=\ell_2(P_*)=0$ hat $k_D$ dort Verschwindungsordnung mindestens zwei. Ein Produkt aus $L_D$ und zwei gewöhnlichen Geraden hätte Ordnung eins. Auch dies ist unmöglich. Die Argumentation benötigt weder die Primitivität von $\kappa$ noch die Regularität der drei Defektpunkte. Voraussetzung ist ausdrücklich $k_D\ne0$; bei $h_D\in K_0$ kann dieses Kubikbudget nicht verwendet werden.

## 4. Zusatz zum selben Nichtinzidenzangriff — Austausch der Defektpunkte

**hergeleitet. Austauschlemma.** Seien die drei Defektblöcke aus §3.2 sämtlich eindimensional (ausreichend wäre auch, dass ihre k-Linien unter T,N ein gemeinsames invariantes direktes Komplement in den jeweiligen Blöcken besitzen). Dann ist

$$C_D=\bigoplus_{i=1}^3 Fk_{P_i}$$

unter T,N invariant, und diese wirken darauf skalar, nach §3.3. Durch die Abbildung $P\mapsto v_D(P)=P\otimes(P\otimes h_D,G_D(P))$ wird der binäre symmetrische Quadrat-Tensorraum von $L_D$ linear und injektiv in $\mathcal V$ eingebettet. Denn die H-Projektion ist injektiv und die drei Punktquadrate sind unabhängig; ihr Bild ist genau $C_D$. Für jede Wahl dreier verschiedener Punkte $Q_1,Q_2,Q_3\in L_D$ gilt daher

$$C_D=Fv_D(Q_1)\oplus Fv_D(Q_2)\oplus Fv_D(Q_3).$$

Jede neue Richtung erfüllt die gemischten lokalen Gleichungen. Die beiden Operatoren bleiben dieselben und erhalten jede der drei neuen Linien. Die Komplementblöcke bleiben unverändert. Kollidiert ein neuer Punkt mit einem Komplementblock, fasse die beiden Räume zu einem direkten Block am selben Punkt zusammen. Dieser ist wegen der Invarianz beider Teile zulässig. Die Begleitmatrix auf den drei neuen Linien ist diagonaliserbar, nach §3.3, und auf dem übrigen Teil unverändert. Die Θ-Klassen, die Syzygien sowie alle Ω-Pfade $z_\omega,Tz_\omega,Nz_\omega$ bleiben gleich. AF §3.3 (insbesondere (24),(25),(17)) ergibt damit erneut ein hypothetisches Verfahren der Länge 49 desselben A-Profils. Dies ist ein symbolisches Austauschargument innerhalb einer angenommenen Zerlegung, **keine Konstruktion eines existierenden Verfahrens und keine Suche**. Für eine affine Karte können nach Körpererweiterung alle endlich vielen neuen Punkte endlich normiert werden.

**hergeleitet.** Sei jetzt $L_D$ von allen Rohgeraden verschieden. In der direkten Zerlegung $\mathcal V=C_D\oplus C_{\rm rest}$ bezeichne $c_\omega=\operatorname{pr}_{C_D}z_\omega$. Für jede Ω-Stelle, auch eine inzidente, gilt

$$c_\omega\in Fv_D(L_D\cap L_\omega).\tag{D6}$$

Denn im Rest haben alle z-Komponenten außerhalb $L_\omega$ Wert null (bei den drei alten Defektblöcken sind außerhalb der k-Linie ebenfalls alle nichtinzidenten Komponenten null). Kontraktion mit $n_\omega$ annihiliert daher den Rest sowie den gesamten $z_\omega$. Auf $C_D$ ist der Kern dieser Kontraktion genau die virtuelle Punktlinie am Schnittpunkt, wie in (D5). Das beweist (D6), ohne Annahme eines Dreipunktträgers der Stelle.

**hergeleitet.** Sei $\mathcal Q=\{L_D\cap L_\omega:c_\omega\ne0\}$ die Menge der aktiven Schnittpunkte (einschließlich derjenigen inzidenter Stellen). Dann $|\mathcal Q|\ge3$. Andernfalls wähle im Austauschlemma drei neue Punkte, welche $\mathcal Q$ enthalten und mindestens einen weiteren, von allen alten Komplementpunkten verschiedenen Punkt R. Am neuen R-Block wären sämtliche Ω-Projektionen null, nach (D6). Das widerspricht AF (26), das aus der Einpunkt-Trägersperre AF (9) folgt. Der Widerspruch lässt sich direkt in der ausgetauschten Normalform lesen: Die auf R konzentrierte nichtnullige Linearform auf $\mathcal V$ ergäbe einen Auswertungsvektor in S, der auf Ω null und auf Y ausschließlich bei R getragen ist. Nach AF (6),(9) ist das unmöglich. Diese Begründung benötigt keine FE-Bedingung an einer eventuell vorübergehenden Ω-/Y-Koinzidenz, denn AF §3.3 konstruiert die Rangbedingungen und Profilränge ohne eine solche Voraussetzung; der Einpunkt-Test verwendet nur die kubische Präsentation. Es wird nicht behauptet, dass ein beliebiger ausgetauschter fester Rahmen schon ein generisch normierter SC/FE-Rahmen wäre.

**hergeleitet.** Wenn $|\mathcal Q|=3$, wähle genau diese drei Punkte. Alle Ω-Komponenten in $C_D$ liegen nun auf den jeweiligen Rohgeraden; sämtliche übrigen Komponenten lagen schon dort. Die **gesamte Nichtinzidenz ist beseitigt**. Der Operatordefekt bleibt vorhanden (Dimension eins, denn $\mathcal V,T,N,\pi_0$ bleiben bei gleicher Karte unverändert); lediglich die geometrische Blockzerlegung und die Werte $s_\omega$ wechseln. Es folgt also ausdrücklich kein Wechsel von U8 zu U9.

**hergeleitet. Bedingter weiterer Ausschluss.** Angenommen zusätzlich $k_D\ne0$, und es gibt unter den aktiven Schnittpunkten mindestens drei verschiedene, für die jeweils eine Ω-Stelle existiert, deren Restprojektion höchstens zwei verschiedene Punkte der eigenen Rohgerade trägt und am jeweiligen Schnittpunkt keinen Anteil besitzt. Dann ist dies unmöglich, selbst wenn $|\mathcal Q|>3$: Nach (D6) stehen in den drei H-Gleichungen je höchstens drei verschiedene Punktquadrate (Rest plus virtueller Punkt) zur Verfügung. Wie in §3.3 müssen es genau drei sein und die H-Richtung der Stelle muss proportional zu $h_D$ sein. Die drei verschiedenen Rohgeraden wären gemeinsam mit $L_D$ vier verschiedene Faktoren der Nichtnullkubik $k_D$. Widerspruch. Dieser Ausschluss betrifft auch solche inzidenten Stellen, deren C-Projektion ungleich null ist. Der Zusatz 'kein Restanteil am Schnittpunkt' ist wesentlich, da sonst die dortige H-Richtung aus zwei Beiträgen bestehen kann.

**offen.** Bei mindestens vier aktiven Schnittpunkten kann ein einziger Dreierpunktaustausch nicht alle aktiven Schnittpunkte aufnehmen. Wenn $L_D$ selbst Rohgerade ist, kann $c_\omega$ für diese Gerade ein voller binärer Quadrikvektor statt einer virtuellen Punktlinie sein; die Zählung $|\mathcal Q|\ge3$ ist dann nicht verfügbar. Bei größeren Defektblöcken mit gemeinsamer Eigenlinie fehlt im Allgemeinen das gemeinsame T,N-invariante Komplement; aus Diagonalisierbarkeit der Begleitmatrix folgt dieses nicht unmittelbar. Diese Einschränkungen werden nicht als Ausschlüsse gezählt.

## 5. Rest nach diesem Durchgang und Abbruch

**hergeleitet.** Die alte Nichtinzidenzzeile F lässt sich ohne neue Rechnung wie folgt verschärfen. Mit r ist hier die Trägergröße einer nichtinzidenten Stelle gemeint, nicht die Gesamtlänge 49.

| Teilzweig U8 / F | Befund dieses Berichts |
|---|---|
| Nichtinzidenz mit r=4 | **ausgeschlossen**, neu, allgemein |
| r=5, K nicht ein kollinearer Dreierdefekt | **ausgeschlossen**, neu |
| r=5, K Dreierdefekt, k keine gemeinsame T,N-Eigenlinie | **ausgeschlossen**, neu |
| r=5, $k_D\ne0$, mindestens drei solche Stellen oder zwei gewöhnliche | **ausgeschlossen**, neu |
| Kollinearer K mit mindestens vier Punkten und weniger als $|K|+2$ Trägerpunkten | **ausgeschlossen**, neu |
| Nichtkollinearer K und r≤5 | **ausgeschlossen**, neu |
| Dreierdefekt, austauschbare Linien, $L_D$ keine Rohgerade, höchstens zwei aktive Schnittpunkte | **ausgeschlossen**, neu |
| Derselbe austauschbare Dreierdefekt, genau drei aktive Schnittpunkte | Reduktion auf reine Geradenlage, nicht automatisch auf reine oder dreipunktige Träger |
| Übrige nichtinzidente Fünfpunktträger | offen; Eigenlinie und Kubikbudget als zwingende Eingänge |
| Nichtinzidenz mit r≥6 | offen im Rahmen von (D2),(D3) und den zusätzlichen Einschränkungen |
| Inzidente Charts in U8/U9 | keine neue allgemeine Aussage; alte Landkarte bleibt maßgeblich |

**offen.** Ein nächster eng gefasster Hebel wäre die globale Kopplung der beiden gemeinsamen Wurzeln des Eigenkanals $Fk$ mit dem exakten Spektralschlupf zwei aus U (15)/GO Q8. Insbesondere muss bei einem Fünfpunktträger jede der beiden gemeinsamen Eigenwertklassen die drei Defektpunkte tragen. Das allein liefert bislang keinen Widerspruch zum Budget $m_\beta\ge3\delta_\beta$. Der vorliegende Beweis zeigt nicht, dass solche Klassen zwangsläufig einen positiven Schlupf verbrauchen, und behauptet daher keinen weitergehenden Ausschluss. Alternativ ist das gemeinsame invariante Komplement bei größeren Defektblöcken zu untersuchen; bloßes Vorliegen einer Eigenlinie genügt dafür nicht. Diese beiden Fragen werden in diesem Bericht nicht als dritter Angriff begonnen.

**offen.** Die Ergebnisse sind neue symbolische notwendige Bedingungen unter den in §1 ausgewiesenen A₁₀-Eingängen, noch keine unabhängige Gegenlesung und kein formalisierter Satz. Besonders nachzuprüfen: (i) die Kontraktionsrangabschätzung §3.1 mit denselben Blockprojektionen für alle drei Störzeilen; (ii) die Eindeutigkeit des binären Ergänzungsanteils §3.2; (iii) der Q-Koeffizientenvergleich §3.3; (iv) die Reichweite des Austauschs und der Einpunkt-Sperre §4. Die Abbruchregel ist nach dem statischen Rahmenansatz und dem zusammenhängenden Nichtinzidenzangriff erfüllt. Kein anderer Formatfall, keine Rechnerenumeration, kein neues Brent-Verfahren, kein Lean-Lauf, keine Kontaktaufnahme oder Einreichung, keine Repo-Änderung.
