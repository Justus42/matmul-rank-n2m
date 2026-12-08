Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Mischrelations-Ranglemma für ρ ≤ 2

**hergeleitet (Prosa)** — Urteil: Im übernommenen Rahmen schließt Teilfrage 1 für r=7: Eine reguläre defekte Einheitsrelation erzwingt zwei Zielpunktbüschel, und die Einheitsrelationen der übrigen äußeren Geraden zwingen zu viele Ω-Geraden in zwei oder drei Büschel. Auch Teilfrage 2 schließt: An einer gemeinsamen Defektwurzel α haben die nicht bei α markierenden Geraden Restvektoren, von denen je höchstens fünf unabhängig sind, während die Relationen der bei α markierenden Geraden einen eigenen Büschelfilter erfüllen; der verbleibende Extremfall wird durch die Kosten der Ausnahmegeraden ausgeschlossen. Damit sind dim R=3 und ρ≤2 konditional unverträglich, ohne Spektralprofile zu untersuchen; die neuen Schlüsse brauchen unabhängige Gegenlesung.

## 0. Lesestand, Rahmen und übernommene Korrekturen

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`fb79d8b621d85e89ada894501a3898a2167e40e3`](https://github.com/Justus42/matmul-rank-n2m/commit/fb79d8b621d85e89ada894501a3898a2167e40e3). Lesebasis (relativ zu `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-mischrelation.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, Repo-Wurzel |
| FP | `claude/chatgpt-a9-f12-pol.md` | ganz, Blob `ab06708c668239a7832f483021d49fb4e795d01f` |
| OP | `claude/opus-gegenlesung-a9-f12-pol.md` | Übersicht, §§1–5, Blob `a0c06a19cb084990a279bca8858d68b1c0b21baf` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§3–6, Blob `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` |

**hergeleitet (Prosa)** — Beim Abruf von OP wurden auch §0 sowie der Anfang des Anhangs (Zeilen bis 125) angezeigt; der Anhang und die dortige Rechnung werden nicht als Eingang benutzt. Die optionalen Dateien waren nicht nötig. Keine gesperrte Datei geöffnet, keine Repository-Änderung; spezielle Lieferform (Justus legt die Datei ab) statt Commit/PR. Automatisch eingeblendete frühere Gesprächsinhalte waren vorhanden, aber kein zusätzlicher mathematischer Eingang. Kein Rechenblock, keine Feldsuche, kein Lean, kein Fremdmodell, kein Subagent. Ausschließlich symbolische Herleitungen in Prosa; die übernommene SC/FE-Präsentation wird nicht erneut aus Brent hergeleitet.

**übernommen (Quelle)** — FP §0: Charakteristik 2, $V=\bigoplus_P X_P$, $X_P=P^2\otimes G_P$, $P_0=1$, $G_P\subseteq(P^{[2]})^\perp$, $1\le d_P=\dim X_P\le2$, $\dim V=17$. Dabei ist $P^2=P\otimes P$, dagegen $P^{[2]}$ das koordinatenweise Quadrat. $T,N$ sind blocktreu, $M(x)=x^2I+xT+N$, $D=\ker B=Fk\ne0$, $B=(\pi_0,\pi_0T,\pi_0N)$, $K=\operatorname{supp}k$. $K_2(x)=M(x)k$, $\rho=\dim\langle k,Tk,Nk\rangle\le2$. Für die zehn Ω-Geraden gilt der Rohpfad

\[
 h_L(x)=\lambda_L(xa_L+b_L)^2\otimes\nu_L=M(x)z_L,
 \quad \nu_L=n_L^{[2]},\quad q_L=\lambda_L a_L\otimes\nu_L,
 \quad p_L=\lambda_L b_L\otimes\nu_L.
\]

$a_{L,0}=1$, $[a_L]$ ist kein Y-Punkt (FE); $\lambda_L\ne0$, die Rahmenvektoren sind unabhängig. Die Normalen sind kubisch unisolvent. $R=\ker(F^{\Omega}\to U',\ e_L\mapsto(q_L,p_L))$ hat Dimension drei. $\Lambda$ sind die nichtdefekten regulären Geraden, $r=|\Lambda|$, $t$ die Zahl aller defekten Geraden.

**übernommen (Quelle)** — OP §§1–5 werden als Eingang übernommen: In FP7 ist der Widerspruch direkt durch Auswerten von FP2 zu erhalten; die Nebenzielknoten in FP6 liegen auf keiner Geraden aus S als Zielpunkt. FP9 benutzt zuerst den Übergang zu einer minimalen Teilrelation; die Schranke ρ≤2 wird dort nur über $\dim\mathcal C\le2$ gebraucht. Wir verwenden daher FP9 mit den genannten Ergänzungen, insbesondere $r\le7$, die Unabhängigkeit der Λ-Paare und die Injektivität von $R\to F^{\Omega\setminus\Lambda}$. Bei $r=7$ ist diese Projektion ein Isomorphismus. FP18 wird unten direkt aus den Liftidentitäten benutzt; F12-pol und die Paarrelation sind in beiden Richtungen äquivalent, nicht zwei unabhängige Rangbedingungen. Für die Rückrichtung ist $M(x)$ über $F(x)$ injektiv (monische Determinante); eine Spezialisierung an einem Eigenwert genügte dafür nicht.

**übernommen (Quelle)** — DQ §§3–6, FP13: Bei ρ≤2 gibt es mindestens eine reguläre defekte Gerade und eine gemeinsame Nullstelle $\alpha\in F$ von $K_2$. Bei ρ=1 gibt es zwei verschiedene gemeinsame Nullstellen, bei ρ=2 genau eine im verbliebenen Zweig. Jede reguläre defekte Gerade markiert sämtliche gemeinsamen Nullstellen. Der projektive Parameter $(1:0)$ kann keine gemeinsame Nullstelle von (C14) sein, weil $k\ne0$; ein geometrischer Fernpunkt auf einer Rohgeraden ist davon zu unterscheiden. Die tatsächlichen Markierungsparameter sind endlich und affin. K meidet alle defekten Geraden, $|K|\ge3$ und bei ρ=2 ist K nichtkollinear und $|K|\ge5$ (DQ §4.2).

## 1. Drei lokale Werkzeuge für beide Teilfragen

### 1.1 Gemeinsame Spezialisierung ohne Verlust der linearen Faktoren

**hergeleitet (Prosa)** — Fixiere α wie oben. Für jede Gerade ist $h_L(\alpha)\in X_L$ (die Summe der Blöcke auf L): Für nichtdefekte folgt dies aus C13, für defekte aus C21 und $K_2(\alpha)=0$. Ein Parameter heißt hier *markierend*, wenn der entsprechende Punkt ein tatsächlicher markierter Y-Punkt ist. Ist α auf L markierend, so ist $h_L(\alpha)=\lambda_L(\alpha+b_{L,0})^2P^2\otimes\nu_L$ genau im Zielblock P, sonst nicht notwendigerweise lokalisiert.

**hergeleitet (Prosa)** — Schreibe $F_{L,P}(x)$ für den linearen Faktor FP10/FP11 und $z_{L,P}=\operatorname{pr}_P z_L$. Auf L ist

\[
 F_{L,P}(x)=(x+\tau_{L,P})/(\tau_{L,P}+b_{L,0}).
\]

Außerhalb L ist die Indexwahl aus FP10 festzuhalten. Die expliziten Lifts liefern für $c\in R$ direkt $\sum_L c_L(z_L+(x+b_{L,0})v_L^0)=d(x)k$, $\deg d\le1$, wie OP §5 (FP18). Blockweise ist das $\sum_L c_LF_{L,P}(x)z_{L,P}=d(x)k_P$. **Charakteristik 2:** Das Plus in den Lifts und den linearen Faktoren ist die Char-2-Konvention. Wende jetzt den **festen** Operator $M_P(\alpha)$ an; die Variable x bleibt formal. Weil $M_P(\alpha)k_P=0$, folgt

\[
 \boxed{\sum_{L\ni P}c_L F_{L,P}(x)(h_L(\alpha))_P=0\quad\text{in }X_P[x].}\tag{MR1}
\]

Außerhalb L liegen keine Beiträge von $h_L(\alpha)$, auch nicht auf K. Hier wird weder durch $M_P(\alpha)$ gekürzt noch der unmarkierte Pfadanteil als Markierungsrichtung angenommen. Die Kopplung an K ist für diesen Test gerade durch seine gemeinsame Wurzel kontrolliert. **Wichtig:** MR1 ist eine notwendige Bedingung, nicht für sich allein eine Äquivalenz zu FP18.

**hergeleitet (Prosa)** — Einsetzen von $x=\alpha$ in MR1 liefert $\sum_L c_L\Phi_L(\alpha)=0$ (FP10). Für markierende Geraden verschwindet $\Phi_L(\alpha)$ nach FP13/FP14, während für nichtmarkierende Geraden aus $\Lambda$ nach FL gilt $\Phi_L(\alpha)=\widetilde\psi_L(\alpha)w_L\ne0$. Deren je höchstens sechs Fernvektoren sind unabhängig (FP §1.2); bei r=7 sind sogar alle sieben w_L unabhängig wegen FP9 und $v_L\equiv w_L\pmod D$. In MR1 vor der Auswertung bleiben dagegen die Faktoren $(x+\alpha)$ der markierenden Geraden sichtbar.

### 1.2 Die unmarkierten Komponenten einer Ausnahmegeraden

**hergeleitet (Prosa)** — Für eine Ausnahmegerade E (defekt oder nichtdefekt) mit α nicht markierend besitzt $h_E(\alpha)$ mindestens sechs Blockkomponenten, die nach Projektion des letzten Faktors modulo $F\nu_E$ nichtnullig bleiben. Zur Herleitung (der Quartiktest in DQ C10/C19): In Koordinaten auf E mit $P=(s,t,0)$ und letzter Faktor in der entsprechend Frobenius-transformierten Dualbasis, ist die projizierte zulässige Richtung proportional zu $(t^2,s^2)$. Das projizierte $P^2\otimes G_P$ hat also Bild höchstens eins, mit Richtung gegeben durch die fünf quartischen Monome $s^4,s^3t,s^2t^2,st^3,t^4$. **Charakteristik 2:** Die Orthogonalität ist zu $P^{[2]}$ und die Basisänderung im letzten Faktor erfolgt dual zum Frobeniusquadrat der ersten Basisänderung. Bis zu fünf solcher Auswertungsrichtungen an verschiedenen projektiven Punkten sind unabhängig (Interpolation mit binären Quartiken; für jeden Punkt ein Produkt von Linearformen, das alle anderen, aber nicht ihn annihiliert, ergänzt auf Grad vier).

**hergeleitet (Prosa)** — Der gesamte Tensor $h_E(\alpha)$ hat letzten Faktor $\nu_E$, also ist die Summe seiner projizierten Komponenten null. Bei höchstens fünf nichtnulligen projizierten Komponenten müssten daher alle null sein. Dann läge $h_E(\alpha)$ im Spann der tatsächlich markierten Linien auf E. Nach DQ §3 hat eine Ausnahmegerade für ρ≤2 höchstens zwei Markierungen. Eine nichtnullige pure Quadratrichtung im Spann von höchstens zwei verschiedenen markierten Quadraten ist eine dieser Richtungen (die dritte Quadratrichtung hat einen nichtnulligen gemischten Tensoranteil, DQ §3.1). Somit wäre α markierend, entgegen der Annahme. Der Faktor $F_{E,P}(\alpha)$ kann auf E nur an höchstens einem Punkt null sein. Daraus folgt die benötigte Schranke

\[
 \boxed{\alpha\text{ nicht markierend auf Ausnahmegerade }E
 \ \Longrightarrow\ |\operatorname{supp}\Phi_E(\alpha)|\ge5.}\tag{MR2}
\]

Hier ist der Träger eine Menge tatsächlicher Blockpunkte auf E. Insbesondere wird keine Aussage über die Richtung der einzelnen unmarkierten Komponenten vorgetäuscht. MR2 gilt auch wenn der Fernwert $b_{E,0}=\alpha$ ist (dann verschwindet kein Faktor $F_{E,P}(\alpha)$ auf E). Der Schluss benutzt K ausschließlich über die Inzidenz von $h_E(\alpha)$; er gilt auch wenn K die nichtdefekte Ausnahmegerade trifft.

### 1.3 Büschelfilter für Relationen markierender Geraden

**hergeleitet (Prosa)** — Seien sämtliche Geraden des Trägers einer Relation bei α markierend. Gruppiere sie nach ihren Zielpunkten P. Nach MR1 hat jede Gruppe die Vektorgleichung

\[
 \sum_{L:\,P_L(\alpha)=P} c_L\lambda_L(\alpha+b_{L,0})\nu_L=0.\tag{MR3}
\]

Denn $h_{L,P}(\alpha)=\lambda_L(\alpha+b_{L,0})^2P^2\otimes\nu_L$ und $F_{L,P}(x)=(x+\alpha)/(\alpha+b_{L,0})$. Der gemeinsame nichtnullige Polynomfaktor kann skalar gestrichen werden. Zwei verschiedene ν-Richtungen sind unabhängig (Frobeniusinjektivität in Charakteristik 2). Die Richtungen durch P liegen im zweidimensionalen $(P^{[2]})^\perp$. Eine aktive Gruppe hat folglich mindestens drei Geraden, höchstens vier nach Unisolvenz, und ihr Koeffizientenkern hat Dimension Gruppenstärke minus zwei. Für eine Einheitsrelation mit einer äußeren markierenden Geraden braucht deren Zielgruppe mindestens zwei Λ-Geraden; jede andere aktive Gruppe mindestens drei.

**hergeleitet (Prosa)** — Eine nichttriviale Paarrelation kann nicht in einem einzigen Büschel durch einen Y-Punkt P liegen, selbst wenn MR3 einen nichttrivialen Kern zulässt. Projiziere die q-Relation auf $(F^3/FP)\otimes F^3$. Wegen FE ist das Bild jedes $a_L$ nichtnullig. Wähle eine Basis $n',n''$ von $P^\perp$ und Dualkoordinaten im Quotienten, sodass $n_L=sn'+tn''$ und das Bild von $a_L$ proportional zu $(t,s)$ ist (Charakteristik 2). Die quadrierten Normalen liegen in der Basis $n'^{[2]},n''^{[2]}$, die wegen Frobeniusinjektivität unabhängig ist. Die projizierten q-Tensoren sind daher bis auf nichtnullige Skalare die vier binären kubischen Monome $ts^2,t^3,s^3,st^2$. Für höchstens vier verschiedene Normalenrichtungen sind diese Auswertungsvektoren unabhängig, nach derselben projektiven Interpolation wie oben, nun Grad drei. Das widerspricht der q-Relation. Dieser Büscheltest wird auch bei nur einer aktiven Zielgruppe benutzt.

**hergeleitet (Prosa)** — Die Vereinigung von j=1,2,3 Punktbüscheln kann insgesamt höchstens $4,7,9$ der zehn Ω-Geraden enthalten: Im dualen Normalenraum verschwindet das Produkt der j Geradengleichungen mal jeder homogenen Form vom Grad $3-j$ auf der Vereinigung. Der Raum solcher Kubiken hat Dimension $\binom{5-j}{2}$; Unisolvenz liefert die Schranke $10-\binom{5-j}{2}$. Das zählt verschiedene Geraden auch dann nur einmal, wenn sie in mehreren Büscheln liegen.

## 2. Teilfrage 1: r = 7

**hergeleitet (Prosa)** — Wähle eine reguläre defekte äußere Gerade $L_*$, deren Existenz für ρ≤2 aus DQ folgt. Ihre Einheitsrelation $c^*$ existiert nach FP9/OP §5. Nach FP16, gestützt auf FP13, markieren alle aktiven Λ-Geraden dieser Relation α (bei ρ=1 sogar beide gemeinsamen Wurzeln). Ihre Zahl sei s, ihre Menge S. Nach MR3 gibt es in der Zielgruppe von $L_*$ mindestens zwei aktive Λ-Geraden, in jeder weiteren aktiven Zielgruppe mindestens drei. Eine einzige Gruppe ist durch den Büscheltest §1.3 unmöglich, drei Gruppen erforderten mindestens acht aktive Λ-Geraden. Somit gibt es genau zwei Zielpunkte A,B und

\[
 |S|\ge5,\qquad S\cup\{L_*\}\text{ markiert bei }\alpha\text{ nur A und B}.\tag{MR4}
\]

Dies ist unabhängig davon, ob ρ=1 oder 2. Es ist nicht erforderlich, einzelne ungeklärte Komponenten des regulären defekten Rohpfades auf L_* als Eigenrichtungen anzusetzen: MR1 und FP13 ersetzen diese Annahme.

**hergeleitet (Prosa)** — Getrennte Kontrolle der anderen äußeren Typen (jeweils ihre eigene Einheitsrelation, nicht diejenige von $L_*$):

- **Regulär defekt:** markiert α ohnehin nach FP13. FP16 gilt, und MR3 erzwingt mindestens zwei Λ-Geraden mit demselben Zielpunkt.
- **Defekte Ausnahmegerade E:** FP14 allein garantiert keinen Faktor $(x+\alpha)$. Angenommen, α sei nicht markierend. In MR1 für ihre Einheitsrelation, ausgewertet bei x=α, muss jeder nichtnullige Blockbeitrag von $\Phi_E(\alpha)$ durch Λ-Beiträge gedeckt werden. Von S können bei α nur die Zielpunkte A,B beitragen (sogar $\Phi_L(\alpha)=0$ für L∈S; die schwächere Trägerschranke genügt). Jede der übrigen höchstens zwei Λ-Geraden kann auf E höchstens einen Punkt beitragen. Also gibt es höchstens vier solche Punkte. MR2 verlangt mindestens fünf. Widerspruch.
- **Nichtdefekte Ausnahmegerade E:** Dieselbe Deckungsrechnung gilt: $h_E(\alpha)$ ist inzident, und selbst an $K\cap E$ verschwindet der rechte Defektanteil nach Anwendung von $M(\alpha)$. MR2 gilt mit höchstens zwei Markierungen. Auch hier kann α nicht unmarkiert sein.

**hergeleitet (Prosa)** — Damit markieren alle drei äußeren Geraden α. Für jede ihrer Einheitsrelationen gilt FP16 nun an α, auch für die beiden Ausnahmetypen: FP14 liefert $\Phi_E(\alpha)=0$ und $K_2(\alpha)=0$; FP15 und die Unabhängigkeit der sieben w_L liefern, dass alle aktiven Λ-Geraden α markieren. MR3 verlangt für jede äußere Gerade mindestens zwei Λ-Geraden in ihrer Zielgruppe.

**hergeleitet (Prosa)** — Schluss durch die **gesamten** Λ-Zielgruppen (nicht nur aktive Gruppen einer Relation): Betrachte alle Zielpunkte, die bei α mindestens zwei Λ-Geraden tragen. Nach MR4 gibt es mindestens zwei solche Gruppen mit zusammen mindestens fünf Λ-Geraden. Bei sieben Λ-Geraden gibt es höchstens drei solche Gruppen. Alle äußeren Geraden haben ihre Ziele in diesen Gruppen, wie gerade gezeigt.

- Gibt es genau zwei Gruppen, so liegen mindestens fünf Λ-Geraden plus die drei äußeren, also mindestens acht verschiedene Ω-Geraden in zwei Büscheln. Das widerspricht der Schranke sieben aus §1.3.
- Gibt es drei Gruppen, dann tragen diese mindestens $5+2=7$ Λ-Geraden, also alle sieben. Zusammen mit den drei äußeren liegen alle zehn Ω-Geraden in drei Büscheln. Das widerspricht der Schranke neun.

**hergeleitet (Prosa)** — Teilfrage 1 schließt für ρ≤2. Die Annahme, dass sämtliche drei Einheitsvektoren im Projektionsbild von R liegen, führt zum Widerspruch; damit ist wenigstens eine der drei Einheitsrelationen unverträglich, ohne sie vorab benennen zu müssen. Die Rechnung ist bewusst eine gemeinsame Kontrolle der drei Typen und kein Anspruch, jede einzelne reguläre defekte Einheitsrelation isoliert ausgeschlossen zu haben. Nach Abbruchregel wird daher Teilfrage 2 bearbeitet.

## 3. Teilfrage 2: r ≤ 6

### 3.1 Relationsraum auf der markierenden Teilmenge

**hergeleitet (Prosa)** — Zerlege Ω nach α in die markierenden Geraden $\Omega_+$ und die nichtmarkierenden $\Omega_-$; setze $u=|\Omega_-|$. Definiere $R_+=R\cap F^{\Omega_+}$. Die folgenden Dimensionsschranken erfordern keine äußeren Einheitsvektoren. Für jede Zielgruppe der markierenden Geraden gilt MR3. Gruppen der Größe eins oder zwei liefern keinen Relationskoeffizienten; für eine Gruppe der Größe m≥3 hat MR3 einen lokalen Kern der Dimension m−2. Es gibt höchstens drei Gruppen mit m≥3. Sind es eine, zwei oder drei, so ist die Summe ihrer Größen wegen der Büschelschranken höchstens vier, sieben bzw. neun; entsprechend ist die Summe der lokalen Kerndimensionen höchstens zwei, drei bzw. drei.

**hergeleitet (Prosa)** — Daher $\dim R_+\le3$. Bei Gleichheit wäre $R_+$ die **ganze** direkte Summe der lokalen MR3-Kerne und enthielte insbesondere eine nichttriviale Relation mit Träger in nur einem Büschel. Das verbietet §1.3. Somit gilt scharf für diesen Zweck

\[
 \dim R_+\le2;\qquad |\Omega_+|\le5\ \Longrightarrow\ R_+=0.\tag{MR5}
\]

Die zweite Aussage folgt, weil zwei aktive Gruppen je mindestens drei Geraden benötigten und eine Gruppe allein nicht genügt. Die Kernrechnung arbeitet mit disjunkten Gruppen nach zugewiesenem Zielpunkt, auch wenn eine Gerade zusätzlich durch einen anderen Gruppenpunkt geht.

### 3.2 Unabhängigkeit der nichtmarkierenden Restvektoren

**hergeleitet (Prosa)** — Jede Auswahl von höchstens fünf Vektoren $\Phi_L(\alpha)$ für L∈Ω₋ ist unabhängig. Angenommen, eine nichttriviale Relation habe einen Träger von höchstens fünf Geraden. Enthält sie eine Ausnahmegerade E, so hat ihr Beitrag nach MR2 mindestens fünf verschiedene Blockpunkte auf E. Jede andere beteiligte Gerade kann nur an ihrem Schnittpunkt mit E beitragen, weil sämtliche $h_L(\alpha)$ inzident sind. Höchstens vier andere Geraden können die fünf Punkte nicht decken. Andernfalls besteht der Träger ausschließlich aus regulären nichtdefekten Geraden, denn reguläre defekte Geraden markieren α. Dann folgt Unabhängigkeit direkt aus FL und der Fernvektorunabhängigkeit bis sechs (FP §1.2). Es ist kein neues Argument über den Fano-Fall nötig.

**hergeleitet (Prosa)** — Sei $C_-$ der Raum der konstanten Relationen der $\Phi_L(\alpha)$ für L∈Ω₋. Es gilt $\dim C_-\le\max(0,u-5)$. Aus FP15 bei α (oder MR1 bei x=α) folgt, dass die Projektion von R auf die nichtmarkierenden Koeffizienten in $C_-$ liegt. Ihr Kern ist genau $R_+$. Folglich

\[
 \boxed{\dim R\le\dim R_++\max(0,u-5).}\tag{MR6}
\]

Bei $u\le5$ liefert MR5 bereits $\dim R\le2$. Bei $u=6,7$ gilt $R_+=0$ und MR6 liefert wiederum höchstens zwei. Es bleiben ausschließlich $u\ge8$ und folglich höchstens zwei markierende Ω-Geraden insgesamt. Wegen der Existenz einer regulären defekten Gerade ist $u\le9$. Die Rechnung betrifft nur Geraden und Relationen an der **einen** Defektwurzel, nicht Spektralprofile.

### 3.3 Kosten der Ausnahmegeraden im Extremfall u ≥ 8

**hergeleitet (Prosa)** — Sei a die Anzahl regulärer defekter Geraden und e die Anzahl aller Ausnahmegeraden (anders als die e-Notation in FP §1.1, dort nur nichtdefekte Ausnahmegeraden). Somit $r+a+e=10$. Jede der a Geraden markiert α, also $1\le a\le2$. Aus DQ §3 übernehmen wir exakt die folgenden Blockkosten: nichtdefekte Ausnahmegerade 8; defekte Ausnahmegerade bei ρ=1 Kosten 7 und höchstens ein Zweierblock; bei ρ=2 Kosten 6 und nur Einerblöcke. Zwei verschiedene Geraden teilen höchstens einen Block. Bei drei nichtkonkurrenten Geraden ist der Abzug von der Kostensumme höchstens die Summe der drei Schnittblockdimensionen; bei Konkurrenz ist der Abzug höchstens zweimal die Dimension des gemeinsamen Blocks. Wir zeigen $e\le2$ im Extremfall.

**hergeleitet (Prosa)** — ρ=2. Wähle hypothetisch drei Ausnahmegeraden. Sind alle defekt, kostet ihre Vereinigung mindestens $18-3=15$ Dimensionen, ausschließlich Einerblöcke; K liegt außerhalb und hat mindestens fünf Punkte, unmöglich. Bei zwei defekten und einer nichtdefekten kostet die Vereinigung mindestens $6+6+8-3=17$. Bei Gleichheit liegt K auf der nichtdefekten Ausnahmegeraden, da K die beiden defekten meidet und das ganze Budget verbraucht ist. Dies widerspricht der Nichtkollinearität aus DQ §4.2. Bei einer defekten und zwei nichtdefekten sind die Kosten mindestens $6+8+8-(1+1+2)=18$; bei drei nichtdefekten mindestens $24-6=18$. Alle Möglichkeiten sind ausgeschlossen.

**hergeleitet (Prosa)** — ρ=1. Drei defekte Ausnahmegeraden kosten mindestens $21-4=17$: Bei verschiedenen Schnittpunkten kann höchstens einer ein Zweierblock sein, da jede defekte Gerade höchstens einen solchen Block hat; bei Konkurrenz ist der Abzug höchstens vier. Der mindestens dreipunktige Träger K liegt außerhalb, Widerspruch. Eine defekte plus zwei nichtdefekte kosten mindestens $7+8+8-5=18$ (Abzug an der defekten höchstens drei, zwischen den anderen höchstens zwei; Konkurrenz kostet nicht weniger). Drei nichtdefekte kosten mindestens 18. Es verbleibt nur der Dreiertyp zwei defekte plus eine nichtdefekte E, mit Kosten mindestens $7+7+8-5=17$. Bei Gleichheit sind die Schnittpunkte verschieden, die beiden Schnitte mit E Zweierblöcke und der Schnitt zwischen den defekten Geraden ein Einerblock. Denn wäre deren gemeinsamer Schnitt ein Zweierblock, könnte keine der beiden noch einen Zweierblock im Schnitt mit E haben und der Abzug wäre höchstens vier. Folglich liegt das gesamte Blockbudget auf diesen drei Geraden und außerhalb E liegen nur Einerblöcke, Gesamtdimension neun.

**hergeleitet (Prosa)** — Mehr als drei Ausnahmegeraden sind in diesem letzten Typ unmöglich: Unter vier Geraden gäbe es ein Tripel mit anderer Typzusammensetzung als zwei defekte plus eine nichtdefekte, das gerade ausgeschlossen wurde. Es gilt dann $e=3$ und $r+a=7$. Da $a\le2$, ist $r\ge5$. Jede reguläre nichtdefekte Gerade braucht mindestens zwei ihrer drei Markierungen außerhalb E; jede reguläre defekte Gerade mindestens eine ihrer zwei Markierungen. Auf jedem Einerblock außerhalb E ist wegen der unterschiedlichen Normalenrichtungen höchstens eine Markierung möglich. Also müsste die Kapazität neun mindestens $2r+a=7+r\ge12$ sein. Widerspruch. Dies schließt auch bei ρ=1 den Dreiertyp im Extremfall aus. Zusammen gilt

\[
 u\ge8,\ \rho\le2\ \Longrightarrow\ e\le2.\tag{MR7}
\]

**hergeleitet (Prosa)** — Alle Überlappungsabschätzungen betreffen Dimensionen der direkten Blocksumme, nicht geometrische Flächen oder eine Abschätzung nach der Zahl von Geraden allein. Bei Konkurrenz sind sie schwächer als oder gleich den jeweils verwendeten paarweisen Abzügen. Die Markierungszählung benutzt nur die tatsächlichen Markierungen aus DQ §3; unmarkierte Komponenten auf defekten oder außergewöhnlichen Geraden werden nicht gezählt.

### 3.4 Letzter Fall

**hergeleitet (Prosa)** — Unter r≤6 und u≥8 liefert MR7 $r+a=10-e\ge8$. Da $a\le2$, erzwingt dies $r=6$, $a=2$, $e=2$. Die zwei regulären defekten Geraden verbrauchen bereits alle höchstens zwei α-Markierungen unter den Ω-Geraden. Also $u=8$, und alle sechs Geraden aus Λ sind nichtmarkierend bei α. (Insbesondere ist u=9 unmöglich.) Ihre sechs Restvektoren $\Phi_L(\alpha)=\widetilde\psi_L(\alpha)w_L$ sind unabhängig, weil alle Skalarfaktoren nichtnullig und die sechs w_L unabhängig sind. Damit hat der Raum der Relationen unter den acht nichtmarkierenden Restvektoren Dimension höchstens zwei. Wegen MR5 ist $R_+=0$. Die Projektion von R auf diese acht Koeffizienten ist injektiv und hat Bild in diesem höchstens zweidimensionalen Relationsraum. Somit $\dim R\le2$, im Widerspruch zum Eingang $\dim R=3$.

**hergeleitet (Prosa)** — Teilfrage 2 schließt. Die Abschätzung ist keine bloße Wiederholung der Äquivalenz FP18 zur Paarrelation: Sie verwendet MR1 an der gemeinsamen Wurzel, die unterschiedlichen Supporttypen MR2, den zusätzlichen q-Büscheltest und im Extremfall die aus der gemeinsamen Blockzerlegung stammenden Kosten MR7.

## 4. Bilanz und Gegenlesepunkte

**hergeleitet (Prosa)** — FP9 reduziert ρ≤2 auf r≤7. §2 liefert eine mit dim R=3 unverträgliche notwendige Bedingung bei r=7; §3 liefert direkt dim R≤2 bei r≤6. Wegen der Injektivität in FP9 entspricht die letztere Schranke genau der Dimension des Raums zulässiger äußerer Koeffiziententupel. Damit schließt das im Auftrag formulierte Mischrelations-Ranglemma konditional für ρ≤2. Ein verbleibender kleinster Teilfall wird nicht benannt, da in diesem Rahmen keiner übrig bleibt; es wird kein endliches Suchsystem benötigt.

**offen** — Unabhängig gegenzulesen sind besonders (i) MR1 als Anwendung eines festen Operators auf die lineare Liftidentität, (ii) MR2 einschließlich der sechs transversalen Blockbeiträge und der möglichen einen Nullstelle des linearen Faktors, (iii) der q-Büscheltest einschließlich der Quotientennormierung über einem beliebigen Körper der Charakteristik 2, (iv) die gemeinsame Deckungsrechnung der drei Einheitsrelationen in §2 und (v) die Gleichheitsfälle in MR7, vor allem zwei defekte plus eine nichtdefekte Ausnahmegerade bei ρ=1. Der Schluss steht und fällt mit den übernommenen SC/FE-Eingängen, DQ §3–6 und dem von OP gegengelesenen FP9. Es wird kein Status gesetzt und keine unabhängige Prüfung der neuen Schritte behauptet.

**hergeleitet (Prosa)** — Abbruch nach Teilfrage 2. Kein Profil-für-Profil-Vorgehen, kein Angriff auf das Referenzprofil, kein Angriff auf ρ=3, keine Rechnung oder Suche und keine Änderung am Repository.
