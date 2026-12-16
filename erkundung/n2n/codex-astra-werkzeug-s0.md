Außerhalb der Stufen, ungeprüft, kein Status.

# Astra · Produktdimension auf bewegten Rechtecken

- **Hergeleitet.** Auf jedem über $k(z)$ definierten Rechteck der Größe $p\times b$ mit $p,b\ge3$ hat die tatsächliche Produktauswertung Rang mindestens $p+b$. Der Beweis nutzt die gemischte Brent-Identität auf einem bewegten $3\times3$-Rechteck.
- **Hergeleitet, relativ zur Restliste.** Bei ⟨5,2,5⟩ bleiben von 24 bzw. 27 Zuständen drei übrig. Es sind 71 mit $\gamma=0$, 75 und der Zweig $\kappa=2$ von 82. Die Zählung schließt die beiden schon durch ZF erfassten Zustände ein.
- **Hergeleitet, relativ zu den Paketresten.** Bei ⟨4,2,6⟩ fällt $(5,8,12,0,1)$ mit $\Delta=1,\gamma=0$. Auch in drei weiteren Zuständen bei $m=6,7$ entfällt der Zweig mit vollem vierdimensionalem Faserbild.
- **Hergeleitet / offen.** Ein lokales Blockmodell hat $\gamma=1$, $\dim S=2$, $e=2$ und beide Paarungsformeln (F5). Die Gewichte stammen darin nicht von einem konstanten $W$. Ob die Eins für echte Zerlegungen gilt, bleibt offen.

## 1. Lesestand und Rahmen

**Übernommen (Git).** Erster Commit der ersten Elternlinie von `main` mit [Auftrag](auftrag-codex-astra-werkzeug-s0.md) und Basis des Zweigs ist `08631300b398db2e0e43f29212df17ef5e8788bf` (Merge #1363, Anlage im Seitenzweig mit `12d3c3aa`). Regeln aus `CLAUDE.md` nach Auftrag. Vor Beginn Durchsicht von `versuche/`, insbesondere aller neun Dateien `V-R4M*`. Die scharfe Zählung am einzelnen Anker und die Modelle in `V-R4M-m6-m7-rest.md` motivieren die Benutzung der tatsächlichen Produktzeilen.

**Übernommen** aus [Familie](chatgpt-familie-4m-einheitlich.md) §§1, 3 und [525-Werkzeuge](chatgpt-525-werkzeuge.md) §§1–3. Erweiterung der Konstanten zum algebraischen Abschluss $k$, dann $F=k(z)$. Für $X=F^n,Y=F^m$ sind $a_i=A_i+zC_i$, $b_i=B_i+zJ_i$ und $M(x,y)=a(x)b(y)$ mit koordinatenweisem Produkt. SN bedeutet $M(x,y)\ne0$ für $x,y\ne0$, auch über Erweiterungen. Von B4 verwenden wir

$$W(ab)=0,\qquad W(Cb)=I,\qquad W(aJ)=-I,\qquad W(CJ)=0.$$

**Übernommen** (ebenda). $R_z=\langle a_i\otimes b_i\rangle$ hat Dimension $m+l$, $R^c$ ist sein größter konstanter Unterraum, $R^+$ seine kleinste konstante Hülle, $e=\dim R^+-\dim R_z$. An einem generischen Anker $v$ schreiben wir $u=a(v),\ q_x=a(x)/u,\ A=q_X,\ B=b(Y),\ P=AB$. Der Stern $f_x$ schickt $y$ auf $q_x b(y)\bmod B$. $\rho$ ist sein generischer Rang, $s$ die Dimension des gemeinsamen Kerns. $R_{v,x}$ bezeichnet hier den Kern der gemeinsamen Auswertung an $v,x$ auf $R_z$. Er hat generisch Dimension $l-\rho$. Im Folgenden bezieht sich eine Markierung jeweils auf den ganzen zugehörigen Absatz einschließlich Formeln.

## 2. Ansatz I · Rang auf rational bewegten Rechtecken

### 2.1 Die Ableitung auf dem Produktkern

**Hergeleitet (Lemma).** Seien $U\subseteq X,V\subseteq Y$ beliebige $F$-Unterräume mit Basismatrizen $E,G$ und Dimensionen $p,b$. Setze $a'=aE$, $b'=bG$, $N=a'b'$ als lineare Abbildung auf $F^p\otimes F^b$. Der Punkt bezeichnet die formale Ableitung in $z$. Dann ist

$$\ker N\longrightarrow F^r/\operatorname{im} N,\quad
\xi\longmapsto [(\dot a' b')(\xi)]$$

injektiv, wobei $r$ die Verfahrenslänge ist. Außerdem gibt es unter den nichtverschwindenden Produktzeilen von $N$ mindestens $pb$ verschiedene projektive Punkte.

**Hergeleitet (Beweis).** Auf dem ganzen Rechteck gilt $W(\dot a'b')=E\otimes G$, denn der Term mit $a\dot E$ verschwindet unter $W$. Auch $W N=0$. Dies gibt die Injektivität. Wähle eine Basis von $\ker N$. Die Matrix aus den Spalten von $N$ und den Bildern dieser Basis unter $\dot a'b'$ hat Rang $pb$. Verschwindet eine Produktzeile identisch, verschwindet auch die Zusatzzeile. Sind zwei Produkte proportional, so sind die Faktoren jeweils proportional über $F$. Beim Ableiten des linken Proportionalitätsfaktors entsteht nur ein Vielfaches der Produktzeile, das auf $\ker N$ verschwindet. Die erweiterten Zeilen bleiben also mit demselben Faktor proportional. Das gibt die Punktzahl. Kein Argument differenziert die Eingabe $\xi$.

### 2.2 Die Schranke

**Hergeleitet (Rechtecklemma).** In §2.1 gilt

$$\operatorname{rk} N\ge p+b-1+\mathbf{1}_{\min(p,b)\ge3}\qquad(p,b\ge1).$$

**Hergeleitet (Reduktion).** Solange eine Seite Dimension größer als eins hat, kann man sie so um eins verkleinern, dass mindestens eine Produktdimension wegfällt. Wähle eine nichtverschwindende Produktzeile und gehe auf den Kern ihres entsprechenden Faktors. SN bleibt erhalten. Reduktion bis $1\times1$ gibt $p+b-1$. Für die Verbesserung reicht damit der Fall $3\times3$.

**Hergeleitet (Lage der Punkte).** Angenommen, der Rang sei dort fünf. In jeder aus den Produktzeilen gewählten Basis müssen je drei linke und je drei rechte Faktoren unabhängig sein. Sonst annulliert ein Nichtnullvektor drei auf einer Seite und ein weiterer die übrigen zwei auf der anderen, gegen SN. Zwei verschiedene Produktpunkte lassen sich zu einer Basis ergänzen, also sind sie auf beiden Seiten verschieden. Drei verschiedene Produkte sind unabhängig, weil die Summe zweier mit beidseits unabhängigen Faktoren und nichtverschwindenden Koeffizienten Rang zwei hat. Also sind schon unter allen Punkten je drei Faktoren einer Seite unabhängig. Auch je vier oder fünf Produkte sind unabhängig. Bei einer kürzesten Relation der Länge $j=4,5$ hätte das Produkt der beiden Faktormatrizen mit der invertierbaren Diagonale der Koeffizienten dazwischen Rang mindestens $3+3-j>0$ (der Kern des linken Faktors hat Dimension $j-3$).

**Hergeleitet (sieben Punkte).** Wähle sieben der mindestens neun Punkte. Ihr zweidimensionaler Relationsraum hat an je zwei Stellen unabhängige Koordinatenfunktionale, sonst gäbe es eine Relation auf höchstens fünf Stellen. Über dem unendlichen $F$ hat er eine Basis $(\lambda_i),(\lambda_i t_i)$ mit allen $\lambda_i\ne0$ und paarweise verschiedenen $t_i$. Seien $L,B'\subset F^7$ die dreidimensionalen Spaltenräume der beiden Listen von Faktoren, $T=\operatorname{diag}(t_i)$. Es gilt

$$ L+TL\subseteq (\operatorname{diag}(\lambda_i) B')^\perp,\qquad \dim(L+TL)\le4.$$

**Hergeleitet.** In $L$ hat $L_1=\{f\in L:Tf\in L\}$ Kodimension höchstens eins. Das Urbild von $L_1$ unter $T:L_1\to L$ enthält daher ein $f\ne0$. So liegen $f,Tf,T^2f$ in $L$. Jedes solche $f$ hat mindestens fünf von null verschiedene Koordinaten wegen der Unabhängigkeit je dreier linker Faktoren. Die drei Spalten sind durch Polynominterpolation unabhängig und bilden eine Basis. Keine Zeile ist null, also sind alle $f_i\ne0$. Dasselbe Argument gilt rechts durch Vertauschung, mit denselben $t_i$, denn auch $B'+TB'\subseteq(\operatorname{diag}(\lambda_i)L)^\perp$. Nach Basiswechseln über $F$ liegen die sieben Produktpunkte somit auf

$$ (1,t,t^2)\otimes(1,t,t^2).$$

**Hergeleitet (Widerspruch).** Wegen der Unabhängigkeit je fünf und der Form ihrer Einträge spannen die sieben den fünfdimensionalen Raum der $3\times3$-Matrizen mit konstanten Gegendiagonalen. Alle übrigen Produkte gehören dazu. Jedes nichtverschwindende Rang-eins-Element ist symmetrisch, also proportional zu $d\otimes d$, mit $d_0d_2=d_1^2$. Für die neuen rationalen Basen betrachte

$$\xi=e_0\otimes e_2-2e_1\otimes e_1+e_2\otimes e_0.$$

**Hergeleitet.** Dies ist ein Nichtnullvektor in $\ker N$. Auch $\dot a'b'$ verschwindet darauf. Schreibe zeilenweise $b'_i=\nu_i a'_i$ und setze $d=a'_i$. Die Auswertung ist $\nu_i(\dot d_0d_2-2\dot d_1 d_1+\dot d_2d_0)=0$ durch Ableiten der Gleichung für $d$. In Charakteristik zwei bleiben beide äußeren Terme in $\xi$ erhalten, die Ableitung des Quadrats ist null. Nullzeilen tragen wieder nichts bei. Dies widerspricht §2.1. Alle Basen wurden über $F$ gebildet, auch bei inseparablen Parametrisierungen. Damit ist das Lemma hergeleitet.

**Hergeleitet (Geltungsbereich).** Insbesondere darf man links oder rechts nach einem über $F$ gegebenen Unterraum der Dualseite projizieren und die im Projektionskern enthaltenen Dimensionen von $\dim R_z$ abziehen. Im Beweis wird auf dem Annullator die ursprüngliche Auswertung mit demselben $W$ benutzt. Die Schranke gilt auch für größere Räume durch Inklusion. Die Rangzählung braucht weder $D$ noch Konstanz von $R_z$.

## 3. Anwendung auf ⟨5,2,5⟩

**Übernommen.** IDs, $c$ und Charakteristiken aus [Gegenlesung TV](opus-gegenlesung-525-rest-tv.md) §5, Aufspaltung nach $\kappa$ aus [Werkzeuge allgemein](opus-werkzeuge-n2m-allgemein.md) §2 und [V](chatgpt-525-rest-v.md) §3.1. $\kappa$ misst den maximalen Rang der Auswertung von $R_{v,x}$ an einer weiteren Richtung. Das ist dual zur Projektion der Sterne modulo dem ersten Sternbild. Die Herleitungen unten benutzen bei $l-\rho=1$ ausdrücklich keine Identifikation von $\kappa$ mit der Dimension des rechten Trägers.

**Hergeleitet (10, 21, 63).** Bei 10 ist $\dim R_z=9<10$. Für 21 und 63 gilt nach [T](chatgpt-525-rest-t.md) §2.2 (SL5) mit $c=2$ auf einem linken Dreiraum $A_0^X$ und einem rechten Dreiraum $U_C$ die Inklusion $q_{A_0^X} b(U_C)\subseteq B$. Die Räume sind rational. Die generischen Kernlinien erhält man durch Minoren, ihren Spann durch endlich viele generische Wahlen über dem unendlichen $F$, den gemeinsamen Annullator durch lineares Lösen. Der Rang ist damit höchstens fünf gegen sechs nach §2.2. Die Diagonalnormierung mit $u$ ändert den Rang nicht. Insbesondere braucht 21 keine Ableitung auf einer inseparablen Körpererweiterung.

### 3.1 Gemeinsamer rechter Faktor

**Hergeleitet (Lemma).** Sei für ein generisches Paar $d=l-\rho\ge2$ und $\kappa=1$. Dann gibt es über $F$ eine Gerade $F\beta\subset Y^*$ mit

$$\dim\{p\in X^*:p\otimes\beta\in R_z\}\ge d+2.$$

**Hergeleitet (Beweis).** Die Auswertungen $R_{v,x}\to Y^*$ bilden einen linearen Raum von Abbildungen vom Rang höchstens eins. Sie haben eine gemeinsame Bildgerade oder einen gemeinsamen Funktionalfaktor. Denn gegenüber einer festen Nichtnullabbildung muss jede weitere eine der beiden Faktorrichtungen teilen, sonst hat die Summe Rang zwei. Beide Arten mit jeweils anderer zweiter Richtung können auch untereinander nicht gleichzeitig auftreten, wieder wegen der Summe. Ein gemeinsamer Funktionalfaktor würde einen gemeinsamen Kern der Dimension $d-1>0$ geben, während alle Auswertungen zusammen injektiv sind. Also ist $R_{v,x}\subseteq X^*\otimes F\beta_{v,x}$.

**Hergeleitet.** Für ein generisches Tripel hat $R_{v,x,y}$ Dimension $d-1>0$. Es liegt auch in $R_{x,y}$, sodass die beiden rechten Geraden übereinstimmen. Zweimaliges Anwenden auf vier unabhängige generische Parameterwahlen identifiziert die Geraden von zwei unabhängig gewählten Paaren. Ihre normierten Koordinaten sind rationale Funktionen der Paarparameter und daher in $F$. Hier ist keine Konstanz bezüglich $z$ gemeint. Der linke Raum über $\beta$ hat an einem generischen Paar einen Auswertungskern der Dimension $d$, also selbst Dimension $d+2$, da zwei generische Auswertungen auf einem Raum der Dimension mindestens zwei unabhängig sind.

**Hergeleitet (52, 78, 80–82 bei $\kappa=1$).** Einschränkung rechts auf $\ker\beta$ ergibt auf $5\times4$ Rang höchstens $5+l-(l-\rho+2)=3+\rho\le8$ gegen neun. Dies erfasst auch den Fall $d=2$ von 78 und alle zehn Zustände der Klasse (b). Für 82 bleibt $\kappa=2$ offen.

### 3.2 Kleine Blöcke bei 71

**Übernommen** aus [525-Werkzeuge](chatgpt-525-werkzeuge.md) §§2, 3.3, 5 (BLOCK5) und [V](chatgpt-525-rest-v.md) §2.2 (CONE). Bei 71 hat $R_z$ Dimension zehn. Der Raum $T=AD^\vee\subset H^\vee\simeq R_z$ hat Kodimension $2-\gamma$ und zerfällt in auf Blöcken $I$ getragene Summanden. Auf jedem Block spannen die linken Zeilen höchstens $1+\gamma\le3$ Dimensionen. Für $h\in T_I$ hat das zugehörige Funktional die beiden Darstellungen

$$\phi=\sum_{i\in I} h_i(C_i/u_i)\otimes b_i
       =-\sum_{i\in I} h_i(a_i/u_i)\otimes J_i,
\qquad \sum_{i\in I}h_i(a_i/u_i)\otimes b_i=0.\tag{F5}$$

**Hergeleitet.** Auf jeder Seite sind je drei verschiedene Produktpunkte in ihren Faktoren unabhängig. Tatsächlich würden zwei verschiedene Produkte mit gleichem linken Punkt nach dessen Abzug auf $4\times5$ Rang höchstens acht lassen, gegen neun. Dasselbe gilt rechts. Daher sind je drei Produkte unabhängig. Bei Abhängigkeit ihrer linken Faktoren blieben auf $3\times5$ höchstens sieben Dimensionen gegen acht, rechts ebenso. Folglich sind beliebige Gruppen von höchstens fünf verschiedenen Produkten unabhängig wie in §2.2 durch die Rangungleichung.

**Hergeleitet.** Annullieren des linken Blockträgers (gegebenenfalls auf Dimension drei ergänzt) lässt auf $2\times5$ mindestens sechs Dimensionen. Der Block hat also Produktrang höchstens vier. Die verschiedenen Produktpunkte auf ihm sind damit unabhängig. In der letzten Gleichung (F5) verschwindet die Summe auf jedem Produktpunkt einzeln.

**Hergeleitet.** Auf einer solchen Gruppe sind $a_i/u_i$ identisch und $\sum h_i b_i=0$. Bei projektiv bewegtem linken Pencil sind alle linken Pencils der Gruppe konstante Vielfache voneinander. Zwei unabhängige Koeffizienten lassen sich auf $1,z$ abbilden, ein rationaler Skalar, der beide wieder linear-polynomial macht, ist konstant. Damit verschwindet der erste Beitrag zu $\phi$ auf dieser Gruppe. Bei statischem linken Pencil ist er ein Vielfaches des Produktpunkts. Rechts gilt analog für die zweite Darstellung, dass die Gruppe bei bewegtem rechten Pencil wegen $\sum h_i J_i=0$ verschwindet und sonst ein Vielfaches des Produkts liefert. Unabhängigkeit der Produktpunkte identifiziert die beiden Darstellungen gruppenweise. Nur beidseits statische Gruppen bleiben. Deren Produkte liegen in $R^c$.

**Hergeleitet.** Also liegt der ganze Funktionalraum von $T$ in $R^c$. Ergänzung um höchstens $2-\gamma$ Originalzeilen vom Grad höchstens zwei gibt $\dim R^+\le10+2(2-\gamma)$. CONE verlangt mindestens 13. Somit fallen $\gamma=1,2$.

**Offen.** Für $\gamma=0$ lässt dieselbe Rechnung 14 zu. Bei 75 wird der Wert 13 nach V §2.3 genau erreicht. Das sind zusammen mit 82 bei $\kappa=2$ die Grenzen dieser Anwendung.

## 4. Anwendung auf ⟨4,2,6⟩ und ⟨4,2,7⟩

**Übernommen.** Ausgangsgruppen K0 und S1 aus [Vorsortierung](opus-vorsortierung-4m-m6-m7.md) §4.4. Als Zwischenfilter benutze ich [Gegenlesung](opus-gegenlesung-4m-m6-m7.md) §§4, 7 einschließlich der dort in den Tabellen genannten Eingänge. Keine pauschale Eins für $e$ wird verwendet. Die Zweige mit $t=2$, $l-\rho=3$ in [Antigravity](antigravity-rest-4m-m6-m7.md) §§3.3, 4.1, 6 haben bei den unten genannten vier Zuständen entweder $X^*\otimes K_1\subset R_z$ mit einer konstanten Geraden $K_1$ oder den konstanten Block $P_T=\langle p\otimes Tp\rangle\subset R_z$ mit $T$ vom Rang vier.

**Hergeleitet.** Im zweiten Fall hat $P_T$ Dimension zehn durch die vier Diagonalprodukte und die sechs gemischten Summen aus Auswertung an Summen zweier Basisformen. Rechts auf dem Annullator von $\operatorname{im} T$ bleibt bei $m=6$ Rang höchstens $14-10=4$ auf $4\times2$ gegen fünf schon nach SN. Bei $m=7$ bleibt Rang höchstens $16-10=6$ auf $4\times3$ gegen sieben nach §2.2. Das betrifft jeweils nur den Zweig mit diesem Block.

### 4.1 Ansatz II · Kommutationen nach Abzug einer Geraden

**Hergeleitet (Variante der Kommutationsrechnung).** Bei $n=4,m=6,l=8,s\ge1$ und $X^*\otimes F\beta\subset R_z$ gilt $h\ge13$.

**Übernommen.** Die Eingänge sind [PQS](chatgpt-525-rest-t.md) §2.1 (polare Rechnung auf einem rationalen Rückkehrraum) und [A9-1](chatgpt-4m-paket-a9-1.md) §4.2 (CDIM, symmetrische Multiplikation, BEXT und Klein-Quadrik). Hier wird die Rechnung für eine einzige Rückkehrrichtung auf einem Teilraum ausgeführt.

**Hergeleitet (Beweis).** Normiere wieder an $v$. Schreibe $p(x,y)=q_x b(y)$. Das Produktbild auf $H=\ker\beta$ hat Dimension $14-4=10$, denn der gesamte Kern der rechten Restriktion ist der angegebene Viererblock. Jeder Vektor $d$ im gemeinsamen Rückkehrkern liegt in $H$, ebenso seine Rückkehr $E(x)$ mit $p(x,d)=p(v,E(x))$. Tatsächlich gilt $x\beta(d)=v\beta(E(x))$ durch Auswertung am Block für alle $x$, was beides erzwingt. Wähle $d\ne0$ über $F$. SN macht $E$ injektiv.

**Hergeleitet.** $p(x,E(y))$ identifiziert $\operatorname{Sym}^2 X$ mit dem Produktbild auf $H$. Zur Kontrolle setze $\mu=b(d)/u$. Vor Normierung sind die Bilder $\mu a(x)a(y)$, weil $b(E(x))=\mu a(x)$. Differenzieren der letzten Gleichung für konstante Basisvektoren $x$, Multiplikation mit $a(y)$ und B4 ergeben
$$W(\dot\mu a(x)a(y))=-y\otimes E(x)-x\otimes E(y).$$
Der Term mit $\dot E(x)$ verschwindet unter $W(ab)$. Jede Relation der Bilder bleibt bei Ersatz von $\mu$ durch $\dot\mu$ erhalten, weil eine identisch verschwindende Komponente von $\mu$ auch Ableitung null hat. Die Polarisation erzwingt wegen der Injektivität von $E$ das Verschwinden aller gemischten Koeffizienten und des Doppelten jedes Diagonalkoeffizienten. In Charakteristik zwei bleibt höchstens ein Quadrat nach Körpererweiterung. Sein Bild wäre $p(w,E(w))=0$, also $w=0$ nach SN. Hier wird erst nach der Ableitung erweitert. Die Dimension zehn gibt die behauptete Identifikation.

**Hergeleitet.** Betrachte in $X\otimes P$ den Raum der Kommutationen
$$x\otimes p(y,b_0)-y\otimes p(x,b_0),\qquad b_0\in Y.$$
Seine Dimension ist $18+h$ nach CDIM. Für $b_0\in E(X)$ entsteht in $X\otimes\operatorname{Sym}^2 X$ genau der Kern der Multiplikation nach $\operatorname{Sym}^3 X$ (Vertauschung der ersten beiden Faktoren, die letzten sind schon symmetrisch). Das gibt $40-20=20$. Für ein $b_1\in H\setminus E(X)$ schreibe $Q(x)$ für das quadratische Urbild von $p(x,b_1)$. Nach Multiplikation kommen die Kubiken $xQ(y)-yQ(x)$ hinzu. Kein zerlegbarer Nichtnullbivektor liegt im Kern, denn für unabhängige $x,y$ ergäbe Kürzen im Polynomring $Q(x)=xL,Q(y)=yL$ und damit $p(x,b_1-E(L))=0$ gegen SN. Über dem algebraischen Abschluss trifft jeder Zweiraum die Klein-Quadrik $p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0$ nichttrivial, auch in Charakteristik zwei (Zerlegbarkeitskriterium in A9-1 §4.2). Das liefert mindestens fünf weitere Dimensionen.

**Hergeleitet.** Schließlich bildet $x\mapsto p(x,b_2)$ für $b_2\notin H$ den Raum $X$ isomorph auf den Quotienten $P/p(X,H)$ ab, wiederum wegen des ganzen Viererblocks. Im Quotienten tragen die Kommutationen daher die sechs unabhängigen alternierenden Basistensoren bei. Insgesamt $18+h\ge20+5+6=31$. Dies erledigt den Zweig $K_1$ bei $h=12$, also zusammen mit dem Abzug von $P_T$ den ganzen noch offenen Zustand $(5,8,12,0,1)$ bei $\Delta=1,\gamma=0$.

**Offen.** Bei $h=13$ ist Gleichheit zulässig. Die beiden konstanten Modelle in [Versuch R4M](../../versuche/V-R4M-m6-m7-rest.md) liefern durch die hier benutzten Tests keinen weiteren Zustandsausschluss. Insbesondere wäre das Scheitern eines einzelnen Modells an B4 noch kein Ausschluss des Profils.

## 5. Nebenfrage · ein lokales Blockmodell

**Übernommen.** Bezug sind [Paket A](codex-astra-4m-m6-m7-paket-a.md) §5.1 und [Gegenlesung](opus-gegenlesung-4m-m6-m7.md) §4. Für den Ausnahmeblock mit $\dim S=2$ gibt es die Abschätzung $e\le l-q-2$. In diesem Abschnitt heißt die Blockdimension $g$ statt $l-q$.

**Hergeleitet (Reichweite).** Das folgende Modell erfüllt die Produktdarstellung von $G_z$, die rechten und linken Trägerbedingungen aus Paket A, die Orthogonalität zum Produktbild, die beiden Formeln (F5) und das Wachstum $D^\vee\subset AD^\vee=H^\vee$ um eins auf dem Block. Es hat $g=6$, $e=2$. Die Paarung $H^\vee\to G_z$ wird lokal angegeben. Eine Realisierung durch das konstante $W$ einer Zerlegung würde mehr verlangen.

### 5.1 Produkte und Gewichte

**Hergeleitet.** Arbeite über $\mathbb F_8(z)$, also in Charakteristik zwei. Verwende $S$ der Dimension zwei und zwei rechte Zweiräume als direkte Summe. Die beiden Kopien werden mit $s'=2,5$ indiziert. Pro Kopie und $d\in\{0,1\},\ t\in\mathbb F_8$ verwende die folgenden linearen Pencils, rechts jeweils nur in der betreffenden Kopie. Die erste linke Koordinate ist $u$, die zweite $uQ$, rechts steht $b=\lambda\,(z,Q)$, also $\lambda$ mal der Zeilenvektor $(z,Q)$.

| Gruppe | $a$ | $b$ | $Q$ | $\lambda$ |
|---|---|---|---|---|
| I | $(1+dz,tz)$ | $(1+dz,t)$ | $tz/(1+dz)$ | $(1+dz)/z$ |
| II | $(1,t+dz)$ | $(z,t+dz)$ | $t+dz$ | $1$ |

**Hergeleitet.** Die Produkte spannen pro Kopie den Dreiraum der Matrizen mit Einträgen $M_{21}=zM_{12}$, denn bis auf Skalare lauten die Zeilen $(z,Q,zQ,Q^2)$ und die acht Werte von $Q$ je Gruppe und $d$ sind verschieden. Die konstante Hülle ist pro Kopie der ganze Viererraum. Der rechte Träger ist konstant und voll, der linke ebenfalls. Damit $g=6$, $\dim G^+=8$. Die Produkte einer Kopie allein hätten nur Zuwachs eins.

**Hergeleitet.** Definiere Gewichte $w_i$ durch ihre Momente für $0\le j\le7$. Die Summen laufen jeweils über die acht $t$ einer festen Kopie, Gruppe und festen Wahl von $d$.

$$\sum_t w_iQ_i^j=
\begin{cases}
(1+z)[j=s'] & \text{I},\\
{[j=s'-1]} & \text{II}.
\end{cases}$$

**Hergeleitet.** Die Gewichte existieren eindeutig durch Vandermonde. Setze $h_j=(w_i Q_i^j/\lambda_i)_i$ für $0\le j\le6$. In einer Kopie schreibe $M_j,R_j,L_j$ für die Summen über beide Gruppen und beide $d$ von $w_i Q_i^j$ mal jeweils $1,\dot u_i/u_i,\dot\lambda_i/\lambda_i$. Dann

$$ M_j=0,\qquad R_j=L_j=[j=s']\quad(0\le j\le7),\qquad
\sum_i w_iQ_i^j\dot Q_i=0\quad(0\le j\le6).$$

**Hergeleitet.** Die beiden gleichen Momente pro Gruppe addieren sich zu null. In $R_j$ trägt nur I mit $d=1$ bei, in $L_j$ kommt in I noch $1/z$ mal die verschwindende Gruppensumme hinzu. In I gilt $\dot Q=Q(1/z+\dot u/u)$, in II gilt $\dot Q=d$. Beide Gruppen tragen also zum letzten Ausdruck je $[j+1=s']$ bei.

### 5.2 Die lokale Dualität

**Hergeleitet.** Für $0\le j\le5$ folgt $h_j\perp P$ mit $P$ dem lokalen Spaltenraum der normierten Produkte $(1,Q_i)\otimes b_i$, denn es kommen nur $M_j,M_{j+1},M_{j+2}$ vor. Die beiden Formeln (F5) ergeben in der Kopie $s'$ übereinstimmend

$$\phi_j=
\begin{pmatrix}
 z[j=s'] &[j+1=s']\\
 z[j+1=s'] &[j+2=s']
\end{pmatrix}.$$

**Hergeleitet.** In der ersten Formel benutzt man $\dot a/u=(\dot u/u)(1,Q)+(0,\dot Q)$, in der zweiten $\dot b=\dot\lambda\,(z,Q)+\lambda(1,\dot Q)$. Die Zusatzterme verschwinden nach den Momenten, das Minuszeichen ist in Charakteristik zwei ein Plus. Für $j=0,1,2$ erhält man eine Basis der ersten Kopie, für $j=3,4,5$ eine der zweiten. Somit sind die sechs $h_j$ unabhängig und bilden $H^\vee$ mit dem angegebenen Isomorphismus auf $G_z$.

**Hergeleitet (Unabhängigkeit von $h_0,\ldots,h_6$).** Schon auf I, $d=1$, $s'=2$ sind die sieben Gewichte zu $t\ne0$ sämtlich nichtnull. Mit $f=z/(1+z)$ lautet die eindeutige Lösung $w_t=(1+z)f^{-2}t^5$, denn die Summe der Potenzen $t^{5+j}$ über die multiplikative Gruppe verschwindet außer bei $j=2$, wo sie eins ist. Die sieben verschiedenen Werte $Q=tf$ geben Rang sieben. Also ist für $A=\langle1,Q\rangle$ der Raum $D^\vee=\{h\in H^\vee:Qh\in H^\vee\}=\langle h_0,\ldots,h_4\rangle$ und $AD^\vee=H^\vee$. Setzt man lokal $\mathcal K=(H^\vee)^\perp$, so ist $P\subseteq\mathcal K$ und $(A\mathcal K)^\perp=D^\vee$ durch die Diagonalwirkung. Dies ergibt lokal $\Delta=\gamma=1$. Über die globale Dimension von $\mathcal K$ oder die übrigen Blöcke wird dabei nichts vorausgesetzt.

**Hergeleitet (fehlende Konstanz).** Ein konstantes $W$ mit $h_j=\phi_j W\operatorname{diag}(u)$ würde auf jeder Zeile die Gleichung $(\phi_5 W)_i=Q_i^5(\phi_0 W)_i$ erfüllen. Auf den eben benutzten sieben Zeilen ist $(h_0)_i\ne0$ und $Q_i=tz/(1+z)$. Die rechte Seite hätte bei $z=1$ einen Pol, da $\phi_0 W$ höchstens linear ist. Die linke Seite ist polynomial. Das Modell trennt somit die lokale Rechnung von der zusätzlichen Konstanzforderung.

**Offen.** Für echte B4-Daten bleibt $e\le1$ bei $\Delta=\gamma=1,\dim S=2$ offen. Das Modell ist ein Hindernis für eine Herleitung allein aus den angegebenen lokalen Gleichungen.

## 6. Reproduktion und Abgrenzung

**Hergeleitet.** Im Ordner [codex-astra-werkzeug-s0](codex-astra-werkzeug-s0/) mit Python ab 3.10 ohne Pakete ausführen

```sh
(python3 -I block.py && python3 -I states.py) > ausgabe.txt
```

**Hergeleitet.** [Ausgabe](codex-astra-werkzeug-s0/ausgabe.txt). Das erste Programm rechnet in $\mathbb F_2[T]/(T^3+T+1)$ an allen sechs Stellen außer 0 und 1. Es testet Produktrang, Hülle aus den drei Koeffizienten, Kettenrang, Orthogonalität und beide Paarungen. Die Rechnung über dem Funktionenkörper steht in §5. Das zweite liest die Profile aus der Ausgabe von Werkzeuge allgemein und die 17 Zeilen aus der Gegenlesung §7. Es zählt Folgerungen der angegebenen Regeln einschließlich der Zweige von 82. Die Tripel am Anfang der Zustandsausgabe sind $(\mathrm{ID},\Delta,\gamma)$, danach folgen die Regeln je $\kappa$ in Quellreihenfolge. Die geometrischen Eingänge und die älteren Ausschlüsse werden dadurch nicht erneut hergeleitet. Ein Lauf beider Programme dauert weniger als eine Sekunde.

**Hergeleitet.** Die beiden Ansätze sind die Produktrangschranke mit ihren Projektionen und die Kommutationsrechnung nach Projektion. Der Fehlversuch zur Reichweite der Blockgleichungen steht in [V-S0](../../versuche/V-S0-astra-block.md). Keine Fremdmodell-Anfragen oder Subagenten.

**Offen.** Insbesondere folgen keine neuen abschließenden Längenschranken. In der Tabelle bedeutet „fällt nicht“ nur, dass die hier angewandten Schlüsse den Zustand offenlassen. „Bedingt“ nennt einen ausgeschlossenen Teilzweig. $D_i$ in der Tabelle steht für $\Delta=i$, $g_j$ für $\gamma=j$. Bei den Viererformaten steht das Profil in der Reihenfolge $(\rho,l,h,\delta,s)$. Die Zeilen für K0 und S1 decken gemeinsam mit den einzeln genannten Resten die Gruppen aus §4.4 der Vorsortierung ab.

## 7. Prüftabelle

| Prüfstein | Zustand | fällt / fällt nicht / bedingt | Einordnung |
|---|---|---|---|
| 525 | 10, $D_2$, beide $\gamma$ | fällt | hergeleitet §3 |
| 525 | 21, nur char 2, und 63, $D_2$, alle $\gamma$ | fällt | hergeleitet §3 mit SL5 |
| 525 | 52, $D_2$, alle $\gamma$ | fällt | hergeleitet §3.1 |
| 525 | 71, $D_2$, $g_1,g_2$ | fällt | hergeleitet §3.2 |
| 525 | 71, $D_2g_0$, und 75, $D_1g_0$ | fällt nicht | offen §3.2 |
| 525 | 78, $D_1$, beide $\gamma$ | fällt | hergeleitet §3.1 |
| 525 | 80, $D_0,D_1,D_2$, und 81, $D_0,D_1$, alle $\gamma$ | fällt | hergeleitet §3.1, bei $D_0$ schon ZF |
| 525 | 82, $D_0$ | bedingt | hergeleitet §3.1 für $\kappa=1$, offen für $\kappa=2$ |
| 426 K0 | $D_0$ von (5,7,12,1,0), (5,7,13,1,0), (5,8,13,1,0), (5,8,14,1,0), (6,7,13,0,0), (6,8,13,0,0) | fällt | übernommen, Paket A §7 und Gegenlesung §7 |
| 427 K0 | $D_0$ von (6,8,14,1,0), (6,9,15,1,0), (7,9,15,0,0) | fällt | übernommen, Paket A §7 und Gegenlesung §7 |
| 426 S1 | $D_1$ von (5,5,10,0,1), (5,7,11,0,1) je beide $\gamma$, ferner $D_1g_1$ von (5,6,11,0,1), (5,8,12,0,1), (6,8,13,0,0) | fällt | übernommen, Gegenlesung §7 |
| 427 S1 | $D_1$ von (6,8,13,0,1) beide $\gamma$, ferner $D_1g_1$ von (6,9,14,0,1) | fällt | übernommen, Gegenlesung §7 |
| 426 K0 und Paket A | $D_0$ von (6,8,14,0,0), (5,8,13,0,1), (5,8,14,0,1) | fällt nicht | offen §4.1 |
| 426 S1 | (5,6,11,0,1) $D_1g_0$, (5,7,12,0,1) $D_1$ beide $\gamma$, (6,8,13,0,0) $D_1g_0$ | fällt nicht | offen |
| 426 S1 | (5,8,12,0,1) $D_1g_0$ | fällt | hergeleitet §§4–4.1 |
| 426 S1 und Paket B | (5,8,13,0,1), (5,8,13,1,0) je $D_1g_0$ | bedingt | hergeleitet §4 für $t=2$, Rang vier bei $q=4$. $K_1$ offen, beim ersten Profil auch $t=3$ |
| 426 S1 | (5,8,13,0,1) $D_1g_1$ | fällt nicht | offen für $t=3$ |
| 427 Paket B | (5,9,14,1,$s$) mit $s=0,1$, $D_1$ beide $\gamma$ | fällt nicht | offen für $q=4,5$ |
| 427 Paket A | (6,9,15,0,1) $D_0$ | fällt nicht | offen |
| 427 S1 | (6,9,14,0,1) $D_1g_0$ | bedingt | hergeleitet §4 für Rang vier bei $q=5$, $K_1$ offen |
