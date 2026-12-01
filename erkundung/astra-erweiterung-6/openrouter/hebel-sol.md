> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 11:58
> - Batch: Auftrag openrouter:batch-1796121599-zaBGxmAi7hMdsM1XxdTv, abgegeben 01.12.2026, 11:39, fertig 01.12.2026, 11:45
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 48.992 · Ausgabe 14.283 (davon Denken 11.112) · gesamt 63.275
> - Kosten laut OpenRouter: 0,12 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

[bewiesen] **Die lineare Schranke ist in der Abstraktion des kubischen Beweises falsch.** Es gibt Konfigurationen mit t beliebig groß, ε = 0 und s = t(t−1)/2. Sie stammen sogar aus echten Tensorzerlegungen, allerdings aus sehr langen. Die Konstruktion unten prüft die im kubischen Beweis verwendeten Eigenschaften direkt; sie behauptet nicht, dass die gewählte Darstellung zusätzlich Yangs (SN2) im Originalwortlaut erfüllt. Eine Verbesserung der Steigung für rangminimale Verfahren folgt daraus weder positiv noch negativ.

## (b) Quadratisches Gegenbeispiel zur linearen Schranke

[bewiesen] Arbeite über einem unendlichen Körper der Charakteristik 2. Sei D ≥ 2 und seien A₀,A₁,A₂,B₀,B₁,B₂,U,V unabhängige Variablen. Für jeden Exponentenvektor μ vom Gesamtgrad D definiere

q_μ = U A^μ,  
p_μ = V A^μ + U Σ_i B_i ∂_i A^μ.

Werte an endlich vielen Punkten so aus, dass die Auswertung bis Gesamtgrad D+2 injektiv ist, A₀ nie verschwindet und die Paare (A₁/A₀,A₂/A₀) verschieden sind. Das geht sukzessive: Solange der Auswertungskern ein nichtnulliges Polynom enthält, wähle einen Punkt, an dem dieses Polynom und A₀ nicht verschwinden und der keines der schon gewählten Paare liefert. Die verbotenen Bedingungen liegen in einer endlichen Vereinigung echter algebraischer Mengen; über einem unendlichen Körper kann diese nicht den ganzen affinen Raum überdecken. Jeder Schritt verkleinert den Kern.

[bewiesen] **Die Daten liefern eine Tensorzerlegung** für m = binom(D+2,2). Verwende unskaliert A_i,B_i als α-Koeffizienten und p_μ,q_μ als β-Koeffizienten. Schreibe E_{l,μ} für die Ausgabe-Einheitsmatrix. Auf Polynomen vom Grad D+2 definiere eine lineare Ausgabeabbildung durch die folgenden Bilder von Monomen:

- U B_l A^μ geht auf E_{l,μ}.
- V A^ν geht auf Σ_i ν_i E_{i,ν−e_i}, wobei nur Indizes mit ν_i > 0 vorkommen.
- Alle übrigen Monome gehen auf null.

Damit gehen B_l q_μ und A_l p_μ beide auf E_{l,μ}: Bei A_l p_μ liefert der V-Term den gewünschten Beitrag plus die Ableitungsbeiträge, und der U-Term liefert dieselben Ableitungsbeiträge ein zweites Mal. In Charakteristik 2 fallen diese weg. A_l q_μ und B_l p_μ gehen auf null, da ihre Monome nicht in der Liste der nichtnulligen Bilder stehen. Das sind sämtliche erforderlichen Koeffizientenidentitäten. Wegen der injektiven Auswertung kann die Ausgabeabbildung auf den ganzen Koordinatenraum fortgesetzt werden. Skaliert man α durch A₀ und die Ausgabespalten invers dazu, erhält man (SC), mit a_i = A_i/A₀ und b_i = B_i/A₀. Wegen der paarweise verschiedenen a-Punkte gilt (FE).

[bewiesen] **Die Räume und der Fehler sind explizit.** Schreibe H_j für die homogenen Polynome vom Grad j in A₀,A₁,A₂. Dann ist J = U H_D, mit π(UQ) = VQ + U Σ_i B_i ∂_i Q. Für j = UQ in J gilt a_i j ∈ J genau dann, wenn A₀ das Polynom Q teilt: Nach Nennerbeseitigung ist die Gleichung eine Polynomidentität, und A₀ und A_i sind teilerfremd. Also ist D_N = U A₀ H_{D−1}. Dieselbe Rechnung innerhalb von D_N ergibt V₀ = U A₀² H_{D−2}. Da A₀,A₁,A₂ mal H_{D−2} zusammen H_{D−1} aufspannen, ist V₀·P₁ = D_N. Folglich

s = binom(D,2),   dim N = binom(D+1,2),   t = D.

Setze ∂_B = Σ_i B_i ∂_i. Die Quotientenregel gibt ∂_B(A_i/A₀) = b_i − a_i b₀ = c_i. Für h = UQ in D_N folgt aus der Formel für π daher π(a_i h) − a_i π(h) = c_i h. Das ist u_i(h) = 0 in Charakteristik 2.

[bewiesen] **Welche Voraussetzungen trägt das Beispiel?** (T7) gilt, weil die Ausgabeabbildung die b_i q_μ auf unabhängige Einheitsmatrizen schickt. Die in der kubischen Abschätzung benötigte Injektivität aus (T15) gilt direkt: Nach Nennerbeseitigung ist die Multiplikation mit einer nichtnulligen affinen Linearform in a die Multiplikation mit einer nichtnulligen homogenen Linearform in A, und die Auswertung erkennt das Produkt. Auch die Zuwachsfassung von (T15) folgt: In einem nichtnulligen Unterraum X von J wähle einen Vektor mit kleinstmöglichem letzten Nichtnullindex. Der auf diese und frühere Koordinaten getragene Teil von X ist eindimensional, sonst könnte man den letzten Eintrag wegkombinieren. Die drei unabhängigen Produkte des Vektors mit 1,a₁,a₂ bleiben auf diesen Koordinaten getragen und liefern daher mindestens zwei neue Dimensionen modulo X.

Damit scheitert nicht bloß ein bestimmter Beweisweg: **Aus den im kubischen Beweis benutzten Eigenschaften kann man weder s ≤ C(t+ε) noch allgemein s = o(t²) folgern.** Das Beispiel verletzt keine Koeffizientenidentität eines echten Verfahrens. Was es nicht liefert, ist ein Verfahren nahe Yangs Schranke: Schon die verlangte Auswertungsinjektivität erzwingt r ≥ binom(D+10,8), während m = binom(D+2,2) ist.

## (d) Dimensionsrechnung und Konstanten

[bewiesen] Setze n = dim D_N, v = n−s, z = dim J³₀ und k = dim K′ = r−3m. Die Map J³ → J·P₁ mit Komponentenmultiplikatoren 1,a₁,a₂ hat Kern J³₀. Also

z = 3m−k+g = 6m−r+g.

In der Schreibweise q = dim(K′/J) und L : J² → K′/J, (j₁,j₂) ↦ [a₁j₁+a₂j₂], ist das Bild von L genau (J·P₁)/J. Somit q−rk L = g. Aus der Definition von d folgt ferner δ = g+d; beide Summanden sind nichtnegativ, für d nach (K1).

[bewiesen] Zwei nichtnegative Schlupfvariablen machen die Konstanten sichtbar. Die Koszul-Abbildung aus (T16) schickt J³ in den Kern der Summenabbildung (K′)³ → K″, weil a_i J ⊆ K′. Ihr Kern auf J³ besteht genau aus (a₂h,−a₁h,h) mit h ∈ D_N. Deshalb hat die Summenabbildung einen Kern der Dimension mindestens 3m−n, und

e := 3k−3m+n−dim K″ ≥ 0.

Auf D_N³ hat dieselbe Koszul-Abbildung den Kern (a₂h,−a₁h,h) mit h ∈ V₀ und das Bild in J³₀. Daher ist

h_* := z−3n+s ≥ 0.

Einsetzen ergibt zuerst n = 15m−3r+δ+e. Dann liefern z−2n = v+h_* und s = 3n−z+h_* die beiden exakten Gleichungen

x = v+g+2d+2e+h_*,  
s = (3m−8x)/5 + 2g+3d+3e+h_*.

[bewiesen] **Prüfung von „Bekannt, 4.“**

1. s ≥ 39m−8r gilt; die zweite Gleichung gibt die nichtnegativen Korrekturen an.
2. dim D_N−s = v ≤ x gilt. Weil N ⊆ D_N, gilt auch t ≤ v.
3. g = q−rk L ≤ x−2 gilt. Für r < 5m ist n = 3(5m−r)+δ+e ≥ 3. Ist s = 0, so ist v = n ≥ 3; sonst ist v ≥ t ≥ 2. Die erste Gleichung gibt dann sogar g+2d ≤ x−2. Für r ≥ 5m gilt nach (T15) dim(J·P₁) ≥ m+2, also g ≤ r−4m−2 ≤ 5r−24m−2.
4. d ≤ (x−2)/2 gilt für r < 5m und allgemeiner für v ≥ 2, insbesondere für s > 0. **Ohne diese Einschränkung ist die Aussage falsch.** Allgemein gilt d ≤ (x−g−v)/2 ≤ x/2.

[bewiesen] **Gegenbeispiel zum uneingeschränkten d-Zusatz.** Über Q beginne für m = 1 mit sechs Produkten: Für die erste Eingabespalte verwende die Standardbasis als Ausgabebasis, für die zweite die Spalten von M = I + 𝟙𝟙ᵀ, wobei 𝟙 = (1,1,1)ᵀ. Die α-Formen lesen die Koordinaten der jeweiligen Spalte in der zugehörigen Basis; die β-Formen lesen jeweils den passenden Eintrag des Eingabevektors. Das ergibt die Matrix-Vektor-Multiplikation. Wähle einen Zeilenwechsel mit Spalten 𝟙,e₁,e₂ und einen Spaltenwechsel, bei dem die neue erste Spalte in beide alten Spalten mit Koeffizient 1 eingeht. Nach (SC) sind die a_i auf dem ersten Dreierblock die Einträge von e_i, auf dem zweiten die von 4e_i−𝟙, für i = 1,2. Bis auf einen gemeinsamen invertierbaren Ausgabewechsel sind die Ausgabespalten [I,M/4], denn M⁻¹𝟙 = 𝟙/4.

Modulo K′ haben somit die Bilder a_i K′ denselben gemeinsamen Spann wie die Spalten von diag(e_i)M − M diag(4e_i−𝟙). Für i = 1 hat diese Matrix als zweite und dritte Spalte (2,2,1)ᵀ und (2,1,2)ᵀ. Ihr linker Annullator erfüllt daher l₂ = l₃ und 2l₁+3l₂ = 0. Für i = 2 erhält man durch Vertauschung von 1 und 2 die Bedingungen l₁ = l₃ und 2l₂+3l₁ = 0. Der gemeinsame Annullator ist null. Also ist K″ der ganze Koordinatenraum. Das ist eine offene Rangbedingung in den Rahmenwechseln: Ein am Zeugen nichtnulliger Minor bleibt nach Nennerbeseitigung ein nichtnulliges Polynom. Man kann daher (R) mit diesem zusätzlichen Faktor anwenden und zugleich (SC), (SN2), (FE) erhalten. Nun ist z = 0 nach (T15), da dim J = 1, also d = 3 = x/2. Wer m ≥ 2 voraussetzt, nimmt m disjunkte Kopien mit demselben Rahmenwechsel. Die Räume zerfallen blockweise, sodass r = 6m, z = 0 und d = 3m = x/2 bleiben.

[bewiesen] **Fehlerbudget und hypothetische Steigung.** Aus dem vorgegebenen Fehlerraumsatz kann man E mit ε ≤ 3(g+d) wählen. Allgemein geben g+2d ≤ x und g ≤ x−2 daher δ ≤ x−1 und ε ≤ 3x−3. Für s > 0 gilt genauer g+2d ≤ x−t, also ε ≤ 3(x−t) und t+ε ≤ 3x−4.

Angenommen, s ≤ C(t+ε) wäre für die relevanten echten Verfahren bewiesen. Für s > 0 gäbe die exakte Gleichung für s

(3m−8x)/5 ≤ C v + (3C−2)g + (3C−3)d.

Unter v+g+2d ≤ x ist die rechte Seite höchstens A x für A = max{C,3C−2}: Das sind die größten Koeffizienten pro Einheit des Budgets, denn (3C−3)/2 ≤ A für C ≥ 0. Folglich wäre die Steigung mindestens

24/5 + 3/[5(8+5 max{C,3C−2})].

Für s = 0 folgt bereits x ≥ 3m/8, was dieselbe Folgerung trägt. Die Formel verwendet also nicht nur getrennte O(x)-Abschätzungen, sondern auch, dass der Fehler und der Zuwachs aus demselben Budget bezahlt werden.

[bewiesen] **Was damit offen bleibt.** Das Gegenbeispiel lässt eine quadratische obere Schranke zu, beweist sie aber nicht. Mit der vorgegebenen kubischen Schranke erhält man für s > 0 durch ε ≤ 3(x−t) und t ≤ x immerhin s ≤ (7x³+3x²)/2; denn die rechte Seite der kubischen Schranke wird zu 2t³+(3x/2)(t²+t). Zusammen mit s ≥ (3m−8x)/5 ergibt das 6m ≤ 35x³+15x²+16x, also weiterhin den Exponenten 1/3. Für s = 0 gilt die stärkere lineare Abschätzung von oben. Bei den Verfahren der Länge 5m mit V₀ = 0 ist x = m; weder die Abschätzung für s = 0 noch irgendeine der Dimensionsidentitäten liefert dort einen Widerspruch.
