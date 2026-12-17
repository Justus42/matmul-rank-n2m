Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei L = 17: Dreipunktzweig, Wurzelwerte, Q4 und Eigenmarken

**Übernommen (Auftrag).** Autor: Claude Code (Opus) nach [Auftrag](auftrag-opus-a10-dreipunkt-q4.md), 17.12.2026. Keine Fremdmodelle, keine Subagenten, kein Lean. Ein Rechenblock, alle Läufe zusammen unter einer Minute (Skript und Ausgabe im Anhang).

**Übernommen (git).** Lesestand: `a0df1fb5c96ecefbc1e203dd6a53b4164bf88f0b` (Merge #1454). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält (`git log --first-parent`). Im Seitenzweig kam sie mit `e5584652820733ee24f696d04a523c7346bab64c` hinzu. Gelesen habe ich `CLAUDE.md`, aus `PROTOKOLL.md` die Abschnitte 1, 2, 4, 5, 8 und 11, den Kopf von `STATUS.md`, das Ende von `LOG.md` und aus `versuche/` die einzige Datei zu A₁₀ ([V-A10-A11](../../versuche/V-A10-A11-parameterbueschel.md), sie betrifft B₁₁ und hat mit diesem Zweig nichts zu tun). Vollständig gelesen habe ich die Kette [Gemini, Teilschritt 1](gemini-a10-frobenius-teil1.md), [Dot, Dreipunkt-Wurzeltest](chatgpt-a10-frobenius-dreipunkt-wurzeltest.md) und [Gegenlesung](opus-gegenlesung-a10-frobenius.md). Eingänge nach Bedarf: [A-Familie](chatgpt-a-familie-9-11.md) (AF) §§0–3, 6–7, [Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) (GO) ganz, [Astra #1418](codex-astra-a10-a11.md) (Astra) §1 und §§6–7. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 0. Ergebnis

**Hergeleitet.** Schritt 1 ist nicht vollständig geschlossen. Er ist geschlossen für die Lage, in der die Teilfallannahmen an allen elf Stellen gelten (Dots §4-Lage). Dort ist auch der Fall τ ≠ 0 unmöglich. Das entscheidende Argument kommt nicht aus Q4, sondern aus den Operatoren T, N an den Außenpunkten. Im allgemeinen Teilfall mit inzidenten Stellen bricht die Kette ab. Die Abbruchregel greift dort (§8). Die Schritte 2 und 3 habe ich deshalb nicht begonnen.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Lemma D: Ein Defekt mit vollem Dreipunktträger auf E ≠ L₀ existiert genau dann, wenn E selbst die binäre Relation erfüllt (D(n_E) = 0 in AF (31)). Dann ist er bis auf einen Skalar eindeutig, und der Außenbeitrag jeder nichtinzidenten Stelle ist ein Vielfaches des Pfadwerts von E am Schnittpunkt (§3) | Prosa, Rechnung C | Eingänge AF (21), (31) gegenlesen |
| R und S in jedem Rahmen: R_ω = σ₁a_ω + b_ω, S_ω = σ₂a_ω + b_ω, wobei σ₁, σ₂ die Wurzeln von β² + τβ + η sind. Der Rahmen ist durch die Lage von a_ω festgelegt (§4) | Prosa, Rechnung C | – |
| Q4 eingesetzt: Die konstante Drehung (q,p) ↦ (σ₁q+p, σ₂q+p) bildet jedes Paar auf (ζ′_ω(R_ω), ζ′_ω(S_ω)) ab. Der Relationsraum und Q4 bleiben dabei unverändert. Θ_ω ist ein Vielfaches von [R_ω ⊗ ζ′_ω(S_ω)] (§5) | Prosa | – |
| Kein Rangverlust aus Q4 und den Wurzelwerten allein (§9) | Prosa | gescheiterter Ansatz: Q4 sieht nur Ω-Daten, die Wurzellage ist dort leer |
| Eigenmarken-Lemma: Ein Blockanteil vom Rang eins ist gemeinsamer Eigenvektor von T und N. Seine Marke ist das Wurzelpaar der Blockquadrik im Rahmen der Stelle (§6) | Prosa, Rechnung C | – |
| Marken im Teilfall: auf X_Q gilt T = τ, N = η; an R_ω die Marke {σ_Q^ω, σ₂}, an S_ω die Marke {σ_Q^ω, σ₁} (§6) | Prosa, Rechnung C | – |
| Satz 1: Unter Dots §4-Annahmen gibt es keinen Fall mit τ ≠ 0. Zusammen mit Dots Ausschluss von τ = 0 ist Dots §4-Lage ganz unmöglich (§7) | Prosa unter Dots §4-Annahmen, Rechnungen A und B | Eingänge Q13, S_η = 0, Gegenlesung §9 übernommen |
| Allgemeiner Teilfall von Schritt 1 (inzidente Stellen zugelassen) | offen | erste nicht ableitbare Implikation I₁: „jede der elf Stellen ist nichtinzident“. Gegenmodell zu den benutzten Bedingungen: Rechnung C (§8) |
| Schritte 2 (a)–(c) und 3 | nicht begonnen | Abbruchregel des Auftrags |

**Hergeleitet.** Kein Ausschluss von A₁₀, keine neue Ranggrenze. Satz 1 schließt nur eine Teillage des Dreipunktzweigs.

## 1. Eingänge

**Übernommen** aus AF §§0–3 (über die Gegenlesung §1 abgeglichen): Charakteristik 2, F algebraisch abgeschlossen, A = F³, W = (A⊗H_c) ⊕ G₀ mit dim G₀ = 1, 𝒱 ⊂ A⊗W mit dim 𝒱 = 19, 𝒱 = ⊕_P X_P mit X_P ⊆ 𝒱_P = {P⊗(P⊗h, x) : P^[2]·h = 0, F₂(P)·h = ℓ(P)x}, P₀ = 1. T, N erhalten jeden Block. Auf jeder Stelle ω ist ζ′_ω(v) = (v⊗h_ω, G_ω(v)) linear auf ⟨L_ω⟩ = span(a_ω, b_ω), mit q_ω = ζ′_ω(a_ω), p_ω = ζ′_ω(b_ω) und h_ω = λ_ω n_ω^[2], λ_ω ≠ 0 (j = 1). Der Pfad ist ζ_ω(sa+tb) = (sa+tb)⊗ζ′_ω(sa+tb) = s²z_ω + st·Tz_ω + t²·Nz_ω (AF (19), ohne Vorzeichen). Auf Ω gilt die binäre Relation F₂(v)·h_ω = ℓ(v)G_ω(v) auf ⟨L_ω⟩ (AF (13)), also D(n_ω) = 0 (AF (31)). Die Klassen [b_ω⊗q_ω] bilden eine Basis von (A⊗W)/𝒱. Kubikrang der elf Normalen ist 10.

**Übernommen** aus GO und Astra §7.5: D_op = ker(π₀, π₀T, π₀N) = Fk, u = 8, Q0 im generischen Rahmen (GO §3). Aus GO §1.2 die Bedingung Q4, aus GO §3 S_η = 0 für jede Gerade (Q12) und die Trägersperre Q13. Aus Astra §7.1 Regel 2: Zwei Stellen auf derselben Rohgeraden L ≠ L₀ gibt es nicht. Aus Astra §1 und §7.1: Die a-Punkte von Ω sind keine Blockpunkte (FE).

**Übernommen** aus Dot §§2–3 mit der Gegenlesung §§6–8: Der Frobenius-Träger von k besteht aus drei Punkten P₁, P₂, P₃ auf einer Geraden E. Es gilt h_{P_i} = λ_i h_E mit h_E ∝ ν_E = n_E^[2] und λ_i ≠ 0. Bei vollem Dreipunktträger und E ≠ L₀ gilt Tk = τk und Nk = ηk. Für jede nichtinzidente Stelle (s_ω ≠ 0) liegt der Außenbeitrag f(s,t)·κ_ω mit f = s² + τst + ηt² auf den Defektblöcken, κ_ω = s_ω Σ_i k_{P_i}/n_ω(P_i). Bei kleiner Rohgeraden mit eindimensionalem projiziertem Schnittblock an Q_ω = E ∩ L_ω ist die Lagrange-Quadrik L_Q proportional zu f. Für τ = 0 ist dieser Teilfall unmöglich.

**Hergeleitet.** A_n z_ω = s_ω k folgt hier direkt: π₀A_n z_ω = n(a)q = 0, π₀TA_n z_ω = n(b)q + n(a)p = 0, π₀NA_n z_ω = n(b)p = 0, denn A_f wirkt blockweise als Skalar f(P), vertauscht also mit T und N, und es gilt π₀A_f = π_f.

## 2. Der Teilfall und die Schreibweise

**Hergeleitet (Festlegung).** Teilfall T1 von Schritt 1 heißt: (V1) supp k = {P₁, P₂, P₃} ⊂ E als voller Träger, E ≠ L₀. (V3) Jede nichtinzidente Stelle ist klein. Auf L_ω tragen also genau drei Punkte Q_ω, R_ω, S_ω einen nichtverschwindenden projizierten Pfadkoeffizienten, und dim ρ(X_{Q_ω}) = 1. (V4) τ ≠ 0. Über inzidente Stellen (s_ω = 0) sagt T1 nichts. Dots §4-Lage ist T1 zusammen mit (V2): Alle elf Stellen sind nichtinzident, und ihre Rohgeraden sind paarweise verschieden.

**Hergeleitet (Schreibweise).** Für einen Punkt P ∈ L_ω mit P ≠ a_ω heißt σ^ω(P) := β der Parameter von P im Rahmen ω, wenn P ∝ βa_ω + b_ω. Es ist Φ_β := β² + βT + N auf 𝒱. Für einen gemeinsamen Eigenvektor w von T und N mit Tw = t_w w und Nw = n_w w heißt das Paar {x, y} mit x + y = t_w und xy = n_w die **Marke** von w. Dann gilt Φ_β w = (β+x)(β+y)w. Eine Y-Stelle mit z_t ∝ w hat nach AF (22) die Steigung x oder y.

## 3. Lemma D: E liegt auf der Normalenquartik

**Hergeleitet.** Sei B := E ∩ L₀ und φ_E(P) := F₂(P)·ν_E. Behauptung: Unter (V1) gibt es k ≠ 0 genau dann, wenn φ_E(B) = 0 ist. Dann ist der Raum der Vektoren in ⊕_i 𝒱_{P_i} ∩ ker π₀ eindimensional.

Beweis. Wähle A ∈ ⟨E⟩ mit ℓ(A) = 1 und schreibe P_i = A + c_iB mit paarweise verschiedenen c_i. Zuerst seien alle P_i ≠ B. Dann ist ℓ(P_i) = 1, und jedes Element von 𝒱_{P_i} mit H-Teil in Richtung ν_E ist ein Vielfaches von P_i⊗(P_i⊗ν_E, φ_E(P_i)). Setze k = Σ w_i P_i⊗(P_i⊗ν_E, φ_E(P_i)) und ω_i := w_i(P_i)₀. Der H-Teil von π₀k verschwindet genau dann, wenn Σ ω_iP_i = 0 ist, also Σ ω_i = 0 und Σ ω_ic_i = 0. Damit ist ω bis auf einen Skalar (c₂+c₃, c₃+c₁, c₁+c₂), alle Einträge ungleich null. Die Ergänzung von π₀k ist

    Σ ω_i φ_E(A + c_iB) = φ_E(A)Σω_i + β_E(A,B)Σω_ic_i + φ_E(B)Σω_ic_i² = φ_E(B)(c₁+c₂)(c₂+c₃)(c₃+c₁),

mit der Polarform β_E von φ_E. Sie verschwindet genau bei φ_E(B) = 0. Ist ein P_i = B, so verlangt schon P_i ∈ 𝒱_B mit h_{P_i} = λ_iν_E ≠ 0 die Gleichung φ_E(B) = ℓ(B)x = 0. ∎

**Hergeleitet.** φ_E(B) = 0 ist genau die binäre Relation (13) für die Gerade E mit h = ν_E: F₂(v)·ν_E ist auf ⟨E⟩ durch ℓ(v) teilbar. In den Koordinaten von AF §6.1 (ℓ = X₀, B = (0, n₂, n₁)) ist das D(n_E) = 0 in AF (31). Die Eichung von F₂ um Vielfache von ℓ und der reinen Relation ändert φ_E(B) nicht, denn ℓ(B) = 0 und B^[2]·ν_E = (B·n_E)² = 0. E trägt also einen „virtuellen Pfad“ ζ_E(v) = v⊗(v⊗ν_E, G_E(v)) mit G_E := φ_E/ℓ linear auf ⟨E⟩. Das schärft die Beobachtung B4 der Gegenlesung („generisch 0, gelegentlich 1“).

**Hergeleitet.** Folgerung für jede nichtinzidente Stelle: κ_ω liegt in Q_ω⊗W. Der H-Teil ist c Q²⊗h_E (Dot §2). Der Ergänzungsteil ist s_ω Σ_i (x_i/n_ω(P_i)) P_i ∈ ⟨E⟩. Kontraktion mit n_ω ergibt s_ω Σ x_i = 0 (Ergänzung von π₀k), also liegt er in ⟨E⟩ ∩ ker n_ω = FQ. Damit gilt κ_ω ∈ 𝒱 ∩ (Q⊗W) = 𝒱_Q. Für Q ∉ L₀ ist ein Element von 𝒱_Q durch seinen H-Teil bestimmt. Also ist κ_ω = c_ω ζ_E(Q_ω), und der Schnittblock wird von

    u_Q ∝ μ_ω ζ_ω(Q_ω) + s_ω c_ω ζ_E(Q_ω)   (L_Q = μ_ω f)

aufgespannt, einer Kombination der Werte zweier Pfade am Schnittpunkt.

**Hergeleitet (Rechnung C).** Über GF(2⁸) mit ℓ = X₀ und F₂ = (X₁², X₁X₂, X₂²) (AF §6.2) hat auf 30 Zufallsgeraden außerhalb der Quartik keine Punktdreiheit einen Defekt. Auf Geraden der Quartik hat eine zufällige Dreiheit einen. κ_ω liegt in 𝒱_Q.

## 4. Schritt 1, erster Teil: Wurzelwerte und die Punkte R, S

**Hergeleitet.** Wegen τ ≠ 0 hat f(β,1) = β² + τβ + η zwei verschiedene Wurzeln σ₁, σ₂ mit σ₁ + σ₂ = τ und σ₁σ₂ = η. Ich fixiere eine Bezeichnung. Beide Werte hängen nur von T, N und k ab, sind also für alle Stellen dieselben. Nach Gegenlesung §8 ist L_Q^ω proportional zu f. Seine Wurzeln sind die Parameter von R_ω und S_ω. Mit der festen Bezeichnung gilt für jede Stelle im Teilfall

    R_ω ∝ σ₁a_ω + b_ω,   S_ω ∝ σ₂a_ω + b_ω,   σ^ω(Q_ω) ∉ {σ₁, σ₂}.

Der Parameter σ^ω(Q_ω) ist endlich, da Q_ω ≠ a_ω (FE).

**Hergeleitet.** Umgekehrt ist der Rahmen durch R, S und a festgelegt: Für normierte Vektoren R, S und a ∈ L_ω ∖ {Q, R, S} mit a₀ = 1 gibt es genau ein b mit σ₁a + b ∝ R und σ₂a + b ∝ S. Schreibe R = α_Ra + β_Rb′, S = α_Sa + β_Sb′ in einer beliebigen Basis (a, b′) und b = c₁a + c₂b′. Dann folgt c₂ = τ/(α_R/β_R + α_S/β_S) und c₁ = σ₁ + c₂α_R/β_R. Der Nenner ist nicht null, weil R ≠ S. Der einzige freie Parameter des Rahmens ist also die Lage von a_ω auf L_ω.

**Hergeleitet.** Die Wurzelwerte haben eine Operatorbedeutung: σ₁ und σ₂ sind die Eigenwerte der Begleitmatrix (AF (23)) auf den Paaren (k, βk). Am Block P_i gibt es also, wenn k_{P_i} den Block spannt, je eine Y-Stelle mit Steigung σ₁ und σ₂.

## 5. Einsetzen in Θ und Q4

**Hergeleitet (Drehung).** Sei M: W² → W², (q,p) ↦ (σ₁q + p, σ₂q + p). Die Determinante ist σ₁ + σ₂ = τ ≠ 0. Weil ζ′_ω linear ist, gilt für jede Stelle

    M(q_ω, p_ω) = (ζ′_ω(σ₁a_ω + b_ω), ζ′_ω(σ₂a_ω + b_ω)).

Für eine Stelle des Teilfalls mit R_ω, S_ω ∉ L₀ und den Vektoren R_ω := σ₁a_ω + b_ω, S_ω := σ₂a_ω + b_ω ist das (ζ′_ω(R_ω), ζ′_ω(S_ω)). Nach §6 gilt ζ_ω(R_ω) ∈ X_{R_ω}. Also ist ζ′_ω(R_ω) = π₀ζ_ω(R_ω)/(R_ω)₀ ∈ W_{R_ω} := π₀X_{R_ω}, ebenso für S. In gedrehten Koordinaten ist das Paar einer Stelle also ein Paar von Blockvektoren an R_ω und S_ω.

**Hergeleitet (Θ).** Die Form (v, w) ↦ [v⊗ζ′_ω(w)] auf ⟨L_ω⟩ ist alternierend, denn v⊗ζ′_ω(v) = ζ_ω(v) ∈ 𝒱. Also ist [v⊗ζ′_ω(w)] = det(v,w)/det(a,b) · [a⊗p_ω] und [a⊗p_ω] = [b⊗q_ω] = Θ_ω, da Tz_ω ∈ 𝒱. Insbesondere gilt

    Θ_ω ∝ [R_ω⊗ζ′_ω(S_ω)] ∝ [S_ω⊗ζ′_ω(R_ω)] ∝ [Q_ω⊗ζ′_ω(R_ω)],

jeweils mit einem Faktor ungleich null. Die Θ-Klasse einer Stelle ist ein Punkt der Rohgeraden, tensoriert mit einem Blockvektor an einem anderen Punkt derselben Geraden.

**Hergeleitet (Q4).** Sei ℜ := ker(F^Ω → U′), dim ℜ = 3, und ρ_ω ∈ ℜ* die Einschränkung der Koordinate ω. Es gilt A⊗ℜ ≅ Hom(ℜ*, A) über v_ω = Ψ(ρ_ω). Q4 sagt also: Es gibt kein lineares Ψ ≠ 0 von ℜ* nach A mit Ψ(ρ_ω) ∈ ⟨L_ω⟩ für alle ω, das heißt die 11×9-Matrix der Bedingungen n_ω(Ψ(ρ_ω)) = 0 hat Rang 9. M ändert ℜ nicht, denn Σ r_ω(q_ω, p_ω) = 0 ⟺ Σ r_ω M(q_ω, p_ω) = 0. Also ändert M auch Q4 nicht.

**Hergeleitet (Kopplung von ℜ an die Blöcke).** Für jede Stelle sei f_ω eine Linearform mit f_ω(a_ω) = 0 und f_ω(b_ω) = 1. Dann gilt B′(A_{f_ω}z_ω) = (f(a)q, f(b)q + f(a)p, f(b)p) = (0, q_ω, p_ω). Für r ∈ F^Ω folgt

    r ∈ ℜ  ⟺  Σ_ω r_ω A_{f_ω} z_ω ∈ Fk.

Die Wahl von f_ω ist nur bis auf Vielfache von n_ω frei. Eine Änderung addiert ein Vielfaches von s_ωk und ändert die Aussage nicht. Blockweise heißt das: Σ_ω r_ω f_ω(P) z_{ω,P} = 0 an jedem Block P ∉ supp k. An den Defektblöcken ist der Koeffizient für alle drei Punkte derselbe. In Dots §4-Lage lautet die zweite Bedingung: Σ_ω r_ω s_ω f_ω(P_i)/n_ω(P_i) hängt nicht von i ab. Das entspricht der Trägerrelation (10) bei Astra, hier mit der genauen Dimension drei. Ich benutze sie im Folgenden nicht.

## 6. Eigenmarken

**Hergeleitet (Lemma E).** Sei ω eine Stelle und P ein Blockpunkt. Es gelte pr_P ζ_ω(sa+tb) = g(s,t)·w mit w ∈ X_P ∖ 0 und einer binären Quadrik g = g₁s² + g₂st + g₃t² mit g₁ ≠ 0. Dann ist w gemeinsamer Eigenvektor, Tw = (g₂/g₁)w und Nw = (g₃/g₁)w. Die Marke von w ist das Wurzelpaar von g(β,1) = 0, also die Parameter der beiden Nullstellen von g im Rahmen ω.

Beweis. pr_P vertauscht mit T und N. Aus pr_P z = g₁w, pr_P Tz = g₂w und pr_P Nz = g₃w folgt g₁Tw = T pr_P z = pr_P Tz = g₂w, ebenso für N. ∎

**Hergeleitet (Rang-eins-Kriterium).** Ist ρ auf X_P injektiv und gilt ρ pr_P ζ_ω(v) = g(v)·u, so ist pr_P ζ_ω(v) = g(v)·ρ|_{X_P}^{−1}(u). ρ ist auf X_P injektiv, wenn P ∉ L₀, denn 𝒱_P ∩ ker ρ = {P⊗(0,x) : ℓ(P)x = 0}. Für P ∈ L₀ reicht dim ρ(X_P) = dim X_P.

**Hergeleitet (Marken im Teilfall).** Sei ω eine Stelle von T1. Nach Gegenlesung §8 ist ρ pr_R ζ_ω(v) = L_R(v)R²⊗h_ω und ρ pr_S ζ_ω(v) = L_S(v)S²⊗h_ω. Hier ist L_R die Lagrange-Quadrik mit den Nullstellen Q und S und L_R(a) ≠ 0, weil a ∉ {Q, S}. Ist ρ auf X_R injektiv, so liefert Lemma E an R_ω einen gemeinsamen Eigenvektor w_ω(R) mit Marke {σ^ω(Q_ω), σ₂}. Für R ∉ L₀ ist w_ω(R) = ζ_ω(R). Ebenso hat w_ω(S) an S_ω die Marke {σ^ω(Q_ω), σ₁}. Ist ρ auf X_Q injektiv, so ist X_Q = Fu_Q eindimensional. Wegen pr_Q ζ_ω(v) ∝ f(v)u_Q gilt dort Tu_Q = τu_Q und Nu_Q = ηu_Q, also die Marke {σ₁, σ₂}, wie bei k.

**Hergeleitet (Seitenregel).** Die Marke an R_ω enthält σ₂, aber nicht σ₁. Die Marke an S_ω enthält σ₁, aber nicht σ₂. Grund: σ^ω(Q_ω) ∉ {σ₁, σ₂} nach §4 und σ₁ ≠ σ₂.

**Hergeleitet (Lemma Z, 2×2-Starrheit).** Auf einem zweidimensionalen Block gilt: Sind T und N beide skalar, so haben alle gemeinsamen Eigenvektoren dieselbe Marke. Sonst gibt es höchstens zwei gemeinsame Eigengeraden, denn der nichtskalare der beiden Operatoren hat höchstens zwei Eigengeraden. Folglich gilt: Haben zwei unabhängige gemeinsame Eigenvektoren verschiedene Marken, so gibt es keinen dritten, der zu beiden unabhängig ist.

**Hergeleitet (Rechnung C).** Im expliziten Modell sind L_Q ∝ f, X_Q längs des Pfades eindimensional mit T = τ und N = η, die Zerlegung ζ_ω(v) = w_Q(v) + L_R(v)ζ_ω(R) + L_S(v)ζ_ω(S) + f(v)κ_ω und die beiden Marken an R und S nachgerechnet.

## 7. Satz 1: Dots §4-Lage ist unmöglich

**Hergeleitet.** Satz 1. In A₁₀ (Charakteristik 2, L = 17, j = 1, u_Ω = 8, D_op = Fk) gibt es keinen Fall mit (V1), (V2) und (V3). Für τ = 0 ist das Dots Ausschluss (Gegenlesung §8). Neu ist der Fall τ ≠ 0.

**Übernommen** (Dot §4, Gegenlesung §9): Unter (V1)–(V3) hat jeder Außenpunkt (R_ω oder S_ω) mindestens zwei markierende Stellen auf verschiedenen Geraden (Q13 mit S_η = 0). Das Budget 19 ≥ 3 + b + 2p ≥ 3 + 4 + 12 ist scharf. Also gibt es b = 4 Schnittpunkte und p = 6 Außenpunkte, jeder Außenblock hat Dimension genau 2, und jede der elf Geraden verbindet zwei Außenpunkte.

**Hergeleitet.** Beweis für τ ≠ 0. Sei P ein Außenpunkt. Zwei markierende Stellen auf verschiedenen Geraden liefern in ρ(X_P) die Vektoren P²⊗h_ω und P²⊗h_ω′. Sie sind unabhängig, weil n ↦ n^[2] auf projektiven Punkten injektiv ist. Also ist ρ(X_P) zweidimensional und ρ auf X_P injektiv, auch für P ∈ L₀. Nach §6 hat jede Stelle ω durch P dort einen gemeinsamen Eigenvektor w_ω(P) mit der Marke aus §6. Für verschiedene Stellen durch P sind diese Vektoren paarweise unabhängig, denn ihre ρ-Bilder sind es.

**Hergeleitet.** Nenne P gemischt, wenn P = R_ω für eine Stelle und P = S_ω′ für eine andere ist. Nach der Seitenregel haben w_ω(P) und w_ω′(P) dann verschiedene Marken. Nach Lemma Z gibt es keine dritte Stelle durch P. Gemischte Punkte haben also Grad 2 im Graphen der Außenpunkte mit den elf Geraden als Kanten. Jeder andere Punkt ist rein: R-Punkt (stets R_ω) oder S-Punkt. Eine Kante hat ein R-Ende und ein S-Ende. Kanten ohne gemischten Endpunkt verbinden daher einen R-Punkt mit einem S-Punkt.

**Hergeleitet.** Zählung bei p = 6 mit m gemischten Punkten: Kanten zwischen reinen Punkten bilden einen bipartiten Graphen auf 6 − m Punkten, also höchstens ⌊(6−m)²/4⌋. Kanten an gemischten Punkten sind höchstens 2m. Für m = 0, …, 4 ergibt das 9, 8, 8, 8, 9. Für m = 5 und m = 6 begrenzt die Gradsumme die Zahl auf ⌊(10+5)/2⌋ = 7 bzw. 6. Höchstens 9 Kanten, aber es sind 11. Widerspruch. ∎

**Hergeleitet (Rechnung A).** Die erschöpfende Suche über alle Graphen auf p Punkten gibt als Höchstzahl 5, 7, 9 für p = 4, 5, 6. Eine zweite Suche über explizite Orientierungen bestätigt 5 und 7.

**Hergeleitet (Rechnung B).** In Dots F4-Konfiguration haben die sechs Außenpunkte die Grade 4, 4, 4, 4, 3, 3. Alle Punkte sind also rein, und der Graph müsste bipartit sein. Er enthält aber das Dreieck aus den Kanten (0,1), (1,2), (0,2). Das Beispiel erfüllt die Inzidenzen und den Kubikrang, aber keine Markenzuordnung. Das widerspricht Dots Negativkontrolle nicht: Diese prüft nur das Inzidenzgerüst, das Hindernis liegt in den Operatoren.

**Hergeleitet (Reichweite).** Der Beweis braucht von (V2) genau dies: (i) b ≥ 4 und 11 ≤ C(p,2), damit das Budget p = 6 und Außenblöcke der Dimension 2 erzwingt; (ii) dass jede Stelle durch einen Außenpunkt eine Teilfallstelle ist, damit sie eine Seite hat. Die Matchingstruktur, die Marken an Q_ω und Q4 werden nicht benutzt.

## 8. Abbruch: erste nicht ableitbare Implikation

**Offen.** Der Auftrag fasst den Teilfall von Schritt 1 stellenweise: Er gilt für nichtinzidente Stellen und lässt inzidente zu. Um Satz 1 anzuwenden, braucht man zuerst

    I₁: Im Teilfall T1 ist jede der elf Stellen nichtinzident.

Diese Implikation kann ich nicht ableiten. Die Eingänge sagen über gemischte Lagen nichts: Dot §§2–3 betrifft nur nichtinzidente Stellen, Astra §7 nur die volle Geradenlage, und Q13 verlangt nur zwei markierende Geraden je Block. Ohne I₁ fallen (i) und (ii) aus §7 weg. Eine inzidente Stelle muss E nicht in einem Blockpunkt schneiden, also gilt b ≥ 4 nicht mehr. Das Budget ist nicht mehr scharf, und Außenblöcke können größer sein. Eine inzidente Stelle hat an einem Außenpunkt keine Seite: Ihre drei Marken {y,z}, {x,z}, {x,y} sind frei.

**Hergeleitet (Gegenmodell, Rechnung C).** Über GF(2⁸) mit ℓ = X₀ und F₂ = (X₁², X₁X₂, X₂²). Die Defektgerade E liegt auf der Quartik, n_E = (t²+t³, t², 1). Darauf liegen drei Punkte P₁, P₂, P₃ mit dem Defekt k. σ₁, σ₂ sind zufällig verschieden, τ = σ₁ + σ₂, η = σ₁σ₂. Eine nichtinzidente Stelle ω liegt auf einer Geraden der Quartikfamilie mit Q = L_ω ∩ E, zufälligen R, S auf L_ω und dem Rahmen aus §4. Den Koeffizienten s_ω ≠ 0 habe ich so gewählt, dass der H-Teil von u_Q parallel zu h_ω′ ist. Dabei ist ω′ die inzidente Stelle auf der Geraden durch Q und (0:0:1). Diese erfüllt D = 0 wegen n₂ = 0. ω′ hat den Träger {Q, X₁, X₂} auf ihrer Geraden, mit X₁, X₂ an den Parametern σ₁, σ₂ ihres Rahmens. Nachgerechnet ist:

- z, Tz, Nz beider Stellen liegen in 𝒱, und k ∈ 𝒱 ∩ ker π₀ hat drei Nichtnullblöcke;
- die Zerlegung des Pfades von ω über Q, R, S und die Defektblöcke, mit X_Q = Fu_Q, T = τ und N = η auf X_Q;
- die Marken an R und S aus §6;
- ζ_ω′(Q) ist proportional zu u_Q. Die Marke von ω′ an Q ist {σ₁, σ₂}, verträglich mit T = τ und N = η auf X_Q. Damit hat Q zwei markierende Geraden, wie Q13 es verlangt;
- die Θ-Klassen von ω und ω′ sind modulo 𝒱 unabhängig.

Das Modell erfüllt also alle Bedingungen, die in §§3–6 benutzt sind, und an Q auch Q13, mit einer inzidenten Stelle neben einer Teilfallstelle.

**Hergeleitet.** Welche Brent-Bedingung das Modell nicht erfüllt: die Y-Zerlegung aus AF §3.3 Nr. 2, also 𝒱 = ⊕X_P mit Σ d_P = 19 und Blockoperatoren (24) für alle elf Stellen. Das Modell hat nur zwei Stellen und Blöcke an acht Punkten. Insbesondere verletzt es Q13 an R, S, X₁ und X₂, wo je nur eine Gerade markiert. Ebenso fehlt AF §3.3 Nr. 1: Θ-Basis aus elf Klassen, also Kubikrang 10. Das Modell zeigt nur, dass die lokalen Bedingungen I₁ nicht erzwingen. Es ist kein Brent-Verfahren und kein Beleg dafür, dass ein Fall mit inzidenten Stellen existiert.

**Hergeleitet.** Nach der Abbruchregel höre ich hier auf. Die Schritte 2 (a)–(c) und 3 habe ich nicht begonnen.

## 9. Gescheiterter Ansatz: Rangverlust in Q4 aus den Wurzelwerten

**Hergeleitet.** Ziel war wie im Auftrag: R_ω, S_ω in jedem Rahmen einsetzen und in Q4 einen Rangverlust finden. Das scheitert aus einem strukturellen Grund. Q4 ist eine Bedingung an die Ω-Daten (n_ω und ℜ aus den Paaren). Die Drehung M aus §5 ist konstant und invertierbar, also ändert sie ℜ und Q4 nicht. Für jede Ω-Datenlage gibt es auf jeder Rohgeraden die Punkte mit den Parametern σ₁ und σ₂. Die Wurzelbedingung ist auf Ω-Ebene also leer. Ihr Inhalt liegt allein darin, dass diese Punkte Blockpunkte mit eindimensionalem Rang-eins-Anteil sind, also in den Y-Daten. Ein Rangverlust in Q4 kann deshalb erst nach einer Kopplung mit den Blöcken entstehen, etwa über die Blockform von ℜ in §5. Q4 folgt zudem aus der Θ-Basis, ein Rangverlust in Q4 wäre also eine Verletzung der Θ-Basis. Den Weg über die Blockform von ℜ habe ich nicht weiter verfolgt, weil Satz 1 die scharfe Lage schon über die Operatoren schließt und die Blöcke an R_ω, S_ω im allgemeinen Teilfall nicht kontrolliert sind. Nach dem Auftrag gehört dieser Ansatz in diesen Bericht; unter `versuche/` lege ich nichts ab, da der Auftrag Änderungen an anderen Dateien ausschließt.

## 10. Was offen bleibt

**Offen.** I₁ aus §8, also gemischte Lagen aus nichtinzidenten Teilfallstellen und inzidenten Stellen.

**Offen.** Unter I₁ eine doppelt belegte Gerade L₀ mit zwei nichtinzidenten Stellen. Astra Regel 2 schließt Doppelungen nur für L ≠ L₀ aus. Satz 1 setzt mit Dot paarweise verschiedene Geraden voraus. Mit nur zehn verschiedenen Geraden trägt die Zählung aus §7 bei p = 6 weiter (9 < 10). Den Fall p = 5 und Stellen gleicher Geraden mit verschiedenen Trägerpaaren habe ich nicht vollständig behandelt.

**Offen.** Schritt 2 (a)–(c) und Schritt 3 (nicht begonnen). Für Schritt 2 (a) bleibt Lemma E nutzbar, solange ein Blockanteil Rang eins hat. Bei Rohgeraden mit mehr als drei aktiven Punkten trifft das an einzelnen Punkten nicht mehr zu.

**Offen.** Die Eingänge Q12, Q13, Q0, D_op = Fk und A_n z_ω ∈ D_op (GO, Astra §7.5) habe ich nicht gegengelesen. Satz 1 hängt von Q13 und S_η = 0 ab.

## 11. Übertragung auf A₁₁

**Hergeleitet (ohne Arbeit an A₁₁).** Auf A₁₁ (m = 11, j = 2) übertragen sich wörtlich das Eigenmarken-Lemma, das Rang-eins-Kriterium (dort hat 𝒱_P ∩ ker ρ die Dimension 2 − rk(ℓ_j(P))_j), die 2×2-Starrheit und die Bemerkung aus §9, dass eine konstante Drehung der Paarkoordinaten Q4 nicht ändert. In Charakteristik ≠ 2 kommen nur Vorzeichen hinzu (Φ_β = β² − βT + N). Anders wird fast alles, was j = 1 benutzt. Bei j = 2 kann h_ω = 0 sein (AF §2.1), es gibt zwei Ergänzungsformen statt einer Geraden L₀, und bei u = 8 ist dim D_op = 2 (GO §1.1). Es gibt also keinen einzelnen Defektvektor mit Tk = τk. An die Stelle von f tritt eine binäre Quadrik mit Werten in den Endomorphismen eines zweidimensionalen Defektraums, und die Wurzelwerte werden verallgemeinerte Eigenwerte. Lemma D hängt an der einen gemischten Relation. Bei zwei gemischten Relationen wird daraus die binäre Teilbarkeit aus AF §6.3 auf E, mit mehr Platz im Dreipunktraum. Das Budget aus §7 (19 = 3 + 4 + 12) entfällt: A₁₁ hat 21 Blockdimensionen und zwölf Stellen. Ob dort eine Zählung wie in §7 greift, habe ich nicht untersucht.

## 12. Rechnung

**Hergeleitet (Rechnung).** Das Skript im Anhang (Python 3, ohne Zusatzpakete, GF(2⁸) mit x⁸+x⁴+x³+x+1) gibt mit Saat 7 aus:

```
A max edges with label rule: {4: 5, 5: 7, 6: 9}
A same by explicit orientations: {4: 5, 5: 7}
B Dot F4: edges [(0, 1), (2, 3), (0, 2), (3, 4), (1, 5), (1, 2), (0, 4), (3, 5), (0, 3), (1, 4), (2, 5)] degrees [4, 4, 4, 4, 3, 3] label rule satisfiable: False
C dim span V_P = 19
C E off quartic D(n_E)=0: total dim of k-spaces over 30 random lines = 0
C E on quartic: k exists for a random point triple: True
C k found: pi_0 k = 0, three nonzero blocks: True
C station omega: z, Tz, Nz in V; Theta class independent: True
C kappa_omega in V_Q (outside part sits over Q): True
C L_Q is proportional to f (roots of f = parameters of R,S): True
C X_Q one-dimensional along the path: True
C on X_Q: T = tau, N = eta: True
C path decomposes over Q,R,S and the defect blocks: True
C label at R = {sigma_Q, sigma_2}: True
C label at S = {sigma_Q, sigma_1}: True
C partner: zeta'(Q) proportional to u_Q: True
C partner label at Q = {sigma_1, sigma_2} (T = tau, N = eta): True
C partner path coefficients in V: True
C Theta classes of omega, omega' independent mod V: True
C s_omega != 0: True
```

Mit den Saaten 1 bis 5 sind alle Teilprüfungen von C ebenfalls erfüllt. A und B sind erschöpfend, C prüft ein explizites Modell. Die Rechnungen ersetzen keinen Beweisschritt. C ist kein Brent-Verfahren (§8).

## Anhang – Kontrollskript

```python
"""Control computations for opus-a10-dreipunkt-q4.md (char 2, GF(2^8)).
A: eigenvalue-label count on outer points (graph part, exhaustive).
B: Dot's F4 configuration against the label rule.
C: explicit local model of the subcase (one nonincident station, one incident
   partner at Q) with all local identities checked.  Not a Brent decomposition."""
import itertools, random, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)

# ---------- A. graphs on p outer points ----------
def valid(p, edges):
    deg = [0] * p
    for u, v in edges:
        deg[u] += 1; deg[v] += 1
    hi = [v for v in range(p) if deg[v] >= 3]
    col = {}
    for s in hi:                      # induced subgraph on deg>=3 must be bipartite
        if s in col:
            continue
        col[s] = 0; st = [s]
        while st:
            x = st.pop()
            for u, v in edges:
                for a, b in ((u, v), (v, u)):
                    if a == x and b in hi:
                        if b not in col:
                            col[b] = 1 - col[x]; st.append(b)
                        elif col[b] == col[x]:
                            return False
    return True

def max_valid(p):
    allE = list(itertools.combinations(range(p), 2))
    best = 0
    for mask in range(1 << len(allE)):
        E = [allE[i] for i in range(len(allE)) if mask >> i & 1]
        if len(E) > best and valid(p, E):
            best = len(E)
    return best

def max_by_orientation(p):
    """Independent check: maximise over explicit orientations (R-end, S-end)."""
    allE = list(itertools.combinations(range(p), 2))
    best = 0
    for mask in range(1 << len(allE)):
        E = [allE[i] for i in range(len(allE)) if mask >> i & 1]
        if len(E) <= best:
            continue
        for o in range(1 << len(E)):
            role = [set() for _ in range(p)]
            deg = [0] * p
            for i, (u, v) in enumerate(E):
                r, s = (u, v) if o >> i & 1 else (v, u)
                role[r].add('R'); role[s].add('S'); deg[u] += 1; deg[v] += 1
            if all(len(role[x]) < 2 or deg[x] <= 2 for x in range(p)):
                best = len(E); break
    return best

print("A max edges with label rule:", {p: max_valid(p) for p in (4, 5, 6)})
print("A same by explicit orientations:", {p: max_by_orientation(p) for p in (4, 5)})

# ---------- GF(2^8) ----------
POLY = 0x11B
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        if a & 0x100: a ^= POLY
        b >>= 1
    return r
def pw(a, e):
    r = 1
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r
def inv(a):
    assert a
    return pw(a, 254)
def sqrt(a):
    return pw(a, 128)
def dot(u, v):
    s = 0
    for x, y in zip(u, v): s ^= mul(x, y)
    return s
def add(u, v): return [x ^ y for x, y in zip(u, v)]
def scal(c, v): return [mul(c, x) for x in v]
def sq(v): return [mul(x, x) for x in v]
def cross(a, b):
    return [mul(a[1], b[2]) ^ mul(a[2], b[1]), mul(a[2], b[0]) ^ mul(a[0], b[2]),
            mul(a[0], b[1]) ^ mul(a[1], b[0])]
def tens(*vs):
    out = [1]
    for v in vs: out = [mul(x, y) for x in out for y in v]
    return out
def rref(rows, n):
    m = [list(r) for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]
        f = inv(m[r][c]); m[r] = [mul(f, x) for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                g = m[i][c]; m[i] = [x ^ mul(g, y) for x, y in zip(m[i], m[r])]
        piv.append(c); r += 1
    return m[:r], piv
def rank(rows):
    return len(rref(rows, len(rows[0]))[0]) if rows else 0
def nullspace(rows, n):
    m, piv = rref(rows, n)
    out = []
    for f in [c for c in range(n) if c not in piv]:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = m[i][f]
        out.append(v)
    return out

# ---------- B. Dot's F4 configuration ----------
# F4 = {0,1,w,w+1} inside GF(256): w = root of w^2+w+1 (w = g^85).
g = 3
w = pw(g, 85); assert mul(w, w) ^ w ^ 1 == 0
X = [0, 1, w]; Yv = [0, 1, w ^ 1]
pts = [(X[i], Yv[j]) for i in range(3) for j in range(3) if i != j]
normals = [(1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, w), (1, 1, w ^ 1), (1, w, 1), (1, w, w),
           (1, w, 0), (1, w ^ 1, w ^ 1), (1, w ^ 1, w), (1, w ^ 1, 1)]
edges = []
for n in normals:
    on = [k for k, (x, y) in enumerate(pts) if mul(n[0], x) ^ mul(n[1], y) ^ n[2] == 0]
    assert len(on) == 2, (n, on)
    edges.append(tuple(on))
deg = [sum(k in e for e in edges) for k in range(6)]
print("B Dot F4: edges", edges, "degrees", deg, "label rule satisfiable:", valid(6, edges))

# ---------- C. explicit local model ----------
# Relation data as in AF 6.2: ell = X0, F2 = (X1^2, X1 X2, X2^2) in the Frobenius basis.
def F2(P): return [mul(P[1], P[1]), mul(P[1], P[2]), mul(P[2], P[2])]
def ell(P): return P[0]
def Dq(n):  # AF (31) for this F2: n2[n2(n0+n1)^2 + n1^3]
    return mul(n[2], mul(n[2], mul(n[0] ^ n[1], n[0] ^ n[1])) ^ pw(n[1], 3))
def in_VP(vec, P):
    """vec in A(x)W, check vec = P(x)(P(x)h, x) with P^[2].h = 0, F2(P).h = ell(P) x."""
    c = next(i for i in range(3) if P[i])
    wv = scal(inv(P[c]), vec[10 * c:10 * c + 10])
    if tens(P, wv) != vec: return False
    hc = next(i for i in range(3) if P[i])
    h = scal(inv(P[hc]), wv[3 * hc:3 * hc + 3])
    if tens(P, h) != wv[:9]: return False
    return dot(sq(P), h) == 0 and dot(F2(P), h) == mul(ell(P), wv[9])
def vp_basis(P):
    sols = nullspace([sq(P) + [0], F2(P) + [ell(P)]], 4)
    return [tens(P, tens(P, s[:3]) + [s[3]]) for s in sols]
def norm(P):
    return scal(inv(P[0]), P) if P[0] else None

# V = span of all V_P (AF (21)); expect dim 19
Vrows = []
for _ in range(80):
    Vrows += vp_basis([1, random.randrange(256), random.randrange(256)])
Vb, _ = rref(Vrows, 30)
print("C dim span V_P =", len(Vb))

# defect line E (not L0) and three points with a nonzero k in ker pi_0
def k_dim(nE_, pts3):
    gens_ = [b for P in pts3 for b in vp_basis(P)]
    return len(nullspace([[b_[i] for b_ in gens_] for i in range(10)], len(gens_))), gens_
# random E off the quartic: no k on any of many point triples
bad = 0
for _ in range(30):
    nr = [random.randrange(1, 256) for _ in range(3)]
    if Dq(nr) == 0: continue
    Ebr = nullspace([nr], 3)
    ptsr = [p for p in (norm(add(Ebr[0], scal(c, Ebr[1]))) for c in random.sample(range(1, 256), 12)) if p][:3]
    bad += k_dim(nr, ptsr)[0]
print("C E off quartic D(n_E)=0: total dim of k-spaces over 30 random lines =", bad)
found = None
for attempt in range(50):
    tE = random.randrange(2, 256)
    nE = [pw(tE, 2) ^ pw(tE, 3), pw(tE, 2), 1]
    Eb = nullspace([nE], 3)
    def Ept(c): return norm(add(Eb[0], scal(c, Eb[1])))
    hE = sq(nE)
    cand = [P for P in (Ept(c) for c in range(1, 256)) if P]
    P1, P2, P3 = random.sample(cand, 3)
    d, gens = k_dim(nE, (P1, P2, P3))
    if d == 1:
        ns = nullspace([[b[i] for b in gens] for i in range(10)], len(gens))
        found = (P3, gens, ns[0]); break
print("C E on quartic: k exists for a random point triple:", found is not None)
P3, gens, cf = found
k = [0] * 30
for c, b in zip(cf, gens): k = add(k, scal(c, b))
kP = []
for P in (P1, P2, P3):
    comp = [0] * 30
    for c, b in zip(cf, gens):
        if b in vp_basis(P): comp = add(comp, scal(c, b))
    kP.append(comp)
assert add(add(kP[0], kP[1]), kP[2]) == k and k[:10] == [0] * 10
assert all(in_VP(x, P) for x, P in zip(kP, (P1, P2, P3)))
print("C k found: pi_0 k = 0, three nonzero blocks:", all(any(x) for x in kP))

# station omega: a line of the AF 6.2 family n(t) = (t^2+t^3, t^2, 1), D(n)=0
while True:
    t = random.randrange(2, 256)
    n = [pw(t, 2) ^ pw(t, 3), pw(t, 2), 1]
    assert Dq(n) == 0
    if all(dot(n, P) for P in (P1, P2, P3)):
        break
Q = norm(cross(n, nE))
assert Q and Q not in (P1, P2, P3)
Lb = nullspace([n], 3)
def Lpt(c): return norm(add(Lb[0], scal(c, Lb[1])))
s1, s2 = random.sample(range(1, 256), 2)
tau, eta = s1 ^ s2, mul(s1, s2)
while True:
    R, S, a = (Lpt(c) for c in random.sample(range(1, 256), 3))
    if R and S and a and len({tuple(R), tuple(S), tuple(a), tuple(Q)}) == 4:
        break
# frame: b with sigma_1 a + b ~ R, sigma_2 a + b ~ S
bp = next(v for v in (Lb[0], Lb[1]) if rank([a, v]) == 2)
def coords(P):  # P = x a + y bp
    sol = nullspace([[a[i], bp[i], P[i]] for i in range(3)], 3)[0]
    return mul(sol[0], inv(sol[2])), mul(sol[1], inv(sol[2]))
(aR, bR), (aS, bS) = coords(R), coords(S)
c2 = mul(tau, inv(mul(aR, inv(bR)) ^ mul(aS, inv(bS))))
c1 = s1 ^ mul(c2, mul(aR, inv(bR)))
b = add(scal(c1, a), scal(c2, bp))
assert rank([add(scal(s1, a), b), R]) == 1 and rank([add(scal(s2, a), b), S]) == 1
h = sq(n)
# G from the binary relation F2(sa+tb).h = ell(sa+tb) G(sa+tb), G linear: G(a)=x, G(b)=y
def quad(vecfun):  # binary quadric coefficients (s^2, st, t^2) of a scalar quadratic map
    c0 = vecfun(a); c2_ = vecfun(b); c11 = vecfun(add(a, b)) ^ c0 ^ c2_
    return c0, c11, c2_
Fq = quad(lambda v: dot(F2(v), h))
la, lb = ell(a), ell(b)
xy = nullspace([[la, 0, Fq[0]], [lb, la, Fq[1]], [0, lb, Fq[2]]], 3)
assert len(xy) == 1 and xy[0][2]
xg, yg = mul(xy[0][0], inv(xy[0][2])), mul(xy[0][1], inv(xy[0][2]))
def G(v):  # v = s a + t b
    sol = nullspace([[a[i], b[i], v[i]] for i in range(3)], 3)[0]
    s_, t_ = mul(sol[0], inv(sol[2])), mul(sol[1], inv(sol[2]))
    return mul(s_, xg) ^ mul(t_, yg)
def zeta(v): return tens(v, tens(v, h) + [G(v)])
z, Nz = zeta(a), zeta(b)
Tz = add(add(zeta(add(a, b)), z), Nz)
assert all(rank(Vb + [x]) == 19 for x in (z, Tz, Nz))
print("C station omega: z, Tz, Nz in V; Theta class independent:", rank(Vb + [tens(b, tens(a, h) + [xg])]) == 20)

# kappa = sum k_P / n(P): lies in Q (x) W and in V_Q
kap = [0] * 30
for x, P in zip(kP, (P1, P2, P3)): kap = add(kap, scal(inv(dot(n, P)), x))
assert in_VP(kap, Q) and any(kap)
print("C kappa_omega in V_Q (outside part sits over Q):", True)

# Lagrange interpolation at Q,R,S in the (s,t) frame, f = s^2 + tau s t + eta t^2
def st(P):
    sol = nullspace([[a[i], b[i], P[i]] for i in range(3)], 3)[0]
    return mul(sol[0], inv(sol[2])), mul(sol[1], inv(sol[2]))
par = {nm: st(P) for nm, P in (("Q", Q), ("R", R), ("S", S))}
def lin(p): return (p[1], p[0])  # linear form t0 s + s0 t vanishing at (s0:t0) in char 2
def qmul(l1, l2): return (mul(l1[0], l2[0]), mul(l1[0], l2[1]) ^ mul(l1[1], l2[0]), mul(l1[1], l2[1]))
def qev(qf, p): return mul(qf[0], mul(p[0], p[0])) ^ mul(qf[1], mul(p[0], p[1])) ^ mul(qf[2], mul(p[1], p[1]))
Lag = {}
for nm, o1, o2 in (("Q", "R", "S"), ("R", "Q", "S"), ("S", "Q", "R")):
    qf = qmul(lin(par[o1]), lin(par[o2])); c = inv(qev(qf, par[nm]))
    Lag[nm] = tuple(mul(c, x) for x in qf)
f = (1, tau, eta)
mu = Lag["Q"][0]
assert all(mul(mu, fi) == li for fi, li in zip(f, Lag["Q"]))
print("C L_Q is proportional to f (roots of f = parameters of R,S):", True)

# outside coefficient s_omega free; choose it so that an incident partner through Q exists
# partner line: through Q and (0,0,1) (n2 = 0, hence D(n') = 0)
n2_ = cross(Q, [0, 0, 1]); hp = sq(n2_)
assert Dq(n2_) == 0
# H-part of kappa is cQ * Q(x)Q(x)hE
idx = next(i for i in range(27) if tens(Q, Q, hE)[i])
cQ = mul(kap[(idx // 9) * 10 + idx % 9], inv(tens(Q, Q, hE)[idx]))
assert tens(Q, Q, scal(cQ, hE)) == [kap[i * 10 + j] for i in range(3) for j in range(9)]
# need mu*h + s*cQ*hE ~ hp
sol = nullspace([[h[i], hE[i], hp[i]] for i in range(3)], 3)
assert len(sol) == 1 and all(sol[0])
s_om = mul(mul(sol[0][1], inv(sol[0][0])), mul(mu, inv(cQ)))
def comp_Q(v):  # w_Q(v) = L_Q(v) zeta(Q) + f(v) s kappa   (char 2)
    p = st(v)
    return add(scal(qev(Lag["Q"], p), zeta(Q)), scal(mul(qev(f, p), s_om), kap))
uQ = comp_Q(a)
assert in_VP(uQ, Q) and any(uQ)
vals = [comp_Q(v) for v in (a, b, add(a, b), add(a, scal(5, b)))]
print("C X_Q one-dimensional along the path:", rank(vals) == 1)
zQ, NzQ = comp_Q(a), comp_Q(b)
TzQ = add(add(comp_Q(add(a, b)), zQ), NzQ)
print("C on X_Q: T = tau, N = eta:", TzQ == scal(tau, zQ) and NzQ == scal(eta, zQ))
# full decomposition: zeta(v) = w_Q + L_R zeta(R) + L_S zeta(S) + f s kappa
for v in (a, b, add(a, scal(7, b))):
    p = st(v)
    rhs = add(add(comp_Q(v), scal(qev(Lag["R"], p), zeta(R))), scal(qev(Lag["S"], p), zeta(S)))
    rhs = add(rhs, scal(mul(qev(f, p), s_om), kap))
    assert rhs == zeta(v)
print("C path decomposes over Q,R,S and the defect blocks:", True)
# labels at R and S: T, N eigenvalues = sum, product of the other two parameters
def label(nm):
    l = Lag[nm]
    return mul(l[1], inv(l[0])), mul(l[2], inv(l[0]))
sig = {nm: mul(par[nm][0], inv(par[nm][1])) for nm in par}  # parameter s/t
assert sig["R"] == s1 and sig["S"] == s2
print("C label at R = {sigma_Q, sigma_2}:", label("R") == (sig["Q"] ^ s2, mul(sig["Q"], s2)))
print("C label at S = {sigma_Q, sigma_1}:", label("S") == (sig["Q"] ^ s1, mul(sig["Q"], s1)))

# incident partner omega' on line n2_: support {Q, X1, X2}, frame with params sigma_1, sigma_2 at X1, X2
Lb2 = nullspace([n2_], 3)
def Lpt2(c): return norm(add(Lb2[0], scal(c, Lb2[1])))
while True:
    X1, X2, a2 = (Lpt2(c) for c in random.sample(range(1, 256), 3))
    if X1 and X2 and a2 and len({tuple(X1), tuple(X2), tuple(a2), tuple(Q)}) == 4:
        break
bp2 = next(v for v in (Lb2[0], Lb2[1]) if rank([a2, v]) == 2)
def coords2(P):
    sl = nullspace([[a2[i], bp2[i], P[i]] for i in range(3)], 3)[0]
    return mul(sl[0], inv(sl[2])), mul(sl[1], inv(sl[2]))
(x1a, x1b), (x2a, x2b) = coords2(X1), coords2(X2)
d2 = mul(tau, inv(mul(x1a, inv(x1b)) ^ mul(x2a, inv(x2b))))
d1 = s1 ^ mul(d2, mul(x1a, inv(x1b)))
b2 = add(scal(d1, a2), scal(d2, bp2))
def quad2(fn):
    c0 = fn(a2); cc = fn(b2); return c0, fn(add(a2, b2)) ^ c0 ^ cc, cc
Fq2 = quad2(lambda v: dot(F2(v), hp))
xy2 = nullspace([[ell(a2), 0, Fq2[0]], [ell(b2), ell(a2), Fq2[1]], [0, ell(b2), Fq2[2]]], 3)
assert len(xy2) == 1 and xy2[0][2]
x2g, y2g = mul(xy2[0][0], inv(xy2[0][2])), mul(xy2[0][1], inv(xy2[0][2]))
def st2(v):
    sl = nullspace([[a2[i], b2[i], v[i]] for i in range(3)], 3)[0]
    return mul(sl[0], inv(sl[2])), mul(sl[1], inv(sl[2]))
def zeta2(v):
    p = st2(v); return tens(v, tens(v, hp) + [mul(p[0], x2g) ^ mul(p[1], y2g)])
print("C partner: zeta'(Q) proportional to u_Q:", rank([zeta2(Q), uQ]) == 1)
p2 = {nm: st2(P) for nm, P in (("Q", Q), ("X1", X1), ("X2", X2))}
qf = qmul(lin(p2["X1"]), lin(p2["X2"]))
print("C partner label at Q = {sigma_1, sigma_2} (T = tau, N = eta):",
      (mul(qf[1], inv(qf[0])), mul(qf[2], inv(qf[0]))) == (tau, eta))
z2, Nz2 = zeta2(a2), zeta2(b2); Tz2 = add(add(zeta2(add(a2, b2)), z2), Nz2)
print("C partner path coefficients in V:",
      all(rank(Vb + [x]) == 19 for x in (z2, Tz2, Nz2)))
th1 = tens(b, tens(a, h) + [xg]); th2 = tens(b2, tens(a2, hp) + [x2g])
print("C Theta classes of omega, omega' independent mod V:", rank(Vb + [th1, th2]) == 21)
print("C s_omega != 0:", s_om != 0)
```
