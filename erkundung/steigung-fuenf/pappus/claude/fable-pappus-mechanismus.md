> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 10:45
> - Batch: Auftrag claude:msgbatch_013ZWdcRNJgyDQVRcxCuCLjQ, abgegeben 12.12.2026, 10:35, fertig 12.12.2026, 10:39
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 183.932 · Ausgabe 16.227 (davon Denken 5.064)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,06 US-$ (Eingabe 183.932 × 4 $/M, Ausgabe inkl. Denken 16.227 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 183.670 Tokens (Ursprung: Eingabe 55.670, Ausgabe 128.000), gemeldet 183.932
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Mechanismus: welche Eigenschaft das Produkt spart

## 0. Ergebnis in Kürze

- **Die Abbruchregel greift nicht.** Es gibt eine erklärende Eigenschaft, und sie besteht aus zwei Zählgrößen.
- **hergeleitet (Prosa):** Unter Farbdirektheit und Fächerreinheit ist ε höchstens die Dimension eines Raums M von Termgewichten, mit Gleichheit bei fächererzeugtem N. Grund ist die Dreipunkt-Identität: Die drei Eckzeilen eines Terms sind linear abhängig, die drei Eckelemente nicht. M hängt nur an den Zeilenrelationen, nicht an der linken Geometrie.
- **hergeleitet (Prosa):** σ ist die Dimension eines Raums von Schlupfformen Λ und hängt nur an den linken Geraden. Bei n = 3 ist ε ≡ σ (mod 2). Ein Kern mit einem einzigen Gewicht behält also σ ≥ 1. Ein Produkt weniger heißt ε − σ = 2: zwei Gewichte, kein Schlupf.
- **hergeleitet (Prosa):** Der Pappus-Kern ohne eine Gerade hat für **jede** nicht entartete Einbettung über **jedem** Körper ε = σ = 1 (Satz 3). Zwei Kopien lassen sich an jedem der sechs Punkte mit drei Geraden koppeln (Satz 4). Daraus folgt R(⟨3,2,15⟩) ≤ 74 und R(⟨3,2,16⟩) ≤ 79 über jedem Körper mit mindestens drei Elementen. Das passt zu den neuen Codex-Funden über GF(8), GF(32) und zu m = 16 über ℚ.
- **hergeleitet (Prosa):** Warum Pappus: In der Klasse der linearen Kerne hat jeder kleinste Teilkern mit ε > 0 mindestens acht Terme. Bei genau acht ist er das lateinische Quadrat ℤ/3 ohne eine Zelle, geometrisch Pappus ohne die Pappus-Gerade (Satz 5). In der Klasse mit disjunkten Gewichtsträgern ist 74/15 die beste Steigung und m = 15 die kleinste Breite (Satz 6).
- **Charakteristik 0:** erledigt, Satz 3 und 4 gelten dort mit jedem t, v ∉ {0, 1}.
- **Charakteristik 2:** Jeder Körper F_{2^k} mit k ≥ 2 ist durch Satz 3 und 4 abgedeckt. Offen ist nur F₂.
- **Konflikt bei F₂, bitte zuerst messen.** Pappus passt dort nicht (9 Punkte, die Ebene hat 7). Meine Sätze liefern aber einen anderen Kandidaten mit neun Termen auf den sieben Fano-Punkten (§4). Nach meiner Handrechnung hat er ε = σ = 1 und ist koppelbar. Das ergäbe ⟨3,2,17⟩ mit 84 Produkten über F₂ und widerspräche der im Repo übernommenen Lesart „über F₂ gilt 5m (HK71)“. Eine von beiden Seiten ist falsch. Ich kann es nicht ausrechnen; Messauftrag M1 entscheidet es.

## 1. Rahmen

**übernommen (Quelle)** — Dreiecks-Normalform, P₁, P₂, P₃, Q, ε, σ, ℓ = m + (ε − σ)/2 und die Ergänzung zu einem Verfahren der Länge 6m − ℓ aus `fable-n3-zutat.md` §1, `fable-faecher.md` §3, ChatGPT-Übergabe §3, Codex C5.

**hergeleitet (Prosa)** — Neue Bezeichnungen:

- **Formale Zeilen.** F = ⊕_t F_t mit F_t = K² und Basis ρ_t, σ_t. Der Zeilenraum ist K^m = F/N, wobei N die Zeilenrelationen sind. Es gilt N ∩ F_t = 0.
- **Eckzeilen.** ŝ_{t,1} = σ_t (linker Punkt g_t), ŝ_{t,2} = −ρ_t (linker Punkt h_t), ŝ_{t,3} = ρ_t − σ_t (linker Punkt g_t + h_t). Die Eckelemente sind linker Punkt ⊗ Eckzeile, also w₁, −w₂, w₃.
- **Dreipunkt-Identität.** ŝ_{t,1} + ŝ_{t,2} + ŝ_{t,3} = 0. Das ist bis auf Skalar die einzige Relation der drei Eckzeilen. Die drei Eckelemente sind dagegen eine Basis von W_t.
- **Farbiger Punkt** c = (Farbe i, linker Punkt x). Ω_c sind die Terme, deren i-te Ecke in x liegt.
- **Fächerraum** N_c ⊂ K^{Ω_c}: alle λ mit Σ_t λ_t ŝ_{t,i} = 0 in K^m. Jedes λ gibt eine Relation zwischen Eckelementen derselben Farbe. Kein Wort von N_c hat Gewicht 1. D = Σ_c dim N_c.
- **Gewichtsraum** M = {μ ∈ K^Ω : μ|_{Ω_c} ∈ N_c für alle c}. In der Sprache der Codierungstheorie ist das ein Tanner-Code mit lokalen Codes N_c.
- **Fächerrein** heißt: Jede Relation zwischen Eckelementen ist Summe von Fächerrelationen. Das schließt Farbdirektheit ein. Es gilt zum Beispiel, wenn dim P_i = Σ_x dim Y_{i,x} ist, mit Y_{i,x} = Spann der Eckzeilen am Punkt (i, x).
- **Schlupfformen.** U = Σ_t H_t ⊗ R_t = W + Q. U^⊥ besteht aus den Λ: K^m → (K³)* mit Λ(R_t) ⊂ K·η_t für alle t, wobei η_t die Geradenkoordinate von H_t ist.

## 2. Kernaussage

### Satz 1 (ε zählt Gewichte)

**hergeleitet (Prosa)** — Ist der Kern fächerrein, so gilt

ε = dim M − dim(N/N_F) ≤ dim M,

wobei N_F ⊂ N von den Fächerrelationen erzeugt wird.

*Beweis.* Fächerreinheit gibt ρ_W = D. Der Kern der Abbildung ⊕_c N_c → F besteht aus den Familien (λ^c), deren Summe in jedem F_t verschwindet. In F_t heißt das: Die drei Koeffizienten an den drei Ecken von t sind gleich, wegen der Dreipunkt-Identität. Dieser gemeinsame Wert ist μ_t. Also ist der Kern M und dim N_F = D − dim M. Mit ε = ρ_W − ρ_R folgt die Formel. ∎

Lesart:

- ε > 0 verlangt eine Termmenge S (den Träger von μ), in der jede Ecke jedes Terms in einem Fächer innerhalb von S liegt. Das ist die totale Redundanz aus Satz T′, jetzt mit genauer Zahl.
- Setzt man wie Codex C7 an jedem farbigen Punkt die Summe der Eckzeilen null, so liegt der Einsvektor jeder Zusammenhangskomponente in M. ε ≥ 1 ist dann rein kombinatorisch und körperunabhängig.
- Kontrollen an den vorhandenen Zahlen:
  - Pappus: neun Relationen vom Rang acht.
  - Sechserkern: sieben Relationen vom Rang sechs. Er ist die Fano-Ebene ohne eine Gerade. Seine vier Punkte außerhalb der gestrichenen Geraden sind paarweise verbunden und lassen sich nicht dreifärben. Das ist sein Defekt χ > 0.
  - HK-Kreise: Jeder Term teilt nur zwei Ecken, also M = 0.

### Satz 2 (σ zählt Schlupfformen, Parität)

**hergeleitet (Prosa)** — Sind die q_t unabhängig modulo W, so ist σ = dim U^⊥. In der fächerreinen Lage mit N = N_F gilt mit e = dim M:

m = 2ℓ − D + e, σ = 2ℓ − 2D + 3e, ℓ − m = D − ℓ − e.

- Es folgt σ ≡ e (mod 2). Ein zusammenhängender Kern mit e = 1 hat σ ≥ 1 und damit ℓ ≤ m.
- Ein gespartes Produkt braucht e ≥ 2 und σ = 0.
- Unterschied zu n = 4: Dort ist σ = 3m − 2ℓ + ε, und ein einziges Gewicht kann den Block füllen (⟨4,2,5⟩: ε = 1, σ = 0). Bei n = 3 sperrt die Parität den einzelnen Kern. Deshalb braucht es das Paar.

### Satz 3 (Keim)

**hergeleitet (Prosa)** — Sei L₈ die Konfiguration mit Punkten A_i, B_j, C_k (i, j, k mod 3) und den acht Termen (i, j) ≠ (2, 2) mit Ecken A_i, B_j, C_{i+j}. Sei sie in P²(K) so verwirklicht, dass auf jeder Geraden drei verschiedene Punkte liegen und die Geraden durch jeden Punkt verschieden sind. N werde von den neun Summen der Eckzeilen erzeugt. Dann gilt über jedem Körper:

m = 8, dim P_i = 5, P₁ ⊕ P₂ ⊕ P₃ ⊕ Q direkt von Dimension 23, ε = σ = 1.

Die Schlupfform Λ ist bis auf Skalar eindeutig. Sie verschwindet auf den Eckzeilen an A₂, B₂, C₁. An jedem der sechs Punkte c mit drei Geraden bildet sie Y_c isomorph auf x_c^⊥ ab.

*Beweis.*

1. Die neun Summen haben genau eine Abhängigkeit, nämlich ihre Gesamtsumme (Dreipunkt-Identität, Zusammenhang). Also ist m = 8 und N ∩ F_t = 0.
2. Die neun Fächerrelationen zwischen den 32 Erzeugern von U sind unabhängig. Also ist dim U ≤ 23.
3. Schreibe Λ(ŝ_{t,i}) = λ_{t,i}·η_t mit λ_{t,1} + λ_{t,2} + λ_{t,3} = 0. An einem Punkt mit zwei Geraden erzwingt die Fächerbedingung λ = 0. An einem Punkt c mit drei Geraden sind die drei η konkurrent, also λ_{t,c} = τ_c·κ_{c,t} mit festen κ ≠ 0.
4. Jede der sechs Geraden durch A₂, B₂ oder C₁ trägt genau zwei Punkte mit drei Geraden. Ihre Termgleichung koppelt deren τ mit von null verschiedenen Koeffizienten. Diese sechs Kopplungen bilden den Sechserkreis C₂–B₀–A₁–C₀–B₁–A₀–C₂. Also ist dim U^⊥ ≤ 1, und eine Lösung ≠ 0 hat alle τ_c ≠ 0.
5. Aus 2 und 4 folgt dim U = 23. Die Relationen sind dann genau die neun Fächer. Das gibt die Direktheit und die Farbränge. ∎

**Familie.** Mit t, v ∉ {0, 1} sind

- A₀ = (1,0,0), A₁ = (0,0,1), A₂ = (v, t+v−1, 1),
- B₀ = (0,1,0), B₁ = (1,t,1), B₂ = (tv, tv, 1),
- C₀ = (1,1,0), C₁ = (0,t,1), C₂ = (v, tv, 1)

eine zulässige Einbettung. Entartung tritt genau bei t oder v in {0, 1} auf. Skalierte Vertreter:

| Term | g | h |
|---|---|---|
| (0,0) | (1,0,0) | (0,1,0) |
| (0,1) | (−1,0,0) | (1,t,1) |
| (0,2) | v(1−t)·(1,0,0) | (tv,tv,1) |
| (1,0) | (0,0,1) | (0,t,0) |
| (1,1) | (0,0,1−v) | (v,tv,v) |
| (1,2) | (0,0,−1) | (tv,tv,1) |
| (2,0) | (v,t+v−1,1) | (0,(t−1)(v−1),0) |
| (2,1) | (v,t+v−1,1) | (−1,−t,−1) |

Die neunte Kollinearität A₂, B₂, C₁ habe ich nachgerechnet (Determinante null). Das ist der Satz von Pappus.

**Handprobe.** An Codex' F₃-Kern C7-1 habe ich Λ ausgerechnet. Mit den Spalten ℓ_k = Λ(e_k) ist ℓ₅ = ℓ₇ = 0, ℓ₁ = 2d·(1,0,0), ℓ₂ = ℓ₃ = d·(1,1,0), ℓ₄ = d·(1,2,0), ℓ₆ = d·(1,0,1), ℓ₈ = d·(2,1,2). Der Lösungsraum ist eindimensional, und alle sechs τ sind ≠ 0.

### Satz 4 (Kopplung)

**hergeleitet (Prosa)** — Seien zwei farbdirekte Kerne über demselben K³ gegeben, je mit σ = 1 und Schlupfformen Λ₁, Λ₂.

**(a) Zeilenidentifikation.** Gibt es einen farbigen Punkt (j, x) und Zeilen y₁ ∈ Y¹_{j,x}, y₂ ∈ Y²_{j,x} mit linear unabhängigen Λ₁y₁, Λ₂y₂, so ist der Kern auf K^{m₁+m₂}/K·(y₁, y₂) farbdirekt mit σ = 0, ℓ = ℓ₁ + ℓ₂, m = m₁ + m₂ − 1.

*Beweis.* z ⊗ (y₁, y₂) liegt genau dann in U¹ ⊕ U², wenn z senkrecht auf Λ₁y₁ und Λ₂y₂ steht, also z ∈ K·x. Der Schnitt mit dem Kern der Quotientenabbildung ist daher eindimensional und liegt in der Farbe j. Das Bild hat die volle Dimension 3m. Die einzige neue Relation ist einfarbig. ∎

**(b) Verbindungsterm.** Seien g an einem Punkt der Farbe 1 und h an einem Punkt der Farbe 2, ρ ∈ Y¹ am Punkt von h, σ ∈ Y² am Punkt von g. Der Term (g, h, ρ, σ) hat seine ersten beiden Ecken in P₁ und P₂. Seine dritte Ecke und sein q sind genau dann unabhängig modulo U, wenn Λ₁(g, ρ) ≠ 0 und Λ₂(h, σ) ≠ 0 ist. Die Determinante der 2×2-Matrix ist das Produkt dieser beiden Werte. Dann ist ℓ = ℓ₁ + ℓ₂ + 1, m = m₁ + m₂, σ = 0.

**Folgerung.**

- Für zwei Kopien des Keims aus Satz 3 gilt (a) an jedem der sechs Punkte mit drei Geraden, mit zwei verschiedenen Fächerzeilen. Codex' Wahl e₂ + e₁₂ ist σ₍₁,₁₎ und σ₍₁,₂₎ am Punkt A₁.
- (b) gilt für g ∝ A_i, h ∝ B_j mit i, j ∈ {0, 1} und jeder Skalierung.
- Zusammen mit der übernommenen Ergänzung: **R_K(⟨3,2,15⟩) ≤ 74 und R_K(⟨3,2,16⟩) ≤ 79 für jeden Körper mit mindestens drei Elementen.**
- Die Normierungen der Ergänzung (Werte −1, 1, −1 auf I) brauchen keine Division durch 2. Die Nenner 2, 4, 8 im ℚ-Zertifikat kommen von t = v = 2. Sie sind unvermeidbar in dem Sinn, dass jede ganzzahlige Wahl modulo 2 entartet.

**Kontrolle an Codex' Zählungen.**

- Satz 3 sagt für `compact` 6·|GL₂(F_q)|/(q−1) = 6q(q²−1) voraus. Das gibt 144 für q = 3 und 360 für q = 4, wie gemessen.
- Für `linked` sagt Satz 4 (b) 4(q−1) Rahmen und d = 4 voraus. Das gibt 8 und 12, und mit Codex' Formel 15 552 und 184 320, wie gemessen.

## 3. Warum gerade Pappus

**hergeleitet (Prosa)** — Klasse 𝔎: farbdirekt, fächerrein, und **linear**, das heißt zwei Terme teilen höchstens einen farbigen Punkt.

### Satz 5 (kleinster Kern)

In 𝔎 hat jeder minimale Teilkern Ω* mit ε > 0 mindestens acht Terme. Bei genau acht ist er L₈.

*Beweis.*

- Nach Satz T′ ist ε(Ω*) = 1 und jeder Term total redundant. Mit Fächerreinheit liegt also jede Ecke in einem Fächer innerhalb von Ω*. Jeder farbige Punkt hat Grad ≥ 2.
- Aus σ(Ω*) = 2ℓ − 2D + 3 ≥ 0 folgt für die Punktzahl p ≤ D ≤ ℓ + 1.
- Seien p₁, p₂, p₃ die Klassengrößen. Linearität gibt: p_j ≥ Grad jedes Punkts anderer Farbe, ℓ ≥ 2p_i, ℓ ≤ p_i·p_j.
- Für ℓ ≤ 7 sind alle p_i ∈ {2, 3}. Die Fälle (2,2,2), (2,2,3), (2,3,3), (3,3,3) scheitern an p ≤ ℓ + 1 oder an ℓ ≤ p_i·p_j.
- Für ℓ = 8 bleibt nur (3,3,3) mit Graden (3,3,2) je Farbe. Das ist ein partielles lateinisches Quadrat der Ordnung 3 mit acht Zellen, eindeutig ergänzbar zu ℤ/3. ∎

Geometrisch ist L₈ nach dem Satz von Pappus stets eine Pappus-Konfiguration ohne ihre Pappus-Gerade. Andere Konfigurationen leisten dasselbe, sind aber größer: zum Beispiel Klassengrößen (3,3,4) mit neun Termen, oder Codex' nichtlineare Neuner-Treffer über F₃ mit Farbrängen (6,5,6).

### Satz 6 (Grenze der Klasse)

Hat M in einem Kern aus 𝔎 eine Basis mit paarweise disjunkten Trägern, so gilt 6m − ℓ ≥ (74/15)·m, und ℓ > m erzwingt m ≥ 15.

*Beweis.* Jeder Träger ist ein Teilkern mit genau einem Gewicht. Wie in Satz 5 hat er p ≤ ℓ + 1, also mindestens acht Terme. Mit e Gewichten ist ℓ ≥ 8e und ℓ − m ≤ e/2 ≤ ℓ/16. ∎

Alle Codex-Varianten (compact, linked, gemeinsame Verbindungsterme mit vier und sechs Kopien) liegen in dieser Klasse. Das erklärt, warum keine 74/15 verbessert. Es erklärt auch teilweise die leere Suche für m = 9 bis 14: Eine echte Teilmenge der zweiten Kopie trägt kein eigenes Gewicht mehr.

## 4. Charakteristik 2

**hergeleitet (Prosa)** —

- **F_{2^k}, k ≥ 2, gerade oder ungerade:** keine Barriere. Satz 3 und 4 brauchen nur t, v ∉ {0, 1}. Ein ω mit ω² + ω + 1 = 0 spielt keine Rolle. Das deckt sich mit Codex' Funden über GF(8) und GF(32).
- **F₂, Pappus:** L₈ braucht neun verschiedene linke Punkte. Ich habe geprüft, dass Punkte verschiedener Farbe nur innerhalb {A₂, B₂, C₁} zusammenfallen könnten. Jede solche Gleichsetzung erzwingt über F₂ einen Widerspruch auf einer Dreipunktgeraden. Über F₂ gibt es also keinen Kern aus 𝔎 mit acht Termen.
- **F₂, Ersatzkandidat.** Über F₂ darf derselbe linke Punkt in verschiedenen Termen verschiedene Farben tragen. Seien a₀ = 100, a₁ = 010, a₂ = 110, w = 001 und b_j = a_j + w, also 101, 011, 111. Die neun Terme (i, j) haben g = a_i, h = b_j. Dann ist g + h = w für i = j und g + h = b_k sonst, mit {i, j, k} = {0, 1, 2}.
  - Es gibt zehn farbige Punkte: (1, a_i), (2, b_j), (3, w) und (3, b_k). Die Grade sind 3 an neun Punkten... genauer: 3 an (1, a_i), (2, b_j), (3, w) und 2 an den drei (3, b_k). Die Struktur ist linear.
  - Mit den zehn Summen als N ist m = 9.
  - Schlupfformen nach dem Verfahren von Satz 3: An (2, b_j) und (3, w) laufen alle drei Fano-Geraden durch den Punkt, also sind die drei λ gleich. An (3, b_k) sind sie null. An (1, a_i) liegen zwei der drei Terme auf derselben Geraden. Die Termgleichungen lassen genau einen freien Parameter.
  - Danach wäre dim U = 26 = 4ℓ − D, der Kern farbdirekt mit Farbrängen (6, 6, 5) und ε = σ = 1.
  - Am Punkt (2, b₀) haben die Zeilen der Terme (0,0) und (1,0) unter Λ unabhängige Bilder, weil die Geraden verschieden sind. Satz 4 (a) gäbe ℓ = 18, m = 17, also **⟨3,2,17⟩ mit 84 Produkten über F₂**.
- **Der Konflikt.** Das widerspricht der übernommenen Aussage „über F₂ gilt r ≥ 5m (HK71, nicht nachgelesen)“. Mit Claim A ist es verträglich (m = 17 gibt R ≥ 83). Zwei Möglichkeiten:
  - Meine Handrechnung am Kandidaten ist falsch. Dagegen spricht nichts Konkretes, dafür spricht Codex' leere Zufallssuche über F₂ bis ℓ = 9. Sie war aber nicht erschöpfend.
  - Die Lesart von HK71 ist zu weit. **übernommen (Erinnerung, nicht nachgelesen):** Nach meiner Erinnerung beansprucht die Arbeit die Minimalität nur für p ≤ 2 und für p = n = 3, nicht für ⟨3,2,m⟩ mit allen m.
- Eine Barriere für F₂ kann ich deshalb nicht angeben. Hergeleitet ist nur: Der Pappus-Baustein passt nicht, und jeder Baustein aus 𝔎 hat dort mindestens neun Terme.

## 5. Kleinste Breite

**hergeleitet (Prosa)** —

- Claim A lässt 5m − 1 ab m = 12 zu (59, 64, 69 für m = 12, 13, 14) und 5m − 2 ab m = 17.
- In der Klasse von Satz 6 ist m = 15 die kleinste Breite. Der Mechanismus „zwei Keime, eine Kopplung“ gibt m = ℓ₁ + ℓ₂ − 1.
- Unter m = 15 kommt man mit diesem Mechanismus nur über einen der folgenden Wege:
  - Keime mit höchstens sieben Termen. Die müssen nichtlinear sein, also zwei Terme auf einer linken Geraden mit zwei gemeinsamen Ecken. Das verlangt vier Punkte auf einer Geraden, also |K| ≥ 3.
  - Gewichte mit überlappenden Trägern. Das verlangt Punkte mit dim N_c ≥ 2 und Grad ≥ 4.
  - Relationen, die keine Fächer sind, oder mehr als drei innere Punkte.
- Ein Beispiel für den zweiten Weg mit acht Termen und Klassengrößen (2,4,4) habe ich durchgezählt. Es scheitert an σ ≥ 0.

**offen** — Eine untere Schranke für m außerhalb der Klasse von Satz 6. m = 17 ist die erste Breite, bei der Ober- und Untergrenze auseinanderliegen (83 gegen 84) für K ≠ F₂.

## 6. Messauftrag für Codex

Vor jeder Messung die Blockkontrolle, bei Verfahren alle Brent-Gleichungen.

- **M1, F₂-Kandidat (zuerst).**
  - Die neun Terme aus §4 bauen, N aus den zehn Summen.
  - Erwartung: m = 9, Farbränge (6, 6, 5), dim(W + Q) = 26, ε = σ = 1.
  - Zwei Kopien, die ρ-Zeile von Term (0,0) der ersten mit der ρ-Zeile von Term (1,0) der zweiten identifizieren.
  - Erwartung: ℓ = 18, m = 17, Farbränge (12, 11, 10), Gesamtrang 51, nach Ergänzung 84 Produkte.
  - Scheitert ein Schritt, dann die erste abweichende Zahl melden. Dann ist auch Satz 3 oder 4 an dieser Stelle zu prüfen.
  - Trägt es, dann HK71 im Original nachlesen, bevor irgendetwas daraus folgt.
- **M2, Satz 3 symbolisch.** Die Familie aus §2 über ℤ[t, v] und über F₂[t, v]: Rang 23 des Keims und Rang 45 nach Kopplung als Polynomidentität außerhalb von t·v·(t−1)·(v−1) = 0. Dazu alle zulässigen (t, v) über GF(5), GF(7), GF(8), GF(16).
- **M3, Schlupfform.** Λ je Einbettung ausgeben. Erwartung: null an A₂, B₂, C₁, von null verschieden an den sechs anderen Punkten.
- **M4, Zählungen.** `compact` je Einbettung gleich 6q(q²−1), also 720 (q = 5), 2 016 (q = 7), 3 024 (q = 8). `linked`: 4(q−1) Rahmen und 4·q⁵·(q−1)·(q²−1) Paare.
- **M5, Satz 1.** Für alle fächerreinen Kerne im Bestand (HK3–HK8, Fächerbeispiel, Pappus-Kerne, compact, linked): dim M, D, dim(N/N_F) und der Vergleich mit ε.
- **M6, kleine Keime.**
  - Kombinatorische Aufzählung aller dreigefärbten Strukturen mit ℓ ≤ 7, Graden ≥ 2 und p = ℓ + 1, ohne Linearität.
  - Je Struktur das Λ-System aus Satz 3 auf generischer Einbettung über F₃, F₄, F₅ lösen.
  - Treffer sind Strukturen mit eindimensionalem Lösungsraum und einem Punkt, an dem Λ(Y_c) Rang 2 hat.
- **M7, überlappende Gewichte.** Strukturen mit ℓ ≤ 15, dim M = 2, D = ℓ + 3 und σ(Ω′) ≥ 0 für alle Teilmengen aufzählen. Erwartung für ℓ ≤ 15: keine außer compact.
- **M8, F₂ erschöpfend.** Alle linearen Strukturen aus den 42 gefärbten Fano-Geraden mit ℓ ≤ 10 und p ≤ ℓ + 1, je mit Λ-System.

## 7. Lücken

**offen** —

- Satz 3 und 4 sind Handbeweise. Sie stimmen mit allen vorliegenden Zahlen überein, sind aber nicht maschinell nachgerechnet.
- Der F₂-Kandidat (§4) und damit die Frage, ob über F₂ überhaupt 5m gilt.
- Satz 5 und 6 gelten nur in der Klasse 𝔎 bzw. bei disjunkten Trägern. Nichtlineare Kerne und Relationen, die keine Fächer sind, sind nicht erfasst.
- Ob 74/15 außerhalb der Klasse unterboten werden kann.
- Die Neuheit der Sätze habe ich nicht recherchiert.

## 8. Schlusszeile

**Steigung:** Für jeden Körper außer F₂ liegt lim R/m zwischen den übernommenen charakteristikfreien Untergrenzen (63/13 in Lean, 354/73 in der Erkundung) und 74/15 (hergeleitet aus Satz 3 und 4, in Charakteristik ≠ 2 und über GF(4), GF(8), GF(32) von Codex gerechnet). Für F₂ gilt dieselbe Untergrenze; die Obergrenze ist 5 nach HK, und 84/17 ≈ 4,941, falls der Kandidat aus §4 die Messung M1 übersteht. Gerechnet habe ich nichts außer den Handproben in §2 und §4.
