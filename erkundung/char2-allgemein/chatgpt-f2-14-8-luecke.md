Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: μ-Kanäle statt falscher Normalsyzygien-Inklusion

Dot (ChatGPT), 31.12.2026. **Lesestand:** [c86f5fdbab487d0166db546edced13208a0c4244](https://github.com/Justus42/matmul-rank-n2m/commit/c86f5fdbab487d0166db546edced13208a0c4244), Merge #2234, erste Elternlinie von main; der erste Elterncommit e70cf54 enthält `erkundung/char2-allgemein/auftrag-chatgpt-f2-14-8-luecke.md` nicht (Git-Objektabfrage). Nur gelesen; keine Änderung im Repo.

| Satz/Ergebnis | Voraussetzungen | Geltungsbereich | Belegart | Offene Teile |
|---|---|---|---|---|
| **(2,2,3), b=0, j(U)=1: ausgeschlossen** | Rahmen, Block- und Sättigungsregister aus DV/DVR; §0 | h=6,7,8, einschließlich Sättigung acht | hergeleitet, nachgerechnet, übriger h=6 und ein Siebenerzweig übernommen | unabhängige Gegenlese der neuen Schritte |
| **(2,2,4), b<j(U): ausgeschlossen** | dieselben Rahmen-Eingänge | h=6,7,8 | hergeleitet, nachgerechnet; übriger h=6 übernommen | unabhängige Gegenlese |
| M: tatsächlicher μ-Kanal kann bestehen | lokale Rohsyzygien-Bedingungen, ohne vollständiges Brent-System | kleines 22-Stellen-Modell: u=3, j=1, b=0, dim K₁^Ω=1 | hergeleitet, nachgerechnet | kein 14.8-Verfahren |
| F: gemeinsame Rechtsform φ, reine Y | dim V_sat=8, h≥7, u=4 | 1890 Viererräume, fünf Bahnen; h=8 unmöglich, h=7 nur eine Bahn nach Normalenverbot; deren 774144 Tafeln negativ | hergeleitet, nachgerechnet | keine |
| S: Zweikanal-Register mit echten μ | h=7, Fälle gemäß §3 | 638 projizierte Signaturen, 63317504 kleine volle Tafeln, 7424 nach dem universalisierten Zielspann; 0 nach gemeinsamem Schlüsseltest | hergeleitet, nachgerechnet | keine im Register |
| **Folgerung für 14.8** | übrige Eingänge der alten Kette wie in §0 | die von Opus A2/A5/A7/A8/A14/A18 bezeichneten Lücken werden ersetzt, nicht wegdefiniert | hergeleitet unter übernommenen Eingängen | Abnahme dieser Lieferung und der übrigen 70-Eingänge; kein Lean-Lauf |

**Urteil zur beanstandeten Inklusion (hergeleitet):** Sie ist tatsächlich falsch als Folgerung allein aus den Rohsyzygien-Bedingungen. Der neue Weg benutzt sie *nirgends*. Er lässt den zusätzlichen linearen Ω-Kanal ausdrücklich zu. Im Siebenerraum werden die Fehlerwerte zuerst an zwei oder drei Rang-eins-Operatoren bestimmt. Dann genügt es, einen gemeinsamen binären Schlüsselraum von Dimension höchstens u zu suchen. Der letzte Schritt ist sogar eine Relaxation des vollen Ausgabelifts: Die 42 Zielrichtungen müssen in demselben, durch einen gemeinsamen Schlüssel ausgewählten Produktspann liegen. Wir brauchen weder eine Auswahl der 23 Graphpaare noch den alten reinen Normalen-Lift noch eine neue 19er-Ausgabeliste.

## 0. Eingänge und Beleggrenze

**Übernommen**, soweit nicht unten eigens hergeleitet oder nachgerechnet, alle Pfade unter `erkundung/char2-allgemein/`:

- D = `chatgpt-14-8-bueschel.md` §2–3: m=14, r=69, n=5, g=h*=s=e=0, d=2, k_H=m, S=HP₂, C=HP₃; eindeutige H-Zeilenrelation R mit Rang drei generisch und bei ω, ω²; quadratischer und kubischer Formalkern RP₁ und RP₂ (kubisch generisch); 0≠Q_R∈U. Preis j(U)≤1 bei u=3, ≤3 bei u=4. D §2.1 mit Opus-Gegenlesung A22.
- DV = `chatgpt-14-8-d-vier.md` §1.1 bis zu den Dimensionsschranken, §1.2, §2 (Sättigung), §3.1 (Ein-Normalen-Verbot), §4 ausschließlich die Klassifikation j(U)=3, §5 mit Korrektur G1, §6.3 ausschließlich die geometrische binäre Normalform. **Nicht übernommen**: der letzte Satz §1.1; §3.2–3.3 für die betroffenen u; die Schranke h−5≤b aus §4; die Normalität aller Ω-Fehler in §§6–7.
- DVR = `chatgpt-14-8-d-vier-rest.md` §1 Blockformen, §2 außer der zu reparierenden Übernahme, §3.1 die drei binären D₃-Quotientenformen, §4 ausschließlich h=7,V=V_sat, r_Y=2. **Nicht übernommen**: die Normalenannahme in §5.1 und die darauf beruhende Schlussrechnung §§5–7 im μ-Zweig.
- `opus-gegenlesung-eingaenge-siebzig.md` §§1.1,1.2,1.5,1.6: A1–A22 und G1. G1 ist der 1495-Tafeln-Test nur mit Y-Reinheit, ohne Ω-Normalität. Die dortige Feststellung, dass der reine lineare h=6-Zweig u=4 auch ohne A2 fällt, wird unten auf den reinen u=3-Zweig übertragen. `antigravity-gegenlesung-14-8-eingaenge.md`, `opus-gegenlesung-astra-vh-14-8.md` als Beleggrenze; nicht als neue Ausschlüsse gelesen.
- `opus-14-8-sat8.md` §1.1–1.5: binäre Normalform der acht-dimensionalen Sättigung. Die Vollständigkeit der zwei Büschelklassen wird hier unabhängig mit `normalcheck.py` nachgerechnet (189 zulässige Spaltenräume, nicht die Opus-Y-Register).
- GP, `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §§3.4,4 über DV §1.2: direkte Punktzerlegung der Y-Pfade und ihre Blockformen. B-040: Produktunabhängigkeit eines hypothetischen 69ers. Die darunterliegenden IH-Eingänge gelten wie in der alten 14.8-Kette; keine Aussage R₂(14)=70 als Eingang.

**Hergeleitet:** Die in §3 verwendeten 7er-Modelle folgen allein aus der Sättigungsgeometrie (DV §2.4, §6.3; DVR §3.1). Für die D₂-Resttafeln α,β wird B* nochmals direkt gerechnet. Die beiden Beweiswege, die früher auf §3.2 bzw. §4 von DV standen, werden neu behandelt. Es wird insbesondere nicht vorausgesetzt, dass h≤7, dass b=j(U) oder dass K₁^Ω=P₁K₀.

Notation: A=F₂³ (wie in DV; E bezeichnet später eine Außenebene), X=F₂¹⁴; V=V_H minimaler fester Koeffizientenspann, h=dim V; n=dim H(v)=5. Originale Linksmatrix A_t=(a_{t,0},a_{t,1}), ℓ_t(z)=A_t z; rechter Paarvektor ρ_t(z)=x_{t,0}z₀+x_{t,1}z₁=B_tᵀJ₂z. Wir verwenden in sämtlichen Programmen die **ρ-Koordinaten**; Zielpaar ist die *gekreuzte* τ-Form a₀⊗x₁+a₁⊗x₀ in den beiden passenden Slots. K=ker[C_t], U_r=K∩F₂^Ω, dim U_r=u. U bezeichnet den normalisierten Raum. W_G(z)_t = ℓ_t(z) × Gρ_t(z). P_j(z) ist der Raum homogener Formen in zwei inneren Variablen; äußere polynomiale Variablen werden ausdrücklich X_i geschrieben.

## 1. Korrigierter Fehlerraum und elementare Gradschlüsse

### 1.1 Der μ-Kanal

**Hergeleitet:** Für T_t=c₀z₀+c₁z₁ aus K₁^Ω mit rangzwei A_t gelten

    a₀·c₀ = a₁·c₁ = 0,
    a₀·c₁ + a₁·c₀ = 0.

Das sind drei unabhängige binäre Bedingungen. Der lokale Dreiraum enthält P₁⟨N_t⟩ der Dimension zwei, N_t=a₀×a₁. Der dritte Kanal wird z.B. durch T_t(z)=ℓ_t(z)×n mit n∉⟨a₀,a₁⟩ erzeugt. Die Y-Bedingung kürzt nur κ_t auf Y. Sie erzeugt **keine** zusätzliche Gleichung auf Ω.

**Übernommen / hergeleitet:** DV §1.1 bis zur Dimensionsabschätzung und Opus A2:

    b ≤ j(U),    P₁K₀ ⊂ K₁^Ω,
    dim K₁^Ω ≤ j(U)+b.

Die Auswertung von K₁^Ω bei generischem v hat Kern (v×z)K₀, also Rang höchstens j(U). Ferner W(V)⊂P₁K₁. Für u=4 ist W(V)_Y=0 und bereits K₁=K₁^Ω (die Auswertung liegt in den Syzygien von U; auf Y bleibt nach der κ-Teilbarkeit nur null). Evaluation von W(V) hat Rang h−5. Also für u=4

    h−5 ≤ j(U) ≤ 3.

nicht h−5≤b.

**Nachgerechnet (Gegenprobe M, `counter.py`):** F₂^Ω mit 22 Stellen und U_r=span der Indikatoren dreier disjunkter Träger, Längen 2,3,3, verbleibende 14 Stellen null. Die ersten beiden linken Paare sind (2,1),(6,1), die nächsten zwei Dreier jeweils (1,2),(2,1),(4,1), übrige (1,2), in Fano-Bits 1,2,4. T₀=e₁·Indikator des Zweierträgers, T₁=e₂·Indikator. Es gelten

    u=3, rank C_Ω=19, b=0, j_roh,generisch=1, dim K₁^Ω=1.

Jeder Nichtnullvektor von U_r benutzt mindestens zwei verschiedene Normalen. (T=z_0T_0+z_1T_1) verletzt die behauptete Inklusion. Die generische Zahl j im Modell ist der Rangdefekt des rohen ℓ(v)-Syzygienoperators (für dessen Minoren genügt die verwendete Erweiterung; hier zerfällt er in drei kleine Träger; der Zweierträger hat generischen Rang höchstens zwei und die beiden Dreier erreichen bei der gewählten Nichtbinärfarbe je Rang drei). C_Ω kann als Quotientenabbildung mit Kern U_r gewählt werden. Kein B-Faktor, kein H-Raum und kein Brent-System werden hier konstruiert; also **kein Gegenmodell zur ganzen 14.8**. Die absichtlich falsche Inklusion scheitert schon an diesem lokalen Modell mit richtiger Ω-Zahl und richtigem Ausgaberang.

### 1.2 u=3: h=8 fällt wirklich, ohne die Inklusion

**Hergeleitet:** Bei Sättigung acht ist der Rang-eins-Spann A⊗φ, mit binärer Rechtsform φ (DV §2.4). Für u=3 gibt es genau einen Zusatzblock; φ vernichtet alle reinen Richtungen. In einem geraden Dreier sind die drei φρ_t(z) gleich (die reine Differenz fällt weg), beim Einzelblock gibt es nur eine Form. Somit gemeinsame binäre Nullfarbe z* auf Y. Für jedes G=aφ mit a∈A und h=8 schreibe W_G=z₀T₀+z₁T₁. Auf Y kürzt man κ_t; folglich T*=z₀* T₀+z₁* T₁∈K₁^Ω. Bei b=0,j=1 hat dieser Raum Dimension≤1. Deshalb hat a↦W_{aφ}(z*)=T*(z*) Rang≤1. Wäre φρ_t(z*)≠0 an irgendeiner Ω-Stelle, hätte a↦ℓ_t(z*)×a φρ_t(z*) an dieser einzelnen Stelle Rang zwei (A_t rangzwei). Widerspruch. Also φρ_t(z*)=0 überall, auch Y. Brent fordert die innere Identität auf der nichtnulligen rechten Form φ. Ein einziger gemeinsamer innerer Nullpunkt macht das unmöglich. **h=8 fällt.** Dies ersetzt DV §3.3 im betroffenen u=3-Zweig.

### 1.3 u=3: h=7 in Sättigung acht, Y-Rang zwei

**Hergeleitet:** Sei E⊗φ=V∩(A⊗φ), dim E=2. Die Restriktion von H(v) auf ker φ ist Isomorphismus auf den festen 5-Raum, weil H(v) keinen Operator vom Rang≤2 enthält (ein solcher hätte eine Zeilenrelation vom Rang eins). Wähle feste Hebungen F₁,…,F₅ in V; dann ist H(v) der Graph von fünf a_i(v)∈E, H_i(v)=F_i+a_i(v)φ. Der einzige Zusatzblock liege an p. Rang zwei des Y-Fehlerbildes bedeutet p∉E und φρ(z)=L(z)≠0. Denn die zwei Rang-eins-Operatoren bilden das generische W-Bild (Schnitt H∩Eφ=0), und a↦p×a hat auf E Rang zwei genau für p∉E. Wähle innere Koordinaten L=z₀. Projektion π auf E längs p liefert an diesem Block

    a_i(v)=c_i+d_i·v₁/v₀,   c_i,d_i∈E,   d_i=π(F_i x₁).

Absorbiert man c_iφ in F_i, so folgt aus Minimalität von V, dass die d_i **ganz E** aufspannen (sonst h≤6). Für jedes i gilt die polynomiale Identität (z_0 W_{F_i}+z_1 W_{d_iφ}=0). Damit ist (W_{aφ}(0,1)=0) für jedes a∈E. Wenn φρ_t(0,1)≠0, müsste ℓ_t(0,1) parallel zwei unabhängigen a liegen. Auf Ω unmöglich; auf Y ist φρ(0,1)=0 bereits durch L=z₀. Brent-Widerspruch wie zuvor. Kein Gebrauch eines Zwei-Kanal-Formats für r_Y=2 und keine stillschweigende Anwendung des A1-Registers von Opus.

**Hergeleitet:** r_Y=0 fällt bei h=7, u=3, b=0: dann W(V)⊂P₁K₁^Ω und dessen generischer Rang≤1, aber h−5=2. Bei h=7,V_sat=7,r_Y=2 bleibt der alte, K₁-freie Test DVR §4 (Opus A17, übernommen). Damit bleibt bei u=3 für h=7 nur r_Y=1, einschließlich Sättigung acht.

### 1.4 h=6 und die Grenzen der Voraussetzungen

**Übernommen mit Herleitung der Übertragung:** Der generisch eindimensionale W-Bildraum bei h=6 hat primitiven polynomialen Erzeuger Grad 0 oder 1, da c≤4 mindestens zwei unabhängige skalare Multiplikate erzwingt. Im linearen Zweig ist H=H₀+⟨v₀G₀+v₁G₁⟩, W_{G₀}=z₁T,W_{G₁}=z₀T. Bei ganz reinem Y genügt DV §5, **G1** aus Opus §1.5: alle 1495 Tafeln ohne Ω-Bedingung haben keinen vollen Brent-Spann. Die Erzeugung benutzt B*≥23 (23 reine Richtungen), nicht „alle Y sind Graphpaare“; u=3 mit reinem zusätzlichen Block hat dieselbe notwendige Y-Potentialhülle. Deshalb trägt G1 auch für u=3 mit reinem Y. Im nichtreinen linearen u=3-Zweig bleibt DVR §2 (Opus A15). Im nichtlinear gemeinsamen quadratischen Zweig können die mindestens zwei unabhängigen Skalare ohne gemeinsamen linearen Faktor an Y nur zusammen mit k_t=0 auftreten, da κ_t jeden Fehler teilt. Der konstante gemeinsame k liegt somit direkt in K₀. Für b=0 unmöglich; für u=4 gilt der alte quadratische Ausschluss von DV §5 (A10), ohne die falsche Inklusion. **Nachgerechnet:** Ich wiederhole G1 mit den unveränderten 1495-Eingängen aus DV `h6lin/search.py`, und lasse in `h6lin/check.cpp` genau die eine Ω-Normalengleichung weg (ZIP: `h6search.py`, `h6ypure.cpp`, beide aus DV am Lesestand, mit der genannten Änderung). Ausgabe: 1495 Modelle, Brent-voll 0. Die übrigen h=6-Register werden nicht neu gerechnet; sie stützen sich auf die vorgenannten Gegenlesungsresultate.

## 2. u=4: Sättigung acht wird auf genau einen kleinen Rechtsformfall reduziert

### 2.1 Sichtbarer Quadrikschlüssel

**Hergeleitet:** Sei h≥7 in Sättigung acht, u=4. A⊗φ∩V enthält mindestens zwei unabhängige aφ. Da Y rein ist (DV §1.2), gilt φρ_t≡0 auf Y. Aus den zwei Kreuzprodukten ℓ×a φρ, ℓ×b φρ lassen sich die drei Koeffizienten von ℓ φρ linear zurückgewinnen. Deshalb gehören alle neun skalaren Koeffizientenspalten des quadratischen Vektors

    q_t(z)=ℓ_t(z) φρ_t(z).

zum *selben* U_r. Damit haben die Ω-Zeilen q_t, aufgefasst als neun Bits, Spann von Dimension≤4. Der rechte Projektionstensor einer Ω-Stelle ist (A,φB); nur 42·3=126 aktive Typen. Bei Φρ=0 ist der projizierte Faktor null, bei nichtnulliger Φρ und Rang zwei A bestimmt q den aktiven Typ eindeutig (primitiver Vektor ℓ und binärer Linearfaktor).

**Hergeleitet / nachgerechnet (`phitest.cpp`):** Alle von bis zu vier auftretenden q erzeugten Räume werden erzeugt; für jeden Raum wird der Spann sämtlicher in ihm liegender projizierter Produkte auf Zugehörigkeit der drei Brent-Ziele getestet. Dies ist monoton: tatsächliche Auswahl durch ihre volle Hülle ersetzen kann nur helfen. Die Dimension≤3 genügt nie. Bei Dimension vier sind 1890 *verschiedene* Räume möglich. Damit spannt der sichtbare q-Schlüssel tatsächlich ganz U_r auf. Die fünf Bahnen unter GL₃ außen und GL₂ innen sind in `phi.py` durch Orbitabschluss mit den jeweiligen expliziten Generatoren nachgerechnet. Kein Symmetrieargument ohne Registerabgleich.

### 2.2 Der richtige K₁^Ω lässt sich aus q rekonstruieren

**Hergeleitet:** Über generischem F sind die drei q(v)-Komponenten unabhängig: andernfalls wäre ein Linearfaktor·φ in der formalen S-Präsentation null (J=HP₁, Torsionsfreiheit in DV §3.1 und k_H=m). Die drei Kreuzprodukte q(v)×a, a∈A, ergeben daher drei unabhängige Syzygien von U. Weil j(U)≤3, erzeugen sie **alle**. Im q-Koordinatenraum ist somit K₁^Ω genau der Raum der vektoriellen linearen Polynome, deren Wert im F-Spann dieser drei quadratischen Vektoren liegt. K₀ ist dieselbe Bedingung für konstante Polynome. Diese Beschreibung schließt μ nicht aus, sondern rekonstruiert ihn aus seinen Rohkoordinaten.

**Nachgerechnet (`phi.py`):** Als binäre Zeilenbasis des q-Raums genügen vier unabhängige q-Zeilen, auch wenn sie in der wirklichen Auswahl andere Erzeuger besitzen. Die Auswertung in GF(512), Minimalpolynom x⁹+x⁴+1, prüft die Mitgliedschaft exakt (maximaler Minorgrad≤7 für lineare Fehler). Irreduzibilität durch alle möglichen monischen Teiler bis Grad 4. Bestimmt wird P₁K₁^Ω und die Menge a∈A mit W_{aφ} darin:

| q-Bahn (Anzahl Räume) | b | dim K₁^Ω | dim erlaubte Rang-eins-Außen | Folgerung |
|---:|---:|---:|---:|---|
| 504, 504, 504 | 0 | 1 | 1 | kleiner als 2, fallen |
| 252 | 0 | 2 | 2 | sieben mögliche aktive Zeilen; Entfernung der Normalenklasse 4 senkt q-Rang von 4 auf 3 |
| 126 | 0 | 2 | 2 | neun mögliche aktive Zeilen |

**Hergeleitet:** Bahn 252 fällt am Ein-Normalen-Verbot DV §3.1: der Rangverlust nach Entfernung genau dieser Normalenklasse liefert ein Nichtnullwort des vollen U_r, das ausschließlich dort getragen ist. Dass wir eine Obermenge realer Stellen betrachten, ist konservativ, denn die realen q-Zeilen erzeugen ja weiterhin den Viererraum. h=8 wäre Aφ∩V=Aφ mit drei Außendimensionen, fällt in allen fünf Bahnen. Bei h=7 bleibt nur Bahn 126, E=⟨1,2⟩. Für sie liefert `phi.py` die exakten zwei linearen Rohkanäle T_a,T_b und die beiden Fehleridentitäten

    W_{e₁φ}=z₁ T_b,    W_{e₂φ}=z₀ T_a.

Beide T liegen ganz auf Ω; es wird kein k≠0 erdacht. **Insbesondere ist b=0 in dieser Lage, nicht b≥h−5.**

### 2.3 Voller Siebenerraum zur letzten q-Bahn

**Übernommen mit unabhängiger Nachrechnung der Klassen:** Setze X₀=ker φ. Restriktion identifiziert H(v) mit dem festen 5-Raum W₅. In der Normalform von Opus sat8 §1 besitzen die 5 Hebungen F_i zusammen mit φ 16 rechte Koordinaten, genau zwei Beziehungen

    X={(y_i,s): τ_k(y)=c_k s, k=1,2},
    F_i(y,s)=y_i,   (aφ)(y,s)=a s.

Der Spaltenraum M⊂F₂⁶ des τ-Büschels hat Dimension≤5. Er muss zwei unabhängige Zeilen, generischen Rang drei und reine Hülle≥23 besitzen. Die neue `normalcheck.py` zählt alle 2823 Unterräume der Dimension 1…5 ohne die alten Register. Für genau 189 treffen die Bedingungen zu; sie sind exakt die Vereinigung der Bahnen von ⟨1,2,32⟩ und ⟨1,2,4,8⟩ in der Opus-Bitkonvention. Wir benutzen **alle** 189 und alle vier c, keine Reduktion nach E-Stabilisatoren.

**Hergeleitet:** W_{F_i}∈P₁⟨T_a,T_b⟩. Durch Konstantenbasiswechsel F_i→F_i+aφ mit a∈E können die Koeffizienten zu z₁ T_b und z₀ T_a entfernt werden. Die Normalform bleibt erhalten, nur c ändert sich (ohnehin alle vier). Somit je F_i genau zwei freie Fehlerbits. Der Rangnull-Produktspann W₀ enthält alle reinen Y-Produkte und alle Ω-Produkte mit φρ=0, denn letzterer impliziert W_D=0 und somit W_{F_i}=0 (die zwei Kanalidentitäten sind unabhängig). Für jeden der neun aktiven Projektionstypen und jede Wahl der Fehlerbits werden beide rechten Koeffizienten der fünf F_i aus ℓ×F_iρ=W_{F_i} bestimmt. Ein Lösungspaar ist eindeutig modulo λ_iℓ; die zwei τ-Gleichungen je rechter Koeffizient werden ausgewertet. Differenzen zulässiger Hebungen liegen in W₀, daher genügt pro Typ eine Hebung im Quotienten. Die 42 Ziele müssen dort im Spann dieser höchstens neun Zeilen liegen.

**Nachgerechnet (`sat8.py`):** 189·4 Modelle, jeweils 2¹⁰ Tafeln, insgesamt 774144; **keine** mit sämtlichen Zielrichtungen. Dies entscheidet die Sättigung acht für u=4 einschließlich h=7 ohne Ω-Normalität.

## 3. Neue gemeinsame Siebener-Normalform mit μ

### 3.1 Die drei Klassen linearer/quadratischer Fehler

**Hergeleitet:** Für u=3, b=0,j=1, h=7,r_Y=1 ist der gemeinsame Fehler des Zusatzblocks (DVR (1)) p×Gρ(z)=d L_G(z) mit fester binärer Richtung d≠0. Begründung: Mindestens einer der Rang-eins-Operatoren ist aktiv und seine Nichtnullspalte hat feste Richtung p×a; die Y-Matrix hat Rang eins generisch. Kürzung von κ in W=z₀T₀+z₁T₁ liefert ein festes T∈K₁ mit T_Y=κd, von dem alle Y-Werte Linearmultiplikate sind. Der verbleibende P₁K₁^Ω ist bei b=0,j=1 höchstens eindimensional als Grundkanal; er muss vorhanden sein, da h−5=2. Damit

    (31) W_G=L_G(z)T(z)+M_G(z)T′(z),   T′_Y=0,
         L_G,M_G∈P₁(z).

T,T′ sind am generischen v und bei ω unabhängig: T_Y≠0, T′_Y=0; bei ω folgt Unabhängigkeit auch aus dem Rang von W auf V und der Dimension des ursprünglichen H(ω). Dies ist genau die von Opus vorgeschlagene μ-Ersetzung, ohne k≠0.

**Hergeleitet:** Für u=4, h=7, V=V_sat der Dimension sieben, gilt j(U)≥2. Der Fall j(U)=3 ist hier unmöglich. Dazu die Klassifikation aus DV §4 (Opus A9): U=⟨Q_R⟩⊕L P₁ in drei äußeren Variablen, die drei Syzygien sind die Koszul-Syzygien von L P₁. Diese Klassifikation benutzt nur den straffen kubischen Kern und die Primitivität von R∧Q_R. Die Koszul-Hebung kann elementar nachvollzogen werden: aus X₀Q₁₂+X₁Q₀₂+X₂Q₀₁=0 folgt modulo X₀, dass Q₀₁=X₁L₀ und Q₀₂=X₂L₀ modulo X₀; nach Subtraktion erhält man X₀L₁ bzw. X₀L₂, und die Dreiecksrelation bestimmt Q₁₂. Für die lineare Stufe dieselbe Rechnung mit Grad null statt Grad eins. Damit werden die beiden Korrekturen durch Q_R und R-Vielfache entfernt, und X_i f_j=X_j f_i im freien Modul liefert f_i=X_i L. Die vorgelagerte Rang-eins-Klassifikation der drei Keilbilder wird aus DV übernommen (Opus A9).

Im generischen H-Rahmen entspricht L einer rechten Form ψ (J=HP₁ und k_H=m). Für jeden G∈V erfüllt der Rohfehler als Syzygie von U dann

    W_G(v)_t=ℓ_t(v)×r_G · ψ(ρ_t(v)).

Hier wurde die gemeinsame Rahmenskalierung zurückgenommen: normalisiert ist der Syzygienwert L_t(a_t×r_G), roh λ_t-mal dieser Wert. Daher G−r_Gψ∈H(v). Für Rang-eins-G ist die Differenz vom Rang≤2, also null. **Alle Rang-eins-Operatoren in V müssten dieselbe Rechtsform haben.** DV §2.4: in Sättigung sieben sind bei D₂ die beiden Rechtsformen unabhängig, bei D₃ die drei; widerspricht der Forderung. Also j(U)=2.

Bei b<j(U)=2 bleiben b=0,1. Falls b=0, ist dim K₁^Ω≤2 und wegen h−5=2 gleich zwei. Falls b=1, enthält K₁^Ω das zweidimensionale P₁k (generischer Rang eins), und muss mindestens eine zusätzliche Richtung T enthalten. Wegen dim K₁^Ω≤3 reicht genau diese. Also

    (40) W_G=L_G T+M_G T′,   T,T′∈K₁^Ω, b=0;
    (41) W_G=L_G T+P_G k,    T∈K₁^Ω, k∈K₀, b=1.

Dabei L,M linear, P quadratisch; alle Wertzuordnungen sind binär linear. T ist **nicht** auf Normalenwerte eingeschränkt; nur k_t=χ_t N_t ist normal. Die Nummern 31/40/41 sind die Programm-Modi, keine neuen Profilnummern.

### 3.2 Binäre Modelltafeln und Rang-eins-Schnitt

**Übernommen / nachgerechnet:** Für V=V_sat mit h=7:
- D₂: F₀,…,F₄ und G₅=aφ₁,G₆=bφ₂. Die Relationsform e_iᵀF_i=α_iφ₁+β_iφ₂ für i=0,1,2, mit den sieben Möglichkeiten aus DV §6.3. `normalcheck.py` rechnet B* dieser sieben Tafeln wörtlich: 23,23,22,22,21,23,22 in der dort notierten Reihenfolge. Übrig genau same(7,7), diff22(3,5), diff23(3,7), α=β=0. Die rechte Form 1 und 2 sind unabhängig.
- D₃: G_i=e_iφ_i, drei unabhängige rechte Formen, vier F. Eine Relation der F-Zeilen, Rang drei oder Rang zwei, im zweiten Fall Nullrichtung 3 oder 7. Die drei Normalformen aus DVR §3.1 werden benutzt.
- u=3,h=7,V_sat=8, r_Y=1: zwei unabhängige Außendimensionen einer gemeinsamen Rechtsform φ, Modell shared. Die 189 τ-Tafeln und vier c aus §2.3 reichen wieder; E auf ⟨1,2⟩ normiert.

**Hergeleitet:** Kein Nichtnulloperator vom Rang≤2 liegt in H(v), auch nicht in H(ω). Daher bilden in D₂ die beiden Operatoren das generische Bild W(D₂) vom Rang zwei. In D₃ gilt dim H∩D₃=1, alle drei Zweierunterräume injektiv, also erzeugen auch hier W(D₃) das ganze W-Bild. Im shared-Fall gilt dasselbe für Eφ. Diese Aussagen gelten an ω ebenfalls. Folglich müssen die entsprechenden zwei Zeilen (L,M) bzw. (L,P) an den zwei oder drei Rang-eins-Spalten für **jeden erforderlichen Zweierminor bei ω Rang zwei** haben. Das ist der einzige Spezialfarbfilter, den der erste Registergenerator benötigt.

### 3.3 Projiziertes Register (vollständig und bewusst gelockert)

**Hergeleitet:** Pro Modell projizieren wir zuerst nur auf die s bzw. in shared auf die eine unabhängige rechte Form. Für jede Kombination von L_i,M_i bzw. P_i auf den Rang-eins-Operatoren, i=1,…,s, gelten die obigen Zweierminoren. Innerer GL₂-Wechsel bringt das erste nichtnullige L_i nach z₀, das erste davon verschiedene nach z₁. In Modus 31/40 darf M→M+L gesetzt werden, in 41 P→P+ℓ L mit ℓ beliebig binär linear (T→T+ℓ k). Diese Normalisierungen sind echte Änderungen der Kanalbasis. Keine Annahme einer konstanten ξ.

In jedem Modus zählt der Prüfer zu jeder der 42 binären Rang-zwei-Linksmatrizen A alle acht lokalen linearen Lösungen T (und T′) von ℓ·T=0, bzw. bei 41 k∈{0,N}. Für jedes projizierte rechte Paar b mit seinen 2s bzw. 2 Bits berechnet er W_{G_i} direkt als (ℓ×a_i) φ_iρ. Es wird nur die exakte Gleichheit mit den gemeinsamen L/M/P-Werten zugelassen. Bei Modus 31 wird der eine Zusatzblock an p und d mit seiner projizierten rechten Form gewählt, L_i so dass (p×a_i) φ_iρ=d L_i. Unsichtbare projizierte φ-Koordinaten, deren Rang-eins-Punkt p ist, werden durch eine reine p-Verschiebung auf null gesetzt. Diese Verschiebung existiert in den Modellen: vor dem Hebungswechsel kann man alle F-Werte null wählen und nur die passende φ_i ändern (die Relation hat RHS null); nach dem Hebungswechsel bleiben diese F-Werte parallel p. Im shared-Fall gibt es keine unsichtbare φ-Koordinate.

Eine tatsächliche Einzel-/Dreier-Stelle wird stets von der Hülle beider κ=z₀,z₁ am Zusatzblock mit demselben repräsentativen ρ erfasst, denn die Stelle bei κ=z₀+z₁ ist deren Summe. Beim Dreier sind reine Verschiebungen zugelassen. Für einen Einzelblock wird dadurch **mehr** erlaubt; im Schlüsseltest wird entsprechend der zweidimensionale Y-Fehlerrowraum abgezogen. Diese Lockerung arbeitet niemals gegen das hypothetische Verfahren.

**Hergeleitet:** Die projizierten Kanalwerte der D-Operatoren sind feste Binärvektoren der Dimension 4 (zwei lineare Kanäle) bzw. 5 (linear-quadratisch). Für die Ergänzung F_i dürfen ihre Werte modulo der binären Spanne der D-Werte gewählt werden: eine Addition von D-Operatoren an F_i ist ein zulässiger Hebungswechsel. Die Relation auf X₀ bleibt; die RHS der ursprünglichen Relationsformen auf X ändert sich durch die entsprechende φ-Linearkombination. Die Aufzählung führt sämtliche möglichen RHS mit: bei D₂ je Bit einer Relation e_i F_i genau dort, wo der zugehörige Rang-eins-Punkt a_i oder b_i diese Koordinate enthält; bei D₃ alle acht RHS; bei shared alle vier c. Somit sind die Hebungswechsel nicht durch „RHS=0“ nach der Reduktion eingeschränkt. Pro F_i werden alle Werte in einem linearen Komplement des D-Wertraums erzeugt. Auch ein binär abhängiger D-Wertraum wird nicht verworfen.

**Nachgerechnet (`fullgen.py`):** Die projizierte Brent-Zielbasis muss im Spann aller zulässigen Ω-Produkte plus aller reinen Y-Produkte und ggf. der zwei Zusatzblockprodukte liegen. Diese notwendige Bedingung reduziert auf 638 verschiedene projizierte Fehlerkarten (656 Metadatenmöglichkeiten, mehrere davon gleiche Produktkarte). Sämtliche verbleibenden Metadaten werden im letzten Schlüsseltest geführt. Der Generator erzeugt aus freien binären Ortsdaten; keine alte Endliste wird als Vollständigkeitsbeleg geladen.

## 4. Vollständiger Produktspanntest und gemeinsamer K-Schlüssel

### 4.1 Voller rechter Raum

**Hergeleitet:** Wir rechnen im jeweiligen 14-dimensionalen X (kodiert durch 15–17 Koordinaten und die echten Relationszeilen). W₀ ist die Hülle aus
1. allen reinen Y-Produkten, für die F_iρ parallel p und die Rank-one-Bedingungen erfüllt sind;
2. allen Ω-Produkten mit projizierten rechten Koordinaten null und allen F_iρ=λ_iℓ.

Bei (2) gilt wegen der generischen Rang-zwei-Matrix der D-Fehlerwerte tatsächlich W_F=0; alle Lösungen des quadratischen Kreuzproduktkernproblems sind λ_iℓ. Bei rang-eins A=pκ ist „W_F=0“ gleichwertig damit, dass die beiden F_i-Rechtswerte parallel p sind. Beide Produktmengen werden durch lineare Kerne ohne Faktorsuche erzeugt. W₀ ist eine **Obermenge** der reinen Produkte, die im wirklichen Verfahren verwendet werden.

Für einen aktiven Ω- oder Zusatzblock-Typ A,b und eine Wahl der Ergänzungsfehler werden die beiden F_i-Rechtswerte aus 9 binären Kreuzproduktkoeffizienten rekonstruiert. Die Freiheitsgrade sind λ_iℓ bei Ω bzw. zwei freie Skalare in p bei Y. Man setzt sie in die 1–3 Relationszeilen für die beiden rechten Koeffizienten ein. Wenn keine Lösung existiert, fällt der Typ; sonst genügt modulo W₀ eine einzige Hebung, da jede Differenz W=0, projizierte Rechtskoordinaten null und die homogene Relationsbedingung erfüllt. Die 42 Brent-Zielrichtungen werden im selben Quotienten berechnet. Kein einzelner Normalenschnitt ersetzt das volle Ziel.

**Nachgerechnet (`full.cpp`):**

| Modell | 31 Karten / volle Treffer | 40 Karten / volle Treffer | 41 Karten / volle Treffer |
|---|---:|---:|---:|
| same | 108 / 2016 | 18 / 0 | 13 / 2304 |
| diff22 | 68 / 784 | 18 / 80 | 9 / 448 |
| diff23 | 68 / 864 | 18 / 160 | 9 / 768 |
| D3-3 | 39 / 0 | 45 / 0 | 15 / 0 |
| D3-2-3 | 39 / 0 | 45 / 0 | 15 / 0 |
| D3-2-7 | 39 / 0 | 45 / 0 | 15 / 0 |
| shared | 12 / 0 | — | — |

Insgesamt 63 317 504 kleine Ergänzungsprüfungen, 7424 Treffer nach universellem Zielspann. Diese sind **keine Verfahren**, nicht einmal vollständige Ausgabemodelle. `refine.py` berechnet zusätzlich H-Spezialrang und Koeffizientenspann (16 alte diff22-Tafeln würden daran entfallen); der Endlauf behält absichtlich **alle** 7424. Der Ausschluss hängt an keinem der dortigen Zusatzfilter.

### 4.2 Gemeinsame Ω-Auswahl ohne 19er-Lift

**Hergeleitet:** Für die Moden 40/41 sind die Rohkoeffizienten von T,T′ bzw. T,k auf Ω im U_r. Für 31 ist T′ ganz auf Ω, und der Wert von T modulo dem (hier vergrößerten) Y-Wertraum span⟨d z₀,d z₁⟩ hat ebenfalls jede skalare Koordinatenspalte in U_r. Daher besitzt jede wirkliche Ω-Auswahl einen **gemeinsamen** binären Schlüsselraum

    Z=⟨z_t : t∈Ω⟩,    dim Z≤u.

Wir verwenden 12 Bits: sechs für T (gegebenenfalls nach Y-Reduktion), sechs für T′ (bei 41 nur drei für k). Der Schlüssel eines aktiven Typs ist von seinen gewählten Rang-eins-Werten eindeutig bestimmt: L/M bzw. L/P sind an einem Zweierminor über F(ω) unabhängig, daher kann kein zweites verschiedenes polynomialeres Paar denselben Fehler liefern. Jeder W₀-Ω-Typ mit projizierten Koordinaten null hat Schlüssel null; der Zusatzblock wird in der Rechnung mit Schlüssel null erlaubt. Die Hebungen aus §4.1 ändern den Schlüssel nicht.

**Hergeleitet:** Es reicht, für jede der 7424 Tafeln zu entscheiden, ob *irgendein* von Kandidatenschlüsseln erzeugter Raum Z mit dim≤u die Zielbasis im Quotienten W₀ enthält, wenn man alle zu Z passenden aktiven Kandidaten zulässt. Dies ist schwächer als DVR (2): keine Produktzahl, kein voller 19er-Ausgaberang, keine gemeinsame Auswahl der sieben Y-Pfadräume, keine Frobenius-ξ-Bedingung. Enthält der größere Spann die Ziele schon nicht, fällt das wirkliche Verfahren. Zusätzlich werden nur drei notwendige Rohbedingungen am **sichtbaren** U-Teil getestet:
- mindestens der zweite Kanal sichtbar, da sonst W(V)(v) höchstens Rang eins hätte;
- dim K₀,vis≤b und j_vis≤j(U), denn aus den linearen Funktionen auf Z entstehen tatsächlich in U_r liegende Wortvektoren (die wirklichen Schlüssel erzeugen Z). Für K₀ sind die zwei Bedingungen je Ω-Stelle a₀,t·k_t=a₁,t·k_t=0. Für j die generische Gleichung ℓ_t(v)·k_t(v)=0. Beide Rechnungen benutzen die **ganze Kandidatenhülle** als Eingabe und geben deshalb Untergrenzen für den Rangdefekt auf einer tatsächlichen Auswahl mit demselben Z.
- keine sichtbare Wortfunktion nur auf einer Normalenklasse (DV §3.1); bei der ganzen Hülle wiederum konservativ.

**Hergeleitet:** Die Suche `key.cpp` beginnt mit Z=0 und dessen allen Nullschlüsselprodukten. Ist ein Ziel t noch nicht im Spann, eliminiert man es gegen den vorhandenen Produktspann. Ein Nichtnullbit des Restes ist eine binäre Linearform, die den bisherigen Spann vernichtet, aber t nicht. Jede erfolgreiche Erweiterung muss einen Kandidaten enthalten, dessen Rest an diesem Bit nichtnullig ist. Man verzweigt über dessen Schlüssel, schließt alle Schlüssel im vergrößerten Z ein und benutzt deren ganze Produktspannen. Das Bit mit den wenigsten Schlüsselgruppen wird gewählt. Ein Erfolg Z kleinerer Dimension wird nur dann angenommen, wenn die drei Rohbedingungen dort erfüllt sind; sonst werden sämtliche weiteren Schlüssel als Erweiterung versucht (eine größere wirkliche Auswahl könnte die lokale Lage verbessern). Abbruch bei Key-Dimension u; doppelte Räume werden über ihre sortierte Elementliste entfernt. Damit wird kein tragender Schlüsselraum übersprungen: für jedes tatsächliche Z lässt sich bei jeder Stufe eine Verzweigung mit einem Schlüssel aus Z nehmen. Keine Suchkappe, keine Zeit- oder Knotengrenze. Generische Rangrechnung über GF(8192), irreduzibles Polynom x¹³+x⁴+x³+x+1, weil die Minoren des linearen Operators Grad≤3u≤12 haben. Die j- und Normalenfilter sind für den Endausschluss tatsächlich nicht nötig (keine von ihnen abgewiesene erfolgreiche Zielauswahl).

**Nachgerechnet:** Nach dem vollen Durchlauf:

| Modell/Modus | Tafeln | Endrest | Suchzustände |
|---|---:|---:|---:|
| same 31 | 2016 | 0 | 148515 |
| diff22 31 | 784 | 0 | 334624 |
| diff23 31 | 864 | 0 | 74041 |
| diff22 40 | 80 | 0 | 865472 |
| diff23 40 | 160 | 0 | 67760 |
| same 41 | 2304 | 0 | 497604 |
| diff22 41 | 448 | 0 | 45600 |
| diff23 41 | 768 | 0 | 181928 |

1728,192 bzw. 2304 Zielauswahlen im gleichen-Punkt-Modus 31, diff23 31 und same 41 scheitern zusätzlich an der sichtbaren **Untergrenze** für b. Das ist die korrigierte Verwendung von K₀: nicht „T′ ist normal“, sondern „zu viele völlig feste Normalensyzygien entstehen im gewählten sichtbaren Wortspan“. Alle 7424 Tafeln sind damit negativ. Es ist nicht erforderlich, die Ausgabereihen C_t der 19er-Ausgabe zu rekonstruieren.

## 5. Gegenproben, Reproduktion, Bilanz

**Nachgerechnet:**
- `counter.py`: lokaler echter μ-Kanal mit b=0,j=1 in 22 Ω-Stellen, falsche Inklusion widerlegt als lokale Aussage; kein ganzer 14.8-Zeuge. Zudem Irreduzibilitätskontrolle für GF(8192).
- Bewusste Verfälschung `key weak-b`: man entfernt nur die b-Obergrenze in Modus 31 (sonstige Schlüssel- und Zielbedingungen bleiben). Die Tafel 36, Metadaten 0, Modell 26, Ergänzung 23 erhält wieder eine Zielauswahl mit Schlüsselraum {0,40,192,232,325,365,389,429}. Damit unterscheidet der Prüfer die falsche Abschwächung tatsächlich. Dieser Zeuge erfüllt **nur den gelockerten gemeinsamen Produktspanntest**; kein Verfahren der Länge 69. Er verletzt b=0 und wird nicht als Gegenbeispiel zur 70 ausgegeben. Unabhängig vom C++-Lift rekonstruiert `witness.py` die affinen Lösungsräume durch eine einzige wörtliche binäre Gleichungsmatrix auf beiden rechten Koordinaten, spannt ihre Produkte auf und misst den Zeugen: alle 42 Ziele im Produktrang 116, 19 erlaubte aktive Zeilentypen, sichtbares b=1. Das bestätigt die Ursache, nicht die Existenz eines 69ers.
- `normalcheck.py`: unabhängig erzeugte 2823 Büschel-Spaltenräume liefern exakt 189 zulässige; die sieben D₂-Residualtafeln werden direkt über die Pv-Räume und den tatsächlichen Tensor-Spann nachgerechnet, 23 nur in den drei benutzten Modellen.
- Die Spezialfarbdiagnose in `refine.py` kann weggelassen werden: **alle** universellen Treffer werden ohnehin weitergegeben. Der Ausgang hängt nicht von der dort ermittelten 16er-Reduktion ab.

**Nachgerechnet:** ZIP enthält eigene Programme, `run.sh` (POSIX, kein pipefail), deterministische Textreferenzen, SHA256SUMS. Kein kopierter fremder Bericht; nur für G1 die beiden eigenen alten DV-Programme mit der expliziten Ω-Lockerung. Es werden höchstens zwei einzelthreadige Prozesse gleichzeitig verwendet; PYTHONSAFEPATH=1. Laufzeit des frischen Referenzlaufs: 160 s (2 min 40 s, vollständiger Lauf mit allen 14 Referenzvergleichen einschließlich G1 und unabhängiger Mutantenrechnung). Rückgabecode 0; die Prüfer vergleichen zeichengenau gegen alle Referenzen. Bei Abweichung stoppt das Skript. Kein Zufall, keine Kappen, keine fremde Recheninstanz.

**Hergeleitet:** Damit sind **alle hier aufgetragenen Restlagen** unter §0 ausgeschieden. Opus A2 bleibt als *falsche lokale Inklusion* stehen, wird aber für diese Folgerung entbehrlich. Der kleine Gegenzeuge ist gerade der Grund, den neuen Kanal sauber mitzunehmen. Es gibt keinen gefundenen Gegenzeugen zum vollständigen 14.8-Profil.

**Beleggrenze (übernommen):** Nicht erneut kontrolliert: die alten vollständigen Sättigungs-Enumerationen DV §2 und die geometrische Eingangsableitung der drei D₃-Normalformen; die übrige alte h=6-Kette (G1 neu nachgerechnet) sowie DVR §4 r_Y=2 in Sättigung sieben; andere Blätter der 70 und (IH₁₄). Für die 70 muss weiterhin die separate Abnahme von H6 u=1, den übrigen H6-/14.3-Eingängen und diesem Bericht erfolgen. Kein Claim zur Lean-Fertigkeit, keine Statusänderung in stand.yml.

**Vermutet (Lean-Nutzen):** Der neue Kern ist wesentlich kompakter als das alte Normalen-/Fano-Endregister: ein lokaler Dreiraum, zwei Arten von Zweikanal-Büscheln, generische Rang-eins-Schnitte und ein einziger gemeinsamer Key-Spann-Test. Die 63-Mio.-Tafelzahl ist noch kein guter `decide`-Eingang; die 7424 universellen Treffer und die Schlussrekursion sind das deutlich kleinere Zertifikat. Sinnvoll wäre eine weitere Gegenlese mit besonderem Blick auf das Wegquotientieren von W₀, die Hebungswechsel samt RHS und den Vollständigkeitsschluss der Key-Suche. Für die formale Einreichung sollte Opus den h=6-Transfer G1 und die übernommenen D₃-Normalformen explizit in die Wegdatei aufnehmen.
