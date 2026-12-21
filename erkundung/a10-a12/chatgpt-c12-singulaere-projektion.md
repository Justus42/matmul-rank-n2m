Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über \(\mathbf F_2\): singuläre Projektionen und die verbleibenden Fehlerzweige

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). [`main` bei `cbc552a`](https://github.com/Justus42/matmul-rank-n2m/commit/cbc552a25dc0ec34065debba8f30754d07726986); nur gelesen.

| Opus-Nr. | Eingang / Ergebnis | Belegart |
|---|---|---|
| 3 | Astra `#1796`: höchstens 10 von 17 Ω-Stellen. | übernommen; Gegenlesung im Register noch nicht eingetragen |
| 4 | Der Fünferfall ohne linearen Annullator fällt, in **beiden** Fällen des gemeinsamen rechten Kerns. | hergeleitet / nachgerechnet |
| 5 | Ohne linearen Annullator **in \(U\)** greift derselbe Ausschluss, auch wenn \(S\) einen hat. Mit Annullator genügt es, gemischte Syzygien auszuschließen. | hergeleitet; die bewegliche Ausnahme bleibt |
| 6 | Ohne linearen Annullator von \(U\) fällt der Fünferfall. Mit Annullator muss \(R=(D,E,0,0)\) gelten, und dieselbe gemischte Ausnahme wie bei Nr. 5 bleibt. | hergeleitet / nachgerechnet |
| 1, 2, 8 | Ein gemeinsamer binärer Kern der beiden Fehleroperatoren hat Dimension genau 3. | hergeleitet; kein Ausschluss |
| 7 | Derselbe Kern in Dimension 3, außer möglicherweise wenn \(R\) Rang 2 hat und \(Q\) in dessen konstantem Zweierraum liegt. | hergeleitet; kein Ausschluss |

**Ergebnis:** C₁₂ insgesamt nicht ausgeschlossen. Die beiden projektiven Ausschlüsse sind eine Übertragung von Astras Test, bedingt auf die übernommenen Struktureingänge. Sie betreffen **nicht** die Zweige mit tatsächlich annullierbarem \(U\) oder die vier Zweige mit \(\ell_0>0\). Es bleibt \(59\le R_{\mathbf F_2}(\langle3,2,12\rangle)\le60\).

## 1. Was von Astra übernommen wird

**Übernommen.** `erkundung/a10-a12/codex-astra-c12-rest3.md` §§1–2: für \(u=2\) 42 Y- und 17 Ω-Stellen, ein nach Punkten und Farben direkter Y-Pfadraum \(B_1\times B_2\times B_3\) mit \(\dim B=21,\ B=B_1+B_2+B_3\), und der zusätzliche Produktkanal \(a\otimes p\) modulo \(B\). Die Signaturen haben Rang 2; auf ihrem Kern muss der zusätzliche Kanal modulo \(B\) surjektiv sein. Die Gleichungen für aktive und inaktive Stellen, Projektion entlang \(\ker M\) und der lineare Pfadtest sind wie bei Astra. Für die Voraussetzungen bei Nr. 4–6 siehe `opus-moonshot-c12.md` §§1, 3, `antigravity-c12-reste.md` §§4.1–4.3 und `chatgpt-c12-f2-e11-hebel.md` §4. Insbesondere sei im betrachteten Fünferfall der primitive Fehler vom Grad 0 oder 1, und \(H\subset\mathscr D_F\) der Kern des generischen Koeffizientenfunktionals \(c(v)\). Es wird keine Vollständigkeit des Astra-Lifts für singuläre Fälle vorausgesetzt: Wir nutzen nur seine **notwendigen** projizierten Tests.

**Hergeleitet.** Dass im L=21-Annullatorfall von Nr. 5 \(U\) selbst keinen Annullator besitzt, reicht für das Fünferargument: Damit hat jedes Nichtnullbild von \(\mathscr D_F/H\) Rang 2. Die Analyse des annihilierenden Außenpunkts außerhalb der Komplementgeraden \(D=0\) aus Dots §4 benutzt weiterhin nur die Beschreibung der J-Syzygien: Außerhalb \(D(d)=0\) und \(R(d)=0\) muss \(d\) binär sein und eine isolierte Rechtsform tragen. Daher kann ein zweidimensionales, überall rangzweies Büschel wie in Dots §4 nicht vorkommen (sein annihilierender Punkt müsste konstant oder ganz auf \(D=0\) liegen). \(\dim\mathscr D/H=0\) widerspricht wie dort der linearen H-Relation. Das ersetzt „kein Annullator in \(S\)“ genau an der Stelle, an der der Beweis Rang 2 verlangt. Für L=20 ist der analoge Fünferfall bereits von Helium §4.3 abgedeckt.

## 2. Zwei vollständige projizierte Tests für \(k_H=11\)

**Hergeleitet.** Sei \(X\) der rechte Raum der Dimension 12, \(\Lambda=\mathscr D^*\), und \(\Xi:X\to V\otimes\Lambda\) die gemeinsame Auswertung. Der gemeinsame Kern von \(\mathscr D\) hat Dimension \(j\le1\), weil der gemeinsame generische Kern von \(H\) Dimension \(12-k_H=1\) hat. Wir behandeln \(j=0\) und \(j=1\) getrennt. Schreibe
\[
 a_0=3+j,\qquad
 M:\Lambda\longrightarrow\operatorname{Mat}_{a_0\times3}(\mathbf F_2),\qquad D=\operatorname{im}M,\quad h=\dim D.
\]
Die \(a_0=15-\dim\Xi(X)\) Gleichungen definieren \(\Xi(X)\). Die Kontraktion \(V\otimes D\to \mathbf F_2^{a_0}\) ist surjektiv und der projizierte rechte Raum hat Dimension \(3h-a_0\). Auf dem \(H\)-Annullator erscheint \(\{P\otimes c(v):M(c(v))P=0\}\) im Bild von \(\Xi\). Da der gemeinsame H-Kern Dimension 1 hat, folgt
\[
 \operatorname{rk}_{\mathbf F_2(v)}M(c(v))=
 \begin{cases}2,&j=0,\\3,&j=1.\end{cases}
\]
Dies ist der Ersatz für Astras reguläre \(3\times3\)-Determinante. Der \(3\times3\)-Test verlangt identisch verschwindende Determinante und mindestens eine nichtverschwindende Kreuzspalte (ein \(2\times2\)-Minor). Der \(4\times3\)-Test verlangt mindestens einen nichtverschwindenden maximalen Minor. Alle Polynome werden durch Koeffizientenvergleich geprüft.

**Hergeleitet.** Für \(D_P=\{m\in D:mP=0\}\) müssen die reinen Punkte den projizierten rechten Raum erzeugen. Falls \(j=1\), kann beim Wechsel \(\Xi\) insgesamt höchstens **eine** Dimension aus den Punkt-Farbräumen verschwinden: Es ist die gleiche binäre Kernlinie, und nach Fable `fable-c12-neuer-ansatz.md`, (B4), darf ein rechter Nichtnullwert in höchstens einem \(W_{P,c}\) vorkommen. Darum muss
\[
 \sum_P(5-h+\dim D_P)\ge21-j.
\]
Sei \(F\) Astras freier projizierter Raum (die Y-Basis und alle inaktiven Zusatzkoordinaten). Nach Projektion bleibt der Zusatzkanal auf dem Signaturkern surjektiv. Der Sollrang im Test ist also \(2+9h-3a_0-\dim F\). Die Signatur darf nach der Rechtsprojektion **nicht** durch die neu sichtbare Fehlerspalte ersetzt werden; der Prüfer behält Astras ursprüngliche Labels. Bei \(j=0\) bleibt Astras Bahnenaufzählung erhalten; beim zweiten Durchgang werden je Matrixraum die aktiven Lösungen und die lineare Abhängigkeit ihrer Pfadklassen getestet, nicht die tatsächlichen Y-Belegungen gesucht.

**Hergeleitet.** Für \(a_0=4\) folgt aus der Punktsumme \(\sum_P\operatorname{rk}(D\to\mathbf F_2^4,\ m\mapsto mP)\le15\). Somit haben mindestens zwei verschiedene Punkte Bildrang höchstens zwei. Setze sie per GL₃ auf \(e_0,e_1\) und erweitere ihre Bilder zu zwei Ebenen in \(\mathbf F_2^4\). Die beiden Ebenen schneiden sich in Dimension 0, 1 oder 2. Damit sitzt \(D\) in einem der drei expliziten acht-dimensionalen Räume mit Spaltendimensionen \(2,2,4\). Der Prüfer zählt in diesen Räumen in Zeilenstufenform auf. Er identifiziert unter dem Stabilisator der beiden Ebenen links und unter dem Addieren der ersten zwei Spalten an die dritte rechts. Bahnen zwischen den drei Wahlen brauchen nicht identifiziert zu werden. Die verwendeten Punkt- und Zusatzkanalbedingungen sind unter diesen Änderungen invariant. Dimension \(h=1\) ist in beiden Varianten unmöglich: Bei \(a_0=4\) kann eine einzelne Matrix zusammen mit \(V\) die vier Gleichungen nicht surjektiv erzeugen; bei \(a_0=3\) wäre \(X'=0\), und \(\Xi(X)\) würde nur \(\ker M\) benutzen, im Widerspruch dazu, dass \(\mathscr D\) fünf unabhängige Abbildungen enthält.

**Nachgerechnet.** Anhang `search.cpp` und `search4orb.cpp`, abgeleitet vom Astra-Original (`codex-astra-c12-rest3/search.cpp`). Das Skript `run.sh` kompiliert und wiederholt beide Läufe. Die Spalte „linear“ zählt Signatur-Konfigurationen, die zusätzlich zum Vortest alle projizierten Pfadklassen gleichzeitig koppeln.

| \(a_0\) | Grad | Koeffiziententupel | mit Signaturebene | nach Rang | linear |
|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 19.705 | 137.935 | 840 | **0** |
| 3 | 1 | 1.713 | 1.067.199 | 432 | **0** |
| 4 | 0 | 349.205 | 2.444.435 | 468 | **0** |
| 4 | 1 | 33.933 | 21.140.259 | 2.208 | **0** |

Dies schließt Nr. 4 und den Fünferteil Nr. 6 aus, in beiden gemeinsamen Kernfällen. In Nr. 5 deckt es die Fälle ab, in denen \(S\) einen Annullator hat, \(U\) aber keinen. Anders als bei Astra Nr. 3 ist keine anschließende Hebung der überlebenden Räume erforderlich.

## 3. Was bei annullierbarem \(U\) tatsächlich fehlt

**Übernommen / hergeleitet.** Bei Nr. 5 (L=21) liefert Helium §4.2 den binären Annullator \(D\), und \(R=(D,E,0,0)\) für unabhängige Formen \(D,E\). **Die gleiche Form von \(R\) folgt in Nr. 6, sobald ein \(f\ne0\) in \(U\) linear annullierbar ist:** Sei \(Df=0\), \(f=F(a)\) mit \(F\) einer H-wertigen Quadrik. Für den folgenden algebraischen Schluss wird \(D\) nicht als binär vorausgesetzt. Der kubische Kern bei L=20 liefert \(DF=BR+LQ\). Wenn \(D\mid L\), folgt \(f=0\): \(R\bmod D\ne0\), also \(D\mid B\), und man kann \(D\) formal kürzen. Hat \(R\bmod D\) Komponentenrang mindestens zwei, so ist sein linearer ggT trivial. Aus \(BR+LQ=0\bmod D\) folgt dann \(L\mid B\bmod D\), also \(Q-MR=D\mathcal H\) mit linearer \(\mathcal H\). Nach Auswertung wäre \(D\mathcal H(a)=0\) in \(J\); K35a erzwingt \(\mathcal H(a)=0\), somit \(\mathcal H\in FR\) und \(Q\in P_1R\), Widerspruch. Daher muss \(R\) Rang zwei haben und \(D\) im Komponentenspann liegen. **Für den Fall L=20 beanspruche ich dadurch nicht, dass \(D\) binär ist.** Diese Zusatzfrage bleibt vom algebraischen Schluss getrennt.

**Hergeleitet (bedingter Ausschluss).** Wo \(D\) binär ist, sei \(G=U_F\) aus der Frobenius-Relation, ohne linearen Annullator, und \(U=\langle f,G\rangle\). Wenn es keine gemischte Syzygie \(L G+M f=0\) mit \(L\ne0\) gibt, sind alle ersten Fehlervektoren Vielfache von \(D f\) als Vektor der drei Koeffizienten von \(D\). Für die zweiten gilt dasselbe: sie liegen in \(U^3\), und ihr Produkt mit \(a\) ist das Produkt des ersten Fehlers mit \(b\), null, weil die beiden ursprünglichen Spalten an jeder Stelle im Träger von \(f\) in der **binären** Geraden \(D=0\) liegen. Auf Ω außerhalb dieser Geraden folgt aus verschwindenden beiden Fehlern \(p(h)=bh\). Aus der linearen H-Relation \(D(a)h_1+E(a)h_2=0\) folgt nach \(\pi\) dort \(D(b)h_1+E(b)h_2=0\). Auf Ω **in** der Geraden gilt dies ebenfalls: \(D(b)=0\) und \(E(a)\ne0\) im bewegten Rahmen erzwingen \(h_2=0\). Auf Y gilt es wegen \(b=b_0a\). So wäre die Relation im Kern von \(\Theta\).

**Hergeleitet (Grenze, keine Fallstreichung).** Für \(R=(D,E)\) gilt \(G=D(D+E)h_1=E(D+E)h_2\). Eine gemischte Syzygie würde \(D L G=0\) erzwingen. Wenn alle vier Geraden \(D,E,D+E,L\) fest binär wären (in genau dieser gemeinsamen Normierung), lägen die sechs Normalenspalten zu \(h_1,h_2\) in einem Spann vom Rang höchstens fünf: Die drei besonderen Geraden \(D,E,D+E\) liefern je höchstens eins, \(L\) höchstens zwei. Das ist **nicht** der allgemeine Fall. Eine bewegliche Gerade kann im generischen Rahmen mehr als eine binäre Normalenklasse treffen. Die vorläufige Zählung „höchstens fünf“ darf hier nicht ohne die feste Binarität verwendet werden. Dies ist der konkrete restliche Annullator-Test.

**Nachgerechnet.** Dieser Einwand ist nicht nur formal. Für \(D=X_0, E=zX_2, L=X_1\) liefern die sechs binären Rahmen \((a,b,N)=(1,2,4),(1,4,2),(1,5,2),(2,4,1),(4,3,3),(6,1,6)\) (Dreiervektoren als Bitmasken) bereits Normalenrang sechs. An jeder Stelle erfüllt \(X=a+zb\) die notwendige Bedingung \(DEL(D+E)(X)=0\); die sechs Zeilen \(N\otimes(E(X),D(X))\) haben symbolisch eine nichtnullige Determinante in \(\mathbf F_2[z]\). `beweglich-exakt.py` prüft das ohne Spezialisierung. Das ist nur ein Zeuge für das Normalenmodell, keine Realisierung der gemischten Syzygie oder der Brent-Gleichungen. Eine Verbesserung muss zusätzliche Bedingungen verwenden.

## 4. Die Reste mit \(\ell_0>0\)

**Übernommen.** `antigravity-c12-reste.md` §§2–3, 5.2–5.3 und `opus-moonshot-c12.md` Tabelle: Nr. 1/2 haben \((k_H,L)=(12,23)\), Nr. 7 hat \((11,20)\), Nr. 8 hat \((11,21)\) und \(f\notin HP_2\). In den vier Fällen ist \(\dim\mathcal L=2\); der erste Fehler auf \(H\) ist nicht identisch null. In Nr. 2, 7, 8 ist \(\dim U=1\) und \(U\) nicht linear annullierbar. In Nr. 1 ist \(U=0\).

**Hergeleitet.** In Nr. 1/2 ist der Raum der linearen Syzygien eines Basispaares \(f_1,f_2\) von \(\mathcal L\) höchstens eindimensional. In der H-wertigen Darstellung ergibt jede Syzygie \(D_iF_1+E_iF_2=L_iQ\), da der kubische Kern \(P_1Q\) ist. Ein nichtverschwindender Determinant \(D_1E_2-D_2E_1\) würde \(F_1\) als rationales Vielfaches der primitiven Quadrik \(Q\) ausdrücken; wegen Primitivität und gleichen Grades ist der Faktor konstant, also \(f_1=0\). Bei verschwindender Determinante sind die Paare proportional; \(D_1,E_1\) sind unabhängig (sonst hätte \(S\) einen linearen Annullator) und daher teilerfremd, sodass der Faktor konstant ist. In Nr. 8 ist der Koeffizient von \(f\) in jeder Syzygie proportional zur Komplementform \(D\), denn modulo \(HP_3\) muss er das Produkt \(D P_1\) treffen. Differenz zweier Syzygien mit gleichem \(f\)-Koeffizienten wäre ein Annullator von \(U_F\); also auch dort genau eine Richtung. Der erste Fehler ist folglich vom Rang eins auf \(H\). Ist er null auf \(h\), dann ist der zweite Fehler in \(U^3\) und \(a\)-orthogonal, also ebenfalls null. Somit \(\dim K_{uw}=3\) in Nr. 1, 2, 8.

**Hergeleitet.** In Nr. 7 liefert die gleiche Elimination modulo \(R\) einen eindeutigen Syzygierang, sobald \(\bar Q,\bar Q_F\) im rationalen Quotienten modulo \(R\) unabhängig sind. Bei \(\operatorname{rk}R\ge3\) kann man \(R\) durch Basiswechsel der Koeffizienten auf \((X_0,X_1,X_2,0)\) bringen; \(R\wedge Q_F\) hat dann trivialen ggT (die drei Fano-Kubiken). Rationale Abhängigkeit würde \(Q=cQ_F+LR\) erzwingen; aus \(Q\notin P_1R\) wäre \(c\ne0\), im Widerspruch zum Nichtverschwinden von \(U_F\). Bei Rang 2 bleibt als Ausnahme gerade der Fall, dass \(Q\) im konstanten Komponentenzweierraum von \(R\) liegt. Außerhalb dieser Ausnahme folgt wie oben \(\dim K_{uw}=3\).

**Hergeleitet.** In den damit erfassten Fällen ist \(K_{uw}\) genau der skalare Lift des binären Raums \(\mathscr D\) der Abbildungen, die beide ursprünglichen rechten Zeilen jedes Y-Terms zum Punkt \(P\) schicken: Für \(h\in K_{uw}\) sind sowohl \(T_h(q)\) als auch \(T_h(p)\) auf Y parallel zu \(P\); der innere Basiswechsel ist invertierbar. Umgekehrt ist \(a\times T(q)\) für binäres \(T\in\mathscr D\) im generischen Rahmen eine Syzygie in \(U^3\), also null. Weil der rohe Ausdruck ein Polynom in der inneren Richtung ist und bei einer transzendenten Richtung verschwindet, verschwinden beide Fehlerkoeffizienten identisch. Die neun Koordinatenformen von \(\mathscr D\) sind unabhängig: bei \(k_H=12\) direkt, bei \(k_H=11\) kann die einzige lineare H-Relation nicht vollständig in \(K_{uw}\) liegen (Anwenden von \(\pi\) ergäbe den \(\Theta\)-Widerspruch).

**Hergeleitet.** Eine weitere allgemeine Schranke im Pfadmodell von Fables §6 ist \(\delta_Y\le2\ell_0\). Falls \(d_Y=\dim V_Y\) und \(D_c^Y\) die drei projizierten Kanalräume sind, geben die unabhängigen Y-Zeilen der drei Nullfarben \(\sum_c\dim D_c^Y\le3d_Y-|Y|=d_Y+\ell_0\). Die Summe der drei Kanalräume nach Identifikation der Kanäle ist \(E_Y^+\), denn jede rechte Zeile ist eine Kombination der beiden nichtverschwindenden Pfadwerte der betreffenden Y-Stelle. Zusammen mit \(\dim E_Y=|Y|-d_Y=d_Y-\ell_0\) folgt die behauptete Schranke. Das beweist nicht Fables stärkere Vermutung \(\delta_Y\le\ell_0\).

**Fehlender Schluss.** Für Nr. 1, 2, 7, 8 ist der binäre 9-Koordinaten-Teil jetzt greifbar, der Fehlerkanal des vierten H-Generators aber nicht eliminiert. Der Astra-Test darf nicht auf diese Fälle angewandt werden: Die Y-Pfade sind dort gerade **kein** direktes Produkt dreier Farbräume. Zusammen mit der gemischten Annullator-Ausnahme aus §3 ist dies der verbleibende Rest, nicht ein Ausschluss aller C₁₂-Daten.

