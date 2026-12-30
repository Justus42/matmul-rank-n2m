Außerhalb der Stufen, ungeprüft, kein Status.

# Normalenquotient für Ω-Referenzen, vorgeführt an (1, 1, 1) bei m = 14

Auftragsnummer: `opus-omega-normalenquotient` (Auftrag: `erkundung/char2-allgemein/auftrag-opus-omega-normalenquotient.md`). Lesestand: `main` bei e0aa30d (Merge #2209). Programme und Referenzen: `erkundung/char2-allgemein/opus-omega-normalenquotient/`.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit: ein voller Lauf von `run.sh` dauert seriell etwa 13 Minuten. Jeder einzelne Rechenblock lag unter 5 Minuten.

Kennzeichnung: **[H]** hergeleitet (hier, ohne fremde Prüfung), **[N]** nachgerechnet (Programm im Ordner), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. R₂(14) ist kein Eingang. Teil VIII (`chatgpt-f2-x-drei-acht.md`) und den Codewort-Inzidenzbericht (`opus-14-3-h6-codewort-inzidenz.md`) habe ich nicht benutzt. Kein Schluss hier hängt an ihnen.

Kurznamen: NR = `chatgpt-f2-normalen-relationspreis.md` (Normalen-Bericht), GNR = meine Gegenlesung `opus-gegenlesung-normalen-relationspreis.md`, X3-I = `chatgpt-f2-x-drei-satz.md`, X3-V = `chatgpt-f2-x-drei-fuenf.md`, AGU = `antigravity-14-3-h6-u-eins-zwei.md`, TK = `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`.

## 0. Ergebnistafel

| Nr. | Aussage | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | **Satz NΩ (lokale Schranke).** Für jede Referenzbasis aus Y- und Ω-Referenzen gilt d_n ≤ i_n. Dabei ist i_n die Zahl der Y-Referenzen mit n(P) = 1 plus die Zahl der Ω-Referenzen mit n ≠ n_R, und n_R ist die Normale der Geraden ⟨p_R, q_R⟩. Jede Y zählt viermal, jede Ω sechsmal: Σ_n i_n = 4·#Y + 6·#Ω. | [H] | breitenfrei, θ-frei; braucht nur, dass die Referenzklassen eine Basis von D = V/B bilden |
| 2 | **Spannbedingung (G) und Satz CΩ (Abschluss).** (G), C0, die Kontraktion von (L), die Hebung, die monotone Hülle (C) und die Exaktheit im stationären Fall tragen **wörtlich**. Neu ist nur die Rolle der Ω-Referenz: Unter n wirkt sie wie ein Produkt mit **n-abhängiger Nullfarbe**. Ihre zwei globalen Rechten a, b sind in **sechs** Quotienten zugleich vorgeschrieben (bei einer Y sind es vier). | [H] | wie 1 |
| 3 | **Wo die Y-Eigenschaft wirklich benutzt wird.** Nur an drei Stellen: (i) bei der Zählung i_n; (ii) in (ONE), denn dort braucht man eine Normale, die alle Referenzen tötet (bei Y + Ω gibt es sie genau dann, wenn P ∈ ⟨p_R, q_R⟩); (iii) in N0, das eine globale Nullfarbe jeder Referenz benutzt, die eine Ω nicht hat. Satz N, (G), C0, C, SLOT, (Nin) benutzen sie nicht. | [H] | §2 |
| 4 | **Satz N6Ω.** Bei (1, 1, 1), π′ = 2 (eine Y-, eine Ω-Referenz) gilt in der Normalen-Lockerung **D_N ≤ 6 ohne jede Schranke an den Kopplungskern b_N**. Alle 849 Signaturen mit D_N ∈ {7, …, 10} sind leer, an allen vier Punktlagen und allen drei Nullfarben. Die Schranke ist scharf: 588 der 798 Signaturen mit D_N = 6 haben ein Modell schon mit b_N = 0. | [N], vollständiger endlicher Test | (1, 1, 1) mit π′ = 2; unabhängig von m, θ, h |
| 5 | **Was die Schranke trägt.** Ohne Kopplung ist r_N ≤ 6 (D_N ≥ 7 erzwingt also eine Relation T ≠ 0). Lässt man die Kopplung der Ω-Rechten über ihre sechs Quotienten absichtlich fallen, bestehen bei D_N = 7 wieder 36 Signaturen. Die Ω-Kopplung ist also der neue Preis. | [N] | §4.3 |
| 6 | **Ebenenfall (Gegenstück zu NL).** Liegen der Y-Punkt und alle Aktiven in der Ebene der Ω-Referenz, so gilt D_N ≤ 4. | [N] | §4.4 |
| 7 | **Was bei (1, 1, 1), m = 14 fällt.** Jede Lage mit D_N ≥ 7 fällt, und zwar **ohne C0**, also für jedes j = dim X_in. Mit SLOT gilt in jeder Lage Σ_n d_n^in + 7v − 4s ≤ 6; bei s = v = 1 heißt das Σ d_n^in ≤ 3. Bei zwei Y-Referenzen brauchte dieselbe Schranke 6 noch b_N ≤ 2, also j ≥ m − 2. | [H] aus 4 | §5 |
| 8 | **Was bleibt.** Eine untere Schranke für Σ d_n^in auf der Inaktivseite bei u = 1 (Gegenstück zu Klein/Graph). Allein mit Lemma S fällt keine Registerzeile (§5.2). Offen bleiben außerdem ein N0-Gegenstück für Y + Ω, der Fall π′ = 3 (H5, zwei Y und eine Ω) und ein Handbeweis von N6Ω. | [H] | §5.2 |
| 9 | **Übertrag.** Die Sätze 1–3 gelten für (1, 1, 0), (2, 1, 1) und B_k. Die Zahl 6 aus Satz 4 gilt nur für eine Y- und eine Ω-Referenz. Für B_k ist gerade die b_N-Freiheit wichtig, weil dort m − j groß sein kann. | [H]/[V] | §6 |

Satz NΩ steht als Bemerkung schon in X3-V §5 („Jede Y-Referenz zählt viermal, jede Ω-Referenz sechsmal“), dort ohne Beweis und ohne Test. Neu sind hier der ausgeschriebene Beweis, die Liste der Stellen mit echter Y-Benutzung, der Abschluss mit Ω-Kopplung und die Rechnung N6Ω.

## 1. Rahmen

**[Ü]** (X3-I §1, NR §1, AGU §2, TK §1.2.) A = F₂³, X = F₂^m, E = A⊗X. Ein Produkt mit linken Werten p, q und rechten x, y hat den Pfad Π = (p⊗x, q⊗y, (p+q)⊗(x+y)). B = ⊕_c B_c ist der Spann der reinen Pfade, B^E = Σ_c B_c ist direkt, D = V/B. Die Produktbasis ist eine Paarbasis (2β Paarglieder), ergänzt um aktive Y und alle Ω. Bei 14.3, H6 gilt r = 69, β = 25, dim V = 27, π′ = 2, D ≅ F₂². Für das Tupel (u, dΩ, q) = (1, 1, 1) gilt |Ω| = 18, a_Y = 2π′ − u − dΩ − q = 1, und die Referenzbasis besteht aus einer Y-Referenz R₁ und einer Ω-Referenz R₂ (AGU §2). Nach T1 der Theta-Karte gilt θ ≤ 3.

**[Ü]** (AGU §3.1, Satz 1′; gegengelesen in `opus-gegenlesung-h6-antigravity.md`.) Für eine Ω-Referenz R = (p, q; a, b) gilt R₀ = p⊗a, R₁ = q⊗b, R₂ = (p+q)⊗(a+b) und ψ(R) = q⊗(a+b).

**Eine Ω-Referenz** ist hier ein Ω der Basis, dessen Klasse in D zur gewählten Referenzbasis gehört. Ihre linke Matrix hat Rang zwei. Die drei linken Werte p, q, p + q sind die drei Punkte der Geraden L_R = ⟨p, q⟩. Ich schreibe n_R für die eine Normale mit ker n_R = L_R.

## 2. Welche Schritte aus NR §§1–2 tragen

**[H]** Ich gehe NR §§1–2 Schritt für Schritt durch. Spalte 3 sagt, ob die Y-Eigenschaft benutzt wird.

| Schritt (NR) | Inhalt | Y-Eigenschaft benutzt? | Fassung für Ω-Referenzen |
|---|---|---|---|
| §1 Rahmen | Referenzklassen sind Basis von D | nein | unverändert |
| §1.1 Satz N, Paare → 0 | n(P) = 0 tötet links, n(P) = 1 tötet rechts in X_n | nein | unverändert |
| §1.1 Inaktive → 0 | inaktive Gerade ist L_n oder hat zwei Punkte außerhalb | nein | unverändert |
| §1.1 Erzeugung des kontrahierten Pfadbilds | höchstens i_n sichtbare Referenzen | **nur in der Zählung**: Eine Y ist sichtbar genau bei n(P) = 1 | Eine Ω ist sichtbar genau bei n ≠ n_R (§3.1) |
| §1.1 Unterschranke 2d_n | rechte Faktoren einer Rang-eins-Basis spannen X_n² | nein | unverändert |
| §1.1 (L), (G) | Labelgleichung, E = B^E + C_in + ⟨e_κ⟩ | **nur in der Schreibweise** h(t) = Σ t_i n(P_i)(u_{i0}, u_{i1}, u_{i2}) | h(t) = Σ_i t_i Π_n(R_i), Π_n der kontrahierte Pfad (§3.2) |
| §1.2 C0 | b_N ≤ m − j | nein (nur Inaktive) | unverändert |
| §2 kontrahierte (L), Hebung | (a x, b y, (a+b)(x+y)) = h(t) | nein | unverändert |
| §2 Nullfarbe der Referenz | Y hat eine feste Nullfarbe c_i, ihr kontrahierter linker Wert ist n(P)·(Muster von c_i) | **ja** | Ω hat **keine** feste Nullfarbe. Unter n ist sie die Farbe c mit ℓ_c(R) ∈ ker n und hängt von n ab (§3.2) |
| §2.1 Abschluss (C), Monotonie, Exaktheit | kleinster Fixpunkt liegt in jedem wirklichen T_w | nein | unverändert. Neu ist die Zahl der Blöcke, in denen die Referenzrechten vorgeschrieben sind: sechs statt vier |
| §2.2 GL₃-Normierung | (P₁, P₂) ∈ {(1,1), (1,2)} | ja (zwei Punkte) | Ω-Rahmen (1, 2) fest, Y-Punkt P ∈ {1, 2, 3, 4} (§4.1) |
| §2.2 N6, NL | Zahlen 6, 7, 4 | ja (Rechnung für zwei Y) | neu gerechnet: §4 |
| §3 (Nin), (SLOT) | Inaktivquotienten, Slotpreis | nein | unverändert |
| §3 (ONE) | „eine Normale, die beide Y-Punkte annulliert, existiert auch bei gleichen Punkten“ | **ja, wesentlich** | Bei Y + Ω existiert eine Normale mit i_n = 0 genau dann, wenn P ∈ L_R; sie ist dann n_R. Bei Ω + Ω genau dann, wenn beide Geraden gleich sind |
| §5 N0 | reine Nullfarbe; „alle vier lokalen Y-Rechten“ | **ja** | eine Ω hat Pfadanteile in allen drei Farben an drei Punkten; N0 überträgt sich nicht ohne neue Rechnung (§5.2) |

**[H] Ergebnis von §2.** Die Y-Eigenschaft wird nur an drei Stellen wirklich gebraucht: in der Zahl i_n, in der Existenz einer blinden Normale für (ONE) und in N0. Reine Pfade der Referenz werden nirgends benutzt. Das betrifft nur die Schreibweise von h(t). Die sichtbaren Rechten werden nur als „lokale Werte in den sichtbaren Quotienten“ benutzt.

## 3. Satz NΩ und Satz CΩ

### 3.1 Satz NΩ [H]

Seien R₁, …, R_k Referenzprodukte (Y oder Ω), deren Klassen eine Basis von D = V/B bilden. R_i habe die linken Werte (p_i, q_i). Für eine Y-Referenz am Punkt P mit Nullfarbe 0, 1, 2 ist das (0, P), (P, 0) bzw. (P, P). Für eine Ω-Referenz sind p_i, q_i verschieden und ungleich null. Setze

    i_n = #{ i : (n(p_i), n(q_i)) ≠ (0, 0) }.

Dann gilt für jede Normale n

    (NΩ)   d_n ≤ i_n,     Σ_n i_n = 4·#Y + 6·#Ω.

**Beweis.** Wie NR §1.1. Die Kontraktion mit n und die Projektion nach X_n bilden ein Produkt (p, q; x, y) auf das Produkt (n(p), n(q); x̄, ȳ) der ⟨1, 2, d_n⟩-Multiplikation ab. Der kontrahierte Pfad ist Π_n = (n(p)x̄, n(q)ȳ, n(p+q)(x̄+ȳ)). Paare und Inaktive gehen auf null, wie in NR (GNR §2.1). Für jedes übrige Basisprodukt b mit Label t gilt Π(b) + Σ t_i Π(R_i) ∈ B, also Π_n(b) = Σ t_i Π_n(R_i). Das Bild des kontrahierten Pfads liegt also im Spann der Π_n(R_i). Ist (n(p_i), n(q_i)) = (0, 0), so ist Π_n(R_i) = 0. Damit gilt dim Π_n(ℛ_n) ≤ i_n. Der Kern ist τ(X_n), also dim ℛ_n ≤ d_n + i_n. Die Unterschranke dim ℛ_n ≥ 2d_n gilt wörtlich wie in NR.

Zählung: Eine Y-Referenz am Punkt P ist genau bei n(P) = 1 sichtbar, also an vier Normalen. Eine Ω-Referenz ist unsichtbar genau dann, wenn n(p_i) = n(q_i) = 0, also wenn L_R = ker n. Das trifft nur n_R. Sie ist also an sechs Normalen sichtbar. ∎

**[H] Folgerung.** Bei (1, 1, 1), π′ = 2 gilt D_N ≤ 10 (bei zwei Y: ≤ 8).
- Liegt P auf L_R, so gilt i_{n_R} = 0. Damit ist d_{n_R} = 0, und die reinen Rechten an den vier Punkten außerhalb L_R spannen X. Die Verteilung ist i = 2 an den vier Normalen mit n(P) = 1 und i = 1 an den zwei übrigen.
- Liegt P nicht auf L_R, so hat jede Normale i_n ≥ 1, und es gibt keine blinde Normale.

### 3.2 Satz CΩ [H]

**Spannbedingung (G).** Wähle ψ wie NR §1.1. ψ ist auf τ(E) die Identität und bildet den Paarspann P_a nach B^E ab (X3-I §2). Für jedes Basisprodukt b außerhalb P_a und der Referenzen, mit Label t(b), gilt b + Σ t_i R_i ∈ Π⁻¹(B) = P_a + τ(E). Sei z ∈ E. Wegen τ(E) ⊂ ℛ gilt τ(z) = π + Σ μ_i R_i + Σ_b λ_b (b + Σ t_i(b) R_i) mit π ∈ P_a. Π modulo B ergibt Σ μ_i [R_i] = 0, also μ = 0. Anwenden von ψ liefert z ∈ B^E + ⟨e_b⟩ mit e_b = ψ(b + Σ t_i R_i). Nichts davon benutzt, dass R_i ein Y ist. Das ist der Beweis von AGU Satz 1′ ohne Sättigung. Die Inaktiven geben die Elemente von C_in, und Ξ tötet B^E und C_in wie in NR. Also gilt (G) auch hier:

    span{ Ξ(e_κ) : tatsächliche aktive Ω } = Ξ(E),   e_κ = q⊗(x+y) + Σ_i t_i ψ(R_i).

**Kontrahierte Labelgleichung.** Für einen Schlüssel κ = (p, q; t) und eine Normale n setze

    h_n(t) = Σ_i t_i Π_n(R_i),    Π_n(R_i) = (n(p_i) ā_i, n(q_i) b̄_i, n(p_i + q_i)(ā_i + b̄_i)),

mit (a_i, b_i) den globalen Rechten von R_i. Dann lautet (L) kontrahiert genau wie in NR:

    (n(p) x̄, n(q) ȳ, n(p+q)(x̄ + ȳ)) = h_n(t).

Die Hebung (x̄, ȳ) ist eindeutig, wenn (n(p), n(q)) ≠ 0 (GNR §2.3). Der Ausgabebeitrag ist n(q)(x̄ + ȳ) + Σ t_i n(q_i)(ā_i + b̄_i).

**Was neu ist.**
1. **n-abhängige Nullfarbe.** Für eine Y-Referenz ist das Muster (n(p_i), n(q_i)) bis auf den Faktor n(P) an allen Normalen gleich. Für eine Ω-Referenz durchläuft es an den sechs sichtbaren Normalen alle drei Nichtnullwerte, jeden an zwei Normalen. Beim Rahmen (1, 2) mit n_R = 4: n ∈ {1, 5} gibt (1, 0) (Nullfarbe 1), n ∈ {2, 6} gibt (0, 1) (Nullfarbe 0), n ∈ {3, 7} gibt (1, 1) (Nullfarbe 2). Die zwei Normalen mit gleichem Muster unterscheiden sich um n_R.
2. **Ω-Kopplung.** Die lokalen Werte (ā_i, b̄_i) an den sechs sichtbaren Normalen sind Projektionen **desselben** globalen Paares (a_i, b_i). Im Abschluss heißt das: Beide Vektoren müssen im gemeinsamen Rechtsraum T^⊥ fortsetzbar sein, mit Vorgabe in sechs Blöcken. Bei einer Y sind es vier.

**Abschluss.** Mit diesen zwei Änderungen ist der Abschluss wörtlich NR §2.1:
- T₀ = 0, T_next = T₀ + Σ_j M_j W(T₀)^⊥;
- monotone Abbruchtests: Blockinjektivität, Fortsetzbarkeit der Referenz- und Schlüsselrechten, voller Blockrang von W;
- Exaktheit W(T) = I(T) im stationären Fall;
- Oberraumsuche, wenn eine Schranke b_N ≤ cap verlangt ist.

Die Monotonie und die Vollständigkeit der Lockerung (GNR §2.3) benutzen keine Referenzeigenschaft. Jede wirkliche Lage besteht daher die Lockerung CΩ.

**C0 und SLOT** bleiben unverändert, denn sie sprechen nur über Inaktive und reine Pfade:

    (C0)   b_N ≤ m − j,       (SLOT)   D_N ≥ Σ_n d_n^in + 7v − 4s.

**(ONE) für Y + Ω.** Ist s = v = 1 und P ∈ L_R, so folgt wie in NR §3: Der Slotwert z liegt außerhalb X_in, denn sonst bliebe in X_{n_R} eine Richtung, gegen d_{n_R} ≤ i_{n_R} = 0. Dann gilt d_n = d_n^in + [n(P_*) = 0] und D_N = Σ d_n^in + 3. Ist P ∉ L_R, so trägt dieses Argument nicht. SLOT gibt aber auch dann D_N ≥ Σ d_n^in + 3.

## 4. Endlicher Test an (1, 1, 1), π′ = 2

### 4.1 Aufbau [H]

Bis auf GL₃ ist der Ω-Rahmen (p, q) = (1, 2) mit n_R = 4. Der Stabilisator eines geordneten Rahmens fixiert die drei Punkte 1, 2, 3 von L_R einzeln und wirkt transitiv auf die vier Punkte außerhalb. Also genügen die Y-Punkte P ∈ {1, 2, 3} (auf L_R) und P = 4 (außerhalb), jeweils mit allen drei Nullfarben c der Y. Für jede Normale wird d_n ∈ [0, i_n] gewählt. Alle lokalen Referenzrechten werden aufgezählt, bis auf GL(d_n) normiert (zulässig wie in NR §2.2, GNR §2.3). Schlüssel sind alle 126 = 42 · 3, Wiederholungen sind erlaubt. Ein Kapazitätsfilter wird nicht benutzt.

Das Programm `oq.py` ist eine **eigene, neue Umsetzung** des Abschlusses für eine beliebige Liste von Referenzen, gegeben durch ihre linken Paare. Es benutzt keinen Code aus NRs Prüferordner.

### 4.2 Ergebnis [N]

`omega111.py`, ohne Kernschranke (`ref/omega-none.txt`). Je Feld: Zahl der Signaturen / Zahl mit stationärem Modell.

| D_N | P auf L_R (P = 1, 2, 3; je 3 Nullfarben) | P außerhalb (P = 4; 3 Nullfarben) |
|---:|---|---|
| 5 | 630 / 594 | 288 / 252 |
| 6 | 549 / 423 | 249 / 165 |
| 7 | 360 / **0** | 159 / **0** |
| 8 | 171 / **0** | 72 / **0** |
| 9 | 54 / **0** | 21 / **0** |
| 10 | 9 / **0** | 3 / **0** |

**Satz N6Ω [N].** Bei einer Y- und einer Ω-Referenz gilt D_N ≤ 6 in jeder Lage, ohne Schranke an b_N. Mit Kernschranke b_N = 0 (`ref/omega-core0.txt`, Oberraumsuche mit cap 0) bestehen bei D_N = 6 dieselben 423 + 165 = 588 Signaturen. Die Schranke 6 ist also in der Lockerung scharf und wird schon ohne jede Rechtskopplung erreicht.

Zum Vergleich NR §2.2 bei zwei Y: D_N ≤ 7 allgemein, D_N ≤ 6 nur bei b_N ≤ 2 (N6). Bei Y + Ω entfällt die Bedingung an b_N.

### 4.3 Woher die Schranke kommt [N]

1. **Kopplungsfrei** (`absolute.py`, `ref/omega-absolute.txt`): Bei keiner der 849 Signaturen mit D_N ≥ 7 erreicht der Spann der lokal hebbaren Ausgaben Rang 7. Es gilt also r_N ≤ 6 wie bei zwei Y (NR §2.2). D_N ≥ 7 erzwingt daher eine Relation T ≠ 0, also b_N ≥ 1.
2. **Ohne Ω-Kopplung, absichtlich verfälscht** (`falsify.py free`, `ref/falsify-free.txt`): Jede Normale darf eigene Werte für die Ω-Rechten wählen. Dann bestehen bei D_N = 7 genau 36 Signaturen. Darunter sind (1,1,1,0,1,1,2), (1,1,1,0,2,1,1) und (1,1,2,0,1,1,1) bei P = 1. Das erste und das dritte sind die d-Tupel von NRs 18 Zeugen. Erst die Bedingung „ein globales Paar (a, b) in T^⊥“ leert D_N = 7.

[H] Der Mechanismus ist also: Rang 7 braucht eine Kopplung T ≠ 0 zwischen den Quotienten. Die Ω-Referenz ist in sechs Quotienten mit allen drei Mustern sichtbar und muss in T^⊥ fortsetzbar sein, und das verträgt keine solche Kopplung. Einen Handbeweis dafür habe ich nicht (§5.2).

### 4.4 Ebenenfall [N]

`plane.py` (`ref/omega-plane.txt`): Der Y-Punkt liegt in L_R, und die Schlüssel sind auf Rahmen in L_R beschränkt. Das ist die Lage „alle Aktiven in der Ebene der Ω-Referenz“. Ergebnis: Bei D_N = 3 bestehen 288 von 360 Signaturen, bei D_N = 4 bestehen 297 von 549, ab D_N = 5 keine. Also gilt **D_N ≤ 4**, das Gegenstück zu NL.

### 4.5 Gegenproben [N]

| Probe | Art | Ergebnis |
|---|---|---|
| `yy_check.py none` | Positivprobe: dieselbe Umsetzung mit zwei Y-Referenzen | genau NRs N6-Tafel: gleiche Punkte 36/0, 9/0; verschiedene 54/18, 9/0; dieselben zwei d-Tupel (1,1,1,0,1,1,2), (1,1,2,0,1,1,1) |
| `yy_check.py 2` | Positivprobe mit b_N ≤ 2 | 0 von 108, wie NR `ref/core2.txt` |
| `witness.py` | unabhängige Brute-Force-Rekonstruktion bei D_N = 6, ohne Abschlusscode | Vier Zeugen (P = 1 mit c = 0, 1, 2; P = 4 mit c = 0). Gemeinsamer Rechtsraum F₂⁶, globale Referenzrechten. **Alle** Paare (x, y) ∈ (F₂⁶)² wurden für jeden der 126 Schlüssel an allen Normalen geprüft: 13 bis 16 Schlüssel lösbar, Ausgaberang 6 von 6. Die Lockerung kann also bestehen. |
| `falsify.py free` | **absichtlich verfälscht**: Ω-Rechten je Normale frei | 36 Signaturen bei D_N = 7 bestehen (§4.3) |
| `falsify.py yfix` | **absichtlich verfälscht**: Ω-Referenz durch eine Y-Referenz am Punkt 1 ersetzt (falsches Sichtbarkeitsmuster) | 18 Signaturen bei D_N = 7 bestehen, wie bei NR |
| `falsify.py noblock` | Blockinjektivität weggelassen | weiterhin 0 bei D_N ≥ 7. Die Blockinjektivität trägt den Ausschluss nicht allein, die übrigen monotonen Tests genügen |

## 5. Was bei (1, 1, 1), m = 14 fällt und was bleibt

### 5.1 Was fällt [H]

Die folgenden Aussagen gelten relativ zu den übernommenen Rahmeneingängen von §1 und zur Rechnung N6Ω.

1. **Jede Lage mit D_N ≥ 7 fällt**, unabhängig von j = dim X_in, κ₀, ρ′ und θ. C0 wird dafür nicht gebraucht. Bei zwei Y-Referenzen braucht dieselbe Folgerung b_N ≤ 2, also j ≥ m − 2 (NR §6). Die Hängestelle aus GNR §3.3 („θ ≥ 2 und j ≤ 11: bei m − j ≥ 3 gibt N6 nur D_N ≤ 7“) entsteht bei (1, 1, 1) nicht.
2. **Slotform.** Mit SLOT gilt in jeder Lage

        Σ_n d_n^in + 7v − 4s ≤ 6,    v = 14 − j,  s = 25 − dim B_in^E.

   Jede Zeile eines Inaktivregisters mit Σ d_n^in + 7v − 4s ≥ 7 fällt. Bei s = v = 1 folgt Σ d_n^in ≤ 3, bei v = 2, s = 3 folgt Σ d_n^in ≤ 4. Das sind dieselben Grenzen, die NR für die Zeilen (9,0,3,I,13) und (8,0,3,I,12) aus N6 zog, jetzt ohne b_N-Bedingung.
3. **Ebenenlage.** Liegen der Y-Punkt und alle aktiven Ω in L_R, so gilt D_N ≤ 4. Bei s = v = 1 folgt dann Σ d_n^in ≤ 1.
4. **Blinde Normale.** Liegt der Y-Punkt auf L_R, so gilt d_{n_R} = 0. Die reinen Rechten an den vier Punkten außerhalb L_R spannen dann X (Satz NΩ). Bei P ∉ L_R gibt es keine solche Normale.

### 5.2 Was bleibt [H]

1. **Inaktivseite bei u = 1.** Satz N6Ω begrenzt D_N von oben. Ein Ausschluss braucht noch eine untere Schranke für Σ d_n^in, wie Klein oder Graph in NR §4. Die hängen an der Fall-I-Struktur bei u = 0 (OGL Lemma K, Punktrelation im Inaktivteil). Für u = 1 habe ich sie nicht hergeleitet. Allein mit Lemma S fällt keine Zeile. Mit Σ d_n^in ≥ 0 verlangt die Slotform 4b ≥ 7j + 9 für b = dim B_in^E. Bei j = 14, 13, 12 hieße das b ≥ 27, 25, 24, gegen b ≤ 25, f₁₃ = 24, f₁₂ = 22. Bei j ≤ 11 hieße es 4(2j − 1) ≥ 7j + 9, also j ≥ 13, ein Widerspruch. Der Gewinn liegt also in der Verbindung mit einem Inaktivpreis, nicht in N6Ω allein.
2. **N0 für Y + Ω.** NRs N0 (Σ d_n^in ≤ 1 bei s = v = 1) benutzt die globale Nullfarbe beider Referenzen und alle lokalen Y-Rechten. Die Ω-Referenz hat Pfadanteile in allen drei Farben an den drei Punkten von L_R. Ein Gegenstück braucht eine neue Volltest-Rechnung. Nicht gerechnet.
3. **π′ = 3 (H5, Tupel (1, 1, 1)).** Dort gilt a_Y = 3, dim D_Y = 2, und die Referenzbasis besteht aus zwei Y und einer Ω mit Σ i_n = 14. Satz NΩ und CΩ gelten, N6Ω nicht. Nicht gerechnet.
4. **Handbeweis von N6Ω.** Ich habe nur den Mechanismus (§4.3), keinen Beweis von Hand. [V] Ein kurzer Beweis sollte die zwei Normalen gleichen Musters (n und n + n_R) gegeneinander stellen: Dort sieht die Ω-Referenz dieselbe Nullfarbe, und der Unterschied liegt nur in der Y.
5. **Anschluss an AGUs Register.** AGUs Restregister bei u = 1 (etwa die 936 Zeilen bei θ = 2, n = 2) habe ich nicht gegen N6Ω abgeglichen. Seine Zeilen sind nach Labeltypen und Masken geführt, nicht nach (j, s, Σ d_n^in).

## 6. Übertrag (nur benannt, nicht gerechnet)

**[H] (1, 1, 0), π′ = 1.** Eine Ω-Referenz, keine Y. Satz NΩ gibt d_n ≤ 1 an den sechs Normalen n ≠ n_R und d_{n_R} = 0, also D_N ≤ 6. Eine blinde Normale gibt es immer (n_R), also trägt (ONE) wie bei Y. CΩ, C0 und SLOT tragen. Die Zahl, die ein Volltest liefern würde, kenne ich nicht.

**[H] (2, 1, 1), π′ = 2.** Zwei Ω-Referenzen, Σ i_n = 12. Bis auf GL₃ gibt es zwei Lagen: gleiche Gerade (dann gibt es eine blinde Normale, und (ONE) trägt) oder zwei Geraden mit einem gemeinsamen Punkt (dann keine blinde Normale). N0 hat kein Gegenstück, weil keine Referenz eine globale Nullfarbe hat. [V] Die Ω-Kopplung wirkt hier zweimal. Ich erwarte eine Schranke höchstens so groß wie bei Y + Ω, habe aber nichts gerechnet.

**[H] Randprofil B_k (m = 9k + 2).** Satz NΩ, CΩ, C0 und SLOT benutzen m nirgends. Sie sind breitenfrei im Sinn von §1 (e) der Landkarte. Ist das lokale Tupel (1, 1, 1) mit π′ = 2, so gilt D_N ≤ 6 wörtlich, mit den Rahmeneingängen von §1 für A = F₂³ und die Paarbasis. Für B_k wiegt die b_N-Freiheit besonders: Dort kann m − j groß sein, und C0 gibt dann keine kleine Kernschranke. [V] Ob B_k wirklich π′ = 2 mit einer Y und einer Ω hat, steht in den gelesenen Berichten nicht. Die Landkarte nennt nur das Tupel. Bei π′ = 3 gilt Punkt 3 von §5.2.

## 7. Reproduktion

Ordner `erkundung/char2-allgemein/opus-omega-normalenquotient/`, Aufruf `sh run.sh` (POSIX, Python 3, nur Standardbibliothek). Das Skript vergleicht zehn Ausgaben byteweise mit `ref/` und gibt bei Gleichheit 0 zurück. Laufzeit seriell etwa 13 Minuten (gemessen 12 min 42 s), jeder Einzelblock unter 5 Minuten.

| Datei | Inhalt |
|---|---|
| `oq.py` | Abschluss CΩ für beliebige Referenzlisten; Schalter `FALSIFY` nur für die Gegenproben |
| `omega111.py` | Haupttest (1, 1, 1), π′ = 2, mit und ohne Kernschranke |
| `absolute.py` | kopplungsfreie Rangprobe r_N |
| `plane.py` | Ebenenfall |
| `witness.py` | Brute-Force-Zeugen bei D_N = 6 |
| `yy_check.py` | Positivprobe gegen NRs N6 |
| `falsify.py` | drei verfälschte Varianten |

## 8. Gescheiterte Ansätze

Keiner im Sinn von `versuche/`. Die Formulierung trug im ersten Ansatz. Offen, aber nicht gescheitert, ist der Handbeweis von N6Ω (§5.2, Punkt 4). Deshalb lege ich keine Datei in `versuche/` an.

## 9. Offenlegung

- Gelesen: `CLAUDE.md`, der Auftrag, NR ganz, GNR ganz, NRs Prüferordner (`README.md`, `run.sh`, `glue.py`, `closure.py`, `absolut.py`, `small_tests.py`, Anfang von `normal.py`, drei Referenzdateien), die Landkarte `opus-werkzeug-transfer.md`, X3-I §§1–7, aus X3-V §5 und §9, AGU §§1–3.1, TK §§0–2 und §4.1, Kopf und Tafel von `opus-gegenlesung-h6-antigravity.md`. `PROTOKOLL.md` nur den Kopf und §§1–3 auszugsweise. `STATUS.md` und `LOG.md` nicht, der Auftrag liegt außerhalb der Stufen. Teile II, III, IV, VI und VII habe ich nicht gelesen. Kein Schluss hier hängt an ihnen.
- Abhängigkeiten: Satz NΩ und CΩ hängen nur an NR §§1–3 (gegengelesen), am Rahmen X3-I §1 und an AGU Satz 1′ (gegengelesen). Die Anwendung in §5 hängt zusätzlich am H6-Rahmen (π′ = 2, |Ω| = 18, eine Y-, eine Ω-Referenz), den ich aus AGU §2 übernehme. Laut AGU stützt er sich auf nicht gegengelesene Vorberichte (ONB, OBU, OST, H6).
- Projektgedächtnis: nichts geschrieben, nichts eingeblendet.
- Keine Fremdmodelle, keine Subagenten. Nichts hier ist geprüft. Alle Aussagen [H] und [N] sind behauptet, alle [V] vermutet.
