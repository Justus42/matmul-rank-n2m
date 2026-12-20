Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: Was vom E₁₁-Hebel trägt

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen, kein Lean. Lesestand [main, d01b951eeeb1b2424fd80dd505bc9ca015470b50](https://github.com/Justus42/matmul-rank-n2m/tree/d01b951eeeb1b2424fd80dd505bc9ca015470b50).

| Zweig | Ergebnis | Belegart |
|---|---|---|
| \((11,20),\,u=0\) | Schon in Astras Budget nicht enthalten. | übernommen |
| \((11,21),\,u=0\) | Fällt: Die Frobenius-Quadrik zur linearen H-Relation liefert einen Nichtnullvektor in \(U\). | hergeleitet |
| Beide \(k_H=11,\ u=1,\ d_\Omega+q_\Omega=1\) | Fallen: Die Fehler sitzen in derselben nicht annullierbaren \(U\)-Geraden. | hergeleitet |
| \((11,20),\,u=1,\ (d_\Omega,q_\Omega)=(1,1)\) | Der ganze Paarraum \(\mathcal L\) sitzt in \(HP_2\). Die zusätzliche quadratische H-Relation kann die E₁₁-Fehlersyzygie aufnehmen; die binäre Drei-Formen-Projektion ist nicht erzwungen. | hergeleitet; Rest offen |
| \((11,21),\,u=1,\ (d_\Omega,q_\Omega)=(1,1)\) | Fällt, wenn \(\mathcal L\subset HP_2\). Sonst liegt der eine Y-Fehlerpunkt auf der Geraden der Komplementrelation \(Dg=Q_D\); der entsprechende Faktor der Fehlersyzygie ist genau \(D\). | hergeleitet; Rest offen |
| \((11,20),\,u=2\) | \(U\subset HP_2\); die Y-Seite zerfällt binär und punktweise. Die zusätzliche quadratische H-Relation bleibt im Fehlerquotienten. | hergeleitet; Rest offen |
| \((11,21),\,u=2\) | Binärer Y-Zerfall. Ohne linearen Annullator in \(S\) hat der feste Rechtsabbildungsraum Dimension 5, aber der Symmetrieschritt aus Astra/E₁₁ steht **15 gegen 15** statt 15 gegen 14. Der mögliche Annullator ist ebenfalls eingeengt (§4). | hergeleitet; Rest offen |
| \((12,23),\,u=0,\ (d_\Omega,q_\Omega)=(0,0)\), sowie \(u=1,\ d_\Omega+q_\Omega=1\) | Fallen: Fester H-Raum und aufgespaltener Pfadraum würden im Außenquotienten \(1+u\) Normalendimensionen in nur \(u\) Pfadklassen pressen. | hergeleitet |
| \((12,23)\), übrige Fälle \(u=0,1\) | **Genauer Rest:** \(u=0\) mit \(d_\Omega+q_\Omega=1,2\), oder \(u=1\) mit \((1,1)\). Der Paarraum hat Y-Anteil; der Beweis der festen H-Basis entfällt. | hergeleitet; Rest offen |
| \((12,23),\,u=2\) | Binärer Y-Zerfall. H kann nicht der feste Rechtsabbildungsraum sein. Es gibt keine lineare H-Relation und keinen linearen Annullator in \(S\). | hergeleitet; Rest offen |
| Alle \(u=2\) | Auf ganz Y kann es **höchstens eine nichtnullige isolierte binäre Rechtsform** geben. Für eine solche Form bleiben im kleinsten Quotienten 21 Muster in zwei Bahnen; zwei unabhängige Formen fallen. | hergeleitet / nachgerechnet |

**Kein vollständiger Ausschluss von C₁₂.** Der angefragte erste Schritt (binäre Y-Räume bei \(u=2\)) trägt in allen drei Paaren. Es fallen darüber hinaus ganze Unterzweige, aber aus der festen Y-Geometrie allein folgen keine drei binären Rechtsformen wie bei E₁₁.

## 1. Eingänge und Notation

**Übernommen.** [Astra §§1–3,7](https://github.com/Justus42/matmul-rank-n2m/blob/d01b951eeeb1b2424fd80dd505bc9ca015470b50/erkundung/a10-a12/codex-astra-e11-c12-f2.md), [Opus §§1,4](https://github.com/Justus42/matmul-rank-n2m/blob/d01b951eeeb1b2424fd80dd505bc9ca015470b50/erkundung/a10-a12/opus-c12-resttest.md) und [Defektreduktion §§2–3](https://github.com/Justus42/matmul-rank-n2m/blob/d01b951eeeb1b2424fd80dd505bc9ca015470b50/erkundung/chatgpt-m12-defektreduktion.md). Verwendet werden die drei Paare \((k_H,L)\), \(\dim H=4,\ \dim J=12,\ \dim S=23,\ \dim C=37\), \(S=JP_1=\ker\Gamma,\ C=SP_1\) und
\[
 U=S\cap F^\Omega,\quad u=\dim U,\quad
 |\Omega|=13+u+d_\Omega+q_\Omega,\quad \ell_0=d_\Omega+q_\Omega-u.
\]
\(F=\mathbb F_2(z)\) ist der bewegte Körper; Rang- und Nichtnullaussagen werden, wo angegeben, über seinem algebraischen Abschluss benutzt. \(T\) ist der lineare Syzygieraum in \(J^3\), \(\dim T=13\). \(\Theta(j)=b\cdot j\) ist auf \(T\) injektiv. Die zwölf Spalten \((a\times b)_i h_j\) zu einer H-Basis sind unabhängig. K35a besagt: Eine nichtnullige lineare Form in \(a\) annulliert keinen Nichtnullvektor aus \(J\). Insbesondere ist \(J\to J_Y\) injektiv, da andernfalls drei Multiplikate eines auf \(\Omega\) getragenen \(j\ne0\) im höchstens zweidimensionalen \(U\) lägen. Der Paarraum hat erste Projektion \(\mathcal L=\{x\in S:b_0 x_Y\in S_Y\}\) mit Dimension \(d_\Omega+q_\Omega\) und \(\dim\mathcal L_Y=\ell_0\). Bei \(d_\Omega=1\) ist \(S_Y\) unter den Punktmultiplikatoren invariant. Die Fehlertripel sind
\[
 u(h)=a\times p(h)+(a\times b)h,\qquad
 w(h)=b\times p(h),\qquad a\cdot u(h)=0,\quad a\cdot w(h)=b\cdot u(h).
\]
Ihre Komponenten liegen in \(S\), bilden Paare \(w_Y=b_0u_Y\) und liegen bei \(\ell_0=0\) in \(U\). Der frühere [E₁₁-Bericht §§2–5](https://github.com/Justus42/matmul-rank-n2m/blob/d01b951eeeb1b2424fd80dd505bc9ca015470b50/erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md) wird unten nur mit ausdrücklich nachgerechneten Dimensionen übertragen. Kein Anschluss an einen Status oder an eine Obergrenze für den Gesamtrang.

## 2. Der binäre Pfadzerfall trägt

**Hergeleitet.** In ursprünglichen Koordinaten schreibe \(A=(a_0|b_0)\), \(\beta=(p_0;q_0)\); hier sind \(a_0,b_0\) binäre Spalten, nicht die Ratio \(b_0\) auf Y aus §1. Der rohe Pfad ist
\[
 (\pi_1,\pi_2,\pi_3)=(a_0\otimes q_0,\ b_0\otimes p_0,\
                    (a_0+b_0)\otimes(p_0+q_0)).
\]
Der generische Pfadwert ist \(s^2\pi_1+t^2\pi_2+st(\pi_1+\pi_2+\pi_3)\). Seine Zeilen auf Y haben Rang \(\dim S_Y\). Opus' Identität \(\operatorname{rk}\Pi_Y=23-u\) zeigt, dass diese Abbildung auf dem Y-Pfadraum \(K_Y=\operatorname{rowsp}\Pi_Y\) injektiv ist. Jede der drei inneren Farben der Rang-eins-Terme verschwindet in einem der drei Pfadkanäle. Sei \(V_i\) der generische Zeilenspann der Farbe \(i\) und \(V=\sum_i V_i\) von Dimension \(d_Y=23-u\). Innerhalb einer Farbe sind die generischen Werte unabhängig, denn die doppelten Werte \((v,b_0v)\) aller Y-Zeilen haben Rang \(|Y|\), und die Ratio ist je Farbe fest.

Bei \(\ell_0=0\) ist \(\sum_i\dim V_i=2d_Y\). Ein Schnitt \(V_i\cap V_j\) kommt aus reinen Pfaden im verbleibenden Kanal, der Dreifachschnitt ist null; die drei Paarschnitte sind in direkter Summe, weil der generische Pfadwert injektiv ist. Ihre Dimensionssumme ist mindestens \(2\sum_i\dim V_i-3d_Y=d_Y\). Also
\[
 K_Y=B_1\oplus B_2\oplus B_3
 \quad\text{(in getrennten Kanälen)},\qquad
 B=B_1\oplus B_2\oplus B_3
 \quad\text{(auch nach Identifikation der Kanalräume)}. \tag{1}
\]
Die \(B_i\) sind binär: Sie sind Koordinatenschnitte des rohen binären Pfadraums; nach generischer Auswertung ändert sich nur je ein gemeinsamer Skalar. Dieser **globale** Zerfall braucht \(d_\Omega=1\) nicht.

Bei \(u=2\) gelten \(d_\Omega=q_\Omega=1,\ \ell_0=0\). Invarianz von \(S_Y\) gibt zusätzlich den direkten Zerfall nach den sieben Fano-Punkten. Deshalb funktioniert (1) punktweise. Genauer gibt es binäre \(W_{P,i}\) im rechten Zeilenraum \(W=\mathbb F_2^{12}\), sodass \(B_i=\bigoplus_P P\otimes W_{P,i}\). Für \(W_P=\bigoplus_i W_{P,i}\) liegen beide ursprünglichen rechten Zeilen an \(P\) in \(W_P\) (die zwei nichtverschwindenden Pfadkanäle einer Farbe sind ein invertierbarer Wechsel der beiden Rechtszeilen). Die generischen rechten Zeilen an \(P\) spannen nach Körpererweiterung genau \(W_P\). Insbesondere \(\sum_P\dim W_P=21\). Damit ist Opus' erste Frage beantwortet, ohne \(J=HP_1\) vorauszusetzen.

## 3. Lineare H-Relation: ein Ausschluss, der auch mit der Zusatzquadrik trägt

**Hergeleitet.** Bei \(k_H=11\) hat \(H\otimes P_1\to HP_1\) genau eine lineare Relation \(R\) vom Rang mindestens zwei (K35a). Für eine H-Auswertungszeile \(h\) schreibe \(M=R^\top h\) als Außenkovektor. Die formale Quadrik \(R(\mathbf X^{[2]})\) liefert \(U_F=a^{[2]}\cdot M\). Auf Y ist \(a\) projektiv binär, also verschwindet \(U_F\). Auf \(\Omega\) sind \(a,a^{[2]}\) unabhängig, und ihr Kreuzprodukt ist ein Nichtnullvielfaches der binären Normalen \(N=a_0\times b_0\). Da \(a\cdot M=0\), ist \(M\times N\) parallel zu \(a\) und genau dann null, wenn \(U_F=0\). Würde eine Nichtnullform \(E(a)\) den Vektor \(U_F\) annullieren, dann gälte \(E\cdot(M\times N)=0\) auf ganz \(\Omega\). Das ist eine nichttriviale konstante Linearkombination der zwölf Spalten \(N_i h_j\), weil der Rang von \(R\) mindestens zwei ist. Diese Spalten sind durch Rückskalieren der übernommenen zwölf Normalenspalten unabhängig. Also überlebt \(U_F\), selbst in \((11,20)\), und hat keinen linearen Annullator. Das schließt \(u=0\) aus.

Ist \(u=1,\ell_0=0\), müssen nacheinander \(u(h),w(h)\) null sein (Syzygie mit Komponenten in der nicht annullierbaren Geraden \(U\)). Dann gilt \(p(h)=bh\) auf \(\Omega\). Wende \(\pi:J\to\) p-Auswertungen auf die lineare H-Relation an. Auf \(\Omega\) folgt aus \(p(h)=bh\) die verschwindende b-Summe, auf Y folgt sie aus \(b=b_0a\). Das widerspricht der Injektivität von \(\Theta\).

**Hergeleitet: formale Budgets.** Für beide Paare sei \(J=HP_1\oplus Fg\). Bei \(L=20\) liegt ganz \(T\) in \((HP_1)^3\); also ist \(S=HP_2\oplus gP_1\). Astras Erzeugung der quadratischen J-Relationen durch \(P_1T\) ergibt \(C=HP_3\oplus gP_2\), also \(\dim HP_3=31\). Die formalen H-Kerne sind in Grad 2 \(P_1R+FQ\) und in Grad 3 \(P_2R+P_1Q\), für eine zusätzliche Quadrik \(Q\). Unabhängigkeit modulo \(R\): Aus \(EQ=BR\) mit \(E\) linear, \(E\ne0\), folgt \(E\mid B\), da nicht alle Komponenten von \(R\) durch \(E\) teilbar sind; dann wäre \(Q\) keine zusätzliche Relation. Bei \(L=21\) hat die letzte Syzygie eine Komplementform \(D\ne0\), also \(Dg=Q_D\in HP_2\). Der Quotient \(C/HP_3\) hat höchstens drei Dimensionen, da \(gDP_1\) innen liegt. \(\dim HP_3\le34\) folgt aus den sechs Vielfachen von \(R\); deshalb ist \(\dim HP_3=34\), und \(C/HP_3\simeq P_2/(DP_1)\) über den g-Anteil. Die Kerne in H sind hier genau die Vielfachen von \(R\) in beiden Graden. Insbesondere hat in \((11,21)\) **kein Vektor in \(HP_2\)** einen nichttrivialen linearen Annullator.

**Hergeleitet: \(L=20\), \(\ell_0=0\) oder 1.** Für \(u=2\) bzw. \(u=1,\ell_0=1\) hat \(\mathcal L\) Dimension zwei und enthält \(U_F\). Wäre die andere Richtung \(f\) außerhalb \(HP_2\), könnte in \(a\cdot u(h)=0\) kein Nichtnullkoeffizient von \(f\) stehen: Modulo \(HP_3\) ist sein g-Anteil das Produkt zweier nichtnulliger Linearformen, denn \(gP_2\) ist frei. Also müssten alle ersten Fehler null sein (die \(U_F\)-Richtung ist nicht annullierbar). Dann sitzt der zweite Fehler in \(U\); dasselbe Argument macht ihn null, und die lineare Relation widerspricht \(\Theta\). Also \(\mathcal L\subset HP_2\). **Bruchstelle:** Bei einem Rang-zwei-Fehler hat die formale Identität jetzt \(D'Q_F+E\mathcal F=BR+A Q\), nicht nur \(BR\). Das Wedge-Argument aus E₁₁ liefert den gewünschten Teiler von \(R\wedge Q_F\) erst, wenn der neue Term modulo \(E\) verschwindet. Weder das noch Rang zwei jedes Nichtnullfehlers folgt hier.

**Hergeleitet: \(L=21,u=1,\ell_0=1\).** Ist \(\mathcal L\subset HP_2\), überträgt sich der E₁₁-Ausschluss. Die entscheidende Dimensionskontrolle ist nicht \(\dim HP_3=34\) allein. An den sieben Punkten seien \(D_P\) die H-Auswertungsräume; \(\dim(HP_2)_Y=21-1=20\) bedeutet
\[
 \sum_P\dim D_P-\dim\bigcap_P D_P=20.
\]
Denn binäre Quadrikauswertungen haben genau die Summenrelation; projektskalierte Repräsentanten ändern nur deren Gewichte. Mit \(F_0=(\operatorname{im}R)^\perp\subset R(P)^\perp\) und \(s=\dim\bigcap D_P\) injiziert \(F_0/(\bigcap D_P)\) in \(\oplus_P R(P)^\perp/D_P\). Das Budget zwingt \(R(P)^\perp=D_P+F_0\) an jedem Punkt, und bei Rang zwei einen binären Nullpunkt: Gesamtbudget 21 bei Rang drei oder nichtbinärem Nullpunkt, 22 bei Rang zwei mit binärem Nullpunkt, während es mindestens \(20+\dim F_0\) sein muss. Nun gelten die Eingänge von E₁₁ §§3–5: U-Gerade aus \(Q_F\), kein Annullator in \(HP_2\), \(\mathcal L_Y\) eine Dimension an einem Fano-Punkt, formaler Grad-3-Kern \(P_2 R\). Ein nichtnulliger erster Fehler existiert (sonst zweiter Fehler null, dann \(\Theta\)). Das Wedge-Argument gibt \(R=(X,Y,0,0)\) und den binären Faktor \(E=X\) nach Wechsel. Die drei Rechtsformen sind die dortigen \(X T_1=Y T_2,(X+Y)T_1,(X+Y)T_2\): auf beiden rohen β-Zeilen je außerhalb des zugehörigen Punktepaares null und einzeln binär wegen \(U\) eindimensional. Der projizierte Rest ist wieder \(\langle2,2,3\rangle\); auf drei Quotientenziele kommen höchstens zwei Produkttypen, da drei nichtnullige Binärlineare eine Permutation bilden und jeder der drei vorgegebenen Quadratprodukte höchstens zwei mögliche lineare Teiler hat.

Ist \(f\in\mathcal L\setminus HP_2\), schreibe \(f=F_H+g\ell\) mit \(\ell\not\parallel D\), \(U=F U_F\). In jeder nichtnulligen ersten Syzygie \(D' U_F+E f=0\) gilt \(E\ne0\) und \(E\parallel D\), denn \(E\ell=0\bmod DP_1\). Insbesondere steht ihr einziger Y-Fehlerpunkt auf \(D=0\). **Genauer offener Rest** nach Normierung:
\[
 D'Q_F+D\mathcal F_H+\ell Q_D=B R.
\]
Der verbleibende Zusatzterm \(\ell Q_D\bmod D\) lässt sich nicht durch E₁₁s Wedge-Schritt beseitigen. Diese Bestimmung gilt auch wenn eine erste Fehlersyzygie nur Rang eins hat.

## 4. \(u=2\): fester Abbildungsraum und kleiner Punktquotient

**Hergeleitet.** Über \(\mathbb F_2\) sei \(\mathscr D=\{T:W\to\mathbb F_2^3:T(W_P)\subseteq FP\ \forall P\}\). Nach Skalarerweiterung enthält es \(H\) in der Darstellung \(T_h(q)=a h\). \(T\mapsto a\times T(q)\) bettet \(\mathscr D_F/H\) in die Syzygien in \(U^3\) ein: Die Komponenten sind in \(S\) und auf Y null, der Kern ist die Definition von H.

Bei \((11,21)\) kann ein nichtnulliger linearer Annullator eines \(f\in S\) nur proportional zu \(D\) sein. Wie in §3 muss \(f=F_H+g\ell\) mit \(\ell\not\parallel D\) gelten und daraus \(\ell Q_D=BR\bmod D\). Falls irgendeine Komponente von \(R\bmod D\) nicht durch \(\bar\ell\) teilbar ist, folgt \(\bar\ell\mid\bar B\), also \(Q_D \in (D,R)\). Dann würde \(D\) einen Nichtnullvektor \(g+j\in J\) annullieren, im Widerspruch zu K35a. **Notwendig:** \(R\) hat Rang zwei, \(D\) liegt im Spann der Komponenten von \(R\), und \(\ell\) ist modulo \(D\) die einzige übrige Linearformrichtung von \(R\). Das Argument gilt auch nach algebraischer Körpererweiterung.

**Hergeleitet: \((11,21),u=2\), ohne linearen Annullator in \(S\) auch nach Körpererweiterung.** Jedes Nichtnullbild von \(\mathscr D/H\) hat als \(3\times2\)-Matrix Rang zwei. Sei \(d\) sein annihilierender Außenpunkt. Außerhalb \(D(d)=0\) und \(R(d)=0\) muss \(d\) binär sein und eine isolierte Rechtsform tragen: In zwei Koordinatenformen \(X,Y\), die \(d\) annullieren, bedeutet \(d\cdot(a\times j)=0\) eine Syzygie \(Xj_2+Yj_1=0\). Sie hat keine Komplementkomponente, denn deren richtiger linearer Faktor wäre \(D\), der nicht durch \(d\) geht. Also gehört sie zu \(a\times H^3\) (Dimension zwölf bei \(L=21\)). Da \(R(d)\ne0\), trägt keine nichttriviale lineare H-Relation nur \(X,Y\). Die verschwindende dritte Komponente in der Kreuzproduktdarstellung ergibt \(j_1=Xh,j_2=Yh\), somit \(j=a h+d f\) und \(f_Y\) trägt nur bei \(P=d\). Bei Nichtnullbild ist \(f\ne0\), und \(J\to J_Y\) ist injektiv; d muss binär sein. Punktweiser binärer Zerfall gibt den Rechtsformschluss.

Bei einem zweidimensionalen Quotientenpencil müssten seine durch Maximalminoren gegebenen projektiven Annullatoren deshalb ganz auf \(D=0\) liegen oder konstant sein: Außerhalb der Geraden sind nur endlich viele Punkte zulässig; eine nichtkonstante polynomiale Projektivkurve kann nicht dort nur endlich viele Punkte annehmen. Ein überall rangzweier \(3\times2\)-Pencil kann aber keine Annullatoren in einer festen Geraden haben. Modulo dem von allen Spaltenräumen enthaltenen festen Vektor entstünde ein \(2\times2\)-Pencil von Rang höchstens eins. Solch ein Pencil hat einen gemeinsamen Bildraum oder einen gemeinsamen Kern (zwei Rang-eins-Matrizen mit unabhängigen Bildern **und** unabhängigen Kernformen hätten eine invertierbare Summe). Im ersten Fall sitzt der ursprüngliche Pencil in einem \(2\times2\)-Block und dessen Determinante hat eine projektive Nullstelle; im zweiten Fall wird ein fester rechter Vektor in die feste Gerade geschickt, und dieser lineare Skalar hat eine Nullstelle. Beides widerspricht Rang zwei. \(\dim\mathscr D/H=0\) ist ebenfalls ausgeschlossen: Dann wäre H fest binär, alle seine Abbildungen würden auf \(\Omega\) die beiden binären Spalten passend mit demselben Skalar abbilden, und die lineare Relation widerspräche \(\Theta\). Also \(\dim\mathscr D=5\).

**Kleine Restbedingung in diesem Fünferfall.** Der rohe Fehleroperator ist die homogene binäre Quadratik \(M(s,t):\mathscr D\to(U_{\rm bin})^3\), \(T\mapsto A v\times T(\beta^\top J_2v)\). Die Koeffizienten liegen in \(U_{\rm bin}\), denn für generisches \(v\) gehört der Fehler nach Rückskalierung zu dessen Körpererweiterung. \(M\) hat Rang eins, also \(M=F(s,t)G(s,t)^\top\) mit homogenen binären Polynomvektoren: Wähle eine primitive Spalte (ggT herausziehen), dann ist jede weitere Spalte ein polynomiales Vielfaches davon. Der rechte Faktor braucht positiven Grad, sonst wäre \(H=\ker M\) fest und die lineare Relation würde wieder \(\Theta\) widersprechen. Also hat \(F\) Grad null oder eins. Wähle eine binäre Basis von \(U_{\rm bin}\) und die so entstehenden Zeilensignaturen \(c\in\mathbb F_2^2\) auf \(\Omega\). Für eine Signatur \(c\ne0\) ist der zugehörige Vektor \(F_c(v)\) nichtnull (das Fehlerbild hat Komponentenrang zwei) und senkrecht zu \(A_t v\) an jeder Stelle \(t\) dieser Signatur.

- Konstantes oder linear skalares \(F_c\): Alle Rahmen dieser Signatur liegen auf einer festen binären Fano-Geraden. Ist \(F\) insgesamt konstant, liegen alle Normalen der Nichtnullsignaturen in einer Zweiebene. Die zwölf unabhängigen Normalenspalten brauchen dann **mindestens vier Stellen der Nullsignatur**.
- \(F_c=s f_0+t f_1\) mit unabhängigen binären \(f_0,f_1\): Es bleiben **genau vier** mögliche geordnete binäre Linksrahmen für diese Signatur vor den anderen Filtern. \(F_c(v)\cdot A_t v=0\) verlangt für \(A_t=(a|b)\) \(f_0\cdot a=f_1\cdot b=0,\ f_1\cdot a=f_0\cdot b\). Der gemeinsame Wert muss 1 sein, sonst lägen beide Spalten im selben eindimensionalen Kern. Die zwei unabhängigen Vorgaben lassen je Spalte zwei Möglichkeiten.

**Der nächste E₁₁-Übergang liefert hier nichts automatisch.** Der Raum der Antisymmetriebedingungen auf Y hat Dimension \(3\dim J-\dim S_Y=36-21=15\). Drei Spalten aus \(\mathscr D\) haben ebenfalls Dimension 15; kein positiver Dimensionsüberschuss erzwingt die symmetrische Matrix. In Astra/E₁₁ war die Gegenseite \(33-19=14\).

**Hergeleitet / nachgerechnet: isolierte Rechtsformen.** „Bei \(P\) isoliert“ heißt: Eine feste binäre Rechtsform annulliert beide rohen rechten Zeilen aller Y-Stellen außerhalb \(P\). Für eine nichtnullige isolierte Form ergeben zwei unabhängige Außenformen \(X,Y\) mit \(X(P)=Y(P)=0\) zwei unabhängige Multiplikate in \(U\) (K35a). Also ist sie nur bei \(u=2\) möglich. Die beiden binären Polynome \((xJ,yJ)\) der projizierten Terme haben alle Koeffizientenspalten in der **rohen** binären U-Ebene: Im bewegten Rahmen liegt der Vektor der Werte in \(U\), und Rückskalierung mit den linken Zeilennormalisierungen macht ihn zu einem binären Polynomauswertungsvektor. Der ursprüngliche Ausgabekern ist binär; transzendentes Auswerten erlaubt, jeden der drei Koeffizienten separat zurückzunehmen. Somit leben die Muster der Terme in einem höchstens zweidimensionalen binären Raum. Für eine isolierte Form und zwei Außenrichtungen bleiben von 651 Musterebenen 21 mit beiden Zielscheiben, in zwei Bahnen (Repräsentanten im Anhang).

Für zwei unabhängige isolierte Formen projiziere jede der beiden Rechtskoordinaten separat auf die zwei Außenformen, die ihren Punkt annullieren. Der ganze Y-Beitrag ist dann null. Sind die Punkte gleich, sind die Rohmuster \((xJ,yJ,xK,yK)\), sonst nach binärem Außenwechsel \((xJ,yJ,xK,zK)\). Beide Fälle verlangen vier unabhängige Zielscheiben in zwei 8-Bit-Blöcken. Alle zwölf Koeffizientenspalten des Vierermusters liegen wieder **in derselben** U-Ebene. Der Prüfer gruppiert sämtliche projizierten Rang-zwei-Linksprodukte nach diesen Mustern und erlaubt pro Musterebene alle Produkttypen gleichzeitig. Keine der 17 259 bzw. 79 052 Ebenen mit zwei realisierbaren unabhängigen Mustern überlebt; Rang-eins-Muster sind darin enthalten. Das lässt höchstens eine nichtnullige isolierte binäre Form zu, schließt aber den Punkt-freien Fall oder den Fall einer einzigen Form nicht aus.

## 5. \((12,23)\): ein eigenes Hindernis statt künstlicher E₁₁-Analogie

**Hergeleitet.** Hier \(J=HP_1,\ S=HP_2,\ C=HP_3\). Es gibt keine lineare H-Relation. Der H-Kern in Grad zwei besteht aus einer einzigen Quadrik \(Q\), der kubische Kern ist \(P_1 Q\) (Dimension drei). \(Q\) hat keinen linearen gemeinsamen Faktor; sonst würde K35a eine lineare H-Relation ergeben. Daher hat \(S\) keinen linearen Annullator: \(E F=L Q\) impliziert nach Reduktion mod \(E\) \(E\mid L\). Diese Ableitungen gelten auch über einem Erweiterungskörper.

**Hergeleitet: Ausschluss bei \(\ell_0=0,\ u\le1\), und allgemeiner bei festem H und \(\ell_0=0\).** Für \(u\le1\) erzwingen die Fehleridentitäten erst \(u(h)=0\), dann \(w(h)=0\). Damit senden die H-Abbildungen beide rohen Rechtszeilen auf Y in die zugehörigen Punktlinien. Umgekehrt gehört jede solche feste Abbildung zu H: Ihr Kreuzfehler liegt in \(U^3\) und hat eine lineare Syzygie, also verschwindet er. Somit ist H die Körpererweiterung eines binären Abbildungsraums (bei \(u=2\) kann man das als Zusatzannahme nehmen: \(\mathscr D_F=H\)). Nutze seine zwölf unabhängigen Koordinatenformen als binäre Rechtskoordinaten \(W\simeq\mathbb F_2^3\otimes\mathbb F_2^4\). Für jeden \(\Omega\)-Term erzwingt der polynomiale Vergleich von \(A v\times T(\beta^\top J_2v)=0\), dass die beiden Rechtszeilen in diesen Koordinaten \(b_0\otimes h,\ a_0\otimes h\) sind, mit derselben binären H-Auswertung \(h\). Hier sind \(a_0,b_0\) wieder die rohen linken Spalten. Auf Y liegen beide Rechtszeilen in \(P\otimes\mathbb F_2^4\).

Daher liegen alle drei Pfadkanäle in \(E=\mathrm{Sym}^{2}(\mathbb F_2^3)\otimes\mathbb F_2^4\), wobei \(\mathrm{Sym}^2\) hier der **Raum symmetrischer Matrizen** ist, Dimension sechs. Die Summe der drei Kanäle auf \(\Omega\) ist \((a_0b_0^\top+b_0a_0^\top)\otimes h\) und spannt die ganze 12-dimensionale Null-Diagonal-Schicht \(E_{\rm alt}\) auf (die zwölf Normalenspalten). Sei \(B\subset E\) der binäre generische Y-Pfadzielraum aus (1), Dimension \(23-u\). Seine Diagonalprojektion hat Rang zwölf: Eine Relation an der Diagonale würde, weil auf Y \(P_i^2=P_i\), dieselbe lineare Relation zwischen den zwölf Koordinatenformen auf den generischen q-Zeilen ergeben, bis auf je einen Nichtnullfaktor. Das widerspricht \(J\to J_Y\) injektiv und \(k_H=12\). Also ist \(\dim(E_{\rm alt}\bmod B)=12-((23-u)-12)=1+u\). Die Summe der drei Pfadkanäle schickt \(K_Y\) nach \(B\); modulo \(B\) können alle \(\Omega\)-Pfade nur \(u=\dim(K/K_Y)\) Richtungen liefern. Widerspruch.

**Hergeleitet: zusätzlicher Randfilter für \(u=0\).** Mit \(\delta=1-d_\Omega\) ist für die H-Auswertungsräume \(D_P\) in diesem Zweig \(\sum\dim D_P=23+\delta\), \(\dim\bigcap D_P=\delta\); das folgt aus kubischer Punkttrennung und der einen quadratischen Summenrelation. Die Fano-Werte von \(Q\) bilden die einzige Relation in \(\oplus_P D_P^\perp\xrightarrow{\sum}F^4\). Ihre nichtnulligen Werte sind ein minimal abhängiger Satz mit höchstens \(5-\delta\) Punkten. Zweierstütze ergäbe ein skalares Produkt zweier binärer Geradenformen mal einer festen H-Richtung (jede Zweierstütze ist ein solches quadratisches Produkt); das widerspricht K35a. Die Stütze trifft jede Fano-Gerade: Verschwindet sie auf deren drei Punkten, verschwindet die Einschränkung der Quadrik identisch auf der Geraden, also liegt ein verbotener linearer Faktor vor. Insbesondere ist eine Dreierstütze zwingend eine Fano-Gerade. Das filtert den verbleibenden \(u=0,\ell_0>0\)-Fall, macht H aber nicht konstant.

**Abbruchstelle.** Bei \(k_H=12,\ell_0>0\) sind die ersten Fehler nicht notwendig auf \(\Omega\) getragen; damit fehlen die feste H-Basis und/oder der Pfadzerfall (1). Bei \(k_H=12,u=2\) trägt (1), aber H muss sich im größeren festen Raum bewegen. Dort kann keine lineare Frobenius-Relation die drei Rechtsformen von E₁₁ liefern. Bei \(k_H=11\) bleiben die in §§3–4 ausdrücklich angegebenen Komplement- und Quadratkopplungen. Der Prüfer bearbeitet nur die kleinen binären Projektionen und den Fano-Auswertungsrang, nicht Astras vollständigen 59-Term-Resttest.

## Anhang: ausgeführter Python-Prüfer

Standardbibliothek. Ausgabe: Fano-Ränge 6 und 7; ein Punkt 651 Ebenen, 21 Treffer (Bahngrößen 3 und 18); zwei Formen: 0 Treffer, maximal 2 bzw. 3 der vier Zielscheiben.



```python
#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, product

def span(vectors):
    values = {0}
    for v in vectors:
        values |= {v ^ w for w in values}
    return values

def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            i = v.bit_length() - 1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)

def mul(x, y):
    return (y if x & 1 else 0) ^ ((y << 1) if x & 2 else 0)

def block(X, Y, J):
    a = X | (Y << 2)
    beta = (J >> 1) | ((J & 1) << 1)   # J(v) is beta evaluated at J2 v
    return sum(beta << (2*i) for i in range(4) if (a >> i) & 1)

def linear_change(p, a, b):
    return (mul(a,a) if p & 1 else 0) ^ (mul(a,b) if p & 2 else 0) ^ (mul(b,b) if p & 4 else 0)

def transform_pattern(p, a, b, c, d):
    x, y = linear_change(p & 7, a, b), linear_change(p >> 3, a, b)
    v = [0, x, y, x ^ y]
    return v[c] | (v[d] << 3)

def one_point():
    terms = [set() for _ in range(64)]
    for X,Y,J in product(range(4),range(4),range(1,4)):
        if X or Y:
            terms[mul(X,J)|(mul(Y,J)<<3)].add(block(X,Y,J))
    planes = {tuple(sorted((p,q,p^q))) for p,q in combinations(range(1,64),2)}
    good = set()
    for P in planes:
        S = span(set().union(*(terms[p] for p in P)))
        if {9,144} <= S:
            good.add(P)
    todo, classes = set(good), []
    pairs = list(combinations(range(1,4),2))
    changes = pairs + [p[::-1] for p in pairs]
    while todo:
        seed = min(todo)
        orb = {tuple(sorted(transform_pattern(p,a,b,c,d) for p in seed))
               for a,b in changes for c,d in changes}
        assert orb <= todo
        todo -= orb
        classes.append((seed,len(orb)))
    assert len(planes)==651 and classes==[((2,16,18),3),((2,24,26),18)]
    print("Ein Punkt", len(planes), len(good), classes)

def two_points(same):
    terms = {}
    for X,Y,Z,J,K in product(range(4),repeat=5):
        if len({X,Y,Z}-{0})<2: continue  # Omega: full raw left rank two
        V=Y if same else Z
        p = mul(X,J)|(mul(Y,J)<<3)|(mul(X,K)<<6)|(mul(V,K)<<9)
        t = block(X,Y,J)|(block(X,V,K)<<8)
        if t:
            assert p
            terms.setdefault(p,set()).add(t)
    planes = {tuple(sorted((p,q,p^q))) for p,q in combinations(terms,2)}
    targets = {9,144,9<<8,144<<8}
    best = 0
    for P in planes:
        S = span(set().union(*(terms.get(p,set()) for p in P)))
        best = max(best,len(targets&S))
        assert not targets <= S
    # Covers patterns of rank one as well: every realized nonzero pattern
    # belongs to some enumerated plane, since there is more than one such pattern.
    assert (len(terms),len(planes),best)==((198,17259,2) if same else (429,79052,3))
    print("Zwei Formen, gleicher Punkt",same,len(terms),len(planes),best)

def fano():
    def row(p, ds):
        return sum(1<<j for j,es in enumerate(ds)
                   if all(e==0 or (p>>i)&1 for i,e in enumerate(es)))
    for d,want in [(2,6),(3,7)]:
        mon=[(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
        vals=[row(p,mon) for p in range(1,8)]
        assert rank(vals)==want
        if d==2:
            assert all(rank(s)==6 for s in combinations(vals,6))
            for X,Y in combinations(range(1,8),2):
                support={p for p in range(1,8)
                         if (p&X).bit_count()%2 and (p&Y).bit_count()%2}
                assert len(support)==2
            assert len({tuple(p for p in range(1,8)
                              if (p&X).bit_count()%2 and (p&Y).bit_count()%2)
                        for X,Y in combinations(range(1,8),2)})==21
    print("Fano: Grad 2 Rang 6, Grad 3 Rang 7; alle Zweierstützen spalten")

if __name__=="__main__":
    fano()
    one_point()
    two_points(True)
    two_points(False)
```
