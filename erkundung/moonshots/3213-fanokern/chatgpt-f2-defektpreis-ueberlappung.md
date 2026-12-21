Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Defektpreis bei überlappenden Projektionen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| \(\delta+\min(\delta,h)\ge s-1\), schärfer \(\delta+\dim(D_1\cap D_2\cap D_3)\ge s-1\). | hergeleitet | Fester Kern der Dimension \(s\), der keine der drei binären Ausgabefarben trifft |
| Bei \(\delta=1\) ist der Test exakt: Die Defektgerade muss in mindestens \(s\) Farbbildern liegen. | hergeleitet / nachgerechnet | Lokaler Erzeugerraum, nicht der volle Brent-Tensor |
| \(s=3,\ h=1\): Eine Defektdimension genügt im expliziten Beispiel. | hergeleitet / nachgerechnet | Zeigt, dass der Preis \(s-1\) ohne Disjunktheit falsch sein kann |
| Keine neue Aussage zum Rang bei \(m=13\). | Geltungsbereich | Keine neue Profilausschlussrechnung |

## 1. Voraussetzungen und einzig übernommener Eingang

Sei \(X\) ein endlichdimensionaler \(\mathbb F_2\)-Raum und \(Z=X\oplus X\). Seine drei Farbräume sind \(E_1=X\oplus0\), \(E_2=0\oplus X\), \(E_3=\{(x,x):x\in X\}\). Der feste Kern \(S_0\le Z\) habe Dimension \(s\) und \(S_0\cap E_i=0\) für alle \(i\). Die beiden Projektionen sind dann auf \(S_0\) injektiv. Also ist \(S_0\) der Graph eines Isomorphismus \(f:U\to V\) zwischen \(s\)-dimensionalen Unterräumen von \(X\), mit \(f(u)=u\) nur bei \(u=0\). Setze \(h=\dim(U\cap V)\).

Für \(S_0\subseteq S\subseteq Z\) sei \(R=\sum_i(S\cap E_i)\). **Übernommen:** [Defektpreis-Bericht, §1, abgelegt in #1835](https://github.com/Justus42/matmul-rank-n2m/pull/1835/files): Der lokale Erzeugerraum für \(S\) existiert genau dann, wenn \(\operatorname{codim}_S R\le1\). „Lokal“ heißt, dass es einen von farbreinen Vektoren \((h_i,z)\), \(z\in E_i\), erzeugten Raum in \(\mathbb F_2^2\oplus Z\) gibt, dessen Projektion auf den ersten Slot surjektiv ist und dessen Projektionskern \(0\oplus S\) ist; \(h_i\) sind die drei nichtnulligen Vektoren der ersten \(\mathbb F_2^2\). Die Kantenzerlegung und der frühere F₄-Schritt werden nicht vorausgesetzt.

## 2. Beweis der Schranke

**Hergeleitet.** Bilde \(Q=Z/S_0\) mit Quotientenabbildung \(\pi\), \(D=S/S_0\), \(\delta=\dim D\), \(\bar E_i=\pi(E_i)\) und \(D_i=D\cap\bar E_i\). Jede Farbe projiziert injektiv. Die Dimension des Dreifachschnitts der \(\bar E_i\) ist exakt \(h\): Die Klasse von \((a,0)\) liegt in \(\bar E_2\) genau dann, wenn \(a\in U\). Sie liegt in \(\bar E_3\) genau dann, wenn \(a=u+f(u)\) für ein \(u\in U\). Beide Bedingungen zusammen sind äquivalent zu \(a=u+f(u)\) mit \(f(u)\in U\). Dieser Parameterraum ist \(f^{-1}(U\cap V)\), und \(u\mapsto u+f(u)\) ist injektiv.

Betrachte den Relationsraum \(L=\ker(D_1\oplus D_2\oplus D_3\to D)\), wobei die Abbildung summiert. Genau die Relationen heben sich durch die eindeutigen drei Farblifts auf Vektoren in \(R\cap S_0\) an: Die Summe der Hebungen hat Quotient null; umgekehrt stammt jeder Vektor in \(R\cap S_0\) aus einer solchen Summe. Daher ist \(\dim(R\cap S_0)\le\dim L\). Rang–Nullität liefert
\[
\begin{aligned}
\dim L
 &=\dim(D_1\cap D_2)+\dim((D_1+D_2)\cap D_3)\\
 &\le\dim(D_1\cap D_2)+\dim D_3\\
 &\le\delta+\dim(D_1\cap D_2\cap D_3).
\end{aligned}
\]
In der letzten Zeile liegt \((D_1\cap D_2)+D_3\) in \(D\). Wenn \(\operatorname{codim}_S R\le1\), dann ist \(\dim(R\cap S_0)\ge s-1\). Der gemeinsame Dreifachschnitt der \(D_i\) hat höchstens Dimension \(\min(\delta,h)\). Das beweist die behauptete Schranke. Insbesondere stellt \(U\cap V=0\) den Preis \(s-1\) wieder her, ohne dass man identische Standardkopien erkennen muss.

## 3. Exakter Test bei einer Zusatzdimension

**Hergeleitet.** Sei \(\delta=1\), \(D=\langle d\rangle\). Jede Farbe, deren Bild \(d\) enthält, liefert genau einen von null verschiedenen Vektor zu \(R\). Die Vektoren sind paarweise verschieden, da die ursprünglichen Farbräume paarweise nur in null schneiden. Drei können sich nicht zu null summieren: Im Quotienten ist ihre Summe \(d+d+d=d\). Die Zahl der getroffenen Farben ist also genau \(\dim R\). Weil \(\dim S=s+1\), muss diese Zahl mindestens \(s\) sein, und das reicht lokal.

- \(s\ge4\): Keine Defektgerade ist zulässig.
- \(s=3\): Genau die \(2^h-1\) nichtnulligen Klassen im Dreifachschnitt sind zulässig.
- \(s=2\): Genau \(9-2(2^h-1)\) Klassen sind zulässig. Denn jeder der drei Paar-Schnitte hat Dimension \(s=2\): \(\bar E_i+\bar E_j=Q\) und \(\dim\bar E_i=\dim X\). Beim Vereinigen der drei Paar-Schnitte werden die nichtnulligen Klassen des Dreifachschnitts dreifach gezählt statt einmal.

## 4. Expliziter Zeuge und Prüfer

**Hergeleitet.** In \(X=\mathbb F_2^5\) sei \(U=\langle e_1,e_2,e_3\rangle\), \(f(e_1)=e_3,\ f(e_2)=e_4,\ f(e_3)=e_5\). Dann \(s=3,\ h=1\). Die Klasse von \((e_1+e_3,0)\) hat die drei Farblifts \((e_1+e_3,0)\), \((0,e_3+e_5)\), \((e_3,e_3)\). Ihr Spann hat Dimension drei im vierdimensionalen \(S\). Der Prüfer erzeugt dazu ausdrücklich einen sechsdimensionalen Raum \(W\) und vergleicht seinen kompletten Projektionskern mit \(S\). Der Zeuge ist **keine** Matrixmultiplikationszerlegung.

**Nachgerechnet.** Aufruf im ZIP: `node pruefer.cjs`. Der Prüfer erzeugt die Quotientenräume, zählt die Farblifts unmittelbar in \(S\) und prüft unabhängig die Ungleichungen für \(\dim L\) und \(\dim(R\cap S_0)\). Die vollständige Enumeration gilt jeweils für den angegebenen festen Beispielgraphen, nicht für alle Graphen derselben Dimension.

| \(s\) | \(h\) | \(\delta\) | vollständig aufgezählte Kandidaten | lokal zulässig |
|---:|---:|---:|---:|---:|
| 2 | 0 | 1 | 63 | 9 |
| 2 | 1 | 1 | 15 | 7 |
| 2 | 2 | 1 | 3 | 3 |
| 3 | 0 | 1 | 511 | 0 |
| 3 | 1 | 1 | 127 | 1 |
| 3 | 2 | 1 | 31 | 3 |
| 3 | 3 | 1 | 7 | 7 |
| 4 | 4 | 1 | 15 | 0 |
| 2 | 0 | 2 | 651 | 186 |
| 3 | 2 | 2 | 155 | 79 |
| 4 | 4 | 2 | 35 | 35 |

Für einen Transfer auf einen konkreten Restfall müssen zuerst \(S_0\cap E_i=0\), die tatsächlich verbleibende Defektdimension und der gemeinsame Normalzeilen-Quotient aus den Brent-Gleichungen des Profils nachgewiesen werden. Für \(m=13\) wird hier kein weiterer Fall ausgeschlossen.

