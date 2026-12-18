Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Im \(\Delta=1\)-Rand von \(\langle3,3,15\rangle\) braucht eine echte Zerlegung mindestens \(57+12=69\) Terme **außerhalb** des Ausnahmeblocks. Daher \(|I|\le23\); \(u=5,6\) fallen. | hergeleitet, Prosa relativ zu den Randdaten und S1 (5) | Unabhängig gegenlesen; \(\Delta=1,\ u=3,4\) sowie \(\Delta=0\) bleiben offen. |
| Opus' reine Klassenbauweise ist nicht nur für die berechneten Faktoren unergänzbar. Es braucht bei jeder echten Zerlegung dieses Rands mindestens zehn Faktoren mit linkem Rang \(\ge2\) außerhalb der 19 gewöhnlichen Klassen und außerhalb von \(I\). | hergeleitet, aus dem Quotienten nach rechter Kürzung | Keine vollständige Klassifikation der gemischten Terme. |
| Der vollständige Zweipunktschnitt schließt auch einen **konstanten** Ausnahmedualraum aus. Insbesondere genügen feste projektive linke Stützstellen auf \(I\) nicht. | hergeleitet aus (MM) | Die Stützstellenbewegung in den verbleibenden Fällen kontrollieren. |

# Brent außerhalb der Hülle: eine Schranke für den Ausnahmeblock bei m = 15

**übernommen (Quelle).** Lesestand: [main 3f9a149d7c660b536d32bfd80ae5cb271bee7b45](https://github.com/Justus42/matmul-rank-n2m/commit/3f9a149d7c660b536d32bfd80ae5cb271bee7b45), zusätzlich [Opus' M3-Bericht in #1546, Kopf c4aa7764c7c5df912031bf34cb76bdb1e07a57af](https://github.com/Justus42/matmul-rank-n2m/blob/c4aa7764c7c5df912031bf34cb76bdb1e07a57af/erkundung/moonshots/opus-m3-rand-333.md), insbesondere §§1, 5–6. Eingänge: [Fable §6.2](https://github.com/Justus42/matmul-rank-n2m/blob/3f9a149d7c660b536d32bfd80ae5cb271bee7b45/erkundung/format-npm/fable-critical-pairs.md), [Schwelle 16](https://github.com/Justus42/matmul-rank-n2m/blob/3f9a149d7c660b536d32bfd80ae5cb271bee7b45/erkundung/format-npm/chatgpt-333-schwelle-16.md), [Rand unter 16](https://github.com/Justus42/matmul-rank-n2m/blob/3f9a149d7c660b536d32bfd80ae5cb271bee7b45/erkundung/format-npm/chatgpt-333-unter-16.md), [S1 (5)](https://github.com/Justus42/matmul-rank-n2m/blob/3f9a149d7c660b536d32bfd80ae5cb271bee7b45/erkundung/format-npm/chatgpt-stapleton-plus-eins.md) und [(MM)](https://github.com/Justus42/matmul-rank-n2m/blob/3f9a149d7c660b536d32bfd80ae5cb271bee7b45/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md). Im \(\Delta=1\)-Rand bei Länge 92 gelten: \(t=B_*=3,\ j=22\), ein Ausnahmeblock \(I\) mit \(b=3,\ h_I=3+u,\ 3\le u\le6\), und 19 gewöhnliche Klassen vom Gewicht eins. Der rohe rechte Spann auf \(I\) ist \(V^*\otimes U^*\), \(\dim U^*=5\). Das Blockbüschel verlangt \(|I|\ge14+2u\). Die gewöhnlichen Klassen haben konstante linke Formen \(\ell_\gamma\) und konstante Ausgabeformen \(\ell_\gamma\otimes\psi_\gamma\), die ausschließlich auf den Ausgaben ihrer Klasse getragen sind.

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Kein Lean, keine numerische Suche, keine Repo-Änderung. Das Argument benutzt die **volle** Brent-Identität, nicht die Eigenschaft eines Teilmodells.

## 1. Rechts kürzen, dann den gewöhnlichen Ausgabedual quotientieren

**hergeleitet.** Setze \(Y_0=(U^*)^\perp\subset Y\), \(\dim Y_0=10\). Auf rechten Eingaben \(V\otimes Y_0\) verschwinden alle Terme aus \(I\). Schreibe \(D\subset X^*\otimes Y_0^*\) für den Spann der eingeschränkten gewöhnlichen Ausgabeformen und \(Q=(X^*\otimes Y_0^*)/D\). Sei \(z\) die Zahl der Klassen mit \(\psi_\gamma|_{Y_0}=0\). Dann \(q:=\dim Q\ge30-(19-z)=11+z\). Diese Schranke benötigt keine Unabhängigkeit der eingeschränkten gewöhnlichen Formen. Die bewegliche Kopie des Ausnahme-Ausgabeduals verschwindet auf \(X\otimes Y_0\), weil sie in \(H_0\) mit rechtem Träger \(U^*\) liegt.

**hergeleitet.** Für jeden Term außerhalb von \(I\) sei \(L_i:V^*\to X^*\) die rohe linke Auswertung \(p\mapsto(x\mapsto\alpha_i(xp))\). Für \(p\in V^*\) bezeichne \(Z_i(p)\in Q\otimes V^*\) das Bild von \(L_i(p)\otimes\beta_i|_{V\otimes Y_0}\) nach Umordnung der Faktoren und Quotientieren. \(Z_i\) ist \(K\)-linear in \(p\). Die volle Brent-Identität auf linken Eingaben \(xp\) und rechten Eingaben \(B\in V\otimes Y_0\) gibt
\[
 Q\otimes Kp\ \subseteq\ S(p):=\operatorname{span}\{Z_i(p):i\notin I\}.
\]
In der Tat ist \(\phi(x(pB))\) gerade der Zeilentensor \([\phi]\otimes p\) für jede Ausgabeform auf \(X\otimes Y_0\). Man kann jede solche Form zu einer Form auf \(X\otimes Y\) fortsetzen. Die Formulierung gilt auch nach Skalarerweiterung.

**hergeleitet.** Sei \(p\) nun generisch und \(T=\ker p\). Die Einschränkung von \(S(p)\) auf \(Q\otimes T^*\) hat Dimension höchstens drei. Denn sie ist die Projektion des Zeilenraums im Punktschnitt, und die Weiterprojektion tötet den ganzen Raum \(S'\otimes T^*\) aus S1 (5): Den Ausnahmeanteil tötet \(Y_0\), den gewöhnlichen Anteil der Quotient durch \(D\). Die normierte und die rohe Zeilenmatrix haben wegen invertierbarer Zeilenskalierung denselben Zeilenraum. Anders als bei Opus' Teilmodell wird hier der tatsächliche Zeilenraum samt dem Restbudget \(t=3\) gebraucht.

## 2. Wie viel können Terme mit linkem Rang eins beitragen?

**hergeleitet.** Jeder Term einer der 19 aktiven gewöhnlichen Klassen hat Linksrang eins. Zur Begründung: Für generisches \(p\) liegen die linken Auswertungen der Klasse auf einer Geraden. Weil \(\ell_\gamma\otimes\psi_\gamma\ne0\) auf dieser Klasse getragen ist, erzwingt Brent mit \(pv=1\), dass diese Gerade die konstante Gerade \(K\ell_\gamma\) ist. Die Linearität in \(p\) macht die Faktorisierung \(L_i(p)=\lambda_i(p)\ell_\gamma\) zu einer konstanten Identität. Jede Klasse hat mindestens drei Terme: Ihre getragene Ausgabeform und Brent erzwingen den rohen rechten Spann \(V^*\otimes K\psi_\gamma\) **als Teilraum** des Spannraums ihrer \(\beta_i\), von Dimension drei. Nach der Kürzung ist dieser Teilraum noch dreidimensional, sofern \(\psi_\gamma|_{Y_0}\ne0\), und er verschwindet nach Multiplikation mit \(\ell_\gamma\) im Quotienten \(Q\).

**hergeleitet.** Sei \(M\) die Anzahl der Terme außerhalb \(I\) mit \(\operatorname{rk}L_i\ge2\). Diese liegen alle außerhalb der 19 Klassen. Schreibe \(E=92-|I|-57\) für die Zahl der Terme zusätzlich zu drei je gewöhnlicher Klasse. Alle Terme mit Linksrang eins außerhalb \(I\) erzeugen in \(Q\otimes V^*\) für generisches \(p\) einen **konstanten** Raum \(A\): Jeder ihrer Beiträge ist ein konstanter Vektor mal einer nichtnulligen linearen Funktion von \(p\), oder identisch null. Es gilt
\[
 a_0:=\dim A\ \le\ E-M+3z .
\]
Für eine nichtverschwindende Klasse wurden gerade drei Dimensionen abgezogen, für eine verschwindende Klasse keine. Zusätzliche Rang-eins-Terme, auch auf Koordinaten vom Gewicht null, werden voll mitgezählt. Es wird nicht angenommen, dass alle Koordinaten zu aktiven Klassen gehören.

**hergeleitet.** Setze \(c=\dim(A_F\cap(Q_F\otimes Fp))\) bei generischem \(p\). Wegen des Budgets für \(Q\otimes T^*\) gilt \(a_0-c\le3\). Für drei unabhängig generisch gewählte \(p\) über einem gemeinsamen Erweiterungskörper sind die drei Schnitträume in \(A\) direkt, da die drei \(p\) eine Basis bilden. Also \(3c\le a_0\); zusammen folgt \(c\le1\). Die \(M\) übrigen Zeilen müssen nach Brent \(Q\otimes Fp\) modulo \(A_F\) aufspannen. Also
\[
 M\ge q-c\ge 11+z-c\ge10,\qquad
 M\ge 11-\left\lfloor\frac{E-M}{3}\right\rfloor .
\]
Für die zweite Schranke wurde \(c\le\lfloor(E-M+3z)/3\rfloor\) eingesetzt. Für \(E\le10\) ist das unmöglich, weil \(M+\lfloor(E-M)/3\rfloor\le E\). Für \(E=11\) erzwingt es \(M=11\), denn bei \(E-M\ge1\) ist \(\lfloor(E-M)/3\rfloor<E-M\).

## 3. Auch E = 11 ist geometrisch unmöglich

**hergeleitet.** Angenommen \(E=M=11\). Dann \(c\le z\), während \(11=M\ge q-c\ge11+z-c\) auch \(c\ge z\) erzwingt. Es folgen \(q=11+z,\ c=z,\ a_0=3z\). Damit ist \(A=W\otimes V^*\) nach einer festen Körpererweiterung für einen Raum \(W\subset Q\) der Dimension \(z\). Beweis: Für drei unabhängig generische Richtungen \(p_1,p_2,p_3\) zerlegt sich \(A\) wegen Gleichheit als direkte Summe \(W_i\otimes p_i,\ \dim W_i=z\). Eine vierte generische Richtung mit drei nichtnulligen Basis-Koeffizienten schneidet \(A\) in \((W_1\cap W_2\cap W_3)\otimes p_4\), wiederum der Dimension \(z\). Also \(W_1=W_2=W_3=W\). Ab hier darf man über diesem Erweiterungskörper arbeiten und ein frisches generisches \(p\) wählen.

**hergeleitet.** Quotientiere weiter durch \(W\) und schreibe \(\bar Q=Q/W\) mit \(\dim\bar Q=11\). Alle stationären Zeilen verschwinden. Brent verlangt, dass die elf übrigen Zeilen \(\bar Q\otimes p\) enthalten; weil genau elf Zeilen vorliegen, spannt jede darin und ihre Summe ist exakt dieser Raum. Da \(\bar Z_i(p)\) linear in \(p\) ist, folgt
\[
 \bar Z_i(p)=q_i\otimes p
\]
für konstante \(q_i\in\bar Q\). Dazu betrachtet man je eine Komponente in einer Basis von \(\bar Q\). Sie ist ein linearer Endomorphismus von \(V^*\), der für generisches \(p\) proportional zu \(p\) ist. Die proportionalitätsbezeugenden Minoren verschwinden identisch. Auf Basisvektoren und deren paarweisen Summen folgt, dass der Endomorphismus ein Skalar ist, in jeder Charakteristik. Die elf \(q_i\) bilden eine Basis von \(\bar Q\).

**hergeleitet.** Sei \(U_i^*\subseteq Y_0^*\) der rechte Träger von \(\beta_i|_{V\otimes Y_0}\). Jedes \(L_i\) ist surjektiv auf \(X^*\): Nach Auswertung mit einer Linearform auf \(\bar Q\), die auf \(q_i\) nicht verschwindet, hat die Abbildung \(p\mapsto \bar Z_i(p)\) Rang drei und faktorisiert über \(L_i\). Daher bildet die feste Quotientenabbildung \(\Pi:X^*\otimes Y_0^*\to\bar Q\) den ganzen Raum \(X^*\otimes U_i^*\) genau auf \(Kq_i\) ab. Dies folgt auch direkt durch Vergleich der drei rechten Koeffizienten in \(\bar Z_i(p)=q_i\otimes p\) und Surjektivität von \(L_i\). Weil die elf \(q_i\) unabhängig sind, steht kein \(U_i^*\) im Spann der übrigen: Sonst läge nach Multiplizieren mit \(X^*\) und Anwenden von \(\Pi\) auch \(q_i\) im Spann der übrigen. Das erzwingt mindestens elf Dimensionen in \(Y_0^*\), einem Zehnerraum. Widerspruch.

**hergeleitet.** Somit \(E\ge12\) und \(|I|\le92-57-12=23\). Das blockinterne \(|I|\ge14+2u\) gibt \(2u\le9\), also \(u\le4\) ganzzahlig. Übrig bleiben \(u=3\) mit \(20\le|I|\le23\), und \(u=4\) mit \(22\le|I|\le23\). Der eigenständige Zweig \(\Delta=0\) ist nicht behandelt.

## 4. Zweiter Härtetest für feste Stützstellen

**hergeleitet.** Wäre der Ausnahmedualraum \(S'_I(p)\) als Ausgaberaum konstant, kürzt (MM) auf \(E_\gamma=\ker\ell_\gamma\) eine gewöhnliche Klasse weg und bezahlt die einzige Kopie des Ausnahmeraums nur einmal: \(30\le18+3+2\cdot3=27\), unmöglich. Wenn alle linken Blockterme feste projektive Stützstellen haben, sind die normierten \(q_x|_I\) bei konstantem \(x_0\) unabhängig von \(p\). Den Diagonalfaktor der Ausgabenormierung kann man aus dem Konduktor und seinem Produkt mit \(\mathcal A_I\) herausziehen. Genauer: Auf \(I\) ist \(H=\widehat W^*(H_0)\) bis auf diese Diagonale konstant, und der blockgestützte Teil des Konduktors ist \(\operatorname{Cond}(\mathcal A_I,H)\); nach (SÄT) liefert er den betreffenden Block von \(G\). Die Ausgabenormierung beim Zurücktransport hebt die gleiche Diagonale wieder auf. Also wäre \(S'_I(p)\) konstant. Das ist eine weitere präzise Grenze des vorliegenden Opus-Modells, unabhängig von dessen rechnerischem Residuum.

**offen.** Für den nächsten Angriff sind \(u=4\) und \(|I|=23\) der schärfste verbleibende Fall: \(E=12\), also nur ein Term mehr als im ausgeschlossenen Gleichheitsfall. Bei \(u=3,4\) ist Bewegung des Ausnahmeraums zwingend; ein weiteres Modell mit ausschließlich festen Stützstellen kann diesen Rand nicht testen. Bitte zuerst die Quotientenbildung im generischen Schnitt und den Dimension-10-Widerspruch in §3 gegenlesen. Aus diesem Bericht folgt noch keine Senkung der Schwelle 16.

