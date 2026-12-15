Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨5,2,5⟩ bei Länge 38 — partielle Quadriken, konstante Rückkehr und Vierstern-Konduktoren

## 0. Ergebnis zuerst

**hergeleitet.** Relativ zur gegengelesenen Restliste fallen **sieben der elf T-Profile vollständig**, über jedem Körper: **06, 07, 35, 48, 49, 50, 64**. Bei ID 63 fällt zusätzlich der ganze Zweig $\Delta=1$. Die übrigen vier Profile sind nachstehend aufgeführt. Die Charakteristik-2-Einschränkung bei ID 21 ist eine notwendige Bedingung, keine Behauptung der Existenz.

| ID | Gruppe | $(\rho,l,h,\delta)$ | $\Delta$ | Noch offenes $\gamma$ | Zusätzliche Bedingung |
|---:|:---|:---|---:|:---|:---|
| 10 | T2 | (4,4,14,2) | 2 | 0,1 | unverändert |
| 21 | T1 | (4,5,15,1) | 2 | 0,1,2 | nur char 2; $c=2$; inseparabler Sonderfall in §3.5 |
| 52 | T2 | (4,7,17,2) | 2 | 0,1,2 | unverändert |
| 63 | T1 | (4,8,18,1) | 2 | 0,1,2 | $c=2$; bei $\gamma=0$ zusätzlich §2.5 |

**hergeleitet.** In allen vier Restprofilen gilt $\eta_1=\eta_2=0$, weil $\upsilon=\Delta=2$. Hier bezeichnet $c$ die Dimension des Spanns der Bildgeraden der generischen Sternkerne, **nicht** die Erweiterungsdimension $c_*$ des Konduktors. Über Charakteristik ungleich zwei verbleiben nur 10, 52, 63. Auch für ID 21 in Charakteristik zwei wird keine Realisierbarkeit behauptet.

| Ausgeschlossene ID | Ausschlussgrund |
|---:|:---|
| 06, 07 | Partielle Rückkehr auf vier Richtungen liefert zehn unabhängige Produkte, $\dim P=9$ |
| 35 | Rang-eins-Projektion und Kernlinienklassifikation bei $c=2$; Vierstern-Konduktor bei $c=1$ |
| 48, 49 | Rang-eins-Projektion mit dreidimensionalem Bildspann |
| 50, 64 | Konstante Rückkehr auf einem Rechteck der Größe mindestens $3\times2$ im gesamten Zweig $\Delta=1$ |

**offen.** Kein Beweis der Zielschranke 39. Die acht V-Profile sind nicht Gegenstand dieses Auftrags. Die Zahl der insgesamt verbliebenen Profile wäre relativ zum bisherigen Filter zwölf (vier T und acht V), davon elf in Charakteristik ungleich zwei, ohne neue V-Ausschlüsse. Die neue Rechnung ist nicht unabhängig gegengelesen, kein Lean-Nachweis, keine Prüfung nach Abschnitt 5. Keine Rechnersuche nach Verfahren.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub, main).** Lesestand [`6afa6232407f3c1beb994bc99585c3f8e3266bd0`](https://github.com/Justus42/matmul-rank-n2m/commit/6afa6232407f3c1beb994bc99585c3f8e3266bd0), Merge #1287. Der Commit enthält den Neuanlagepatch `@@ -0,0 +1,26 @@` der Auftragsdatei; dies ist ihre Aufnahme auf main. Nur lesender Zugriff.

**übernommen (Quelle: Repo, am genannten Commit).** Gelesene Eingänge: `erkundung/n2n/auftrag-chatgpt-525-rest-t.md`; `erkundung/n2n/chatgpt-525-werkzeuge.md`, §§0–5, insbesondere §§3.3–3.6 und 4–5; `erkundung/n2n/opus-gegenlesung-525-werkzeuge.md` (Urteil trägt, Präzisierung L1 betrifft V); `erkundung/n2n/chatgpt-4210-rest14.md`, §2; `erkundung/n2n/chatgpt-4210-schlupf-zwei.md`, §3; zusätzlich `erkundung/n2n/chatgpt-moonshot-525.md`, §§2–5; `erkundung/n2n/chatgpt-4210-rest6-kopplung.md`, §§2–3 (insbesondere SL und PW); `erkundung/n2n/chatgpt-n4-beweisfassung.md`, §§3.1–3.2 (R, QS). Die Literatur wird nur über die dortigen Eingänge benutzt. Kein neuer externer Beweiseingang.

**übernommen (Quelle: 525-Werkzeuge §§1–2 und Opus).** Hypothetische echte Zerlegung der Länge 38. Über $F=k(z)$, $k$ algebraisch abgeschlossen, $X=Y=F^5$, seien $a_t=A_t+z C_t$, $b_t=B_t+z J_t$ die ursprünglichen Pencils, $W$ der konstante Ausgabekanal. Es gelten die vier Brent-Identitäten (B4), insbesondere $W(ab)=0$, $W(\dot a b)=I$, $W(a\dot b)=-I$, $W(CB)=I$, und (SN): $a(x)b(y)\ne0$ für $x,y\ne0$. Letzteres gilt auch nach Körpererweiterung. Produkte sind koordinatenweise; Raumprodukte sind ihre linearen Spanne.

**übernommen (Quelle: ebenda).** Mit generischem konstantem Anker $v$, $u=a(v)$ koordinatenweise invertierbar, $q_x=a(x)/u$, $A=q_X$, $B=b(Y)$, $P=AB$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$, gilt $\dim A=\dim B=5$, $\dim P=5+l$, $\dim\mathcal K=13$, $P\subseteq\mathcal K$. Schreibe $V=X/Fv$ (Dimension vier), $L=P/B$. Für die Sterne $f_x(y)=[q_x b(y)]$ gilt gemeinsamer Kern $D=0$, generischer Rang $\rho=4$, $N_x=\ker f_x$ eine Gerade. Ferner $\delta=\dim f(V,N_x)$. Die Augmentation $H:Y^6\to L^4$ besitzt Rang $h$. Die Defekte erfüllen $\upsilon=12+l-h=\Delta+\eta_1+\eta_2$, $0\le\gamma\le\Delta$. Der Dualraum $R_z=\operatorname{span}_F\{a_t(z)\otimes b_t(z)\}$ hat Dimension $5+l$; $R^c$ ist sein konstanter Anteil, $R^+$ seine kleinste konstante Hülle.

**übernommen (Quelle: Moonshot-525 §§2–4).** Bei generischem $x_1$ setze $I=\operatorname{im}f_1$, $Q=L/I$, $q=l-4$ und bezeichne die projizierten Sterne durch $C_x^{\rm pr}:Y\to Q$. (Die hochgestellte Markierung unterscheidet sie vom ursprünglichen Pencelkoeffizienten $C_t$.) Es gilt $C_{x_1}^{\rm pr}=0$, $C_v^{\rm pr}=0$, $C_x^{\rm pr}(N_{x_1})=0$ (Nullblock). Sei $\kappa=\max_x\operatorname{rk} C_x^{\rm pr}$ und $e=h-l-8-\delta$. Dann

$$\lceil q/3\rceil\le\kappa\le\lfloor(q+2e)/3\rfloor,\qquad t:=\operatorname{rk}H_C\le q+e.\tag{HC}$$

**hergeleitet.** Die folgenden zwei Ansätze sind (I) partielle und konstante Rückkehr mit der Struktur der Kernlinien, (II) projizierte Sterne und der Vierstern-Konduktor. Sie greifen ineinander. Die vorgeschlagene Kreuzscheibenrechnung (KT) wird nicht als Satz für Dimension fünf übernommen: Ihre vier Kernräume bilden dort keine Basis des gesamten linken Raums. Der andere Hebel wird stattdessen aus der tatsächlichen Produktnormalform entwickelt.

## 2. Ansatz I — partielle Quadriken und konstante Rückkehr

### 2.1 Partielle Quadriken (PQS)

**hergeleitet.** Für $0\ne y\in Y$ setze $S_y=\{x\in X:q_x b(y)\in B\}$. Für $x\in S_y$ sei $E_yx=b^{-1}(q_x b(y))$. Dann $v\in S_y$, $E_yv=y$, und $E_y:S_y\to Y$ ist injektiv nach (SN). Für einen generischen Sternkern $0\ne y\in N_{x_1}$ hat $S_y$ Dimension $5-\delta$. Die folgenden Aussagen gelten auch für nichtgenerisches $y$ mit dieser Rückkehrdimension.

**hergeleitet (PQS).** Die Abbildung

$$\operatorname{Sym}^2 S_y\longrightarrow uP,\quad xx'\longmapsto\mu_y a(x)a(x'),\qquad \mu_y=b(y)/u,$$

ist injektiv. Insbesondere bei $\delta=1$:

$$\dim P\ge 10.\tag{PQS4}$$

**hergeleitet (Beweis).** Wähle eine beliebige rationale Basis $s_i(z)$ des möglicherweise bewegten Raums $S_y$ und setze $E_i=E_ys_i$. Differenziere die Identität $b(E_i)=\mu_y a(s_i)$. Nach Multiplikation mit $a(s_j)$ und Anwendung von $W$ verschwinden die beiden zusätzlichen Terme mit $E_i'$ bzw. $s_i'$: der erste nach $W(ab)=0$, der zweite wegen $\mu_y a(s_j)=b(E_j)$. Die ursprünglichen Matrixableitungen ergeben durch (B4)

$$W(\mu_y' a(s_i)a(s_j))=-s_j\otimes E_i-s_i\otimes E_j.\tag{PR}$$

**hergeleitet.** Ist eine Quadrik $Q_0$ im Kern, so verschwindet auch $\mu_y' Q_0(a)$: koordinatenweise folgt dies aus $\mu_y=0\Rightarrow\mu_y'=0$, ohne Differentiation von $Q_0$. In der Basis $s_i$ liefert (PR) den polarisierten Koeffizienten $Q_0+Q_0^T$ multipliziert mit $E_y^T$. Die Injektivität von $E_y$ erzwingt $Q_0+Q_0^T=0$ (die Einbettung $S_y\to X$ ist ebenfalls injektiv). Bei char $\ne2$ ist die Quadrik null. Bei char 2 bleibt eine Frobenius-Diagonalquadrik; sie verschwindet auf den aktiven Formen $a_t|_{S_y}$ mit $\mu_{y,t}\ne0$. Diese spannen $S_y^*$ nach (SN), und Additivität und quadratische Homogenität erzwingen Nullheit. Schließlich liegen die Produkte in $uP$, weil $\mu_y a(s_i)=b(E_i)$. □

**hergeleitet.** Die Rechnung gilt auch über einer **separablen algebraischen Erweiterung** von $F$, da sich $d/dz$ dorthin fortsetzt. Eine beliebige inseparable Erweiterung ist für dieses Lemma nicht freigegeben. Diese Unterscheidung wird in §3.5 benötigt.

**hergeleitet.** ID 06 und 07 haben $\delta=1,l=4$, also $\dim P=9<10$. Sie fallen für jedes $\Delta,\gamma$.

### 2.2 Struktur der generischen Kernlinien bei T1

**hergeleitet (Transfer SL aus Rest6 §3.1).** Identifiziere $Y$ mit dem Sternraum $\mathscr S\subseteq V^*\otimes L$ mittels $y\mapsto(x\mapsto f_x(y))$; die Identifikation ist injektiv wegen $D=0$. Bei $\delta=1$ ist jede generische Kernlinie $N_x$ ein reiner Tensor $p_x\otimes d_x$ mit $p_x(x)=0$. Setze $C'=\langle d_x:x\text{ generisch}\rangle$, $c=\dim C'$, und $U_C=\langle N_x:x\text{ generisch}\rangle\subset Y$.

**hergeleitet.** Für generische $w$ bildet Auswertung an $w$ den Raum $U_C$ surjektiv auf $C'$ ab: wähle endlich viele Kernlinien, deren rechte Faktoren $C'$ aufspannen, und vermeide die Nullhyperflächen ihrer linken Faktoren. Der Kern ist $N_w$, also $\dim U_C=c+1$. Derselbe Beweis für $\mathscr S\cap(V^*\otimes C')$ liefert die Gleichheit dieses Schnitts mit $U_C$.

**hergeleitet.** Wähle eine reine Basis von $U_C$ aus $c+1$ generischen Kernlinien. Die Kernlinienfamilie ist rational durch Minoren parametrisiert, ihr Abschluss irreduzibel und sie spannt $U_C$. Daher existiert ein Kerntensor, dessen Koordinaten in dieser Basis alle nichtnull sind (endliche Vereinigung echter Hyperebenen kann die Familie nicht enthalten). Die Sylvester-Rangungleichung für das entsprechende Matrixprodukt der Basisfaktoren gibt $1\ge r+c-(c+1)$, wobei $r$ der Spannrang der linken Faktoren ist. Also $r\le2$. Der Rang kann nicht eins sein, weil ein festes nichtnulles Funktional nicht jede generische Richtung annulliert. Somit $r=2$.

**hergeleitet.** Sei $V_0^*\subset V^*$ dieser Zweiraum. Sein Annulator in $X$ (einschließlich $v$) ist ein Raum $A_0^X$ der Dimension drei; wir schreiben $A_0=q_{A_0^X}$. Dann

$$A_0 b(U_C)\subseteq B,\quad \dim U_C=c+1,\quad f_x(U_C)=C',\quad N_x\subset U_C\quad(x\text{ generisch}).\tag{SL5}$$

**hergeleitet.** Die Produktwachstumsschranke (W5) aus 525-Werkzeuge §4.1 liefert $3+(c+1)-1\le5$. Somit **$c\in\{1,2\}$**, bei $c=2$ sogar $A_0 b(U_C)=B$. Auf $Y/U_C\to L/C'$ sind die generischen Sterne injektiv, da $f_x(U_C)=C'$ und $N_x\subset U_C$. Dieser Beweis benutzt weder die Drei-Stern-Identifikation noch eine Konstanzannahme an $U_C$.

### 2.3 Konstantheitslemma für eine rechteckige Rückkehr

**hergeleitet (CR).** Seien $S\subseteq X$, $U\subseteq Y$ konstante Räume, $v\in S$, und $E:S\otimes U\to Y$ eine konstante lineare Abbildung mit

$$q_x b(y)=b(E(x,y))\quad(x\in S,y\in U).\tag{CR-id}$$

Dann ist $E$ injektiv. Insbesondere ist eine solche konstante Rückkehr mit $\dim S\dim U>5$ unmöglich.

**hergeleitet (Beweis).** Auf der Scheibe $S\otimes U$ gilt für jede ursprüngliche Zeile

$$a_t|_S\otimes b_t|_U=u_t\,(b_t\circ E).$$

**hergeleitet.** Beide Seiten sind polynomial in $z$ mit konstanten Argumentbasen. Wären beide eingeschränkten linearen Pencils projektiv bewegt (je zwei unabhängige Koeffizientenvektoren), wäre ihr Tensorprodukt vom Grad zwei und primitiv, d.h. seine Koordinaten hätten keinen gemeinsamen nichtkonstanten polynomialen Faktor. Das folgt, weil jede der beiden linearen Vektoren an keiner endlichen Stelle vollständig verschwindet, über algebraisch abgeschlossenem $k$. Falls $u_t$ nichtkonstant ist, widerspricht Primitivität der Teilbarkeit durch $u_t$; falls $u_t$ konstant ist, widerspricht Grad zwei der rechten Seite vom Grad höchstens eins. Daher ist mindestens einer der eingeschränkten Pencils statisch oder null.

**hergeleitet.** Die drei Koeffizienten der Produktzeile liegen in dem konstanten Raum $\operatorname{im}E^*$, da $E$ konstant ist. Wenn mindestens ein Pencil statisch oder null ist, liegt auch der gemischte Koeffizient $C_t|_S\otimes B_t|_U$ in diesem Raum (Kürzen des skalaren linearen Faktors bzw. Koeffizientenvergleich; ebenso im Fall eines konstanten Faktors). Somit annullieren alle gemischten Koeffizienten $\ker E$. Die ursprüngliche Identität $W(CB)=I$ auf $S\otimes U$ erzwingt $\ker E=0$. □

### 2.4 Vollständiger Ausschluss des T1-Zweigs $\Delta=1$

**übernommen (Quelle: 525-Werkzeuge §§3.5–3.6 und Opus §2.3).** Bei T und $\Delta=1$ gelten (PAIR), (PAIR+), (DELTA+): Auf generischen konstanten Paaren stimmen $R^+|_{\langle v,w\rangle\otimes Y}$, $R_z|_{\langle v,w\rangle\otimes Y}$ und $R^c|_{\langle v,w\rangle\otimes Y}$ überein, mit Dimension neun. Die Hülle hat $\rho^+=4$, $\delta^+\ge\delta$, $l^+\le12$. Die strikte Wurzelschranke lautet $20-l^+<4(4-\delta^+)$. Insbesondere bei T1 muss $\delta^+=1$ gelten, denn $\delta^+\ge2$ würde $l^+>12$ fordern.

**hergeleitet.** Fixiere einen generischen konstanten Anker $v$; es gibt eine offene Menge konstanter $w$, für die alle genannten Paar- und Profilbedingungen zugleich gelten. Für jedes solche Paar ist die Kernlinie $N_w$ konstant, da sie aus der konstanten Paarrestriktion der Hülle berechnet werden kann und nach (PAIR+) dieselbe ist wie in der echten Zerlegung. Wähle einen konstanten Erzeuger $y$ dieser Linie. Der partielle Rückkehrraum $S_y^+$ im Hüllenquotienten hat wegen $\delta^+=1$ Dimension vier; er ist in $S_y$ enthalten und folglich mit ihm gleich. (Die Hülle hat gemeinsamen Sternkern null, da sie auf den echten Raum surjiziert.) Die Rückkehr $E_y^+:S_y^+\to Y$ ist konstant, weil der Hüllenquotient, der Anker und $y$ konstant sind. Sie projiziert auf dieselbe tatsächliche Rückkehr $E_y$; Eindeutigkeit folgt aus (SN). Somit sind $S_y$ und $E_y$ für diese generischen konstanten Kernlinien konstant.

**hergeleitet.** Die generischen konstanten Richtungen reichen zum Spann der Kernfamilie: Eine rationale lineare Gleichung, die auf einer dichten Menge solcher konstanten Richtungen gilt, gilt identisch (nach Nennerbeseitigung, $k$ unendlich). Wähle daher aus diesen Kernlinien eine konstante Basis $y_1,\ldots,y_{c+1}$ von $U_C$ aus §2.2. Der gemeinsame Rückkehrraum $\bigcap_i S_{y_i}$ ist genau $A_0^X$ (SL5, Spann der linken Faktoren) und ist somit konstant. Auf ihm sind alle $E_{y_i}$ konstant. Durch Linearität erhält man eine konstante Rückkehr $E:A_0^X\otimes U_C\to Y$. Sie hat Quelldimension $3(c+1)\ge6$. Widerspruch zu (CR).

**hergeleitet.** Damit fallen ID 50 und 64 vollständig sowie die $\Delta=1$-Zweige von 48, 49 und 63, unabhängig von $\gamma$. T1 bei $\Delta=1$ ist insgesamt erledigt. Der Beweis überträgt gerade nicht eine Konstanzbehauptung auf den ganzen $R_z$; nur die tatsächlichen Rückkehrgleichungen auf dem konstanten Rechteck werden durch die Hülle festgehalten.

### 2.5 Zusatz im stabilen Zweig bei $\Delta=2$

**hergeleitet.** Bei $\gamma=0$ enthält $R^c$ die aus $D^\vee$ kommenden Funktionale (Punktklassen und Zweitschnitt, 525-Werkzeuge §3.3). Daher $\dim R_z-\dim R^c\le2$. Ergänzung durch höchstens zwei originale quadratisch-polynomiale Produktzeilen ergibt $l^+\le l+4\le12$. Falls es auch nur ein konstantes Paar mit $\dim(R^c|_{\langle v,w\rangle\otimes Y})=9$ gibt, gilt wie in (PAIR)/(PAIR+) durch generische Maximalität auch auf generischen konstanten Paaren Gleichheit der drei Restriktionen. Dann gilt der ganze Schluss §2.4, denn (STR5) gibt wieder $\delta^+=1$. Folglich muss in T1, $\Delta=2,\gamma=0$, jede konstante Paarrestriktion von $R^c$ Dimension höchstens acht haben. Dies ist eine neue notwendige Bedingung, kein eigenständiger Ausschluss dieses Zweigs bei ID 63 oder 21.

## 3. Ansatz II — projizierte Sterne und Vierstern-Konduktor

### 3.1 Gemeinsame Zeile der projizierten Sterne

**hergeleitet.** Angenommen, die Familie $C_x^{\rm pr}$ besitzt eine gemeinsame Zeile, d.h.

$$C_x^{\rm pr}(y)=\chi(x)\phi(y),\qquad \chi:X\to Q,\quad 0\ne\phi\in Y^*.$$

**hergeleitet.** Hier hat $\chi$ Rang $q$, weil die Sternbilder $L$ aufspannen; $\chi(v)=\chi(x_1)=0$. Diese Situation gilt für $q\ge2,\kappa=1$: Eine lineare Familie von Matrizen vom Rang höchstens eins besitzt entweder einen gemeinsamen eindimensionalen Bildraum oder eine gemeinsame Zeile. Zum Beweis schreibe zwei nichtnull Matritzen als reine Tensoren. Sind sowohl ihre Bildfaktoren als auch ihre Zeilenfaktoren unabhängig, hat ihre Summe Rang zwei, unmöglich. Sobald zwei Bildfaktoren unabhängig sind, müssen ihre Zeilen proportional sein, und Vergleich jeder weiteren Matrix mit beiden erzwingt dieselbe Zeile. Bei $q\ge2$ ist der gemeinsame eindimensionale Bildraum ausgeschlossen.

**hergeleitet.** Bei $q=1,e=1$ und $t\le2$ gilt ebenfalls eine gemeinsame Zeile: Gäbe es zwei unabhängige projizierte Zeilen, wähle sie als $C_2^{\rm pr},C_3^{\rm pr}$. Die Kante 23 bildet dann surjektiv auf die ersten beiden Kopien von $Q$ im Dreistern-Koszulbild ab, und eine der anderen Kanten liefert die dritte. Das gäbe $t=3$. Die gemeinsame Zeile wird daher insbesondere bei ID 21 erzwungen.

**hergeleitet (RK1).** Für jedes nichtnull $y$ mit $\dim S_y=4$ gilt unter der gemeinsamen-Zeilen-Hypothese:

$$\dim\chi(S_y)=1,\qquad \phi(E_y x)\chi(s)=\phi(E_y s)\chi(x)\quad(x,s\in S_y),\qquad \phi\circ E_y\ne0.\tag{RK1}$$

**hergeleitet (Beweis).** Die mittlere Identität folgt aus $q_x b(E_y s)=q_s b(E_y x)$ durch Projektion nach $Q$. Wenn $\dim\chi(S_y)\ge2$, erzwingt sie $\phi\circ E_y=0$, indem man zuerst zwei unabhängige Bilder und danach jedes weitere Argument einsetzt. Wäre $\phi\circ E_y=0$, lägen sämtliche Produkte $q_x b(E_y s)$ in $B+q_{x_1}B$, einem Raum der Dimension $5+4=9$. Nach (PQS4) spannen diese Produkte aber zehn Dimensionen auf. Wenn $\chi(S_y)=0$, lägen die Produkte ebenfalls in diesem Neunraum, diesmal ohne Benutzung von $\phi\circ E_y$. Somit gilt (RK1). □

**hergeleitet.** Bei $q\ge3$ hat $\chi(S_y)$ mindestens Dimension $q-1\ge2$, Widerspruch. Bei ID 48 gilt $q=3,e=0$, bei ID 49 $q=3,e=1$, also jeweils $\kappa=1$ nach (HC). Beide IDs fallen vollständig, unabhängig vom Dualspalt. Allgemeiner darf bei T1 mit $q=3$ nicht $\kappa=1$ gelten.

**hergeleitet.** Bei $q=2,\kappa=1$ enthält wegen (RK1) jedes generische $S_y$ den dreidimensionalen Raum $\ker\chi$. Der Durchschnitt dieser $S_y$ ist $A_0^X$ aus (SL5), daher $A_0^X=\ker\chi$. Mit $s\in S_y$, $\chi(s)\ne0$, zeigt die mittlere Gleichung in (RK1), dass $\phi(E_y x)=0$ für alle $x\in A_0^X$. Da die generischen Kernlinien $U_C$ aufspannen, annulliert $\phi$ (unter $b^{-1}$) ganz $A_0b(U_C)$. Bei $c=2$ ist dieser Produktraum gleich $B$, Widerspruch zu $\phi\ne0$. Dies schließt $c=2$ bei ID 35 aus ($q=2,e=1,\kappa=1$). Der Zweig $c=1$ wird im Folgenden ausgeschlossen.

### 3.2 Konduktorungleichung und projektiertes Koszulbild

**übernommen (Quelle: 525-Werkzeuge §§2,4; Rest6 §§2.3–2.5).** Die Schreibweise $(J:M)$ bezeichnet den Konduktor $\{e:Me\subseteq J\}$. Setze

$$E_0=(P:A),\quad c_*=\dim E_0-5,\quad E_i=(E_{i-1}:A)\ (i\ge1).$$

**hergeleitet.** Es gilt $B\subseteq E_0\subseteq P\subseteq\mathcal K$ und $E_{i+1}\subseteq E_i$, weil $1\in A$. Für $M=\langle1,q_1,q_2\rangle$ mit generischem Paar $x_1,x_2$ sei $d_M=\dim(M\mathcal K)^\perp$ und $z_M=\dim(E_0:M)$. Dann

$$d_M+z_M\ge14+3c_*,\qquad z_M\le1+2c_*,\qquad c_*\le d_M-13.\tag{PW5'}$$

**hergeleitet (Beweis).** Die Multiplikationen mit $q_1,q_2$ liefern Abbildungen von $E_0$ in $(\mathcal K/E_0)^2$ und von $\mathcal K^\perp$ in $(E_0^\perp/\mathcal K^\perp)^2$. Sie sind wohldefiniert, weil $AE_0\subseteq P$. Unter der nichtausgearteten Kreuzpaarung sind ihre Bilder orthogonal: $\langle q_1e,q_2k\rangle-\langle q_2e,q_1k\rangle=0$. Die Kerne haben Dimension $z_M$ bzw. $d_M$. Daher $(5+c_*-z_M)+(25-d_M)\le2(8-c_*)$, auch in char 2. Der Schnitt von $(E_0:M)$ mit $B$ liegt im Urbild von $E_0/B$ unter $f_1$, also hat Dimension höchstens $1+c_*$; außerhalb von $B$ kommen höchstens $c_*$ Dimensionen hinzu. Das ergibt (PW5'). □

**hergeleitet.** Für $r_{34}=\dim\operatorname{pr}_{34}(\operatorname{im}H)$, Projektion auf die Komponenten 3,4 des Vierstern-Koszulbilds, gilt unabhängig von der Sättigung:

$$d_M\le21+l-\Delta-r_{34},\qquad r_{34}\ge 2(4+\kappa)+\left\lceil(q-\kappa)/2\right\rceil.\tag{DM5'}$$

**hergeleitet (Beweis).** $AP/P$ ist ein Quotient von $L^4/\operatorname{im}H$ (Kommutativität). Nach weiterer Quotientierung modulo $MP$ bleiben höchstens $2l-r_{34}$ Dimensionen. Der Raum $A\mathcal K/(M\mathcal K+AP)$ ist Quotient von $(A/M)\otimes(\mathcal K/P)$ und besitzt höchstens $2(8-l)$ Dimensionen. Weil $\dim(A\mathcal K)^\perp=5+l-\Delta$, ergibt die Addition

$$d_M\le5+l-\Delta+2l-r_{34}+2(8-l)=21+l-\Delta-r_{34}.$$

**hergeleitet.** Für das zweite Glied wähle $x_2$ generisch mit $\operatorname{rk}C_2^{\rm pr}=\kappa$. Die Kanten 13,23 bzw. 14,24 erzeugen in den Komponenten 3,4 unabhängig je $I_1+I_2$ der Dimension $4+\kappa$. Die Kante 34 erzeugt modulo diesen beiden Kopien den gestapelten Rang der Sterne 3,4; ihre Bildspannen zusammen haben Dimension $q-\kappa$. Der gestapelte Rang ist mindestens $\lceil(q-\kappa)/2\rceil$. Dies beweist (DM5'). Bei $\eta_1=\eta_2=0$ ist die erste Ungleichung sogar Gleichheit (beide Multiplikationsquotienten aus 525-Werkzeuge sind dann exakt); diese Verschärfung wird nicht benötigt. □

### 3.3 Der Fall $c=1$ und $d_M\le14$

**hergeleitet.** Sei $c=1$ in (SL5), also $C'=C$ eine Gerade und $\dim U_C=2$. Der Unterraum $U_C^6$ erzeugt ganz $C^4$ im Koszulbild. Dazu wähle eine Richtungsbasis, in der die ersten beiden Sternfunktionale auf $U_C$ unabhängig sind und die letzten beiden verschwinden (der linke Spannrang ist zwei). Kante 12 erzeugt die ersten beiden Kopien von $C$ unabhängig; Kanten 13 und 14 die beiden anderen. Die Aussage $C^4\subseteq\operatorname{im}H$ ist basisinvariant. Aus der Produktabbildung $L^4\to AP/P$ folgt $C\subseteq E_0/B$, also $c_*\ge1$.

**hergeleitet.** Angenommen, für generisches $M$ gilt $d_M\le14$. Nach (PW5') muss $c_*=1$, $d_M=14$ und $z_M=3$ gelten. Für generisches $x$ besitzt $Z_x=\{e\in E_0:q_xe\in E_0\}$ höchstens drei Dimensionen. Weil für generische Paare $\dim(Z_x\cap Z_w)=3$ gilt, sind diese Räume gleich. Fixiere ein generisches $x$ und variiere $w$ auf der offenen Menge: Linearität von $q_w$ zeigt, dass dieser Raum genau $E_1$ ist. Damit $\dim E_1=3$. Außerdem gilt $E_0/B=C$ und $E_1\cap B=b(U_C)$ (nach der Schnittcharakterisierung aus §2.2).

**hergeleitet.** Die induzierten Sterne $g_x:E_0/E_1\to P/E_0$ sind unter $E_0/E_1\simeq Y/U_C$ und $P/E_0=L/C$ exakt die Quotientensterne $f'_x$ aus (SL5); sie sind generisch injektiv, die Quelle hat Dimension drei. Für $e\in E_1$ definiere $v_i=q_i e\bmod E_1\in E_0/E_1$. Dann

$$g_i(v_j)=g_j(v_i)\quad(1\le i<j\le4).\tag{COMP4}$$

**hergeleitet.** Dies ist die gesuchte Vierstern-Kompatibilität. Sie wird **nicht** mit $\ker H$ identifiziert. Ein Lösungstupel wird wegen der Injektivität von $g_1$ bereits durch $v_1$ bestimmt. Weiter müssen die Bilder $g_2(v_1),g_3(v_1),g_4(v_1)$ in $\operatorname{im}g_1$ liegen. Sei $\tau$ der Rang der drei gestapelten Projektionen modulo $\operatorname{im}g_1$; dann ist die Lösungsraumdimension höchstens $3-\tau$. Da die Quotientensternbilder $L/C$ aufspannen, gilt $\tau\ge1$, sobald $q>0$ (sogar $\tau\ge\kappa$). Der Kern der Abbildung $e\mapsto(v_i)$ ist $E_2$. Somit

$$\dim E_2\ge\tau\ge1.\tag{E2-low}$$

**hergeleitet.** Andererseits ist $\dim E_2\le1$: Hätte $E_2$ mindestens zwei Dimensionen, läge wegen $\dim(E_0/B)=1$ ein nichtnuller Vektor $b_0\in E_2\cap B$, und $Ab_0\subseteq E_1$ hätte nach (SN) fünf Dimensionen statt höchstens drei. Dasselbe Argument zeigt $E_2\cap B=0$. Sei $t_0$ ein Erzeuger der Linie $E_2$. Weil $At_0\subseteq E_1$ Dimension höchstens drei hat, gibt es $0\ne a_*\in A$ mit $a_*t_0=0$. Wenn $At_0$ mindestens zweidimensional wäre, träfe es $B$ nichttrivial; jeder Vektor in $At_0$ wird von $a_*$ annulliert, im Widerspruch zu (SN). Also $At_0=Ft_0$. Insbesondere ist $E_0=B\oplus Ft_0$, und $t_0$ ist ein gemeinsamer Eigenvektor aller Multiplikationen aus $A$.

### 3.4 Eine stabile Konduktorlinie ist hier unmöglich

**hergeleitet (SLQ).** Unter $E_0=B\oplus Ft_0$, $At_0=Ft_0$ und $E_1\cap B\ne0$ gibt es keine solche Zerlegung mit $l\le8$. Dies verstärkt die bloße Konduktor-Dimensionsrechnung; die stabile Linie ist nicht als Vektor aus $B$ zu behandeln.

**hergeleitet (Beweis).** Wähle $0\ne y$ mit $b(y)\in E_1\cap B$. Schreibe

$$q_x t_0=\lambda(x)t_0,\qquad q_x b(y)=b(Ex)+\ell(x)t_0,$$

**hergeleitet.** mit $F$-linearen $\lambda,\ell:X\to F$, $E:X\to Y$. Es gilt $\lambda(v)=1$. Für $x\in\ker\lambda$ mit $Ex=0$ folgt $q_xb(y)=\ell(x)t_0$, aber die linke Seite verschwindet auf dem Träger von $t_0$. Also ist $q_xb(y)=0$ und $x=0$ nach (SN). Somit $\operatorname{rk}E\ge4$. Mit $\mu=b(y)/u$ lautet die Identität $b(Ex)=\mu a(x)-\ell(x)t_0$. Weiter ist $W(a(x)t_0)=0$, weil $a(x)t_0=u\lambda(x)t_0$ und $t_0\in P$. Für konstantes $x$ gilt daher $W(a(x)t_0')=-W(\dot a(x)t_0)$. Auf dem Träger von $t_0$ gilt $a_t(x)=u_t\lambda(x)$, also

$$W(\dot a(x)t_0)=\lambda(x)W(u't_0)+\lambda'(x)W(ut_0)=\lambda(x)T_0,\quad T_0=W(u't_0).$$

**hergeleitet.** Differenziere die Rückkehridentität für konstantes $x$, multipliziere mit $a(s)$ und wende $W$ an. Der Term mit $E'x$ verschwindet nach $W(ab)=0$, der mit $\ell'(x)t_0$ nach $W(a(s)t_0)=0$. Benutze $\mu a(s)=b(Es)+\ell(s)t_0$ und (B4). Man erhält, anschließend $F$-bilinear fortgesetzt,

$$W(\mu' a(x)a(s))=-s\otimes Ex-x\otimes Es-[\ell(s)\lambda(x)+\ell(x)\lambda(s)]T_0.\tag{SLQ-pol}$$

**hergeleitet.** Alle Produkte $\mu a(x)a(s)$ liegen in $uP$: Sie sind $a(s)b(Ex)+\ell(x)\lambda(s)ut_0$. Behauptung: Ihr Spann hat Dimension mindestens 14. Sei $Q_0\in\operatorname{Sym}^2 X$ im Kern. Wie bei (PQS) folgt $\mu'Q_0(a)=0$. Polarisiert liefert (SLQ-pol) eine Gleichung

$$(Q_0+Q_0^T)E^T=-\alpha(Q_0)T_0,$$

**hergeleitet.** wobei $Q_0$ auf der linken Seite als obere Dreiecks-Koeffizientenmatrix notiert wird und $\alpha$ der lineare Skalar aus dem letzten Term ist. Wir zeigen, dass $\alpha$ auf dem Kern injektiv ist. Angenommen $\alpha(Q_0)=0$. Bei char $\ne2$ ist die symmetrische Matrix $Q_0+Q_0^T$ im Kern von $E$ getragen (transponiere die Gleichung); da $\dim\ker E\le1$, bleibt höchstens das Quadrat eines Erzeugers $x_0\ne0$ von $\ker E$. Für diesen gilt $q_{x_0}b(y)=\ell(x_0)t_0\ne0$ und $\lambda(x_0)\ne0$ (sonst läge $x_0$ im bereits ausgeschlossenen Schnitt mit $\ker\lambda$). Also $\mu a(x_0)^2=\ell(x_0)\lambda(x_0)ut_0\ne0$. Kein solches Quadrat gehört zum Kern. Bei char 2 ist $Q_0+Q_0^T$ alternierend und wegen $\operatorname{rk}E\ge4$ vom Rang höchstens eins; daher ist es null. Die verbleibende Frobenius-Diagonalquadrik verschwindet auf den aktiven $a_t$ mit $\mu_t\ne0$, die nach (SN) ganz $X^*$ aufspannen. Also ist sie null. Somit ist in jeder Charakteristik $\alpha$ auf dem Kern injektiv und der Kern höchstens eindimensional. Der Spann der gewichteten Quadriken besitzt mindestens $15-1=14$ Dimensionen, mehr als $\dim P\le13$. Widerspruch. □

**hergeleitet.** Zusammen mit §3.3 ergibt sich der allgemeine Ausschlussfilter

$$\boxed{\delta=1,\ c=1,\ q>0,\ d_M\le14\text{ für generisches }M\quad\Longrightarrow\quad\text{unmöglich}.}\tag{CF}$$

**hergeleitet.** Bei ID 21 ($q=1,\kappa=1,\Delta=2$) liefert (DM5') $r_{34}\ge10$, $d_M\le14$; bei ID 35 ($q=2,\kappa=1,\Delta=2$) $r_{34}\ge11$, $d_M\le14$; bei ID 63 im Zweig $\Delta=2$ ($q=4,\kappa=2$) $r_{34}\ge13$, $d_M\le14$. Also fällt $c=1$ in allen drei Fällen. ID 35 fällt damit vollständig (der Zweig $c=2$ fiel in §3.1). Für ID 63 bei $\Delta=2$ bleibt nur $c=2$. Die $\Delta=1$-Fälle sind schon in §2.4 erledigt; (CF) wird dort nicht benötigt.

### 3.5 ID 21: Reduktion auf einen inseparablen Sonderfall

**hergeleitet.** Es bleibt bei ID 21 nur $c=2$. Nach §3.1 gilt $C_x^{\rm pr}(y)=\chi(x)\phi(y)$ mit $\chi$ hier skalarwertig (identifiziere $Q$ mit $F$). Wenn $\chi|_{A_0^X}=0$, folgt wie in §3.1 aus (RK1), dass $\phi$ auf $b^{-1}(A_0b(U_C))=Y$ verschwindet, Widerspruch. Also existiert $s_*\in A_0^X$ mit $\chi(s_*)\ne0$. Definiere auf $U_C$ die lineare Form

$$\psi(y)=\phi\big(b^{-1}(q_{s_*}b(y))\big)/\chi(s_*).$$

**hergeleitet.** Dies ist wegen $s_*\in A_0^X$ wohldefiniert. Für jede nichtnulle Kernlinie der generischen Familie gilt wegen (RK1) und $s_*\in S_y$:

$$\phi(E_y x)=\psi(y)\chi(x)\quad(x\in S_y),\qquad \psi(y)\ne0.\tag{Psi}$$

**hergeleitet.** Nach (SL5) hängt die Auswertung auf $U_C$ nur von zwei Richtungskomponenten ab. In einer Basis von $U_C$ und $C'$ ist diese Auswertung ein $2\times3$-Büschel $sF_1+tF_2$ vom generischen Rang zwei. Die generische Kernlinie wird durch die vorzeichenbehafteten $2\times2$-Minoren parametrisiert. Nach Kürzung ihres homogenen größten gemeinsamen Teilers erhält man einen Vektor $m(s,t)$ von homogenen Polynomen gleichen Grades $d\le2$, ohne gemeinsamen projektiven Nullpunkt über dem algebraischen Abschluss. Weil die generischen Kernlinien den dreidimensionalen Raum $U_C$ aufspannen, muss $d=2$ gelten (bei $d=0,1$ läge der Spann in höchstens zwei Dimensionen). Für jeden projektiven Parameter über einer Erweiterung ist $m(s,t)\ne0$ und $\dim f(V,m(s,t))\le1$ (die entsprechenden Minoren verschwinden identisch); wegen $D=0$ ist die Dimension genau eins. Somit gilt $\dim S_{m(s,t)}=4$ und $A_0^X\subseteq S_{m(s,t)}$ auch an besonderen Parametern.

**hergeleitet.** Das binäre homogene Quadratpolynom $p(s,t)=\psi(m(s,t))$ ist nicht identisch null nach (Psi). Hätte es einen projektiven Nullpunkt über einer separablen algebraischen Erweiterung von $F$, wäre (PQS) auch dort anwendbar, und die Kommutativitätsrechnung (RK1) ergäbe (Psi) für diese spezielle Kernlinie, also Widerspruch. Hier wird weder ein generischer Rang an einem speziellen Parameter vorausgesetzt noch eine Ableitung über eine inseparable Erweiterung benutzt.

**hergeleitet.** In char $\ne2$ besitzt jedes nichtnulle binäre homogene Quadratpolynom einen solchen separablen Nullpunkt (bei einer doppelten Nullstelle ist sie bereits rational). In char 2 gilt das ebenso bei nichtverschwindendem Mischkoeffizienten, und bei einem rationalen Nullpunkt ohnehin. Der einzige nicht erledigte Fall ist

$$\operatorname{char}F=2,\qquad p(s,t)=\alpha s^2+\beta t^2,\quad \alpha\beta\ne0,\quad \alpha/\beta\notin F^2.\tag{INS}$$

**offen.** (INS) kann über $F=k(z)$ nicht allein mit der algebraischen Abgeschlossenheit von $k$ verworfen werden (z.B. ist $z$ kein Quadrat in $F$). Die Ableitung $d/dz$ setzt sich nicht allgemein auf eine rein inseparable Erweiterung fort. Die Anwendung von (PQS) an einer solchen Wurzel wäre deshalb unbegründet. Der verbleibende ID-21-Zweig ist auf genau diese zusätzliche notwendige Bedingung reduziert; es wird kein Ausschluss über jedem Körper behauptet.

## 4. Abbruch und reproduzierbare Zählung

**hergeleitet.** Die beiden Ansätze sind ausgeschöpft. Die vier Rest-IDs aus §0 stammen unmittelbar aus der alten Liste. Für die Zählung sind die Regeln: (PQS4) schließt T1 mit $l=4$ aus; (RK1) schließt T1 mit $q=3,\kappa=1$ aus; (CR)+(PAIR+) schließen T1 mit $\Delta=1$ aus; (RK1)+(CF) schließen beide $c$-Zweige von ID 35 aus. (CF) schränkt ID 21 und 63 weiter ein. (INS) entfernt ID 21 in char $\ne2$. Die Regeln benutzen keine numerische Stichprobe von Zerlegungen.

**hergeleitet.** Das nachstehende Python-3-Programm reproduziert die reine Profilbuchhaltung, einschließlich der $\gamma$-Verzweigungen der Vorarbeit und aller hier verwendeten numerischen Schranken. Die qualitativen Lemmas sind als benannte Ausschlussregeln implementiert; das Programm prüft nicht die Beweise dieser Lemmas und sucht keine Verfahren. $c$ wird nur für T1 verzweigt, bei T2 steht dafür `None`.

```python
from math import ceil
# ID, l, h, delta, old Delta values
rows = [
 (6,4,13,1,(2,3)), (7,4,14,1,(2,)),
 (10,4,14,2,(2,)), (21,5,15,1,(2,)),
 (35,6,16,1,(2,)), (48,7,16,1,(1,2,3)),
 (49,7,17,1,(1,2)), (50,7,18,1,(1,)),
 (52,7,17,2,(2,)), (63,8,18,1,(1,2)),
 (64,8,19,1,(1,))]

def remaining(char2):
    out = {}
    for i,l,h,delta,Deltas in rows:
        q=l-4; e=h-l-8-delta
        branches=set()
        for D in Deltas:
            assert D <= 12+l-h
            gammas=range(D+1)
            if l==4 and D==2: gammas=range(2) # prior exclusion
            for gamma in gammas:
                for c in ((1,2) if delta==1 else (None,)):
                    if delta==1 and (l==4 or D==1): continue
                    for kap in range((q+2)//3,(q+2*e)//3+1):
                        if delta==1 and kap==1 and q>=3: continue
                        if delta==1 and kap==1 and q==2 and c==2: continue
                        rmin=2*(4+kap)+(q-kap+1)//2
                        dmmax=21+l-D-rmin
                        if delta==1 and c==1 and q>0 and dmmax<=14: continue
                        if i==21 and not char2: continue # INS
                        branches.add((D,gamma,c,kap))
        if branches: out[i]=sorted(branches)
    return out

print('Input T:', len(rows))
for char2 in (False,True):
    out=remaining(char2)
    print('char 2' if char2 else 'char != 2')
    print('remaining IDs:', ', '.join(f'{i:02}' for i in out))
    print('excluded IDs:', ', '.join(f'{i:02}' for i,*_ in rows if i not in out))
    for i,br in out.items():
        print(f'{i:02}:',br)
```

**hergeleitet.** Tatsächliche Ausgabe des ausgeführten Programms:

```text
Input T: 11
char != 2
remaining IDs: 10, 52, 63
excluded IDs: 06, 07, 21, 35, 48, 49, 50, 64
10: [(2, 0, None, 0), (2, 1, None, 0)]
52: [(2, 0, None, 1), (2, 1, None, 1), (2, 2, None, 1)]
63: [(2, 0, 2, 2), (2, 1, 2, 2), (2, 2, 2, 2)]
char 2
remaining IDs: 10, 21, 52, 63
excluded IDs: 06, 07, 35, 48, 49, 50, 64
10: [(2, 0, None, 0), (2, 1, None, 0)]
21: [(2, 0, 2, 1), (2, 1, 2, 1), (2, 2, 2, 1)]
52: [(2, 0, None, 1), (2, 1, None, 1), (2, 2, None, 1)]
63: [(2, 0, 2, 2), (2, 1, 2, 2), (2, 2, 2, 2)]
```

## 5. Prüfpflichten und Übergabe

**offen.** Gegenlesung besonders an folgenden Stellen erwünscht: (1) (PR) für bewegte Rückkehrräume, einschließlich der Diagonalquadriken in char 2; (2) (SL5), besonders die Sylvester-Ungleichung und die Irreduzibilität der Familie der Kernlinien; (3) (CR) und der Übergang von (PAIR+) zu einer konstanten rechteckigen Rückkehr, ohne Konstanz des ganzen Produktdualraums zu unterstellen; (4) die Projektion in (DM5') und die generische Schnittgleichheit für $E_1$; (5) (SLQ-pol), insbesondere der Korrekturterm der stabilen Konduktorlinie und die Injektivität von $\alpha$ auf dem Quadrikenkern; (6) (INS), insbesondere die Beschränkung auf separable Erweiterungen bei (PQS). Die Vierstern-Kompatibilität ist dabei nur eine obere Schranke der Lösungsraumdimension, keine Identifikation mit einem Koszulkern.

**offen.** Für ID 10 und 52 fehlt weiterhin ein eigener T2-Hebel. Für ID 63 bleibt die Zweispur der Kernbildgeraden ($c=2$) im gesättigten Zweig $\Delta=2$; hier wäre eine Analyse der beiden Bildrichtungen und ihrer Kopplung statt einer gemeinsamen Zeile naheliegend. Für ID 21 bleibt nur (INS). Keine dritte Angriffslinie in diesem Bericht. Weder Repository-Änderung noch Kontaktaufnahme noch Einreichung.
