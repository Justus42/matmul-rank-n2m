Außerhalb der Stufen, ungeprüft, kein Status.

# Dritter Restangriff: Eigenwerttechnik, ⟨4,2,9⟩ bei q = 6 und ⟨4,2,8⟩ bei konstantem R

Auftrag: `erkundung/n2n/auftrag-opus-rest-4m-runde3.md`.

## 0. Ergebnis

**hergeleitet (relativ zu den Eingängen in §1.2).**

1. **Eigenwerttechnik (§2).** Antigravitys Ausschluss von (7,9,15,0,1) bei m = 8 in `antigravity-rest-4m-m8-konstant.md` §2 trägt nach meiner Nachrechnung. Zwei Stellen sind ungenau formuliert, die Lücken lassen sich aber schließen: der Faktor 2 in der polaren Identität und die Lage von D in H₀. Den Zählschritt 4 löse ich als allgemeines Lemma **WZ** heraus: Bei konstantem R ist dim ℒ höchstens die Summe der Wurzelfasern. Es gilt auch für die Hülle.

2. **A, (7,11,16,0,2) bei q = 6 (§3).** Ein Trägerschluss (**BT**) zeigt: Fall (ii) aus `opus-rest-4m-runde2.md` §4, also K_Π bewegt in Π, fällt ganz weg, sofern die K_Π für generische Π konstant sind. Ist K_Π selbst nicht konstant, so folgt X*⊗J₀ ⊆ R⁺. Die Hüllenfassung von PR erzwingt dann e ≥ 3. Das schließt γ = 0 (dort ist e ≤ 2) und γ = 1 mit dim S = 2 (dort ist e ≤ 1) aus. Es bleiben zwei Lagen:
   - **(a)** γ = 1, dim S = 1, X*⊗J₀ ⊆ R⁺, e ≥ 3;
   - **(b)** X*⊗K ⊆ R^c mit konstantem K ⊆ J₀, dim K = 2, beide γ.

   Ein Widerspruch in (b) gelingt nicht. Die Eigenwertzählung lässt sich nicht auf die Hülle übertragen; den Grund nennt §3.4.

3. **B, (7,10,16,0,1) bei m = 8 (§4).** Bleibt offen. WZ formt die Aufgabe in eine Zählung um: Die Fasern an den Wurzelpunkten müssen zusammen mindestens dim ℒ = 14 ergeben. Ohne vollen Block X*⊗β₀ fehlt die Endlichkeit der Ausnahmemenge.

Es folgt weder R(⟨4,2,9⟩) ≥ 57 noch R(⟨4,2,8⟩) ≥ 51.

## 1. Lesestand, Eingänge

### 1.1 Lesestand

**übernommen (Git).** Der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält, ist `a469aee31c59aa6345b40a2f6ba23059781b4d5e` (Merge #1326). Sein erster Elter `b0ffed2` enthält die Datei nicht. Angelegt wurde sie in `a7d49dd`. Der Arbeitszweig ist von diesem Commit abgezweigt.

### 1.2 Eingänge

**übernommen, nicht gegengelesen:**

- aus `opus-rest-4m-m9.md`:
  - die Restlage §5.5 für q = 6, insbesondere ρ⁺ ≥ 8 (über HH9 und KZ);
  - e ≤ 1 bei γ = 1, dim S = 2;
  - die Container-Schranke (CT);
- aus `opus-rest-4m-runde2.md`:
  - SJ (K_Π ⊆ J₀ für generische konstante Π, mit Π^⊥⊗K_Π ⊆ R_z);
  - Folgerung PR;
  - die Fallteilung (i)/(ii);
- aus `antigravity-rest-4m-m8-konstant.md`: nur das, was ich in §2 nachgerechnet habe, und das Modell aus §3.1 als Hinweis.

**übernommen (gegengelesene Grundlagen):**

- A9-2 §3.1: Im stabilen Zweig ist R_z = R^c + F r_*(z) mit einer Produktzeile r_* aus linearen Pencils. Daraus folgt e ≤ 2, denn r_* hat höchstens drei Koeffizienten in z.
- A8-2 §5.1: HROOT für die Hülle. Die g_t = C_t⊗B_t|_{ℒ⁺} spannen (ℒ⁺)* auf. Weiter gilt p_t⊗d_t ∈ R⁺ und g_t ≡ C_t⊗d_t mod R⁺.
- 4210 gesättigt: ROOT bei konstantem R.

Unter `versuche/` habe ich `V-R4M9-schlupf-eins-rho7.md`, `V-R4M-runde2-scheibe.md` und `V-R4M8-konstant-nr2.md` gelesen.

## 2. Prüfung der Eigenwerttechnik (Antigravity §2)

**Schritt 1, hergeleitet (nachgerechnet).** Es gilt dim R₀ = 7, t = 1 und G_Z = Z^⊥⊗β(Z). Der Symmetrieschluss auf X⊗Y_* ≅ X⊗X trägt auch in Charakteristik 2. Er ergibt β(Z) ∈ Y_*^⊥.

Die Inzidenz ist abgeschlossen. Die Faserdimensionsrechnung 4 ≤ d₀' + dim Gr(2, L(β)) schließt dim L(β) = 2 aus. Den Fall dim L(β) = 3 schließt die Rechnung 3 + 3 + 3 > 7 aus. Bei d₀' ≥ 2 gibt es drei unabhängige β_i im Bild, die Summe ist direkt. Ergebnis: X*⊗β₀ ⊆ R. **trägt.**

**Schritt 2, hergeleitet (nachgerechnet).** Es gilt p(v,Y) ∩ P₀ = p(v,H₀). Weiter sind die F_i : H₀/D → L₀ Isomorphismen, denn sie sind injektiv bei j = 0 und gehen von Dimension 6 nach 6. Der äußere Koszul-Anteil hat Rang 3, weil F₁(y₀), F₂(y₀), F₃(y₀) modulo L₀ unabhängig sind. Daraus folgt [A₂, A₃] = 0. **trägt.**

Ergänzung: D ⊆ H₀ gilt, weil d₀ = E_v d₀ ∈ Y_* ⊆ H₀. Antigravity benutzt das in Schritt 3, ohne es zu sagen.

**Schritt 3, hergeleitet (nachgerechnet, mit Anmerkungen).**

- Die obere Schranke dim p(Z_λ⊗H₀) ≤ 12 stimmt. Auf E_gen(λ) ist die Bildsumme der kommutierenden nilpotenten Teile echt kleiner als E_gen(λ).
- Bei der unteren Schranke ist y_w im Dreierscheiben-Kern. Grund: p(z, y_w) ∈ P₀ ∩ p(v,Y) = p(v,H₀). Für jede Zeile ist dann a_t(z)b_t(y_w) = a_t(v)b_t(E_z y_w), weil R konstant ist und die Rückkehr zeilenweise gilt.
- Die Unterscheidung in Typ I und Typ II ist richtig und nötig. Bei Typ I ist μ konstant, wie in FR. Bei Typ II ist μ rational mit μ u_t linear, und μ̇ u_t² ist ein Polynom.
- **Anmerkung (Faktor 2):** Aus B4 folgt korrekt W(2 μ̇ a(x)a(x')) = −2(x⊗E x' + x'⊗E x). Man addiert die W(aḃ)-Gleichungen für (x, x') und (x', x) und zieht die W(ȧb)-Gleichungen ab. Antigravity schreibt die Fassung ohne den Faktor 2; sie gilt nur in Charakteristik ≠ 2. Weil Antigravity Charakteristik 2 gesondert über WEDGE behandelt, ist das unschädlich. Der WEDGE-Schritt auf Λ²Z_λ⊗D' entspricht dem gegengelesenen Q20-Schluss aus 4210, mit Z_λ statt X.

Ergebnis: (FIBER-1). **trägt.**

**Schritt 4, hergeleitet (nachgerechnet).** Es gilt d̄_t ≠ 0, weil sonst g_t ∈ X*⊗β₀ ⊆ R wäre. Weil p_t⊗d̄_t den Teilraum p(ker p_t⊗H₀) annulliert, ist er echt in P₀. Daraus folgt, dass (p_t(x₂), p_t(x₃)) ein gemeinsamer Eigenwert ist. Gleiche Wurzelgeraden haben gleiche Pencilebenen, wegen der Generizitätsbedingung 2. Jede Gruppe trägt höchstens 1 bei, also 15 ≤ 6. **trägt.**

### 2.1 Das Zähllemma WZ

**Aussage (hergeleitet).** Sei R konstant, oder ersetze R durch die Hülle R⁺ und ℒ durch ℒ⁺. Sei v generisch wie in Antigravitys Bedingungen 1 und 2, und J' ein Teilraum mit X*⊗J' ⊆ R. Für p ∈ v^⊥ \ 0 setze

f_{J'}(p) := dim( {γ ∈ Y* : p⊗γ ∈ R} / J' ).

Dann gilt

dim ℒ ≤ Σ_i f_{J'}(p_i),   (WZ)

summiert über die verschiedenen Wurzelgeraden k p_i der aktiven Zeilen.

**Beweis.** Fasse die aktiven Zeilen nach Wurzelgeraden zusammen. Nach Bedingung 2 hat jede Gruppe eine einzige Pencilebene L_i ∋ p_i. Sei Δ_i der Spann der d_t der Gruppe. Dann gilt p_i⊗Δ_i ⊆ R, also liegt Δ_i in der Faser F_i := {γ : p_i⊗γ ∈ R}. Modulo R gilt

g_t ≡ C_t⊗d_t ∈ L_i⊗F_i.

L_i⊗F_i enthält p_i⊗F_i und L_i⊗J'. Beide liegen in R, und J' ⊆ F_i. Das Bild von L_i⊗F_i modulo R hat also höchstens die Dimension

2 dim F_i − dim F_i − dim(J')·1 + dim J' = dim F_i − dim J'.

Zur Rechnung: L_i⊗F_i = (p_i⊗F_i) + (ℓ⊗F_i) mit ℓ ∈ L_i \ k p_i. Der zweite Summand hat modulo R höchstens die Dimension dim(F_i/J'), denn ℓ⊗J' ⊆ R. Weil die g_t ganz ℒ* aufspannen (ROOT bzw. HROOT), folgt (WZ). □

Der Beweis ist rein linear und gilt in jeder Charakteristik. Antigravitys Schritt 4 ist der Fall J' = kβ₀, f = 1 und höchstens sechs Wurzelpunkte.

## 3. A: (7,11,16,0,2) bei ⟨4,2,9⟩, q = 6

### 3.1 Trägerschluss BT

**Aussage (hergeleitet).** Sei J₀ konstant mit dim J₀ = 3. Für jede W aus einer Zariski-dichten Menge 𝒲 ⊆ Gr(2, X*_k) sei eine Ebene K_W ⊆ J₀ gegeben, mit W⊗K_W ⊆ V für einen festen k-Raum V. Dann gilt genau eins von beiden:

- X*⊗J₀ ⊆ V, oder
- K_W = K ist auf einer dichten Teilmenge konstant, und dann ist X*⊗K ⊆ V.

**Beweis.** Sei V' = Σ_{W∈𝒲} W⊗K_W ⊆ V. Ist V' ≠ X*⊗J₀, so gibt es T ≠ 0 in (X*⊗J₀)^⊥. Fasse T als lineare Abbildung X* → J₀* auf. T ⊥ W⊗K_W heißt: T(W) annulliert K_W, also T(W) ⊆ kλ_W mit K_W = ker λ_W. Damit gilt dim T(W) ≤ 1 auf der dichten Menge 𝒲.

Wäre rk T ≥ 2, so wäre {W : dim T(W) ≤ 1} echt abgeschlossen, ein Widerspruch. Also ist rk T = 1 und T(X*) = kλ₀. Für alle W ⊄ ker T folgt λ_W ∈ kλ₀ und K_W = ker λ₀. Diese W sind dicht. Weil die Räume W aus einer dichten Menge X* aufspannen, folgt X*⊗K ⊆ V. □

Das ist lineare Algebra und Halbstetigkeit, gültig in jeder Charakteristik.

### 3.2 Anwendung

**hergeleitet.** Nach SJ (übernommen) gilt Π^⊥⊗K_Π ⊆ R_z mit K_Π ∈ Gr(2, J₀) für jede generische konstante Ebene Π. Die generischen konstanten Ebenen bilden eine dichte Menge 𝒢 ⊆ Gr(2,4)(k). Zerlege 𝒢 = 𝒢_k ∪ 𝒢_b:

- 𝒢_k: K_Π ist über k definiert;
- 𝒢_b: K_Π ist nicht über k definiert.

Weil Gr(2,4) irreduzibel ist, ist eine der beiden Mengen dicht.

- **𝒢_b dicht.** Die Hülle von K_Π ist ein k-Raum zwischen K_Π und J₀ und echt größer als K_Π, also gleich J₀. Aus Π^⊥⊗K_Π ⊆ R_z folgt Π^⊥⊗J₀ ⊆ R⁺; die Hülle eines Raums X'⊗K ist X'⊗Hülle(K). Die Räume Π^⊥, Π ∈ 𝒢_b, spannen X* auf. Also gilt **X*⊗J₀ ⊆ R⁺**.
- **𝒢_k dicht.** Dann liegt Π^⊥⊗K_Π in R^c, denn ein konstanter Teilraum von R_z liegt im größten konstanten Teilraum. Wende BT mit V = R^c an.
  - Erste Alternative: X*⊗J₀ ⊆ R^c ⊆ R_z. Das widerspricht PR, denn 2·3 = 6 > 4 = l − ρ.
  - Zweite Alternative: **X*⊗K ⊆ R^c** mit konstantem K ⊆ J₀, dim K = 2. Das ist Fall (i) mit konstantem K.

Damit fällt Fall (ii) aus Runde 2 weg, soweit er nicht in X*⊗J₀ ⊆ R⁺ aufgeht.

### 3.3 Hüllen-PR und die Lage (a)

**hergeleitet.** Die Folgerung PR gilt wörtlich für den konstanten Quotienten p⁺, mit l⁺ = l + e und dem generischen Paarrang ρ⁺. Ihr Beweis braucht nur ℒ⁺ ⊆ X⊗J^⊥ und dim p⁺(v,Y) = 9; Letzteres folgt aus SN, siehe HR. Aus X*⊗J₀ ⊆ R⁺ folgt also

ρ⁺ ≤ dim J₀ + (l⁺ − 3 dim J₀) = 11 + e − 6 = 5 + e.

Mit ρ⁺ ≥ 8 (übernommen) folgt **e ≥ 3**. Damit fallen:

- γ = 0, denn dort ist e ≤ 2;
- γ = 1 mit dim S = 2, denn dort ist e ≤ 1.

Es bleibt **(a)**: γ = 1, dim S = 1, X*⊗J₀ ⊆ R⁺, e ≥ 3.

Für (a) gilt zusätzlich: Jede konstante Zweierscheibe in S^⊥ ist CS-Scheibe, und q = 5 ist nach SJ ausgeschlossen. Also hat jede generische Zweierscheibe in V = S^⊥ den Rang q = 6, und es gilt ρ_V = 6. Das Lemma zur konstanten Scheibe (4210 Schlupf eins §2.1, m = 9, n' = 3) gibt mit l_V ≤ l − 2 = 9 genau die Möglichkeiten (ρ_V, k_V) ∈ {(6,6), (6,7)}; bei k_V = 7 ist l_V = 9. **offen.**

### 3.4 Die Lage (b): X*⊗K ⊆ R^c, K konstant

**hergeleitet (Struktur).** Sei H = K^⊥ mit dim 7. Dann gilt Y₀ ⊆ H und ℒ ⊆ X⊗H. Die Zerlegung schränkt sich auf ein Problem auf X⊗H ein, mit

- dim p(X⊗H) = 12, l_H = 5, ρ_H = 5, s_H = 2, j_H = 0;
- für generisches x ist f_x : H/D(v) → L_H bijektiv, und A₂, A₃ kommutieren (Runde 2, §4 (i));
- an der Scheibe Z: 𝓛_Z ⊆ Z⊗Y₀ ⊆ Z⊗H, also dim p(Z⊗H) = 14 − 3 = 11 und q_H = 4;
- G_z = S_Z⊗K + (ein bewegter Rest der Dimension 1).

**Ansatz (Antigravitys Technik auf der Hülle), gescheitert.** Mit J' = K liefert WZ auf der Hülle

16 − e ≤ Σ_i f⁺_K(p_i).

Für eine Schranke wie bei Antigravity müsste man f⁺_K(p) an den Wurzelpunkten klein halten und die Zahl der Wurzelpunkte beschränken. Beides gelingt nicht:

1. Die Hüllensterne f⁺_x|_H : H/D⁺(v) → L⁺_H haben Rang ρ⁺ − 2 ≥ 6, bei dim L⁺_H = 5 + e. Sie sind nicht bijektiv, also gibt es keinen Eigenwertoperator.
2. Die kommutierenden A₂, A₃ leben auf dem echten Quotienten L_H = L⁺_H / K̄, mit dim K̄ = e. Die Hüllenfasern sind nur durch f⁺ ≤ f + e beschränkt, und das ist je Wurzelpunkt zu schwach.
3. Eine echte Wurzelfassung für bewegtes R_z gibt es nicht: ROOT braucht konstantes R.

Abgelegt in `versuche/V-R4M-runde3-eigenwert.md`. **offen.**

## 4. B: (7,10,16,0,1) bei ⟨4,2,8⟩, Δ = 0

**hergeleitet (Umformung).** Hier ist R konstant und dim ℒ = 14. WZ mit J' = 0 gibt

14 ≤ Σ_i f(p_i),  f(p) = dim(R ∩ p⊗Y*) = l − r₃(p),

wobei r₃(p) der Rang der Dreierscheibe ker p = span(v, x₂ − λ₂x₁, x₃ − λ₃x₁) am Anker v ist. In Sternen ausgedrückt:

f(λ) = 10 − dim((f₂ − λ₂f₁)(U) + (f₃ − λ₃f₁)(U)),  U = Y/D, dim U = 7, dim L = 10.

Die Ausnahmemenge {λ : f(λ) ≥ 1} ist die Rangabfallmenge einer zweiparametrigen Schar von Abbildungen U² → L, also von 14 nach 10. Erwartet ist Kodimension 5, also leer. Die aktiven Zeilen erzwingen dort Punkte mit Fasersumme mindestens 14. Bei (7,9,15,0,1) ist diese Menge wegen des Blocks X*⊗β₀ die endliche Eigenwertmenge. Bei (7,10,16,0,1) fehlt ein solcher Block; das ist Antigravitys gescheiterter Ansatz 1. Die Ausnahmemenge kann dann eine Kurve sein, und WZ gibt keine Schranke.

**offen (Modell).** Ob WZ im Modell aus Antigravity §3.1 verletzt ist, habe ich nicht nachgerechnet. Antigravitys Bemerkung, dort gebe es nur wenige Rang-1-Richtungen in R_v, deutet darauf hin, dass das Modell keine 14 bewegten Zeilen trägt.

**offen.** Ein Ausschluss bräuchte eine obere Schranke für Σ f(λ) über die Rangabfallmenge, etwa über ihren Grad. Diese Schranke habe ich nicht gefunden.

## 5. Rechnen

Kein Rechenblock. Keine Subagenten, keine Fremdmodell-Anfragen.

## 6. Prüfpflicht

1. §3.2: Die Zerlegung von 𝒢 in 𝒢_k und 𝒢_b und die Dichte einer der beiden Mengen; dass die Hülle von Π^⊥⊗K_Π gleich Π^⊥⊗Hülle(K_Π) ist.
2. §3.1 (BT): der Schluss von „dim T(W) ≤ 1 auf einer dichten Menge“ auf rk T ≤ 1.
3. §3.3: die Hüllenfassung von PR, besonders f⁺_x(Y) ∩ L⁺_H = f⁺_x(H). Dazu die übernommenen Schranken ρ⁺ ≥ 8, e ≤ 2 bei γ = 0 und e ≤ 1 bei γ = 1, dim S = 2.
4. §2.1 (WZ): die Gruppenbildung nach Wurzelgeraden und die Abschätzung dim F_i − dim J'.
5. §2, Schritt 3: der Faktor 2 und die Typ-II-Zeilen auf Z_λ.

Je Zustand höchstens zwei Ansätze:

- A: BT und Hüllen-PR, dazu die Eigenwertzählung auf der Hülle;
- B: Umformung über WZ.

Keine Realisierbarkeitsbehauptung, kein Statuswechsel.

## 7. Zustände, die danach noch offen sind

| m | Profil (ρ,l,h,δ,s) | Δ | offen | Struktur nach diesem Bericht |
|---|---|---|---|---|
| 9 | (7,11,16,0,2) | 1 | q = 6, Lage (a): γ = 1, dim S = 1 | X*⊗J₀ ⊆ R⁺, e ≥ 3; jede generische Zweierscheibe in S^⊥ hat Rang 6; (ρ_V,k_V) ∈ {(6,6),(6,7)} |
| 9 | (7,11,16,0,2) | 1 | q = 6, Lage (b): γ = 0, 1 | X*⊗K ⊆ R^c, K ⊆ J₀ konstant, dim K = 2; eingeschränktes Problem auf X⊗K^⊥ mit l_H = ρ_H = 5, q_H = 4; kommutierende A₂, A₃ |
| 8 | (7,10,16,0,1) | 0 | ganz | (WZ) 14 ≤ Σ f(p_i); Antigravity-Restlage |

Neu geschlossen, relativ zu den Eingängen:

- in A bei q = 6 der Fall (ii) mit k-definierten K_Π;
- die Lage X*⊗J₀ ⊆ R⁺ in den Zweigen γ = 0 und γ = 1, dim S = 2.

## Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen, kein Rechenblock. Gelesen: `CLAUDE.md`, der Auftrag, die drei genannten `versuche/`-Dateien, `antigravity-rest-4m-m8-konstant.md`, eigene Berichte und A8-2 §5.1. `STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.
