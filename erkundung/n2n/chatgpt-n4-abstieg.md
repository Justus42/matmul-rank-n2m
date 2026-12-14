Außerhalb der Stufen, ungeprüft, kein Status.

# Yang + 1 für ⟨4,2,m⟩: Abstieg und eine stärkere Zweikernbarriere

## 0. Ergebnis und Arbeitsgrenze

**[hergeleitet]** Der allgemeine Abstieg um sechs Produkte ist nicht geschlossen. Eine Ausgabesubstitution entfernt über dem ursprünglichen Körper stets vier Produkte. Die anschließende Eingabesubstitution um zwei weitere Produkte hat aber eine exakt benennbare Verträglichkeitsbedingung, die aus den vorliegenden Argumenten nicht folgt (§2). Die bereits bekannte Dreierkette schließt weiterhin alle Profile mit $\rho=3,\delta=0$ aus; das ist kein konstruktiver Abstieg.

**[hergeleitet]** Teilfrage 2 liefert einen stärkeren Ausschluss als die bisherige Dreierkette. Für jeden zweidimensionalen Teilkern $D'\subseteq D$ eines tatsächlichen Verfahrens gilt

$$
\boxed{\dim(\mathcal A\odot b(D'))\ge7.}\tag{P7}
$$

Hier und im Folgenden bezeichnet das Produkt von Teilräumen den linearen Spann aller koordinatenweisen Produkte. Insbesondere gibt es keinen Teilkern mit gemeinsamem Produktrang höchstens fünf; sogar Rang sechs ist ausgeschlossen. Zusammen mit der bekannten Koordinatenverkürzung folgt daraus für $m\ge6$ der Ausschluss **sämtlicher Profile mit $\rho=4,\delta=0$**, unabhängig von $l,h$. Der Beweis benutzt (QS) über $K(z)$ und weder Rechnersuche noch Fallenumeration.

**[offen]** Der allgemeine Abstieg und die Gesamtschranke $6m+2$ für alle $m\ge5$ folgen daraus noch nicht. Insbesondere bleibt die Gruppe $\rho\ge5,\delta=0$ durch dieses Argument nicht ausgeschlossen. Keine Realisierbarkeit eines offenen Profils und kein Gegenbeispiel zur Zielaussage werden behauptet.

## 1. Lesestand, Notation und Eingänge

**[übernommen (Dossier, Gesamtfassung §§2–5, Vorarbeit §§2,4, Yang)].** Fixierter Repository-Lesestand `43518b6a9df61858434498839dfc6b34714884cf`, alle drei angeforderten Dateien an diesem Commit gelesen (bei der Gesamtfassung nur §§2–5 verwendet). Yangs Satz 2, starke Normalisierung (Lemma 6, Korollar 7), Gleichung (1) und Lemma 14 wurden am 14.12.2026 direkt in der HTML-Fassung von arXiv:2609.14393v3 gelesen. Quellenlinks in §5. Angenommen sei ein Verfahren der Länge $r=6m+1$ für $m\ge6$ über einem beliebigen Körper $K$:

$$
AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)C_t.
$$

**[übernommen (Yang, Satz 2)].** Für $m\ge4$ ist $R_K(\langle4,2,m\rangle)\ge6m+1$. Ein Verfahren der hypothetischen Länge $r$ hat deshalb keine Nullterme. Ein Abstieg auf Länge $6(m-1)+1$ über $K$ würde, iteriert, mit dem als Eingang vorgesehenen 425-Ausschluss kollidieren.

**[übernommen (Gesamtfassung §§2–4)].** Für die Strukturargumente arbeiten wir über $F=K(z)$ mit $z$ transzendent, $X=F^4,Y=F^m$, $p=(1,z)$, $v=(-z,1)^T$. Setze

$$
a(x)_t=\alpha_t(xp),\qquad b(y)_t=\beta_t(vy^T),\qquad W(c)=\sum_t c_tC_t.
$$

Mit einem generischen Basispunkt $x_0$ ist $u=a(x_0)$ koordinatenweise invertierbar. Setze $\Psi(x,y)=a(x)\odot b(y)$, $J=\Psi(x_0,Y)$, $Q=\ker W/J$, $F_x(y)=\Psi(x,y)\bmod J$. Ergänze $x_0$ zu einer Basis $(x_0,x_1,x_2,x_3)$ und wähle $x_1$ generisch maximalrangig. Schreibe $F_i=F_{x_i}$, $\rho=\operatorname{rk}F_1$, $N=\ker F_1$, $D=\bigcap_{i=1}^3\ker F_i$, $\delta=\dim(F_2(N)+F_3(N))$. Weiter seien $l,h$ die Ränge von $L,H$ aus §3 der Gesamtfassung. Dann gelten

$$
\dim Q=m+1,\quad 3\le\rho\le l\le m+1,\quad h\le l+3,\quad 2h\ge3\rho+l+2\delta.\tag{1,S}
$$

Bei $\delta=0$ gilt $D=N$, also $s:=\dim D=m-\rho$. Die starke Normalisierung (SN) liefert $a(x)\odot b(y)=0\Rightarrow x=0$ oder $y=0$. Insbesondere sind $a,b$ injektiv.

**[übernommen (Gesamtfassung §§4.1–4.3)].** Für jedes $0\ne y\in D$ gibt es eine injektive Abbildung $E_y:X\to Y$ mit

$$
b(E_yx)=\mu_y\odot a(x),\qquad \mu_y=b(y)\oslash u.\tag{S_y}
$$

Die aus der Rückkehridentität (R) hergeleitete Quadrikeninjektivität (QS) besagt, dass die Abbildung

$$
\operatorname{Sym}^2 X\longrightarrow F^r,\qquad xx'\longmapsto\mu_y\odot a(x)\odot a(x')
$$

injektiv ist. In Auswertungsschreibweise: Aus $\mu_{y,t}q(a_t)=0$ für alle $t$ folgt $q=0$ in $\operatorname{Sym}^2X$, wobei $a_t\in X^*$ die $t$-te Koordinatenform von $a$ ist. Der Beweis von (QS) in der Gesamtfassung setzt nur die Injektivität von $E_y$ voraus, nicht seine Surjektivität und nicht $m=5$. Dies ist die hier benutzte rechteckige Fassung; die Behandlung von Charakteristik zwei wird unverändert übernommen. Definiere ferner

$$
\mathcal A=a(X)\oslash u,\qquad \mathcal B=b(Y),\qquad \mathcal A\odot b(D)\subseteq\mathcal B.
$$

## 2. Teilfrage 1: Ausgabesubstitution und die erste offene Stelle

### 2.1 Vier Produkte lassen sich stets entfernen

**[hergeleitet]** Dieser Teil arbeitet direkt über $K$, nicht über $F$. Zerlege $B=(B_0,d)$ in die ersten $m-1$ Spalten $B_0$ und die letzte Spalte $d\in K^2$. Entsprechend schreibe $C_t=(C_{t,0},c_t)$ mit $c_t\in K^4$. Die $c_t$ spannen $K^4$, weil die Matrixprodukte den gesamten Ausgaberaum spannen. Wähle eine Indexmenge $I$ aus vier Termen, deren $c_t$ eine Basis bilden. Es gibt genau eine lineare Abbildung

$$
M:K^4\to K^{4\times(m-1)},\qquad M(c_t)=C_{t,0}\quad(t\in I).
$$

Der Ausgabekanal $\Pi_M(C_0,c)=C_0-M(c)$ vernichtet diese vier $C_t$. Auf die ursprüngliche Identität angewandt ergibt er für beliebige $A,B_0,d$:

$$
AB_0-M(Ad)=\sum_{t\notin I}\alpha_t(A)\beta_t(B_0,d)\Pi_M(C_t).\tag{E}
$$

Setzt man $d=0$, so ist dies ein Verfahren für $\langle4,2,m-1\rangle$ mit höchstens $r-4=6m-3$ Termen. Dies ist ein echter, aber um zwei Produkte zu schwacher Abstieg; gefordert ist $r-6=6m-5$.

### 2.2 Warum die zwei weiteren Produkte nicht automatisch folgen

**[hergeleitet]** Schreibe $\beta_t(B_0,d)=\eta_t(B_0)+\theta_t(d)$. Angenommen, unter den verbleibenden Termen lassen sich sogar zwei Indizes $j,k$ mit unabhängigen $\theta_j,\theta_k\in(K^2)^*$ wählen. Dann existiert eine eindeutige lineare Abbildung $g:K^{2\times(m-1)}\to K^2$, bestimmt durch

$$
\begin{pmatrix}\theta_j\\\theta_k\end{pmatrix}g(B_0)=-\begin{pmatrix}\eta_j(B_0)\\\eta_k(B_0)\end{pmatrix}.
$$

Die Eingabesubstitution $d=g(B_0)$ vernichtet die beiden Terme. In (E) entsteht jedoch links

$$
AB_0-M(A g(B_0)),\tag{E'}
$$

nicht automatisch das gewünschte $AB_0$.

**[hergeleitet]** Exakte Verträglichkeitsbedingung für diese Substitution mit unveränderten verbleibenden Ein- und Ausgabekoordinaten:

$$
M(A g(B_0))=0\quad\text{für alle }A,B_0
\quad\Longleftrightarrow\quad M=0\ \text{oder}\ g=0.\tag{V_E}
$$

Die Rückrichtung ist unmittelbar. Ist $g\ne0$, so gibt es ein $B_0$ mit $d_*=g(B_0)\ne0$. Der Vektor $Ad_*$ durchläuft bei variablem $A\in K^{4\times2}$ ganz $K^4$ (wähle eine Zeile $q$ mit $qd_*=1$, dann $A=wq$ für beliebiges $w\in K^4$). Daher zwingt die linke Seite $M=0$. Der Schluss gilt in jeder Charakteristik.

**[hergeleitet]** Ein hinreichendes, konkret prüfbares Abstiegslemma ist somit bewiesen: Gibt es nach einer zulässigen Spaltenbasiswahl über $K$ vier Indizes $I$ wie oben sowie zwei weitere mit unabhängigen $\theta_j,\theta_k$ und $M=0$ oder $g=0$, dann existiert das gewünschte kürzere Verfahren. $M=0$ bedeutet, dass die vier ausgewählten Ausgabefaktoren ausschließlich in der entfernten Spalte liegen. $g=0$ bedeutet bei den ausgewählten zwei Indizes $\eta_j=\eta_k=0$, also dass beide Eingabefaktoren bei $d=0$ verschwinden. Letztere Bedingung allein mit zwei zusätzlichen Indizes reicht natürlich auch ohne die Unabhängigkeit der $\theta$.

**[offen]** Die erste offene Stelle ist das Erzwingen einer der kompatiblen Spalten- und Indexwahlen (oder eines anderen Verfahrens, den Korrekturterm in (E') ohne zusätzliche Produkte zu absorbieren). Bereits die Unabhängigkeit zweier verbleibender $\theta$ ist in dieser konkreten Substitutionsfolge nicht allgemein gesichert; selbst wenn sie vorliegt, bleibt ($V_E$). Die Normalform und (S) betreffen die generischen Auswertungen $a,b$ und deren Ränge. Die Existenz eines gemeinsamen Kerns liefert ($S_y$), jedoch ist daraus hier keine der beiden benötigten Trägerbedingungen über $K$ hergeleitet. Insbesondere bedeutet $b(y)_t=0$ über $K(z)$ nicht ohne Weiteres, dass $\beta_t$ auf sämtlichen Matrizen einer beibehaltenen Spaltenhyperebene verschwindet. Es wird nicht behauptet, dass jede mögliche Abstiegskonstruktion die Bedingung ($V_E$) erfüllen müsste. Das ist die exakte offene Stelle **dieses** Ansatzes, keine Widerlegung des allgemeinen Abstiegslemmas. Es wurde für kein nicht bereits ausgeschlossenes Profil ein echter Sechsprodukteabstieg nachgewiesen.

**[übernommen (Vorarbeit §4, Gesamtfassung §5)].** Für $\rho=3,\delta=0$ ist $s=m-3$. Durch Verkürzung auf zwei Kerndimensionen erhält man einen gemeinsamen Produktrang höchstens fünf und damit den bekannten Dreierkettenwiderspruch. Diese Profilgruppe braucht also keinen Abstieg. Die Implikation des Abstiegsziels gilt dort nur vakuos, nicht durch eine konstruierte Zerlegung.

**[offen]** Gemäß Abbruchregel wird der Abstieg an dieser Stelle nicht durch weitere Substitutionen verfolgt. Es folgt nur Teilfrage 2.

## 3. Teilfrage 2: Zweikernbarriere (P7)

### 3.1 Zwei Multiplikatorbilder schneiden sich höchstens in einer Geraden

**[hergeleitet] Lemma.** Sei $y_0,y_1\in D$ über $F$ linear unabhängig. Dann gilt

$$
\boxed{\dim(E_{y_0}(X)\cap E_{y_1}(X))\le1.}\tag{I1}
$$

**[hergeleitet] Beweis.** Setze $E_i=E_{y_i}$ und $\mu_i=b(y_i)\oslash u$ für $i=0,1$. Angenommen, der Schnitt habe Dimension mindestens zwei. Wähle zwei unabhängige Vektoren daraus und ihre Urbilder:

$$
E_0x_1=E_1w_1,\qquad E_0x_2=E_1w_2.
$$

Hier bezeichnen $x_1,x_2$ zwei neu gewählte Vektoren, nicht die Normalformbasis aus §1. Wegen der Injektivität der $E_i$ sind $x_1,x_2$ unabhängig, ebenso $w_1,w_2$. Nach ($S_y$) gilt

$$
\mu_0\odot a(x_i)=\mu_1\odot a(w_i),\qquad i=1,2.
$$

Multipliziere die erste Gleichung koordinatenweise mit $a(w_2)$, die zweite mit $a(w_1)$ und subtrahiere. Die rechten Seiten heben sich wegen Kommutativität auf. Damit

$$
\mu_0\odot\big(a(x_1)\odot a(w_2)-a(x_2)\odot a(w_1)\big)=0.
$$

**[hergeleitet]** (QS) für $y_0$ erzwingt im Polynomring $\operatorname{Sym}X$ die formale Identität

$$
x_1w_2-x_2w_1=0.\tag{Q2}
$$

Die unabhängigen linearen Polynome $x_1,x_2$ sind teilerfremd. Aus $x_1w_2=x_2w_1$ folgt $x_1\mid w_1$ und $x_2\mid w_2$. Weil $w_i$ linear und nichtnull sind, gibt es Skalare $\lambda_1,\lambda_2\ne0$ mit $w_i=\lambda_ix_i$. Einsetzen in (Q2) und Integrität des Polynomrings ergeben $\lambda_1=\lambda_2=: \lambda$.

**[hergeleitet]** Die erste Produktgleichung reduziert sich damit zu

$$
(\mu_0-\lambda\mu_1)\odot a(x_1)=0.
$$

Multiplikation mit der Einheit $u$ ergibt $a(x_1)\odot b(y_0-\lambda y_1)=0$. Wegen $x_1\ne0$ folgt aus (SN) $y_0=\lambda y_1$, im Widerspruch zur Unabhängigkeit. Damit ist (I1) bewiesen. $\square$

**[hergeleitet]** Der Beweis benutzt (QS) nur für den einen Multiplikator $\mu_0$. Es wird durch keine möglicherweise verschwindende Produktkoordinate dividiert (nur durch die Einheit $u$). Auch in Charakteristik zwei bleiben die Polynomidentität, Teilerfremdheit, Integrität und (SN) gültig. Insbesondere ist keine alternative Polarisierung mit Division durch zwei nötig.

### 3.2 Folgerung für den gemeinsamen Produktrang

**[hergeleitet]** Sei $D'=\langle y_0,y_1\rangle$ ein beliebiger zweidimensionaler Teilraum von $D$. Nach ($S_y$) gilt exakt

$$
\mathcal A\odot b(D')=b(E_0(X))+b(E_1(X)).
$$

Da $b$ injektiv ist, beide $E_i$ Rang vier haben und (I1) gilt, folgt

$$
\dim(\mathcal A\odot b(D'))=8-\dim(E_0(X)\cap E_1(X))\ge7.
$$

Dies beweist (P7). Derselbe Rang ergibt sich auch für $\langle\Psi(X,D')\rangle$, denn Multiplikation mit $u$ ist ein Isomorphismus.

**[hergeleitet]** Antwort auf Teilfrage 2: Ein zweidimensionaler Teilkern mit gemeinsamem Produktrang höchstens fünf kann in einem tatsächlichen Verfahren unter (SN) und (QS) nicht existieren. Nicht einmal Rang sechs ist möglich. Der Nutzen der gesuchten Schnittstelle bestand darin, eine unmögliche Konfiguration zu erzwingen; (P7) erweitert nun den Bereich der unmöglichen Konfigurationen. Dies ist kein Gegenbeispiel zu einem Rangziel und keine Aussage, dass irgendeines der betrachteten hypothetischen Verfahren tatsächlich existiert.

### 3.3 Konsequenz für die Profile mit $\rho\ge4,\delta=0$

**[übernommen (Vorarbeit §2)].** Sei $s=\dim D\ge2$. Wähle $s-2$ Koordinaten $Z$, auf welche $b(D)$ surjektiv projiziert. Solche Koordinaten existieren durch Rang $s$ der injektiven Auswertung von $D$. Setze $D'=\ker(\operatorname{pr}_Z\circ b|_D)$ und $\mathcal B'=\ker(\operatorname{pr}_Z|_{\mathcal B})$. Da $b(D)\subseteq\mathcal B$, ist auch die zweite Projektion surjektiv. Damit

$$
\dim D'=2,\qquad\dim\mathcal B'=m-s+2,\qquad\mathcal A\odot b(D')\subseteq\mathcal B'.\tag{V}
$$

Für $s=2$ ist $Z$ leer, und die gleichen Aussagen gelten unmittelbar. Die letzte Inklusion folgt aus der Produktinklusion und dem koordinatenweisen Verschwinden auf $Z$.

**[hergeleitet]** Aus (P7) und (V) folgt als allgemeine notwendige Bedingung bei $s\ge2$:

$$
7\le m-s+2,\qquad\boxed{s\le m-5.}\tag{K5}
$$

Im Fall $\delta=0$ gilt $s=m-\rho$. Somit erzwingt ein mindestens zweidimensionaler gemeinsamer Kern $\rho\ge5$. Für die hypothetische Länge $6m+1$ ergibt (1,S) ferner $3\rho\le l+6\le m+7$. Bei $m\ge6$ folgt $\rho\le m-2$ (bei $m=6$ durch Integralität, bei $m\ge7$ bereits aus $(m+7)/3\le m-2$). Also gilt bei $\delta=0$ hier stets $s\ge2$.

**[hergeleitet]** Insbesondere: Für jedes $m\ge6$ schließt (K5) die ganze Profilgruppe $\rho=4,\delta=0$ aus. Denn die Verkürzung liefert in dieser Gruppe $\dim\mathcal B'=\rho+2=6$, im Widerspruch zu (P7). Es wird keine zusätzliche Voraussetzung an $l$ oder $h$ benötigt. Dies ist eine neue gruppenweise Folgerung gegenüber der hier gelesenen Vorarbeit, die nur den Rang-höchstens-fünf-Ausschluss benutzt. Die bereits ausgeschlossene Gruppe $\rho=3,\delta=0$ fällt ebenfalls unter (K5). Für $m=6,7$ kann die Gruppe $\rho\ge5,\delta=0$ nach $3\rho\le m+7$ ohnehin nicht auftreten; damit ist für diese beiden Werte der gesamte Zweig $\delta=0$ ausgeschlossen, nicht aber der Zweig $\delta>0$.

**[offen]** Für $\rho\ge5,\delta=0$ liefert (V) lediglich einen oberen Produktrang $\rho+2\ge7$, der mit (P7) verträglich ist. Bei $\rho=5$ erzwingt die Verkürzung sogar exakt Rang sieben bzw. einen eindimensionalen Schnitt der beiden Multiplikatorbilder, aber kein Widerspruch ist gezeigt. Dieser verbleibende Fall wird gemäß Abbruchregel nicht weiter untersucht. Insbesondere wird keine Aussage zur tatsächlichen Realisierung eines Rang-sieben-Paares gemacht.

## 4. Schluss und Abbruch

**[hergeleitet]** Die Induktionsroute über eine Einsparung von sechs Produkten bleibt unvollständig; eine Einsparung von vier ist allgemein konstruktiv gezeigt. Der genaue Fehler einer unbedingten Addition von vier Ausgabe- und zwei Eingabeeliminationen liegt im Korrekturterm $M(A g(B_0))$. Die alternative Zweikernfrage ist strukturell beantwortet: Der Quadrikenschluss verbietet bereits zwei unabhängige gemeinsame Rückkehrvektoren eines Multiplikatorpaares. Daraus folgen (I1), (P7), (K5) und der Ausschluss von $\rho=4,\delta=0$ für alle $m\ge6$.

**[offen]** Kein Beweis der vollen Untergrenze $6m+2$, keine Profiltabellen, keine Rechnersuche, kein Lean, keine neue Untersuchung von $m=5$. Der neue Ausschluss ist Prosa, relativ zu den ausdrücklich erlaubten Eingängen (SN), ($S_y$), (R)/(QS) und der Profilrechnung. Er ist nicht unabhängig gegengelesen. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.

## 5. Quellen

**[übernommen (Quellenliste)].** Repo `Justus42/matmul-rank-n2m`, fixierter Commit `43518b6a9df61858434498839dfc6b34714884cf`, lesender Zugriff am 14.12.2026:

- [Dossier n4 Yang + 1](https://github.com/Justus42/matmul-rank-n2m/blob/43518b6a9df61858434498839dfc6b34714884cf/erkundung/n2n/dossier-n4-yang-plus-eins.md), insbesondere §§3–5.
- [Geschlossene 425-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/43518b6a9df61858434498839dfc6b34714884cf/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §§2–5, insbesondere §§4.1–4.3 für ($S_y$), (R) und (QS).
- [Reichweite der n4-Dreierkette](https://github.com/Justus42/matmul-rank-n2m/blob/43518b6a9df61858434498839dfc6b34714884cf/erkundung/chatgpt-n4-dreierkette-reichweite.md), §§2 und 4, Koordinatenverkürzung (V) und bisherige Schnittstelle.
- Jason Yang, [New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6, arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Version vom 12.10.2026, Abruf 14.12.2026: Satz 2, §3 (Lemma 6/Korollar 7), §4 (Lemma 10, Gleichung (1)), Lemma 14. Direkt in der HTML-Fassung geprüft.
