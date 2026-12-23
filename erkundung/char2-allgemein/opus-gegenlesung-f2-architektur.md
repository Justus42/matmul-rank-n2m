Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots F₂-Beweisarchitektur (`chatgpt-f2-architektur.md`)

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-gegenlesung-f2-architektur`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-f2-architektur.md`.
- **Lesestand:** `d1c00b9` (Merge #1987). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält; Seiteneinstieg `f326018`. Der Gegenstand `chatgpt-f2-architektur.md` und sein Ordner sind bis `2c72c07` (Stand von `main` bei Abschluss) unverändert. `opus-lean-e11-festigkeit.md` (#1986) habe ich am Zweigkopf `b754168` gelesen. Die Datei ist inzwischen auf `main` gemergt und zeichengleich.
- **Verbrauch:** drei von acht Rechenblöcken, jeder unter 30 Minuten. Keine Subagenten, keine Fremdmodell-Anfragen.
  1. Lesen der Eingänge, `profile.py` (Prüfpunkte 1–3).
  2. `a10_images.c` und `a10_color.py` (Prüfpunkt 5).
  3. Zusatzläufe ohne Filter, Positivkontrolle, `run.sh`.
- **Belegarten:** *hergeleitet* = von mir von Hand nachvollzogen oder neu geschlossen; *nachgerechnet* = mit eigenem Programm in `opus-gegenlesung-f2-architektur/`; *übernommen* = aus der genannten Quelle, nicht neu geprüft; *vermutet* = nicht belegt.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

Gelesen wurden nur die neuen Aussagen, die der Auftrag nennt. Die alten Ketten in §3.2, der Lean-Aufwand in §4 und die nicht beweistragenden Nebenzahlen (etwa die „entspannte Zulässigkeit“ der 142 Bilder) sind nicht Gegenstand dieser Gegenlesung.

---

## Teil 1: Urteil

| Prüfpunkt | Urteil | Kern |
|---|---|---|
| 1. Restliste §1.1 | **trägt** | Unabhängig nachgezählt: 1, 2, 2, 5, 7, 8, 1 nach K/K+/Q0, 1, 2, 2, 3, 5, 5, 1 nach SK. Profile und IDs stimmen. |
| 2. H-Quadrikpreis §1.2, Folgen §1.3 | **trägt** | (G), HP₃ ≥ 3k_H, (G1)–(G3) und die Präsentation R·P₁ sind richtig. C₁₂ Nr. 6/7 sind genau die (11,20)-Reste und entfallen. Bei 14.8/15.10 entfallen k_H = 12, 13. |
| 3. Partieller Quadriklift §2.1 | **trägt** | B₀ ist binär, dim B₀ = h*, die augmentierte Zeile hat die Länge m+k+g. Die Punktkerne sind auch bei HP₂ ≠ S direkt. |
| 4. Festigkeitslemma §2.3 | **trägt mit Präzisierung** | Das Lemma ist richtig. `IsConstMat` ist nur im Sinn „es gibt ein binäres N“ eine Instanz. Die Lean-Empfehlung ist durch #1986 überholt, das kürzer schließt und sich ebenso punktweise lesen lässt. |
| 5. Neuer A₁₀-Weg §3.1 | **trägt** | Unabhängig nachgebaut, mit anderer Eichung und Aufzählung aller Unterräume: 4 Bilder, je 15 Typen, je 81 Vollranglisten, 324 insgesamt. Keine besteht den Farbtest, auch nicht den direkten Test ohne Matroid-Lemma. Punktkerne und gemischter Filter sind dafür gar nicht nötig. |

**Gesamturteil: trägt mit einer Präzisierung (Prüfpunkt 4).** In den fünf Prüfpunkten habe ich keinen Fehler gefunden. Alle Zahlen, die ich nachgerechnet habe, stimmen. Der neue A₁₀-Weg ist auf den übernommenen Eingängen (FB Satz 1′, Θ-Injektivität, augmentierte Zeile aus m19/13.5, Lemma F) geschlossen. Status setzt diese Gegenlesung nicht.

### 1. Restliste nach K, K+, Q0 und SK

**Nachgerechnet** (`profile.py`, eigene Aufzählung ohne Rückgriff auf `architecture.py`). Benutzt sind nur die übernommenen Bedingungen:
- DIM bei s = 0: m − 8k = 2g+3d+3e+h*, n = 3k+g+d+e;
- Lemma F (F3): 2n ≤ m;
- K: es gibt ρ_H mit max(0, 3n−m) ≤ ρ_H ≤ g+2d;
- K+: bei g = 0 und ρ_H > 0 gilt ρ_H ≤ 2d−1;
- Q0: bei d = 0 gilt 6n ≤ 2m−k−g;
- SK: 2g ≤ d+e.

Dazu k = 1 bei m = 10…15 und k ≥ 2 bei m = 19. Ergebnis:

| m | nach K/K+/Q0 | nach SK |
|---:|---|---|
| 10 | A10 | gleich |
| 11 | A11, E11 | gleich |
| 12 | 12.1, 12.3 | gleich |
| 13 | 13.1, 13.2, 13.3, 13.5, 13.7 | 13.1, 13.2, 13.3 |
| 14 | 14.1, 14.2, 14.3, 14.7, 14.8, 14.5, 14.9 | ohne 14.5, 14.9 |
| 15 | 15.1, 15.2, 15.3, 15.9, 15.10, 15.6, 15.12, 15.17 | ohne 15.6, 15.12, 15.17 |
| 19 | (2,0,0,0,3,6) | gleich |

Die Tupel (k,g,d,e,h*,n) stimmen zeichengleich mit Dots Tabelle §1.1. Die IDs stimmen mit `chatgpt-f2-kubik-m12-15.md` §2 überein. Ebenso stimmen die Stufenzahlen je Filter mit `architecture.out`.

**Nachgerechnet:** Nach SK haben alle Profile g = 0. Bei k = 1 gilt d+e ≤ 2. Ferner gilt m ≥ 9k+2g+d+3e für alle und 2m ≥ 19k+7g+6e bei d = 0. Die Bedingung 2n ≤ m (Lemma F) schneidet in keiner der sieben Breiten etwas ab.

**Hergeleitet (Nebensache):** K allein ist gleichwertig mit m ≥ 9k+2g+d+3e, denn 3n−m ≤ g+2d formt sich genau dahin um. Dots Spalte ρ = (0,0) bei den g > 0, d = 0-Profilen (13.5, 14.5, 15.6) ist enger als K, das dort ρ_H ≤ g zulässt. Das ändert keine Zeile, denn SK entfernt diese Profile.

### 2. Der H-Quadrikpreis (G)–(G3) und seine Folgen

**Hergeleitet.** Alle Schritte habe ich einzeln nachvollzogen; alles bei g = 0.

1. *dim C = 3m+d.* C enthält K′ ⊕ Z mit dim Z = dim J³₀ = 3m − dim S = m+k (übernommen aus #1977 §4: dim C − dim(K′⊕Z) = d). Mit S = K′ und a₀ = 1 ist C = SP₁ = JP₂.
2. *Bild von T⊗P₁ hat Dimension 3(m+k)−n.* Der Kern liegt in J⊗Λ²P₁ und besteht aus alternierenden Matrizen F mit Spalten in T. Das heißt Fa = 0, also z × a = 0 für den zugehörigen Vektor z ∈ J³. Stellenweise folgt z = f·a mit f = z₀ ∈ J und a_i f ∈ J, also f ∈ H. Umgekehrt liefert jedes f ∈ H ein solches z. Der Kern ist also isomorph zu H. Dafür braucht man s = 0 nicht.
3. *Genau e Zusatzrelationen.* Der Kern von J⊗P₂ → C hat Dimension 6m−(3m+d) = 3m−d. Er enthält das Bild aus Punkt 2. Die Differenz ist n−3k−d = e.
4. *(G).* Die Abbildung (J/HP₁)⊗P₂ → C/HP₃ ist surjektiv. Ihr Kern ist das Bild des Relationskerns. Das Bild von T_H⊗P₁ liegt in HP₁⊗P₂ und fällt weg. Also gilt dim C − dim HP₃ ≥ 6c − 3(m+k−3k_H+L) − e.
5. *HP₃ ≥ 3k_H.* Mit a₀ = 1 liegen HP₁, a₁²HP₁ und a₂²HP₁ in HP₃, denn a_i²·h a_j = h·a_i²a_j. Nach Lemma F (F4, `a10-a12/opus-binaerer-schritt-m10-12.md` §1.3, übernommen) ist ihre Summe direkt.
6. *(G1).* Einsetzen ergibt 3L ≥ 6k_H−3k−d−e. Das ist zeichengleich mit Dots Zeile; das Abrunden ist richtig.
7. *(G2).* Die Koszul-Tripel Δ(z) = a × z mit z ∈ H³ sind tatsächliche Tripel in HP₁³ mit Σ a_i(a×z)_i = 0. Sie liegen also in T_H. Δ ist auf H³ genau dann injektiv, wenn s = 0 (Kern: z = f a mit f ∈ W). Also gilt dim T_H = 3k_H − L ≥ 3n. Dots Ergänzung stimmt: (G3) braucht die nicht gegengelesene Bemerkung nach (NS) nicht.
8. *(G3).* Bei k = 1 und d+e ≤ 2 folgt 2k_H−1 ≤ L ≤ 3k_H−3n, also ρ_H ≤ 1.
   - Bei ρ_H = 1: L = 6n−3. Der Kern von H⊗P₂ → HP₂ hat Dimension 3 und enthält R·P₁. R·P₁ ist dreidimensional, weil H⊗P ein freier P-Modul ist. Also ist der Kern genau R·P₁.
   - Bei ρ_H = 0: L ∈ {6n−1, 6n}.

**Nachgerechnet** (`profile.py`, Teil 2). Ich setze k_H aus K/K+ an. Dann wende ich nur (G1), (G2), L ≤ dim S und „k_H = m ⇒ L = dim S“ an, nicht Dots zusätzliche HP₃-Budgets und nicht L ≤ 6n−3ρ_H. Es bleiben genau Dots Paare: E₁₁ (11,21); C₁₂ (11,21), (12,23); 13.3/14.3/15.3 (11,21), (12,23), (12,24); 14.7 und 14.8 (14,27); 15.9 und 15.10 (14,27), (15,29). Auch die rohen Ω-Tupelzahlen 2, 8, 8, 16, 27 stimmen. Dafür reichen 0 ≤ d_Ω, q ≤ d, ρ_H ≤ u ≤ d_Ω+q, u ≤ d+q und K+. Dots Zusatzfilter binden in der Tabelle also nicht.

**Folgen, hergeleitet:**
- *C₁₂ Nr. 6 und 7.* In der Nummernliste (`a10-a12/opus-moonshot-c12.md`, Tabelle „Die Reste vorher und nachher“, aus Heliums `antigravity-c12-reste.md`) sind Nr. 6 = (11,20), u = 2 und Nr. 7 = (11,20), u = 1. Das sind genau die (11,20)-Zeilen.
  - (G1) verlangt bei k_H = 11 aber L ≥ 21. Beide Fälle entfallen.
  - Gegenprobe: Helium führt für (11,20) dim HP₃ = 31 (`antigravity-c12-reste.md`, Übersicht zu §3), also weniger als 3k_H = 33. Das widerspricht HP₃ ≥ 3k_H unmittelbar und passt zu Dots Schluss.
  - Nr. 1–5 und 8 bleiben, wie Dot schreibt. (10,18) fällt schon durch K+ (ρ_H = 2 > 2d−1).
- *14.8 und 15.10.* k_H = 12, 13 bedeutet ρ_H = 3 bzw. 2 > 1. Beide entfallen; es bleibt k_H = 14 (bei 15.10 auch 15).
- *d = 1, ρ_H = 1.* K+ erzwingt (d_Ω, q) = (1,1) und u ∈ {1, 2}. Das stimmt.

**Reichweite:** (G)–(G3) brauchen g = 0, wegen S = K′ und dim C = 3m+d. Das ist für alle SK-Reste erfüllt. Lemma F braucht den generischen Rahmen (κ ≠ 0, übernommen).

### 3. Der partielle Quadriklift B₀

**Hergeleitet.**
- *Binär.* Ein Paar (b, Q_b) löst zwei Polynomidentitäten, eine auf Ω und eine auf Y. Beide sind linear in (b, Q_b) und haben binäre Koeffizienten, wenn die τ_j als binäre Lösungen des J-Systems aus 13.5 §2 gewählt sind. Das geht, weil die Eichungen dort binär HP₁ entsprechen.
  - Hinrichtung: der Herleitungsweg aus 13.5 §2, Punkte 2–3 (übernommen). Er ist linear in b und überträgt sich daher auf jede Kombination b, für die Σ b_ij a_i τ_j ∈ HP₂ gilt.
  - Rückrichtung: Auswertung bei der generischen inneren Richtung.
  - Bei d = 0 gilt L = 6n. Die H-Quadrikauswertung ist also injektiv, und Q_b ist durch b bestimmt.
  - Ein lineares System mit binären Koeffizienten hat einen über F₂ definierten Lösungsraum. Also ist B₀ binär.
- *Dimension.* S = HP₂ + ⟨a_i τ_j⟩, daher ist A*⊗F^c → S/HP₂ surjektiv. Also dim B₀ = 3c − δ.
- **Nachgerechnet** (`profile.py`, Teil 3): Für alle zehn d = 0-Reste gilt δ = 2c−k−g und dim B₀ = c+k+g = h*. Die Tabelle §2.2 stimmt zeilengleich.
- *Augmentierte Zeile.* Es gilt T = Δ(H³) ⊕ Lift(B₀):
  - Der Koszul-Teil ist T_H, mit dim T_H = 3k_H − L = 3n bei d = 0.
  - Die Lifts sind modulo HP₁³ unabhängig, denn ihre τ-Anteile sind die b ≠ 0.
  - Zusammen 3n + h* = m+k+g = dim T.

  Die Liftkoordinate ist die b-lineare Kombination der m19-Formel. Auf der Geraden ist sie alternierend: φ(x,x) = X(x)t(x) + Q(x) = 0, und φ(x,y)+φ(y,x) verschwindet wegen der dritten Identität. Sie skaliert also wie N.
- *Punktkerne bei HP₂ ≠ S.* Das Paritätsargument benutzt nur dreierlei:
  - eine Punktsumme Σ h_P = 0 mit h_P ∈ H_P⁰ ist der Wertetupel einer H-wertigen Quadrik G;
  - G(a) verschwindet auf Y und liegt in HP₂ ⊆ S, wegen S ∩ F^Ω = 0 bei d = 0 also überall;
  - die Quadrikauswertung ist injektiv.

  HP₂ = S wird nicht gebraucht. Bei c = 1 ergibt die Y-Identität Σ_ν ρ_t(B_ν)(X)·det(Q_ν(P), (P₀,P₁)) = 0. Daraus folgt die Punktbedingung Q(P) ∈ ⟨(P₀,P₁)⟩, am Nullpunkt (0,0,1) also Q(P) = 0.

**Präzisierungen (keine Fehler):**
- (i) In §2.1 bezeichnet b sowohl das Element von B₀ als auch den zweiten Geradenbasisvektor b′. Das ist eine Schreibkollision.
- (ii) Welcher Block ein Monom X_jX_k erhält, ändert die Liftkoordinate um Σ_{j<k} c_jk N_l. Das ist eine lineare Funktion des N⊗η-Blocks, und die Ränge bleiben gleich. Ich habe absichtlich die transponierte Konvention benutzt und dieselben Ränge erhalten.
- (iii) Für c ≥ 2 gibt es keinen Test. Das sagt Dot selbst.

### 4. Das Festigkeitslemma §2.3 und der Abgleich mit #1986

**Hergeleitet.**
- *Aus d_Ω = d folgt C_Y = S_Y.* Mit der Definition d_Ω = dim(C∩F^Ω) − u − ρ_J und ρ_J = dim Z = m+k gilt dim(K′ + C∩F^Ω) = (2m−k) + (u+m+k+d) − u = 3m+d = dim C. Also ist C = K′ + C∩F^Ω.
- *Zerlegung nach Punkten.* Die a-Multiplikatoren wirken auf Y_P im normierten Rahmen als Konstanten P_i/ℓ(P). Die sieben Werte sind verschieden, also trennen Polynome in a die Klassen. Daher gilt S_Y = ⊕_P S_{Y_P}. M_Y zerfällt ebenso, und dim M_Y = ℓ₀ = Σ ℓ_P.
- *Punktweise Festigkeit.* Bei ℓ_P = 0 ist |Y_P| = 2 dim S_{Y_P}. Das ist Astras Gruppenargument (`a10-a12/codex-astra-e11-c12-f2.md` §4, zweiter Absatz) bzw. Hebel §2, nur auf einen Punkt eingeschränkt. Es braucht nichts weiter als die Zerlegung.
- *Folgerungen.* Bei ℓ₀ = 1 sind alle W_P außer einem fest. Bei d = 1, ρ_H = 1 folgen d_Ω = d und ℓ₀ ∈ {0, 1}. Beides stimmt.

**Abgleich mit #1986.**
- *Definition.* `IsConstMat M N` (`E11BinaerPunkt.lean`, Z. 262) heißt: ∃ μ Λ, N a b = μ • Σ_j ι(Λ a b j) • q_j.
- *Weg von #1986:*
  - `pi_zero_of_zero` folgert aus M_Y = 0 (ℓ = 0), aus Brent (g − b₀f ∈ K′, b₀g ∈ K′) und aus der Stabilität von S_Y unter Einschränkung auf Y_P (`Kpp_Y_le`, also C_Y ⊆ S_Y): Verschwindet Σ v_j q_j auf Y_P, dann auch Σ v_j p_j.
  - Daraus entsteht ein lineares System mit Koeffizienten in k (`sys`, `sys_map`).
  - Der Abstieg `exists_ne_zero_of_map` liefert eine symmetrische binäre N ≠ 0 mit Spalten in D (`exists_const_sym`) und `isConstMat_of` mit μ = 1.
- *Gleiche Struktur.* Dot sagt: feste W_P, dann ein binäres lineares System, dann ein binäres Element ≠ 0, dann erst die Rangfallunterscheidung. Das ist dieselbe Gliederung; #1986 kommt ohne Zerlegung in drei Gruppen aus.

**Präzisierungen:**
- (a) „`IsConstMat` ist genau eine Instanz dieses Abstiegs“ stimmt nur im Sinn einer Existenzaussage. Man **wählt** ein festes binäres N. Dass die ursprüngliche bewegte N₀ aus `E11Elf.exists_sym` konstant ist, folgt nicht. #1986 weist selbst darauf hin, dass die Eindeutigkeit offen ist. Dots Satz „ein nichtnulliges Element kann schon über F₂ gewählt werden“ ist richtig. Er trägt auch den Rangschluss, denn `rank_ne_two` und `rank_one` gelten für jede symmetrische Matrix mit Spalten in D.
- (b) Die Empfehlung in §2.3 und §4 (Zeile 5), `IsConstMat` aus dem Lemma „mit der alten Dimensionsargumentation“ abzuleiten, ist durch #1986 überholt. Der Lean-Weg braucht die Gruppenzerlegung nicht.
- (c) *Hergeleitet:* Der Beweis von `pi_zero_of_zero` benutzt nur, dass M_Y ∩ F^{Y_P} = 0 ist. Ist ℓ_P = 0, liegt G = (g − b₀f)|_{Y_P} in S_Y, und b₀G liegt in C_Y = S_Y. Also ist G ∈ M_{Y_P} = 0. Damit gibt der Weg aus #1986 auch Dots punktweise Fassung (ℓ_P = 0 an einem Punkt, d_Ω = d), und zwar kürzer als das Dreigruppenargument.

### 5. Der neue A₁₀-Weg

**Nachgerechnet, unabhängig** (`a10_images.c`, `a10_color.py`). Ich habe nichts aus `partial_image.py` übernommen und vier Dinge bewusst anders gemacht:
- *Eichung:* In Q₁ sind die drei X₁-teilbaren Monome gestrichen (Dot streicht die X₀-teilbaren in Q₀). Der gemischte Koeffizient ist dann [X₀X₂]Q₀.
- *Zulässigkeit auf der Geraden:* punktweise. Es gibt ein lineares t mit Q(p) = (p₀,p₁)·t(p) an allen drei Punkten. Das ist gleichwertig mit den drei Koeffizientengleichungen, denn eine binäre Form auf F₂² ist durch ihre drei Werte bestimmt.
- *Liftkoordinate:* transponierte Halbbilinearform. Das Programm prüft an jeder Stelle, dass φ auf der Geraden alterniert.
- *Bilder:* Aufzählung **aller** Unterräume des 9-dimensionalen Quotienten über Schubertzellen statt lokaler Wahlen. Gezählt sind 511, 43 435, 788 035 und 3 309 747 Unterräume der Dimension 1–4, wie es die Gaußschen Binomialkoeffizienten verlangen.

| Größe | Dot | nachgerechnet |
|---|---|---|
| dim W₀, W_P (sechs Punkte), W_(0,0,1) | 1, 2, 3 | 1, 2, 3 (Elementzahlen 2, 4, 8) |
| Bilder mit Punktbedingung der Dimension 1/2/3 | 19 / 145 / 602 | 19 / 145 / 602 |
| Ranghistogramm, Dimension 3, gemischt (aufgefüllt) | r8: 60, r9: 348+3, r10: 156+30, r11: 4 | r8: 60, r9: 351, r10: 186, r11: 4 |
| Bilder mit vollem Rang 11 (A₁₀) | 4, Dimension 3 | 4, Dimension 3 |
| 13.2, n = 4: Bilder mit vollem Rang 14 | 138 (4 + 134) | 138 (4 + 134), Histogramme gleich |
| Ω-Typen je A₁₀-Bild | 15 | 15 |
| Vollrang-Elfermengen je Bild / insgesamt | 81 / 324 | 81 / 324 |
| Endpunktrang, Klassenrang | 19, 11 | 19, 11 bei allen 324 |
| Farbtest | alle 324 scheitern | alle 324 scheitern |

**Neu nachgerechnet:**
- *Ohne Filter.* Ohne Punktbedingung und ohne gemischten Filter erreichen genau dieselben vier Bilder den Rang 11; kein anderes der 831 981 Unterräume der Dimension 1 bis 3 erreicht ihn. Bei n = 4 sind es ebenso genau die 138. Für den A₁₀-Schluss braucht man also weder die Direktheit der Punktkerne noch den gemischten Koeffizienten. Der Schluss ist damit robuster als dargestellt.
- *Farbtest direkt.* Der Test benutzt das Matroid-Lemma nicht. Er probiert für jede der 11 Stellen alle sechs Zuordnungen Punkt → Farbe durch, die erste Stelle fest. Er bricht ab, sobald die drei Farbspannen nicht mehr direkt sind; das ist monoton, weil Direktheit sich auf Teilräume vererbt. Alle 324 Listen scheitern.
- *Matroid-Komponenten.* Ich verschmelze entlang der Fundamentalkreise zu allen 33 zyklisch verschobenen Reihenfolgen und färbe danach exakt. Das gibt dasselbe Komponentenhistogramm wie Dot (7: 6, 8: 21, 9: 42, 10: 9, 11: 3 je Bild), ohne Schleifen.
- *Positivkontrolle* (`a10_control.py`). Unter allen 1365 Elfermengen des ersten Bildes sind 27 färbbar, aber keine mit vollem augmentiertem Rang. Unter den Neunermengen sind 256 färbbar und haben unabhängige Zeilen. Der Test scheitert also nicht trivial.

**Hergeleitet.**
- *Matroid-Lemma.* Bei direkten Farbspannen zerfällt jede Relation in Farbanteile, die je für sich null sind. Eine minimale Relation mit mehreren Farben hätte also eine echte nichttriviale Teilrelation. Fundamentalkreise sind Kreise, das Verschmelzen ist also zulässig. Gebraucht wird nur diese notwendige Richtung.
- *Kopplung an FB Satz 1′ (übernommen).* (T1) verlangt V₀ = D₁⊕D₂⊕D₃. Die Ω-Endpunkte ℓ_c(t)ρ_c(t)ᵀ liegen in D_c, und der Rahmen ordnet die drei Punkte einer Geraden bijektiv den Farben zu. (T3) gibt η ≠ 0.
- *Koordinaten.* Die 3n Zeilen der B_ν und y_τ bilden eine Basis der Funktionale auf dem rechten Raum: q ist injektiv und τ ∉ HP₁. Die Endpunktkodierung ist also ein linearer Isomorphismus und erhält Relationen. Basiswahl im Bild und Eichung wirken als invertierbare Koordinatenwechsel.
- *Normierung.* B₀ = ⟨X₀,X₁⟩ ist durch einen binären Wechsel der äußeren Basis erreichbar. Die Prüfung über alle sieben Geraden ist äquivariant.
- *Θ-Injektivität.* Sie erzwingt elf verschiedene Typen mit vollem Zeilenrang.

**Nicht nachgebaut:** die „entspannte Zulässigkeit“ der 142 Bilder (Produktspann 87/114). Sie trägt den Schluss nicht.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Eine schlankere A₁₀-Formalisierung.** Der A₁₀-Alternativweg kommt ohne Punktkerne und ohne gemischten Koeffizienten aus. Ein Lean-Zertifikat bräuchte dann nur drei Dinge: B₀ binär und normiert, den reinen Rangtest über alle Unterräume des 9-dimensionalen Quotienten, und die Farbunmöglichkeit der 324 Listen. Vermutet: Das ist kürzer als der m19-Bildraumtest, weil die Klassifikation der lokalen Räume entfällt.
2. **Lokalisierte Festigkeit für ℓ₀ = 1.** Der lokalisierte Schluss aus #1986 (ℓ_P = 0 ⇒ `pi_zero_of_zero` an P) sollte für alle Fälle mit d_Ω = d und ℓ₀ = 1 einen festen Teilraum der Abbildungen liefern, die die sechs regulären W_P nach FP schicken: E₁₁ und 14.7 mit u = 1, C₁₂ Nr. 2 und 8. Vermutet: Er grenzt den beweglichen Fehler auf einen Block ein, ohne Astras Gruppenzerlegung.
3. **Ein Abschluss für 13.2.** Auch bei 13.2 hängen die 138 Vollrangbilder nicht an den Filtern. Vermutet: Der direkte Farbtest mit monotoner Direktheitsprüfung, verbunden mit schrittweiser Rangprüfung der augmentierten Zeilen, kommt bei 23–37 Typen je Bild durch, wo `color4.cpp` abgebrochen wurde. Er könnte 13.2 auf demselben Weg schließen.

---

## Programme und Reproduktion

Ordner `erkundung/char2-allgemein/opus-gegenlesung-f2-architektur/`:

| Datei | Inhalt |
|---|---|
| `profile.py` | Prüfpunkte 1–3: Restliste, (G1)–(G3)-Paare und Tupel, §2.2-Arithmetik |
| `a10_images.c` | Prüfpunkt 5: W_P, Zulässigkeit, alle Unterräume, Rangtest mit und ohne Filter, n = 3 und n = 4 |
| `a10_color.py` | Ω-Typen, Vollranglisten, Endpunkt- und Klassenrang, direkter Farbtest und Matroid-Test |
| `a10_control.py` | Positivkontrolle des Farbtests |
| `ausgabe-*.txt` | Referenzausgaben |
| `run.sh` | baut, rechnet alles neu und vergleicht mit den Referenzen; `--quick` ohne Positivkontrolle |

Voller Lauf `./run.sh`: Rückgabe 0, „All reference outputs match.“, etwa drei Minuten (davon 2,5 für die Positivkontrolle). Python 3 mit `-I` und `PYTHONSAFEPATH=1`, gcc mit `-O2 -Wall`.

## Gelesen

- `CLAUDE.md`, der Auftrag, die Dateiliste von `versuche/` (kein dort abgelegter Ansatz betrifft diese Gegenlesung).
- `chatgpt-f2-architektur.md` mit Ordner (`architecture.py`, `partial_image.py`, Ausgaben).
- `chatgpt-f2-kopplungspreis-44-9.md`, `chatgpt-m19-f2-kopplungspreis-abschluss.md`, `chatgpt-f2-kubik-m12-15.md` §2.
- `a10-a12/opus-binaerer-schritt-m10-12.md` §1, `a10-a12/fable-beweisarchitektur.md` §§1–2, `a10-a12/codex-astra-e11-c12-f2.md` §4, `a10-a12/chatgpt-c12-f2-e11-hebel.md` §§1–2, `a10-a12/opus-moonshot-c12.md` (Tabelle), `a10-a12/antigravity-c12-reste.md` (Übersicht, §3), `a10-a12/opus-gegenlesung-m12-ohne-e11.md` (K5a–K5g).
- `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` §§2–3.
- `opus-lean-e11-festigkeit.md` (#1986) und daraus `E11Festigkeit.lean` (`pi_zero_of_zero`), `E11BinaerPunkt.lean` (`IsConstMat`).
