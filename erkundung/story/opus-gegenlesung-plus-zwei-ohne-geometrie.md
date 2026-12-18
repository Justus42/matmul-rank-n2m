Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „plus zwei ohne Geometrie“, Leser 1 (Claude Code, Opus)

Auftrag: `erkundung/story/auftrag-gegenlesung-plus-zwei-ohne-geometrie.md`, Abschnitt „Leser 1“. Lesestand: Kopf von `main` beim Start, Commit `a2b915a0fc0371264d5f24557494258e4bef41a7`.

Gegenstand: **Q** = `erkundung/story/chatgpt-plus-zwei-quotient.md` §1, **A** = `erkundung/story/chatgpt-dg-aufrufe.md` §§2–5. Schreibweise wie dort: d = n − 1, a = p − 1, Länge r = (n+p)m + d, ρ = d + u, l = d + u + q, w = j − m, σ = σ_w = w − h + d², B_* = l − aw.

## Ergebnis

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1a (Q1) | trägt | Auf x ⊗ Y_x^a verschwindet R^{⊕a}, also ist der Rang von M dort höchstens B_*, und nach (SN) ist er a·dim Y_x ≥ a(S − w). |
| 1b (Q2) mit Hadamard-Schritt | trägt | Der Zwei-Vektor-Schluss gibt dim(q_N B) ≥ h_N + am − 1 über jedem Körper, ohne Abschluss; auf N ⊗ U verschwindet ganz R^{⊕a}. |
| 1c Zusammensetzung | trägt | Beide Zweige stimmen mit dem alten Schritt 5 von Neon überein; Zweig 2 braucht nur l ≥ aS, nicht den Summanden d − C. |
| 2a verschärftes (RT), allgemeine Fassung | trägt | Das Auffüllen um min(d − c, am − r_I) auf B unabhängige Koordinaten hält den linken Rang unter n, und bei am > ρ kann das Minimum nicht am sein. |
| 2b voll getragener Vektor, j_ν ≥ d_ν | trägt | D^∨ verschwindet auf keiner Koordinate von supp G, über dem unendlichen F lassen sich endlich viele echte Hyperebenen vermeiden, und 1_{I_ν} ∈ Stab(G) bringt q_x v nach G_ν. |
| 2c k_ν ≥ 1 und (T) | trägt | R_ν ≠ 0 hat einen nichtleeren rechten Träger, der im skalarerweiterten Träger der konstanten Formen auf I_ν liegt; dann (a−1)k_ν ≤ d_ν − 1 und Summe über (BLOCK). |
| 3 (C) und Δ ≤ σ ≤ d − 1 | trägt | (C) folgt aus Stern, S1 (4) und (CH-w); σ = d erzwingt u = δ = 0, also k = d bei s ≥ 2, gegen (10). |
| 4a A §3: u = 0 aus (E) | trägt | Die Koeffizientenvergleiche stimmen, und die Randfälle a = 2, d = 4, 5 mit u = 1, δ = 0 fallen an (10). |
| 4b A §3: b′ ≥ d in allen Fällen | trägt | a ≥ 3 über w ≤ q/a ≤ (d−1)/2; a = 2, w ≤ 1 direkt; a = 2, w ≥ 2 über σ ≤ 5 − d und ψ ≤ 1. |
| 4c A §3: Schlusswiderspruch | trägt | Bei d ≥ 4 ist H(q) ≥ q, also j > q und l = d + q < d + (a−1)j. |
| 4d A §4.1 (d = a = 3) | trägt | u ≥ 2 und u = 1 scheitern an der Kette, u = 0 an (R) mit b′ ≥ 2m − w ≥ 4. |
| 4e A §4.2, u = 0, 1, 2 (d = 3, a = 2) | trägt | Die Trägerschranken ψ ≤ 2, 2, 3 folgen aus dem allgemeinen (RT) mit u + c, und (RI) verlangt jeweils mehr B_*, als (C) zulässt. |
| 4f A §4.2, u = 3, m ≥ 5 | trägt | B_* = 0, k = 6, (KZ) 5 gibt Kanäle mit s^i = m − 3 ≥ 2, und S1 §5.2 im Kanal verlangt m + 2 ≤ m. |
| 5 Einzelkanal ⟨4,3,4⟩, u = 3 | trägt | q = 0 aus l ≤ 7 und Parität; 𝒜²B_η ⊆ P^i, und die Gewichtung unterscheidet sich von S1 §5.1 nur um diag(1/u), also 10 > 7. |
| 6 versteckte Aufrufe von (DG), (G+), S1 (7) | trägt (kein Aufruf gefunden) | Im neuen Pfad kommen nur S1 (1), (2), (4), (5), (9), (10), (SN), dim 𝒦, (CH)/(KZ), (BLOCK), (RT)/(RI) und die lineare Kette vor, und keiner dieser Eingänge benutzt Segre-Schnitte oder determinantielle Orte. |
| Eingangsliste in A (Darstellung) | trägt mit Reparatur | In die Liste „relativ zu“ gehören auch S1 (1), (2), (4), l ≤ m + e und Fables (RT)/(RI) §§5.1–5.2, die alle tatsächlich benutzt werden. |

Ich habe keine Lücke gefunden. Die Reparaturen in §7 betreffen nur die Darstellung. Die Fallarithmetik von A §§2–4 habe ich mit einem kurzen Skript nachgerechnet (Anhang). Außer den Profilen u = 3 bei d = 3, a = 2 bleibt kein Profil übrig, und diese erledigen A §4.2 und Punkt 5.

## 1. Q §1: (Q1), (Q2), Hadamard-Schritt, Zusammensetzung

**(Q1).** Für die Blöcke in 𝒞 verschwinden die Formen aus R_ν auf N_ν ⊗ Y. Das ist Neons Schritt 3: φ_v(x ⊗ y) = ⟨v, q_x D_y⟩, und v hat Träger in I_ν, wo q_x verschwindet. Ein x ≠ 0 in ⋂_𝒞 N_ν gibt es über F, denn die Kodimension ist höchstens C ≤ d < n. Die übrigen Formen von R, eingeschränkt auf x ⊗ Y, spannen höchstens j − S Dimensionen. Also ist dim Y_x ≥ m − j + S = S − w. Auf x ⊗ Y_x^a verschwindet R^{⊕a}. Da R^{⊕a} ⊆ row M die Kodimension B_* = am + l − aj hat, ist der Rang von M auf diesem Teilraum höchstens B_*. Nach (SN) ist η ↦ q_x B_η injektiv, der Rang ist also a·dim Y_x. Daraus folgen B_* ≥ a(S − w) und l ≥ aS. Nachgerechnet: l − aw ≥ aS − aw. (hergeleitet)

**Hadamard-Schritt.** Der Schluss ist richtig und elementar. Für s ≤ t bildet ein fester Vektor x₁ ≠ 0 den Raum T injektiv ab, denn alle Produkte sind ungleich null. Wähle s − 1 ≤ t Koordinaten, auf die x₁T surjektiv projiziert. Ein x₂ ≠ 0, das dort verschwindet, gibt es, weil dim S = s > s − 1. Dann ist x₁T ∩ x₂T im Kern dieser Projektion auf x₁T enthalten, der die Dimension t − (s − 1) hat. Also dim(x₁T + x₂T) ≥ s + t − 1. Hier ist s = h_N ≤ n < 2(d+1) ≤ am = t, eine Vertauschung ist also nie nötig. Die Nichtnull-Bedingung liefert (SN). Der Schluss braucht weder einen Abschluss noch eine bestimmte Charakteristik. (hergeleitet)

**(Q2).** Sind alle Blöcke gewählt, so verschwindet ganz R auf N ⊗ Y, also R^{⊕a} auf N ⊗ U. Der Rang von M auf N ⊗ U ist dim(q_N · B) ≥ h_N + am − 1 ≥ am + d − C. Mit B_* = l − aw folgt l ≥ aj + d − C. (hergeleitet)

**Zusammensetzung.** Zweig A, Σ_ν d_ν ≤ d: Es ist C = #Blöcke + Σ(d_ν − 1) ≤ j + Δ, denn jedes j_ν ≥ 1. Mit (Q2) folgt l ≥ d − Δ + (a−1)j. Zweig B, Σ_ν d_ν > d: Der kleinste Block hat d_ν ≤ 1 + Δ ≤ d, die Anfangsliste ist also nicht leer und nicht alles. Die Maximalität gibt d + 1 ≤ (t+1) + Δ, also S ≥ t ≥ d − Δ > w, und (Q1) gibt l ≥ a(d − Δ). Bei j > 0 gibt es mindestens einen Block. Die Ersetzung von Δ durch σ ≥ Δ geht durch, denn die rechte Seite fällt in Δ, und w < d − σ ist die stärkere Voraussetzung. Bei Δ = 0 ist 𝒜 ⊆ Stab(G), also d_ν = 1 ohne Satz 3.3. Die Zerlegung in Projektoren ist dann elementar. (hergeleitet)

**Zur Bemerkung über den alten Schritt 4.** Q sagt richtig, dass (Q1) für Teilauswahlen den Summanden d − C nicht liefert. Neons Schritt 5 braucht ihn nur in Zweig A, und dort steht mit (Q2) der feste Raum Y zur Verfügung. Die Aussage (K-DG) bleibt damit vollständig erhalten. (hergeleitet)

## 2. (T) in A §2

**Allgemeines (RT).** Für eine Vereinigung I von Blöcken mit linkem Rang c ≤ d setze t = min(d − c, am − r_I). Ergänze I um t Koordinaten, deren Funktionale auf B modulo denen aus I unabhängig sind. Dann ist r_{I′} = r_I + t, der linke Rang auf I′ ist höchstens c + t ≤ d < n, und es gibt x ≠ 0 mit q_x|_{I′} = 0. Fables (RT), Schritt 1, gibt r_{I′} ≤ rk F_x ≤ ρ. Bei am > ρ ist also t = d − c und r_I ≤ ρ − d + c = u + c. Schritt 2 von (RT) mit demselben x gibt a·k(I) ≤ r_I. Das ist die Fassung aus `chatgpt-rt-verschaerfung-l5-l6.md` §1, mit ρ − d = u statt 0. (hergeleitet)

**Kein Vollblock.** Wegen Σ(d_ν − 1) ≤ Δ ≤ σ ≤ d − 1 (Punkt 3) ist jedes d_ν ≤ d. Das allgemeine (RT) gilt also für jeden einzelnen Block. (hergeleitet)

**j_ν ≥ d_ν.** Jede Koordinate von I_ν liegt im Träger von G = 𝒜D^∨. Verschwände ganz D^∨ an einer solchen Koordinate, so auch 𝒜D^∨. Die Menge der v ∈ D^∨, die an einer Koordinate von supp G verschwinden, ist also eine endliche Vereinigung echter Hyperebenen. F = K(z₁, …, z_a) ist unendlich, auch bei endlichem K. Es gibt also ein v mit vollem Träger. Da 1_{I_ν} ∈ Stab(G), liegt 1_{I_ν} q_x v = (q_x|_{I_ν})(v|_{I_ν}) in G_ν. Multiplikation mit v|_{I_ν} ist invertierbar, die Bilder spannen also d_ν Dimensionen. Kneser je Block gäbe dasselbe, wird aber nicht gebraucht. (hergeleitet)

**k_ν ≥ 1.** Es ist R_ν ≠ 0, weil j_ν ≥ 1. Eine Form φ ≠ 0 auf X ⊗ Y hat einen nichtleeren rechten Träger. R_ν besteht aus Formen φ mit φ(O_t) = 0 für t ∉ I_ν, denn Ŵ* = diag(u)·W* ändert den Träger nicht. Das sind lineare Bedingungen mit Koeffizienten in K. Also ist R_ν ⊆ H₀(I_ν) ⊗ F, und der rechte Träger von R_ν liegt in U_ν* ⊗ F. Damit ist k_ν ≥ 1. (hergeleitet)

**(T).** Für u = 0 gilt a·k_ν ≤ d_ν ≤ j_ν, also aψ ≤ aΣk_ν ≤ j, denn Ψ ⊆ Σ_ν U_ν* ⊗ F. Aus a·k_ν ≤ d_ν und k_ν ≥ 1 folgt (a−1)k_ν ≤ d_ν − 1, nach (BLOCK) also (a−1)ψ ≤ Δ ≤ σ. Wegen j ≥ 1 ist ψ ≥ 1, also sogar σ ≥ a − 1. A schreibt nur σ ≥ 1, das genügt. Nebenbei folgt: Bei u = 0 ist Δ = 0 unmöglich. (hergeleitet)

## 3. (C) und Δ ≤ σ ≤ d − 1

Die erste Ungleichung von (C) ist Stern (S1 (2), bei d = 3 in der Fassung mit t ≥ ⌈q/2⌉) zusammen mit S1 (4) und w = h − d² + σ. Die zweite ist (CH-w) aus (CH). Die dritte ist (CH*), die Verbindung der beiden. Die Koeffizienten habe ich nachgerechnet: Der u-Koeffizient d − 1 − 1/(a−1) ist mindestens 1, und H(q) − q/a ≥ 0 gilt für d ≥ 4 wegen (d−2)/2 ≥ 1 ≥ 1/a und für d = 3 wegen ⌈q/2⌉ ≥ q/2 ≥ q/a. Also ist δ + σ ≤ d. Bei σ = d folgen u = δ = 0, also k = d nach S1 (1). Dann ist s = am − d ≥ 2(d+1) − d ≥ 2, und (10) verlangt k ≥ 2d − 1 > d. Das gilt in jedem Format mit d ≥ 3, a ≥ 2, m ≥ d + 1. Δ ≤ σ folgt aus S1 (4). Ein Aufruf von (DG) kommt nicht vor. (hergeleitet)

## 4. A §3 und §4: die Fälle vor (R)

**(R).** Aus (RI) mit b′ = a(m − ψ) ≥ d folgt B_* ≥ b′ + d ≥ am − j + d. Die rechte Seite von (RI) wächst in b′, die Abschätzung von b′ nach unten ist also zulässig. Umgeformt: l ≥ d + (a−1)j. (hergeleitet)

**A §3, n ≥ 5.** Die Kette σ ≥ d − l/a benutzt in Neons Herleitung (2), (4), B_* ≥ 0 und (K-DG) mit σ. Die Voraussetzungen σ ≤ d − 1, w < d − σ und j ≥ 1 gelten im angenommenen Gegenfall. Mit der linearen Fassung aus Q §1 ist die Kette ohne Segre-Schnitt. (E) entsteht durch Einsetzen in (CH*); nachgerechnet. Zum Koeffizientenvergleich:

- a ≥ 3, d ≥ 4: d − 11/6 > d/3 ≥ d/a gilt, denn 2d/3 > 11/6 für d ≥ 3. Der q-Koeffizient ist mindestens 1 − 2/3. Also u = 0.
- a = 2, d ≥ 6: d − 5/2 > d/2. Also u = 0.
- a = 2, d = 4: δ + (3/2)u ≤ 2 bei q-Koeffizient 0. a = 2, d = 5: δ + (5/2)u + q/2 ≤ 5/2. In beiden Fällen gibt u ≥ 1 genau u = 1, δ = 0, also k = ρ = d + 1 < 2d − 1 bei s = 2m − d − 1 ≥ 2. Widerspruch zu (10).

Danach δ ≥ 1, sonst k = d. (hergeleitet)

**b′ ≥ d, alle drei Fälle.**

- a ≥ 3: Aus (CH*) mit u = 0, δ ≥ 1, σ ≥ 0 folgt q·((d−2)/2 − 1/a) ≤ d − 1. Wegen a(d−2)/2 − 1 ≥ 2 folgt q/a ≤ (d−1)/2. Mit (CH-w) ist w ≤ q/a, also b′ ≥ am − j = (a−1)m − w ≥ 2(d+1) − (d−1)/2 > d.
- a = 2, w ≤ 1: b′ ≥ m − w ≥ d.
- a = 2, w ≥ 2: Aus w ≤ q/2 folgt q ≥ 4. (CH*) gibt σ ≤ d − 1 − (d−3)q/2 ≤ 5 − d. Für d ≥ 6 ist das schon ein Widerspruch. Für d = 4, 5 folgt aus (T) ψ ≤ σ ≤ 1, also b′ ≥ 2(m − 1) ≥ 2d.

(hergeleitet)

**Schluss.** Bei u = 0 und d ≥ 4 ist j ≥ (m − d) + δ + (d−2)q/2 + σ ≥ 1 + q. Also l = d + q < d + j ≤ d + (a−1)j, gegen (R). Der Schluss braucht keine Restliste. (hergeleitet)

**A §4.1, d = a = 3.** Die Kette für d = a = 3 und jedes m ≥ 4 steht in `opus-ch-luecken.md` §1. Sie benutzt (K-DG), jetzt in der linearen Fassung. (C) lautet 3u/2 + δ + σ + ⌈q/2⌉ − q/3 ≤ 3. Die drei Fälle:

- u ≥ 2 gibt u = 2, δ = σ = 0, q = 0, also l = 5, und die Kette verlangt 3σ ≥ 4.
- u = 1 gibt δ = 1, weil δ = 0 zu k = 4 < 5 bei s ≥ 2 führt. Dann σ = 0 und q ∈ {0, 2}, also l ≤ 6, und die Kette verlangt σ ≥ 1.
- u = 0 gibt δ ≥ 1, q ≤ 12 und w ≤ q/3 ≤ 4. Mit (T) ist b′ ≥ 2m − w ≥ 4 > 3. (R) verlangt l ≥ 3 + 2j, aber 2j ≥ 4 + q.

Alle drei Fälle gelten schon ab m = 4. (hergeleitet)

**A §4.2, d = 3, a = 2, u = 0, 1, 2.**

- u = 0: Es ist δ ≥ 1 und σ ≤ 2, also ψ ≤ σ ≤ 2 und b′ ≥ 2(m − 2) ≥ 4. Aus l ≤ m + e = m + 3 folgt q ≤ m. Mit σ ≥ 1 aus (T) ist j ≥ m − 1 + ⌈q/2⌉ > q, denn ⌊q/2⌋ ≤ m/2 < m − 1. Bei m = 4 braucht man σ ≥ 1 wirklich, ohne es fiele der Vergleich gleich aus.
- u = 1: Es ist δ ≥ 1 und σ ≤ 1. Für gewöhnliche Blöcke gilt 2k(I) ≤ 1 + c. Hätte die Summe ihrer rechten Träger Dimension ≥ 2, so schon die von zwei solchen Blöcken (c ≤ 2), und 4 ≤ 3 ist falsch. Es gibt höchstens einen Zweierblock (Σ(d_ν − 1) ≤ σ ≤ 1), und für ihn gilt 2k ≤ 3. Also ψ ≤ 2 und b′ ≥ 4. Stern gibt w ≥ ⌈q/2⌉ + σ, also B_* ≤ 4 − 2σ ≤ 4 < 7.
- u = 2: Es ist δ + σ ≤ 1 und B_* ≤ 3 − 2(δ + σ). Gewöhnliche Blöcke tragen höchstens 2 (2k(I) ≤ 2 + c mit c ≤ 3), der Zweierblock trägt höchstens 2. Hat er Rang 2, so gibt die Vereinigung mit einem gewöhnlichen Block außerhalb seines Trägers c ≤ 3 und k(I) ≥ 3, gegen 6 ≤ 5. Also ψ ≤ 3, b′ ≥ 2(m − 3) ≥ 2 und B_* ≥ b′ + min(3, b′) ≥ 4 > 3. (R) wird hier nicht gebraucht, (RI) mit dem Minimum genügt auch bei b′ < d.

(hergeleitet)

**A §4.2, u = 3, m ≥ 5.** (C) erzwingt δ = σ = 0 und gerades q. Unter- und Obergrenze für w fallen auf 3 + q/2 zusammen, also B_* = 0. Nach S1 (1) ist k = 6. (KZ) 5 mit t′ = B_* = 0 gibt zwei isomorphe Kanäle mit k^i = 3, s^i = m − 3 und dim P^i = j. Nach Definition von D^i ist 𝒜B(D^i) ⊆ B^i. S1 §5.2 im Kanal verlangt bei s^i ≥ 2 die Ungleichung dim 𝒜B(D^i) ≥ s^i + 2n − 3 = m + 2, aber dim B^i = m. Das ist Neons Kanalbeweis aus `antigravity-gegenlesung-buendel-1218.md` Punkt 1, den die Übersicht als gegengelesen führt. (hergeleitet; Kanalbeweis übernommen)

## 5. Der Einzelkanal bei ⟨4,3,4⟩

Bei m = 4 ist l = 6 + q ≤ m + e = 7. Mit der Parität folgt q = 0, also dim P^i = j = 7. Es ist s^i = 1, also D^i = Fη mit η ≠ 0. Nach (KZ) 3 ist D^i ⊆ D_R, E_η ist also definiert, und S1 §5.1 ist anwendbar. Aus 𝒜B_η ⊆ B^i folgt 𝒜²B_η ⊆ 𝒜B^i = P^i.

**Gewichtung.** Es ist q_x q_{x′} B_η = A_x A_{x′} B_η / u² = diag(1/u)·(μ_η A_x A_{x′}) mit μ_η = B_η/u. Also ist 𝒜²B_η = diag(1/u)·{μ_η Q(A) : Q ∈ Sym² X*}. Die gewichtete Quadrikeninjektivität aus S1 §5.1 gibt die Dimension dim Sym²(F⁴) = 10, auch in Charakteristik 2: S1 schließt dort über die aktiven linearen Formen. Also 10 ≤ 7, ein Widerspruch.

Vorher habe ich nachgesehen, dass die übrigen Eingänge bei m = 4 noch gelten. (CH) braucht m ≥ d. (10) wird nur bei δ = 0 benutzt, dort ist s ≥ 4. Im Fall u = 0 gilt b′ ≥ 4 ≥ d. Damit trägt der Ausschluss der Länge 31 bei ⟨4,3,4⟩ relativ zu B-044, das die Längen bis 30 ausschließt. (hergeleitet)

## 6. Versteckte Aufrufe von (DG), (G+) oder S1 (7)

Ich habe jeden Schritt von A §§2–5 und Q §1 auf seine Eingänge zurückverfolgt:

- S1 (1), (2) mit dem Stern bei d = 3, (4), (5), (SN), dim 𝒦 = b + m + e, (9), (10) mit S1 §5.2 in Unterraumfassung, S1 §5.1. Keiner davon benutzt §4.4.
- (CH) = (KZ) 4 mit S′ = R. (KZ) 4 benutzt nur S1 (5) und das Argument von S1 (1) im Kanal. (KZ) 5 ist lineare Algebra.
- (CH*) aus Stern, (4) und (CH-w).
- (BLOCK): Mirandola–Zémor Lemma 2.7/2.10 und Satz 3.3, linear.
- Fables (RT) (Brent und (SN)) und (RI) (Rangschluss wie S1 (1)). Dazu das Auffüllen aus dem L5/L6-Bericht.
- Die Kette σ ≥ d − l/a, jetzt über (Q1)/(Q2). Bei d = a = 3 ist es die Fassung aus `opus-ch-luecken.md` §1, ebenfalls nur über (K-DG).
- B-044 für kürzere Längen und für die Umorientierung. Nach der Übersicht (R2) benutzt die Lean-Fassung (7w) und `coupling_bound`, nicht (7). Für diese Gegenlesung ist B-044 ohnehin gegeben.

Nicht benutzt werden (12), (12+), (W), (P+), (K-P+), (Q-out), Schur-Filter, Restlisten oder §7.3/§7.4. Einen versteckten Aufruf von (DG), (G+) oder S1 (7) habe ich nicht gefunden. A §1 behauptet, dass die frühen (P+)-Aufrufe in S2 §4 und in den KD-Streifen nicht mehr gebraucht werden. Das folgt daraus, dass §3 für alle d ≥ 4, a ≥ 2, m ≥ d + 1 ohne sie schließt. Die einzelnen Zeilen der Aufrufliste in A §1 habe ich nicht an den Quellen nachgeprüft. Für den neuen Pfad sind sie nicht tragend. (hergeleitet)

**Reichweite A §5.** Die Umorientierung habe ich nachgerechnet. Bei n < p ≤ m liefert (p,n,m) die Schranke (n+p)m + p − 1 ≥ T. Bei p > m liefert (m,n,p) die Schranke (m+n)p + m − 1, und es gilt (m+n)p + m − 1 − T = n(p − m) + m − 1 − n ≥ m − 1 ≥ 0. Der Kern p ≤ n wird von §3 (n ≥ 5) und §4 (n = 4, p ∈ {3, 4}) ganz erfasst. (hergeleitet)

## 7. Reparaturen an der Darstellung

1. A, Kopftabelle und Q, Kopftabelle: Die Liste „relativ zu“ nennt S1 (1), (2), (4), die Schranke l ≤ m + e und Fables (RT)/(RI) §§5.1–5.2 nicht. Alle werden benutzt und sollten genannt werden.
2. A §2, Satz „Somit hat kein Stabilisatorblock … denn der allein verbrauchte d aus (BLOCK)“: Der Satz ist verstümmelt. Gemeint ist: Ein solcher Block allein verbrauchte d_ν − 1 = d vom Budget Σ(d_ν − 1) ≤ Δ ≤ d − 1.
3. A §2, (T): Aus den Schritten folgt σ ≥ (a−1)ψ ≥ a − 1, nicht nur σ ≥ 1. Das ändert nichts, sollte aber stehen, wenn (T) später zitiert wird.
4. A §4.2, u = 1: „höchstens zwei gewöhnliche Blöcke würden zwei Dimensionen liefern“ ist so zu lesen: Hätte die Summe der gewöhnlichen Träger Dimension ≥ 2, so schon die Summe über zwei gewöhnliche Blöcke. Gierig wählen.
5. A §4.2, u = 1 und u = 2: Die Abschätzung B_* ≤ 4 − 2σ bzw. B_* ≤ 3 − 2(δ+σ) benutzt die Sternuntergrenze für w samt δ ≥ 1 (bei u = 1). Das sollte ausdrücklich dastehen.
6. A §4.2, u = 0: Der Schluss j > q braucht bei m = 4 wirklich σ ≥ 1 aus (T). Das sollte gesagt werden, denn ohne σ ≥ 1 fiele der Vergleich bei m = 4 gleich aus.

## 8. Was ich nicht geprüft habe

Q §§2–4 außer den Stellen, die A benutzt. Die Kontrolle von L3 bei m = 5 in Q §4 (B_* = 4 < 10) habe ich nachgerechnet, nach A §3 ist sie aber entbehrlich. Q §3 (Außenterm-Ungleichung (A), asymptotischer Test) habe ich nicht gelesen. Die Eingänge, die der Auftrag als gegeben setzt, habe ich nicht erneut gegengelesen, nur ihre Anwendbarkeit (Voraussetzungen m ≥ d, s ≥ 2, kein Vollblock, η ∈ D_R) an jeder Stelle.

## 9. Gelesen, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, Q und A ganz. Von den Grundlagen habe ich folgende Teile gelesen: S1 ganz, `antigravity-stapleton-potential.md` §§2.1–2.1.3, `fable-critical-pairs.md` §§2.1–2.2 und 5.1–5.4, `chatgpt-rt-verschaerfung-l5-l6.md` ganz, `opus-ch-luecken.md` §1, `fable-delta-positiv.md` §§1–2 und 7, `opus-gesamtdarstellung-plus-zwei.md` bis einschließlich R16. `antigravity-gegenlesung-buendel-1218.md` habe ich nicht geöffnet. Den Kanalbeweis bei m ≥ 5 habe ich aus A und der Übersicht nachvollzogen. `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. Die Antwort des zweiten Lesers habe ich nicht gelesen; beim Start lag sie auf `main` nicht vor.

**Offenlegung.** Die Übersicht und Teile der Grundlagen enthalten Urteile früherer Leser („trägt“, „gelesen von“). Sie standen in den Dateien, die der Auftrag als Grundlage nennt. Ich habe sie nicht als Beleg benutzt, außer beim Kanalbeweis für m ≥ 5, wo das oben vermerkt ist. Die Übersicht stammt vom selben Modell wie ich.

**Verbrauch.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Lauf. Ein Rechenblock unter fünf Minuten, Skript nur im Arbeitsverzeichnis der Sitzung.

## Anhang: Kontrolle der Fallarithmetik

Das Skript zählt ganzzahlige Profile (u, δ, q, σ, w) mit l ≤ m + d. Es prüft dieselben Ungleichungen, die A benutzt: S1 (1) mit (10), die Sternuntergrenze für w, (CH-w), B_* ≥ 0, die Kette (für d ≥ 4 und d = a = 3), bei u = 0 die Schranken aus (T) mit (RI) und bei d = 3, a = 2, u = 1, 2 die Schranken ψ ≤ 2 bzw. 3 mit (RI). σ ≤ d − 1 wird nicht vorausgesetzt. Es prüft nur die Arithmetik, nicht die Lemmata.

```python
from fractions import Fraction as Fr
import math
def H(d,q): return Fr(math.ceil(q/2)) if d==3 else Fr((d-2)*q,2)
def survivors(d,a,m):
    out=[]; e=d
    for u in range(0,d+3):
      rho=d+u
      for dl in range(0,d+1):
        if not any((a*m-k<2) or k>=2*d-1 for k in range(rho,rho+(d-1)*dl+1)): continue
        for q in range(0,m+1):
          l=d+u+q
          if l>m+e: break
          for sg in range(0,d+1):
            lo=-d+(d-1)*u+dl+H(d,q)+sg
            for w in range(math.ceil(lo), m+d+1):
              if a*(a-1)*w > a*u+(a-1)*q: break
              Bs=l-a*w
              if Bs<0: continue
              if d>=4 or (d==3 and a==3):
                  if a*sg < a*d-l: continue
              j=m+w
              if j<1: continue
              ok=True
              if u==0:
                  ps=[p for p in range(1,m+1) if a*p<=j and (a-1)*p<=sg]
                  if not ps: ok=False
                  else:
                      p=max(ps); bp=a*(m-p)
                      if Bs < bp+min(d,bp): ok=False
              elif d==3 and a==2 and u in (1,2):
                  p = 2 if u==1 else 3; bp=2*(m-p)
                  if Bs < bp+min(d,bp): ok=False
              if ok: out.append((u,dl,q,l,sg,w,Bs))
    return out
```

**Ausgabe.** Für d = 3, a ∈ {2, 3} habe ich m = 4 bis 14 und m = 40 geprüft, für d = 4 bis 10 und a = 2 bis 10 dieselben m ab d + 1. Danach noch d = 4 bis 16 und a = 2 bis 16 bei m ∈ {d+1, d+2, d+5, 2d+3}. Übrig bleiben nur Profile mit d = 3, a = 2, und alle haben die Form (u, δ, q, l, σ, w, B_*) = (3, 0, q, 6 + q, 0, 3 + q/2, 0) mit geradem q. Bei m = 4 ist es nur q = 0. Das sind genau die Fälle aus A §4.2, u = 3, und Punkt 5. Für d ≥ 4 und für d = a = 3 bleibt nichts übrig.
