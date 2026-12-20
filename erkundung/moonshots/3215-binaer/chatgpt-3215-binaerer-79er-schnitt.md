Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Schnitt von ⟨3,2,16⟩ auf ⟨3,2,15⟩

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen. Datenstand: [38f765f](https://github.com/Justus42/matmul-rank-n2m/tree/38f765ffecca39a05fc4ea747ae65f2f47fd1783).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Roh bleiben mindestens **76** Produkte; optimale Neubasierung je linkem Faktor erreicht genau **75**. | Herleitung und vollständige endliche Rechnung | Sechs Dateien (fünf verschiedene 79er-Termmengen), sämtliche 2.147.450.880 zulässigen Schnittpaare je Datei |
| Keine Einsparung durch beliebige Neuzerlegung in einem linken Teilraum der Dimension höchstens 4 bei sonst unveränderten Produkten. | Herleitung und vollständige endliche Rechnung | Alle 150 optimalen Schnittpaare mit Dateivielfachheit, nach Zusammenfassung je Linksfaktor |
| In Dimension 5 bleiben **21 Fenster mit zulässiger Belegungszahl**. | Positive Belegungsvektoren exakt nachgerechnet; negativer Rest mit MILP | Pilot: je ein bester Schnitt aus s0 und s2; keine Faktorrealisierung |
| 16.136 einzelne Flips mit Nachkompression und ein Lauf über 3.000.000 Flips fanden keine Kürzung. | Gerechnet, heuristisch | 107 verschiedene 75er-Startzerlegungen aus den besten Schnitten; Neustart alle 512 Flips |
| **Kein 74er.** Der Versuch entscheidet den Rang über F₂ nicht. | Geltungsbereich der Rechnung | Andere 79er, Schnitte mit höherem Ausgangswert plus größere Umbauten, und freie Konstruktionen nicht ausgeschlossen |

## 1. Vollständiger Schnitttest (hergeleitet)

Sei `E = F₂¹⁶`. Jedes Paar aus einer Normalform λ ∈ E* und einer Richtung d ∈ E mit λ(d) = 1 gibt denselben 15-dimensionalen Spaltenraum für Eingabe und Ausgabe: B wird auf H = ker λ eingeschränkt, und für die Ausgabe benutzt man H ≅ E/⟨d⟩. Die Ausgabekoordinaten müssen zur Eingabeeinbettung passen. Im Code nimmt man für den Quotienten die Standardbasis außer der Pivotkoordinate von d und für die Eingabe ihre Repräsentanten `e_j + λ(e_j)d` in H. Damit bleibt die Matrixmultiplikationsidentität erhalten.

Ein Eingabeterm verschwindet genau dann, wenn seine beiden Zeilen in ⟨λ⟩ liegen. Ein Ausgabeterm verschwindet genau dann, wenn seine drei Zeilen in ⟨d⟩ liegen. `rawcheck.py` zählt die Vereinigungen dieser Mengen einschließlich aller generischen Richtungen. Die Anzahl sämtlicher Paare ist (2¹⁶−1)·2¹⁵.

Für jeden festen Linksfaktor a wird der Rest zu einer gewöhnlichen Matrix M_a = Σ b_i c_iᵀ. Eine Rangfaktorisierung ist optimal innerhalb dieser Faser. Für die Vollständigkeit des Tests braucht man nicht Milliarden Matrizen zu bilden: Im Spann der rechten Faktoren einer Faser kann nur eine Matrix mit eindimensionalem Zeilenraum unter der Quotientenabbildung neu verschwinden. Deren einzige Zeilenrichtung ist eine der explizit gesammelten Normalen λ. Entsprechend rechts für d. Außerhalb dieser beiden endlichen Listen ist der Kern der betreffenden Abbildung in jeder Faser unverändert. Zwei Abbildungen mit demselben Kern identifizieren ihre Bilder isomorph, also sind die Ränge von M_a gleich. Daher genügt ein kompatibler Repräsentant je Kombination aus Spezialrichtung und generischem Fall. In der optimalen Klasse sind alle λ und d explizite Spezialrichtungen; die 150 Schnitte sind deshalb tatsächlich sämtliche optimalen Schnittpaare dieser Dateien, nicht bloß eine Stichprobe.

| Datei im Anhang | Rohminimum | Anzahl roher Minima | Minimum nach Faserkompression | Anzahl bester Schnittpaare |
|---|---:|---:|---:|---:|
| s0, Lean-Export | 76 | 49 | 75 | 22 |
| s1, Fano-Paar | 76 | 49 | 75 | 22 |
| s2, Codex Q11 | 76 | 84 | 75 | 40 |
| s3, Opus-Flip s3k4b4-s3 | 76 | 6 | 75 | 22 |
| s4, Opus-Flip zufall-s2 | 76 | 2 | 75 | 22 |
| s5, Opus-Flip zufall-s7 | 76 | 5 | 75 | 22 |

**Nachgerechnet:** s0 und s1 sind dieselbe Termmenge (andere Reihenfolge). Alle sechs Eingabetensoren und sechs ausgegebenen 75er wurden mit der vollständigen Brent-Identität verglichen. Ein konkretes 75er-Zertifikat: s0, λ=4100, d=6272 (Bitmasken, niederwertigstes Bit = erste Spalte), in `s0.json.best`. Das ist keine neue Rangobergrenze gegenüber der üblichen 75.

## 2. Der bessere Hebel: dieselben Produktzahlen in allen Quotienten (hergeleitet)

Friert man alles außerhalb eines linken Teilraums F ein, bleibt ein Tensor mit linken Faktoren in F. Für einen Ersatz mit n_u Produkten in jeder Richtung u ∈ F\{0} ist für **jeden** Dualteilraum Z ≤ F* dieselbe Buchung nötig:

`Σ_{u∉Z⊥} n_u ≥ L(Z)`.

Für L(Z) nimmt man das Maximum der Eingabe- und Ausgabeflachränge des projizierten Tensors und der aufgerundeten Summe der Matrixränge seiner nichtnulligen Kontraktionen, geteilt durch 2^(dim Z−1). Denn ein Produkt mit sichtbarem Linksfaktor zählt in genau 2^(dim Z−1) dieser Kontraktionen. Die Ränge werden am echten Teiltensor berechnet, nicht an den einzeln ausgewählten Ausgangstermen.

- **Dimension 2:** Die drei Kontraktionen und die Flachränge reichen schon. Sollten alle Ausgangsterme in einem kleineren Teilraum liegen, projiziert man eine Ersatzzerlegung dorthin zurück; das kann ihre Länge nicht erhöhen.
- **Dimension 3:** Für eine angenommene Ersatzlänge r liefern die sieben Kontraktionen Lasten h_z ≥ Rang(M_z), Σ h_z = 4r. Die Lasten bestimmen den Belegungsvektor: `n_u = (Σ_{z(u)=1} h_z)/2 − r`. In 133.320 voll aufspannenden Fenstern blieben 392 nach den einzeln angewandten Kardinal- und Rangtests übrig. Kein Fenster übersteht die ganzzahligen Lasten *zusammen* mit den Rangbedingungen der zweidimensionalen Quotienten. Für ein Fenster, das F nicht aufspannt, greift der Rückprojektionsschluss aus dem ersten Punkt.
- **Dimension 4:** Von 87.790 voll aufspannenden Fenstern blieben 4.288 nach den ersten Rangtests übrig. Für jedes davon wurde die gleichzeitige Erfüllbarkeit der Bedingungen für sämtliche Dualteilräume Z mit einer exakten ganzzahligen Verzweigung geprüft. Jede Bedingung gibt eine Untergrenze auf einer Teilmenge und damit eine Obergrenze auf dem Komplement. Die Verzweigung propagiert diese Intervalle und probiert alle verbleibenden ganzzahligen Werte. Insgesamt 9.356 Suchknoten, kein zulässiger Vektor. Es genügt, Länge r = (bisherige Fensterlänge) − 1 auszuschließen: Ein kürzerer Belegungsvektor könnte für diesen notwendigen Test durch bloße zusätzliche Zählerwerte auf r aufgefüllt werden.

**Dimension 5 (Pilot):** Je ein bester Schnitt aus s0 und s2 ergibt nach den ersten Tests 27 bzw. 32 Fenster. Die Quotientenungleichungen lassen in 9 bzw. 12 davon einen ganzzahligen Belegungsvektor für ein Produkt weniger zu; jeder ausgegebene Vektor wurde danach exakt in den Ungleichungen überprüft. Die übrigen 18 bzw. 20 wurden nur vom MILP-Solver als unzulässig gemeldet, nicht mit dem exakten Verzweiger nachzertifiziert. Die 21 Vektoren belegen noch keine Zerlegung. Sie markieren, wo die Zählung in diesen zwei Schnitten zuerst keine Sperre mehr liefert.

Die Aussage betrifft eine *einzige* lokale Neuzerlegung auf der Basis der faserkomprimierten besten Schnitte. Mehrere aufeinanderfolgende gleich lange Umbauten können die anschließende Lage verändern. Sie sind nur durch den Flip-Lauf stichprobenartig abgedeckt. Der Schnitttest selbst ist davon unabhängig.

## 3. Empfehlung

Nicht noch einmal beliebig ein oder zwei Produkte flippen. Der nächste konkrete Versuch ist die Faktorrealisierung in den 21 überlebenden 5D-Fenstern, zuerst in dem 41er-Fenster des Lean-Exports bzw. danach in den 43er-Fenstern von Q11. „41er-Fenster“ meint 41 vorhandene Produkte, also Suche nach einem lokalen 40er für den fest vorgegebenen Teiltensor. Dort fehlt nicht noch eine weitere Lastabschätzung derselben Art, sondern der Nachweis oder die Widerlegung einer gemeinsamen Realisierung der Matrixfaktoren. Alternativ gezielt nach einem 79er mit anderen Faser-Rangverlusten suchen, statt Varianten desselben Kerns zu häufen. Ein Rang-74-Ausschluss folgt aus diesem Versuch nicht.

## Anhang

Das ZIP enthält Eingaben, Programme, Ausgaben, Reproduktionsbefehle und die vollständigen 75er. Quellen der Eingaben siehe `README.md` im ZIP; sämtliche Daten stammen aus dem dort festgelegten Commit. Keine Repo-Änderung.
