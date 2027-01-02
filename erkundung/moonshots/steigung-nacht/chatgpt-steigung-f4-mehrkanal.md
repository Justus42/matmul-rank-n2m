Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Steigung, Nachtangriff II (Zwischenstand): kompatible F₄-Sektoren

2.1.2027, Dot. Lesestand wie Nachtangriff I. Kein Repo-Eingriff. Keine Statusvergabe, kein Lean. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

## Urteil

Noch keine weitere Steigungszahl. Die 14 skalaren Ausnahmefunktionen aus §5.1 des Nachtberichts I sind über **eine gemeinsame nichtkonstante F₄-Sektion** gekoppelt. Unter voller 15t-Produktinjektivität sind ihre Koeffizientensektoren direkt, jetzt für beliebig viele Kanäle. Der nicht von Rang-eins-Tensoren erzeugte Relationsrest ist weiterhin offen. Dies ist ein Zwischenschritt, nicht der gewünschte volle Mehrkanaltransfer.

## 1. Notation und Rechenbefunde [Ü/N]

Mit ℓ=u+ωv, ℓ̄=ℓ² und n=ℓ×ℓ̄, A in den 42 binären Rang-zwei-Labels, setze die Funktionsräume über F₄:

    P=span{ℓ_i n_j}, dim P=8;
    F=span{ℓ_iℓ_j,ℓ_iℓ̄_j}, dim F=15.
    W beliebiger binär definierter Koeffizientenraum auf Ω.
    δ=15 dim W − dim FW.

Für jedes P-Projektivpolynom r≠0 sei S_r dessen Nullträger und W_r={w∈W:r w=0}. Die alte Skalarrechnung fand exakt 14 r mit Rang F|S_r=15. Bezeichne sie r₁,…,r₁₄ (dieselbe deterministische Echelonbasis wie two_relation.py). Ihre Nullträger haben je 30 Labels. Jedes r ist modulo der skalaren Trace-Nullrelation durch eine Rang-eins-Matrix darstellbar. Jede Paarintersektion der 14 Träger hat F-Rang kleiner 15.

Neue **gemeinsame Sektion**:

    A={ (f₁,…,f₁₄) ∈F¹⁴ : fᵢ|_{Sᵢ∩Sⱼ}=fⱼ|_{Sᵢ∩Sⱼ} für alle i,j}.

gluing.py: dim A=16, i.e. ein nichtkonstanter Freiheitsgrad zusätzlich zur 15-dimensionalen Diagonalen. Für eine nichtkonstante Sektion f sind die 14 Werte fᵢ paarweise verschieden. Der auf F₄ bestimmte projektive Rang der 14 augmentierten Koeffizientenpunkte b_i=(1,f_i) ist 10. Alle 16383 nichtleeren Teilmengen geprüft:

    |I|−1 ≤ (13/9)(rank{b_i:i∈I}−1)

mit Gleichheit für alle 14. Es ist egal, ob man die andere nichtkonstante Sektion wählt: Addition einer gemeinsamen Funktion und Skalierung ändert die affine Rangbilanz nicht.

## 2. Gleichheit und Stabilität [H]

Für jede Relation Σ_i w_i=0 mit w_i∈W_{r_i} gilt auch Σ_i f_i w_i=0 als Stellenvektor: An einer Stelle mit nichtnulligen Summanden liegen alle betreffenden S_i vor, und dort haben die f_i denselben Wert. Somit ist Σ f_i⊗w_i im Kern von F⊗W→V.

Wenn δ=0, sind die Räume W_{r_i} gemeinsam direkt. Denn eine minimale nichttriviale Relation hat skalare Koeffizientenliste w_i mit genau einer Relation; Σ f_i⊗w_i=0 erzwingt alle betreffenden f_i gleich. Zwei verschiedene i haben aber verschiedene f_i. Das ist der erste wirkliche Mehrkanal-Fano-Transport.

Quantitativ setze X=Σ_i W_{r_i}, h=dim X, b_i=(1,f_i) und E=Σ b_i⊗W_{r_i}. Kontraktion der ersten Koordinate hat Bild X und Kern, der mittels der übrigen Koordinaten injektiv in den δ-dimensionalen Fehlerkern landet. Damit v=dim E≤h+δ. Wähle eine Basis von X aus der Vereinigung W_{r_i}; Echelon-Pivotzählung wie im Fano-Satz des Nachtberichts I gibt

    Σ_i dim W_{r_i} − h ≤ (13/9)(v−h) ≤ (13/9)δ.

Insbesondere der von den 14 außergewöhnlichen skalaren Relationslinien erzeugte Tensorraum hat Dimension höchstens t+(13/9)δ.

Für jede nichtaußergewöhnliche r hat F|S_r Rang <15. Wähle eine nichtnullige Funktion f∈F, vanishing on S_r. Für w∈W_r gilt f⊗w∈ker(F⊗W→V). Der Koeffizientenspann B dieses Kerns in W hat Dimension ≤15δ. Durch Kontraktion mit einer Form, die auf f nichtnullig ist, folgt w∈B. Damit hat die ganze von nichtaußergewöhnlichen reinen Relationstensoren erzeugte Hülle Dimension ≤8·15δ. Für den **rein erzeugten Teil** R_pure von R=ker(P⊗W→V) folgt

    dim R_pure ≤ t+(120+13/9)δ.

Bei δ=0 gilt also dim R_pure≤t. Für den allgemeinen Raum R ist nur

    dim(PW)≥7t−dim(R/R_pure)−(120+13/9)δ

hergeleitet. Am arithmetischen Rand aus Bericht I sind δ=0 und L/t=56/9, also bleibt mindestens **7t/9 genuinely nichtrein erzeugter Relationsraum**. Keine stillschweigende Behauptung, dass R stets rein erzeugt sei. (Zum quantitativen Einbau für U≠Σ n_iW muss der zusätzliche U-Quotient separat gebucht werden.)

## 3. F₄-Gleichheitsrest, weiterer Hebel [H/N/V]

Der volle 15t-Produktspann impliziert v_N=3t, wenn zugleich U=nW und der Normalpreis voll ist (Bericht I). Für X_p⊂W* als Normalengruppen-Kovektorspannen, X_{p,+},X_{p,-} die beiden F₄-Projektivpunkte, X_p=X_{p,+}+X_{p,-}, folgt dann aus der gemischten Rang-9t-Sättigung:

    Σ dim X_p − dim∩X_p = 6t.

Denn der gemischte Quotient nach den Normalen hat volle 6t und Fano-Veronese-Bilder mit der einzigen Gesamtsummenrelation. Schreibe a_p=codim X_p, a=codim ∩X_p. Gleichheit ist äquivalent zu Σ a_p=a, also **die sieben Defekträume X_p^⊥ liegen direkt**. Damit hat der neue Rand eine weitere überprüfbare Struktur, nicht bloß eine skalare Arithmetik.

Conductor-Rechnung auf jedem einzelnen Ausnahme-S_r: dim{f:f P|S_r⊂F|S_r}=5 und seine Träger überdecken alle 30 Labels von S_r. Ein generisches f in diesem Raum ist nirgends null. Deshalb erzwingt δ=0 auf einem Raum, auf dem ein festes r global gilt, den vollen möglichen P-Rang 7t, nicht nur den skalaren Rang. Es gibt allerdings **keinen** gemeinsamen kompatiblen skalaren Conductorfaktor für alle 14 S_r (sectorcon.py: Rang 0). Diese stärkere direkte Verklebung fällt.

Weitere t=2-Tests: Für Relationsdreier (0,x),(y,0),(z,z) mit drei der 14 skalaren Ausnahmeformen, alle 364 Tripel, maximale F-Ränge 27,28,29 (<30), P-Rang 13. 80.000 deterministisch erzeugte Dreier (auch nichtaußergewöhnliche Formen, nicht vollständige Suche) ergaben keinen Träger mit F-Rang 30 und P-Rang <14. Das ist nur ein Test; er entscheidet nicht echte mehrdimensionale, nichtreine Relationsräume.

**Gezielter nächster Angriff:** Nicht weitere reine Tripel aufzählen. Bei E1=E2=0 und U=nW haben die beiden Relationsräume der konjugierten Farben (modulo der t-dimensionalen Trace-Relation) disjunkten Kern und gemeinsame Bilddimension η. Wähle F₂-definierte Basis des gemeinsamen Bildes; zu einer Relation r∈ker(ℓ n W) kann dann als gepaarte Relation ihre Konjugierte genommen werden. Die drei F₄-Skalierungen eines Projektivpunkts (p,±) verlangen auf derselben binären Auswertung ξ, dass die konjugierte Auswertung des gepaarten r in F₂ liegt. Für zwei verschiedene Phasen γ ist das nur mit Nullwert möglich. Überlappungen der Phasen und die directen Normalendefekträume könnten so **entangled** Relationskanäle bepreisen. Ziel: allgemeine Gleichheit oder quantitative Störung für den nichtreinen Rest; wenn unmöglich, ein expliziter mehrkanaliger Gegenzeuge. Danach andere Hebel wählen. Die exakte Steigung bleibt offen.

Programmnachweise im Arbeitsordner: multichannel.py, gluing.py, sectorcon.py, search_triangles.py, sowie Model/check aus Bericht I. Die Sektion und ihre komplette 2^14−1-Rangtafel sind in gluing_verify.py nachrechenbar. Dieses Dokument ist ein Zwischenstand, noch nicht als neuer Steigungswert zu präsentieren.

Ergänzung zur Erweiterungskörperfrage in §2: Auch wenn ein reiner Relationstensor über einem größeren Körper als F₄ vorliegt, ist sein Träger eine Teilmenge der 42 binären Labels. Hat F dort Rang 15, so hat der Nullraum von P auf diesem Träger über F₄ (und über jeder Erweiterung) Dimension höchstens eins; daher ist die Richtung eine der 14 F₄-Linien. Andernfalls existiert eine nichtnullige F₄-Funktion aus F, die auf dem Träger verschwindet, und der zugehörige Koeffizient liegt wieder in B. Die Behandlung der reinen Tensoren erfordert also keine Annahme eines F₄-definierten W_{r_i}.

## 4. Neue exakt duale 14-Punkte-Formulierung (nachgereicht vor 01:00 MEZ)

[H] Die Funktionen P=ℓ_i n_j haben Grad 4 in den drei F₄-Koordinaten von ℓ (n=ℓ×ℓ^[2]); die Quadriken Q=ℓ_iℓ_j Grad 2. Auf den 14 nichtbinären Projektivpunkten C von PG(2,4), mit beliebigen F₄*-Repräsentanten ℓ_C, gilt **P|C = (Q|C)^⊥** (gewöhnliches Skalarprodukt). Denn das Paarprodukt einer P- und Q-Funktion ist homogen vom Grad 6, also invariant unter F₄*-Skalierung. Die Summe über die 14 Punkte entspricht in Charakteristik 2 der Summe über alle 64 Vektoren in F₄³: an den binären Rang-eins-Punkten und null verschwindet n. Jedes Grad-6-Monom summiert dort zu null, denn eine nichtnullige Summe verlangt an allen drei Variablen einen positiven durch 3 teilbaren Exponenten, insgesamt mindestens 9. Orthogonalität folgt; die exakten Ränge sind 8 und 6. Dies ist mehr als ein beobachteter Isomorphismus von kleinen Tabellen.

Setze X_C = Summe der tatsächlichen W-Auswertungskovektorräume über alle drei Phasen am Projektivpunkt C, X=W*, Z_C=X_C^⊥⊂W. Für einen Funktionscode A auf den 14 Punkten mit Zeilenrang a bezeichne r_A(X)=dim Σ_C a_C⊗X_C. Dann gilt die exakte duale Formel

    r_A(X)=Σ_C dim X_C − (14−a)t + r_{A^⊥}(Z).

Denn der Kern der Bildabbildung auf ⊕ X_C ist der Schnitt von A^⊥⊗X mit ⊕ X_C; sein Kodimensionsrang ist der duale Rang r_{A^⊥}(Z).

Volle F-Injektivität impliziert r_Q(X)=6t und r_M(X)=9t separat, M=span{ℓ_iℓ̄_j}, auf den 14 Punkten. Daher **P(Z) und M^⊥(Z) sind beide direkte Summen** (Rang jeweils Σ dim Z_C). Die gesuchte Ungleichung L≥7t wird exakt zu

    r_P(X)=8t − (Σ dim Z_C − r_Q(Z)),
    Σ dim Z_C − r_Q(Z) ≤ t.

Dies ist eine reine 14-Punkte-Frage mit binären Teilräumen Z_C und zwei Direktheitseingängen. Sie kann erheblich leichter als der ursprüngliche Brent-Lift sein; der Beweis der letzten Ungleichung fehlt. M^⊥ hat Rang 5 und ist ein Fano-Affincode: auf den beiden Projektivpunkten über p hat ein Relationsvektor Koeffizienten mit gemeinsamer Summe λ (alle p), während die zweite Koeffizientenliste b_p die drei Normalengleichungen erfüllen muss (mit einem festen λ-abhängigen rechten Glied); die homogene Lösung ist b_p=x₀+p·x. Diese Struktur könnte einen weiteren quantitativen Kreuzpreis wie F5/2 ergeben.

[N] Alle 2^14 Teilmengen der projektiven P-Zeilen wurden als 6437 verschiedene P-Abschlussmengen komprimiert (flats.py). Die skalare Ungleichung rank M(S)≤rank P(S)+2 gilt in allen 6437 Abschlussmengen; volle M9 bedeutet P≥7. Sie ist **nicht** automatisch eine Tensorungleichung bei mehreren W-Kanälen. Ein Suchpilot nach einem 13-dimensionalen P-FLAT für zwei Kanäle (search_flat.py) läuft; der bisherige Spitzenfall deckt M-Rang 17 von 18 und Q-Rang 12 von 12, insgesamt 29 statt 30. Das ist keine Vollsuche. Für einen exakten t=2-Test können die drei binären Kovektorgruppen nach den 6437 skalaren Abschlüssen komprimiert werden: bei drei Teilmengen S₁,S₂,S₃ ist z.B. der P-Gesamtrang Σ r_P(S_i)−dim∩_i P(S_i). Entsprechend für Q und M. M-Vollrang und Q-Vollrang verlangen, dass die drei jeweiligen Annullatorräume direkt liegen. Prüfe, ob die kleine duale 14-Punkte-Fassung einen typfreien Satz erlaubt oder ein konkretes Gegenmodell liefert. Keine neue Steigung aus §4 behauptet.

## 5. Vollständiger Zweikanalsatz (weiterer tatsächlicher Fortschritt)

**[N/H] Für t=2 und beliebige binäre Auswertungsteilräume an den 14 Projektivpunkten gilt bereits aus r_M(X)=18 die Folgerung r_P(X)≥14.** Keine Annahme voller Q-Auswertung nötig. Das ist vollständig geprüft, kein Zufallstest. Der folgende kleine Reduktionsbeweis stellt die Vollständigkeit des Rechners sicher.

Die drei nichtnulligen binären Koeffizientenkovektoren sind 1,2,3=1+2. Zu jeder ξ-Gruppe seien A_i der lineare P-Zeilenspann der dort möglichen Labels, B_i der entsprechende M-Zeilenspann. Es ist zulässig, jede Gruppe zur P-Abschlussmenge zu erweitern (P-Rang bleibt gleich, M-Rang kann nur steigen). Schreibe r_i=dim A_i, m_i=dim B_i. Dann

    r_P(X)=r_1+r_2+r_3−dim(A_1∩A_2∩A_3).

Die entsprechende Formel gilt für M. Ferner erzwingt M-Vollrang für jedes i den vollen M-Rang 9 der Vereinigung der beiden anderen Gruppen, weil dies die Projektion auf den eindimensionalen Quotienten des Koeffizientenraums nach ξ_i ist. Nach der vollständigen skalaren Tafel hat jede solche Vereinigung P-Rang mindestens 7. P-Rang ≤13 würde daher r_i≤6 für alle i bedeuten (Kern der Projektion enthält A_i).

Aus der exakten 6437-Flats-Tafel: Bei r_i≤5 gilt m_i≤r_i; bei r_i=6 gilt m_i≤7. Daher müssen mindestens zwei r_i=6 sein, sonst Σm_i≤17. Vertausche die drei binären Richtungen, so dass r_1=r_2=6. Die dritte Gruppe muss r_3≥4 haben. P-Rang ≤13 erzwingt nun rank(A_1+A_3)=rank(A_2+A_3)=7, weil ihre M-Ränge 9 sind; die entsprechenden P-Abschlussmengen sind unter den genau 14 außergewöhnlichen skalaren Hyperplanes mit Rangpaar (7,9). Die erste 6er-Gruppe liegt also in einer dieser 14 Hyperplanes, die zweite in einer anderen oder derselben, die dritte in ihrem Schnitt. Das begründet die vollständige Reduktion der Eingabe, ohne willkürliche Suchbreitengrenze.

Der Rechner exact_t2_m.py durchläuft beide Hyperplanes und sämtliche geschlossenen Gruppen in ihnen bzw. ihrem Schnitt. Test auf P-Gesamtrang ≤13 mittels der dualen 8D-Annullatorräume, dann M-Vollrang mittels gemeinsamer Direktheit der drei M-Annullatorräume. **987.546 Paare**, **1.325.436** arithmetisch/scalar zulässige Kombinationen, **7.056** mit verlangtem P-Rang ≤13. **0 mit M-Vollrang**. Die stärker gefilterte Rechnung exact_t2.py, die zusätzlich Q-Vollrang verlangt, gibt dieselben Zahlen. Es wurde kein Suchlimit erreicht.

Daraus folgt insbesondere: An der vollen Gleichheitsecke des Nachtberichts I muss jede binäre 2D-Koeffizientenprojektion des P-Spanns Rang ≥14 haben (M projiziert auf den vollen 18er-Raum). Das ist eine echte neue Bedingung im beliebigdimensionalen Modell; sie bedeutet NICHT automatisch P-Rang ≥7t. Ein hochdimensionaler nichtreiner Relationscode kann alle kleinen Projektionen bestehen. Aufgabe ist nun ein allgemeiner quantitativer Rangvergleich r_M(X)−r_P(X)≤2t (oder ein Gegenmodell). Die Fano-Sektion, Dualität und die direkten Normalendefekträume liefern drei strukturelle Anschlüsse. **Noch keine neue Steigungszahl** aus diesem Abschnitt.

Referenzrechnung: exact_t2_m.py, exact_t2.py. Die Programme nutzen nur die Python-Standardbibliothek. Die 6437 Flats sind aus allen 2^14 Teilmengen komprimiert, nicht aus einer angenommenen Klassifikation. Der 29/30-Nahzeuge im heuristischen Test ist kein Gegenbeispiel. Aus seiner Suche wird keine Vollständigkeit abgeleitet.
