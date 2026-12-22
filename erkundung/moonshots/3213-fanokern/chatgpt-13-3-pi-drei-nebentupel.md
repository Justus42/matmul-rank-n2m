Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: die beiden Nebentupel bei π′ = 3

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Neuer Auswertungssatz: Bei vollständiger farbweiser Ausrichtung kann der Auswertungsrang nicht genau 3n−1 sein. | hergeleitet | Drei äußere Zeilen, vollständiger Produktspann; unabhängig von m und π′. |
| Der ganze Zweig mit ausschließlich binären, farbweise ausgerichteten H-Abbildungen fällt in **beiden** Nebentupeln. | hergeleitet, nachgerechnet | Die 111 Eingangszeilen je Nebentupel; nach den lokalen Filtern und dem gesättigten Viererschnitt. |
| (0,1,1): noch **66 Zeilen, 149 Breitensignaturen, 24 lokale Modelltypen**. | nachgerechnet | Nur β=w=(6,8,8), bis auf Farben; ein beweglicher H-Generator. |
| (1,1,1): noch **5 Zeilen, 8 Breitensignaturen, 20 lokale Modelltypen**. | nachgerechnet | Nur κ₀=9, j=12 oder 13; β=w=(6,8,8) oder (7,7,8). |
| Keine vollständige Konfiguration und kein binärer 64er. | hergeleitet (Grenze der Tests) | Die gemeinsamen rechten Träger der Farbspannen und die Brent-Decodierung sind nicht vollständig aufgezählt. |

## 0. Quellen und Abgrenzung

**Übernommen.** `erkundung/moonshots/3213-fanokern/` (nachfolgend das Präfix aller relativen n2m-Pfade). main zeigte beim Lesen HEAD `d5116ff1adf72da21e9b3e1fbb689ab178a0c28f`. Die neue Auftragsdatei `auftrag-chatgpt-13-3-pi-drei-nebentupel.md` lieferte bei mehreren Versuchen über GitHub und raw.githubusercontent.com HTTP 404. Ich habe daher den vollständigen Auftrag aus der Nachricht vom 22.12., 13:42 MEZ, als Arbeitsgrundlage benutzt. Keine Aussagen zu (0,0,1); insbesondere ist keine Zeile dieses anderen Nebentupels ausgewertet worden. Keine Berechnung zu m=14,15.

- `chatgpt-13-3-pi-drei.md` §§1–2, 5–6; `gegenlesung-13-3-pi-drei-kern.md`, insbesondere P1, P4; `gegenlesung-paarzahl.md` §4.
- `chatgpt-straffe-kette-13-3.md` §2.2, Lemma D bei Fable (`erkundung/a10-a12/fable-beweisarchitektur.md` §8); Lemma S ebenda §3 und Rangliste in `fable-beweisarchitektur-m13.md` §0. Wir benötigen f₁=1, f₂=3, f₃=5, f₄=7 (dimensionaler Pfad-Schnitt in j rechten Richtungen).
- `fable-13-3-rest.md` §§1–4 (Klassenraum, starre Farben, Satz U); die Formel für zwei Pakete ist **nicht** unverändert übernommen.
- `chatgpt-13-3-pi-vier-theta-zwei.md` §§2–6 (Keil, gemeinsamer Normalenpunkt, Transversale), `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` (mein voriger Bericht; Auswertungsträger und binärer Stift), diesmal mit neuer Rechnung.
- Register `chatgpt-13-3-pi-drei/refs/rest.jsonl`, Git-Blob `ba6bf098f9885b57d327cbb2608097757aadac21`. Die beigefügte input.jsonl enthält nur π′=3 und die beiden beauftragten Tupel (111 Zeilen, 388925 Breitensignaturen je Tupel; SHA256 `b1b62ab06bd22de16b344e1d9777637da186d2bcbb1e8906de183891dbbaf2b7`). Der alte D-Eintrag ist D_in, nicht ein Labelraum.

Die übrigen Eingänge (insbesondere Rahmenbrücke, Pfadraum und Maximalität der inaktiven Basis) sind die im π′=3-Bericht übernommenen Eingänge. Keine erneute Ableitung der allgemeinen DIM-Sätze oder neuer Lean-Lauf.

## 1. Ein Paket und ein Zusatzgenerator

**Hergeleitet.** A=F₂³, X=F₂¹³, E=A⊗X, Π(p,q;x,y)=(p⊗x,q⊗y,(p+q)⊗(x+y)), R=Π⁻¹(V), dim V=25. Der reine Pfadraum B=⊕B_c hat β=22. Nach der präzisierten Paarzahl gilt c=1 im Nebentupel (1,1,1); bei (0,1,1) liefert die in π-drei §2 hergeleitete lokale Relationsdimension t=π′−1−qΩ=1 genau ein Dreierpaket. In beiden Fällen sind p=22 Graphpaare vorhanden (22=24−1−1); alle Paare liefern B.

Basisübersicht:

| u | Paarprodukte | Paket-Y | zusätzliches einzelnes Y | Ω | aktive Ω mindestens |
|---|---:|---:|---:|---:|---:|
| 0 | 44 | 3 | 1 | 16 | 16−κ₀≥7 |
| 1 | 44 | 3 | 0 | 17 | 17−κ₀≥8 |

Sei P der Paketpunkt, r_c sein rechter Wert in Farbe c. Die 47 Basis-Y aus Paaren und Paket erzeugen Y₀, Π(Y₀)=V₀ mit dim V₀=24 und Y₀∩τ(E)=τ(E₀), E₀=B^E⊕⟨P⊗(r₀+r₁+r₂)⟩, dim E₀=23. Hier ist B^E=Σ_c B_c in E direkt, weil Paardifferenzen unabhängig sind. Der dritte Defektgenerator Z* ist bei u=0 das einzelne Y (bis auf Farben links (Q,Q), Q=P oder Q≠P), bei u=1 eine Ω außerhalb V₀ (existiert, weil Y-Pfadrang=25−u). Schreibe seine linken Werte Q_c und rechten Werte z_c. Bei Ω normiere (Q₀,Q₁,Q₂)=(1,2,3) und P=1 oder 4; bei Y normiere P=1, Q=1 oder 2, Q₂=0. Farbenpermutationen werden zurückgesetzt. Diese Normierung benutzt GL(A) und die simultane innere Farbpermutation.

Die Defektklasse des Produkts modulo B wird von (a₀,a₁,b)∈F₂³ angegeben, a₂=a₀+a₁. Ihre Farbprojektion ist

    a_c P⊗r_c + b Q_c⊗z_c mod B_c .

Der lokale Labelraum hat Dimension d_c∈{1,2}: Paketlabel 1, Zusatzlabel e_c∈{0,1,2} (0=pure Komponente, 1=Kollision mit Paketlabel, 2=unabhängig), d_c=1+[e_c=2]. Bei Y ist e₂=0 und e₀,e₁≠0; bei Ω dürfen Nullkomponenten vorkommen. Das Modell verlangt, dass die sieben Nichtnulltupel injektiv in die drei Labelräume gehen; jedes mit genau einer Nichtnullfarbe und dort einem einfachen Vertreter fällt, weil es sonst einen reinen Pfad außerhalb B gäbe. Insbesondere muss wenigstens eine Farbe d_c=2 haben: Bei drei eindimensionalen Räumen wäre entweder Injektivität verletzt oder die drei Einzelfarbvektoren wären im Bild.

**Hergeleitet.** Der neue Klassenraum ist R/Y₀ mit Dimension 17. Er wird durch die Klasse von Z* und die Ausgabe E/E₀ (Dimension 16) direkt beschrieben. Für ein beliebiges Ω (p,q;x,y) ist das Klassenpaar (b,n_c mod E₀), wobei nach demselben Abziehen von Paarpartnern und Paketstücken wie bei Fable Satz 1 gilt:

    n₀ = q⊗x       + b Q₁⊗z₀ + a₁ P⊗r₀
    n₁ = p⊗y       + b Q₀⊗z₁ + a₀ P⊗r₁
    n₂ = q⊗(x+y)   + b Q₁⊗z₂ + a₁ P⊗r₂ .

Die Formel ist in E/E₀ gemeint. Begründung: Ziehe bZ* ab; der Pfad liegt nun in V₀. Ziehe die zwei passenden Paket-Y und anschließend die Paarpartner der reinen Komponenten ab. Beim Kreuzblock q⊗x ergibt sich zunächst die Korrektur aus r₁+r₂, statt r₀; ihre Differenz ist die Paketsumme in E₀. Die anderen beiden Formeln folgen durch die Diagonalbedingungen. Bei u=1 bilden die 17 Ω die Basis der Klassenpaare. Bei u=0 bildet das zusätzliche Y das Paar (1,0); daher bilden die 16 angegebenen n_c der Ω modulo E₀ eine Basis. Der Unterschied zu zwei Paketen ist das gemeinsame bit b, nicht eine dritte unabhängig frei wählbare Farbkoordinate.

## 2. Farbquotient und starre Farben

**Hergeleitet.** D_c sei die Projektion von V, w_c der rechte Spann von B_c, Ŵ_c der rechte Spann von D_c. Schreibe dim Ŵ_c=w_c+t_c, t_c≤d_c. Für jede sichtbare Zusatzfarbe und für alle drei Farben bei u=1 gilt

    E = E₀ + A⊗Ŵ_c,       3(w_c+t_c)−β_c ≥ 16.

Bei u=0 und c=2 ist z₂ nicht durch D₂ gebunden. Behalte b als eigene Koordinate und verschiebe den festen Summanden b Q₁⊗z₂ heraus. Die 16 Ω liefern dann unabhängige Paare modulo B₂, also

    3(w₂+t₂)−β₂ ≥ 15.

Diese letzte −1 ist notwendig; Fables alte Formel 16 ohne Zusatzkoordinate ist in der fehlenden Farbe nicht hergeleitet. Sichtbare Fünferfarben haben zwingend β=w=5,d=t=2, Ŵ-Breite sieben, wie beim Zweipaketfall. Bei fehlender Zusatzfarbe gilt β≥6; die sechs reinen und eine Paket-Rechte sind bei β=6 direkt. Allgemeiner ist jede Farbe mit w_c+t_c=β_c+d_c rechts direkt.

**Hergeleitet.** Für eine rechts direkte Farbe a mit D_a-Rang β_a+d_a ist die Gradsatzlücke Δ_a aus Fable Satz U höchstens

    e_a = 3(w_a+t_a)−β_a−16+[u=0 und a=2].

Denn die Kreuzvertreter haben nach Quotientieren der punktweisen Diagonalräume mindestens 16−d_a (bzw. 15−d_a) Rang. Die Paketkorrektur ist punktweise diagonal. Bei Ω als Zusatzgenerator können wir zunächst die Kombinationen mit b=0 verwenden; die zusätzliche Kreuzkorrektur fällt dort weg. Bei der fehlenden Y-Farbe entfernt die eigene b-Koordinate höchstens eine Dimension. Die punktweisen Rechtsräume der direkten Farbe summieren sich direkt; dies ist genau der Beweis des Gradsatzes, mit dem angegebenen Schlupf. Daher folgt aus Satz U für jede Reihenfolge (a,b,c):

    2(w_c+t_c)+β_b+d_b+e_a ≥ 26.

In den übrigen Farben benutze ich diesen Gradsatz nicht.

## 3. Lokale Labelmodelle und Schlüssel

**Hergeleitet.** Quotientiere X nach dem reinen Rechtsspann W_c. Wähle die beiden Rechtswerte der Generatoren im Quotienten als n₁,n₂ (Ränge 0,1,2). Die normierten Möglichkeiten sind 0/0, 1/0, 0/1, 1/1 sowie die geordnete Basis 1/2. Bei Kollision e_c=1 muss P⊗n₁=Q_c⊗n₂ gelten, bei e_c=0 ist n₂=0. Ein Vertreter von Label l am Punkt R ist nur möglich, wenn sein Quotient

    (l&1) P⊗n₁ + (l&2) Q_c⊗n₂

im einfachen R-Kanal liegt. Bei d_c=1 ist nur das erste Labelbit relevant. Folglich sind bei t_c=d_c die Vertreterpunkte bereits exakt durch die Generatorpunkte festgelegt.

Für Δ=β_c−w_c=0,1 wurde dies exakt verfeinert: Wähle aus einer reinen Basis w_c unabhängige rechte Werte als Rechtsbasis. Die Δ übrigen reinen Tensoren sitzen an Δ Punkten E_i und haben frei gewählte rechte Koeffizienten; hinzu kommen d_c Labelgeneratoren an P und gegebenenfalls Q_c. An jeder Rechtsbasisstelle j gibt es eine reine linke Richtung L_j≠0 und ein (Δ+d_c)-Bit-Wort c_j. Für eine Wahl a=(reine Zusatzkoeffizienten,Label) ist der Summand F_j(a) die Summe der entsprechenden linken Generatorpunkte. Ein einfacher Vertreter bei R existiert genau dann, wenn für **eine gemeinsame Wahl** der Zusatzkoeffizienten

    F_j(a) ∈ span(R,L_j)  für alle j
    und der rechte Quotient bei R liegt.

Unabhängigkeit der reinen Zusatz- und Labelgeneratoren bedeutet: kein a≠0 hat zugleich Nullquotient und F_j(a)∈⟨L_j⟩ für alle j. `local.py` führt eine vollständige Schnitt-DP über diese beiden Masken durch. Gleiche Maskenzustände werden einmal behalten, Nullrolle kann jede kürzere Rollenliste auf w_c auffüllen. Das gespeicherte Rollenwort realisiert die lokale Maske. Δ≥2 wird in der ersten Runde ausschließlich mit der projizierten Obermenge behandelt; bei Keil- und Relationsschlüssen werden dann nur die tatsächlich erzwungenen Generatorvertreter benutzt. Im letzten Rest gilt überall Δ=0.

**Hergeleitet.** Maximalität der Zahl inaktiver Ω: Bei festem linken (p,q) müssen die Defektklassen der aktiven Basis-Ω linear unabhängig sein. Denn eine nichtleere Nullsumme dieser Klassen würde ein inaktives einfaches Produkt mit derselben linken Matrix ergeben, das einen Aktiven in der Basis ersetzen kann. Daher ist die gemeinsame Schlüsselkapazität

    C = Σ_{(p,q), p≠q≠0} rank₂{(a₀,a₁,b) zulässiger Schlüssel} ≥ 16+u−κ₀.

Das ist strenger als die Zahl der verschiedenen Schlüssel, sobald mehr als drei Klassen an einer linken Matrix erlaubt sind.

Die Rohformel n_c aus §1 liefert im Quotienten nach W_c einen expliziten Tensorwert je Schlüssel. Für u=1 wird das Paar mit b getestet, bei u=0 nur der korrigierte Tensorwert, außer in der fehlenden Farbe, wo b behalten wird. Der Spann muss Rang mindestens max(0,16+u+β_c−3w_c) haben; der nicht erfasste Teil (A⊗W_c)/B_c hat höchstens 3w_c−β_c Dimensionen. Inaktive Schlüssel und reine Paare liefern in diesen Quotienten null. Das Programm testet die drei Kanäle gemeinsam an derselben Schlüsselliste.

## 4. Keile und ein neues Auswertungslemma

**Übernommen.** Generische Darstellung F=F₂(z), dim H_v=4, k_H≥12−u und ℰ:X_F→A_F⊗H_v* von Rang k_H. Die drei gewichteten Keilbedingungen sind λ_c ℓ_c∧ℰ(ρ_c), mit Summe null. Die λ_c sind über F₂ unabhängig (in einem Chart: 1+z,z+z²,z). Ihre Inversen haben nach gemeinsamer Normierung und Umbenennung die Koeffizienten ε=(1,z,1+z). Der reine Pfad hat Keil null.

**Hergeleitet.** Das Paket gibt gewichteten Normalenvektor s in allen drei Farben. Das Zusatz-Y gibt t in zwei sichtbaren Farben und 0 in der dritten. Die Zusatz-Ω hat drei Keile t₀,t₁,t₂ mit t₂=t₀+t₁. Der Keil des lokalen Labels l ist die entsprechende Linearkombination; Kollision e_c=1 erzwingt t_c=s, e_c=0 erzwingt t_c=0 (die fehlende Y-Farbe besitzt kein t). Jeder tatsächliche Vertreterpunkt R annihiliert seinen Keil. Wir lösen diese binären Gleichungen für skalare Normalen (6 bzw. 9 Bit). Der Lösungsraum N liefert alle möglichen Koeffizienten des vektorwertigen Keils. Sind seine Normalen insgesamt in einer binären Geraden ⟨f⟩, kann der gemeinsame-Normalenpunkt-Schluss verallgemeinert werden:

Alle nichtnulligen Keilgeneratoren liegen links in ker f. Die Rechten der übrigen, ausgerichteten Generatoren an Punkten außerhalb ker f spannen X, nach P4: Einschränkung der äußeren Linken auf f, dann eines hypothetischen rechten Annullators, tötet alle Produkte, aber nicht τ(E). Also U=ℰ(X)⊂A⊗M_f, M_f=fℰ(X). Ein Ω mit nichtnulligen Keilen hat mindestens zwei solche Farben; seine ganze Ebene liegt in ker f und seine rechten f-Auswertungen sind null. Bei allen übrigen Ω sind die Farben ausgerichtet mit gemeinsamem Koeffizienten. Ihr projizierter Kreuzblock modulo fℰ liegt in U, genauso jeder Y-Kreuzblock. Vollständigkeit von τ(E) verlangt daher A⊗M_f⊂U. Weil dim₂ U≤13 und k_H≥11, folgt dim₂ M_f=4 und eine binäre Basis davon ist eine F-Basis. Sämtliche Rohkeile sind darin binär. Die F₂-Unabhängigkeit der λ_c erzwingt dann, dass sie einzeln null sind. Das funktioniert auch beim Zusatz-Ω-Generator und bei k_H≥11; im alten π′=4-Beweis war k_H=12 benutzt.

### 4.1 Allgemeiner Rang-defekt-eins-Ausschluss

**Hergeleitet. Satz.** Es seien n ausgerichtete Auswertungsabbildungen X→A gegeben, A dreidimensional, so dass jedes einfache Pfadbild P⊗r den Wert P⊗α erhält. Wenn ihr gemeinsames Bild I⊆A⊗M, dim M=n, Kodimension eins hat und der Produktspann die gesamte Ausgabe τ(A⊗X) enthält, entsteht ein Widerspruch.

*Beweis.* Angenommen, I hat einen nichtnulligen Annullator L:A⊗M→F, als Abbildung L:M→A* betrachtet. Die Keilabbildung A⊗I→Λ²A⊗M ist surjektiv: Würde ein nichtnulliges Funktional ihren Bildraum annullieren, so gäbe es eine alternierende, M-wertige Dualbilanz, deren Kontraktionen A→(A⊗M)* alle im eindimensionalen I^⊥ liegen. Ein nichtnulliger Skalarschnitt in M wäre eine nichtnullige alternierende Form von Rang höchstens eins; alternierende Formen haben geraden Rang, also unmöglich.

Die Y tragen null zur Keilausgabe bei; auf Ω erzwingt Additivität der drei rechten Werte den gemeinsamen Koeffizienten α. Ihre Keilausgabe ist (p∧q)⊗α, als Normalentensor n_ω⊗α identifiziert. Wegen L(p,α)=L(q,α)=0 gilt L(α)∈⟨n_ω⟩. Unter id⊗L werden folglich sämtliche Normalentensoren zu symmetrischen Tensoren in A*⊗A*. Die vollständige Keilausgabe müsste aber auf A*⊗im(L) surjizieren. Dieser Raum enthält für 0≠v∈im(L) und n∉⟨v⟩ den nichtsymmetrischen Tensor n⊗v. Widerspruch. ∎

Folgerung: Ist der generische Keil null, ist H_v die Skalarkörpererweiterung seines binären ausgerichteten Lösungsraums. Da k_H≥11, zwingt der Satz k_H=12. Der rechte Kern K ist **auch bei u=1 eine Gerade**, nicht möglicherweise eine Ebene. Ebenso sind im Modell mit genau einem beweglichen H-Generator die drei konstanten Abbildungen gemeinsam von Rang neun: ihr Rang ist mindestens acht, und der Wert acht ist durch denselben Satz ausgeschlossen. Ihr gemeinsamer rechter Kern hat deshalb Dimension vier.

## 5. Der binäre Zweig: gemeinsame Fano-Relation statt einzelner Fremdvertreter

**Hergeleitet.** Bei Keilnull hat die binäre Auswertung Rang zwölf. Jede Farbe benötigt vollen Normalenspann Λ²A⊗M (Rang zwölf). Enthält ihre symmetrische Farbhülle Sym²(A)⊗N mit dim N=d, so verbleiben modulo N mindestens 3(4−d) Normalendimensionen. Der Normalenpreis aus π-drei §3.3 liefert

    dim D_c ≥ 6d + ceil(3(4−d)/2).

Eine Relation zwischen einem Labelgenerator und einem Vertreter an einem anderen Punkt (auch ein Mischlabel an einem fremden Punkt) wird über die sieben Fano-Punkte gesammelt. Schreibe l_R für die formale Labelsumme am Punkt R; die rohen rechten Werte v_R erfüllen Σ R⊗v_R=0. Nach Auswertung sind die sieben R²⊗α_R in einer Summenrelation; alle α_R sind gleich α, weil die sieben R² genau die eine Relation haben. Für α≠0 entsteht die ganze symmetrische Richtung Sym²(A)⊗⟨α⟩. Bei dim D_c≤10 ist das unmöglich (Preis elf); selbst in einer großen Farbe können nicht zwei unabhängige α auftreten (Preis 15). Da β=22 und die kleinen Farbgrenzen aus §2 gelten, gibt es in den nach dem Quotiententest übrig gebliebenen Modellen höchstens eine große Farbe.

Zuerst testet `normal.py` nur die erzwungenen Labelvertreter über dem eindimensionalen K. Jeder nichtnullige l_R einer billigen Relation braucht einen einfachen Vertreter über K. Die Spanndifferenz gleichlabeliger Vertreter liegt in B_c∩(A⊗K). Addiert man die drei farbweisen Kerndimensionen und die Dimension der Defektklassen, deren sämtliche Farbwerte über K vertreten sind, erhält man einen unteren Preis für dim V∩(A⊗K)³; er darf eins nicht überschreiten. Die Rechnung ist bewusst großzügig, da sie die Fano-Summe noch nicht erzwingt.

**Hergeleitet.** `relations.py` hält nun alle Fano-Relationen eines lokalen Modells gemeinsam fest. Für teure Relationen einer großen Farbe gibt es höchstens den einen α≠0; setze S=ℰ⁻¹(A⊗⟨α⟩), dim S=4, K⊂S. Bei billigem Fall liegen alle v_R in K. Bei teurem Fall schreiben wir v_R=(k_R,R⊗α) in S≅K⊕A. Aus Σ R⊗v_R=0 folgt genau Σ R⊗k_R=0, da Σ R²=0. Die k_R sind somit die Werte einer affinen binären Funktion am Fano-Punkt; alle 16 Möglichkeiten (Lemma H, auch direkt über die drei Summengleichungen prüfbar) werden aufgezählt. Für l_R≠0 muss v_R≠0 sein; im teuren Fall gehören auch sämtliche Punkte mit l_R=0 als nichtnullige pure Tensoren zur Relation. Jede Option ist ein konkreter augmentierter Spann (Tensor, lokales Label). Die Bildprojektion auf Tensoren muss injektiv sein; sonst gäbe es eine Labelrelation ohne Tensor. Für jede Farbe werden die möglichen Spanne aller Relationen gemeinsam durch Vereinigungs-DP berechnet. 
Für W=K,S wird der Rangpreis aus den B_c∩(A⊗W) plus dem gemeinsamen Defekt-Labelraum wie oben berechnet; verlangt sind f₁=1 und f₄=7. Die von der DP gehaltenen Unterräume sind Teilräume tatsächlicher Konfigurationen, nicht als ganze lokale Farbspannen behauptet. Ein Zustandslimit gibt niemals einen Ausschluss, sondern eine explizite Relaxation zurück.

### 5.1 Gesättigter Viererschnitt

**Nachgerechnet.** Nach der Relations-DP blieben im binären Zweig 80 lokale Modelle bei u=0 und 14 bei u=1. In **jeder** zulässigen Dimensionskombination (nicht nur für den gespeicherten Zeugen) ist der Viererschnitt saturiert, und in genau der großen Farbe a ist sein reiner Rang sieben; alle d_a Labeldimensionen haben Vertreter über S. Die möglichen Tupel (β_a,d_a,reiner Schnitt, Labelmaske, Gesamtpreis) sind:

| u | Tupel | Anzahl Dimensionskombinationen |
|---|---|---:|
| 0 | (10,1,7,3,7) | 16 |
| 0 | (10,2,7,15,7) | 56 |
| 0 | (11,1,7,3,7) | 8 |
| 1 | (10,1,7,3,7) | 14 |

**Hergeleitet.** Projiziere X nach X/S. Die Breite ist neun, E′ hat Dimension 27. Das Bild E₀′ hat Dimension höchstens 23−7=16. In der großen Farbe ist D_a′=B_a′, weil alle Labels über S vertreten waren. Ihr reiner Rang ist β_a−7 (oder kleiner), damit rechte Breite höchstens β_a−7. Sie ist eine sichtbare Zusatzfarbe. Die Klassenformel aus §1 bleibt für Ausgabekombinationen nach Projektion gültig, auch wenn Klassen verloren gehen; dort tritt nur A⊗Ŵ_a′ auf. Also

    27 = dim E′ ≤ dim E₀′ + 3 dim Ŵ_a′ − dim B_a′
                  ≤ 16 + 2(β_a−7) ≤ 24.

Widerspruch. Damit ist der **ganze ausgerichtete Binärzweig** in beiden beauftragten Nebentupeln ausgeschlossen, einschließlich der Zeilen mit kleinem κ₀. Kein exakter Rangwert für m=9 ist hier zusätzlich nötig; der Schnitt wird nur für die Ausgabebilanz verwendet.

## 6. Nichtnullkeile: Auswertungsträger

**Nachgerechnet.** Im verbleibenden nichtnulligen Fall gilt überall dim₂ N=1 und β=w. Also besteht H_v aus drei konstanten binären Abbildungen h_i, deren gemeinsamer Rang nach §4.1 neun ist, und einem beweglichen Generator φ₀+zφ₁. Die binären Koeffizientenabbildungen erhält man aus dem binären Rohkeilsystem: Nach Normierung des einen Koeffizientenvektors liegen die gewünschten Keile bei allen Generatoren im Bild des binären Systems mit Koeffizienten (1,z,1+z). Dessen Bild ist eine Skalarkörpererweiterung; die beiden Koeffizienten sind deshalb einzeln binär hebbar.

**Hergeleitet.** Ähnlich wie im Fünferklassen-Bericht kann man binäre Auswertungsträger aus den lokalen Masken allein gewinnen. Bei β=w ist jede reine Basisstelle durch eine linke Richtung L und die zwei Paket-/Zusatzrollenbits beschrieben. Alle Rollen, die die tatsächlichen Repräsentantenmasken erlauben, werden als Obermenge in das folgende lineare System aufgenommen. Für eine Rolle addiert man die tatsächlichen Basisrechten mit dieser Rolle zu u_(L,a); fehlt sie, ist u=0. Für eine beliebige binäre Abbildung h setze h(u)=L·s_(L,a); die t neuen rechten Quotientenvektoren erhalten freie A-Werte. Die Keile der Generatorwerte sind ε·s und ε·t_c. Über einer Basis des Lösungsraums dieses gemeinsamen linearen Systems suche ich diejenigen V∈A, für die das Ziel εV als Linearkombination der ausgewerteten Rollensummen und Quotientenvektoren darstellbar ist. Dieselbe binäre Kombination wirkt für **alle** h, also h_i(v)=0, (φ₀(v),φ₁(v)) ist (V,0), (0,V) bzw. (V,V) in den drei Farben. Die Zeugen sind in den Modellregistern enthalten. Die verwendeten Rollenmengen sind Obermengen, nicht die Auswahl eines einzelnen lokalen B_c als tatsächliche Basis.

## 7. Nichtnulliger Ein-Paket-Stift, u=0

**Hergeleitet.** Bei 100 der 140 nichtbinären Modelle findet `carrier.py` zwei unabhängige binäre Träger mit Paarbildern (U,0),(0,U), wobei U außerhalb ⟨P,Q⟩ liegt, s=P∧U, t=Q∧U. Beide Keilnormalen sind unabhängig. Der ganze Farbhüllenspann ΣD_c ist direkt und hat Rang 27: Eine Relation liefert nach Keilauswertung Σ ε_c(a_c s+b_c t)=0, mit b₂=0. Unabhängigkeit von s,t und der zwei binären Funktionen 1,z ergibt a₀=a₁=a₂ und b₀=b₁=0. Dann bliebe eine Relation zwischen B^E und der Paketsumme, unmöglich.

Schneide den Zweiraum S der beiden Träger aus. Auf X/S (Breite elf) haben die Konstanten Rang neun; die beiden beweglichen Abbildungen modulo U liefern ein Stiftpaar nach A/⟨U⟩. Dessen generischer Rang auf dem gemeinsamen Zweierkern ist zwei. Ein nichtnulliges homogenes quadratisches Determinantenpolynom hat an wenigstens einem der drei binären projektiven Punkte einen Nichtnullwert. Wähle diese Abbildung als ψ. Ist die zweite modulo ψ und den projizierten Konstanten abhängig, entsteht eine binäre Kombination der beiden ursprünglichen φ_i modulo Konstanten von der Form Uχ. Für jedes aktive Ω-Schlüsseltupel erzwingen die drei Rohkeile die zulässigen zwei χ-Werte x,y, und der korrigierte Ausgabewert in Farbe 0 ist

    q·x + b Q·ε₀ + a₁ P·ε₀   modulo U .

Der Bildrang in A/⟨U⟩ muss zwei sein, denn χ≠0, E₀ wird dort getötet. `pencilapply.py` prüft die drei Koeffizientenmuster ε; die Ränge sind (0,0,0) in 60 Modellen und (0,1,0) bzw. (1,0,0) in je 20. Alle fallen.

Im unabhängigen Fall normiere X/S≅A³⊕A/⟨U⟩ mittels der Konstanten und ψ. Die zweite Abbildung η hat 22 binäre Einträge, vier kann man durch Addition projizierter Konstanten und ψ normalisieren; 2^18−1 Formen verbleiben. Der Bildrang von ΣD_c muss wenigstens 21 sein (27−3·2). Alle seine Generatoren sind in der gemeinsamen reinen Punktform für h_i,ψ,η. Der Spann aller solcher Generatoren ist genau der großzügige Punktspann im Prüfer `pencil.cpp`. Für Ω ohne U auf seiner Geraden sind beide projizierten Farben gemeinsam ausgerichtet; für eine Gerade durch U erlaube ich zwei unabhängige Bits auf der Bildgeraden, auch am U-Punkt selbst. Der dritte Wert ist die Summe. Damit werden sämtliche möglichen Kreuzwerte der Ω erzeugt. Zusammen mit dem Punktspann müsste Rang 33 erreicht werden. Der neue C++-Lauf ergibt:

| Rang Punktspann | Rang zusammen mit allen Ω | Anzahl Formen |
|---:|---:|---:|
| 21 | 29 | 630 |
| 21 | 31 | 1092 |
| 21 | 32 | 3696 |
| 22 | 31 | 45 |

Keine Form mit Rang 33. Dies ist ein unabhängiger direkter Volltest über dieselbe Normalform wie im Zweipaket-Bericht; man muss die dortige Hilfsrechnung nicht als weiteren Eingang übernehmen.

## 8. Gemeinsames Fünferbild für die verbleibenden u=0-Modelle

**Hergeleitet.** Die anderen 40 u=0-Modelle besitzen nicht alle das benötigte Paar von Trägern, aber der gemeinsame Bildraum Z der beiden beweglichen Koeffizientenabbildungen auf dem Viererkern der Konstanten ist ein Teilraum von A² mit 3≤dim Z≤4. Er enthält sämtliche in §6 erzwungenen Trägerbilder. Der Stift auf Z muss generisch Rang drei besitzen; dies wird durch die Koeffizienten seiner 3×3-Determinanten geprüft.

Für jedes mögliche Z normiere das volle gemeinsame Bild der fünf Abbildungen als A³⊕Z. Die Koeffizientenabbildungen auf den drei konstanten A-Koordinaten sind drei lineare Abbildungen A→A²/Z. Jede kann modulo Addition der zwei konstanten Kopien von A normalisiert werden. Permutation der drei h_i erlaubt sortierte Tripel; das ändert weder die Keile noch die reinen Rechte. Nach Wahl dieser Koeffizienten ist das gemeinsame Bild vollständig bestimmt, mit Breite n′=9+dim Z (12 oder 13). Für jeden Punkt und jeden der acht Konstantenkoeffizienten und jedes Element von Z kann der binäre Rohkeil exakt ausgewertet werden (Tabellen in `jointbudget.cpp`). 
Der Bildrang von ΣD_c muss ≥27−3(13−n′) sein. Zunächst werden alle puren Punktwerte und die fünf Paket-/Zusatzgeneratoren in ihrer jeweils passenden Rohkeil-Nebenklasse aufgespannt. Das ist eine Obermenge des tatsächlichen D_c-Bildspanns. Anschließend kommen alle möglichen Ω-Kreuzwerte hinzu; der Bildrang muss 3n′ sein.

**Hergeleitet.** Die weitere gemeinsame Normrechnung hält die **wirklichen Schlüsselmasken eines lokalen Modells** fest. Auf dem Ausgaberaum definiere Ψ gleichzeitig aus den fünf binären Keilabbildungen. Die gesamten E₀-Ausgaben haben Ψ=0. Die Ausgabe eines Ω nach der Klassenkorrektur n₀ hat als Norm in den drei konstanten Komponenten und den beiden moving-Komponenten den Rohwert des Kreuzblocks plus a₁s+b t in der ersten moving-Komponente. Alle inaktiven Ω werden großzügig zugelassen; ihre rohen rechten Bilder tragen IN, ihre Endpunkte IP, ihre Endpunkte und Kreuzwerte IC. Para­meter j, D_in, κ₀ eines tatsächlichen Registers müssen in **derselben** gemeinsamen Bildform erfüllen

    j ≤ rank(IN)+(13−n′)
    D_in ≤ rank(IP)+3(13−n′)
    κ₀+D_in ≤ rank(IC)+3(13−n′).

Für die letzte Ungleichung: Die rohen Kreuzklassen der κ₀ inaktiven Ω sind modulo B^E unabhängig, insbesondere modulo ihrem eigenen reinen Endpunktspann von Rang D_in. Ihr gemeinsamer Rang vor dem Schnitt ist also κ₀+D_in. Außerdem müssen die Ψ-Werte aller Ausgabeklassen den vollen Ψ-Ausgabespann liefern. Der Prüfer berechnet dessen Rang aus einer Basis des gesamten gemeinsamen Rechtsbilds und hält die maskengefilterten aktiven Ψ-Werte **mit derselben Wahl** der drei Abbildungen fest. Die Bildung der Obermengen erlaubt mehr Rechte und Ω als tatsächlich vorhanden, kann daher nur ausschließen.

**Nachgerechnet.** 156 mögliche Z/Keil-Typen (8 mit Dimension drei, 148 mit Dimension vier). Für die 40 Modelle überlebt die gemeinsame Prüfung in 24, jedes nur mit j≤12. Die noch erreichbaren Budgettripel (j_max,D_in,max,κ₀+D_in,max) sind (12,24,34) und (12,24,36). Die konkreten normalisierten Abbildungstripel zu jedem Budget stehen als witness-Zeilen in final/jointbudget.txt. Sie sind Zeugen der großzügigen gemeinsamen Bildprüfung, keine Zeugen des vollständigen Rangs 64. Insbesondere haben diese Bildformen noch keine drei tatsächlich zugleich realisierten B_c und keinen gemeinsam gewählten Satz von 16 Ω.

## 9. Rest und nächster Hebel

**Nachgerechnet.** Zahlen der Modellfilter (die erste Spalte zählt grobe Quotiententypen, danach lokale Maskentupel, nicht Breitensignaturen):

| Schritt | u=0 | u=1 |
|---|---:|---:|
| Quotient + Schlüssel + Querbudget | 452 | 1468 |
| lokale Rollenmasken | 6618 | 494 |
| Normalen und erster Kernpreis | 554 | 494 |
| Kontraktion + starre Farbquotienten | 548 | 494 |
| gemeinsamer Fano-Relationstest mit Kerngerade | 220 | 34 |
| gesättigter Viererschnitt | 140 | 20 |
| Auswertungsträger/Stift | 40 | 20 |
| gemeinsame Fünferbild-Prüfung | 24 | 20 |

Die Fünferbild-Prüfung ist für u=1 nicht übertragen: dort darf der generische bewegliche Rang auf dem Viererkern zwei statt drei sein, die Zusatz-Ω hat drei unbekannte rohe Werte, und der Klasse b=1 entspricht die zusätzliche Ω statt einer Y. Es wäre nicht korrekt, diesen Fall mit dem u=0-Normierungsprogramm auszuschließen.

**Nachgerechnet.** Verbleibende u=0-Zeilen nach κ₀: 22 bei 6, 23 bei 7, 19 bei 8, 2 bei 9. Die zwei Neunerrand-Zeilen sind:

| u | κ₀ | j | r | D_in | Signaturen |
|---|---:|---:|---|---:|---:|
| 0 | 9 | 12 | (5,8,8) | 21 | 1 |
| 0 | 9 | 12 | (6,7,8) | 21 | 1 |
| 1 | 9 | 12 | (5,8,8) | 21 | 1 |
| 1 | 9 | 12 | (6,7,8) | 21 | 2 |
| 1 | 9 | 12 | (7,7,7) | 21 | 3 |
| 1 | 9 | 13 | (6,8,8) | 22 | 1 |
| 1 | 9 | 13 | (7,7,8) | 22 | 1 |

Bei u=0 ist die kleinste κ₀=6-Zeile j=7,r=(3,4,6),D_in=13. Die anderen 64 u=0-Zeilen und die vollständigen 149 bzw. 8 Signaturen stehen in final/final-0.jsonl und final/final-1.jsonl. Farbzuordnungen und Modellnummern werden pro Signatur angegeben; die Modellnummer ist der nullbasierte Zeilenindex von pencilout/contract-u.jsonl. Bei u=0 kommen nur Nummern mit einem passenden gemeinsamen Bildbudget vor. Die lokalen Rollenzeugen, Keilvektoren, Trägerberechnungen und zulässigen Schlüssel sind in den Modell- und Referenzdaten enthalten. Es besteht kein behaupteter gleichzeitiger Zeuge sämtlicher Brent-Gleichungen.

**Vermutet (konkrete nächste Aufgabe).** Bei u=1 haben alle 20 Modelle Schlüsselkapazität exakt acht, also κ₀=9. Die fünf Zeilen sollten gemeinsam bearbeitet werden: das Fünferbild mit gemeinsamer Konstante Rang neun, Z von Dimension 2,3 oder 4 (für Dimension zwei keine generische Rang-drei-Prüfung), und die Klasse b mit der tatsächlichen Zusatz-Ω als einem fest gewählten Schlüssel. Dann das Ausgabebudget der inaktiven 9 Ω auf j=12/13 mit dem gemeinsamen Normalenspann der 8 aktiven Schlüssel koppeln. Bei u=0 sind nicht weitere freistehende Keilfilter nötig, sondern die gleichzeitige Rekonstruktion der reinen Farbbasen in den 24 Bildtypen; insbesondere müssen die 21 Endpunktpfade des Neunerrands und die 16 gemeinsamen Ω zu denselben Rechtswerten gehören. Die Bildprüfung allein kann diese Kopplung nicht erzwingen.

## 10. Prüfpaket

**Nachgerechnet.** Python 3 (Standardbibliothek), Bash und C++17; alle Rechnungen verwenden exakte binäre Rang- und Nebenklassenoperationen. Kein Zufallsfilter, kein MILP-Negativ. Die Datei input.jsonl enthält das auf die Aufgabe beschränkte Register. run.sh erzeugt die Zwischenregister, beide vollständigen Endregister, den Stifttest und die gemeinsamen Bildzeugen. Die neun Referenzausgaben werden am Ende byteweise verglichen. Kein Zugriff auf das Repo während des Laufs. Alle Python-Nachbarimporte verwenden den Dateipfad, also auch mit gesetztem PYTHONSAFEPATH. Keine Repo-Änderung.

Voller Referenzlauf mit `PYTHONSAFEPATH=1 ./run.sh`: **171,548 Sekunden** (einschließlich C++-Kompilierung), Exitcode 0, „Alle neun Referenzausgaben stimmen.“ Der zusätzliche Direktprüfer `verify_witness.sh` verifiziert über vollständige lokale Tensor-Spanne 80 explizite Masken für u=0 und 40 für u=1, daneben 40 bzw. 20 label-direkte Farben; seine Referenzausgabe stimmt ebenfalls, Exitcode 0. Die Datei check.log protokolliert den vollen Lauf.
