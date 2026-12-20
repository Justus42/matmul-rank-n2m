Außerhalb der Stufen, ungeprüft, kein Status.

# Lineare Dreiernähte in den fünf binären 79ern

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Keine Dreiernaht mit $d_P(S)\ge15$. Das Maximum ist 14.** | Hergeleitet und nachgerechnet | Alle dreidimensionalen $S\le\mathbb F_2^{16}$ in allen fünf vorgegebenen Eingaben. |
| Die fünf Eingaben haben genau **zwei** Produktspannen. | Nachgerechnet | $P_{s0}=P_{s3}=P_{s4}=P_{s5}\ne P_{s2}$, direkter Vergleich kanonischer Basen. |
| Der Schnitt mit maximalem Verlust liefert jeweils 65 Produkte, nicht 64. | Nachgerechnet | Eine ausgegebene Zerlegung je Eingabe; vollständiger Brent-Test mit je 6.084 Koeffizienten. Kein neuer Rangrekord. |

## 1. Quotient nach den obligatorischen Ausgabescheiben

**Übernommen:** [Nahtbericht](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/3215-binaer/chatgpt-3216-79er-naehte.md), §1. $E=\mathbb F_2^{16}$, $V=\mathbb F_2^{12}$. Der Produktspann $P\le V\otimes E$ enthält den Ausgabescheibenspann $C\otimes E$ mit $\dim C=3$. Für eine Naht $S$ hat der Schnitt Produktspanndimension $79-d_P(S)$.

**Hergeleitet:** Setze $Q=P/(C\otimes E)\le(V/C)\otimes E$. Schreibe jedes Element als $9\times16$-Matrix und nenne seinen Zeilenraum $L(x)\le E$. Dann gilt
$$
d_P(S)=3\dim S+\dim Q(S),\qquad Q(S)=\{x\in Q:L(x)\le S\}.
$$
Denn der volle Urbildraum von $(V/C)\otimes S$ ist $V\otimes S+C\otimes E$; ein Element von $P$ darin kann durch Subtraktion eines Elements von $C\otimes E\subseteq P$ in $P\cap(V\otimes S)$ gebracht werden. Der Kern auf diesem Schnitt ist $C\otimes S$. Gesucht ist bei $\dim S=3$ somit ein $Q(S)$ mit wenigstens 64 Elementen einschließlich Null.

**Nachgerechnet:** $\dim P=79$ und $\dim Q=31$ in jeder Eingabe. Brent wurde am vollständigen Eingangstensor und an allen 9.216 Koeffizienten geprüft. Die Gleichheit der vier Spannen wurde auf den 192 Bit langen Produkten selbst geprüft, nicht an Prüfsummen, Zählwerten oder vermuteten Symmetrien.

## 2. Alle Codewörter von Matrixrang höchstens drei, ohne Zufallsfilter

**Hergeleitet:** Für $x\in Q$ mit Matrixrang höchstens drei hat die Kontraktion $t\mapsto tx$ auf $(V/C)^*$ einen Kern der Kodimension höchstens drei. In **jedem** festen vierdimensionalen Unterraum dieses Dualraums liegt daher ein nichtnulliges $t$ mit $tx=0$. Es genügt, für die 15 nichtnulligen $t$ eines solchen Unterraums die binären Kerne $\ker(x\mapsto tx)$ vollständig aufzuzählen. Das Programm wählt den Unterraum deterministisch, um die Summe der Kerngrößen zu verringern; die Wahl beeinflusst allein die Laufzeit. Ein Wort, das in mehreren Kernen vorkommt, wird anhand seiner vollständigen 144 Bit nur einmal gezählt. Der Matrixrang und der Zeilenraum jedes behaltenen Wortes werden durch exakte binäre Elimination ermittelt.

**Nachgerechnet:** Die beiden repräsentativen Rechnungen:

| Spann | Besuche in den 15 Kernen, ohne Null | Nichtnullwörter der Ränge 1 / 2 / 3 | Verschiedene Zeilenräume der Ränge 1 / 2 / 3 |
|---|---:|---:|---:|
| s0, auch s3/s4/s5 | 4.980.721 | 81 / 4.444 / 127.396 | 81 / 4.378 / 123.288 |
| s2 | 2.883.569 | 66 / 2.306 / 51.966 | 66 / 2.246 / 48.920 |

## 3. Warum die Kandidaten alle Dreiernähte abdecken

**Hergeleitet:** Gewichte jeden aufgezählten Zeilenraum $L$ mit der Anzahl $h(L)$ seiner Wörter. Für jeden dreidimensionalen $S$ gilt exakt $|Q(S)|=1+\sum_{0\ne L\le S}h(L)$. Die relevanten Nähte entstehen ohne rohe Aufzählung aller $\left[\begin{smallmatrix}16\\3\end{smallmatrix}\right]_2=1\,675\,267\,338\,435$ Dreiräume:

1. Hat $Q(S)$ ein Wort vom Matrixrang drei, ist $S$ dessen Zeilenraum und steht schon in der Liste.
2. Enthält $Q(S)$ ein Wort vom Rang zwei mit Ebene $L$ und ein weiteres Wort mit Zeilenraum $M\nleq L$, ist $S=L+M$. Man prüft also die Joins von Ebene und Richtung sowie die Joins von zwei verschiedenen Ebenen mit gemeinsamer Richtung.
3. Sind alle Wörter in $L$ getragen, kann man die Anzahl direkt auf $L$ bestimmen. Das Programm nimmt zusätzlich eine beliebige Dreiererweiterung pro auftretender Ebene in die Kandidatenliste auf. Gibt es gar kein Wort vom Rang zwei oder drei, so tragen nur die sieben Richtungen von $S$ bei. Nach der Rechnung liegt auf jeder Richtung höchstens ein Nichtnullwort, daher $|Q(S)|\le8$. Auch in diesem Fall ist die gesuchte Zahl 64 ausgeschlossen.

**Nachgerechnet:** 160.000 verschiedene Kandidaten für s0, 55.436 für s2. Die Rechnung über $h$ sowie die direkte Rangprüfung aller Kandidaten mit $d_P\ge13$ ergeben in beiden Spannen das Maximum 14. Außerhalb der Liste ist $d_P\le12$ in beiden Spannen: Ohne Rang-drei-Wort liegen dort alle Wörter in einer Ebene oder alle haben Rang eins. Die größte Anzahl Wörter inklusive Null in einer Ebene beträgt höchstens acht (die Rechnung verwendet $h$). Es gab also genau acht bzw. sechs maximale Dreiernähte. Die Basen aller Maxima stehen im Laufprotokoll. Damit werden alle Dreiräume kontrolliert; es gibt keinen nicht nachgerechneten Solver-Rest.

| Spann | Kandidaten nach $d_P=10,11,12,13,14$ | Beispielbasis mit $d_P=14$ |
|---|---|---|
| s0, auch s3/s4/s5 | 1.131 / 95.861 / 61.569 / 1.431 / 8 | (2048, 29696, 40960) |
| s2 | 392 / 20.452 / 33.514 / 1.072 / 6 | (64, 4128, 9477) |

## 4. Brent, Reichweite und Reproduktion

**Nachgerechnet:** Für jede Eingabe wurde eine maximale Naht projiziert, aus den projizierten reinen Produkten eine Basis gewählt und die Ausgabefaktoren aus den Zielscheiben neu gelöst. Alle fünf Dateien `s*.m13.json` enthalten 65 Produkte. Sie wurden außerdem mit einem separaten, direkten Koeffizientenprüfer geprüft. In den Bitmasken ist das niedrigste Bit die erste Koordinate; die Faktoren sind zeilenweise kodiert.

**Hergeleitet:** Der Ausschluss betrifft den vollen projizierten Produktspann der fünf vorgegebenen 79er. Er schließt nicht aus, dass eine echte Neuzerlegung in einem kleineren Spann gelingt, auch nicht in einem geeigneten Teilraum eines 65-dimensionalen Bildspanns. Insbesondere entscheidet er nicht, ob der binäre Rang 64 oder 65 ist.

**Übernommen:** Die fünf Eingabe-Zerlegungen stammen aus [dem Repo-Ordner zum 79er-Schnittversuch](https://github.com/Justus42/matmul-rank-n2m/tree/main/erkundung/moonshots/3215-binaer/pruefer). Die unveränderten Eingaben, Blob-IDs, Programme, Ausgaben und die reproduzierbaren Befehle liegen im ZIP. Python-Standardbibliothek, kein MILP, kein Zufallsfilter, keine Repo-Änderung.
