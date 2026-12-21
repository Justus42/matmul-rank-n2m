Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ Nr. 2: ein gemeinsamer Lift statt getrennter Fehlerprüfungen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen.

| Ergebnis | Belegart | Reichweite |
|---|---|---|
| Beide Fehler und alle drei Pfadkanäle benutzen dieselben rohen rechten Koordinaten; ein abschließender Rangtest entscheidet für festes Y und festen Referenzpfad die Existenz einer Brent-Ausgabe mit 16 Ω-Produkten. | hergeleitet | Nr. 2, Einzelatom, Grad eins |
| 65 zulässige projizierte Raumvertreter, 951 reguläre Koeffizientenpaare; nur ein Matrixraum überlebt die gemeinsame Projektion. | nachgerechnet | mit Lemma S und den Rangwerten bis 11 |
| Die verbliebene Projektion hat neun aktive Rahmentypen mit je acht Hebungen, 342 inaktive Kandidaten und 27 projizierte Fünfer-Seeds modulo Restsymmetrie. | hergeleitet und nachgerechnet | diese eine Projektion |
| **Alle 27 Seeds des Grad-1-Einzelstellenastes fallen.** 5260 vollständig getestete Blätter, höchstens zehn passende Ω-Produkte und Ausgaberang höchstens acht an diesen Blättern. | hergeleitet und nachgerechnet | die übrigen Blätter fallen durch notwendige Schranken; kein Gesamtausschluss für Nr. 2 |

## 1. Normierung und gemeinsame Bedingungen

**Übernommen.** Opus Nr. 2: \((k_H,L,u,d_\Omega,q_\Omega)=(12,23,1,1,1)\), 43 Y- und 16 Ω-Stellen. Die Produkte sind unabhängig, der Pfadrang ist 23 und sein Kern im Produktspann der 36-dimensionale Zielraum. Quellen: [Opus, Tabelle](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/opus-moonshot-c12.md), [Astra §§1–2, 7](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-e11-c12-f2.md), [Dot, gemeinsame Fehlerkerne, §4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-singulaere-projektion.md). Im Einzelatomfall gelten die 21 guten Y-Paare und der binäre Grad-eins-Stift aus dem vorherigen Bericht `chatgpt-c12-restfaelle.md` §1. Der Dreieratomfall sowie Grad zwei werden nicht mitgerechnet.

**Hergeleitet.** Schreibe \(A(v)=sa+tb,\ Q(v)=sq+tp\) wie in [Astra, Nr. 3 §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-c12-rest3.md). Die vier Koordinaten eines Produkts sind
\[
  (a\otimes q,\ b\otimes p,\ (a+b)\otimes(q+p);\ a\otimes p).
\]
Das ist eine invertierbare Umschreibung der Vierblock-Koeffizienten. Die ersten drei bilden den Pfad \(\Pi\); der Zielraum \(\ker\Pi\) ist in der vierten Koordinate \(V\otimes X\). Hier \(V=\mathbf F_2^3,\ \dim X=12\). Die drei binären fehlerfreien Abbildungen plus die zwei Koeffizienten der primitiven vierten Abbildung spannen im Grad-eins-Fall einen Fünferraum. Auswertung bettet \(X\) in \(V\otimes\Lambda,\ \dim\Lambda=5\), mit drei unabhängigen Gleichungen ein (weil schon \(H\) den rechten Raum trennt). Schreibe \(M:\Lambda\to\operatorname{Mat}_3(\mathbf F_2)\) für die Gleichungsmatrix wie bei Astra. Für die projizierten Stiftkoeffizienten \(x,y\) gilt \(\det M(x+z y)\ne0\): Sonst wäre ein nichtnulliges \(P\otimes(x+zy)\) in \(X_K\) und null auf dem gesamten generischen \(H\).

**Hergeleitet.** Der **erste und zweite Fehler haben bei Grad eins denselben rohen Restvektor**. Das rohe Kreuzprodukt \(A(v)\times Q(v)\) hat seine \(\Lambda\)-Werte in der generischen Linie \(s x+t y\), da der Hyperraum \(H(v)\) alle diese Werte annihiliert. Der lineare Faktor ist primitiv, also ist der Vektorrest polynomial vom Grad eins. Ist \(A(v)\) vom Rang zwei, ist jeder lineare Vektorrest, der \(A(v)\) annihiliert, von der Form \(A(v)\times d\) mit binärem konstantem \(d\): Beide Räume haben Dimension drei (drei unabhängige lineare Gleichungen an sechs Koeffizienten; die Abbildung von \(d\) ist injektiv). Der polynomiale Kreuzkern liefert den verbleibenden gemeinsamen Koeffizienten \(\eta\). Damit gilt genau
\[
 q=a\otimes\eta+d\otimes x,\qquad p=b\otimes\eta+d\otimes y
\]
(inaktiver Fall \(d=0\)); Koeffizientenvergleich gibt die Signatur \((a\times d,b\times d)\). Für die rang-eins-Einzelstelle normiere \(b=0\). Dann gelten stattdessen
\[
 q=a\otimes\tau+d\otimes x,\qquad p=a\otimes\upsilon+d\otimes y
\]
mit **unabhängigen** \(\tau,\upsilon\). An dieser Stelle fordert \(T(v)Q(v)\parallel a\), dass beide äußeren Koeffizienten modulo \(a\) null sind und die mittleren beiden denselben transversalen Wert haben. Diese Werte werden durch dasselbe \(d\bmod a\) realisiert. Eine künstliche Gleichsetzung \(\tau=\upsilon\) würde einen falschen Ausschluss erzeugen.

Die Signaturen spannen exakt zwei binäre Dimensionen: Die beiden Rohkoeffizienten des Fehlers liegen in der festen binären Erweiterung der Einzelkoordinate um die rohe U-Gerade. Ihre Spannweite ist nicht eins (ein nichtnulliger Fehler mit Komponentenrang eins hätte einen linearen Annullator in \(S\)). Jede Signatur ist linear aus dem Pfad ablesbar (Kreuzanteil der ersten Pfadmatrix in \(x\)-Richtung und der zweiten in \(y\)-Richtung) und verschwindet auf den guten Y-Paaren. Der Pfadraum modulo den 21 guten Pfadzeilen hat Dimension zwei; seine Signaturabbildung ist folglich bijektiv. Damit müssen alle drei Pfadkanäle dieselbe lineare Abhängigkeit von der **gesamten Signatur** besitzen.

## 2. Die notwendige Projektion

**Hergeleitet.** An einem Punkt \(P\) sind die rechten Richtungen der guten Paare von der Form \(P\otimes\lambda\) mit \(M(\lambda)P=0\). Ihre 21 Pfade sind unabhängig. Wenn ihre binären rechten Richtungen einen Raum der Dimension \(j<12\) aufspannen, gibt [Fables Lemma S](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/fable-beweisarchitektur.md), mit den übernommenen unteren Rangwerten für schmalere Breiten, \(21\le2j-1\). Also \(j\ge11\). Schreibe \(h=\dim\operatorname{im} M\). In der Projektion entlang \(V\otimes\ker M\) müssen deshalb mindestens \(3h-4\) rechte Richtungen durch die Nullräume der Punkte aufgespannt sein. Die zweite notwendige Bedingung ist \(\sum_P(5-h+\dim\{\bar m:\bar mP=0\})\ge21\). Im projizierten Test werden alle Farben bis zum maximalen reinen Punktspann erweitert und inaktive vierte Koordinaten frei aufgenommen; das schwächt nur die notwendigen Bedingungen. Ein eindimensionales Bild von M käme wegen der regulären Determinante nur mit invertierbarem Matrixgenerator vor. Der projizierte rechte Raum wäre dann null, sodass dieser Lambda-Kanal auf X nicht benutzt würde; das widerspräche der Unabhängigkeit der fünf Abbildungen. Somit reicht h=2 bis 5.

**Nachgerechnet.** `projection.cpp` übernimmt die expliziten Orbitgeneratoren aus [Astras Prüfer](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-c12-rest3/search.cpp); neu ist die Einzelstelle mit unabhängigem parallelem q- und p-Anteil und der gemeinsame Pfad-/Ausgabetest. 65 Vertreter bestehen die Punktbedingungen, 951 Koeffizientenpaare sind regulär. Von 387 810 Kombinationen aus Einzelstelle und Signaturebene bestehen 2684 die projizierte Rangprobe und 12 auch die gemeinsame lineare Pfadzuordnung. Überlebt einzig \(h=2\), Matrixraum \(\langle160,1\rangle\), mit Koeffizienten \((1,161)\) oder \((160,161)\). Die Zahlen zählen projizierte Versuchskombinationen, keine vollständigen Verfahren.

**Hergeleitet.** Ein innerer Scherwechsel, der \(b=0\) an der Einzelstelle erhält, ersetzt \(x\) durch \(x+y\); so sind die beiden Koeffizientenpaare gleichwertig. Schreibe \(P\in\{2,4,6\}\) für den Punkt in \(L=\langle2,4\rangle\), \(d_0=1\), und \(A,D\in\Lambda\) für die gewählten Liftkoordinaten der Matrizen \(1,160\); in der Projektion gilt \(X'=(L\otimes A)\oplus(\langle d_0\rangle\otimes D)\). Normiere den Einzelpunkt durch \(\mathrm{GL}(L)\) auf \(d_0+2\), und seinen Restvektor modulo Eigenrichtung auf \(d_0\). Der Restspielraum der Einzelstelle ist genau jeweils ein freier paralleler Anteil in \(\ker M\). Für die Ω-Frames setzen die Gleichungen \(q,p\in X\) im projizierten Raum die folgenden neun aktiven Formen durch (jede Zeile für alle drei \(P\)); \(\eta_C\in\ker M\) wird gemeinsam zu \(\eta\) addiert:

| Typ | \(a\) | \(b\) | linker Rest \(d\) | \(\eta\) ohne \(\eta_C\) |
|---|---|---|---|---|
| I | \(d_0\) | \(P\) | \(P\) | \(D\) |
| II | \(d_0\) | \(d_0+P\) | \(d_0+P\) | \(A+D\) |
| III | \(d_0+P\) | \(d_0\) | \(d_0\) | \(A\) |

Unabhängig von der Tabelle: Da die ganze Signatur die Form \((n,0)\) hat, gilt auf aktiven Ω-Stellen \(d=b\). Die Gültigkeit von \(b\otimes A+a\otimes\eta\) und \(b\otimes(A+D+\eta)\) im Raum \(X\) liefert dann die drei Zeilen. Bei inaktiven Stellen sind beide rohen Fehler null und die erlaubten \(\eta\) liegen in \(\{\lambda:M(\lambda)a=M(\lambda)b=0\}\setminus\{0\}\). Es sind somit \(9\cdot8+342=414\) mögliche Ω-Produkte vor Pfadbindung.

## 3. Gemeinsamer exakter Lift und Ausgabe

**Hergeleitet.** Fixiere alle guten Y-Farbräume. Bezeichne mit \(B_c\) ihren jeweiligen reinen Pfadraum und \(B=B_1+B_2+B_3\) ihren Zusatzraum. Die Y-Paare spannen genau \((\prod_c B_c)\times B\): Ein Paar liefert seinen reinen Pfad und, nach Addition beider Produkte, eine reine vierte Koordinate gleichen Werts. Die Einzelstelle \(s\) und ein Ω-Referenzprodukt \(r\) geben zwei Signaturbasisvektoren. Für ein beliebiges Rohprodukt \(w\) mit \(\sigma(w)=i\sigma(s)+j\sigma(r)\) teste in denselben Rohkoordinaten zuerst
\[
 \Pi_c(w)-i\Pi_c(s)-j\Pi_c(r)\in B_c\quad(c=1,2,3).
\]
Im Passfall füge den Vektor \(z_w=[w_4-i s_4-j r_4]\) im Raum \((V\otimes X)/B\) zum gemeinsamen Rangtest hinzu. Der Raum rechts hat Dimension \(36-21=15\). Genau dann, wenn die möglichen \(z_w\) ihn aufspannen, lassen sich zu \(r\) weitere 15 Ω-Produkte auswählen, deren gesamte 59 Produkte alle 36 Brent-Zielscheiben enthalten. Dies ist ein Äquivalenztest **für feste gute Y-Farbräume, Einzelstelle und Referenz**, nicht eine lineare Behauptung über frei wählbare Y-Daten. Er benutzt beide Fehler auf derselben rechten Rohzeile.

**Hergeleitet.** Für die Lift-Aufzählung genügt nach Vergrößerung um alle projizierten guten und inaktiven Zeilen ein projizierter Fünfer-Seed zusätzlicher Ω-Produkte neben der Einzelstelle (4 Zielrichtungen bleiben im Quotienten, dazu 2 Signaturen). Zwei identische projizierte Typen können in einem solchen Seed nicht unabhängig sein. Die 27 Seeds modulo dem Tausch der beiden Punkte außer \(2\) listet `lift.cpp`. Zu jedem Seed werden die freien Teile in \(\ker M\) und die drei Farbraumdifferenzen zum gemeinsamen Referenzpfad aufgezählt. Bei symmetrischen Pfaden sind die sieben reinen Koeffizienten bestimmt bis zur Addition **desselben** Vektors an allen Punkten. Diese Ambiguität wird vollständig durchprobiert. Teilräume werden nur punktweise direkt und ohne gemeinsame Fano-Relation vervollständigt. Die GL₃-Normierung im \(\ker M\) nimmt bei der ersten Nutzung einer unabhängigen Richtung den nächsten Basisvektor und lässt die vorigen Richtungen fest.

**Hergeleitet.** Partielle Farbräume werden nur mit notwendigen Tests verworfen: weniger als 16 individuell noch kompatible Ω-Produkte, Rang unter 36 selbst nach Hinzunahme aller maximal möglichen reinen vierten Richtungen, oder keine 16er-Klique in der Kompatibilität der **paarweise gemeinsam** hebbaren Produkte. Bei ausgeschöpftem Clique-Suchbudget wird nicht verworfen. Zusätzlich kann man an einem partiellen Blatt eine lineare Form wählen, die auf allen bereits gesicherten vierten Richtungen sowie auf dem maximalen reinen Raum verschwindet. Jede erfolgreiche Vervollständigung muss mindestens ein Produkt führen, auf dessen viertem korrigierten Anteil diese Form nicht verschwindet. Dann verzweigt der Prüfer gezielt nach diesen Produkten mitsamt ihren gemeinsamen Pfadbedingungen, statt beliebige Y-Richtungen zu ergänzen. Der fehlende Pivot beschreibt genau, welche Ausgabe die getrennten Fehlerlösungen nicht erreichen.

**Nachgerechnet.** Vollständiger Lauf: 27 von 27 Seeds abgeschlossen. Es gab 2248 Pfadpräfixe, die schon alle 21 guten Dimensionen hatten, und weitere partielle Präfixe; zusammen wurden nach den exakten Schnitten 5260 vollständige Blätter auf gemeinsamen Lift geprüft, mit Wiederholungen. Höchstwerte **unter diesen vollständig geprüften Blättern**: zehn passende Ω-Produkte und Rang acht des reduzierten Ausgaberaums. Die vorher verworfenen Blätter sind nicht in diesem Maximum enthalten: Ihr Ausschluss folgt aus den jeweils notwendigen Kappen von 16 Produkten bzw. Rang 15, nicht notwendigerweise aus der stärkeren beobachteten Acht. Somit gibt es in diesem Unterzweig keinen 59er.

**Prüfer.** ZIP entpacken; `bash run.sh`. Einzelnen projizierten Seed mit `bash run.sh 3` testen. Die beigefügte Ausgabe ist der vollständige, wiederholte Lauf beider Prüfer. Bei einem neuen Bestwert druckt der Lift-Prüfer beispielhaft eine Zielkoordinate und eine sie trennende binäre Linearform; er verifiziert, dass die Form sämtliche zugelassenen gemeinsamen Lift-Richtungen und den guten Ausgaberaum annulliert. Die Stichprobe `./lift probe 64` ist **keine** erschöpfende Suche.

**Grenze.** Der negative Lauf schließt **Nr. 2 / Einzelstelle / Grad eins**. Für Grad zwei, Dreieratom und andere Opus-Reste ist damit kein Ausschluss bewiesen.
