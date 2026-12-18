Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „lokales Wachstumslemma“ und neue Lean-Schätzung für den Weg ohne Segre (Claude Code, Opus)

Auftrag: `erkundung/story/auftrag-opus-gegenlesung-kneser-und-lean-schaetzung.md`. Lesestand: Kopf von `main` beim Start, Commit `d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c` (Merge von Pull Request #1575).

Gegenstand von Teil 1: **Dot** = `erkundung/story/chatgpt-block-ohne-kneser.md`. Grundlage: **A** = `chatgpt-dg-aufrufe.md`, **Q** = `chatgpt-plus-zwei-quotient.md`, Fable = `erkundung/format-npm/fable-critical-pairs.md`, MZ = Mirandola–Zémor, arXiv:1501.06419v2. Schreibweise wie dort: d = n − 1, a = p − 1, ρ = d + u, l = d + u + q, j = m + w, B_* = l − aw, σ = σ_w ≥ Δ.

## Teil 1: Ergebnis

| Punkt | Urteil | Begründung |
|---|---|---|
| 1a §1: Blockprojektoren elementar | trägt | In einer unitalen Unteralgebra von F^I gibt das Produkt der normierten Trennelemente den Klassenprojektor. Die Algebra liegt im Spann der Klassenindikatoren, denn jedes ihrer Elemente ist auf den Klassen konstant. Der Schluss braucht 1 ∈ H, sonst nichts. |
| 1b §1: j_ν ≥ d_ν ohne Kneser | trägt | D^∨ verschwindet an keiner Koordinate von supp G. Über dem unendlichen F gibt es ein v mit vollem Träger, und 𝒜\|_{I_ν}·v ⊆ G_ν hat die Dimension d_ν. Bei Δ = 0 folgt 𝒜 ⊆ Stab(G), also d_ν = 1. |
| 1c §1: Tabelle der schwächeren Eingänge | trägt mit Reparatur | Jede Zeile stimmt. Elementar sind aber nur „Ausnahme kostet ≥ 1“ und die Nichtnegativität der lokalen Spalte. „Voller Block kostet ≥ d“ und „Rang ≥ 3 kostet ≥ 2“ brauchen weiterhin §3, und zwar bei d_ν = n bzw. d_ν ≥ 3. Das sollte in der Tabelle stehen (§1.3). |
| 1d §1: Präfixprüfung für (Q1) | trägt mit Reparatur | Die beiden Präfixfälle decken die Kette ab. Gibt es weniger als d − σ Blöcke, so greift (Q2), nicht (Q1). Beide Präfixbedingungen folgen aus Σ(d_ν − 1) ≤ Δ, also aus §3 (§1.4). |
| 2a §2: (RI) ohne (a−1)ψ ≤ Δ und ohne σ ≥ 1 | trägt | Gebraucht werden nur aψ ≤ j aus (RT) und j_ν ≥ d_ν. Dazu kommt, dass es keinen Vollblock gibt, denn erst dann ist (RT) auf jeden Block anwendbar. Die beiden stärkeren Folgerungen von (T) fallen weg. |
| 2b §2: b₀ ≥ d aus der Minimumsform | trägt | j ≤ m + l/a < am, also b₀ > 0. Die rechte Seite von (RI) wächst in b′, und b′ ≥ b₀. Bei b₀ < d folgt l ≥ am + (a−2)j ≥ 2m, gegen l ≤ m + d < 2m. |
| 2c §2: Rand m = q = 4 bei d = 3, a = 2 | trägt mit Reparatur (Wortlaut) | j > q gilt genau dann, wenn w ≥ 1 ist. Nach dem Stern ist w ≥ δ + σ − 1 ≥ 0, und w = 0 erzwingt δ = 1, σ = 0, also Δ = 0. Dann gilt 2k_ν ≤ 1 für jeden Block, gegen k_ν ≥ 1 und j ≥ 1. Der Satz „Ist w ≤ 1, so erzwingt j ≤ 5 …“ ist missverständlich (§2.3). Das Skript im Anhang findet keinen weiteren Rand. |
| 3a §3: lokales Wachstumslemma (Aussage) | trägt | Das ist der Fall „voller Träger, skalarer Stabilisator“ von MZ Satz 3.3. Die Voraussetzung „F unendlich“ ist überflüssig, denn der Beweis läuft ganz über E = F(t₁, …, t_s) (§3.4). |
| 3b §3: Transformationsschritt, Rückskalierung, Induktion | trägt mit Reparatur | Rückskalierung, S_eT_e ⊆ ST, die Dimensionsbilanz und der Abschluss stimmen mit MZ Lemma 3.6 überein. Zu ergänzen: Die Einheiten spannen T, weil ein Raum über einem unendlichen Körper keine endliche Vereinigung echter Teilräume ist. Das Komplement allein reicht nicht. T_e hat wieder vollen Träger (§3.2). |
| 3c §3: generischer Abschluss | trägt | x = Σ t_i u_i ist über E invertierbar. H_E wird von 0/1-Indikatoren aufgespannt, und diese liegen schon über F. Aus p·x·v ∈ W ⊆ (UV)_E folgt p·u_i·v ∈ UV, denn t₁, …, t_s sind über F linear unabhängig. Also p ∈ Stab(UV), und es gibt nur eine Klasse. |
| 3d §3: Anwendung auf die Blöcke über (SÄT) | trägt mit Reparatur (Darstellung) | U = 𝒜\|_{I_ν} und V = D^∨\|_{I_ν} haben vollen Träger, und UV = G_ν. Der skalare Stabilisator folgt aus der Nullfortsetzung, weil Stab(G) auf jedem Block konstant ist. Nach (SÄT)(b) ist die Projektion auf I_ν gleich dem Schnitt mit F^{I_ν}. Zu ergänzen: supp D^∨ ⊆ supp G (§3.5). |

Ich habe keine Lücke gefunden. Die Reparaturen betreffen den Wortlaut und Schritte, die ausgelassen, aber kurz sind. Die Kopftabelle von Dot ist in der Sache richtig. Ihre Aussage „weder Satz 3.3 noch Kneser für beliebige Träger muss importiert werden“ heißt: Der Kern von Satz 3.3 wird mitbewiesen, und zwar nur in dem Fall, der gebraucht wird. Das sagt Dot selbst.

## Teil 2: Ergebnis

Zeilen sind grobe Schätzungen neuer Lean-Zeilen. „vorhanden“ bezieht sich auf das S1-Paket `erkundung/format-npm/lean/paket-stapleton/` (identisch mit `lean/YangBounds/PlusOne*`, `ThreeThree*` auf `stufe17`) und auf die Funde aus `lean-bestand-suche.md`.

| Nr. | Baustein des neuen Wegs | vorhanden | Aufwand (Zeilen) |
|---|---|---|---|
| N0 | B-044, Transposition, Umorientierung p > n | ja (`ChallengePlusOne.lean`, `stufe17`) | klein, 50–150 |
| N1 | S1-Rahmen: (SN), (1), Stern (2), (4), (5), B_* ≥ 0, (9), (10), §5.1 gewichtete Quadriken | ja (`PlusOneFrame` … `PlusOneBarrier`) | – |
| N1′ | Länge e = d statt e = d − 1, l ≤ m + e | teilweise (Lean-Sätze in r/e, Umfang nicht nachgesehen) | mittel, 300–800 |
| N2 | (KZ) 1–5, (CH) = (KZ) 4 mit S′ = R, (CH-w), (CH*), (C), Δ ≤ σ ≤ d − 1 | nein | mittel bis groß, 700–1 400 |
| N3 | Klassen- und Blockprojektoren (MZ Lemma 2.7), (SÄT): Cond, Stab(D^∨) = Stab(G), D^∨ zerfällt, Δ = ΣΔ_ν, Δ_ν ≥ 0, Δ_ν = 0 ⇒ d_ν = 1, j_ν ≥ d_ν | teilweise (`ThreeThreeLemmaA`: `ind_invariant`, `lemma_A_split`, `lemma_A_iSup`, `lemma_A_indep`; `PlusOneDual`: `Dv`, `Gsp`, `Dv_le_Gsp`) | klein bis mittel, 250–600 |
| N4 | lokales Wachstumslemma (Dot §3): Einheiten spannen einen voll getragenen Raum, Transformationsschritt, generischer Abschluss | teilweise (`ThreeThreeLemmaA`: `extL`, `extend`, `mem_of_sum_mem_extend`, `finrank_extend`; Vorlage `SubspaceProduct.lean`: `finrank_eTransform_add`, `subspaceMul_eTransform_le`) | mittel, 500–1 100 |
| N5 | (BLOCK) aus N3 + N4, Präfixprüfung, kein Vollblock | nein | klein, 150–350 |
| N6 | (Q1), Hadamard-Schritt, (Q2), Zusammensetzung, Kette σ ≥ d − l/a | nein | mittel bis groß, 700–1 400 |
| N7 | Brent an Koordinatenmengen: R_ν, rechter Träger, k_ν ≥ 1, allgemeines (RT) mit Auffüllen, (RI), aψ ≤ j | nein (Brent-Gleichung im Rahmen vorhanden) | mittel, 500–1 000 |
| N8 | Profilarithmetik: A §3 mit (E), A §4.1, A §4.2 u = 0, 1, 2, Dots kurzer Schluss §2 und Rand m = q = 4 | nein | klein bis mittel, 300–700 |
| N9 | u = 3 bei d = 3, a = 2: Kanäle aus (KZ) 5, §5.2 im Kanal (m ≥ 5), Einzelkanal mit §5.1 (m = 4) | teilweise (`quadric_injective`, (10) in `PlusOneBarrier`) | mittel, 300–700 |
| N10 | Zusammensetzung, Aussagen- und Lösungsdatei | Muster `ChallengePlusOne.lean` | klein, 200–500 |

**Summe:** etwa **4 000 bis 9 500** neue Zeilen, die Mitte bei 6 500, mit Verbindungsarbeit (§5). Bei 300 bis 600 Zeilen je Lauf sind das 8 bis 30 Läufe. Die Spanne gilt für „plus zwei“ in vollem Umfang, (n+p)m + n ≤ R_K(⟨n,p,m⟩) für n ≥ 4, p ≥ 3, m ≥ n, einschließlich ⟨4,3,4⟩ und ⟨4,4,4⟩. Den Zusatz ⟨3,3,m⟩ ≥ 6m + 3 enthält sie nicht. Die frühere Schätzung für die ganze Aussage lag bei 12 000 bis 27 000 Zeilen (Gesamtdarstellung §4.1).

**Die zwei teuersten Bausteine:** N6 (lineare Rangschicht mit (Q1)/(Q2) und Kette) und N2 (Kanalzerlegung mit (CH)/(CH*)). Das lokale Wachstumslemma N4 kommt danach. Dank der Vorlagen ist es nicht mehr der unsicherste Teil (§5).

---

## 1. Teil 1, Punkt 1: Dot §1

### 1.1 Blockprojektoren

Sei H ⊆ F^I eine Unteralgebra mit 1 ∈ H. Zwei Koordinaten gehören zur selben Klasse, wenn jedes h ∈ H auf ihnen denselben Wert hat. Seien C ≠ C′ Klassen. Dann gibt es h mit h(C) ≠ h(C′), und f_{C′} = (h − h(C′)·1)/(h(C) − h(C′)) liegt in H, hat auf C den Wert 1 und auf C′ den Wert 0. Das Produkt der f_{C′} über alle C′ ≠ C ist 1 auf C und 0 auf jeder anderen Klasse, denn auf C″ verschwindet schon f_{C″}. Also liegt der Indikator 1_C in H. Umgekehrt ist jedes h auf den Klassen konstant, also h = Σ_C h(C)·1_C. Damit ist H = span{1_C}. Gibt es nur eine Klasse, ist das leere Produkt die 1. (hergeleitet)

Für die Blöcke setzt man H = Stab(G). Dieser Raum ist eine unitale Algebra, die außerhalb von supp G beliebige Werte hat. Die Blöcke sind die Klassen in supp G. Dot behauptet hier zu Recht nur die Zerlegung, keinen Wachstumsbetrag.

**Lean-Hinweis.** `ThreeThreeLemmaA.ind_invariant` beweist genau diesen Schritt für eine lineare Abbildung q mit q x₀ = 1. Der Indikator ist dort ein Produkt von Elementen q y, eines je Koordinate einer anderen Klasse. Normiert wird nicht, deshalb braucht der Schritt keinen unendlichen Körper. Mit q = Inklusion von Stab(G) ist das Lemma 2.7. (hergeleitet)

### 1.2 j_ν ≥ d_ν

Liegt eine Koordinate t in supp G und verschwände ganz D^∨ bei t, so auch 𝒜D^∨ = G. Für jedes t ∈ supp G ist {v ∈ D^∨ : v_t = 0} also eine echte Hyperebene. F = K(z₁, …, z_a) ist unendlich, also gibt es ein v ∈ D^∨, das an keiner Koordinate von supp G verschwindet. Weil 1_{I_ν} ∈ Stab(G), liegt (q_x|_{I_ν})(v|_{I_ν}) in G_ν, und die Multiplikation mit v|_{I_ν} ist auf F^{I_ν} injektiv. Also j_ν ≥ d_ν. Bei Δ = 0 ist D^∨ ⊆ G (wegen 1 ∈ 𝒜), beide haben dieselbe Dimension, also G = D^∨ und 𝒜G = 𝒜D^∨ = G. Dann ist 𝒜 ⊆ Stab(G), und auf jedem Block ist 𝒜 skalar. (hergeleitet)

Dieselbe Stelle habe ich in `opus-gegenlesung-plus-zwei-ohne-geometrie.md` Punkt 2b gelesen. Dots Fassung ist dieselbe.

### 1.3 Die Tabelle der schwächeren Eingänge

- **Kein voller linker Block.** Richtig: Man braucht nur, dass ein Block mit d_ν = n einen lokalen Spalt Δ_ν ≥ d hat. Zusammen mit Δ_ν ≤ Δ ≤ σ ≤ d − 1 ist das ein Widerspruch. Δ_ν ≤ Δ braucht die Nichtnegativität aller lokalen Spalte, also (SÄT)(b), (c). Das ist elementar (Fable §2.2), steht in der Tabellenzeile aber nicht. Δ_ν ≥ d bei d_ν = n ist das lokale Wachstumslemma bei d_ν = n. Bei u = 3 in A §4.2 wird die Zeile nicht gebraucht, denn der Kanalbeweis benutzt kein (RT). (hergeleitet)
- **Alle Blöcke passen in (Q2).** Richtig: Aus d_ν ≤ j_ν folgt C = Σd_ν ≤ j, und (Q2) gibt l ≥ aj + d − C ≥ d + (a−1)j. Das liegt über dem Zweig d − σ + (a−1)j der Kette. (Q2) braucht nur C ≤ d, und das ist die Annahme des Zweigs. (hergeleitet)
- **(Q1).** Siehe 1.4.
- **(T) bei u = 0.** Siehe §2.
- **d = 3, a = 2, u = 1, 2.** σ ≤ 1 stimmt: Bei u = 1 ist δ ≥ 1 nach (10), und (C) gibt δ + σ + 1 ≤ 3. Bei u = 2 gibt (C) direkt δ + σ ≤ 1. Aus „Ausnahme kostet ≥ 1“ und ΣΔ_ν = Δ ≤ 1 folgt: höchstens ein Ausnahmeblock. Aus „Rang ≥ 3 kostet ≥ 2“ folgt, dass er Rang 2 hat. Das sind genau die Eingänge der Schranken ψ ≤ 2 bzw. ψ ≤ 3 in A §4.2. **Reparatur:** „Rang ≥ 3 kostet ≥ 2“ ist nicht elementar. Das Projektorargument gibt nur Δ_ν ≥ 1. Für Δ_ν ≥ 2 bei d_ν ≥ 3 braucht man §3. Dot sagt das in §3 letzter Satz für d_ν ≤ 2 richtig, die Tabellenzeile klingt aber, als genüge weniger. (hergeleitet)

### 1.4 Die Präfixprüfung

Annahme der Kette: σ < d − l/a, also l < a(d − σ). Wegen B_* ≥ 0 ist w ≤ l/a < d − σ. Dot fordert:

(P1) Gibt es mindestens d − σ Blöcke, dann ist die Summe der d − σ kleinsten d_ν höchstens d.
(P2) Gibt es weniger als d − σ Blöcke, dann ist Σ_ν d_ν ≤ d.

**Fall (P1).** Die Auswahl 𝒞 aus den d − σ kleinsten Blöcken hat C ≤ d, und weil jedes j_ν ≥ 1 ist, gilt S = Σ_𝒞 j_ν ≥ d − σ. (Q1) gilt für jede Auswahl mit C ≤ d, auch bei S ≤ w, denn dann ist a(S − w) ≤ 0 ≤ B_*. Es gibt l ≥ aS ≥ a(d − σ), gegen die Annahme.

**Fall (P2).** Alle Blöcke passen. (Q2) gibt l ≥ d + (a−1)j.

Somit l ≥ min{a(d − σ), d + (a−1)j}, und das genügt der Kette in Neons Fassung. Bei j ≥ 1 gibt es mindestens einen Block. **Reparatur:** In Dots Absatz „Zur Präfixprüfung“ steht der Fall „weniger als d − σ Blöcke“ unter (Q1). Er gehört zu (Q2). Das ändert am Schluss nichts.

**Woher (P1) und (P2) kommen.** Aus Σ(d_ν − 1) ≤ Δ ≤ σ: Die d − σ kleinsten kosten zusammen (d − σ) + Σ(d_ν − 1) ≤ d − σ + σ = d. Bei t < d − σ Blöcken ist Σd_ν ≤ t + σ < d. Also folgen (P1) und (P2) aus (BLOCK), und (BLOCK) folgt aus §3. Dot schreibt richtig, dass sich die Präfixeigenschaft nicht rein arithmetisch aus (C) ergibt. Das Beispiel im Absatz „offen“ habe ich nur in der Dimension nachgerechnet: dim(Grad < n)·(Grad < 2) = n + 1 auf n + 2 Stellen. Der Block mit d_ν = n und Δ_ν = n − 1 ist Kneser-kritisch. Er zeigt, dass ein einzelner Block das ganze Budget verbrauchen kann. (hergeleitet)

## 2. Teil 1, Punkt 2: Dot §2

### 2.1 (RI) ohne die beiden Spaltfolgen

Bei u = 0 und ohne Vollblock gibt das allgemeine (RT) a·k_ν ≤ u + d_ν = d_ν für jeden Block. Mit j_ν ≥ d_ν und Ψ ⊆ Σ_ν U_ν* ⊗ F folgt aψ ≤ a·Σk_ν ≤ Σj_ν = j. Weiter wird aus (T) nichts benutzt. (a−1)ψ ≤ Δ und σ ≥ 1 kommen im kurzen Schluss nicht vor. (hergeleitet)

### 2.2 b₀ ≥ d

Setze b₀ = am − j, b′ = a(m − ψ). Aus aψ ≤ j folgt b′ ≥ b₀. Aus B_* ≥ 0 folgt w ≤ l/a, also j ≤ m + l/a. Mit l ≤ m + d < 2m (m ≥ d + 1) gilt j < m + 2m/a ≤ am, denn a² − a − 2 ≥ 0 für a ≥ 2. Also b₀ ≥ 1.

f(b) = b + min(d, b) wächst monoton. (RI) sagt B_* ≥ f(b′) ≥ f(b₀). Bei b₀ < d ist f(b₀) = 2b₀. Dann am + l − aj ≥ 2am − 2j, also l ≥ am + (a−2)j ≥ am ≥ 2m, gegen l < 2m. Also b₀ ≥ d, f(b₀) = b₀ + d, und am + l − aj ≥ am − j + d ergibt l ≥ d + (a−1)j. (hergeleitet)

Damit entfallen die drei Fallunterscheidungen für b′ ≥ d aus A §3, die ich in der früheren Gegenlesung Punkt 4b einzeln gelesen hatte, und ebenso die in A §§4.1 und 4.2 bei u = 0.

### 2.3 Die Abschlüsse und der Rand m = q = 4

Gegen l ≥ d + (a−1)j braucht man j > q, denn l = d + q.

- d ≥ 4: Nach (10) ist δ ≥ 1, denn bei δ = 0 wäre k = d bei s ≥ 2. (C) gibt j ≥ (m − d) + δ + H(q) + σ ≥ 2 + q. (gerechnet)
- d = a = 3: j ≥ 1 + 1 + ⌈q/2⌉, also 2j ≥ 4 + q > q, und l = 3 + q < 3 + 2j. (gerechnet)
- d = 3, a = 2: Aus (C) mit δ ≥ 1 folgt j ≥ m − 2 + ⌈q/2⌉ + σ. Aus l ≤ m + 3 folgt q ≤ m. Es ist j − q ≥ m − 2 − ⌊q/2⌋ + σ. Für m ≥ 5 ist das ≥ m − 2 − ⌊m/2⌋ ≥ 1. Bei m = 4 und q ≤ 3 ist es ≥ 1. (gerechnet)
- **m = q = 4.** j > q heißt hier w ≥ 1. Der Stern gibt w ≥ −3 + δ + 2 + σ = δ + σ − 1 ≥ 0. Nur w = 0 ist kritisch, und das erzwingt δ = 1, σ = 0. Dann ist Δ = 0, alle Blöcke sind gewöhnlich, und das allgemeine (RT) gibt 2k_ν ≤ 0 + 1, also k_ν = 0. Aber j = 4 ≥ 1 verlangt einen aktiven Block mit k_ν ≥ 1. Widerspruch. (hergeleitet)

**Reparatur am Wortlaut.** Dots Satz „Ist w ≤ 1, so erzwingt j ≤ 5 zwar nicht direkt j > q“ ist schief: Bei w = 1 ist j = 5 > 4. Klarer: „j > q gilt genau für w ≥ 1. Der Stern gibt w ≥ 0, und w = 0 erzwingt δ = 1, σ = 0.“ Die Sache stimmt.

**Kontrolle.** Das Skript im Anhang zählt alle ganzzahligen Profile mit denselben Ungleichungen wie im Anhang meiner früheren Gegenlesung, aber bei u = 0 nur mit aψ ≤ j, also ψ = ⌊j/a⌋, und (RI) in der Minimumsform. σ ≤ d − 1 wird nicht vorausgesetzt. Bereich: d = 3 bis 10, a = 2 bis 10, m = d + 1 bis 2d + 11 und m = 40. Im Bereich des Satzes (d ≥ 4; d = 3 mit a ∈ {2, 3}) bleiben außer den Profilen mit u = 3 bei d = 3, a = 2 (A §4.2, Kanalbeweis) nur ein Profil übrig: (u, δ, q, l, σ, w, B_*) = (0, 1, 4, 7, 0, 0, 7) bei (d, a, m) = (3, 2, 4). Das ist genau Dots Rand. Er fällt mit dem Nullspalt-Schluss oben. Für d = 3, a ≥ 4 bleibt ein Profil mit u = 1 übrig. Diese Formate liegen außerhalb des Kerns, denn p > n wird umorientiert. (gerechnet)

## 3. Teil 1, Punkt 3: Dot §3

### 3.1 Aussage

U, V ⊆ F^I mit vollem Träger, Stab(UV) = F·1. Dann dim UV ≥ dim U + dim V − 1. UV hat vollen Träger. Das ist MZ Satz 3.3 im Fall eines trivialen Stabilisators mit vollem Träger. Die Aussage stimmt. (übernommen, MZ, am PDF gelesen)

### 3.2 Transformationsschritt

Dots Fassung: S, T voll getragen, x ∈ S invertierbar. Gesucht sind eine unitale Algebra H und ein W mit xT ⊆ W ⊆ ST, HW = W und dim W + dim H ≥ dim S + dim T.

- **Rückskalierung.** Sei t₀ ∈ T invertierbar, S′ = x⁻¹S ∋ 1, T′ = t₀⁻¹T ∋ 1. Der Fall x = 1 gibt H, W′ mit T′ ⊆ W′ ⊆ S′T′. Setze W = x t₀ W′. Dann xT = x t₀ T′ ⊆ W ⊆ x t₀ S′T′ = ST und HW = x t₀ HW′ = W. Die Dimensionen bleiben gleich. MZ normiert nur S und sagt für T „analogously“. Dot schreibt beides aus. (hergeleitet)
- **Induktionsschritt.** Sei e ∈ T invertierbar, S_e = S ∩ Te⁻¹ und T_e = T + Se. Wegen 1 = e·e⁻¹ ∈ Te⁻¹ liegt 1 in S_e, und 1 ∈ T ⊆ T_e. Weiter S_eT ⊆ ST und S_e·Se ⊆ Te⁻¹·Se = ST, also S_eT_e ⊆ ST. dim T_e = dim T + dim S − dim(T ∩ Se), und die Multiplikation mit e⁻¹ bildet T ∩ Se auf Te⁻¹ ∩ S ab. Also dim S_e + dim T_e = dim S + dim T. Ist S_e ⊊ S, so gibt die Induktion (mit x = 1) W ⊇ T_e ⊇ T. (hergeleitet)
- **Abschluss.** Gilt Se ⊆ T für jedes invertierbare e ∈ T, so folgt ST ⊆ T, sobald die Einheiten T aufspannen. Dann ST = T wegen 1 ∈ S. Die von S erzeugte unitale Algebra H stabilisiert T und enthält S. W = T leistet das Verlangte. Bei dim S = 1 ist S = F·1, und dieser Fall tritt immer ein. (hergeleitet)
- **Reparatur.** Dot begründet „diese spannen T“ damit, dass das Komplement der Einheiten eine endliche Vereinigung echter Hyperebenen ist. Das reicht noch nicht. Es fehlt: Läge die Menge der Einheiten in einem echten Teilraum T₁, so wäre T die Vereinigung von T₁ und endlich vielen echten Teilräumen T ∩ {v_t = 0}. Über einem unendlichen Körper ist das unmöglich. Für Lean bequemer: Ist w ∈ T eine Einheit und v ∈ T beliebig, so ist v + cw für alle bis auf endlich viele c eine Einheit (je Koordinate höchstens ein c). Dann ist v = (v + cw) − cw. Die Induktion braucht das auch für T_e. T_e enthält T und hat deshalb vollen Träger. (hergeleitet)

### 3.3 Generischer Abschluss

Sei u₁, …, u_s eine Basis von U, E = F(t₁, …, t_s) und x = Σ t_i u_i ∈ U_E. Jede Koordinate x_t = Σ t_i (u_i)_t ist ein lineares Polynom ≠ 0, denn U hat vollen Träger. Also ist x in E^I invertierbar. U_E und V_E haben über dem unendlichen E vollen Träger. Der Schritt gibt H_E, W mit xV_E ⊆ W ⊆ U_EV_E = (UV)_E, H_EW = W und dim W + dim H_E ≥ dim U + dim V.

H_E ist unital. Nach 1.1 wird H_E von Indikatoren p ∈ {0, 1}^I aufgespannt. Diese haben Einträge in F. Für v ∈ V gilt x·v ∈ W, also p·x·v ∈ H_EW = W ⊆ (UV)_E. Es ist p·x·v = Σ t_i·(p u_i v) mit p u_i v ∈ F^I. Sei π : F^I → F^I/UV und ξ eine Linearform auf dem Quotienten. Dann ist Σ t_i·ξ(π(p u_i v)) = 0 in E mit Koeffizienten in F, also ξ(π(p u_i v)) = 0 für jedes i. Daraus p u_i v ∈ UV, also p·UV ⊆ UV und p ∈ Stab(UV) = F·1. Ein Indikator ≠ 0 in F·1 ist die 1, also gibt es nur eine Klasse, und dim_E H_E = 1. Mit dim_F UV = dim_E (UV)_E ≥ dim_E W folgt die Behauptung. (hergeleitet)

**Lean-Hinweis.** Der Schluss „Σ b_j·h_j ∈ V ⊗ E mit über F linear unabhängigen b_j ⇒ h_j ∈ V“ ist `ThreeThreeLemmaA.mem_of_sum_mem_extend`, dort für K ⊆ F statt F ⊆ E. `finrank_extend` gibt dim_E(V ⊗ E) = dim_F V. (übernommen, Lean-Datei gelesen)

### 3.4 Zwei Bemerkungen zur Reichweite

1. **„F unendlich“ ist entbehrlich.** Der Transformationsschritt läuft über E, und E ist auch bei endlichem F unendlich. Das Lemma gilt also über jedem Körper. Für die Anwendung ist das gleichgültig, denn F = K(z₁, …, z_a) ist unendlich. Für Lean spart es nichts, macht die Aussage aber sauberer. (hergeleitet)
2. **Derselbe Abschluss gibt Satz 3.3 bei vollem Träger.** Ohne die Annahme eines skalaren Stabilisators liegen alle Indikatoren von H_E in Stab(UV), also dim_E H_E ≤ dim_F Stab(UV). Damit ist dim UV ≥ dim U + dim V − dim Stab(UV). Der Abschluss ersetzt in MZ den Schritt über die Endlichkeit der Unteralgebren (Bemerkung 2.8), die Vandermonde-Basis und die Reduktion endlicher Körper über K(t). Gebraucht wird das hier nicht. Es zeigt aber, dass Dots Weg nicht schwächer ist als der Import. (hergeleitet)

### 3.5 Anwendung auf die Blöcke

- U = 𝒜|_{I_ν} enthält 1 und hat damit vollen Träger. V = D^∨|_{I_ν} hat nach 1.2 vollen Träger auf I_ν.
- supp D^∨ ⊆ supp G: Hätte y ∈ D^∨ einen Eintrag ≠ 0 außerhalb von supp G, so auch 1·y ∈ G. (hergeleitet; bei Dot nicht ausgeschrieben)
- UV = (𝒜D^∨)|_{I_ν} = 1_{I_ν}G = G ∩ F^{I_ν} = G_ν, denn 1_{I_ν} ∈ Stab(G).
- Skalarer Stabilisator: Ist c ∈ F^{I_ν} mit cG_ν ⊆ G_ν, so stabilisiert die Nullfortsetzung c′ ganz G (c′G = cG_ν). Nach 1.1 ist c′ auf den Blöcken konstant, also c auf I_ν. Das ist Dots „würde den Block weiter zerlegen“.
- Nach (SÄT)(b) ist D^∨ = ⊕_ν 1_{I_ν}D^∨, also V = D_ν, und ΣΔ_ν = Δ mit Δ_ν = dim G_ν − dim D_ν. §3.3 gibt Δ_ν ≥ d_ν − 1, also (BLOCK). (hergeleitet)
- Dots Nachsatz „Δ_ν = 0 ⇒ d_ν = 1 ohne Transformation“ stimmt: Aus Δ_ν = 0 und V ⊆ UV folgt UV = V, also U ⊆ Stab(UV) = F·1. Für d_ν = 2 reicht das. (hergeleitet)

(SÄT) selbst (Fable §2.2) habe ich nachgelesen. Teil (a) folgt aus Cond(𝒜, G) = D^∨ (Fable §2.1 Punkt 2), Teil (b) aus (a) und 1.1. In Fables (d) steht als Quelle MZ Lemma 2.10. Das ist das Argument aus dem letzten Punkt oben und braucht kein Kneser. (hergeleitet)

## 4. Teil 2: der neue Weg als Kette

Der Weg aus A, Q und Dot ohne Segre, determinantielle Orte, Restlisten und (BLOCK)-Import, für T(n,p,m) = (n+p)m + n, n ≥ 4, p ≥ 3, m ≥ n:

1. **Rahmen** (N1, N1′): Länge r = (n+p)m + d, S1-Normalform über F = K(z₁, …, z_a), Objekte 𝒜, B, P, D^∨, G, R, M, B_*.
2. **Kontrolle von Δ** (N2): (CH*) gibt (C) und Δ ≤ σ ≤ d − 1.
3. **Blockzerlegung** (N3, N4, N5): Projektoren, (SÄT), lokales Wachstumslemma, (BLOCK), kein Vollblock, Präfixprüfung.
4. **Lineare Rangschicht** (N6): (Q1)/(Q2), Kette σ ≥ d − l/a für d ≥ 4 und für d = a = 3.
5. **Trägerschicht** (N7): (RT), (RI), aψ ≤ j bei u = 0.
6. **Profilarithmetik** (N8): u = 0 aus (E). Danach Dots kurzer Schluss l ≥ d + (a−1)j gegen j > q. A §4.1 und A §4.2 für u ≤ 2 und der Rand m = q = 4.
7. **Kanalfall** (N9): u = 3 bei d = 3, a = 2.
8. **Zusammensetzung** (N0, N10): B-044 für kürzere Längen, Umorientierung p > n.

Gegenüber der Bausteintabelle der Gesamtdarstellung **fallen weg**: R2 (Segre bi- und trilinear), R3 (determinantielle Orte), R4 und R5 (S2-Filter), R6 (S2-Familie), R8 und R9 in der Segre-Fassung, R10 als eigener Baustein, R11, R13 (Restlisten), R15 bis R19 und R20 (Peng–Wu). R7 schrumpft auf N3 bis N5. R12 wird auf (KZ) 1–5 und (CH) beschränkt, ohne (DK) und (KS). R14 wird auf N7 beschränkt. Die Trägerschranken (G1)–(G3) braucht man nur noch in den kleinen Fällen von A §4.2. (hergeleitet)

## 5. Teil 2: Aufwand im Einzelnen

**N1′ Länge e = d (300–800).** Wie in der Gesamtdarstellung. Der neue Weg braucht von S1 nur (1), (2), (4), (5), (9), (10), §5.1, §5.2 und l ≤ m + e. (6), (8), (12), (13) braucht er nicht. Wie weit die Lean-Sätze schon in r parametrisiert sind, habe ich nicht nachgesehen. `PlusOneDual.dual_budget_num` ist für r = (n+p)m + e formuliert, laut Dateikopf. Die untere Grenze setzt voraus, dass das für die meisten Sätze gilt.

**N2 (KZ) und (CH) (700–1 400).** (KZ) 1–5 sind lineare Algebra über Kernen in Z ⊗ T, aber mit vielen Objekten: Kanäle B^i, P^i, D^i, F^i_x, die Abbildung ⊕P^i → P, ι, κ. Punkt 4 braucht ein x, das in allen Kanälen zugleich maximalen Rang hat. Dafür muss man über Polynome im generischen Punkt gehen. Dazu kommen (CH-w), (CH*) mit rationalen Koeffizienten und die Fallgrenzen bei d = 3 (H(q) = ⌈q/2⌉). Vorlage für den generischen Teil: `PlusOneGeneric`. Neon (#1484) vermerkt zwei Formulierungsanmerkungen zu (KZ) 5. Deshalb liegt die Schätzung über der für R12 ohne (DK)/(KS).

**N3 Projektoren und (SÄT) (250–600).** `ThreeThreeLemmaA` hat Klassen, Indikatoren, `ind_invariant`, die Zerlegung `lemma_A_iSup` und die Unabhängigkeit `lemma_A_indep`. Neu: Stab(G) als Unteralgebra, Cond, (SÄT)(a)–(d), j_ν ≥ d_ν mit einem voll getragenen Vektor. Für den letzten Punkt gibt es im Rahmen den generischen Punkt. Bequemer ist hier aber das Argument „endlich viele Hyperebenen über einem unendlichen Körper“, siehe 3.2.

**N4 lokales Wachstumslemma (500–1 100).** Drei Teile:
- Einheiten in F^I, voll getragene Räume, „Einheiten spannen“ nach 3.2: 100–250.
- Transformationsschritt mit Induktion über dim S: 250–500. Vorlage: `SubspaceProduct.lean` aus `google-deepmind/formal-papers-2024` (arXiv:2406.19026, Apache-2.0). Dort stehen `finrank_eTransform_add` und `subspaceMul_eTransform_le` für einen Körper E. Sie übertragen sich auf F^I fast wörtlich, wenn man e ≠ 0 durch `IsUnit e` ersetzt. Das Induktionsgerüst dort (`finrank_subspaceMul_ge_add_sub_one_aux`) folgt Hou–Leung–Xiang und induziert über dim B mit einem Stabilisator-Test. Dot und MZ induzieren über dim S, und der Abschluss liefert die Algebra H. Das Gerüst ist Vorlage, keine Kopie. Die Datei importiert nur Mathlib und zwei Moduldateien des Eintrags. Die Abhängigkeitsfrage aus `lean-bestand-suche.md` §2.1 (PaperLib, Tau Ceti) stellt sich hier nicht. Eine Übernahme richtet sich nach Protokoll 11.3. Die Entscheidung darüber treffe ich nicht.
- Generischer Abschluss (150–350): Körper E = Bruchkörper von `MvPolynomial (Fin s) F`, Skalarerweiterung von Teilräumen von F^I. Dafür sind `extL`, `extend`, `finrank_extend` und `mem_of_sum_mem_extend` aus `ThreeThreeLemmaA` fertig. Neu ist nur, dass p·x·v die Form Σ t_i·extL(p u_i v) hat und die t_i über F linear unabhängig sind.

Gegenüber den 800–1 500 Zeilen für Satz 3.3 in der Gesamtdarstellung (R7) entfallen die Trägerreduktion (MZ Bemerkung 3.5), die Endlichkeit der Unteralgebren mit Vandermonde-Basis und der Weg über K(t) für endliche Körper. Kneser für Gruppen (PaperLib `Finset.kneser_mul`) ist als Vorlage nicht mehr nötig.

**N5 (BLOCK) und Präfixprüfung (150–350).** Summe über die Blöcke, Sortieren nach d_ν, die beiden Präfixfälle aus 1.4. Endliche Kombinatorik mit `Finset`.

**N6 (Q1)/(Q2) und Kette (700–1 400).** Zu den neuen Objekten gehören N_ν = ker(x ↦ q_x|_{I_ν}) mit Kodimension d_ν, der Schnitt über eine Auswahl, Y_x und die Einschränkung von M auf x ⊗ Y_x^a bzw. N ⊗ U. Dazu gehört das Verschwinden der Formen aus R_ν auf N_ν ⊗ Y. Das ist Neons Spur-eins-Schritt aus ungekürztem Brent, mit D_y und Ŵ(q_x D_y) = x ⊗ y. Der Hadamard-Schritt ist kurz (etwa 100 Zeilen). Die Kette σ ≥ d − l/a enthält Neons Rechnung aus (2), (4), B_* ≥ 0, bei d = a = 3 die Fassung aus `opus-ch-luecken.md` §1. Wie weit D_y und die Brent-Gleichung im Rahmen als Sätze vorliegen, habe ich nur an den Dateiköpfen gesehen. Daher die obere Grenze.

**N7 (RT), (RI) (500–1 000).** Brent-Gleichung an einer Koordinatenmenge I, der rechte Träger als Teilraum von Y*, k(I), H₀(I) über K und seine Skalarerweiterung, Auffüllen um d − c auf B unabhängige Koordinaten, (RI) mit dem Annullator Y₀. Für k_ν ≥ 1 braucht man, dass R_ν aus konstanten Gleichungen kommt und die Diagonalnormierung überlebt.

**N8 Profilarithmetik (300–700).** Die Ungleichungen sind linear mit rationalen Koeffizienten. Es gibt drei Formatgruppen und wenige Fälle. Dots §2 ersetzt die b′-Fallunterscheidung durch einen Schluss. Eine Aufzählung braucht man nicht. Die Arbeit liegt in der Rundung bei d = 3 und in der Herleitung von (E).

**N9 Kanalfall u = 3 (300–700).** B_* = 0 und k = 6 aus (C), Kanäle aus (KZ) 5 (in N2), §5.2 im Kanal als Unterraumfassung von (10), bei m = 4 die gewichteten Quadriken auf 𝒜²B_η (`quadric_injective` vorhanden, Gewichtung diag(1/u)).

**Spanne.** Die Summe der Tabellenzeilen N0 bis N10 ist 3 950 bis 8 700. Für Verbindungsarbeit rechne ich 300 bis 800 Zeilen dazu, etwa für Objekte, die zwischen den Schichten wandern (R_ν, Blöcke als `Finset`, Skalarerweiterung K → F → E). Also **etwa 4 000 bis 9 500 Zeilen**. Zum Vergleich: B-044 brauchte für Stapleton plus eins etwa 4 900 Zeilen. Die Schätzung liegt in der Größenordnung von ein- bis zweimal B-044. Sie liegt nahe an Variante A der Gesamtdarstellung (4 000–8 000), deckt aber alle Formate des Kerns. (hergeleitet, Schätzung)

**Die zwei teuersten Bausteine.**
1. **N6, lineare Rangschicht.** Sie verbindet Brent, die Blockobjekte und die Rangrechnung in M. Ihre Prosa ist knapp: Q §1 auf einer Seite und Neons Kette in anderer Schreibweise. Viele Objekte gibt es im Rahmen noch nicht.
2. **N2, Kanalzerlegung.** Viele Objekte, ein generischer Schritt über alle Kanäle zugleich und die Anmerkungen von Neon zu (KZ) 5. Ohne (CH) gibt es weder (C) noch Δ ≤ σ ≤ d − 1, und ohne diese beiden schließt keiner der Fälle.

Das lokale Wachstumslemma N4 kommt als dritter. Sein Beweis ist kurz und vollständig ausgeschrieben, und zwei der drei Teile haben eine Vorlage im Repo oder bei DeepMind.

**Risiken.**
- A und Q haben zwei Leser (Opus und, laut Auftrag, Neon; Neons Datei habe ich nicht gelesen). Dot hat mit dieser Datei einen Leser, vom selben Modell wie der erste Leser von A und Q.
- Ob N1′ wirklich klein ist, hängt davon ab, wie weit die Lean-Sätze in e parametrisiert sind. Das habe ich nicht nachgesehen. Wenn (2) und (4) für e = d − 1 festgeschrieben sind, steigt N1′ an die obere Grenze.
- In N2 und N6 ist der Schritt „ein x, das in endlich vielen offenen Bedingungen zugleich liegt“ (maximaler Rang in allen Kanälen, x ∈ ⋂N_ν mit Zusatzbedingungen) in der Prosa eine Zeile und in Lean jeweils ein eigener Polynomschluss.

## 6. Gelesen, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet) und der Auftrag. Dot ganz, A ganz, Q ganz. Meine frühere Gegenlesung `opus-gegenlesung-plus-zwei-ohne-geometrie.md` ganz. Fable `fable-critical-pairs.md`: Kopftabelle, §§1–3 und 5.1–5.3. `fable-delta-positiv.md` §2. MZ arXiv:1501.06419v2: Abschnitt 3 (Satz 3.3, Bemerkung 3.5, Lemma 3.6 und Beweis von 3.3) am PDF, heruntergeladen von arxiv.org. `opus-gesamtdarstellung-plus-zwei.md`: Zusammenfassung, Bausteintabelle, §§3–5. `lean-bestand-suche.md` ganz. Vom Lean-Bestand: die Zeilenzahlen aller Dateien in `erkundung/format-npm/lean/paket-stapleton/`, die Köpfe von `ThreeThreeLemmaA.lean`, `PlusOneDual.lean` und `PlusOneGeneric.lean` sowie in `ThreeThreeLemmaA.lean` die Beweise von `mem_of_sum_mem_extend` und `finrank_extend`. `SubspaceProduct.lean` aus `google-deepmind/formal-papers-2024` (Kopf und §2, Zeilen 1–320) über raw.githubusercontent.com. Die Dateiliste von `lean/YangBounds/` auf `main`. Aus `STATUS.md` nur die Zeilen zu Stufe 17 und B-044 (per Textsuche). `PROTOKOLL.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen, denn der Auftrag liegt außerhalb der Stufen. Neons `antigravity-gegenlesung-plus-zwei-ohne-geometrie.md` habe ich nicht geöffnet.

**Offenlegung.** Die Gesamtdarstellung und die frühere Gegenlesung stammen vom selben Modell wie ich. Ihre Urteile habe ich nicht als Beleg benutzt. Ich habe die Schritte, auf die es hier ankommt, neu gelesen. Der Auftrag nennt die Urteile der früheren Leser („beide trugen“). Die Gesamtdarstellung und `lean-bestand-suche.md` enthalten Urteile und „gelesen von“-Angaben. Ich habe sie als Information über die Lage gelesen, nicht als Beleg. Kein Lean-Lauf. Die Lean-Hinweise beruhen auf gelesenen Aussagen, nicht auf einem Bau.

**Verbrauch.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Lauf. Ein Rechenblock unter fünf Minuten, Skript nur im Arbeitsverzeichnis der Sitzung.

## Anhang: Kontrolle zu §2

Das Skript ist das aus meiner früheren Gegenlesung. Geändert ist nur der Fall u = 0: Statt (T) samt (a−1)ψ ≤ σ steht nur aψ ≤ j (ψ = ⌊j/a⌋ ist der schwächste zulässige Wert), dann (RI) in der Minimumsform.

```python
from fractions import Fraction as Fr
import math
def H(d,q): return Fr(math.ceil(q/2)) if d==3 else Fr((d-2)*q,2)
def surv(d,a,m):
    out=[]
    for u in range(0,d+3):
      rho=d+u
      for dl in range(0,d+1):
        if not any((a*m-k<2) or k>=2*d-1 for k in range(rho,rho+(d-1)*dl+1)): continue
        for q in range(0,m+1):
          l=d+u+q
          if l>m+d: break
          for sg in range(0,d+1):   # sigma<=d-1 NOT assumed
            lo=-d+(d-1)*u+dl+H(d,q)+sg
            for w in range(math.ceil(lo), m+d+1):
              if a*(a-1)*w > a*u+(a-1)*q: break
              Bs=l-a*w
              if Bs<0: continue
              if (d>=4 or (d==3 and a==3)) and a*sg < a*d-l: continue
              j=m+w
              if j<1: continue
              ok=True
              if u==0:
                  p=j//a            # only a*psi<=j, nothing else
                  bp=a*(m-p)
                  if Bs < bp+min(d,bp): ok=False
              elif d==3 and a==2 and u in (1,2):
                  p = 2 if u==1 else 3; bp=2*(m-p)
                  if Bs < bp+min(d,bp): ok=False
              if ok: out.append((u,dl,q,l,sg,w,Bs))
    return out
for d in range(3,11):
  for a in range(2,11):
    for m in list(range(d+1,d+12))+[40]:
      s=[x for x in surv(d,a,m) if not (d==3 and a==2 and x[0]==3)]
      if s: print(d,a,m,s)
```

**Ausgabe.** Für d ≥ 4 (jedes a) und d = a = 3 bleibt nichts übrig. Bei (d, a, m) = (3, 2, 4) bleibt (0, 1, 4, 7, 0, 0, 7), der Rand aus 2.3. Für d = 3, a ≥ 4 bleibt bei jedem m das Profil (1, 1, 0, 4, 0, 0, 4). Diese Formate (p > n = 4) liegen außerhalb des Kerns und werden umorientiert. Die Profile mit u = 3 bei d = 3, a = 2 sind ausgefiltert. Sie fallen mit dem Kanalbeweis.
