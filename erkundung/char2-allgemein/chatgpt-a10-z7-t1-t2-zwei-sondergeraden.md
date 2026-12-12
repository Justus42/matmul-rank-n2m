Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀: T1 und T2 bei zwei Sondergeraden

**hergeleitet (Prosa)** — Ergebnis: T1 bleibt gültig, auch wenn zwei doppelt besetzte Rohgruppen zugelassen werden und die bisherige Matching-Regel durch zwei einfache Sondergeraden gebrochen wird. Jede nichttriviale Z7-Relation hat mindestens sechs Stellen im Träger. T2 folgt unverändert. Auch die vorgeschlagene Zählung trägt: Bei einer aktiven Doppelpaarung und M = 11 benötigen mindestens zwei ihrer fünf offenen Punkte jeweils drei **weitere aktive Stellen**. Der Beweis verwendet weder T3 noch den alten enumerativen Kernausschluss.

## 1. Lesestand und Eingänge

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, fest vorgegebener Commit `a5496c5f109476f95cb09bcdb898197a7651236e`. Die drei Dateien wurden über diesen Commit abgerufen:

- Z: [chatgpt-a10-z7-kern.md, §§1.1–1.3](https://github.com/Justus42/matmul-rank-n2m/blob/a5496c5f109476f95cb09bcdb898197a7651236e/erkundung/char2-allgemein/chatgpt-a10-z7-kern.md), Blob `436f67d3155df4b47cdb0d9800838afc37ba0568`.
- E: [chatgpt-a10-eine-rohgerade-pstern.md, Z. 85–120](https://github.com/Justus42/matmul-rank-n2m/blob/a5496c5f109476f95cb09bcdb898197a7651236e/erkundung/char2-allgemein/chatgpt-a10-eine-rohgerade-pstern.md#L85-L120), ergänzend §§1–3 zur Klassengrenze, Blob `aa8e8a34886462df88d0a097f89b9b9c8981cdcc`.
- S: [chatgpt-a10-zwei-rohgeraden-pstern.md, insbesondere §§1, 2 und 4](https://github.com/Justus42/matmul-rank-n2m/blob/a5496c5f109476f95cb09bcdb898197a7651236e/erkundung/char2-allgemein/chatgpt-a10-zwei-rohgeraden-pstern.md), Blob `7445885ac5e7afd29c5ddef6c8a261931ffbca2a`.

**übernommen (Quelle)** — Rahmen A₁₀, SC/FE, Charakteristik ≠ 2, (u_Ω, dim D) = (9,0), K₀ = 0, elf Stellen, reguläre reine Dreipunktträger, P_* nicht markiert, zwei einfache Sondergeraden durch P_*. Die Θ-Klassen sind unabhängig. Jede Stelle w hat drei verschiedene markierte Punkte T_w auf ihrer Rohgeraden L_w und eine projektive Richtung [h_w]. Die Z7-Gleichung gilt für jedes μ im gemeinsamen zweidimensionalen Koeffizientenraum W, getrennt nach lokaler Eigengruppe g:

$$\sum_{w\in g}\mu_w c_{P,w}\zeta(P,h_w)=0,\qquad c_{P,w}\ne0.$$

Der Lift in h ist am regulären Punkt injektiv; die lokalen Gruppen liegen in Blöcken der Dimension höchstens zwei. Am Punkt P markieren insgesamt höchstens 2d_P ≤ 4 Stellen (E §1). Auf derselben Rohgeraden können nicht zwei Stellen dieselbe h-Richtung haben (Θ-Unabhängigkeit, E §2 und S §4). Gewöhnliche Rohgruppen haben höchstens zwei Stellen; die beiden Sondergruppen sind einfach.

**hergeleitet (Prosa)** — Terminologie: Eine *Doppelgruppe* bedeutet hier zwei Stellen auf derselben Rohgeraden. Davon verschieden ist die *Doppelpaarung* aus S: drei Stellen auf drei verschiedenen Rohgeraden mit gemeinsamer h-Richtung und zwei Paarorten. Der folgende Beweis gestattet ausdrücklich zwei Doppelgruppen und behandelt die Doppelpaarung separat. Er benötigt keine Behauptung, dass im Sonderchart nur eine Doppelgruppe möglich sei.

## 2. Ersatz für die alte h-Klassengrenze

**hergeleitet (Prosa)** — Für h ≠ 0 ist

$$k_h=X_2(F_1\cdot h)-X_1(F_2\cdot h)$$

eine nichtnullige homogene Kubik (K₀ = 0). Jede Rohgerade einer Stelle mit Richtung [h] ist ein Linearfaktor von k_h, als Polynomidentität aus den binären Rahmengleichungen. Wegen Θ-Unabhängigkeit kommt [h] höchstens einmal auf jeder dieser Geraden vor. Damit enthält jede h-Klasse höchstens drei Stellen.

**hergeleitet (Prosa)** — Besteht eine h-Klasse aus drei Stellen, so ist ihre Kubik bis auf einen Nichtnullskalar das Produkt der drei verschiedenen Geradengleichungen. Mindestens eine Gerade enthält P_*, denn k_h(P_*) = 0. Ist L eine solche Sondergerade, so geben die beiden binären Gleichungen am Basispunkt F_i(P_*)·h = 0 für i = 1,2. Daher liegt k_h im Quadrat des Punktideals (X₁,X₂)² (E §2, S §1). Ein Produkt von drei verschiedenen Geraden mit genau einer Geraden durch P_* hätte dagegen Verschwindungsordnung eins. Folglich enthält eine dreielementige h-Klasse in diesem Chart genau die beiden Sondergeraden L₁,L₂ und eine gewöhnliche Gerade L₀.

**hergeleitet (Prosa)** — L₁ und L₂ treffen einander nur in P_*, das nicht markiert wird. Die beiden Schnittpunkte P₁ = L₀∩L₁ und P₂ = L₀∩L₂ sind verschieden. Zwei markierte Paarorte derselben h-Klasse sind somit nur mit der gewöhnlichen Stelle als Zentrum möglich. Gibt es diese beiden Paarorte, sind die drei Dreipunktträger genau vom Typ

$$T_0=\{P_1,P_2,Q\},\qquad T_1=\{P_1,D_1,E_1\},\qquad T_2=\{P_2,D_2,E_2\}.$$

Die fünf Restpunkte Q,D₁,E₁,D₂,E₂ sind paarweise verschieden und von P₁,P₂ verschieden. Jeder ist von genau einer der drei Stellen markiert. Es gibt keine vierte Stelle derselben h-Klasse.

## 3. T1: Jede einzelne nichttriviale Relation hat mindestens sechs Stellen

**hergeleitet (Prosa)** — Sei μ eine beliebige einzelne Nichtnullrelation, I = {w : μ_w ≠ 0} ihr Träger, s = |I|. Anders als bei der globalen aktiven Menge A werden hier nur die Nichtnullkoeffizienten dieses einen Vektors gezählt. Wir nehmen s ≤ 5 an und führen dies zum Widerspruch. In jeder Eigengruppe muss eine auftretende Trägerstelle mindestens eine weitere Trägerstelle treffen. Sind es genau zwei Trägerstellen in dieser Gruppe, müssen ihre h-Richtungen proportional sein: Zwei nichtproportionale Liftvektoren sind unabhängig, und beide gewichteten Koeffizienten sind nichtnull.

### 3.1 Kein einfach besetzter Träger auf seiner Rohgeraden

**hergeleitet (Prosa)** — Angenommen, jede in I vorkommende Rohgerade trägt mindestens zwei Stellen aus I. Da s ≤ 5 und jede Rohgruppe höchstens zwei Stellen hat, gibt es dann entweder eine oder zwei doppelt besetzte Rohgeraden im Träger. Im ersten Fall kann keine lokale Gleichung an einem markierten Punkt aufgehen: Dort liegen entweder eine einzige Richtung oder zwei unabhängige Richtungen derselben Rohgruppe vor.

**hergeleitet (Prosa)** — Im zweiten Fall wähle eine Stelle auf einer der beiden Rohgeraden und einen ihrer drei markierten Punkte außerhalb der anderen Rohgeraden. Ein solcher Punkt existiert, da zwei verschiedene projektive Geraden höchstens einen Punkt gemeinsam haben. Dort kann die Eigengruppe der gewählten Stelle wiederum nur die eigene Richtung oder zusätzlich die davon unabhängige Richtung der zweiten Stelle derselben Rohgeraden enthalten. Die Z7-Gleichung kann mit ihrem Nichtnullkoeffizienten nicht erfüllt sein. Dieser Widerspruch ersetzt den in Z §1.3 verwendeten Rückgriff auf Lemma D. Insbesondere wird keine Disjunktheit der beiden Doppelvereinigungen benötigt.

### 3.2 Eine Stelle ohne zweite Trägerstelle auf ihrer Rohgeraden

**hergeleitet (Prosa)** — Es gibt also eine Stelle w ∈ I, deren Rohgerade keine weitere Stelle aus I trägt. Jede andere Stelle aus I kann höchstens einen ihrer drei markierten Punkte treffen. Sei p die Zahl der Punkte von w, an denen ihre Eigengruppe genau zwei Trägerstellen enthält. An diesen p Punkten braucht w jeweils wenigstens eine weitere Stelle, an den restlichen 3−p Punkten wenigstens zwei. Alle so gezählten weiteren Stellen sind verschieden. Also

$$s\ge 1+p+2(3-p)=7-p.$$

Jeder Zweiertreffpartner hat dieselbe h-Richtung wie w. Da die h-Klasse höchstens drei Stellen hat und jeder Partner nur einmal treffen kann, ist p ≤ 2. Wäre p ≤ 1, erhielten wir sofort s ≥ 6. Unter s ≤ 5 bleibt zwingend p = 2 und s = 5.

### 3.3 Ausschluss des neuen Grenzfalls s = 5

**hergeleitet (Prosa)** — Die zwei Zweiertreffpartner von w und w selbst sind drei verschiedene Stellen mit gemeinsamer h-Richtung. Nach §2 sind dies w₀,w₁,w₂ mit den zwei Sondergeraden und der gewöhnlichen Geraden; w = w₀. Die fünf Restpunkte sind paarweise verschieden. An jedem dieser Punkte tritt genau eine der drei Stellen auf, mit Nichtnullkoeffizient in μ. Keine weitere Stelle mit dieser h-Richtung existiert. Eine einzige zusätzliche Trägerstelle kann den Rest daher nicht aufheben: Ihre Richtung wäre nichtproportional zur vorhandenen, und die zugehörigen Liftvektoren wären unabhängig. Auch eine Stelle in einer anderen Eigengruppe hilft nicht. Jeder der fünf Punkte verlangt somit mindestens zwei weitere Trägerinzidenzen.

**hergeleitet (Prosa)** — Benötigt werden mindestens 5·2 = 10 weitere Inzidenzen. Da s = 5 ist und drei Stellen schon feststehen, bleiben aber genau zwei Stellen. Diese haben zusammen nur 2·3 = 6 markierte Inzidenzen, selbst wenn sie in einer Doppelgruppe liegen. Widerspruch 10 > 6. Der lokal mögliche Doppel-Paarort aus S lässt sich also nicht mit zwei weiteren Stellen zu einer einzelnen nichttrivialen Z7-Relation schließen.

**hergeleitet (Prosa)** — Damit ist T1 bewiesen:

$$\boxed{|\operatorname{supp}\mu|\ge6\quad(0\ne\mu\in W).}$$

Zusatz innerhalb desselben Arguments: Enthält der Träger einer einzelnen Relation die drei Stellen einer solchen Doppelpaarung, so sind allein zur Versorgung ihrer fünf Restpunkte wenigstens ⌈10/3⌉ = 4 weitere Trägerstellen nötig, also insgesamt mindestens sieben. Dies ist keine Existenzbehauptung.

## 4. T2: Klassenschranke für den gemeinsamen Relationsraum

**hergeleitet (Prosa)** — Setze f_w(μ) = μ_w, A = {w : f_w ≠ 0}, M = |A|. Sei C eine projektive Klasse der nichtnulligen Funktionale f_w auf dem zweidimensionalen W. Wähle 0 ≠ μ auf der gemeinsamen Kerngeraden dieser Klasse. Weil zwei nichtproportionale Funktionale auf einem zweidimensionalen Raum verschiedene Kerngeraden besitzen, gilt exakt supp μ = A\C. T1 ist auf diese einzelne Relation anwendbar, unabhängig davon, welche Doppelgruppen in A oder A\C aktiv sind. Also

$$\boxed{|C|\le M-6.}$$

Insbesondere gilt bei M = 11 die Klassengrenze |C| ≤ 5. Der Beweis von T2 in Z §1.3 muss nicht geändert werden; nur sein Eingang T1 ist oben neu gesichert.

## 5. Prüfung der gewünschten Zählung

**hergeleitet (Prosa)** — Angenommen, die Doppelpaarung ist im gemeinsamen aktiven Raum W vorhanden, d.h. alle drei Funktionale f₀,f₁,f₂ sind nichtnull und an beiden Paarorten befinden sich jeweils genau die beiden bezeichneten aktiven Stellen in der betreffenden Eigengruppe. Aus den zwei funktionalen Gleichungen (S (7)–(8)) folgt [f₀] = [f₁] = [f₂]. Bezeichne ihre gemeinsame Klasse mit C. T2 und M = 11 erlauben höchstens zwei weitere Stellen in C.

**hergeleitet (Prosa)** — An jedem der fünf offenen Punkte ist zunächst eine Stelle der Doppelpaarung vorhanden. Keine weitere Stelle hat ihre h-Richtung; daher braucht der Punkt mindestens zwei weitere aktive Stellen in derselben Eigengruppe. Sind es genau zwei, müssen deren h-Richtungen auch untereinander verschieden sein: Wären sie proportional, aber verschieden von der vorhandenen Richtung, bliebe die vorhandene Richtung unabhängig und könnte nicht aufgehoben werden. Die lokale h-Matrix hat somit drei paarweise nichtproportionale Spalten und Rang zwei. Ihr Kern hat Dimension eins; die Einschränkung von W auf diese drei Koordinaten liegt in diesem Kern und ist nichtnull. Daher sind alle drei Koordinatenfunktionale proportional, genau wie in der Dreierregel von Z §1.2. Hier ist diese Regel neu begründet, ohne die alte globale Zweier-Klassengrenze. Beide Zusatzstellen gehören folglich zu C.

**hergeleitet (Prosa)** — Sei b die Zahl der fünf Punkte, deren betreffende Eigengruppe mit genau zwei weiteren aktiven Stellen versorgt wird. Sie beanspruchen 2b Inzidenzen der höchstens zwei zusätzlichen C-Stellen. Jede solche Stelle markiert insgesamt genau drei Punkte. Somit

$$2b\le 3(|C|-3)\le6,\qquad b\le3.$$

An mindestens 5−b ≥ 2 der fünf Punkte müssen daher mindestens drei weitere aktive Stellen in der betreffenden Eigengruppe vorhanden sein. Wegen der Punktkapazität 2d_P ≤ 4 sind es dort sogar genau drei weitere (vier aktive Stellen insgesamt, und notwendigerweise d_P = 2).

**hergeleitet (Prosa)** — Die vorgeschlagene Schlussfolgerung gilt also in der beabsichtigten stärkeren Lesart: mindestens zwei Punkte benötigen je drei *weitere* aktive Stellen. Insgesamt erfordert die Versorgung der fünf offenen Punkte mindestens 2·3 + 3·2 = 12 zusätzliche Inzidenzen. Dabei werden nur Inzidenzen gezählt, nicht zwölf verschiedene Stellen. Aus der Zählung folgt kein Ausschluss des gesamten Charts.

## 6. Grenze und Abbruch

**offen** — T3 (M ≥ 9 ohne Voraussetzung einer aktiven Doppelpaarung) und der alte globale Kernausschluss werden nicht auf den neuen Chart übertragen. Die alte allgemeine Matching-Regel und insbesondere die Höchstzahl einer Doppelgruppe sind hierfür nicht wiederhergestellt. Das lokale Modell S ist kein globaler Z7-Träger; dieser Bericht beweist nur notwendige Bedingungen für einen solchen. Die Rahmenidentitäten und die regulären Blockbedingungen sind als Quellen-Eingänge übernommen, nicht erneut aus einer 49-Produkte-Zerlegung bewiesen.

**hergeleitet (Prosa)** — Auftrag abgeschlossen: T1 trägt mit der obigen Reparatur, T2 trägt unverändert, die Inzidenzzählung trägt. Keine neue Gesamtaufzählung, keine Suche nach einem 49-Produkte-Verfahren, kein Lean, keine Änderung am Repository. Die einzige erzeugte Datei ist dieser Bericht.
