Außerhalb der Stufen, ungeprüft, kein Status.

# astra-vh-14-8 · Die Kerngerade und der Siebenerraum

| Bereich | Ergebnis | Belegart |
|---|---|---|
| H1, nur die Normalform und Brent | Die drei Preis-1-Bahnen beschreiben nach Zulassen der inneren Farbwechsel nur zwei Modelle. Bei 15 der 29 Preis-2-Bahnen hat der Spann der reinen Richtungen Dimension 22. | [H/N] §§1–2 |
| H1, $a_Ω=4$, $u=1,2$ mit der Punktzerlegung | Bei Preis 2 ist $u=2$ unmöglich. Bei $u=1$ braucht Preis 2 mindestens einen nichtreinen geraden Dreier. Dasselbe gilt für Preis 1 bei $u=2$. Die gemeinsame Auswahl lässt nur sechs Instanzen bei Preis 1 und $u=2$. | [H/N/Ü] §§2–3 |
| Zweite Ausgaberelation | Der Test auf Teilmengen abgeschlossener Kandidatensätze schließt alle sechs Restinstanzen aus. | [H/N] §4 |
| H1 und H3 bei $a_Ω=3,4$ | Unter den zusätzlichen Eingängen der älteren 14.8-Reihe ausgeschlossen. Bei $a_Ω=3$ ist schon $j=1$ erzwungen. Bei $a_Ω=4$ genügt für H3 der Fall $j=2$. | [H/Ü] §§4–5 |
| Nur mit den im Auftrag benannten Eingängen | Strukturbedingungen unten. Kein eigenständiger Gesamtausschluss aus diesen Eingängen allein. | [H/N] §§1–4 |

[Auftrag](auftrag-astra-vh-14-8.md), Lesestand `d6feea3`. [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Die zusätzlichen Quellen in §5 behandeln die Hilfstupel direkt. Ich verwende weder $R_2(14)$ noch einen Rückschluss aus einem Gesamtrang. H2 bleibt außerhalb des Auftrags. Die Nummern der alten Tafeln bezeichnen binäre Gleichungen, keine Verfahren.

## 1. Vom Quotienten zur vollen Breite

[Ü] Notation aus [Astra §§1–2](astra-verdrehung.md), [OV §§0–2](claude/opus-vh-ersparnis-eins.md) und [Dot §§1–5,7](../char2-allgemein/chatgpt-f2-verdrehungspreis.md) mit [Gegenlesung](../char2-allgemein/antigravity-gegenlesung-verdrehungspreis.md). Wir arbeiten über $A=\mathbf F_2^3$, $X=\mathbf F_2^{14}$. Links stehen $p,q$, rechts $x,y$ in der Reihenfolge $\rho=x+s y$. Die Pfade haben Werte $p\otimes x,q\otimes y,(p+q)\otimes(x+y)$. Ihr Spann hat Dimension 27, sein Y-Teil Dimension $27-u$. Die Produkte sind unabhängig. $L$ ist der Spann der Ω-Ausgaben, $\dim L=15+a_Ω$. In H1 sind die vier konstanten Karten $F_i$ und $G+s w\xi$ mit $w=e_1$ gegeben. Die Hülle $T$ hat Dimension sechs.

[Ü] Die Abgrenzung von H1 und insbesondere die Vollständigkeit des Grad-eins-Rests gegenüber anderen Typen folgt hier der **nicht gegengelesenen** [Opus-Arbeit §§3,5](../char2-allgemein/opus-vh-14-8.md). Für den normierten Schnitt verwende ich Dots Koordinaten. [H] In $A^6$ stehen die Spalten $F_0,\ldots,F_3,G,w\xi$. In der letzten Spalte verschwinden die beiden unteren Einträge. Von den zwei weiteren Relationen hat die erste den Term $G_1$, die zweite $\xi$. Die konstanten Spalten tragen je ein Sechsbitwort, unten drei Bits für die erste, oben drei für die zweite Relation. Nullspalten ergänzen auf vier. Die Einbettung ist wegen $k_H=14$ injektiv. Ein fehlendes Bit 3 in sämtlichen Wörtern ließe die zweite Relation $\xi$ durch konstante Karten mit Koeffizienten senkrecht zu $w$ ausdrücken. Für den verwendeten Schnitt übernehme ich die Auswahlbedingung aus Dot §5.

[H] Setze
$$
B_p^*=\{x: Fx\in\langle p\rangle\ \text{für alle }F\in T\},\qquad
B^*=\sum_{p\ne0} p\otimes B_p^*,\quad b=\dim B^*.
$$
Eine nützliche Bedingung ohne direkte Punktzerlegung ist
$$
 b\ \ge\ 27-a_Ω-\epsilon,\qquad
 \epsilon=\sum_p\dim W_p-(27-u),
$$
wobei $W_p$ die Pfade der Y-Produkte am Punkt $p$ spannt. Denn der Pfadkern ihrer Produkte besteht aus Vektoren $\tau(p\otimes x)$ in Dots Schreibweise. Über generischem $s$ ist $x$ eine Kombination der rechten Werte $\rho$ an diesem Punkt (kontrahiere die rechte innere Achse mit $(1,s)$ und lies den zweiten linken Block). Daher $H(s)x\parallel p$ für jeden Transporter, also koeffizientenweise $x\in B_p^*$. Die Kerne aller Punkte sind im Produktraum direkt wegen der Unabhängigkeit. Ihre Dimensionen summieren sich zu $|Y|-\sum_p\dim W_p$, und $|Y|=54-a_Ω-u$ nach der Pfadbilanz. Somit erzwingen die 15 Bahnen mit $b=22$ bei $a_Ω=4$ schon $\epsilon\ge1$.

[N] `scan.py` benutzt die Bahnerzeugung aus Opus' `grad1.py`, baut die vier Gleichungen im 18-Bit-Format selbst und rechnet über alle vier konstanten Karten. Für alle linken Paare werden die linearen Gleichungen $\ell\times F_i\rho=0$, $\ell\times(G+s w\xi)\rho=0$ koeffizientenweise gelöst. Nach Quotientieren um alle reinen Y-Produkte und Hinzufügen aller übrigen Y-Kosets misst der Rang der 42 Zielrichtungen den Outputbedarf. Der Eingangstest fordert, dass die Ω-Reste diese Ziele spannen. Das gibt nach dem Eingangstest

| Zielrang modulo Y | $b$ | Bahnen |
|---:|---:|---:|
| 18 | 24 | 3 |
| 19 | 22 | 15 |
| 19 | 23 | 14 |
| 21 | 21 | 4 |

Der Outputpreis ist hier Zielrang minus 17. Alle 17 Kreuzrichtungen verschwinden auf dem Kern der Zielprojektion. Kontrahiert man in einer Y-Darstellung von $\tau(y)$ rechts innen mit $(1,s)$, liefert der zweite linke Block $y$ als Summe von Vielfachen von $p\otimes\rho$. Jeder generische Transporter schickt diese rechten Werte in die Richtung von $p$. Der Schluss gilt koeffizientenweise auf der Hülle. Alternativ genügt für die Ausschlüsse der absolute Zielrang.

## 2. Die innere Farbe und der Rang der Zusatzblöcke

[H/N] Die Transformation $G\mapsto G+w\xi$ ist der Farbwechsel $s\mapsto s+1$. Addiert man die zweite Relation zur ersten, so wird aus der Spalte 40 die Spalte $40\mathbin{\mathrm{xor}}5=45$. Die Addition einer konstanten Karte zu G ändert deren Spalte um 1, also wird daraus 44. Die Spalte 2 bleibt unverändert. Damit sind die ersten beiden Gegenmodelle in Opus §5.1 durch einen erlaubten Wechsel verbunden. Die dritte Bahn ist davon verschieden. Die Summe der sieben Dimensionen von $B_p^*$ ist bei ihr 25, bei den beiden anderen 26. Ein Farbwechsel lässt die Hülle unverändert.

`bridge.py` berechnet die Rückrichtung auf den älteren Tafeln. In der alten Nummerierung sind die Karten 0 bis 3 konstant, die bewegten Karten heißen 4 und 5. Für beide einschlägigen Tafeln ist Karte 4 die Rang-eins-Karte. Angegeben sind die Zeilen der äußeren Transformation als Bitmasken.

| Tafel | G | Zeilen | Spalten vor Reduktion | H1 |
|---|---|---|---|---|
| 81,1024,65536,8224 | 5 | 1,4,2 | 40,2,0,0 | 2,40 |
| dieselbe | 4 + 5 | 1,4,2 | 45,2,0,0 | 2,44 |
| 81,1024,65536,16544 | 5 | 1,2,4 | 24,2,4,0 | 2,4,24 |

[Ü] Im Folgenden $a_Ω=4$, $u=1,2$. Aus [DV §§0–1](../char2-allgemein/chatgpt-14-8-d-vier.md) benutze ich die direkte Punktzerlegung ($\epsilon=0$), die 23 unabhängigen reinen Richtungen, $4-u$ Zusatzblöcke (Einzel oder gerader Dreier) sowie den Rang 27 der Pfadauswertung an $\omega\in\mathbf F_4\setminus\mathbf F_2$. Diese Voraussetzungen sind zusätzlich zu den im Auftrag genannten Texten ausgewiesen. Insbesondere fällt $b=22$.

[H] Projiziere **jede der vier** Produktkomponenten modulo $B^*$. Das ist genau der Quotient nach den reinen Y-Produkten, weil für jedes $p\ne0$ und jedes $x\in B_p^*$ alle vier inneren Elementarprodukte erlaubt sind. Die Auswertung an $\omega$ hat nach der Projektion Rang $27-b$. In der Tat liegt $B^*$ nach Erweiterung im Annullator der Kreuzprodukte der fünf spezialisierten Transporter. Diese spannen alle 15 Syzygien nach [Büschel §2.1](../char2-allgemein/chatgpt-14-8-bueschel.md), also liegt $B^*$ im ausgewerteten Pfadraum.

Sei $r$ der ausgewertete Rang der Y-Reste. Dann
$$
 27-b-u\le r\le4-u.
$$
Links können die Ω-Pfade höchstens $u$ ergänzen. Rechts gibt jeder Zusatzblock höchstens eine Richtung. Beim Dreier sind die drei rechten Paare modulo reinen Verschiebungen gleich und die linken inneren Formen skalieren nur. Beim Einzel gilt die Aussage unmittelbar. Für $b=23$ müssen daher alle Zusatzblöcke nichtrein und ihre ausgewerteten Bilder unabhängig sein. Bei $b=24$ darf genau eine Dimension fehlen oder der volle Rang auftreten. Für einen Pfad $(a,b',c)$ ist die Auswertung $(a+b')+\omega(a+c)$. Das Programm zählt den binären Rang der Werte und ihrer $\omega$-Vielfachen und halbiert ihn.

## 3. Gemeinsame Ω-Auswahl

[Ü] Die vollständigen Produktgleichungen, die Normalendecodierung, der Frobeniusvektor und die Fehlerkoordinaten folgen [UZ §§1–3](../char2-allgemein/chatgpt-14-8-u-zwei.md), [Codex §§3–4](../char2-allgemein/codex-14-8-schluss.md) und [D2 §§3–4](../char2-allgemein/opus-14-8-d2.md). Die folgende Rechnung setzt direkt an den H1-Spalten an. Sie benutzt weder das alte Register der 47 Tafeln noch dessen Vorauswahl für $u=1$.

[H] Für jede Wahl der sichtbaren Zusatzblöcke werden ihre Produkte mit in den Quotienten genommen. Reine Verschiebungen sind bereits darin null. Wiederholungen und ganz reine Blöcke können als freie Plätze mitgezählt werden. Ein nichtreiner Dreier liefert zwei Produktreste zum selben Punkt. Die Klasse jedes Ω-Produkts wird in Zielkoordinaten $s_t$ und einen Komplementrest zerlegt. Der Komplementrest, die Abweichung der Normalenwerte von der Zielsektion, die Frobeniuskoeffizienten und der Fehler modulo den gewählten Y-Fehlern bilden zusammen einen Schlüssel. Jede seiner Spalten verschwindet auf den von Brent gelieferten Ω-Koeffizientenkombinationen. Daher liegen sie gemeinsam im Kern $U_r$ der Ω-Ausgabematrix, $\dim U_r=u$. Für Schlüsselrang $k$ und Zielrang $r_τ$ muss der Rang der Zeilen $(s_t,z_t)$ gleich $r_τ+k$ sein. Hier ist $z_t$ die Koordinate des Schlüssels in seiner Basis. Gleiche Schlüssel geben Pfade, deren Differenz im gewählten Y-Raum liegt, da die Zielrichtungen Pfad null haben. Für den Rangtest aus §2 genügt deshalb ein Vertreter pro Schlüssel.

[H] Am Punkt $p$ projiziert man die ursprünglichen Pfade modulo die reinen Pfade und gewählten Zusatzpfade **der anderen Punkte**. Die unbekannten Y-Pfade am Punkt selbst haben Dimension $h_p$. Auf $U_r^\perp$ müssen die Ω-Pfade in diesen Raum fallen. Hängt man eine ganze Basis von $U_r$ an die projizierten Pfade, ist ihr Rang folglich höchstens $h_p+u$. Es gelten
$$
 \sum h_p=27-u,\qquad h_p\le\dim B_p^*+b_p+f_p,\qquad
 \sum f_p\le 4-u-\sum b_p.
$$
Dabei zählt $b_p$ die gewählten Zusatzblöcke und $f_p$ die freien Plätze an $p$. Die reinen Blockrichtungen an $p$ sind unabhängig. Ein Dreier bringt gegenüber seiner reinen Richtung genau eine weitere Pfaddimension. Das erklärt den einfachen Beitrag zu $b_p$. Der Test darf zunächst nur die sichtbaren Schlüssel anhängen. Er muss dieselbe Menge von Ω-Kandidaten für alle sieben Punkte benutzen.

[N] `scan.txt` nennt pro Spaltenliste $b,u$, die Zahl der Instanzen und davon die Zahl ohne sichtbaren Dreier. Die 14 Bahnen mit $b=23$ lassen für $u=2$ keine Instanz zu, für $u=1$ nur solche mit Dreier. Bei $b=24,u=2$ braucht es ebenfalls einen Dreier. Die Suche mit den sichtbaren Schlüsseln ergibt

| $u$ | Instanzen | lokal ausgeschieden | an Punktpaaren | erst an allen Punkten | Rest |
|---|---:|---:|---:|---:|---:|
| 1 | 595 | 507 | 75 | 13 | 0 |
| 2 | 27 | 8 | 12 | 1 | 6 |

Für die sechs ist $r_τ=18$, $k=1$. Es fehlt dieselbe Dimension wie beim Schritt von $B^*$ zum wirklichen reinen Raum der Dimension 23. Ein Zeuge der gelockerten Auswahl liefert noch keine Brent-Zerlegung.

## 4. Die letzte Spalte erst in der abgeschlossenen Menge suchen

[H] Schreibe $v_t=(s_t,z_t)$, $R_p(t)$ für die lokale Zeile einschließlich $z_t$. Die fehlende Spalte $\mu$ muss auf den tatsächlichen Stellen $S$ erfüllen
$$
 \operatorname{rk}[v,\mu]=20,\qquad
 \operatorname{rk}[R_p,\mu]\le h_p+2.
$$
Das folgt aus §3 mit der Basis $(z,\mu)$, siehe auch [Kopplung §1](../char2-allgemein/opus-14-8-kopplung.md). Der neue Test schiebt die Wahl der Spalte bis zum vollen sichtbaren Rang auf. Er arbeitet auf den ursprünglichen Kandidaten.

1. Sei $C$ der Abschluss von $S$ unter den sieben lokalen Zeilenspannen. Er enthält alle Kandidaten, die an jedem Punkt in dessen Spann liegen. Seine lokalen Dimensionen $d_p$ sind dieselben wie auf $S$. An jedem Punkt kostet eine nichtlokale Spalte eine zusätzliche Dimension. Für eine lokale Spalte gibt es auf $S$ eine Linearform auf den dortigen Zeilen, die sich auf den ganzen lokalen Raum fortsetzen lässt.
2. Verzweige für jeden Punkt in die Zahlung einer Dimension oder alle $2^{d_p}$ linearen Spalten auf $C$. Bei Zahlung werden nur die Schranken aus §3 aktualisiert. Bei der ersten lokalen Wahl speichere die Spalte. Bei jeder weiteren behalte nur Kandidaten, auf denen die Spalten übereinstimmen. Verlange nach jeder lokalen Wahl Rang 20 mit der gespeicherten Spalte auf dem verbliebenen Satz. Eine wirkliche Auswahl bleibt in mindestens einem Zweig enthalten. Gibt es gar keine lokale Wahl, wird der Zweig zugelassen. Bei mindestens einer lokalen Wahl sind identische Kandidaten auch in der fehlenden Koordinate identisch.
3. Das Scheitern für $C$ schließt größere Abschlüsse nicht aus. Daher verzweigt `tight.inc` dann über **alle** noch zulässigen neuen Kandidaten, auch wenn sie den sichtbaren Rang nicht mehr erhöhen. Die Ausschlüsse früherer Geschwister sind zulässig, weil jede größere Lösung einen ersten neuen Kandidaten hat. Bis Rang 19 gilt die unveränderte Verzweigung aus D2 über einen Annullator des bisherigen Ausgabespanns.
4. Eine frühere Schranke in `prune.inc` benutzt die Obermenge aus aktuellem Abschluss und allen einzeln noch bezahlbaren, nicht verbotenen Kandidaten. Hat $[v,R_p]$ darauf Rang höchstens 19, kann keine lokale Spalte auf einer Teilmenge Rang 20 erzeugen. An diesem Punkt ist eine Zusatzdimension über dem Maximum aus aktuellem Rang und lokaler Untergrenze erforderlich. Die Schranke benutzt die Obermenge nur für diese Folgerung.

[N] Ohne gemeinsame Spalte bleiben die Nummern 22, 24, 45, 48, 202 und 212 der neuen Liste. Alle sechs scheitern mit dem neuen Test (siehe `full.txt`). Die zweite Suche braucht insgesamt 11 116 511 Knoten, einschließlich der lokalen und paarweisen Tests. Die beiden letzten sind Dreierpaare an den Punkten 2 und 5 bzw. 5 und 6 der Form $(2,4,24)$. `result.txt` zeigt den kurzen Vergleichslauf mit einer Suchgrenze pro Suche. `UNDECIDED` hat keine Ausschlusswirkung. [Ü] Unabhängig davon deckt die Tafel 81,1024,65536,16544 aus §2 beide Fälle ab. Für diese Tafel bleiben in D2 von 19 Instanzen zwei, die in [Kopplung §§3–4](../char2-allgemein/opus-14-8-kopplung.md) als 177 und 187 mit gemeinsamer Spalte ausgeschieden sind. Dafür ist keine Gleichsetzung von laufenden Nummern verschiedener Programme erforderlich.

[N] Warum ein Rangtest pro Punkt nicht genügt, zeigt die [Gegenprobe](../../versuche/V-VH148-astra-vh-14-8.md). Auf einem Abschluss von 101 Kandidaten erhöht jeder Punkt einzeln den sichtbaren Rang. Keine gemeinsame Wahl trägt.

## 5. H3 und die Reichweite der älteren Kette

[H] Die Übersetzung ist $H(v)=M_s$, $H_0=M_0$, $V_H=T$, $h=5+j$, $c=n_0$, $D=d_Ω+q_Ω=a_Ω$. Insbesondere ist $V_H$ nach [DV, Notation](../char2-allgemein/chatgpt-14-8-d-vier.md) der kleinste binäre Koeffizientenspann. Es ist wichtig, ihn vom größeren Sättigungsraum zu trennen. Dots $j(\mathcal L)$ zählt lineare Syzygien und ist eine andere Zahl.

[H] Eine kurze Verbindung geht über $W_G(z)_t=\ell_t(z)\times G\rho_t(z)$. Der Rang der Auswertung $G\mapsto W_G(v)$ auf $T_K$ ist genau $j$, weil der Kern genau $M_s$ ist. Aus $W(T)\subset P_1(z)K_1$ ([Ü] DV §1.1) folgt daher
$$
 j\le\dim_K\operatorname{ev}_v K_1\le\dim_{\mathbf F_2}K_1.
$$
Auch wenn $K_1=P_1 k$ für einen festen Vektor $k$ zweidimensional ist, ist seine Auswertung höchstens eindimensional. Bei $D=3$ liefern [DE §1](../char2-allgemein/chatgpt-14-8-d-eins.md) und [UZ §1](../char2-allgemein/chatgpt-14-8-u-zwei.md) gerade eine Gerade oder diesen Sonderfall. Somit fällt H3 hier ohne Aufzählung der H1-Modelle. Bei $D=4,u\le2$ folgt $j\le2$ direkt aus [A₂ §3, K2-Web](../char2-allgemein/chatgpt-a2-webs-f2.md). Für $u=3,4$ verwende ich [Ü] die Sättigungsschranke $h\le7$ aus DV §§2–3.

[Ü] Für die bedingte Entscheidung verwende ich folgende zusätzlichen Einzelresultate mit ihren jeweiligen Rahmenannahmen, insbesondere dem Rang drei der Relation und dem quadratischen und kubischen Formalkern aus [Büschel §§2–3](../char2-allgemein/chatgpt-14-8-bueschel.md). Die Aufteilung ist vollständig, weil $0\le d_Ω,q_Ω\le2$, $1\le u\le D$ (nichtverschwindende Frobeniusrelation und Pfadbilanz).

| $(d_Ω,q_Ω,u)$ | Verwendeter Schritt |
|---|---|
| $(1,2,1\ldots3)$ | [DE §§2–7](../char2-allgemein/chatgpt-14-8-d-eins.md), einschließlich der punktübergreifenden Relation. Hier wird keine direkte Y-Summe vorausgesetzt. |
| $(2,1,1)$ | [Rest §§1–4](../char2-allgemein/chatgpt-14-8-rest.md) für 24 Paare und [Blöcke §§3–8](../char2-allgemein/chatgpt-14-8-bloecke.md) für 23 und 22. |
| $(2,1,2)$ und $(2,1,3)$ | [UZ §§4–6](../char2-allgemein/chatgpt-14-8-u-zwei.md), einschließlich der quadratischen Bewegung. |
| $(2,2,4)$ und $(2,2,3)$ | [DV §§4–7](../char2-allgemein/chatgpt-14-8-d-vier.md) und [DV-Rest §§2–7](../char2-allgemein/chatgpt-14-8-d-vier-rest.md). |
| $(2,2,1)$ und $(2,2,2)$, H1 | §§1–4 dieses Berichts. |
| Dieselben Tupel, H3 | $h=7$. Bei Sättigungsdimension acht greift [Sat8](../char2-allgemein/opus-14-8-sat8.md). Bei Dimension sieben fallen die drei unabhängigen Außenpunkte und der Fall $c=4$ nach [Siebener](../char2-allgemein/opus-14-8-siebener.md). Für die zwei Richtungen am selben oder an verschiedenen Punkten greift [D2](../char2-allgemein/opus-14-8-d2.md) mit gemeinsamer Ω-Auswahl. |

Die Gegenlesungen [Teil](../char2-allgemein/opus-gegenlesung-14-8-teil.md), [Zwei](../char2-allgemein/opus-gegenlesung-14-8-zwei.md) und [Kette](../char2-allgemein/antigravity-gegenlesung-14-8.md) decken unterschiedliche Abschnitte ab. Insbesondere bleiben die Sättigungsregister und die übernommenen Vorfilter Voraussetzungen. Die neue H1-Rechnung lässt den in der letzten Gegenlesung genannten fehlerhaften Syzygientest aus `binary.py` ganz weg. Der konditionale H3-Schluss braucht Opus' nicht gegengelesene Schranke $2a_Ω-2$ nicht.

### Kontrolle der Schnittklassen in H3

[N] `masks.py` liest aus DV nur die 1784 Zeilen von `register/f4-high.txt`. Die Vollständigkeit des Registers ist [Ü]. Dimensionen und Außenränge berechnet das Programm neu durch Einschränkung der Skalare auf $\mathbf F_2$. In der Darstellung $a+b\omega$ ist Multiplikation mit $\omega$ die Abbildung $(a,b)\mapsto(b,a+b)$. Für jede Labelgleichung $r x=0$ genügen die $\omega$-Koeffizienten von $r x$ und $\omega r x$. Die Lösungen am Punkt $p$ liefern mit $p$ tensoriert den Raum $X_p$ in der 14-dimensionalen Hyperebene aus DV §2.1. Die Gleichungen der Sättigung sind $f\otimes x$ für $f\perp p$, $x\in X_p$. Ihr Rang wird von 42 abgezogen. Die Zeilen liegen bereits im Dual des Abbildungsraums, da $x$ in der Hyperebene liegt.

[H] Setze $d_p=14-\dim\sum_{q\ne p}X_q$. Dies ist genau die Dimension der möglichen rechten Formen von Rang-eins-Karten mit Außenrichtung $p$ in der Sättigung. Eine andere projektive Außenrichtung braucht eine gemeinsame Rechtsform, die sämtliche $X_q$ annulliert. Der letzte Fall der Tafel hat eine solche Gerade, die ersten drei haben keine. Alle reinen Spannen $\sum p\otimes X_p$ haben Dimension 23.

| Sättigungsdimension | Positive $d_p$ | Rang der betreffenden Außenpunkte | Masken |
|---|---|---:|---:|
| 7 | 2 | 1 | 8 |
| 7 | 1,1 | 2 | 136 |
| 7 | 1,1,1 | 3 | 1312 |
| 8 | siebenmal 1 | 3 | 328 |

Damit ist der Anschluss an die vier Fallgruppen aus §5 auf dem Register nachgerechnet. Die eigentlichen H3-Auswahlsuchen sind übernommen.

## 6. Reproduktion

[N] Im [Programmordner](astra-vh-14-8/) mit Python 3.10 oder neuer und einem C++17-Compiler `PYTHONSAFEPATH=1 sh run.sh` aufrufen. Das Skript arbeitet im temporären Verzeichnis und vergleicht mit `scan.txt`, `summary.txt` sowie mit `result.txt` (100 000 Knoten je gemeinsamer Suche), `control.txt`, `full.txt` (ohne Knotengrenze) und `masks.txt`. Die Suche benutzt den vorhandenen Instanzcode und die Suche aus `opus-14-8-d2`. `build.sh` fügt die beiden neuen Tests nur in die temporäre Kopie ein. Der Basislauf ohne Kopplung ist die erste Gegenprobe. Die zweite verfälscht bewusst die letzte Nullbedingung der Rang-eins-Karte, deren Rang dann auf zwei steigt. Hinzu kommt der Test der Interpolation mit der über $\mathbf F_4$ verschwindenden Quadrik. Keine Fremdmodelle.
