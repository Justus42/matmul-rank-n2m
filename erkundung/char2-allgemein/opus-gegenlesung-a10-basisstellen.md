Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dot, A₁₀ bei L = 18 – Basisstellen-Hermite, Primitivität, Hesse-Rest

[Ü] Leser: Claude Code (Opus) nach [Auftrag](auftrag-opus-gegenlesung-a10-basisstellen.md), 01.01.2027. Kein Lean, keine Fremdmodelle, keine Subagenten. Drei Rechenblöcke, jeder unter einer Minute. Lesestand `main` bei `4ac8d53609d04fe0768e950e14ca6695fcfef30a` (Merge #2247).

[Ü] Gelesen: [Dots Bericht](chatgpt-a10-basisstellen-hermite.md) vollständig, dazu `check.py`, `packing.py`, `hesse.py` und `run.sh` im Ordner [chatgpt-a10-basisstellen-hermite/](chatgpt-a10-basisstellen-hermite/). Aus den Eingängen: AF §2.1–2.3 ((10)–(15)) und §4.1–4.3; die Landkarte §§0–4; die Lesenotizen `pruefung-a-familie-9-11.md` und `pruefung-chatgpt-a10-ungerade.md`, nur um den Lesestand der Eingänge festzustellen. AL und U habe ich nicht erneut gelesen. Dot benutzt aus ihnen nur Rahmenangaben (j = 1, |Ω| = 11), die auch in AF stehen. Die Profilreduktion gehört nicht zum Auftrag.

[Ü] Offenlegung nach Regel 12: In `STATUS.md` und am Ende von `LOG.md` stehen Notizen des Begleitchats zu dieser Lieferung: Nachlauf mit Rückgabecode 0 und gleicher Ausgabe, Dots Kopfzeile ersetzt. Ein inhaltliches Urteil zu den Sätzen steht dort nicht.

Kennzeichnung: [H] hergeleitet (von mir), [N] nachgerechnet (Programm), [Ü] übernommen, [V] vermutet.

## 0. Urteil

[H] An keiner Stelle habe ich einen Fehler gefunden, der eine Aussage kippt. Wo ich „mit Präzisierung“ schreibe, fehlt ein Zwischenschritt im Text. Ich habe ihn jeweils ergänzt (§§2–8).

| Gegenstand | Urteil | Kurzbegründung |
|---|---|---|
| §1 Lift-Konvention, Θ-Klasse in Q | **trägt** | Zwei bilineare Lifts derselben Quadrik unterscheiden sich als Polynomidentität um eine alternierende Form, auch in Charakteristik 2. Ihr Wert auf (b,a), gepaart mit h, ist eine feste Kombination der Spalten n_i h_l. AFs Dreieckslift in (15) ist ein solcher Lift. |
| Satz B, Gleichung (B1) | **trägt** | Alle drei Fälle n₂ ≠ 0, n₂ = 0 mit ℓ\|L ≠ 0 und L = {ℓ = 0} von Hand nachgerechnet. Der abgezogene Term n₂A₁·h − n₁A₂·h ist eine ortsunabhängige Kombination der Normalenspalten. Der B-Anteil von F fällt aus θ heraus. |
| Satz B, Folgerung (B2) | **trägt** | Der Rest sitzt nur auf Stellen mit n·S = 0, L ≠ ℓ, L ≠ f und A(S)·h ≠ 0. Die Richtung von A(S) hängt nicht von der Wahl von f ab. |
| Satz B, Folgerung (B3) | **trägt** | Aus einer Doppelnullstelle oder aus F\|ℓ ≡ 0 folgt A(S) = 0, also [θ] = 0. Das widerspricht der Θ-Basis. |
| Satz P, (P1) und Primitivität | **trägt** | Die Tangente des nichtverschwindenden Differentials ist die Rohgerade der Stelle, und zwei verschiedene Geraden ergeben Rang 2. Die Rechnung ist charakteristikfrei, auch in Charakteristik 3 (Euler-Relation nur an κ(S) = 0 benutzt). κ ≡ 0 ist mit ausgeschlossen. |
| Satz S, (S1) | **trägt** | Vollständiger Durchschnitt (3,3), Hilbertfunktion 9 ab Grad 4. Am Basispunkt kommen 1, 2 bzw. 4 unabhängige Funktionale hinzu, die das Ideal annullieren. |
| Satz S, (S2) | **trägt** | Aus θ(L_i) ∈ W_{L_k} für beide Reihenfolgen folgt dim W_{L_k} ≥ 2. |
| Satz S, Jet-Aufzählung für r = 1 und r = 0 | **trägt mit Präzisierung** | Die Aussagen zum quadratischen κ-Jet sind knapp formuliert. Für (S1) werden sie nicht gebraucht. Was §5 davon braucht, steht in §5 unten. |
| Satz H, §5.1 (H1) | **trägt** | dim K₀ ≤ 1, Eichung F_i·h₀ = 0 (θ eichinvariant), dim E₀ ≤ 3, höchstens eine Richtung mod E₀ je Rohgerade, also mindestens 8 echte Linien. Jede gewöhnliche echte Linie hat genau drei einfache gemeinsame Nullstellen. |
| Satz H, §5.2 (r = 0) | **trägt mit Präzisierung** | Dass Q(v)·h′ ≠ 0 ist, braucht zusätzlich Q(v)·h = 0 und Q(v)·h₀ = 0. Beides gilt unmittelbar. Packung: höchstens 2 + 5 = 7 Linien. |
| Satz H, §5.3 (r = 1) | **trägt mit Präzisierung** | Dass A(P*)·h₁ ≠ 0 ist, steht nicht im Text. Es folgt aus A(P*) ∉ ⟨v⟩ und A(P*)·h₀ = 0, und das zweite gilt nach der Eichung. Die Packung auf sieben Punkten stimmt (auch nachgerechnet). |
| Satz H, §5.4 (r = 2) | **trägt** | 24 Inzidenzen erzwingen Gleichheit. Die Paarung zu vier Mitgliedern folgt, ebenso die Glattheit an allen neun Punkten, und es entsteht eine affine Ebene der Ordnung 3. |
| Satz H, §5.5 Fall A | **trägt mit Präzisierung** | Stabilisatorgruppe der Ordnung 3, also μ₃, in Charakteristik 3 leer. Die Vorzeichen bei „A = B = μ₃“ sind lax, nach der Skalierung stimmt es. Ergebnis: das Hesse-Büschel. |
| Satz H, §5.5 Fall B | **trägt** | Charakteristik ≠ 3: Multiplikatorwiderspruch in S₃. Charakteristik 3: F₃-Gitter. Die Relation n₁h₂′ = n₂h₁′ gilt, und der Normalenrang ist höchstens 8. Nachgerechnet über GF(3) (Dot) und GF(9) (von mir). |
| §6 Kontrollen | **trägt mit Präzisierung** | `run.sh` gleich. Im F₁₃-Hesse-Modell haben zwei Stellen a₀ = 0. Das weicht von der Normierung a₀ = 1 in AF (10) ab. Dot erwähnt das, am Datensatz selbst ist es aber nicht markiert. |
| §7 A₁₁ und L = 17 | **trägt mit Präzisierung** | Die injektive Projektion auf die ℓ-Matrizen ist kein neuer Schritt. Sie ist der Eingang „bei L = 18 keine reine Relation“ (AF §5). Die Rang-eins-Relation liegt im Allgemeinen erst über dem algebraischen Abschluss vor. |

[N] `run.sh`: Rückgabecode 0, Laufzeit 26 s, „All references identical.“, SHA256SUMS vorher abgeglichen (alle sieben OK). Eigene Kontrollen (Anhang): 41 s, ohne Abweichung.

**Landkarte danach.** Bei L = 18 (U8, U9, C18-8, C18-9) gilt relativ zu den Eingängen AF (10)–(15) und §4.1 Folgendes. AF ist dort bisher nur durch die Lesenotiz des Begleitchats gedeckt. Die benutzten Stellen habe ich selbst nachvollzogen, AF als Ganzes nicht gegengelesen. Chart (i) (nichtprimitive κ) ist erledigt. Chart (g) (K₀ ≠ 0) ist für r = 0, 1 in allen Charakteristiken erledigt und in Charakteristik 3 ganz, einschließlich R3-K* und R3-K*-klein. Offen bleiben der Hesse-Rest (K₀ ≠ 0, r = 2, Charakteristik ≠ 3, auch Charakteristik 2), der ganze Zweig K₀ = 0 mit den Charts (a), (c), (d), (e), (f), (h), L = 17 in Charakteristik 2 (C17-8, C17-9) und B₁₀.

## 1. Lift-Konvention und Θ-Klasse (Dot §1)

[H] AF (15) benutzt den Lift B(u,v) = Σ_{i≤k} u_i v_k f_{ik}. Er erfüllt B(u,u) = F(u) als Polynomidentität. Mit θ = ℓ(b)x − B(b,a)·h ist das genau Dots Vorzeichen. Aus dem st-Koeffizienten von (13) folgt außerdem θ = B(a,b)·h + ℓ(a)y.

[H] Für zwei Lifts mit derselben Diagonale ist D = B − B′ als Polynom auf der Diagonale null. Daraus folgt D_ii = 0 und D_ik + D_ki = 0, D ist also alternierend. Das gilt ausdrücklich auch in Charakteristik 2, aber nur, weil die Identität polynomial verlangt wird. Punktweise über F₂ würde sie nicht reichen. Dot sagt „als Polynomidentität“, das ist die richtige Lesart. D(b,a) = Σ_{i<k} D_ik(b_i a_k − b_k a_i) ist linear in den Komponenten von n = a×b, gepaart mit h also eine feste Kombination der Spalten n_m h_l. Die Klasse [θ_F] ∈ Q = K^Ω/N ist daher wohldefiniert.

[H] Die Θ-Matrix hat elf unabhängige Spalten (AF (15), Eingang). Damit sind die neun Normalenspalten unabhängig, dim Q = 2, und die beiden Klassen bilden eine Basis. Das Argument braucht keine reinen Relationen. Für L = 17 (§7) gilt dasselbe mit der reinen Klasse als zweitem Basisvektor.

## 2. Satz B

[H] **Ansatz.** S = (0:0:1) liegt auf ℓ = X₁ = 0 und auf f = X₀ = 0. F(S) = 0 heißt, dass der Koeffizient von X₂² in jeder Komponente fehlt. Dann ist F = X₀A + X₁B mit H-wertigen Linearformen A, B unmittelbar, ohne Umweg über die binäre Division. Der Lift f⊗A + ℓ⊗B ist zulässig.

[H] **Der B-Anteil fällt heraus.** Aus F′ = F + ℓB′ wird (h, g) ↦ (h, g + B′_h|L), und θ bleibt gleich. Dieselbe Rechnung zeigt die Eichinvarianz von θ unter F_i ↦ F_i + ℓ_i B (wird in §5.1 gebraucht). Deshalb verliert `check.py` nichts, wenn es B = 0 setzt.

[H] **(B1), Fall für Fall** (n = a×b die tatsächliche Normale, n₂ = a₀b₁ − a₁b₀, n·S = n₂):
- n₂ ≠ 0: f|L und ℓ|L sind eine Basis der binären Linearformen. Aus f·A_h|L = ℓ·g′ folgt A_h|L = cℓ|L und g′ = c f|L. Dann ist θ = c(ℓ(b)f(a) − f(b)ℓ(a)) = c n₂. A_h − cX₁ verschwindet auf L, ist also λn mit λ = A₂·h/n₂. Daraus folgt c n₂ = n₂A₁·h − n₁A₂·h. Rest 0.
- n₂ = 0, ℓ|L ≠ 0: f|L = tℓ|L, g′ = tA_h|L, θ = 0. Links steht 0 + n₁A₂·h, rechts n₁A₂·h. Der Fall L = f (t = 0, n₁ = 0) ist eingeschlossen.
- L = {ℓ = 0}: A_h|L = 0, also A₀·h = A₂·h = 0 und θ = 0. Beide Seiten sind 0.

Der abgezogene Term hängt nur von den festen Kovektoren A₁, A₂ ab, nicht von der Stelle. Damit ist (B1) modulo N genau die Klasse des Vektors ω ↦ 1_{n₂=0} n₁ A₂·h_ω.

[H] **(B2).** Nur Stellen auf Geraden durch S tragen bei, und zwar mit Faktor A(S)·h (A(S) = A₂). Die Gerade ℓ = 0 fällt wegen A₂·h = 0 weg, die Gerade f = 0 wegen n₁ = 0. Wählt man f anders, etwa f′ = αf + βℓ oder A + ℓC statt A, so ändert sich A(S) nur um einen Skalar. Gäbe es höchstens eine Gerade mit beitragender Stelle, dann macht die Wahl von f als diese Gerade den Rest null, also [θ] = 0. Das widerspricht §1. Die Formulierung „mindestens zwei verschiedene Rohgeraden durch S außer ℓ mit A(S)·h ≠ 0“ ist damit genau richtig.

[H] **(B3).** Teilt f|ℓ² jede Komponente von F|ℓ = f·A|ℓ, so ist A(S) = 0, und jeder Rest verschwindet. Für F|ℓ ≡ 0 gilt A|ℓ ≡ 0, also ebenfalls A(S) = 0, an jedem Punkt von ℓ. In beiden Fällen ist [θ] = 0, ein Widerspruch.

[N] Eigene Kontrolle in nicht primen Körpern, mit Dots Rechnung nicht verwandt (`b1_gfq.py`, Anhang). Die Koordinaten sind zufällig: ℓ, S ∈ {ℓ = 0} und f durch S sind beliebig, A und B ≠ 0 zufällig. θ ist nach AFs Dreieckslift (15) aus den Monomkoeffizienten berechnet, nicht nach Dots Lift. Getestet wird „weniger als zwei beitragende Geraden ⇒ kein Θ-Ranggewinn“, dazu die Ablationen auf je eine beitragende Gerade. In etwa 15 % der Läufe ist A(S) = 0 erzwungen (B3).

| Körper | Läufe | davon Θ-Ranggewinn | A(S) = 0 erzwungen | Ablationen | Abweichungen |
|---|---:|---:|---:|---:|---:|
| GF(4) | 150 | 123 | 24 | 492 | 0 |
| GF(8) | 60 | 54 | 6 | 432 | 0 |
| GF(9) | 60 | 51 | 9 | 459 | 0 |

## 3. Satz P

[H] Sei S ≠ P* mit κ(S) = 0. Setze ℓ = ℓ₂(S)ℓ₁ − ℓ₁(S)ℓ₂ und F entsprechend. Dann gilt F(S) = κ(S) = 0. Auf ℓ = 0 ist κ| = λ·F| mit einer Linearform λ der Geraden, die nur in P* verschwindet. (Für d₂ ≠ 0 ist λ = −ℓ₁|/d₂. Die Gerade ist nicht {ℓ₁ = 0}, sonst wäre d₂ = 0.) Für eine beitragende Stelle ist die Ableitung von κ_h in S längs ℓ gleich λ(S)·f′·A(S)·h ≠ 0. κ_h verschwindet auf der Rohgeraden der Stelle (κ_h|L = ℓ₂ℓ₁g − ℓ₁ℓ₂g = 0). Das Differential ist also nicht null, und sein Kern ist die Tangente dieser Geraden. Zwei verschiedene Geraden ergeben Differentiale mit verschiedenen Kernen, also Rang 2. Die Euler-Relation Σ X_i∂_iκ_h = 3κ_h wird nur an der Stelle S mit κ_h(S) = 0 benutzt. Deshalb ist der Rang auch in Charakteristik 3 derselbe in jeder affinen Karte.

[H] **Primitivität.** Ist κ = f·κ′ mit nicht konstantem f, so hat f = 0 über dem Abschluss unendlich viele Punkte, also einen S ≠ P*. Dort ist dκ_h(S) = κ′_h(S)·df(S), der Rang ist also höchstens 1. Widerspruch zu (P1). **Präzisierung (klein):** κ ≡ 0 fällt unter dasselbe Argument, denn jedes S ≠ P* wäre Nullstelle mit Differential 0. Dot sagt das nicht ausdrücklich, braucht es aber bei „gcd = 1“.

[N] Kontrolle am AF-GF₇-Modell (`check.py`): zwei F₇-rationale Basisstellen, beide mit Jacobirang 2, und die (B2)-Stützen an P* für alle ℓ und f. Über Erweiterungskörpern ist das nicht nachgerechnet; Dot sagt das selbst.

## 4. Satz S

[H] **(S1).** Nach P gibt es über einem unendlichen Körper zwei teilerfremde Kombinationen f, g: Zu jedem irreduziblen Faktor von f bilden die Kombinationen mit diesem Faktor einen echten Unterraum. Die Hilbertfunktion von (f,g) ist 9 ab Grad 4 (D = 6: 28 − 20 + 1). Jede gemeinsame Nullstelle S ≠ P* gibt ein Auswertungsfunktional, das (f,g)_D annulliert. An P* kommen hinzu:
- bei r = 2 die Auswertung;
- bei r = 1 die Auswertung und die Ableitung längs ℓ. Die linearen Teile aller κ_h sind Vielfache von ℓ, also verschwindet d(uf + vg)(P*) längs ℓ.
- bei r = 0 Wert und beide ersten Ableitungen, dazu ein Funktional auf den drei quadratischen Koeffizienten, das die (höchstens zweidimensionale) Spanne von Q_f, Q_g annulliert. Für uf + vg ist der quadratische Teil u(P*)Q_f + v(P*)Q_g, weil f, g in P* mit Ordnung mindestens 2 verschwinden.

Verschiedene Punkte und Jets der Ordnung höchstens 2 sind für großes D auf K[X]_D unabhängig, also auch auf dem Quotienten. Daraus folgen die Schranken 8, 7, 5. Das ist die Bézout-Schranke mit Schnittmultiplizität 1, mindestens 2 bzw. mindestens 4 an P*.

[H] **Präzisierung zur Jet-Aufzählung.** Bei r = 1 ist der lineare κ-Jet ℓ·v mit einem Kovektor v ≠ 0 auf H, die Tangente ist also ℓ. An einer Stelle auf einer Geraden durch P* gibt die binäre Identität F_i(P*)·h = ℓ_i(P*)g(P*) = 0, also h ∈ ker v. Mit A(P*)·h ≠ 0 folgt A(P*) ∉ ⟨v⟩. Mehr sagt Dots erster Spiegelstrich nicht. Die Folgerung über den „Anteil außerhalb des linearen Jets“ ist eine Umschreibung davon. Bei r = 0 gilt κ|ℓ = λ·F|ℓ mit einfacher Nullstelle von λ in P*. F|ℓ verschwindet dort genau einfach mit Jet A(P*) ≠ 0 (Satz B an S = P*, zulässig, weil alle ℓ durch P* gehen). Also ist Q(v) ≠ 0 für jede Richtung v.

[H] **(S2).** Aus θ(L_i) ∈ W_{L_k} und θ(L_j) ∈ W_{L_k} (beide Reihenfolgen von ℓ und f) folgt dim W_{L_k} ≥ 2, also mindestens zwei Stellen auf L_k. Dots Vorbehalt in Klammern ist die richtige Lesart. Die AF-GF₇-Daten (r = 0, fünf Sondergeraden, sechs Stellen) passen dazu.

## 5. Satz H

[H] **§5.1.** dim K₀ ≥ 2 würde alle κ_h zu Vielfachen einer Kubik machen, im Widerspruch zu P. Aus ℓ₂F₁·h₀ = ℓ₁F₂·h₀ folgt F_i·h₀ = ℓ_iB. Die Eichung ist nach AF §4.1 zulässig, und θ ist eichinvariant (§2). Danach haben Stellen mit h = h₀ die Werte x = y = 0 und die Zeile (n⊗h₀, β·n), weil B(·,·)·h₀ alternierend ist. E₀ hat also höchstens Dimension 3. Auf jeder Rohgeraden ist die Zeile linear in h (G eindeutig, da nie beide ℓ_i auf L verschwinden). Ein Basiswechsel multipliziert sie mit der Determinante (ℓ(b)g(a) − B(b,a)·h ist auf L alternierend). Höchstens eine Richtung mod K₀ je Rohgerade, sonst teilte L das ganze Büschel. Mit Θ-Rang 11 folgt (H1). Jede gewöhnliche echte Linie hat genau drei einfache gemeinsame Nullstellen, weil nach (P1) die Abbildung H/K₀ → T*_S an jeder Basisstelle S ≠ P* bijektiv ist.

[H] **§5.2, Präzisierung.** Sei L eine spezielle echte Linie mit Richtung h, also L | κ_h, und sei h′ unabhängig von h und h₀. Dann gilt Q(v)·h = 0, weil κ_h auf L verschwindet, und Q(v)·h₀ = 0 wegen K₀. Da Q(v) ≠ 0 ist (§4), folgt Q(v)·h′ ≠ 0. Dot setzt das stillschweigend voraus. Der Rest stimmt: Die dritte Nullstelle ist ≠ P*, spezielle Linien haben paarweise verschiedene Zusatzpunkte, also höchstens 5 spezielle Linien. Drei Tripel auf fünf Punkten mit paarweisen Schnitten höchstens 1 gibt es nicht, also höchstens 2 gewöhnliche. Zusammen höchstens 7.

[H] **§5.3, Präzisierung.** Spezielle echte Linien haben h ∈ ker v = ⟨h₀, h₁⟩, gehören also alle zu κ_{h₁}. Dot schreibt „nichtnulliger quadratischer Jet längs ℓ“, braucht also A(P*)·h₁ ≠ 0. Das folgt so: Nach der Eichung ist F·h₀ ≡ 0, also f·(A·h₀) + ℓ·(B·h₀) = 0, also ℓ | A·h₀ und A(P*)·h₀ = 0. Mit A(P*) ∉ ⟨v⟩ (§4) ist A(P*) auf ker v nicht null, also A(P*)·h₁ ≠ 0. Danach stimmt alles: ℓ ist kein Faktor, höchstens zwei spezielle Faktoren, je zwei weitere einfache Punkte. Für die Paarpackung auf sieben Punkten sind die Restgraden gerade, drei Kanten bilden also ein Dreieck. Das stimmt auch in Charakteristik 2, es ist reine Kombinatorik.

[H] **§5.4.** Bei r = 2 ist ker F₁(P*) ∩ ker F₂(P*) = K₀, spezielle Linien sind also nicht echt. Jeder Punkt liegt auf höchstens ⌊7/2⌋ = 3 Linien, und 8·3 = 24 = 8·3 erzwingt Gleichheit. Der siebte Partner einer Linie trifft sie außerhalb der Basisstellen, gehört also zum selben Mitglied. Ein Mitglied hat höchstens zwei gewöhnliche Faktoren, weil es P* enthält. Alle Mitglieder sind an den neun Punkten glatt, an P* wegen r = 2, an den anderen wegen (P1). Zwölf Linien, 36 Paare, jedes genau einmal: AG(2,3).

[H] **§5.5 Fall A.** Linien der zweiten Klasse meiden die Ecken, sonst träfen sie zwei Koordinatenlinien außerhalb der Basisstellen. B/a = C für alle a ∈ A folgt, weil alle neun Paare (a,b) vorkommen. Die Gruppe {u : uB = B} wirkt frei auf B, hat also Ordnung 1 oder 3. Sie enthält drei Elemente a/a₀, also ist sie μ₃. In Charakteristik 3 gibt es μ₃ nicht, in Charakteristik 2 ist μ₃ = F₄*. **Präzisierung:** Die Basisstellen auf z = 0 sind x/y = −a. „A = B = μ₃“ ist also nach einer Skalierung so zu lesen, dass x³ = −y³ auf z = 0 gilt, und so weiter. Dann stimmt die Kubikbestimmung: Einschränkungen α(x³+y³), β(x³+z³), γ(y³+z³), Koeffizientenvergleich α = β = γ, der Rest ist durch xyz teilbar.

[H] **§5.5 Fall B.** Die Zentren sind verschieden und keine Basisstellen. Ihre Verbindung enthält keine Basisstelle, sonst gäbe es eine gemeinsame Komponente. Die sechs übrigen Linien sind Graphen affiner Abbildungen und realisieren ganz S₃. Für Charakteristik ≠ 3: Ein Dreizyklus hat φ³ = id in Aff(K), weil er drei Punkte festlässt. Eine Translation scheidet aus, weil 3c ≠ 0 ist. Also ist m ∈ μ₃ primitiv, und eine Konjugation mit einer Transposition gäbe m = m². Für Charakteristik 3: F₃×F₃, der Kubikraum ist ⟨X₁³ − X₁X₀², X₂³ − X₂X₀²⟩ (Interpolation, auch über Erweiterungen von F₃). Die acht Linien l₁X₁ + l₂X₂ = cX₀ gehören zum Mitglied l₁g₁ + l₂g₂, weil l³ = l für l ∈ F₃. Also gilt n₁h₂′ = n₂h₁′ an allen Stellen mit h ∉ K₀, und an den übrigen ist h′ = 0. Der Normalenrang ist höchstens 5 + 3 = 8. Der Rang der neun Spalten ist invariant unter linearem Koordinatenwechsel, die Rechnung in den normierten Koordinaten ist also zulässig.

[N] Eigene Kontrolle (`hesse_char2.py`). F₁, F₂ sind nach AF §4.1 aus κ gewonnen, und alle lokalen Lösungen auf allen Geraden des Körpers sind aufgezählt. Ergebnisse:
- Hesse über GF(4), GF(16) und GF(7): Normalen- und Θ-Rang 9/11, acht Rohgeraden mit h ∉ K₀, keine durch P*.
- F₃-Gitter über GF(9): 8/10, acht echte Linien.

Der Hesse-Rest ist damit auch in Charakteristik 2 lokal nicht ausgeschlossen. Dot hatte nur F₇, F₁₃ und F₁₉ gerechnet.

## 6. Kontrollen (Dot §6)

[N] `run.sh` im Ordner: Prüfsummen OK, Rückgabecode 0, 26 s, „All references identical.“ Alle drei Referenzen sind bytegleich, die Zähler stimmen mit Dots Tabelle überein (F₂ 512/9 144/448/448/64/896; F₃ 19 683/599 913/37 908/18 954/729/56 862; F₅, F₇ wie angegeben). Die Packungszahlen sind 0, 210 und 30.

[H] Zum Umfang: `check.py` prüft (B1) mit B = 0 und festen Koordinaten f = X₀, ℓ = X₁. Nach §2 ist das keine Einschränkung. Die Stichprobe für F₅ und F₇ umfasst je 300 Matrizen. Die Aussage ist ohnehin in Prosa hergeleitet, das Programm ist Kontrolle.

[H] **Präzisierung zum F₁₃-Datensatz.** Zwei der elf Stellen haben a = (0,7,4) bzw. (0,8,3), also a₀ = 0 entgegen der Normierung a₀ = 1 in AF (10). Zwei Stellen haben x = y = 0 bei h ∉ K₀. Das zweite ist zulässig, denn p und q bleiben unabhängig. Die elf a-Punkte sind verschieden, und die Ränge (9, 9, 11, 11, 11) stimmen. Dot sagt, eine gemeinsame affine Normierung sei „generisch nach Körpererweiterung möglich“. Das trifft zu (AF §4.1), ist am Datensatz aber nicht ausgeführt. Für die Aussage „kein lokaler Hesse-Ausschluss allein aus (13), (15), Paarrang und (20)“ reicht es.

## 7. §7: A₁₁ und L = 17

[H] Die Determinante der 3×3-Matrix mit Spalten M_i(u,v)^T ist eine binäre Kubik. Sie hat über dem Abschluss eine Nullstelle oder verschwindet identisch. Die Kombination M ≠ 0 hat dann Kern (u,v), also Rang 1. **Präzisierung:** Dass M ≠ 0 ist, folgt aus der Injektivität. Das ist kein neuer Schritt, sondern der Eingang, dass es bei L = 18 keine reine quadratische Relation gibt (AF §5, dim HP₂ = 18 = 6·3). Die Relation liegt im Allgemeinen erst über dem Abschluss vor. Satz B ist dort anwendbar, weil die Θ-Basis unter Körpererweiterung erhalten bleibt. Dot unterstellt ausdrücklich keine gemeinsame binäre Nullstelle. Zu L = 17: [θ_mixed] + c[θ_pure] ≠ 0 für jedes c, da die beiden Klassen eine Basis bilden. Das ist richtig und nur als Reichweite formuliert.

## 8. Teil 2: Was sich ergibt

1. [V] **Hesse-Rest als endliches Problem.** Fixiert man P* = (0:1:−1), so ist die Geometrie starr: acht Linien, je eine h-Richtung mod K₀, E₀ dreidimensional. Die einzigen freien Daten der Ω-Seite sind dann die Basen (a,b) auf den Linien, die Skalare x, y und die höchstens drei E₀-Stellen. Der Stabilisator von P* in der Hesse-Gruppe verkleinert das weiter. Die Y-Kopplung (AL (E1), Spektralbudget aus U) wird damit ein Eliminationsproblem über ℤ[ω]. Ein Zertifikat dort könnte auf alle Charakteristiken ≠ 3 übertragbar sein, mit endlich vielen Ausnahmeprimzahlen gesondert.
2. [V] **Erster Filter für K₀ = 0.** Das Argument aus §5.1 überträgt sich: Auf einer Rohgeraden liegen höchstens zwei unabhängige h, sonst teilte L alle Komponenten von κ, im Widerspruch zu P. Also gibt es mindestens ⌈11/2⌉ = 6 verschiedene Rohgeraden. Zusammen mit (S1), (B2) an jeder Basisstelle und der Regel „Basisstellen auf L = Nullstellen des Netzes auf L“ könnte eine Inzidenzpackung wie in §§5.2–5.4 entstehen. Sie wäre aber größer, weil das Netz dreidimensional ist.
3. [V] **L = 17.** Satz B gilt für F + cF₀ bei jedem c. Die gemeinsamen Nullstellen von (F + cF₀)|ℓ wandern mit c über die Gerade ℓ = 0. Jede solche Stelle verlangt zwei beitragende Rohgeraden. Das könnte mit der Quartik (31) aus AF §6.1 zu einer scharfen Inzidenzbedingung für die Normalen auf ℓ = 0 führen.

## Anhang: eigene Kontrollskripte

[N] Reines Python 3.13, ohne Fremdpakete, ausgeführt mit `python3 -I`, zusammen 41 s. Aufruf: `b1_gfq.py` zuerst; `hesse_char2.py` importiert es aus demselben Verzeichnis. SHA-256: `b1_gfq.py` `d65995d54a3e2f045faefae1202c8af79415b9201a959b8f71bac1c80821b17a`, `hesse_char2.py` `d3a7709da00f391e49e0277c52abb1edf356e46284f469c5957e5766035161b8`.

Ausgabe:

```text
GF(4): trials=150 with Theta-gain=123 double-root trials=24 one-line ablations=492: no violation
GF(8): trials=60 with Theta-gain=54 double-root trials=6 one-line ablations=432: no violation
GF(9): trials=60 with Theta-gain=51 double-root trials=9 one-line ablations=459: no violation
GF(4) Hesse: local normal/Theta rank = 9/11; raw lines with h not in K0: 8 (through P*: 0)
GF(16) Hesse: local normal/Theta rank = 9/11; raw lines with h not in K0: 8 (through P*: 0)
GF(9) char-3 grid pencil: local normal/Theta rank = 8/10; echte raw lines: 8
GF(7) Hesse: local normal/Theta rank = 9/11; raw lines with h not in K0: 8 (through P*: 0)
```


### `b1_gfq.py`

```python
#!/usr/bin/env python3
"""Independent check of Satz B (B2/B3 consequence) over non-prime fields GF(4), GF(8), GF(9),
random coordinates, F = f*A + ell*B with B != 0, AF upper-triangular lift (15)."""
import random, itertools, sys
class GF:
    def __init__(s,p,k,mod):  # mod: list of coeffs low->high, monic degree k
        s.p,s.k,s.q=p,k,p**k; s.mod=mod
        s.els=list(range(s.q))
        s.mt=[[s._mul(a,b) for b in s.els] for a in s.els]
        s.inv=[None]+[next(b for b in s.els if s.mt[a][b]==1) for a in s.els[1:]]
    def vec(s,a): return [(a//s.p**i)%s.p for i in range(s.k)]
    def num(s,v): return sum(c*s.p**i for i,c in enumerate(v))
    def add(s,a,b): return s.num([(x+y)%s.p for x,y in zip(s.vec(a),s.vec(b))])
    def neg(s,a): return s.num([(-x)%s.p for x in s.vec(a)])
    def sub(s,a,b): return s.add(a,s.neg(b))
    def _mul(s,a,b):
        va,vb=s.vec(a),s.vec(b); r=[0]*(2*s.k)
        for i,x in enumerate(va):
            for j,y in enumerate(vb): r[i+j]=(r[i+j]+x*y)%s.p
        for d in range(2*s.k-1,s.k-1,-1):
            c=r[d]
            if c:
                r[d]=0
                for i,m in enumerate(s.mod[:s.k]): r[d-s.k+i]=(r[d-s.k+i]-c*m)%s.p
        return s.num(r[:s.k])
    def mul(s,a,b): return s.mt[a][b]
def dot(K,u,v):
    r=0
    for x,y in zip(u,v): r=K.add(r,K.mul(x,y))
    return r
def cross(K,a,b):
    return [K.sub(K.mul(a[(i+1)%3],b[(i+2)%3]),K.mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def rref(K,rows,n):
    R=[list(r) for r in rows]; piv=[]
    for j in range(n):
        k=len(piv); h=next((i for i in range(k,len(R)) if R[i][j]),None)
        if h is None: continue
        R[k],R[h]=R[h],R[k]; iv=K.inv[R[k][j]]; R[k]=[K.mul(x,iv) for x in R[k]]
        for i in range(len(R)):
            if i!=k and R[i][j]:
                c=R[i][j]; R[i]=[K.sub(x,K.mul(c,y)) for x,y in zip(R[i],R[k])]
        piv.append(j)
    return R,piv
def rank(K,rows):
    if not rows: return 0
    return len(rref(K,rows,len(rows[0]))[1])
def kernel(K,rows,n):
    R,piv=rref(K,rows,n); B=[]
    for j in range(n):
        if j in piv: continue
        z=[0]*n; z[j]=1
        for i,k in enumerate(piv): z[k]=K.neg(R[i][j])
        B.append(z)
    return B
MON=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
def quad_from(K,f,A,l,B):
    # F = f*A + l*B, A,B: 3 (X-index) x 3 (H-index). returns coeff[mon][hidx]
    C=[[0]*3 for _ in MON]
    for mi,(i,k) in enumerate(MON):
        for hcomp in range(3):
            c=0
            for (u,v) in {(i,k),(k,i)}:
                c=K.add(c,K.mul(f[u],A[v][hcomp])); c=K.add(c,K.mul(l[u],B[v][hcomp]))
            C[mi][hcomp]=c
    return C
def projpts(K):
    for i in range(3):
        for t in itertools.product(K.els,repeat=2-i): yield [0]*i+[1]+list(t)
def run(K,trials,seed):
    rng=random.Random(seed); stats=[0,0,0,0]
    pts=list(projpts(K))
    for _ in range(trials):
        while True:
            l=[rng.choice(K.els) for _ in range(3)]
            if any(l): break
        Sset=[P for P in pts if dot(K,l,P)==0]; S=rng.choice(Sset)
        while True:
            f=[rng.choice(K.els) for _ in range(3)]
            if any(f) and dot(K,f,S)==0 and rank(K,[f,l])==2: break
        A=[[rng.choice(K.els) for _ in range(3)] for _ in range(3)]
        B=[[rng.choice(K.els) for _ in range(3)] for _ in range(3)]
        double = rng.random()<0.15
        if double:
            # force A(S)=0 as H-valued value: A(S)_h = sum_v S_v A[v][h]
            # adjust the last nonzero coordinate row of A
            v0=max(v for v in range(3) if S[v])
            for hcomp in range(3):
                s=0
                for v in range(3):
                    if v!=v0: s=K.add(s,K.mul(S[v],A[v][hcomp]))
                A[v0][hcomp]=K.mul(K.neg(s),K.inv[S[v0]])
        C=quad_from(K,f,A,l,B)
        rows=[]
        for n0 in pts:
            a,b=kernel(K,[n0],3); n=cross(K,a,b)
            va=[K.mul(a[i],a[k]) for i,k in MON]; vb=[K.mul(b[i],b[k]) for i,k in MON]
            # s*t coefficient of (s a_i + t b_i)(s a_k + t b_k); equals 2 a_i b_i for i == k
            vab=[K.add(K.mul(a[i],b[k]),K.mul(b[i],a[k])) for i,k in MON]
            la,lb=dot(K,l,a),dot(K,l,b)
            eq=[[dot(K,va,[C[m][hc] for m in range(6)]) for hc in range(3)]+[K.neg(la),0],
                [dot(K,vab,[C[m][hc] for m in range(6)]) for hc in range(3)]+[K.neg(lb),la],
                [dot(K,vb,[C[m][hc] for m in range(6)]) for hc in range(3)]+[0,lb]]
            for sol in kernel(K,eq,5):
                h=sol[:3]; x=sol[3]
                # AF (15): theta = l(b) x - sum_{i<=k} b_i a_k f_ik . h
                tb=0
                for m,(i,k) in enumerate(MON):
                    tb=K.add(tb,K.mul(K.mul(b[i],a[k]),dot(K,C[m],h)))
                th=K.sub(K.mul(lb,x),tb)
                Nrow=[K.mul(u,v) for u in n for v in h]
                through = dot(K,n,S)==0
                isl = rank(K,[n,l])==1
                contrib = through and not isl and dot(K,[dot(K,S,[A[v][hc] for v in range(3)]) for hc in range(3)],h)!=0
                rows.append((Nrow,th,through,isl,tuple(n),contrib))
        N=[r[0] for r in rows]; T=[r[0]+[r[1]] for r in rows]
        gain=rank(K,T)-rank(K,N)
        lines={}
        for r in rows:
            if r[5]:
                key=tuple(rref(K,[list(r[4])],3)[0][0]); lines[key]=1
        # prediction of Satz B: gain possible only if >=2 distinct contributing lines
        if len(lines)<2: assert gain==0,(gain,len(lines))
        if double: assert gain==0 and not lines
        # ablation: keep non-through lines, ell, and only one contributing line
        for keep in lines:
            rr=[r for r in rows if (not r[2]) or r[3] or tuple(rref(K,[list(r[4])],3)[0][0])==keep]
            assert rank(K,[r[0]+[r[1]] for r in rr])==rank(K,[r[0] for r in rr])
            stats[3]+=1
        stats[0]+=1; stats[1]+=gain; stats[2]+=double
    print(f'GF({K.q}): trials={stats[0]} with Theta-gain={stats[1]} double-root trials={stats[2]} one-line ablations={stats[3]}: no violation')
if __name__=='__main__':
    run(GF(2,2,[1,1,1]),150,11)      # x^2+x+1
    run(GF(2,3,[1,1,0,1]),60,12)     # x^3+x+1
    run(GF(3,2,[1,0,1]),60,13)       # x^2+1
```

### `hesse_char2.py`

```python
#!/usr/bin/env python3
"""Independent: Hesse pencil in characteristic 2 (GF(4), GF(16)) -- local Omega ranks,
and the char-3 grid pencil over GF(9). Uses AF 4.1 recipe to get F1,F2 from kappa."""
import sys, itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from b1_gfq import GF, dot, cross, rank, kernel, rref, MON, projpts
def padd(K,P,Q):
    R=dict(P)
    for e,c in Q.items(): R[e]=K.add(R.get(e,0),c)
    return {e:c for e,c in R.items() if c}
def pmul(K,P,Q):
    R={}
    for e1,c1 in P.items():
        for e2,c2 in Q.items():
            e=tuple(x+y for x,y in zip(e1,e2)); R[e]=K.add(R.get(e,0),K.mul(c1,c2))
    return {e:c for e,c in R.items() if c}
def lin(K,c): return {tuple(int(i==j) for j in range(3)):c[i] for i in range(3) if c[i]}
def build(K,kappa):
    # kappa: list of 3 cubic dicts (H components). AF 4.1: F1 = (part of kappa w/o X1)/X2; F2=(X2F1-kappa)/X1
    F1=[];F2=[]
    for k in kappa:
        assert k.get((3,0,0),0)==0
        p={e:c for e,c in k.items() if e[1]==0}
        f1={(e[0],e[1],e[2]-1):c for e,c in p.items()}; assert all(e[2]>=1 for e in p)
        r=padd(K,pmul(K,{(0,0,1):1},f1),{e:K.neg(c) for e,c in k.items()})
        assert all(e[1]>=1 for e in r)
        f2={(e[0],e[1]-1,e[2]):c for e,c in r.items()}
        F1.append(f1);F2.append(f2)
    return F1,F2
def quadcoef(Fi):  # Fi: list of 3 quadric dicts -> C[mon][h]
    C=[]
    for (i,k) in MON:
        e=[0,0,0]; e[i]+=1; e[k]+=1; e=tuple(e)
        C.append([Fi[h].get(e,0) for h in range(3)])
    return C
def local_rows(K,Fs,ls):
    Cs=[quadcoef(F) for F in Fs]; rows=[]; info=[]
    for n0 in projpts(K):
        a,b=kernel(K,[n0],3); n=cross(K,a,b)
        va=[K.mul(a[i],a[k]) for i,k in MON]; vb=[K.mul(b[i],b[k]) for i,k in MON]
        vab=[K.add(K.mul(a[i],b[k]),K.mul(b[i],a[k])) for i,k in MON]
        eq=[]
        for C,l in zip(Cs,ls):
            la,lb=dot(K,l,a),dot(K,l,b)
            eq+=[[dot(K,va,[C[m][h] for m in range(6)]) for h in range(3)]+[K.neg(la),0],
                 [dot(K,vab,[C[m][h] for m in range(6)]) for h in range(3)]+[K.neg(lb),la],
                 [dot(K,vb,[C[m][h] for m in range(6)]) for h in range(3)]+[0,lb]]
        for sol in kernel(K,eq,5):
            h=sol[:3];x=sol[3]; th=[]
            for C,l in zip(Cs,ls):
                tb=0
                for m,(i,k) in enumerate(MON): tb=K.add(tb,K.mul(K.mul(b[i],a[k]),dot(K,C[m],h)))
                th.append(K.sub(K.mul(dot(K,l,b),x),tb))
            rows.append([K.mul(u,v) for u in n for v in h]+th); info.append((tuple(n),tuple(h)))
    return rows,info
def hesse(K):
    one=1
    X0=lin(K,[1,0,0]);X1=lin(K,[0,1,0]);X2=lin(K,[0,0,1])
    x=X1;y=X0;z=padd(K,X2,{e:K.neg(c) for e,c in X0.items()})
    cube=lambda p:pmul(K,p,pmul(K,p,p))
    k0=padd(K,padd(K,cube(x),cube(y)),cube(z)); k1=pmul(K,x,pmul(K,y,z))
    F1,F2=build(K,[k0,k1,{}])
    rows,info=local_rows(K,[F1,F2],[[0,1,0],[0,0,1]])
    N=[r[:9] for r in rows]
    echte={n for (n,h) in info if h[0] or h[1]}
    special=[n for n in echte if n[0]==0]
    print(f'GF({K.q}) Hesse: local normal/Theta rank = {rank(K,N)}/{rank(K,rows)}; raw lines with h not in K0: {len(echte)} (through P*: {len(special)})')
def grid3(K):
    X0=lin(K,[1,0,0]);X1=lin(K,[0,1,0]);X2=lin(K,[0,0,1])
    cube=lambda p:pmul(K,p,pmul(K,p,p))
    neg=lambda P:{e:K.neg(c) for e,c in P.items()}
    g1=padd(K,cube(X1),neg(pmul(K,X1,pmul(K,X0,X0))))
    g2=padd(K,cube(X2),neg(pmul(K,X2,pmul(K,X0,X0))))
    # need kappa(P*)=0 with P*=(1:0:0): yes. Pencil (g1,g2) in H-coords 0,1, K0 = coord 2
    F1,F2=build(K,[g1,g2,{}])
    rows,info=local_rows(K,[F1,F2],[[0,1,0],[0,0,1]])
    N=[r[:9] for r in rows]
    echte={n for (n,h) in info if h[0] or h[1]}
    print(f'GF({K.q}) char-3 grid pencil: local normal/Theta rank = {rank(K,N)}/{rank(K,rows)}; echte raw lines: {len(echte)}')
if __name__=='__main__':
    hesse(GF(2,2,[1,1,1]))
    hesse(GF(2,4,[1,1,0,0,1]))   # x^4+x+1
    grid3(GF(3,2,[1,0,1]))
    hesse(GF(7,1,[0]))          # cross-check with Dot's F7 line
```
