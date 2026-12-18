Außerhalb der Stufen, ungeprüft, kein Status.

| Nr. | Kernaussage | Belegart | Was fehlt |
|---|---|---|---|
| 1 | **Die Klassifikation der Critical Pairs passt auf unsere Paare nicht.** (𝒜, D^∨) ist in keinem offenen Profil ein Product-MDS-Paar: Dafür müsste Δ = d sein und G ein MDS-Code mit vollem Träger. Blockweise sind die Ausnahmeblöcke zwar Kneser-kritisch, aber der Vosper-Satz von Mirandola–Zémor verlangt MDS-Codes, und das scheitert schon an mehrfach belegten linken Punkten. Bei Δ = 0 gibt es gar keinen Ausnahmeblock, die Theorie ist dort leer. (𝒜, B) ist nur bei l = d kritisch; die Restprofile haben l ≥ d + 1, der Rand ⟨3,3,15⟩ hat l = m + 2. | hergeleitet (§3); übernommen (Mirandola–Zémor, am PDF gelesen); gerechnet (Beispiel mit kritischem Block ohne MDS, §9) | Gegenlesung von §3 |
| 2 | **Was trägt: Sättigung und der Zweierblock.** D^∨ ist ein Konduktor und gesättigt. Daraus folgt Stab(D^∨) = Stab(G); D^∨ zerfällt also immer in Blockteile, und Δ ist die Summe der Blockzuwächse. Ein Block mit zwei Auswertungsrichtungen und Zuwachs 1 ist ohne jede MDS-Annahme ein invarianter Teil plus genau ein Reed–Solomon-Stück; seine Ausgabeformen bilden einen einzigen Kronecker-Block. | hergeleitet (§2, §4); gerechnet (§9) | Gegenlesung; für Blöcke mit drei Richtungen gibt es nichts Entsprechendes |
| 3 | **Neuer Filter (RT) + (RI).** (RT): Verschwindet q_x auf einer Koordinatenmenge I, so ist a·k(I) ≤ rk F_x ≤ ρ; dabei ist k(I) die Dimension des rechten Trägers aller Ausgabeformen, die außerhalb von I verschwinden. (RI): Ist ψ die Dimension des rechten Trägers des Dualraums R, so gilt B_* ≥ a(m − ψ) + min(d, a(m − ψ)). | hergeleitet relativ zu S1 (SN), (5) und zum Brent-Trägerschritt aus `chatgpt-333-schwelle.md` §3 (§5); gerechnet an 180 Läufen ohne Verletzung (§9) | Gegenlesung von §5.1 bis §5.3. Kein Lean. |
| 4 | **Folge, falls 3 trägt: L1 und L3 fallen für jedes m ≥ 5.** Alle 74 Restprofile von L1 und alle 13 von L3 verletzen (RI), für jedes m ihres Bereichs und jeden Wert von Δ. Das hieße R_K(⟨4,3,m⟩) ≥ 7m + 4 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für jedes m ≥ 5 über jedem Körper, statt bisher ab 13 und ab 14. Die beiden Restprofile von L2 fallen ebenso, ohne (MS4). | hergeleitet relativ zur Restliste aus `opus-ch-luecken.md` (übernommen), zu (BLOCK) und zu Aussage 3 (§5.4); die Zahlenprüfung über die Listen ist gerechnet (§9) | Der Schluss ist kurz und stark und hat deshalb eine Gegenlesung durch zwei Anbieter nötig, bevor etwas darauf baut. Prüfpunkte in §10. |
| 5 | **⟨3,3,m⟩ unter 16 bleibt offen.** Der Rand m = 15, Δ = 0, t = 5, j = 21 hat P = 𝒦 und 21 Klassen vom Gewicht 1. Dort greift weder die Critical-Pair-Theorie (kein Ausnahmeblock) noch der neue Filter (ρ ist bei n = 3 nicht klein). Der zweite Rand m = 15, Δ = 1, t = 3 ist ein reiner Reed–Solomon-Block der Dimension 3 neben 19 Klassen vom Gewicht 1. | hergeleitet (§6); offen | Ein Werkzeug, das bei großem ρ greift |

# Critical Pairs, Konduktoren und Schur-Code-Theorie an den straffen Rändern (Claude Fable, 17.12.2026)

Auftrag: `erkundung/format-npm/auftrag-fable-critical-pairs.md`. Diese Datei ist ein Entwurf aus einer Sitzung. Nichts darin ist gegengelesen. „hergeleitet“ heißt: in dieser Sitzung Schritt für Schritt aufgeschrieben. „übernommen (Quelle)“ heißt: Aussage aus der genannten Datei oder Arbeit, hier benutzt. „gerechnet“ heißt: Rechnung an Beispielen oder Zahlenprüfung, kein Beweis.

## Kurzfassung

**hergeleitet.** Die Frage des Auftrags hat zwei Antworten.

Die erste ist ein „passt nicht“. Die Sätze, die Gleichheitsfälle klassifizieren (Mirandola–Zémor Satz 2.12, Satz 4.2, Proposition 5.6), setzen ein Product-MDS-Paar oder MDS-Codes voraus. Unsere Paare erfüllen das nicht, und zwar aus benennbaren Gründen (§3). Was sich ohne diese Voraussetzungen retten lässt, ist die Sättigung des Dualraums (§2) und eine vollständige Beschreibung des Blocks mit zwei Auswertungsrichtungen (§4). Beides verschiebt für sich genommen keinen Rand.

Die zweite Antwort kam beim Prüfen der Voraussetzungen heraus und hat mit der Klassifikation nur mittelbar zu tun. Die Blockzerlegung ordnet jedem Block einen konstanten Raum von Ausgabeformen zu. Dots Brent-Trägerschritt und seine Rückkehrbilanz (R) aus den Berichten zu ⟨3,3,m⟩ lassen sich auf beliebige Koordinatenmengen ausdehnen, auf denen eine linke Auswertung verschwindet. Bei n ≥ 4 haben die Restprofile einen sehr kleinen Rückkehrrang ρ = d + u. Dann zwingt (RT) den rechten Träger des ganzen Dualraums auf höchstens drei Dimensionen. Ein so kleiner rechter Träger lässt aber fast ganz Y unberührt, und auf diesem Rest muss das Restbudget B_* die volle Produktabbildung tragen (RI). Das kann es in keinem Restprofil von L1, L2 und L3 (§5).

Für ⟨3,3,m⟩ hilft das nicht, weil ρ dort mit m wächst (§6).

## 0. Lesestand, Gelesenes, Rahmen

**Lesestand.** `main` bei `06a6949` (Merge von #1533). Der Auftrag kam mit `1f5f646`.

**Gelesen.** `CLAUDE.md`; der Auftrag; `erkundung/literatur/gemini-dr-methodenherkunft-notiz.md`; `antigravity-stapleton-potential.md` ganz; `chatgpt-mehrschnitt-delta-eins.md` ganz; `chatgpt-333-schwelle-16.md`, `chatgpt-333-unter-28.md`, `chatgpt-333-schwelle.md`, `chatgpt-333-delta-eins-ausschluss.md`, `opus-gegenlesung-333-schwelle.md` ganz; `begleitchat-lesenotiz-stapleton-buendelung-potential.md` ab dem Nachtrag 17.12., 17:15; `chatgpt-stapleton-plus-eins.md` (S1) §§3 bis 4.3; `fable-delta-positiv.md` ganz; `erkundung/fable-333-plus-eins.md` §§1 bis 6; `opus-ch-luecken.md` §§1, 4, 5 und Anhang B; `versuche/V-NPM-kneser-rest-gross-j.md` und die Dateiliste von `versuche/`. Wo kein Pfad steht, liegt die Datei unter `erkundung/format-npm/`.

**Literatur, am PDF gelesen.** Mirandola–Zémor, arXiv:1501.06419v2, ganz. Bachoc–Serra–Zémor, arXiv:1510.01354v2, §§1 und 2. Couvreur–Márquez-Corbella–Pellikaan, arXiv:1409.8220v1, ganz (acht Seiten).

**Nicht gelesen.** `PROTOKOLL.md` außer den Überschriften, `STATUS.md`, `LOG.md` (der Auftrag liegt außerhalb der Stufen); S2 und seine Folgedateien; die Gegenlesungen außer der genannten; das PDF von Gemini; Peng–Wu.

**Rahmen.** Kein Lean, kein Fremdmodell, kein Subagent. Kein Status.

## 1. Schreibweise

**übernommen (S1 §3, §4.3).** K ist ein Körper, F = K(z₁, …, z_a), a = p − 1, d = n − 1, b = am, Länge N = (n+p)m + e. X = Fⁿ, Y = F^m, U = Y^a = T ⊗ Y mit T = ker P₀. A_x und B_η sind die rohen Koordinatenvektoren, u = A_{x₀} hat keine Nullkoordinate, q_x = A_x/u, 𝒜 = {q_x}, 1 ∈ 𝒜, B = {B_η}, Ŵ = W diag(u), 𝒦 = ker Ŵ, P = 𝒜B, l = dim P/B. F_x : U → P/B, ρ = max_x rk F_x. D^∨ = (𝒜𝒦)^⊥, G = 𝒜D^∨, j = dim G = m + w, Δ = j − dim D^∨. R = (Ŵ*)^{−1}(G) ⊆ (X ⊗ Y)*; in den Berichten zu ⟨3,3,m⟩ heißt dieser Raum S′. B_* = b + l − a·j ist das Restbudget aus S1 (5): R ⊗ T* ⊆ row M, rk M = b + l. D_y = (β_t(v₀yᵀ))_t mit Ŵ(q_x D_y) = x ⊗ y. (SN): Für x ≠ 0 und η ≠ 0 ist A_x B_η ≠ 0.

**hergeleitet (Schreibweise dieser Datei).**

- Für Unterräume A, V ⊆ F^N sei Cond(A, V) = {c ∈ F^N : cA ⊆ V} der Konduktor. Es ist Cond(A, V) = (A·V^⊥)^⊥.
- Für x ∈ X sei Z(x) = {t : α_t(xP₀) = 0} die Nullmenge von q_x.
- W₀ ist die rohe Ausgabeabbildung über K, W₀*φ = (φ(O_t))_t. Für eine Koordinatenmenge I sei H₀(I) = {φ ∈ (X_K ⊗ Y_K)* : φ(O_t) = 0 für jedes t ∉ I}. Das ist der Raum der Ausgabeformen mit Träger in I. Er ist über K definiert, und Ŵ*(H₀(I) ⊗ F) = 𝒦^⊥ ∩ F^I.
- Der **rechte Träger** eines Raums S von Formen auf X ⊗ Y ist der Spann aller φ(x, ·) mit φ ∈ S und x ∈ X. k(I) ist die Dimension des rechten Trägers von H₀(I).
- Die Blöcke I_ν sind die Träger der Projektoren, die den Stabilisator von G aufspannen (übernommen, (BLOCK)). 𝒜_ν = 𝒜|_{I_ν}, d_ν = dim 𝒜_ν, G_ν = G ∩ F^{I_ν}, N_ν = {x : q_x|_{I_ν} = 0} mit dim N_ν = n − d_ν. Ein Block mit d_ν = 1 heißt gewöhnlich, sonst Ausnahmeblock.
- Zwei Koordinaten heißen gleichartig, wenn jedes q_x auf ihnen denselben Wert hat; die Klassen heißen I_γ (übernommen, Lemma A in `erkundung/fable-333-plus-eins.md`). Ein gewöhnlicher Block liegt in einer Klasse.

## 2. Wörterbuch und Sättigung

### 2.1 Unsere Räume als Konduktoren

**hergeleitet.** Vier Gleichungen, jede durch Einsetzen der Definition.

1. D^∨ = Cond(𝒜, 𝒦^⊥). Denn y ⊥ 𝒜𝒦 heißt qy ⊥ 𝒦 für jedes q ∈ 𝒜.
2. Cond(𝒜, G) = D^∨. Aus 𝒜y ⊆ G ⊆ 𝒦^⊥ folgt y ∈ D^∨ nach 1; umgekehrt ist 𝒜D^∨ = G. In der Sprache von Bachoc–Serra–Zémor ist D^∨ **gesättigt**: Kein größerer Raum hat dasselbe Produkt mit 𝒜.
3. G^⊥ = Cond(𝒜, 𝒜𝒦). Dieser Raum enthält 𝒦, er ist die Sättigung von 𝒦, und Ŵ bildet ihn auf R^⊥ ⊆ X ⊗ Y ab. Seine Kodimension über 𝒦 ist nm − j. Die Dualinklusion S1 (5) sagt in dieser Sprache: Die Urbilder der Komponenten von ker M liegen in der Sättigung von 𝒦.
4. Die Rückkehrkette ist die Kette der iterierten Konduktoren: B(D_R) = Cond(𝒜, B), und in der Schreibweise von ⟨3,3,m⟩ ist C_k = Cond(𝒜^{k+1}, J), weil 𝒜^{k+1} wegen 1 ∈ 𝒜 von den Monomen bis zum Grad k + 1 aufgespannt wird.

**übernommen (Quelle), mit einer Berichtigung.** In arXiv:1409.8220 steht der t-Abschluss C̄^t = {a : a ∗ C^{(t−1)} ⊆ C^{(t)}} (Definition 1) und die Formel C̄^t = (C^{(t−1)} ∗ (C^{(t)})^⊥)^⊥ (Proposition 1). Das ist Cond(C^{(t−1)}, C^{(t)}). Die Schreibweise Cond(A, B) selbst steht in dieser Arbeit nicht; die Notiz zu Gemini schreibt sie ihr zu. Die Formel ist dieselbe.

**übernommen (Quelle).** Bachoc–Serra–Zémor arbeiten in einer Körpererweiterung L/F, nicht in F^N. Dort ist X* = (XS)^⊥ der Dualraum bezüglich eines festen S, X* ist gesättigt (Lemma 10 (i)), und für gesättigte X ist ∂X = ∂X* (Lemma 11 (iii)). Mit S = 𝒜 und der Standardpaarung auf F^N ist 𝒦* = D^∨, und ∂D^∨ = Δ. Ich benutze aus dieser Arbeit keinen Satz als Eingang. Die Aussagen 1 bis 4 und (SÄT) sind oben und unten direkt bewiesen.

### 2.2 (SÄT): Stabilisatorgleichheit und genaues Blockbudget

**(SÄT) hergeleitet.**

(a) Stab(D^∨) = Stab(G).

(b) D^∨ = ⊕_ν D_ν mit D_ν = D^∨ ∩ F^{I_ν}, und G_ν = 𝒜_ν D_ν.

(c) Δ = Σ_ν Δ_ν mit Δ_ν = dim G_ν − dim D_ν ≥ 0.

(d) Δ_ν = 0 genau dann, wenn d_ν = 1 ist. Die Zahl der Ausnahmeblöcke ist also höchstens Δ.

Herleitung. Zu (a): Ist cD^∨ ⊆ D^∨, so ist cG = 𝒜·cD^∨ ⊆ G. Ist umgekehrt cG ⊆ G und y ∈ D^∨, so ist 𝒜·(cy) = c·𝒜y ⊆ cG ⊆ G, also cy ∈ Cond(𝒜, G) = D^∨ nach §2.1 Punkt 2. Zu (b): Die Projektoren 1_{I_ν} liegen in Stab(G) = Stab(D^∨), ihre Summe ist die Eins auf dem gemeinsamen Träger von G und D^∨. Also D^∨ = ⊕ 1_{I_ν}D^∨, und 1_{I_ν}G = 𝒜_ν·1_{I_ν}D^∨. (c) folgt aus (b). Zu (d): Ist d_ν = 1, so ist 𝒜_ν = F·1 und G_ν = D_ν. Ist Δ_ν = 0, so ist 𝒜_ν D_ν = D_ν = G_ν, also 𝒜_ν ⊆ Stab(G_ν). Der Stabilisator von G_ν in F^{I_ν} ist F·1 (übernommen, Mirandola–Zémor Lemma 2.10), also d_ν = 1.

**hergeleitet (Einordnung).** `chatgpt-mehrschnitt-delta-eins.md` §1 vermerkt, die Zerlegung von G verlange bei Δ > 0 nicht, dass auch D^∨ zerfällt. Nach (b) zerfällt D^∨ immer. `chatgpt-333-delta-eins-ausschluss.md` §2 leitet das bei Δ = 1 aus der Gleichheit im Blockbudget her; nach (SÄT) gilt es für jedes Δ, und die zweite Ungleichung des Blockbudgets, Σ_ν dim pr_{I_ν}D^∨ ≥ dim D^∨, ist stets eine Gleichung. Mit Mirandola–Zémor Satz 3.3 bleibt Δ_ν ≥ d_ν − 1 je Block.

**hergeleitet (Entsprechung in der Literatur).** (a) ist das Gegenstück zu H(X) = H(X*) bei Bachoc–Serra–Zémor. In F^N ist es elementar, weil die Paarung ⟨xy, z⟩ = ⟨x, yz⟩ erfüllt.

## 3. Erfüllen unsere Paare die Voraussetzungen der Klassifikation?

### 3.1 Was die Sätze verlangen

**übernommen (Mirandola–Zémor, am PDF).**

- Satz 3.3 (Kneser) und Lemma 2.7 gelten über jedem Körper K. Das ist der Teil, den (BLOCK) benutzt.
- Ein Paar (C, D) in F^N heißt Product-MDS (PMDS), wenn 2 ≤ d_min(CD) = N − dim C − dim D + 2 ist. Satz 2.12 klassifiziert PMDS-Paare: Entweder sind C und D MDS und, wenn beide mindestens die Dimension 2 haben, Reed–Solomon-Codes mit gemeinsamen Stützstellen; oder CD hat Minimalabstand 2, und C, D zerfallen blockweise in Paare C_i = (g_i D_i)^⊥. Proposition 5.6 gibt dazu die Projektor-Blockzerlegung.
- Satz 4.2 (Vosper): Sind C und D MDS mit dim C, dim D ≥ 2, dim CD ≤ N − 2 und dim CD = dim C + dim D − 1, so sind beide Reed–Solomon-Codes mit gemeinsamen Stützstellen.
- Die Abschnitte 4 und 5 sind für einen endlichen Körper F formuliert („Throughout the paper F will denote a finite field“). Unser F = K(z₁, …, z_a) ist unendlich. Ob die Beweise das brauchen, habe ich nicht geprüft; es spielt wegen §3.2 keine Rolle.
- Abschnitt 6 nennt die Klassifikation aller Paare mit unzerlegbarem Produkt und dim CD = dim C + dim D − 1 ausdrücklich als offene Frage, mit zwei Familien jenseits der Reed–Solomon-Codes (Reed–Solomon mit doppelten Koordinaten, verklebte Summen selbstdualer Codes).

### 3.2 Das Paar (𝒜, D^∨) im Ganzen

**hergeleitet.** Sei (𝒜, D^∨) PMDS. Nach Korollar 5.3 ist dann G = 𝒜D^∨ entweder MDS, oder d_min(G) = 2.

- d_min(G) = 2 hieße N = n + dim D^∨. Wegen D^∨ ⊆ 𝒦^⊥ ist dim D^∨ ≤ nm, also N ≤ n + nm. Aber N = (n+p)m + e, und pm + e > n in jedem unserer Fälle. Dieser Zweig ist leer.
- Ist G MDS mit d_min(G) ≥ 3, so hat G vollen Träger und trivialen Stabilisator, und Korollar 5.3 gibt j = n + dim D^∨ − 1, also **Δ = d**.

In den offenen Profilen ist Δ ≤ σ_w ≤ d − 1 (L1: σ_w ≤ 2 bei d = 3; L3: σ_w ≤ 1 bei d = 4) oder, bei ⟨3,3,m⟩ unter 16, Δ ≤ 1 bei d = 2. Also ist (𝒜, D^∨) dort nie PMDS, und Satz 2.12 sagt nichts. Bei ⟨3,3,m⟩ mit Δ = 2 = d wäre die Zahlenbedingung erfüllbar; dieser Zweig ist nach `chatgpt-333-unter-28.md` §3 schon ab m = 11 geschlossen, und G müsste zusätzlich MDS sein, wofür nichts spricht.

**hergeleitet (der Grund in einem Satz).** Die Product-Singleton-Schranke misst den Minimalabstand gegen die volle Länge N. Unsere Länge ist etwa (n+p)m, die Dimensionen sind n und etwa m. PMDS hieße, dass jedes Wort von G fast alle Koordinaten trägt. Unsere Tightness ist von anderer Art: Sie liegt in der Dimension von 𝒜D^∨ (Kneser), nicht im Minimalabstand.

### 3.3 Die Blockpaare (𝒜_ν, D_ν)

**hergeleitet.** Jedes Blockpaar hat ein Produkt G_ν mit trivialem Stabilisator und vollem Träger auf I_ν. Es ist Kneser-kritisch (dim G_ν = d_ν + dim D_ν − 1) genau dann, wenn Δ_ν = d_ν − 1 ist.

- **Gewöhnliche Blöcke (d_ν = 1):** Die Gleichung dim G_ν = dim D_ν ist trivial. 𝒜_ν hat die Dimension 1, und sowohl Satz 4.2 als auch der Reed–Solomon-Teil von Satz 2.12 verlangen Dimension mindestens 2 auf beiden Seiten. D_ν ist beliebig. **Bei Δ = 0 gibt es nur gewöhnliche Blöcke; die Critical-Pair-Theorie sagt dort nichts.** Das betrifft den Rand m = 15, Δ = 0 bei ⟨3,3,m⟩ und alle Profile mit σ_w = 0.
- **Ausnahmeblöcke bei Δ = 1 und der Fall zweier Zweierblöcke bei Δ = 2:** Sie sind Kneser-kritisch mit d_ν = 2. Satz 4.2 verlangt, dass 𝒜_ν = ⟨1, z⟩ MDS ist, also dass z auf I_ν lauter verschiedene Werte hat, und dass D_ν MDS ist. Beides ist nicht gegeben. Zwei Produkte, deren linke Faktoren Rang 1 und denselben linken Vektor haben, sind immer gleichartig; im künstlichen Beispiel (§9, „gadget“) liegt ein kritischer Block mit 9 Koordinaten vor, auf dem z nach Bauart nur drei Werte hat; das Programm bestätigt, dass z dort nicht injektiv ist. Ein echtes Verfahren mit Ausnahmeblock hatte ich nicht zur Hand.
- **Dreierblock bei Δ = 2:** kritisch mit d_ν = 3. Hier bräuchte man die allgemeine Klassifikation, die nach Abschnitt 6 der Arbeit offen ist.
- **Ein Zweierblock mit Δ_ν = 2:** nicht kritisch, sondern eins über der Kneser-Schranke. Dazu gibt es in den drei Arbeiten keinen Satz.

**hergeleitet (welche Abschwächung trägt).** Für d_ν = 2 und Δ_ν = 1 braucht man keinen MDS-Code. Die Bedingung dim(C + zC) = dim C + 1 ist eine Aussage über ein Büschel aus zwei Abbildungen, und die Kronecker-Theorie klassifiziert sie vollständig (§4). Das ist Mirandola–Zémors Lemma 4.4 ohne dessen Voraussetzungen (z injektiv, d_min(C) > 1, dim AC ≤ N − 1). Das Ergebnis ist genau die erste der beiden Familien aus ihrem Abschnitt 6, Reed–Solomon mit doppelten Koordinaten, dazu ein invarianter Summand.

### 3.4 Das Paar (𝒜, B)

**hergeleitet.** dim 𝒜B − dim B = l. Kneser gibt l ≥ n − dim Stab(P), also nur dann l ≥ d, wenn P unzerlegbar ist. S1 (1) gibt l ≥ ρ ≥ d ohne Bedingung an den Stabilisator: (SN) leistet für (𝒜, B) das, was bei Cauchy–Davenport die Primzahlordnung leistet, und zwar für jeden Teilraum B′ ⊆ B mit dim B′ ≥ d. Kritisch im Sinn von Vosper ist (𝒜, B) genau bei l = d, also u = q = 0.

- In den Restprofilen von L1 ist l − d = u + q zwischen 1 und 10, in L3 zwischen 2 und 6. Kein Profil ist kritisch; das eine mit l = d + 1 (L1, (0, 1, 1, 4, 5, 8, 0)) wäre ein „Vosper plus eins“, wofür es keinen Satz gibt.
- Am Rand ⟨3,3,15⟩, Δ = 0, t = 5 ist l = m + 2 = 17, also P = 𝒦. Das ist das Gegenteil von kritisch: Das Produkt füllt den ganzen Kern.
- PMDS für (𝒜, B) hieße wie in §3.2: l = d, P MDS, und 𝒜 ein Reed–Solomon-Code der Dimension n, also alle linken Punkte auf einer rationalen Normkurve und paarweise verschieden. Das ist nicht unsere Lage.

**hergeleitet (Product-Singleton für (𝒜, B)).** Die Schranke d_min(𝒜B) ≤ N − n − b + 2 sagt hier nur, was Abzählen ohnehin gibt: Man findet η mit b − 1 Nullen von B_η und x mit d Nullen von A_x. (SN) sagt, dass dieses Produkt nicht null ist. Mehr steckt nicht darin.

## 4. Der Zweierblock ohne MDS-Voraussetzung

### 4.1 (KRO)

**(KRO) hergeleitet.** Sei I eine endliche Menge, z ∈ F^I, C ⊆ F^I ein Unterraum der Dimension c ≥ 1 mit dim(C + zC) = c + 1. Setze C₀ = C und C_{k+1} = {v ∈ C_k : zv ∈ C_k}. Dann gilt:

1. Es gibt ein ε mit 1 ≤ ε ≤ c, sodass dim C_k/C_{k+1} = 1 für k < ε und C_{k+1} = C_k für k ≥ ε ist.
2. C_∞ = C_ε ist der größte z-invariante Unterraum von C, und C_∞ = ⊕_λ (C ∩ F^{I_λ}) über die Niveaumengen I_λ von z.
3. Für jedes g ∈ C_{ε−1} ∖ C_ε ist C = C_∞ ⊕ ⟨g, zg, …, z^{ε−1}g⟩ und C + zC = C ⊕ F·z^ε g. Insbesondere hat z auf dem Träger von g mindestens ε + 1 verschiedene Werte.

Herleitung. v ↦ zv mod C_k bildet C_k nach C_{k−1}/C_k ab (für k ≥ 1; für k = 0 nach (C + zC)/C) und hat den Kern C_{k+1}. Also ist dim C_k/C_{k+1} ≤ dim C_{k−1}/C_k, und dim C₀/C₁ ≤ 1. Wäre C₁ = C, so wäre zC ⊆ C, gegen dim(C + zC) = c + 1. Die Quotienten haben also die Dimensionen 1, …, 1, 0, 0, …; das ist Punkt 1. Ein z-invarianter Unterraum von C liegt in jedem C_k, und C_ε ist z-invariant; ein z-invarianter Raum zerfällt nach Lagrange-Interpolation in z nach Niveaumengen, und C ∩ F^{I_λ} ist z-invariant. Das ist Punkt 2. Für g wie in Punkt 3 ist z^i g ∈ C_{ε−1−i} ∖ C_{ε−i} für 0 ≤ i ≤ ε − 1, denn z^{ε−i}·z^i g = z^ε g ∉ C. Diese Vektoren vertreten also die Quotienten C_{ε−1−i}/C_{ε−i} der Reihe nach.

**hergeleitet (Anwendung).** Ist I ein Ausnahmeblock mit d_I = 2 und Δ_I = 1, 𝒜_I = ⟨1, z⟩, so erfüllt C = D_I die Voraussetzung, und G_I = C + zC. Mit b = dim G_I und c_∞ = dim C_∞ ist **b = c_∞ + ε + 1**.

### 4.2 Übersetzung in Ausgabeformen

**hergeleitet.** Schreibe q_x|_I = α_I(x)·1 + β_I(x)·z mit Linearformen α_I, β_I auf X_F; ihr gemeinsamer Kern ist N_I. Für v ∈ 𝒦^⊥ ist die zugehörige Form φ_v(x ⊗ y) = ⟨v, q_x D_y⟩. Setze ψ_i(y) = ⟨z^i g, D_y⟩ für 0 ≤ i ≤ ε + 1. Dann ist

- φ_{z^i g} = α_I ⊗ ψ_i + β_I ⊗ ψ_{i+1} für 0 ≤ i ≤ ε,
- φ_v = (α_I + λβ_I) ⊗ ψ_v für v ∈ C ∩ F^{I_λ}.

Der Blockteil R_I von R ist also R_inv ⊕ R_RS. R_inv besteht aus Rang-1-Formen, deren linke Faktoren auf der Geraden ⟨α_I, β_I⟩ liegen; er ist die Skalarerweiterung eines Raums über K: Es ist C ∩ F^{I_λ} = 𝒦^⊥ ∩ F^{I_λ}, weil 𝒜 einen Vektor mit Träger in einer Niveaumenge nur skaliert, und 𝒦^⊥ ∩ F^{I_λ} = Ŵ*(H₀(I_λ) ⊗ F). R_RS = span{α_I ⊗ ψ_i + β_I ⊗ ψ_{i+1} : 0 ≤ i ≤ ε} ist, als Raum von 2 × m-Matrizen gelesen, ein einziger Kronecker-Block; nur dieser Teil kann sich mit dem Punkt bewegen.

**hergeleitet relativ zu (MM) (kleine Verschärfung, für keine Schwelle benutzt).** Im Mehrschnitt von `chatgpt-mehrschnitt-delta-eins.md` §2 zählen die konstanten Teile (gewöhnliche Blöcke und R_inv) einmal, R_RS zweimal. Bei ⟨3,3,m⟩ und Δ = 1 folgt auf einer Ebene, die eine konstante Klasse γ tötet,

**ε + 1 ≥ 2m − j − 2t + b_γ.**

Das ersetzt b ≥ 2m − j − 2t + b_ν aus `chatgpt-333-schwelle-16.md` (K): Nicht der ganze Block muss groß sein, sondern sein Reed–Solomon-Stück.

## 5. Der neue Filter: Rückkehrrang gegen rechten Träger

### 5.1 (RT): Rückkehr-Träger-Schranke

**(RT) hergeleitet.** Sei x ∈ X_F, x ≠ 0, und I ⊆ Z(x) eine Menge von Koordinaten, auf denen q_x verschwindet. Dann ist

**a·k(I) ≤ rk pr_I(B) ≤ rk F_x ≤ ρ.**

Herleitung in zwei Schritten.

Schritt 1, rk pr_I(B) ≤ rk F_x. Der Kern von F_x ist {η : q_x B_η ∈ B} und nach (SN) isomorph zu q_xB ∩ B. Jedes Element von q_xB verschwindet auf I. Also liegt q_xB ∩ B in B ∩ ker pr_I, und dieser Raum hat die Dimension b − rk pr_I(B). Das ist der Schluss von S1 (1), rückwärts gelesen, und Dots (R) aus `chatgpt-333-schwelle-16.md` §2.

Schritt 2, a·k(I) ≤ rk pr_I(B). Sei φ ∈ H₀(I), x′ ∈ X_K, p′ ∈ V_K*. Die Brent-Gleichung mit dem linken Eingang x′p′ und beliebigem rechten Eingang M gibt

φ(x′ ⊗ p′M) = Σ_{t ∈ I} φ(O_t) α_t(x′p′) β_t(M),

denn außerhalb von I ist φ(O_t) = 0. Links steht, als Linearform in M, der Tensor p′ ⊗ φ(x′, ·). Also enthält span_K{β_t : t ∈ I} den Raum V_K* ⊗ U* mit U* = rechter Träger von H₀(I). Nach Skalarerweiterung und Einschränkung auf T ⊗ Y_F bleibt T* ⊗ U*_F von der Dimension a·k(I). Die Dimension von span{β_t|_{T ⊗ Y} : t ∈ I} ist rk pr_I(B), weil B aus den rohen β_t besteht. Das ist der Trägerschritt aus `chatgpt-333-schwelle.md` §3 (dort für einen Block, von Opus gegengelesen), hier für eine beliebige Koordinatenmenge.

**hergeleitet (Fassung für Blöcke).** Sei 𝒞 eine Menge von Blöcken mit Σ_{ν ∈ 𝒞} d_ν ≤ d. Dann ist ⋂ N_ν ≠ 0, also gibt es x ≠ 0 mit q_x = 0 auf I = ⋃ I_ν. Wegen G_ν ⊆ 𝒦^⊥ ∩ F^{I_ν} liegt der Blockteil R_ν in H₀(I_ν) ⊗ F ⊆ H₀(I) ⊗ F. Mit U_ν* = rechter Träger von H₀(I_ν) folgt

**a·dim(Σ_{ν ∈ 𝒞} U_ν*) ≤ ρ.** (RT-𝒞)

**hergeleitet (Probe an Bekanntem).** Bei der Schulmethode sind die Klassen die n Zeilen, jede mit rechtem Träger Y*, und ρ = am: (RT-𝒞) ist für d Klassen scharf. Das Gegenmodell aus `versuche/V-NPM-kneser-rest-gross-j.md` (m + d Rang-1-Paare in allgemeiner Lage) hat d Paare in einer Hyperebene mit unabhängigen rechten Faktoren, braucht also ρ ≥ ad. Das passt zu (CH) und erklärt, warum es die Restprofile mit ρ = d + u nicht darstellt: Die Segre-Bedingungen sehen ρ nicht.

### 5.2 (RI): Rechtsinzidenz

**(RI) hergeleitet.** Sei Ψ ⊆ Y_F* der rechte Träger von R, ψ = dim Ψ. Dann ist

**B_* ≥ a(m − ψ) + min(d, a(m − ψ)).**

Herleitung. Sei Y₀ ⊆ Y der Annullator von Ψ, dim Y₀ = m − ψ. Jede Form aus R verschwindet auf X ⊗ Y₀, also verschwindet R ⊗ T* auf X ⊗ T ⊗ Y₀. Der Zeilenraum von M enthält R ⊗ T* mit Kodimension B_*. Die Einschränkung M₀ von M auf X ⊗ T ⊗ Y₀ hat daher höchstens den Rang B_*. Ihr Bild ist 𝒜B′ mit B′ = B(T ⊗ Y₀), dim B′ = a(m − ψ) =: b′. Sei c = min(d, b′). Wähle c Koordinaten, auf die B′ surjektiv projiziert, und x ≠ 0 mit q_x = 0 auf ihnen (c ≤ d < n). Nach (SN) ist dim q_xB′ = b′, und q_xB′ ∩ B′ hat höchstens die Dimension b′ − c. Also rk M₀ ≥ dim(B′ + q_xB′) ≥ b′ + c.

**hergeleitet (Einordnung).** (KD) und (K-DG) töten Formen von R durch gemeinsame Nullstellen der linken Faktoren (Segre-Inzidenz in x). (RI) tötet sie durch den Annullator der rechten Faktoren. Das lohnt nur, wenn der rechte Träger klein ist; genau das liefert (RT) bei kleinem ρ. Gleichwertig ist l ≥ a(j − ψ) + min(d, a(m − ψ)). Bei der Schulmethode ist ψ = m, B_* = 0, und (RI) ist scharf.

### 5.3 Wie groß kann der rechte Träger sein?

**hergeleitet.** Sei κ = ⌊ρ/a⌋. Es ist Ψ ⊆ Σ_ν U_ν* ⊗ F über alle Blöcke.

(G1) **Gewöhnliche Blöcke.** Ist κ ≤ d − 1, so ist dim Σ_{ν gewöhnlich} U_ν* ≤ κ. Denn sonst wähle nacheinander gewöhnliche Blöcke, von denen jeder die Summe echt vergrößert; nach höchstens κ + 1 ≤ d Blöcken hat die Summe mindestens die Dimension κ + 1. Für diese Blöcke ist Σ d_ν ≤ d, und (RT-𝒞) gibt a(κ + 1) ≤ ρ, gegen die Wahl von κ.

(G2) **Ein Ausnahmeblock E mit d_E ≤ d.** Es ist k_E = dim U_E* ≤ κ. Ist d_E + κ + 1 − k_E ≤ d, so gibt dasselbe Auffüllen, mit E begonnen, dim(U_E* + Σ_{gew.} U_ν*) ≤ κ. Sonst ist k_E ≤ d_E + κ − d, und die Summe hat nach (G1) höchstens die Dimension k_E + κ. Zusammen, für κ ≤ d − 1:

dim(U_E* + Σ_{gew.} U_ν*) ≤ κ + max(0, min(κ, d_E + κ − d)).

(G3) **Jeder weitere Ausnahmeblock** mit d_ν ≤ d trägt höchstens κ bei.

Ein Ausnahmeblock mit d_ν = n hat N_ν = 0 und entzieht sich (RT). Er braucht nach (BLOCK) Δ ≥ d.

### 5.4 Anwendung auf L1, L3 und L2

**übernommen (`opus-ch-luecken.md` §§4 bis 6 und Anhang B; (BLOCK) aus `antigravity-stapleton-potential.md` §2.1.1).** Die Restprofile (u, δ, q, l, k, h, w; σ_w, B_*) für die Länge (n+p)m + d; Δ ≤ σ_w; Σ_ν (d_ν − 1) ≤ Δ.

**hergeleitet.**

| Lücke | Format | ρ, κ | Δ und Blöcke | ψ ≤ | (RI) verlangt B_* ≥ | Restprofile haben B_* ≤ |
|---|---|---|---|---:|---|---:|
| L3 | ⟨5,3,m⟩, d = 4, a = 2 | ρ = 4, κ = 2 | Δ = 0 | 2 | 2(m − 2) + 4 = 2m | 6 |
| L3 | | | Δ = 1, ein Zweierblock: 2 + max(0, min(2, 0)) | 2 | 2m | 6 |
| L1 | ⟨4,3,m⟩, d = 3, a = 2 | u = 0: ρ = 3, κ = 1 | Δ = 0 | 1 | 2(m − 1) + 3 | 5 |
| L1 | | | Δ = 1, ein Zweierblock | 1 | 2m + 1 | 5 |
| L1 | | | Δ = 2: ein Zweierblock 1; ein Dreierblock 1 + 1; zwei Zweierblöcke 1 + 0 + 1 | 2 | 2m − 1 | 3 |
| L1 | | u ∈ {1, 2}: ρ ∈ {4, 5}, κ = 2 | Δ = 0 | 2 | 2m − 1 | 5 |
| L1 | | | Δ = 1, ein Zweierblock: 2 + max(0, min(2, 1)) | 3 | 2(m − 3) + 3 = 2m − 3 | 5 |
| L2 | ⟨4,4,m⟩, d = a = 3 | ρ = 3, κ = 1 | Δ = 0 | 1 | 3(m − 1) + 3 = 3m | 3 |

In jeder Zeile ist κ ≤ d − 1, jeder Ausnahmeblock hat d_ν ≤ d, und für m ≥ 5 ist a(m − ψ) ≥ d. Für m ≥ 5 (L2: m ≥ 6) ist die verlangte Schranke in jeder Zeile größer als das größte B_* der Liste: 2m ≥ 10 > 6; 2m − 3 ≥ 7 > 5; 3m ≥ 18 > 3. In L1 kommt σ_w = 2 nur bei u = 0 vor, und die Profile mit u = 3 streicht die Liste selbst schon durch (KZ) 5 und (KZ-Q).

**hergeleitet relativ zu den genannten Eingängen.** Kein Restprofil von L1, L2 oder L3 ist für irgendein m seines Bereichs mit (RT) und (RI) verträglich. Trägt das, so gilt über jedem Körper K:

- **R_K(⟨4,3,m⟩) ≥ 7m + 4 für jedes m ≥ 5** (bisher ab m = 13),
- **R_K(⟨5,3,m⟩) ≥ 8m + 5 für jedes m ≥ 5** (bisher ab m = 14),
- R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6 auf einem zweiten Weg, der (MS4) nicht benutzt.

Benutzt werden: die Normalform S1 mit (SN) und (5), dazu der Schluss von S1 (1), den (RI) wiederholt; die Restlisten mit allen Werkzeugen, die sie erzeugen; (BLOCK), also Mirandola–Zémor Lemma 2.7, Lemma 2.10 und Satz 3.3, und Δ ≤ σ_w; (RT), (RI) und §5.3. Nicht benutzt werden (MS4), (MM), (M), Lemma A, Lemma B und (SÄT).

**hergeleitet (warum das vorher niemand sah, als Plausibilitätsprüfung).** (R) entstand am Abend des 17.12. für ⟨3,3,m⟩, wo der Rückkehrrang h mit m wächst und (R) nur eine von mehreren Ungleichungen ist. In L1 bis L3 ist ρ ≤ 5 eine Konstante, und dieselbe Ungleichung wird zur stärksten im Profil. `versuche/V-NPM-kneser-rest-gross-j.md` vermerkt, es brauche für den Zweig l ≥ ad ein Werkzeug, das die Struktur von P = 𝒜B benutzt; (RT) ist ein solches, denn es liest ρ.

**offen (Vorbehalt).** Ein Schluss, der drei Lücken auf einmal für alle m leert, ist entweder richtig oder hat einen Fehler an einer Stelle, die alle drei trifft. Die Stellen, an denen ich einen Fehler am ehesten erwarten würde, stehen in §10. Die Rechnung in §9 prüft (RT) und (RI) an 180 Läufen, aber kein echtes Verfahren liegt in der Nähe der Restprofile: Überall ist ρ groß.

## 6. ⟨3,3,m⟩ unter 16

### 6.1 Der Rand m = 15, Δ = 0, t = 5, j = 21

**hergeleitet (Gestalt des Rands).** Aus g + 2ε₁ + 2Δ + t = 8 mit Δ = 0, t = 5 und g ≥ 3 folgt g = 3, ε₁ = 0. Aus t = 2m + l − 2j folgt l = 17 = m + 2, also **P = 𝒦**. Weiter h = 10 und s = 20. Nach Lemma A ist R konstant, R = ⊕_γ ℓ_γ ⊗ Ψ_γ über die Klassen mit konstanten linken Formen ℓ_γ ∈ X_K*; Punkte der dualen projektiven Ebene. Die Kürzung aus `chatgpt-333-schwelle-16.md` §1 ist nur dann nicht verletzt, wenn jede Klasse das Gewicht b_γ = 1 hat: **21 Klassen vom Gewicht 1, mit paarweise verschiedenen ℓ_γ**, und für jede Klasse γ₀ bleiben die 20 übrigen Formen auf ker ℓ_{γ₀} ⊗ Y unabhängig. Wegen P = 𝒦 ist außerdem b_γ = |I_γ| − rk pr_{I_γ}(J) für jede Klasse, und Σ_γ rk pr_{I_γ}(J) = N − j = 71.

**hergeleitet (warum die Critical-Pair-Theorie hier nichts sagt).** Es gibt keinen Ausnahmeblock (§3.3). (𝒜, J) ist maximal weit von kritisch entfernt (§3.4). Die Konduktorkette C_k ist durch (L12) und (MAC2) beschränkt, aber g = 3 erlaubt Schichten der Größe 3, 4, 5, 6, …, und (AS) verbietet erst C₆ ≠ 0; s = 20 passt hinein.

**hergeleitet (was (RT) und (RI) hier geben).** (RI) mit a = d = 2 und B_* = t = 5 gibt 2(m − ψ) + min(2, 2(m − ψ)) ≤ 5, also ψ ≥ m − 1 = 14: Die 21 rechten Faktoren spannen fast ganz Y*. (RT) gibt für die Klassen auf einer Geraden Λ der dualen Ebene 2·dim Σ_{γ ∈ Λ} Ψ_γ ≤ rk F_x ≤ h = 10, also höchstens 5 unabhängige rechte Faktoren je Gerade. 21 Punkte in allgemeiner Lage mit 14 unabhängigen rechten Faktoren erfüllen beides. **Kein Widerspruch; der Rand bleibt offen.**

**offen.** Der Rand ist ein echter Gleichstand der Zählungen, kein Brent-Gegenmodell. Um ihn zu schließen, bräuchte es eine Aussage, die P = 𝒦 ausnutzt, oder eine obere Schranke für rk F_x an besonderen Stellen x, die unter h liegt.

### 6.2 Der Rand m = 15, Δ = 1, t = 3

**hergeleitet relativ zu `chatgpt-333-schwelle-16.md` §2 und `chatgpt-333-unter-28.md` §2.** Mit t = 3 ist j ≤ 22 und 2m − j − 2t ≥ 2. Die Kette h = j − m + 3 ≥ 2k ≥ 2(b + (2m − j − 2t)) ≥ 4(2m − j − 2t) + 2 ist bei m = 15 nur mit Gleichheit erfüllbar: j = 22, l = 17 (wieder P = 𝒦), b = 3, k = 5, alle gewöhnlichen Klassen vom Gewicht 1. Mit §4.2 folgt ε + 1 ≥ 2 + 1 = 3 = b, also c_∞ = 0 und ε = 2: **Der Ausnahmeblock ist ein reiner Reed–Solomon-Block, G_I = ⟨g, zg, z²g⟩, daneben 19 Klassen vom Gewicht 1.** Seine konstante Hülle hat die Dimension h_I ≥ 6: Bei h_I = 5 = k wäre das Büschel der Kontraktionen quadratisch, und das Determinantenargument aus `chatgpt-333-unter-28.md` §2 gäbe einen Widerspruch.

**offen.** Auch hier kein Widerspruch. (KRO) macht den Rand anschaulich, schließt ihn aber nicht.

## 7. Rückfall, falls (RT) nicht trägt: Kürzung an einem Flach

**hergeleitet relativ zu (MS4) (`chatgpt-l2-restprofile.md` §2, gegengelesen), unabhängig von §5.** Bei Δ = 0 ist R = ⊕_γ ℓ_γ ⊗ Ψ_γ. Ein konstanter Unterraum E ⊆ X_K der Dimension a tötet jede Klasse, deren ℓ_γ in E^⊥ liegt, und E^⊥ hat die Dimension n − a. Also kann man n − a Klassen zugleich töten, nicht nur eine wie bei n = 3:

a·m ≤ j − (n − a) + a·B_*, sofern es mindestens n − a Klassen gibt; sonst m ≤ B_*.

Für a = 2 heißt das m ≤ w + 2B_* − (n − 2). Über die Restlisten gerechnet (§9): Δ = 0 überlebt in L1 und in L3 nur bis m = 10, statt bis 12 und 13. Zusammen mit Dots Schwellen für Δ ≥ 1 (L1 bis 11, L3 bis 9) fiele L1 ab m = 12 und L3 ab m = 11. Das ist die Verallgemeinerung von `chatgpt-333-schwelle-16.md` §1 auf n > 3 und kostet keinen neuen Eingang.

## 8. Gescheiterte Ansätze

Hier statt in `versuche/`, weil ich genau eine Datei liefere.

1. **Satz 2.12 direkt auf (𝒜, D^∨) anwenden.** Gescheitert an der Voraussetzung: PMDS verlangt Δ = d und ein MDS-Produkt (§3.2). In den offenen Profilen ist Δ < d.
2. **Vosper (Satz 4.2) auf die Ausnahmeblöcke.** Gescheitert, weil 𝒜_ν nicht MDS ist, sobald zwei Koordinaten des Blocks gleichartig sind. Die Kronecker-Fassung (KRO) ersetzt den Satz für d_ν = 2. Für d_ν = 3 habe ich nichts: Der Raum C mit dim(𝒜_ν C) = dim C + 2 bei dim 𝒜_ν = 3 ist ein Netz statt eines Büschels, und für Netze kenne ich keine Normalform, die der Kronecker-Form entspricht.
3. **Balandraud-Fassung nach Bachoc–Serra–Zémor** (der stabilisierende Teilkörper hängt nur von S ab). Gescheitert an der Übertragung: Die Arbeit behandelt Körpererweiterungen. In F^N wären die Kandidaten für den gemeinsamen Stabilisator die Flachs der linken Punktkonfiguration; dass kleine Produkte auf solchen Flachs leben, sagt (BLOCK) schon. Einen Satz, der daraus eine von D^∨ unabhängige Blockstruktur macht, habe ich weder gefunden noch bewiesen.
4. **Iterierte Konduktoren als neue Invariante.** D^∨_k = Cond(𝒜^k, 𝒦^⊥) fällt bis zum größten 𝒜-invarianten Teil von 𝒦^⊥; Δ = 0 heißt, dass die Kette nach einem Schritt steht. Die Sättigung J̃ = Cond(𝒜, P) ⊇ J hat kein größeres l als J, aber ich kann (SN) für J̃ nicht zeigen. Kein Ertrag außer dem Wörterbuch in §2.1.
5. **Das Reed–Solomon-Stück im Mehrschnitt ausnutzen, um ⟨3,3,m⟩, Δ = 1 unter 16 zu drücken.** Ergibt nur ε + 1 ≥ 2m − j − 2t + b_γ (§4.2). Bei m = 15 ist das mit Gleichheit erfüllbar (§6.2).
6. **Den Rand m = 15, Δ = 0 mit (RT) auf der zweiten Stufe der Kette schließen.** Für x ≠ 0 ist rk pr_{Z(x)}(C₀) ≤ dim C₀/C₁ ≤ g = 3 (derselbe Schluss wie (RT), auf C₀ statt J angewandt). Das ist eine starke Aussage über C₀, aber die untere Schranke für rk pr_I(C₀) aus dem Trägerschritt verliert die Kodimension h = 10 von C₀ in J und gibt nur höchstens 6 unabhängige rechte Faktoren je Gerade. Kein Widerspruch.
7. **(RT) und (RI) je Kanal.** Ein Kanal hat a = 1; die Summe über die Kanäle gibt dieselben Ungleichungen wie der ganze Schnitt.

## 9. Rechnungen

**gerechnet (Stimmigkeitsprobe, kein Beweis).** Alle Rechnungen modulo 2³¹ − 1 an Zufallsstellen, Python 3 mit numpy, je zwei Zufallsstellen pro Orientierung. Laufzeit zusammen unter einer Minute.

**Block 1: (SÄT), (KRO), (RT), (RI) an Zerlegungen.** Programm in Anhang A; es benutzt `erkundung/innere-dimension-drei-programme/schnitt.py`. Eingaben:

- zwölf Katalogdateien von `https://fmm.univ-lille.fr/<Format>_tensor.mpl.bz2` für 3x3x3, 3x3x4, 3x3x5, 3x3x6, 3x4x4, 3x4x5, 3x4x6, 3x5x5, 4x4x4, 4x4x5, 4x5x5, 5x5x5 (abgerufen am 17.12.2026, nach Abschnitt 11.3 des Protokolls nicht ins Repo gelegt);
- `verfahren/4x2x4-r26-s001.json` und die vier Dateien `verfahren/3x2x{5,6,7,8}-…-hk71.json`;
- die Schulmethode für vier Formate, Strassen ⊗ Strassen, Strassen in sechs Formate eingebettet;
- zehn künstliche Verfahren („gadget“): In der Schulmethode werden für zwei, drei oder vier Zeilen und eine oder zwei Spalten die Produkte A_{ij}B_{jc} durch die Produkte mit den linken Faktoren A_{ij} und Σ_i A_{ij} ersetzt, mit zufälliger Verteilung auf die Ausgaben. Das erzeugt Ausnahmeblöcke.

Jede Datei in jeder Orientierung mit innerer Dimension mindestens 3 und n ≥ 2: **180 Läufe, keine Verletzung.** Geprüft wird je Lauf:

- (SÄT): Stab(D^∨) = Stab(G) als Zerlegungen; D^∨ ist die direkte Summe seiner Blockteile; Δ = Σ Δ_ν; Δ_ν = 0 genau bei d_ν = 1; Δ_ν ≥ d_ν − 1.
- (KRO): für jeden Block mit d_ν = 2 die Kette C_k; bei Δ_ν = 1 sind alle Schritte 1.
- (RT): für jeden Block mit d_ν ≤ d und für bis zu zwölf zufällige Mengen von Blöcken mit Σ d_ν ≤ d ein x im gemeinsamen Nullraum; geprüft wird a·k ≤ rk pr_I(B) ≤ rk F_x ≤ ρ. Zusammen 2558 Prüfungen, davon 238 mit Gleichheit a·k = rk F_x bei k > 0.
- (RI): wo ψ < m ist, wird rk M₀ berechnet und a(m − ψ) + min(d, a(m − ψ)) ≤ rk M₀ ≤ B_* geprüft; 34 Läufe. In zehn davon (fünf Orientierungen) ist rk M₀ = B_*, die obere Schranke also scharf.

Was die Läufe enthalten: 134 mit j > 0; 20 mit Δ > 0, alle künstlich; 26 Ausnahmeblöcke (16 mit d_ν = 2 und Δ_ν = 1, acht mit d_ν = 3 und Δ_ν = 2, zwei mit d_ν = 4 und Δ_ν = 3). Jeder Ausnahmeblock ist Kneser-kritisch. In keinem Zweierblock ist z injektiv (9 oder 12 Koordinaten, nach Bauart drei Werte).

**Was die Probe nicht deckt.** Kein Katalogverfahren hat Δ > 0. Die künstlichen Verfahren haben B_* = 0 und großes ρ. Kein Lauf liegt nahe an einem Restprofil. Das einzige echte Verfahren mit Ausnahmeblock, das der Prüfstand `opus-pruefstand-lemmata.md` fand (V12, ⟨8,3,6⟩), stammt aus einem fremden Repo, das diese Sitzung nicht lesen durfte.

**Block 2: (SÄT) und (KRO) abstrakt.** Programm in Anhang C: zufälliges 𝒜 mit 1 ∈ 𝒜 und linken Punkten auf einer Geraden mit Wiederholungen, 𝒦^⊥ mit eingepflanzten Reed–Solomon-Stücken (ε bis 3), invarianten Vektoren und Zufallsvektoren. 20 Läufe, keine Verletzung. Es treten Blöcke mit c_∞ bis 4 und ε bis 3 auf, stets b = c_∞ + ε + 1.

**Block 3: Restlisten.** Programm in Anhang B. Es liest die Profile aus Anhang B von `opus-ch-luecken.md`, bildet für jedes m des Bereichs, jedes Δ ≤ σ_w und jede zulässige Menge von Ausnahmeblöcken die Schranke für ψ nach §5.3 und prüft (RI). Ergebnis:

```
L1 format <4,3,m>: rest profiles read: 74; largest psi bound used: 3; m with a survivor: none
   fallback, Delta = 0 not excluded up to m = 12 by (MS4), up to m = 10 by the flat cut
L2 format <4,4,m>: rest profiles read: 2; largest psi bound used: 1; m with a survivor: none
L3 format <5,3,m>: rest profiles read: 13; largest psi bound used: 2; m with a survivor: none
   fallback, Delta = 0 not excluded up to m = 13 by (MS4), up to m = 10 by the flat cut
```

74 ist die Zahl aller Zeilen mit der Marke „rest“ in L1, also die 65 Profile für m ≥ 10 und die, die nur bei kleinerem m auftreten. Das Programm prüft Arithmetik, nicht die Lemmata.

**Block 4: Rückfall (§7).** Dasselbe Programm, jeweils die zweite Ausgabezeile: m ≤ w + 2B_* gegen m ≤ max(w + 2B_* − (n − 2), B_*). L1 von 12 auf 10, L3 von 13 auf 10. Die alten Zahlen 12 und 13 stimmen mit dem Nachtrag 17.12., 18:20 der Lesenotiz überein.

## 10. Punkte zum gezielten Gegenlesen

In der Reihenfolge, in der ein Fehler am meisten kosten würde.

1. **(RT), Schritt 2.** Enthält span_K{β_t : t ∈ I} wirklich V_K* ⊗ U*, für eine beliebige Koordinatenmenge I und alle φ ∈ H₀(I)? Benutzt wird nur φ(O_t) = 0 außerhalb von I. Und: Ist die Dimension von span{β_t|_{T ⊗ Y_F} : t ∈ I} gleich rk pr_I(B), mit dem rohen B aus S1?
2. **(RT), Schritt 1.** dim ker F_x = dim(q_xB ∩ B), und q_xB ∩ B ⊆ ker pr_I. Ist ρ in den Restlisten wirklich max_x rk F_x über alle x ∈ X_F, sodass rk F_x ≤ d + u auch an der besonderen Stelle x gilt?
3. **(RI).** Hat die Einschränkung von M auf X ⊗ T ⊗ Y₀ höchstens den Rang B_*? Benutzt wird S1 (5) in der Form R ⊗ T* ⊆ row M mit Kodimension genau B_* = b + l − a·j. Und der Zusatzterm min(d, a(m − ψ)): Er entscheidet in L1 den Fall m = 5.
4. **§5.3, (G2).** Die Fallunterscheidung für den Ausnahmeblock, vor allem L1 mit κ = 2 und k_E = 1, wo ψ = 3 möglich bleibt.
5. **§5.4.** Vollständigkeit der Blockfälle je Δ (aus Σ (d_ν − 1) ≤ Δ), dass kein Ausnahmeblock d_ν = n hat, und dass die Restlisten ρ = d + u, σ_w und B_* so führen, wie hier gelesen.
6. **R_ν ⊆ H₀(I_ν) ⊗ F.** Dass der Blockteil von R Träger in I_ν hat und dass H₀(I_ν) über K definiert ist.
7. **(SÄT) (a)** und die Folgerung, dass D^∨ immer zerfällt.
8. **(KRO)** und die Übersetzung in §4.2.
9. **§3.2.** Der Schluss PMDS ⟹ Δ = d.
10. **§6.** Die Gestalt der beiden Ränder bei m = 15.

## 11. Grenzen und Offenlegung

- Eine Sitzung, kein Subagent, keine Anfrage an ein Fremdmodell, kein Lean.
- Ins Projektgedächtnis habe ich nichts geschrieben, und mir wurde daraus nichts eingeblendet.
- Die Eingänge (S1, die Restlisten, (BLOCK), der Trägerschritt, die Berichte zu ⟨3,3,m⟩) habe ich benutzt, nicht gegengelesen. Die Aussagen in §5.4 sind nur so gut wie sie.
- S2 habe ich nicht gelesen. Eine Textsuche nach „rechter Träger“ und „Rückkehrbilanz“ in `erkundung/format-npm/` findet nur die Berichte zu ⟨3,3,m⟩ und die Lesenotiz. Ob (RT) oder (RI) anderswo in anderer Form steht, weiß ich nicht.
- Literatur habe ich nur in den drei genannten Arbeiten gelesen. Ob es seit 2015 eine Klassifikation kritischer Paare ohne MDS-Voraussetzung gibt (das „Kemperman-Gegenstück“ aus Mirandola–Zémor §6), habe ich nicht gesucht.
- Die Katalogdateien für §9 liegen nicht im Repo.
- Zur Frage aus der Notiz zu Gemini, ob Peng–Wus Konduktoren dasselbe sind wie (KD)/(BLOCK): nicht untersucht. Nach §2.1 ist D^∨ jedenfalls ein Konduktor im üblichen Sinn.

## Anhang A: Programm zu Block 1 (`cp.py`)

Aufruf: `python3 -I cp.py <Pfad zu erkundung/innere-dimension-drei-programme> <Dateien …>`.

```python
#!/usr/bin/env python3
"""Checks for erkundung/format-npm/fable-critical-pairs.md.

Outside the stages, unverified, no status. Computation on examples modulo p = 2^31 - 1, no proof.
Needs schnitt.py from erkundung/innere-dimension-drei-programme (path as first argument).

S1 normal form of <n,p,m> at a random point (a = p - 1, d = n - 1):
  A = span(q_x), B = b(U) raw, Khat = ker(W diag(u)), D = (A Khat)^perp, G = A D,
  j = dim G, Delta = j - dim D, Bstar = a m + l - a j, rho = max rank of F_x.
Checked per orientation:
  SAT   Stab(D) = Stab(G); D = sum of D cap F^I over the blocks I of Stab(G); Delta = sum Delta_nu;
        Delta_nu = 0 iff d_nu = 1; Delta_nu >= d_nu - 1                         (section 2)
  KRO   for blocks with d_nu = 2: chain C_k of D_nu under z, C = C_inf + <g, .., z^(eps-1) g>  (section 4)
  R     for a block nu with d_nu <= d and x in its null space:
        rank F_x >= rank pr_I(B) >= a k_nu, k_nu = right support of the constant hull; rank F_x <= rho  (section 5)
  RC    the same for random collections of blocks with sum d_nu <= d
  Y0    psi = right support of S' = (What^*)^-1 G:  a(m - psi) + min(d, a(m - psi)) <= rank M|X(x)T(x)Y0 <= Bstar
"""
import sys
import numpy as np

sys.path.insert(0, sys.argv[1])
import schnitt as sc  # noqa: E402

P = sc.P
rank, nullspace, modmat, echelon = sc.rank, sc.nullspace, sc.modmat, sc.echelon


def inv(x):
    return pow(int(x), P - 2, P)


def colspace(mat):
    """Basis (columns) of the column space."""
    if mat.shape[1] == 0:
        return mat
    red, piv = echelon(mat.T.copy())
    return red[:len(piv)].T.copy()


def perp(mat, nrows):
    """Columns spanning {f : f^T mat = 0}."""
    if mat.shape[1] == 0:
        return np.eye(nrows, dtype=np.int64)
    return nullspace(mat.T.copy())


def mul(vecs, mats):
    """Span of all products v . w (columns)."""
    out = [(v[:, None] * mats) % P for v in vecs.T]
    return colspace(np.hstack(out)) if out else mats[:, :0]


def restrict_to(basis, idx, nrows):
    """Basis of span(basis) cap F^idx (vectors supported on idx)."""
    if basis.shape[1] == 0:
        return basis
    rest = np.array([i for i in range(nrows) if i not in set(idx)], dtype=int)
    if rest.size == 0:
        return basis
    co = nullspace(basis[rest, :])
    return colspace(modmat(basis, co)) if co.shape[1] else basis[:, :0]


def stab_blocks(gb, nrows, rng):
    """Stabiliser algebra of span(gb) inside F^supp: returns (dim, blocks as lists of coordinates)."""
    supp = [i for i in range(nrows) if np.any(gb[i])]
    if not supp:
        return 0, []
    h = perp(gb, nrows)                                  # columns: parity checks
    rows = []
    for g in gb.T:
        rows.append((h.T * g[None, :]) % P)              # (checks) x N : c -> h^T (c . g)
    cond = np.vstack(rows)[:, supp]
    st = nullspace(cond)                                 # stabiliser restricted to supp
    c = modmat(st, rng.integers(1, P, size=(st.shape[1], 1), dtype=np.int64))[:, 0]
    groups = {}
    for pos, val in zip(supp, c):
        groups.setdefault(int(val), []).append(pos)
    blocks = list(groups.values())
    assert len(blocks) == st.shape[1], 'stabiliser is not spanned by projectors?'
    return st.shape[1], blocks


def check(name, n, p, m, u, v, w, seed, out):
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    a, d = p - 1, n - 1
    ax, b, wmat, z, basis = sc.make_slice(n, p, m, u, v, w, rng)
    bdim = a * m
    u0 = ax[:, 0]
    u0inv = np.array([inv(x) for x in u0], dtype=np.int64)
    q = (ax * u0inv[:, None]) % P                         # r x n, column 0 = 1
    dy = v[:, 0, :] % P                                   # r x m : D_y, raw beta_t(e_1 y^T)
    what = (wmat * u0[None, :]) % P
    kh = nullspace(what)                                  # Khat
    ak = mul(q, kh)
    dv = perp(ak, r)                                      # D = (A Khat)^perp
    g = mul(q, dv) if dv.shape[1] else dv
    j, dd = g.shape[1], dv.shape[1]
    delta = j - dd
    pm = mul(q, b)
    l = pm.shape[1] - bdim
    bstar = bdim + l - a * j
    xr = rng.integers(1, P, size=(n, 1), dtype=np.int64)
    qx = modmat(q, xr)[:, 0]
    rho = rank(np.hstack([b, (qx[:, None] * b) % P])) - bdim
    ok = True
    notes = []

    def fail(msg):
        nonlocal ok
        ok = False
        notes.append('FAIL ' + msg)

    if bstar < 0:
        fail('Bstar < 0')
    # ---- SAT
    nblk, blocks = stab_blocks(g, r, rng) if j else (0, [])
    nblk_d, blocks_d = stab_blocks(dv, r, rng) if dd else (0, [])
    if j:
        # Stab(D) = Stab(G): compare partitions (D may have smaller support: compare on supp G)
        sg = sorted(sorted(x) for x in blocks)
        sd = sorted(sorted(x) for x in blocks_d)
        if sg != sd:
            fail('Stab(D) != Stab(G)')
    info = []
    sum_d = 0
    sum_delta = 0
    for blk in blocks:
        gnu = restrict_to(g, blk, r)
        dnu = restrict_to(dv, blk, r)
        dn = rank(q[blk, :])
        bnu, cnu = gnu.shape[1], dnu.shape[1]
        sum_d += cnu
        sum_delta += bnu - cnu
        if (bnu - cnu == 0) != (dn == 1):
            fail('Delta_nu = 0 iff d_nu = 1')
        if bnu - cnu < dn - 1:
            fail('Kneser on block')
        # constant hull: Khat^perp cap F^blk, right support
        hull = restrict_to(perp(kh, r), blk, r)
        forms = []
        for c in range(n):
            forms.append(modmat(((hull * q[:, [c]]) % P).T, dy))     # h x m : phi_v(x_c, .)
        knu = rank(np.vstack(forms)) if hull.shape[1] else 0
        # for d_nu = 2: is z injective on the block (is A restricted to the block MDS)?
        zinj = None
        if dn == 2:
            xz = rng.integers(1, P, size=(n, 1), dtype=np.int64)
            zz = modmat(q[blk, :], xz)[:, 0]
            zinj = len(set(int(t) for t in zz)) == len(blk)
        info.append(dict(blk=blk, d=dn, b=bnu, c=cnu, h=hull.shape[1], k=knu, zinj=zinj, gnu=gnu, dnu=dnu))
    if j and sum_d != dd:
        fail('D is not the direct sum of its block parts')
    if j and sum_delta != delta:
        fail('Delta != sum Delta_nu')
    # ---- KRO for d_nu = 2
    kro = []
    for it in info:
        if it['d'] != 2:
            continue
        blk = it['blk']
        xz = rng.integers(1, P, size=(n, 1), dtype=np.int64)
        zz = modmat(q, xz)[:, 0]
        cur = it['dnu']
        dims = [cur.shape[1]]
        while True:
            # next: {v in cur : z v in cur}
            if cur.shape[1] == 0:
                break
            hh = perp(cur, r)
            co = nullspace(modmat(hh.T, (zz[:, None] * cur) % P))
            nxt = colspace(modmat(cur, co)) if co.shape[1] else cur[:, :0]
            if nxt.shape[1] == cur.shape[1]:
                break
            dims.append(nxt.shape[1])
            cur = nxt
        steps = [dims[i] - dims[i + 1] for i in range(len(dims) - 1)]
        cinf = dims[-1]
        eps = len(steps)
        if any(s != 1 for s in steps) and it['b'] - it['c'] == 1:
            fail('Kronecker chain steps not all 1 at Delta_nu = 1')
        kro.append((len(blk), it['b'], it['c'], cinf, eps, steps, it['zinj']))
    # ---- R, RC
    rtests = 0
    tight = [0]
    cand = [it for it in info if it['d'] <= d]

    def rtest(coll):
        nonlocal rtests
        idx = sorted(set(i for it in coll for i in it['blk']))
        ns = nullspace(q[idx, :])
        if ns.shape[1] == 0:
            return
        x = modmat(ns, rng.integers(1, P, size=(ns.shape[1], 1), dtype=np.int64))
        qv = modmat(q, x)[:, 0]
        rf = rank(np.hstack([b, (qv[:, None] * b) % P])) - bdim
        rpr = rank(b[idx, :])
        ksum_rows = []
        for it in coll:
            hull = restrict_to(perp(kh, r), it['blk'], r)
            for c in range(n):
                ksum_rows.append(modmat(((hull * q[:, [c]]) % P).T, dy))
        ksum = rank(np.vstack(ksum_rows)) if ksum_rows else 0
        rtests += 1
        if rf == a * ksum and ksum > 0:
            tight[0] += 1
        if not (rf >= rpr >= a * ksum and rf <= rho):
            fail('R: rf=%d rpr=%d a*k=%d rho=%d' % (rf, rpr, a * ksum, rho))

    for it in cand:
        rtest([it])
    for _ in range(12):
        if not cand:
            break
        perm = rng.permutation(len(cand))
        coll, tot = [], 0
        for i in perm:
            if tot + cand[i]['d'] <= d:
                coll.append(cand[i])
                tot += cand[i]['d']
        if len(coll) >= 2:
            rtest(coll)
    # ---- Y0
    psi = 0
    y0txt = ''
    if j:
        forms = []
        for c in range(n):
            forms.append(modmat(((g * q[:, [c]]) % P).T, dy))
        fm = np.vstack(forms)                             # rows: phi(x_c, .) in Y^*
        psi = rank(fm)
        y0 = nullspace(fm)                                # m x (m - psi)
        if y0.shape[1]:
            # B restricted to T (x) Y0 : columns of b are ordered channel by channel (m columns each)
            sub = np.hstack([modmat(b[:, i * m:(i + 1) * m], y0) for i in range(a)])
            rk = mul(q, sub).shape[1]
            lo = a * (m - psi) + min(d, a * (m - psi))
            y0txt = 'rkM0=%d lo=%d' % (rk, lo)
            if not (lo <= rk <= bstar):
                fail('Y0: lo=%d rk=%d Bstar=%d' % (lo, rk, bstar))
    nexc = sum(1 for it in info if it['d'] >= 2)
    line = ('%-12s <%d,%d,%d> r=%d | l=%d rho=%d j=%d Delta=%d B*=%d | blocks=%d exc=%d (d_nu:%s) | psi=%d %s | Rtests=%d'
            % (name, n, p, m, r, l, rho, j, delta, bstar, nblk, nexc,
               ','.join(str(it['d']) for it in info if it['d'] >= 2) or '-', psi, y0txt, rtests))
    if kro:
        line += ' | KRO(|I|,b,c,c_inf,eps,steps,z inj): ' + '; '.join(str(k) for k in kro)
    out.append(line + (' -> ok' if ok else ' -> ' + ' / '.join(notes)))
    return ok, dict(j=j, delta=delta, nexc=nexc, rtests=rtests, tight=tight[0], kro=len(kro), y0=bool(y0txt))


def trivial(n, k, m):
    u, v, w = [], [], []
    for i in range(n):
        for jj in range(k):
            for c in range(m):
                aa = np.zeros((n, k), dtype=np.int64); aa[i, jj] = 1
                bb = np.zeros((k, m), dtype=np.int64); bb[jj, c] = 1
                cc = np.zeros((n, m), dtype=np.int64); cc[i, c] = 1
                u.append(aa); v.append(bb); w.append(cc)
    return n, k, m, np.array(u), np.array(v), np.array(w)


def strassen():
    """<2,2,2>, 7 products, in the (u, v, w) convention of schnitt.py (w not transposed)."""
    prods = [
        ([(0, 0), (1, 1)], [(0, 0), (1, 1)], [(0, 0, 1), (1, 1, 1)]),
        ([(1, 0), (1, 1)], [(0, 0)], [(1, 0, 1), (1, 1, -1)]),
        ([(0, 0)], [(0, 1, 1), (1, 1, -1)], [(0, 1, 1), (1, 1, 1)]),
        ([(1, 1)], [(1, 0, 1), (0, 0, -1)], [(0, 0, 1), (1, 0, 1)]),
        ([(0, 0), (0, 1)], [(1, 1)], [(0, 0, -1), (0, 1, 1)]),
        ([(1, 0, 1), (0, 0, -1)], [(0, 0), (0, 1)], [(1, 1, 1)]),
        ([(0, 1, 1), (1, 1, -1)], [(1, 0), (1, 1)], [(0, 0, 1)]),
    ]
    u, v, w = [], [], []
    for al, bl, cl in prods:
        aa = np.zeros((2, 2), dtype=np.int64); bb = np.zeros((2, 2), dtype=np.int64); cc = np.zeros((2, 2), dtype=np.int64)
        for e in al: aa[e[0], e[1]] += (e[2] if len(e) > 2 else 1)
        for e in bl: bb[e[0], e[1]] += (e[2] if len(e) > 2 else 1)
        for e in cl: cc[e[0], e[1]] += e[2]
        u.append(aa % P); v.append(bb % P); w.append(cc % P)
    dd = (2, 2, 2, np.array(u), np.array(v), np.array(w))
    assert sc.brent_ok(*dd)
    return dd


def kron(d1, d2):
    """Tensor product of two decompositions."""
    n1, k1, m1, u1, v1, w1 = d1
    n2, k2, m2, u2, v2, w2 = d2
    u = np.array([np.kron(x, y) % P for x in u1 for y in u2])
    v = np.array([np.kron(x, y) % P for x in v1 for y in v2])
    w = np.array([np.kron(x, y) % P for x in w1 for y in w2])
    dd = (n1 * n2, k1 * k2, m1 * m2, u, v, w)
    assert sc.brent_ok(*dd)
    return dd


def direct_sum_pad(d1, n, k, m):
    """Embed a decomposition of <n1,k1,m1> into <n,k,m> and fill the rest by the schoolbook method."""
    n1, k1, m1, u1, v1, w1 = d1
    u, v, w = [], [], []
    for t in range(u1.shape[0]):
        aa = np.zeros((n, k), dtype=np.int64); aa[:n1, :k1] = u1[t]
        bb = np.zeros((k, m), dtype=np.int64); bb[:k1, :m1] = v1[t]
        cc = np.zeros((n, m), dtype=np.int64); cc[:n1, :m1] = w1[t]
        u.append(aa); v.append(bb); w.append(cc)
    for i in range(n):
        for jj in range(k):
            for c in range(m):
                if i < n1 and jj < k1 and c < m1:
                    continue
                aa = np.zeros((n, k), dtype=np.int64); aa[i, jj] = 1
                bb = np.zeros((k, m), dtype=np.int64); bb[jj, c] = 1
                cc = np.zeros((n, m), dtype=np.int64); cc[i, c] = 1
                u.append(aa); v.append(bb); w.append(cc)
    dd = (n, k, m, np.array(u), np.array(v), np.array(w))
    assert sc.brent_ok(*dd)
    return dd


def gadget(n, k, m, rows, cols, rng):
    """Schoolbook <n,k,m>; for each column c in cols the products of the given rows are replaced by
    len(rows)+1 products per inner index: left factors A_{i j} (i in rows) and sum_i A_{i j}, random output mix."""
    u, v, w = [], [], []
    rr = len(rows)
    for i in range(n):
        for jj in range(k):
            for c in range(m):
                if i in rows and c in cols:
                    continue
                aa = np.zeros((n, k), dtype=np.int64); aa[i, jj] = 1
                bb = np.zeros((k, m), dtype=np.int64); bb[jj, c] = 1
                cc = np.zeros((n, m), dtype=np.int64); cc[i, c] = 1
                u.append(aa); v.append(bb); w.append(cc)
    for c in cols:
        th = [int(x) for x in rng.integers(2, 1000, size=rr)]
        for jj in range(k):
            # f_i = th_i P_i + (1 - th_i) (P_sum - sum_{i' != i} P_i')
            for a_idx, i in enumerate(rows):
                aa = np.zeros((n, k), dtype=np.int64); aa[i, jj] = 1
                bb = np.zeros((k, m), dtype=np.int64); bb[jj, c] = 1
                cc = np.zeros((n, m), dtype=np.int64)
                cc[i, c] = th[a_idx]
                for b_idx, i2 in enumerate(rows):
                    if i2 != i:
                        cc[i2, c] = (cc[i2, c] - (1 - th[b_idx])) % P
                u.append(aa); v.append(bb); w.append(cc % P)
            aa = np.zeros((n, k), dtype=np.int64)
            for i in rows:
                aa[i, jj] = 1
            bb = np.zeros((k, m), dtype=np.int64); bb[jj, c] = 1
            cc = np.zeros((n, m), dtype=np.int64)
            for a_idx, i in enumerate(rows):
                cc[i, c] = (1 - th[a_idx]) % P
            u.append(aa); v.append(bb); w.append(cc)
    dd = (n, k, m, np.array(u) % P, np.array(v) % P, np.array(w) % P)
    assert sc.brent_ok(*dd)
    return dd

def main():
    items = []
    for path in sys.argv[2:]:
        name = path.split('/')[-1].replace('.mpl', '').replace('.json', '')
        n0, k0, m0, u0, v0, w0 = sc.load(path, 3)
        assert sc.brent_ok(n0, k0, m0, u0, v0, w0), path
        for o in sc.orientations(n0, k0, m0, u0, v0, w0):
            if o[1] >= 3 and o[0] >= 2:
                items.append((name, o))
    st = strassen()
    for fmt in ((3, 3, 3), (4, 3, 4), (4, 4, 4), (5, 3, 5)):
        items.append(('schoolbook', trivial(*fmt)))
    for o in sc.orientations(*kron(st, st)):
        items.append(('strassen^2', o))
    for fmt in ((3, 3, 4), (4, 3, 4), (4, 3, 5), (5, 3, 5), (4, 4, 5), (6, 3, 6)):
        for o in sc.orientations(*direct_sum_pad(st, *fmt)):
            if o[1] >= 3:
                items.append(('strassen+sb', o))
    grng = np.random.default_rng(7)
    for fmt, rows, cols in (((4, 3, 3), [0, 1], [0]), ((4, 3, 4), [0, 1], [0, 1]), ((5, 3, 3), [0, 1], [0]),
                            ((5, 3, 4), [0, 1], [0, 2]), ((3, 3, 4), [0, 1], [0]), ((4, 4, 3), [0, 1], [0]),
                            ((4, 3, 3), [0, 1, 2], [0]), ((5, 3, 3), [0, 1, 2], [0, 1]), ((5, 3, 3), [0, 1, 2, 3], [0]),
                            ((5, 4, 3), [0, 1, 2], [0])):
        items.append(('gadget%d/%d' % (len(rows), len(cols)), gadget(*fmt, rows, cols, grng)))
    out = []
    all_ok = True
    tot = dict(runs=0, jpos=0, dpos=0, exc=0, rtests=0, tight=0, kro=0, y0=0)
    for name, dd in items:
        for seed in (1, 2):
            ok, st_ = check(name, *dd, seed=seed, out=out)
            all_ok &= ok
            tot['runs'] += 1
            tot['jpos'] += st_['j'] > 0
            tot['dpos'] += st_['delta'] > 0
            for key in ('rtests', 'tight', 'kro', 'y0'):
                tot[key] += st_[key]
            tot['exc'] += st_['nexc']
            print(out[-1], flush=True)
    print(tot, 'ALL OK' if all_ok else 'SOME FAIL')


if __name__ == '__main__':
    main()
```

## Anhang B: Programm zu Block 3 und Block 4 (`rest.py`)

Aufruf: `python3 -I rest.py erkundung/format-npm/opus-ch-luecken.md`.

```python
#!/usr/bin/env python3
"""Residual profiles of opus-ch-luecken.md (appendix B) against the filter (R) + (Y0) of fable-critical-pairs.md.
Outside the stages, unverified, no status. Integer bookkeeping only, no proof.

Profile (u, delta, q, l, k, h, w | sigma_w, B*), format <n,3,m> or <4,4,m>: d = n - 1, a = p - 1, rho = d + u,
kappa = floor(rho / a).  Delta ranges over 0..sigma_w.  Exceptional blocks: multisets of d_nu >= 2 with
sum (d_nu - 1) <= Delta (Kneser) -- by saturation there are at most Delta of them.
psi_max: ordinary blocks contribute <= kappa (needs kappa <= d - 1); the first exceptional block raises this to
kappa + max(0, d_1 + kappa - d), every further one adds <= kappa (needs d_nu <= d).
(Y0): a (m - psi) + min(d, a (m - psi)) <= B*.
Second line per gap (a = 2 only): the fallback of section 7, m <= w + 2 B* against m <= max(w + 2 B* - (n - 2), B*).
"""
import re, sys
from itertools import combinations_with_replacement

text = open(sys.argv[1], encoding='utf-8').read()
blocks = re.split(r'\n=== ', text)
fmt = {'L1': (4, 3), 'L2': (4, 4), 'L3': (5, 3)}
for blk in blocks[1:]:
    name = blk[:2]
    if name not in fmt:
        continue
    n, p = fmt[name]
    d, a = n - 1, p - 1
    surv = {}
    nprof = 0
    worst = 0
    ms4 = flat = 0          # fallback of section 7: largest m with Delta = 0 not excluded, (MS4) and flat cut
    for line in blk.split('\n'):
        mm = re.match(r'\s*\((\d+), (\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\) \| (\d+) (\d+) : m = (\d+)\.\.(\w+), (.*)', line)
        if not mm:
            continue
        u, de, q, l, k, h, w, sw, bs = (int(mm.group(i)) for i in range(1, 10))
        lo = int(mm.group(10)); hi = 150 if mm.group(11) == 'end' else int(mm.group(11))
        tag = mm.group(12)
        if 'rest' not in tag:
            continue
        nprof += 1
        if a == 2:
            ms4 = max(ms4, min(hi, w + 2 * bs))
            flat = max(flat, min(hi, max(w + 2 * bs - (n - 2), bs)))
        rho = d + u
        kap = rho // a
        assert kap <= d - 1, (name, line)
        for m in range(lo, hi + 1):
            alive = False
            for Delta in range(0, sw + 1):
                # exceptional configurations
                confs = [()]
                for cnt in range(1, Delta + 1):
                    for c in combinations_with_replacement(range(2, n + 1), cnt):
                        if sum(x - 1 for x in c) <= Delta:
                            confs.append(c)
                if Delta > 0:
                    confs = [c for c in confs if len(c) >= 1]      # Delta > 0 needs an exceptional block
                for c in confs:
                    assert all(x <= d for x in c), (name, line, c)
                    if not c:
                        psi = kap
                    else:
                        psi = min(kap + max(0, min(kap, c[i] + kap - d)) + kap * (len(c) - 1) for i in range(len(c)))
                    psi = min(psi, m)
                    need = a * (m - psi) + min(d, a * (m - psi))
                    worst = max(worst, psi)
                    if need <= bs:
                        alive = True
            if alive:
                surv.setdefault(m, []).append((u, de, q, l, k, h, w, sw, bs))
    print(name, 'format <%d,%d,m>: rest profiles read: %d; largest psi bound used: %d; m with a survivor: %s'
          % (n, p, nprof, worst, sorted(surv) if surv else 'none'))
    if a == 2:
        print('   fallback, Delta = 0 not excluded up to m = %d by (MS4), up to m = %d by the flat cut' % (ms4, flat))
```

## Anhang C: Programm zu Block 2 (`synth.py`)

Aufruf: `python3 -I synth.py <Pfad zu erkundung/innere-dimension-drei-programme> <Ordner mit cp.py>`.

```python
#!/usr/bin/env python3
"""Abstract test of (SAT) and (KRO): random A (1 in A) on N coordinates, Kperp with planted Reed-Solomon blocks.
Outside the stages, unverified, no status. Computation on examples modulo p = 2^31 - 1, no proof."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
import schnitt as sc
import cp
P = sc.P
rng = np.random.default_rng(11)

def run(n, nline, reps, ngen, eps_list, ninv, nrand, seed):
    rng = np.random.default_rng(seed)
    # left points: coordinates on a line (values z, each repeated 'reps' times), plus generic ones
    pts = []
    zvals = rng.integers(2, P, size=nline)
    base0 = rng.integers(1, P, size=n); base1 = rng.integers(1, P, size=n)
    for zv in zvals:
        for _ in range(reps):
            lam = int(rng.integers(1, P))
            pts.append((lam * ((base0 + int(zv) * base1) % P)) % P)
    for _ in range(ngen):
        pts.append(rng.integers(1, P, size=n))
    L = np.array(pts, dtype=np.int64) % P                # N x n : left forms
    N = L.shape[0]
    x0 = rng.integers(1, P, size=(n, 1))
    u = cp.modmat(L, x0)[:, 0]
    q = (L * np.array([cp.inv(t) for t in u])[:, None]) % P
    bas = rng.integers(1, P, size=(n, n)); bas[:, 0] = x0[:, 0]
    q = cp.modmat(q, bas)                                 # column 0 = 1
    # z on the line coordinates: any q_x not constant there
    zz = q[:, 1]
    gens = []
    nl = nline * reps
    off = 0
    for eps in eps_list:                                  # RS block on a sub-range of the line coordinates
        size = (eps + 2) * reps + reps                    # eps + 3 distinct values
        g = np.zeros(N, dtype=np.int64); g[off:off + size] = rng.integers(1, P, size=size)
        v = g.copy()
        for _ in range(eps + 1):
            gens.append(v.copy()); v = (v * zz) % P
        off += size
    assert off <= nl
    for i in range(ninv):                                 # invariant vectors inside one class
        v = np.zeros(N, dtype=np.int64); c = int(rng.integers(0, nline)); v[c * reps:(c + 1) * reps] = rng.integers(1, P, size=reps)
        gens.append(v)
    for i in range(nrand):
        gens.append(rng.integers(0, P, size=N))
    kperp = cp.colspace(np.array(gens).T % P)
    kh = cp.perp(kperp, N)
    ak = cp.mul(q, kh)
    dv = cp.perp(ak, N)
    g = cp.mul(q, dv) if dv.shape[1] else dv
    j, dd = g.shape[1], dv.shape[1]
    nb, blocks = cp.stab_blocks(g, N, rng)
    nbd, blocks_d = cp.stab_blocks(dv, N, rng)
    ok = sorted(map(sorted, blocks)) == sorted(map(sorted, blocks_d))
    desc = []
    sdel = 0; sd = 0
    for blk in blocks:
        gn = cp.restrict_to(g, blk, N); dn = cp.restrict_to(dv, blk, N)
        dnu = cp.rank(q[blk, :]); sd += dn.shape[1]; sdel += gn.shape[1] - dn.shape[1]
        ok &= (gn.shape[1] - dn.shape[1] >= dnu - 1) and ((gn.shape[1] == dn.shape[1]) == (dnu == 1))
        if dnu == 2:
            cur = dn; dims = [cur.shape[1]]
            while cur.shape[1]:
                hh = cp.perp(cur, N)
                co = cp.nullspace(cp.modmat(hh.T, (zz[:, None] * cur) % P))
                nxt = cp.colspace(cp.modmat(cur, co)) if co.shape[1] else cur[:, :0]
                if nxt.shape[1] == cur.shape[1]: break
                dims.append(nxt.shape[1]); cur = nxt
            steps = [dims[i] - dims[i + 1] for i in range(len(dims) - 1)]
            if gn.shape[1] - dn.shape[1] == 1:
                ok &= all(s == 1 for s in steps)
            # distinct z values on the block
            desc.append('d=2 |I|=%d b=%d c=%d c_inf=%d eps=%d zvals=%d' % (len(blk), gn.shape[1], dn.shape[1], dims[-1], len(steps), len(set(int(t) for t in zz[blk]))))
        elif dnu > 2:
            desc.append('d=%d b=%d c=%d' % (dnu, gn.shape[1], dn.shape[1]))
    ok &= (sd == dd) and (sdel == j - dd)
    print('n=%d N=%d j=%d Delta=%d blocks=%d | %s -> %s' % (n, N, j, j - dd, nb, '; '.join(desc) or '-', 'ok' if ok else 'FAIL'))
    return ok

allok = True
for seed in range(1, 6):
    allok &= run(3, 12, 2, 10, [1], 2, 3, seed)
    allok &= run(4, 14, 2, 12, [2, 1], 3, 2, seed)
    allok &= run(4, 12, 3, 8, [3], 4, 0, seed)
    allok &= run(5, 16, 1, 15, [2, 2], 0, 4, seed)
print('ALL OK' if allok else 'SOME FAIL')
```
