> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 30.11.2026, 08:12
> - Batch: Auftrag openrouter:batch-1796022217-0ApLOrrwlD2KHHHHgwOH, abgegeben 30.11.2026, 08:03, fertig 30.11.2026, 08:09
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 104.649 · Ausgabe 13.357 (davon Denken 9.145) · gesamt 118.006
> - Kosten laut OpenRouter: 0,69 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**Frage 1 — [bewiesen]** (M0) und (M1) gelten unter (SC) allein; (M2) ist über \(\mathbb Q\) selbst mit (SN2), (FE) und \(K'=J P_1\) falsch.  
**Frage 2 — [bewiesen]** Der entscheidende Schritt ist \(a_l\Theta(J^3_0)\subseteq K''\) für **jede** Syzygie, nicht nur für solche im Bild der Koszul-Abbildung.  
**Frage 3 — [bewiesen]** Das Stufenlemma und die beiden Hauptaussagen von 2.2 folgen; im Zusatz zur \(6e\)-Schranke steht ein Vorzeichenfehler, und die Anwendung auf 2b übersieht den Modulabschluss.  
**Frage 4 — [bewiesen]** Mit den angegebenen Yang- und Rahmenaussagen folgt die Schranke für alle \(k\ge2\); bei \(8/39\) bleibt nach Satz 2 nur Fall 1 mit \(e=2\), nicht Fall 2b.

### 1. Modulabschluss und Rang-2-Träger

**[aus den Dateien]** Die verwendeten Brent-Identitäten stehen in Datei 2, G2–G4, die Zerlegung \(K^r=K''+b_0K'\) in B1. Insbesondere bilden die \(W(b_iq_k)\) die Standardbasis des Ausgaberaums, \(\dim K'=r-3m\), \(a_0=1\) und \(JP_1\subseteq K'\).

**[bewiesen]** Schreibe \(p=\dim K'\) und setze ausdrücklich
\[
g=p-\dim(JP_1)=\dim Q-\operatorname{rk}L.
\]
Die zweite Gleichheit gilt, weil \((JP_1)/J=\operatorname{im}L\). Für \(j=(j_0,j_1,j_2)\in J^3_0\) und **jedes** \(l=0,1,2\) gilt
\[
 a_l\Theta(j)=\sum_{i=0}^2(a_l b_i-a_i b_l)j_i .
 \tag{1}
\]
Denn der abgezogene Term ist \(b_l\sum_i a_i j_i=0\). Jeder Summand liegt in \(K''\): Für \(h\in J\) ist
\[
 (a_l b_i-a_i b_l)h
 =a_i(a_l\pi(h)-b_lh)-a_l(a_i\pi(h)-b_ih)\in K''.
\]
Beide Klammern liegen nach Brent in \(K'\). Insbesondere liefert \(l=0\) die Inklusion \(\Theta(J^3_0)\subseteq K''\).

**[bewiesen]** Die Abbildung \(j\mapsto W(\Theta(j))\) ist sogar auf \(J^3\) injektiv: Die Koeffizienten der drei \(j_i\) in der Basis \(q_k\) sind gerade die Einträge der Ausgabematrix. Ferner ist \(\dim J^3_0=3m-\dim(JP_1)\) nach dem Rangsatz. Folglich
\[
 K'\oplus\Theta(J^3_0)\subseteq K'',\qquad
 \operatorname{codim}_{K''}\bigl(K'\oplus\Theta(J^3_0)\bigr)=\delta-g.
\]
Also \(\delta\ge g\ge0\). **Schon bei \(\delta=g\) ist \(K''\) ein Modul:** Auf dem ersten Summanden gilt \(a_lK'\subseteq K''\) per Definition, auf dem zweiten gilt (1). Bei \(\delta=0\) ist zwingend \(g=0\), also zugleich \(K'=JP_1\) und \(M=K''\). Das beweist (M0).

**[bewiesen]** Für (M1) ohne (FE) braucht man nicht anzunehmen, dass \(b_0\) auf Rang-2-Fasern konstant ist. Bei \(\delta=0\) ist \(M=\mathcal A J=K''\), weil \(K'=JP_1\). Für \(i=1,2\) gilt
\[
 c_iJ\subseteq M,\qquad c_i\pi(J)\subseteq M.
\]
Die erste Inklusion ist die obige Minorenrechnung mit \(l=0\); die zweite folgt aus \(c_i\pi(h)=b_i\pi(h)-a_i(b_0\pi(h))\) und Brent. Da alle Multiplikationen vertauschen, folgt aus der ersten Inklusion \(c_i M\subseteq M\). Nun ist \(\kappa(h)=\pi(h)-b_0h\in K'\), also auch \(c_i b_0 J\subseteq M\) und durch Multiplikation mit \(\mathcal A\) sogar \(c_i b_0 M\subseteq M\). Aus \(K^r=M+b_0 K'\) folgt \(c_iK^r\subseteq M\). Die Träger von \(c_1,c_2\) überdecken genau \(\Omega\); somit
\[
 K^\Omega=c_1K^r+c_2K^r\subseteq K''.
\]
Die Surjektion \(\psi:K'\to K^r/K'',\ x\mapsto[b_0x]\), hat Kerndimension \(\delta\), ist also jetzt injektiv. Für \(x\in K'\cap K^\Omega\) ist aber \(b_0x\in K^\Omega\subseteq K''\), also \(x=0\).

**[bewiesen]** Eine quantitative Teilfassung: Unter (FE) und \(\eta=0\) gilt sogar \(d_1\le\delta\). Auf jeder \(\Omega\)-Faser ist \(b_0\) konstant; Projektion von \(K^r=M+b_0M\) auf diese Faser durch ihren polynomialen Indikator ergibt \(K^{T_\xi}=M_\xi\) (Interpolation: Datei 2, G7). Also wieder \(K^\Omega\subseteq K''\) und \(K'\cap K^\Omega\subseteq\ker\psi\).

### 2. Explizite Gegenprobe zu (M2)

**[bewiesen]** Hier ist ein Verfahren mit \((m,r,\delta,d_1)=(1,6,1,2)\). Schreibe \(X=SA\), wobei \(S\) die dritte Zeile durch die Summe der ersten und dritten ersetzt und die anderen unverändert lässt. Wir berechnen \(XB\); alle unten genannten Ausgabevektoren sind am Ende mit \(S^{-1}\) zu multiplizieren. Schreibe \(B=(u,v)^T\).

Für \(t=1,2,3,4\) sei \(L_t(Z)=\prod_{s\ne t}(Z-s)/(t-s)\) das Lagrange-Polynom dieser vier Stellen, \(l_j=[Z^j]L_t\). Benutze die Terme
\[
 \alpha_t=l_0X_{00}+l_1X_{10}+l_2X_{01}+l_3X_{11},\quad
 \beta_t=u+t^2v,\quad C_t=(1,t,0)^T .
\]
Sie berechnen die ersten beiden Zeilen, denn für \(0\le j,h\le3\) gilt \(\sum_t t^h[Z^j]L_t=[Z^j]Z^h\). Die letzten beiden Terme sind
\[
 \alpha_\pm=X_{20}\pm X_{21},\qquad \beta_\pm=(u\pm v)/2,\qquad C_\pm=(0,0,1)^T.
\]
Ihre Summe berechnet die dritte Zeile. Für (SC) teile jede der ersten vier Formen durch \(L_t(0)\ne0\) und multipliziere ihren Ausgabevektor damit; die letzten beiden sind schon skaliert.

**[bewiesen]** Genau die ersten vier Indizes bilden \(\Omega\): Die Koeffizienten von \(L_t/L_t(0)\) sind \(1,-s_1,s_2,-s_3\), mit den elementarsymmetrischen Funktionen der drei positiven Zahlen \(1/s\), \(s\ne t\). Die relevante Determinante ist \(s_1s_2-s_3>0\). Ihre \(a\)-Punkte sind \((1/t-\sum_s1/s,0)\), paarweise verschieden; die letzten beiden haben den Punkt \((0,1)\). Damit gilt (FE). Auch (SN2) gilt: Für \(B\ne0\) sind mindestens drei der ersten vier \(\beta_t(B)\) und mindestens einer der letzten beiden Werte ungleich null; die zugehörigen Punkte liegen nicht auf einer Geraden.

**[bewiesen]** Der Ausgabekern zerfällt nach den beiden Blöcken in Räume der Dimensionen \(2,1\), da die Ausgabebilder vor \(S^{-1}\) die Koordinatenebene und die dritte Achse sind. Auf dem ersten Block ist der Kern \(\langle q,a_1q\rangle\), mit \(q(t)=t^2\): Beide Vektoren liegen nach Brent im Blockkern und sind unabhängig. Sein \(P_1\)-Produkt hat Dimension drei, da \(a_2=0\) und \(a_1\) vier verschiedene Werte hat. Auf dem letzten Block bleibt die Kerngerade unverändert. Somit \(\dim K''=3+1=4\), aber \(d_1=2\): **\(2d_1=4>3=3\delta\)**. Auch \(K'=JP_1\), denn \(a_2q\) isoliert die Kerngerade des letzten Blocks. Das Beispiel beansprucht keine Widerlegung unter \(r<5m\).

### 3. Prüfung von Datei 1, Abschnitte 2.1 und 2.2

**[bewiesen] Stufenlemma — folgt.** Schritte 1–2 sind der Rangsatz für \(\psi\) und das Urbild des \(\eta_1\)-dimensionalen Unterraums \(K''P_1/K''\). Schritt 3 benutzt nur eine obere Schranke für den Projektionsrang; der Projektionskern hat genau Dimension \(d_1\). In der beschädigten Zeile ist der Definitionsbereich \(h\in J\cap a_1^{-1}J\) einzusetzen (Datei 2, A3–A5). Dort sind \(u,t\in K'\) und \(G(F(h))=b_0u-t=c_1(\pi(h)+b_0h)\), also null auf \(Y\). Für die zusätzliche Bedingung \(u\in U_1\) gilt tatsächlich
\[
 b_0u=t+2c_1\pi(h)-c_1\kappa(h)\in K''P_1:
\]
\(c_1\pi(h)\in K''\) nach Brent, \(c_1\kappa(h)\in(c_1J)P_1\) nach \(K'=JP_1\). Schritt 4 folgt aus Datei 2, A6–A9: \(v,a_1v\) liegen im Definitionsbereich, \(H_1=c_1\operatorname{pr}_1+a_1G\), und \(c_1^2v=H_1F(v)-GF(a_1v)\). Die Injektivität folgt aus \(c_1^2v=0\Rightarrow c_1v=0\Rightarrow\Theta(a_1v,-v,0)=0\Rightarrow v=0\).

**[bewiesen] Satz 1 — Hauptfassung folgt, Zusatz knapp begründet mit Vorzeichenkorrektur.** Datei 2, A1–A5, gibt \(\dim D=e\) und \(F_i(h)=(u_i,t_i)\in D\) für \(h\in D_N=f_0(N)\), mit \(G F_i(h)=c_i(\pi(h)+b_0h)\). Für eine Syzygie \(j=(h_0,h_1,h_2)\in D_N^3\) lautet die Addition richtig
\[
 \Theta(j)=\sum_{k=0}^2a_k\pi(h_k)+u_1(h_1)+u_2(h_2),
\]
**nicht minus** wie im Zusatz. Verschwinden alle sechs \(F_i(h_k)\), so gilt auf \(\Omega\) wegen mindestens eines nichtverschwindenden \(c_i\) jeweils \(\pi(h_k)=-b_0h_k\). Die rechte Seite verschwindet dort durch die Syzygie, auf \(Y\) verschwindet \(\Theta(j)=c_1h_1+c_2h_2\) ohnehin. Also \(j=0\). Damit ist \(j\mapsto(F_i(h_k))_{i,k}\) injektiv nach \(D^6\), was den \(6e\)-Zusatz ohne unbenannte \(L_\nu\) beweist. Bei \(e=0\) ist die Syzygie null, also \(3\dim D_N\le m\). Für allgemeines \(n\) bei \(e_n=0\) läuft dieselbe Addition über \(i=1,\ldots,n-1\); auf \(\Omega\) genügt wieder ein \(c_i\ne0\) (Definitionen: Datei 2, §5).

**[bewiesen] Satz 2 — folgt, auch in Charakteristik zwei.** Ist \(G(D)=0\), reduziert sich A6 auf \(c_1^2v=c_1u_1(v)\), also \(\dim V_0\le e\). Andernfalls wähle \(z_0\) mit nichtverschwindendem Auswertungsfunktional auf \(G(D)\). Die in Datei 1 gewählte Richtung \(\lambda\ne0\) erfüllt \(c_\ell(z_0)=0\). Die richtungsabhängige A6-Identität folgt durch Einsetzen von \(\ell,c_\ell,b_\ell\) (Datei 2, A-Z2); die Injektivität folgt aus dem Tripel \((\ell h,-\lambda_1h,-\lambda_2h)\) wie oben. Auf \(\ker(F_\ell|_{V_0})\) ist daher \(v\mapsto c_\ell^2v=-GF_\ell(\ell v)\) injektiv in den Auswertungskern von \(G(D)\), der Dimension höchstens \(e-1\) hat. Der Rang von \(F_\ell|_{V_0}\) ist höchstens \(e\); Addition gibt \(2e-1\).

**[bewiesen] Zur Anwendung:** Ein *positiver* Stufenzuwachs in 2b folgt nicht; (1) schließt ihn bei \(\delta=0\) aus. Die Abgrenzung eines Ausnahmeraums über das Symbol \(G\) ist ohne dessen explizite Definition in den Anlagen nicht als eigenständiger Definitionsverweis beurteilbar und für diesen Schluss unnötig. Bei \(8/39\) bedeutet „eindeutiger Vektor \(w\)“ außerdem nur eine eindeutige **Gerade** (vgl. Datei 5, K-23).

### 4. Restfallrechnung

**[aus den Dateien]** Verwendet werden der Normalisierungsrahmen und Yangs Längenschranke (Datei 4, §1.4, Glied 1 und Endsatz), ferner (★) ebendort, Glied 3b, und Datei 5, K-13 bis K-17. Der Rahmen darf nach Körpererweiterung angewandt werden: Yang gibt bereits \(r'\ge\lceil(24m+2)/5\rceil=24k+15\), sodass bei der zu prüfenden Länge keine Nullform gestrichen werden kann.

**[bewiesen]** Setze \(L_0=\operatorname{rk}L,\ H_0=\operatorname{rk}H,\ n_0=m-H_0,\ s=\dim V_0\). Es ist \(q=4k+3\), und (G) gibt \(H_0\le L_0-2k\le2k+3\). Also \(n_0\ge3k\), und K-17 gibt \(L_0+2\le2H_0\), somit \(L_0\ge4k+2\). K-16 gibt \(s\ge n_0-(2H_0-L_0)\), K-13 für \(s>0\) gibt \(s\le n_0-2\). Das ergibt genau:
\[
\begin{array}{c|cccc|c}
 & L_0&H_0&n_0&s&\delta\\\hline
1&4k+2&2k+2&3k+1&3k-1&1\\
2a&4k+3&2k+3&3k&3k-3&0\\
2b&4k+3&2k+3&3k&3k-2&0
\end{array}
\]
Die letzte Spalte folgt aus \(q-L_0\le\delta\le3p+n_0-6m\), links nach (1), rechts nach (★), mit \(p=9k+6\).

**[bewiesen]** In **allen drei** Zeilen ist \(\delta=g\), also \(\eta=0\). In Fall 1 folgt unter (FE) aus (B) und (A) \(3k-1\le2e\le4\), unmöglich für \(k\ge2\). In beiden Fällen 2 folgt \(e=0\) aus (B) und \(e=\dim D\ge0\); Satz 1 verlangte \(9k\le5k+3\), falsch schon für \(k=1\). Damit folgt die gefragte Rangschranke für \(k\ge2\).

**[bewiesen]** Bei \(k=1\) bleibt Fall 1: \(s=2,\ \delta=1,\ \eta=0\). Aus (A),(B) allein ergibt sich hier \(e\in\{1,2\}\); erst Satz 2 streicht \(e=1\). Für \(e=2\) sind \(|Y|=28,\ |\Omega|=11\). Unter (FE) liegt \(K^\Omega\subseteq K''\), also \(\dim K''|_Y=25-11=14\); wegen \(K''=K'\oplus\Theta(J^3_0)\) und \(\Theta(J^3_0)|_Y=0\) folgt \(d_1=15-14=1\). Das ist ein verbleibender **notwendiger Datensatz**, kein Verfahren und kein Beweis für Rang \(40\).
