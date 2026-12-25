Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H6: der Sechzehnerrand zerfällt in vier skalare Viererzyklen

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

**Lesestand:** [fe7595fd022a2ce2e17c255bea2bc72af4b01d02](https://github.com/Justus42/matmul-rank-n2m/commit/fe7595fd022a2ce2e17c255bea2bc72af4b01d02), erster Commit auf main mit erkundung/char2-allgemein/auftrag-chatgpt-14-3-h6-sechzehn.md. Die Dateihistorie liefert genau diesen Eintrag; am Elterncommit 8454736ccae5c625ce8572f347eac77ded64b50e liefert die Datei HTTP 404. Nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz F (Zyklenzerlegung):** Jede direkte, an allen Farb-Punkt-Stellen saturierte Koeffizientenkonfiguration mit a=4 und 16 Ω besitzt eine gemeinsame Basis von M, in der sie aus vier skalaren Viererzyklen besteht. | hergeleitet, vollständig nachgerechnet (§2–3) | F₂, A=F₂³, dim M=4, u=(8,8,8), voller Normalenrang. 3.510 zulässige reduzierte Konfigurationen, alle simultan zerlegbar. |
| **Satz G (reiner Skalarzyklus):** Liegen alle reinen K-Pfade in einer Farbe und ist ein Skalarzyklus rein, erzwingt er eine nichttriviale Relation im ursprünglichen Produktspann. | hergeleitet (§4) | Punktdirektheit f₁≤1, einfache Punktfasern. |
| **Satz H (zwei billige Farben):** Alle rohen Zyklusresiduen über gemeinsamer K-Ebene, modulo denselben vier K-Paarprodukten und derselben Einzel-Y, liegen in einem Raum von Dimension höchstens zwei. | hergeleitet, vollständig nachgerechnet (§5) | native P, fremde R,S, zwei billige kollineare Vergleiche, verschiedene K-Richtungen; alle Punktlagen einschließlich R=S. |
| π′=1, (0,1,0), β=(9,9,8), κ₀=13,14 | **ausgeschlossen**, hergeleitet/nachgerechnet | vier Skalarzyklen, H: 4>2 (§6.1) |
| π′=1, (0,1,0), β=(7,11,8), w=(7,9/10,8), κ₀=14 | **ausgeschlossen**, hergeleitet/nachgerechnet | eine transversale Farbe, mindestens ein reiner Skalarzyklus, G (§6.2) |
| π′=2, (0,1,0), β=(9,9,7), κ₀=11,12 | **ausgeschlossen**, hergeleitet/nachgerechnet | ein transversaler Paketkanal abgetrennt; H: 3>2 (§6.3) |
| π′=2, (0,1,0), β=(11,7,7), κ₀=12 | **ausgeschlossen**, hergeleitet/nachgerechnet | zwei transversale Paketkanäle abgetrennt; ein reiner Skalarzyklus genügt, G (§6.4) |

**Kernaussage (hergeleitet/nachgerechnet):** Alle vier in H6 §§5.2 und 6.1 genau benannten Randlagen fallen unter den dortigen Eingängen. Der Ausschluss liefert nicht lediglich ein Register von notwendigen Masken: Die 16 Ω werden gemeinsam in ihrem Koeffizientenbild erfasst, und daraus wird eine lineare Abhängigkeit der ursprünglichen Produkte erzwungen. R₂(14) ist kein Eingang. H6 bei θ≥2 und die anderen H-Zweige sind außerhalb des Auftrags. H6 selbst ist noch nicht gegengelesen; die Aussagen gelten relativ zu der dortigen Restreduktion.

## 1. Eingänge und tatsächliche Sättigung

**Übernommen.** Kurznamen und Quellen (unter erkundung/char2-allgemein/, soweit nicht anders angegeben):

- H6 = chatgpt-14-3-h6.md, §§1–3, 5.2, 6.1: Rahmen, Klassen- und Kerndaten, vier Restlagen. (IH₁₄), Lemma S, insbesondere f₁≤1, und Basisunabhängigkeit. r=69, m=14, A=F₂³, X=F₂¹⁴, E=A⊗X, K=ker ℰ. θ=1 ⇒ ℰ:X→A⊗M binär und surjektiv, M=F₂⁴, dim K=2. Für jede Ω mit linker Matrix (p,q) (p,q≠0, p≠q), r=p+q, gilt ℰ(x)=p⊗α, ℰ(y)=q⊗α, ℰ(x+y)=r⊗α.
- A/B = chatgpt-14-3-acht.md, §§2–3; Normalendirektheit und Punktpreis sowie opus-14-3-normalen.md, §§2.1–2.3 (A*, B′, Injektivitätskriterium I); Normalenrang zwölf nach opus-14-3-kappa.md §4.1. Die vier H6-Lagen haben die Kerndimensionen (2,2,0) mit verschiedenen Kerngeraden bzw. (0,4,0) oder (4,0,0), u=(8,8,8), s_c=0. Das Kriterium I gilt in allen vier Fällen.
- H5θ/GP = chatgpt-14-3-h5-theta-eins.md, chatgpt-14-3-h5-gleichpunktig.md (insbesondere Satz E). opus-gegenlesung-dot-h5-theta-eins.md Teil 1, §§5.1–5.2, 7.3, 9; H5 trägt nach Opus mit acht Präzisierungen, keine Ergebnisänderung. Teil 2 Punkt 1 (Rangvielfache drei unter gegenseitiger Sättigung) und Punkt 2 (volle Richtungsvergleiche brauchen rechte Lücke eins) gelesen. Ich benutze keinen der dortigen vermuteten Schlusssätze. Die hier benötigten Typen sind ausschließlich billige, bereits in H6 reduzierte Lagen.
- erkundung/moonshots/claude/opus-satz-k-d-allgemein.md, Sätze K und D, mit antigravity-gegenlesung-satz-k-d.md Teil 1 a–d (tragen, Präzisierungen insbesondere zu K.4). K benutzt die in θ=1 gegebenen Gewichte und die in H6 §2 durchgeführte Binaritätsreduktion; D liefert in H6 die κ₀-Schranken. Beide werden hier nicht neu gegengelesen. Der neue Ausschluss braucht keinen neuen D-Codepreis und keine Ranguntergrenze bei m=14.
- Paket- und Paarbasisform aus opus-14-3-theta.md §§1–3 und über H6 aus erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md §2 sowie fable-beweisarchitektur-m13.md §§3–6. Jede reine Pfadrichtung besitzt die beiden zugehörigen Paarprodukte. Die Y des Pakets können durch Abzüge geeigneter reiner Paarpartner in derselben linken Y-Matrix so gewählt werden, dass ihre Pfadbilder zu null summieren. In einer billigen Farbe darf die native Y-Rechte in ihrem K-Koset gewählt werden. Das sind Basisoperationen. Unter dem Eingang der Paarbasis sind die Paarglieder, aktiven Y und Ω des Verfahrens linear unabhängig.

**Hergeleitet.** Schreibe U_c=(id_A⊗ℰ)(D_c) für die Bildfarbhülle, S=Spann der sieben p²=p⊗p (symmetrische 3×3-Tensoren, nicht der symmetrische Quotient). Die einzigen skalaren Relationen der sieben p² sind Null und ihre Gesamtsumme. Setze M_{c,p}={a∈M: p²⊗a∈U_c}. Nach den Randdaten ist

    S⊗M = ⊕_{c,p} p²⊗M_{c,p},
    Σ_p dim M_{c,p}=8   (c=0,1,2).                            (1)

Sei n(p,q) der Nichtnullannullator von p und q in A*, identifiziert mit p∧q. Für jede rang-zwei-linke Matrix (p,q) setze Z_{p,q}=M_{0,p}∩M_{1,q}∩M_{2,p+q}. Das ist zunächst der ganze Koeffizientenschnitt, ohne rohe K-Hebung. Die tatsächlichen Ω-Werte an dieser Matrix sind unabhängig in Z_{p,q}, weil (I) die Abbildung der Rechten nach α injektiv macht.

**Hergeleitet.** Für feste Farbe und Punkt p ist der Punktpreis nicht nur eine Zahl: Aus A/B ist

    F_{c,p}: ⊕_{(p_0,p_1,p_2):p_c=p} Z_{p_0,p_1} → p^⊥⊗M_{c,p},
             (a_j)_j ↦ Σ_j n(p_0,p_1)⊗a_j                     (2)

injektiv. Seine Injektivität folgt aus (1) und der Identität n(p,q) ↔ p²+q²+(p+q)²: Ein Nullvektor liefert eine Summe in den direkten Farb-Punkt-Räumen; in einer zweiten Farbe kommen alle Punkte getrennt vor, also muss jedes a_j=0 sein. Schon für den ganzen Schnitt Z, nicht nur für gewählte Ω, gilt daher Σ dim Z≤16.

Weil es genau 16 unabhängige Ω gibt, ist jede Ungleichung Gleichheit. An jeder linken Matrix bilden die tatsächlichen α eine Basis des *ganzen* Z_{p,q}; jedes (2) ist ein Isomorphismus. Der volle Normalenspann ist Rang zwölf. Im Folgenden wird diese **punktweise** Sättigung S16 benutzt. Insbesondere kann man jede gewünschte Basis der Z benutzen, indem man innerhalb derselben linken Matrix linear umbasisiert. Die Rohhebung ist hierbei die wirkliche (eindeutig bestimmte) lineare Hebung aus dem ursprünglichen Verfahren; man erfindet keine zusätzlichen Ω. Ein nichttrivialer Nullsummenwiderspruch mit einer solchen Ω und Paargliedern widerspricht der Ausgangsunabhängigkeit.

## 2. Satz F: exakte Klassifikation des saturierten Koeffizientenbilds

**Hergeleitet.** Die folgende rein lineare endliche Frage ist unabhängig von β und K. Für a=4 seien 21 Unterräume M_{c,p}≤F₂^a gegeben, Σ_p dim M_{c,p}=2a je Farbe. Fordere (1) mit 6a statt 24, vollen Normalenrang 3a, Σ dim Z=4a und die Isomorphie (2) an jeder Stelle. Das sind genau die notwendigen Eingänge S16, erweitert um *keine* Hebungsbedingung. Bei a=2,3 werden die entsprechenden kleineren Zahlen verwendet.

Für einen Nichtnullwert v∈M definiere die Multiplizität ν(v)=Zahl der 21 Stellen, an denen v im lokalen Unterraum liegt. Aus Direktheit folgt ν(v)≤6: Wiederholung von v am selben Punkt in verschiedenen Farben oder eine Abhängigkeit der entsprechenden p² würde (1) verletzen. Wenn es a linear unabhängige v mit ν(v)=6 gibt, dann sind **alle** Unterräume gleichzeitig diagonal in dieser Basis. Denn die Summe der Dimensionen beträgt 6a und die Summe der gezählten Vorkommen der Basisvektoren ebenfalls 6a. An jeder Stelle sind diese Basisvektoren unabhängig, sodass kein Raum noch eine zusätzliche Richtung enthalten kann.

**Nachgerechnet (Satz F).** Die vollständige Aufzählung four.cpp zeigt, dass im Fall a=4 die Testmenge der zulässigen Systeme genau diese Eigenschaft hat. Die Zahl 3.510 zählt Systeme, wenn Farbe 0 wie unten beschrieben auf Orbits reduziert ist; nicht die Anzahl der globalen Isomorphieklassen aller Dreifarbsysteme.

| Prüfschritt | Anzahl |
|---|---:|
| Canonische Dimensionstupel der sieben Stellen von Farbe 0 (GL₃-Punktwirkung) | 33 |
| Vertreter der ersten Farbe, zusätzlich GL₄ und restliche Punktsymmetrie herausgenommen | 7.625 |
| Orbitgewicht dieser Vertreter | 12.739.322.771 |
| Vertreter mit genügend großem einseitigem Raum für Farbe 1 | 6.973 |
| zugelassene Paare (erste/zwei Farben, vor Mutualitätsfilter) | 775.731.927 |
| nach Mutualität, Direktheit beider Farben und oberem Budget der dritten | 3.781 |
| getestete Tripel nach Erzeugung der dritten Farbe | 3.781 |
| S16 (Direktheit, Normalenrang, O und Sättigung) | 3.510 |
| davon Rang der Werte mit ν(v)=6 gleich vier | **3.510** |
| Rest | **0** |

Verteilung nach Zahl der Werte mit ν(v)=6: 4:1752, 5:920, 6:576, 8:260, 15:2. In allen Fällen erzeugen diese Werte M; four.cpp prüft zusätzlich die vollständige Rekonstruktion aller 21 Räume aus den gewählten vier Vektoren und die Viererzyklusstruktur jeder einzelnen Basisrichtung.

**Hergeleitet, Vollständigkeit des Tests.**

1. Es gibt genau 67 Unterräume von F₂⁴ (1,15,35,15,1 nach Dimension). Das Programm erzeugt alle durch XOR-Abgeschlossenheit der 15-Bit-Masken. Die einfarbigen Dimensionsvektoren summieren sich zu acht. GL₃(F₂) darf alle Fano-Punkte gleichzeitig umbenennen, GL₄(F₂) darf die gemeinsame Koeffizientenbasis wechseln. Beide bewahren die gesuchten Eigenschaften. Die Dimensionstupel werden erst unter der Punktgruppe canonisiert. Für ein festes Tupel werden die Stellen in Reihenfolge absteigender Dimension (bei Gleichheit numerische Reihenfolge) gesetzt. Die 20.160 Abbildungen von GL₄ werden explizit als vier unabhängige Basisbilder erzeugt. Unter dem Stabilisator des bisherigen Präfixes reicht es, den kleinsten Unterraum jeder Bahn zu wählen und den Stabilisator um die neue Stelle einzuschränken. Induktion über die sieben Stellen gibt alle GL₄-Bahnen.
2. Die restliche Punktstabilisatorgruppe des Dimensionstupels wird ebenfalls vollständig getestet: Nach jeder erlaubten Punktumbenennung wird das Präfix lexikographisch unter GL₄ minimiert und mit dem Vertreter verglichen. Ist es kleiner, kann der Vertreter entfallen. Bei Gleichheit zählt die Permutation zum Äquivalenzstabilisator. Zusammen mit dem GL₄-Stabilisator des fertigen Tupels erhält man die exakte Stabilisatorgröße in GL₃×GL₄; das Orbitgewicht ist 168·20160 geteilt durch diese Größe. Als unabhängige Kontrollzahl der **gesamten ersten Farbe**, vor jedem Sättigungsfilter, liefert

       [x⁸](1+15x+35x²+15x³+x⁴)^7 = 12.739.322.771.

    Das Programm rechnet den Koeffizienten selbst aus, summiert alle Orbitgewichte und vergleicht beide. Canonisierung und Orbitgewicht benutzen keine rohe K- oder Labelannahme. Die vollständige Abdeckung ist nicht bloß aus der Zahl der gesehenen Modelle gefolgert.
3. Für gegebenes M_{0,p} muss jeder Kandidatenwert a∈M_{1,q} die Bedingung

       q^⊥⊗a ⊆ span{ n(p,q)⊗b : p≠q, b∈M_{0,p} }                (3)

    erfüllen. Aus (2) folgt dies, denn noch unbekannte dritte Farbbedingungen dürfen hier gelockert werden. Die Menge zulässiger a ist selbst ein Unterraum und wird für alle sieben q exhaustiv bestimmt. Jede zweite Farbe wird durch alle Unterräume dieser Oberräume erzeugt, mit Dimensionssumme acht. Zusätzlich M_{0,q}∩M_{1,q}=0 aus (1).
4. Für jede erste Stelle p wird die volle mögliche Normalensättigung auch in Gegenrichtung getestet. Dazu bilde für die drei Normalen durch p die Räume T_i, welche von M_{0,p}∩M_{1,q} für die jeweils zwei q derselben Geraden erzeugt werden. Der Rang ihrer Normalentensoren ist genau

       dim T₁ + dim T₂ + dim T₃ − dim(T₁∩T₂∩T₃).

    Denn n₁+n₂+n₃=0 ist die einzige Relation und die Kernkoeffizienten aller drei müssen gleich sein. Diese schnelle Formel ist nur ein notwendiger Vorfilter; beim Endtest werden alle lokalen Ränge nochmals direkt gerechnet. Die beiden Farb-Punkt-Summen müssen direkt sein (Rang 16).
5. Für die dritte Farbe setze analog bei r an, diesmal mit beiden bereits festgelegten Farben:

       r^⊥⊗a ⊆ span{ n(p,q)⊗b : p+q=r, b∈M_{0,p}∩M_{1,q} }.

    Wieder alle Unterräume dieser Maximalräume mit Dimensionssumme acht; Schnitt mit den bereits am gleichen Punkt verwendeten Koeffizienten muss null sein. Damit ist die dritte Farbe vollständig erzeugt. Die abschließende Funktion check rechnet Rang 24 (symmetrische Hülle), Rang 12 (Normalen), Σ dim Z=16 und die 21 lokalen Sättigungsränge direkt mit GF₂-Elimination. Nichts wird anhand eines Heuristik-Scores entfernt.
6. Erst danach wird ν(v) für alle 15 Nichtnullwerte v ausgewertet und die Spannrangbedingung bzw. vollständige Rekonstruktion geprüft. Das ist ein endlicher Ausschluss aller Gegenbeispiele zu Satz F in dieser Dimension, kein Register noch zu hebender Masken.

**Nachgerechnet, zusätzliche Gegenrechnung in kleinerer Dimension.** two.cpp und three.cpp kodieren die gleiche Fragestellung für a=2 und a=3 separat (einfarbige Aufzählung ohne den verschachtelten Stabilisator von four.cpp, dafür vollständiges direktes Orbitregister). Ergebnisse:

| a | einfarbige Konfigurationen | Orbitvertreter | zulässige Tripel nach Endtest | ν=6-Werte spannen M |
|---:|---:|---:|---:|---:|
| 2 | 3.801 | 15 | 24 | 24 |
| 3 | 3.162.824 | 266 | 274 | 274 |
| 4 | 12.739.322.771 | 7.625 | 3.510 | 3.510 |

Die Orbitvertreterzählung für a=2,3 benutzt eine andere Vorfilterreihenfolge; die Tripelzahlen verschiedener a sind nicht miteinander als Anzahl aller Isomorphietypen zu vergleichen. Für a≥5 treffe ich keine Aussage.

## 3. Was eine skalare Komponente tatsächlich ist

**Hergeleitet.** Sei α eine der durch Satz F erhaltenen vier Basisrichtungen. Weil alle M_{c,p} von Teilmengen derselben Basis erzeugt werden, laufen die Z und die Normalengleichungen komponentenweise. Aus voller Normalenerzeugung folgt für diese feste Richtung voller Rang drei in A*; jede Farbe muss also mindestens zwei Punkte mit α tragen. Insgesamt gibt es nach ν=6 genau zwei Punkte je Farbe. Aus S16 und (2) folgt an jedem dieser Punkte zwei unabhängige Normalen. Der Punktpreis ist also auch skalar exakt: Es gibt genau vier Ω-Matrizen dieser Richtung. Da die ersten beiden Farben je zwei Punkte haben, müssen alle vier Kombinationen zulässig sein.

Schreibe die Punktpaare der ersten beiden Farben als {p,p+d₀}, {q,q+d₁}. Ihre vier Summen haben höchstens zwei verschiedene Werte (die zwei Punkte der dritten Farbe). Deshalb d₀=d₁=d≠0. Keiner der vier linken Paare darf gleich oder null sein, also d∉⟨p,q⟩. Die vier Matrizen sind

    (p,q), (p,q+d), (p+d,q), (p+d,q+d).                       (4)

Die sechs Punkte über den drei Farben sind {p,p+d,q,q+d,p+q,p+q+d}; alle verschieden, denn p,q,d sind unabhängig. Ihre p² bilden eine Basis von S (sechs von sieben). Ich nenne (4) einen skalaren Viererzyklus. Mehrere Basisrichtungen dürfen denselben Zyklus haben.

**Hergeleitet, Bezug zum ursprünglichen Verfahren.** Durch (2) und (1) ist die ganze Koeffizientenbasis an jeder linken Matrix realisiert. Man kann daher sämtliche Ω gleichzeitig nach den vier skalaren Komponenten organisieren: Für jede Matrix wählt man die individuelle Basis derjenigen α, die in ihrem Schnitt liegen. Die produzierten Rang-eins-Vektoren sind Linearkombinationen der tatsächlichen Ω *derselben linken Matrix* und bilden dort wiederum eine Basis. Die globale Ω-Unabhängigkeit gegenüber Paar- und Y-Spann bleibt erhalten. Dies ist der Übergang vom Koeffizientenbild zum gemeinsamen Rohspann.

**Nachgerechnet.** block.py zählt die 42 verschiedenen skalaren Zyklen auf zwei Arten: nach (4) und unabhängig über alle Paare von zwei Punktmengen in Farbe 0 und 1 mit vier zulässigen Kombinationen und zwei Summenpunkten. Beide Mengen stimmen genau überein. Für jeden Zyklus berechnet der Prüfer die zwölf reinen Paarprodukte zu den sechs Punktrechten im skalaren Bildraum X'=A (Rechte = Punkt selbst) und die vier Ω. Diese 16 Produkte haben Rang 15; ihre Summe ist null, und sie sind alle verschieden. Die einzige Relation ist also die Summe aller 16. Diese Zahl wird unten gerade zum Transport von Rohrelationen gebraucht, nicht als Untergrenze R₂(3).

## 4. Satz G: reine skalare Zyklen bei nur einer K-Farbe

**Hergeleitet, Annahmen.** Satz F, eine skalare Basisrichtung α und ihr Zyklus (4). In allen drei Farben sei α auf dessen Punktstellen rein, d.h. ein gewählter reiner rechter Vertreter zu jedem Wert p⊗α steht über B_c zur Verfügung. Auch die vier wirklichen Ω-Hebungen dieses Zyklus seien rein. Sämtliche reinen K-Pfade liegen in einer Farbe (etwa Farbe 0), und f₁≤1 gilt. (Diese Annahmen werden in B und D unten geprüft.)

**Hergeleitet.** Wähle an jeder der sechs Stellen einen reinen rechten Vertreter w_{c,p}, mit ℰ(w_{c,p})=p⊗α. Jede der zwei Ω am gleichen Farb-Punkt-Ort hat rechte Komponente w_{c,p}+h, mit h∈K und p⊗h∈B_c. Für beide anderen Farben ist h=0. In Farbe 0 kommen im Zyklus nur zwei Punkte vor, p,p+d. Setze K_p={k∈K:p⊗k∈B_0}, ebenso K_{p+d}. Es gilt K_p∩K_{p+d}=0: Sonst gäbe es zwei unabhängige reine Pfade auf einer rechten Geraden, gegen f₁≤1.

Summiere die vier **rohen** Gleichungen x+y+(x+y)=0. Jeder gewählte Vertreter tritt zweimal auf. Also summieren sich die beiden K-Korrekturen am ersten und die beiden am zweiten Punkt zu null. Wegen des trivialen Schnitts summieren sie sich getrennt zu null. Über F₂ sind daher an jedem der zwei Punkte die beiden K-Korrekturen gleich. Ersetze den dortigen w durch w+h. Das ist weiterhin ein reiner Vertreter, und die vier rohen Ω benutzen nun genau dieselben sechs Rechten, je zwei Gelegenheiten pro Punkt. Diese sechs Rechten erfüllen vier Gleichungen w_{0,p_i}+w_{1,q_j}+w_{2,p_i+q_j}=0.

Die vier formalen Gleichungen zwischen sechs Variablen haben Rang drei (jede Variable tritt zweimal auf; beispielsweise sind drei Zeilen unabhängig). Auch die sechs entsprechenden linken Punkte in A haben Rang drei und erfüllen diese Gleichungen. Damit ist der Raum ihrer linearen Relationen genau der Raum der vier Stellengleichungen. Es existiert eine lineare Abbildung L:A→X, die alle sechs Punkte auf die sechs tatsächlichen rechten Vertreter schickt. Sie besteht aus den rohen rechtsseitigen Werten, nicht nur ihren ℰ-Bildern.

Die in §3 geprüfte Relation aller 16 skalaren Produkte kann jetzt über L gehoben werden. Die 12 Paarprodukte sind im ursprünglichen Paarspann, die vier Ω sind die tatsächlichen rohen Ω-Hebungen in den vier *verschiedenen* linken Matrizen. Die Summe ist null. Wenigstens einer der vier Ω-Anteile, tatsächlich alle vier, ist nichtnull. Nach §1 ist dies ein Widerspruch zur linearen Unabhängigkeit. Kein Ausgabenrangvergleich und keine Annahme über eine abstrakte Erweiterung des rechten Kerns wird benötigt.

**Nachgerechnet.** In block.py werden zusätzlich für alle zwei Unterräume von K=F₂² mit trivialem Schnitt und alle vier K-Korrekturen mit Nullsumme die gerade verwendeten Konstanzen geprüft: 45 Fälle, immer Konstanz in beiden Punktgruppen. Das ist nur ein kleiner lokaler Test; die Herleitung mit L oben zeigt den Rohschluss.

## 5. Satz H: Rohresiduen bei zwei billigen kollinearen Vergleichen

**Hergeleitet, Voraussetzungen.** Die beiden billigen Farben heißen 0 und 1. Die native Stelle ist P in beiden Farben. Die zwei Fremdstellen heißen R und S, jeweils verschieden von P; R=S ist erlaubt. Die Kerngeraden seien k₀,k₁ mit k₀≠k₁, also eine Basis von K. In Farbe 0 ist die Kernhülle ⟨P,R⟩⊗k₀, die reine Kerngerade der Pfade (P+R)⊗k₀. In Farbe 1 analog ⟨P,S⟩⊗k₁ und (P+S)⊗k₁. Die dritte Farbe hat K-Kern null. Der betrachtete Skalarzyklus hat in der dritten Farbe keine transversale Klasse (im Paketfall wird das durch die Wahl einer Basisrichtung im Kern des transversalen Labels erreicht). Somit stehen zu jedem seiner sechs Bildwerte reine Vertreter zur Verfügung.

Für die zwei billigen Farben sind die zulässigen K-Offsets am festen Punkt exakt folgende (h,Label):

| Farbe 0 | erlaubte (h,l) |
|---|---|
| p=P oder R | (0,0), (k₀,1) |
| p=P+R | (0,0), (k₀,0) |
| sonst | (0,0) |

Farbe 1 analog mit S und k₁; Farbe 2 nur (0,0). **Die beiden Labels sind gleich.** Denn in der betrachteten Klasse des Gesamtraums hat die dritte Farbe Label null, die anderen gleich (θ=1, zwei aktive Farben). Genau diese gemeinsame Parität wird im Programm benutzt, nicht zwei unabhängig erzeugte Rohlisten.

**Hergeleitet, gemeinsame rohe Hebung einer skalaren Komponente.** Die sechs Belegpunkte bilden eine Basis von S über ihre p². Für feste α und einen beliebigen rechten Schnitt der surjektiven Abbildung ℰ können wir die erste Komponente eines reinen Rechtsvertreters mit p (im Raum A⊗α≅A) identifizieren. Der K-Teil des gewählten Vertreters an den sechs Stellen ist ein beliebiger linearer Funktionswert auf deren p². Also existiert eine eindeutige lineare Karte Q:S→K mit w_{c,p}=p + Q(p²) in der normierten rechten 5-dimensionalen Umgebung A⊗α plus K. Die Identifizierung bezeichnet einen linearen Liftschnitt, keine Gleichsetzung von X und F₂⁵.

Eine gemeinsame Scherung des rechten Raums, die K punktweise festhält, subtrahiert den diagonal-linearen Teil von Q. Sie ändert keine lineare Relation und lässt jedes K-only-Residuum unverändert. Damit kann Q ohne Beschränkung auf den drei Diagonalbasisvektoren von S null sein. Die verbleibende Abbildung λ von den drei Offdiagonal-Koeffizienten nach K hat genau sechs Bits (64 Möglichkeiten).

Schreibe off(p)=(p₂p₃,p₁p₃,p₁p₂). Dann

    ρ(p) = p + λ(off(p)),                     (reiner Rechtsvertreter)
    n(p,q) = off(p)+off(q)+off(p+q).            (Polarisation)

Für jede der vier Ω-Hebungen ist die rohe Bedingung x+y+z=0 genau

    h₀+h₁+h₂ = λ(n(p,q)).                                      (5)

Hier h₂=0, und die übrigen h liegen auf **verschiedenen** K-Geraden. Deshalb ist zu gegebenem λ und (p,q) die zulässige Lösung, falls vorhanden, eindeutig. Die Labelparität und die Tabelle oben müssen dabei gleichzeitig erfüllt sein. In block.py wird λ einmal gewählt und (5) gemeinsam an allen vier Matrizen geprüft. Es werden auch die tatsächlichen zwei sichtbaren Y-Referenzen im K-Raum mitgeführt, wie unmittelbar unten beschrieben.

**Hergeleitet, Residuum.** Die 16 Produkte des Zyklus (12 Paarpartner der gewählten reinen Vertreter und 4 wirklich gehobene Ω) haben nach der ℰ-Projektion die Relation aus §3. Deren rohe Summe Z liegt folglich im vierblockigen Produktraum mit Rechten in K. Der Raum, modulo dem Z betrachtet wird, ist **derselbe** für sämtliche skalaren Komponenten:

    T_K = span{vier reine Paarprodukte über
               (P+R)⊗k₀ in Farbe 0, (P+S)⊗k₁ in Farbe 1,
               Y(P,P; k₀,k₁)}.                              (6)

Bei π′=1 ist Y die einzelne aktive Y mit Nullfarbe 2. Bei π′=2 ist es die eine Y des Dreierpakets mit Nullfarbe 2. Beide sichtbaren K-Kosete lassen sich unter Abzug der reinen Paarpartner am nativen Punkt genau so vertreten (H6, Paketnormalisierung). Also ist (6) ein tatsächlicher Unterraum des ursprünglichen Paar- und Y-Spanns.

Falls eine Menge verschiedener skalarer Basisrichtungen ohne transversale Klasse vorliegt, müssen ihre Z-Residuen modulo T_K **linear unabhängig** sein. Andernfalls wäre eine nichtleere Summe der betreffenden rohen Zyklusrelationen in (6). Das ist eine Relation mit mindestens einem wirklichen Ω-Anteil gegen die ursprüngliche Paar-/Y-/Ω-Basis. Auch wenn verschiedene skalare Komponenten dieselbe linke Matrix benutzen, sind ihre α unabhängige Basiswerte im selben Z, ihre rohen Ω also unabhängige Elemente derselben Gruppe (§1). In einer nichtleeren Summe kann kein solcher Ω-Anteil verschwinden. Hier liegt der eigentliche neue Rohkopplungsschluss.

**Nachgerechnet, vollständiger Skalar-Rohlift.** GL₃(A) normiert P=1, R=2. Für S gibt es die drei Möglichkeiten S=2 (gleicher Fremdpunkt), S=3 (kollinear verschieden), S=4 (nichtkollinear; die vier äußeren Punkte sind unter dem Stabilisator von P,R eine Bahn). Der GL₂-Wechsel in K setzt k₀=1, k₁=2. block.py prüft jeweils alle 42 Zyklen und 64 Werte von λ; die sechs rechten Repräsentanten und die vier Ω werden roh in X'=F₂⁵ gebaut. Zur Kodierung des Produkts (p,q)⊗(x,y) dienen die vier Blöcke p⊗x, p⊗y, q⊗x, q⊗y, jeweils 15 Bits. Die Paarglieder und die Y sind direkt als Rang-eins-Produkte konstruiert. Die Summe aller 16 Blöcke wird auf K-only geprüft, dann exakt modulo (6) reduziert und ihr Rang in diesem gemeinsamen Quotienten ausgerechnet.

| S | zulässige (Zyklus, λ) | davon Residuum null | Rang aller Residuen gemeinsam modulo T_K |
|---|---:|---:|---:|
| 2 | 66 | 66 | 0 |
| 3 | 70 | 70 | 0 |
| 4 | 76 | 70 | **2** |

Nichtkollinear gibt es unter den 76 Lagen 70 mit null aktiven Ω, vier mit einer und zwei mit zwei aktiven Ω. Die sechs Nichtnullresiduen geben drei verschiedene Quotientenvektoren (Ausgabe: 558362787840, 8813541851136, 9371904638976 im beschriebenen Bitformat); ihr Spann hat genau vier Elemente, zusätzlich unabhängig über direkte Spannenumeration geprüft. Das Ergebnis gilt unabhängig davon, wie die skalaren Basisrichtungen und ihre Zyklen sich in M überlagern: Die Residuen leben nach allen Scherungen in demselben K, und (6) ist fest.

**Gegenprobe (nachgerechnet).** Wird die gemeinsame Parität l₀=l₁ absichtlich weggelassen, wächst der Rang von zwei auf fünf. Der Programmaufruf block.py --false liefert dann absichtlich Rückgabecode 7; run.sh verlangt genau diesen Rückgabecode. Die Kopplung der rohen Labels ist also substantiell. Diese Rechnung ist stärker als ein Maskenregister, das nur die erlaubten Bildwerte oder Punktorte erfasst: jedes einzelne der 2.688 Ausgangstupel je Punktlage wird mit demselben rohen λ und K-Korrekturen auf allen vier Matrizen getestet, anschließend werden die wirklichen Produktmatrizen addiert.

## 6. Anwendung auf die vier Lagen

**Übernommen.** Die nachstehenden Typen sind die vier Restzeilen aus H6 §§5.2,6.1, nach dortiger Farbnormierung. Insbesondere ist der jeweilige Punktpreis exakt, B′-Injektivität gegeben, und es stehen genau 16 Ω. Ich verwende die Präzisierungen aus Opus' Gegenlesung zur H5-Kette und den gegengelesenen allgemeinen K/D als Rahmen, nicht die vermutete Fixpunktklassifikation; Satz F ersetzt deren fehlenden Schritt in dieser Gleichheitslage. Bei den billigen Vergleichen ist der angegebene Zweipunkt-Kern bereits der gesamte zweidimensionale Kernraum. In der Mehrfachvergleichsfarbe ist der vierdimensionale K-Anteil ausgeschöpft, mit den drei reinen K-Pfaden. Die beiden anderen Farben haben keinen K-Kern. Die transversale Labelklasse hat einen einzigen nativen Punkt P (H6 §1); an allen anderen Punkten sind die möglichen Vertreter rein.

### 6.1 π′=1, β=(9,9,8), w=β, t=0

**Hergeleitet.** Beide aktiven Farben haben die billig-kollineare K-Form aus §5, mit verschiedenen k₀,k₁, der dritte Farbkanal ist rein und ohne K-Kern. Jede Bildfarbe wird schon von B_c erzeugt (der Nichtnullkoset hat einen K-Vertreter). Das ist die erste Zeile in H6 §5.2; κ₀=13 oder 14 spielt im neuen Schluss keine Rolle.

Satz F liefert vier skalare Zyklen. Alle vier erfüllen die Bedingungen von Satz H. Die vier rohen Residuen modulo (6) müssten unabhängig sein. Ihr Raum hat aber Dimension höchstens zwei, in der kollinearen Lage sogar null. Also 4>2. **Ausgeschlossen** in allen drei Punktlagen, auch R=S, ohne weiteren Normalen- oder Griesmer-Filter.

### 6.2 π′=1, β=(7,11,8), w=(7,9/10,8)

**Hergeleitet.** Eine transversale Farbe (β=7, t=1, K-Kern null), eine mehrfach-billige Farbe mit κ=4 und drei reinen K-Pfaden, eine reine Farbe ohne K-Kern. H6 §5.2 erzwingt genau zwei aktive Ω; die transversale Klasse ist im Punkt P fixiert, die beiden aktiven Matrizen verwenden zwei verschiedene andere Punkte R,S in der Mehrfachvergleichsfarbe.

Die folgende Beobachtung gilt allgemein für solche transversalen Kanäle:

- In der Zerlegung von Satz F hat eine skalare Richtung, auf der das lokale transversale Label bei P nichtnull ist, genau zwei Ω am Punkt P, denn ihr Skalarzyklus hat zwei Kanten an dieser Stelle. Beide Ω sind in dieser Farbe aktiv; siehe §1 zur tatsächlichen Hebung und Basiswechsel.
- Weil im Ausgangsverfahren genau zwei **linke Matrizen** für dieses transversale Label möglich sind und beide realisiert werden, müssen sämtliche skalaren Richtungen mit Nichtnulllabel **denselben** Zyklus haben. Denn zwei verschiedene Matrizen an einem festen Farbpunkt eines skalaren Zyklus bestimmen nach (4) seinen Differenzvektor d und damit alle vier Matrizen. Das gilt bei beliebiger Farbnummer.
- Auf dem Spanne dieser Basisrichtungen wirkt das transversale Label als Nichtnull-Linearform. Wann immer mehrere skalare Richtungen denselben Zyklus haben, können sie beliebig untereinander umbasisiert werden, ohne einen der 21 Koeffizientenräume zu ändern. Wähle eine Basis, in der genau eine dieser Richtungen Nichtnulllabel hat und alle anderen im Kern der Labelabbildung liegen.

Damit lässt sich die einzige transversale Labelrichtung in einer skalaren Komponente konzentrieren. Auf den drei übrigen Komponenten sind alle Ω rein (Parität der beiden Nichtnullkanäle, Nullfarbe rein), und jede Punktstelle hat einen reinen Vertreter. Sämtliche reinen K-Pfade liegen in der mehrfach-billigen Farbe. Satz G auf nur einer dieser drei Komponenten liefert die unmögliche rohe Relation. **Ausgeschlossen** für beide Breiten w=9,10, alle Punktanordnungen und beide Kerngeradenformen der Mehrfachfarbe. Die Rechnung f(K)=3 und der 60er-Schnitt aus H6 werden nicht benutzt.

### 6.3 π′=2, β=(9,9,7), w=β, t=(0,0,1)

**Hergeleitet.** Nach H6 §6.1 gibt es ein Paket am nativen P; die zwei billig-kollinearen Farben über verschiedenen k₀,k₁ heißen 0 und 1, die dritte ist transversal am P. Beide Fremdorte R,S sind von P verschieden, mit P nichtkollinear. Genau die beiden möglichen aktiven Matrizen mit transversalem Label 1 (eine der Farbe 0, eine der Farbe 1 gegenüber Farbe 2) müssen vorkommen; Aktivität in den beiden billigen Farben ohne Label in Farbe 2 kann daneben vorkommen. Eine transversale aktive Stelle in Farbe 2 liegt immer bei P.

Wie in §6.2 bestimmen diese **zwei** transversalen Matrizen den einzigen skalaren Zyklus, auf dem die transversale Linearform nichtnull sein kann. Wähle unter eventuellen identischen Zyklen eine neue Koeffizientenbasis, die das transversale Label in genau einer Komponente trägt. Die drei übrigen Komponenten haben Label null in Farbe 2. Dort dürfen die anderen zwei Labels beide eins sein, aber sie müssen gleich sein (gerade Paketparität). Es werden ausdrücklich nicht alle Ω dieser drei Komponenten als inaktiv gefordert.

Satz H gilt damit für diese drei Zyklen; T_K enthält jetzt die eine **wirkliche** Paket-Y mit Nullfarbe 2 und die vier reinen K-Paarpartner der beiden billigen Farben. Die drei Rohresiduen müssten unabhängig modulo T_K sein. Die gemeinsame Dimension ist höchstens zwei. **Ausgeschlossen**: 3>2. Das ist derselbe Rohlift wie in 6.1, kein unabhängiger Test der Farben, und kein fiktiver Ersatz für die Paketrechte.

### 6.4 π′=2, β=(11,7,7), w=(9/10,7,7)

**Hergeleitet.** Nach H6 §6.1 liegt die Mehrfachvergleichsfarbe mit κ=4 allein über K; zwei transversale Farben mit K-Kern null haben beide ihren nativen Punkt P. Je zwei aktive Ω verbinden eine dieser transversalen Farben mit der Mehrfachvergleichsfarbe (deren zwei Fremdpunkte R,S mit P nichtkollinear sind). Alle vier aktiven Schlüssel müssen vorkommen. Damit gibt es pro transversalem Label genau zwei aktive Matrizen.

Die Basisänderungsbeobachtung 6.2 gilt für jede der beiden transversalen Farben getrennt. Ihre skalaren Zyklen sind verschieden: würde ein Zyklus beide transversalen Labels tragen, müsste der native Punkt P in zwei seiner Farb-Punkt-Orte vorkommen. Ein Skalarzyklus hat aber sechs **verschiedene** Punkte (§3 bzw. Direktheit (1)). Daher werden die beiden transversalen Labelrichtungen in zwei verschiedenen skalaren Komponenten konzentriert; je Zyklus mit mehrfacher Koeffizientenrichtung ist die Basisänderung unabhängig. Auf den zwei übrigen Komponenten sind beide transversalen Labels null, also auch das Label der Mehrfachvergleichsfarbe (gerade Paketparität). Alle ihre Ω sind rein. Alle reinen K-Pfade liegen in der Mehrfachvergleichsfarbe. Satz G, angewandt auf nur eine dieser Komponenten, liefert den Widerspruch. **Ausgeschlossen** ohne einen zusätzlichen Griesmer- oder Quotiententest.

## 7. Einordnung und Reproduktion

**Hergeleitet.** Der Auftrag ist für alle vier angegebenen Randlagen entschieden, unter den Eingängen aus §1. Der wesentliche Gewinn ist die Verbindung zweier Ebenen:

- Die Normalengleichheit ist ein ziemlich starres **gemeinsames** 21-Stellen-System, nicht bloß eine Budgetgleichung. Die endliche Klassifikation erzwingt vier simultane Koeffizientenrichtungen.
- In den vier skalaren Blöcken wird die zuvor fehlende Rohkopplung explizit: Reine Zyklen über nur einer K-Farbe erzeugen eine Relation; bei zwei billigen Farben haben alle verbleibenden Zyklusrelationen modulo ein und demselben K-Paar-/Y-Raum nur Rang zwei.

Das benutzt in den reinen Skalarzyklen keine Zusatzannahme über eine Zerlegung des 60ers als direktes Produkt im *rohen* X. Gerade die Abbildung L und die gemeinsame Residuenrechnung prüfen, ob und wie die skalare Normalenzerlegung roh hebt. Der vollständige Normalenbildtest allein hätte diese Information nicht.

Für eine Gegenlesung sind vor allem die Bahnvollständigkeit in §2 (zusätzlich durch das exakte Orbitgewicht kontrolliert), die tatsächliche Ω-Basisübertragung in §1/3 und die gleichzeitige Label-Umbasierung in §6 wichtig. Kein Ergebnis für θ≥2 oder für andere K-Dimensionen wird behauptet. In H6 verbleiben jenseits dieses Auftrags die höher-θ-Lagen von π′=2 gemäß H6 §7; ihr nichtgemeinsamer Keilraum gibt noch nicht (1). Es ist kein Schluss auf alle 14.3-Zweige ohne die übrigen Eingänge.

**Nachgerechnet.** Der ZIP-Anhang enthält POSIX-run.sh, two.cpp, three.cpp, four.cpp (C++17), block.py (Python 3 Standardbibliothek), Referenzausgaben und die SHA256-Prüfsummen der gelesenen Repo-Dateien. Die zwei kleineren Klassifikationen sind zusätzliche Gegenrechnungen; für den Hauptschluss genügt die a=4-Klassifikation. Reproduktion aus einem beliebigen Arbeitsverzeichnis:

    PYTHONSAFEPATH=1 sh /Pfad/zum/Archiv/run.sh

Alle Ausgaben werden gegen Referenzdateien verglichen. Die positive vierfache Kopie eines skalaren Zyklus mit vollem Koeffizientenraum auf sechs Stellen besteht den direkten Test. Das absichtliche Verkleinern eines solchen Punktbereichs wird erkannt. Die Gegenprobe ohne Labelparität wird mit Rückgabecode 7 erkannt, den das Skript ausdrücklich verlangt. Dazu unabhängige skalare Zyklenaufzählung und Brute-Span-Kontrolle des zweidimensionalen rohen Residuums. Kein Zufallsfilter, kein MILP-/SAT-Status als Beleg. Kein Lean-Lauf, keine Repo-Änderung, keine Fremdmodelle/Subagenten. Voller Prüfer einschließlich der drei C++-Übersetzungen, aus /tmp auf zwei Kernen mit PYTHONSAFEPATH=1: 20,209 Sekunden, Rückgabecode 0.
