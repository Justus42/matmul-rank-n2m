> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.3-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 18.12.2026, 15:24
> - Batch: Auftrag openrouter:batch-1797601988-i6PRR1qS2F9gSa7QNnat, abgegeben 18.12.2026, 14:53, fertig 18.12.2026, 15:01
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 1.201 · Ausgabe 20.241 (davon Denken 11.755) · gesamt 21.442
> - Kosten laut OpenRouter: 0,41 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

# Der zweite Term beim Rang der Matrixmultiplikation

## 1. Kurztabelle

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Die homogene Polynomkonstruktion hat einen Zuschlag der Größenordnung \(m^{1-1/(np-1)}\). | übernommen (Hintergrund 1), hergeleitet | – |
| Innerhalb eines Modells mit skalarer Multiplikation in einem Funktionenkörper und gewöhnlichen Derivationen ist dieser Exponent optimal. | hergeleitet | Übertragung auf allgemeinere Algebren und Zerlegungen |
| Auch bei unterschiedlichen Auswertungspunkten für jede Eingabe- und Ausgabezeile gibt es unter einer präzisen Nichtentartungsbedingung einen Zuschlag von mindestens \(\Omega(\sqrt m)\). | hergeleitet | Entfernung der Strukturbedingung |
| Insbesondere scheiden \(O(1)\), \(O(\log m)\) und \(O(m^\varepsilon)\) für \(\varepsilon<1/2\) in diesem erweiterten Auswertungsmodell aus. | hergeleitet | Übertragung auf beliebige Rangzerlegungen |
| Ein kleinerer zweiter Term für den uneingeschränkten Tensorrang von \(\langle4,2,m\rangle\) oder \(\langle3,3,m\rangle\). | offen | Neue Konstruktion oder allgemeine Untergrenze |

**Hergeleitet.** Das wesentliche Hindernis ist stärker als die bloße Notwendigkeit vieler verschiedener linker Richtungen. Bei nahezu dimensionsoptimaler Auswertung müsste man auf einem endlichdimensionalen Raum gleichzeitig mehrere partielle Ableitungen durch Kommutatoren mit diagonalisierbaren Matrizen darstellen. Die dabei unvermeidlichen Rangfehler haben bereits für zwei unabhängige Ableitungsrichtungen zusammen die Größenordnung mindestens \(\sqrt m\).

**Offen.** Ich erhalte keine kleinere obere Schranke für den uneingeschränkten Tensorrang. Der folgende Bericht konzentriert sich deshalb auf die genaue Reichweite dieses Hindernisses.

---

## 2. Ausgangskonstruktion und ihre Termzählung

**Übernommen (Hintergrund 1).** Setze

\[
t=np,\qquad h=t-1,\qquad
N_d=\binom{d+h}{h}.
\]

Die \(p\) Eingabezeilen werden als Elemente von \(P_d\) aufgefasst. Für

\[
a=\sum_{i,k}A_{ik}X_{ik},
\qquad
D_i(f)=\sum_k\partial_{ik}f_k
\]

gilt

\[
(AB)_i=D_i(af)-aD_i(f).
\]

**Hergeleitet.** Die beiden Summanden haben folgende Kosten:

| Teiloperation | Anzahl bilinearer Multiplikationen |
|---|---:|
| \(af_k\), für alle \(k\) | \(pN_{d+1}\) |
| \(aD_i(f)\), für alle \(i\) | \(nN_d\) |
| Ableitungen, Interpolation, Addition | \(0\) |
| **Summe** | **\(pN_{d+1}+nN_d\)** |

Für \(m=N_d\) ist der Zuschlag somit exakt

\[
\begin{aligned}
e_d
&=p(N_{d+1}-N_d)\\
&=p\binom{d+h}{h-1}\\
&=\frac{ph}{d+1}N_d.
\end{aligned}
\]

Insbesondere

\[
e_d\sim
\frac{ph}{(h!)^{1/h}}m^{1-1/h}.
\]

**Hergeleitet.** Für die beiden besonders interessanten Formate ergibt sich:

| Format | \(h\) | Termzahl für \(m=N_d\) | Zuschlag |
|---|---:|---:|---:|
| \(\langle4,2,m\rangle\) | \(7\) | \(6m+\frac{14m}{d+1}\) | \(\Theta(m^{6/7})\) |
| \(\langle3,3,m\rangle\) | \(8\) | \(6m+\frac{24m}{d+1}\) | \(\Theta(m^{7/8})\) |

Für allgemeines \(m\) genügt Auffüllen auf das nächste \(N_d\), ohne den Exponenten zu verändern.

---

## 3. Erstes Hindernis: Derivationen erzwingen die volle Variablenzahl

### 3.1 Algebraische Unabhängigkeit

**Hergeleitet.** Betrachte zunächst folgende allgemeine Variante der Konstruktion.

- \(K\) sei algebraisch abgeschlossen.
- \(F/K\) sei eine Körpererweiterung.
- \(a_0,\ldots,a_h\in F\) seien die Koeffizienten des skalaren Multiplikators.
- Es gebe \(K\)-Derivationen \(\partial_0,\ldots,\partial_h\) von \(F\) mit
  \[
  \partial_i(a_j)=\delta_{ij}.
  \]

Dann sind \(a_0,\ldots,a_h\) algebraisch unabhängig über \(K\).

**Hergeleitet.** Andernfalls wähle eine nichttriviale Polynomrelation kleinsten Gesamtgrades,

\[
P(a_0,\ldots,a_h)=0.
\]

Anwendung von \(\partial_i\) liefert

\[
(\partial_{Z_i}P)(a_0,\ldots,a_h)=0.
\]

Wegen der Minimalität müssen alle formalen partiellen Ableitungen von \(P\) identisch verschwinden.

In Charakteristik null ist das für ein nichtkonstantes Polynom unmöglich. In Charakteristik \(\ell>0\) folgt wegen der algebraischen Abgeschlossenheit

\[
P=Q^\ell.
\]

Da \(F\) ein Körper ist, wäre dann auch \(Q(a_0,\ldots,a_h)=0\), im Widerspruch zur Minimalität.

**Hergeleitet.** Nach projektiver Normierung sind daher

\[
x_j=\frac{a_j}{a_0},
\qquad 1\le j\le h,
\]

algebraisch unabhängig. Insbesondere hat jeder solche projektiv normierte Funktionenkörper Transzendenzgrad mindestens \(np-1\).

**Hergeleitet.** Die Forderung, dass der Multiplikator nur für generische Matrizen \(A\) funktionieren müsse, hilft innerhalb dieses Modells nicht: Die gewünschte Identität ist linear in den \(A_{ik}\). Gültigkeit auf einer Zariski-dichten Menge impliziert die entsprechenden Koeffizientenidentitäten.

### 3.2 Eine isoperimetrische Untergrenze für den Produktraum

**Hergeleitet.** Es gilt die folgende allgemeinere Aussage, unabhängig davon, ob die Derivationen tatsächlich verwendet werden.

Seien \(x_1,\ldots,x_h\) algebraisch unabhängig in einem Körper \(F\), und sei \(W\subset F\) ein \(m\)-dimensionaler \(K\)-Unterraum. Dann

\[
\boxed{
\dim_K(W+x_1W+\cdots+x_hW)
\ \ge\
m+m^{1-1/h}.
}
\tag{1}
\]

**Hergeleitet.** Betrachte den von \(W\) aufgespannten Vektorraum über \(K(x_1,\ldots,x_h)\). Nach Basiswahl und Multiplikation mit einem gemeinsamen Nenner können wir \(W\) als Unterraum von

\[
K[x_1,\ldots,x_h]^s
\]

auffassen, ohne die fraglichen Dimensionen zu verändern.

Wähle eine mit Monommultiplikation verträgliche Modulmonomordnung und eine gestaffelte Basis von \(W\). Die Menge ihrer Leitmonome sei

\[
S\subset\mathbb N^h\times\{1,\ldots,s\},
\qquad |S|=m.
\]

Dann enthält die Menge möglicher Leitmonome des Produktraums mindestens

\[
S\cup(S+e_1)\cup\cdots\cup(S+e_h).
\]

Für jede Koordinatenrichtung \(j\) liefert jede nichtleere Faser von \(S\) mindestens ein neues Monom beim Verschieben um \(e_j\). Mit \(\pi_j\) als Projektion unter Weglassen der \(j\)-ten Koordinate folgt

\[
\left|
S\cup\bigcup_j(S+e_j)
\right|
\ge m+\max_j|\pi_j S|.
\]

**Übernommen (Loomis–Whitney-Ungleichung; Loomis–Whitney, 1949).** Für eine endliche Teilmenge des \(h\)-dimensionalen Gitters gilt

\[
|S|^{h-1}\le\prod_{j=1}^h|\pi_jS|.
\]

Die zusätzlichen Modulkomponenten kann man hier durch weit auseinanderliegende Translationen der einzelnen endlichen Monommengen kodieren.

**Hergeleitet.** Damit ist

\[
\max_j|\pi_jS|\ge m^{(h-1)/h},
\]

was (1) ergibt.

### 3.3 Konsequenz für den zweiten Term

**Hergeleitet.** Setze

\[
L=\operatorname{span}_K\{a_0,\ldots,a_h\}.
\]

Wegen der Invertierbarkeit von \(a_0\) folgt aus (1)

\[
\dim LW\ge m+m^{1-1/h}.
\]

Jede Variante der Ausgangskonstruktion, die

1. jede Eingabezeile in einem solchen Raum \(W\) kodiert,
2. die vollständigen Produkte in \(LW\) separat rekonstruiert und
3. daneben \(nm\) Terme für die zweite Multiplikationsgruppe verwendet,

benötigt deshalb mindestens

\[
\begin{aligned}
r_{\mathrm{Modell}}
&\ge p\dim LW+nm\\
&\ge (n+p)m+p\,m^{1-1/(np-1)}.
\end{aligned}
\tag{2}
\]

**Hergeleitet.** Die Untergrenze für die erste Multiplikationsgruppe folgt bereits aus der Ausgangsdimension des zu rekonstruierenden Produktraums: Die lineare Hülle aller Produkte ist \(LW\), und jeder Rang-eins-Term liefert höchstens eine Ausgangsrichtung.

**Hergeleitet.** Damit lässt sich der Exponent in diesem Modell weder durch andere Monommengen noch durch rationale Funktionen, andere projektive Koordinaten oder eine günstigere Wahl des Raums \(W\) verbessern.

**Offen.** Die vollständige Rekonstruktion von \(af_k\) könnte unnötig sein. Benötigt wird letztlich nur eine bestimmte lineare Kombination seiner Ableitungen. Genau diese Lücke motiviert das nächste, wesentlich allgemeinere Modell.

---

## 4. Zweites Hindernis: approximative Kommutatorrelationen

### 4.1 Ein lineares Algebra-Lemma

**Hergeleitet.** Das folgende Lemma benötigt weder einen Funktionenkörper noch eine Polynomkodierung des ursprünglichen Matrixprodukts.

Seien \(S,T\in K^{m\times m}\) simultan diagonalisierbar. Es gebe Matrizen \(D_1,D_2\) mit

\[
\begin{array}{ll}
\operatorname{rk}([D_1,S]-I)\le\rho,
&
\operatorname{rk}([D_1,T])\le\rho,
\\[2mm]
\operatorname{rk}([D_2,S])\le\rho,
&
\operatorname{rk}([D_2,T]-I)\le\rho.
\end{array}
\tag{3}
\]

Dann gilt über jedem Körper, gegebenenfalls nach Skalarerweiterung,

\[
\boxed{
\rho\ge
\frac{m}{4\lceil\sqrt{2m}\rceil}.
}
\tag{4}
\]

Insbesondere ist \(\rho=\Omega(\sqrt m)\).

### 4.2 Herleitung

**Hergeleitet.** Arbeite über dem algebraischen Abschluss in einer gemeinsamen Diagonalbasis,

\[
S=\operatorname{diag}(s_1,\ldots,s_m),
\qquad
T=\operatorname{diag}(t_1,\ldots,t_m).
\]

Schreibe

\[
E_{j1}=[D_j,S]-\delta_{j1}I,
\qquad
E_{j2}=[D_j,T]-\delta_{j2}I.
\]

Alle vier Fehlermatrizen haben Rang höchstens \(\rho\).

Setze

\[
d=\lceil\sqrt{2m}\rceil.
\]

Für ein Monom \(S^aT^b\) liefert die Kommutatorregel

\[
\begin{aligned}
[D_j,S^aT^b]
={}&\partial_j(s^at^b)(S,T)\\
&+\sum_{u=0}^{a-1}
 S^uE_{j1}S^{a-1-u}T^b\\
&+\sum_{v=0}^{b-1}
 S^aT^vE_{j2}T^{b-1-v}.
\end{aligned}
\tag{5}
\]

**Hergeleitet.** Der entscheidende Punkt ist, dass die Fehler für **alle** Polynome vom Grad höchstens \(d\) in denselben zwei Hilfsräumen liegen.

Definiere den Spaltenraum

\[
U=
\sum_{j=1}^2\sum_{u=0}^{d-1}
S^u\operatorname{im}E_{j1}
\]

und den Zeilenraum

\[
V=
\sum_{j=1}^2\sum_{v=0}^{d-1}
\operatorname{row}(E_{j2}T^v).
\]

Dann gilt

\[
\dim U\le2d\rho,\qquad
\dim V\le2d\rho.
\tag{6}
\]

Aus (5) folgt für jedes Polynom \(P\) mit \(\deg P\le d\)

\[
[D_j,P(S,T)]-\partial_jP(S,T)
\in
U\otimes(K^m)^*+K^m\otimes V.
\tag{7}
\]

Dabei wird der Matrizenraum mit dem entsprechenden Tensorprodukt identifiziert.

### 4.3 Sukzessives Entfernen der Auswertungspunkte

**Hergeleitet.** Sei \(J\subseteq\{1,\ldots,m\}\) eine nichtleere Indexmenge.

Wegen

\[
\binom{d+2}{2}>m
\]

existiert ein von null verschiedenes Polynom vom Grad höchstens \(d\), das an allen

\[
(s_i,t_i),\qquad i\in J,
\]

verschwindet.

Wähle ein solches \(P\) kleinsten Gesamtgrades.

**Hergeleitet.** Mindestens eine der beiden partiellen Ableitungen von \(P\) verschwindet nicht an allen Punkten von \(J\). Andernfalls widerspricht entweder eine nichttriviale partielle Ableitung der Gradminimalität, oder in positiver Charakteristik kann man wie in Abschnitt 3 eine \(\ell\)-te Wurzel ziehen.

Wähle diese Ableitung und setze

\[
I=\{i\in J:\partial_jP(s_i,t_i)\ne0\},
\qquad
J'=J\setminus I.
\]

Es gilt \(I\ne\varnothing\).

**Hergeleitet.** Der Hauptblock des Kommutators \([D_j,P(S,T)]\) auf \(J\times J\) verschwindet, weil \(P(S,T)\) auf diesem Block diagonal null ist.

Die Einschränkung von (7) auf \(J\times J\) ergibt deshalb eine Diagonalmatrix mit genau \(|I|\) von null verschiedenen Einträgen, die in

\[
U_J\otimes(K^J)^*+K^J\otimes V_J
\]

liegt. Hier bezeichnet der Index \(J\) die Einschränkung auf die entsprechenden Koordinaten.

Daraus folgt

\[
|I|
\le
\bigl(\dim U_J-\dim U_{J'}\bigr)
+
\bigl(\dim V_J-\dim V_{J'}\bigr).
\tag{8}
\]

**Hergeleitet.** Zur Begründung von (8): Quotientiert man auf der Spaltenseite nach \(U_J\) und auf der Zeilenseite nach \(V_J\), wird die Diagonalmatrix null. Auf ihrem Träger \(I\) kann der erste Quotient ihren Rang um höchstens

\[
\dim(U_J\cap K^I)
=\dim U_J-\dim U_{J'}
\]

vermindern, der zweite entsprechend um höchstens

\[
\dim(V_J\cap(K^I)^*)
=\dim V_J-\dim V_{J'}.
\]

Der anfängliche Rang war \(|I|\).

**Hergeleitet.** Wiederhole das Verfahren mit \(J'\), bis keine Indizes mehr übrig sind. Die rechte Seite von (8) teleskopiert. Somit

\[
m\le\dim U+\dim V\le4d\rho.
\]

Einsetzen von \(d\) liefert (4).

### 4.4 Bedeutung des Lemmas

**Hergeleitet.** Das Lemma schließt insbesondere den folgenden Ansatz aus:

- Man wählt \(m\) beliebige Auswertungspunkte.
- Multiplikation mit den Koordinaten kostet aufgrund der Diagonalform exakt \(m\) Terme.
- Die Ableitungen werden durch beliebige, auch vollständig nichtlokale lineare Operatoren realisiert.
- Fehler der Leibniz-Regel werden durch eine konstante oder logarithmische Zahl zusätzlicher Rang-eins-Terme korrigiert.

Schon zwei Koordinaten erzwingen einen Rangfehler von mindestens \(\Omega(\sqrt m)\).

**Hergeleitet.** Dabei sind weder ein generisches Punktsystem noch paarweise verschiedene Punkte erforderlich. Das Argument funktioniert auch in positiver Charakteristik.

---

## 5. Erweiterung auf unterschiedliche Auswertungsräume

### 5.1 Das Modell

**Hergeleitet.** Die ursprüngliche Konstruktion verwendet nicht notwendig dieselben Auswertungspunkte für beide Multiplikationsgruppen. Deshalb genügt das Lemma aus Abschnitt 4 allein noch nicht als Hindernis.

Betrachte nun eine Rangzerlegung der Länge

\[
r=(n+p)m+e,
\qquad n\ge3,\quad p\ge2,
\]

mit folgender Struktur:

1. Für jede Eingabezeile \(k\) gibt es \(m\) Terme, deren rechte Faktoren nur von dieser Eingabezeile abhängen und darauf eine Basis des Dualraums bilden.
2. Für jede Ausgabezeile \(i\) gibt es \(m\) weitere Terme, deren Ausgangsfaktoren nur in dieser Ausgabezeile liegen und dort eine Basis bilden.
3. Die übrigen \(e\) Terme sind völlig beliebig.

Die \(n+p\) ausgezeichneten Gruppen seien disjunkt.

**Hergeleitet.** Dieses Modell erlaubt insbesondere:

- unterschiedliche Auswertungspunkte für jede einzelne Gruppe;
- unterschiedliche Kodierungen und Interpolationen;
- beliebige lineare Nachbearbeitung der Eingabegruppen;
- beliebige lineare Vorbearbeitung der Ausgabegruppen;
- beliebige Zusatzterme ohne Auswertungsstruktur.

**Hergeleitet.** Für dieses Modell folgt

\[
\boxed{
r\ge(n+p)m+\Omega_{n,p}(\sqrt m).
}
\tag{9}
\]

Im Folgenden leite ich (9) her.

### 5.2 Normalisierung

**Hergeleitet.** Schreibe \(a_f(A)=A_{ik}\) für eine Kante \(f=(i,k)\) des vollständigen bipartiten Graphen \(K_{n,p}\).

Nach Wahl der durch die Basisbedingungen gegebenen Koordinatentransformationen hat der Block von Eingabezeile \(k\) zu Ausgabezeile \(i\) die Form

\[
a_f(A)I
=
L_fX_k(A)-Y_i(A)D_f+E_f(A),
\tag{10}
\]

wobei

- die Matrizen einer Familie \(X_k(A)\) simultan diagonalisierbar sind;
- die Matrizen einer Familie \(Y_i(A)\) simultan diagonalisierbar sind;
- \(\operatorname{rk}E_f(A)\le e\) für jedes \(A\).

Die verschiedenen Familien müssen keine gemeinsame Diagonalbasis besitzen.

**Hergeleitet.** Über einem unendlichen Körper kann man eine Matrix \(A_0\) wählen, auf der sämtliche linken Faktoren der ausgezeichneten Terme und sämtliche Koordinaten \(a_f\) nicht verschwinden.

Nach Absorption invertierbarer Faktoren in \(L_f,D_f\) gilt

\[
X_k(A_0)=Y_i(A_0)=I.
\tag{11}
\]

Schreibe

\[
b_f=a_f(A_0)\ne0.
\]

**Hergeleitet.** Im Folgenden bedeutet

\[
M\simeq N
\]

stets

\[
\operatorname{rk}(M-N)\le C_{n,p}e,
\]

mit einer von \(m\) unabhängigen Konstante. Addition, Multiplikation mit beliebigen Matrizen und eine beschränkte Anzahl solcher Umformungen erhalten diese Abschätzung, gegebenenfalls mit vergrößerter Konstante.

### 5.3 Eine Kompatibilitätsrelation entlang der Kanten

**Hergeleitet.** Fixiere eine Kante \(f=(i,k)\) und schreibe vorübergehend \(X=X_k\), \(Y=Y_i\).

Für \(A,B\in\ker a_f\) folgt aus (10)

\[
\boxed{
Y(B)X(A)\simeq Y(A)X(B).
}
\tag{12}
\]

**Hergeleitet.** Setze dazu

\[
F(A)=L_fX(A)-Y(A)D_f.
\]

Wegen der Kommutativität innerhalb der beiden Familien gilt exakt

\[
\begin{aligned}
&Y(B)F(A)-Y(A)F(B)\\
&\quad+F(B)X(A)-F(A)X(B)\\
&=Y(B)(L_f-D_f)X(A)
-Y(A)(L_f-D_f)X(B).
\end{aligned}
\]

Für \(A,B\in\ker a_f\) haben die vier Summanden links jeweils Rang höchstens \(e\). Aus (10) und (11) folgt außerdem

\[
L_f-D_f\simeq b_fI.
\]

Da \(b_f\ne0\), folgt (12). Genauer ist der Rangfehler in (12) höchstens \(6e\).

### 5.4 Konzentration auf Koordinatenrichtungen

**Hergeleitet.** Für eine simultan diagonalisierbare Familie \(Z\) und eine Menge \(S\) von Matrixkoordinaten bezeichne \(W_Z(S)\) den gemeinsamen Eigenraumanteil, dessen linke Linearformen nur Koordinaten aus \(S\) verwenden.

Äquivalent ist

\[
W_Z(S)=
\bigcap_{g\notin S}\ker Z(E_g),
\]

wobei \(E_g\) die entsprechende Matrixeinheit bezeichnet.

**Hergeleitet.** Aus (12) folgt die folgende Transportregel. Ist \(f=(i,k)\notin S\), dann liegt bis auf Kodimension \(O_{n,p}(e)\) der Raum \(W_{X_k}(S)\) in

\[
W_{Y_i}(S\cup\{f\}).
\tag{13}
\]

Denn für

\[
A_S=\sum_{g\in S}b_gE_g
\]

wirkt \(X_k(A_S)\) auf \(W_{X_k}(S)\) als Identität. Für \(g\notin S\cup\{f\}\) liefert (12)

\[
Y_i(E_g)X_k(A_S)
\simeq
Y_i(A_S)X_k(E_g).
\]

Auf dem betrachteten Raum verschwindet die rechte Seite. Für jede der höchstens \(np\) ausgeschlossenen Koordinaten kostet der Übergang daher höchstens \(6e\) Dimensionen.

**Hergeleitet.** Die entsprechende Transportregel in der Gegenrichtung erhält man auf den transponierten Räumen durch Transposition von (10).

**Hergeleitet.** Für den folgenden Schritt benötigt man den Transport in beiden Richtungen auf denselben Räumen. Dies ergibt sich nach Ausschluss der reinen Koordinatenanteile aus der invertierbaren Version von (12), wie im nächsten Absatz ausgeführt.

### 5.5 Ausschluss großer reiner Koordinatenanteile

**Offen.** Hier tritt bei der vollständigen Verallgemeinerung eine technische Lücke auf: Die Transportregel (13) liefert zunächst eine Aussage über Unterräume auf der Eingabeseite. Durch Transposition erhält man die Gegenrichtung auf den **Dualräumen**, nicht ohne Weiteres auf den ursprünglichen Räumen.

Insbesondere darf man (13) nicht ohne zusätzliche Begründung entlang eines vierkantigen Zyklus iterieren.

**Hergeleitet.** Diese Lücke lässt sich durch eine zusätzliche, explizite Nichtkonzentrationsbedingung vermeiden. Sie lautet:

> Für jede ausgezeichnete Gruppe und jeden von einem Vierzyklus aufgespannten Koordinatenraum beträgt die Anzahl der darin enthaltenen linken Richtungen höchstens \(C_{n,p}e\), mit Vielfachheiten gezählt.

Die Bedingung umfasst insbesondere die reinen Koordinatenrichtungen.

**Hergeleitet.** Für generische Auswertungspunkte ist diese Bedingung mit Konstante null erfüllt. Die Auswertungspunkte der homogenen Polynomkonstruktion können über unendlichen Körpern entsprechend gewählt werden, da sowohl die Interpolierbarkeit als auch das Vermeiden endlich vieler echter linearer Unterräume offene Bedingungen sind.

**Offen.** Die Aussage (9) gilt in der folgenden Herleitung daher mit dieser zusätzlichen Nichtkonzentrationsbedingung. Ob bereits die drei Strukturbedingungen aus Abschnitt 5.1 allein ausreichen, bleibt offen.

### 5.6 Abgleich der verschiedenen Auswertungsfamilien

**Hergeleitet.** Wähle für die Kante \(f=(i,k)\) ein generisches \(B\in\ker a_f\). Die einzigen Eigenrichtungen, auf denen \(X_k(B)\) oder \(Y_i(B)\) notwendig verschwinden, sind die zur Koordinate \(a_f\) proportionalen Linearformen.

Nach der Nichtkonzentrationsbedingung haben beide Matrizen daher Nullität \(O_{n,p}(e)\).

Ersetze sie innerhalb ihrer jeweiligen Diagonalbasis durch invertierbare Matrizen

\[
\widetilde X_k(B)\simeq X_k(B),
\qquad
\widetilde Y_i(B)\simeq Y_i(B).
\]

Definiere

\[
H_f=\widetilde Y_i(B)\widetilde X_k(B)^{-1}.
\]

**Hergeleitet.** Aus (12) und der Kommutativität von \(X_k(A)\) mit \(\widetilde X_k(B)\) folgt

\[
Y_i(A)\simeq H_fX_k(A)
\qquad(A\in\ker a_f).
\]

Durch Zerlegung eines beliebigen \(A\) in einen Anteil aus \(\ker a_f\) und einen Anteil proportional zu \(A_0\) ergibt sich

\[
\boxed{
Y_i(A)\simeq
H_fX_k(A)+
\frac{a_f(A)}{b_f}(I-H_f).
}
\tag{14}
\]

Wegen der Invertierbarkeit von \(H_f\) kann diese Relation jetzt auch in der Gegenrichtung verwendet werden.

### 5.7 Vierzyklen erzwingen gemeinsame Auswertungsoperatoren

**Hergeleitet.** Betrachte einen Vierzyklus mit Kanten

\[
f_1,f_2,f_3,f_4.
\]

Wende (14) entlang des Zyklus an, bei Gegenrichtung unter Verwendung von \(H_f^{-1}\). Schreibe die so entstehenden invertierbaren Übergangsmatrizen als \(H_1,\ldots,H_4\).

Nach einem vollständigen Umlauf erhält man für die Ausgangsfamilie \(Z\)

\[
Z(A)\simeq
PZ(A)+
\sum_{j=1}^4
\frac{a_{f_j}(A)}{b_{f_j}}
P_{>j}(I-H_j),
\tag{15}
\]

mit

\[
P=H_4H_3H_2H_1,
\qquad
P_{>j}=H_4\cdots H_{j+1}.
\]

**Hergeleitet.** Wähle nun \(A\) generisch unter der Bedingung, dass die vier Zykluskoordinaten verschwinden. Nach der Nichtkonzentrationsbedingung besitzt \(Z(A)\) Nullität höchstens \(O_{n,p}(e)\).

Aus (15) folgt

\[
(I-P)Z(A)\simeq0
\]

und daher

\[
P\simeq I.
\]

Setzt man anschließend \(A=E_{f_j}\) in (15) ein, erhält man

\[
P_{>j}(I-H_j)\simeq0.
\]

Da \(P_{>j}\) invertierbar ist, folgt

\[
H_j\simeq I.
\]

**Hergeleitet.** Jede Kante von \(K_{n,p}\) liegt in einem Vierzyklus. Somit liefert (14)

\[
Y_i(A)\simeq X_k(A)
\]

für alle \(i,k,A\).

Wegen der Zusammenhangseigenschaft des Graphen gibt es folglich eine einzige simultan diagonalisierbare Familie \(Z(A)\), etwa \(Z=X_1\), für die

\[
X_k(A)\simeq Z(A),
\qquad
Y_i(A)\simeq Z(A)
\tag{16}
\]

für sämtliche Gruppen gilt.

### 5.8 Rückführung auf das Kommutator-Lemma

**Hergeleitet.** Setze (16) in (10) ein und verwende

\[
L_f-D_f\simeq b_fI.
\]

Dann folgt

\[
\boxed{
[D_f,Z(A)]
\simeq
a_f(A)I-b_fZ(A).
}
\tag{17}
\]

Wähle drei verschiedene Koordinaten \(f_0,f_1,f_2\) und setze

\[
S=Z(E_{f_1}),
\qquad
T=Z(E_{f_2}),
\]

sowie

\[
\widehat D_j
=
D_{f_j}
-\frac{b_{f_j}}{b_{f_0}}D_{f_0},
\qquad j=1,2.
\]

Aus (17) erhält man

\[
\begin{array}{ll}
[\widehat D_1,S]\simeq I,
&
[\widehat D_1,T]\simeq0,
\\[1mm]
[\widehat D_2,S]\simeq0,
&
[\widehat D_2,T]\simeq I.
\end{array}
\]

Damit sind die Voraussetzungen des Lemmas aus Abschnitt 4 mit

\[
\rho\le C_{n,p}e
\]

erfüllt.

**Hergeleitet.** Es folgt

\[
e\ge
\frac{m}{4C_{n,p}\lceil\sqrt{2m}\rceil}
=\Omega_{n,p}(\sqrt m).
\]

Die präzise Reichweite der Aussage ist somit:

\[
\boxed{
\begin{gathered}
\text{Zeilenweise Eingabe- und Ausgabegruppen}\\
+\ \text{Basisbedingungen}\\
+\ \text{Nichtkonzentration auf Vierzyklusräumen}\\[1mm]
\Longrightarrow\\[1mm]
r\ge(n+p)m+\Omega_{n,p}(\sqrt m).
\end{gathered}
}
\tag{18}
\]

---

## 6. Einordnung der vorgeschlagenen Hebel

### 6.1 Weniger Variablen

**Hergeleitet.** Für skalare Multiplikation und gewöhnliche Derivationen in einem Funktionenkörper verhindert bereits die algebraische Unabhängigkeit aus Abschnitt 3 eine Verringerung der effektiven Variablenzahl.

Die projektive Normierung von \(np\) auf \(np-1\) Variablen ist innerhalb dieses Ansatzes die natürliche Grenze.

### 6.2 Andere Algebren mit exakter Multiplikation zum Dimensionspreis

**Hergeleitet.** Sei \(\mathcal A\) eine endlichdimensionale unitäre kommutative \(K\)-Algebra der Dimension \(m\), deren vollständige Multiplikation Tensorrang \(m\) hat.

Dann sind sämtliche Multiplikationsoperatoren simultan diagonalisierbar, sofern die Zerlegung über \(K\) selbst vorliegt.

**Hergeleitet.** Schreibe die Multiplikationsoperatoren als

\[
M_a=C\operatorname{diag}(\lambda_1(a),\ldots,\lambda_m(a))B.
\]

Aus \(M_1=I\) folgt, dass \(B,C\) invertierbar und alle \(\lambda_j(1)\ne0\) sind. Daher

\[
M_a
=
C\operatorname{diag}
\left(
\frac{\lambda_1(a)}{\lambda_1(1)},
\ldots,
\frac{\lambda_m(a)}{\lambda_m(1)}
\right)C^{-1}.
\]

Insbesondere ist \(\mathcal A\) isomorph zu \(K^m\).

**Hergeleitet.** Eine solche Algebra besitzt keine nichttrivialen \(K\)-Derivationen. Für ein Idempotent \(u\) gilt nämlich

\[
D(u)=D(u^2)=2uD(u),
\]

also

\[
(1-2u)D(u)=0.
\]

Wegen

\[
(1-2u)^2=1
\]

folgt \(D(u)=0\). Die primitiven Idempotente bilden eine Basis von \(K^m\).

**Hergeleitet.** Der Konflikt zwischen exakter Multiplikation zum Dimensionspreis und nichttrivialen Derivationen ist somit strukturell. Das Kommutator-Lemma verschärft ihn für den Fall, dass man kleine Rangfehler zulässt.

### 6.3 Grenzrang und abgeschnittene Polynomalgebren

**Übernommen (Hintergrund 4).** In positiver Charakteristik besitzt

\[
\mathcal A=
K[X_{ik}]/(X_{ik}^{\ell})
\]

die benötigten Derivationen und Grenzrang gleich ihrer Dimension.

**Hergeleitet.** Diese Algebra umgeht das erste Hindernis gerade deshalb, weil sie kein Funktionenkörper ist. Die Relation

\[
X_{ik}^{\ell}=0
\]

ist mit der entsprechenden Ableitung verträglich.

**Hergeleitet.** Sie umgeht aber nicht ohne Weiteres das zweite Hindernis. Die Multiplikationsoperatoren besitzen nichttriviale nilpotente Anteile. Der Übergang zur exakten diagonalen Auswertung muss daher zugleich die Derivationsstruktur kontrollieren.

Ein Verfahren, das diese Operatoren durch simultan diagonalisierbare Operatoren ersetzt und die resultierenden Leibniz-Fehler durch nur \(O(1)\) Rang-eins-Terme korrigiert, kollidiert mit Abschnitt 4, sobald zwei unabhängige Kommutatorrelationen erhalten bleiben sollen.

---

## 7. Schlussfolgerung für die Hauptfrage

**Hergeleitet.** Es ergeben sich zwei unterschiedlich starke Hindernisse:

| Konstruktionsklasse | Unvermeidlicher Zuschlag |
|---|---:|
| Funktionenkörper, gewöhnliche Derivationen, vollständige Produktrekonstruktion | \(\Omega(m^{1-1/(np-1)})\) |
| Gemeinsame diagonale Auswertung mit rangbeschränkten Kommutatorfehlern | \(\Omega(\sqrt m)\) |
| Getrennte zeilenweise Auswertungen mit Basis- und Nichtkonzentrationsbedingungen | \(\Omega(\sqrt m)\) |

**Hergeleitet.** Speziell für \(\langle4,2,m\rangle\) bedeutet dies:

\[
\begin{array}{c|c}
\text{Modell}&\text{Zuschlag}\\ \hline
\text{Vollständige skalare Produktrekonstruktion}
&\Omega(m^{6/7})\\
\text{Erweitertes Auswertungsmodell aus (18)}
&\Omega(m^{1/2})
\end{array}
\]

Für \(\langle3,3,m\rangle\) stehen entsprechend \(7/8\) und \(1/2\).

**Offen.** Zwischen diesen Exponenten verbleibt Raum für eine Verbesserung. Insbesondere schließt das Kommutator-Lemma einen Zuschlag \(O(\sqrt m)\) nicht aus.

**Offen.** Für den uneingeschränkten Tensorrang bleibt auch

\[
R_K(\langle4,2,m\rangle)=6m+O(1)
\]

beziehungsweise

\[
R_K(\langle3,3,m\rangle)=6m+O(1)
\]

unentschieden.

**Hergeleitet.** Der präziseste Ansatzpunkt für eine Konstruktion mit konstantem Zuschlag ist nach diesen Rechnungen nicht eine weitere Optimierung des Polynomraums. Eine solche Konstruktion müsste vielmehr mindestens eine der folgenden Eigenschaften aufgeben:

- die vollständige Rekonstruktion der skalaren Zwischenprodukte;
- die Darstellung durch approximative Ableitungen einer gemeinsamen diagonalen Multiplikationsfamilie;
- die Aufteilung fast aller Terme in zeilenweise Eingabe- und Ausgabegruppen mit den genannten Basis- und Nichtkonzentrationsbedingungen.

**Offen.** Der besonders interessante nächste Schritt wäre eine Konstruktion, deren rechte und ausgangsseitige Faktoren beide systematisch mehrere Matrixzeilen mischen. Für solche Zerlegungen liefert das Kommutatorargument bislang keine Untergrenze über den gegebenen konstanten Zuschlag hinaus.
