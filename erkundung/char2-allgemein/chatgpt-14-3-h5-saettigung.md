Außerhalb der Stufen, ungeprüft, kein Status.

# 14.3, H5 bei θ=2: der gesättigte Inaktivraum

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Lesestand:** [1e14f065d5466536f0eee2078507badc312e3a66](https://github.com/Justus42/matmul-rank-n2m/commit/1e14f065d5466536f0eee2078507badc312e3a66), Merge #2116. Nachgerechnet: erster Commit auf main mit dem Auftrag; Branchcommit 10e3519c9ed3ed90af9d6a6eb590251b6d1b85ff, vorheriger main-Stand 7a3343d6b0a45f9a300551b87ea1e26c8e32fad7. Die drei Eingangsregister und die verwendeten eigenen Lemma-/Prüfertexte sind durch Vergleich der Git-Blob-Hashes mit diesem Lesestand identifiziert (ZIP: `ref/repo-blobs.txt`). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle 4 111 gesättigten Auswahlzweige (κ₀=11) verworfen** | hergeleitet, nachgerechnet | die drei Auftragsregister; h=5, k=dim kerℰ∈{0,1}; unter Eingängen |
| u=1: 31 → 0 Masken | hergeleitet, nachgerechnet | ganzer beauftragter Rest, einschließlich k=1 |
| u=0, P=Q: 816 → 240 Masken | hergeleitet, nachgerechnet | die 2 832 gesättigten Zweige fallen; 432 ungesättigte bleiben |
| u=0, P≠Q: 120 → 40 Masken | hergeleitet, nachgerechnet | die 1 248 gesättigten Zweige fallen; 608 ungesättigte bleiben |
| **Sättigung erzwingt β_c=w_c in allen drei Farben** | hergeleitet, nachgerechnet | κ₀=11, h=5, k≤1, Σ(β_c−w_c)≤1; vollständiges Orientierungs- und Rohkernelregister |
| Gesättigter Inaktivrechtsspann hat Breite 12 oder 13 | hergeleitet, nachgerechnet | dieselbe Aufzählung; Quotientenbreite zwei oder eins |
| Die letzten 24 gesättigten Zweige bei u=0, P≠Q, k=1 fallen | hergeleitet, nachgerechnet | echter Breite-eins-Brent-Zeuge vorhanden; d=4 über äußere KV/KM-Projektion, d=5 über alle sieben KM-Bedingungen |
| Endregister: 280 Masken, 1 040 Auswahlzweige | nachgerechnet | **alle κ₀≤10**; unveränderte Originaldaten dieser Zweige |

**Hergeleitet.** Der neue Hebel ist nicht ein größerer Längen-DFS, sondern die Sättigung einer linearen Summenabbildung. Sie legt den gesamten Relationskern in die bereits beobachteten Inaktivgruppen; sämtliche noch freien reinen Rechten sind deshalb global unabhängige Ergänzungen. Eine Aufzählung über die einzige kurze Gruppenrelation liefert dann tatsächlich alle möglichen inaktiven Rohdaten bis auf eine gemeinsame Koordinate. Es zeigt sich eine überraschende Starrheit: Der Überschuss einer Farbe, β_c−w_c=1, ist mit der gesättigten Lage unvereinbar. Das beseitigt sofort u=1. Für die direkten Farben genügt anschließend ein vollständiger Brent-Test auf Breite eins bzw. zwei, bis auf 24 k=1-Zweige. Diese fallen im selben inaktiven Koeffizientenbild durch die sieben Kontraktionen. Keine Faktorliste eines 69ers gefunden; keine Lean-Ausführung. Die ungesättigten Zweige sind nicht neu ausgeschlossen.

## 1. Eingänge und Sättigungslemma

**Übernommen.** Pfade mit Präfix CA meinen `erkundung/char2-allgemein/`. H5=`CA/chatgpt-14-3-h5.md` §§1,3, insbesondere die Klassenformeln, W=X und Satz D; H5NB=`CA/chatgpt-14-3-h5-nichtbinaer.md` §§1–4 (reine Punktdirektheit, KV/KM, h=5, gemeinsamer Verdrehungsraum C, n=r_F=1); H5R=`CA/chatgpt-14-3-h5-nichtbinaer-rest.md` §§1–3,5–6 (Roh-Lift, gemeinsames U, Inaktivraum, die drei Auftragsregister). Der affine Kartenansatz aus H5NB §2.1 wird wieder verwendet. H5R ist laut Auftrag nicht gegengelesen. Die ursprünglichen Eingänge, insbesondere (IH₁₄), Lemma S, K4 und Satz D gemäß H5 §3 (`erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §§2–3), und die im Auftrag genannten Sätze A–H, K, L werden in ihrer bisherigen Form übernommen, nicht pauschal neu behauptet. Hier wird namentlich K4 und D benutzt; die weiteren Sätze gehen über die Eingänge der H5-Kette ein. R₂(14) ist kein Eingang.

**Übernommen.** A=F₂³, X=F₂¹⁴, E=A⊗X. N ist der binäre Koeffizientenspann der Auswertung ℰ:X→A_F⊗M, F=F₂(z), h=dim₂N=5. U=ℰ(X)≤A⊗N, k=dim₂kerℰ∈{0,1}. Die 24 reinen Pfade bilden B=⊕_c B_c im Klassenraum, mit Farb-Punkt-Stücken p⊗W_{c,p}. Die Summe B^E=Σ_c B_c in E ist direkt; in jeder Farbe auch die Summe der *Punkttensoren*. β_c=Σ_p dim W_{c,p}, w_c=dim W_c mit W_c=Σ_p W_{c,p}, Σ_c β_c=24 und Σ_c W_c=X. Der Überschuss β_c−w_c ist null oder eins. Alle gesättigten Eingangszeilen haben Gesamtüberschuss höchstens eins; die genaue Breitenliste wird durch den Prüfer benutzt. Ein Inaktiv-Ω an (p,q,p+q) hat tatsächliche rechte Werte x,y,x+y, in den jeweiligen drei reinen Rechtsgruppen; sein Bild lautet

    ℰ(x)=p⊗ν, ℰ(y)=q⊗ν, ℰ(x+y)=(p+q)⊗ν.

**Übernommen.** K4: Die Kreuzklassen q⊗x modulo B^E sämtlicher inaktiver Ω sind unabhängig (insbesondere ist kein rechter Endpunkt null). Satz D: Der Code aller gruppennulligen Ω-Relationen hat Abstand mindestens neun. Lemma S liefert f_j≤2j−1 für 1≤j≤11, f₁₂≤22, f₁₃≤24. Die Anzahl aller Ω ist 17+u; bei κ₀=11 sind daher genau 6+u aktiv. Eingänge n=1 und C=⟨γ,z'γ⟩⊂N mit z'=ε₁/ε₀ stammen aus H5NB/H5R, nicht aus einer angenommenen Binarität des generischen H. Im Farbcode wird C durch die drei Skalen γ₀=γ, γ₁=z'γ, γ₂=γ+z'γ dargestellt. `k` bezeichnet überall den Auswertungskern, nicht κ₀.

**Hergeleitet (Sättigungslemma S*).** Setze

    G=⊕_{c,p} W_{c,p},  s:G→X, s((v_{c,p}))=Σ v_{c,p}, J=ker s.

Dies ist die äußere direkte Summe von Rechtsgruppen; die Tensorinjektivität liefert dim G=24 und W=X liefert dim J=10. Ein inaktives Ω liefert ein Gruppentupel g_i∈J (genau drei Gruppeneinträge). Sei T:F₂¹¹→J, e_i↦g_i. Nach D hat ker T Mindestgewicht neun. Zwei unabhängige Codewörter würden einen zweidimensionalen binären Code der Länge elf mit Mindestgewicht neun liefern, was wegen 9+⌈9/2⌉=14 (oder Summation der drei Gewichte) unmöglich ist. Also dim ker T≤1. Wegen dim J=10 gilt Gleichheit und T ist surjektiv. Es gibt genau eine nichtnullige Relation, ihr Träger hat m=9,10 oder 11.

**Hergeleitet.** Definiere die tatsächlich beobachteten Inaktivgruppen

    G_in=⊕_{c,p} W^in_{c,p}, W^in_{c,p}=span der inaktiven Rechten in dieser Gruppe,
    X_in=s(G_in), b=dim G_in, j=dim X_in,
    b_c=Σ_p dim W^in_{c,p}, v_c=dim Σ_p W^in_{c,p}.

Da sämtliche g_i∈G_in und sie J erzeugen, ist J⊂G_in. Damit b−j=10. Ergänze jede beobachtete Gruppe zur ganzen reinen Gruppe. Die insgesamt 24−b neuen Basisrechte werden unter s zu einer Basis von X/X_in: Jede Relation modulo X_in wäre wegen J⊂G_in bereits eine Relation im beobachteten Teil, also kann kein Ergänzungskoeffizient ungleich null sein. Insbesondere

    β_c−w_c = b_c−v_c (alle c),      24−b=14−j.                 (1)

Das ist eine Gleichheit, keine obere Abschätzung. Die neuen reinen Pfade können über alle Farben gleichzeitig in unabhängigen rechten Quotientenkoordinaten dargestellt werden, **auch wenn k=1**. Insbesondere setzt dieser Schluss keine Injektivität von ℰ voraus.

**Hergeleitet.** Die Paarprojektion T_p:g↦(Σ_p g_{0,p}, Σ_p g_{1,p}) hat auf J den Kern Σ_c ker(s|_{G_c}), denn die dritte Farbsumme ist die Summe der ersten beiden. Da die 11 g_i den ganzen J erzeugen, ist der tatsächliche Paar-Rang

    rank{(x_i,y_i)} = 10−Σ_c(β_c−w_c)=10−Σ_c(b_c−v_c).        (2)

Somit Rang neun bei Gesamtüberschuss eins, Rang zehn bei Überschuss null. Zudem liegt B_in mit b unabhängigen reinen Klassen in V∩(A⊗X_in)^3. Wäre j≤10, gäbe b=j+10>2j−1 den Lemma-S-Widerspruch. Daher j≥11. Diese rohe Untergrenze geht **vor** der Koeffizientenprojektion ein. Sie darf insbesondere nicht durch j_img≥11 bei k=1 ersetzt werden.

## 2. Ansatz 1: exakte Orientierung, Koeffizientenquotient und Rohkernel

### 2.1 Die einzige Gruppenrelation als universeller Rohraum

**Hergeleitet.** Nummeriere die elf Inaktiven so, dass die einzige Relation Träger 1,…,m hat. Aus dem Geradenargument von H5 §3 (D) folgt: Mindestens sechs verschiedene Fano-Geraden werden im Träger getroffen. In keiner benutzten Farb-Punkt-Gruppe darf der Träger nur eine Stelle besitzen. Sonst wäre deren rechter Wert null, gegen K4. Für m=9,10,11 werden daher zunächst die Linienmultimengen mit mindestens sechs Linien gesammelt, bis auf die 168 gleichzeitig auf allen Punkten wirkenden GL₃(F₂)-Karten. Auf jeder Linie gibt es sechs Farborientierungen. Gleiche Linienvorkommen werden nach gleichbleibender Permutationsordnung sortiert. Alle übrigen Orientierungen werden verarbeitet; eine Rekursion verwirft nur, wenn die verbliebenen Linienvorkommen an einem Punkt nicht mehr zur Beseitigung der dortigen Einzelgruppen ausreichen.

**Hergeleitet.** Für eine solche Orientierung im Relationsträger mit m Stellen starte im freien binären Raum mit 2m Formalsymbolen a_i,b_i. Setze g_{c,p}=Σ_i rechte Formalsymbole in Gruppe (c,p), mit Rechten a_i, b_i, a_i+b_i je nach Farbe. Quotientiere nach dem Spann dieser g_{c,p}. Die tatsächlichen rechten Werte sind ein linearer Lift aus diesem Quotienten. Erzeuge darin die 3m Endpunkttensoren und reduziere die m Kreuztensoren q_i⊗a_i modulo ihrem Spann. Falls der Kreuzrang <m ist, kann ein tatsächlicher Lift die entsprechende lineare Identität niemals reparieren; K4 widerspricht. Diese erste Aufzählung benutzt allein die Rohrelation, noch nicht ℰ. Alle 2m Formalkoordinaten werden beibehalten, auch wenn am Ende k=1 vorliegt.

**Nachgerechnet.** Vollständige erste Orientierungsauswertung (`relations.cpp`), daneben die unabhängige Rechnung `independent.py --full` mit dem ganzen Raum A⊗R und den hinzugefügten Relationstensoren (kein vorheriges Rechtsquotientieren):

| Gewicht m | Orientierungen ohne Einzelgruppe (Linienmultimengen bis GL) | voller roher Kreuzrang | volle Träger bis zusätzlich Farbe/GL | Ergänzungen auf 11, bis Stabilisator |
|---:|---:|---:|---:|---:|
|9|1 698|6|1|170|
|10|20 082|36|4|103|
|11|100 650|186|21|21|
|Summe|122 430|228|26|294|

**Hergeleitet.** Der zweite Symmetrieschritt normiert gleichzeitig die orientierten Dreier (alle GL₃(F₂) und alle sechs Farbpermutationen). Der Relationsträger bleibt markiert. Zu einem kanonischen Träger werden die 42 orientierten linken Matrizen der 11−m übrigen Stellen mit Wiederholung zugelassen, modulo dem exakten Stabilisator des Trägers. Multiplizität bleibt erhalten; insbesondere werden nicht fälschlich alle Ω auf verschiedene linke Matrizen eingeschränkt. Die Farbreihenfolgen werden erst beim Registerabgleich wieder vollständig eingesetzt. Keine Auswahl aktiver Schlüssel in dieser Stufe getroffen.

### 2.2 Koeffizientenquotient und sämtliche Hebungen bei k=1

**Hergeleitet.** Zu jeder erweiterten Orientierung (elf Stellen) bilde außerdem einen freien Koeffizientenraum mit elf Symbolen ν_i. Die gruppennullige Relation fordert für jede (c,p) im Träger Σν_i=0, denn p⊗ν ist für p≠0 injektiv. Quotientiere die elf Symbole nach diesen Gleichungen; seine Dimension sei d₀. Jede tatsächliche Wahl der inaktiven Koeffizienten ist eine lineare Abbildung dieses formalen Raums nach N, also durch ihren Kern und eine Einbettung des Quotienten bestimmt. Alle binären Kernteilräume werden vollständig über eine Stufenform aufgezählt. Den Quotienten der Dimension d≤5 verwenden wir als Koordinate des tatsächlich beobachteten Koeffizientenspanns N_in. Ein späterer Einbettungstest muss N_in und C relativ zueinander setzen, hier werden nur inaktive Daten bis auf linearen Koeffizientenbasiswechsel bearbeitet. Die Bedingung ν_i≠0 ist notwendig auch bei k=1: Bei ν_i=0 würden beide Endpunkte im eindimensionalen Auswertungskern liegen, also wäre einer der drei rechten Werte null.

**Hergeleitet.** Sei R der formale **rohe** Rechtsquotient aus §2.1 nach Ergänzung auf elf Stellen (22 freie Formalsymbole, dieselben Gruppengleichungen auf dem Relationsträger; die außerhalb liegenden vier bzw. zwei Symbole sind frei). Er trägt die durch ν_i festgelegte lineare Bildabbildung

    L:R→A⊗N_in,  a_i↦p_i⊗ν_i, b_i↦q_i⊗ν_i.

Die Gruppenrelationen stellen sicher, dass sie wohldefiniert ist. Für k=0 sind die Rohdaten eindeutig diese Bilder. Für k=1 wähle eine globale lineare Sektion auf im L, normiere die Kernelbits an einer Basis des Bildes auf null. Auf ker L bleibt ein beliebiger linearer Funktionalwert nach F₂. Das ergibt genau 2^{dim ker L} mögliche Hebungen. Die Nullabbildung ist ebenfalls erlaubt (kerℰ kann außerhalb des beobachteten Rechts liegen). Dies ist keine Verkürzung auf k=0: Die nichtnulligen Funktionale werden einzeln erzeugt. Eine andere Sektion entfernt genau die Anteile, die mit L faktorisieren; sie ändert keine rohe Dimension, Relation oder K4. `kernelmaps` konstruiert dafür Bildbasis und Kernbasis durch einen gemeinsamen Eliminator, und wertet die Funktionale auf beiden tatsächlichen Formalrechten jeder Stelle aus.

**Hergeleitet.** Alle Modelle werden anschließend auf demselben rohen Koordinatenraum geprüft:

1. Rang der elf tatsächlichen Gruppentupel genau zehn, kein Nullendpunkt. (Die aufgezwungene Relation ist dann die einzige.)
2. b−j=10, 11≤j≤14, b≤24. Der rohe Auswertungskernlift kann j gegenüber dem Bildrang um eins vergrößern; die billige Vorprüfung benutzt nur j_img+k≥11.
3. f₁≤1: keine gemeinsame nichtnullige Rechte in zwei verschiedenen Farb-Punkt-Gruppen; die Direktheit aller reinen Punkttensoren in E.
4. K4: Die elf rohen Kreuztensoren haben Rang elf modulo den **beobachteten** reinen Endpunkttensoren. (Notwendig, weil der spätere ganze reine Spann noch größer ist.)
5. Formel (2) für die tatsächlichen Rechtspaare und der tatsächliche Farbüberschuss ≤1 insgesamt, insbesondere (1) beim späteren Registerabgleich.

Keine dieser Bedingungen behauptet die Existenz einer ganzen Faktorliste; sie prüft die tatsächlichen elf Inaktivwerte erschöpfend hinsichtlich dieser notwendigen Bedingungen. Kein Limit. Die Bedingung j≤14 in Schritt 2 ist der rohe, nicht der projizierte Dimensionstopf. Die gesamte Freiheitslücke der inaktiven Daten wird gerade durch §2.2 geschlossen; nicht die früheren projizierten Kandidatenlisten von H5R §5 verwendet.

### 2.3 Resultat des Inaktivtests

**Nachgerechnet.** Alle 294 Orientierungen mit sämtlichen Koeffizientenkernen und Rohkernel-Lifts (`saturation.py`) ergeben folgende verbleibenden notwendigen Modelle; gebündelt über alle drei Gewichte, Farbgrößen hier sortiert. Ein Modell kann mehrfach in der Liste erscheinen (die Liste ist keine Behauptung über die Zahl von Isomorphieklassen).

| k | d=dim N_in | j=dim X_in | sortierte b_c | Modelle |
|---:|---:|---:|---|---:|
|0|4|12|(6,8,8)|54|
|0|4|12|(7,7,8)|132|
|0|5|13|(7,8,8)|246|
|1|4|12|(6,8,8)|252|
|1|4|12|(7,7,8)|1 031|
|1|4|13|(7,8,8)|1 544|
|1|5|13|(7,8,8)|246|
|Summe||||3 505|

**Nachgerechnet.** **In allen 3 505 Modellen ist (b₀−v₀,b₁−v₁,b₂−v₂)=(0,0,0)**, und die elf Rechtspaare haben Rang zehn. Das gilt auch in der nichttrivialen k=1-Hebung, darunter Modelle, in denen die Kernelbits wirklich vorkommen. Für alle 3 505 Datensätze prüft `independent.py` mit einem anderen Eliminator sämtliche 2¹¹ gruppierten Relationen direkt; einzige Nichtnullrelation ist der vorgegebene Träger. Geprüft werden auch b−j=10, beide exakten Ränge und alle Farbüberschüsse. Die Orientierungsauswertung wurde zusätzlich vollständig mit expliziten Relationstensoren nachgerechnet, siehe Tabelle §2.1. Die Modelle selbst stehen in `ref/inactive.jsonl`.

**Hergeleitet (Sättigungsfolgen).** Unter den Eingängen (insbesondere Gesamtüberschuss höchstens eins) gilt damit bei κ₀=11 stets β_c=w_c für alle Farben, j∈{12,13}, und höchstens zwei reinen Pfade müssen ergänzt werden. Alle 31 u=1-Masken im Auftrag haben Σw_c=23, also fallen sie bereits hier; k=0 und k=1 wurden getrennt erhoben, nicht vermischt. Bei u=0 fallen durch den Abgleich von b_c, β_c−w_c und allen Farbreihenfolgen 624 der gesättigten gleichen und 1 056 der gesättigten verschiedenen Punktzweige. Es bleiben für den zweiten Ansatz die 2 208 direkten gleichpunktigen Zweige und 192 direkte verschiedenpunktige Zweige. Die Farben werden anhand der **geordneten** b_c betrachtet, nicht durchwegs sortiert.

## 3. Ansatz 2: vollständiger roher Breite-eins-/Breite-zwei-Quotient

**Hergeleitet.** Nun u=0. Sei Z=X/X_in, d_q=dim Z=14−j∈{1,2}. Nach (1) sind die Bilder der 24−b fehlenden reinen Basiswerte gerade eine Basis von Z, mit festgelegter Farbe (aus β_c−b_c), noch freien linken Punkten p_*. Daher genügt eine Aufzählung der sieben Punkte je fehlendem reinem Basiswert; bei zwei Werten derselben Farbe darf man die beiden Reihenfolgen vertauschen. Keine Wahl oder Bindung von ℰ auf Z nötig; insbesondere ist der folgende Test auch für k=1 exakt als **notwendiger Quotiententest**. Die elf inaktiven Ω verschwinden im Quotienten ganz. Alle anderen reinen Produkte reduzieren sich auf die Paare über diese Basiswerte.

**Hergeleitet.** Schreibe zwei linke und zwei rechte Vektorkomponenten (p,q;x,y), der Produktvektor ist

    [p⊗x, p⊗y, q⊗x, q⊗y].

Die Brent-Ausgabediagonale ist τ(t)=[0,t,t,0]. Die Klassenabbildung Π=(p⊗x, q⊗y, (p+q)⊗(x+y)) hat ker Π=τ(E). Für einen reinen Pfad p⊗v in Farbe c wähle die beiden folgenden Produkte (alle im Produktspann, da Π und τ die beiden Urbilder festlegen):

| c | erster (p',q';x',y') | zweiter |
|---|---|---|
|0|(p,0;v,v)|(p,p;v,0)|
|1|(0,p;v,v)|(p,p;0,v)|
|2|(p,0;0,v)|(0,p;v,0)|

**Hergeleitet.** Bezeichne die nativen drei Paket-Rechte in Z durch r₀,r₁,r₂ (am P), die zwei sichtbaren Einzel-Y-Rechte durch z₀,z₁ (am Q; z₂=0 als fehlendes Label). Das Paket und das Einzel-Y lassen sich darstellen durch die vier Produkte

    (0,P; r₁+r₂,r₁), (P,0; r₀,r₀+r₂),
    (P,P; r₀,r₁),     (Q,Q; z₀,z₁).

Begründung: In der nichtfehlenden Farbe eines Paket-Y ist dessen Klasse das jeweilige Label, also unterscheidet sich sein rechter Wert vom gewählten nativen Vertreter nur um einen reinen Gruppenwert am selben P. Diesen Anteil kann man mit dem entsprechenden der beiden angeführten Paarprodukte abziehen; die drei Y-Repräsentanten werden damit gemeinsam gewählt, ohne den Produktspann zu ändern. Dasselbe gilt für das Einzel-Y. Das ist die in H5 §1 verwendete native Klassenwahl. Es wird hier kein zusätzlicher Rang der projizierten Y verlangt; tatsächlich können sie im Quotienten null sein.

**Hergeleitet.** Für jeden aktiven Schlüssel (p,q,p+q;t₀,t₁,t₂) muss im Quotienten je Farbe c gelten:

    l_c⊗v_c + [t_c & 1] P⊗r_c + [t_c & 2] Q⊗z_c ∈ B_c^quot,  (3)

mit v=(x,y,x+y). In Z gehört jede Koordinatenbasisrichtung genau einer reinen Farb-Punkt-Gruppe. Deshalb ist (3) koordinatenweise unabhängig: pro Koordinate fünf freie native Bits; für jeden aktiven Schlüssel werden alle vier Paare (x_bit,y_bit) getestet. Ist eine Lösung vorhanden, ist sie pro Schlüssel eindeutig. Die Differenz zweier Lösungen wäre in zwei disjunkten reinen Farb-Rechtsgruppen und der Summenbedingung; da die einzelne Koordinate nur einer Farbe angehört, müssen dann beide Bits null sein. Die Koordinatenmodelle werden für Breite zwei vollständig miteinander kombiniert, ohne einen gemeinsamen Vertreter vorzeitig festzulegen. Die gegebenen rechten Quotienttypen ts verlangen zusätzlich eine Obergrenze für den Rang der beiden nativen Rechten außerhalb der reinen Farbe; eine Projektion kann diesen Rang nur verkleinern. Der Code verlangt an dieser Stelle nur diese notwendige Obergrenze, nicht mehr.

**Hergeleitet.** Der ganze inaktive Rechtsraum nimmt im Kern der Produktprojektion mindestens 3j+b Dimensionen ein: die τ(A⊗X_in)-Dimension 3j und die b unabhängigen reinen Klassen, auf denen Π injektiv ist. Die hypothetische Produktspann-Dimension 69 fordert daher für die projizierten Produkte

    rank Produktspann in Z ≤69−3j−b= 11 (j=12), 7 (j=13).

Zugleich muss der volle Ausgabekern τ(A⊗Z) in diesem Spann liegen. Der Code bildet direkt die vier Tensorblöcke der beiden Paarprodukte je Restbasiswert, der vier Y-Produkte und der sechs aktiven Ω; beide Bedingungen werden exakt geprüft. Das ist ein Brent-**Spann**test, kein bloßer Test der Klasse Π. Eine Formalfolge in (3) darf nicht allein als Faktorliste gelesen werden.

**Nachgerechnet.** `quotient.py`: alle geordneten inaktiven b_c-Typen, die von §2 erlaubt sind, und alle sich daraus ergebenden Quotienten über Breite eins und zwei. Für u=0, P=Q werden alle 2 208 verbleibenden gesättigten Zweige verworfen (554 208 konkrete Quotientenmodelle verletzt am Brent-Spann). Für u=0, P≠Q fallen weitere 168 gesättigte Zweige (42 012 solche Brent-Verwerfungen), es bleiben genau 24. Diese Zahlen sind Kandidatenprüfungen, keine verschiedenen vollständigen Faktorisierungen. Die 24 enthalten sämtlich k=1. Die 24 echten Quotientenzeugen wurden zusätzlich durch einen zweiten Produktvektorcode mit direkter äußerer Multiplikation der linken und rechten Matrixeinträge und vollständiger XOR-Spannmenge geprüft (`independent.py`). Alle haben Breite eins, Spannrang sechs und enthalten tatsächlich die drei Brent-Zielvektoren. Es wäre falsch, sie bereits jetzt auszuschließen. Die Aufzählung sämtlicher ihrer Quotientenzeugen in §4 zählt genau einen je Zweig, nicht bloß den ersten gefundenen.

## 4. Ansatz 3: die 24 echten Breite-eins-Zeugen, gemeinsamer Fünferraum

**Nachgerechnet.** Die 24 Zweige haben B=w=(7,9,8) bzw. (9,7,8). Inaktiv b hat entsprechend (7,8,8) bzw. (8,7,8), j=13; die einzige neue reine Rechtrichtung liegt in der Neunerfarbe. Die Quotienten bei P=1,Q=2 haben je den nativen skalaren Paket- und Einzel-Y-Wert eins in der Siebenerfarbe, null in den übrigen. Der zusätzliche reine Punkt p_* liegt außerhalb von ⟨P,Q⟩. Beispiel Originalzeile 322 (Schlüssel 14,15,59,104,127,190): p_*=4 in Farbe 1, r=(1,0,0), z=(1,0,0), aktive Rechtspaare (1,1),(0,0),(1,1),(1,1),(0,0),(0,0). Der Quotient hat Rang sechs. Alle Originalzeilen und Schlüssel stehen in `ref/outer-witnesses.jsonl`. Keine Aussonderung aufgrund des binären k=0-Wegs.

### 4.1 Inaktivkoeffizientenspann d=4: die äußere Kontraktion

**Hergeleitet.** Für k=1, j=13, d=dim N_in=4 ist ℰ(X_in)=A⊗N_in: Der rohe Rang 13 verliert höchstens eins, im vierdimensionalen Koeffizientenspann Platz für genau zwölf Bilddimensionen. Also kerℰ⊂X_in. Das ganze U hat Dimension 13 und ist von der Form

    U=A⊗N_in + ⟨p_*⊗η⟩, η∉N_in.

Im eindimensionalen Koeffizientenquotienten N/N_in entspricht ℰ eines tatsächlichen Rechten x daher exakt dem Quotientenbit x̄ mal p_*; dies wird ausdrücklich nicht für d=5 angenommen. Die Projektion auf diesen Koeffizientenquotienten beschränkt sich auf C=⟨γ,z'γ⟩ als eine der vier binären Linearformen ℓ:C→F₂ (einschließlich null). Die aktive KV-Gleichung auf einem Schlüssel (p,q) wird somit

    p ν̄ + ℓ(ε₀N_b)=p_* x̄,
    q ν̄ + ℓ(ε₁N_b)=p_* ȳ.

Hier wirkt ℓ auf den Koeffizientenanteil des binären A-Tensors; die beiden Fehlerwerte werden nach H5NB aus demselben wirklichen Schlüssel berechnet. Der Test zählt beide Möglichkeiten ν̄∈F₂, nicht zwei unabhängige ν-Werte. Außerdem verlangt KM für jedes f mit f(p_*)=1: A⊗f(U)⊆U+Δ_f; projiziert nach N/N_in also

    span(p_*, (id⊗ℓ)Δ_f)=A.                                   (4)

Der Grund ist f(U)=N für solche f. Die Δ_f werden mit der tatsächlichen Schlüsselmultimenge aus KV (die jeweils einzige innere Farbe) neu berechnet. Form (4) benutzt den gemeinsamen tatsächlichen Rechtsquotienten, nicht eine getrennte Wahl für jede Ebene.

**Nachgerechnet.** `outer.py` enumeriert erneut **alle** Breite-eins-Quotientenzeugen der 24 Zweige; bei jedem die vier ℓ und die KV/KM-Bedingungen. Insgesamt exakt 24 Quotientenzeugen, keiner mit (4) und KV verträglich. Somit d=4 in allen 24 Zweigen verworfen. Referenz `outer.jsonl` und `outer.out`.

### 4.2 Inaktivkoeffizientenspann d=5: tatsächliche Farbhüllen und sieben KM-Quotienten

**Hergeleitet / nachgerechnet.** Bei d=5, j=13, k=1 zeigen die 246 betreffenden Inaktivmodelle von §2: der ganze beobachtete Rechtsspann hat Bildrang 13, alle Rohkernelbits in der dortigen Eichung null. Dieser Befund wird in `load_models` explizit geprüft. Damit ist kerℰ nicht in X_in, sondern außerhalb (kein Schluss aus d allein). U=ℰ(X_in) ist bereits durch die inaktiven Daten festgelegt. In den zwei nicht ergänzten Farben sind sämtliche reinen Bildgruppen genau die beobachteten. In der Neunerfarbe ist genau **eine** reine Rechtrichtung zu ergänzen, bei p_*. In der folgenden notwendigen Prüfung wird deren Bildgruppe sogar auf ganz N erweitert. Das ist großzügiger als eine einzige Zusatzrichtung, also sicher für einen Ausschluss. Die anderen 20 Gruppen bleiben unverändert. Das rohe Quotientenbit wird nicht mit dem Bildkoeffizienten identifiziert wie in §4.1.

**Hergeleitet.** Sei L_{c,p} der von den nativen und den tatsächlich ausgewählten aktiven Labels am p erzeugte Labelraum. Die linearen Relationen R_L=ker(⊕_p L_{c,p}→F₂^{δ_c}) haben in H5NB die affine Rechtekarte v_p. Die gewichteten Keilwerte in Farbe c sind fest vorgegebene binäre A-Werte mal γ_c. Zu einer Relation t=(t_p) wähle die feste affine Skalarkarte a_p∈A mit p∧a_p gleich dem skalaren Keil des Labels t_p. Die sieben Werte aller Lösungen im gemeinsamen N lauten

    v_p=a_p⊗γ_c + p⊗α, α∈N.                                 (5)

Denn eine affine Karte in A⊗N mit verschwindendem Keil an allen sieben Punkten unterscheidet sich von null genau durch p↦p⊗α (H5NB §2.1; hier auf einer binären Basis von N angewandt). Bei t_p=0 ist a_p entweder null oder p. Dann muss α bzw. α+γ_c in der dortigen reinen Koeffizientengruppe liegen. Für die p mit a_p=0 und t_p=0 bilde den Schnitt I₀ der bekannten Gruppen; analog I₁ bei a_p=p. Notwendig γ_c∈I₀+I₁. Für jede Relation werden anschließend zusätzlich **alle sieben v_p∈U** geprüft, mit derselben α für diese Relation. Die notwendige Prüfung erlaubt unterschiedliche α zwischen verschiedenen Relationen (die zusätzliche Linearität von α über R_L wird nicht verlangt); das kann nur Modelle hinzufügen. Alle nichtnulligen Relationen werden ausgewertet.

**Hergeleitet.** Die drei Mengen möglicher γ_c müssen von **einem** Paar unabhängiger γ₀,γ₁∈N mit γ₂=γ₀+γ₁ getroffen werden. In diesem Schritt wird kein separater Koeffizientenbasiswechsel pro Farbe zugelassen. An diesem selben Paar werden alle aktiven KV-Paare und die sieben KM-Bedingungen geprüft. In dem bereits fixierten U von Kodimension zwei kann man diese linear in dessen Quotienten Q_U=(A⊗N)/U ausdrücken. Für ein aktives Paar bedeutet KV notwendige Lösbarkeit der zwei Gleichungen

    ([p⊗ν],[q⊗ν])=([ε₀N_b],[ε₁N_b]) ∈ Q_U².

Die zugelassenen Paare γ₀,γ₁ werden ferner auf **jede** Bedingung

    (A⊗f(U)+U)/U ⊆ (Δ_f+U)/U                                (6)

geprüft, nicht nur auf Gesamtrang oder unabhängige Paarmöglichkeiten. Der Code hält linke Orientierung, Bildrechte U und alle 21 Gruppen über diesen Bedingungen fest. Da die inaktiven Koeffizienten N aufspannen, reicht ihre Koordinate als Koordinate von N. Die relative Lage von C wird durch sämtliche 31·30 geordneten unabhängigen Paare erfasst, kein F-Gradfilter. Bei k=1 wird hier nur das Bild getestet, aber erst **nach** dem erschöpfenden rohen Inaktivtest. Die vorherige Rohkernelaufrichtung ist nicht verloren gegangen.

**Nachgerechnet.** Von den 246 d=5-,k=1-Datensätzen sind 242 verschiedene Tupel (geordnete b_c, 21 projizierte Koeffizientengruppen, U) nach Entfernung exakt gleicher Daten vorhanden. Beide Farbpermutationen bzw. alle sechs, soweit zur geordneten b_c-Vorgabe passend, und sämtliche 168 linke GL-Karten werden wieder eingesetzt. Der Code dedupliziert identische Zustände; für jeden der 24 Zweige werden 81 312 verschiedene orientierte Zustände geprüft. Die 24 Originalzweige werden diesmal **alle einzeln** getestet, nicht bloß sechs Schlüsselorbitvertreter. Im Ergebnis:

| Stufe §4.2 | Zustände (über 24 Zweige) |
|---|---:|
| orientierte Modelle | 1 951 488 |
| verworfen durch gemeinsamen Farbpure-Filter (5) | 1 753 488 |
| bestehen Farbpure- und Bildfilter (5) | 198 000 |
| davon verworfen durch aktive KV-Prüfung alleine | 0 |
| davon verworfen durch die sieben gemeinsamen KM-Bedingungen (6) | 198 000 |
| Rest | 0 |

`five.py`, `five.out`, `five.jsonl` und `five-models.jsonl`. Dies ist der Schluss im letzten d=5-Zweig. Die 24 Quotientenzeugen von §3 waren echte notwendige Modelle, sind aber nicht in das gemeinsame Auswertungsbild hebbar. Kein Limit.

**Nachgerechnet (unabhängiger KM-Kontrollzeuge).** `ref/five-control.json` enthält das tatsächliche erste geordnete Modell, das (5) besteht. Seine erlaubte geordnete Koeffizientenwahl ist (γ₀,γ₁)=(17,1) in Bitkoordinaten von N=F₂⁵, mit U-Basis

    (16384,8200,4096,2048,1024,528,256,128,64,32,4,2,1).

Die unabhängige Rechnung expandiert U und U+Δ_f als konkrete XOR-Mengen und prüft sämtliche 32 ν je aktivem Schlüssel. Alle aktiven Einzelpaare sind kompatibel, aber für f=1,2,3,4,6,7 fehlt jeweils der Tensor 1⊗8 in U+Δ_f, während 8∈f(U). Damit ist der Verlust durch Weglassen von (6) an einem wirklichen Zwischendatensatz demonstriert. Die Prüferentscheidung hängt nicht bloß an einer falsch normierten Bitposition oder an einer Schätzung der Rangbudgets.

## 5. Endregister und genaue Grenze

**Nachgerechnet.** Der Registervergleich ist über die ursprünglichen Indizes und die ganzen Auswahlzweige geführt (`final.py`). Die 24 späten Zweige müssen zugleich in `outer.jsonl` und `five.jsonl` als leer erscheinen. Der Prüfer kontrolliert, dass **kein ungesättigter Zweig** fehlt oder geändert wurde. Tafel:

| Register | Eingangs-Masken | Eingangs-Zweige | κ₀=11 verworfen | ganze Masken verworfen | Restmasken | Restzweige |
|---|---:|---:|---:|---:|---:|---:|
| u=1 |31|31|31|31|0|0|
| u=0, P=Q |816|3 264|2 832|576|240|432|
| u=0, P≠Q |120|1 856|1 248|80|40|608|
| Gesamt |967|5 151|4 111|687|280|1 040|

**Nachgerechnet.** Bei P=Q haben alle verbleibenden 432 Zweige k=0, κ₀=10. Bei P≠Q ist die genaue Aufteilung:

| k | κ₀=8 | κ₀=9 | κ₀=10 |
|---:|---:|---:|---:|
|0|4|48|260|
|1|4|48|244|

Endregister `ref/final-u1-0.jsonl` (leer), `ref/final-u0-1.jsonl`, `ref/final-u0-0.jsonl`. Die `ref/rest-u*.jsonl` sind dagegen nur die Zwischenregister nach §3. Bisherige Maske und tatsächliche Auswahlzweige, h,k und Modellparameter stehen unverändert in den Endregistern. Die 280 Masken sind kein vollständig realisierbarer Kandidatensatz, sondern die hier **nicht beauftragten ungesättigten** Zweige aus H5R.

**Hergeleitet.** Warum der Schluss nicht blind auf κ₀=10 übergeht: Die Gruppentupel können Rang neun oder zehn haben. Eine vorhandene Gruppenrelation vom Gewicht neun oder zehn ist erlaubt, aber ihr Spann muss dann nicht den ganzen J treffen. Es fehlt genau die Inklusion J⊂G_in bzw. ein gemeinsamer Ersatz für die verlorene Sättigungsdimension. Dann folgt b−j=10 nicht, Ergänzungsrechte können neue Relationen erzeugen, der Überschuss β_c−w_c muss nicht im beobachteten Teil entstehen. Insbesondere darf der günstige Breite-eins-/Breite-zwei-Quotient nicht als Werkzeug mit denselben unabhängigen reinen Basisrichtungen übernommen werden.

**Vermutet (gezielter Wiedereinstieg, nicht ausgearbeitet).** Der nächste enge Rangzweig ist κ₀=10 bei P=Q: 432 Zweige, alle k=0. Zuerst Rang zehn (J trotzdem erzeugt, aber kein Relationswort) gegen Rang neun (eine fehlende Gruppenrichtung) trennen. Im zweiten Fall die eine fehlende Relation gemeinsam mit dem Zusatzpreis der reinen Farbhüllen führen. Die jetzige Farbdirektheit kann dort nicht als Eingang dienen. Die 1040 ungesättigten Zweige wurden entsprechend der Auftragsgrenze nicht weiter bearbeitet.

## 6. Prüfer und Gegenproben

**Nachgerechnet.** ZIP mit POSIX-`run.sh`, allen benutzten Programmen, den drei unveränderten Eingängen, Referenzregistern und direkten Zählausgaben. Der vollständige Lauf arbeitet in einem temporären Verzeichnis und vergleicht **alle** erzeugten Referenzdateien byteweise. Er ist mit `PYTHONSAFEPATH=1 sh run.sh` ausgeführt; Vollständiger Lauf im frischen temporären Verzeichnis: **128.90 Sekunden, Rückgabecode 0**, alle Referenzen bytegleich (`ref/replay.time`, `ref/replay.out`). Keine Kopie von CLAUDE.md oder fremden Berichten. Die gelesenen Repo-Pfade sind mit Blob-Hashes festgehalten. Kein Netz, keine Lean-Installation nötig. Keine schwachen Zufallsfilter, keine stillen Suchgrenzen.

**Nachgerechnet. Gegenproben.** (1) Die absichtlich falsche Behauptung „kein inaktives Gruppensystem mit Rang zehn“ scheitert an einem tatsächlich erhaltenen Inaktivmodell aus §2 (voller Kreuzrang elf). `independent.py --false` muss Rückgabecode 1 und den festgelegten Marker liefern. `run.sh` prüft beides. Damit demonstrieren wir, dass gerade **nicht** der gesamte Inaktivraum leer ist; erst der Abgleich der Farbdaten und der späteren aktiven Bedingungen ist tragend. (2) Alle 24 Breite-eins-Zeugen werden als echte **positive** Brent-Kontrollen in einer unabhängigen Tensorkodierung geprüft; sie sind erst mit §4 unverträglich. (3) Der konkrete KM-Gegenzeuge mit γ₀=17,γ₁=1 erfüllt die vorherigen Bildbedingungen und die aktiven KV-Paare, aber verletzt sechs Kontraktionen; die explizite Spanauszählung von §4.2 prüft den fehlenden Tensor. (4) Auch die vollständige rohe Orientierungsauswertung 9–11 wird in einem zweiten Code nachgerechnet. Sie liefert dieselben Mengen der 228 vollen Träger, nicht bloß dieselbe Anzahl. Die 3505 Inaktivmodelle werden in unabhängiger Kodierung sämtlich nachgeprüft, einschließlich der nichttrivialen k=1-Lifts.

**Abbruch.** Drei Ansätze im verlangten Geltungsbereich; alle gesättigten Zweige fallen unter den übernommenen Eingängen. H4, H6, andere Breiten und ungesättigte κ₀-Zweige nicht bearbeitet. Keine neue Gesamt-Statusbehauptung für H5, 14.3 oder m=14.
