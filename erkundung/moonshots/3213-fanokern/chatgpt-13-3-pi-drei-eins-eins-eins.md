Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: das Nebentupel (1,1,1) bei π′ = 3

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Alle fünf Restzeilen, acht Breitensignaturen und 20 lokalen Modelle des Nebentupels **(1,1,1) fallen**. | hergeleitet, nachgerechnet | Unter den Eingängen des vorigen Ein-Paket-Berichts, insbesondere dessen Reduktion auf das Endregister. |
| Rang neun der Konstanten ist erzwungen; k_H = 12 wird zunächst **nicht** vorausgesetzt. | hergeleitet | Auch bei u = 1 und k_H ≥ 11. |
| Σ dim D_c = 27 oder 28; der gemeinsame Spann D^E hat Rang ≥ 27, in vier Modellen genau 28. | hergeleitet, nachgerechnet | Nach den 20 lokalen Modellen; Bildrang in der Fünfernormalform immer ≥ 21. |
| Das volle Fünferbild lässt nur vier lokale Modelle mit je 16 binären Normalformen übrig; dort ist k_H = 12. | hergeleitet, nachgerechnet | Modelle 1, 2, 5, 6 (nullbasiert). Es bleiben 64 gemeinsame Bildformen, keine gleichzeitige Faktorrealisierung. |
| Ein zusätzlicher gemeinsamer Annullator der Farbhüllen und zwei **Punktträger** schließen diese 64 Bildformen aus. | hergeleitet, nachgerechnet | 16 384 zunächst zulässige Annullatorformen, davon keine mit beiden Punktträgern; zusätzlicher gelockerter Kontrolllauf. |

## 0. Quellen und Abgrenzung

**Übernommen.** Gelesener Stand: Zweig main von `Justus42/matmul-rank-n2m` am 22.12.2026. Relative Pfade in diesem Bericht beginnen mit `erkundung/moonshots/3213-fanokern/`.

- `auftrag-chatgpt-13-3-pi-drei-eins-eins-eins.md` ganz, Blob `1d6065455afbad4b52fefffa22fc3872850fb251`.
- `chatgpt-13-3-pi-drei-nebentupel.md` ganz, Blob `44d412260c6e09fb338c5b4311feda39f5f72fd0`. Nachfolgend N3. Insbesondere §§1–3 (Ein-Paket-Klassenraum, Labelmodelle, Schlüsselkapazität), §4 und §4.1 (Keil und Rangdefekt), §6 (Auswertungsträger), §8 (Fünferbild für u=0, hier für u=1 neu aufgebaut), §9 (Rest).
- Die beiden konkreten Eingabedateien stammen aus `chatgpt-13-3-pi-drei-nebentupel/ref/final/final-1.jsonl` (Blob `9e0f4a2cbde3905ae4f8ef0066daff66684203b9`) und `chatgpt-13-3-pi-drei-nebentupel/ref/pencilout/contract-1.jsonl` (Blob `e703b638e510e776ed5f633e3615a47576551f13`). Im ZIP als `rows.jsonl` bzw. `models.jsonl`, unverändert. Die Modellnummer ist der nullbasierte Index der zweiten Datei.
- `chatgpt-13-3-pi-drei.md` §§1–2 (u≤1 und k_H≥12−u, Paarbasis) und §6 (Register); dortige Rahmenbrücke aus Fable, `erkundung/a10-a12/fable-beweisarchitektur.md` §8, Lemma D. Präzisierung der Paarzahl: `gegenlesung-paarzahl.md` §4.
- `gegenlesung-13-3-pi-vier-zaehlung.md` (Blob `8bfdafaf2b800ddc8755644b5ec0abca373b20f6`) §§1–4 und `gegenlesung-13-3-pi-vier-struktur.md` (Blob `f438007b26588198a9f4f9f9d366cf7734acfc2e`), insbesondere Teil 2 Punkte 1–2. Die Warnungen (a) und (b) aus dem Auftrag werden unten ausdrücklich behandelt.

Nur die fünf Zeilen aus dem Auftrag; keine Rechnung zu (0,0,1), (0,1,1), m=14 oder m=15. Die binären Keilnull-Ausschlüsse und die Vollständigkeit des Endregisters N3 werden hier als Eingänge benutzt, nicht neu abgearbeitet. Wohl aber werden die 20 konkreten nichtnulligen Keilräume, ihre Dimensionsbilanz und **sämtliche** im gemeinsamen Bild verwendeten Trägerzeugnisse durch ein eigenes kleines lineares System nachgerechnet (§3). Keine Repo-Änderung.

## 1. Klassenraum, Normen und die scharfe Schlüsselzahl

**Übernommen (N3 §§1–3).** A=F₂³, X=F₂¹³, E=A⊗X. Ein Produkt wird durch (p,q;x,y) bezeichnet, sein Pfad ist (p⊗x,q⊗y,(p+q)⊗(x+y)). Das volle binäre Urbild R=Π⁻¹(V) enthält den Ausgabekern τ(E), dim V=25. Die reinen Farbräume B_c sind in E als B^E direkt, dim B^E=β=22. Die 47 Basis-Y (44 Paarprodukte und das Dreierpaket) spannen Y₀. Die Paketpunkte sind P, die Paket-Rechten r_c; die ausgewählte zusätzliche Ω ist Z*=(Q₀,Q₁;z₀,z₁) mit Q₂=Q₀+Q₁, z₂=z₀+z₁. Die drei Defektbits sind (a₀,a₁,b), a₂=a₀+a₁. Es gibt 17 Ω, davon 9 inaktiv; **genau acht aktiv**. Die Klassen der 17 Ω bilden eine Basis von R/Y₀≅F₂⊕(E/E₀), wobei

    E₀=B^E ⊕ ⟨P⊗(r₀+r₁+r₂)⟩,  dim E₀=23.

Ein Klassentupel ist

    (b, q⊗x + a₁ P⊗r₀ + b Q₁⊗z₀ mod E₀).                 (1)

Für Auseinandersetzungen mit dem zweiten Summanden gilt die Paketsumme modulo E₀, nicht eine Gleichsetzung der einzelnen rohen Paket-Rechten.

**Hergeleitet.** Für eine feste Linksmatrix (p,q), p,q verschieden und ungleich null, sind die Defektbits der aktiven Basis-Ω unabhängig, weil sonst eine nichtleere Nullsumme ein inaktives einfaches Produkt derselben Linksmatrix liefert und die maximale Inaktivenzahl erhöht (N3 §3, analog Zählgegenlesung §3). In allen 20 Modellen ist die Summe der lokalen Schlüsselränge genau acht. Deshalb erreicht die wirkliche Wahl diese Kapazität an **jeder** Linksmatrix. Jeder in der übergebenen Maske zulässige Nichtnullschlüssel kann dort durch eine binäre Summe wirklicher aktiver Ω derselben Linksmatrix realisiert werden. Die Summe ist weiterhin ein einziges einfaches Produkt, und ihr Label ist nicht null. Das ist der Grund dafür, dass im folgenden über **alle** acht oder neun zulässigen Schlüssel Existenzaussagen verlangt werden dürfen, nicht nur über eine noch zu wählende Teilmenge. Es bedeutet nicht, dass die neun Schlüssel neun unabhängige aktive Ω sind. Die Klasse b=1 mit (p,q,a₀,a₁,b)=(1,2,0,0,1) ist die wirkliche ausgewählte Zusatz-Ω und immer im Schlüsselregister enthalten.

**Nachgerechnet.** Von 20 Modellen haben zehn acht, zehn neun zulässige Schlüssel; bei neun Schlüsseln liegt an genau einer Linksmatrix ein lokaler Dreier von Rang zwei. Die erlaubten Schlüssel werden aus M_c[l] vollständig neu aufgezählt (prepare.py); die Kapazität ist in jedem Modell acht.

## 2. Warnung (b): Konstantenrang neun, k_H nicht vorausgesetzt

**Übernommen (N3 §4; π-drei §1, Lemma D).** Im generischen Körper F=F₂(z) ist dim H_v=4, k_H≥11. Die drei gewichteten Keile summieren sich zu null. Der skalare binäre Keilraum N ist in den 20 Modellen eindimensional und nicht null, mit einem Erzeuger (s,t₀,t₁,t₂=t₀+t₁). Für ein tatsächliches Farbprodukt am Punkt L mit Label a_c,b hat der Keil die Normale a_c s+b t_c, mit dem Gewicht ε_c=(1,z,1+z)_c nach derselben gemeinsamen Normalisierung wie in N3. Für reine Pfade sind alle Keile null.

**Hergeleitet.** Weil N eindimensional ist, ist der Annullator des gemeinsamen nichtnulligen Koeffizientenfunktionals auf H_v durch binäre Gleichungen gegeben: Er tötet die Keile der reinen und sechs ausgezeichneten Generatoren einzeln. Er hat Dimension drei. Wähle eine binäre Basis h₁,h₂,h₃. Die binär lineare Abbildung auf die Rohkeile hat nach Körpererweiterung dasselbe Bild; aus einem gewünschten Bild w₀+z w₁ folgt durch Quotientieren nach diesem Bildraum, dass w₀ und w₁ selbst binär hebbar sind. Wähle deshalb zwei binäre Abbildungen φ₀,φ₁, deren Rohkeile die beiden Koeffizienten der gewichteten Vorgabe liefern. Zusammen mit h_i ist φ₀+zφ₁ eine F-Basis von H_v. Alle Konstanten sind an jedem wirklichen Pfadendpunkt ausgerichtet. Ihr gemeinsamer Rang ist wenigstens 8, da Weglassen eines A-wertigen Generators höchstens drei Dimensionen kostet.

**Hergeleitet (Ausschluss der Kodimension eins, N3 §4.1 nochmals im hier benötigten Fall).** Angenommen, das gemeinsame Bild I_C⊂A⊗M der drei Konstanten, dim M=3, hätte Rang 8. Sei L≠0 ein Annullator von I_C. Die alternierende Abbildung A⊗I_C→Λ²A⊗M ist surjektiv. Andernfalls liefert ein nichtnulliges Funktional auf dem Ziel eine lineare Abbildung von A in I_C^⊥, also von Rang höchstens eins; ein nichtnulliger Skalarschnitt in M wäre eine alternierende Form positiven, geraden Ranges ≤1. Das ist unmöglich.

Die gemeinsame Ausrichtung erzwingt auf jeder Ω mit p,q unabhängig

    C(x)=p⊗α,  C(y)=q⊗α,  C(x+y)=(p+q)⊗α.

Daher ist ihre Kreuzblocknormale (p∧q)⊗α. Y liefern null zur alternierenden Ausgabe (auch wenn die Nullfarbe die erste ist: die beiden übrigen rechten Werte sind ausgerichtet, also ihre Summe ebenfalls). Wegen L(p⊗α)=L(q⊗α)=0 liegt das Funktional L(α)∈A* auf der Geraden der Normalen p∧q. Unter id⊗L werden somit sämtliche Ω-Normalen symmetrische Tensoren in A*⊗A*. Die vollständige Ausgabe verlangt jedoch nach der Surjektivität der alternierenden Abbildung ganz A*⊗im(L), einschließlich eines nichtsymmetrischen Tensors. Widerspruch.

Also hat C Rang **neun**. Ihr rechter Kern K_C hat Dimension vier. Dies setzt k_H=12 nicht voraus. Schreibe

    Z = {(φ₀(v), φ₁(v)): v∈K_C} ≤ A⊕A,   d=dim Z.

Weil k_H≥11, hat der Stift (z₀,z₁)↦z₀+z z₁ generisch Rang **mindestens zwei**, nicht notwendigerweise drei. Es gilt 2≤d≤4. Erst nach der Rechnung weiter unten ist für die verbleibenden Bildformen generischer Rang drei und folglich k_H=12 erzwungen.

## 3. Gemeinsames Fünferbild; Warnung (a)

**Hergeleitet.** Definiere die binäre gemeinsame Auswertung J=(C,φ₀,φ₁). Ihr Bild I hat Dimension n=9+d, der Kern Dimension k=13−n. Wähle Koordinaten bezüglich der drei konstanten Zielkopien von A. Dann ist I der Graph modulo Z:

    I = {(v₁,v₂,v₃, F₁(v₁)+F₂(v₂)+F₃(v₃)+z′)
         : vᵢ∈A, z′∈Z},
    F_i : A → (A⊕A)/Z.

Ein beliebiger fester linearer Lift der F_i ist zulässig. Hinzufügen von h_i zu φ₀ oder φ₁ verändert F_i modulo den beiden Abbildungen p↦(p,0), p↦(0,p) (jeweils modulo Z). Das ist eine Eichfreiheit: kein Rohkeil und kein Z ändert sich. Ein beliebiger GL₃-Basiswechsel der Konstanten mischt die drei F_i in diesem Quotientenraum. Daher genügt die RREF-Basis **jedes** Teilraums von Dimension 0 bis 3 des normalisierten Abbildungsraums, aufgefüllt mit Nullen zu drei Abbildungen. Es wird keine bloße Permutationssymmetrie benötigt und keine Form ausgelassen. Der Prüfer benutzt für jeden Z eine lineare Ergänzung zu den beiden Eichen, auch wenn ihre Bilder abhängig sind. Er zählt alle RREF-Basen über die Pivotpositionen und alle freien Bits unter den Pivots auf.

**Hergeleitet.** Die aus N3 §6 übernommenen Trägerzeugnisse (dort `carrier.py`) forcieren einen Teilraum Z₀⊆Z von Dimension zwei. Hier nicht nur aus der gespeicherten Rangzahl übernommen: Die unabhängige Kontrolle `verify_inputs.py` bestimmt N aus den tatsächlichen Labelmasken neu. Sie rekonstruiert für jede Farbe und jeden möglichen Rollenplatz (L,a) die formale Auswertung h(u_(L,a))=L σ_(L,a), und für die t neuen Rechtsrichtungen freie drei Koordinaten. Alle Rollen, die die Masken erhalten, stehen im Modell; fehlende wirkliche Rollen haben Summe null. Die Generator-Rohkeile liefern das binäre Gleichungssystem mit einer zusätzlichen ε-Koordinate. Für jeden gespeicherten Träger (u,rep) kontrolliert das Programm, dass jede der drei Koordinaten von h(rep)−εu im Zeilenspann der Gleichungen liegt. Das ist eine Kontrolle an **allen** Lösungen, nicht an einer Probe der Rollenbelegungen. Die Prüfung umfasst die 20 Modelltypen und alle ihre Farben. Sie bestätigt auch, dass ε nicht schon durch die Gleichungen null wird. Wegen der beiden binären moving-Koeffizienten hat der so erhaltene Träger Bild (ε_c(u)) im gemeinsamen Viererkern.

**Nachgerechnet.** Alle 20 Keilräume sind genau {0,N[1]}. Die Träger haben in jedem Modell den im Eingang gespeicherten gemeinsamen Rang zwei. Alle U⊆A² der Dimension 2,3,4, die Z₀ enthalten, werden durch sukzessive Adjungierung eines beliebigen 6-Bit-Vektors erzeugt und über binäre RREF dedupliziert. An den 2×2-Minoren in F₂[z] wird generischer Stiftrang ≥2 geprüft. Das ist hinreichend und notwendig, weil ein Paar von Basisvektoren genau dann generisch unabhängig ist, wenn mindestens ein Minorpolynom nicht null ist. Nach Zusammenführung gleicher Z über die Modellnummern entstehen 10, 541, 4729 verschiedene Z bei d=2,3,4.

**Hergeleitet (die Rangfrage (a)).** Sei D^E=Σ_c D_c als äußerer Farbhüllenspann in E (nicht die formale direkte Summe). Schreibe d_c=1+[e_c=2] für den lokalen Labelrang. Die formale Dimensionssumme ist

    Σ_c dim D_c = 22 + Σ_c d_c.

Sie ist also 27 oder 28. Direktheit wird nicht vorausgesetzt. Auf D^E wirkt der binäre Doppelkeil der moving-Koeffizienten mit den sechs Generatorwerten

    ε_c(s), ε_c(t_c),
    ε₀(v)=(v,0), ε₁(v)=(0,v), ε₂(v)=(v,v) in A*⊕A*.

E₀ liegt im Kern, denn die reinen Keile verschwinden und die drei Paketkeile summieren sich roh zu null. Es folgt

    dim D^E ≥ 23 + rank₂ {ε_c(s), ε_c(t_c): c=0,1,2} =: L_D.    (2)

**Nachgerechnet.**

| L_D | Σ dim D_c | Modelle |
|---:|---:|---:|
| 27 | 27 | 6 |
| 27 | 28 | 10 |
| 28 | 28 | 4 |

Beim Schnitt nach ker J darf D^E höchstens 3k Dimensionen verlieren. Sein gemeinsamer Bildrang ist also mindestens **L_D−3k ≥ 21**, auch bei d=2 und k_H=11. Für d=3 ist die Schranke ≥24, für d=4 ≥27. Das ist der verlangte Rangbefund (a). Der alte gelockerte U-Test selbst wird nicht benutzt: Das gemeinsame Ein-Paket-Bild ist eine andere Normalform, insbesondere ist hier eine gewählte gemeinsame Zusatz-Ω und nicht ein zweites Paket vorhanden.

## 4. Fünfer-Volltest

**Hergeleitet.** Arbeite nun im jeweiligen I. Ein reiner Farbendpunkt P⊗x erfüllt J(x)=P⊗η, η∈F₂⁵, mit gemeinsamen Konstanten und moving-Koeffizienten. Für einen aktiven Schlüssel (p,q,a₀,a₁,b) haben die drei konstanten Werte die gemeinsame α∈F₂³. Die zwei moving-Werte x_m,y_m∈A² werden durch die drei Keilgleichungen begrenzt:

    p∧x_m = ε₀(a₀s+bt₀),
    q∧y_m = ε₁(a₁s+bt₁),
    (p+q)∧(x_m+y_m) = ε₂((a₀+a₁)s+bt₂).

Die zwei rechten Bildwerte müssen in I liegen; der dritte liegt dann automatisch darin. Der Code zählt die 64 möglichen x_m und y_m, danach alle acht α. Insbesondere hält er beide rechten Werte derselben Ω zusammen. Für jeden Schlüssel des Modells wird wenigstens eine Realisierung verlangt (§1).

Für inaktive Schlüssel ist α zusammen mit den zwei moving-Skalaren eine einzige Größe η∈F₂⁵. Setze

    A_η={p∈A : p⊗η∈I}.

Nur wenn dim A_η≥2, können inaktive Ω dieses η vorkommen. Für alle solchen η und Punkte bzw. Geraden in A_η sammle drei Spanne:

- IN: rechte Werte p⊗η;
- IP: reine Endpunkttensoren p⊗(p⊗η);
- IC: dieselben reinen Endpunkttensoren und alle Kreuzblöcke q⊗(p⊗η).

Eine Orientierung je ungeordnetem Paar genügt für IC, denn die Differenz der vertauschten Kreuzblöcke ist die Summe der drei reinen Tensoren an p,q,p+q. Im wirklichen System hat der Inaktivenspann rechts Rang j und der reine Endpunktspann Rang D_in. Die neun inaktiven Kreuzklassen sind modulo E₀ unabhängig. Also beträgt der Rang ihrer Kreuzblöcke **zusammen mit** den inaktiven reinen Endpunkten D_in+9. Die folgenden drei notwendigen Ungleichungen werden daher an **derselben** Bildform getestet:

    rank IN+k ≥ 12,
    rank IP+3k ≥ 21,
    rank IC+3k ≥ 30.                                        (3)

Wir benutzen die kleinere der beiden erforderlichen Budgets (j,D_in)=(12,21),(13,22). Das lässt auch alle realen Dreizehnerzeilen zu. Dass die tatsächlichen neun und nicht sämtliche möglichen inaktiven Ω gewählt werden müssen, wird in (3) absichtlich gelockert.

Im selben Bild wird der großzügige Spann aller reinen und ausgezeichneten Farbwerte (unter den konkreten Labelmasken) gebildet. Er muss Rang mindestens L_D−3k besitzen. Der Spann daraus, aus IC und aus allen zulässigen aktiven Kreuzwerten muss ganz A⊗I, also Rang 3n erreichen, denn jede tatsächliche Y-Kreuzausgabe liegt im Farbhüllenspann. Auch hier sind mehrere Kandidaten pro Schlüssel erlaubt; kein Negativ aus einer Beschränkung auf einzelne willkürliche Kandidaten.

**Hergeleitet.** Schreibe Ψ:A⊗I→(Λ² A)^5 für den gemeinsamen binären Keil. Er tötet E₀. Die Norm einer Klassenvariable (1) lautet nach einer einzigen linearen Scherung mit der **wirklichen** Zusatz-Ω

    (b, Ψ(q⊗J(x)) + a₁ ε₀(s) in der moving-Komponente).       (4)

Die Scherung streicht den festen Summanden b Ψ(Q₁⊗J(z₀)); sie ist invertierbar und wählt keinen neuen z₀ für verschiedene Schlüssel. Für a₁ P⊗r₀ ist die Norm fest ε₀(s). Über den 17 Ω muss die Norm-/b-Ausgabe Rang mindestens 1+rank Ψ(A⊗I) erreichen, denn (1) ist ein vollständiger Klassenraum. Der Test nimmt den Spann aller in (4) möglichen Werte (als Obermenge des wirklichen Spanns). Das koppelt den gemeinsamen Normalenspann der vier H-Abbildungen **mit** der Inaktivensumme im selben Fünferbild, nicht über getrennt gewählte Rangmaxima.

**Nachgerechnet.** `prepare.py` und `test.cpp`, Zählung je (Modell, Z, normalisierter Abbildungsraum):

| d | Normalformen | Schlüssel möglich | IN | IP | IC | Farbhüllen | volle Kreuzspanne | Norm + b |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 65 229 900 | 1 202 226 | 2 856 | 2 856 | 104 | 104 | 6 | 0 |
| 3 | 8 982 690 | 5 708 170 | 241 436 | 80 642 | 14 315 | 14 315 | 80 | 0 |
| 4 | 480 948 | 387 504 | 249 290 | 173 826 | 130 274 | 31 348 | 1 202 | 64 |

Jede Zahl benutzt nur Kandidaten der vorherigen Spalte. Die 64 vollständigen **Bildformdaten** (Z-Basis, F_i-Basis, Budget und Normränge) stehen als `witness`-Zeilen in `ref/test4.txt`.

Bei allen gilt d=4, F₁=F₂=F₃=0 in der angegebenen Eiche, also I=A³⊕Z und ker J=0. Die vier Modellnummern sind 1,2,5,6 mit je 16 Z. In `verify_inputs.py` wird unabhängig anhand der Koeffizienten der 3×3-Determinanten der generische Stiftrang drei für alle 64 Z nachgerechnet. Somit gilt **erst hier** k_H=12.

## 5. Der neue Hebel: Annullator plus notwendige Punktträger

### 5.1 Der fehlende Normalenkanal

**Hergeleitet.** In den vier Modelltypen haben die drei D_c Dimensionen (8,10,10) und die sechs beweglichen Keile Rang fünf. Nach (2) gilt dim D^E=28; dies erreicht die Dimensionssumme. In I=A³⊕Z hat der gesamte Fünfer-Keil Ψ Rang 15, sein Kern daher Dimension 39−15=24. Der Spann der reinen ausgerichteten Tensoren ist mit 24 Dimensionen genau ker Ψ. Der Code `verify_inputs.py` rechnet diese beiden Ränge für alle 64 Z unabhängig aus den Tensoren nach.

Es gilt D^E∩ker Ψ=E₀: Die Konstantenkeile sind null auf D^E, der moving-Keil dort hat Rang fünf, und E₀ mit seinen 23 Dimensionen liegt im Kern. Damit existiert ein binäres lineares Funktional

    f:E→F₂,       f(D^E)=0,       f|ker Ψ ≠ 0.              (5)

Begründung: Wähle irgendein Element von ker Ψ außerhalb D^E. In E/D^E ist seine Klasse nicht null; wähle ein lineares Funktional, das dort den Wert eins hat. (5) impliziert, dass (Ψ,f) Rang 16 und Kern E₀ hat. Aus (1) folgt, dass

    (b, Ψ(q⊗x)+a₁ ε₀(s), f(q⊗x))                          (6)

über die 17 Ω den vollen Rang **17** erreichen muss. In (6) wurden die b-maligen Beiträge von Q₁⊗z₀ durch dieselbe Scherung wie (4) in beiden Komponenten gestrichen. Der a₁-Beitrag zu f verschwindet, weil P⊗r₀∈D^E.

Das Funktional ist nicht bloß ein beliebiges zusätzliches Gewicht: Es muss auf **allen** tatsächlichen Farbendpunkten null sein, gleichzeitig in allen drei Farben. Dies gilt auch für die aus Kapazitätsgleichheit hergeleiteten Schlüsselprodukte. Insbesondere müssen bei jedem inaktiven oder aktiven (p,q;x,y) die drei Werte f(p⊗x), f(q⊗y), f((p+q)⊗(x+y)) null sein.

### 5.2 Die beiden Punktträger

**Nachgerechnet.** In den vier Modellen ist P=1, (Q₀,Q₁,Q₂)=(1,2,3), e_c=2 in allen drei Farben, t=2 in Farbe 0, t=0 in Farben 1 und 2. In jeder der beiden t=0-Farben haben die möglichen reinen Rollenplätze genau die folgende Gestalt:

    (L,0) für alle sieben L;
    (P,1), (Q_c,2), (U_c,3), U_c∉⟨P,Q_c⟩.

Hier sind 1,2,3 die Rollenbits für r_c,z_c. Es folgen für diese Farben

    r_c = a_c + v_c, a_c ∈ W_(P,c),
    z_c = b_c + v_c, b_c ∈ W_(Q_c,c),
    v_c ∈ W_(U_c,c),

wobei W_(L,c) der reine Rechtsspann am Punkt L in Farbe c ist. Keine neue Rechtsrichtung kommt hinzu (t=0). Die drei nichtnulligen Normalen erfüllen s=P∧U_c und t_c=Q_c∧U_c. Die Masken, Rollen und diese beiden Gleichheiten werden von `verify_inputs.py` direkt kontrolliert.

**Hergeleitet.** Für jede Konstante h_i liefern die zwei Keilgleichungen P∧h_i(v_c)=Q_c∧h_i(v_c)=0, also h_i(v_c)=0. Für die beiden moving-Koeffizienten liefern dieselben Gleichungen nach dem Koeffizientenvergleich

    P∧φ_j(v_c) = ε_(c,j) P∧U_c,
    Q_c∧φ_j(v_c) = ε_(c,j) Q_c∧U_c.

P und Q_c sind unabhängig, daher φ_j(v_c)=ε_(c,j) U_c. Da J hier injektiv ist, bestimmt dies den ganzen rechten Wert:

    J(v_c) = (0,0,0, ε_c(U_c)),
    U_c ⊗ J(v_c) ∈ B_c^E ⊆ D^E.                           (7)

Wichtig: (7) liegt im **reinen Tensorraum am Punkt U_c**, nicht bloß v_c im gesamten rechten Farbspann. Es ist genau diese stärkere Information, die (5) erzwingt. Die beiden Werte von f in (7) müssen beide null sein.

| Modell | U₁ | (φ₀,φ₁)(v₁) als 6-Bit-Wert | U₂ | (φ₀,φ₁)(v₂) |
|---:|---:|---:|---:|---:|
| 1 | 4 | 32 | 5 | 45 |
| 2 | 5 | 40 | 4 | 36 |
| 5 | 6 | 48 | 7 | 63 |
| 6 | 7 | 56 | 6 | 54 |

Die Punktwerte nutzen die Basis 1,2,4 von A; Keile werden über die Dualnormalen identifiziert. Ein 6-Bit-Wert v kodiert (v mod 8, ⌊v/8⌋).

### 5.3 Vollständige Normalisierung für f und abschließender gemeinsamer Test

**Hergeleitet.** Da I=A³⊕Z, besteht ein Funktional f auf A⊗I aus drei Bilinearformen auf A⊗A und einer beliebigen Form auf A⊗Z (12 Bit). Jede der drei Bilinearformen kann durch Addition eines Konstantenkeils zu einer oberen Dreiecksmatrix gemacht werden: Die Differenz zweier Bilinearformen mit derselben quadratischen Funktion auf der Diagonalen ist alternierend und damit eine lineare Kombination der drei entsprechenden Keilkomponenten. Solche Additionen lassen (5) und (7) unberührt, weil alle konstanten Keile auf D^E verschwinden. Der Rang von (6) bleibt durch eine Zeilenoperation unverändert. Es genügen daher drei quadratische Formen mit je sechs Bits. Unter GL₃ auf den Konstanten kann ihre Dreierfamilie durch eine Basis ihres Spanns ersetzt werden, aufgefüllt bis drei mit Nullformen. Das verändert weder Z (die moving-Werte sitzen im Konstantenkern) noch die Labelmasken, die Inaktivengrößen oder die Punktträger. Auf die 6-Bit-Koeffizientenräume wird wieder derselbe vollständige RREF-Algorithmus angewandt.

Es gibt genau 1+63+651+1395=2110 Teilräume von Dimension ≤3 in F₂⁶. Diese werden mit allen 4096 Formen auf A⊗Z kombiniert. Ausgeschlossen werden die f, welche auf dem reinen Spann (also ker Ψ) null sind. Das kann direkt an den ausgerichteten Punktvektoren entschieden werden; eine nichtnullige konstante Quadrik ist auf mindestens einem binären Punkt nicht null. Es bleiben je Z 8 642 496 Kandidaten.

**Hergeleitet.** Für jede Form f:
1. Teste alle wirklichen aktiven Schlüssel, jetzt mit der gemeinsamen Zusatzforderung f=0 an allen drei Farbendpunkten. Keine getrennte Wahl der moving-Werte für verschiedene Tests.
2. Erzeuge IN, IP, IC nur aus inaktiven Ω mit f=0 an **allen drei** Endpunkten. Im Gegensatz zu §4 ist die Menge der Punkte, an denen f(p⊗(p⊗η))=0 gilt, möglicherweise keine Ebene. Daher testet der Code ausdrücklich p,q,p+q. Wieder gelten die drei gemeinsamen Budgets (3), jetzt k=0.
3. Der großzügige Farbhüllenspann mit Labelmasken und f=0 muss mindestens 28 Dimensionen besitzen.
4. Über allen verbleibenden inaktiven und aktiven Schlüsselwerten muss der gemeinsame Spann (6) Rang 17 haben.
5. Beide konkreten Punktträger (7) müssen von f getötet werden.

Der Test ist eine Obermenge der wirklichen Belegungen. Er wählt nicht tatsächlich zwei volle Farbmodelle, sondern prüft nur notwendige gemeinsame Bedingungen; insbesondere erlaubt er sämtliche Kandidaten je Schlüssel und sämtliche inaktiven Ω. Eine Form, die fällt, kann keine wirkliche Konfiguration tragen. Die Zusatz-Ω steckt in der festen Klasse b, ihre feste Kreuzkorrektur ist in der gemeinsamen Scherung beseitigt und wird nicht je Kandidat unterschiedlich eingesetzt.

**Nachgerechnet.** `hyper.cpp`; alle 64 Z mit den zugehörigen Modellnummern, **alle** normalisierten f:

| Schritt | Anzahl |
|---|---:|
| f nicht null auf ker Ψ | 553 119 744 |
| gemeinsamer Schlüsseltest | 46 828 928 |
| IN | 4 344 448 |
| IP | 1 604 096 |
| IC | 893 952 |
| Farbhüllenspann ≥28 | 601 600 |
| Normal-/f-/b-Spann ≥17 | 16 384 |
| zwei Punktträger zugleich im Kern von f | **0** |

In jeder der 64 Formen überleben ohne (7) 256 Funktionale den Rang-17-Test. Keine davon tötet beide Punktträger. Damit fällt der gemeinsame Rest nicht allein über eine zusätzliche freie Normalenbedingung, sondern wirklich über die verknüpfte lokale Rollenstruktur. Insbesondere kann keine Konfiguration alle Tests bestehen.

**Zusatzkontrolle, nachgerechnet.** Es gibt einen zweiten Lauf mit vorgezogenem Punktträgerfilter. Er lässt die ganze Forderung an den Farbhüllenspann in Schritt 3 weg. Die folgende Rechnung ist damit sogar eine Lockerung der übrigen Bedingungen, und sie endet noch immer bereits an (6):

| Schritt | Anzahl |
|---|---:|
| f nicht null auf ker Ψ und beide Punktträger null | 138 276 864 |
| Schlüsseltest | 16 199 040 |
| IN | 2 123 776 |
| IP | 919 936 |
| IC | 587 392 |
| Normal-/f-/b-Spann ≥17 (ohne Farbhüllenfilter) | **0** |

Dies ist derselbe vollständige f-Normalformenraum, kein probabilistischer Filter. Der zweite Lauf benutzt die entscheidenden Punktträger sofort und nicht erst nach ihrem Rangvergleich. Beide Rechnungen stehen als Referenzdateien im ZIP.

## 6. Endregister

**Nachgerechnet.** Die nach dem Fünfertest verbliebenen 64 Bildformen in vier lokalen Modellen fallen im f-Test. Damit lautet das Register für das **beauftragte** Nebentupel:

| u | κ₀ | j | r (sortiert) | D_in | Signaturen vorher | Signaturen danach |
|---:|---:|---:|---|---:|---:|---:|
| 1 | 9 | 12 | (5,8,8) | 21 | 1 | 0 |
| 1 | 9 | 12 | (6,7,8) | 21 | 2 | 0 |
| 1 | 9 | 12 | (7,7,7) | 21 | 3 | 0 |
| 1 | 9 | 13 | (6,8,8) | 22 | 1 | 0 |
| 1 | 9 | 13 | (7,7,8) | 22 | 1 | 0 |

`ref/rest.jsonl` ist leer. Keine Aussage zu den anderen beiden Nebentupeln. Keine binäre Faktorliste der Länge 64 gefunden. Der Schluss gilt relativ zur vollständigen Eingangsreduktion N3 auf diese Zeilen.

**Vermutet (Methodentransfer, nicht in diesem Auftrag gerechnet).** Der Annullator-Hebel ist allgemein dann eine Option, wenn ein gemeinsames Evaluationsbild die Dimension von D^E∩ker Ψ knapp unter dim ker Ψ hält und lokale Labelrelationen bestimmte **reine Tensoren** in D^E erzwingen. Er benötigt nicht, dass die beiden Punktträger bloß voneinander unabhängig oder der ganze Rechtsspann voll ist. Ausschlaggebend ist ihre Aufnahme in den Kern *desselben* zusätzlichen Ausgabe-Funktionals. Bei einem anderen Nebentupel sind die Klassenformel, die Dimension der Keilkerne und die Rangbilanz des zusätzlichen Funktionals jeweils neu zu prüfen.

## 7. Prüfpaket

**Nachgerechnet.** Eingabe, Programme, Referenzausgaben und Startskript liegen im ZIP. Python 3 (Standardbibliothek), Bash und C++17; alle Rechnungen sind exakte F₂-Lineare Algebra bzw. endliche Bitaufzählung. `run.sh` benutzt ein temporäres Verzeichnis; kein Zugriff auf das Repo beim Lauf. Die unabhängige Kontrolle der Träger in `verify_inputs.py` verwendet eine andere Darstellung als `carrier.py` des Eingangs. Für die große Formaufzählung gibt es den zweiten, gelockerten Ranglauf aus §5.3. Die Programme verwenden keine Zufallsfilter und keine externen Solver. Die Referenzdateien werden byteweise am Ende verglichen.

Voller Vergleichslauf: `PYTHONSAFEPATH=1 ./run.sh`, **43,393 Sekunden** Wandzeit (einschließlich C++-Kompilierung, vier parallele Modellgruppen), Exitcode 0. Die 17 Referenzausgaben stimmen byteweise. `check.log` enthält den vollständigen Lauf.
