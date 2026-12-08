Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-f12-pol.md` (A₉, u_Ω = 7, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` (kurz FP). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-f12-pol.md`. Kürzel wie in FP: F = `claude/fable-a9-einheitlicher-hebel.md`, G = `claude/chatgpt-gegenlesung-fable-a9-hebel.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`, KV = `claude/chatgpt-a9-korang-vier.md`, OKV = `claude/opus-gegenlesung-a9-korang-vier.md`.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (FP1), (FP2) | trägt | Keine Korrektur in der Sache. (FK) braucht nur die Unabhängigkeit der w_L auf S, keine Schranke für s und keine Minimalität. Vor dem Koordinatenvergleich muss k, Tk, Nk ∈ ⟨w_L⟩ stehen; das liefert das Quotientenargument aus G §5. FP zitiert es nur mit „wie G §5“. |
| 2. (FP3), (FP4) | trägt | Die Gradschranke 4 kommt aus der kubischen Unisolvenz (höchstens vier Ω-Geraden durch einen Punkt). FP nennt sie nur in §0. Die Graphenliste ist vollständig: nur K₄ (s = 6) und K₅ ohne zwei disjunkte Kanten (s = 8), im Anhang durch Aufzählung kontrolliert. Markierung **Charakteristik 2** bei (FP3) überzogen: Die x-Terme heben sich in jeder Charakteristik auf, Charakteristik 2 betrifft nur die Vorzeichen. |
| 3. (FP5)–(FP7) | trägt | (FP7) geht kürzer: Auswerten von (FP2) bei β₀ gibt K₂(β₀) = Σ a′_L(β₀+u_L)(β₀+v′_L)w_L ≠ 0 direkt aus der Unabhängigkeit. Die Zählung der Zielpunkte ist dann entbehrlich. Ergänzen: Ein Nebenzielknoten ist auf keiner Geraden aus S Zielpunkt. (FP6) braucht das und FP begründet es nur durch „keine drei Knoten kollinear“. ρ ≤ 2 wird nur an dieser Stelle benutzt. |
| 4. (FP8) | trägt | Keine Korrektur. Minimalität wird für Rang s−1 gebraucht und benutzt. Der Schluss benutzt ρ nicht. Die Zählung 3 ∣ s ist richtig und im Anhang kontrolliert. |
| 5. (FP9)–(FP18) | trägt | r ≤ 7 folgt, aber über den Übergang zu einer minimalen Teilrelation; FP sagt das nur implizit. (FP13), (FP14) tragen konditional auf DQ §3.1, §4, §5. (FP18) folgt direkt aus den Liftidentitäten, ohne M_P zu kürzen. Die Gleichwertigkeit von (F12-pol) mit der Paarrelation gilt in beiden Richtungen, weil M(x) über F(x) injektiv ist. F_{L,P} hängt außerhalb von L von der Indexwahl i ab. |

**hergeleitet (Prosa)** — Gesamturteil: Der profilunabhängige Ausschluss trägt im übernommenen SC/FE-Rahmen. Bei ρ ≤ 2 gibt es keine nichttriviale Paarrelation, deren Träger ganz in Λ liegt und höchstens acht Geraden hat. Daraus folgen r ≤ 7 und die Unabhängigkeit aller Paare aus Λ, also (FP9). Ich habe keinen Rechen- oder Schlussfehler gefunden. Die Korrekturen betreffen eine Abkürzung in (FP7), zwei nur implizite Teilbegründungen und eine überzogene Charakteristik-2-Markierung. Der Ausschluss reicht nur so weit wie die übernommenen Eingänge: (FL) und (EI) aus F/G, die Fernvektorunabhängigkeit bis sechs aus G §2, DQ §3 (Tabelle, drei markierte Linien auf jeder nichtdefekten regulären Geraden) und der FE-Eingang „[a_L] ist kein Y-Punkt“. Diese Gegenlesung prüft sie nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Gelesen auf `main` bei `50081efc2899da04b2a666b0dc8c56c9d69691fa`:

| Datei | Blob | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-f12-pol.md` | `264c9d25` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` | `ab06708c` | ganz |
| `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md` | `64fe6e58` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md` | `b952bf60` | ganz |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e` | §3–§6 (Zeilen 123–310) |
| `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` | `c0e690ef` | Zeilen 1–222, also §0 und §1 |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md` | `975440b2` | Zeilen 1–66, also Übersicht, §0, §1, §2 |

**hergeleitet (Prosa)** — Offenlegung: Bei KV habe ich §0 zusätzlich zu §1 gelesen, bei OKV die Übersicht und §0 zusätzlich zu §1, §2. Eine Suche nach Überschriften zeigte die Abschnittstitel aller Abschnitte von DQ, KV und OKV. Ein Verzeichnislisting von `erkundung/char2-allgemein/claude/` zeigte die Namen mehrerer Dateien `pruefung-*.md`. Ich habe keine davon geöffnet. `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und die Übergaben habe ich nicht geöffnet. Sichtbar waren die Betreffzeilen der letzten drei Commits auf `main`. Ich habe sie nicht als Eingang benutzt. Kein Fremdmodell, kein Subagent. Ein Rechenblock, reines Python 3.13 ohne Zusatzpakete, Laufzeit etwa drei Sekunden; Code und Rohausgabe im Anhang.

**übernommen (Quelle)** — Bezeichnungen wie FP §0: V = ⊕_P X_P, X_P = P²⊗G_P, dim G_P ≤ 2, M(x) = x²I + xT + N blocktreu, K₂(x) = M(x)k, D = Fk, V_∞ = ker π₀. Für L ∈ Λ hat L drei markierte Punkte P_{L,j} mit Parametern β_{L,j} und Richtungen u_{L,j} = P_{L,j}²⊗ν_L. Es gilt M_{P_{L,j}}(x)u_{L,j} = (x+β_{L,k})(x+β_{L,l})u_{L,j} (EI). Weiter gilt Ψ_L = ψ̃_L w_L + ℓ_L K₂ (FL), mit w_L = Σ_j μ_{L,j}u_{L,j}, allen μ_{L,j} ≠ 0, und v_L ≡ w_L mod D. Je höchstens sechs w_L (L ∈ Λ) sind unabhängig (G §2).

## 1. Kontrollpunkt 1: (FP1), (FP2)

**hergeleitet (Prosa)** — (FP1): Aus (F12-pol) und (FL) folgt Σ_{L∈S} c_L ψ̃_L w_L = ℓ K₂ mit ℓ = d₁x + d₀ + Σ c_Lℓ_L, also deg ℓ ≤ 1. Das gilt ohne jede Annahme an die w_L. **Charakteristik 2:** Das Minus vor Σ c_Lℓ_L ist ein Plus.

**hergeleitet (Prosa)** — Seien die w_L (L ∈ S) unabhängig. Der x³-Koeffizient links ist Σ c_L w_L ≠ 0, die linke Seite hat also Grad genau drei. K₂ hat wegen k ≠ 0 Grad genau zwei. Folglich gilt ℓ = A(x+β₀) mit A ≠ 0. Im Quotienten (V/⟨w_L⟩)[x] steht ℓ·K̄₂ = 0. Multiplikation mit einem nichtnulligen Skalarpolynom ist injektiv, also K̄₂ = 0 und k, Tk, Nk ∈ ⟨w_L : L ∈ S⟩ (G §5). Erst damit ist K₂ = Σ θ_L w_L eindeutig, und der Koordinatenvergleich gibt c_Lψ̃_L = A(x+β₀)θ_L. Daraus folgen ψ̃_L(β₀) = 0 für alle L ∈ S und θ_L = a′_L(x+u_L)(x+v′_L) mit a′_L = c_L/A. Das ist (FP2). Der Leitkoeffizient liefert k = Σ a′_L w_L.

**hergeleitet (Prosa)** — Nirgends wird s ≤ 6 oder Minimalität benutzt, nur die Unabhängigkeit auf S. Die Aussage „(FK) in der Form für jede unabhängige Auswahl“ ist richtig.

**Urteil: trägt.** Den Verweis „wie G §5“ durch den Quotientenschritt ausschreiben, denn der Koordinatenvergleich setzt k, Tk, Nk ∈ ⟨w_L⟩ voraus.

## 2. Kontrollpunkt 2: (FP3), (FP4)

**hergeleitet (Prosa)** — (FP3): Wende M(x) auf k = Σ a′_L w_L an. Mit (EI) ist der Faktor an u_{L,j} das Produkt der beiden anderen Linearfaktoren von ψ̃_L. In (FP2) steht an jedem u_{L,j} derselbe Faktor (x+u_L)(x+v′_L). Am Ziel (Parameter β₀) stimmen beide überein. An einem Nebenziel mit Parameter τ, anderem Nebenzielparameter σ, ist die Differenz (x+τ)(x+σ) + (x+β₀)(x+σ) = (τ+β₀)(x+σ). Im Anhang über GF(16) erschöpfend kontrolliert. **Charakteristik 2:** Plus statt Minus. Dass sich x² aufhebt, gilt in jeder Charakteristik; die Markierung in FP („die x-Terme heben sich auf“) gehört nur zum Vorzeichen. Blocktreue gibt (FP3) blockweise. Alle Vorfaktoren a′_L, τ+β₀ und μ_{L,j} sind nichtnullig.

**hergeleitet (Prosa)** — Mindestgrad drei: Der x-Koeffizient von (FP3) an P ist eine Summe nichtnulliger Vektoren in den Richtungen ν_L. Eine verschwindet nicht allein. Zwei verschiedener Geraden sind nicht proportional. **Charakteristik 2:** Aus ν = n^[2] proportional zu ν′ = n′^[2] folgt n proportional zu n′ wegen der Injektivität des Frobenius. Höchstgrad vier: Mehr als vier Ω-Geraden durch einen Punkt verbietet die kubische Unisolvenz (KV §1.3). Diesen Eingang nennt FP in §1.2 nicht, nur in §0.

**hergeleitet (Prosa)** — Graph und Zählung: Knoten sind die Nebenziele, Kanten die Geraden aus S. Er ist einfach, weil zwei Punkte höchstens eine gemeinsame Gerade haben, und ohne Schleifen, weil die beiden Nebenziele verschieden sind. Aus 2s = Σ Grad ≥ 3·#Knoten folgt #Knoten ≤ ⌊2s/3⌋, also s ≤ binom(⌊2s/3⌋, 2). Für s = 1, …, 8 ist das nur bei s = 6 (Gleichheit 6 = 6) und s = 8 (8 ≤ 10) erfüllt. Bei s = 6 gibt es vier Knoten vom Grad drei, also K₄. Bei s = 8 erlaubt 3n ≤ 16 ≤ 4n nur n ∈ {4, 5}. n = 4 trägt höchstens sechs Kanten. Bei n = 5 ist die Gradfolge (4,3,3,3,3), das Komplement in K₅ hat also die Grade (0,1,1,1,1), ist zwei disjunkte Kanten. Die Aufzählung aller einfachen Graphen auf höchstens sechs Knoten mit s ≤ 8 Kanten und Graden in {3,4} findet genau diese beiden Typen: K₄ einmal, K₅ ohne Matching in 15 Beschriftungen (Anhang).

**Urteil: trägt.** Gradschranke 4 als Folge der kubischen Unisolvenz zitieren. Charakteristik-2-Markierung bei (FP3) auf das Vorzeichen beschränken.

## 3. Kontrollpunkt 3: (FP5)–(FP7)

**hergeleitet (Prosa)** — Keine drei Knoten kollinear: Lägen drei Knoten auf einer Geraden, so verbänden mindestens zwei Kanten unter ihnen zwei Paare von ihnen, und beide Kantengeraden fielen mit dieser Geraden zusammen. In K₄ hat jedes Tripel drei Kanten. In K₅ ohne {AB, CD} enthält ein Tripel höchstens eine der beiden fehlenden Kanten, also mindestens zwei Kanten. Im Anhang für alle Beschriftungen kontrolliert. Folge, in FP nicht ausgesprochen: Ein Knoten P liegt auf keiner Geraden aus S außer seinen Kanten. Insbesondere ist P auf keiner Geraden aus S Zielpunkt. Ebenso ist kein Zielpunkt ein Knoten, denn er liegt mit beiden Endpunkten seiner Kante auf einer Geraden.

**hergeleitet (Prosa)** — (FP5): An einem Knoten P liegen mindestens drei paarweise nicht proportionale Richtungen ν_L ∈ G_P, also dim G_P = 2. Aus (EI) folgt identisch in x: T_Pu = (β_k+β_l)u und N_Pu = β_kβ_lu. Jede dieser Richtungen ist also Eigenrichtung von T_P und N_P einzeln. Ein Endomorphismus eines zweidimensionalen Raums mit drei verschiedenen Eigenlinien ist skalar, über jedem Körper. Also gilt M_P(x) = p_P(x)·I. Für jede Kante L an P ist p_P = (x+β₀)(x+σ_{L,P}). Folglich ist σ_{L,P} =: γ_P von L unabhängig, und γ_P ≠ β₀. Auf der Kante L = PQ ist σ_{L,P} der Parameter von Q, also τ_{L,Q} = γ_P und τ_{L,P} = γ_Q. Daraus folgt γ_P ≠ γ_Q. Richtig.

**hergeleitet (Prosa)** — (FP6): An einem Knoten P vom Grad drei tragen nach dem ersten Absatz nur seine drei Kanten zu k_P bei, also k_P = Σ_{Q∼P} u_Q. Mit (FP5) wird (FP3) an P zu (x+γ_P)Σ(γ_Q+β₀)u_Q = 0. Drei paarweise nicht proportionale Vektoren in Dimension zwei haben einen eindimensionalen Relationsraum. Bei k_P = 0 lägen (1,1,1) und (γ_Q+β₀)_Q darin. Proportional sind sie nur, wenn alle γ_Q gleich sind. Unter den Nachbarn eines Grad-drei-Knotens liegt in beiden Graphen mindestens eine Kante, also sind die γ_Q nicht alle gleich (Anhang). Zwei benachbarte Grad-drei-Knoten gibt es in beiden Graphen (Anhang). Richtig.

**hergeleitet (Prosa)** — Raum 𝒞: Die Abbildung f ↦ (f(k), f(Tk), f(Nk)) hat ein Bild der Dimension ρ, also dim 𝒞 = ρ. Für P mit k_P ≠ 0 nehme man f auf X_P mit f(k_P) = 1 und f = 0 auf den anderen Blöcken. Dann ist f(K₂(x)) = f(M_P(x)k_P) = (x+β₀)(x+γ_P). Mit γ_P ≠ γ_Q sind die beiden Polynome unabhängig. Bei ρ ≤ 2 spannen sie 𝒞 auf und verschwinden beide bei β₀. Daher gilt f(K₂(β₀)) = 0 für alle f, also K₂(β₀) = 0. Richtig.

**hergeleitet (Prosa)** — (FP7), kürzerer Weg: (FP2) ist eine Polynomidentität. Bei x = β₀ ergibt sie K₂(β₀) = Σ_{L∈S} a′_L(β₀+u_L)(β₀+v′_L)w_L. Alle Koeffizienten sind nichtnullig, weil β₀, u_L und v′_L verschieden sind. Die w_L sind unabhängig, also K₂(β₀) ≠ 0. Das widerspricht dem vorigen Absatz. FPs Weg über einen Zielpunkt R stimmt ebenfalls. Die Kanten mit Ziel R bilden ein Matching, also höchstens zwei Kanten. k_R hat ein oder zwei nichtnullige Beiträge verschiedener Richtung. M_R(β₀) wirkt darauf mit nichtnulligen Faktoren. Der Umweg ist aber nicht nötig.

**hergeleitet (Prosa)** — Reichweite: (FP3)–(FP6) und (FP8) benutzen ρ nicht. ρ ≤ 2 geht nur über dim 𝒞 ≤ 2 ein. Bei ρ = 3 enthält 𝒞 die beiden Polynome mit Nullstelle β₀ und die θ_L ohne diese Nullstelle; das ist mit dim 𝒞 = 3 verträglich. Das ist kein Angriff auf ρ = 3. Es zeigt nur, wo die Schranke ρ ≤ 2 sitzt.

**Urteil: trägt.** (FP7) durch Auswertung von (FP2) ersetzen oder ergänzen. Den Satz „ein Knoten ist auf keiner Geraden aus S Zielpunkt oder unmarkiert inzident“ ausdrücklich für (FP6) festhalten.

## 4. Kontrollpunkt 4: (FP8)

**hergeleitet (Prosa)** — Rang: Bei minimalem Träger S hat der Relationsraum der Paare auf S Dimension eins. Bei zwei unabhängigen Relationen ließe sich eine Koordinate eliminieren, mit kleinerem Träger. Also ist der Rang s − 1. B induziert eine Injektion V/D → F²⁷ mit B(w_L) = B(v_L) = (0, q_L, p_L), also hat ⟨w_L⟩ modulo D Rang s − 1. Sind die w_L abhängig, hat ⟨w_L⟩ Dimension s − 1, und es gilt ⟨w_L⟩ ∩ Fk = 0. Jede Relation Σe_Lw_L = 0 ist nach Anwenden von B eine Paarrelation, also e ∈ Fc. Richtig.

**hergeleitet (Prosa)** — Projektion: Im Quotienten nach ⟨w_L⟩ ist K̄₂ ≠ 0, weil sein Leitkoeffizient k̄ ≠ 0 ist. Also folgt ℓ = 0 aus (FP1), und Σ c_Lψ̃_L w_L = 0 identisch. Der x^i-Koeffizient liefert (c_Lψ̃_{L,i})_L ∈ Fc. Wegen c_L ≠ 0 ist ψ̃_{L,i} von L unabhängig. Alle ψ̃_L sind also dieselbe monische Kubik p_*. Richtig, und ρ-frei.

**hergeleitet (Prosa)** — Zählung: Σ c_L w_L = 0 mit allen c_L ≠ 0. An jedem markierten Punkt sind, wie in G §2, mindestens drei Beiträge nötig, und höchstens vier sind möglich. Aus 3A + 4B = 3s und 3A + 6B ≤ binom(s,2) folgt für s = 7 nur (A,B) = (7,0), für s = 8 nur (8,0). Im Anhang kontrolliert; s = 6 hat keine Lösung, wie G §2 sagt. An jedem Punkt liegen also genau drei nicht proportionale Eigenrichtungen, M_P = p_P·I, und p_P = p_*/(x+τ_{L,P}) für jede der drei Geraden. Da p_* drei verschiedene Nullstellen hat, bestimmt p_P den Parameter τ_P, gleich für alle drei Geraden an P. Für jede Nullstelle τ von p_* ist die Zahl der Inzidenzen mit Parameter τ gleich s (eine je Gerade) und gleich 3·#{P : τ_P = τ}. 3 ∤ 7 und 3 ∤ 8. Widerspruch. Richtig.

**hergeleitet (Prosa)** — FPs Abgrenzung stimmt: Ausgeschlossen wird nur die minimale Paarrelation mit abhängigen Fernvektoren, keine Fano-Fernvektorrelation an sich. Der zusätzliche Eingang ist, dass die Paarrelation über (F12-pol) die Markierungskubiken gleich macht.

**Urteil: trägt.** Keine Korrektur.

## 5. Kontrollpunkt 5: (FP9)–(FP18), kurz

**hergeleitet (Prosa)** — r ≤ 7: Bei r ≥ 8 sind acht Paare aus Λ im siebendimensionalen U′ abhängig. Ihre Relation enthält eine Relation mit minimalem Träger S, |S| ≤ 8. Sind die w_L auf S unabhängig, schließen §§2–3 sie aus; dafür ist die Minimalität nicht nötig. Sind sie abhängig, gilt |S| ≥ 7 nach G §2, und §4 schließt sie aus. Derselbe Schluss gibt R ∩ F^Λ = 0, denn bei r ≤ 7 hat jede Relation in Λ Träger höchstens sieben. FP schreibt in §1.5 „keine Paarrelation … von Größe höchstens acht“ und setzt dabei den Übergang zur minimalen Teilrelation stillschweigend voraus; er ist zu nennen. Bei r = 7 bilden die Paare aus Λ eine Basis von U′; die Basisannahme von (DET) aus G §4 ist dann erfüllt. R → F^{Ω∖Λ} ist injektiv, bei r = 7 ein Isomorphismus zwischen dreidimensionalen Räumen. Richtig.

**hergeleitet (Prosa)** — (FP10), (FP11): Die Lifts v⁰ = c_i⁻¹(A_i + a_iI)z und ẑ⁰ = z + b₀v⁰ haben die verlangten B-Bilder. Nach (KV5) gilt B(A_i + a_iI)z = c_iBv_L. Weiter ist Bz + b₀Bv_L = (q, b₀q+p, b₀p) + (0, b₀q, b₀p) = (q, p, 0). **Charakteristik 2:** 2b₀q = 0. Der Wert π₀M(x)(xv + ẑ) = x²q + x(xq + p) + xp ist null. **Charakteristik 2.** Also liegen Ψ_L und Φ_L in V_∞[x]. Blockweise gilt (Φ_L)_P = F_{L,P}(x)h_{L,P}(x), weil A_i auf X_P als P_i wirkt. (FP11) ist im Anhang über GF(16) erschöpfend kontrolliert. Außerhalb von L hängt F_{L,P} vom Index i ab. Zwei Wahlen unterscheiden Φ_L um ε(x+b₀)K₂, die Komponenten auf K also um ε(x+b₀)(K₂)_P. Das ist mit (FP12) verträglich; FP sagt es in §2.1.

**hergeleitet (Prosa)** — (FP13): Auf einer regulären defekten Geraden sind die Markierungsparameter genau die gemeinsamen Nullstellen α_j (übernommen aus DQ §3.1, §4.1, §5.2). An α_j liegt h_L(α_j) ganz im markierten Block P_j: Auf K verschwindet es nach (FP12) wegen K₂(α_j) = 0. Auf L liegt es im regulären Schnitt, und ein reines Quadrat im Spann der markierten Linien ist eine von ihnen. Dort ist F_{L,P_j}(α_j) = 0, also Φ_L(α_j) = 0. Mit verschiedenen α_j folgt D_ρ ∣ Φ_L koeffizientenweise, deg R_L = 3 − (3−ρ) = ρ und R_L ∈ V_∞[x]. Richtig, konditional auf DQ.

**hergeleitet (Prosa)** — (FP14): Für jeden tatsächlich markierten Parameter τ liegt h_L(τ) = λ(τ+b₀)²P²⊗ν in X_P allein. Die übrigen Komponenten von h_L(τ) sind null und F_{L,P}(τ) = 0, also Φ_L(τ) = 0. Daher gilt deg R^mark = 3 − |A_L| genau, weil deg Φ_L = 3. Für L ∈ Λ ist R^mark konstant gleich v⁰ = w_L, wegen Φ_L(b₀) = ω_L. (FP14) enthält (FL) also als Spezialfall. Die Umkehrung in FP §2.3 (aus h_L(β) ∈ X_L und Φ_L(β) = 0 folgt, dass β Markierung ist) stimmt. Richtig.

**hergeleitet (Prosa)** — (FP15)–(FP16): richtig. Für L ∈ Λ ist Φ_L = ψ̃_L w_L exakt. Bei r = 7 sind die sieben w_L unabhängig, weil ihre Bilder modulo D es sind. (FP16) folgt dann aus der Auswertung bei α_j.

**hergeleitet (Prosa)** — (FP17), (FP18) und Gleichwertigkeit: (FP18) braucht die Kürzung durch M_P nicht. Blockweise ist (z_L + (x+b₀)v⁰_L)_P = F_{L,P}(x)z_{L,P}. Auf K kommen die defekten Geraden mit z_{L,P} = s_Lk_P/n_L(P) hinzu. Damit ist (FP18) wörtlich die Gleichung Σc_L(ẑ⁰_L + xv⁰_L) = (d₁x+d₀)k. Sie folgt aus der Paarrelation, weil Σc_Lv⁰_L und Σc_Lẑ⁰_L in ker B = D liegen. Umgekehrt gibt B auf den x-Koeffizienten Σc_L(q_L,p_L) = 0. Auch (F12-pol) selbst ist gleichwertig: Aus Σc_LΨ_L = (d₁x+d₀)K₂ folgt M(x)[Σc_L(xv_L+ẑ_L) − (d₁x+d₀)k] = 0. det M(x) ist ein monisches Polynom, M(x) also über F(x) injektiv. Damit gilt Σc_L(xv_L+ẑ_L) = (d₁x+d₀)k, und B gibt die Paarrelation. FPs Aussage trägt also in beiden Richtungen, solange Rohdaten und Lifts des vollen Eingabesystems vorliegen. Die neuen Einschränkungen in (FP3)–(FP9) kommen aus der lokalen Struktur (EI), den Markierungen und der Blockzerlegung, nicht aus einem zusätzlichen Rang von (F12-pol). Das Beispiel in FP §3.1 (eine bzw. zwei inzidente Komponenten außerhalb K) stimmt nach dem x- und dem konstanten Koeffizienten.

**offen** — Das in FP §4 genannte Mischrelations-Ranglemma wird hier weder kontrolliert noch angegangen.

**Urteil: trägt.** Übergang zur minimalen Teilrelation in §1.5 nennen. (FP18) direkt aus den Liftidentitäten herleiten. Die Gleichwertigkeit von (F12-pol) mit der Paarrelation in beiden Richtungen festhalten.

## Anhang: Rechenblock

**hergeleitet (Prosa)** — Python 3.13.18, `python3 -I -B`, ohne Zusatzpakete, Laufzeit 3,2 s. Kontrolliert werden (1) die Graphenliste zu (FP4) mit den Eigenschaften aus §3 dieser Gegenlesung, (2) die Inzidenzzählung zu (FP8) und (3) die Identitäten zu (FP3) und (FP11) über GF(16). Die erste Fassung enthielt eine fehlerhafte Kontrollzeile ohne Inhalt; sie wurde gestrichen, sonst nichts geändert.

```python
# Checks for the counter-reading of chatgpt-a9-f12-pol.md (characteristic 2).
from itertools import combinations
from math import comb

# (1) FP4: simple graphs, s edges, s<=8, all degrees in {3,4}.
found = {}
for n in range(1, 7):
    E = list(combinations(range(n), 2))
    for mask in range(1, 1 << len(E)):
        es = [E[i] for i in range(len(E)) if mask >> i & 1]
        s = len(es)
        if s > 8:
            continue
        deg = [0] * n
        for u, v in es:
            deg[u] += 1; deg[v] += 1
        if all(d in (3, 4) for d in deg):
            found.setdefault((n, s, tuple(sorted(deg))), []).append(es)
for key, gs in sorted(found.items()):
    print("graph type (n, s, degrees):", key, "labelled count:", len(gs))
    for es in gs:
        S = set(es); n = key[0]
        adj = lambda u, v: (min(u, v), max(u, v)) in S
        # every triple of vertices spans >= 2 edges (no three collinear)
        assert all(sum(adj(a, b) for a, b in combinations(t, 2)) >= 2
                   for t in combinations(range(n), 3))
        deg = [sum(1 for e in es if v in e) for v in range(n)]
        d3 = [v for v in range(n) if deg[v] == 3]
        # neighbours of each degree-3 node are not pairwise non-adjacent
        for v in d3:
            nb = [w for w in range(n) if adj(v, w)]
            assert any(adj(a, b) for a, b in combinations(nb, 2))
        # two adjacent degree-3 nodes exist
        assert any(adj(a, b) for a, b in combinations(d3, 2))
print("FP4 bound s <= C(floor(2s/3),2):",
      [(s, comb(2 * s // 3, 2), s <= comb(2 * s // 3, 2)) for s in range(1, 9)])

# (2) FP8 incidence count: 3A+4B=3s, 3A+6B<=C(s,2).
for s in (6, 7, 8, 9):
    sol = [(A, B) for B in range(0, s + 1) for A in range(0, s + 1)
           if 3 * A + 4 * B == 3 * s and 3 * A + 6 * B <= comb(s, 2)]
    print("FP8 s=%d solutions (A,B):" % s, sol, "3 | s:", s % 3 == 0)

# (3) GF(16) identities.
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 16: a ^= 0b10011
    return r
def inv(a):
    for b in range(1, 16):
        if mul(a, b) == 1: return b
F = range(16)
# FP3 difference: (x+t)(x+s)+(x+b0)(x+s) == (t+b0)(x+s)
ok3 = all(mul(x ^ t, x ^ s) ^ mul(x ^ b0, x ^ s) == mul(t ^ b0, x ^ s)
          for x in F for t in F for s in F for b0 in F)
# FP11: P_i=(t a_i+b_i)/(t+b0), c_i=b_i+a_i b0, F=1+(x+b0)(P_i+a_i)/c_i == (x+t)/(t+b0)
ok11 = True
for t in F:
    for b0 in F:
        if t == b0: continue
        d = inv(t ^ b0)
        for ai in F:
            for bi in F:
                ci = bi ^ mul(ai, b0)
                if ci == 0: continue
                Pi = mul(mul(t, ai) ^ bi, d)
                for x in F:
                    lhs = 1 ^ mul(mul(x ^ b0, Pi ^ ai), inv(ci))
                    if lhs != mul(x ^ t, d): ok11 = False
print("FP3 identity over GF(16):", ok3, " FP11 identity over GF(16):", ok11)
```

Rohausgabe:

```
graph type (n, s, degrees): (4, 6, (3, 3, 3, 3)) labelled count: 1
graph type (n, s, degrees): (5, 8, (3, 3, 3, 3, 4)) labelled count: 15
FP4 bound s <= C(floor(2s/3),2): [(1, 0, False), (2, 0, False), (3, 1, False), (4, 1, False), (5, 3, False), (6, 6, True), (7, 6, False), (8, 10, True)]
FP8 s=6 solutions (A,B): [] 3 | s: True
FP8 s=7 solutions (A,B): [(7, 0)] 3 | s: False
FP8 s=8 solutions (A,B): [(8, 0)] 3 | s: False
FP8 s=9 solutions (A,B): [(9, 0), (5, 3)] 3 | s: True
FP3 identity over GF(16): True  FP11 identity over GF(16): True
```

**hergeleitet (Prosa)** — Die Aufzählung läuft bis sechs Knoten; mehr sind bei s ≤ 8 und Mindestgrad drei nicht möglich (3n ≤ 16). Die Zeile s = 9 dient nur als Gegenprobe, dass die Teilbarkeit 3 ∣ s dort den Schluss nicht trägt; FP untersucht s = 9 nicht und braucht es nicht.
