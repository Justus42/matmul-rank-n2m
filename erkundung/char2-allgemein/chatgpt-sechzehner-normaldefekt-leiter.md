Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz XVI: der echte Normaldefekt-Leiter und seine Spur

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Eingänge aus den vorigen Lieferungen am Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), nur gelesen. Keine Änderung im Repo. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean ausstehend.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **NL: Jeder wirkliche Normaldefekt besitzt drei gewichtete Hebungen in den tatsächlichen Ω-Koeffizientenraum.** Ihr Normalenmoment im gemeinsamen Transporter ist exakt `I₃⊗h_*`, das ungewichtete Moment ist null. | H/N | alle Breiten, alle Pfad- und Klassendefekte nach dem ausdrücklich bezeichneten Klassenschnitt; nicht nur Syndromdefekte |
| **NL-Preis:** `o ≥ rank(h,nh)+b+(e_N−t)+max(ceil(f/2),a)` mit `t=rank h_*`, `f,a` affine Bild- und Konstantenränge des spurfreien Defekts. | H/N | allgemeines binäres Verfahren; keine Minimalität vorausgesetzt |
| **Gemeinsamer Kern:** `im h_* ⊆ (∩ker T_i) ∩ (∩_P H_P)`; die drei T_i kommen aus der echten Normalen-/Transporterauswertung. | H/N | alle Breiten; bei vollem Normalenrang `3N` exakt definierte T_i modulo dem zusätzlichen Moment |
| **Gruppenpreis mit e_N statt ΔΩ; echter Pfadpreis für den gewichteten Normaldefekt.** | H/N | e_N ist der aktive, nicht bloß mögliche Defekt, `δ_syn ≤ e_N ≤ ΔΩ` bei c=0. |
| **Straffer Rest:** Wenn t=0 oder t≤8e_N/9, gilt in minimaler Gegenbreite unter den bisherigen P*-Eingängen m≥122k/11; beim alten 11k-Gleichheitsrand muss e_N=t=δ_syn=ΔΩ=k/2 sein. | H/Ü/N | ausdrücklich straffer Bereich, kein Schluss für alle Algorithmen |
| Allgemeines r≥79m/16 | V | weiter offen; der Spurteil t ist die neue exakte Hürde. |

Der Unterschied zur bisherigen Rechnung: Nicht nur der Defektrang wird in ein LP eingesetzt. Wir kennen jetzt die realen drei Koeffizientenlisten, die jeder Defekt erzwingt, einschließlich ihrer exakten Abbildung im ersten Transporter. Der verbleibende aktive Defekt zerfällt in einen spurfreien Anteil mit positivem Ω-Preis und einen sehr speziell gekoppelten gemeinsamen Spuranteil.

## 1. Normaldefekt ohne Syndromvoraussetzung [H/Ü]

Notation wie XV: V=F₂³, X=F₂^m, o=|Ω|, Λ voller Punkt-Farb-Gruppenrelationsraum, b=dimΛ, f_t∈Λ* die Koordinatenfunktionen. Am Rahmen t sind p=P₀,q=P₁,r=P₂=p+q und x₀+x₁+x₂=0. U_B=⟨f_t:t∈B⟩ für B=(P,c); G_B ist der wirkliche rechte Spann der Ω-Werte dieses Kastens, S=Σ dim U_B. Schreibe φ:F₂^Ω→⊕_B G_B für die Gruppensummation, also kerφ=Λ. Der volle physische Defektraum hat Dimension ΔΩ und ist der Kern von (d_B)↦Σ P⊗d_B.

Sei Z_N der Raum der Familien g_B:U_B→V, für die an jeder Stelle t ein v_t∈V und Skalare α_{t,c} existieren mit

    g_{P_c,c}(f_t) = v_t + P_c α_{t,c}.                 (N0)

Dies ist genau der Normalenraum nach Nullsetzen des lokalen Klassenkoeffizienten: die drei Normalenauswertungen müssen gleich sein, und in der Rahmenebene müssen die beiden r-Koeffizienten der Differenzen g₀+g₂ und g₁+g₂ übereinstimmen. Diese Beschreibung benötigt nicht die Klassenunabhängigkeit. Die Zerlegung in (N0) ist eindeutig, weil drei verschiedene Punktgeraden keinen gemeinsamen von null verschiedenen Vektor haben.

Für g∈Z_N setze

    d_B=Σ_{t∈B} α_{t,c} x_{t,c}.

Für jede Box verschwindet Σ g_B(f_t)⊗x_{t,c}, da alle Koordinaten von g_B globale lineare Kombinationen der Λ-Listen auf U_B sind. Daher gilt

    Σ_{t∈B} v_t⊗x_{t,c}=P⊗d_B.                        (N1)

Summiert man über alle drei Farben und alle Stellen, ist die linke Seite null, weil die drei rechten Werte an der Stelle zu null summieren. Somit ist d ein wirklicher Defekt. Sein Kern besteht exakt aus den globalen v:Λ*→V plus den boxweisen punktparallelen Abbildungen: Bei d=0 liefert N1 jede Koordinate von v_t in Λ, und dann ist g_B−v auf U_B punktparallel. Umgekehrt liefern die trivialen Abbildungen d=0. Die Summanden sind direkt; der triviale Raum hat Dimension S+3b.

Definiere

    D_N=Bild(d:Z_N→⊕G_B),    e_N=dim D_N=dim Z_N−S−3b.

Insbesondere e_N≤ΔΩ. Die Rechnung arbeitet mit dem tatsächlichen Z_N, nicht mit bloßen formalen möglichen Defekten. Im Gruppenpreis GP★ aus XV kann nach seinem Γ-Schnitt der Schnitt auf d=0 deshalb mit e_N statt ΔΩ bezahlt werden:

    S+e_N+c+χ ≥ 13b−3j+η.                              (GP_N)

c,χ,j,η wie XV; die alten Schranken j≤b+c und χ≤3c bleiben. Bei c=0 ist der aktive Syndromdefekt δ_syn aus XV ein Unterraum von D_N, also δ_syn≤e_N. Der exakte GC★ bleibt stärker, sofern δ_syn separat verfügbar ist. Das ist keine neue Konvention, unter der ΔΩ selbst kleiner würde.

## 2. Der Normaldefekt-Leiter NL [H]

### 2.1 Drei echte Koeffizientenlisten

Wähle linear Urbilder g für d∈D_N und bilde `v_i(d)=(v_{t,i})_t` für i=1,2,3. Änderungen des Urbildes ändern v_i nur modulo Λ; wegen N1 gilt exakt

    φ(v_i(d))_B=P_i d_B.                               (NL1)

Somit ist jede Linearformgewichtung der Defektliste mit den äußeren Punktkoordinaten in der **wirklichen** φ-Bildfläche realisiert. Setze W=Σ_i{(P_i d_B)_B:d∈D_N}, e₁=dim W. Das Urbild Λ+Σ_i im v_i hat Dimension b+e₁.

### 2.2 Handherleitung des Spurgesetzes

Verwende den gemeinsamen Transporter F:X→V⊗H aus dem Hilbertmodulbericht (Ü), N=dim H, h_t∈H mit F(x_{t,c})=P_c⊗h_t. Für alle P,c existiert h_B eindeutig mit F(d_B)=P⊗h_B; aus N1 folgt

    Σ_{t∈B} v_t⊗h_t=P⊗h_B.

Hier wurde nur die gemeinsame Auswertung F angewandt und anschließend entlang des von null verschiedenen P kontrahiert.

Setze W_h=Σ_t v_t⊗h_t. Summiert über P bei festem c gilt W_h=Σ_P P⊗h_{P,c}, also unabhängig von c. Andererseits für alle i,j

    Σ_t P_{t,c,i} v_{t,j}⊗h_t = Σ_P P_i P_j ⊗ h_{P,c}.

Summiert über c ist dies null, weil Σ_c P_{t,c}=0. Bei i=j steht rechts dreimal die i-te Koordinate von W_h; über F₂ ist das W_h,i selbst. Daher

    Σ_t v_t⊗h_t=0,    Σ_P P⊗h_{P,c}=0 für jedes c.     (NL2)

Fanos Hamming-Lemma (die 7 Punktspalten haben Rang 3 und die vier affinen Funktionen liegen im Kern) gibt pro Farbe die **affine** Funktion

    h_{P,c}=a_c+M_c P.

Aus der Defektgleichung Σ_{P,c} P⊗d_B=0 folgt nach Anwendung von F: Σ_P P⊗P⊗Σ_c h_{P,c}=0. Die sieben P⊗P spannen den 6-dimensionalen symmetrischen Raum; ihre einzige Relation ist die Summe aller sieben. Also existiert ein gemeinsames h_*(d)∈H mit

    Σ_c h_{P,c}=h_*(d) für alle sieben P.                (NL3)

Nun n_t=p×q. Seien i,j verschieden und l die dritte äußere Koordinate. Dann `n_{t,l}=Σ_c P_{t,c,i} P_{t,c,j}`; dies folgt durch Ausmultiplizieren von r=p+q. Für jede Koordinate k folgt

    Σ_t n_{t,l} v_{t,k} h_t
        = Σ_{P,c} P_i P_j P_k h_{P,c}
        = [k=l] h_*(d).

Denn über den sieben nichtnulligen binären Punkten hat das Produkt dreier verschiedener Koordinaten die Summe 1, während ein Produkt aus nur zwei verschiedenen Koordinaten die Summe 0 hat. Damit **ohne irgendeine skalare Fallrechnung**:

    Σ_t v_{t,i} h_t=0,
    Σ_t v_{t,i} n_t⊗h_t=e_i⊗h_*(d).                    (NL4)

Die Normalen-/Transporterspur des Defekt-Leiters ist daher ein echtes skalares I₃ in den drei äußeren Koordinaten, kein freier Rang-3-Fehler. NL gilt für ganz Z_N, nicht nur den primären Syndromkern aus XV. Der Versuch mit dem ersten Transporter ist damit wesentlich allgemeiner als die ursprüngliche row_defect-Rechnung.

### 2.3 Unfarbige physische Punktwerte

Setze d_P=Σ_c d_{P,c}. Die Defektgleichung ist Σ_P P⊗d_P=0; schreibe eindeutig `d_P=A+L P`. Nach NL3 gilt F(d_P)=P⊗h_*. Somit F(A)=0 und `F(L e_i)=e_i⊗h_*` für jedes i, durch Vergleich der affine Koeffizienten. Insbesondere liegt der gesamte unfarbige Defekt mit h_*=0 im wirklichen Transporterrest ker F. Bei h_*≠0 sind mindestens drei unabhängige rechte Richtungen sichtbar. Für den Spurraum T=im h_* der Dimension t gilt daher, für die Gesamtheit der unfarbigen Defekte, `dim span F(d_P)=3t`.

## 3. Exakter Preis im Ω-Raum [H]

Schreibe H₀:F₂^Ω→H, λ↦Σ λ_t h_t, und N₀:F₂^Ω→V⊗H, λ↦Σ λ_t n_t⊗h_t. Beide töten Λ: die erste Behauptung folgt direkt aus den Boxrelationen nach Anwendung von F, die zweite daraus, dass n die Offdiagonalkoordinaten von Σ_c P_c⊗P_c sind und jede gewichtete Boxsumme h null ist. Bezeichne den gemeinsamen Rang mit J₀=rank(H₀,N₀). In der üblichen vollen Normalenlage J₀=3N+u, `u=rank H₀|ker N₀` (Ü: voller Normalenrang aus dem Hilbertmodulbericht; die allgemeine neue Zeile benutzt auch ohne diesen Eingang J₀).

Nach NL4 liegt Λ+Σ im v_i in ker H₀, sein N₀-Bild ist genau V⊗T von Dimension 3t. Sei D_N⁰=ker h_* und

    e₀=e_N−t,
    W⁰=Σ_i{(P_i d_B)_B:d∈D_N⁰},    w₀=dim W⁰.

Es gilt **exakt** `w₀=e₁−3t`: Für eine Summe Σ_i v_i(d_i) ist der Normalenmomentwert null genau dann, wenn alle drei h_*(d_i) null sind. Somit hat der Leiter im gemeinsamen Momentenkern Rang b+w₀. Insbesondere

    o ≥ J₀+b+w₀.                                      (NL5)

Dies ist ein Preis im echten Ω-Koeffizientenraum (nicht im formal vergrößerten Endpunktmodell).

### 3.1 Zwei allgemeine Multiplikationspreise für affine Defekte

Für d∈D_N⁰ bilde die gemeinsame, affine Punktfunktion

    P ↦ (d_P, h_{P,0},h_{P,1},h_{P,2}) ∈ X⊕H³.

Sei f der Rang dieser Abbildung auf D_N⁰, a der Rang ihrer Konstantenkoordinate. Punktweise Multiplikation mit P_i kommutiert mit der Projektion auf diese Funktionen: an beliebigen Boxlisten wird das h-Bild durch F(d_B)=P⊗h_B gewonnen. Für den Kern der Abbildung (Dimension e₀−f) sind mindestens e₀−f unabhängige gewichtete Listen verfügbar: über F₈ wähle eine Linearform, deren sieben Auswertungen sämtlich nichtnull sind, und multipliziere. Körperwechsel ändert keinen binären Rang.

Zwei Schranken für einen beliebigen f-dimensionalen Raum E affiner, vektorwertiger Funktionen P↦A+MP:

**(M1) Multiplikationsrang mindestens ceil(3f/2).** Skalar genügt die vollständige Tafel der Unterräume des 4-dimensionalen affinen Raums über F₂. Nach Dimension 1,2,3,4 sind die minimalen Ränge des Spanns aller Produkte mit P_i gleich 2,4,5,6. Der Prüfer zählt die 15,35,15,1 Unterräume unabhängig mittels kanonischer Basis auf. Für vektorwertige Funktionen filtere nach den Zielkoordinaten, d.h. zuerst nach Nullwerden der vorigen Koordinaten. Die jeweiligen führenden skalaren Teilräume haben Dimensionssumme f. Multiplikation mit P_i respektiert die Filtration; die gewichteten Bilder der führenden skalaren Teilräume geben eine Untergrenze der jeweiligen Quotientenränge im Produktspann. Aufsummieren gibt die Schranke. Dasselbe Argument für homogene Funktionen hat die Minima 3,5,6 und daher Rang mindestens 2f.

**(M2) Multiplikationsrang mindestens f+a.** Erweitere nach F₈ und identifiziere die sieben P mit s∈F₈*. Affine Funktionen haben die Form `a+b s+c s²+d s⁴`; die drei Frobeniusfunktionen sind linear unabhängige lineare Koordinaten (eine nichtnullige Kombination ist ein Polynom vom Grad ≤4 und kann nicht alle sieben Punkte treffen). Beide Multiplikationen mit s und s² sind injektiv. In einer gemeinsamen Bildfunktion `s f₁=s² f₂` muss der konstante Anteil von f₁ null sein: die einzige s-Monomkomponente links ist s a₁, rechts gibt es in s² f₂ nur die Exponenten 2,3,4,6. Alle auftretenden Exponenten 1..6 sind vor sieben Punkten unabhängig. Somit ist die Schnittdimension höchstens f−a; die beiden Bilder haben gemeinsam Rang mindestens 2f−(f−a)=f+a. Dies gilt ebenso für vektorwertige Funktionen. Der Prüfer kontrolliert im Skalarfall die 4096 Funktionen je Gewicht und 64 gemeinsame Bildfunktionen. Er prüft weitere 300 Mehrkanalräume bis Zielbreite31 auf beide Preise.

Der Kernanteil e₀−f plus der größere Bildpreis ergeben

    **w₀ ≥ e₀+max(ceil(f/2),a).**                      (NL6)

Eingesetzt:

    **o ≥ rank(H₀,N₀)+b+e_N−t+max(ceil(f/2),a).**     (NL7)

Im Fall, dass alle drei Farbdefekte bereits für sich reine Hamming-Relationen sind (z.B. σ₂=0), darf bei NL6 die ganze gefärbte Funktion `(d_{P,0},d_{P,1},d_{P,2})` als affines Bild benutzt werden, mit f=e₀ und a gleich Rang aller drei echten Konstanten. Dann `w₀ ≥ max(ceil(3e₀/2),e₀+a)`.

### 3.2 Echter zweiter Pfadpreis

Für die tatsächlichen Leiterlisten gilt Π_c(v_i(d))=Σ_P P_i P⊗d_{P,c}. Das ist direkte Gruppensummation, insbesondere handelt es sich um wirkliche Ω-Pfadtupel, nicht um nur einzeln zulässige künstliche Farbvektoren. Setze e_act=dim ker(Π|Ω)−b wie XIII. Auf W⁰ hat diese Pfadabbildung höchstens e_act Kerndimension. Im gemeinsamen physischen rechten Raum J=span{d_B:d∈D_N⁰} gilt somit

    dim(V_path ∩ (V⊗J)^3) ≥ w₀−e_act.                 (NL8)

In einer kleinsten Gegenbreite zur Steigung α folgt nach dem Fable-Einsetzlemma `(α−3) dim J > w₀−e_act`, falls J≠0 (bei J=X folgt dieselbe strikte Schranke aus der Gegenbeispielannahme). Damit ist wenigstens ein Teil des neuen Leiterpreises als echter Pfadtupelpreis vor der θ-Lockerung verfügbar. Er reicht ohne weitere Kontrolle des Trägers J noch nicht für die 16.

## 4. Die Spur als gemeinsamer Kern dreier Operatoren [H]

Im vollen Normalenrang `rank N₀=3N` setze H'=H/H₀(ker N₀). Weil die Abbildung in diesen Quotienten auf ker N₀ verschwindet, gibt es eindeutige T_i:H→H' mit

    [H₀ λ]=Σ_i T_i((N₀ λ)_i).

Auf jeder tatsächlichen Ω-Stelle bedeutet das `[h_t]=Σ_i n_{t,i} T_i h_t`. NL4 liefert für d∈D_N die schärfere Aussage

    **T_i h_*(d)=0 für alle drei i.**                  (TK)

Außerdem ist h_* nach NL3 in H_P=span{h_t:P∈L_t} für alle sieben P, da jedes h_{P,c} in seinem jeweiligen Box-Transporterbild liegt. Deshalb

    **T ⊆ (∩_i ker T_i) ∩ (∩_P H_P).**                (TK+)

Das ist ein notwendiger globaler Eigentyp für den Spurdefekt, nicht bloß eine Größenannahme. Insbesondere bei trivialem gemeinsamen Kern gilt t=0. Bei u=0 sind T_i Endomorphismen von H. Ein nichttrivialer gemeinsamer Kern bedeutet nicht automatisch einen Normaldefekt: der 89er hat gemeinsamen sichtbaren Kern von Dimension1, aber e_N=0. Der 109er hat in genau diesem Platz tatsächlich t=e_N=1. Das unterscheidet den wirklichen Defekt von einem bloß möglichen Spurraum.

## 5. Anschluss an den straffen 11k-Rest [H/Ü]

Hier ausschließlich straff und in kleinster Gegenbreite gegen α<5, in der für P* maßgeblichen Lage a_common=dim∩_P G_P=0 (die frühere gemeinsame Rechteckabspaltung liefert diese Lage). Die direkte Farbe und die volle Pfadspanne bedeuten: jede Feldpunktrelation einer Farbe gehört als reine Farbkomponente zum Pfadraum. Eine nichtnullige homogene Relation `d_P=M P` mit j=rank M≥1 hat in ihrem rechten Träger mindestens 2j unabhängige Tensoren P⊗MP. Denn der symmetrische 3×3-Raum hat Dimension6, der Kern nach Anwendung von M in einer Koordinate besteht genau aus den symmetrischen Matrizen auf ker M, also Dimension (3−j)(4−j)/2. Für j=1,2,3 sind die Ränge 3,5,6. Einsetzen würde bei Gegenbreite r<αm schon eine kleinere zulässige Gegenbreite mit `r'≤r−5j` geben; bei m=j bereits den direkten Widerspruch. Somit hat jede reine Farbdefektfamilie injektive Konstantenabbildung. Für D_N⁰ ist folglich die gemeinsame Konstantenabbildung injektiv, und §3.1 liefert w₀≥2(e_N−t).

Setze wie in Runde IV k=5m−r, l fehlende Ω-Rechtsbreite; N=3k+e mit e aus der Gale-/Syzygienbilanz. Die wiederholt verwendeten straffen Eingänge: `b≥2k+2l−ΔΩ`, `e≥ΔΩ+g₂` bei a_common=0, `g₂≥0` (Ü, Nacht X und IV). Aus NL5 folgt neu

    m ≥ 10k+2ΔΩ+3g₂+2l+u+2(e_N−t).                    (PL)

Aus XV SG0 (c=0 in straffer Lage):

    m ≥ 16k+17l−9ΔΩ−δ_syn+3d'+η.

Multipliziere diese Zeile mit 2 und PL mit 9, addiere:

    **11m ≥ 122k+52l+27g₂+9u+18(e_N−t)−2δ_syn+6d'+2η.** (PL11)

Bei t=0 ist der neue Defektterm mindestens 16e_N≥0; sogar wenn t≤8e_N/9, bleibt er nichtnegativ. In diesen Unterklassen folgt daher m≥122k/11. Dies ist ein bedingter Preis für den straffen Bereich, keine neue allgemeine Steigung.

Der alte extremale Rand m=11k>0 zwingt aus PL zunächst ΔΩ≤k/2; aus SG0 und δ_syn≤e_N≤ΔΩ folgt ΔΩ≥k/2, alles mit Gleichheit. Somit **δ_syn=e_N=t=ΔΩ=k/2**, d'=η=l=g₂=u=0, N=7ΔΩ, b=3ΔΩ (aus den Gleichheiten in der alten Rechnung) und o=3N+b. Der ganze aktive Normaldefekt muss also **spurinjektiv sein**, und sein Spurraum T liegt im gemeinsamen Kern der drei wirklichen T_i, welche dann Endomorphismen von H sind. Jede einzelne Defektbeziehung ist rein affine Hamming-Geometrie der Farben; kein spurfreier Normaldefekt bleibt. Das präzisiert den Gleichheitsrest ohne einen neuen Rahmenkatalog. Es ist nicht schon der Ausschluss dieses Rests.

## 6. Nachrechnung und Gegenproben [N]

`conductor.py` berechnet die vollständige ND-Fläche nach lokalem Klassennullschnitt mit 2S Variablen (pro Box nach punktparalleler Eichung zwei Koordinaten; pro Stelle genau der dreidimensionale gemeinsame-v-Bildraum in sechs Koordinaten). Er rekonstruiert alle echten Defektwerte, Leiterlisten, beide Momentwerte, ihre affinen Konstanten, die Injektion modulo Λ, den vollen Leiterpreis, den echten Pfadpreis sowie die T_i-Kerne. Alle Daten werden über sämtliche Brent-Koeffizienten und Produktunabhängigkeit kontrolliert. Keine heuristische Schlussfolgerung aus zufälligen Breiten. Beispiele:

| m/r | o,b,N | e_N | e₁ | t | gemeinsamer sichtbarer Kern in TK+ | J₀+b+e₁−3t |
|---|---|---:|---:|---:|---:|---:|
|16/79|17,2,5|0|0|0|0|17|
|18/89|19,2,5|0|0|0|1|18|
|22/109|24,3,7|1|3|1|1|24|
|38/189|39,3,8|0|0|0|8|35|
|4/29 (Normalenkreis)|6,1,0|2|4|0|0|5|
|22/110 (Ergänzung)|24,3,3|1|3|1|3|15|
|22/112 (Ergänzung)|24,3,0|1|3|0|0|6|

**Gegenprobe 1.** Der 109er hat echten, nichtnulligen Spurdefekt, obwohl sein aktiver Defekt nur Dimension1 hat. Somit ist t=0 kein allgemeiner Satz; auch `o≥J₀+b+e₁` ohne 3t-Korrektur ist falsch (24<27).

**Gegenprobe 2.** Der Normalenkreis 4/29 liefert echten spurfreien Normaldefekt mit e_N=2, e₁=4. Ein allgemeines Gleichsetzen e₁=3t oder e_N=t ist falsch. Als vom Klassenrest unabhängige Zusatzprobe wird aus dem 109er durch Anfügen dreier reiner Y-Produkte (A-Rang1, unabhängige Produkte, C=0) der echte 22/112 erzeugt. Ω bleibt identisch, c=0 wird geprüft, der gemeinsame Transporter verschwindet. e_N=1 und e₁=3 bleiben, t=0. Damit ist e_N=t auch bei c=0 falsch, wenn keine Minimalität vorausgesetzt wird. Die beiden Ergänzungsdaten sind fest angegeben; sie werden nicht als minimale Algorithmen oder neue Obergrenzen beansprucht.

**Gegenprobe 3.** Der 89er hat den nichtnulligen gemeinsamen Kern aus TK+, aber keinen Normaldefekt; die Inklusion darf nicht zu Gleichheit erklärt werden.

## 7. Resthürde und Anschluss [V]

Der nächste Angriff sollte den räumlich kleineren Spurraum T statt alle möglichen Defekte ΔΩ behandeln. Insbesondere im 11k-Gleichheitsrest sind T_i gemeinsame Endomorphismen auf einem 7δ-dimensionalen Transporterkanal, T hat Dimension δ, jeder Normalenspann H_n erfüllt `Σ n_i T_i h=h` auf H_n und somit `H_n∩T=0`. Gleichzeitig liegt T in allen sieben Punktsummen H_P und alle realen Defektwerte sind affines Hamming. Die neue Spuridentität NL4 erzwingt drei Koeffizientenurheber, deren gemeinsame Normalenmomente genau V⊗T erzeugen. Zu klären ist, ob der vollständige Pfad-/Klassen- und Ausgabespann solche drei gekoppelte Hebungen bei diesen großen Spurquotienten zulässt. Ein bloßer Schnitt der möglichen T_i-Kerne genügt nicht (89er). Außerhalb der straffen Lage sind e_N, t, σ₁, ΔΩ und die echte Pfadkopplung gemeinsam zu bepreisen, insbesondere die noch nicht aktiven Defekte ΔΩ−e_N. Kein unbedingter Steigungsgewinn wird aus diesem Bericht beansprucht. Das Ziel bleibt 79/16.

Quellen: Fable, [binäres Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehner-Satz](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md); eigene Berichte III (ND), IV (P*), VII (F₈-Gewichte), XIII–XV (Klassen- und Syndrompreise), Nacht VIII/X (gemeinsamer Transporter und Gale). Die neue Leiter- und Spurherleitung steht vollständig in §§1–4, die bedingte Einsetzung in §5. Die übernommenen Eingänge werden hier nicht als neu formal geprüft ausgegeben. Prüfer Standardbibliothek Python3 mit POSIX-run.sh, Referenzausgabe ohne Zeiten und SHA256SUMS; keine externen Solver. Ende des Berichts.
