Außerhalb der Stufen, ungeprüft, kein Status.

# Körperabstand für ⟨3,3,m⟩: niedrigere Relation über Dickson-Koeffizienten

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Für die universelle Menge \([A(1,z_1,z_2)^T]\), \(0\ne A\in\mathbb F_q^{3\times3}\), existiert eine homogene Relation vom Grad \(N=q^4+q+1\). | Hergeleitet | Unabhängige Gegenlesung. |
| Für \(\mathbb F_2\) ergibt die bestehende Rückkehrrechnung \(R\ge6m+\lceil 9m/1511\rceil\) statt \(6m+\lceil9m/3959\rceil\). | Hergeleitet / gerechnet, relativ zu den bereits gegengelesenen Kettenlemmata | Gegenlesung des neuen Polynomschritts. |
| \(N\) ist der kleinste Grad einer Relation, die auf der **gesamten universellen Menge** verschwindet. | Hergeleitet, mit Bézout | Keine Minimalitätsaussage über Teilmengen aus echten Zerlegungen oder über den Körperzuschlag selbst. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Anschluss an den [333-Bericht und die Opus-Gegenlesung #1596](https://github.com/Justus42/matmul-rank-n2m/pull/1596) sowie [Neon #1597](https://github.com/Justus42/matmul-rank-n2m/pull/1597), die als Lesestand des 333-Beweises ccee1cef49aae39eef43681f5bc7c69cfab4f437 nennen. Der folgende Polynomschritt ist neu gegenüber diesem Bericht und nicht unabhängig gegengelesen. Kein Lean, keine Repo-Änderung.

## 1. Homogene Relation

**Hergeleitet.** Setze \(K=\mathbb F_q,\ F=K(z_1,z_2)\), \(p=(1,z_1,z_2)^T\). Definiere die Polynome \(a,b,c\) in drei Variablen \(X=(X_0,X_1,X_2)^T\) durch
\[
  \prod_{\lambda\in K^3}(T-\lambda^TX)=T^{q^3}+a(X)T^{q^2}+b(X)T^q+c(X)T.
\]
Dass nur diese Potenzen auftreten, folgt durch Induktion über die Zahl der Koordinaten: Fügt man eine Koordinate \(x\) hinzu, wird ein additives Polynom \(L\) durch \(\prod_{s\in K}(L(T)-sL(x))=L(T)^q-L(x)^{q-1}L(T)\) ersetzt. Die Koeffizienten sind homogen von Graden \(q^3-q^2,q^3-q,q^3-1\). Sie sind unter \(GL_3(K)\) invariant: Der Basiswechsel permutiert die Faktoren. Alle drei sind formal nicht null: \(a(1,0,0)=-1\); bei \(X=(1,t,0)\) hat der Produktfaktor für den zweidimensionalen Spann eine einfache Nullstelle in \(T=0\), und sein \(q\)-tes Potenzpolynom damit einen nichtverschwindenden Koeffizienten bei \(T^q\); für \(X=p\) sind alle Wurzeln verschieden und folglich ist \(c(p)\ne0\). Homogenität und algebraische Unabhängigkeit von \(z_1,z_2\) liefern ebenso \(a(p),b(p)\ne0\).

**Hergeleitet.** Sei
\[
 D(X)=\prod_{[\lambda]\in\mathbb P^2(K)}(\lambda^TX),
 \qquad
 G_1(X)=b(X)^q-\frac{b(p)^q}{a(p)^{q+1}}a(X)^{q+1}.
\]
Wähle für \(D\) je einen beliebigen nichtnullten Vertreter. Jeder singuläre \(A\) hat einen linken Nullvektor über \(K\), also \(D(Ap)=0\). Jeder invertierbare \(A\) lässt \(a,b\) unverändert, also \(G_1(Ap)=0\). Das homogene Polynom \(G_1\) vom Grad \(q^4-q^2\) ist nicht null: An \((1,0,0)\) ist \(b=0\), aber \(a=-1\). Damit ist \(\Pi=D G_1\ne0\) mit \(\deg\Pi=q^4+q+1\). Der \(F\)-Basiswechsel aus der Rückkehrrechnung wird durch eine invertierbare lineare Substitution im Polynom rückgängig gemacht; der Grad bleibt dabei unverändert.

## 2. Konsequenz für die Steigung

**Übernommen (Quelle).** Aus der in #1596, Teil A, nachgerechneten Rückkehrrechnung genügt für eine nichttriviale homogene Relation vom Grad \(N\) die Einsetzung \(A_N=(N-2)(N+3)/6\), um \(3m\le(8A_N+5)e\) bei \(r=6m+e\) zu erhalten. Neon hat in #1597 ausdrücklich geprüft, dass die Relation Koeffizienten in \(F\) haben darf, dass der Index \(N-2\) trägt und dass Charakteristik 2 keinen Sonderfall erfordert.

**Hergeleitet / gerechnet.** Allgemein gilt damit
\[
 R_{\mathbb F_q}(\langle3,3,m\rangle)
 \ge 6m+\left\lceil \frac{9m}{4(N-2)(N+3)+15}\right\rceil,\qquad N=q^4+q+1.
\]
Für \(q=2\) ist \(N=19\) und der Nenner \(4\cdot17\cdot22+15=1511\); der Zuschlag steigt um Faktor \(3959/1511\approx2{,}62\). Für größere \(q\) bleibt die Ordnung \(q^{-8}\). Die neue Schranke kann stets mit den bisherigen Schranken maximiert werden.

## 3. Warum die universelle Relation nicht kürzer sein kann

**Hergeleitet.** Jede rationale projektive Gerade enthält mindestens
\[
 L=\frac{(q^3-1)(q^3-q)}{q-1}=q(q+1)(q^3-1)>q^4+q+1
\]
verschiedene Punkte der universellen Menge. Auf der Standardgeraden \(X_2=0\) erhält man sie aus geordneten Paaren unabhängiger Elemente \(u,v\) in \(U=\langle1,z_1,z_2\rangle_K\). Zwei Paare liefern genau dann denselben projektiven Punkt, wenn sie sich um einen gemeinsamen Skalar aus \(K^\times\) unterscheiden: \(u,v\) sind teilerfremde Polynome vom Grad höchstens eins, mindestens eines nicht konstant, und aus \(uv'=u'v\) folgt \(u'=hu,\ v'=hv\) mit einem konstanten \(h\in K^\times\). Rationale Basiswechsel liefern alle anderen Geraden. Darum muss jede universelle Relation vom Grad kleiner als \(N\) auf jeder dieser Geraden identisch verschwinden und ist durch \(D\) teilbar.

**Hergeleitet.** Für den invertierbaren Orbit sei zusätzlich
\[
 G_2(X)=c(X)^q-\frac{c(p)^q}{a(p)^q b(p)}\,a(X)^q b(X).
\]
Das ist eine nichtnullte homogene Gleichung vom Grad \(d_2=q^4-q\); die Nichtnullheit sieht man an \(X=(1,t,0)\), wo \(c=0\), aber \(a,b\) als Polynome in \(t\) nicht null sind. Schreibe \(d_1=\deg G_1=q^4-q^2\). Über einem algebraischen Abschluss von \(F\) gibt es genau den Orbit des Punkts \([p]\) unter \(GL_3(K)\) als gemeinsame projektive Nullstellen von \(G_1,G_2\). Denn \(a=0\) würde auch \(b=c=0\) erzwingen. Das Produktpolynom wäre dann \(T^{q^3}\), also wären alle Koordinaten null. Andernfalls skaliere \(X\) so, dass \(a(X)=a(p)\). Die beiden Gleichungen liefern durch Injektivität der \(q\)-ten Potenz \(b(X)=b(p)\) und dann \(c(X)=c(p)\). Die Produktpolynome sind gleich, damit sind ihre Wurzelmengen gleich und die Koordinaten von \(X\) bilden eine \(K\)-Basis von \(U\). Die Umkehrung folgt aus Invarianz und Homogenität.

**Hergeleitet.** Der projektive Orbit hat \(|GL_3(K)|/(q-1)=d_1d_2\) Punkte. Für die Zählung sind zwei verschiedene invertierbare Matrizen genau dann projektiv gleich, wenn sie skalare Vielfache über \(K^\times\) sind: Wende das Argument mit teilerfremden linearen Polynomen auf zwei unabhängige Koordinaten an. Weil der gemeinsame Nullstellenort von \(G_1,G_2\) endlich ist, haben die beiden Gleichungen keine gemeinsame Komponente. Sei \(H\ne0\) eine homogene Gleichung vom Grad \(h<d_1\), die auf dem Orbit verschwindet. Wähle über dem algebraischen Abschluss eine Linearform \(\ell\), die keinen irreduziblen Faktor von \(H\) teilt, und einen Skalar \(\gamma\), sodass \(G_2+\gamma \ell^{d_2-d_1}G_1\) mit \(H\) keinen Faktor gemein hat. Für jeden Faktor von \(H\) ist höchstens ein \(\gamma\) verboten, da der Faktor nicht beide Summanden teilen kann. [Bézouts Satz für ebene Kurven](https://ocw.mit.edu/courses/18-725-algebraic-geometry-fall-2015/ec341c7a2524e5dba7c3e939f322613a_MIT18_725F15_notes.pdf#page=16) gibt dann höchstens \(h d_2<d_1d_2\) gemeinsame Punkte, Widerspruch. Der Quotient einer universellen Relation nach \(D\) muss auf dem Orbit verschwinden, weil \(D\) dort nicht null ist. Er braucht also mindestens Grad \(d_1\); zusammen ist der Minimalgrad \(N\).

**Offen.** Dieser Minimalgrad betrifft das universelle Superset aller möglichen linken Faktoren. Eine bessere Ordnung in \(q\) über diesen Ansatz braucht zusätzliche Bedingungen aus Brent an die tatsächlich auftretenden Faktoren oder eine schärfere Rückkehrrechnung. Die untere Schranke ist keine Bestimmung der endlichen Steigung.

