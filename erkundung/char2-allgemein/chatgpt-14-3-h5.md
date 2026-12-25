Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H5: Ein-Paket-Defekt, Neunerpreis und gemeinsame Klassen

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

Lesestand: [11f6caaf8ce42d1a478f0ee0f4d7ddca76a0f6e0](https://github.com/Justus42/matmul-rank-n2m/commit/11f6caaf8ce42d1a478f0ee0f4d7ddca76a0f6e0), Merge #2083. Der Merge-Diff fügt die Auftragsdatei erstmals hinzu (Hunk -0,0 +1,44). Nur gelesen, keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **θ=1 erzwingt binäre ℰ vom Rang 12.** | hergeleitet | Beide H5-Tupel (0,1,1), (1,1,1), auch bisheriger k_H=11-Unterfall im zweiten Tupel |
| **Neuer Relationspreis: Mindestgewicht ≥9** des gruppennulligen Relationscodes der inaktiven Ω. | hergeleitet, endlicher Test | Nicht an H5 oder 14 gebunden; f₁≤1, unabhängige inaktive Klassen, Fano-Punkte |
| Binär: κ₀≤11, wenn keine volle reine Punktrelation möglich ist; bei höchstens einer möglichen vollen Richtung in den drei Farben κ₀≤12. | hergeleitet | β=24, m=14; **auch bei β_c>w_c**, nicht nur rechts direkten Farben |
| **(0,1,1), θ=1, billige Kollision: ausgeschlossen**, kollinear und Rang zwei. | hergeleitet, nachgerechnet | Binäre Kernebene, vollständige gemeinsame K-Masken und Klassenquotienten |
| (0,1,1), θ=1, volle Kollision: **acht notwendige Masken**, β=(10,6,8), w=(9,6,8) oder (10,6,8), t=(0,2,0), nach Normierung der Kollisions- und fehlenden Y-Farbe. | nachgerechnet | Vier Schlüsselmasken je Breitentripel; Vollhebung fehlt |
| (0,1,1), θ=2, binär: eine volle Vergleichs- oder reine Punktrelation ist nötig. | hergeleitet, nachgerechnet | 0 Modelle unter Abwesenheit beider Arten voller Relationen; allgemein 54.180 notwendige Masken |
| (0,1,1), θ=2, nichtbinär: h≤6; 6.540 notwendige gekoppelte Keilmasken. | hergeleitet, nachgerechnet | 4.496 bei P=Q, 2.044 bei P≠Q; h∈{5,6}, kein gemeinsamer Roh-Lift |
| **(1,1,1), θ=1, verschiedene Kollisionspunkte: ausgeschlossen**, auch voller Typ. | hergeleitet, nachgerechnet | Alle Farbreihenfolgen, binär erzwungen; 18 Ω, Zusatz-Ω als wirklicher Schlüssel |
| (1,1,1), θ=1, gleiche Kollisionspunkte: 1.468 notwendige Masken. | nachgerechnet | P liegt auf der linken Ebene der Zusatz-Ω und ist der Kollisionspunkt; fehlt Roh-Lift |
| (1,1,1), θ=2 bzw. 3: binär 41.635 bzw. 14.330 Masken; nichtbinär 508 bzw. 26.162 Masken mit skalarem Keilraum. | nachgerechnet | Gelockerte Bildmodelle, kein gemeinsamer Fünferbild-/Brent-Lift |
| **H5 insgesamt offen.** | hergeleitet unter Eingängen | Kein 69er gefunden; acht Masken im zuerst beauftragten θ=1-Zweig sind der kleinste Rest dieses Berichts. |

## 1. Eingänge und Klassen

**Übernommen.** Pfade ohne Präfix beginnen in `erkundung/char2-allgemein/`. IH₁₄ (R₂(j)≥5j für 3≤j≤13, R₂(1)=6, R₂(2)=11); Gerüst und K5 aus `opus-14-3-theta.md` §§1–3 und `opus-14-3-kappa.md` §1; Lemma S, insbesondere f₁≤1, f₂≤3, f₁₂≤22, f₁₃≤24; k_H≥12−u und generische H-Dimension vier. Normalenpreis und Sätze A/B aus `opus-14-3-normalen.md` §§1–2,5,8, mit `opus-gegenlesung-dot-143.md`. Satz C aus `chatgpt-14-3-ueberschuss.md`, mit Präzisierungen P1–P4 der Gegenlesung durch Opus. Aus `chatgpt-14-3-h4.md` §§4–7 die labelkorrigierte Kontraktion, das Geradenargument sowie die Koordinaten-DP und K-Labelbelegung. H4 wird hier nicht erneut gegenlesen. Aus `erkundung/moonshots/3213-fanokern/`: `chatgpt-13-3-pi-drei.md` §§2–5, `chatgpt-13-3-pi-drei-nebentupel.md` §§1–5, `chatgpt-13-3-pi-drei-eins-eins-eins.md` §§1–3, `chatgpt-13-3-pi-drei-null-eins-eins.md` §1. Keine Zahlenregister von Breite 13 übernommen. R₂(14) ist kein Eingang.

**Hergeleitet.** A=F₂³, X=F₂¹⁴, E=A⊗X; Π((p,q)⊗(x,y))=(p⊗x,q⊗y,(p+q)⊗(x+y)), der Produktspann ist Π⁻¹(V), enthält τ(E), dim V=27. B=⊕B_c, β=24, B^E=ΣB_c direkt in E (g=0, K1). Eine Paarbasis umfasst 48 Paarglieder, drei Y eines Dreierpakets am P, 17+u Ω und bei u=0 das zusätzliche Einzel-Y (zusammen 69). D=V/B hat Dimension drei. Die Paket-Y mit den Paargliedern bilden Y₀; sein Ausgabekern entspricht E₀=B^E⊕⟨P⊗(r₀+r₁+r₂)⟩, dim E₀=25. r_c sind die drei Paket-Rechten. Der dritte Defektgenerator Z* ist bei u=0 das Einzel-Y am Q mit Nullfarbe 2, bei u=1 eine tatsächliche Ω mit linken Punkten (Q₀,Q₁,Q₂)=(1,2,3). GL₃(F₂) und Farbenwechsel erlauben P=1,Q=(1,1,0) oder (2,2,0) für u=0; bei u=1 P=1 oder 4. Alle Farbreihenfolgen werden im ordentlichen Register durch die geordneten Tripel erfasst (u=0: Kollisionsfarbe 0, fehlende Farbe 2). Bei P=1 in u=1 ist P auf der Zusatzebene; P=4 außerhalb.

**Hergeleitet.** Ein echter Defekt hat Bits (a₀,a₁,b), a₂=a₀+a₁. Die lokalen Labelgeneratoren sind [P⊗r_c] und [Q_c⊗z_c]. Kennzeichne den zweiten durch e_c=0 (rein), 1 (gleich dem ersten Label), 2 (unabhängig). Das ist NICHT der Profilparameter e. Die lokalen Dimensionen sind δ_c=1+[e_c=2], also θ=Σδ_c−3. Die Abbildung der drei Defektbits in die drei lokalen Labelräume muss injektiv sein; ein Klassenvektor mit genau einer Nichtnullfarbe und dort einfachem Vertreter ist verboten, da er sonst ein reiner Pfad in V wäre. Für u=0 ist e₂=0 und e₀,e₁≠0; (1,1,0) ist nicht injektiv bzw. hat verbotene Einzelfarbe. Für θ=1 muss (e₀,e₁,e₂)=(1,2,0) bis auf Wechsel der sichtbaren Farben gelten; P≠Q, weil sonst die einzelne Mischlabelklasse in der Doppelfarbe einfach wäre. Für θ=2 gilt (2,2,0), auch P=Q. Bei u=1, θ=1, ist e eine Permutation von (0,1,2); die einzelne Mischklasse in der Doppelfarbe muss nicht einfach sein. **Achtung:** Im Gegensatz zu u=0 darf P=Q_c in der Kollisionsfarbe c auftreten. Dann ist es eine Gleichheit der Labels am selben Punkt, keine K-Kollision. Dieser Fall wird separat behalten. Auch in θ=2 ist P=Q_c zulässig. Die Auswahl der Zusatz-Ω hat Bits (0,0,1) und muss am wirklichen linken (Q₀,Q₁) in jeder notwendigen Maske enthalten sein.

**Hergeleitet.** Der reine Rechtsspann W=ΣW_c ist X. Denn B^E in V mit β=24 erzwingt dim W≥13 nach Lemma S. Für dim W=13 wäre f(W)=24 genau, damit D vollständig im Einerquotienten erhalten. Der Quotient hat Produktspann-Dimension 69−39−24=6 und ein nichtnulliges Paket (zwei unabhängige Pfade und ihr dritter Paketpfad). Das ist unmöglich: Bei Breite eins ist das linke Flachlegen der Multiplikation eine Isomorphie in Dimension sechs; jede optimale Zerlegung entspricht der Wahl einer Basis von sechs einfachen rechten Ausgabe/Eingabe-Tensoren, und die linken Werte sind genau die Dualbasis. Es gibt keinen solchen Pfadraum mit einem nichtnulligen Paket. **Nachgerechnet** (`kernel.py`, nach dem Ansatz aus pi-drei §5): 339 verschiedene optimale Pfadräume; 9.492 Prüfungen der nichtnulligen Pakettripel, keine enthalten. Damit Σw_c≥14.

**Hergeleitet.** Der Klassenraum hat bei u=1 Dimension 18 (E/E₀ und b), bei u=0 Dimension 17 (b schon durch Y beseitigt). Die korrigierten Ausgabevertreter modulo E₀ lauten wie im Ein-Paket-Bericht:

    n₀=q⊗x       + a₁ P⊗r₀ + b Q₁⊗z₀
    n₁=p⊗y       + a₀ P⊗r₁ + b Q₀⊗z₁
    n₂=q⊗(x+y)   + a₁ P⊗r₂ + b Q₁⊗z₂.

Das folgt durch Abziehen des b-Zusatzgenerators, der Paket-Y und der passenden Paarglieder; die Differenz der zwei möglichen Paketkorrekturen liegt in E₀. Bei u=0 ist Q₁=Q und c₂ fehlende Farbe: z₂ ist nicht notwendig in der rechten Hülle von D₂, so dass dort der feste b-Term aus der Tensorprojektion entfernt und b als separate Koordinate behalten werden muss. Bei u=1 wird b in sämtlichen Farben behalten. Mit w_c=dim W_c, t_c=dim(Ŵ_c/W_c), Ŵ_c rechter Spann von D_c, folgen

    3(w_c+t_c)−β_c ≥ 17                 (u=0, sichtbar; u=1 alle)
    3(w₂+t₂)−β₂ ≥16                     (u=0, fehlend).

Der strengere Rangtest auf tatsächlichen Schlüsseln benötigt im Quotienten nach W_c mindestens max(0,17+u+β_c−3w_c) Dimensionen (den nicht erfassten Teil deckt A⊗W_c modulo B_c; die eigene b-Koordinate ist bei fehlender Farbe bzw. u=1 mitgezählt). Die echten Defektbits an einer festen linken Matrix sind linear unabhängig, sonst erhöht ein Nullsummenaustausch κ₀. Daher ist Σ_{p,q} rank möglicher Bits eine obere Grenze für die Zahl der aktiven Ω.

## 2. θ=1: Binarität auch bei H5

**Hergeleitet.** Die gemeinsame Keilbilanz λ_c ℓ_c∧ℰ(ρ_c) hat Summe null. Bei θ=1 besitzt der Defektraum genau eine Kompatibilitätsgleichung zwischen den drei lokalen Hüllen. Bis auf Farben: zwei einfache Labelbits und die Parität der zwei Bits in der Doppelfarbe. Die Keile auf der reinen Hülle sind null; ein lokaler Labelwert in der Paritätsnull lässt sich alleinstehend in V heben und hat ebenfalls Keil null. Die drei gewichteten Keile werden somit von derselben Richtung σ∈Λ²A_F⊗H* erzeugt, wie pi-drei §3.2. Ein einfach realisierter aktiver Defekt hat genau zwei Paritätseinsen: Sind alle Paritäten null, kann nur der doppelte Farbwert ungleich null sein, und dessen einfacher Vertreter wäre ein unerlaubter reiner Pfad.

Angenommen σ≠0. Jeder aktive linke Punkt mit Parität eins annihiliert σ. Bei u=0 treten P und Q auf (verschieden); bei u=1 sendet die Kollisionsfarbe den Paket- und Zusatzwert auf dieselbe Parität, die andere einfache Farbe mit e_c=0 sendet den Zusatzwert auf null, die Doppelfarbe den Zusatzwert auf eins. Also treten neben P zwei verschiedene linke Punkte der Zusatz-Ω auf, darunter mindestens einer ungleich P. Das gilt auch bei P=Q_c in der Kollisionsfarbe. Der gemeinsame Annullator ist daher eine binäre Ebene L. Alle aktiven linken Werte liegen in L (bei Ω ist der dritte die Summe der beiden anderen). Insbesondere liegt σ in Λ²L⊗H*. Sei f die binäre Normalenform von L. Die Rechten der zwei Paritätseins-Komponenten haben fℰ-Wert null; durch Addition auch die dritte. Bei reinem Pfad am Punkt R in L ist fℰ ebenfalls null.

Die reinen äußeren Rechten (R∉L) spannen X: Einschränkung auf die Außenzeile tötet die Aktiven, und inaktive Ω nutzen jeweils die entsprechenden äußeren reinen rechten Werte, deren Summe ggf. den inneren Wert liefert. Sonst wäre ein rechter Annullator auf dieser Außenzeile mit Brent unverträglich. Somit U=ℰ(X) als binärer Raum ist in A⊗M_f enthalten, M_f=fℰ(X). Inaktive Ω und Paarprodukte haben kontrahierte Kreuzwerte in U, aktive verschwinden ganz. Der gesamte Ausgabekern verlangt A⊗M_f⊂U, daher 3h≤14, h=dim₂ M_f. Andererseits k_H≥11 und U⊂A⊗M_f geben h≥4. Also h=4 und eine binäre Basis von M_f ist eine F-Basis des generischen M: Wäre ihr F-Rang kleiner vier, hätte ℰ generischen Rang höchstens neun. Alle Keilkoeffizienten liegen damit in einem binären Koordinatensystem; die drei Gewichte λ_c (λ=(s(s+t),t(s+t),st)) sind binär unabhängig. Die gewichtete Summe null erzwingt alle Einzelkeile null. Widerspruch.

Bei σ=0 sind die einzeln farbweisen Keilgleichungen binär; der generische Lösungsraum H ist Erweiterung des gemeinsamen binären Kerns. Falls u=1, muss noch Rang elf ausgeschlossen werden:

**Hergeleitet (Übertrag N3 §4.1).** Ein ausgerichtetes Bild I von Kodimension eins in A⊗M ist unmöglich. Sei L₀:M→A* sein Annullator. Keil A⊗I→Λ²A⊗M ist surjektiv: andernfalls hätten sämtliche Kontraktionen einer nichtnulligen alternierenden Dualform ihre Werte im eindimensionalen I^⊥; ein nichtnulliger Skalarschnitt wäre alternierend von Rang höchstens eins, unmöglich. Bei Ω p,q mit gemeinsamen α erzwingt L₀(α) die Normale ⟨p∧q⟩. Unter id⊗L₀ sind deshalb alle Normalen symmetrische Tensoren, obwohl die volle Ausgabe A*⊗im(L₀) verlangt, die nichtsymmetrische Tensoren enthält. Damit bleibt k_H=12, K=ker ℰ hat binäre Dimension zwei. Derselbe Schluss gilt in jedem Keilnull-Unterzweig bei θ=2,3.

## 3. Neunerpreis: Gruppenrelation statt pauschal direkter Rechten

**Hergeleitet. Satz D.** Schreibe für die κ₀ inaktiven Ω die rechten Paare (x_j,y_j). Betrachte den binären Relationscode C aus denjenigen Teilmengen, deren rechte Summen **in jeder Farb-Punkt-Gruppe** null sind. Seine Mindestdistanz, sofern C≠0, beträgt mindestens neun. Es wird hier keine Binarität von ℰ verlangt. Eingänge sind f₁≤1 und die Unabhängigkeit der Ausgabeklassen der inaktiven Ω modulo B^E (K4, h4 §6).

1. Jedes nichtnullige getroffene Fano-Linienaggregat R_N:N→X muss Rang zwei haben. Rang null oder eins würde seine Kreuzklasse null machen, denn die drei Endpunkttensoren liegen in B^E. Bei Rang eins sind zwei Rechte gleich, und die dritte null; die alternierende Kreuzklasse verschwindet. Ein nichtleeres Nullsummen-Aggregat widerspricht K4. Somit ist R_N an allen drei Punkten nichtnull.
2. Wegen der Punkt-Farb-Summen kann kein Punkt auf genau einer getroffenen Geraden liegen. Fehlen zwei Geraden, fehlt auch die dritte durch ihren Schnittpunkt. Sind überhaupt Geraden getroffen, bleiben alle vier anderen. Ihre vier Karten kleben wegen der paarweisen Punktgleichheiten zu einer linearen R:A→X: Normiere den fehlenden Büschelpunkt v=4 und die anderen vier Geraden als Graphen über ⟨1,2⟩; die Konsistenz über 3 liefert R(1)+R(1+v)=R(2)+R(2+v). Alle sechs bekannten Punktquadrate summieren mit v⊗R(v) zu null, damit liegt auch das siebte in B^E. Der Quotient der Kreuzabbildung p⊗R(q) modulo B^E ist alternierend, und die vier Normalen summieren zu null: wieder K4. Also mindestens sechs getroffene Geraden.
3. Bei Gewicht n≤8 gibt es nur die Multimengen von sechs bzw. sieben Geraden in der Tabelle unten, bis auf GL₃(F₂). Jedes ausgewählte Vorkommen hat eine der sechs Farbzuweisungen an den drei Punkten. Keine Punkt-Farb-Gruppe darf eine Einzelstelle haben (alle inaktiven Rechten sind nichtnull, sonst zwei reine Pfade über derselben rechten Geraden). Damit ist die folgende endliche Rechnung vollständig. Für jedes Vorkommen i setze zwei formale skalare Rechte xᵢ,yᵢ; der dritte Wert ist xᵢ+yᵢ. Quotientiere den freien 2n-dimensionalen Koeffizientenraum nach allen Gruppensummen. In A⊗diesem Quotienten erzeuge die 3n Endpunkttensoren und reduziere sämtliche n Kreuztensoren modulo ihren Spann. Falls der resultierende Rang kleiner n ist, existiert eine nichtleere binäre Linearkombination der Kreuztensoren im Endpunktspann. Jede tatsächliche rechte Belegung ist ein linearer Lift aus diesem formalen Quotienten nach X und erhält die Identität; also K4-Widerspruch. Das sind lineare Identitäten, keine Suche über ein zu kleines X.

**Nachgerechnet (`relation.py`).** Alle 168 GL₃(F₂)-Abbildungen, sämtliche Linienmultimengen bis n=8; kanonische Vertreter lexikografisch. Gleiche Linienvorkommen werden nach Farborientierung sortiert. Die Rekursion schneidet nur ab, wenn mehr einzelne Farben an einem Punkt verbleiben als noch Vorkommen dieses Punktes verfügbar sind. Die sieben Fano-Linien werden lexikografisch ab 0 nummeriert:

| n | Linienmultimenge | Orientierungen ohne Einzelgruppe | größter Kreuzrang |
|---:|---|---:|---:|
| 6 | 012345 | 0 | – |
| 7 | 0012345 | 6 | 6 |
| 7 | 0123456 | 0 | – |
| 8 | 00012345 | 12 | 7 |
| 8 | 00112345 | 12 | 7 |
| 8 | 00113456 | 474 | 7 |
| 8 | 00123456 | 0 | – |

Also Mindestgewicht ≥9. **Gegenprobe:** Ohne die Punkt-Farb-Gruppengleichungen hat bereits 0012345 Rang sieben, der absichtlich falsche Ausschluss wird erkannt. Die volle Referenz enthält die Histogramme aller Ränge; der Prüfer berechnet sie neu.

### 3.1 Auch nicht rechte Direktheit ist zugelassen

**Hergeleitet.** Bei binärer ℰ vom Rang12 liegt jede Relation der reinen Punktstücke Σ_R R⊗w_R=0 nach ℰ über einem einzigen gemeinsamen α∈M (die einzige Relation der sieben Fano-Quadrate). Ist α=0, liegen alle w_R in K. Wegen f₁≤1 kann jeder nichtnullige k∈K höchstens an einem Punkt einer Farbe vorkommen. Eine solche Relation hat höchstens drei Nichtnullterme mit verschiedenen k; ein oder zwei sind unabhängig, bei dreien wäre k₃=k₁+k₂, und die Tensorrelation erzwingt drei gleiche Punkte. Also α=0 nur bei der Nullrelation. Die Abbildung des Relationsraums nach M ist injektiv.

Hat ihr Bild Dimension d, enthält U_c=id⊗ℰ(D_c) den ganzen symmetrischen Raum S⊗N mit dim N=d. Durch Normalenmoment im Quotienten erhält man u_c≥6d+ceil(3(4−d)/2). Insbesondere d≥1 kostet elf, d≥2 kostet fünfzehn. Hier ist dim D_c<15 (aus den Klassenbudgets; β_c≤12, δ_c≤2). Daher ist die Zahl der möglichen unabhängigen reinen Punktrelationen einer Farbe höchstens eins, und null, wenn u_c≤10.

Setze H gleich der Anzahl Farben, in denen eine volle α-Richtung nicht schon vom Dimensionsbudget ausgeschlossen ist. Es folgt

    Σ_{c,R} dim W_{c,R} ≤ β+H =24+H.

Die Rechtenpaare der inaktiven Ω liegen in {(x,y):x∈W₀,y∈W₁,x+y∈W₂}, Dimension Σw_c−14. Eine Relation der Paare liefert Gruppensummen im Kern von ⊕_R W_{c,R}→W_c für jede Farbe c. Also hat der gruppennullige Relationscode aus Satz D Dimension mindestens κ₀−(10+H), ohne Annahme β=w. Bei β=w bleibt sogar H=0 für diesen Code, weil die reinen **Rechten** dann punktweise direkt sind. Der Griesmer-Preis (punktiere auf dem Träger eines Minimalworts und benutze in jeder Nebenklasse den kürzeren Lift) gibt:

| H | κ₀ höchstens (K5: κ₀≤14) | aktive Ω bei u=0 mindestens | bei u=1 mindestens |
|---:|---:|---:|---:|
| 0 |11|6|7|
| 1 |12|5|6|
| 2 |14|3|4|

**Nachgerechnet** (`kernel.py`): alle 358 möglichen Zuordnungen von verschiedenen K-Rechten zu verschiedenen Punkten (einschließlich null) bestätigen den Nullrelationsschluss; Griesmerwerte separat. Die zweite Gegenprobe lässt gleiche Rechte an drei Punkten einer Fano-Geraden zu und erhält eine echte Nullrelation. Bei nichtbinärer ℰ wird nur die direkte Variante (β=w) benutzt, sonst K5. Eine Abwesenheit bloß voller *Labelvergleiche* genügt nicht für H=0, wenn volle reine Punktrelationen möglich bleiben.

## 4. Gemeinsamer endlicher Klassen- und K-Test

**Hergeleitet.** Die vollständige Aufzählung notwendiger Masken erfolgt ohne existenzbehauptenden Suchsolver.

- `masks.py`: β_0+β_1+β_2=24, 1≤w_c≤β_c, Σw_c≥14, Klassenbudget aus §1. Die untere β-Grenze 5 ist großzügig (17≤3(β_c+2)−β_c bzw. 16 in der fehlenden Farbe). Normalformen der Paket-/Zusatzrechten modulo W_c sind 0/0, 1/0, 0/1, 1/1 und 1/2; bei einem unären Label nur 0 oder 1. Bei e_c=1 und P≠Q_c erzwingt Gleichheit zweier einfacher Tensoren modulo W_c beide Quotienten null, bei P=Q_c nicht.
- Bei Δ=β_c−w_c≤1 wähle w_c unabhängige reine Rechtsbasiswerte an Punkten L_j. Die Δ übrigen reinen Basiswerte haben einen Punkt und frei wählbare Koeffizienten in dieser Basis. Hinzu kommen δ_c Labelgeneratoren mit ihren nativen Punkten. Für eine gemeinsame Wahl a aus Zusatz- und Labelbits ist der Koeffizient an Rechtsbasisstelle j die linke Summe F_j(a) der gewählten Generatorpunkte. Ein einfacher Vertreter bei R existiert genau dann, wenn F_j(a)∈⟨R,L_j⟩ für alle j und der rechte Quotient bei R einfach ist. Unabhängigkeit verlangt, dass kein nichtnulliges a mit Nullquotient zugleich F_j(a)∈⟨L_j⟩ für alle j hat. Die DP hält die Schnittmasken beider Bedingungen; jede Wahl wird verarbeitet, gleiche Schnittzustände werden dedupliziert. Δ≥2: großzügige volle Lokalmaske; nur Quotient und übrige Bedingungen bleiben. Bei e_c=1 verlangt die DP-Variante ausdrücklich auch den zweiten nativen Ort. Damit keine Beschränkung auf günstige Zeugen.
- Jede erlaubte Kombination wird mit derselben Schlüsselmenge über alle drei Farben und den drei korrigierten Kreuzquotienten aus §1 getestet. Die Rangzahl wird nur als notwendige Bedingung, nicht als hinreichende Realisierung, benutzt. Bei u=1 bleibt der echte Zusatz-Ω-Schlüssel obligatorisch. Der binäre Codepreis aus §3 wird später eingesetzt; der direkte Preis ist bereits im Grundfilter enthalten.

**Hergeleitet.** Im binären Fall ist ein Vergleich zwischen einem einfachen Label am fremden Punkt und der Summe seiner nativen Labelgeneratoren entweder billig (alle gruppierten ℰ-Werte null) oder voll (alle gleich einer Nichtnullrichtung α). In Farben u_c≤10 müssen sämtliche Vergleiche billig sein. Das folgt wie §3.1 aus der einzigen Fano-Quadratrelation. Die billige Relation erzwingt K-Repräsentierbarkeit der betroffenen nativen Klassen: bei verschiedenen nativen Punkten erzwingt ein fremdes Einzellabel dessen K-Vertreter; ein fremdes Mischlabel an einem dritten Punkt beide. Am ersten nativen Punkt kann man das native Einzellabel addieren und erhält den fremden Einzellabelfall, entsprechend am zweiten. Bei gleichen nativen Punkten kann jede der drei Klassen dort einzeln vertreten werden. Das ist die Maskenvollständigkeit für die kleine K-Aufzählung.

`cheap.cpp` und `cheap-uone.cpp` wählen für jedes k∈K∖0 entweder keinen reinen Punktträger oder genau einen der 21 Farb-Punkt-Träger, einschließlich Schließung bei gleichem Ort. Es gibt 9.325 solche Belegungen. B_c^K ist der von diesen reinen K-Pfaden erzeugte Raum. Die Programme wählen alle K-repräsentierbaren lokalen Labelteilräume und ihre Vertreter modulo B_c^K; bei verschiedenen nativen Punkten wie eben beschrieben, bei gleichen Punkten zusätzlich den eindimensionalen Mischlabelraum. Alle als günstig erzwungenen K-Pfade werden in derselben Belegung gehalten. Farben mit möglicherweise vollen Vergleichen sind *relaxiert*: dort ist die Punktmaske ganz, die K-Eignung zunächst leer, nicht die tatsächliche K-Hülle als null behauptet.

Aus den K-Repräsentanten aller realisierten Defektklassen (die echten drei Bits, nicht drei frei wählbare Farblabel) und den drei reinen K-Spannen entsteht ein Teilraum V_K^0⊂V∩(A⊗K)³. Forderung dim V_K^0≤3 und Schnittdimension≤1 über jeder K-Geraden. Ferner sei κ_c^0 der Rang der in Farbe c so erzeugten K-Tensoren. Nach Satz A und Normalenrang gilt Σκ_c^0≤3+θ. Bei Gleichheit sind die erzeugten K-Räume die tatsächlichen ganzen Farbkerne, und die Farbhüllen in der ℰ-Projektion direkt. Die reinen Kernräume sind dann exakt B_c^K: Die erfassten nichtnulligen Labelklassen sind injektiv modulo diesen reinen Spannen, und die erzeugten Räume erschöpfen die Farbkerne. Daher ist auch V_K^0 der ganze gemeinsame K-Schnitt. Enthält er keinen Ω-förmigen Vektor über K² mit nichtnulligen Rechten, ist α am festen linken (p,q) injektiv. Opus' Variante von Satz B gibt dann |Ω|≤16 im Widerspruch zu 17 oder 18. Die Programme verwerfen genau diesen zusätzlichen Sättigungsfall. Ansonsten bleibt er permissiv.

**Hergeleitet.** Bei θ=1 und verschiedenen Kollisionspunkten P,Q gibt es die aus theta §3 bekannte billige Kollinearität oder Rang zwei, oder volle Kollision. Rang zwei liefert vier Kerndimensionen allein in der Kollisionsfarbe. Satz A erzwingt Σκ=4 (die anderen beiden Kerne null); α ist injektiv und Satz B schließt |Ω|>16 aus. Im kollinearen Fall müssen die native Klasse an P und Q über demselben k≠0 und der reine Pfad (P+Q)⊗k vorhanden sein. Das wird ausdrücklich gewählt. Außerdem verliert die Kollisionsfarbe mindestens zwei Dimensionen: Weil β_c≤11 (die andere einfache Farbe hat β≥7, die doppelte β≥6), ist u_c≤β_c+1−2≤10. Sie ist also **ganz billig**, auch wenn β_c+δ_c>10 war. Das ist die neue Freigabe des H=0/1-Preises.

Bei voller Kollision hat u_c≥11, also β_c≥10; κ_c≤1. Kein dritter Punkt kann dieselbe Klasse tragen. Zwei volle Vergleiche müssen denselben nichtnulligen α besitzen (sonst Preis15); addiert man die Vergleiche P–Q und P–R, entsteht eine billige Kollision Q–R, die mindestens zwei Kerndimensionen braucht. Ein billiger Vergleich P–R wäre selbst schon zu teuer am Kern. Daher nur die beiden nativen Punkte. Die übrigen Farben werden wie oben günstig bzw. relaxiert behandelt. Für die Gleichheit P=Q_c im u=1-Fall wird **weder** eine K-Dimension **noch** voller α-Verbrauch angenommen.

**Nachgerechnet.** `intersect.py` und `uone-bin.py` legen die K-Masken und Klassenmasken auf dieselben Schlüssel, testen danach beide Preise (Kapazität und alle drei Kreuzquotienten). Die β,w,Quotienttypen und Masken werden in den Referenzregistern gespeichert. Eine absichtlich nicht verwendete Zusatzannahme wäre, dass jedes erlaubte Label tatsächlich in der Basis vorkommt; gezählt wird stets nur eine Obergrenze.

### 4.1 Kleinster Rest u=0, θ=1

**Nachgerechnet.** Billig (col=1) keine Zeile. Voll (col=0) acht Zeilen. Alle haben P=1,Q=2,e=(1,2,0), β=(10,6,8), t=(0,2,0), Quotienttypen ((0),(1,2),(0)). w ist entweder (9,6,8) oder (10,6,8). Für jeden w gibt es vier Schlüsselmasken, unter GL(A) mit festem P,Q äquivalent. Ein Vertreter (linkes Tripel; a=a₀+2a₁+4b) lautet:

    (1,2,3);4     (1,6,7);1     (2,1,3);3     (2,3,1);1
    (2,5,7);1     (3,2,1);5     (5,2,7);5     (6,1,7);2

Kapazität acht, damit κ₀≥9. Der volle Kollisionsträger in Farbe 0 hat dim D₀=u₀=11, D₀∩(A⊗K)=0, fünf reine Punktstücke auf den anderen fünf Punkten über derselben α-Richtung. Farbe 1 ist rechts und label-direkt (w₁=6, t₁=2); Farbe 2 hat w₂=8, t₂=0 und fehlenden b-Korrektor. **Hängestelle:** Wähle die wirklichen fünf reinen Trägerrechte der vollen α-Richtung zusammen mit den sechs rechten Basiswerten der Doppelfarbe sowie den tatsächlichen 9–12 inaktiven Ω. Die Masken allein beweisen weder die gemeinsame Rechtsrealisierung noch Brent. Das ist ein kleinerer konkreter Lift als die ursprüngliche vollständige Farbmodellzählung.

## 5. u=0, θ=2: nichtnulliger Keil

**Hergeleitet.** Keilnull ist der binäre Zweig aus §4; die ergänzende Rechnung mit H=0 (alle Labelvergleiche billig UND keine volle reine Punktrelation) lässt keine einzige Maske. Im allgemeinen binären Zweig bleiben 39.840 Masken bei P=Q, 14.340 bei P≠Q. Die große Zahl entsteht vor der Wahl wirklicher Punkt-Rechtsräume; sie ist nicht die Zahl nichtäquivalenter vollständiger Konfigurationen.

Für Keil≠0 gibt es Paketnormale s und Zusatz-Y-Normale t. Die gewichteten Keile zu einem Schlüssel sind a_c s+b t in c=0,1, a₂s in c=2. Kein gemeinsamer binärer Normalenpunkt ist möglich: Wenn s und t in der selben binären Normalengeraden liegen, verschwinden alle aktiven Rohrechten nach fℰ wie §2 (auch bei Keilnull-Teilkomponenten, die bereits ausgerichtet sind). Dann 3h≤14 und die drei λ erzwingen Keilnull. Dieser Schluss ist der gemeinsame-Normalenpunkt-Schluss von N3 §4.

**Hergeleitet.** Fixiere eine Ebene L durch P,Q (bei gleichen Punkten eine solche Ebene; GL-Stabilisator erlaubt Normierung f=4). Äußere reine Rechte spannen X auch bei äußeren Aktiven: f kontrahiert sämtliche Paket-/Zusatzgeneratoren zu null, und die äußeren rechten Werte jeder Ω liegen in f(B_c); geben diese nicht ganz X, verletzt ein linker Außenzeilenschnitt samt rechtem Annullator Brent. U=ℰ(X)⊂A⊗M_f. Schreibe i_f s=P⊗γ, i_f t=Q⊗η. Mindestens eine der beiden Kontraktionen ist nichtnull (sonst gemeinsamer Normalenpunkt). Nach gemeinsamer Skalierung seien die drei Koeffizienten für das Paket g_c=(g,zg,(1+z)g), für das Zusatz-Y h_c=(h,zh,(1+z)h), wobei die dritte tatsächliche Keilkomponente des Y null ist. Ein Punktträger des Schlüssels erfüllt

    ℓ_c⊗v_c = f(ℓ_c)ℰ(ρ_c) + G_c,
    G_c = a_c P⊗g_c + [c≠2] b Q⊗h_c,
    v_c=fℰ(ρ_c), v₂=v₀+v₁.

Bei allen Punkten innen in L führen die drei Gleichungen, mit S₀=a₀P⊗g+bQ⊗h und S₁=a₁P⊗g+bQ⊗h, auf p⊗v₀=S₀, q⊗v₁=zS₁, (p+q)⊗(v₀+v₁)=(1+z)(S₀+S₁). Daher v₁=zv₀, q⊗v₀=S₁. Subtrahiere die **echte** Labelabbildung S₁ im Kreuzblock. Das ist auch auf dem Zusatz-Y exakt sein Kreuzwert (Q,Q links und v₀=h). Für äußere Ω ist genau eine Farbe innen; dann bestimmbar:

    Z=q⊗v₀           falls c=0 innen;
    Z=G₀+G₁+G₂+p⊗v₁ falls c=1 innen;
    Z=G₁+q⊗v₂        falls c=2 innen.

Nach Labelkorrektur Z*=Z+S₁, modulo U. Inaktive Ω und Paarprodukte liefern nur U. Jede Ausgabedarstellung hat Labelsumme null. Notwendig ist daher rank₂ der zulässigen Z*≥3h−14. Anders als bei H4 sind b-Terme in der fehlenden Farbe **nicht** Keilgeneratoren, aber die Labelkorrektur enthält den b-Term aus dem Einzel-Y.

**Hergeleitet / nachgerechnet.** `pencil.py`: vollständige relaxierte Normalisierung der beiden γ,η. Der binäre Spann ihrer beiden Dreiergruppen (g,zg,(1+z)g), (h,zh,(1+z)h) hat Dimension d', generischer Rang r'. Möglich: nur eine Nichtnullgruppe oder gleiche (2,1); unabhängige (4,2); proportional ohne Schnitt (4,1); die sechs übrigen relativen Verhältnisse der drei Nichtnullwerte von ⟨1,z⟩ (3,1). Denn zwei verschiedene proportionale Zweiebenen schneiden genau dann nichttrivial, wenn ihr Faktor ein Quotient zweier Nichtnullwerte ist. Für die unkontrahierte Normale sind die zwei verbleibenden Koeffizienten modulo des binären γ,η-Spanns entweder im Spann, eine neue Richtung, oder zwei neue unabhängige Richtungen. Die Normalformen werden vollständig durch die beiden Erweiterungsbits erfasst; F-Abhängigkeiten werden insoweit nicht zusätzlich gefordert (Relaxation). Mindest-h=4+d'−r', weil die F-Hülle von M_f Rang vier hat. Der Filter keilannihilierte tatsächliche Punkte, korrigierter Kreuzrang, gemeinsame Schlüsselkapazität und Klassenquotient ist danach exakt in diesen Maskendaten. Bei inneren Schlüsseln kontrolliert das Programm Z*=0.

Nachrechnung:

| P,Q | überlebende Modellmasken | h=5 | h=5 oder 6 | h=6 |
|---|---:|---:|---:|---:|
| gleich |4496|2512|1200|784|
| verschieden |2044|1108|288|648|

Damit h≤6. **Hängestelle:** Der gemeinsame binäre Bildraum U (nicht nur rank möglicher Z*) muss tatsächlich gewählt werden, so dass die Normalen und die korrigierten Ausgaben mit derselben Rohwahl erzeugt werden. Der Fünferbildtest von 13.3 ist dafür neu zu skalieren; der zusätzliche Kern bei m=14 verändert seine Schnittbilanz. Kein Ausschluss dieses gesamten Unterzweigs.

## 6. u=1: Zusatz-Ω statt Zusatz-Y

**Hergeleitet / nachgerechnet.** Bei θ=1 greift §2 auch für k_H=11 (unmöglich), die Kollisionsarten von §4 einzeln. Für P≠Q_c im Kollisionskanal lässt der gemeinsame K- und Klassentest keine Zeile, einschließlich voller Kollision. Für P=Q_c tritt keine Punktverschiebung im Kollisionskanal ein; 734 Masken je der beiden durch Austausch der übrigen Farben äquivalenten e-Muster (1,0,2),(1,2,0) mit P=1. Das Register `uone-theta1.jsonl` ist dafür die kleinste Restliste, nicht `uone-bin.jsonl` (letzteres enthält noch die Vorstufe θ=1). Rang-11-Auswertung ist für diese Masken nicht zusätzlich erlaubt: §2 erzwingt Rang12. Es fehlen eine Aussage zum gleichpunktigen gemischten Label in der Doppelfarbe oder ein gemeinsamer Bildlift, der die wirkliche Zusatz-Ω hält.

**Hergeleitet.** Bei θ=2 und 3 wurde der skalare binäre Keilraum für die Zusatz-Ω neu aufgestellt. Er besteht aus (s,t₀,t₁)∈(A*)³ mit t₂=t₀+t₁, P·s=0, Q_c·t_c=0 sowie t_c=s bei e_c=1 und t_c=0 bei e_c=0. Jede tatsächliche vektorwertige Keilwahl hat einen binären Koeffizientenraum N in diesem Lösungsraum: Wähle eine binäre Basis des Spanns aller Keilkoeffizienten im generischen H*, schreibe die Koeffizienten nach dieser Basis; die skalaren Koordinatentripel spannen N. Enumeriere **alle** binären Teilräume N, auch nicht von einer Teilmenge einer festen Basis erzeugte. Wenn alle auftretenden Normalen dieselbe binäre Richtung haben, greift der gemeinsame-Normalenpunkt-Schluss (§2, N3 §4). Sonst muss jeder wirkliche Schlüssel in sämtlichen skalaren Gleichungen aus N verschwinden. Der Zusatz-Ω-Schlüssel bleibt obligatorisch. `uone.py` schneidet mit den drei Klassenausgaben und verwendet den Codepreis bei β=w auch ohne Ausrichtungsannahme. Im nichtbinären Fall wird k_H=12 nicht vorausgesetzt; k_H=11 oder 12 muss durch den späteren Bildlift geprüft werden. Der binäre Vorfilter verwendet den allgemeinen Punktrelationspreis, ohne eine noch nicht bekannte günstige K-Struktur zu unterstellen.

**Nachgerechnet.**

| θ | P auf Zusatzebene | P außerhalb | Register |
|---|---:|---:|---|
|2, binär |25.546|16.089|`uone-bin.jsonl`|
|3, binär |8.072|6.258|dito|
|2, nichtbinär |256|252|`uone-nonbin.jsonl`|
|3, nichtbinär |13.112|13.050|dito|

Die e-genauen Zahlen stehen in `ref/uone.out`. Im nichtbinären Zweig θ=2 fallen z.B. die e-Muster mit einer Punktkollision an einem anderen Zusatzpunkt bei P=1; beim gleichpunktigen e=(1,2,2) bleiben 200 Masken. Keine Summation von getrennt gewählten Normalen über Farben. **Hängestelle:** N liefert noch keinen gemeinsamen H-Bildraum, insbesondere nicht für k_H=11. Der volle Bildlift muss die binäre Konstanten-/Stiftzerlegung, den gemeinsamen Ausgabekern und die tatsächliche b-Referenz zugleich erfüllen. Ein unverändert kopierter Fünferbildtest aus Breite 13 wäre nicht vollständig. Hier endet der Auftrag entsprechend den drei Ansätzen (Klassen, K-/Relationspreis, Keilraum).

## 7. Prüfer und Abgrenzung

**Nachgerechnet.** Alle Registerzeilen sind notwendige, teilweise gelockerte Maskenzustände; weder voneinander nichtisomorphe Brent-Faktorlisten noch vollständige Verfahren. Das ZIP enthält Quelltexte, die vollständigen Endregister, Referenzausgaben und SHA-256 der beim Lauf neu erzeugten Zwischen- und Endregister. Es enthält keine Kopie eines fremden Repo-Berichts oder von CLAUDE.md. Die Git-Blob-SHA der gelesenen Dateien stehen in `ref/repo-blobs.txt`. Keine Lean-Ausführung. Keine Fremdmodelle, keine Subagenten. Die aus Vorberichten übernommenen mathematischen Eingänge sind oben gekennzeichnet; die neuen Rechnungen wurden lokal ausgeführt.

`sh run.sh` (auch mit PYTHONSAFEPATH=1 aus fremdem Arbeitsverzeichnis) benötigt Python 3, C++17-Compiler und sha256sum. Es vergleicht die Referenzen am Ende und endet nur bei allen Vergleichen und erkannten Gegenproben mit 0. Die Fano-Relationsrechnung enthält einen absichtlich verfälschten Lauf, in dem ohne Gruppengleichung derselbe Ausschluss verlangt wird; der Lauf muss fehlschlagen. Weitere Gegenproben: gleicher rechter K-Wert an mehreren Punkten, und 15 statt 14 als Bildraumgrenze (dann sind fünf binäre Koeffizientenrichtungen möglich). Die Prüfungen des neuen Neunerpreises sind unabhängig vom alten Gewichts-Sieb ausgeführt.

**Vermutet (nächster engster Angriff, kein Eingang):** Die acht vollen H5-Masken bei u=0, θ=1 sind der beste nächste Prüfstein. Dort ist ein einziger voller α-Träger mit fünf festen reinen Punktorten und eine völlig label-direkte Farbe (6,6) vorgegeben. Der nächste exakte Test sollte zuerst diese acht Masken in einem gemeinsamen rechten Bildraum über K und A⊗⟨α⟩ halten, danach die 17 Klassenvektoren gleichzeitig rekonstruieren. Das ist enger als ein allgemeiner H4-Fünferbildtest.

**Nachgerechnet (voller Lauf).** Aus /tmp mit taskset -c 0,1 und PYTHONSAFEPATH=1, tatsächliche Laufzeit 69,334 Sekunden, Rückgabecode 0. Sämtliche Referenzvergleiche einschließlich Endregister und Negativkontrollen gleich bzw. wie erwartet erkannt.
