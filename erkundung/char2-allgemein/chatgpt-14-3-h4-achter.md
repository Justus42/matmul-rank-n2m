Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 H4 außen: Präfixrang, gemeinsamer Relationsquotient und Siebener-Farblift

Dot (ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Nachgerechnet (Lesestand):** [ad0725d5ceaed2e8c36feae9d00853621c8d07d1](https://github.com/Justus42/matmul-rank-n2m/commit/ad0725d5ceaed2e8c36feae9d00853621c8d07d1), der laut GitHub-Pfadhistorie erste Commit auf main mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4-achter.md`. Die Register und Programme sind von diesem festen Commit gelesen. Prüfsummen im ZIP. Nur gelesen; keine Änderung am Repo.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsamer Präfixrang für Auswertung und K4; bei einem zusätzlichen Relationskanal ein Sättigungsfilter mit drei Geraden | Hergeleitet | Alle H4-Achter und -Siebener unter den unten genannten Eingängen |
| Asymmetrische Achter: **12 980 → 4 034** Code-γ-Graph-Slot-Wahlen | Nachgerechnet | 8 946 vollständig negative Wahlen; 2 433 CAP, 1 601 mit einer noch nicht vollständigen Richtungsbelegung |
| Roher Hebungstest an sämtlichen 1 601 zuerst erreichten Richtungsbelegungen | Hergeleitet, nachgerechnet | 55 184 lokale Rohmodelle, 1 448 affine Labelsysteme mit Lösung, **0** mit vollständigem Brent-Ziel im gemeinsamen Oberraum. Andere Orientierungen derselben Wahlen bleiben möglich. |
| Symmetrische Achter/Siebener: **25 420 → 17 284** Code-γ-Wahlen, **321 756 → 253 507** Shape-Inzidenzen | Nachgerechnet | 908 verbliebene Shapes unverändert; ältere und neue Filter gemeinsam, CAP nicht als Ausschluss |
| **Profil 9, zweites Koeffizientenmuster (1,2,4,8,3,5,9), γ=1, ganz ausgeschlossen** | Hergeleitet, nachgerechnet | Siebener t=8,j=13: vollständiger Suchbaum mit 768 Blättern, 16 Bahnen à 48; 49 152 Slotversuche, 14 336 lokale Rohmodelle, kein affines Rohlabelsystem mit Lösung |
| Profil 9, erstes Muster (1,2,4,8,1,3,13), γ=1 | Nachgerechnet | CAP bei 3 000 000 Knoten; zusätzlicher 24-facher Symmetriepilot bei 5 000 000 Knoten ebenfalls CAP; alle sieben Shape-Lagen weiter behalten |
| **48 ursprüngliche Zweige und 10 Rohgraphen bleiben.** | Nachgerechnet | Keine der acht ursprünglichen Masken fällt ganz; die 1 036 Quotientenregisterzeilen bleiben, die zusätzlichen gemeinsamen Register sind wesentlich kleiner. |

**Hergeleitet:** Der neue Hebel ist nicht ein weiterer unabhängig gelöster Skalarschnitt. Aus der gemeinsamen Rohrelation kann man schon bei einer teilweise gewählten Fano-Orientierung die zulässige Auswertungskern-Dimension sowie die Unabhängigkeit der reinen und Kreuztensoren erzwingen. Im Einfehlerfall wird die tatsächliche Relation bei Sättigung auf genau drei binäre Geraden beschränkt. Der Siebener zeigt erstmals, wie der alte Transporter über den richtigen Fehlerannullator wieder benutzbar wird. Der vollständige Ausschluss des zweiten Siebenermusters benötigt am Ende die rohen, gemeinsam gelifteten Labelgleichungen.

## 1. Eingänge und gemeinsame Notation

**Übernommen.** CA = `erkundung/char2-allgemein/`. KLB = `CA/chatgpt-14-3-h4-klebung.md`, §§1–5, mit seinen Registern. TR = `CA/chatgpt-14-3-h4-transporter.md`, insbesondere §§2–4 und §4.1. G = `CA/chatgpt-14-3-h4-gruppencode.md`, R = `CA/chatgpt-14-3-h4-rest.md`, NB = `CA/chatgpt-14-3-h4-nichtbinaer.md`: die in KLB §1 angegebenen Eingänge (IH₁₄), A–H, K, L, K4, KV, KM, N; K4 aus `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §3. Ich übernehme die dortige U-Normalform, Punktdirektheit, tatsächlichen BR- und Labelgleichungen, Fix-U-Graphen, den vollständigen Koeffizientenraum- und Quotientenregistereingang sowie dessen Vertreterzuordnung. Die vorausgehende Klebung ist nach Auftrag noch nicht gegengelesen; die ganze Kette wird hier nicht erneut geprüft. Kein R₂(14), kein H5 oder H6.

**Übernommen.** A=F₂³, X=F₂¹⁴. U=ℰ(X)=A⊗M+⟨4⊗η⟩, M vierdimensional, η=1, γ∈M\{0}; ker ℰ=⟨e⟩. X₀=ℰ⁻¹(A⊗M) hat Dimension 13. In beiden Achterlagen ist X_in=X₀, beim Siebener j=dim X_in∈{12,13}. Die 23 reinen Pfade liefern 46 reine Produkte, die 17 Ω und sechs Y bilden die übrigen Produkte. Bei g=κ sind die Gruppentupel der κ inaktiven Ω unabhängig. Die drei Rechte einer inaktiven Ω sind x_i,y_i,z_i=x_i+y_i, ihre drei verschiedenen Punkte p_i,q_i,r_i=p_i+q_i; ℰ(x_i)=p_i⊗ν_i, ℰ(y_i)=q_i⊗ν_i mit demselben ν_i∈M\{0}. Die Farbgruppen W_(c,p) sind punktdirekt, d.h. zwei verschiedene Gruppen haben keinen gemeinsamen Nichtnullrechtsvektor. Die reinen Tensorgruppen p⊗W_(c,p) sind direkt; die Kreuzklassen q_i⊗x_i sind unabhängig modulo dem vollen reinen Tensorraum (K4). Alle Gleichungen werden in den binären Koordinaten der älteren Normalform benutzt.

**Übernommen.** Die native H-Keilkarte ist 1↦η, 2↦η+γ, 3↦γ. Die native und aktive Labelgleichung (L) lautet in den drei Farben für ein gemeinsames Schlüsseltupel mit Label t_c:

```
p_c⊗v_c + [t_c,e₁] P⊗r_c + [t_c,e₂] Q⊗s_c ∈ B_c,
B_c = ⊕_p p⊗W_(c,p), P=1, Q=2.
```

Die unteren BR-Relationen sind übernommene echte Punkt-/Labelwerte; für die neuen Skalarfilter wird nur ihre Bildgleichung verwendet. Für eine rechte Produktkoordinate b(p,q;x,y)=(p⊗x,p⊗y,q⊗x,q⊗y) sind die Brent-Ziele τ(v)=(0,v,v,0). Die drei nativen Produkte in einem Paket am Punkt P sind b(0,P;r₁+r₂,r₁), b(P,0;r₀,r₀+r₂), b(P,P;r₀,r₁), entsprechend Q. Diese Formeln sind KLB §§1–2, TR §4 entnommen.

## 2. Ansatz 1: ein notwendiger Rang schon für jedes Präfix

### 2.1 Der formale Paarraum

**Hergeleitet.** Setze n=κ=g (alle hier vorliegenden Profile) und α:F₂ⁿ→M, e_i↦ν_i. Die genau in den einzelnen Farbgruppen gültigen Codes L_c⊆ker α bestimmen

```
L = (L₀,0) + (0,L₁) + diag L₂,
V = F₂^(2n)/L,  dim V = j+δ,  δ=t−g.
```

Die tatsächliche Abbildung V→X_in hat Kern R̄=R_hat/L, Dimension δ. Jede einzelne tatsächliche Farbgruppe ist auf ihrem formalen Gruppenspann injektiv: andernfalls wäre ein weiteres Wort im zugehörigen vollständigen Gruppencode L_c. Die formalen Endpunkte sind a_i=(e_i,0) mod L, b_i=(0,e_i) mod L, a_i+b_i. Die wirkliche Auswertung E auf V muss durch V/R̄ faktorisieren.

Für eine teilweise vergebene gemeinsame Orientierung sei V_J der Spann der bereits gewählten formalen Endpunkte. Dann gilt

```
dim V_J − rank(E|V_J) ≤ δ + 1.                         (P_E)
```

Denn der Gesamtkern von E hat Dimension höchstens δ+1: nach dem Quotientieren um R̄ hat die wirkliche Auswertung auf X_in höchstens den eindimensionalen Rohkern. Die Einschränkung eines linearen Kerns ist ein Unterraum desselben. Der Rangtest gilt auch vor der Kenntnis der restlichen Orientierung. Man darf insbesondere bei t>g nicht δ=0 einsetzen.

**Hergeleitet.** Sei G_J die Liste der vom Präfix erzeugten formalen Rechtsgruppen, P_J ihr reiner Tensorenspann, K_J der Spann von P_J und den bisherigen q_i⊗a_i. In jeder tatsächlichen Fortsetzung muss gelten

```
dim P_J = Σ_(c,p) dim G_J(c,p),
dim K_J = dim P_J + |J|.                               (P_K)
```

Die dimensionsweise Obergrenze ist per Konstruktion gegeben; die umgekehrte ergibt sich nach dem wirklichen Quotienten aus der Injektivität jeder einzelnen Gruppe, der reinen Direktheit und K4. Ein weiterer Quotient kann einen fehlerhaften formalen Rang nicht vergrößern. Ebenso darf ein Nichtnullvektor nicht in zwei verschiedenen formalen Gruppen liegen. Sein Bild bliebe in beiden Gruppen nichtnull. Der Präfixprüfer hält diese Gruppen als tatsächliche Unterräume desselben formalen Paarquotienten fest.

**Hergeleitet.** GL₃(F₂) permutiert gleichzeitig sämtliche Punkte und erhält (P_E), (P_K), Gruppenränge und f₁. Für den *reinen* Rangtest, der keine festen Graphpunkte benutzt, darf deshalb die erste Orientierung auf (1,2) normiert werden. Solange alle gewählten Punkte in ⟨1,2⟩ liegen, fixiert die Restgruppe 1 und 2 und permutiert die vier Punkte außerhalb dieser Ebene transitiv. Der erste außerhalb auftretende Punkt darf zu 4 gemacht werden. Danach ist keine weitere Normierung nötig. Für die spätere Prüfung mit festen Graphpunkten werden die wirklichen orientierten Paare dagegen nicht durch diese Eichung identifiziert.

### 2.2 Der gesättigte Einfehlerfall

**Hergeleitet.** Sei δ=1. Erreicht ein Präfix in (P_E) die Differenz zwei, so ist sein Auswertungskern H bereits der volle mögliche Gesamtkern. R̄ ist eine der drei Geraden ⟨d⟩⊆H, d≠0. Für jede solche Gerade muss gelten

```
K_J ∩ (A⊗⟨d⟩) = 0.                                    (Q_K)
```

Andernfalls hätte K_J im tatsächlichen Rechtsquotienten kleineren Rang als in (P_K) erzwungen. Weil ⟨d⟩ eindimensional ist, ist jedes Nichtnulltensor in A⊗⟨d⟩ von der Form p⊗d, p≠0; die sieben Einzelmitgliedschaftstests sind exakt. Ferner darf kein d=x+y mit Nichtnullvektoren x,y aus verschiedenen bereits besetzten Gruppen vorliegen: ihre Bilder würden gleich. Wenn alle drei d an einer dieser Bedingungen scheitern, scheitert das ganze Präfix. Dieser Zusatz ist kein hypothetisches Zählen von Fehlerdimensionen, sondern benutzt die tatsächlich erzwungene gemeinsame Linie.

**Nachgerechnet.** Der unabhängige Python-Prüfer `controls.py` konstruiert 2 280 kleine erlaubte Rohquotienten und vergleicht die direkten Quotientenränge mit (Q_K) und der Gruppenschnittbedingung. Das ist eine Kontrolle der linearen Algebra, nicht die Behauptung, diese generischen Rohbeispiele seien Brent-Modelle. Eine zweite Gegenprobe transformiert ein solches Modell in allen 168 GL₃-Rahmen und vergleicht die Ränge unabhängig. Die absichtlich falsche Bedingung, schon im formalen Einfehlerraum müsse dim ker E≤1 gelten, wird an einem expliziten linearen Zweikern/Einlinienquotienten erkannt. Der Negativlauf muss genau die vorgesehene Assertion auslösen.

## 3. Asymmetrische Achter (vier Masken 215, 241, 265, 286)

### 3.1 Richtungsfilter für den zweiten Slot

**Übernommen/Nachgerechnet.** Hier κ=8, j=13, t=g=8, β=(6,7,10), w=(6,7,9), b=(6,7,8). Beide Slots liegen in Farbe 2, mindestens einer hat η-Bit eins und liegt an Punkt 4. In allen 12 980 übernommenen Registerzeilen gilt L₂=0 und L₀∩L₁=0 (als Wortmengen lediglich der Nullvektor im Schnitt). Dies ist im Rohmodell die Bedingung für die Unabhängigkeit der acht z_i: ein diagonaler formaler Relationsvektor (s,s) liegt genau dann in L, wenn s in L₀∩L₁ liegt. Der alte Farb-2-Rechtsspann Z₀ hat somit Dimension acht.

**Hergeleitet.** Fixiere einen η-Slot u. Wegen w₂=9 liegt das andere Slotrecht v in Z₀+⟨u⟩. Hat v η=0, dann v∈Z₀; haben beide η=1, müssen beide an Punkt 4 liegen und v+u∈Z₀. In beiden Fällen besitzt der zusätzliche η-freie Vektor x (v bzw. v+u) das Auswertungsbild p⊗ν an dem zweiten Slotpunkt p. Er darf nicht im alten Spann seiner Gruppe liegen, denn die Gruppendimensionssumme steigt in dieser Farbe um zwei. Weiter darf p⊗x nicht im Spann der bisherigen reinen und Kreuztensoren liegen: beide neuen reinen Pfade müssen die gesamte alte Unabhängigkeit erhalten. Die stärkere Punktdirektheitsprüfung fordert für jede andere Gruppe G' zusätzlich x∉G_slot+G' (sonst wäre nach Erweiterung ein Gruppenschnitt entstanden). Dieser Test benötigt nicht die Koeffizienten der beiden η-Slots.

Im tatsächlich rekonstruierten X₀ genügt es, die 32 Möglichkeiten x=p⊗ν+εe, ν∈F₂⁴, ε∈F₂, auf Z₀-Mitgliedschaft und die genannten Bedingungen zu prüfen. Für beide η-Slots ist das gleiche Argument mit x als Differenz gültig, da sie in derselben Gruppe liegen. Ein positives x ist noch keine vollständige Slotbelegung.

### 3.2 Vollständige kleinere Register und begrenzte Wahlen

**Nachgerechnet.** Der normalisierte reine Rangtest (P_E),(P_K) auf allen 971 Code-γ-Gruppen des asymmetrischen Registers (keine Graphbindung in diesem Test) hat 62 188 tatsächlich betretene Knoten; 839 der 12 980 Wahlzeilen fallen, 12 141 bleiben (keine CAP in diesem reinen Test). Die zweite Rechnung verwendet die wirklichen Fano-Orientierungen, die alten h=1-Transporter-Skalartabellen für Schnitte vom Gewicht ≤4, die wirklichen erzwungenen Gruppengleichheiten und die disjunkten γ-Zeugen aus KLB §3. In jedem vollständigen oder teilweise belegten Schnitt bleiben nur nachweislich in der alten Tabelle zulässige Fortsetzungen; der neue Präfixrang wird gleichzeitig gehalten. Am Blatt wird §3.1 geprüft. Für jede Wahl sind höchstens 5 000 Knoten erlaubt. Bei Erreichen der Grenze wird die ganze Wahl als CAP behalten.

| Stufe | Anzahl |
|---|---:|
| Eingang, echte Graph-Slot-Wahlen | 12 980 |
| In vollständigen Bäumen des wirklichen Orientierungstests negativ | 8 928 |
| CAP in diesem Test | 2 451 |
| Erstes Richtungsmodell vorhanden | 1 601 |
| Schnitt mit dem reinen Rangtest | **4 034** |
| davon CAP | **2 433** |
| davon Richtungsmodell | **1 601** |

Die 18 zusätzlichen Streichungen sind CAP des wirklichen Orientierungstests, die separat im vollständigen Rangtest fallen. Also folgt keine Streichung aus einer Suchgrenze. Der wirkliche Orientierungstest betrat 18 828 971 Knoten, der neue Präfixpreis verwarf 44 031 447 Versuche an Auswertung und 856 764 an den reinen/Kreuztensoren. Die stärkere f₁-Bedingung an der Slotrichtung wurde an allen 1 601 Richtungsbelegungen erneut geprüft; sie streicht auf diesem Register keine weitere Zeile. `witnesscheck.py` prüft die vollständigen 1 601 Orientierungen unabhängig aus den übernommenen Codewortlisten: tatsächliche Gruppenränge, f₁, Auswertungsrang 12, reiner Rang 21, Kreuzrang 29, sowie Existenz der Slotrichtung in der rechten Farb-2-Hülle.

### 3.3 Roher Gruppen- und Brent-Lift: was daran noch fehlt

**Hergeleitet.** Weil δ=0 und E Rang 12 hat, ist sein formaler Kern über L eindimensional. Wähle eine binäre Form f auf dem Paarindexraum, die auf L null ist und auf einem Komplement in ker E zu L nichtnull. E zusammen mit f liefert die wirklichen X₀-Koordinaten. Alle anderen solchen Wahlen unterscheiden sich um eine gemeinsame Scherung um e. Fixiert man auch die äußere Richtung η über den ersten η-Slot, kann dessen e-Bit auf null normiert werden; das zweite e-Bit bleibt frei. Für jedes x aus §3.1 und jeden der 16 M-Werte des ersten Slots wird der zweite M-Wert durch x bzw. x+u festgelegt. Die beiden Möglichkeiten des zweiten e-Bits werden geprüft, auch wenn dadurch eine Wahl mehrfach gezählt wird; eine wirkliche Hebung fehlt in dieser Aufzählung nicht.

Die Rohgruppen müssen die exakten β- und w-Ränge, f₁ und K4 erfüllen. Für jede solche Wahl wird das gesamte aktive Labelsystem (L) modulo den tatsächlichen B_c gleichzeitig eliminiert: sechs native Korrekturen (je vier M-Bits und ein e-Bit), neun aktive Korrekturen (je ein gemeinsamer Viererwert und zwei e-Bits). Die η-Korrektur ist für jeden Schlüssel aus der überlieferten H-Karte eindeutig bestimmt. Die unteren BR-Gleichungen bleiben in diesem letzten Test bewusst entspannt; das vergrößert die Lösungsmenge und kann keinen echten Modellkandidaten entfernen.

Jede affine Lösung liefert 15 noch fehlende Produkte. Für eine bestimmte Lösung w₀ und eine Basis k_i des homogenen Kerns nehmen wir alle Produktwerte an w₀ sowie die *einzelnen Produktdifferenzen* zu w₀+k_i, dazu die feststehenden 54 Basisprodukte. Da die linken Faktoren feststehen, sind die einzelnen Produkttensoren in den rechten Korrekturvariablen affin-linear. Dieser Spann ist daher ein Oberraum jeder tatsächlichen Produktauswahl. Fehlt darin auch nur eines der 42 Ziele τ(A⊗X), ist die konkrete Rohwahl unvereinbar mit Brent. Eine positive Oberraumprüfung wäre kein 69er.

**Nachgerechnet.** Für jede der 1 601 erstmals erreichten Richtungsorientierungen wurden die wirklichen Slot- und Rohgruppenvarianten nach dieser Herleitung geprüft: 55 184 lokale Rohmodelle (mit Wiederholungen durch Kandidatendarstellungen), 1 448 affine Labelsysteme mit Lösung, null Oberräume mit allen Brent-Zielen. In 1 436 der 1 448 positiven Labelsysteme sind allerdings alle drei Ziele der e-Kernrichtung bereits im Oberraum; in zwölf weiteren fehlt das dritte e-Ziel. Ein universeller Ausschluss *nur* an dieser einen Kernrichtung folgt daraus nicht.

Alle 1 601 ersten Modelle scheitern also. **Das streicht nicht die 1 601 Code-Graph-Wahlen:** der erste Orientierungstreffer wurde jeweils festgehalten; andere Orientierungen derselben Wahl müssen noch vollständig geprüft werden. Der direkte Rohvollbaumversuch mit größerem Budget wurde wegen der Suchkosten abgebrochen, ohne eine Wahl daraus zu streichen. `asym-rest-new.txt` enthält genau die 4 034 verbleibenden Wahlen mit ihrem alten Zeilenindex und neuem Kennzeichen 1=CAP, 2=erste Richtung vorhanden, diese erste Rohhebung negativ. Das ist die genaue Hängestelle der vier asymmetrischen Masken; eine echte Faktorliste ist nicht gefunden.

## 4. Ansatz 2: symmetrischer Achter und die übrigen Siebener

**Nachgerechnet.** Die vollständige alte Codeaufzählung und ihr skalarer E-Oberraumfilter werden mit denselben Koeffizientenmultimengen, denselben 14 Profiltypen und denselben 916 Shape-Signaturen reproduziert; die ursprünglichen Shape-Anzahlen sind identisch. 908 Shapes waren bereits nach dem Klebungsbericht besetzt. Die 25 420 Code-γ-Wahlen des alten Registers entsprechen 16 236 geordneten Codewahlen.

**Hergeleitet.** Der normalisierte Rangtest aus §2 wird unabhängig von den γ-Wahlen je Code angewandt. Die vollständige Grenzprüfung bei δ=1 benutzt (Q_K) und den Gruppenschnitt aus §2.2. Für tatsächlich vergebene Farbgruppen, die keinen Slot besitzen, in denen jedoch aus BR ein reiner γ-Wert gefordert wird, muss γ in der Hülle der inaktiven ν dieser Gruppe liegen. Bei zwei verschiedenen solchen Gruppen der gleichen Farbe müssen zwei disjunkte Indexmengen mit ν-Summe γ existieren. Die γ-Zeugen sind somit notwendige gemeinsame Träger, nicht separate Möglichkeiten je Farbe. Der statische Test verwirft bei fehlender disjunkter Darstellung nur solche Shapes ohne beide benötigten Ergänzungsslots. Der reine Rangtest behält jede Codewahl bei Erreichen seiner 20 000er Grenze.

**Nachgerechnet.** Reiner Rangtest: 378 Codewahlen vollständig negativ, sieben CAP, 15 851 mit einer Rangbelegung; 665 137 besuchte Knoten und unter anderem 34 465 durch den Einlinien-Sättigungstest verworfene Präfixfortsetzungen. Die statische Prüfung ergibt 25 006 Code-γ-Wahlen (315 074 Shape-Inzidenzen). Für die vier Achtertypen 11–14 wird eine zweite, wirkliche Orientierungsklebung mit den alten E-Skalarbedingungen bei h=0 und h=1 auf den tatsächlichen Fano-Punktmengen ausgeführt. Die Punktmengen werden aus denselben Orientierungen gebildet; die Slot-Oberräume sind weiterhin nur vergrößerte Räume. Alle abgeschlossenen Schnitte bis Gewicht vier werden mit der wirklichen Punktmenge abgefragt. Für jedes γ gelten die erzwungenen reinen γ-Träger gleichzeitig, einschließlich der disjunkten Träger der beiden Anforderungen in Farbe 2. Dabei wird (P_E) bei δ=1 korrekt mit δ+1, nicht mit eins ausgewertet. Für jeden Code-γ-Baum gilt die Grenze 10 000 Knoten. CAP lässt die ganze jeweilige Shape-Anfangsmaske stehen. Ein vollständiger positiver Präfixbaum enthält lediglich eine notwendige Orientierung, nicht schon eine tatsächliche Slot-/Brent-Hebung.

Die wirkliche Achterklebung betreten 161 463 442 Knoten; ihre 13 990 positiven oder capped Code-γ-Wahlen werden mit dem statischen Register geschnitten. Die Gesamtbilanz nach zusätzlicher Siebenerprüfung (§5) steht unten. Die Zahlen sind nicht die Zahl der ursprünglichen H4-Zweige.

| Profil (KLB Nummer) | Code-γ vorher | Code-γ jetzt |
|---:|---:|---:|
|0|103|101|
|1|948|936|
|2|948|936|
|3|103|101|
|4|948|936|
|5|23|21|
|6|181|181|
|7|181|181|
|8|20|20|
|9|2|**1**|
|11|4 157|1 993|
|12|3 644|1 827|
|13|11 694|8 048|
|14|2 468|2 002|
|Summe|25 420|**17 284**|

**Nachgerechnet.** In den symmetrischen Achterprofilen bleiben nach dem Schnitt 1 889, 1 685, 6 882 und 1 689 capped Code-γ-Wahlen (11,12,13,14); die übrigen 104,142,1 166,313 Wahlen haben mindestens eine notwendige Orientierung. Die zuerst genannten CAP sind nicht gestrichen; für sie fehlen vollständige Bäume. Bei den übrigen symmetrischen Siebenern 0–8 fehlt weiterhin die gemeinsame Rohhebung mit mehreren Slots bzw. die vollständige Orientierungsklebung. Der vollständige gemeinsame Slotkoeffizienten- und Roh-Brent-Lift wurde nicht aus den positiven E-Schnitten hergeleitet.

## 5. Ansatz 3: der Siebener mit einem zusätzlichen Relationskanal (Profil 9)

### 5.1 Der Transporter im tatsächlichen Annullator

**Übernommen/Nachgerechnet.** κ=7, j=13, t=8, g=7, b=(7,7,7), L_c=0. Zwei Slots in Farbe 2, mindestens ein η-Slot an 4. Es gibt sieben Shape-Lagen (neun konkrete η-Muster), Graph 909. Die zwei Koeffizientenmultimengen aus KLB §4.3 sind exakt

```
N₁ = (1,2,4,8,1,3,13), γ=1;
N₂ = (1,2,4,8,3,5,9), γ=1.
```

**Hergeleitet.** Im gesättigten Präfix H aus §2.2 hat jede noch zulässige Gerade einen Generator d=(a,b), a,b∈F₂⁷. Der Farbtransport auf dem formalen Paarraum ist (α(a),α(b)), weil z_i=x_i+y_i die dritte Farbkomponente mit d₂=d₀+d₁ trägt. Sei J_D=⟨α(a),α(b)⟩, dim J_D≤2. Wähle eine Nichtnullform φ auf M, φ(J_D)=0. Dann faktorisiert T_φ durch den tatsächlichen Quotienten V/⟨d⟩=X_in. Es gibt eine solche φ mit Auswertungsgewicht auf den sieben ν höchstens vier: der Annullator hat Dimension mindestens zwei und sein Auswertungscode ist injektiv; Mindestgewicht fünf einer binären Zweidimension würde mindestens 5+3=8 Plätze verlangen (Griesmer). Man kann alle 15 Formen prüfen; benutzt werden hier alle solchen φ mit Gewicht≤4, deren sichtbare Indizes bereits vollständig belegt sind. Das macht die notwendige Prüfung schon im Präfix möglich. Die drei möglichen d werden nicht farbweise separat festgelegt; jeder Zweig muss wenigstens eine gemeinsame Gerade und gemeinsame η-Musterauswahl behalten.

**Hergeleitet.** Der rechte skalare Quotient ist
```
Z = im(E_φ, T_φ, η_X) ⊆ F₂³⊕F₂²⊕F₂.
```
Da X_in=X₀, erzeugen die sichtbaren Inaktiven dessen Bild aus (p,1,0),(q,2,0), und die A-Projektion ist ganz A. Erweitere T_φ auf X, indem sein Wert auf dem ersten η-Slot null gewählt wird. Für den zweiten Slot werden die beiden T_φ-Bits frei gelassen. Die beiden skalaren M-Koeffizientenbits am jeweiligen Punkt bleiben frei. Das zweite Slotbild muss im Spann der inaktiven Bilder und des ersten η-Slots liegen, da diese Rechten X aufspannen. Beide η-Bits können bei Punkt 4 eins sein, ansonsten nur der äußere Slot; die drei η-Muster bei gleicher Slotgruppe werden bis Vertauschung der beiden gleichen Slots abgedeckt. Es wird nicht angenommen, dass T schon im ganzen Rohraum global faktorisiert.

Mit h=φ(γ) (beide Werte möglich), derselben nativen/aktiven H-Karte und den freien T-Bits werden das skalare aktive Labelsystem und die projizierten unteren BR-Gleichungen gleichzeitig aufgestellt. Für die so erzielten affinen rechten Lösungen muss der Produktspann die Ziele τ(A⊗Z) enthalten und nach (IH₁₄) mindestens 5dim Z haben (dim Z≤6). Zuerst wird der affine Oberraum geprüft, bei höchstens zwölf freien Bits werden sämtliche tatsächlichen Lösungen des entspannten Quotienten geprüft. Andernfalls bleibt ein positiver Oberraum als möglich. Der Prüfer ist `sevenscalar.h`, auf tatsächlichen abgeschlossenen Schnitten nach Punktmenge, h, Slotpunkt und η-Bit gecacht. Im wirklichen DFS werden nach Sättigung alle drei Linien mit (Q_K), f₁ und diesen Bedingungen geprüft. Eine Shape-Lage bleibt nur bei einer gemeinsamen Linie mit einer gemeinsamen Slot-η-Wahl über allen beendeten Schnitten. Vor Sättigung wird diese zusätzliche Prüfung nicht erzwungen.

### 5.2 Vollständige Entscheidung des zweiten Musters

**Nachgerechnet.** Mit 3 000 000 Knoten je Anfangscode bleibt N₁ capped. N₂ wird vollständig durchlaufen. Zunächst lieferte N₂ einen einzigen Shape-Typ (beide Slots an Punkt 4, Shape 121). Für eine vollständige Ausschlussentscheidung wurde ausdrücklich die Abkürzung „erster positiver Treffer genügt“ für N₂ ausgeschaltet. Der zweite Durchlauf erzeugt **alle** 768 notwendigen Orientierungstreffer in 634 247 besuchten Knoten; keine CAP. 4 146 skalare T-Tests (260 positiv; keine bloß wegen >12 Freiheitsbits behaltene Lösung), 742 920 durch den gesättigten Quotientenfilter verworfene Fortsetzungen. Alle 768 Treffer haben dieselbe Shape 121. Die Folge des ersten Durchlaufs wird dabei nicht als Vollauflistung missverstanden.

**Hergeleitet/Nachgerechnet.** N₂ besteht aus γ=1 und den drei Paaren {2,3}, {4,5}, {8,9}. Die M-Automorphismen mit festem γ können die drei Paare beliebig permutieren und jeden der drei gewählten Basisvektoren 2,4,8 um γ verändern. Die 3!·2³=48 Abbildungen sind invertibel und erhalten die Koeffizientenmenge. Sie fixieren γ und werden durch η↦η auf N erweitert; die H-Keilkonstanten, linken Punkte und Labels bleiben fest. Sie stellen nur eine gemeinsame rechte Basisänderung und Umordnung der inaktiven Indizes dar. Deshalb bleibt die wirkliche rohe Hebbarkeit jeder Shape unter ihnen unverändert. `sevenorbits.py` ermittelt aus allen 768 vollständigen Treffern genau 16 Bahnen, alle der Größe 48; die Shape-Masken werden über jede Bahn vereinigt.

**Hergeleitet.** Je Bahnvertreter werden alle drei Linien im zweidimensionalen formalen Auswertungskern als tatsächliche Relationslinie genommen. Wie in §3.3 wird E mit einem Formwert f auf einem Komplement zu dieser Linie zu den wirklichen X₀-Koordinaten gehoben. Beide Slots liegen an 4; der erste η-Bit eins, der zweite η-Bit null oder eins (Vertauschung der gleichen Slots deckt alle drei ursprünglichen η-Muster ab). Die beiden M-Koeffizienten sind frei, der erste e-Wert wird durch Wahl der äußeren Scherung null genommen, der zweite ist frei. Es folgen die wirklichen Gruppenränge β=w=(7,7,9), f₁ und K4; dann sämtliche aktiven (L)-Gleichungen im gemeinsamen Rohquotienten, diesmal mit zehn aktiven Schlüsseln. Die sechs nativen und zehn aktiven Rohkorrekturen werden mit gemeinsamen 90 binären Variablen angesetzt. Die unteren BR-Rohbedingungen werden dabei entspannt. Alle Lösungen hätten daher auch dieses System erfüllen müssen. Ein negatives affines System genügt; bei einem positiven wäre zusätzlich der echte Brent-Zielspann des affinen Oberraums zu testen.

**Nachgerechnet.** Der unabhängige Python-Rohlift `sevenrawall.py` prüft alle 16 Bahnvertreter, alle 48 Relationslinien, alle 49 152 Slotvarianten. 14 336 erfüllen die lokalen Gruppen- und Kreuzbedingungen. Keines dieser Modelle besitzt auch nur eine gemeinsame affine Lösung der rohen aktiven Labelgleichungen. Zusätzlich wurde an je einem tatsächlichen lokalen Rohmodell aus allen 16 Bahnen die gesamte rechte Labelbedingung unabhängig durch direkte Spaltenelimination ausgewertet: alle 16 rechten Seiten fehlen im Spann der 90 Differenzspalten (`sevenrawcheck.py`, nicht die sukzessive Zeilenelimination des Hauptprüfers). Es ist also gar kein weiterer Brent-Spanntest nötig. **Damit fällt N₂ vollständig**, nicht nur sein erster Orientierungstreffer. Der erste Code N₁ bleibt mit sämtlichen sieben Shapes im Restregister, da sein 3-Millionen-Knoten-Baum nicht vollständig durchlaufen wurde.

**Hergeleitet/Nachgerechnet (gezielte Gegenprobe am ersten Muster).** Bei N₁ sind die beiden gleichen Koeffizienten 1 an den Indizes 0 und 4 vertauschbar. Die Koeffizienten 2 und 3 sind durch den M-Automorphismus 2↦3 (γ fest) vertauschbar. Die drei Koeffizienten 4,8,13 mit Summe γ können unabhängig davon beliebig permutiert werden: je zwei ihrer Bilder bilden zusammen mit γ und 2 eine Basis. Alle diese 2·2·6=24 Indexsymmetrien sind durch gemeinsame rechte Basisänderungen beziehungsweise Vertauschung der gleichen Inaktiven zulässig. Da L_c=0, darf die Orientierungsliste innerhalb jeder der drei Gruppen aufsteigend normiert werden. Der zusätzliche Pilot `run-n1.sh` prüft nur N₁ mit dieser Normierung: 5 000 000 Knoten, null vollständige Treffer, 1 680 575 Sättigungs-Verwerfungen, 15 729 skalare Tests, dennoch CAP. Er streicht also weiterhin keine Shape. Das ist ein weiterer exakter negativer Teilbaum, keine vollständige Entscheidung.

## 6. Exakter Rest und Abbruch

**Nachgerechnet.** `ref/asym-rest-new.txt` (4 034 Zeilen) und `ref/sym-rest-new.txt` (17 284 Zeilen) sind die wesentlich verkleinerten gemeinsamen Register. In letzterem stehen je Zeile die Profilnummer, γ, Koeffizientenliste, drei vollständige Gruppenwortlisten, 16 Shape-Maskenwörter und zwei Prüfkennzeichen: reiner Rangtest 1=CAP, 2=Rangbelegung; wirkliche Orientierungsklebung -1=nicht in diesem Durchlauf behandelt, 0=notwendiger Treffer in einem vollständigen Baum, 1=CAP. Die Shape-Inzidenzen sinken von 321 756 auf 253 507. Die genaue Zuordnung zu den alten Zeilen erfolgt über den Originalzeilenindex bzw. den vollständigen Code-γ-Schlüssel, nicht über bloße ähnliche Parameter.

Die alten Originalzweige werden nur gestrichen, wenn sämtliche ihnen in der Vertreterabbildung zugeordneten Graphen leer sind. Bei der Zuordnung des Quotientenregisters wird der ursprüngliche Index aus dem älteren Register auf den vollständigen aktuellen Modellsatz abgebildet; ein Graph-/Slot-/η-Modell fällt erst, wenn alle zugeordneten Shapes leer sind. Die Prüfung umfasst alle aktuellen Modelle, keine nichtzuordenbare Restzeile. Tatsächlich bleiben alle 908 Shapes, alle 1 036 Quotientenregisterzeilen, alle zehn Graphen und alle 48 ursprünglichen Zweige. Die vier asymmetrischen Masken haben je einen Achter; die übrigen vier Masken 656,689,727,757 haben je zehn Achter und einen Siebener. Keine behauptete vollständige H4-Entscheidung.

**Hergeleitet:** Die genaue Hängestelle ist jetzt nicht mehr der Präfix-Auswertungsrang oder eine unabhängig neu gewählte Farbform. Bei den asymmetrischen Achtern fehlt für 2 433 CAP die vollständige gemeinsame Orientierungsklebung; zu den 1 601 übrigen Wahlen müssen nach der negativen ersten Rohhebung sämtliche weiteren Orientierungen überprüft werden. Die symmetrischen Achter benötigen denselben globalen Roh-Slotlift und im Einfehlerzweig die richtige gemeinsame Relationsgerade. Der engste verbleibende Siebener t=8,j=13 ist nur N₁: derselbe Sättigungs- und Transporterfilter, aber der Baum ist noch capped. Bei den anderen Siebenerprofilen sind die bis zu vier Slots und die größere gemeinsame Quotientenauswahl weiterhin offen. Kein binärer 69er, keine Lean-Ausführung, keine Gegenlesung durch ein weiteres Modell.

**Hergeleitet (zusätzliche enge Struktur für N₁).** Die beiden gleichen ν=γ müssen verschiedene linke Fano-Geraden haben. Denn bei gleicher Gerade hat E auf den vier formalen Endpunkten dieser zwei Ω Rang zwei, also bereits den vollen möglichen Zweikern. Eine tatsächliche Relationslinie darin hätte Träger auf höchstens zwei Ω. Das ist bei L_c=0 unmöglich: jeder Nichtnullvektor innerhalb eines formalen Ω-Paars ist eines seiner drei Rechte. Eine solche Relation würde entweder ein Recht töten, zwei Rechte derselben Gruppe identifizieren (weiteres L_c-Wort), oder zwei Rechte verschiedener Gruppen identifizieren (f₁). Bei verschiedenen Fano-Geraden schneiden sich deren zweidimensionale linke Spanne in genau einem Punkt. Daher erzeugt die Differenz der zwei zu diesem gemeinsamen Punkt gehörenden Rechte bereits eine feste formale Auswertungsrelation d₀; ihr tatsächliches Bild ist e, nicht null. Die gesuchte tatsächliche Relationslinie ist folglich nie ⟨d₀⟩. Für die spätere rohe Labelprüfung steht insbesondere der Farbwert D_col(d₀) als die Summe der zwei betroffenen Farbrichtungen mal γ fest. Diese Struktur wird durch den bisherigen Sättigungstest berücksichtigt, ist dort aber noch nicht als frühe rohe Referenz benutzt worden.

**Vermutet (nächster engster Angriff, kein Eingang).** N₁ zuerst mit der bereits eingeführten 24-fachen Symmetrie und der so feststehenden e-Referenz früher in den rohen Labelgleichungen weiterbehandeln. Der Erfolg bei N₂ kommt aus der gemeinsamen Relation, gefolgt von einem wirklichen Rohlabelwiderspruch. Bei N₁ ist damit klar, welche Prüfung noch zu vervollständigen wäre; eine Übertragung des Ausschlusses von N₂ ohne diese Prüfung ist nicht gedeckt.

## 7. Reproduktion

**Nachgerechnet.** Das ZIP enthält die notwendigen selbständigen Programme, die übernommenen Eingaberegister, die neuen Restregister, Referenzen, Prüfsummen und zwei unabhängige algebraische Gegenproben samt absichtlich verfälschter Bedingung. Die 1 601 Orientierungszeugen sind als vollständige lokale Präfix-/Richtungsmodelle protokolliert, nicht als Faktorlisten. Es werden nur die angegebenen notwendigen Prüfungen in den restlichen Zeilen behauptet. `run.sh` benutzt POSIX-sh, C++17 und Python 3 (Standardbibliotheken), setzt PYTHONSAFEPATH=1 und führt höchstens zwei rechnende Prozesse parallel aus. Am Ende werden die Referenzen einschließlich der neuen Register verglichen. Keine fremden Berichte oder CLAUDE.md im ZIP.

**Nachgerechnet (Laufvermerk):** Der vollständige frische POSIX-Replay mit `PYTHONSAFEPATH=1 sh run.sh` endete mit Rückgabecode 0 und byteidentischen Referenzen einschließlich aller finalen Register. Gemessene Realzeit: 11m42.496s. Der zusätzliche separat ausgeführte N₁-Pilot `run-n1.sh` endete ebenfalls mit Rückgabecode 0 und Referenzvergleich, Realzeit 1m39.704s. Die unabhängige Spaltenkontrolle der 16 Bahnen wurde separat mit Rückgabecode 0 nachgerechnet. Compilerwarnungen betreffen lediglich den nicht aufgerufenen umbenannten alten main-Wrapper.
