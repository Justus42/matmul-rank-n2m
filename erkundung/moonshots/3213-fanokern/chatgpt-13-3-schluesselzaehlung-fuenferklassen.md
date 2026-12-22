Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3, π′ = 4: Fünferklassen 1–10 — Schlüsselzählung und zwei Auswertungsträger

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der Punkt-/Label-DP lässt sich auf eine zusätzliche reine Rechtsrelation erweitern. Er umfasst insbesondere (11,10,0), (10,9,0), (9,8,1) und (8,7,1). | hergeleitet, nachgerechnet | unabhängig von κ₀ und Farbreihenfolge |
| Die Klassen 1–6 und 8 sind leer. Insbesondere scheitern auch die beiden Fünferfarben mit Elferfarbe, nicht erst die Fälle kleiner Schnittdimension bei Opus. | hergeleitet, nachgerechnet | alle Zeilen dieser sieben Klassen; Schlüsselkapazität und beide Querkanäle |
| Klassen 7, 9, 10 reduzieren auf 148 gemeinsame Labelmodelle, sämtlich mit unabhängigen Paketpunkten und genau einer möglichen nichtnulligen Keilrichtung pro Normalenpaar. | nachgerechnet | über die gesamte großzügige Schlüsselmenge, noch vor der Auswahl der Basis-Ω |
| Für sämtliche 148 Modelle existieren **zwei binäre rechte Auswertungsträger** mit demselben äußeren Punkt U. Anders als bei Klasse 13 muss kein Träger als tatsächlicher gemeinsamer Paketwert vorliegen. | hergeleitet, nachgerechnet | auch die zusätzliche reine Relation in Klasse 9 |
| Der Elf-Spalten-Quotient aus den beiden Trägern widerspricht dem vollen Ausgabespann. Auch wenn ein aktiver Ω am Punkt U ein Nichtnulllabel trägt, hat der erweiterte großzügige Vollspanntest Rang höchstens 32 statt 33. | hergeleitet, nachgerechnet | alle 148 Modelle, inklusive der 48 Modelle mit Nichtnulllabel am Trägerpunkt |
| **Klassen 1 bis 10 sind leer; sämtliche 2.731 Signaturen in allen 60 Eingangszeilen entfallen.** | hergeleitet aus den genannten Eingängen, nachgerechnet | nur π′ = 4, θ = 2, Profil 13.3, Breite 13 |

Damit ist in Verbindung mit den vorigen Berichten zu Klassen 11–14 das Register von π′=4 leer. Dies ist ein Schluss aus der gesamten angegebenen Kette, nicht eine neue unabhängige Gegenlesung früherer Ausschlüsse. π′=3 wird hier nicht behandelt. Kein binärer 64er gefunden.

## 0. Eingänge, Anschluss und Notation

**Übernommen.** `auftrag-chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` auf main vollständig gelesen. Alle relativen Berichtspfade im folgenden Text sind unter `erkundung/moonshots/3213-fanokern/` zu verstehen.

- `fable-13-3-rest.md` §§0–5, speziell Satz 1 (Klassenraum), Satz 2 (Farbspannsatz), (R1)–(R4), Hilfssatz K und Klassentabelle §5.2; `gegenlesung-fable-13-3-rest.md` (§§1–4 und P1–P5). Die möglichen t-Muster in dieser Tabelle werden sämtlich behandelt, auch wenn ein anderer paralleler Angriff ein einzelnes Muster schon erledigt haben sollte.
- `chatgpt-13-3-pi-vier.md` §§1–3 und `gegenlesung-13-3-pi-vier-werkzeuge.md`: maximal inaktive Ω-Basis, κ₀≤8, Paar- und Paketstruktur, Querbudget. `gegenlesung-paarzahl.md` und `gegenlesung-13-3-pi-drei-kern.md`: Eingänge zur binären Pfadnormalform und der vollen generischen Rechtsauswertung.
- `chatgpt-13-3-pi-vier-theta-zwei.md` (im Folgenden TZ) §§1–3: gemeinsame Keilabbildung σ, gemeinsamer binärer Normalenpunkt, Binärzweig bei β_max≤8, Lemma S in der Form f₁≤1. Die Prosa in §3 dieser Notiz unten behandelt β_max=9 separat; dort wird der Ausschluss bei β_max≤8 nicht auf eine Neunerfarbe ausgedehnt.
- `chatgpt-13-3-klassen-elf-bis-dreizehn.md` §§1–4: Label-Direktheit, DP bei zwei Rechtsrelationen, feste-Linksmatrix-Labelunabhängigkeit. `chatgpt-13-3-klasse-dreizehn-schnitt.md` §§1–4: direkte Summe der Farbhüllen bei einer gemeinsamen injektiven Keilabbildung, drei konstante Auswertungen und ein beweglicher Generator, normalisierte 18-Bit-Stiftrechnung. Dieser letzte Eingang wird in §§4–6 auf die neuen, schwächeren Trägerbedingungen und weitere Ω-Typen erweitert.
- `opus-13-3-klassen-eins-zwei.md` §§0–4: Klassen 1/2, Rigidität und Überschuss zwei, Schnittdimension d=1 ausgeschlossen, d=2 als dortiger Rest. Hier wird weder d=1 noch d=2 angenommen oder separat gesucht. Auch die dortigen N1–N6 sind keine neuen Voraussetzungen.

Eingangsregister `chatgpt-13-3-klasse-dreizehn-schnitt/ref/rest-new.jsonl`, Git-Blob `1159c94c640f63c8c923ddd21bff6b3820847f95`: 60 Zeilen, 2.731 Signaturen. Alle gehören zu den beauftragten Klassen 1–10. Das Programm überprüft den Blob und zählt sämtliche Zeilen selbst.

**Übernommen.** A=F₂³, X=F₂¹³, E=A⊗X, T=F₂². R=Π⁻¹(V) enthält den ganzen Ausgabekern τ(E); in R hat man eine Basis aus 42 Graphpaarprodukten, sechs Paket-Y und 16 Ω. Der Pfad eines Ω ist
```
(p⊗x, q⊗y, (p+q)⊗(x+y)),     p,q unabhängig,
ℓ=(p,q,p+q), ρ=(x,y,x+y).
```
D_c ist die Farbhülle, B_c ihr reiner Spann, dim B_c=β_c, dim D_c=β_c+2. Jede D_c hat eine Basis von β_c reinen einfachen Tensoren plus zwei Paketvertretern P_i⊗r_ic (i=1,2). W_c ist der reine Rechtsspann mit Dimension w_c; erweiterte Breite ŵ_c=w_c+t_c. Der Labelraum λ_c:D_c→T hat Kern B_c, und die drei Labels eines Ω sind (a,b,a+b). B^E=Σ_c B_c ist direkt, E_Y=B^E⊕S_Paket hat Dimension23, wobei S_Paket von den beiden P_i⊗Σ_c r_ic erzeugt wird. Die 16 Ω-Klassen sind eine Basis von E/E_Y.

**Hergeleitet – Eingänge der Schlüsselzählung.** Der gewählte Ω-Satz ist eine Basisergänzung mit maximaler Zahl κ₀ inaktiver Ω. Für feste Linksmatrix (p,q) sind die vierdimensionalen binären Labelvektoren (a,b) der aktiven Ω linear unabhängig. Denn eine nichtleere Nullrelation der Labels unter diesen Produkten liefert ein nichtnulliges einfaches Produkt (gleiche Linksmatrix), welches inaktiv ist. Austausch eines beteiligten Basisprodukts erhöht κ₀, Widerspruch. Das Argument hängt weder an β noch an einer bestimmten Verteilung der fünf reinen Vektoren. Insbesondere braucht man mindestens 16−κ₀≥8 verschiedene aktive Schlüssel.

Bei t=2 sind die Paketrechte modulo W unabhängig; aus P⊗ρ̄=Σ t_i P_i⊗r̄_i folgt t_i=0 oder P=P_i. Alle dadurch lokal erlaubten Labels sind auch wirklich vorhanden (Summen der entsprechenden Paketvertreter bei gleichen Paketpunkten). Dies gilt für die Fünferfarbe und für (7,6,2), (8,6,2) ebenso. In der Fünferfarbe folgt t=2 und ŵ=7 bereits aus Fables Farbspannsatz 3ŵ≥β+16 und ŵ≤w+2≤7. Rigidität und Überschuss verlangen eventuell noch mehr; die hier verwendete großzügige Schlüsselmenge wird dadurch nicht größer. Ich setze die besondere Lage aus Opus' Schnittfall nicht voraus.

Die GL₂(F₂)-Veränderung der inneren Basis permutiert die drei Nichtnullrichtungen beliebig, mit der entsprechenden kontragredienten Änderung auf der anderen Seite. Pfade, Produktspann, Labelstruktur und Ausgabekern werden gemeinsam transportiert. Somit genügt die kanonische Farbreihenfolge in Fables Tabelle; jede konkrete Registersignatur speichert im Löschprotokoll die Rückpermutation. GL₃(F₂) normiert die Paketpunkte auf (P₁,P₂)=(1,2) bzw. (1,1).

## 1. Exaktes lokales Modell mit zusätzlicher reiner Relation

**Hergeleitet.** Wähle w unabhängige Rechte u_j aus den β reinen Basisstellen. Bei t<2 kommt in den zehn Klassen nur d=β−w∈{0,1} vor. Im Fall d=1 hat die weitere reine Stelle linken Punkt D und rechten Wert r_*∈W. Bei t=0 liegen beide Paketrechte in W. Bei t=1 wähle eine ergänzende Richtung y; die Koeffizienten der beiden Paketrechte modulo W sind ein festes n∈{1,2,3}. Im Fall t=0 setze n=0.

Sei Q=(D,P₁,P₂) bei d=1, andernfalls Q=(P₁,P₂). Für jede unabhängige reine Basisstelle u_j mit linkem Punkt d_j erfassen d+2 Bits a_j ihre Koeffizienten in den weiteren reinen und den beiden Paketwerten (jeweils in dieser Reihenfolge). Das sind höchstens 56 lokale Typen (a_j,d_j). Ein gewünschtes Label l hat zwei Bits. Wähle zusätzlich die Koeffizienten k∈F₂^d des weiteren reinen Tensors; fasse sie zusammen zu c=k+2^d l. Definiere
```
F_j(c)= Σ_i (a_j)_i c_i Q_i,
G(c)= Σ_i l_i n_i P_i .
```
Für einen einfachen Vertreter am Punkt P mit dem gewünschten Label gibt es genau dann eine Möglichkeit, wenn es ein einziges, auf allen Stellen gleiches k gibt mit
```
G(c) ∈ <P>,
F_j(c) ∈ <P,d_j> für jedes j.                         (1)
```
Dies ist der Koordinatenvergleich in der unabhängigen Rechtsbasis, einschließlich der neuen Richtung y (wenn vorhanden). Der reine Korrekturkoeffizient bei u_j ist frei; deshalb ist die zweite Bedingung zugleich hinreichend. Bei einem Nichtnulllabel kann der Vertreter nicht der Nulltensor sein, sofern die D-Basis unabhängig ist.

**Hergeleitet.** Unabhängigkeit der ganzen D-Basis ist äquivalent dazu, dass kein c≠0 mit
```
G(c)=0 und F_j(c)∈<d_j> für alle j                    (2)
```
existiert. Denn eine Relation mit c=0 wäre wegen der unabhängigen Rechtsbasis schon trivial. Für c≠0 beschreibt (2) umgekehrt exakt die Möglichkeit der linearen Auslöschung durch reine unabhängige Basisplätze.

**Hergeleitet – DP.** Halte die Maske L der noch möglichen (P,c) mit l≠0 fest und gleichzeitig die Maske Z der noch möglichen c≠0 aus (2). Initial entscheide G, danach schneidet jede mögliche Rolle (a_j,d_j) beide Masken mit ihren lokalen Masken. Rolle a=0 verändert die Masken nicht. Somit können die Zustände bei Gleichheit der beiden Masken identifiziert werden; jede Fortsetzung wirkt nur durch Schnitt, und Auffüllen auf w Stellen ist erlaubt. Bei Z=0 projiziere L von (P,c) auf (P,l). Null-Label ist großzügig an jedem Punkt erlaubt (gegebenenfalls rechter Nullwert). Diese Aufzählung umfasst alle lokalen Punkt-/Labelmengen einschließlich der zusätzlichen reinen Relation und des gewählten Extra-Punkts D. Sie ersetzt nicht die l-abhängige Wahl von k durch beliebige separate Entscheidungen pro Rechtskoordinate.

**Nachgerechnet.** Für jedes verschiedene ausgegebene Paar (Labelmenge,n) konstruiert `decode` die expliziten β+2 Tensoren mit dem gespeicherten Zeugen, prüft vollen Basisrang und enumeriert sämtliche 2^(β+2) Summen, um die einfachen Tensoren samt echten Labels direkt zu bestimmen. Alle stimmen mit dem DP überein. Beispielsweise bei (11,10,0) entstehen 701 verschiedene lokale Punkt-/Labelmengen für verschiedene und 886 für gleiche Paketpunkte. Bei (11,11,0) sind es 88 bzw. 115 wie im Vorgänger. Bei (8,7,1) gibt es einschließlich n 54 bzw. 78. Die DP-Kataloge für jede Extra-Punkt-/n-Wahl sowie alle Klassenmuster sind in `catalogue.txt` enthalten.

## 2. Schlüssel, Querkanäle und erste Ausschlüsse

**Hergeleitet.** Für ein Tripel lokaler Labelmengen L_c ist die großzügige Schlüsselmenge K_all exakt durch
```
p,q≠0, p≠q, (a,b)≠(0,0),
(p,a)∈L₀, (q,b)∈L₁, (p+q,a+b)∈L₂
```
gegeben. Wegen der oben hergeleiteten Labelunabhängigkeit gilt die schärfere Kapazität
```
C(K_all) = Σ_(p,q) rank{(a,b):(p,q,a,b)∈K_all} ≥16−κ₀≥8.
```
Sie ist eine Obergrenze für die Zahl tatsächlich gleichzeitig verwendbarer Schlüssel. Es genügt, bereits diese großzügige Menge zu widerlegen.

**Übernommen / hergeleitet.** Nach PV §3 und TZ §1 muss jeder der beiden rohen Querkanäle ℓ_e⊗ρ̄_c für e≠c Rang mindestens μ_c=max(0,16+β_c−3w_c) besitzen, wobei ρ̄_c den Rechtswert modulo W_c bezeichnet. In den anderen Farben beträgt der Höchstbeitrag der Graphpaare 21−β_c, der beiden Pakete zwei; der Restbedarf des gesamten Kreuzblocks von Dimension 39−3w_c ist genau die obige Schranke. Inaktive Ω geben dort null. Für die korrigierten Klassenvertreter
```
n⁽⁰⁾=q⊗x + Σ b_i P_i⊗r_i0,
n⁽¹⁾=p⊗y + Σ a_i P_i⊗r_i1,
n⁽²⁾=q⊗(x+y) + Σ b_i P_i⊗r_i2
```
ist derselbe Bedarf eine Dimensionsfolge von E/(A⊗W_c+E_Y), da E_Y Dimension23 hat und B_c im Schnitt liegt. Die entsprechenden Werte modulo W_c sind aus n,t und dem Schlüssel vollständig bestimmt. Bei t=2 sind die rechten Quotientenkoordinaten gerade die zwei Labelbits. Bei t=1 gilt G(l)=0 oder G(l)=ℓ_c, damit ist der einzelne Bitwert bestimmt. Bei t=0 ist der Restbedarf null.

Für verschiedene Paketpunkte wird auch der Außengeradensatz aus PV §2 benutzt: mindestens ein aktiver Schlüssel liegt außerhalb ihrer Ebene. Bei gleichen Punkten wird diese Zusatzbedingung in diesem Lauf weggelassen; das ist eine Lockerung. Die Ränge werden großzügig über K_all berechnet, also ohne zu unterstellen, dass jeder dieser Schlüssel zugleich in einer Basis liegen könnte.

**Hergeleitet / übernommen.** Der gemeinsame Keil σ erfüllt P·σ(l)=0 für sämtliche lokalen einfachen Vertreter. Somit liegt jedes seiner Koeffizientenpaare im F-Skalarerweiterungsraum der binären Lösungen (N₁,N₂)∈A*² von P·(l₁N₁+l₂N₂)=0. Hat der Spann aller Normalenkomponenten Dimension höchstens eins, folgt σ=0 nach TZ §2. Bei β_max≤8 ist dies durch TZ §3 ausgeschlossen. Die beiden Fälle β_max>8 werden nicht mit diesem Argument entfernt.

**Nachgerechnet.** Modelle in der folgenden Tabelle zählen lokale Labelmengen einschließlich n, drei Farben gemeinsam und beide Paketpunktlagen, über alle t-Muster aus Fables Tabelle. Die letzte Spalte benutzt nur das gemeinsame Normalensystem und den genannten Binärzweig, noch nicht die neuen Träger.

| Klasse | (β,w) je Farbe | Modelle | max. C | C≥8 | nach Quer-/Außentest | nach Normalentest |
|---:|---|---:|---:|---:|---:|---:|
|1|(5,5),(5,5),(11,10)|1587|10|236|0|0|
|2|(5,5),(5,5),(11,11)|203|6|0|0|0|
|3|(5,5),(6,6),(10,9)|1587|10|236|0|0|
|4|(5,5),(6,6),(10,10)|203|6|0|0|0|
|5|(5,5),(7,6),(9,9)|242|6|0|0|0|
|6|(5,5),(7,7),(9,8)|2673|10|500|0|0|
|7|(5,5),(7,7),(9,9)|4799|10|52|4|4|
|8|(5,5),(8,6),(8,8)|242|6|0|0|0|
|9|(5,5),(8,7),(8,8)|16598|16|8792|4|4|
|10|(5,5),(8,8),(8,8)|29794|18|12892|256|140|

Dies erledigt insbesondere den bei Opus verbliebenen d=2-Zweig der Klassen 1 und 2, ohne dessen Vollaufzählung. In Klasse 1 ist es entscheidend, die dritte Rechtsrelation mitzunehmen; die alte Schranke sechs allein gilt nicht. Klasse 2 fällt schon beim Schlüsselpreis. Eine getrennte neue Ausnutzung des Überschusses zwei ist hier nicht nötig.

Die verbleibenden 148 Modelle sind vollständig in `models-stage1.jsonl`. Für sie sind Punkt-/Labelmengen, konkrete lokale Zeugen (bei t<2), erlaubte Schlüssel, t-Muster, n und Normalenlösung angegeben.

## 3. Gemeinsame Keilrichtung; der Binärzweig der Neunerfarbe

**Nachgerechnet.** Alle 148 Modelle haben P₁=1, P₂=2. Ihr skalares Normalensystem besteht genau aus
```
(0,0), (P₁∧U, P₂∧U),        U ∈ {4,5,6,7}.
```
Folglich gilt bei nichtnulligem σ unbedingt
```
σ(e_i)=(P_i∧U)⊗γ,       γ≠0.                          (3)
```
Beide Normalen sind unabhängig. Die zwei Koeffizienten γ sind nicht nur F-proportional, sondern gleich.

| Klasse | t-Muster | Modelle | davon mit Nichtnulllabel am Punkt U |
|---:|---|---:|---:|
|7|(2,1,0)|4|0|
|9|(2,1,0)|4|0|
|10|(2,0,0)|132|48|
|10|(2,0,1)|4|0|
|10|(2,1,0)|4|0|

**Hergeleitet.** In Klassen 9/10 gilt σ≠0 bereits nach TZ §3, da β_max≤8. In Klasse 7 (β_max=9) ist ein eigener Schluss nötig. Bei jedem der vier Modelle hat die Siebenerfarbe t=1, n=3 und den Vertreter des Labels e₁+e₂ am Punkt P₁+P₂. Die β=w=7 reinen Rechte sind unabhängig. Man kann die beiden Paketrechte durch reine Korrekturen am jeweiligen Paketpunkt auf denselben rechten Wert v bringen. Beweis: Schreibe die Gleichung des Vertreters an P₁+P₂ in unabhängigen Rechtskoordinaten. In jeder alten Rechtskoordinate bleibt
```
P₁(a₁+v_j)+P₂(a₂+v_j) ∈ <d_j>.
```
Ist d_j=P₁ oder P₂, ist die verbleibende Korrektur schon am entsprechenden Paketpunkt; ist d_j=P₁+P₂, darf v_j um eins geändert werden, so dass beide Koeffizienten null werden; außerhalb der Paketebene müssen beide null sein. In der neuen Rechtsrichtung stimmt v mit beiden Paketrechten überein. Insbesondere ist v≠0, und P_i⊗v hat Label e_i in Farbe 1.

In der Neunerfarbe t=0 sind die einzigen möglichen nichtnulligen Rollen genau (1,P₁),(2,P₂),(3,U). Das wird für alle vier Modelle direkt aus (1) nachgerechnet. Eine Rolle (3,U) muss auftreten, sonst wären die Paketvertreter im reinen Spann. Summiere die unabhängigen Rechte dieser Rollen zu u≠0. Dann sind P_i⊗u Vertreter des Labels e_i in Farbe 2 und U⊗u ist rein.

Bei σ=0 könnte die Rechtsauswertung ℰ binär mit eindimensionalem Kern K gewählt werden (TZ §2). Wegen der beiden verschiedenen Paketpunkte liegen u,v in K, also u=v als binäre Nichtnullvektoren. Der Pfadraum V enthielte über dieser Rechtslinie sowohl den reinen Pfad U⊗u in Farbe 2 als auch den Pfad mit zwei gleichen Nichtnulllabels e_i in Farben 1 und 2, getragen von P_i⊗u (in Farbe 0 null; Summe der Labels null). Sie sind unabhängig, weil der zweite nichtrein ist. Das widerspricht Lemma S, f₁≤1. Damit ist auch in Klasse 7 σ≠0. **Die nachfolgende Rechnung setzt den Binärzweig nicht stillschweigend mit der Keilmaske 4 gleich.**

## 4. Zwei Auswertungsträger ohne gemeinsame Paketwerte

### 4.1 Generischer Rahmen

**Hergeleitet aus (3) wie im Dreizehner-Schnitt §§1–2.** Die gemeinsame generische Auswertung ℰ:X_F→A_F⊗H_v* hat Rang12, F=F₂(z), dim H_v=4. Der Annullator von γ ist ein dreidimensionaler Raum konstanter, binär definierter Auswertungen h₁,h₂,h₃:X→A (sämtliche rohen Keile null). Zusammen haben sie Rang9. Aus dem binären Gleichungssystem für die rohen Keile und den inversen Gewichten (1,z,1+z) erhält man ferner binäre φ₀,φ₁:X→A, deren rohe Paketkeile lauten
```
h₁,h₂,h₃: 0 in allen Farben,
φ₀: (1,0,1)_c (P_i∧U),
φ₁: (0,1,1)_c (P_i∧U).
```
Alle reinen Keile dieser fünf Abbildungen sind null. h₁,h₂,h₃,φ₀+zφ₁ bilden eine F-Basis des generischen Raums. Der Schluss folgt durch Koeffizientenvergleich im Bild des binären linearen Systems, nicht aus einer Ableitung des Stiftes.

### 4.2 Das neue Auswertungsträger-Lemma

**Hergeleitet.** Es genügt, in Farbe c=1 bzw. c=2 einen binären rechten Vektor v_c zu finden mit
```
h_i(v_c)=0  (i=1,2,3),
φ₀(v_1)=0, φ₁(v_1)=U,
φ₀(v_2)=U, φ₁(v_2)=U.                                (4)
```
Ein gemeinsamer Paketvertreter P_i⊗v_c ist dafür **nicht** erforderlich. Die neue Konstruktion findet direkt einen Vektor mit den gewünschten Auswertungen.

Fixiere einen lokalen Rechte-/Labeltyp. Für eine beliebige binäre Abbildung h, die alle reinen Werte ausrichtet und an beiden Paketpunkten den rohen Keil ε(P_i∧U) hat, gilt h(u_j)=d_j s_j, s_j∈F₂. Deshalb kann man alle u_j vom gleichen Typ (a_j,d_j) zu einer einzigen Summe u_(a,d) zusammenfassen. Ihre h-Werte liegen weiterhin in <d>. Erlaube nun großzügig **alle** lokal möglichen Nichtnullrollen einzeln, auch die in der wirklichen Basis nicht vorkommenden. Der echte Vektor u_(a,d) ist bei fehlender Rolle einfach null. Die Rollen mit a=0 bleiben unbenutzt, da sie in keiner Dependenz und keinem Paketwert auftreten.

- Bei d=0 (keine zusätzliche reine Relation) erhält man die erlaubten Rollen unmittelbar durch (1), für alle Nichtnulllabels des gegebenen L. Bei t=1 wird auch der neue Rechtsvektor y mit unbekanntem h(y)∈A berücksichtigt.
- Bei d=1, t=1 in der Achterfarbe der Klasse 9 gilt n=3 und Label 3 am Punkt P₁+P₂. Dieser Vertreter hat nach (1) einen einzigen zusätzlichen reinen Koeffizienten k∈F₂. Für jede Wahl des Extra-Punkts D und dieses k sammle **sämtliche** Rollen, die die lokale Gleichung für diesen Vertreter gestatten. Alle tatsächlichen Rollen liegen in mindestens einer dieser 14 möglichen großzügigen Mengen. Andere Labelbedingungen werden hier bewusst nicht zusätzlich erzwungen.

Die Unbekannten des größeren linearen Systems sind ein skalarer Wert pro Rollen-Summe, gegebenenfalls die drei Komponenten h(y), und ein Bit ε. Verlange:
```
D∧h(r_*)=0,                          falls d=1,
P_i∧h(r_i)=ε(P_i∧U),                 i=1,2.          (5)
```
Die r_* und r_i sind durch die Rollenkoeffizienten sowie n vorgegeben. (5) ist ein homogenes binäres Gleichungssystem in den genannten Unbekannten einschließlich ε. Auf seinem ganzen Lösungsraum wollen wir eine feste rechte Linearkombination v der Rollen-Summen und gegebenenfalls y mit h(v)=ε U finden.

Dazu berechne eine Basis des Lösungsraums von (5), notiere für jeden formalen Rechtsgenerator den verketteten Vektor seiner h-Auswertungen über diese Basis, und suche den Zielvektor der entsprechend verketteten ε U im Spann dieser Spalten. Ein Treffer liefert eine explizite binäre Linearkombination der Rechtsgeneratoren. Weil die Gleichung linear auf der ganzen Lösungsmenge gilt, erhält man dieselbe Zielauswertung für jede wirkliche h. Insbesondere kann man dieselbe Linearkombination auf die tatsächlichen Rollen-Summen zurücklesen, auch wenn die größere Rollenliste nicht gleichzeitig realisiert ist. Sie darf nicht abhängig von h neu gewählt werden.

**Nachgerechnet.** `carrier.py` führt diese Spannrechnung aus. Für jede der 148 Konfigurationen, in beiden Farben 1 und 2, existiert das Ziel in sämtlichen verlangten Rollenmodellen (bei Klasse 9 sämtliche D,k). `carrier-proof.jsonl` enthält alle Rollenlisten, den verwendeten D,k-Fall und die konkrete Bitmaske der Linearkombination; der Prüfer verifiziert diese zusätzlich durch XOR der Spalten. Seine Anwendung auf h₁,h₂,h₃,φ₀,φ₁ liefert genau (4). Das ist auch dann gültig, wenn die zusätzliche reine Rechtsrelation eine Zerlegung in zwei einzelne reine Paketkorrekturen verhindert. Es wird nicht angenommen, dass diese zusätzliche Relation auf einer Fano-Geraden liegt.

Weil die Auswertungspaare unter (φ₀,φ₁) verschieden und nichtnull sind, sind v₁,v₂ binär unabhängig. Setze S=⟨v₁,v₂⟩. Die drei Konstanten verschwinden auf S, und beide beweglichen Koeffizienten haben auf S Bild in ⟨U⟩.

## 5. Der gemeinsame Elf-Spalten-Quotient

**Hergeleitet.** Aus (3) ist σ über F injektiv, da P₁∧U und P₂∧U unabhängig sind. Eine Relation d₀+d₁+d₂=0 zwischen den ursprünglichen Farbhüllen in E führt durch die generischen Keile auf
```
σ(t₀)+z σ(t₁)+(1+z)σ(t₂)=0.
```
Wegen der binären Labelkoeffizienten folgt t₀=t₁=t₂. Die Relation ist also eine Summe in B^E plus eine Linearkombination der zwei Paketsummen. Deren Unabhängigkeit erzwingt alle Labels null und danach alle d_c null. Daher ist Σ D_c direkt von Dimension Σ(β_c+2)=27. Auf Z=X/S mit dim Z=11 hat ihr Bild Dimension mindestens 21. Hier wird weder ein bestimmter Rang für ⟨3,2,11⟩ noch eine Klassifikation von 55ern gebraucht.

Setze B=A/⟨U⟩. Die drei Konstanten auf Z haben Rang9 und gemeinsamen Kern von Dimension2. Die beiden beweglichen Abbildungen induzieren modulo U binäre ψ₀,ψ₁:Z→B. Ihr generischer Stift ist auf diesem Zweierkern surjektiv (voller Rang12 der ursprünglichen Auswertung). Sein homogenes 2×2-Determinantenpolynom ist nicht null und vom Grad zwei. Ein solches Polynom kann nicht an allen drei Projektivpunkten von F₂ verschwinden. Somit ist eine der drei Abbildungen ψ₀,ψ₁,ψ₀+ψ₁ auf dem Zweierkern invertierbar. Nenne sie ψ; wähle als η eine zweite formal unabhängige Kombination.

**Hergeleitet – Abhängigkeitsalternative.** Wenn η von ψ und den drei auf B projizierten Konstanten abhängt, liefert eine nichttriviale Kombination der φ-Koeffizienten und Konstanten im Original eine Abbildung Uχ, χ:X→F₂ nichtnull. Ihr rohes Keiltripel ist eines der drei ε=(1,0,1),(0,1,1),(1,1,0). Es gilt χ(r_ic)=ε_c und χ auf reinen Werten an Punkten P≠U ist null. E_Y wird unter id⊗χ in ⟨U⟩ abgebildet (die Paketsummen haben ε-Summe null). Daher muss das Bild der 16 Ω-Klassen A/⟨U⟩ aufspannen. Inaktive Ω verschwinden dort, denn eine von null verschiedene skalare Rechte hätte in mindestens zwei Farben einen Nichtnullwert, was zwei gleiche Linkspunkte U erforderte.

Für jeden aktiven Schlüssel (p,q,a,b) und sämtliche vier möglichen skalaren Rechtsbitpaare (x_s,y_s) prüft der Prüfer die drei rohen Keile
```
p∧U x_s = ε₀ P(a)∧U,
q∧U y_s = ε₁ P(b)∧U,
(p+q)∧U(x_s+y_s) = ε₂ P(a+b)∧U,
```
wobei P(a)=a₁P₁+a₂P₂. Anschließend berechnet er die drei korrigierten Klassenrepräsentanten modulo U gemäß Satz 1:
```
q x_s + ε₀P(b),  p y_s + ε₁P(a),  q(x_s+y_s)+ε₂P(b).
```
Der Spann der Bilder muss für jede der drei Vertreterformeln Rang zwei haben. Für die 48 Modelle mit einem Nichtnulllabel am U wird ausdrücklich nicht behauptet, dass die rohen U-Rechten verschwinden.

**Nachgerechnet.** Alle 444 Paare (Modell,ε) haben Rangtripel (0,0,0) (388-mal) oder (1,1,1) (56-mal). Schon die gesamte großzügige Schlüsselmenge scheitert an Rang zwei. Die Abhängigkeitsalternative ist daher leer, auch wenn einzelne U-Endpunkte ein Nichtnulllabel tragen.

## 6. Unabhängiger Stift: der erweiterte Vollspanntest am Punkt U

**Hergeleitet.** Nun ist η von ψ und den projizierten Konstanten unabhängig. Per h′ und ψ identifiziert sich Z mit (A⊗F₂³)⊕B, Dimension 9+2=11. Normiere den äußeren Punkt U auf 4; B wird durch die unteren beiden Bits gelesen. Dann
```
η(P⊗α,b)=Σ_i F_i(P) α_i + T b
```
mit F_i:A→B und T:B→B binären Matrizen. Addition der jeweiligen projizierten konstanten Auswertung oder von ψ normiert das erste Bit jeder Matrix auf null, ohne die relevanten Ausrichtungsbedingungen zu verändern. Wegen Unabhängigkeit bleibt mindestens ein Bit nichtnull. Es sind 3·5+3=18 freie Bits, exakt 262.143 von null verschiedene Formen.

Für die **Erzeuger** der projizierten Farbhüllen (reine Basis und Paketvertreter) gilt h′(r)∈P⊗F₂³ sowie ψ(r),η(r)∈⟨P̄⟩. Dies gilt am U mit den Werten null, da die gewählten Paketpunkte nicht U sind und alle puren Keile null. Es genügt daher die Hülle aus
```
P⊗R(P,h),  R(P,h)=(P⊗α, P̄ d),   h=(α,d)∈F₂³×F₂,
Σ_i F_i(P) α_i + T P̄ d ∈<P̄>.
```
Ohne die letzte Bedingung hat sie Rang23: drei Kopien der sieben symmetrischen Punktentensoren von Rang6 und eine Kopie der sechs P⊗P̄ außerhalb U von Rang5. Der formale Punktraum hat Dimension27, sein Kern die vier gemeinsamen Parameterrelationen. Setze a gleich der Zahl nichtnulliger lokaler Gleichungszeilen an den sechs P≠U, r gleich dem Rang der beiden Zeilen am U, g gleich dem Rang aller Zeilen auf diesen vier gemeinsamen Parameterkoordinaten. Wie im Dreizehner-Schnitt §4 gilt exakt dim Hülle=23−a−r+g. Wegen §5 ist mindestens Rang21 erforderlich.

**Hergeleitet – neue Erweiterung.** Der vorherige Schnittbeweis von Klasse 13 benutzte die Ausrichtung ψ(r),η(r)=0 auch für Ω am U. Dies wäre hier in 48 Modellen nicht gerechtfertigt. Der folgende Test vermeidet die Annahme.

Bei jedem Ω steigt die konstante Auswertung wegen der zwei unabhängigen linken Richtungen und ihrer Summe auf ein gemeinsames α ab: h′(ρ_c)=ℓ_c⊗α. Wenn die linke Ebene U nicht enthält, sind die projizierten Punkte in B paarweise verschieden und die drei nichtnulligen Richtungen; dann folgt auch für ψ ein gemeinsames Bit d. Die η-Bedingungen werden wie bisher gemeinsam auf allen drei Punkten geprüft.

Wenn die Ebene U enthält, haben die anderen beiden Punkte dieselbe nichtnullige Projektion b∈B. Ihre ψ- und η-Werte liegen in ⟨b⟩. Durch die Summenrelation der Rechten liegen die ψ- und η-Werte am U **ebenfalls in ⟨b⟩**, aber sie müssen nicht null sein. Erlaube hierfür unabhängig zwei Bits d₀,d₁, so dass die ψ-Werte b d₀,b d₁,b(d₀+d₁) lauten. Prüfe nur, dass die drei daraus mit F_i,T berechneten η-Werte in ⟨b⟩ liegen. Auch tatsächliche Nichtnulllabels am U müssen diese Bedingung erfüllen. Der Test lässt sogar jedes mögliche Label und jede rechte Belegung in diesem größeren Modell zu; er verlangt keine konkrete Labelrealisierung am U. Das macht ihn schwächer als den tatsächlichen Tensor.

Für die ganze Ausgabe spannt man gemeinsam mit der erlaubten reinen Hülle sämtliche Kreuzvektoren q⊗ρ₀ dieser großzügig erlaubten Ω auf. Die gewählten Y-Kreuzvektoren liegen bereits in der Summe der Farbhüllen: Bei linker Rang-eins-Matrix ist der Kreuzwert entweder ein Diagonalwert, null oder eine Summe der beiden sichtbaren Farbwerte am selben äußeren Punkt. Weil τ(E)⊂R und R von den Produkten erzeugt wird, muss dieser gemeinsame projizierte Kreuzspann ganz A⊗Z von Dimension33 enthalten.

**Nachgerechnet.** `dirty.py` testet alle normierten Nichtnullformen. Von diesen erreichen 5.463 die reine Ranguntergrenze21 nach der kleinen Formel; für jede wird der reine Rang zusätzlich direkt aus den Tensorvektoren nachgerechnet und der erweiterte Kreuzspann direkt aufgebaut. Die Resultate:

| Reine Hülle | Gemeinsamer Kreuzspann | Anzahl |
|---:|---:|---:|
|21|29|630|
|21|31|1092|
|21|32|3696|
|22|31|45|
| |33|0|

Der erweiterte Test lässt also zwar mehr Kreuzrichtungen zu als der vorherige Test (maximal32 statt31), erreicht aber nicht die notwendige 33. Damit fällt die unabhängige Alternative für alle 148 Modelle, ohne separate Auswahl der aktiven Ω und ohne Einschränkung j=13. Zusammen mit §§3–5 bleiben die Klassen 7,9,10 leer. Dies ist ein Ausgabespannargument und keine bloße Dimensionszählung der Keilmasken.

## 7. Register und Reproduktion

**Nachgerechnet.** Die Registerbereinigung benutzt die uniformen Ausschlüsse der zehn Klassen, unabhängig von κ₀,j,r,e,b,D, t-Muster und Keilmaske. Sie prüft jede konkrete Signatur gegen Fables Klassenliste, dokumentiert die Rückpermutation der Farben und entfernt keine andere Klasse. Da die größere Schlüsselmenge schon jeweils leer wird, ist ein selektiver Volltest über tatsächliche Schlüsselteilmengen nicht nötig: die unabhängige Labelkapazität wird zwar berücksichtigt, die spätere Trägerobstruktion gilt aber für die gesamte mögliche Schlüsselmenge. Ein vorläufiger Teilmengentest mit den Quer-, Normalen- und Kontraktionsfiltern aus dem Vorgänger war aufwendiger und hat noch Kandidaten gelassen. Er ist kein Eingang des Ausschlusses und wird hier nicht als vollständiger Lauf ausgegeben.

| Klasse | Eingangs-Signaturen | verbleibend | Grund |
|---:|---:|---:|---|
|1|160|0|erweiterter DP + Querkanäle|
|2|109|0|Schlüsselkapazität|
|3|406|0|erweiterter DP + Querkanäle|
|4|270|0|Schlüsselkapazität|
|5|406|0|Schlüsselkapazität|
|6|420|0|erweiterter DP + Querkanäle|
|7|283|0|Binärzweig separat, dann Auswertungsträger/Stift|
|8|123|0|Schlüsselkapazität|
|9|412|0|Auswertungsträger mit zusätzlicher reiner Relation/Stift|
|10|142|0|Auswertungsträger, erweiterter U-Test/Stift|
|**Summe**|**2731**|**0**|**60 von 60 Zeilen entfallen**|

Alle genauen Signaturen und Zeilen stehen in `removed-signatures.jsonl`, `removed.jsonl` und `emptyrows.jsonl`. `rest-new.jsonl` ist leer. Die ZIP-Datei enthält die vollständige Eingabe, fünf Python-Dateien für Katalog, Träger, skalare Alternative und Stift (einschließlich der Hilfsfunktionen), das Registerprogramm, alle Referenzen und `run.sh`. Das Skript vergleicht die vollständigen Ausgaben byteweise. Keine Zufallsfilter, keine Solver-Negative. Standardbibliothek Python 3 und Bash genügen. Der vollständige reproduzierte Lauf mit PYTHONSAFEPATH=1 dauerte 25,376 Sekunden (Walltime), endete mit Fehlercode 0 und meldete alle elf Referenzvergleiche identisch.

Keine Repo-Änderung, kein Lean-Bau, keine Fremdmodell-Anfragen. Kein anderer π′-Fall und keine andere Breite untersucht.
