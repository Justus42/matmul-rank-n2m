Außerhalb der Stufen, ungeprüft, kein Status. 30.12.2026.

# Moonshot N2M: Starrheit durch gewichtete Rangsättigung

**Ergebnis zuerst:** Es gibt einen neuen, dimensionen- und weitgehend körperunabhängigen Weg, ganze Klassen lokaler Neuzerlegungen durch wenige Ranggleichheiten auszuschließen. Bei den fünf vorliegenden binären 79ern fallen damit **alle 30 bisher offenen vierdimensionalen Linksfenster**. Jedes der fünf Register ist nun in *jedem* der 651 vierdimensionalen Fenster starr. Auch die nächste Dimension ist zu einem großen Teil erfasst: je 44 von 63 Fenstern bei s0, s3, s4, s5, und 42 von 63 bei s2. Besonders wichtig: **Für beliebig viele disjunkte Breitenblöcke aus den fünf 79ern, bei gemeinsam festgehaltener Linksmarkierung, sind alle 1.395 dreidimensionalen und 640 von 651 vierdimensionalen Fenster starr.** Das ist ein unendlicher Geltungsbereich mit einem endlichen Zertifikat. Nicht nur Einzelflips, sondern beliebige rangneutrale Neuzerlegungen und Folgen solcher Züge sind in den bezeichneten Fenstern abgedeckt.

Der Rang 79 ist bereits über jedem Körper exakt (B-043, `ChallengePappus.lean`, `rank_16`; übernommen aus `erkundung/lage-n2m.md`). Die Einzel-79er sind hier absichtlich Prüfsteine, nicht das Ziel einer neuen Rangbestimmung. Keine neue Rangobergrenze oder unbedingte untere Steigung. Das Ergebnis erklärt, warum lokale Flip- und Neubasierungssuchen an diesen Ausgangsalgorithmen stagnieren können, und gibt ein allgemeineres, Lean-freundliches Werkzeug statt einer weiteren Defektregister-Suche.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz RS: gewichtete Sättigung von linearen Rangtests erzwingt Faktorräume und einen Tensorrang-Unterwert | H | beliebiger Körper, projektive Linksfaktoren, beliebige lineare Matrixbüschel |
| Satz ST: Direktheit der gesättigten Produktblockräume erzwingt Eindeutigkeit aller aggregierten Linksschnitte; kleiner linearer Kern ist exakt entscheidbar | H | beliebige Faktorenräume |
| 30/30 letzte 4D-Fenster aus dem MergeShared-Pilot ohne Defektquotient-Aufzählung | H/N | fünf konkrete binäre 79er, je 6 Fenster |
| Alle 2D-, 3D-, 4D-Fenster einzeln, 4D vollständig 651/651 | H/N | fünf Eingaben; bei je vier älteren Fenstern zusätzlich alter Defekt-1/2-Test |
| 218/315 5D-Fenster starr, darunter viermal ein linearer 10D-Rest exakt entschieden | H/N | 44,42,44,44,44 |
| Satz BL: ein gemeinsames Rangsättigungszertifikat plus paarweise Kreuzdirektheit reicht für beliebig viele Blöcke | H | beliebige Blockgrößen, auch gemischte Familien |
| 1.395/1.395 3D; 640/651 4D; 40/63 5D über beliebig viele gemischte Blöcke | H/N | beliebige Multiplizitäten von s0,s2,s3,s4,s5, disjunkte Breiten, gleiche Linksmarkierung |
| Globales Sechserfenster, 11 gemischte Viererfenster, 23 gemischte Fünferfenster | offen (V) | keine Behauptung, dass dort ein besserer Algorithmus existiert |

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die Rechnungen sind neu durchgeführt; Herleitungen noch nicht durch eine andere Modellfamilie gegengelesen. Kein Lean-Lauf. Repo nur gelesen.

## 0. Ausgangspunkt

[Ü] Vorarbeit: eigener Methodenpilot `chatgpt-methodenpilot-mergeshared.md`, heute geliefert (MergeShared-Import aus [matmulcatalog #132](https://github.com/solven-eu/matmulcatalog/pull/132)). Dort 645 von 651 4D-Fenstern je 79er starr, die übrigen sechs hatten Ausgabedefekt 3 oder 4. Die bisherige Methode suchte nach einem kleinen Erweiterungsraum im Defektquotienten, was mit zunehmendem Defekt schwierig wurde. Diesmal kehre ich die Blickrichtung um: Nicht sämtliche zulässigen Erweiterungsräume suchen, sondern aus überlappenden Gleichheitsfällen die erlaubten Produktblöcke herausrechnen.

[N] Eingaben: [erkundung/moonshots/3215-binaer/pruefer](https://github.com/Justus42/matmul-rank-n2m/tree/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/3215-binaer/pruefer) am gepinnten Lesestand `d6feea36eaad850896195f712340290c5ec2a504` (derselbe Eingang wie im Pilot). Aus dem Repo erneut die fünf Git-Blob-SHAs geholt und mit den lokalen Eingaben abgeglichen:

| Datei | Git-Blob-SHA |
|---|---|
| s0.json | d11fda0ab29af2264f8b2361064c70ce4c5de541 |
| s2.json | 70d911a1a88d1dc555943a707006b3f3c11188bb |
| s3.json | 1790384fdbaaf38adf9d6909f74e5ee4766b56bf |
| s4.json | 956cdb2e888ad7c49ebc1c13434d9ed5906ccf13 |
| s5.json | 36c06e7eed7c2fc63f5d5a8b9f5301417585677f |

s1.json nochmals abgerufen: identischer Blob wie s0. Alle fünf 79er im eigenen Prüfer durch sämtliche 9.216 Brent-Koeffizienten geprüft. Die Zweiteilungen je Linksfaktor sind in beiden Faktoren je Klasse unabhängig. Ich erhebe keinen Neuheitsanspruch für gewöhnliche Matrix-Rangsubadditivität oder Koszul-Flattenings; neu im Projekt ist die folgende Verwendung ihrer simultanen Gleichheitsfälle.

## 1. Satz RS: gewichtete Rangsättigung [H]

Sei T ein Tensor in A⊗B⊗C über einem Körper F. Für jeden zugelassenen projektiven Linksfaktor a wähle einen Repräsentanten (über F₂ ist das der einzige Nichtnullvektor). Gesucht sind Zerlegungen

```
T = Σ_{i=1}^r a_i ⊗ b_i ⊗ c_i .
```

Die Zahl der Terme pro a sei x_a; alle Faktoren eines echten Terms sind nichtnullig. Für eine beliebige lineare Abbildung G_j: A → Mat_{s_j×t_j}(F) bilde den Test

```
L_j(T) = Σ_i G_j(a_i) ⊗ (b_i c_i^t).
κ_j(a) = rank G_j(a).
r_j = rank L_j(T).
```

Jeder Term trägt zum Rang höchstens κ_j(a_i) bei (sogar genau diesen Rang als Einzelterm). Daher gilt **für jede** Zerlegung, nicht nur für die vorliegende,

```
Σ_a κ_j(a) x_a ≥ r_j.                          (RS1)
```

Angenommen, es gibt nichtnegative rationale Gewichte w_j und D>0 mit

```
Σ_j w_j κ_j(a) ≤ D    für jeden zugelassenen a,
Σ_j w_j r_j = D·n.                             (RS2)
```

Dann ist r≥n. Falls r≤n, muss r=n sein, und in der Kette

```
D n = Σ_j w_j r_j
    ≤ Σ_j w_j Σ_a κ_j(a)x_a
    ≤ D Σ_a x_a ≤ D n
```

ist jedes Glied gleich. Zwei wichtige Konsequenzen:

1. Hat ein Label a einen strikten Preis Σ_j w_j κ_j(a)<D, ist x_a=0. Das verbietet dieses Label in *jeder* Zerlegung von Länge höchstens n, auch wenn es in der Ausgangszerlegung nicht vorkam.
2. Für jedes j mit w_j>0 gilt r_j=Σ_i rank(G_j(a_i)⊗b_i c_i^t). Also ist der Bildraum von L_j(T) genau die direkte Summe der Bilder der einzelnen Termmatrizen. Denn er liegt in deren Summe, deren Dimension höchstens die Summe der Ränge ist. Die Gleichheit aller Dimensionen erzwingt die Behauptung. Dasselbe für die transponierten Matrizen.

Für a zulässig folgt insbesondere

```
im G_j(a) ⊗ b ⊂ im L_j(T),
im G_j(a)^t ⊗ c ⊂ im L_j(T)^t                 (RS3)
```

für *jeden* Term mit Label a. Die Menge aller b bzw. c, die diese Bedingungen bei allen positiven Tests erfüllen, ist ein linearer Unterraum B_a bzw. C_a. Für primitive Berechnungen genügen Basen der Bilder von G_j(a) und eine Gauß-Elimination: Für jedes Basiselement u fordere u⊗b im bekannten Bild von L_j(T). Keine Enumeration der möglichen b erforderlich.

**Spezialfall (hier verwendet):** Linksfenster F⊂F₂⁶, Quotient F/U, G(a) = äußere Multiplikation mit dem Bild von a,

```
Λ^s(F/U) → Λ^{s+1}(F/U), z ↦ ā ∧ z .
```

Ihr Rang ist κ=binom(dim(F/U)-1,s) für a∉U und null sonst; dies folgt in einer Basis mit ā als erstem Vektor. s=0 ist gewöhnliches Flattening des projizierten Tensors. Beide Orientierungen B/C sind zugelassen. Wenn der Quotiententest bei der vorliegenden Zerlegung mit n Termen den Rang κ·n_U erreicht, n_U = #{i:a_i∉U}, folgt nach Division die Ganzzahlbedingung Σ_{a∉U}x_a≥n_U. Ein einziges Gewicht w_U genügt für alle Tests dieses Quotienten, da bei Gleichheit in der Zählbedingung *jeder* ranggesättigte Test des Quotienten saturiert. Im Prüfer deshalb ganzzahlig:

```
Σ_{U:a∉U} w_U ≤ D ,
Σ_U w_U n_U = D n .
```

Die Suche nach solchen Gewichten ist ein kleines lineares Programm auf den projektiven Labels, nicht auf den Tausenden möglichen Produktfaktoren. Die Verifikation benötigt hingegen keinen LP-Solver, nur ganze Zahlen und exakte Ränge. Die Form RS2 erlaubt insbesondere auch variable Rangkosten κ_j(a) anderer Büschel sowie rationale Körpererweiterungen. Über endlichen Körpern sind alle Labels endlich; über unendlichen Körpern müsste die erste Bedingung von RS2 uniform hergeleitet werden.

## 2. Satz ST: vom Rang zur Starrheit [H]

Für nicht verbotene a sei M_a=Σ_{i:a_i=a}b_i c_i^t. Nach RS3 liegt M_a im linearen Raum B_a⊗C_a. Betrachte die lineare Abbildung

```
Φ : ⊕_a (B_a⊗C_a) → A⊗B⊗C,
     (M_a)_a ↦ Σ_a a⊗M_a.
```

Ist Φ injektiv, gibt es genau eine mögliche Liste aggregierter Matrizen M_a bei Länge höchstens n: sie ist die bekannte. Die minimalen Termzahlen pro Label sind dann rank M_a. Die Aussage lässt beliebige Produktbasen derselben Matrix zu, schließt aber eine Änderung der aggregierten Matrizen aus.

Ist Φ nicht injektiv, liegen alle zulässigen Listen in einem einzigen affinen Raum M⁰+ker Φ. Jede Liste besitzt genau die minimale Produktzahl Σ_a rank M_a, da jede Matrix über F rangfaktorisiert werden kann und die äußeren a fest sind. In diesem Raum kann man also den gewöhnlichen **Rangpreis statt der Produktlisten** untersuchen. Für kleinen Kern ist das exakt mit q^{dim ker Φ} Möglichkeiten entscheidbar.

[H] Sonderfall mit einem vollen gewöhnlichen Flattening: Sei z die Richtung, in der der bekannte Raum P=span(a_i⊗b_i) Dimension n hat und die andere Faktorliste unabhängig ist. Jede Neuzerlegung mit höchstens n Termen hat denselben Bildraum P. Bestimme alle reinen Räume P∩(a⊗B). Ist die Summe ihrer Dimensionen n, sind sie direkt und spannen P; jede aggregierte Matrix ist fest. Genau das prüft der schnellere Sonderfall `easy`. Kein Suchbaum. Ein gleichartiger Test gilt mit B/C vertauscht. `cert` benutzt zusätzlich eine einfache Abkürzung: Schon Direktheit der Räume a⊗B_a (oder a⊗C_a) impliziert Injektivität von Φ.

[Ü/H] Für vier ältere 4D-Fenster je Eingabe, in denen keine Gewichtsverteilung gefunden wurde, bleibt der alte Defektquotient-Test aus dem Methodenpilot erhalten; er ist im neuen Prüfer unabhängig in kürzerer Form implementiert. Sei W der bekannte Bildraum, n−dim W=e=1 oder 2, P₀ der ursprüngliche reine n-Raum. Jede reine Erweiterung P mit W⊂P und dim P≤n lässt sich mittels alter reiner Vektoren aus P₀ auf Dimension n ergänzen. Das ist möglich, weil dim(P+P₀)≥n. Schreibe W₀ als Spann aller reinen Räume in W. Im Quotienten nach W müssen die Schnittkapazitäten der Erweiterung S=P/W mit Q_a=(a⊗B+W)/W zusammen mindestens n−dim W₀ liefern: pro Farbe kann man zu den reinen Vektoren in W nur dim(S∩Q_a) neue unabhängige Vektoren hinzufügen. Für e=1 sind die Kandidaten Schnittlinien dieser vielen Q_a; für e=2 besitzt die Kandidatenebene drei nichtnullige Vektoren x,y,x+y, und die Kapazität ist deren Gesamtmultiplizität abzüglich der Zahl Farben, die alle drei enthalten. In den hier verbliebenen e=2-Fällen ist der Bedarf ≥7 und die höchste Punktmultiplizität plus 2 kleiner als der Bedarf. Deshalb muss ein Kandidatenpaar einen Punkt mit Multiplizität ≥3 und einen weiteren ≥2 haben. Diese zwei Listen werden exakt aus paarweisen Q-Schnitten gewonnen. Für jede Kandidatenebene bzw. -linie prüft der Code den tatsächlichen reinen Spann von P. Nur P₀ bleibt; seine reinen Klassen summieren sich direkt und die Projektionen des Tensors auf alle Klassen haben vollen Rang, da die ursprünglichen Gegenfaktoren je Label unabhängig sind. Damit ist auch eine kürzere Zerlegung unmöglich. Die 30 **neuen** Defekt-3/4-Reste brauchen diesen Weg nicht.

## 3. Ein konkretes Neun-Zeilen-Zertifikat [N]

Bei s0 und F=span(1,2,8,32) (Bitmasken des 3×2-Linksfaktors) liegen n=31 Terme. Ausgangsdefekte auf beiden Seiten 5 und 3. Das folgende Zertifikat benutzt nur gewöhnliche Flattenings (keine Koszul-Tests).

| U (alle Vektoren) | Gewicht | gesättigter Rang n_U | Orientierung (Bild auf) |
|---|---:|---:|---|
| 0,1,8,9 | 1 | 28 | B |
| 0,1,10,11 | 1 | 28 | B |
| 0,3,8,11 | 1 | 28 | B |
| 0,3,9,10 | 1 | 28 | B |
| 0,8,32,40 | 1 | 21 | C |
| 0,8,34,42 | 1 | 21 | C |
| 0,10,32,42 | 1 | 22 | C |
| 0,10,34,40 | 1 | 20 | C |
| 0,2,8,10,33,35,41,43 | 2 | 26 | B und C |

Die gewichtete Rangzahl ist 248=8·31. Für alle 15 Labels ist der gewichtete Preis 8 außer 8 und 10 (Preis 4, dadurch verboten). Aus den Schnittbedingungen entsteht eine lineare Φ mit 164 Spalten und Rang 164. Folglich fallen sämtliche Neuzerlegungen dieses 31er-Teiltensors außer den bekannten aggregierten Matrizen. Die alte Defekt-3-Erweiterung wird nicht einmal konstruiert. Die Varianten werden jeweils mit ihrem echten Eingang geprüft, nicht durch Annahme der Ähnlichkeit.

## 4. Sämtliche lokalen Fenster

[N] Die Unterräume sind aus {0} durch Angliedern eines Vektors außerhalb des bisherigen Raums und Deduplication erzeugt. Die Anzahlen 63, 651, 1.395, 651 für Dimension 1–4 und 63 Hyperflächen (alle Nichtnullnormalen) für Dimension 5 sind exakt. Jede 1D-Ersatzoperation liegt auch in einem 2D-Fenster. Anzahl pro Eingabe:

| Eingabe | 2D | 3D | 4D | 5D |
|---|---:|---:|---:|---:|
| s0 | 651/651 | 1395/1395 | 651/651 | 44/63 |
| s2 | 651/651 | 1395/1395 | 651/651 | 42/63 |
| s3 | 651/651 | 1395/1395 | 651/651 | 44/63 |
| s4 | 651/651 | 1395/1395 | 651/651 | 44/63 |
| s5 | 651/651 | 1395/1395 | 651/651 | 44/63 |

Die neu entworfene Methode benötigt bei s0/s3/s4/s5 für die 4D-Zeile 616 direkte Ein-Flattening-Fälle, 31 gewichtete Zertifikate, drei alte Defekt-1- und einen alten Defekt-2-Fall. Bei s2 sind es 603, 44, 2 und 2. **Alle sechs zuvor offenen Fenster je Register sind in den gewichteten Fällen enthalten.** Bei 5D sind es für s0/s3/s4/s5 36 einfache, sieben gewichtete direkt-injektive und ein gewichteter nichtdirekter, aber exakt entscheidbarer Fall; 19 bleiben offen. Bei s2 sind es 30 einfache und zwölf gewichtete; 21 offen. Die offenen 5D-Hyperflächen stehen als Normalenmasken und Termzahlen in der Referenzausgabe.

[N] Der interessante nichtdirekte Fall: F=span(1,4,8,18,32), n=39. Der gesättigte lineare Raum hat Dimension 446; Φ Rang 436. Sämtliche 2¹⁰ Listen im Kernkoset wurden auf den exakten Rangpreis geprüft. Verteilung **39:1, 41:33, 42:990**; nur die ursprüngliche Matrixliste kostet ≤39. Dasselbe unabhängig bei s0/s3/s4/s5. Ein anderer Fünferraum bei s0 hat im versuchten pinning noch Kern 600, dort keine exakte Kernaufzählung. Bei den übrigen großen Fenstern fehlen passende tragende Ranggleichheiten; ein LP-Misserfolg wird nicht als Ausschluss eines Zertifikats dieser oder einer größeren Klasse ausgegeben.

[H] Warum das lokale Suchverfahren darauf *dauerhaft* eingeschränkt ist: Ergänze jede vorgeschlagene Neuzerlegung eines Teilbestands um die unveränderten Terme desselben Fensters. Wenn alte und neue Labels zusammen einen Raum der Dimension ≤4 aufspannen, liegt die Änderung in einem der vollständig geprüften Viererfenster. Sie muss alle M_a unverändert lassen. Die Anzahl der Produkte bleibt minimal je M_a, da deren Ränge die alte Anzahl ergeben. Daher gilt dasselbe Fensterzertifikat nach einer beliebigen Folge solcher Züge weiterhin. Dies schließt insbesondere nicht nur einen Schritt des früheren Flipgraphen aus, sondern sämtliche Pfade, die niemals den gemeinsamen 4D-Labelraum überschreiten. Die Basiswechsel in einer festen Farbe sind damit nicht verboten; sie ändern bloß die aggregierte Matrix nicht.

## 5. Satz BL: beliebig viele Blöcke [H]

Sei T auf gemeinsamen Linksraum A und disjunkten Breitenblöcken gegeben:

```
B = ⊕_i B_i^raw,   C = ⊕_i C_i^raw,
T = Σ_i T_i,   T_i ∈ A⊗B_i^raw⊗C_i^raw.
```

Für ein festes Linksfenster F setze voraus, dass **dieselben** Quotienten, Gewichte und Testbüschel ein Sättigungszertifikat für jeden T_i liefern. Die n_i dürfen verschieden sein. Nach einer Permutation der Blockkoordinaten ist jedes L_j(T) blockdiagonal mit Blöcken L_j(T_i); die Ränge addieren sich. Die Gewichte bleiben dieselben und die rechte Seite ist D·Σ_i n_i. RS ergibt deshalb den entsprechenden lokalen Rangunterwert auch für Zerlegungen, die Faktoren über mehrere alte Breitenblöcke mischen.

Mehr noch: Die gesättigten Faktorräume des Gesamtfensters sind genau die direkten Summen der blockweisen Faktorräume (die Bedingungen RS3 zerfallen in Komponentengleichungen). Es bleiben potentielle Kreuzmatrizen zwischen B_i und C_k. Der direkte Summenraum im Zieltensor zerfällt nach allen **geordneten** Paaren (i,k). Damit ist Φ des Gesamtfensters genau dann injektiv, wenn für jedes geordnete Paar die Kreuzabbildung

```
⊕_a (B_{i,a} ⊗ C_{k,a}) → A⊗B_i^raw⊗C_k^raw
```

injektiv ist. Dies ist ein rein linearer Test pro Paar von *Blocktypen*, unabhängig von deren Anzahl. Für identische Blöcke reicht das eigene Direktheitszertifikat. Für gemischte Blöcke müssen auch die Kreuztests gemacht werden, nicht nur alle Diagonalen.

[N] Gemeinsame Gewichte wurden zunächst aus den Einzelzertifikaten versucht; anschließend in der Schnittmenge der tatsächlich gesättigten Tests von s0 und s2 neu gesucht. Statt die Gleichheiten getrennt aufzuzwingen, genügt im LP die summierte Rangzahl beider Blöcke: jeder Block liegt bereits unter dem durch D begrenzten Preis, also zwingt die Gleichheit der Summe jede einzelne Gleichheit. Alle fünf Varianten werden hinterher exakt geprüft, und sämtliche 25 geordneten Paarabbildungen. Die zusätzlichen gemeinsamen Zertifikate betreffen 34 weitere 4D- und 15 weitere 5D-Fenster.

| Blockfamilie, beliebige Multiplizitäten | 2D | 3D | 4D | 5D |
|---|---:|---:|---:|---:|
| s0,s3,s4,s5 gemischt | 651 | 1395 | 647/651 | 43/63 |
| alle fünf (auch s2) gemischt | 651 | 1395 | **640/651** | **40/63** |

Bei den fünf gemischten Typen sind die 640 Viererfenster 580 gemeinsame volle Flattenings und 60 gemeinsame gewichtete Zertifikate. Bei 3D sind es 1.385 und 10, bei 5D 25 und 15. Die 11 offenen gemischten Viererfenster sind genau die Spannen folgender Basislisten:

```
(1,2,8,32)   (1,2,16,32)  (1,2,20,40)
(2,4,8,32)   (2,5,8,32)   (3,12,16,32)
(3,12,20,36) (4,8,16,32)  (4,8,17,34)
(5,10,16,32) (5,10,17,34)
```

Die entsprechende Fünferliste und die vier offenen gleichmarkierten gemischten Viererfenster stehen im Prüferoutput. **Geltungsbereich:** beliebige Anzahl, Reihenfolge und Multiplizität der fünf Blöcke, gemeinsame Markierung der sechs Linkskoordinaten. Unabhängige invertierbare Rechts-/Ausgabebasiswechsel pro Block ändern das Ergebnis nicht. Nicht enthalten ist die beliebige unabhängige Umbenennung der Linkslabels pro Block, außer sie erfüllt die konkrete gemeinsame Zertifikatsbedingung. Ebenfalls nicht enthalten sind nichtdisjunkte Ausgangsblöcke, vorherige gemischte Breitenprojektionen, das volle 6D-Fenster, oder andere 79er.

[N] Literalprüfung am aus s0 und s2 zusammengesetzten 158er: 36.864 Brent-Koeffizienten, dann der gemeinsame 3D-Rest span(1,2,32), globaler Φ-Raum Dimension/Rang 219/219. Der unabhängige Kreuztest ist also nicht bloß eine Zählrelaxierung. Die Aussage für beliebig viele Blöcke folgt allerdings aus BL, nicht aus dieser Stichprobe.

## 6. Was sich ergibt und nächster Angriff

[H] Für diese Eingaben muss eine Suche, die neue aggregierte Linksmatrizen erzeugen will, mindestens eins der noch offenen größeren Fenster benutzen (bei einem Einzel-79er mindestens 5D, bei beliebig gemischten markierten Blöcken entweder eines der elf 4D-Restfenster oder ein größeres). Das ist eine viel schärfere Einschränkung als „keine Verbesserung unter einigen tausend getesteten Flips“. Insbesondere muss man die Kosten großer Nachbarschaftssuchen nicht in bereits starren Fenstern tragen.

[V] Drei nächste Hebel, nicht als neue Ergebnisse beansprucht:

* Bei den 11 gemischten Viererfenstern neue Rangtests konstruieren, nicht weitere Breitenblockzahlen testen. Zwei der versuchten gemeinsamen Zertifikate lassen noch nichtdirekte Produktblöcke; neuere Zertifikate können gerade diese Schnittdefekte angehen. Der große Rest hat kein in dieser Suche gefundenes gemeinsames Sättigungszeugnis. Die Bedingung RS2 kann auch mit nicht-konstanten Rangkosten κ_j(a) (anderen linearen Matrixbüscheln) getestet werden.
* **Transfer auf die unteren Schranken:** Für einen hypothetischen Restfall, in dem H-, Ω- oder Brent-Rangbedingungen bereits Gleichheiten liefern, zuerst die entsprechenden Produktbildräume direkt pinnen. Besonders da, wo die alten Register erst alle Faktorlisten aufbauen und anschließend Ränge testen, kann RS3 die Reihenfolge umdrehen. Ein Marker für eine gute Lean-Anwendung ist ein ganzzahliges Dualzertifikat mit wenigen Tests. Noch kein neuer Ausschluss eines der offenen allgemeinen Profile, keine höhere Steigung.
* Lean: Einmal RS1–RS3 und ST als generische endliche lineare Algebra formalisieren (Rang eines Kroneckerprodukts, Rangsubadditivität mit Gleichheitsfall, direkte Summen). Danach kleine Gewichts- und Gauß-Zertifikate statt Rang-3/4-Erweiterungs-DFS; BL benötigt zusätzlich nur Blockdiagonalität und den geordneten Kreuztest. Der 10D-Rest wäre ein separater `decide`-Kandidat. Noch keine Lean-Zeilen oder Zeitschätzung behauptet.

## 7. Prüfbarkeit

[N] `check.py` und `blocks.py` sind eigenständige exakte Positivzertifikat-Prüfer ohne SciPy, NumPy oder SymPy. Die optionalen Suchprogramme unter `generate/` benutzen LP nur zur Suche. Die gespeicherten Gewichte werden anschließend **ganzzahlig** geprüft; keine Fließkommazahl ist eine Belegvoraussetzung. Für die Rangsättigung bildet der Prüfer die Bild- und Zeilenräume der einzelnen Terme getrennt und prüft die erwartete volle Summe; für Stichproben bildet er zusätzlich das gesamte jeweilige Testmatrixprodukt wörtlich. `check.py` prüft die Eingaben, alle gemeldeten Einzel-Fenster und die 10D-Kerne, `blocks.py` die gemeinsame Fensterbedingung und alle geordneten Paar-Direktheitstests. Keine implizite Annahme, dass eine LP-Suche vollständig sei.

Gegenproben:

1. T=a⊗b⊗c+a'⊗b⊗c' ist ranggesättigt, aber nicht starr. Die alternative Zerlegung (a+a')⊗b⊗c+a'⊗b⊗(c+c') wird literal erkannt. Der 2D-Kern liefert drei Listen von Rangpreis 2 und eine von Preis 3. Somit reicht Rangsättigung allein nicht.
2. Manipuliertes Gewicht (ungültige Balance) und eine falsche Orientierung mit nicht gesättigtem Flattening werden abgewiesen.
3. Manipulierter 79er (ein Output-Bit gekippt) wird im Brent-Test verworfen.
4. Zwei individuell direkte Klassenfamilien, eine mit gemeinsamem B-Faktor und drei unabhängigen C-Faktoren, die andere umgekehrt: Der Kreuzblock mit beiden gemeinsamen Faktoren ist nicht direkt. Der Prüfer erkennt die Nichtdirektheit. Daher ist der Kreuztest in BL notwendig.

`sh run.sh` prüft SHA256SUMS, läuft mit gesetztem PYTHONSAFEPATH, schreibt die beiden vollständigen Referenzausgaben in temporäre Dateien und vergleicht byteweise. Die Referenzen enthalten keine Laufzeiten. Eigener vollständiger Replay mit `PYTHONSAFEPATH=1 sh run.sh`: 33,402 Sekunden, Rückgabecode 0, sämtliche SHA256SUMS und beide Referenzen identisch. Kein Repo-Eingriff.
