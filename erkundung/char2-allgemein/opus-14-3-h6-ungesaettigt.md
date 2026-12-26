Außerhalb der Stufen, ungeprüft, kein Status.

# opus-14-3-h6-ungesaettigt: Punktpreis für nicht direkte Farbhüllen, binäre Reste von H6 bei θ ≥ 2

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-ungesaettigt.md`. Rechnungen: Ordner `opus-14-3-h6-ungesaettigt/` neben dieser Datei. Gescheiterte Ansätze: `versuche/V-OH6UG-h6-ungesaettigt.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet.

Abkürzungen der Quellen:
- OTZ = `opus-14-3-h6-theta-zwei.md` (mein früherer Bericht) mit Ordner `opus-14-3-h6-theta-zwei/`,
- H6 = `chatgpt-14-3-h6.md`,
- TZB = `chatgpt-14-3-theta-zwei-binaer.md` (Satz L, L1, K-Schnitt, B′),
- H4N = `chatgpt-14-3-h4-nichtbinaer.md` ((D1), (D2), aktiver und inaktiver Lift),
- NOR = `opus-14-3-normalen.md` §§1–2 (Normalenrang zwölf, (N), B′).

---

## 0. Ergebnis in Kürze

Der neue Punktpreis **B″** braucht keine Direktheit der Farbhüllen (§2). Er ersetzt B′ durch

    |Ω| ≤ 2(u_c + s_c) + E_c(N) + d     für jede Farbe c.

Dabei ist N der Kern der Summenabbildung U₀ ⊕ U₁ ⊕ U₂ → S ⊗ M, dim N = ε = Σu_c − 24 = 3 + θ − Σκ_c. E_c(N) zählt, wie stark N die sieben Bildräume der Geradenfamilien in Farbe c trifft, und d ist der Injektivitätsdefekt aus TZB. Bei ε = 0 ist das B′. Für ε ≤ 4 ist das Maximum von E(N) exakt tabelliert, für ε = 5 gibt es eine Zählschranke, ab ε = 6 keine Schranke.

Eingebaut in die Suche aus OTZ ergibt das für die 321 binären Restzeilen:

| Tupel | θ | Labeltyp δ | Y-Lage | Restzeilen OTZ | Rest jetzt | Klasse des Rests |
|---|---:|---|---|---:|---:|---|
| (0,1,1) | 2 | (0,2,2) | gleiche Nullfarbe | 27 | **0** | – |
| (0,1,1) | 2 | (1,1,2) | verschiedene Nullfarben | 36 | **0** | – |
| (1,1,1) | 2 | (0,2,2) | eine Y | 27 | **0** | – |
| (1,1,1) | 2 | (1,1,2) | eine Y | 24 | **0** | – |
| (2,1,1) | 2 | (1,1,2) | keine Y | 36 | **0** | – |
| (1,1,1) | 3 | (1,2,2) | eine Y | 54 | 6 | nur (R1′), dim D_c = 13 |
| (2,1,1) | 3 | (1,2,2) | keine Y | 108 | 18 | nur (R1′), dim D_c = 13 |
| (2,1,1) | 4 | (2,2,2) | keine Y | 9 | 9 (nicht neu gerechnet) | (R1′) laut OTZ |

**[N, unter den Eingängen von §1]** (`run.sh`.) Damit gilt im binären Teil:
- **θ = 2:** alle binären Restzeilen ausgeschlossen, in beiden dort vorkommenden Klassen (R1) und (R1′). Zusammen mit OTZ §4.1 ist der binäre Teil von H6 bei θ = 2 ausgeschlossen.
- **θ = 3:** (R0) und (R1) ausgeschlossen. Es bleiben 24 Zeilen, und keine davon überlebt ohne eine volle reine Relation in einer Farbe mit dim D_c = 13 (Modus 3). Alle 24 haben β = (7,7,11) bis auf Farben, die 11-Farbe mit (w,t) = (9,1) und dim D_c = 13.
- **θ = 4:** nicht entschieden; die neun Zeilen bleiben (§4.3).

**[N, bedingt durch [V]]** Unter der starken Form meiner Vermutung zu (R1′) (eine volle reine Relation schließt auch bei dim D_c = 13, 14 jeden Labelvergleich in dieser Farbe aus) fallen alle 24 Zeilen bei θ = 3 (§5.2). Für θ = 4 gibt es auch unter dieser Vermutung kein Ergebnis: Der Lauf endete an der Zeitgrenze (§5.2).

Der nichtbinäre Teil ist nicht Gegenstand dieses Auftrags.

---

## 1. Rahmen und Eingänge

**[Ü]** (OTZ §§1–3, H6 §1, §7, TZB §§1–3.) Binärer Zweig: ℰ: X → A ⊗ M binär und surjektiv, A = F₂³, M = F₂⁴, K = ker ℰ, dim K = 2. S ist der Spann der sieben p², dim S = 6, mit der einzigen Relation Σ_p p² = 0. U_c = (id ⊗ ℰ)(D_c) = Σ_p p² ⊗ M_{c,p} ⊂ S ⊗ M. Weiter u_c = dim U_c = dim D_c − κ_c, s_c = dim ⋂_p M_{c,p}, u_c + s_c = Σ_p dim M_{c,p}, 12 ≤ 2u_c − 9s_c. Es gilt ΣU_c = S ⊗ M, Σ dim D_c = 27 + θ, Σκ_c ≤ 3 + θ. Jede Ω hat eine gemeinsame Rechte α ∈ M. Eine Ω mit linker Matrix (p,q) hat in Farbe 0 den Punkt p, in Farbe 1 den Punkt q und in Farbe 2 den Punkt p + q.

**[Ü]** (TZB §3, Endschluss.) B′: Sind die drei U_c direkt, so ist für jeden Punkt p die Abbildung F_p: ⊕_q Z_{p,q} → p^⊥ ⊗ M_{0,p} injektiv. Z_{p,q} ist der Spann der α-Werte bei (p,q). Daraus folgt |Ω| ≤ 2 min_c (u_c + s_c), falls α an jeder festen linken Matrix injektiv ist.

**[Ü]** Die Suche über Labelmasken mit Satz L, L1, K-Schnitt und den Modi für reine Relationen ist die aus OTZ §3.3 (`src/core.hpp`, `src/search.cpp`, `src/gen.py`). Sie ist dort aus TZB übernommen. Die Zeilen aus `gen.py` sind notwendige Datensätze, keine Konfigurationen.

**[Ü]** (Auftrag.) (IH₁₄) und die 14.3-Berichte sind Eingang. R₂(14) ist kein Eingang und wird nicht benutzt.

---

## 2. Der Punktpreis B″

### 2.1 Bezeichnungen

**[H]** Setze N = ker(U₀ ⊕ U₁ ⊕ U₂ → S ⊗ M). Wegen ΣU_c = S ⊗ M ist

    ε := dim N = Σu_c − 24 = 3 + θ − Σκ_c.

Direktheit ist ε = 0. N liegt in Z ⊗ M mit Z = {(z₀,z₁,z₂) ∈ S³ : z₀ + z₁ + z₂ = 0}, dim Z = 12.

Fixiere eine Farbe c und nenne die beiden anderen d und e, in der Reihenfolge, in der eine Ω mit Punkt r in Farbe c die Punkte s und r + s in d und e hat. Für jeden Punkt r sei Im_r^{(c)} ⊂ Z das Bild der Familien (a_s)_{s ≠ r} in F₂ mit a_s + a_{r+s} = k konstant über die drei Geraden durch r, unter

    (a_s) ↦ (r² k, Σ_s s² a_s, Σ_s (r+s)² a_s)        (Komponenten c, d, e).

**[N]** (`src/types.py`, `src/evtab.cpp`.) Jedes Im_r^{(c)} hat Dimension vier. Die Familien bilden einen Raum der Dimension vier (drei Geradenpaare und die Konstante), und die Abbildung ist injektiv.

### 2.2 Satz B″

**Satz B″ [H].** Im binären Zweig gilt für jede Farbe c

    |Ω| ≤ 2(u_c + s_c) + E_c(N) + d,    E_c(N) := Σ_r dim(N ∩ (Im_r^{(c)} ⊗ M)).

Dabei ist d ≤ Σ_{(p,q)} dim W_{p,q} der Injektivitätsdefekt aus §2.6. Direktheit der Farbhüllen wird nicht vorausgesetzt.

**Beweis [H].** Es genügt c = 0. An einer festen linken Matrix ist die Zahl der Ω höchstens dim Z_{p,q} plus die Dimension des Kerns von α auf dem Spann dieser Ω-Produkte. Der zweite Summand wird in §2.6 durch d beschränkt. Es bleibt Σ_{p,q} dim Z_{p,q} = Σ_p dim ⊕_q Z_{p,q}.

Fixiere p. Wie in TZB bildet F_p die Familie (α_q)_q mit α_q ∈ Z_{p,q} ⊂ M_{0,p} auf Σ_q n(p,q) ⊗ α_q ∈ p^⊥ ⊗ M_{0,p} ab. Es gilt dim(p^⊥ ⊗ M_{0,p}) = 2 dim M_{0,p}. Also

    dim ⊕_q Z_{p,q} ≤ 2 dim M_{0,p} + dim ker F_p.

Summiert über p ergibt der erste Teil 2(u₀ + s₀).

Ein Element (α_q) von ker F_p erfüllt Σ_q n(p,q) ⊗ α_q = 0. Die Normale n(p,q) hängt nur von der Geraden {p, q, p+q} ab, also n(p,q) = n(p,p+q). Die drei Geraden durch p haben als Normalen die drei Elemente ≠ 0 von p^⊥; je zwei sind eine Basis, und ihre Summe ist null. Mit β_L = α_q + α_{p+q} für die Gerade L ist die Bedingung Σ_L n_L ⊗ β_L = 0, also β₁ = β₂ = β₃. Der Kern besteht deshalb genau aus den Familien mit α_q + α_{p+q} = k ∈ M konstant über die drei Geraden durch p. Mit der Fano-Identität p² + q² + (p+q)² = 0 in S (wie in TZB) liegt

    ν(α) := (p² ⊗ k, Σ_q q² ⊗ α_q, Σ_q (p+q)² ⊗ α_q)

in U₀ ⊕ U₁ ⊕ U₂: α_q ∈ M_{1,q} und α_q ∈ M_{2,p+q}, weil α_q Rechte einer Ω an diesen Farbpunkten ist, und k ∈ M_{0,p}. Die Summe der drei Komponenten ist Σ_q (p² + q² + (p+q)²) ⊗ α_q = 0. Also ν(α) ∈ N. Nach Konstruktion ist ν(α) ∈ Im_p^{(0)} ⊗ M.

ν ist injektiv: Aus ν(α) = 0 folgt Σ_q q² ⊗ α_q = 0 über sechs Punkte q ≠ p. Die einzige Relation unter den sieben Quadraten braucht alle sieben, also α_q = 0 (das ist der Schluss aus TZB). Daher dim ker F_p ≤ dim(N ∩ Im_p^{(0)} ⊗ M), und die Summe über p ist E₀(N). ∎

**[H]** Bei ε = 0 ist N = 0 und B″ wird zu B′. Die Schranke gilt für jede Farbe, also |Ω| ≤ min_c(2(u_c + s_c) + E_c(N)) + d. Im Programm wird s_c durch floor((2u_c − 12)/9) nach oben ersetzt (`smax`, aus TZB übernommen).

### 2.3 Gestalt der Inzidenzen

**[N]** (`src/lines.py`, `ref/lines.txt`.) Für ein Element X ∈ S ist die Menge der Punkte r, für die X im Geradenpaarraum P_r = Spann{s² + t² : {s,t} Gerade durch r} liegt, leer, ein Punkt oder eine volle Gerade. dim P_r = 3. Zwei verschiedene P_r, P_t haben genau ein gemeinsames Element ≠ 0.

**[N]** (`src/types.py`, `ref/types.txt`.) Für jedes z ≠ 0 in Z sei R_c(z) = {r : z ∈ Im_r^{(c)}}. Dann gilt:
- Ist z_c = 0, so ist R_d(z) = R_e(z) = ∅ und |R_c(z)| ∈ {0, 1, 3}.
- Hat z keine Nullkomponente, so liegt z in höchstens einem Im_r^{(c)} über alle c und r zusammen.

**[H]** Dasselbe gilt für M-wertige n ∈ N ⊂ Z ⊗ M. n liegt genau dann in Im_r^{(c)} ⊗ M, wenn jede Koordinate von n (in einer Basis von M) in Im_r^{(c)} liegt. Also ist R_c(n) der Schnitt der R_c der nichtverschwindenden Koordinaten. Jedes n ≠ 0 trifft deshalb die Bildräume nur einer Farbe. Ist n_c = 0, so trifft es höchstens drei Punkte (eine Gerade) der Farbe c, sonst höchstens einen Punkt.

### 2.4 Exakte Inzidenztafeln für ε ≤ 4

**[H] Reduktion auf Skalare.** Sei M = M′ ⊕ F₂ m. Projektion auf die letzte Koordinate gibt die exakte Folge 0 → N′ → N → N″ → 0 mit N′ = N ∩ (Z ⊗ M′) und skalarem N″ ⊂ Z. Für jedes r ist N ∩ (Im_r ⊗ M) → N″ ∩ Im_r mit Kern N′ ∩ (Im_r ⊗ M′). Also gilt komponentenweise E(N) ≤ E(N′) + E(N″) mit dim N′ + dim N″ = ε. Viermal angewandt ist E(N) höchstens eine Summe von höchstens vier skalaren Vektoren E(N_i), N_i ⊂ Z, Σ dim N_i = ε.

**[H] Skalare Tafel.** Für skalares N ⊂ Z ist N ∩ Im_r im Spann der Sonderelemente von N enthalten (Elemente in irgendeinem Im_r). Also E(N) = E(N_s) mit N_s = Spann der Sonderelemente, dim N_s ≤ dim N. Es genügt, alle Teilräume aufzuzählen, die von Sonderelementen aufgespannt werden.

**[N]** (`src/evtab.cpp`, Ausgabe `ref/evtab.txt`, daraus `src/ev.hpp` mit `src/mkev.py`.) Z hat 273 Sonderelemente ≠ 0. Die Pareto-maximalen Vektoren (E₀, E₁, E₂), M-wertig:

| ε | Pareto-maximale E(N) (bis auf Farben) |
|---:|---|
| 1 | (3,0,0) |
| 2 | (8,0,0), (4,1,0), (3,3,3) |
| 3 | (14,0,0), (9,1,0), (8,3,3), (4,4,4) |
| 4 | (17,0,0), (15,1,0), (14,3,3), (9,4,4), (8,8,8) |

Die Programmtafel enthält alle Permutationen. Bei ε = 4 ist (17,0,0) eine Summe aus skalaren Teilen (14 + 3); bei ε ≤ 3 stimmt die M-wertige Tafel mit der skalaren überein. Der Preis ist dann

    B(ε) = max_{E ∈ Tafel(ε)} min_c (2(u_c + s_c) + E_c).

### 2.5 Zählschranke für ε = 5

**[H]** Sei g_c = dim{n ∈ N : n_c = 0}. Zwei dieser Räume schneiden sich trivial (n_c = n_d = 0 erzwingt n = 0), also g_c + g_d ≤ ε. Nach §2.3 trägt jedes n ≠ 0 mit n_c = 0 höchstens drei Inzidenzen in Farbe c, jedes andere n ≠ 0 höchstens eine in einer Farbe. Mit z_c = 2^{g_c} − 1 und f_c Inzidenzen freier Elemente in Farbe c (Σ_c z_c + Σ_c f_c ≤ 2^ε − 1) gilt

    Σ_r (2^{k_r} − 1) ≤ 3z_c + f_c,   k_r = dim(N ∩ Im_r^{(c)} ⊗ M) ≤ ε,

also E_c ≤ g(3z_c + f_c, ε), mit g(T, k) = max Σ k_r unter Σ(2^{k_r} − 1) ≤ T, k_r ≤ k. Zweite Schranke: Teile k_r = a_r + b_r, a_r der Anteil in {n_c = 0}. b_r ist die Dimension der c-Komponente, also eines Teilraums von r² ⊗ M. Die sieben r² ⊗ M haben als Summenkern nur die Diagonale. Bei ε − g_c ≤ 5 sind daher höchstens sechs b_r ≠ 0 und ihre Summe ist direkt: Σb_r ≤ min(ε − g_c, f_c). Das gibt E_c ≤ g(3z_c, g_c) + min(ε − g_c, f_c). Das Programm (`boundB2raw`) nimmt das Minimum beider Schranken und maximiert über alle zulässigen (g_c) und (f_c). Bei ε ≥ 6 gibt es keine Schranke (Wert 1000).

**[H]** `boundB2` nimmt schließlich das Maximum der Rohschranke über alle ε′ ≤ ε. Das ist größer als eine gültige Schranke, also gültig, und monoton in ε und in jedem u_c; §2.6 braucht die Monotonie. **[N]** (Entwicklungstest, nicht in `run.sh`.) Für alle u_c ∈ {6, …, 16} und ε ≤ 5 stimmt das Maximum mit der Rohschranke überein. Die Hülle ändert also im benutzten Bereich nichts.

### 2.6 Injektivitätsdefekt und Kernvervollständigung

**[Ü]** (TZB §3, Variante von Kriterium (I).) Ein Kern von α an der linken Matrix (p,q) ergibt einen K-Ω-Vektor (x,y) ∈ K² ∖ 0 mit (p ⊗ x, q ⊗ y, (p+q) ⊗ (x+y)) in den K-Anteilen E_c der drei Farben und mit Labeltripel in D.

**[H]** Die Menge W_{p,q} dieser (x,y) zusammen mit 0 ist ein Teilraum, denn der Kern von α an (p,q) ist einer und die Zuordnung ist linear. Die Produkte an derselben linken Matrix haben unabhängige Rechte, also ist die Zuordnung injektiv. Damit ist der Defekt an (p,q) höchstens dim W_{p,q}, und d ≤ Σ dim W_{p,q}. Das Programm (`wdim`) berechnet die Summe aus den aufgezählten K-Graphen und prüft, dass jede Anzahl der Form 2^k − 1 ist.

**[H]** Die tatsächlichen K-Anteile E_c ⊂ D_c ∩ A ⊗ K sind unbekannt. Bekannt sind nur die unteren K-Graphen F_c ⊂ E_c der Suche. Das Programm zählt deshalb alle Erweiterungen von F_c innerhalb der Kappen κ_c ≤ dim D_c − 6 auf, bei einer Farbe mit voller reiner Relation (OTZ, Modi 1 und 3) oder mit vollem Labelvergleich (u_c ≥ 11, H6 §2) κ_c ≤ dim D_c − 11. Mit κ_c = dim E_c und ε = 3 + θ − Σκ_c prüft es die K-Schnitt-Bedingungen aus TZB (reine Spanne direkt, dim V_K⁰ ≤ 3, Geradenbedingungen) und dann B″ + d ≥ |Ω|. Ein Zeuge wird nur angenommen, wenn eine Erweiterung besteht.

**[H] Rang-eins-Erweiterungen genügen.** Sei E eine Erweiterung, die besteht, und E′ = F + Spann der Rang-eins-Elemente von E. Dann ist E′ ⊂ E. Die K-Schnitt-Bedingungen vererben sich auf Teilräume. W_{p,q} hängt nur von den Rang-eins-Elementen und ihren Labeln ab, also ist der Defekt gleich. κ′ ≤ κ gibt u′ ≥ u und ε′ ≥ ε. Die Schranke `boundB2` wächst in u_c und in ε (§2.5). Also besteht auch E′. Es genügt, Erweiterungen durch Rang-eins-Tensoren p ⊗ k aufzuzählen.

**[H]** Zum Beschneiden benutzt das Programm d ≤ 2^{min(3, v₀+e)} − 1. Dabei ist v₀ die Dimension von V_K⁰ des unteren Graphen und e die Zahl der Zusatzdimensionen. Die von null verschiedenen K-Ω-Vektoren liegen injektiv in V_K⁰, und dim V_K⁰ ≤ 3 (f₂ aus TZB).

---

## 3. Einbau und Kontrollen

**[N]** In `src/core.hpp` ändert sich gegenüber OTZ der Abschluss von `joint`; dazu kommen die neuen Funktionen für B″ (`boundB2`, `wdim`, `kcutok`, `b2feasible`). Früher wurde ein ungesättigter Zeuge ohne weiteren Test angenommen. Jetzt läuft jeder Zeuge, ob gesättigt oder nicht, durch `b2feasible` (§2.6). Die neue Annahmebedingung ist also schärfer als die alte. Jede in OTZ ausgeschlossene Zeile bleibt ausgeschlossen. Deshalb werden nur die 321 Restzeilen von OTZ neu gerechnet. Die neun Zeilen mit θ = 4 werden nicht neu gerechnet: Die Erweiterungen bis ε = 7 dauern dort länger als ein Rechenblock.

**[N]** `run.sh` (POSIX, zwei Prozesse, mit `taskset -c 0,1` gemessen) prüft:
1. Die Zeilen aus `gen.py` sind gleich denen aus OTZ (Hash).
2. Überlebendenliste, Register und Ergebnis-Hash gleich der Referenz; kein Überlebender bei θ = 2.
3. Die skalaren Inzidenztafeln werden neu berechnet und mit `ref/evtab.txt` verglichen, der Kopf `ev.hpp` daraus neu erzeugt und verglichen.
4. Geradenfakten und Elementtypen (§2.3) gleich der Referenz.
5. **Absichtlich verfälschte Gegenprobe:** Behauptet wird „die Zeilen θ = 2, u = 0 aus OTZ fallen auch ohne B″“. Gerechnet wird mit der alten Annahme ungesättigter Zeugen (`b2mode 1`). Die Behauptung ist genau dann falsch, wenn Überlebende auftreten. Die Kontrolle besteht nur, wenn sie auftreten.

Rückgabe 0 nur bei allen Kontrollen. Die Wandzeit steht am Ende der Ausgabe (§7).

---

## 4. Ergebnisse je Klasse und Labeltyp

### 4.1 θ = 2

**[N]** Alle 150 Restzeilen von OTZ bei θ = 2 sind ausgeschlossen: (0,1,1) mit δ = (0,2,2) und (1,1,2), (1,1,1) mit δ = (0,2,2) und (1,1,2), (2,1,1) mit δ = (1,1,2). Das betrifft alle drei Klassen: (R1) und (R1′) waren bei θ = 2 die einzigen. Mit OTZ §4.1 ist der **binäre Teil von H6 bei θ = 2 ausgeschlossen**, unter den Eingängen von §1.

**[H]** Beispiel, OTZ Zeile 160 (R1), u = 0, |Ω| = 17, dim D = (9,9,11), Zeuge mit Σκ = 4 < 5. Mit κ = (2,2,0) ist u = (7,7,11), ε = 1, s = (0,0,0) (smax(11) = 1, also 2(u+s) ≤ 24). Die Tafel bei ε = 1 trifft nur eine Farbe mit drei Inzidenzen: min(14 + 3, 14, 24) = 14 < 17 und min(14, 14 + 3, 24) = 14 < 17. Trifft sie die große Farbe, so ist min(14, 14, 27) = 14. In dieser Kernlage müsste der Defekt d also mindestens 3 sein. Dass keine Kernlage und keine Erweiterung besteht, ist das Ergebnis der Suche **[N]**, nicht dieser Handrechnung.

### 4.2 θ = 3

**[N]** Von 162 Restzeilen bleiben 24 (6 bei (1,1,1), 18 bei (2,1,1), δ = (1,2,2)). Die Suche probiert die Varianten in der Reihenfolge ρ = 0, dann eine volle reine Relation je Farbe (Modus 1 bei dim D_c ≤ 12, Modus 3 bei dim D_c = 13, 14), dann ρ = 2. Für keine der 24 Zeilen besteht die Variante ρ = 0 oder Modus 1. Alle 24 überleben im Modus 3 der Farbe mit dim D_c = 13. Alle 24 waren in OTZ Zeilen der Klasse (R0) (dort zuerst über ρ = 0 angenommen). Die Zeilen, die in OTZ über (R1) oder (R1′) überlebten, sind ausgeschlossen.

**Restregister θ = 3 [N]** (`ref/survivors.txt`, `ref/register.txt`). Die Labelorte (p,q;Klasse) des Zeugen stehen in `ref/survivors.txt`.

| Zeilen | u | δ | β | (w,t) | dim D | Modus-3-Farbe | N_act |
|---|---:|---|---|---|---|---:|---:|
| 15207, 16562 | 1 | (2,2,1) | (7,11,7), (11,7,7) | 11-Farbe (9,1), sonst (7,1) | 13 / 9 / 8 | 11-Farbe | 4 |
| 17630, 19650 | 1 | (2,1,2) | (7,7,11), (11,7,7) | wie oben | 13 / 9 / 8 | 11-Farbe | 4 |
| 22728, 23033 | 1 | (1,2,2) | (7,7,11), (7,11,7) | wie oben | 13 / 9 / 8 | 11-Farbe | 4 |
| 38568, 39533, 40373, 41328, 42178, 43123 | 2 | (2,2,1) | (7,11,7) bzw. (11,7,7) | wie oben | 13 / 9 / 8 | 11-Farbe | 5 |
| 43824, 45284, 46417, 47867, 49010, 50450 | 2 | (2,1,2) | (7,7,11) bzw. (11,7,7) | wie oben | 13 / 9 / 8 | 11-Farbe | 5 |
| 51775, 52080, 55156, 55451, 58537, 58822 | 2 | (1,2,2) | (7,7,11) bzw. (7,11,7) | wie oben | 13 / 9 / 8 | 11-Farbe | 5 |

„13 / 9 / 8“: dim D_c = 13 in der 11-Farbe, 9 in der Farbe mit δ = 2 neben ihr, 8 in der Farbe mit δ = 1 (bei (2,2,1) usw. entsprechend; genaue Werte in `ref/survivors.txt`).

**Genaue Stelle [N]** (mit `B2DEBUG` auf Zeile 15207 während der Entwicklung, nicht in `run.sh`). Die Erweiterungen, die während der Suche B″ bestehen, haben kleine Kernsumme: κ = (3,0,0) mit ε = 3 und Preis 19 ≥ |Ω| = 18 (Tafelvektor (8,3,3) in den Farben (9, 13, 8)), κ = (2,0,0) mit ε = 4 und Preis 22 (Tafel (8,8,8)), κ = (0,0,0) mit ε = 6 ohne Schranke. Die Modus-3-Farbe trägt dabei keinen Kern.

**[H]** Gemeinsame Hängestelle: Die Zeugen sind fast kernlos, ε ≥ 3. Ein Element von N an einer Geraden bringt drei Inzidenzen in einer Farbe. Bei der Farbe mit kleinem u₀ = 6 (dim D = 9, κ = 3) reichen acht Inzidenzen, um den Preis 2u₀ = 12 auf 20 zu heben. Ohne eine obere Schranke für ε aus anderer Quelle oder eine Aussage über die Modus-3-Farbe geht es hier nicht weiter (§5).

### 4.3 θ = 4

**[Ü]** (OTZ §4.2.) (2,1,1), δ = (2,2,2), keine Y: 9 Zeilen, alle (R1′), Zeuge mit Σκ = 4 bei Budget 7.

**[N, nicht in `run.sh`]** Mit der Zählschranke aus §2.5 allein (ohne die Tafeln aus §2.4, Entwicklungsstand) überlebten alle neun. Mit den Tafeln liefen die Erweiterungen pro Zeile länger als 15 Minuten, und ich habe abgebrochen. Die neun Zeilen bleiben im Restregister: 31159, 31250, 31341, 32764, 32845, 32926, 37214, 37245, 37276 (β = (7,7,11) bis auf Farben, dim D = (9,9,13) bis auf Farben).

### 4.4 Zusammenfassung des Restregisters

Binär bleiben **33 Zeilen**: 24 bei θ = 3, 9 bei θ = 4. Jede liegt in der Klasse (R1′): eine volle reine Relation in der Farbe mit β_c = 11, w_c = 9, dim D_c = 13. Bei θ = 3 ist nachgerechnet, dass keine Zeile ohne diese Relation überlebt. Bei θ = 4 ist das aus OTZ übernommen (dort zuerst über Modus 3 angenommen).

---

## 5. Was von den übrigen Werkzeugen trägt

### 5.1 Dots Werkzeuge

**[Ü]** Satz L, L1 und der K-Schnitt (TZB) gehen unverändert über die Suche aus OTZ ein. Der affine Preis L1 kommt dort in den lokalen Modellen vor (κ-Kosten billiger Vergleiche).

**[Ü]** (H4N.) (D1)/(D2) und der aktive/inaktive Lift gehören zum nichtbinären Zweig (Keilrang r_σ ≥ 1). Sie arbeiten mit Normalenrang-Abzählungen in den Punktblöcken W_{c,p}.

**[H]** Ich habe sie nicht eingebaut. Der Auftrag schließt den nichtbinären Teil aus, und im binären Zweig gibt es keinen Keil.

**[V]** Im binären Zweig steckt die entsprechende Information wohl schon in B″: Die Ω-Rechten, die ein Punktblock nicht injektiv trägt, sind genau die Elemente von ker F_p, und B″ zählt deren Bild in N. Einen zusätzlichen Gewinn aus (D1)/(D2) sehe ich dort nicht.

**[H]** Der einseitige Fünf-Richtungen-Satz (H6 §3) braucht (Q)-Gleichheit in der kleinen Farbe und die Blockstruktur (S1). In den Zeugen der 24 Zeilen ist die Modus-3-Farbe groß (dim D = 13). Ob die kleinen Farben dort (Q)-gesättigt sind, habe ich nicht geprüft. Nicht durchgeführt.

### 5.2 Bedingter Lauf zur Vermutung über (R1′)

**[V]** (OTZ §4.2, nach H6 §2.) Starke Form: Eine volle reine Relation in einer Farbe mit dim D_c ∈ {13, 14} schließt in dieser Farbe jeden Labelvergleich aus, wie bei dim D_c ≤ 12. Schwache Form: Labelvergleiche kosten dort κ_c ≥ 2 zusätzlich.

**[N, bedingt]** (Umgebungsvariable `R1STRICT` in `src/search.cpp`; nicht in `run.sh`.) Behandelt man dim D_c = 13, 14 wie Modus 1 (starke Form), so sind **alle 24 Zeilen bei θ = 3 ausgeschlossen** (zwei Prozesse, etwa eine Minute). Für die neun Zeilen bei θ = 4 unter derselben Annahme lief die Suche 25 Minuten auf zwei Kernen und lieferte für keine Zeile ein Ergebnis. Ich habe sie an der Zeitgrenze abgebrochen; θ = 4 bleibt auch bedingt offen.

**[H]** Die starke Form ist nicht hergeleitet. H6 §2 begründet sie für dim D_c ≤ 12 über u_c > 12 bei zwei vollen Richtungen und κ ≥ 2 bei billigen Vergleichen. Bei dim D_c = 13 fällt das erste Argument weg: u_c = 13 lässt S ⊗ ⟨a, a′⟩ (Dimension 12) plus eine weitere Dimension zu. Die schwache Form habe ich nicht als Modell eingebaut.

---

## 6. Abbruchregel

**[H]** Klassen bei θ = 3 und θ = 4, Rest (R1′): drei Ansätze ohne vollen Ausschluss.
1. Grobe Schranke E_c ≤ ε + 6γ_c.
2. Zählschranke über die Elementtypen (§2.5).
3. Exakte Tafeln bis ε = 4 mit Rang-eins-Reduktion (§2.4, §2.6).

Jeder Ansatz hat Zeilen ausgeschlossen, aber die (R1′)-Zeilen nicht. Hängestelle: §4.2. Abgelegt in `versuche/V-OH6UG-h6-ungesaettigt.md`.

---

## 7. Reproduktion

    sh opus-14-3-h6-ungesaettigt/run.sh

**[N]** Kontrolllauf auf dem endgültigen Stand, zwei Kerne über `taskset -c 0,1`: Rückgabe 0, alle Kontrollen „OK“, Wandzeit 753 Sekunden. Die verfälschte Gegenprobe meldet 63 von 63 Überlebenden ohne B″. Der Lauf erzeugt nur Dateien unter `build/` (nicht eingecheckt).

---

## 8. Gelesen, Offenlegung, Verbrauch

Gelesen: `CLAUDE.md`; `PROTOKOLL.md` (Anfang); der Auftrag; OTZ ganz; H6 ganz; TZB ganz; H4N ganz; NOR §§0–2.3; `versuche/V-OH6TZ-h6-theta-zwei.md`. `STATUS.md` und `LOG.md` habe ich nicht gelesen. S16 (`chatgpt-14-3-h6-sechzehn.md`) habe ich nicht im Einzelnen gelesen.

Offenlegung: Keine Prüfurteile oder Befunde eingeblendet bekommen. Die Rechnungen bauen auf meinem eigenen früheren Programm auf (OTZ). Die Eingänge aus TZB sind nicht gegengelesen. Die Sitzung wurde einmal wegen Kontextlänge zusammengefasst; die Herleitungen in §2 habe ich danach aus den Quellen und dem Programm neu aufgeschrieben.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke je höchstens 30 Minuten.
