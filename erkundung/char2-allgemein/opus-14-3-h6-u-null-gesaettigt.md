Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0: die gesättigten Restlagen

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-u-null-gesaettigt.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-u-null-gesaettigt/`. Gescheiterte Ansätze: `versuche/V-OH6UN-h6-u-null-gesaettigt.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- H6 = `chatgpt-14-3-h6.md` (Klassenbudget (Q), K6)
- OBU = `opus-14-3-h6-budget.md` (Lemma A, Lemma B, S* für H6)
- OHS = `opus-14-3-h6-saettigt.md` (Inaktivmodelle, Satz 1, Brent-Test der Breite null)
- OUR = `opus-14-3-h6-u-null-rest.md` (Satz 1′, Sättigungskriterium, Restregister bei u = 0)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 bis 3, Satz 2)
- AGS = `antigravity-saettigungsstarre.md` (Zweifarbenrelationen)

OHS, OUR und AGU sind nicht gegengelesen. Alles, was hier auf ihnen aufbaut, steht unter diesem Vorbehalt.

## 1. Ergebnis

| Lage bei u = 0 | Ergebnis | Art |
|---|---|---|
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation | **Nicht ausgeschlossen.** Drei Ansätze ohne Fortschritt, Hängestelle §5. | [H], [N] |
| **ρ′ = 1, κ₀ = 14** | **Ausgeschlossen.** Satz 2 (1) aus AGU, nachgeprüft. Dabei ergänzt: der Teil j = 13 (ein fehlender reiner Pfad), den AGU mit Lemma S zu früh abschneidet (§4). | [Ü], [H] |
| **ρ′ = 1, κ₀ = 13** | **Ausgeschlossen, ohne Brent-Test.** Es gibt kein Inaktivmodell, weder bei j = 14 noch bei j = 13. Hebel: Lemma P (eine Punktrelation braucht drei Zweifarbenrelationen) und die Träger von M (§3). | [H], [N] |
| ρ′ = 1, κ₀ = 12 ohne Gruppenrelation | **Nicht ausgeschlossen**, aber mit Anker: Lemma P gibt einen dreidimensionalen Code R ≅ A* von Zweifarbenrelationen. Die Aufzählung fehlt. Genaue Stelle §6. | [H] |
| Lemma P (§3.2) | Eine Punktrelation in Farbe c_ρ liefert für jede Form φ ≠ 0 auf A eine Zweifarbenrelation μ_φ in den beiden anderen Farben. Bei dim ker T = d gilt dim(L_{c′} ∩ L_{c″}) ≥ 3 + d. | [H] |
| Lemma S mit Punktrelation (§2) | Bei ρ′ = 1 spannen die reinen Tensoren von G′_in nur b′_in − 1 Dimensionen auf, wenn die Punktrelation in G′_in liegt. Dann ist auch j = 13 zulässig (ein fehlender reiner Pfad). | [H] |

Von den drei gesättigten Lagen des Auftrags ist damit **ρ′ = 1, κ₀ ∈ {13, 14} ausgeschlossen**. Offen bleiben die beiden Lagen ohne Gruppenrelation: ρ′ = 0, κ₀ = 11 und ρ′ = 1, κ₀ = 12. Für die ungesättigte Lage blieb keine Zeit.

## 2. Rahmen

**[Ü]** (OHS §2, OUR §2, OBU §§2–4.) r = 69, A = F₂³, X = F₂¹⁴, E = A⊗X, β = 25, D ≅ F₂², π′ = 2, u = 0, |Ω| = 17, zwei aktive Y mit dim D_Y = 2. B_c = Σ_p p⊗W′_{c,p}, B^E = Σ_c B_c ist direkt in E (dim 25). K4, Satz D, f₁ ≤ 1, Lemma S (f_j ≤ 2j − 1 für j ≤ 11, f₁₂ ≤ 22, f₁₃ ≤ 24, f₁₄ ≤ 27). G′ = ⊕_{c,p} W′_{c,p} hat die Dimension 25 + ρ′, J′ = ker(s: G′ → X) die Dimension 11 + ρ′. T: F₂^{κ₀} → J′, e_i ↦ g_i. Bei u = 0 gilt ρ′ ≤ 1 und κ₀ ≤ 14 (OUR §4.1).

**[Ü]** (AGU §4, Hilfssatz 1.) Ist ρ′_c = 1, so folgt aus (Q) und Lemma B: w_c ≥ 7, β_c ≥ 9 und dim G′_c = β_c + 1 ≥ 10.

*Nachprüfung* **[H]**: (Q) lautet bei u = 0 3(w_c + t_c) − β_c + j_c ≥ 17 mit t_c ≤ 2 − j_c. Mit β_c − w_c ≥ 2 (Lemma B) folgt 2w_c ≥ 19 − 3t_c − j_c ≥ 13 + 2j_c, also w_c ≥ 7 und β_c ≥ 9. G′_c → B_c ist surjektiv mit eindimensionalem Kern.

**[Ü]** (AGU §4, Hilfssatz 2.) Eine Punktrelation Σ_p p⊗w_p = 0 (w_p ∈ W′_{c,p}) hat an mindestens sechs Punkten einen Wert w_p ≠ 0.

*Bemerkung* **[H]**: Bei u = 0 ist k = dim ker ℰ ≤ 2. Im Fall α = 0 von AGU lägen dann alle Werte in einem höchstens zweidimensionalen Kern. Mit f₁ ≤ 1 (verschiedene Punkte, verschiedene Werte) und dem Hammingcode der Punktrelationen (Gewichte 3, 4, 7) ist das unmöglich, also sind bei u = 0 sogar alle sieben Werte ≠ 0. Benutzt wird nur „mindestens sechs“.

**[H] Lemma S mit Punktrelation.** Sei ρ′ = 1, G′_in = ⊕ W^in_{c,p} der Teil, den die Inaktiven erzeugen (b′ = dim G′_in), und j = dim s(G′_in). Die reinen Tensoren p⊗w mit w ∈ W^in_{c,p} liegen in B, ihre Rechten in s(G′_in). Ihr Spann hat die Dimension b′ − ε, wobei ε = 1 genau dann gilt, wenn die Punktrelation ganz in G′_in liegt, sonst ε = 0. Lemma S verlangt also b′ − ε ≤ f_j, nicht b′ ≤ f_j.

**[H] Folgerung für die gesättigten ρ′ = 1-Lagen.** Ist T auf J′ surjektiv (J′ ⊂ G′_in), so ist b′ − j = 12. j ≤ 12 ist ausgeschlossen (j + 11 > f_j). Es bleiben

- j = 14, b′ = 26 = dim G′ (kein fehlender Pfad), und
- **j = 13, b′ = 25** mit ε = 1 (ein fehlender reiner Pfad p_*⊗z in einer Gruppe (c_*, p_*), z ∉ X_in, und die Punktrelation liegt ganz unter den Inaktiven).

AGU (§4, Satz 2 (1) und (3)) schließt j = 13 mit „f₁₃ = 24 < 25“ aus. Das gilt nur bei ε = 0. Der Teil j = 13 mit ε = 1 wird hier mitbehandelt.

## 3. ρ′ = 1, κ₀ = 13

### 3.1 Struktur

**[H]** Nach Satz D und Griesmer ist dim ker T ≤ 1 für κ₀ ≤ 13, und dim ker T ≥ 13 − 12 = 1. Also ker T = ⟨M⟩ mit Gewicht m ≥ 9, M trifft mindestens sechs Geraden, und T ist auf J′ surjektiv. Wie in OHS §3.1 liegen die Gruppenwörter von M in jedem L_c, sie sind unabhängig, und n_c(M) ≥ 3 in jeder Farbe (n_c = Zahl der Punkte von Farbe c im Träger von M). Sei c_ρ die Farbe der Punktrelation, c′ und c″ die beiden anderen.

**[H] Teil j = 14** (b′ = 26, G′_in = G′). Σ_c dim L_c = 39 − 26 = 13, dim X = 26 − 12 = 14. Nach Hilfssatz 1 ist 13 − dim L_{c_ρ} = dim G′_{c_ρ} ≥ 10, also dim L_{c_ρ} ≤ 3. Wegen dim L_{c_ρ} ≥ n_{c_ρ}(M) ≥ 3 folgt n_{c_ρ}(M) = 3 und L_{c_ρ} = Spann der drei Gruppenwörter von M. Alle weiteren lokalen Wörter (13 − Σ_c n_c(M) Stück) liegen in c′ und c″. Außerdem β_{c_ρ} = 9, w_{c_ρ} = 7 (Hilfssatz 1 mit Gleichheit).

**[H] Teil j = 13** (b′ = 25, ein fehlender Pfad, ε = 1). Σ_c dim L_c = 39 − 25 = 14, dim X_in = 26 − 13 = 13. Hier ist dim G′_{c_ρ} = 13 − dim L_{c_ρ} + [c_* = c_ρ] ≥ 10, also dim L_{c_ρ} ≤ 4 und n_{c_ρ}(M) ∈ {3, 4}. Weitere Wörter dürfen auch in c_ρ liegen, bis dim L_{c_ρ} = 4.

**[H] Gewicht von M.** Die Punktrelation liegt in beiden Teilen unter den Inaktiven. Nach Hilfssatz 2 kommen also mindestens sechs Punkte in Farbe c_ρ bei den Inaktiven vor. M deckt davon n_{c_ρ}(M) ≤ 4 ab, die übrigen kommen von den 13 − m Inaktiven außerhalb von M. Also m ≤ 10 (j = 14) bzw. m ≤ 11 (j = 13).

### 3.2 Lemma P

**[H] Lemma P.** Sei Σ_p p⊗w_p = 0 eine Punktrelation in Farbe c_ρ, die ganz unter den Inaktiven liegt, mit w_p ≠ 0 an mindestens sechs Punkten. Sei K ⊂ F = F₂^{2κ₀} der Kern von Φ: F → X_in (Formalrechten a_i ↦ x_i, b_i ↦ y_i), und die Lage sei gesättigt, also K = (L₀,0) + (0,L₁) + diag(L₂) (OHS §3.1, OUR §4.3). Dann gibt es eine lineare Abbildung φ ↦ μ_φ von A* nach L_{c′} ∩ L_{c″}, die modulo ker T injektiv ist. Insbesondere gilt

    dim(L_{c′} ∩ L_{c″}) ≥ 3 + dim ker T.

*Beweis.* Σ_p p⊗w_p = 0 heißt Σ_p φ(p) w_p = 0 für jede Form φ. Wähle Hebungen w̃_p = Σ_{i∈S_p} v_{i,c_ρ} im Formalraum, S_p ⊂ Gruppe (c_ρ, p). Dann liegt k_φ = Σ_p φ(p) w̃_p in K, linear in φ. Sei etwa c_ρ = 2, also v_{i,2} = a_i + b_i und k_φ = (1_{S_φ}, 1_{S_φ}) mit S_φ = ⊔_{φ(p)=1} S_p. Aus k_φ = (λ₀ + λ₂, λ₁ + λ₂) mit λ_c ∈ L_c folgt λ₀ = λ₁ =: μ_φ ∈ L₀ ∩ L₁ und λ₂ = μ_φ + 1_{S_φ}. Die Zerlegung ist bis auf (λ, λ, λ) mit λ ∈ L₀ ∩ L₁ ∩ L₂ = ker T eindeutig. Liegt μ_φ in ker T, so ist 1_{S_φ} ∈ L₂, also 1_{S_p} ∈ L_{2,p} und w_p = 0 für alle p mit φ(p) = 1. Jede Form φ ≠ 0 hat aber vier solche Punkte, und höchstens einer davon hat w_p = 0. Für c_ρ = 0 und 1 geht es ebenso (dort ist μ_φ ∈ L₁ ∩ L₂ bzw. L₀ ∩ L₂). ∎

**[H] Folgerung (Zweifarbenfilter).** Bei κ₀ = 13 ist dim ker T = 1, also muss dim(L_{c′} ∩ L_{c″}) ≥ 4 sein. Da jedes weitere Wort diesen Schnitt um höchstens eins vergrößert, lässt sich der Filter schon in der Suche anwenden: Ein Zweig wird abgeschnitten, sobald der Schnitt mit den verbleibenden Wörtern 4 nicht mehr erreichen kann.

### 3.3 Aufzählung

**[N]** (`src/stage_a.cpp`, Grenze Σ_c n_c ≤ 14.) Stufe A gibt für m = 9, 10, 11 dieselben Träger wie OHS (1, 4, 21), byteweise gleich mit `opus-14-3-h6-saettigt/ref/A*.txt`. Roher K4 schneidet alle Träger mit Σ_c n_c ≥ 12 ab. Die Stufe-A-Bedingungen gelten auch bei ρ′ = 1, denn sie benutzen nur K4, Satz D und die Gruppenwörter von M.

**[N]** (`src/stage_bcg.py`, Ergänzung auf 13 Geraden modulo Stabilisator, alle Farben c_ρ mit passendem n_{c_ρ}(M), mindestens sechs Punkte in Farbe c_ρ, weitere Wörter durch Tiefensuche mit Zweifarbenfilter.) Kein Zweig erreicht den Filter, es entsteht kein Kandidat:

| Teil | m | Ergänzungen mit < 6 Punkten in c_ρ | abgeschnittene Zweige | Kandidaten | Modelle |
|---|---:|---:|---:|---:|---:|
| j = 14 | 9 | 41 568 | 198 121 | 0 | 0 |
| j = 14 | 10 | 46 702 | 83 305 | 0 | 0 |
| j = 13 | 9 | 56 406 | 6 669 958 | 0 | 0 |
| j = 13 | 10 | 76 006 | 5 495 383 | 0 | 0 |
| j = 13 | 11 | 39 375 | 1 290 160 | 0 | 0 |

**[N] Probe ohne Filter** (`rho1full`, Teil j = 14). Alle Kandidaten werden gebaut und voll geprüft (dim X, Nullwert, Punktrelationen je Farbe, Direktheit, K4, f₁, Sättigung): 945 917 Kandidaten bei m = 9 und 473 659 bei m = 10. **Kein einziger hat überhaupt eine Punktrelation**, in keiner Farbe. Der Zweifarbenschnitt erreicht höchstens die Dimension 2. Die genaue Verteilung steht in `ref/full.txt`. Das Ergebnis hängt bei j = 14 also nicht am Filter.

### 3.4 Folgerung

**[H]+[N]** Bei u = 0 gibt es in der Lage ρ′ = 1, κ₀ = 13 kein Inaktivmodell, weder mit j = 14 noch mit j = 13. **Die Lage ist ausgeschlossen**, ohne Brent-Test und ohne Koeffizientendaten von ℰ.

**[V]** Die Herleitung benutzt u = 0 nur über die Eingänge (Hilfssätze 1 und 2, Lemma S, Satz D), die AGU für alle u angibt. Sie dürfte also auch bei u = 1 und u = 2 gelten und dort κ₀ ≤ 12 bei ρ′ = 1 geben. Geprüft habe ich das nicht.

## 4. ρ′ = 1, κ₀ = 14

**[Ü]** (AGU §4, Satz 2 (1).) ker T ist der eindeutige [14, 2, 9]-Code. Er hat keine Nullspalte. Damit liefert jede Gruppe von Farbe c_ρ mit einem Inaktiven ein eigenes Wort in L_{c_ρ}, also dim L_{c_ρ} ≥ |P_{c_ρ}| ≥ 6, gegen Hilfssatz 1.

**[N]** (`src/control.py`.) Die Spaltentypen (z, a, b, c) eines binären [14, 2, ≥ 9]-Codes sind (0,4,5,5) und Vertauschungen. z = 0 in allen.

**[H] Nachprüfung mit beiden Teilen von §2.** dim ker T = 2, rank T = 12 = dim J′, also b′ − j = 12.

- **j = 14:** wie AGU. dim G′_{c_ρ} = 14 − dim L_{c_ρ} ≤ 14 − 6 = 8 < 10.
- **j = 13 mit ε = 1:** Die Punktrelation liegt unter den Inaktiven, also haben mindestens sechs Punkte von Farbe c_ρ Inaktive, und jede solche Gruppe trägt ein Wort von ker T. Also dim L_{c_ρ} ≥ 6 und dim G′_{c_ρ} = 14 − dim L_{c_ρ} + [c_* = c_ρ] ≤ 9 < 10.

In beiden Teilen widerspricht das Hilfssatz 1. **Die Lage ist ausgeschlossen.**

## 5. ρ′ = 0, κ₀ = 11 ohne Gruppenrelation (Hängestelle)

**[Ü]** (OUR §§4.3, 5.1.) Gesättigt mit ker T = 0. j = 14, b = 25 (s_* = 0, Σ_c dim L_c = 8) oder, nur bei verschiedenen Y-Punkten, j = 13, b = 24 (s_* = 1, Σ_c dim L_c = 9). dim Q = 6.

Drei Ansätze, keiner bringt einen Ausschluss (Ablage `versuche/V-OH6UN-h6-u-null-gesaettigt.md`):

1. **Direkte Aufzählung** (elf Geraden, Codes der Gesamtdimension 8 oder 9). Es gibt keinen Träger, der die Suche verankert. OUR §5.2 schätzt mindestens etwa 6·10⁷ Bahnen von Geradenmultimengen.
2. **K4 in Ebenenform** **[H]+[N]**: Für ein Inaktives i sei H_i ⊂ A die Ebene seiner Geraden und F_i = ⟨a_i, b_i⟩. Die Endpunkt- und Kreuztensoren von i spannen genau H_i⊗F_i auf. Also gilt: B^E direkt und K4 ⟺ der Raum der t ∈ A⊗K mit t ∈ ⊕_i H_i⊗F_i hat die Dimension dim K (nur die erzwungenen p_λ⊗k_λ der lokalen Wörter). `src/plane_check.py` bestätigt die Äquivalenz auf 2 562 Zufallskandidaten. Der Test ist schnell, aber er verwirft wenig: In derselben Stichprobe bestehen 456 der 2 562 Kandidaten (18 %). Die Zahl der Modelle bleibt zu groß.
3. **Anker über Zweifarbenrelationen** (wie Lemma P): Bei ρ′ = 0 gibt es keine Punktrelation. Eine Farblücke β_c − w_c = 1 gäbe über T⁻¹ eine Zweifarbenrelation, aber die Budgetzeilen lassen die Lücken 000 zu (OUR `ref/rows_u0.txt`), und dort gibt es keine Relation, an der die Suche ansetzen könnte.

**Genaue Stelle:** Modellaufzählung ohne jede Relation (ker T = 0, Lücken 000 möglich). Brauchbar wäre eine strukturelle Schranke, etwa für die Zahl der lokalen Wörter je Gerade oder für die Gruppengrößen, oder ein Brent-Test, der nur auf Teilkonfigurationen schaut. Für Letzteres fehlt die Monotonie (siehe Ablage).

## 6. ρ′ = 1, κ₀ = 12 ohne Gruppenrelation

**[H]** ker T = 0, rank T = 12 = dim J′. Nach §2 ist j = 14 (b′ = 26, Σ_c dim L_c = 10, dim L_{c_ρ} ≤ 2) oder j = 13 (b′ = 25, Σ_c dim L_c = 11, dim L_{c_ρ} ≤ 2 + [c_* = c_ρ]).

**[H] Anker aus Lemma P.** Mit ker T = 0 ist φ ↦ μ_φ injektiv. R = {μ_φ} ist ein dreidimensionaler Code in L_{c′} ∩ L_{c″}, isomorph zu A*. An jedem Punkt p mit L_{c_ρ,p} = 0 (bei j = 14 mindestens fünf, bei j = 13 mindestens vier) ist die Einschränkung von μ_φ auf die Gruppe (c_ρ, p) genau φ(p)·1_{S_p}. Ein Inaktives aus S_p liegt also genau dann im Träger von μ_φ, wenn φ(p) = 1. Daraus folgt:

- Jede Gruppe von Farbe c′ oder c″, die R trifft, enthält mindestens zwei Inaktive aus dem Träger von R. Für L_{c_ρ} = 0 heißt das: Jeder c_ρ-Punkt eines Mitglieds liegt im Spann der c_ρ-Punkte der übrigen Mitglieder (sonst gäbe es ein Wort vom Gewicht eins).
- Σ_q dim R|_{(c′,q)} + Σ_r dim R|_{(c″,r)} ≤ dim L_{c′} + dim L_{c″} ≤ 10. Bei L_{c_ρ} = 0 ist dim R|_{(c′,q)} der Rang der c_ρ-Punkte der Mitglieder.

Das ist ein Ersatz für den Träger von M. Es ist eine endliche Aufzählung, aber ich habe sie nicht geschrieben. Ein erster Versuch ohne Schranken (Multimengen bis zwölf Geraden) war zu langsam. Ein Widerspruch allein aus den Rangsummen folgt nicht: Zwei Gruppen vom Rang 2 je Farbe decken schon sechs Punkte ab (Rangsumme 8 ≤ 10).

**Genaue Stelle:** Aufzählung der Codes R ≅ A* mit S-Struktur (Teil j = 14 mit dim L_{c_ρ} ∈ {0, 1, 2}, Teil j = 13 dazu), dann Ergänzung auf zwölf Geraden, Modellprüfung und Brent-Test mit dim Q = 5.

## 7. Restregister bei u = 0 (nichtbinäres H6)

| Lage | Stand | Art |
|---|---|---|
| ρ′ = 0, κ₀ = 12 | ausgeschlossen (OHS §5, OUR §3) | [Ü] |
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation | offen, gesättigt. Fehlt: Modellaufzählung ohne Anker (§5) | [H] |
| ρ′ = 0, κ₀ ≤ 11 mit Gruppenrelation, κ₀ ≤ 10 ohne | offen, ungesättigt (OUR §5.4) | [Ü] |
| **ρ′ = 1, κ₀ = 14** | **ausgeschlossen (§4)** | [Ü], [H] |
| **ρ′ = 1, κ₀ = 13** | **ausgeschlossen (§3)** | [H], [N] |
| ρ′ = 1, κ₀ = 12 ohne Gruppenrelation | offen, gesättigt. Anker R ≅ A* (§6), Aufzählung fehlt | [H] |
| ρ′ = 1, κ₀ = 12 mit Gruppenrelation, κ₀ ≤ 11 | offen, ungesättigt (OUR §4.4) | [Ü] |
| ρ′ ≥ 2 | kommt bei u = 0 nicht vor (OUR §4.1) | [Ü] |

Masken und Muster aus OBU §6.1 gelten für alle offenen Zeilen weiter.

## 8. Gegenproben

- **[N] Positivkontrolle** (`src/control.py`): Eine von Hand gebaute Lage mit sieben Inaktiven und den drei Ebenensummen ihrer Farbe-2-Rechten in K zeigt in `analyse` genau eine Punktrelation in Farbe 2 (Profil (0, 0, 1)). Die Behauptung „die Prüfung sieht nie eine Punktrelation“ ist damit widerlegt.
- **[N] Verfälschte Gegenprobe (a):** „Die Aufzählung findet überhaupt keine Modelle.“ Derselbe Code im Modus `rho0` auf dem Träger vom Gewicht 9 aus OHS liefert 17 236 Modelle, wie OHS `ref/stage_bc.txt`. Widerlegt.
- **[N] Verfälschte Gegenprobe (b):** „Ein Zweifarbenschnitt der Dimension 2 kommt nie vor.“ In der Probe ohne Filter haben 36 522 Kandidaten genau diese Dimension (27 356 bei m = 9, 9 166 bei m = 10). Widerlegt, der Filter ist also nicht leer wahr.
- **[N] Verfälschte Gegenprobe (c):** Eine Referenz mit geänderter Zählung wird von `cmp` erkannt.
- **[N] Probe ohne Filter** (§3.3): Bei j = 14 hängt das Ergebnis nicht am Zweifarbenfilter.
- **[N] Ebenenform von K4** (`src/plane_check.py`): 2 562 von 2 562 Zufallskandidaten stimmen mit der direkten Prüfung überein.

## 9. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt python3 (nur Standardbibliothek) und einen C++-Compiler (g++ oder `$CXX`), kein pip. `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python läuft mit `-I -B`. Höchstens zwei Jobs laufen gleichzeitig. Schritte:

1. Stufe A, m = 9, 10, 11, Grenze 14 (C++), Vergleich mit `opus-14-3-h6-saettigt/ref/A*.txt`.
2. Stufe B/C mit Zweifarbenfilter, Teil j = 14 (m = 9, 10) und j = 13 (m = 9, 10, 11). Zählungen gegen `ref/bc.txt`, keine Modelle.
3. Stufe B/C ohne Filter, Teil j = 14. Zählungen gegen `ref/full.txt`, keine Punktrelation, Schnitt höchstens 2.
4. Kontrollen und Gegenproben (§8).

Der Prüfer vergleicht seine Ausgaben selbst mit `ref/`. Die SHA-256 der Referenzen stehen in der README.

**[N]** Probelauf von `taskset -c 0,1 sh run.sh` (zwei Kerne): alle Prüfungen `OK`, Rückgabecode 0, Wandzeit 935 s.

## 10. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/V-OH6UR-h6-u-null-rest.md`, `versuche/V-OH6ST-h6-saettigt.md`, die Liste von `versuche/`, unter `erkundung/char2-allgemein/`: OUR samt Programmen (`stage_a.cpp`, `stage_bc1.py`, `model.py`, `common.py`, `rows_u0.py`, `ref/rows_u0.txt`, `README.md`, `run.sh`), OHS samt `brent.cpp`, OBU (§§1–7), AGU (§§1–4), `opus-14-3-h6-budget/src/budget.py` (Kopf, `options`). `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Den Auftrag und OUR habe ich zuerst aus den damals offenen Pull Requests gelesen, sie liegen inzwischen auf `main`.
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: Aufzählungen und Proben etwa zwei Kernstunden, dazu der Probelauf von `run.sh`.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
