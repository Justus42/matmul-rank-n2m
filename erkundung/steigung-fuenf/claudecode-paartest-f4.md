Außerhalb der Stufen, ungeprüft, kein Status.

# Paartest am Sechserkern über F₄ (Fable R1, R2)

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-paartest-f4.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle.

## Urteil

**hergeleitet (Prosa)** — Die Positivkontrolle an HK5 stimmt mit Fables Vorhersage überein: c = (4, 3, 3), (P1) mit Dimension 10, und der bekannte HK5-Rahmen zerfällt genau in Paarstücke dieser Dimensionen. Am Sechserkern ist Σ_{zehn Paare} s_{ik}(6) = 26, also ≥ 20; Fables Zählkriterium schließt den Kern 24 über F₄ daher nicht aus, s_{ik}(24) = 4·s_{ik}(6) gilt an allen zehn Paaren, und (P3) ist als Zählbedingung erfüllbar. Dagegen scheitert (P1) am Kern 24: Der Schnitt der zehn Paarsummen hat über F₄ die Dimension 8 (2 je Spaltengruppe), über allen Paaren von P¹(F₆₄) ebenfalls 8, und der generische Wert am Sechserkern ist s_gen(6) = 2, nicht 1.

## 0. Gelesen, Abgrenzung

**übernommen (Quelle)** — Gelesen: `CLAUDE.md`, der Auftrag, `claude/fable-biorthogonalitaet.md` (ganz; gebraucht §0, §2, §4, §5), aus `claudecode-kern-24-f4.md` §1, §2 und dazu Urteil, §0, §7, §8 und die Rohausgabe §9.1 (Zahlen zu HK5, Sechserkern, Kern 24), die Skripte `claudecode-kern-24-f4_gf4.py`, `_rahmen.py`, `_reduktion.py`, aus `claudecode-kern-24.py` den Kopf und `build`, aus `claudecode-kern-24_lib.py` `load_w0_cores` und `block_equations_ok`, aus `claudecode-kern-24-schritt3.py` den Kopf, `load_hk` und `split_hk_f2`, und den Anfang von `w0_m6_f2.txt`. `PROTOKOLL.md` habe ich auf Anweisung der Sitzung nicht gelesen. Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `versuche/`. Eingeblendet wurde mir nichts davon.

**übernommen (Quelle)** — Von Fable übernommen und nicht geprüft: Lemma C, (P1), (P2), (P3), die Formel c_{ik} = s_{ik} − 3(ℓ − m) und die Folgerung „Σ s_{ik}(6) ≤ 19 ⇒ kein Rahmen mit lauter Rang-eins-B_s über F₄“. Diese Rechnung ersetzt keine Gegenlesung von Lemma C. Alle Aussagen über Rahmen gelten nur für Rahmen mit Δ_B = 0.

**hergeleitet (Prosa)** — Neu ist nur `claudecode-paartest-f4.py`. Es lädt HK5, den Sechserkern und den Kern 24 über die unveränderten Funktionen `FR.hk`, `FR.sechserkern`, `K24.build` und rechnet über F₄ mit `claudecode-kern-24-f4_gf4.py`. Die Ränge r_{ik} bildet es direkt als Rang der Matrix mit den Zeilen vec(A_t w_y y B_t) in K^{3×m}, nicht über die X-Koordinaten der Klasse `Frame`. (P1) rechnet es zweimal: in K^{3m} als Schnitt und in X als dim Σ (W_{y_i}+W_{y_k})^⊥. Die F₆₄-Arithmetik (Modul x⁶ + x + 1) ist eigener Code im Skript. Fremder Code: keiner außer numpy.

## 1. Positivkontrolle HK5 über F₂ an den drei F₂-Punkten

**hergeleitet (Prosa)** — Rohausgabe §7, Block `[hk5]`. m = ℓ = 5, d = 10, dim W_y = 3, 3, 4 an y = 01, 10, 11.

| Paar | dim(W_{y_i}+W_{y_k}) | c_{ik} | Vorhersage |
|---|---|---|---|
| 01, 10 | 6 | 4 | 4 |
| 01, 11 | 7 | 3 | 3 |
| 10, 11 | 7 | 3 | 3 |

- Σ c = 10 = d.
- (P1): Der Schnitt der drei Paarsummen ist 0, und dim Σ (W_{y_i}+W_{y_k})^⊥ = 10 = d. Das ist die vorhergesagte Dimension 10.

**hergeleitet (Prosa)** — Zusatz am bekannten HK5-Rahmen (aus `split_hk_f2`): Alle 20 B_s haben Rang eins. Jede Spalte x⊗u bᵀ mit Etikett y_i hat u ∝ w_{y_k} für genau ein k ≠ i. Die Stücke Y_{ik} = span{x bᵀ} haben die Dimensionen 4, 3, 3 = c_{ik}, ihre Summe ist direkt und gleich X, und W_{y_j} liegt in der Summe der Stücke ohne j. Die Kontrolle zeigt die Paarzerlegung aus Lemma C an HK5 mit Gleichheit in (P2). Damit ist Lemma C nicht geprüft.

**hergeleitet (Prosa)** — Die Kontrolle weicht nicht ab. Ich habe weitergerechnet.

## 2. R1: Sechserkern über F₄

**hergeleitet (Prosa)** — Identität des Kerns, Rohausgabe Block `[r1]`: `claudecode-kern-24.py` liest dieselbe Datei `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`, sein `cores[0]` ist (A, B, C) des Sechserkerns mit Index 0, und die Blöcke 6i bis 6i+5 des Kerns 24 sind genau (g_i A_t, B_t in Spaltengruppe i, sonst null) dieser sechs Blöcke. Es ist also derselbe Kern.

**hergeleitet (Prosa)** — dim W_y = 5, 4, 5, 6, 6 (y = 01, 10, 11, 12, 13; 2 = ω, 3 = ω²), dim W₀ = 11. Ränge der 12×18-Matrizen über F₄:

| Paar | r_{ik} | s_{ik}(6) | dim(W_{y_i} ∩ W_{y_k}) |
|---|---|---|---|
| 01, 10 | 8 | 4 | 1 |
| 01, 11 | 9 | 3 | 1 |
| 01, 12 | 10 | 2 | 1 |
| 01, 13 | 10 | 2 | 1 |
| 10, 11 | 8 | 4 | 1 |
| 10, 12 | 10 | 2 | 0 |
| 10, 13 | 10 | 2 | 0 |
| 11, 12 | 10 | 2 | 1 |
| 11, 13 | 10 | 2 | 1 |
| 12, 13 | 9 | 3 | 3 |

- Summe: **Σ s_{ik}(6) = 26**, I₆ = 10 (Fable: Σ s = 16 + I₆; das stimmt).
- Frobenius: s_{01,12} = s_{01,13} = 2, s_{10,12} = s_{10,13} = 2, s_{11,12} = s_{11,13} = 2.
- Fables untere Schranke s_{ik}(6) ≥ max(δ_i + δ_k, 1) mit δ = (1, 2, 1, 0, 0) gilt an allen zehn Paaren, mit Gleichheit nur an (10, 12) und (10, 13). Der Überschuss ist jeweils dim(W_{y_i} ∩ W_{y_k}), denn s_{ik} = δ_i + δ_k + dim(W_{y_i} ∩ W_{y_k}).

**übernommen (Quelle)** — Fable §5: „Ist Σ s_{ik}(6) ≤ 19, so trägt der Kern m = 24, ℓ = 25 über F₄ keinen Rahmen mit lauter Rang-eins-B_s.“

**hergeleitet (Prosa)** — Die Summe ist 26 > 19. Die Bedingung dieser Folgerung ist nicht erfüllt, das Zählkriterium schließt also nichts aus. Schritt 4 entfällt deshalb nicht.

## 3. Am Kern 24 direkt

**hergeleitet (Prosa)** — Rohausgabe Block `[k24]`. d = 47, ℓ = 25, dim W_y = 21, 17, 21, 25, 25. An allen zehn Paaren gilt s_{ik}(24) = 50 − dim(W_{y_i}+W_{y_k}) = 4·s_{ik}(6) und c_{ik}(24) = 4·s_{ik}(6) − 3, wie Fable §4 sagt:

| Paar | dim(W+W′) | s(24) | c(24) |
|---|---|---|---|
| 01,10 · 10,11 | 34 | 16 | 13 |
| 01,11 · 12,13 | 38 | 12 | 9 |
| übrige sechs | 42 | 8 | 5 |

- Σ c_{ik}(24) = 74 ≥ 47. (P2) ist erfüllt.
- **(P1) scheitert:** Der Schnitt der zehn Paarsummen in K^{72} hat die Dimension **8**; gleichwertig dim Σ (W_{y_i}+W_{y_k})^⊥ = 39 < 47 in X^*.

**hergeleitet (Prosa)** — Kontrollen zu (P1), Rohausgabe Block `[chk]`:
- Unabhängiger Rechenweg: Dieselbe Schnittdimension 8 kommt mit dem F₆₄-Code heraus, wenn man die fünf F₄-Punkte nach F₆₄ einbettet (ω = α²¹).
- Lage: Der Schnitt ist Frobenius-stabil und liegt ganz in den vier Spaltengruppen, je Gruppe Dimension 2. Am Sechserkern selbst hat der Schnitt der zehn Paarsummen über F₄ die Dimension 2 (über den drei F₂-Paaren 3).
- Teilmengen: über den Paaren von {01, 10, 11} Dimension 12, von {01, 10, 12, 13} Dimension 20, von {11, 12, 13} Dimension 28. Mehr Paare verkleinern den Schnitt nur. Deshalb scheitert (P1) für jede Auswahl benutzter Paare aus P¹(F₄).
- Gegenprobe an HK5: Über allen zehn Paaren von P¹(F₄) ist der Schnitt 0, und Σ s_{ik} = 21 ≥ 20. Das passt zu Fables Satz in §4, (PZ), dass die Summe der s_{ik} an HK5 über F₄ schon ≥ 20 ist. Die Gegenprobe passt auch dazu, dass HK5 einen Rahmen mit Δ_B = 0 trägt.

**übernommen (Quelle)** — Fable §4: (P1) ∩_{Paare}(W_{y_i}+W_{y_k}) = 0 folgt aus Lemma C für jeden Rahmen, in dem alle B_s Rang eins haben. Für den Fall, dass (P1) am Kern 24 scheitert, gibt Fable keinen eigenen Wortlaut einer Folgerung.

**offen** — Trifft Lemma C mit (P1) zu, ist (P1) am Kern 24 über F₄ verletzt. Den Wortlaut der Folgerung übernehme ich dann aus Fable §5: Der Kern m = 24, ℓ = 25 „trägt über F₄ keinen Rahmen mit lauter Rang-eins-B_s“. Das steht und fällt mit Lemma C und der Herleitung von (P1). Beides habe ich nicht gegengelesen. Über Rahmen mit Δ_B ≥ 1 sagt die Rechnung nichts.

## 4. (P3)

**hergeleitet (Prosa)** — Rohausgabe Block `[p3]`. Geprüft wurde, ob es ganze Zahlen 0 ≤ y_{ik} ≤ c_{ik}(24) mit Σ y_{ik} = 47 und 8, 12, 8, 4, 4 ≤ f_j = Σ_{k≠j} y_{jk} ≤ d − w(y_j) = 26, 30, 26, 22, 22 gibt. Die Summen der c an den Punkten sind 32, 36, 32, 24, 24. Die vollständige Aufzählung findet 17 944 016 Lösungen, etwa y = (0, 0, 3, 5, 12, 5, 3, 5, 5, 9) in der Paarreihenfolge der Tabelle in §2. (P3) schließt als Zählbedingung also nichts aus. Die Lage der K_y gegenüber den Paarstücken geht in diese Zählung nicht ein.

## 5. R2: generischer Wert über F₆₄

**hergeleitet (Prosa)** — Rohausgabe Block `[r2]`, Startwert 20261208. Am Sechserkern über F₆₄:
- dim W₀ = 11, generisch dim W_y = 6 (19 von 20 Zufallspunkten).
- Rang der 12×18-Paarmatrix an allen 2080 Paaren von P¹(F₆₄): 10 an 2076 Paaren, 9 und 8 an je zwei Paaren (das sind F₄-Paare, siehe §2).
- Also generisch dim(W_y + W_{y′}) = 10 und **s_gen(6) = 2**.

**hergeleitet (Prosa)** — Das ist auch der Rang über F₂(s, t). In der Karte y = (1, s), y′ = (1, t) sind die Einträge Polynome vom Grad ≤ 2, also hat jeder 11×11-Minor Grad ≤ 12 in s und in t. Wäre ein solcher Minor nicht das Nullpolynom, gäbe es b ∈ F₆₄ mit P(s, b) ≢ 0 und dann a ≠ b in F₆₄ mit P(a, b) ≠ 0, also Rang 11 an einem Paar aus F₆₄. Das kommt in der vollständigen Aufzählung nicht vor. Rang 12 ist wegen W_y + W_{y′} ⊂ W₀ ausgeschlossen.

**hergeleitet (Prosa)** — Am Kern 24 über F₆₄ ist an sechs Zufallspaaren dim(W_y + W_{y′}) = 42, also s(24) = 8 = 4·s_gen(6) und c = 5.

**hergeleitet (Prosa)** — (P1) über F₆₄:
- Sechserkern: An 3, 4, 5, 6 und 8 zufälligen Punkten hat der Schnitt der Paarsummen meist die Dimension 8 (zweimal 7). Über allen 2080 Paaren von P¹(F₆₄) hat er die Dimension 2.
- Kern 24: An 3 bis 6 zufälligen Punkten ist die Dimension 32. Über allen 2080 Paaren von P¹(F₆₄), schrittweise vom F₄-Schnitt aus, bleibt sie 8. (P1) ist am Kern 24 also auch dann verletzt, wenn alle Paare von P¹(F₆₄) zugelassen sind.

**übernommen (Quelle)** — Fable §5, R2: „Ist s_gen(6) = 1 und scheitert (P1), fällt Δ_B = 0 am Kern 24 über jedem Körper.“

**offen** — Die Voraussetzung s_gen(6) = 1 trifft nicht zu (s_gen(6) = 2), diese Folgerung ist also nicht anwendbar. Mit c_gen(24) = 5 greift die Zählung (P2) über großen Körpern nicht: Schon zehn Paare geben 50 ≥ 47. Ob der Schnitt der Paarsummen über allen Paaren von P¹(K) für jeden Körper K ⊃ F₂ nicht null ist, habe ich nur für F₄ und F₆₄ gerechnet. Andere Körper, etwa F₁₆ (kein Teilkörper von F₆₄), oder ein strukturelles Argument habe ich nicht untersucht. Fable formuliert dafür keine Folgerung, ich ziehe keine.

## 6. Aufruf, Laufzeit, Verbrauch

**hergeleitet (Prosa)** — Umgebung: Python 3.13.18, numpy 2.5.3, vier Kerne, ein Prozess. Aufruf im Verzeichnis `erkundung/steigung-fuenf/`:

```
python3 claudecode-paartest-f4.py all
```

Start 22:56:28, Laufzeit 166,6 s (real 2 min 46,7 s), fast ganz für R2 (reiner Python-Code über F₆₄). Teilaufrufe `hk5`, `r1`, `k24`, `p3`, `r2`, `check` geben dieselben Blöcke einzeln aus. Vorläufe derselben Rechnung (`hk5` um 22:51:46, `all` ohne `check` um 22:51:50, `check` um 22:55:56) gaben dieselben Zahlen. Gegenüber den Vorläufen kam im Endlauf nur die Zeile mit dim(W ∩ W′) und I₆ in R1 hinzu; die Zeitangaben in Klammern schwanken.

**hergeleitet (Prosa)** — Verbrauch: ein Rechenblock, 22:50 bis 23:00. Keine Subagenten, keine Fremdmodell-Anfragen.

SHA-256:

```
906e8090e6c21a374cfe08b648bb18620119cae824ca4e0ed7bb0b5684ab812a  claudecode-paartest-f4.py
```

**übernommen (Quelle)** — Mitbenutzt und unverändert: `claudecode-kern-24-f4_gf4.py`, `claudecode-kern-24-f4_rahmen.py`, `claudecode-kern-24.py`, `claudecode-kern-24_lib.py`, `claudecode-kern-24-schritt3.py`, `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`, `verfahren/3x2x5-*-hk71.json` (über `load_hk`).

## 7. Rohausgabe (`python3 claudecode-paartest-f4.py all`)

```
=== HK5: m = 5, l = 5, d = dim X = 10
[hk5] dim W_y: {'01': 3, '10': 3, '11': 4}
[hk5] pair 01,10: matrix 10x15, rank r = 6, s = 2l - r = 4
[hk5] pair 01,11: matrix 10x15, rank r = 7, s = 2l - r = 3
[hk5] pair 10,11: matrix 10x15, rank r = 7, s = 2l - r = 3
[hk5] c_(01,10) = d - dim(W+W') = 10 - 6 = 4
[hk5] c_(01,11) = d - dim(W+W') = 10 - 7 = 3
[hk5] c_(10,11) = d - dim(W+W') = 10 - 7 = 3
[hk5] c over the three pairs: [4, 3, 3] sum 10
[hk5] (P1) in K^(3m): dim cap of pair sums = 0
[hk5] (P1) in X: dim sum (W_i + W_k)^perp = 10 (d = 10)
[hk5] known frame: 20 rank-one terms
[hk5] ranks of B_s: {1: 20}
[hk5] pair 01,10: 8 frame columns, dim Y_ik = 4, c_ik = 4
[hk5] pair 01,11: 6 frame columns, dim Y_ik = 3, c_ik = 3
[hk5] pair 10,11: 6 frame columns, dim Y_ik = 3, c_ik = 3
[hk5] sum of dim Y_ik = 10, dim sum Y_ik = 10, all Y in X: True
[hk5] W_01 in X_01 = sum of Y over pairs without 01: True
[hk5] W_10 in X_10 = sum of Y over pairs without 10: True
[hk5] W_11 in X_11 = sum of Y over pairs without 11: True
=== R1: six-core, core index 0
[r1] kernel file: erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt | six-core file: erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt | same file: True
[r1] six-core index 0 == cores[0] of the kernel loader: True
[r1] kernel blocks 6i..6i+5 are (g_i A_t, B_t in column group i) of six-core index 0: True | blocks: 25 | g_i: [[[0, 0, 1], [1, 0, 0], [0, 1, 0]], [[0, 0, 1], [1, 0, 0], [0, 1, 0]], [[1, 0, 0], [0, 0, 1], [0, 1, 0]], [[1, 0, 0], [0, 0, 1], [0, 1, 0]]]
[r1] dim W_y: {'01': 5, '10': 4, '11': 5, '12': 6, '13': 6}
[r1] pair 01,10: matrix 12x18, rank r = 8, s = 2l - r = 4
[r1] pair 01,11: matrix 12x18, rank r = 9, s = 2l - r = 3
[r1] pair 01,12: matrix 12x18, rank r = 10, s = 2l - r = 2
[r1] pair 01,13: matrix 12x18, rank r = 10, s = 2l - r = 2
[r1] pair 10,11: matrix 12x18, rank r = 8, s = 2l - r = 4
[r1] pair 10,12: matrix 12x18, rank r = 10, s = 2l - r = 2
[r1] pair 10,13: matrix 12x18, rank r = 10, s = 2l - r = 2
[r1] pair 11,12: matrix 12x18, rank r = 10, s = 2l - r = 2
[r1] pair 11,13: matrix 12x18, rank r = 10, s = 2l - r = 2
[r1] pair 12,13: matrix 12x18, rank r = 9, s = 2l - r = 3
[r1] dim W_0 = 11
[r1] Frobenius: s_(01,12) = 2, s_(01,13) = 2, equal: True
[r1] Frobenius: s_(10,12) = 2, s_(10,13) = 2, equal: True
[r1] Frobenius: s_(11,12) = 2, s_(11,13) = 2, equal: True
[r1] s_ik(6): {'01,10': 4, '01,11': 3, '01,12': 2, '01,13': 2, '10,11': 4, '10,12': 2, '10,13': 2, '11,12': 2, '11,13': 2, '12,13': 3}
[r1] sum over ten pairs S = 26; S <= 19: False
[r1] dim(W_yi cap W_yk): {'01,10': 1, '01,11': 1, '01,12': 1, '01,13': 1, '10,11': 1, '10,12': 0, '10,13': 0, '11,12': 1, '11,13': 1, '12,13': 3} I_6 = 10
=== kernel m = 24, l = 25, d = 47
[k24] dim W_y: {'01': 21, '10': 17, '11': 21, '12': 25, '13': 25}
[k24] pair 01,10: matrix 50x72, rank r = 34, s = 2l - r = 16
[k24] pair 01,11: matrix 50x72, rank r = 38, s = 2l - r = 12
[k24] pair 01,12: matrix 50x72, rank r = 42, s = 2l - r = 8
[k24] pair 01,13: matrix 50x72, rank r = 42, s = 2l - r = 8
[k24] pair 10,11: matrix 50x72, rank r = 34, s = 2l - r = 16
[k24] pair 10,12: matrix 50x72, rank r = 42, s = 2l - r = 8
[k24] pair 10,13: matrix 50x72, rank r = 42, s = 2l - r = 8
[k24] pair 11,12: matrix 50x72, rank r = 42, s = 2l - r = 8
[k24] pair 11,13: matrix 50x72, rank r = 42, s = 2l - r = 8
[k24] pair 12,13: matrix 50x72, rank r = 38, s = 2l - r = 12
[k24] pair 01,10: dim(W+W') = 34, c = 13, s(24) = 16, 4 s(6) = 16, equal: True, c = 4 s(6) - 3: True
[k24] pair 01,11: dim(W+W') = 38, c = 9, s(24) = 12, 4 s(6) = 12, equal: True, c = 4 s(6) - 3: True
[k24] pair 01,12: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 01,13: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 10,11: dim(W+W') = 34, c = 13, s(24) = 16, 4 s(6) = 16, equal: True, c = 4 s(6) - 3: True
[k24] pair 10,12: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 10,13: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 11,12: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 11,13: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 12,13: dim(W+W') = 38, c = 9, s(24) = 12, 4 s(6) = 12, equal: True, c = 4 s(6) - 3: True
[k24] sum c_ik over ten pairs = 74 (d = 47); d <= sum c: True
[k24] (P1) in K^(3m): dim cap of the ten pair sums = 8
[k24] (P1) in X: dim sum (W_i + W_k)^perp = 39 (d = 47)
=== (P3): f >= (8, 12, 8, 4, 4), f_j <= d - w(y_j) = {'01': 26, '10': 30, '11': 26, '12': 22, '13': 22}
[p3] point 01: sum of c over pairs at it = 32, lower bound f >= 8
[p3] point 10: sum of c over pairs at it = 36, lower bound f >= 12
[p3] point 11: sum of c over pairs at it = 32, lower bound f >= 8
[p3] point 12: sum of c over pairs at it = 24, lower bound f >= 4
[p3] point 13: sum of c over pairs at it = 24, lower bound f >= 4
[p3] integer solutions: 17944016; example: [0, 0, 3, 5, 12, 5, 3, 5, 5, 9]
=== R2 over F_64 (modulus x^6 + x + 1), seed 20261208
[r2] six-core: dim W_0 over F_64 = 11
[r2] six-core, 40 random pairs (1,a),(1,b), a != b in F_64: rank of the 12x18 matrix -> count {10: 40}
[r2] six-core, 20 random points (1,a): dim W_y -> count {6: 19, 5: 1}
[r2] six-core, all 2080 pairs of P^1(F_64): rank -> count {8: 2, 9: 2, 10: 2076} (0.4s)
[r2] six-core (P1), 3 random points of F_64, 5 trials: dim cap of pair sums = [8, 8, 8, 8, 8]
[r2] six-core (P1), 4 random points of F_64, 5 trials: dim cap of pair sums = [8, 8, 8, 8, 8]
[r2] six-core (P1), 5 random points of F_64, 5 trials: dim cap of pair sums = [8, 8, 7, 8, 8]
[r2] six-core (P1), 6 random points of F_64, 5 trials: dim cap of pair sums = [8, 8, 8, 8, 8]
[r2] six-core (P1), 8 random points of F_64, 5 trials: dim cap of pair sums = [8, 7, 8, 8, 8]
[r2] kernel m = 24 (P1), 3 random points of F_64, 3 trials: dim cap of pair sums = [32, 32, 32]
[r2] kernel m = 24 (P1), 4 random points of F_64, 3 trials: dim cap of pair sums = [32, 32, 32]
[r2] kernel m = 24 (P1), 5 random points of F_64, 3 trials: dim cap of pair sums = [32, 32, 32]
[r2] kernel m = 24 (P1), 6 random points of F_64, 3 trials: dim cap of pair sums = [32, 32, 32]
[r2] kernel m = 24, 6 random pairs: dim(W_y + W_y') -> count {42: 6} (2l = 50)
=== cross-checks of (P1)
[hk5-F4] dim W_y: {'01': 3, '10': 3, '11': 4, '12': 5, '13': 5}
[hk5-F4] pair 01,10: matrix 10x15, rank r = 6, s = 2l - r = 4
[hk5-F4] pair 01,11: matrix 10x15, rank r = 7, s = 2l - r = 3
[hk5-F4] pair 01,12: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5-F4] pair 01,13: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5-F4] pair 10,11: matrix 10x15, rank r = 7, s = 2l - r = 3
[hk5-F4] pair 10,12: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5-F4] pair 10,13: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5-F4] pair 11,12: matrix 10x15, rank r = 9, s = 2l - r = 1
[hk5-F4] pair 11,13: matrix 10x15, rank r = 9, s = 2l - r = 1
[hk5-F4] pair 12,13: matrix 10x15, rank r = 9, s = 2l - r = 1
[chk] HK5 s over ten pairs: [4, 3, 2, 2, 3, 2, 2, 1, 1, 1] sum 21
[chk] HK5 (P1) over the ten pairs of P^1(F_4): dim cap = 0
[chk] six-core (P1) over the ten pairs of P^1(F_4): dim cap = 2; over the three F_2-pairs: 3
[chk] kernel (P1) over F_4: dim cap = 8
[chk]   cap inside column group 0: dim 2
[chk]   cap inside column group 1: dim 2
[chk]   cap inside column group 2: dim 2
[chk]   cap inside column group 3: dim 2
[chk]   cap is Frobenius-stable: True
[chk]   kernel (P1) over the pairs of ['01', '10', '11']: dim cap = 12
[chk]   kernel (P1) over the pairs of ['01', '10', '12', '13']: dim cap = 20
[chk]   kernel (P1) over the pairs of ['11', '12', '13']: dim cap = 28
[chk] kernel (P1) at the five F_4-points, computed in F_64: dim cap = 8
[chk] kernel (P1) over all pairs of P^1(F_64): dim cap = 8 after 2080 pairs (4.8s)
[chk] six-core (P1) over all pairs of P^1(F_64): dim cap = 2 after 2080 pairs (0.4s)
runtime 166.6s
```
