Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ Nr. 7 über F₂: IIa-3 und die dritte IIb-Bahn

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| IIa-3 widerspricht einer expliziten Relation zwischen den Normalenspalten. Die Relation gilt für Einzel- und Dreieratom, vor jedem gemeinsamen Lift. | hergeleitet | \(r_4=Y_0+Y_1+Y_2,\ p=(E',0,0),\ s=(0,Y_1,Y_2)\) |
| Die dritte IIb-Bahn hat keinen gemeinsamen Frobeniusfaktor für die beiden notwendigen Trägerfarben. | hergeleitet | \(r_4=E',\ \operatorname{rk}(p|_{E'})=0\), unabhängig von \(s\) |
| IIa-3: 112 lokal zulässige \(\Omega\)-Projektionen, Normalenrang genau 11 statt 12. IIb: In keinem der 512 binären \(s\)-Tripel sind beide Farben mit demselben Faktor möglich. | nachgerechnet | Lokaler Test einschließlich beider roher Spalten, kein Brent-Lift |

## 1. Eingänge und Skalierung

**Übernommen.** Der Auftrag betrifft nur die zwei Modelle aus [Opus A1, §§2.1, 2.3 und 4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/opus-c12-nr7-a1.md). Ich benutze die dortige Reparatur A1 (§1.2) zusammen mit den Eingängen in [Helium, Unterfälle §0 und §1.1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-c12-nr7-unterfaelle.md), dem [E₁₁-Hebel §§1, 3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-f2-e11-hebel.md) und [Opus' Gegenlesung §A2/A4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/opus-gegenlesung-c12-nr7-nr8.md). Insbesondere: \(E=Y_0,\ E'=Y_1+Y_2\); \(j_0\) ist binär und trägt auf \(Y\) nur bei \(P_0,Q_1\), beide auf \(E=0\). \(H_0\) hat die binäre Basis \(T_1,T_2,T_3\) und der vierte H-Generator ist \(T_5+\zeta T_4\), \(T_4=e_2\otimes j_0\), wobei \(e_2=(0,0,1)\). Die lineare H-Relation in dieser Basis ist \(R'=(s+\zeta p,r_4)\), und die beiden rechten Identitäten sind \(j_0=\sum_j p_j\cdot T_j,\ r_4\cdot T_5=\sum_j s_j\cdot T_j\) (Skalierung \(m=s_{\rm inn}\)). Der Frobeniusvektor zu \(R'\) ist ein nichtnulliges \(K\)-Vielfaches von \(E(a)j_0\), \(K=\mathbf F_2(\zeta)\); er ist **linear** in den Koeffizienten von \(R'\), nicht semilinear. Die zwölf Normalenspalten \(Z_4\) sind unabhängig und auf \(\Omega\) getragen.

**Hergeleitet.** Um das Tripel \(s=(s_1,s_2,s_3)\) nicht mit der inneren Variablen zu verwechseln, schreibe \((x,y)\) für die rohen inneren Variablen. An einer \(\Omega\)-Stelle sei \(A(x,y)=\alpha x+\beta y\) mit \(\alpha,\beta\in\mathbf F_2^3\) unabhängig, \(Q(x,y)\) das rohe rechte Büschel, \(N=\alpha\times\beta\). Setze
\[
  g=j_0(Q),\qquad L=r_4(A),\qquad S_*= \sum_{j=1}^3 s_j(A)h_j ,
  \qquad T_j(Q)=A h_j,\quad h_j\in\mathbf F_2.
\]
Diese drei binären linearen Formen werden im Folgenden auch als affine Polynome an \((x,y)=(1,z)\) geschrieben. Wir verwenden \(z\) als Namen für die transzendente Auswertung \(\zeta\). Mit roher vierter H-Auswertung \(H_4\) gilt
\[
  T_5(Q)(1,z)+z e_2 g(1,z)=A(1,z)H_4.
\]
Die Spalten von \(Z_4\) lassen sich in diesen Variablen stellenweise gemeinsam zurückskalieren. Tatsächlich hat man in der physischen Normierung \(a=A/\lambda,\ q=\lambda Q\), also die H-Werte \(\lambda^2(h_1,h_2,h_3,H_4)\); die Normale des bewegten linken Paars ist \(N/\lambda^2\) bei innerer Determinante eins (sonst mit einem gemeinsamen Nichtnullfaktor). Somit sind die Zeilen von \(Z_4\) bis auf Nichtnullfaktoren \(N\otimes(h_1,h_2,h_3,H_4)\). Insbesondere ergibt eine konstante Relation in den ersten drei Kanälen tatsächlich eine Relation in \(Z_4\).

**Hergeleitet.** In den rohen Auswertungen lauten die lineare Relation und der Frobeniusvektor
\[
 LH_4=S_*+zg,\qquad
 F_* = S_*^2+zg^2+L^2H_4=\kappa E(A)g,\quad\kappa\ne0. \tag{1}
\]
Für die zweite Identität gilt \(\sum_j p_j(A)h_j=g\); im Frobeniusoperator bleibt der Faktor \(z\) stehen, während sich das binäre \(h_j\) quadrieren lässt, ohne sich zu ändern. \(E(a)j_0(q)=E(A)g\) ist unter der physischen Skalierung invariant. Im Produkt \(E(A)g\) sind auf dem Träger \(U\) beide Reihenfolgen \((E(A),g)=(1,z),(z,1)\) notwendig, und außerhalb ist das Produkt null. Die Normierung auf \(xy\) ist der zitierte Eingang (Helium §0). Die Notwendigkeit beider Reihenfolgen lässt sich direkt sehen: In der Brent-Kontraktion mit \(E,j_0\) ist \(Y\) null und jede \(\Omega\)-Stelle außerhalb des Trägers ebenfalls. Bei nur einer Reihenfolge läge der gesamte Beitrag in einer festen Rang-eins-Linie im inneren \(2\times2\)-Raum, während die kontrahierte Zielmatrix invertierbar ist (Opus A1 §2.2).

## 2. IIa-3: ein fehlender Normalenrang statt eines Lifts

**Hergeleitet.** Für binäre lineare Formen \(L,B\) in \((1,z)\) gilt
\[
 LB(L+B)=z(1+z)\det(L,B),
\]
weil bei linearer Unabhängigkeit \(L,B,L+B\) die drei nichtnulligen binären Formen sind und sonst das Produkt null ist. Schreibe
\[
  c=\det(L,S_*),\qquad d=\det(L,g).
\]
Multipliziere \(F_*\) in (1) mit \(L\) und ersetze \(LH_4\), **ohne durch \(L\) zu teilen**. Es folgt
\[
 L F_*=L S_*(L+S_*)+z Lg(L+g)
      =z(1+z)(c+zd). \tag{2}
\]
Ist eine Stelle außerhalb von \(\operatorname{supp}U\), so ist \(F_*=0\), also \(c=d=0\). Das gilt auch bei \(L=0\) und an Typ‑0‑Stellen.

**Hergeleitet.** In IIa-3 gilt \(g=E'(A)h_1\) und \(r_4=E+E'\). Auf \(\operatorname{supp}U\) ist also \(h_1=1\) und
\[
  L=E(A)+g=1+z,\quad d=1,\quad F_*=\kappa z .
\]
Aus (2) folgt \(\kappa=c+z\) auf jeder Trägerstelle. Es gibt damit ein einziges Bit \(c_*\), nämlich den konstanten Koeffizienten von \(\kappa\), und auf **ganz** \(\Omega\) gilt
\[
  \det(L,S_*+c_*g)=0.
\]
Im Außenraum ist \(\det(l(A),b(A))=(l\times b)\cdot N\) für binäre Kovektoren \(l,b\). Mit \(s=(0,Y_1,Y_2)\) ergibt sich die folgende Relation (Normalenkomponenten \(N_0,N_1,N_2\), H-Kanäle \(h_1,h_2,h_3\)):
\[
  c_*(N_1+N_2)h_1+(N_0+N_2)h_2+(N_0+N_1)h_3=0. \tag{3}
\]
Sie ist als Linearkombination der Spalten nichttrivial, schon der \(N_0 h_2\)-Koeffizient ist 1. Da \(Z_4\) auf \(Y\) null ist, ist (3) eine globale Abhängigkeit. Das widerspricht dem übernommenen Rang zwölf. Der Beweis muss weder \(c_*\) bestimmen noch das Atom genauer beschreiben. Er greift bei \(r_4(P_0)=1\) und benutzt keine Lift-Bedingung für \(r_4(P_0)=0\).

## 3. Dritte IIb-Bahn: die benötigten Farben sehen verschiedene Faktoren

**Hergeleitet.** Aus \(p|_{E'}=0\) folgt \(p=(b_1E',b_2E',b_3E')\) mit einem nichtnulligen binären Koeffizientenvektor (denn \(f\cdot p=E'\)). Ein binärer Wechsel der \(H_0\)-Basis setzt \(p=(E',0,0)\), ohne irgendeine Normalform für \(s\) vorauszusetzen. Auf dem Träger von \(U\) ist damit \(h_1=1\), und jetzt ist \(L=E'(A)=g\). Daher \(d=0\), und (2) gibt für die beiden notwendigen Farben
\[
  \kappa\,g=(1+z)c,\qquad c=1
\]
(weil \(L F_*\ne0\)). Bei \(g=z\) wäre \(\kappa=(1+z)/z\), bei \(g=1\) wäre \(\kappa=1+z\). Diese Faktoren sind verschieden. Damit fällt die Rang-null-Bahn unabhängig von den beiden anderen IIb-Bahnen und ohne die frühere Rang-zwei-Annahme.

## 4. Prüfer und Reichweite

**Nachgerechnet.** `pruefer.py` prüft (2) direkt polynomial und erzeugt alle 42 Rahmen, alle acht binären \(h\)-Masken und beide Spalten von \(T_5(Q)\) gemeinsam. Es verwendet die übernommenen Koeffizientengleichungen \(x(A\times T_5(Q))=y(Y_1(A),Y_0(A),0)g\) und \(r_4\cdot T_5(Q)=S_*\). Es ermittelt \(\kappa\) als gekürzten Quotienten, statt ihn vorzuschreiben. An inaktiven Stellen wird \(F_*=0\) verlangt. Für IIa-3 ist der gemeinsame Quotient \(1+z\), also \(c_*=1\). Es bleiben lokal 4 Projektionen der Farbe 1, 8 der Farbe 2, 4 vom Typ 0 und 96 mit \(g=0\). Der Prüfer testet (3) zeilenweise und den Rang der gesamten projizierten Normalenmatrix durch exakte Elimination über \(\mathbf F_2(z)\); der Rang ist 11. Die ausgelassenen unbekannten rechten Koordinaten können die Relation nicht beheben: Sie kommen in (3) nicht vor. In IIb wird über alle \(8^3=512\) Tripel \(s\) gezählt, also nicht nur über einen Bahnvertreter. 504 erlauben lokal Farbe 2, keines erlaubt Farbe 1; der algebraische Widerspruch in §3 benötigt diese stärkere lokale Beobachtung nicht.

**Hergeleitet.** Der Weg aus Nr. 1/2 ist hier das gemeinsame Budget auf **rohen** Daten: Die Frobeniusgleichung und die rechte H-Relation müssen dieselben binären Kanäle benutzen. Man braucht weder einen zusätzlichen Moment noch einen vollen Brent-Lift. Der Beweis erledigt genau die zwei beauftragten Modelle unter den angegebenen Eingängen. Im ZIP liegen `run.sh`, `pruefer.py` und die Ausgabedatei; das Repo wurde nicht verändert.

