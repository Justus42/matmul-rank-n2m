Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz XX: Rechtsabspaltung, affiner Defektpreis und absolut irreduzible Labelalgebra

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert). Letzter Angriff der Serie bis zur Gegenlese, wie am 2. Januar um 19:03 CET vereinbart. Übernommene Repo-Eingänge [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), ausschließlich lesend. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean ausstehend.

## 0. Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **AQ:** In kleinster Gegenbreite gegen α = 79/16 kostet jede farbweise homogene intrinsische Defektfamilie mit gemeinsamem rechten Träger J mindestens θ > dim J/16. Genauer: θ > dim J/16 + 2(Σ dim J_c−dim J). Ihre Dimensionszahl ist <32θ, wenn sie nichtnull ist. | H/N | nichtstraffe Verfahren, beliebige Breite und sämtliche Defekte, echte Pfadkopplung |
| **AK:** Allgemeine affine Reduktion: E ≤ σ₂ + Rang der physischen Konstanten + max(0,32θ−1). Auf dem spurlosen Teil ergibt sich ein neuer Leiterpreis w₀ ≥ 2 max(0,E−t−σ₂)−32θ. Bei θ=0 fällt jeder homogene Rest, nicht nur in der straffen direkten Unterklasse, und die Konstantenabbildung auf dem farbweise affinen Teil ist injektiv. | H/N | voller intrinsischer Normalleiter von XVIII; die Minimalitätsanwendung verwendet eine kleinste Gegenbreite |
| **APQ:** Affiner Trägerpreis durch eine beliebige Filtration, mit den exakten Mindesträngen 2,4,5,6 bei neuem Trägerj = 1,2,3,4. Nur die Rang-3- und Rang-4-Schritte können den homogenen 2j-Preis unterschreiten; ihr Gesamtdefizit muss θ mitbezahlen. | H/N | alle farbweise affinen Defektfamilien in kleinster Gegenbreite; sogar über dem algebraischen Abschluss mit binären Linkslabels |
| **BQ:** Exakte gekoppelte Eingabe-/Ausgabe-Rechtsprojektion: Rangänderung am Label = −x−y+z. Im 216/1068-Modell höchstens 3 Ersparnis beim Rang-eins-Schnitt, höchstens 11 beim Rang-zwei-Schnitt in der labelweisen Rangfaktorisierung; nötig wären 7 bzw. 12. | H/N | allgemeine Formel; exakter Ausschluss der entsprechenden *labelweisen* Quotientenreparatur am Modell, keine Behauptung über zusätzliche Spannänderungen danach |
| **AKF/IR:** Der allgemeine binäre 16er ist äquivalent zur selben Ungleichung über dem algebraischen Abschluss der Charakteristik 2 mit **binären** Linkslabels. Eine kleinste Gegenbreite darf dort als volle irreduzible Labelblockalgebra untersucht werden. Ein nichttrivialer gemeinsamer invarianter Unterraum erzwingt Abspaltung. | H | allgemeines Problem; keine Feldgrößenschranke, keine nichtbinäre Linkspalette |
| **M216:** Die 216/1068-Mischachsenzerlegung besitzt eine echte F₈-Struktur; ihre Labelblockalgebra ist genau Mat₇₂(F₈). Sie ist exakt als 72/356 mit binären Linkslabels über F₈ nachgerechnet. Kein F₈-linearer Geradenschnitt verbessert sie (Rangpreis ≤9 in binären Produkten). | H/N | konkretes großes Mischmodell, keine allgemeine Rangminimalität |
| Allgemeiner Sechzehnersatz r ≥ 79m/16 | V | bleibt offen. Kein Gegenbeispiel. Pause nach XX. |

AQ/AK/APQ sind der eigentliche allgemeine Angriff. Sie verwenden den vollständigen intrinsischen Normaldefekt aus XVIII, eliminieren seine homogenen Farbanteile auch bei gekoppelten Pfaden mit einem proportionalen Rangpreis und identifizieren die kleine *mathematische Form*, die noch unzureichend bepreist ist. BQ ist eine unabhängige allgemeine Minimalitätsungleichung mit dem großen 216er als ernstem Prüfstein. AKF/IR zeigen, warum weitere isolierte F₂-Register wahrscheinlich weniger nützlich sind als die Analyse einer einzigen Operatoralgebra.

## 1. Exakter Preis für die gemeinsame Pfadrestriktion [H/Ü]

Notationen wie I, XVIII: X ist der rechte Raum der Dimension m, V=F₂³. Für ein Linksfaktorlabel A=(p,q) und Rechtsfaktor B=(y,x), mit der im Prüfer verwendeten Reihenfolge der beiden Kanäle, ist

    Π(A⊗B) = (p⊗x, q⊗y, (p+q)⊗(x+y)).

Π ist linear auf dem gesamten Produktraum; ihr Kern Z ist exakt der 3m-dimensionale Zielraum der Brent-Scheiben. (Für jede Außenkoordinate genügen die vier Einträge der 2×2-Kanäle: zwei Kreuzblöcke müssen null sein, der dritte Pfad erzwingt gleiche Diagonalblöcke.) R sei der Span aller tatsächlichen unabhängigen Produkte. Es gilt Z⊂R, also R=Π⁻¹(V_path), V_path=Π(R). D_c seien die drei Projektionen aus V_path; θ=Σdim D_c−dim V_path. σ₂=Σdim D_c−dim ΣD_c. Dies sind die tatsächlichen Pfadräume inklusive Y-Anteilen.

Für einen beliebigen rechten Unterraum J⊂X der Dimension j definiere

    b(J)=dim(V_path ∩ ((V⊗J)³)).

Bei Projektion X→X/J ist der Rang des gesamten alten Produktspanns genau r−3j−b(J). Denn Π kommutiert mit der Projektion, und der Kern des projizierten Zielraums ist V⊗J (Dimension 3j). Der Bildraum wird weiterhin von projizierten Produkten erzeugt und enthält sämtliche Zielscheiben für Breite m−j. Wählt man eine Produktbasis im Bildraum, erhält man daher einen tatsächlichen Algorithmus der Länge höchstens r−3j−b(J). Seine Ausgabe wird linear aus dem Zielraum rekonstruiert.

**Minimalitätsfolge:** In einer kleinsten Gegenbreite gegen r≥αm, α=79/16, muss für jedes J≠0 gelten

    b(J) < (α−3) j = 31j/16.                         (Q)

Für j<m folgt dies aus dem kleineren zulässigen Verfahren und r<αm. Für j=m ist es einfach b(J)=r−3m. Vollständiges Wegquotientieren ist in der Bank daher kein falsch angewandter Induktionsschritt.

Wenn S_c ⊂ D_c∩(V⊗J), gilt

    b(J) ≥ Σ_c dim S_c − θ.                         (PQ)

Das ist schlicht der Schnittpreis eines Unterraums mit V_path in D_0×D_1×D_2 von Kodimension θ. Ersetzt man θ unkritisch durch 0, ist die Folgerung für nichtstraffe Verfahren falsch. Genau dieser Preis ermöglicht nun die Verallgemeinerung des früheren homogenen Cut-Arguments (XVI).

## 2. Voller intrinsischer Normaldefekt: Farb- und Konstantenabspaltung [H]

Aus XVIII, UD/VND, übertragen wir die Konstruktion mit *sämtlichen tatsächlichen lokal erzeugten Boxspannen*. Für die Ω-Stellen seien G_B die Boxspannen an B=(P,c), G=⊕_B G_B. φ bildet die Ω-Koeffizientenliste auf ihre drei Endpunktwerte in G ab; W=im φ. Der intrinsische Defektraum ist

    D_cond = { d=(d_{P,c})∈G : (P_i d_{P,c})_{P,c}∈W für i=1,2,3},

E=dim D_cond. Jeder d erfüllt im tatsächlichen X die Gesamtpunktrelation Σ_{P,c} P⊗d_{P,c}=0, denn jede Liste in W summiert sich in X zu null.

### 2.1 Der farbweise affine Teil kostet höchstens σ₂

Betrachte den linearen Farbrest

    d ↦ (Σ_P P⊗d_{P,c})_c.

Er liegt im Kern von ⊕_c D_c→ΣD_c (Dimension σ₂), da jeder einzelne Tensor aus einem tatsächlichen Ω-Pfadraum stammt und die unfarbige Summe null ist. Bezeichne den Kern der Restabbildung auf D_cond mit E_aff (im Folgenden werden Raum und Dimensionszahl ausdrücklich unterschieden); seine Dimension ist ≥E−σ₂.

Auf jeder Farbe gilt nun Σ_P P⊗d_{P,c}=0. Die Funktionen auf den sieben nichtnulligen binären P, die diese Gleichung erfüllen, bilden genau den vierdimensionalen affinen Raum (mit beliebigem vektorwertigem Ziel X): Die drei Gleichungen sind unabhängig, und 1,P_1,P_2,P_3 liegen im Kern und sind unabhängig. Also

    d_{P,c} = A_c + L_c P.

Dies gilt auch über jedem Körper der Charakteristik 2, solange die äußeren P binär bleiben. Definiere die physische Konstantenabbildung E_aff→X³, d↦(A_0,A_1,A_2), und E_hom als ihren Kern. Sie ist nicht die bloße Konstante des gemeinsamen Transporterbilds aus XVI; die rechten Vektoren selbst sind gemeint.

### 2.2 Symmetriepreis für eine ganze Familie, nicht nur ein Element

Für ein einzelnes lineares L:V→X mit Rang j≤3 spannen die Tensoren P⊗LP ein Bild des gesamten symmetrischen 3×3-Raums auf (Dimension 6). Der Grund: P=e_i und P=e_i+e_j erzeugen Diagonalen und symmetrische Nebendiagonalen. Der Kern auf dem symmetrischen Raum besteht genau aus den symmetrischen Tensoren auf ker L; dazu kann man eine angepasste Basis wählen, oder beide Tensorfaktoren gegen den Kern quotientieren. Also

    dim span{P⊗LP} = 6−(3−j)(4−j)/2 = (3,5,6) für j=1,2,3.

Insbesondere mindestens 2j. Dies gilt auch über dem algebraischen Abschluss, trotz nur sieben binärer Auswertestellen.

Für eine ganze Familie linearer Abbildungen ℒ_c (die Farbe-c-Bilder des E_hom) setze J_c=Σ_{L∈ℒ_c} im L und S_c=Σ_{L∈ℒ_c} span{P⊗LP}. Wähle eine Liste erzeugender L und füge sie sukzessive hinzu. Quotientiere beim nächsten Schritt nach dem bisherigen rechten Träger. Wenn dessen Dimension um j' wächst, ist das neue Tensorbild im Quotienten mindestens 2j' groß, unabhängig davon, welche der früheren Tensoren schon vorhanden waren. Summation liefert

    dim S_c ≥ 2 dim J_c.                            (S)

Außerdem ist in S_c die ganze Familie ℒ_c selbst (als Tensorraum V⊗X mit binär festgelegter Dualbasis) enthalten: der symmetrische Einheitsoperator I₃ liefert Σ_i e_i⊗L e_i. Daher dim S_c≥dim ℒ_c.

Setze J=Σ_c J_c, j=dim J, e_h=dim E_hom. Es gilt S_c⊂D_c∩(V⊗J). Und E_hom injiziert in die direkte Summe der ℒ_c, sodass Σdim S_c≥e_h.

### 2.3 Satz AQ: quantitative Minimalität ohne Straffheit

Ist E_hom≠0, dann j>0. Aus (Q),(PQ),(S) ergibt sich

    **θ > 2 Σ_c dim J_c − (31/16)j
         = j/16 + 2(Σ_c dim J_c−j).**                 (AQ1)

Zugleich e_h−θ ≤ b(J) < (31/16)j und aus AQ1 j<16θ. Daher

    **e_h < 32θ.**                                  (AQ2)

Die Ergebnisse benötigen keine Klassenunabhängigkeit, keine Punktdirektheit, keine Straffheit und keinen vorab angenommenen vollständigen Farbträger. Die einzige Minimalitätsannahme ist, dass m die kleinste Gegenbreite gegen den allgemeinen 16er (mit binären Labels) ist. Bei θ=0 folgt e_h=0. Bei θ>0 bezahlt θ nicht nur die Dimension des homogenen rechten Trägers, sondern auch jede seiner farbübergreifenden Überlappungsdimensionen mit dem Koeffizienten 2. Die schärfere Form AQ1 ist für die Weiterarbeit wichtiger als die kleine numerische Konstante AQ2.

**AK1, unmittelbare Strukturfolge:**

    E ≤ σ₂ + rank(physische Konstanten auf E_aff)
              + max(0,32θ−1).                        (AK1)

Bei θ=0 ist der farbweise affine Teil des *gesamten intrinsischen* Normaldefekts durch seine drei physischen Konstanten eindeutig bestimmt (auch bei überlappenden Farben, nachdem man die echte Farbrelation geschnitten hat). Das erweitert die reine Farb-/Straffheitsanwendung aus XVI, §5. Es ist kein allgemeiner Satz E≤σ₂, weil die Konstanten weiterhin groß sein können.

### 2.4 Neuer allgemeiner Leiterpreis

Sei wie in XVIII t=rank h_* auf D_cond, und w₀ der Rang aller mit P_i gewichteten tatsächlichen Boxlisten aus dem Spur-Nullraum E₀=ker h_*. (Über die Gleichung φ(v_i)_B=P_i d_B stimmt dieser Rang mit dem Rang der früheren Leiterlisten modulo Λ überein.) Setze U_aff=E₀∩E_aff; e'=dim U_aff≥max(0,E−t−σ₂). Der Kern seiner physischen Konstantenabbildung ist ein Unterraum von E_hom; sein Rang a' erfüllt also a'≥e'−max(0,32θ−1).

Für die affine Familie U_aff gilt w₀≥e'+a'. Hier der zugrunde liegende Handbeweis (entsprechend XVI, jetzt mit den physischen Farbwerten auf dem geschnittenen Teilraum):

Erweitere die Skalare notfalls nach F₈ und wähle s(P)=P_1+ωP_2+ω²P_3 mit sieben nichtnulligen Auswertungen. Die Multiplikationen mit s und s² bilden beide affine Funktionen zunächst injektiv in den gewichteten Bildraum ab; s² ist bei binären P wieder eine lineare Funktion. Aus s f=s² g folgt f=s g. Die rechte Seite ist als boolesches Polynom in P vom Grad ≤2 und hat Konstantenterm 0. Die linke Seite f ist affin. Ein multilineares Polynom vom Grad ≤2, das auf den sieben nichtnulligen binären P verschwindet, verschwindet auch am Nullpunkt (eine nur dort getragene Funktion hat, wenn nichtnull, den kubischen Term von (1+P_1)(1+P_2)(1+P_3)). Damit hat f Konstantenterm 0 in jeder Farbe. Der gemeinsame Schnitt hat Dimension ≤e'−a'. Die Rangsumme der beiden injektiven Bilder ist mindestens e'+a'. Körpererweiterung ändert diese Ränge nicht.

Also gilt neben der alten NL-U-Schranke insbesondere

    **w₀ ≥ 2 max(0,E−t−σ₂) − max(0,32θ−1).**          (AK2)

Die rechte Seite kann negativ sein; dann bleibt der alte triviale Rangpreis 0 bzw. NL-U maßgeblich. Man darf AK2 zusätzlich zum alten Preis als Maximum verwenden, nicht als weitere additive Ranggröße. Zusammen mit o≥J₀+b+w₀ gibt dies einen echten gekoppelten Leiterpreis außerhalb der früheren straffen Unterklasse. Bei θ=σ₂=0 gilt w₀≥2(E−t) für das vollständige intrinsische E, nicht nur e_N. Es folgt weiterhin nicht m≥16k, weil die Spur t und der konstante Anteil E unzureichend bepreist sind.

## 3. Affine Trägergrößen: genau die noch zu bezahlenden kleinen Rangdefizite [H/N]

Das vorige Argument eliminiert die homogenen Fälle. Für die Konstanten kann man den Preis noch präzisieren, ohne ein Register von Rahmenprofilen zu eröffnen.

Sei A+LP eine einzelne beliebige affine Funktion mit rechtem Trägerrang j=rank[A L] ∈ {1,2,3,4}. Dann ist der niedrigste mögliche Rang von span{P⊗(A+LP)} mindestens

    f(1)=2, f(2)=4, f(3)=5, f(4)=6.                 (AR)

Diese Schranken sind scharf, wie die vollständige vierdimensionale Binärtabelle im Prüfer zeigt. Sie gelten auch über jedem Charakteristik-2-Körper:

Die Tensoren P⊗(1,P) spannen den Raum der Paare (diag(S), S) für symmetrische 3×3-Matrizen S auf. Dieser Raum hat Dimension 6, da die Projektion auf Sym₃ Isomorphismus ist. Wir bestimmen den Kern nach Anwendung von [A L] in der zweiten Koordinate. Ist A=0, gelten die homogenen Schranken. Andernfalls liegt e_0 nicht im Kern K von [A L] in K⁴; K ist Graph eines Funktionals ℓ auf einem Unterraum W⊂K³ der Dimension 4−j. Der Kern liegt im symmetrischen Raum auf W und erfüllt zusätzlich diag(S)=Sℓ.

- j=4: W=0, folglich Rang 6.
- j=3: W eindimensional, der Kern höchstens eindimensional, folglich Rang ≥5.
- j=2: W zweidimensional, der symmetrische Raum auf W dreidimensional. Die diagonale Bedingung ist nicht identisch auf diesem Raum erfüllt. Sonst müsste für jedes w∈W gelten (w_i²)_i = ℓ(w)w (setze S=wwᵗ). Jeder Nichtnullvektor w wäre ein Vielfaches einer binären Richtung, mit ℓ(normalisierter Richtung)=1. Dann wähle zwei unabhängige normalisierte binäre Richtungen in W; ihre Summe ist nichtnull und binär, aber ℓ hat dort Wert 0. Widerspruch. Somit Kerndimension ≤2 und Rang ≥4.
- j=1: die Funktion ist skalar und nichtnull. Sie kann nicht auf sechs der sieben nichtnulligen Punkte verschwinden: die sechs Punkte spannen den affinen Raum, da jede echte binäre affine Hyperebene nur vier Punkte enthält (die Ränge der binären Evaluationsmatrix bleiben bei Körperwechsel gleich). Also sind mindestens zwei verschiedene P mit nichtnulligem Wert vorhanden, und sie sind auch über dem Erweiterungskörper unabhängig. Somit Rang ≥2.

Dies sind Handableitungen; die binäre Tafel dient als Kontrolle und liefert Gleichheitszeuge jeder Schranke.

### 3.1 APQ, affiner Preis für beliebig viele Kanäle

Für eine beliebige Teilfamilie in E_aff, nicht unbedingt ein einziger Defekt, filtern wir ihre Farben getrennt wie in §2.2: Füge affine Abbildungen hinzu, quotientiiere nach dem bisher erzeugten rechten Träger, und nenne j_{c,i} die Dimensionserhöhung des rechten Trägers beim i-ten Schritt. J_c sei der ganze rechte Träger; J=Σ_c J_c, j=dim J. Die neuen Werte fallen unter AR; Summation liefert

    b(J) ≥ 2Σ_c dim J_c − p − θ,
    p=Σ_{c,i} max(0,j_{c,i}−2).

Für eine nichtnullige solche Familie in kleinster Gegenbreite folgt

    **θ+p > j/16 + 2(Σ_c dim J_c−j).**                (APQ)

Die Filtration darf beliebig gewählt werden; insbesondere ist es sinnvoll, den Strafterm p durch geeignete Reihenfolge und lineare Kombinationen möglichst klein zu machen. Der Satz gilt sogar wenn θ>0 und die D_c nicht direkt sind. Bei p=0 ist es exakt der homogene Trägerpreis. Bei θ=0 kann die Familie nicht ausschließlich aus Schritten mit ≤2 neuen rechten Dimensionen aufgebaut werden. Jeder Überlappungsschritt zwischen Farben verschärft den Preis zusätzlich.

**Die engste konkrete noch offene Hürde dieses Mechanismus:** Eine einzige reine affine Farbe mit Rang j=3 bzw. 4 kann nur 5 bzw. 6 Pfaddimensionen tragen. Dann liefert reine Rechtsabspaltung 3j+5=14 statt der für den 16er benötigten 15 Ersparnis, bzw. 3j+6=18 statt 20. Das sind genau ein bzw. zwei noch fehlende Produktdimensionen im Fall θ=0, ohne zusätzliche Überlappungen oder Hilfsdefekte. Die alte Punktzählung kann sie nicht einfach behaupten: AR hat echte Gleichheitsmodelle dieser niedrigen Evaluationsränge. Was fehlt, muss aus der tatsächlichen Ausgabe oder der globalen Ω-Kopplung folgen, nicht aus einer nochmaligen Aufzählung aller affinen Skalarfunktionen. Selbst eine Erledigung dieser beiden Trägerpreise wäre noch mit den übrigen großen Defekten in SG-U zu kombinieren.

## 4. Gleichzeitige Eingabe-/Ausgabequotienten: neuer Minimalitätstest [H/N]

Die obige Pfadprojektion nutzt zunächst nur eine rechte Produktspanne. Nun betrachten wir die tatsächlichen Labelmatrizen M_a=B_a C_aᵗ aus XIX auf beiden Seiten. Die Faktoren B_a,C_a sind hier Matrizen mit jeweils r_a unabhängigen Spalten, nicht bloß ihre Spannen; wir schreiben auch B_a,C_a für die Spaltenräume. Wähle U⊂X und H⊂X* jeweils von Dimension j mit nichtdegenerierter Paarung. Dann X=U⊕H^⊥, und die Tensorprojektionen X→X/U und X*→X*/H sind dual zu der entsprechenden Identifikation des komplementären Problems. In geeigneten Basen werden genau j rechte Koordinaten gestrichen. Das projizierte Tensorproblem ist **exakt** <3,2,m−j> (binäre Linkslabels unverändert).

In der lokalen Koeffizientenspalte K^{r_a} definiere

    K^B_a={v:B_a v∈K²⊗U},  K^C_a={v:C_a v∈K³⊗H},
    x_a=dim K^B_a, y_a=dim K^C_a,
    z_a=rank(gewöhnliche Koeffizientenpaarung K^B_a×K^C_a).

Der Rang des neuen labelweisen Produkts ist

    **r'_a=r_a−x_a−y_a+z_a.**                       (BQ)

Beweis: Das Bild der transponierten projizierten C-Matrix ist (K^C_a)^⊥. Sein Schnitt mit dem Kern K^B_a der projizierten B-Matrix hat Dimension x_a−z_a; rank-nullity gibt die Formel. Danach können sämtliche lokalen Matrizen unabhängig rangfaktorisiert werden. Der neue Tensor ist korrekt, auch wenn zwischen Labels weitere Produktabhängigkeiten auftreten und nachträglich eine noch kürzere Darstellung zulassen.

Daher in kleinster Gegenbreite für jedes solche Paar mit 0<j<m

    Σ_a (x_a+y_a−z_a) < 79j/16.                    (BQ1)

Dies ist eine zusätzliche tatsächliche Ausgabe-Minimalitätsungleichung. Sie ist *nicht* die D_c-Quotientenbedingung aus XVII, weil H frei passend zu U gewählt werden kann. Sie darf insbesondere nicht mit der bloßen Addition der beiden einseitigen Ersparnisse verwechselt werden; die z_a bezahlen ihren gemeinsamen Kern. Der Prüfer stellt die neuen M_a direkt her, faktorisiert sie und prüft das vollständige Brent-System.

### 4.1 Vollständige kleine Quotientenhürde am großen Mischmodell

Im echten Modell (216,1068) aus XVII bräuchte man bei j=1 mindestens 7 Einsparungen (1068−79·215/16=6,4375), bei j=2 mindestens 12 (Differenz 11,375).

**j=1:** Für jedes Label a und jeden von null verschiedenen Modus v∈F₂² bilde den Unterraum {u:v⊗u∈B_a}; entsprechend sieben Modi auf der C-Seite. Alle Schnitte dieser Unterräume werden als nichtnullige kanonische Unterraumbasen erzeugt. Jedes u mit nichtleerem Vorkommen liegt in einem solchen Schnitt, dessen vollständig enthaltene Moduslisten genau seine Mitgliedschaften erfassen können (sind die Mitgliedschaften eines festen u gegeben, schneide gerade diese Räume). Die Summe der Ränge der pro Label gehaltenen Modi gibt x bzw. y. Beide Grenzen werden unabhängig von der Paarbarkeit berechnet, sodass sie für jedes zulässige U,H gelten.

**j=2:** Für unabhängig gedachte u,v ist der Begriff eines Modus nun eine binäre n×2-Koeffizientenmatrix M mit n=2 bzw. 3. Ihr Bild auf der parametrisierten Ebene ist ein Vektor in K^n⊗X. Für jedes Label und M werden die linearen Parameterbedingungen berechnet. Wenn nur Rang-eins-Modi vorkommen, wird die Summe der jeweiligen lokalen Ränge durch die Summe über die drei Geraden der Ebene beschränkt (6 auf der B-, 3 auf der C-Seite). Sonst enthält mindestens ein Label einen Rang-zwei-Modus. Wähle per Basiswechsel GL₂(F₂) seinen kanonischen Vertreter für die betreffende 2D-Modusspalte. Von jeder solchen Wurzel aus werden die Parameterunterräume exakt geschnitten: Die im aktuellen Unterraum vollständig enthaltenen Bedingungen ergeben pro Label einen Modusspann. Jede weitere unabhängige Modusrichtung bei einer konkreten Lösung führt zu einem der durchgerechneten streng kleineren Schnitte. Damit ist die Suche vollständig; es werden keine Kandidaten bloß aufgrund hoher Dimension gelöscht. Ein Parameterunterraum enthält ein unabhängiges Paar (u,v) genau dann, wenn bereits ein Basisvektor oder die Summe zweier Basisvektoren eines enthält: andernfalls liegen alle Basisvektoren in den drei Lagen (x,0),(0,x),(x,x); treten zwei Lagen auf, müssen alle ihre Nichtnullwerte gleich sein, sonst wäre eine Zweiersumme unabhängig. Es gibt dann überhaupt kein unabhängiges Paar. Diese Prüfung ist auch bei 216 rechten Koordinaten billig.

| j | komplette Modusgrenze x | komplette Modusgrenze y | Ersparnis höchstens x+y | nötig |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 3 | 7 |
| 2 | 7 | 4 | 11 | 12 |

Bei j=1 genügen 16 bzw. 44 vollständige Schnittverbandsknoten. Bei j=2: 31 B-Knoten (11 mit Abschlussrang 4, 20 mit 7), 144 C-Knoten (54 mit 1, 82 mit 2, 4 mit 3, 4 mit 4), vollständiger Durchlauf. Hier sind die jeweils niedrigeren Grenzen der reinen Rang-eins-Modi bereits enthalten. Beide Schranken werden ohne Annahme der Paarbarkeit oder eines bestimmten Quotienten hergeleitet. Somit ist **jede labelweise Rangfaktorisierungsreparatur BQ** der Breite 215 bzw. 214 unzureichend. Die alten einseitigen D_c-Quotientenschranken bleiben gesonderte Eingänge; eine beliebige neue Produktspanne nach diesen Quotienten wird nicht ausgeschlossen.

Zur Kontrolle erzeugt der Prüfer u,h mit nichtdegenerierter Paarung und bildet die vollständigen Ausgaben neu. Beispiel j=1: (215,1065) aus BQ, danach globaler Basisrang 1064; j=2 ein echtes Paar mit (214,1061), Basisrang 1059. Alle sind oberhalb der 16er-Rate. 79er-Kontrolle: (15,75), kein 74er. 109er-Kontrolle: (21,105), kein Gegenbeispiel. Wir haben die Maxima der *einseitigen* Schnittdimensionen vollständig entschieden, nicht den exakten gekoppelten zweidimensionalen Optimierungswert.

## 5. Algebraische Abschließung des binären Steigungsproblems [H]

Dieser Wechsel erspart grundsätzlich endliche F₂-Register, wenn er in der nächsten Forschungsphase zur irreduziblen Geometrie genutzt werden kann.

### 5.1 AKF: exakte Gleichwertigkeit, nicht nur ein Grenzübergang

Sei r_binA(K,m) die kleinste Länge für <3,2,m> über einem Charakteristik-2-Körper K **bei auf die 63 binären Nichtnullvektoren beschränkten Linkslabels**. Faktoren auf den beiden großen Seiten dürfen beliebige K-Koeffizienten besitzen. Die Restriktion ist entscheidend: r_binA ist nicht der unbeschränkte Tensorrang über K.

Über einem endlichen Erweiterungskörper K=F_{2^d} schreibe einen korrekten Algorithmus in seine Labelmatrizen M_a: K^{3m}→K^{2m} um. Die Tensorbedingungen sind nur

    Σ_a a_i M_a = die jeweilige feste Matrixmultiplikationsscheibe

für i=1,...,6, d.h. die fest vorgegebenen null- und Identitätsblöcke. Restriktiere nun die Skalare nach F₂. Jede Identität I_m wird I_{dm}; alle a_i bleiben binäre Skalarmultiplikationen. Und jede K-Matrix vom Rang r_a besitzt als F₂-lineare Matrix exakt Rang d·r_a. Ihre binäre Rangfaktorisierung liefert also d·r_a Produkte mit demselben binären Linkslabel. Daraus folgt

    r_F2(dm) ≤ d·r_binA(F_{2^d},m).

Umgekehrt kann jede binäre Zerlegung in beliebige Erweiterungskörper übertragen werden. Jede endliche Menge von Koeffizienten im algebraischen Abschluss ̅F₂ liegt in einer endlichen Erweiterung. Somit ist

    **[∀m r_F2(m)≥αm] ⇔ [∀m r_binA(̅F₂,m)≥αm].**       (AKF)

Auch die Infima der Raten über alle m stimmen überein (und daher die asymptotischen Steigungen als Infima der subadditiven Folgen). Dies erlaubt, für den ganzen 16er mit algebraisch abgeschlossenen Skalaren auf den rechten Kanälen zu arbeiten, ohne die binäre Palette zu verlassen. Es erlaubt NICHT, die Rangschranken über F₃ oder über alle nichtbinären Linksfaktoren zu übertragen.

### 5.2 IR: kleinste Gegenbreite bedeutet volle Matrixalgebra

Schreibe M_a als 2×3-Blockmatrix quadratischer m×m-Blöcke M_{a,ij}. Unter den in AKF verwendeten Skalaren sei ℳ die von allen Blöcken und I erzeugte unitalen Algebra in End(X).

Falls ein gemeinsamer invarianter Unterraum U⊂X mit 0<dim U<m existiert, wähle eine angepasste Basis. Jeder Block M_{a,ij} ist dann dreieckig bezüglich U und X/U. Das liefert eine Dreiecksform der ganzen lokalen Matrix (die 2 bzw. 3 Kanäle werden in Gruppen umsortiert). Für eine solche rechteckige Blockmatrix gilt

    rank M_a ≥ rank M_a|_U + rank M_a|_{X/U},

weil die Bilder eines diagonalisierten Unterraums in der ersten Zielgruppe liegen, und die unabhängigen Bildklassen der zweiten Diagonalgruppe zusätzliche Dimensionen liefern. Die beiden Diagonalmatrizenfamilien erfüllen wieder exakt die Tensorbedingungen der entsprechenden kleineren Breiten (lineare Blockbedingungen mit I oder 0). In kleinster Gegenbreite würde nach Summation r≥αdim U+α(m−dim U)=αm gelten. Widerspruch.

Über einem algebraisch abgeschlossenen Körper ist eine irreduzibel wirkende unitalen Matrixalgebra die volle End(X). Zur Vermeidung eines zusätzlichen Literatur- oder Formalisierungseingangs hier der kurze Beweis: Wähle M∈ℳ von kleinstem positiven Rang. Für jedes A∈ℳ hat MA auf im M einen Eigenwert λ. Wenn die Einschränkung dort nicht skalar λI ist, ist (MA−λI)M eine nichtnullige Matrix in ℳ mit strikt kleinerem Rang. Also wirkt MA dort skalar. Für ein nichtnulliges v∈im M ist ℳ v=X (Irreduzibilität); damit Mℳ v=im M, aber jede dieser Richtungen liegt auf der Gerade Kv. Also rank M=1. Schreibe M=u⊗ℓ. Sowohl ℳu=X als auch ℓℳ=X* (der Annullator eines echten invarianten dualen Unterraums wäre ein echter invarianter Unterraum). Dann gehören alle Rang-eins-Endomorphismen A M B zu ℳ bzw. lassen sich durch solche darstellen. Sie spannen End(X).

**IR:** Ein kleinster Gegenzeuge über dem algebraischen Abschluss mit binären Linkslabels hat volle Matrixblockalgebra Mat_m(̅F₂). Ein Modul mit gemeinsamem invariantem Teilraum ist ohne Verlust der Rangungleichung reduzierbar. Allgemeiner lässt sich jede Matrixfamilie sukzessive durch invariante Teilräume zerlegen, bis nur irreduzible Diagonalmodule übrig bleiben; die Summe ihrer Ränge ist höchstens die ursprüngliche. Der 16er kann deshalb auf diese irreduziblen Module beschränkt werden.

### 5.3 Einseitige Labelstabilisatoren und die präzise Grenze des Transporters

Man benötigt zum Abspalten nicht einmal gemeinsame Invarianz sämtlicher M-Blöcke. Wenn ein nichttrivialer Projektor P auf X alle B-Labelräume unter I₂⊗P invariant lässt, spaltet er jeden B_a in die direkte Summe seiner beiden rechten Supports. Die Ränge der beiden projizierten lokalen B-Faktoren addieren sich dann zu r_a; jede jeweilige C-Projektion kann sie nur verringern. Die resultierenden Tensoren sind wieder die beiden kleineren Probleme (passende duale Schnitte). Analog auf der C-Seite. Daher besitzt in kleinster Gegenbreite keiner der beiden Labelstabilisatoren einen nichttrivialen Idempotenten.

Insbesondere hat über dem algebraischen Abschluss jeder Endomorphismus im einseitigen Labelstabilisator nur einen einzigen Eigenwert: bei mehreren Eigenwerten gäbe es aus den teilerfremden Primärfaktoren seines Minimalpolynoms einen polynomiellen Projektor zwischen den Eigenräumen, der alle Labelräume ebenfalls invariant lässt. Der Stabilisator besteht sogar in geeigneter Basis aus Matrizen λI+N mit strikt oberdreieckigem N: eine Kompositionsreihe seines endlichdimensionalen Moduls existiert durch wiederholte Wahl minimaler nichtnulliger invarianter Unterräume. Auf einem irreduziblen Quotienten gilt der vorstehende elementare Vollalgebrabeweis; hätte dessen Dimension >1, hätte ein Element dort zwei Eigenwerte, und damit auch auf X. Also alle Quotienten eindimensional; die Diagonalwerte eines Elements sind sämtlich sein einziger Eigenwert.

Dies ergibt eine klare zusätzliche Hürde für AX★ und UD: Um aus exakten Richtungssektoren ein allgemeines Abspaltungstheorem zu gewinnen, müssten die so gefundenen Koeffizientenprojektoren tatsächlich auf den Label-Rechtsräumen oder der ganzen Matrixfamilie wirken, nicht allein im formalen Relationsraum Λ. Der gewöhnliche gemeinsame Transporter reicht nicht: Die lineare Hülle seines Kerns unter allen tatsächlichen Labelblöcken ist bei 79,109,38/189 und 216/1068 jeweils der *gesamte* rechte Raum (N=5,7,8,63; Kernbreiten 1,1,14,27). Diese exakte Gegenprobe verbietet den einfachen Schluss, der Transporterkern sei automatisch ein invarianter Modulteil. Keine der genannten Zerlegungen ist ein Gegenbeispiel zum 16er.

## 6. Der 216er ist ein großes irreduzibles F₈-Modul, kein versteckter Blockmix [H/N]

Das Modell aus XVII wurde aus F₈-linearen Frame-Koeffizienten erzeugt. Dadurch liegt eine mögliche Feldstruktur nahe, die jedoch an den tatsächlichen Ausgabe-Matrizen und nicht nur am Ursprung des Modells überprüft werden muss.

Rekonstruiert werden die 228 ursprünglichen Omega-Frames und ihr universeller rechter Binärquotient. Innerhalb jedes Frames wirkt die Multiplikation mit ω (ω³+ω+1=0) auf dem Koeffizientenraum. Auf den Endpunktkoordinaten ist die **transponierte** Matrix dieser Wirkung zu verwenden, da die Quotientenrelationen die Auswertungszeilen der Frame-Koeffizienten sind. Der Prüfer überprüft jede Endpunktrichtung gegen die auf X rekonstruierte 216×216-Wirkung S und S³+S+I=0; zusätzlich wird die rekonstruierte Ω-Produktliste mit der tatsächlichen alten Datei verglichen.

Nun kommutieren **alle 222 nichtnulligen echten Labelblöcke** M_{a,ij} mit S; auf den B-Labelräumen wirkt S, auf den dualen C-Labelräumen Sᵗ. Dies ist exakt geprüft, also echte F₈-Linearität. In einer F₈-Basis von X hat man 72 rechte Koordinaten. Der Prüfer berechnet sämtliche 63 Labelmatrizen über F₈, kontrolliert alle sechs Blockidentitäten und erhält die Summe ihrer F₈-Ränge 356. Das ist die 72/356-Zerlegung, mit unverändert binären Linkslabels; Restriktion der Skalare liefert die alte binäre 216/1068-Zerlegung. Kein neuer Ratenrekord.

Ferner findet die Algebra der Blöcke ein Element vom binären Rang 3 durch Produkte und Summen zweier ausgewählter Blöcke (der Algorithmus rekonstruiert diese tatsächlich). Das ist Rang eins über F₈. Ein nichtnulliger Bildvektor dieses Elements erzeugt unter sämtlichen Labelblöcken X (binärer Rang 216), eine nichtnullige duale Bildzeile erzeugt unter den transponierten Blöcken X* (ebenfalls Rang 216). Daher ist die von den Blöcken über F₂ erzeugte Algebra exakt End_{F₈}(F₈⁷²): Schreibe das gefundene Element als u⊗ℓ über F₈. Die Zyklizität der beiden Richtungen erzeugt alle F₈-Rang-eins-Endomorphismen A(u⊗ℓ)B, auch mit binären Linearkombinationen der Blockwörter. Auf der Dualseite identifiziert man die binären Funktionale mit der Spur eines F₈-linearen Funktionals (nichtdegeneriert, weil jeder Nichtnullwert durch passende Skalierung eine Nichtnullspur erhält; Dimensionsvergleich). Das genügt für den Dualschritt. Die Algebra ist nicht größer, weil sämtliche Blöcke F₈-linear sind.

Folglich lässt sich 216/1068 **nicht** durch einen gemeinsamen invarianten echten F₂-Unterraum in zwei kleinere Module abspalten; es ist über F₂ irreduzibel. Über dem algebraischen Abschluss zerfällt S in seine drei verschiedenen Eigenwerte, und die drei Frobenius-konjugierten 72-dimensionalen Komponenten sind volle Matrixalgebren. Das erklärt den modularen Ursprung der Konstruktion, nicht einen neuen Unterschrankenwert.

Zusatzprüfung: alle 9 projektiven B-Modi bzw. 73 C-Modi über F₈ wurden für alle Labels geprüft. Es sind genau 32 bzw. 44 nichtnullige Modusunterräume entstanden; deren Schnittverbände haben 16 bzw. 44 Knoten mit maximalem Ranggesamtwert 2 bzw. 1. Somit kann kein F₈-linearer eindimensionaler gepaarter Quotient durch BQ mehr als 3 F₈-Produkte, also 9 binäre Produkte bei Breitenverlust 3 sparen. Nötig wären binär mindestens 17 (bei F₈-Linearität effektiv 18). Nicht-F₈-lineare dreidimensionale oder größere binäre Schnitte werden dadurch nicht erfasst.

## 7. Prüfer und Gegenproben [N]

Alle Programme, binären Eingabedateien, Referenzen, POSIX-run.sh und SHA256SUMS liegen bei. Keine Drittbibliotheken nötig. Vollständige Brent-Identitäten werden an den Eingängen und den konkret neu erzeugten Quotienten geprüft. Die exakten Modusregister betreffen nur die beiden großen Faktorgruppen der tatsächlichen Zerlegung, nicht eine heuristische Suche nach 74ern.

Der vollständige intrinsische Leiter und seine farbweise affine/homogene Reduktion werden unabhängig neu aus den Boxwerten aufgebaut. Erwartete Dimensionsungleichungen werden auch da überprüft, wo ein Verfahren nicht minimal ist. Die vorhandenen Rekord-/Mischverfahren haben in den geprüften Daten keinen nichtnulligen farbweise homogenen intrinsischen Defekt. Der künstliche homogene Gegenzeuge verhindert jedoch den falschen Schluss, dies sei ohne Minimalität stets wahr:

- Breite 3, wähle Ω-Stellen nach allen Fano-Rahmen mit Endpunkten x=P und einer Basis der 21-Box-Inzidenzen. 16 Ω-Produkte sind unabhängig. Komplettiere den Produktspan mit echten Y-Koordinatenprodukten auf den vollen Raum, bilde eine korrekte Brent-Ausgabe (3/36). E=9, farbweise affiner Teil 3, homogener Teil 3, θ=0, σ₂=18, J_c=J jeweils Dimension 3. Reine Auswertung S_c hat Rank 6; der Pfadschnitt ist 27-dimensional.
- Positive Abspaltungskontrolle: Direkte Summe dieses Blocks mit dem echten 79er ergibt (19,115). Derselbe homogene Träger J von Dimension 3 bleibt, und der Kontrollcode rekonstruiert durch die wirkliche Rechtsprojektion und Produktbasiswahl das Verfahren (16,79). Dies ist kein Rekord, sondern ein vollständiger Test des Cut-Mechanismus an einem echten Defekt.

Die affine Skalartabelle zählt unabhängig die 15,35,15,1 Unterräume des vierdimensionalen Koeffizientenraums nach Trägerrang. Die kleinen Ranggrenzen AR stammen nicht nur aus dieser Tabelle; §3 leitet sie auch für beliebige Erweiterungskörper her.

## 8. Ende der Angriffserie (XX)

Der allgemeine Sechzehnersatz ist nicht erreicht. Der Zahlenwert der vorigen allgemein behaupteten Nachtuntergrenze 4317539/882847≈4,8904725281 bleibt in diesen Arbeiten unverändert (Ü; unabhängige Gegenlese offen). Die obere binäre Rate 79/16=4,9375 stammt aus dem echten 79er. Insbesondere gibt es weder eine neue exakte Steigung noch ein Gegenbeispiel zu 79m/16.

Aus mathematischer Sicht haben wir aber den Rest wesentlich umgeformt: allgemeine Defektbilanz mit wirklichem intrinsischem Leiter, tatsächliche Ausgabe-Kopplung, generische Relationspencils und belastbare Klassen-/Quotientenpreise, exakte beidseitige Rangcode-Minimalität und jetzt die homogene Abspaltung mit proportionalem θ-Preis. Das nächste wirkliche Hindernis ist **nicht** das Auffinden weiterer skalaren Rahmenprofile, sondern der fehlende konstante/Spurpreis für die affinen Rang-3-/Rang-4-Typen und die Übertragung von Koeffizientensektoren auf echte Labelmodule. Auch die Mischachsenbeispiele müssen alle verallgemeinernden Aussagen über unabhängige Multiplikatoren begleiten.

Nach der Nutzerweisung endet die Serie hier. Keine weitere automatische Fortsetzung. Eine gesonderte Übergabe ordnet die 20 Angriffe für Claudes unabhängige Gegenlese. Repo unverändert.

— Ende des Berichts XX —
