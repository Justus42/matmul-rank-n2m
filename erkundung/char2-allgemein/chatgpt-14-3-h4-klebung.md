Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 H4: Klebung der Koeffizientenschnitte, gemeinsamer Bildlift

Dot (ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Nachgerechnet (Lesestand):** `b260f92e0e4faeac82b2c11fdc6b2449902f419e` ([Commit](https://github.com/Justus42/matmul-rank-n2m/commit/b260f92e0e4faeac82b2c11fdc6b2449902f419e)), erster Commit auf der Main-Linie mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4-klebung.md` laut GitHub-Pfadhistorie. Die übernommenen Register, Eingabedateien des vorherigen Fix-U-Lifts und die kleinen Skalartabellen wurden einzeln gegen diesen Lesestand byteweise verglichen. Prüfsummen im ZIP. Nur gelesen; keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle 172 Neunerzweige β=w=(7,7,9) ausgeschlossen; 23 Rohgraphen fallen.** | Hergeleitet, nachgerechnet | κ₀=9, g=t=9, unter den Eingängen; vollständige Enumeration, kein CAP |
| Gemeinsamer Slotpreis und Klebung über Formen mit φ(γ)=0 **und** φ(γ)=1 | Hergeleitet, nachgerechnet | 75 408 Code-γ-Slot-Wahlen mit nichtleerer notwendiger Graphmaske → **0** |
| 25 080 lokal geliftete, gelabelte Inaktivmodelle, jeweils gemeinsamer Bildtest | Nachgerechnet | Alle ohne Bildlösung, also gar kein roher Brent-Lift mehr nötig |
| Asymmetrische Achter, β=(6,7,10) | Hergeleitet, nachgerechnet | 96 702 tatsächlich betretene Code-γ-Graph-Slot-Wahlen; 83 722 ohne Lösung in der Relaxation, 11 572 CAP, 1 408 mit Bildlösung; die vier Zweige bleiben |
| Symmetrische Achter/Siebener: neuer erzwungener Rohblocktest und gemeinsamer skalarer Bildtest **auch bei t>g** | Hergeleitet, nachgerechnet | 916 Graph-Slot-Signaturen, davon 8 ohne Code-γ-Wahl, 64 konkrete η-Modelle in 16 Registerzeilen fallen |
| Siebener t=8, j=13 (Profilnummer 9 im lokalen Register) | Nachgerechnet | 13 → **2** Koeffizientenmuster, jeweils γ=1; sieben Slot-Signaturen, neun η-Modelle; kein vollständiger Ausschluss |
| **Rest: 48 statt 220 Zweige, 10 statt 33 Rohgraphen, 1 036 statt 1 075 qregister-Zeilen.** | Nachgerechnet | 44 Achter, 4 Siebener, alle acht Masken noch vertreten |

**Hergeleitet (Kern):** Für einen wirklichen Neuner stammen die kleinen Skalarquotienten von denselben neun Fano-Orientierungen. Außerdem ist der zusätzliche Slot ein einziger Vektor des vierdimensionalen Koeffizientenraums; die binären Slotwerte in allen Formen sind seine Auswertungen. Die vorherige Rechnung verwendete nur Formen, die die Keilebene töten, und nur die abstrakten erzwungenen Gruppengleichheiten. Die jetzige Rechnung erzwingt zusätzlich die Formwerte auf der Keilebene, den gemeinsamen Slot, die tatsächlichen Orientierungen über alle Schnitte und zwei gleichzeitige reine γ-Anforderungen. Nach dieser Klebung widersprechen sämtliche Neuner der gemeinsamen Bild-Labelgleichung. Die übrigen Breiten werden nicht durch Übertragung der Neunerformel gestrichen.

## 1. Übernommene Eingänge und Notation

**Übernommen.** CA = `erkundung/char2-allgemein/`. G = `CA/chatgpt-14-3-h4-gruppencode.md`, insbesondere §§1, 3–6; T = `CA/chatgpt-14-3-h4-transporter.md`, insbesondere §§1, 2.2, 4.1 und 6; R = `CA/chatgpt-14-3-h4-rest.md`, §§1–3; NB = `CA/chatgpt-14-3-h4-nichtbinaer.md`. Dazu (IH₁₄), Sätze A–H, K, L, K4, KV, KM, N in der dort eingeführten Form, K4 aus `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §3. G ist laut Auftrag nicht gegengelesen. Ich behandle diese Kette und die mitgelieferten Register als Eingänge; keine neue Prüfung der gesamten H4-Kette, kein R₂(14), keine Arbeit an H5 oder H6.

**Übernommen.** A=F₂³, X=F₂¹⁴; 23 reine Pfade, 46 Paarprodukte, 17 Ω und sechs Y in zwei wirklichen Dreierpaketen, Paketpunkte P=1,Q=2. Die gemeinsame Keilebene hat Basis 1,2 in der ursprünglichen Fünfbitdarstellung. Setze η=1, γ=3, M=⟨3,4,8,16⟩ in N=F₂⁵; die tatsächliche γ-Karte wird später frei in M gewählt. Es gilt

```
U = ℰ(X) = A⊗M + ⟨4⊗η⟩, dim U=13,
X₀ = ℰ⁻¹(A⊗M), dim X₀=13, dim ker ℰ=1.
```

Der Rohkern heiße ⟨e⟩. Für κ≥8 ist X_in=X₀, für κ=7 ist j=dim X_in∈{12,13}. Die Farbgruppen W_(c,p) sind rechts punktdirekt, d.h. zwei verschiedene Gruppen haben keinen gemeinsamen Nichtnullrechtsvektor (f₁≤1). Die zugehörigen p⊗W_(c,p) sind im reinen Tensorraum direkt. Für inaktive Ω gilt

```
p_i,q_i ≠ 0, p_i ≠ q_i, r_i=p_i+q_i,
x_i+y_i=z_i,
ℰ(x_i)=p_i⊗ν_i, ℰ(y_i)=q_i⊗ν_i, ν_i∈M\{0},
ℰ(z_i)=r_i⊗ν_i.
```

Die Kreuzklassen sind unabhängig modulo dem reinen Tensorraum (K4). D_col wertet die Gruppe in Farbe c mit d_c⊗ν aus, d=(1,2,3) im binären Zweierraum. Für g=t faktorisiert D_col über X_in; für g=t=9 über ganz X. Diese Unterscheidung wird unten eingehalten.

**Übernommen.** Die Labelgleichung (L) beider Pakete lautet für die Rechte der drei Farben eines Schlüssels mit Label t_c:

```
p_c⊗v_c + [t_c,e₁] P⊗r_c + [t_c,e₂] Q⊗s_c ∈ B_c.
```

Die unteren Relationszeilen BR der Fix-U-Graphen sind echte erzwungene Punkt-/Labelwerte, nicht beliebige Elemente einer Oberraumsumme; insbesondere erzeugt eine Linearkombination bei demselben Punkt und Label 0 einen wirklichen reinen Gruppenwert. G §3.1 benutzt genau diesen Eingang. Die Rechtsproduktform ist b(p,q;x,y)=(p⊗x,p⊗y,q⊗x,q⊗y); Brent-Ziele τ(v)=(0,v,v,0). Die drei nativen Produkte eines Pakets an P sind b(0,P;r₁+r₂,r₁), b(P,0;r₀,r₀+r₂), b(P,P;r₀,r₁), analog an Q.

**Nachgerechnet.** `prepgraph.py` liest die vollständigen übernommenen Fix-U-Basisgraphen und Schlüssellisten, `native2.py`, `smallnative.py`, `symnative.py` berechnen die nativen affinen Keilabschnitte. Die 23 Neunergrafen haben IDs 881–906 ohne 890, 898, 904 (und ohne weitere IDs außerhalb der tatsächlich gelesenen Liste: vollständig 881,882,883,884,885,886,887,888,889,891,892,893,894,895,896,897,899,900,901,902,903,905,906). Die zehn übrigen sind 793,794,809,810,890,898,904,907,908,909. Das Register enthält die Abbildung der vier Maskenvertreter auf die Originalzweige; nicht alle Zweige sind verschiedene Fix-U-Graphen.

## 2. Ansatz 1: vollständige Klebung für κ₀=9

### 2.1 Die skalaren Schnitte mit sichtbarer Keilebene

**Hergeleitet.** Für κ=9 und β=w=(7,7,9) gilt g=t=9, j=13, b=(7,7,8), ein einziger Slot der Farbe 2 am Punkt 4. Wähle eine Koeffizientenform φ≠0 auf M und setze φ(η)=0. Notiere h=φ(γ). Die affine Lage des tatsächlichen Slots lässt sich schreiben als

```
ℰ(slot) = 4⊗(η+m), m∈M,
a = φ(m).
```

Der volle T-Transporter faktorisiert; im rechten Quotienten

```
Z = im(x ↦ ((id_A⊗φ)ℰ(x), (id_{F₂²}⊗φ)T(x), η_X(x)))
      ⊂ F₂³ ⊕ F₂² ⊕ F₂
```

erzeugen die sichtbaren Inaktiven, d.h. S_φ={i:φ(ν_i)=1}, die Rechten (p_i,1,0),(q_i,2,0), und deren Summe. Die übrigen fallen in den Quotientenkern. Doppelte sichtbare Orientierungen erzeugen dieselben Quotientenprodukte. Weil ℰ(X₀)=A⊗M, spannt ihre A-Projektion ganz A. Der zusätzliche Slot hat Bild (4a,3a,1). Dies ist genau G §5.1, aber diesmal mit beliebigem h∈{0,1}.

**Hergeleitet.** Die übernommene native Keillösung hat feste H-Komponente und eine freie M-Korrektur am jeweiligen Paketpunkt. Die beiden aktiven Rechte haben feste H-Twists plus dieselbe freie M-Koeffizientenkorrektur an ihren linken Punkten. Unter φ wird aus der H-Komponente der γ-Anteil mal h; der η-Anteil bleibt als eigene Koordinate erhalten. Die eindeutige η-Korrektur des aktiven Schlüssels ist dieselbe wie bei T §3.1, sie verändert den γ-Anteil nicht, da φ(η)=0. Daher sind für native Rechte drei binäre Variablen (ausgerichteter skalarer M-Wert, zwei Tφ-Bits), für aktive Ω fünf (ein gemeinsamer M-Wert und je zwei Tφ-Bits) hinreichend. Beide Tφ-Auswertungen sind im Test frei, nicht als identisch angenommen. In jedem Fall muss der resultierende rechte Vektor im selben Z liegen.

Zusätzlich zu (L) für die aktiven Schlüssel werden die übernommenen unteren BR-Zeilen in der Projektion auf A⊕⟨η_X⟩ geprüft. Für BR-reine Labelnullwerte, die im Rohraum nicht vollständig bestimmt sind, wird also **nicht** ein beliebiger Rohkernel-/T-Wert festgesetzt. Gerade dieser schwächere Bildtest ist hier zulässig. Die reinen Projektionsgruppen werden aus denselben sichtbaren Orientierungen und demselben Slot gebildet.

**Hergeleitet.** Für jedes Z muss der projizierte Produktspann sämtliche τ(A⊗Z) enthalten. Da dim Z≤6, liefert (IH₁₄) zusätzlich Rang≥5 dim Z. Die Projektion ist ein wirklicher rechter Quotient; die Untergrenze wird nur in der kleineren Breite benutzt. Ein positiver Quotient ist kein 69er. Ein negativer Quotient für eine einzige tatsächliche φ schließt die ganze ursprüngliche Wahl aus.

### 2.2 Endlicher neuer Skalarregistertest

**Nachgerechnet.** `prepplus.py` baut die H- und η-Konstanten für genau die 23 Graphen. `scalarplus.cpp` zählt alle Orientierungsmengen der Größe 2,3,4 aus den 42 geordneten Paaren (p,q), p≠q. Mengen mit nichtsurjektiver A-Projektion fallen. Es bleiben 123 921 verschiedene Mengen. Für jede werden h=0,1 und a=0,1 geprüft. Das sind 495 684 Prüfungen je Graph. In jeder Prüfung: gemeinsames lineares System für native, aktive und untere Labelgleichungen, dann zunächst maximaler Quotientenproduktspann über ein affines Lösungsmodell und, wenn nötig, sämtliche einzelnen affinen Lösungen mit dem wirklichen Rang- und Brent-Zieltest. **Keine Suchgrenze** in diesem Lauf.

Das vereinigte Register `plusrest.raw` hat 15 203 Zeilen. Eine Zeile enthält h, Graphbitmaske, a, dim Z, die sortierte Menge von Orientierungs-IDs. IDs sind lexikographisch (p,q) für p,q∈{1,...,7}, p≠q, ab 0. Die h=0-Positivfälle sind durch die unabhängige Kontrolle unten sämtlich im alten Skalarregister nachgewiesen. Die h=1-Tests sind der neue Kanal; sie sind erheblich schärfer als die reine h=0-Klebung.

### 2.3 Der gemeinsame Slot ist ein Vektor, kein freies Bit je Schnitt

**Übernommen.** Aus G §4.1: α:F₂⁹→M, e_i↦ν_i, ist surjektiv. L_c ist der farbweise Gruppencode, dim L_c=(2,2,1) und L_c⊆ker α. Im Paarraum (erste neun x-Koeffizienten, dann neun y-Koeffizienten)

```
L=(L₀,0)+(0,L₁)+diag L₂, dim L=5.
```

Da j=13 und t=g, ist L genau der Rohrelationskern. Die 134 α-Multimengen bis GL₄ und freien Indexpermutationen werden mit `coeff.cpp` erneut erzeugt und byteweise mit der übernommenen Liste verglichen. Alle 2-,2-,1-dimensionalen Subräume des fünfdimensionalen ker α werden aufgezählt, die Schnitt-, K4- und Lemma-S-Filter von G §4 angewandt. Die beiden ersten Farben werden geordnet gehalten. In jedem L_c erzwingen die minimalen Nichtnullworte Gruppengleichheiten; bei zwei gleichen Farbetiketten folgt auch die dritte Gleichheit. Alle Dimensions- und Koeffizientenpreise aus G bleiben stehen.

**Hergeleitet.** Für jede überlebende Codewahl und jede mögliche γ≠0 werden sämtliche 15 Formen mit Gewicht |S_φ|≤4 benutzt. Mindestens eine existiert (schon in ann γ, G §5.1, Griesmer). Für jedes m∈M (16 Möglichkeiten) müssen die aus demselben m stammenden a-Werte `a=φ(m)` zugleich in allen Tabellen des zutreffenden h und derselben Graphbitmaske erlaubt sein. Auf der abstrakten Gleichheitsebene erzeugt `slotforced.py` dafür die geordneten, auch wiederholten Orientierungsmuster: für eine positive Menge V und s=|S_φ| werden **alle surjektiven Abbildungen** der s Plätze nach V geprüft. Die Gruppenrelationen dürfen nicht nach Schnitt oder Farbe neu gewählt werden.

**Nachgerechnet.** Nach dieser gemeinsamen Slotprüfung sind noch **75 408** Code-γ-m-Wahlen mit nichtleerer Graphmaske vorhanden (eine Wahl wird einmal gezählt, nicht pro Graph). Das ist die Eingabemenge der nächsten Klebung, keine Anzahl von Tensorzerlegungen. Zum Vergleich G §5.3: dort 1 908 220 Code-γ-Wahlen je typischem Vertreter, noch ohne gemeinsames m und ohne h=1.

### 2.4 Klebung der wirklichen Fano-Etiketten

**Hergeleitet.** Für jede solche Wahl seien p_i,q_i, p_i+q_i die noch unbekannten tatsächlichen drei Farbetiketten. Wir wählen **einmal** jede Orientierung aus den 42 Möglichkeiten und behalten sie in allen Schnitten. Der DFS-Baum `joint.h` beachtet drei Bedingungen:

1. Jede durch L_c erzwungene Gleichheit ist einzuhalten. Zwei Inaktive mit demselben ν und derselben Orientierung sind unmöglich: die Differenz ihrer x- und y-Rechte liegt jeweils in ⟨e⟩. Ist eine Differenz e, so liegt e in zwei verschiedenen Gruppen (bei einer nichtnulligen Differenz zugleich in der dritten, bei beiden nichtnulligen in den ersten beiden); f₁ verbietet das. Sind beide null, sind die Gruppentupel gleich, entgegen g=κ.
2. Für jeden schon teilweise belegten Schnitt S_φ ist die Menge der tatsächlich schon vergebenen Orientierungen eine Teilmenge einer positiven Tabellenmenge V für exakt diesen h,a und Graphen. Sind k der s Plätze vergeben, müssen noch mindestens |V\V_seen| Plätze frei sein. Diese Bedingung ist exakt für die Möglichkeit einer surjektiven V-Zuordnung unter den bereits vergebenen Werten (die Gruppengleichheiten werden unabhängig zusätzlich geprüft). Bei voller Belegung ist es exakt die Tabellenmenge. Die Schlüssel enthalten die Zahl der vergebenen Plätze und die Menge der verschiedenen Werte; Wiederholungen werden also nicht versehentlich als zusätzliche Richtungen gezählt.
3. Aus den Labelnullkombinationen der BR-Zeilen an einem festen Punkt folgt in allen 23 tatsächlichen Graphen γ in der Koeffizientenhülle der Farbe 2 an p=5 und p=6 (`purereq.py`). Der einzige Slot liegt an 4 und kann diese Punkte nicht ergänzen. Für jeden der beiden Punkte muss es deshalb eine Teilmenge der ν_i mit Summe γ geben. Man darf sie inklusionsminimal wählen: sie ist dann linear unabhängig (andernfalls entfernt man einen nichtleeren Nullsummanden). Erweitere jede solche Indizesmenge zur Vereinigung der in Farbe 2 erzwungenen Gleichheitsblöcke. Für die beiden Punkte müssen die erweiterten Mengen disjunkt sein. Alle disjunkten Paare werden als bitweise Zeugenregister geführt; jeder DFS-Schritt entfernt nur solche Paare, die mit dem tatsächlichen r_i unvereinbar sind. Dies ist ein gemeinsames Zeugenpaar, nicht ein je Schnitt neu gewähltes Paar.

**Hergeleitet.** Beim vollständigen Tupel wird E auf dem formalen Paarraum durch die Spalten p_i⊗ν_i und q_i⊗ν_i gebildet. Es muss Rang 12 haben. Die tatsächlichen Punktgruppen sind nun feste Indexmengen. Der Überschuss des Koeffizientenkerns über L_c ist über alle Gruppen höchstens einer (G §4.2); kein Nichtnullwort eines L_c ist in einer einzigen Gruppe einer anderen Farbe erlaubt (K4). Beide Bedingungen werden auf den nun tatsächlichen, nicht bloß erzwungenen Gruppenträgern nochmals geprüft.

### 2.5 Rohrekonstruktion und entscheidender gemeinsamer Bildlift

**Hergeleitet.** Da L exakt der Rohkern ist, ist der Rohlift bis auf eine gemeinsame Scherung eindeutig. E hat im formalen 18-Raum Kern sechs, L darin Dimension fünf. Wähle f:F₂¹⁸→F₂ mit f|L=0 und f nichtnull auf ker E/L. Dann ist (E,f) auf F₂¹⁸/L injektiv und liefert die tatsächlichen rechten Koordinaten in X₀. Jede andere solche Wahl unterscheidet sich um eine Form auf im E: das ist nur eine gemeinsame Scherung um e. Kein Rohkernelbit wird auf 0 gesetzt. Die erzwungenen Gruppencodes L_c werden in die tatsächlichen rohen Gruppen gehoben; geprüft werden Gruppenränge (7,7,8), Farbrechtsspanne (7,7,8), reine Direktrangzahl 22, f₁ und K4 für alle neun Kreuzklassen. Die zugehörigen 44 reinen Faktoren und neun Inaktiven haben Rang 53.

**Hergeleitet.** Aus dem so bestimmten Modell erhält man die exakten drei B_c-Bildräume p⊗p⊗V_(c,p). Füge den einzigen Slot mit E-Bild 4⊗(η+m) hinzu. Für die Keilkarte 1↦η, 2↦η+γ, 3↦γ gilt: die sechs nativen M-Korrekturen und die acht gemeinsamen M-Korrekturen der aktiven Ω sind die freien Unbekannten, jeweils vier Bits. Die unteren BR-Relationen und sämtliche aktiven (L)-Gleichungen werden als **ein einziges affines lineares System modulo der drei tatsächlich vorliegenden B_c-Bildräume** geschrieben. Hier ist m bereits aus §2.3 fest. Der Test `checkimg` in `rawlift.h` benutzt Eliminierung der vier lokalen aktiven Variablen und hält alle entstehenden Bedingungen an die gemeinsamen nativen/Slotgrößen fest. Der mögliche η-Anteil einer Residuenzeile muss vom einzigen tatsächlichen Slot stammen. Eine unabhängige Spaltenversion unten schreibt stattdessen alle 56 freien nativen/aktiven Bits gleichzeitig, mit bereits eingesetztem Slot.

Ein negatives Resultat dieses Systems genügt, weil eine wirkliche Zerlegung sämtliche dieser Bildgleichungen erfüllen müsste. Das wäre auch ohne Prüfung der rohen BR-Kernelwerte zwingend. Für ein positives System wäre der nächste Schritt der gemeinsame rohe Brent-Oberraum aus G §3: affine Basisvariationen der einzelnen Produkte, gleicher Slot und gemeinsame rechte Faktoren. Dieser ist implementiert, wurde aber wegen des folgenden Resultats nicht nötig.

**Nachgerechnet.** `joint.cpp` und `joint.h` führen die vollständige Klebung durch. Die pro Wahl vorhandene deterministische Knotenschranke 20 000 wird als CAP behandelt und niemals als Ausschluss; folgende Tafel zeigt ausdrücklich, dass sie bei **keiner** Neunerwahl erreicht wird.

| Stufe | Anzahl |
|---|---:|
| Code-γ-Slot-Wahlen nach §2.3 | 75 408 |
| tatsächlich betretene Suchknoten | 24 300 068 |
| vollständige Orientierungstupel vor allen lokalen Blattfiltern | 30 272 |
| lokale Rohmodelle mit gültiger Graphbitmaske | 25 080 |
| zusätzliche lokale Rohmodellfehler in letzter Prüfung | 0 |
| gemeinsame Bildsysteme mit Lösung | **0** |
| CAP-Wahlen | **0** |
| ausgeschlossene Wahlen | **75 408** |

Die 25 080 Einträge sind die tatsächlich geprüften gelabelten Modelle, keine angeblich verschiedenen GL-Bahnen. `image-models.txt` enthält jede einzelne Koeffizienten- und Orientierungsanordnung, die rohen x_i,y_i, γ,m und die zu testende Graphmaske. Für alle 23 Graphen wurde die Bildprüfung wirklich erreicht. `joint-register.txt` ist leer. Damit sind alle 23 Graphen und über die übernommenen Vertreterabbildungen **alle 172 ursprünglichen Neunerzweige** ausgeschlossen. Kein Schluss aus einer Suchgrenze.

**Nachgerechnet (Gegenproben):** `controls.py` prüft unabhängig mit Python-Integern:

- alle 328 230 positiven h=0-Graphinzidenzen sind in den zugehörigen älteren positiven Skalarregistereinträgen enthalten (Zuordnung über vollständige Schlüssel und η-Tupel);
- alle 25 080 rohen Modelle haben die richtigen E- und Rechtsränge und die geforderten drei Gruppenränge; die aus den x/y-Rechten gelesenen E-Tensoren stimmen einzeln;
- für jeden der 23 Fix-U-Graphen ein eigenes Modell: direkte Spaltenelimination des gesamten nativen/aktiven Systems, ohne die sukzessive Eliminierung des C++-Programms, jeweils keine Lösung;
- absichtlich verfälschte Bedingung: die B_c-Bildräume werden durch den ganzen Tensorraum ersetzt. Dann existiert eine Bildlösung, die Negativkontrolle scheitert mit `AssertionError: false full-group image condition detected`. Der Replay verlangt genau diesen Fehler.

## 3. Ansatz 2: asymmetrischer Achter mit zwei Slots

**Übernommen/Nachgerechnet.** Vier Originalzweige der Masken 215,241,265,286; gemeinsamer unterer Vertreter mit vier Graphen 793,794,809,810 (qindex 9). β=(6,7,10), w=(6,7,9), b=(6,7,8), j=13, g=t=κ=8; L_c hat Dimension (2,1,0). Zwei Slots liegen beide in Farbe 2, einer oder beide tragen η, beide η-Slots zwingend am selben Punkt 4. Es gibt sieben Slotmultimengen, neun konkrete η-Modelle (`asym-slots.txt`). Die vier Graphen haben jeweils vier reine γ-Gruppenanforderungen in Farbe 2, an den vier Punkten einer affinen Fano-Ebene.

**Hergeleitet.** T_in faktorisiert auf X_in=X₀, nicht notwendig auf X. Für φγ=1 benutze trotzdem den Quotienten aus §2.1, indem Tφ von X₀ linear auf X fortgesetzt wird. Die Fortsetzung darf am ersten η-Slot auf null normiert werden. Der zweite Slot erhält einen beliebigen der vier Tφ-Werte, muss jedoch im selben Z liegen. Beide Slotkoeffizienten sind frei binär, und ihre tatsächlichen η-Bits kommen aus dem Register. Diese Rechnung ist eine Relaxation beider rohen Slotwerte, kein Schluss T(ker E)=0. Der volle Quotientenrang und sämtliche Brent-Ziele werden wie in §2.2 getestet, nun mit neun aktiven Ω. Alle positiven kleineren Orientierungsmengen sind gespeichert (`smallplus.cpp`).

**Hergeleitet.** Eine reine γ-Anforderung an einer Gruppe ohne Slot muss aus Inaktiven kommen. Der einzige η-tragende Slot kann keine η-freie Anforderung erfüllen, außer gemeinsam mit einem zweiten η-Slot derselben Gruppe. Der andere Fall ist ein η-freier zweiter Slot, der höchstens seine eigene Gruppe ergänzt. Somit müssen mindestens drei der vier γ-Punktgruppen von Inaktiven geliefert werden; die allenfalls entlastete Gruppe ist aus den tatsächlichen η-Bits eindeutig. Die minimalen γ-Darstellungen werden wie in §2.4 auf die erzwungenen Gruppenblöcke erweitert und diesmal als drei-/vierfach disjunkte Zeugenfamilien gemeinsam gehalten.

**Nachgerechnet.** `asymfilter.cpp`, `asymjoint.h` verwenden dieselben übergeordneten Koeffizienten-/Codefilter, die kleinen φγ=1-Schnitte soweit Gewicht≤4, die wirklichen Orientierungsetiketten und die disjunkten γ-Zeugen. Beim vollständigen Tupel wird Rang E=12 und der tatsächliche Gruppenkoeffizientenpreis geprüft. Im gemeinsamen Bildlift werden zuerst die Slots großzügig zu sämtlichen M-Richtungen ihrer Gruppen erweitert. Besteht das, werden die tatsächlichen 16×16 Slotkoeffizienten eingesetzt; die η-Bits sind fest. Die drei Gruppenspann-Summenränge im Bild dürfen die Rohbudgets nicht überschreiten und insgesamt höchstens eins darunterliegen. Denn der Rohkernel e kann wegen f₁ in höchstens einer Gruppe vorkommen. Für jede Wahl werden die unteren und aktiven Labels mit gleichen sechs nativen Korrekturen und neun gemeinsamen aktiven Korrekturen geprüft. Es wird hier **nicht** behauptet, dass ein positiver Bildlift auch roh oder Brent-verträglich ist.

| Rechnung | Anzahl |
|---|---:|
| Skalarpositive Orientierungsmengen, graph-/slotmarkiert | 5 194 |
| tatsächlich betretene Code-γ-Graph-Slot-Wahlen | 96 702 |
| ohne Bildlösung auf vollständig durchlaufenen lokalen Bäumen | 83 722 |
| CAP (je lokaler Baum 5 000 Knoten; alle behalten) | 11 572 |
| mindestens eine tatsächliche Bildlösung | 1 408 |
| Rest (Code-γ-Graph-Slot-Wahlen) | 12 980 |

Weitere Wahlen verwerfen die Vorfilter (fehlender kleiner Schnitt, fehlende disjunkte γ-Zeugen). Der vollständige Rest ist `asym-code-rest.txt` (eine Zeile pro Wahl: Graph-ID, Slotindex, γ, Kennzeichen 1=CAP / 2=Bildlösung, acht ν, danach jeweils Zahl und Liste der Worte der drei L_c). Der früher wörtlich entkommene Zeilentrenner der C++-Datei `asym-register.txt` wird im Replay zu tatsächlichen Zeilen normalisiert und die normalisierte Datei ebenfalls verglichen. Die graph-/slotgenauen Anzahlen stehen in `asymfilter.err`. Keine der vier Originalzeilen wird gestrichen. Die 1 408 Fälle benötigen den rohen Hebungs- und Brent-Test; die 11 572 CAP-Fälle zusätzliche Etikettenrestriktionen oder exakte Vervollständigung. Einen Pilot des anschließenden rohen Tests habe ich wegen der zu großen Suchkosten abgebrochen; aus ihm folgt kein Ausschluss.

## 4. Ansatz 3: weitere Achter und die Siebener ohne fälschliche Transporterannahme

### 4.1 Erzwungene Rohblöcke, auch im zusätzlichen Relationsquotienten

**Hergeleitet.** Allgemein κ=7,8, L=(L₀,0)+(0,L₁)+diag L₂. Der formale Paarraum modulo L ist ein Oberraum des tatsächlich gespannten X_in. Sein weiterer Relationsquotient hat Dimension t−κ, die höchstens zwei ist. Vor der Bestimmung dieses Quotienten bilde ich für jeden erzwungenen Gleichheitsblock seinen rechten Spann im formalen Paarraum modulo L. Ein Nichtnullvektor eines solchen Spanns kann beim tatsächlichen Quotientieren **nicht** verschwinden, sonst wäre eine weitere Gruppenrelation in L_c entstanden. Insbesondere bleibt eine nichttriviale Überschneidung zweier erzwungener Rechtsblöcke verschiedener Farben nichttrivial; f₁ verbietet sie. Das gilt auch dann, wenn der Transporter noch nicht faktorisiert.

Die erzwungenen Blöcke innerhalb derselben tatsächlichen Gruppe bilden eine direkte Summe: eine Relation zwischen ihnen würde ein minimales L_c-Wort enthalten, das bereits die Gleichheitsblöcke verbinden müsste. Für einen Spann R von bis zu drei erzwungenen Blöcken mit dim R≤11 sind deshalb die im formalen Paarquotienten berechneten Summen der Blockintersektionen untere Schranken der tatsächlichen Gruppenintersektionen. Denn der Quotient kann R verkleinern, aber keine Richtung in einem einzelnen Block töten. Somit ist eine Verletzung von f(R)≤2dim R−1 (Lemma S) im formalen Raum auch im tatsächlichen Raum eine Verletzung. So darf man die alte Untergrenze nicht durch eine unterstellte Gleichheit R_hat=L ersetzen.

**Nachgerechnet.** `rawblock.h` wird in `symfilter.cpp` vor dem neuen Skalarfilter für sämtliche 14 übrigen Profilarten benutzt. Der zusätzliche Test streicht 234 Codewahlen bei Profil 13 (κ=8,t=8,b=(7,7,7)); in den anderen Profilen ist er gegenüber den vorherigen Filtern redundant. Keine Suchgrenze; geprüft werden alle Ein-, Zwei- und Dreierblockspannen der angegebenen Dimension. Er ist nicht die vollständige Enumeration aller Rohrelationen oder aller Teilräume.

### 4.2 Skalarer Bildpreis, ohne Tφ

**Hergeleitet.** Für den allgemeinen kleineren Rand verzichte ich ausdrücklich auf Tφ. Verwende nur die Projektion (Eφ,η_X) in einen Viererraum. Für φ≠0 hat E(X₀) volle A-Projektion; im Siebener mit j=12 müssen die Inaktiven allein nicht die ganze A-Projektion erzeugen. Deswegen werden auch Orientierungsmengen der Größe eins berücksichtigt; keine Surjektivität der sichtbaren Inaktiven wird in diesem Test erzwungen.

Die Bildgleichung (L) bleibt bei jedem linearen Quotienten gültig, auch wenn D_col über X_in nicht faktorisiert. Ersetze jede zusätzliche Slotgruppe im projizierten B_c durch den ganzen eindimensionalen p⊗p-Tensorraum des skalaren Koeffizienten und, wenn das zugehörige tatsächliche η-Bit belegt ist, zusätzlich p⊗η_X. Dies ist ein **größerer** Raum als der tatsächliche Slotspann; gleiche Slots werden nur für diesen Oberraum zusammengefasst. Keine rohen Slotrelationen werden als unabhängig ausgegeben. Aus dem so entstandenen B_c ist wieder ein gemeinsames lineares System der sechs nativen und κ-abhängig aktiven skalaren Variablen nötig. Die h=0- und h=1-Fälle werden beide geprüft.

**Nachgerechnet.** `symshapes.py` ordnet die fünf Achtergraphen und den Siebenergraphen 909 ihren tatsächlichen qregister-Zeilen und η-Tupeln zu, einschließlich g=7,t=8 und des expandierten Siebenerregisters. Für die Oberraumprüfung genügt (Graph, Menge der belegten Slotgruppen, Menge der η-belegten Farben, Profiltyp). Das sind **916** Signaturen aus 6 597 konkreten η-Modellen. Es sind keine neu erfundenen Slotmultimengen. `symimage.cpp` zählt alle 124 313 Orientierungsmengen der Größen 1 bis 4 (102 025 verschiedene sichtbare Gruppenmengen). Für jede wird der gemeinsame scalar-Bildtest für die tatsächlichen Slot-Signaturen ausgeführt. Die drei farbweisen Gleichungssysteme werden erst nach Einführung derselben nativen/aktiven Variablen gekoppelt; sie werden nicht unabhängig auf Lösbarkeit geprüft. Die resultierenden positiven Gleichheitsmuster werden wie bisher über alle surjektiven Zuordnungen erzeugt.

**Nachgerechnet.** `symfilter.cpp` koppelt die 14 Profiltypen an alle α-Muster, alle farbweisen Codes und alle γ, dabei für jeden Code-γ-Typ **dieselbe** Slot-Signatur über sämtliche nichtnulligen φ mit Gewicht≤4. (Der eigentliche Slotkoeffizientenwert und die tatsächliche Fano-Orientierung bleiben hier entspannt; das ist kein vollständiger gemeinsamer Lift.) Die folgende Tafel ist die Anzahl geordneter Codewahlen je Profiltyp, nicht die Anzahl Originalzweige. Profilnummern sind exakt die von `input/smallprofiles.txt`.

| Profil | κ,j,t | b | vorher (G) | nachher | Code-γ-Wahlen nachher |
|---:|---|---|---:|---:|---:|
|0|7,12,7|5,7,7|137|89|103|
|1|7,12,7|6,6,7|552|528|948|
|2|7,12,7|6,7,6|552|528|948|
|3|7,12,7|7,5,7|137|89|103|
|4|7,12,7|7,6,6|552|528|948|
|5|7,12,7|7,7,5|137|23|23|
|6|7,13,7|6,7,7|66|63|181|
|7|7,13,7|7,6,7|66|63|181|
|8|7,13,7|7,7,6|66|20|20|
|9|7,13,8|7,7,7|13|2|2|
|11|8,13,8|6,7,8|4 191|2 635|4 157|
|12|8,13,8|7,6,8|4 191|2 470|3 644|
|13|8,13,8|7,7,7|16 932|7 542|11 694|
|14|8,13,9|7,7,8|3 606|1 656|2 468|

Die vier ersten asymmetrischen Achter wurden bereits in §3 separat behandelt (Profil 10).

**Nachgerechnet.** Acht der 916 lokalen Signaturen (alle Graph 909, je vier in Profil 2 und 4) haben keine Code-γ-Wahl. Für sie fallen **16** konkrete qregister-Zeilen vollständig, insgesamt 64 dort verzeichnete η-Modelle. Die Signaturen und verbleibenden Anzahlen stehen in `symshapes.txt`, `symcounts.txt`, die exakte Zuordnung in `symrecords.jsonl`. Alle anderen Signaturen bleiben im Quotientenregister; auch wenn eine Formprüfung positiv ist, wird keine rohe Hebung behauptet.

### 4.3 Kleinste verbleibende zwei Muster und fehlender gemeinsamer Fehlerkanal

**Nachgerechnet.** Für Profil 9 (Graph 909, κ=7,j=13,t=8,g=7,b=(7,7,7), zwei Slots) bleiben exakt die beiden normierten Koeffizientenmultimengen

```
(1,2,4,8,1,3,13), γ=1,
(1,2,4,8,3,5,9), γ=1.
```

Dabei sind alle L_c null. Sieben verschiedene Slot-Signaturen (neun konkrete η-Wahlen) sind noch nicht ausgeschlossen, siehe `sym9reg.txt`. Einen Versuch der vollständigen Orientierungsklebung mit dem bloßen skalaren Bildtest habe ich abgebrochen, ohne daraus etwas zu streichen.

**Hergeleitet (gezielter nächster Baustein):** Gerade hier ist R_hat/L eine Gerade im formalen Paarraum F₂¹⁴, L=0. Für ein tatsächliches Orientierungstupel hat E Rang zwölf, ker E daher Dimension zwei. Es gibt **nur drei** mögliche nichtnullige Geraden R_hat⊂ker E. Die Wahl der gemeinsamen rechten Kernrichtung lässt sich danach wieder wie in §2.5 durch eine Scherung normieren. Anders als beim Neuner ist aber der D_col-Wert auf R_hat im Allgemeinen nichtnull. Seine beiden M-Komponenten erzeugen einen Raum J_D von Dimension höchstens zwei. Eine Koeffizientenform φ mit φ(J_D)=0 lässt Tφ wieder über X_in faktorisieren. Der Raum solcher Formen hat Dimension mindestens zwei; wegen Rang α=4 bildet er einen injektiven binären Auswertungscode der Länge sieben, also nach Griesmer existiert darin eine Nichtnullform von Gewicht≤4 (Mindestgewicht fünf verlangte 5+3=8 Plätze). **Vermutet:** Die eigentliche nächste endliche Klebung sollte R_hat und diese kurzen Formen zugleich im Quotienten mit Tφ festhalten. Je nach γ∈J_D muss man h=0 oder h=1 zulassen, statt den Neunertransport blind zu übernehmen. Das bestimmt einen wesentlich kleineren und sauber benannten nächsten Rand.

## 5. Endregister, Abbruch, Reproduktion

**Nachgerechnet.** Die acht Masken bleiben vertreten, aber die gesamten 172 Neunerzweige sind gestrichen:

| Masken (je) | κ₀=7 | κ₀=8 | κ₀=9 |
|---|---:|---:|---:|
|215,241,265,286|0|1|0|
|656,689,727,757|1|10|0|
|Summe|4|44|0|

`ref/rest-branches.jsonl` enthält die verbleibenden **48** Originalzweige, die Abbildung auf ihre unteren Vertreter ist erhalten. `ref/rest-keptgraphs.jsonl` enthält die zehn aufgeführten Rohgraphen. `ref/rest-qregister.jsonl` enthält 1 036 statt 1 075 Zeilen, d.h. die 23 Neunerzeilen und 16 vollständig negative kleine Zeilen sind entfernt. Die zugehörigen 6 542 konkret verzeichneten η-Modelle sind mit den Zusatzregistern zu lesen. Für die asymmetrischen Achter sind die 12 980 Code-γ-Graph-Slot-Wahlen in `ref/asym-code-rest.txt` separat präzisiert. Bei den übrigen Zweigen bezeichnet `symcounts.txt` die exakten notwendigen Code-γ-Anzahlen je Signatur. Keine verbliebene Zeile wird aus der Größe des Suchraums gestrichen.

**Hergeleitet:** Hängestellen:
- Asymmetrische Achter: die 11 572 CAP-Wahlen der wirklichen Etikettenklebung sowie der rohe Gruppen-/Brent-Lift der 1 408 positiven Bildsysteme. Die Neunertechnik hat hier zwei statt einem Slot, der Transporter ist nur auf X_in festgelegt.
- Symmetrische Achter: gemeinsame vollständige Orientierungsklebung und Slotkoeffizienten bei mehreren Slots, bei t>g der zusätzliche Fehlerwert.
- Siebener: die oben genannten zusätzlichen R_hat-Geraden im Profil 9, bei den anderen Siebenerprofilen die erweiterte Relation und bis zu vier Slots. Der bloße skalare Bildtest ohne Tφ reicht nicht. 

**Nachgerechnet:** Der beigefügte Prüfer benutzt C++17 und Python 3 (Standardbibliotheken), reproduziert die übernommenen Koeffizientenmultimengen, die beiden neuen vollständigen kleinen Skalartabellen für den Neuner/asymmetrischen Achter, die gemeinsame Neunerklebung, alle angegebenen Filter und Register, die unabhängigen Gegenproben und die absichtlich falsche Vollraum-Bedingung. Es werden höchstens zwei einzelne Rechenprozesse gleichzeitig ausgeführt. Keine zufällige Auswahl. Alle verwendeten Suchgrenzen bleiben im Rest. POSIX-`run.sh`, mit `PYTHONSAFEPATH=1 sh run.sh` ausführbar; Referenzvergleich am Ende. Keine Lean-Ausführung; externe Gegenlesung nicht erfolgt.

**Laufvermerk:** Der komplette Replay mit `PYTHONSAFEPATH=1 sh run.sh` auf höchstens zwei Kernen endete mit Rückgabecode 0. Realzeit 357 s (5 min 57 s, sekundengenau gemessen). Standardfehler leer; alle Referenzdateien identisch. Letzter Ausgabesatz: „Referenzvergleich: identisch“.
