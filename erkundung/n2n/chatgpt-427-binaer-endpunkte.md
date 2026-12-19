Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres ⟨4,2,7⟩: Endpunkträume, Rückkehr und ungekürztes Brent

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Von 14 nach der ersten Übergabe noch offenen binären Zuständen fallen weitere fünf durch den quadratischen Frobenius-Rang. | hergeleitet | Gegenlesung der Profilzuordnung und der fünf Ausschlüsse |
| Im Zustand \((6,9,15,0,1)\) zerfällt der 16-dimensionale Produktraum direkt in die drei Endpunkträume. Kein Endpunkt hat Rang ≤4. | hergeleitet | Gegenlesung insbesondere der linearen Schnitte und der Rang-4-Fälle |
| In diesem Zustand bleibt nur \((5,5,6)\), bis auf Vertauschung. Je zwei rechte Träger spannen den vollen Siebenerraum; die beiden Fünferträger schneiden sich in Dimension drei. | hergeleitet | Kopplung aller linken und rechten Daten im Resttripel |
| Die rechten Basismuster der beiden Fünferträger reduzieren sich bis auf Basiswechsel und Vertauschungen auf **816** Muster, davon **716** nach dem Zweierquotienten-Filter. | gerechnet, vollständige Enumeration dieser Muster | Linke Faktoren und Sechserraum ergänzen; noch kein Test über alle Tripel |
| Für ein festes Tripel entscheidet der Rang der zugelassenen Zeilen mit ungekürztem Kreuzterm: Rang 44 liefert einen 44er, Rang <44 verwirft das Tripel. | hergeleitet | Anwendung auf alle zulässigen Räume, nicht bloß auf die rechten Muster |
| Insgesamt bleiben **neun** binäre Ausgangszustände; weder Rang 44 noch Rang 45 ist bewiesen. | offen | Den Gleichheitszustand und die acht anderen Zustände abschließen |

**übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: `ca590595a2ba8933b6e4a3106832556176aee4b0`. Dies ist die Ergänzung zu `chatgpt-427-binaer-frobenius.md`; keine Repo-Änderung. Eingänge: [Opus-Schur-Gegenlesung §7](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/n2n/opus-gegenlesung-fable-schur.md), [Opus m6/m7 §7](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/n2n/opus-gegenlesung-4m-m6-m7.md), [Neon §2.2, Q10-Hülle](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/n2n/antigravity-rest-4m-m6-m7.md). Gegenlesung ist separat; alle neuen Ausschlüsse gelten nur über \(\mathbb F_2\), nicht über beliebigen Körpern der Charakteristik 2.

## 1. Von 14 auf neun

**hergeleitet.** Schreibe \(a(z)=A_0+zA_\infty,\ b(z)=B_0+zB_\infty\) für die binären Pencils in den 44 Termkoordinaten, punktweise multipliziert, und \(W\) für den Brent-Dekoder nach \(H=X\otimes Y\) (\(\dim X=4,\ \dim Y=7\)). Mit \(u=a(z)(x_0)\), der generischen invertierbaren Ankerkoordinate, sind \(\mathcal A=a(z)(X)/u\), \(\mathcal B=b(z)(Y)\), \(P=\mathcal A\mathcal B\). Der Frobenius-Dekoder \(W\operatorname{diag}(u^2)\) bildet \(\sum_i q_{x_i}^2\mathcal B\) isomorph auf \(H\) ab, bis auf den Skalar \(z^2+z\) und die quadrierte linke Basis. Dies folgt termweise aus \(a(z)(x)^{[2]}=a(z^2)(x^{[2]})\) und \(W(a(z^2)(x)b(z)(y))=(z^2+z)x\otimes y\). Die 28 Dimensionen liegen in \(\mathcal A P\).

**hergeleitet.** Bei \(l=\dim(P/\mathcal B)\), \(h=\operatorname{rk}H_{\rm Koszul}\) gilt \(\dim\mathcal A P\le7+4l-h\): modulo \(P\) multiplizieren drei zusätzliche Ankerformen drei Kopien von \(P/\mathcal B\), und die Koszul-Zeilen liegen durch Kommutativität im Kern. Für \(l=8,h=12\) ist die Obergrenze 27. Das schließt drei SAT2-Zustände \((5,8,12,0,2)\) und zwei SAT2-Zustände \((4,8,12,2,1)\) aus. Nach den elf Ausschlüssen der ersten Datei: \(25-11-5=9\).

**offen.** Rest: drei SAT2-Zustände \((5,9,13,0,2)\), mit \((\Delta,\gamma,\epsilon)=(2,0,2),(2,1,1),(2,2,0)\), und sechs Pakete: vier \((5,9,14,1,s)\), \(s=0,1\) jeweils mit \(\gamma=0,1\); \((6,9,15,0,1)\) mit konstantem Produktdual; \((6,9,14,0,1)\) mit \(\Delta=1\). Der Rest dieses Berichts bearbeitet nur \((6,9,15,0,1)\). Dort ist \(\dim\mathcal A P=28\) und der Frobenius-Dekoder auf dem ganzen Raum injektiv. Für einen Rückkehrvektor \(b_0=b(z)(y_0)\) gilt \(\dim\mathcal A b_0=4\); die 16 wiederholten Kubiken \(q_i^2q_j b_0\) sind unabhängig. Modulo ihres Bildes \(X^{[2]}\otimes E(X)\) bleiben genau die vier quadratfreien Kubiken zu testen. Das Endpunktargument unten hängt nicht von diesem Kubiktest ab.

## 2. Gleichheit und drei Endpunkte

**hergeleitet.** \(K=\ker W\) hat Dimension 16; \(M(z):H\to K\), \(x\otimes y\mapsto a(z)(x)b(z)(y)\), hat generisches Bild \(K\). Mit \(M_0,M_1,M_\infty\) bei \(0,1,\infty\) (\(\infty\) ist der quadratische Koeffizient) gilt \(M(z)=(1+z)M_0+zM_1+(z^2+z)M_\infty\). Der konstante Produktdual liefert den gemeinsamen Kern \(Q\subset H\) der Dimension 12. Die drei Endpunktbilder spannen \(K\). Für endliches \(z\notin\{0,1\}\) ist \(C(z)=a(z)(X)K\) 28-dimensional und
\[
S(z)=zM_\infty+N+M_0/z+M_1/(z+1)
\]
die inverse Sektion von \(W|_{C(z)}\). Dabei ist \(S(z)(x\otimes y)=a(z)(x)^2b(z)(y)/(z^2+z)\) auf den festen binären Basen, \(N=A_\infty\odot(B_0+B_\infty)\) in Tensorzeilen-Schreibweise. Der generische Ranghöchstwert 28 gilt über den Minoren auch bei Spezialisierung; \(WS(z)=1\) gibt Gleichheit, solange \(z^2+z\ne0\).

**hergeleitet.** Für zwei verschiedene nichtbinäre \(z,w\) spannen \(C(z)+C(w)\) stets \(L=A_0(X)K+A_\infty(X)K\). Die Differenz ihrer Sektionen hat Bild \(L\cap K\). Division durch \(z+w\) liefert \(M_\infty+M_0/(zw)+M_1/((z+1)(w+1))\). Der doppelte Punkt folgt durch Ableiten von \(a(z)(x)k=S(z)W(a(z)(x)k)\). Beliebige nichtnullte reziproke Koeffizienten entstehen aus den zwei Wurzeln mit vorgeschriebenem Produkt und vorgeschriebener Summe; sie sind weder 0 noch 1. Damit liegt das Bild jeder Kombination mit drei nichtnullten Koeffizienten in demselben \(L\cap K\) und ist gleich diesem. Variation der Koeffizienten zeigt \(L\cap K=K\). Insbesondere hat der Mischkoeffizient \(M_0+M_1+M_\infty\) Rang 16. Zwei statische Pencils desselben Nullendpunkts sind an einer Originalzeile unmöglich: Ihre dortige Mischkoeffizientenzeile wäre null, die generische Produktzeile aber nicht. Über dem algebraischen Abschluss ist die Determinante auf \(H/Q\) als Polynom der drei Koeffizienten ein Monom: Sie hat keine Nullstelle auf dem Torus.

**hergeleitet.** Tatsächlich sind die drei Räume direkt. Auf \(Z=H/Q\) betrachte die linearen Sektionen \(g_0+zg_\infty\), die von \(W(a(z)(x)k)\) modulo \(Q\) kommen. Aus dem Fehlen von Polen und eines quadratischen Koeffizienten in \(a(z)(x)k=S(z)W(a(z)(x)k)\) folgen
\[
M_0 g_0=0,\qquad M_1(g_0+g_\infty)=0,\qquad M_\infty g_\infty=0.
\]
Auf dem Raum aller Paare mit diesen Bedingungen ist Auswertung an einem nichtbinären \(z\) injektiv: Bei \(g_0=zg_\infty\) liegt \(g_\infty\) im gemeinsamen Nullraum der drei \(M_s\) auf \(Z\), also ist es null. Die tatsächlichen Sektionen werten generisch surjektiv aus, da \(C(z)=a(z)(X)K\). Der Paarraum hat also Dimension 16. Identifiziert man ihn durch eine solche Auswertung mit \(Z\), gehören die Kerne der drei Endpunktauswertungen zu drei verschiedenen Eigenwerten desselben linearen Büschels (bei \(\infty\) zum Eigenwert null); ihre Summe ist direkt. Jeder Kern hat mindestens \(\operatorname{rk}M_s\) Dimensionen. Die drei Ränge summieren sich wegen des gemeinsamen Bildes mindestens zu 16; folglich genau zu 16. Auch die **Zeilenräume** \(R_s\subset X^*\otimes Y^*\) der drei \(M_s\) summieren sich direkt zu \(R\).

**hergeleitet.** \(N(Q)\) ist eine feste 12-dimensionale Sektion von \(W\), getragen ausschließlich von beidseitig bewegten Termen. Termweise annullieren \(A\otimes B,\ C\otimes J,\ A\otimes J+C\otimes B\) den Kern \(Q\) (hier und unten \(A,C\) bzw. \(B,J\) sind die beiden Koeffizienten einer Originalzeile). Wenn entweder Pencil Rang ≤1 hat, annulliert schon \(C\otimes B\) den Kern. Also sind mindestens zwölf beidseitig bewegte Termkoordinaten nötig.

## 3. Rückkehr und die Endpunktränge

**hergeleitet.** Der konstante ein-dimensionale Rückkehrkern liefert die injektive Abbildung \(E:X\to Y\) aus Neon, \(b(z)(Ex)=\mu(z)a(z)(x)\) termweise. \(E\) kann binär gewählt werden: Die Symmetriebedingungen an \(a(z)(x)b(z)(Ey)\) sind binär-linear in \(E\); an einem generischen Anker bestimmt der eindimensionale Rückkehrkern \(E\) bis auf Skalar. Die lineare Lösungsgerade steigt daher nach \(\mathbb F_2\) ab. Auf links bewegten Zeilen ist \(\mu\) konstant und binär. Auf statischen Zeilen \(a=lq,\ b|_{E(X)}=rq\) sind \(l,r\) binäre lineare Polynome und \(\dot\mu\,a(x)a(y)\) ist \(q(x)q(y)\) genau für unabhängige \(l,r\). Auf solchen Zeilen ist das Rückkehrprodukt an genau einem der drei Endpunkte nichtnull.

**hergeleitet.** Die polare Brent-Identität bildet die letztgenannten statischen Auswertungen auf \(x\otimes Ey+y\otimes Ex\) ab. Ihre Zeilen müssen also die sechs alternierenden Ausgabefunktionale tragen. Außerdem spannen die beteiligten \(q\) ganz \(X^*\): Ein gemeinsamer Nichtnullvektor im Kern aller \(q\) würde mit einem unabhängigen Partner einen nichtnullten alternierenden Output liefern, obwohl alle Auswertungen null sind. Die Diagonale der quadratischen Auswertungen hat deshalb Rang vier; zusammen haben sie Rang zehn. Auf den bewegten Zeilen trägt \(N|_{\wedge^2 X}\) dieselben sechs Richtungen über \(A\wedge C\). Für **jeden** Endpunkt müssen die linken Formen dieser rückkehraktiven bewegten Zeilen mindestens einen Dreierraum spannen: Ein linker Raum der Dimension ≤2 erzeugt mit beliebigen Partnern in \(X^*\) höchstens fünf alternierende Richtungen.

**hergeleitet.** Sei \(U_s\) der rechte Träger von \(R_s\), \(d_s=\dim R_s,\ u_s=\dim U_s\). Modulo \(R=\bigoplus_s R_s\) spannen die Kreuzzeilen \(C\otimes B\) den gesamten 12-dimensionalen Rest, weil \(W(CB)=1_H\). Rank-eins-Pencils beitragen modulo \(R\) nichts; für bewegte Zeilen kann die Kreuzklasse mit rechtem Faktor im rechten Träger eines beliebigen gewählten Endpunkts dargestellt werden, mittels der drei Endpunktprodukte und \(C\otimes B\equiv A\otimes J\pmod R\). Also \(R+X^*\otimes U_s=H^*\) und \(4(7-u_s)\le16-d_s\). Aus \(u_s\le d_s\) folgt \(d_s\ge4\). Die sortierten Tripel sind \((4,4,8),(4,5,7),(4,6,6),(5,5,6)\). Entsprechend gilt \(7(4-v_s)\le16-d_s\) für die Dimension \(v_s\) des linken Trägers.

## 4. Rang 4: vollständiger Ausschluss im Gleichheitszustand

**hergeleitet.** Setze den Rang-4-Endpunkt auf 0. Dann \(u_0=4\), \(R_0=\langle\alpha_i\otimes\beta_i:i=1,\ldots,4\rangle\) mit unabhängigen \(\beta_i\), und \(R_1\oplus R_\infty\) projiziert isomorph auf \(F=X^*\otimes Z_0,\ Z_0=Y^*/U_0\) (Dimension 12). Sei \(P_\infty\) der zugehörige Projektor auf den projizierten Unendlichraum und \(F^{\rm lift}\) die volle inverse Anhebung. Sei \(L\) diese Anhebung mit anschließender Einschränkung rechts auf \(E(X)\); ihr Bild besteht aus symmetrischen Tensoren. Auf einer beidseitig bewegten Zeile, \(A=\alpha_i,B=\beta_i,\eta=\bar J\), gilt
\[
P_\infty(\alpha_i\otimes\eta)=C\otimes\eta,\qquad
F^{\rm lift}(\alpha_i\otimes\eta)=\alpha_i\otimes J+(\alpha_i+C)\otimes\beta_i.
\]
Bei \(\beta_i|_E=\alpha_i\) gilt zusätzlich \(L(\alpha_i\otimes\eta)=\alpha_i^{\otimes2}+[\alpha_i,C]\) mit \([\alpha,C]=\alpha\otimes C+C\otimes\alpha\); bei \(\beta_i|_E=0\) ist \(L(\alpha_i\otimes\eta)=0\). Modulo \(R\) muss die Kreuzfamilie den ganzen Raum \((X^*\otimes U_0)/R_0\) treffen. Der \(\beta_i\)-Slot verlangt also drei unabhängige \(C\bmod\alpha_i\), sofern seine linke Richtung nicht mit einer anderen identisch ist.

**hergeleitet (transversal).** Im Fall \(E(X)\cap U_0^\perp=0\) sind die vier \(\beta_i|_E=\alpha_i\) eine Basis. Für jedes \(i\) ist \(L(\alpha_i\otimes\eta)=\ell_i(\eta)\alpha_i^{\otimes2}+[\alpha_i,c_i(\eta)]\), mit \(\ell_i\ne0\) und einer Isomorphie \(c_i:Z_0\to X^*/\langle\alpha_i\rangle\); das folgt aus den drei benötigten unabhängigen Kreuzrichtungen. Für die Brent-Ausgabe auf \(X\otimes U_0^\perp\) können nur Terme mit \(A=0\) zum Kreuzprodukt beitragen. Für jede feste nichtnullte \(\eta=\bar B\) müssen deren linken Formen \(w=C\) die Bedingung \(L(w\otimes\eta)\in\{0,w^{\otimes2}\}\) erfüllen, da beide Endpunktprodukte denselben linken Faktor haben.

**hergeleitet (Zählung).** Erzeuge bei festem \(\eta\) den gerichteten Graphen auf den vier Basisindizes mit Kanten \(i\to j\) gemäß den nichtnullten Koeffizienten von \(c_i(\eta)\). Jede Zeile hat mindestens eine ausgehende Kante. Für einen linken Träger \(S=\operatorname{supp}w\) gibt es keine Kante aus \(S\); auf \(S\) ist bei Skalar 0 der induzierte Graph symmetrisch, bei Skalar 1 ein Turnier. Im ersten Fall ist \(S\) Vereinigung abgeschlossener symmetrischer Komponenten von Größe ≥2; Rang zwei bei festem \(\eta\) erfordert zwei isolierte Paare und vier Einerzeilen. Im zweiten Fall hat \(S\) mindestens drei Punkte. Zwei verschiedene Dreiermengen sind unmöglich: Ihre zwei gemeinsamen Punkte müssten beide eine ausgehende Kante innerhalb der gemeinsamen Zweiermenge haben. Rang zwei verlangt dann eine Dreiermenge und den ganzen Viererträger; das Turnier ist ein Dreierzyklus mit einem dominierenden Punkt und verbraucht drei Einerzeilen. Die Fälle Skalar 0 und 1 können bei festem \(\eta\) nicht koexistieren: die Diagonalkoeffizienten erzwingen disjunkte Träger, deren Größen mindestens zwei und drei wären. Insgesamt gibt es genau zwölf Einerzeilen über die sieben nichtnullten \(\eta\): drei je \(i\), da \(c_i\) bijektiv ist. Somit haben höchstens vier \(\eta\) Rang zwei; der ganze Kreuzrang ist höchstens \(7+4=11\), statt der notwendigen 12.

**hergeleitet (Schnittdimension).** Die Schnittdimension ist höchstens eins. Sonst müssten alle rückkehraktiven bewegten linken Endpunktformen \(\alpha\) einen mindestens zweidimensionalen Teil von \(X\) annullieren, da die rechten Endpunktformen \(U_0^\perp\) annullieren. Ihre alternierenden Produkte hätten Rang höchstens fünf. Es bleibt also Schnittdimension eins, die vier \(\beta_i|_E\) haben Rang drei. Sei \(V\subset X^*\) der dreidimensionale Annullator der Schnittgeraden unter \(E\). Die Auswertung an einem Erzeuger dieser Geraden induziert \(c:Z_0\to\mathbb F_2\), \(c\ne0\). Für eine Zeile mit sichtbarer Rückkehr ist \(C\bmod V\) genau \(c(\eta)\) (nach Wahl einer Quotientenbasis). Außerdem gilt allgemein \(L(a\otimes\eta)(-,w)=c(\eta)a\) für den linken Urbildvektor \(w\) der Schnittgeraden.

**hergeleitet (Relation der Länge eins oder zwei).** Bei einer isolierten linken Richtung \(\alpha\) mit unsichtbarer rechter Basisform (\(\beta|_E=0\)) liegen die zulässigen \(\eta\) in \(\ker L_\alpha\subseteq\ker c\), \(L_\alpha(\eta)=L(\alpha\otimes\eta)\). Für festes \(\eta\ne0\) ist \(C\) eindeutig durch \(P_\infty(\alpha\otimes\eta)=C\otimes\eta\) bestimmt. Liegen drei verwendete \(\eta\) in einer Zweierfläche, erzwingt Additivität des Projektors für die drei \(C\) denselben Wert. Die \(C\bmod\alpha\) aus dem unsichtbaren Teil spannen deshalb höchstens \(\dim\ker L_\alpha\le2\). Das reicht im isolierten Slot nicht. Bei einer doppelten linken Richtung decken zwei rechte Basisformen den Zweierraum ab. Dessen zwei sichtbare Nichtnullformen haben dieselbe Einschränkung \(\alpha\) und seine dritte ist unsichtbar. Sei \(k=\dim\ker L_\alpha\). Sichtbare Zeilen liefern in jedem der zwei Slots höchstens \(3-k\) Richtungen; der unsichtbare Diagonalslot liefert höchstens \(k\). Für \(k>0\) bleibt \(2(3-k)+k<6\). Für \(k=0\) muss die alternierende Komponente auf allen drei Dimensionen injektiv sein; die sichtbaren \(\eta\) liegen daher in einer Diagonal-Affinebene mit vier Punkten. Ein \(\eta\) kann nur eine der beiden sichtbaren rechten Formen bedienen: Der Projektor bestimmt \(C\), und die vollen Lifte in \(R_\infty\) und \(R_1\) bestimmen \(J\) bzw. \(B+J\) eindeutig. Nötig wären sechs verschiedene \(\eta\). Das deckt die Zweierrelation sowie die Einerrelation mit wiederholtem linkem Faktor ab.

**hergeleitet (Relation der Länge drei oder vier).** Hier sind alle vier \(\alpha_i=\beta_i|_E\) verschieden und liegen in \(V\). Für jeden Slot spannen die sichtbaren \(\eta\) ganz \(Z_0\), denn der alternierende Anteil von \(L(\alpha_i\otimes\eta)\) muss alle drei Richtungen in \(\alpha_i\wedge X^*\) treffen. Nimm einen Index \(i\) in der einzigen Relation und ein lineares Funktional \(g\) auf \(Y^*\) mit \(g(\beta_i)=1,\ g(\beta_j)=0\) für \(j\ne i\). Die lineare Abbildung \(G=(1\otimes g)F^{\rm lift}\) schickt für die anderen Slots \(\alpha_j\otimes Z_0\) nach \(V\), da sie dort auf den erzeugenden \(\eta\) gleich \(g(J)\alpha_j\) ist. Dieselbe Aussage gilt daher kraft der Relation für den Slot \(i\). Dort ergibt die volle Liftformel aber \(g(J)\alpha_i+\alpha_i+C\); für \(c(\eta)=1\) liegt das außerhalb von \(V\). Widerspruch. Bei drei Summanden gibt es zusätzlich einen kleineren Test: Die drei \(c_i(\eta)\) haben wegen der alternierenden Relation gleiche Projektion modulo der Ebene der drei \(\alpha_i\); auf dem nichtnullten Kern dieser Projektion entstehen dreimal dieselbe nichtnullte alternierende Form.

**gerechnet.** Vom Viererfall überlebten in einer Kleinrechnung zunächst 24 von \(6^4=1296\) alternierenden Zuordnungen auf \(\ker c\). Einschließlich des Projektors und der Einschränkung der Lifte auf \(E(X)\) blieben 192 Zählfälle (nicht notwendig inequivalent). Das waren keine Brent-Zertifikate. Der volle Lift im vorigen Absatz ersetzt die numerische Fortsetzung für den Ausschluss; der 24er-Test ist in Anhang B reproduziert.

## 5. Der verbleibende Typ (5,5,6)

**hergeleitet.** Beide Fünferträger haben Dimension fünf. Für zwei Endpunkte mit rechter Trägersumme \(U\) muss der dritte Endpunktraum auf \(X^*\otimes(Y^*/U)\) surjektiv projizieren (der gekürzte Kreuzraum lässt sich mit rechtem Faktor in \(U\) darstellen). Ist \(U\ne Y^*\), bleiben dem dritten Endpunkt innerhalb \(U\) höchstens \(6-4=2\) Dimensionen. Die rückkehraktiven bewegten Zeilen liegen aber innerhalb \(U\) und verlangen links mindestens drei Dimensionen. Also spannen je zwei rechte Träger ganz \(Y^*\). Für die zwei Fünferträger setze \(I=U_0\cap U_1\), \(\dim I=3\). Beide \(U_s/I\) sind Zweierquotienten.

**hergeleitet.** Der projizierte Produktraum eines Fünfer-Endpunkts in seinem Zweierquotienten hat Rang \(p_s\ge3\). Bei Rang zwei müsste der Sechser-Endpunkt den fehlenden Sechserraum nach Projektion modulo des anderen Fünferträgers isomorph liefern. Ein bewegter Term mit rechtem Fünferfaktor in \(I\) wäre dann im Sechserraum null. Im Rang-2-Bild mit vollem rechten Zweierträger liegen bei Rang-eins-Erzeugern die linken Richtungen sämtlich in höchstens zwei Dimensionen: zwei Erzeuger mit unabhängigen rechten Formen genügen. Das widerspricht dem alternierenden Rückkehrrang sechs. Für \(p_s=3\) bleibt dem Sechserraum höchstens eine Dimension für bewegte Terme mit rechtem Faktor im gemeinsamen Dreierraum.

**hergeleitet.** Für links statische Termkoordinaten \(T\) mit \(a_t(z)=l_t(z)q_t\) ist die Projektion von \(K\) auf \(T\) invariant unter allen Diagonalmasken \(q_t(x_i)\), da auf \(T\) nach Kürzung um \(\operatorname{diag}(l_t(z))\) die Bilder von \(S(z)\) und \(M(z)/(z^2+z)\) übereinstimmen. Diese binären Masken zerlegen die Projektion nach den einzelnen \(q\). In der Gruppe \(T_s\) der links bei \(s\) verschwindenden Terme ist \(l_t\) für festes \(q\) dasselbe. Eine Abhängigkeit ihrer rechten Pencils gäbe direkt eine kürzere Zerlegung; ausgeschlossen durch die vorbestehende Untergrenze 44. Also projiziert \(K\) surjektiv auf \(T_s\), und \(|T_s|\le16-d_s\). Die ungekürzte Brent-Ausgabe auf \(X\otimes U_s^\perp\) verlangt zugleich \(|T_s|\ge4(7-u_s)\). An beiden Fünfer-Endpunkten ergibt das 8–11 Terme.

**hergeleitet.** Die Produktzeilen der ersten statischen Gruppe verlangen im Sechserraum einen Teilraum von Dimension mindestens \(|T_0|-5\), die zweite Gruppe mindestens \(|T_1|-5\). Bei \(|T_0|+|T_1|>16\) müssen sie überlappen. Das ist allein kein Widerspruch: Der Kreuzterm kann genau diese Überlappung trennen. Für festes \(q\) und alle drei statischen Gruppen lautet der volle Abhängigkeitstest: Es müssten gleichzeitig die Rechtspaare \((f,j)\) bei fehlender 0, \((b,j)\) bei fehlender 1 und \((b,f)\) bei fehlendem \(\infty\) auftreten, mit \(b+f+j=0\). Das folgt durch Abgleich der drei Endpunktkoordinaten und des Kreuzkoeffizienten; man muss lineare Kombinationen innerhalb jeder Gruppe zulassen.

**hergeleitet.** Exakter Test eines festgelegten Tripels: Lasse alle binären Pencils zu, deren drei Produktzeilen jeweils in \(R_0,R_1,R_\infty\) liegen. Spanne ihre gemeinsamen Zeilen \((A\otimes B,(A+C)\otimes(B+J),C\otimes J,C\otimes B)\) auf. Der Zielraum ist \((R_0\oplus R_1\oplus R_\infty)\oplus(X^*\otimes Y^*)\) von Dimension 44. Bei Rang kleiner 44 ist das Tripel unmöglich. Bei Rang 44 wähle eine Basis der zulässigen Zeilen; der Dekoder extrahiert die vierte Komponente und annulliert die ersten drei. Das ist eine Brent-Zerlegung der Länge 44. Zusätzliche Filter wie die Rückkehrrelation dürfen beim Zulassen benutzt werden, wenn sie für den untersuchten Zustand notwendig sind. Noch nicht auf alle Tripel angewandt.

**gerechnet (letzter Angriff).** Die zwei rechten Fünferbasen lassen sich bis auf rechten Basiswechsel durch den dreidimensionalen Relationencode \(\Gamma=\ker[\beta_1,\dots,\beta_5,\gamma_1,\dots,\gamma_5]\subset\mathbb F_2^{10}\) beschreiben. Beide Projektionen von \(\Gamma\) auf fünf Koordinaten sind injektiv. Eine Erzeugermatrix besteht aus zwei Dreiermatrizen vom Rang drei. Bis auf die beiden Basispermutationen sind dies zwei Multimengen von je fünf Spalten in \(\mathbb F_2^3\). Man quotientiert durch simultanes \(\mathrm{GL}(3,2)\) und Vertauschung der Endpunkte. Das ergibt genau **816** rechte Muster. Ein Basisvektor der betreffenden Seite liegt genau dann in \(I\), wenn die Löschung der zugehörigen Codespalte den Rang unter drei senkt: Dann liegt der Einheitsvektor im projizierten Relationencode. Der Filter \(p_s\ge3\) verlangt mindestens drei Basisslots außerhalb \(I\) auf jeder Seite. **716 Muster bleiben.** Diese Liste enthält keine linken Etiketten und keinen Sechserraum. Insbesondere zählt sie keine existierenden Verfahren. Anhang A ist eine vollständige, reproduzierbare Enumeration dieser endlichen rechten Aufgabe.

**offen.** Nächster sinnvoller Schritt für Claude: zuerst §§2–4 unabhängig gegenlesen. Danach die 716 Kompressionsmuster mit den linken Richtungsklassen versehen (zunächst kleine Zweierquotienten), dann den Sechserraum und den exakten Rang-44-Test anwenden. Keine erneute isolierte Überlappungszählung. Der Rang von \(\langle4,2,7\rangle\) über \(\mathbb F_2\) bleibt 44 oder 45.


## Anhang A–C. Rechenprüfungen (Python 3)

**gerechnet.** Anhang A enumeriert die rechten Basismuster, Anhang B die erste Alternierungsprobe zur Viererrelation. Anhang C baut das lokale Beispiel mit Endpunkträngen (7,6,3), korrekter Nullproduktgleichung auf dem Rückkehrteil und voll sichtbarer polarer Rückkehr nach. Beim Beispiel kann man die sechs alternierenden Ausgabebasisvektoren jeweils der bewegten Zeile und ihren drei statischen Kopien als Output geben; an jedem Endpunkt heben sich gleiche Zeilen paarweise auf. In der angegebenen Liste verschwindet bereits der Kreuzterm für \(e_4\otimes e_5\). Selbst der exakte Test mit allen zu diesen drei Endpunkträumen passenden binären Zeilen ergibt nur Rang 38 statt 44. Das Beispiel ist nur ein Gegenmodell zur Folgerung aus den lokalen Rückkehrtests, kein zulässiges Restprofil.

```python
from collections import Counter
from itertools import combinations_with_replacement, product
from functools import reduce
from operator import xor

def rank(rows):
    b = {}
    for x in rows:
        while x:
            k = x.bit_length() - 1
            if k not in b:
                b[k] = x
                break
            x ^= b[k]
    return len(b)

def lin(g, x):
    return reduce(xor, (g[i] for i in range(len(g)) if x >> i & 1), 0)

def right_codes():
    cols = [a for a in combinations_with_replacement(range(8), 5) if rank(a) == 3]
    idx = {a: i for i, a in enumerate(cols)}
    action = [
        [idx[tuple(sorted(lin(g, v) for v in a))] for a in cols]
        for g in product(range(1, 8), repeat=3) if rank(g) == 3
    ]
    n = len(cols)
    seen = bytearray(n*n)
    hist = Counter()
    reps = []
    def outside(a):
        return sum(rank(a[:i]+a[i+1:]) == 3 for i in range(5))
    for i, a in enumerate(cols):
        for j, b in enumerate(cols):
            if seen[i*n+j]:
                continue
            for p in action:
                seen[p[i]*n+p[j]] = seen[p[j]*n+p[i]] = 1
            k = tuple(sorted((outside(a), outside(b))))
            hist[k] += 1
            if k[0] >= 3:
                reps.append((a,b))
    assert n == 476 and len(action) == 168
    assert sum(hist.values()) == 816 and len(reps) == 716
    print("rechte Basismuster:", dict(sorted(hist.items())))
    return reps

def wedge(a, b):
    return sum((((a >> i & 1)*(b >> j & 1)) ^
                ((a >> j & 1)*(b >> i & 1))) << k
               for k, (i,j) in enumerate(((0,1),(0,2),(1,2))))

def alternating_four():
    planes = [sorted({wedge(a,b) for b in range(8)}-{0}) for a in (1,2,4,7)]
    options = [[(u,v) for u,v in product(p,repeat=2) if u != v] for p in planes]
    survivors = [q for q in product(*options)
                 if all(reduce(xor, (p[k] for p in q), 0) == 0 for k in (0,1))]
    assert len(survivors) == 24
    print("alternierende Zuordnungen:", len(survivors), "/", 6**4)

def outer(a,b):
    return reduce(xor, (b << (7*i) for i in range(4) if a>>i&1), 0)

def members(basis):
    return {lin(basis, s) for s in range(1 << len(basis))}

def brent_rank(r0,r1,ri):
    # Eingaben: Basen der drei in H* liegenden Endpunktzeilenräume.
    S0,S1,Si = map(members,(r0,r1,ri))
    def pairs(S):
        return [(a,b) for a in range(16) for b in range(128) if outer(a,b) in S]
    rows = (outer(a,b) | (outer(a^c,b^j)<<28) | (outer(c,j)<<56) | (outer(c,b)<<84)
            for a,b in pairs(S0) for c,j in pairs(Si)
            if (a or c) and (b or j) and outer(a^c,b^j) in S1)
    return rank(rows)

def toy():
    e = lambda i: 1 << (i-1)
    R = []
    def static(s,a,b):
        return ((a,a,b,0),(a,0,0,b),(0,a,b,b))[s]
    for i in range(1,4):
        for j in range(i+1,5):
            v = e(j) ^ {2:e(5), 3:e(6)}.get(j,0)
            R += [(e(i),e(j),e(i),v), static(0,e(i),e(i)),
                  static(1,e(i)^e(j),e(i)^v), static(2,e(j),v)]
    R += [static(0,a,b) for a,b in
          ((e(1),e(5)),(e(1),e(6)),(e(1),e(7)),(e(4),e(7)))]
    End = [(outer(a,b),outer(a^c,b^j),outer(c,j)) for a,c,b,j in R]
    assert [rank(t) for t in zip(*End)] == [7,6,3]
    H = [x for t in End for x in t]
    assert rank(H) == 16
    assert rank(x^y^z for x,y,z in End) == 16
    assert all(not(c & e(4) and b & e(5)) for a,c,b,j in R)
    Ri = []
    for t in zip(*End):
        basis = []
        for v in t:
            if rank(basis+[v]) > len(basis):
                basis.append(v)
        Ri.append(basis)
    print("Teilmodell (7,6,3), maximaler Brent-Rang:", brent_rank(*Ri))

if __name__ == "__main__":
    right_codes()
    alternating_four()
    toy()
```


## Nachrechnung (Begleitchat)

**gerechnet.** Die Anhänge A bis C liefen am 19.12. unverändert unter Python 3 in unter einer Sekunde. Ergebnisse:
- 816 rechte Basismuster, davon 716 mit mindestens drei Slots außerhalb von I.
- 24 von 1296 alternierenden Zuordnungen.
- Teilmodell (7,6,3) mit maximalem Brent-Rang 38.

Das deckt sich mit dem Bericht. Die Herleitungen in §§1–5 sind nicht gegengelesen.
