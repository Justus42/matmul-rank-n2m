Außerhalb der Stufen, ungeprüft, kein Status.

# Lesecheck: Setzt der Tangentensatz A11-3 bei A₁₀, L = 17, an (G1*) an?

**Übernommen (Auftrag).** Autor: Claude Code (Opus), nach dem [Auftrag](../auftrag-opus-lesecheck-a11-3-fuer-a10.md). Nur ein Lesecheck, kein Beweisversuch. Keine Fremdmodelle, keine Subagenten, kein Lean, keine Rechnung. Lesestand: `main` bei `f2f840cdcfa1a9c2d09e5e76df2d0f5727271eb3` (Merge #1558). Gelesen habe ich `CLAUDE.md`, den Auftrag, [A11](chatgpt-a11-operatorstarrheit.md) §§0–4, [Neon](neon-gegenlesung-a11-tangentensatz.md) und [G1](../opus-a10-g1.md) §§0–10. Für Einzelstellen kamen hinzu: [AF](../chatgpt-a-familie-9-11.md) §1.2 (Tabelle), §2.3 und §§6.1, 6.3, [OQ](../opus-a10-dreipunkt-q4.md) §§1, 3, [OQS](../opus-a10-querstellen.md) §3.2 und [I1](../opus-a10-i1.md) §0, außerdem der Vor-Scan, Empfehlung 3. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

| Frage | Antwort | Belegstelle |
|---|---|---|
| 1. Was setzt A11-3 voraus, was folgert er? | Er setzt eine reine H-Kubik κ ∉ F[X]₁R₀ voraus, die auf **jeder** aktiven Geraden ν_L·κ = 0 erfüllt. Im A₁₁-Rahmen entsteht sie als κ = l₂F₁ + l₁F₂ aus der linearen Syzygie zweier gemischter Relationen mit ℓ-Rang eins. Daraus bildet man die Quintik Δ = κ × X^[2]. Der Satz folgert: An jedem Punkt, durch den mindestens vier aktive Geraden gehen, ist dΔ_P = 0. Jede nicht identisch verschwindende Komponente von Δ\|L hat dort also eine mindestens doppelte Nullstelle. | A11 §2, A11-2, A11-3; Neon Schritt 1 |
| 2. Liegt die Voraussetzung bei A₁₀, L = 17, im Zweig von (G1*) vor? | **Nein.** A₁₀ hat j = 1, also nur eine gemischte Relation (F₂, ℓ) mit ℓ ≠ 0. Es gibt keine lineare Ergänzungssyzygie, und der reine kubische Kern besteht nur aus F[X]₁R₀. Jede reine Kubik hat dort die Form g·X^[2]. Für sie ist Δ ≡ 0, und der Satz sagt nichts. Es fehlt genau die Voraussetzung κ ∉ F[X]₁R₀. Das κ_ω in G1 trägt nur denselben Buchstaben. Es ist ein Vektor in 𝒱_Q, keine Kubik in X. | AF §1.2 (Tabelle, Zeile „A₁₀, L = 17“: Syzygien 0, dim HP₃ = 27); AF §6.1; G1 §1, §3.3; OQ §3 |
| 3. Was liefert A11-3 dort, und wie wirkt das auf (G1*)? | Er ist nicht anwendbar und liefert nichts. (G1*) bleibt so offen wie vorher. Auch eine erfüllte Voraussetzung würde nicht unmittelbar an (G1*) ansetzen: A11-3 begrenzt Nullstellen auf Ω-Geraden, (G1*) dagegen handelt von Kernblöcken und L₀-Stellen in der Y-Zerlegung. | G1 §7, §10; A11 §3 |

## 1. Voraussetzung und Aussage von A11-3

**Übernommen (A11 §§1–2).** Der Rahmen ist A₁₁, Charakteristik 2, L = 17. Es gibt eine reine Frobeniusrelation R₀ und zwei gemischte Relationen (F_j, ℓ_j). Die rationale ℓ-Matrix hat Rang eins, ℓ_j = l_j g₁*. Die lineare Syzygie der beiden gemischten Relationen löscht den G*-Teil von l₂R₁ + l₁R₂ und hinterlässt die reine Kubik κ = l₂F₁ + l₁F₂. Wegen AF (6) gilt κ ∉ F[X]₁R₀. Aus den binären Identitäten folgt ν_L·κ = 0 auf jeder aktiven L. A11 §1 zeigt, dass im Rang-eins-Typ alle Stellen aktiv sind. Zusammen mit ν_L·X^[2] = 0 auf L liegt dann Δ\|L in F·ν_L.

**Übernommen (A11-3, Neon).** An einem Punkt P mit mindestens vier aktiven Geraden ist dΔ_P = 0. Rang eins der Ableitung scheidet aus, weil mindestens drei Richtungen auf dieselbe Bildgerade fielen. Rang zwei scheidet aus, weil eine invertierbare Matrix höchstens drei projektive Punkte mit [z] ↦ [z^[2]] verträgt (Kreuzverhältnis). Gebraucht werden nur die Eigenschaften von κ und Δ. Die Zahl der Geraden, der Kubikrang 10 und die Operatoren gehen erst in A11 §3 ein, also in die Zählung, die auf A11-R1 führt. Neon liest §§2–3 als tragend, unter den Eingängen aus §0 und §1.

**Hergeleitet (Lesart).** A11 sagt selbst, wo die Voraussetzung fehlt. Schon beim A₁₁-Typ mit ℓ-Rang zwei gibt es „keine zusätzliche reine Kubik κ aus einer linearen Ergänzungssyzygie“ (A11 §4, offen).

## 2. Lage bei A₁₀, L = 17

**Übernommen (AF §1.2).** Die Präsentationstabelle hat eine eigene Zeile für A₁₀, L = 17: reiner quadratischer Kern 1, lineare Syzygien der gemischten ℓ-Matrix 0, dim HP₃ = 27. Der reine kubische Kern hat damit Dimension 30 − 27 = 3. Er besteht genau aus den Vielfachen F[X]₁R₀. AF §6.1 und G1 §1 bestätigen den Rahmen: genau eine gemischte Relation, ℓ ≠ 0, „ℓ ist die einzige Ergänzungsform“.

**Hergeleitet (Lesart).** Damit fehlt die Voraussetzung auf zwei Ebenen:

- Eine einzelne Linearform ℓ ≠ 0 hat keine nichttriviale lineare Syzygie. Die Konstruktion κ = l₂F₁ + l₁F₂ lässt sich nicht bilden.
- Die einzigen reinen Kubiken sind g·X^[2] mit einer Linearform g. Für sie ist ν_L·κ = 0 auf jeder Geraden zwar erfüllt, aber Δ = g·X^[2] × X^[2] = 0 identisch. A11-3 und A11-4 sagen dann nichts.

Die gemischte Quadrik F₂ selbst kommt nicht in Frage. Auf einer aktiven Geraden gilt F₂(v)·h = ℓ(v)G(v) (AF (13), G1 §1), nicht ν_L·F₂ = 0. F₂ × X^[2] liegt auf L also nicht in F·ν_L, und schon A11-2 entfällt. Ob sich aus F₂, ℓ und G_ω eine andere globale Form mit der Eigenschaft von κ bauen lässt, habe ich nicht untersucht. Das wäre ein Beweisversuch.

**Hergeleitet (Zuordnung).** Die Objekte, die der Vor-Scan nennt, entsprechen sich nicht:

| A₁₁ (A11) | A₁₀ (G1, OQ) | Entspricht? |
|---|---|---|
| κ = l₂F₁ + l₁F₂, reine H-Kubik in X | κ_ω = s_ω Σ_i k_{P_i}/n_ω(P_i) ∈ 𝒱_Q, ein Vektor je nichtinzidenter Stelle | Nein, nur der Buchstabe ist derselbe |
| Kubikrang 10 der zwölf Normalen (A11 §3, nicht in A11-3) | Kubikrang 10 der elf Normalen (AF §2.3, OQS Lemma K) | Ja, gilt aber nur für die Zählung in A11 §3, nicht für A11-3 |
| Alle Stellen aktiv (A11-1) | λ ≠ 0 an allen elf Stellen (AF §6.1) | Ja, reicht aber ohne κ nicht |
| Reiner kubischer Kern mit κ (dim HP₃ = 26) | Reiner kubischer Kern nur F[X]₁R₀ (dim HP₃ = 27) | Nein, das ist die fehlende Voraussetzung |

Die nächste A₁₀-Größe vom Typ „globale Form, die auf den Normalen verschwindet“ ist die Quartik D(n) aus AF (31). Die wirkt aber im dualen Raum der Normalen, nicht als Vektorform auf den Geraden. Der Vor-Scan führt sie als eigene Zeile (Nr. 2). Ich habe nicht geprüft, ob sich ein Tangentenargument auf sie übertragen lässt.

## 3. Wirkung auf (G1*)

**Hergeleitet (Lesart).** Weil die Voraussetzung fehlt, liefert A11-3 bei A₁₀, L = 17, nichts. (G1*) wird weder ganz noch teilweise geschlossen.

**Hergeleitet (Lesart, unabhängig von Frage 2).** Auch der Gegenstand passt nicht. (G1*) lautet: „Gibt es in T1 eine Querstelle, so ist jeder Block ρ-injektiv, und auf L₀ liegt keine Stelle“ (G1 §7). Offen sind dort Queranteile an einem Kernblock in L′ ∩ L₀, O3-Blöcke abseits der Quergeraden und Marken an Kernblöcken mit aktiver L₀-Stelle. Das sind Aussagen über die Y-Blöcke X_P und die Operatoren T und N. A11-3 und die Zählung in A11 §3 betreffen nur die Ω-Geraden: Vielfachheiten an Schnittpunkten und das Verschwinden von Δ. Das Inzidenzgerüst von A₁₀ ist mit Lemma K (höchstens fünf Geraden durch einen Punkt) und Lemma K₀ (höchstens zwei Kernblöcke) schon eingeschränkt, ohne dass (G1*) daraus folgt. Ein Anschluss bräuchte also mehr als ein κ, nämlich eine Brücke von Ω-Vielfachheiten zu den Blöcken an Sonderpunkten. Eine solche Brücke finde ich in den gelesenen Berichten nicht.

## 4. Grenzen

**Offen.** Das ist ein Lesecheck. Die Eingänge AF (6) und die Tabelle in AF §1.2 habe ich übernommen, nicht nachgerechnet. Fiele die Zeile „A₁₀, L = 17: Syzygien 0“, wäre Frage 2 neu zu stellen. Nicht untersucht habe ich, ob sich bei A₁₀ eine andere globale Form mit der Rolle von κ bauen lässt, etwa aus F₂, ℓ und den G_ω oder aus D(n).

**Übernommen (Sitzung).** Verbrauch: keine Fremdmodell-Anfrage, keine Subagenten, kein Rechenblock. Nichts aus dem Projektgedächtnis eingeblendet, nichts dorthin geschrieben.
