Außerhalb der Stufen, ungeprüft, kein Status.

# Beweisarchitektur für m = 10–12 über F₂: binäre Fassung, Relationen unter den Rang-zwei-Stellen

**Autor:** Claude Code (Fable). **Auftrag:** `erkundung/a10-a12/auftrag-fable-beweisarchitektur.md` (Auftragsnummer `fable-beweisarchitektur`).

**Lesestand:** Der Auftrag entstand in `ab9c17b73ffed32d320575b18718f8a9fe49e39e` auf einem Seitenzweig. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `8e84d2c839a432c904816694143ec3370c8e8165` (Merge von Pull Request #1718). An diesem Stand habe ich gearbeitet.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-beweisarchitektur/` selbst gerechnet. *übernommen (Quelle)*: aus der genannten Datei, nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean-Lauf.

---

## Kurzantwort

1. **Für die A-Profile gibt es einen kürzeren und einheitlichen Weg** (hergeleitet, mit einer Aufzählung nachgerechnet, §§1–6). Er gilt für m = 10, 11, 12 zugleich und deckt jedes Profil mit g = d = 0 ab, also A₁₀, A₁₁, A₁₂ und auch D₁₁ und B₁₂. Der Kern:
   - Eine Zählidentität zeigt r = 6m − |Ω| + σ/2 mit drei Fehlbeträgen σ ≥ 0. Bei r = 5m − 1 und |Ω| = m + 1 ist das Verfahren **straff**. Dann liegt genau Astras abstrakter Datensatz vor. Das folgt rein binär, ohne bewegten Rahmen.
   - Einsetzen (Spalten streichen) mit dem bekannten Rang von ⟨3,2,k⟩ für k < m ersetzt Astras abstrakte Induktion.
   - Jede Relation unter den Rang-zwei-Stellen braucht mindestens **neun** Stellen. Es gibt mindestens zwei unabhängige Relationen. Also ist |Ω| ≥ 14 und damit m ≥ 13.
   - Astras Zählung b ≤ 2, die Summe S, die 42 Rahmen, N ≥ S − 3 und der Maskentest entfallen. An ihre Stelle tritt eine Aufzählung der Relationen mit höchstens acht Stellen (12 s in Python).
2. **Die Gegenkontrolle besteht** (nachgerechnet). Die drei binären Verfahren der Länge 5m − 1 für m = 16, 17, 18 aus dem Katalog sind straff. An ihnen gelten alle Hilfssätze, mehrere mit Gleichheit. Ihre kleinsten Relationen haben genau neun Stellen. Der Weg kann also nicht für alle m gelten, und er tut es auch nicht: Bei m = 13 lässt die Zählung |Ω| = 14 zu.
3. **Für E₁₁ habe ich keinen kürzeren vollständigen Beweis gefunden.** Ein Teilgewinn (hergeleitet, §8): Der Frobenius-Dreh bildet die linearen H-Relationen injektiv nach U ab, also u ≥ 3n − k_H. Damit fällt u = 0 bei E₁₁ ohne den Momenttest über 651 Flachs. Das ist Dots Hebel, direkt aus den Profildaten. Astras Fälle k_H = 10 und u = 2 bleiben nötig.
4. **C₁₂ ist nicht ausgeschlossen.** B₁₂ fällt jetzt ohne Diagonalschritt, weil es straff ist.
5. **Kosten (Schätzung, §10).** m = 10 kostet etwa 6–11 statt 9–17 Sitzungen. A₁₁ und A₁₂ kosten danach nichts mehr. Das Bündel A₉ mit m = 10 und 11 liegt bei etwa 20–36 statt 23–42 Sitzungen. Der teuerste Posten bleibt Astras E₁₁-Stufe.

---

## 1. Binäres Wörterbuch

**Hergeleitet.** Gegeben sei ein Verfahren der Länge r für ⟨3,2,m⟩ über F₂ mit Stellen t: AB = Σ_t ⟨A_t, A⟩⟨B_t, B⟩ C_t, mit A_t ∈ F₂^{3×2}, B_t ∈ F₂^{2×m}, C_t ∈ F₂^{3×m}. Die drei **Farben** c = 1, 2, 3 sind die Vektoren v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂ von F₂². Es sei J = [[0,1],[1,0]]. Setze

- ℓ_c(t) = A_t v_c ∈ F₂³ (linker Wert), ρ_c(t) = B_tᵀ J v_c ∈ X := F₂^m (rechter Wert);
- E = F₂^{3×m} mit ⟨M, N⟩ = Σ M_{ik} N_{ik}; für ℓ ∈ F₂³, ρ ∈ X ist ℓρᵀ ∈ E.

Es gilt ℓ₃ = ℓ₁ + ℓ₂ und ρ₃ = ρ₁ + ρ₂. Die Punkte P der Fano-Ebene sind die sieben Vektoren ≠ 0 von F₂³, die Geraden die Dreiermengen {P, Q, P + Q}.

**(W0) Brent in Farben.** Das Verfahren ist genau dann richtig, wenn für alle Farben c, c′ und alle M ∈ E gilt

  Σ_t ⟨ℓ_c(t) ρ_{c′}(t)ᵀ, M⟩ C_t = [c ≠ c′] · M.

Beweis: Die Brent-Gleichung für A = x vᵀ, B = w yᵀ lautet Σ_t ⟨A_t, x vᵀ⟩⟨B_t, w yᵀ⟩ C_t = (vᵀw) x yᵀ. Mit v = v_c und w = J v_{c′} ist vᵀw = det(v_c, v_{c′}), über F₂ also [c ≠ c′]. Die neun Paare (v_c, J v_{c′}) spannen F₂² ⊗ F₂² auf.

**Stellentypen.** Eine Stelle heißt **Y-Stelle der Klasse c**, wenn ℓ_c(t) = 0 ist (linker Rang eins; dann sind die beiden anderen linken Werte derselbe Punkt). Sonst ist sie eine **Ω-Stelle**: Die drei linken Werte sind die drei Punkte einer Geraden L_t. Die Zuordnung Farbe ↦ Punkt heißt ihr **Rahmen**. Für eine Ω-Stelle ist R_t: P_{t,c} := ℓ_c(t) ↦ ρ_c(t) linear auf der Geraden.

**Pfadvektor und Pfadraum.** z(t) = (ℓ_c(t) ρ_c(t)ᵀ)_{c=1,2,3} ∈ E³, V = Spann der z(t). D_c = Spann der ℓ_c(t) ρ_c(t)ᵀ ⊆ E (Projektion von V auf die Farbe c), V₀ = D₁ + D₂ + D₃ ⊆ E.

**(W1) Pfadrang.** Sind die Produkte A_t ⊗ B_t linear unabhängig (bei minimaler Länge immer), so ist dim V = r − 3m.

Beweis: Die lineare Abbildung Π: A ⊗ B ↦ (A v_c (BᵀJ v_c)ᵀ)_c hat als Kern genau die 3m Elemente τ_N = Σ_{j} (x e_jᵀ) ⊗ (e_j yᵀ) für N = x yᵀ, linear fortgesetzt. Brent sagt: Jedes τ_N liegt im Spann R der Produkte. Also ist V = Π(R) und dim V = dim R − 3m. ∎

Für x ∈ F₂^r mit Σ_t x_t z(t) = 0 (eine **Verfahrensrelation**) ist Σ_t x_t A_t ⊗ B_t = τ_N mit N = N(x) = Σ_t x_t ℓ_c(t) ρ_{c′}(t)ᵀ für jedes Paar c ≠ c′. Die Abbildung x ↦ N(x) ist injektiv.

**(W2) Y-Stellen einer Klasse.** Die Pfadvektoren der Y-Stellen der Klasse c sind linear unabhängig und liegen in V^{(c)} = {v ∈ V : v_c = 0}. Also |Y_c| ≤ dim V − dim D_c.

Beweis: Eine Verfahrensrelation x mit Träger in Y_c hat N(x) = Σ x_t ℓ_c(t) ρ_{c′}(t)ᵀ = 0, also x = 0. ∎

**(W3) Klassen.** Für M ⊥ V₀ sei ν(M) = (⟨ℓ₁(t) ρ₂(t)ᵀ, M⟩)_t. Nach (W0) ist Σ_t ν(M)_t C_t = M, also ist ν injektiv. Auf jeder Stelle mit linkem oder rechtem Rang eins verschwindet ν(M): Ist etwa ℓ₂ = 0, so ist ℓ₁ρ₂ᵀ = ℓ₁ρ₁ᵀ + ℓ₃ρ₃ᵀ; die übrigen Fälle gehen ebenso. Folglich

  codim V₀ ≤ |Ω|, und die **Klassen** [t] := [ℓ₁(t) ρ₂(t)ᵀ] ∈ E/V₀ der Ω-Stellen erzeugen E/V₀.

Für eine Ω-Stelle ist [P R_t(Q)ᵀ] für je zwei verschiedene Punkte P, Q ihrer Geraden dieselbe Klasse, weil alle drei P_c R_t(P_c)ᵀ in V₀ liegen.

**Nachgerechnet** (`binaer_woerterbuch.py`): (W1)–(W3) an neun binären Verfahren: Hopcroft–Kerr für m = 5, 6, 7, 8, zwei Blöcke für m = 10 und 12, und die Verfahren der Länge 5m − 1 für m = 16, 17, 18.

## 2. Die Zählidentität und straffe Verfahren

**Hergeleitet. Satz 1.** Bei unabhängigen Produkten seien

- σ₁ = |Ω| − codim V₀ ≥ 0 (W3),
- σ₂ = Σ_c dim D_c − dim V₀ ≥ 0,
- σ₃ = Σ_c (dim V − dim D_c − |Y_c|) ≥ 0 (W2).

Dann gilt **r = 6m − |Ω| + (σ₁ + σ₂ + σ₃)/2**.

Beweis: Einsetzen von dim V = r − 3m und |Y| = r − |Ω| und Aufsummieren. ∎

Folgerung: |Ω| ≥ 6m − r. Bei r = 5m − 1 ist |Ω| ≥ m + 1, bei r = 5m ist |Ω| ≥ m.

**Definition.** Ein Verfahren mit unabhängigen Produkten heißt **straff**, wenn |Ω| = 6m − r ist, also σ₁ = σ₂ = σ₃ = 0.

**Satz 1′ (Gestalt straffer Verfahren, r = 5m − 1).** Dann gilt:

- (T1) V₀ = D₁ ⊕ D₂ ⊕ D₃ hat Dimension 2m − 1, und V = D₁ × D₂ × D₃.
- (T2) Die m + 1 Klassen [t] der Ω-Stellen bilden eine Basis von E/V₀.
- (T3) Jede Ω-Stelle hat auch rechts Rang zwei: R_t ist injektiv.
- (T4) Die Pfadvektoren von Y_c bilden eine Basis von D_{c′} × D_{c″}.

Beweis: (T1), (T2), (T4) sind die Gleichheitsfälle; V = ∏ D_c folgt aus der Dimension. (T3): ν ist bijektiv auf F₂^Ω und verschwindet auf Stellen mit rechtem Rang eins. ∎

**Hergeleitet.** (T1)–(T3) sind genau Astras Datensatz (`codex-astra-a11-a12-f2.md` §3) mit k = m + 1: Kodimension m + 1, Endpunkttensoren in V₀, Klassen als Basis, Farbspanne direkt mit Dimensionssumme 2m − 1. Umgekehrt gehört zu jedem solchen Datensatz ein Verfahren: Ergänzt man Y-Stellen nach (T4), so sind die Produkte unabhängig und haben 3m Verfahrensrelationen (diese Richtung braucht die Kette nicht; ich habe sie nur skizziert). Astras Ausschluss sagt also: **Es gibt kein binäres Verfahren der Länge 5m − 1 mit genau m + 1 linken Rang-zwei-Faktoren.**

**Nachgerechnet** (`binaer_woerterbuch.py`):

| Verfahren | m | r | \|Ω\| | dim D_c | σ₁, σ₂, σ₃ |
|---|---:|---:|---:|---|---|
| Hopcroft–Kerr | 5–8 | 5m | m | z. B. (3,3,4) bei m = 5 | 0, 0, 0 |
| zwei Blöcke | 10, 12 | 5m | m | (6,6,8), (8,8,8) | 0, 0, 0 |
| `binaryTerms16` | 16 | 79 | 17 | (11,11,9) | 0, 0, 0 |
| `terms17` | 17 | 84 | 18 | (12,11,10) | 0, 0, 0 |
| `binaryTerms18` | 18 | 89 | 19 | (13,11,11) | 0, 0, 0 |

Alle bekannten binären Verfahren im Bestand sind straff. Die drei letzten sind echte straffe Verfahren der Länge 5m − 1. Das ist die Positivkontrolle für alles Folgende. Ein Beweis, der straffe Verfahren für alle m ausschlösse, wäre falsch.

**Einordnung in die Profile (übernommen, `codex-astra-a11-a12-f2.md` §2, erster Absatz; `chatgpt-restprofile-9-11.md` §0 (1), (3)).** Im bewegten Rahmen folgt aus g = d = 0: F^Ω ⊆ C, K′ ∩ F^Ω = 0, dim Z = m + 1 und C = K′ ⊕ Z, also |Ω| = m + 1. Der Schluss benutzt e nicht. **Jedes Profil mit g = d = 0 ist also straff**: A₁₀, A₁₁, A₁₂, D₁₁ und B₁₂. Umgekehrt haben die drei Katalogverfahren n = dim H₀ = 5 (nachgerechnet, `struktur.py`), also e = 2: Straff heißt nicht Profil A.

## 3. Einsetzen

**Hergeleitet. Lemma S.** Es sei U′ ⊆ X ein Teilraum der Dimension j. Dann gilt

  dim (V ∩ (F₂³ ⊗ U′)³) ≤ r − 3j − R_{F₂}(⟨3,2,m − j⟩).

Beweis: Schränke B auf die Matrizen ein, deren Zeilen in U′^⊥ liegen. Das ist ⟨3,2,m − j⟩. Die eingeschränkten Produkte sind die Bilder der A_t ⊗ B_t modulo U′. Der Kern dieser Projektion auf dem Produktspann R enthält die 3j Elemente τ_N mit N ∈ F₂³ ⊗ U′, und sein Bild unter Π ist V ∩ (F₂³ ⊗ U′)³. Der Bildspann hat also Dimension r − 3j − dim(V ∩ (F₂³ ⊗ U′)³). Aus ihm lässt sich ein Verfahren dieser Länge auswählen. ∎

**Folgerung S1.** Ist r = 5m − 1 und R_{F₂}(⟨3,2,k⟩) ≥ 5k für alle k < m, so gilt im straffen Fall für jedes U′ ≠ 0:

  Σ_c dim (D_c ∩ (F₂³ ⊗ U′)) ≤ 2j − 1.

Für k = 1, 2 ist der Rang 6 und 11 (übernommen, README-Tabelle), für 3 ≤ k ≤ 8 ist er 5k (übernommen; in Lean für 6, 7, 8, siehe README), für k = 9 liefert ihn das A₉-Paket (übernommen). Für m = 11 und 12 kommt der Wert für k = 10 und 11 aus dem jeweils vorigen Schritt. Der Beweis läuft also als Induktion über m.

**Folgerung S2 (j = 1).** Zu jedem u ≠ 0 gibt es höchstens ein Paar (P, c) mit P uᵀ ∈ D_c.

**Hergeleitet und nachgerechnet.** Dasselbe Argument mit Zeilen statt Spalten gibt dim(V ∩ (P ⊗ X)³) ≤ r − m − ⌈7m/2⌉ für einen Punkt und ≤ r − 4m für eine Gerade. Diese beiden Schranken braucht der Beweis nicht. `struktur.py` prüft alle drei an Hopcroft–Kerr; die Geradenschranke ist dort scharf (z. B. 10 ≤ 10 bei m = 10), ebenso an den drei Katalogverfahren (15 ≤ 15, 16 ≤ 16, 17 ≤ 17). Außerdem prüft `struktur.py` die Dimensionsformel aus dem Beweis von Lemma S als Gleichung, an je 40 zufälligen Teilräumen U′ in sieben Verfahren: Der Rang der Produkte modulo U′ ist r − 3j − dim(V ∩ (F₂³ ⊗ U′)³).

## 4. Punktdirektheit

Für eine Farbe c und einen Punkt P sei **G_{P,c}** der Spann der rechten Werte R_t(P) der Ω-Stellen mit P_{t,c} = P (Astras D_{Pc}). Es sei r_c = dim Σ_P P ⊗ G_{P,c}, w_c = dim Σ_P G_{P,c}, e_c = Σ_P dim G_{P,c} − r_c.

**Hergeleitet. Lemma H (Hamming).** Sind w_P ∈ X für die sieben Punkte mit Σ_P P w_Pᵀ = 0, so ist w_P = x(P) + x₀ mit einer linearen Abbildung x: F₂³ → X und x₀ ∈ X.

Beweis: Für jedes Funktional g auf X hat die Menge {P : g(w_P) = 1} Summe null. Die Punktmengen mit Summe null sind genau die 16 Nullstellenmengen affiner Funktionen (nachgerechnet, `struktur.py` Teil C). Die affine Funktion hängt linear von g ab. ∎

**Lemma P.** Im straffen Fall mit S2 gilt: Ist e_c ≥ 1, so ist r_c − w_c ≥ 2.

Beweis: Eine Relation Σ_P P w_Pᵀ = 0 mit w_P ∈ G_{P,c} ist nach Lemma H affin. Nach S2 sind verschiedene w_P ≠ 0 an verschiedenen Punkten verschieden. Daraus folgt: x ist injektiv, und höchstens ein w_P verschwindet. (Wäre x(P₀) = 0 für ein P₀ ≠ 0, so wäre w_P = w_{P+P₀} für drei Punktepaare; diese sechs Werte müssten verschwinden, und dann wäre die Relation null.) Die sechs oder sieben Tensoren P w_Pᵀ ≠ 0 haben genau eine Relation, ihre rechten Faktoren spannen nur drei bzw. vier Dimensionen. In einer Tensorbasis aus Endpunkten haben die rechten Faktoren also mindestens zwei Relationen. ∎

**Übernommen und nachvollzogen (`codex-astra-a11-a12-f2.md` §3).** Jede Klasse hat einen Vertreter mit rechtem Faktor in Σ_P G_{P,c}. Also m + 1 ≤ 3w_c − r_c, dazu w_c ≤ r_c und Σ r_c ≤ 2m − 1. Daraus r_c ≥ ⌈(m+1)/2⌉ und r_c − w_c ≤ ⌊(2r_c − m − 1)/3⌋. Das Maximum dieser Zahl ist 1 bei m = 10, 2 bei m = 11 (nur r = (9,6,6)) und 1 bei m = 12 (auch in Astras `run.log`, Zeile „max defect“).

**Folgerung P1.** Für m = 10 und m = 12 ist e_c = 0 für alle Farben: Die Summe Σ_{P,c} P ⊗ G_{P,c} ist direkt. Für m = 11 gilt das außer im Ausnahmefall r = (9,6,6) mit e_c ≥ 1 in der Neunerfarbe.

**Ausnahmefall m = 11 (übernommen, ebenda §3 letzter Absatz und §4 letzter Absatz; den Schluss habe ich nachvollzogen).** Astra zeigt dort e_c ≤ 1. Dann hat die Abbildung der zwölf Ω-Stellen in ⊕_P G_{P,c} Rang zehn und einen Kern der Dimension zwei. Es gibt eine Relation T ≠ 0 im Sinn von §5 (dort b ≥ 1). Sie trifft mindestens sechs Geraden (L), in der Farbe c also mindestens drei Punkte, denn zwei Punkte liegen auf höchstens fünf Geraden. An jedem dieser Punkte liefert sie ein eigenes Kernelement mit disjunktem Träger. Das sind drei unabhängige in einem Kern der Dimension zwei. Die Schranke e_c ≤ 1 selbst habe ich nicht neu hergeleitet.

## 5. Relationen unter den Ω-Stellen

**Hergeleitet.** Es sei φ: F₂^Ω → ⊕_{P,c} G_{P,c} (äußere direkte Summe) die Abbildung, die jeder Ω-Stelle ihre drei rechten Werte zuordnet, und **Λ = ker φ**, b = dim Λ. Ein T ∈ Λ ist eine Menge von Ω-Stellen, bei der an jedem Punkt und in jeder Farbe die rechten Werte zu null summieren. Die Stellen von T mit demselben Punkt in derselben Farbe heißen eine **Gruppe**.

**Lemma R1 (b ≥ 2).** Im straffen Fall mit e_c = 0 für alle c ist b ≥ 2.

Beweis: Es sei X′ = Σ G_{P,c} und l = m − dim X′. Alle Klassen haben Vertreter in F₂³ ⊗ X′, also V₀ + F₂³ ⊗ X′ = E und dim(V₀ ∩ F₂³ ⊗ X′) = 2m − 1 − 3l. Darin liegt die direkte Summe der P ⊗ G_{P,c}, also g := Σ dim G_{P,c} ≤ 2m − 1 − 3l. Das Bild von φ liegt im Kern der Summation ⊕ G_{P,c} → X′, denn die drei Werte einer Stelle summieren zu null. Dieser Kern hat Dimension g − (m − l). Also b ≥ (m + 1) − g + (m − l) ≥ 2 + 2l. ∎

Mit e_c = 1 in einer Farbe bleibt b ≥ 1 (für den Ausnahmefall in §4).

**Lemma R2.** Für T ∈ Λ, T ≠ 0, im straffen Fall:

- **(G)** Keine Gruppe hat genau eine Stelle. Denn R_t ist injektiv (T3), ein einzelner Wert ist also nicht null.
- **(L)** T trifft mindestens sechs der sieben Geraden. (Übernommen, Astra §4 „Jede Nichtnullrelation lässt höchstens eine Gerade aus“; nachvollzogen.) Skizze: Die Geradensummen R_N der Stellen von T auf N erfüllen Σ_{N∋P} R_N(P) = 0 an jedem Punkt. Auf einer getroffenen Geraden verschwindet R_N an keinem Punkt, sonst wäre eine Summe von Klassen null. Fehlen zwei Geraden, so fehlen alle drei durch ihren Schnittpunkt, und die vier übrigen verkleben zu einem linearen R auf F₂³ mit P R(P)ᵀ ∈ V₀ an sechs Punkten. Eine Quadrik, die an sechs Punkten verschwindet, verschwindet am siebten. Also ist (P, Q) ↦ [Q R(P)ᵀ] alternierend, und die vier Klassen summieren zu null. Widerspruch zu (T2).

**Lemma R3 (S).** Es gelte S1 und e_c = 0. Es sei T ∈ Λ inklusionsminimal und ∅ ≠ T′ ⊆ T. Es sei ρ(T′) der formale Rang der Gruppenrelationen von T, deren Gruppe ganz in T′ liegt (Unbekannte: zwei rechte Werte je Stelle, der dritte ist ihre Summe). Dann gilt

  **ρ(T′) ≤ |T′| − 1 für T′ ≠ T, und ρ(T) ≤ |T|.**

Beweis: Es sei U′ = Σ_{t∈T′} im R_t, j′ = dim U′ ≥ 1, und G′_{P,c} ⊆ G_{P,c} ∩ U′ der Spann der Werte der Stellen von T′.

- Untere Schranke: Die Elemente φ(t), t ∈ T′, liegen im Kern der Summation ⊕ G′_{P,c} → U′. Sie haben Rang |T′| − λ mit λ = dim(Λ ∩ F₂^{T′}), also λ = 0 für T′ ≠ T und λ = 1 für T′ = T. Somit Σ dim G′_{P,c} − j′ ≥ |T′| − λ.
- S1 mit Punktdirektheit: Σ dim G′_{P,c} ≤ Σ_c dim(D_c ∩ F₂³ ⊗ U′) ≤ 2j′ − 1. Zusammen j′ ≥ |T′| − λ + 1.
- Obere Schranke: U′ wird von 2|T′| Werten erzeugt, die ρ(T′) unabhängige Relationen erfüllen. Also j′ ≤ 2|T′| − ρ(T′). ∎

Zwei Sonderfälle zeigen, was (S) sagt. Für T′ = T zusammenhängend mit γ Gruppen ist ρ(T) = γ − 1, also **γ ≤ |T| + 1**. Drei Stellen, die paarweise eine Zweiergruppe bilden, haben ρ = 3 > 2: Ein solches **Dreieck** ist verboten. (Die drei Bilder spannten nur drei Dimensionen, enthielten aber sechs unabhängige Endpunkttensoren.)

**Satz 2.** Unter den Voraussetzungen von Lemma R3 hat jede Relation T ≠ 0 mindestens neun Stellen.

Beweis: Eine Relation kleinster Mächtigkeit ist inklusionsminimal. Sie erfüllt (L), (G) und (S). Die Aufzählung zeigt, dass keine Multimenge von höchstens acht Rahmen das tut.

**Nachgerechnet** (`relationen.py`, Teil 1; 12 s). Die Geradenmuster sind bis auf Kollineationen vollständig: Die Gruppe wirkt transitiv auf Geraden, auf geordneten Paaren und auf den beiden Arten von Tripeln (durch einen Punkt, Dreieck).

| Stellen | Geradenmuster | Multimengen | bestehen (G) | bestehen (G) und (S) |
|---:|---|---:|---:|---:|
| 6 | sechs einfache | 46 656 | 0 | 0 |
| 7 | sieben einfache | 279 936 | 0 | 0 |
| 7 | sechs Geraden, eine doppelt | 163 296 | 6 | 0 |
| 8 | sieben Geraden, eine doppelt | 979 776 | 0 | 0 |
| 8 | sechs Geraden, eine dreifach | 435 456 | 12 | 0 |
| 8 | sechs Geraden, zwei doppelt, kopunktal mit der ausgelassenen | 571 536 | 474 | 0 |
| 8 | sechs Geraden, zwei doppelt, Dreieck mit der ausgelassenen | 571 536 | 12 | 0 |

Von Hand sieht man die ersten drei Zeilen so (hergeleitet): Bei je einer Stelle auf jeder getroffenen Geraden erzwingt (G) an jedem Punkt eine einzige Farbe. Das wäre eine Färbung der Fano-Ebene mit sechs oder sieben bunten Geraden; es gibt höchstens vier (nachgerechnet, `struktur.py` Teil C; von Hand: höchstens a·b bunte Geraden bei Klassengrößen a ≤ b ≤ c). Bei sieben Stellen auf sechs Geraden bleibt ein einziger Typ mit neun Gruppen, und 9 > 7 + 1 verletzt (S). Bei acht Stellen haben 438 der 498 Fälle mindestens zehn Gruppen; die übrigen 60 haben neun Gruppen und ein Dreieck (nachgerechnet, zweite Ausgabezeile je Muster).

**Nachgerechnet, Positivkontrolle** (`relationen.py`, Teil 2): In den drei Katalogverfahren ist dim Λ = 2, die Relationen haben die Größen (9, 9, 16), (9, 9, 18) und (9, 10, 19). Jede minimale Relation erfüllt (L), (G), (S); die Neuner haben zehn Gruppen, also γ = |T| + 1 mit Gleichheit. `struktur.py` zeigt dort außerdem: Die Räume G_{P,c} schneiden sich paarweise trivial, die Summe ist punktdirekt, und für jede Relation ist Σ dim(G_{P,c} ∩ U_T) = 2 dim U_T − 1 (S1 mit Gleichheit).

## 6. Der Schluss für straffe Verfahren

**Hergeleitet. Satz 3.** Es sei 10 ≤ m ≤ 12 und R_{F₂}(⟨3,2,k⟩) ≥ 5k für alle k < m. Dann gibt es kein straffes binäres Verfahren der Länge 5m − 1 für ⟨3,2,m⟩. (Für m = 11 bedingt auf die übernommene Schranke e_c ≤ 1 im Ausnahmefall.)

Beweis: Nach §4 ist e_c = 0, oder es liegt der Ausnahmefall vor, der dort fällt. Nach R1 gibt es zwei unabhängige Relationen T₁, T₂. Jede Stelle von T₁ ∪ T₂ liegt in genau zwei der drei Relationen T₁, T₂, T₁ + T₂. Nach Satz 2 ist also 2|T₁ ∪ T₂| ≥ 27, somit m + 1 = |Ω| ≥ 14. ∎

**Reichweite.** Der Schluss gibt m ≥ 13. Bei m = 13 lässt er |Ω| = 14 mit Relationsgrößen (9, 9, 10) zu. Ob dort ein straffes binäres Verfahren existiert, sagt er nicht. Bei m = 16 existiert eines.

**Was der Weg nicht mehr braucht** (gegenüber `codex-astra-a11-a12-f2.md`): die Rückführung auf binäre Argumente im Rahmen, die Aussage „V ist über F₂ definiert“, die Farbzerlegung über B ⊕ b₀B = F^Y (§2 dort); die abstrakte Induktion über m und k mit den Hilfsfällen k > m + 1 (§3); die Zählung b ≤ 2 (§4); die Summe S, die 42 Rahmen und N ≥ S − 3 (§5); den Maskentest (§6). **Was er neu braucht:** den Rang von ⟨3,2,k⟩ für k < m als Voraussetzung, also die Reihenfolge 9 → 10 → 11 → 12, und ein Einschränkungslemma für den Tensorrang.

## 7. Was der bewegte Rahmen noch liefern muss

**Übernommen (`opus-binaerer-schritt-m10-12.md` §1–§3).** Über F₂ ist s = 0 (Lemma F), also n = 3 + g + d + e und h* = m − 8 − 2g − 3d − 3e ≥ 0. Die Liste:

| m | (g, d, e) | Profil | fällt durch |
|---:|---|---|---|
| 10 | (0,0,0) | A₁₀ | Satz 3 (straff) |
| 10 | (1,0,0) | C₁₀ | 3n = 12 > m (übernommen, `chatgpt-restprofile-9-11.md` §2) |
| 11 | (0,0,0), (0,0,1) | A₁₁, D₁₁ | Satz 3 (straff) |
| 11 | (1,0,0) | F₁₁ | 3n = 12 > m (übernommen) |
| 11 | (0,1,0) | E₁₁ | §8 und die übernommene Kette |
| 12 | (0,0,0), (0,0,1) | A₁₂, B₁₂ | Satz 3 (straff), sobald R_{F₂}(⟨3,2,11⟩) = 55 steht |
| 12 | (1,0,0) | (4,1,0,0,2,4,0) | Büschelfilter oder 24 > 22 (übernommen, Opus §3.2) |
| 12 | (2,0,0) | (5,2,0,0,0,5,0) | 3n = 15 > m (übernommen) |
| 12 | (0,1,0) | C₁₂ | offen |

**Hergeleitet.** Aus dem Rahmen braucht der Weg für die A-Profile nur noch drei Dinge: s = 0, die Profilliste aus DIM1/DIM2, und „g = d = 0 ⇒ |Ω| = m + 1“. Dabei ist Ω im Rahmen dieselbe Menge wie im binären Verfahren, weil Basiswechsel und Skalierung den Rang des linken Faktors nicht ändern. D₁₁ und B₁₂ fallen mit. B₁₂ braucht den Diagonalschritt (L = 24 > 23) nicht mehr.

**Hergeleitet (Nebenergebnis, nicht in der Kette).** Im straffen Fall ist H die Menge der Y: X → F³ mit Y(ρ_c(t)) ∈ ⟨ℓ_c(t)⟩ für alle t, c, und sie ist über F₂ definiert. Die Ω-Stellen tragen Skalare y_t ∈ H₀*. Spannen die Vektoren N_t ⊗ y_t (N_t die Normale von L_t) ganz F₂³ ⊗ H₀* auf, so folgt in drei Zeilen k_H = 3n und L = 6n: Ein Funktional auf den symmetrischen Tensoren, das alle P Pᵀ ⊗ η tötet, hat an jeder Ω-Stelle verschwindende Polarform, ist also diagonal, und Diagonales ist über F₂ linear. Mit L = 18 ≤ 2m − 1 fiele so A₉. Dass die N_t ⊗ y_t alles aufspannen, sollte aus s = 0 und der Injektivität von ν folgen; das habe ich nicht ausgeschrieben. `struktur.py` bestätigt den Rang 3n = 15 sowie n = 5, k_H = 15, L = 30 an den drei Katalogverfahren.

## 8. E₁₁ und C₁₂

**Hergeleitet. Lemma D (Frobenius-Dreh).** Im bewegten Rahmen eines binären Verfahrens seien a^{bin}_k = λ^{bin}_k/λ₀ die linken Spalten in der ursprünglichen binären Außenbasis (Linearkombinationen von a₀, a₁, a₂). Für eine lineare H-Relation Σ_k a^{bin}_k h_k = 0 mit h_k ∈ H setze

  U₀(h) = Σ_k (a^{bin}_k)² h_k.

Dann gilt: U₀(h) ∈ S, U₀(h) verschwindet auf Y, und h ↦ U₀(h) ist injektiv. Also

  **u = dim(S ∩ F^Ω) ≥ dim K₁(H) = 3n − k_H.**

Beweis: (a^{bin}_k)² h_k = a^{bin}_k · (a^{bin}_k h_k) liegt in P₁ · J = S. An einer Y-Stelle ist a^{bin} = c_t P mit binärem P, also Σ_k c_t² P_k² h_k = c_t · Σ_k a^{bin}_k h_k = 0. Injektiv ist die Abbildung nach Lemma F: Σ_k (λ^{bin}_k)² g_k = 0 mit g_k ∈ J erzwingt g = 0 (`opus-binaerer-schritt-m10-12.md` §1.1, dort mit a₀ = 1; der Beweis braucht nur eine Außenbasis). ∎

**Folgen für E₁₁ (hergeleitet aus übernommenen Eingängen).** Hier ist 3n = 12.

- k_H = 11 erzwingt u ≥ 1. Der Fall u = 0 fällt ohne den Momenttest über 651 Flachs (`codex-astra-e11-c12-f2.md` §6, dritter und vierter Absatz).
- k_H = 10 erzwingt u = 2 (mit u ≤ 2 aus Astra §2, übernommen) und U = U₀(K₁(H)) ⊆ HP₂. Astra gewinnt U ⊆ HP₂ dort aus der Gleichheit im Kubikbudget.
- Dots Erzeuger R(X^{[2]}) von U (`chatgpt-e11-f2-letzter-datensatz.md` §2) ist U₀ der einen Relation. Lemma D liefert ihn, bevor R auf Normalform gebracht ist.
- Den Trägertest über 1834 Flachs braucht Dots Schluss ohnehin nicht (übernommen, ebenda §1).

Es bleiben für E₁₁ die Paare (k_H, u) = (10, 2), (11, 2), (11, 1). Die ersten beiden schließt Astra aus (§§3–5 dort), das dritte Dot.

**Kein kürzerer Gesamtweg.** Ich habe drei Wege versucht, E₁₁ auf die Maschine aus §§2–6 zurückzuführen. Alle scheitern an derselben Stelle: Bei E₁₁ sind Fehler erzwungen, also ist V₀ echt größer als der generische Zeilenraum, und codim V₀ ≤ 11 < m + 1. Einzelheiten in `versuche/V-BA-beweisarchitektur.md`.

**Hergeleitet (Beobachtung, nicht weiterverfolgt).** Für n = 4 und h* = 0 ist T = a × H³, also ist der generische Zeilenraum genau das Urbild der symmetrischen Tensoren unter 1 ⊗ Ŷ, mit Ŷ: X → F³ ⊗ H*. Bei k_H = m ist Ŷ injektiv (E₁₁) oder bijektiv (C₁₂ mit (12, 23)). Dann ist jeder generische rechte Wert ein reiner Tensor ℓ_z ⊗ η_z, und das Verfahren ist eines für vier Kopien von ⟨3,2,3⟩ mit „symmetrischen“ Stellen, bei E₁₁ eingeschränkt auf die Hyperebene R^⊥. Das wäre ein gemeinsames Modell für beide n = 4-Profile. H ist dort aber nicht über F₂ definiert, und ich habe daraus keinen Ausschluss gewonnen.

**C₁₂.** Kein neues Ergebnis. Lemma D gibt u ≥ 12 − k_H, bei k_H = 11 also u ≥ 1. Für (11, 20) steht das schon in Astras Tabelle, für (11, 21) hat Dot u = 0 ausgeschlossen (übernommen, `begleitchat-lesenotiz.md`, vierzehnter Nachtrag).

## 9. Die vorgeschlagene Kette

Zeilen und Sitzungen sind Schätzungen (hergeleitet) nach Opus' Maßstab von 500–900 Zeilen je Sitzung. „Lean“ heißt: nach `opus-schaetzung-m9-11.md` §1.2 auf `main` vorhanden (übernommen).

### 9.1 Gemeinsamer Teil und m = 10

| Nr. | Lemma | Aussage | Beweis | Eingänge | Zeilen | Sitzungen | Herkunft |
|---|---|---|---|---|---|---|---|
| K0 | Bestand | R ≥ 5m − 1; DIM1/DIM2; R(⟨3,2,k⟩) = 5k für 3 ≤ k ≤ 9 | – | Lean; k = 9 aus dem A₉-Paket | 0 | 0 | übernommen |
| K1 | Lemma F | s = 0 über F₂ | Opus §1 | Brent, Frobenius | 350–800 | 1–1½ | übernommen |
| K2 | C₁₀ | d = 0 ⇒ 3n ≤ m | Restprofile §2 | K₁(H) = 0 | 100–250 | ¼–½ | übernommen |
| K3 | Rahmenbrücke | g = d = 0 ⇒ \|Ω\| = m + 1 | Astra §2, erster Absatz | `qOm_le`, dim ker(πb₀\|K′) = g + d | 300–600 | ½–1 | übernommen |
| K4 | Wörterbuch | (W0)–(W3), Satz 1, Satz 1′ | §§1–2 | nur Brent | 500–900 | 1–1½ | hergeleitet, nachgerechnet |
| K5 | Lemma S | Einsetzen, S1, S2 | §3 | K0, Einschränkung des Tensorrangs | 300–600 | ½–1 | hergeleitet, nachgerechnet |
| K6 | Punktdirektheit | Lemma H, Lemma P, P1; Ausnahme m = 11 | §4 | K4, K5; Astra §3–4 für die Ausnahme | 300–600 | ½–1 | hergeleitet; Ausnahme übernommen |
| K7 | Relationen | R1 (b ≥ 2), (G), (L), (S) | §5 | K4–K6; (L) nach Astra §4 | 500–900 | 1–1½ | hergeleitet; (L) übernommen |
| K8 | Endliche Aussage | keine Relation mit ≤ 8 Stellen | §5, Tabelle | Fano-Ebene | 300–900 | ½–1½ | nachgerechnet |
| K9 | Schluss | \|Ω\| ≥ 14, Satz 3 | §6 | K6–K8 | 50–100 | – | hergeleitet |
| K10 | Hülle | Profilliste, Obergrenze 50, Endsatz | wie Opus 2.0, ohne Binarität im Rahmen | K0–K3, K9 | 300–700 | ½–1 | übernommen |
| | **Summe m = 10** | | | | **etwa 3 000–6 350** | **etwa 6–11** | |

Zu K8: Für Lean bieten sich zwei Wege an. Entweder die Handklassifikation: Färbungsschranke (3⁷ Färbungen, mit `decide` klein), dann γ ≤ |T| + 1 und das Dreiecksverbot für die 60 Grenzfälle. Oder eine geschachtelte Aufzählung mit Abbruch über (G) je Punkt. Die rohe Aufzählung über drei Millionen Multimengen ist für `decide +kernel` zu groß.

### 9.2 m = 11

| Nr. | Lemma | Aussage | Eingänge | Sitzungen | Herkunft |
|---|---|---|---|---|---|
| K11 | A₁₁, D₁₁ | Satz 3 bei m = 11 | K4–K9 parametrisch in m; R_{F₂}(⟨3,2,10⟩) = 50; Ausnahme aus K6 | 0 | hergeleitet |
| K12 | F₁₁ | 3n ≤ m | K2 | 0 | übernommen |
| K13 | E-Rahmen | wie Opus E0 | Lean-Vorrat | 1–2 | übernommen |
| K14 | Lemma D | u ≥ 12 − k_H | K1 | ¼ | hergeleitet |
| K15 | Kubikbudget | Astra §2 | – | 1–2 | übernommen |
| K16 | k_H = 10 fällt | Astra §3 | K14 liefert U ⊆ HP₂ | 1–2 | übernommen |
| K17 | u = 2 fällt | Astra §§4–5 | Binarität im Rahmen, Farbzerlegung auf Y | 3–5 | übernommen |
| K18 | erste Fehler | Astra §6, erste zwei Absätze | – | ½ | übernommen |
| K19 | letzter Datensatz | Dot §§2–5 | K13, K18 | 1½–3 | übernommen |
| | **Summe E₁₁** | | | **etwa 8–15** | |

K17 enthält jetzt die Binarität im Rahmen und die Farbzerlegung auf Y (zusammen etwa 1–1½ Sitzungen). In Opus' Rechnung teilte E₁₁ sie mit der A-Kette. Im neuen Weg braucht die A-Kette sie nicht mehr, E₁₁ muss sie selbst tragen.

### 9.3 m = 12 (Ausblick)

A₁₂ und B₁₂: Satz 3, keine Mehrkosten, sobald m = 11 steht. (4,1,0,0,2,4,0): Büschelfilter oder Diagonalschritt wie bisher. C₁₂: offen.

## 10. Vergleich mit Opus' Kostentafel

**Übernommen** (`erkundung/lean-machbarkeit/opus-schaetzung-m9-11.md` §1.3, §2.2, §3) und **hergeleitet** (rechte Spalte).

| Baustein bei Opus | Sitzungen bei Opus | neuer Weg | Sitzungen neu |
|---|---|---|---|
| H Hülle mit Binarität im Rahmen | 1–2 | K10, ohne Binarität im Rahmen | ½–1 |
| F Lemma F | 1–1½ | K1 | 1–1½ |
| C C₁₀ | ¼–½ | K2 | ¼–½ |
| R A-Rahmen, leicht | 1–1½ | K3, nur \|Ω\| = m + 1 | ½–1 |
| A2 Abstieg §2 (V über F₂, Farben) | 1½–3 | K4 (Wörterbuch, Zählidentität) | 1–1½ |
| A3 Abstieg §3 (Induktion, Hilfsfälle) | 2–4 | K5 und K6 | 1–2 |
| A4 Abstieg §4 (b, Auslassung, b ≤ 2) | 1–2 | K7 | 1–1½ |
| A5 Abstieg §5 (42 Rahmen, N ≥ S − 3) | ½–1 | entfällt | 0 |
| A6 Endlicher Test | ½–1 | K8 | ½–1½ |
| **m = 10 zusammen** | **9–17** | | **6–11** |
| A₁₁ | ½–1 | K11 | 0 |
| E₁₁ (wenn die A-Kette steht) | 7–14 | K13–K19 | 8–15 |
| A₁₂, B₁₂ (aus §4 dort) | 1–2 | Satz 3 | 0 |

| Bündel | Opus | neuer Weg |
|---|---|---|
| (b) A₉ + m = 10 | etwa 14–25 | etwa 11–19 |
| (c) A₉ + m = 10 + m = 11 | etwa 23–42, Mitte um 30 | etwa 20–36, Mitte um 28 |

Die Ablaufkosten (4–6 für A₉, 1–2 je weitere Aussage, ½ für Profilliste und Obergrenze bei m = 11) habe ich von Opus übernommen.

**Einordnung (hergeleitet).**
- Bei m = 10 spart der neue Weg etwa ein Drittel. Wichtiger ist das Risiko: Ab K4 ist alles lineare Algebra über `ZMod 2` an einem gewöhnlichen `BilinearAlgorithm`. Die einzige Brücke zum Rahmen ist die Zahl |Ω|.
- Bei m = 11 bleibt E₁₁ der bestimmende Posten. Der neue Weg verbilligt ihn nicht. Er verschiebt sogar etwa eine Sitzung dorthin.
- A₉ wird zur logischen Voraussetzung von m = 10 (über Lemma S). Als eigene Einreichung vorab bleibt es möglich. Aus dem Bündel herauslösen lässt sich m = 10 dann aber nicht mehr.
- Wer E₁₁ verbilligen will, muss Astras §§4–5 (u = 2) ersetzen. Dafür habe ich keinen Ansatz, der trägt.

## 11. Neu und übernommen

| Aussage | Belegart |
|---|---|
| (W0)–(W3), Satz 1, Satz 1′, Gleichwertigkeit mit Astras Datensatz | hergeleitet; an neun Verfahren nachgerechnet |
| Die Katalogverfahren für m = 16, 17, 18 sind straff, n = 5 | nachgerechnet |
| Lemma S, S1, S2, Punkt- und Geradenschranke | hergeleitet; an acht Verfahren nachgerechnet |
| Lemma H, Lemma P, P1 | hergeleitet; die 16 Nullsummenmengen nachgerechnet |
| m + 1 ≤ 3w_c − r_c und die Zahlen 1, 2, 1 | übernommen (Astra §3), nachvollzogen |
| Ausnahme m = 11: e_c ≤ 1 | übernommen (Astra §3), nicht neu hergeleitet |
| Ausnahme m = 11: Widerspruch aus e_c = 1 | übernommen (Astra §4), nachvollzogen |
| R1 (b ≥ 2), (G), R3 (S), Satz 2, Satz 3 | hergeleitet; Aufzählung und Positivkontrolle nachgerechnet |
| (L) höchstens eine ausgelassene Gerade | übernommen (Astra §4), nachvollzogen |
| g = d = 0 ⇒ \|Ω\| = m + 1 | übernommen (Astra §2; Restprofile §0) |
| s = 0, Profilliste, C₁₀-Argument, (4,1,0,0,2,4,0) | übernommen (Opus; Restprofile; Defektreduktion) |
| R(⟨3,2,k⟩) = 5k für k ≤ 9, 6 und 11 für k = 1, 2 | übernommen (README; A₉-Paket) |
| Lemma D, u ≥ 3n − k_H | hergeleitet; Lemma F übernommen |
| E₁₁ im Übrigen, C₁₂ | übernommen (Astra, Dot) |
| H als Abbildungen Y, k_H = 3n und L = 6n im straffen Fall | hergeleitet; an drei Verfahren nachgerechnet |
| Lean-Größen und Sitzungen | hergeleitet (Schätzung); Opus' Zahlen übernommen |

## 12. Prüfstellen und Grenzen

**Hergeleitet.** Für eine Gegenlesung sind dies die tragenden Stellen:

1. **Lemma S.** Die Einschränkung auf Zeilen in U′^⊥ ist wirklich ⟨3,2,m − j⟩, und der Kern der Projektion auf dem Produktspann ist genau τ(F₂³ ⊗ U′) plus das Π-Urbild von V ∩ (F₂³ ⊗ U′)³.
2. **Lemma R3.** Der Rang der φ(t), t ∈ T′, ist |T′| − dim(Λ ∩ F₂^{T′}); die Gruppenrelationen sind als formale Relationen unabhängig gezählt; S1 wird auf die Spanne G′ ⊆ G angewandt und braucht Punktdirektheit.
3. **Die Aufzählung.** Vollständigkeit der sieben Geradenmuster bis auf Kollineationen; (G) und (S) sind wie in R2, R3 codiert. Die Positivkontrolle zeigt nur, dass der Test echte Relationen nicht verwirft.
4. **Die Brücke K3.** Sie ist übernommen. Sie ist die einzige Stelle, an der die A-Kette noch am bewegten Rahmen hängt.
5. **Die Ausnahme bei m = 11.** Die Schranke e_c ≤ 1 steht nur bei Astra.
6. **Die Induktion.** Satz 3 bei m = 11 braucht den ganzen Satz bei m = 10, bei m = 12 den ganzen Satz bei m = 11 samt E₁₁.

**Grenzen.** Kein Ergebnis zu C₁₂ und keines für Körper außer F₂. Lemma S benutzt binäre Einschränkungen und den Rang über F₂; über F₂(z) stünde die Rangvoraussetzung nicht zur Verfügung. Die Lean-Zahlen sind Schätzungen ohne Probe im Quelltext; ob ein Einschränkungslemma für `tensorRank` schon existiert, habe ich nur mit einer Textsuche nachgesehen (kein Treffer).

## 13. Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe (nachgerechnet).** `fable-beweisarchitektur/run.sh` ruft drei Programme auf und schreibt `lauf.txt`. Python 3, nur Standardbibliothek, zusammen etwa 12 s. Es werden nur Eingabefaktoren gelesen.

- `binaer_woerterbuch.py`: (W1)–(W3) und die Zählidentität (im Programm W4) an neun Verfahren.
- `struktur.py`: Einsetzschranken (Teil A), straffe Verfahren (Teil B), zwei Fano-Tatsachen (Teil C).
- `relationen.py`: die Aufzählung zu Satz 2 und die Positivkontrolle.
- `gf2.py`: Hilfsfunktionen.

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, die Liste und zwei Notizen in `versuche/` (`V-A11-A12-farbrang.md`, `V-E11-C12-pfadraeume.md`, dazu der Kopf von `V-C12-resttest-direkt.md`). Ganz: `begleitchat-lesenotiz.md`, `opus-binaerer-schritt-m10-12.md`, `codex-astra-a11-a12-f2.md` mit `test.py` und `run.log`, `codex-astra-e11-c12-f2.md`, `chatgpt-e11-f2-letzter-datensatz.md`, `erkundung/lean-machbarkeit/opus-schaetzung-m9-11.md`. In Teilen: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (§0–§2.1), `README.md` (Tabellen). Nicht gelesen: die Gegenlesungen, meine eigenen früheren Berichte, `chatgpt-e11-f2-fano-gram-filtern.md`, `chatgpt-c12-f2-e11-hebel.md`, `opus-c12-resttest.md` (nur über die Lesenotiz). `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md` und `versuche/`.

**Offenlegung.** Astras Bericht ist die Vorlage für §§4–6; ich habe seine Begriffe (Rahmen, Klassen, Λ, Auslassung) übernommen und seine Schlüsse dort ersetzt, wo es in §6 steht. Ob die übernommenen Eingänge tragen, habe ich nicht untersucht. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Rechenblöcke: jeder unter einer Minute.

**Gescheiterte Ansätze.** `versuche/V-BA-beweisarchitektur.md`.
