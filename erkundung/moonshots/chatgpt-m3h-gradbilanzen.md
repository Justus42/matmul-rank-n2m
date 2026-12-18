Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Es gibt **keinen reinen gemischten Term**. Auch innerhalb einer festen projektiven Linksfaktor-Klasse \([L]\) sind die Restklassen \(h_i\) unabhängig. | hergeleitet | Gegenlesung des Arguments mit dem eindimensionalen Schnitt durch \(D\). |
| Die rechten Rang-drei-Faktoren zerfallen bei \(d=14\) und bei \(d=15\) in **direkte Sektoren nach \([L_i]\)**. Mindestens neun bzw. zehn verschiedene Typen treten auf. | hergeleitet | Die Sektorzerlegung ist über der generischen rechten Richtung; Konstanz der einzelnen Sektoren wird nicht behauptet. |
| Jede der 21 gewöhnlichen Klassen erzwingt mindestens 13 bzw. 14 unabhängige Relationen, die verschiedene \([L]\)-Typen koppeln. Bei 29 Rang-drei-Termen ist ihr Bild genau der volle 14-dimensionale Klassenkern. | hergeleitet / gerechnet | Die so erzwungenen, klassenweise festen rechten Quotientenbilder gleichzeitig ausschließen. |
| Der verbleibende \(63+29\)-Typ ist weiter eingeengt, aber nicht ausgeschlossen. | offen | \(R(\langle3,3,15\rangle)\ge93\) folgt aus M3h noch nicht. |

# M3h: Die 21 Gradbilanzen gegen die rechten Faktoren

**übernommen (Quelle).** Lesestand: [Commit \(\mathtt{3de6eb92f41f026c62d228b677daaefde9f6c342}\) von main](https://github.com/Justus42/matmul-rank-n2m/commit/3de6eb92f41f026c62d228b677daaefde9f6c342). Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/moonshots/auftrag-chatgpt-m3h-gradbilanzen.md), [M3g §§2–4](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/moonshots/chatgpt-m3g-rang-drei.md), [M3f](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/moonshots/chatgpt-m3f-gesaettigt.md), [M3e](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/moonshots/chatgpt-m3e-delta-null.md), [Opus-Gegenlesung einschließlich A1–A4](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/moonshots/opus-gegenlesung-m3e-m3g.md), [M3d](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/moonshots/chatgpt-m3d-restfaelle.md), [(MM) §2](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md) und [(RI), wie in „Unter 16“ §2 benutzt](https://github.com/Justus42/matmul-rank-n2m/blob/3de6eb92f41f026c62d228b677daaefde9f6c342/erkundung/format-npm/chatgpt-333-unter-16.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur der \(\Delta=0\)-Typ bei \(m=15\); keine Suche, kein Lean, keine Repo-Änderung. Generische Auswertungen nötigenfalls nach Körpererweiterung; keine Einschränkung an die Charakteristik.

## 1. Was eine Wiederholung tatsächlich kostet

**übernommen (Quelle).** Schreibe \(D=\langle\ell_\gamma\otimes\psi_\gamma\rangle_{\gamma=1}^{21}\subset X^*\otimes Y^*\), \(Q=(X^*\otimes Y^*)/D\), \(\dim Q=24\), \(\Pi\) für die Projektion und \(Q_\gamma=Q/\Pi(\ell_\gamma\otimes Y^*)\). Die 29 gemischten Abbildungen \(Z_i(p,v)=\Pi(L_i(p)\otimes B_i(v))\) sind unabhängig; für \(c=\Theta(q)\) gilt \(\sum c_iZ_i(p,v)=p(v)q\) identisch. Schreibe \(H=K^{29}/\Theta(Q)\), \(\dim H=5\), mit Termklassen \(h_i\). Für generisches \(v\) ist \(H\otimes v^\perp\simeq R(v)\subset Q\), und \(R(v)\to Q_\gamma\) ist ein Isomorphismus für jede Klasse. Bei der Benutzung von \(\Theta\) ist keine Wahl einer Hebung relevant (Opus A1). Der Spann der gewöhnlichen \(\psi_\gamma\) hat Rang mindestens 14 ((RI), Zuordnung A3).

**hergeleitet.** Ein universelles Schnittdetail: Für jede Gerade \(Kx\subset X^*\) gilt
\[
  \dim(D\cap(x\otimes Y^*))\le 1. \tag{1}
\]
Restriktion auf die Ebene \(\ker x\subset X\) ergibt per (MM) \(30-\dim(D|_{\ker x})\le 10\); der Kern der Restriktion ist gerade der Schnitt in (1). Für ein \(x\), das schon von einer generischen Richtung \(v\) abhängt, arbeitet man über \(K(v)\) mit **frischen** Schnittvariablen in (MM). Auf gewöhnlichen Geraden ist (1) wegen \(\ell_\gamma\otimes\psi_\gamma\) exakt. Insbesondere sind ihre 21 linken Punkte verschieden, weil zwei der 21 unabhängigen Generatoren auf derselben linken Gerade (1) verletzen würden.

**hergeleitet.** Es gibt keinen reinen Term und allgemeiner keine nichtnullige reine Kombination innerhalb eines festen projektiven Linkstyps. Normiere für einen solchen Typ die Faktoren auf dasselbe \(L\) und absorbiere die Skalare in die \(B_i\). Eine reine Kombination hätte die Form \(\Pi(L(p)\otimes B(v))=p(v)q\) mit \(q\ne0\) (Unabhängigkeit der \(Z_i\)). Dann muss \(B\) injektiv sein; ein Nichtnullvektor in seinem Kern würde \(p(v)q\) für alle \(p\) annullieren. Der Linksfaktor \(L\) muss aus demselben Grund invertierbar sein. Für \(U=B(V)\), \(\dim U=3\), folgt \(\Pi(X^*\otimes U)\subseteq Kq\). Damit hätte \(D\cap(x\otimes U)\) für jedes \(x\ne0\) Dimension mindestens zwei, im Widerspruch zu (1). Also sind innerhalb eines festen \([L]\) die \(h_i\) unabhängig. Ab jetzt sind alle \(N=28\) oder \(29\) Rang-drei-Terme nichtrein, und jeder Typ hat höchstens fünf Terme.

**hergeleitet.** Fixiere \(\gamma\). Gruppiere die \(N\) Rang-drei-Indizes nach gleicher Richtung \(p_G\sim L_i^{-1}\ell_\gamma\). Für eine Gruppe \(G\) definiere \(K_{\gamma,G}=\ker(K^G\to H)\), eingebettet durch Nullkoordinaten, und \(K_\gamma=\bigoplus_G K_{\gamma,G}\subset\Theta(Q)\). Für \(c\in K_{\gamma,G}\) und \(L_i(p_G)=a_i\ell_\gamma\) ergibt die ganze Identität, nicht nur der Spur-null-Teil:
\[
  p_G(v)\Theta^{-1}(c)
     =\Pi\!\left(\ell_\gamma\otimes\sum_{i\in G}c_i a_i B_i(v)\right). \tag{2}
\]
Wähle für \(q=\Theta^{-1}(c)\) eine konstante Hebung \(y_c\) mit \(q=\Pi(\ell_\gamma\otimes y_c)\); das ist nach (2) bei einem einzigen \(v\) mit \(p_G(v)\ne0\) möglich. Dann ist (2) äquivalent zur rechten Abbildungsidentität \(\sum_{i\in G}c_i a_i B_i=y_c\otimes p_G+\psi_\gamma\otimes b_c\) mit einer konstanten Form \(b_c\in V^*\), denn der Kern in (1) ist genau \(K(\ell_\gamma\otimes\psi_\gamma)\). Insbesondere hat jede dieser rechten Linearkombinationen Rang höchstens zwei und sendet \(\ker p_G\) in \(K\psi_\gamma\). Also liegt \(\Theta^{-1}(K_\gamma)\subseteq Q^{\rm lin}_\gamma:=\Pi(\ell_\gamma\otimes Y^*)\), einem Raum der Dimension 14. Mit M3g ergibt das
\[
 N-15\ \le\ \dim K_\gamma=\sum_G(|G|-\dim\langle h_i:i\in G\rangle)\ \le\ 14. \tag{3}
\]
Bei \(N=29\) gilt Gleichheit: \(K_\gamma=\Theta(Q^{\rm lin}_\gamma)\), und die Gradsumme ist **in jeder Klasse genau 15**. Bei \(N=28\) ist \(\dim K_\gamma\in\{13,14\}\), die Gradsumme in \(\{14,15\}\).

**hergeleitet.** Eine echte Relation in \(K_{\gamma,G}\) braucht mindestens zwei verschiedene projektive \([L]\). Zwei verschiedene Typen können für \(\gamma\) nur dann in dieselbe Gruppe geraten, wenn \(K\ell_\gamma\) eine Eigenlinie von \(L_j L_i^{-1}\) ist. Ein nichtskalarer Endomorphismus in Dimension drei hat über dem algebraischen Abschluss entweder höchstens drei Eigenlinien oder eine projektive Gerade von Eigenlinien und höchstens einen weiteren Eigenpunkt. Jede projektive Gerade enthält höchstens elf gewöhnliche Punkte: Ihre Formen verschwinden auf derselben eindimensionalen Richtung in \(X\), und der eindimensionale (MM) verlangt dort Rang mindestens \(15-5=10\) aus den übrigen 21 Generatoren. Pro Paar verschiedener Typen sind also höchstens zwölf gemeinsame Klassen möglich (höchstens drei ohne zweidimensionalen Eigenraum).

**gerechnet.** Über alle 21 Klassen braucht man mindestens \(21\cdot13=273\) bzw. \(21\cdot14=294\) Kreuzinzidenzen, gezählt als Paare von **Termindizes** mit verschiedenem Typ und derselben inversen Richtung in der jeweiligen Klasse. Dazu genügt in jeder Gruppe, dass ihr Relationsrang höchstens ihre Größe minus die größte Anzahl von Termen eines einzelnen Typs ist. Diese Differenz ist höchstens die Zahl der Paare aus verschiedenen Typen. Die Untergrenze zählt Abhängigkeiten und lässt sich nicht durch bloße Wiederholung proportionaler \(L_i\) erfüllen.

## 2. Die Sektoren der rechten Faktoren

**hergeleitet.** Wähle bei generischem \(v\) eine rechte Basis \(y_j=B_j(v)\) von \(S_v\) aus Rang-drei-Termen, beginnend mit einer Rang-drei-Restbasis von fünf Termen; deren Rechte spannen \(T(v)\) (M3g). Schreibe \(f_i(x)=v(L_i^{-1}x)\), \(P_i=\ker f_i\). Für \(\bar\Pi:X^*\otimes Y^*\to Q/R(v)\) gilt \(\bar\Pi(x\otimes y_j)=f_j(x)q_j\). Wenn \(B_i(v)=\sum_j a_jy_j\), gilt für \(x\in P_i\)
\[
 \sum_j a_j f_j(x)q_j=0. \tag{4}
\]
Dies ist eine Bedingung für die ganze Ebene, nicht für einen Einzelpunkt.

**hergeleitet.** Für \(d=14\) sind die \(q_j\) eine Basis. Daher darf \(a_j\ne0\) nur vorkommen, wenn \(f_j\) proportional zu \(f_i\) ist. Für \(d=15\) hat die \(q_j\)-Liste eine einzige Relation mit Koeffizientenvektor \(w\). Sein Träger \(J_w\) hat mindestens 14 Indizes: M3f zwingt alle \(\psi_\gamma\) in den Koordinatenraum über \(J_w\), und ihr Spann hat nach (RI) mindestens Dimension 14. Sollte in (4) die Koordinatenabbildung \(x\mapsto(a_j f_j(x))_j\) auf \(P_i\) nicht null sein, hat sie Bild \(Kw\). Für jedes \(j\in J_w\) ist dann \(a_j\ne0\), und alle \(f_j|_{P_i}\) sind proportional zu derselben nichtnulligen Form. Also liegen alle \(f_j\) für \(j\in J_w\) in einem höchstens zweidimensionalen Raum (erzeugt von einer Hebung jener Form und \(f_i\)). Es gäbe \(x\ne0\) mit \(f_j(x)=0\) für alle \(j\in J_w\). Dann läge das Bild von \(x\otimes\langle y_j:j\in J_w\rangle\) in \(R(v)\). Dieses Bild hat nach (1) aber Dimension mindestens \(14-1=13>10\). Widerspruch. Somit ist auch bei \(d=15\) die Koordinatenabbildung null, und nur \(f_j\sim f_i\) kann in \(B_i(v)\) auftreten.

**hergeleitet.** Proportionalität \(vL_j^{-1}\sim vL_i^{-1}\) für generisches \(v\) ist äquivalent zu \([L_i]=[L_j]\): Ein linearer Operator, der jede Gerade invariant lässt, ist skalar (auf Basisvektoren und deren paarweisen Summen prüfen). Folglich gilt in beiden Fällen
\[
 S_v=\bigoplus_\lambda S_\lambda(v),\qquad S_\lambda(v)=\langle B_i(v):[L_i]=\lambda\rangle. \tag{5}
\]
Das ist eine Aussage am generischen \(v\), keine Behauptung über die Konstanz der Sektoren in \(Y^*\).

**hergeleitet.** Höchstens eine Dimension je Typ liegt im gewählten rechten Komplement zu \(T\) **innerhalb** \(S_v\). Für \(d=15\) ist das so: Im Bild \(D_T\) in \(X^*\otimes(Y^*/T)\) enthält M3g die direkte Summe der zehn Ebenen \(P_j\otimes K[y_j]\) der Außenkoordinaten. Für \(w_j=0\) wäre aber die \(j\)-te Koordinate aller gewöhnlichen Generatoren null, unmöglich. Sind zwei Außenindizes desselben Typs, so sind ihre \(f_j\) proportional. Aus \((f_j(\ell_\gamma)(\psi_\gamma)_j)_j\in Kw\) folgt, dass alle Koordinaten vom selben Skalar multipliziert werden. Somit stehen die beiden Koordinaten der \(\psi_\gamma\) in einem festen, von \(\gamma\) unabhängigen nichtnulligen Verhältnis. Das gilt dann auch für die entsprechenden linken Vektorkoordinaten von \(D_T\), im Widerspruch dazu, dass die beiden Ebenen einzeln in \(D_T\) liegen.

**hergeleitet.** Bei \(d=14\) geht die analoge Aussage ohne den Relationsvektor, aber über die drei äußeren Dimensionen in M3g. Wähle die letzte rechte Basisrichtung außerhalb \(S_v\); normiere jedes \(\psi_\gamma\) so, dass seine Koordinate dort eins ist (M3f). Die Projektion von \(D_T\) auf die äußere linke Koordinate \(X^*\) ist surjektiv und hat als Kern genau die neun unabhängigen Zweierkanäle. Für jeden der neun entsprechenden Indizes \(j\) ist daher die Kontraktion der linken \(j\)-Koordinate durch \(f_j\) auf \(D_T\) gleich \(g_j\) angewandt auf die äußere linke Koordinate, für ein lineares \(g_j:X^*\to K(v)\). Somit ist die \(j\)-Komponente eines normierten gewöhnlichen Generators \(\ell_\gamma g_j(\ell_\gamma)/f_j(\ell_\gamma)\). Wähle \(k\) Außenindizes desselben Typs, skaliere ihre \(f_j\) gleich \(f\), und behalte diese \(k\) Koordinaten plus die äußere Koordinate. Die so projizierten gewöhnlichen Generatoren kommen aus den symmetrischen Tensoren \(\ell_\gamma\otimes\ell_\gamma/f(\ell_\gamma)\) durch \((\mathrm{id}\otimes g_j)_j\) und \(\mathrm{id}\otimes f\). Auf dem Raum symmetrischer Tensoren in \(X^*\otimes X^*\) hat \(\mathrm{id}\otimes f\) einen dreidimensionalen Kern: In einer Basis mit \(f=(0,0,1)\) bleiben genau die symmetrischen \(2\times2\)-Matrizen. Das gilt auch in Charakteristik zwei. Also haben die behaltenen Koordinaten bei äußerer Koordinate null insgesamt höchstens Dimension drei. Sie enthalten jedoch die \(k\) unabhängigen Zweierkanäle, daher \(2k\le3\), also \(k\le1\).

**gerechnet.** Die neun bzw. zehn Außenrichtungen stammen folglich von verschiedenen Typen. In (5) hat jeder Typ einen rechten Quotienten \(S_\lambda/(S_\lambda\cap T)\) von höchstens Dimension eins; die Summen dieser Dimensionen sind \(9\) bzw. \(10\). Die Aussage benutzt \(D\cap(X^*\otimes T)=0\) in der exakten Beschreibung aus M3g, insbesondere \(\dim D_T=21\).

## 3. Abgleich auf jeder gewöhnlichen Klasse und Abbruch

**hergeleitet.** Für eine Gruppe \(G\) von \(\gamma\) fasse die ganzen rechten Sektoren ihrer Typen zu \(S_G(v)=\bigoplus_{\lambda\subset G}S_\lambda(v)\) zusammen; der ganze Typ liegt in derselben Gruppe, weil seine \(L_i\) proportional sind. Setze \(s_G=\dim S_G(v)\) und \(k_G=\dim K_{\gamma,G}\). Aus (2) folgt
\[
 \Theta^{-1}(K_{\gamma,G})\subseteq\Pi(\ell_\gamma\otimes S_G(v)),\qquad
 k_G\le s_G,\qquad
 \sum_G(s_G-k_G)=d-\dim K_\gamma. \tag{6}
\]
Die linke Seite der ersten Inklusion ist **fest**. Bei \(k_G=s_G\) muss der rechte Quotientenraum \((S_G(v)+K\psi_\gamma)/K\psi_\gamma\) daher fest sein und \(S_G(v)\cap K\psi_\gamma=0\). Bei einer Gruppe aus nur einem Typ ist \(k_G=0\); sie verbraucht also ihre ganze rechte Dimension im Defizit.

**gerechnet.** Bei \(N=29\) ist das Gesamtdefizit in (6) für \(d=14\) null: Jede Gruppe muss ihren rechten Quotienten ausschöpfen; keine Klasse darf einen isolierten Typ haben. Für \(d=15\) ist das Defizit genau eins: Alle Gruppen bis auf genau eine schöpfen aus; die Ausnahme hat \(k_G=s_G-1\). Bei \(N=28\) beträgt das Defizit für \(d=14\) höchstens eins, für \(d=15\) höchstens zwei. Bei \(d=14\) trifft kein Sektor die gewöhnliche Gerade \(K\psi_\gamma\). Bei \(d=15\) bleibt zusätzlich die gemeinsame Trägerbedingung aus M3f für die gewählte rechte Basis bestehen.

**offen.** Nicht ausgeschlossen sind \(N=28\) (genau ein Linksrang-zwei-Term) und \(N=29\), jeweils mit \(d=14\) oder \(15\), ohne reine Abbildung und mit den in (3), (5), (6) beschriebenen fast ausgeschöpften Sektorgruppen. Das genaue Hindernis: (6) fixiert jeweils das Bild **im Quotienten nach \(\psi_\gamma\)**, und die Gruppierung nach \(L_i^{-1}\ell_\gamma\) ändert sich mit \(\gamma\). Der Durchgang liefert weder Konstanz eines einzelnen Sektors in \(Y^*\) noch Unvereinbarkeit der 21 verschiedenen Quotientenanforderungen. Dass sie in einem Brent-Verfahren gemeinsam realisierbar sind, wird ebenfalls nicht behauptet. Hier greift die Abbruchregel.
