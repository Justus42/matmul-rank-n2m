Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots A₁₀-Berichte „Viererbogen“ (V4) und „kollineare Stützen“ (KL)

[Ü] Leser: Antigravity nach [Auftrag](auftrag-antigravity-gegenlesung-a10-hesse-v4-kl.md), 01.01.2027. Kein Lean, keine Fremdmodelle, keine Subagenten. Lesestand `main` bei `a07858b` (Merge #2255).

[Ü] Gelesen:
- **V4**: [chatgpt-a10-hesse-vierpunkt.md](chatgpt-a10-hesse-vierpunkt.md) vollständig, sowie im Ordner [chatgpt-a10-hesse-vierpunkt/](chatgpt-a10-hesse-vierpunkt/) `run.sh`, `uniform_caps.py`, `finite_caps.py`, `split_test.py`, `split_two.py`, `corners.py` und alle fünf `.ref`-Dateien.
- **KL**: [chatgpt-a10-hesse-kollinear.md](chatgpt-a10-hesse-kollinear.md) vollständig, sowie im Ordner [chatgpt-a10-hesse-kollinear/](chatgpt-a10-hesse-kollinear/) `run.sh`, `ring.py`, `markers.py`, `cert_markers.py`, `moments.py`, `special_price.py`, `price.cpp` und alle sechs `.ref`-Dateien.
- **Eingänge**: [opus-gegenlesung-a10-hesse-y.md](opus-gegenlesung-a10-hesse-y.md) (#2254) vollständig und [chatgpt-a10-hesse-y.md](chatgpt-a10-hesse-y.md) §§0–3 zum Abgleich der Normalform und von (1).

Nicht Gegenstand: `chatgpt-a10-hesse-bueschel-kegelschnitt.md`.

Kennzeichnung: [H] hergeleitet (von mir), [N] nachgerechnet (Programm), [Ü] übernommen, [V] vermutet.

## Teil 1: Urteil

### 0. Übersicht

[H] Ich habe in keinem der beiden Berichte einen Fehler gefunden, der eine Aussage kippt. Wo „trägt mit Präzisierung“ steht, fehlt im Text ein knapper Zwischenschritt, eine Randfallformulierung (etwa `max(0, ·)` oder `char 2`) oder die Summenabbildung `ρ_Σ` statt blockweiser Zählung; ich ergänze den jeweiligen Schritt in §§1–2.

#### V4 (`chatgpt-a10-hesse-vierpunkt.md`)

| Gegenstand | Urteil | Kurzbegründung |
|---|---|---|
| §1: (2), (G4), Quadratabschluss | trägt mit Präzisierung | Dimensionsargument für die Existenz von `G_{k'}` und char-2-sichere Paarung `m₁⊗m₂` auf `Sym²(A) ⊂ A⊗A` ergänzt (§1.1). |
| §1.1: drei reine Eckdimensionen | trägt mit Präzisierung | `x_R = 0` folgt direkt aus `x_P = 0` für `P ≠ R` und verschwindendem Gesamt-`G`, auch für `R = P_*` (§1.1). |
| §2.1: Rang 2, (A4) | trägt | Normalform `(X₀,X₁,X₂)=(y,x,y+z)`, `F₁,F₂`, Tabelle `g₁,g₂` und `ℤ[w]`-Normen (nur Primfaktor 3) nachvollzogen; 24/6 über `F₄, F₇, F₁₃` reproduziert (§1.2). |
| §2.2: Eckkoeffizienten | trägt | `J_i` hat Rang 2, `K \ E_j ≠ ∅`, `n_i, n_j` nicht proportional auf `K`; zwei Ecken auf `E_i` geben `dim ker J_i ≥ 2`. Deckt auch doppelte echte Stellen (§1.2). |
| §3: Lemma FP | trägt | Trennung von `Q_j ∉ K` (Quadratabschluss `S_K`) und `Q_j ∈ K` (vier unabhängige `K`-Quadrate) schlüssig; doppelte echte Belegung hat reinen `h₀`-Differenzraum ohne `H′` (§1.3). |
| §3: Lemma CP & Preisregeln | trägt mit Präzisierung | „lokal in Richtung `h_c`“ im ersten Satz greift dem Beweis in den nächsten zwei Sätzen vor; der Beweis selbst ist exakt (§1.3). |
| §4: Rang 1 außerhalb der vier Klassen | trägt | `dim V ≥ 27 − 2b`, Gleichheit 19 nur bei `b = 4`, alle acht Marker auf dem Dreieck ohne Ecke (§1.3). |
| §5.1: Split-Lemma | trägt | Eindeutige Faktorisierung von `V·S = (c₁ℓ₂ − c₂ℓ₁)R` mit `P_* ∈ S \ V` erzwingt exakt die zwei Formen `(2,2,0)` und `(1,1,2)` (§1.4). |
| §5.2–5.3: erster & zweiter Split ohne Koinzidenz | trägt | Schranken `23 − b` und `25 − b_C − 2b_S`; Gleichheit 19 erzwingt alle acht Marker als Nicht-Ecken auf dem Dreieck (§1.4). |
| §5.4: Koinzidenzen im zweiten Split (inkl. Doppel-Koinzidenz) | trägt mit Präzisierung | Alle drei Unterfälle (`≥ 20`, `≥ 21`, `≥ 20`) tragen; `max(0, ·)` in der Restformel und char-2-Kreuzterme `X⊗Z+Z⊗X` ergänzt (§1.5). |
| §6: Lemma EP & Preisgleichheit | trägt mit Präzisierung | Auf allen vier Spezialgeraden unabhängig über `F₄, F₇, F₁₃` nachgerechnet. Fall `E₁ = S_{h_c}` in §5.3 (`h_a = h_c` aus CP), Fallunterscheidung `c_{3−i} = 0` und `G = 0` an `P_*` präzisiert (§1.6). |
| §7: Satz EK (Veronese-Konik, ≤ 3 Punkte bei 3 aktiven Seiten) | trägt | Glatte Konik `Y² + XZ = 0` auch in char 2; alle vier Kantenzählerfälle einschließlich `t³ = a` und Anwendung §7.3 (≤ 6 Rang-2-Punkte) schlüssig (§1.7). |
| §8: Restlage 3 kollinear + 1 | trägt | Erzwingt `Q = P_*` und Verlust des linearen `G`; Übergabe an KL korrekt (§1.8). |

#### KL (`chatgpt-a10-hesse-kollinear.md`)

| Gegenstand | Urteil | Kurzbegründung |
|---|---|---|
| §1.1–1.4: Satz RD, RD+, `P_*`-Faktor, Gradtafel | trägt mit Präzisierung | Alle Grade und `d_min = 3 − e + 1_{P_*∈C}` schlüssig; Aufhebung der einfachen Nullstelle von `H` und `ℓ_j` an `P_*` (reines `G` an `P_*` bleibt möglich) und char-2-Lage von `Dline` (Zeile 4 statt 5, beides `m ≥ 7`) ergänzt (§2.1). |
| §2: feldunabhängige Marker-Geometrie | trägt | 12-Marker- und 9-Basis-Tripel über `ℤ[w]` nur mit Normfaktor 3; 34 Masken stimmen mit `price.cpp` überein (§2.2). |
| §3.1: gewöhnliche `C` | trägt mit Präzisierung | Fall „`C` Dreiecksseite“ wie in #2254 §4.6: `b = 3` erzwungen und Zählung über `ρ_Σ` statt blockweise (`dim W_C ≥ 6 + 3 = 9`, `dim V ≥ 24 − s ≥ 21`) (§2.3). |
| §3.2: spezielle `C` (inkl. Koinzidenzen) | trägt mit Präzisierung | Fall „`C` Dreiecksseite“ über `ρ_Σ` (`b = 2`, `dim W_C ≥ 5 + 3 = 8`, `dim V ≥ 21`); Begründung für `s_E ≠ 0` (`v ∈ V[E]`, `K ⊂ C`) und `max(0, ·)` in der Restformel ergänzt (§2.3). |
| §4.1: Lemmata M2 und KR | trägt mit Präzisierung | Beide Lemmata tragen; `s_L ≠ 0`-Begründung (`v_{off C} ∈ V[L]`, `v_{on C} ∈ V[C] ∩ V[L]`), char-2-Kreuzterme und `+2`-Sprung bei `W_C ∩ V₀ = 0` ausgeschrieben (§2.4). |
| §4.2: Markertest `price.cpp` als Relaxation | trägt | Jede echte geometrische Konfiguration ist als gültige Auswahl mit höchstens gleichem Preis enthalten (§2.5). |
| §4.3: Dline-Gleichheiten | trägt mit Präzisierung | Explizit ergänzt, dass kein Paarpunkt `D₀` gleich `P_*` ist (auch nicht in char 2), also `dim(X_P ∩ V₀) ≤ 1` auf ganz `D₀`; Null-Spielraum bei `m = 5, c = 1` über RD+ (`dim W_C ≥ 6`) (§2.6). |
| §4.4–4.5: Abschluss & 5-Punkt-Replay | trägt mit Präzisierung | `tight.ref` hebt nicht nur `nc = 2, c = 0` (auf 16), sondern auch `nc = 1, c = 0` (auf 15); Code-Assert prüft `≥ 15` (§2.6). |
| §5: Satz ZP (3 kollinear + `P_*`) | trägt mit Präzisierung | Unabhängigkeit `P_*`-`G`-Block vs. reine Ecken und `price.cpp`-Schranken für alle acht `C` schlüssig; Nachweis für `C' + E` mit `loss = 1` und `dim proj_{off(C∪P_*)}(W_{C'}+W_E) ≥ 7` ausgeschrieben (§2.7). |

### Nachläufe der beiden `run.sh`

[N] Beide Skripte unverändert ausgeführt (`sh erkundung/char2-allgemein/.../run.sh`, Arbeitsbaum danach sauber):

| Ordner | Rückgabecode | Laufzeit | SHA-256 | Referenzen |
|---|---:|---:|---|---|
| `chatgpt-a10-hesse-vierpunkt` | 0 | 20,320 s | 14/14 OK | 5/5 bytegleich (`uniform_caps`, `finite_caps`, `split_test`, `split_two`, `corners`) |
| `chatgpt-a10-hesse-kollinear` | 0 | 7,817 s | 16/16 OK | 6/6 bytegleich (`cert_markers`, `moments`, `special_price`, `price`, `weak`, `tight`) |

[N] Eigene Zusatzrechnung (inline Python mit `points.Field` aus Dots V4-Ordner, keine Datei ins Repo geschrieben): Lemma EP auf **allen vier** Spezialgeraden über `F₄` (je 1 Vierer), `F₇` (je 35 Vierer) und `F₁₃` (je 715 Vierer) nachgerechnet — überall `rk(Quadrat) = 3` und `rk(Quadrat + G) = 4`, zudem `Dline` mit jedem Paar aus den vier Spezialgeraden genau in `char 2` konkurrent (bei `P_*`).

### Markertest `price.cpp` als Relaxation

[H] **Ja, die Relaxation ist echt schwächer als die Geometrie**; jede tatsächliche Lage ist als gültige Auswahl enthalten, und ihr tatsächlicher Dimensionspreis ist mindestens so groß wie der von `price.cpp` berechnete Wert. Die Begründung im Detail steht in §2.5.

### Reichweiten-Zeile

[H/Ü] **Ja:** Relativ zu den gegengelesenen Eingängen (BH #2248, Defektträger-Datei, Hesse-Rest #2254 — in `char 2` also relativ zum Transfer von U (9), (15), `dim D ≤ 1` in Form (1) und `V = ⊕ X_P` aus C18-8/9) ist danach **jede Defektstütze mit höchstens vier Punkten** (`|K| ≤ 2` durch (D1), `|K| = 3` durch D3, Viererbogen durch V4, 3 kollinear + `P_*` durch ZP, 4 kollinear durch KL) **und jede vollständig kollineare Stütze beliebiger Länge** (durch KL) im Hesse-Zweig (`A₁₀, L = 18`) ausgeschlossen. **Offen bleiben** im Hesse-Zweig (`K₀ ≠ 0, L = 18`) nur spannende (nichtkollineare), nichtreine Defektträger mit `|K| ≥ 5` und `dim D = 1` in `char ≠ 3` (durch Satz EK auf höchstens sechs lokale `H′`-Rang-2-Punkte beschränkt, bei sechs auf zwei gewöhnliche Geraden derselben Büschelklasse); außerhalb davon weiterhin der char-2-Transfer von U (9), (15) und `V = ⊕ X_P`, sowie `K₀ = 0`, `L = 17`, `B₁₀`, `A₁₁/A₁₂` und der Gesamtrang `R(⟨3,2,10⟩) = 50`.

---

## 1. Detailbemerkungen zu V4

### 1.1 §1 und §1.1: Ergänzung (G4), Quadratabschluss, reine Ecken

[H] **Existenz von `G_{k'}`.** Die Abbildung `A* → F⁴`, `G ↦ (λ₁G(P₁), …, λ₄G(P₄))`, ist injektiv, weil `K` ganz `A` aufspannt und alle `λ_i ≠ 0` sind. Wegen `∑ λ_i G(P_i) = G(∑ λ_i P_i) = 0` landet sie im dreidimensionalen Unterraum `{∑ x_i = 0}`, ist also surjektiv darauf. Das ist der vollständige Grund für (G4) in jeder Charakteristik.

[H] **Homogenität.** `F_j` hat Grad 2, `ℓ_j` und `G_{k'}` haben Grad 1, beide Seiten von (G4) sind also homogen vom Grad 2 in `P_i`; der Wechsel in die Hesse-Karte ist zulässig.

[H] **Quadratabschluss in char 2.** Für Linearformen `m₁, m₂ ∈ A*` wirkt `m₁ ⊗ m₂` durch Einschränkung auf `Sym²(A) ⊂ A ⊗ A` als lineare Form mit `(m₁ ⊗ m₂)(Q ⊗ Q) = m₁(Q)m₂(Q)` und `(m₁ ⊗ m₂)(a ⊗ b + b ⊗ a) = m₁(a)m₂(b) + m₁(b)m₂(a)`, ohne Division durch 2. Die beiden Formen `(P₁P₂)⊗(P₃P₄)` und `(P₁P₃)⊗(P₂P₄)` annullieren `S_K` und haben als gemeinsames Nullstellengebilde genau `K` (keine drei kollinear); vier trennende Paarprodukte zeigen `dim S_K = 4`.

[H] **§1.1 (`x_R = 0`).** Aus den `H`-Anteilen folgt `h_P = 0` für alle `P ∈ ({R} ∪ K) \ {R}` und `h_R = h₀` (für `R ∉ K` wegen `R² ∉ S_K`, für `R ∈ K` wegen Unabhängigkeit der vier `K`-Quadrate). Da `P_* ∉ K`, folgt `x_P = 0` für alle `P ≠ R`. Weil der Gesamt-`G`-Teil von `v_R` null ist, ergibt sich `R x_R = 0`, also `x_R = 0` — auch im Fall `R = P_*`, ohne Fallunterscheidung.

### 1.2 §2: Rang 2, (A4) und Eckkoeffizienten

[H] **Koordinatenabgleich.** Mit `(X₀, X₁, X₂) = (y, x, y + z)` (identisch zu [chatgpt-a10-hesse-y.md](chatgpt-a10-hesse-y.md), §1) ergeben `F₁ = (3X₀² − 3X₀X₂ + X₂², 0)`, `F₂ = (−X₁², X₀² − X₀X₂)`, `ℓ₁ = X₁`, `ℓ₂ = X₂` tatsächlich `X₂F₁ − X₁F₂ = (x³ + y³ + z³, xyz)`. Die Tabellenwerte für `g₁, g₂` an allen acht Punkten `B` habe ich nachgerechnet; sie stimmen.

[H] **Reicht (A4) über allen `char ≠ 3`?** Da die ersten drei Spalten `(P_i)` Rang 3 haben, gilt `rk[P_i, g₁(P_i), g₂(P_i)] = 3` genau dann, wenn beide `4×4`-Minoren `[P, g₁]` und `[P, g₂]` verschwinden. [N] `uniform_caps.ref` belegt: alle 184 nichtnullen Marker-Tripel (aus 220) haben Normfaktor nur `3` (139) oder `1` (45), `bad []`; alle 24 ausgeschiedenen Kappen haben mindestens einen `4×4`-Minor von `[P, 3g_j]` mit Norm ausschließlich aus Primfaktor 3. Faktor 2 tritt nirgends auf, das Zertifikat gilt daher auch über `F̄₂` direkt. [N] `finite_caps.ref` bestätigt 24/6 in `F₄, F₇, F₁₃`.

[H] **§2.2.** Jede der sechs überlebenden Kappen trifft alle acht echten Geraden (`uniform_caps.py`), also sind alle echten Stellen und auch deren etwaige reine Differenzräume inaktiv. Für eine aktive reine Seite `E_i` gilt `E_i ∩ K = ∅`, und `J_i: C⁰_{E_i} → H′` hat Rang `r = 2` (`s_i ≠ 0`). Für `j ≠ i` und die Ecke `R_{ij}`: ist `j` inaktiv, liefert ein `P ∈ K \ E_j` (existiert, da `K` aufspannt) sofort `J_i(v_R) = 0`; ist `j` aktiv, zwingt `n_j(P)J_i(v_R) = n_i(P)J_j(v_R)` für alle `P ∈ K` bei `J_i(v_R) ≠ 0` die Proportionalität von `n_i, n_j` auf `K`, also auf ganz `A`, Widerspruch. Zwei verschiedene Ecken auf `E_i` haben unabhängige Quadrate, also `dim ker J_i ≥ 2`, Widerspruch zu `rk J_i = 2`. Keine reine Seite ist aktiv, also greift Satz I.

### 1.3 §3 und §4: FP, CP und Rang 1 außerhalb der vier Klassen

[H] **Lemma FP.** Im Quotienten `H′/Fh_c` verschwinden alle Nichtinzidenzbeiträge (1) und alle Punkte außerhalb des Dreiecks (Satz T). Die drei Schnittpunkte `Q₁, Q₂, Q₃` sind daher verschieden (keine Ecken), ihre Quadrate bilden eine Basis von `Sym²(L)`. Die `h_c`-Komponente von `ρ(v)` liefert `∑_{Q_j∉K} a_j c_j(v) Q_j² ∈ S_K`. Einsetzen eines Basisvektors `c_j(v) = δ_{jk}` gibt `a_k Q_k² ∈ S_K`, also `a_k = 0` wegen `Q_k ∉ K`. Anschließend bleiben nur noch die vier `K`-Quadrate übrig; ihre Unabhängigkeit erzwingt das Verschwinden jedes einzelnen `h_c`-Beitrags an `K`. Bei doppelter echter Belegung auf `L` hat der reine Differenzraum `C⁰_L` ohnehin `H′ = 0`.

[H] **Lemma CP (Präzisierung).** Im ersten Satz steht „und lokal in Richtung `h_c`“ als Vorgriff auf den unmittelbar folgenden Beweis. Dieser Beweis ist exakt: außerhalb des Dreiecks erzwingt Satz T `H′ ∈ Fh_c`, und an den höchstens drei Dreiecksschnittpunkten auf `L` sind die Quadrate unabhängig in `Sym²(L)`, sodass alle Beiträge modulo `h_c` verschwinden.

[H] **§4.** Da `h_c` keine Büschelklasse ist, schneidet `{κ h_c = 0}` jede echte Gerade nur in ihren drei gewöhnlichen Basispunkten (`P_* ∉ K`). `(24 − 3b − 4) + (4 + b) + 3 = 27 − 2b ≥ 19`, Gleichheit nur bei `b = 4`, allen vier Paarpunkten auf dem Dreieck und keiner dieser acht Stellen als Ecke.

### 1.4 §5.1–5.3: Split-Lemma und erster/zweiter Split ohne Koinzidenz

[H] **Split-Lemma.** Wegen `ℓ₂Q₁ − ℓ₁Q₂ = κ h_c = U·V·S` folgt aus zwei `K`-Punkten auf `U` zunächst `G|_U = G_U` (`P_* ∉ U`), also `Q_j = U·R_j`. Die zwei übrigen `K`-Punkte liegen außerhalb `U` (Bogen), bestimmen also eine eindeutige gemeinsame Gerade `R` mit `R_j = c_j R`, und `V·S = (c₁ℓ₂ − c₂ℓ₁)R`. Da `c₁ℓ₂ − c₂ℓ₁` in `P_*` verschwindet und `P_* ∈ S \ V`, muss `R` proportional zu `V` sein. Punkte auf `U ∩ S` bzw. `V ∩ S` zählen korrekt zu `U` bzw. `V`; `U ∩ V ∈ K` scheidet wegen `|K| = 4` aus. Gibt es weder auf `U` noch auf `V` zwei `K`-Punkte, zwingt `|K ∩ S| ≤ 2` die disjunkte Verteilung `(1, 1, 2)`.

[H] **§5.2 und §5.3.** In §5.2 ergibt `(18 − 2b − 3) + (4 + b) + 1 + 3 = 23 − b ≥ 19`; Gleichheit `b = 4` erzwingt alle vier `K`-Punkte und alle vier Paarpunkte (einschließlich `U ∩ V`) auf dem Dreieck. Da `U` und `V` je zwei `K`-Punkte auf dem Dreieck haben und nach CP mindestens drei Punkte in `Dreieck ∪ K` brauchen, nutzen beide drei verschiedene Dreieckspunkte — keine Ecke. In §5.3 ergibt `(18 − 2b_C − 3b_S) + (4 + b_C + b_S) + 3 + 3 = 25 − b_C − 2b_S ≥ 19`, Gleichheit nur bei `b_C = b_S = 2`, wieder mit drei verschiedenen Dreieckspunkten für `U` und `V`.

### 1.5 §5.4: Koinzidenzen im zweiten Split (Schwerpunkt)

[H] Die strukturellen Ausschlüsse zu Beginn von §5.4 tragen vollständig: an einem `S`-Basispunkt außerhalb `K` ist keine Fremd-Koinzidenz möglich (§4-Dreierargument), an einem in `K` höchstens eine; `U, V` können nie Dreiecksseite sein (ohne Fremd-Koinzidenz zwei nichtkoinzidente Fremdgeraden an jedem ihrer off-`K`-Basispunkte, mit Fremd-Koinzidenz `E` zwingt der Schnitt `E ∩ U` bzw. `E ∩ V` die dritte echte Gerade durch eine Ecke).

[H] **Eine koinzidente Fremdgerade `E`.** Da `E` in `K ∩ S` trifft, ist `E` inaktiv; `C_E + C⁰_E` hat Dimension 6 auf `E`. An allen drei Basispunkten von `E` liegt eine nichtkoinzidente Fremdgerade mit Richtung `≠ h_E`. Projektion von `X[E]` nach `Sym²(E) ⊗ (H′/Fh_E)` annulliert `C_E + C⁰_E` und erhält drei unabhängige Punktquadrate, also `d(E) ≥ 9`. Außerhalb `E` bleiben fünf Fremdgeraden (10 Inzidenzen auf den anderen zwei Seiten, höchstens 2 Paarersparnisse, `b_S ≤ 1`, `b_C + b_S ≤ k_out`), `1` reine Ecke, sowie für `U, V` je zwei Nicht-`K`-Punkte außerhalb `E` (ihre Schnitte mit `E` sind Nicht-Ecken, da von einer `FP`-Gerade getroffen, und falls nicht in `K`, durch deren reine Richtung `≠ h_c` blockiert). Summe: `9 + (8 − 2b_C − 3b_S) + (k_out + b_C + b_S) + 1 + 3 = 21 + k_out − b_C − 2b_S ≥ 20`.

[H] **Zwei koinzidente Fremdgeraden `E, F`, gleiche Richtung.** Sie treffen die beiden `S`-Basispunkte in `K`, sind also beide inaktiv. Ihr Schnitt `P₀ = E ∩ F` ist ihr Zweifachpunkt (nicht in `K`, `κ(P₀) ≠ 0`, `P₀ ≠ P_*`), also `d(P₀) ≤ 2`. Sowohl `E` als auch `F` haben drei Basispunkte mit anderen, nichtkoinzidenten Fremdgeraden, also `d(E), d(F) ≥ 9` und `d(E ∪ F) = d(E) + d(F) − d(P₀) ≥ 16`.

[H] **Präzisierung (beide Doppel-Koinzidenzen).** Auf der dritten Seite außerhalb `E ∪ F` schreibt der Text `(4 − 2b − 2) + (k_out + b) ≥ 2` (gleiche Klasse) bzw. `(4 − 2b − 1) + (k_out + b) ≥ 3` (verschiedene Klassen) ohne `max(0, ·)` auf dem ersten Summanden. Für `b = 2` (gleiche Klasse: 0 off-`K`-Inzidenzen, 4 on-`K`-Dimensionen) ist der off-`K`-Anteil tatsächlich `0` statt `−2`, und für `b = 1` bleiben in der gleichen Klasse nur je eine Linie pro Restklasse (`s = 0` Paare). Eine direkte Fallprüfung über `b ∈ {0, 1, 2}` mit `b ≤ k_out` bestätigt:
- gleiche Klasse: `b = 0 ⇒ ≥ 2 + k_out ≥ 2`; `b = 1 ⇒ ≥ 2 + k_out + 1 ≥ 4`; `b = 2 ⇒ ≥ 4`;
- verschiedene Klassen: `b = 0 ⇒ ≥ 3 + k_out ≥ 3`; `b = 1 ⇒ ≥ max(0, 2 − 1) + k_out + 1 ≥ 3`; `b = 2 ⇒ ≥ 4`.

Zusammen mit `U, V` (gleiche Klasse: `≥ 3`, also `16 + 2 + 3 = 21`; verschiedene Klassen: `≥ 2`, also `15 + 3 + 2 = 20`) bleiben beide Gesamtschranken exakt gültig.

[H] **Zwei koinzidente Fremdgeraden `E, F`, verschiedene Richtungen.** Da ihre `S`-Basispunkte verschieden sind, kann `R = E ∩ F` nicht auf `S` liegen, muss also auf `U` oder `V` (o. B. d. A. `U`) liegen. `W_E ∩ W_F = F·(R² ⊗ h₀)` (`Sym²(E) ∩ Sym²(F) = F·R²`, `h_E ≠ h_F`, und in `W_E, W_F` bestimmt `H′` den `G`-Teil eindeutig), also `dim(W_E + W_F) = 11`. Die vier übrigen Basispunkte (`B₁, E ∩ V` auf `E`; `B₂, F ∩ V` auf `F`; alle `≠ R`) tragen je eine nichtkoinzidente `FP`-Richtung `≠ h_E` bzw. `≠ h_F`. In Koordinaten `E = {Y = 0}`, `F = {X = 0}`, `R = (0:0:1)` verschwinden die `X²`- und `XZ`-Komponenten auf `F`, und die beiden `E`-Punkte sind modulo `Z²` linear unabhängig — **auch in `char 2`**, da der Kreuztensor `X⊗Z + Z⊗X` in `Sym²(A) ⊂ A ⊗ A` keinen Faktor 2 trägt (`det = x₁x₂(x₁z₂ − x₂z₁) ≠ 0`). Projektion nach `H′/Fh_E` erzwingt die Koeffizienten auf `E` null, symmetrisch auf `F`. Also `d(E ∪ F) ≥ 11 + 4 = 15`. (Die Möglichkeit `R ∈ K` beeinträchtigt weder `d(E ∪ F) ≥ 15` noch den `U, V`-Preis: `U` braucht dann sogar zwei statt einen Nicht-`K`-Punkt außerhalb `E ∪ F`.)

### 1.6 §6: Preisgleichheit und Lemma EP (Schwerpunkt)

[H/N] **Deckungsproblem.** `uniform_caps.ref` findet genau sechs disjunkte Tripel aus den 13 nicht-echten Sekanten mit `≥ 2` Markern plus Singletons/Leer, die `K ∪ D₀` (8 Marker) überdecken; alle sechs haben die Gestalt `{Dline, S_i, S_j}` und sind genau die sechs `(A4)`-Kappen. In `char 2` liegen sowohl `Dline` (`y + z = 0`) als auch alle `S_i` auf `P_* = (0:1:1)`, die drei Seiten sind dort also konkurrent.

[H] **Präzisierung zu `h_a` vs. `h_c`.** In §5.2 (`K ⊂ U ∪ V`) trifft keine der beiden speziellen Seiten `S_{h_c}` einen `K`-Punkt, also gilt für beide `h_a ≠ h_c`. In §5.3 (`2` auf `S_{h_c}`, `1 + 1` auf `U, V`) ist eine der beiden speziellen Seiten hingegen `E₁ = S_{h_c}` mit `h_a = h_c`. Dort stammen die beiden Nicht-`K`-Punkte `E₁ ∩ U, E₁ ∩ V` aus den `CP`-Geraden `U, V` und tragen ebenfalls genau die Richtung `h_c = h_a` (die 19 Dimensionen sind `4 + 4` auf `K`, `3 + 1` auf `D₀`, `2` auf `E₁`, `2` auf `E₂`, `3` Ecken). Lemma EP gilt für `h_a = h_c` wie für `h_a ≠ h_c` unverändert.

[H] **Präzisierung im Beweis von Lemma EP.**
- Auf `E` gilt `ℓ₁|_E = c₁s`, `ℓ₂|_E = c₂s` mit `(c₁, c₂) ≠ (0, 0)`, und `κ h_a|_E = 0` liefert `c₂ F₁|_E h_a = c₁ F₂|_E h_a`. Für ein `i` mit `c_i ≠ 0` folgt `F_i(P_*) h_a ≠ 0` sauber in zwei Fällen: ist `c_{3−i} = 0`, so folgt `F_{3−i}(P_*) h_a = 0` und aus der gemeinsamen Injektivität von `(F₁(P_*), F₂(P_*))` auf `H′` folgt `F_i(P_*) h_a ≠ 0`; ist `c_{3−i} ≠ 0`, sind beide proportional und wegen der Injektivität beide ungleich null.
- Dass die Ecke `P_*` in der Gleichheit `dim V = 19` wirklich `G = 0` trägt, folgt aus `dim X_{P_*} = 1` (kein Spielraum) und `v_{P_*} = P_*² ⊗ h₀ ∈ X_{P_*}` (§1.1).
- Die Homogenität habe ich nachgerechnet: mit `P_j = α_j(1, t_j)` gibt `h_j = α_j⁻²λ_j h_a`, `x_j = α_j⁻¹λ_j F_i(1, t_j)h_a/c_i`, also `P_j x_j = λ_j(1, t_j)(A t_j² + B t_j + C)` mit `A = F_i(0,1)h_a/c_i ≠ 0`. Wegen `∑ λ_j t_j^e = 0` für `e = 0, 1, 2` (auch in `char 2`) ergibt die zweite Koordinate `A ∑ λ_j t_j³ ≠ 0` aus der invertierbaren `4×4`-Vandermonde-Matrix.

[N] Eigene Gegenprobe auf allen vier Spezialgeraden (`x = 0` und `x + uy + uz = 0`, `u ∈ μ₃`) mit ihren jeweiligen `h_a`: über `F₄` (je 1 Vierer), `F₇` (je 35 Vierer) und `F₁₃` (je 715 Vierer) gilt ausnahmslos `rk(Quadrat) = 3` und `rk(Quadrat + G) = 4`.

### 1.7 §7: Satz EK (Veronese-Konik)

[H] Alle echten Geraden sind inaktiv; aktive Dreiecksseiten sind tatsächliche reine Ω-Stellen. Die Veronese-Konik `𝒞 = {(s² : st : t²)}`, Gleichung `Y² − XZ = 0`, ist auch in `char 2` glatt (ihr Gradient `(Z, 0, X)` verschwindet nur im Nukleus `(0:1:0) ∉ 𝒞`), jede Gerade schneidet `𝒞` in höchstens zwei Punkten. Alle Fälle von §7.1 (1 oder 2 aktive Seiten) und §7.2 (0, 1, 2 oder 3 verschiedene Kanten bei 3 aktiven Seiten, einschließlich `yz = ax²` mit `z = by` und dem orientierten Dreizyklus `λ³ = a`) habe ich nachgerechnet; die Schranke `≤ 3` gilt über dem algebraischen Abschluss jeder Charakteristik (in `char 2` hat `λ³ = a ≠ 0` drei verschiedene Wurzeln in `F̄₂`, die Schranke 3 bleibt scharf, wie auch `corners.ref` für `F₄` bestätigt). §7.3 (bei ≥ 6 Rang-2-Punkten trifft `K` jede echte Gerade; bei 6 müssen beide Trägergeraden je drei disjunkte gewöhnliche Basispunkte tragen, also zwei echte Geraden derselben Büschelklasse sein) ist schlüssig.

### 1.8 §8: Restlage 3 kollinear + 1

[H] Aus `∑ P ⊗ h_P(k′) = 0` folgt `h_Q(k′) = 0` für alle drei `k′`; für `Q ≠ P_*` erzwingt das `x_Q(k) = 0`, also `k_Q = 0`. Damit `Q = P_*`. Korrekt abgegrenzt und an KL übergeben.

---

## 2. Detailbemerkungen zu KL

### 2.1 §1: Satz RD, RD+, `P_*`-Faktor und Gradtafel (Schwerpunkt)

[H] **RD und RD+.** Die Identität `W_n(k′) = ∑_{P∈K} k′_P / n(P) ∈ V[L]` (3) und die Umformung (4) gelten charakteristikfrei (der Kreuztensor `P(r)⊗b + b⊗P(r)` erfordert keine Division durch 2). Mit `D_C(r) = ∏_i(t_i − r)` ergeben die Momente `∑ h′_i = ∑ t_i h′_i = 0` und `∑ x_i = 0` direkt `deg H ≤ m − 3`, `deg G ≤ m − 2` (RD), und die zusätzlichen Momente `∑ t_i² h′_i = 0`, `∑ t_i x_i = 0` einer vollen `H′ + G`-Relation ergeben `deg H ≤ m − 4`, `deg G ≤ m − 3` (RD+). Die Residuen an `t_i` sind `∏_{j≠i}(t_j − t_i)`-fache der Originalvektoren; `H ≡ 0` erzwingt `G ≡ 0`, da `ℓ₁, ℓ₂` auf keiner Geraden beide identisch null sind.

[H] **Präzisierung (algebraischer Abschluss & `P_*`-Faktor).** Das Argument für die polynomiale Identität `F_j(P(r))H(r) = ℓ_j(P(r))G(r)` und die Wahl einer affinen Karte, in der ganz `K ∪ {P_*}` endlich liegt, arbeitet über dem unendlichen algebraischen Abschluss `F̄` (wie KL §0 global festlegt). An jedem der neun Basispunkte haben `f = x³ + y³ + z³` und `g = xyz` in `char ≠ 3` linear unabhängige Gradienten, also ist `ggT(f|_C, g|_C)` quadratfrei vom Grad `e`. Nach Abspalten ist der primitive `H′`-Kern `(−β, α)` teilerfremd vom Grad `3 − e`, also `H = q·(−β, α)`. Liegt `P_*` auf `C`, so verschwinden `ℓ₁, ℓ₂` dort, während `(F₁(P_*), F₂(P_*))` auf `H′` invertierbar ist; daher erzwingt `F_j(P_*)H(P_*) = 0` sofort `H(P_*) = 0`. Wegen Teilerfremdheit von `α, β` muss die Linearform `L_*` von `P_*` das Polynom `q` teilen, also `d_min = 3 − e + 1_{P_*∈C}`.

[H] **Hinweis zu `P_* ∈ K` und `Dline` in char 2.** Auch wenn `P_*` selbst in `K` liegt, verschwindet `H(P_*)`, während sich die einfache Nullstelle von `H` in `F_j(P(r))H(r) = ℓ_j(P(r))G(r)` gegen die einfache Nullstelle von `ℓ_j` an `P_*` wegkürzt — ein reines `G`-Residuum `G(P_*) ≠ 0` bleibt also mit `d_min` verträglich und bestätigt die Notwendigkeit von `G` in RD+. Für `Dline` (`y = z`) ist `char 2` Zeile 4 der Gradtafel (`e = 1`, `P_* ∈ Dline`), `char ≠ 2, 3` ist Zeile 5 (`e = 0`); beide ergeben `d_min = 3` und Mindestlänge `7` für eine nichttriviale `H′ + G`-Relation.

[N] `moments.ref` bestätigt alle Zeilen über `F₄, F₇` (491+8674 `q`-Tests, 599+11558 `v`-Tests) samt Gegenprobe Weglassen von `G` (16 bzw. 140 unzulässige Dreierrelationen auf speziellen Geraden).

### 2.2 §2: feldunabhängige Geometrie

[H/N] `cert_markers.ref` belegt über `ℤ[w]`, dass alle nichtnullen Tripeldeterminanten sowohl der 12 Marker (184/220) als auch der 9 Basispunkte (72/84) ausschließlich Primfaktor 3 in der Norm haben; `cert_markers.py` prüft zudem per Textvergleich, dass `tm[8]`, `nt[26]` und `cl[8]` in `price.cpp` exakt übereinstimmen.

### 2.3 §3: gewöhnliche und spezielle `C`

[H] **§3.1 (gewöhnliche `C`, Präzisierung).** Dass RD alle `H′`-Residuen auf `C` (auch an den drei Basispunkten) in `Fh_c` zwingt, schließt die frühere Lücke für beliebiges `K` auf `C`. Für „`C` nicht Dreiecksseite“ ist `26 − b − s − c ≥ 20` blockweise schlüssig (`2b_K + (b − b_K) + (3 − b_K) = b + 3` auf `C`). Für „`C` Dreiecksseite“ gilt dieselbe Präzisierung wie in [opus-gegenlesung-a10-hesse-y.md](opus-gegenlesung-a10-hesse-y.md) §4.6: erstens ist `b = 3` erzwungen (jede Fremdgerade trifft `C` in einem Basispunkt auf dem Dreieck), zweitens dürfen die 3 reinen Dimensionen von `C⁰_C` auf `C` nicht blockweise zu `b + 3` addiert werden. Mit `ρ_Σ = ∑_{P∈C} ρ∘pr_P` auf `W_C := X[C]` gilt `dim W_C = dim ρ_Σ(W_C) + dim ker(ρ_Σ|_{W_C}) ≥ 6 + 3 = 9` (`Sym²(C) ⊗ H′` wird von den ≥ 3 nichtreinen `K`-Stellen und den drei Fremd-Basispunkten aufgespannt), also `dim V ≥ (18 − 6 − s) + 9 + 2 + 1 = 24 − s ≥ 21`.

[H] **§3.2 (spezielle `C`, Präzisierung).**
- Ohne Koinzidenz, `C` nicht Seite: `21 + m − 2b − c ≥ 20` (`m ≥ 4`, `b ≤ 2`, `c ≤ 1`). `C` Seite: wieder über `ρ_Σ` mit erzwungenem `b = 2`: `dim ρ_Σ(W_C) ≥ 3 + 2 = 5` (3 aus `h_c`, 2 aus `R₁, R₂` modulo `h_c`), plus `dim C⁰_C = 3` in `ker(ρ_Σ|_{W_C})`, also `dim W_C ≥ 8` und `dim V ≥ 9 + 8 + 3 + 1 = 21`.
- Koinzidenzen: **wichtige Ergänzung für `s_E ≠ 0`!** Falls `R_i = E ∩ C` nicht in `K` liegt, kann die Stelle auf `E` aktiv sein. Dennoch liegt der gesamte Raum `W_E = C_E + C⁰_E` (Dim 6) stets in `V[E]`. Wegen `K ⊂ C` ist für jedes `v ∈ W_E` die Differenz `v − v_{off C}` auf `C` getragen, liegt also in `V[C] ∩ V[E]` (der vollen Punktfaser bei `R_i`). Deshalb bleibt `dim(W_E ∩ X[C]) ≤ 2` und `dim proj_{off C}(W_E) ≥ 4` auch bei `s_E ≠ 0`. Ebenso bleibt die Unabhängigkeit der zwei Zusatzrichtungen an den beiden off-`C`-Basispunkten `Q₁, Q₂` von `E` gültig: modulo `Sym²(C) ⊗ H′` fällt `v_{on C}` weg, und modulo `Fh_E` fällt `ρ(v)` weg; da `Q₁², Q₂²` modulo `R_i²` unabhängig sind, verschwinden beide Koeffizienten.
- Alle drei Koinzidenzfälle (`≥ 20`, `≥ 21`, `≥ 20`) tragen; bei den beiden Doppel-Koinzidenzen gilt dieselbe `max(0, ·)`-Präzisierung wie in §1.5 (`b ∈ {0, 1, 2}`, `b ≤ k_out`). Im Fall verschiedener Klassen bleibt die Unabhängigkeit der beiden Zusatzdimensionen wegen der Kreuzterme `YZ + ZY` und `XZ + ZX` in `Sym²(A) ⊂ A ⊗ A` auch in `char 2` gültig.

### 2.4 §4.1: Lemmata M2 und KR (Schwerpunkt)

[H] **Lemma M2.** Schlüssig: modulo `Sym²(C) ⊗ H′` verschwinden alle Nichtinzidenzbeiträge (`K ⊂ C`) und alle Punkte außerhalb des Dreiecks (Satz T). Der Quotient `Sym²(L)/(L ∩ C)²` hat Dimension 2; drei off-`C`-Punkte liegen sämtlich außerhalb `K`, haben also `d ≤ 1`. Bei zwei Punkten sind ihre Quadrate eine Basis, bei drei können weder zwei noch drei von `h_L` abweichen.

[H] **Lemma KR (Präzisierung).** Für eine koinzidente echte Seite `L` liegt der ganze 6D-Raum `W_L = C_L + C⁰_L` in `V[L]` (auch falls `s_L ≠ 0`). Wegen `K ⊂ C` ist `v_{on C} = v − v_{off C}` vollständig auf `C` getragen, liegt also in `V[C] ∩ V[L]`, der vollen `H′ + G`-Faser an `R = L ∩ C` (dies nutzt die `G`-Koordinate, weil `v_{off C}` als Summe von Punktblöcken in `V[L]` liegt!).
- Ist `R` kein Basispunkt, so ist `ker κ(R) = Fh_L`, also hat `v_{on C}` nur `H′`-Richtung `h_L`; modulo `Fh_L` bleiben nur die drei Basispunkte von `L` (alle off `C`), deren Quadrate in `Sym²(L)` unabhängig sind.
- Ist `R` ein Basispunkt, so bleiben modulo `Fh_L` genau `R` und die zwei anderen Basispunkte von `L`, wieder drei unabhängige Quadrate.
- In beiden Fällen ist `dim(W_L ∩ X[C]) ≤ 2` (`R ≠ P_*`), also `dim proj_{off C}(W_L) ≥ 4`, mit punktweiser Reinheit `h_L` an jedem `P ∈ L \ C`.
- **Bei `W_C ∩ V₀ = 0`:** die reine Linie `F·(R² ⊗ h₀)` fehlt in `W_C`, daher `dim(W_L ∩ W_C) ≤ 1` und `dim proj_{off C}(W_L) ≥ 5`. Für zwei koinzidente Seiten `L₁, L₂` hat der Schnitt ihrer Außen-`C`-Projektionen Dimension `0` (Ecke auf `C`), `≤ 1` (verschiedene Klassen off `C`, wegen KR nur `h₀`) bzw. `≤ 2` (gleiche Klasse off `C`, Zweifachpunkt). Die Grundpreise steigen also exakt um `+2` (von `8, 7, 6` auf `10, 9, 8`).

### 2.5 §4.2: Markertest `price.cpp` als echte Relaxation

[H] Ich habe jede relevante Zeile von [price.cpp](chatgpt-a10-hesse-kollinear/price.cpp) gegen die echte Geometrie abgeglichen:

1. **Maskentripel (`valid`, Zeilen 45–48).** Jede echte Dreiecksseite liegt in `tm[0..7]`, jede nicht-echte in `nt[0..25]` (aus `cert_markers.py` `ℤ[w]`-abgesichert). Zwei Seiten teilen höchstens einen Marker, drei keinen gemeinsamen. Singleton-/Leermasken dürfen sich wiederholen. Nicht erfasste generische Konkurrenzen zwischen Seiten ohne Marker bleiben zugelassen — das schwächt nur ab.
2. **M2-Auswahl (`choices`, Zeilen 71–78).** Für jede nichtkoinzidente echte Gerade `l` (`l ≠ C`, `l ∉ S`) werden die Schnittpunkte `l ∩ T_j` (`j < lim`) gesammelt. Ein echter Marker (`tm[l] & sm[j] ≠ 0`, eindeutig) behält seine ID `< 12`; ein generischer Schnitt erhält den für `(j, l)` eindeutigen Slot `12 + 8*j + l`. Zwei verschiedene echte Geraden schneiden sich in der Hesse-Konfiguration stets in `B ∪ D₀`, teilen also nie einen generischen Slot. Trifft `l` eine generische Ecke `T_{j₁} ∩ T_{j₂}`, bleiben beide Slots optimistisch getrennt — jeder echte M2-Zeuge aus zwei verschiedenen Punkten bleibt also in `opts` enthalten (die zusätzliche unechte Paarung `{12+8j₁+l, 12+8j₂+l}` kann das Minimum nur senken).
3. **Verbote und Konflikte (`ban`, Zeile 34–35, 58).** `ban` sperrt nur Marker auf `C` (und bei `kc ≥ 0` die Ecke auf `C`); M2 liefert Zeugen außerhalb `C`, sodass keine echte Auswahl gesperrt wird. An Nicht-Ecken verbietet Zeile 35 zwei verschiedene Klassen (`d ≤ 1` außerhalb `K ∪ Ecken`); an markierten Ecken zählt `min(2, pc(mark[p]))` exakt.
4. **KR-Term und `max` (Zeilen 25–30).** Für `pc(poss[p]) == 1` liegt `p` auf einer einzigen koinzidenten Seite `L_i` (ein Zweifachpunkt zweier gleichklassiger koinzidenter Seiten trägt keine dritte echte Gerade, kann also nie `mark[p] & ~poss[p] ≠ 0` auslösen!). Die `extra` Punkte liefern daher nach KR unabhängige Richtungen modulo den Grundräumen. Dass `cIn` nur zu `mi` und nicht zu `basic + extra` addiert wird, ist konservativ (reine Ecken auf `I` könnten im Grundraum liegen). Das `max` (nie Summe) und die getrennte Addition von `mo + cOut` (disjunkte Blöcke außerhalb `I`) sind exakt.
5. **Ausnahmefall `nc = 3` (Zeile 70).** Hier wird `basic = 0` gesetzt; `price.ref` liefert `feasible = 0` (keine M2-Auswahl überlebt die Kapazität).
6. **Grenzbedingung `kc` für `ZP` (Zeilen 86–87).** Erzwingt genau dann `k = j`, wenn Ecke `j` ein bekannter Marker auf `C` ist, und verbietet eine bekannte Ecke außerhalb `C` als `C`-Ecke.
7. **Sonderfall `side = 1, C = -1` (Zeile 94).** `c < 8 || pc(mask(c)&255) >= 2` schließt genau die acht echten und vier speziellen Geraden aus (`non-Hesse C` hat höchstens einen gewöhnlichen Basispunkt).

**Ergebnis:** `price.cpp` ist durchweg eine echte Relaxation; jede reale geometrische Konfiguration wird über einen gültigen Pfad erfasst und hat Preis `≥` dem ausgegebenen Minimum.

### 2.6 §4.3–4.5: Dline-Gleichheiten, Abschluss und 5-Punkt-Replay

[N] Abgleich mit [price.ref](chatgpt-a10-hesse-kollinear/price.ref) und [tight.ref](chatgpt-a10-hesse-kollinear/tight.ref) (`C = -1, side = 0`):
- Normaler Lauf: `low Dline patterns = 200` setzt sich exakt zusammen aus `nc = 0, c = 0, p = 14` (32), `nc = 0, c = 1, p = 13` (48), `nc = 1, c = 0, p = 14` (72) und `nc = 1, c = 1, p = 13` (48). Außerdem `nc = 2, c = 0, p = 14` (48) und `nc = 2, c = 1, p = 14` (48).
- Enger Lauf (`tight`): für `nc = 1, c = 0` steigt das Minimum von `14` auf **`15`** (alle 72 Muster mit Preis 14 verschwinden); für `nc = 2, c = 0` steigt das Minimum von `14` auf **`16`** (alle 48 Muster mit Preis 14 verschwinden; der Code-Assert in Zeile 100 prüft nur `≥ 15`).

[H] **Präzisierung zu §4.3.**
- Auf `Dline` kann kein Paarpunkt `P ∈ D₀` gleich `P_*` sein (in `char 2` ist `P_* = (0:1:1) ∉ D₀`, in `char ≠ 2, 3` liegt `P_*` gar nicht auf `Dline`). Daher hat `X_P ∩ V₀` an jedem `P ∈ D₀` Dimension `≤ 1` (eindeutiges `G` aus `H`).
- Die `H′ + G`-Projektion von `v_{off C} − v_{on C}` für `v ∈ C⁰_{Dline}` lebt höchstens auf `D₀ ∪ {C ∩ Dline}` (≤ 5 Punkte auf `Dline`; generische unmarkierte Ecken sind bei Preisgleichheit rein 1D, also `H′ + G = 0`, und Ecken auf einer koinzidenten echten Seite `E` liegen in `E ∩ Dline ⊂ D₀`). RD+ auf `Dline` (`m ≥ 7`) setzt alle `H′ + G`-Anteile null.
- Damit liegt `v_{off C}` nur in den reinen Ecklinien auf `Dline \ C`: höchstens 1D bei `C`-Ecke auf `Dline` (Widerspruch zu `dim(C⁰_{Dline} ∩ V[C]) ≤ 1`), höchstens 2D ohne `C`-Ecke (Widerspruch bei `W_C ∩ V₀ = 0`).
- **Bei `m = 5, c = 1, Preis = 13`:** die `C`-Ecke liefert einen reinen Vektor in `W_C ∩ V₀`, während RD+ `dim proj_{H′+G}(W_C) ≥ 5` erzwingt; also `dim W_C ≥ 6` und somit exakt null Spielraum außerhalb `C`.
- **Bei `m = 5, nc = 1, c = 0`:** nach `tight.ref` liegt der Außenpreis bereits bei `≥ 15`, dieser Unterfall bräuchte §4.3 also nicht einmal mehr (wird von §4.3 aber ebenfalls erfasst).

### 2.7 §5: Satz ZP (drei Punkte auf `C` + `P_*`)

[H] **§5.0–5.1.** Die Unabhängigkeit der reinen Ecken außerhalb `C` vom `P_*`-`G`-Block (`H = 0, G ≠ 0`) ist korrekt: für `R = P_*` trennt `H₀ ≠ 0`, für `R ≠ P_*` trennt Kontraktion von `R² − aP_*² ∈ Sym²(C)` mit `n_C`. In §5.1 sind alle Unterfälle schlüssig; liegt bei `h_c` als Büschelklasse der einzige `C`-Basispunkt in `K` auf `S`, treffen sich dort zwar drei Fremdgeraden, haben aber `rk H′ = 2`, also genau eine Einsparung (`18 − 3 − 1 = 14`).

[H] **§5.2 (Präzisierung zu `C' + E` und `loss = 1`).** Wenn neben einer fremden koinzidenten Seite `E` auch die Partnergerade `C'` von `C` Dreiecksseite ist:
1. In Dreieckskoordinaten `C' = {X = 0}`, `E = {Y = 0}`, `C = {Z = 0}` (nicht konkurrent, da `C' ∩ C = D ∈ D₀`, `E ∩ C = B ∈ B`) zeigt eine Gleichung `v_{C'} + v_E = v_C + v_{P_*}` im `H′`-Teil sofort: `Z²` erzwingt Null auf beiden Seiten (`h_C ≠ h_E`), `YZ` erzwingt Null auf `C'`, `XZ` erzwingt Null auf `E`. Die `H′`-Anteile liegen also ganz in `F·(Y² ⊗ h_C)` und `F·(X² ⊗ h_E)`. Der `h₀`-Anteil in `Sym²(C)` ist `span(X², Y²)` (Dim 2). Und `H′ = 0` auf beiden Grundräumen erzwingt `G_{C'} = G_E = 0`, also auch `v_{P_*} = 0`. Daher `dim((W_{C'} + W_E) ∩ (V[C] + G_{P_*})) ≤ 4` und `dim proj_{off(C∪P_*)}(W_{C'} + W_E) ≥ 11 − 4 = 7`.
2. Unter Projektion von `X[(C' ∪ E) \ (C ∪ {R, P_*})]` modulo `Fh_C` auf `C'` und modulo `Fh_E` auf `E` fällt `W_E` komplett weg (strenge KR-Reinheit, da `E ∩ C` ein Basispunkt ist), und `W_{C'}` hat höchstens Dimension 1 (die eindeutige Relation der vier Quadrate `D², B₁², B₂², B₃²` auf `C'`). Daher kosten die `extra` Abweichungsrichtungen tatsächlich mindestens `max(0, extra − 1)` Dimensionen.
3. `P_*` liegt auf keiner echten Geraden, ein reiner Eckvektor `v_{P_*}` zählt also in `cOut` unabhängig sowohl von `k_{P_*}` als auch von jedem `W_E`.

[N] `price.ref` bestätigt für alle acht Wahlen `C = 0..7` identische Schranken: `side = 0` liefert `≥ 12` (`c = 1`) und `≥ 13` (`c = 0`), `side = 1` liefert `≥ 13` (im Code assertiert `≥ 10`). Damit tragen `r_H = 2` (für `c = 1` zwingt `P_*² ∉ Sym²(C)` und Unabhängigkeit der drei `K`-Quadrate `dim W_C ≥ 7`) und `r_H = 1, h_c ≠ h_C` vollständig.

---

## Teil 2: Was sich ergibt

1. [V] **Schmaler Rest für den char-2-Transfer.** Sowohl V4 als auch KL nutzen aus U/AF weiterhin nur `dim D ≤ 1` in Form (1) und die Blockzerlegung `V = ⊕ X_P`; die neuen `ℤ[w]`-Zertifikate (`uniform_caps.py`, `cert_markers.py`) haben nicht einmal den Primfaktor 2 in ihren Determinanten-Normen. Ein isolierter char-2-Abgleich von U (4), (9), (13)–(15) würde also nicht nur D3/I, sondern den gesamten Ausschluss `|K| ≤ 4` und aller kollinearen Stützen (sowie EK) im Hesse-Zweig unbedingt machen.
2. [V] **Zwei-Geraden-Stützen als nächster kleiner Testfall ab `|K| = 5`.** Nachdem alle kollinearen Träger und alle Vierpunktträger ausgeschlossen sind, ist der kleinste verbleibende Träger (`|K| ≥ 5`, spannend, nichtrein) geometrisch von Satz EK (höchstens sechs lokale `H′`-Rang-2-Punkte) und für zwei schneidende Geraden `C₁, C₂` durch zwei gekoppelte RD-Relationen mit gemeinsamem Momentfehler am Schnittpunkt stark eingeschränkt; dies wäre ein natürlicher nächster Angriff ohne vollständige Y-Enumeration.
3. [V] **Gleichheitsanalyse an `price.cpp` für nicht-kollineare `K`.** In KL zeigte die `Dline`-Gleichheit, dass die `G`-Koordinate (RD+) erst in den letzten 200 (bzw. 48) Relaxationsmustern greift. Eine analoge Kombination aus dem Marker-Grundpreis (M2/KR) und dem Eck-Kegelschnitt EK könnte den Sonderfall von genau sechs Rang-2-Punkten auf zwei gleichklassigen echten Geraden aus V4 §7.3 direkt weiter einschränken.
