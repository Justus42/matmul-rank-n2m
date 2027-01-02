Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff XV: Der Farbnullraum als direkte Summe reiner Auffaltungskerne

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesereferenz [main 1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an XIV. Nur gelesen; kein Lean, unabhängige Gegenlese offen. H/N/Ü/V wie zuvor.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **σ₃ ist exakt der Rang einer direkten Summe aus drei reinen inneren Richtungs-Kernen der 6m-Auffaltung.** θ ist die Dimension ihres gemeinsamen Restquotienten. | H/N | Unabhängige A⊗B-Produkte, jede Breite, auch außerhalb der straffen Lage. |
| Bei Δ=D−2q=0 zerfällt diese ganze Summe nach den sieben Normalengruppen; bei Δ>0 beträgt der Verlust höchstens 84Δ. | H/Ü | XIV plus neue reine Kernbeschreibung. |
| Ein explizites lokales Sechs-Rahmen-Modell mit perfekter B/C-Defektpaarung, Δ=0, u=2, q=1 und σ₃=1 existiert. | N/H | Nur lokale Paarungsrelaxation; kein echtes Brent-Verfahren, kein Gegenbeispiel zur Steigung. |
| Keine unbedingte neue Steigung. | Grenze | Nachtwert bleibt 4317539/882847; der neue σ₃-Preis aus XIV ist nicht ausgeschöpft. |

Urteil: Der bisher abstrakte Defekt σ₃ ist mit einer sehr einfachen, typfreien Auffaltungsidentität jetzt exakt geometrisch beschrieben. Dies ist der direkte Anschluss an XIV. Die lokale Paarung allein reicht aber nicht, um σ₃=0 zu erzwingen. Es gibt einen kleinen, überprüfbaren Gegenzeugen schon auf sechs invertierbaren Rahmen einer einzelnen Fano-Normale. Das grenzt die weitere Arbeit auf die tatsächlichen globalen Brent-Kopplungen und Minimalität ein.

## 1. Drei reine Richtungsräume [H]

Notation aus V/XIV: U V=I_{6m}, K_B=ker U, dim K_B=ε. Für eine der drei binären inneren Richtungen c∈F₂²\{0} ist P_{t,c}=A_tc, R_{t,c}=B_tᵀJc mit J=[[0,1],[1,0]]. Die Pfadprojektion D_c wird von P_{t,c}⊗R_{t,c} erzeugt. Y_c bezeichnet die Stellen mit P_{t,c}=0.

Im Auffaltungskoordinatenraum definiere L_c als reinen Richtungsraum: auf Ω bestehen die lokalen beiden Koordinaten aus c z_t, auf Y mit P_{t,c}≠0 aus z_t (Y_c ist null). Der Raum ist isomorph zu F₂^{r−|Y_c|}. Seine U-Bilder sind genau der Spann S_c der P_{t,c}⊗B_t.

### 1.1. Exakte Rankformel

Betrachte den physikalischen 3m-dimensionalen Unterraum F₂³⊗(c⊗F₂^m) in der 6m-Auffaltung. Die V-Bilder seiner Vektoren liegen in L_c: auf Ω gilt V_t(v⊗(c xᵀ))=c (xᵀ C_tᵀ v), auf Y wird dieser Ausdruck mit der inneren Zeile von A_t kontrahiert. Wegen UV=I ist der gesamte physikalische Unterraum in S_c enthalten.

Projiziere die innere B-Zeilenkoordinate auf ihren alternierenden Partner Jc. Der Kern dieser Projektion im physikalischen 6m-Raum ist genau der soeben enthaltene 3m-Unterraum. Das Bild von S_c ist exakt D_c. Daraus

    dim S_c=3m+dim D_c
    dim(K_B∩L_c)=r−|Y_c|−3m−dim D_c
                  =v−|Y_c|−dim D_c=σ_{3,c}.        (PC)

Dies ist eine Dimensionsgleichheit, nicht nur eine Schranke.

### 1.2. Gemeinsame Direktheit

Sei z_c∈K_B∩L_c für die drei Richtungen e₁,e₂,e₁+e₂ und Σ_c z_c=0. Auf jeder Ω-Stelle müssen die drei skalaren Koeffizienten gleich sein; auf Y müssen die beiden aktiven Koeffizienten gleich sein. Es gibt also einen einzigen Stellenvektor z, aus dem alle drei z_c gebildet sind. Die ersten beiden U-Nullsummen lauten Σ z_t p_t⊗B_t=0 und Σ z_t q_t⊗B_t=0. Zusammen ist dies eine Relation unter den A⊗B-Produkten. Deren Unabhängigkeit erzwingt z=0. Somit

    **K_pure=⊕_{c=e₁,e₂,e₁+e₂}(K_B∩L_c),  dim K_pure=σ₃.**
    **dim(K_B/K_pure)=ε−σ₃=θ.**                   (PD)

Der Satz braucht keine Straffheit und keinen Spezialisierungsvergleich. Das Duplizieren eines Produktes zerstört exakt die Direktheit, wie die Gegenprobe im Prüfer zeigt.

## 2. Anschluss an XIV: normalgruppenlokale Farbnullräume [H/Ü]

Bei Δ=0 ist K_B=⊕_n (L_n⊗R_n) im Sinne von XIV, d.h. nach Wechsel von den lokalen A_t-Koordinaten zu einer festen Ebene L_n=n⊥ auf jeder Normale n; R_n=ker Γ_B auf Ω_n. Die reinen Richtungsräume L_c sind unter Abschneiden einzelner Normalengruppen invariant. Daher zerfallen K_pure und seine drei Summanden exakt in sieben Normalengruppen.

In einer fest gewählten Basis von L_n: sei P_{t,c}=(P_{t,c,1},P_{t,c,2})∈F₂²\{0}. Schreibe

    T_{n,c}={z∈F₂^{Ω_n}: P_{c,1}z, P_{c,2}z∈R_n}.

Die Multiplikationen sind punktweise. Dann folgt ohne weitere Annahme die lokale Rangformel

    σ₃=Σ_{n,c} dim T_{n,c},     Δ=0.                (PL)

Für Δ≥0 gibt XIV die Kodimension des normalgruppenlokalen Kernanteils mit ≤28Δ an. Der Schnitt jedes der drei reinen Kerne mit diesem Anteil kostet höchstens 28Δ, insgesamt höchstens 84Δ. Die normalgruppenlokale Direktheit bleibt erhalten. Das liefert eine quantitative Version von PL.

Diese Beschreibung ist klein: auf jeder Normalengruppe gibt es nur sechs Rahmentypen. Man darf daraus jedoch nicht schließen, dass die lokalen Koeffizientenräume skalare Masken oder direkt zerlegte Kanäle sind.

## 3. Gegenmodell zur bloßen Paarungserzwingung [N/H]

Wir wollten aus perfekter Defektpaarung und Δ=0 schon σ₃=0 ableiten. Im abstrakten lokalen Paarungsmodell ist das falsch. Fixiere die Normalenebene F₂² und die sechs geordneten Rahmentypen in folgender Reihenfolge:

    (1,2), (1,3), (2,1), (2,3), (3,1), (3,2).

Die drei Nichtnullpunkte sind als Bitmasken 1,2,3 bezeichnet. Ein Stellenvektor ist eine 6-Bit-Maske. Wähle:

    R=span_F2(3,13), U_C=span_F2(15,38).

Bedenke R als B-Relationsraum (zum Beispiel als Quotient der sechs formalen B-Stellen durch R). Die U_C-Relationen sind hier nur als lokaler Koeffizientenraum vorgegeben, noch nicht aus einem Brent-Verfahren rekonstruiert.

Für die zwei Basisrichtungen des Normalenplanes bilde vier Syzygien in L_n⊗R in der ursprünglichen A-Gauge mittels S_i(z)=(q_i z,p_i z). Ihre Paarung mit U_C² hat Rang 4 (volle, nichtentartete Paarung). Für φ=(1,ω), ψ=(1,ω²) sind die beiden reinen Ω-Kerne der *Momentrelaxation*

    Z_α^0={z∈R_F4: α_i z ⟂U_C für i=1,2}

je eindimensional und direkt; ihre Koeffizientenmasken im angegebenen R-Basismodell sind 7 bzw. 6 (Ziffern in 2-Bit-F₄-Packung). Somit ε=4, u=2, D=2, q=1, Δ=0 und e_Y=0 auf Ebene der Paarungsrelaxation. Alle reinen drei Richtungs-Kerne sind wie in §2 berechnet: T_1=span(3), T_2=T_3=0. Es gibt also σ₃=1, obwohl die volle Defektpaarung und der lokale kritische Zweifarbenrand gehalten werden. T_1∩T_2=0 sichert im lokalen B-Quotienten auch die Unabhängigkeit aller sechs A⊗B-Produkte.

Kein Anspruch, dass Z^0 die wirklichen reduzierten Ausgabepencil-Kerne eines Brent-Verfahrens sind. Gerade die zusätzlichen Gleichungen des echten Pencils und vollständige Zielspann-Erzeugung fehlen. Das ist die wichtige Grenze dieses Gegenzeugens. Er widerlegt nur den Versuch, σ₃=0 aus lokaler Paarung, Normalenlokalität und Produktunabhängigkeit allein zu folgern.

Der Prüfer local_model.py findet den Zeugen deterministisch nach 2020 Paarversuchen in 651 möglichen zweidimensionalen binären Unterräumen von F₂⁶ und kontrolliert seine vier Ränge. Es wird keine Vollständigkeit des lokalen Katalogs behauptet.

## 4. Reproduktion [N]

pure_defect.py rekonstruiert das 79er-Verfahren und dieselben fünf unabhängigen Brent-Gegenproben aus XIII/XIV, prüft die volle Brent-Identität und die exakten drei Richtungsränge im physikalischen Raum. Die Zahlen stimmen mit den separat aus den Pfadtupeln errechneten σ₃ in XIV:

| m,r | (σ₃,1,σ₃,2,σ₃,3) | σ₃ | θ |
|---|---|---:|---:|
|16,79|(0,0,0)|0|0|
|28,194|(0,0,27)|27|37|
|10,80|(1,3,20)|24|34|
|24,177|(9,8,33)|50|40|
|60,417|(1,1,60)|62|82|
|102,696|(1,1,84)|86|118|

Die Summe der drei Kerne wird in allen sechs Fällen direkt im ursprünglichen Koordinatenraum nachgerechnet. Eine absichtliche Produktduplikation liefert die erwartete Dreierrelation. POSIX-run.sh, SHA256SUMS, Referenz ohne Zeiten.

## 5. Was sich ergibt

- Die neue Zeile aus XIV zwingt mindestens σ₃/k≈0,03779 am bisherigen unteren Gleichheitsrand. Nun ist genau bekannt, an welcher Stelle des Auffaltungskerns diese Dimensionen liegen müssen.
- Die reine lokale Defektpaarung ist selbst in der kritischen Gleichheit nicht stark genug, um σ₃ zu streichen: der Sechs-Rahmen-Zeuge zeigt die konkrete Hürde. Ein weiterer Minimalitätssatz muss die wirklichen Brent-Koeffizienten, die volle Zielspann-Erzeugung oder das exakte statt des Momentpencils benutzen.
- Kein weiterer unbedingter Zahlengewinn und keine exakte Steigung. Das nächste sinnvolle Ziel ist ein **globaler Preis für die reinen Farbkerne**, nicht ein weiteres Register von kleinen Breiten.
