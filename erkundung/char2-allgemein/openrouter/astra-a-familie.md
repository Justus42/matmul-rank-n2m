> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 06.12.2026, 11:25
> - Batch: Auftrag openrouter:batch-1796551446-qwZc9bgdFYgaDarmNUCl, abgegeben 06.12.2026, 11:04, fertig 06.12.2026, 11:15
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 51.923 · Ausgabe 22.890 (davon Denken 15.446) · gesamt 74.813
> - Kosten laut OpenRouter: 0,67 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: xhigh
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status. — **übernommen (Quelle)**

## Kontrolle von §3.3 und (35)–(39)

**hergeleitet (Prosa)** — Die Hinlänglichkeit in §3.3 **für die Existenz eines Verfahrens über dem Körper der Eigenbasis** hält der Rangkontrolle stand. Eine Präzisierung betrifft Fables Formulierung: \(2d_P\) verschiedene Eigenpaare zu zählen genügt nicht; die Paare müssen eine Basis bilden. Verschiedene Eigenwerte sind dagegen nicht erforderlich. Auch darf man aus einer Eigenbasis über einer Erweiterung nicht auf ein Verfahren über dem Ausgangskörper schließen. Ich verwende im Folgenden (23) im Sinne von §3.3, nicht im Sinne einer bloßen Zählbedingung.

**hergeleitet (Prosa)** — Zur Kontrolle: Für einen Eigenvektor von (23) ist die zweite Komponente \(\beta z\), und die zweite Blockzeile gibt \(Nz=\beta Tz-\beta^2z\). Setzt man \(P\otimes p=\beta z-Tz\), so ist tatsächlich \(-b\otimes p=Nz\). Die Paare \((a\otimes q,b\otimes q)\) auf \(Y\) sind nach Konstruktion eine Basis von \(\mathcal V^2\). In einer Relation unter den \(w_t\) tötet die Projektion der Komponente \(b\otimes q\) nach \(E_{\rm out}/\mathcal V\) zuerst alle \(\Omega\)-Koeffizienten, die Paarbasis danach alle übrigen. Andererseits spannen die \(\bar w_t\) genau den Graphen \(z\mapsto(Tz,Nz)\), da die \(Y\)-Vektoren \(z\) schon \(\mathcal V\) spannen. Die Differenz der beiden Ränge ist \(3m\). Der Kern von \(w\mapsto\bar w\) auf dem gesamten Umgebungsraum besteht genau aus den Diagonalen \((v,0,0,v)\), also liegen **alle** diese Diagonalen in der Zeilenspanne. Das ist die verlangte Rekonstruktion der Ausgaben, ohne Minimalitätsannahme.

**hergeleitet (Prosa)** — Ein Detail beim anschließenden Profiltest: Die Inklusion \(\Theta(\mathcal X)\subset C\) braucht keine Invarianzannahme an einen unbekannten bewegten Rahmen. Für eine Syzygie \(\sum a_i q\xi_i=0\) gilt \(\Theta=\sum a_i p\xi_i\), weil \(l\) die Syzygie annihiliert. Daher ist \(-\Theta=\sum a_i(b_0q-p)\xi_i\in K'P_1\); die Spalten von \(b_0q-p\) sind Spalten von \(l\) zum äußeren Index \(0\). Da die \(\Theta\)-Werte auf \(Y\) null sind und auf \(\Omega\) vollen Rang haben, erhält man \(F^\Omega\subset C\). Umgekehrt ist \(C|_Y=K'|_Y\) durch die Punktzerlegung. Das bestätigt die hier relevante Dimensionsgleichheit. Ein Profil im **generisch bewegten** Rahmen folgt nicht allein daraus, dass Ränge in einem einzelnen Rahmen berechnet wurden; diese stärkere Hinlänglichkeit benutze ich nicht.

**hergeleitet (Prosa)** — Auch (35)–(38) haben die angegebenen Rangvorzeichen. Das Bild der projizierten Störzeilen ist das Bild von \(v\mapsto(\operatorname{pr}v,\operatorname{pr}Tv,\operatorname{pr}Nv)\). Projektion auf seine erste Komponente hat Kern von Dimension \(\delta_{\rm pr}\), nicht notwendig von Dimension null. Die Diagonalen projizieren surjektiv auf die Diagonalen des kleineren Ziels. Eine Basis der projizierten Produktzeilenspanne kann aus den projizierten Produktzeilen selbst gewählt werden. Damit folgt (37). Für (39) sind im beibehaltenen Kanal neun Koszulrelationen und drei unabhängige Relationslifts abzuziehen, also ist der erste Rang \(30-9-3=18\). Die Rechnung ergibt \(R_F(\langle3,2,10\rangle)\le48+\delta_{\rm pr}\); der Schluss \(\delta_{\rm pr}\ge1\) verwendet **zusätzlich** die Untergrenze 49. Dieser \(\operatorname{pr}\) ist nicht \(\operatorname{pr}_H\). Ich benötige weder die externe Untergrenze noch die Vollständigkeit einer Restliste für die folgenden Ausschlüsse.

## Ein zusätzlicher Rangtest vor der Suche nach den Begleitmatrizen

**hergeleitet (Prosa)** — Mein wichtigster Befund ist ein Test, der nur die **gepaarten rechten \(\Omega\)-Zeilen** benötigt. Für ein vollständiges Blocksystem setze
\[
 u_\Omega=\operatorname{rk}\big[(q_\omega,-p_\omega)\big]_{\omega\in\Omega}.
\]
Dann gilt über jedem Körper
\[
 \boxed{u_\Omega\le m-1.} \tag{A}
\]
Bei Gleichheit darf ein Block zur Darstellung des quadratischen Pfades einer \(\Omega\)-Stelle nur beitragen, wenn sein Punkt auf deren Rohgerade liegt. Für \(A_9\) in Charakteristik zwei führt gerade dieser Gleichheitsfall zu einem Widerspruch. Für \(A_{10}\) verwirft schon die Ungleichung den verschobenen GF(7)-Datensatz der Hauptgrundlage.

**hergeleitet (Prosa)** — Zur Herleitung sei \(\pi_i\) Kontraktion mit dem äußeren Koordinatenindex \(i\) auf \(\mathcal V\subset F^3\otimes F^m\). Setze
\[
 A_i=\sum_P P_i\,\operatorname{pr}_P,\qquad
 Bv=(\pi_0v,\pi_0 Tv,\pi_0 Nv).
\]
Aus \(P_0=1\) und \(X_P\subset P\otimes F^m\) folgt \(\pi_i=\pi_0 A_i\). Die \(A_i\) kommutieren mit \(T,N\), ohne dass \(T\) und \(N\) miteinander kommutieren müssten. Ferner hat \(\pi_0\) Rang \(m\): Ihr Bild enthält die \(q_t\), und würden diese einen Eingabevektor \(\xi\ne0\) annihilieren, könnte das aus §3.3 rekonstruierte Verfahren die zweite rechte Eingabezeile in Richtung \(\xi\) nicht verarbeiten. Somit ist \(\dim\ker\pi_0=m-1\).

**hergeleitet (Prosa)** — Setzt man (18) und (24) ein, so erhält man für \(i=1,2\)
\[
 B(A_i-a_{\omega,i}I)z_\omega
   =(0,c_{\omega,i}q_\omega,-c_{\omega,i}p_\omega).
\]
Mindestens ein \(c_{\omega,i}=b_{\omega,i}-a_{\omega,i}b_{\omega,0}\) ist nicht null. Alle gepaarten Zeilen kommen folglich aus \(B(\ker\pi_0)\). Für \(D=\ker B\) ergibt sich sogar
\[
 \dim D\le m-1-u_\Omega,\qquad
 A_{n_\omega}z_\omega\in D,\qquad A_n=\sum_{i=0}^2n_i A_i. \tag{B}
\]
Die letzte Inklusion folgt durch Kontraktion von \(z_\omega,l_\omega,n_\omega^{\rm row}\) mit der Normalen: Alle drei Kontraktionen sind null. Ist \(D=0\), so folgt \(n_\omega(P)\operatorname{pr}_P z_\omega=0\). Wegen der Blockinvarianz gilt dieselbe Trägeraussage für \(Tz_\omega,Nz_\omega\). Das ist die angekündigte Inzidenz. **\(D\) ist nicht der Ergänzungskern \(\mathcal K_{\rm pr}\) aus (35).**

## 1. \(A_9\): Ausschluss der vollständigen Inzidenz

**hergeleitet (Prosa)** — Im Folgenden ist \(2=0\). Schreibe \(P^2=P\otimes P\), aber \(P^{[2]}=(P_0^2,P_1^2,P_2^2)\). Zu einer \(\Omega\)-Geraden \(L=\mathbb P\langle a,b\rangle\) mit Normaler \(n\) gehört der dreidimensionale Raum
\[
 U_L=\langle a^2,\ a\otimes b+b\otimes a,\ b^2\rangle\otimes n^{[2]} .
\]
Das folgt direkt durch Ausmultiplizieren von (19) mit \(q=a\otimes h,\ -p=b\otimes h,\ h=\lambda n^{[2]}\). Hier \(\lambda\ne0\), da sonst die betreffende \(\Theta\)-Zeile null wäre. Alle zehn Geraden sind verschieden. Die neun Koordinaten \(n_i n_j^2\) und \(n_0n_1n_2\) sind zehn verschiedene Monome; voller Rang in (15) bedeutet also, dass keine nichtnullige Kubik auf sämtlichen Normalen verschwindet. Insbesondere sind höchstens vier der zehn Geraden durch einen Punkt konkurrent: Fünf kollineare Normalen würden fünf abhängige Auswertungen auf binären Kubiken liefern.

**hergeleitet (Prosa)** — Ich schließe die folgende Bedingung aus, selbst ohne Spektraltest:
\[
 U_L\ \subset\ \bigoplus_{P\in L}X_P
 \qquad\text{für jede der zehn Geraden }L. \tag{I}
\]
Dazu betrachte auf einer festen Geraden die Projektion des letzten Tensorfaktors modulo \(F n^{[2]}\). Jeder Block \(X_P\) mit \(P\in L\) hat dort Bilddimension null oder eins, weil sein letzter Faktor in \((P^{[2]})^\perp\) liegt. Sei \(k_L\) die Anzahl der Punkte mit Bilddimension eins. Der Rang der gemeinsamen Projektion dieser Blöcke ist **genau** \(\min(5,k_L)\). Tatsächlich kann man auf \(L\) Koordinaten \(P=(s,t,0)\) nehmen, mit entsprechendem dualen Wechsel im Frobeniusfaktor. Der verbleibende letzte Faktor ist modulo \(n^{[2]}\) proportional zu \((t^2,s^2)\). Die Koordinaten von \(P^2\otimes(t^2,s^2)\) spannen alle fünf binären Monome vom Grad vier auf. Die Auswertungsvektoren an bis zu fünf verschiedenen projektiven Punkten sind unabhängig, auch in Charakteristik zwei.

**hergeleitet (Prosa)** — Der Projektionskern auf der Summe der Blöcke auf \(L\) ist in \(U_L\) enthalten und unter (I) gleich \(U_L\). Für \(k_L\le5\) besteht er wegen der Unabhängigkeit der nichtnulligen Bilder aus der direkten Summe der lokalen Kerne. Also gibt es **genau drei verschiedene** Punkte \(P\in L\), für die \(P^2\otimes n^{[2]}\in X_P\). Nennen wir diese drei Punkte für \(L\) markiert. Für \(k_L>5\) kosten die Blöcke auf \(L\) dagegen genau \(3+5=8\) Dimensionen; nennen wir eine solche Gerade eine Ausnahmegerade. Ein eindimensionaler Block kann nur für eine Gerade markiert sein, weil die quadrierten Normalen projektiv verschieden sind. Ein zweidimensionaler Block kann für höchstens vier Geraden markiert sein, nach der Kubikbedingung.

**hergeleitet (Prosa)** — Drei Ausnahmegeraden sind unmöglich: Ihre Blöcke kosten insgesamt mindestens \(3\cdot8-3\cdot2=18>17\), da zwei Geraden sich in nur einem Punkt schneiden. Bei zwei Ausnahmegeraden verbleiben außerhalb ihrer Vereinigung höchstens \(17-(16-2)=3\) Dimensionen. Jede der acht übrigen Geraden benötigt mindestens einen markierten Punkt außerhalb. Drei Dimensionen tragen aber höchstens fünf Markierungen: einen Zweierblock und einen Einerblock oder drei Einerblöcke. Bei einer einzigen Ausnahmegeraden verbleiben außerhalb neun Dimensionen. Jede der neun übrigen Geraden braucht dort mindestens zwei Markierungen. Neun Dimensionen tragen höchstens \(4\cdot4+1=17<18\) Markierungen.

**hergeleitet (Prosa)** — Ohne Ausnahmegerade sind 30 Markierungen nötig. Seien \(b\) die Zahl der Zweierblöcke und \(f\) die Zahl der vierfach markierten Punkte. Die Kapazität beträgt höchstens \((17-2b)+3b+f=17+b+f\), wobei \(b\le8\). Es gilt \(f\le5\): Zwei vierfach markierte Punkte müssen durch eine der zehn Geraden verbunden sein. Andernfalls decken ihre beiden Büschel acht Geraden, und die beiden verbleibenden Geraden gehen ebenfalls durch einen gemeinsamen Punkt. Dual lägen alle Normalen auf der Vereinigung dreier Geraden, entgegen der Kubikbedingung. Drei vierfach markierte Punkte können auch nicht auf derselben der zehn Geraden liegen: Ihre drei Büschel deckten dann schon \(1+3\cdot3=10\) Geraden. Von einem vierfach markierten Punkt aus sind also höchstens vier weitere erreichbar. Für \(f\le4\) ist die Kapazität höchstens 29. Für \(f=5\) sind die zehn Geraden genau die Verbindungslinien der fünf Punkte. Jeder weitere Punkt liegt auf höchstens zwei von ihnen, denn die zugehörigen Kanten müssen disjunkte Endpunktpaare haben. In diesem Fall ist die Kapazität sogar höchstens \(17+2\cdot5=27\). Damit scheidet auch die letzte Möglichkeit für (I) aus.

**hergeleitet (Prosa)** — Aus (B) und dem Ausschluss von (I) folgt für das **volle** \(A_9\)-System
\[
 \boxed{D\ne0,\qquad u_\Omega\le7.} \tag{C}
\]
Bei \(u_\Omega=7\) ist \(D\) eine Gerade. In diesem Fall müssen **alle** Nichtinzidenzen von einem einzigen Vektor \(k\) erzeugt werden: Für jede \(\omega\) gibt es ein \(s_\omega\) mit
\[
 n_\omega(P)\operatorname{pr}_P z_\omega
        =s_\omega\operatorname{pr}_P k\quad\text{für alle }P.
\]
Insbesondere hat für \(s_\omega\ne0\) kein Punkt von \(L_\omega\) eine nichtnullige Komponente von \(k\). Das ist eine Kopplung quer über die Blöcke, keine weitere lokale Rangzahl.

### Ein Teilsystem mit sechs vollständig gekoppelten \(\Omega\)-Stellen

**hergeleitet (Prosa)** — Als untere Grenze für einen Ausschluss durch Weglassen von Spalten gebe ich eine Konstruktion an: Man kann **alle zehn Kubikauswertungen, die direkte Zerlegung, (26), sämtliche Spektraltests und (24) für sechs der zehn \(\Omega\)-Stellen gleichzeitig** erfüllen. Der Körper darf hierzu algebraisch abgeschlossen von Charakteristik zwei sein. Man wähle sechs Geraden, davon drei durch einen gemeinsamen Punkt \(O\), sonst ohne Dreifachkonkurrenz. Auf jeder wähle man drei verschiedene markierte Punkte, bei den ersten drei jeweils einschließlich \(O\); alle anderen Markierungen seien privat. An einem privaten Punkt nimmt man \(F P^2\otimes n_L^{[2]}\), an \(O\) den ganzen Zweierblock \(O^2\otimes (O^{[2]})^\perp\). Das Dimensionsbudget ist \(15+2=17\).

**hergeleitet (Prosa)** — Zur Prüfung der Direktheit verwende man das duale Modell: Ein Funktional auf dem symmetrischen Zeilenraum vor der reinen Relation ist ein Tripel \(Q(X)\) ternärer Quadriken. Annihiliert es die gewählten Blöcke, so verschwindet auf jeder der sechs Geraden \(Q(X)\cdot n_L^{[2]}\) identisch, weil es an drei Punkten verschwindet. An jedem Schnitt zweier Geraden ist dann \(Q(X)\) proportional zu \(X^{[2]}\). Jede der drei Geraden außerhalb des Büschels hat fünf verschiedene Schnittpunkte. Die Quartik \(Q(X)\times X^{[2]}\) verschwindet also identisch auf jeder dieser drei Geraden. Auf jeder gilt \(Q=c_L X^{[2]}\) mit **konstantem** \(c_L\): Die eingeschränkten Koordinatenquadrate sind teilerfremd als Familie, und die Grade stimmen überein. Die Konstanten stimmen an den Schnittpunkten überein. Somit ist \(Q-c_L X^{[2]}\) durch drei verschiedene Geradengleichungen teilbar und daher null. Der Annihilator besteht nur aus der reinen Relation. Das kontrolliert den Rang 17.

**hergeleitet (Prosa)** — Auf jeder der sechs Geraden interpoliere man \((sa+tb)^2\) in der Basis der drei markierten Quadrate. Der Koeffizient eines markierten Punkts ist eine binäre Quadrik mit zwei verschiedenen Nullstellen, nämlich den Parameterwerten der **anderen** beiden Markierungen. Wähle \((1:0)\) außerhalb der Markierungen. Nach Normierung des Koeffizienten bei \(s^2\) auf eins hat die Quadrik die Gestalt \(s^2+T_Pst+N_Pt^2\); die skalare Begleitmatrix hat zwei verschiedene Eigenwerte. Auf den drei Geraden durch \(O\) kann man die Rahmen so wählen, dass die beiden anderen Markierungen immer dieselben beiden Parameterwerte haben. Auf dem Zweierblock bei \(O\) funktionieren daher dieselben **skalaren** \(T_O,N_O\) in allen drei Richtungen. Koeffizientenvergleich liefert (24) auf den sechs Geraden. Jeder private Block wird getroffen, am gemeinsamen Punkt spannen schon zwei der drei projizierten Richtungen den Block. Damit gilt (26).

**hergeleitet (Prosa)** — Die sechs Normalen können dabei kubisch unabhängige Auswertungen haben: Zuerst wählt man die drei kollinearen Normalen, deren Auswertungen unabhängig sind, dann drei allgemeine weitere. Man kann anschließend vier allgemeine Normalen zu einer Auswertungsbasis ergänzen, da sämtliche Punkte der dualen Ebene die Kubikauswertungen aufspannen. Auch der bloße globale Konsistenztest (20) auf zehn Stellen lässt sich behalten. Die ersten sechs \(z_\omega\) sind wegen der privaten Markierungen unabhängig. Die möglichen weiteren \(a^2\otimes n^{[2]}\) mit \(a\cdot n=0\) spannen \(\mathcal V\): Ein annihilierendes \(Q\) müsste überall \(Q(a)\parallel a^{[2]}\) erfüllen, also ein konstantes Vielfaches der reinen Relation sein. Die Rangzuwächse für die Kubiken und für \(z_\omega\) sind damit jeweils nichtleere offene Bedingungen auf der irreduziblen Punkt-Geraden-Inzidenzfläche und können gleichzeitig verlangt werden. Eine affine Karte sowie verschiedene, von den \(Y\)-Punkten getrennte \(a_\omega\) lassen sich durch offene Wahl sicherstellen. Rang zehn der \(z_\omega\) erlaubt lineare Fortsetzungen auf \(\mathcal V\), aber nicht notwendig die Fortsetzung durch die gewählten Blockoperatoren.

**offen** — Damit kann kein Widerspruch allein aus den sechs gekoppelten Spalten und den eben genannten übrigen Tests folgen. Nicht gezeigt ist, dass sechs die *maximale* verträgliche Spaltenzahl ist. Ohne eine Ordnung der Teilsysteme wäre ein „kleinstes lösbares Teilsystem“ ohnehin durch Weglassen von Bedingungen trivial. Das verbleibende Hindernis für den Ausschluss ist die **nichtinzidente** Kopplung (B), schon im Fall \(\dim D=1\); die Konstruktion erfüllt (24) nicht nachweislich auf den vier ergänzten Stellen.

## 2. Welche Starrheit tatsächlich folgt

**hergeleitet (Prosa)** — Über jedem Körper gibt es die orthogonalen Idempotenten \(\operatorname{pr}_P\) mit Summe \(I\). Sie liegen im **Kommutanten** von \(T,N\), nicht notwendig in \(F[T,N]\). Die Punktoperatoren \(A_i\) erzeugen sogar alle diese Idempotenten: Zur Interpolation des Indikators von \(P\) nimmt man für jeden anderen Punkt eine affine Linearform, die dort null und an \(P\) eins ist, und multipliziert sie. Dazu braucht man weder einen trennenden einzelnen Koordinatenwert noch einen unendlichen Körper. Die relevante zusätzliche Struktur ist \(\pi_i=\pi_0A_i\); erst diese Gleichung koppelt die Projektoren an die konkreten \(\Omega\)-Tensoren und liefert (B).

**hergeleitet (Prosa)** — Diagonalisierbarkeit von (23) erzwingt dagegen selbst in Charakteristik zwei keine Kommutativität auf einem Zweierblock. Zum Beispiel haben
\[
 T=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 N=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
nichtnulligen Kommutator. Das charakteristische Polynom der Begleitmatrix ist \(\det(x^2 I-xT+N)=x^4-x^3-1\); in Charakteristik zwei ist seine Ableitung \(x^2\), teilerfremd zum Polynom. Über dem Zerfällungskörper ist die Begleitmatrix diagonalisierbar. Die beiden Operatoren erzeugen sogar die ganze \(2\times2\)-Matrixalgebra, da \(T,I-T\) die Diagonalmatrixeinheiten und ihre Produkte mit \(N\) die Nebendiagonalmatrixeinheiten liefern. Umgekehrt können auf verschiedenen Blöcken identische skalare Operatorpaare stehen; dann trennt \(F[T,N]\) diese Blöcke überhaupt nicht. Beides betrifft die Operatorimplikation, nicht die Existenz vollständiger \(\Omega\)-Daten. Ein Ergebnis aus dem im Auftrag genannten arXiv-Text wird hierfür nicht verwendet.

## 3. \(\delta_H\): Gegenbeispiel zur Invarianz aus der \(Y\)-Struktur allein

**hergeleitet (Prosa)** — Für beide Werte \(j=1,2\) gibt es ein Operatorgegenbeispiel **mit den geometrischen Räumen (21)**, nicht bloß mit einer abstrakten Ebene als Kern. Es erfüllt die direkte Zerlegung und den Spektraltest; es wird keine Erfüllung von (24) auf \(\Omega\) behauptet. Arbeite über einem unendlichen algebraisch abgeschlossenen Körper der Charakteristik zwei. Nimm die reine Relation \(X^{[2]}\), und wähle als gemischte Relationen
\[
 X_0 x_1=X_1^2 h_0,\qquad
 X_0 x_2=X_2^2 h_1\quad\text{(nur bei \(j=2\))}.
\]
Auf der Karte \(X_0=1\) ist die Projektion auf den \(H\)-Anteil auf jeder \(\mathcal V_P\) injektiv: Die \(x_i\) sind durch \(h\) bestimmt.

**hergeleitet (Prosa)** — Diese affinen \(\mathcal V_P\) spannen die ganze \(\mathcal V\). Zum Nachrechnen schreibe man ein annihilierendes Funktional als \((Q,D_1,\ldots,D_j)\), mit einem Quadrikentripel \(Q\) und Linearformen \(D_i\). Nach Einsetzen der \(x_i\) muss
\[
 X_0 Q+D_1(X_1^2,0,0)+D_2(0,X_2^2,0)=B X^{[2]}
\]
gelten, beim ersten Beispiel ohne den \(D_2\)-Term. Denn die linke Seite annihiliert an jedem affinen Punkt die Ebene \((X^{[2]})^\perp\); der zunächst rationale Faktor \(B\) ist wegen des teilerfremden Koordinatentripels eine polynomiale Linearform. Modulo \(X_0\) gibt die dritte Komponente \(B=0\bmod X_0\); die anderen geben \(D_i=0\bmod X_0\). Es verbleibt nur eine konstante Kombination der vorgegebenen Relationen. Dieselbe Rechnung gilt nach Weglassen endlich vieler Punkte. Man kann daher eine Basis aus jeweils verschiedenen \(\mathcal V_P\) wählen und die Basisgeraden als Einerblöcke nehmen.

**hergeleitet (Prosa)** — Nun sei \(T\) auf diesen Basisgeraden diagonal mit paarweise verschiedenen, nichtnulligen Eigenwerten, \(N=0\). Jede Begleitmatrix hat die zwei verschiedenen Eigenwerte \(0,T_P\). Der Projektionskern hat Dimension \(2j\): Vor Projektion gibt es \(18+3j\) symmetrische Koordinaten und \(1+j\) Relationen, nach Projektion 18 Koordinaten und nur die reine Relation. Der Kern enthält **keine einzige** der Basisgeraden. Ein unter \(T\) invarianter Raum wäre aber wegen des einfachen Spektrums die Summe der in ihm enthaltenen Basisgeraden. Folglich \(\delta_H>0\). Der Schluss „direkte geometrische Blockzerlegung und (23) \(\Rightarrow\delta_H=0\)“ ist damit für beide Dimensionen falsch.

**offen** — Für tatsächliche \(A_{10}\)- oder \(A_{11}\)-Daten könnte (24) die Invarianz dennoch erzwingen. Genau diese Zusatzhypothese fehlt dem Gegenbeispiel. Bei \(\delta_H=0\) bleibt die Obergrenze 44 aus (38) gültig; ein unbedingter Abstieg ergibt sich nicht.

## 4. \(A_{10}\), \(L=18\), \(2\ne0\): der GF(7)-Kandidat scheidet aus

**hergeleitet (Prosa)** — Für die **verschobenen** Daten in Anhang A der Hauptgrundlage ist \(u_\Omega\ge10\), im Widerspruch zu (A) mit \(m-1=9\). Damit lassen genau diese lokalen Rahmen keine Y-Zerlegung zu, auch nicht mit größeren Blöcken als in der Frage. Der Test benutzt weder die behauptete Unabhängigkeit der \(\Theta\)-Zeilen noch die Richtigkeit der dortigen Suche nach binären Kernen. Hier ist ein kleiner Rangnachweis direkt aus den angegebenen Zahlen.

**hergeleitet (Prosa)** — Schreibe eine Normale als \((u,v,1)\) und die in der Ausgabe angegebene Verschiebung als \(\tau\). Dann sind \(a=(1,\tau,-u-v\tau)\), \(b=(0,1,-v)\). Aus den \(H\)-Anteilen der gepaarten Zeile kann man, bis auf Vorzeichen und Umordnung, die Zeile \(h\otimes r_i\) mit \(r_i=(1,\tau,v,u+v\tau)\) entnehmen. Es genügen die Stellen \(1,2,3,4,5,6,7,8,10,11\) in der Reihenfolge des Anhangs:
\[
\begin{array}{c|c|c}
i& h & r_i\\\hline
1 &(0,0,1)&(1,2,0,0)\\
2 &(5,3,3)&(1,6,1,6)\\
3 &(5,0,5)&(1,3,2,6)\\
4 &(4,0,3)&(1,5,2,3)\\
5 &(0,3,0)&(1,3,3,2)\\
6 &(5,4,3)&(1,4,4,2)\\
7 &(0,6,0)&(1,6,1,0)\\
8 &(1,0,0)&(1,4,2,4)\\
10&(0,0,3)&(1,1,6,3)\\
11&(0,3,0)&(1,3,1,1)
\end{array}
\]

**hergeleitet (Prosa)** — Sei \(\sum c_i h_i\otimes r_i=0\). In der ersten \(h\)-Komponente kommen nur \(2,3,4,6,8\) vor; schreibe \(a_i=c_i h_{i0}\) für deren Koeffizienten. Die vier \(r_3,r_4,r_6,r_8\) sind unabhängig: Nach Subtraktion von \(r_8\) ergeben die letzten drei Koordinaten \((-1,0,2),(1,0,-1),(0,2,-2)\). Für \(a_2=1\) erzwingt dieselbe Differenzrechnung \(a_3=4,\ a_4=2,\ a_6=4\). In der zweiten \(h\)-Komponente müsste dann \(2r_2+6r_6\) im Spann von \(r_5,r_7,r_{11}\) liegen. Das Funktional \((3,4,1,5)\) annihiliert diese drei, nimmt auf \(2r_2+6r_6\) aber den Wert \(2\cdot2+6\cdot5=6\bmod7\) an. Also ist \(a_2=0\), und alle fünf Koeffizienten der ersten Komponente sind null. Die verbleibenden drei \(r_5,r_7,r_{11}\) sind unabhängig, wie ihre Differenzen zu \(r_{11}\) zeigen; ebenso \(r_1,r_{10}\) in der dritten Komponente. Damit sind die zehn gepaarten Zeilen unabhängig.

**offen** — Das ist kein Ausschluss der Kubik (30) für *alle* Rahmenwahlen und kein Verbot für beliebiges \(\kappa\). Allgemein bleibt für \(d_P\le2\) zuerst \(u_\Omega\le9\) zu prüfen. Bei \(u_\Omega=9\) gilt vollständige Inzidenz nach (B); jede Rohgerade muss dann mindestens drei verschiedene beitragende \(Y\)-Punkte haben, weil die ersten beiden räumlichen Faktoren ihres \(H\)-Pfades die drei binären Quadratrichtungen aufspannen (\(h_\omega\ne0\)). Die strengere Markierungszählung von \(A_9\) überträgt sich nicht unmittelbar: Auf \(L=18\) ist der letzte Faktor nicht die quadrierte Normale. Bei \(u_\Omega<9\) kommt zudem der Nichtinzidenzraum \(D\) wieder in Betracht.

**hergeleitet (Prosa)** — Die angegebenen Dimensions-, Interpolations- und GF(7)-Rechnungen sind oben algebraisch ausgeführt. Nicht ausgeführt wurden eine Computersuche, ein erneuter Lauf der Anhangsskripte, ein Lean-Lauf und eine Prüfung des externen arXiv-Textes.

## Bilanz

| Frage | Ergebnis | Marke | Fehlender Schritt |
|---|---|---|---|
| §3.3, (35)–(39) | Rangrekonstruktion und Mischrangformel stimmen; Eigenbasis über dem verwendeten Körper nötig | **hergeleitet (Prosa)** | Keine automatische Aussage über generische Profilränge eines einzelnen Rahmens |
| 1. \(A_9\), voller Blocktest | Vollständige Inzidenz unmöglich; notwendig \(u_\Omega\le7\), bei Rang sieben nur eine gemeinsame Defektgerade | **hergeleitet (Prosa)** | Nichtinzidente Kopplung ausschließen |
| 1. Verträgliches Teilsystem | Sechs voll gekoppelte Stellen bei zehn unabhängigen Kubikauswertungen, direkter Summe und sämtlichen Spektraltests | **hergeleitet (Prosa)** | Verträglichkeit von sieben bis zehn gekoppelten Stellen |
| 2. Starrheit | Punktprojektoren im Kommutanten; (B) koppelt sie an \(\Omega\); kein allgemeiner Kommutativitätsschluss für \(T,N\) | **hergeleitet (Prosa)** | Zusätzliche Identität auf dem Nichtinzidenzraum |
| 3. \(\delta_H\) | Geometrische \(Y\)-Blöcke mit \(\delta_H>0\) für \(j=1,2\), trotz (23) | **hergeleitet (Prosa)** | Invarianz oder Gegenbeispiel **mit** (24) auf sämtlichen \(\Omega\)-Stellen |
| 4. \(A_{10}\), \(L=18\) | Verschobener GF(7)-Kandidat verletzt \(u_\Omega\le9\), unabhängig von den Blockgrößen | **hergeleitet (Prosa)** | Allgemeine \(\Omega\)-Daten mit Rang höchstens neun, auch bei \(d_P\le2\) |
