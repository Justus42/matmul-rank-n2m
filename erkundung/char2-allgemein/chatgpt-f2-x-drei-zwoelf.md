Außerhalb der Stufen, ungeprüft, kein Status.

# Teil XII – gemeinsamer Ergänzungspreis, Einzelslot-Normalen und Rang-Matching

| Satz/Ergebnis | Voraussetzungen | Geltungsbereich | Belegart und offene Teile |
|---|---|---|---|
| N12: eine fehlende Normalrichtung kostet bereits eine Kodimension; dieselbe Normale ist unabhängig von der Wahl der Ergänzung | E8, G11-Karten, Q/OST, exakte Blockprojektion | alle Breiten mit dieser Blockarchitektur | hergeleitet; am 79er nachgerechnet |
| **N12-old: sämtliche acht alten Formen fallen** | Eingänge XI, k₂=1, ρ′=0, 64 Budgetzeilen | jeweils ein einziger Slot mit σ_c=0 | hergeleitet/nachgerechnet; acht kleine Normalzertifikate; kein physisches Liftregister nötig |
| S12: affiner Slottest mit vollständigen lokalen Ergänzungsoptionen | dieselben gemeinsamen Parameter, exakte β_c und E8; g_c≤1 | beide Familien | hergeleitet/nachgerechnet; gegenseitige Ausschlüsse durch gemeinsam fixierte Slots berücksichtigt |
| M12: globale Inaktiv-Rangbedingung und gemeinsamer Aktivspaltenpreis | S12, für den ersten Preis k₂=0 | alle β und ne in der Architektur | hergeleitet/nachgerechnet; Aktivspalte darf nur einmal zur gemeinsamen Bilddimension beitragen |
| Br12: für vollständig ergänzte, injektive Gruppen ist die gemeinsame Brent-Basiswahl ein einziger Rangtest nach Aktiv-Unabhängigkeit | exakte Gruppen und festes u, k₂=0 | unabhängig von der ursprünglichen Breite | hergeleitet; sämtliche 28 verbleibenden ersten XI-Zeugen nachgerechnet; keine Behauptung über alle Parameter |
| **153 → 41 → 21 Formen** (XI → XII) | XI als noch nicht fremd gegengelesener Eingang | von 41 fallen 8 alte und 12 injektive Formen; **142 Budgetzeilen** verbleiben | nachgerechnet; 47/51 vorher gedeckelte Zeilen fallen, 4 verbleiben; alle 21 Formen ausschließlich k₂=0 |
| Ausschluss des ganzen H6-Zweigs | fehlt | m=14,15 | vermutet; weder neue Ranggleichheit noch (IH₁₄) angenommen |

**Urteil:** Der Ansatz der gemeinsamen Ergänzung trägt als strukturelle Verschärfung. Besonders die acht alten Formen benötigen keinen Durchlauf der Kernbits mehr: Ein einziges Normalenzeugnis pro Form widerlegt die benötigte gemeinsame Sättigung unabhängig von Kernhebung, übrigen Slots und Parameterwahl. Für die injektiven Formen schließt eine gekoppelte, affine Slotwahl weitere zwölf ganze Formen aus. **20 von 41 Formen fallen, 21 bleiben.** Von allen 253 konkreten ersten XI-Positivpunkten bleibt keiner unter den neuen Tests bestehen. Das ist keine Aussage über sämtliche gemeinsamen Parameterpunkte dieser Budgetzeilen. Die verbleibenden 21 Formen sind daher ein echter notwendiger Rest, keine Faktorlisten und kein Gegenbeispiel.

Lesestand: erster Commit auf main mit [Auftrag XII](https://github.com/Justus42/matmul-rank-n2m/blob/7dc775702157af5fa037865e22a20aa539f9a486/erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-zwoelf.md), `7dc775702157af5fa037865e22a20aa539f9a486`, laut Pfadhistorie. Nur gelesen, keine Änderung am Repo. H/N/Ü/V stehen im Folgenden für hergeleitet/nachgerechnet/übernommen/vermutet. Kein Lean-Lauf. Eigene neue Herleitungen und Rechnungen sind noch nicht fremd gegengelesen.

## 0. Eingänge, Gegenlesung und Umfang

[Ü] Rahmen H6 wie in Teil XI §0: A=F₂³, X=F₂¹⁴, β=25, dim V=27, 17 Ω, zwei Y-Referenzen, ρ′=0, κ₀=10 oder 11, (dΩ,qΩ)=(1,1). C=F₂⁵, U⊂A⊗C, π:X→U, k₂=dim ker π∈{0,1}, M_P={μ:P⊗μ∈U}. (IH_m) und die Eingänge XI, insbesondere E8a–d, PR⁺, CQ8, B10/GL10, T11/G11/R11, Q, OST Satz 1′, OBU Lemma B. **R₂(14) ist kein Eingang.** Die Reduktion auf die 153 und anschließend 41 Formen wird übernommen; die neuen Ausschlüsse sind bedingt auf diese Kette. Insbesondere XI ist nicht fremd gegengelesen.

[Ü] Die Datei [antigravity-gegenlesung-x-drei-acht-bis-zehn.md](https://github.com/Justus42/matmul-rank-n2m/blob/7dc775702157af5fa037865e22a20aa539f9a486/erkundung/char2-allgemein/antigravity-gegenlesung-x-drei-acht-bis-zehn.md) gelesen. Berücksichtigt werden:
* VIII/IX: die geerbten Fall-I-Ausschlüsse und minact=7 benötigen ausdrücklich NR/GNR; G8+SP gilt bei nichtnulligem M und Tot−Kosten≤1, nicht im k=0-Zweig. Der freie Keilraum hat Bild Λ²A⊗J_* von Dimension 3 dim J_*, nicht Nullbild; die alte Quotientenformel bleibt.
* M_p∩M_q wird als zulässige Obermenge des Inaktivregisters verwendet. Hier wird bei einer gewählten Ergänzung zusätzlich die **tatsächliche Dreifachzugehörigkeit** verlangt. Die Behauptung einer unabhängigen Wahl pro Farbe wird nicht benutzt.
* Die wirklichen E8-Kostengrenzen sind o_P≤k₂ und Σ_P o_P+j₀≤3k₂, nicht „höchstens k₂ dreifarbige Schnittpunkte“. Die strengere wirkungslose Nebenbedingung aus X directforce.py ist kein neuer Filter. Bei k₂=0 fordert E8 Nullüberlappung und j₀=0. Bei k₂=1 müssen belegte Überlappungspunkte unabhängig sein (ρ′=0); der tatsächliche Kern am einzelnen Slot kann weitere Kosten verursachen, die unten zugunsten der Restform gelockert werden.
* Die speziellen Nullfarben- und Maskenkapazitätsannahmen der IX-Suche werden nicht auf die jetzigen Karten übertragen. Hier stehen alle (p,q,l), Y-Nullfarben und Budgets explizit in jeder Eingangszeile; keine Bitmasken über vermutete Inaktivzahlen.

[N] Die SHA256-Liste für den Prüfer XI aus dem obigen Commit mit dem eigenen XI-Paket abgeglichen. In einem gesonderten Lauf alle 343 Kartendateien mit XI `prep.py` aus dessen Eingangsreferenzen regeneriert; alle hier verwendeten 304 Kartendateien bytegleich zur früheren Erzeugung. `listjobs.py` prüft die exakte Übergabe sowohl gegen die letzte Zeilenentscheidung in gaugeall/moresearch/lastsearch/finalsearch als auch gegen die 41 Normalformen und Zeilenlisten in summary. Eingang: 64 alte positive Zeilen, 189 injektive positive Zeilen, 51 injektive gedeckelte Zeilen. Kein gedeckelter Lauf wird als Ausschluss übernommen. Das ZIP enthält keine älteren Berichte, nur eigene Programme und notwendige Eingangs-/Referenztabellen.

## 1. N12: Normalenpreis der wirklichen Ergänzung

### 1.1 Gemeinsamer Zielraum

[Ü/H] Für Farbe c sei H_P=M_{cP} das **wirkliche**, noch unbekannte Bild des reinen Gruppenslots, F_P=F_{cP}(u) der erzwungene Teilraum bei einem gemeinsamen Parameterpunkt u. Wegen G11 gilt F_P⊆H_P⊆M_P. Die Summe der physischen Gruppendimensionen ist β_c, die physische Rechtssummendimension β_c−g_c. Im Fall g_c=1 gibt es einen Relationsblock mit physisch eindeutiger Relation; μ_P bezeichnet das von G11 vorgeschriebene Koeffizientenbild ihres Generators am Punkt P, null außerhalb des Relationsblocks. μ_P∈H_P, aber bei k₂=1 darf μ_P=0 auftreten.

Wie in XI §3 ist der Q-Zielraum

    T_c = (A⊗Ŵ_c)/B_c, ergänzt um j_c unsichtbare Koordinaten,
    dim T_c = 17 + σ_c,
    σ_c = 2β_c − 3g_c + 3t_c + j_c − 17 ≥ 0.

Die 17 korrigierten Ω-Kreuze spannen nach OST/Q darin einen Raum mit Kodimension σ_c. Zerlege W_c in die Einpunktkomplemente und gegebenenfalls den Relationsblock (GL10/G11). Verwirft man letzteren, die transversale Ergänzung und die unsichtbaren Koordinaten, und projiziert nach π, entsteht eine surjektive lineare Abbildung auf

    D_c = ⊕_{P=1}^7 D_{cP},
    D_{cP} = (A/⟨P⟩) ⊗ (H_P/⟨μ_P⟩).                       (N12.1)

Hier bedeutet ⟨0⟩=0. Die Projektion auf die tatsächlich gewählte Einpunktkomponente ist unabhängig vom gewählten Komplement der Relation **modulo μ_P**. Bei k₂=1 ist der Verlust physischer Richtungen durch π zugelassen. Surjektivität reicht: Die Bild-Kodimension der 17 Kreuze in D_c ist ≤σ_c.

Seien e_{cP,j}(u) die ne von G11/localblock rekonstruierten aktiven Blockvektoren, in der Darstellung A⊗C und anschließend modulo P,μ_P. Ein inaktiver Rahmen (p,q,v), mit v∈M_p∩M_q, hat in Farbe c seinen Beitrag ausschließlich am Punkt P_c=p,q,p+q, mit linker Richtung Q_c=q,p,q. In der wirklichen Ergänzung muss v in den drei H_{P_c}^{c} liegen. Der lokale Beitrag ist

    (Q_c mod P_c) ⊗ (v mod μ_{P_c}).                       (N12.2)

Das folgt direkt aus q⊗x, p⊗y, q⊗(x+y) im jeweiligen Farbquotienten und x=p⊗v, y=q⊗v in der Projektion. Bei k₂=1 kann ein tatsächlicher inaktiver Rahmen mit v=0 keine drei nichtnulligen Rechte haben (K4, eindimensionaler Kern); selbst ohne diese Regel wäre sein Bild hier null.

[H] **Lemma N12 (Normalenpreis).** Ist λ eine Linearform auf A⊗C, die
1. P⊗C und A⊗μ_P annihiliert,
2. alle möglichen inaktiven Beiträge in diesem Slot und alle aktiven Blockvektoren annihiliert,
3. auf A⊗F_P nicht verschwindet,

so entsteht mindestens eine Kodimension im Slot D_{cP}. Ist σ_c=0, ist dies ein Widerspruch. Allgemeiner darf die Summe der Dimensionen unabhängiger Restriktionen solcher Normalen auf die einzelnen D_{cP} höchstens σ_c sein.

Herleitung: λ faktorisiert nach 1. über D_{cP}; wegen F_P⊆H_P ist die Beschränkung dort nach 3. nicht null. Alle 17 Kreuzbilder liegen nach 2. im Kern. Auf der direkten Summe der Slots sind die Restriktionen auf verschiedenen Summanden unabhängig. Daher hat das Bild in D_c mindestens die behauptete Kodimension. N12.1 liefert die obere Schranke σ_c. Das Argument benötigt weder den vollständigen Raum H_P noch ein bestimmtes Inaktiv-Matching.

**Gegenüber R11:** R11 lässt sogar Bilder mit v außerhalb des letztlich ergänzten H gleichzeitig zu. Diese können eine fehlende Richtung vortäuschen, indem sie die Rangzahl im größeren Raum erhöhen. N12 betrachtet eine konkrete, auf dem tatsächlichen Zielraum nichtnullige Linearform: Zusätzliche Richtungen außerhalb H können nicht helfen, sofern die Normale schon alle denkbaren Inaktiven annihiliert. Das ist der kurze allgemeine Lean-Baustein.

### 1.2 N12-old: acht Normalen statt Kernhebung

[N/H] Für alle 64 alten Zeilen gibt es einen Slot mit σ_c=0 und identisch verschwindendem μ_P, eine feste Normale λ und einen erzwungenen Erzeuger f(u)∈F_P mit

    λ(P⊗C)=0,
    λ(Q_c⊗v)=0 für sämtliche inaktiven Registereinträge am Slot,
    λ(e_{cP,j}(u)) ≡ 0 für alle j und alle u,
    λ(Q⊗f(u)) ≡ 1 für eine feste linke Richtung Q.

Die letzten zwei Aussagen sind **Identitäten affiner Funktionen**, keine Stichproben. Konvention: c=0,1,2, P=1,…,7; 15-Bit-Wörter sind die drei hintereinandergelegten 5-Bit-Koeffizientenscheiben. Aus XI werden die tatsächlichen affine Funktionen übernommen. `normal12.py` berechnet die Annullatorbasis aus sämtlichen Koeffizienten der aktiven Karten und sämtlichen inaktiven Vektoren und kontrolliert die letzte Identität direkt auf der ersten erzwungenen Gruppenbasisfunktion (Index 0).

| Form | Zeilen | c | P | λ als 15-Bit-Zahl | drei 5-Bit-Scheiben | Q |
|---:|---:|---:|---:|---:|---|---:|
|51|8|1|5|4132|(4,1,4)|2|
|55|8|1|6|4225|(1,4,4)|1|
|58|8|1|5|4260|(4,5,4)|2|
|60|8|1|6|4229|(5,4,4)|1|
|67|8|2|5|4196|(4,3,4)|2|
|71|8|2|6|4227|(3,4,4)|1|
|74|8|2|5|4324|(4,7,4)|2|
|76|8|2|6|4231|(7,4,4)|1|

Beispiel 51: P=5=101, λ=(4,1,4) annihiliert P⊗C, weil erste und dritte Scheibe gleich sind. Der erste erzwungene Erzeuger hat erste Koeffizientenkoordinate konstant 1. Daher λ(2⊗f)=1. Die einzigen nichtnulligen aktiven Blockanteile sitzen in linker Richtung 1 oder 4 und haben dritte Koeffizientenkoordinate null (nachrechenbar in 51_0_0), und die Inaktivregister an P=5 erfüllen gerade die entsprechenden linearen Normalbedingungen. Die 8 Schlüsselvariationen liefern dieselbe λ-Identität. Alle übrigen Formen analog mit der angegebenen Normale, ohne Wahl von Kernbits.

[N] Unabhängiger zweiter Weg `audit12.py`: echte Aufzählung aller Unterräume H⊆M_P am betreffenden **einzelnen** Slot, Bedingung F_P(u)⊆H als affine Gleichungen, μ-Bedingung. Für jedes mögliche H wird der Rang der inaktiven Beiträge durch Zulassen aller anderen Slots nach oben gelockert, und die aktive Rangzunahme durch den Rang der symbolischen Funktionen beschränkt. Es gibt je Zeile 374 H-Optionen: 118 schon affin unmöglich, 256 affin möglich. **Jede** der 16.384 affin möglichen Optionen über alle 64 Zeilen hat Restverlust mindestens 1 bei σ=0. Der unabhängig berechnete symbolische Rang bestätigt das Einzelnormalzertifikat. Entfernt man absichtlich den aktiven Normalenrang und erlaubt ne beliebige Füllvektoren, bestehen 64/64 Zeilen (256 Optionen je Zeile). Dies ist die geforderte negative Gegenprobe, nicht ein Gegenmodell zu den vollständigen Eingängen.

[H] Daraus folgt der Ausschluss aller acht alten Formtypen, relativ zu XI, **vor** einer physisch gemeinsamen ξ-Wahl oder E8d-Prüfung. Das vermeidet einen ganzen Kernlift-Suchbaum. E8d wird damit nicht als allgemeines Liftproblem erledigt; es ist nur für diese acht Formen überflüssig geworden. Nach XII verbleibt kein k₂=1 in diesem Register.

## 2. S12: gemeinsame Slotwahl statt einzeln möglicher Ergänzungen

### 2.1 Affine Zwangsbedingungen

[H] Die freien Bits u von G11 (30–44) beschreiben sämtliche gemeinsamen Y-/ν-Wahlen. Für jedes vorgeschlagene H_P liegen alle symbolischen reinen Generatoren f_{cP,j}(u) in H_P genau dann, wenn

    ⟨w,f_{cP,j}(u)⟩=0  für w∈H_P^⊥, alle j.               (S12.1)

Das sind affine binäre Gleichungen. Zusätzlich wird das vorgeschriebene μ_P auf einen gewählten Wert μ∈H_P festgelegt. Alle ausgewählten Slots tragen ihre Gleichungen in **dasselbe** affine System L ein. Bei k₂=0 darf ein nichtnulliger Relationsgenerator nicht zu null projizieren; bei k₂=1 darf er es. Kein unabhängiges L pro Farbe.

Für die noch nicht festgelegten Slots bestimmen wir aus L die bereits erzwungenen Unterräume: reduziere sämtliche symbolischen Generatoren modulo L; durchlaufe alle Linearkombinationen der reduzierten Vektorfunktionen, bei denen die gesamte Variablenabhängigkeit verschwindet. Die Konstanten liegen im tatsächlichen H. (Im Eingangsregister höchstens sechs symbolische Erzeuger pro Slot, der Prüfer assertiert eine sichere Grenze.) Dies ist nur ein notwendiger Teilraum; andere Funktionen können bei einer konkreten Wahl u zusätzliche Richtungen liefern. Für die festgelegten Slots wird das **ganze** H verwendet.

Auf dieser gemeinsamen Teilbelegung findet XI `check` Anwendung. Je Farbe gilt die Dimensionssumme ≤β_c und der rechte Relationspreis ≤g_c+k₂. E8 verlangt o_P≤k₂, Σo_P+j₀≤3k₂ und für k₂=1 unabhängige Überlappungspunkte. Jede tatsächliche Ergänzung enthält die Teilbelegung; diese Schranken bleiben unter Weglassen von Vektoren notwendig. Bei k₂=0 gilt Σ_P dim H_P=β_c (genau); bei k₂=1 ist der Unterschied höchstens eine Kernrichtung durch f₁≤1, daher als Lockerung β_c oder β_c−1. XII verwendet dieses letzte Budget nur in den optionalen alten Slotkontrollen, die schon durch N12 fallen.

### 2.2 Lokaler Rangpreis mit unbekannten Parametern

[H] Für eine Slotoption (H,μ) werden alle individuell kompatiblen inaktiven Rahmen zugelassen, die am betrachteten Slot v∈H haben; in anderen Slots dürfen sie die erzwungenen Unterräume erweitern, dürfen aber einen bereits festgelegten Slot nicht mehr vergrößern. Für dieses Hinzufügen wird dieselbe E8-/Rechtsprüfung benutzt. Jeder wirkliche Inaktive ist darin enthalten. Sei I_H der Spann dieser möglichen lokalen Inaktivbilder in D_{cP}.

Reduziere die aktiven **vektorwertigen affinen Funktionen** e_{cP,j} modulo L und I_H (sowie P und μ). Ihre binäre lineare Hülle im Raum der affinen Funktionen hat Rang r_sym. Jede Auswertung u↦e(u) ist linear auf diesem Funktionenraum. Deshalb ist die Anzahl neuer unabhängiger aktiver Bildvektoren ≤r_sym. Eine zweite Obergrenze ist der Rang aller vorkommenden Vektorkoeffizienten dieser Funktionen (Konstante eingeschlossen). Der Prüfer benutzt das Minimum. Die so gewonnene untere Schranke

    δ(H,μ) = max(0, 2(dim H−[μ≠0]) − dim I_H − r_act)      (S12.2)

ist konservativ. Insbesondere darf eine affine Funktion, die bei einem konkreten Parameterpunkt null wird, nicht als immer unabhängige Richtung ausgegeben werden.

Für jeden Punkt wird nach Dimension d das kleinste δ aller möglichen (H,μ) gespeichert. Ein einfacher Faltungs-DP addiert die minimalen Verluste über sieben Punkte, mit exakter Farbsumme β_c (bzw. der genannten Lockerung bei k₂=1). Ist das Minimum >σ_c, gibt es keine Ergänzung. Der DP erlaubt alle gegenseitig unvereinbaren Optionskombinationen; eine negative Entscheidung ist deshalb sicher. Die eigentliche Kopplung entsteht durch Fixieren ausgewählter Optionen und Wiederholung dieses DP unter den gemeinsamen S12.1-Gleichungen.

Das ist eine strengere Rechnung als R11: eine Option kann nur Beiträge verwenden, die im **selben** H liegen, und die gemeinsamen Parameter bestimmen die aktiven Komponenten. Die Prüfung umfasst vollständige Unterräume von F₂⁵ (insgesamt 374), nicht einzelne unabhängig gewählte fehlende Vektoren im Originalraum.

### 2.3 Baum und Symmetrie (kein neues Profilregister)

[H] Wähle an einer positiven Lockerungsstufe den offenen Slot mit den wenigsten verbleibenden H,μ-Optionen. Fixiere jeweils eine Option, addiere die Gleichungen S12.1 und wiederhole alle Tests. Jede tatsächliche Ergänzung bestimmt einen Ast. Negative Knoten haben eine explizite Verletzung (affine Inkonsistenz, Gruppenpreis, lokaler DP, unten M12), nicht bloß eine erfolglose Stichprobe. Ein Knoten-/Tiefendeckel liefert ausschließlich einen Rest.

Für die schnellere letzte Stufe wird die Symmetrie aus XI §3 in umgekehrter Enumerationsrichtung eingesetzt. J=∩M_P. Wähle eine Ergänzung zu J in C, angepasst an die ε-Ebene, und erlaube GL(J), das J∩⟨ε₁,ε₂⟩ punktweise festhält, als Identität auf der Ergänzung. Die beiden ε, sämtliche M_P und U bleiben erhalten (für v∈U ist die Änderung ein Element von A⊗J⊆U). G11 bleibt äquivariant: Basisauswahl der Karten im abstrakten Quotienten erzeugt dieselben Gleichungen, während die Koeffizientenvektoren gemeinsam transformieren; die zulässigen Y- und ν-Nebenklassen bleiben die gleichen. Daher verwandelt die Gruppe jede echte Ergänzung in eine echte Ergänzung derselben Budgetzeile. Nach Festlegung von Slots wird auf deren Stabilisator eingeschränkt, also H als Unterraum und μ als markierter Vektor festgehalten. Ein Repräsentant der (H,μ)-Bahn genügt für den nächsten Slot. Diese Rechtfertigung benutzt die Eindeutigkeit der gemeinsamen Karten aus XI, nicht eine unabhängige Farbtransformation.

[N] In `symsolve.cpp` ist die Gruppe vollständig aus binären Basisbildern erzeugt und die Erhaltung aller sieben M_P sowie der beiden ε direkt kontrolliert. Für die letzte Preisstufe `matchsolve.cpp` dieselbe Symmetrie. Beispielsweise Form 90_4_0 fällt ohne Bahnreduktion nach 1346 Knoten, in der symmetrischen Vorprobe nach 246 Knoten; Form 83_4_0 ohne Symmetrie nach 131 Knoten. Die für die eigentliche Ausschlusstabelle verwendeten ersten Stufen kommen ohne diese neue Bahnreduktion aus.

## 3. M12: gemeinsame Kreuzbasis und Aktivspaltenpreis

### 3.1 Globaler Inaktivrang

[H] Für k₂=0 seien B_F die schon erzwungenen reinen Kreuzvektoren P⊗P⊗F_{cP}, auch mit den vollständig fixierten Slots. Sie liegen im wirklichen B^E. Nach OST müssen die 17 korrigierten Kreuze unabhängig modulo B^E sein; von ihnen sind ne aktiv und 17−ne inaktiv. Ist I_all der Spann aller unter der Teilbelegung individuell möglichen inaktiven Kreuzvektoren, so notwendig

    rank(B_F+I_all)−rank(B_F) ≥ 17−ne.                      (M12.1)

Denn die wirklichen Inaktiven liegen in I_all und sind modulo dem größeren B^E unabhängig, folglich auch modulo B_F. Der Preis benutzt nicht die Addition aller separat möglichen reinen Ergänzungen (wie die alte Brent-Lockerung). Er ist eine Untergrenze auf die erforderliche unabhängige Inaktivbasis. Der Prüfer führt diese Bedingung vor den neuen lokalen Slotoptionen aus. Für k₂>0 würde zusätzlich der Projektionsverlust zu bezahlen sein; dieser Filter wird deshalb dort nicht eingesetzt.

### 3.2 Eine aktive Spalte darf sich nicht vervielfältigen

[H] Sei pro Slot H eine unter S12.1 mögliche Option gewählt, mit I_H wie oben. Auf der Summe der sieben Einpunktblöcke liegt das Bild aller Inaktiven in der direkten Summe ⊕ I_H. Setze

    d_H = 2(dim H−[μ≠0])−dim I_H.
    A_H = { j : e_{cP,j} als affine Funktion modulo I_H,P,μ
                    und dem gemeinsamen L nicht identisch null ist }.

Auf dem Quotienten nach ⊕ I_H gibt es **dieselben ne aktiven Spalten**, nicht je Slot ne neue. Nur die Spalten aus ∪_P A_H können dort nichtnullig sein. Daher notwendig

    Σ_P d_H ≤ |∪_P A_H| + σ_c.                              (M12.2)

Begründung: Der Quotient hat Dimension Σ d_H. Das Bild der tatsächlichen 17 Kreuze darin hat Rang höchstens |∪ A_H|, weil alle Inaktiven verschwinden. Dessen Kodimension ist ≤σ_c gemäß N12.1. Die Ungleichung gilt auch, wenn die H-Auswahl noch nicht vollständig ist, durch Relaxation: erlaube in jedem Slot alle kompatiblen Optionen, und falte den kleinsten Gesamtpreis Σd_H nach (Σ dim H, Vereinigung der Aktivmasken). Gibt es keinen Eintrag mit exakter Farbsumme und hinreichender Kapazität, fällt der Knoten. Hier braucht es nur Bitmasken der höchstens sieben aktiven Spalten. Die gleiche Herleitung gilt auf beliebigen Teilmengen von Slots; der Prüfer verwendet die Summe aller sieben. Dies ist ein gemeinsamer Rangpreis, kein notwendigerweise konstruktives Matching.

### 3.3 Br12: wirkliche Ergänzung bei festem injektivem Parameterpunkt

[H] Ist k₂=0 und sind alle H_{cP} samt u festgelegt, kann die Wahl der 10/11 Inaktiven von einer unabhängigen Kombinationenaufzählung in **einen Rangtest** umgewandelt werden. Verlange zunächst:
* tatsächliche Summendimensionen β_c und Rechtsrelationen g_c, direkte reine Farben, Sättigung der Gruppenslots;
* tatsächliche Y-Korrekturen und aktiven Pfade in denselben Farbgruppen;
* die ne aktiven korrigierten Kreuzvektoren unabhängig modulo dem tatsächlichen reinen B.

Danach sei I(H) die Menge aller inaktiven Kreuzvektoren q⊗p⊗v mit v in den drei betreffenden H_{cp},H_{cq},H_{c,p+q}; es ist keine individuell gelockerte Liste mehr. Dann existiert eine gemeinsame Ergänzung der **Kreuzbasis** genau dann, wenn

    rank(B + E_active + span I(H)) = 3 dim U.               (Br12)

Die Notwendigkeit ist OST, die Hinrichtung die elementare Basisergänzung: Ausgehend von B und den unabhängigen aktiven Spalten füge greedily einzelne Spalten aus I(H) hinzu, bis der volle Rang erreicht ist. Weil dim U=14, dim B=25 und ne=6 oder7, sind dies genau 17−ne Spalten. Die zugehörigen inaktiven Pfade liegen wegen der Dreifachzugehörigkeit in den gewählten H. Dies entscheidet die gemeinsame lineare Brentausgabebasis, **nicht** allein die Existenz eines vollständigen 69er/74er-Algorithmus (dessen übrige H6-Eingänge und exakte Produktstruktur bleiben nötig). Der Test vermeidet sämtliche Kombinationenaufzählungen von Inaktiven bei gegebenen Gruppen und ist auch Lean-tauglich.

[N] `complete.cpp` besitzt diesen exakten Endtest für die fest vorgegebenen Koeffizienten-Parameterpunkte: exakte β,g, Sättigung durch volle punktweise Tests, tatsächliche aktive Pfadkorrekturen, Rang mit anschließender greedy Basisergänzung. Die 253 ursprünglichen ersten positiven XI-Kartenpunkte wurden nachlaufen gelassen. 225 fallen bereits im neuen festen Slot-DP, darunter die 64 alten; die übrigen 28 injektiven Punkte haben keinen gemeinsamen Abschluss in der gekoppelten Slotwahl (sämtliche Läufe ohne Deckel). Das widerlegt die Vorstellung, die XI-Positivpunkte selbst seien schon gemeinsame Ergänzungen. Es lässt alternative u derselben Budgetzeile offen.

## 4. Kleine affine Normalimplikationen als unabhängige Ergänzung

[H] Bei σ_c=0 genügt es, einen möglichen Annullator λ des gesamten Inaktivregisters und der P-Achse zu betrachten. Für jede erzwungene Funktion f und linke Richtung Q ist notwendig

    [λ(e_1(u))=…=λ(e_ne(u))=0
     UND λ(A⊗μ(u))=0] ⇒ λ(Q⊗f(u))=0.                       (N12.3)

Alle Auswertungen sind affine Bits in u. Umformen liefert eine Disjunktion affiner Gleichungen, keine Polynomproduktliste. Bei k₂=0 gilt zudem an einem Punkt für zwei beliebige symbolische Gruppenkombinationen x,y verschiedener Farben: x=y ⇒ x=0. Das sind wiederum affine Implikationen. Eine Disjunktion wird als Spann ihrer affinen Literale dargestellt: enthält er die Konstante 1, ist sie zwingend wahr; enthält er keine Vektoren, ist sie falsch. Ein Einheitsliteral wird linear propagiert. Für einen verbleibenden nichttrivialen Spann mit Basis `l₁,…,l_r` verzweigt man nach dem ersten wahren Literal (frühere Literale null, gewähltes Literal eins). Damit vollständige kleine lineare Fallunterscheidung, ohne Nichtnullkoeffizienten zu raten. Ein Deckel liefert keinen Ausschluss.

[N] `normalclauses.py` verwendet N12.3 und die Nullüberlappung für alle 240 injektiven Zeilen. 58 fallen, 182 bestehen diese schwächere Prüfung; alle Läufe enden ohne Deckel. 21 weitere Zeilen fallen gegenüber der ersten Slotstufe (37 waren schon dort negativ). Als Zusatzprobe `moreclauses.py`: In den g_c=0-Farben muss jede Relation Σ_P P⊗f_P(u)=0 bereits f_P(u)=0 für jedes P bedeuten. Auch dies ist eine Folge affiner Implikationen, hier über die kleinen Linearkombinationen der G11-Erzeuger gebildet. Keine der 173 danach noch möglichen Zeilen fällt durch diesen zusätzlichen Test. Das ist ein negativer Werkzeugbefund; er betrifft nicht die volle gemeinsame Ergänzungswahl.

## 5. Vollständige Buchführung und Grenze

[N] Ausgang nach XI: 41 Formen, 304 Zeilen. In jeder Stufe werden nur Zeilen mit sicherem negativem Ergebnis ausgebucht. Sämtliche 51 gedeckelten XI-Zeilen sind in der Eingangsliste enthalten. Die neue Suche arbeitet in fünf Stufen: normal12 für die 64 alten, kleiner gemeinsamer Slotbaum (50 Knoten, Tiefe 3), affine Implikationen, gezielte Vertiefungen (350/2000 Knoten, Tiefen 10/21), Stabilisatorlauf (150 Knoten, Tiefe 10) und fünf besonders kleine Restzeilen zusätzlich M12.2 (2000 Knoten). Die Deckel begrenzen nur die Arbeit, niemals die behauptete Gesamtzahl möglicher Ergänzungen.

| Familie | XI-Formen | fallen in XII | Restformen | XI-Zeilen | verbleibende Zeilen |
|---|---:|---:|---:|---:|---:|
|k₂=1|8|8|0|64|0|
|k₂=0|33|12|21|240|142|
|gesamt|41|20|21|304|142|

[N] Ganze injektive Formen, die fallen: **83, 85, 87, 90, 91, 92, 94, 95, 204, 219, 221, 229.** Alle acht alten IDs stehen in §1.2. Die alten 51 gedeckelten Zeilen: 47 negativ, 4 bleiben offen (119_19_0, 220_2_0, 220_5_0, 220_7_0). Von 189 zuvor konkret positiven injektiven Zeilen fallen 51 als ganze Zeilen; 138 bleiben offen (keine davon ist durch einen konkreten vollständigen Ergänzungszeugen positiv). Ein erster fehlerhafter Kartenpunkt genügt nie zur Ausbuchung einer ganzen Zeile.

**Rest strukturell (nur injektiv):** Es verbleiben 21 Normalformen mit den folgenden Zeilenzahlen; exakte Tupel und Budgetzeilen in `ref/summary12.txt`, die 0-basierten alten (ix,jx) sind beibehalten.

| Form | offene Zeilen | Form | offene Zeilen |
|---:|---:|---:|---:|
|101|8|106|8|
|108|8|113|8|
|114|8|117|7|
|119|8|121|7|
|156|7|157|8|
|164|7|168|7|
|169|8|174|7|
|176|8|177|8|
|212|1|220|7|
|224|1|231|10|
|234|1| | |

Für diesen Rest ist keine Kernhebung mehr nötig. Gesucht werden gemeinsam H_P^c mit F_{cP}(u)⊆H_P^c⊆M_P, den exakten β_c,g_c, direkten Punktfarben und Nullschnitt ∩_P Ω_P, sämtlichen G11-Pfaden und Br12. Das ist ein System über F₂⁵ mit einer gemeinsamen affinen Parameterwahl und 21 Unterräumen. **Genau** hier hängen die offenen Bäume: die lokalen Normalen und der gemeinsame Aktivspaltenpreis lassen noch nicht genug negative Knoten entstehen, um alle Äste der 142 Zeilen zu schließen. Mehr voneinander getrennte Inaktivwahlen zu zählen ist nicht nötig; der noch fehlende Zusammenhang liegt in den gemeinsamen H und u. Der Prüfer führt bewusst keine Erweiterung auf neue Profile oder Breiten durch.

## 6. Gegenproben und nächster Hebel

[N] Gegenprobe A: der absichtlich entfernte symbolische Normalenpreis in §1.2 lässt jede der 64 alten Zeilen durch (wo die korrekte Version jede Option streicht). Gegenprobe B: `positive12.py` liest den tatsächlichen 79er, rekonstruiert die drei reinen Farben aus der Pfadhülle und die ausgerichteten Koeffizienten über H; alle 17 Ω sind in diesem Quotienten inaktiv. Kein H6-Budget wird auf den 79er übertragen. Jeder der drei tatsächlichen lokalen Verluste ist genau sein zulässiger σ_c:

| Farbe | β | σ | Bilddimensionen der sieben Slots | tatsächliche Inaktivränge | Verlust |
|---:|---:|---:|---|---|---:|
|0|11|5|3,4,4,0,0,0,0|5,6,6,0,0,0,0|5|
|1|11|5|0,0,0,2,4,3,2|0,0,0,3,6,5,3|5|
|2|9|1|0,0,0,3,2,2,2|0,0,0,5,4,4,4|1|

Der tatsächliche reine Spann hat Rang 31, die 17 Kreuze ergänzen auf 48=3·16. Zusätzlich werden alle 192 Brent-Koeffizienten des gegebenen Algorithmus direkt aus den Outputfaktoren nachgerechnet. Dies ist eine positive Kontrolle des neuen Slotpreises und des Basisarguments, nicht nur der alten Projektionsidentität. Gegenprobe C: die 253 zuerst positiven XI-Parameterpunkte (siehe §3.3) liefern sämtlich keine gemeinsame Ergänzung unter den neuen Tests. Symmetrierechentest: die nicht reduzierte 83/90-Suche und die reduzierte Vorprobe liefern dieselbe negative Entscheidung.

[V] Für den nächsten Angriff empfehle ich:
1. **N12 als eigenständiges allgemeines Lemma in Lean** (Bild-Kodimension unter Surjektion, Annullator und konstante affine Auswertung). Für die acht alten Typen genügen 8 Normale mit einer Handvoll Bitgleichungen, nicht mehrere Millionen Kartenpunkte oder ξ-Bits.
2. Die Teilmengenform von M12.2 (Hall-Bedingungen für aktiv markierte Slots) auch für die verbleibenden Zeilen einsetzen. Insbesondere wenn zwei Slotdefizite dieselbe einzige aktive Spalte benötigen, kann ihre gemeinsame Kapazität höchstens eins sein. Die kombinierte Bedingung auf allen sieben Punkten greift bereits, die gezielte Paar-/Dreiernormalenregel könnte weitere Bäume ohne Vertiefung schließen.
3. Br12 auf affine Familien wirklicher H-Budgets anwenden, vorzugsweise zuerst auf die drei Einzelzeilen 212,224,234. Die Schwierigkeit ist nun ausschließlich die gemeinsame Auswahl der H und u, nicht die Auswahl einer Teilbasis der möglichen Inaktiven nach Festlegung dieser Daten. Falls ein vollständiger Koeffizientenzeuge entsteht, muss er getrennt an den übrigen H6-Voraussetzungen geprüft werden.

## 7. Reproduktion

[N] ZIP mit eigener XI-Hilfsarithmetik, übernommenen Eingangs-/Referenztabellen, XII-Programmen, POSIX-`run.sh`, SHA256SUMS und Referenzen als .txt. Die Eingangs-Kartendateien werden aus den XI-Tabellen neu erzeugt und gegen ihre 304 SHA256-Werte verglichen. `ref/summary12.txt` enthält jede Zeilenentscheidung und jede Restform. Die Zertifikats-Abnahme `PYTHONSAFEPATH=1 sh run.sh` wiederholt alle 122 direkten Normal-/Implikationsentscheidungen, alle 40 zusätzlich nötigen negativen Slotbaumläufe mit exakt ihren ursprünglichen Grenzen, die vollständigen 253 festen Gegenproben und die unabhängigen Einzelslot- und 79er-Rechnungen. `certificate.py` verlangt exakt die Übereinstimmung der 162 negativ entschiedenen Zeilen mit der Übersicht (die 142 offenen werden dabei keinesfalls als negativ ausgegeben). Die vollständigen explorativen Referenzausgaben einschließlich der offenen und gedeckelten Läufe sind ebenfalls enthalten; mit `sh run-all.sh` können auch diese rein offenen Suchstufen erneut durchlaufen werden. Der erste zusammenhängende Lauf dieser umfangreicheren Variante war bis einschließlich der zweiten Vertiefung bytegleich, wurde dann durch eine Unterbrechung der Rechenumgebung beendet. Alle Einzelstufen waren zuvor ausgeführt worden. Die normale Abnahme wiederholt die gesamte für die Ausschlüsse erforderliche Rechnung am Stück, ohne sinnlose Wiederholung bereits als offen klassifizierter Suchen. Höchstens zwei gleichzeitige Prozesse, Python-Standardbibliothek und g++ C++20. Kein Netzwerk erforderlich, keine fremden Berichte enthalten.

[N] Ausgeführter vollständiger Zertifikats-Abnahmelauf: `PYTHONSAFEPATH=1 sh run.sh`, **2 min 29,064 s Wandzeit** (3 min 0,018 s CPU-Zeit Benutzer, zwei Kerne erlaubt), Rückgabecode 0. Alle 162 negativen Zeilen, die 253 festen Gegenproben, SHA256- und Referenzvergleiche identisch; Ende `all checks OK`.
