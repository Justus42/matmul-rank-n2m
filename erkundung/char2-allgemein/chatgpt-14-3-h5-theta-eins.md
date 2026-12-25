Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H5 bei θ = 1: gegenseitige Normalensättigung

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

Lesestand: [ea33f35bc04ac2fea6b8da987d65c5cacd6d337c](https://github.com/Justus42/matmul-rank-n2m/commit/ea33f35bc04ac2fea6b8da987d65c5cacd6d337c), Merge #2087. Dies ist der erste Commit auf main mit der Auftragsdatei (im Merge-Diff als „added“, erster Elterncommit 11f6caa). Nur gelesen; keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Neuer Breitenpreis: Eine volle **reine Punktrelation** kostet β_c−w_c≥2. | hergeleitet, nachgerechnet | Binäre Auswertung, K=ker ℰ Ebene; unabhängig von H5 |
| Daraus κ₀≤11, ohne K5. | hergeleitet | θ=1, alle vorliegenden H5-Masken mit β_c−w_c≤1; Neunerpreis D |
| **(0,1,1), alle acht Masken ausgeschlossen.** | hergeleitet, nachgerechnet | Volle Kollision, β=(10,6,8); w₀=10 fällt am affinen Viererträger, w₀=9 an gemeinsamer Normalensättigung |
| Neuer gegenseitiger Sättigungstest: fünf Punkt-Richtungen (lokale Dimensionssumme) über einem dreidimensionalen Koeffizientenraum können bei beidseitiger Sättigung keinen Normalenrang neun liefern. | hergeleitet, nachgerechnet | Gemeinsames Ω-Koeffizientenmodell, nicht bloß getrennte Farbzählung; 730.541 Tupel, auch mit abhängigem J |
| (1,1,1), P=Q_c, Doppelfarbe: Mischlabel 3 darf nirgendwo einfach sein; höchstens eines der zwei Einzellabel besitzt einen fremden Punkt. | hergeleitet | Aus den drei Defektbits, K- und Normalenpreis; alle Farbreihenfolgen |
| (1,1,1), 464 der 1.468 ursprünglichen Maskenzeilen scheiden aus; 1.004 Ursprungszeilen geben 848 verschiedene verbleibende notwendige Masken. | nachgerechnet | Genaue Register im ZIP, beide Farbreihenfolgen |
| H5 bei θ=1 insgesamt **offen**, aber nur noch (1,1,1) mit gleicher Kollision. | hergeleitet unter Eingängen | Keine Behauptung über θ≥2; keine Faktorliste |

## 1. Eingänge und Kürzel

**Übernommen.** Pfade ohne weiteres Präfix beginnen in `erkundung/char2-allgemein/`. Auftrag `auftrag-chatgpt-14-3-h5-theta-eins.md`, Vorbericht `chatgpt-14-3-h5.md` (H5) §§1–4 und 6 mit den zwei Registern im Auftrag; insbesondere θ=1 ⇒ binäre, surjektive ℰ:X→A⊗M, A=F₂³, X=F₂¹⁴, dim M=4, K=ker ℰ zweidimensional. Die Binarität ist hier Eingang aus H5, nicht neu behauptet. In der Basis |Ω|=17+u, β=24, B^E=Σ_c B_c direkt in E=A⊗X, dim D_c=β_c+δ_c, δ_c=1+[e_c=2]. Aus E0 der früheren Berichte (IH₁₄) und Lemma S: f₁≤1, f₂≤3. Die Klassen der Ω bilden eine Basis über dem Y-Spann; die Repräsentanten n_c und E₀ wie H5 §1, dim E₀=25. Die Normalen der Ω spannen Λ²A⊗M (Rang 12), jede Ω mit linken Punkten (p,q,p+q) hat die gemeinsamen Werte ℰ(x)=p⊗α, ℰ(y)=q⊗α und ℰ(x+y)=(p+q)⊗α. Satz A und B, Farbhüllenform, Normalenpreis und Injektivitätsbedingung aus `opus-14-3-normalen.md` §§1–2 und H5 §§3–4. Der Neunerpreis (Satz D) ist aus H5 §3 übernommen, nicht neu gegengelesen. K-Kollisionen nach `opus-14-3-theta.md` §3, auch im Vorbericht H5 §4. R₂(14) ist kein Eingang.

**Übernommen / gelesen.** `opus-gegenlesung-dot-h4.md`, Präzisierungen Q1–Q3: Q1 braucht σ=0 bei der Ausrichtung nichtreiner Repräsentanten; hier ist dies die übernommene θ=1-Binarität aus H5. Q2 verlangt Linearität der Labels, wirkliche Paarbasis und Keilgleichungen sämtlicher Endpunkte; hier werden diese benutzt, ebenso die Klassenformeln für das einzelne Y/Ω. Keine Gleichsetzung von B^E∩(L⊗X) und dem farbweisen Schnitt. Q3 beseitigt K5 im Griesmer-Schluss; unten wird das auch ohne rechte Direktheit erreicht. Die H4-Außenkontraktion wird nicht als Eingang benutzt. Die in H5 referenzierten Eingänge aus Breite 13 (`chatgpt-13-3-pi-drei[-nebentupel|-eins-eins-eins|-null-eins-eins].md`) sind nur über dessen explizite Klassen- und Normalenformeln relevant. Keine Gegenlesung der gesamten Eingangskette. SHA der Lektüre und der unverändert verglichenen Register stehen in `ref/repo-blobs.txt`.

## 2. Affiner Viererträger und reiner Relationspreis

**Hergeleitet.** Eine volle Kollision oder volle reine Punktrelation liefert sieben Rechte x_R, R∈A∖0, mit

    Σ_R R⊗x_R=0,    ℰ(x_R)=R⊗α₀,    α₀≠0.

Bei der Kollision sind zwei davon nichtrein und die übrigen fünf rein; bei der reinen Relation sind alle sieben rein. Wähle eine lineare Sektion A⊗⟨α₀⟩→X, schreibe x_R=j(R⊗α₀)+k_R. Die einzige Relation der sieben Quadrate Σ_R R⊗R=0 liefert Σ_R R⊗k_R=0. Der Kern dieser linearen Gleichung hat Dimension 14−6=8. Die acht Parameter einer affinen Abbildung A→K liefern sämtlich Lösungen, denn Σ_R R=0 und Σ_R R_iR=0. Die Beschränkung affiner Abbildungen auf die sieben Nichtnullpunkte ist injektiv. Also

    k_R=k_*+T(R),    x_R=j'(R⊗α₀)+k_*.

Die sieben Rechte spannen höchstens **vier** Dimensionen (drei lineare und eine konstante). Die sieben Tensoren spannen genau sechs Dimensionen: nach id⊗ℰ sind sechs unabhängig, und die ausgezeichnete Summenrelation gilt roh. Jede Fünferteilmenge der sieben Tensoren ist unabhängig. **Nachgerechnet** (`check_input.py`): exakt 256 affine Hebungen; bei 64 ist der Rechtsrang drei, bei 192 vier; im normierten Fall P=1,Q=2 haben auch die fünf übrigen Rechten denselben Rang. Dies ist ein vollständiger Test auf der zweidimensionalen Kernebene, kein zufälliger Lift.

**Hergeleitet (neuer reiner Relationspreis).** Ist die Relation vollständig rein, so enthält B_c sechs unabhängige reine Tensoren über höchstens vier Rechten. Erweitere sie mit reinen Generatoren zur Basis von B_c; jeder neue Tensor erhöht den Rechtsspann um höchstens eins. Damit w_c≤4+(β_c−6)=β_c−2. Das ist stärker als „u_c≥11“ für das Ausschließen einer vollen reinen Punktrelation bei kleinem Rechtsüberschuss. Für α₀=0 ist eine reine Punktrelation ohnehin unmöglich: f₁≤1 verbietet dasselbe Nichtnull-k an zwei Punkten. Die drei möglichen Nichtnull-k der Ebene sind k₁,k₂,k₁+k₂; eine Relation der drei Tensoren erzwingt drei gleiche Punkte (Koeffizientenvergleich nach k₁,k₂). Also ist der direkte Summationsweg ⊕_R W_{c,R}→B_c injektiv, sobald β_c−w_c≤1. Dies behandelt Tensorrelationen; Rechte allein können weiter abhängig sein.

**Hergeleitet.** Alle acht und alle 1.468 Eingangszeilen haben β_c−w_c≤1 (in der zweiten Liste insgesamt genau eins). Somit Σ_{c,R} dim W_{c,R}=β=24. H5 §3.1 liefert für den gruppennulligen Code der inaktiven Ω die Dimension mindestens κ₀−10: Der rechte Paarraum hat Dimension Σw_c−14, eine Paarrelation verliert in den drei Gruppensummenkernen höchstens 24−Σw_c. Der Neunerpreis D liefert Distanz mindestens neun. Falls κ₀≥12, ist die Dimension mindestens κ₀−10≥2. Bei Dimension 2 verlangt Griesmer bereits 9+5=14 statt 12; allgemein liegt der Griesmer-Wert für Dimension b≥2 mindestens b+12, also über b+10. Folglich κ₀≤11, **ohne K5** (Q3). Mindestens sechs aktive Ω für u=0, mindestens sieben für u=1.

## 3. (0,1,1): gemeinsamer Bildraum statt 17 einzelner Hebungen

### 3.1 Der Viererträger schließt w₀=10 aus

**Nachgerechnet** (`check_input.py`). Die acht Zeilen sind genau die acht aus H5 §4.1: P=1, Q=2, e=(1,2,0), β=(10,6,8), t=(0,2,0), vier Masken w=(9,6,8), vier w=(10,6,8). Die Masken haben genau acht verschiedene linke Matrizen. Die Labelklasse in Farbe 0 ist die gleiche an P und Q. In Farbe 1 ist die rechte Basis direkt und beide Label-Rechten sind modulo W₁ unabhängig. In Farbe 2 ist β₂=w₂=8.

**Hergeleitet.** In der vollen Kollision der Farbe 0 liefert §2 fünf reine unabhängige Tensoren auf höchstens vier Rechten. Deshalb w₀≤4+(10−5)=9. Alle vier w₀=10-Zeilen fallen. Im w₀=9-Fall ist jede Abschätzung scharf. Es gibt eine Basis des reinen B₀ aus den fünf ausgezeichneten Punktträgern und fünf weiteren reinen Tensoren P_i⊗r_i, i=1,…,5. Die carrier-Rechten spannen C der Dimension vier und

    W₀ = C ⊕ ⟨r₁,…,r₅⟩.

Hier sind die r_i **nicht** die Paket-Rechten (nur in dieser Untersektion bezeichnet r_i die fünf zusätzlichen Basisrechte). B₀ ist die direkte Summe der fünf carrier-Tensoren und der fünf zusätzlichen Tensorgeraden. Die Paket- und Einzel-Y-Labelvertreter in Farbe 0 können nach Änderung um reine Pfade durch die carrier-Rechten an P und Q ersetzt werden. Die Klassenkorrekturen n₀ bleiben modulo E₀ dieselben; ihre Terme liegen dann in A⊗C. Das ist eine Paaränderung der alten Y-Vertreter, keine Änderung tatsächlicher Ω.

### 3.2 Zwingende billige Kollision in Farbe 2

**Nachgerechnet.** In jeder der vier Masken bleiben höchstens vier aktive Schlüssel, wenn das einzige Label in Farbe 2 nur an P erlaubt ist. Der ursprüngliche Maskenrang acht ist an acht verschiedenen linken Matrizen realisiert; also ist vier auch die obere Grenze für eine Teilmenge dieser vier. Nach §2 sind mindestens sechs aktive nötig. In jedem Register steht genau ein fremder Punkt R der Farbe 2, der das Label tragen kann; eine wirkliche aktive Ω muss ihn benutzen. Damit kollidiert das Label an P und R.

**Hergeleitet.** dim D₂=9, darum ist die Kollision billig: voll verlangt ≥11. Rang-2-Typ verbraucht vier Kerndimensionen, gibt dim U₂≤5 gegen den Normalenpreis ≥6. Also kollinear, mit einem l∈K∖0: der native Vertreter in Farbe 2 kann auf l gebracht werden, der Vertreter am Fremdpunkt ebenso, und (P+R)⊗l gehört zu B₂. Da t₂=0 gilt l∈W₂. Weil β₂=w₂, stehen die sieben reinen Rechtsgruppen W_{2,R'} in W₂ direkt. Die mögliche Labelkorrektur durch l wird unter ℰ null. Das ist der zweite Hebel: nicht nur die fünf carrier-Rechten, sondern ein **gemeinsam saturierter zweiter Farbquotient**.

### 3.3 Der gemeinsame gespaltene Normalenraum

**Hergeleitet.** Setze N=⟨α₀⟩, M'=M/N (Dimension drei), und verwende einen Balken für die Mod-N-Bilder. Für die fünf zusätzlichen reinen Tensoren aus §3.1 gilt ℰ(r_i)=P_i⊗μ_i. Schreibe

    L_p = span{ μ̄_i : P_i=p } ⊆ M',      J=Σ_p p⊗L_p.

Die volle Farbhülle U₀ hat Rang elf und enthält S⊗N (S=Sym² A, dim S=6). D₀ hat keinen K-Kern. Der carrier-Spann in D₀ hat Dimension sechs und hat in B₀ genau Dimension fünf, weil das Label an P nichtrein ist. Seine Projektion ist S⊗N; also sind die fünf zusätzlichen Diagonaltensoren p⊗p⊗μ̄_i unabhängig. Für **J** muss noch die Unabhängigkeit geprüft werden: Die fünf rechten Werte sind unabhängig modulo C, ℰ verliert auf W₀ mindestens das konstante k_* (dim C=4), aber könnte insgesamt zwei Dimensionen verlieren. Daher ist es möglich, dass J Rang vier statt fünf hat. Wir behandeln unten ausdrücklich auch diesen Fall; die Summe der lokalen L_p-Dimensionen ist trotzdem fünf, weil am selben Punkt eine μ̄-Relation eine Diagonaltensorrelation wäre. Es wird keine unzulässige Annahme der Direktheit von J benötigt.

Definiere in Farbe 2

    T_r^act = { μ̄ : μ∈M, ∃v∈W_{2,r}, ℰ(v)=r⊗μ } ⊆ M'.

Jede wirkliche Ω an (p,q,r=p+q) hat ᾱ∈L_p∩T_r^act. Auf Seite 0 folgt das aus der direkten Rechtszerlegung C plus den fünf zusätzlichen Rechten; nur die an p stehenden Zusatzrechte können im einfachen Tensor p⊗x vorkommen. Seite 2 folgt aus der Ausrichtung und der billigen Labelkorrektur l. Setze N_p=p∧A⊆Λ²A, Dimension zwei.

Nun sind die folgenden **beiden** Gleichungen notwendig:

    span{ (p∧r)⊗ᾱ_ω : ω mit erstem Punkt p } = N_p⊗L_p,
    span{ (p∧r)⊗ᾱ_ω : ω mit drittem Punkt r } = N_r⊗T_r^act.       (S*)

Begründung Seite 0: n₀ erzeugen modulo E₀ alle 17 Dimensionen. Sie liegen in A⊗W₀ modulo E₀; 3w₀−β₀=27−10=17. Daher ist A⊗W₀/B₀ auf E/E₀ isomorph, und die 17 n₀ erzeugen es vollständig. Projektion auf die fünf zusätzlichen Rechtskoordinaten, jeweils modulo der eigenen Punktgeraden, muss alle zehn Freiheitsgrade liefern. Die Paket- und Zusatz-Y-Korrekturen liegen im carrier-Block, der hier verschwindet. Die Abbildung q mod ⟨p⟩ ↦ p∧q, zusammen mit μ̄_i, liefert genau die erste Gleichung in (S*).

Begründung Seite 2: Der fehlenden Y-Farbe wegen ist der b-Korrektor Q⊗z₂ nicht notwendig in A⊗W₂. Er wird als getrennte Koordinate b mitgeführt (H5 §1). Die Klassen in (A⊗W₂/B₂)⊕F₂ bilden über die Abbildung (v,b)↦v+bQ⊗z₂ mod E₀ den ganzen 17-dimensionalen Klassenraum. Der Ausgangsraum hat genau 3·8−8+1=17 Dimensionen. Somit erzeugen die b-korrigierten Klassen die direkte Summe vollständig. Da die reinen Rechtsgruppen von W₂ direkt sind, kann man auf A⊗W_{2,r} modulo r⊗W_{2,r} projizieren. Die Korrektur um die Paket-Rechte und die nichtreine einfache Vertretung in dieser Farbe verwendet nur l∈K. Beide verschwinden nach ℰ. Der b-Korrektor bleibt getrennt und wird bei der Normalenprojektion ignoriert. So folgt die zweite Gleichung in (S*), **für dieselben Ω wie die erste**. Die Verwendung von q oder p im Kreuzblock ergibt dieselbe Normale, da r=p+q und Charakteristik zwei.

Zuletzt müssen die Normalen (p∧r)⊗ᾱ gemeinsam ganz Λ²A⊗M' vom Rang neun erzeugen, denn der volle Normalenrang vor der Projektion ist zwölf. Damit sind die 17 Klassen nicht getrennt farbweise gelockert: sie erzwingen zwei lokale Sättigungen auf einem gemeinsamen Koeffizientenraum.

### 3.4 Endlicher gegenseitiger Sättigungstest

**Hergeleitet.** Für vorgegebene sieben L_p mit Σ dim L_p=5 beginne mit T_r=M'. Wiederhole:

    T_r ← { a∈T_r : N_r⊗a ⊆ Σ_{p≠r} (p∧r)⊗(L_p∩T_r) },
    L_p ← { a∈L_p : N_p⊗a ⊆ Σ_{r≠p} (p∧r)⊗(L_p∩T_r) }.

Nach (S*) enthält der erste Schritt immer die wirklichen T_r^act, der zweite lässt die wirklichen L_p unverändert. Induktiv kann keine wirkliche Konfiguration entfernt werden. Bei einer Abnahme von Σ dim L_p unter fünf oder einem Rang des gesamten gemeinsamen Normalenspanns unter neun gibt es daher einen Widerspruch. Der Test ist endlich, rein binär, verwendet nur 9-Bit-Tensoren und hält die gleiche Richtung in beiden Farben. Er ersetzt hier den vorgeschlagenen vollständigen Roh-Lift: bereits eine notwendige gemeinsame Projektion ist unverträglich.

**Nachgerechnet** (`closure.cpp`): sämtliche sieben Teilräume von M' mit Dimensionssumme fünf, ohne Symmetriereduktion. Der Programmteil für abhängiges J wird unten ebenfalls berichtet. Es gibt 16 Teilräume von F₂³ (Ränge 0,1,2,3 in Zahlen 1,7,7,1). Die 730.541 geordneten Tupel sind erschöpfend, weil jede Teilraumwahl mit der vorgegebenen Dimensionssumme durch die Rekursion genau einmal durchlaufen wird. Die tatsächlich verwendete Bedingung ist Σdim L_p=5; nicht bloß Rang J=5.

| Σ dim L_p nach Fixpunkt | Gesamtnormalenrang | Tupel |
|---:|---:|---:|
| 0 | 0 | 76.440 |
| 2 | 3 | 220.500 |
| 3 | 3 | 79.625 |
| 4 | 3 | 7.350 |
| 4 | 6 | 290.766 |
| 5 | 3 | 147 |
| 5 | 6 | 55.713 |

Unter den 730.541 Tupeln sind 698.740 mit Rang J=5; auch die 31.801 anderen werden durchlaufen. Kein Fixpunkt erreicht Rang neun, auch bei erhaltener Dimensionssumme fünf. **Hergeleitet:** (S*) und der Normalenrang neun sind unverträglich. Somit fallen auch die vier w₀=9-Masken. Der Teilfall (0,1,1) bei θ=1 ist unter den übernommenen Eingängen ganz ausgeschlossen.

**Nachgerechnet, Gegenproben.** Wenn man die Rückrichtung weglässt und bei T_r nur die Umhüllung durch N_r⊗T_r statt tatsächlich gemeinsamer Richtungen zählt, ergibt das Tupel mit den fünf Erzeugern (p,μ̄)=(3,2),(2,3),(4,7),(5,5),(7,4) Rang neun. Die falsche Behauptung, auch damit sei ein Ausschluss möglich, wird als Lauf mit Code 7 erkannt. Zweite Gegenprobe: sechs Richtungen, L₁=L₂=⟨1⟩, L₃=L₄=⟨2⟩, L₅=L₆=⟨4⟩, L₇=0, erhalten ihre sechs Dimensionen und Normalenrang neun bei **beiden** Sättigungen. Das zeigt, dass der Test nicht durch eine universelle Unmöglichkeit der gegenseitigen Sättigung trivialisierbar ist.

## 4. (1,1,1): gleiche Kollisionspunkte

**Übernommen.** Aus H5 §6: 1.468 Masken, je 734 in den beiden farbäquivalenten e-Mustern (1,0,2) und (1,2,0), P=Q₀=1, Q=(1,2,3), binäre ℰ Rang zwölf. Anders als in §3 ist die Kollision in der einfachen Farbe am selben Punkt. Es gibt keine fünf ausgezeichneten Punktträger, und ich nehme auch keine zwei K-Dimensionen in dieser Farbe an. Das ist der schon in H5 betonte Unterschied. Die drei folgenden Ansätze sind auf genau diese Eingangszeilen beschränkt.

### 4.1 Ansatz 1: reiner Relationspreis und höhere Untergrenze der Aktivität

**Hergeleitet.** §2 gilt auch hier; Σdim W_{c,R}=24, κ₀≤11, damit mindestens sieben aktive Ω statt teils nur sechs im alten Filter. Das beruht auf dem neuen affinen Viererpreis, nicht auf einer angenommenen Kollision an verschiedenen Punkten. Die dritte Defektrichtung ist die wirkliche Zusatz-Ω und muss in jeder Maske enthalten bleiben.

### 4.2 Ansatz 2: das Mischlabel ist nicht nur an einer Basisstelle verboten

**Hergeleitet.** Normiere e=(1,0,2). Die lokalen Labels sind (a₀+b,a₁,(a₀+a₁)+2b), mit binärer Addition der Bits. Der Defekt a₀=b=1,a₁=0 ist der Nichtnullvektor mit nur einer nichtnulligen Farbkomponente, und zwar dem Mischlabel 3 der Doppelfarbe. Also kann **nirgendwo** ein einfacher Vertreter dieser Klasse existieren, selbst wenn kein ausgewähltes Ω sie benutzt: Ziehe reine Anteile der anderen Farben ab, dann würde ein einfacher nichtreiner einfarbiger Pfad schon in V liegen, entgegen der Definition B. Entsprechend e=(1,2,0) nach Farbenwechsel. Deshalb können die Labelträger von 1 und 2 in der Doppelfarbe auch keinen gemeinsamen Punkt haben, da ihre Summe dort einfach wäre.

**Nachgerechnet** (`eq.py`, `local.py`). Der direkte Schlüsseltest löscht alle Mischlabel-3-Schlüssel, behält die wirkliche Zusatz-Ω bei und berechnet die Kapazität sowie die drei transversalen Klassenränge aus den ursprünglichen drei Defektbits neu. Zugleich wirkt §4.1. Von 1.468 Originalzeilen bleiben 1.324, nach Identifikation identischer verkleinerter Masken 1.300.

Das bloße Löschen der Schlüssel genügt nicht: Ein tatsächlicher lokaler Farbraum kann einen verbotenen Vertreter außerhalb der Schlüsselmaske enthalten. Deshalb wird der DP aus H5 §4 **vor** der Schnittbildung mit den Schlüsseln neu ausgeführt. Alle Eingangszeilen haben β_c−w_c≤1. Wähle w_c rechte Basiswerte an Punkten; bei Überschuss eins kommt ein weiterer reiner Punktgenerator als Summe der Basiswerte hinzu. Für jede Basisposition j werden die binären Koeffizienten dieses Zusatzgenerators und der nativen Label-Rechten vollständig probiert. Für einen gewählten Label- und Zusatzbitvektor a ist die linke Koeffizientensumme F_j(a). Ein einfacher Vertreter am R existiert genau dann, wenn F_j(a)∈⟨R,L_j⟩ für jede Position j und die transversale rechte Labelkomponente am selben R einfach ist. Unabhängigkeit fordert, dass kein Nichtnullbitvektor mit transversalem Nullwert überall F_j(a)∈⟨L_j⟩ hat. Die beiden passenden Bitmasken werden geschnitten; identische Zustände können ohne Verlust zusammengeführt werden. Nun wird **vor** der Ausgabe einer lokalen Maske geprüft, dass an keinem der sieben Punkte Label 3 auftritt. Wir halten alle so erhaltenen Lokalmodelle; die Schlüssel der drei Farben werden erst danach auf denselben Defektbits gekoppelt. Der DP modelliert nur den lokalen Farbträger, nicht die unbekannte gemeinsame Lage aller Rechten in X.

Nach diesem neuen Filter tragen 1.136 der 1.300 Masken wenigstens eine Möglichkeit; nach erneuter Deduplication bleiben 984.

### 4.3 Ansatz 3: mindestens ein Einzellabel der Doppelfarbe ist ortsfest

**Hergeleitet.** Behauptung: In der Doppelfarbe kann **höchstens eines** der beiden Einzellabel einen einfachen Vertreter an einem fremden Punkt besitzen. Sei D diese Farbe; dim D_D≤12 in allen vorliegenden Zeilen, unabhängig davon ob D die hohe Farbe ist. Native Punkte sind verschieden, L_P und L_Q. Eine fremde Vertretung desselben Labels ist eine Kollision im Sinn von H5 §4. Es gibt die billige kollineare, billige Rang-2- und volle Variante.

- Billig Rang zwei würde allein κ_D≥4 ergeben. Aus Σκ_c≤4 folgt Farbhüllen-Direktheit und die beiden anderen K-Kanäle sind null. Damit α injektiv (ein Ω mit α=0 hat die anderen beiden Rechten null). Der Punktpreis B liefert |Ω|≤16 statt 18. Dieser Typ ist ausgeschlossen, auch ohne zweite Kollision.
- Zwei billige kollineare Vergleiche der verschiedenen Label: Sind die k-Richtungen gleich, haben beide nativen Label k-reine Vertreter. Ihre Summe am Punkt L_P+L_Q wäre ein einfacher Vertreter des Mischlabels, §4.2. Sind die k-Richtungen verschieden, liegen zwei zweidimensionale K-Tensorstücke über unabhängigen Kerngeraden in D_D, also κ_D≥4. Wieder greifen A und B.
- Ein voller und ein billiger Vergleich: u_D≥11 und κ_D≥2, folglich dim D_D≥13>12.
- Zwei volle Vergleiche mit verschiedenen α-Richtungen: U_D enthält S⊗span(α,α'), Dimension zwölf. Im Quotienten nach diesen beiden Richtungen müssen sechs Normalendimensionen erzeugt werden. Der verbleibende Farbhüllenspann hat Dimension mindestens drei (bei gemeinsamer reiner Punkt-Richtung schon sechs, andernfalls Normalenrang höchstens das Doppelte seiner Dimension). Somit dim U_D≥15>12.
- Zwei volle Vergleiche mit gleicher α-Richtung: ihre beiden Punktpaare müssen disjunkt sein, andernfalls wären dort beide Label einfach und ihr Mischlabel ebenfalls. Die fünf reinen Vertreter der ersten vollen Kollision enthalten daher beide Punkte der zweiten. An jedem dieser beiden Punkten besitzt D_D einen reinen und einen nichtreinen Vertreter mit demselben ℰ-Bild. Ihre Differenz ist ein nichtnulliger einfacher K-Tensor. Da die Punkte verschieden sind, sind die zwei K-Tensoren unabhängig. Wieder κ_D≥2 und u_D≥11 gegen das Budget zwölf.

Damit kann man die Masken zulässig auf zwei Alternativen einschränken: Entweder Label 1 nur am nativen Paketpunkt oder Label 2 nur am nativen Zusatz-Ω-Punkt. Eine wirkliche Basis wird von mindestens einer Alternative erfasst. Kein Vergleich am gleichpunktigen einfachen Kanal wird als billig oder voll behandelt.

**Nachgerechnet** (`foreign.py`). Wiederum Kapazität mindestens sieben, tatsächliche Zusatz-Ω und transversale Ränge gemeinsam. 864 der 984 Masken besitzen noch eine Alternative; es bleiben 848 unterschiedliche notwendige Masken. Der zusammengefasste zweite Durchgang (`trace.py`) läuft direkt über die 1.468 Originalzeilen und erzeugt byteinhaltlich dasselbe Endregister: 464 **ursprüngliche** Zeilen sind vollständig ausgeschlossen, 1.004 Ursprungszeilen haben mindestens eine verbleibende Maske. Wegen Verkleinerungen und Zusammenführung gleicher Masken sind 848 und 1.004 unterschiedliche Zählgrößen.

## 5. Kleinster Rest und genaue Hängestelle

**Nachgerechnet.** Restregister `ref/rest-foreign.jsonl`, nullbasierte Eingangszeilen in `ref/surviving-original-indices.txt`. Die Tabelle ist bis auf die Spiegelung der beiden äquivalenten Farbreihenfolgen angegeben; alle geordneten Tripel stehen in `ref/foreign.txt`.

| β (Ansicht e=(1,0,2)) | w | t | Masken insgesamt in beiden Ordnungen |
|---|---|---|---:|
| (7,7,10) | (7,7,9) | (1,1,0) | 8 |
| (7,7,10) | (7,7,9) | (1,1,1) | 8 |
| (7,10,7) | (7,9,6) | (1,0,2) | 8 |
| (7,10,7) | (7,9,7) | (1,0,1) | 300 |
| (7,10,7) | (7,9,7) | (1,0,2) | 36 |
| (7,11,6) | (7,10,6) | (1,0,2) | 36 |
| (8,10,6) | (8,9,6) | (1,0,2) | 36 |
| (10,7,7) | (9,7,6) | (0,1,2) | 8 |
| (10,7,7) | (9,7,7) | (0,1,1) | 300 |
| (10,7,7) | (9,7,7) | (0,1,2) | 36 |
| (10,8,6) | (9,8,6) | (0,1,2) | 36 |
| (11,7,6) | (10,7,6) | (0,1,2) | 36 |

**Hergeleitet.** Die 848 Masken sind keine 848 tatsächlichen Konfigurationen. Insbesondere legt die gleichpunktige Kollision nur den Koset von P⊗z₀ und P⊗r₀ gleich; nach Paaränderung darf r₀=z₀ gewählt werden. In der Normierung e=(1,0,2) ist z₁ ein wirklicher reiner Vertreter an Q₁, z₂=z₀+z₁. Die beiden Doppellabel müssen verschiedene rechte Vertreter haben: Die rohe Summe P⊗r₂+Q₂⊗z₂ ist der einfarbige Mischkoset und darf selbst nicht einfach sein. Diese Fakten reichen bislang nicht aus, um den einem vollen Fremdvergleich zugeordneten Fünferträger aus §3 zu erzwingen. Es gibt auch Zeilen mit beiden Label-Rechten nur am nativen Punkt.

**Genaue Hängestelle.** In §3 wurden zwei gespaltene Normalenräume gleichzeitig saturiert, nachdem in einer Farbe der gemeinsame α₀-Träger und in der anderen der gesamte Labelkorrektor über K lagen. Bei (1,1,1) fehlt diese zweite Eigenschaft: Die wirkliche Zusatz-Ω hat die möglicherweise nichtnullige gemeinsame α*-Richtung, und die gemischte Klasse der Doppelfarbe ist ein nicht-einfacher Tensor. Auch bei einer steifen lokalen Labelmaske können beide nativen Label-Rechten nicht pauschal in K gelegt werden. Die Sättigung von Klassen modulo E₀ allein liefert nicht (S*) für die entsprechenden reinen Punktgruppen. Eine direkt übernommene Anwendung des Prüfers auf diese Zeilen wäre deshalb falsch. Ich habe keinen vollständigen gemeinsamen Bildlift und keine Faktorliste.

**Vermutet (nächster engster Angriff):** Die acht Zeilen des Musters (7,7,10), (7,7,9), t=(1,1,0) in der normierten Ansicht und die acht mit t=(1,1,1) sind ein enger Prüfstein für eine Erweiterung von (S*) mit einem echten Zusatz-Ω-Referenzvektor. Bei beiden einfachen Farben mit sieben reinen Rechten und t=1 ist der Klassenquotient exakt. Man müsste die beiden nativen Labelrichtungen und α* in der Doppelfarbe als **fest gekoppelte** Spalten der gespaltenen Normenabbildung führen, nicht als getrennte Rangbudgets. Die drei Ansätze oben schließen den Auftrag mit einem genau bezeichneten Rest ab.

## 6. Reproduktion und Abgrenzung

**Nachgerechnet.** ZIP mit POSIX-run.sh; Python-Standardbibliothek, C++17-Compiler, sha256sum. Die zwei Eingaberegister wurden am genannten Commit gegen die lokalen Kopien byteweise verglichen, werden als eigene vorherige Register beigelegt; keine Kopien von CLAUDE.md oder fremden Berichten. check_input.py kontrolliert die acht ursprünglichen Schlüssel, den affinen Träger und die Nichtfremd-Kapazitäten. closure.cpp zählt alle 730.541 Tupel vollständig, mit den beiden Gegenproben; die übrigen Python-Programme führen die neue lokale Maske, den reinen Relationspreis und den Fremdvergleichsfilter durch. trace.py rechnet die Filter noch einmal als direkten Durchgang je ursprünglicher Zeile statt der gestuften Deduplikation. Die Endregister werden byteweise verglichen; die Referenzausgaben enthalten die tatsächlichen Fallzahlen. Ein absichtlich verfälschter Lauf muss Rückgabecode 7 liefern. Der normale Lauf endet mit Code 0.

**Übernommen/abgegrenzt.** Die acht bzw. 1.468 Eingangszeilen bleiben als notwendige vollständige Restregister von H5 übernommen. H5 und dieser Bericht müssen gegengelesen werden. Die im Lesestand vorhandene H4-Gegenlesung führt nicht automatisch zu einer Gegenlesung dieses Berichts. Keine Lean-Ausführung, keine Fremdmodelle, keine Subagenten. θ=2 und 3 sind nicht bearbeitet. Die mathematischen Eingänge aus den früheren Berichten sind ausdrücklich als solche gekennzeichnet.

**Nachgerechnet (voller Lauf).** Aus /tmp auf zwei Kernen mit `taskset -c 0,1 env PYTHONSAFEPATH=1 sh run.sh` (absoluter Skriptpfad); Laufzeit 12,455 Sekunden, Code 0. Schlusszeile „All reference comparisons and both counterprobes passed.“ Darin ist auch der vollständige Lauf mit den abhängigen J-Tupeln enthalten.
