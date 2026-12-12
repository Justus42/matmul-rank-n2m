> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 16:11
> - Batch: Auftrag claude:msgbatch_017cHcaweQ8zyA7qxQHeF2ge, abgegeben 12.12.2026, 15:48, fertig 12.12.2026, 15:58
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 57.756 · Ausgabe 70.348 (davon Denken 60.487)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,64 US-$ (Eingabe 57.756 × 4 $/M, Ausgabe inkl. Denken 70.348 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Satz 10 nach der Gegenlese: Abhängigkeit von Satz 8, Reparatur, korrigierte Fassungen

## 0. Ergebnis in Kürze

- **Urteil: Satz 10 trägt mit Reparatur.** Die Grenze 69/14 in 𝔓 bleibt, die Reparaturen sind lokal.
- **hergeleitet (Prosa):** Die Erblichkeit (H) und Satz 9 benutzen Satz 8 nicht.
- **hergeleitet (Prosa):** Satz 10 benutzt Satz 8 an genau einer Stelle, im Fall ℓ₀ = 2 von Punkt 1.
  - Gebraucht wird dort nur die Hälfte „r < 2 ⇒ dim U^⊥ ≥ 1“. Diese Hälfte gilt, auch laut Neon.
  - Der alte Schritt hat trotzdem eine Lücke: Er behandelt nur das reine Zweikeim-Pushout. In einem Kern aus 𝔓 kann der Zeilenraum des Paars ein echter Quotient davon sein (ΔD > 0, geerbte Relationen).
  - Ersatz ist ein Zählargument (§4, Lemma K), das weder ΔD noch σ(Ω₀) braucht.
- **hergeleitet (Prosa):** Zwei weitere Fehlstellen, unabhängig von Neons Liste:
  - Im Fall ℓ₀ = 7 fehlt eine Möglichkeit: Der achte Term des zweiten Keims kann die Pappus-Gerade des ersten sein. Das ist linear und geometrisch realisierbar. (H) schließt es aus.
  - „f = 0“ mit f = 9k − D stimmt wörtlich nicht. Der compact-Kern (74/15) liegt in 𝔓 und hat D = 9k + 1. Richtig ist: Die lokalen Gewichtseinschränkungen sind unabhängig, also D ≥ 9k.
- Neons Lücken zur Fall-Tabelle (Zeilen 3 und 4) und zu den Zusätzen 1 und 2 braucht Satz 10 nicht.
- **Abbruchregel:** Für die Steigung bleibt es bei einer Umformulierung. Keine Schranke verschiebt sich.

## 1. Festlegungen

**übernommen (Quelle)** — Bezeichnungen aus `fable-pappus-mechanismus.md` §1 und `fable-dichte.md` §1: F, N, ŝ_{t,i}, Ω_c, N_c, D, M, e, T_t = H_t ⊗ R_t, U, Λ, η_t.

**hergeleitet (Prosa)** — Festlegungen, die bisher fehlten:

- **x** ist definiert durch dim U = 4ℓ − D − x. Es zählt die Relationen zwischen den 4ℓ Erzeugern, die keine Fächer sind.
- **zulässig** heißt:
  - (Z1) N ∩ F_t = 0 für alle t,
  - (Z2) N ist fächererzeugt,
  - (Z3) x = 0.
  - Dann ist m = 2ℓ − D + e und dim U^⊥ = σ = 2ℓ − 2D + 3e ≥ 0.
  - Das ist meine Lesart; die Vorgängerdateien benutzen das Wort ohne Definition. Satz 10′ braucht davon nur (Z3).
- **Teilkern** zu Ω′ ⊂ Ω: Zeilenraum R_{Ω′} = Σ_{t∈Ω′} R_t, U_{Ω′} = Σ_{t∈Ω′} T_t ⊂ K³ ⊗ R_{Ω′}.
  - D(Ω′) = Σ_c dim(N_c ∩ K^{Ω_c∩Ω′}).
  - e(Ω′) = dim(M ∩ K^{Ω′}).
  - r(Ω′) = dim(N ∩ F_{Ω′}) − (D(Ω′) − e(Ω′)) ≥ 0. Das sind die geerbten Zeilenrelationen (Neons r₀).
  - **σ(Ω′) := dim U_{Ω′}^⊥ = 3·dim R_{Ω′} − dim U_{Ω′}**. Das ist nicht der formale Ausdruck.

**Lemma E (exakte Erblichkeit).** In einem Kern mit x = 0 gilt für jedes Ω′:

1. dim U_{Ω′} = 4|Ω′| − D(Ω′).
2. dim R_{Ω′} = 2|Ω′| − D(Ω′) + e(Ω′) − r(Ω′).
3. σ(Ω′) = 2|Ω′| − 2D(Ω′) + 3e(Ω′) − 3r(Ω′) ≥ 0.

Daraus folgt **(H)**: D(Ω′) ≤ |Ω′| + (3/2)·e(Ω′). Aus Punkt 3 mit Ω′ = Ω folgt außerdem ℓ − m ≤ e/2.

*Begründung.*

- Jede Koordinate (t, i) des Koeffizientenraums gehört zu genau einem farbigen Punkt. Die Relationen des ganzen Kerns sind ⊕_c N_c. Eine solche Relation hat ihren Träger genau dann in Ω′, wenn jede Komponente ihn dort hat. Das gibt Punkt 1.
- Der Kern von ⊕_c (N_c ∩ K^{Ω_c∩Ω′}) → F ist M ∩ K^{Ω′} (Dreipunkt-Identität). Das gibt Punkt 2.
- Punkt 3 ist die Differenz. ∎

Lemma E schließt Neons Lücke 5 (Erblichkeit von x = 0). Die Mehrdeutigkeit von σ(Ω₀) schadet (H) nicht, weil r(Ω′) mit dem günstigen Vorzeichen eingeht.

## 2. Satz 8 in korrigierter Fassung

**hergeleitet (Prosa)**; die Bilanz x + ΔD = σ(Ω₀) − r ist **übernommen (Neon, `antigravity-gegenlese-satz8.md` §1)** und hier nachgerechnet.

**Voraussetzungen.**

- 𝒦₁, 𝒦₂ sind zulässige Kerne über demselben K³ mit σ₁ = σ₂ = 1. Also ist U_i = ker Λ_i.
- Ω₀ ist eine Menge von Termen, die in beiden Kernen mit demselben Rahmen (g_t, h_t) vorkommen.
- Zeilenverträglichkeit: N₁ ∩ F_{Ω₀} = N₂ ∩ F_{Ω₀}. Dann ist V₀ := F_{Ω₀}/(N_i ∩ F_{Ω₀}) in beiden Kernen der Zeilenraum von Ω₀, mit ρ_t ↦ ρ_t und σ_t ↦ σ_t.
- Der verklebte Kern hat Ω = Ω₁ ∪_{Ω₀} Ω₂ und N = N₁ + N₂, also V = V₁ ⊕_{V₀} V₂. Terme außerhalb von Ω₀ bleiben getrennt, auch bei gleichem gefärbtem Tripel.

**Größen.**

- m₀ = dim V₀, U₀ = Σ_{t∈Ω₀} T_t, σ(Ω₀) = dim U₀^⊥ = 3m₀ − dim U₀.
- r = dim Spann(Λ₁|_{K³⊗V₀}, Λ₂|_{K³⊗V₀}) ≤ σ(Ω₀).
- ΔD = D − (D₁ + D₂ − D(Ω₀)) ≥ 0, die Zahl der neuen Fächerrelationen.

**Satz 8′.**

- (a) Stets gilt ℓ = ℓ₁ + ℓ₂ − ℓ₀, m = m₁ + m₂ − m₀, (Z1), (Z2), dim U^⊥ = 2 − r und **x + ΔD = σ(Ω₀) − r**.
- (b) Der verklebte Kern ist genau dann zulässig mit σ = 0, wenn **r = 2 und σ(Ω₀) = 2 + ΔD** ist.
- (c) Hinreichend: r = 2 und σ(Ω₀) = 2. Dann ist ΔD = 0. Geometrische Übereinstimmungen außerhalb von Ω₀ erzeugen in diesem Fall keine neuen Fächer.
- (d) Hindernis: Ist r ≤ 1, so trägt U eine Schlupfform ≠ 0. Sie ist Λ₁ auf K³ ⊗ V₁ und ein passendes Vielfaches von Λ₂ auf K³ ⊗ V₂.

*Begründung.*

- Wegen gleicher T_t auf Ω₀ ist U = U₁ + U₂. In V ist V₁ ∩ V₂ = V₀.
- U₁ ∩ U₂ ist der gemeinsame Kern der beiden Einschränkungen und hat Dimension 3m₀ − r. Also ist dim U = 3m − 2 + r.
- Die Relationen haben Dimension 4ℓ − 3m + 2 − r = D + x. Mit D_i = 4ℓ_i − 3m_i + 1 und D(Ω₀) = 4ℓ₀ − 3m₀ + σ(Ω₀) (Lemma E) folgt die Bilanz.
- (b) ist x = 0 zusammen mit r = 2. (c) folgt aus x, ΔD ≥ 0. ∎

Das alte (ii) ist also (c). Die alte Richtung (i) ⇒ (ii) gilt nur bei ΔD = 0.

**Fälle (korrigiert).**

| Ω₀ | Bedingungen an Ω₀ | m₀ | σ(Ω₀) | Bedingung für σ = 0 |
|---|---|---:|---:|---|
| ein Term t | dim R_t = 2 | 2 | 2 | λ¹_t, λ²_t linear unabhängig (Tripel mit Summe null) |
| Kante {a, b} | gemeinsamer farbiger Punkt c, η_a ∦ η_b, einzige Zeilenrelation ist der Fächer an c | 3 | 2 | Endwertpaare (u¹_a, u¹_b), (u²_a, u²_b) linear unabhängig |
| Pfad, j ≥ 2 Terme | aufeinanderfolgende Kanten an verschiedenen Ecken jedes inneren Terms; D(Ω₀) = j − 1, e = 0, r(Ω₀) = 0 | j + 1 | 2 | Endwertpaare linear unabhängig |
| Randfall: eine Zeile (Satz 4a) | Ω₀ = ∅, V₀ = K·y, y in beiden Kernen am selben farbigen Punkt | 1 | 3 | r = 2; hier ist ΔD = 1, kein Standardfall |

- Für die Folgerung „69 bei m = 14“ zählt nur Zeile 1. Sie fällt unter (c) und ist von der Korrektur nicht berührt.
- Die M7-Kontrolle (Anteil 1/4) benutzt nur r bei einem gemeinsamen Term und bleibt ebenfalls unberührt.
- **übernommen (Neon §3):** Zusatz 2 braucht zwei Fälle. Beim Stern mit drei Kanten an drei Ecken ist ẽ ≥ 1 > 3e. Bei zwei Kanten an derselben Ecke ist 2D − D̃ ≥ 1. Beides gibt x ≥ 1 und vererbt sich nach Lemma E.

## 3. Satz 9 (Kantenlemma): hängt nicht an Satz 8

**hergeleitet (Prosa), Handrechnung** — Satz 9 betrifft einen einzelnen Keim und benutzt nur Satz 3. Ich habe ihn in ChatGPTs Koordinaten (t, v) noch einmal gerechnet, mit den Rahmen aus der Tabelle zu Satz 3 und η_t = g_t × h_t.

- An A₂, B₂, C₁ verschwindet λ. Also ist λ₍₂,₀₎ = (0, u, −u), λ₍₂,₁₎ = (0, w, −w), λ₍₀,₂₎ = (b, 0, −b), λ₍₀,₁₎ = (d, −d, 0).
- Fächer an C₂, dritte Koordinate: b = u(v−1)/(tv).
- Fächer an B₁, dritte Koordinate: d = w(v−1)(t−1)/t.
- Fächer an A₀, zweite Koordinate: d = b·v(1−t).
- Daraus folgt **w = −u**. Das stimmt mit §3 der alten Datei und mit ChatGPTs Identität (3) überein.

**Satz 9′.** Sei {a, b} eine Kante eines Pappus-Keims am farbigen Punkt c. Dann liegt Λ|_{K³⊗V₀} auf einer Geraden in U₀^⊥, die nur von den beiden Termen abhängt (Rahmen, Zeilen, Fächerrelation an c), nicht vom übrigen Keim.

- Für Farbe 1 mit g_a = g_b und σ_a + σ_b = 0 gilt: Λ(σ_a) = Λ(σ_b) = 0, Λ(ρ_a) = −u·η_a, Λ(ρ_b) = u·η_b.
- Die Aussage ist symmetrisch in a, b und ändert sich nicht, wenn man beide Rahmen oder beide Zeilenpaare gemeinsam skaliert.
- Für Kanten an B₂ und C₁ färbt man um. U, V₀ und Λ hängen nicht an der Farbbenennung, und ein umgefärbter L₈ ist wieder ein L₈ in der Normalform.
- Λ|_{K³⊗V₀} ist nicht null, weil u ≠ 0 ist (Satz 3).

**Folge.** Zwei Keime mit gemeinsamer Kante und dort proportionalen Gewichten haben r = 1.

## 4. Satz 10 in korrigierter Fassung

**hergeleitet (Prosa)** —

**Klasse 𝔓 (präzisiert).** Ein Kern liegt in 𝔓, wenn gilt:

- Er ist linear: Zwei Terme teilen höchstens einen farbigen Punkt.
- M hat eine Basis μ₁, …, μ_k mit Trägern S₁, …, S_k.
- Jedes S_i ist mit seinen neun farbigen Punkten ein nicht entartet eingebetteter L₈.
- Jedes S_i enthält einen Term, der in keinem anderen S_j liegt.
- Terme außerhalb von ∪S_i und Fächer, die keine Gewichtseinschränkungen sind, sind erlaubt.

**Größen.**

- s := 8k − |∪S_i|.
- f_w := Σ_c (n_c − dim Spann{μ_i|_{Ω_c}}), wobei n_c die Zahl der Keime durch c ist. Das zählt die Abhängigkeiten zwischen lokalen Gewichtseinschränkungen.
- Es gilt D ≥ 9k − f_w, und dasselbe für jede Teilfamilie.

**Satz 10′.** In jedem Kern aus 𝔓 mit x = 0 gilt:

1. Zwei Keime teilen höchstens einen Term.
2. f_w = 0. Also ist 9k ≤ D ≤ ℓ + 3k/2.
3. Kein Term liegt in drei Keimen, und die Paare mit gemeinsamem Term bilden ein Matching. Also ist s ≤ k/2.
4. ℓ ≥ 15k/2 und ℓ − m ≤ k/2, also 6m − ℓ ≥ (69/14)·m.
   - Gleichheit gilt genau dann, wenn Ω = ∪S_i ist, das Matching perfekt ist und σ = 0 gilt.
   - Dann ist D = 9k, und der Kern ist die direkte Summe von k/2 M7-Paaren.

*Begründung.* Wegen der privaten Terme ist e(∪_{i∈G′} S_i) = k′ für jede Teilfamilie G′. (H) lautet dann s′ ≤ k′/2 + f′_w.

**Zu 1.** Für ein Paar mit ℓ₀ gemeinsamen Termen gibt (H) ℓ₀ ≤ 1 + f₀. Dabei zählt f₀ die Punkte, an denen beide Keime denselben Fächer mit proportionalen Gewichten haben.

- Die Fächer des L₈ sind:
  - A₀ {00, 01, 02}, A₁ {10, 11, 12}, A₂ {20, 21},
  - B₀ {00, 10, 20}, B₁ {01, 11, 21}, B₂ {02, 12},
  - C₀ {00, 12, 21}, C₁ {01, 10}, C₂ {02, 11, 20}.
- ℓ₀ = 3, …, 6: In eine Menge aus ℓ₀ Termen passen höchstens ℓ₀ − 2 volle Fächer (1, 2, 3, 4). An der Liste abgezählt.
- ℓ₀ = 7 (**neu**): Beide Keime haben dieselben neun Punkte. Der zweite ist das lateinische Quadrat ohne eine Zelle t.
  - Der achte Term des zweiten Keims ist entweder das Tripel des fehlenden Terms (nicht linear) oder die Pappus-Gerade p des ersten Keims.
  - Im zweiten Fall stimmen die Fächer nur an den Punkten außerhalb von p ∪ t überein. Das sind höchstens vier, also f₀ ≤ 4 < 6.
- ℓ₀ = 8 widerspricht den privaten Termen.
- ℓ₀ = 2: Dann ist f₀ = 1, also eine gemeinsame Kante mit proportionalen Gewichten. Das schließt Lemma K aus.

**Lemma K (ersetzt den Verweis auf Satz 8).** In einem Kern mit x = 0 gibt es keine zwei Pappus-Keime mit privaten Termen, die genau eine Kante {a, b} mit proportionalen Gewichten teilen.

- Sei Ω′ = S₁ ∪ S₂, also ℓ′ = 14 und e′ = 2. Sei D′ = D(Ω′) und n′ = dim(N ∩ F_{Ω′}).
- Es gilt D′ ≥ 17 und n′ ≥ dim(N₁ + N₂) = 15.
- Lemma E gibt n′ ≥ D′ − 2 und 56 − D′ = dim U_{Ω′} ≤ 3·(28 − n′).
- Daraus folgt D′ ≤ 17, also D′ = 17 und n′ = 15.
- Dann ist R_{Ω′} genau das Pushout V₁ ⊕_{V₀} V₂ der Dimension 13, und dim U_{Ω′} = 39 = 3·13.
- Nach Satz 9′ ist r = 1. Nach Satz 8′ (d) ist dim U_{Ω′} ≤ 38. Widerspruch. ∎

Lemma K lässt zusätzliche Zeilenrelationen, neue Fächer zwischen den beiden Keimen und weitere Keime zu.

**übernommen (ChatGPT, `chatgpt-pappus-warum-rang-38.md` §3):** Ein zweiter, unabhängiger Weg ist die Relation (4) mit zwölf Q-Koeffizienten ≠ 0. Sie überlebt jeden Quotienten.

**Zu 2.** Sei G* eine kleinste Teilfamilie mit f_w > 0, aus k* Keimen.

- Eine Abhängigkeit an einem Punkt c benutzt alle k* Keime. Jeder Term an c liegt in mindestens zwei von ihnen. Also ist s* ≥ k*.
- k* = 1 ist unmöglich; k* = 2 widerspricht Punkt 1.
- k* = 3: Die drei Fächer an c sind die Seiten eines Dreiecks aus den drei gemeinsamen Termen, und s* = 3.
  - Ein zweiter abhängiger Punkt bräuchte dieselben drei Terme. Das widerspricht der Linearität.
  - Also ist f*_w ≤ 1, und (H) verlangt 3 ≤ 3/2 + 1.
- k* ≥ 4: Jedes Tripel hat f_w = 0, also s′ ≤ 1. Die Paare bilden ein Matching, also s* ≤ k*/2 < k*.

**Zu 3.** Mit f_w = 0 gibt (H) für jedes Tripel s′ ≤ 1.

**Zu 4.** ℓ ≥ |∪S_i| = 8k − s ≥ 15k/2. Aus Lemma E folgt ℓ − m ≤ e/2 = k/2 ≤ ℓ/15.

- Bei Gleichheit ist D = ℓ + 3k/2 = 9k. Dann ist jeder Fächer eine Gewichtseinschränkung, und N zerfällt nach Paaren. ∎

**übernommen (Codex, 69er; Satz 8′ (c), Zeile 1):** Gleichheit wird angenommen.

## 5. Wo die alte Herleitung Satz 8 oder die Lücken berührt

| Schritt | benutzt | Befund |
|---|---|---|
| (H) | x = 0, Erblichkeit | kein Satz 8; Erblichkeit fehlte, jetzt Lemma E |
| Satz 9 | Satz 3 | kein Satz 8 |
| Satz 10.1, ℓ₀ = 3…6 | (H), Abzählung | trägt |
| Satz 10.1, ℓ₀ = 7 | Linearität | Fall „Pappus-Gerade“ fehlte; mit (H) geschlossen |
| Satz 10.1, ℓ₀ = 2 | Satz 9 und Satz 8, Richtung (i) ⇒ (ii), Hälfte r = 2 | Hälfte gilt, Schritt deckt aber nur das reine Pushout; durch Lemma K ersetzt |
| Satz 10.2 | (H), Punkt 1 | f war als 9k − D definiert; richtig ist f_w |
| Satz 10.3, 10.4 | (H) | tragen; Gleichheitsfall jetzt ausformuliert |
| Tabelle Zeilen 3, 4; Zusätze 1, 2 | – | in Satz 10 nicht benutzt |

Der Satz „jeder Block mit D < 9k hat x ≥ 1“ aus §4 der alten Datei bleibt, weil D < 9k f_w > 0 erzwingt.

## 6. Messaufträge für Codex

Vor jeder Messung die Blockkontrolle.

- **R1, Abzählung.** Für alle Teilmengen der acht L₈-Terme die Zahl der vollen Fächer. Erwartung der Maxima für ℓ₀ = 2, …, 7: 1, 1, 2, 3, 4, 6.
- **R2, Kantenlemma.** Über ℤ[t, v, 1/(tv(t−1)(v−1))] und über F₂[t, v] ebenso lokalisiert:
  - Λ des Keims ausrechnen.
  - Erwartung: u_a + u_b = 0 an allen drei Kanten (nach Umfärbung für B₂ und C₁).
  - Erwartung: Die drei Zeilen aus §3 (b, d, w = −u) stimmen.
- **R3, Lemma K.** Zwei Keime mit gemeinsamer Kante und proportionalen Gewichten:
  - Im reinen Pushout: Erwartung m = 13, D = 17, ΔD = 0, dim U = 38, x = 1.
  - Mit zusätzlichen Zeilenidentifikationen und als Teil größerer Blöcke: Erwartung stets x ≥ 1.
- **R4, ℓ₀ = 7.** Volle Pappus-Konfiguration mit neun Termen und zwei Gewichten auf L ∖ {p} und L ∖ {t}. Erwartung: (Z1) verletzt oder x ≥ 1.
- **R5, Satz 8′.** Für die 512 M7-Paare über GF(3) und einen compact-Kern: r, σ(Ω₀), ΔD, x ausgeben und x + ΔD = σ(Ω₀) − r kontrollieren. Erwartung bei compact: σ(Ω₀) = 3, ΔD = 1, r = 2.
- **R6, Lemma E.** Für alle Blöcke im Bestand mit x = 0 und zufällige Ω′: dim U_{Ω′} = 4|Ω′| − D(Ω′) und r(Ω′).
- **R7, Satz 10′ (ersetzt K4).**
  - Suche bis k = 6 nach Kernen aus 𝔓 mit x = 0 und f_w > 0, oder mit zwei gemeinsamen Termen eines Paars. Erwartung: keine.
  - Dazu D − 9k tabellieren. Erwartung: ≥ 0, bei compact gleich 1.

## 7. Lücken

**offen** —

- Ob „zulässig“ in den Vorgängerdateien mehr verlangt als (Z1) bis (Z3). Für Satz 10′ ist das unschädlich; für die Existenzrichtung von Satz 8′ wäre es zu prüfen.
- Satz 9′ für die Kanten an B₂ und C₁ stützt sich auf das Umfärben. ChatGPT markiert dieselbe Stelle als gegenzulesen; R2 misst sie.
- Satz 10′ braucht weiterhin Linearität und private Terme. Außerhalb von 𝔓 sagt er nichts.
- Lemma K, die Abzählung und die Handrechnung in §3 sind Handarbeit.

## 8. Urteil

**Satz 10: trägt mit Reparatur.**

- Es fällt nichts von der Aussage 6m − ℓ ≥ (69/14)·m in 𝔓.
- Geändert sind:
  - Punkt 2: f_w = 0 und D ≥ 9k statt „f = 0“.
  - Der Fall ℓ₀ = 2: Lemma K statt Satz 8.
  - Der Fall ℓ₀ = 7: ergänzt.
  - Die Definitionen: zulässig, σ(Ω₀) = dim U₀^⊥, ΔD.
- Satz 8 gilt in der Form 8′ (b): r = 2 und σ(Ω₀) = 2 + ΔD.

**Steigung:** unverändert. Für jeden Körper außer F₂ liegt lim R/m zwischen 63/13 bzw. 354/73 (übernommen) und 69/14 (übernommen). In 𝔓 ist 69/14 die Grenze (hergeleitet, Satz 10′). Gerechnet habe ich nichts außer den Handrechnungen in §3 und §4.
