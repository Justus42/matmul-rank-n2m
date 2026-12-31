Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-gegenlesung-14-8-eingaenge · Gegenlesung der offenen Eingänge der 14.8-Kette

**Übernommen.** Lesestand: `main` bei Commit `ec99282` (Merge #2226). Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-14-8-eingaenge.md`. Hintergrund: `opus-gegenlesung-astra-vh-14-8.md` (insbesondere Schlusszeile, §5 und Präzisierungen P1–P5), `opus-gegenlesung-14-8-teil.md` (**GT**), `opus-gegenlesung-14-8-zwei.md` (**GZ**), `antigravity-gegenlesung-14-8.md` (**GA**). Geändert wird nur diese Datei. Keine Fremdmodelle, keine Subagenten.

Abkürzungen (alle unter `erkundung/char2-allgemein/`, sofern nicht anders angegeben): **DV** `chatgpt-14-8-d-vier.md`, **DVR** `chatgpt-14-8-d-vier-rest.md`, **CX** `codex-14-8-schluss.md`, **D** `chatgpt-14-8-bueschel.md`, **DE** `chatgpt-14-8-d-eins.md`, **UZ** `chatgpt-14-8-u-zwei.md`, **B** `chatgpt-bueschel-14-7.md`, **D2** `opus-14-8-d2.md`, **KO** `opus-14-8-kopplung.md`, **S7** `opus-14-8-siebener.md`, **S8** `opus-14-8-sat8.md`, **AS** `../moonshots/astra-vh-14-8.md`, **OV2** `opus-vh-14-8-injektiv.md`, **A2W** `chatgpt-a2-webs-f2.md`, **KN** `../moonshots/chatgpt-n2m-moonshot-kubikpreis-nacht.md`.

Kennzeichnung jeder Aussage: **hergeleitet** (Schritt für Schritt nachvollzogen), **nachgerechnet** (durch Prüferläufe oder eigenes Skript bestätigt), **übernommen** (mit Quelle, nicht neu hergeleitet), **vermutet** (nicht belegt). Die Urteilsspalten nutzen ausschließlich „trägt“, „trägt mit Präzisierung“, „trägt nicht“.

## Teil 1: Urteil

### Kurzübersicht

| Punkt | Gegenstand | Urteil | Belegart |
|---|---|---|---|
| (a) | DV §2: Sättigung, 14-dimensionale Hyperebene, `register/f4-high.txt` (1784 Zeilen) | **trägt** | hergeleitet, nachgerechnet (relativ zu D §2.1 und DV §1.2) |
| (b) | DV §6.3: binäre Normalform (7) und `canonical.py` | **trägt mit Präzisierung** | hergeleitet (relativ zu DV §2) |
| (c) | DV §8.2: gelockerter Punktpreis, `h = 6`-Register, 20 Bahnen bei `u = 1` | **trägt mit Präzisierung** | hergeleitet, nachgerechnet |
| (d) | CX §2: zwei rohe Kanäle im Siebenerraum (`c = 3` linear, `c = 4` bei `u = 1` ausgeschlossen) | **trägt mit Präzisierung** | hergeleitet (relativ zu DV §1.1, D §2.1, B §2.1–2.2) |
| (e) | Opus' Präzisierung P2: Deckung von H2 durch `h = 6` und Scheiterstellen der OV2-Gegenmodelle | **trägt** | hergeleitet, nachgerechnet |
| (e′) | Abdeckung der 84 Zeilen aus KN §§7–10 durch die ältere Kette (nicht gegengelesen) | Ja, abgedeckt (über DV §5, DVR §2, CX §4, D2 §4) | nachgerechnet, übernommen |
| (f) | Prüferordner `chatgpt-14-8-d-vier/` und `codex-14-8-schluss/`: `run.sh`, Rückgabecode, Laufzeit, Referenzen | **trägt** | nachgerechnet |

---

### (a) DV §2: Sättigung, 14-dimensionale Hyperebene und `register/f4-high.txt`

**Urteil: trägt** (relativ zu den übernommenen Eingängen D §2.1 mit GT-K1 und DV §1.2).

- **Übernommen.** Spezialisierung bei `v = (1, ω)` (`ω² + ω + 1 = 0`): `dim H(ω) = 5`, `k_H(ω) = 14`, eindeutige Zeilenrelation `R` vom Rang 3 über `F₄` (D §2.1, GT-K1). Ferner `dim B_pur = 23` binär fest und `V_H ⊆ V_sat` (DV §1.2).
- **Hergeleitet (`DV §2.1`, 14-dimensionale Hyperebene).** Nach einem `F₄`-Basiswechsel der fünf Labelkoordinaten (die äußeren Koordinaten `A = F₂³` bleiben binär) lautet `R = (X₀, X₁, X₂, 0, 0)`. Damit ist `X_{F₄} = {(x₁, …, x₅) ∈ A⁵ : (x₁)₀ + (x₂)₁ + (x₃)₂ = 0}` 14-dimensional über `F₄`. Für jeden binären Fano-Punkt `p ∈ F₂³ \ {0}` liegt `p ⊗ l` genau dann in `X_{F₄}`, wenn `l ∈ D_p^max := {l ∈ F₄⁵ : p · l_{1..3} = 0}` (`dim = 4`).
- **Hergeleitet (Formel (3) und Normierung zweier voller Punkte).** Die sieben Fano-Quadriken `p ⊗ p` haben über `F₂` und damit auch über `F₄` genau eine Relation (`∑_p p ⊗ p = 0`), also gilt für jedes `V′ ⊇ H(ω)` mit `B_pur ⊗ F₄ ⊆ B(V′)`:
  \[
  \dim B(V') = 28 - \sum_p \delta_p - I, \qquad \delta_p = 4 - \dim D_p(V'), \qquad I = \dim \bigcap_p D_p(V') \ge 0.
  \]
  Aus `dim B(V′) ≥ 23` folgt `∑_p δ_p + I ≤ 5`, also mindestens zwei volle Punkte (`δ_p = 0`) in `B_pur`. Da `GL₃(F₂)` 2-transitiv auf `F₂³ \ {0}` wirkt, lassen sich zwei feste volle Punkte von `B_pur` einmalig auf `1, 2` schicken; ein anschließender `GL₅(F₄)`-Wechsel stellt `R = (X₀, X₁, X₂, 0, 0)` wieder her, ohne die binären Punkte zu bewegen. Weil `B(H(ω) + G) ⊇ B_pur` für jedes `G ∈ V_sat`, sind dieselben zwei Punkte `1, 2` für alle `G ∈ V_sat` zugleich voll (`r₁ = r₂ = 0`).
- **Hergeleitet (Kodierung `sat/pure_space.py`, `gen.py`, `enum.cpp`, `sat.cpp`, `joint.cpp`, `classify.py`).**
  - `Hom_{F₄}(X_{F₄}, A_{F₄}) / H(ω)` hat Dimension `42 − 5 = 37` und wird in `pure_space.py` als 45 Matrixeinträge (fünf `3×3`-Blöcke `pos(i, j, k) = 9i + 3j + k`) modulo den drei `a ⊗ R`-Vertretern und den fünf Skalarmatrizen `M_i = I₃` kodiert (`assert len(base) == 8`).
  - `opts[p]` erfasst alle Rangschranken `r_p = 0` (beide Zeilen null), `r_p ≤ 1` (alle fünf `F₄`-Annullatorgeraden: `r + t·s = 0` für `t ∈ F₄` sowie `s = 0`) und `r_p ≤ 2` (keine Gleichung), mit `r₁ = r₂ = 0` und `∑_{p=3}^7 r_p ≤ 5`. Jeder Vektor `G` mit `∑ δ_p(H + G) ≤ 5` erfüllt mindestens eine Zellenkonfiguration.
  - `enum.cpp` durchläuft für jede Basis in `cells.txt` jeden projektiven Vektor exakt einmal (Normierung auf die höchste nichtnullige `F₄`-Koordinate; `vs[i] ^ x` ist stets ungleich null). `b` enthält `pack(p+1)` plus bis zu 2 Gleichungen (`ct ≤ 3`, `30 ≤ 32` Bits in `uint32_t`). `canon` liefert die eindeutige reduzierte Zeilenstufenform. `sat.cpp` berechnet `B = 35 − |es| − (5 − rk(es)) = 28 − ∑ δ_p − I` und `d = dim V_sat(F₄) − 5` über `forms[p][j][i]`.
  - **Hinweis zur Körperwahl (hergeleitet).** `V_sat` wird in `sat.cpp` über `F₄` berechnet. Da `B_pur` binär ist und `H(ω) ⊆ V_H ⊗ F₄ ⊆ V_sat(F₂) ⊗ F₄ ⊆ V_sat(F₄)`, liefert die `F₄`-Rechnung eine sichere Oberhülle für die binären Masken und `dim V_H ≤ dim V_sat(F₄) ≤ 8`.
  - **Vollständigkeit des 24er-Schnitts (`DV §2.3`, `joint.cpp`).** Gilt `dim V_sat ≥ 7`, gibt es modulo `H(ω)` zwei unabhängige `G, G′ ∈ V_sat`. Besitzt eines `B(H+G) = 23`, ist `B(H+G) = B_pur` und damit `d ≥ 2` bereits in `sat-high.txt`. Andernfalls haben beide `B = 24` (höherer Wert tritt in `enum.cpp` nicht auf), jeweils mit Sättigungszuwachs `d = 1` (alle 2605 Masken in `sat-high.txt`). Der punktweise Schnitt `B(H+G) ∩ B(H+G′)` (in `joint.cpp`: Vereinigung der Annullatorzeilen `v ++ w`) enthält `B_pur` (`dim ≥ 23`) und kann nicht `dim = 24` haben (sonst läge `G′` im eindimensionalen Sättigungsraum modulo `H` des ersten). Also hat er exakt `dim = 23` und `d ≥ 2`. `joint.cpp` testet alle Paare der 2605 Masken und findet keine neue Maske über die 1784 hinaus (`pair compatible 6024 unique total 1784`).
  - **Rang-eins-Zählung (`DV §2.4`, `classify.py`).** Ein `a φ` mit binärem `a = p` liegt genau dann in `V_sat`, wenn `φ ∈ L_p^right = ann_X(∑_{q≠p} B_q)`. Für nichtbinäres `a` muss `φ` alle `B_q` annihilieren; solches `φ` liegt in jedem `L_p^right`, und die binären `p` spannen `A` auf. Daher ist `span{p ⊗ L_p^right} mod (A ⊗ ⟨R⟩)` exakt der gesamte Rang-eins-Spann.
- **Nachgerechnet.**
  - Eigenes Python-Skript gegen `register/f4-high.txt`: 1784 Zeilen, durchweg `B = 23`; 1456 Zeilen mit `d = 2` (`dim V_sat = 7`) und 328 Zeilen mit `d = 3` (`dim V_sat = 8`).
  - Unabhängiger Test von `GF(4)`-Multiplikation/-Inverser in `pure_space.py` und von `pure_space.null()` (Orthogonalität und Rang auf 20 Zufallssystemen).
  - Vollständige Neuberechnung von `(B, dim V_sat, codim ∑ B_p, sortierte dim L_p^right, dim Rang-eins-Spann, I)` für alle 1784 Zeilen von `f4-high.txt`; das Histogramm stimmt zeichengleich mit DV `ref.txt` (Zeilen 18–23) und DV §2.4 überein:
    - `(23, 7, 0, (0,0,0,0,0,0,2), 2, 2)`: 8
    - `(23, 7, 0, (0,0,0,0,0,1,1), 2, 2)`: 136
    - `(23, 7, 0, (0,0,0,0,1,1,1), 3, 1)`: 1280
    - `(23, 7, 0, (0,0,0,0,1,1,1), 3, 2)`: 32
    - `(23, 8, 1, (1,1,1,1,1,1,1), 3, 1)`: 320
    - `(23, 8, 1, (1,1,1,1,1,1,1), 3, 2)`: 8
  - Zudem im Lauf von `DV/run.sh` reproduziert (siehe Punkt (f)).

---

### (b) DV §6.3: Binäre Normalform (7) und `canonical.py`

**Urteil: trägt mit Präzisierung** (relativ zu DV §2 und D §2.1).

- **Hergeleitet.** Für die 144 Masken mit `dim V_sat = 7` und `dim D₂ = 2` (`8` mit gleichem Außenpunkt, `136` mit verschiedenen Außenpunkten) sei `V_H = V_sat`, `D₂ = ⟨G₅, G₆⟩` mit `G₅ = aφ₁`, `G₆ = bφ₂` und `X₀ = ker φ₁ ∩ ker φ₂`. Wegen `codim ∑ B_p = 0` sind `φ₁, φ₂` auf `X` unabhängig (`dim X₀ = 12`). Die Auswertung von `V_H / D₂` auf `X₀` ist injektiv (ein Element in `X₀` unter dem Kern von `V_H / D₂` wird von ganz `V_H` annihiliert, im Widerspruch zu `k_H(ω) = 14`). Daher hat `T₀ ⊂ A* ⊗ (V_H / D₂)` Dimension `15 − 12 = 3`.
- **Hergeleitet (Präzisierung 1: keine `u = 4`-Abhängigkeit).** Obwohl DV §6.3 unter der Überschrift `u = 4` steht, benutzt der Abschnitt weder `u = 4` noch reines `Y`. Er verwendet ausschließlich `V_H = V_sat`, `dim V_sat = 7`, `D₂`, `H(ω) ⊆ V_H ⊗ F₄`, `k_H(ω) = 14` und die eindeutige Rang-3-Relation `R` an `ω` (wie bereits in GA vermerkt).
- **Hergeleitet (Präzisierung 2: drei kurze implizite Schritte).**
  1. *`V_H / D₂ ≅ H(ω)` über `F₄`:* Es gilt `H(ω) ∩ D₂ = 0`, weil jedes nichtnullige Element in `D₂` Rang `≤ 2` besitzt; ein solches Element in `H(ω)` lieferte eine Zeilenrelation vom Rang `1` in `A* ⊗ H(ω)`, im Widerspruch zu `rk(R) = 3`. Deshalb vertritt `span(R, φ₁, φ₂) ⊂ A* ⊗ H(ω)` in `canonical.py` exakt den binären Raum `T₀`.
  2. *Binarität der rechten Faktoren:* `canonical.py` durchläuft alle `(4³−1)/3 = 21` projektiven Punkte von `T₀ ⊗ F₄` und stellt für alle 144 Masken fest: genau 3 Rang-eins-Linien `p_i ⊗ f_i`, deren äußere Faktoren `p_i ∈ A*` linear unabhängig und binär sind (`all(not (x & 42) for x in Rs)`). Da `T₀` binär definiert ist und der Frobenius-Automorphismus `x ↦ x²` die binären `p_i` festlässt, wird jede der drei Linien einzeln von Frobenius fixiert. Nach Skalierung über `F₄*` (Hilberts Satz 90) sind auch die `f_i` binär wählbar. Weil `R ∈ T₀ = ⟨p₀⊗f₀, p₁⊗f₁, p₂⊗f₂⟩` Rang 3 hat, müssen `f₀, f₁, f₂` linear unabhängig sein.
  3. *Unabhängiges Tilgen von `α_i` und `β_i`:* In der zu `(p₀, p₁, p₂)` dualen Basis `(e₀, e₁, e₂)` gilt `e_iᵀ F_i = α_i φ₁ + β_i φ₂`. Falls `a_i = 1`, verschiebt `F_i ↦ F_i + α_i G₅` nur den `φ₁`-Term und lässt `φ₂` sowie alle `e_jᵀ F_j` (`j ≠ i`) unverändert; analog tilgt `F_i ↦ F_i + β_i G₆` den `φ₂`-Term bei `b_i = 1`.
- **Hergeleitet (`canonical.py`).** Die Zeilen 26–37 bilden `L_p^right` korrekt inklusive `R`, sichern per Assertion `len(bs) == 3`, `len(Rs) == 3`, `m.rank(Rs) == 3`, Binarität von `Rs` und werten `Rs` auf den beiden Außenpunkten `pts` aus. Ergebnis laut DV `ref.txt` (Zeile 30) und `DV/run.sh`: `((3,3), True): 8`, `((2,2), False): 40`, `((2,3), False): 96`. Dies liefert exakt die 7 Residualmodelle von DV (7). Die drei Relationen in (7) haben disjunkte `e_iᵀ F_i`-Anteile, sind also unabhängig (`dim X = 17 − 3 = 14`).

---

### (c) DV §8.2: gelockerter Punktpreis, `h = 6`-Register und die 20 Bahnen bei `u = 1`

**Urteil: trägt mit Präzisierung.**

- **Hergeleitet (`h6lin/search.py` und `h6other/check.cpp`).**
  - `search.py` bildet alle 651 vierdimensionalen `Q ⊂ F₂^{3×2}` modulo `GL₃ × GL₂` (7 Bahnen; 2 scheitern an `F₄`-Korank `≠ 1`). Die Schranke `∑ dim K_p ≥ 9` folgt aus `B* = 36 − ∑ rk T(p) + rk span_p T(p) ≥ 23`, `rk T(p) ≥ 2` (`dim K_p ≤ 2`) und `rk span ≤ 6`. `HH = orth(S, 12)` modulo `qc` (dim 2) zählt sämtliche Konstantspalten bis Dimension `≤ 4` auf. Ergebnis: 1495 Tafeln.
  - `h6other/check.cpp` führt den universellen Brent-Test mit `Y_all` korrekt aus (`eq` für 4 Konstanten × 3 Koeffizienten + 4 bewegliche Koeffizienten, `swaprows` kehrt die `B`-Zeilentausch-Konvention um). Ergebnis: 564 Tafeln.
- **Hergeleitet (`h6other/full-output.cpp`).**
  - Verwendet `Y_all` (`Ytarget = dim(Y_all ∩ τ(E)) = Yall.rk − Ypath.rk ≥ 23`) und `rta = 42 − Ytarget` (also `19` bei `Ytarget = 23`, `18` bei `Ytarget = 24`; letzteres ist eine zulässige Relaxation gegenüber `19`).
  - Bitaufteilung in `z[3]`: Produktrest in Bits `0..23` (`216 = 3·64 + 24`), `ξ` (5 Bits, assertiert `< 32`) in Bits `24..28`, `chk`-Fehlerbits (höchstens 5 Bits, da `chk.size() == 6` übersprungen wird) in Bits `29..33`, Normalenabweichung `nd` (18 Bits) in Bits `35..52`. Keine Bitkollision.
  - `tryspace` testet alle von Gruppenschlüsseln erzeugten Unterräume der Dimension `≤ u` mit `rk(s, z) − rk(z) ≥ rta`. Da `U_r` vom Spann der tatsächlichen Schlüssel `{z_t : t ∈ Ω}` erzeugt wird, ist die Aufzählung vollständig.
- **Hergeleitet (`h6other/orbits.py` und `h6other/simcost.cpp`).**
  - `orbits.py` liest `product-reps.txt` (Kopie des 4-Spalten-`product-rest.txt` aus `h6other/check.cpp`, **nicht** `full-output-rest.txt`) und bildet die Bahnen unter `GL₃ × GL₂`, Relationsbasiswechsel, Konstantenbasiswechsel und Verschiebung `G_j ↦ G_j + F_c` (wie in DE/BL; GT §6.4). `key(T)` ist gegen diese Verschiebung invariant, weil sie in den dualen Relationszeilen die bewegliche Spalte auf eine konstante Spalte addiert.
  - `simcost.cpp` rechnet nur für `side = 0` (`u = 1`), entsprechend dem Text von DV §8.2. In `v[2]` belegt `path(x)` Bits `0..33` (`max k = 161 = 2·64 + 33`), der `1`-Bit-Schlüssel (`u = 1`) liegt auf Bit `34`. Keine Bitkollision.
  - `others[p]` enthält die `Y_all`-Pfade aller `q ≠ p`; `pp.dep` (bis `8`, da `dim wp[p] ≤ 4` und `h_p ≤ 4 + (4−u) = 8−u`) sucht das Minimum über alle abgeschlossenen lokalen Unterräume oberhalb von `forced`.
- **Hergeleitet (Präzisierung 1: Textformel vs. Code in `simcost.cpp`).** DV §8.2 schreibt `h_p ≤ dim L_p + 4 − u`, während `simcost.cpp` (Zeilen 196, 198) die schärfere Ungleichung `over = ∑_p max(0, P[p].cost − dim W_p*)` und `max(lower, 23 + over) ≤ 27 − u` abfragt. Sie ist ebenfalls korrekt: An jedem Punkt `p` gilt `k_P(p) + k_C(p) = dim B_p ≤ dim W_p*` und `P[p].cost ≤ h_p ≤ k_P(p) + 2k_C(p) + k_S(p) = (k_P + k_C) + (k_C + k_S)`, also `max(0, P[p].cost − dim W_p*) ≤ k_C(p) + k_S(p)`; Summation gibt `over ≤ C₃ + S₁ = 4 − u`, mithin `23 + over ≤ 27 − u`.
- **Hergeleitet (Präzisierung 2: Abhängigkeit von `j(U) = 0`).** Die Zeile `if (chk.size() == 6) continue;` in `full-output.cpp` und `simcost.cpp` schließt aus, dass `W_{G₀}, W_{G₁}` auf ganz `Y_all` verschwinden. Wie in Punkt (d) beruht dies bei `u ≤ 2` auf `j(U) = 0` (übernommener Eingang aus DV §1.1), nicht allein auf `K₀ = 0`.
- **Nachgerechnet (`register/h6-filter.tsv`, `register/h6-u1-punktpreis.tsv`, `DV/ref.txt`).**
  - `h6-filter.tsv`: 564 Zeilen (`u1`: 513 pass = 452 bei `B* = Ytarget = 23` und 61 bei `B* = Ytarget = 24`; `u2`: 560 pass = 498 + 62; `u3`: 564 pass = 502 + 62).
  - `h6-u1-punktpreis.tsv` (47 Bahnen, `diff -u` gegen `codex-14-8-schluss/data/h6-orbits.tsv` leer): 11 Bahnen mit `l = 17` (davon 1 mit `u1 = 0`, 10 mit `u1 = 1`), 36 Bahnen mit `l = 18` (davon 19 mit `u1 = 0`, 17 mit `u1 = 1`).
  - **Präzisierung 3 (Aufteilung der 20 bei `u = 1` ausgeschiedenen Bahnen).** Von den 20 Bahnen mit `u1 = 0` fallen **19** (alle mit `l = 18`; davon 18 mit `B* = Ytarget = 23` und 1 mit `B* = Ytarget = 24`, nämlich `(147, 1088, 65699, 131072)`) **bereits in `full-output.cpp`** (Ausgabelift im `Y_all`-Quotienten) und erreichen `simcost.cpp` gar nicht. Nur **1** Bahn (`(8274, 1024, 65536, 8224)`, `B* = Ytarget = 23`, `l = 17`) besteht `full-output.cpp` und fällt erst in `simcost.cpp` (`MIN 1 17 28 5 3 4 3 3 5 5`, `28 > 26`).
  - `DV/ref.txt` enthält keine `LARGE`-Warnungen (`LARGE POINT` / `LARGE BFS` treten nicht auf).
  - Alle 564 Zeilen von `h6-filter.tsv` bilden unter `orbits.py`'s `canon` konsistent (mit übereinstimmenden `B*` und `l`) auf die 47 Bahnen von `h6-u1-punktpreis.tsv` ab.

---

### (d) CX §2: zwei rohe Kanäle im Siebenerraum

**Urteil: trägt mit Präzisierung** (relativ zu DV §1.1, D §2.1 und B §§2.1–2.2).

- **Hergeleitet (Präzisierung 1: `K₀ = 0` vs. `j(U) = 0`, analog GZ K1).** CX §2 Absatz 1 schreibt: „Wegen `K₀ = 0` ist die rohe Hebung `D → K₁` eindeutig.“ Und CX §1 führt als Eingang an: „Die Beschränkung `T ↦ (T_t / κ_t)_{t ∈ Y}` hat Kern `P₁(z) K₀`.“ Wie schon GZ (Korrektur K1 zu UZ §3.2) festhält, folgt aus `T ∈ K₁` und `T_Y = 0` **nicht** automatisch `T ∈ P₁(z) K₀`. Die richtige Begründung lautet: Aus `T_Y = 0` folgt `T(v)_Y = 0`, also `T(v) ∈ Syz(U)`. Wegen **`j(U) = 0`** (für `u = 1, 2`, in CX §1 aus DV §1.1 übernommen) folgt `T(v) = 0`. Da `T` binär linear in `z` ist, gilt `T = 0`. Die Aussage zur Injektivität `D → K₁` und `d_Y = dim D ≤ dim K₁ ≤ 3` stimmt somit im Ergebnis, hängt aber wesentlich an `j(U) = 0`.
- **Hergeleitet (Rang 2 generisch und bei `ω`).** Die gewählte Basis `e₁, …, e_{d_Y}` von `D` ist binär linear unabhängig, bleibt also über jeder Körpererweiterung (`F₂(s)` und `F₄`) unabhängig. Wegen `κ_t(v) ≠ 0` auf `Y` sowohl generisch als auch bei `v = (1, ω)` sind `T₁(v)|_Y, …, T_{d_Y}(v)|_Y` über beiden Körpern unabhängig. Also gilt `H(v) = ker L(v)` exakt, und aus `h = 7, dim H(v) = 5` folgt `rk L(v) = 2` generisch und bei `ω`.
- **Hergeleitet (`d_Y = 3` ausgeschlossen).** Die drei Zeilen von `L(z)` sind als Polynomzeilen über `F₂` unabhängig (die Spalten von `(L₀, L₁)` spannen `D` der Dimension 3 auf). Ein Kreuzprodukt zweier rational unabhängiger Spalten liefert nach Division durch den ggT eine primitive homogene Linksrelation `r(z)` vom Grad `0, 1` oder `2`:
  - Grad `0`: widerspricht der binären Zeilenunabhängigkeit.
  - Grad `1`: nach `GL₃(F₂)`-Zeilenwechsel `r = (z₀, z₁, 0)`, also `L₁ = z₁ ρ`, `L₂ = z₀ ρ` mit konstantem `ρ ≠ 0`; dann `H(v) ⊆ ker ρ`, widerspricht der Minimalität von `V`.
  - Grad `2`: Spann der Einträge hat Dimension `1` (nicht primitiv), `2` (nach Zeilenwechsel zwei teilerfremde Quadriken `q₁, q₂` mit `q₁ L₁ + q₂ L₂ = 0`, also `L₁ = L₂ = 0`, Widerspruch) oder `3` (`r = (z₀², z₀z₁, z₁²)`, Koeffizientenvergleich gibt `L₁ = z₁ ρ, L₂ = z₀ ρ + z₁ σ, L₃ = z₀ σ`, also `H(v) ⊆ ker ρ ∩ ker σ`, widerspricht der Minimalität von `V`).
  Somit `d_Y = 2`.
- **Hergeleitet (`c = 3` linear, `c = 4` quadratisch).** Der Kern von `(L₀, L₁) : V → (F₂²)²` ist `{G ∈ V : L(G; z) ≡ 0} = {G ∈ V : W_G ≡ 0} = H₀` (wegen der linearen Unabhängigkeit von `e₁, e₂`). Also ist `(L₀, L₁)` auf `V / H₀` injektiv (`7 − c ≤ 4 ⇒ c ≥ 3`):
  - `c = 3`: Isomorphismus, liefert zwei linear bewegliche Generatoren.
  - `c = 4`: Bild ist eine Hyperebene `f(a) + g(b) = 0`. Auf `ker L(v)` gilt `(a, b) = (v₁ w, v₀ w)` mit `(v₁ f + v₀ g)(w) = 0`. Abhängige `f, g` zwängen `w` auf eine feste Gerade (`dim V ≤ 6`, Widerspruch); unabhängige `f, g` geben nach Basiswechsel `w = (v₀, v₁)` und damit einen primitiven quadratischen Erzeuger in `V / H₀`.
- **Hergeleitet (Präzisierung 2: Ausschluss von `c = 4` bei `u = 1` und bei `u = 2` mit festem `ξ`).** Aus B §2.1–2.2 liefern `M_j(v) = ∑_ν r_{ν, j}(v) G_ν(v) = ∑_{t ∈ Ω} ξ_t ℓ_t(v) (C_t)_{j,*}` bei festem binärem `ξ ≠ 0` drei homogene lineare binäre Transporterpolynome in `H(v)` mit Spurrelation `∑_j (M_j)_{j,*} = 0`. Wegen `R ≠ 0` (übernommen: `rk R = 3`) sind nicht alle `M_j` null, und wegen der linearen Unabhängigkeit der `3c` Zeilen von `H₀` können nicht alle drei `M_j` in `H₀ ⊗ F` liegen. Die Projektion eines `M_j ∉ H₀ ⊗ F` auf `V / H₀` (dim 3) ist ein nichtnulliges homogenes lineares Polynom in der eindimensionalen Geraden `H(v) / H₀`, die von einem primitiven quadratischen Polynom erzeugt wird; seine Koeffizienten spannten höchstens zwei Dimensionen in `V / H₀` auf (bzw. ein primitives Polynom vom Grad 2 kann kein nichtnulliges Polynom vom Grad 1 teilen) — Widerspruch. (Die Begründung ist sauber; expliziter Verweis auf `R ≠ 0` aus B §2.1 macht sie lückenlos.)

---

### (e) Opus' Präzisierung P2: Deckung von H2 und Scheiterstellen der OV2-Gegenmodelle

**Urteil: trägt.**

- **Hergeleitet.** Das lineare `h = 6`-Register der älteren Kette (DE §3, DV §5, DV §8.2) zählt alle vierdimensionalen Relationstafeln des Sechserraums ohne Einschränkung an `ker κ`. Nach Opus' Präzisierung P1 (`l = 18 − dim ker κ`) entspricht `l = 18` exakt dem injektiven Fall H2. Deshalb deckt die ältere Kette (über DV §8.2, CX §4, D2 und KO) H2 bei `h = 6` mit ab, obwohl AS §5 diese Zeile nicht aufführt.
- **Nachgerechnet (Abgleich aller 987 Zeilen von `opus-vh-14-8-injektiv/ref/ueberlebende.txt`).** Mit eigenem Skript (`conv_ov2` in die DE-Bitordnung und Kanonisierung über `orbits.py`'s `key`/`trans` gegen alle 47 Bahnen von `h6-u1-punktpreis.tsv`):

| OV2-Teilmenge | Zeilen | `B*` | `l` | `u1` in DV §8.2 | Lage in der älteren Kette |
|---|---:|---:|---:|---:|---|
| voll (`t = 2`), Preis 1, `r = 3` | 8 | — | — | — | quadratischer Zweig `c = 3, t = 3`; bei `u ≤ 2` ausgeschlossen (`K₀ = 0`, DE §1.2 / DV §8.1), bei `u = 3, 4` über 19er-Lift (UZ §6, DE §7, DV §5) |
| linear, Preis 1, `r = 3` | 267 | 22 | 18 | nicht im Register | scheitern an `b ≥ 23` (DV §1.2, `ε = 0`); sämtlich `min rk T(p) = 2, max rk T(p) = 4` |
| linear, Preis 0, `r = 2` | 3 | 24 | 18 | 0 | im Register; fallen bei `u = 1` schon in DV §8.2 (`full-output.cpp`) |
| linear, Preis 0, `r = 2` | 3 | 24 | 18 | 1 | im Register (u. a. **E6**); siehe unten |
| linear, Preis 1, `r = 2` | 12 | 23 | 18 | 0 | im Register; fallen bei `u = 1` in DV §8.2 (`full-output.cpp`) |
| linear, Preis 1, `r = 2` | 144 | 23 | 18 | 1 | im Register; fallen bei `u = 1` in D2 §4, bei `u = 2` in CX §4 / D2 §4 / KO §4 |
| linear, Preis 1, `r = 3` | 105 | 23 | 18 | 0 | im Register; fallen bei `u = 1` in DV §8.2 (`full-output.cpp`) |
| linear, Preis 1, `r = 3` | 360 | 23 | 18 | 1 | im Register; fallen bei `u = 1` in D2 §4, bei `u = 2` in CX §4 / D2 §4 / KO §4 |
| linear, Preis 1, `r = 4` | 25 | 23 | 18 | 0 | im Register; fallen bei `u = 1` in DV §8.2 (`full-output.cpp`) |
| linear, Preis 1, `r = 4` | 60 | 23 | 18 | 1 | im Register; fallen bei `u = 1` in D2 §4, bei `u = 2` in CX §4 / D2 §4 / KO §4 |

  Die 712 linearen Zeilen mit `B* ≥ 23` treffen **alle 36** Registerbahnen mit `l = 18` und **keine** der 11 Bahnen mit `l = 17`. Dies bestätigt Opus §5 unabhängig.
- **Nachgerechnet (Scheiterstellen von OV2 E6).**
  - *Lineares Gegenmodell E6* (`h₁ = [1, 2, 0]`, `h₂ = [4, 0, 8]`, `y₁ = [1, 1, 0]`, `y₂ = [4, 0, 4]`): ergibt exakt die Tafel `(81, 1024, 8226, 131072)` (`B* = 24`, `l = 18`, `u1 = 1`). Es besteht in DV §8.2 sowohl `full-output.cpp` (`r_τ = 18`, `ok = 111`) als auch `simcost.cpp` bei `u = 1` (`MIN 1 18 21 3 3 3 3 3 3 3`). In der älteren Kette scheitert es (übernommen aus `D2/ref/h6-tables.txt`, `KO §4`, `GA`, `Opus §5`): bei `(2,2,1)` in D2 §4 (`101 → 101 → 101 → 0`), bei `(2,2,2)` in D2 §4 (30 von 37 Räumen) und KO §4 (restliche 7 Zeugen an der Kopplung über `μ`), bei `(2,2,3)` in DVR §2 (`h6/point.cpp` / `colorhidden.cpp`, nicht gegengelesen) und bei `(2,2,4)` in DV §5 (`0/1495` am reinen Brent-Spann, nicht gegengelesen); für `a_Ω = 3` in DE §6 (`(1,2,1)`, `(1,2,2)`), DE §4 (`(1,2,3)`), R/Bl (`(2,1,1)`) und UZ §§4–5 (`(2,1,2)`, `(2,1,3)`).
  - *Volles Gegenmodell OV2 §5.3*: gehört zum quadratischen Zweig `c = 3` und fällt wie oben über `K₀ = 0` (`u ≤ 2`) bzw. DV §5 / DE §7 / UZ §6 (`u = 3, 4`) (übernommen).

---

### (e′) Vergleich mit den 84 Zeilen aus KN §§7–10 (ohne Gegenlesung)

KN (`chatgpt-n2m-moonshot-kubikpreis-nacht.md` §§7–10) wurde **nicht** gegengelesen. Die vier Enddateien `exterior-final-survivors.txt`, `moment-survivors.txt`, `color-survivors.txt` und `merged-survivors.txt` im Ordner `erkundung/moonshots/chatgpt-n2m-moonshot-kubikpreis-nacht/` sind zeichengleich und enthalten je **84** Zeilen (sämtlich linear, Preis 1, `a = 4`).

**Nachgerechnet.** Alle 84 Zeilen haben `B* = 23`, `l = 18` und `u1 = 1` (sie bestehen also alle den `DV §8.2`-Filter bei `u = 1`!). Sie fallen in genau **vier** kanonische Bahnen des `h = 6`-Registers (`h6-u1-punktpreis.tsv`):

| Bahnvertreter (`h6-u1-punktpreis.tsv`) | `B*` | `l` | `u1` | Zeilen (von 84) | `r` | Zulässige `u` in KN | Abdeckung in der älteren 14.8-Kette |
|---|---:|---:|---:|---:|---:|---|---|
| `(16469, 17664, 65536, 32928)` | 23 | 18 | 1 | 12 | 4 | `1, 2, 4` | `u=1`: D2 §4 (`190 → 7 → 0`); `u=2`: CX §4 (`300` Blocksätze, `0` Ausgaberäume); `u=4`: DV §5 (`0/1495`, nicht gegengelesen) |
| `(16529, 1024, 32808, 131072)` | 23 | 18 | 1 | 12 | 4 | `2, 3, 4` | `u=2`: CX §4 (`32 → 24`), dann D2 §4 (`32 → 2 → 0`); `u=3`: DVR §2 (nicht gegengelesen); `u=4`: DV §5 (`0/1495`, nicht gegengelesen) |
| `(8273, 1024, 16420, 131072)` | 23 | 18 | 1 | 24 | 3 | `4` | `u=4`: DV §5 (`0/1495`, nicht gegengelesen); außerdem `u=1`: D2 §4 (`53 → 44 → 0`), `u=2`: D2 §4 (`14 → 10 → 0`) |
| `(83, 1152, 65536, 33056)` | 23 | 18 | 1 | 36 | 4 | `2` | `u=2`: CX §4 (`300` Blocksätze, `0` Ausgaberäume); außerdem `u=1`: D2 §4 (`182 → 17 → 0`) |

**Antwort (nachgerechnet und aus den Quellen abgelesen).** **Ja**, die ältere 14.8-Kette deckt alle 84 Zeilen bei jedem in KN genannten zulässigen `u` ab (über die Bahnen `CX/ref/linear.txt`, `D2/ref/h6-tables.txt`, `DV §5` und `DVR §2`). Keine der 84 Zeilen fällt schon an `DV §8.2` (`u1 = 1` bei allen vieren); bei `u = 4` und `u = 3` hängt die Abdeckung an den noch nicht gegengelesenen Abschnitten `DV §5` und `DVR §2`, bei `u = 2` teils an `CX §4`.

---

### (f) Prüferordner `DV` und `CX`

**Urteil: trägt.**

**Nachgerechnet** (beide Läufe parallel auf derselben VM, `PYTHONSAFEPATH=1 sh run.sh`, `c++ -O3 -std=c++17`, Python 3.12):

| Ordner | Rückgabecode | Laufzeit (`real` / `user` / `sys`) | Ausgabe / Referenzvergleich |
|---|---:|---|---|
| `chatgpt-14-8-d-vier/` | `0` | `7m21.172s` / `7m6.666s` / `0m9.782s` | `Referenzvergleich identisch; (2,2,4): Rest leer; h6-Filter fuer u<=3: Teilregister.` |
| `codex-14-8-schluss/` | `0` | `4m31.545s` / `4m27.393s` / `0m1.090s` | `Referenzvergleich identisch. Beide Tupel bleiben offen.` |

Zusätzliche Dateiabgleiche (**nachgerechnet**): `diff -u chatgpt-14-8-d-vier/register/h6-u1-punktpreis.tsv codex-14-8-schluss/data/h6-orbits.tsv` ist leer (beide 48 Zeilen inklusive Kopfzeile). In `chatgpt-14-8-d-vier/ref.txt` treten keine `LARGE`-Meldungen auf. (Die längere Wandzeit gegenüber den Originalberichten erklärt sich durch den parallelen Lauf beider Skripte.)

---

**Offene Voraussetzungen für den bedingten Ausschluss von 14.8 bei `a_Ω = 3, 4`:** Die vier im Auftrag benannten Eingänge (`DV §2`, `DV §6.3`, `DV §8.2` samt `h = 6`-Register und 20 `u = 1`-Bahnen, `CX §2`) sind hier ohne „trägt nicht“ gegengelesen (mit den genannten Präzisierungen). Offen (ohne eigene Gegenlesung) bleiben weiterhin: **DV §1** (`ε = 0`, `b ≥ 23`, 23 reine Richtungen, Rang 27 an `ω`), **DV §3.3** (Nullfarbensatz, `h ≤ 7` bei `u = 1, 2`; ersatzweise A2W), **DV §§4–7** (Ausschluss von `(2,2,4)`, insbesondere `DV §5` für `h = 6, u = 4`), **DV §8.1** (Koeffizientenliste für `u ≤ 3`), **DVR** (gesamter `(2,2,3)`-Ausschluss, insbesondere `DVR §2`), **CX §§3–4** (Ausgabekriterium, Punktpreis und `linear.py`-Ausschlüsse im Suchcode von D2), sowie die schon in GT/GZ/GA als übernommen geführten Rahmen- und Profileingänge (darunter `D §2.1`, FA, GP, B-040) und — nur für AS' eigenen H1-Weg — **AS §§1–4** selbst.

---

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

1. **vermutet — Priorität für die nächsten Gegenlesungen (`DV §§1, 3.3, 5` und `CX §§3–4`).** Nachdem die vier Eingänge aus dem Auftrag gegengelesen sind, tragen für `a_Ω = 4` die noch nicht gegengelesenen Stellen **DV §1** (`ε = 0`, `b ≥ 23`), **DV §3.3** (Nullfarbensatz) und **DV §5** (Ausschluss des reinen `h = 6`-Zweigs, der u. a. `u = 4` bei allen 84 Kubikpreis-Zeilen abdeckt) sowie **CX §§3–4** (das `linear.py`-Modell, das bei den 84 Zeilen `u = 2` der Bahnen `83` und `16469` schon bei den Ausgaberäumen eliminiert) die größte verbleibende Last. Eine gezielte Gegenlesung dieser kurzen Abschnitte würde mehr Risiko abbauen als ein einzelner Rückgriff auf weitere `h = 7`-Details.
2. **vermutet — Schnittstelle der 4 Kubikpreis-Bahnen zur älteren Kette.** Dass alle 84 Zeilen aus KN in genau vier `l = 18`-Bahnen mit `B* = 23` und `u1 = 1` landen (`16469`, `16529`, `8273`, `83`), zeigt, dass KN und `DV §8.2` komplementär filtern: `DV §8.2` trifft keine der 84 Zeilen, erst `D2 §4` / `CX §4` / `DV §5` / `DVR §2`. Ein Abgleich der dortigen erzwungenen Außenmomente mit den Blockkosets aus `CX §4` könnte einen kürzeren, von `DVR §2` oder `DV §5` unabhängigen Ausschluss für genau diese vier Bahnen liefern.
3. **vermutet — Einheitliche Formulierung `j(U) = 0` statt `K₀ = 0`.** Die in GZ (K1) bei `UZ §3.2` und hier in `CX §§1–2` (sowie implizit in `DV/h6other/full-output.cpp` `chk.size() == 6`) auftretende Kurzform „`T_Y = 0 ⇒ T ∈ P₁ K₀`“ sollte bei einer späteren Übernahme in gestufte Beweise einheitlich durch das korrekte Argument „`T_Y = 0 ⇒ T(v) ∈ Syz(U) = 0 ⇒ T = 0` aus `j(U) = 0`“ ersetzt werden; das legt zugleich sauber offen, wo `u ≤ 2` tatsächlich benutzt wird.

---

## Anhang: Eigene Skripte und Gelesenes

- **Eigene Kurzskripte (im Scratch, nicht im Repo; Python 3.12, nur Standardbibliothek):**
  - `verify_all.py`: unabhängige Neuberechnung von `register/f4-high.txt` (1784 Zeilen, `(B, dim V_sat, codim, cuts, rank1, I)`), `GF(4)`-Arithmetik und `pure_space.null()`, Auswertung von `h6-filter.tsv` und `h6-u1-punktpreis.tsv` inklusive Trennung der 20 `u1 = 0`-Bahnen in `full-output.cpp` vs. `simcost.cpp`, Abgleich aller 987 Zeilen von `opus-vh-14-8-injektiv/ref/ueberlebende.txt` (inkl. E6) gegen die 47 Bahnen (über `key`/`trans`/`gl` aus `DV/h6other/orbits.py`).
  - `verify_84.py`: Abbildung aller 84 Zeilen aus `erkundung/moonshots/chatgpt-n2m-moonshot-kubikpreis-nacht/exterior-final-survivors.txt` auf die 47 Bahnen des `h = 6`-Registers (`B*`, `l`, `u1`, `r`).
- **Gelesen:** der Auftrag; `DV` ganz, `CX` ganz, `opus-gegenlesung-astra-vh-14-8.md` ganz, `GT`, `GZ`, `GA` ganz, `OV2` ganz, `B` §§2.1–2.3, `D2` §§0–4 (Kopf/Tafeln), `KO` §§0–4 (Kopf/Tafeln), `DVR` §§0–2, `KN` §§7–10 (nur für die Einordnung der 84 Zeilen, nicht gegengelesen); Quelltexte: `DV/run.sh`, `DV/register.py`, `DV/sat/{pure_space.py, gen.py, enum.cpp, sat.cpp, satlib.hpp, joint.cpp, jointlib.hpp, classify.py, formal.py, jformal.py, canonical.py}`, `DV/h6lin/{search.py, check.cpp}`, `DV/h6other/{check.cpp, full-output.cpp, orbits.py, simcost.cpp}`, `DV/h7/{check.cpp, point.cpp, rankone2.py}`, `CX/run.sh`, `CX/{binary.py, linear.py, projected.py, projected.cpp}`; Referenzauszüge `DV/ref.txt`, `CX/ref/linear.txt`, `D2/ref/h6-tables.txt`, `DV/register/{f4-high.txt, h6-filter.tsv, h6-u1-punktpreis.tsv}`.
