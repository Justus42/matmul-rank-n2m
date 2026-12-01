> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 12:42
> - Batch: Auftrag openrouter:batch-1796122902-ngoAgcsZwYt0GBCVYKOi, abgegeben 01.12.2026, 12:01, fertig 01.12.2026, 12:07
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 49.410 · Ausgabe 20.611 (davon Denken 17.019) · gesamt 70.021
> - Kosten laut OpenRouter: 0,61 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

[bewiesen] **Für Frage 2 gibt es in Charakteristik ≠ 2 eine lineare Verbesserung.** In einem generischen Spaltenrahmen gilt sogar s ≤ 6ε, ohne Längenannahme. Für die Länge folgt daraus x ≥ 3m/88. Der generische Rahmen ist wichtig: Das lange Gegenbeispiel lässt sich durch einen Vorzeichenwechsel in Charakteristik 0 übertragen, mit demselben Vorbehalt zu (SN2) wie in `hebel-sol.md`. Für die Frage nach *jedem festen* normalisierten Rahmen gebe ich unten einen präzisen fehlenden Hebungssatz an.

### 1. Zwei aufeinanderfolgende Relationen im bewegten Rahmen

[bewiesen] Schreibe A_i,B_i für die beiden **unskalierten** Spalten der α-Koeffizienten und q,p für die Koeffizientenabbildungen von K^m in K^r, mit J = im q und π(qH) = pH im Ausgangsrahmen. Führe eine Unbestimmte z ein. Der Spaltenwechsel ersetzt A_i durch A_i(z) = A_i + zB_i, lässt B_i fest und ersetzt q durch q_z = q − zp, bei festem p. Tatsächlich bleibt die Kontraktion der beiden Spalten unverändert: (A_i + zB_i)p + B_i(q − zp) = A_i p + B_i q. Arbeite über F = K(z), ausgehend von (SC), also mit überall invertierbarem A_0(z). Nach Skalierung sind

a_i = A_i(z)/A_0(z),   b_i = B_i/A_0(z),   c_i = b_i − a_i b_0,   π(q_zH) = pH.

Die Abbildung q_z ist injektiv: Ein bei z = 0 nichtverschwindender m-Minor bleibt über F nichtnull.

[bewiesen] Für Koeffizientenvektoren H,K in F^m definiere das Polynom mit einer **zweiten** Unbestimmten X:

R_i(X;H,K) = A_0(X) q_X K − A_i(X) q_X H.

Ein Strich an R bezeichnet Ableitung **nur nach X**. Die Gleichung R_i(z;H,K) = 0 bedeutet q_z K = a_i q_z H und bestimmt K eindeutig aus H. Unter dieser Gleichung und für q_z H in D_N gilt

R_i′(z;H,K) = −A_0(z) u_i(q_z H).

Denn die vier Ableitungsterme sind B_0 q_z K − A_0(z)pK − B_i q_z H + A_i(z)pH; Einsetzen von q_z K = a_i q_z H ergibt die Behauptung.

[bewiesen] **Abbruch einer identischen Zweierkette.** Sind R_1(X;H,K) und R_1(X;K,L) identisch null und liegt h = q_z H in D_N, dann ist H = 0. Homogenisiere dazu A_i(X) und q_X zu linearen Formen in zwei Variablen. Elimination von q_X K gibt koordinatenweise A_0(X)² q_X L = A_1(X)² q_X H. An jeder Stelle mit c_1 ≠ 0 sind A_0(X) und A_1(X) nicht proportional, denn ihre Koeffizientendeterminante ist A_0 B_1 − A_1 B_0 = A_0(z)² c_1. Somit teilt A_0(X)² die Linearform q_X H, die dort also null ist. Bei Auswertung folgt c_1 h = 0, nach (D4) h = 0 und wegen Injektivität H = 0.

### 2. Charakteristik ≠ 2: Beweis im generischen Rahmen

[bewiesen] In den Koeffizienten H mit h = q_z H in V₀ verlange die vier Bedingungen

u_j(h) = u_j(a_1 h) = 0   für j = 1,2.

Sie kosten zusammen höchstens 4ε Dimensionen, da h und a_1 h in D_N liegen. Nenne den verbleibenden F-Raum W. Für H in W seien K_j,L_j eindeutig bestimmt durch

q_z K_j = a_j h,   q_z L_j = a_j a_1 h.

Sie existieren nach Definition von V₀ und D_N und hängen F-linear von H ab. Sowohl für das Paar (H,K_j) als auch für (K_1,L_j) verschwinden R_j und R_j′ bei z.

[bewiesen] Ein Punkt bezeichnet nun Ableitung der **Koeffizientenvektoren nach z**. Differenziert man die Gleichung R_j(z;H,K_j) = 0 insgesamt, fällt der Term R_j′ weg. Es bleibt R_j(z;Ḣ,Ḱ_j) = 0. Dasselbe mit dem zweiten Paar gibt R_j(z;Ḱ_1,Ḷ_j) = 0. Also liegen q_z Ḣ und q_z Ḱ_1 beide in D_N: Sie liegen in J, und für beide j liegen ihre Produkte mit a_j wieder in J. Dies ist der Grund, beide Richtungen j zu benutzen, obwohl die Abbruchkette nur Richtung 1 braucht.

[bewiesen] Verlange noch u_1(q_z Ḣ) = u_1(q_z Ḱ_1) = 0. Das kostet höchstens 2ε Dimensionen. Tatsächlich sind die beiden Abbildungen auf W trotz der Ableitung F-linear: Bei Multiplikation von H mit f in F sind die Leibniz-Zusatzterme f′ u_1(h) und f′ u_1(a_1 h), beide null. Für jedes verbleibende H differenziere jetzt R_1′(z;H,K_1) = 0 insgesamt. Man erhält

0 = R_1″(z;H,K_1) + R_1′(z;Ḣ,Ḱ_1).

Der letzte Term ist nach der ersten Ableitungsformel und der Zusatzbedingung null. Ebenso ist R_1″(z;K_1,L_1) = 0. Beide Polynome in X haben Grad höchstens zwei und bei z verschwindenden Wert, erste und zweite Ableitung. Wegen 2 ≠ 0 sind sie identisch null. Der Abbruch aus Abschnitt 1 gibt H = 0. Die sechs Rangkosten ergeben **s ≤ 6ε**.

[bewiesen] **Folgerung für die Länge.** Es genügt ein einziger solcher Rahmen über dem Erweiterungskörper, da m und r unverändert sind. Die verwendeten Dimensionsidentitäten und ε ≤ 3(g+d) brauchen im bewegten Rahmen kein neues (SN2): Die Kern- und Bildrechnungen aus `hebel-sol.md` benutzen dafür (SC), die Koszul-Abbildung und (K1); der dort zitierte Fehlerraumbeweis benutzt (T5), (T8) und (K1), nicht (T15). Aus s ≤ 18(g+d) und der Gleichung für s folgt

3m/5 ≤ 8x/5 + 16g + 15d − 3e − h_* ≤ (8/5 + 16)x,

denn g + 2d ≤ x. Somit **r ≥ (24/5 + 3/440)m** in Charakteristik ≠ 2. Für einen Rangschluss kann man Nullsummanden zunächst entfernen und über einem unendlichen Erweiterungskörper (SC) wählen.

### 3. Frage 1 im festen Rahmen: Vorzeichen und fehlender Satz

[bewiesen] **Charakteristik 0 allein repariert den festen-Rahmen-Beweis nicht.** Im Polynommodell aus `hebel-sol.md` über Q setze für Q in H_D

q(Q) = UQ,   p(Q) = VQ − U ∂_B Q,   ∂_B = Σ B_i ∂_i.

Wähle wie dort eine bis Grad D+2 injektive Auswertung mit A_0 ≠ 0 und verschiedenen a-Punkten: Jeder zusätzliche Punkt kann ein nichtnulliges Kernpolynom detektieren und zugleich die endlich vielen bisherigen Paare vermeiden, weil Q unendlich ist. Die Ausgabe schickt U B_l A^μ auf E_{l,μ}, V A^ν auf Σ_i ν_i E_{i,ν−e_i} (Nullsummanden weggelassen) und alle anderen Monome auf null. Dann hat A_l p(A^μ) das Bild E_{l,μ}: Im V-Term steht die Ableitung des Produkts A_l A^μ, und der negative U-Term subtrahiert genau die Ableitung am zweiten Faktor. B_l q hat dasselbe Bild, A_l q und B_l p haben Bild null. Injizität der Auswertung erlaubt lineare Fortsetzung der Ausgabe. Division der α durch A_0 mit inverser Ausgabeskalierung gibt (SC), die verschiedenen Punkte geben (FE).

[bewiesen] Im festen Rahmen ist a_i UQ genau dann in J, wenn A_0 das Q teilt (i = 1,2): Nach Nennerbeseitigung erkennt die Auswertung die Polynomidentität, und A_i ist teilerfremd zu A_0. Wiederholung innerhalb D_N gibt D_N = U A_0 H_{D−1}, V₀ = U A_0² H_{D−2}. Multiplikation mit P₁ erzeugt daraus ganz D_N, weil die A_i H_{D−2} zusammen H_{D−1} erzeugen. Somit s = D(D−1)/2 und t = D. Die Quotientenregel gibt ∂_B(a_i) = c_i, also jetzt **π(a_i h) − a_i π(h) = −c_i h**, ohne Benutzung von 2 = 0. Es genügt ε = 0. Wie in der Vorlage ist dies ein echtes langes Verfahren; ich behaupte für diesen speziellen Rahmen nicht Yangs vollständiges (SN2). Insbesondere wäre es falsch, den generischen Rahmenbeweis einfach bei z = 0 auszuwerten.

[bewiesen] **Präziser fehlender Satz für die volle feste-Rahmen-Frage.** Bilde W aus Abschnitt 2 im gegebenen Rahmen bei z = 0. Nenne H *hebbar*, wenn sein gesamtes Tupel (H,K_j,L_j) modulo z² so fortgesetzt werden kann, dass für beide Paartypen R_j(z) = R_j′(z) = 0 modulo z² gilt. Schreibe b für die Kodimension der hebbaren H in W. Dann gilt in Charakteristik ≠ 2

b ≤ s ≤ b + 6ε.

Links ist dies die Definition einer Kodimension in einem Unterraum. Rechts: Wähle auf dem Bild der Reduktion der Lösungstupel einen linearen Schnitt (die Gleichungen sind linear in den Tupeln). Die z-Koeffizienten der gelifteten Gleichungen sind genau die beiden differenzierten Gleichungen aus Abschnitt 2. Für die vom Schnitt gelieferten ersten Koeffizienten gelten also dieselben Zugehörigkeiten zu D_N; die letzten beiden Fehlerbedingungen kosten wieder höchstens 2ε, und derselbe Abbruch greift. Damit ist der fehlende Satz für Rahmen mit (SN2) konkret: **Die Reduktionsabbildung dieses linearen Systems über K[z]/(z²) hat im Raum W Kokern der Dimension O(t+ε).** Dies ist notwendig und hinreichend; im Vorzeichenbeispiel ist die Kokern-Dimension genau s.

### 4. Charakteristik 2: ein anderer fehlender Satz für kurze Verfahren

[bewiesen] Hier lässt sich die Lücke auf den Rang **einer festen Matrix ohne V₀** eingrenzen. Setze F_i = B_i q − A_i p und k₀ = dim ker F_0 (unskaliert). Dann gilt in Charakteristik 2

k₀ ≥ m/10 − 28x/5.

Zum Beweis verwende zwei unabhängige Rahmenparameter z,w über demselben rationalen Funktionenkörper. Verlange in jedem Rahmen nur die Zweierkette in Richtung 1, also h in V₀ und u_1(h) = u_1(a_1 h) = 0. Ihr Koeffizientenraum hat Dimension mindestens s − 2ε ≥ 3m/5 − 28x/5: Einsetzen der exakten Gleichung für s und ε ≤ 3(g+d) kostet neben 8x/5 höchstens 4g+3d ≤ 4x. Der Schnitt beider Räume in den gemeinsamen m Koeffizientendimensionen hat also Dimension mindestens m/5 − 56x/5.

[bewiesen] Auf diesem Schnitt seien K_z,L_z und K_w,L_w die beiden Fortsetzungen von H entlang der Zweierkette. In Charakteristik 2 ist R_1′(X;H,K) **unabhängig von X**, nämlich F_0 K − F_1 H. Daher liegt K_z − K_w in ker F_0. Verlangt man Gleichheit dieser K, kostet das höchstens k₀ Dimensionen. Danach liegt aus derselben Gleichung am zweiten Paar L_z − L_w in ker F_0; Gleichheit kostet nochmals höchstens k₀. Für identische Tupel haben beide quadratischen Polynome doppelte Nullstellen bei z und w, sind also identisch null. Der Abbruch in Abschnitt 1 gilt auch hier. Somit war die Schnittdimension höchstens 2k₀, wie behauptet.

[Vermutung] Ein hinreichender fehlender Rangsatz für Charakteristik 2 wäre: Bei r < 5m kann die erste Rahmenzeile so gewählt werden, dass k₀ ≤ (1/10 − γ)m + Cx für absolute γ > 0 und C ≥ 0. Dann gäbe die bewiesene Ungleichung x ≥ γm/(C+28/5). Einen Beweis dieses oberen Kerndefekts habe ich nicht; das Verschwinden der zweiten Ableitung in Charakteristik 2 liefert ihn nicht.

### 5. Prüfung des Stellenarguments und Gegenprobe

[bewiesen] (D1) und dim K′ = r−3m geben |Ω| = r−2(r−3m)+e_D = 6m−r+e_D. Mit den angegebenen Identitäten für dim J³₀ folgt |Ω| = 2s+3v+h_*−g+e_D. (K3) gibt s ≤ 2e_D durch Subtraktion von 2|Y|. Für η = dim(𝒜 K′)−dim K″ folgt auch e_D ≤ 2δ+2η: Im Modul M = 𝒜 K′ gilt nach (T8) M+b_0 M = K^r. Faserweise hat M auf Ω daher volle Dimension, weil b_0 dort faserweise skalar ist; auf Y mindestens die halbe Fasergröße. Also |Y| ≥ 2(r−dim M). Einsetzen in (D1) gibt die Behauptung, da dim K″ = dim K′ + (6m−r+g) + d = 3m+δ.

[bewiesen] Auf N³ ist der Koszul-Kern genau durch (a₂h,−a₁h,h) mit h in V₀ parametrisiert: N ⊆ D_N gibt die Notwendigkeit, V₀·P₁ = N die Umkehrung. (T7) erhält die Bilddimension, und (T17) gibt Träger in Ω. Die Dimension ist also 3(s+t)−s = 2s+3t. **Nicht** gerechtfertigt ist der asymptotische Schluss „fast ausgefüllt“ bei x = o(m): Die Kodimension beträgt e_D−g+3(v−t)+h_* ≥ s/2−x, da t ≤ v und g ≤ x. Gerade im angestrebten Widerspruchsregime ist sie also linear in m.

[bewiesen] Bei r = 5m, s = 0 ist x = m. Die neue Längenschranke verlangt nur m ≥ 3m/88, die feste Hebungsaussage hat W = 0, und die untere Schranke für k₀ ist negativ. Keine davon schließt die bekannten Verfahren aus.
