Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Über jedem Körper gilt \(R_K(\langle3,3,m\rangle)\ge 6m+3\) für alle \(m\ge18\)**, statt bisher \(m\ge28\). | hergeleitet, Prosa relativ zu den benannten Eingängen | Unabhängig gegenlesen: ebenenspezifischer Blockpreis, Gleichheit und Matrixbüschel, Ein-Kanal-Version von (AS). |
| \(\Delta=1\) fällt im gesamten Auftragsbereich \(m\ge18\). Insbesondere ist das Fenster \((3,0,3)\) dort vollständig geschlossen. | hergeleitet aus zwei Anwendungen von (MM), rechtem Blockträger und Determinante | Kein Ausschluss von \(m<18\) beansprucht. |
| \(\Delta=2,\ g\ge3\) fällt mit (KS) und der verschärften Ein-Kanal-Zählung bereits ab \(m=11\). | hergeleitet; die schärfere Version von (DK) ist in Fable §3 angemerkt, hier ausgerechnet und in (KS) eingesetzt | Keine Gesamtaussage unter \(18\), weil der Auftrag den Zweig \(\Delta=0\) dort ausnimmt. |

# ⟨3,3,m⟩: Schwelle 18

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main, 3e240914348096d69ed51f17b46ea7cc384e34d1](https://github.com/Justus42/matmul-rank-n2m/commit/3e240914348096d69ed51f17b46ea7cc384e34d1). [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/auftrag-chatgpt-333-unter-28.md). Nur Prosa, keine Repo-Änderung, kein Lean und keine anderen Formate.

## 1. Eingänge und Vorzeichen

**übernommen (Quelle).** [Schwelle 28, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/chatgpt-333-schwelle.md), [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/opus-gegenlesung-333-schwelle.md), [Mehrschnitt (MM), §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md), [Fable (KZ), (DK), (KS)](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/fable-delta-positiv.md). Für eine Zerlegung der Länge \(6m+2\) verwende Fables \(g+2\epsilon_1+2\Delta+t=8\), \(t=t_1=2m+l-2j\), \(l\le m+2\), \(j=\dim G\). \(S'=(\widehat W^*)^{-1}G\) erscheint im generischen Zeilenraum als \(S'\otimes T^*\), wobei \(\dim T=2\). Fables dünne Rückkehr \(g\le2\) und alle kürzeren Zerlegungen sind für \(m\ge7\) ausgeschlossen. Bei \(g\ge3\) bleiben \(\Delta=0,1,2\). \(\Delta=0\) fällt nach dem vorigen Bericht für \(m\ge18\); seine Rechnung ist \(2m\le j+2t\), also \(m\le2+3t\le17\), da \(t\le5\). Dieser Zweig wird nicht neu aufgerollt.

**hergeleitet.** Präzisierung der alten Schwelle bei \(t=2\): Die stetige Rechnung allein lässt \(m\le20\) zu. Bei \(m=20\) liefern die alten Ungleichungen \(j\le30,\ b\ge6,\ u\ge8\), also \(b+2u\ge22>21\). Bei \(m=19\) sind \(j\le28,\ b\ge6,\ u\ge7\). Nur \(b=6,u=7\) könnte den paritätslosen Preis \(20\) einhalten; \(b+u=13\) ist ungerade und der tatsächliche Preis \(21>20\). Wie von Opus festgestellt, war \(19\) richtig, aber nicht aus der stetigen Rechnung allein begründet.

## 2. \(\Delta=1\): Auf einer Ebene durch die Nullrichtung zahlt man den Ausnahmeblock höchstens einmal

**übernommen (Quelle).** Der einzige Ausnahmeblock \(I\) hat \(\dim\mathcal A_I=2\) und \(\dim(L\cap F^I)=b-1\) für \(b=\dim G_I\ge2\). Der gewöhnliche Ausgabedualteil ist konstant von Dimension \(j-b\). Sei \(H_0=(W_0^*)^{-1}(K^I)\) die konstante Ausgabehülle auf \(I\), \(h_I=\dim H_0=b+u\), \(u\ge0\). Ihr gemeinsamer linker Annullator enthält eine Gerade \(N\subset X_K\). Sei \(U^*\subset Y_K^*\) der Spann aller \(\phi(x,\cdot)\) mit \(\phi\in H_0,\ x\in X_K\), \(k=\dim U^*\). Der gegengelesene Brent-Schritt gibt \(\dim J_I\ge2k\), und das Büschel gibt \(u+\dim J_I\le m+1\), also
\[
 u+2k\le m+1. \tag{A}
\]
Dies hält die Parität ausdrücklich fest: Die Untergrenze \(2k\) für den rechten Rang ist gerade, insbesondere \(2k\ge2\lceil h_I/2\rceil\).

**hergeleitet.** Setze \(d=2m-j-2t\). Der erste, bereits geprüfte Einsatz von (MM) auf einer beliebigen festen Ebene sagt \(b\ge d\), weil zwei Kopien von \(G_I\) zusammen höchstens \(2b\) und der gewöhnliche Teil nur einmal \(j-b\) kosten.

**hergeleitet.** Wähle jetzt \(E=N+Kx\) für \(x\notin N\). Nach Einschränkung auf \(E\otimes Y_K\) liegen beide generischen Kopien des Ausnahmeblocks im **selben** konstanten Bild von \(H_0\): In jeder Kopie liegt der Ausnahmeanteil wegen seiner Trägerbedingung in der Skalarerweiterung von \(H_0\), und dieses Bild annulliert \(N\otimes Y_K\). Seine Dimension ist genau \(r_x=\dim\{\phi(x,\cdot):\phi\in H_0\}\). Der gewöhnliche Teil kostet wieder höchstens \(j-b\). Der gemeinsame Quotient aus (MM) liefert somit
\[
 2m\le (j-b)+r_x+2t,\qquad
 r_x\ge b+d\qquad\text{für jedes }x\notin N. \tag{P}
\]
Hier wird weder der Ausnahmeblock getötet noch werden seine zwei beweglichen Kopien gleichgesetzt. Gezählt wird ihr gemeinsames konstantes **Bild** auf der gewählten Ebene.

**hergeleitet.** Die gleiche Aussage gilt für jedes \(x\in X_{\bar K}\setminus N_{\bar K}\), wobei \(\bar K\) ein algebraischer Abschluss ist. Dafür erweitere die bestehenden \(H_0,S'\) und den gewöhnlichen Teil, wähle \(E=N_{\bar K}+\bar K x\) und führe (MM) mit zwei über \(\bar K\) generischen Schnitten aus. Die Einbettungen des ursprünglichen rationalen Funktionskörpers sind injektiv und erhalten die Ränge; man muss keine neue Blockzerlegung über \(\bar K\) identifizieren. Dimensionen von \(H_0,U^*\) bleiben erhalten.

**hergeleitet.** Weil \(r_x\le h_I=b+u\) und \(r_x\le k\), folgt \(u\ge d\) und \(k\ge b+d\ge2d\). Zusammen mit (A):
\[
 m+1\ \ge\ u+2k\ \ge\ 5d
 \ \ge\ 5\left\lceil\frac{m-2-3t}{2}\right\rceil. \tag{G}
\]
Die letzte Rundung ist genau \(j\le\lfloor(3m+2-t)/2\rfloor\), also äquivalent zur ganzzahligen Parität \(l\equiv t\pmod2\). Ohne Rundung folgt \(3m\le12+15t\). Für \(t\le2\) ist damit \(m\le14\); im Auftragsbereich bleibt nur \(t=3\), also \(m\le19\) und nach der Bilanz \((g,\epsilon_1,t_1)=(3,0,3)\).

**hergeleitet.** Die verbleibende arithmetische Randlage: Bei \(m=18,t=3\) liefert \(j\le26\) den Wert \(d\ge4\), also \(5d\ge20>19\). Bei \(m=19,t=3\) liefert \(j\le28\) wiederum \(d\ge4\). Diesmal muss \(20\ge u+2k\ge5d\ge20\) Gleichheit sein. Sie erzwingt \(d=4,\ j=28,\ b=4,\ u=4,\ k=8\) und \(h_I=8\). Insbesondere verlangt (P) \(r_x\ge8\) für jede Richtung außerhalb von \(N_{\bar K}\).

**hergeleitet.** Diese Gleichheit ist geometrisch unmöglich. Wähle eine Basis \(x_1,x_2\) von \(X_K/N\) mit Repräsentanten in \(X_K\). Die Kontraktionen \(\phi\mapsto\phi(x_i,\cdot)\) sind Matrizen \(A_1,A_2:H_0\to U^*\) der Größe \(8\times8\), da \(H_0\) auf \(N\otimes Y_K\) verschwindet. (P) verlangt, dass \(\lambda A_1+\mu A_2\) für jedes \([\lambda:\mu]\in\mathbb P^1(\bar K)\) invertierbar ist. Insbesondere wäre \(A_2\) invertierbar. Dann ist \(\det(A_1+sA_2)\) ein Polynom vom Grad genau \(8\) mit Leitkoeffizient \(\det A_2\ne0\). Es hat über \(\bar K\) eine Nullstelle, im Widerspruch zu (P). Damit fällt \(\Delta=1\) für alle \(m\ge18\), ohne Lemma B erneut zu brauchen.

## 3. \(\Delta=2\): Der dünne Kanal hat nur \(m\), nicht \(2m\) Dimensionen

**übernommen (Quelle).** [Fable §§3–6](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/fable-delta-positiv.md) und [Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/opus-gegenlesung-kanalzerlegung.md). Bei \(\Delta=2,\ g\ge3\) sind nur \((g,\epsilon_1,t)=(4,0,0)\) bzw. \((3,0,1)\) möglich. Die Beweise von (KS) für diese beiden Fälle enden entweder beim dünnen Kanal \(g^\tau\le2\) oder im Sonderfall (INV), der ohne die alte Schwelle 24 einen Widerspruch gibt. Genauer: bei \(t=0\) sind die beiden Kanäle isomorph, bei \(t=1\) und ausgearteter Kopplung gilt \(g=g^{\tau_1}+g^{\tau_2}\); im nicht ausgearteten Fall ist es genau Fables Tabelle in §5.2, deren letzte Zeile (INV) widerspricht. Die folgende Rechnung ersetzt (DK) in allen anderen Zeilen. Fable nennt die bessere Ein-Kanal-Version von (AS) bereits in der Bemerkung nach (DK), setzt sie aber nicht in (KS) ein.

**hergeleitet.** Für einen dünnen Kanal ist \(l^\tau\le \dim S'+t-m=(l+t)/2\le(m+3)/2\) nach (KZ). Sein Rückkehrraum hat die ganzzahlige Dimension \(s^\tau=m-(l^\tau+g^\tau)/2\), also \(s^\tau\ge\lceil(3m-7)/4\rceil\). Nach (K) gilt \(\dim C^\tau_a\ge s^\tau-2a\) auch für \(g^\tau=0,1\). Wähle
\[
 a=\left\lfloor\frac{3m-8}{8}\right\rfloor
 =\left\lfloor\frac{\lceil(3m-7)/4\rceil-1}{2}\right\rfloor .
\]
Dann ist \(C^\tau_a\ne0\). Für \(0\ne v\in C^\tau_a\) liegen sämtliche bis zum Grad \(a+1\) ausgewerteten Monome in den beiden Multiplikationsrichtungen, multipliziert mit \(v\), in **demselben** \(J^\tau\). Die Injektivität aus (AS) ist dieselbe wie im ganzen Schnitt, weil \(C^\tau_a\subset C_a\); nur der Zielraum wird kleiner. Also \(\binom{a+3}{2}\le\dim J^\tau=m\), nicht \(2m\).

**hergeleitet.** Für \(m\ge11\) gilt \(a\ge3\). Die Definition liefert ganzzahlig \(m\le\lfloor(8a+15)/3\rfloor\). Aber \(6\bigl(\binom{a+3}{2}-(8a+15)/3\bigr)=3a^2-a-12>0\) für \(a\ge3\). Damit ist (DK) schon ab \(11\) ausgeschlossen. Der unveränderte Rest von (KS) liefert so den Ausschluss auch von \(\Delta=2\) im gesamten Auftragsbereich.

## 4. Zusammensetzung und Gegenlesung

**hergeleitet.** Für \(m\ge18\) fällt jede Zerlegung der Länge \(6m+2\): entweder \(g\le2\) nach dem Eingang, oder \(\Delta=0\) nach der alten Schwelle \(18\), \(\Delta=1\) nach §2 bzw. \(\Delta=2\) nach §3. Kürzere Längen sind bereits ausgeschlossen. Damit folgt die behauptete Untergrenze \(6m+3\) über jedem Körper für \(m\ge18\). Der Auftrag ist an der gewünschten Schwelle abgeschlossen.

**offen.** Für die Gegenlesung zuerst prüfen: (i) beide transportierten Ausnahmeblock-Bilder liegen nach Einschränkung auf \(E\otimes Y\) im selben konstanten Bild; (ii) (P) gilt für sämtliche Richtungen über \(\bar K\), weil die Schnitte erst danach generisch gewählt werden; (iii) in (DK) liegt der ganze gewichtete Polynombildraum in \(J^\tau\). Keine Aussage zur Gültigkeit von \(6m+3\) unter \(18\) und kein Rückgriff auf eine zusätzliche Sättigung aus der Literatur.
