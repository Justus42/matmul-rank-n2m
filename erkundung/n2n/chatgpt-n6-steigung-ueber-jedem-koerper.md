Außerhalb der Stufen, ungeprüft, kein Status.

# Eine Steigung über 8 für ⟨6,2,m⟩ über jedem Körper: gekoppelte Rückkehr und die verbleibende Brücke

**Arbeitsdatum:** 14.12.2026. **Lesestand:** `Justus42/matmul-rank-n2m`, `main`, fixiert auf [`0a97d5cdc5b6e8ad040f759075daf87cacc9154d`](https://github.com/Justus42/matmul-rank-n2m/commit/0a97d5cdc5b6e8ad040f759075daf87cacc9154d). Nur gelesen; kein Lean, keine Änderung, kein PR. Alle neuen Rechnungen sind symbolische Handrechnungen.

**Gelesene Grundlage:** [chatgpt-n6-steigung-kernstabilitaet.md](https://github.com/Justus42/matmul-rank-n2m/blob/0a97d5cdc5b6e8ad040f759075daf87cacc9154d/erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md), insbesondere §§3–6, für die Definitionen auch §§1–2. Zum Vergleich: [chatgpt-produktvariante.md](https://github.com/Justus42/matmul-rank-n2m/blob/0a97d5cdc5b6e8ad040f759075daf87cacc9154d/erkundung/n2n/chatgpt-produktvariante.md). Yangs Satz 2 und die Sternungleichung werden wie in diesen Dateien als Eingänge übernommen, nicht neu aus der Literatur bewiesen. Keine neue Literatur- oder Prioritätsaussage.

## 0. Ergebnis und Blocker

**[offen] Das universelle feste ε ist nicht bewiesen.** Insbesondere ist Brücke A nicht geschlossen. Es wurde kein Paar unabhängiger rechter Richtungen mit zweidimensionalem Schnitt der Rückkehrräume gefunden.

**[bestätigt]** Mit e = r − 8m und k = codim D ≤ 25e/4 folgt aus e < m/25 tatsächlich dim D > 3m/4. Ein Paar mit Summenrang ≤ 10 würde wegen der lokalen Quadrikenschranke widersprechen. Die Schwellenrechnung hat keine Lücke.

**[neu hergeleitet]** Die vier Brent-Gleichungen liefern eine gemeinsame zweite Rückkehrbilanz. Man kann zwei generische innere Richtungen gleichzeitig benutzen. Ihre rechten Rückkehrabbildungen seien E_i und R_i. In derselben Produktkoordinatenmenge liegen die zweite Nullfamilie und die Ableitungsfamilie in einem Raum von Dimension 2m + e. Auf einem Unterraum U_0 von Kodimension höchstens λ = e + k gibt es dadurch eindeutige Abbildungen U, Z mit

\[
 C d(y)=b(Uy)+H(Zy),\qquad H(y)=d(y)+C b(y).
\tag{K0}
\]

C ist der Diagonaloperator des normierten zweiten linken Koeffizienten von x_0; b,d sind die beiden ursprünglichen rechten Koeffizientenabbildungen (Definitionen unten). Z hat Bild in D. Die Buchstaben U und Z bezeichnen lineare Abbildungen und nicht die Parametervariable z.

Auf einem Unterraum der Kodimension höchstens 7λ + 2k⁻, wobei k⁻ die Kodimension des gemeinsamen Kerns der zweiten inneren Richtung ist, gilt die **neue quantitative Kopplung**

\[
 5\,\operatorname{rk}\big((U+Z^2)|_T\big)\le m+e.
\tag{K1}
\]

U ist dort injektiv. Insbesondere gibt es einen Unterraum T_0 mit

\[
 \dim T_0\ge \frac{4m-e}{5}-7\lambda-2k^-\ge \frac45m-\frac{1269}{20}e
\tag{K2}
\]

und die exakte Koordinatenidentität

\[
 C\,V(y)=V(Zy),\qquad V(y)=d(y)-b(Zy),\quad y\in T_0.
\tag{K3}
\]

Die Abbildung V ist injektiv auf ganz Y. Die letzte Konstante ist absichtlich nicht optimiert; nach den einzelnen Kosten kann man sie bei Bedarf verkleinern. Für e = o(m) hat T_0 mindestens (4/5 − o(1))m Dimensionen. Beispielsweise garantiert e < m/200 einen Raum T_0 von Dimension > 0,48275m. Dies ist eine neue notwendige Bedingung, keine Ranguntergrenze über 8.

**[neu hergeleitet]** Eine zweite Identität koppelt die Ableitung der Rückkehr zur ersten inneren Richtung mit der Rückkehr zur zweiten. Auf einem großen gemeinsamen Unterraum gilt für alle i = 1,…,5

\[
 Z(R_i-E_i)y=(\partial E_i)y.
\tag{K4}
\]

Die Ableitung auf der rechten Seite ist die Ableitung einer fest gewählten linearen Fortsetzung in ursprünglichen rechten Koordinaten. Die Identität wird nur dort benutzt, wo sie von der Fortsetzung unabhängig ist. Sie verwendet insbesondere die zweite Nullgleichung, nicht allein den lokalen Quadrikenausschluss. Sie gilt auch in Charakteristik 2.

**[Modellgrenze]** Das alte statische Gegenmodell aus §5 der Kernstabilitätsdatei scheitert an der ersten gemischten Brent-Gleichung; die neue Rückkehrbilanz ist dort gar nicht in ihrer erforderlichen nichtentarteten Form definiert. Unten wird ein erweitertes Modell mit e = O(√m) konstruiert. Es erfüllt die alten Stern- und Quadrikenbedingungen, beide Nullfamilien, die gemeinsame Koordinatenzerlegung (K0), die reduzierten Identitäten (K1)–(K4) einschließlich der Injektivität von V und U, und sogar beide gemischten Gleichungen für x_0. Es hat dennoch keinen Zweifachschnitt. Es erfüllt die gemischten Gleichungen **nicht für die übrigen fünf linken Richtungen** und verletzt insbesondere die Injektivität (18) der Kernstabilitätsdatei. Auch (K8)–(K10) gelten im erweiterten Modell, da dort Q_i=A_i. Damit ist nur die reduzierte Brücke widerlegt. Es ist kein Verfahren und kein Gegenbeispiel zur universellen Steigung. Es ist auch kein Gegenmodell zur Konjunktion sämtlicher Brent-Gleichungen und (K0)–(K4).

**[Abbruch]** Der entscheidende fehlende Schritt ist nun präziser: Aus der gemeinsamen Koordinatenzerlegung, dem großen partiellen Verschränkungsraum (K3), der Ableitungskopplung (K4) und der **noch vollständig auszunutzenden sechskomponentigen gemischten Rückkehr** müsste entweder der Paar-Schnitt ≥ 2 oder eine lineare Defektkostenabschätzung folgen. Eine solche Implikation ist hier nicht bewiesen. Die Rangbilanz (K1) allein erzwingt sie nicht. Kein Wechsel zu kleinen Formaten.

## 1. Übernommene Eingänge und Prüfung der Zielschwelle

Sei über K eine minimale Zerlegung der Länge r gegeben:

\[
 AB=\sum_{t=1}^r\alpha_t(A)\beta_t(B)O_t,
 \qquad W(c)=\sum_t c_t O_t.
\]

Es sei m ≥ 6, e = r − 8m. Yangs Satz 2 liefert e ≥ 3. Nach der Normalisierung der Kernstabilitätsdatei haben wir X = F^6, Y = F^m und eine Produktabbildung a(x) ⊙ b(y) in ker W. Für einen voll getragenen x_0 sei J = a(x_0) ⊙ b(Y), F_i = (a(x_i) ⊙ b(·)) mod J. Mit dem maximalen Pencilrang ρ, dem Summenrang l, der alternierenden Augmentation vom Rang h und dem Sterndefekt δ gelten nach der Vorarbeit

\[
 h-l\le5e,\qquad h-l\ge3\rho+\delta+\tfrac12(l-\rho),
 \qquad 0\le\delta\le\rho.
\]

Ferner gilt k = codim D ≤ ρ + 4δ für D = ∩ ker F_i. Also

\[
 k\le \rho+4\delta\le\tfrac54(3\rho+\delta)\le\tfrac{25}{4}e.
\]

Die mittlere Ungleichung ist äquivalent zu δ ≤ ρ. Die Quotienten und Ränge werden über dem Normalisierungskörper gemessen. Die Wahl der fünf Ergänzungsvektoren ist für D unerheblich.

Für y ∈ D gibt es die eindeutige Rückkehr E_y:X→Y, definiert durch b(E_y x) = (a(x)/a(x_0)) ⊙ b(y). Für y ≠ 0 ist E_y injektiv. Die polare Rückkehridentität der Vorarbeit (R) verbietet jede nichtnull homogene Quadrik auf dem aktiven linken Träger eines solchen y. Daraus folgt für unabhängige y_0,y_1 ∈ D

\[
 \dim(E_{y_0}X\cap E_{y_1}X)\le1,
 \qquad\operatorname{rk}[E_{y_0}\mid E_{y_1}]\ge11.
\tag{Q}
\]

Zur Erinnerung an den letzten Schluss: Auf dem vereinigten Träger eines rechten Zweierraums kann man über dem unendlichen F einen voll getragenen ersten Vektor wählen. Ein zweidimensionaler Rückkehrschnitt ergäbe dort zwei unabhängige c,d mit Mc,Md im linken Raum, M = diag(b(y_1)/b(y_0)). Dann verschwindet die Quadrik c·Md − d·Mc. Als formales Polynom ist sie nichtnull, weil sonst einer der beiden Vektoren ein Eigenvektor von M im linken Raum wäre, entgegen der starken Normalisierung. In Charakteristik 2 bleibt dieselbe formale Determinantenquadrik nichtnull. Der Quadrikenausschluss selbst benutzt in Charakteristik 2 zusätzlich die Spannbedingung auf dem aktiven Träger, um additive Quadratpolynome auszuschließen; er wird hier aus §2.2 der Vorarbeit übernommen.

Aus e < m/25 folgt k < m/4. Deshalb wäre die Aussage „bei d = dim D > 3m/4 existiert ein Paar mit Summenrang ≤ 10“ hinreichend für ε = 1/25. Allgemein reicht eine feste Schwelle k < ηm und ergibt ε = 4η/25. Das ist eine Implikation, nicht der Beweis der Paar-Aussage.

Die Produktvariante über F_q liefert für n = 6 den Zusatz 3/[5(q²+q)], insbesondere 1/10 über F_2. Ihr annihilierendes Produkt benutzt endlich viele ursprüngliche projektive Richtungen und ist nicht gleichmäßig über alle K verfügbar. Sie wird im Folgenden nicht eingesetzt.

## 2. Zwei generische innere Richtungen und die vier Brent-Gleichungen

### 2.1 Körpererweiterung und Normalform

**[neu formuliert]** Für die zweite Nullfamilie ist es wichtig, auch die zweite innere Richtung generisch zu wählen. Eine bloße Verwendung von (0,1) als zweiter Richtung würde deren starke Normalisierung nicht garantieren.

Erweitere K zu K_0 = K(w), w transzendent, und dann zu F = K_0(z), z transzendent über K_0. Eine angenommene Zerlegung über K bleibt eine Zerlegung gleicher Länge über F. Ein Widerspruch über F wäre daher ein Widerspruch zur ursprünglichen Zerlegung. Wir behaupten nicht, dass Rang bei Körpererweiterung erhalten bleibt. Alle Ableitungen sind nach z mit Konstantenkörper K_0.

Wähle die inneren Zeilen und Spalten

\[
 p=(1+zw,z),\qquad p_1=(w,1),\qquad
 v=(-z,1+zw)^T,\qquad v_1=(-1,w)^T.
\]

Dann p v = p_1 v_1 = 0, p_1 v = 1 und p v_1 = −1; außerdem ∂p = p_1, ∂v = v_1. Setze

\[
 a(x)_t=\alpha_t(xp),\quad \dot a(x)_t=\alpha_t(xp_1),\quad
 b(y)_t=\beta_t(vy^T),\quad d(y)_t=\beta_t(v_1 y^T).
\]

Die beiden Zeilen sind unabhängig, ebenso die beiden Spalten. Insbesondere ist die Abbildung Y⊕Y→F^r, (y,y')↦b(y)+d(y'), injektiv. Denn die ursprüngliche rechte Koeffizientenabbildung ist injektiv: Wird eine rechte Matrix von sämtlichen β_t annihiliert, so ist ihr Produkt mit jeder linken Matrix null, also ist sie null.

Die starke Normalisierung gilt sowohl für a,b als auch für die Gegenrichtung dot a,d. Für jeden realisierbaren Träger einer nichtnull rechten Matrix existiert, wie in der Vorarbeit, ein nichtnull homogener maximaler Minor der linken Auswertungen in der inneren Zeile, mit Koeffizienten in K. Dieser bleibt bei (w,1) nichtnull und auch bei (1+zw,z), da dessen projektiver Quotient über K transzendent ist. Das Argument gilt für alle Träger, auch solche, die erst über F realisiert werden. Die starke Normalisierung für beide Richtungen folgt ohne separable oder perfekte Körperannahme.

Wähle x_0,…,x_5 als Basis mit Koordinaten in K_0, wobei a(x_0)_t und dot a(x_0)_t überall nichtnull seien. Das ist möglich: Für jede Koordinate sind die entsprechenden Linearformen nicht identisch null; das Produkt der endlich vielen Nichtnullpolynome in x_0 über F bleibt ein Nichtnullpolynom und hat auf dem unendlichen Teilkörper K_0 einen Nichtnullwert. Nullterme sind aufgrund der Minimalität ausgeschlossen. Die Ergänzung der Basis kann in K_0 erfolgen. Zur Sternabschätzung darf man separat eine Maximalrangbasis über F wählen; die gemeinsamen Kerne sind basisunabhängig. Es ist insbesondere nicht nötig, eine rationale Maximalrangbasis zu differenzieren.

### 2.2 Diagonalen und rechte Kopien

Schreibe a_i=a(x_i), a'_i=dot a(x_i). Normiere den Ausgabefaktor durch

\[
 \mathcal W=W\circ\operatorname{diag}(a_0),\quad
 A_i=\operatorname{diag}(a_i/a_0),\quad
 C_i=\operatorname{diag}(a'_i/a_0),\quad C=C_0,\quad
 Q_i=C^{-1}C_i.
\]

Alle Quotienten sind komponentenweise. A_0=Q_0=1, C ist invertierbar. Alle Diagonalen kommutieren. Vektoren in der Ausgabe werden als X⊗Y geschrieben; x_i y steht für x_i⊗y.

Aus der ursprünglichen Zerlegung folgen genau die vier Identitäten

\[
 \begin{array}{ll}
 \mathcal W A_i b(y)=0,&\mathcal W C_i b(y)=x_i y,\\
 \mathcal W A_i d(y)=-x_i y,&\mathcal W C_i d(y)=0.
 \end{array}
\tag{B4}
\]

Sie gelten für alle y ∈ Y und i=0,…,5. Es gilt dim ker \mathcal W=2m+e. Die erste und vierte Gleichung sind die beiden Nullfamilien; die mittleren gemischten Ausgaben sind entscheidend. In Charakteristik 2 ist − gleich +, die vier Gleichungen bleiben gültig.

Setze

\[
 D=\{y:A_i b(y)\in b(Y)\ \forall i\},\qquad
 D^-=\{y:Q_i d(y)\in d(Y)\ \forall i\}.
\]

Bezeichne die Rückkehrabbildungen in diesen beiden Kernen mit

\[
 A_i b(y)=b(E_i y)\ (y\in D),\qquad
 Q_i d(y)=d(R_i y)\ (y\in D^-).
\tag{Ret}
\]

E_0 und R_0 sind die Identität auf ihrer jeweiligen Domäne. Für die zweite Normalform ist der Ausgabekern mit C statt A_0 normiert; nach derselben Sternabschätzung gilt unabhängig

\[
 k=\operatorname{codim}D\le25e/4,
 \qquad k^-=\operatorname{codim}D^-\le25e/4.
\tag{D2}
\]

Die Abbildungen E_i und R_i sind im rechten Argument linear. Für feste y ∈ D sind die Bilder E_i y gerade die sechs Spalten von E_y aus (Q). Wir fixieren beliebige F-lineare Fortsetzungen E_i,R_i:Y→Y. Wenn eine echte Rückkehr benutzt wird, wird die Domänenbedingung jeweils angegeben. Die Diagonalen bleiben in beiden Normalformen auf derselben Menge der r ursprünglichen Produktkoordinaten.

## 3. Neue zweite Rückkehrbilanz und quantitative Verschränkung

### 3.1 Zwei fast volle Kopien im Ausgabekern

Setze B=b(Y), H(y)=d(y)+C b(y). Aus (B4) folgt \mathcal W H=0 und für y∈D

\[
 \mathcal W A_i H(y)=-x_i y+x_0E_i y.
\tag{H+}
\]

Denn A_i C b(y)=C b(E_i y). Analog gilt für y∈D⁻

\[
 \mathcal W Q_i H(y)=x_i y-x_0R_i y.
\tag{H-}
\]

Für i≥1 sind x_i und x_0 unabhängig. Wenn H(y)∈B mit y∈D, dann ist die linke Seite von (H+) null, weil A_i B annihiliert wird. Also y=0. Somit H|_D injektiv und B∩H(D)=0. Folglich

\[
 S=B\oplus H(D)\subseteq\ker\mathcal W,
 \quad \dim S=2m-k,
 \quad \operatorname{codim}_{\ker\mathcal W}S=e+k=:\lambda.
\tag{S2}
\]

Die zweite Nullgleichung ist hier wesentlich: C_i d(Y)⊂ker \mathcal W. Insbesondere ist

\[
 U_0=\{y:C d(y)\in S\},\qquad \operatorname{codim}_Y U_0\le\lambda.
\]

Eindeutige lineare U:U_0→Y, Z:U_0→D liefern (K0). Wir setzen U,Z beliebig F-linear auf Y fort, mit Z(Y)⊂D. Auf U_0 gilt die tatsächliche, nicht nur modulo W genommene Koordinatengleichung. Auf U_0∩Z^{-1}(D⁻) ist U injektiv: Ist Uy=0, dann C d(y)=H(Zy); nach Anwenden von \mathcal W Q_i (i≥1) wird links null und rechts x_i Zy−x_0 R_i Zy. Also Zy=0, dann C d(y)=0, also y=0. Hier werden die Nullgleichung und (H−) gleichzeitig benutzt.

### 3.2 Ein Ausgangsquotient, der alle fünf Rückkehren gleichzeitig misst

Definiere

\[
 M_i=A_i d-dE_i,\qquad N_i=Q_i b-bR_i,
 \qquad \mathcal L=\mathcal W C(\ker\mathcal W)\subseteq X\otimes Y.
\]

\mathcal L enthält x_0⊗Y, weil B⊂ker \mathcal W und \mathcal W C b(y)=x_0 y. Daher

\[
 \dim(\mathcal L/(x_0\otimes Y))\le (2m+e)-m=m+e.
\tag{Ldim}
\]

Bezeichne den Quotienten nach \mathcal L mit π. Für alle y gilt aus (B4)

\[
 \mathcal W M_i y=-x_i y+x_0 E_i y,
 \quad \mathcal W C N_i y=x_i y-x_0 R_i y.
\tag{MN}
\]

Insbesondere liegt

\[
 K_i(y)=M_i y+C N_i y-C b((E_i-R_i)y)
\]

in ker \mathcal W. Diese Aussage benutzt die beiden gemischten Ausgaben mit genau derselben rechten Eingabe y.

Wir haben außerdem \mathcal W C² b(y)=\mathcal W C H(y), denn \mathcal W C d(y)=0. Da H(Y)⊂ker \mathcal W, ist π\mathcal W C² b(y)=0. Wenden wir π\mathcal W C auf K_i(y) an, folgt

\[
 \pi\mathcal W C^2 N_i y=-\pi\mathcal W C M_i y.
\tag{MN2}
\]

Für y∈U_0 erhalten wir eine Auswertung der rechten Seite ohne unbekannte Koordinaten:

\[
 \begin{aligned}
 \mathcal W C M_i y
 &=\mathcal W A_i C d(y)-\mathcal W C d(E_i y)\\
 &=\mathcal W A_i[b(Uy)+H(Zy)]\\
 &=-x_i Zy+x_0 E_i Zy.
 \end{aligned}
\]

Hier ist Zy∈D und der Term mit b(Uy) ist null, auch wenn Uy nicht in D liegt. Damit

\[
 \boxed{\pi\mathcal W C^2 N_i y=\pi(x_i Zy)\quad(y\in U_0).}
\tag{K5}
\]

Das ist eine gekoppelte zweite Rückkehridentität in den ursprünglichen Produktkoordinaten. Es wurden weder Produkte verschiedener Zerlegungen noch frei wählbare Ausgabefaktoren benutzt.

### 3.3 Auswertung mit der zweiten Rückkehr und Rangabschätzung

Für y∈U_0∩D⁻ mit R_i y∈U_0 und Zy∈D⁻ gilt wegen Kommutativität

\[
 Q_i C d(y)= C d(R_i y).
\]

Setze (K0) auf beiden Seiten ein und benutze Q_i d(Zy)=d(R_i Zy). Nach Ausmultiplizieren ergibt sich exakt

\[
 N_i Uy+C N_i Zy=b((U R_i-R_i U)y)+H((Z R_i-R_i Z)y).
\tag{K6}
\]

Zur Kontrolle: Die linke Seite der vorherigen Gleichung wird zu b(R_i Uy)+N_i Uy+H(R_i Zy)+C N_i Zy. Die rechte Seite ist b(U R_i y)+H(Z R_i y). Die rechten Terme in (K6) liegen in ker \mathcal W, auch wenn ihr H-Argument nicht in D liegt.

Definiere jetzt den gemeinsamen Unterraum

\[
 T=U_0\cap D^-\cap\bigcap_{i=1}^5 R_i^{-1}(U_0)
       \cap Z^{-1}(D^-\cap U_0).
\tag{T}
\]

Alle Rückziehungen sind linear. Ihr gesamter Kodimensionspreis ist höchstens

\[
 \operatorname{codim}T\le\lambda+k^-+5\lambda+(k^-+\lambda)
 =7\lambda+2k^-.
\]

Auf T sind (K6) und (K5) am Argument Zy gleichzeitig zulässig. Anwendung von π\mathcal W C auf (K6) und Benutzung von (MN) und (K5) liefert

\[
 \boxed{\pi(x_i(U+Z^2)y)=0\quad(y\in T,\ i=1,\ldots,5).}
\tag{K7}
\]

Insbesondere ist für Y_*=(U+Z²)(T)

\[
 \bigoplus_{i=1}^5 (x_i\otimes Y_*)\ \subseteq\mathcal L.
\]

Diese Summe ist direkt und disjunkt von x_0⊗Y. Nach (Ldim) folgt 5 dim Y_*≤m+e, also (K1). Auf T ist U injektiv nach §3.1. Die Abschätzung impliziert außerdem

\[
 \operatorname{rk}(Z|_T)\ge\dim T-(m+e)/5,
\]

denn U|_T=(U+Z²)|_T−Z²|_T und rk Z²|_T≤rk Z|_T. Es ist also nicht zulässig, Z als bloßen kleinen Rest zu behandeln.

Setze T_0=ker((U+Z²)|_T). Dann gilt die erste Ungleichung (K2). Mit λ=e+k≤29e/4 und k⁻≤25e/4 wird der gesamte Defektpreis

\[
 \tfrac15 e+7\tfrac{29}{4}e+2\tfrac{25}{4}e
 =\tfrac{1269}{20}e=63{,}45e.
\]

Damit erhalten wir die ausgeschriebene Version von (K2):

\[
 \boxed{\dim T_0\ge\tfrac45m-\tfrac{1269}{20}e.}
\tag{K2'}
\]

Beispielsweise ergibt e<m/200 aus (K2') dim T_0>0,48275m. Alle Schranken sind reelle Ungleichungen für ganzzahlige Dimensionen; keine Division durch eine Körpercharakteristik.

Für y∈T_0 ist Uy=−Z²y. (K0) wird

\[
 C d(y)=-b(Z^2 y)+d(Zy)+C b(Zy).
\]

Durch Umstellen folgt (K3), und V=d−b Z ist wegen der Injektivität von (b,d):Y⊕Y→F^r auf ganz Y injektiv. Im Gegensatz zu einer bloßen Dimensionsungleichung ist (K3) eine exakte Gleichung in F^r, mit demselben C für alle y∈T_0.

**Reichweite:** Aus (K3) folgt nicht, dass Z(T_0)⊂T_0, und auch nicht, dass V(Y) unter C invariant ist. Selbst wenn man eine weitere Rückkehr in T_0 verlangt, kann diese erneut bis zu codim T_0 Dimensionen kosten. Vor allem folgt aus (K3) weder ein zweidimensionaler Schnitt der E-Rückkehrräume noch ein von m unabhängiges annihilierendes Polynom für C. Seine Zahl verschiedener Diagonaleinträge ist über beliebigen Körpern nicht gleichmäßig beschränkt. Der alte Spektralweg darf hier nicht einfach eingesetzt werden.

### 3.4 Weiterer gemeinsamer Nullraum für die Differenz der inneren Rückkehren

**[neu hergeleitet]** Die volle gemischte Ausgabe lässt sich noch einmal direkt auf (K3) anwenden. Für alle y∈Y gilt

\[
 \mathcal W A_i V(y)=-x_i y,\qquad
 \mathcal W C_i V(y)=-x_i Zy,
\]

weil V=d−b Z und (B4) gilt. Für y∈T_0 ist wegen (K3) und C_i=C Q_i

\[
 C_i V(y)=Q_i V(Zy).
\]

Also gilt für alle t∈Z(T_0)

\[
 \mathcal W (Q_i-A_i)V(t)=0\quad(i=1,\ldots,5).
\tag{K8}
\]

Z ist auf T_0 injektiv: U ist auf T injektiv und U=−Z² auf T_0. Daher hat

\[
 T_1=T_0\cap Z(T_0)
\]

Dimension mindestens 2 dim T_0−m≥3m/5−1269e/10. Für y∈T_1 gilt einerseits (K8), andererseits

\[
 C(Q_i-A_i)V(y)=(Q_i-A_i)V(Zy)\in\ker\mathcal W,
\]

weil y∈T_0 und Zy∈Z(T_0). Alle fünf Differenzfamilien liegen somit im selben doppelten Nullraum

\[
 \boxed{\sum_{i=1}^{5}(Q_i-A_i)V(T_1)
 \subseteq \ker\mathcal W\cap\ker(\mathcal W C).}
\tag{K9}
\]

Dieser Raum hat Dimension höchstens m+e: Die Einschränkung von \(\mathcal W C\) auf B⊂ker \mathcal W ist injektiv, also hat sie auf ker \mathcal W Rang mindestens m. Somit folgt aus (K9) die weitere notwendige Ungleichung

\[
 \boxed{\dim\sum_{i=1}^{5}(Q_i-A_i)V(T_1)\le m+e.}
\tag{K10}
\]

Für e=o(m) ist dim T_1≥(3/5−o(1))m. Das ist ein weiterer konkreter Ansatzpunkt: Eine hinreichend große untere Schranke für den gemeinsamen Differenzproduktspann, oder eine Strukturfolgerung aus seinem kleinen Rang, könnte den Defekt erzwingen. Es gibt hier jedoch keine untere Schranke dafür. Die Diagonalen Q_i−A_i können in einem abstrakten Modell sogar identisch null sein. In einer echten Zerlegung würde das Verschwinden aller Differenzen auf bestimmten Koordinaten heißen, dass dort die beiden linken inneren Koeffizientenformen proportional sind. Die Behandlung dieser Möglichkeit mit der vollständigen gemischten Injektivität bleibt offen.

## 4. Neue Ableitungskopplung der beiden Rückkehrfamilien

Diese zweite Herleitung ist unabhängig von der Rangabschätzung in §3.3; sie benutzt dieselbe Koordinatenzerlegung S und (B4). Sie soll die genaue Wechselwirkung zwischen beiden Rückkehrfamilien sichtbar machen.

### 4.1 Domänen der Ableitung

Schreibe G_i=∂A_i=C_i−C A_i; das gilt, weil die x_i im Konstantenkörper gewählt wurden und a_i linear in z ist. Sei L_i=∂E_i die komponentenweise Ableitung der gewählten Fortsetzung E_i, in der ursprünglichen konstanten Basis von Y.

Definiere

\[
 D^\nabla=\{y\in D:\partial y\in D\}.
\]

Die Abbildung D→Y/D, y↦∂y mod D ist F-linear: ∂(c y)=c∂y+(∂c)y und der letzte Summand liegt in D. Also ist codim_Y D^∇≤2k. Auf D^∇ gilt die Ableitungsidentität

\[
 A_i d(y)=d(E_i y)+b(L_i y)-G_i b(y).
\tag{Diff}
\]

Beweis: Differenziere A_i b(y)=b(E_i y) als rationale Funktionengleichung; ∂b(y)=d(y)+b(∂y). Die Terme A_i b(∂y) und b(E_i ∂y) stimmen überein, da ∂y∈D. Dies erklärt auch die Unabhängigkeit von der Fortsetzung auf dieser Domäne. Eine Fortsetzung, die auf D null ist, hat an y∈D^∇ Ableitung null.

Für alle i sei

\[
 U_* =\{y:C_i d(y)\in S\ \text{für }i=0,\ldots,5\}.
\]

Da alle diese Vektoren im Ausgabekern liegen, gilt codim U_*≤6λ. Auf U_* definiere eindeutige U_i:Y⊃U_*→Y, Z_i:U_*→D durch

\[
 C_i d(y)=b(U_i y)+H(Z_i y).
\tag{Rep}
\]

U_0 als *Unterraum* aus §3.1 ist von U_0 als Indexnotation zu unterscheiden; für i=0 heißen die Abbildungen hier und im Folgenden weiterhin U und Z. Insbesondere ist Z_0=Z auf U_*.

Für y∈U_*∩D^∇ liefert (Diff) nach Multiplikation mit C_i und Anwenden von \mathcal W, verglichen mit (Rep) und (H+), für j≥1

\[
 \boxed{\mathcal W C_i G_j b(y)=x_i L_j y+x_j Z_i y-x_0 E_j Z_i y.}
\tag{DG}
\]

Hier für i=0 ist x_i=x_0, Z_i=Z. Die Gleichung verwendet \mathcal W C_i d(E_j y)=0, also ausdrücklich die zweite Brent-Nullgleichung. Insbesondere sind die sechs Bilder in (DG) keine voneinander unabhängigen frei einsetzbaren lokalen Rückkehrdaten.

### 4.2 Vergleich zweier Rückkehren auf denselben Koordinaten

Wähle y∈U_*∩D^∇, so dass E_i y∈U_*∩D^∇ für alle i=1,…,5. Dieser Unterraum hat Kodimension höchstens 6(6λ+2k); man schneidet einmal die Ausgangsbedingung und fünf Rückziehungen. Für i≠j, i,j≥1 gilt

\[
 C_iG_j-C_jG_i=C(C_jA_i-C_iA_j).
\]

Angewandt auf b(y), und C_j=G_j+C A_j benutzt, wird daraus

\[
 (C_iG_j-C_jG_i)b(y)
   = C G_j b(E_i y)-C G_i b(E_j y).
\tag{Wedge}
\]

Die beiden C²-Terme heben sich auf: E_i,E_j sind auf diesen Argumenten echte Rückkehren; b(E_j E_i y)=A_j A_i b(y)=b(E_i E_j y). Dies ist genau die gemeinsame Produktkoordinatenkopplung, die in einem bloß abstrakten Paar-Rangmodell nicht vorhanden ist.

Wende \mathcal W auf (Wedge) an, setze (DG) links und rechts ein und vergleiche die x_i- und x_j-Komponenten:

\[
 \boxed{Z_i y=L_i y+Z E_i y,\qquad Z_j y=L_j y+Z E_j y.}
\tag{Dret}
\]

Zur Vorzeichenkontrolle: Die x_i-Komponente links lautet L_j y−Z_j y, rechts −Z E_j y. Die x_j-Komponente links lautet Z_i y−L_i y, rechts Z E_i y. Die x_0-Komponente liefert die erwartete abgeleitete Kommutativität; sie wird hier nicht zusätzlich ausgewertet. Für jedes i gibt es ein j≠i. Es gibt keine Division durch 2.

Ist zusätzlich y∈D⁻ und R_i y∈U_0, dann gilt C_i d(y)=C d(R_i y). Eindeutigkeit in S ergibt Z_i y=Z R_i y. Zusammen mit (Dret) folgt (K4). Eine gemeinsame gültige Domäne für alle fünf Gleichungen ist

\[
 T_\nabla=(U_*\cap D^\nabla)\cap
 \bigcap_{i=1}^5 E_i^{-1}(U_*\cap D^\nabla)\cap D^-\cap
 \bigcap_{i=1}^5 R_i^{-1}(U_0).
\]

Ihr Kodimensionspreis ist höchstens 6(6λ+2k)+k⁻+5λ=41λ+12k+k⁻=O(e). Bei sublinearem Defekt ist also auch diese Kopplung auf einem fast vollen rechten Raum gültig. E_i und R_i wirken auf denselben rechten Koordinaten y; für zwei unabhängige y_0,y_1 in T_∇ gilt (K4) simultan für beide Spaltengruppen der Rückkehrräume. Aus der Identität folgt jedoch keine Rangabsenkung dieser zwei Spaltengruppen: Z ist nicht als Skalar, und L_i nicht als null oder als Abbildung in einen festen kleinen Raum bekannt. Insbesondere ist eine Ableitung von E_i in Charakteristik 2 nicht automatisch null.

### 4.3 Charakteristik 2 und Körperkontrolle

- Die beiden inneren Zeilen haben Determinante 1; alle vier Kontraktionen bleiben in Charakteristik 2 korrekt (−1=1). Der Übergang von K nach K(w,z) ist rein transzendent. Die Faktoren bleiben konstant bezüglich z, die x_i liegen in K(w).
- H+ und H− verwenden den Koeffizienten von x_i relativ zur unabhängigen Richtung x_0. Auch wenn Plus und Minus zusammenfallen, kann ein x_i y-Term nicht mit einem x_0 y'-Term für y≠0 verschwinden.
- In (K6), (K7), (Wedge), (DG) werden nur Addition, Subtraktion und Kommutativität von Diagonalen verwendet. In (Wedge) verschwinden die beiden gleichen C²-Terme auch in Charakteristik 2. Es wird nicht durch 2 dividiert.
- Die formale erste Ableitung ist eine Derivation von K(w,z) in jeder Charakteristik. Der Kodimensionsschluss für D^∇ ist deshalb unverändert. Wir benutzen keine Identifikation des Ableitungskerns mit K(w); keine Perfektheit, kein algebraischer Abschluss und keine unerlaubte Abstiegsaussage.
- Die Anzahlschranken in §3 sind Divisionen ganzer Dimensionen als reelle Zahlen, keine Operationen im Körper.

Damit sind die neuen notwendigen Identitäten einschließlich Charakteristik 2 hergeleitet. Unabhängige Gegenlesung bleibt erforderlich.

## 5. Modellprüfung: Was die neuen Bedingungen noch nicht erzwingen

### 5.1 Das alte Modell

Die statische Familie aus der Kernstabilitätsdatei nimmt für m≥676 die Exponenten 0,1,3,7,15,L, L=5+⌊√m⌋≥31, und B als Polynome vom Grad <m. Alle Auswertungspunkte können bezüglich z konstant gewählt werden. Sie erfüllt k=ρ=l=L, δ=0, h=4L, den lokalen Quadrikenausschluss und (Q). Die ursprünglichen Ableitungen wären dort null. Insbesondere scheitert \mathcal W C_i b(y)=x_i y für y≠0. H(D) in §3.1 wäre null und C nicht invertierbar; die echte gemeinsame zweite Rückkehrbilanz ist nicht vorhanden. Das Modell erfüllt die neue nichtentartete Kopplung also nicht. Es wäre irreführend, ihm lediglich Z=0 zuzuordnen und dann die isolierte Formel (K4) als bestanden zu werten.

### 5.2 Ein erweitertes Modell für die reduzierte Kopplung

**[neu konstruiert; kein Verfahren]** Wir geben nun eine Familie, in der die Koordinatenkopplung (K0) tatsächlich vorhanden ist, die beiden Nullfamilien stimmen, die Injektivitäten von H|_D, V und U auf der jeweiligen Domäne stimmen und (K1)–(K4) gelten. Die volle gemischte Injektivität wird ausdrücklich nicht behauptet. Das Modell dient dazu, den zusätzlichen Informationsgehalt der reduzierten Identitäten gegenüber den alten statischen Bedingungen zu testen.

Arbeite über einem beliebigen unendlichen Konstantenkörper K_c, bei Bedarf einer rein transzendenten Erweiterung der gewünschten Charakteristik, und F=K_c(z). Wähle γ,δ,η≠0 mit δ≠γ, η≠γ; kein Unterschied zwischen δ und η nötig. Benutze drei Faserarten

\[
 (\alpha_1,\beta_1)=(\gamma,\gamma),\quad
 (\alpha_2,\beta_2)=(\delta,\gamma),\quad
 (\alpha_3,\beta_3)=(\gamma,\eta).
\]

Hier sind α_j,β_j Skalare, nicht die ursprünglichen Zerlegungsformen. Insbesondere

\[
 (\alpha_j-\gamma)(\beta_j-\gamma)=0,
 \quad\alpha_j\beta_j=\gamma(\alpha_j+\beta_j)-\gamma^2.
\tag{Fib}
\]

Wähle L wie in §5.1, e∈{2L,2L+1,2L+2} so, dass r=8m+e durch 3 teilbar ist, und N=r/3 verschiedene Auswertungspunkte t_s∈K_c. Wir haben N>m+L. Die Produktkoordinaten sind Paare (s,j), 1≤s≤N, 1≤j≤3. Sei T die Polynomvariable (nicht der Unterraum aus (T)),

\[
 \mathcal A=\langle 1,T,T^3,T^7,T^{15},T^L\rangle,\qquad
 \mathcal B=\{f\in F[T]:\deg f<m\}.
\]

Schreibe A_x(T) für die durch die sechs linken Koeffizienten von x bestimmte Linearkombination; f_y(T) für das Polynom mit den m rechten Koeffizienten von y. Setze die tatsächlichen linearen Pencils

\[
 a(x)_{s,j}=(1+z\alpha_j) A_x(t_s),\quad
 b(y)_{s,j}=(1+z\beta_j) f_y(t_s).
\]

Die Ableitungen sind a'(x)_{s,j}=α_j A_x(t_s), d(y)_{s,j}=β_j f_y(t_s). Alle Fasergewichte a_0, a'_0, b-Gewicht und d-Gewicht sind nichtnull. Normiert ist A_i=Q_i die Multiplikation mit dem jeweiligen Monom in T, und C_{s,j}=α_j/(1+zα_j). Das Modell hat originale Koeffizientenpencils von Grad eins, nicht bloß frei gewählte Ableitungen. Sie entsprechen zwei inneren Koordinaten mit Nullprodukten wie in (B4), aber keine Zerlegung wird daraus behauptet.

Die Faservektoren 1, α+β, α sind linear unabhängig: Subtraktion der ersten Zeile von der zweiten und dritten in der Matrix mit diesen drei Spalten liefert als Determinante ±(δ−γ)(η−γ)≠0. Das gilt auch in Charakteristik 2. Ebenso sind die Faservektoren 1,β unabhängig. Also ist die volle rechte Abbildung (b,d) injektiv, da Auswertung auf N>m Punkten injektiv ist und die beiden Fasergewichte 1+zβ,β unabhängig sind.

**Stern- und Quadrikenprüfung.** Die normierten Produktspannen sind Polynomspannen wie im alten Modell, nun mit drei identischen Monomwerten pro t_s und invertiblen Fasergewichten. Somit sind die Sternränge ρ=l=L, δ=0, h=4L und D=D⁻=Polynome vom Grad <m−L. Zur Kontrolle von h: F_1 ist Multiplikation mit T^L modulo Grad <m; die übrigen F_i sind Abwärtsschiebungen S^{L−e_i} F_1, mit e_i∈{1,3,7,15}. Diese Schiebungen kommutieren. Die H-Ausgänge erfüllen die eine Summenrelation mit Koeffizient 1 auf der ersten Komponente; der Stern selbst hat Rang 4L. Das ergibt h=4L auch in Charakteristik 2. Die alten Ungleichungen gelten mit e≥2L, insbesondere h−l=3L≤5e und k=L≤25e/4. Weil N>m+L, kann kein nichtnull Produkt zweier Polynome mit den relevanten Graden auf allen N Punkten verschwinden. Der Quadrikentest bleibt bestehen: Die 21 Paarsummen der sechs Exponenten sind verschieden, und jedes nichtnull rechte Kernpolynom ist an mehr als 2L verschiedenen t_s nichtnull. Also verschwindet auf dessen aktivem Träger keine nichtnull linke Quadrik. Für jedes unabhängige Paar in D gilt (Q). Das Paar 1,T hat sogar Summenrang genau 11. Die Wiederholung pro Faser verändert diese Ränge nicht. Es gilt dim D/m→1, e/m→0.

**Konstanter Ausgabefaktor mit beiden Nullfamilien.** Schreibe P für die Auswertungen der Polynome vom Grad <m+L. Definiere W zunächst als null auf den beiden Fasergewichtskopien 1·P und (α+β)·P. Ihre direkte Summe hat Dimension 2(m+L)≤2m+e. Definiere zusätzlich W(α·f_y)=x_0 y für alle y∈Y. Wegen der Faserunabhängigkeit kollidiert dies nicht mit den beiden Nullkopien. Erweitere W beliebig zu einer surjektiven Abbildung auf F^{6×m} mit Kerndimension 2m+e: Man hat genügend freie Basisvektoren, denn die bereits verlangte Kerndimension ist höchstens 2m+e und die bereits vorgeschriebene Bilddimension m. Alle Basiswahlen können über K_c getroffen werden, so dass W konstant bezüglich z ist. Die Argumentation ist eine lineare Konstruktion, keine Rangsuche.

Die Produkte a(x) b(y) haben Fasergewicht 1+z(α+β)+z²αβ; die Produkte a'(x)d(y) haben Gewicht αβ. Wegen (Fib) liegen beide in den beiden Nullkopien. Somit gelten tatsächlich beide Nullgleichungen in (B4). Ferner gilt W(a'_0 b(y))=W(α f_y)=x_0 y und W(a_0 d(y))=W(β f_y)=−x_0 y. Das sind die beiden gemischten Gleichungen für x_0. Für i≥1 werden sie ausdrücklich nicht gefordert und gelten nicht.

**Koordinatenzerlegung und reduzierte Kopplung.** Setze

\[
 q_j=\frac{\beta_j}{1+z\beta_j},\quad c_j=\frac{\alpha_j}{1+z\alpha_j},\quad
 v_* =\frac{\gamma}{1+z\gamma},\quad u_*=-v_*^2.
\]

Nach (Fib) gilt (c_j−v_*)(q_j−v_*)=0, also c_j q_j=u_*+v_*(c_j+q_j). Daraus folgt komponentenweise für jedes y

\[
 C d(y)=u_* b(y)+v_* H(y).
\tag{FibRet}
\]

Hier sind b und H unabhängig als Fasergewichtskopien: Nach Division durch das nichtnull b-Gewicht sind ihre Fasergewichte 1 und c+q; diese sind unabhängig, denn die Möbiustransformation ist injektiv und die Faserarten 1 und 2 haben dasselbe q, aber verschiedene c. Insbesondere ist H injektiv und B∩H(Y)=0. Die Räume S=B⊕H(D) und U_0 sind wie in §3 tatsächlich definiert; aus (FibRet) und v_*≠0 folgt U_0=D. U=u_* I und Z=v_* I auf D, beide injektiv. Fortsetzungen mit Z(Y)⊂D können außerhalb D beliebig gewählt werden. Auf D ist U+Z²=0. Deshalb gelten (K1), (K2') und (K7) auf dem dort definierten T, sogar mit Rang 0 in (K1). T enthält bzw. ist hier der Gradraum <m−2L. Die Identität (K3) gilt komponentenweise: V=d−b Z und C V=V Z auf D folgt unmittelbar aus (FibRet). V ist injektiv, da (b,d) injektiv ist.

Weiter ist E_i=R_i die Monommultiplikation auf D, ihre Fortsetzungen können konstant gewählt werden, L_i=0. Auf dem Raum der gemeinsamen doppelten Rückkehren gilt (Rep) mit U_i=u_* E_i, Z_i=v_* E_i. Somit gelten (Dret) und (K4), und auch die rein koordinatenweisen Kopplungen (K6) und (Wedge) auf ihren zulässigen Domänen. Bei diesem Modell ist G_i=0; die beiden Seiten von (Wedge) sind null. Gerade der Nullwert von G_i darf in einer echten Zerlegung nicht aus den gemischten Gleichungen folgen.

**Die genaue noch ausgenutzte Freiheit.** Für y∈D und i≥1 ist

\[
 \mathcal W C_i b(y)=\mathcal W C b(E_i y)=x_0 E_i y\ne x_i y\quad(y\ne0).
\]

Die gesamte gemischte Produktfamilie dot a(x)⊙b(y) hat im Modell sogar nur eine Fasergewichtskopie eines Polynomspanns der Dimension m+L: Ihr Gewicht ist α(1+zβ), unabhängig von i. Damit verletzt sie die notwendige Injektivität X⊗Y→F^r/P der Vorarbeit, deren Rang 6m betragen müsste. Infolgedessen gelten die vollständigen Ausgabegleichungen (MN), (H+), (H−), (DG) und (K5) nicht als ganzes im Modell. Es gilt die **reduzierte** Folgerung (K7) trivial, nicht der gesamte Herleitungsweg. Auch (K8)–(K10) gelten als reduzierte Bedingungen, da Q_i−A_i=0. Die Modellprüfung darf nicht als Gegenbeispiel gegen die vollständige Brücke A aus allen Brent-Gleichungen bezeichnet werden.

Dieses Modell zeigt insbesondere, dass sogar eine tatsächliche gemeinsame zweite Null-Rückkehr (K0), hohe Ränge von U,Z, die exakte Verschränkung (K3) auf einem fast vollen Raum und die Ableitungskopplung (K4) zusammen mit den bisherigen statischen Bedingungen den Zweifachschnitt nicht durch eine rein koordinatenweise/formale Dimensionsrechnung erzwingen. Es zeigt nicht, dass die fehlenden gemischten Ausgabegleichungen keine entscheidende zusätzliche Restriktion liefern könnten.

## 6. Offener Schritt und Abbruchregel

Der ursprüngliche Angriffspunkt hat sich verschoben. Die alte Brücke A verlangt eine Paar-Rangabsenkung aus einem fast vollen D. Wir haben nun einen konkreten globalen Zusatz, der die zweite innere Richtung und alle fünf linken Richtungen gleichzeitig erfasst:

1. S=B⊕H(D) ist fast der ganze Ausgabekern; C d(Y) liegt bis auf λ Dimensionen darin.
2. Die Projektion der fünf gemischten Ausgaben in den **selben** Raum \mathcal W C ker \mathcal W liefert (K7). Dies erzwingt U+Z²=0 auf T_0 von großer Dimension, und nicht lediglich eine lokale Dimensionsbedingung.
3. Auf T_0 gilt C V(y)=V(Zy). Auf T_1 gilt zusätzlich (K9), d.h. alle fünf Differenzfamilien liegen im gemeinsamen doppelten Nullraum. Auf T_∇ gilt Z(R_i−E_i)y=L_i y. Die beiden Räume können geschnitten werden, wobei sich die Kodimensionskosten addieren. Für e=o(m) verbleibt ein Raum der Dimension mindestens (4/5−o(1))m.
4. Trotzdem bleiben die zurückkehrenden E_i als Abbildungen in Y groß. Weder Z noch seine Ableitung sind Skalaroperatoren. Ein großer partieller Verschränkungsraum ist keine Invarianz und liefert kein festes Spektrum. Das erweiterte Modell besitzt alle reduzierten Kopplungen und weiterhin Paar-Summenrang ≥11.

**Exakt offene Beweisfrage:** Lässt sich die Injektivität der vollständigen gemischten Familie, also die gleichzeitige Unabhängigkeit der sechs Ausgaben \mathcal W C_i b(y)=x_i y (und entsprechend \mathcal W A_i d(y)=−x_i y), *zusätzlich* zu (K3), (K4) und den Rückkehrdomänen so ausnutzen, dass ein Paar E_{y_0}X,E_{y_1}X mindestens zwei Dimensionen teilt oder ein linearer Defektpreis folgt? Die bisherige Rechnung hat diese Injektivität zum Ableiten von (K1) und (K4) eingesetzt, aber nicht ihre volle globale Struktur auf den dadurch gefundenen Unterräumen ausgeschöpft. Das Modell in §5.2 kann diese Injektivität nicht erfüllen. Ein Gegenmodell, das zusätzlich die volle gemischte Injektivität und alle hier hergeleiteten Bedingungen erfüllt, ist nicht konstruiert. Insbesondere ist die Möglichkeit, dass (B4) mit der Kernstabilität allein bereits eine universelle Steigung erzwingt, weiter offen.

**Empfohlene Gegenlesung (kein weiterer Angriff in dieser Datei):** zuerst §3.2–3.4 (gemeinsamer Ausgangsquotient, K_i, K5, K6, K7, K9 und die Kodimensionspreise); dann §4.1–4.2 (D^∇, Fortsetzungsunabhängigkeit, gemischte Vorzeichen); zuletzt die exakte Faserrechnung und Reichweite des Gegenmodells. Die Konstante in (K2') ist 1269/20. Ein Fehler oder eine Lücke in einem dieser neuen Glieder wäre vor jeder Weiterverwendung zu korrigieren.

**Abbruch gemäß Auftrag:** kein universelles ε>0 behauptet; keine Folgerung für kleine Einzelformate. Nur neue notwendige Identitäten und eine Barriere gegen die Reduktion auf diese Identitäten. Außerhalb der Stufen, ungeprüft, kein Status.
