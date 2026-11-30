> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 30.11.2026, 15:51
> - Batch: Auftrag openrouter:batch-1796049432-0ucuCy3Bim8pPLbiCh3E, abgegeben 30.11.2026, 15:37, fertig 30.11.2026, 15:48
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 99.646 · Ausgabe 12.228 (davon Denken 8.003) · gesamt 111.874
> - Kosten laut OpenRouter: 0,16 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: xhigh
> - finish_reason: stop

---

**Frage 1 — [bewiesen]** Ja: Im Restfall mit \(|Y|=28\) erzwingen die Brent-Gleichungen ein lineares Matrixbüschel vom Rang höchstens eins, dessen beide möglichen Gestalten \(\dim V_0=2\) widersprechen.  
**Frage 2 — [bewiesen]** Die Gleichheit macht jede \(Y\)-Faser gerade; mit den Syzygie- und Brent-Gleichungen folgt zusätzlich, dass die elf \(\Omega\)-Fasern einelementig sind und die Kerngerade auf ganz \(\Omega\) Vollträger hat.  
**Frage 3 — [bewiesen]** Bei den unten angegebenen Vergleichsverfahren ist \(\dim V_0=0\); der entscheidende Schritt mit einem zweidimensionalen \(V_0\) greift dort nicht.  
**Frage 4 — [bewiesen]** Eine Restsuche entfällt, weil das notwendige Matrixbüschel nicht existieren kann.  
**Frage 5 — [bewiesen]** Beide Fälle lassen sich kurz ausschließen; ich beweise die benötigten Spezialfälle von Satz 1 und Satz 2 direkt aus den Bausteinen von (K3).

### Gemeinsame Brent-Rechnung

**[aus den Dateien]** Ich verwende die Notation aus Datei 1, §1.3, und die Grundtatsachen aus §2. Die folgende Rechnung setzt weder Satz 1 oder Satz 2 noch das Stufenlemma, (A) oder (B) voraus.

**[bewiesen]** Schreibe \(b=b_0\), \(M=K''\), \(U=K'\cap K^\Omega\), und setze
\[
G(u,s)=bu-s,\qquad D=\{(u,s)\in K'\times K':G(u,s)|_Y=0\}.
\]
Dann ist \(\dim D=e=2\dim K'-|Y|\): Das Bild von \(G|_Y\) enthält \(K'|_Y\) sowie \((b_iJ)|_Y\), denn \(a_iJ\subseteq K'\) und \(b_i=ba_i\) auf \(Y\). Nach (T6) ist das Bild ganz \(K^Y\).

**[bewiesen]** Für \(\lambda=(\lambda_1,\lambda_2)\ne0\) schreibe \(\ell=\lambda_1a_1+\lambda_2a_2\), \(c=\lambda_1c_1+\lambda_2c_2\). Für \(h\in D_N\) definiere
\[
F_\lambda(h)=(u_\lambda(h),s_\lambda(h))
=\bigl(\pi(\ell h)-\ell\pi(h)+ch,\ b\pi(\ell h)-(\ell b+c)\pi(h)\bigr).
\]
Die erste Komponente ist \(\kappa(\ell h)+ch-\ell\kappa(h)\), die zweite eine Differenz von Brent-Termen; beide liegen nach (T5) in \(K'\). Ausmultiplizieren ergibt
\[
G F_\lambda(h)=c(\pi(h)+bh),\qquad
c^2v=c\,u_\lambda(v)+\ell G F_\lambda(v)-G F_\lambda(\ell v)
\quad(v\in V_0). \tag{1}
\]
Die erste Identität zeigt \(F_\lambda(h)\in D\). Für die zweite subtrahiert man \(c(\pi(\ell v)+b\ell v)\) von \(c\,u_\lambda(v)+\ell c(\pi(v)+bv)\); dabei liegt \(\ell v\) in \(D_N\). Multiplikation mit \(c\) ist auf \(D_N\) injektiv: Das Tripel \((\ell h,-\lambda_1h,-\lambda_2h)\) ist eine Syzygie mit \(\Theta\)-Bild \(-ch\), also folgt aus \(ch=0\) nach (T7) \(h=0\). Dasselbe gilt für \(c^2\), da punktweise \(c(t)^2h(t)=0\) bereits \(c(t)h(t)=0\) impliziert.

### Frage 2: Was die Faserzählung und die Gleichungen liefern

**[bewiesen]** In (5.1) von Datei 1 trennt (FE) die Fasern in \(Y\)- und \(\Omega\)-Fasern; auf letzteren ist die ganze Form \(\alpha_t\) konstant. In (5.2) zerlegt (T10) \(M\) in \(M_\xi=M\cap K^{T_\xi}\) mit \(d_\xi=\dim M_\xi\). Für (5.3) projiziert man (T8) auf die Faser und erhält \(K^{T_\xi}=M_\xi+bM_\xi\). In (5.4) liefert daher die Konstanz von \(b\) auf einer \(\Omega\)-Faser \(M_\xi=K^{T_\xi}\), unabhängig von Gleichheit. In (5.5) ist der gesamte Spielraum
\[
|Y|-2(r-\dim M)=\sum_{T_\xi\subseteq Y}(2d_\xi-|T_\xi|),
\]
eine Summe nichtnegativer ganzer Zahlen. Bei \(|Y|=28\) hat somit jede \(Y\)-Faser Größe \(2d_\xi\), mit \(\sum d_\xi=14\) über diese Fasern. Die lokale Summe \(M_\xi+bM_\xi\) ist direkt und \(b\) auf \(M_\xi\) injektiv, weil die Summe Dimension \(2d_\xi\) hat. Bei \(|Y|=29\) ist genau eine Faser von Größe \(2d_\xi-1\), alle übrigen haben Größe \(2d_\xi\). Auf jener Faser ist \(\sum d_\xi\) nicht gemeint: Ihr Defekt ist die Summe aus \(\dim\ker(b|_{M_\xi})\) und \(\dim(M_\xi\cap bM_\xi)\), also ist genau einer dieser beiden Beiträge eins.

**[bewiesen]** Schreibe \(Z=\Theta(J^3_0)\). Es gilt \(\Theta(j)=c_1j_1+c_2j_2\) auf Syzygien, also \(Z\subseteq K^\Omega\). Aus \(M=K'\oplus Z\) und \(K^\Omega\subseteq M\) folgt \(K^\Omega=U\oplus Z\). Insbesondere ist \(\dim U=1\) bei elf und \(\dim U=0\) bei zehn \(\Omega\)-Indizes. Bei \(|Y|=28\) liefert die direkte Zerlegung auf \(Y\) zudem **\(D=U\times U\)**: Aus \(bu|_Y=s|_Y\) folgt erst \(s|_Y=0\) und dann \(u|_Y=0\).

**[bewiesen]** In beiden Varianten des Falls 1 gilt \(D_N=V_0+a_1V_0+a_2V_0\). Wähle dazu \(0\ne v\in V_0\) mit kleinstmöglichem letzten Trägerindex. Der Raum der bis zu diesem Index getragenen Vektoren in \(V_0\) ist eindimensional, da man sonst die letzte Koordinate wegkombinieren könnte. Nach (SN2) spannen \(v,a_1v,a_2v\) einen dreidimensionalen Raum mit demselben Trägerbereich. Sein Schnitt mit \(V_0\) ist daher \(Kv\), und die Summe hat Dimension \(2+3-1=4=\dim D_N\). Ferner bildet
\[
(h,k,l)\longmapsto(a_1h+a_2k,-h+a_2l,-k-a_1l)
\]
den Raum \(D_N^3\) auf \(J^3_0\) ab: Das Bild besteht aus Syzygien, und der Kern besteht genau aus \((a_2l,-a_1l,l)\) für \(l\in V_0\). Der Bildrang ist also \(12-2=10\).

**[bewiesen]** Auf jeder \(\Omega\)-Faser gilt \(Z|_{T_\xi}=V_0|_{T_\xi}\). Die Inklusion von links nach rechts folgt aus der gerade bewiesenen Erzeugung und der Konstanz von \(a_i,c_i\) auf der Faser. Umgekehrt hat für ein \(i\) mit \(c_i\ne0\) auf der Faser die elementare Syzygie mit Einträgen \(a_iv,-v\) an den Stellen \(0,i\) das Bild \(-c_iv\). Bei \(|Y|=28\) liefert (1), mit einer Richtung \(c\ne0\) auf der Faser und \(D=U^2\), außerdem \(V_0|_{T_\xi}\subseteq U|_{T_\xi}\). Aus \(K^\Omega=U\oplus Z\) folgt deshalb \(K^{T_\xi}=U|_{T_\xi}\). Damit sind **alle elf \(\Omega\)-Punkte verschieden**, und jeder Erzeuger \(x\ne0\) von \(U\) ist auf ganz \(\Omega\) ungleich null und sonst null. Er gibt die einzige Ausgaberelation \(\sum_{z\in\Omega}x(z)C_z=0\) bis auf Skalierung.

**[bewiesen]** Die Vereinigung der Träger von \(Z\) ist zugleich die Vereinigung der \(\Omega\)-Träger von \(V_0\); sie umfasst bei \(|Y|=28\) mindestens zehn Indizes, weil \(\dim Z=10\). Das ist keine Vollträgeraussage für jeden einzelnen Vektor. Bei \(|Y|=29\) ist \(Z=K^\Omega\), also werden alle zehn Indizes getroffen. Ohne die Gleichheit erhält man dort zunächst nur \(|T_\xi|\le2\) auf \(\Omega\): Ist \(D=K(u,s)\), so liegt nach (1) \(V_0|_{T_\xi}\) im Spann der Einschränkungen von \(u,s\), und hier gilt \(Z|_{T_\xi}=K^{T_\xi}\). Keine dieser Herleitungen verwendet Satz 2.

### Frage 1: Ausschluss bei \(|Y|=28\)

**[bewiesen]** Wir können \(b(z)\) für die elf Indizes \(z\in\Omega\) paarweise verschieden machen. Bezeichne die beiden Koeffizientenspalten von \(\alpha_z\) mit \(A_z,B_z\). Für zwei verschiedene \(\Omega\)-Indizes ist
\[
(s^\top A_z)(s^\top B_{z'})-(s^\top A_{z'})(s^\top B_z)
\]
kein Nullpolynom. Andernfalls wären die Werte der beiden surjektiven Abbildungen \(s\mapsto(s^\top A_z,s^\top B_z)\) und der entsprechenden Abbildung für \(z'\) stets abhängig. Wählt man zwei Urbilder einer Basis für die erste Abbildung, so erzwingt ihre Summe denselben Proportionalitätsfaktor auf beiden Basisvektoren. Addition eines Kernvektors zu jedem der beiden Urbilder zeigt, dass die zweite Abbildung auf diesem Kern verschwindet. Die Formen wären also proportional, nach (SC) gleich, entgegen den verschiedenen Fasern.

**[bewiesen]** Wähle \(s\) so, dass alle diese Polynome und alle \(s^\top A_t\) nicht verschwinden; ihr Produkt ist nicht null und \(K\) ist unendlich. Ergänze \(s\) zur ersten Spalte von \(S\in\mathrm{GL}_3(K)\), ersetze \(\alpha_t(A)\) durch \(\alpha_t(SA)\), die Ausgaben durch \(S^{-1}C_t\), und skaliere erneut mit \(\gamma(t)=s^\top A_t\) auf (SC). Die neuen \(b(z)\) sind die Quotienten \(s^\top B_z/\gamma(z)\). Der Faserverband bleibt gleich, da die ersten Spalten nur gemeinsam invertierbar transformiert und einzeln normiert werden. Ränge, (FE) und (SN2) bleiben erhalten; bei (SN2) sind dies ein invertierbarer Basiswechsel der drei Vektoren und eine gemeinsame invertierbare Diagonalskalierung. Genauer: \(J\) bleibt gleich, \(P_1:=\langle1,a_1,a_2\rangle\) wird \(\gamma^{-1}P_1\), und \(K'\) wird \(\gamma^{-1}K'\). Also wird \(M=P_1K'\) zu \(\gamma^{-2}M\); aus den Definitionen mittels \(P_1h\subseteq J\) bzw. \(P_1h\subseteq D_N\) werden \(D_N,V_0\) zu \(\gamma D_N,\gamma^2 V_0\). Die Syzygiedimension bleibt gleich, da \(JP_1\) zu \(\gamma^{-1}JP_1\) wird. Damit gelten alle oben verwendeten Voraussetzungen auch nach diesem Wechsel.

**[bewiesen]** Schreibe nun \(F_i(h)=(R_i(h)x,S_i(h)x)\) für die beiden Koordinatenrichtungen; das ist möglich wegen \(D=U^2\). Für die linearen Abbildungen \(R=(R_1,R_2),S=(S_1,S_2):D_N\to K^2\) ergibt (1) an jedem \(z\in\Omega\):
\[
(b(z)R-S)(h)=
\frac{(\pi(h)+bh)(z)}{x(z)}\, (c_1(z),c_2(z)).
\]
Also hat \(XR-S\) bei elf verschiedenen \(X=b(z)\) Rang höchstens eins. Seine \(2\times2\)-Minoren haben Grad höchstens zwei und verschwinden daher identisch. Ihre Leit- und konstanten Koeffizienten zeigen \(\operatorname{rk}R,\operatorname{rk}S\le1\). Sind beide nicht null, schreibe sie als \(u f\) und \(w g\) mit Spalten \(u,w\) und Linearformen \(f,g\). Wären sowohl \(u,w\) als auch \(f,g\) unabhängig, hätte \(R-S\) Rang zwei. Folglich haben \(R,S\) entweder gemeinsam Bild in einer Geraden oder faktorisieren beide über dieselbe Linearform; ist eine Abbildung null, gilt die erste Alternative.

**[bewiesen]** In der ersten Alternative wähle \(\lambda\ne0\), das die Bildgerade annihiliert. Dann ist \(F_\lambda=0\) auf \(D_N\), und (1) mit der Injektivität von \(c^2\) ergibt \(V_0=0\). In der zweiten Alternative sei \(f\) die gemeinsame Linearform. Wähle \(0\ne v\in V_0\cap\ker f\) und danach \(\lambda\ne0\) mit \(\lambda_1f(a_1v)+\lambda_2f(a_2v)=0\). Dann verschwinden \(F_\lambda(v)\) und \(F_\lambda(\ell v)\). Wieder ergibt (1) \(v=0\), ein Widerspruch. Das beantwortet auch Frage 4.

### Frage 3: Gegenproben

**[aus den Dateien]** Datei 3, §2.2, nennt Vergleichsverfahren mit \(e=0\) für \(m=3,7\); Datei 4, §6.2, nennt eines für \(m=5\).

**[bewiesen]** Für \(m=8\) kann man als Gegenprobe die Verfahren für \(3\) und \(5\) nebeneinander auf die beiden Spaltenblöcke von \(B\) anwenden, mit Ausgaben im jeweiligen Block. Das gibt Länge \(15+25=40\) und addiert \(e=\sum_t\operatorname{rk}\alpha_t-6m\). Somit haben die drei Vergleichsverfahren bei \((m,r)=(3,15),(7,35),(8,40)\) jeweils \(e=0\), mit \((\dim K',|Y|,|\Omega|)=(6,12,3),(14,28,7),(16,32,8)\). Nach (K3) ist in jedem Fall \(\dim V_0=0\); insbesondere kann man im letzten Beweisschritt kein \(0\ne v\in V_0\cap\ker f\) wählen.

### Frage 5: Die beiden anderen Fälle

**[bewiesen]** **Fall 2a, direkter Spezialfall von Satz 1.** (K2) und (K3) geben \(30\le |Y|\le30\), also \(D=0\). Für \(h\in D_N\) folgt aus (1) in beiden Koordinatenrichtungen \(\pi(h)=-bh\) auf \(\Omega\). Für eine Syzygie \((h_0,h_1,h_2)\in D_N^3\) ergibt die Addition von \(u_1(h_1)=u_2(h_2)=0\) die Gleichung \(\Theta(h)=\sum_i a_i\pi(h_i)\). Diese Summe verschwindet auf \(\Omega\) wegen \(\pi(h_i)=-bh_i\) und der Syzygie; auf \(Y\) verschwindet \(\Theta(h)\) ohnehin. Nach (T7) ist das Tripel null. Damit ist die Summenabbildung \(D_N^3\to J\) injektiv, unmöglich bei \(9>8\).

**[bewiesen]** **\(|Y|=29\), direkter Spezialfall von Satz 2.** Hier ist \(\dim D=1\). Ist \(G(D)=0\), so gibt (1) wegen der Injektivität von \(c^2\) bereits \(\dim V_0\le1\). Andernfalls gibt es \(z\in\Omega\), an dem die Auswertung von \(G\) auf \(D\) nicht null, also injektiv ist. Wähle \(\lambda\ne0\) mit \(c(z)=0\). Die erste Identität in (1) erzwingt dann \(F_\lambda(h)=0\) für jedes \(h\in D_N\). Die zweite ergibt \(V_0=0\). Beides widerspricht \(\dim V_0=2\).

**[bewiesen]** Fall 2b scheitert bereits an (K), wie in Datei 1, §13.2. Damit schließen der Rahmen aus Glied 1 und (T13) Länge 39 über unendlichen Körpern aus; (T14) überträgt die untere Schranke auf alle Körper. Mit der angegebenen oberen Schranke folgt \(R_K(\langle3,2,8\rangle)=40\).
