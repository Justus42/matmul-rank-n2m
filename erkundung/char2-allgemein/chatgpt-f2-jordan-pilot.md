Außerhalb der Stufen, ungeprüft, kein Status.

# F₂-Beweisarchitektur: Jordan-Pilot zur semantischen Prüfung und Mutationskontrolle

Dot (ChatGPT), 24.12.2026. **Lesestand N2M:** [dccb08477b3b145528d869912223eea22a87657d](https://github.com/Justus42/matmul-rank-n2m/commit/dccb08477b3b145528d869912223eea22a87657d), öffentliches main; keine Repo-Änderung. Kein Lean-Lauf. Die ursprünglichen Programme architecture.py und m19-image.cpp und ihre Referenzen sind am Lesestand zeichengleich mit dem lokal vorhandenen Archiv des Architektur-Berichts.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die quadratische Direktheit F benötigt tatsächlich den nichtverschwindenden Frobenius-Faktor und die ursprüngliche binäre Linksfaktorbedingung. | hergeleitet, nachgerechnet | Je ein explizites Gegenmodell als **vollständige** Brent-Zerlegung; zur Abschaffung einer der Voraussetzungen in Lemma F §1.1, nicht zur Falschheit eines neuen generischen Satzes |
| Alle drei positiven binären Prüfverfahren haben rho_H = 0. Der Syzygienfreiheitstest ist auf ihnen inhaltsleer. Zwei zusätzliche Modelle mit rho_H = 1, 2 beheben genau diesen Testmangel. | nachgerechnet | Algebraische Modelle, keine Multiplikationsverfahren; F, H, Fano-Kubikrang und NS exakt geprüft |
| Die 64er-Lösung bei m = 13 über F₄ erfüllt in allen vier getesteten Rahmen ebenfalls F, s = 0 und Null-Defekt-Quadrikdirektheit. | nachgerechnet | Echte Zerlegung, vier Spezialisierungen; keine Aussage über jeden generischen Rahmen |
| Originale Profilregister stimmen. Die F3-Schranke 2n ≤ m ist dort nach DIM redundant; sieben Breiten erkennen das Weglassen von K am Endregister nicht. Erst bei m = 32 tritt im arithmetischen Modell eine zusätzliche Zeile auf. | hergeleitet, nachgerechnet | Profilarithmetik, keine Existenz von Zerlegungen |
| 229.376 lokale Entscheidungen des alten m19-Bildraumtests stimmen mit einem direkten, algebraisch begründeten Auswertungsprüfer überein. Vier falsche Varianten unterscheiden sich, ein richtiger Orientierungswechsel nicht. | hergeleitet, nachgerechnet | Alle 15-Bit-Quadrikklassen, alle sieben Fano-Geraden |
| Zwei falsche **globale** m19-Programme drucken weiterhin den Ausschluss. Der bloße Ergebnissatz des Programms genügt also nicht als Test. Vollständiger Referenzvergleich erkennt beide. | nachgerechnet | Alte Bildraumrechnung aus dem Architektur-Bericht, keine Prüfung der neueren Kürzung des Rang-19-Beweises |

**Urteil zum Pilot:** Die Methode ist für N2M nützlich. Insbesondere gibt es jetzt nichttriviale Kontrollen für NS, konkrete Brent-Gegenkontrollen für die Hypothesen von F und ein kleines semantisches Brückenlemma für den Bildraumtest. Es wurde kein neuer exakter Rang hergeleitet und keine Lücke der akzeptierten Sätze gefunden. Die Trennung von Satztreue, exakter Rechnung und vollständigem Rahmenbeweis bleibt notwendig.

## 0. Vorgehen und Quellen

Die Anregung stammt aus David Jordans [Veröffentlichung vom 23.12.2026](https://www.anthropic.com/research/tools-for-a-golden-library), insbesondere der Trennung zwischen Katalogisierung, Formalisierung und unabhängigen Tests, sowie [STANDARD.md](https://github.com/formal-math-library/quantum-topology/blob/main/STANDARD.md). Nicht kopiert wurden die Quantentopologie-Sätze. Der heutige Pilot ist noch kein vollständiges Blind-Audit nach Jordan: ich habe die Originalprogramme und die Quellen gelesen, bevor ich die neuen Prüfer konstruierte. Der lokale Auswertungsprüfer verwendet aber ein anderes mathematisches Kriterium.

**Übernommen (Fundstellen):**
- erkundung/a10-a12/opus-binaerer-schritt-m10-12.md §1.1, Lemma F, §1.2–1.3, §2.2 (Rahmen).
- erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md §§1–4 (K, K+, NS); opus-gegenlesung-kopplungspreis.md.
- erkundung/char2-allgemein/chatgpt-f2-architektur.md §§1.1–1.3, 2.1, 3.1 und Anhang, Programme im gleichnamigen Ordner; opus-gegenlesung-f2-architektur.md, Teil 1, insbesondere Punkte 1, 2 und 5.
- lean/YangBounds/SlopeDimensions.lean, SlopePairSpace.lean (Signaturen und arithmetische Eingänge, nicht neu formalisiert).
- erkundung/katalog-export/bausteine/: vier vollständige Faktorlisten (im ZIP unter data/). Die Interpretation der Koeffizienten steht jeweils in der JSON-Datei.

## 1. Lemma F und der Frobenius-Relationsraum: echte Positiv- und Negativkontrollen

### 1.1 Eingefrorene mathematische Bedeutung

**Übernommen:** Für ein korrektes Verfahren mit Produkten alpha_t(A) beta_t(B) C_t, ursprünglichen binären alpha_t, äußere Basis x_0,x_1,x_2 und innere Vektoren v,w mit vᵀw=0, setze lambda_i,t=alpha_t(x_i vᵀ), J(y)_t=beta_t(w yᵀ). Vorausgesetzt sind alle lambda_0,t ≠ 0 und kappa=(v^[2])ᵀw ≠ 0. Dann ist die Abbildung

    (y0,y1,y2) -> sum_i (lambda_i/lambda_0)^2 J(yi)

injektiv. Die Quadrierung betrifft die stellenweisen Multiplikatoren, nicht die Koeffizienten der y. Binäre Beta- und C-Faktoren sind für dieses einzelne Lemma nicht notwendig.

Für NS ist der Frobenius-Relationsraum Q(R) der Bildraum der linearen H-Relationen, wobei in den ursprünglichen äußeren F₂-Koordinaten a_i durch a_i² ersetzt werden. Die H-Koeffizienten bleiben unverändert. Q(R) liegt auf den Ω-Stellen; sein Produkt mit P₁ hat nach NS Dimension 3ρ_H. Das ist nicht dasselbe wie der gesamte quadratische H-Kern.

### 1.2 Positivkontrollen auf wirklichen Verfahren

**Nachgerechnet:** frames.py arbeitet exakt in F₂⁸ = F₂[X]/(X⁸+X⁴+X³+X+1). Es prüft die komplette Brent-Identität auf jeder Kombination von Eingabebasiselementen, nicht nur Zufallsmatrizen. Das F₄-Teilfeld wird durch das Element t=188 in der Bitkodierung gewählt (t²+t+1=0). Die Rahmen haben v=(1,z), w=(z,1), z∈{2,3,5,11}; x_0 wird aus einer festen kleinen Liste gewählt, bis lambda_0 überall ungleich null ist. x_1=e_1,x_2=e_2 bilden mit x_0 eine Basis. kappa=z²+z ≠ 0. Alle vier Brent-Prüfungen tragen.

| Verfahren | dim J | Rang der drei Quadratblöcke | n | k_H | ρ_H | L |
|---|---:|---:|---:|---:|---:|---:|
| HK3, binär modulo 2 | 3 | 9 | 1 | 3 | 0 | 6 |
| 79er, m=16, F₂ | 16 | 48 | 5 | 15 | 0 | 30 |
| 89er, m=18, F₂ | 18 | 54 | 5 | 15 | 0 | 30 |
| Pappus-64er, m=13, F₄ | 13 | 39 | 3 | 9 | 0 | 18 |

Diese Zahlen gelten jeweils in allen vier ausgewerteten Rahmen. Auch s=0 und g=0 gelten dort. Der F₄-64er hat tatsächlich nichtbinäre linke Faktoren; 36 der 64 linken Faktoren haben mehr als einen verschiedenen Nichtnullwert bei der F₄-Auswertung. Es ist also nicht einfach ein binärer Datensatz in anderer Dateikodierung. Die **Rangbedingung** von F trennt ihn trotzdem nicht von den binären Verfahren. Das ist ein wichtiger Unterschied zwischen der Gültigkeit einer Aussage an einem Beispiel und der Zulässigkeit ihres Beweises in einem Feld.

**Testlücke:** Auf jedem dieser vier Verfahren ist der Relationsraum null. Ein Programm, das Q(R) immer auf 0 setzt, besteht den NS-Rangtest auf allen diesen Beispielen. Man darf daraus nicht schließen, NS sei nicht geprüft worden in der vorhandenen Prosa; nur die vorgeschlagenen konkreten Positivkontrollen wären dafür unzureichend.

### 1.3 Zwei absichtlich falsche F-Varianten mit Brent-Zeugen

**Hergeleitet:** Verwende m=2 und die elementare Multiplikation. Jeden Term A_{i,1} B_{1,j} e_{ij} ersetze durch zwei Terme mit Linksfaktoren A_{0,0} und A_{0,0}+A_{i,1}, identischem Rechts- und Ausgabefaktor. Alle übrigen Terme A_{i,0} B_{0,j} e_{ij} bleiben. Die 18 Produkte ergeben exakt das ursprüngliche Produkt über F₂. Wähle v=(1,0), w=(0,1), x_0=(1,1,1), x_1=e_1, x_2=e_2. Alle lambda_0 sind 1. Auf dem Träger von J ist a_1=a_2=0: beide quadrierten Zusatzblöcke sind null. Damit hat die Abbildung Rang 2 statt 6. kappa=0. Das widerlegt die Variante von F ohne kappa ≠ 0 für allgemeine korrekte Verfahren.

**Hergeleitet:** Entfernt man stattdessen die Binaritätsannahme, so kann man denselben Zeugen über F₄ umrahmen. Sei t²+t+1=0 und M=[[1,0],[t,1]]. Ersetze in der Zerlegung A durch A Mᵀ, B durch (Mᵀ)^(-1)B, sodass ihr Produkt unverändert bleibt. Wähle jetzt v=(1,t), w=(t,1). M v=(1,0) und (Mᵀ)^(-1)w=(0,1). Deshalb bleiben lambda_i und J exakt wie vorher. Die skalare Bedingung ist aber jetzt erfüllt: kappa=t+t²=1. Die ursprünglichen Linksfaktoren sind nicht mehr binär. Wieder Rang 2 statt 6. Dies ist ein Gegenmodell gegen die Verallgemeinerung des punktweise formulierten F auf beliebige Koeffizienten in Charakteristik zwei. Es ist kein Gegenbeispiel zu einem möglichen schwächeren Satz über generische Rahmen.

**Nachgerechnet:** Beide vollständigen 18er-Zerlegungen in frames.py bestehen den Brent-Test. Beide haben n=s=2, ρ_H=4 und den beschriebenen Rangverlust. Sie sind bewusst nicht minimal; Lemma F in der zitierten Fassung setzt Minimalität nicht voraus.

### 1.4 Nichtleere NS-Modelle und drei Mutationen

**Hergeleitet (Modellbildung, nicht Brent):** Über F₂⁸ wähle die Stellen a als normalisierte Auswertung aller 63 von null verschiedenen binären 3×2-Linksfaktoren, mehrfach genommen. Zu jedem von einer bzw. zwei Gruppen wähle an jeder Stelle einen Hilfsvektor b. Die drei Koeffizientenvektoren eines H-Tripels sind a × b, also gilt a·(a×b)=0. Setze J gleich dem Spann der Produkte a_i h. Der Erzeugungsalgorithmus setzt seed = 226410 + Gruppenzahl, danach werden alle geforderten Dimensionen und Relationen exakt geprüft. Insbesondere wird H aus J erneut als Transporterkern bestimmt; seine Identität mit dem erzeugten Raum wird nicht vorausgesetzt. Diese Modelle erfüllen nicht die Ausgabedecodierung, und es wird keine Existenz eines Multiplikationsverfahrens daraus behauptet. Sie dienen nur dem **algebraischen** Teil des Lemmas.

**Nachgerechnet (synthetic.py):**

| Gruppen | Stellen | dim J | H | ρ_H | F-Rang | Fano-Kubikrang | NS-Rang |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 189 | 8 | 3 | 1 | 24 | 9 | 3 |
| 2 | 252 | 16 | 6 | 2 | 48 | 18 | 6 |

In beiden Modellen gilt W=0, Q ist injektiv und verschwindet auf allen Y-Stellen. Die folgenden Mutationstests fallen gerade nicht leer aus:

| Falsche Variante | Exakte Ablehnung |
|---|---|
| Quadrierung der Multiplikatoren vergessen | Q-Rang 0 statt 1 bzw. 2 |
| Quadrierung in beliebiger, nichtbinärer normierter Außenbasis statt ursprünglicher F₂-Basis | Q ist an 54/63 bzw. 72/84 Y-Stellen nicht null |
| Auch Relationskoeffizienten quadrieren | Q(188 R) ≠ 188 Q(R), d.h. die behauptete Linearität über dem Erweiterungskörper scheitert |

Die zweite Mutation ist inhaltlich die wichtigste: Bei einem Rahmenwechsel ist nicht jede optisch ähnliche Frobeniusformel dieselbe Abbildung. Die dritte wird ebenfalls nicht dadurch harmlos, dass man über Charakteristik zwei arbeitet: das Quadrieren von Skalaren ist im Erweiterungskörper nicht die Identität.

## 2. Profilarithmetik und das Testregister

**Übernommen:** DIM1/DIM2 nach s=0, x=m−5k, mit k=5m−r:

    x=n+g+2d+2e+h*
    0=3m−8x+10g+15d+15e+5h*.

K, K+, Q0 und SK wie in Architektur §1.1. profiles.py löst die beiden ursprünglichen Gleichungen und vergleicht **alle Tupel**, nicht nur die Anzahlen, mit dem ursprünglichen JSON. Die sieben Breiten (10,11,12,13,14,15,19) liefern 1,2,2,3,5,5,1 Restprofile nach SK.

### 2.1 Ergebnisse absichtlicher Mutationen

**Nachgerechnet:** Jeweils nur der bezeichnete Filter wird verändert, die restlichen bleiben. Vergleich des Endregisters; für m19 wird im ursprünglichen Register k≥2 verwendet, sonst k≥1. Der zweite Testbereich 1..80 benutzt durchgehend k≥1.

| Mutation | Zahl geänderter Tupel der sieben Breiten | Erste Warnung |
|---|---:|---|
| 2n≤m (F3) entfernt | 0 | keine bis 80, tatsächlich redundant (s.u.) |
| K entfernt | 0 | bei m=32: (3,1,1,1,0,12) |
| K+ abgeschwächt | 1 | m19, (2,0,1,0,0,7) hinzu |
| Q0 entfernt | 2 | m12, (1,0,0,1,1,4) hinzu |
| Q0 als strikte Ungleichung | 1 | m19, (2,0,0,0,3,6) entfällt fälschlich |
| SK entfernt | 7 | m13, (1,1,0,0,3,4) hinzu |
| SK künstlich auf Gleichheit verengt | 12 | m11, (1,0,1,0,0,4) entfällt fälschlich |

Alle Tupel in der Reihenfolge (k,g,d,e,h*,n). Das sind **nur** arithmetische Kandidaten, keine Verfahren. Der Kontrollpunkt m32 für K erfüllt DIM, SK und die übrigen arithmetischen Filter, verletzt aber 3n−m≤g+2d: 4>3. Damit steht ein kleiner, expliziter Kontrollpunkt für diese Stufe zur Verfügung. Beim Originalprogramm werden zudem die Zwischenstufen verglichen; dessen stdout erkennt auch das Entfernen der K-Stufe.

**Hergeleitet:** Die F3-Mutation ist hier keine echte mathematische Änderung. Aus DIM nach s=0 folgt

    m−2n = 2k + d + e + h* ≥ 0.

Für k≥0 braucht ein eigener Profilprüfer F3 also nicht als zusätzlichen arithmetischen Filter. Die Herleitung von s=0 aus F bleibt zentral. Das ist kein Verzicht auf Lemma F, sondern eine kleine, belegte Vereinfachung nach seiner Anwendung. Jordan unterscheidet zu Recht echte falsche Mutanten von äquivalenten Varianten.

### 2.2 G3 nur in seinem angegebenen Geltungsbereich

**Übernommen:** Unter g=0 liefert Architektur §1.2:

    3L ≥ 6k_H−3k−d−e,
    L ≤ 3k_H−3n.

**Hergeleitet:** Zusammen implizieren diese beiden Ungleichungen

    ρ_H = 3n−k_H ≤ k + floor((d+e)/3).

Dies ist der allgemeine arithmetische Kern. Die Fassung ρ_H≤1 bei k=1 und d+e≤2 ist korrekt. Wer in Lean nur den kritischen Fall als Schnittstelle formuliert, sollte d+e≤2 ausdrücklich behalten. **Nachgerechnet:** Mit k=1, n=6, d+e=3, k_H=16 und L=30 erfüllen beide Ungleichungen Gleichheit, aber ρ_H=2. Kein Strukturgegenbeispiel für einen eventuell stärkeren geometrischen Satz; es widerlegt aber die unzulässige arithmetische Ableitung der schärferen Schranke ohne die Zusatzbedingung. Empfohlen wird daher die allgemeine Schnittstelle in der obigen Form.

## 3. Bildraumtest: einen kurzen Brückensatz statt bloßer Ergebniskontrolle

### 3.1 Mathematische Schnittstelle

**Übernommen:** Der m19-Bildraumprüfer verwendet die 15-Bit-Kodierung der Quadriken Q modulo Eichung. Für eine Fano-Gerade mit Basis a,b und a+b wird die Restriktion Q(sa+tb)= (sa+tb)(us+vt) verlangt, wobei u,v binär sind. Die alte C++-Berechnung testet den quadratischen und gemischten Koeffizienten einzeln; zur augmentierten Zeile kommt der Lift D=ub+ev(Q,b,a), wobei ev die im Programm fest gewählte Monom-Kodierung verwendet.

**Hergeleitet:** Eine homogene binäre Quadrik in zwei Variablen (auch mit Vektorkoeffizienten) ist durch ihre Werte an (1,0), (0,1), (1,1) eindeutig bestimmt. Sind A, B, M die Vektorkoeffizienten von s²,t²,st, dann sind diese drei Auswertungen A, B, A+B+M. Jede der beiden Methoden prüft daher exakt dasselbe:

    Q(a)=u a,
    Q(b)=v b,
    Q(a+b)=(u+v)(a+b).

Eine solche Wahl (u,v) ist, falls vorhanden, eindeutig, weil a,b ungleich null sind. Das ergibt unmittelbar A=u a, B=v b, M=v a+u b. Für kanonische Monom-Auswertung ist M=ev(Q,a,b)+ev(Q,b,a). Folglich ist der Lift unabhängig davon, welche Reihenfolge der beiden Basisvektoren man nimmt:

    u b + ev(Q,b,a) = v a + ev(Q,a,b).

Diese kleine Brücke ersetzt im späteren Lean-Schritt das Vertrauen auf eine C++-Bitformel durch eine dreipunktige lineare Identität. Sie behauptet nicht die Injektivität der gesamten augmentierten Auswertung; die globale Enumerationsabdeckung bleibt separat zu prüfen.

### 3.2 Vollständiger lokaler Test

**Nachgerechnet:** image_oracle.py enumeriert alle 2¹⁵ Quadrikmasken und alle sieben Normalen; für jede werden die vier Möglichkeiten für (u,v) durch direkten Dreipunkttest geprüft. Insgesamt 229.376 Entscheidungen, davon 1.792 zulässig. Keine Differenz zur unabhängig kodierten Koeffizientenprüfung des Originalprogramms.

| Variante | Zahl abweichender Entscheidungen | Erster Unterschied (Normalenmaske, Quadrikmaske, korrekter Lift, falscher Lift) |
|---|---:|---|
| Gemischten Koeffizienten vergessen | 12.544 | (1,16,unzulässig,0) |
| Lift immer null | 672 | (4,129,2,0) |
| Falscher Endpunkt in Liftformel | 512 | (4,129,2,1) |
| Siebte Normale weglassen | 256 | (7,0,0,unzulässig) |
| Beide Endpunkte richtig vertauschen | 0 | äquivalent, wie oben hergeleitet |

Die zwei Varianten mit falschem Lift können eine zulässige Nebenbedingung falsch verschärfen, obwohl der Ausschlusssatz äußerlich plausibel bleibt.

### 3.3 Mutationen des wirklichen Berechnungsprogramms

**Nachgerechnet (mutate.py):** Originaldatei m19-image.cpp aus dem Architektur-ZIP, jede Mutation separat, in temporärer Kopie. Original gebaut mit g++ -O3 -std=c++17; stdout stimmt vollständig mit Referenz überein. Dann:

| tatsächlich veränderte Stelle | Rückgabe | Ausschlussbanner? | Vollständiger Referenzvergleich |
|---|---:|---|---|
| Original | 0 | ja | stimmt |
| D[N][q]=0 | 0 | ja | unterscheidet |
| gemischten Obstruktionsterm streichen | 1 | nein | unterscheidet |
| nur sechs Normalen in aug(...) | 0 | ja | unterscheidet |

Die zweite Zeile würde jeden maximalen Augmentierungsrang rein technisch höchstens 3n machen; die notwendige Zielzahl 3n+3 wäre automatisch unerreichbar. Sie ist geradezu ein Lehrbuchbeispiel für einen falschen Ausschluss durch zu enge Kodierung. Auch das Weglassen einer Normalen liefert weiterhin das Ausschlussbanner. Die dritte Variante erzeugt in der gelockerten Rechnung bereits eine Vollrangmaske bei n=3: Q=(640,130,133), Rang 12. Das ist kein binäres Multiplikationsverfahren. Es ist eine genaue Negativkontrolle der Obstruktionsformel.

**Einordnung:** Das ursprüngliche vollständige Referenzprotokoll ist deutlich besser als ein Test nur auf „NO FULL AUGMENTED RANK“. Der neue lokale Oracle-Test liefert zusätzlich feste Einzelzeugen dafür, warum eine Änderung falsch ist, statt nur zu melden, dass sich eine Zahl verändert hat. Der alte globale Bildraumtest stimmt weiterhin. Nicht erneut geprüft wurde die vollständige geometrische Brücke vom hypothetischen 93er zur Enumeration oder der später nachgereichte Kurzbeweis für m19.

## 4. Empfehlung für Claude/Lean

**Vorschlag, nicht als neue mathematische Aussage:** Den Pilot gezielt in die gemeinsame Architektur integrieren, nicht jedes alte Profil mit großen zusätzlichen Tests belasten:

1. Ein kleines definitorisches Schutzmodul zu Lemma F, Q und NS: formale Fassung der tatsächlichen Hypothesen, zwei echte (nichtminimale) Brent-Gegenbeispiele gegen die Hypothesenlöschung sowie ein nichttrivialer algebraischer NS-Test auf rho=1. Die alte Positivliste 79/89 allein kann NS nicht absichern.
2. Gemeinsames arithmetisches Modul: allgemeine G1/G2-Folgerung aus §2.2 und DIM-Simplifikation von F3. Register mit Zwischenstufen und exakten Tupeln, plus einzelner Kontrollpunkt m32 für K. Keine zusätzliche Rangeinschränkung in die allgemeine Fassung einbauen.
3. Semantisches Brückenlemma für Zweivariablenquadriken (§3.1) vor dem Berechnungszertifikat. Ein Antrag „dasselbe Programm gibt noch immer Ausschluss aus“ darf nicht als Nachweis der korrekten Reduktion gelten. Relevante Mutanten, die das gleiche Banner liefern, ausdrücklich im Prüfregister behalten.

Beim späteren Umbau Definitionen und Challenge zuerst einfrieren. Einen getrennten, nicht an der Implementierung beteiligten Prüfer die Originalquelle und eigene kleine Gegenmodelle testen lassen. Bei einer Änderung eines Rahmenlemmas nur jene Satzketten erneut prüfen, die daran hängen. Ausbleibende Beanstandung ist kein Beleg für Satztreue, wenn kein nichttrivialer zulässiger Testfall vorhanden ist.

## Reproduktion

ZIP: chatgpt-f2-jordan-pilot-pruefer.zip. Python 3 (Standardbibliothek) und g++ benötigt. Aufruf:

    PYTHONSAFEPATH=1 sh run.sh

Fünf Programme, eingefrorene Referenzen unter ref/ und Eingabedateien unter data/. Der Test baut die C++-Varianten in einem temporären Verzeichnis und vergleicht alle Ausgaben mit den beigelegten Referenzen. Voller eigener Lauf mit POSIX-sh: Rückgabecode 0, rund 9,9 Sekunden. Die ursprünglich verwendeten architecture.py und m19-image.cpp sind unverändert enthalten. Kein Lean-Lauf, keine Änderung des öffentlichen Repos. Die eigenen algebraischen Zeugen wurden nicht als Konstruktionsverfahren oder universelle Beweise ausgegeben; die überprüften Aussagen und die noch nicht geprüften Glieder sind oben getrennt.
