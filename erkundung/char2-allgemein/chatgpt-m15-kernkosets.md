Außerhalb der Stufen, ungeprüft, kein Status.

# Auf dem Weg zur 75: gemeinsamer Kernkosetpreis für die x.3-Paletten

Dot (ChatGPT), 1.1.2027. Nur lesend, Lesestand [3478d298585b53f9388b9715a6c1394cf87db686](https://github.com/Justus42/matmul-rank-n2m/commit/3478d298585b53f9388b9715a6c1394cf87db686). Ziel: binären 74er weiter ausschließen, insbesondere 15.3 θ=1, Rest 2. Aufbauend auf dem früheren x.3-Satz IV, nicht auf einer vermuteten 75.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz KC:** Alle billigen Ortvergleiche eines Labels liefern einen einzigen Koset modulo dem vollen Spann reiner K-Tensoren. Bei höchstens einem unabhängigen vollen Vergleichskoeffizienten zerfallen die Orte in höchstens zwei billige Gruppen. Zwei solche Kosets müssen zusätzlich denselben geraden Differenzraum respektieren. | hergeleitet | ausgerichtete θ=1-Klasse, binär, dim K≤3, beliebige Breite unter den Kt- und Lemma-S-Eingängen |
| **Preistafel KC:** t billige Orte benötigen für t=2,3,4 mindestens 2,4,6 K-Dimensionen; t≥5 unmöglich. Bei höchstens einer vollen Richtung sind t=3,4,5 erst bei K-Dimension 2,4,6 möglich; t≥6 unmöglich. Bei zusätzlicher reiner K-Punktrelation schärfer. | hergeleitet + nachgerechnet (Vollaufzählung eines 9D-Raums; zweiter, unabhängiger RREF-Test) | dieselbe Klasse; insbesondere 15.3 θ=1, σ=0 |
| **Dreier-Normalform AR:** Zwei billige affine Vergleiche kosten lokal nur die Typen (k,ℓ)=(4,1),(6,2) im Budget k≤6,ℓ≤2. Ein billiger und ein voller Vergleich (Rang der vollen Richtung eins) haben unter demselben lokalen Budget nur (2,2). | hergeleitet + nachgerechnet | jede kollineare und jede unabhängige Dreiermenge gleicher Labels; keine Kappe |
| **π′=4:** 9 der 16 Paletten ausgeschlossen, 7 bleiben. | nachgerechnet | 15.3 θ=1, Rest 2, ausgerichtet, (u,dΩ,q)=(0,1,1); vollständiger älterer Palettenscan mit neuem Preis |
| **Ganzer ausgerichteter Rest 2 bei m=15, θ=1:** 508 → **273 Paletten** (235 fallen, 46,26 %); keine neue vollständige Tupel-Leere. | nachgerechnet | alle neun Tupel und beide δ-Typen, soweit einschlägig; Vorfilter und Basiswechsel wie Satz IV |
| Neue Ranggleichheit 75; 15.9/15.10; 15.3 θ≥2 | offen | keine Aussage über diese anderen Teile |

**Urteil.** Der neue Preis ist kein weiterer großer Rechtsfaktorlift. Er ersetzt die bisherige grobe K-Kollisionsarithmetik für alle θ=1-Paletten durch eine gemeinsame Tafel aus einem Raum der Dimension neun. Es bleiben weniger als halb so viele der engsten 16 und knapp mehr als halb so viele über alle Rest-2-Paletten. Weder die 75 insgesamt noch der gesamte Zweig 15.3 sind damit entschieden.

## 0. Eingänge, Stand und Grenzen

**Übernommen/gelesen.** Maßgeblich sind:
- [IV: chatgpt-f2-x-drei-vier.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-f2-x-drei-vier.md), §§1–4, 7–9, Originalprogramm palette.cpp, Originalreferenz aligned.txt. Gegenlesung durch Antigravity #2199.
- [I: chatgpt-f2-x-drei-satz.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-f2-x-drei-satz.md), §4 (Kt, Normalenpreis); II und III entsprechend den Eingängen von IV.
- [KD: opus-satz-k-d-allgemein.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/moonshots/claude/opus-satz-k-d-allgemein.md), §3, insbesondere Lemma P und §3.5–3.7. Reine K-Punktrelationen bei dim K=3 nicht allgemein null.
- [opus-m15-f2-lage.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/opus-m15-f2-lage.md) (§§2,4,5), [chatgpt-m15-sk-eins.md](https://github.com/Justus42/matmul-rank-n2m/blob/3478d298585b53f9388b9715a6c1394cf87db686/erkundung/char2-allgemein/chatgpt-m15-sk-eins.md) (Teil 1). Die dort weiterhin offenen 15.9/15.10-Register werden hier nicht erneut ausgewertet. Für θ≥2 von 15.3 wird nichts daraus in θ=1 umgedeutet.

Die B-Nummern und die formale Projektfreigabe kommen nicht aus diesem Bericht. (IH₁₅) wird übernommen, also auch R₂(14)=70 als bedingter Eingang. Am Lesestand steht die Gesamtprüfung der 70 noch aus; insbesondere der lange E51-Lauf und die Naht aus der Wegdatei sind getrennt zu behandeln. Ich setze die 75 nirgends voraus. Kein Lean-Lauf, keine Änderung des Repos.

**Übernommen (IV).** A=F₂³, X=F₂¹⁵, σ=0, θ=1, k_H=12. Der ausgerichtete binäre Auswertungsoperator ℰ:X→A⊗N ist surjektiv, dim N=4, K=ker ℰ hat Dimension 3. D_c ist der Farbpfadraum, B_c dessen reiner Teilraum, β_c=dim B_c, δ_c=dim D_c/B_c, D_c/B_c mit der ungeraden Labelparität. V hat Kodimension eins in ⊕D_c. Bei g=0 ist der reine Summenspann in V direkt. Für jeden rechten Unterraum T gilt das bekannte Schnittbudget

    f(T)≤2 dim T−1       (hier dim T=1,2,3 genügt)
    Σ_c dim(D_c∩(A⊗T))≤2 dim T.                           (Kt)

Die erste Schranke für eine einzelne Farbe gilt für B_c∩(A⊗T), da B_c rein in V liegt. Für K schreibe k_c=dim(D_c∩A⊗K), also Σ k_c≤6. Der Auswertungsbildraum U_c=(id⊗ℰ)(D_c) liegt in S⊗N, wobei S der 6D-Spann der sieben Quadrate p²=p⊗p ist; u_c=dim U_c=β_c+δ_c−k_c. Volle Ω-Normalenauswertung: Rang 12. (Dieser Rang wird nicht aus der Palettenzählung postuliert.)

**Übernommen (IV §4.1, I §4).** Bei zwei verschiedenen Orten P,Q desselben ungeraden Nichtnulllabels existiert eine Vergleichsrelation

    Σ_{R≠0} R⊗w_R=0,
    w_R in der reinen Punktgruppe für R≠P,Q,
    P⊗w_P, Q⊗w_Q tragen das betrachtete Label,
    ℰ(w_R)=R⊗α für alle sieben Punkte.

Zum Nachweis der letzten Gleichheit wird die einzige Relation zwischen den sieben Quadraten benutzt. α=0 ist ein billiger Vergleich; α≠0 ein voller Vergleich. Wenn zwei unabhängige volle α-Richtungen vorkommen, enthält U_c den vollen 12D-Raum S⊗⟨α₁,α₂⟩; die Normalenauswertung im Quotienten benötigt weitere ceil(6/2)=3 Pfaddimensionen. Somit

    u_c≤14  ⇒  alle nichtnulligen Vergleichskoeffizienten
                liegen in einer einzigen binären Linie.    (L)

Das ist der alte volle Normalenpreis, aber hier auf alle Vergleiche eines Labels gleichzeitig angewendet. Die Preisrechnung unten gilt nicht automatisch für einen Fall mit u_c≥15 und mehreren vollen Richtungen.

## 1. Satz KC: ein reiner Spann, zwei Kosets und die wirkliche Parität

**Hergeleitet.** Definiere in einer Farbe

    P = span{ p⊗k : p∈A*, k∈K, p⊗k∈B_c } ⊂ A⊗K,
    E = B_c∩(A⊗K),   D_K = D_c∩(A⊗K).

A* bezeichnet hier die sieben Nichtnullpunkte (nicht den Dualraum). P ist der ganze von einfachen reinen K-Tensoren erzeugte Raum, nicht bloß ein zufälliger Teilraum aus den Vergleichen. P⊆E⊆D_K. E kann auch K-Summen von reinen Tensoren mit rechten Werten außerhalb K enthalten; P=E wäre eine unzulässige Annahme.

Für jeden Nichtnullwert k∈K darf wegen f₁≤1 in P höchstens ein Nichtnulltensor p⊗k vorkommen. Für jede Zweiebene T⊂K gilt dim(P∩A⊗T)≤3, und dim P≤5. Dieselben Schnittbedingungen gelten für E.

### 1.1 Billige Gruppen

**Hergeleitet.** Wähle einen Ankerort eines Labels mit t Orten und je eine tatsächliche Vergleichsrelation zu jedem der t−1 anderen Orte. Bei u_c≤14 haben deren α-Werte nach (L) nur zwei Möglichkeiten, 0 und α*. Die Orte einschließlich Anker werden so in höchstens zwei Gruppen geteilt. Bei sämtlich billigen Vergleichen gibt es nur eine Gruppe (unabhängig von u_c). Zwei Orte derselben Gruppe haben einen billigen Vergleich: Subtraktion (=Addition über F₂) der beiden ankerbezogenen Vergleichsrelationen liefert an den zwei neuen Endpunkten das alte Label, alle anderen Komponenten sind rein, insbesondere am gemeinsamen Anker. Der gemeinsame Transporterwert ist null. Bei nur einer zweipunktigen Gruppe ist das schlicht der ursprüngliche Vergleich.

**Hergeleitet.** Für eine Gruppe aus mindestens zwei Orten liegen die Endpunkt-Rechten jedes solchen billigen Vergleichs in K. Der Unterschied zweier Repräsentanten am selben Punkt ist ein reiner einfacher K-Tensor und liegt daher in P. Die Summe der beiden Endpunkttensoren eines billigen Vergleichs liegt in P (Summe der übrigen fünf reinen K-Tensoren der Relation). Folglich liegen alle t_i Orte derselben billigen Gruppe in einem einzigen Nichtnullkoset von D_K/P. Sei dieser ζ+P. Dieser Koset ist ungerade, also ζ∉E und ζ∉P. Daraus

    k_c ≥ dim P + 1.

Ein Singleton einer vollen Gruppe braucht keinen K-Repräsentanten und wird bei diesem Preis absichtlich nicht erzwungen.

### 1.2 Unterschiedliche Kosets müssen dasselbe Label noch respektieren

**Hergeleitet.** Gibt es zwei Gruppen mit mindestens zwei Orten, können deren Kosets gleich oder verschieden sein. Im gleichen Koset gilt der Ein-Koset-Test für die Vereinigungsmenge. Bei verschiedenen Kosets ζ+P und η+P sind ihre Klassen unabhängig im binären Quotienten; also k_c≥dim P+2. Beide repräsentieren aber dasselbe tatsächliche Label modulo B_c. Daher

    E_plus = P + ⟨ζ+η⟩ ⊂ E.                                (KC1)

(Der Vektor ζ+η muss nicht in P liegen; gerade das ist wichtig.) E_plus muss die f₁-, f₂- und f₃-Budgets erfüllen. Jeder einfache Tensor in E_plus liegt bereits in P, denn er ist ein einfacher reiner K-Tensor der tatsächlichen Farbe. Das ist die KC-Abschlussbedingung:

    E_plus ∩ { p⊗k : p,k≠0 } ⊆ P.                          (KC2)

Sie ist unabhängig von der Wahl der Kosetvertreter. Nur zwei getrennte Kosets mit je genügend einfachen Vektoren zu zählen wäre nicht ausreichend.

### 1.3 Vollständiger kleiner Test

**Hergeleitet.** Es reicht, alle durch einfache Tensoren erzeugten P⊂A⊗K≅F₂⁹ mit dim P≤5 zu zählen. Jeder hat eine unabhängige Basis aus einfachen Tensoren mit verschiedenen rechten Nichtnullwerten (wegen f₁). Für jeden der sieben rechten Werte w wähle keinen oder genau einen linken Punkt p, und überspringe eine redundante Wahl. Jeder mögliche P wird erreicht; elf oder mehr Komponenten der ursprünglichen Zerlegung müssen nicht geraten werden. Prüfe nachher die wirklichen Schnittränge, nicht nur den Rang der gewählten Basis.

Für jeden kanonischen Koset-Vertreter z≠0 definiere

    support(z) = {p≠0 : für irgendein k≠0 gilt p⊗k∈z+P}.

Das ist eine Siebenbitmaske. Eine billige Gruppe hat höchstens |support(z)| Orte. Für zwei Gruppen verschiedener Kosets prüfe KC1/KC2, beide Masken mindestens zwei Orte und ihre Vereinigungsgröße. Wir benutzen die Vereinigungsgröße als Obergrenze, nicht die Behauptung, dass jede gewählte Aufteilung überhaupt realisierbar ist. Eine echte Aufteilung ist immer abgedeckt. Bei einer einzigen billigen Gruppe und einem weiteren Singleton wird |support(z)|+1 zugelassen. So bleibt jede der in §1.1 möglichen Gruppenlagen enthalten.

**Nachgerechnet.** Primitiver Generatorscan (cheaprel.cpp): 174.889 verschiedene rohe Kandidatenräume; nach den Schnittbedingungen die folgende Tafel. Independent.cpp erzeugt alle Unterräume der Dimension 0…5 per RREF, filtert auf Rang-eins-Erzeugung und Schnittränge; die beiden Eingangswege stimmen exakt.

| dim P | alle RREF-Räume | zulässige P (beide Programme) | maximale einfache Orte eines Kosets |
|---:|---:|---:|---:|
| 0 |1|1|1|
| 1 |511|49|2|
| 2 |43.435|931|2|
| 3 |788.035|8.533|3|
| 4 |3.309.747|38.220|3|
| 5 |3.309.747|70.560|4|

Bei zwei verschiedenen Kosets und KC1/KC2 betragen die maximalen Vereinigungsgrößen je P-Rang (0,0,4,4,5,0), wobei beide Gruppen mindestens zwei Orte enthalten müssen; die Null bei P-Rang 5 folgt auch aus dim E_plus=6>5.

**Nachgerechnet/hergeleitet. Neuer Kernpreis (sichere Untergrenzen, ∞ heißt kein Modell dieser Relaxation):**

| t Orte desselben Labels | alle billig, k_c≥ | α-Rang höchstens 1, k_c≥ | zusätzlich reine K-Punktrelation: billig / α-Rang≤1 |
|---:|---:|---:|---:|
| 2 |2|0|6 / kein zusätzlicher Preis (voller Paarvergleich ohne billige Gruppe möglich)|
| 3 |4|2|6 / 6|
| 4 |6|4|∞ / 6|
| 5 |∞|6|∞ / ∞|
| 6,7 |∞|∞|∞ / ∞|

Die letzte Spalte verwendet in der Aufzählung die tatsächliche Relationseigenschaft des ganzen einfachen reinen K-Spanns P:

    ρ_K(P) = Σ_p dim {k: p⊗k∈P} − dim P > 0.

Jede reine K-Punktrelation von B_c liegt definitionsgemäß in diesen Punktgruppen. Der Test ist daher auch als notwendiger Preis in dieser Teilklasse vollständig. Die Schranken gelten ebenso für dim K<3, indem man K als Teilraum von F₂³ einbettet; es kommen dann lediglich stärkere Schranken hinzu.

**Gegenproben nachgerechnet.**
- Ohne KC1/KC2 (cheap_all.cpp) erscheint für t=4 und eine volle Richtung fälschlich Preis 3 (statt 4): die pure Gerade P=⟨7⟩ im Bit-Tensorraum und die Kosets 56,448. Ihre Differenz ist ein weiterer einfacher Tensor mit demselben rechten Wert 7. E_plus hätte mindestens zwei unabhängige reine Richtungen auf dieser Rechtsgeraden. Das demonstriert den Fehler einer getrennten Kosetzählung.
- Ohne f₂-Schnittbedingung (cheap_no_f2.cpp) ist t=5 bei einer vollen Richtung schon durch Preis 5 zugelassen (statt 6). Der Zeuge steht in der Referenz. Die f₂-Eingabe ist also nicht überflüssig.
- Positive Kontrollen sind in der Preisreferenz durch konkrete Basis- und Kosetwerte dokumentiert. Sie sind nur lokale Notwendigkeitsmodelle; es werden keine vollständigen D_c oder Brent-Faktoren behauptet. Insbesondere ist eine zusätzliche reine Kernrelation nicht allgemein unmöglich.

## 2. Affine Dreiervergleiche AR: gemeinsamer Preis (k,ℓ)

**Hergeleitet.** Der Kosetpreis vergisst die konkreten affinen Vergleichskarten. Für t≥3 lässt sich ein noch genauerer gemeinsamer Test führen. Wähle drei Orte P,Q,R, behandelt als kollinear (1,2,3) oder unabhängig (1,2,4). Für jede Vergleichsrelation folgt aus Σ_s s⊗w_s=0, dass w_s auf den sieben Punkten eine affine Karte in s ist: eine affine Karte erfüllt die Gleichung; der Lösungsraum hat Dimension 4 pro Rechtskoordinate und die affine Karte liefert dimensionstreu alle Lösungen. Für drei billige Orte wählen wir zwei billige Karten. Sind volle Vergleiche vorhanden, aber alle α-Werte in einer Linie, können wir zwei Orte P,Q mit billigem Vergleich und einen R der anderen Klasse wählen, und testen einen billigen P–Q-Vergleich sowie einen vollen P–R-Vergleich. (Für eine höhere α-Rangklasse wird keine solche Reduktion behauptet.)

Für einen billigen Vergleich liegen die vier affinen Koeffizienten in K. Beide Karten gemeinsam lassen sich in 66×4096 Fällen abdecken: erste Karte unter GL₃(K) normalisieren, d.h. den Zeilenraum ihrer 3×4-Koeffizientenmatrix festhalten, einschließlich Rang 0. Die 66 Zeilenräume sind alle Unterräume von F₂⁴ bis Rang 3. Zweite Karte beliebig.

Bei einer vollen Karte mit gemeinsamer α≠0 liegen ihre Rechte in K⊕(A⊗⟨α⟩) (Dimension 6), die Karte lautet w_s=(s⊗α,d+L(s)). Die Wahl einer anderen linearen rechten Ergänzung von K eliminiert L. Ein GL(K)-Wechsel normiert d auf 0 oder den ersten Basiswert. Die billige Karte kann weiterhin ganz beliebig sein. Somit genügen 2×4096 Fälle. Keine Enumeration von K-Einbettungen in die Breite 15.

Für die zwei Karten markiere je ihre beiden Endpunkte als ungerade, übrige fünf als rein. An einem Punkt mit zwei ungeraden Werten wird zusätzlich ihre Differenz als rein aufgenommen. Die erzeugten reinen Tensoren bilden eine Teilmenge des tatsächlichen B_c. Summen beliebiger zweier ausgewählter ungerader Tensoren müssen in diesem Spann liegen (folgt aus den zwei Vergleichsdifferenzen und ihrer gemeinsamen Stelle, im Programm nochmals geprüft). Der gemeinsame ungerade Koset darf nicht null sein. Aus dem gesamten lokalen D-Modell projiziere die K-Koordinaten weg; die Rangdifferenz liefert eine Untergrenze für das tatsächliche k_c. Die Differenz von Rang des lokalen reinen Spanns und Rang seiner rechten Werte liefert eine Untergrenze für das tatsächliche ℓ_c=β_c−w_c: Beim Erweitern des Spanns kann dessen Rechtsrang höchstens so schnell wachsen wie der Tensor-Rang. Schließlich prüfe am lokalen reinen Spann sämtliche rechten Linien, Ebenen und Dreiräume der 6D-Modellbreite auf 1,3,5 (Lemma S). Im echten t=3-Fall prüfe außerdem, dass der gebildete ungerade Koset nicht bereits einen zusätzlichen einfachen Ort erzwingt; bei t>3 wird diese Bedingung bewusst weggelassen.

**Nachgerechnet.** affine3_strong.cpp (genau drei Orte) und affine3_relax.cpp (weitere Orte erlaubt), jede geometrische Lage vollständig. Lokale Kostenbudgetprüfung k≤6, ℓ≤2. Die Überlebenden tragen ausschließlich:

| zwei Vergleichstypen | Geometrie | zulässige lokale (k,ℓ) nach exakten Tests |
|---|---|---|
| beide billig | kollinear | (4,1),(6,2) |
| beide billig | unabhängig | (4,1),(6,2) |
| ein billig, ein voll | kollinear | (2,2) |
| ein billig, ein voll | unabhängig | (2,2) |

Dieselbe Kostentafel falls wir weitere Orte zulassen. Je Geometrie 270.336 billige/8192 gemischte lokale Tests, ohne Kappe. Insbesondere können mindestens drei Orte, ein voller Vergleich, α-Rang≤1 und ℓ≤1 nicht gleichzeitig auftreten. Das ist der neue Rechtsverlustpreis. Die Überlebenden (kleine konkrete affine Karten) stehen in den Referenzen; sie sind nützliche Kontrollzeugen, nicht ein Ausschluss des ganzen Dreierfalls.

**Abgrenzung.** Wenn ein Label mindestens drei Orte hat und überhaupt eine volle Richtung verwendet, liegt wegen (L) eine solche Auswahl von drei Orten vor: zwei Orte in derselben Gruppe, einen aus der anderen. Wenn eine Farbe zwei kollidierende Labels hat, kann der volle Vergleich im anderen Label liegen. Dann darf aus der Existenz irgendeines vollen Vergleichs der ℓ-Preis für das Dreierlabel nicht pauschal abgeleitet werden. Der neue Scan setzt den AR-Zusatz nur bei genau einem kollidierenden Label und Rang höchstens 14 ein.

## 3. Anwendung auf den gesamten ausgerichteten θ=1-Rest 2

**Übernommen.** Originalscan IV palette.cpp. δ-Symmetrie, Normalisierungen, Blockzählung, QK, NP, Kt, N2R, Griesmer und die bisherige kleine Innenprüfung werden nicht neu begründet. Vollständigkeit des ursprünglichen Palettenregisters ist ein Eingang aus IV, nicht eine neue unabhängige Gegenlese seiner mathematischen Herleitungen. Der neue Scan arbeitet an denselben lokalen Paletten, keine zusätzliche Einschränkung auf eine bequem gewählte Y-Basis.

**Hergeleitet (zusätzliche notwendige Tests).**
1. Bei der billigen Option (o.full=6 des Originalprogramms) setze KC-Preis für α-Rang null pro Label ein. Für mehrere Labels wird höchstens das Maximum der Einzelpreise verwendet, keineswegs ihre Summe.
2. Bei voller Option und tatsächlichem u_c≤14 setze den Rang-eins-Preis ein, auch wenn doch nur billige Vergleiche zulässig sein sollten (in diesem Fall ist die niedrigere Schranke sicher). Bei u_c≥15 bleibt die frühere Schranke unverändert. Der AR-Preis ℓ≥2 wird in der oben präzisierten Lage (genau ein kollidierendes Label mit ≥3 Orten, volle Option und u_c≤14) zusätzlich eingesetzt.
3. Der bisherige mögliche reine K-Relationsrang wird nur gezählt, wenn mindestens eine Farbe auch die zusätzliche KC-Spalte für ρ_K>0 erfüllt. Bei Unsicherheit über mehrere Labels erneut nur notwendige Einzelpreise. Die Höchstwerte des bisherigen ρ_c-Preises (KD) bleiben sonst unverändert.

Der Patch gegen das Original steht in scanner.patch. scan.cpp beschränkt den Originalscan bewusst auf m=15; die verdrehte Lage wird nicht neu aufgerufen. Auf m=15 in der ursprünglichen Fassung ausgeführt, stimmen alle alten CASE-15-Zeilen und alle 16 PAL15-Einträge genau mit der im Repo abgelegten alten Referenz überein. Das prüft summarize.py. Die verbleibende Schleife enumeriert weiterhin alle im Original vorhandenen Möglichkeiten für β, ℓ, k, volle Linien usw. Aus einer fehlschlagenden Möglichkeit wird nur dann eine ganze Palette entfernt, wenn keine ihrer Möglichkeiten die neuen notwendigen Bedingungen erfüllt.

**Nachgerechnet (gleiche Äquivalenz-/Zähleinheit wie IV).** Die Zeichenkette kodiert (π′,u,dΩ,q), die nächste Spalte δ-Typ:

| Tupel | δ | vorher | nach KC+AR |
|---|---|---:|---:|
| 1010 |110|23|9|
| 1110 |110|17|9|
| 2010 |111|36|15|
| 2010 |210|0|0|
| 2011 |111|87|33|
| 2011 |210|13|4|
| 2111 |111|129|75|
| 2111 |210|20|13|
| 2211 |111|39|30|
| 2211 |210|12|9|
| 3011 |211|41|19|
| 3111 |211|75|50|
| 4011 |221|16|7|
| **Summe** | | **508** | **273** |

235 von 508 fallen (46,26 %). Die Zeile 2010/210 war bereits leer. Keine vorher positive gesamte Tupelzeile kommt hier auf null: eindeutig nur Teilklassen ausgeschlossen. Das sagt nichts über die unentschiedenen verdrehten Paletten von IV.

**Nachgerechnet, π′=4.** Die verbleibenden sieben Zuordnungen (Punkte in derselben Reihenfolge wie IV):

    2100000  2100000  1100000
    2100000  2100000  1101000
    2100000  2100000  1110000
    2100000  2101000  1100000
    2100000  2110000  1100000
    2101000  2100000  1100000
    2110000  2100000  1100000

Alle neun anderen Paletten weisen in der dritten Farbe vier oder mehr Orte eines Labels auf. KC nimmt auch die drei Grenzfälle mit vier Orten heraus: die schwächere Tabelle ohne KC1/KC2 hätte diese gerade noch bei k=3,u=11 zugelassen. Die eigentliche Ursache ist somit der gemeinsame reine Differenzraum der beiden K-Kosets, nicht eine weitere Normalen-Stichprobe.

## 4. Was genau noch fehlt

**Übernommen/abgegrenzt.** 15.3 θ=0 fällt in der straffen Kette; θ=1 Rest 1 ist nach I–III leer (unter deren Eingängen), θ=1 Rest 2 bei m=15 bleibt offen. Der θ≥2-Teil wurde bisher vor allem bei m=14 bearbeitet. 15.9 und 15.10 enthalten gemäß m15-sk-eins eigene Q1c/Qm/Qp- und R3h-Reste, nicht durch diese θ=1-Erklärung der n=4-Pfade erfasst.

**Hergeleitet (Hürde).** Die sieben kleinsten Paletten brauchen teilweise nur einen einzigen billigen Vergleich am Punktpaar und einen vollen Vergleich. Die lokalen Kosetrechnungen erlauben dafür tatsächlich positive Modelle mit kleinen k und ℓ. Der neue Test zählt bewusst noch nicht, ob die rechte Summe der drei zu einer wirklichen Ω-Stelle gehörenden Faktoren null ist. Er zählt auch noch nicht, ob die ausgewählten K-Fasern zusammen mit denselben N-Koeffizienten die notwendigen Rang-12-Normalen und den gesamten Ausgabequotienten erzeugen. Das ist die nächste echte Kopplung.

**Vermutet (gezielter Anschluss).** Für die vier Paletten bei (π′,u,dΩ,q)=(2,0,1,1), δ=(2,1,0) und die sieben π′=4-Paletten sollten die durch AR erzeugten kleinen K-Räume (statt neuer H6-Rechtsfaktorliste) als Schnittstelle zum gemeinsamen Normalen- und Außenpreis N2R/JO dienen. Pro Farbe ist der Preis bekannt, jetzt müssen die Koordinaten ihres K-Kosets eines einzigen gemeinsamen dreidimensionalen K angehören. Der Schritt wäre auch für andere k=1-Breiten mit dim K≤3 verwendbar. Die Alternativen (15.9/15.10) sind hiervon getrennt zu behandeln.

**Abbruchentscheidung.** Drei Ansätze in dieser Sitzung: reine Kosets nach billigen Vergleichen; Kopplung ihrer Paritätsgeraden samt Kernrelation; exakte affine Dreierhebung und Rückführung auf alle Paletten. Alle liefern Fortschritt, keine macht eine ganze vorher offene Tupelzeile leer. Ein versuchter breiterer Dreifarb-Normalenscan N(11,8,8) wurde ohne Ergebnis gestoppt; daraus folgt nichts. Ich liefere den engeren Rest, statt Aufzählungen in der vollen 15D-Breite als nächste Stufe zu beginnen.

## 5. Reproduktion und Prüfgrenze

**Nachgerechnet.** ZIP enthält Originalscanner und alte Referenz (aus dem gepinnten Repo, Quellen-Blobs in SOURCES.txt), Änderungspatch, neuen Scanner, die zwei unabhängigen Kernraumprüfer, affine Prüfer mit und ohne exakten Ortssupport, die zwei geschwächten Gegenproben und alle deterministischen Referenzen sowie POSIX-run.sh und SHA256SUMS. Eigene Programme rechnen nur mit binärer linearer Algebra. RREF-Eingangszählung unabhängig von der Erzeugung aus reinen Tensoren; beide liefern exakt dieselbe zulässige Rangtafel. Der erneute alte CASE-15-Abgleich entspricht der ursprünglichen Referenz. Der neue Preistest ist der einzige mathematische Filterzuwachs in scan.cpp.

Keine eigenen Lean-Aussagen, keine Original-API-Schreiboperationen. Ich habe die neuen Herleitungen selbst ausgeführt und die exakten Berechnungen selbst nachgerechnet. Übernommene Rahmensätze, die Einreichungsprüfung der 70, der gesamte m15-Atlas und die anderen restlichen Profile wurden nicht erneut vollständig geprüft. Unabhängige Gegenlese der neuen KC/AR-Kette erforderlich.

**Nachgerechnet (Schlusslauf):** PYTHONSAFEPATH=1 sh run.sh, Rückgabecode 0; sämtliche Referenzvergleiche identisch. Die beiden Originaldateien stimmen auch in ihren Git-Blob-SHAs mit dem gepinnten Lesestand überein.
