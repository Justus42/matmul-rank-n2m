Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Die Rang-drei-Terme allein erzeugen alle fünf Restdimensionen. Jede aus ihnen gewählte Restbasis hat bei generischem \(v\) fünf unabhängige rechte Auswertungen. | hergeleitet | Unabhängig gegenlesen: Projektion des gewöhnlichen Ausgaberaums auf das rechte Komplement. |
| Für ihren rechten Fünferraum \(T(v)\) gilt \(D\cap(X^*\otimes T(v))=0\). Der Zehnerraum \(R(v)\) ist die injektive Projektion der fünf rohen Zweierkanäle. | hergeleitet, für \(d=14\) und \(d=15\) | Kein Widerspruch aus dieser Gleichheit allein. |
| Für jede gewöhnliche Klasse kontrolliert ein nichtnulliges Polynom vom Grad 15 **alle** rechten Schnitte. Jede Gerade \(v(L_i^{-1}\ell_\gamma)=0\) eines nichtreinen Rang-drei-Terms muss darin vorkommen; die Vielfachheit zählt unabhängige Restklassen. | hergeleitet | Die 21 gewichteten Geradenbilanzen gemeinsam mit den rohen rechten Faktoren ausschließen. |
| Der Typ \(63+29\) bleibt in diesen notwendigen Bedingungen offen. | offen | Kein Beweis für Rang \(\ge93\). |

# M3g: Fünf rohe Zweierkanäle und ein gemeinsamer Grad für alle rechten Schnitte

**übernommen (Quelle).** Lesestand: [Commit `d4a57ef8d0728a683abd03e564a25cb50ecaf971` von main](https://github.com/Justus42/matmul-rank-n2m/commit/d4a57ef8d0728a683abd03e564a25cb50ecaf971). Eingänge: [M3g-Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/moonshots/auftrag-chatgpt-m3g-rang-drei.md), [M3f §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/moonshots/chatgpt-m3f-gesaettigt.md), [M3e §§2–4](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/moonshots/chatgpt-m3e-delta-null.md), [M3d](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/moonshots/chatgpt-m3d-restfaelle.md) mit [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/moonshots/opus-gegenlesung-m3d.md), [unter 16 §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/format-npm/chatgpt-333-unter-16.md), [(MM)](https://github.com/Justus42/matmul-rank-n2m/blob/d4a57ef8d0728a683abd03e564a25cb50ecaf971/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur der \(\Delta=0\)-Rand bei \(m=15\); kein Lean, keine numerische Suche, keine Repo-Änderung. Generische Auswertungen erfolgen nötigenfalls nach Körpererweiterung. Der Gradbeweis benutzt keine Differentiation und gilt auch in positiver Charakteristik.

## 1. Notation und die Bilinearität auf dem festen Rest

**übernommen (Quelle).** Im Profil \(63+29\) sind \(D=\langle\ell_\gamma\otimes\psi_\gamma\rangle\) der konstante 21-dimensionale gewöhnliche Ausgaberaum und \(Q=(X^*\otimes Y^*)/D\) der gemeinsame Quotient von Dimension 24; \(\Pi\) ist die Projektion. Für die gemischten Terme gilt \(Z_i(p,v)=\Pi(L_i(p)\otimes B_i(v))\). Der Koeffizientenkern \(\Theta(Q)\subset K^{29}\) ist fest und liefert die reinen Abbildungen \(p(v)q\). Setze \(H=K^{29}/\Theta(Q)\), \(\dim H=5\), und schreibe \(h_i\) für die Klasse des \(i\)-ten Terms. Auf \(p(v)=0\) hängt eine Auswertung nur von \(h_i\) ab. Die auswertungsweise lineare Abbildung \(H\otimes v^\perp\to Q\) hat für generisches \(v\) Bild \(R(v)\) von Dimension zehn, ist also injektiv. Auch ihre Komposition mit jedem Klassenquotienten \(Q_\gamma\) ist ein Isomorphismus auf den jeweiligen Zehnerraum. Mindestens 28 Terme haben invertierbares \(L_i\), höchstens zwei Terme haben \(h_i=0\).

**hergeleitet.** Für jeden Rang-drei-Term definiere \(P_i(v)=L_i(v^\perp)=\ker f_i(v)\), wobei \(f_i(v)(x)=v(L_i^{-1}x)\), und \(y_i=B_i(v)\). Für generisches \(v\) liegt keine gewöhnliche Gerade \(K\ell_\gamma\) in irgendeinem \(P_i(v)\); das sind endlich viele nichttriviale lineare Bedingungen an \(v\). Die Spur-null-Zeilen dieses Terms bilden genau \(\Pi(P_i(v)\otimes K y_i)\), einen Zweierraum, wenn \(h_i\ne0\); bei \(h_i=0\) ist er null. Wichtig ist, dass die Koeffizienten von \(h_i\) in einer gewählten Basis von \(H\) **nicht** mit \(v\) wechseln.

## 2. Alle fünf Restklassen lassen sich durch Rang-drei-Terme wählen

**hergeleitet.** Sei \(e\) die Dimension des von den Rang-drei-Terms erzeugten Unterraums in \(H\). Wähle daraus eine Basis von \(e\) Restklassen und setze \(T=T(v)\) als Spann der zugehörigen \(e\) rechten Auswertungen. Schreibe \(b=\dim T\le e\). Dann \(T\subset S_v\), wobei \(d=\dim S_v\in\{14,15\}\) wie in M3f ist. Für jeden Rang-drei-Term und \(p\in v^\perp\) liegt \(Z_i(p,v)\) in \(\Pi(X^*\otimes T)\): Dieselbe konstante Linearkombination der Basisrestklassen gilt bei diesem \(p,v\). Daraus folgt
\[
 P_i(v)\otimes y_i\ \subseteq\ D+X^*\otimes T .
\]
Das gilt auch für einen reinen Rang-drei-Term, dessen linke Seite bei der Projektion auf \(Q\) null wird.

**hergeleitet.** Wähle \(d-b\) rechte Auswertungen weiterer Rang-drei-Terme, deren Klassen \(\bar y_i\) eine Basis von \(S_v/T\) bilden. Im rechten Quotienten \(Y^*/T\) enthält das Bild \(D_T\) von \(D\) nach der letzten Inklusion die direkte Summe
\[
  W_T=\bigoplus_i P_i(v)\otimes K\bar y_i,\qquad
  \dim W_T=2(d-b).
\]
Hier wird vor der Projektion nach \(Q\) gezählt. Die Generatoren kommen aus *denselben* gewöhnlichen Formen \(D\), unabhängig davon, welcher Rang-drei-Term die jeweilige rechte Richtung geliefert hat.

**hergeleitet.** **Bei \(d=14\)** liegt keine gewöhnliche \(\psi_\gamma\) in \(S_v\) (M3f). Die linken \(\ell_\gamma\) spannen \(X^*\): Sonst gäbe es \(0\ne x\in X\) mit \(D|_{Kx}=0\), und der eindimensionale Mehrschnitt (MM) ergäbe \(15\le B_*=5\). Da \(Y^*/S_v\) eindimensional ist und alle gewöhnlichen rechten Formen dort nichtnull sind, hat das Bild von \(D_T\) in \(X^*\otimes(Y^*/S_v)\) Dimension drei. \(W_T\) liegt im Kern dieser weiteren Projektion. Daher \(21\ge\dim D_T\ge2(14-b)+3\), also \(b\ge5\).

**hergeleitet.** **Bei \(d=15\)** folgt bereits \(21\ge2(15-b)\), also ebenfalls \(b\ge5\). Da in beiden Fällen \(b\le e\le5\), ist \(b=e=5\). Das beweist zugleich, dass jeder Wahl einer Rang-drei-Restbasis bei generischem \(v\) eine unabhängige rechte Fünferbasis entspricht.

**hergeleitet.** Bei \(d=14\) steht nun die untere Schranke \(2\cdot9+3=21\) genau fest. Bei \(d=15\) hat \(W_T\) Dimension 20, es ist aber nicht ganz \(D_T\): Mindestens ein \(\psi_\gamma\) liegt außerhalb \(T\) (schon \(\dim D=21>3\dim T\) genügt). Schreibe seine Projektion in der Basis \(\bar y_i\). Jeder nichtnullige Koeffizient seines reinen Tensors \(\ell_\gamma\otimes[\psi_\gamma]\) trägt eine linke Richtung \(K\ell_\gamma\) außerhalb des entsprechenden \(P_i(v)\). Dieser Tensor liegt also nicht in \(W_T\). Damit auch hier \(\dim D_T=21\), und in beiden Fällen \(D\cap(X^*\otimes T)=0\).

**hergeleitet.** Für die fünf gewählten Restbasisterme sind die rohen Zweierkanäle \(P_j(v)\otimes K y_j\) wegen unabhängiger \(y_j\) direkt. Die Projektion nach \(Q\) ist nun auf \(X^*\otimes T\) injektiv. Insbesondere identifiziert sie ihre direkte Zehnersumme mit \(R(v)\) und gibt \(\dim\bar\Pi(X^*\otimes T)=5\) in \(\bar Q=Q/R(v)\). Im Fall \(d=14\) besteht die 21-dimensionale Projektion von \(D\) aus dem 18-dimensionalen \(W_T\) und drei Richtungen über \(Y^*/S_v\). Im Fall \(d=15\) ist \(D_T/W_T\) eine Gerade, in die alle 21 gewöhnlichen Formen projizieren. Diese Aussagen koppeln die Einzelauswertungen in jedem generischen \(v\) an dasselbe konstante \(D\).

## 3. Ein gemeinsames Gradbudget für alle \(v\) je Klasse

**hergeleitet.** Fixiere eine Klasse \(\gamma\). Sei auf der projektiven Ebene der rechten Richtungen \(v\) das Bündel \(E\) mit Fasern \(E_v=v^\perp\). Es ist der Kern von \(V^*\otimes\mathcal O\to\mathcal O(1)\), also \(\det E=\mathcal O(-1)\). Bilinearität von \(Z_i\) und der **feste** Kern liefern eine Bündelabbildung
\[
 F_\gamma: H\otimes E\longrightarrow Q_\gamma\otimes\mathcal O(1).
\]
Die Auswertung in \(v\) ist homogen linear; die Linksrichtung liegt in der Faser \(E_v\). Dass \(\Theta(Q)\) getötet wird, gilt identisch, denn seine Abbildungen sind \(p(v)q\). Die Determinante ist nichtnull, weil \(F_\gamma(v)\) im generischen Schnitt den Isomorphismus aus §1 gibt. Als Schnitt der Determinantenlinie ist sie ein homogenes Polynom \(D_\gamma(v)\) vom Grad \(10+5=15\): Der Zielraum trägt zehnmal \(\mathcal O(1)\), der Quellraum fünfmal \(\det E\). Die Notation \(D_\gamma(v)\) bezeichnet hier das Polynom, nicht den Ausgaberaum \(D\).

**hergeleitet.** Für einen nichtreinen Rang-drei-Term \(i\) setze \(p_{i\gamma}=L_i^{-1}\ell_\gamma\ne0\). Auf der projektiven Geraden \(v(p_{i\gamma})=0\) liegt \(p_{i\gamma}\) in \(E_v\). Der nichtnullige Vektor \(h_i\otimes p_{i\gamma}\) ist dort im Kern von \(F_\gamma(v)\): roh ist seine Auswertung \(\ell_\gamma\otimes B_i(v)\), die im Klassenquotienten verschwindet. Dieser Schluss gilt auch auf der besonderen Geraden, obwohl die früheren Ranggleichheiten nur generisch gelten. Insbesondere teilt ihre lineare Gleichung \(D_\gamma(v)\).

**hergeleitet.** Gruppiere die nichtreinen Rang-drei-Terme für diese Klasse nach der projektiven Richtung \(Kp_{i\gamma}\). Haben die \(h_i\) einer Gruppe Spannrang \(u_G\), besitzt \(F_\gamma\) entlang der zugehörigen Geraden einen Kern von Dimension mindestens \(u_G\), da dort alle \(p_{i\gamma}\) dieselbe nichtnullige Richtung bilden. Entlang dem generischen Punkt der Geraden ist die Verschwindungsordnung der Determinante mindestens \(u_G\): Über dem lokalen Ring mit Uniformisierer der linearen Gleichung kann man modulo dieser Gleichung \(u_G\) Kernvektoren zu einer Basis ergänzen und die Basis invertierbar anheben. Die entsprechenden Spalten sind durch die Gleichung teilbar. Für verschiedene Geraden addieren sich die Faktoren. Damit gilt gleichzeitig für jede der 21 Klassen
\[
 \boxed{\quad \sum_{G\text{ nach }K L_i^{-1}\ell_\gamma}
               \dim\langle h_i:i\in G\rangle\ \le 15. \quad}
\]
Dies verschärft die bloße Zahl der verschiedenen Geraden; Wiederholungen mit unabhängigen Restklassen verbrauchen weiter Grad.

**gerechnet.** Mindestens \(28-2=26\) Rang-drei-Terme sind nichtrein. Bei jeder gewöhnlichen Klasse kann es höchstens 15 verschiedene inverse linke Richtungen geben, also mindestens \(26-15=11\) Wiederholungen (als Anzahl Terme über den ersten je Gruppe). Wenn alle nichtreinen Rang-drei-Terme in einer Klasse verschiedene inverse Richtungen hätten, bräuchte \(D_\gamma\) bereits mindestens Grad 26. Für eine Restbasis aus fünf Rang-drei-Termen lassen sich die fünf Basisfaktoren auch direkt sehen: Auf \(v^\perp\) und modulo \(K\ell_\gamma\) hat der betreffende linke \(2\times2\)-Faktor Determinante proportional zu \(v(L_i^{-1}\ell_\gamma)\). Die gewichtete Gradschranke gilt aber für **alle** Rang-drei-Terme, nicht nur für diese fünf.

## 4. Überlebender Typ und Abbruch

**offen.** Übrig bleibt nur ein Typ \(63+29\) mit 28 oder 29 vollen Linksrängen, höchstens zwei reinen Termen, einer Rang-drei-Basis des festen Fünferquotienten und den 21 gewichteten Grad-15-Bilanzen. Sowohl im Fall \(d=14\) als auch bei \(d=15\) muss die rechte Fünferbasis die in §2 beschriebene exakte Projektion von \(D\) liefern. Der Gradschluss ist ein Ausschluss für eine zu breite Streuung der inversen linken Richtungen, aber kein Ausschluss des Profils: Mehrere \(L_i^{-1}\ell_\gamma\) können zusammenfallen, insbesondere bei proportionalen \(L_i\), und die Rechnung allein zeigt nicht, dass die nötigen Zusammenfälle mit ihren rechten Faktoren unvereinbar sind. Weder ein vollständiges Verfahren noch ein gemeinsames Teilmodell wird behauptet. Nach Abbruchregel endet der Durchgang hier; Rang \(\ge93\) bleibt offen.

