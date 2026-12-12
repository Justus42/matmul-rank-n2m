Außerhalb der Stufen, ungeprüft, kein Status.

# **Gegenlesung der Sätze K und L**

**übernommen (Quelle)** — Gelesener Commit: `725981353507761eeea0fd9e035dd78ac55ae69a`.

Lesebasis:

- [fable-schranke-14.md, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/725981353507761eeea0fd9e035dd78ac55ae69a/erkundung/steigung-fuenf/pappus/claude/fable-schranke-14.md?utm_source=chatgpt.com)
- [fable-eine-relation.md, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/725981353507761eeea0fd9e035dd78ac55ae69a/erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md?utm_source=chatgpt.com)
- [chatgpt-gegenlesung-eine-relation.md](https://github.com/Justus42/matmul-rank-n2m/blob/725981353507761eeea0fd9e035dd78ac55ae69a/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-eine-relation.md?utm_source=chatgpt.com)

## **0. Ergebnis**

| Satz                                         | Urteil                  | Wesentlicher Befund                                                                                     |
| -------------------------------------------- | ----------------------- | ------------------------------------------------------------------------------------------------------- |
| K – Minimalabstand ≥ 8                       | **trägt mit Reparatur** | Verlustformeln präzisieren, Unabhängigkeitsaussage einschränken und UP-Fälle vervollständigen.          |
| L – Bei \\(e=2\\) gilt \\(\ell\ge14\\) in 𝔐 | **trägt mit Reparatur** | Würfelargument bei \\(\ell=12\\) ergänzen; im letzten Fall bei \\(\ell=13\\) fehlt ein möglicher Zweig. |

**hergeleitet (Prosa)** — Ich finde keinen strukturellen Einbruch der beiden Beweisansätze. Es gibt allerdings mehrere Aussagen, die in der vorliegenden Form falsch oder unzureichend begründet sind. Die erforderlichen Reparaturen bleiben innerhalb von Fables Argumentation und benötigen keine zusätzliche geometrische Strukturannahme.

Die Abbruchregel bei Satz K greift deshalb nicht.

## **1. Eingaben: F1 bis F4 und V1 bis V3**

### **F1 – Notwendigkeit von B1**

**hergeleitet (Prosa) — trägt.**

Wenn die lokalen Tensoren nicht den vollständigen Raum

\\[ V_c\otimes x_c^\perp \\]

aufspannen, existiert eine nichttriviale lokale Hebung \\(Z_c\\), die sämtliche Geradenbedingungen am Punkt \\(c\\) erfüllt.

Setzt man die Hebung an allen übrigen Punkten null, entsteht eine zulässige Flexfamilie.

Wäre sie global induziert, müsste für jeden Term durch \\(c\\) das Bild seiner Gewichtsspalte gleichzeitig in den beiden eindimensionalen Räumen der anderen Eckpunkte liegen. Diese sind verschieden. Ihr Schnitt ist null.

Somit verschwindet die globale Abbildung auf sämtlichen Spalten durch \\(c\\), also auf \\(V_c\\). Das widerspricht der Wahl von \\(Z_c\\).

Die Notwendigkeit von B1 ist damit korrekt begründet.

Auch die drei Folgerungen in F1 tragen:

- \\(\deg(c)\ge 2r_c\\).
- Ein Rang-1-Punkt benötigt mindestens zwei verschiedene Geraden.
- Nach Quotientieren eines Rang-2-Punkts durch eine Gewichtsrichtung müssen die verbleibenden Terme mindestens zwei Geradenrichtungen aufspannen.

Die dritte Folgerung ist insbesondere für die spätere Schnittargumentation wichtig.

### **F2 – Paarlemma**

**hergeleitet (Prosa) — trägt.**

Eine lineare Abhängigkeit zwischen den Gewichtsspalten der Terme durch zwei gemeinsame Punkte liefert nach Normierung der Geradenkoordinaten unmittelbar eine Schlupfform mit entgegengesetzten Koeffizienten an diesen beiden Punkten.

Da im ursprünglichen Block

\\[ s(\Omega)=x(\Omega)+\sigma_f(\Omega)=0 \\]

gilt, ist das ausgeschlossen.

F2 berücksichtigt gerade die in der früheren Gegenlesung angesprochene Lücke der Paarformel: Abhängige Spalten erzeugen zusätzliche Schlupfformen.

Auch die Sternregel folgt korrekt.

### **F3 und F4**

**übernommen (Quelle) — tragen.**

Die Sätze A und B der vorherigen Gegenlesung liefern im normierten Rahmen sogar die Gleichheit

\\[ s(S)=b(T). \\]

Die in F3 verwendete schwächere Ungleichung genügt.

F4 folgt aus der Spaltenunabhängigkeit innerhalb jedes Punktpaares durch Summation über die Punkte der Nachbarfarbe.

### **V1 – Zwei Terme durch zwei reine Punkte**

**hergeleitet (Prosa) — trägt.**

Entscheidend ist, dass nach dem Hyperebenenschnitt alle überlebenden Gewichtsspalten im globalen eindimensionalen Quotienten ungleich null sind.

An einem reinen Punkt kann deshalb die lokale Restriktion mit diesem globalen Gewicht normiert werden.

Bei zwei gemeinsamen reinen Punkten erhält man die behauptete Schlupfform.

### **V2 – Doppeltripel auf drei reinen Punkten**

**hergeleitet (Prosa) — trägt.**

Die drei möglichen Paarverluste spannen einen zweidimensionalen Schlupfformraum auf. Die dritte Paarform liegt im Spann der beiden anderen.

Der Verlust beträgt tatsächlich zwei.

### **V3 – Mehrfachtripel mit einem unreinen Punkt**

**hergeleitet (Prosa) — trägt mit Präzisierung.**

Sei \\(q\\) der Rang, den die \\(j\\) betrachteten Terme am unreinen Punkt nach dem Schnitt tatsächlich sehen.

Dann beträgt der lokale Verlust

\\[ L\_\tau=2j-q-1. \\]

Für \\(q=2\\) ergibt das Fables Formel

\\[ L\_\tau=2j-3. \\]

Der Restrang zwei des gesamten Punktes impliziert jedoch nicht automatisch, dass jedes einzelne Mehrfachtripel an diesem Punkt ebenfalls Rang zwei sieht.

Bei \\(q=1\\) ist der Verlust größer.

**Erste ungenaue Stelle in §1:** V3 muss als Untergrenze formuliert werden, sofern der am Tripel sichtbare Rang nicht eigens vorausgesetzt wird.

Für die Ausschlussargumente genügt diese Untergrenze vollständig.

### **Unabhängigkeit der Verlustformen**

**hergeleitet (Prosa) — in der angegebenen Allgemeinheit falsch.**

Fable schreibt:

> Formen mit verschiedenen Zweierträgern oder disjunkten Termträgern sind unabhängig.

Der Teil über disjunkte Termträger trägt. Der Teil über verschiedene Zweierträger trägt lediglich für jeweils zwei nichttriviale Formen, nicht für beliebig viele.

Betrachte drei Terme durch dasselbe Paar reiner Punkte. Die normierten Paarformen erfüllen

\\[ \lambda\_{12}+\lambda\_{23}=\lambda\_{13}. \\]

Alle drei besitzen verschiedene Zweierträger, sind aber gemeinsam abhängig.

**Erster eindeutig falscher Schritt in §1:** die pauschale Unabhängigkeitsaussage unmittelbar nach V3.

**Reparatur:** Nur termdisjunkte Verlustgruppen gemeinsam addieren. Zwei einzelne Formen mit verschiedenen exakten Zweierträgern dürfen ebenfalls als unabhängig gezählt werden.

Die tatsächlich benötigten Ausschlüsse in Satz K lassen sich mit dieser eingeschränkten Aussage begründen.

## **2. Satz K – Minimalabstand mindestens acht**

### **2.1 Reduktion auf einen Ein-Gewichts-Teilkern**

**hergeleitet (Prosa) — trägt.**

Die Erweiterung des von den geschnittenen Spalten erzeugten Flats auf Rang \\(e-1\\) ist zulässig, weil die gesamten Gewichtsspalten Rang \\(e\\) besitzen.

Das Komplement wird dabei höchstens kleiner.

Für den resultierenden Teilkern gilt

\\[ e'=1,\qquad b=2|S|-2D'+3. \\]

Wegen der Monotonie von \\(x\\) ist \\(b=s(S)\ge0\\). Da \\(b\\) ungerade ist, folgt

\\[ b\ge1. \\]

Insbesondere gilt

\\[ D'\le |S|+1. \\]

Wichtig ist außerdem, dass B1 beim Übergang zum Teilkern erhalten bleibt: Man projiziert die lokale Spannbedingung auf

\\[ V_c/V_c^T. \\]

Die entfernten Spalten verschwinden im Quotienten, und die verbleibenden Tensoren spannen den benötigten lokalen Raum auf.

Die Anwendung von F1 auf den verkürzten Teilkern ist daher gerechtfertigt, obwohl dieser im Allgemeinen selbst nicht in 𝔐 liegt.

### **2.2 Grundtatsachen über die Restränge**

**hergeleitet (Prosa) — eine Aussage muss eingeschränkt werden.**

Fable behauptet bei Restrang zwei:

> Bei \\(\rho=2\\) liegen sie auf ≥ 2 Geraden, je Gerade mit ≥ 2 restunabhängigen Spalten.

Das folgt aus B1 nicht in dieser Allgemeinheit.

Ein Rang-2-Punkt kann beispielsweise vier verschiedene Geraden mit jeweils nur einem Term besitzen und trotzdem die vollständige lokale Spannbedingung erfüllen.

Die Behauptung gilt jedoch, wenn am Punkt **genau zwei verschiedene Geraden** vorkommen.

Dann zerfällt der zweidimensionale Geradenfaktor entlang dieser beiden Richtungen, und jede Gerade muss für sich den gesamten lokalen Gewichtsquotienten aufspannen.

Diese eingeschränkte Version genügt in den späteren UP-Fällen, weil dort das Diagonalargument beziehungsweise die beiden Punkte einer Nachbarfarbe die Geradenzahl auf zwei beschränkt.

### **2.3 Vollständigkeit der Farbtypen**

**hergeleitet (Prosa) — trägt.**

Für höchstens sieben Terme benötigt jede Farbe mindestens zwei Punkte. Ein Punkt vom Restrang mindestens drei würde zusammen mit einem zweiten Punkt bereits mindestens acht Terme verlangen.

Damit bleiben genau die angegebenen Farbtypen:

| Typ | Restränge   | Gesamtrestrang |
| --- | ----------- | -------------- |
| P2  | \\(1,1\\)   | 2              |
| P3  | \\(1,1,1\\) | 3              |
| UP  | \\(2,1\\)   | 3              |

Zusammen mit der Budgetschranke sind Fables Tabellenzeilen vollständig.

### **2.4 Diagonalargument**

**hergeleitet (Prosa) — trägt.**

Ein Punkt der dritten Farbe sieht ein \\(2\times2\\)-Raster aus den beiden anderen Farben.

Belegen seine Terme zwei Zellen derselben Zeile oder Spalte, liegen die entsprechenden Terme auf derselben geometrischen Geraden.

Eine dritte Rasterzelle würde ebenfalls an eine der ersten beiden anschließen und damit keine zweite Gerade liefern.

Für einen Punkt mit mindestens zwei Geraden bleiben deshalb nur die beiden gegenüberliegenden Rasterzellen einer Diagonale.

Zwei verschiedene Punkte können dieselbe Diagonale nicht benutzen: Sie müssten beide der Schnittpunkt derselben zwei verschiedenen Geraden sein.

Dieses Argument ist unabhängig von der Reinheit der betrachteten Punkte. Es benötigt nur die Zwei-Geraden-Bedingung.

### **2.5 Prüfung sämtlicher Tabellenzeilen**

| \\(\|S\|\\) | Farbtypen             | Gegenlesung                     |
| ----------- | --------------------- | ------------------------------- |
| ≤ 3         | beliebig              | trägt                           |
| 4           | P2³                   | trägt über das Budget           |
| 5–7         | P2³                   | trägt über das Würfelargument   |
| 6           | P3, P2, P2            | trägt über das Diagonalargument |
| 6           | UP, P2, P2            | trägt                           |
| 7           | P3, P2, P2            | trägt                           |
| 7           | UP, P2, P2, Grade 4+3 | trägt                           |
| 7           | UP, P2, P2, Grade 5+2 | trägt                           |
| 7           | P3, P3, P2            | trägt                           |
| 7           | UP, P3, P2            | trägt                           |
| 7           | UP, UP, P2            | trägt mit Reparatur             |

### **2.6 Würfelargument**

**hergeleitet (Prosa) — trägt.**

Bei fünf belegten Würfelecken existieren zwei Kanten mit gemeinsamer Ecke. Die entsprechenden geometrischen Inzidenzen erzwingen die Kollinearität der beteiligten Punkte.

Da jede der drei Farben nur zwei Punkte besitzt, liegen anschließend auch die übrigen benutzten Punkte auf derselben Geraden.

Das widerspricht B1.

Sind höchstens vier verschiedene Tripel belegt, darf der Verlust über die einzelnen Mehrfachtripel addiert werden: Ihre Termträger sind disjunkt.

Damit trägt die Abschätzung

\\[ s(S)\ge2|S|-8>b. \\]

Die falsche allgemeine Unabhängigkeitsaussage aus §1 wird hier nicht benötigt.

### **2.7 Die UP-Zeilen bei sieben Termen**

**hergeleitet (Prosa) — die Fälle UP, P2, P2 tragen.**

Am unreinen Punkt sind durch das Diagonalargument genau zwei Geraden möglich. Die korrigierte Rang-2-Folgerung aus B1 erzwingt mindestens zwei unabhängige Restspalten je Gerade.

Damit sind die angegebenen Verteilungen \\(2+2\\) beziehungsweise \\(3+2\\) gerechtfertigt.

Für die beiden Gradprofile ergibt sich:

| Gradprofil | Mindestverlust | Budget |
| ---------- | -------------- | ------ |
| 4+3        | \\(1+1+2=4\\)  | 3      |
| 5+2        | \\(3+1=4\\)    | 3      |

Alle addierten Verlustgruppen sind termdisjunkt. Beide Ausschlüsse tragen.

**hergeleitet (Prosa) — UP, P3, P2 trägt.**

Die beiden Farben UP und P2 besitzen jeweils zwei Punkte. Deshalb stehen für die drei Punkte der P3-Farbe nur zwei verschiedene Diagonalschnittpunkte zur Verfügung.

Das ist bereits der Widerspruch.

Fables zusätzlicher Absatz über fünf Terme am unreinen Punkt ist nicht erforderlich.

### **2.8 Kritischer Fall UP, UP, P2**

**hergeleitet (Prosa) — trägt mit Reparatur.**

Fables vorliegende Fallunterscheidung ist nicht vollständig begründet. Insbesondere wird bei vier Termen an \\(Z_1\\) die Verteilung \\(3+1\\) nicht ausdrücklich ausgeschlossen.

Die erforderliche Ergänzung ergibt sich aber unmittelbar aus dem vorhandenen Diagonalargument.

Bezeichne die beiden UP-Farben mit \\(U,X\\) und \\(V,Y\\), wobei \\(U,V\\) Restrang zwei haben.

Die beiden Punkte der P2-Farbe müssen verschiedene Diagonalen benutzen. Somit liegen genau vier verschiedene Tripel vor. Ihre Restrangtypen sind:

| Tripeltyp           | Mindestvielfachheit |
| ------------------- | ------------------- |
| Zwei unreine Punkte | 2                   |
| Nur \\(U\\) unrein  | 2                   |
| Nur \\(V\\) unrein  | 2                   |
| Alle Punkte rein    | 1                   |

Die Mindestvielfachheiten folgen aus der korrigierten Zwei-Geraden-Version von B1.

Bei insgesamt sieben Termen müssen sämtliche Mindestvielfachheiten exakt angenommen werden. Damit liegen insbesondere zwei gemischte Doppeltripel mit jeweils genau einem unreinen Punkt vor.

Jedes liefert nach V3 mindestens eine Schlupfform. Ihre Termträger sind disjunkt.

Das überschreitet das Budget eins.

Damit ist auch die nicht ausdrücklich behandelte Verteilung erledigt. Der Beweis benötigt keine zusätzliche Verlustformel für Tripel mit zwei unreinen Punkten.

### **2.9 Urteil zu Satz K**

**hergeleitet (Prosa) — trägt mit Reparatur.**

Die zu korrigierenden Punkte sind:

- V3 als Untergrenze formulieren.
- Die Unabhängigkeit verschiedener Zweierträger nicht pauschal behaupten.
- Die Aussage über zwei unabhängige Restspalten je Gerade auf genau zwei Geraden beschränken.
- Die letzte UP-Zeile anhand der vier Tripeltypen vervollständigen.

Danach trägt die Schlussfolgerung

\\[ \boxed{d\_{\min}(M)\ge8.} \\]

Der Beweis funktioniert auch für \\(e\ge4\\). An keiner entscheidenden Stelle muss die ursprüngliche Gewichtsdimension zwei betragen.

## **3. Satz L – Keine Blöcke mit&#x20;**\\(e=2\\)**&#x20;und&#x20;**\\(\ell\le13\\)

### **3.1 Vollständigkeit der Farbprofile**

**hergeleitet (Prosa) — trägt.**

Aus

\\[ D=\ell+3,\qquad D_i\le\left\lfloor\frac{\ell}{2}\right\rfloor \\]

folgen bis auf Farbvertauschung genau diese Profile:

| \\(\ell\\) | Rangsumme \\(D\\) | Mögliche Farbprofile      |
| ---------- | ----------------- | ------------------------- |
| 9          | 12                | (4,4,4)                   |
| 10         | 13                | (5,5,3), (5,4,4)          |
| 11         | 14                | (5,5,4)                   |
| 12         | 15                | (6,6,3), (6,5,4), (5,5,5) |
| 13         | 16                | (6,6,4), (6,5,5)          |

Es fehlt kein Farbprofil.

Auch die Unterteilung nach Rang-1- und Rang-2-Punkten ist vollständig, soweit die anschließend verwendeten Gradschranken berücksichtigt werden.

### **3.2 Fälle&#x20;**\\(\ell\le11\\)

**hergeleitet (Prosa) — tragen.**

Die Klassenschranke aus Satz K und die Gradschranken aus F1 und F4 liefern die behaupteten Widersprüche.

Bei \\(\ell=10\\) sind die ausschließlich aus Rang-1-Punkten bestehenden Varianten teilweise nicht ausdrücklich genannt. Sie scheitern aber unmittelbar an der Klassenschranke zwei.

Bei \\(\ell=11\\) funktionieren die Sternvereinigungen wie angegeben. Die genannten Untergrenzen für ihre Größen sind teilweise sogar schwächer als die unmittelbar verfügbaren Abschätzungen.

Kein substantieller Fehler.

### **3.3 Die ersten beiden Farbprofile bei&#x20;**\\(\ell=12\\)

**hergeleitet (Prosa) — tragen.**

Bei \\((6,6,3)\\) ist die Existenz eines verbindenden Rang-1-Sterns gewährleistet: Die drei Rang-1-Punkte der kleinen Farbe müssen jeweils vier verschiedene Nachbarpunkte treffen. Eine Farbe mit Rangsumme sechs und mindestens vier Punkten kann nicht ausschließlich aus Rang-2-Punkten bestehen.

Ein Rang-1-Punkt dieser Nachbarfarbe verbindet mindestens zwei der großen Sterne.

Bei \\((6,5,4)\\) tragen die angegebenen Gradabschätzungen ebenfalls. Die erzwungenen Sternvereinigungen überschreiten die erlaubte Klassengröße vier.

### **3.4 Profil&#x20;**\\((5,5,5)\\)**&#x20;bei&#x20;**\\(\ell=12\\)

**hergeleitet (Prosa) — die Unterfälle sind vollständig.**

Die möglichen lokalen Farbtypen sind

\\[ (0,5),\quad(1,3),\quad(2,1). \\]

Die Fälle mit mindestens einer Farbe vom Typ \\((0,5)\\) beziehungsweise mindestens zwei Farben vom Typ \\((1,3)\\) tragen.

Auch der Fall einmal \\((1,3)\\) und zweimal \\((2,1)\\) trägt, benötigt aber eine kleine Ergänzung.

Wenn der Grad-3-Stern \\(A\_\*\\) zusammen mit den beiden Grad-2-Sternen \\(B_3,C_3\\) insgesamt nur vier Terme besitzen soll, müssen \\(B_3\\) und \\(C_3\\) einen gemeinsamen Term **außerhalb** von \\(A\_\*\\) besitzen.

Andernfalls hätte die Vereinigung mindestens fünf Terme.

Genau dieser gemeinsame Term liefert anschließend den von Fable benötigten dritten Term an \\(C_3\\).

Dieselbe Ergänzung gilt bei dreimal \\((2,1)\\), wenn mindestens ein Rang-1-Punkt Grad drei besitzt.

### **3.5 Kritischer Würfelfall: dreimal&#x20;**\\((2,1)\\)**, Grade&#x20;**\\((5,5;2)\\)

**hergeleitet (Prosa) — trägt mit Reparatur.**

Die Behauptung

> Jede Belegung hat entweder drei Terme in einem Punktpaar (F2) oder legt alle Terme eines Punkts auf eine Gerade (F1).

ist im Text nicht ausreichend begründet.

Die erforderlichen Eigenschaften der Belegung folgen allerdings bereits aus Fables Sättigungsargument.

Jeder Rang-2-Punkt vom Grad fünf schöpft die Paarbudgets gegenüber jeder Nachbarfarbe vollständig aus. Daher gilt:

- Jedes Paar von Rang-2-Punkten verschiedener Farbe trägt genau zwei Terme.
- Jeder Rang-2-Punkt trifft den Rang-1-Punkt jeder Nachbarfarbe genau einmal.
- Die drei Rang-1-Punkte besitzen untereinander keine gemeinsamen Terme.
- Es verbleiben sechs reine Kernterme auf den sechs Rang-2-Punkten.
- Jeder Rang-2-Punkt trägt genau drei dieser Kernterme.

Für die behauptete Würfelbarriere sind nun zwei Möglichkeiten zu unterscheiden.

**Fall A: Zwei benachbarte Würfelecken sind belegt.**

Dann liegen die vier beteiligten Punkte auf einer gemeinsamen Geraden.

Da jede Paarprojektion des Kernwürfels alle vier Zellen enthält, müssen auch die beiden übrigen Rang-2-Punkte auf dieser Geraden liegen.

Damit liegen ebenfalls alle Rang-1-Punkte auf ihr, denn jeder ihrer Terme benutzt zwei Rang-2-Punkte.

Das widerspricht B1.

**Fall B: Keine benachbarten Würfelecken sind belegt.**

Wegen der vollständigen Paarprojektionen müssen mindestens vier verschiedene Würfelecken belegt sein. Ohne benachbarte Ecken sind höchstens vier möglich.

Diese vier Ecken bilden eine Paritätsklasse des Würfels.

Die sechs Kernterme erzwingen deshalb zwei doppelt belegte Ecken, sofern F2 eingehalten wird.

Zwei verschiedene Ecken einer solchen Paritätsklasse besitzen aber stets einen gemeinsamen Punkt.

Dieser Punkt hätte mindestens vier Kernterme, obwohl die Sättigung genau drei verlangt.

Widerspruch.

**hergeleitet (Prosa)** — Damit trägt der von Fable behauptete Ausschluss. Der vorliegende Text sollte jedoch die beiden Möglichkeiten ausdrücklich auseinanderhalten.

Dies ist eine Vervollständigung seines Würfelarguments, keine neue Angriffsmethode.

### **3.6 Fälle bei&#x20;**\\(\ell=13\\)**, außer dem letzten**

**hergeleitet (Prosa) — tragen.**

Das Profil \\((6,6,4)\\) wird durch die Gradschranken und die Sternvereinigungen vollständig ausgeschlossen.

Beim Profil \\((6,5,5)\\) tragen auch die Kombinationen:

| Typen der beiden kleinen Farben | Urteil |
| ------------------------------- | ------ |
| Mindestens einmal (0,5)         | trägt  |
| (1,3) und (1,3)                 | trägt  |
| (2,1) und (1,3)                 | trägt  |

Die angegebenen Klassengrößen überschreiten jeweils die durch Satz K erlaubten fünf Terme.

### **3.7 Letzter Fall bei&#x20;**\\(\ell=13\\)**: zweimal&#x20;**\\((2,1)\\)

**hergeleitet (Prosa) — trägt mit Reparatur.**

Bis zu folgender Stelle ist Fables Argument korrekt:

Die beiden Rang-1-Punkte \\(B_3,C_3\\) haben Grad drei und einen gemeinsamen Term. Ihre Sterne vereinigen sich zu einer vollständigen Richtungsklasse \\(\alpha\\) aus fünf Termen.

Die acht übrigen Terme liegen paarweise in den vier Zellen

\\[ (B_i,C_j),\qquad i,j\in\\{1,2\\}. \\]

Das Diagonalargument erzwingt vier Doppeltripel an zwei Punkten \\(P_1,P_2\\) der dritten Farbe.

Wegen F2 besitzen beide Punkte ursprünglichen Rang zwei.

**Der fehlerhafte Schritt folgt unmittelbar danach:**

> \\(D_a=6\\) erzwingt genau zwei weitere Rang-1-Punkte der Richtung \\(\alpha\\), und genau ein \\(P\\) trägt \\(\alpha\\).

Der erste Teil ist korrekt. Der zweite Teil ist nicht begründet.

Die beiden zusätzlichen Rang-1-Punkte benötigen zusammen mindestens vier der fünf \\(\alpha\\)-Terme. Daher kann höchstens einer der Punkte \\(P_1,P_2\\) einen \\(\alpha\\)-Term tragen.

Es ist an dieser Stelle aber nicht ausgeschlossen, dass keiner einen solchen Term trägt.

**Reparatur:** Beide Möglichkeiten in derselben Budgetargumentation berücksichtigen.

| Anzahl der \\(P_i\\) mit \\(\alpha\\)-Term | \\(p\_\alpha\\) | Budget | Mindestverlust |
| ------------------------------------------ | --------------- | ------ | -------------- |
| 0                                          | 8               | 3      | 4              |
| 1                                          | 9               | 5      | 6              |

Im ersten Fall bleiben beide Punkte vom Restrang zwei. Die vier Doppeltripel liefern jeweils mindestens einen Verlust nach V3.

Im zweiten Fall wird einer der Punkte rein. Seine beiden Doppeltripel liefern jeweils zwei Verluste nach V2; die anderen beiden liefern jeweils mindestens einen Verlust nach V3.

In beiden Fällen überschreitet der Mindestverlust das Budget um eins.

Die Verlustgruppen sind termdisjunkt.

**Damit trägt der letzte Ausschluss nach Ergänzung des fehlenden Zweiges.**

## **4. Abschließende Urteile**

**Satz K**

trägt mit Reparatur

\\[ \boxed{d\_{\min}(M)\ge8} \\]

**hergeleitet (Prosa)** — Erster eindeutig falscher Schritt: die allgemeine Unabhängigkeitsaussage nach V3. Hinzu kommen die unbeschränkte Aussage über Rang-2-Punkte und die unvollständige letzte UP-Zeile. Alle lassen sich lokal reparieren.

**Satz L**

trägt mit Reparatur

\\[ \boxed{e=2\implies\ell\ge14} \\]

**hergeleitet (Prosa)** — Die erste ergänzungsbedürftige Sternargumentation liegt bei \\(\ell=12\\), einmal \\((1,3)\\) und zweimal \\((2,1)\\). Die erste substantiell unvollständige Begründung ist das anschließende Würfelargument. Der eindeutig unbegründete Schluss im letzten Fall bei \\(\ell=13\\) lässt sich durch die fehlende Fallunterscheidung reparieren.

## **5. Bedeutung für das Projekt**

**hergeleitet (Prosa)** — Nach Einarbeitung der genannten Reparaturen ist der 64er innerhalb der betrachteten Klasse 𝔐 mit \\(e=2\\), \\(x=0\\) und \\(\sigma_f=0\\) hinsichtlich der Blockbreite optimal.

Besonders wertvoll erscheint mir jedoch Satz K, weil seine Aussage nicht auf \\(e=2\\) beschränkt ist. Der Minimalabstand acht ist damit eine notwendige Strukturbedingung auch für die größeren Gewichtsblöcke.

**offen** — Die Optimalität des 64ers außerhalb dieser Klasse sowie die allgemeine Vermutung \\(\ell\ge7e\\) bleiben unbewiesen. Ebenso entscheidet Satz K allein nicht die Existenz eines Blocks mit \\(e=4,\ell=27\\).

**Gesamturteil:** Beide Sätze sind mathematisch substanziell und nach den angegebenen lokalen Reparaturen tragfähig. Ich würde sie nicht verwerfen, aber die gegenwärtige Fassung vor einer Übernahme korrigieren lassen.

Keine numerische Rechnung, keine Suche, keine Lean-Arbeit und keine Repository-Änderung.