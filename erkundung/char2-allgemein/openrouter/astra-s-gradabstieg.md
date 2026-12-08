> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 08.12.2026, 06:15
> - Batch: Auftrag openrouter:batch-1796706031-ZtHMtFtjmeoZSZ8w1C5O, abgegeben 08.12.2026, 06:00, fertig 08.12.2026, 06:11
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 36.840 · Ausgabe 15.173 (davon Denken 8.639) · gesamt 52.013
> - Kosten laut OpenRouter: 0,45 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status. **übernommen (Quelle)**

**hergeleitet (Prosa)** — (Q0) ist unter den angegebenen rohen Brent-Gleichungen falsch: Es gibt ein Modell mit \(G_0\ne0\) und einer nichtnullen Lösung \(F=\lambda_x^2\lambda_y^2h\) für zwei unabhängige generische Zeilen. Der entscheidende Punkt der Konstruktion ist, die sechs Quartiken nicht mit konstantem Gewicht, sondern mit einem Polynomgewicht im Scherparameter zu realisieren und dessen Koeffizienten als getrennte Stellenfunktionen zu verwenden. Da in diesem Modell beide \(P\)-Lifts existieren und keine Komponente des Bigrads einer nichtnullen Lösung unter zwei fallen kann, gibt es den verlangten allgemeinen Gradabstieg nicht.

## 1. (Q0): Was das Modell liefern muss

**hergeleitet (Prosa)** — Schreibe \(J_u=\operatorname{im}(q+up)\), \(C_i=A_i+uB_i\), und benutze die kanonischen Räume aus FZ2 §4.1:
\[
 P=\{\omega:C_k C_l\omega\in J_u\ \text{für alle }k,l\},
 \qquad V=f^u(\mathscr Z_0).
\]
Für einen Gegenbefund zu (Q0) genügt ein gemeinsames \(h\ne0\) mit den folgenden **zwei** Eigenschaften auf allen Stellen:
\[
 \begin{array}{ll}
 C_i^2C_j^2 h=f^u_{Z_{ij}} & (0\le i\le j\le2),\\[2pt]
 C^\mu h\in J_u & (|\mu|=5).
 \end{array} \tag{8}
\]
Tatsächlich liefert die zweite Zeile \(C_iC_j^2h\in P\), indem man mit jedem \(C_kC_l\) multipliziert. Die erste Zeile liefert \(F=\lambda_x^2\lambda_y^2h\in V[x,y]\) durch Ausmultiplizieren in Charakteristik zwei. Die beiden Lifts sind \(\lambda_x\lambda_y^2h\) und \(\lambda_x^2\lambda_yh\); jeder ihrer Koeffizienten gehört nach der zweiten Zeile zu \(P\). Hier wird nur die direkt nachgerechnete hinreichende Richtung von Q22 benutzt.

**hergeleitet (Prosa)** — Es gibt 21 Monome \(C^\mu\) vom Grad fünf. Davon haben 18 genau einen ungeraden Exponenten: Sie sind eindeutig \(C_a C_i^2C_j^2\) mit \(i\le j\). Die übrigen drei sind \(C_0C_1C_2 C_j^2\). Für die ersten 18 müssen die Eingaben bereits die Spalten der sechs \(Z_{ij}\) sein. **Nur die letzten drei benötigen zusätzliche Lifts.** Diese Unterscheidung wird auch bei der Prüfung von (FB) gebraucht.

## 2. Symbolische Rohdaten

**hergeleitet (Prosa)** — Arbeite über einem unendlichen Körper \(k\) der Charakteristik zwei. Zur Konstruktion verwende ich homogene Hilfsvariablen \(s,t\) und schreibe \(C_i=sA_i+tB_i\); zum Schluss wird \((s,t)=(1,u)\) mit \(u\) transzendent über \(k\) gesetzt. Die Hilfsvariablen sind **keine Stellenvariablen**. Auf \(\Omega\) sind \(A_0,A_1,A_2,B_0,B_1,B_2\) unabhängige Stellenvariablen, auf \(Y\) sind es \(\alpha_0,\alpha_1,\alpha_2,w^1,w^2\), mit \(A_i=\alpha_iw^1,\ B_i=\alpha_iw^2\). Weitere Stellenvariablen auf den beiden Blöcken werden unten angegeben.

**hergeleitet (Prosa)** — Setze \(D=19\). Auf \(\Omega\) nimm eine binäre Form \(H(s,t)\) vom Grad \(D-4\) und drei binäre Formen \(U_j(s,t)\) vom Grad \(D-1\). Auf \(Y\) nimm zwei binäre Formen \(g_q(s,t),g_p(s,t)\) vom Grad \(D\). **Jeder Monomkoeffizient jeder dieser Formen ist eine eigene unabhängige Stellenvariable** auf dem betreffenden Block. Insbesondere ist \(H\) weder eine Konstante noch eine Potenz einer vorgegebenen Stellenfunktion.

**hergeleitet (Prosa)** — Für jedes der 21 Labels \(\mu\) führe \(D+1\) unabhängige Eingabebasisvektoren \(b_{\mu,d}\) ein und bündele sie als
\[
 M_\mu(s,t)=\sum_{d=0}^D s^{D-d}t^d b_{\mu,d}.
\]
Die Eingabedimension ist \(m=21\cdot20=420\). Schreibe \(L_{a,ij}\) für \(M_\mu\) zum Monom \(C_aC_i^2C_j^2\) und \(S_j\) für \(M_\mu\) zum Monom \(C_0C_1C_2C_j^2\). Die folgende Tabelle definiert die **rohen**, von der späteren Wahl von \(u\) unabhängigen Karten \(q,p\): Auf \(b_{\mu,d}\) wird der Koeffizient von \(s^{D-d}t^d\) der jeweiligen Tabellenzelle genommen.
\[
\begin{array}{c|cc}
 \text{auf }\Omega & q & p\\ \hline
 L_{a,ij}
 &A_a C_i^2C_j^2 H&B_a C_i^2C_j^2 H\\
 S_j
 &A_0 C_1 C_2 C_j^2 H+tU_j
 &B_0 C_1 C_2 C_j^2 H+sU_j
\end{array}
\qquad
\begin{array}{c|cc}
 \text{auf }Y&q&p\\ \hline
 M_\mu&\alpha^\mu g_q&\alpha^\mu g_p .
\end{array} \tag{9}
\]
Alle Zellen haben Grad \(D\) in \(s,t\). Bei den drei zusätzlichen Lifts verschwindet die Korrektur in \(sq+tp\), weil \(stU_j+tsU_j=0\). In den **einzelnen** Rohkarten darf man sie nicht streichen.

## 3. Prüfung des rohen Brent-Kriteriums

**hergeleitet (Prosa)** — Zu prüfen ist ein einziger **konstanter** Ausgabeoperator auf den Stellenfunktionen aller Koeffizienteneingaben, mit \(A_kp,B_kq\mapsto e_k\otimes\mathrm{id}\) und \(A_kq,B_kp\mapsto0\). Ein vom Scherwert abhängiger Decoder allein würde nicht genügen. Ich prüfe deshalb erst eine Hilfstabelle auf zwei affinen Karten und leite daraus die konstante Ausgabe für (9) ab.

### 3.1 Hilfstabelle auf \(s=1\)

**hergeleitet (Prosa)** — Ersetze in (9) vorübergehend \(H,U_j,g_q,g_p\) durch einzelne formale Stellenvariablen derselben Namen, **ohne Koeffizientenaufspaltung**. Der Hilfseingaberaum hat nur die 21 Labels mit Basis \(m_\mu\). Auf der Karte \((s,t)=(1,z)\) wechsle zu
\[
 C=A+zB,\quad B;\qquad q'=q+zp,\quad p;
 \qquad w'=w^1+zw^2,\quad g'=g_q+zg_p .
\]
Dies sind invertierbare Variablen- bzw. Kartenwechsel über \(k[z]\). Auf \(\Omega\) ist \(q'M_\mu=C^\mu H\) für **jedes** Label; auf \(Y\) ist \(q'M_\mu=\alpha^\mu g'\). In den neuen Variablen ist \(pS_j=B_0C_1C_2C_j^2H+U_j\) auf \(\Omega\). In diesen Formeln kommt \(z\) nicht mehr explizit vor.

**hergeleitet (Prosa)** — Definiere die Hilfsausgabe auf \(\Omega\) zunächst auf den Monomen mit \(H\): Gib
\[
 B_k C^\mu H\ \longmapsto\ e_k\otimes m_\mu
\]
aus, und gib auf allen Monomen \(C^\nu H\) vom \(C\)-Grad sechs sowie auf allen \(B_kB_l C^\nu H\) vom \(C\)-Grad vier null aus. Dies ist konsistent, weil \(C_i,B_i\) unabhängige Variablen sind und im ersten Fall der eine \(B\)-Index und der gesamte \(C\)-Exponentenvektor ablesbar sind.

**hergeleitet (Prosa)** — Auf \(Y\) gib auf den Produkten mit \(g'\) sowie mit \(w^2g_p\) null aus. Für \(w'g_p\) lautet die benötigte Zuordnung, mit \(m_{a,ij}\) als Label von \(L_{a,ij}\),
\[
 \alpha_k\alpha_a\alpha_i^2\alpha_j^2\,w'g_p
 \ \longmapsto\
 e_k\otimes m_{a,ij}+e_a\otimes m_{k,ij}.
 \tag{10}
\]
Sie ist wohldefiniert: Für \(k\ne a\) bestimmen die beiden ungeraden Exponenten das ungeordnete Paar \(\{k,a\}\), danach bestimmt der Rest das Quadratpaar \(\{i,j\}\). Der Zielwert ist unter \(k\leftrightarrow a\) invariant. Für \(k=a\) ist der Zielwert immer null, auch bei verschiedenen Darstellungen desselben Monoms. Auf nicht spezifizierten Monomen setze man die Ausgabe vorerst null.

**hergeleitet (Prosa)** — Damit stimmen \(B_kq'\) und \(C_kq'\) bereits auf allen 21 Labels: Die Ausgaben sind \(e_k\otimes m_\mu\) bzw. null. Für \(L_{a,ij}\) gibt \(C_kp\) auf \(\Omega\) den Wert \(e_a\otimes m_{k,ij}\), und (10) ergänzt ihn auf \(e_k\otimes m_{a,ij}\). Für \(B_kpL_{a,ij}\) sind beide Blockausgaben null. Es bleiben genau \(C_kpS_j\) und \(B_kpS_j\). Sie enthalten auf \(\Omega\) je das eigene Monom \(C_kU_j\) bzw. \(B_kU_j\) mit Koeffizient eins. Weise diesem Monom die Differenz zwischen Sollwert und bisheriger Ausgabe zu. Keines dieser 18 Monome wurde vorher benutzt, und jedes kommt in genau einer dieser restlichen Gleichungen vor. Damit stimmen alle vier Ausgaben auch auf den \(S_j\).

**hergeleitet (Prosa)** — Rückwechsel zu \(A,q\) gibt die vier ursprünglichen Brent-Zielwerte. Beispielsweise ist die Ausgabe von \(A_kq=(C_k+zB_k)(q'+zp)\) null, weil die beiden mittleren Ausgaben gleich sind. Auf der Karte \(t=1\) gilt dieselbe Rechnung: Vertausche \(A,B\), \(q,p\), \(w^1,w^2\) und \(g_q,g_p\). Die Korrektur \((tU_j,sU_j)\) vertauscht sich dabei ebenfalls richtig. Die vier Brent-Zielvorschriften sind unter diesem gleichzeitigen Tausch invariant.

### 3.2 Warum daraus eine *konstante* Ausgabe für die 420 Eingaben folgt

**hergeleitet (Prosa)** — Bilde aus der Hilfstabelle eine Matrix \(R(s,t)\). Ihre Spalten sind die zwölf Rohprodukte je Label (\(A_kp,B_kq,A_kq,B_kp\)); ihre Zeilen sind die Stellenmonome der Produkte, auf \(\Omega\) und \(Y\) getrennt. Ein Eintrag ist der Koeffizient des Stellenmonoms im Rohprodukt. Jede Zeile \(R_\ell\) ist homogen, vom Grad \(d_\ell=4\) für \(H\)-Monome, \(1\) für \(U_j\)-Monome und \(0\) für \(Y\)-Monome. Sei \(b\) eine beliebige skalare Zielzeile der Brent-Ausgabe auf den 21 Labels, also die Zeile für eine feste Ausgabekoordinate \(e_k\otimes m_\mu\).

**hergeleitet (Prosa)** — Die erste Kartenrechnung gibt \(b=\sum_\ell c_\ell(z)R_\ell(1,z)\) mit Polynomen \(c_\ell\) vom Grad höchstens sechs. Zur Gradkontrolle: Der Decoder in den Variablen \(C,B,w',w^2,g',g_p\) ist konstant, auch bei der Restzuweisung für \(C_kU_j,B_kU_j\). Um seinen Wert auf einem ursprünglichen Stellenmonom zu erhalten, ersetzt man \(A=C+zB\), \(w^1=w'+zw^2\), \(g_q=g'+zg_p\). Bei einem \(H\)-Monom werden höchstens sechs Faktoren ersetzt, bei einem \(U_j\)-Monom höchstens einer, bei einem \(Y\)-Monom höchstens zwei. Somit ist \(d_\ell+\deg c_\ell\le10\). Homogenisieren liefert die Polynomidentität
\[
 s^{10} b=\sum_\ell
 \bigl[s^{10-d_\ell}c_\ell(t/s)\bigr] R_\ell(s,t).
 \tag{11}
\]
Die zweite Kartenrechnung liefert entsprechend \(t^{10}b\) im selben Zeilenmodul.

**hergeleitet (Prosa)** — Jedes Monom \(s^{19-d}t^d\) ist durch \(s^{10}\) oder \(t^{10}\) teilbar. Aus (11) folgt daher, dass **jede** Zeile \(s^{19-d}t^d b\) eine \(k\)-Linearkombination der Zeilen
\[
 s^{D-d_\ell-j}t^j R_\ell(s,t),
 \qquad 0\le j\le D-d_\ell,
 \qquad D=19,
 \tag{12}
\]
ist. Hier liegt der Grund für das Polynomgewicht: Die Zeilen (12) sind genau in der wirklichen Tabelle (9) verfügbar. Beispielsweise liefert beim Stellenmonom mit dem \(j\)-ten Koeffizienten von \(H\) dieser Koeffizient seine eigene Zeile \(s^{D-4-j}t^j R_\ell\); bei \(U_j,g_q,g_p\) gilt dasselbe mit ihren jeweiligen Graden. Es werden keine verschiedenen Koeffizienten als dieselbe Stellenvariable behandelt.

**hergeleitet (Prosa)** — Liest man die homogenen Zeilen vom Grad \(D\) als Listen ihrer \(D+1\) Koeffizienten, ist \(s^{D-d}t^d b\) genau die vorgeschriebene Brent-Zielzeile für die Ausgabekoordinate mit Eingabeindex \((\mu,d)\) statt nur \(\mu\). Nach (12) ist sie eine **konstante** Linearkombination von Stellenmonomzeilen. Dies gilt für jede Ausgabekoordinate und definiert den verlangten konstanten linearen Operator auf dem symbolischen Produktraum. Insbesondere wird jede Nullrelation zwischen den Rohprodukten auf null geschickt: Das ist das Kriterium (7) aus S-2, einschließlich der Relationen zwischen verschiedenen Koeffizientenschichten. Die Kartenrechnung allein, ohne (11)–(12), hätte diesen Schluss nicht gerechtfertigt.

## 4. Endliche Stellen und generischer Rahmen

**hergeleitet (Prosa)** — Auf jedem der zwei Blöcke ist der verwendete Raum von Stellenpolynomen endlichdimensional. Man kann ihn auf endlich vielen \(k\)-Punkten injektiv auswerten: Solange der Auswertungskern nicht null ist, wähle ein nichtnulles Polynom darin und einen weiteren Punkt, an dem es nicht verschwindet. Auf \(\Omega\) kann jeder Punkt im offenen Rang-zwei-Bereich gewählt werden, auf \(Y\) mit \(\alpha\ne0,\ (w^1,w^2)\ne0\); auf Wunsch können bereits benutzte projektive Rohformen vermieden werden. Das Auswahlargument gilt auf diesen offenen Bereichen, weil \(k\) unendlich ist. Transportiere den Operator aus §3.2 auf das Auswertungsbild und setze ihn linear auf den ganzen endlichen Stellenraum fort. Da Auswertung die Produkte erhält, gilt dort (FB) für Koordinatenmultiplikation. Nullsummanden können gestrichen werden. Das Argument beansprucht keine kleine Länge.

**hergeleitet (Prosa)** — Die zwei Zeilen \(x,y\) werden erst **nach** diesem Bau eingeführt; im Beweis wird kein spezieller Wert einer der beiden benötigt. Auch ein vorangehender generischer Wechsel der beiden Rohspalten entfernt die Konstruktion nicht: Ein invertierbarer Wechsel auf \((A,B)\) ersetzt die Richtung \((1,u)\) projektiv durch eine andere generische Richtung. Auf \((q,p)\) wirkt in Charakteristik zwei derselbe Wechsel bis auf den inversen Determinantenfaktor, wie man durch Einsetzen in die vier Brent-Ausgaben sieht. Die beiden Rohgleichungen für \(Z\) auf \(\Omega\) bleiben damit proportional zu den neuen \((A_i,B_i)\), auf \(Y\) bleibt der Faktor \(\alpha_i\) erhalten. Die Gleichungen für die Quintiken gelten für die ganze homogene Richtung \((s,t)\). Eine stellenweise Linksskalierung mit einem nichtnullen Faktor \(d_*\) bei inverser Ausgabeskalierung ändert in (8) lediglich \(h\) zu \(d_*^{-5}h\): \(C\) skaliert mit \(d_*\), \(f_Z^u\) mit \(d_*^{-1}\). Insbesondere ist der Befund nicht an eine spezielle erste linke Zeile oder an eine unterlassene Skalierung gebunden.

## 5. Der gemeinsame Schnittvektor

**hergeleitet (Prosa)** — Setze jetzt \((s,t)=(1,u)\). Für jedes Quadratpaar definiere \(Z_{ij}(u)e_a=L_{a,ij}(1,u)\). Bereits jeder Koeffizient dieser Abbildung gehört zu \(\mathscr Z_0\): In (9) haben die drei Spalten auf \(\Omega\) das Rohpaar \((A_a,B_a)\) mal demselben Koeffizienten von \(C_i^2C_j^2H\), und auf \(Y\) das Rohpaar \(\alpha_a\) mal demselben Paar von Koeffizienten von \(\alpha_i^2\alpha_j^2(g_q,g_p)\). Die Spalten sind tatsächliche Eingaben, nicht nur rekonstruierte \(\Omega\)-Funktionen. Insbesondere ist \(G_{0,x}\ne0\) für generisches \(x\), direkt an den unabhängigen Eingabebasisvektoren ablesbar.

**hergeleitet (Prosa)** — Das volle Gewicht lautet
\[
 h|_\Omega=H(1,u),\qquad
 h|_Y=\frac{g_q(1,u)+u g_p(1,u)}{(w^1+uw^2)^5}.
 \tag{13}
\]
Der Nenner verschwindet für transzendentes \(u\) an keiner gewählten \(Y\)-Stelle. Auf \(Y\) ist \(f^u_{Z_{ij}}=\alpha_i^2\alpha_j^2(g_q+ug_p)/(w^1+uw^2)\); das ist genau \(C_i^2C_j^2h\). Auf \(\Omega\) folgt dieselbe Gleichheit direkt aus der ersten Zeile von (9). Ferner gilt für **alle** 21 Labels auf beiden Blöcken
\[
 (q+up)M_\mu(1,u)=C^\mu h .
 \tag{14}
\]
Für \(S_j\) benutzt (14) auf \(\Omega\) die Aufhebung der zwei \(uU_j\)-Terme. Das Gewicht kann auch nach Streichung etwaiger Nullsummanden nicht null sein: (FB) macht \(q+up\) injektiv, denn die Ausgabe von \(B_k(q+up)\eta\) ist \(e_k\otimes\eta\), und \(M_\mu(1,u)\ne0\).

**hergeleitet (Prosa)** — Damit ist (8) erfüllt. Über \(k(u,x,y)\) ist
\[
 \boxed{\quad 0\ne F=\lambda_x^2\lambda_y^2h
       \ \in\ V\cap\lambda_x P\cap\lambda_y P .\quad}
\]
Die Nichtnullheit folgt stellenweise: An jeder Stelle ist \(C=(C_0,C_1,C_2)\ne0\), also ist auf dem nichtleeren Träger von \(h\) weder die \(x\)- noch die \(y\)-Linearform das Nullpolynom. Konkret ist das gemeinsame \(Z\) die Summe \(\sum_{i,j}x_i^2y_j^2 Z_{\min(i,j),\max(i,j)}(u)\). Es ist dieselbe Abbildung für beide Zeilen. Damit ist (K5) selbst getroffen, nicht nur ein zur Herleitung von (K5) vorgeschlagener Hilfssatz.

## 6. Weshalb kein Abstieg aus diesem Bigrad möglich ist

**hergeleitet (Prosa)** — Zur Kontrolle des unteren Randes lässt sich der benötigte Teil von (EV) direkt aus (FB) nachrechnen. Auf \(Y\) schreibe \(\sigma_Z=w^1\theta_Z^p+w^2\theta_Z^q\). Die Rohprodukte \(A_kp(Ze_i)+B_iq(Ze_k)\) löschen sich auf \(\Omega\) und ergeben auf \(Y\) den Wert \(\alpha_i\alpha_k\sigma_Z\); ihre Ausgabe ist \(e_k\otimes Ze_i+e_i\otimes Ze_k\). Gilt \(\sum_i Z^{(i)}e_i=0\), so folgt auf \(Y\) durch Anwenden von \(q,p\) auch \(\sum_i\alpha_i\sigma_{Z^{(i)}}=0\). Summieren der Ausgabeidentität liefert für jedes \(k\) nun \(\sum_i e_i\otimes Z^{(i)}e_k=0\), also alle \(Z^{(i)}=0\). Wegen \((q+up)Ze_i=C_i f^u_Z\) und der Injektivität von \(q+up\) folgt insbesondere \(\sum_i C_i v_i=0,\ v_i\in V\ \Rightarrow\ v_i=0\) für jedes \(i\).

**hergeleitet (Prosa)** — Hätte eine nichtnulle Lösung von (1) \(x\)-Grad eins, so wäre \(F=\lambda_x h_0\) mit \(h_0\) unabhängig von \(x\), und alle \(v_i=C_i h_0\) gehörten zu \(V\) über dem Körper der übrigen Variablen. Für \(i\ne j\) gilt \(C_i v_j+C_j v_i=0\); die soeben geprüfte Injektivität macht beide Koeffizienten null. Grad null ist wegen des polynomialen Lifts ebenfalls unmöglich. Dasselbe gilt für \(y\). Die Lösung aus §5 hat also **minimalen** Bigrad \((2,2)\) in der verlangten Ordnung. Weder eine Behandlung der rechten Seite von (6) noch Hasse-Ableitungen können unter denselben Voraussetzungen einen allgemeinen, alle drei Zugehörigkeiten erhaltenden Abstieg liefern.

**hergeleitet (Prosa)** — Das Modell unterscheidet sich in zwei notwendigen Punkten vom reinen Rang-zwei-Bau aus S-2. Erstens kann bei \(Y=\varnothing\) kein \(Z\ne0\) auftreten: \(A_kp(Ze_i)=B_iq(Ze_k)\) auf allen Stellen gäbe für \(i\ne k\) nach (FB) \(e_k\otimes Ze_i=e_i\otimes Ze_k\). Hier liefert gerade (10) die fehlende Ausgabe auf \(Y\). Zweitens genügt es für einen Schnitt nicht, auf \(\Omega\) die Quartiken vorzuschreiben; die gemischt-paritären Quintik-Lifts und ihre Rohprodukte müssen kompatibel sein. Hier sorgen die drei Korrekturen \(U_j\) dafür, dass die noch freien Rohprodukte die erforderliche Ausgabe bekommen, ohne (14) zu ändern. Die konkrete Polynomgewichtung ist ein hinreichender Bau, keine Behauptung ihrer Notwendigkeit für jedes Gegenmodell.

## 7. Gegenproben und Reichweite

**übernommen (Quelle)** — Für AltS(1,1) gibt der Auftrag \(t_0=9,\ N_0=36\) und die erfüllte Zeilenfassung vor. Die beiden Dimensionen stimmen mit der Zeile `AltS(1,1) ... frame=model` im mitgelieferten Anhang A überein. Für `Tri(2;0,0)` stehen dort im eigenen Rahmen \(t_0=2,\ N_0=3\), nach Wechsel auf `row0+row1` dagegen \(t_0=0,\ N_0=3\). Die dortige Schnittspalte im Block `zwei` betrifft **zwei Scherwerte**, nicht die zwei unabhängigen Zeilen dieses Auftrags. Eine erneute Modellrechnung für AltS oder `Tri` wurde nicht ausgeführt.

**hergeleitet (Prosa)** — Gegenprobe an AltS: Der Grad-eins-Ausschluss verbietet keine quadratische Einzelfamilie. Dagegen würde jedes Gewicht (13) **mit** den Eigenschaften (8) auch in AltS einen gemeinsamen Vektor liefern; wegen der dort vorgegebenen Zeilenfassung kann AltS gerade nicht alle diese Eigenschaften haben. Die Modellkonstruktion setzt sie nicht für beliebige Rohdaten voraus, sondern erzeugt dafür neue Eingaben. Auch numerisch ist \(2\cdot9=18\le36\); diese Rechnung allein wäre kein Test auf Trivialität des Schnitts.

**hergeleitet (Prosa)** — Gegenprobe an `Tri`: Die Rechnung (8)–(14) würde einen Schnitt über dem Funktionenkörper der beiden freien Zeilen liefern und damit insbesondere \(t_0>0\) für die generische Zeile. Das passt nicht zum generischen `Tri`-Profil; der Spezialvektor bei \(x=e_0\) liefert die 21 Identitäten (14) nicht. Umgekehrt benutzt die Brent-Prüfung des neuen Modells weder einen positiven Kern an einer speziellen Zeile noch einen Schluss von dort auf die generische Faser. Die Kontrollen unterscheiden somit eine nichtnulle Einzelfamilie, einen Spezialfaserschnitt und den hier konstruierten generischen Zweizeilenschnitt.

**offen** — Aus dem Gegenbefund zu (K5) folgt nicht die Verletzung von \(2t_0\le N_0\): Zwei Unterräume können einen gemeinsamen Vektor haben und trotzdem diese Dimensionsschranke einhalten. Die vollständigen Profilgrößen des Modells wurden nicht berechnet. Die Prüfung von (FB) oben ist eine symbolische Zeilenraumherleitung; eine numerische Instanziierung der endlichen Stellen, ein Skriptlauf, ein Lean-Lauf und eine LP-Rechnung wurden nicht ausgeführt.

| Aussage | Ergebnis | Marke | Fehlender Schritt |
|---|---|---|---|
| (Q0) aus (Q-V), (Q-P), (FB) | Falsch; (9) und (13) liefern \(h\ne0\) | **hergeleitet (Prosa)** | Keiner für den Gegenbefund |
| Roher Brent-Test einschließlich der Koeffizientenschichten | Konstanter Ausgabeoperator aus (10)–(12); endliche Stellenrealisierung möglich | **hergeleitet (Prosa)** | Keine numerische Instanziierung ausgeführt |
| Modell mit \(G_0\ne0\) und generischem Schnitt im Bigrad \((2,2)\) | Sechs Quartik-Karten, 18 Spaltenlifts und drei zusätzliche Quintik-Lifts | **hergeleitet (Prosa)** | Keiner für die Existenz |
| Allgemeiner Gradabstieg unter Erhalt von \(V\) und beiden \(P\)-Lifts | Unmöglich; nichtnulle Lösung am minimalen Bigrad | **hergeleitet (Prosa)** | Ein positiver Satz bräuchte zusätzliche Hypothesen |
| AltS(1,1), `Tri` | Mit den angegebenen Profilen und dem Unterschied zwischen generischer Zeile und Spezialfaser vereinbar | **hergeleitet (Prosa)** | Rohrechnungen für diese Kontrollmodelle nicht erneut ausgeführt |
| \(2t_0\le N_0\), daraus angestrebte GA-Zeile | Durch den Gegenbefund zur Transversalität nicht entschieden | **offen** | Direkte Dimensionskontrolle oder anderer hinreichender Satz |
