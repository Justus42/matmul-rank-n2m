Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Der letzte M3b-Fall \(M=12,\ c=z=0,\ \dim Q=11\) ist ausgeschlossen. Damit fällt \(u=4,\ \lvert I\rvert=23\) relativ zur M3b-Reduktion. | hergeleitet, Prosabeweis über jedem Körper | Unabhängig gegenlesen: Rechtskürzung auf dem **Raum linearer Abbildungen**, Injektivität der zwölf gemischten Zeilen und die konstante Nullrichtung. |
| Ungekürztes Brent verlangt vom Block allein 15 unabhängige reine Ausgaberichtungen; wegen seiner konstanten Nullrichtung kann er höchstens zehn davon tragen. | hergeleitet | Kein zusätzlicher Konduktorsatz und keine Klassifikation der beiden Kronecker-Typen nötig. |
| M3c allein senkt die Schwelle 16 nicht. | offen | Insbesondere \(u=4,\ \lvert I\rvert=22\) wird hier nicht behandelt. |

# M3c: Brent koppelt den letzten 23er-Fall

**übernommen (Quelle).** Lesestand: [Commit `d18aae5af3a053bb576ed7ae566196b1e39be3fb` von main](https://github.com/Justus42/matmul-rank-n2m/commit/d18aae5af3a053bb576ed7ae566196b1e39be3fb). Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/d18aae5af3a053bb576ed7ae566196b1e39be3fb/erkundung/moonshots/auftrag-chatgpt-m3c-kopplung.md), [M3b, §§1, 3–5](https://github.com/Justus42/matmul-rank-n2m/blob/d18aae5af3a053bb576ed7ae566196b1e39be3fb/erkundung/moonshots/chatgpt-m3b-rand-u4.md), [Brent außerhalb der Hülle, §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/d18aae5af3a053bb576ed7ae566196b1e39be3fb/erkundung/moonshots/chatgpt-333-brent-ausserhalb-huelle.md), [Opus-Gegenlesung zum Hüllenbericht](https://github.com/Justus42/matmul-rank-n2m/blob/d18aae5af3a053bb576ed7ae566196b1e39be3fb/erkundung/moonshots/opus-gegenlesung-buendel-hulle.md), [Opus M3, §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/d18aae5af3a053bb576ed7ae566196b1e39be3fb/erkundung/moonshots/opus-m3-rand-333.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean. Betrachtet wird nur \(m=15,\ r=92,\ \Delta=1,\ u=4,\ \lvert I\rvert=23\). Der Ausschluss benutzt M3bs Restprofil. Die Gegenlesung des Vorgängerberichts ersetzt keine Gegenlesung von M3b oder dieses Berichts.

## 1. Was \(B\) im gekürzten Quotienten leisten muss

**übernommen (Quelle).** Es gibt 23 Terme im Ausnahmeblock \(I\), 57 gewöhnliche Terme und zwölf gemischte Terme \(J\). Der rechte Träger der Blockterme ist \(V^*\otimes U^*\), \(\dim U^*=5\). Setze \(Y_0=(U^*)^\perp\), \(\dim Y_0=10\). Die 19 gewöhnlichen Ausgabeformen sind \(\ell_\gamma\otimes\psi_\gamma\); ihre Einschränkungen auf \(X\otimes Y_0\) spannen \(D\) mit \(\dim D=19\). Somit \(Q=(X^*\otimes Y_0^*)/D\) von Dimension elf. Für die zwölf gemischten Terme sind die gekürzten linearen Abbildungen \(Z_i:V^*\to Q\otimes V^*\) nach M3b §3 unabhängig. Ihr Spann enthält die elf reinen Abbildungen \(\mathscr P=\{p\mapsto q\otimes p:q\in Q\}\).

**hergeleitet.** Schreibe \(Z_i(p)=q_i\otimes p+\lambda_i B(p)\). Die lineare Abbildung \(K^{12}\to Q\oplus K\), \(a\mapsto(\sum_i a_i q_i,\sum_i a_i\lambda_i)\), ist ein Isomorphismus. Insbesondere erzeugt genau das Hyperplan \(\ker\lambda\) die reinen Abbildungen, mit eindeutigen konstanten Koeffizienten, und nur der Nullvektor erzeugt die Nullabbildung. \([B]\) ist modulo \(\mathscr P\) und bis auf Skalierung festgelegt, nicht \(B\) selbst. Die auswertungsweise invariante Rangaussage ist: Für generisches \(p\) erzeugen die zwölf Zeilen modulo \(Q\otimes Kp\) genau eine Dimension. Wäre \(B(p)\) dort generisch null, würden sämtliche Komponenten von \(B\) jede Gerade in \(V^*\) erhalten und wären Skalare; dann wäre \(B\) rein.

**hergeleitet.** Die Rohfaktoren verlangen zudem \(\ker L_i\subseteq\ker Z_i\). Für \(\lambda_i=0\) folgt aus \(Z_i\ne0\), dass \(L_i\) invertibel ist. Für \(\lambda_i\ne0\) muss \(B(p)=-(q_i/\lambda_i)\otimes p\) auf \(\ker L_i\) gelten. Eine weitergehende Rang- oder Bildklassifikation von \(B\) ist für den Ausschluss nicht nötig: §2 nutzt die Injektivität auf der Ebene der ganzen linearen Abbildungen, nicht auf einem einzelnen Schnitt.

## 2. Ungekürztes Brent: die Blockrichtungen können nicht von außen kommen

**hergeleitet.** Zuerst gilt für jede gewöhnliche Klasse \(\gamma\): Ihr getragener Block \(I_\gamma\) benötigt mindestens drei Terme, deren rohe rechte Faktoren \(V^*\otimes K\psi_\gamma\) im Spann enthalten (Klassen-Brent bzw. (RT), wie in der Gegenlesung zu §2). Die Blöcke sind disjunkt; nach 23 Ausnahme- und zwölf gemischten Termen sind genau \(92-23-12=57=3\cdot19\) Terme übrig. Also hat jeder dieser Blöcke genau drei Terme und **jeder einzelne rechte Faktor** liegt in \(V^*\otimes K\psi_\gamma\). Links liegen ihre Auswertungen in \(K\ell_\gamma\). Das ist der Schritt, der die gewöhnlichen Zeilen schon **vor** der rechten Kürzung zum Verschwinden bringt.

**hergeleitet.** Definiere \(D_{\mathrm{voll}}=\langle\ell_\gamma\otimes\psi_\gamma\rangle\subset X^*\otimes Y^*\), \(Q_{\mathrm{voll}}=(X^*\otimes Y^*)/D_{\mathrm{voll}}\) und schreibe \(\Pi_{\mathrm{voll}}\) für die Quotientenabbildung. Die Rechtskürzung \(Y^*\to Y_0^*\) bildet \(D_{\mathrm{voll}}\) isomorph auf \(D\) ab, weil 19 Generatoren nach der Kürzung noch Rang 19 haben. Daher gilt die exakte Folge
\[
  0\longrightarrow X^*\otimes U^*
    \xrightarrow{\ \Pi_{\mathrm{voll}}\ } Q_{\mathrm{voll}}
    \xrightarrow{\ \pi\ } Q
    \longrightarrow 0 .
\]
Insbesondere kann im linken Term der Folge keine Richtung durch eine gewöhnliche Ausgabeform ersetzt werden. \(Q_{\mathrm{voll}}\) hat Dimension \(45-19=26\), sein Kern unter \(\pi\) Dimension \(26-11=15\).

**hergeleitet.** Für einen beliebigen Term schreibe \(\widetilde Z_i(p)\) für die ungekürzte Abbildung mit Werten in \(Q_{\mathrm{voll}}\otimes V^*\): \(\widetilde Z_i(p)(v)=\Pi_{\mathrm{voll}}(L_i(p)\otimes\beta_i(v))\). Die gewöhnlichen \(\widetilde Z_i\) sind nach dem ersten Schritt null. Die Blockabbildungen liegen in \((\ker\pi)\otimes V^*\); in der Kürzung sind sie null. Für \(i\in J\) kürzt \(\widetilde Z_i\) zu \(Z_i\). Ungekürztes Brent gibt für jede **feste** Ausgabeform \(\phi\in X^*\otimes Y^*\) gleichzeitig für alle \(p\):
\[
 [\phi]_{\mathrm{voll}}\otimes p
   = \sum_{i\in I}\phi(C_i)\widetilde Z_i(p)
     +\sum_{i\in J}\phi(C_i)\widetilde Z_i(p).
\]
Hier wurde die Brent-Gleichung auf linke Eingaben \(x\otimes p\) angewandt und nur entlang \(D_{\mathrm{voll}}\) quotentiert. Insbesondere sind die Koeffizienten **konstant in \(p\)**.

**hergeleitet.** Nimm \(\phi\in X^*\otimes U^*\). Nach Rechtskürzung bleibt die Gleichung \(0=\sum_{i\in J}\phi(C_i) Z_i\) im Raum linearer Abbildungen übrig. Aus der Unabhängigkeit der zwölf \(Z_i\) folgt \(\phi(C_i)=0\) für jeden gemischten Term. Somit muss die **ganze** reine Abbildung \([\phi]_{\mathrm{voll}}\otimes p\) von den Blocktermen allein erzeugt werden. Der Schluss wäre falsch, wenn man bei festem \(p\) argumentierte und die Koeffizienten mit \(p\) wechseln ließe. Gleichwertig: Der ungekürzte Spann der zwölf gemischten Abbildungen schneidet den Kern der Rechtskürzung trivial. Auch eine Kombination unter Beteiligung von \(B\) kann also keine verlorene Blockrichtung ersetzen.

**übernommen (Quelle).** Opus M3 §2 liefert die konstante linke Nullgerade \(N\subset X\) des Ausnahmeblocks. Kurz: Der generische linke Blockspann hat Dimension zwei; über Block-Brent enthält er den linken Träger von \(H_0\). Dieser Träger ist ganz \(N^\perp\), denn \(H_0\subset N^\perp\otimes U^*\) hat Dimension sieben, während ein eindimensionaler linker Träger nur fünf Dimensionen zuließe. Also liegt \(L_i(p)\) für jedes \(i\in I\) bei generischem \(p\) in \(N^\perp\) und wegen Linearität für alle \(p\). Die beweglichen Stützstellen bewegen sich innerhalb dieses Zweierraums.

**hergeleitet.** Wähle \(0\ne n\in N,\ x^*\in X^*\) mit \(x^*(n)=1\) und \(0\ne\psi\in U^*\); setze \(\phi=x^*\otimes\psi\). In der ungekürzten Gleichung aus §2 liegen nun **beide Seiten** im injektiv eingebetteten \(X^*\otimes U^*\otimes V^*\), weil nur Blockterme übrig sind. Hebe den Quotienten dort auf und werte links bei \(n\) aus. Rechts verschwinden alle Blockterme; links bleibt \(\psi\otimes p\ne0\) für \(p\ne0\). Der Widerspruch schließt den Fall. Anders gezählt: Der Block kann im linken Term der exakten Folge nur \(N^\perp\otimes U^*\) mit Dimension \(2\cdot5=10\) bedienen; Brent fordert \(3\cdot5=15\). Beide Kronecker-Typen fallen durch dasselbe Argument.

## 3. Reichweite und Abbruch

**hergeleitet.** Zusammen mit M3b ist bei \(u=4,\ \lvert I\rvert=23\) kein Restprofil übrig. Die geometrische Bewegung des Konduktors braucht nicht gesondert berechnet zu werden: Selbst ein beliebig beweglicher Konduktor kann die fehlenden fünf Richtungen außerhalb seines konstanten linken Trägers nicht liefern. Die Kopplung entsteht durch den nullen Kern der Rechtskürzung **auf den gemischten Abbildungen**.

**offen.** Bei \(\lvert I\rvert=22\) ist ein weiterer Außenterm vorhanden. Damit ist nicht mehr garantiert, dass jede gewöhnliche Klasse genau drei Terme hat oder dass der verkürzte Außenspann einen trivialen Kern besitzt. Die entsprechende Analyse gehört nicht zu diesem Auftrag. Keine neue Gesamtuntergrenze bei \(m=15\).

