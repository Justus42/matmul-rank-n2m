Außerhalb der Stufen, ungeprüft, kein Status.

# N2M: Methodenpilot nach der Nacht – Körpertransport, stabile Palettenräume und echte Teilalgorithmen

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Anschluss an Nachtangriffe XIV/XV. Lesereferenz der dortigen Notation und Daten: [N2M, Commit 1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7); heutige README und Pappus-Metadaten zusätzlich gelesen. Nur lesen, keine Repo-Änderung, kein Lean-Lauf, unabhängige Gegenlese offen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Körpertransport KT: Die exakte Grenzsteigung über F₂ ist gleich der Grenzsteigung über dem algebraischen Abschluss von F₂, sofern die linke A-Palette binär bleibt.** Auch beliebige Körpererweiterungen sind bei festgehaltener Grundkörperpalette erlaubt. | H/N | Alle festen Formate ⟨n,p,m⟩, beliebiger Grundkörper; keine Borderrang-Ersetzung. |
| **Stabilität ST: Ein breitenkleinstes Gegenbeispiel zu einer Steigungsuntergrenze μ lässt sich durch einen streng stabilen 9-Pfeil-Raum darstellen.** Insbesondere ist sein gemeinsamer Endomorphismenring über dem algebraischen Abschluss nur der Skalarkörper. | H/N | ⟨3,2,m⟩, beliebige feste Palette mit Basislabels; allgemeiner Quotientenraum Dimension np²−n. |
| **Teilalgorithmus TA:** Jeder echte, auch nicht komplementierte Bild-Unteralgorithmus liefert eine Zwei-Breiten-Zerlegung ohne Mehrkosten; insbesondere gilt dies für nilpotente Endomorphismen. | H/N | Typ- und breitenfrei, beliebiger Körper. |
| **Dualität DH:** Bei paarweise unabhängigen Produkten sind beschriftete B-Palettenmorphismen genau die transponierten, gegenläufigen C-Palettenmorphismen. Ein kleinstes Gegenbeispiel muss mit jedem kürzeren exakten Testalgorithmus auf beiden Seiten Hom-orthogonal sein. | H/N | Vollständige Brent-Gleichung; Unabhängigkeit A⊗B des Ziels und A⊗C der Quelle. |
| **Alle fünf echten q>0-Gegenproben aus XIII haben einen echten naiven Breiten-Unteralgorithmus.** Vier davon waren außerdem auf A⊗C abhängig. Der 79er hat dagegen nur skalare Endomorphismen und keinen naiven Teilalgorithmus. | N | Diese sechs konkreten Verfahren; q>0 bleibt nach bloßer Ω-Neubasierung und Paarproduktkompression möglich. |
| XVs Sechs-Rahmen-Zeuge wird bereits durch Ω-Minimalität verworfen. Aber 108 andere lokale Paarungsmodelle überstehen auch diesen Test. Neuer lokaler Preis 2σ_{n,c}≤dim R_n. | H/N | Normalgruppenlokaler Anteil; Paarungsmodelle sind keine Brent-Verfahren. |
| Keine neue unbedingte numerische Steigungsuntergrenze; globaler Hom- bzw. Stabilitätsschluss fehlt. | Grenze | Nachtwert aus VII unverändert. |

**Mein Urteil:** Das Ideenscreening lohnt sich. Nicht wegen einer Übernahme des Langlands-Programms oder der behaupteten Quadrat-Matrixmultiplikationsexponenten, sondern weil es zu einem saubereren *globalen Objekt* führt, an dem echte Minimalität linear testbar wird. Der Körpertransport ist besonders wichtig: Wir müssen für die binäre asymptotische Frage nicht mehr ausschließlich über F₂ argumentieren. Wir müssen nur die 63 binären Projektivlabels der linken Matrix festhalten. Genau dadurch werden algebraische Starrheitsmethoden zugänglich, ohne den Körperunterschied wegzudefinieren.

## 1. Externes Screening (live, 2. Januar 2027)

| Quelle | Gelesener Teil und Transferentscheidung |
|---|---|
| [OpenAI math, Familie 379](https://github.com/openai/math/blob/main/lean/docs/379.md) und [README](https://github.com/openai/math/blob/main/README.md) | Ü: Dokumentation für tensor-geometrische und spektrale Methoden. Die euklidischen tensorbezogenen Preise sind nicht direkt ein Preis für unsere exakte, einseitig wachsende Breite. Keine Behauptung, dass ein Spektralsatz die Steigung liefert; Fremd-Lean nicht ausgeführt. |
| [Houxi Lü, Polynomial Separation of a Shared Tensor Leg, arXiv:2610.18914v1, §§1–2/Prop. 2.1](https://arxiv.org/html/2610.18914v1) | Ü: Im Original gelesen: gemeinsame Beine lassen sich durch Interpolation plus lokale Substitution für Degenerationen auftrennen. Benötigt hinreichend viele Körperelemente; die dortige Grenzoperation nutzt Tensorpotenzen. Das ist eine andere Grenzoperation als unsere Spaltenbreite. Konkrete Anregung: Welche Körpererweiterung ist **ohne irgendeinen asymptotischen Preis** bei festem A-Bein zulässig? Antwort KT unten. |
| [Peter Scholze, Shtukas over Spec(Z): Ein Jugendtraum, Dezember 2026](https://people.mpim-bonn.mpg.de/scholze/Jugendtraum.pdf), §§1.2–1.3, 4.4, 8 | Ü: Originalabschnitte gelesen. Ein Forschungsprogramm über gemeinsame Realisierungen, präzise Vergleichsabbildungen und Dualitäten, kein auf unsere Tensoren anwendbarer fertiger Satz. Die Gegenüberstellung zweier Realisierungen motiviert DH: B- und C-Paletten nicht unabhängig klassifizieren, sondern über das echte Brent-Diagramm identifizieren. Eine Analogie, keine Übernahme eines tiefliegenden Satzes. |
| [Alpöge–Anonymous–Claude, lesbare Ausgabe](https://github.com/AndrewVSutherland/alpoge-anon-claude), [Sutherlands Prüfbericht](https://math.mit.edu/~drew/alpoge-anon-claude/release/index.html), [Alpöges Homepage](https://alpo.ge/) | Ü: Repository-Übersicht und Prüfübersicht gelesen. 41 veröffentlichte Satzaussagen aus der Zahlentheorie, eigener Beweis/Comparator-Lauf hier nicht vorgenommen. Kein direktes Lemma für unseren binären Rang gefunden. Wertvoll ist die Trennung kanonischer Objekte/Definitionsbrücken von technischen Einzelresultaten. Ein weiterer Transfer dieses Gebietes ist derzeit hinter KT/ST/DH nachrangig. |
| [Peter Webb, Representations of Finite Dimensional Algebras, §§1.3, 3.4, 5.1](https://www-users.cse.umn.edu/~webb/oldteaching/Year19-20/Math8300Notes2019.pdf) | Ü: Quiver- und Endomorphismen-Formalismus. Direkter algebraischer Werkzeugkasten für unseren neuen ST-Ansatz. Kein Satz über Tensorrang daraus übernommen; die Brücke zur Brent-Identität ist nachstehend hergeleitet. |
| [Briët–Christandl–Leigh–Shpilka–Zuiddam, Discreteness of asymptotic tensor ranks, v4](https://arxiv.org/abs/2306.01718) | Ü: Originalabstract und Versionsstand gelesen. Diskretheit von bestimmten asymptotischen Tensorparametern in Tensorpotenzen ist keine Diskretheit unserer Grenzquotienten. Nicht als Beleg für rationalen/angenommenen Grenzwert verwenden. |

Keine dieser Quellen wird als externe Prüfung unserer neuen Aussagen ausgegeben. Kein neuer Konkurrenz- oder Prioritätsanspruch.

## 2. Der Körpertransport KT [H]

Sei K ein Körper, L eine Erweiterung, n,p fest, und P eine Palette von K-rationalen projektiven Richtungen in K^{np}, welche die Standardbasis enthält. Bezeichne R^P_L(m) die kleinste Länge einer exakten bilinearen Darstellung von ⟨n,p,m⟩ über L, deren sämtliche A-Faktoren in P liegen (Skalare im Erweiterungskörper dürfen in den B-Faktor absorbiert werden).

Setze λ^P_L=inf_{m≥1} R^P_L(m)/m. Durch Spaltenverklebung ist das auch der Grenzwert, sofern die Palette das Standardverfahren erlaubt.

**Satz KT.** Für jede Erweiterung L/K gilt λ^P_L=λ^P_K.

Für endliche Erweiterung vom Grad d: Eine K-Darstellung ist auch eine L-Darstellung. Umgekehrt beschränke die A-Eingaben einer L-Darstellung auf K und lese jede der m L-Spalten als d K-Spalten bezüglich einer K-Basis von L. Die B-Eingaben werden zu Elementen L^m, die Ausgaben werden in K-Koordinaten zerlegt. Jeder Einzelterm besteht nun aus genau einem K-Skalar α(A) und einem L-Skalar β(B). Seine Multiplikation benötigt höchstens d bilineare K-Produkte, eines pro K-Koordinate von β(B). Sämtliche Multiplikationen mit C-Koeffizienten sind K-linear. Daraus

    R^P_L(m) ≤ R^P_K(m),
    R^P_K(dm) ≤ d R^P_L(m).

Die zweite Ungleichung benutzt ausdrücklich die K-Rationalität des ersten Faktors. Infima geben KT. Für algebraische Erweiterungen liegen alle Koeffizienten jedes endlichen Verfahrens in einer endlichen Teilerweiterung. Für beliebige Erweiterung: Bei fixierter endlicher A-Liste sind die Brent-Gleichungen ein endliches polynomial beschriebenes Gleichungssystem über K. Eine Lösung über einer Erweiterung impliziert eine Lösung über dem algebraischen Abschluss bzw. einer endlichen algebraischen Erweiterung (maximales Ideal/Zariski-Lemma). Also gelten dieselben Schranken der Grenzinfima.

**Folgerung.** Für K=F₂ und die vollen 63 linken Labels dürfen wir die ganze asymptotische Behauptung über F₂̄ prüfen. Nicht jedoch die A-Faktoren beliebig über F₂̄ wählen. Ohne Palettenbedingung ist KT nicht behauptet. Insbesondere ergibt λ^{binär}_F₂̄ keinen Schluss λ^{frei}_F₂̄=λ_F₂. Für K=F₃ analog mit der F₃-Palette. So wird die Körperfrage zu einem Vergleich zweier konkret definierter Palettenprobleme, nicht zur Gleichsetzung der gewöhnlichen Ränge über unterschiedlichen Körpern.

[N] descent.py: Ein echter 79er wird über F₄ durch eine nichtbinäre Spaltenscherung transformiert, Brent exakt geprüft und dann in einen binären 158er bei m=32 zurückgeführt. Eine nichtbinäre Änderung des ersten Beines bewahrt zwar Brent über F₄, aber die unzulässige naive Rückführung verletzt Brent über F₂. Das ist eine Gegenprobe zur Verwendung des KT ohne Palette.

## 3. Globale Minimalität als strenge Stabilität [H]

Setze X=K^m, A=K^{3×2}, J=K², G=A⊗J mit dim G=12. Der Zielscheibenraum L₀⊂G hat Dimension 3 und Basis

    ℓ_i = e_{i,1}⊗e_1 + e_{i,2}⊗e_2,   i=1,2,3.

Ein Verfahren entspricht einem Raum S⊂G⊗X mit L₀⊗X⊂S, der von Produkten a⊗b, a∈P, b∈J⊗X, erzeugt wird. Die Kosten sind dim S: Aus den erlaubten Produkten lässt sich eine Basis auswählen, und jeder Zielscheibenvektor hat dann Koeffizienten, welche die C-Faktoren liefern. Nenne solche Räume zulässig. Keine bloße Quotientendimension ohne Erzeugbarkeit.

### 3.1 Bild/Quotient-Lemma TA

Für jedes W⊂X ist die Projektion S̄ nach G⊗(X/W) zulässig. Schreibe I_W=S∩(G⊗W). Dann dim S̄=dim S−dim I_W.

Falls I_W einen durch erlaubte Produkte erzeugten Unterraum S_W enthält, welcher L₀⊗W enthält, ist auch S_W zulässig. Also

    R^P_K(dim W)+R^P_K(m−dim W)
      ≤ dim S_W + dim S̄ ≤ dim S.                     (TA)

Es braucht weder eine Komplementwahl mit invariantem S noch eine direkte Summe von Tensorräumen im Sinne von Strassens Direktsummenvermutung. Nur der konkrete, unabhängige Produktraum und gewöhnliche Dimensionsrechnung. In einem optimalen Verfahren müssen dann alle Kostenungleichungen Gleichheiten sein.

Definiere einen Morphismus f:(X',S')→(X,S) als lineare Breitenabbildung mit (id_G⊗f)(S')⊂S. Sein Bild ist ein zulässiger Teilalgorithmus über im f: sowohl erlaubte Produkterzeugung als auch L₀⊗im f folgen durch die lineare Abbildung. Damit liefert jeder Morphismus nichttrivialen, echten Bildrang TA. Insbesondere auch ein nilpotenter Operator f:X→X; ein Idempotent ist nicht nötig.

### 3.2 Satz ST

Wähle zu einer gewünschten Schranke μ (etwa μ=54/11) ein Gegenbeispiel minimaler positiver Breite m mit r=dim S<μm. Für jedes 0<dim W<m gilt

    r−dim I_W ≥ R^P_K(m−dim W) ≥ μ(m−dim W),
    dim I_W ≤ r−μ(m−dim W) < (r/m) dim W.             (ST1)

Außerdem kann I_W keinen zulässigen Teilalgorithmus enthalten (TA). Jeder Morphismus einer zulässigen Quelle nach S hat daher Rang null oder m. Insbesondere ist jeder nichtnull Endomorphismus von S als Abbildung X→X invertierbar und sein Inverses erhält S (Dimension). Der Endomorphismenring ist eine Divisionsalgebra. Über F₂ ist sie eine endliche Erweiterung F_{2^d}; d teilt m und r. Über einem algebraisch abgeschlossenen Körper besteht sie nur aus Skalaren: f hat einen Eigenwert λ, also ist f−λI singulär und muss null sein.

**Die stärkere und kanonische Form** erhält man durch Quotientieren der Zielscheiben. H=G/L₀ hat Dimension 9 und D=S/(L₀⊗X)⊂H⊗X, dim D=r−3m. Da S das volle L₀⊗X enthält, ist es die Urbildmenge von D. Für jedes W gilt exakt

    dim(D∩(H⊗W)) = dim I_W − 3dim W.

ST1 ist deshalb die strikte Steigungsstabilität

    dim(D∩(H⊗W)) < (dim D/m) dim W       (0<dim W<m).   (ST2)

Mit neun Koordinatenprojektionen D→X ist dies eine strenge Kronecker-Quiver-Stabilität bezüglich des konkreten Dimensionsquotienten. Es ist nicht nur die Abwesenheit eines offensichtlichen Blocks.

Insbesondere für r<5m und m>1: für **jede** Gerade W, auch über dem algebraischen Abschluss,

    dim(D∩(H⊗W)) ≤ 1.

Ein Schnitt mit zwei unabhängigen H-Richtungen über demselben Breitenvektor ist also bereits verboten. Für jede 2D-Breite ≤3, für jede 3D-Breite ≤5 usw. Präziser ist stets ST1, das kleinere exakte Rangwerte verwenden kann. Aus gemischter F₂/F₄-Rangrechnung allein folgte dieses globale Auswahlkriterium zuvor nicht.

Der Raum D trägt weiterhin die endliche Palette: Für jedes erlaubte a sei H_a das Bild von a⊗J in H (Dimension 2). Die Projektion ist injektiv auf a⊗J, da kein Nichtnullvektor in L₀ über A/J Rang eins hat. D wird von seinen Schnitten mit H_a⊗X erzeugt. Umgekehrt ist diese Erzeugung allein noch nicht hinreichend: man muss in der Urbildmenge S die volle L₀⊗X durch erlaubte Produkte erzeugen. Das ist die echte Brent-Bedingung, nicht eine freie Quiver-Relaxation.

**Forschungsziel:** Zeige, dass diese besondere 63-Paletten-Zwangslage bei einem kritischen Defekt aus XIV/XV ST2 verletzt, oder eine echte kleine zulässige Bildmenge erzwingt. Allgemeine Quiver-Stabilität allein erlaubt große Dimensionen; daher kein automatischer endlicher Katalog. Dies ist eine neue globale Eingangsaussage und eine exakte Reduktion, keine endgültige Steigung.

### 3.3 Rechnung [N]

| Objekt | Breite/Kosten | dim End(S), gesättigt / beschriftet | Hom vom naiven 1er | Hom vom 79er |
|---|---:|---:|---:|---:|
| 79er | 16/79 | 1/1 | 0 | 1 |
| 79er + 1er | 17/85 | 2/2 | 1 | 1 |
| Doppel-79er | 32/158 | 4/4 | 0 | 2 |
| q_gen aus XIII | 10/80 | 1/1 | 1 | 0 |
| q_spez aus XIII | 28/194 | 1/1 | 22 | 0 |
| q_Grad2 aus XIII | 24/177 | 8/8 | 14 | 0 |

Der gesättigte Test berechnet für jedes A-Label die gesamte inverse Bildmenge B_a^sat={b:a⊗b∈S}; der beschriftete Test benutzt nur die tatsächlichen B_a-Spanne. Keine Enumeration von Endomorphismen notwendig: für jedes Paar von Quellgenerator und Annulatorzeile entsteht eine homogene lineare Gleichung in den d·m Einträgen von f. Der naive 1er läuft über die sechs Standardprodukte.

Zusätzlich vollständiger Test sämtlicher 65.535 binärer Geraden des 79ers: 65.454 mit Quotientenschnittdimension 0, 81 mit Dimension 1 und keine mit ≥2. Kein Vollständigkeitsanspruch über F₂̄ bzw. über mehrdimensionale Schnitte. Doppel-79er erfüllt den kleinen Linientest stichprobenartig, besitzt aber natürlich einen zulässigen 16er-Schnitt. Das demonstriert die Notwendigkeit höherer Breitenstabilität.

Ein echter nilpotenter Endomorphismus des Doppel-79ers (zweiter Block nach erstem, erster nach null) liefert 158=79+79. Der naive Block und der 79er werden auch nach binärer Spaltenscherung wiedergefunden. Ein falscher Rang-eins-Operator am 79er wird verworfen.

## 4. Der globale zweiseitige Dualitätssatz DH [H]

Für zwei exakte Verfahren I,J über denselben A-Labels (gleiche Normierung; unterschiedliche Breiten und Multiplizitäten erlaubt), schreibe B_a^I bzw. C_a^I für die beschrifteten B- und C-Unterräume. Die C-Vektoren stehen im dualen Breitenraum zur B-Realisierung. Sei f:X_I→X_J.

**Satz DH.** Wenn A⊗B in J unabhängig und A⊗C in I unabhängig sind, dann

    (id_{K²}⊗f) B_a^I ⊂ B_a^J  für alle a
    genau dann, wenn
    (id_{K³}⊗f*) C_a^J ⊂ C_a^I  für alle a.

Herleitung: Schreibe E_I=K^{r_I}, E_J=K^{r_J} als Stellenräume, J_B^I:E_I→A⊗J⊗X_I als die jeweilige Produktabbildung und J_B^I C_I^*=L_I für die Zielscheibenabbildung. Aus B-Erhalt entsteht eine blockdiagonale (nach dem Label, also zwischen gleichen Labels) Abbildung M:E_I→E_J mit J_B^J M=(id⊗f)J_B^I. Die Natürlichkeit des Zielscheibenraums liefert

    J_B^J M C_I^* = (id⊗f)L_I
                  = L_J (id_{K³}⊗f)
                  = J_B^J C_J^* (id_{K³}⊗f).

Wegen Injektivität von J_B^J kann gekürzt werden. Dualisieren ergibt (id⊗f*)C_J=C_I M*, also C-Erhalt labelweise. Umgekehrt derselbe Schluss mit den Rollen B und C vertauscht und der Injektivität von J_C^I. Dies ist eine Gleichheit von Hom-Räumen, nicht nur eine Dimensionsschranke; braucht die vollständige Brent-Kopplung.

Bei einem kleinstbreiten Gegenbeispiel zu μ gilt TA auch in der transponierten C-Realisierung. Für jedes kleinere echte Testverfahren mit beiderseitiger Produktunabhängigkeit folgt:

    Hom_B(Test,Gegenbeispiel)=0=Hom_B(Gegenbeispiel,Test),
    und dieselben Aussagen für Hom_C.

Die zweite Gleichheit folgt aus DH und der ersten Gleichheit auf C-Seite. Damit lässt sich Minimalität gleichzeitig von beiden Seiten beschreiben. Für gesättigte Paletten ist TA allgemeiner anwendbar; DH ist ausdrücklich eine Aussage über beschriftete Paletten.

[N] dual.py prüft die tatsächliche Matrixtransposition der beiden berechneten Hom-Räume. Für 79er, Doppelblock, naiven Block und q_gen (80er) stimmt die Gleichheit. Für q_spez und q_Grad2, deren A⊗C-Faktoren abhängig sind, ergibt sich nur die richtige Inklusion: z.B. beim 194er End_B-Dimension 1 gegenüber End_C-Dimension 353. Diese echten Brent-Darstellungen sind Gegenproben gegen DH ohne die Unabhängigkeit.

## 5. Angriff auf die bisherigen Nachtgegenproben [N/H]

Alle fünf echten q>0-Beispiele aus XIII wurden auf TA, sämtliche Paarprodukt-Unabhängigkeiten und Rang-eins-A-Sättigung geprüft. Sie sind bewusst keine Minimalverfahren.

| m/r | σ₃, q_F4 vorher | Dim Hom_B vom naiven 1er (gesättigt) | Quotient m'/r' nach gleichzeitigem Abziehen des gesamten naiven Bildraums | r nach dreiseitiger Paarprodukt-Kompression |
|---|---:|---:|---:|---:|
|10/80|24,1|1|9/74|80|
|28/194|27,1|22|6/52|186|
|24/177|50,1|14|10/86|170|
|60/417|62,1|45|15/126|402|
|102/696|86,1|84|18/150|663|

Für den Bildraum W des naiven Testverfahrens gelten 6dim W+dim S̄≤r, weil der Standardraum auf W in S liegt. Die Quotienten wurden als echte Brent-Verfahren rekonstruiert. σ₃ und q_F4 wurden nach der Quotientierung und Kompression erneut nachgerechnet; q_F4=1 bleibt in diesen Quotienten bestehen. Allerdings ist dies nach wie vor keine Gegenprobe zu ST, da die ursprünglichen Lösungen zu lang waren und echte Teilalgorithmen haben.

Paarprodukt-Kompression: Ist ein Produkt zweier Beine von den übrigen abhängig, werden die Koeffizienten im dritten Bein umverteilt und ein Produkt gestrichen; iteriere alle drei Beine. Vier der fünf früheren q-Beispiele waren schon auf A⊗C abhängig. Der generische 80er hat alle drei Produktfamilien unabhängig **und** nur skalare Endomorphismen, bietet jedoch einen echten naiven Bild-Unteralgorithmus. Damit ist das globale TA-Kriterium strikt wirkungsvoller als die bloße Suche nach Endomorphismen oder Paarproduktabhängigkeiten.

Ω-Neubasierung: In einem minimalen Verfahren kann man, ohne mehr Produkte zu benutzen, eine Basis des Produktraums wählen, welche den gesamten von Produkten mit rang-eins-A erzeugten Raum zuerst ausschöpft. Bei minimalem Ω hat deshalb jedes Produkt mit rang-eins-A Nullkoeffizienten auf allen Ω-Stellen. Die Rechnung rebasis.py zeigt: Alle fünf früheren q-Beispiele haben bereits minimale Ω-Zahl relativ zu ihrem eigenen Produktraum. Diese Neubasierung allein erledigt q daher nicht.

## 6. Direkter Anschluss an XV: Austauschfilter und lokaler Preis [H/N]

Nimm Δ=0 aus XIV beziehungsweise den lokalisierten Kern bei Δ>0. Fixiere eine Normalenebene L_n≅F₂². Die sechs invertierbaren Rahmen A_a∈GL₂(F₂) haben B-Räume E_a⊂W_n, erzeugt durch die Stellen mit diesem Label. Setze R_n=ker(⊕ E_a→W_n), ℓ=dim R_n. Die A⊗B-Produkte sind unabhängig.

Wähle bei minimaler Länge die kleinste Ω-Zahl. Ist Rang(A_a+A_b)=1 und E_a∩E_b enthält b≠0, so ist (A_a+A_b)⊗b ein neues erlaubtes rang-eins-A-Produkt im Spann, mit nichtnull Koeffizienten auf Ω. Ein Basiswechsel würde Ω verkleinern. Also E_a∩E_b=0. Das sind die neun Paare der beiden GL₂(F₂)-Dreierklassen.

Für einen inneren Punkt c∈F₂²\{0} paaren sich die sechs Rahmen nach A_a c=P, P∈L_n\{0}; jeweils zwei Rahmen mit demselben P haben rang-eins-Differenz. Schreibe V_{P,c}=E_{a(P,0)}⊕E_{a(P,1)} im gemeinsamen W_n. In einem reinen Richtungsnullvektor aus XV müssen die drei Summen der B-Vektoren (je P) gleich sein, da die drei Nichtnullpunkte genau eine Dreierrelation haben. Weil jedes Paar direkt ist, bestimmt dieser gemeinsame Wert w die Koeffizienten eindeutig. Umgekehrt liefert jeder Wert in allen drei Paarsummen den reinen Kernvektor. Somit

    σ_{n,c} = dim ⋂_{P≠0} V_{P,c}.                    (PI)

Die beiden Projektionen in den Relationenkern R_n (multipliziere punktweise mit den beiden Koordinaten von A_a c) sind injektiv und ihre Bilder disjunkt: Gleichheit der Bilder bedeutet nach Beschränkung auf die jeweils nur einmal aktive P-Gruppe, dass der gemeinsame Wert w null ist. Dies liefert

    2σ_{n,c} ≤ ℓ.                                    (PR)

Summation über alle drei c und alle n liefert unter den Eingängen von XIV/XV bei Δ=0 den Preis σ₃≤3ε/4; mit deren Lokalisierungsverlust bei Δ>0 gilt sicher σ₃≤3ε/4+84Δ. Kein neuer unbedingter Steigungswert folgt bisher aus dieser Zeile.

[N] Vollständige kleine Gegenprobe: Für sechs Rahmen mit je einer Stelle und dim R_n=2 werden alle 651 Relationsräume untersucht. 410 mit positivem σ₃, 237 mit unabhängigen Produkten; nur 21 überstehen das Verbot aller rang-eins-A-Produkte im reinen Normalengruppenraum. Der ursprüngliche XV-Zeuge R=span(3,13) fällt; dort liefern die beiden ersten Rahmen einen unmittelbaren Austausch. Allerdings überstehen unter den 21 R-Räumen genau 108 Paare (R,U_C) den vollen lokalen F₄-Paarungstest aus XV. Ein neuer Gegenzeuge hat R=span(7,42), U_C=span(9,38), σ₃=1 in der dritten Richtung. Das sind nach wie vor **nur lokale Paarungsmodelle**, keine wirklichen Brent-Verfahren. Der lokale Austauschfilter allein schließt Δ=0 nicht.

Ein stärkerer Preis σ₃,normal≤dim R_n hielt in der vollständigen skalaren Sechs-Stellen-Rechnung und den 14.000 deterministisch erzeugten Mehrkanalmodellen (nur akzeptierte Konfigurationen relevant, siehe Referenz). Er ist **vermutet**, nicht hergeleitet. Die noch stärkere Schranke 2σ₃,normal≤dim R_n ist schon im skalaren Katalog widerlegt (sechs Zeugen). Es wäre wenig lohnend, diese Kataloge noch weiter auszubauen. Die zentrale fehlende Information ist ST2 bzw. TA/DH aus dem wirklichen globalen Zielraum.

## 7. Empfehlung und genaue Resthürde

1. **KT/ST unabhängig gegenlesen, zuerst.** Sind sie richtig, können wir die Steigungspalette über einem algebraisch abgeschlossenen Körper behandeln. Das verschiebt die Beweisfrage von binären Beliebigbreiten-Katalogen zu engen, streng stabilen Palettenräumen; selbst wenn die formale Größe nicht sinkt, werden algebraische Strukturmethoden erstmals direkt legitim.
2. **DH und ST2 an XIV/XV koppeln:** Bei Δ=0 kennt man alle Normalenblöcke der beiden Auffaltungskerne. Ein kritischer Farbnullraum muss nun entweder einen gemeinsamen nichtskalaren Operator oder einen echten Bild-Unteralgorithmus liefern, oder eine Breite W mit zu großer Schnittdimension im 9-dimensionalen Zielquotienten. Konkret: aus den lokalen Dreifach-Schnitten (PI) einen gemeinsamen Breitenvektor mit zwei unabhängigen H-Richtungen erzeugen. Ist das unmöglich, möglichst präzise charakterisieren, wie alle drei inneren Farben die strenge Stabilität erhalten.
3. **Konstruktive Gegenrichtung:** Mit KT gezielt nach über F₄/F₈ oder dem algebraischen Abschluss realisierten Verfahren suchen, die für A nur binäre Labels benötigen. Der lineare Breitenrücktransport kostet exakt keinen Steigungsfaktor. Die bekannten nichtbinären Pappus-/Kernsatz-Konstruktionen sind dadurch nicht automatisch heruntergezogen. Die alte Zahl 79/16 und die nichtbinäre 54/11 bleiben getrennt. Nur bei einer tatsächlich binären Palette könnte dieselbe günstige Relation auf F₂ übertragen werden.

**Endstand:** Keine exakte Rate und kein neuer unbedingter Zahlengewinn. Aber erstmals ein vollständiger, typfreier Minimalitätstest, welcher alle früheren echten q-Gegenproben auf echte Teilalgorithmen reduziert, plus exakter Körpertransport für die ganze Grenzwertfrage. Ein Angriff über die neue Stabilitätsbedingung ist aus meiner Sicht deutlich aussichtsreicher als noch eine kleine LP-Schärfung.

### Reproduktion

ZIP: Python-Standardbibliothek, POSIX run.sh, SHA256SUMS, Referenzausgabe ohne Zeiten. Die verwendeten 79er- und q-Daten stammen aus den früheren Nachtangriffen (XIII–XV); die Brent-Rekonstruktion wird im Prüfer wiederholt. Eigene Tests: descent, pilot, dual, controls, stable, peel, rebasis, allpairs, normal_exchange, normal_price, pure_project, multicheck und actual_local. Keine unabhängige Gegenlese, kein Lean. Keine Kontaktaufnahme/Veröffentlichung.
