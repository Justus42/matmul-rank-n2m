> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 00:13
> - Batch: Auftrag claude:msgbatch_01JmD5WVAL1syHK5fXc9c92W, abgegeben 11.12.2026, 23:48, fertig 12.12.2026, 00:07
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 43.961 · Ausgabe 111.364 (davon Denken 103.480)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,40 US-$ (Eingabe 43.961 × 4 $/M, Ausgabe inkl. Denken 111.364 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Mauer 1: Faserschranke und Schnittgraph der Ω-Zeilenräume

## 0. Ergebnis in Kürze

- **hergeleitet (Prosa):** Es gibt eine Aussage über die Ω-Terme, in die n als Konstante eingeht: die Faserschranke (F), |Ω_y| + dim X^y ≤ n. Sie braucht nur die Blockgleichungen.
- **hergeleitet (Prosa):** Für n = 3 wird daraus die Zwei-Geraden-Regel (Z3). Zwei Ω-Zeilenräume schneiden sich höchstens in einem Punkt, dort teilen sie ihr Konikelement, und kein Punkt liegt auf drei Zeilenräumen.
- **hergeleitet (Prosa), bedingt:** Aus (Z3) und der Umgebungsdimension 3·dim R folgt ℓ ≤ m, wenn die Räume W_t = A_t sl₂ B_t keine verborgenen Abhängigkeiten haben (Hypothese (U), §3). HK ist genau der Gleichheitsfall.
- **offen:** (U) ist die Lücke. Ob das ⟨4,2,5⟩-Verfahren seinen Überschuss durch die bei n = 4 erlaubten Schnitte gewinnt oder durch Verletzung von (U), kann ich ohne Rechnung nicht sagen. Das entscheidet der Messauftrag in §5.
- Die Abbruchregel greift nicht ganz: (Z3) ist n-spezifisch und keine Umformulierung von ℓ ≤ m. Die Kappe ist aber nur bedingt hergeleitet.

## 1. Bezeichnungen und Rahmen

**hergeleitet (Prosa)** — Für t ∈ Ω sei

- H_t = Bild A_t ⊂ K^n und R_t = Zeilenraum von B_t ⊂ K^{1×m}, beide zweidimensional;
- T_t = A_t K^{2×2} B_t = H_t ⊗ R_t (Dimension 4), W_t = A_t sl₂ B_t (Dimension 3), q_t = A_t E₁₁ B_t;
- X = ∩ ker c_ω, W₀ = Σ W_t.

Aus B_u C_t A_u = δ_{tu} I₂ folgt W_t ⊂ X und c_u(q_t) = δ_{tu}. Die q_t sind also unabhängig modulo X, und T_t = W_t ⊕ K q_t. Für jede Teilmenge Ω′ ⊂ Ω gilt mit R_{Ω′} = Σ_{t∈Ω′} R_t:

$$\dim\sum_{t\in\Omega'}T_t=\dim\sum_{t\in\Omega'}W_t+|\Omega'|\ \le\ n\cdot\dim R_{\Omega'}.\tag{I}$$

**Konikelement.** Für y ∈ R_t, y = φB_t, sei a ∈ K² mit φa = 0. Dann ist κ_t(y) = (A_t a) ⊗ y = A_t(aφ)B_t ∈ W_t vom Rang eins. Die Konikelemente spannen W_t auf.

**Fasern.** Für y ≠ 0 sei Ω_y = {t : y ∈ R_t}, E(y) = (y C_t)_{t∈Ω} ∈ K^{ℓ×n} und X^y = {x : x ⊗ y ∈ X} = ker E(y).

**Dreiecks-Normalform (gilt für jedes n, nur Rahmen).** Die Ecken seien e₁, e₂, e₁+e₂, und A_t = [g_t h_t], B_t habe die Zeilen ρ_t, σ_t.

- Die drei w_{et} aus ChatGPTs Faktorisierung sind bis auf Skalare die Konikelemente g_t⊗σ_t, h_t⊗ρ_t, (g_t+h_t)⊗(ρ_t−σ_t). Grund: An einer Ecke verschwinden zwei der drei Sekantenformen.
- Umkehrung: Sind die Spanne P₁, P₂, P₃ dieser drei Klassen und Q = span{g_t⊗ρ_t} unabhängig mit dim Q = ℓ, dann liefert ChatGPTs Konstruktion (6) ein Verfahren der Länge 2nm − ℓ. Man ergänzt dazu P₁⊕P₂⊕P₃⊕Q durch Rang-eins-Matrizen zu K^{n×m}.
- Kontrolle von Hand: n = m = 2, ℓ = 1 gibt 7 (Strassen). Die HK-Kreise geben 5m.
- Die „fehlende äußere Faktorisierung“ des abstrakten Zeugen heißt im Dreiecksfall also genau: w_{et} ist das Konikelement von t an der Gegenecke.
- Bei vier oder mehr aktiven Sekanten eines Terms liegt w_{et} im Allgemeinen nicht mehr in T_t. Bei zwei disjunkten aktiven Sekanten tritt ein Bild A_t M B_t vom Rang zwei auf.

## 2. Die n-abhängige Aussage

**Lemma (F), Faserschranke. hergeleitet (Prosa)** — In jedem exakten Blockkern gilt für jedes y ≠ 0:

$$|\Omega_y|+\dim X^y\le n,\qquad X^y\supseteq\operatorname{span}\{A_ta_t(y):t\in\Omega_y\}.$$

*Beweis.* Für t ∈ Ω_y schreibe y = φ_t B_t und wähle a_t, a′_t mit φ_t a_t = 0, φ_t a′_t = 1.

- Für alle u ∈ Ω ist y C_u A_t a_t = φ_t B_t C_u A_t a_t = δ_{tu} φ_t a_t = 0. Also liegt A_t a_t in X^y.
- Für u, t ∈ Ω_y ist y C_u A_t a′_t = δ_{tu}. Die Zeilen y C_u (u ∈ Ω_y) sind also unabhängig, und rk E(y) ≥ |Ω_y|. ∎

Transponiert gilt für x ≠ 0: |Ω^x| + dim X_x ≤ m, mit Ω^x = {t : x ∈ H_t} und X_x = {y : x⊗y ∈ X}.

**Folgerung (Z3), n = 3. hergeleitet (Prosa)** —

- (a) Jeder Punkt y liegt auf höchstens zwei der R_t. Grund: X^y ≠ 0, sobald Ω_y nicht leer ist.
- (b) Ist R_t ∩ R_u = K y mit t ≠ u, so ist dim X^y = 1. Also κ_t(y) ∥ κ_u(y): Die beiden Terme teilen ihr Konikelement. Außerdem ist H_t ≠ H_u, und H_t ∩ H_u ist der gemeinsame linke Faktor.
- (c) R_t ≠ R_u für t ≠ u. Sonst gälte (b) in jedem Punkt der Geraden, also H_t = H_u, im Widerspruch zu (b).

**Folgerung (Knoten-Kanten-Kappe, jedes n). hergeleitet (Prosa)** — Gibt es N Punkte in P(K^m), von denen jedes R_t mindestens zwei enthält, so ist 2ℓ ≤ Σ_j |Ω_{y_j}| ≤ (n−1)N.

- Mit N = m ist das genau die HK-Zahl ℓ ≤ (n−1)m/2. HK nimmt die Basispunkte e_i als Knoten.
- Das ⟨4,2,5⟩-Verfahren hat ℓ = 8 > 7,5. Es kann also keine fünf solchen Knoten haben und braucht mindestens sechs.

**Handprobe an HK5 (JSON). hergeleitet (Prosa)** — Die Ω-Terme sind die Produkte 11, 16, 17, 22, 25.

- Ihre Zeilenräume sind ⟨e₀,e₁⟩, ⟨e₁,e₂⟩, ⟨e₂,e₃⟩, ⟨e₃,e₄⟩, ⟨e₄,e₀⟩. Jedes e_i liegt auf genau zwei davon.
- In e₁ haben Produkt 11 und 16 den linken Faktor ∓(0,1,0), in e₂ haben Produkt 16 und 17 den linken Faktor ∓(0,0,1).
- (Z3) gilt an diesen beiden Stellen. Der Schnittgraph ist ein 5-Kreis. Die übrigen drei Schnittpunkte und HK3–HK8 gehören in den Messauftrag.

## 3. Der quantitative Schritt

Sei Γ der **Schnittgraph** auf Ω: t ~ u genau dann, wenn R_t ∩ R_u ≠ 0. Bei n = 3 gehört nach (Z3) zu jeder Kante genau ein geteiltes Konikelement in W_t ∩ W_u.

**Hypothese (U), keine verborgenen Abhängigkeiten.** Für jede Teilmenge Ω′ und jedes u ∉ Ω′ ist W_u ∩ Σ_{t∈Ω′} W_t der Spann der Konikelemente, die u mit Termen aus Ω′ teilt.

**Satz T (n = 3, exakter Blockkern, (U)). hergeleitet (Prosa)** —

1. Jede Zusammenhangskomponente von Γ ist ein Baum oder ein sehnenloser Kreis.
2. Für einen Kreis Z der Länge k ist dim R_Z = k und Σ_{t∈Z} T_t = K³ ⊗ R_Z. Der Kreis füllt seinen Spaltenblock.
3. dim W₀ = 2ℓ + b, wobei b die Zahl der Baumkomponenten ist. Daraus 3ℓ + b ≤ 3m, also **ℓ ≤ m**.

*Beweis.* Sei Z = (t₁,…,t_k) ein kürzester Kreis einer Komponente. Er ist sehnenlos, und k ≥ 3 nach (Z3).

- Mit (U) entlang des Kreises: t₂,…,t_{k−1} bringen je 2 neue Dimensionen. t_k bringt 1, weil seine zwei geteilten Elemente verschiedene rechte Faktoren haben. Also dim W_Z = 2k und dim Σ T_Z = 3k.
- Jedes R_{t_i} mit 2 ≤ i ≤ k−1 trifft den vorigen Spann in einem Punkt, R_{t_k} liegt ganz darin. Also dim R_Z ≤ k.
- (I) erzwingt Gleichheit. Das ist Punkt 2.
- Sei u ∉ Z mit R_u ∩ R_t = K y für ein t ∈ Z. Dann liegt H_u ⊗ y in K³ ⊗ R_Z = Σ T_Z, also dim(T_u ∩ Σ T_Z) ≥ 2. Diese Dimension ist gleich dim(W_u ∩ W_Z), weil die q unabhängig modulo X sind.
- Nach (U) hat u dann mindestens zwei Nachbarn in Z. Deren Schnittpunkte sind nach (Z3a) verschieden, also R_u ⊂ R_Z und T_u ⊂ Σ T_Z. Dann läge q_u in W_Z ⊕ Q_Z. Das widerspricht der Unabhängigkeit der q modulo X.
- Also ist eine Komponente mit Kreis gleich diesem Kreis. Das ist Punkt 1.
- Mit (U) zählt man: ein Baum mit ℓ_c Termen hat dim W = 2ℓ_c + 1, ein Kreis 2k, und verschiedene Komponenten sind unabhängig. Aus dim W₀ + ℓ ≤ 3m folgt Punkt 3. ∎

**Wo n = 3 eingeht.** An zwei Stellen: (Z3) macht jeden Schnitt zweier Zeilenräume zu einem geteilten Element und verbietet Dreifachpunkte. Der Faktor 3 in (I) erzwingt die Blockfüllung.

**Kontrollen. hergeleitet (Prosa)** —

- HK ist der Gleichheitsfall: Γ besteht aus Kreisen (bei HK6 zwei Dreiecke, passend zu d = 4,4,4), dim W₀ = 2ℓ = dim X.
- Der abstrakte Zeuge bei 44/9 hat 13h Paare mit gemeinsamem w_{et} bei ℓ = 10h. Punkt 1 lässt höchstens ℓ geteilte Elemente zu. Unter (Z3) und (U) fällt er weg.
- Die F₂-Sechserkerne haben ℓ = m = 6 und dim W₀ = 11 < 12. Sie verletzen (U), und zwar über die bekannte Relation Σ A_u B_u = 0. Der Kern m = 24, ℓ = 25 muss (U) deshalb ebenfalls verletzen. Satz T sagt über ihn nichts.

**offen** — (U) ist nicht hergeleitet. Zwei Ausweichwege sind sichtbar:

- **Fächer:** viele Terme mit demselben linken Punkt x und abhängigen rechten Punkten. Die transponierte Schranke |Ω^x| + dim X_x ≤ m begrenzt sie nur schwach.
- **Relationen vom Sechserkern-Typ.**

Die Zahl Φ = 2ℓ − dim X ist nur ℓ − m in anderer Schreibweise. Die neue Zutat ist (Z3) mit (I), nicht Φ.

## 4. n = 4 und das ⟨4,2,5⟩-Verfahren

**hergeleitet (Prosa)** — Bei n = 4 erlaubt (F) zwei Dinge, die (Z3) verbietet:

- **Dreifachpunkte:** drei R_t durch ein y mit gemeinsamem Konikelement. Das HK-Schema für n = 4 benutzt sie schon.
- **Windschiefe Kreuzungen:** R_t ∩ R_u = K y mit κ_t(y) ≠ κ_u(y). Dann ist dim X^y = 2 und H_t ⊕ H_u = K⁴. In P² schneiden sich zwei Geraden immer, in P³ nicht. Eine solche Kreuzung spart eine Spalte, ohne dass W_t und W_u sich überlappen.

Außerdem steht in (I) der Faktor 4. Ein Gegenstück zu Satz T für n = 4 habe ich nicht hergeleitet.

**hergeleitet (Prosa), aus der Codex-Rohausgabe** — Das ⟨4,2,5⟩-Verfahren hat modulo 3 kein Sekantendreieck. Ich lese die Zeile `AE 3 … 8 8 8 | 8 4 8 | 10` mit c = 12 und Rang = c − z/2.

- Die drei Konikpunkte (1,0), (1,1), (1,2) haben Sekantensummen 4, 8, 4. Der vierte Punkt (0,1) hat dann 8.
- Durch J gehen über F₃ nur die Sekanten {(1,0),(0,1)} und {(1,1),(1,2)}. Aus z = 8 folgt, dass ihre d zusammen 4 ergeben.
- Durch die Stichprobe [[0,2],[2,0]] geht nur {(1,0),(0,1)}. Rang 10 gibt d = 2.
- Also tragen zwei disjunkte Sekanten je d = 2. Nummeriert man die Punkte in der Reihenfolge (1,0), (0,1), (1,1), (1,2) mit 1 bis 4, so ist d₁₃ = d₂₄ = a, d₁₄ = 2 − a, d₂₃ = 6 − a mit a ∈ {0,1,2}.
- Das Verfahren benutzt also vier Konikpunkte und mindestens vier Sekanten. Bei HK33 passen die Zahlen zu einem Dreieck 3, 4, 6.
- Vorbehalt: Die Herleitung hängt an meiner Lesart der Spaltenreihenfolge in der Rohausgabe.

**offen** — Welche der drei Möglichkeiten am ⟨4,2,5⟩-Verfahren vorliegt: ein Dreifachpunkt, eine windschiefe Kreuzung oder eine Verletzung von (U).

- Liegt nur das Dritte vor, trennt (Z3) die Fälle n = 3 und n = 4 nicht. Der Kandidat wäre dann für Mauer 1 wertlos.
- Der Vier-Punkte-Befund ist kein n-Argument. Auch ein ⟨3,2,m⟩-Verfahren darf vier Punkte benutzen.

## 5. Messauftrag (Claude Code oder Codex)

Daten: HK3–HK8 (`verfahren/`, HK3 und HK4 wie im sl₂-Bericht) über F₃, F₅, F₁₀₁; das ⟨4,2,5⟩-Verfahren aus `alphaevolve-245.json` über F₃ und F₁₀₁. Wenn vorhanden, als Kontrollfälle auch HK33 und der F₂-Kern m = 24, ℓ = 25 (nur M2 und M3). Vor jeder Messung die Brent-Kontrolle.

- **M1, Sekantengraph.** Endpunkte, d_e, Orientierungszahlen. Am ⟨4,2,5⟩-Verfahren modulo 3 die Vorhersage aus §4 testen und den Wert a angeben.
- **M2, Fasern.**
  - Für alle Paare t < u: dim(R_t ∩ R_u) und dim(H_t ∩ H_u).
  - Für jeden Schnittpunkt y: |Ω_y|, rk E(y), dim X^y, die linken Faktoren A_t a_t(y).
  - Einstufung jedes Schnittpunkts als „geteilt“, „Dreifachpunkt“ oder „windschiefe Kreuzung“.
  - Kontrolle |Ω_y| + dim X^y ≤ n an allen Schnittpunkten und an 100 Zufallspunkten. Dasselbe transponiert für x.
- **M3, Schnittgraph und (U).**
  - Γ mit seinen Komponenten.
  - Je Komponente c: ℓ_c, Kantenzahl, dim R_c, dim W_c, dim Σ T_c, und ob n·dim R_c = dim Σ T_c gilt.
  - Global: dim W₀, dim X, Kantenzahl s, θ = 3ℓ − s − dim W₀.
  - (U) termweise: für jedes u die Zahl dim(W_u ∩ Σ_{t≠u} W_t) gegen die Dimension des Spanns seiner geteilten Elemente.
- **M4, Ω-Faktorisierung.** Für jedes Paar (e,t): ob w_{et} ≠ 0, Rang von w_{et} als n×m-Matrix, ob w_{et} ∈ T_t, rk W_e, und die Paare t ≠ u mit w_{et} ∥ w_{eu}.
- **M5, Netze.** Generischer Rang von D(x) = [C_t x] (m×ℓ) und von E(y) (ℓ×n) an 20 Zufallspunkten. Bei n = 3 und ℓ > m wäre rk D(x) ≤ m − 1 erzwungen (übernommen: Ω-Netz-Teilbarkeit). Am ⟨4,2,5⟩-Verfahren erwarte ich vollen Rang 5.
- **M6, Knoten.** Kleinstes N, sodass N Punkte jedes R_t zweimal treffen (Suche über die Schnittpunkte aus M2). Erwartung: N = m bei HK, N ≥ 6 am ⟨4,2,5⟩-Verfahren.

**Auswertung.**

- Der Kandidat trennt, wenn HK3–HK8 überall (Z3), θ = 0 und Kreiskomponenten zeigen und das ⟨4,2,5⟩-Verfahren in M2 einen Dreifachpunkt oder eine windschiefe Kreuzung hat.
- Hat das ⟨4,2,5⟩-Verfahren nur geteilte Zweifachschnitte, dann gewinnt es über (U) oder die Vier-Punkte-Struktur. Dann sagen M3 und M4, wo, und (Z3) trennt nicht.

## 6. Was fehlt

**offen** —

- (U) im exakten Split für n = 3, oder ein Ersatz, der Fächer mitzählt. Ein Ansatz: (I) auf Fächer anwenden und mit der transponierten Faserschranke koppeln.
- Der Fall von vier oder mehr Konikpunkten: Satz T braucht kein Dreieck, aber (U) ist dort unerprobt.
- Die W1–W3-Zeugen (Δ > 0) liegen außerhalb. (F) gilt nur mit den exakten Blockgleichungen.
- Neuheit von (F) habe ich nicht recherchiert.

## 7. Steigungszeile

**Steigung:** gerechnet nichts. (Z3) allein liefert keine Zeile für die bestehende Buchhaltung. Abgeschätzt: Unter (U) gilt im exakten Split ℓ ≤ m, also dort r ≥ 5m, und der 44/9-Zeuge fällt weg. Der Gesamtwert nach Einbau in das LP mit den Δ-Strafen ist offen.
