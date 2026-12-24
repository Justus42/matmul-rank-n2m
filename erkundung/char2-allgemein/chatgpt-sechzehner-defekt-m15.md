Außerhalb der Stufen, ungeprüft, kein Status.

# Sechzehner-Satz: vier straffe Defektprofile bei Breite 15

**Auftrag:** `erkundung/moonshots/auftrag-chatgpt-sechzehner-defekt-m15.md`. **Lesestand:** `main` bei `6f64be80f7ea40a1858ab238fa5d999e8519c888` (Merge #2039; erster Commit der Hauptlinie mit dieser Auftragsdatei). **Datum:** 24.12.2026.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| A: r=(11,10,8), w=(9,10,8), b=1 oder 2 ausgeschlossen | hergeleitet + nachgerechnet, §§2–5 | straff, F₂, m=15, e_tot=1, IH₁₅ |
| B: r=(11,10,8), w=(9,9,8), b=1 oder 2 ausgeschlossen | hergeleitet + nachgerechnet, §§2–4 | ebenso |
| C: r=(11,9,9), w=(9,9,9), b=1 oder 2 ausgeschlossen | hergeleitet + nachgerechnet, §§2–6 | ebenso |
| D: r=(11,9,8), w=(9,9,8), b=2 ausgeschlossen | hergeleitet + nachgerechnet, §2 | ebenso |
| Zweirelationentest bleibt trotz eines Defekts anwendbar | hergeleitet, §2.1; Opus' entspannter C-Prüfer nachgerechnet | die vier Profile |
| Einrelationentest: 76 Zahlenzeilen → 28 orientierte Quotientenmodelle → 0 | nachgerechnet, §§3–6 | A, B, C bei b=1 |
| Sechsdimensionaler Restquotient: beide Endpunktprojektionen müssten Rang 6 haben; 3 259 872 Modelle, keines erreicht das | hergeleitet + nachgerechnet, §6 | C, markierter Keim mit j=9 |

**Kurz:** alle vier beauftragten Profile fallen unter IH₁₅ und den angegebenen Rahmen-Eingängen. Kein Rückgriff auf die bestehenden Einzelanalysen ab m=10. Die drei anderen Einrelationenprofile und die Klasse θ≥1 sind nicht Gegenstand dieses Berichts. Insbesondere folgt hieraus noch nicht der allgemeine Sechzehner-Satz für beliebige Ersparnis.

## 1. Eingänge, Symbole, Induktionsannahme

**Übernommen:**
- `erkundung/a10-a12/fable-beweisarchitektur.md`, §§1–3, Satz 1′ (T1–T4), Lemma S und S1/S2; §4, Lemma H und P; §5, (G), (L), untere Summenkernbilanz.
- `erkundung/moonshots/claude/fable-sechzehner-satz.md`, §4, Gruppengleichungen; §5, Zwillingsverschmelzung und Aussage E. Wo diese die Punktdirektheit benutzt, wird sie unten lokal neu hergeleitet.
- `erkundung/moonshots/claude/opus-sechzehner-schlupf.md`, §§5–6 (P1–P3, Profilliste, lokale Kerne). §7 gibt den Ausgangspunkt der lokalen Relationenrechnung, dort für δ₀=3.
- `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md`, §§1–5 und zugehörige Programme `fano.py`, `typen.py`, `gegen.c` (Typen und Paartest). Für den neuen Einsatz wird die Gültigkeit der Eingangsvoraussetzungen in §2 präzisiert. Programme unverändert in das Prüf-ZIP übernommen.
- Als **Induktionsannahme**, nicht als übernommener Rangnachweis: R₂(j)≥5j für 3≤j<15, ferner R₂(1)=6 und R₂(2)=11 nach den genannten Eingängen. Keine Einzelanalyse von E₁₁, C₁₂, 13.3, 14.7 oder 14.8.

Schreibweise nach Fable, Farben jetzt 0,1,2. A=F₂³, X=F₂¹⁵, E=A⊗X; |Ω|=16, Rechtswerte einer Ω-Stelle (x₀,x₁,x₂) mit x₀+x₁+x₂=0; Rahmen (P₀,P₁,P₂) mit P₀+P₁+P₂=0. Alle drei Rechtswerte sind nichtnull. Der Endpunkttensor ist P_c⊗x_c; die Klasse ist etwa [P₀⊗x₁]. Sei

```
G_{P,c} = Spann der Rechtswerte an Punkt P, Farbe c,
W_c     = Σ_P G_{P,c},
r_c     = dim Σ_P (P⊗G_{P,c}),   w_c = dim W_c,
e_c     = Σ_P dim G_{P,c} − r_c,
φ_c     : F₂^Ω → ⊕_P G_{P,c},  K_c=ker φ_c,
Λ       = K₀∩K₁∩K₂, b=dim Λ.
```

**Übernommen:** Die Farbspannen D_c der ganzen Zerlegung sind direkt, dim V₀=29, V₀=⊕D_c; die 16 Ω-Klassen bilden eine Basis von E/V₀ (T1/T2). Der Rechtsraum der Ω ist X (l=0 in allen vier Profilen, Opus P3), die Defektfarbe ist 0 und e=(1,0,0). Es gilt

```
(R,W) = (r,w) wie in der Tafel,   δ_c = dim K_c = 16−r_c−e_c.
```

Für A,B ist δ=(4,6,8), für C (4,7,7), für D (4,7,8).

**Hergeleitet aus Lemma S:** Für einen Rechtsraum U der Dimension j>0 ist
Σ_c dim(D_c∩(A⊗U)) ≤ 2j−1+κ, κ=5(15−j)−R₂(15−j). Für j<15 ist κ≤0, bei j=13,14 sogar κ=−1. Für j=15 gilt die Schranke 29 direkt. Insbesondere teilen zwei verschiedene (P,c) keine nichtnullen Rechtswerte (S2).

## 2. Zwei Relationen: lokale Punktdirektheit reicht

### 2.1 Die Reparatur der globalen Punktdirektheitsannahme

**Hergeleitet.** Jede nichtnullige Relation T∈Λ trifft in Farbe 0 höchstens vier Punkte: Für jeden getroffenen Punkt liefert T einen eigenen nichtnulligen lokalen Kernvektor in K_{P,0}. Die Träger der lokalen Kerne sind disjunkt; zusammen haben sie Dimension δ₀=4.

Andererseits hat jede nichttriviale Punkt-Tensorrelation in einer Farbe mindestens sechs Punkte. Nach Lemma H/P hat sie die Gestalt d_P=L(P)+a mit injektivem L; mindestens sechs d_P sind nichtnull. Der lineare Fall a=0 fällt wegen S1 bei j=3 (Opus Schlupf §5). Somit kann auf **der Teilfamilie einer Relation T** kein solcher Defekt auftreten. In den Farben 1 und 2 gilt Punktdirektheit ohnehin.

Für eine minimale Relation T verschmelzen wir alle Stellen desselben Rahmens, die zu T gehören, durch Addition ihrer beiden Rechtswerte. Jeder verschmolzene Klassenvertreter ist die Summe der ursprünglichen, mithin ist die Familie aller so gebildeten Klassen unabhängig modulo V₀. Die Rechtsabbildung einer verschmolzenen Stelle ist daher injektiv: Bei Rang≤1 wäre die Klasse durch Endpunkttensoren in V₀ darstellbar. (G) bleibt also gültig. (L) hängt nur von den Geradensummen ab und bleibt ebenfalls gültig (übernommen: Fable §5.1).

Die lokale Fassung von (S) ergibt sich direkt: Sei eine Teilfamilie von N paarweise disjunkten verschmolzenen Stellen in T gegeben. Ihr Rechtsraum habe Dimension j, ihre punktweisen Spannräume seien G'_{P,c}. Die Abbildung φ' hat Kern der Dimension λ; bei minimalem T ist λ≤1. Ihre Bilder liegen im Kern der Summation nach U, also

```
N−λ ≤ Σ dim G'_{P,c}−j.
```

Die lokale Punktdirektheit und S1 geben Σ dim G' ≤ 2j−1+κ. Der rechte Raum ist ein Quotient des formalen Raumes modulo der ρ Gruppengleichungen, also j≤2N−ρ. Folglich ρ≤N+λ−1+κ. Dies ist genau die benötigte Fassung von Fables (S), ohne globale Punktdirektheit. Insbesondere für die ganze minimale Relation ist γ−1≤N, wobei γ die Zahl der Gruppen ist: Die Gruppe der Gleichungen hat genau die eine Summenrelation; eine weitere würde den verbundenen Träger in echte Relationen zerlegen.

**Übernommen (Fable E, jetzt lokal anwendbar):** minimale Relationen haben mindestens 10 Gruppen, ≥9 verschiedene Rahmen und damit ≥9 Stellen. Der Siebener-Fall wird unter IH₁₅ wie in Fable E verworfen; dort braucht man die Schranken nur bis Breite 9. Sind b=2 und |Ω|=16, so ist jede der drei nichtnulligen Relationen minimal. Enthielte eine echte Teilrelation T', wären T' und T+T' disjunkt, mit zusammen ≥18 Stellen.

### 2.2 Der gemeinsame Paarraum

**Hergeleitet.** Für eine Basis T₁,T₂ von Λ, T₃=T₁+T₂, hat der formale Gruppenrang ρ≤2|Ω|−15=17, weil die Ω-Werte den 15-dimensionalen Rechtsraum erzeugen. Das Argument benötigt keine Punktdirektheit. Stellen werden nach (Rahmen, Mitgliedschaft in T₁,T₂) verschmolzen. Für jeden gemeinsamen Rahmen gibt es die fünf möglichen Belegungsmuster C, AB, AC, BC, ABC (A nur T₁, B nur T₂, C beide). Mehrfachstellen desselben Musters können addiert werden; T2 erhält die Unabhängigkeit der verschmolzenen Klassen, da die Summen disjunkte Träger haben. Nicht zur Vereinigung gehörende Stellen sind für diesen notwendigen Test entbehrlich.

Die Summe der Anzahlen verschmolzener Rahmen der drei Relationen ist ≤2|Ω|=32. Die beiden kleinsten haben deshalb höchstens 10 und 11 Rahmen; die dritte höchstens 14. Alle haben ≥10 Gruppen, und γ≤N+1. Dies rechtfertigt auch die größere Aufzählung mit gelockertem Filter N≥γ−1.

Eine Abhängigkeit der verschmolzenen Klassen modulo ihren Endpunkttensoren schon im universellen Gruppenquotienten vererbt sich in jeden tatsächlichen Rechtsraum (und modulo V₀). Sie widerspricht T2. Das ist der entscheidende Punkt: Der eine Defekt in einem späteren Quotienten kann eine solche Abhängigkeit nicht aufheben.

**Nachgerechnet:** mit Opus' `gegen.c relaxed`, bewusst mit schwächerem Typfilter. Nach der Normierung der ersten Rahmenmenge durch GL₃(F₂)×S₃ und Ordnung der drei Größen:

| Test | Anzahl |
|---|---:|
| zulässige Rahmenmengen bis 11 Rahmen | 250 488 |
| geordnete Rahmenmengenpaare nach Normierung | 1 892 244 |
| verschmolzene Belegungen | 1 382 033 |
| Gruppenrang ≤17 | 375 (alle Rang 17) |
| davon universal mit unabhängigen Klassen und injektiven Rechtsabbildungen | 0 |

Damit sind A,B,C,D für b=2 ausgeschlossen. Das wiederholt nicht die vollständige Gegenlesung von Opus' Paartest; die neue Herleitung betrifft seine Voraussetzungen im Defektfall. Die C-Gegenrechnung ist am fixierten Lesestand nachgelaufen.

## 3. b=1: ein markierter Kern und eine relative Kapazitätsbilanz

Jetzt nur A,B,C. Hier Σr_c=29, Σδ_c=18. Die einzige Relation T hat in der Defektfarbe drei oder vier Punkte. Bezeichne ihre nach Rahmen verschmolzene Familie mit T*, N=|T*|, p_c=Anzahl ihrer Punkte in Farbe c, γ=Σp_c. Schreibe U für deren Rechtsraum und j=dim U.

### 3.1 Verschmelzung und affine Defektträger

**Hergeleitet.** Man kann das Verschmelzen zugleich als invertiblen Basiswechsel innerhalb jeder Menge von Stellen desselben Rahmens ausführen: einen der rechten Doppelwerte durch ihre Summe ersetzen und die übrigen unverändert behalten. Dies erhält sämtliche G_{P,c}, die Dimension der Klassenbasis und den Raum der Relationen; in der neuen Koordinatenbasis ist T die Summe der N markierten Stellen. Es bleiben genau 16−N unmarkierte Stellen, nicht nur eine ungezählte Menge möglicher Ergänzungen. Die neue Familie besteht weiterhin aus Rang-zwei-Ω-Stellen, weil alle Klassen modulo V₀ unabhängig bleiben.

Sei s=6 oder 7 die Zahl der nichtnulligen Punkte des tatsächlichen affinen Defekts, wie in Opus P1. Die markierte Familie belegt höchstens p₀ davon. Daher

```
N + max(0,s−p₀) ≤16,    r₀−r₀^T ≥ max(0,s−p₀−1).       (1)
```

Für die zweite Ungleichung nimmt man an den noch fehlenden Punkten die nichtnulligen Defektwerte. In der äußeren direkten Summe der Punkträume liegen sie unabhängig modulo der markierten Punkträume. Die Abbildung auf Endpunkttensoren hat insgesamt nur einen eindimensionalen Kern; beim Übergang zum Tensorbild geht daher höchstens eine dieser Dimensionen verloren.

Mit p₀≤4 folgt N≤14. Alle minimalen Typen sind also in der Liste der 823 Typen von Opus enthalten. Die lokal punktdirekte Familie erfüllt (G),(L),(S) wie in §2. Der Gruppenrang der N markierten Stellen ist γ−1.

### 3.2 Universalquotient und Dimensionsfilter

**Hergeleitet.** Der formale Rechtsraum des markierten Kerns ist

```
U* = F₂^(2N) / <Gruppengleichungen von T*>, dim U* = j₀ = 2N−γ+1.
```

Er liefert explizite binäre Rechtswerte und Endpunkttensoren. U ist ein Quotient von U*, Δ=j₀−j. Bezeichne tatsächliche markierte Farb- und Rechtsränge mit r_c^T,w_c^T, universelle mit r_c^*,w_c^*.

Weil alle markierten Punkträume direkt im Tensorbild sind, haben wir r_c^T=N−p_c−a_c mit a_c≥0. Die lokalen Kerne innerhalb der markierten Familie haben insgesamt Dimension γ+Σa_c, ihre gemeinsame Relationendimension ist 1. Im formalen Doppelwerteraum bilden ihre Gleichungen daher einen Raum von Rang γ+Σa_c−1: Eine lineare Relation zwischen den drei Farbgleichungsräumen ist notwendig das gleiche Stellenwort in allen drei Farben (Koeffizienten (1,0), (0,1), (1,1)). Daher

```
Σa_c ≤ Δ,      r_c^T≤r_c^*,      w_c^*−Δ≤w_c^T≤w_c^*.
```

Aus Summenkern und S1 folgt N+j−1≤Σr_c^T≤2j−1+κ, insbesondere j≥N. Weil die markierten Klassen unabhängig sind und in jeder Farbe Vertreter besitzen, gilt N≤3w_c^T−r_c^T. Außerdem r_c^T−w_c^T≤r_c−w_c durch die Monotonie aus Opus Schlupf §5. Zwei markierte Rechtsfarbräume erzeugen U, also w_a^T+w_b^T≥j.

**Neu: relative Kapazität.** Quotientiere X nach U, h=15−j. Die Bilder aller Endpunkttensoren und Klassen erzeugen A⊗(X/U) (T2); da Σr_c=29, erzeugen schon die Ω-Endpunkttensoren das ganze V₀. Für jede Farbe c kann jede Klasse mit einem rechten Wert in W_c repräsentiert werden, und sämtliche Endpunkte der Farbe c liegen ebenfalls in A⊗W_c. Die übrigen Endpunktfarben steuern höchstens r_d−r_d^T Dimensionen bei, weil ihre markierten Endpunkte im Quotient verschwinden. Der Bildrang von W_c ist höchstens w_c−w_c^T. Also notwendig

```
3h ≤ 3(w_c−w_c^T) + Σ_{d≠c}(r_d−r_d^T)        für c=0,1,2.   (2)
```

Analog (W_a+W_b)=X aus x₀+x₁+x₂=0 und l=0, daher (w_a−w_a^T)+(w_b−w_b^T)≥h.

Wichtig: (2) setzt keine direkte Summe der **projizierten** Farbspannen voraus. Die Richtung der Abschätzung ist gerade deshalb sicher. Die globale Punktdirektheit wird dabei nie gebraucht.

### 3.3 Endliche Zahlenliste

**Nachgerechnet (`marked.py`):** Die Typen (GL₃×S₃) werden mit Opus' `typen.py` vollständig erzeugt (823 Typen, 762 321 Rahmenmengen). Für jeden Typ werden alle sechs Farbreihenfolgen (feste Defektfarbe 0) behandelt, der Universalraum gebildet, Injektivität und Klassenunabhängigkeit geprüft; danach p₀∈{3,4}, N≤10+p₀. Es bleiben 312 orientierte Typeneinträge, mit möglichen Wiederholungen durch Stabilisatoren.

Das Programm enumeriert j, Δ, a_c, w_c^T, s und prüft genau die obigen Ungleichungen. Solche Zahlenzeilen sind notwendige, keine hinreichenden Modelle.

| Profil | Zahlenzeilen vor (2) | danach | mögliche (N,j) nach (2) |
|---|---:|---:|---|
| A | 272 | 20 | (11,11),(11,12),(12,12),(12,13),(12,14) |
| B | 394 | 14 | (11,11),(12,12),(12,13) |
| C | 304 | 42 | (9,9),(11,11),(11,12),(12,12),(12,13),(12,14) |

Die Zahlen vor (2) sind Zwischenzähler vor dem letzten Zweifarbenbudget. Die 76 verbleibenden Zahlenzeilen stehen mit Rahmen und Rängen in `ref/marked-register.json`.

## 4. Exakter Quotient des markierten Kerns

**Hergeleitet.** In den 76 Zahlenzeilen ist Δ=Σa_c (die nächste Rechnung kann dies auch direkt aus dem Register prüfen). Deshalb ist jede zusätzliche Relation in U* eine Summe der zusätzlichen lokalen Relationen: Diese liefern bereits Δ unabhängige Bilder im universellen Quotienten. Jedes Bild einer lokalen Relation ist ein Vektor im universellen Punktraum des entsprechenden (P,c). Somit reicht es, den Kern als Spann von Δ unabhängigen Vektoren aus der Vereinigung aller universellen Punkträume zu enumerieren. Es wird nicht angenommen, dass ein einzelner lokaler Kernvektor notwendig allein erzeugt.

**Nachgerechnet (`quotient.py S1planes`).** Für jede Zeile und jeden der so erzeugten Unterräume (Kerne nach ihrem Elementbestand dedupliziert) werden die Quotientenwerte rekonstruiert. Tests:

1. tatsächliche markierte Endpunkt- und Rechtsränge wie vorgegeben;
2. Rechtswerte nichtnull und direkte markierte Endpunktfarb- sowie Punkt-Tensorsummen;
3. Klassen unabhängig modulo Endpunkttensoren;
4. S2 für alle Paare der markierten Punkträume;
5. S1 bei den von zwei reinen markierten Rechtswerten erzeugten Zweiebenen. Es genügt, dort eine Verletzung zu finden; andere Zweiebenen werden bewusst nicht benötigt.

| Profil | orientierte Quotientenmodelle | (N,j), Häufigkeit |
|---|---:|---|
| A | 8 | (11,12):4; (12,14):4 |
| B | 0 | — |
| C | 20 | (9,9):4; (11,12):8; (12,14):8 |

B ist damit auch bei b=1 ausgeschlossen. Überraschend haben **alle** 28 Überlebenden Δ=0; die markierten Werte sind die universellen. Nach Deduplizierung identischer (Profil, Rahmen, Rechtswerte, s) bleiben A sechs und C sechzehn Modelle. Die vollständige Liste `ref/quotient-register.json` ist beigefügt. `coverage.py` prüft die Voraussetzungen der zwei folgenden Resttests an sämtlichen 28 Zeilen.

## 5. Hebung um eine oder drei Dimensionen

**Hergeleitet.** Für alle 18 verschiedenen Modelle mit h=1 oder 3 gilt:

- Die Farben 1,2 sind gewöhnlich (kein Punktdefekt), r_c=w_c, und schon im markierten Kern r_c^T=w_c^T.
- Setze d_c=r_c−r_c^T für c=1,2. Es gilt d₁+d₂=h. Da W₁+W₂=X, müssen die neuen Rechtsdimensionen beider Farben modulo U unabhängig sein und dort eine Basis bilden.
- Da r_c=w_c, sind die Rechts-Punkträume innerhalb jeder gewöhnlichen Farbe direkt. Man kann Ergänzungsbasen punktweise wählen. Die d₁+d₂ zusätzlichen Basisvektoren lassen sich durch einen GL(X)-Wechsel, der U punktweise fixiert, zu den h neuen Koordinatenvektoren machen. Die Zuordnung ihrer Punkte ist vollständig durch zwei nichtfallende Folgen mit Werten 1,…,7 erfasst. Dies ist keine Einschränkung der möglichen Hebungen.
- In Farbe 0 muss jeder der L=16−N unmarkierten Werte eine neue lokale Punktraumdimension schaffen, denn 12−r₀^T=L (12=r₀+e₀ und markierte Punktdirektheit).

Für jede Zuordnung sind die vollständigen G_{P,1},G_{P,2} bekannt. Eine unmarkierte Stelle muss aus zwei nichtnulligen Werten u∈G_{Q,1}, v∈G_{R,2}, Q≠R, u≠v gebildet werden. Sie hat (P,Q,R)=(Q+R,Q,R) und Defektfarbwert u+v. Kandidaten mit u+v bereits im markierten G_{P,0} fallen wegen der letzten Gleichheit weg.

Für die Erweiterung von W₀ modulo W₀^T ist der benötigte Rang WD=w₀−w₀^T. Die Registerprüfung ergibt WD=max(d₁,d₂), also 1 oder 2. Ihre Projektion auf die größere gewöhnliche neue Farbe ist surjektiv (die Summen der beiden Rechtswerte erzeugen beide projizierten gewöhnlichen Farbräume). Folglich ist diese Projektion bijektiv. Die Erweiterung ist vollständig enumerierbar: bei WD=1 alle einzelnen Kandidatenkosets mit nichtnuller Projektion, bei WD=2 alle Paare solcher Kosets mit unabhängigen Projektionen. Die Basis muss nicht an den zwei fest gewählten Koordinatenrichtungen auftreten. Alle unmarkierten Werte müssen in der so bestimmten Erweiterung liegen.

**Nachgerechnet (`lift.py`).** Für jede normalisierte Zuordnung wird die Kandidatenliste erzeugt. Schon die Vereinigung der möglichen Defektpunkte muss mindestens s Punkte liefern. Für jeden weiter möglichen W₀-Erweiterungsraum werden sämtliche L-elementigen Teilmengen der Kandidaten mit folgenden notwendigen Bedingungen behandelt:

- alle gewöhnlichen Endpunkttensoren und alle markierten Defektendpunkte werden vorab eingefügt;
- die markierten Klassen müssen modulo diesen Endpunkten unabhängig bleiben;
- bei jedem neu aufgenommenen Defektendpunkt muss eine neue lokale Punktraumrichtung entstehen, und S2 muss für alle bereits feststehenden Punkträume weiter gelten;
- ein neuer Endpunkt darf keine bisher unabhängige Klasse konsumieren; der zugehörige neue Klassenvertreter muss den gemeinsamen Rang erhöhen;
- am Ende muss der Endpunktspann Rang 29, sein Spann mit den 16 Klassen Rang 45 haben. Bei einem eventuellen Treffer werden die vollständigen Rangdaten erneut berechnet.

Ein vorzeitiger Abbruch wegen unerreichbarer Punktzahl, zu kleinem Kandidatenvorrat oder unerreichbarem Endpunktrang ist monoton. Ein identischer Kandidat kann nicht zweimal benutzt werden, da sonst die geforderte neue lokale Dimension fehlt.

| h | unterschiedliche orientierte Modelle | Punktzuordnungen | Erweiterungsräume nach Punktfilter | Kandidatenpools mit ≥L Termen nach erster Klassenprüfung | vollständige Modelle |
|---|---:|---:|---:|---:|---:|
| 1 | 6 | 42 | 0 | 0 | 0 |
| 3 | 12 | 2 352 | 53 620 | 112 | 0 |

Beim Einerrand reichen die fehlenden Defektpunkte allein. Beim Dreierrand werden die lokalen Hebungen und Klassen im gemeinsamen Raum geprüft; alle 112 verbleibenden Pools sind zu klein nach den gemeinsamen Rang-/S2-Tests. Der Prüfer hat keine vollständige Kandidatenauswahl erreicht. A fällt jetzt ganz. Von C bleiben die vier orientierten Keimmodelle j=N=9.

## 6. Der Sechserquotient: ein neuer kleiner Rangtest

### 6.1 Normalform und Informationsverlust

**Nachgerechnet (Register und `coverage.py`):** Für den letzten C-Rand gilt:

```
N=j=9, r^T=w^T=(5,6,6), r=(11,9,9), w=(9,9,9).
```

Fettdaten pro Zeile: p₀=4, defektfarbige markierte Punkte {4,5,6,7}, s=6 oder 7; die zwei gewöhnlichen Farbreihenfolgen. Es gibt sieben unmarkierte Stellen.

**Hergeleitet.** Im Quotienten X/U von Dimension sechs bilden die Bilder X₁,X₂ der gewöhnlichen Rechtsfarbräume zwei komplementäre Dreiräume. Normiere drei neue Basisrichtungen je Farbe punktweise wie in §5. Es gibt unabhängig je Farbe \(\binom{7+3-1}{3}=84\) Punktzuordnungen. Die projizierten gewöhnlichen Endpunkträume F₁,F₂ liegen in A⊗X₁ bzw. A⊗X₂, beide Dimension drei: Jeder neue Basisvektor gehört zu genau einem linken Punkt; die drei Endpunkttensoren sind unabhängig.

Das Bild Z von W₀ im Sechserquotienten projiziert surjektiv auf X₁ und X₂. Es hat Dimension 3 oder 4, da w₀−w₀^T=4. Anders als in §5 ist die Abbildung W₀/W₀^T → Z nicht notwendig injektiv. Hier wird **nicht** behauptet, den ganzen W₀-Lift zu erhalten. Der nachfolgende Quotiententest genügt als notwendige Bedingung.

### 6.2 Beide Endpunktprojektionen müssen Rang sechs haben

**Hergeleitet.** Quotientiere weiter nach F₁⊕F₂. Es bleibt

```
Q = Q₁ ⊕ Q₂,
Q_a = (A⊗X_a)/F_a, dim Q_a=6.
```

Sei M das Bild der defektfarbigen Endpunkttensoren in Q. Weil die markierten Endpunkte der Defektfarbe bereits Rang 5 haben und insgesamt r₀=11 gilt, ist dim M≤6.

Für eine Ω-Stelle mit projizierten gewöhnlichen Werten u∈X₁, v∈X₂ und Rahmen (P,Q',R') mit P=Q'+R' ist der Endpunkt der Farbe 0 im Raum Q gleich

```
(α,β) = ([R'⊗u] mod F₁, [Q'⊗v] mod F₂),
```

denn Q'⊗u und R'⊗v liegen in den entsprechenden gewöhnlichen Endpunkträumen. Anwendung der Klassenidentität: Die Klasse hat modulo den Endpunkten sowohl einen Vertreter (α,0) als auch (0,β). Wähle den ersten, um zu sehen, dass die zweite Projektion des gesamten Spanns aus M und den Klassen genau pr₂(M) ist. Wähle den zweiten, um dasselbe für pr₁(M) zu sehen. T2 verlangt, dass dieser ganze Spann Q erzeugt. Also

```
rank pr₁(M)=rank pr₂(M)=6.                                   (3)
```

Da dim M≤6, müssen beide Projektionen sogar Isomorphismen sein. Insbesondere ist M der Graph einer Isomorphie der beiden Sechsräume. Keine Stelle mit genau einem der beiden projizierten Werte u,v ungleich null ist möglich: Sie hätte genau einen nichtnulligen Anteil (α oder β), da ein nichtnulliger u nur in einem der direkten Rechts-Punkträume von Farbe 1 liegt und R'≠Q'. Das widerspricht der Graphgestalt. Stellen mit u=v=0 spielen für (3) keine Rolle.

Folglich dürfen wir zum oberen Rangtest alle Kandidaten mit u,v≠0, (u,v)∈Z nehmen, ohne die konkrete Auswahl der sieben Stellen, die markierten Werte oder die Deckung der fehlenden Defektpunkte festzulegen. Ein nichtnulliger projizierter Wert u, dessen Koordinatenbasisvektoren nicht alle denselben Punkt Q' tragen, kann nicht von einer Stelle kommen; entsprechend für v. Sind die beiden Punkte gleich, kommt kein Ω-Rahmen zustande.

**Wesentlich:** Für (3) werden ausschließlich die zwei Quotientenprojektionen gebraucht, nicht etwa ihre voneinander unabhängige Realisierbarkeit im vollen Rechtsraum. Scheitert schon der Rang des Kandidatensupersets, scheitert jeder Lift.

### 6.3 Aufzählung, vollständig ohne drei Millionen Lifts

**Nachgerechnet (`six.cpp`).** Alle 3- und 4-dimensionalen Teilräume von F₂⁶ werden durch wiederholtes Hinzufügen eines außerhalb liegenden Vektors und Deduplizieren des vollständigen Elementbestandes erzeugt. Die beiden Projektionen müssen jeweils Rang drei haben. Das ergibt 462 Teilräume (168 vom Graphentyp der Dimension 3, 294 der Dimension 4). Unabhängige Kontrolle der zweiten Zahl: Für einen 4-Raum müssen die Kerne beider Projektionen je eine Linie sein. Wähle diese Linien auf beiden Seiten in 7·7 Weisen; der induzierte Graph auf den jeweiligen 2-Quotienten ist eine Isomorphie mit 6 Möglichkeiten. Also 294.

Für jede der 84² Punktzuordnungen und jeden der 462 Räume werden die Paare (u,v)∈Z mit den beschriebenen Punktbedingungen erzeugt. Die Ränge der α- und β-Listen werden exakt über F₂ berechnet, modulo F₁ bzw. F₂.

```
allocations 84, simultaneous-surjective subspaces 462
tested 3259872, both ranks six 0, common basis 0, missing-point cover >=2 0, >=3 0
```

Es scheitert bereits (3), ohne jeden Lift. Die nachgeschaltete Prüfung auf eine gemeinsame Basis bzw. fehlende Punktabdeckung wird im Programm nur als mögliche Verschärfung mitgeführt; sie findet hier keinen Eingang. Dieser einheitliche Quotiententest gilt für alle vier Keimmodelle, unabhängig von s und von der Reihenfolge der beiden gewöhnlichen Farben. C ist damit ebenfalls ausgeschlossen.

## 7. Prüfbarkeit, Rest und Abgrenzung

**Nachgerechnet:** Die ZIP-Datei enthält die beiden übernommenen Suchprogramme/Module aus Opus (drei Quelldateien), die neu geschriebenen Filter und den exakten Quotiententest in C++, die Zahlen- und Modellregister sowie Ausgaben als Referenzen. Der Lauf erzeugt sämtliche Register neu; keine vorberechnete Liste wird als Eingang verwendet. `coverage.py` prüft explizit, dass die Überlebenden wirklich in die beiden Resttests fallen. Zwei absichtlich verfälschte Filter werden separat ausgeführt: (2) weglassen; Klassenvertreter durch einen Endpunkttensor ersetzen. In beiden Fällen erkennt der Vergleich die Abweichung. POSIX-`sh run.sh` mit gesetztem PYTHONSAFEPATH endet mit Rückgabecode 0. Laufzeit etwa 40 Sekunden (einschließlich Gegenproben). Vollständige Ausgabe siehe `full.out`.

**Hergeleitet:** Der neue Einrelationenweg greift tatsächlich am einen Defekt an, nicht am alten Rang von ⟨3,2,11⟩ oder ⟨3,2,12⟩ als bereits verfügbarer Einzelfeststellung. Die Rangwerte kleinerer Breiten werden ausschließlich unter IH₁₅ verwendet. Die relative Kapazität (2) erklärt, weshalb sich die Rohquotienten auf h=1,3,6 reduzieren; beim größten Quotienten sind die zwei gewöhnlichen Farbprojektionen gemeinsam zu klein, obwohl der Defektfarbraum für sich genügend Dimensionen haben könnte.

**Geltungsgrenze:** Es bleibt hier keine der vier beauftragten Profilzeilen. Dieser Bericht beansprucht keinen Ausschluss der parallelen drei Profile, keinen Ausschluss von θ≥1 und keine Aussage m≥16k bei k≥2. Die übernommenen Rahmen-Eingänge sowie Opus' Paar- und Typenmaschine werden nicht durch diesen Bericht neu unabhängig gegengelesen. Eigene Herleitung und neue Rechnungen sind von diesen Eingängen getrennt. Kein Lean-Lauf, keine Repo-Änderung, keine Subagenten. Der Bericht ist zur Gegenlesung bestimmt.
