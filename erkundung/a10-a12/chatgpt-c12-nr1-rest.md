Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ Nr. 1 über F₂: die restlichen Y-Atome

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen. Ausschließlich Nr. 1 bearbeitet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Zwei verschiedene Nullfarben können nicht in höherem Grad auftreten. | hergeleitet / nachgerechnet | Die **beiden** rohen Fehlerkoeffizienten erzwingen Grad eins; für diesen Grad gilt der frühere Ausschluss. |
| Auch Dreier + Einzelatom und zwei Dreieratome reduzieren sich auf Grad eins. | hergeleitet / nachgerechnet | 67 binäre Unterräume je normalisierter Punkt-/Atomlage; keiner mit Koeffizientenrang ≥ 2 überlebt. |
| Der erweiterte q/H-Moment allein schließt die Dreieratome nicht aus. | nachgerechnet | Nach Ausschluss der Einrahmen-Konfiguration bleibt eine einzige Vierrahmenform bis auf die angegebenen Umbenennungen. Ein explizites lokales Sechsstellenbeispiel erfüllt den erweiterten Moment. |
| Der Vierrahmenrest fällt durch das Rangbudget der **binären** H-Kanäle. | hergeleitet / nachgerechnet | Bei sechs Stützstellen fehlt ein zweiter unabhängiger binärer Kanal, bei sieben ein dritter. Damit sind die beauftragten Reste von Nr. 1 ausgeschlossen, unter den verwendeten Rahmeneingängen. |

## 1. Eingänge und gemeinsame Normierung

**Übernommen.** \((k_H,L,u,d_\Omega,q_\Omega)=(12,23,0,1,1)\); \(J=HP_1\), \(S=HP_2=\ker\Gamma\), \(C=HP_3\), \(\dim H=4\), \(|\Omega|=15\), \(|Y|=44\). Der Einschränkungsmorphismus \(S\to S_Y\) ist wegen \(u=0\) bijektiv. Es gibt keinen linearen Annullator eines Nichtnullvektors in \(S\), auch nicht über dem Rahmenkörper: In der formalen Darstellung ist die einzige Quadrikrelation \(Q\), und der kubische Kern ist \(P_1Q\); \(Q\) hat keinen gemeinsamen linearen Faktor. Quellen: [E₁₁-Hebel, Fall \(k_H=12\)](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-f2-e11-hebel.md), [Astra §§1, 2, 6](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-e11-c12-f2.md), [Helium §§1, 5.2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-c12-reste.md).

**Übernommen.** [Y-Atome und binärer Stift, §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-restfaelle.md): Jede Paarlinie hat Defekt null, jedes Einzel- oder Dreieratom Defekt eins. Hier ist \(2\dim S_Y-|Y|=2\), also liegen genau zwei Atome vor. Auf einem Dreier haben die drei rechten Büschel modulo des Y-Punktes denselben Querwert, weil sich die beiden rohen Rechtszeilen jeweils nur um Werte in der Punktrichtung unterscheiden. Die gemeinsame binäre Nullbasis hat Dimension drei; ich nenne sie \(H_0\). Der verbleibende Generator \(T(z)\) modulo \(H_0\) ist primitiv und hebt beide transversalen Atomwerte. Sein erster Fehler hat Komponentenrang zwei (Helium §5.2). Die beiden Fehler \(u(T),w(T)\) liegen in \(S^3\); auf \(Y\) gilt \(w=b_0u\).

**Hergeleitet (Skalierung explizit).** Arbeite in der physischen Normierung von [Y-Atome §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-restfaelle.md): Für binäre Originalzeilen \((\alpha,\beta;Q_0,Q_1)\), \(A=\alpha+z\beta,\ Q=Q_0+zQ_1\), verwende \(a=A/\lambda,\ b=\beta/\lambda,\ q=\lambda Q,\ p=\lambda Q_1\). Globale rechte/äußere Basiswechsel sind zurückgezogen; die zweite innere Richtung kann man passend zu \((1,z)\) mit Determinante eins wählen. Diese Normierung lässt \(\Gamma\), damit den binären Ausgabekern \(S\), fest. Aus \(T(q)=a h\) folgt \(T(Q)=A\widehat h\) mit \(\widehat h=h/\lambda^2\). Setze \(e=T(Q_1)+\beta\widehat h\). Dann
\[
 u=A\times e,\qquad w=\beta\times e,\qquad u+zw=\alpha\times e.
\]
Diese Schreibweise präzisiert zugleich die Gewichte aus dem [Dreirahmen-Bericht §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-nr1-drei-rahmen.md): Auf \(L_0\) gilt \( (a\times b) h=N\widehat h\) mit gemeinsamer Normalen \(N\ne0\). Aus \(a_iF\perp Z_4\) und \(F/\lambda\perp Z_4\) folgt in **rohen** Größen mit demselben \(\omega=F/\lambda\)
\[
 \sum_t\omega_t Q_t(z)=0,\qquad
 \sum_t\omega_t\widehat h_t=0\quad(h\in H).
 \tag{M}
\]
Für die erste Gleichung benutzt man \(J=HP_1\): Die drei \(a_i h\) für alle \(h\) spannen die q-Auswertungen aller rechten Koordinaten. Es ist nicht erforderlich, eine gleichgewichtete p-Relation zu behaupten. \(\omega_t\ne0\) für jede Stelle des Momententrägers.

## 2. Endlicher Gradfilter aus beiden rohen Fehlern

**Hergeleitet.** Für Atom \(i\) am Punkt \(P_i\) schreibe \(G_i(z)=P_i\times T(Q_1)\), beim Dreier denselben Wert in allen drei Farben modulo \(P_i\). Die beiden \(G_i\) sind rational unabhängig, weil der erste Fehler Komponentenrang zwei hat und \(S\to S_Y\) injektiv ist. Auf Y hat ein Einzelatom der Farbe \((a_i,b_i)\ne(0,0)\) das Fehlerpaar \(((a_i+zb_i)G_i,b_iG_i)\). Ein Dreier hat diese Werte für die drei Farben \(10,01,11\). Die einzelnen binären Muster auf Y, die diese Koeffizienten tragen, gehören zu \(S_Y\) und haben eindeutige binäre Lifts in \(S\). Deshalb hat jede Ω-Stelle zwei binäre Labels \(l_i=(c_i,d_i)\): beim Einzelatom \(l_i\in\{0,(a_i,b_i)\}\), beim Dreier \(l_i\in\mathbf F_2^2\). Ihre notwendige lokale Bedingung ist
\[
 \big(c_1G_1+c_2G_2,\ d_1G_1+d_2G_2\big)
       \in\{(\alpha\times e,\beta\times e):e\in K^3\}.
 \tag{1}
\]
Die rechte Seite ist der Skalarerweiterte eines festen binären Unterraums. Also gilt dieselbe Bedingung für den ganzen **binären** Spann \(D\) der Polynomkoeffizienten von \((G_1,G_2)\).

**Hergeleitet / nachgerechnet.** Dieser \(D\) liegt in \(P_1^\perp\times P_2^\perp\cong\mathbf F_2^4\). Es genügt, gleiche und verschiedene Punkte in je einer äußeren Normalisierung zu prüfen. Innerhalb der zwei verschiedenen Einzelatomfarben verwende \(10,01\); bei Dreier + Einzelatom normiere die Einzelfarbe auf \(10\). Der Prüfer `local.py` zählt alle 67 Unterräume auf. Zu einem \(D\) sammelt er **alle** 42 Rahmen mit kompatiblen Labels aus (1). Für jede nichtnullige **binäre** Linearkombination der Atom-Lifts muss der erlaubte Träger bereits den ganzen äußeren Raum spannen: sonst wäre der tatsächliche Träger einer linearen Form unterworfen, was der Eingang über \(S\) verbietet. Auf Y wird ein Atompunkt genau dann aufgenommen, wenn die ausgewählte Kombination dort nichtnull ist. Die Ränge werden per Determinanten in \(\mathbf F_2[z]\) geprüft. Das ist nur ein notwendiger Trägerfilter; eine Auswahl von wirklichen Ω-Produkten wird nicht unterstellt.

| Atomtypen | Punkte | Größe des Koeffizientenraums \(D\) nach dem Filter |
|---|---|---|
| Einzel + Einzel, verschiedene Farben | gleich / verschieden | 6 / 8 Räume von Dimension 1; keiner höher |
| Dreier + Einzel | gleich / verschieden | 6 / 8 Räume von Dimension 1; keiner höher |
| Dreier + Dreier | gleich / verschieden | 6 / 8 Räume von Dimension 1; keiner höher |

**Hergeleitet.** Damit \((G_1,G_2)=\kappa(z)(D_1,D_2)\) mit einem gemeinsamen Polynomfaktor und festen binären \(D_i\ne0\). Die transversalen Werte des rohen Paars am Atom sind (nach Kreuz mit \(P_i\)) \((zG_i,G_i)\). Die feste binäre Abbildung von \(\mathscr D_{\rm rel}/H_0\) auf diese beiden Querpaare ist injektiv: Ihr Kern hätte auch auf den Ausnahmeatomen beide Rohwerte in der Punktrichtung und gehört zu \(H_0\). Daher folgt per binärer Linksinverser \(T(z)\bmod H_0=\kappa(z)(T_0+zT_1)\). Primitivität und ein von null verschiedener linearer Koeffizient erzwingen Grad eins. Bei zwei Einzelatomen verschiedener Farbe greift nun der bereits hergeleitete Grad-eins-Ausschluss aus [Nr. 1, Lücke §§2–3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-nr1-luecke.md), einschließlich der dortigen Abgrenzung \(L_0=L\). Der erweiterte Moment **allein** gibt diesen Gradabstieg nicht; hier werden beide rohen Fehler und die Nichtannullierbarkeit gebraucht.

## 3. Dreier: Pfadprojektion und Momententräger

**Übernommen.** Grad eins liefert die gemeinsame Rohform [gemeinsamer Lift §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-gemeinsamer-lift.md), [Atomreste §§0–2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-atomreste.md): Der rechte Raum \(X\) liegt in \(V\otimes\Lambda\), \(\dim\Lambda=5\), mit drei unabhängigen Gleichungen aus \(M\). Der generische H-Hyperraum hat Annullatorlinie \(x+zy\); \(M(x+zy)\) ist regulär. Auf Ω sind die rohen rechten Paare
\[
 Q_0=\alpha\otimes\eta+d\otimes x,\qquad
 Q_1=\beta\otimes\eta+d\otimes y,\qquad
 \sigma=(\alpha\times d,\beta\times d).
 \tag{2}
\]
Ein Einzelatom hat getrennte Parallelwerte in seinem rechten Paar. Beim Dreier sind die ersten zwei Atomeinsätze \((P,0),(0,P)\) mit demselben Paar \((L,M')\) bis auf einen reinen Punktwert \(R\); der dritte hat Farbe \((P,P)\). Das \(R\) darf **erst modulo** des reinen Punktspanns weggelassen werden, nicht im Rohverfahren.

**Hergeleitet.** Bei Dreier + Einzel bleiben 20 gute Paare; bei zwei Dreiern 19. Ihr rechter Spann hat Dimension mindestens 11: Eine Einbettung in Dimension 10 gestattet nach [Fable, Lemma S](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/fable-beweisarchitektur.md) höchstens \(59-30-R_{\mathbf F_2}(\langle3,2,2\rangle)=18\) Paare. Das liefert den projektiven Filter \(3h-4\), \(h=\dim\operatorname{im}M\). \(h=1\) ist unmöglich: Sein einziger Matrixgenerator müsste regulär sein, und dann wäre das Bild von \(X\) modulo \(\ker M\) null; eine der fünf unabhängigen Abbildungen würde gar nicht gebraucht.

Die beiden Atomnormalen sind unabhängig. Damit liefern die Atome 3 bzw. 4 unabhängige binäre Signaturen; genau das ist der Pfadrang 23 minus die 20 bzw. 19 guten Paarpfade. Die Signaturen sind aus den Kreuzanteilen der ersten beiden Pfadkanäle ablesbar. Deshalb sind für jeden Ω-Typ alle drei Pfadwerte modulo des guten Pfadspanns bereits durch die Atomsignaturen bestimmt. In der Aufzählung wird dieser Spann durch den gesamten projizierten reinen Punktspann vergrößert; auch die vierte Koordinate wird großzügig modulo aller möglichen inaktiven Werte geprüft. Jeder tatsächliche Code passiert damit den notwendigen Test. Der Zielrang im erweiterten Join ist \(9h-9-\dim(\mathrm{freeRows})+r\), mit \(r=3,4\): Die volle projizierte Ausgabe hat Dimension \(3(3h-3)\); dazu kommen die \(r\) unabhängigen Signaturkoordinaten.

**Nachgerechnet.** `projection.cpp` (Orbitgeneratoren aus dem bisherigen `trio.cpp`) prüft beide Atomformen. Von 2 753 712 bzw. 1 705 800 projizierten Atomtests bleiben 288 bzw. 108 Seeds. Sämtliche haben \(h=2\) und \(M=\langle160,1\rangle\) in der Repo-Bitkodierung. Die alten Zusammenfassungszeilen ohne „FOUR“ zählen nur Projektionsdaten, keine tatsächlichen Brent-Verfahren.

**Hergeleitet.** Für dieses \(M\) sind an jedem \(L_0\ne L\) inaktive Labels in \(\ker M\). Für die sechs geordneten Rahmen \(\sigma\) liegen die lokalen Räume \(G_\sigma\) der inaktiven Labels und Differenzen von Hebungen desselben projizierten Paars dort **direkt**. Hier gilt die alte Begründung aus [Helium A1b](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-gegenlesung-c12-lift-atome.md) weiterhin: Nur gute Paare werden für \(G_\sigma\) verwendet. Reinheit eines einzelnen Punktwerts folgt aus der einen Relation der sieben \(PP^\top\) und dem Verbot von sechs Paaren in einer rechten Dreierdimension. Punktweise Farbdirektheit folgt aus Produktunabhängigkeit (ein gemeinsamer Labelwert zweier Farben gäbe denselben reinen vierten Wert aus zwei disjunkten Paaren). Die sechs Rahmen werden durch die Farbpaarungen des \(K_{3,3}\) verbunden. Auch bei abhängigen \(\bar x,\bar y\) ist \(d\) für ein projiziertes Rohpaar eindeutig: Sind beide nichtnull, müsste eine Differenz \(\Delta d\) parallel zu beiden Rahmenrichtungen sein; ist einer null, erzwingt die entsprechende rechte Gleichung zuerst \(\Delta\bar\eta=0\), dann \(\Delta d=0\). Ein Rahmen, dessen alle aktiven Gewichtsaggregate null sind, liefert bei Auftreten daher eine unabhängige G-Dimension.

Auf der Ausnahmegeraden \(L=\langle2,4\rangle\) ist nach Rechnung kein aktiver projizierter Kandidat erlaubt. Die inaktiven Labels liegen in dem Viererraum aus \(\ker M\) und der einen vorkommenden projizierten Rang-eins-Richtung. Vier verschiedene Rahmen erzwingen dort vier direkte 1D-Räume, also genau ein binäres Produkt je Rahmen. Aus dem skalaren Teil von (M) für alle \(H\) liegt die gewichtete Labelsumme in \(\langle x+zy\rangle\), welche den Viererraum wegen der Regularität von \(M(x+zy)\) trivial schneidet. Direktheit schließt diese Lage aus.

**Hergeleitet / nachgerechnet.** Außerhalb \(L\) gruppiert der Prüfer die **Kandidatenpaare**, nicht bloß die Rahmen. Die projizierten Spalten aus (M) bestehen aus \(\bar Q(z)\) und der Auswertung von \(\bar\eta\) an einer Form, die \(\bar x+z\bar y\) annulliert. Für einen aktiven Aggregatträger sind sämtliche ausgewählten Gewichtsaggregate nichtnull; exakt dies wird mit Ranggleichheit nach Entfernen jeder Spalte geprüft (ein unendlicher Körper erlaubt, alle einzelnen Nichtnullbedingungen gleichzeitig zu erfüllen). Erlaubt sind höchstens sieben Ω-Stellen auf \(L_0\) und mindestens vier verschiedene Rahmen auf dem Momententräger. Ein fehlender Rahmen benötigt dort mindestens einen Slot ohne neuen projizierten Rang (entweder inaktiv oder mindestens zwei gleiche projizierte Paare mit ausgelöschtem Aggregat). Der Prüfer wendet diese notwendige Kapazität zusammen mit dem projizierten Ausgabetest an.

**Hergeleitet: Einrahmenfall.** Hat nur ein Rahmen \(\sigma\) nichtnullige projizierte Aggregate, haben die anderen mindestens drei Rahmen direkte Räume \(G_{\sigma'}\) in \(\ker M\). Es können nicht vier andere sein. Also sind es genau drei, und ihre drei Geraden spannen den Kern. Für jeden anderen Rahmen ist die gewichtete Labelsumme \(g_{\sigma'}\in G_{\sigma'}\) und dessen rohe q-Summe \(A_{\sigma'}\otimes g_{\sigma'}\). In \(\sigma\) schreibt sich die rohe Summe nach (2) als \(A_\sigma\otimes\sum\omega\eta +(\sum\omega d)\otimes(x+zy)\). Weil ihre Projektion null ist und \(\bar x+z\bar y\ne0\), ist \(\sum\omega d\) parallel zu \(A_\sigma\); die Summe ist folglich \(A_\sigma\otimes g_\sigma\) mit \(g_\sigma\in \ker M_K\). Zerlege \(g_\sigma\) in die drei Kernrichtungen. Da \(A_\sigma\) und jedes \(A_{\sigma'}\) projektiv verschieden sind, erzwingt der rohe q-Moment \(g_{\sigma'}=0\) für alle drei. Aber \(\sigma\) benötigt mindestens zwei aktive Stellen (keine projizierte Momentenspalte ist null); von den drei anderen Rahmen kommt somit mindestens einer **einzeln** vor, mit einer inaktiven binären Zeile ungleich null. Ihr \(g_{\sigma'}\ne0\) ist der Widerspruch. Bei lauter verschwindenden Aggregaten würden bereits vier direkte G-Dimensionen in einem Dreierraum verlangt.

**Nachgerechnet.** Übrig: 144 Linienlisten bei Dreier + Einzelatom und 108 bei zwei Dreiern. Jede hat genau vier aktive Kandidaten auf vier Rahmen, genau eine projizierte Abhängigkeit mit vier Nichtnullgewichten und projizierten Stiftrang eins, \((M(x),M(y))\in\{(0,161),(161,0),(161,161)\}\). Neun verschiedene Rahmen-/Labelmuster. `bit.py` verifiziert, dass sie aus **einer** Form durch GL der Ebene \(L\) (mit Achse 1 fest) und durch die inneren Operationen Tausch bzw. \((\alpha,\beta)\mapsto(\alpha+\beta,\beta)\) hervorgehen. Die Gleichungen (M) sind invariant unter solchen gemeinsamen Basiswechseln: Der q-Moment wird am entsprechend umparametrisierten generischen Argument ausgewertet, sein nichtnulliger gemeinsamer Normierungsfaktor kann in das Gewicht aufgenommen werden. Auf der Standardgeraden \(\{1,2,3\}\) mit \(M(x)=0,M(y)=161\) lauten \((\alpha,\beta,d,\bar\eta)\):
\[
 (1,2,2,1),\quad (2,1,1,2),\quad (1,3,2,1),\quad (2,3,1,2).
\]
Jeder dieser vier Typen muss tatsächlich auf dem Träger vorkommen; Inaktive können an jedem der sechs geordneten Rahmen hinzukommen.

## 4. Abschluss: das Rangbudget der binären H-Kanäle

**Hergeleitet.** Erweitere die Projektion um **ein binäres Labelbit** aus \(\ker M\). Es kann \(x\) von null trennen und \(y\) auf seiner vorgegebenen Bildrichtung lassen: \(x,y\) sind im vollen Labelraum unabhängig und \(M(x)=0,\ M(y)=161\). In der erweiterten Kodierung also \(x=4,y=3\). Für jede der vier aktiven Rollen ist das neue Bit des Labels frei \(0\) oder \(1\), ebenso bei inaktiven Rollen (projiziertes Basislabel null). Behalte bei jedem Ω-Eintrag sein Gewicht; weder gleich projizierte Orte noch Orte mit verschwindendem projiziertem Label werden identifiziert. Der q-Moment und der Labelmoment ergeben in dieser Projektion
\[
 \sum\omega (A\otimes\eta+d\otimes(x+zy))=0,\qquad
 \sum\omega\eta\in K(x+zy).
 \tag{3}
\]
Die zweite Gleichung folgt aus allen H-Kanälen, nicht aus nur einem frei gewählten Skalar. Sie wird durch die drei binären-polynomiellen Kreuzkoordinaten mit \(x+zy\) getestet.

**Hergeleitet.** Auf dem Momententräger \(I\) mit \(s=|I|\) hat die Matrix der **vier** rohen H-Kanäle Rang genau \(s-3\). Denn \(\dim (Z_4|_\Omega)^\perp=15-12=3\). Auf \(I\subset L_0\) hat \(Z_4\) die gemeinsame Normale als Faktor, daher ist die Nullität auf \(I\) genau diejenige der Matrix der H-Kanäle. Mindestens drei unabhängige Relationsvektoren liegen dort vor: \(\omega\) und die beiden unabhängigen Koordinaten von \(A\) mal \(\omega\); \((1,A)\) hat Rang drei auf den vier Standardrahmen (zwei Paardifferenzen sind nichtnullig in verschiedenen Koordinaten). Weil die Moving-Ergänzung höchstens eine Dimension liefert, müssen die **binären** H-Kanäle Rang mindestens \(s-4\) erreichen. Ein bekannter solcher Kanal ist das XOR der beiden projizierten Labelbits: Es ist 1 an den vier aktiven Rollen und 0 an den Inaktiven. Dieser Vektor \(\psi\) annihiliert sowohl \(x\) als auch \(y\) und liegt in \(H_0\).

**Hergeleitet.** Einen zusätzlichen binären H-Kanal auf \(I\) kann man notwendig als beliebige Bitmaske \(b\in\mathbf F_2^s\) zulassen. Je solcher Maske muss das **gleiche** Gewichtssystem zusätzlich
\[
 \sum\omega_i b_i=0,\qquad \sum\omega_i A_i(z)b_i=0
 \tag{4}
\]
erfüllen. Diese Bedingung ist linear in \(b\), daher genügt es, Masken modulo \(\langle\psi\rangle\) zu testen. Für \(s=6\) braucht man mindestens eine unabhängige Maske neben \(\psi\), für \(s=7\) mindestens zwei. Dazu zählt der Prüfer Multimengen von vier aktiven Rollen (jede mit beiden Bits) und sechs inaktiven Rahmen (ebenfalls beide Bits) auf. Er fordert sowohl Nichtnullgewichte jeder einzelnen Stelle als auch Nichtnullaggregate je aktiver Rolle. Ein linearer Funktionaltest ist nicht identisch null auf dem Gewichtskern genau dann, wenn seine Zeile den Rang erhöht. Über dem unendlichen \(K\) können alle so geprüften Nichtnullforderungen gleichzeitig erfüllt werden. Die Matrixränge in `h3.cpp` werden bruchfrei über \(\mathbf F_2[z]\) geprüft, mit ggT-Kürzung; kein Spezialwert für \(z\).

**Nachgerechnet.**

| Stützstellen \(s\) | Multimengen mit allen vier Rollen | bestehen (3) | mindestens eine weitere binäre Maske | erforderliche Zahl weiterer Masken erreicht |
|---:|---:|---:|---:|---:|
| 4 | 16 | 0 | – | 0 |
| 5 | 288 | 0 | – | 0 |
| 6 | 2744 | 60 | 0 | 0 |
| 7 | 18392 | 1112 | 632 | 0 |

**Nachgerechnet (Negativkontrolle zum bloßen Moment).** Für sechs Stellen nehme die vier Standardrollen mit Zusatzbit null plus die inaktiven Rahmen \((1,2),(1,3)\), beide mit Zusatzbit eins. Die Gewichte \((z,z,z+z^2,z+z^2,1,1+z)\) erfüllen (3), alle ungleich null. Gerade solche Zeugen erklären, warum die bloße Ergänzung um ein Labelbit oder eine zusätzliche Skalarzeile den Rest nicht schließt. Erst das Bedarfskriterium \(s-4\) und die gleichgewichteten Bedingungen (4) entscheiden ihn.

**Hergeleitet.** Damit fallen beide Dreieratomtypen im Grad-eins-Rest, und der Gradfilter aus §2 deckt ihre höheren Grade ab. Für die verschiedenen Nullfarben ist kein höherer Grad möglich. Die Aussagen über Nr. 1 verwenden die ausdrücklich übernommenen Rahmen- und Y-Eingänge; ein Schluss über Nr. 2, Nr. 7 oder den Gesamtrang von \(\langle3,2,12\rangle\) wird nicht gezogen.

## Reproduktion

ZIP entpacken und `./run.sh` (C++17, Python 3.10+) ausführen. Es reproduziert die vier Ausgabedateien, prüft die neun Symmetrieformen und den Sechsstellenzeugen. `projection.out` enthält alle Vierrahmenlisten, sodass die Normalisierung nicht aus bloßen Trefferzahlen erschlossen wird. `h3.out` ist der letzte Ausschlusstest. Die Beweise zu den Gewichten verwenden ausschließlich die Momente aus \(Z_4\), keine nicht belegte gemeinsame p-Relation.

