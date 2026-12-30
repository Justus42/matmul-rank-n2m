Außerhalb der Stufen, ungeprüft, kein Status.

# x.3, Teil IX – Farbwahl vor dem physischen Lift

**Lesestand:** Erster Commit mit dem Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-neun.md`: `11076caa1732faabb9bacb3d7264c9d3c8111554` (GitHub-Pfadhistorie); gelesen auf main bei `e0aa30dfece4e21487b2bdf7a83dce2295f1ab44`, Merge #2209. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf. Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert). Nachtauftrag 30.12.2026. Teil IX und der gesonderte Bericht `chatgpt-f2-verdrehungspreis.md` teilen einen Prüferordner. [H] hergeleitet, [N] exakt nachgerechnet, [Ü] übernommen, [V] vermutet.

## Tafel – Ergebnis zuerst

| Satz/Ergebnis | Voraussetzungen | Geltungsbereich | Offen |
|---|---|---|---|
| **Satz F9: gesamte neue 24er-Familie fällt.** | (IHₘ), H6, VI/VII mit Gegenlesung #2205, Teil VIII (LQ8/CQ8/E8, noch nicht fremd gegengelesen); PR⁺ und die dort abgegrenzten weiteren Eingänge. | [H/N] alle 24 markierten Fünferkernformen mit k₂=1, b_U=23, δ=1, s_L=4, D_N=2, gleichen Nullfarben, verschiedenen Y-Punkten. Keine Faktorliste in Breite 14. | Gegenlesung der Eingänge und des neuen Prüfers |
| **Faser-Kapazitätslemma FC9.** Wirkliche farblose Punktfasern lassen sich mit einem exakten Defizitbudget wählen; die korrigierten Pfade müssen in ihrer tatsächlichen Quadrathülle liegen, mit gemeinsamem Referenzwert. | E8; lineare Labelgleichungen und unabhängige Kreuzklassen. | [H] beliebige k₂, beliebige Breite und Zahl von Referenzen; für die Rechenstufe werden die Referenzen noch getrennt relaxiert. | Farbauflösung |
| **Farb-Split-Lemma FS9.** Wählt man die wirklichen Koeffizientenslots, so liefert das gleichzeitige Farb-Eigentum, der exakte Punktkernpreis und die normale Brent-Bilanz eine gemeinsame notwendige Rangbedingung. | E8, f₁≤1, PR⁺, Q aus H6 §1; hier k₂=1. | [H/N] sieben kleine Faserfamilien statt physischer Rechten; insbesondere bei a=2 ohne Punktrelation. | Genügt nicht als allgemeines hinreichendes Kriterium |
| 47.264 Faserbudget-Lagen → 1.568 → 96 → **0** | FC9, eindeutige oder gemeinsam-diagonale Zerlegung, FS9. | [N] alle 24, vollständige Rechnungen ohne Suchkappung. | keiner in dieser Familie |
| Fünf ältere k₂=2-Formen: bei j₀=3 nur noch a=3; bei letzter Form außerdem (a,j₀)=(4,2) ausgeschlossen. | FC9, alle u-/ρ′-Lagen im Budget, Verlust ≤2 bzw. j₀=3 vollständig. | [N] genaue Tafel §4. | alle fünf Markierungen haben noch andere Lagen |
| 54 ältere k₂=1-Formen, 152 injektive Formen | bisherige VIII-Eingänge | [Ü] verbleiben. Der allgemeine Outputpreis aus dem Nacht-Moonshot liefert mit maximaler farbloser Y-Hülle hier keinen neuen Ausschluss. | gemeinsame Farbwahl bzw. globales Defizit |
| Gesamt H6, h=5,n=1 | obige Eingänge | **211 statt 235 markierter Kern-/Ankerformen.** | keine vollständige Entscheidung von 14.3 / 70 |

Wichtig: Die 211 sind keine 211 tatsächlichen Verfahren. Sie sind die nach Teil VIII und diesem Teil verbliebenen markierten Formen einer notwendigen Lockerung. Die 24 hier ausgeschlossenen Formen sind eine echte vollständige Teilfamilie. Die anderen Formen werden nicht als zulässig erklärt.

## 1. Eingänge und exaktes Defizit

[Ü] Notation wie VIII §4 und §7. A=F₂³, X=F₂¹⁴, ℰ:X→U⊂A⊗N, dim N=5, K₂=ker₂ ℰ. Für P≠0 sei M_P={μ:P⊗μ∈U}. Die gesättigten reinen Farbgruppen sind W′_{cP}; ihre Bilder heißen M_{cP} in der Koeffizientenkoordinate. Setze Ω_P=Σ_c M_{cP}, J_*=∩_P M_P und j_*=dim J_*. J₀=∩_P Ω_P, j₀=dim J₀. Schreibe
```
S_U   = Σ_P P⊗P⊗M_P,
B_U   = Σ_P P⊗P⊗Ω_P = (id⊗ℰ)B^E,
a     = dim(B^E ∩ (A⊗K₂)),
g_U   = dim S_U − (25−a).
```
a ist hier der **Summenschnitt** aus VIII, nicht a_Ω=d_Ω+q aus dem anderen Nachtbericht. B^E ist die direkte Summe der drei Farbräume (in H6 g=0). Den Zusammenhang a=f_B darf man nicht annehmen (79er-Gegenprobe aus VIII).

[H] Die einzige Relation der sieben Fanoquadrate ist deren Gesamtsumme. Folglich hat die Summe über Koeffizientenslots den Kern der diagonalen Einträge aus J₀. Es gelten genau
```
dim B_U = Σ_P dim Ω_P − j₀ = 25−a,
Σ_P (dim M_P − dim Ω_P) = g_U+j_*−j₀.
```
Das ist E8b/c und wird hier als enumerierbare, kleine globale Bedingung eingesetzt. Bei ρ′=1 liegt nach PR⁺ eine nichtnullige gemeinsame Koeffizientenrichtung in **einer** Farbe an allen sieben Punkten; insbesondere j₀≥1. Für jede Wahl Ω sind damit a, ρ′ und j₀ wichtige Markierungen; sie dürfen nicht vermischt werden.

Für neue 24 gilt [Ü/N] k₂=1, dim U=13, dim S_U=23, dim J_*=1. Der Bedarf a∈{2,3} folgt aus dim B_U≤23, a≤3. Damit folgen die sechs möglichen Budgetlagen aus VIII §4.4. Bei ρ′=0 sind κ₀∈{10,11} (mindestens sechs aktive Ω); bei ρ′=1 fordert VIII §7 in dieser neuen Familie sieben Aktive. Die Schlussfolgerung zur ρ′-Lage hängt ausdrücklich an den dortigen Eingängen; sie wird hier nicht als neuer Satz über alle H6-Profile hergeleitet.

## 2. Stufe A – farblose Faserauflösung (FC9)

### 2.1 Notwendige Rangprüfung unabhängig von Volllifts

[H] Wähle Ω_P⊆M_P mit obigem Gesamtdefizit und gemeinsamem Schnitt j₀. Setze B=B_U. Zum inaktiven Schlüssel (p,q) kann der Koeffizient ν nur im Schnitt Ω_p∩Ω_q∩Ω_{p+q} liegen, denn die drei reinen physischen Farbrechte müssen gleichzeitig aus ihren Gruppen kommen. Daher liegt sein korrigierter Ausgabekreuzvektor modulo B im Raum
```
I_Ω = Σ_{p≠q} q⊗p⊗(Ω_p∩Ω_q∩Ω_{p+q}).
```
Die tatsächliche Kreuzkonvention q⊗(x+y) unterscheidet sich von q⊗x um q⊗q⊗ν∈B. Das ist auch dann richtig, wenn die Wahl der drei Gruppen noch fehlt.

Für die zwei gemeinsamen Y-Referenzen an P₁,P₂ variiert jeder sichtbare Rechtsteil um P_i⊗μ mit μ∈M_{P_i}; die Nichtnull-Labelvariationen eines Ω-Schlüssels (p,q;t) variieren um p⊗ν, q⊗ν mit ν∈M_p∩M_q. (KV aus VI/VII; siehe VIII §2.) Der Basispfad g_c und die Kreuzklasse e sind daher affine lineare Funktionen derselben kleinen Variablen. Schreibe sie gemeinsam als
```
(g_0,g_1,g_2,e)=(g_0^0,g_1^0,g_2^0,e^0)+Σ_j u_j (δg_0^j,δg_1^j,δg_2^j,δe^j).
```
Ersetze jedes g_c durch seine Klasse modulo **B**, nicht nur modulo des maximalen S_U. Eine Gaußrechnung trägt e als zusätzlichen Wert mit, ohne ihn zu eliminieren. Ist das affine Gleichungssystem g_c=0 in (A⊗U)/B für alle c unlösbar, fällt der Schlüssel. Andernfalls erhält man einen Repräsentanten der e-Klasse und einen linearen Faserspann. Im Test wird ein eigener Y-Wert je Schlüssel zugelassen; das vergrößert die Auswahl und ist also eine notwendige Bedingung.

Aus K4/OST Satz 1′ folgen (i) die Kapazität der aktiven Schlüssel (höchstens zwei unabhängige Labelwerte pro linker Matrix in der angepassten Basis), (ii) dim(B+I_Ω)+maximale aktive Zahl ≥3 dim U, (iii)
```
A⊗U = B + I_Ω + span aller e aus den erlaubten affinen Fasern.
```
Jede Verletzung schließt eine tatsächliche Wahl aus. Dieser Test ist in der Breite frei. Er braucht nur die sieben Koeffizientenfasern und die gemeinsamen Referenzen; insbesondere setzt er nicht voraus, dass die maximalen M_P voll belegt sind.

### 2.2 Vollständigkeit und Zahlen

[N] `fibres.py`: alle Unterräume von M_P durch sukzessive binäre Erweiterung, jeder genau einmal kanonisiert; Rekursion über das Defizitbudget und den laufenden gemeinsamen Schnitt. Ein Zweig wird nur abgeschnitten, falls der verbleibende Verlust negativ oder der gemeinsame Schnitt bereits kleiner als j₀ ist. Die affine Schlüsselprüfung benutzt Gaußelimination mit mitgeführtem e. Die Referenzen `fibres-new.txt` und `prepare-new.txt` enthalten getrennte Zähler und die Anzahl der tatsächlich zur nächsten Stufe gegebenen Lagen.

| Erklärung | Anzahl (24 neue Markierungen zusammen) |
|---|---:|
| Eingänge (a,ρ′,j₀, sieben Ω_P) | 47.264 |
| fällt an Inaktivrang + aktiver Maximalkapazität | 43.056 |
| fällt danach an Schlüsselkapazität | 1.968 |
| fällt danach am gemeinsamen Kreuzspann | 672 |
| verbleibt | 1.568 |

Die 16 Markierungen mit Kapazität sechs besitzen danach je 41 Faserlagen, die acht mit Kapazität sieben je 114. Diese sind wesentlich kleiner als das volle Produktregister. Die Werte werden aus dem alten `slot.txt` und den Eingangstabellen neu erzeugt; `slot.py` reproduziert darin die LQ8/CQ8-Negativfilter für die früheren 2.499 neuen Formen etc. Der frühere Erzeuger der Kernformen ist ein geerbter Eingang, keine neue Vollständigkeitsbehauptung über Teil VII.

## 3. Stufen B/C – exaktes gemeinsames Farbeigentum (FS9)

### 3.1 Lokale Punktkosten

[H] Setze C_{cP}⊆Ω_P für die noch unbekannten tatsächlichen M_{cP}, m_{cP}=dim C_{cP}, k_{cP}=dim(W′_{cP}∩K₂). Direktheit der physischen Farbräume am gleichen P ergibt gemäß E8a durch Rang-Nullität
```
o_P = Σ_c m_{cP} − dim Ω_P ≥0,
t_P = o_P+Σ_c k_{cP} ≤k₂,
Σ_P t_P = a+ρ′−j₀.
```
Die sieben P⊗(V_P∩K₂) sind unter PR⁺ direkt. Bei k₂=1 sind deshalb die Punkte mit t_P=1 unabhängig in A. Aus f₁≤1 folgt sogar Σ_{c,P}k_{cP}≤1: Der einzige nichtnullige Kernvektor darf nicht an zwei verschiedenen Gruppen auftreten, auch dann nicht, wenn die Punkte gleich und die Farben verschieden sind (Direktheit des Farb-Tensors). Eine aktive Ω-Nullfarbkomponente muss einen nichtnulligen physischen Rechtswert haben (K4). Ist ihr projizierter reiner Wert null und in jener Farbe keine sichtbare Y-Referenz beteiligt, muss die zugehörige Gruppe die Kernrichtung besitzen. Diese Information ist stärker als der reine überlappten Bildpreis o_P.

Für eine wirkliche aktive Labelkorrektur g_c wähle eine Koeffizientenzerlegung in den sieben Quadratslots. In der maximalen Hülle sind alle Zerlegungen genau die Verschiebung eines festen Vertreters durch das **gleiche** γ∈J_* an allen sieben Punkten. Der tatsächliche Vertreter muss auf jedem Punkt in C_{cP} liegen. Damit ist eine Wahl (Y₁,Y₂, aktive Schlüssel und deren kleine ν-Werte) nicht durch einen bloßen gemeinsamen Spann, sondern durch 21 Gruppen-Unterräume beschränkt. Ist die linke Richtung aller beteiligten Terme in einer Farbe derselbe Punkt P, ist der physische g_c ein einzelner reiner P-Tensor. Wegen der Sättigungsdefinition von W′_{cP} muss er mit nur diesem Punkt repräsentiert werden; es genügt nicht irgendeine diagonale Zerlegung. Das gilt auch für eine Nullfarbkomponente.

### 3.2 Stufe B: nur erzwungene Gruppen, vollständige gemeinsame Y-Wahl

[N/H] `colour1.cpp`: Für beide Referenzen werden die beiden sichtbaren Verschiebungen in M_{P_i} einmal **gemeinsam** gewählt. Für jede aktive Stelle werden alle ν∈M_p∩M_q und alle zulässigen diagonalen Zerlegungen der drei g_c durchlaufen. Mindestens sechs (bzw. sieben bei ρ′=1) verschiedene Schlüssel aus der angepassten Basis; die 24 neuen Markierungen haben je verschiedene linke Rahmen, also keine zusätzliche Frage zur Wiederholungsmaskierung. Die Gruppen werden monoton aufgespannt. Bei jeder Addition testen wir

* Zugehörigkeit sämtlicher Werte zur vorgegebenen Ω_P,
* o_P≤1, Σ o_P≤a+ρ′−j₀, und Unabhängigkeit der Punkte mit positivem o_P,
* am Blatt den maximal noch möglichen Inaktivspann: füge probehalber jede einzeln mögliche (p,q,ν)-Dreiergruppe hinzu und behalte sie nur, wenn diese lokalen Preise noch stimmen. Alle solchen Inaktivkreuzvektoren werden **gleichzeitig erlaubt**; das ist eine Lockerung zugunsten des hypothetischen Verfahrens.

Ein echter Farbwahlzeuge bleibt in mindestens einem Durchlauf enthalten. Das Prüfsystem hat keinen Zeit- oder Knotendeckel (Aufrufe Argument 0). Ein früh ausgeschiedener Knoten hat monoton eine notwendige Bedingung verletzt.

| Familie | Eingänge nach A | Rest nach B |
|---|---:|---:|
| 16 Markierungen Kapazität sechs | 656 | 0 |
| 8 Markierungen Kapazität sieben | 912 | 96 (je 12) |

**Insbesondere fallen nun bei allen 24 Formen a=3 und ρ′=1.** Für sämtliche 96 restlichen Faserlagen gelten a=2, ρ′=0, j₀=0 und Σ t_P=2. Die eintretenden Y-Wahlen (auch solche, die früh abfallen) sind insgesamt 6.029.408; 358.749.780 rekursive Knoten, keine Kappung. Die sechs-Schlüssel-Markierungen gelangen überhaupt nicht zu einem vollen Aktivblatt, also beruht ihr Ausschluss bereits auf dem erzwungenen Farbeigentum, nicht auf einer spekulativen Inaktiv-Spalten-Aufzählung.

### 3.3 Stufe C: wirkliche farbige Faserverlängerung

[H] Für jede verbliebene Lage werden an jedem P **alle** Tripel von Unterräumen C_{0P},C_{1P},C_{2P} von Ω_P mit Summe Ω_P und Überlappungszahl o_P≤1 gebildet. Bei festem Aktivblatt darf nur gewählt werden, was dessen 21 erzwungene Spanne enthält. Jeder Inaktivtyp hat an genau drei Farben/Punkten eine Koeffizientenmitgliedschaft zu erfüllen. Ein Tripel pro Punkt ist durch seine zulässigen Inaktivtypen kodierbar; die Schnittmaske über alle sieben Punkte enthält genau die Typen, deren jeweilige drei lokalen Mitgliedschaften stimmen (noch ohne physische K-Hebung).

Die Kreuzrangprüfung wird schon im Baum angewandt. Für noch nicht gewählte Punkte nimmt man die **Vereinigung** der möglichen Inaktivmasken. Deren Schnitt mit den bereits festgelegten Masken ist eine Obermenge jedes vollständigen Blattes. Wenn B plus die ausgewählten aktiven e plus deren maximaler Inaktivspann nicht A⊗U erzeugt, fällt der ganze Zweig. Das Weglassen von physischer Unabhängigkeit und das Zulassen aller verschränkten Inaktivtypen vergrößert die Lösungsklasse. Ein Negativbefund ist deshalb tragfähig.

Hinzu kommt die exakte **Gesamtzahl der Kernrichtungen**: Die Summe aller o_P darf von t=2 höchstens eins abweichen; andernfalls wären zwei verschiedene Gruppen mit demselben nichtnulligen K₂-Vektor nötig. Ist ein solcher Vektor durch eine Nullkomponente vorgeschrieben, muss das eine fehlende Dimension genau an jenem Punkt liegen. Die anderen Punkte mit positiven o_P und dieser Punkt müssen unabhängig sein. Wo seine Farbe nicht vorgeschrieben ist, darf sie beim Budget frei gewählt werden; das ist absichtlich eine Lockerung.

### 3.4 Gemeinsame farbweise Brent-Kontrolle

[H] Für jede Farbe c sei W_c^U der Spann der projizierten Rechten P⊗C_{cP}, nicht der Tensorquadratspann B_c. Ein realisiertes Label an zwei verschiedenen Punkten ist nichttransversal: im Rechtsquotienten nach dem Spann der reinen Rechte muss sein Referenzrecht verschwinden (H6 §1, Zwei-/Dreipunktkapazität). Daher liegt die entsprechende Summe der sichtbaren Y-Rechten in W_c^U. Wir überprüfen dies für sämtliche mehrfachen Labelorte des gewählten Aktivsatzes, einschließlich des jeweiligen sichtbaren Y-Ankerpunkts.

Wähle die Kreuzkontraktion des Produktvektors, die auf dem Ausgabekern τ die Identität induziert. Für Farbe 0 ist dies q⊗x, für Farbe 1 p⊗y, für Farbe 2 q⊗(x+y). Nach Korrektur um die Y-Referenzen erzeugen die Ω-Kreuzklassen modulo B^E ganz E/B^E (H6 Satz (Q), OST Satz 1′). Jeder sichtbare rechte Faktor liegt dabei in Ŵ_c^U = W_c^U + span der sichtbaren Y-Rechten (kontrahiere die Labelgleichung mit einer Normalen, die auf dem betreffenden linken Punkt eins ist). Unsichtbare Y liefern nur ihre **eigenen festen** Kreuzvektoren. Somit muss für jede Farbe c gelten
```
A⊗U = B + A⊗Ŵ_c^U + span{ Kreuzvektoren der in c unsichtbaren Y }.
```
Hier haben beide Referenzen Nullfarbe 0: in c=0 verwendet der Prüfer q_Y⊗x_Y, in den beiden sichtbaren Farben den vollen projizierten Rechtsraum. Die Gleichung ist notwendig und stärker als eine unabhängige Skalar-Dimensionsschranke.

Der physische Farbwert β_c ist Σ_P dim C_{cP} + Σ_P k_{cP} − ρ′_c. Für jede Farbe werden als obere Schranken der physischen Rechtdimension
```
w_c ≤ min(dim W_c^U + k₂, β_c − gap_c)
```
verwendet. gap_c≥1 bei einem Label an drei Punkten, gap_c≥2 bei vier oder mehr (H6 §1 Kapazitätslemma); außerdem β_c−w_c≥2ρ′_c nach OBU Lemma B. t_c≤sichtbare Referenzdimension − Rang der nichttransversalen Labels. Mit den tatsächlichen Kernbudgets muss ein β_c-Tupel existieren, das (Q) erfüllt:
```
3(w_c+t_c)−β_c ≥ 17−j_c   (j_c = Zahl der unsichtbaren Referenzen in Farbe c).
```
Diese Prüfung nutzt die **tatsächlich ausgewählten** Labelorte, nicht deren maximale theoretische Anzahl. Die unbekannten k_{cP} werden in dieser letzten Budgetprüfung zugunsten eines potentiellen Verfahrens nur nach Farbe bilanziert, außer wo die Kernfarbe durch eine Nullkomponente vorgeschrieben ist.

### 3.5 Vollständiger Lauf

[N] `colour.cpp`: sämtliche 96 Stufe-B-Überlebenden. Die Punkt-Domänen enthalten alle Erweiterungen; sie werden in der Reihenfolge wachsender Zahl kompatibler Tripel besucht. Zwei lokale Tripel werden nur zusammengefasst, wenn ihre Inaktivmaske, ihre konkrete Farbspanntafel und der Überlappungswert identisch sind. Die weitere Prüfung umfasst exakte t/K-Preise, den gemeinsamen Kreuzrang sowie die drei farbweisen Brent- und Budgetbedingungen oben. Der Prüfer ist ein **notwendiger** Test, nicht die Rekonstruktion einer Brent-Zerlegung. Für sämtliche 96 Fälle erfolgt der vollständige Ausschluss:

| Größe | Wert |
|---|---:|
| gemeinsame Y-Wahlen | 393.216 |
| aktive rekursive Knoten | 233.968.704 |
| vollständige Aktivblätter | 20.477.952 |
| bereits Inaktivrang zu klein | 18.634.752 |
| Farb-Split-Aufrufe | 1.843.200 |
| rekursive Split-Knoten | 27.442.688 |
| verbleibende Blätter | **0** |

[H] Diese Rechnung ist der Schluss für die **gesamte neue 24er-Familie**, nicht nur die alte große-a-Lockerung. Der Rangtest kann für Lean mit einem gemeinsamen Fünferkoeffizientenatlas geschrieben werden; die große Zahl rekursiver Knoten zeigt jedoch, dass für den letzten Split noch ein kürzeres Zertifikat wünschenswert ist. Die acht Kapazität-sieben-Markierungen haben jeweils identische zusammengefasste Endresultate; es wurde **keine** bloß vermutete Symmetrie benutzt, sondern jede einzeln gerechnet.

## 4. Fünf alte k₂=2-Formen und übriger Rest

[N] FC9 wurde auch auf den fünf alten k₂=2-Formen (Zeilen 78–82 in der mit 0 beginnenden Passliste; β_U=22) mit Verlustbudget ≤2 vollständig gerechnet. Außerdem wurde die Lage j₀=3 bei allen zulässigen a vollständig erfasst, auch Verlust 3 bei a=6. Die 30.000 Lagen des ersten Teils reduzieren sich auf 24.194; davon fallen 1.344 am Inaktivrang, 3.218 an der Schlüsselkapazität und 1.244 am Gesamtspann. Bei sämtlichen fünf Formen mit j₀=3 bleiben nur a=3 und höchstens die zwei Markierungen ρ′=0/1 mit maximalen Ω_P=M_P. Besonders die Form (d,c,p₁,p₂;L)=(3,1,2,1;511,24,3) verliert außerdem den gesamten Zweig a=4,j₀=2. Bei den anderen vier wird dieser Zweig auf 61 bzw. 105 Faserlagen je ρ′ reduziert. Die Zahlen werden in `old2_strata.txt` vollständig aufgeschlüsselt. Diese Rechnung ist keine Farbauflösung; alle fünf Markierungen selbst bleiben.

[N/Ü] Bei den 54 älteren k₂=1-Formen und 152 injektiven Formen bleibt Teil VIII der Stand. Ein explorativer allgemeiner SMT-Split mit unbekannter Ω-Wahl lieferte in den fünf k₂=2-Fällen statisch kompatible Lockerungen; bei Stichproben der anderen beiden Familien blieb der Solver teils an einer Zeitschranke hängen, teils an einem positiven notwendigen Modell. Daraus wird kein Negativschluss gezogen. Der nächste Schritt ist nicht eine neue Aufzählung aller rechten Vektoren: die gemeinsamen Koeffizientenrichtungen J_* der älteren Familien müssen vor der eigentlichen Farbwahl einer weiteren strukturellen Reduktion unterzogen werden.

[H] Der im anderen Nachtbericht entwickelte Outputpreis ist für H6 mit **maximaler farbloser** Y-Hülle nicht allein wirksam. Sei T die binäre Hülle der generischen Transporter. Ihre fünf binären Koeffizientenkoordinaten ergeben hier die fünf Karten U→A; der geschränkte Kreuzspann L₀ hat Dimension 15−l. Sein tatsächlicher Outputüberschuss ist höchstens 17−(15−l)=2+l. Für die wirkliche B_U-Faser ist der Y-Ausgabekern gerade B_U (zwei Y-Labelklassen unabhängig); daher ergibt der Outputpreis
```
3 dim U − dim L₀ − dim B_U = 2−3k₂+l+a ≤ 2+l,
```
also genau die bekannte Schranke a≤3k₂. Die Outputquotientenmethode wird hier erst zusammen mit weiteren tatsächlichen Farb-/Faktoreinschränkungen stärker. Ein Test über sämtliche 235 maximalen Y-Hüllen fand keinen alleinigen Ausschluss (die maximalen Preise 0 oder 1 liegen unter dem verfügbaren Outputüberschuss 2 oder 3; `out_x3_pilot.py`). Das erklärt den Unterschied zum a_Ω=2,h*=0-Fall des V-h-Berichts, in dem der Outputüberschuss **null** ist.

### 4.1 Zusätzlicher kleiner Quotientensatz für 38 alte Formen

[H/N] Eine weitere Reduktion ergibt sich aus dem gemeinsamen Koeffizientenschnitt J_*. Weil A⊗J_* vollständig in U liegt, kann man diesen freien Block ohne Wahl physischer Rechten abquotientieren. Bei elf der älteren nichtinjektiven Formen (alle fünf k₂=2, sechs k₂=1) und 27 injektiven Formen haben alle M_P/J_* Dimension höchstens eins; die Y-Anker haben in diesen Quotienten keine freie Richtung, und für jeden aktiven Schlüssel ist der projizierte Rechtspaarwert fest. Quotientenbreiten sind 3, 1 bzw. 2. Die äußere Farbwahl ist damit je Punkt und Farbe ein Bit. Auf der projizierten B^E-Farbsumme gilt aus Lemma S die getrennte Reinheitsuntergrenze Σ_c dim pr(B_c)≥25−f(14−dim U_q), also 4,1 bzw.3. Prüfe für jede Bitmaske alle erlaubten projizierten Paarprodukte, beide Y, die kompatiblen aktiven Schlüssel und die inaktiven Dreier; τ(A⊗U_q) muss in ihrem Spann enthalten sein. Der Outputpreis OQ darf als weitere notwendige Bedingung eingesetzt werden: die Kreuzmatrizen des freien A⊗J_* verschwinden auf der Quotientensektion und geben 3 dim J_* unabhängige Outputformen; der verbleibende Outputüberschuss ist höchstens 17−3 dim J_*−dim L₀,quot.

[N] `jquot.py`: bei den fünf alten Zweikernformen 4.096 mögliche Bitmasken je Form → 61,61,7,7,16; bei den sechs alten Einkernformen acht → je drei Masken. Bei den 27 injektiven Formen sind je 512 Bitmasken möglich; die individuellen Restlisten/Zähler stehen in der Referenz. In jeder dieser 38 Markierungen gibt es noch eine projizierte Rangzeugenauswahl, bei der auch der VP-Preis s_Q≥2r_Q+5(14−dim U_q)−69 (χ nur durch 0 untersetzt) gilt. `jvp_pilot.py` sucht die erste solche Auswahl pro Markierung vollständig bis zum Zeugen; es behauptet keine Gesamtzählung der verbleibenden Faktormodelle. Die Quotienten-Bitmasken können der späteren Farbsuche als gemeinsame frühe Eingangsbedingung dienen. Der Weg ist hier kein vollständiger Ausschluss.

**Abbruchstand:** 24 neue Markierungen sind vollständig entfernt. In den alten fünf sind die genannten Strata entfernt; danach verbleiben 211 markierte Kernformen (5+54+152), jeweils mit den Bedingungen aus VIII §7 und den zusätzlichen FC9-/FS9-Bedingungen. Bei k₂=0 gilt ρ′=0, j₀=0, o_P=0; Σ b_P=g_U+j_* bleibt der kleine Defizitparameter. Eine vollständige Entscheidung von 14.3 oder 70 wird nicht behauptet. Alle Ausschlüsse, die auf Teil VIII zurückgreifen, bleiben bis zu dessen Gegenlesung entsprechend bedingt.

## 5. Reproduktion, Eingangsgrenze und Gegenproben

ZIP: eigene frühere Eingangstabellen (`h5-input.txt`, `pointbudget.txt`, `h5injective.txt`, `normold.txt`, `normnew.txt`), kein fremder Bericht und kein `CLAUDE.md`. `slot.py` reproduziert zuerst die alten Passzeilen; `fibres.py`, `prepare.py`, `colour1.cpp`, `colour.cpp`, `filter.py`, `old2_strata.py`, `summary.py` prüfen die hier genannten Zahlen. Reproduzierbar mit Python 3, C++17, POSIX-sh, zwei gleichzeitig laufenden Markierungsjobs; Referenzen und SHA256SUMS ohne Zeiten. Die Programme behandeln höchstens die fünfdimensionalen Koeffizienten und ihre Punkt-/Kreuzräume, keine Faktorliste in Breite 14.

Gegenprüfungen: Die absichtlich schwächere Stufe B lässt noch 96 Belegungen der farblosen Punktfasern durch, während Stufe C alle beseitigt; das ist eine echte Relaxations-Gegenprobe. Der getrennte 79er-Brenttest und die absichtlich entfernte Outputrichtung im gemeinsam gelieferten Nachtprüfer dienen als Positiv-/Negativkontrollen der neuen allgemeinen Outputtechnik. `fibre_audit.py` prüft die Unterraumaufzählung und affine Schlüsselrechnung unabhängig (siehe ZIP).

Der vollständige POSIX-Prüflauf wurde mit gesetztem PYTHONSAFEPATH und zwei parallelen Markierungsjobs am Stück ausgeführt. Rückgabecode 0; alle Referenzdateien identisch. Keine Laufzeiten in den Referenzen.
