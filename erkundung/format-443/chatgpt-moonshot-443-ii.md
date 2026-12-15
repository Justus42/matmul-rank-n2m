Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot 443 II: Ausschluss der Länge 31 über jedem Körper

## 0. Ergebnis und Prüfstatus

**Hergeleitet (Beweisentwurf).** Für jeden Körper K gilt

$$\boxed{R_K(\langle4,4,3\rangle)=R_K(\langle4,3,4\rangle)\ge32.}$$

Der Angriff setzt `chatgpt-moonshot-443.md` fort. Er verwendet dessen Untergrenze 31, die starke Normalform, Zweikernbarriere, Sternabschätzung und Zweitschnitt-Ungleichung. Die folgenden neuen Glieder schließen Länge 31 aus:

1. Ein Restbudget von höchstens eins in der Zweitschnitt-Ungleichung ist unmöglich (§§3–4). Dazu kommen eine projektive Dimensionsabschätzung und eine gewöhnliche Matrix-Flachlegung des Tensors mit Rang 48. Die Flachlegung zählt die Ränge der ursprünglichen rechten Koeffizientenmatrizen.
2. Die Fälle des Dualzuwachses g=0,1 werden **ohne** Rang-eins-Freiheit ausgeschlossen (§5). Statische Punktklassen tragen nur einen kleinen gemeinsamen rechten Richtungsraum; bei g=1 gibt es zusätzlich höchstens eine Ausnahmefaser mit linkem Richtungsraum der Dimension höchstens zwei.
3. Es bleiben genau drei numerische Profile (§6), alle mit (rho,delta,k,s,g)=(3,1,5,3,2).
4. Die Fälle l=5,7 verletzen die Rückkehrspann-Schranke, weil die beiden Quotientenbilder disjunkt sind und dieselben Kerne besitzen. Bei l=6 liefert der **nächste Koeffizient der Schur-Komplement-Identität**, C A B=0, die fehlende Invarianz der gemeinsamen Bildgeraden (§7). Auch dies ist ein Widerspruch.

Die Untergrenze 32 ist noch nicht unabhängig gegengelesen, nicht in Lean formalisiert und nicht als Projektresultat geprüft. Kein Verfahren unter 38 gefunden. Über C bleibt das Intervall [32,38], sofern die neue Herleitung trägt; über F₂ war 32 bereits bekannt (Wu–Peng). Kein Anspruch auf vollständige Literaturwache oder Neuheitszertifikat. Der genaue Wert ist weiterhin offen. Die Obergrenze 38 ist nicht pauschal für alle Körper behauptet.

## 1. Lesestand, Eingänge und Notation

Nur lesend, gleicher fixierter Repo-Stand wie im ersten Angriff: [`6afa6232407f3c1beb994bc99585c3f8e3266bd0`](https://github.com/Justus42/matmul-rank-n2m/commit/6afa6232407f3c1beb994bc99585c3f8e3266bd0), 15.12.2026. Keine Repo-Änderungen. Eingänge: `chatgpt-moonshot-443.md`, insbesondere §§2–6 und §7.3; `erkundung/n2n/chatgpt-n4-beweisfassung.md`, §§2–4 (Rückkehrspann, Stern, Matrixbüschel); `erkundung/n2n/chatgpt-moonshot-4210.md` (Dualspalt); `erkundung/fable-grundfragen.md` (Kernbuchführung). In diesem Folgeangriff kein erneuter Repo-Checkout; verwendet wird der im Vorgänger dokumentierte Stand.

Kleine exakte Ränge als Eingänge: R_K(4,2,4)=26 (geprüfter Projektsatz `MatMulRank.rank_four_two_four_eq_26`); R_K(3,2,4)≥20 (Yang, [arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393v3), Satz 1, ceil((24m+2)/5) bei m=4). Beide über beliebigen Körpern. Insbesondere R_K(4,3,2)≥20 durch Formatsymmetrie. Ferner folgt R_K(3,3,4)≥24 durch elementare Substitution (siehe §4.1); dafür ist keine eigene neue externe Rangschranke erforderlich.

Externer Vergleich: [Leaps in Bounds 3-4-4](https://leapsinbounds.org/constants/matmul-rank-3-4-4/) nennt 28 als komplexe Untergrenze und 38 als obere Konstruktion. [Wu–Peng, Lower bounds of 32 and 39 for binary matrix multiplication](https://hexagonmath.org/2612.00461v1), Dezember 2026, beweist 32 über F₂. Diese Quellen werden nicht als Beweiseingänge der neuen Schranke benutzt.

Angenommen, eine Zerlegung der Länge 31 existiert. Nach dem ersten Angriff (Untergrenze 31 über jedem Körper) ist sie auch nach Übergang zum algebraischen Abschluss des Ausgangskörpers minimal. Wir dürfen daher den Ausgangskörper K als algebraisch abgeschlossen annehmen. Wir arbeiten weiter über F=K(z,w) mit algebraisch unabhängigen z,w. Für projektive Dimensionsargumente kann F nochmals algebraisch abgeschlossen werden; die starke Normalisierung bleibt dabei erhalten, alle Ränge der fest definierten linearen Abbildungen bleiben gleich. Die spätere Matrixbüschel- und Ableitungsrechnung wird über F geführt; es wird keine Ableitung durch eine inseparable Erweiterung fortgesetzt.

Notation wie im Vorgänger (der innere Raum habe Dimension drei): X=F⁴, Y=F⁴, Z=Y⊕Y; p=(1,z,w), v₁=(-z,1,0)ᵀ, v₂=(-w,0,1)ᵀ. Die ursprünglichen Koeffizienten seien α_t, β_t, O_t, t=1,…,31. a(x)_t=α_t(xp), b_i(y)_t=β_t(v_i yᵀ), b(y₁,y₂)=b₁(y₁)+b₂(y₂). W(c)=Σ c_t O_t. Wähle x₀ mit u=a(x₀) koordinatenweise nichtnull; q_x=a(x)/u, A=q_X (Raum der normierten linken Formen, 1∈A), B=b(Z), Ŵ=W diag(u), Kcal=ker Ŵ, P=A B. Produkte von Räumen sind die Spannen koordinatenweiser Produkte.

Aus der starken Normalisierung (SN) folgt q_x b(y)≠0 für x≠0, y≠0, auch nach jeder Skalarerweiterung. Die Bilinearabbildung M:X⊗Z→P durch M(x⊗y)=q_x b(y) ist surjektiv und besitzt keine nichtnull zerlegbaren Elemente im Kern. Insbesondere dim B=8, dim Kcal=15, B⊂P⊂Kcal. Die Ausgangsmatrizen α_t,β_t werden als 4×3 bzw. 3×4 Koeffizientenmatrizen aufgefasst; ihr Rang bedeutet hier gewöhnlicher Matrixrang, nicht Tensorrang. Ihre Auswertungen auf inneren Richtungen schreiben wir auch a_t(p)∈X* bzw. β_t(v)∈Y*, unabhängig vom normierten a(x), um die Koeffizienten von p und v sichtbar zu machen.

Setze F_i(y)=[q_{x_i} b(y)] in Q=Kcal/B (i=1,2,3), mit maximalrangigem F₁, ρ=rk F₁=max rk F_x. L=Σ im F_i, l=dim L. N=ker F₁, δ=dim(F₂(N)+F₃(N)). D_R=∩ ker F_i, s=dim D_R, U=Z/D_R, k=dim U=8−s. f_i:U→L seien die induzierten Abbildungen. Sternabbildung H(y₁,y₂,y₃)=(F₂y₁+F₃y₂,−F₁y₁+F₃y₃,−F₁y₂−F₂y₃), h=rk H. Ferner I=im f₁ und t=rank(\bar f₂,\bar f₃) auf U, wobei Balken modulo I bedeuten. Achtung: t ist hier eine Rangzahl, nicht der Produktindex, wenn t in einer Formel ohne Index steht.

Dualraum D=(A Kcal)^⊥, d=dim D, G=A D, g=dim G−d, j=dim G=d+g. G⊂Kcal^⊥ durch die Definition von D. Identifiziere Kcal^⊥ über Ŵ* mit (X⊗Y)* und bezeichne den G entsprechenden Raum mit R. Insbesondere dim R=j. Anders als D_R ist D ein Raum im dualen Koordinatenraum F³¹. Der neue Restparameter ist

$$\boxed{b_*=8+l-2j.}$$

Er bezeichnet die **Kodimension von R⊕R im Zeilenraum von M**, nicht den Yang-Schlupf aus der inneren Dimension zwei.

## 2. Bilanzen aus dem ersten Angriff (übernommen)

$$\begin{gathered}
3\le\rho\le\min(l,k),\quad l\le7,\quad5\le k\le8,\quad k\le\rho+2\delta,\\
h\ge2\rho+\delta+t,\qquad l-\rho\le2t,\\
2h\ge3\rho+l+2\delta,\\
d\ge h-5,\qquad R\oplus R\subseteq\operatorname{row}M,\qquad b_*\ge0.
\end{gathered}\tag{B}
$$

Zur Erinnerung an die Herkunft: Die Zweikernbarriere aus dem Vorgänger ergibt s≥2 ⇒ dim(A b(D_R))≥s+5. Weil dieser Raum in B liegt, folgt s≤3 (trivial auch für s≤1). Der Stern liefert h≥2ρ+δ+t und l−ρ≤2t. Das Produktwachstum liefert dim A Kcal≤36−h. Der Nennertrick mit den beiden gemischten Brent-Familien liefert R⊕R⊂row M. Dies sind nicht Annahmen an ein statisches Polynommodell. Insbesondere ist der Nennertrick für zwei Schnitte im Vorgänger §5.2 zu prüfen.

Für die folgende Rechnung genügt die unmittelbare Folge

$$\boxed{b_*\le18-3\rho-2\delta-2g.}\tag{RB}$$

Denn b_*=8+l−2(d+g)≤18+l−2h−2g. Ferner ist 3ρ+2δ≥11: bei ρ=3 ist δ≥1 wegen k≥5; bei ρ=4 ist ebenfalls δ≥1; bei ρ≥5 folgt die Ungleichung bereits aus 3ρ≥15.

## 3. Zwei projektive Lemmata

### 3.1 Nichtverschwindende bilineare Abbildung

**Hergeleitet.** Ist E:S⊗T→V eine lineare Abbildung mit E(s⊗t)≠0 für alle nichtnull s,t auch über einem algebraischen Abschluss, so gilt bei dim S,dim T≥1

$$\operatorname{rk}E\ge\dim S+\dim T-1.\tag{Hopf}$$

Beweis: Im projektiven Raum P(S⊗T) hat die Segre-Varietät der zerlegbaren Vektoren Dimension dim S+dim T−2. Ihr Schnitt mit dem projektivierten Kern ist leer. Ein linearer Raum der Kodimension rk E kann eine nichtleere projektive Varietät nur dann verfehlen, wenn seine Kodimension größer als deren Dimension ist (projektiver Dimensionssatz). Dieselbe Argumentation gilt, wenn der Kern null ist. Dies ist der elementare projektive Dimensionssatz, kein charakteristikabhängiges Klassifikationsresultat. Wir wenden (Hopf) auf M und Einschränkungen von M an; SN sichert immer die benötigte Hypothese.

### 3.2 Zwei Kopien eines kleinen Dualraums

**Hergeleitet.** Wenn j≤6, gilt

$$\boxed{j+b_*\ge8.}\tag{Geom}$$

Beweis: Über dem algebraischen Abschluss von F ist

$$\mathscr Z_R=\{([x],[y])\in\mathbb P(X)\times\mathbb P(Y):\phi(x\otimes y)=0\ \forall\phi\in R\}$$

der Schnitt der 6-dimensionalen Segre-Varietät mit j Hyperflächen. Bei j≤6 ist er nichtleer und hat eine Komponente der Dimension mindestens 6−j. Die Abbildung ([x],[y],[a:b])↦[x⊗(ay,by)] bettet diese Komponente mal P¹ projektiv in die Segre-Varietät von X⊗Z ein (Segre-Abbildung der drei Faktoren). Bilddimension mindestens 7−j. Auf dem Bild verschwinden beide Kopien von R. Ergänze R⊕R durch b_* lineare Formen zu row M. Wegen SN dürfen diese b_* Formen auf dem Bild keinen gemeinsamen Nullpunkt haben. Der projektive Dimensionssatz liefert b_*>7−j, also (Geom). □

**Folge.** Bei b_*≤1 ist j=7 und R selbst nichtsingulär auf X×Y: Für einen nichtnull zerlegbaren gemeinsamen Nullvektor x⊗y von R läge die 2-dimensionale Ebene x⊗span((y,0),(0,y)) im Annihilator von R⊕R. M ist auf dieser Ebene injektiv, da x fix nichtnull. b_*≤1 kann nicht zwei Dimensionen trennen. Also besitzt R keinen nichtnull zerlegbaren gemeinsamen Nullvektor, auch nach Körpererweiterung. Nach (Hopf) ist j≥7, und 2j≤dim P≤15 gibt j=7.

Für einen solchen 7-dimensionalen R gilt für jeden linken Unterraum V⊂X*, 1≤dim V≤3,

$$\dim(R\cap(V\otimes Y^*))\le\dim V.\tag{Fiber}$$

Denn die Einschränkung von R auf V^⊥×Y bleibt nichtsingulär. Ihr Rang ist nach (Hopf) mindestens (4−dim V)+4−1=7−dim V; ihr Kern ist genau der angegebene Schnitt. Insbesondere hat eine Faser R∩(q⊗Y*) für q≠0 Dimension höchstens eins.

## 4. Hauptlemma: b_*≤1 ist unmöglich

### 4.1 Flachlegung 48 und zwei kleine Klassenabschätzungen

**Hergeleitet.** Jede Zerlegung von ⟨4,3,4⟩ erfüllt

$$\sum_{t=1}^r\operatorname{rk}(\beta_t)\ge48.\tag{Flat48}$$

Schreibe den Matrixmultiplikationstensor in Standardbasen als Σ_{i=1}⁴ Σ_{k=1}³ Σ_{j=1}⁴ A_{ik}^*⊗B_{kj}^*⊗O_{ij}. Spalte den mittleren Matrixslot in seine beiden Faktoren auf. Lege die Faktoren (A-Slot, j-Index) gegen (k-Index, O-Slot) flach. Die resultierende 48×48-Matrix ist bis auf Basisreihenfolge eine Permutationsmatrix. Der Beitrag eines Produkts α_t⊗β_t⊗O_t hat in derselben Flachlegung Rang rk β_t (Kroneckerprodukt mit zwei nichtnull Vektoren). Rangsubadditivität gibt (Flat48). Keine Charakteristikbeschränkung.

Sei T_high={t:rk β_t≥2}. Wegen r=31, rk β_t≤3 gilt 48≤31+2|T_high|, also |T_high|≥9. Sind alle hohen Ränge höchstens zwei, gilt sogar |T_high|≥17.

Wir brauchen zwei Tatsachen über Klassen gleicher normierter q_t, also über die Gleichheit a_t(p)/a_t(p)(x₀) als linearer Formen auf X. Hier ist a_t(p) die ursprüngliche Auswertung α_t(·p).

- **Bewegte Klasse.** Ist der ursprüngliche Rang von α_t≥2, so sind die Koeffizienten von a_t(p) affin-lineare Polynome in z,w mit ggT 1: ein nichtkonstanter gemeinsamer Teiler würde alle Komponenten proportional machen. Projektive Proportionalität zweier solcher Vektoren über K(z,w) impliziert konstante Proportionalität über K (teilerfremden Bruch ausschreiben). Eine Rang-eins-Zeile hat dagegen konstante projektive Richtung und kann nicht in derselben bewegten Klasse liegen. Die ursprünglichen α_t einer bewegten Klasse sind also alle proportional.
- **Statische Klasse.** Alle α_t haben Rang eins und dieselbe konstante äußere Richtung q∈K⁴*; sie liegen in q⊗K³ (Dimension drei).

Eine bewegte Klasse enthält höchstens 5 Produkte. Restriktion von A auf den Kern ihrer gemeinsamen α-Form entfernt die ganze Klasse. Wähle eine innere Zeilenrichtung p, auf deren entferntem linken Schnitt {xp:x∈K⁴} die Form nicht identisch null ist. Beschränke B auf Matrizen mit Bild in ker p. Jede linke Eingabe des verbleibenden 4×2-Formats kann durch Korrektur um xp in den Kern von α gehoben werden, ohne das Produkt zu ändern. Damit entsteht eine Zerlegung von ⟨4,2,4⟩ mit höchstens 31−|C| Produkten. Aus 26≤31−|C| folgt die Behauptung.

Eine statische Klasse enthält höchstens 7 Produkte. Restriktion von A auf Matrizen mit Bild in ker q entfernt die ganze Klasse; nach Projektion der Ausgabe bleibt ⟨3,3,4⟩. Hier gilt R_K(3,3,4)≥24: Wähle eine zu entfernende innere Gerade L und beschränke A auf A|_L=0. Auf dem 4-dimensionalen Raum rechter Matrizen mit Bild in L spannen die ursprünglichen rechten Koeffizientenformen den Dualraum, denn sonst gäbe es ein nichtnull B, dessen Produkt mit jedem A null wäre. Wähle vier Pivotterme; jede rechte Eingabe des 3,2,4-Formats kann unter Korrektur um diesen Raum so gehoben werden, dass alle vier Pivotformen verschwinden. Daher R_K(3,3,4)≥4+R_K(3,2,4)≥24. Folglich 24≤31−|C|. □

Beachte: Die Klassenabschätzung betrifft die äußere Richtung der statischen linken Faktoren. Sie ist nicht die frühere Substitution nach gemeinsamer **innerer** Richtung und verwechselt die beiden nicht.

### 4.2 Fall b_*=0

Nach §3.2 ist R nichtsingulär, j=7. Der ganze Zeilenraum von M ist R⊕R. Seine t-te Zeile ist

$$(q_t\otimes b_{1,t},q_t\otimes b_{2,t}),$$

wobei q_t∈X* die t-te normierte Koordinatenform ist und b_{i,t}∈Y* die t-te Zeile von b_i. Beide Tensoren liegen in R. Nach (Fiber) sind b_{1,t},b_{2,t} proportional. Dies heißt, dass die ursprüngliche Abbildung v↦β_t(v) auf der generischen inneren 2-Ebene ker p Rang höchstens eins hat. Eine ursprüngliche Matrix vom Rang ≥2 hätte auf einer generischen 2-Ebene Rang zwei (Nichtverschwinden eines 2-Minors). Also sind alle β_t vom Rang eins, im Widerspruch zu (Flat48). □

### 4.3 Fall b_*=1: Quotientenrichtungen

Nach §3.2 ist wieder j=7 und (Fiber) verfügbar. Schreibe row M=(R⊕R)+F(Z₁,Z₂). Bezeichne mit z_i die Klasse von Z_i im Quotienten Q_R=(X*⊗Y*)/R. Mindestens eines der z_i ist nichtnull. Für jede t-te Zeile gibt es λ_t∈F mit

$$([q_t\otimes b_{1,t}],[q_t\otimes b_{2,t}])=\lambda_t(z_1,z_2).\tag{E1}$$

Für t∈T_high sind b_{1,t},b_{2,t} unabhängig (generische 2-Ebene), also λ_t≠0 nach (Fiber). Setze L_q=(q⊗Y*+R)/R und d_q=dim(R∩(q⊗Y*))≤1. Sind q,q' projektiv verschieden, so liefert (Fiber) auf V=span(q,q')

$$\dim(L_q\cap L_{q'})=\dim(R\cap(V\otimes Y^*))-d_q-d_{q'}\le2-d_q-d_{q'}.\tag{E2}$$

Die Dimensionsformel folgt daraus, dass q⊗Y* und q'⊗Y* disjunkt sind und ihr Summenraum V⊗Y* ist. Für alle hohen t liegen z₁,z₂ in L_{q_t}.

**Fall dim span(z₁,z₂)=1.** Eine nichttriviale Relation zwischen z₁,z₂ liefert mittels (E1) für jeden hohen t einen nichtnull Tensor q_t⊗(c₁b_{1,t}+c₂b_{2,t})∈R. Also d_{q_t}=1. Nach (E2) können zwei verschiedene hohe Klassen keinen gemeinsamen nichtnull Quotientenvektor besitzen. Alle hohen t liegen daher in einer einzigen Klasse. Deren Größe ist nach §4.1 höchstens sieben, im Widerspruch zu |T_high|≥9.

**Fall dim span(z₁,z₂)=2.** Gibt es nur eine hohe Klasse, greift wieder §4.1. Andernfalls liefert (E2) für jede hohe Klasse d_q=0 und für zwei verschiedene hohe q,q' sogar dim R∩(span(q,q')⊗Y*)=2. Für eine feste hohe Klasse sind die Hebungen von z₁,z₂ in q⊗Y* eindeutig; daher sind die Paare (b_{1,t},b_{2,t}) innerhalb dieser Klasse proportional (nach Normierung durch λ_t). Folglich sind auch die ursprünglichen β_t innerhalb dieser Klasse proportional. Begründung: Proportionalität auf der generischen inneren 2-Ebene bedeutet, dass für jedes Paar innerer Vektoren v,w die beiden zusammengefassten Auswertungen (β_t(v),β_t(w)) proportional sind, als Rang-≤1-Aussage über Polynomminoren. Sie gilt zuerst auf einer dichten offenen Menge von Paaren, dann überall. Fixiere v mit einer der beiden Auswertungen nichtnull; die Relation mit jedem w erzwingt einen einzigen konstanten Proportionalitätsfaktor. Das gilt über K, da die ursprünglichen Koeffizienten dort liegen.

Bei genau zwei hohen Klassen enthält jede höchstens drei hohe Terme: Innerhalb einer solchen Klasse sind alle β_t proportional und die α_t spannen einen Raum von Dimension höchstens drei (statisch) bzw. eins (bewegt). Durch Zusammenfassen der α-Koeffizienten in einer Basis könnte man die Klassenterme auf diese Anzahl reduzieren, falls sie größer wäre. Dies widerspräche der Minimalität (aus dem Vorgänger 31 über jedem Körper). Also höchstens sechs hohe Terme, Widerspruch.

### 4.4 Mindestens drei hohe Klassen im zweidimensionalen Quotientenfall

Für jede hohe Klasse wähle einen Vertreter und setze ξ_{q,i}=b_{i,t}/λ_t. Die beiden ξ_{q,i} sind unabhängig. Dann ist w_{q,i}=q⊗ξ_{q,i} eine Hebung von z_i. Falls q₁,q₂,q₃ unabhängig wären, lägen die vier Differenzen w_{q_k,i}−w_{q₁,i}, k=2,3, i=1,2, in R∩(span(q₁,q₂,q₃)⊗Y*). Sie sind unabhängig durch Projektion auf die q₂- und q₃-Komponente. Dies widerspricht (Fiber), das höchstens drei Dimensionen erlaubt. Somit spannen alle hohen linken Richtungen einen Raum V der Dimension zwei.

Wähle zwei unabhängige hohe q₁,q₂ und eine dritte hohe Richtung q₃=a q₁+b q₂ mit a,b≠0. R∩(V⊗Y*) hat Dimension zwei und wird von w_{q₂,i}−w_{q₁,i}, i=1,2, aufgespannt. Also gilt für i=1,2

$$q_3\otimes\xi_{q_3,i}=q_1\otimes\xi_{q_1,i}+\sum_{j=1}^2 c_{ij}(q_2\otimes\xi_{q_2,j}-q_1\otimes\xi_{q_1,j}).$$

Vergleich der q₁- und q₂-Komponenten zeigt, dass ξ_{q₃,i} in beiden zweidimensionalen Räumen H₁=span(ξ_{q₁,1},ξ_{q₁,2}) und H₂=span(ξ_{q₂,1},ξ_{q₂,2}) liegt. Da die beiden ξ_{q₃,i} unabhängig sind, gilt H₁=H₂=H₃. Das gleiche Argument für jede weitere hohe Richtung sowie die Eindeutigkeit innerhalb einer Klasse zeigen:

$$\dim\operatorname{span}_{t\in T_{high},i=1,2} b_{i,t}\le2.\tag{E3}$$

Zwei Übergänge von der generischen Scheibe zu den ursprünglichen Koeffizienten:

(a) Da alle hohen q_t im 2-Raum V liegen, hat für generisches p der Spann der a_t(p), t∈T_high, Dimension höchstens zwei. Die 3-Minoren sind Polynome in p und verschwinden daher identisch. Für drei Basisrichtungen p gilt die Schranke ebenfalls. Daraus folgt dim span(α_t:t∈T_high)≤6, denn eine α-Form ist durch ihre drei Auswertungszeilen bestimmt.

(b) (E3) gilt zunächst für die generische 2-Ebene ker p. Für jedes innere Vektorpaar v,w folgt dim span{β_t(v),β_t(w):t∈T_high}≤2: auf dem dichten offenen Bereich unabhängiger v,w mit Annihilator p im affinen Chart sind sie Linearkombinationen der Basis v₁(p),v₂(p); die Minoren verschwinden dort, also überall. Sei J(v):K^{T_high}→Y* die Matrix mit Spalten β_t(v). Falls ein J(v) Rang zwei hat, liegen wegen der Paarschranke sämtliche Bilder J(w) im selben 2-Raum H über K. Falls alle J(v) Rang höchstens eins haben, gilt die elementare Rang-eins-Raum-Klassifikation: Ein linearer Raum von Rang-≤1-Matrizen hat entweder gemeinsames eindimensionales Bild oder gemeinsamen Kern einer Linearform. Beweis: Fixiere eine nichtnull Matrix u⊗f. Jede andere Rang-eins-Matrix u'⊗f' muss wegen des Rangs ihrer Summe entweder u'∥u oder f'∥f erfüllen. Gäbe es je eine Matrix beider nichttrivialer Typen, hätte deren Summe Rang zwei. Daher gilt einer der beiden gemeinsamen Fälle für den ganzen Raum.

Im Fall gemeinsamer Kern sind die β_t aller hohen Terme proportional (J(v)=a(v)⊗f mit festem f); (a) erlaubt dann, den gesamten hohen Teil auf höchstens sechs Terme zusammenzufassen, im Widerspruch zu Minimalität und |T_high|≥9. Im gemeinsamen Bildfall sowie beim Existieren eines Rang-zwei-J(v) liegen dagegen alle ursprünglichen β_t(v) für alle v und hohen t in einem festen H⊂K⁴* mit dim H≤2. Somit haben alle hohen β_t Rang höchstens zwei. Aus (Flat48) folgt |T_high|≥17. Beschränke die rechte Eingabe auf einen zweidimensionalen äußeren Teilraum von H^⊥ (die rechten Argumente y in der Konvention b_i(y)); damit verschwinden alle hohen β_t, und es bleibt eine Zerlegung von ⟨4,3,2⟩ mit höchstens 31−17=14 Produkten. Dies widerspricht R_K(4,3,2)≥20.

Alle Fälle von b_*=1 sind ausgeschlossen. Zusammen mit §4.2 folgt

$$\boxed{b_*\ge2.}\tag{Rest2}$$

Dieses Hauptlemma ist ein eigenständiger neuer Teil. Es benutzt weder Rang-eins-Freiheit bei Länge 31 noch ein Veronese- oder Polynommodell.

## 5. Ausschluss von g=0 und g=1

### 5.1 Statische Klassen und rechter Richtungsraum

**Hergeleitet.** Ein A-invarianter Unterraum von Kcal^⊥ zerfällt nach Punktklassen q_t=q_{t'}: Wähle a∈A, dessen Werte verschiedene Klassen trennen, und projiziere durch Lagrange-Polynome im Diagonaloperator a. Bewegte Klassen tragen keinen nichtnull solchen Summanden. Tatsächlich sind dort die ursprünglichen α_t proportional (§4.1). Für die gemischten linken Formen c_i(x)=∂_i a(x)/u (Ableitung nur der Abbildungsmatrix) sind ihre Werte auf der Klasse daher konstant. Ist f∈Kcal^⊥ auf dieser Klasse getragen, f=Ŵ*φ, so gilt

$$\phi(x\otimes y)=\langle f,c_i(x)b_i(y)\rangle=0,$$

weil B⊂Kcal und c_i(x) auf der Klasse konstant ist. Somit f=0. Bei einer statischen Klasse mit konstanter linker Richtung q_C ist dagegen φ∈q_C⊗Y*, denn c_i(x) verschwindet auf der Klasse für x∈ker q_C. Dies ist die bereits im Vorgänger verwendete Klassenrechnung mit den echten Brent-Gleichungen.

Für eine Menge von höchstens drei statischen Klassen mit nichtnull Summanden sei S ihre Indexvereinigung und H_S der Spann der zugehörigen rechten Richtungen, d.h. der rechten Kontraktionen der φ in den Summanden. Dann

$$\boxed{2\dim H_S\le\operatorname{rk}(\mathrm{pr}_S B)\le\rho.}\tag{Static}
$$

Beweis der oberen Schranke: Es gibt nichtnull x, das alle diese höchstens drei linken Richtungen annihiliert. q_x B verschwindet auf S, hat aber nach SN Dimension acht. Daher dim(B+q_x B)≥8+dim pr_S B, also rk F_x≥dim pr_S B. Beweis der unteren Schranke: Für f=Ŵ*φ auf einer Klasse C⊂S und i,j=1,2 gilt aus Br3

$$\langle f,c_i(x)b_j(y)\rangle=\delta_{ij}\phi(x\otimes y).$$

Die Linearkombination der Koordinatenzeilen von b auf S mit Gewichten f_t c_i(x)_t ergibt daher die rechte Kontraktion φ(x,·) in der i-ten Kopie und null in der anderen. Beide unabhängigen Kopien von H_S liegen im Zeilenraum der Projektion von B, was die Behauptung zeigt.

Folglich ist der Spann H aller rechten Richtungen beliebig vieler statischer Summanden bei ρ=3 höchstens eindimensional und bei ρ=4,5 höchstens zweidimensional: Wären zwei bzw. drei unabhängige rechte Richtungen vorhanden, könnte man sie aus höchstens zwei bzw. drei Klassen wählen und (Static) widersprechen. Auch ein leerer statischer Teil ist eingeschlossen (H=0).

### 5.2 Fall g=0

G=D ist A-invariant. Nach §5.1 besteht R nur aus statischen Summanden; R⊂X*⊗H. Der Fall ρ≥6 ist schon unmöglich nach (RB) und (Rest2). Für ρ=3,4,5 setze v=dim H≤1,2,2 entsprechend. Auf X⊗(H^⊥⊕H^⊥) verschwinden beide Kopien von R; somit hat M dort Rang höchstens b_*. Nach (Hopf) und SN ist dieser Rang mindestens 4+2(4−v)−1=11−2v. Andererseits gilt:

- ρ=3: δ≥1 und (RB) gibt b_*≤7, während 11−2v≥9.
- ρ=4: δ≥1 gibt b_*≤4, während 11−2v≥7.
- ρ=5: b_*≤3, während 11−2v≥7.

Widerspruch in jedem Fall.

### 5.3 Fall g=1: genau eine Ausnahmefaser

G kann nicht A-invariant sein: D={f:Af⊂Kcal^⊥}, und ein A-invarianter Raum G⊂Kcal^⊥ läge bereits in D. Schreibe G=D⊕F e. Für a∈A definiere ℓ_a:D→F durch ad≡ℓ_a(d)e mod D. Kommutativität ergibt modulo G

$$\ell_b(d)[ae]=\ell_a(d)[be].$$

Es gibt a mit [ae]≠0, weil A D⊂G und G nicht invariant. Dann ist ℓ_a≠0 (sonst alle ℓ_b=0), und alle ℓ_b sind proportional zu ℓ_a. Daher ist B_*={a:ℓ_a=0} eine 3-dimensionale Hyperebene von A mit 1∈B_*. B_* stabilisiert D und G (für letzteres: b(ad)=a(bd)).

Zerlege D und G nach den Fasern gleicher B_*-Werte durch Interpolation in einem trennenden Diagonaloperator aus B_*. Weil dim G−dim D=1, hat genau eine Faser einen Dimensionszuwachs. In allen anderen Fasern stimmen die beiden Summanden überein; sie sind A-invariant, da A D⊂G und alle Multiplikationen die Träger erhalten. Dort gilt §5.1. Nenne R_S den daraus entstehenden statischen Teil und R_E den Teil der einzigen Ausnahmefaser. Die zugehörigen q_t liegen in einer affinen Geraden: ihre Werte auf den drei unabhängigen linken Richtungen aus B_* sind fest, einschließlich q_t(x₀)=1. Ihr linearer Spann V⊂X* hat Dimension höchstens zwei.

Für den Ausnahmeanteil gilt R_E⊂V⊗Y*. Um dies ohne Modellannahme zu sehen, sei x∈V^⊥ über F. Auf der Ausnahmefaser gilt a_t(x)=0. Differentiere diese Gleichung einschließlich der rationalen Argumentkoeffizienten: c_i(x)_t=−q_{∂_i x,t}. Für f=Ŵ*φ in G auf der Ausnahmefaser getragen folgt

$$\phi(x\otimes y)=\langle f,c_i(x)b_i(y)\rangle=-\langle f,q_{\partial_i x}b_i(y)\rangle=0,$$

weil q_{∂_i x} b_i(y)∈P⊂Kcal. Dies ist genau die modellfreie Ausnahmefaser-Lokalisierung; sie benutzt nur Ableitungen über F, auch in Charakteristik zwei.

Sei H der rechte Richtungsraum des statischen Teils, wie in §5.1. Auf V^⊥⊗(H^⊥⊕H^⊥) verschwinden sowohl R_S⊕R_S als auch R_E⊕R_E. (Hopf) liefert

$$b_*\ge(4-\dim V)+2(4-\dim H)-1\ge9-2\dim H.$$

Bei ρ=3 ist dim H≤1 und b_*≥7, aber (RB) gibt b_*≤5. Bei ρ=4 ist dim H≤2 und b_*≥5, aber (RB) gibt b_*≤2. Bei ρ≥5 liefert (RB) bereits b_*≤1 (oder eine negative Schranke), gegen (Rest2). Damit ist g=1 ausgeschlossen.

Zusammen:

$$\boxed{g\ge2.}\tag{Grow2}$$

## 6. Die vollständige numerische Reduktion

Aus (RB),(Rest2),(Grow2) und 3ρ+2δ≥11 folgt g=2: g≥3 gäbe b_*≤1. Ferner 3ρ+2δ≤12. Wegen k≥5 und k≤ρ+2δ bleibt nur (ρ,δ,k,s)=(3,1,5,3). Insbesondere ist h≥7+ceil((l−3)/2) und d≥h−5. Daher

$$2\le b_*=8+l-2(d+2)\le14+l-2h\le14+l-2(7+\lceil(l-3)/2\rceil).$$

Der rechte Rand ist 2 für gerades l und 3 für ungerades l. Jede Erhöhung von h oder d gegenüber den jeweiligen unteren Grenzen würde b_* um mindestens zwei reduzieren. Deshalb gelten die Mindestwerte von h und d genau. Die vollständige Rechnung (l=3,…,7) lautet:

| l | h | d | j=d+2 | b_* | j+b_* | Folgerung |
|--:|--:|--:|--:|--:|--:|---|
| 3 | 7 | 2 | 4 | 3 | 7 | (Geom) widerspricht |
| 4 | 8 | 3 | 5 | 2 | 7 | (Geom) widerspricht |
| 5 | 8 | 3 | 5 | 3 | 8 | Rest |
| 6 | 9 | 4 | 6 | 2 | 8 | Rest |
| 7 | 9 | 4 | 6 | 3 | 9 | Rest |

Keine programmgesteuerte Profilzählung nötig: Dies ist eine vollständige Handrechnung aus den angegebenen Ungleichungen. Für jedes Restprofil gilt s=3 und k=5.

## 7. Abschluss: Rückkehrspann und der nächste Matrixbüschel-Koeffizient

### 7.1 Gemeinsames Rückkehrbild muss den ganzen Quotienten erzeugen

Für y∈D_R definiere E_y:X→Z durch b(E_y x)=q_x b(y), wie im ersten Angriff §4. Setze G_i(y)=E_y x_i mod D_R, i=1,2,3. (Diese G_i sind Rückkehrabbildungen; G ohne Index bleibt der Dualraum.) Durch koordinatenweise Kommutativität gilt

$$f_iG_j=f_jG_i.\tag{Couple}$$

Der Zweikernschranke des Vorgängers zufolge ist dim A b(D_R)≥s+5=8; wegen A b(D_R)⊂B und dim B=8 gilt Gleichheit A b(D_R)=B. Weil E_y x₀=y, folgt nach Quotientieren durch D_R

$$\boxed{U_*=\sum_i G_i(D_R)=U,\qquad\dim U=5.}\tag{Span5}$$

Für die folgenden Rechnungen reicht dieser eine Schluss aus dem Rückkehrteil.

### 7.2 Blocknormalform und zwei Schur-Koeffizienten

Wähle U=U₀⊕N_U mit N_U=ker f₁, dim U₀=3, dim N_U=2. Identifiziere U₀ mittels f₁ mit I=im f₁ und ergänze I in L. Dann hat f₁ die Blockmatrix diag(Id₃,0). Für jede Linearkombination f=α f₂+β f₃ schreibe zunächst f=[A_f B_f; C_f D_f]. Der Rang von f₁+z' f ist höchstens 3 für alle z'∈F. Über F(z') ist der erste 3×3-Block Id+z' A_f invertierbar. Der Schur-Komplement-Ausdruck

$$z'D_f-(z')^2 C_f(\mathrm{Id}+z'A_f)^{-1}B_f$$

muss identisch null sein. Aus den Koeffizienten von z', (z')², (z')³ folgen ohne Division durch die Charakteristik

$$\boxed{D_f=0,\qquad C_fB_f=0,\qquad C_f A_f B_f=0.}\tag{Pencil}
$$

Die dritte Gleichung ist für den Rest l=6 der entscheidende Zusatz gegenüber der gewöhnlichen beschränkten-Rang-Normalform. Die Identität gilt für jede Linearkombination, weil ρ=3 maximaler Rang der ganzen linearen Familie ist und F unendlich ist.

Da δ=1, haben B₂,B₃ ihre Bilder in derselben nichtnull Geraden T⊂I≅U₀. Sie sind beide nichtnull und ihre beiden Linearformen auf N_U sind unabhängig: Der gemeinsame Kern der f_i auf U ist null; auf N_U hängt dies nur von B₂,B₃ ab. Deshalb hat **jede nichtnull Linearkombination** B_f Bild genau T. Aus (Pencil) folgt C_f(T)=0 und C_f A_f(T)=0.

Definiere q=l−3 und t=rank(C₂,C₃):U₀→(L/I)². Es gilt q=dim(im C₂+im C₃), q≤2t und t≤h−7 durch den Stern. Ferner ist M_U=ker \bar f₂∩ker \bar f₃=(ker C₂∩ker C₃)⊕N_U und dim M_U=5−t. Aus (Couple) folgt immer G₁(D_R)⊂M_U.

### 7.3 Rest l=5 und Rest l=7

Bei l=5 ist q=2,h=8, also t=1. Bei l=7 ist q=4,h=9, also t=2. In beiden Fällen q=2t. Weil jeder C_i Rang höchstens t hat und der Summenraum Dimension 2t, haben C₂,C₃ Rang t mit disjunkten Bildern. Der gemeinsame Kern hat Kodimension t (Definition von t), also sind beide Kerne gleich dem gemeinsamen Kern. Die Aussage gilt auch für \bar f_i auf U.

Aus (Couple) folgt \bar f₂G₃=\bar f₃G₂. Wegen disjunkter Bilder sind beide null, also G₂(D_R),G₃(D_R)⊂M_U. Zusammen mit G₁(D_R)⊂M_U ergibt sich U_*⊂M_U. Aber dim M_U=5−t<5, im Widerspruch zu (Span5). □

### 7.4 Rest l=6

Hier q=3,h=9, also t=2. Der gemeinsame Kern der C₂,C₃ auf U₀ ist eindimensional; wegen C_i(T)=0 ist er genau T. Somit M_U=T⊕N_U, dim M_U=3.

Es gibt eine Linearkombination C_f vom Rang zwei. Andernfalls wäre span(C₂,C₃) ein Raum von Rang-≤1-Matrizen. Die in §4.4 vollständig bewiesene Rang-eins-Raum-Klassifikation würde entweder gemeinsames Bild (q≤1) oder gemeinsamen Kern einer Linearform (t≤1) ergeben, gegen q=3,t=2. Also hat generisches C_f Rang zwei und Kern genau T, da es T annihiliert. Aus dem dritten Schur-Koeffizienten C_f A_f B_f=0 und im B_f=T folgt A_f(T)⊂T für generisches f. Diese Inklusion ist linear in den Koeffizienten (α,β), daher gilt sie für alle f, insbesondere A₂(T),A₃(T)⊂T.

Damit gilt für alle i=1,2,3: f_i(M_U)⊂T⊂I. Denn f₁ schickt T identisch nach T und N_U nach null; bei f₂,f₃ liegen die B_i-Bilder in T, C_i(T)=0 und A_i(T)⊂T. Ferner f₁⁻¹(T)=M_U. Aus G₁(D_R)⊂M_U und (Couple) erhält man

$$f_1G_2=f_2G_1\subseteq T,\qquad f_1G_3=f_3G_1\subseteq T.$$

Also G₂(D_R),G₃(D_R)⊂f₁⁻¹(T)=M_U. Wieder U_*⊂M_U, diesmal dim M_U=3, gegen (Span5). □

Damit sind alle drei Restprofile ausgeschlossen; die angenommene Zerlegung von Länge 31 existiert nicht. Zusammen mit der Untergrenze 31 des ersten Angriffs folgt R_K(4,4,3)≥32 über jedem Körper. Ende des Beweisentwurfs.

## 8. Prüfpflichten, mögliche nächste Stufe, Abbruch

1. **Vorgänger:** Die Beweise von SN, Zweikernbarriere (insbesondere zwei partielle Ableitungen in Char 2), Sternbudget, Dmin und DS3 sowie der Ausschluss von Länge 30 müssen gegengelesen werden. Diese Arbeit benutzt sie unverändert, nicht als bereits formalisierte Sätze. Die Untergrenze 31 wird hier nicht unabhängig nochmals vollständig bewiesen.
2. **Hauptprüfstelle:** §4.3–4.4, insbesondere Übergang von generischer 2-Ebene zu ursprünglichen β-Matrizen; Eindeutigkeit der Hebungen bei d_q=0; der Fall mit mindestens drei hohen Klassen. Die Argumentation benutzt die Minimalität nach Skalarerweiterung, abgesichert durch die Untergrenze 31 über jedem Körper. Die Klassenobergrenzen verwenden nur die nachgewiesenen kleinen Formate und elementare Substitution.
3. **Zweite Hauptprüfstelle:** §5, insbesondere (Static) für Vereinigungen von Klassen (zwei unabhängige Kopien im rechten Zeilenraum), Rang-≤1-Raum-Argument und die Ausnahmefaser über F. Die Anwendung von (Hopf) erfolgt ausschließlich auf M, dessen SN nach Körpererweiterung gilt. Kein Übergang einer Ableitung auf den algebraischen Abschluss von F.
4. **Schlussprüfung:** §7.4, vor allem C_f A_f B_f=0 (dritter Koeffizient), im B_f=T für jede nichtnull Kombination, generischer Rang zwei von C_f, lineare Fortsetzung A_f(T)⊂T. Keine Annahme der Disjunktheit der C₂,C₃-Bilder in diesem Rest.
5. **Status:** Keine unabhängige Gegenlesung, kein Lean, keine numerische Brent-Suche. Die fünf Zahlenprofile in §6 sind rein arithmetisch hergeleitet. Zwischenzeitlich wurde ein zusätzlicher kubischer Wachstumsangriff erkundet, aber für den endgültigen Beweis nicht gebraucht und daher nicht als Eingang verwendet. Die vollständige Beweisroute ist kürzer über die Matrixbüschel-Kopplung.
6. **Abbruchregel:** Abbruch mit der Untergrenze 32, weil ein neuer Rangschritt geschlossen ist und vor Angriff auf Länge 32 die Prüfkette zweckmäßiger ist. Für Länge 32 ist (RB) durch b_*≤24−3ρ−2δ−2g zu ersetzen; die alten Profile dürfen nicht weiterverwendet werden. Auch das Ausschlusslemma b_*≤1 ist nicht ungeprüft auf r=32 zu übertragen: insbesondere im Ein-Klassen-Fall kann sich die Flat48-Zählung bei größerer Klassenkapazität genau sättigen. Eine neue Buchführung ist erforderlich. Das genaue Ziel 38 bleibt weit offen.
