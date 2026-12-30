Außerhalb der Stufen, ungeprüft, kein Status.

# Teil XIV – ein gemeinsamer skalarer Quotientenrangpreis schließt R13

| Satz / Ergebnis | Voraussetzungen | Geltungsbereich | Belegart und offene Teile |
|---|---|---|---|
| **S14 (skalarer Quotientenrangpreis):** ein gemeinsamer 6er-Orientierungssatz für die drei Farben | R13, Q/OST, G11/N12, η(μ)=0; echte gemeinsame Inaktive | dimensionsunabhängiger Koeffizientenraum mit Rang-eins-Normale und J als Hyperebene | H; N an 79er für den abstrakten Projektionsrang; R13-Anwendung separat |
| **S14a (Einpunkt-Widerspruch):** niedrige Farbe erzwingt einzige e-positive Stelle Q; hohe Farbe benötigt am selben Q Rang zwei und hat nur eins | beide Farben σ=0; exakte skalare Stützen wie §2 | die gesamte gleichnullfarbige Familie (64 Zeilen, acht Formen) | H/N, abhängig von Eingängen XI–XIII; keine Fallbäume |
| S14b: gemeinsame skalare Rangbedingung auf allen drei Farben, einschließlich unsichtbarer Y-Bits | S14, verschiedene Nullfarben | die zehn Zeilen der Form 231 | H/N; acht fallen, zwei besitzen je genau ein skalares Muster |
| **J14: zwei verbleibende gekoppelte J-Ergänzungen fallen** | S14b, Br13/C13/J13, S12 und geerbte Optionsbedingungen | 51 Dreierkoeffizientenbahnen je Muster; fünf nicht am Ursprung verworfen, je 285 weitere Knoten, kein Deckel | N; weaker Modus 31 als Gegenrechnung, vollständige Kartenäquivarianz geprüft |
| **R13-Rest leer: 9→0 Formen, 74→0 Budgetzeilen** | (IH_m) und die gesamte geerbte Kette, besonders XI–XIII | der im Auftrag bezeichnete H6-Zweig, keine neuen Profile | behauptet, Rechnung geprüft; XI–XIII und diese Lieferung fremd gegenzulesen |
| Allgemeiner Ausschluss jeder Rang-eins-Normale ohne die übernommenen H6-/Labelbedingungen | fehlt | beliebige Algorithmen | vermutet; nicht behauptet |

**Urteil.** Alle 74 geerbten R13-Zeilen fallen. Nicht durch Vergrößerung der Bäume: **64 scheitern einheitlich an einer einzelnen skalaren Rangrichtung**, die die drei Farben gemeinsam belegen müssten. Weitere acht scheitern an demselben Quotientenrangpreis mit höchstens sechs Inaktivorientierungen. Nur zwei tatsächlich unterschiedliche skalare Restmuster verlangen einen kleinen J-Lift; beide sind vollständig negativ, auch unter einem schwächeren Filtersatz und ohne jeden Deckeltreffer. Kein vollständiger Koeffizientenzeuge gefunden.

Lesestand: [6ff6ebea2b1f3b5fb835b78139c103f78c295ecc](https://github.com/Justus42/matmul-rank-n2m/commit/6ff6ebea2b1f3b5fb835b78139c103f78c295ecc), laut main-Pfadhistorie der erste Commit mit [Auftrag XIV](https://github.com/Justus42/matmul-rank-n2m/blob/6ff6ebea2b1f3b5fb835b78139c103f78c295ecc/erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-vierzehn.md). Nur gelesen, keine Änderung am Repo. H/N/Ü/V = hergeleitet/nachgerechnet/übernommen/vermutet. Kein Lean-Lauf.

## 0. Eingänge [Ü/N]

Rahmen und Notation wie [Teil XIII](https://github.com/Justus42/matmul-rank-n2m/blob/6ff6ebea2b1f3b5fb835b78139c103f78c295ecc/erkundung/char2-allgemein/chatgpt-f2-x-drei-dreizehn.md) §0: A=F₂³, C=F₂⁵, dim U=14, π:X→U injektiv, β=25, dim V=27, 17 Ω, zwei Y, ρ′=0, κ₀=10/11, (dΩ,qΩ)=(1,1). (IH_m), E8, PR⁺, CQ8, B10/GL10, T11/G11, Q, OST Satz 1′, N12/S12, Br12, Br13/C13/J13/K13 sind die übernommenen Eingänge. R₂(14) ist **kein** Eingang. Die 74 Restkarten und die Einschränkung k₂=0, dim J=4 hängen insbesondere an XI, XII und XIII. Diese werden hier nicht als schon fremd gegengelesen behandelt.

Aus Teil XIII R13:

    U=(A⊗J) ⊕ (L₀⊗⟨e⟩), dim J=4, dim L₀=2,
    J=ker η, L₀=ker α, η(e)=1,
    M_P=C bei P∈L₀∖{0}, M_P=J sonst.

H_{cP} ist der tatsächliche reine Koeffizientenraum in Farbe c am Fano-Punkt P. F_{cP}(u)⊆H_{cP} sind die durch die gemeinsame affine G11-Karte erzwungenen Erzeuger, B_{c,a,P}(u) deren lokale aktive Kreuzfunktionen (a=1,…,ne). Die Relationselemente μ_{cP}(u) sind 0 außerhalb der Relation und liegen in H_{cP}. Sei j_c die Zahl unsichtbarer Referenzbits, σ_c=2β_c−3g_c+3t_c+j_c−17.

[N] Eingangsübernahme: aus gepinntem XIII-Prüfer SHA256SUMS, cards.sha256 und ref/summary13.txt bezogen. Kontrolle der Hashketten und aller 74 tatsächlich verwendeten Karten; die Eingangsmenge ist exakt die Restliste XIII. Die lokalen Kopien von XIII-Quelltext xiii.cpp, Hilfsprogrammen und tatsächlichem 79er stimmen mit den gepinnten Hashes überein. Kein neues Profilregister.

## 1. S14 – gemeinsamer skalarer Rangpreis [H]

### 1.1 Projektion, die alle drei Farben zugleich beschränkt

Die zentrale Beobachtung: Wir müssen die vier freien J-Koeffizientendimensionen zunächst gar nicht untersuchen. Für P∈L₀∖{0} ist

    ε_{cP} = dim η(H_{cP}) ∈ {0,1}.

Für alle vier Fano-Punkte außerhalb L₀ gilt ε_{cP}=0, da H_{cP}⊆M_P=J. Schreibe E_c={P:ε_{cP}=1}. Wo eine Relation μ benutzt wird, ist **η(μ_{cP})=0** vorauszusetzen. Dies gilt auf sämtlichen 74 Karten identisch als affine Funktion (N, §3). Deshalb steigt η zu H_{cP}/⟨μ_{cP}⟩ ab. Für P∈E_c ist die dadurch induzierte Abbildung

    (A/⟨P⟩)⊗(H_{cP}/⟨μ_{cP}⟩) → A/⟨P⟩

surjektiv, für P∉E_c wählen wir den Nullquotienten.

Q/OST liefern einen 17-dimensionalen Klassenraum in

    (A⊗Ŵ_c)/B_c ⊕ F₂^{j_c}

von Kodimension σ_c. Aus G11/N12 (Relationsblock und transversales Komplement werden verworfen) folgt die surjektive Projektion auf die direkte Summe der lokalen Einpunktquotienten **einschließlich** der unveränderten j_c unsichtbaren Bits, wie in K13.1. Die obige zusätzliche skalare Projektion ist wiederum surjektiv auf

    R_c = ⊕_{P∈E_c} (A/⟨P⟩)  ⊕ F₂^{j_c},    dim R_c=2|E_c|+j_c.

Die Dimension des Bildes des 17-dimensionalen Klassenraums ist deshalb mindestens dim R_c−σ_c.

Eine aktive Spalte a liefert darin v_{ca} = (η B_{c,a,P} mod P)_{P∈E_c} plus das Label auf den unsichtbaren Bits. Die Projektion auf η meint koordinatenweise Auswertung in C, dann die Reduktion der linken A-Koordinate modulo ⟨P⟩. Die genaue Orientierung in den drei Farben ist wie in N12/S12 (q,p,q). Eine tatsächliche inaktive Spalte ist (p,q,v), p,q verschieden und nichtnull, p,q,p+q ihre drei Punkte; v liegt in allen drei zugehörigen H-Räumen. Sie liefert null, wenn η(v)=0. Andernfalls liegen alle drei Punkte in L₀∖{0}; ihr geordneter Rahmen (p,q) ist also einer der genau sechs Rahmen dieser einen binären Geraden. In Farbe c liefert sie am Punkt P=(p,q,p+q)_c die Richtung

    s_{c,pq} ∈ L₀/⟨P⟩ ⊂ A/⟨P⟩,    s_{c,pq}≠0,

und sonst null; keine unsichtbaren Bits. Da L₀/⟨P⟩ eindimensional über F₂ ist, spielt es für die skalare Klasse **keine Rolle, welches** der zwei anderen Punkte von L₀ als Außenfaktor dient. Insbesondere liefern mehrere Inaktive mit demselben Rahmen und η(v)=1 in R_c dieselbe Spalte.

Definiere S als die Menge der tatsächlich genutzten sechs Rahmen, bei denen mindestens ein Inaktiver η(v)=1 hat. Nur ein gemeinsames S für alle Farben ist zulässig. Dann gilt notwendig:

    (S14.1)  (p,q)∈S ⇒ p∈E₀, q∈E₁, p+q∈E₂,

    (S14.2)  rank( {v_ca: a aktiv} ∪ {s_c,pq : (p,q)∈S} )
                  ≥ 2|E_c|+j_c−σ_c     für c=0,1,2.

Die rechte Seite kann negativ sein; keine Existenzaussage aus Erfüllung. Der Rang wird in R_c gebildet, nicht im ursprünglichen Brent-Ausgaberaum. Es ist legitim, sämtliche sechs möglichen Rahmen zuzulassen, wenn nur eine obere Schranke gebraucht wird. Die gemeinsame Inzidenz (S14.1) darf dabei jedoch nicht durch drei unabhängige Mengen ersetzt werden.

**Warum dies mehr ist als der frühere K13.2-Optionsrang:** In K13.2 wurden viele Inaktivenoptionen pro Slot individuell zugelassen und danach ihre Defizite kombiniert. Hier bleibt ihre einzige außerhalb J sichtbare Orientierung **über die Farben identisch**. Auf dem skalaren Quotienten kostet jede belegte Stelle zwei Rangrichtungen, während alle inaktiven Beiträge an ihr nur *eine* Richtung erreichen. Dieser Preis ist unabhängig von m und sogar von dim J. Die Herleitung benötigt weder K13.2 als zusätzliches Rechenverfahren noch das exakte Brent-Faktorregister, nur die geerbte Klassenraumprojektion.

### 1.2 Projektion auf einzelne Stellen und „keine freie e-Stelle“ [H]

Für σ_c=0 muss (S14.2) surjektiv sein; weitere Projektion auf jeden P∈E_c muss daher Rang 2 haben. Sei D_c die Menge der Stellen mit einem erzwungenen F_{cP}-Vektor von η-Wert 1, und sei η B_{c,a,P}=0 mod P für alle a an den übrigen Stellen. Dann gilt

    σ_c=0 ⇒ E_c=D_c.                                    (S14.3)

Denn bei einer zusätzlichen Stelle P∈E_c∖D_c sind alle aktiven Spalten dort null; alle inaktiven Spalten kommen aus derselben Geraden L₀/P und erreichen höchstens Rang 1. Die unsichtbaren Bits können bei der Projektion auf P fortgeworfen werden, sie helfen dort nicht. Die Inklusion D_c⊆E_c folgt aus F_{cP}⊆H_{cP}.

Das gibt unmittelbar die **allgemeine Einpunkt-Sperre S14a**: Angenommen, eine Farbe c_lo hat σ=0 und nach (S14.3) E_lo={Q}. Eine andere Farbe c_hi hat σ=0, Q∈D_hi, und am Punkt Q spannt ihr gesamter projizierter aktiver Beitrag höchstens eine Richtung. Dann ist das System unmöglich. Jeder e-Inaktive muss in c_lo den Punkt Q benutzen und daher in c_hi einen *anderen* Punkt; am Punkt Q in c_hi kann kein Inaktiver den fehlenden Rang liefern. Dies ist ein Widerspruch **an einem einzelnen Punkt**.

## 2. Gleichnullfarbige Familie: 64 Zeilen mit demselben Widerspruch [H/N]

Aus XIII §6.1 (Ü) heißt die niedrige Farbe mit β_lo=7, g=0, t=1 und die hohe mit β_hi=10, g=1, t=0. Beide haben j_c=0 und σ_c=0. Die dritte, gemeinsame Nullfarbe hat β=8 und σ=1. Das skalar ausgewertete G11-System zeigt folgende strukturelle Daten (N, alle affine Funktionen vollständig ausgewertet als Funktionen, keine Wahl eines u):

- Sämtliche μ_{cP} haben η-Wert identisch null.
- Alle η-Auswertungen der F_{cP} und der projizierten aktiven Kreuzfunktionen sind Konstanten. Die Stützen der aktiven e-Koeffizienten sind genau D_c.
- |D_lo|=1; dessen einziger Punkt Q gehört zu D_hi.
- Der Rang der aktiven skalaren Spalten in A/⟨Q⟩ der hohen Farbe ist genau 1. In diesem Quotienten ist die inaktive Standardrichtung L₀/⟨Q⟩ nicht in diesem aktiven Spann.

Damit greift S14a ohne Lösung eines einzigen der vierdimensionalen J-Parameterprobleme. Die Kontrolltafel hat nur zwei Zeilen:

| Anzahl D_hi | Zeilen | Rang am gemeinsamen Q | verlangter Rang |
|---|---:|---:|---:|---:|
| zwei e-positive hohe Stellen | 2 | 16 | 1 | 2 |
| drei e-positive hohe Stellen | 3 | 48 | 1 | 2 |

Alle acht Formen 101,108,113,114,157,169,176,177 fallen vollständig. Entscheidend ist nicht die Zahl der aktiven Rahmen (sechs/sieben) oder die Punktnummerierung. Die drei Inzidenzbedingungen in S14a ersetzen die ganze bisherige Fallarbeit für diese Familie. **Dies ist ein gemeinsames Lemma**, dessen Eingänge auf den symbolischen Karten geprüft werden. Der Rangtest `same(z)` in eta.py führt genau diese drei Kontrollen aus. Zweite Kontrolle über alle skalaren Masken siehe §5.

Gegenprobe: Lässt man absichtlich zu, dass ein e-Inaktiver in der hohen Farbe Q benutzt, während die niedrige Farbe *ebenfalls* Q benötigt, dann ergänzen sich die aktive und die inaktive Richtung am Punkt Q in allen 64 Karten zum Rang 2. Es ist gerade die gemeinsame Fano-Inzidenz, die den Preis erzeugt, nicht eine verbesserte Einzel-Farb-Abschätzung.

## 3. Verschiedene Nullfarben: dieselbe Schranke, zehn skalare Muster [H/N]

Für diese zehn Karten gilt weiterhin η(μ)=0. Die η-Auswertung der gesamten lokalen affinen Funktionen ist konstant. Nun wird die gemeinsame Nullfarbe durch unterschiedliche Nullfarben ersetzt, und zwei Farben haben je ein unsichtbares Referenzbit. Es ist nicht zulässig, diese beiden Bits zu einem separaten, frei belegbaren Budget zu machen.

Für die reine skalare Stufe genügen die höchstens 8³ Farbmasken E_c⊇D_c und die 64 Teilmengen S der sechs Rahmen. In dieser maximal zweidimensionalen Punktgeometrie berechnet man (S14.1/2) durch elementare Ränge. `eta.py` verwendet dieselbe Rangformel wie §1; `independent14.py` wählt dagegen je zwei linear unabhängige Annullatoren von P und bildet die Spannmengen der resultierenden Bitvektoren explizit. Beide ergeben exakt dieselben überlebenden Muster. Die zusätzlich gerechnete globale e-Brent-Projektion auf A⊗L₀ (Rang 6) ändert nichts am Ergebnis und wird nicht für die negativen Entscheidungen benötigt.

| alte Budgetzeile (Form 231) | D₀,D₁,D₂ (3-Bit-Masken) | zulässige gemeinsame Muster |
|---|---|---|
| 1_0 |2,6,7|0|
| 2_0 |6,2,7|1: E=(6,3,7), S=52|
| 3_0 |4,6,7|1: E=(5,6,7), S=35|
| 4_0 |6,4,7|0|
| 6_0,7_0,8_0,9_0,11_0 |6,6,7|0|
| 10_0 |6,6,6|0|

Konvention L₀∖{0}=(3,5,6), Positionen 0–2; die sechs Rahmen in lexikographischer Ordnung (3,5),(3,6),(5,3),(5,6),(6,3),(6,5) sind die sechs Bits von S. Es bleiben genau zwei **gemeinsame** skalare Muster (nicht jede Farbe unabhängig); keines wäre als Koeffizientenzeuge zu verstehen. Die alte Zahl von zehn Restzeilen schrumpft auf zwei mit festgelegten e-Orientierungen. Die Kopplung in J ist jetzt besonders eng, weil bei beiden Mustern drei konkrete inaktive Orientierungen mit η(v)=1 zwingend tatsächlich auftreten müssen.

## 4. J14 – gemeinsamer Lift der drei erzwungenen Orientierungen [H/N]

### 4.1 Die drei Koeffizienten sind kein weiteres Profilregister

Aus (S14.1/2) folgt für 231_2_0, dass die Rahmen (5,3),(6,3),(6,5) jeweils mindestens einen e-Inaktiven haben. Für 231_3_0 sind es (3,5),(3,6),(6,5). Für jeden zwingenden Rahmen wähle **einen wirklichen** e-Koeffizienten v=e+j, j∈J. Es gibt je |J|=16 Möglichkeiten, somit 16³=4096 Tripel. Sind weitere nichtnullige e-Inaktive gleicher Orientierung vorhanden, bleiben sie erlaubt; die Auswahl verlangt nicht deren Eindeutigkeit. Alle anderen e-Orientierungen verbietet S14b. Alle J-Inaktiven bleiben zugelassen.

Für ein Tripel (v₁,v₂,v₃) werden diese Vektoren in den **je drei zugehörigen Farbslots** als untere Gruppen hinzugefügt. Das ist eine gemeinsame Nebenbedingung auf alle Gruppen, sogar bevor u festgelegt ist. Die vollständigen Optionen müssen außerdem die exakt geforderten E-Masken einhalten. Formal:

    H_{0p} ⊇ ⟨v_r⟩, H_{1q} ⊇ ⟨v_r⟩, H_{2,p+q} ⊇ ⟨v_r⟩
      für jeden der drei erforderlichen Rahmen (p,q),
    η(H_{cP})≠0 genau dann, wenn P∈E_c.

Dieser Test ist der gewünschte gemeinsame J-Lift. Er extrapoliert nicht aus der Lebensdauer alter Budgetzeilen. Es werden nur die drei 4D-Koeffizienten des gemeinsamen außer-J-Kanals gewählt. Falls es einen Zeugen gäbe, wäre er zwangsläufig in wenigstens einem solchen Ast enthalten.

### 4.2 Exakte Symmetrie und Prüfbäume

[H/Ü] Wie XIII §5 darf GL(J) auf die Koeffizienten wirken, unter Festhalten der ε-Ebene und eines Komplements. Weil die Orientierung unverändert und η invariant bleibt, wirkt sie auf die Tripel und auf die gesamte Karte gleichzeitig. **Kein unabhängiger Farbwechsel.** Der gewählte Repräsentant jedes Tripelorbits ist damit vollständig; bei tieferer Slotfixierung wird zusätzlich nur der Stabilisator der als untere Gruppen hinzugefügten Teilräume und der fest gewählten Slotoptionen (H,μ) benutzt. Die Menge zulässiger Inaktivenoptionen (einschließlich der S-Einschränkung) ist invariant.

[N] Für die beiden konkreten Karten hat die Automorphismengruppe jeweils 1344 Elemente. Prüfung `gauge13.py`: alle 1344 Automorphismen jeder der beiden tatsächlichen affinen Karten, je 2630 Bitkoordinaten, 40 freie Parameter, sämtliche Basisrichtungen und Konstante; nicht nur Stichproben einzelner u. `verify_trees.py` erzeugt die Gruppe unabhängig, kontrolliert die vollständige Inaktivliste, prüft die Disjunktheit der 51 Tripelorbits und die gemeinsame Überdeckung von exakt 4096 Tripeln. Beide Orbitzerlegungen werden bei schwächerem Filtersatz wiederholt.

[Ü/H] Der Altprüfer XIII wird mit genau den oben genannten (notwendigen) Bedingungen erweitert, siehe `patch14.diff`. Neue lower spaces werden in **jeder** forced-Berechnung mitgeführt; e-Flags beschränken jede volle Slotoption; außerhalb J dürfen nur die in S geforderten Inaktivorientierungen verwendet werden. Alles andere bleibt die bekannte gemeinsame Br13/C13/J13/K13-Optionsrechnung mit S12 (keine neue Ausschlussregel aus der Anzahl erfolgloser Kandidaten). Ein Ast ist nur negativ, wenn ein notwendiger Filter scheitert oder alle seine Optionsäste negativ sind. Der Knotendeckel (1500) und das Tiefenlimit (22) bleiben obere Schranken; jeder erreichte Deckel wäre offen. Diese Stufe hängt weiterhin an den noch gegenzulesenden Erweiterungsfiltern XIII.

[N] Ergebnisse:

| Zeile | vollständige Tripelorbits | am Wurzeltest negativ | verbleibende Repräsentanten | zusätzliche Knoten | offene/deckelte Knoten |
|---|---:|---:|---|---:|---:|
|231_2_0|51|46|(1,5,9), (2,5,9), (5,2,9), (5,9,14), (5,9,17)|285|0|
|231_3_0|51|46|(1,5,9), (5,1,9), (5,2,9), (5,9,13), (5,9,17)|285|0|

Koeffizienten bitweise in der geerbten C-Karte, jeweils in der Reihenfolge der drei oben genannten Rahmen. Knotenzahlen der fünf Fortsetzungen sind bei der ersten Karte 196,12,29,12,36; bei der zweiten 29,12,196,12,36. Sämtliche zehn Bäume enden negativ durch notwendige Filter, noch vor einem vollständigen affinen Blatt. Daher kein positives Zeugnis und keine gedeckelte Zeile.

**Schwächere Gegenrechnung:** Modus 31 statt 1023, insbesondere ohne die stärkste lineare Kern-/Support-Verschärfung (K13.2, Modus 64/128, und gemeinsame Dimensions-Support-Prüfung 512). Dieselben 46 Wurzelnegative, in den übrigen fünf Fortsetzungen je 1545 bzw. 1620 Knoten; alle negativ, kein Limit-Treffer (größter Einzelbaum 1177 Knoten). Der Abschluss der zwei gemischten Fälle hängt somit nicht am neuen stärksten K13.2-DP. Eine komplette Fortsetzung des Repräsentanten (2,5,9) der ersten Karte ohne *jede* Orbitidentifikation ergibt 27 statt 12 Knoten, ebenfalls negativ. Das prüft zusätzlich die Baumlogik an einem echten lebenden Wurzelzweig.

## 5. Gegenproben und Reproduktion [N]

- **Tatsächlicher binärer 79er:** alle Brent-Koeffizienten mit dem übernommenen exakten Faktorprüfer nachgerechnet. Die drei reinen Farbgruppen ergeben 31 reine und 17 Kreuzrichtungen. Für jede der 16 Koordinatenfunktionen und 120 Summen zweier Koordinaten auf F₂¹⁶ wird die allgemeine skalare Quotientenaussage (Kodimension unter Projektion kann nicht wachsen) an den wirklichen Gruppen und sämtlichen 17 Kreuzen geprüft, je vier verschiedene Markierungen von sechs aktiven Kreuzen. 1632 Vergleiche, keine Verletzung. Die R13-Sonderannahme, nur eine Fano-Gerade könne e tragen, wird dem 79er nicht fälschlich auferlegt: dort ist das volle Rechtsbild anders. In diesem Positivtest sind j_c=0, es geht um die allgemeine skalare Klassenrangidentität, nicht um H6-spezifische Budgets.
- **Absichtlich verfälschte gemeinsame Inzidenz:** Rang 2 bei allen 64 alten Karten, wenn die hohe Farbe einen e-Inaktiven an Q verwenden darf, obwohl dies der e-Stütze der niedrigen Farbe widerspricht. Damit scheitert der Schluss ohne den gemeinsamen Rahmen.
- **Absichtlich verfälschter Relationseingang:** η(μ)≠0, dann repräsentieren 0 und μ dieselbe Klasse in H/⟨μ⟩ mit unterschiedlichen η-Werten; eine solche Projektion ist nicht wohldefiniert. Deshalb wird der Eingang ημ=0 auf den gesamten symbolischen Karten direkt geprüft.
- **Unabhängige skalare Rechnung:** literalem Span-Mengenaufbau mit nur zwei Annullatorfunktionalen für A/P. Sie liefert bei allen 64 Gleichnullfarben-Karten keine skalare Ergänzung, bei den gemischten Karten genau die gleichen zwei einzigen Muster. Keine Verwendung der alten C++-Optionstabellen.
- **Echte gemischte Fortsetzungen:** schwächerer Filtersatz, vollständige Orbitprüfung, ein Lauf ohne Symmetrie. Die 51 Repräsentanten und negativen Fortsetzungen stehen als Textreferenzen bei. Kein Abbruch gilt als Ausschluss.

Der ZIP enthält genau die 74 übernommenen G11-Karten mit gepinnten Hashreferenzen, eigene Programme, eigene frühere Quellbasis XIII (kein Bericht, kein CLAUDE.md) und die Änderung `patch14.diff`. `run.sh` (POSIX, exportiert PYTHONSAFEPATH=1 selbst) kompiliert und wiederholt sämtliche Rechnungen mit höchstens zwei gleichzeitigen Prozessen, vergleicht alle .txt-Referenzen byteweise und kontrolliert SHA256SUMS. Kein Netzwerk, keine Solverbibliothek nötig; Python3-Standardbibliothek und g++ C++20 genügen. **Eigener Vollreplay mit PYTHONSAFEPATH=1:** 46,309 s Wandzeit, 71,129 s Benutzer-CPU-Zeit, Rückgabecode 0. Alle zehn Referenzdateien und SHA256SUMS identisch.

## 6. Schluss und Lean-Weg [H/V]

**Relativ zu den geerbten Eingängen des Auftrags ist der gesamte R13-Rest leer.** 64 durch S14a, acht durch S14b, zwei durch J14. Keine neue Fallunterscheidung nach m. Die zuvor offenen 9 Formen haben keine verbleibende Budgetzeile. Das ist keine neue unbedingte Ranggleichheit für m=14/15: Die Gesamtfolgerung braucht die Abnahme der alten H6-Kette, insbesondere XI–XIII, sowie die Gegenlese dieser Lieferung. Andere H6- oder m-Profile wurden nicht als Eingang oder als Schluss ausgeweitet.

Meine Empfehlung für Lean: zuerst die allgemeine Quotientenrangidentität (S14), dann die Einpunkt-Sperre (S14a) als kurze Folgerung. Die 64 symbolischen Eingangsnormalformen liefern nur noch die Stütze Q und Rang eins; sie brauchen keinen Faktorlistenbaum. Für die gemischte Familie sind 6 Bits und drei 3-Bit-Masken ausreichend, danach drei 4D-Koeffizienten und kleine endliche Zertifikate. Nicht erneut 74 vollständige Slotbäume formalisieren. Das ist genau der gewünschte Transfer von der Architektur zur kürzeren Formalisierung.

[V] Ein weiterer möglicher Nutzen ist eine analoge Projektion auf einen kleineren Rechtsquotienten für Rang-zwei- und Rang-drei-Normalen: je ein gemeinsamer Inaktivrahmen bleibt auch dann über alle drei Farben gekoppelt. Die vorliegende Rechnung behandelt diese Typen nicht neu.
