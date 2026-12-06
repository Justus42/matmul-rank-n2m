Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu ChatGPTs Arbeit über A₁₀ bei 2 ≠ 0

**hergeleitet (Prosa)** — Ergebnis vorweg: Die drei neuen Schritte tragen. Das sind die Kernidentität (4), die Paar-Rang-Gleichheit (9) und das Spektralbudget (13) bis (15). Es bleiben genau die Zweige (u_Ω, dim D) = (8, 1) und (9, 0). Auch die Filter (16), (17), (19), (20), die beiden Übertragungsurteile und die Exaktheit des Chartproblems tragen. Ich habe keine Stelle gefunden, an der ein Ergebnis zu ändern wäre.

**hergeleitet (Prosa)** — Drei Zusätze aus dieser Gegenlesung:

1. Die generische Wahl von X₀ in (4) ist entbehrlich. Die Spaltenunabhängigkeit von R modulo X₀ gilt in der gegebenen Karte von selbst (§1.2).
2. Trägt z_ω auf genau drei Y-Blöcken, so sind die Blockanteile gemeinsame Eigenvektoren von T_P und N_P, und die Y-Steigungen sind durch die Lage der drei Punkte im Ω-Rahmen festgelegt (Dreipunkt-Lemma, §4.3).
3. Daraus ergibt sich ein Pilot-Chart ohne Block-, Operator- und Spektralvariablen. Sein algebraischer Teil hat 69 Koordinaten, nach Eichung 54 (§6.3).

| Kontrollpunkt | Urteil | Anmerkung |
|---|---|---|
| 1: Kernidentität (4) | trägt | Generische Wahl von X₀ unnötig; genaue Bedingung ist X₀ ∤ κ, und die gilt immer. |
| 2: Paar-Rang (5) bis (9) | trägt | Vorzeichen stimmen mit AF (10), (18) überein; (4) ist der einzige profilabhängige Eingang. |
| 3: Spektralbudget (10) bis (15) | trägt | Gleichheit in (13), direkte Summe, m_β ≥ 3δ_β und Tabelle nachgerechnet. |
| 4: Filter (16), (17), (19), (20) | trägt | Dreipunkt-Zählung gilt in jedem Zweig; die Lage auf L_ω braucht D = 0 oder s_ω = 0. |
| 5: Übertragungsurteile §2.6, §2.7 | trägt | Die Faktorisierung über π₀ existiert genau dann, wenn G eine Rahmenrelation ist. |
| 6: Chartproblem §4.1, §4.2 | trägt | Exakt im angegebenen Sinn; 18 Eichparameter bleiben ungenutzt; Pilot-Chart in §6.3. |
| 7: Skript | läuft | Ausgabe zeichengleich zur abgedruckten; Profilzahlen unabhängig nachgezählt. |

## 0. Lesestand und Grenzen

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Stand `ab6a48f3ce487bc4cead2a843c0080eb0cf1e4c0`. Gelesen nach Auftrag `erkundung/char2-allgemein/claude/auftrag-fable-gegenlesung-a10.md`:

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md`, ganz (der Gegenstand; Gleichungsnummern ohne Zusatz meinen diese Datei)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §0 bis §4, §8, Anhang A (AF)
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0 (RP)
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` (FI)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md` §0 bis §4 (FG)

**offen** — Nicht geöffnet: die gesperrten Dateien, `versuche/`, der Querschnitt FQ und die Quellen C29 bis C36. Den Verweis des Gegenstands auf FQ §3.3 kann ich deshalb nicht bestätigen. Weil `versuche/` nach dem Auftrag nicht zu lesen war, weiß ich nicht, ob der Pilot-Vorschlag in §6.3 einen dort abgelegten Ansatz berührt. Der Gegenstand nennt in seinem Lesestand einen Vermerk `V-Q2-kleinstfall-strassen-bloecke.md`; nur der Titel ist mir bekannt.

**übernommen (Quelle)** — Als gegeben verwendet und nicht neu hergeleitet: die Profilzahlen aus RP §0 und AF (2), die Präsentation AF (6), die binäre Gleichung AF (13), die Blockzerlegung und Blocktreue aus AF §3.2, die Umkehrung AF §3.3, die Spannbedingung AF (26) und K35a aus RP §0. Die Herleitungen in AF §1.1, §3.2 und §3.3 habe ich mitgelesen und dabei kein Hindernis gesehen. Sie sind aber nicht Gegenstand dieser Gegenlesung.

**hergeleitet (Prosa)** — Rechnungen: drei Blöcke, jeder unter einer Sekunde, jedes Skript einmal gelaufen (Anhänge A bis C). Kein Lean, keine Fremdmodelle, keine Subagenten. Aus dem Projektgedächtnis wurde nichts eingeblendet.

## 1. Kontrollpunkt 1 — Kernidentität (4)

### 1.1 Nachrechnung des Arguments

**hergeleitet (Prosa)** — Die Inklusion J ⊆ S⁽¹⁾ folgt aus S = JP₁. Für die Umkehrung sei f ∈ S⁽¹⁾, und Q, Q_i ∈ 𝓜₂ seien Vertreter von f und a_i f. Dann wird X_iQ − X₀Q_i ∈ 𝓜₃ zu null ausgewertet, liegt also nach AF (6) in P₁𝓡. Das ist die Gleichung X_iQ − X₀Q_i = RL_i mit L_i ∈ (𝒫₁)².

**hergeleitet (Prosa)** — Grade der gemischten Komponenten: Q hat drei H-Einträge vom Grad zwei und einen G₀-Eintrag vom Grad eins. Die Spalten von R haben dieselbe Gestalt (F_i; −ℓ_i). Also liegen X_iQ, X₀Q_i und RL_i in 𝓜₃, und Rc liegt für konstantes c in 𝓜₂. Ist Q − Rc komponentenweise durch X₀ teilbar, so hat der Quotient H-Einträge vom Grad eins und einen konstanten G₀-Eintrag. Er liegt in 𝓜₁. Das stimmt.

**hergeleitet (Prosa)** — Schluss auf L̄_i = X_ic: Modulo X₀ gilt X_iQ̄ = R̄L̄_i in A = F[X₁,X₂]. Kreuzmultiplikation gibt R̄(X₂L̄₁ − X₁L̄₂) = 0. Hat R̄ Rang zwei über Frac(A), so folgt X₂L̄₁ = X₁L̄₂. Die Einträge von L̄_i sind Linearformen in X₁, X₂. Aus X₁ | X₂L̄₁ folgt X₁ | L̄₁, also L̄₁ = X₁c mit c ∈ F², und dann L̄₂ = X₂c mit demselben c. Aus X₁(Q̄ − R̄c) = 0 im freien Modul folgt Q̄ = R̄c. Auswertung bei a₀ = 1 gibt f = ev(Q − Rc) = ev(Q′) ∈ J. Das Argument ist richtig. Es braucht nur, dass X₁, X₂ die Karte X₀ zu Koordinaten ergänzen. Dass sie zugleich die Ergänzungsformen ℓ₁, ℓ₂ sind, wird nicht benutzt.

**hergeleitet (Prosa)** — Zur Wahl von X₀ im Gegenstand: Die Begründung ist richtig. Ein nichtnulliger Zweierminor hat nur endlich viele Linearfaktoren bis auf Skalare, und die Bedingungen „nichtnull an allen a-Punkten und an P_*" schließen je nur eine Gerade im Raum der Linearformen aus. Über dem unendlichen Rahmenkörper ist die Wahl möglich. Der Kartenwechsel selbst stützt sich auf AF §4.1.

### 1.2 Zusatz: die generische Wahl ist entbehrlich

**hergeleitet (Prosa)** — Sei κ = ℓ₂F₁ − ℓ₁F₂. Drei der sechs Zweierminoren von R sind bis aufs Vorzeichen die Komponenten von κ. Ist der Rang von R̄ höchstens eins, so verschwinden diese drei modulo X₀, also X₀ | κ. Umgekehrt folgt aus X₀ | κ und ℓ_i = X_i, dass F̄_i = X_iG mit G ∈ A₁³ ist, und R̄ = (G; −1)·(X₁, X₂) hat Rang eins. Die genaue Bedingung lautet also

\[
 \bar R\ \text{spaltenunabhängig über }\operatorname{Frac}(A)\iff X_0\nmid\kappa.
 \tag{K1}
\]

**hergeleitet (Prosa)** — Die rechte Seite gilt in der gegebenen Karte immer. Denn ℓ₂R₁ − ℓ₁R₂ = (κ, 0) liegt in P₁𝓡. Wäre κ = X₀κ′, so würde X₀·(κ′, 0) zu null ausgewertet. Weil X₀ zu 1 ausgewertet wird, läge (κ′, 0) in 𝓡. Das wäre eine reine H-Quadrik. Bei L = 18 gibt es keine: Eine Kombination c₁R₁ + c₂R₂ ohne G₀-Eintrag hat c₁ℓ₁ + c₂ℓ₂ = 0, also c = 0. Somit κ′ = 0, im Widerspruch zu κ ≠ 0. Dieser Schluss benutzt nicht, dass ℓ_i = X_i ist, und auch nicht, dass X₀ außerhalb der Spanne von ℓ₁, ℓ₂ liegt.

**hergeleitet (Prosa)** — Folgerung: (4) gilt in der Karte des gegebenen Rahmens, ohne Kartenwechsel. Damit hängen (8) und (9) nicht mehr an der Zulässigkeit des Kartenwechsels aus AF §4.1. Die Größe u_Ω ist ohnehin kartenunabhängig: Ein Kartenwechsel multipliziert jedes Paar (q_ω, p_ω) mit einem Skalar λ_ω ≠ 0, und die innere GL₂ wirkt auf alle Paare durch dieselbe invertierbare Abbildung. Begrifflich sagt (4): Der Quotient von 𝓜 nach R hat modulo X₀ eine freie Auflösung der Länge eins, also keinen Sockel.

**hergeleitet (Prosa)** — Rechnerkontrolle (Anhang B, Teil A): Für zufällige F₁, F₂ über GF(10007) hat das abstrakte Gegenstück von S⁽¹⁾ Dimension 10 und ist gleich X₀𝓜₁ modulo 𝓡. Erzwingt man X₀ | κ, so wird X₀ ein Nullteiler (der Raum {m ∈ 𝓜₂ : X₀m ∈ P₁𝓡} hat dann Dimension drei statt zwei), und das Gegenstück von H hat Dimension vier statt drei. Dieser Fall widerspricht dem Profil also doppelt. Teilt nur eine andere Linearform κ, so ändert sich nichts.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 1: trägt.** Wahl von X₀, Grade und Schluss L̄_i = X_ic sind richtig. Der Zusatz (K1) macht die Wahl überflüssig.

## 2. Kontrollpunkt 2 — Paar-Rang (5) bis (9)

**hergeleitet (Prosa)** — Operatoren A_i: Jedes Element von X_P hat die Form P ⊗ q′ mit P₀ = 1. Also gilt π_i = P_iπ₀ auf X_P und damit π_i = π₀A_i auf 𝒱 = ⊕X_P. Weil T und N jeden Block erhalten (AF §3.2) und A_i auf jedem Block ein Skalar ist, kommutiert A_i mit T und N. Der Rang von π₀ auf 𝒱 ist zehn, weil die z_t ganz 𝒱 aufspannen und die q_t ganz F¹⁰. Also dim V_∞ = 9.

**hergeleitet (Prosa)** — Vorzeichen in (6): Mit z = a⊗q, l = b⊗q − a⊗p, n^row = −b⊗p aus AF (18) und w = (A_i − a_iI)z_ω gilt

\[
\begin{aligned}
\pi_0w&=\pi_iz-a_i\pi_0z=a_iq-a_iq=0,\\
\pi_0Tw&=\pi_il-a_i\pi_0l=(b_iq-a_ip)-a_i(b_0q-p)=c_iq,\\
\pi_0Nw&=\pi_in^{row}-a_i\pi_0n^{row}=-b_ip+a_ib_0p=-c_ip.
\end{aligned}
\]

**hergeleitet (Prosa)** — Das ist (6). Wegen a×b ≠ 0 und c₀ = 0 ist (c₁, c₂) ≠ 0. Aus Bz_ω = (q, b₀q − p, −b₀p) folgt Bẑ_ω = (q, −p, 0), also (7). Auf Y gibt dieselbe Rechnung Bz_s = (q_s, β_sq_s − p_s, −β_sp_s) und (β_s² − β_sT + N)z_s = 0, im Einklang mit AF (22). Die Vorzeichen passen zu AF (10): p_H = −b⊗h auf Ω. Kein Pluszeichen aus FI ist stehen geblieben.

**hergeleitet (Prosa)** — Annihilator: Die Abbildung η ↦ (η(z_t))_t ist eine Bijektion von 𝒱* auf S. Liegt a_if in S, so ist die darstellende Linearform auf den Y-Zeilen gleich ηA_i, und weil diese 𝒱 aufspannen, überall. Auf Ω bleibt η(w_{ω,i}) = 0. Also ist der Annihilator von span{w_{ω,i}} gleich S⁽¹⁾. Probe: J entspricht den Formen ξ∘π₀, und das ist der Annihilator von V_∞. Mit (4) folgt span{w_{ω,i}} = V_∞, das ist (8). Die Aussagen (4) und (8) sind gleichwertig.

**hergeleitet (Prosa)** — Gleichheit (9): Nach (6) ist B(V_∞) = {(0, q, −p) : (q, p) ∈ U′}, weil zu jedem ω ein c_i ≠ 0 gehört. Der Kern von B auf V_∞ ist D. Also u_Ω = 9 − dim D, und V_∞ = span{v_ω} + D. Die Gleichheit trägt.

**hergeleitet (Prosa)** — Ohne (4) bleibt allgemein

\[
 \dim\operatorname{span}\{w_{\omega,i}\}=\dim\mathcal V-\dim S^{(1)},\qquad
 u_\Omega=\dim\operatorname{span}\{w_{\omega,i}\}-\dim\bigl(D\cap\operatorname{span}\{w_{\omega,i}\}\bigr).
 \tag{K2}
\]

**hergeleitet (Prosa)** — (4) ist also der einzige profilabhängige Eingang von (9). Rechnerkontrolle (Anhang C): An echten Verfahren aus Strassen-Blöcken gelten (6), (7) und (K2) mit den hiesigen Vorzeichen über GF(10007). Bei den Verfahren T1, T2a, T2b ist S⁽¹⁾ = J, und u_Ω = dim V_∞ − dim D gilt. Beim Verfahren T3 (Strassen auf zwei Zeilen und eine triviale dritte Zeile) ist S⁽¹⁾ größer als J. Dort gilt (K2), aber nicht das Gegenstück zu (9). Das zeigt, dass (9) wirklich an (4) hängt. Diese Verfahren liegen nicht im Profil A₁₀. Sie kontrollieren Vorzeichen und Mechanik, nicht das Profil.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 2: trägt.**

## 3. Kontrollpunkt 3 — Spektralbudget (10) bis (15)

**hergeleitet (Prosa)** — Liftraum: B(xv_ω − yẑ_ω) = (−yq, xq + yp, −xp). Die Abbildung (q, p) ↦ (−yq, xq + yp, −xp) ist für (x, y) ≠ 0 injektiv. Also dim 𝒦(x, y) = u_Ω + dim D = 9. Ferner π₀M(x, y)(xv − yẑ) = −x²yq + xy(xq + yp) − xy²p = 0 in jeder Charakteristik.

**hergeleitet (Prosa)** — Schnittrechnung (10): Aus der Eigenbasis (z_s, β_sz_s) von C_P folgt dim E_β = m_β, denn der β-Eigenraum von C_P ist {(z, βz) : M_βz = 0}. Weiter ist V_∞ + im M_β das π₀-Urbild von π₀(im M_β), also von Dimension 9 + 10 − δ_β. Daraus dim(V_∞ ∩ im M_β) = 9 + (19 − m_β) − (19 − δ_β) = 9 − m_β + δ_β. Wegen M_β𝒦_β ⊆ V_∞ ∩ im M_β folgt dim(𝒦_β ∩ E_β) ≥ m_β − δ_β. Richtig.

**hergeleitet (Prosa)** — (11) und (12): Auf E_β ist B = ι_β auf den Paaren, mit ι_β(q, p) = (q, βq − p, −βp). Auf 𝒦_β = 𝒦(−β, 1) ist das B-Bild ι_β(U′), denn B(ẑ_ω + βv_ω) = ι_β(q_ω, p_ω). Der Kern ist in beiden Fällen D ∩ E_β, weil D in 𝒦_β liegt. Also dim Π_β − dim(Π_β ∩ U′) ≤ δ_β. Die 38 Paare (z_s, β_sz_s) sind eine Basis von 𝒱², und (v, w) ↦ (π₀v, π₀w − π₀Tv) ist surjektiv mit Wert (q_s, p_s) auf dieser Basis. Also spannen die Y-Paare F²⁰, und Σδ_β ≥ 20 − u_Ω.

**hergeleitet (Prosa)** — Gleichheit in (13): Für χ ∈ H_β und f_{β,χ}(q, p) = χ(βq + p) gilt

\[
 \pi_0M_\beta v_\omega=-(\beta q_\omega+p_\omega),\qquad
 \pi_0M_\beta z_s=(\beta-\beta_s)(\beta q_s+p_s).
\]

**hergeleitet (Prosa)** — Also annihiliert f_{β,χ} alle Ω-Paare, auch bei b₀ = β, und alle Y-Paare anderer Klassen. Die Abbildung χ ↦ f_{β,χ} ist injektiv (setze q = 0). Direkte Summe: Aus Σ_βf_β = 0 folgt durch Auswertung auf Π_γ, dass f_γ auf Π_γ verschwindet. Auf den übrigen Π_γ′ verschwindet es ohnehin, also auf ganz F²⁰. Damit Σδ_β ≤ dim(U′)^⊥ = 20 − u_Ω. Mit (12) folgt die Gleichheit. Die dualen Aussagen folgen wie angegeben: F²⁰/U′ ist die direkte Summe der Bilder der Π_β mit Dimension δ_β, (10) und (11) werden Gleichheiten, und δ_β = 0 heißt Π_β ⊆ U′.

**hergeleitet (Prosa)** — m_β ≥ 3δ_β: In der Konvention von AF (16) paart a mit p und b mit q; die Diagonale ist (v, 0, 0, v). Der rechte Faktor einer Stelle ist also p·Y₁ + q·Y₂. Für Y_χ = (χ; βχ) ist das χ(βq + p) = f_{β,χ}(q, p). Auf Y ist der linke Faktor ⟨P, X(1, β)ᵀ⟩. Die linke Seite der Brent-Identität ist (X(1, β)ᵀ) ⊗ χ. Diese Produkte spannen F³ ⊗ H_β, und sie liegen im Spann der m_β Ausgaben der Klasse. Also (14). Die Identität gilt im skalierten Rahmen und nach jeder Symmetrie des Tensors.

**hergeleitet (Prosa)** — Tabelle: Aus Σ(3δ_β + ε_β) = 38 und (13) folgt Σε_β = 3u_Ω − 22 ≥ 0, also u_Ω ≥ 8. Mit (9) bleibt u_Ω ∈ {8, 9}. Die Zeilen (8, 1, 12, 2) und (9, 0, 11, 5) stimmen.

**hergeleitet (Prosa)** — Vergleich mit A₉ in Charakteristik 2. Die Formeln des Gegenstands gehen bei 2 = 0 in die von FI und FG über:

| Größe | A₉, 2 = 0 (FI, FG) | A₁₀, 2 ≠ 0 (Gegenstand) |
|---|---|---|
| dim 𝒱, rk π₀, dim V_∞ | 17, 9, 8 | 19, 10, 9 |
| Bz_ω | (q, b₀q + p, b₀p) | (q, b₀q − p, −b₀p) |
| Bv_ω, ẑ_ω | (0, q, p), z + b₀v | (0, q, −p), z − b₀v |
| Erzeuger von 𝒦 und B-Bild | xv + yẑ, (yq, xq + yp, xp) | xv − yẑ, (−yq, xq + yp, −xp) |
| Operator am Eigenwert | M(β, 1) | M(−β, 1) |
| π₀M_βz_s, π₀M_βv_ω | (β + β_s)(βq + p), βq + p | (β − β_s)(βq + p), −(βq + p) |
| Funktional | χ(βq + p) | χ(βq + p) |
| u_Ω | 7, mit D = Fk als Eingang | 9 − dim D, hergeleitet |
| Σδ_β, Σε_β | 11, 1 | 20 − u_Ω, 3u_Ω − 22 |
| 2δ_β + ε_β, m_β, Zahl der Klassen | ≤ 8, ≤ 12, ≤ 12 | ≤ 9, ≤ 13, ≤ 14 bzw. 16 |

**hergeleitet (Prosa)** — Zwei Unterschiede sind inhaltlich. Erstens war bei A₉ die Aussage „die [v_L] spannen V_∞/Fk" ein Eingang aus einer Vorarbeit. Hier folgt sie aus (4). Das Argument für (4) greift auch bei A₉: Dort ist R̄ die eine Spalte (0, X₁², X₂²)ᵀ und ungleich null. Zweitens stützt sich (16) hier unmittelbar auf K35a, bei A₉ auf die reine Diagonalrelation. Einheitlich gilt u_Ω = dim V_∞ − dim D, Σδ_β = 2m − u_Ω und Σε_β = |Y| − 3(2m − u_Ω). Bei A₉ gibt das u_Ω ∈ {7, 8} und für u_Ω = 7 die Zahlen von FG.

**hergeleitet (Prosa)** — Rechnerkontrolle (Anhang C): Bei T1, T2a, T2b gelten dim ker M_β = m_β, Σδ_β = 2m − u_Ω und m_β ≥ nδ_β mit Gleichheit, und f_{β,χ} annihiliert alle Ω-Paare und alle fremden Klassen. Strassen-Blöcke sind also gesättigt (Σε_β = 0).

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 3: trägt.**

## 4. Kontrollpunkt 4 — weitere Filter

### 4.1 (16) und (17)

**hergeleitet (Prosa)** — (16): Die Projektion von V_∞ auf X_G ist genau dann surjektiv, wenn π₀(X_G) ⊆ π₀(X_G^c) gilt, also wenn π₀ auf dem Komplement X_G^c surjektiv ist. Wäre es das nicht, gäbe es χ ≠ 0 mit χπ₀ = 0 auf X_G^c. Der Vektor f = (χ(q_t))_t ∈ J ist ungleich null und auf Y nur auf G getragen. Dann liegt ℓ_G(a)f in S und verschwindet auf Y, also wegen U = 0 überall. Das widerspricht K35a. Der linke Nullraum von M_β zerfällt nach Blöcken; sein auf G getragener Teil hat Dimension m_{β,G} und bleibt auf V_∞ injektiv. Der Kern der Einschränkung auf V_∞ ist {χπ₀ : χ ∈ H_β}. Also m_β − δ_β ≥ m_{β,G}. Richtig.

**hergeleitet (Prosa)** — (17): Aus der Gleichheit in (10) folgt 2δ_β + ε_β = dim(𝒦_β ∩ E_β) ≤ 9, also δ_β ≤ 4 und m_β ≤ 13. Ist D = Fk und M_βk ≠ 0, so liegt k in 𝒦_β, aber nicht in E_β, und die Schranke wird acht. Die Aussagen über die Nullstellen von M(x, y)k stimmen: Der x²-Koeffizient ist k ≠ 0; bei Koeffizientenrang zwei haben zwei unabhängige binäre Quadriken höchstens eine gemeinsame Nullstelle, bei Rang drei keine. Die Zahl der Klassen ist höchstens Σδ_β + Σε_β, weil jede Klasse δ_β + ε_β ≥ 1 hat. Mindestens drei beitragende Klassen sind nötig, weil δ_β ≤ 4 ist.

### 4.2 (19), (20) und der Dreipunkt-Test

**hergeleitet (Prosa)** — (19): Mit n = a×b ist π₀A_nz = (n·a)q = 0, π₀TA_nz = (n·b)q − (n·a)p = 0 und π₀NA_nz = −(n·b)p = 0. Also A_{n_ω}z_ω ∈ D. Blockweise heißt das (n_ω·P)·pr_Pz_ω = (A_{n_ω}z_ω)_P. Bei D = 0 trägt z_ω nur auf Blöcken mit P ∈ L_ω. Bei D = Fk folgt (20) mit einem Skalar s_ω. Die Folgerungen zu (20) stimmen: Für s_ω ≠ 0 ist pr_Pz_ω = s_ωk_P/(n_ω·P) außerhalb von L_ω, und k_P = 0 auf L_ω.

**hergeleitet (Prosa)** — Dreipunkt-Test: Die Begründung im Gegenstand ist richtig. Weil T und N blocktreu sind, tragen l_ω und n_ω^row nur auf Blöcken, auf denen z_ω trägt. Kontrahiert man den H-Teil mit einem Funktional θ, das h_ω auf 1 abbildet, so werden z_ω, l_ω, n_ω^row zu a⊗a, a⊗b + b⊗a, b⊗b. Der Beitrag eines Blocks ist ein Vielfaches von P⊗P. Die drei Bilder sind unabhängig. Also braucht man mindestens drei Blöcke.

**hergeleitet (Prosa)** — Präzisierung: Die Zahl drei gilt in jedem Zweig, denn sie benutzt nur die Blocktreue. D = 0 (oder s_ω = 0) liefert zusätzlich, dass die Punkte auf L_ω liegen. Auch die Folgerungen aus AF (26) stimmen: Bei D = 0 liegt jeder Y-Punkt auf mindestens einer Ω-Geraden, genauer ist d_P höchstens die Zahl der Ω-Stellen mit P ∈ L_ω. Bei D = Fk ist ein Block abseits aller Ω-Geraden höchstens eindimensional.

### 4.3 Zusatz: Dreipunkt-Lemma

**hergeleitet (Prosa)** — Für ω ∈ Ω sei Λ = span(a_ω, b_ω) und φ_ω(v) = (v⊗h_ω, G_ω(v)) für v ∈ Λ, mit der Linearform G_ω(a) = x_ω, G_ω(b) = −y_ω aus AF §4.2. Dann q_ω = φ_ω(a), p_ω = −φ_ω(b), und AF (19) lautet

\[
 M(s,t)\,z_\omega=(sa+tb)\otimes\varphi_\omega(sa+tb).
 \tag{K3}
\]

**hergeleitet (Prosa)** — Lemma. Der Träger von z_ω sei die Menge der Y-Punkte P mit pr_Pz_ω ≠ 0. Er hat mindestens drei Punkte. Hat er genau drei Punkte P₁, P₂, P₃, so liegen sie auf L_ω. Schreibe P_i = s_ia + t_ib; wegen FE ist a_ω kein Y-Punkt, also t_i ≠ 0. Setze ζ_i = P_i ⊗ φ_ω(P_i). Dann ist pr_{P_i}z_ω ein nichtnulliges Vielfaches von ζ_i, und für {i, j, k} = {1, 2, 3} gilt

\[
 M_{P_i}(s,t)\,\zeta_i=\frac{(st_j-ts_j)(st_k-ts_k)}{t_jt_k}\,\zeta_i.
 \tag{K4}
\]

**hergeleitet (Prosa)** — ζ_i ist also gemeinsamer Eigenvektor von T_{P_i} und N_{P_i}. Die Begleitmatrix hat dazu die beiden Eigenwerte −s_j/t_j und −s_k/t_k. Die Y-Steigungen am Punkt P_i sind die Rahmenparameter der beiden anderen Punkte.

**hergeleitet (Prosa)** — Herleitung. Nach der Kontraktion aus §4.2 liegt Sym²Λ im Spann der drei P_i⊗P_i. Beide Räume haben Dimension drei, also sind sie gleich, und P_i ∈ Λ. Sei λ_j die Linearform auf Λ mit Nullstelle P_j, also λ_j(sa + tb) = st_j − ts_j. Für v = sa + tb gilt v⊗v = Σ_ig_i(s, t)P_i⊗P_i mit g_i = λ_j(v)λ_k(v)/(λ_j(P_i)λ_k(P_i)). Schreibe M_{P_i}(s, t)·pr_{P_i}z_ω = P_i ⊗ (P_i⊗h_i, x_i). Der H-Teil von (K3) ist v⊗v⊗h_ω. Weil die P_i⊗P_i unabhängig sind, folgt h_i = g_ih_ω. Der G₀-Teil von (K3) ist G_ω(v)v = Σ_ig_iG_ω(P_i)P_i. An einem Punkt P_i ≠ P_* ist x_i durch h_i bestimmt und wegen AF (13) gleich g_iG_ω(P_i). Höchstens ein P_i ist P_*; sein x_i folgt dann aus den beiden anderen, weil je zwei der P_i unabhängig sind. Also M_{P_i}(s, t)·pr_{P_i}z_ω = g_i(s, t)ζ_i. Bei (s, t) = (1, 0) ergibt sich pr_{P_i}z_ω = g_i(1, 0)ζ_i mit g_i(1, 0) ≠ 0, und Division gibt (K4).

**hergeleitet (Prosa)** — Rechnerkontrolle (Anhang C): An allen vier Strassen-Verfahren trägt jedes z_ω auf genau drei Blöcken, die Blockanteile sind gemeinsame Eigenvektoren, und die Eigenwerte sind −s_j/t_j, −s_k/t_k. Das kontrolliert das Vorzeichen in (K4), nicht die Herleitung über den H-Teil, denn diese Verfahren haben keine H-Produktstruktur.

**offen** — Das Lemma ist neu in dieser Gegenlesung und braucht selbst eine Gegenlesung. Für Träger mit vier oder mehr Punkten habe ich nur eine Skizze: Bei D = 0 und eindimensionalem lokalem Kern auf L_ω scheint P⊗φ_ω(P) ebenfalls gemeinsamer Eigenvektor zu sein, die Eigenwerte sind dann aber nicht mehr festgelegt. Das ist nicht ausgeführt.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 4: trägt.** Der Dreipunkt-Test im Zweig D = 0 ist richtig begründet.

## 5. Kontrollpunkt 5 — Übertragungsurteile

**hergeleitet (Prosa)** — Satz A (§2.6). Die Herleitung für A₉ braucht drei Dinge: ν_L = n_L^[2] ist durch die Normale bestimmt, konkurrente Geraden tragen keine Relation, und θ(ν_L) = 0 beschreibt ein Geradenbüschel. Bei A₁₀ ist h_ω ein freier lokaler Kernvektor, mehrfache Rohgeraden sind erlaubt (AF §4.2), und für θ(h_ω) = 0 gibt es keine solche Deutung. Die Kontraktion selbst stimmt: Aus Σμ_ω(q_ω, p_ω) = 0 folgt Σμ_ω(a_ω, b_ω)⊗h_ω = 0, also liegt (θ(h_ω)μ_ω)_ω im Kern der Rahmenzeilen. Selbst bei Nullteilerfreiheit gäbe der Hopf-Schritt nur dim R_frame ≥ 3 + (11 − u_Ω) − 1, also Rahmenrang ≤ u_Ω − 2. Das ist 6 oder 7 und im sechsdimensionalen Rahmenraum leer. Eine Hyperebene bräuchte einen mindestens vierdimensionalen Relationenraum der Paare, also u_Ω ≤ 7. Das schließt (15) aus. Das Urteil „nicht übertragbar" stimmt. Der Gegenstand lässt zu Recht offen, ob eine Rahmen-Hyperebene aus anderen Gründen folgt.

**hergeleitet (Prosa)** — Satz B (§2.7). Für G = (g₁, g₂) und Λ_G(v) = g₁⌟π_HTv + g₂⌟π_HNv gibt (7) den Wert Λ_G(v_ω) = (g₁(a_ω) + g₂(b_ω))h_ω, und Λ_G(D) = 0. Wegen h_ω ≠ 0 und V_∞ = span{v_ω} + D verschwindet Λ_G genau dann auf V_∞, wenn G alle elf Rahmen annihiliert. Die Faktorisierung Λ_G = Υ∘π₀ existiert also genau unter einer Rahmenrelation. „Nur unter einer Rahmenrelation" ist damit wörtlich richtig. Unter der Relation stimmen Υ(q_ω) = g₁(b_ω)h_ω, die Blockgleichung (18) und die Einerblock-Aussage T_P = β + γ, N_P = βγ. Auch Λ₁ ist richtig gerechnet: Auf xv − yẑ ergibt sich −y²(g₁(a) + g₂(b))h, die gemischten Terme heben sich auf, und bei rk π₀M(x, y) = 10 ist ker π₀M(x, y) = 𝒦(x, y). Richtig ist auch die Einschränkung, dass Υ keinen Ergänzungsausgang hat und daher keine Invarianz von G_P folgt.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 5: trägt.** Satz A ist mit der Herleitung von A₉ nicht übertragbar. Satz B gilt genau unter einer Rahmenrelation, und die ist für A₁₀ nicht hergeleitet.

## 6. Kontrollpunkt 6 — Chartproblem

### 6.1 Exaktheit

**hergeleitet (Prosa)** — Richtung „Rahmen erfüllt Chart": Jeder Rahmen im Profil liefert κ in der Eichung von AF §4.1, elf Ω-Daten nach (2), die Blöcke nach (3), eindeutige T_P, N_P nach AF (27) und ein Spektrum mit einem der Zahlenprofile aus Anhang B. Die Zusatzbedingungen (9), (15), (19), (20) und die beiden Rangforderungen in (D) sind notwendige Folgen. Sie dürfen ohne Verlust in den Chart. Die Forderung f(C_P) = 0 mit quadratfreiem f ist gleichwertig zur Diagonalisierbarkeit mit Spektrum in der Liste; das gilt in jeder Charakteristik.

**hergeleitet (Prosa)** — Richtung „Lösung liefert Verfahren": Eine Lösung von (A) bis (D) erfüllt die Bedingungen 1 bis 3 von AF §3.3. Die Eigenvektoren von C_P haben die Form (z, βz), die Y-Stellen entstehen nach AF (25), und AF (17) liefert die Ausgaben. Die zusätzlichen Filter schränken nur ein. Das System ist also exakt im angegebenen Sinn. Diese Richtung ruht auf AF §3.3 und wurde hier nicht neu hergeleitet.

**hergeleitet (Prosa)** — Die Parameterzahlen stimmen: 27 für κ, 7 je Ω-Stelle (77), höchstens 95 für (C), regulär 57, dazu höchstens 16 Spektralwerte. Das gibt 215, regulär 177. Die Zahl 418 der Operatorgleichungen stimmt (2·11·Σd_P).

**hergeleitet (Prosa)** — Vier Ergänzungen, keine davon ändert das Urteil:

1. Die Chartbedingung in (A), ein Zweierminor von R modulo X₀ sei ungleich null, ist nach (K1) gleichwertig zu X₀ ∤ κ und für echte Rahmen von selbst erfüllt. Sie kann entfallen oder als Kontrolle stehen bleiben.
2. Der Chart lässt 18 Eichparameter ungenutzt. Koordinatenwechsel, die die Spanne von X₁, X₂ erhalten, geben sechs. Basiswechsel in H zusammen mit der Skalierung von G₀ geben neun. Die innere PGL₂ gibt drei; ihr affiner Teil b ↦ sb + ta erhält die Normalform (10) und erlaubt, zwei Eigenwerte auf 0 und 1 zu legen. Ob der SC/FE-Rahmen diese Festlegung zulässt, konnte ich aus den gelesenen Dateien nicht entscheiden. Für einen Ausschluss über dem Abschluss ist sie unschädlich.
3. Eine Lösung über dem Abschluss von ℚ liefert ein Verfahren über einem Zahlkörper. Das wäre eine Aussage über diesen Körper und seine Erweiterungen, nicht über ℚ.
4. Für einen Ausschluss müssen alle Charts abgedeckt sein. Das sagt der Gegenstand selbst; die Zahl der Charts ist groß (341 und 2733 Zahlenprofile, dazu Partitionen und Inzidenztypen).

### 6.2 Zertifikat über ℚ und Charakteristik ≠ 2

**hergeleitet (Prosa)** — Die Beschreibung ist richtig. Ein Rahmen über F hat Ränge und Gleichungen, die bei Körpererweiterung erhalten bleiben. Weil das System über dem Primkörper definiert ist, hat es genau dann eine Lösung in irgendeiner Erweiterung, wenn es eine im algebraischen Abschluss des Primkörpers hat. Über ℚ entscheidet die Gröbnerbasis: Sie enthält 1 genau dann, wenn der Chart über dem Abschluss leer ist. Aus 1 = Σg_if_i mit rationalen Koeffizienten wird nach Nennerbeseitigung N = ΣG_if_i mit N ≠ 0 ganz. Reduktion modulo p zeigt die Leere für jedes p ∤ N. Für die endlich vielen ungeraden Primteiler von N braucht man je ein eigenes Zertifikat über GF(p). Ein Zertifikat mit N als Zweierpotenz deckt alle Charakteristiken ≠ 2 auf einmal ab.

**hergeleitet (Prosa)** — Drei Bedingungen gehören dazu. Die erste nennt der Gegenstand, die beiden anderen ergänze ich:

1. Das Zertifikat muss die ursprünglichen ganzzahligen Erzeuger kombinieren, einschließlich der Rabinowitsch-Gleichung. Die bloße Meldung „1" genügt nicht.
2. Die Chartüberdeckung muss von p unabhängig sein, und die Herleitung der notwendigen Bedingungen muss für jedes p ≠ 2 gelten. In den gelesenen Teilen von Gegenstand und AF sehe ich keine Division außer durch zwei. Für die Eingänge aus RP und den älteren Arbeiten habe ich das nicht kontrolliert.
3. Praktisch liefern Gröbner-Programme die Kofaktoren nicht von selbst, und ihre Berechnung ist oft teurer als die Basis. Ersatzweise kann man die Primzahlen mitführen, durch die während der Rechnung geteilt wurde; außerhalb dieser Menge überträgt sich das Ergebnis.

### 6.3 Kleinster Chart für einen Pilotlauf

**hergeleitet (Prosa)** — Vorschlag: der reguläre Dreipunkt-Chart. Er ist ein Teilchart der Überdeckung aus §4.1 und §4.3 des Gegenstands, nämlich ein Inzidenztyp. Festlegungen:

- Jedes z_ω trägt auf genau drei Y-Punkten. Nach dem Lemma liegen sie auf L_ω. Im Zweig D = 0 ist das der kleinste Inzidenztyp, denn dort trägt z_ω nach (19) ohnehin nur auf L_ω. Vom Zweig u_Ω = 8 gehört der Teil mit allen s_ω = 0 dazu.
- Alle Y-Punkte sind regulär (P ≠ P_*, κ(P) ≠ 0), also d_P ≤ 2. Keine Ω-Gerade läuft durch P_*.
- Neun Zweierblöcke und ein Einerblock, also zehn Y-Punkte. Das ist die kleinste Punktzahl im regulären Zweig.

**hergeleitet (Prosa)** — In diesem Chart fallen nach dem Dreipunkt-Lemma alle Block-, Operator- und Spektralvariablen weg. Jeder Block X_P wird von den Vektoren P⊗φ_ω(P) der Ω-Geraden durch P aufgespannt (AF (26)). Diese sind gemeinsame Eigenvektoren, T_P und N_P kommutieren, und jeder Eigenvektor trägt zwei verschiedene Wurzeln. Die Bedingung (21) ist damit von selbst erfüllt. Umgekehrt ist z_ω = Σ_ig_i(1, 0)ζ_i die Blockzerlegung, und entsprechend für l_ω und n_ω^row; die Bedingung AF (24) wird zur Verträglichkeit der Eigenwerte. Der Chart bleibt also exakt und zerfällt in drei Stufen.

**hergeleitet (Prosa)** — Stufe 0, rein kombinatorisch, ohne Körpervariablen:

- Inzidenztyp: elf Ω-Stellen, je drei der zehn Y-Punkte auf der Rohgeraden. Das sind 33 Inzidenzen bei Σd_P = 19, also 14 überzählige. Verschiedene Geraden teilen höchstens einen Punkt.
- h-Klassen: Zwei Ω-Stellen heißen gleichartig, wenn h_ω und h_ω′ proportional sind. An einem regulären Punkt sind P⊗φ_ω(P) und P⊗φ_ω′(P) genau dann proportional. An einem Einerblock sind alle Geraden durch P gleichartig. An einem Zweierblock gibt es mindestens zwei ungleichartige.
- Steigungsmuster: Ein Rahmen (a_ω, b_ω) ist dasselbe wie eine projektive Koordinate auf L_ω, nämlich P ↦ −s/t für P ∝ sa + tb. Sie ordnet den drei Trägerpunkten drei verschiedene endliche Werte zu. Am Punkt P_i gehört zu ω das Wurzelpaar aus den Werten der beiden anderen Punkte. Gleichartige Geraden durch P haben dasselbe Wurzelpaar. Gibt es an einem Zweierblock drei paarweise ungleichartige Geraden, so sind T_P und N_P Skalare, und alle Wurzelpaare dort sind gleich. Die 33 Steigungswerte unterliegen also nur Gleichheiten und Ungleichheiten.

**hergeleitet (Prosa)** — Stufe 1, algebraisch, je überlebendem Typ:

- Variablen: 27 Koeffizienten von κ, 20 Koordinaten der Y-Punkte, 22 Koordinaten der projektiven h_ω. Das sind 69. Nach Eichung (sechs für die Koordinaten, neun für H und G₀) bleiben 54, dazu eine Rabinowitsch-Variable. Die Rohgeraden sind durch je zwei Y-Punkte bestimmt, G_ω ist linear eliminiert, und die Rahmen kommen in Stufe 1 nicht vor.
- Gleichungen: 44 Koeffizientengleichungen κ|_{L_ω}·h_ω = 0 nach AF (28), bilinear in κ und h_ω. Dazu elf Kollinearitäten für den jeweils dritten Punkt und je gleichartigem Paar die Proportionalität der h.
- Nichtnullbedingungen: Θ-Rang elf, Rang 19 der zusammengesetzten Blockbasen, κ ≠ 0, verschiedene Punkte, FE.

**hergeleitet (Prosa)** — Stufe 2: Rahmen aus dem Steigungsmuster setzen, Y-Stellen nach AF (25) bilden, Ausgaben nach AF (17) berechnen, alle Brent-Gleichungen kontrollieren.

**hergeleitet (Prosa)** — Zum Vergleich: Derselbe Chart hat in der Parametrisierung (A) bis (D) des Gegenstands 27 + 77 + 21 + 16 = 141 Koordinaten. Mit dem Lemma, aber ohne Stufentrennung, sind es 27 + 20 + 55 = 102 (je Ω-Stelle ein Parameter für a, zwei für b, zwei für h), nach Eichung 84.

**offen** — Grenzen des Vorschlags:

- Er hängt am Dreipunkt-Lemma, das noch niemand gegengelesen hat.
- Ist der Chart leer, so schließt das keinen der beiden Zweige aus. Träger mit vier und mehr Punkten, Sonderpunkte, andere Partitionen und im Zweig u_Ω = 8 die Lagen mit s_ω ≠ 0 bleiben.
- Ob eine Gröbnerbasis in 54 Variablen in einem Rechenblock endet, weiß ich nicht. Nach Zählung stehen mindestens 55 Gleichungen den 54 Variablen gegenüber, die Proportionalitäten nicht mitgerechnet. Eine Laufzeit lässt sich daraus nicht ablesen. Stufe 0 ist klein und sollte zuerst laufen. Sie kann Typen ausscheiden, bevor ein Polynom entsteht.
- Stufe 0 habe ich nicht ausgeführt. Ich weiß nicht, wie viele Typen überleben.
- Als Regression für eine Implementierung eignen sich die vier Verfahren aus Anhang C. Dort sind alle Voraussetzungen der Blockrechnung erfüllt, und (K4) gilt.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 6: trägt.** Das System ist exakt im angegebenen Sinn, und die Übertragung eines Zertifikats ist richtig beschrieben. Kleinster sinnvoller Pilot: Stufe 1 des Dreipunkt-Charts mit 69 Koordinaten, nach Eichung 54.

## 7. Kontrollpunkt 7 — Skript

**hergeleitet (Prosa)** — Das Skript aus dem Anhang des Gegenstands läuft unverändert unter Python 3.13.18 in 0,05 Sekunden. Die Rohausgabe steht in Anhang A und ist zeichengleich zur abgedruckten. Beide GF(7)-Lagen haben Paar-Rang 11 und fallen durch (9). Die Profilzahlen 341 und 2733 mit drei bis 14 und drei bis 16 Klassen habe ich mit einer zweiten Zählweise nachgezählt (Anhang B, Teil B).

## 8. Offene Punkte

**offen** — Zusammenstellung:

- Die Eingänge aus AF und RP sind nicht neu hergeleitet (§0). Die drei neuen Schritte des Gegenstands ruhen auf AF (6), der Blocktreue aus AF §3.2 und dem Fehlen einer reinen H-Quadrik bei L = 18.
- Das Dreipunkt-Lemma (§4.3) und die Stufenzerlegung des Pilot-Charts (§6.3) brauchen eine Gegenlesung.
- `versuche/` ist ungelesen. Ein möglicher Bezug des Pilot-Charts zu einem abgelegten Ansatz ist nicht geklärt.
- Die beiden Zweige (8, 1) und (9, 0) sind durch nichts in dieser Gegenlesung ausgeschlossen.

## Anhang A — Rohausgabe des Skripts aus dem Gegenstand

**hergeleitet (Prosa)** — Rechenblock 1. Das Skript wurde unverändert aus dem Anhang A/B von `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` entnommen (Zeilen 372 bis 427 der Datei) und einmal ausgeführt. Python 3.13.18, Laufzeit 0,05 Sekunden. Vollständige Rohausgabe:

```text
GF(7), original frames:
rank Theta, Koszul, Z, joint, paired, paired-H, frame, h: 11 9 9 11 11 9 3 3
GF(7), independently shifted frames:
rank Theta, Koszul, Z, joint, paired, paired-H, frame, h: 11 9 11 11 11 11 4 3
u, sum_delta, sum_epsilon, unordered profiles, min/max classes: 8 12 2 341 3 14
u, sum_delta, sum_epsilon, unordered profiles, min/max classes: 9 11 5 2733 3 16
```

## Anhang B — eigenes Skript zu (4) und zu den Zahlenprofilen

**hergeleitet (Prosa)** — Rechenblock 2. Teil A bildet den Relationsmodul abstrakt nach: 𝓜_d = (𝒫_d)³ ⊕ 𝒫_{d−1}, zwei Relationen (F_i, −X_i), Quotient nach P₁𝓡 im Grad drei. Er berechnet das Gegenstück von S⁽¹⁾ als {Q ∈ 𝓜₂ : X_iQ ∈ X₀𝓜₂ + P₁𝓡} modulo 𝓡, das Gegenstück von H und den Raum {m ∈ 𝓜₂ : X₀m ∈ P₁𝓡}. Fall (a): zufällige F_i. Fall (b): κ durch X₀ teilbar. Fall (c): κ durch X₀ + X₁ teilbar. Das ist eine Kontrolle der Modulrechnung, kein Verfahren und kein Rahmen. Teil B zählt die ungeordneten Zahlenprofile mit einer dynamischen Programmierung über die Klassentypen, unabhängig von der Rekursion im Gegenstand. Standardbibliothek, exakte Arithmetik über GF(10007), ein Lauf, Laufzeit 0,06 Sekunden.

```python
# Block 2. Part A: abstract check of the kernel identity (4) on synthetic relation modules.
# Part B: independent recount of the numerical spectral profiles.
# Standard library only. Exact arithmetic over GF(p).
import random
from itertools import combinations_with_replacement

p = 10007


def rref(M):
    M = [r[:] for r in M]
    piv = []
    r = 0
    if not M:
        return M, piv
    nc = len(M[0])
    for c in range(nc):
        i = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if i is None:
            continue
        M[r], M[i] = M[i], M[r]
        iv = pow(M[r][c], -1, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(M):
    return len(rref(M)[1]) if M else 0


def right_kernel(M, nc):
    R, piv = rref(M) if M else ([], [])
    out = []
    for f in (c for c in range(nc) if c not in piv):
        v = [0] * nc
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i][f]) % p
        out.append(v)
    return out


# monomials of degree d in X0,X1,X2 as exponent triples
def mons(d):
    return [tuple(sum(1 for v in c if v == i) for i in range(3))
            for c in combinations_with_replacement(range(3), d)]


MON = {d: mons(d) for d in range(0, 4)}
IDX = {d: {m: k for k, m in enumerate(MON[d])} for d in MON}


# M_d = (P_d)^3 + P_{d-1}; an element is a list of 4 polynomials (dicts exponent->coeff)
def dimM(d):
    return 3 * len(MON[d]) + len(MON[d - 1])


def to_vec(el, d):
    v = [0] * dimM(d)
    for c in range(3):
        for m, x in el[c].items():
            v[c * len(MON[d]) + IDX[d][m]] = x % p
    for m, x in el[3].items():
        v[3 * len(MON[d]) + IDX[d - 1][m]] = x % p
    return v


def basis_el(d, k):
    n = len(MON[d])
    el = [{}, {}, {}, {}]
    if k < 3 * n:
        el[k // n][MON[d][k % n]] = 1
    else:
        el[3][MON[d - 1][k - 3 * n]] = 1
    return el


def mulX(el, i):
    out = []
    for comp in el:
        q = {}
        for m, x in comp.items():
            mm = list(m)
            mm[i] += 1
            q[tuple(mm)] = x
        out.append(q)
    return out


def padd(a, b, s=1):
    q = dict(a)
    for m, x in b.items():
        q[m] = (q.get(m, 0) + s * x) % p
    return {m: x for m, x in q.items() if x}


def pmul(a, b):
    q = {}
    for m, x in a.items():
        for n, y in b.items():
            k = tuple(i + j for i, j in zip(m, n))
            q[k] = (q.get(k, 0) + x * y) % p
    return {m: x for m, x in q.items() if x}


def rand_poly(rng, d):
    return {m: rng.randrange(1, p) for m in MON[d]}


def lin(i):
    return {tuple(int(j == i) for j in range(3)): 1}


def analyse(F1, F2, label):
    # relations R_k = (F_k, -X_k), k = 1, 2
    R = [F1 + [{lin(1).popitem()[0]: p - 1}], F2 + [{lin(2).popitem()[0]: p - 1}]]
    Rv = [to_vec(r, 2) for r in R]
    P1R = [to_vec(mulX(r, i), 3) for r in R for i in range(3)]
    kappa = [padd(pmul(lin(2), F1[c]), pmul(lin(1), F2[c]), -1) for c in range(3)]
    kappa_nonzero = any(kappa)
    x0_divides = all(all(m[0] >= 1 for m in comp) for comp in kappa)
    n1, n2, n3 = dimM(1), dimM(2), dimM(3)
    # saturation: {m in M_2 : X0*m in P1*R}
    cols = [to_vec(mulX(basis_el(2, k), 0), 3) for k in range(n2)] + [[(-x) % p for x in v] for v in P1R]
    ker = right_kernel([list(r) for r in zip(*cols)], n2 + 6)
    sat = rank([v[:n2] for v in ker])
    # H-analogue: {v in M_1 : X_i v in X0*M_1 + R, i = 1, 2}
    X0M1 = [to_vec(mulX(basis_el(1, k), 0), 2) for k in range(n1)]
    rows = []
    nun = n1 + 2 * (n1 + 2)
    for e in range(n2):
        for i in (1, 2):
            row = [0] * nun
            for k in range(n1):
                row[k] = to_vec(mulX(basis_el(1, k), i), 2)[e]
            off = n1 + (i - 1) * (n1 + 2)
            for k in range(n1):
                row[off + k] = (-X0M1[k][e]) % p
            for k in range(2):
                row[off + n1 + k] = (-Rv[k][e]) % p
            rows.append(row)
    kerH = right_kernel(rows, nun)
    dimH = rank([v[:n1] for v in kerH])
    # S^(1)-analogue: {Q in M_2 : X_i Q in X0*M_2 + P1*R, i = 1, 2}, then modulo R
    X0M2 = [to_vec(mulX(basis_el(2, k), 0), 3) for k in range(n2)]
    XiM2 = {i: [to_vec(mulX(basis_el(2, k), i), 3) for k in range(n2)] for i in (1, 2)}
    nun = n2 + 2 * (n2 + 6)
    rows = []
    for e in range(n3):
        for i in (1, 2):
            row = [0] * nun
            for k in range(n2):
                row[k] = XiM2[i][k][e]
            off = n2 + (i - 1) * (n2 + 6)
            for k in range(n2):
                row[off + k] = (-X0M2[k][e]) % p
            for k in range(6):
                row[off + n2 + k] = (-P1R[k][e]) % p
            rows.append(row)
    kerS = right_kernel(rows, nun)
    Qs = [v[:n2] for v in kerS]
    dimQ = rank(Qs)
    cand = X0M1 + Rv
    print(label)
    print('  kappa != 0:', kappa_nonzero, '| X0 divides kappa:', x0_divides,
          '| rank P1*R in M_3:', rank(P1R), '| dim M_3/P1R:', n3 - rank(P1R))
    print('  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated):', sat)
    print('  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}:', dimH)
    print('  dim Q-space:', dimQ, '| dim S^(1)-analogue = dim Q - 2:', dimQ - 2,
          '| dim (X0 M_1 + R):', rank(cand),
          '| Q-space == X0 M_1 + R:', rank(Qs + cand) == rank(cand) == dimQ)


print('Part A: synthetic relation modules over GF(%d)' % p)
rng = random.Random(20261206)
for trial in range(3):
    F1 = [rand_poly(rng, 2) for _ in range(3)]
    F2 = [rand_poly(rng, 2) for _ in range(3)]
    analyse(F1, F2, '(a) random F1, F2, trial %d' % trial)
for trial in range(2):
    G = [rand_poly(rng, 1) for _ in range(3)]
    A1 = [rand_poly(rng, 1) for _ in range(3)]
    A2 = [rand_poly(rng, 1) for _ in range(3)]
    F1 = [padd(pmul(lin(1), G[c]), pmul(lin(0), A1[c])) for c in range(3)]
    F2 = [padd(pmul(lin(2), G[c]), pmul(lin(0), A2[c])) for c in range(3)]
    analyse(F1, F2, '(b) F_i = X_i G + X0 A_i (kappa divisible by X0), trial %d' % trial)
for trial in range(2):
    lam = padd(lin(0), lin(1))  # X0 + X1
    G = [rand_poly(rng, 1) for _ in range(3)]
    A1 = [rand_poly(rng, 1) for _ in range(3)]
    A2 = [rand_poly(rng, 1) for _ in range(3)]
    F1 = [padd(pmul(lin(1), G[c]), pmul(lam, A1[c])) for c in range(3)]
    F2 = [padd(pmul(lin(2), G[c]), pmul(lam, A2[c])) for c in range(3)]
    analyse(F1, F2, '(c) kappa divisible by X0 + X1, not by X0, trial %d' % trial)

print('Part B: independent recount of unordered (delta, epsilon) profiles')


def count(ds, es):
    types = [(d, e) for d in range(5) for e in range(es + 1) if 3 * d + e > 0 and 2 * d + e <= 9]
    # dp[(d, e)] = {number of classes: number of multisets}, types processed one at a time
    dp = {(0, 0): {0: 1}}
    for a, b in types:
        new = {}
        for (d, e), byk in dp.items():
            mult = 0
            while d + mult * a <= ds and e + mult * b <= es:
                key = (d + mult * a, e + mult * b)
                tgt = new.setdefault(key, {})
                for k, c in byk.items():
                    tgt[k + mult] = tgt.get(k + mult, 0) + c
                mult += 1
        dp = new
    byk = dp.get((ds, es), {})
    return sum(byk.values()), min(byk), max(byk)


for u in (7, 8, 9, 10):
    ds, es = 20 - u, 3 * u - 22
    if es < 0:
        print('  u = %d: sum epsilon = %d < 0, no profile' % (u, es))
        continue
    n, lo, hi = count(ds, es)
    print('  u = %d: sum delta = %d, sum epsilon = %d, profiles = %d, classes min/max = %d/%d'
          % (u, ds, es, n, lo, hi))
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
Part A: synthetic relation modules over GF(10007)
(a) random F1, F2, trial 0
  kappa != 0: True | X0 divides kappa: False | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 2
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 3
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
(a) random F1, F2, trial 1
  kappa != 0: True | X0 divides kappa: False | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 2
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 3
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
(a) random F1, F2, trial 2
  kappa != 0: True | X0 divides kappa: False | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 2
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 3
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
(b) F_i = X_i G + X0 A_i (kappa divisible by X0), trial 0
  kappa != 0: True | X0 divides kappa: True | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 3
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 4
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
(b) F_i = X_i G + X0 A_i (kappa divisible by X0), trial 1
  kappa != 0: True | X0 divides kappa: True | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 3
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 4
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
(c) kappa divisible by X0 + X1, not by X0, trial 0
  kappa != 0: True | X0 divides kappa: False | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 2
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 3
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
(c) kappa divisible by X0 + X1, not by X0, trial 1
  kappa != 0: True | X0 divides kappa: False | rank P1*R in M_3: 6 | dim M_3/P1R: 30
  dim {m in M_2: X0 m in P1 R} (expect dim R = 2 if saturated): 2
  dim H-analogue {v in M_1: X_i v in X0 M_1 + R}: 3
  dim Q-space: 12 | dim S^(1)-analogue = dim Q - 2: 10 | dim (X0 M_1 + R): 12 | Q-space == X0 M_1 + R: True
Part B: independent recount of unordered (delta, epsilon) profiles
  u = 7: sum epsilon = -1 < 0, no profile
  u = 8: sum delta = 12, sum epsilon = 2, profiles = 341, classes min/max = 3/14
  u = 9: sum delta = 11, sum epsilon = 5, profiles = 2733, classes min/max = 3/16
  u = 10: sum delta = 10, sum epsilon = 8, profiles = 11401, classes min/max = 4/18
```

## Anhang C — eigenes Skript zu Vorzeichen, (K2) und (K4) an Strassen-Verfahren

**hergeleitet (Prosa)** — Rechenblock 3. Vier echte bilineare Verfahren, jeweils nach einem zufälligen Wechsel aller drei Basen und in der Normalform a₀ = 1: T1 Strassen für ⟨2,2,2⟩; T2a zwei gleiche Strassen-Blöcke für ⟨2,2,4⟩; T2b dasselbe mit verdrehtem zweitem Block; T3 Strassen auf zwei Zeilen und eine triviale dritte Zeile für ⟨3,2,2⟩. Das Skript kontrolliert zuerst die Voraussetzungen (Rang der z-Zeilen, Wohldefiniertheit von T und N, Blockzerlegung, Eigenbasis der Begleitmatrix) und danach (6), (7), (19), (K2), dim ker M_β = m_β, die Summe der δ_β, die Annihilation durch f_{β,χ}, m_β ≥ nδ_β, (16) und (K4). Diese Verfahren liegen nicht im Profil A₁₀. Bei T3 ist S⁽¹⁾ ≠ J; dort gelten (9) und (13) erwartungsgemäß nicht, (K2) gilt. Standardbibliothek, exakte Arithmetik über GF(10007), ein Lauf, Laufzeit 0,05 Sekunden.

```python
# Block 3. Sign and identity check of (5)-(7), (9), (12)-(14), (16), (19) and of the
# three-point lemma on actual bilinear algorithms built from Strassen blocks.
# These toy algorithms are NOT in the A_10 profile; the script reports which
# hypotheses hold for each toy and checks the formal identities under them.
# Conventions of the A-family paper: alpha_t = (a b), beta_t = (p; q),
# XY = sum_t <alpha_t, X> <beta_t, Y> Gamma_t, z = a(x)q, l = b(x)q - a(x)p, n = -b(x)p.
# Standard library only. Exact arithmetic over GF(p), p odd.
import random
from itertools import combinations

p = 10007


def rref(M):
    M = [r[:] for r in M]
    piv = []
    r = 0
    if not M:
        return M, piv
    for c in range(len(M[0])):
        i = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if i is None:
            continue
        M[r], M[i] = M[i], M[r]
        iv = pow(M[r][c], -1, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(M):
    return len(rref(M)[1]) if M else 0


def right_kernel(M, nc):
    R, piv = rref(M) if M else ([], [])
    out = []
    for f in (c for c in range(nc) if c not in piv):
        v = [0] * nc
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i][f]) % p
        out.append(v)
    return out


def left_kernel(M, nr):
    return right_kernel([list(c) for c in zip(*M)], nr) if M and M[0] else [[int(i == j) for j in range(nr)] for i in range(nr)]


def mm(A, B):
    return [[sum(a * b for a, b in zip(r, c)) % p for c in zip(*B)] for r in A]


def tr(A):
    return [list(c) for c in zip(*A)]


def minv(A):
    n = len(A)
    R, piv = rref([list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(A)])
    assert piv[:n] == list(range(n))
    return [r[n:] for r in R]


def vm(v, M):
    return [sum(a * b for a, b in zip(v, c)) % p for c in zip(*M)]


def solve(basis, v):
    # coefficients c with c * basis = v, or None
    k = len(basis)
    R, piv = rref([list(col) + [x] for col, x in zip(zip(*basis), v)])
    if k in piv:
        return None
    c = [0] * k
    for i, pc in enumerate(piv):
        c[pc] = R[i][k]
    assert len(piv) == k
    return c


def rand_gl(rng, n):
    while True:
        g = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]
        if rank(g) == n:
            return g


S7 = [  # Strassen: (A, B, G)
    ([[1, 0], [0, 1]], [[1, 0], [0, 1]], [[1, 0], [0, 1]]),
    ([[0, 0], [1, 1]], [[1, 0], [0, 0]], [[0, 0], [1, -1]]),
    ([[1, 0], [0, 0]], [[0, 1], [0, -1]], [[0, 1], [0, 1]]),
    ([[0, 0], [0, 1]], [[-1, 0], [1, 0]], [[1, 0], [1, 0]]),
    ([[1, 1], [0, 0]], [[0, 0], [0, 1]], [[-1, 1], [0, 0]]),
    ([[-1, 0], [1, 0]], [[1, 1], [0, 0]], [[0, 0], [0, 1]]),
    ([[0, 1], [0, -1]], [[0, 0], [1, 1]], [[1, 0], [0, 0]]),
]


def transform(terms, g1, g2, g3):
    # A' = g1^T A g2^T, B' = g2^{-T} B g3^T, G' = g1^{-1} G g3^{-1}
    g2i, g1i, g3i = minv(g2), minv(g1), minv(g3)
    return [(mm(mm(tr(g1), A), tr(g2)), mm(mm(tr(g2i), B), tr(g3)), mm(mm(g1i, G), g3i)) for A, B, G in terms]


def brent_ok(terms, n, m, rng):
    for _ in range(5):
        X = [[rng.randrange(p) for _ in range(2)] for _ in range(n)]
        Y = [[rng.randrange(p) for _ in range(m)] for _ in range(2)]
        acc = [[0] * m for _ in range(n)]
        for A, B, G in terms:
            s = sum(A[i][k] * X[i][k] for i in range(n) for k in range(2)) % p
            t = sum(B[k][j] * Y[k][j] for k in range(2) for j in range(m)) % p
            for i in range(n):
                for j in range(m):
                    acc[i][j] = (acc[i][j] + s * t * G[i][j]) % p
        if acc != mm(X, Y):
            return False
    return True


def embed_cols(terms, m, cols):
    out = []
    for A, B, G in terms:
        B2 = [[0] * m for _ in range(2)]
        G2 = [[0] * m for _ in range(len(G))]
        for jj, j in enumerate(cols):
            for k in range(2):
                B2[k][j] = B[k][jj]
            for i in range(len(G)):
                G2[i][j] = G[i][jj]
        out.append((A, B2, G2))
    return out


def toy_strassen_row():
    terms = [(A + [[0, 0]], B, G + [[0, 0]]) for A, B, G in S7]
    for k in range(2):
        for j in range(2):
            A = [[0, 0], [0, 0], [int(k == 0), int(k == 1)]]
            B = [[int((k, j) == (kk, jj)) for jj in range(2)] for kk in range(2)]
            G = [[0, 0], [0, 0], [int(j == 0), int(j == 1)]]
            terms.append((A, B, G))
    return terms


def analyse(name, terms, n, m, rng):
    print('=== %s: <%d,2,%d>, r = %d' % (name, n, m, len(terms)))
    terms = transform(terms, rand_gl(rng, n), rand_gl(rng, 2), rand_gl(rng, m))
    assert brent_ok(terms, n, m, rng)
    r = len(terms)
    pos = []
    for A, B, G in terms:
        a0 = A[0][0]
        assert a0 % p
        iv = pow(a0, -1, p)
        a = [A[i][0] * iv % p for i in range(n)]
        b = [A[i][1] * iv % p for i in range(n)]
        pp = [x * a0 % p for x in B[0]]
        q = [x * a0 % p for x in B[1]]
        isY = rank([a, b]) == 1
        if isY:
            assert b == [b[0] * x % p for x in a]
        pos.append(dict(a=a, b=b, p=pp, q=q, Y=isY, beta=b[0] if isY else None))
    ten = lambda u, v: [x * y % p for x in u for y in v]
    for t in pos:
        t['z'] = ten(t['a'], t['q'])
        t['l'] = [(x - y) % p for x, y in zip(ten(t['b'], t['q']), ten(t['a'], t['p']))]
        t['n'] = [(-x) % p for x in ten(t['b'], t['p'])]
    Om = [t for t in pos if not t['Y']]
    Ys = [t for t in pos if t['Y']]
    Z = [t['z'] for t in pos]
    ks = rank(Z)
    print('hypotheses: |Omega| = %d, |Y| = %d, ks = rk Z = %d (r - nm = %d), rk[Z|L|N] = %d, rk{z,l,n} = %d, rk Z_Y = %d'
          % (len(Om), len(Ys), ks, r - n * m, rank([t['z'] + t['l'] + t['n'] for t in pos]),
             rank(Z + [t['l'] for t in pos] + [t['n'] for t in pos]), rank([t['z'] for t in Ys])))
    # basis of V from Y rows
    bas = []
    for t in Ys:
        if rank([s['z'] for s in bas] + [t['z']]) > len(bas):
            bas.append(t)
    assert len(bas) == ks
    Bm = [t['z'] for t in bas]
    co = lambda v: solve(Bm, v)
    for t in pos:
        t['cz'], t['cl'], t['cn'] = co(t['z']), co(t['l']), co(t['n'])
        assert None not in (t['cz'], t['cl'], t['cn'])
    Tm = [t['cl'] for t in bas]
    Nm = [t['cn'] for t in bas]
    okT = all(vm(t['cz'], Tm) == t['cl'] and vm(t['cz'], Nm) == t['cn'] for t in pos)
    # blocks
    pts = sorted({tuple(t['a']) for t in Ys})
    dims = {P: rank([t['cz'] for t in Ys if tuple(t['a']) == P]) for P in pts}
    sizes = {P: sum(1 for t in Ys if tuple(t['a']) == P) for P in pts}
    Ai = [[[bas[k]['a'][i] * int(k == j) for j in range(ks)] for k in range(ks)] for i in range(n)]
    okA = all(vm(t['cz'], Ai[i]) == [t['a'][i] * x % p for x in t['cz']] for t in Ys for i in range(n))
    okC = all(mm(Tm, Ai[i]) == mm(Ai[i], Tm) and mm(Nm, Ai[i]) == mm(Ai[i], Nm) for i in range(n))
    okP = all(rank([s['cz'] + [s['beta'] * x % p for x in s['cz']] for s in Ys if tuple(s['a']) == P]) == 2 * dims[P]
              for P in pts)
    print('hypotheses: T, N well defined on all positions: %s | Y points: %d, block dims %s, sum = %d, |Y_P| = 2 d_P: %s'
          % (okT, len(pts), sorted(dims.values()), sum(dims.values()), all(sizes[P] == 2 * dims[P] for P in pts)))
    print('hypotheses: A_i z = a_i z on all Y rows: %s | A_i commute with T, N: %s | (z, beta z) basis of X_P^2: %s'
          % (okA, okC, okP))
    Pi0 = [t['q'] for t in bas]  # pi_0 of basis vectors
    Bmat = [x + y + w for x, y, w in zip(Pi0, mm(Tm, Pi0), mm(Nm, Pi0))]
    D = left_kernel(Bmat, ks)
    Vinf = left_kernel(Pi0, ks)
    # (6), (7), (19)
    ok6 = ok7 = ok19 = True
    W = []
    for t in Om:
        a, b, q, pq = t['a'], t['b'], t['q'], t['p']
        zero = [0] * m
        v = None
        for i in range(1, n):
            w = [(x - a[i] * y) % p for x, y in zip(vm(t['cz'], Ai[i]), t['cz'])]
            c = (b[i] - a[i] * b[0]) % p
            ok6 &= vm(w, Bmat) == zero + [c * x % p for x in q] + [(-c * x) % p for x in pq]
            W.append(w)
            if c and v is None:
                v = [x * pow(c, -1, p) % p for x in w]
        assert v is not None
        zh = [(x - b[0] * y) % p for x, y in zip(t['cz'], v)]
        ok7 &= vm(v, Bmat) == zero + q + [(-x) % p for x in pq]
        ok7 &= vm(zh, Bmat) == q + [(-x) % p for x in pq] + zero
        ok7 &= vm(t['cz'], Bmat) == q + [(b[0] * x - y) % p for x, y in zip(q, pq)] + [(-b[0] * x) % p for x in pq]
        t['v'], t['zh'] = v, zh
        if n == 3:
            nn = [(a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]) % p for i in range(3)]
            t['nrm'] = nn
            An = [sum(nn[i] * x for i, x in zip(range(3), col)) % p for col in zip(*[vm(t['cz'], Ai[i]) for i in range(3)])]
            t['Anz'] = An
            ok19 &= vm(An, Bmat) == [0] * (3 * m)
    print('(6) B w = c (0, q, -p): %s | (7) B v, B z^, B z: %s | (19) A_n z in D: %s'
          % (ok6, ok7, ok19 if n == 3 else 'n/a'))
    # S^(1) directly from its definition, and the annihilator identification
    C = [t['cz'] for t in pos]  # r x ks, columns span S
    rows = []
    for ti, t in enumerate(pos):
        for i in range(1, n):
            row = [0] * (n * ks)
            for k in range(ks):
                row[k] = t['a'][i] * C[ti][k] % p
                row[i * ks + k] = (-C[ti][k]) % p
            rows.append(row)
    # stack so that all i share u: unknowns (u, u_1, .., u_{n-1})
    dimS1 = rank([v[:ks] for v in right_kernel(rows, n * ks)])
    dimJ = rank([t['q'] for t in pos])
    uO = rank([t['q'] + t['p'] for t in Om])
    dW = rank(W)
    dWD = dW + len(D) - rank(W + D)
    print('dim S = %d, dim S^(1) = %d, dim J = %d, S^(1) = J: %s' % (ks, dimS1, dimJ, dimS1 == dimJ))
    print('dim span w = %d (ks - dim S^(1) = %d), dim V_inf = %d, dim D = %d, dim(D cap span w) = %d'
          % (dW, ks - dimS1, len(Vinf), len(D), dWD))
    print('u_Omega = %d | dim span w - dim(D cap span w) = %d | dim V_inf - dim D = %d'
          % (uO, dW - dWD, len(Vinf) - len(D)))
    # spectrum
    betas = sorted({t['beta'] for t in Ys})
    I = [[int(i == j) for j in range(ks)] for i in range(ks)]
    sd = 0
    okker = okf = ok14 = ok16 = True
    prof = []
    for be in betas:
        Mb = [[(be * be * I[i][j] - be * Tm[i][j] + Nm[i][j]) % p for j in range(ks)] for i in range(ks)]
        mb = sum(1 for t in Ys if t['beta'] == be)
        okker &= ks - rank(Mb) == mb
        PM = mm(Mb, Pi0)
        de = m - rank(PM)
        sd += de
        prof.append((mb, de))
        for chi in right_kernel(PM, m):
            for t in pos:
                val = sum(c * (be * x + y) for c, x, y in zip(chi, t['q'], t['p'])) % p
                if not (t['Y'] and t['beta'] == be):
                    okf &= val == 0
        ok14 &= mb >= n * de
        if n == 3:
            best = 0
            cls = [t for t in Ys if t['beta'] == be]
            for s1, s2 in combinations(pts, 2):
                g = [(s1[(i + 1) % 3] * s2[(i + 2) % 3] - s1[(i + 2) % 3] * s2[(i + 1) % 3]) % p for i in range(3)]
                best = max(best, sum(1 for t in cls if sum(x * y for x, y in zip(g, t['a'])) % p == 0))
            best = max(best, max(sum(1 for t in cls if tuple(t['a']) == P) for P in pts))
            ok16 &= de <= mb - best
    print('spectrum: %d classes, (m_beta, delta_beta) = %s' % (len(betas), sorted(prof)))
    print('dim ker M_beta = m_beta: %s | sum delta = %d, 2m - u_Omega = %d | f annihilates Omega and other classes: %s'
          % (okker, sd, 2 * m - uO, okf))
    print('m_beta >= n delta_beta: %s | sum (m_beta - n delta_beta) = %d, |Y| - n(2m - u_Omega) = %d | (16): %s'
          % (ok14, sum(mb - n * de for mb, de in prof), len(Ys) - n * (2 * m - uO), ok16 if n == 3 else 'n/a'))
    # three-point lemma
    for wi, t in enumerate(Om):
        comp = {P: [x if tuple(bas[k]['a']) == P else 0 for k, x in enumerate(t['cz'])] for P in pts}
        supp = [P for P in pts if any(comp[P])]
        line = [P for P in pts if n == 2 or sum(x * y for x, y in zip(t['nrm'], P)) % p == 0]
        msg = 'Omega %d: support of z has %d blocks, %d Y points on the raw line, support on line: %s' % (
            wi, len(supp), len(line), all(P in line for P in supp))
        if len(supp) == 3:
            par = {}
            for P in supp:
                st = solve([t['a'], t['b']], list(P))
                assert st is not None
                par[P] = st
            ok = True
            for P in supp:
                roots = [(-par[Q][0] * pow(par[Q][1], -1, p)) % p for Q in supp if Q != P]
                tau, nu = sum(roots) % p, roots[0] * roots[1] % p
                ok &= vm(comp[P], Tm) == [tau * x % p for x in comp[P]]
                ok &= vm(comp[P], Nm) == [nu * x % p for x in comp[P]]
                have = {s['beta'] for s in Ys if tuple(s['a']) == P}
                ok &= set(roots) <= have
            msg += ' | three-point lemma (common eigenvector, roots -s_j/t_j): %s' % ok
        print(msg)
        if n == 3 and len(D) > 0:
            print('   A_n z = 0: %s' % (not any(t['Anz'])))


rng = random.Random(20261206)
analyse('T1 Strassen', S7, 2, 2, rng)
analyse('T2a two Strassen blocks, same block algorithm', embed_cols(S7, 4, (0, 1)) + embed_cols(S7, 4, (2, 3)), 2, 4, rng)
tw = transform(S7, rand_gl(rng, 2), rand_gl(rng, 2), rand_gl(rng, 2))
analyse('T2b two Strassen blocks, second block twisted', embed_cols(S7, 4, (0, 1)) + embed_cols(tw, 4, (2, 3)), 2, 4, rng)
analyse('T3 Strassen on two rows plus a trivial third row', toy_strassen_row(), 3, 2, rng)
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
=== T1 Strassen: <2,2,2>, r = 7
hypotheses: |Omega| = 1, |Y| = 6, ks = rk Z = 3 (r - nm = 3), rk[Z|L|N] = 3, rk{z,l,n} = 3, rk Z_Y = 3
hypotheses: T, N well defined on all positions: True | Y points: 3, block dims [1, 1, 1], sum = 3, |Y_P| = 2 d_P: True
hypotheses: A_i z = a_i z on all Y rows: True | A_i commute with T, N: True | (z, beta z) basis of X_P^2: True
(6) B w = c (0, q, -p): True | (7) B v, B z^, B z: True | (19) A_n z in D: n/a
dim S = 3, dim S^(1) = 2, dim J = 2, S^(1) = J: True
dim span w = 1 (ks - dim S^(1) = 1), dim V_inf = 1, dim D = 0, dim(D cap span w) = 0
u_Omega = 1 | dim span w - dim(D cap span w) = 1 | dim V_inf - dim D = 1
spectrum: 3 classes, (m_beta, delta_beta) = [(2, 1), (2, 1), (2, 1)]
dim ker M_beta = m_beta: True | sum delta = 3, 2m - u_Omega = 3 | f annihilates Omega and other classes: True
m_beta >= n delta_beta: True | sum (m_beta - n delta_beta) = 0, |Y| - n(2m - u_Omega) = 0 | (16): n/a
Omega 0: support of z has 3 blocks, 3 Y points on the raw line, support on line: True | three-point lemma (common eigenvector, roots -s_j/t_j): True
=== T2a two Strassen blocks, same block algorithm: <2,2,4>, r = 14
hypotheses: |Omega| = 2, |Y| = 12, ks = rk Z = 6 (r - nm = 6), rk[Z|L|N] = 6, rk{z,l,n} = 6, rk Z_Y = 6
hypotheses: T, N well defined on all positions: True | Y points: 3, block dims [2, 2, 2], sum = 6, |Y_P| = 2 d_P: True
hypotheses: A_i z = a_i z on all Y rows: True | A_i commute with T, N: True | (z, beta z) basis of X_P^2: True
(6) B w = c (0, q, -p): True | (7) B v, B z^, B z: True | (19) A_n z in D: n/a
dim S = 6, dim S^(1) = 4, dim J = 4, S^(1) = J: True
dim span w = 2 (ks - dim S^(1) = 2), dim V_inf = 2, dim D = 0, dim(D cap span w) = 0
u_Omega = 2 | dim span w - dim(D cap span w) = 2 | dim V_inf - dim D = 2
spectrum: 3 classes, (m_beta, delta_beta) = [(4, 2), (4, 2), (4, 2)]
dim ker M_beta = m_beta: True | sum delta = 6, 2m - u_Omega = 6 | f annihilates Omega and other classes: True
m_beta >= n delta_beta: True | sum (m_beta - n delta_beta) = 0, |Y| - n(2m - u_Omega) = 0 | (16): n/a
Omega 0: support of z has 3 blocks, 3 Y points on the raw line, support on line: True | three-point lemma (common eigenvector, roots -s_j/t_j): True
Omega 1: support of z has 3 blocks, 3 Y points on the raw line, support on line: True | three-point lemma (common eigenvector, roots -s_j/t_j): True
=== T2b two Strassen blocks, second block twisted: <2,2,4>, r = 14
hypotheses: |Omega| = 2, |Y| = 12, ks = rk Z = 6 (r - nm = 6), rk[Z|L|N] = 6, rk{z,l,n} = 6, rk Z_Y = 6
hypotheses: T, N well defined on all positions: True | Y points: 6, block dims [1, 1, 1, 1, 1, 1], sum = 6, |Y_P| = 2 d_P: True
hypotheses: A_i z = a_i z on all Y rows: True | A_i commute with T, N: True | (z, beta z) basis of X_P^2: True
(6) B w = c (0, q, -p): True | (7) B v, B z^, B z: True | (19) A_n z in D: n/a
dim S = 6, dim S^(1) = 4, dim J = 4, S^(1) = J: True
dim span w = 2 (ks - dim S^(1) = 2), dim V_inf = 2, dim D = 0, dim(D cap span w) = 0
u_Omega = 2 | dim span w - dim(D cap span w) = 2 | dim V_inf - dim D = 2
spectrum: 6 classes, (m_beta, delta_beta) = [(2, 1), (2, 1), (2, 1), (2, 1), (2, 1), (2, 1)]
dim ker M_beta = m_beta: True | sum delta = 6, 2m - u_Omega = 6 | f annihilates Omega and other classes: True
m_beta >= n delta_beta: True | sum (m_beta - n delta_beta) = 0, |Y| - n(2m - u_Omega) = 0 | (16): n/a
Omega 0: support of z has 3 blocks, 6 Y points on the raw line, support on line: True | three-point lemma (common eigenvector, roots -s_j/t_j): True
Omega 1: support of z has 3 blocks, 6 Y points on the raw line, support on line: True | three-point lemma (common eigenvector, roots -s_j/t_j): True
=== T3 Strassen on two rows plus a trivial third row: <3,2,2>, r = 11
hypotheses: |Omega| = 1, |Y| = 10, ks = rk Z = 5 (r - nm = 5), rk[Z|L|N] = 5, rk{z,l,n} = 5, rk Z_Y = 5
hypotheses: T, N well defined on all positions: True | Y points: 4, block dims [1, 1, 1, 2], sum = 5, |Y_P| = 2 d_P: True
hypotheses: A_i z = a_i z on all Y rows: True | A_i commute with T, N: True | (z, beta z) basis of X_P^2: True
(6) B w = c (0, q, -p): True | (7) B v, B z^, B z: True | (19) A_n z in D: True
dim S = 5, dim S^(1) = 4, dim J = 2, S^(1) = J: False
dim span w = 1 (ks - dim S^(1) = 1), dim V_inf = 3, dim D = 1, dim(D cap span w) = 0
u_Omega = 1 | dim span w - dim(D cap span w) = 1 | dim V_inf - dim D = 2
spectrum: 3 classes, (m_beta, delta_beta) = [(2, 0), (4, 1), (4, 1)]
dim ker M_beta = m_beta: True | sum delta = 2, 2m - u_Omega = 3 | f annihilates Omega and other classes: True
m_beta >= n delta_beta: True | sum (m_beta - n delta_beta) = 4, |Y| - n(2m - u_Omega) = 1 | (16): True
Omega 0: support of z has 3 blocks, 3 Y points on the raw line, support on line: True | three-point lemma (common eigenvector, roots -s_j/t_j): True
   A_n z = 0: True
```
