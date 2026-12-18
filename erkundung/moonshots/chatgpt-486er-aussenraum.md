Außerhalb der Stufen, ungeprüft, kein Status.

# F108 über 𝔽₃: Lokale Verkürzung bis acht und der verbleibende Neuner

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Keine 485er-Zerlegung ausschließlich im alten Produktraum; auch nur zwei neue äußere Produkte reichen nicht. | Vorbericht #1626 plus Dimensionsargument §1 | Keine globale Ranguntergrenze 486. |
| Für die konkrete Vervollständigung ist keine Verkürzung mit höchstens acht entfernten alten Produkten möglich, auch mit freier Ausgaberekombination. | Lineare Algebra und vollständige endliche Suche über 𝔽₃, §§2–4 | Unabhängig gegenlesen und Prüfläufe reproduzieren. |
| Bei neun Entfernungen bleibt genau ein Löschmuster. Es benötigt acht äußere Ersatzprodukte, deren Klassen modulo dem alten Span eine Ebene erzeugen. | Gezählt, Paartest und Verträglichkeitstest, §4 | Der Außenebenenfall bleibt offen. |
| Tatsächliche gemeinsame Rechtsfaktoren: maximal Dreiergruppen pro projektiver Außenrichtung, nur sechs mögliche linke Richtungstripel. Keine zwei Dreiergruppen können unabhängige Differenzräume liefern. | Vollständiger lokaler Test, §5 | Kopplung zwischen verschiedenen Außenrichtungen; insbesondere vier Zweiergruppen. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Eingänge: [F108 und Satz F][f108] auf Commit c662b6f5beb40df1598a91e062a5ebadb31272ae; [Vorbericht #1626][1626] mit von Claude reproduziertem 486er-Prüfer; [Astras #1622][1622] als Motivation, **nicht** als Beweiseingang ab §1. Gleiche Vervollständigung und gleiche nullbasierte Reihenfolge wie im Vorbericht: 108 Kernprodukte, dann 189 Ergänzungspaare. Über 𝔽₃ gilt \(b=2,t=1\). Nur lesend, keine Repo-Änderung. Die neue Serie ist noch nicht unabhängig gegengelesen.

## 1. Quotientenmodell und äußere Produkte

**Hergeleitet.** \(P\) ist der Spann der 486 alten, linear unabhängigen bilinearen Produktmatrizen in \(K^6\otimes K^{198}\), \(M\subset P\) der Spann der 297 Ausgabescheiben. Aus #1626: Für jede linke projektive Richtung ist die Rang-eins-Faser in \(P\) genau der Spann der alten Produkte mit dieser Richtung. Schreibe \(P=\bigoplus_a P_a\). Die Projektion von \(M\) auf jedes \(P_a\) ist surjektiv. Darum muss eine Zerlegung, die nur Produkte in \(P\) benutzt, alle 486 Blockdimensionen liefern.

**Hergeleitet.** Seien \(k\) der 485 Produkte außerhalb \(P\), und \(t\) der Rang ihrer Klassen modulo \(P\). Die inneren Produkte spannen eine direkte Summe \(D=\bigoplus_a D_a\) mit \(\dim D\le485-k\). Die äußeren Produkte können in \(P/D\) höchstens \(k-t\) Dimensionen liefern. Auf der Dualseite seien \(Z_a\) die Pullbacks der Annullatoren von \(D_a\) innerhalb \(P_a^*\) nach \(M^*\). Dann \(\sum\dim Z_a\ge k+1\) und \(\dim\sum Z_a\le k-t\). Die Projektion auf die Ergänzungskoordinaten belegt jede Koordinate in höchstens zwei Blöcken, da beide Hälften eines Paars verschiedene linke Richtungen haben. Die rein kerngetragenen Teile der \(Z_a\) sind disjunkt. Wählt man eine Informationsmenge des projizierten Summenraums, bekommt man deshalb \(\sum\dim Z_a\le2\dim\sum Z_a\). Somit \(k\ge2t+1\), insbesondere \(k\ge3\) sobald \(k>0\).

**Hergeleitet.** Für eine Löschmenge \(I\) von \(d\) Indizes sei \(E\) der Spann der beibehaltenen Produkte. Die Koordinaten von \(P/E\) sind die \(d\) gelöschten Indizes. Sei \(Q\subset K^I\) der Raum der auf \(I\) getragenen Relationen der alten Ausgabekoeffizienten. Dann ist \((M+E)/E=Q^\perp\). Sollen \(d-1\) neue Produkte reichen, so gilt \(t\le\dim Q-1\). Die Relationen sind einfach zu erzeugen: Jeder Kern hat eine eigene Kernkoordinate, und pro vollständigem Ergänzungspaar kann man die beiden gleichen Ergänzungskoordinaten gegeneinander abziehen. Damit trägt jede Relation, die ein Paar berührt, auf beiden Hälften; allein über Kerne existiert keine Relation.

## 2. Vollständigkeit der kleinen Löschmuster

**Gerechnet.** Die Paar-Ausgabedifferenzen haben mindestens zwei Kernkoordinaten im Träger; die 36 Zweierträger sind verschieden. Kein Paar verschiedener Differenzen ist proportional, und selbst nach Weglassen einer Kernkoordinate treten keine Proportionalitäten auf. Für \(\dim Q\ge2\) muss die Löschmenge mindestens zwei vollständige Paare enthalten. Bis sechs Entfernungen: Zwei vollständige Paare brauchen zusammen mindestens drei Kernkoordinaten. Drei vollständige Paare ohne Kern können wegen fehlender Proportionalität keine zwei Relationen liefern. Damit fällt alles bis sechs.

**Gerechnet.** Für sieben Entfernungen gibt es drei Muster: Kernindizes \(\{51,52,53\}\) und je zwei der Ergänzungspaare \(15,69,141\). Drei vollständige Paare mit einer Kernkoordinate liefern keine weiteren Muster. Für acht: 760 neue Muster mit zwei vollständigen Paaren und Kernvereinigung der Größe vier; zehn weitere mit drei vollständigen Paaren und zwei Kernkoordinaten; kein Muster mit vier vollständigen Paaren. Muster, die dieselbe zweidimensionale Relationsmenge wie ein kleineres Muster haben, sind im reduzierten Test nur aufgepolstert und werden nicht erneut gezählt.

**Gerechnet.** Für neun: 1938 neue zweipaarige Muster (Kernvereinigung fünf), 32 neue dreipaarige Muster mit genau zwei Relationen, daneben auf kleinere Fälle zurückfallende dreipaarige Muster. Vier vollständige Paare plus eine Kernkoordinate liefern keine. Bei drei Relationen ist das einzige Muster \(\{51,52,53\}\) und **alle drei Paare \(15,69,141\)**. In der Koordinatenreihenfolge \(51,52,53,138,139,246,247,390,391\) ist eine Relationsbasis
\[
(210210000,\quad102002100,\quad021000021).
\]
Diese drei Zeilen sind unabhängig; die neun entfernten Produkte haben verschiedene linke Richtungen.

**Hergeleitet (Reproduktionsweg der Musterzählung).** Erzeuge aus dem Sternbasisaufbau die 189 Differenzvektoren auf den 108 Kernkoordinaten (Vorzeichen je Farbe \(+,-,+\)). Für \(f\) vollständige Paare und Kernmenge \(C\) ist \(\dim Q=f-\operatorname{rk}(\text{Differenzspalten außerhalb }C)\). Für \(f=2\) muss \(C\) beide Träger enthalten. Für \(f=3\) genügt es, einen nichtverschwindenden Anker modulo \(C\) zu wählen und für die beiden anderen Spalten einen Faktor aus \(0,1,2\) zu testen; die Vereinigung der beiden Restträger muss in \(C\) liegen. Rank null wird separat über die Vereinigung aller drei Träger getestet. Für \(f=4\) und \(|C|\le1\) muss man vier Spalten auf einer projektiven Geraden im Quotienten finden; es gibt keine. Gepolsterte Fälle mit \(\dim Q=2\) sind dieselbe Relationsebene mit zusätzlichen Nullkoordinaten.

## 3. Der vollständige Paartest für eine äußere Dimension

**Hergeleitet.** Bei \(\dim Q=2\) und \(t=1\) benötigt der neue Spann modulo \(E\) genau \(d-1\) Dimensionen. Sein Schnitt mit \(P/E\) ist \(Q^\perp\). In jedem alten Richtungsblock \(A_a\subset P/E\) darf man \(F_a=A_a\cap Q^\perp\) ausquotientieren, da alle beibehaltenen oder neuen inneren Produkte nur in diesen Räumen liegen. Sei \(F=\bigoplus F_a\) und \(J=d-\dim F\). Dann sind **\(J-1\) äußere Produkte** unabhängig modulo \(E+F\) nötig. Sie haben verschiedene linke Richtungen: Zwei mit gleicher linker Richtung hätten nach Normierung auf dieselbe äußere Klasse eine Rang-eins-Differenz im alten Span, die nach Passage modulo \(F\) null wäre.

**Hergeleitet.** Paare verschiedener linker Richtungen \(a,b\in\mathbb P^5(K)\) brauchen eine nichtnullte Differenz in \((Q^\perp)/F\), die als Matrix im Produktspaltenraum \(\langle a,b\rangle\otimes K^{198}\) liegt. Rechne dazu den exakten Teilraum \(P\cap(\langle a,b\rangle\otimes K^{198})\) in alten Koeffizienten: Für eine linke RREF-Basis mit Pivotkoordinaten \(p,q\) sind alle anderen Zeilen fest aus Zeile \(p,q\) linear zu erzeugen. Schneide mit \(Q^\perp\) und projiziere modulo \(E+F\). Bei nichtnulltem Bild erhält der Graph eine Kante. Über 𝔽₃ sind alle 11.011 zweidimensionalen linken Räume durch RREF enumerierbar. Der Kandidat muss eine Clique der Größe \(J-1\) enthalten.

**Hergeleitet.** Der feinere Test verwendet Labels \(b_i\) für die Differenzen zum ersten äußeren Produkt. Sie müssen linear unabhängig sein, und \(b_i-b_j\) muss im projizierten Bild der zugehörigen Ebene liegen. Das erlaubt eine exakte endliche Rekursion: teste die nichtnullten Labels der ersten Kante und dann fortlaufend die gerichteten Differenzen und lineare Unabhängigkeit.

## 4. Ergebnis der ein-dimensionalen Außenfälle

**Gerechnet.** Bei jedem der drei Siebener ergibt der Paartest 714 Kanten und genau dieselbe einzige Sechserclique, ternär codiert durch \(10,82,171,270,550,622\) (niederwertigste Stelle ist links Koordinate null). Die drei Bilder der Kanten zwischen \(10,82,171\) sind dieselbe Gerade im benötigten Fünferraum. Deshalb sind zwei unabhängige Differenzen an diesem Dreieck unmöglich. Die Siebener fallen vollständig. Gefordert waren sechs äußere Produkte, weil hier \(F=0\).

**Gerechnet.** Von 770 Achtern haben 743 \(J=8\) und 27 \(J=7\). Die maximalen Cliquen haben Größe höchstens sechs bzw. fünf, also jeweils eins zu wenig. Kontrollen mit aufgepolsterten Siebenern liefern die alte Sechserclique wieder. Damit fallen alle Achter.

**Gerechnet.** Von 1970 neuen Neunern mit zwei Relationen überstehen neun den Paartest; alle neun scheitern wieder am Dreieckstest. Für den besonderen Neuner mit drei Relationen kann \(t=1\) eine Zusatzrichtung im Schnitt mit \(P\) zulassen. Daher werden alle 13 zweidimensionalen Unterräume seiner dreidimensionalen Relationsmenge als schwächere Schnitte geprüft. (Bei Bedarf lässt sich eine kleinere Lösungsdimension durch Hinzufügen alter Produkte ohne Erhöhung von \(t\) auf die maximale Größe auffüllen.) Drei Schnitte bestehen den Paartest und scheitern am Dreieck. Offen bleibt nur \(t=2\) für das besondere Muster. Dann ist der Schnitt mit \(P/E\) genau \(Q^\perp\), \(F=0\), und alle acht Ersatzprodukte müssen außen liegen.

## 5. Zwei äußere Dimensionen: letzter Angriff mit gemeinsamen Rechtsfaktoren

**Hergeleitet.** Die acht unabhängigen Ersatzprodukte verteilen sich auf die vier projektiven Richtungen einer äußeren 𝔽₃-Ebene. Pro Richtung normiere die Produkte auf dieselbe äußere Klasse. Eine Gruppe von Größe \(s\) muss \(s-1\) unabhängige Differenzen im sechsdimensionalen Raum \(Q^\perp\) liefern. Über alle Gruppen sind diese Differenzen zusammen unabhängig: Sie stammen aus unabhängigen Kombinationen der acht Ersatzprodukte modulo \(E\). Bloße paarweise Verträglichkeit gibt höchstens Vierergruppen. Die vollständige Auflistung ihrer 163 möglichen dreidimensionalen Differenzräume ergibt keine zwei komplementären Räume, daher fällt das Zweigruppenprofil \(4+4\).

**Hergeleitet (neuer exakter Gruppenfilter).** Für ein geordnetes Paar linker Richtungen \(a_0,a_j\) zerlege jede Brückenmatrix aus
\[
(M+E)\cap(\langle a_0,a_j\rangle\otimes K^{198})
\]
eindeutig als \(a_0\otimes b_0-a_j\otimes b_j\). Projiziere auf das Paar \((b_0,\delta_j)\) aus rechtem Basisfaktor und Neun-Koordinaten-Label. Es entsteht der Graph einer linearen Abbildung auf einem Unterraum der rechten Faktoren: Ist \(b_0=0\), ist die Brücke rein, liegt im alten Produktraum und hat modulo \(E\) Label null, weil jeder gelöschte linke Block nur eine Koordinate trägt und \(Q\) auf keiner dieser Koordinaten verschwindet. Mehrere Kanten am gleichen Basisprodukt müssen nun **denselben** \(b_0\) verwenden. Intersektiere die Definitionsräume, führe die Labels zusammen und prüfe auf \(s-1\) unabhängige Labels. Dabei wird nicht erzwungen, dass der gemeinsame Faktor tatsächlich einen äußeren Repräsentanten ergibt; das ist eine zusätzliche Bedingung, also ist der Filter als Ausschluss sicher.

**Hergeleitet (endlicher Unabhängigkeitstest).** Für \(s\le4\) sind die relevanten Minoren von Grad höchstens \(s-1\) in den Koeffizienten einer Basis des gemeinsamen Labelraumes. Ein über 𝔽₃ nicht identisch nuller Funktionsminor hat nach Reduktion \(X_i^3=X_i\) eine nichtnullte Monomstelle mit Trägergröße höchstens \(s-1\). Setzt man alle übrigen Koeffizienten auf null, bleibt ein nichtnulltes reduziertes Polynom, also existiert eine Auswertung mit höchstens \(s-1\) nichtnullten Koeffizienten. Es reicht folglich, diese dünnen Kombinationen vollständig zu prüfen. Das ist keine Zufallsprobe.

**Gerechnet.** Von 493 durch den Paargraphen vorgefilterten Dreiercliquen bleiben **genau sechs** nach dem gemeinsamen rechten Faktor. Von drei Viererkandidaten mit weiterführenden Dreiern bleibt **keiner**. Die sechs Richtungstripel (Code wie §4) sind:
1. \((7,189,630)\);
2. \((12,633,660)\);
3. \((19,316,451)\);
4. \((25,441,675)\);
5. \((351,711,715)\);
6. \((481,594,603)\).

**Gerechnet.** Der gemeinsame Labelraum jedes Tripels hat Dimension zwei. Nach Ausschluss abhängiger Differenzpaare (einschließlich einem Nullvektor) entstehen aus den sechs Tripeln insgesamt nur drei verschiedene zweidimensionale Differenzräume: Tripel 1 und 4, 2 und 3, 5 und 6 liefern jeweils denselben Raum. Je zwei der drei Räume schneiden sich nichttrivial; auch Wiederholung desselben Tripels ist ausgeschlossen. Damit sind zwei Dreiergruppen in einer Lösung unmöglich. Ein erster Chat-Zwischenstand hatte fünf scheinbar kompatible Paare gemeldet; der Hilfstest hatte eines der Null-Labels nicht ausgefiltert. Das beigefügte Zusatzaudit berechnet die Unterräume direkt und verlangt zwei unabhängige Labels.

**Offen.** Bei drei äußeren projektiven Richtungen wäre nach Ausschluss aller Vierer nur 3+3+2 möglich, was der Ausschluss zweier Dreiergruppen verbietet. **Alle vier projektiven Richtungen der Außenebene werden benötigt.** Es bleiben **3+2+2+1** und **2+2+2+2**. Für verschiedene äußere Richtungen fehlen die Dreierbeziehungen noch vollständig als globaler Test. Bei einem Prüfmuster mit vier Zweiergruppen und vier unabhängigen Paardifferenzen war die gemeinsame Dreierbedingung auf verschiedenen Gruppen bereits leer: Die möglichen Basislabels aus nacheinander geprüften Endpunktwahlen schrumpften \(81\to81\to3\to0\). Dies war ein Testmuster, keine Erschöpfung der verbleibenden Profile.

## Gegenlese-Reihenfolge

**Hergeleitet.** Zuerst §1 (Relationen und erlaubte Quotienten), dann §3 (Bedeutung des Graphen und der Labels). Anschließend die exakten Zahlen aus §§2,4,5 reproduzieren. Der letzte Schritt ist eine Kopplung derselben rechten Eingabe innerhalb einer Außenrichtung; ihn nicht mit der noch offenen Kopplung zwischen Außenrichtungen verwechseln. Keine Aussage über andere Körper, andere Vervollständigungsbasen oder den exakten Rang von \(\langle3,2,99\rangle\).

[f108]: https://github.com/Justus42/matmul-rank-n2m/blob/c662b6f5beb40df1598a91e062a5ebadb31272ae/lean/YangBounds/KernsatzEnd.lean
[1626]: https://github.com/Justus42/matmul-rank-n2m/pull/1626
[1622]: https://github.com/Justus42/matmul-rank-n2m/pull/1622

**Gerechnet.** Das begleitende Prüfpaket enthält die C++-Rangprüfer und die konkreten Eingabematrizen. Die dort mitgelieferten Achter- und Neunerlisten prüfen die Aussagen auf den enumerierten Fällen; die Vollständigkeit der Löschmuster folgt aus der in §2 beschriebenen separaten Enumeration und sollte bei der Gegenlesung unabhängig nachgebaut werden. Die drei ersten Einsatzzahlen im letzten Gruppenlauf sind 582, 493 und 3 Kandidaten; er liefert 582 Zweier, sechs Dreier und null Vierer.


## Nachrechnung (Begleitchat)

**gerechnet.** Das Prüfpaket liegt unverändert in `chatgpt-486er-aussenraum-pruefer/`. Es lief am 18.12. nach der README, mit g++ 13 und -O3, in etwa 17 Sekunden. Die Ausgaben decken sich mit den Erwartungen der README:
- **sieben:** dieselbe Sechserclique 10, 82, 171, 270, 550, 622, aber kein verträgliches Label (passes = 0).
- **acht:** maximale Cliquen 6 bei J = 8 und 5 bei J = 7, jeweils eins zu wenig.
- **neun-fein:** verwirft alle drei Restfälle (passes = 0).
- **aussen-ebenen:** 97 nichtleere Bilder, Gesamtrang 6.
- **aussen-gruppen:** 163 Dreierräume, kein komplementäres Paar.
- **aussen-liftpruefung:** 582 Zweier, 6 Dreier, 0 Vierer.
- **tripelpaare.py:** leere Liste, also kein verträgliches Tripelpaar.

Nicht nachgebaut ist die Vollständigkeit der Löschmuster (§2). Dot selbst nennt sie als den Teil, den eine Gegenlesung unabhängig nachbauen muss.
