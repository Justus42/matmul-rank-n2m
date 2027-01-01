Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dot, A₁₀ – Kegelschnitt-Büschel (Sätze RK, AK, F5-2, ZG)

[Ü] Leser: Claude Code (Opus) nach [Auftrag](auftrag-opus-gegenlesung-a10-kegelschnitt.md), 01.01.2027. Kein Lean, keine Fremdmodelle, keine Subagenten. Fünf Rechenblöcke, jeder unter einer Minute. Lesestand `main` bei `350d1c68ca059e365beec4221310d43c9930e3c0` (Merge #2261).

[Ü] Gelesen: [Dots Bericht](chatgpt-a10-hesse-bueschel-kegelschnitt.md) vollständig (Fassung #2259) und im Ordner [chatgpt-a10-hesse-bueschel-kegelschnitt/](chatgpt-a10-hesse-bueschel-kegelschnitt/) die Dateien `run.sh`, `marks5.cpp` (Zeile für Zeile), `b3.py`, `markers.py`, `active_check.py` und alle Referenzen. `ring.py`, `points.py`, `finite_caps.py`, `cap5.py`, `conic_moments.py`, `conic_six.py` und `two_lines.py` habe ich nur überflogen. Aus den Eingängen habe ich gelesen: KL §1.3–1.4 (RD+, Gradtafel) und §2 (Marker, 34 Masken), V4 §8, die Urteilstabellen von #2254 (Opus, Hesse-Rest) und #2256 (Antigravity, V4/KL/ZP) sowie deren Schlussabsatz zum offenen Rest.

[Ü] Offenlegung nach Regel 12: Am Ende von `LOG.md` stehen die Notizen des Begleitchats zu dieser Lieferung: Nachlauf mit Rückgabecode 0, 66 s, „gleich“, dazu eine Inhaltsangabe („Damit fällt r = 2 für alle Fünferbögen“) und die Vergabe dieses Auftrags. Ein Urteil über die Sätze steht dort nicht.

Kennzeichnung: [H] hergeleitet (von mir), [N] nachgerechnet (Programm), [Ü] übernommen, [V] vermutet.

## Teil 1: Urteil

### Rechenlauf [N]

`sh run.sh` im Ordner: **Rückgabecode 0**, Laufzeit 34,6 s (real; 34,4 s user). `SHA256SUMS` gibt für alle 21 Dateien OK. Die acht Vergleiche `b3`, `cap5`, `conic_moments`, `conic_six`, `two_lines`, `active_check`, `marks5` und `marks5_base` melden jeweils „reference identical“. `marks5.cpp` kompiliert mit `c++ -O3 -std=c++17` ohne Warnung.

### Tabelle

| Gegenstand | Urteil | Kurzbegründung |
|---|---|---|
| §1.1 (RK2): konstanter Zweierrest | **trägt** | Grad von F_j H − ℓ_j G ist ≤ m, m einfache Nullstellen, also c_j·D (§1.1 unten). |
| §1.1 (RK3) mit Tangentialfall | **trägt** | Division von P(t)² durch (t−u)(t−v). Der Quotient hat Grad 2 und fällt durch die drei Momente weg, der lineare Rest gibt genau (w̃(v) − w̃(u))/(α(u−v)). Der Grenzwert u = v ist −w̃′(u)/α (§1.1). |
| §1.2: Injektivität bei m + e ≤ 9 | **trägt** | Aus c = 0 folgt H = λ·(primitiver Kern), deg ≥ 6 − e > m − 4. Damit H = 0, dann G = 0. Die Einfachheit der e gemeinsamen Nullstellen stammt aus KL §1.4 [Ü]. |
| §1.2: volle Punktrelation erst ab 12 − e | **trägt** | Fünf H- und drei G-Momente, Restgrad ≤ m − 2 < m, also c = 0. Dann wie oben deg H ≥ 6 − e. |
| §2.1: drei Basisquadratkoeffizienten, Sekante | **trägt** | Die Zählerfunktionale c ↦ ℓ_c(R) und c ↦ ℓ_c(S) sind unabhängig, weil die Projektion von P* auf L ein Isomorphismus ist. Die Lagrange-Koeffizienten an Nichtbasispunkten sind alle ≠ 0 (§1.2). |
| §2.1: Tangentialfall, insbesondere tangierender Basispunkt | **trägt mit Präzisierung** | Der Beweis stimmt; ich habe ihn ausgeschrieben (§1.2). „Ableitung entlang L“ ist die Ableitung von ψ = h_i^⊥(H/D) nach dem Kegelschnittparameter. Sie lässt sich nur deshalb über L ausrechnen, weil P′(u) in L liegt. Eigene Gegenprobe über F₇, F₁₃, F₁₉: nie Relationsrang 2, nie weniger als zwei Koeffizienten ≠ 0 (§1.2). |
| §2.2: Widerspruch bei Nichtkoinzidenz | **trägt mit Präzisierung** | Relativ zu T [Ü]: X_P = 0 außerhalb von Dreieck ∪ K, d_P ≤ 1 an Nicht-Ecken. Auch die reinen h_i-Punkte des Fehlerkerns müssen auf dem Dreieck liegen; das steht nur stillschweigend im Text. Punktweiser und globaler Rang fallen zusammen, weil m ≤ 11 − e (§1.3). |
| §3.1: det H ≢ 0, mindestens drei Rang-zwei-Basen | **trägt** | Die Alternative „konstanter Kern / konstantes Bild“ ist vollständig. Das konstante Bild führt über g₀ vom Grad 2 auf c = 0. P* ∉ K. Der Fall H = 0 am fünften Punkt bei vier Basen stützt sich auf V4 (24 → 6) [Ü, #2256] (§1.4). |
| §3.2: (Q3) und `b3.py` | **trägt mit Präzisierung** | (Q3) ist die Graphbedingung für den 6D-Spann der drei Basisfasern. Faktorisierung und Restgeraden habe ich in `b3.py` nachvollzogen. Nicht gesagt wird: Liegt ein Zusatzpunkt auf der verfehlten Linie L₀, dann sind alle acht Linien getroffen, und es greift Satz I. `marks5.cpp` verwirft diese Lagen über `cnt[A]` stillschweigend (§1.5). |
| §3.3: keine aktive reine Stelle | **trägt** | Stütze {R} ∪ K mit höchstens sechs Punkten. Auf Γ gilt die Unabhängigkeit aus §1.2, außerhalb Γ sind die sechs Quadrate unabhängig. Der Kern der r = 2-Abbildung ist eindimensional, die Eckquadrate verlangen zwei Dimensionen. |
| §3.4: Preisgrundlagen A, B, C | **trägt mit Präzisierung** | Die Schwelle 2 für eine nichtlokale aktive Seite L₀ ist tragend (Empfindlichkeitslauf §1.6) und im Text nur knapp begründet. Ich habe sie über den 2D-Raum U nachhergeleitet (§1.6). Die Schwellen 4/5/6/7 entsprechen der Spalte „volle H′+G-Punktrelation“ der KL-Gradtafel [Ü, #2256]. |
| §3.5: (P5) | **trägt** | Konservativ in dreifacher Hinsicht: Minimum über S, Faktor 2 bei nur drei Ecken und leere Seiten gelten als „lokal“. Die Defizitpunkte liegen nachweislich außerhalb der schon gezählten Orte (§1.7). |
| §3.5: `marks5.cpp` als Relaxation, auch bei generischen Slots | **trägt mit Präzisierung** | Jede echte Lage ist als Auswahl mit höchstens gleichem Preis enthalten (Abbildung in §1.7). Die getrennten Slots an einer generischen Ecke erzeugen nur zusätzliche Auswahlen. Der Spielraum beträgt genau 1 (20 gegen 19). |
| §3.5: Abschluss 20 > 19 | **trägt** | Die Summe aus `kproject`, Markierungen, (P5) und 3 reinen Ecken ergibt 20. Im nichtlokalisierten Zweig ergibt die Summe aus `kproject`, dem Basislauf und 5 ebenfalls 20. Die Asserts in Zeile 100 prüfen genau das. |
| §4: (ZG1), (ZG2), Pole und Residuen | **trägt** | Die Steigungsmomente zerfallen je Zweig, weil R, B₁, B₂ unabhängig sind. Ein verlängerter Zweig gibt H_i = O(t⁻³) und G_i = O(t⁻²), also ist die linke Seite gleich e_ij/t (§1.8). |
| §4: Gewichtung und Injektivitätsbedingung | **trägt mit Präzisierung** | Zusätzlich nötig ist n(B_i) ≠ 0, durch die Kartenwahl stets erreichbar. Die Bedingung „unter RD-Mindeststütze“ ist hinreichend, nicht notwendig. Sie gilt für die Spalte „nichtreine π₀-Relation“ der KL-Tafel. Das 3+2-Beispiel stimmt (§1.8). |
| §5: Abgrenzung des Offenen | **trägt mit Präzisierung** | Vollständig relativ zu den Eingängen. Ausdrücklich zu ergänzen ist, dass die Nichtbögen 4+1 und 3+2 sowie alle Stützen ab sechs Punkten offen sind und dass in char 2 der Transfer C18-8/9 bleibt (Schlusszeile). |

Einen Abschnitt, der nicht trägt, habe ich nicht gefunden.

### 1.1 RK [H]

**(RK1), (RK2).** Aus (1) folgen in der Karte P(t) = (1, t, t²) die Momente Σ t_i^j h′_i = 0 für j = 0, 1, 2 und Σ x_i = 0, also deg H ≤ m − 4 und deg G ≤ m − 2. Damit hat F_j(P(t))H − ℓ_j(P(t))G Grad ≤ 4 + (m − 4) = m und verschwindet an den m Stellen t_i (Residuen: D′(t_i)(F_j a_i − ℓ_j g_i) = 0). D ist normiert vom Grad m, also gilt (RK2) mit Konstanten c_j. Dots Umnormierung a_i = h_i/f₀(Q(t_i)), g_i = x_i ist verträglich mit der Homogenität von F (Grad 2) und ℓ (Grad 1).

**(RK3).** Schreibe f(t) = P(t)² = (t−u)(t−v)q(t) + ρ(t), mit deg q = 2 und linearem ρ. Dann ist Σ f(t_i)a_i / ((t_i−u)(t_i−v)) = Σ q(t_i)a_i + Σ ρ(t_i)a_i/((t_i−u)(t_i−v)). Der erste Summand ist 0 wegen der drei Momente. Der zweite Summand ist [f(u)Σ a_i/(t_i−u) − f(v)Σ a_i/(t_i−v)]/(u−v). Mit Σ a_i/(t_i−s) = −H(s)/D(s) ergibt das (w̃_H(v) − w̃_H(u))/(u−v). Für den G-Teil mit P(t) vom Grad 2 ist der Quotient konstant und fällt durch Σ g_i = 0 weg. Teilt man durch α, folgt (RK3). Der Grenzwert u → v ist −w̃′(u)/α. u, v ≠ t_i gilt, weil L die Menge K meidet.

**char 2.** Alle Unabhängigkeitsaussagen (drei binäre Punktquadrate, R² gegen R⊙P′, die Lagrange-Koeffizienten) gelten für Sym²(A) ⊂ A⊗A, also für symmetrische Tensoren mit dem Kreuzterm X⊗Z + Z⊗X ohne Faktor 2. So liest es auch #2256. In der Quotientenpotenz wären sie in char 2 falsch. Dot schreibt „keine Halbierung“, gemeint ist dasselbe.

### 1.2 AK, §2.1 [H/N]

**Sekante, Nichtbasispunkte R, S.** Teilt man (RK4) durch D, so gilt κ(P(t))·(H/D)(t) = ℓ_c(P(t)) mit ℓ_c = c₁ℓ₂ − c₂ℓ₁. Auf L ist κ = g_L·h_i^⊥, also g_L(R)·ψ(u) = ℓ_c(R) mit ψ = h_i^⊥(H/D). Weil P* ∉ L, ist P ↦ (ℓ₁(P) : ℓ₂(P)) auf L ein Isomorphismus auf P¹. Für R ≠ S sind c ↦ ℓ_c(R) und c ↦ ℓ_c(S) daher unabhängig. Der Teil von W_n modulo h_i liegt in ⟨R², S²⟩ ⊗ (H′/h_i) und ist für c ≠ 0 nicht null. Ein Vektor ≠ 0 in ⟨R², S²⟩ ist kein Vielfaches eines B_k², weil B_k², R², S² unabhängig sind. Also hat er mindestens zwei Basiskoeffizienten ≠ 0. Bei r = 2 ist der k-te Koeffizient λ_k(R)ℓ_c(R)/g_L(R) − λ_k(S)ℓ_c(S)/g_L(S) mit λ_k ≠ 0. Er ist eine Kombination zweier unabhängiger Funktionale mit Faktoren ≠ 0, also als Funktional ≠ 0.

**Virtueller Basispunkt, r = 2.** R = P(u) hängt nicht von c ab. Aus κ(B) = 0 und D(B) ≠ 0 folgt ℓ_c(B) = 0 für alle c ∈ F², also ℓ₁(B) = ℓ₂(B) = 0 und B = P*. Das ist unmöglich. Bei r = 2 schneidet also keine aktive echte Gerade Γ in einem Basispunkt, weder als Sekante noch als Tangente. Das ist schärfer als Dots Formulierung und wird in §3.2 benutzt.

**Tangente an Γ in einem Nichtbasispunkt R.** Dot spricht von „Wert und Ableitung entlang L“. Genauer: Ableiten von κ(P(t))·(H/D)(t) = ℓ_c(P(t)) an u gibt Dκ(R)[P′]·(H/D)(u) + κ(R)·(H/D)′(u) = ℓ_c(P′). Weil P′(u) in L liegt, ist Dκ(R)[P′] = g_L′(R)·h_i^⊥, und κ(R) = g_L(R)·h_i^⊥. Damit gilt g_L(R)·ψ′(u) = ℓ_c(P′) − g_L′(R)·ψ(u). Die Funktionale c ↦ ψ(u) und c ↦ ψ′(u) sind also unabhängig, denn ℓ_c(R) und ℓ_c(P′) sind es, weil R und P′ die Gerade L aufspannen. Der Jet 2R⊙P′·ψ + R²·ψ′ ist für c ≠ 0 nicht null. ⟨R², R⊙P′⟩ enthält kein B_k², denn der P′²-Koeffizient von B_k² ist b_k² ≠ 0. Also gibt es mindestens zwei Basiskoeffizienten ≠ 0. Bei r = 2 sind alle drei Funktionale ≠ 0 (Faktor λ_k(R) ≠ 0 vor ψ′).

**Tangente an Γ im Basispunkt B (r = 1; bei r = 2 ausgeschlossen, siehe oben).** Angenommen, ψ(u) = 0, d. h. (H/D)(u) liegt in F·h_i. Dann ist die linke Seite Dκ(B)[P′]·(H/D)(u) = g_L′(B)·h_i^⊥((H/D)(u)) = 0. Rechts steht ℓ_c(P′), und das ist ≠ 0: ℓ_c = 0 ist eine Gerade durch P* und B, L dagegen meidet P*, also enthält ℓ_c = 0 die Tangentialrichtung P′ nicht. Dieser Widerspruch zeigt ψ(u) ≠ 0. Dots Satz „andernfalls wäre die Ableitung links null …“ ist genau dieses Argument. g_L′(B) ≠ 0 gilt, weil B eine einfache Nullstelle ist. Zur Expansion von B⊙P′ in B², B₂², B₃²: Setze B_k = a_kB + b_kP′ mit b_k ≠ 0. Dann ergibt sich x₂·b₂(a₂b₃ − a₃b₂)/b₃ = 1 und x₃ = −x₂b₂²/b₃². Beide sind ≠ 0, denn a₂b₃ − a₃b₂ ≠ 0 für B₂ ≠ B₃. Der Term B²·ψ′ ändert nur den B²-Koeffizienten. Also gibt es mindestens zwei Koeffizienten ≠ 0, auch in char 2 (der Kreuzterm hat dort den Koeffizienten 1, nicht 2).

**Fall „B Basis, S Nichtbasis“ (r = 1).** ℓ_c(S) ≠ 0, sonst läge L = BS auf der P*-Geraden ℓ_c = 0. S² hat drei Koeffizienten ≠ 0, ein Vielfaches von B² löscht höchstens einen. Zwei virtuelle Basen gleichzeitig sind ausgeschlossen (beide auf ℓ_c = 0). Trägt.

[N] Eigene Gegenprobe. Sie ist unabhängig von `active_check.py`, benutzt aber dessen Faserzeilen `qrows` und `null`. Für jede echte Gerade L, jede Basis B₀ auf L und jedes Paar oder Tripel weiterer Basen außerhalb L habe ich Kegelschnitte durch diese Basen gebildet, die L in B₀ berühren, und daraus Fünferbögen mit L ∩ K = ∅. An L habe ich die gewichteten Basiskoeffizienten direkt in Punktkoordinaten ausgewertet. Ergebnis (Relationsdimension 0 / 1; Zahl der Basiskoeffizienten ≠ 0 über alle Relationen ≠ 0):

| Körper | Lagen mit Relation 0 / 1 | Relationsdim. 2 | genau 2 ≠ 0 | 3 ≠ 0 | 0 oder 1 ≠ 0 |
|---|---|---|---|---|---|
| F₇ | 2555 / 2353 | 0 | 3138 | 10980 | 0 |
| F₁₃ | 3503 / 2057 | 0 | 2568 | 22116 | 0 |
| F₁₉ | 3772 / 1964 | 0 | 2628 | 32724 | 0 |

Dieselbe Rechnung für Sekanten durch B₀ (nicht tangential) ergibt ebenfalls nie Relationsdimension 2 und nie weniger als zwei Koeffizienten ≠ 0 (F₇: 1446/6804, F₁₃: 1884/16752, F₁₉: 1998/27648). Laufzeit jeweils etwa 2 s. Die Rechnung stützt AK im tangierenden Basisfall und die Folgerung „r = 2 ⇒ kein Basispunkt auf L ∩ Γ“. Die allgemeinen Herleitungen oben ersetzt sie nicht. Die Skripte liegen nicht im Repo; sie lesen die Ordnermodule über `sys.path`.

### 1.3 AK, §2.2 [H]

Die Fehlerabbildung der Pfadkoeffizienten β ∈ F³ ist β ↦ (s·β·k̄′_P/n(P))_{P∈K}. Die Gewichte ändern den Kern nicht. Der punktweise Rang ist mindestens der globale Rang r. Wäre er größer, gäbe es eine volle projizierte Punktrelation auf K ⊂ Γ mit m < 12 − e Punkten, und das schließt §1.2 aus. Der Kern hat Dimension 3 − r. Seine Vektoren sind auf L lokalisiert, ihre projizierte Summe ist echt (≠ 0). Die Nicht-h_i-Anteile an den drei Basen von L verschwinden einzeln, die übrigen Fasern auf L sind h_i. Das erzwingt mindestens 3 − r Punkte mit h_i auf L. **Präzisierung:** Diese Punkte liegen außerhalb K, nach T [Ü] also auf dem Dreieck. Dasselbe gilt für die Basen mit Nicht-h_i-Anteil. Erst damit greift die Zählung „L trifft die Seiten in höchstens drei Punkten“. Die drei Fälle (drei Nicht-Ecken; Ecke + Nicht-Ecke; r = 2) habe ich nachgezählt, der Widerspruch steht jeweils. Bei Doppelbelegung von L₀ gilt das Argument je Stelle.

### 1.4 F5-2, §3.1 [H]

Ein Büschel sA + tB von Matrizen vom Rang ≤ 1 hat gemeinsames Bild oder gemeinsamen Kern (Standard). Bei gemeinsamem Kern sind die Relationen konstant abhängig, denn aus H ≡ 0 folgen G ≡ 0 und x = 0 auch an P*. Bei gemeinsamem Bild h_c: Die Interpolierende p von g vom Grad ≤ 4 hat Leitkoeffizient Σλ_i g_i. Aus Σλ_i t_i g_i = c₄·e₁ + c₃ folgen c₄ = c₃ = 0, also ist G = g₀f mit deg g₀ ≤ 2, also F_j h_c − ℓ_j g₀ ≡ 0 und c = 0, im Widerspruch zur Injektivität. Nullstellenzählung: Jede Nichtbasis in K ist eine Nullstelle von det H. An einem Punkt mit H(t_i) = 0 liegt eine doppelte Nullstelle, also gibt es bei drei Basen genau Rang 1 an beiden Nichtbasen. Bei vier Basen mit H = 0 am fünften Punkt haben alle vier Basen Rang 2. Die Relation sitzt dann auf den vier Basen und erfüllt die Augmentationsrang-Bedingung aus V4 (24 → 6). Das ist einer der sechs Fälle, in denen alle acht Linien getroffen sind. Die Daten in `cap5.ref` passen dazu: Über F₇ treten Profile (0,2,2,2,2) nur mit acht getroffenen Linien auf.

### 1.5 F5-2, §3.2 und §3.3 [H]

**(Q3).** Die drei Basisfasern haben Bilder B⊗h mit g_B(h) im 7D-Ziel A⊗H′ ⊕ F, Rang 6. Ein Relationsraum der Dimension ≥ 2 auf 8 Faserdimensionen zwingt beide Zusatzvektoren in diesen Spann. Der Spann ist der Graph von Φ(Σ B⊗h_B) = Σ g_B(h_B). Für P⊗h ist das G(P)·h mit linear interpoliertem G. Zusammen mit F(P)h = ℓ(P)x folgt (F − ℓ⊗G)(P)·h = 0 für ein h ≠ 0, also (Q3). In `b3.py` verschwindet Q an den Ecken (Assert). Die Koeffizienten sind richtig zugeordnet: `md(V[k])` liefert die x²y²-Terme, `pol` die x²yz-Terme. Die Faktorisierung (dx + ey)(dx + fz)/d wird bei 7 Linien über dc = ef kontrolliert, die Restlinien über Inzidenz gegen die acht Normalen. Der Faktor x = 0 (Paargerade B₁B₂) tritt nicht auf, das schadet nicht.

**Präzisierung.** Der Satz „höchstens eine verfehlte Linie“ zählt nur die Inzidenzen der Basen. Zwei echte Geraden schneiden sich stets in B ∪ D₀ (24 + 4 = 28 Paare). Ein Zusatzpunkt auf L₀ ist deshalb eine Basis (das ist die Vier-Basen-Lage) oder der Paarpunkt D₀. Dann trifft K alle acht Linien, und es gilt Satz I. `marks5.cpp` verwirft solche Profile über `cnt[A] != 0`. Das ist korrekt, sollte aber im Text stehen.

**§3.3.** Trägt wie in der Tabelle. Eine Folgerung, die Dot nicht zieht, steht in Teil 2, Punkt 1.

### 1.6 F5-2, §3.4, die Schwelle 2 der aktiven Seite [H/N]

[N] Empfindlichkeit der Relaxation (Kopien von `marks5.cpp`, je eine Stelle geändert):

| Änderung | Mindestpreis B = 8 / B = 9 | Summe mit kproject + 3 |
|---|---|---|
| keine (Original) | 9 / 8 | 20 / 20 |
| optimistische generische Ecken (Zeile 36–39) weggelassen | 9 / 8 | 20 / 20 |
| in (P5) nur ⌈Σg/2⌉ statt max(max g, ⌈Σg/2⌉) | 9 / 8 | 20 / 20 |
| Schwelle aktive Seite 1 statt 2 | 8 / 7 | **19 / 19** |
| Schwelle inaktive echte Seite 3 statt 4 | 8 / 7 | **19 / 18** |
| Schwellen nicht-echt 4/5/6 statt 5/6/7 | 8 / 8 | **19 / 20** |

Tragend sind also die drei Schwellen aus §3.4 C. Die Schwellen 4 und 5/6/7 sind die Spalte „volle H′+G-Punktrelation benötigt mindestens“ der KL-Gradtafel. Der Code bildet sie richtig ab: `nb ≥ 2` heißt spezielle Gerade (zwei gewöhnliche Basen und P*), dann 5; `nb = 1` gibt 6, sonst 7. Diese Tafel hat #2256 mit Präzisierung getragen.

[H] **Schwelle 2, nachhergeleitet.** Sei ω eine aktive echte Stelle auf L₀ mit Pfadraum G (dim 3) und Fehlerabbildung E_G: G → Φ, surjektiv auf den 2D-Fehlerraum (r = 2). Der reine L₀-Seitenraum Π (dim 3) hat dieselben Nenner n₀. Sein Fehler E_Π liegt also in Φ und hat höchstens Rang 1, denn die Ecken liegen im Kern. Sei E_Π(m) ≠ 0. Setze U = {(g, λ) : E_G(g) + λE_Π(m) = 0}. Dann gilt dim U = 4 − 2 = 2. Jedes v = g + λm hat keine projizierten Blöcke außerhalb L₀. Seine projizierte Summe ist die von g, weil m rein ist. Sie ist ≠ 0, falls (g, λ) ≠ 0: aus g = 0 folgt λE_Π(m) = 0, also λ = 0. Auf L₀ sind die Blöcke von v in Richtung h_{L₀}, denn an Nichtbasen ist die Faser h_{L₀}, und an den drei Basen verschwinden die Nicht-h-Anteile einzeln, weil die drei Basisquadrate unabhängig sind. Ein 2D-Raum solcher Vektoren mit injektiver Summenabbildung braucht mindestens zwei Punkte, denn je Punkt ist die h_{L₀}-Linie der Faser eindimensional. Ist E_Π = 0 und die Seite nichtlokal, so ist m auf L₀ eine volle Punktrelation und braucht mindestens 4 Punkte. Ist die Seite lokal, kostet sie +1 rein. Min(2, 4) = 2 ist also konservativ. Die Stellen mit Rang 2 an aktiven Basen zählt `has()` richtig als h_{L₀}-fähig. Die Schwelle trägt.

[H] Lokale Seite, +1: R₁², R₂², R₃² und die drei gemischten R_iR_j bilden eine Basis von Sym²(A). Sind die Ecken lokalisiert, spannen die lokalen reinen Räume R_i² und die Mittelvektoren der lokalen Seiten auf. Trägt.

### 1.7 F5-2, §3.5: (P5) und `marks5.cpp` [H]

**Abbildung einer echten Lage auf eine Auswahl.** Die K-Profile decken alle Lagen ab. Bei drei Basen liegt je ein Zusatzpunkt generisch auf einer der beiden Restlinien oder ist ihr D₀. Bei vier Basen liegt der fünfte Punkt generisch außerhalb, auf einer Linie oder ist ein D₀. Lagen mit einem Punkt auf L₀ entfallen nach §1.5. Die 34 Masken umfassen jede Gerade: durch zwei Marker ist die Maske exakt, sonst Singleton oder leer. Für die Markierungen einer inaktiven Linie l gibt es diese Kandidaten. Nichtkoinzident: l ∩ Seite j, also ein Marker außerhalb K oder der Slot (j, l). Koinzident: Marker auf l außerhalb K oder ein neuer Punkt 36+3l+q. Die echten Markierungen von l sind höchstens drei verschiedene Nicht-K-Punkte. Sie bilden sich injektiv auf diese Kandidaten ab, und ihre Zahl ist mindestens 3 − usable[l]. Also ist die echte Lage (eingeschränkt auf genau `need` Marken) eine zulässige Auswahl. Dazu:

- *Generische Ecke.* Geht l durch die generische Ecke zweier Nicht-L₀-Seiten, so fallen die Slots (1, l) und (2, l) zusammen. Die Relaxation hält beide getrennt. Die echte Marke geht auf einen der beiden, die unechte Doppelwahl senkt nur das Minimum. Eine zweite echte Gerade durch dieselbe generische Ecke gibt es nicht, denn zwei echte Geraden schneiden sich in einem Marker. Dieselbe Überlegung zeigt: An einer Ecke mit L₀ oder mit einer koinzidenten echten Seite liegt stets ein Marker. Die Sperre „an Nicht-Ecken nur eine Klasse“ (Zeile 56) schneidet deshalb keine echte Lage ab.
- *Slot auf einem K-Punkt.* Liegt l ∩ Seite j auf einem generischen K-Punkt, so zählt dieser schon in `usable[l]`. Der Slot ist eine zusätzliche, unechte Wahl und senkt nur das Minimum.
- *Rang-eins-Basis r1 bei vier Basen.* `rclass` durchläuft alle vier Klassen. Die Klasse, die keine der drei Linien durch r1 hat, steht für „keine Klassenrichtung“. Trägt r1 in Wirklichkeit Rang 2, so ist das die Variante 9.
- *Aktive Basen.* `rk` ist mindestens 1 (Nicht-h_{L₀}-Pflicht). Mit einer zusätzlichen h_{L₀}-Marke ist es 2, was nur an Ecken erlaubt ist. Eine Fremdklassenmarke an einer Nicht-Ecke fällt mit der Pflichtrichtung zusammen. Das ist richtig, denn Linien durch eine Basis haben drei verschiedene Klassen.

**Keine Doppelzählung.** `lower` summiert nur über Orte außerhalb K (K-Marker sind keine Kandidaten, L₀ meidet K). `kproject` geht erst in der Bilanz von Zeile 100 ein. Die Defizitpunkte aus (P5) liegen nicht unter den in `lower` gezählten Orten. Auf einer nicht-echten Seite j zählt a_j alle markierten Marker der Maske, alle Slots auf j und über die Eckklausel die einzigen anderen gezählten Orte, die auf j liegen können (generische Ecken). Dazu kommen bis zu zwei K-Punkte, mehr trägt ein Bogen auf einer Geraden nicht. Auf einer echten Seite fehlt einem in `lower` gezählten Ort ohne h_l diese Richtung. An einer Nicht-Ecke ist das wegen d ≤ 1 unmöglich, an einer Ecke ist es eine neue Dimension. Die Variante r1 ohne h_l steckt in der Variante 9. P* ist nie Marker oder Slot, ein Beitrag von P* zählt also richtig als neu. Eine neue Dimension kann höchstens zwei Defizite senken, und nur an einer Ecke. Die Schranke max(max g, ⌈Σg/2⌉) ist deshalb schwächer als nötig.

**Ergebnis.** Die Relaxation enthält jede echte Lage als Auswahl, auch bei generischen Slots, und der berechnete Preis ist höchstens der echte. Sie trägt mit drei Präzisierungen: (i) Die Profile mit einem Punkt auf L₀ entfallen nach §1.5 zu Recht, das sollte gesagt werden. (ii) Der Spielraum ist genau 1. Jede der drei Schwellen in §3.4 C ist tragend, eine Lockerung um 1 macht den Abschluss ungültig (§1.6). (iii) In `marks5.ref` stammen die Minima aus den Profilen K = 11 bzw. 43 mit Seiten (7, 0, 4) bzw. (7, 0, 3). Dort sind beide übrigen Seiten echte koinzidente Linien. Der engste Fall hängt also an der Schwelle 4 (RD+ auf echten Geraden).

### 1.8 ZG, §4 [H]

Aus (1) mit P = R + tB_i folgt R⊗Σh + B₁⊗Σ_{K₁} t h + B₂⊗Σ_{K₂} t h = 0. Weil R, B₁, B₂ unabhängig sind, folgt das Steigungsmoment je Zweig. Mit den virtuellen R-Koeffizienten verschwinden auf jedem verlängerten Zweig Σh, Σt·h und Σx, also H_i = O(t⁻³) und G_i = O(t⁻²). Die linke Seite von (ZG2) ist rational, verschwindet im Unendlichen und hat nur bei t = 0 einen Pol, mit Residuum e_ij. Die Residuen an den K-Punkten sind 0. Also gilt (ZG2), und (ZG1) folgt aus der örtlichen Gleichung bei R bzw. aus Σ = 0. Gewichtung: Mit n(R + tB_i) = n(B_i)(t − r_i) liefert die Division von (R + tB_i)² durch (t − r_i) einen linearen Quotienten, der durch die zwei Momente wegfällt. Der Zweigbeitrag ist −w_i(r_i)/n(B_i), sein Fehler e_i/(r_i)·(−1/n(B_i)) = e_i/n(R). **Präzisierung:** n(B_i) ≠ 0 wird gebraucht. Es heißt, dass L den Fernpunkt von C_i nicht trifft, und ist durch die Kartenwahl erreichbar. Das AK-Analogon trägt: Q₁ ≠ Q₂, weil L nicht durch R geht, und die Funktionale e ↦ ℓ_e(Q₁), e ↦ ℓ_e(Q₂) sind wie in §1.2 unabhängig. Injektivität: Aus e = 0 folgt, dass jeder verlängerte Zweig eine RD-Relation ist. Liegen beide Zweige unter der Spalte „nichtreine π₀-Relation“ der KL-Tafel (3/4/5/6/6), so sind beide trivial. Die Bedingung ist hinreichend. Dots Satz „Kern genau …“ ist die genaue Kennzeichnung. 3+2-Beispiel: C₁ ist keine Hesse-Gerade, also braucht sie mindestens 5 > 4 Punkte. C₂ ist nicht gewöhnlich, also braucht sie mindestens 4 > 3 Punkte. Trägt. Dass Dot hier r als punktweisen Rang nimmt, ist konsistent: Das Kernargument von §2.2 braucht nur den punktweisen Rang und die Injektivität von e auf den punktweisen Daten.

### Was vom Hesse-Zweig offen bleibt

**Offen im Hesse-Zweig (A₁₀, L = 18, K₀ ≠ 0, dim D = 1, char ≠ 3), relativ zu BH #2248, Hesse-Rest #2254 und V4/KL/ZP #2256 (in char 2 zusätzlich relativ zum Transfer C18-8/9) und sofern diese Gegenlesung trägt:** der Fünferbogen mit projiziertem Rang 1, die spannenden Fünfpunktträger, die keine Bögen sind (3+2, 4+1), und alle spannenden, nicht reinen Träger mit |K| ≥ 6 (durch EK auf höchstens sechs lokale Rang-2-Punkte beschränkt).

## Teil 2: Was sich ergibt (vermutet)

1. [V] **Der nichtlokalisierte Eckzweig in §3.4 C/§3.5 ist vermutlich leer.** Jede Ecke liegt auf mindestens einer inaktiven Seite E. Von den drei Seiten sind zwei inaktiv, und jede der drei Ecken berührt eine davon. Ist E inaktiv, so ist ihr ganzer reiner Seitenraum auf E getragen, also der Eckvektor auf {R} ∪ (K ∩ E). Das sind höchstens drei kollineare Punkte mit unabhängigen Quadraten, die Ecke wäre also stets lokalisiert. Der Zweig „+5“ würde entfallen, der Abschluss hinge nur am Hauptlauf 20. Nachzulesen: ob „inaktiv“ auch für die reinen Differenzseiten volle Stütze auf E heißt.
2. [V] **Hebel für den Rang-eins-Fünferbogen.** Bei r = 1 ist H(t) nach (RK1) ein Vektor linearer Polynome, H ≢ 0. Entweder ist die Richtung konstant, H = h·f(t). Dann tragen alle K-Punkte außer höchstens einem dieselbe H′-Richtung h, und die Kubik κ·h enthält K. Oder t ↦ [H(t)] ist ein Isomorphismus P¹ → P(H′). Dann tragen die fünf K-Punkte fünf paarweise verschiedene Richtungen, alle ≠ 0, und keine zwei Nichtbasen in K liegen auf echten Geraden derselben Klasse. Beide Zweige sollten die Markerrelaxation stark einschränken. (Anders als in §3.1 führt das konstante Bild hier nicht zu c = 0, weil nur ein f vorliegt.)
3. [V] **4 + 1 reduziert sich auf „C + P*“.** Liegen vier Punkte von K auf C und Q außerhalb, so erzwingt (1) wie in V4 §8 h_Q = 0, also x_Q = 0 für Q ≠ P*, und damit Q = P*. Die Lage 4+1 fiele dann unter „C + P* mit mehr als drei Punkten auf C“, das Dot in §5 als nicht ausgeschrieben nennt. Offen wäre dann unter den Fünfpunktträgern, die keine Bögen sind, nur 3 + 2. Dort gibt ZG den AK-Hebel in den Unterfällen, in denen C₁ keine Hesse-Gerade und C₂ nicht gewöhnlich ist, aber noch keinen Ausschluss.
