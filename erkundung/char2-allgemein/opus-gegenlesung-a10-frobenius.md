Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: A₁₀ bei L = 17, Frobenius-Zweig

**Übernommen (Auftrag).** Leser: Claude Code (Opus) nach [Auftrag](auftrag-opus-gegenlesung-a10-frobenius.md), 17.12.2026. Kein Lean, keine Fremdmodelle, keine Subagenten. Ein Rechenblock mit einer Laufzeit von unter einer Minute (Skript im Anhang).

**Übernommen (git).** Lesestand: `2d79e3c169658bfb168aa5393dddeb0d0813b70c` (Merge #1451). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält (`git log --first-parent`). Im Seitenzweig kam sie mit `ecc3d1f` hinzu. Vollständig gelesen habe ich [Gemini, Teilschritt 1](gemini-a10-frobenius-teil1.md), [Dot, Dreipunkt-Wurzeltest](chatgpt-a10-frobenius-dreipunkt-wurzeltest.md) und das [F4-Kontrollskript](begleitchat-f4-kubikrang-dreipunkt.py). Laut Auftrag lese ich `CLAUDE.md` und die genannten Dateien. `PROTOKOLL.md`, `STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 0. Urteil

**Hergeleitet.** Kein Fehler kippt einen der Punkte 1 bis 7. Die Abbruchregel greift nicht.

| Punkt | Urteil | Kurzbegründung |
|---|---|---|
| 1. Gemini §1.2 | **trägt** | H-Aktivität: AF (12) zusammen mit j = 1. ρ(𝒱) = V_Frob: 𝒱 wird von Vektoren P⊗(P⊗h,x) mit P^[2]·h = 0 erzeugt, und es gilt ker ρ|_𝒱 = (ker ℓ)⊗G₀ mit Dimension 2. |
| 2. Gemini Satz 1.1 | **trägt mit Lücke** | Die Lücke liegt in der Darstellung. In der Datei fehlen die Voraussetzung des Satzes (Z. 38), die Definitionen von m_L, j_L, U_L (Z. 40–41), die Gleichung (Z. 43–44) und die Schranke im Fall e = 0 (Z. 59–60). Mit der Rekonstruktion in §2 ist die Fallunterscheidung nach e vollständig, und jeder Fall stimmt. |
| 3. Gemini Korollar 1.2 | **trägt mit Lücke** | Die Lücke betrifft die Lesart. „ρ(k) ≠ 0“ heißt blockweise: Es gibt ein P mit h_P ≠ 0. So ist K_Frob definiert, und Dot braucht nur diese Lesart. Für ρ(k) als Element von V_Frob fehlt der erste Beweisschritt. Diese Fassung bleibt offen, sie wird hier aber nicht gebraucht. |
| 4. Dot §2 | **trägt** | Drei implizite Schritte sind unmittelbar: L_ω ≠ E, h_E ∉ F h_ω und h_E ∈ (Q^[2])^⊥. |
| 5. Dot §3 | **trägt** | Die Dimension ist höchstens 1, und Tk = τk, Nk = ηk. Der Schluss auf f stimmt. τ und η sind global, die binären Koordinaten hängen vom Rahmen ab. Dot sagt das selbst. Die Voraussetzung E ≠ L₀ ist nötig (Rechnung B4). |
| 6. Dot §3, kleine Rohgerade | **trägt** | Unter den genannten Voraussetzungen: genau drei aktive Punkte und dim ρ(X_Q) = 1. Dass Q unter den drei Punkten ist, folgt aus §2. |
| 7. Dot §4 | **trägt** | Unter den Zusatzannahmen von §4. Das Kubikargument und das Budget stimmen. Die Herleitung der Annahme „Blockdimension ≥ 2“ über Q13 ist richtig. Unter den übrigen Annahmen von §4 folgt sie sogar ohne die Bedingung zum Leitanteil (§9). |

## 1. Eingänge

**Übernommen** aus [A-Familie](chatgpt-a-familie-9-11.md) (AF): aus §0 (2) j = 1, dim G₀ = 1 und h_ω = λ_ω n_ω^[2]. Aus §2.1 (10) und (12) die Normalform und die Unabhängigkeit von p_ω, q_ω. AF folgert dort für j = 1 selbst schon h_ω ≠ 0. Aus §2.3 und §6.1 den Kubikrang 10 der elf Normalen, aus §3.2 (21) 𝒱 = ⊕ X_P mit X_P ⊆ 𝒱_P = {P⊗(P⊗h,x) : P^[2]·h = 0, F₂(P)·h = ℓ(P)x}. Aus §7.1: 𝒦_pr besteht aus den reinen G₀-Zeilen a⊗x mit ℓ(a)x = 0, ist zweidimensional und „kann eine quer über mehreren Blöcken liegende Ebene sein“.

**Übernommen** aus [Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) (GO): aus §3 (Q12) S_η = 0 für jede Gerade bei A₁₀ mit L = 17, und (Q13). Q4 (§1.2) nennt Dot nur als nächsten Schritt; keine Aussage hier hängt davon ab.

**Übernommen** aus [Astra #1418](codex-astra-a10-a11.md): aus §7.1 die Punktgleichungen und den Kubikrang. Aus §7.2 das Quartikargument, das Gemini im Beweis von Satz 1.1 in projizierter Form wiederholt. Aus §7.5 (Reichweite) D_op = Fk bei u_Ω = 8 und A_{n_ω} z_ω ∈ D_op, mit den dortigen Verweisen auf GO §§1–3 und AU (19).

**Hergeleitet.** Beide Dateien benutzen die Eingänge so, wie sie dort stehen. Gemini definiert „Ausnahmegerade“ über j_L ≥ 6. Das ist ein anderer Begriff als die „Ausnahme“ bei Astra §7.2, ein Widerspruch entsteht daraus nicht. Die Eingänge selbst habe ich nicht gegengelesen.

## 2. Fehlende Formeln in Geminis Datei

**Hergeleitet.** In `gemini-a10-frobenius-teil1.md` sind die abgesetzten Formeln leer (Z. 20–21, 26–27, 32–33, 38, 40–41, 43–44, 59–60, 68–69). Der Text erzwingt jeweils die folgende Lesart. Ich lese danach. Eine andere Lesart, mit der der Beweis funktioniert, habe ich nicht gefunden.

- Z. 20–21: X_P ⊆ 𝒱_P = {P⊗(P⊗h,x) : P^[2]·h = 0, F₂(P)·h = ℓ(P)x}, wie AF (21).
- Z. 26–27: n_ω(P) z_{ω,P} = s_ω k_P für jeden Block, ebenso mit T, N.
- Z. 32–33: K_G := ker(ρ|_𝒱) = 𝒱 ∩ (A⊗G₀).
- Z. 38: Voraussetzung des Satzes. Für jedes L ∈ 𝓛_dist gilt U_L := Γ²(ker n_L)⊗Fν_L ⊆ X̄_L := ⊕_{P∈𝒴'∩L} X̄_P. Das ist der „volle Inzidenzraum“.
- Z. 40–41: Auf L sei m_L = #{P : P²⊗ν_L ∈ X̄_P}. Diese Punkte heißen „markiert“. Weiter sei j_L = #{P : X̄_P ⊄ P²⊗Fν_L}. Da X̄_P ⊆ P²⊗span(t_P, ν_L) mit t_P = (s²,r²,0), gilt d̄_P = [P²⊗ν_L ∈ X̄_P] + [X̄_P ⊄ P²⊗Fν_L]. Daraus folgt dim X̄_L = m_L + j_L.
- Z. 43–44: m_L + j_L − 3 = dim im q_L = min(5, j_L).
- Z. 59–60: |R| ≤ C(a₂,2)/3 + a₁/2 + r₁/6 mit r₁ ≤ min(a₁, C(a₂,2)). Das folgt aus den drei Ungleichungen davor.
- Z. 68–69: V_Frob = ⊕_{P∈𝒴} ρ(X_P).

## 3. Punkt 1 – Gemini §1.2: trägt

**Hergeleitet.** H-Aktivität: Ist h_ω = 0, dann gilt q_ω = (0,x), p_ω = (0,y) ∈ G₀ mit dim G₀ = 1. Die beiden Vektoren sind also abhängig, entgegen AF (12). Somit gilt h_ω = λ_ω ν_ω mit λ_ω ≠ 0 an allen elf Stellen. Die Kubikmatrix mit Gewichten λ_ω hat dann denselben Rang 10 wie die ungewichtete.

**Hergeleitet.** ρ(𝒱) ⊆ V_Frob: 𝒱 wird von den Y-Zeilen z_t = P⊗(P⊗h,x) mit P^[2]·h = 0 aufgespannt (AF (10), (21)). Es gilt ρ(z_t) = P⊗P⊗h ∈ Γ²A⊗H_c und tr(P⊗P⊗h) = Σ P_i² h_i = P^[2]·h = 0. Die Spur ist auf Γ²A⊗H_c (Dimension 18) nicht null, also ist dim V_Frob = 17.

**Hergeleitet.** dim ker ρ|_𝒱 = 2: Es gilt 𝒱 = 𝒳^⊥. Ein Vektor u⊗(0,g) ∈ A⊗G₀ ist automatisch orthogonal zu den neun Koszul-Syzygien und zum Lift der reinen Frobeniusrelation, denn beide liegen nur im H-Teil. Der Lift der gemischten Relation hat in Zeile i den G₀-Eintrag ℓ_i. Orthogonalität heißt also ℓ(u)g = 0. Folglich ist K_G = (ker ℓ)⊗G₀ mit dim 2, wie in AF §7.1. Damit gilt dim ρ(𝒱) = 17 und ρ(𝒱) = V_Frob. Die Rechnung B2 bestätigt dim span{P⊗P⊗h : P^[2]·h = 0} = 17.

## 4. Punkt 2 – Gemini Satz 1.1: trägt mit Lücke (Darstellung)

**Hergeleitet.** Querprojektion: Auf L = {X₂ = 0} gilt (P^[2])^⊥ = span((s²,r²,0), (0,0,1)). In Charakteristik 2 ist (s²,r²,0)·(r²,s²,0) = 2r²s² = 0. Es gilt X̄_L ⊆ Γ²(ker n_L)⊗H_c. Der Kern von q_L ist X̄_L ∩ (Γ²(ker n_L)⊗Fν_L), nach der Voraussetzung also gleich U_L mit dim 3. Das Bild wird von P²⊗(s²,r²) an den j_L Querpunkten aufgespannt. Seine Einträge sind die fünf binären Quartikmonome, r²s² kommt doppelt vor. An verschiedenen Punkten (auch im Unendlichen) ist der Rang min(5, j_L) (Rechnung B1). Daraus folgt die Zweiteilung: Bei j_L ≤ 5 ist m_L = 3, bei j_L ≥ 6 ist dim X̄_L = 8.

**Hergeleitet.** Die Fälle e ≥ 3, e = 2, e = 1, e = 0 decken alle e ∈ ℕ ab.

- e ≥ 3: Bei konkurrenten Geraden ist die Dimension 24 − 2d̄_P ≥ 20 (auch für d̄_P = 0). Beim Dreieck ist sie 24 − (Summe der drei Ecken) ≥ 18. Die Inklusion-Exklusion stimmt, weil die Zerlegung direkt ist. Beides ist größer als 17.
- e = 2: X̄_{E₁} + X̄_{E₂} hat Dimension 16 − d̄_{E₁∩E₂} ≥ 14, außen bleiben also höchstens 3. Eine reguläre Gerade L ≠ E_i trifft E₁ ∪ E₂ in höchstens zwei Punkten, außen liegt also mindestens ein markierter Punkt. Bei höchstens zwei Außenpunkten liegen alle (mindestens acht) regulären Normalen auf höchstens zwei dualen Geraden. Deren Produkt mal jede Linearform ergibt mindestens drei verschwindende Kubiken. Der Rang ist dann höchstens 7 + 2 = 9 < 10. Bei drei Außenpunkten ist jeder Block eindimensional. Ein Block F Q²⊗w wird nur von der Geraden mit ν_L ∝ w markiert. Verschiedene Geraden haben verschiedene ν_L, weil n ↦ n^[2] auf projektiven Punkten injektiv ist. Also gibt es höchstens drei reguläre Geraden, aber nötig wären acht.
- e = 1: Die Zerlegung R = R₂₂ ⊔ R₁₂ ⊔ R₁₁ ist vollständig. Mit drei Außenpunkten fällt (2,2,1) unter R₂₂ und (2,1,1) unter R₁₁. Ein Paar aus S₂ bestimmt die Gerade. Ein Punkt aus S₁ wird höchstens einmal markiert. Daraus folgen |R₂₂| ≤ C(a₂,2) und |R₁₂| + 2|R₁₁| ≤ a₁. Die Werte 4, 7, 6, 6, 7 für a₂ = 0, …, 4 stimmen mit dem Maximum der Aufzählung A überein. Alle sind kleiner als 9.
- e = 0: Die Ungleichungen r₁ + 2r₂ + 3r₃ ≤ a₁ und 3r₀ + r₁ ≤ C(a₂,2) stimmen. Gerade in R₀ belegen drei Paare aus S₂, Gerade in R₁ ein Paar, und je zwei Geraden teilen höchstens einen Punkt. Das ganzzahlige Maximum in der Aufzählung A ist 5, 7, 7, 7, 7, 8, 8, 9 für a₂ = 0, …, 7, genau wie bei Gemini. Für a₂ = 8 ist es 10, und zwar nur mit r₀ = 9, r₁ = 1. Das schließt Gemini durch eine Paritätsüberlegung aus: K₈ hat ungerade Grade, Dreiecke tragen geraden Grad bei. Eine Suche nach exakter Überdeckung bestätigt, dass K₈ ohne eine Kante sich nicht in neun Dreiecke zerlegen lässt.

**Hergeleitet.** An einem zweidimensionalen Block Q gilt ν_L ∈ (Q^[2])^⊥ für jede Gerade durch Q. Ein solcher Block kann also von beliebig vielen Geraden markiert werden. Der Beweis verlangt dort auch keine Eindeutigkeit, die Einschränkung betrifft nur S₁. Die einzige Lücke von Punkt 2 sind die fehlenden Formeln aus §2. Ohne sie lässt sich die Aussage des Satzes in der Datei nicht nachlesen.

## 5. Punkt 3 – Gemini Korollar 1.2: trägt mit Lücke (Lesart)

**Hergeleitet.** Lesart: Gemini setzt K_Frob := supp ρ(k) = {P ∈ K : h_P ≠ 0}. „ρ(k) = 0“ bedeutet hier h_P = 0 für jeden Block. Das ist stärker als ρ(k) = 0 in V_Frob. Liest man ρ(k) wörtlich als Σ_P P⊗P⊗h_P ∈ V_Frob, folgt aus ρ(k) = 0 nur k ∈ K_G. Daraus folgt nicht, dass jeder Anteil k_P in X_P ∩ K_G liegt, denn K_G kann quer über mehreren Blöcken liegen (AF §7.1). Für die blockweise Aussage trägt Geminis Beweis vollständig. Dot benutzt nur diese, über |supp ρ(k)| = 3. Ob auch ρ(k) ≠ 0 in V_Frob gilt, bleibt **offen**. Hier wird es nicht gebraucht.

**Hergeleitet.** Teil 1 in blockweiser Lesart: Jedes k_P = P⊗(0,x_P) liegt in X_P und in A⊗G₀, also in K_G. Die Anteile liegen in verschiedenen direkten Summanden, also gilt |K| ≤ 2. Aus π₀(k) = Σ x_P = 0 folgt |K| = 2. Wegen x_P ≠ 0 ist ℓ(P) = 0. Dann gilt Σ_P dim(X_P ∩ K_G) = 2 = dim K_G, also Σ dim ρ(X_P) = 19 − 2 = 17 = dim V_Frob. Die Summe ist direkt, mit X̄_P := ρ(X_P) ⊆ P²⊗(P^[2])^⊥ und d̄_P ≤ 2. Für k' ∈ {Tk, Nk} gilt supp k' ⊆ {P₁,P₂}, π₀k' = 0 (wegen k ∈ D_op), und P₁, P₂ sind unabhängig. Daraus folgt h'_{P_i} = 0. Aus n_ω(P)ρ((T^aN^b z_ω)_P) = s_ω ρ((T^aN^b k)_P) = 0 folgt: Die drei projizierten Pfadkoeffizienten a²⊗h_ω, (a⊗b+b⊗a)⊗h_ω und b²⊗h_ω liegen in X̄_{L_ω} und spannen U_{L_ω}. Zeilen derselben projektiven Normalen sind proportional, die Auswahl je eines Vertreters erhält also den Kubikrang 10. Satz 1.1 liefert den Widerspruch.

**Hergeleitet.** Teil 2: Der H-Teil von π₀(k) ist Σ_{P∈K_Frob} P⊗h_P = 0. Zwei verschiedene affin normierte Punkte sind linear unabhängig, drei sind genau dann abhängig, wenn sie kollinear sind. Daraus folgen |K_Frob| ≥ 3 und Kollinearität bei genau drei Punkten.

## 6. Punkt 4 – Dot §2: trägt

**Hergeleitet.** Für drei verschiedene kollineare Punkte gibt es genau eine Relation Σ λ_P P = 0, und alle λ_P sind ungleich null. Aus Σ P⊗h_P = 0 folgt koordinatenweise h_P = λ_P h_E. Wegen λ_P ≠ 0 folgt aus P^[2]·h_P = 0 an den drei Punkten P^[2]·h_E = 0. Die P^[2] spannen die Gerade mit Normale ν_E auf (Frobenius ist injektiv), also gilt h_E ∝ ν_E.

**Hergeleitet.** Für P ∉ L_ω gilt z_{ω,P} = s_ω k_P/n(P). Da supp k ∩ L_ω = ∅, ist der projizierte Außenbeitrag c ⊗ h_E mit c = s_ω Σ (λ_P/n(P)) P² ∈ Γ²⟨E⟩. Rein ergänzende Punkte tragen nach ρ nichts bei. Es gilt c ≠ 0, weil die drei P² unabhängig sind (Vandermonde vom Grad 2) und alle Koeffizienten ungleich null sind. Die Kontraktion von c mit n ist s Σ λ_P P = 0. Für L_ω ≠ E ist n auf ⟨E⟩ nicht null mit Kern FQ. Ein symmetrisches c mit c(n,·) = 0 ist dann ein Vielfaches von Q². L_ω ≠ E gilt, weil E die Defektpunkte enthält und L_ω keinen davon. Rechnung B3 bestätigt das an Zufallsdaten.

**Hergeleitet.** Ausgleich: Es gilt ρ(z_ω) = a²⊗h_ω. Modulo h_ω müssen sich also die Beiträge auf L_ω und c'Q²⊗h̄_E aufheben. Der Ausdruck h̄_E ist nicht null, weil ν_E und ν_ω verschiedene Richtungen haben. Er ist eine Querrichtung an Q, weil h_E ∈ (Q^[2])^⊥ = span(t_Q, ν_ω). Liefert Q selbst keinen Querbeitrag, so ist Q²⊗t̄_Q von den Querbeiträgen der übrigen Punkte abhängig. Höchstens fünf Quartikvektoren sind unabhängig, also braucht es mindestens sechs Punkte, das heißt mindestens fünf andere. Das gilt für jeden der drei Pfadkoeffizienten einzeln. Rein ergänzende Zusatzpunkte in k ändern nichts.

## 7. Punkt 5 – Dot §3, gemeinsames Polynom: trägt

**Hergeleitet.** Sei v ∈ ker π₀ mit Träger in den drei Punkten. Nach §6 gilt h_{v,P} = λ_P h_v mit festen λ_P und h_v ∈ Fν_E. Die Abbildung v ↦ h_v ist linear mit eindimensionalem Ziel. Ist h_v = 0, so ist v_P = P⊗(0,x_P), und das verlangt ℓ(P) = 0. Wegen E ≠ L₀ kommt dafür höchstens der Punkt E ∩ L₀ in Frage. Dort erzwingt π₀v = 0 auch x = 0. Die Abbildung ist also injektiv, und die Dimension ist höchstens 1. Rechnung B4 zeigt: Für E ≠ L₀ ist die Dimension generisch 0 und gelegentlich 1. Erst die Existenz von k erzwingt die 1. Für E = L₀ ergab die Rechnung 2 bzw. 3. Die Voraussetzung E ≠ L₀ ist also nötig.

**Hergeleitet.** T und N erhalten die Blöcke, und k ∈ D_op gibt π₀Tk = π₀Nk = 0. Also liegen Tk und Nk im selben höchstens eindimensionalen Raum, der k enthält. Daraus folgen Tk = τk und Nk = ηk. Außerhalb von L_ω gilt (Tz_ω)_P = s_ω(Tk)_P/n(P) = τ z_{ω,P}, ebenso für N mit η. Der Pfad ist ζ_ω(sa+tb) = s²z + st·Tz + t²·Nz (AF (19), in Charakteristik 2 ohne Vorzeichen). Sein Außenbeitrag ist f(s,t)·c'Q²⊗h_E mit f = s² + τst + ηt². τ und η hängen nur von T, N und k ab, sind also für alle Stellen dieselben. Die Variablen (s,t) beziehen sich aber auf den Rahmen (a_ω, b_ω) der jeweiligen Stelle. Dot hält das in §3 selbst fest.

## 8. Punkt 6 – Dot §3, kleine Rohgerade: trägt

**Hergeleitet.** Nach §6 braucht der Ausgleich ohne Querbeitrag von Q mindestens fünf weitere Punkte. Bei drei aktiven Punkten ist Q also einer davon. An den drei Punkten Q, R, S sind die Quartikvektoren unabhängig. Daher verschwinden die Querbeiträge an R und S, und an Q gleicht der Querbeitrag den Außenbeitrag genau aus. Das gilt koeffizientenweise in (s,t).

**Hergeleitet.** Es gilt (Q^[2])^⊥ = span(h_E, h_ω). Sei φ mit φ(h_ω) = 1 und φ(h_E) = 0. Anwendung von id⊗id⊗φ auf ρ(ζ_ω(v)) = v⊗v⊗h_ω ergibt v⊗v = Σ_{P∈{Q,R,S}} φ(w_P(s,t)) P². Der Außenbeitrag fällt dabei weg. Q², R², S² bilden eine Basis, also ist φ(w_Q) die Lagrange-Quadrik bei Q mit den Wurzeln R und S. Ist ρ(X_Q) = Fu mit u = Q²⊗(αh_E + βh_ω), so gilt w_Q = g(s,t)·(αh_E + βh_ω). Der Querausgleich gibt gα ∝ f mit einem Faktor ungleich null, die Interpolation gibt gβ = Lagrange_Q ≠ 0. Also ist α ≠ 0, β ≠ 0, und die Lagrange-Quadrik ist proportional zu f.

**Hergeleitet.** Folgerungen: Für τ = 0 ist f = (s + √η t)² eine Doppelwurzel, R ≠ S verlangt aber zwei verschiedene Wurzeln. Dieser Teilfall entfällt. Für τ ≠ 0 hat f zwei verschiedene Wurzeln. Das sind die Rahmenparameter von R und S, für jede Stelle mit diesen Voraussetzungen dieselben. Der Punkt a mit (1:0) ist nie eine Wurzel, weil f(1,0) = 1. Dot schränkt die Reichweite richtig ein: Über die Rahmen hinweg ist damit nichts identifiziert.

## 9. Punkt 7 – Dot §4: trägt (unter den Zusatzannahmen)

**Hergeleitet.** Mindestens vier Schnittpunkte: Jede Rohgerade schneidet E in genau einem Punkt Q_ω. Bei b ≤ 3 liegen alle elf Normalen auf b dualen Geraden. Das Produkt der b Linearformen, bei b < 3 mit beliebigen Linearformen aufgefüllt, ist eine Kubik ungleich null, die an allen elf Normalen verschwindet. Dann ist der Rang höchstens 9. Die Q_ω liegen auf L_ω und damit nicht im Defektträger. Die Außenendpunkte R, S liegen nicht auf E. Zwei Punkte bestimmen ihre Gerade, also gilt 11 ≤ C(p,2) und p ≥ 6.

**Hergeleitet.** Budget: Defektpunkte, Schnittpunkte und Außenpunkte sind paarweise verschieden. Jeder Q_ω ist nach §8 ein Blockpunkt. Daraus folgt 19 = Σ d_P ≥ 3 + b + 2p ≥ 3 + 4 + 12 = 19. Gleichheit erzwingt b = 4 und p = 6, sonst keine Blockpunkte, und d = 1 auf E. Geraden durch dasselbe Q teilen keinen Außenpunkt, also bilden sie ein Matching. Bei sechs Punkten hat ein Matching höchstens drei Kanten. Elf Kanten auf vier Schnittpunkte ergeben 3 + 3 + 3 + 2.

**Hergeleitet.** Annahme „Blockdimension ≥ 2“ über Q13: Dots Begründung stimmt. Für einen Außenpunkt R gilt D_R = pr_R(Fk) = 0. Mit S_η = 0 (GO, übernommen) und η gleich einer markierenden Rohgeraden braucht ein Block mit d_R = 1 eine weitere Stelle auf einer anderen Geraden durch R. Der Beweis von Q13 gibt sogar eine *markierende* Stelle. An einer nur inzidenten Stelle mit z_{ω,R} = 0 verschwindet die Auswertung, ihr Beitrag zur Injektion entfällt also. Zwei Nichtnull-Leitanteile R²⊗h_ω und R²⊗h_ω' sind unabhängig und passen nicht in einen eindimensionalen Block.

**Hergeleitet (Zusatz, keine Reparatur).** Unter den übrigen Annahmen von §4 (alle elf Geraden verschieden und klein) folgt die Bedingung zum Leitanteil von selbst. Ist R ein projizierter Außenendpunkt mit d_R = 1, so gilt ρ(X_R) ≠ 0, also ist ρ auf X_R injektiv. Jede markierende Stelle hat bei R einen Projektionsanteil ungleich null. Weil R kein Schnittpunkt Q ist, liegt dieser Anteil nach §8 in R²⊗Fh_ω. Die Annahme „Blockdimension ≥ 2“ ist dann keine zusätzliche Voraussetzung. Sie folgt aus Q13 und S_η = 0, wenn man diese Eingänge übernimmt.

**Hergeleitet (Rechnung).** Das F4-Skript läuft und gibt aus: `secants 15 directions 5 chosen per direction [0, 2, 3, 3, 3]`, `cubic rank 10 of 10`. Das stimmt mit §4 überein. Es ist, wie Dot sagt, nur eine Kontrolle gegen eine rein kombinatorische Unmöglichkeit.

## 10. Kontrollrechnung

**Hergeleitet (Rechnung).** Das Skript im Anhang (Python, ohne Zusatzpakete, GF(2⁸) mit x⁸+x⁴+x³+x+1) gibt aus:

```
e=1 max|R| by a2: {0: 4, 1: 7, 2: 6, 3: 6, 4: 7}
e=0 max|R| by a2: {0: 5, 1: 7, 2: 7, 3: 7, 4: 7, 5: 8, 6: 8, 7: 9, 8: 10}
K8 minus edge into triangles possible: False
B1 quartic rank min(5,j): ok
B2 dim span{P(x)P(x)h : P^[2].h=0} = 17 (expected 17)
B3 outside contribution ~ Q^2 (x) h_E: ok
B4 (case, dim H-part kernel, dim ker pi_0) on three points of E: [('E!=L0', 1, 0), ('E!=L0', 1, 1), ('E=L0', 3, 2), ('E=L0', 4, 3)]
```

A prüft nur die Zählungleichungen aus Satz 1.1, B1–B4 nur lokale lineare Algebra an Zufallsdaten. Das ist kein Ersatz für die Prosa.

## 11. Was offen bleibt

**Offen.** Ob ρ(k) ≠ 0 auch in V_Frob gilt (wörtliche Lesart, §5).

**Offen.** Die Formeln in Geminis Datei sollten ergänzt werden (§2). Ohne sie lässt sich Satz 1.1 nicht ohne Rekonstruktion nachlesen.

**Offen.** Die Voraussetzungen von Dot §§3–4 sind nicht hergeleitet: voller Dreipunktträger, E ≠ L₀, kleine Rohgeraden, eindimensionaler projizierter Schnittblock, alle elf Geraden verschieden und nichtinzident. Dots Tabelle in §5 sagt das schon. Der Fall E = L₀ ist nach B4 tatsächlich anders gebaut.

**Offen.** D_op = Fk, A_{n_ω} z_ω = s_ω k, S_η = 0 und der Kubikrang 10 sind Eingänge. Gegengelesen habe ich sie nicht.

## Anhang – Kontrollskript

```python
"""Control computations for the reading of gemini-a10-frobenius-teil1.md and
chatgpt-a10-frobenius-dreipunkt-wurzeltest.md (char 2, GF(2^8))."""
import itertools, random
from math import comb

random.seed(1)
# ---------- A. counting bounds of Satz 1.1 ----------
def max_e1(a2):
    a1 = 9 - 2 * a2
    best = 0
    for r22 in range(comb(a2, 2) + 1):
        for r12 in range(a1 + 1):
            for r11 in range(a1 // 2 + 1):
                if r12 + 2 * r11 <= a1 and (a2 >= 1 or r12 == 0) and (a2 >= 2 or r22 == 0):
                    best = max(best, r22 + r12 + r11)
    return best

print("e=1 max|R| by a2:", {a2: max_e1(a2) for a2 in range(5)})

def max_e0(a2):
    a1 = 17 - 2 * a2
    C = comb(a2, 2)
    best = 0
    for r0 in range(C // 3 + 1):
        for r1 in range(min(a1, C) + 1):
            for r2 in range(a1 // 2 + 1):
                for r3 in range(a1 // 3 + 1):
                    if r1 + 2 * r2 + 3 * r3 > a1 or 3 * r0 + r1 > C:
                        continue
                    if a2 < 1 and r2 > 0:  # R2 needs one S2 point
                        continue
                    best = max(best, r0 + r1 + r2 + r3)
    return best

print("e=0 max|R| by a2:", {a2: max_e0(a2) for a2 in range(9)})

# exact cover: K8 minus one edge into 9 triangles
V = range(8)
edges = {frozenset(e) for e in itertools.combinations(V, 2)} - {frozenset((0, 1))}
tris = [t for t in itertools.combinations(V, 3)
        if all(frozenset(p) in edges for p in itertools.combinations(t, 2))]
def cover(rem):
    if not rem:
        return True
    e = min(rem, key=sorted)
    for t in tris:
        tp = {frozenset(p) for p in itertools.combinations(t, 2)}
        if e in tp and tp <= rem and cover(rem - tp):
            return True
    return False
print("K8 minus edge into triangles possible:", cover(edges))

# ---------- B. GF(2^8) linear algebra ----------
POLY = 0x11B
def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if a & 0x100:
            a ^= POLY
        b >>= 1
    return r
def inv(a):
    r, e = 1, 254
    while e:
        if e & 1:
            r = mul(r, a)
        a = mul(a, a)
        e >>= 1
    return r
def rank(rows):
    m = [list(r) for r in rows]
    if not m:
        return 0
    r = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        f = inv(m[r][c]); m[r] = [mul(f, x) for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                g = m[i][c]; m[i] = [x ^ mul(g, y) for x, y in zip(m[i], m[r])]
        r += 1
    return r
def nullspace(rows, n):
    m = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        f = inv(m[r][c]); m[r] = [mul(f, x) for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                g = m[i][c]; m[i] = [x ^ mul(g, y) for x, y in zip(m[i], m[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv):
            v[c] = m[i][f]
        basis.append(v)
    return basis
def rnd():
    return random.randrange(1, 256)
def sq(v):
    return [mul(x, x) for x in v]
def dot(u, v):
    s = 0
    for a, b in zip(u, v):
        s ^= mul(a, b)
    return s
def cross(a, b):
    return [mul(a[1], b[2]) ^ mul(a[2], b[1]), mul(a[2], b[0]) ^ mul(a[0], b[2]),
            mul(a[0], b[1]) ^ mul(a[1], b[0])]
def tens(*vs):
    out = [1]
    for v in vs:
        out = [mul(x, y) for x in out for y in v]
    return out
def add(u, v):
    return [x ^ y for x, y in zip(u, v)]
def scal(c, v):
    return [mul(c, x) for x in v]

# B1: quartic vectors P^2 (x) (s^2, r^2) on a line: rank min(5, j)
for j in range(1, 9):
    pts = random.sample(range(256), j)
    rows = []
    for k, s in enumerate(pts):
        P = (1, s) if k else (0, 1)  # include the point at infinity once
        rows.append(tens(P, P, sq((P[1], P[0]))))
    assert rank(rows) == min(5, j)
print("B1 quartic rank min(5,j): ok")

# B2: dim rho(V) inside Gamma^2 A (x) H with Frobenius trace: span of P(x)P(x)h, P^[2].h=0
rows = []
for _ in range(60):
    P = [rnd() for _ in range(3)]
    Pf = sq(P)
    h = [rnd(), rnd(), 0]; h[2] = mul(inv(Pf[2]), dot(Pf[:2], h[:2]))
    assert dot(Pf, h) == 0
    rows.append(tens(P, P, h))
print("B2 dim span{P(x)P(x)h : P^[2].h=0} =", rank(rows), "(expected 17)")

# B3: Dot section 2: outside contribution is a multiple of Q^2 (x) h_E
for _ in range(50):
    nE = [rnd() for _ in range(3)]
    base = nullspace([nE], 3)  # two vectors spanning E
    pts = []
    for _ in range(3):
        c = (rnd(), rnd())
        pts.append(add(scal(c[0], base[0]), scal(c[1], base[1])))
    # relation coefficients lambda: sum lambda_P P = 0
    lam = nullspace([[p[i] for p in pts] for i in range(3)], 3)
    assert len(lam) == 1 and all(lam[0])
    lam = lam[0]
    hE = sq(nE)
    n = [rnd() for _ in range(3)]
    if any(dot(n, p) == 0 for p in pts):
        continue
    contrib = [0] * 27
    for l, p in zip(lam, pts):
        contrib = add(contrib, scal(mul(l, inv(dot(n, p))), tens(p, p, hE)))
    Q = cross(nE, n)
    assert rank([contrib, tens(Q, Q, hE)]) == 1 and any(contrib)
print("B3 outside contribution ~ Q^2 (x) h_E: ok")

# B4: Dot section 3: space {v in sum_{P in K3} V_P : pi_0 v = 0} has dim <= 1 (E != L0)
def vp_basis(P, F2, ell):
    """Basis of V_P = {P (x) (P (x) h, x): P^[2].h = 0, F2(P).h = ell(P) x}, as 30-vectors in A (x) W."""
    Pf = sq(P)
    F = [dot(sq(P), f) ^ mul(mul(P[0], P[1]), g[0]) ^ mul(mul(P[0], P[2]), g[1]) ^ mul(mul(P[1], P[2]), g[2])
         for f, g in F2]
    # unknowns (h0,h1,h2,x)
    eqs = [Pf + [0], F + [dot(ell, P)]]
    sols = nullspace(eqs, 4)
    out = []
    for s in sols:
        w = tens(P, s[:3]) + [s[3]]  # W = A (x) H (+) G
        out.append(tens(P, w))
    return out
def pi0(v):
    return v[0:10]  # first A-coordinate times W (P_0 = 1 normalisation not needed: contraction with e0*)
dims = set()
for trial in range(200):
    F2 = [([rnd() for _ in range(3)], [rnd() for _ in range(3)]) for _ in range(3)]
    ell = [rnd() for _ in range(3)]
    tag = "E!=L0" if trial % 2 == 0 else "E=L0"
    nE = [rnd() for _ in range(3)] if tag == "E!=L0" else ell[:]
    base = nullspace([nE], 3)
    pts = [add(base[0], scal(c, base[1])) for c in random.sample(range(1, 256), 3)]  # distinct points on E
    gens = [b for P in pts for b in vp_basis(P, F2, ell)]
    M = [[pi0(b)[i] for b in gens] for i in range(10)]
    dim_h = len(nullspace(M[:9], len(gens)))  # H-part of pi_0 vanishes
    dim_all = len(nullspace(M, len(gens)))    # all of pi_0 vanishes
    dims.add((tag, dim_h, dim_all))
print("B4 (case, dim H-part kernel, dim ker pi_0) on three points of E:", sorted(dims))
```
