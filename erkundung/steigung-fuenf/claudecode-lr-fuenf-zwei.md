Außerhalb der Stufen, ungeprüft, kein Status.

# Der erste offene Pakettyp LR(5,2) der Lokalisierung als endliches System

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-lr-fuenf-zwei.md`. Skript: `erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.py`. Lesestand: `main` bei `fe67e43`.

## Urteil in Kürze

**hergeleitet (Prosa)** — Der konzentrierte Typ LR(5,2) lässt sich auf ein kleines System über K² zurückführen. Daten sind fünf Tripel (x_s, y_s, a_s) mit Σ x_s ⊗ y_s ⊗ a_s = 0, dazu Rangbedingungen und eine Schnittbedingung (C1) aus der Biorthogonalität im Paket. Die Zielaussage „E₁ hat eine reine Faktorisierung mit drei Termen“ ist gleichwertig dazu, dass der Tensor T = Σ x_s ⊗ y_s ⊗ a_s ⊗ a_s in (K²)^{⊗4} den Tensorrang 3 hat (§1).

**übernommen (Quelle: eigene Rechnung)** — Ergebnis der Suche:
- Über GF(2) gibt es keine Instanz.
- Über GF(3), GF(4) und GF(5) gibt es Instanzen mit Rang T ≥ 4, und zwar 72, 1062 und 2880.
- Jede dieser Instanzen erfüllt alle Paketbedingungen. Sie lässt sich als fünf globale Rahmenterme mit Gram-Matrix I₅ realisieren. Ihr E₁ hat keine reine Faktorisierung mit drei Termen.
- Die Suche ist über allen vier Körpern erschöpfend.

**offen** — Gegenbeispiele zur Lemmaform von `chatgpt-lr-ueberlappend.md` §5 sind das nur auf Paketebene. Nicht gezeigt ist, dass sich ein solches Paket zu einem vollständigen Rahmen ergänzen lässt. Gruppe 2 lässt sich stets ergänzen, für Gruppe 1 fand ich keine Ergänzung (§2.4). Ein Paket, das sich nicht reparieren lässt, wäre ohnehin kein Gegenzeuge gegen (LR) selbst.

**hergeleitet (Prosa)** — Schritt 4: Der Typ erzwingt Rang B_s = 2 für alle fünf Paketterme. Bei Δ_B = 0 kann er also nicht auftreten (§4).

## 0. Lesebasis

**übernommen (Quelle)** — Gelesen wurden:
- `CLAUDE.md`, der Auftrag;
- `chatgpt-lr-ueberlappend.md` (ganz), `chatgpt-rahmen-lokalisierung.md` (ganz);
- `begleitdatei-konik-rahmen.md` (ganz), `claude/fable-biorthogonalitaet.md` (ganz; benutzt §1 bis §4);
- `pruefung-chatgpt-lr-ueberlappend.md`;
- `openrouter/astra-biorthogonalitaet.md` §4, für den Paketbegriff, auf den die Lesebasis verweist.

Werkzeuge: `claudecode-hk-inzidenzen.py` (Klasse `Data`, Funktion `schemes`), darüber `erkundung/claudecode-traeger-deltaA0.py`. `claudecode-kern-24_lib.py` wurde nicht gebraucht. In `versuche/` fand ich keinen Eintrag zu (LR) oder zur Lokalisierung. Keine Subagenten, keine Fremdmodelle.

## 1. Fassen

### 1.1 Normierung

**hergeleitet (Prosa)** — Ein Term (α, B, C) darf zu (ρα, σB, τC) mit ρστ = 1 umskaliert werden. Dabei geht a_s in a_s/ρ über, weil die Kreuzsumme Σ α_s ⊗ (B_{s1} ⊗ C_{s2}) erhalten bleibt. Mit σ = λ_s⁻¹ und τ = μ_s⁻¹ werden aus den Formeln (8) von ChatGPT
- B_{s2} = B₂ und C_{s2} = C₂ für alle s,
- B_{s1} = F(a_s) und C_{s1} = G(a_s) mit linearen, injektiven F : K² → K^{2×m₁} und G : K² → K^{m₁×3}.

Nach ChatGPT §4.1 gilt h₂ = dim span{x_s} = 2. Ich wähle Koordinaten mit x_s ∈ K². Zerlege α_s = x_s y_s; der Faktor x_s ist nur bis auf x_s ↦ κx_s, y_s ↦ y_s/κ bestimmt, und alles Folgende ist dagegen invariant.

### 1.2 Unbekannte

| Unbekannte | Raum | Herkunft |
|---|---|---|
| x_s (s = 1..5) | K² (Spann der x in K³) | α_s = x_s y_s |
| y_s | K^{1×2} | α_s = x_s y_s |
| a_s | K² | Koordinaten einer Basis des Relationenraums der α_s |
| M = B₂C₂ | K^{2×2} (auf span x) | Gruppe 2, feste Richtungen |
| Φ(a, a′) = F(a)G(a′) | bilinear K² × K² → K^{2×2}, 16 Einträge | Gruppe 1 |
| F, G | m₁ Spalten | Faktorisierung von Φ, injektiv |

### 1.3 Gleichungen und ihre Herkunft

| Name | Gleichung | Herkunft |
|---|---|---|
| (R) | Σ_s x_s ⊗ y_s ⊗ a_s = 0 (8 Gleichungen) | Relationsgeometrie: Kreuzsumme (1) mit (5), (8) |
| (S) | dim span α_s = 3; die a_s sind Relationskoordinaten; a_s ≠ 0; mindestens drei Punkte [a_s] | Relationsgeometrie, Typ (7) |
| (I) | F, G injektiv; B₂, C₂ fest | Typ: beide Kreuzabbildungen haben Rang zwei, konzentriert in Gruppe 2 |
| (H) | rk[x_s] = rk[y_s] = 2, rk[x_s ⊗ a_s] = rk[y_s ⊗ a_s] = 3 | Rahmen: h₂ = 2, h₁ = 3 (ChatGPT §1, §4.1) |
| (G) | y_s (M + Φ(a_t, a_s)) x_t = δ_{st} für s, t ∈ J (25 Gleichungen) | Rahmen: Biorthogonalität (11) im Paket |
| (C1) | ker[x_s] ∩ ker[x_s ⊗ a_s] = 0 in K⁵ | Rahmen: gleichwertig zur Lösbarkeit von (G), §1.4 |
| (4) | B_{s1}C_{1t}x_s = 0, y_s B_{1t} C_{s1} A_{1t} = 0, ebenso in Gruppe 2 | Kerne: betrifft nur F, G, M |
| (E) | Ergänzbarkeit der fünf Terme zu einem vollständigen Rahmen | Rahmen, nicht im System |
| Ziel | E₁ = Σ_{j=1}^{3} p′_j d′_j mit reinen p′_j, d′_j | (10) bzw. (12) bei ChatGPT |

### 1.4 Herleitung von (C1)

**hergeleitet (Prosa)** — Nach der Normierung ist die Gram-Matrix des Pakets Q₁ + Q₂ mit
- Q₂ = Y₂ᵀ M X₂, wobei X₂ die Spalten x_t hat und Y₂ die Spalten y_sᵀ;
- Q₁ = Y₁ᵀ Φ̂ X₁, wobei X₁ die Spalten x_t ⊗ a_t hat, Y₁ die Spalten y_s ⊗ a_s und Φ̂ die 4×4-Matrix von Φ ist.

Aus Q₁ + Q₂ = I₅ folgt ker X₁ ∩ ker X₂ = 0, also (C1). Q₁ ist dann der Projektor auf ker X₂ längs ker X₁.

Für die Rückrichtung braucht man ker X₂ ⊂ (ker Y₁)^⊥ und ker X₁ ⊂ (ker Y₂)^⊥. Beides sagt (R) aus: Σ_s ξ(x_s) y_s ⊗ a_s = 0 für alle ξ und Σ_t ω(x_t, a_t) y_t = 0 für alle bilinearen ω. Die Dimensionen passen nach (H). Damit existieren M und Φ̂, und M ist eindeutig.

Ist m₁ ≥ rk Φ̂, so faktorisiert Φ̂ = PQ und liefert F, G. Zwei Hilfsspalten machen F injektiv, ohne Φ zu ändern. Insgesamt beschreiben (R), (S), (H) und (C1) genau die Pakete mit beliebigen F, G, M.

**übernommen (Quelle: eigene Rechnung)** — Die Gleichwertigkeit von (C1) und der Lösbarkeit von (G) wurde an allen Kandidaten nachgerechnet, die (R), (S) und (H) erfüllen. Es gab 0 Abweichungen über GF(2), GF(3), GF(4) und GF(5).

### 1.5 Zielaussage

**hergeleitet (Prosa)** — Es gilt D₁ = Σ_s α_s ⊗ F(a_s) ⊗ G(a_s) = (1 ⊗ 1 ⊗ F ⊗ G)(T) mit

T = Σ_{s=1}^{5} x_s ⊗ y_s ⊗ a_s ⊗ a_s ∈ K² ⊗ K² ⊗ K² ⊗ K².

F und G sind injektiv, haben also Linksinverse. Daher gilt: D₁ ist genau dann Summe von drei Termen mit Rang-eins-α, wenn T Tensorrang 3 hat. Das ist (12), nach ChatGPT §5 also auch (10).

Die Abflachung (x,a) | (y,a) von T ist X₁ Y₁ᵀ. Sie hat nach (C1) den Rang 3, also ist Rang T ≥ 3.

Die Zielaussage hängt nur von (x, y, a) ab, nicht von M, Φ und den Kernen. Die Kerngleichungen (4) schränken nur F, G, M ein. Sie sind erfüllt, wenn die Kerne leer sind oder auf Spalten liegen, die das Paket nicht benutzt (Kernblock als direkter Summand innerhalb der Gruppe).

**hergeleitet (Prosa)** — Liegen sowohl die reinen Punkte im Spaltenraum U von X₁Y₁ᵀ als auch die im Zeilenraum D je auf einem glatten Kegelschnitt, so gilt x_s ∝ φ(a_s) und y_s ∝ ψ(a_s) mit Isomorphismen φ, ψ. Dann ist T bis auf φ ⊗ ψ ⊗ 1 ⊗ 1 gleich Σ ρ_s a_s^{⊗4} mit Σ ρ_s a_s^{⊗3} = 0. Rang 3 ist dort gleichwertig zu einer Waring-Zerlegung mit drei Termen über K. Das Lagrange-Beispiel ist von dieser Art (§3).

### 1.6 Prüfverfahren für Rang T = 3

**hergeleitet (Prosa)** — Sei F = X₁Y₁ᵀ (4×4, Rang 3). Eine Zerlegung F = Σ_{j=1}^{3} p_j r_jᵀ mit reinen p_j, r_j ist dasselbe wie eine reine Basis p₁, p₂, p₃ von U, deren duale Funktionale π_j reine Zeilen π_j F liefern. π_j hängt nur von den beiden anderen Punkten ab.

Daher genügt ein Dreieckstest: Man verbindet zwei reine Punkte von U durch eine Kante, wenn das Funktional, das auf beiden verschwindet, eine reine Zeile ergibt. Gesucht ist ein Dreieck aus unabhängigen Punkten.

**übernommen (Quelle: eigene Rechnung)** — Unabhängige Kontrolle über GF(2), GF(3), GF(4) per Brute Force: T hat genau dann Rang ≤ 3, wenn T − r für ein Rang-eins-r in der Tabelle aller Tensoren vom Rang ≤ 2 liegt.
- Über GF(3) wurden alle 480 gültigen Instanzen so kontrolliert.
- Über GF(4) wurden die ersten 4000 verschiedenen T kontrolliert, die zu 11985 Instanzen gehören.
- Die beiden Tests stimmen überall überein.

Jede gefundene Zerlegung wird durch Ausmultiplizieren geprüft.

## 2. Suchen

### 2.1 Aufzählung

**hergeleitet (Prosa)** — Bis auf GL₂ × GL₂ (auf x und y) ist der Spann H der α_s eines von zwei Dingen:
- die symmetrischen Matrizen („sym“, die Form ω hat Rang 2), oder
- {α₁₁ = 0} („deg“, ω hat Rang 1).

Aufgezählt werden alle Multimengen von fünf Rang-eins-Matrizen in H, als Matrizen und nicht als projektive Punkte. Die a_s werden aus einer Basis des Relationenraums berechnet. Ein Basiswechsel wirkt als GL₂ auf a und ändert weder Bedingungen noch Rang T.

Die Aufzählung ist über allen vier Körpern erschöpfend, also auch über GF(4) und GF(5), wo der Auftrag nur Stichproben verlangte.

### 2.2 Ergebnis je Körper

**übernommen (Quelle: eigene Rechnung)** —

| Körper | Kandidaten | gültig (R, S, H, C1) | Rang T = 3 | Rang T ≥ 4 | Kontrolle |
|---|---|---|---|---|---|
| GF(2) | 147 | 0 | 0 | 0 | — |
| GF(3) | 9 360 | 480 | 408 | 72 | Brute Force: alle 480 gleich |
| GF(4) | 181 539 | 25 434 | 24 372 | 1 062 | Brute Force: 11 985 Instanzen gleich |
| GF(5) | 1 810 584 | 370 800 | 367 920 | 2 880 | nur Dreieckstest |

Aufschlüsselung nach (H-Typ; reine Punkte in U; reine Punkte in D; Zahl der a-Richtungen). „glatt“ heißt q+1 reine Punkte, „Geradenpaar“ heißt 2q+1.

| Klasse | GF(3) | GF(4) | GF(5) |
|---|---|---|---|
| deg; Geradenpaar; Geradenpaar; 3 | 360 · Rang 3 | 16 848 · Rang 3 | 211 200 · Rang 3 |
| deg; Geradenpaar; glatt; 4 (und gespiegelt) | 2 × 36 · Rang ≥ 4 | 2 × 2 592 · Rang 3, 2 × 432 · Rang ≥ 4 | 2 × 62 400 · Rang 3 |
| sym; Geradenpaar; Geradenpaar; 3 | 48 · Rang 3 | 2 340 · Rang 3 | 29 760 · Rang 3 |
| sym; glatt; glatt; 5 | — | 198 · Rang ≥ 4 | 2 160 · Rang 3, 2 880 · Rang ≥ 4 |

**übernommen (Quelle: eigene Rechnung)** — Beobachtungen:
- Instanzen mit genau drei a-Richtungen haben in allen vier Körpern Rang 3.
- Rang ≥ 4 tritt nur auf, wenn mindestens einer der beiden Kegelschnitte glatt ist und die a_s mindestens vier Punkte belegen.
- Über GF(4) haben alle 198 Instanzen vom Lagrange-Typ (sym, beide glatt, alle fünf Punkte von P¹(F₄)) Rang ≥ 4.

Dass Rang 3 bei drei Richtungen allgemein gilt, ist nicht hergeleitet.

### 2.3 Gegenbeispiele auf Paketebene

**übernommen (Quelle: eigene Rechnung)** — Über GF(3), Matrizen zeilenweise (α₁₁, α₁₂, α₂₁, α₂₂):
- α = (0,0,1,0), (0,0,1,1), (0,0,2,1), (0,1,0,0), (0,1,0,1);
- x = (0,1), (0,1), (0,2), (1,0), (1,1);
- y = (1,0), (1,1), (1,2), (0,1), (0,1);
- a = (2,1), (2,2), (1,0), (0,2), (0,1).

U hat 7 reine Punkte, D hat 4. Kein Dreieck, und auch Brute Force ergibt Rang T ≥ 4.

Über GF(4) (Elemente 0, 1, ω = 2, ω² = 3):
- α = (1,0,0,0), (1,1,1,1), (1,ω,ω,ω²), (ω,1,1,ω²), (0,0,0,1);
- a = (ω,ω²), (ω,ω), (ω,1), (1,0), (0,1).

Beide Kegelschnitte haben 5 Punkte. Rang T ≥ 4, durch Brute Force bestätigt.

**übernommen (Quelle: eigene Rechnung)** — Für je eine Instanz mit Rang ≥ 4 über GF(3) und GF(4) baut das Skript fünf globale Terme mit x ∈ K³, m₁ = 6, m₂ = 2 und leeren Kernen. Geprüft wird direkt in den Originalfaktoren:
- Gram-Matrix = I₅;
- beide Kreuzsummen = 0;
- Q₁ und Q₂ sind Projektoren vom Rang 3 und 2;
- Rang B_s = 2 für alle fünf Terme.

Diese Pakete erfüllen also (1), (2), (5), (7), (8) und (11) von ChatGPT. Ihr E₁ hat keine reine Faktorisierung mit drei Termen, die Lemmaform LR(5,2) in §5 von ChatGPT trifft auf sie nicht zu. Die Voraussetzung |K| ≥ 4 ist über GF(4) und GF(5) erfüllt.

**offen** — Ob ein solches Paket in einem vollständigen Rahmen vorkommt, ist offen (§2.4). Erst dann wäre es ein Gegenzeuge gegen die paketweise Reparatur. Auch dann wäre es keiner gegen (LR) selbst: Mit leeren Kernen existieren lokale Rahmen trivial.

### 2.4 Ergänzbarkeit (Abbruchstelle)

**hergeleitet (Prosa)** — Eine hinreichende Ergänzung ist lokal: In jeder Gruppe zerlegt man I − E_i in rk(I − E_i) reine Paare. Mit der x-Zeile 3 als Standardtermen ergibt das einen vollständigen Rahmen mit leeren Kernen. Nicht leere exakte Kerne lassen sich als direkter Summand auf weiteren Spalten anfügen.

Die Drei-Punkte-Methode ist eine verkürzte Unterraumform nach Fable Lemma B. Die Spalten der Ergänzung bekommen nur drei Zeilenetiketten y_i. Mit S_i = (I − E)(w_i ⊗ X) setzt man U_i = S_j ∩ S_k und verlangt:
- W = U₁ ⊕ U₂ ⊕ U₃,
- S_i ⊂ U_j ⊕ U_k,
- jedes U_i wird von reinen Vektoren aufgespannt.

Die dualen Zeilen sind dann automatisch rein. Das Skript prüft E + Σ (neue Paare) = I.

**übernommen (Quelle: eigene Rechnung)** —
- Gruppe 2 (m₂ = 2, B₂ = I, C₂ = M) lässt sich für alle Punkttripel ergänzen, über GF(3) und GF(4) und bei beiden Instanzarten. Das ist die Strassen-artige Lage: Σ α_s = M⁻¹ (§4).
- Gruppe 1 (m₁ = 3) ließ sich nie ergänzen. Über GF(3) wurden alle zulässigen Φ (945 bzw. 999) mit allen Tripeln versucht, über GF(4) jeweils die ersten 300 Φ.
- Die Methode scheitert auch bei Instanzen mit Rang T = 3. Sie ist für m₁ = 3 also zu eng und sagt über Rang ≥ 4 nichts.
- Eine gierige Zufallssuche (reine Paare schrittweise, Endspiel per Dreieckstest) brachte in etwa 10 Minuten Laufzeit nicht einmal für eine Instanz mit Rang 3 ein Ergebnis. Ich habe sie abgebrochen; sie ist nicht im Skript.

**offen** — Fehlender Schritt: Ergänzung von I − E₁ in Gruppe 1 zu rk(I − E₁) reinen Paaren, oder eine globale Ergänzung mit gemischten Termen. Denkbar sind m₁ ≥ 4 mit Wahl der U_i, mehr als drei Zeilenpunkte oder x mit dritter Koordinate. Ebenso offen ist, ob es ein Hindernis gibt. Ich kenne keines.

**übernommen (Quelle: eigene Rechnung)** — Nebenbefund: Kein T mit Rang ≥ 4 über GF(3) lässt sich als M ⊗ u ⊗ v (α vom Rang zwei) plus einen Rang-eins-Term schreiben (alle 72 geprüft, Hilfsrechnung nicht im Skript). Eine Ergänzung „Kernterm plus ein Rahmenterm“ wie bei Strassen fällt damit weg.

## 3. Lagrange-Beispiel

**hergeleitet (Prosa)** — In normierter Form lautet das Beispiel aus §4.2 von ChatGPT x_s = κ_s(1, t_s), y_s = (1, t_s), a_s = (η_s/κ_s)(1, t_s) mit κ_s = λ_s μ_s. Dabei gilt:
- (R) folgt aus Σ η_s t_s^k = 0 für k ≤ 3.
- (H) gilt bei fünf verschiedenen t_s.
- (C1) ist gleichwertig zu S₀S₂ − S₁² ≠ 0 mit S_k = Σ κ_s t_s^k. Grund: ker X₁ wird von η_s(β₀ + β₁t_s) aufgespannt, und die Bedingung Σ c_s κ_s (1, t_s) = 0 ist eine Hankel-Gleichung in (β₀, β₁).

Das Beispiel verletzt also keine Paketbedingung, solange diese Hankel-Determinante nicht verschwindet. Die Behauptung von ChatGPT, λ_s und μ_s seien beliebig, ist zu weit: Auf der Hyperfläche S₀S₂ = S₁² scheitert die Biorthogonalität im Paket.

**übernommen (Quelle: eigene Rechnung)** —
- Über Q mit t = 0..4 sind für die vier geprüften κ-Vektoren (R), (S), (H) und (C1) erfüllt; die Hankel-Determinanten sind 50, 350, 6 und 200.
- Bei κ = 1 hat T Rang 3 über Q. Der apolare Kubus mit den Nullstellen t = 0, 8/5, 3 liefert T = Σ c_j (1, r_j)^{⊗4} mit c = (5/1152, 625/8064, 5/126). Beide Kegelschnitte sind dort glatt, nach §1.5 ist das eine Waring-Zerlegung.
- Über GF(5) (t = 0..4, κ₁ = 1): (C1) scheitert 46-mal, Rang 3 tritt 90-mal auf, Rang ≥ 4 120-mal (z. B. κ = (1,1,2,2,3)).
- Über GF(7) (alle 21 Fünfermengen): 3780-mal scheitert (C1), 16 884-mal Rang 3, 6552-mal Rang ≥ 4 (z. B. t = 0..4, κ = 1).
- Über GF(4) gibt es keine fünf affinen Punkte. Das projektive Gegenstück sind die 198 Instanzen der Klasse „sym; glatt; glatt; 5“, alle mit Rang ≥ 4.

**offen** — Andere κ über Q wurden nicht auf Rang 3 geprüft. Die Suche nach rationalen Nullstellen ist halbentscheidend (Starthöhe ≤ 30) und fand für κ = 1 sofort eine Zerlegung.

## 4. Verbindung zur Paarzerlegung (Δ_B = 0)

**hergeleitet (Prosa)** — Im konzentrierten Typ ist Q₂ = Y₂ᵀ M X₂ ein Projektor vom Rang h₂ = 2, also Rang M = 2. Wegen M = B₂C₂ haben B₂ und C₂ beide Rang 2. Damit hat B_{s2} = λ_s B₂ Rang 2, also Rang B_s = 2 für alle fünf Paketterme.

Bei Δ_A = 0 ist Δ_B = b₂ (Begleitdatei §7). Ein solches Paket erzwingt b₂ ≥ 5 und Δ_B ≥ 5. Unter Fables Voraussetzung Δ_B = 0 (lauter Rang-eins-B_s) kann der Typ nicht auftreten. Dort kommt also nur der Rest der Pakete mit zwei Relationen in Frage.

Zusätzlich folgt aus Q₂² = Q₂ die Gleichung M D′ M = M mit D′ = Σ x_s y_s, also D′ = M⁻¹. Das passt zur Strassen-Lage in Gruppe 2 (§2.4).

**übernommen (Quelle: eigene Rechnung)** — Für die realisierten Instanzen in §2.3 ergab sich Rang B_s = 2 für alle s und Rang M = 2.

Für die vorhandenen Verfahren (`claudecode-hk-inzidenzen.py`, 32 Verfahren, davon 27 mit Δ_A = 0) zählt das Skript alle Koordinatenschnitte der Spalten, bei denen jeder Kernterm in einer Gruppe liegt. Bei keinem dieser Schnitte hat irgendein Rang-eins-Term einen Kreuzanteil. Die Daten enthalten also gar kein Paket, und HK-Verfahren haben b₂ = 0. Schnitte nach einem Basiswechsel der Spalten wurden nicht untersucht.

## 5. Was offen bleibt

**offen** —
1. Ergänzbarkeit eines Pakets mit Rang T ≥ 4 zu einem vollständigen Rahmen (§2.4), mit leeren oder nicht leeren exakten Kernen. Erst damit wird aus der Paketebene ein Gegenzeuge gegen die paketweise Reparatur.
2. Über Q und großen Körpern: Gibt es Instanzen mit Rang T ≥ 4? Über GF(5) und GF(7) ja, über Q wurde nur das Lagrange-Beispiel mit κ = 1 geprüft, und es hat Rang 3. Nach §1.5 hängt die Frage dort an Waring-Rang und Rationalität. Über algebraisch abgeschlossenen Körpern könnte Rang 3 die Regel sein; nicht geprüft.
3. Die Fälle mit einseitigen Nullanteilen und größere Pakete wurden nicht behandelt.
4. Die Herleitungen in §1 sind nicht gegengelesen. Die Rechnung kontrolliert (C1) ⇔ (G) und den Rangtest, nicht die Reduktion von E₁ auf T. Diese ist nur für Instanzen mit Rang 3 durch Ausmultiplizieren der Zerlegung von F belegt.

## 6. Aufruf, Laufzeit, Verbrauch

**übernommen (Quelle: eigene Rechnung)** —
- Schlusslauf aus dem Wurzelverzeichnis: `python3 -I -B erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.py --qs 2,3,4`. Das sind GF(2) bis GF(4), Ergänzungsversuche, Realisierung, Lagrange über Q, GF(5) und GF(7) sowie Schritt 4. Laufzeit 71,7 s.
- GF(5) lief einmal getrennt mit demselben Code (`run_field(5, None)`, Aufruf siehe Anhang A.2). Laufzeit 667,6 s.
- Ohne `--qs` rechnet das Skript alle vier Körper in einem Lauf, etwa 13 Minuten.
- Vorläufe und Fehlversuche (gierige Suche etwa 10 Minuten, Teilläufe) eingerechnet blieb die gesamte Rechenzeit unter 30 Minuten.
- Python 3.13, nur Standardbibliothek, exakte Arithmetik.
- Keine Subagenten, keine Fremdmodell-Anfragen.

## Anhang A. Rohausgabe

### A.1 Schlusslauf (`--qs 2,3,4`)

```
=== GF(2)  (Brute-Force-Tabelle in 0.0 s, |R1| = 81, |S2| = 2350)
Kandidaten nach Bedingung (H-Typ, erster Ausfall): deg/C1: 5, deg/S:<3 Richtungen: 4, deg/S:a=0: 60, deg/S:span: 57, sym/S:a=0: 6, sym/S:span: 15
gueltige Instanzen: 0; davon Rang T = 3 (Dreieckstest): 0, Rang T >= 4: 0
Abgleich (C1) <=> Gram-System loesbar: Abweichungen 0
Abgleich Dreieckstest gegen Brute Force (Dreieck, Brute): ; verschiedene T: 0
nach (H-Typ, Kegelschnitt U, Kegelschnitt D, Zahl der a-Richtungen, Rang 3?):
Laufzeit GF(2): 0.0 s

=== GF(3)  (Brute-Force-Tabelle in 0.3 s, |R1| = 512, |S2| = 101889)
Kandidaten nach Bedingung (H-Typ, erster Ausfall): deg/C1: 912, deg/S:<3 Richtungen: 576, deg/S:a=0: 4674, deg/S:span: 1974, deg/ok: 432, sym/C1: 48, sym/S:a=0: 408, sym/S:span: 288, sym/ok: 48
gueltige Instanzen: 480; davon Rang T = 3 (Dreieckstest): 408, Rang T >= 4: 72
Abgleich (C1) <=> Gram-System loesbar: Abweichungen 0
Abgleich Dreieckstest gegen Brute Force (Dreieck, Brute): (False, False): 72, (True, True): 408; verschiedene T: 356
nach (H-Typ, Kegelschnitt U, Kegelschnitt D, Zahl der a-Richtungen, Rang 3?):
  ('deg', 'Geradenpaar', 'Geradenpaar', 3) -> Rang 3: 360
  ('deg', 'Geradenpaar', 'glatt', 4) -> Rang >= 4: 36
  ('deg', 'glatt', 'Geradenpaar', 4) -> Rang >= 4: 36
  ('sym', 'Geradenpaar', 'Geradenpaar', 3) -> Rang 3: 48
Beispiel Rang 3: alpha = [(1, 0, 0, 0), (1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 2, 1), (0, 0, 0, 2)]; x = [(1, 0), (1, 0), (1, 1), (1, 2), (0, 2)]; y = [(1, 0), (1, 0), (1, 1), (1, 2), (0, 1)]; a = [(2, 2), (1, 0), (0, 2), (0, 2), (0, 1)]; Spalten p_j = ((1, 0, 0, 0), (1, 1, 0, 0), (0, 0, 0, 1)); Zeilen r_j = [(1, 1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 1)]
Beispiel Rang >= 4: alpha = [(0, 0, 1, 0), (0, 0, 1, 1), (0, 0, 2, 1), (0, 1, 0, 0), (0, 1, 0, 1)]; x = [(0, 1), (0, 1), (0, 2), (1, 0), (1, 1)]; y = [(1, 0), (1, 1), (1, 2), (0, 1), (0, 1)]; a = [(2, 1), (2, 2), (1, 0), (0, 2), (0, 1)]; F = [[0, 0, 0, 0], [0, 0, 0, 2], [1, 0, 2, 1], [0, 2, 1, 2]]; reine Punkte in U: 7, in D: 4
Laufzeit GF(3): 1.6 s

=== GF(4)  (Brute-Force-Tabelle in 3.9 s, |R1| = 1875, |S2| = 1468876)
Kandidaten nach Bedingung (H-Typ, erster Ausfall): deg/C1: 20844, deg/S:<3 Richtungen: 12960, deg/S:a=0: 86616, deg/S:span: 26595, deg/ok: 22896, sym/C1: 945, sym/S:a=0: 5940, sym/S:span: 2205, sym/ok: 2538
gueltige Instanzen: 25434; davon Rang T = 3 (Dreieckstest): 24372, Rang T >= 4: 1062
Abgleich (C1) <=> Gram-System loesbar: Abweichungen 0
Abgleich Dreieckstest gegen Brute Force (Dreieck, Brute): (False, False): 442, (True, True): 11543; verschiedene T: 4000
nach (H-Typ, Kegelschnitt U, Kegelschnitt D, Zahl der a-Richtungen, Rang 3?):
  ('deg', 'Geradenpaar', 'Geradenpaar', 3) -> Rang 3: 16848
  ('deg', 'Geradenpaar', 'glatt', 4) -> Rang >= 4: 432
  ('deg', 'Geradenpaar', 'glatt', 4) -> Rang 3: 2592
  ('deg', 'glatt', 'Geradenpaar', 4) -> Rang >= 4: 432
  ('deg', 'glatt', 'Geradenpaar', 4) -> Rang 3: 2592
  ('sym', 'Geradenpaar', 'Geradenpaar', 3) -> Rang 3: 2340
  ('sym', 'glatt', 'glatt', 5) -> Rang >= 4: 198
Beispiel Rang 3: alpha = [(1, 0, 0, 0), (1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 2, 3), (2, 1, 1, 3)]; x = [(1, 0), (1, 0), (1, 1), (1, 2), (2, 1)]; y = [(1, 0), (1, 0), (1, 1), (1, 2), (1, 3)]; a = [(1, 2), (1, 0), (0, 2), (0, 2), (0, 1)]; Spalten p_j = ((1, 0, 0, 0), (1, 1, 0, 0), (0, 1, 0, 3)); Zeilen r_j = [(2, 2, 0, 0), (2, 0, 0, 0), (0, 1, 0, 3)]
Beispiel Rang >= 4: alpha = [(1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 2, 3), (2, 1, 1, 3), (0, 0, 0, 1)]; x = [(1, 0), (1, 1), (1, 2), (2, 1), (0, 1)]; y = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 1)]; a = [(2, 3), (2, 2), (2, 1), (1, 0), (0, 1)]; F = [[1, 0, 3, 0], [0, 0, 0, 1], [3, 0, 2, 2], [0, 1, 2, 1]]; reine Punkte in U: 5, in D: 5
Laufzeit GF(4): 45.5 s

=== Ergaenzung zu lokalen Rahmen mit der Drei-Punkte-Methode (leere Kerne, x in K^2)
  GF(3), Instanz mit Rang T = 3: Gruppe 2 (m2 = 2, B2 = I, C2 = M): Ergaenzung mit 4 von 4 Punkttripeln; Gruppe 1 (m1 = 3): 999 zulaessige Phi, 3996 Versuche, 0 Ergaenzungen
  GF(3), Instanz mit Rang T >= 4: Gruppe 2 (m2 = 2, B2 = I, C2 = M): Ergaenzung mit 4 von 4 Punkttripeln; Gruppe 1 (m1 = 3): 945 zulaessige Phi, 3780 Versuche, 0 Ergaenzungen
  GF(4), Instanz mit Rang T = 3: Gruppe 2 (m2 = 2, B2 = I, C2 = M): Ergaenzung mit 10 von 10 Punkttripeln; Gruppe 1 (m1 = 3): 300 zulaessige Phi (Obergrenze), 3000 Versuche, 0 Ergaenzungen
  GF(4), Instanz mit Rang T >= 4: Gruppe 2 (m2 = 2, B2 = I, C2 = M): Ergaenzung mit 10 von 10 Punkttripeln; Gruppe 1 (m1 = 3): 300 zulaessige Phi (Obergrenze), 3000 Versuche, 0 Ergaenzungen

=== Realisierung je einer gueltigen Instanz als fuenf globale Rahmenterme (leere Kerne, m1 = 6, m2 = 2)
  GF(3) sym: {'Gram = I_5': True, 'Q1^2 = Q1, Q2^2 = Q2': True, 'rk Q1, rk Q2': (3, 2), 'Kreuzsummen = 0': True, 'rk B_s': [2, 2, 2, 2, 2], 'rk B_s2 (= rk M)': 2}
  GF(3) Instanz mit Rang T >= 4: {'Gram = I_5': True, 'Q1^2 = Q1, Q2^2 = Q2': True, 'rk Q1, rk Q2': (3, 2), 'Kreuzsummen = 0': True, 'rk B_s': [2, 2, 2, 2, 2], 'rk B_s2 (= rk M)': 2}
  GF(4) sym: {'Gram = I_5': True, 'Q1^2 = Q1, Q2^2 = Q2': True, 'rk Q1, rk Q2': (3, 2), 'Kreuzsummen = 0': True, 'rk B_s': [2, 2, 2, 2, 2], 'rk B_s2 (= rk M)': 2}
  GF(4) Instanz mit Rang T >= 4: {'Gram = I_5': True, 'Q1^2 = Q1, Q2^2 = Q2': True, 'rk Q1, rk Q2': (3, 2), 'Kreuzsummen = 0': True, 'rk B_s': [2, 2, 2, 2, 2], 'rk B_s2 (= rk M)': 2}

=== Lagrange-Beispiel ueber Q (chatgpt-lr-ueberlappend.md 4.2)
t = 0..4, eta = ['1/24', '-1/6', '1/4', '-1/6', '1/24'], Momente sum eta t^k (k=0..4) = ['0', '0', '0', '0', '1']
  kappa = ['1', '1', '1', '1', '1']: (R) = 0: True; rk x = 2, rk y = 2, rk xa = 3, rk ya = 3; (C1): rk = 5 (5 noetig), Hankel-Determinante = 50
  kappa = ['1', '2', '3', '4', '5']: (R) = 0: True; rk x = 2, rk y = 2, rk xa = 3, rk ya = 3; (C1): rk = 5 (5 noetig), Hankel-Determinante = 350
  kappa = ['1', '-1', '1', '-1', '1']: (R) = 0: True; rk x = 2, rk y = 2, rk xa = 3, rk ya = 3; (C1): rk = 5 (5 noetig), Hankel-Determinante = 6
  kappa = ['6', '1', '1', '1', '1']: (R) = 0: True; rk x = 2, rk y = 2, rk xa = 3, rk ya = 3; (C1): rk = 5 (5 noetig), Hankel-Determinante = 200
  Ziel bei kappa = 1: T = sum eta_s^2 (1,t_s)^(x4) symmetrisch, U = D = Sym^2; Rang 3 <=> Waring-Zerlegung mit drei Termen ueber Q <=> ein apolarer Kubus mit drei verschiedenen rationalen Nullstellen.
  Buschel apolarer Kuben (Koeffizienten von X^3, X^2Y, XY^2, Y^3): [['24/7', '-4', '1', '0'], ['552/35', '-68/5', '0', '1']]
  gefunden: apolarer Kubus (Koeffizienten von 1, t, t^2, t^3 in g(1,t)) ['0', '-576/35', '552/35', '-24/7'] mit Nullstellen t = ['0', '8/5', '3']
  Probe: T = sum_j c_j v_j^(x)4 loesbar: c = ['5/1152', '625/8064', '5/126'] -> Rang T = 3 ueber Q

  Lagrange ueber GF(5) (alle 5-Teilmengen affiner Punkte, alle kappa mit kappa_1 = 1): C1: 46, ok, Rang 3: 90, ok, Rang >= 4: 120; Beispiel Rang >= 4: t = (0, 1, 2, 3, 4), kappa = (1, 1, 2, 2, 3)
  Lagrange ueber GF(7) (alle 5-Teilmengen affiner Punkte, alle kappa mit kappa_1 = 1): C1: 3780, ok, Rang 3: 16884, ok, Rang >= 4: 6552; Beispiel Rang >= 4: t = (0, 1, 2, 3, 4), kappa = (1, 1, 1, 1, 1)

=== Schritt 4: vorhandene Verfahren mit Delta_A = 0 (Daten ueber claudecode-hk-inzidenzen.py)
  3x2x5-r25-hk71: m = 5, ell = 5, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x6-r30-hk71: m = 6, ell = 6, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  3x2x7-r35-hk71: m = 7, ell = 7, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x8-r40-hk71: m = 8, ell = 8, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x5-r25-s422e: m = 5, ell = 5, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x7-r35-s422a: Delta_A = 1, uebergangen
  3x2x5-r25-nf-hk71: m = 5, ell = 5, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x7-r35-nf-hk71: m = 7, ell = 7, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  hk45: m = 9, ell = 9, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 3, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 3, davon mit Kreuzanteilen: 0
  3x2x5-r30-naiv: m = 5, ell = 0, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 0, freie Spalten 5; Koordinatenschnitte mit lokalem Kern: 15, davon mit Kreuzanteilen: 0
  hk3: m = 3, ell = 3, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  strassen+4: m = 2, ell = 1, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  schul-1: m = 1, ell = 0, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 0, freie Spalten 1; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  dual-321: Delta_A = 2, uebergangen
  hk3+st: m = 5, ell = 4, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  st+st: m = 4, ell = 2, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  hk3+sb1: m = 4, ell = 3, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 1; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  hk5+hk3: m = 8, ell = 8, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  s422e+hk3: m = 8, ell = 8, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  hk5+sb1: m = 6, ell = 5, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 1; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  hk5+dual: Delta_A = 2, uebergangen
  hk3+dual: Delta_A = 2, uebergangen
  schul-8: m = 8, ell = 0, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 0, freie Spalten 8; Koordinatenschnitte mit lokalem Kern: 127, davon mit Kreuzanteilen: 0
  hk5+hk5: m = 10, ell = 10, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  hk5+s422e: m = 10, ell = 10, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  hk7+hk3: m = 10, ell = 10, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 2, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 1, davon mit Kreuzanteilen: 0
  s422a+hk3: Delta_A = 1, uebergangen
  hk5-bw: m = 5, ell = 5, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  s422e-bw: m = 5, ell = 5, Delta_B = 0, Rang-zwei-B-Spalten b2 = 0; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x5-r25-s422e-b2: m = 5, ell = 5, Delta_B = 1, Rang-zwei-B-Spalten b2 = 1; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x7-r35-hk71-b2: m = 7, ell = 7, Delta_B = 1, Rang-zwei-B-Spalten b2 = 1; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0
  3x2x8-r40-hk71-b2: m = 8, ell = 8, Delta_B = 1, Rang-zwei-B-Spalten b2 = 1; Kernkomponenten 1, freie Spalten 0; Koordinatenschnitte mit lokalem Kern: 0, davon mit Kreuzanteilen: 0

Gesamtlaufzeit: 71.7 s
```

### A.2 GF(5), getrennter Lauf

Aufruf aus dem Wurzelverzeichnis:

```
python3 -I -B -c "import importlib.util; spec = importlib.util.spec_from_file_location('m', 'erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.py'); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M); M.run_field(5, None)"
```

```
=== GF(5)
Kandidaten nach Bedingung (H-Typ, erster Ausfall): deg/C1: 227200, deg/S:<3 Richtungen: 128000, deg/S:a=0: 807600, deg/S:span: 213504, deg/ok: 336000, sym/C1: 9744, sym/S:a=0: 43200, sym/S:span: 10536, sym/ok: 34800
gueltige Instanzen: 370800; davon Rang T = 3 (Dreieckstest): 367920, Rang T >= 4: 2880
Abgleich (C1) <=> Gram-System loesbar: Abweichungen 0
nach (H-Typ, Kegelschnitt U, Kegelschnitt D, Zahl der a-Richtungen, Rang 3?):
  ('deg', 'Geradenpaar', 'Geradenpaar', 3) -> Rang 3: 211200
  ('deg', 'Geradenpaar', 'glatt', 4) -> Rang 3: 62400
  ('deg', 'glatt', 'Geradenpaar', 4) -> Rang 3: 62400
  ('sym', 'Geradenpaar', 'Geradenpaar', 3) -> Rang 3: 29760
  ('sym', 'glatt', 'glatt', 5) -> Rang >= 4: 2880
  ('sym', 'glatt', 'glatt', 5) -> Rang 3: 2160
Beispiel Rang 3: alpha = [(1, 0, 0, 0), (1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 2, 4), (1, 3, 3, 4)]; x = [(1, 0), (1, 0), (1, 1), (1, 2), (1, 3)]; y = [(1, 0), (1, 0), (1, 1), (1, 2), (1, 3)]; a = [(4, 4), (1, 0), (0, 3), (0, 2), (0, 1)]; Spalten p_j = ((1, 0, 0, 0), (1, 1, 0, 0), (0, 0, 0, 1)); Zeilen r_j = [(1, 1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 4)]
Beispiel Rang >= 4: alpha = [(1, 0, 0, 0), (1, 1, 1, 1), (1, 2, 2, 4), (1, 3, 3, 4), (0, 0, 0, 2)]; x = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2)]; y = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 1)]; a = [(4, 4), (3, 2), (2, 4), (1, 0), (0, 1)]; F = [[0, 0, 0, 2], [0, 1, 2, 1], [0, 2, 4, 3], [2, 1, 3, 0]]; reine Punkte in U: 6, in D: 6
Laufzeit GF(5): 667.6 s
```
