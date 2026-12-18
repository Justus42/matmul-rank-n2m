Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Bei \(u=4,\ \lvert I\rvert=23\) lässt die geschärfte Quotientenbilanz nur \((M,c)=(11,0)\) und \((12,0)\) zu. In beiden Fällen \(z=0\). | hergeleitet | Keiner für die Bilanz, relativ zu den Eingängen. |
| \(M=11\) fällt auch mit der einen stationären Zusatzrichtung. \(M=12,\ \dim Q=12\) fällt ebenfalls. | hergeleitet, Prosabeweis mit konstanten Brent-Koeffizienten | Unabhängig gegenlesen, insbesondere die Trägerrechnung bei einer stationären Zusatzrichtung von Rang drei. |
| Der Block muss mindestens drei bewegliche linke Stützstellen haben. Beide Kronecker-Typen erlauben auf Hüllenebene zwei disjunkte dreidimensionale Räume, deren Summe in jeder Richtung vollen Kontraktionsrang hat. | hergeleitet | Den beweglichen Raum aus den tatsächlichen 23 Blocktermen erzwingen oder widersprechen. |
| Rest: \(M=12,\ c=z=0,\ \dim Q=11\), mit genau einer zusätzlichen **nichtreinen linearen Abbildung** im Quotienten, nicht einer stationären Zusatzzeile. | offen, Zahlenprofil und notwendige Form | Diese Abbildung und den beweglichen Ausnahmeraum über die unprojizierte Brent-Identität koppeln. |

# M3b: der Rand \(u=4,\ \lvert I\rvert=23\) für \(\langle3,3,15\rangle\)

**übernommen (Quelle).** Lesestand: [Commit `62045686fe2180ba0bc6b39cdbe75fab16438255` von main](https://github.com/Justus42/matmul-rank-n2m/commit/62045686fe2180ba0bc6b39cdbe75fab16438255). Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/moonshots/auftrag-chatgpt-m3b-rand-u4.md), [Brent außerhalb der Hülle, §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/moonshots/chatgpt-333-brent-ausserhalb-huelle.md), [Opus M3, §§2, 4–5](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/moonshots/opus-m3-rand-333.md), [unter 16](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/format-npm/chatgpt-333-unter-16.md), [Schwelle 16](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/format-npm/chatgpt-333-schwelle-16.md), [(MM)](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md) und [(SÄT)](https://github.com/Justus42/matmul-rank-n2m/blob/62045686fe2180ba0bc6b39cdbe75fab16438255/erkundung/format-npm/fable-critical-pairs.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean und keine Suche nach echten Verfahren. Alle Ausschlüsse sind relativ zur vorausgesetzten Randreduktion. Grundkörpererweiterungen und generische Richtungen sind wie im Vorgängerbericht zu verstehen; die linearen Argumente benutzen keine Einschränkung der Charakteristik.

## 1. Die Paare \((M,c)\) und der Gewinn aus konstanten Brent-Koeffizienten

**übernommen (Quelle).** Aus dem Vorgängerbericht: \(\dim Y_0^*=10\), \(Q=(X^*\otimes Y_0^*)/D\), wobei \(D\) von den 19 eingeschränkten gewöhnlichen Ausgabeformen aufgespannt wird; \(\Pi\) ist die Quotientenabbildung. Für \(p\in V^*\) heißt die \(i\)-te projizierte Zeile \(Z_i(p)\in Q\otimes V^*\), und \(Z_i(p)(v)=\Pi(L_i(p)\otimes\beta_i(v))\) für \(v\in V\); dabei sind \(\beta_i(v)\) bereits auf \(Y_0\) eingeschränkt. \(M\) zählt die gemischten Terme außerhalb des Blocks (Linksrang mindestens zwei), \(A\) den stationären Zeilenspann der übrigen, \(c=\dim(A_F\cap(Q_F\otimes Fp))\), \(z\) die Zahl der auf \(Y_0\) verschwindenden gewöhnlichen Formen. \(E=92-23-3\cdot19=12\).

**hergeleitet.** Direkt aus den alten Ungleichungen \(c\le1\), \(M\ge q-c\), \(q\ge11+z\) und \(3c\le12-M+3z\) bleiben zunächst die vier Paare \((11,0),(11,1),(12,0),(12,1)\). Tatsächlich ist \(\dim A\le E-M\), **auch wenn** \(\psi_\gamma|_{Y_0}=0\). Vor dem Kürzen enthält der rechte Spann der Klasse den dreidimensionalen Raum \(V^*\otimes K\psi_\gamma\). Dieser liegt als ganzer im Kern der zusammengesetzten linearen Abbildung „rechts kürzen, mit \(\ell_\gamma\) multiplizieren, modulo \(D\) gehen“: durch die rechte Kürzung, wenn \(\psi_\gamma|_{Y_0}=0\), und sonst durch den Quotienten. Bei \(s_\gamma\) Termen kostet die Klasse also höchstens \(s_\gamma-3\) Dimensionen. Nach Summation und Zählen der übrigen stationären Terme ergibt sich die Behauptung. Folglich \(c=0,\ M\in\{11,12\}\). Bei \(M=11\) folgt \(q=11,\ z=0\); bei \(M=12\) wären \(q=11\) oder \(12\) möglich.

**hergeleitet.** Brent liefert mehr als eine Inklusion für jedes einzelne \(p\). Für eine **feste** Ausgabeform \(\phi\) auf \(X\otimes Y\) gilt gleichzeitig für alle \(p\):
\[
 [\phi|_{X\otimes Y_0}]\otimes p=\sum_{i\notin I}\phi(C_i)Z_i(p).
\]
Mit anderen Worten: Im Raum linearer Abbildungen \(V^*\to Q\otimes V^*\) enthält der Spann der \(Z_i\) den reinen Unterraum \(\mathscr P=\{p\mapsto q\otimes p:q\in Q\}\). Die Koeffizienten hängen nur von \(\phi\), nicht von \(p\) ab. Stationäre Zeilen kann man auf Ebene dieser Abbildungen modulo \(\operatorname{Hom}(V^*,A)\) entfernen. Da \(c=0\), bleibt \(\mathscr P\) injektiv. Bei genau \(q\) gemischten Zeilen bilden ihre Bilder eine Basis dieses reinen Raums.

## 2. Der Fall \(M=11\): auch eine stationäre Zusatzrichtung reicht nicht

**hergeleitet.** Falls \(A=0\), gilt unverändert der Rechtsträgerwiderspruch des Vorgängers. Andernfalls schreibe \(A=K A_0\), interpretiere \(A_0\in Q\otimes V^*\) als Abbildung \(V\to Q\), und wähle aus §1 die Basis \(q_1,\ldots,q_{11}\) von \(Q\). Dann
\[
  \Pi(L_i(p)\otimes\beta_i(v))=q_i p(v)+A_0(v)\lambda_i(p)
  \qquad(p\in V^*,\ v\in V),
\]
mit konstanten linearen Formen \(\lambda_i\) auf \(V^*\). Ist \(L_i\) singulär, setzt ein Nichtnullvektor in seinem Kern rechts \(q_i\otimes p+\lambda_i(p)A_0=0\). Dann ist \(\lambda_i(p)\ne0\) und \(A_0\) hat Rang eins mit Bild \(Kq_i\). Es gibt deshalb höchstens einen singulären \(L_i\).

**hergeleitet.** Wenn \(\operatorname{rk} A_0\le2\), wähle \(0\ne v\in\ker A_0\). Für invertibles \(L_i\) ist \(\Pi(X^*\otimes K\beta_i(v))=Kq_i\). Bei einem möglicherweise singulären \(L_i\) enthält das entsprechende Bild jedenfalls \(q_i\) (setze \(p(v)=1\)). Eine lineare Relation der elf \(\beta_i(v)\) mit nichtnulligem Koeffizienten am singulären Index würde dessen Bild in den Spann aller übrigen \(q_i\) legen; eine Relation ohne diesen Index scheitert bereits an der Unabhängigkeit der übrigen \(q_i\). Somit wären elf Vektoren in \(Y_0^*\) unabhängig.

**hergeleitet.** Bleibt \(\operatorname{rk} A_0=3\); insbesondere sind alle \(L_i\) invertibel. Schreibe \(A_0(v)=\sum_i w_i(v)q_i\) und \(J=\{i:w_i\ne0\}\). Für \(x\in X^*\) definiere \(f_i(v)(x)=(L_i^{-1}x)(v)\) und \(g_i(x)=\lambda_i(L_i^{-1}x)\). Für generisches \(v\) sind alle \(w_i(v)\), \(i\in J\), nichtnull und die elf \(\beta_i(v)\) haben eine nichttriviale Relation \(\sum_i d_i\beta_i(v)=0\). Anwendung von \(\Pi(x\otimes-)\) gibt komponentenweise
\[
  d_i f_i(v)=-w_i(v)\sum_j d_j g_j .
\]
Die Summe rechts ohne \(w_i(v)\) ist nicht null, sonst wären alle \(d_i=0\). Damit ist der Träger der Relation genau \(J\), und sämtliche \(f_i(v)\) für \(i\in J\) sind proportional. Für generisches \(v\) gilt dies identisch. Da die \(f_i\) Isomorphismen sind, folgt \(f_i\propto f_j\) als lineare Abbildungen (ein Endomorphismus, der jede Gerade erhält, ist skalar). Durch inverse Skalierung von linkem und rechtem Faktor dürfen wir auf \(J\) denselben \(L\) und damit dasselbe \(f\) annehmen. Die Gleichung zeigt nun \(d_i\propto w_i(v)\) mit einem gemeinsamen Proportionalitätsfaktor, also
\[
 \sum_{i\in J} w_i(v)g_i=-f(v).
\]
Diese letzte, lineare Identität in \(v\) gilt für alle \(v\).

**hergeleitet.** Setze \(W=\operatorname{im}A_0\), \(\dim W=3\). Ändere die Basis innerhalb des Spanns der \(q_i\) für \(i\in J\) so, dass die ersten drei neuen Basisvektoren \(W\) aufspannen; die übrigen Basisvektoren außerhalb \(J\) bleiben fest. Die gemischten Zeilen auf \(J\) dürfen mit denselben konstanten Koeffizienten kombiniert werden: Wegen des gemeinsamen \(L\) bleiben sie von der Form \(\Pi(L(p)\otimes\beta(v))\). Für \(q\in W\) bezeichne \(\beta_q\) die entsprechende linear kombinierte rechte Abbildung. Die letzte Identität liefert für \(a,v\in V\)
\[
 \Pi(L(p)\otimes\beta_{A_0(a)}(v))=A_0(a)p(v)-A_0(v)p(a).
\]
Sei \(U_W\) der Spann dieser rechten Vektoren über alle \(a,v\). Die lineare Abbildung \(V\otimes V\to U_W,\ a\otimes v\mapsto\beta_{A_0(a)}(v)\) hat Rang mindestens drei: Nach der festen linearen Abbildung \(y\mapsto (p\mapsto\Pi(L(p)\otimes y))\) und Identifikation von \(W\) mit \(V\) ist ihr Bild der Spann der drei unabhängigen alternierenden Paare \(e_s\otimes e_t-e_t\otimes e_s\), \(s<t\). Dies gilt auch in Charakteristik zwei. Außerdem \(\Pi(X^*\otimes U_W)\subset W\), weil \(L\) invertibel ist.

**hergeleitet.** Für jeden der acht anderen Basisvektoren \(q_i\) geht nach Quotientieren durch \(W\) sein gesamter rechter Träger auf genau \(K[q_i]\) (invertibles \(L_i\) und die Zusatzrichtung verschwindet). Wähle je einen rechten Vektor mit nichtverschwindendem Bild, d. h. mit nichttrivialer Abbildung \(x\mapsto[\Pi(x\otimes y)]\). Diese acht Vektoren sind unabhängig modulo \(U_W\): Eine Relation würde unter Anwendung auf jedes \(x\) wegen der unabhängigen \([q_i]\) alle Koeffizienten null machen. Also \(\dim Y_0^*\ge\dim U_W+8\ge11\), Widerspruch. Damit fällt \((11,0)\) auch bei \(\dim A=1\).

## 3. \(M=12\): wo der alte Rechtsträgerwiderspruch endet

**hergeleitet.** Hier \(A=0\). Bei \(q=12\) wären alle zwölf Zeilen linear rein, also gäbe es nach derselben ursprünglichen Rechtsträgerrechnung zwölf unabhängige rechte Richtungen in Dimension zehn. Folglich \(q=11\), und aus \(q\ge11+z\) folgt \(z=0\) sowie \(\dim D=19\). Falls der gesamte Abbildungsspann rein wäre, könnte man elf der ursprünglichen Reihen mit unabhängigen \(q_i\) wählen, und der Rechtsträgerwiderspruch wäre wieder da.

**hergeleitet.** Somit müssten die zwölf linearen Abbildungen unabhängig sein und sich schreiben als
\[
  Z_i(p)=q_i\otimes p+\lambda_i B(p)
\]
mit **konstanten Skalaren** \(\lambda_i\), einer einzigen linearen Abbildung \(B:V^*\to Q\otimes V^*\) außerhalb \(\mathscr P\) und \(q_i\in Q\). Mindestens zwei \(\lambda_i\) sind nichtnull: Andernfalls wären die elf übrigen ursprünglichen Zeilen eine reine Basis. Anders als in §2 muss \(B(p)\) nicht in einer festen Geraden \(K A_0\) liegen. Eine Relation \(\sum d_i\beta_i(v)=0\) führt hier nicht zur separierbaren Identität aus §2: Der Zusatz ist \(B(L_i^{-1}x)(v)\) bei invertiblen \(L_i\), also abhängig von der jeweiligen linken Abbildung, und invertible \(L_i\) sind hier auch nicht ohne weiteres gesichert. Das ist die konkrete Bruchstelle, kein Beweis der Realisierbarkeit dieses Falls.

## 4. Bewegung im Siebenerraum

**übernommen (Quelle).** \(H_0\subset (X/N)^*\otimes U^*\) hat Dimension sieben, \(\dim U^*=5\). Sein Kontraktionsbüschel hat überall Rang fünf; die Kronecker-Typen sind \((1,4)\) und \((2,3)\), wie bei Opus §2. Der bewegliche Ausnahmedual \(S'_I(p)\subset H_0\) hat Dimension drei. Nach Wahl einer festen generischen affinen Normierung im Block hat der rohe Konduktor die Form \(C(p)=\{h\in H : z(p)h\in H\}\), mit \(H\) dem konstanten Bild von \(H_0\) in den Blockkoordinaten, \(z(p)\) dem Quotienten der beiden linken Auswertungen und \(\langle 1,z(p)\rangle=\mathcal A_I\). Das folgt aus (SÄT) wie im Vorgänger §4: Die Ausgabediagonale kürzt sich beim Hin- und Rücktransport weg; \(C(p)\subset \mathcal A_I C(p)\) liefert nach Rücktransport einen Unterraum von \(S'_I(p)\).

**hergeleitet.** Auf einer gewöhnlichen Klassenebene \(E_\gamma\) bleibt \(H_0\) injektiv, da \(N\not\subset E_\gamma\). In (MM) kostet der gewöhnliche Teil höchstens 18, die zwei Schnitte kosten weitere sechs. Daher muss die Summe der beiden Ausnahmeräume dort exakt sechs Dimensionen beitragen, auch modulo dem gewöhnlichen Teil. Insbesondere schneiden sich \(S'_I(p_1)\) und \(S'_I(p_2)\) trivial für das generische (MM)-Paar. Seien nur \(s\) Koordinaten von \(z\) nicht konstant. Dann liegt der Unterraum von \(C(p_1)\), der auf diesen \(s\) Koordinaten null ist, auch in \(C(p_2)\): Für diese Vektoren ist \(z(p_1)h=z(p_2)h\). Weil \(\dim C(p_1)\ge3\), blieben mindestens \(3-s\) gemeinsame Dimensionen. Also \(s\ge3\). Bei genau drei beweglichen Koordinaten ist die Auswertung von \(C(p_1)\) auf ihnen injektiv und \(\dim C(p_1)=3\), also ist sie ein Isomorphismus auf den Dreierraum. Dies ist eine notwendige Bedingung, keine Konstruktion beweglicher Stützstellen.

**hergeleitet.** Beide Kronecker-Typen lassen den nötigen Rang auf Hüllenebene zu. Für einen Block \(L_\epsilon\) hat der Kernvektor in homogenen Koordinaten \([\alpha:\beta]\) die Monome vom Grad \(\epsilon\) als Einträge bis auf Vorzeichen und Reihenfolge. Eine Hyperbene \(H'\subset H_0\) enthält den ganzen zweidimensionalen Kern in einer Richtung genau dann, wenn ihr definierendes Funktional an **beiden** Kernvektoren null ist. Wähle in den beiden Blöcken jeweils eine Endkoordinate, so dass die Werte \(\alpha^{\epsilon_1}\) und \(\beta^{\epsilon_2}\) sind. Sie haben keine gemeinsame projektive Nullstelle. Somit kontrahiert der Sechserraum \(H'\) in jeder Richtung auf ganz \(U^*\), für \((1,4)\) wie \((2,3)\). Zwei disjunkte dreidimensionale Räume in \(H'\) sind etwa \(\langle e_i+\tau f_i:1\le i\le3\rangle\) und \(\langle e_i+\tau' f_i:1\le i\le3\rangle\) für zwei verschiedene Parameter und eine Basis \(e_1,e_2,e_3,f_1,f_2,f_3\) von \(H'\). Diese Rechnung betrifft nur die Hülle. Sie behauptet weder, dass diese Räume aus dem Blockkonduktor stammen, noch dass sie zusammen mit den 19 gewöhnlichen Klassen und den Quotientenzeilen ein Verfahren liefern.

## 5. Kleinster verbleibender Fall und Abbruch

**gerechnet.** Restbilanz: \(m=15,\ r=92,\ \Delta=1,\ g=t=B_*=3,\ j=22,\ l=17,\ b=3,\ u=4,\ h_I=7,\ k=5,\ \dim J_I=10,\ \lvert I\rvert=23\). Im Block sind \(14+2u=22\le23\), \(23-h_I=16\le17\) und \(u+\dim J_I=14\le16\). Außen bleiben \(69=19\cdot3+12\) Terme, genau drei je gewöhnlicher Klasse und zwölf gemischte; \(A=0,\ z=c=0,\ q=11\), \(\dim D=19\). Das kleinste verbleibende Bewegungsbudget besteht aus drei nichtkonstanten Blockkoordinaten; auf Hüllenebene ist etwa Typ \((1,4)\) möglich. Auch \((2,3)\) wird nicht ausgeschlossen.

**offen.** Dies ist ein Zahlenprofil nach den geprüften notwendigen Bedingungen, kein Gegenmodell für vollständiges Brent. Die verbleibende nichtreine lineare Abbildung und der bewegliche Blockkonduktor wurden nicht miteinander identifiziert. Gemäß Abbruchregel endet der Durchgang hier: Der Fall \(\lvert I\rvert=23\) ist enger, aber nicht geschlossen. Keine neue Ranguntergrenze für \(m=15\).

