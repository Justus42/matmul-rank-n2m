Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der nichtbinären H5-Kette bei 14.3 (Berichte A bis D)

Claude Code (Opus 5.5 laut Sitzungsangabe), 26.12.2026. Auftrag `opus-gegenlesung-h5-kette` (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-h5-kette.md`). Lesestand: `main` bei 6625dfb1a46a40aa6fed220daf88c925392a23a5. Keine Fremdmodelle, keine Subagenten.

**Offenlegung.** Gelesen habe ich `CLAUDE.md`, aus `PROTOKOLL.md` den Kopf und die Abschnitte 5 und 11, den Kopf von `STATUS.md`, das Ende von `LOG.md`, den Auftrag, die vier Berichte mit ihren Ordnern und als gemeinsamen Eingang `chatgpt-14-3-h5.md`. Aus dem Auftrag wusste ich vor meinem Urteil, dass der Begleitchat die Prüfprogramme nachlaufen ließ und dabei dieselben Ergebnisse bekam. Andere Gegenlesungen zu A bis D habe ich nicht gelesen.

**Kennzeichnung.** *hergeleitet*: Ich habe den Schritt selbst nachvollzogen oder neu begründet. *nachgerechnet*: mit eigenem Code oder im Nachlauf der beigelegten Programme. *übernommen*: aus den Berichten oder ihren Eingängen, ohne eigene Kontrolle.

Abkürzungen wie im Auftrag: A = `chatgpt-14-3-h5-nichtbinaer.md`, B = `chatgpt-14-3-h5-nichtbinaer-rest.md`, C = `chatgpt-14-3-h5-saettigung.md`, D = `chatgpt-14-3-h5-ungesaettigt.md`, H5 = `chatgpt-14-3-h5.md`. Bezeichnungen wie in den Berichten.

## Teil 1: Urteil

| Punkt | Urteil | Kurz |
|---|---|---|
| (a) A §2, A §4 | trägt mit Präzisierung | Punktdirektheit und Neunerpreis gelten auch bei k = 3. KMC, UC1 und der Fall C₀ ≠ C sind sauber hergeleitet. Zu nennen sind die Registervoraussetzung β_c − w_c ≤ 1 (P1) und z' ∉ F₂ (P3). |
| (b) B §2–3 | trägt mit Präzisierung | Die Eichung ist korrekt und im Code global umgesetzt. Die Äquivalenz in §3 gilt für die linearen Bedingungen (Inklusion und KM); UC3, Normalen, Brent und Rohhebung sind getrennte Tests (P4). |
| (c) C §1–4 | trägt mit Präzisierung | S* mit J ⊂ G_in und der Gleichheit (1) ist vollständig hergeleitet. Die Starrheit b_c = v_c, an der der ganze Ausschluss von u = 1 hängt, beruht allein auf der Aufzählung (P5). |
| (d) D §2, §4–7 | trägt mit Präzisierung | Slotcode, Cliquenschranke, (D2) roh und projiziert sowie (D3) tragen. Den Skalarfilter habe ich unabhängig nachgebaut und dieselben Mengen erhalten. Präzisierungen zu Schleifen und Allgemeinheit (P6), zu einer Code-Stelle (P7) und zum Fall t = 10 bei g = 9 (P8). |
| (e) Kodierung | keine Abweichung in der Stichprobe | Liste unten. Eine Code-Stelle hat einen engeren Geltungsbereich als ihr Kommentar (P7), ohne Einfluss auf das Ergebnis. |
| (f) Kette | trägt | Die Register schließen per SHA256 lückenlos aneinander an. Kein LIMIT und keine k = 0-Hebung werden als Ausschluss eines Zweigs mit k ≥ 1 gezählt. |

Eine Lücke habe ich nicht gefunden. „Trägt mit Präzisierung“ heißt hier: Der Schluss ist richtig, aber eine Voraussetzung sollte ausdrücklich dastehen, oder ein Schritt ruht allein auf einer Rechnung, die ich nicht unabhängig neu aufgebaut habe.

### (a) A §2: Punktdirektheit und Neunerpreis bei k = 3; A §4: KMC, UC1, C₀ ≠ C

**Punktdirektheit, hergeleitet.** Sei Σ_p p⊗w_p = 0 mit w_p ∈ W_{c,p}. Je Rechtskoordinate ist das ein Element des Kerns von F₂⁷ → F₂³. Dieser Kern hat Dimension vier und besteht genau aus den affinen Karten p ↦ d + Jp; dass diese im Kern liegen, rechnet man direkt nach. Wegen Ausrichtung gilt (id⊗ℰ): Σ_p p⊗p⊗α_p = 0. Die sieben Fano-Quadrate haben Rang sechs, ihre einzige Relation ist die Gesamtsumme (nachgerechnet). Also α_p = α für alle p.

- α ≠ 0: Sechs der sieben reinen Tensoren p⊗w_p sind unabhängig, ihre Rechten spannen höchstens vier Dimensionen. Ergänzt man sie durch reine Tensoren zu einer Basis von B_c, bringt jeder ergänzte Tensor höchstens eine Rechtsrichtung. Also w_c ≤ 4 + (β_c − 6) und β_c − w_c ≥ 2.
- α = 0: Alle w_p liegen in K. Wegen f₁ ≤ 1 sind die Nichtnullwerte paarweise verschieden. Hat J den Rang r, nimmt die Karte auf A jeden Wert 2^{3−r}-mal an. Bei r = 2 wird auf A∖0 jeder Wert außer dem Wert an 0 zweimal angenommen. Bei r ≤ 1 gilt das erst recht. Bei k ≤ 2 bleibt also nur die Nullkarte. Bei k = 3 muss r = 3 sein, nach Basiswechsel also p ↦ p + d. *Nachgerechnet:* Die Punkttensoren haben Rang sechs bei d = 0 und Rang fünf bei d ≠ 0, die Rechten Rang drei. Damit wieder β_c − w_c ≥ 2.

**P1 (Präzisierung).** Der Widerspruch verwendet in jeder Farbe β_c − w_c ≤ 1. Das ist keine hergeleitete Aussage, sondern eine Eigenschaft der Eingangsregister; A stellt sie auf allen 33 210 Zeilen fest. Die Punktdirektheit gilt also genau im Geltungsbereich dieser Register, und die ganze Kette erbt diese Voraussetzung.

**P2 (Ergänzung, hergeleitet und nachgerechnet).** Mit demselben Argument auf sechs Punkten folgt auch die Ausrichtung, die C und D als Eingang übernehmen: Aus p⊗x ∈ B_c folgt x ∈ W_{c,p}, sofern β_c − w_c ≤ 1 und k ≤ 3. Skizze: Man schreibt p⊗x = Σ_r r⊗w_r. Die Kontraktion mit den drei Formen, die auf p verschwinden, liefert α_r = α für alle r ≠ p. Bei α ≠ 0 entsteht ein Überschuss von mindestens zwei, weil sechs Fano-Quadrate unabhängig sind. Bei α = 0 liegen alle Werte in K. Für k ≤ 2 ist die affine Karte dann null (dasselbe Faserargument, angewandt auf A∖{0,p}). Für k = 3 beträgt der Überschuss nachgerechnet mindestens zwei, über alle p, J und d. Damit ist der Eingang „inaktive Endpunkte liegen in den reinen Gruppen“ unter P1 abgedeckt. Ebenso der Eingang, dass sich die Y-Vertreter am Paketpunkt nur um Gruppenwerte unterscheiden.

**Neunerpreis, hergeleitet.** Die Paare liegen im Raum {x ∈ W₀, y ∈ W₁, x + y ∈ W₂} der Dimension Σw_c − 14, weil W = X. Wegen der Punktdirektheit haben die Kerne der Gruppensummen zusammen die Dimension Σ(β_c − w_c). Der gruppennullige Code hat damit eine Dimension von mindestens κ₀ − 10. Satz D (Mindestgewicht neun, aus K4 und f₁ ≤ 1, ohne Binarität) ist *übernommen*. Griesmer schließt κ₀ = 12 bis 18 aus (nachgerechnet). Also κ₀ ≤ 11 und mindestens 6 + u aktive Ω, auch bei k = 3 und nichtbinärer Auswertung.

**KMC, hergeleitet.** N = Σ_f f(U) gilt nach Definition. Aus KM folgt A⊗f(U) ⊆ U + Δ_f ⊆ U + Δ, also A⊗N ⊆ U + Δ ⊆ U + A⊗C. Daher projiziert U voll auf A⊗(N'/C), und dim U_C = 14 − k − 3v. Weiter gilt U_C ⊂ A⊗C₀, weil (A⊗N) ∩ (A⊗C) = A⊗C₀. Für t ∈ A⊗C₀ schreibe t = u + δ mit u ∈ U und δ ∈ Δ ⊂ A⊗C. Dann liegt u in U ∩ A⊗C = U_C ⊂ A⊗C₀, also δ = t − u ∈ Δ ∩ A⊗C₀. Das ist der letzte Einschluss von KMC. Die Schranke v ≥ 4 − r_max gilt, weil ein binäres Komplement von C₀ in N mindestens die F-Dimension 4 − dim_F(FC₀) beitragen muss.

Zu r_max = n − dim J (hergeleitet): Die Projektion von J auf die a-Koordinaten ist injektiv. Setzt man in der (dim J × n)-Matrix a + z'b den Wert z' = 0 ein, hat sie vollen Rang. Ein Minor ist dann ein von null verschiedenes Polynom in z' und damit in F nicht null, sofern z' über F₂ transzendent ist. Daraus folgt auch dim J ≤ n − 1: Bei dim J = n wäre z'D ⊂ D, also z' ein Eigenwert einer binären Matrix und algebraisch über F₂. Das kann nicht sein, weil F₂ in F₂(z) algebraisch abgeschlossen ist. **P3 (Präzisierung):** Gebraucht wird z' = ε₁/ε₀ ∉ F₂. A nennt z' transzendent, ohne es herzuleiten. Das ist *übernommen* und gilt, wenn die drei Gewichte paarweise nicht über F₂ proportional sind. Die Typenzahlen 1, 7 und 225 für n = 1, 2, 3 habe ich mit eigenem Code *nachgerechnet*.

**C₀ ≠ C, hergeleitet.** Punkt 2 von V_vis stimmt: Bei f(p) = g(q) heben sich die ν_b-Anteile von f(ℰ(x)) + g(ℰ(y)) auf, beide Summanden liegen in N, der Rest in C. Punkt 1 (die Paketkeile) ist *übernommen*. Die Aufzählung über alle binären C₀ zwischen V_vis und C und über alle zulässigen v ist vollständig. Die verkürzte Ungleichung 3·dim V_vis − 14 + k + 3(4 − r_max) ≤ dim Δ ist monoton in dim C₀ und v und deshalb korrekt. *Nachgerechnet:* `run_short.sh` liefert im Nachlauf Rückgabecode 0 nach 31 s. Der kleinste Abstand ist zwei, auf allen 784 Eingängen.

**UC1 bis UC3, hergeleitet.** UC1: Man schränkt KM auf U_C ein und schneidet mit A⊗C. Weil Δ_f ⊂ A⊗C, gilt (U + Δ_f) ∩ A⊗C = U_C + Δ_f. UC2: KM auf dem Lift p⊗ν̄ + c_p, reduziert mit a⊗ν̄ ≡ c_a modulo U. UC3: KV mit ν_b = ν_C + ν̄. Die Schranke rank_F U_C ≥ 2 bei h = 5 gilt, weil k_H ≤ rank_F U_C + 9 und k_H ≥ 11 (Eingang *übernommen*). Die Normalenungleichung 3(h − 2) + dim(A∧U_C) ≤ 18 gilt, weil das Bild von A∧U in Λ²A⊗(N/C) die Dimension 3v hat. Bei θ = 3 und n = 1 genügt UC1: Von 6 080 Kandidaten besteht keiner (*nachgerechnet* im Nachlauf).

### (b) B §2: gemeinsame Eichung bei k = 1; B §3: Äquivalenz

**Eichung, hergeleitet.** Ein rohes Recht ist σ(u) + λκ. Ändert man die Sektion um φ: U → F₂, ändert sich λ um φ∘u. Ist u affin in p, so ist auch φ∘u affin; man bleibt also in den 16 Karten. Auf einem Bildvektor, der von allen bisherigen unabhängig ist, ist φ frei wählbar. Darum enthält jede Bahn genau dort einen Vertreter mit Bit null. Wichtig ist eine einzige globale Reihenfolge über alle Farben und Relationen. Das habe ich im Code *kontrolliert*: `rest.py`, `raw_lift` reicht die Basis `b` von Farbe zu Farbe weiter (`rec(c+1,0,[],PP,basis)`) und erweitert sie innerhalb einer Relation Punkt für Punkt. Bildwert null zählt als abhängig, sein Kernelbit bleibt frei. `KMAP` sind genau die 16 affinen Karten. Die Gegenprobe mit zwei Bahnen bei Bildrang drei passt: Jede Bahn hat acht Elemente. Die Aussage „einzige Freiheit p ↦ pα“ habe ich *nachgerechnet*: Die affinen Karten A → A mit v_p ∈ {0, p} sind genau die Nullkarte und die Identität.

**Äquivalenz, hergeleitet.** Bei festem U_C und festem Komplement N₀ gilt U = U_C ⊕ ⟨Lifts a⊗η_j + c_{a,j}⟩. Ein r liegt genau dann in U, wenn [r_C] = Σ_j L_j(p_j(r)). KM auf U ist äquivalent zu UC1 auf U_C zusammen mit UC2 auf den Lifts, weil Δ_f ⊂ A⊗C. Ein anderes Komplement ändert die Signaturen um Scherungen, und die liegen in S_L. Also gilt die Äquivalenz.

**P4 (Präzisierung).** Das „genau dann“ betrifft nur die linearen Bedingungen, also R_low ⊆ U und KM. UC3, Normalenrang, Bild-Brent und Rohhebung sind davon getrennte notwendige Tests; B führt sie getrennt durch. Ist der affine Lösungsraum größer als vier, wird kein U aufgezählt, und der Zweig bleibt als LIMIT stehen (*kontrolliert*: `if len(sol[1])>4: lim=True`). Bei u = 0 verwendet B rank_F U_C = 3 ohne Abfrage von h (`exact_UC`). Das ist zulässig, weil alle u = 0-Zweige h = 5 haben.

### (c) C §1: Sättigungslemma S*; §2: Vollständigkeit; §3–4: Brent-Spanntest, d = 4 und d = 5

**S*, hergeleitet.** ker T ist der gruppennullige Code. Satz D und Griesmer (9 + 5 > 11) geben dim ker T ≤ 1, also ist T surjektiv. Weil alle g_i in G_in liegen, gilt J = span(g_i) ⊂ G_in. Da s|G_in den Kern J ∩ G_in = J hat, folgt b − j = 10. Wähle gruppenweise Komplemente E. Dann ist s(E) → X/X_in surjektiv. Injektiv ist es ebenfalls: Aus s(e) = s(g) mit g ∈ G_in folgt e − g ∈ J ⊂ G_in, also e = 0. Daraus folgt 24 − b = 14 − j und farbweise w_c = v_c + (β_c − b_c). Das ist die Gleichheit (1). Für (2): Der Kern der Paarprojektion auf J ist ⊕_c ker(s|G_c) und hat die Dimension Σ(β_c − w_c). Schließlich j ≥ 11 aus b = j + 10 ≤ f_j ≤ 2j − 1 (Lemma S *übernommen*). Eingänge sind Satz D, die Punktdirektheit und die Ausrichtung (siehe P1 und P2).

**Vollständigkeit der Parametrisierung, hergeleitet.** Die tatsächlichen rohen Rechten sind ein lineares Bild ρ des formalen Quotienten R; die Gruppenrelationen gelten tatsächlich. Es gilt ℰ∘ρ = L, und L ist durch die Koeffizienten ν festgelegt. ν wiederum ist bis auf GL(N) durch seinen Kern bestimmt, und alle Kerne werden aufgezählt. Bei k = 1 ist ρ = σ∘L + λκ. Modulo φ∘L ist λ genau ein Funktional auf ker L, die Null eingeschlossen. Alle nachfolgenden Tests sind GL(N)-invariant. Die Vollständigkeit der Orientierungsliste ist *übernommen*: `relations.cpp` und `independent.py --full` stimmen überein, beide im Nachlauf reproduziert.

*Nachgerechnet mit eigenem Code* auf allen 3 505 Modellen in `ref/inactive.jsonl`: In jedem Modell gilt b_c = v_c für alle drei Farben, b − j = 10, Gruppentupelrang zehn, Paarrang zehn, und es gibt genau eine gruppennullige Relation. Ihr Gewicht ist neun (2 218 Modelle), zehn (1 087) oder elf (200).

**P5 (Präzisierung).** Die Starrheit b_c = v_c in allen gesättigten Modellen schließt u = 1 vollständig aus. Für sie gibt es keine strukturelle Begründung; sie ruht allein auf der Aufzählung der Orientierungen, Kerne und Kernelhebungen. Die Buchführung je Modell habe ich unabhängig nachgerechnet, die Aufzählung selbst nicht neu aufgebaut. Im Code fallen Modelle mit beobachtetem Gesamtüberschuss größer eins weg (`geometry`, Marke `surplus`). Das deckt sich mit der Registervoraussetzung.

**Brent-Spanntest (§3), hergeleitet.** Weil τ(E) = ker Π im Spann liegt, ist der Produktspann genau Π⁻¹(V). Jeder Tensor mit Klassenwert in V gehört also dazu. Die reinen Produkte der Farbe 0 sind genau (p,0;v,v) und (p,p;v,0); das folgt direkt aus Π, und die anderen Farben gehen ebenso. Die tatsächlichen Y unterscheiden sich von den normierten Vertretern nur um reine Paarprodukte am selben Punkt (mit P2). Deshalb ist der projizierte Spann der gewählten Produkte gleich dem projizierten Produktspann. Der Kern der Projektion enthält τ(A⊗X_in) und die b beobachteten reinen Klassen, also ist der Rang höchstens 69 − 3j − b, das sind 11 bei j = 12 und 7 bei j = 13. Im Code *kontrolliert*: `quotient.py` verwendet die Schranken 7 und 11, die richtigen τ-Ziele, eine Zerlegung von (3) nach Koordinaten und eine Rechtspreis-Schranke, die unter Projektion monoton ist.

**d = 4 und d = 5 (§4), hergeleitet.** Bei d = 4 gilt ℰ(X_in) = A⊗N_in, weil 13 − 1 ≥ 12 = dim. Also ker ℰ ⊂ X_in und U = A⊗N_in + ⟨p_*⊗η⟩. Projiziert ergibt KV die angegebenen zwei Gleichungen. (4) folgt aus f(U) = N für f(p_*) = 1. Bei d = 5 ist U = ℰ(X_in), (5) ist die affine Karte aus P2 bzw. B §2, und (6) ist KM. Dass die Gruppe am p_* auf ganz N erweitert wird und α je Relation frei bleibt, lockert nur und ist deshalb sicher. Alle 31·30 geordneten Paare werden durchlaufen. Die Rechnungen selbst sind *übernommen*; der Nachlauf reproduziert sie.

### (d) D §2: Slotcode und Cliquen; §4: Farbpreis; §5: s_* = 0; §6–7: κ₀ = 9 und 8, U-Normierung

**Slotcode (S), hergeleitet.** Die Bilder der Slots in Z hängen nur von ihrer Klasse modulo W^in_{c,p} ab; ein Basiswechsel innerhalb einer Gruppe ändert nichts an den Schlüssen. Formen auf Z entsprechen Wörtern in R_*^⊥. Ein Gewicht-eins-Wort am Slot i gibt es genau dann, wenn Spalte i null ist. Ein Gewicht-zwei-Wort gibt es genau dann, wenn zwei Spalten gleich sind. Ein Gewicht-drei-Wort gibt es genau dann, wenn die Summe dreier Spalten null ist. In der Projektion auf Breite eins verschwinden alle Inaktiven und alle beobachteten reinen Pfade; sichtbar wird genau der Wortträger. Die Cliquenschranke folgt daraus.

**P6 (Präzisierung).** Ein Gewicht-zwei-Wort auf zwei Slots desselben Typs hat dieselbe Projektion auf Breite eins wie ein Gewicht-eins-Wort. Ist kein Einzelslot zulässig, ist der Zweiergraph darum von selbst schleifenfrei. „Ohne Schleifen“ ist also eine Folgerung und keine Zusatzannahme. Die Schranke s_* ≤ (2^{dim R_*} − 1)·max(1, ω) gilt aber nur für schleifenfreie Graphen. Die behauptete Allgemeinheit gilt unter vier Bedingungen: (i) W = X, (ii) G ist äußerlich direkt (Punktdirektheit), (iii) inaktive Endpunkte liegen in den reinen Gruppen mit demselben ν, (iv) Satz D für die Tabelle der möglichen g. Skalarfilter, Y-Struktur und Klassenformel (S1) sind profilabhängig. D sagt das für den Filter, für (ii) und (iii) nicht.

**Skalarfilter, nachgerechnet.** Ich habe ihn eigenständig neu geschrieben: andere Kodierung, direkte Aufzählung der 32 nativen Bitmuster und der vier Paare je Schlüssel. Die Klassen der vier Y habe ich gegen Π kontrolliert (Programm im Anhang). Die Eingänge sind dieselben: die Klassengleichung (S1) und die Y-Vertreter aus SAT §3 sind *übernommen*. Ergebnis auf allen 1 040 Zweigen einzeln, nicht nur auf den 206 Orbitvertretern:
- Kein Einzelslot ist zulässig.
- Auf allen 206 Orbiten sind die Zweiermengen gleich denen in `ref/scalar-orbits.jsonl`, zusammen 3 258.
- Die größte Clique hat drei Knoten.
- Bei κ₀ = 8 ist kein Zweierwort zulässig.

**Farbpreis (D2), hergeleitet, roh und projiziert.** D(g_i) = 0, weil d₀ + d₁ + d₂ = 0. Also dim D(J) ≤ 10 − g. Im Bild hängt D nur von den Bildgruppen ab, weil die Auswertung komponentenweise wirkt. Das Urbild der Bildrelationen ist ker(ℰ∘s) ∩ G_obs, und das liegt höchstens k Dimensionen über J ∩ G_obs. Also gilt im Bild δ + k. Im Code *kontrolliert*: `defect.accept` verwirft bei `len(R)>delta+k`. `length10.info` übergibt δ = 0, k zählt also mit. Die Rohtests (`rawlofast`, `u8raw`, `u8joint`) verwenden ≤ δ auf den rohen Koordinaten mit Kernelbit. (D3) setzt t = g voraus. Dann ist ker(s|G_in) = span(g_i), und D verschwindet auf Relationen außerhalb der Slotgruppen. `extra.extras_possible` lässt die Slotgruppen ganz weg; das ist sicher.

**P7 (Präzisierung zum Code).** `defect.accept` enthält einen Zusatztest: Rang von D(R) modulo d_c⊗N ≤ k, wobei c die Überschussfarbe ist. Er greift bei Überschuss ≥ 0 und δ ≤ 1. Zulässig ist er nur, wenn die fehlende J-Richtung farbintern ist. In der Kette wird er nur bei κ₀ = 10 aufgerufen (`len(S)==7`). Bei δ = 0 ist er überflüssig. Bei δ = 1 ist er zulässig, weil die Modelle aus `relation10` den beobachteten Überschuss null haben; außerdem fällt g = 9 bei κ₀ = 10 schon nach dem Cliquenargument, und `final_night.py` verwendet dort kein Ergebnis von `defect`. Auf das Ergebnis wirkt sich das nicht aus. Unverändert auf κ₀ = 9 übertragen darf man den Test aber nicht.

**s_* = 0 bei g = 10, hergeleitet.** Aus t = 10 folgt R_* = 0, also wäre jeder Slot allein ein Gewicht-eins-Wort; das schließt der Filter aus (nachgerechnet). Daher G_in = G. Die Abdeckungsbedingungen gelten mit einem Verlust von höchstens k, wegen f₁ und k ≤ 1. Die Rechnungen in §5 sind *übernommen*; der Nachlauf reproduziert sie, und alle Ergebnisregister enthalten nur `out` und `pass`.

**P8 (Präzisierung).** Bei κ₀ = 10 und g = 9 ist t ∈ {9, 10}. Den Fall t = 10 (dann s_* = 0 und b = 24) schließt nicht das Cliquenargument aus, sondern erst die Aufzählung in §3: Alle 52 Modelle haben b ≤ 20, und `final_night.py` stellt b − j = 9 fest. Danach sind dim R_* = 1, s_* ∈ {4, 5} und alle Spalten gleich, also wäre eine Clique mit mindestens vier Knoten nötig. Das ist unmöglich (hergeleitet). D begründet den Fall verkürzt mit „wegen des fehlenden Einzelslotworts“.

**κ₀ = 9 und 8, hergeleitet.**
- g = 8 bei κ₀ = 9: Ein farbinterner J-Vektor liegt nicht in G_in. Sein E-Anteil ist ein Wort in R_*, das nur auf Slots der Zehnerfarbe liegt. Bei passender Wahl der Basis sind zwei der drei Spaltentypen auf diese Farbe beschränkt. Die Rechnung `slots.py` ist *übernommen*.
- κ₀ = 9, g = 9: Es folgen t = 9 und s_* ≤ 3.
- κ₀ = 8: Es folgen t = 8, dim R_* = 2 und s_* ∈ {2, 3}.

Die Muster in `extra.patterns` passen dazu (*kontrolliert*): Bei κ₀ = 9 haben die Slots verschiedene Typen, und jedes Paar besteht den Filter. Bei κ₀ = 8 sind Wiederholungen erlaubt, und für drei Slots wird der Dreiertest verlangt.

**U-Normierung (§7.1), hergeleitet.** U entspricht dem Paar aus U_C und Φ: N/C → S_L/Scherungen. Zwei Abbildungen Φ mit demselben Bild unterscheiden sich um ein Element von GL(N/C). Eine Scherung ist ein Basiswechsel von N, der C punktweise und N/C festhält; Δ_f, C und die aktiven Fehlerwerte bleiben dabei gleich. Die Aufzählung der Bilder der Dimensionen 0 bis 3 ist also vollständig, solange danach nichts mehr normiert wird; D sagt, dass das nicht geschieht (*übernommen*). Die Nachnormierung neuer unabhängiger Bildvektoren in `u8joint` ist eine globale Scherung U → ker ℰ, die alle bisherigen Bilder festhält. Sie ist zulässig (hergeleitet).

### (e) Kodierung, Stichprobe

*Nachgerechnet:*
1. Alle vier `run.sh` und `run_short.sh` in einer Kopie im Arbeitsverzeichnis ausgeführt, je zwei parallel: jeweils Rückgabecode 0, alle Referenzen bytegleich, die verfälschten Gegenproben jeweils erkannt. Gesamtzeit etwa 23 Minuten.
2. Eigener Skalarfilter (Anhang) auf allen 1 040 Zweigen.
3. Eigene Buchführung auf allen 3 505 Inaktivmodellen.
4. Kleine eigene Rechnungen: Rang sechs bzw. fünf bei k = 3; Ausrichtung auf sechs Punkten (P2); Typenzahlen 1, 7, 225; affine Karten mit v_p ∈ {0, p}; Rang und einzige Relation der Fano-Quadrate; Griesmer.

*Gelesen und mit den Berichten verglichen:*
- A: `independent.py`, `theta3_short.py`, `common.valid` (LIMIT bleibt stehen).
- B: in `rest.py` die Funktionen `raw_lift`, `KMAP`, `raw_valid`, `fit_extensions`, `test` (LIMIT-Weg) und `exact_UC`.
- C: in `saturation.py` die Funktionen `prepare`, `kernelmaps` und `geometry`; dazu `quotient.py` und `final.py`.
- D: `scalar.py`, `defect.py`, `extra.py`, `length10.info`, `rank10.py`, `final_night.py`.

Außer P7 habe ich keine Abweichung von den Beschreibungen gefunden.

*Nicht gelesen:* das Innere von `uone.py` (Berechnung von Δ_f, N_b und V_vis aus den Schlüsseln), `plane.normal_check`, `relations.cpp`, `outer.py`, `five.py`, `u8*.py`, `length.py`, `pilot.py`. Wie diese Programme die Bedingungen umsetzen, ist hier *übernommen*.

### (f) Kette

*Nachgerechnet (SHA256):*
- Die Eingänge von A sind die H5-Register `nonbin-1`, `nonbin-2` und `uone-nonbin`.
- A `ref/rest-u0.jsonl` und `ref/rest-u1.jsonl` sind die Eingänge von B.
- B `ref/pilot-u*.jsonl` sind die Eingänge von C.
- C `ref/final-u0-*.jsonl` sind die Eingänge von D.

Masken: 1 265 → 967 → 280 → 0, und 298 + 687 + 280 = 1 265. Zweige: 7 315 → 5 151 → 1 040 → 0.

**LIMIT.**
- A: `common.valid` und `plane` behalten LIMIT.
- B: `test` gibt LIMIT zurück und behält es; 1 443 LIMIT-Zweige gehen weiter.
- C: Alle Zweige werden unabhängig von ihrer Marke bearbeitet. Ausgeschlossen wird nur durch Sättigung und den Quotiententest, beide ohne Suchgrenze.
- D: Die Ausschlussregister enthalten nur `out` und `pass`; `final_night.py` stellt das fest.

**k = 0 gegen k ≥ 1.**
- C §2 hebt k = 1 ausdrücklich. C §4 verwendet für die 24 k = 1-Zweige das Bild erst nach dem rohen Inaktivtest.
- D: κ₀ = 10 mit k = 1 läuft über `rank10` mit den Lockerungen δ + k, 3k und β − w + k. κ₀ = 9 mit k = 1 läuft über `rawlofast`, eine Rohhebung mit Kernelbits; `ranklo_fast` gilt laut `final_night.py` nur für k = 0. κ₀ = 8 mit k = 1 läuft über `u8joint`, ebenfalls roh.
- B: k ≥ 2 fällt nur durch Bildtests mit dem genauen k; das ist zulässig. k = 1 fällt durch die Rohhebung.

Nirgends wird eine k = 0-Hebung als Ausschluss eines Zweigs mit k ≥ 1 gezählt.

**Geltungsbereich.** Die Kette schließt genau die in H5 erzeugten nichtbinären Register: u = 0 bei θ = 2, u = 1 bei θ = 2 und u = 1 bei θ = 3. Außerhalb dieser Gegenlesung bleiben:
- die Vollständigkeit dieser Register,
- die binären Teile,
- die übernommenen Eingänge (IH₁₄, Lemma S, K4, Satz D, KV/KM, Satz N, die Klassenformeln mit den Y-Vertretern, k_H ≥ 12 − u).

## Teil 2: Was sich ergibt (vermutet)

1. **Übertrag auf H4, H6 und m = 15.** Slotcode, (D2) und (D3) hängen nur an W = X, der Punktdirektheit (P1), der Ausrichtung (P2) und an Satz D. Profilabhängig ist allein der Skalarfilter auf Breite eins. Ein billiger erster Schritt wäre, den Einzelslot- und den Zweiertest auf den nichtbinären H4- und H6-Registern laufen zu lassen. Fällt dort jeder Einzelslot, erzwingt Sättigung (g = β − m) sofort G_in = G. Die Rechnung aus D §5 ließe sich dann ohne neue Inaktivsuche übernehmen. Bei m = 15 muss man zuerst die dortige Bilanz β − m und Satz D für die neue Breite feststellen.
2. **Strukturgrund für die Sättigungsstarre.** Dass b_c = v_c in allen gesättigten Modellen gilt (C), ist bisher nur aufgezählt. Ein farbinterner Vektor in span(g_i) ist eine Teilmenge der Inaktiven, deren Gruppensummen in zwei Farben verschwinden. Ein Satz-D-artiges Linienargument für solche „Zweifarbenrelationen“ könnte das begründen. Das würde u = 1 ohne Suche schließen und wäre ein guter Kandidat für eine spätere Formalisierung.
3. **Linearer Abschluss im Fall g = 10.** Bei g = 10 faktorisiert D über eine lineare Karte D̃: X → F₂²⊗N mit D̃(x) = d_c⊗ν für x ∈ W_{c,p}, und es gilt G_in = G. Zusammen mit KV für die Aktiven ist das ein starres lineares System. Offen ist, ob es ohne die Suchen `rank10` und `length10` direkt widersprüchlich wird, etwa über eine Dimensionsbilanz von D̃ gegen h = 5.

## Anhang: eigener Skalarfilter

Python 3, nur Standardbibliothek. Aufruf: `python3 -I scalar_own.py <pfad>/ref/scalar-orbits.jsonl`. Ausgabe beim Lauf: `orbits 206 mismatch 0 singles 0 pairs 3258 max clique (>=3 tested) 3`. Die Variante für alle 1 040 Zweige liest `input/final-u0-*.jsonl`, ruft dieselbe Funktion `allowed` je Zweig auf und lieferte: kein Einzelslot, größte Clique drei, bei κ₀ = 8 keine Paare. Die Schlüsselliste bildet nur das Registerformat nach (Reihenfolge der Schlüssel). Die Klassen- und Produktrechnung ist eigenständig.

```python
# Own independent re-implementation of the breadth-one scalar filter (report D, section 2.1).
# Format -- a product (p,q;x,y) with left p,q in F2^3 and scalar rights x,y is stored as a
# 3x4 binary matrix (rows = A coordinate, cols = blocks px,py,qx,qy) packed into 12 bits.
import json, itertools, sys
def prod(p,q,x,y):
    v=0
    for i in range(3):
        cols=((p>>i)&1&x, (p>>i)&1&y, (q>>i)&1&x, (q>>i)&1&y)
        for j,c in enumerate(cols):
            if c: v|=1<<(4*i+j)
    return v
def tau(t):  # [0,t,t,0]
    return prod(t,0,0,1)^prod(0,t,1,0)
def span_add(basis,v):
    for b in basis: v=min(v,v^b)
    if v: basis.append(v); basis.sort(reverse=True)
def inspan(basis,v):
    for b in sorted(basis,reverse=True): v=min(v,v^b)
    return v==0
def keylist():
    out=[]
    for p,q in itertools.permutations(range(1,8),2):
        for a in range(1,8):
            x=a&1;y=(a>>1)&1;b=a>>2
            lab=(x^(2*b), y^(2*b), x^y)   # e=(2,2,0)
            if sum(1 for t in lab if t)==1: continue
            out.append(((p,q,p^q),lab))
    return out
KEYS=keylist()
def pure_products(c,p):
    if c==0: return (prod(p,0,1,1),prod(p,p,1,0))
    if c==1: return (prod(0,p,1,1),prod(p,p,0,1))
    return (prod(p,0,0,1),prod(0,p,1,0))
def cls(p,q,x,y): return (p*x, q*y, (p^q)*(x^y))
def allowed(P,Q,keys,slots):
    B=[set([0]) for _ in range(3)]
    for c,p in slots: B[c]=B[c]|{x^p for x in B[c]}
    basis=[]
    for c,p in slots:
        for v in pure_products(c,p): span_add(basis,v)
    for m in range(32):
        r=(m&1,(m>>1)&1,(m>>2)&1); z=((m>>3)&1,(m>>4)&1,0)
        choices=[]
        for (l,lab) in keys:
            ok=[]
            for x,y in itertools.product((0,1),repeat=2):
                v=(x,y,x^y)
                if all(((l[c] if v[c] else 0)^(P if (lab[c]&1 and r[c]) else 0)
                        ^(Q if (lab[c]&2 and z[c]) else 0)) in B[c] for c in range(3)):
                    ok.append((x,y))
            if not ok: break
            choices.append(ok)
        else:
            Y=((0,P,r[1]^r[2],r[1]),(P,0,r[0],r[0]^r[2]),(P,P,r[0],r[1]),(Q,Q,z[0],z[1]))
            want=((0,P*r[1],P*r[2]),(P*r[0],0,P*r[2]),(P*r[0],P*r[1],0),(Q*z[0],Q*z[1],0))
            for y,wv in zip(Y,want): assert cls(*y)==wv
            for y in Y: span_add(basis,prod(*y))
            for (l,lab),ok in zip(keys,choices):
                for x,y in ok: span_add(basis,prod(l[0],l[1],x,y))
    return all(inspan(basis,tau(t)) for t in (1,2,4))
def main():
    opt=[(c,p) for c in range(3) for p in range(1,8)]
    n=bad=sing=npairs=maxcl=0
    for line in open(sys.argv[1]):
        eq,nm,i,a,k,S,s0,d0=json.loads(line)
        keys=[KEYS[j] for j in S]
        s=[x for x in opt if allowed(1,a[0],keys,(x,))]
        d=[(x,y) for x,y in itertools.combinations_with_replacement(opt,2) if allowed(1,a[0],keys,(x,y))]
        if sorted(s)!=sorted(map(tuple,s0)) or sorted(d)!=sorted((tuple(x),tuple(y)) for x,y in d0): bad+=1
        sing+=len(s); npairs+=len(d)
        adj={}
        for x,y in d: adj.setdefault(x,set()).add(y); adj.setdefault(y,set()).add(x)
        for r in (3,4,5):
            if any(all(b in adj[u] for u,b in itertools.combinations(c,2))
                   for c in itertools.combinations(sorted(adj),r)): maxcl=max(maxcl,r)
        n+=1
    print('orbits',n,'mismatch',bad,'singles',sing,'pairs',npairs,'max clique (>=3 tested)',maxcl)
main()
```
