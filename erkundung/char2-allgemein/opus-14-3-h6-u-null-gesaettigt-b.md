Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat aus PR #2161: zweiter, unabhängiger Lauf desselben Auftrags (der erste ist PR #2162 unter `opus-14-3-h6-u-null-gesaettigt.md`). Die Pfadangaben im Text beziehen sich auf den Ordner `opus-14-3-h6-u-null-gesaettigt-b/` daneben.

# H6 bei 14.3, u = 0: die gesättigten Restlagen

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-u-null-gesaettigt.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-u-null-gesaettigt/`. Gescheiterte Ansätze: `versuche/V-OH6UNG-h6-u-null-gesaettigt.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OBU = `opus-14-3-h6-budget.md` (Lemma A, Lemma B, Sättigung, Budgetzeilen)
- OHS = `opus-14-3-h6-saettigt.md` (Inaktivmodelle, Satz 1, Brent-Test der Breite null)
- OUR = `opus-14-3-h6-u-null-rest.md` (Satz 1′, Sättigungskriterium, z-Vortest, fehlender reiner Pfad)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 und 2, Satz 2)

OHS, OUR und AGU sind nicht gegengelesen. Alles, was hier auf ihnen aufbaut, steht unter diesem Vorbehalt.

## 1. Ergebnis

| Lage | Ergebnis | Art |
|---|---|---|
| **ρ′ = 1, κ₀ = 14** | **Ausgeschlossen** (§4.1). Das ist Satz 2.1 aus AGU, mit einem korrigierten Zwischenschritt: AGU schließt j = 13 mit Lemma S aus. Bei einer Punktrelation im In-Teil ist das nicht richtig, der Widerspruch folgt aber auch bei j = 13. | [Ü], [H] |
| **ρ′ = 1, κ₀ = 13** | **Ausgeschlossen** (§4.2–4.4), bei gleichem und verschiedenem Y-Punkt. Nach Lemma S ist j ∈ {13, 14}. Bei j = 14 und bei j = 13 gibt es kein Inaktivmodell mit genau einer Punktrelation. Die Aufzählung prüft 18 758 114 Kandidaten. Jeder Kandidat mit Punktrelation verletzt K4. Die Brent-Bedingung wird dafür nicht gebraucht. | [H], [N] |
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation | **Nicht ausgeschlossen** (§3). Neu: ein lokales K4-Kriterium (Lemma V). Eine Stichprobe schätzt die Zahl der Inaktivmodelle auf etwa 10¹¹ bis 10¹² Bahnen. Eine Aufzählung Modell für Modell ist damit nicht machbar. Restregister: j = 14 (gleicher und verschiedener Y-Punkt), j = 13 nur bei verschiedenen Y-Punkten. | [H], [N], [V] |
| ρ′ = 1, κ₀ = 12 ohne Gruppenrelation | **Nicht ausgeschlossen** (§5). Neu: Lemma S gibt j ∈ {13, 14}, und der z-Test mit einem Slot schließt j = 13 bei gleichem Y-Punkt aus. Es bleiben j = 14 und j = 13 bei verschiedenen Y-Punkten. | [H], [N] |
| Vermutung P (§5.2) | In jeder gesättigten Lage mit einer Punktrelation im In-Teil ist K4 verletzt. Gilt sie, fällt ρ′ = 1 bei u = 0 ganz. Die Rechnung zu κ₀ = 13 stützt sie, bewiesen ist sie nicht. | [V] |

Die Lage ρ′ = 1 bei u = 0 ist damit auf κ₀ ≤ 12 beschränkt (vorher κ₀ ≤ 14). Die Inaktivmodelle hängen nicht von u ab. Die Ausschlüsse von κ₀ = 13 und 14 benutzen das Tupel u nur über die Eingänge (Hilfssätze 1 und 2 von AGU, Lemma S, Budgetzeilen). AGU formuliert diese Eingänge für alle u ∈ {0, 1, 2}. Ob der Ausschluss von κ₀ = 13 auch bei u = 1 und u = 2 trägt, habe ich nicht geprüft. Das ist der Teil von Antigravity.

## 2. Rahmen

**[Ü]** (OHS §2, OUR §2, OBU §§2–4.) r = 69, A = F₂³, X = F₂¹⁴, E = A⊗X, β = 25, π′ = 2, u = 0, |Ω| = 17, zwei aktive Y mit dim D_Y = 2. G′ = ⊕_{c,p} W′_{c,p} hat die Dimension 25 + ρ′, J′ = ker(s: G′ → X) die Dimension 11 + ρ′, T: F₂^{κ₀} → J′, e_i ↦ g_i. Satz D: ker T hat Mindestgewicht 9, sein Erzeuger M trifft mindestens sechs Geraden. K4: Die Kreuzklassen q_i⊗x_i der Inaktiven sind modulo B^E unabhängig. f₁ ≤ 1. Lemma S: Die reinen Tensoren mit Rechtsteil in einem j-dimensionalen Raum haben höchstens die Dimension f_j, mit f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27 (AGU §2, `opus-14-3-kappa.md`).

**[Ü]** (AGU §4.) Hilfssatz 1: Trägt Farbe c eine Punktrelation (ρ′_c = 1), so gilt dim G′_c ≥ 10. Hilfssatz 2: Eine Punktrelation Σ_p p⊗w_p = 0 hat an mindestens sechs Punkten p einen Wert w_p ≠ 0.

**[Ü]** (OUR §4.3.) Gesättigt heißt rank T = 11 + ρ′, also J′ ⊂ G′_in = ⊕ W^in_{c,p}, der Raum der Inaktivwerte. Dann gilt b′_in − j = 11 + ρ′ mit b′_in = dim G′_in und j = dim X_in. Die Struktur aus OHS §3.1 gilt: X_in = F₂^{2κ₀}/K, K = (L₀,0) + (0,L₁) + diag(L₂), L₀ ∩ L₁ ∩ L₂ = ker T.

### 2.1 Slots und Punktrelation in gesättigten Lagen

**[H] Lemma R.** In einer gesättigten Lage sei s = dim G′ − b′_in die Zahl der Slots (reine Richtungen, die nicht von Inaktiven erzeugt werden). Dann gilt:

1. s = 14 − j. Die Slotwerte sind modulo X_in unabhängig.
2. Jede Punktrelation liegt im In-Teil: Ihre Werte w_p liegen in W^in_{c,p}. Also hat B_in = Σ_{c,p} p⊗W^in_{c,p} die Dimension b′_in − ρ′.
3. Lemma S verlangt b′_in − ρ′ ≤ f_j.

*Beweis.* (1) s(G′) = X, s(G′_in) = X_in und ker s = J′ ⊂ G′_in. Also ist dim G′ − 14 = dim J′ = b′_in − j, das heißt s = 14 − j. Die s Slotwerte erzeugen X/X_in, das die Dimension 14 − j hat. Also sind sie dort unabhängig. (2) Projiziert man eine Relation Σ_p p⊗w_p = 0 nach A⊗(X/X_in), so bleibt Σ (Slotpunkt)⊗(Koeffizient · z̄_k) = 0. Die z̄_k sind unabhängig, also sind alle Slotkoeffizienten null. (3) B_in besteht aus reinen Tensoren mit Rechtsteil in X_in. ∎

**[H] Folgerung.** In den Lagen des Auftrags gilt:

| Lage | b′_in − j | ρ′ | Lemma S | j | s |
|---|---|---|---|---|---|
| ρ′ = 0, κ₀ = 11, ker T = 0 | 11 | 0 | j + 11 ≤ f_j | 13, 14 | 1, 0 |
| ρ′ = 1, κ₀ = 12, ker T = 0 | 12 | 1 | j + 11 ≤ f_j | 13, 14 | 1, 0 |
| ρ′ = 1, κ₀ = 13, ker T = ⟨M⟩ | 12 | 1 | j + 11 ≤ f_j | 13, 14 | 1, 0 |
| ρ′ = 1, κ₀ = 14, dim ker T = 2 | 12 | 1 | j + 11 ≤ f_j | 13, 14 | 1, 0 |

j = 12 fällt jedes Mal (23 > f₁₂ = 22). Zwei Slots kommen also nicht vor.

### 2.2 Zerlegung und z-Test mit Slots

**[H]** (Wie OUR §3.3, jetzt mit s Slots.) Es gilt X = X_in ⊕ Z mit dim Z = s, B^E = B_in ⊕ ⟨p_k⊗z_k⟩ und C_in ⊂ A⊗X_in. Also ist Q = Q_in ⊕ Q_z mit Q_z = (A⊗Z)/⟨p_k⊗z_k⟩ (dim 2s). Satz 1′ (OUR §4.2) verlangt für jede Lösung S(u) = Q. Wie in Lemma Z von OUR folgt daraus S_z(ū) = Q_z für den z-Teil ū ∈ Z⁴ der Y-Rechten. Dieser Test hängt nur von den Y-Punkten, den Nullfarben und den Slotlagen (c_k, p_k) ab.

**[N]** (`src/zslots.cpp`, unabhängig `src/zslots.py`, `ref/z1_*.txt`.) Ein Slot:

- gleicher Y-Punkt: **0 von 882** Fällen (7 Punkte × 6 Nullfarbentypen × 21 Slotlagen) bestehen;
- verschiedene Y-Punkte: 2016 von 3969 bestehen, genau wie der z-Vortest in OUR §3.3.

C++ und Python stimmen in beiden Zahlen überein.

**[H]+[N] Folgerung.** In jeder gesättigten Lage bei u = 0 mit gleichem Y-Punkt ist s = 0, also j = 14. Für ρ′ = 0 stand das schon in OBU §4 (Slotcode). Für ρ′ = 1 ist es neu.

## 3. ρ′ = 0, κ₀ = 11 ohne Gruppenrelation

### 3.1 Lage

**[Ü]+[H]** (OUR §4.3, §2.1 hier.) ker T = 0, T: F₂¹¹ → J bijektiv, b − j = 11, j ∈ {13, 14}. Σ_c dim L_c = 33 − b = 22 − j. Bei j = 14 ist Σ_c dim L_c = 8, X = F₂²²/K mit dim K = 8, und dim Q = 42 − 25 − 11 = 6. Sechs Aktive müssen Q aufspannen (Satz 1′). Bei gleichem Y-Punkt ist j = 14 (§2.2).

### 3.2 Lemma V: das lokale K4-Kriterium

**[H] Lemma V.** Sei F = ⊕_i F_i, F_i = ⟨a_i, b_i⟩ der Formalraum der κ₀ Inaktiven, K ⊂ F der Relationsraum und S ⊂ A⊗F der Spann der vier Formaltensoren p_i⊗a_i, q_i⊗b_i, r_i⊗(a_i + b_i), q_i⊗a_i jedes Inaktiven (ℓ_i = ⟨p_i, q_i⟩ seine Gerade, n_i ∈ A* die Form mit Kern ℓ_i).

1. S = ⊕_i ℓ_i⊗F_i.
2. Bild der 4κ₀ Formaltensoren in A⊗X_in hat die Dimension 4κ₀ − dim(S ∩ A⊗K).
3. S ∩ A⊗K = {T ∈ Hom(A*, K) : T(n_i) verschwindet auf F_i für alle i}.
4. Sei L_{c,p} der volle Relationsraum der Werte von (c, p). Die lokalen Relationen R = ⊕_{c,p} p⊗L_{c,p} (in Farbe c eingebettet) liegen in S ∩ A⊗K, und dim R = Σ_c dim L_c. Es gilt dim(S ∩ A⊗K) = dim R + ρ_in + δ. Dabei ist ρ_in die Zahl der Punktrelationen von B_in und δ = κ₀ − (Rang der Kreuzklassen modulo B_in) der K4-Defekt. K4 heißt also dim(S ∩ A⊗K) = dim R + ρ_in.

*Beweis.* (1) Die vier Tensoren liegen in ℓ_i⊗F_i (alle drei Farbpunkte liegen auf ℓ_i) und sind unabhängig. ℓ_i⊗F_i hat die Dimension 4. (2) Die Abbildung A⊗F → A⊗X_in hat den Kern A⊗K. (3) A⊗F → ⊕_i (A/ℓ_i)⊗F_i hat den Kern S. Schreibt man T ∈ A⊗K als Abbildung A* → K, so ist sein Bild bei i gleich T(n_i)|_{F_i}. (4) Für p⊗λ mit λ ∈ L_{c,p} gilt n_i(p) = 0 auf dem ganzen Träger. Die eingebetteten Wörter sind in A⊗F unabhängig, auch wenn ker T ≠ 0 ist, denn die Einbettungen der drei Farben liegen auf a-, b- und (a + b)-Koordinaten. Das Bild in (2) hat die Dimension dim B_in + κ₀ − δ = 3κ₀ − Σ_c dim L_c − ρ_in + κ₀ − δ. ∎

**[H] Lokale Folgerung (bei ρ_in = 0).** Für eine Gruppe (c, p) teilen die drei Geraden durch p die Mitglieder in Klassen C₁, C₂, C₃. Elemente von A⊗L_{c,p} liegen in A⊗K. Notwendig für K4 ist also: Es gibt kein Paar (μ₁, μ₂) ≠ 0 in L_{c,p}² mit μ₁ = 0 auf C₁, μ₂ = 0 auf C₂ und μ₁ + μ₂ = 0 auf C₃. Daraus folgt:

- Kein Wort von L_{c,p} liegt ganz auf einer Geraden.
- dim L_{c,p} ≤ n_{c,p}/2.

Das ist die rohe K4 aus OHS §3.2 in lokaler Form, ohne M.

### 3.3 Größe der Aufzählung

**[N]** (`src/estimate_k11.py`, Stichprobe.) Für zufällige geordnete Tupel von elf orientierten Geraden zählt das Programm die Kombinationen lokaler Codes mit Σ dim = 8, die die lokale Folgerung erfüllen. Dann wählt es eine davon gleichverteilt und prüft das volle Modell. Mit 2000 Tupeln (Saat 1) gilt:

- Im Mittel gibt es 54 944 Kombinationen je Tupel. Die Verteilung hat einen langen Schwanz: 100 Tupel geben im Mittel 20 448.
- 485 Tupel haben keine Kombination.
- Von den übrigen 1515 Ziehungen verletzen 940 K4 und eine hat einen Nullwert.
- 574 sind volle Modelle (dim X = 14, kein Nullwert, direkt, K4, f₁), also 38 %.

Der Standardlauf von `run.sh` wiederholt die Stichprobe mit 100 Tupeln (`ref/estimate.txt`: 23 ohne Kombination, 46 K4, 31 Modelle).

**[V]** Hochgerechnet: Es gibt mindestens C(52, 11)/1008 ≈ 6·10⁷ Bahnen von Geradenmultimengen, und je Tupel gibt es im Mittel einige 10⁴ lokal zulässige Codekombinationen, von denen gut ein Drittel Modelle sind. Das ergibt grob 10¹¹ bis 10¹² Inaktivmodelle bis auf GL₃(F₂) × S₃. Die Hochrechnung ist grob, weil geordnete Tupel die Multimengen ungleich gewichten. Am Schluss ändert das nichts: Der Brent-Test Modell für Modell (OHS: etwa 37 000 Modelle in 50 Minuten auf vier Kernen) ist um viele Größenordnungen zu teuer.

### 3.4 Hängestelle

**[H]** Drei Ansätze ohne Ausschluss (Ablage in `versuche/V-OH6UNG-h6-u-null-gesaettigt.md`):

1. **Aufzählung wie in OHS.** Ohne Gruppenrelation fehlt der Träger. Lemma V macht K4 lokal, aber die Zahl der Modelle bleibt bei etwa 10¹¹ (§3.3).
2. **Projektion auf Z = X/X_in (z-Test).** Sie greift nur bei j = 13 und schließt dort den gleichen Y-Punkt aus (das war schon bekannt). Bei verschiedenen Y-Punkten bestehen 2016 von 3969 Fällen. Bei j = 14 ist Z = 0.
3. **Duale Form von Satz 1′.** Q* ⊂ A*⊗X* ist ein sechsdimensionaler Raum von Formen, die B^E + C_in annullieren. Die Aktiven müssen mit Q* nicht ausgeartet paaren. Ein Element vom Rang eins (α⊗ξ) gäbe einen Test der Breite eins wie in SAT. Ob Q* ein solches Element enthält, hängt vom Modell ab, und ohne Modellliste lässt sich das nicht entscheiden.

**Genaue Stelle:** ρ′ = 0, κ₀ = 11, ker T = 0, j = 14 (beide Y-Lagen) und j = 13 (nur verschiedene Y-Punkte, 2016 Slot-Y-Lagen). Gebraucht wird ein Test, der nicht von der vollen Modellliste abhängt, oder eine viel schärfere Strukturaussage über die lokalen Codes.

## 4. ρ′ = 1, κ₀ ∈ {13, 14}

### 4.1 κ₀ = 14

**[Ü]** (AGU §4, Satz 2.1.) dim ker T = 2. Ein binärer [14, 2, ≥ 9]-Code hat die Spaltentypen (0, 4, 5, 5), also keine Nullspalte.

**[H] Korrektur und Schluss.** AGU folgert j = 14 aus b′_in = 25 > f₁₃. Nach Lemma R liegt die Punktrelation aber im In-Teil, also gilt dim B_in = b′_in − 1 = 24 ≤ f₁₃. j = 13 ist damit nicht ausgeschlossen, nur j = 12. Der Schluss gilt trotzdem für beide j:

- Jedes Inaktive liegt im Träger von ker T (keine Nullspalte), und ker T ⊂ L_c. Also hat jede Inaktivgruppe (c, p) dim L_{c,p} ≥ 1, und es gilt dim L_c ≥ g_c, die Zahl der Inaktivgruppen in Farbe c.
- In der Relationsfarbe c gilt g_c ≥ 6, denn nach Hilfssatz 2 hat die Relation mindestens sechs Werte, und nach Lemma R liegen sie in Inaktivgruppen.
- Also ist dim G′_c = (14 − dim L_c) + s_c ≤ 8 + 1 = 9 < 10, gegen Hilfssatz 1.

**ρ′ = 1, κ₀ = 14 ist ausgeschlossen**, bei j = 13 und j = 14.

### 4.2 κ₀ = 13: Struktur

**[H]** dim ker T = 1 (Griesmer), ker T = ⟨M⟩, rank T = 12 = dim J′, die Lage ist gesättigt. Nach §2.1 ist j ∈ {13, 14}, s = 14 − j, Σ_c dim L_c = 27 − j = 13 + s, dim X_in = j. Bei gleichem Y-Punkt ist s = 0 (§2.2).

**[H] Schranken in der Relationsfarbe c.**

- Hilfssatz 1: dim G′_c = 13 − dim L_c + s_c ≥ 10, also dim L_c ≤ 3 + s_c ≤ 3 + s.
- Die Gruppenwörter von M sind unabhängig, und n_c(M) ≥ 3 (OHS §3.1). Also gilt n_c(M) ≤ 3 + s.
- Hilfssatz 2 und Lemma R: Die Relation trifft mindestens sechs Inaktivgruppen in Farbe c. Alle Trägerinaktiven von M liegen in den n_c(M) Gruppen von M. Mindestens 6 − n_c(M) Gruppen enthalten nur Inaktive außerhalb des Trägers. Also gilt 13 − m ≥ 6 − (3 + s), m ≤ 10 + s.

Damit genügen die Träger mit m ∈ {9, 10} bei s = 0 und m ∈ {9, 10, 11} bei s = 1.

**[N]** (`src/stage_a.cpp`, unverändert aus OUR.) Stufe A mit Σ_c n_c ≤ 13 bzw. ≤ 14 gibt für m = 9, 10, 11 genau die Träger von OHS: 1, 4 und 21 Klassen, byteweise gleich mit `opus-14-3-h6-saettigt/ref/A9.txt` bis `A11.txt`. Die Schranke für Σ_c n_c kommt aus Σ_c dim L_c ≤ 14.

### 4.3 κ₀ = 13: Aufzählung

**[N]** (`src/stage_bc13.py`.) Je Träger werden 13 − m weitere orientierte Geraden ergänzt (modulo Stabilisator). Die Codes L_c enthalten die Gruppenwörter von M. Weitere 13 + s − Σ_c n_c(M) Dimensionen werden auf beliebige Gruppen verteilt, je Gruppe als Erweiterung ohne Wort vom Gewicht eins. Geprüft wird:

- ker T = ⟨M⟩ (dim K = Σ_c dim L_c − 1);
- dim X_in = 14 − s;
- kein Nullwert;
- **genau eine Punktrelation**: dim B_in = b′_in − 1;
- K4 (Rang 13 modulo B_in, nach Lemma R gleichwertig zu modulo B^E);
- f₁ im In-Teil.

Die Filter nach §4.2 (Relationsfarbe mit mindestens sechs Gruppen, dim L_c ≤ 3 + s) werden vor den Prüfungen angewendet und eigens gezählt (`nocolour`, `colourcap`). Die Slots ändern keine dieser Prüfungen, denn ihre Werte liegen außerhalb von X_in (Lemma R).

| s | m | Ergänzungen | gefiltert (`nocolour` / `colourcap`) | Kandidaten | keine Relation | ker T zu groß | Nullwert | Relation, aber K4 verletzt | **Modelle** |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 9 | 7 836 | 17 334 / 926 436 | 939 906 | 939 792 | 0 | 0 | 114 | **0** |
| 0 | 10 | 3 144 | 26 874 / 614 456 | 472 003 | 471 781 | 0 | 0 | 222 | **0** |
| 1 | 9 | 14 634 | 10 536 / 9 239 653 | 6 467 589 | 6 324 865 | 25 201 | 115 573 | 1 950 | **0** |
| 1 | 10 | 12 061 | 17 957 / 9 815 211 | 8 125 696 | 7 868 690 | 8 135 | 228 777 | 20 094 | **0** |
| 1 | 11 | 2 441 | 11 524 / 3 940 662 | 2 752 920 | 2 669 989 | 57 | 77 209 | 5 665 | **0** |
| Summe | | | | 18 758 114 | | | | 28 045 | **0** |

Mehr als eine Relation kam nie vor, ebenso keine Verletzung von dim X_in oder f₁. **In keiner Zeile gibt es ein Modell.** Jeder Kandidat mit genau einer Punktrelation verletzt schon K4.

**Nicht gemacht: Gegenkontrolle ohne Filter.** Einen Lauf ohne die beiden Filter (s = 0, m = 9) habe ich nach 27 Minuten Prozessorzeit abgebrochen (Regel 15). Er hat keine Ausgabe und gehört nicht zum Ergebnis. Ohne Hilfssatz 1 und 2 müsste man außerdem die Träger bis m = 13 durchgehen.

**[N] Prüfung des Programms.** Mit NIN = 12, ohne Relation (RHO = 0) und Σ_c dim L_c = 11 ist `stage_bc13.py` die Stufe B/C von OHS. Auf den Trägern m = 9 und m = 10 gibt es genau die Zahlen von OHS §3.2 wieder: 31 444 und 25 860 Kandidaten, 14 208 und 11 229 K4-Ausfälle, **17 236 und 14 631 Modelle** (`run.sh` Schritt 4).

### 4.4 Folgerung

**[H]+[N]** Bei ρ′ = 1, κ₀ = 13, u = 0 gibt es kein gesättigtes Inaktivmodell, weder bei j = 14 noch bei j = 13. Die Lage ist ausgeschlossen, bei gleichem und verschiedenem Y-Punkt, ohne Brent-Test und ohne Koeffizientendaten von ℰ. Sie hängt an Lemma S, K4, Satz D (über die Träger von Stufe A), Hilfssatz 1 und 2 (AGU) und an Lemma R.

Mit §4.1 gilt bei u = 0: **ρ′ = 1 ⇒ κ₀ ≤ 12.**

**[H]** Die Inaktivmodelle von §4.3 benutzen u nicht. Die Filter benutzen Hilfssatz 1 und 2, die AGU für alle u ∈ {0, 1, 2} angibt. Ob der Ausschluss deshalb auch bei u = 1 und u = 2 gilt (dort ist dim D_Y kleiner und ein Teil der Ω sind Referenzen), habe ich nicht geprüft. Antigravity bearbeitet diesen Teil.

## 5. ρ′ = 1, κ₀ = 12 ohne Gruppenrelation

### 5.1 Was gilt

**[H]** ker T = 0, rank T = 12 = dim J′, gesättigt (OUR §4.3). Nach §2.1 ist j ∈ {13, 14} und Σ_c dim L_c = 24 − j ∈ {10, 11}. Bei gleichem Y-Punkt ist j = 14 (§2.2). dim Q = 5. Bei j = 13 gilt Q_in = 3, Q_z = 2.

**[H]** Die Schranken aus §4.2 gelten ohne M: dim L_c ≤ 3 + s_c in der Relationsfarbe, mindestens sechs Gruppen dort. Ohne M gibt es aber keinen Träger. Die Aufzählung hat dieselbe Größenordnung wie in §3.3 und ist nicht machbar.

### 5.2 Vermutung P

**[V] Vermutung P.** In jeder gesättigten Inaktivlage (X_in = F/K, K = (L₀,0) + (0,L₁) + diag(L₂)) mit genau einer Punktrelation im In-Teil ist K4 verletzt, also dim(S ∩ A⊗K) ≥ dim R + 2 (Lemma V).

Belege:

- **[N]** In der Aufzählung von §4.3 haben 28 045 Kandidaten genau eine Punktrelation, und jeder verletzt K4. Die Filter von §4.2 wirken vor dieser Prüfung. Gezählt sind also nur Kandidaten, die sie bestehen.
- **[H] Teilbeweis.** Sei die Relation in Farbe 0, T_rel = Σ_i μ_i p_i⊗a_i ∈ S ∩ A⊗K. Ein Element (λ, 0) liegt genau dann in K, wenn λ ∈ L₀ + I mit I = L₁ ∩ L₂. Also ist T_rel = λ⁽⁰⁾ + ι⁽⁰⁾ mit λ ∈ A⊗L₀ und ι ∈ A⊗I, in Farbe 0 eingebettet. Mit ι gehören auch ι⁽¹⁾ (in Farbe 1 eingebettet) und ι⁽²⁾ = ι⁽⁰⁾ + ι⁽¹⁾ zu A⊗K. Setze d_i = n_i(Spalte_i(ι)). Nach Lemma V(3) ist das Bild von ι⁽⁰⁾ bei i gleich (d_i, 0) und das von ι⁽¹⁾ gleich (0, d_i). Ist d = 0 für eine Wahl von ι, so liegen ι⁽¹⁾ und ι⁽²⁾ in S. Gilt K4, so ist S ∩ A⊗K = R ⊕ ⟨T_rel⟩. Schreibt man ι⁽¹⁾ und ι⁽²⁾ in dieser Summe und vergleicht die Spalten auf a- und b-Koordinaten, so folgt Spalte_i(ι) ∈ ⟨q_i⟩ ∩ ⟨r_i⟩ = 0. Also ist ι = 0, T_rel = λ⁽⁰⁾, und jede Spalte von λ in der Gruppe (0, p) ist ein Vielfaches von p. Dann ist T_rel ∈ R, und die Relation ist keine Punktrelation, ein Widerspruch. **Der Fall d ≠ 0** (Defekt an Inaktiven in Gruppen mit lokaler Relation in Farbe 0) ist offen.

Gilt Vermutung P, so fallen §5 und jede gesättigte Lage mit ρ′ = 1, unabhängig von u.

### 5.3 Hängestelle

**Genaue Stelle:** ρ′ = 1, κ₀ = 12, ker T = 0, j = 14 (beide Y-Lagen) und j = 13 (verschiedene Y-Punkte). Fehlt: der Fall d ≠ 0 von Vermutung P oder eine Modellaufzählung ohne Träger. Drei Ansätze: Aufzählung (zu groß wie §3.3), z-Test (§2.2, greift nur bei gleichem Y-Punkt), Vermutung P (Teilbeweis).

## 6. Restregister bei u = 0 (nichtbinäres H6)

| Lage | Stand | Art |
|---|---|---|
| ρ′ = 0, κ₀ = 12 | ausgeschlossen (OHS §5, OUR §3) | [Ü] |
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation | offen, gesättigt. j = 14, oder j = 13 nur bei verschiedenen Y-Punkten. Fehlt: ein Test ohne Modellliste (§3.4) | [H], [N] |
| ρ′ = 0, κ₀ ≤ 11 mit Gruppenrelation, κ₀ ≤ 10 ohne | offen, ungesättigt (unverändert, OUR §5.4) | [Ü] |
| ρ′ = 1, κ₀ = 14 | **ausgeschlossen (§4.1)** | [Ü], [H] |
| ρ′ = 1, κ₀ = 13 | **ausgeschlossen (§4.4)** | [H], [N] |
| ρ′ = 1, κ₀ = 12 ohne Gruppenrelation | offen, gesättigt. j = 14, oder j = 13 nur bei verschiedenen Y-Punkten. Fehlt: Vermutung P (Fall d ≠ 0) oder eine Aufzählung (§5) | [H], [N] |
| ρ′ = 1, κ₀ = 12 mit Gruppenrelation, κ₀ ≤ 11 | offen, ungesättigt (unverändert) | [Ü] |
| ρ′ ≥ 2 | kommt bei u = 0 nicht vor (OUR §4.1) | [Ü] |

## 7. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt python3 (nur Standardbibliothek), einen C++-Compiler (g++ oder `$CXX`), cmp und grep, kein pip. `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python läuft mit `-I -B`. Höchstens zwei Jobs laufen gleichzeitig. Geschrieben wird nur in ein temporäres Verzeichnis (`OUT`, Vorgabe `mktemp -d`).

Schritte:

1. Stufe A für m = 9, 10 (Grenzen 13 und 14) und m = 11 (Grenze 14), Vergleich mit den Trägern von OHS.
2. z-Test mit einem Slot, C++ gegen Referenz und gegen die Python-Fassung.
3. Aufzählung κ₀ = 13: s = 0 für m = 9, 10 und s = 1 für m = 9, Statistik gegen `ref/`, keine Modelldatei darf Zeilen haben. Mit `FULL=1` zusätzlich s = 1 für m = 10 und 11.
4. Wiedergabe der Stufe B/C von OHS für m = 9, 10.
5. Verfälschte Gegenproben:
   - (a) Behauptung: „Bei κ₀ = 13 hat kein Kandidat genau eine Punktrelation“, der Relationstest schlägt also nie an. Bei s = 0, m = 9 zählt der Lauf 114 Kandidaten mit genau einer Relation (alle verletzen K4). Die Behauptung ist widerlegt, der Relationstest schlägt also an. Dass das Programm Modelle findet, wenn es welche gibt, zeigt Schritt 4.
   - (b) Behauptung: „Mit einem Slot bei gleichem Y-Punkt wird auch das schwächere Ziel 2s − 1 nie erreicht.“ Der z-Test findet bestehende Fälle. Die Behauptung ist widerlegt, der z-Test kann also bestehen.
   - (c) Eine verfälschte Referenz wird von `cmp` erkannt.
6. Stichprobe zu §3.3 mit 100 Tupeln gegen `ref/estimate.txt`.

**[N]** Probelauf `taskset -c 0,1 sh run.sh`: Rückgabecode 0, alle Prüfungen bestanden, 940 Sekunden Wandzeit (etwa 16 Minuten), etwa 20 Minuten Prozessorzeit. Die Referenzen für s = 1, m = 10 und 11 (`ref/m13_1_10.err`, `ref/m13_1_11.err`) stammen aus Einzelläufen desselben Programms vor zwei Änderungen, die nur Umgebungsvariablen und Kommentare betreffen. Den Pfad `FULL=1` als Ganzes habe ich nicht laufen lassen. Die SHA-256 der Referenzen stehen in `ref/SHA256SUMS`.

## 8. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/V-OH6UR-h6-u-null-rest.md` und die Liste von `versuche/`, unter `erkundung/char2-allgemein/`: OUR samt Programmen, OHS samt Programmen (`stage_a.cpp`, `stage_bc.py`, `model.py`, `brent.cpp`), OBU §§2–4, AGU §§3–4 und die Stellen zu ρ′ = 1, `auftrag-antigravity-14-3-h6-u-eins-zwei-rest.md` (Kopf). Die Lemma-S-Werte f₁₂, f₁₃, f₁₄ habe ich per Suche in `opus-14-3-kappa.md` und AGU nachgeschlagen. `PROTOKOLL.md` (Kopf, §§5 und 11.1), `STATUS.md` (Ende) und `LOG.md` (Ende) habe ich erst nach der Rechnung gelesen, vor dem Commit. Einen PR mit dem Titelanfang `antigravity-14-3-h6-u-eins-zwei-rest` gab es bei Arbeitsbeginn nicht.
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: etwa 2,5 Kernstunden, jeder Rechenblock unter 30 Minuten. Davon entfallen etwa 45 Kernminuten auf die Aufzählungen zu κ₀ = 13 (s = 1, m = 9 bis 11), 27 Minuten auf den abgebrochenen Lauf ohne Filter, 20 Minuten auf den Probelauf und der Rest auf Stufe A, z-Tests (auch ein nicht benutzter Lauf mit zwei Slots, abgebrochen, nachdem Lemma R zwei Slots ausschloss), Stichproben und Gegenproben.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
