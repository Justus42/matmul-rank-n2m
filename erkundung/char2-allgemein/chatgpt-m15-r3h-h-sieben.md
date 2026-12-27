Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, R3h: gemeinsamer Farbquotient und binärer Atlas der Verlustlinie

Dot (ChatGPT), 27.12.2026. **Lesestand (übernommen):** [0c3011f56e6c01527a639c0e0ca626f35a1e146a](https://github.com/Justus42/matmul-rank-n2m/commit/0c3011f56e6c01527a639c0e0ca626f35a1e146a), Merge #2164. Erster Hauptliniencommit mit der Auftragsdatei; `main^1` enthält sie nicht (nachgerechnet). Nur gelesen, kein Lean. Keine Annahme R₂(15)=75. Die Aussagen zur Originalzerlegung sind relativ zu den unten ausdrücklich benannten Eingängen.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Farbkriterium für eine volle reine Punktfaser: ein gemeinsamer Ω-Spann muss gleichzeitig sämtliche dualen Farbträger zulassen | hergeleitet | binäre, gesättigte reinen Blockräume; hier B*=B=25, lokaler Schnitt I eindimensional |
| **Alle drei Diagonalzweige leer: 3640 / 1672 / 344 gemeinsame Block-/Signaturmarkierungen fallen** | nachgerechnet | h=7, j(ℒ)=2, m'=15, sₖ=2, Faktorfall, Diagonaltafel; Nr.14/20/23 |
| **Verlustlinien-Satz:** der projizierte Zusatztransporter hat nur drei Strukturarten; alle Überschussdefizite schneiden unabhängige freie Labels ab | hergeleitet, kleine Kernrechnung | beliebiges n≥3 bei m'=3n, k_H=3n−1, h=n+2, B*=6n−5 und sₖ=1 |
| **Binärer Hebungsatlas:** 46 Tafeln, mit positiven Isomorphiezeugnissen auf elf Vertreter gebracht | hergeleitet/nachgerechnet | n=5; umfasst auch nichtlineare H-Kurven, kein Kurven-/Such-CAP |
| Ein Vertreter des Verlustlinienatlas ist genau die alte Einpunkt-Tafel; dessen lineare Kurven fallen unter den alten Eingängen | nachgerechnet/übernommen | Nr.14/20; bei Nr.23 nur linearer Teil |
| **Einpunkt mit zusätzlichen echten Faserausfällen:** alle 57 normierten Schnittmuster ergeben dieselbe alte Tafel, sofern der Zweig überhaupt möglich ist | hergeleitet/nachgerechnet | binäre Defektlinie durch den besonderen Punkt; sₖ=2 |
| Einpunkt Nr.14/20 damit ganz ausgeschlossen, Nr.23 linear ebenfalls | hergeleitet/übernommen | auch zusätzliche echte Defizite; alte Kurventests nicht neu als unabhängig geprüft |
| m'=14, h=7: B*≥24 schließt aus; (4) ist weiterhin ein eigener Eingang | übernommen/hergeleitet | B*=22,23 ohne (4) nicht erfasst; explizite Gegenprobe zur Ableitung allein aus S |
| Nr.23 h≤6: neue exakte Blockfarben, aber weiterhin alle 12 bzw. 2 Eingangslinien | nachgerechnet | m'=15,B*=26 bzw. m'=14,B*=24; letzterer Eingang unter (4) |

**Kern:** Statt einen Transporterraum mit einem beweglichen Rechtskern pauschal als binär anzunehmen, klassifiziert §2 den Raum nach Projektion zunächst über F₂(v), hebt ihn exakt und steigt erst nachweislich in die binäre Hülle ab. Diese Normalform ist ein breitenübergreifender Linearalgebrabaustein. Für die Diagonaltafel wird die alte lose Farbenrechnung durch eine gleichzeitige Bedingung an denselben Ω-Faktoren ersetzt. Kein ganzer binärer 74er wird hier ausgeschlossen.

## 0. Eingänge, Buchführung, Beleggrenze (übernommen)

Notation und sämtliche Roh-Brent-Gleichungen aus `chatgpt-m15-r3h.md` §§1–3 und 5, `chatgpt-m15-theta.md` §§0–2,5.1, `chatgpt-m15-theta-drei.md` §§1–3 und `chatgpt-defektquotient-mehrkanal.md`. Ferner (IH₁₅), Lemma S aus `a10-a12/fable-beweisarchitektur.md` §3, und die Blockzerlegung (Paarzahl-Gegenlesung §4).

Der eigene unmittelbare Vorgänger `chatgpt-f2-transporterbuedel-pole.md` (nicht als gegengelesen vorausgesetzt) liefert B, Pol, 9, S/F, §§3.1–3.4, die Diagonalregister §4 und das Einpunktregister §5. Insbesondere übernimmt dieser Bericht die dortige Vollständigkeit des Diagonalregisters einschließlich des W-Rangs ε, nicht eine neue Gegenlesung dieser Eingänge. Alle Folgerungen, die diese verwenden, sind entsprechend bedingt. Die Eingaberegister `diag-y{1,2,3}.jsonl` und die zwei h=6-Register stimmen byteweise mit dem genannten Lesestand überein (nachgerechnet).

Die Zielzeilen sind (Nr,u,ε)=(14,1,3),(20,2,2),(23,3,1), B=25, k_H=14, dim H=5, h=7, j(ℒ)=2. Bei h=8 und h=7,j(ℒ)=3 greifen die älteren Sätze. Im vollen Bild m'=15 bleibt nur B*=25. Für m'=14 sind B*=22,23 ohne (4) explizit nicht erledigt. Es gibt y=50+ε Y-Stellen und |Ω|=20+u, der Gesamtausgabekern hat Dimension29.

## 1. Diagonalrest: gemeinsamer Farbquotient (hergeleitet)

### 1.1 Exakte außergewöhnliche Blockfarben

Die alte Diagonaltafel ist R=[1,1,0], S=[2,4,8]. Sie hat integriert in den 17-Koordinatenraum (zwei Relationsgleichungen) den Rechtsrang 15. Ihre maximalen reinen Punktfasern L_p haben Dimensionen 4,4,4,4,3,3,4; ihr gemeinsamer Label-Schnitt I hat Dimension eins. Die sieben Fano-Quadrate haben genau die Summenrelation; damit hat P=Σ_p p⊗(p⊗L_p) Dimension25. Jede tatsächliche reine Blockrichtung ist in P. Die B=25 unabhängigen Blockrichtungen spannen P; genau eine der sieben lokalen Fasern verliert eine Dimension, alle anderen werden durch ihre Blöcke ganz ausgefüllt (Summe der Maximaldimensionen ist26). Das folgt ohne Wahl der Farben.

Bezeichne die Produkte der maximalen reinen Hülle mit Y₀ und ihre rohen symmetrischen Bildvektoren mit E(Y₀)=P³, geschrieben in der Basis z₀²,z₀z₁,z₁². Ein Graphpaar am Punkt p mit zwei verschiedenen inneren Nullfarben hat den gemeinsamen Pfad (κκ')·v mit v=p⊗right. Dessen roher Koeffizient ist g⊗v mit

    g∈{010,011,110} (Bits niedrig→hoch: z₀²,z₀z₁,z₁²; Zahlen 2,3,6).

Diese drei g sind unabhängig. Ein gerader Dreier mit drei Linksfarben kann in Rechtsnotation (a,b), (a+b+d,d), (a,d) dargestellt werden. Modulo seiner reinen Richtung b+d haben alle drei Rechtspaare denselben nichtreinen Rest. Seine drei Produkte summieren zu τ(p⊗(b+d)); modulo Y₀ bleiben genau die ersten zwei Farbprodukte als Erzeuger. Ein Einzelblock erhält genau eine der drei Farben. Reine Verschiebungen der jeweiligen rechten Paare verändern nur Produkte in Y₀ und rohe Vektoren in P³.

Übernommen aus dem Vorgänger ist die Identifikation der beiden generischen Hüllenzusätze mit den beiden Syzygien in ℒ (H+ und §3.1). Der Anschluss an den W-Rang lässt sich so formulieren (hergeleitet): modulo Q_R bleiben zwei unabhängige Syzygien in einem dreidimensionalen Raum. Ihre Koeffizientenrichtungen müssen den ganzen Dreierraum spannen, weil ein Zweierraum in dem torsionsfreien Modul höchstens eine lineare Syzygie hat. Da Q_R∈U, erzeugen ihre Y-Koeffizienten folglich den gesamten ε-dimensionalen Bildraum ℒ/U. Graphpaare tragen null bei, je Einzel- bzw. Dreierblock höchstens einen unabhängigen Stellenvektor. Bei genau ε solchen Blöcken ist deren Auswertungsrang also ε. Modulo der reinen lokalen Rechtsfaser gibt der gemeinsame D-Fehler jeder Ausnahme ihre W-Richtung; insbesondere sind die W-Richtungen am selben Punkt unabhängig. Die ε unabhängigen nichtreinen W-Richtungen bilden je Punkt ein W_p; die Summe ihrer Dimensionen ist ε. Daher können wir sämtliche ungeordneten Basen jedes W_p bilden und jedem Basisvektor entweder Einzel-Farbe 1,2,3 oder Dreier-Farbe 4 zuweisen. Das ist `blocks.py`, nicht die frühere Lockerung, welche beide Farben jeder Ausnahme gleichzeitig zuließ. Alle Rohbilder bleiben gemeinsam. Für jede solche Markierung ch sei Y_ch der neue Produktraum modulo Y₀, E_ch dessen roher Bildraum modulo P³. Die Signatur eines Ω-Produktes ist

    (E(product) mod (P³+E_ch), ganzes polynomiales Δξ).

Ihr Spann hat Dimension höchstens u, weil die Koordinatenzeilen im binären Ausgabekern liegen und auf Y null sind. Die Abbildung in die alte Signatur ist ein Quotient; wir behalten ausschließlich Verfeinerungen V der jeweiligen alten U-Markierung. Die neue Enumeration verlangt wieder den vollständigen Zielraum, nicht nur einen bestimmten Roh-Rang.

Nachgerechnet: die Verfeinerungszahlen stehen in §1.4. Keine CAP-Zeile. Im Quotienten nach Y₀+Y_ch hat der Zielraum exakt Dimension20. Für jede verbliebene V-Markierung gilt dim V=u und der **augmentierte** universelle Ω-Produktraum (Produktquotient zusammen mit Signatur) hat Dimension20+u, ebenso sein Produktraum allein. Diese drei Gleichheiten werden im Endprüfer nochmals kontrolliert. Der tatsächliche Ω-Satz besitzt genau 20+u Faktoren und muss jede der 20 Zielrichtungen (Signatur null) sowie seine ganze V-Signatur erzeugen. Also muss er einen Spann von Dimension20+u erreichen. Das ist eine Sättigung der tatsächlichen Ω-Wahl, anders als bloß `Z⊆Y_max+O_max`.

### 1.2 Duale Farbträger einer ganzen Punktfaser (neuer Farbsatz)

Ein Punkt p heißt sauber, wenn W_p=0. Da die Summe der tatsächlichen nichtreinen Blockränge ε erreicht, liegen an einem sauberen Punkt keine außergewöhnlichen Blöcke. Nehmen wir ferner an, dass seine reine Faser voll ist; es gibt insgesamt höchstens einen Punkt, bei dem das nicht der Fall ist. Die tatsächlichen Graphpaarrichtungen am sauberen vollen Punkt ergeben eine direkte Zerlegung

    L_p = D₂ ⊕ D₃ ⊕ D₆

nach ihren drei Graphpaarfarben. Sei F_p der Raum aller Funktionale auf P, welche die sechs übrigen Punktfasern annullieren. Der einzige Quadratrelationstyp ist die gemeinsame Schnittgerade I. Daher ist F_p genau (L_p/I)*; dim F_p=dim L_p−1, hier 2 oder3. Die Funktionale werden durch binäre Elimination gebildet, nicht nach Punkt- oder Labelkoordinaten willkürlich ausgewählt.

Schreibe S_c für das Bild von D_c in L_p/I. Dann

    Σ_c S_c = L_p/I,     d ≤ Σ_c dim S_c ≤ d+1,  d=dim F_p.       (FC)

Für f∈F_p\{0} muss die dreiteilige Auswertung des rohen Y-Bildes modulo dem Ausnahmeteil in

    C(f) = span{ g_c : f|S_c ≠0 } ⊂ F₂³                    (FC')

liegen. Durch (FC) gibt es endlich viele mögliche Stützmuster f↦{c:f(S_c)≠0}. Wir aufzählen alle drei Teilraumwahlen in F₂^d, die (FC) erfüllen. Dominierte Muster (jedes f erlaubt weniger Farben) dürfen verworfen werden, weil wir einen notwendigen Existenztest mit Oberräumen durchführen. Es werden beide Dimensionen d=2,3 vollständig behandelt, mit 42 bzw. 1008 maximalen Stützmustern (nachgerechnet). Die Zahl hängt nicht von der Breite ab.

Wichtig: (FC') gilt im **vollen** Rohraum nach Berücksichtigung der Ausnahmen, nicht bloß auf dem mittleren Koeffizienten. Wähle eine binäre Fortsetzung f auf die 51 Rechts-/Außenkoordinaten. Die Auswertung f_raw(e) ist die Dreierliste aus f auf den drei Polynomkoeffizienten. Für einen Ausnahmeblock an einem anderen Punkt ist f_raw seiner gewählten Repräsentanten bis auf C(f) unverändert: die möglichen reinen Verschiebungen liegen im anderen Punkt, den f annulliert. Am sauberen p gibt es keinen Ausnahmeblock.

Sei U'=V unsere verfeinerte gemeinsame Ω-Signatur. Im wirklichen Ausgabekern muss f_raw modulo C(f) daher auf den Vereinigungen von Ω und Y durch eine **einzige lineare Abbildung** auf dem Raum der E_ch- und U'-Signaturen beschreibbar sein. Begründung: Der volle rohe Spaltenraum hat Rang29, da der Produktspann Rang74 und Brent-Kern Rang45 hat. Die ξ-Koeffizientenzeilen liegen in K und die Rohzeilen spannen K; ξ ist deshalb auf diesem wirklichen Spaltenraum eine lineare Abbildung des Rohbildes. Der Y-Produktspann hat Dimension y, sein Schnitt mit dem Brent-Ziel Rang 45−dim(span C_Ω)=25, also sein Rohbild Rang y−25=29−u. Die tatsächliche Ω-Signaturhülle U' hat Rang u. Ihr Kern auf dem tatsächlichen Roh-plus-ξ-Raum ist somit exakt der Y-Rohraum. Ferner sind die projizierten Ausnahmevektoren E_ch in jeder beibehaltenen Blockmarkierung **unabhängig** (Rang gleich Zahl der Einzel- bzw. zwei Dreier-Vektoren; im Endprüfer ausdrücklich nachgerechnet). Innerhalb des Y-Rohraums ist der Kern dieser Ausnahmenprojektion also genau der Graphpaarspann, der von f_raw mod C(f) getötet wird. Folglich ist die Auswertung auf E_ch fest vorgegeben, und auf den u übrigen Basisrichtungen darf man sämtliche Werte im Quotienten F₂³/C(f) aufzählen. Hat die vorgeschriebene E_ch-Auswertung eine widersprüchliche Relation, fällt nur diese Markierung. Das ist die Funktion `masks`, exakt über F₂.

Für jede mögliche Abbildung erhält man eine **Maske tatsächlicher zulässiger Ω-Faktoren**. Zwei Faktoren derselben Signatur dürfen verschiedene Rohwerte haben und werden bis zur Prüfung getrennt gehalten. Reduziert wird nur um Y₀/Y_ch für den Produktquotienten; der absolute Rohwert bleibt erhalten. Jede Maske muss den gesättigten Produktraumrang20+u noch erreichen. Da die tatsächliche Wahl für alle f und alle sauberen vollen p dieselbe ist, werden die Masken gleichzeitig geschnitten. Ein Schnitt, dessen Rang unter20+u sinkt, wird verworfen. Die Rekursion darf höchstens einen sauberen Punkt überspringen, denn nur eine lokale reine Faser ist nicht voll. An Punkten mit W_p≠0 wird keine Farbbedingung unterstellt. Der Prüfer testet sämtliche zulässigen Stützmuster an jedem betrachteten Punkt, nicht bloß einzelne Funktionale. Kein positiver Oberraum wird als Faktorliste behandelt.

**Allgemeinheit (hergeleitet).** Der Farbsatz braucht nur unabhängige reine Blockrichtungen, einen bekannten gemeinsamen Schnitt I und eine gesättigte Ω-Signatur, nicht n=5 oder eine bestimmte Polynomrelation. Für dim I=i und volle Faser lautet (FC) d≤Σ dim S_c≤d+i. Das endliche Stützmusterregister hängt dann nur von d und i ab. Bei größerer Faser ist eine vollständige Aufzählung nicht unbedingt billig; die notwendige Bedingung ist aber strukturell.

### 1.3 Warum Einzeltests nicht genügen

Im ersten Versuch wurden nur die tatsächlichen außergewöhnlichen Blockfarben festgehalten. Der zweite Versuch verlangte wenigstens einen gleichfarbigen dualen Träger: bei dim L_p=4,dim I=1 muss ein solcher existieren, da Σ dim D_c=4 und es nur drei Farben gibt. Der stärkere Zwischenversuch ergänzte eine Basis von F_p aus Funktionalen, die höchstens zwei Farben sehen (eine solche Basis existiert: eindimensionale gemeinsame Schnittbedingung, Duale aus Einzelkomponenten und Paarsummen). Diese Lockerungen ließen noch zahlreiche Ω-Markierungen zu. Erst (FC) mit gemeinsamem Maskenschnitt nutzt die ganze Punktzerlegung, einschließlich der sauberen Dreierfasern. Aus dem Nichterreichen einer Suchgrenze wird kein Ausschluss hergeleitet.

### 1.4 Rechnungen

| Zeile | alte Kurven / W-U-Markierungen | tatsächliche Blockfarben getestet | verfeinerte Markierungen | gemeinsamer Endtest: Rest |
|---:|---:|---:|---:|---:|
| 14 (u=1) | 42 / 576 | 55 296 | 3 640 | **0** |
| 20 (u=2) | 54 / 808 | 14 976 | 1 672 | **0** |
| 23 (u=3) | 144 / 320 | 1 280 | 344 | **0** |

Die drei Zahlen 3640,1672,344 zählen die gemeinsam beibehaltenen Block-/Signaturmarkierungen nach dem ersten Schritt. Die Endrechnung testet genau diese; 7280,3360,688 Rekursionszustände im gemeinsamen Endtest. Alle drei Ausgaberegister sind leer. Kein Suchabbruch und kein ausschließlich punktweises Urteil.

Beleg: vollständige Eingabe- und Referenzregister im ZIP; Zwischenregister mit exakten SHA256-Referenzen. Der Endtest `fullsupportall.py` liest direkt die Blockverfeinerungen, also ohne Abhängigkeit von den beiden schwächeren Zwischenfiltern. Der Rang wird in Bitdarstellung exakt bestimmt.

## 2. Der Verlustlinien-Satz (hergeleitet, teilweise kleine lineare Rechnung)

### 2.1 Der projizierte Zusatzoperator hat Defektpreis genau zwei

Generisches H von Dimension n, einziges Rang-drei-R, gemeinsamer Rechtsrang 3n. Sei h=n+2, B*=6n−5 und die Kernauswertung sₖ=1. Wie im Vorgänger §3 liegt der eindimensionale Projektionskern Fk in einer einzigen reinen Punktfaser, also ist der reine Projektionsverlust eins. Das Bild X'' des H-Labels ist die Spurhyperebene R=0 in A⊗F^n. Sei W' die Einschränkung der k-tötenden Elemente von V_H auf X''. Sie enthält H und einen zusätzlichen Transporter G modulo H. Diese Einschränkung ist injektiv auf den k-tötenden Elementen. Der projizierte echte reine Quadratspann hat Dimension B''=6n−6. Die maximalen von H+G erhaltenen reinen Punktfasern haben Kapazität mindestens B''. Wäre sie ≥6n−5, würde Satz S G∈H erzwingen. Folglich ist die Kapazität genau 6n−6.

Normiere die ersten drei H-Labels so, dass R=x₀h₀+x₁h₁+x₂h₂; U ist der gemeinsame freie Labelraum der Dimension n−3. Sei r_p der Rang der Normalenwerte von G auf der vollen generischen Punktfaser p^⊥⊕U, d.h. der Rang nach Quotient A/⟨p⟩. Für e∈U lässt sich G(p⊗e)=M_e p schreiben. Sei t der Rang des Raumes der M_e modulo Skalarmatrizen. Die gemeinsame Intersection der maximalen neuen Fasern ist genau der Kern U→Mat₃/FI, also Dimension n−3−t. Aus der einzigen Fano-Quadratrelation folgt

    B_max = 7(n−1) − Σ_p r_p − (n−3−t)
          = 6n−4 − (Σ_p r_p−t).

Somit Σ_p r_p=t+2. Jede der sieben Quadrangeln (Komplement einer Fano-Geraden) entscheidet eine Matrix modulo Skalaren: drei unabhängige Vektoren sind Eigenrichtungen, der vierte (Summe) erzwingt gleiche Eigenwerte. Die Rangsumme der vier Normalenauswertungen ist mindestens t. Summation liefert 4Σ r_p≥7t, also t≤2.

**t=2 fällt.** Es gibt wegen Σr_p≤4 mindestens drei volle Punkte. Sind drei davon unabhängig, ist der 2-Raum modulo Skalaren der ganze Diagonalraum modulo Skalaren; die Paarsummen liefern drei Rang-eins-Auswertungen, die Dreiersumme Rang zwei. Summe5. Sind die drei kollinear, so ist jedes M_e auf ihrer Ebene skalar. Modulo Skalaren ist der 2-Raum C⊗φ mit fester Normalenform φ und zweidimensionalem Bild C. Von den vier Punkten außerhalb der Ebene liegen höchstens zwei in C; die anderen haben Auswertungsrang zwei, jede weitere mindestens eins, also Summe≥6. Beides widerspricht 4. Diese Begründung gilt über F=F₂(v), nicht nur für binäre Matrizen.

**t=1.** Ein nichtskalares M bildet mindestens vier binäre Punkte in sich ab; drei unabhängige davon bilden eine Eigenbasis und der vierte erzwingt genau zwei gleiche Eigenwerte. Modulo Skalaren ist M proportional zu einer Rank-one-Projektion c⊗φ mit φ(c)≠0, c und der Kern von φ binär. Äußere binäre Normierung c=e₀, φ=x₀. Volle Punkte 1,2,4,6; Defizit eins an 3,5,7. Die Core-Normalenwerte an den letzten drei Punkten müssen in Richtung c modulo p liegen (der U-Anteil hat dort bereits Rang eins). Die linearen Core-Gleichungen in neun rechten Koordinaten modulo R und H lassen genau einen dreidimensionalen Raum; er besteht aus den Abbildungen c⊗(x₀⊗Label). Dies wird durch `single.py` als Gleichheit zweier binärer linearer Räume nachgerechnet und gilt daher über F. Da im U eine nichtverschwindende Labelrichtung zum selben Rang-eins-Kanal beiträgt, kann eine Labelscherung die Core-Restzeile in diese U-Richtung absorbieren. Modulo H ist G nun c⊗(x₀⊗h₃), ein einziger ausgezeichneter freier Labelkanal.

**t=0.** Sämtliche freien Labels sind skalar, nach H-Abzug null. Im Spurcore mit drei Labels muss G fünf volle Punkte erhalten, und Σr_p=2. Ist nur ein Punkt nicht voll, normiere ihn auf p=4. Der Raum modulo H hat Dimension eins und der nichtvolle Punkt Rang zwei. Sind zwei Punkte nicht voll, normiere sie auf p=1,q=2. In Core-Matrixbits von `single.py` hat der Raum modulo H Basis (813571,2388017,9447985). Schreibe G=aG₁+bG₂+cG₃. Die Determinanten der beiden 2×2-Normalenauswertungen sind

    a(a+c),  b(b+c).

Die über F gültigen Gleichungen sind dieselben binären Polynomgleichungen. Da beide Auswertungen Rang eins haben, fällt c=0. Nach Skalierung c=1 gilt a,b∈{0,1}. Das sind vier binäre Core-Vertreter. Die Rechnung verlangt keinen F₂-Spezialwert für den beweglichen Operator.

### 2.2 Alle zusätzlichen projizierten Defizite sind freie Schnitte

Sei L'ₚ die tatsächliche projizierte reine Faser, L^maxₚ die eben klassifizierte maximale. Ihre Quadratspannen haben beide Dimension 6n−6. Die Differenz der Summen der lokalen Dimensionen muss also gleich der Differenz ihrer gemeinsamen Intersections sein. Folglich sind sämtliche zusätzlichen lokalen Schnittfunktionale auf dem gemeinsamen freien Schnitt U₀ unabhängig. Wähle diese Funktionale als verschiedene freie Labelkoordinaten. Die Abhängigkeit vom Core und vom eventuell ausgezeichneten t=1-Label lässt sich durch Scherung in U₀ entfernen: für jede neue unabhängige Koordinate ist nur ein einzelner lokaler Schnitt vorgegeben, und dessen linearer Rest kann auf den ganzen Labelraum fortgesetzt werden. Die U₀-Scherung ändert weder R noch den oben normierten G. Damit besteht das gesamte projizierte Punktmodell aus Core, eventuell ausgezeichnetem U-Label und gewöhnlichen freien Labels, von denen jedes an höchstens einem Punkt fehlt. Kein Suchbereich für gebrochen-lineare Koeffizienten ist nötig.

### 2.3 Exakte Hebung über die reine Verlustlinie

Der Kernel Fk ist rein mit binärem Punkt p₀. Wähle einen Vertreter G₂∈V_H mit G₂(k)=p₀. Identifiziere X'=X''⊕Fk über eine beliebige Sektion. Die k-tötenden Abbildungen sind H und G aus §2.1. Jede tatsächliche Faser außerhalb p₀ hebt als Graph eines linearen Funktionals auf ihrer projizierten Faser; bei p₀ ist k selbst in der reinen Faser, sodass die Sektion dort keine Bedingung an die k-Koordinate hat. Für G₂ eingeschränkt auf die Sektion gilt zwingend:

    G₂(p⊗e) ∈ span(p,p₀)  für e∈L'ₚ, p≠p₀,
    G₂(p₀⊗e) ∈ span(p₀)    für e∈L'ₚ₀.                        (L)

Dies sind **lineare Gleichungen** über F in dem zuvor binär normierten Punktmodell. Umgekehrt bestimmen die ersten Gleichungen jeweils den möglichen Hebescalar modulo p; wir brauchen nur die notwendige lineare Bedingung (L).

Ändere G₂ um H+FG (ändert die Hülle nicht). Eine Sektion-Scherung entlang k addiert einen beliebigen Operator p₀⊗y auf der Sektion. Daher ist ausschließlich der Quotient des Lösungsraums von (L) nach H+FG+Hom(X'',⟨p₀⟩) maßgeblich. Alle gewöhnlichen freien Labels liefern in diesem Quotienten null: eine 3×3-Matrix, welche (L) auf sieben oder sechs Punkten erfüllt, ist modulo Skalaren und p₀⊗Zeile null. Der Prüfer `audits.py` kontrolliert alle 7×8=56 linearen Rangtabellen unabhängig. Damit ist der schwierige Quotient von der Breite unabhängig.

Im Core und dem eventuell ausgezeichneten U-Label ergeben die vollständigen linearen Gleichungen:

- ein fehlender Punkt mit Rang zwei: Quotient null für jedes p₀;
- zwei fehlende Punkte mit Rang eins: Quotient null bis auf je **einen** p₀ pro Core-Vertreter, dort Dimension eins;
- t=1-Rank-one-Vertreter: Quotient null für jedes p₀.

Nachgerechnet in `liftline.py`, für n=5 einschließlich aller Zusatzschnitte. Die vier eindimensionalen Ausnahmen (Core-Kennwort,p₀,Repräsentant E) lauten (00,4,198), (01,5,3238), (10,6,197), (11,7,165) in den dortigen 45-Bit-Erweiterungskoordinaten. Ein beliebiger F-Wert λ des eindimensionalen Quotienten wird entweder null oder durch Reskalierung von G₂ und k zu eins normiert. Die übrigen Teile waren schon durch H, G und Sektion-Scherung abziehbar. Somit ist **jede** Hülle in diesem Zweig über F isomorph zu einer binären Hülle mit Generatoren

    H-Labelkoordinaten; G wie §2.1; G₂=(E,p₀),

mit E=0 oder dem angegebenen binären E. Keine Annahme über Linearität der H(v)-Kurve ist dabei gemacht.

**Binärer Abstieg (hergeleitet).** Hier ist die Hülle ursprünglich binär. Die Relationstafel besteht aus einem binären Unterraum T⊂A*⊗F₂^h. Die vorstehende F-Isomorphie betrifft gleichzeitig rechten Raum und Labelbasis, bei binärem Außenbasiswechsel. Für die drei Koordinatenabbildungen des rechten Raums in den Labelraum ist das eine Isomorphie von Darstellungen des Dreipfeil-Köchers. Spezialisiere die über F₂(v) invertierbaren Matrizen in einer genügend großen endlichen Erweiterung, ohne eine Nenner- oder Determinantennullstelle zu wählen. Nach Restriktion der Skalare sind direkte Summen derselben Anzahl von Kopien der beiden binären Darstellungen isomorph. Krull–Schmidt-Kürzung eliminiert diesen gemeinsamen Faktor. Damit existiert bereits eine binäre Isomorphie. Dies ist der gleiche lineare Abstieg wie im Vorgänger §5, jetzt ohne Annahme sechs voller projizierter Fasern. Es wird nicht aus rationaler Äquivalenz und einer einzelnen Spezialisierung in F₂ auf binäre Äquivalenz geschlossen.

### 2.4 Atlas und verbleibender Kurventest (nachgerechnet)

Bei n=5 haben t=0-Modelle höchstens zwei zusätzliche Schnitte, t=1 höchstens einen. Für jeden einzelnen der freien Labels wird ein beliebiger Schnittpunkt 1…7 erlaubt, auch zwei Schnitte am selben Punkt. Es ergeben sich in der Hebungstabelle für die einpunktige Core-Art 399, für jede der vier zweipunktigen Core-Arten 399, für t=1 56 markierte Fälle (vor der zweiten E-Wahl). Die eindimensionalen E-Ausnahmen geben je 57 weitere Fälle. Alle 46 verschiedenen markierten binären T-Tafeln haben B*=25. `isotables.py` gibt explizite invertierbare Außen- und Labelwechsel auf elf Vertreter; jede Umrechnung wird gegen die Zieltabelle geprüft. Ein erfolgloses Suchen nach einer Isomorphie wird nicht als Nichtisomorphie ausgelegt; elf ist also eine obere Zahl von Vertretern, keine Behauptung über genau elf Isomorphieklassen.

Die elf Vertreter sind in `ref/liftiso.jsonl` enthalten, mit sämtlichen 46 Quellen und den tatsächlichen Wechselmatrizen. Die Gruppengrößen (Anzahlen der zugeordneten Tafeln) sind 3,1,3,8,8,4,4,4,1,6,4. Der nullbasiert achte Vertreter ist gerade die alte Einpunkt-Tafel aus §5 des Vorgängers, bis auf Zeilenfolge. Für diesen Vertreter gelten dessen lineare Kurventests (übernommen, Prüfung des Anschlusses): Der Test benutzt nur die binäre Tafel, Rang14/Rang-drei-Relation, konstante Relationsfreiheit, den jeweiligen Gradpreis, den lokalen Produktspann und den gemeinsamen W-/ξ-/Rohquotienten. Er fordert nicht zusätzlich den Rang zwei der generischen Kernauswertung. Der letzte Labelkanal kann nicht von N=H(v)^⊥ ganz annulliert werden, denn dann läge die feste Rank-one-Abbildung in H. Deshalb sind die beiden α-Normalisierungen aus `exceptional.cpp` weiter anwendbar (einschließlich `exceptional_omitted.cpp`). Die linearen Kurven dieses Vertreters sind damit für alle drei Zeilen unter den alten Eingängen ausgeschlossen. Ich beanspruche keinen neuen Vollreplay der alten Ausnahme-Kurvenrechnung.

**Weiterer negativer Versuch, nachgerechnet.** Für jede Tafel werden alle binären äußeren Ebenen C gesucht, für die V_H∩Hom(X',C) Dimension zwei hat. Solch ein fester Zweierraum ist bei allen nichtbinären Farben direkt zu H, da sein Maximalrang zwei ist. Derselbe Beweis wie im Vorgänger §3.4 liefert nur einfache binäre Pole (der höhere Pol würde bei Auswertung des Brent-Tensors außerhalb C die Rechte in ker J zwingen). Die gemeinsame Zeilenspannebene des Zusatzes muss nicht zweidimensional sein; bei diesen Tafeln ist sie zwei- oder dreidimensional. Alle Residuenmuster mit Gesamtpreis2/3 werden daher auf ihrer tatsächlichen gemeinsamen rechten Breite getestet. Das ist `polefilter.py`. Hinzu kommt der gemeinsame kontrahierte Block- und Rohquotiententest `poleblocks.py`: alle tatsächlichen Einzel-/Dreier-Blockspannen modulo der reinen Hülle, die Y-Kanalränge an einer exakten nichtrationalen Farbe, und alle bis zu u-dimensionalen Rohsignaturen. Ein positives Oberraummodell wird nicht als Vollverfahren ausgegeben. Kein weiterer Vertreter fällt durch diese beiden Tests; eine Kappung wird ausdrücklich nicht als Ausschluss benutzt. Die Protokolle enthalten jeweils das erste positive Modell bzw. eine Kappung und keine Behauptung über sämtliche überlebenden Residuen. Es gab 48 positive kontrahierte Blocktests und sechs markierte CAP-Fälle, letztere ausschließlich offen. Keine der CAP-Grenzen wird für einen Ausschluss benutzt. Ein kleiner konkreter Pilot für den nächsten Test (nachgerechnet, `curveaut.py`, `curvepilot.py`): Beim Vertreter 1 wird für eine feste Korrekturebene die Wahl der binären Graphbasis an einer Nichtpol-Farbe modulo tatsächlicher invertierbarer Tafelautomorphismen von 1024 auf fünf Vertreter gebracht. Die benutzten Automorphismen werden durch binäre Gleichungen konstruiert und einzeln gegen T und den Zusatzraum geprüft; die Orbits des erzeugten Untergroups decken alle 1024 Graphbasen ab. Die beiden einfachen Polfunktionen können nach einer inneren Farbwahl als z und z/(z+1) mit Nullwert an z=0 geschrieben werden. Für die Kosten 2 werden die nichtnulligen binären Residuenzeilen vollständig in den fünf Labels aufgezählt (bei einem Rang-zwei-Residuum müssen sie unabhängig sein). Von 19 065 Normmarkierungen bleiben nach der exakten F₄-Probe (H-Zeilenrang14, eindeutige Rang-drei-Relation und reine Rechtskerngerade) 5 066. Kein Ausschluss dieses Vertreters. Der F₄-Rangprüfer ist durch 250 unabhängige Kleinstrechnungen gegen echte F₄-Linearkombinationen kontrolliert. Der nächste echte Schritt ist nun ein **H(v)-Kurventest auf höchstens elf festen T-Tafeln** statt eine weitere freie Hraum-Aufzählung. Bei Nr.14/20 sind nur zehn der elf Vertreter und lineare Kurven zu behandeln; bei Nr.23 sind zusätzlich die nichtlinearen Minimalindizes (1,2) offen.

## 3. Echter Einpunkt-Singularfall: Zusatzdefizite fallen auf dieselbe Tafel zurück (hergeleitet)

### 3.1 Ort der freien Zusatzschnitte

Übernommen aus dem Vorgänger §3.2: maximal projizierte Fasern sind voll bis auf einen binären Punkt p₀; dort liegt eine einzige neue Core-Bedingung. In diesem echten Singularfall gilt B''=25, und die maximale Familie hat dieselbe Kapazität. Die gemeinsame Intersection der maximalen Fasern ist das volle freie U (Dimension zwei). Also sind alle tatsächlichen Zusatzdefizite unabhängige Schnitte auf U, wie in §2.2. Nach Labelscherung sind sie gewöhnliche freie Labels mit je höchstens einem fehlenden Punkt. Der Core ist an sechs Punkten voll und am siebten nur eindimensional. Diese Aussage über tatsächliche Fasern ersetzt hier die ältere Zusatzannahme der sechs echten vollen **gesamten** projizierten Fasern.

Sei die Defektlinie l binär und enthalte p₀. In der Karte p₀=e₂ lautet die erste Ableitung des Core-Quintiks F·(R×Q_R) am besonderen Punkt F₀(p₀)x₁+F₁(p₀)x₀. Folglich ist der verbleibende Core-Labelvektor (F₁(p₀),F₀(p₀),0) proportional zur Normalen von l. Das benutzt die Einfachheit dieser Nullstelle im Einpunktfall. Binär normiere l=x₀, p₀=e₂, verbleibende Core-Richtung e₀.

### 3.2 Hebung der gewöhnlichen Relationen

Die generische Projektion verliert hier keine reine Richtung. Ihr eindimensionaler Kern Fk hat unter der Hülle Bildraum C=ker l (Auswertungsrang zwei), nicht eine einzelne reine Punktgerade. Jede gewöhnliche Fano-Geradenrelation der projizierten Fasern kann nur null heben, sofern die betreffende Gerade nicht l ist, da ein nichtnulliges Vielfaches von k unter sämtlichen Abbildungen Werte in C hat. Die gewöhnlichen Relationen eines freien Labels mit höchstens einem fehlenden Punkt werden von Geraden **auch ohne** jede einzeln verbotene Gerade erzeugt (Vorgänger §2.2; unabhängige Fano-Rechnung). Ihre Lifte sind daher in einer gemeinsamen Sektion null. Die sechs vollen Core-Fasern haben Summe der Dimensionen12, Rechtsspann Rang8, Relationsrang4. Die vier Geraden ohne p₀ erzeugen diese vier unabhängigen Relationen; sie sind nicht l. `audits.py` prüft die vier Relationen explizit. Ihre Lifte sind null. Damit kann eine gemeinsame Sektion für den ganzen projizierten Core und sämtliche freien Labels gewählt werden. Nur die eine Core-Richtung am p₀ kann einen Zusatzlift λk haben; ihr einziger neuer Relationskanal liegt auf l.

Hier gibt es genau zwei Normalformen: λ=0 oder λ=1 nach Rechtsreskalierung. Jetzt ist der **ganze** reine Transporterraum V(P) eine binäre lineare Gleichungslösung auf der normierten Familie. Die Rechnung in `singular.py` hält die beiden Fälle mit jedem möglichen Schnitt (0/1/2 unabhängige freie Labels, 1/7/49 Möglichkeiten) getrennt:

| Schnitte | λ | dim V(P) | Bildrang auf k | gemeinsamer Rechtsrang |
|---:|---:|---:|---:|---:|
| 0,1,2 | 0 | 8 | 3 |15|
| 0,1,2 | 1 | 7 | 2 |15|

λ=0 ist genau der voll gebündelte Raum H⊕A⊗y: auf der Sektion bleiben nur die fünf H-Abbildungen, auf k sind alle drei Bildrichtungen frei. Er wird durch B/Pol/9 des Vorgängers ausgeschlossen (V(P) fest binär, auch wenn die Hülle H über F nicht die ganze Dimension acht erzeugt). Bei λ=1 hat V(P) genau Dimension sieben, also stimmt er mit V_H überein. Alle 57 Schnittmuster ergeben dieselbe binäre Tafel

    (163851,33796,64,1147776,8192,16384).

Die explizite binäre Isomorphie zur alten Einpunkt-Tafel ist im Prüfprotokoll `audits.txt` angegeben und verifiziert. Der binäre Abstieg ist wie §2.3 gerechtfertigt.

**Folge (hergeleitet/übernommen):** Für binäres l gelten die früheren Einpunkt-Linear-Kurventests jetzt auch bei zusätzlichen tatsächlichen Faserausfällen. Für nichtbinäres l greift der alte Schluss, dass die sechs übrigen echten Fasern voll sind (Vorgänger §5). Somit fällt der echte Singularfall der Nr.14/20 ganz unter deren Minimalindexpreis zwei. Nr.23 fällt für die linearen Kurven; übrig bleibt bei Minimalindexsumme drei die echte (1,2)-Annullatorkurve auf der einen alten Tafel. Das ist jetzt der kleinste Kurvenrest des Singularfalls; keine freie neue T-Tafel mit Zusatzdefiziten muss erzeugt werden. Der (1,2)-Volltest ist hier nicht durchgeführt; die alte lineare Aufzählung ist dafür nicht vollständig.

## 4. Rechtsrang 14: (4) ausdrücklich bedingt (hergeleitet/nachgerechnet)

Bei m'=14 ist nach konservativer Projektion nur B*≥22 gesichert, während Satz S bei h=7 den Preis B*≤23 liefert. Mit (4) aus `theta-drei.md` hätte man B*≥24 und damit sofort den Ausschluss. Der genaue fehlende Anschluss ist die **gemeinsame Farbprojektion** der B unabhängigen reinen τ-Richtungen, nicht der Rang einer beliebigen beweglichen Linie.

Die explizite Gegenprobe in `projection_control.py` zeigt, weshalb eine bloße Anwendung von Lemma S auf den rohen Pfadraum nicht genügt. Rechtsraum F₂³, dropped line ⟨k⟩. Am äußeren Punkt p wähle zwei reine Richtungen p⊗x,p⊗(x+k) in verschiedenen Paarfarben; am Punkt q entsprechend q⊗y,q⊗(y+k), mit x,y modulo k unabhängig. Die vier τ-Richtungen sind unabhängig; Projektion verliert zwei davon. Die vier rohen Pfadvektoren sind jeweils mit verschiedenen inneren quadratischen Farben multipliziert. Projektion der rohen Pfade verliert **null** Dimensionen. In derselben Paarfarbe verliert sie dagegen zwei. Das ist ausdrücklich nur eine synthetische Graphpaar-Teilkonfiguration, kein 74er und keine Widerlegung von (4) im tatsächlichen Profil. Sie widerlegt aber die formale Ableitung einer höchstens eindimensionalen τ-Verlustschranke allein aus der Rohpfad-Verlustschranke f₁≤1. Die generische Pfadauswertung über F₂(v) kann hier ebenfalls nicht unbesehen mit dem binären dreiteiligen Pfadraum identifiziert werden. Deshalb trenne ich m'=14 weiterhin: mit (4) ausgeschlossen; ohne (4) B*=22,23 offen, kein neues behauptetes Profil.

## 5. Nr.23, h≤6 (nachgerechnet)

Übernommen aus theta §1.2 und R3h §5.2: Die H-Familie ist nicht konstant, also h≥6; die reine quadratische Sechserlage ist durch die älteren Tests erfasst. Eingang für den linearen Sechserraum sind die 12 Vollbild-B26-Markierungen sowie die zwei Rang-14-B24-Markierungen (letztere mit der ausdrücklich übernommenen Projektion (4)) aus R3h §6. Die linearen Sechserraum-Transportergleichungen werden unabhängig im neuen Python-Programm `six.py` aus den Polynomkoeffizienten der fünf H-Generatoren aufgestellt. Die einzige rohe Relation wird per Cofaktoren und ggT bestimmt. Für die eine Ausnahme (ε=1) wird die tatsächliche W-Richtung modulo der reinen Punktfaser erfasst; statt des gesamten zweifarbigen Ausnahme-Oberraums sind die drei Einzel- und die Dreierfarbe getrennte Wahlen; die volle ξ-Signatur bleibt an denselben Rohquotienten gebunden.

Ergebnis: alle zwölf B26-Markierungen behalten insgesamt 248 exakte Block-/Signaturmarkierungen; alle zwei B24-Markierungen behalten vier. Auf den vier B26-Markierungen der Tafel (81,1024,16544) ist I eindimensional und der reine Kapazitätsüberschuss eins, daher können höchstens zwei Punkte nicht voll sein. `sixdual.py` wendet den Einfarb-Dualtest aus §1.2 an, jetzt mit dem vollständigen Zielspann in jedem Maskenschnitt (keine ungerechtfertigte Ω-Sättigung bei B*>B). Es bleiben alle 176 geprüften Markierungen; die übrigen 72 werden durch diesen spezifischen Test nicht erfasst. Kein Vollverfahren. Das fehlende Werkzeug ist der gemeinsam gewählte nichtvolle reine Blockspann B=25 in der größeren Potentialhülle B*=26 und dessen tatsächliche Farbverteilung, bzw. der korrekte projizierte Blockpreis bei m'=14. Die vier bzw. 248 Signaturmarkierungen sind vollständig im Referenzregister; kein h=6-Ausschluss aus der bloßen Tatsache, dass das frühere B25-Register leer war.

## 6. Rest und Reproduktion

| Teilfall | genaues verbleibendes Register / Urteil |
|---|---|
| Nr.14/20/23, h=8 oder h=7,j(ℒ)=3 | ausgeschlossen nach Vorgänger, übernommen |
| h=7,j(ℒ)=2,m'=15,B*=25,sₖ=2,Faktorfall | **alle drei Zeilen ausgeschlossen** (unter der Vollständigkeit des Vorgängerregisters) |
| h=7,j(ℒ)=2,m'=15,B*=25,sₖ=1 | zehn T-Vertreter für die linearen Kurven der Nr.14/20; bei Nr.23 elf für den noch möglichen nichtlinearen Typ, zehn für den linearen; `ref/liftiso.jsonl` |
| h=7,j(ℒ)=2,m'=15,B*=25,sₖ=2, echter Einpunkt | Nr.14/20 ausgeschlossen; Nr.23 nur noch (1,2)-Annullatorkurve auf der alten Tafel |
| h=7,j(ℒ)=2,m'=14 | mit (4) ausgeschlossen; ohne (4) B*=22,23 offen, siehe §4 |
| Nr.23 h≤6 | 12 Vollbild-B26-Markierungen mit 248 Block-/Signaturmarkierungen und 2 B24-Markierungen (Rang14, unter (4)) mit 4; der breitere projizierte Rest ohne (4) nicht erfasst |
| Nr.14/20 h≤6 | unveränderte alte Register; hier nicht neu bearbeitet |

Keine der drei ganzen R3h-Zeilen ist damit bereits erledigt. Insbesondere kann aus dem Ausschluss der Diagonaltafel nicht auf den Ausschluss eines beweglichen reinen Verlustlinienkerns geschlossen werden.

**Vermutet (nächster engster Angriff).** (1) Auf den zehn nicht aus dem alten Einpunkt-Test erfassten Verlustlinien-Vertretern die H-Kurve exakt im zweidimensionalen Annullator erzeugen; da das binäre T-Raumregister nur elf Zeilen hat, sollte eine einzige polynomial-lineare Prüferarchitektur alle erfassen, statt 7er-Hüllen neu zu erraten. (2) Auf der kanonischen Einpunkt-Tafel bei u=3 nur noch einen linearen und einen quadratischen minimalen Annullatorgenerator gleichzeitig mit dem Rohkanal K₀ und dem einzigen außergewöhnlichen Y-Block erzeugen. (3) Für Rechtsrang14 die projizierte (**gemeinsam farbmarkierte**) Blockverlust-Ungleichung ersetzen, nicht die unzulässige rohe Kurzform von (4) erneut verwenden.

**Reproduzierbarkeit (nachgerechnet).** Der vollständige POSIX-Aufruf `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh` lief vor Abgabe einmal am Stück auf zwei CPU-Kernen. **952 Sekunden (15 Minuten 52 Sekunden), Rückgabecode 0.** Alle 22 Referenzdateien und drei SHA256-Vergleiche der größeren Zwischenregister stimmen byteweise; auch alle fünf Eingabedateien stimmen. Die Protokolldatei `ref/full-run.txt` enthält die tatsächliche Ausgabe. Kein CAP in den vollständigen Diagonal-Endläufen. Die sechs CAP-Markierungen im fakultativen Verlustlinien-Blockpilot stehen ausdrücklich als offen im Register.

Gegenproben: (i) der absichtlich abgeschwächte Einfarb-Dualtest lässt im ersten Diagonalmodell noch **77** Markierungen zu, der vollständige gemeinsame Farbtest keine; (ii) Entfernen eines zweiten Punkts in einem freien Label erhöht den Hebungsrang von 4 auf 5, erkannt; (iii) absichtlich gelöschter mittlerer Koeffizient der drei Graphpaarfarben wird in allen drei Fällen erkannt; (iv) Rohprojektion und τ-Projektion verlieren im synthetischen Gegenmodell 0 bzw. 2 Dimensionen. Zusätzlich 5120 unabhängige Rohproduktvergleiche, 250 kleine Brute-Force-Maskenvergleiche und 250 F₄-Rangkontrollen. Die numerischen Eingangsregister und die eigenen Programme sind im ZIP, keine fremden Berichte. Kein Lean-Lauf. Die Gegenlesung der übernommenen Pol-/Mehrkanalkette und der neuen Farbsätze bleibt erforderlich.
