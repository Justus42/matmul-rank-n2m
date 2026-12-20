Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Kette zu ⟨3,2,11⟩ über F₂

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/a10-a12/auftrag-opus-gegenlesung-m11.md` (Auftragsnummer `opus-gegenlesung-m11`).

**Lesestand:** `e3c0dc710b09ab6e6bb253f65ea8620325da0117`. Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält (Merge von PR #1716). Die Datei selbst entstand in `52123e642e0ee396abccc51e624eb3af7e8952e3` auf dem Seitenzweig. Gearbeitet habe ich an genau diesem Stand.

**Belegarten.** *hergeleitet*: eigene Herleitung oder ein eigener Schluss in diesem Text. *nachgerechnet*: eine fremde Herleitung oder Zählung, die ich Schritt für Schritt nachvollzogen oder mit eigenem Programm neu gezählt habe. *übernommen*: aus der genannten Quelle, nicht nachgeprüft. „Lean“ heißt: ein Satz im Quelltext, Fundstelle angegeben; gebaut habe ich nichts. In der Urteilsspalte stehen die vier Urteile des Auftrags. Wo ich einen Schritt nicht vollständig nachvollzogen habe, steht zusätzlich **nicht abschließend geprüft**. Das ist kein Urteil über den Schritt.

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: die vier fremden Programme je einmal (zusammen unter 30 s), eigene Programme in fünf Läufen (der längste 85 s). Ein erster Lauf von `a11_rahmen.py` ohne Zwischenspeicher wurde nach etwa 3 min abgebrochen und durch den abgelegten Lauf ersetzt.

**Gelesen.** Die Eingänge 1–4 des Auftrags in den genannten Teilen: `opus-binaerer-schritt-m10-12.md` ganz; `codex-astra-a11-a12-f2.md` ganz mit `test.py`; `chatgpt-e11-f2-fano-gram-filtern.md` ganz; `codex-astra-e11-c12-f2.md` §§1–6 und §8 mit `test.py` (§7 nur überflogen, C₁₂-Teile nicht); `chatgpt-e11-f2-letzter-datensatz.md` ganz. Aus `chatgpt-restprofile-9-11.md` §0, aus `chatgpt-a-familie-9-11.md` §§0, 2–3. Dazu meine Gegenlesung für m = 10 (`opus-gegenlesung-f2-kette.md`). Lean, nur die Stellen: `SlopeBrentFixed.lean` (`brentU`, `brentQ`), `SlopeFiberK52.lean` (`zero_d_brentU`), `SlopeHasse.lean` (`zero_d_brentQ`), `SlopeGrowth.lean` (`degree_one_independent`). Die Gegenlesung `antigravity-gegenlesung-a11-a12.md` habe ich erst gelesen, als meine Tabelle 1b fertig war (Abgleich unter der Tabelle). Nicht gelesen: Gram-1, Gram-2, `chatgpt-m12-defektreduktion.md`, die Versuchsnotiz `V-E11-C12-pfadraeume.md` und die Lesenotizen des Begleitchats. Die Kette braucht sie für m = 11 nicht (siehe E.1).

**Programme.** In [`opus-gegenlesung-m11/`](opus-gegenlesung-m11/), Python 3, nur Standardbibliothek, Aufruf `python3 -I <datei>`:
- `ungleichungen.py`: Defektschranken für alle (m, k), auch die Hilfsfälle; minimale Rangsummen; s = 0-Profile bei m = 11; Yang-Schranke;
- `a11_rahmen.py`: eigene Nachzählung des endlichen Fano-Tests für A₁₁, ohne Symmetriereduktion;
- `e11_ebene.py`: der Rang-13-Test aus Astra E₁₁ §3;
- `e11_projektion.py`: eigene Nachzählung des ⟨2,2,3⟩-Tests aus Dot §5, mit eigener Kodierung;
- `lauf.txt`: alle Ausgaben, dazu die Vergleiche der vier fremden Läufe.

Die vier fremden Programme (Astra A₁₁/A₁₂, Astra E₁₁/C₁₂, Dot Fano-Gram, Dot letzter Datensatz) habe ich am Lesestand neu ausgeführt. Jede Ausgabe ist zeichengleich mit der abgelegten. Die beiden Dot-Prüfer sind zeichengleich mit dem Codeblock im jeweiligen Bericht.

**Kurzbezeichnungen.** RP = `chatgpt-restprofile-9-11.md`, AF = `chatgpt-a-familie-9-11.md`, Opus = `opus-binaerer-schritt-m10-12.md`, Astra-A = `codex-astra-a11-a12-f2.md`, Dot-1 = `chatgpt-e11-f2-fano-gram-filtern.md`, Astra-E = `codex-astra-e11-c12-f2.md`, Dot-2 = `chatgpt-e11-f2-letzter-datensatz.md`.

---

## Teil 1: Urteil

**Gesamturteil.** Einen falschen Schritt habe ich nicht gefunden.

Die Reduktion auf A₁₁ und E₁₁ trägt. Der Ausschluss von A₁₁ trägt ebenfalls, bedingt auf die übernommenen Rahmenaussagen aus RP. Ein Satz in Astra-A §2 ist zu knapp begründet: Dass die Pfadkoeffizienten in V liegen, folgt nicht aus „Spalten in K′“. Die fehlende Aussage steht aber in Lean (`zero_d_brentU`, `zero_d_brentQ`). Astras A-Beweis braucht weder L = 18 noch die Dreieckskopplung (8) aus C16, an der bei m = 10 die Diagonalreduktion hing. Für m = 11 fällt dieses schwächste Glied also weg.

Der Schlussschritt bei E₁₁ (Dot-2) trägt in allen vier Übergängen, die Dot in §6 nennt. Die eigene Nachzählung bestätigt den endlichen Test.

**Offen bleibt eine Stelle im Zweig u = 2 von E₁₁** (Astra-E §4, Unterfall „Rang drei, binärer Nullpunkt d“). Dort wird benutzt, dass zwei Spalten einer Matrix an den Ω-Stellen parallel zum linken Pfadwert sind. Nach meiner Rechnung heißt das u(h) = w(h) = 0 an diesen Stellen. Eine Begründung dafür finde ich im Text nicht, und selbst habe ich sie nicht gefunden (E.6). Zwei weitere Teile desselben Zweigs, der Fall mit nicht binärem d und der Sonderfall in §5, habe ich nicht abschließend geprüft.

Die Gesamtaussage „kein binärer 54er“ hängt damit am Zweig u = 2. Alles andere trägt nach meiner Lesung, bedingt auf die übernommenen Eingänge.

**Was aus der Gegenlesung für m = 10 hier nur genannt wird.** Die folgenden Schritte sind unabhängig von m und dort geprüft (Schritt-Nr. dort):
- Lemma F (1.3);
- κ ≠ 0 im bewegten Rahmen (1.4);
- s = 0 und 2n ≤ m (1.5);
- C₁₀-artiger Ausschluss bei d = 0 aus den Lean-Bausteinen (1.7);
- die Rückführung auf binäre Argumente mit Skalar je Stelle (2.1);
- die Alternierung von [w⊗R(v)] modulo V (2.2);
- die globale Farbzerlegung (2.4a).

### Teil 1a: Reduktion eines binären 54ers auf A₁₁ und E₁₁

| # | Schritt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| 1.1 | Länge 54 ist kritisch, Nullterme fallen weg | B-043 (34R ≥ 165m); `removeZeroAlpha` | trägt | nachgerechnet: ⌈165·11/34⌉ = 54 (`ungleichungen.py`). Sonst wie bei m = 10. |
| 1.2 | Lemma F, κ ≠ 0, s = 0, 2n ≤ m | Opus §§1–2 | trägt | Wie m = 10, 1.3–1.5. Nichts davon hängt an m. |
| 1.3 | DIM1/DIM2 mit s = 0 lassen bei m = 11 genau A₁₁ (3,0,0,0,3,3,0), D₁₁ (4,0,0,1,0,4,0), E₁₁ (4,0,1,0,0,4,0), F₁₁ (4,1,0,0,1,4,0) zu | Opus §3.1, A2 | trägt | nachgerechnet (`ungleichungen.py`). B₁₁ und C₁₁ fallen allein über s ≠ 0. |
| 1.4 | D₁₁ und F₁₁ fallen: d = 0 ⇒ HP₁ = H ⊕ a₁H ⊕ a₂H, also 12 ≤ 11 | Opus §3.2; RP §2 | Lücke schließbar | Wie m = 10, 1.7: Die Lean-Bausteine liefern den Schluss, nur der zusammensetzende Lean-Satz fehlt. Das Argument benutzt weder g (F₁₁ hat g = 1) noch e (D₁₁ hat e = 1). hergeleitet. |
| 1.5 | Es bleiben A₁₁ und E₁₁ | Opus Tabelle | trägt | Aus 1.3 und 1.4. L = 18 für A₁₁ wird im Weiteren nicht gebraucht (1b). |

### Teil 1b: Ausschluss von A₁₁ (Astra-A)

Erst nach dieser Tabelle habe ich die Antigravity-Gegenlesung gelesen. Der Abgleich steht darunter.

| # | Schritt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| A.1 | Eingänge: q ≤ g + d, dim ker(π b₀\|K′) = g + d, Θ auf T injektiv, Z ⊆ F^Ω, Z ∩ K′ = 0, dim C = 3m + g + d | Astra-A §1; RP (1), (3) | trägt | übernommen. C = K′ ⊕ Z ist Lean (`decomp_gen`, wie bei m = 10). |
| A.2 | F^Ω ⊆ C, K′ ∩ F^Ω = 0, Z = F^Ω, \|Ω\| = 12, \|Y\| = 42, B ⊕ b₀B = F^Y | Astra-A §2, erster Absatz | trägt | nachgerechnet. Das ist der Schritt 1.10 bei m = 10, mit m = 11. |
| A.3 | Die Klassen [b⊗q] auf Ω sind eine Basis von E/V | Astra-A §2 | trägt | nachgerechnet. Der Annullator von V = Zeilenraum der z ist genau T = ker(J³ → S), dim m + 1. Die Paarung mit b⊗q ist Θ. |
| A.4 | Die drei Pfadkoeffizienten z, b⊗q + a⊗p, b⊗p liegen in V | Astra-A §2, zweiter Absatz | Lücke schließbar | hergeleitet. Astras Begründung („Spalten in K′, also feste lineare Bilder von z in V“) gibt nur lineare Bilder im **Umgebungsraum**. Spalten in K′ = Spaltenraum von Z heißt L = Z·M, also l_t = z_t M; daraus folgt nicht V·M ⊆ V. Gebraucht wird für jedes j ∈ T: ξ·(b⊗q + a⊗p) = Θ(j) + Σaᵢπ(jᵢ) = 0 und ξ·(b⊗p) = Σbᵢπ(jᵢ) = 0. Das sind genau `brentU = 0` und `brentQ = 0` (Lean `zero_d_brentU`, T-69, und `zero_d_brentQ`, T-70′, bei d = 0 mit `FiberProp`, jede Charakteristik). Dasselbe sagt AF (11)/(19), das Astra in §1 als Eingang führt. Die Lücke ist also durch Lean geschlossen. Es fehlt nur der Verweis. |
| A.5 | Binäre Farben; [Q⊗R(P)] ist eine Basis; V ist über F₂ definiert | Astra-A §2, dritter Absatz | trägt | Wie m = 10, 2.1 und 2.2. Mit A.4 ist V = Spann aller Farbauswertungen. Diese sind bis auf einen Skalar je Stelle binär. |
| A.6 | Globale Farbzerlegung V = I₁ ⊕ I₂ ⊕ I₃; die Endpunktspanne der Farben sind direkt | Astra-A §2, letzter Absatz | trägt | nachgerechnet. Benutzt A.4: ev_c = s²I + stT + t²N bildet V in V ab. ev_c tötet I_a und I_b und wirkt auf I_c als Skalar ≠ 0, also im ev_c = I_c. Der Fall (s, 0) ist ausdrücklich behandelt. |
| A.7 | k ≤ 3w_c − r_c, w_c ≤ r_c, r_c ≥ ⌈k/2⌉; Defekt r_c − w_c ≤ 1, außer bei (m, k, r_c) = (11, 12, 9) | Astra-A §3 | trägt | nachgerechnet, auch für die Hilfsfälle k > m + 1 (`ungleichungen.py`). Astras `dimensions()` gibt nur k = m + 1 aus. Die Hilfsfälle haben Defekt 0 bzw. bei (12, 13) höchstens 1. |
| A.8 | Abstieg m → m − 1 über u ∈ D_{Pc} ∩ D_{Qc}: k′ = k − 3 + t, Rangsumme −2, Differenz +(t − 2); bei k′ = m bleibt die Direktheit | Astra-A §3 | trägt | nachgerechnet. Auch nachgerechnet: Kein R verschwindet nach der Projektion an einem Punkt, sonst wäre eine Basisklasse null. |
| A.9 | Anker m = 8: w_c = r_c, keine Schnitte | Astra-A §3 | trägt | nachgerechnet. Kontraktion mit Formen, die P annullieren. |
| A.10 | e_c = 0 bei Defekt ≤ 1; im Ausnahmefall e_c ≤ 1 | Astra-A §3, letzte zwei Absätze | trägt | nachgerechnet. Rang 1 der Kontraktion führt auf u_Q = u_{P+Q} ∈ D_{Qc} ∩ D_{(P+Q)c}. Im Ausnahmefall bestimmt die feste Spaltenmatrix von K den Punkt P und alle Koeffizienten außerhalb von P. Die Teilsummen s_Q sind ≠ 0, weil die Basistensoren an Q unabhängig sind. |
| A.11 | b ≥ 2 + (k − m − 1) + 2l − Σe_c, Σr_c ≤ 2m − 1 − 3l | Astra-A §4 | trägt | nachgerechnet. |
| A.12 | Eine Nichtnullrelation lässt höchstens eine Gerade aus | Astra-A §4 | trägt | nachgerechnet. Ergänzung (hergeleitet): Eine binäre quadratische Form mit q(eᵢ) = q(eᵢ + eⱼ) = 0 hat alle sechs Koeffizienten null. Das Verschwinden an allen sieben Punkten gibt also das Nullpolynom, und B(v, w) ist wirklich alternierend. Die vier Normalen außerhalb des Büschels durch P₀ summieren sich zu 0. |
| A.13 | Minimale Rangsummen 11 und 14, also b ≤ 2; Hilfsfälle unmöglich; bei k = m + 1: b = 2, l = 0, Σr_c = 2m − 1 | Astra-A §4 | trägt | nachgerechnet (`ungleichungen.py`, eigene erschöpfende Suche). |
| A.14 | Ausnahmefall (6, 6, 9) mit e_c = 1 | Astra-A §4, letzter Absatz | trägt | nachgerechnet. ι_c ist surjektiv auf ⊕_P D_{Pc}, der Kern hat genau Dimension 2. Drei getroffene Punkte geben drei disjunkt getragene Kernvektoren. |
| A.15 | 14 ≤ S ≤ 3k − D = m + 4, bei A₁₁ also S ∈ {14, 15} | Astra-A §5 | trägt | nachgerechnet. dim B_{Pc} ist höchstens die Dimension des lokalen Kerns. |
| A.16 | Zusammenfassung gleicher Rahmen: N ≤ M und N ≥ S − 3 | Astra-A §5 | trägt | nachgerechnet: 2N − 3 ≤ D′ ≤ 3N − S. Die Direktheit aller P ⊗ D_{Pc} vor dem Streichen braucht e_c = 0 und die Farbdirektheit. Beides liegt hier vor. |
| A.17 | Endlicher Test: S = 14 hat keine Belegung, S = 15 nur Belegungen mit M = 11 < 12 | Astra-A §6 | trägt | nachgerechnet, zwei Wege. (i) `test.py` neu ausgeführt, Ausgabe zeichengleich. (ii) Eigene Zählung `a11_rahmen.py`, ohne Normierung durch GL₃ und ohne Farb- oder GL₂-Reduktion, die besondere Stelle an jedem der sieben Punkte: S = 14 hat 0 Belegungen, S = 15 hat 1008 Belegungen, alle mit M = 11. Die Null bei S = 14 stimmt auch mit meiner m = 10-Zählung überein. |
| A.18 | Positivkontrolle am HK-50er | Astra-A §6 | trägt als Programmtest | Neu ausgeführt. Sie prüft die Pfad- und Ergänzungsrechnung, nicht die A₁₁-Schlüsse. |

**Abgleich mit der Antigravity-Gegenlesung (danach gelesen).** Antigravity urteilt in allen Zeilen „trägt“. In der Sache stimmen wir bis auf A.4 überein. Antigravity übernimmt dort den Schritt „Spaltenraum in K′, also T, N: V → V“ ohne den fehlenden Teil. Das Urteil ändert sich nicht, weil Lean ihn liefert, aber die Begründung muss auf `zero_d_brentU`/`zero_d_brentQ` verweisen. Die Anmerkung, dass `dimensions()` die Hilfsfälle nicht ausgibt, habe ich ebenfalls (A.7).

### Teil 1c: Ausschluss von E₁₁

| # | Schritt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| E.0 | Eingänge: dim S = 21, dim C = 34, dim H = 4, V₀ = 0, Θ auf T injektiv, Z ⊆ C ∩ F^Ω, Z ∩ S = 0, q_Ω ≤ 1; K35a | Astra-E §1; RP (1), (3) | trägt | übernommen. K35a ist Lean (`degree_one_independent`, `SlopeGrowth.lean`). Für E₁₁ gilt g = 0, also K′ = S. |
| E.1 | Dot-1 (Fano-Gram-Filtern) | Dot-1 §§0–4 | trägt (nicht benötigt) | Kein logischer Eingang der Schlusskette. Astra-E §1 übernimmt daraus nur Ideen (Kubik, Momentmatrix, Farbschnitte) und leitet die benutzten Schlüsse neu her. Tupelfilter, Kreuzverhältnistest und Gram-Ausschlüsse setzt Astra-E ausdrücklich nicht voraus. Dot-2 benutzt Dot-1 nicht. Programm neu ausgeführt, Ausgabe gleich. Die Kubikidentität aus §2 habe ich nachgerechnet (siehe E.2). Den Rest von Dot-1 habe ich nicht geprüft. |
| E.2 | Kubikbudget: \|Ω\| = 12 + u + d_Ω + q_Ω, ℓ₀ = d_Ω + q_Ω − u, u ≤ 2, J ∩ F^Ω = 0; a× auf H³ injektiv, Z₄ = Σnᵢ H hat Rang 12, λ⁻¹Z₄ ⊆ HP₃ ∩ F^Ω; der formale quadratische Kern von J ist das Bild von T ⊗ P₁ (dim 32). Folgerung: (k, L, u) ∈ {(10, 18, 2), (11, 21, 0), (11, 21, 1), (11, 21, 2)} | Astra-E §2 | trägt | nachgerechnet. (p′ + zq′) × (p′ + zq′)^{[2]} = z(1 + z)(p′ × q′), also n/λ = const·(a × a^{[2]}), kubisch in a. HP₂ ⊆ HP₃ wegen a₀ = 1, daher dim HP₃ ≥ L − u + 12. Bei m = 11 ist T = a × H³, also t = 0, und G₀P₂ trifft HP₃ nur in 0. 34 ≥ 66 − 3k − u ergibt die Liste. Die Programmfunktion `budgets` gibt dieselbe Liste aus. |
| E.3 | k = 10 entfällt: Σ dim D_P = 16, ∩ D_P = 0; b = 2; Rang 13 auf jeder Ebene; u(h) = w(h) = 0; Widerspruch zu Θ | Astra-E §3 | trägt | nachgerechnet. dim(HP₃)_Y = Σ dim D_P und dim(HP₂)_Y = Σ dim D_P − dim ∩ D_P (Auswertung von Quadriken und Kubiken an den Fano-Punkten, Ränge 6 und 7). Der b ≤ 2-Schritt: Q₁R₁ + Q₂R₂ ist formal ≠ 0 und läge im Spann der drei Fano-Kubiken, im Widerspruch zum Rang 12 der nᵢH. Den Rang 13 und den Fünferkern habe ich selbst gerechnet (`e11_ebene.py`). Kürzer als im Text, hergeleitet: Bei m = 11 und t = 0 hat T keine G₀-Komponente. Liegt a × j in (HP₂)³, muss daher die G₀-Komponente von j null sein, sonst gäbe es eine formale lineare J-Relation mit G₀-Anteil. |
| E.4 | k = 11: kein S-Vektor mit linearem Annullator; bei u = 2 sind die rechten Y-Räume W_P fest und binär; D ⊋ {T_h}; dim D = 5 | Astra-E §4, Absätze 1–5 | trägt | nachgerechnet. Ergänzung, hergeleitet: Aus V_Y = Spann der Y-Auswertungen folgt an jedem Punkt span{q_t} = span{q_t, p_t}. Erst damit ist „(a × j)_Y = 0 ⇔ j ∈ D“ richtig, denn D verlangt auch die p-Zeilen. Das d-Argument (endliche Liste, Eigenrichtungen des Basiswechsels) habe ich Zeile für Zeile nachvollzogen. |
| E.5 | Symmetrische Matrix M mit Spalten in D; Rang 2 ist unmöglich; Rang 1 führt zum Sonderfall | Astra-E §4, Absätze 6–7 | trägt | nachgerechnet: 15 > 33 − 19 = 14, also existiert ein symmetrisches M, und auf W_P ist M ∝ PPᵀ. Bei Rang 2 vernichtet ein lineares Vielfaches von h die Y-Seite (Widerspruch zu K35a). |
| E.6 | Rang 3, d binär: „die beiden Spalten Mx, My sind an Ω-Stellen parallel zu A(s, t)“, daraus c = 0 und ein Widerspruch zu den Normalenspalten | Astra-E §4, Absatz 8 | **Lücke offen** | hergeleitet. Mx = T_{h_x}, und T_h(sq + tp) = s·a h + t·p(h). Damit gilt (sa + tb) × T_h(sq + tp) = st·u(h) + t²·w(h) (Charakteristik 2). Parallelität heißt also u(h_x) = w(h_x) = 0 (ebenso für h_y) an jeder solchen Ω-Stelle. Der Text begründet das nicht. Was ich zeigen kann: u(h) = φ(h)·(a × j₁) mit j₁ ∈ D ∖ H, und auf ker φ ist w(h) = ψ(h)·(a × j₁). Die gemeinsamen Nullstellen von u und w bilden also einen Raum der Dimension ≥ 2. Liegt span(h_x, h_y) darin, ist die Stelle geschlossen. Das habe ich nicht gezeigt, und ich sehe keinen Grund dafür. Dieser Unterfall tritt nur bei u = 2 auf. |
| E.7 | Rang 3, d nicht binär: Die Kubikspalte B(a × a^{[2]}) zwingt B skalar; Widerspruch zu dim D = 5 | Astra-E §4, letzter Absatz | trägt; **nicht abschließend geprüft** | übernommen. Gelesen ja, Zeile für Zeile nachvollzogen nein. Der benutzte Rangtest „sechs feste Fano-Punkte, Rang 8“ läuft in `budgets` mit. |
| E.8 | Sonderfall u = 2 (j auf Y nur an einem Punkt): l ≤ 5 + b führt zu R = (X, Y, 0, 0), j = Xh₁ = Yh₂; Projektion auf fünf rechte Koordinaten; 117 Paare → 33 → 48 Pfadebenen, alle mit Ausgabedefekt | Astra-E §5 | trägt; **nicht abschließend geprüft** | Die Zählung in §5 (Absätze 1–3) habe ich überschlagen, nicht vollständig. Programm neu ausgeführt, Ausgabe gleich. Nicht geprüft habe ich, ob die zugelassenen Y- und Ω-Produkte der Projektion alle wirklich möglichen umfassen. Davon hängt ab, ob „kein Treffer“ ein Ausschluss ist. |
| E.9 | u ≤ 1 ⇒ d_Ω = q_Ω = 1 | Astra-E §6, erster Absatz | trägt | nachgerechnet. u(h) ≢ 0 (sonst p(h) = bh auf Ω, Widerspruch zu Θ). Die Komponenten von u(h) liegen in ℒ und haben Rang ≥ 2, also dim ℒ = d_Ω + q_Ω = 2. |
| E.10 | u = 0 entfällt | Astra-E §6 (Momentspalten, 651 Flachs) | trägt | Zwei Wege. (i) Astras Rechnung, neu ausgeführt. (ii) Hergeleitet und unabhängig davon: Bei k = 11, L = 21 liefert Dot-2 §2 den Vektor U₀ = 𝒬(a)·h. Er ist ≠ 0, verschwindet auf Y und liegt in S. Also ist U ≠ 0. |
| E.11 | Erster Fehlerraum eindimensional, B = 1, Momenttest auf der Annullatorgeraden (4 bis 6 Faktoren), §7 | Astra-E §6, Absätze 2–5; §7 | nicht benötigt | Dot-2 leitet die Eindimensionalität selbst her (§3) und benutzt den Momenttest nicht. Nicht geprüft. |
| E.12 | Datensatz (11, 21, 1, 1, 1): J = HP₁, S = HP₂, C = HP₃, \|Ω\| = 15, \|Y\| = 39, S_Y = C_Y, Σ dim D_P = 20, ∩ D_P = 0 | Dot-2 §1 | trägt | nachgerechnet, wie in E.3. Dazu nachgerechnet: Die Komponenten von u(h) = a × p(h) + (a × b)h und w(h) = b × p(h) liegen in S. Mit Γ′(aᵢ ⊙ Qy) = 0, Γ′(aᵢ ⊙ Py) = Γ′(bᵢ ⊙ Qy) = eᵢyᵀ und Γ′(bᵢ ⊙ Py) = 0 heben sich die Terme paarweise auf. |
| E.13 | Übergang (1): R hat Rang ≥ 2; die Kerne in Grad 2 und 3 sind die Vielfachen von R (3 bzw. 6); kein S-Vektor mit linearem Annullator; A_P = D_P + F₀; bei Rang 2 ist der Nullpunkt binär und R = (X, Y, 0, 0); 𝒬 = R(**X**^{[2]}) erzeugt genau U | Dot-2 §2 | trägt | nachgerechnet. F₀ ↪ ⊕ A_P/D_P, mit Budget 21 bzw. 22. 𝒬(P) = R(P) an binären P, also verschwindet 𝒬 auf Y. (X², Y²) ist kein lineares Vielfaches von (X, Y). |
| E.14 | Übergang (2): dim ℒ = 2, ℒ_Y sitzt an einem Punkt P₀; D·U₀ + E·f = 0, E \| R ∧ 𝒬, Rang 3 unmöglich, E = X; f = D(X + Y)h₁, U₀ = X(X + Y)h₁; X(P₀) = 0; Fehlersyzygien eindimensional; X(p(h)) = 0 an P₀ | Dot-2 §3 | trägt | nachgerechnet, einschließlich: X ∣ (B − DY) modulo X, weil R mod X = (0, Y, 0, 0) ≠ 0. Aus der zweiten Komponente folgt B″ = 0 und damit (D′, E′) ∝ (D, X). |
| E.15 | Übergang (3): Tabelle der Y-Träger von j, k, i für q- und p-Zeilen; die drei Formen sind ≠ 0 und einzeln binär | Dot-2 §4 | trägt | nachgerechnet, Fall für Fall (Punkte mit X = 0/Y = 1, X = 1/Y = 0, X = Y = 1, C und P₀). Einfacher als im Text, hergeleitet: Dass j auf seinem Paar ≠ 0 ist, folgt schon aus (X + Y)(a)h₁ ≠ 0 in J (K35a) und J → J_Y injektiv. Binarität: Der Lösungsraum ist durch binäre Bedingungen definiert und hat Dimension ≤ 1 (z ↦ X(a)z ∈ U ist injektiv, dim U = 1). |
| E.16 | Übergang (4): Nach dem Zurückskalieren ist U über F₂ definiert, also gleiche F₁, F₂, F₃ an allen aktiven Stellen, ohne die drei Skalare gleichzusetzen; Einschränkung auf ⟨2,2,3⟩; inaktive Typen; Quotient der Dimension 12 mit drei Zielrichtungen; höchstens zwei zulässige Permutationen | Dot-2 §5 | trägt | nachgerechnet, zwei Wege. (i) Dots Prüfer neu ausgeführt, Ausgabe gleich. (ii) Eigene Zählung `e11_projektion.py`: alle 4⁵ Tupel von Linearformen, eigene Tensor- und J₂-Kodierung. Ergebnis: 106 inaktive Tupel mit Spannrang 12 (15 mit den Zielen), 216 Tripel, dieselben Muster (87/96/33), 0 Überlebende. Das Argument benutzt nur notwendige Bedingungen (Obermenge der Produkte), ist also als Ausschluss richtig herum. |
| E.17 | R_{F₂}(⟨3,2,11⟩) = 55 | Dot-2 §6 | trägt bedingt | hergeleitet aus 1a, 1b, 1c. Bedingt auf E.6–E.8 und auf die übernommenen Eingänge. Die obere Schranke 55 ist binär (Hopcroft–Kerr bei m = 11, Opus Anhang A1). |

**Was die Kette insgesamt zeigt (hergeleitet aus den Tabellen).** Angenommen, über F₂ gibt es eine Zerlegung der Länge 54. Dann liegt sie in A₁₁ oder E₁₁ (1a). A₁₁ ist ausgeschlossen (1b). Bei E₁₁ bleiben nach Astra-E §§2–3 und §6 und E.10 nur (k, L, u) = (11, 21, 1) mit d_Ω = q_Ω = 1 und der Zweig u = 2. Der erste Fall fällt nach Dot-2. Der Zweig u = 2 fällt nach Astra-E §§4–5, aber mit der offenen Stelle E.6 und den nicht abschließend geprüften Teilen E.7 und E.8. Übernommen sind die Rahmenaussagen aus RP (1), (3) (q ≤ g + d, dim ker(π b₀\|K′) = g + d, Θ injektiv, dim C) und K35a. Lean deckt davon K35a, `decomp_gen`, die Fehlerfreiheit bei d = 0 und die Bausteine aus 1.4. Geprüft im Sinn des Protokolls ist nichts davon.

---

## Teil 2: Was sich ergibt

1. **vermutet.** Astras Abstiegsbeweis deckt nach Astra-A §6 auch A₁₀ (Zeile S = 14, ohne L). Für m = 10 entfiele damit die Dreieckskopplung (8) aus C16, die ich dort als schwächstes Glied genannt hatte. Es bliebe nur A.4, und das steht in Lean. Lohnend wäre eine kurze Notiz, die das für m = 10 ausdrücklich durchgeht.
2. **vermutet.** Die offene Stelle E.6 ist eng. Zu zeigen ist, dass span(h_x, h_y) in der gemeinsamen Nullstellenmenge von u und w liegt, oder dass dieser Unterfall anders entfällt. Ein Weg könnte Dot-2s Technik sein. Bei u = 2 mit binärem Nullpunkt von R gilt nach meiner Rechnung weiter E = X, und die Form j bleibt einzeln binär (X(a)z ∈ span U₀ folgt modulo X). Für k fehlt aber die Schranke dim ≤ 1. Eine gezielte Nachfrage an Astra zu Absatz 8 von §4 wäre der billigste nächste Schritt.
3. **vermutet.** Die Schritte nach den Rahmenaussagen sind für Lean klein. Dot-2 §5 ist eine endliche Aussage über 216 Tripel binärer Quadriken (`decide`). Dot-2 §§2–4 sind lineare Algebra über formalen Polynomspalten vom Grad ≤ 3. Der A₁₁-Test (A.17) ist eine endliche Fano-Aufzählung. Den größten Formalisierungsaufwand machen Astra-A §§3–4 (Abstieg) und die übernommenen RP-Eingänge.
