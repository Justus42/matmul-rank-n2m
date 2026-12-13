Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0: globaler Z7-Ausschluss des regulären Dreipunktcharts mit zwei einfachen Sondergeraden

**Übergabe an Claude / Fable.** Dieser Bericht bündelt beide Antworten desselben ChatGPT-Fensters (Lageanalyse und neuer Beweisangriff, anschließend Fortsetzung). Die unten vollständig ausgeschriebene kürzere Beweisfassung ersetzt die längere erste Fallanalyse, soweit angegeben. Kein Lean, keine Änderung am Repository, kein Prüfstatus. Eine unabhängige Gegenlesung und ein unabhängiger Programmnachbau stehen aus.

## 0. Ergebnis und genaue Reichweite

**hergeleitet (Prosa + vollständige endliche Enumeration)** — Im A₁₀-Rahmen bei Charakteristik ≠ 2, mit elf Ω-Stellen, dim V=19, (u_Ω,dim D)=(9,0), K₀=0, ausschließlich regulären Y-Punkten, reinen Dreipunktträgern auf den jeweiligen Rohgeraden, und genau zwei einfachen Sondergeraden durch den unmarkierten Basispunkt P_*, ist das notwendige Z7-System leer.

Der Ausschluss verwendet:

1. Die binäre Teilbarkeit am Basispunkt zur Wiederherstellung der Höchstzahl **einer** doppelt belegten gewöhnlichen Rohgeraden. Das gilt entgegen der anfänglichen Arbeitsannahme, nach der zwei Doppelgruppen berücksichtigt werden sollten.
2. Einen Ausschluss jeder aktiven Doppelpaarung aus dem gemeinsamen zweidimensionalen Relationsraum. Die zuvor im Chat entwickelte längere Fallanalyse kann hier geometrisch verkürzt werden.
3. Wiederherstellung von T3 (M≥9) und des aktiven Matching-Modells. Die abschließende Enumeration braucht weder die freiwilligen h-Gleichheiten noch die Komplementärregel (C) für Vierergruppen. Sie vergisst beide ausdrücklich und arbeitet mit einer größeren notwendigen Obermenge. H=9 wird mit erfasst.

**gerechnet (Programm)** — Der Schlusslauf umfasst 68 ausgegebene Parameterzeilen (50 vollständig durchlaufene Teilfälle, 18 direkte Rangwidersprüche). 208 Muster erreichen nach den Dreierklassenfiltern die Matching-Prüfung. Kein Muster besitzt ein zulässiges Matching. Kein offener Zeitlimit-Zweig im Schlusslauf. Vollständiges C++17-Programm und unveränderte Rohausgabe in Anhängen A und B.

**offen** — Das ist kein Abschluss von A₁₀ im Allgemeinen, kein Beweis von R(⟨3,2,10⟩)=50, kein Ausschluss des Haushalts (8,1) ohne gesonderten Nachweis der Chart-Eingänge, und keine Aussage über Charakteristik 2. Nichtreguläre Punkte, nichtreine bzw. größere Träger, K₀≠0 und mehrfach belegte Sondergeraden sind nicht behandelt. Die kombinatorischen und geometrischen Argumente gelten sogar für eine beliebige Anzahl *einfacher* Sondergeraden, sofern sämtliche übrigen Eingänge bestehen; diese etwas allgemeinere konditionale Fassung wird in §7 erläutert.

## 1. Lesestand, Quellen und Projektüberblick

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, fixierter Commit [`050952bb77309a7cadc6deeebc3a33e8a6fc241b`](https://github.com/Justus42/matmul-rank-n2m/commit/050952bb77309a7cadc6deeebc3a33e8a6fc241b), Merge von PR #1108. Beide Antworten arbeiten auf diesem Lesestand. Nur gelesen. README, STATUS, PROTOKOLL (insbesondere Stufe 16) und LOG (selektive Auswertung der A₁₀-Einträge) wurden abgerufen; die historische Literatur- und Versuchsdateien-Sammlung wurde nicht vollständig gelesen. Für die neu hergeleiteten Aussagen werden die folgenden mathematischen Eingänge aus den Erkundungsdateien übernommen, nicht erneut aus den Brent-Gleichungen bewiesen.

Alle Links im Folgenden zeigen auf den fixierten Commit. Quellen unter `erkundung/char2-allgemein/`:

- RP: [chatgpt-restprofile-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md), insbesondere §§0–2 und die Restprofile.
- U: [chatgpt-a10-ungerade.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), gemischter Rahmen, Spektralbudget, Paarraum und Blockoperatoren.
- K: [chatgpt-a10-dreipunkt-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md), insbesondere Z1, Z2, Z4, Z6, Z7, Lemma D.
- Z: [chatgpt-a10-z7-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-z7-kern.md), §§1–2 und Anhang A (der neue Generator ist eine bearbeitete Fassung des dortigen Inzidenzgenerators, kein unabhängiger Nachbau).
- E: [chatgpt-a10-eine-rohgerade-pstern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-eine-rohgerade-pstern.md), insbesondere §§1–3. D1–D3 unten entwickeln die dortige Reduktion für zwei Sonderstellen weiter.
- S: [chatgpt-a10-zwei-rohgeraden-pstern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-zwei-rohgeraden-pstern.md), insbesondere §§1–4 (lokales positives Modell).
- T: [chatgpt-a10-z7-t1-t2-zwei-sondergeraden.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-z7-t1-t2-zwei-sondergeraden.md), insbesondere §§2–5 (T1, T2, fünf offene Punkte).
- C2: [claude/chatgpt-a10-a11-profile.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/chatgpt-a10-a11-profile.md), Profile in Charakteristik 2.
- Ergänzend: [Ideensammlung](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/ideensammlung.md), [Lageanalyse 12.12.](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/chatgpt-lageanalyse-2026-12-12.md).

### 1.1 Projektstand

Die drei Forschungslinien sind exakte kleine Ränge, allgemeine untere Schranken und neue geometrische Verfahren. README führt R(⟨3,2,7⟩)=35, R(⟨3,2,8⟩)=40, Yang+1 ab m=12 und die Steigung 63/13 als geprüft. m=9,10,11 haben dort die Intervalle [44,45], [49,50], [54,55]. m=9 bei 2≠0 hat laut README bereits einen Lean-Erkundungsbeweis (ohne Stufenstatus). Die allgemeine Behauptung R(⟨3,2,m⟩)=5m ist nicht mehr haltbar: Stufe 16 enthält Konstruktionen unterhalb 5m, exakte Ränge 64,69,74 bei m=13,14,15 über Körpern mit mehr als zwei Elementen und Rang 79 bei m=16 über jedem Körper. Laut STATUS.md sind die neun Stufe-16-Sätze am 13.12.2026 nach §5.1 geprüft (B-043); Einreichung und Merge von stufe16 nach main stehen am Lesestand aus. Die Untergrenzen 165/34 (alle Körper) und 1626/335 (2≠0) sowie die asymptotischen Obergrenzen gehören zu diesem Paket. Die bloßen Steigungen ergeben bei m=10 noch nicht R≥50.

Für m=10: Aus Yang und Hopcroft–Kerr folgt 49≤R≤50. Es genügt, Länge r=49 auszuschließen oder tatsächlich ein Verfahren dieser Länge zu konstruieren. Defektparameter x=5r−24m=5. RP liefert die Ausgangsprofile in der Reihenfolge (v,g,d,e,h*,n,s):

| Profil | Tupel | Lage in der Erkundung |
|---|---|---|
| A₁₀ | (3,0,0,0,2,3,0) | offen, beide Charakteristikzweige |
| B₁₀ | (3,0,1,0,0,4,1) | nach älteren Prosaausschlüssen in 2≠0 entfällt; char 2 offen |
| C₁₀ | (4,1,0,0,0,4,0) | ausgeschlossen laut RP |

A₁₀ bei 2≠0: |Ω|=11, |Y|=38, dim H=3 (H hier der ursprüngliche Hilfsraum), dim J=10, dim S=19, dim HP₂=18, zwei gemischte quadratische Relationen. U reduziert die Paarraum-/Defekthaushalte auf (8,1),(9,0). Der reguläre reine Dreipunktchart ohne Sondergerade wurde in Z ausgeschlossen (K(10) im Vorläufer K/F, K(11)–K(14) durch aktive Enumeration, K₀≠0 durch Quotientenzählung). E behandelt genau eine einfache Sondergerade mit (9,0), K₀=0. S zeigt eine lokal mögliche Doppelpaarung über Q mit zwei Sondergeraden; T beweist T1/T2 und die globale Inzidenzhürde, aber keinen globalen Ausschluss. Das ist der Ausgangspunkt der beiden Antworten.

Für char 2 ist in C2 bei u_Ω=8 der Filter E von 797 auf 341 numerische Profile wirksam; der reine Produktrangfilter P streicht ohne Blockkopplung keines weiter. Die A₉-Methoden sind wegen gemischter Relationen und zusätzlicher Kanäle nicht automatisch übertragbar. Ein möglicher alternativer Angriff ist globale Operatorstarrheit/Restriktion auf A₉; die Brücke (38) gibt bei 2≠0 nicht den gewünschten Zusatz δ_H≥1. Ein Konstruktionsangriff auf 49 bleibt ebenfalls sinnvoll, aber ein Pappus-Keim für m=10 ist nicht durch die hier gelesenen Berichte belegt. Keine neue Konstruktion gesucht.

## 2. Präziser mathematischer Rahmen

**übernommen (Quelle)** — Gemeinsamer Körper F, 2≠0, ggf. generische Körpererweiterung. A₁₀, SC/FE, (u_Ω,dim D)=(9,0). Elf Ω-Stellen w, jede auf einer projektiven Rohgeraden L_w mit drei verschiedenen markierten regulären Punkten T_w und einer nichtnulligen Richtung h_w. Alle Y-Punkte P≠P_* sind regulär, d_P=dim X_P∈{1,2}, Summe d_P=19. Die markierenden Richtungen spannen X_P; an einem Punkt insgesamt höchstens 2d_P Markierungen (Z1). Die elf Θ-Klassen sind unabhängig. Der Lift in h am regulären Punkt ist injektiv und linear. Ist d_P=2, so ist der Block voll; Z2 erzwingt die Markierung durch jede Rohgeradenstelle, deren Punkt auf der Geraden liegt und deren Lift im Block liegt. Für eine gewöhnliche Rohgerade mit zwei Stellen ist dies an jedem vollen regulären Punkt auf der Geraden der Fall.

Gemischte Rahmenformen F_1,F_2, ℓ_1=X_1, ℓ_2=X_2, P_*=(1:0:0), κ=X_2 F_1−X_1 F_2. K₀=ker(h↦κ·h als Kubik)=0. Auf jeder Rohgeraden einer Stelle gilt die binäre Identität F_i·h=ℓ_i G_L, G_L linear auf L. Insbesondere ist L ein Faktor der nichtnulligen Kubik k_h=κ·h. Für einen regulären Punkt P ist ker κ(P) zweidimensional. Falls auf L zwei Stellen liegen, sind ihre h unabhängig (Θ-Unabhängigkeit auf fester Gerade); ihr Spann U_L hat Dimension zwei und ist an jedem regulären P∈L gleich ker κ(P). Höchstens zwei Stellen pro gewöhnlicher Rohgerade. Genau zwei Sondergeraden (durch P_*) seien einfach; P_* wird nicht markiert. Alle übrigen Geraden sind gewöhnlich.

Z7 gilt für einen **gemeinsamen** zweidimensionalen Koeffizientenraum W, getrennt in jeder gemeinsamen T,N-Eigengruppe g an jedem regulären Punkt P:

$$\sum_{w\in g} c_{P,w}\,\zeta(P,h_w)\otimes f_w=0,\qquad c_{P,w}\ne0,\qquad f_w(\mu)=\mu_w\ (\mu\in W).$$

W ist hier der wirkliche Paar-Kern (U (7),(9), D=0); die Koordinatenfunktionale trennen W. Aktiv bedeutet f_w≠0. M ist die Zahl aktiver Stellen. Die projektive Klasse von f_w ist unabhängig von P. Für eine konkrete Nichtnullrelation μ∈W wird ihr Nichtnullträger gesondert betrachtet.

**hergeleitet (Prosa, aus obigen Eingängen)** — Lokale Regeln, sofern eine Gruppe nicht drei kollineare h-Richtungen enthalten kann:

- 1 aktive Stelle unmöglich.
- 2: gleiche h-Richtung, proportionale f-Funktionale.
- 3: drei paarweise verschiedene h-Richtungen in einer Zweiergruppe, alle f proportional (der lokale Spaltenkern hat Dimension eins).
- 4: Zweiergruppe; entweder alle f proportional oder bei Rang zwei des lokalen W-Bildes gilt die Komplementärregel (C): [f_i]=[f_j] genau dann, wenn [h_k]=[h_l] für das komplementäre Paar. Beweis: die Projektion des zweidimensionalen Spaltenkerns auf die Koordinaten i,j ist genau dann nicht injektiv, wenn die beiden komplementären Spalten abhängig sind. Gewichtung durch c ändert die Klassen nicht.

Die kubische Klassengrenze in §3 zeigt, dass an einem regulären markierten Punkt nie drei Stellen mit gleicher h-Richtung liegen: Eine dreielementige h-Klasse muss mindestens zwei Sondergeraden enthalten, die sich nur in P_* schneiden. Zwei Stellen derselben Rohgeraden haben unterschiedliche h. Damit gelten die lokalen Regeln. Eine hohe Gruppe (3 oder 4 aktive Stellen) liegt in einem vollen Zweierblock, ist die einzige solche Eigengruppe an ihrem Punkt. Insbesondere sind verschiedene hohe Gruppen verschiedene Punkte. Eine Paargruppe (genau 2 aktive Stellen) kann dagegen mit einer weiteren Paargruppe am selben Nichtskalar-Zweierpunkt liegen; die Zählungen unten zählen Eigengruppen und nicht notwendigerweise verschiedene Punkte.

## 3. Neue geometrische Reduktion: höchstens eine gewöhnliche Doppelgruppe

### 3.1 Sonderteilbarkeit und Klassen

Für jedes h≠0 ist k_h eine nichtnullige Kubik mit k_h(P_*)=0. Drei verschiedene gewöhnliche Geraden können daher keine Faktoren derselben k_h sein. Für eine Sonderstelle w auf L⊃P_* folgt aus F_i(P_*)·h_w=ℓ_i(P_*)G_L(P_*)=0 zusätzlich k_{h_w}∈(X_1,X_2)^2. Hätte sie neben L zwei verschiedene gewöhnliche Geraden als Faktoren, wäre ihre Kubik das Produkt dieser drei Faktoren bis auf Skalar, von Verschwindungsordnung eins in P_*. Widerspruch. Das gilt unabhängig davon, ob die zusätzlichen Faktoren eigene Stellen derselben h-Klasse tragen.

Jede h-Klasse enthält höchstens drei Stellen (Grad drei, verschiedene Rohgeraden). Eine dreielementige Klasse hat mindestens zwei Sondergeraden. Mit genau zwei Sondergeraden ist sie genau vom Typ gewöhnliche Mitte, zwei Sonderblätter. Gleiche h auf derselben Rohgerade sind durch Θ ausgeschlossen.

### 3.2 Markierte Vereinigung und D1

Sei L eine gewöhnliche Doppelgerade, A_L die Vereinigung der markierten Punkte ihrer beiden Stellen. An einem gemeinsamen markierten Punkt sind die beiden h unabhängig, also d_P=2. An einem Punkt der Vereinigung, der nur von einer der beiden Stellen markiert wird, muss d_P=1 gelten: Bei d_P=2 wäre der Block voll und Z2 würde beide Markierungen erzwingen. Folglich ist die Blockdimensionssumme über A_L exakt sechs.

Trifft eine dritte Stelle w mit Rohgerade L_w≠L die Vereinigung A_L in einem ihrer markierten Punkte, so liegt h_w in U_L=ker κ(P). Daher ist L ein Faktor von k_{h_w}.

**D1:** Jede einfache Stelle kann höchstens eine markierte Vereinigung einer gewöhnlichen Doppelgeraden treffen, und dort höchstens einen Punkt. Sonst hätte k_h die eigene Rohgerade und zwei verschiedene gewöhnliche Doppelgeraden als Faktoren. Ist die eigene Gerade gewöhnlich, widerspricht dies k_h(P_*)=0; ist sie eine Sondergerade, widerspricht dies der Verschwindungsordnung ≥2. Der Schnitt verschiedener Geraden enthält höchstens einen Punkt.

### 3.3 D2: Doppelvereinigungen sind paarweise disjunkt

Angenommen, zwei gewöhnliche Doppelgeraden L,L' besitzen einen gemeinsamen regulären markierten Punkt. Dann gilt U_L=ker κ(P)=U_{L'}. Jede Stelle einer dritten Rohgruppe, die eine der beiden Vereinigungen trifft, besitzt somit beide gewöhnlichen Doppelgeraden als Kubikfaktoren. Zusammen mit ihrer eigenen Rohgeraden ergibt sich derselbe Widerspruch wie in D1 (auch für eine Sonderstelle). Die vereinigten markierten Punkte tragen Blockdimensionssumme mindestens 6+6−2=10, denn die beiden Geraden teilen höchstens einen Punkt der Dimension höchstens zwei. Die sieben übrigen Stellen benötigen 7·3=21 Markierungen außerhalb der Vereinigung; deren Kapazität ist höchstens 2(19−10)=18. Widerspruch.

### 3.4 D3: zwei oder mehr Doppelgruppen unmöglich

Sei a die Zahl gewöhnlicher Doppelgruppen. Durch D2 ist 6a≤19, also a≤3. Bei a=3 bleiben fünf einfache Stellen, die nach D1 mindestens zehn Markierungen außerhalb benötigen; die äußere Kapazität ist höchstens zwei. Unmöglich.

Bei a=2 bleiben sieben einfache Stellen und äußere Blockdimensionssumme sieben. D1 verlangt mindestens 14 äußere Markierungen. Die Kapazität ist genau 14, also wird sie überall ausgeschöpft und jede einfache Stelle trifft genau eine der beiden Doppelvereinigungen. Unter den äußeren Punkten muss mindestens ein Einerblock existieren, denn die Dimensionssumme sieben ist ungerade und alle Blockdimensionen sind eins oder zwei. Dort markieren genau zwei einfache Stellen mit gleicher h-Richtung.

- Sind beide gewöhnlich, hat die gemeinsame Kubik mindestens drei verschiedene gewöhnliche Geradenfaktoren (die beiden einfachen und die von wenigstens einer getroffene Doppelgerade). Unmöglich.
- Ist genau eine Sonderstelle, hat die gemeinsame Kubik neben dieser Sondergerade zwei gewöhnliche Faktoren. Unmöglich nach §3.1.
- Sind beide Sonderstellen, können sie nicht denselben regulären Punkt markieren: Ihre verschiedenen Rohgeraden treffen sich nur in P_*.

Damit a≤1. Dieser Beweis ist die Erweiterung von E §3 auf zwei einfache Sondergeraden. Insbesondere braucht man nicht die frühere schärfere Touch-Schranke k≤3 oder k≤4. Er zählt sämtliche Stellen, nicht nur aktive.

## 4. Aktive Doppelpaarung: rein symbolischer Ausschluss

### 4.1 T1 und T2

T §§3–4 trägt als übernommener Prosabefund und lässt sich kurz so reproduzieren. Wähle eine Nichtnullrelation μ∈W mit Träger I der Größe s. Wenn s≤5, gibt es eine Stelle w∈I ohne zweite Trägerstelle auf ihrer Rohgeraden: sonst läge I wegen §3.4 auf einer einzigen Doppelgeraden; dort haben beide h verschiedene Richtungen und können einander nicht aufheben. An jedem der drei Punkte von w braucht ihre Eigengruppe mindestens eine weitere Trägerstelle. Bei genau einer ist deren h gleich h_w. Sind p solche Zweiertreffen vorhanden, sind alle gezählten weiteren Stellen verschieden (verschiedene Rohgeraden schneiden sich höchstens einmal) und s≥1+p+2(3−p)=7−p. Wegen der Klassengrenze drei gilt p≤2; s≤5 erzwingt p=2, s=5. Die h-Klasse hat damit drei Stellen und zwei markierte Paarorte. Sie besteht aus der gewöhnlichen Mitte und beiden Sonderblättern; ihre drei Dreipunktträger haben fünf verschiedene weitere Punkte mit je genau einer dieser drei Stellen. An jedem dieser fünf Punkten sind zwei weitere Trägerinzidenzen nötig (kein viertes h derselben Klasse). Die beiden übrigen Trägerstellen liefern aber zusammen nur sechs statt zehn. Widerspruch. T1: Jede Nichtnullrelation hat Trägergröße ≥6.

T2: Für jede aktive projektive f-Klasse C wähle μ≠0 in der Kerngeraden des zugehörigen Funktionals auf W. Der Träger ist exakt A\C, da andere projektive Funktionale auf einem zweidimensionalen Raum eine andere Kerngerade haben. Also |C|≤M−6.

### 4.2 Konfiguration und drei Regeln

Eine *aktive Doppelpaarung* meint eine Stelle w₀ mit zwei aktiven Zweiergruppen an verschiedenen Punkten. Die gleich-h-Partner w₁,w₂ sind verschieden. Die drei Stellen haben gemeinsame h-Richtung, w₀ ist gewöhnlich, w₁,w₂ liegen auf den beiden Sondergeraden. Schreibe

$$T_0=\{P_1,P_2,Q\},\quad T_1=\{P_1,D_1,E_1\},\quad T_2=\{P_2,D_2,E_2\}.$$

Die beiden Paarorte sind P₁,P₂; die fünf offenen Punkte Q,D₁,E₁,D₂,E₂ sind verschieden. Aus den beiden Z7-Paargleichungen folgt [f₀]=[f₁]=[f₂]=:C. Weil |C|≥3, liefert T2 M≥9. Höchstens elf Stellen, also M=9,10,11.

1. Jeder offene Punkt hat in der Eigengruppe der dortigen Originalstelle mindestens zwei weitere aktive Stellen. Bei genau zwei (Dreiergruppe) gehören beide zu C. Denn keine weitere Stelle mit ursprünglichem h existiert; die drei Richtungen müssen verschieden sein und der lokale Kern ist eindimensional. Bei drei weiteren (Vierergruppe) gilt: Jede Nicht-C-Klasse kommt höchstens einmal vor. Wären zwei zusätzliche f proportional und nicht in C, dann hätte das lokale W-Bild Rang zwei (C und Nicht-C), und (C) würde die h-Gleichheit der komplementären beiden Stellen erzwingen. Eine ist die ursprüngliche Stelle, die andere müsste damit ein viertes h derselben Klasse liefern. Unmöglich.
2. Die beiden Paargruppen tragen höchstens zwei, die fünf offenen Gruppen höchstens zehn Dimensionen. Die übrigen aktiven Gruppen müssen daher mindestens 19−12−3(11−M) Dimensionen liefern. Inaktive Stellen können über ihre drei markierten Punkte jeweils höchstens drei zusätzliche Dimensionen beisteuern.
3. Jede übrige Gruppe hat zwei, drei oder vier aktive Inzidenzen und liefert höchstens 1,2 bzw.2 Dimensionen. Es gibt keine Einzelgruppe. Jede der drei ursprünglichen Stellen hat alle ihre Markierungen bereits unter den ausgezeichneten Gruppen verbraucht.

### 4.3 M=9

|C|=3, daher sind alle fünf offenen Gruppen Vierergruppen. Die sieben ausgezeichneten Gruppen verbrauchen 4+20=24 der 27 aktiven Inzidenzen. Die restlichen drei bilden zwingend eine Dreiergruppe mit einer gemeinsamen Nicht-C-Klasse. Deren drei Stellen haben sechs weitere Markierungen unter den fünf offenen Gruppen; Regel 1 erlaubt höchstens eine Markierung dieser Klasse pro Gruppe. 6>5, Widerspruch.

### 4.4 M=10

|C|≤4. Es gibt höchstens eine zusätzliche C-Stelle, also wiederum fünf offene Vierergruppen. Es verbleiben 30−24=6 aktive Inzidenzen. Das Rangbudget verlangt mindestens vier Restdimensionen; allein zwei Dreiergruppen liefern diese (3+3). Keine kann in C liegen, denn die drei Originalstellen haben keine freien Markierungen und es gibt höchstens eine zusätzliche C-Stelle.

Sind die beiden Dreiergruppen in verschiedenen f-Klassen, liefert jede für sich sechs weitere Markierungen derselben Nicht-C-Klasse an den fünf offenen Punkten. Sind sie in derselben Klasse, umfassen sie mindestens vier verschiedene Stellen: Identische Dreiermengen an zwei verschiedenen Punkten würden drei Stellen auf dieselbe Rohgerade zwingen. Die Vereinigung dieser Stellen hat mindestens 4·3−6=6 weitere Markierungen in den offenen Gruppen. In beiden Fällen widerspricht dies Regel 1. M=10 unmöglich.

### 4.5 M=11 — neuer kürzerer Beweis

|C|≤5. Sei b die Zahl offener Dreiergruppen. Jede benötigt die beiden zusätzlichen C-Stellen, also b≤3. Die sieben ausgezeichneten Gruppen verbrauchen 24−b Inzidenzen. Für den Rest bleiben 9+b Inzidenzen, die mindestens sieben Dimensionen liefern müssen. Da jede Gruppe höchstens zwei Drittel so viele Dimensionen wie Inzidenzen liefert, gilt 7≤⌊2(9+b)/3⌋, also b≥2.

Beide zusätzlichen C-Stellen markieren damit wenigstens zwei gemeinsame Punkte; sie liegen auf derselben Rohgeraden L' und bilden eine Doppelgruppe. L' ist von allen drei Geraden der ursprünglichen h-Klasse verschieden: die Sondergeraden sind einfach, und auf der gewöhnlichen Mitte wäre sonst Platz für mindestens drei Stellen nötig. An jedem der b offenen Dreierpunkte liegt die ursprüngliche h-Richtung in ker κ(P)=U_{L'}, weil die beiden zusätzlichen C-Stellen auf L' unabhängig sind. Also ist L' ein Faktor der Kubik k_h der ursprünglichen h-Klasse. Diese hat bereits die drei verschiedenen ursprünglichen Geraden als Faktoren. Vier verschiedene Faktoren einer nichtnulligen Kubik sind unmöglich. Widerspruch.

Das schließt M=11 und damit die aktive Doppelpaarung vollständig aus. Die frühere ausführlichere kombinatorische Fallanalyse wird in §8 dokumentiert; sie ist nicht für den Schlusslauf nötig.

## 5. T3 und das neue notwendige Modell

### 5.1 Paarorte bilden ein Matching; M≥9

Nach §4 besitzt keine aktive Stelle zwei Paarorte. An jedem ihrer drei markierten Punkte muss sie in einer Gruppe von mindestens zwei aktiven Stellen liegen, also hat sie mindestens zwei hohe Inzidenzen. (Eine hohe Gruppe hat drei oder vier aktive Stellen.) Jeder Paarort paart zwei Stellen auf verschiedenen Rohgeraden, die keine gemeinsame hohe Gruppe haben können: sonst hätten die beiden Geraden zwei verschiedene Schnittpunkte. Die beiden h sind gleich, damit nicht auf derselben Rohgeraden. Beide Partner haben genau zwei hohe Inzidenzen.

T2 gibt M≥7. Bei M=7 sind alle f-Klassen höchstens einelementig. Paar- und Dreiergruppen wären unmöglich. Eine aktive Stelle ohne zweite aktive Stelle auf ihrer Rohgeraden existiert wegen a≤1. An ihren drei Vierergruppen müsste sie neun verschiedene andere Stellen treffen, es gibt nur sechs. Widerspruch.

Bei M=8 sind die Klassen höchstens zweielementig. Dreiergruppen fallen weg. Jede aktive Stelle hat zwei oder drei hohe Inzidenzen (alle Vierergruppen). Eine Stelle ohne zweite aktive Stelle auf ihrer Rohgeraden hat genau zwei, denn drei würden neun verschiedene andere Stellen verlangen. Bis auf höchstens zwei Stellen einer Doppelgruppe sind alle in dieser Lage. Die Zahl hoher Inzidenzen liegt also zwischen 16 und 18 und ist durch vier teilbar. Sie ist 16. Es gibt vier hohe Gruppen, jede Stelle belegt genau zwei. Von vier Punkten gibt es nur sechs Zweiermengen; höchstens eine davon kann doppelt belegt sein, weil a≤1. Es passen höchstens sieben Stellen hinein. Widerspruch. Somit T3: 9≤M≤11.

### 5.2 Neues Projektionslemma ohne h-Partition

Bezeichne H (in diesem Abschnitt eine ganze Zahl, nicht der Hilfsraum H in §1) als Anzahl hoher Gruppen und p als Anzahl Paargruppen. Sei a=3M−2p die Zahl hoher Inzidenzen. Dann

$$9\le M\le11,\quad5\le H\le9,\quad0\le p\le\min(\lfloor M/2\rfloor,19-2H),$$
$$3H\le a=3M-2p\le4H,\qquad19\le2H+p+3(11-M).\tag{B}$$

Begründung: Jede aktive Stelle hat 2 oder 3 hohe Inzidenzen, also 4H≥2M≥18. Jede hohe Gruppe belegt einen Zweierblock, somit H≤9. Paarorte bilden ein Matching und tragen jeweils mindestens eine, die hohen Gruppen jeweils zwei Blockdimensionen; sie liegen nicht in den hohen Gruppen. Daher p≤19−2H. Der aktive Spannrang ist höchstens 2H+p, und jede inaktive Stelle bringt höchstens drei weitere Dimensionen. Das ergibt das letzte Budget. Das hohe Gradprofil besteht aus 4H−a Dreiergruppen und a−3H Vierergruppen.

Jede aktive Stelle wird jetzt allein durch eine 2- oder 3-elementige Menge hoher Punkte beschrieben. Zwei verschiedene Rohgeraden können höchstens einen hohen Punkt gemeinsam haben. Sind beide Stellen einer Doppelgruppe aktiv, haben sie exakt dieselben hohen Punkte: An einem hohen Punkt ist der reguläre Zweierblock voll, beide Lifts liegen darin, Z2 erzwingt beide Markierungen. Ist nur eine Stelle einer Doppelgruppe aktiv, behandeln wir sie in der Projektion als einfach. Daher sind alle hohen Mengen einfach, bis auf höchstens eine doppelt besetzte Menge. Jedes hohe Punktpaar kommt in höchstens einer Rohgruppe vor. Die Größe der einfachen Rohgruppe ist eins, die der doppelten zwei; der Generator zählt Gradbeiträge mit dieser Multiplizität.

An jedem hohen Dreierpunkt müssen die drei f-Klassen gleich sein. Jede dadurch erzwungene Äquivalenzklasse hat Größe höchstens M−6. Diese Bedingung darf schon während der Mustererzeugung geprüft werden (Erweiterung kann Klassen nicht verkleinern). Eine aktive Stelle mit zwei hohen Punkten benötigt genau einen Paarpartner, ebenfalls mit zwei hohen Punkten, auf einer anderen Rohgeraden und mit disjunkter hoher Punktmenge. Beide f sind proportional. Damit muss es ein perfektes Matching der niedrigen Stellen (genau 2p Stück) geben, dessen zusätzliche Gleichheiten die Klassengrenze M−6 nicht verletzen.

**Entscheidende Vereinfachung:** Wir verlangen sonst überhaupt nichts über die h-Klassen. Insbesondere lassen wir freiwillige h-Gleichheiten beliebig, und wir wenden die Komplementärregel für Vierergruppen nicht an. Wir vergessen auch Steigungswerte, Wurzelpaare, inaktive Inzidenzen, Lage der Sondergeraden, die meisten Kubikfaktorverbote und sämtliche geometrischen Realisierbarkeitsbedingungen. Diese Lockerungen sind monoton: jedes tatsächliche Blatt würde noch ein Blatt dieses Modells liefern. Ein überlebendes Blatt wäre keine Realisierung, aber Leere genügt zum Ausschluss. Der Ansatz deckt somit insbesondere h-Dreierklassen ohne aktive Doppelpaarung ab, ohne sie explizit aufzuzählen.

## 6. Vollständige Enumeration und Ergebnis

**gerechnet (Programm)** — Der entscheidende Lauf in Anhang A ist C++17 mit exakter Bitmasken- und DSU-Arithmetik. Er setzt nur die in §5.2 genannten notwendigen Bedingungen um. Das Symbol D im Programm ist die Zahl *aktiver Doppelgruppen* (0 oder 1), nicht der geometrische Operatordefekt D=ker B.

Vollständigkeit des Generators:

- H=5,…,9; M=9,…,11; p im Intervall aus (B); D=0 oder 1. Profile mit falscher hoher Inzidenzzahl werden vorab übersprungen; solche mit verletztem Rangbudget explizit als `rank-budget` ausgegeben.
- Punkte werden nach ihrem Grad 3 oder 4 nummeriert. Bei D=1 wird zunächst die doppelte Menge (2 oder 3 Punkte) gewählt. Permutationen innerhalb gleicher Gradklassen erlauben, die gewählten Punkte in jeder Gradklasse nach vorne zu schieben. Nur diese Symmetrie wird benutzt; keine Kanonisierung der übrigen Muster. Bei D=0 keinerlei Symmetrie außer der Gradnummerierung. Die ausgegebenen Musterzahlen sind keine Anzahl von Isomorphieklassen.
- Die Doppelmenge wird mit Gewicht 2 in `deg` gesetzt und belegt ihre Punktpaare in `used`. Alle einfachen Mengen werden nach ihrem kleinsten Punkt in `rec`/`pick` erzeugt; für denselben kleinsten Punkt strikt aufsteigend nach Bitmaske. An jedem Schritt müssen die Punktkapazitäten und die noch freien Paare eingehalten werden. Jedes gesuchte Blatt hat eine solche Reihenfolge. Die Restgradschranken sind notwendig: Jeder noch zu füllende Punktinzidenz braucht mindestens einen weiteren noch nicht ausgeschöpften Nachbarn mit freiem Paar, und jede verbleibende einfache Stelle hat 2 oder 3 hohe Punkte.
- `partial_classes` setzt für jede bereits gewählte Stelle und jeden Dreierpunkt die zugehörigen f-Gleichheiten. Das gilt auch bei teilweise gefülltem Punkt; die endgültige Dreiergruppe erzwingt die Gleichheiten schon für die bisherigen Mitglieder. Wird eine Klasse zu groß, kann ihre Größe nicht durch Hinzufügen weiterer Stellen sinken. Kein zulässiges Blatt geht verloren.
- `check` setzt im vollständigen Muster dieselben Gleichheiten, kontrolliert die Grade und die Zahl der niedrigen Stellen. `req` nimmt die kleinste noch ungepaarte niedrige Stelle und verzweigt über alle Partner auf anderer Rohgerade mit disjunkter hoher Menge. Es vereinigt jeweils ihre f-Klassen und verwirft bei Größenüberschreitung. Jedes tatsächliche Matching hat genau eine solche rekursive Wahl. Zusätzliche freiwillige f-Gleichheiten brauchen nicht betrachtet zu werden, weil sie eine zu große erzwungene Klasse nicht auftrennen können. Ein Blatt wird schon bei einem gültigen Matching als Überlebender gezählt; die Zähler sind somit keine Anzahl aller denkbaren Matchings.

Alle 68 ausgewiesenen Profile enden mit `complete` (50) oder `rank-budget` (18). Nur folgende Profile erreichen `check` nach dem monotonen Dreierklassenfilter:

| H | D | M | p | Gradprofil | Muster | gültige Matchings |
|---:|---:|---:|---:|---|---:|---:|
| 6 | 0 | 10 | 4 | 334444 | 6 | 0 |
| 6 | 1 | 10 | 4 | 334444 | 10 | 0 |
| 7 | 1 | 11 | 5 | 3333344 | 12 | 0 |
| 8 | 1 | 11 | 3 | 33333444 | 180 | 0 |
| Summe | | | | | 208 | 0 |

Alle übrigen vollständig durchlaufenen Profile haben bereits `patterns=0`. Insbesondere H=9 ist vollständig erfasst. Kein Survivor. Der gewünschte Ausschluss ist damit unter den Eingängen aus §2 erreicht.

**Arbeitsweg und Abweichung vom ersten Vorschlag:** Die erste Erweiterung des alten Programms enumerierte h-Matchings und zusätzlich eine mögliche dreielementige h-Klasse; ein früher Lauf mit kurzem Zeitlimit ließ zwei H=9-Profile offen. Mit monotonem Dreierklassenfilter war der erweiterte Lauf vollständig leer. Da in diesem Lauf kein einziges Muster bis zur h-/Viererprüfung gelangte, habe ich das Programm nochmals erheblich vereinfacht und die h-Suche ganz entfernt. Ein erster vereinfachter Lauf ohne Symmetriereduktion der Doppelmenge ließ einen Zeitlimit-Zweig; der abschließende Lauf mit der oben begründeten Gradklassen-Symmetrie der Doppelmenge ist vollständig. Nur dieser letzte, schwächere, vollständig abgeschlossene Lauf ist der hier beanspruchte rechnerische Beleg. Die explorativen Zwischenläufe tragen keine eigenständige Ausschlussbehauptung.

## 7. Reichweite, Gegenlesung und nächster Angriff

| Teilchart | Befund |
|---|---|
| Regulärer reiner Dreipunktchart ohne Sondergeraden | übernommener Ausschluss Z |
| Genau eine einfache Sondergerade, (9,0), K₀=0 | übernommener Ausschluss E |
| Genau zwei einfache Sondergeraden, (9,0), K₀=0 | neuer bedingter Ausschluss §§3–6 |
| Weitere einfache Sondergeraden | dieselbe konditionale Argumentation, siehe unten |
| Mehrfach belegte Sondergerade, K₀≠0, nichtreguläre Punkte, größere oder nichtreine Träger | offen |
| Haushalt (8,1) außerhalb der nachgewiesenen Eingänge | offen |
| A₁₀ und B₁₀ in Charakteristik 2 | offen |

**Zusatz (Prosa, konditional):** In §§3–6 wird die genaue Zahl zwei der Sondergeraden nur zur Beschreibung der dreielementigen h-Klasse verwendet. Bei mehr einfachen Sondergeraden kann eine h-Klasse aus drei Sondergeraden bestehen; dann haben deren Stellen keine gemeinsamen markierten Punkte, weil P_* unmarkiert ist. Eine aktive Doppelpaarung erfordert daher weiterhin eine gewöhnliche Mitte und genau zwei Sonderblätter in ihrer h-Klasse. Der Beweis von D1–D3 benutzt nur, dass sämtliche Doppelgruppen gewöhnlich sind und zwei verschiedene Sondergeraden sich ausschließlich in P_* treffen. Die fünf offenen Punkte bleiben verschieden. T1, T2, T3 und (B) ändern sich nicht. Somit gilt der kombinatorische Ausschluss unter denselben Eingängen sogar ohne obere Schranke an die Zahl einfacher Sondergeraden. Ebenso hängt der Beweis nur an der Existenz eines gemeinsamen zweidimensionalen Z7-Raumes und den reinen Dreipunkt-/Rahmeneingängen, nicht unmittelbar an D=0. Die Übertragung auf (8,1) ist deshalb ein konkreter Prüfauftrag: Liegen alle diese Eingänge auch in jedem entsprechenden Sonderchart vor? Hier wird das nicht unterstellt.

**Empfohlene unabhängige Gegenlesung (Claude):**

1. D1–D3: Vor allem die Aussage U_L=ker κ(P) auch bei nicht gemeinsam markierten Punkten auf L, die Anwendung der binären Teilbarkeit am Basispunkt und die exakte Dimensionssumme der Doppelvereinigungen. Ist jeder benutzte Punkt regulär und ist Z2 verfügbar?
2. §4: M=9,10 mit Restgruppen und Kapazitätsrechnung; M=11 insbesondere der vierte Kubikfaktor. Prüfen, dass ein Nicht-C-Doppel in einer offenen Vierergruppe den Rang-zwei-Fall von (C) tatsächlich erzwingt.
3. §5: Wiederherstellung von T3, disjunkte hohe Masken von Paarpartnern, gleicher hoher Maskensatz beider aktiven Doppelstellen. Prüfen, dass hohe Gruppen wirklich mit verschiedenen vollen Blockpunkten identifiziert werden dürfen.
4. Unabhängiger Nachbau von (B) + Packung von 2-/3-Mengen + Dreierklassen + Matching, gern in anderer Sprache, ohne den Generator zu übernehmen. Keine h-Klassensuche erforderlich. Vergleich der vier nichtleeren Parameterprofile und vollständige Leere, nicht notwendigerweise derselben Symmetriezähler.
5. Danach Chart-Überdeckung: Sondergeraden mit mehrfacher Belegung; nichtreguläre Punkte; Trägergröße ≥4 und unrein; K₀≠0; Haushalt (8,1). Insbesondere den Grad-/Faserhebel für K₀≠0 aus Z §4 prüfen, wenn Sondergeraden zugelassen werden. Für Charakteristik 2 getrennt an der globalen gemischten Relationsstruktur arbeiten.

**Einordnung:** Der neue Ausschluss ist ein lokal begrenzter, aber mathematisch substanzieller Schritt: Das lokale Beispiel S bleibt korrekt, doch seine globale Fortsetzung scheitert. Allgemeine Steigungsrekorde helfen m=10 aktuell nicht; die gemeinsame globale Z7-Kopplung ist ein konkreter Hebel. Der ursprünglich vorgeschlagene Test auf zwei aktive Doppelgruppen ist durch den geometrischen Ausschluss D1–D3 überflüssig geworden. Die vollständige Lösung von m=10 bleibt offen. Kein Statuswechsel, kein Repo-Eingriff.

## 8. Dokumentation der längeren ersten Chat-Beweisroute für M=11 (nicht benötigt)

In der ersten Antwort wurde §4.5 noch ohne den neuen vierten Kubikfaktor in zwei Teilfälle zerlegt. Zur vollständigen Übergabe der Überlegungen folgt die entsprechende Argumentation; für den endgültigen Beweis genügt §4.5. Eingänge: Regeln §4.2, b=2 oder 3, zwei zusätzliche C-Stellen auf derselben Rohgeraden, h verschieden. Alle Aussagen beziehen sich auf aktive Eigengruppen, nicht auf eine bloße Zählung verschiedener Punkte.

**b=2:** Elf Restinzidenzen und mindestens sieben Restdimensionen erzwingen drei Dreiergruppen und eine Zweiergruppe (11=3+3+3+2). Die zwei zusätzlichen C-Stellen haben je noch eine Markierung; keine kann eine Restdreiergruppe bilden (nur zwei zusätzliche C-Stellen) oder eine Restzweiergruppe (ihre h sind verschieden). Sie müssen ihre dritte Markierung an zwei verschiedenen offenen Vierergruppen besitzen; gemeinsam würden sie dort mit der Originalstelle eine unzulässige 3+1-Verteilung der f-Klassen bilden. Betrachte die sechs Nicht-C-Stellen. Für eine Klasse mit s Stellen, t Restdreiergruppen, p Restpaargruppen, o offenen Viererinzidenzen gilt 3s=3t+2p+o, 0≤o≤3. Für die Klasse der einzigen Restpaargruppe gilt p=1, also o=1, s=t+1. Bei t=0 oder 1 fehlen Stellen für das Paar bzw. die Dreiergruppe. t=2,s=3 würde zweimal dieselbe Dreiermenge erzwingen. t=3,s=4 verlangt drei Dreiermengen auf vier Stellen. Wiederholte Dreiermengen sind unmöglich (drei Stellen auf gleicher Rohgerade). Verschiedene Dreiermengen auf vier Stellen schneiden sich in zwei Stellen; drei solche Mengen erzwingen über zwei verschiedene gemeinsame Paare mindestens drei Stellen auf derselben Rohgeraden. Widerspruch.

**b=3:** Beide zusätzlichen C-Stellen haben keine Restmarkierungen. Es bleiben zwei offene Vierergruppen, jede mit drei verschiedenen Nicht-C-Klassen, und zwölf Restinzidenzen mit mindestens sieben Restdimensionen. Die möglichen Restprofile sind (3,3,3,3), (3,3,2,2,2) und (3,3,4,2).

- Vier Dreiergruppen: je Nicht-C-Klasse 3s=3t+o, o≤2; daher o=0, obwohl sechs offene Nicht-C-Inzidenzen nötig sind.
- Zwei Dreier- und drei Paargruppen: die sechs Nicht-C-Stellen sind alle genau einmal in einer Restpaargruppe (eine Nicht-C-Stelle kann keine zwei Paarorte haben, da im ursprünglichen Zwei-Sondergeraden-Chart die einzige dreielementige h-Klasse bereits die Originalklasse ist). Je Klasse s=2p und 4p=3t+o, 0≤o≤2. p=1 liefert t=1,o=1, also eine Dreiergruppe auf nur zwei Stellen. Jede beteiligte Klasse müsste mindestens zwei Paargruppen enthalten, sodass bei insgesamt drei Paargruppen alle drei in derselben Klasse liegen müssten. Diese hätte sechs Stellen, T2 erlaubt höchstens fünf.
- Zwei Dreiergruppen, eine Vierer- und eine Paargruppe: je Klasse 3s=3t+2p+k+o, wobei k die Multiplizität in der Restvierergruppe bezeichnet und o≤2. Eine Klasse ohne Beteiligung an der Restpaar- oder Restvierergruppe hat o=0. Wäre die Restvierergruppe f-monochromatisch, könnten an den offenen Vierergruppen höchstens zwei verschiedene Nicht-C-Klassen vorkommen, obwohl je drei nötig sind. Also gilt die Komplementärregel (C). Eine Klasse mit k=1,p=0 hat o=2 und s=t+1, t≤2; t=1,2 wären eine Dreiergruppe auf zwei bzw. zwei Dreiergruppen auf drei Stellen. Sie besteht daher aus einer einzigen Stelle, die beide offenen Viererpunkte markiert. Eine Klasse mit k=2,p=0 hat o=1,s=t+1, und t=0,1,2 sind sämtlich unmöglich. Bei vier verschiedenen Klassen in der Restvierergruppe sind mindestens drei nicht an der Restpaargruppe beteiligt; ihre drei Einzelstellen markieren beide offenen Punkte und liegen deshalb auf derselben Rohgeraden. Unmöglich. Bei einer Zweierklasse und zwei Einzelklassen muss die Zweierklasse an der Restpaargruppe beteiligt sein, die beiden Einzelstellen markieren also beide offenen Punkte. Nach (C) haben diese beiden Stellen dieselbe h-Richtung, obwohl sie auf derselben Rohgeraden liegen. Θ-Widerspruch. Zwei Zweierklassen können nicht auftreten, da beide an der einzigen Restpaargruppe beteiligt sein müssten. Eine 3+1-Verteilung ist bei Rang-zwei-W-Bild unmöglich, weil sie drei gleiche komplementäre h am selben Punkt erzwingen würde.

Diese erste Route wird hier nicht als zusätzlicher unabhängiger Beweis gewertet. Der kurze geometrische Ausschluss §4.5 ist robuster und trägt auch in der allgemeineren konditionalen Fassung mit beliebig vielen einfachen Sondergeraden.

## Anhang A — vollständiger Code des entscheidenden Schlusslaufs

Dateiname bei Wiederholung: `a10_special_relaxed.cpp`. Der Inzidenzgenerator basiert auf Z Anhang A; Änderungen: H≤9, monotoner Klassenfilter, nur noch notwendiges Paarmatching, keine h-/Viererregel, keine Kanonisierung außer der Gradklassen-Symmetrie der Doppelmenge. Keine Gleitkomma-Rechnung. Zeitlimit nur als Abbruchgrenze; jeder `TIME LIMIT` wäre ausdrücklich nicht als Ausschluss zu werten.

```cpp
#include <bits/stdc++.h>
using namespace std; using U=uint64_t; using V=vector<int>; 
int H,M,D,P,A,goal[9],deg[9],msk[11],rid[11],at[9],bidx[9][9];
int pc(int m){return __builtin_popcount((unsigned)m);} int bit(int m){return __builtin_ctz((unsigned)m);} V elems(int m){V v;while(m){int p=bit(m);m^=1<<p;v.push_back(p);}return v;}
struct DS{int p[11];DS(){iota(p,p+11,0);}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int a,int b){p[root(a)]=root(b);}};
vector<pair<int,int>> R;U calls,patterns,tests,survivors;bool halt=false;chrono::steady_clock::time_point deadline;
bool clockcheck(){if(chrono::steady_clock::now()>=deadline)halt=true;return halt;}
bool valid(DS const&d,int n){int cnt[11]={};for(int w=0;w<n;w++)if(++cnt[d.root(w)]>M-6)return false;return true;}
// Deliberate relaxation: no h-classes, no four-group minor conditions.
// A low slot must have a partner with disjoint high masks on a different line.
// The two f-functionals are proportional. A perfect matching is necessary.
bool req(int avail,DS d){if(!valid(d,M))return false;if(!avail){++tests;return true;}int a=bit(avail);avail^=1<<a;for(int b:elems(avail))if(rid[a]!=rid[b]&&!(msk[a]&msk[b])){DS e=d;e.join(a,b);if(req(avail^(1<<b),e))return true;}return false;}
void check(){++patterns;int w=0;fill(at,at+H,0);for(int i=0;i<(int)R.size();i++)for(int j=0;j<R[i].second;j++){msk[w]=R[i].first;rid[w]=i;for(int p:elems(msk[w]))at[p]|=1<<w;++w;}assert(w==M);DS d;for(int p=0;p<H;p++){V v=elems(at[p]);assert((int)v.size()==goal[p]);if(v.size()==3){d.join(v[0],v[1]);d.join(v[0],v[2]);}}assert(valid(d,M));int low=0;for(int w=0;w<M;w++)if(pc(msk[w])==2)low|=1<<w;assert(pc(low)==2*P);if(req(low,d)){++survivors;if(survivors<=5){cout<<"SURVIVOR masks=";for(auto [m,k]:R)cout<<m<<"x"<<k<<",";cout<<"\n"<<flush;}}}
U edge(int a,int b){return 1ULL<<bidx[a][b];} U edges(int m){U x=0;V v=elems(m);for(int a:v)for(int b:v)if(a<b)x|=edge(a,b);return x;}
void rec(int p,int rem,U used);
void pick(int p,int rem,U used,int left,int minmask){if(halt)return;if(!left){rec(p+1,rem,used);return;}if(rem<left)return;int vmask=0;for(int q=p+1;q<H;q++)if(deg[q]<goal[q]&&!(used&edge(p,q)))vmask|=1<<q;if(pc(vmask)<left)return;for(int a:elems(vmask)){int mask=(1<<p)|(1<<a);if(mask>=minmask){U e=edge(p,a);++deg[p];++deg[a];R.push_back({mask,1});pick(p,rem-1,used|e,left-1,mask+1);R.pop_back();--deg[p];--deg[a];if(halt)return;}for(int b:elems(vmask))if(b>a&&!(used&edge(a,b))){int mask=(1<<p)|(1<<a)|(1<<b);if(mask<minmask)continue;U e=edge(p,a)|edge(p,b)|edge(a,b);++deg[p];++deg[a];++deg[b];R.push_back({mask,1});pick(p,rem-1,used|e,left-1,mask+1);R.pop_back();--deg[p];--deg[a];--deg[b];if(halt)return;}}}
bool partial_classes(){DS d;int first[9];fill(first,first+H,-1);int w=0;for(auto [mask,mul]:R)for(int j=0;j<mul;j++,w++)for(int p:elems(mask))if(goal[p]==3){if(first[p]<0)first[p]=w;else d.join(first[p],w);}int cnt[11]={};for(int i=0;i<w;i++)if(++cnt[d.root(i)]>M-6)return false;return true;}
void rec(int p,int rem,U used){if(halt)return;if((++calls&16383)==0&&clockcheck())return;if(!partial_classes())return;if(p==H){if(!rem)check();return;}int deficit=0;for(int a=p;a<H;a++){int need=goal[a]-deg[a],free=0;for(int b=p;b<H;b++)if(a!=b&&deg[b]<goal[b]&&!(used&edge(a,b)))++free;if(need<0||need>free)return;deficit+=need;}if(deficit<2*rem||deficit>3*rem)return;pick(p,rem,used,goal[p]-deg[p],0);}
int main(int argc,char**argv){H=atoi(argv[1]);D=atoi(argv[2]);int seconds=atoi(argv[3]);int ix=0;for(int a=0;a<H;a++)for(int b=a+1;b<H;b++)bidx[a][b]=bidx[b][a]=ix++;for(M=9;M<=11;M++)for(P=0;P<=min(M/2,19-2*H);P++){A=3*M-2*P;if(A<3*H||A>4*H)continue;if(2*H+P+3*(11-M)<19){cout<<"H="<<H<<" D="<<D<<" M="<<M<<" P="<<P<<" result=rank-budget\n";continue;}deadline=chrono::steady_clock::now()+chrono::seconds(seconds);halt=false;for(int p=0;p<H;p++)goal[p]=p<4*H-A?3:4;patterns=tests=survivors=calls=0;fill(deg,deg+H,0);if(!D){R.clear();rec(0,M,0);}else for(int dm=0;dm<(1<<H);dm++)if(pc(dm)>=2&&pc(dm)<=3){bool ok=true; for(int a=0;a<H;a++)for(int b=a+1;b<H;b++)if(goal[a]==goal[b] && ((dm>>a)&1)==0 && ((dm>>b)&1)==1)ok=false; if(!ok)continue;fill(deg,deg+H,0);for(int p:elems(dm))deg[p]+=2;R={{dm,2}};rec(0,M-2,edges(dm));if(halt)break;}cout<<"H="<<H<<" D="<<D<<" M="<<M<<" P="<<P<<" goal=";for(int p=0;p<H;p++)cout<<goal[p];cout<<" patterns="<<patterns<<" valid_matchings="<<tests<<" survivors="<<survivors<<" result="<<(halt?"TIME LIMIT":"complete")<<"\n"<<flush;}}
```

Ausgeführte Befehle (bis auf Verzeichnispfade für temporäre Dateien):

```sh
g++ -O3 -std=c++17 a10_special_relaxed.cpp -o a10_special_relaxed
mkdir -p a10logs_decisive
for h in 5 6 7 8 9; do
  for d in 0 1; do
    ./a10_special_relaxed "$h" "$d" 20 > "a10logs_decisive/$h-$d.log" &
  done
done
wait
cat a10logs_decisive/*.log
```

## Anhang B — unveränderte Rohausgabe aller zehn abschließenden Aufrufe

Die folgenden Zeilen stammen aus den tatsächlich geschriebenen Logdateien des Schlusslaufs, in lexikographischer Dateireihenfolge. Keine Kürzung oder Korrektur der Ausgabe.

```text
H=5 D=0 M=9 P=4 goal=34444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=5 D=0 M=10 P=5 result=rank-budget
H=5 D=1 M=9 P=4 goal=34444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=5 D=1 M=10 P=5 result=rank-budget
H=6 D=0 M=9 P=2 goal=344444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=0 M=9 P=3 goal=333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=0 M=9 P=4 goal=333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=0 M=10 P=3 result=rank-budget
H=6 D=0 M=10 P=4 goal=334444 patterns=6 valid_matchings=0 survivors=0 result=complete
H=6 D=0 M=10 P=5 goal=333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=0 M=11 P=5 result=rank-budget
H=6 D=1 M=9 P=2 goal=344444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=1 M=9 P=3 goal=333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=1 M=9 P=4 goal=333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=1 M=10 P=3 result=rank-budget
H=6 D=1 M=10 P=4 goal=334444 patterns=10 valid_matchings=0 survivors=0 result=complete
H=6 D=1 M=10 P=5 goal=333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=6 D=1 M=11 P=5 result=rank-budget
H=7 D=0 M=9 P=0 goal=3444444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=9 P=1 goal=3334444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=9 P=2 goal=3333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=9 P=3 goal=3333333 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=10 P=1 result=rank-budget
H=7 D=0 M=10 P=2 goal=3344444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=10 P=3 goal=3333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=10 P=4 goal=3333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=0 M=11 P=3 result=rank-budget
H=7 D=0 M=11 P=4 result=rank-budget
H=7 D=0 M=11 P=5 goal=3333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=9 P=0 goal=3444444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=9 P=1 goal=3334444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=9 P=2 goal=3333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=9 P=3 goal=3333333 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=10 P=1 result=rank-budget
H=7 D=1 M=10 P=2 goal=3344444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=10 P=3 goal=3333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=10 P=4 goal=3333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=7 D=1 M=11 P=3 result=rank-budget
H=7 D=1 M=11 P=4 result=rank-budget
H=7 D=1 M=11 P=5 goal=3333344 patterns=12 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=9 P=0 goal=33333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=9 P=1 goal=33333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=10 P=0 goal=33444444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=10 P=1 goal=33334444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=10 P=2 goal=33333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=10 P=3 goal=33333333 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=0 M=11 P=1 result=rank-budget
H=8 D=0 M=11 P=2 result=rank-budget
H=8 D=0 M=11 P=3 goal=33333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=9 P=0 goal=33333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=9 P=1 goal=33333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=10 P=0 goal=33444444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=10 P=1 goal=33334444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=10 P=2 goal=33333344 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=10 P=3 goal=33333333 patterns=0 valid_matchings=0 survivors=0 result=complete
H=8 D=1 M=11 P=1 result=rank-budget
H=8 D=1 M=11 P=2 result=rank-budget
H=8 D=1 M=11 P=3 goal=33333444 patterns=180 valid_matchings=0 survivors=0 result=complete
H=9 D=0 M=9 P=0 goal=333333333 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=0 M=10 P=0 goal=333333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=0 M=10 P=1 goal=333333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=0 M=11 P=0 result=rank-budget
H=9 D=0 M=11 P=1 goal=333334444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=1 M=9 P=0 goal=333333333 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=1 M=10 P=0 goal=333333444 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=1 M=10 P=1 goal=333333334 patterns=0 valid_matchings=0 survivors=0 result=complete
H=9 D=1 M=11 P=0 result=rank-budget
H=9 D=1 M=11 P=1 goal=333334444 patterns=0 valid_matchings=0 survivors=0 result=complete
```
