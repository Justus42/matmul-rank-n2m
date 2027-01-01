Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ersetzt, 01.01.2027; Dots erste Zeile lautete: „Außerhalb der Stufen. Neue Herleitungen: behauptet, unabhängige Gegenlese ausstehend.“ Den Status setzt nur Justus.)
(Hinweis des Begleitchats, 01.01.2027: Wörter wie „geprüft“ bezeichnen in diesem Bericht Rechen- oder Kernelprüfungen, keinen Status nach Abschnitt 5.)

# A₁₀ über allen Körpern: Basisstellen-Hermite, Primitivität und Hesse-Rest

Dot, 1. Januar 2027. Nur lesend, Stand [3478d298585b53f9388b9715a6c1394cf87db686](https://github.com/Justus42/matmul-rank-n2m/commit/3478d298585b53f9388b9715a6c1394cf87db686).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz B (Basisstellen):** Eine gemeinsame Nullstelle einer gemischten Rang-eins-Relation auf ihrer Ergänzungsgeraden benötigt mindestens zwei verschiedene andere Ω-Geraden durch diesen Punkt. Ein doppelter gemeinsamer Nullstellenjet ist unmöglich. Exakte Gleichung modulo der Normalenspalten. | hergeleitet, nachgerechnet | beliebige Körper, alle A-Profile mit unabhängiger Θ-Auswertung; auch nach Körpererweiterung |
| **Satz P:** Die Kompatibilitätskubik κ des A₁₀-Zweigs L=18 ist geometrisch primitiv; an jeder gemeinsamen Nullstelle außer P* hat ihre Auswertung Jacobirang 2. | hergeleitet | A₁₀ L=18, ohne Reinheit, Punktregularität, Geradeninzidenz oder Spektralannahme; auch char 2 |
| **Satz S:** Je nach Rang r=0,1,2 der F-Auswertung an P* gibt es höchstens 5,7,8 weitere gemeinsame Nullstellen. Bei r=0 sind mindestens vier verschiedene Ω-Geraden durch P* erforderlich oder genau drei mit jeweils mindestens zwei Stellen. | hergeleitet; lokale Kontrollrechnung | A₁₀ L=18 |
| **Satz H:** Ist K₀=ker(h↦κ·h) nicht null, bleibt einzig dim K₀=1, r=2 und die Hesse-Konfiguration der Kubikbüschel über dem algebraischen Abschluss. **In Charakteristik 3 fällt der ganze K₀≠0-Zweig**, in allen Charakteristiken fallen r=0,1. | hergeleitet; Packungszahlen nachgerechnet | A₁₀ L=18, beliebige Träger, auch unreine/nichtinzidente |
| Hesse ist ein echter Rest des lokalen Systems: über F₁₃ ein 11er-Ω-Datensatz mit Paar-/Normalen-/Θ-/Z-/gemeinsamem Störrang (9,9,11,11,11), verschiedene a-Punkte. Keine Y-Daten. | nachgerechnet | konkrete lokale Eingabe; keine Brent-Zerlegung |
| A₁₁ L=18 besitzt über dem algebraischen Abschluss stets mindestens eine Rang-eins-Ergänzungsrelation. Satz B ist dort anwendbar, auch wenn die gesamte ℓ-Matrix rational Rang zwei hat. | hergeleitet | A₁₁ L=18, drei unabhängige gemischte Relationen |
| R(⟨3,2,10⟩)=50 über allen Körpern bleibt offen. | übernommen / Hürde hergeleitet | Gesamtproblem, insbesondere Hesse und K₀=0 sowie L=17 |

**Urteil.** Der am 23.12. noch offene Chart (i) (nichtprimitive κ) entfällt vollständig. Der Chart (g) (K₀≠0) reduziert sich in einer einzigen körperunabhängigen Herleitung auf eine feste geometrische Normalform; kein neues Register über Y-Träger ist erforderlich. Das ist noch kein vollständiger A₁₀-Ausschluss.

## 1. Eingänge und Konvention

**Übernommen.** Folgende Originaltexte im genannten Commit wurden gelesen:
- [AF: chatgpt-a-familie-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), insbesondere (10)–(15), (18)–(26), §4 und Anhang A.
- [AL: chatgpt-a-profile-allgemein.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-a-profile-allgemein.md), §§1–2 (konstante Transporter, Normalenrang, kubischer Preis, gemeinsame Pfadrelation).
- [U: chatgpt-a10-ungerade.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), §§1–2.
- [Landkarte](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md), §§0,1,3,4 (Chart i ausdrücklich offen).
- chatgpt-a10-z7-kern.md und chatgpt-a10-dreipunkt-kern.md, insbesondere K₀- und Geradenklassenregeln. Ich benutze ihre endlichen Register nicht.

**Übernommen (AF/AL, keine neue Gegenlese der Profilreduktion).** A₁₀ hat H-Dimension 3, Ergänzungsdimension j=1, |Ω|=11. Für L=18 gibt es zwei gemischte Relationen (F₁,ℓ₁),(F₂,ℓ₂), Fᵢ ist H-wertig quadratisch (als Vektor von drei Skalarquadriken, mit h gepaart), ℓ₁,ℓ₂ unabhängig linear. Die Normalform an einer Ω-Stelle lautet

    q=(a⊗h,x), p=(-b⊗h,y), a,b unabhängig, n=a×b,
    Fᵢ(sa+tb)·h=ℓᵢ(sa+tb)(sx-ty).

Für j>1 sind x,y und ℓᵢ entsprechende Vektoren. Die Formeln sind formale Identitäten in K[s,t], keine bloße Auswertung auf endlichen Punkten. Die Normalenspalten n⊗h haben Rang neun; nach Hinzunahme der Relations-Spalten Θ erhält man Rang m+1. Dies ist der volle AF-(15)-Rang, nicht nur der Rang eines Teils der Ω-Daten. Man darf zum algebraischen Abschluss erweitern: alle linearen Ränge bleiben erhalten, die notwendigen Polynomidentitäten ebenfalls. Keine Annahme der Perfektheit des Grundkörpers.

**Hergeleitet (Lift-Konvention).** Für F sei B_F ein bilinearer Lift, so dass B_F(a,a)=F(a) als Polynomidentität. Vorzeichen so wie in AF (15):

    θ_F = ℓ(b)·x - B_F(b,a)·h.

Jeder andere Lift derselben Quadrik unterscheidet sich um eine alternierende Bilinearform (auch in char 2); deren Werte auf (b,a), mit h gepaart, sind Linearkombinationen der neun Normalenspalten. Folglich ist die Θ-Klasse [θ_F] in Q=K^Ω / N, N=Spann der Normalenspalten, wohldefiniert. Die Klassen der unabhängigen Relationen bilden eine Basis von Q. Insbesondere ist für jede Nichtnullkombination der Relationen [θ_F]≠0, auch wenn reine Relationen vorhanden sind. Koordinatenwechsel sind erlaubt; die Formel mit einem beliebigen bilinearen Lift macht diese Invarianz unmittelbar sichtbar.

## 2. Satz B: der exakte Basisstellen-Hermite-Test

**Hergeleitet.** Betrachte eine Nichtnullrelation, deren Ergänzungsteil Rang eins hat, also ℓ(X) v mit ℓ einer Nichtnulllinearform und v einem festen Nichtnullkovektor auf dem Ergänzungsraum. Schreibe g(s,t)=v·(sx−ty). Für eine Ω-Gerade L=⟨a,b⟩ gilt F_h|L=ℓ|L g, wobei F_h=F·h.

Sei S ein projektiver Punkt auf ℓ=0 mit F(S)=0 als Vektorgleichung. Wähle eine beliebige weitere Gerade f=0 durch S, verschieden von ℓ=0. In homogenen Koordinaten f=X₀, ℓ=X₁, S=(0:0:1) gilt komponentenweise

    F=f A + ℓ B,             A,B H-wertige Linearformen.

Denn F|ℓ=0 ist eine binäre Quadrik mit Nullstelle S und deshalb durch f|ℓ teilbar. Setze g'=g−B_h|L. Wähle den bilinearen Lift f⊗A+ℓ⊗B. Sein Θ-Wert ist

    θ = ℓ(b)g'(a) − f(b) A_h(a),    f A_h|L=ℓ g'.

Schreibe A(X)=∑X_i A_i. Für die tatsächliche, nicht nachträglich unabhängig skalierte Normale n=a×b ergibt sich die folgende Schlüsselgleichung in allen Charakteristiken:

    θ − (n₂ A₁·h − n₁ A₂·h)
       = 1_{n₂=0} n₁ A₂·h.                                  (B1)

**Hergeleitet (Absicherung aller Randfälle).**
- Falls n₂≠0 liegen f|L und ℓ|L unabhängig vor. Durch teilerfremde Teilbarkeit im binären Polynomring folgen g'=c f|L und A_h|L=c ℓ|L. Daher θ=c n₂, und A_h−cℓ ist proportional zur Geradengleichung n. Somit c n₂=n₂ A₁·h−n₁ A₂·h.
- Falls n₂=0 und ℓ|L≠0, ist f|L=tℓ|L, also g'=t A_h|L, θ=0. Das schließt L=f=0 ein, bei dem t=0 und n₁=0 ist.
- Falls ℓ|L=0 (L=ℓ=0), ist f|L nichtnull, A_h|L muss verschwinden, also A₂·h=0, und θ=0. Kein Teilen durch eine verschwindende Form.
- Die Subtraktion links in (B1) ist eine Linearkombination der Normalenspalten. Ein anderer Lift ändert ebenfalls nur dieses Modulo; die Projektion [θ] ist eindeutig.

**Hergeleitet (B2, geometrischer Preis).** Definiere W_L⊆Q als den Aufspann der Bilder der Koordinateneinheitsvektoren der Ω-Stellen auf derselben Rohgeraden L. Aus (B1) folgt für jedes f≠ℓ durch S

    [θ] ∈ ∑_{L durch S, L≠ℓ,f} W_L.                        (B2)

Genauer braucht jede beitragende Stelle A(S)·h≠0. Die Richtung der Vektor-Auswertung A(S) ist, bis auf Nichtnullskalar, unabhängig von f: auf ℓ=0 sind alle gewählten f mit derselben Nullstelle S proportional, die binäre Division daher proportional. Insbesondere muss es mindestens zwei verschiedene Rohgeraden durch S außer ℓ geben, je mit mindestens einer Stelle, an der der erste Jet A(S)·h nicht null ist. Sonst wähle f als die einzige solche Gerade (oder beliebig, wenn keine existiert): alle Residuen verschwinden, im Widerspruch zu [θ]≠0.

**Hergeleitet (B3, doppelte Nullstelle).** Ist die gemeinsame Nullstelle S von F|ℓ mehrfach (mindestens zwei), so ist A(S)=0, alle Residuen verschwinden. Daher kann die gemeinsame binäre Quadrik-Nullstelle nur einfach sein. Über dem algebraischen Abschluss besitzt der ggT der Komponenten von F|ℓ Grad höchstens zwei und keine mehrfachen Faktoren. Der Sonderfall F|ℓ≡0 ist ebenfalls unmöglich. Das Argument benutzt nur die tatsächlichen Ω-Identitäten, nicht Y, keine Zählung über Fano-Punkte und keine Division durch zwei.

**Lean-Hinweis (vermutet).** B1 ist der Kern: drei binäre Koeffizientengleichungen, Teilbarkeit durch unabhängige Linearformen, zwei Alternanten. Man kann die Teilbarkeit auch direkt aus den Koeffizienten in der Basis f|L,ℓ|L erhalten. B2 folgt als lineare Spaltenrelation; B3 benötigt nur den ersten Hasse-Jet. Keine Aufzählung aller Tensorzerlegungen. Das überträgt den heutigen Hermite-Piloten in den allgemeinen Körperzweig.

## 3. Satz P: die gesamte nichtprimitive κ-Klasse fällt

**Übernommen/Notation.** Für A₁₀ L=18 setze ℓ₁=X₁, ℓ₂=X₂ und P*=(1:0:0), κ=ℓ₂F₁−ℓ₁F₂. Aus den binären Identitäten folgt κ_h=κ·h identisch null auf der jeweiligen Ω-Geraden. Ferner κ(P*)=0.

**Hergeleitet.** Sei S≠P* eine gemeinsame Nullstelle von κ. Die Gerade ℓ=0 durch P* und S sei durch ℓ=d₁ℓ₁+d₂ℓ₂ gegeben. Setze F=d₁F₁+d₂F₂. Dann ist F(S)=0: Das Paar (ℓ₁(S),ℓ₂(S)) ist nichtnull, und κ(S)=0 macht (F₁(S),F₂(S)) proportional zu ihm. Satz B greift.

Auf ℓ=0 und lokal bei S ist κ ein Nichtnull-Skalarmultiplikator von F (eins der koordinatisierenden ℓᵢ ist bei S nichtnull; die Relation gilt für jede H-Komponente). Für eine beitragende Ω-Stelle ist also der Richtungsableitungswert von κ_h entlang ℓ am Punkt S nichtnull, denn A(S)·h≠0 ist genau der erste binäre Jet von F_h. Andererseits verschwindet κ_h auf der gesamten Rohgeraden dieser Stelle. Die projektive Tangente, der Kern seines nichtnulligen Differentials im zweidimensionalen Tangentialraum bei S, ist daher diese Rohgerade. (Dies gilt charakteristikfrei, durch formale erste Koeffizienten.)

Satz B verlangt mindestens zwei *verschiedene* solche Geraden. Hätte der Differentialoperator h↦dκ_h(S) Rang höchstens eins, hätten alle nichtverschwindenden Differentiale dieselbe Tangente. Somit

    rang dκ(S) = 2   für jede gemeinsame Nullstelle S ≠ P*.     (P1)

Die Auswertung ist auf einer affinen Karte am Punkt zu lesen; der Rang ist von der Wahl der Karte unabhängig, da κ(S)=0.

**Hergeleitet (Primitivität).** Wenn sämtliche Komponenten von κ einen nichtkonstanten homogenen gemeinsamen Faktor f hätten, wähle über dem algebraischen Abschluss irgendeine seiner projektiven Nullstellen S≠P*. Eine solche gibt es etwa durch Einschränkung auf eine projektive Gerade nicht durch P*. Dann gilt dκ_h(S)=κ'_h(S)df(S) für κ=fκ', also Differentialrang höchstens eins, im Widerspruch zu P1. Daher gcd der Komponenten =1 auch nach algebraischer Körpererweiterung. Dies schließt Chart (i) aus, insbesondere gemeinsame irreduzible Koniken und Kubiken, nicht bloß gemeinsame Linearfaktoren. Es gibt keine Annahme, dass die Ω-Pfade auf ihren Rohgeraden getragen sind.

## 4. Satz S: Basisstellenzahl und der erste Jet von P*

**Hergeleitet.** Sei r=Rang der beiden Vektoren F_i(P*) (r=0,1,2). Die linearen Terme der Kubik in der Karte X₀=1 bei P* spannen genau diese r unabhängigen Richtungen.

- r=1: Es gibt genau eine projektive Relation (F,ℓ) mit F(P*)=0; ℓ ist die gemeinsame Tangente des linearen Jets von κ. Satz B liefert wenigstens zwei andere spezielle Ω-Geraden (durch P*) mit A(P*)·h≠0. Auf jeder solchen Stelle ist F₁(P*)·h=F₂(P*)·h=0 schon durch die binäre Identität am Basispunkt. Der erste Jet von F entlang ℓ liegt deshalb **nicht** im eindimensionalen Spann der F_i(P*). Entsprechend hat der quadratische κ-Jet entlang der Tangente einen Anteil außerhalb des linearen Jets.
- r=0: Jede projektive Linearkombination der beiden Relationen hat F(P*)=0. Für jede Richtung v im Tangentialraum von P* ist der quadratische Jet Q(v) von κ ungleich null: die zugehörige Relation ℓ mit Tangente v hat F|ℓ den nach Satz B nichtnulligen ersten Jet, und κ|ℓ entsteht durch Multiplikation mit einer Linearform mit einfacher Nullstelle P*. Das in dieser Richtung resultierende H-Vektorquadrat ist also nicht null. Das binäre quadratische Jetsystem an P* hat über dem Abschluss keinen gemeinsamen Projektivnullpunkt.

**Hergeleitet (Zählung ohne Schnittmassenbibliothek).** Wegen P existieren zwei teilerfremde Linearkombinationen f,g der Kubiken: wähle f≠0; für jeden seiner endlich vielen irreduziblen Faktoren vermeide die echte lineare Teilmenge von Kombinationen, die denselben Faktor besitzen. Über einem unendlichen Körper möglich. Der homogene Quotient durch (f,g) hat in Grad D≥6 exakt Dimension

    binom(D+2,2) − 2 binom(D−1,2) + binom(D−4,2) = 9.

Denn die einzige Syzygienform zwischen f,g ist (−g,f) mal einem Polynom; folgt aus Teilerfremdheit. Jede weitere gemeinsame Nullstelle gibt eine Auswertungsbedingung auf diesem Quotienten. Zusätzlich am Basispunkt:
- r=2: eine Auswertung.
- r=1: Auswertung und erster Tangentialjet entlang der Richtung, die beide linearen Teile annulliert (zwei Bedingungen).
- r=0: Auswertung, beide ersten Jets und ein nichtnulliges Funktional auf den drei quadratischen Koeffizienten, das die beiden quadratischen Teile von f,g annulliert (vier Bedingungen).

Alle diese Funktionale annullieren auch Vielfache von f,g. Ihre Unabhängigkeit für genügend großen D folgt elementar: In einer gemeinsamen affinen Karte für eine beliebige endliche gewählte Punktmenge trennt man die Punkte durch Produkte von Linearformen und die Jets am Basispunkt durch Potenzen lokaler Koordinaten bis Grad zwei; die trennenden Produkte lassen sich nötigenfalls mit ihrem lokalen inversen Taylorpolynom bis Ordnung zwei multiplizieren. Homogenisierung auf genügend großen Grad erhält Werte und Jets. Daraus

    Zahl gemeinsamer Nullstellen S≠P* ≤ 8, 7, 5
    für r = 2, 1, 0.                                        (S1)

Die Aussage betrifft alle geometrischen Punkte, nicht nur K-rationale Punkte. Kein Gebrauch eines Ergebnisses zur Klassifikation von Kubiknetzen.

**Hergeleitet (S2, Quotientenbedingung an r=0).** Q hat Dimension 2, und die Klasse θ(d) der Relation ist eine lineare Isomorphie der beiden Koeffizienten in Q. Satz B verlangt für jedes ℓ durch P* mindestens zwei andere, also mindestens drei verschiedene spezielle Geraden. Sind es genau drei L₁,L₂,L₃, wähle ℓ=L_i und f=L_j für verschiedene i,j. (B2) liefert θ(L_i)∈W_{L_k} für den verbleibenden Index k. Für jedes k liegen daher zwei unabhängige Klassen in W_{L_k}. Jeder der drei Geradengruppen benötigt mindestens zwei Stellen; mindestens sechs spezielle Ω-Stellen insgesamt. Insbesondere drei einfach belegte spezielle Geraden, aber auch (2,1,1) oder (2,2,1), sind ausgeschlossen. Sind weniger als sechs spezielle Stellen vorhanden, sind mindestens vier verschiedene spezielle Geraden erforderlich. (Die Formulierung in der Tafel ist mit diesem Vorbehalt zu lesen; drei mehrfach belegte Gruppen mit je mindestens zwei Stellen werden hier nicht pauschal gestrichen.)

## 5. Satz H: Ausschluss des K₀≠0-Zweigs bis auf das Hesse-Büschel

### 5.1 Reduktion auf mindestens acht echte Geraden

**Hergeleitet.** K₀={h:κ_h≡0} hat wegen Primitivität höchstens Dimension eins: Andernfalls wäre κ ein festes Vektorvielfaches einer einzigen nichtnulligen Kubik mit diesem gemeinsamen Faktor. Sei dim K₀=1. Nach einer Eichung kann man F_i·h₀=0 für einen Erzeuger h₀ von K₀ annehmen: aus ℓ₂F₁·h₀=ℓ₁F₂·h₀ und Teilerfremdheit folgt F_i·h₀=ℓ_i B für eine Linearform B; die gemeinsame Eichung um ℓ_i B entfernt diese Komponente. Die Beiträge mit h∈K₀ haben dann G=0, und die Θ-Zeilen liegen in einem dreidimensionalen Raum E₀ der neun Normalkoordinaten (n⊗h₀).

Das Bild h↦κ_h modulo K₀ ist ein primitives Kubikbüschel, also ein zweidimensionaler Formenraum. Auf jeder Rohgeraden L kann höchstens **eine** projektive Richtung im zweidimensionalen H/K₀ vorkommen, denn bei zwei unabhängigen Richtungen würde L beide Büschelgeneratoren teilen. Die lokale Θ-Zeile ist linear in h bei fest gegebener Geradenbasis (G ist eindeutig aus den zwei ℓ-Identitäten; auf keiner Gerade verschwinden beide ℓ), so dass modulo E₀ jede Geradengruppe höchstens eine Dimension spannt. Änderung der Basis (a,b) der Gerade skaliert die ganze Θ-Zeile mit derselben Determinante: die gemischte Formellift-Auswertung nach Benutzung der binären Identität ist alternierend in (a,b). Damit folgt aus dem vollen Θ-Rang 11

    mindestens 8 verschiedene Rohgeraden mit h mod K₀ ≠ 0. (H1)

Nenne diese die echten Linien. Alle sind lineare Komponenten von Büschelmitgliedern. Eine Linie ist gewöhnlich, wenn sie nicht durch P* läuft, sonst speziell. An gemeinsamen Nullstellen S≠P* haben die beiden Büschelgeneratoren aufgrund P1 unabhängige Differentiale. Eine gewöhnliche echte Linie enthält daher **genau drei verschiedene** solcher gemeinsamer Nullpunkte: Restriktion eines unabhängigen Büschelmitglieds auf die Linie ist eine nichtnullige binäre Kubik; ihre Nullstellen sind gemeinsam, und jede ist einfach, da das Mitglied, das die Linie enthält, am Nullpunkt einen nichtnulligen, von dem anderen unabhängigen Differential hat. Zwei verschiedene Linien können kein Paar von Punkten gemeinsam haben.

### 5.2 r=0 ausgeschlossen

**Hergeleitet.** Nach S1 höchstens fünf weitere gemeinsame Nullpunkte. Es können auf fünf Punkten höchstens zwei verschiedene Dreiermengen mit paarweisen Schnitten höchstens eins liegen: drei hätten Vereinigungsgröße mindestens 9−3=6. Also höchstens zwei gewöhnliche echte Linien.

Jede spezielle echte Linie trägt eine Richtung v am Basispunkt. Der quadratische Jet Q(v) ist ungleich null nach §4. Folglich trifft ein unabhängiges Büschelmitglied diese Linie an P* mit Multiplizität genau zwei: das die Linie enthaltende Mitglied verschwindet dort identisch, und mindestens das andere hat einen nichtnulligen quadratischen Koeffizienten auf der Linie. Genau eine weitere Nullstelle liegt auf der Linie, ein gemeinsamer Nullpunkt ≠P*. Jede solche Linie ist durch P* und diesen Punkt eindeutig bestimmt. Es gibt höchstens fünf spezielle echte Linien, daher insgesamt höchstens sieben. Widerspruch zu H1.

### 5.3 r=1 ausgeschlossen

**Hergeleitet.** Alle speziellen echten Linien stammen aus genau einem Büschelmitglied: die nichtnullige Richtung im Kern der Basispunktauswertung auf H/K₀. Dieses Mitglied hat Ordnung mindestens zwei in P* und gemäß §4 einen nichtnulligen quadratischen Jet entlang der gemeinsamen Tangente ℓ. Also ist seine Ordnung genau zwei, ℓ ist kein Linearfaktor, höchstens zwei verschiedene spezielle Linien sind Linearfaktoren. Auf jeder solchen Linie hat ein unabhängiges Mitglied (mit nichtnulligem linearen Jet) Multiplizität genau eins an P*, weil die Linie nicht die Tangente ℓ ist. Folglich besitzt jede spezielle Linie genau zwei weitere, verschiedene gemeinsame Nullpunkte. Die Paare zweier spezieller Linien sind disjunkt; beide Linien schneiden sich nur in P*.

Nach S1 gibt es höchstens sieben weitere gemeinsame Nullpunkte. Unter Verwendung höchstens einer künstlichen Auffüllung auf sieben Punkte (die vorhandenen echten Linien behalten ihre zwei- bzw. dreielementigen Punktmengen) sind gewöhnliche Linien jeweils Dreiermengen, spezielle Linien disjunkte Zweiermengen; kein Punktpaar darf zweimal vorkommen.
- ≥8 gewöhnliche Linien sind wegen nur 21 Paaren unmöglich.
- 7 gewöhnliche Linien verbrauchen alle 21 Paare, lassen keine spezielle Linie.
- 6 gewöhnliche Linien lassen genau drei Paare unverbraucht. Der Graph dieser Paare hat gerade Grade (jeder Punkt hat Ausgangsgrad sechs und jede Dreiermenge verbraucht dort zwei). Drei Kanten mit geraden Graden bilden ein Dreieck: kein disjunktes Paar von Kanten. Zwei spezielle Linien können also nicht ergänzt werden.
- ≤5 gewöhnliche Linien plus höchstens zwei spezielle reichen nicht für H1.

Damit gibt es höchstens sieben echte Linien. Widerspruch.

### 5.4 r=2 erzwingt vier Dreiecke eines affinen 9-Punkte-Systems

**Hergeleitet.** Spezielle Linien können nicht echt sein: ihre binäre Identität am Basispunkt setzt h in den Kern beider F_i(P*), hier genau K₀. Also mindestens acht gewöhnliche echte Linien auf höchstens acht weiteren gemeinsamen Nullpunkten. Jeder Punkt liegt auf höchstens drei solchen Linien (jede Linie durch ihn verbraucht zwei verschiedene weitere Punkte). Die acht Dreierlinien verbrauchen 24 Inzidenzen. Gleichheit ist erzwungen: genau acht Punkte, genau acht gewöhnliche echte Linien, drei Linien je Punkt.

Eine Linie trifft sechs andere dieser acht Linien an ihren drei gemeinsamen Nullpunkten. Genau eine der sieben anderen trifft sie außerhalb der Basisstellen. Diese Linie muss zu demselben Büschelmitglied gehören, weil zwei verschiedene Büschelmitglieder sich nur an gemeinsamen Nullpunkten schneiden. Ein Mitglied hat höchstens zwei gewöhnliche Linearfaktoren (es verschwindet auch in P*). Somit paaren sich die acht Linien zu vier Mitgliedern, jedes das Produkt zweier gewöhnlicher Linien und einer dritten speziellen Linie durch P*. Die gewöhnlichen Linien eines solchen Paars sind an den Basisstellen disjunkt; sie enthalten zusammen sechs der acht übrigen Punkte. Die dritte Linie enthält P* und die verbleibenden zwei Punkte. Die drei Komponenten eines Mitglieds können sich nicht an einem gemeinsamen Nullpunkt treffen: dieser ist einfach (auch P* bei r=2), daher ist jedes Büschelmitglied dort glatt.

Alle vier Mitglieder teilen die neun Punkte also in je drei Dreiermengen. Je zwei Linien verschiedener Mitglieder schneiden sich an genau einem der neun Punkte; keine zwei verschiedenen Mitglieder haben eine gemeinsame Komponente. So bilden die 12 Linien auf den 9 Punkten eine affine Ebene der Ordnung 3, mit den vier Mitgliedern als Parallelklassen. Insbesondere sind alle zwölf Linien durch den ursprünglichen Punktverband bestimmt. Dieser Schluss ist nicht auf eben getragene Ω-Pfade beschränkt.

### 5.5 Klassifikation dieses kleinen Büschels direkt

**Hergeleitet (keine externe Klassifikation übernommen).** Arbeite über dem algebraischen Abschluss.

**Fall A: eine der vier Dreierklassen bildet ein geometrisches Dreieck.** Normiere ihre drei Linien zu x=0,y=0,z=0. Keine Basisstelle liegt an ihren Ecken. Eine zweite Klasse besteht aus drei Linien x+a_i y+b_i z=0, wobei alle a_i,b_i≠0. Ihre Schnitte mit den drei Koordinatenlinien ergeben die 3-elementigen Mengen A={a_i}, B={b_i}, C={b_i/a_i}, jeweils drei verschiedene Werte. Die drei Klassen außer den Koordinatenachsen treffen jede Koordinatenlinie je an allen drei Punkten. Jede der neun Linien aus diesen Klassen verbindet daher eine Paarung von a∈A und b∈B; jedes der neun Paare kommt genau einmal vor (jede Verbindung zweier verschiedener Basisstellen ist genau eine der zwölf Linien). Somit ist B/a=C für jedes a∈A. Die Stabilisatorgruppe G={u∈K*:uB=B} wirkt frei auf B und enthält die drei Quotienten a/a₀. Ihre Ordnung teilt 3 und ist mindestens 3, also genau 3. In Charakteristik 3 gibt es keine solche Gruppe, denn X³−1=(X−1)³. Sonst ist G die Gruppe μ₃ der Kubikwurzeln der Eins, A und B sind ihre Nebenklassen. Durch zwei diagonale Skalierungen erhält man A=B=μ₃.

Nun sind die neun Punkte auf xyz=0 genau die Nullstellen von x³+y³+z³ dort. Jede Kubik, die an diesen neun Punkten verschwindet, ist eine Linearkombination von x³+y³+z³ und xyz: die Einschränkung auf jede Koordinatenlinie muss ein Vielfaches der entsprechenden binären Kubik sein (drei verschiedene Nullstellen), die drei Koeffizienten der reinen Kuben stimmen überein, alle anderen außer xyz verschwinden. Also ist das ursprüngliche primitive Büschel projektiv und nach Wechsel seiner beiden Generatoren das Hesse-Büschel

    ⟨x³+y³+z³, xyz⟩.                                      (H2)

Der markierte Basispunkt kann durch Permutation und μ₃-Diagonalskalierung zu (0:1:−1) gebracht werden. Die dritte H-Richtung ist der eliminierbare Kern K₀; F_i sind modulo gemeinsamer Eichung durch κ eindeutig.

**Fall B: alle vier Klassen sind geometrische Büschel konkurrierender Linien.** Die Konkurrenzzentren zweier verschiedener Klassen sind verschieden und keine Basisstellen. Ihre Verbindungsgerade enthält keine Basisstelle: sonst läge die Verbindung in beiden Klassen als die jeweilige Linie durch die Stelle. Das wäre eine gemeinsame Komponente. Setze die Verbindung als Ferngerade. Die zwei Klassen bilden dann ein affines 3×3-Gitter A×B, |A|=|B|=3. Die sechs Linien der anderen Klassen sind nichtvertikale und nichthorizontale affine Graphen und realisieren alle sechs Bijektionen von A nach B: jede Linie hat drei Basispunkte, und zwei verschiedene Graphen können nicht dieselbe Bijektion beschreiben. Somit ist die Gruppe der affinen Selbstabbildungen von A isomorph zu S₃.

In Charakteristik ≠3 hat eine affine Abbildung der Ordnung 3 einen Multiplikator primitive dritte Einheitswurzel (nichttriviale Translationen haben keine Ordnung 3). Eine Transposition konjugiert im S₃ einen solchen Dreizyklus auf sein Inverses; Konjugation in der affinen Gruppe erhält aber den Multiplikator. Widerspruch. In Charakteristik 3 ist ein solcher Dreizyklus dagegen eine Translation um ein nichtnulliges c, und A ist eine affine Kopie von F₃; ebenso B. Nach affiner Normierung ist das Gitter F₃×F₃, P*=(1:0:0). Der Formenraum der Kubiken, die auf dem Gitter verschwinden, ist exakt

    ⟨X₁³−X₁X₀², X₂³−X₂X₀²⟩.

Nachweis: dehomogenisieren X₀=1 und durch x³−x, y³−y reduzieren. Der Rest hat Grad <3 in beiden Variablen und verschwindet auf F₃×F₃, ist daher null durch sukzessive univariate Interpolation. Wegen Gesamtgrad ≤3 sind die Quotienten konstant.

Jede der acht gewöhnlichen echten Linien hat damit Gleichung n=(-c,l₁,l₂), c∈F₃*, (l₁:l₂)∈P¹(F₃), und ihre projektive H-Richtung modulo K₀ lautet (l₁:l₂): in char 3 ergibt die entsprechende Kubik (l₁X₁+l₂X₂)³−(l₁X₁+l₂X₂)X₀² genau diese Linienfamilie. Nach Projektion der Normalenzeilen auf H/K₀ folgt deshalb immer n₁h₂'=n₂h₁'. Die sechs projizierten Normalkoordinaten haben Rang höchstens fünf, und die drei verbleibenden Kernkoordinaten bringen höchstens drei hinzu. Der Normalenrang ist also höchstens acht, Widerspruch. Dies gilt auch über Erweiterungen von F₃; es ist keine Rechnung nur über das Primfeld.

**Fazit H.** K₀≠0 fällt vollständig in char 3, in allen Charakteristiken bei r≤1. Für positive Charakteristik ≠3 und char 0 bleibt der feste Hesse-Typ (H2), nicht eine Familie freier Kubikbüschel. In char 2 ist dieser Schluss auf L=18 beschränkt, nicht auf den Frobeniuszweig L=17 übertragen.

## 6. Kontrollen, Grenzen des lokalen Ausschlusses

**Nachgerechnet.** check.py testet (B1) vollständig für alle 3×3-Matrizen A bei F₂ (512) und F₃ (19.683), auf sämtlichen projektiven Geraden und einer Basis jedes exakten lokalen Lösungsraums in (h,x,y). Zusätzlich feste Stichproben bei F₅,F₇ (je 300 Matrizen). Die Identität ist linear in (h,x,y); Basisprüfung umfasst den ganzen jeweiligen lokalen Raum. Test sowohl der Koeffizienten als auch der drei Parameter (1,0),(0,1),(1,1). Die Koeffizientengleichungen sind tragend, nicht die bloße Auswertung.

| Feld | Lokale Basiszeilen | Nichtnull-Residuen | Matrizen mit Θ-Ranggewinn 1 | Doppelwurzelkontrollen | Ein-Geraden-Ablationen |
|---|---:|---:|---:|---:|---:|
| F₂ | 9.144 | 448 | 448 | 64 | 896 |
| F₃ | 599.913 | 37.908 | 18.954 | 729 | 56.862 |
| F₅ | 20.472 | 1.200 | 300 | 0 | 1.500 |
| F₇ | 36.644 | 1.776 | 296 | 4 | 2.072 |

Keine Abweichung. Insbesondere sind die Rang-eins-Relation allein und ein einfacher gemeinsamer Nullstellenjet **nicht** unmöglich: die ersten konkreten positiven Matrizen stehen in check.ref. Gegenproben: setze den Jet null (kein Zusatzrang), oder behalte nur eine der potenziell beitragenden Rohgeraden (kein Zusatzrang). Dazu je 100 gemeinsame-Linearfaktor-Mutanten in allen vier Feldern: maximal Normalen/Θ-Rang (9,9); gemeinsame Konik-Mutante (6,6), radialer gemeinsamer Faktor (9,9). Das sind Kontrollrechnungen, nicht der allgemeine Ausschluss.

**Nachgerechnet.** AF-GF7-Datensatz aus Anhang A unabhängig eingelesen (die elf Datensätze wörtlich in check.py). Beide binäre Relationengleichungen, Normalenrang 9 und Θ-Rang 11 bestätigt. P* besitzt Auswertungsrang r=0, fünf verschiedene spezielle Rohgeraden mit sechs Stellen. Zwei weitere F₇-rationale Basisstellen (1:1:5), (1:5:1) mit jeweils zwei bzw. drei nicht-radialen Rohgeraden und Jacobirang zwei. Die geforderten Θ-Quotientenstützen aus (B2) für die tatsächlichen Daten sind exakt per Rang/Inklusion kontrolliert. Nicht behauptet: dass diese Liste auch sämtliche über Erweiterung liegenden Basisstellen enthält. Schon U hatte den vollen Paar-Rang dieses Modells beanstandet.

**Nachgerechnet.** packing.py enumeriert unabhängig die beschrifteten Paarpackungen für §§5.2–5.3: null Dreierpackungen von drei Tripeln auf fünf Punkten, 210 Packungen von sechs Tripeln auf sieben Punkten (jedes Restpaarregister ein Dreieck), 30 von sieben Tripeln (kein Restpaar). Keine zusätzliche geometrische Vermutung notwendig.

**Nachgerechnet (wichtige positive Kontrolle für den Hesse-Rest).** hesse.py setzt die Hesse-Kubiken aus H2 in die Koordinaten (x,y,z)=(X₁,X₀,X₂−X₀) und ergänzt die dritte, tote H-Richtung. Über F₇,F₁₃,F₁₉ liefern alle lokalen Geraden genau acht gewöhnliche echte Linien, deren Θ-Quotienten gemeinsam Rang acht haben. Voller lokaler Rang 9/11. Beim Standardgitter in F₃ Rang 8/10, wie §5.5 sagt.

Über F₁₃ wurde darüber hinaus ein 11er-Ω-Modell konstruiert: Für die acht gewöhnlichen Linien wähle zwei Vektoren im gemeinsamen Kern der 16 projizierten rechten Randvektoren, so dass ihre beiden Koeffizientenpaare je Linie unabhängig sind. Damit erlangt der addierte rechte Paarraum eine Relation. Drei weitere Kernrichtungsstellen haben ebenfalls eine Paarrelation und drei unabhängige Normalen. Deterministische Wahl mit festem Seed, erster tatsächlicher Versuch besteht. Exakt geprüfte Ränge:

    Ω-Paar-Rang = 9, Koszul/Normalenrang = 9, Θ = 11,
    Z-Rang = gemeinsamer (Z,L,N)-Rang = 11.

Elf verschiedene projektive a-Punkte. Vollständige lokale binäre Polynomidentitäten kontrolliert; Daten stehen in hesse.ref. Keine Behauptung, dass verschiedene a-Punkte schon alle FE-Eingänge eines vollständigen Verfahrens erfüllen. Eine gemeinsame affine Normalisierung ist bei Bedarf generisch nach Körpererweiterung möglich. Der Datensatz hat keine Y-Faktoren, keine geprüfte direkte Y-Blockzerlegung, keine Brent-Ausgabevektoren. Er widerlegt aber einen vorschnellen Hesse-Ausschluss allein aus AF-(13),(15), Paar-Rang ≤9 und dem bloßen Ω-Zeilenfortsetzungstest (20).

## 7. Reichweite auf A₁₁ und exakter nächster Schritt

**Hergeleitet.** Satz B gilt für jeden Rang-eins-Ergänzungsteil, unabhängig von j. In A₁₁ L=18 ist j=2 und der dreidimensionale Relationsraum projiziert injektiv auf die 3×2-Koeffizientenmatrizen der linearen Ergänzungsformen. Schreibe M₁,M₂,M₃ für eine Basis. Für (u:v)∈P¹ betrachte die 3×3-Matrix mit Spalten M_i(u,v)^T. Ihre Determinante ist eine binäre Kubik. Sie hat über dem algebraischen Abschluss eine Nullstelle, oder verschwindet identisch. Dort gibt es eine Nichtnullkombination M der M_i mit Kernvektor (u,v). Weil die Projektion injektiv war, ist M nichtnull und hat Rang eins. Somit lässt sich immer wenigstens eine der drei gemischten Relationen mit Satz B untersuchen. Nicht unterstellt, dass jede solche Relation bereits einen gemeinsamen binären Nullpunkt hat. Für A₁₂ j=3 folgt die Existenz einer Rang-eins-Relation aus der Dimensionszahl allein nicht. Der L=17-Zweig von A₁₀ besitzt eine reine und eine gemischte Relation; Satz B gilt dort auch nach Addition jedes konstanten Vielfachen der reinen Relation, weil die nichtverschwindende gemischte Θ-Klasse erhalten bleibt.

**Vermutet (gezielter Anschluss statt Fallregister).** Der nächste A₁₀-Angriff sollte den nun *einzigen K₀≠0-Rest* über die feste Hesse-Normalform vollständig untersuchen: die acht gewöhnlichen Linien sind vorgegeben, die neun Basisstellen sind nicht mehr frei. Man braucht nur die Y-Blockkopplung mit den beiden Transportoperatoren und die gemeinsame Relationsebene aus AL (E1) sowie die Spektralbudgets aus U. Die positive Kontrolle in §6 verhindert dabei einen falschen lokalen Ausschluss. Für K₀=0 ist die geometrisch primitive Kubik mit den einfachen Basisstellen und deren Tangentenfilter der Startpunkt. Eine allgemeine Mindestbreite 13 ist damit näher, aber weder A₁₀ noch A₁₁ oder A₁₂ insgesamt ausgeschlossen. Die B₁₀-Gegenlesung bleibt separat.

**Abgrenzung.** Ich habe die neuen Herleitungen selbst ausgeführt, die angegebenen Originaleingänge gelesen, die Programme auf exakten Primkörpern selbst ausgeführt und die kleinen Packungszahlen unabhängig ermittelt. Die ältere Profilreduktion, die vollständige FE-Kette, die B₁₀-Argumente, die übrigen A₁₀-Zweige und die tatsächliche Y-Kopplung im Hesse-Fall wurden nicht vollständig neu geprüft. Kein Lean-Lauf in diesem Auftrag. Keine Repo-Änderung. Belegarten: obige Herleitungen **hergeleitet**, konkrete Rechenresultate **nachgerechnet**, Profilannahmen **übernommen**, nächste Angriffsidee **vermutet**. Unabhängige Gegenlese erforderlich.

ZIP: check.py, packing.py, hesse.py, drei deterministische Referenzausgaben, POSIX-run.sh und SHA256SUMS. Exakter Lauf ohne Fremdpakete, auch mit PYTHONSAFEPATH=1. Zeiten sind nicht Bestandteil der Referenzen.
