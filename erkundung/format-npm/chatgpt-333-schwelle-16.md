Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| \(R_K(\langle3,3,m\rangle)\ge 6m+3\) über jedem Körper bereits für **\(m\ge16\)**. | hergeleitet, Prosa relativ zu den benannten Eingängen | Unabhängig gegenlesen: Kürzung eines gewöhnlichen Blocks und Übertragung auf die Rückkehrabbildung. |
| Bei \(\Delta=0\) erzwingt die Kürzung \(m\le15\); bei \(\Delta=1,\ g\ge3\) liefert die Kombination mit der Rückkehrbilanz ebenfalls \(m\le15\). | hergeleitet | Keine Aussage zum Ausschluss von \(m=15\). |
| Bei \(\Delta=2,\ g\ge3\) genügt weiterhin der Ein-Kanal-Ausschluss aus dem Bericht zur Schwelle 18. | übernommen (Quelle) | Dieser Teil wird nicht neu bewiesen. |

# ⟨3,3,m⟩: Schwelle 16 durch Kürzung eines gewöhnlichen Blocks

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main, 3e240914348096d69ed51f17b46ea7cc384e34d1](https://github.com/Justus42/matmul-rank-n2m/commit/3e240914348096d69ed51f17b46ea7cc384e34d1). Zusätzlich eigener übergebener Bericht `chatgpt-333-unter-28.md` („Schwelle 18“), gleicher Basiscommit; nicht als bereits gemergt vorausgesetzt. Keine Repo-Änderung, kein Lean.

**übernommen (Quelle).** [Schwelle 28](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/chatgpt-333-schwelle.md), [Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/opus-gegenlesung-333-schwelle.md), [Mehrschnitt MM und Blockpreis M](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md) und [Fable (KS)](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/fable-delta-positiv.md). Für Länge \(6m+2\) verwenden wir \(g+2\epsilon_1+2\Delta+t=8,\ j=(2m+l-t)/2,\ l\le m+2\). Bei \(m\ge16\) sind \(g\le2\) und kürzere Zerlegungen nach den Eingängen ausgeschlossen. Damit sind \(\Delta=0,1,2\) die einzigen Möglichkeiten. Für den Zweierblock bei \(\Delta=1\) schreiben wir wie im Bericht „Schwelle 18“ \(b=\dim G_I\), \(h_I=b+u\) für die Dimension der konstanten Ausgabehülle \(H_0\), \(U^*\) für ihren rechten Träger und \(k=\dim U^*\). Für die Rückkehr schreiben wir dagegen \(h=2m-\dim C_0=(l+g)/2\), nicht \(h_I\).

## 1. Gewöhnlichen Block kürzen

**übernommen (Quelle).** Ein gewöhnlicher Block \(I_\nu\) hat linke Auswertungsdimension eins. Sein konstanter Ausgabedualraum \(H_\nu\) der Dimension \(b_\nu>0\) annulliert nach dem Argument in [MM §1](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md) ein Produkt \(E_\nu\otimes Y_K\) mit \(\dim E_\nu\ge 3-1=2\). Wähle eine solche Ebene \(E_\nu\). Auf ihr erzeugt (MM) aus zwei Schnitten \(2m\le \dim D_{E_\nu}+2t\), wobei \(D_{E_\nu}\) der gemeinsame Spann der eingeschränkten Dualräume ist. Die Kopien gewöhnlicher Blöcke kosten zusammen jeweils nur einmal ihre Dimension; der gewählte Block kostet null.

**hergeleitet.** Für \(\Delta=0\) sind alle Blöcke gewöhnlich und \(t\le5\). Falls \(j=0\), liefert bereits (MM) \(2m\le2t\), unmöglich im betrachteten Bereich. Sonst gibt es einen nichtnulligen Block zum Kürzen und deshalb
\[
 2m\le j-b_\nu+2t\le j-1+2t
 \le (3m+2-t)/2-1+2t.
\]
Also \(m\le3t\le15\). Gegenüber der Schwelle 18 spart der Schnitt mindestens eine Dimension in dem ohnehin konstanten Dualraum, ohne das Restbudget zu ändern.

**hergeleitet.** Für \(\Delta=1\) und mindestens einen gewöhnlichen Block zählt der gleiche Schnitt zusätzlich höchstens zwei Kopien mit je \(b\) Dimensionen des Zweierblocks. Setze \(d=2m-j-2t\). Dann
\[
 2m\le(j-b)-b_\nu+2b+2t,\qquad b\ge d+b_\nu\ge d+1. \tag{K}
\]
Dies ist **nicht** dieselbe Ebene wie im Schnitt durch die Nullrichtung des Zweierblocks: (K) und der folgende Schnitt beschränken dieselben globalen Zahlen, ihre Quotienten müssen nicht identifiziert werden.

## 2. Der rechte Träger verbraucht Rückkehrrang

**übernommen (Quelle).** Der Bericht „Schwelle 18“, §2, ergibt durch eine Ebene **durch** die konstante Nullrichtung des Zweierblocks \(k\ge b+d\) und außerdem \(u+2k\le m+1,\ u\ge d,\ b\ge d\). Für \(t\le2\) folgt damit aus \(m+1\ge5d\) und \(j\le(3m+2-t)/2\) bereits \(m\le4+5t\le14\). Ab \(m=16\) ist also nur \(t=3,\ g=3,\epsilon_1=0\) zu behandeln. Aus dem schon gegengelesenen [Brent-Trägerschritt](https://github.com/Justus42/matmul-rank-n2m/blob/3e240914348096d69ed51f17b46ea7cc384e34d1/erkundung/format-npm/chatgpt-333-schwelle.md) gilt \(\dim J_I\ge2k\) für \(J_I=\operatorname{pr}_I J\).

**hergeleitet.** Sei \(0\ne x\) eine generische Block-Nullrichtung, also \(q_x|_I=0\). Die Rückkehrabbildung \(F_x:J\to P/J\) ist \(v\mapsto q_xv\bmod J\). Nach (SN) ist Multiplikation mit \(q_x\) auf \(J\) injektiv, sodass \(\dim\ker F_x=\dim(q_xJ\cap J)\). Dieser letzte Raum liegt in \(J\cap\ker\operatorname{pr}_I\), also
\[
 \operatorname{rk} F_x
 =2m-\dim(q_xJ\cap J)\ \ge\ \dim J_I\ \ge\ 2k.
\]
Auf der anderen Seite liegt der gemeinsame Rückkehrraum \(C_0\) in \(\ker F_x\), unabhängig davon, welche Nullrichtung gewählt wurde. Also
\[
 2k\le \operatorname{rk}F_x\le 2m-\dim C_0=h. \tag{R}
\]
Die Zusatzinformation ist nicht eine zweite Schätzung für \(\dim H_0\): Derselbe auf \(I\) sichtbare rechte Rang muss vom Rückkehrrang außerhalb des Blocks bezahlt werden.

**hergeleitet.** Gäbe es keinen gewöhnlichen Block, wäre \(b=j\), also \(k\ge b+d=2m-6\). Das widerspricht (R) und \(h=(l+3)/2\le(m+5)/2\) für \(m\ge16\). Somit darf (K) verwendet werden.

**hergeleitet.** Mit \(t=g=3\) ist \(h=j-m+3\). Aus (K), \(k\ge b+d\) und (R) folgt
\[
 j-m+3=h\ \ge\ 2k\ \ge\ 4d+2=8m-4j-22.
\]
Also \(9m\le5j+25\). Hier ist \(l\) ungerade und \(j\le\lfloor(3m-1)/2\rfloor\). Sogar ohne Abrunden folgt \(18m\le15m+45\), also ganzzahlig \(m\le15\). Parität von \(l\) oder Rundung kann den Ausschluss nicht schwächen. Somit fällt \(\Delta=1\) für \(m\ge16\).

## 3. Zusammensetzung und Grenze des Arguments

**übernommen (Quelle).** Bei \(\Delta=2\) genügt für \(m\ge16\) der Ein-Kanal-Ausschluss ab \(11\) aus dem Bericht „Schwelle 18“, §3: In Fables (DK) liegt der gewichtete Polynombildraum im jeweiligen \(m\)-dimensionalen Kanal statt im gesamten \(2m\)-dimensionalen Rückkehrraum. (KS) mit dieser Zählung behandelt die beiden verbleibenden Profile. Diese Senkung von (DK) wird hier als Eingang benutzt.

**hergeleitet.** Zusammen mit §§1–2 und den Ausschlüssen für \(g\le2\) und kürzere Zerlegungen folgt \(R_K(\langle3,3,m\rangle)\ge6m+3\) für alle Körper und \(m\ge16\).

**offen.** Bei \(m=15,\Delta=0,t=5,j=21\) kann der Schnitt mit \(b_\nu=1\) noch genau \(30=(21-1)+10\) liefern. Um diesen Zweig weiter zu drücken, genügte z. B. eine Ebene, auf der mindestens zwei Dimensionen des konstanten Dualraums zugleich verschwinden; das ist hier nicht erzwungen. Auch die Rechnung für \(\Delta=1\) hat bei \(m=15\) noch Spielraum bzw. Gleichheit. Nichts davon ist ein Brent-Gegenmodell. Für die Gegenlesung ist der neue Kern die Budgetkette (R) und ihre Kombination mit den **verschiedenen** Ebenen für \(b\ge d+1\) und \(k\ge b+d\).
