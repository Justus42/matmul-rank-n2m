Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-rho3-ersatz.md` (A₉, u_Ω = 7, dim D = 1, ρ = 3, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` (kurz RE). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-rho3.md`. Kürzel wie in RE: FP = `claude/chatgpt-a9-f12-pol.md`, OM = `claude/opus-gegenlesung-a9-mischrelation.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`, AS = `openrouter/astra-a9-rho3.md`, FA = `claude/fable-a9-interpolation.md` (Pfade relativ zu `erkundung/char2-allgemein/`).

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. §1: (RE1)–(RE3), keine Nullstelle, Konik, Kern von c ↦ d_c | trägt | Keine Korrektur in der Sache. Die Konik-Aussage gilt über jedem Körper der Charakteristik 2, auch nicht perfekt. Der Kern von c ↦ d_c ist nicht kanonisch: Er hängt von den Liftindizes ab. Nach Abänderung der Lifts um Vielfache von k wird d_c ≡ 0 auf ganz R; dann gilt (RE1) aber nicht mehr in der Form mit F_{L,P}. |
| 2. §2.1: (RE4), lokales Beispiel | trägt | Ergänzen: (RE4) folgt auf jedem Block aus (RE5). §2.1 liefert also keine Bedingung über §2.2 hinaus. Das Beispiel ist korrekt, wenn {α₁,α₂} ∩ {α₃,α₄} = ∅. |
| 3. §2.2: (RE5), Indexunabhängigkeit, Auswertungen, lokale Folgerungen außerhalb K | trägt | Indexunabhängigkeit gilt sogar schärfer: Bei nichtdefekten Geraden ist v⁰_L von i unabhängig. Die Aussage „Auswertungen liefern nichts über (RE5) hinaus“ stimmt; die Abbildung X_P → Q_P(α) faktorisiert durch Q_P. |
| 4. §3: (RE6)–(RE9) | trägt | RE begründet die Indexunabhängigkeit von H nicht. Fehlender Satz, hier nachgetragen: Ein Indexwechsel ändert F_{L,P}/n_L(P) für P ∉ L um μ_L(x+b_{L,0}), unabhängig von P (§4). (RE9) lässt sich verschärfen: Für c ∈ R mit c_* ≠ 0 sind die a_P(c;x), P ∈ K, paarweise verschieden. Bei d_{L_*} = 0 gibt AS \|K\| ≥ 8, also mindestens sieben gedeckte Punkte. |
| 5a. §4: Quartiktest, Rahmenhyperebene | trägt | Zitate von AS (I) und FA (F5), (F6) stimmen mit den Quellen überein. Die Folgerungen sind vorsichtig formuliert und richtig. |
| 5b. §5: Fall (9,1,0), d_{L_*} = 0, Verträglichkeit mit DQ | trägt als Wahl, aber schlecht getrennt | Verträglich mit DQ: e ≤ 2, defekte Geraden regulär und unmarkiert, d_L = k_L ≤ 5, d = 0 erlaubt. Aber bei r = 9 gilt dim(R ∩ F^Λ) ≥ 2. Der Fall enthält also zwingend reine Λ-Relationen. Der Kompensationsteil (RE9, RE10) ist dort nicht isoliert. |
| 5c. §5: (RE10), (RE11) | (RE10) trägt, (RE11) ist keine Reduktion | (RE11) ist gleichwertig mit dim R ≤ 2, also mit dem Ausschluss des ganzen Falls. Kleinerer fehlender Satz (§5): Bei ρ = 3 gibt es keine minimale Paarrelation mit Träger in Λ vom Nebenzielgraphen K₄ (s = 6) oder K₅ ohne zwei disjunkte Kanten (s = 8). Er schlösse r ≥ 8 bei ρ = 3 aus, also (9,1,0) ohne L_*. |
| Rechenblock | keine Abweichung | (RE6), (RE8), (RE9), (RE10) über GF(4) und GF(8) kontrolliert (Anhang). |

**hergeleitet (Prosa)** — Gesamturteil: Die Herleitungen in RE §§1–4 tragen. Ich habe keinen Schlussfehler gefunden. Zu ergänzen ist der Beweis der Indexunabhängigkeit von H. In §5 ist die Wahl des kleinsten Falls zulässig. Die Zielformulierung (RE11) ist aber nur eine Umschreibung von dim R ≤ 2. Im Fall (9,1,0) entscheidet schon die reine Λ-Frage. Die Gegenlesung prüft die übernommenen Eingänge (FL, EI, FE, DQ-Tabelle, FP18, OM-Lesarten, AS, FA) nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Gelesen auf `main`, Commit `a3521b9`: der Auftrag, `CLAUDE.md`, RE ganz, FP §§0–3, OM Übersicht und §§1–6, DQ §§2–3. Bei Bedarf aus AS die Abschnitte „Eingänge und Träger“ und „Ein Quartiktest ohne Rohrahmen“ sowie Zeilen zur GF(16)-Grenze und Bilanz. Aus FA nur die Stellen zu (F5) und (F6) per Textsuche. Keine gesperrte Datei geöffnet. Keine Subagenten, keine Fremdmodelle. Ein Rechenblock (Python, unter einer Minute Laufzeit). Eingeblendet war nur `CLAUDE.md`; Prüfurteile oder Zwischenstände wurden mir nicht eingeblendet.

## 1. Kontrollpunkt 1: §1

**hergeleitet (Prosa)** — (RE1) ist (FP18) in OM-Fassung: Σ_L c_L(z_L + (x+b_{L,0})v⁰_L) = d_c(x)k blockweise, mit (z_L + (x+b_{L,0})v⁰_L)_P = F_{L,P}(x)z_{L,P}, weil A_i auf X_P als Skalar P_i wirkt. Für defekte L und P ∈ K gilt z_{L,P} = s_Lk_P/n_L(P) aus A_{n_L}z_L = s_Lk, denn A_n wirkt auf X_P als n(P). Für nichtdefekte L ist z_L ∈ ker A_n = X_L. (RE2) folgt durch Anwenden von M_P(y), das wegen Blocktreue mit den Skalarpolynomen vertauscht. (RE3) folgt aus z_{L,P} = s_Lk_P/n_L(P) durch Anwenden von M_P(y). **Charakteristik 2:** d_c = d₁x + d₀ und alle Pluszeichen wie in FP18.

**hergeleitet (Prosa)** — Keine gemeinsame Nullstelle: Für (u,v) ≠ 0 ist (u², uv, v²) ≠ 0, und k, Tk, Nk sind unabhängig. Lineare Unabhängigkeit bleibt bei Körpererweiterung erhalten. Also ist u²k + uvTk + v²Nk ≠ 0 auch über dem algebraischen Abschluss. Da D⁺ ⊆ X_K, gibt es für jedes α ein P ∈ K mit K_{2,P}(α) ≠ 0. Für jede defekte L ist dann h_{L,P}(α) ≠ 0 nach (RE3), und P ∉ L. RE schließt daraus richtig nur die MR1-Spezialisierung aus, keine anderen Wege.

**hergeleitet (Prosa)** — Konik: C_θz_L = λ_L(u a² + v(a⊗b + b⊗a) + w b²)⊗ν_L, denn Tz_L und Nz_L sind die beiden anderen Pfadkoeffizienten. Der symmetrische Tensor hat in der Basis a, b die Matrix [[u,v],[v,w]]. Rang eins heißt det = 0. **Charakteristik 2:** det = uw + v². Ein symmetrischer Rang-eins-Tensor ist μ·x⊗x. Bei u ≠ 0 ist w = v²/u und θ = u(1, r, r²) mit r = v/u; der Tensor ist u(a + rb)². Bei u = 0 folgt v = 0 und der Tensor ist w b². Die Konikpunkte sind also genau die projektiven Auswertungen, auch über nicht perfekten Körpern. Der Skalar u muss kein Quadrat sein; das stört nicht, weil nur die Richtung zählt. Für den Ausschluss gemeinsamer Annihilation genügt schon: C_θk ≠ 0 für jedes θ ≠ 0. Die Konik erklärt nur, warum Kombinationen außerhalb der Auswertungen die reine Quadratrichtung verlieren.

**hergeleitet (Prosa)** — 𝒞 = F[y]_{≤2} bei ρ = 3: 𝒞 hat die Dimension des Zeilenrangs von (k, Tk, Nk), also drei. Kern von c ↦ d_c: Die Abbildung ist linear, R hat Dimension drei, das Ziel F[x]_{≤1} Dimension zwei. Also ist der Kern mindestens eindimensional. RE sagt, man könne mit anderen Lifts alle d_c null machen. Das stimmt: d₁ und d₀ sind Linearformen auf R. Jede setzt sich zu c ↦ Σ c_Lμ_L auf F^Ω fort. Ersetzt man v⁰_L durch v⁰_L + μ_Lk und ẑ⁰_L entsprechend, verschwinden d₁ und d₀ auf ganz R. Die Rohvektoren z_L bleiben gleich. Die gelifteten Vektoren erhalten aber Anteile (x+b_{L,0})μ_Lk; bei nichtdefekten Geraden liegen sie dann nicht mehr in X_L. (RE1) gilt danach nicht mehr in der Form mit F_{L,P}. Die Bemerkung „kein zusätzlicher Rangfilter“ trägt.

**Urteil: trägt.**

## 2. Kontrollpunkt 2: §2.1

**hergeleitet (Prosa)** — (RE4): Für P ∉ K_α ist die rechte Seite von (RE2) bei y = α null. Nichtinzidente Terme gibt es nur für defekte L an P ∈ K. Dort sind sie s_LK_{2,P}(α)/n_L(P) = 0. Es bleiben die L ∋ P mit kanonischem F_{L,P} = (x+τ_{L,P})/(τ_{L,P}+b_{L,0}). Richtig, und unabhängig vom Index. **Charakteristik 2:** Die kanonische Form folgt aus P_i + a_i = c_i/(τ+b₀), weil c_i = b_i + a_ib₀.

**hergeleitet (Prosa)** — Ergänzung: (RE4) ist eine Folgerung von (RE5). Ist P ∈ K ∖ K_α und c ∈ Z, so gilt Σ_{L∋P} c_LF_{L,P}z_{L,P} = a_P(c;x)k_P. Anwenden von M_P(α) gibt Σ_{L∋P} c_LF_{L,P}h_{L,P}(α) = a_P(c;x)K_{2,P}(α) = 0. Für P ∉ K ist (RE4) das Bild von (RE5) unter M_P(α). §2.1 gibt also keine eigene lineare Bedingung an c. Das passt zum dritten Absatz von §2.2.

**hergeleitet (Prosa)** — Lokales Beispiel: Mit T_P, N_P diagonal und M_P(y) = diag((y+α₁)(y+α₂), (y+α₃)(y+α₄)) ist K_{2,P}(y) = ((y+α₁)(y+α₂), (y+α₃)(y+α₄)) für k_P = (1,1). Eine gemeinsame Nullstelle gibt es genau dann nicht, wenn {α₁,α₂} ∩ {α₃,α₄} = ∅. „Vier verschiedene α_i“ genügt dafür. Die Begleitmatrix hat dann vier verschiedene Eigenwerte und ist diagonalisierbar. Bei lokalem Rang eins ist das Skalarpolynom y² + τy + η. Fk_P ⊕ Fk_P ist unter der globalen Begleitmatrix invariant, weil T, N blocktreu sind. Die Einschränkung einer diagonalisierbaren Abbildung ist diagonalisierbar. Eine 2×2-Begleitmatrix ist nie skalar. Also hat das Polynom zwei verschiedene Wurzeln in F. Das setzt die Begleiteigenbasis über F voraus, wie DQ §3.1. Bei lokalem Rang zwei ist der Kern von θ ↦ C_θk_P projektiv ein Punkt. Er liegt genau dann auf der Konik, wenn K_{2,P} eine lokale Nullstelle hat. Richtig.

**Urteil: trägt.** Den Satz „(RE4) folgt aus (RE5)“ ergänzen.

## 3. Kontrollpunkt 3: §2.2

**hergeleitet (Prosa)** — (RE5): Q_P = X_P/J_P und dim Q = 17 − |K|, da dim J_P = 1 auf K. ϖ_P tötet d_c(x)k_P und alle nichtinzidenten Terme. Diese sind auf K proportional zu k_P und außerhalb K ∪ L null. Es bleiben die L ∋ P. Auf P ∈ K sind das nur nichtdefekte Geraden, weil K jede defekte Gerade meidet. Richtig.

**hergeleitet (Prosa)** — Indexunabhängigkeit: (RE5) enthält F_{L,P} nur für P ∈ L, also in kanonischer Form. Schärfer: Für nichtdefekte L ist v⁰_L von i unabhängig. Zwei zulässige Lifts unterscheiden sich um ein Element von ker B = Fk. Beide liegen in X_L, weil z_L ∈ X_L und A_i, I blocktreu sind. Da K nichtkollinear ist, gilt k ∉ X_L. Also ist die Differenz null. Für defekte L ändert sich v⁰_L um ein Vielfaches von k. Das entfernt ϖ_P auf K, und außerhalb K ∪ L ist z_{L,P} = 0.

**hergeleitet (Prosa)** — Auswertungen: Die Abbildung X_P → Q_P(α), v ↦ M_P(α)v mod FK_{2,P}(α), schickt k_P auf K_{2,P}(α), also auf null. Sie faktorisiert durch Q_P. Die ausgewertete Gleichung ist daher das Bild von (RE5) unter einer linearen Abbildung. Sie folgt aus (RE5). Bei invertierbarem M_P(α) ist die induzierte Abbildung Q_P → Q_P(α) ein Isomorphismus, denn M_P(α) bildet Fk_P auf FK_{2,P}(α) ab. Über F(y) ist det M_P(y) monisch vom Grad 2 dim X_P. Also ist M_P(y) dort invertierbar, und die y-Form ist gleichwertig mit (RE5). Die Aussage „nichts über (RE5) hinaus“ trägt.

**hergeleitet (Prosa)** — Lokale Folgerungen außerhalb K: Ein aktiver Summand c_LF_{L,P}z_{L,P} ≠ 0 kann allein nicht verschwinden. Bei zwei Summanden geben x-Koeffizient und konstanter Koeffizient z_{L,P} ∥ z_{L′,P} und τ_{L,P} = τ_{L′,P}. Bei drei aktiven Λ-Markierungen im Zweierblock: Schreibe u_j = c_jz_j/(τ_j+b_{j,0}). Dann gilt Σu_j = 0 und Στ_ju_j = 0. Die u_j sind paarweise unabhängig im zweidimensionalen Block, ihr Relationsraum ist eindimensional. Also ist (τ_j) proportional zu (1,1,1), d. h. alle τ_j gleich. Die z_{L,P} an Markierungen sind von null verschieden: z_L ∈ U_L, und a² hat in der Basis der drei Markierungsquadrate nur nichtnullige Koeffizienten, weil [a] kein Y-Punkt ist (FE). **Charakteristik 2:** Richtungsverschiedenheit der ν_L durch Frobeniusinjektivität, wie in OM §3, auch über nicht perfekten Körpern. Bei vier Markierungen im Zweierblock folgt nichts; RE behauptet dort nichts.

**Urteil: trägt.**

## 4. Kontrollpunkt 4: §3

**hergeleitet (Prosa)** — Wohldefiniertheit von H: Für c ∈ Z ist ϖ_PA_P(c;x) = 0 koeffizientenweise. Also liegt A_P in Fk_P[x], und a_P(c;x) ist eindeutig, weil k_P ≠ 0. Die Nenner n_L(P) sind ≠ 0, weil K ∩ L = ∅ für defekte L. H ist linear auf Z mit Werten in (F^K/F·𝟏) ⊗ F[x]_{≤1}.

**hergeleitet (Prosa)** — Indexunabhängigkeit von H (in RE nur behauptet; hier der fehlende Schritt): a_P(c;x) benutzt nur L ∋ P, ist also indexfrei. b_P benutzt F_{L,P} für defekte L an P ∉ L. Seien i, j zulässig für L. Dann ist

f(P) = (P_i + a_i)/c_i + (P_j + a_j)/c_j

eine affine Funktion auf der Karte P₀ = 1. Auf L sind beide Summanden gleich 1/(τ+b₀) (§2), also verschwindet f auf L. **Charakteristik 2:** Die Differenz ist eine Summe. Eine affine Funktion, die auf der affinen Geraden L verschwindet, ist ein Vielfaches von n_L(P). Also gilt f(P) = μ_Ln_L(P) mit festem μ_L. Der Indexwechsel ändert c_Ls_LF_{L,P}(x)/n_L(P) um c_Ls_Lμ_L(x+b_{L,0}), unabhängig von P. Das ist ein Diagonalpolynom, und H ändert sich nicht. Zugleich ändert sich d_c um denselben Summanden, im Einklang mit FP10. Im Rechenblock ist f(P)/n_L(P) für alle affinen P ∉ L konstant und von der Form μ(x+b₀) (Anhang, Prüfung `idx`).

**hergeleitet (Prosa)** — (RE7): Für c ∈ R gilt (RE1), also c ∈ Z und a_P + b_P = d_c auf K, d. h. H(c) = 0. Umgekehrt: Aus c ∈ Z und H(c) = 0 gibt es ein d(x) mit a_P + b_P = d auf ganz K. Auf P ∉ K ist A_P = 0, und nichtinzidente Terme gibt es dort nicht. Also gilt (RE1) blockweise mit d. Die Summe über die Blöcke ist Σ c_L(z_L + (x+b_{L,0})v⁰_L) = d(x)k. B auf den x-Koeffizienten gibt Σ c_L(0, q_L, p_L) = d₁Bk = 0. Also c ∈ R. Richtig.

**hergeleitet (Prosa)** — (RE8): Bei t = 1, c ∈ R, c_* ≠ 0 und a_P = a_Q = 0 gilt b_P = b_Q, also F_{*,P}/n_*(P) = F_{*,Q}/n_*(Q). Bei x = b_{*,0} ist F = 1, also n_*(P) = n_*(Q). Der x-Koeffizient gibt dann P_i = Q_i. Gemeinsame Injektivität von (n_*, P_i): Setze δ = b_* + b_{*,0}a_*. **Charakteristik 2:** δ₀ = b_{*,0} + b_{*,0} = 0, also ist δ eine affine Richtung, δ_i = c_i ≠ 0 und n_*(δ) = 0. Der lineare Teil ℓ = (n_{*,1}, n_{*,2}) von n_* ist ≠ 0: Sonst wäre n_*(a_*) = n_{*,0} = 0, also n_* = 0. Wäre ℓ ein Vielfaches von e_i*, so folgte ℓ(δ) ≠ 0, Widerspruch zu ℓ(δ) = 0. Also sind ℓ und e_i* unabhängig, und P ↦ (n_*(P), P_i) ist eine affine Bijektion der Karte. Richtig. Rechenblock: Für alle zulässigen i und alle affinen P ∉ L ist P ↦ F_{*,P}/n_*(P) injektiv. Ohne den Faktor 1/n_*(P) gibt es viele Kollisionen (Kontrolle im Anhang).

**hergeleitet (Prosa)** — Verschärfung von (RE9): Für c ∈ R mit c_* ≠ 0 gilt a_P(c;x) = d_c(x) + c_*s_*F_{*,P}(x)/n_*(P). Nach (RE8) sind die rechten Seiten für verschiedene P verschieden. Also sind alle a_P(c;x), P ∈ K, paarweise verschieden. Höchstens eines ist null; das ist (RE9). Zusätzlich sind die übrigen Kompensationspolynome paarweise verschieden. Im Spezialfall d_{L_*} = 0 gibt AS („Eingänge und Träger“) |K| ≥ 8 statt |K| ≥ 6. Dann tragen mindestens sieben Punkte von K aktive nichtdefekte Inzidenzen. Im Spielmodell des Rechenblocks erfüllen alle gefundenen c mit c_* ≠ 0 beide Aussagen.

**Urteil: trägt.** Den Beweis der Indexunabhängigkeit von H ergänzen. (RE9) zur paarweisen Verschiedenheit der a_P schärfen.

## 5. Kontrollpunkt 5: §4 und §5

**übernommen (Quelle)** — AS, „Ein Quartiktest ohne Rohrahmen“: Φ(n) = A_nm(n) mit m(n) = (Σn_iE_i)⊗n^[2]. Φ ist null auf nichtdefekten Geraden und ein nichtnulliges Vielfaches von Tk auf defekten. Daraus (I): R_Φ ≤ 5 + 1 = 6. FA (F5): g₁(a_L) + g₂(b_L) = 0 mit (g₁,g₂) ≠ 0. FA (F6): g₁(P)T_P + g₂(P)N_P = Υ_P|_{G_P}. RE zitiert beide richtig.

**hergeleitet (Prosa)** — (I) ist schlüssig: Kubische Unisolvenz der zehn Normalen gibt unabhängige Auswertungen auf Quartiken. Man multipliziert die kubischen Lagrangeformen mit einer an der Stelle nichtverschwindenden Linearform. Jede Linearform f auf V_∞ mit f(Tk) = 0 macht f∘Φ zu einer Quartik, die an allen zehn Normalen verschwindet. Diese bilden einen Raum der Dimension fünf. Also ist der Rang höchstens sechs. RE §4 folgert daraus nur Negatives: Tk ≠ 0 bei ρ = 3, und eine Annihilation von Tk entfernt weder k noch Nk. Das trägt. Zu (F6): Auf k_P gibt (F6) nur eine P-abhängige Kombination. Eine P-unabhängige nichtnullige Kombination C_θk = 0 ist bei ρ = 3 unmöglich (§1). RE folgert aus (F5) richtig nicht, dass alle b_{L,0} gleich sind.

**hergeleitet (Prosa)** — Wahl (9,1,0) und Verträglichkeit mit DQ: Nach der DQ-Tabelle ist eine defekte Gerade bei ρ = 3 regulär mit m_L = 0, also d_L = k_L ≤ 5, und es gibt keine untere Schranke. d_{L_*} = 0 ist erlaubt. Mit (C10) ist dann dim(U_{L_*} ∩ X_{L_*}) = 0 = 3 − ρ, wie (C13) verlangt. Defekte Ausnahmegeraden gibt es bei ρ = 3 nicht. Drei nichtdefekte Ausnahmegeraden kosten mindestens 24 − 6 = 18 > 17, also e ≤ 2. Bei t = 1 und e = 0 ist r = 9. Der Fall ist mit DQ verträglich. Bei d_{L_*} = 0 gilt E(e_{L_*}) = 0. H(e_{L_*}) ≠ 0 folgt aus (RE8) schon bei |K| ≥ 2. Die Begründung in RE über Nichtkollinearität ist auch richtig: Gleiche Werte n_*(P) heißen, dass K auf einer affinen Geraden n_* = const liegt.

**hergeleitet (Prosa)** — (RE10): Bei d_{L_*} = 0 ist Z = Z_Λ × F, denn E(e_{L_*}) = 0. H(c_Λ, c_*) = H_Λ(c_Λ) + c_*b_*, denn a_P(e_{L_*}) = 0. Mit (RE7) ist R genau die Lösungsmenge von (RE10). Richtig. Daraus folgt

dim R = dim ker(H_Λ|_{Z_Λ}) + 𝟏[b_* ∈ H_Λ(Z_Λ)].

Die Identität ist im Rechenblock an allen Spielmodellen bestätigt. Folglich ist (RE11) **gleichwertig** mit dim R ≤ 2. Im Rahmen gilt aber dim R = 3. (RE11) ist also wörtlich die Aussage „der Fall (9,1,0) mit d_{L_*} = 0 existiert nicht“. Es ist keine kleinere Arbeitsaufgabe, wie RE meint.

**hergeleitet (Prosa)** — Bei r = 9 ist zudem ker(H_Λ|_{Z_Λ}) = R ∩ F^Λ, und dim(R ∩ F^Λ) = 9 − rk U′_Λ ≥ 9 − 7 = 2. Es gibt genau zwei Unterfälle: (A) rk U′_Λ = 6. Dann ist R = R ∩ F^Λ dreidimensional, und jedes c ∈ R hat c_* = 0. (B) rk U′_Λ = 7. Dann ist dim(R ∩ F^Λ) = 2, und es gibt c ∈ R mit c_* = 1. Nur in (B) greift (RE9). In beiden Unterfällen gibt es reine Λ-Relationen. Der Kompensationsteil ist im Fall (9,1,0) also nicht vom Λ-Teil getrennt.

**hergeleitet (Prosa)** — Ein kleinerer fehlender Satz. Ist R ∩ F^Λ ≠ 0, so gibt es eine minimale Relation mit Träger S ⊆ Λ. Bei dim(R ∩ F^Λ) ≥ 2 kann man eine Koordinate null setzen, also |S| ≤ 8. Bei r = 8 gilt dim(R ∩ F^Λ) ≥ 1 und ebenfalls |S| ≤ 8. In FP §§1.2–1.4 benutzt nur der Schritt über 𝒞 die Annahme ρ ≤ 2. FP1–FP4, FP5, FP6 und das Argument FP8 für abhängige Fernvektoren benutzen sie nicht; für abhängige Fernvektoren bei s ≤ 6 verweist FP §1.4 auf G §2, das ich nicht gelesen habe. Dasselbe sagt RE §0, übernommen aus OM. Daraus folgt bei ρ = 3: S hat unabhängige Fernvektoren, |S| ∈ {6, 8}, der Nebenzielgraph ist K₄ oder K₅ ohne zwei disjunkte Kanten. An jedem Grad-drei-Knoten sind T_P, N_P skalar mit M_P = (x+β₀)(x+γ_P)I, und k_P ≠ 0 (FP5, FP6). Diese Knoten sind also Zweierblöcke in K.

**offen** — Fehlender Satz (Λ-Form): *Bei ρ = 3 gibt es keine minimale Paarrelation mit Träger in Λ, unabhängigen Fernvektoren und Nebenzielgraph K₄ (s = 6) oder K₅ ohne zwei disjunkte Kanten (s = 8).* Er ersetzt bei ρ = 3 den 𝒞-Schritt von FP §1.3. Er gäbe r ≤ 7 bei ρ = 3, also den Ausschluss von (9,1,0), (8,1,1) und (8,2,0), ohne L_* und ohne (RE10). Danach ist der Kompensationsteil von RE erst bei r ≤ 7 isoliert. Mit t = 1 bleibt nur (7,1,2), also zwei Ausnahmegeraden. Ich habe den Satz weder hergeleitet noch widerlegt. Bei ρ = 3 fehlt der Widerspruch aus FP7: K₂(β₀) ≠ 0 an den Zielpunkten ist dann kein Widerspruch mehr.

**Urteil:** §4 trägt. In §5 tragen die Wahl von (9,1,0), d_{L_*} = 0, die DQ-Verträglichkeit und (RE10). (RE11) als „gleichwertig mit dim R ≤ 2“ umformulieren. Den fehlenden Satz für (9,1,0) besser in der Λ-Form angeben.

## 6. Rechenblock

**hergeleitet (Prosa)** — Skalare Prüfungen (exhaustiv über alle affinen Punkte, zufällige Rahmen a = (1,a₁,a₂), b, n = a × b; GF(4) mit t² + t + 1, GF(8) mit t³ + t + 1, je zwei Seeds):
- `onL`: Für P ∈ L ist F^{(i)}_{L,P} = (x+τ)/(τ+b₀) für jedes zulässige i.
- `idx`: Bei zwei zulässigen Indizes ist (F^{(1)}_{L,P} + F^{(2)}_{L,P})/n_L(P) für alle P ∉ L gleich, und von der Form μ(x+b₀).
- `inj`: P ↦ F^{(i)}_{L,P}/n_L(P) ist auf allen P ∉ L injektiv, und P ↦ (n_L(P), P_i) auf allen affinen Punkten. Kontrolle `ctrl_collisions`: ohne 1/n_L(P) viele Kollisionen.

**hergeleitet (Prosa)** — Spielmodell für (RE5)–(RE10): eine Defektgerade L_* ohne Blöcke (d = 0), 4 bis 6 nichtkollineare Punkte K außerhalb L_* mit Ein- oder Zweierblöcken und zufälligem k_P. Dazu nichtdefekte Spielgeraden durch Punktpaare von K, teils mit einem weiteren Block außerhalb K, mit zufälligen Komponenten z_{L,P} ≠ 0 und Rahmen nach FE. E, Z und H werden direkt nach (RE5) und (RE6) gebildet. R = ker(H|_Z). Das Modell bildet weder ν-Richtungen noch Markierungen noch die Operatoren nach. Es prüft nur die Linearalgebra von §3:
- `idx`: H ist für beide Indizes von L_* gleich, auf einer Basis von Z.
- `dimid`: dim R = dim ker(H_Λ|_{Z_Λ}) + 𝟏[b_* ∈ H_Λ(Z_Λ)].
- `viol`: Zahl der c ∈ R mit c_* ≠ 0 und mehr als einem Punkt ohne aktive Inzidenz. Ergebnis 0.
- `distinct_ok`: Für jedes solche c sind die a_P(c;x) paarweise verschieden.
- `empty2_R`: In Modellen mit zwei Punkten ohne Geraden war R stets null. Die Vorhersage „kein c mit c_* ≠ 0“ wird dort also nicht scharf geprüft.

Ergebnis: keine Abweichung. Der Rechenblock ersetzt die Prosa nicht.

## Anhang: Code und Rohausgabe

```python
# Checks for the counter-reading of chatgpt-a9-rho3-ersatz.md (characteristic 2).
# (RE6) index independence of H, (RE8)/(RE9) joint injectivity and covering,
# (RE10)/(RE11) dimension identity, on random toy data over GF(4) and GF(8).
import random, itertools, sys

class GF:
    def __init__(self, k, poly):
        self.q = 1 << k
        self.exp = [0] * (2 * self.q); self.log = [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x; self.log[x] = i
            x <<= 1
            if x & self.q: x ^= poly
        for i in range(self.q - 1, 2 * self.q): self.exp[i] = self.exp[i - (self.q - 1)]
    def mul(self, a, b):
        if a == 0 or b == 0: return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        assert a != 0
        return self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)]
    def div(self, a, b): return self.mul(a, self.inv(b))

def dot(F, u, v):
    s = 0
    for a, b in zip(u, v): s ^= F.mul(a, b)
    return s

def cross(F, a, b):  # char 2: signs irrelevant
    return (F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]),
            F.mul(a[0], b[2]) ^ F.mul(a[2], b[0]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0]))

def nullspace(F, rows, ncols):
    M = [list(r) for r in rows]; piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c]); M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * ncols; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = M[i][fc]
        basis.append(v)
    return basis

def rank(F, rows, ncols):
    return ncols - len(nullspace(F, rows, ncols)) if rows else 0

def rand_line(F):
    while True:
        a = (1, random.randrange(F.q), random.randrange(F.q))
        b = tuple(random.randrange(F.q) for _ in range(3))
        n = cross(F, a, b)
        if any(n): return a, b, n

def Fpoly(F, a, b, i, P):
    """F_{L,P}(x) = 1 + (x+b0)(P_i+a_i)/c_i as (const, lin)."""
    ci = b[i] ^ F.mul(a[i], b[0])
    g = F.div(P[i] ^ a[i], ci)
    return (1 ^ F.mul(b[0], g), g)

def affine_points(F):
    return [(1, x, y) for x in range(F.q) for y in range(F.q)]

def scal(F, s, p): return tuple(F.mul(s, c) for c in p)

# ---------- check 1-3: scalar statements ----------
def scalar_checks(F, trials):
    pts = affine_points(F)
    cnt = dict(onL=0, idx=0, inj=0, injP=0, ctrl_collisions=0)
    for _ in range(trials):
        a, b, n = rand_line(F)
        adm = [i for i in (1, 2) if (b[i] ^ F.mul(a[i], b[0]))]
        assert adm, "no admissible index"
        # on L: F = (x+tau)/(tau+b0), independent of i
        for tau in range(F.q):
            if tau == b[0]: continue
            P = scal(F, F.inv(tau ^ b[0]), tuple(F.mul(tau, ai) ^ bi for ai, bi in zip(a, b)))
            assert P[0] == 1 and dot(F, n, P) == 0
            want = (F.div(tau, tau ^ b[0]), F.inv(tau ^ b[0]))
            for i in adm: assert Fpoly(F, a, b, i, P) == want
            cnt['onL'] += 1
        off = [P for P in pts if dot(F, n, P)]
        # (RE6): change of index shifts F/n(P) by a P-independent polynomial
        if len(adm) == 2:
            diffs = set()
            for P in off:
                f1 = Fpoly(F, a, b, 1, P); f2 = Fpoly(F, a, b, 2, P); nP = F.inv(dot(F, n, P))
                diffs.add((F.mul(f1[0] ^ f2[0], nP), F.mul(f1[1] ^ f2[1], nP)))
            assert len(diffs) == 1, diffs
            d0, d1 = diffs.pop(); assert d0 == F.mul(b[0], d1)  # shift is mu*(x+b0)
            cnt['idx'] += 1
        # (RE8): P -> F_{L,P}/n(P) injective off L; P -> (n(P), P_i) injective on all affine points
        for i in adm:
            img = {}
            for P in off:
                f = Fpoly(F, a, b, i, P); nP = F.inv(dot(F, n, P))
                key = (F.mul(f[0], nP), F.mul(f[1], nP))
                assert key not in img; img[key] = P
            # control: without the factor 1/n(P) the map P -> F_{L,P} is not injective
            cnt['ctrl_collisions'] += len(off) - len({Fpoly(F, a, b, i, P) for P in off})
            keys = {(dot(F, n, P), P[i]) for P in pts}
            assert len(keys) == len(pts)
            cnt['inj'] += 1; cnt['injP'] += len(off)
    return cnt

# ---------- check 4: toy block model for (RE5)-(RE7), (RE9), (RE10)/(RE11) ----------
def noncollinear(F, K):
    for P, Q, R in itertools.combinations(K, 3):
        if dot(F, cross(F, P, Q), R) == 0: return False
    return True

def toy(F, nK, nlines, empty_pts, extra_blocks, P1=0.5):
    # defect line L*
    a_s, b_s, n_s = rand_line(F)
    adm = [i for i in (1, 2) if (b_s[i] ^ F.mul(a_s[i], b_s[0]))]
    pts = [P for P in affine_points(F) if dot(F, n_s, P)]
    while True:
        K = random.sample(pts, nK)
        if noncollinear(F, K): break
    dim = {P: (1 if random.random() < P1 else 2) for P in K}
    kv = {}
    for P in K:
        while True:
            v = tuple(random.randrange(F.q) for _ in range(dim[P]))
            if any(v): kv[P] = v; break
    s_s = random.randrange(1, F.q)
    # nondefect toy lines through pairs of K-points (first nK-empty_pts points only)
    carriers = K[:nK - empty_pts]
    pairs = random.sample(list(itertools.combinations(carriers, 2)), min(nlines, len(carriers) * (len(carriers) - 1) // 2))
    lines = []
    others = [P for P in affine_points(F) if P not in K]
    for P, Q in pairs:
        n = cross(F, P, Q)
        onl = [R for R in affine_points(F) if dot(F, n, R) == 0]
        if any(R in K for R in onl if R not in (P, Q)):  # avoid extra K points on the line
            continue
        # frame: a affine on line, not a block point; b on line independent
        cand = [R for R in onl if R not in (P, Q)]
        a = random.choice(cand)
        while True:
            al, be = random.randrange(F.q), random.randrange(F.q)
            b = tuple(F.mul(al, x) ^ F.mul(be, y) for x, y in zip(P, Q))
            if any(cross(F, a, b)): break
        blocks = [P, Q]
        for _ in range(extra_blocks):
            R = random.choice(cand)
            if R != a and R not in blocks: blocks.append(R)
        lines.append(dict(a=a, b=b, n=n, blocks=blocks))
    for L in lines:
        for R in L['blocks']:
            if R not in dim: dim[R] = random.choice((1, 2))
    comp = []
    for L in lines:
        z = {}
        for R in L['blocks']:
            while True:
                v = tuple(random.randrange(F.q) for _ in range(dim[R]))
                if any(v): z[R] = v; break
        comp.append(z)
    m = len(lines)  # columns 0..m-1 nondefect, column m = L*
    def tau_of(L, R):  # R = (tau a + b)/(tau+b0)
        for t in range(F.q):
            if t == L['b'][0]: continue
            S = scal(F, F.inv(t ^ L['b'][0]), tuple(F.mul(t, x) ^ y for x, y in zip(L['a'], L['b'])))
            if S == R: return t
        raise ValueError
    Fl = [{R: (F.div(tau_of(L, R), tau_of(L, R) ^ L['b'][0]), F.inv(tau_of(L, R) ^ L['b'][0])) for R in L['blocks']} for L in lines]
    blocks = list(dim)
    # E: for each block, quotient functionals; equations on coefficients (const, lin)
    def Erows():
        rows = []
        for R in blocks:
            if R in K:
                if dim[R] == 1: continue
                k0, k1 = kv[R]; funcs = [(k1, k0)]  # phi(v)=k1 v0 + k0 v1 kills k (char 2)
            else:
                funcs = [(1, 0), (0, 1)] if dim[R] == 2 else [(1,)]
            for phi in funcs:
                for deg in (0, 1):
                    row = [0] * (m + 1)
                    for j, L in enumerate(lines):
                        if R in comp[j]:
                            row[j] = F.mul(Fl[j][R][deg], dot(F, phi, comp[j][R]))
                    rows.append(row)
        return rows
    Zb = nullspace(F, Erows(), m + 1)
    def apoly(c, R):  # A_P = a_P k_P on K for c in Z
        vec = [[0] * dim[R] for _ in range(2)]
        for j in range(m):
            if c[j] and R in comp[j]:
                for deg in (0, 1):
                    f = F.mul(c[j], Fl[j][R][deg])
                    vec[deg] = [x ^ F.mul(f, y) for x, y in zip(vec[deg], comp[j][R])]
        out = []
        for deg in (0, 1):
            idx = next(i for i in range(dim[R]) if kv[R][i])
            s = F.div(vec[deg][idx], kv[R][idx])
            assert [F.mul(s, x) for x in kv[R]] == vec[deg]
            out.append(s)
        return out
    def H(c, i):
        vals = []
        for R in K:
            ap = apoly(c, R)
            f = Fpoly(F, a_s, b_s, i, R); w = F.div(F.mul(c[m], s_s), dot(F, n_s, R))
            vals.append((ap[0] ^ F.mul(w, f[0]), ap[1] ^ F.mul(w, f[1])))
        return [x ^ y for (p0, p1) in vals[1:] for x, y in ((p0, vals[0][0]), (p1, vals[0][1]))], vals
    return dict(F=F, K=K, m=m, Zb=Zb, H=H, apoly=apoly, adm=adm, comp=comp, empty=K[nK - empty_pts:])

def span_elems(F, basis, n):
    for coeffs in itertools.product(range(F.q), repeat=len(basis)):
        v = [0] * n
        for c, b in zip(coeffs, basis):
            if c: v = [x ^ F.mul(c, y) for x, y in zip(v, b)]
        yield v

def toy_checks(F, trials, maxenum):
    st = dict(models=0, idx=0, R_elems=0, cstar=0, viol=0, distinct_ok=0, dimid=0, empty2_R=0, empty2_cstar=0)
    for t in range(trials):
        nK = random.choice((4, 5, 6)); empty = random.choice((0, 0, 1, 2))
        T = toy(F, nK, nlines=random.randint(6, 15), empty_pts=empty, extra_blocks=random.choice((0, 0, 1)), P1=random.choice((0.5, 0.8, 1.0)))
        m, Zb, K = T['m'], T['Zb'], T['K']
        i0 = T['adm'][0]
        Hm = [T['H'](z, i0)[0] for z in Zb]
        nrow = 2 * (len(K) - 1)
        # R = ker H on Z
        coef = nullspace(F, [[Hm[j][r] for j in range(len(Zb))] for r in range(nrow)], len(Zb)) if Zb else []
        Rb = [[0] * (m + 1) for _ in coef]
        for v, cf in zip(Rb, coef):
            for c, z in zip(cf, Zb):
                if c:
                    for k in range(m + 1): v[k] ^= F.mul(c, z[k])
        # (RE6) index independence: both admissible indices give the same class
        if len(T['adm']) == 2:
            for z in Zb: assert T['H'](z, 1)[0] == T['H'](z, 2)[0]
            st['idx'] += 1
        # (RE10)/(RE11) identity: dim R = dim ker(H_L|Z_L) + [b_* in H_L(Z_L)]
        ZLb = nullspace(F, [[z[m] for z in Zb]], len(Zb))
        ZLv = []
        for cf in ZLb:
            v = [0] * (m + 1)
            for c, z in zip(cf, Zb):
                if c: v = [x ^ F.mul(c, y) for x, y in zip(v, z)]
            ZLv.append(v)
        HL = [T['H'](z, i0)[0] for z in ZLv]
        kerL = len(ZLv) - (rank(F, HL, nrow) if HL else 0)
        estar = [0] * m + [1]
        bstar = T['H'](estar, i0)[0]
        in_img = (rank(F, HL + [bstar], nrow) == (rank(F, HL, nrow) if HL else 0))
        estar_in_Z = any(z[m] for z in Zb)
        if estar_in_Z:
            assert len(Rb) == kerL + (1 if in_img else 0)
            st['dimid'] += 1
        # (RE9) on all elements of R (if small enough)
        if F.q ** len(Rb) <= maxenum:
            for c in span_elems(F, Rb, m + 1):
                st['R_elems'] += 1
                if len(T['empty']) >= 2 and any(c): st['empty2_R'] += 1
                if not c[m]: continue
                st['cstar'] += 1
                if T['empty'] and len(T['empty']) >= 2: st['empty2_cstar'] += 1
                bare = [P for P in K if not any(c[j] and P in T['comp'][j] for j in range(m))]
                if len(bare) > 1: st['viol'] += 1
                # a_P(c;x) = d_c + c_* s_* F_{*,P}/n_*(P) must be pairwise distinct over K
                aps = [tuple(T['apoly'](c, R)) for R in K]
                assert len(set(aps)) == len(K)
                st['distinct_ok'] += 1
        st['models'] += 1
    return st

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for name, F, tr, ttr, me in (("GF(4)", GF(2, 0b111), 400, 300, 4 ** 6), ("GF(8)", GF(3, 0b1011), 200, 150, 8 ** 4)):
        print(name, "scalar:", scalar_checks(F, tr))
        print(name, "toy:", toy_checks(F, ttr, me))
```

Aufruf: `python3 -I re_check.py 1` und `python3 -I re_check.py 2`. Rohausgabe:

```
seed 1
GF(4) scalar: {'onL': 1200, 'idx': 238, 'inj': 638, 'injP': 7656, 'ctrl_collisions': 5104}
GF(4) toy: {'models': 300, 'idx': 171, 'R_elems': 7833, 'cstar': 5655, 'viol': 0, 'distinct_ok': 5655, 'dimid': 300, 'empty2_R': 0, 'empty2_cstar': 0}
GF(8) scalar: {'onL': 1400, 'idx': 151, 'inj': 351, 'injP': 19656, 'ctrl_collisions': 16848}
GF(8) toy: {'models': 150, 'idx': 123, 'R_elems': 4511, 'cstar': 3836, 'viol': 0, 'distinct_ok': 3836, 'dimid': 150, 'empty2_R': 0, 'empty2_cstar': 0}
seed 2
GF(4) scalar: {'onL': 1200, 'idx': 240, 'inj': 640, 'injP': 7680, 'ctrl_collisions': 5120}
GF(4) toy: {'models': 300, 'idx': 186, 'R_elems': 2112, 'cstar': 1356, 'viol': 0, 'distinct_ok': 1356, 'dimid': 300, 'empty2_R': 0, 'empty2_cstar': 0}
GF(8) scalar: {'onL': 1400, 'idx': 156, 'inj': 356, 'injP': 19936, 'ctrl_collisions': 17088}
GF(8) toy: {'models': 150, 'idx': 121, 'R_elems': 2360, 'cstar': 1939, 'viol': 0, 'distinct_ok': 1939, 'dimid': 150, 'empty2_R': 0, 'empty2_cstar': 0}
```
