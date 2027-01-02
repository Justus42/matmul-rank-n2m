Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: generisches Kanalbüschel, Kettenlänge zwei und Achsenstarrheit

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand main [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), ausschließlich lesend; Fortsetzung der Lieferung `N2M_SECHZEHN_LINEARE_MEHRKANALKOPPLUNG_DOT.md` (XIII). H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean fehlen.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **GEN: F4E gilt mit Parameter s, nach Multiplikation mit s(s+1), als Polynomidentität.** | H/N | alle Breiten; auch über dualen Zahlen, nicht nur F₄ |
| **K3: Drei verkettete Gewichtspaare erzwingen λ₁+λ₂∈C.** | H/N | beliebige Breite und zusätzliche Relationsektoren, keinerlei Lokalitätsannahme an die drei z |
| **Bei c=0 hat das Gewichtsbüschel nur einfache Achsen und linke Ketten der Länge höchstens zwei.** | H | rechte Nullketten fallen, beliebige Dimension; elementarer Beleg ohne Kronecker-Klassifikation |
| **AP: mindestens b−3d−7c gute Achsendimensionen; alternative Preiszeile 3 rank(f)+a≥7b−3min(2e_act,δ)−7c−3σ₃.** | H/N | alle Defekte, d=b−dim K′, a wie unten |
| **Einfarbiger Sättigungsrest:** Bei c=0, dim K′=b und einer einzigen Achse zerlegt sich Λ in feste äußere Richtungen mit zentraler Farbe. | H/N | keine Punktdirektheit vorausgesetzt |
| **Echter neuer 38/189-Kontrollalgorithmus, k=1, straff, punktdirekt, c=0, b=3 mit linkem Rest der Dimension zwei.** | H/N | Nicht als minimal oder als neuer Rekord behauptet; widerlegt pauschale Elimination des linken Restes sogar bei positiver Einsparung |
| **Rechter affiner Transport UT:** unprojizierte lokale Y-Kopplung mit reinem Hamming-Fehler. | H/N | alle unabhängigen Verfahren; punktdirekte Farbspannen ⇒ exakt unprojiziert |
| Allgemeiner Sechzehnersatz | V | bleibt offen, keine neue unbedingte Steigungszahl |

**Urteil.** Der wichtigste Schritt ist K3: Ein festes, nur 13-dimensionales skalares Relationsmodell erzeugt eine Klassenrelation aus jeder dreigliedrigen Kette. Dadurch wird der gesamte linke Rest des neuen Mehrkanalbüschels auf Kettenlängen eins und zwei beschränkt, nicht nur beim 79er oder einer kleinen Breite. Die resultierende Achsen-/Rang-Dichotomie ist scharf an einem eigens rekonstruierten echten straffen 38/189-Verfahren. Sie zeigt zugleich, warum die verbliebenen kurzen Linksblöcke nicht einfach als formale Artefakte verschwinden können. Es fehlt ein Preis für deren tatsächliche Punkt-Farb-Geometrie gegen das Einsparungsbudget, oder für eine Verringerung des Achsenrangs im minimalen Gegenbeispiel.

## 1. Eingänge [Ü]

Notation XIII: Λ volle Ω-Punkt-Farb-Gruppenrelationen, b=dimΛ; C=Λ∩K_cl, c=dim C. Das Gewichtspaar eines z∈Λ³ lautet

    A(z)=w₀(z), B(z)=w₁(z), w_d(z)_t=P_{t,d}·z_t,
    w₂=A+B.

Hier sind A,B **Abbildungen auf einem Koeffizientenraum**, keine Brent-Eingabefaktoren. Der Raum K′={z∈Λ³: A(z),B(z)∈Λ} und das Büschel (A,B):K′→Λ² sind der Gegenstand. Schreibe k′=dim K′, d=b−k′. d ist bei c=0 nichtnegativ, allgemein kann es negativ sein. Weiter wie XIII: R_d=Πw_d, R=(R₀,R₁,R₂), f=(f₀,f₁,f₂) die tatsächlichen Kompensatoren auf W_val. e_act=dim ker Π|Ω−b, δ die Summe der reinen Ω-Punktdefekte getrennt nach Farben. σ₃ ist der gemeinsame Y-Ergänzungsdefekt.

Aus XIII, NM0: dim ker(A,B) auf Λ³ ≤ c. Das gilt auch auf K′ und nach jeder Körpererweiterung. Roher Kompensatorkern K=ker R: dim K−dim K′≤D₀=min(2e_act,δ). Die tatsächliche gemeinsame Y-Ergänzung kann höchstens σ₃ Rangdimensionen von R kosten. Für alle P spannt die Vereinigung der drei tatsächlichen Kasten-Koeffizientenräume U_{P,c} den ganzen Raum Λ*, falls c=0 (Fehlpunktsatz C_P⊂C). Diese Herleitungen sind in XIII vollständig enthalten. Für die neuen Sätze GEN und K3 braucht man lediglich die Gruppengleichungen und den Klassenquotienten.

## 2. Generisches Extraktionszertifikat [N/H]

Im unveränderlichen Format von F4E (XIII) sei p,q,r=p+q ein geordneter binärer Rahmen, n=p×q. Jetzt arbeitet man im Polynomring F₂[s]. Gesucht sind 21 polynomiale 3×4-Matrizen g_{P,c}(s) mit folgenden Identitäten unter den beiden Bedingungen

    p·z=s w, q·z=w.

Schreibe g₀=g_{p,0}(z,w), g₁=g_{q,1}(z,w), g₂=g_{r,2}(z,w). Dann soll gelten

    n·g₀=n·g₁=n·g₂,
    g₀+g₂=αp+γr, g₁+g₂=βq+γ′r,
    γ+γ′=s(s+1)w.                                        (GEN)

**Zertifikat:** Polynomgrad≤2 genügt. Die lokale Lösungsmenge hat über F₂[s] die Basis (n,0) und (s u+v,1), wobei p·u=1,q·u=0,p·v=0,q·v=1. Prüfe deshalb die Koeffizienten der beiden polynomiellen Zustände, statt Werte von s einzusetzen. Der binäre Prüfer baut 756 Unbekannte (21×3×4×3 Koeffizientenbits), 1008 Gleichungen auf; Koeffizientenrang und augmentierter Rang beide 370. Er extrahiert eine Lösung und setzt sie auf allen 84 polynomialen Basiszuständen nochmals direkt ein. Die zweiteilige Basiszerlegung ist zulässig, weil n·g gleich ist und die äußere Ebene von p,q,r exakt n⊥ ist. Ein Kontrollversuch mit unskaliertem w bei Grad≤2 ist inkonsistent (370 gegen 371); das ist ausdrücklich kein Beweis gegen sämtliche höheren Grade. GEN selbst gilt als Identität in s, nicht als Extrapolation von Werten im F₄.

**Anwendung:** Sei z∈K′, A(z)+s B(z)=0 über einem beliebigen kommutativen F₂-Algebra R, also beispielsweise einem Erweiterungskörper oder R=F₂[ε]/ε². An jeder Stelle erfüllt (z_t,w_t) mit w=B(z) die Bedingungen GEN. Alle vier globalen Koeffizientenlisten gehören zu Λ⊗R. Die Gruppensummen des g-Systems verschwinden, weil es fest pro Kasten R-linear ist. Modulo V₀ bleibt pro Stelle γ+γ′ mal ihre Klasse. Folglich

    **s(s+1) B(z) ∈ C⊗R, wenn (A+sB)z=0.**                (PEN)

Die Verwendung von R ist zulässig, weil eine F₂-lineare Kernelidentität tensorisiert mit jedem F₂-Vektorraum exakt bleibt. Bei s≠0,1 über Körpern und c=0 folgt B(z)=0 und A(z)=0, sodann z=0 aus NM0. Somit hat das Büschel bei c=0 außerhalb der drei binären projektiven Werte keinen Kern. Der Wert ∞ wird durch Vertauschung der beiden ersten Farben berücksichtigt.

### 2.1 Die drei Achsen schneiden sich nur im Klassenfehler [H]

Seien w_i=A,B,A+B und K_i=ker w_i auf K′. Setze L_i=w_j(K_i)⊂Λ, j≠i; die Wahl des anderen j spielt keine Rolle. Behauptung:

    **L_i∩im w_i ⊂ C.**                                  (AX1)

Beweis für i=0 (die anderen durch Farbpermutation): v∈L₀∩im A, also A x=0, B x=v=A y. In R=F₂[ε]/ε² gilt (A+ε B)(x+ε y)=0. PEN ergibt ε(1+ε)B(x+ε y)=εv∈C⊗R, mithin v∈C. Das ist gerade der Ausschluss einer nichttrivialen Jordankette außerhalb des Klassenfehlers. Anders als ein bloßer Test der Eigenwerte im F₄ kontrolliert diese Rechnung auch Vielfachheiten.

## 3. Kurzer universeller Kettenausschluss [N/H]

Seien z⁰,z¹,z²∈K′ mit

    A z⁰=λ₀, B z⁰=λ₁=A z¹, B z¹=λ₂=A z², B z²=λ₃,
    λ_j∈Λ.

Die λ_j müssen nicht unabhängig sein. Die neun Koordinaten von z⁰,z¹,z² dürfen **beliebige** Elemente des gesamten Λ sein, auch außerhalb der vier λ-Richtungen. Behauptung:

    **λ₁+λ₂ ∈ C.**                                       (K3)

Es gibt einen festen linearen Beleg im formal freien Raum von 13 Variablen (λ₀,λ₁,λ₂,λ₃,z⁰_1,…,z²_3). Je Rahmen gelten die sechs Gleichungen p·zʲ=λ_j,q·zʲ=λ_{j+1}, j=0,1,2. Der zulässige skalare lokale Zustandsraum hat Dimension7. Gesucht werden wieder 21 lineare 3×13-Matrizen g_{P,c}. Sie müssen für alle diese Zustände normale Gleichheit und den Klassenkoeffizienten γ+γ′=λ₁+λ₂ liefern. Das binäre System besitzt 819 Unbekannte, 882 Gleichungen, beide Ränge 381. `chain_certificate.py` extrahiert eine Lösung und prüft unabhängig **alle 42·2⁷=5376 Zustände** durch erneute Auflösung der Basen (p,r),(q,r). Die Gleichungen gelten auf der gesamten freien Vorlage. Deshalb bleiben sie wahr, wenn die dreizehn globalen Listen im wirklichen Λ beliebig abhängig sind. Summiere das g-System wie bei GEN: Gruppenrelationen lassen die Summe verschwinden, Klassenrelation ist λ₁+λ₂. Dies gibt K3 ohne jede Fallauflistung in der tatsächlichen Breite.

Ein entsprechender Versuch mit nur zwei Kettengliedern und dem Ziel λ₁+λ₂ hat Ränge 267/268 und funktioniert nicht. Die beiden unten rekonstruierten Linksblöcke zeigen, dass Länge zwei wirklich vorkommt. Die vorher getesteten lokalen Kettenmodelle sind durch K3 vollständig überholt; insbesondere ist **keine Annahme der Bandbreite der z-Koordinaten** mehr nötig.

## 4. Quantitative Achsen-/Rang-Dichotomie [H]

Wir spalten die guten Anteile der Achsen auch bei c>0 direkt ab. Setze d₀=dim ker(A,B)≤c, c_i=dim(L_i∩C). Wähle je i ein Komplement L_i^g zu L_i∩C in L_i und K_i^g⊂K_i als isomorphes Urbild unter dem anderen w_j. Definiere

    a=Σ_i dim L_i^g = Σ_i (dim L_i−c_i).

Wegen AX1 schneidet L_i^g den Raum im w_i+(L_i∩C) nur in null. Denn dessen Schnitt mit L_i ist bereits in C. Wähle also eine Projektion π_i:Λ→L_i^g, die im w_i und L_i∩C annihiliert. Für j≠i gilt L_j⊂im w_i, somit annihiliert π_i die beiden anderen guten Achsen. Durch die drei Projektionen ergibt sich eine direkte Zerlegung

    Λ = (⊕_i L_i^g) ⊕ Λ_r.

Auf K′ erzeuge die entsprechende Projektion auf K_i^g, indem man zuerst w_j, j≠i, dann π_i und schließlich das inverse Isomorphismusstück w_j|K_i^g anwendet. Sie ist unabhängig von der Wahl j≠i, weil deren Differenz w_i ist. Die drei Projektionen annihilieren sich paarweise. Daher **spalten die guten Achsen auch funktoriell im Büschel ab**:

    K′ = (⊕_i K_i^g) ⊕ K_r,   alle w_i(K_r) ⊂ Λ_r.

k=dim K_r=k′−a heißt hier Restdimension, nicht die Einsparung 5m−r. Codimension dim Λ_r−k=b−k′=d. Auf K_r hat jedes w_i einen Kern der Dimension höchstens d₀+c_i: das Bild des anderen w_j einer solchen Nullrichtung liegt in L_i und im Kern π_i, also in L_i∩C; der gemeinsame Nullkern kostet d₀.

### 4.1 Zählung mit K3, ohne kanonische Büschelform [H]

Betrachte den tatsächlichen Kettenraum der Tripel (x,y,z)∈K_r³ mit Bx=Ay, By=Az. Zwei Bedingungen in Λ_r kosten höchstens 2dim Λ_r, also hat er Dimension mindestens k−2d.

Gemäß K3 bildet dieser Raum durch (x,y,z)↦(A+B)y in C ab. Sein Kern hat Dimension höchstens

    dim ker(A+B)|K_r + dim ker A|K_r + dim ker B|K_r,

weil man zuerst y und dann die beiden äußeren Lösungen wählt. Mithin dim Kettenraum≤c+3d₀+c₀+c₁+c₂≤7c. Folglich

    **k′−a ≤ 2d+7c,   a ≥ b−3d−7c.**                     (AP)

Das Argument arbeitet direkt mit echten Koeffizientenlisten. Keine Kroneckerform, keine Begrenzung auf kleine Kanaldimension, keine Annahme an die Klassenunabhängigkeit außer den ausgewiesenen Fehlerpreisen. Insbesondere bei c=0: Nach Abspaltung der drei einfachen Achsen hat das rechteckige Restbüschel alle Kombinationen über jedem Erweiterungskörper injektiv (PEN und AX1); drei aufeinanderfolgende Kettenglieder sind unmöglich, weil K3 mittlere Gleichheit erzwingt und A+B dort injektiv ist. Im üblichen Matrixbüschelbild können also nur leere, ein- und zweigliedrige linke Blöcke verbleiben. Der Rangbeleg oben benötigt dieses Standardbild nicht. Für d=0 bleibt überhaupt kein Rest.

### 4.2 Preis für offene Achsen [H]

Da dim K−dim K′≤D₀=min(2e_act,δ), gilt rank R≥2b+d−D₀. Mit AP und rank f≥rank R−σ₃:

    **3 rank f + a ≥ 7b −3min(2e_act,δ) −7c −3σ₃.**     (AY)

Der Gewinn gegenüber YK aus XIII ist strukturell: fehlende Achsen werden zu tatsächlichen zusätzlichen gewichteten Y-Kanälen. Bei c=0 und einem Rest vom Umfang 2d ist die Dimensionenschranke scharf (siehe 38/189). Für eine bessere allgemeine Steigung muss man die zusätzliche Y-Rangdimension bzw. die Achsengeometrie nun in den bisherigen Gruppen-/Breitenpreis überführen. Eine unbedingte neue LP-Schranke wird nicht beansprucht.

## 5. Einachsiger Sättigungsrest: feste äußere Richtungen [H/N]

Nehme c=0, dim K′=b und nur eine Achse, etwa w_i=0 auf K′. Die anderen beiden w sind gleich und identifizieren K′ isomorph mit Λ. Unter dieser Identifikation sind die drei Koordinaten von z Endomorphismen Z₁,Z₂,Z₃ von Λ; arbeite auf H=Λ* mit transponierten Operatoren. Für jedes f_t im Kasten (P,c′) gilt

    Z(P)^* f_t = (1−δ_{c′,i}) f_t,  Z(P)=Σ_j P_j Z_j.

Da für jedes P die drei Kastenräume den ganzen H aufspannen (Fehlpunktsatz mit c=0), ist jedes Z(P)^* ein Projektor, unabhängig von seiner Darstellung. Wegen Z(P+Q)=Z(P)+Z(Q) folgt aus der Idempotenz AB+BA=0, also kommutieren diese Projektoren. Sie sind über F₂ simultan diagonalisierbar, z.B. durch nacheinander Aufspalten in Bild und Kern; alle anderen erhalten beide. Zerlege Λ* (und dual Λ) in die sieben nichtnulligen Richtungssektoren v∈F₂³. Auf einem Sektor gilt Z(P)^*=(v·P)I. Jeder Rahmen mit dort nichtnulligem Koeffizienten hat

    v·P_{t,i}=0,   v·P_{t,j}=1 für die beiden anderen j.

Der Nullsektor tritt nicht auf, denn auf jedem tatsächlich beitragenden Rahmen sind zwei Werte 1 und die f_t spannen Λ*. Somit fehlt die Normale v auf ihrem Richtungssektor, und auf der zentralen Geraden v⊥ haben die auftretenden Rahmen genau die konstante zentrale Farbe i. Das erklärt den beobachteten K4-Typ der 79er- und 109er-Daten durch das Büschel, statt ihn als zusätzliche Voraussetzung einzusetzen. Bei mehreren Achsen wurde die Invarianz ihrer Sektoren unter den Z_j nicht hergeleitet; eine einachsige Rechnung darf nicht blind auf gemischte Achsen übertragen werden.

## 6. Echter Linksblock trotz straffer positiver Einsparung [H/N]

Die neue Schranke k≤2d darf nicht zu k=0 verschärft werden. Zwei unabhängige konkrete Gegenproben werden konstruiert (nicht gegen 79/16). Konstruktion im Detail:

1. Für ℓ=1 bzw.2 wähle den formalen Koeffizientenraum der ℓ+1 unabhängigen λ_j. Die Komponenten von z^j als Bitmasken in diesem Raum sind für ℓ=1 `(0,1,2)` und für ℓ=2 `(0,1,2,6,2,2)`. Auf jedem der 42 Rahmen löse p·z^j=λ_j,q·z^j=λ_{j+1} als lineare Nebenbedingung auf dessen Koeffizientenvektor f. Nimm eine Basis dieses Raums als Ω-Stellen.
2. Gib jeder Stelle zwei freie formale Rechtsendpunkte. Quotientiere nach sämtlichen durch die gewählten f-Bits vorgegebenen Punkt-Farb-Gruppengleichungen. Die Breite ist 39 bzw.45, o=32 bzw.39; die Ω-Klassen sind unabhängig, bei beiden ist der tatsächliche Λ-Rang genau ℓ+1. Die beobachteten vollständigen K′ (nicht nur eingebettete Ketten) haben Dimension ℓ.
3. Reduziere die Rechtsbreite durch eine feste Folge von acht bzw. sieben ein-dimensionalen Quotienten. Für jeden Schnitt u prüfe exakt den Klassenerhalt:

       dim((V⊗u)∩(D_Ω+Klassen)) = dim((V⊗u)∩D_Ω).

   Der Prüfer enthält die tatsächlich gefundenen Bitmasken der Quotienten in der jeweiligen Basis. Er reproduziert die Reihe ohne Heuristik und prüft den Klassenerhalt in jedem Schritt.
4. Fülle den eventuell fehlenden Klassenspann durch Punktgeneratoren außerhalb des vorhandenen D_Ω+Klassen-Spanns (dadurch bleiben sämtliche Ω-Klassen unabhängig). Für jede Farbe nimm eine Punktgeneratorbasis und ergänze die beiden passenden reinen Y-Verfahren. Wähle eine unabhängige Basis der Produkte A⊗B, rekonstruiere sämtliche C-Koeffizienten, prüfe alle Brent-Einträge. Es bleiben sämtliche Ω-Stellen erhalten.

| Modell | m/r vorher | m/r komprimiert | b | dim K′ | gute Achsen | Klassen-/Farbdefekte nach Kompression |
|---|---:|---:|---:|---:|---:|---|
| Linksblock 1 |39/202|31/155|2|1|0|σ₁=0, ξ=1, σ₃=1; k=0|
| Linksblock 2 |45/231|**38/189**|3|2|0|**σ₁=σ₂=σ₃=θ=ξ=ΔΩ=0, e_act=0, k=1**|

Der 38/189 hat Rate 189/38≈4,973684, also keine Verbesserung gegenüber 79/16. Er ist ausdrücklich nicht als minimal behauptet. Er widerlegt aber die Behauptung, alle straffen (sogar punktdirekten), unabhängig-klassigen Verfahren mit positiver Einsparung hätten ausschließlich Achsen. Seine Dimensionsbilanz AP ist exakt scharf: b=3, d=1, k_rest=2, a=0, rank R=7. Durch direkte Summe mit beliebig vielen 79ern könnte eine Regel, die nur die Nähe der Rate zum Ziel und keine Breitenminimalität berücksichtigt, ebenfalls nicht pauschal den kurzen Linksblock ausschließen.

**Exakte Grenze der Quotientenroute an den beiden konkreten Endmodellen:** Im verbleibenden D_Ω sei G_P^all={x:P⊗x∈D_Ω}. Bei beiden Endmodellen haben die 21 paarweisen Schnitte dieser sieben Räume Dimension null. Beim ersten hat D_Ω+Klassen Kodimension 0, beim zweiten Kodimension 1. Ein weiterer klassenerhaltender Rechtsquotient entlang einer nichtnulligen Geraden verlangte deshalb mindestens drei bzw. zwei unabhängige äußere Richtungen mit demselben rechten Wert in D_Ω, unmöglich. Jeder größere klassenerhaltende Quotient müsste auch jede darin enthaltene Einzelgerade erhalten. Daher gibt es aus diesen **konkret erreichten** Ω-Modellen keine weiteren klassenerhaltenden Rechtsquotienten, auch nicht als Mehrdimensionaler; das ist keine globale Optimalaussage über andere Schnittrouten, Klassenwechsel oder neue Algorithmen.

## 7. Unprojizierter affiner Y-Transport [H/N]

Eine Zusatzverbesserung an XIII: Der lokale Doppelnachbartransport lässt sich auch im wirklichen Rechtsraum X formulieren, ohne den gemeinsamen Transporter F. Verwende W_val und die echten Kompensatoren f_d aus XIII. Ersetze in L_{P,c}, E_{P,c,d} die projizierten h durch die jeweiligen tatsächlichen x_{t,c}; nenne die so erhaltenen Abbildungen ℓ_{P,c}, e_{P,c,d}. Die gewichtete Ω-Summe ℓ ist wieder unabhängig davon, welcher der zwei anderen d gewählt wird. Die echte Gleichung Π(Y_d) f_d=R_d liefert

    Σ_P P⊗(e_{P,c,d}+ℓ_{P,c})=0.

Der skalare Relationsraum der sieben P besteht genau aus den vier affinen Funktionen (konstant und drei Koordinaten). Daher gibt es auf W_val lineare Abbildungen a_{c,d}:W_val→X und M_{c,d}:W_val→Hom(V,X) mit

    **e_{P,c,d}(z)=ℓ_{P,c}(z)+a_{c,d}(z)+M_{c,d}(z)P.**   (UT)

Jede Fehlerliste liegt in den tatsächlichen vollen Farbpunktspannen, also in deren reinem Punktrelationsraum der Dimension δ_full,c=Σ_P dim G^all_{P,c}−dim D_c. Der Schnitt auf beide Fehler je Farbe kostet höchstens 2Σδ_full,c Kanaldimensionen. Stärker lokal: quotientiert man am Punkt nach dem gemeinsamen Bild der beiden affinen Fehler, erscheint das Bild von ℓ in beiden Y-Pfadspannen und im Ω-Pfadspann. Somit gilt die echte unprojizierte Version von DP aus XIII in diesem Quotienten. Bei δ_full,c=0 verschwindet der gesamte Fehler exakt, nicht bloß sein Transporterbild. Auf den Hauptkontrollen 79,84,89,109 und dem neuen 38/189 gilt dies sogar für alle drei Farben. Im echten hochdefekten 4/48 tritt hingegen ein nichtnulliger affiner Fehler auf, obwohl die Konstante null ist; UT darf dort nicht zu exakter Gleichheit gekürzt werden. Das gibt eine zusätzliche Kopplung der physischen Rechtsräume, gerade auch der bisher vom Transporter verlorenen Dimensionen.

Ergänzung für eine spätere Preisrechnung: Für jedes fehlende d sei q_d=Σ_P(dim B_{P,c,d}+dim B_{P,e,d}−y_{P,d}), wobei jetzt die **unprojizierten** rechten Y-Pfadspannen verwendet und Produkte je Label unabhängig sind. Der globale Rang von Π(Y_d) ist y_d, seine beiden Projektionen haben Rang höchstens dim D_c und dim D_e. Die Summendefekte der beiden Punkträume werden durch δ_full,c bzw. δ_full,e beschränkt. Daher q_d≤θ+σ₃,d+δ_full,c+δ_full,e und Σq_d≤3θ+σ₃+2Σδ_full,c. Dies koppelt die unprojizierte DP-Zählung an die echte Länge, kostet aber in der allgemeinen nichtstraffen Lage noch zu viele freie Fehler. Kein unbedingter Steigungsgewinn wird daraus abgeleitet.

## 8. Was jetzt fehlt [V]

- AP und K3 ersetzen eine unübersichtliche Vielfalt von generischen Büscheln durch drei Achsen und eine mit d quantitativ begrenzte kurze Restklasse. Im c=0-Gleichheitsrest ist die Geometrie besonders starr; bei nur einer Achse zerlegt sie sich sogar in feste Normalensektoren.
- Der echte straffe 38/189er zeigt, dass kurze Linksblöcke zulässig sind, jedoch hat dieses Modell b=3, S=36 (gegenüber S=20 bei b=2 am 79er); sein Einsparungspreis ist viel schlechter. **Der naheliegende neue universelle Angriff ist ein verstärkter Gruppenpreis S+ΔΩ+7c ≥10b+Bonus für Linksblöcke** oder ein Breitenpreis für ihre physische UT-Kopplung. Dies ist eine Vermutung, nicht bereits aus AP ableitbar. Der betrachtete 38er ist weder ein Gegenbeispiel zu 79/16 noch als optimal einzustufen.
- Der gemischte Achsenrest benötigt eine echte Invarianzrechnung der Achsensektoren unter den äußeren Operatoren. Die einachsige Lösung in §5 darf nicht als solche Invarianz ausgegeben werden. Bloße Gleichheit des Rangbudgets reicht weiterhin nicht. Ziel bleibt der allgemeine binäre Sechzehnersatz.

Prüfer: Standardbibliothek Python3. Die beiden festen Zertifikate `generic.py`, `chain_certificate.py`, die echte Konstruktion und Quotientenreihe `left_replay.py`, die AP/AY-Pencil-Kontrollen `axis_price_check.py` und die unprojizierten affinen Kopplungstests `affine_y.py` werden in POSIX-run.sh vollständig gerechnet. SHA256SUMS und Referenz ohne Zeiten, keine Abhängigkeit von einem Solver. Wiederholung des Prüfprogramms bei PYTHONSAFEPATH=1. Referenzen: Fables [Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehner-Satz](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md), eigene Runden VII und XIII, insbesondere NM0 und F4E; neue Aussagen hier vollständig hergeleitet relativ zu den festen Rangzertifikaten. Keine Repo-Änderung, keine Veröffentlichung, kein Lean-Lauf. Ende des Berichts.
