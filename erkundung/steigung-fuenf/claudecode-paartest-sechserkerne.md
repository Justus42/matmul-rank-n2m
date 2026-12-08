Außerhalb der Stufen, ungeprüft, kein Status.

# Schnitttest (P1) an den Sechserkernen

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-paartest-sechserkerne.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle.

## Urteil

**hergeleitet (Prosa)** — Alle dreißig Sechserkerne in `w0_m6_f2.txt` haben dim W₀ = 11 und denselben Schnitt der Paarsummen: Dimension 2 über allen Paaren von P¹(F₄), P¹(F₁₆) und P¹(F₆₄), über den drei F₂-Paaren Dimension 3. Am Kern m = 24, ℓ = 25 aus Sechserkern 0 ist der Schnitt (Dimension 8) genau die Summe der vier Bilder g_i·T₆ des Sechserkern-Schnitts T₆ in den vier Spaltengruppen, und über allen Paaren von P¹(F₁₆) bleibt er 8. Der Schnitt kommt also aus dem Sechserkern selbst und hängt nicht an der Wahl des Sechserkerns; die Kontrollen HK4 und HK5 geben über F₄ (und über F₁₆) Schnitt 0, Schritt 4 entfällt mangels eines Sechserkerns mit Schnitt 0.

## 0. Gelesen, Abgrenzung

**übernommen (Quelle)** — Gelesen: `CLAUDE.md`, der Auftrag, `claudecode-paartest-f4.md` und `claudecode-paartest-f4.py` ganz, aus `claudecode-kern-24-f4.md` §1 und §2, die Skripte `claudecode-kern-24-f4_rahmen.py` (Kopf, `Frame`, Eingaben `kern24`, `sechserkern`, `hk`), den Kopf von `claudecode-kern-24-f4_gf4.py` und seine Funktionsliste, aus `claudecode-kern-24.py` den Kopf und `build`, aus `claudecode-kern-24_lib.py` `load_w0_cores`, aus `claudecode-kern-24-schritt3.py` `load_hk`, Anfang und Ende von `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt` und `chatgpt-gegenlesung-fable-paarzerlegung.md` §4. `PROTOKOLL.md`, `claudecode-kern-24.md` und `versuche/` habe ich nach der Sitzungsanweisung („danach nur die Dateien unter Lies“) nicht gelesen; Schritt 4, für den `claudecode-kern-24.md` genannt ist, kam nicht zur Ausführung. Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben. Eingeblendet wurde mir nichts davon.

**übernommen (Quelle)** — Von Fable und aus der Gegenlesung übernommen und nicht geprüft: Lemma C und (P1), also dass jeder Rahmen mit lauter Rang-eins-B_s einen verschwindenden Schnitt ∩_{e∈E}(W_{y_i}+W_{y_k}) über den benutzten Paaren E hat, und der Mengenschluss aus der Gegenlesung §4: Ein nicht verschwindender Schnitt über allen verfügbaren Paaren bleibt für jede Auswahl E bestehen. Alle Aussagen über Rahmen gelten nur für Rahmen mit lauter Rang-eins-B_s (Δ_B = 0). Über Rang-zwei-B_s folgere ich nichts.

**hergeleitet (Prosa)** — Neu ist nur `claudecode-paartest-sechserkerne.py`. Es lädt `claudecode-paartest-f4.py` unverändert als Modul und ruft dessen Funktionen auf: `gens_f4`, `cap_all`, `pair_table` für F₄ (darunter `claudecode-kern-24-f4_gf4.py`), `gens64`, `inter64`, `rank64`, `f4_to_64` für F₆₄; die Kerne kommen über `load_w0_cores`, `FR.sechserkern`, `FR.hk` und `K24.build`. Für F₁₆ (kein Teilkörper von F₆₄) ist eine kleine tabellenbasierte GF(2^k)-Arithmetik neu im Skript (Modul x⁴ + x + 1). Sie ist gegen die vorhandenen Codes abgeglichen (§5). Fremder Code: keiner außer numpy.

**hergeleitet (Prosa)** — Rechenweg für den Schnitt. Über F₄ wie in `claudecode-paartest-f4.py`: Annullator der Summe der Annullatoren der Paarsummen in K^{3m}, zur Kontrolle zusätzlich `cap_all`. Über F₁₆ und F₆₄ schrittweise: Ausgehend vom F₄-Schnitt (die F₄-Punkte liegen unter den Punkten von P¹(F₁₆) und P¹(F₆₄), also enthält der F₄-Schnitt den großen Schnitt) wird nacheinander mit jeder Paarsumme geschnitten, bis alle Paare durchlaufen sind oder der Schnitt 0 wird. P¹(F₁₆) hat 17 Punkte und 136 Paare, P¹(F₆₄) 65 Punkte und 2080 Paare.

## 1. Sechserkern Index 0 allein

**hergeleitet (Prosa)** — Rohausgabe Block `[s1]`. Der hier gelesene Kern 0 ist derselbe wie `FR.sechserkern(0)`.

| Paarmenge | Paare | dim Schnitt |
|---|---|---|
| P¹(F₄) | 10 | 2 |
| P¹(F₁₆) | 136 | 2 |
| P¹(F₆₄) | 2080 | 2 |

- Da der F₁₆- und der F₆₄-Schnitt im F₄-Schnitt liegen und dieselbe Dimension haben, ist es über allen drei Körpern derselbe Raum T₆. Seine Basis ist F₂-rational (Rohausgabe), er ist Frobenius-stabil.
- Die F₄- und F₆₄-Werte stimmen mit `claudecode-paartest-f4.md` §3 und §5 überein (dort 2 und 2). Neu ist F₁₆.

**hergeleitet (Prosa)** — Vergleich mit dem Kern 24 (aus Sechserkern 0 über `K24.build`): Der Schnitt über F₄ hat Dimension 8. Für jede Spaltengruppe i ist sein Durchschnitt mit der Gruppe genau der Raum g_i·T₆, in die Spalten 6i bis 6i+5 gesetzt (Rohausgabe: „True“ für alle vier Gruppen). Die 8 = 4·2 Dimensionen sind also genau die vier gedrehten Kopien des Sechserkern-Schnitts; der angebaute 25. Block trägt nichts bei und nimmt nichts weg.

## 2. Alle dreißig Sechserkerne

**hergeleitet (Prosa)** — Rohausgabe Block `[s2]`. Die Datei enthält dreißig Kerne mit dim W₀ = 11; alle erfüllen die Blockgleichungen. Spalte „F₂-Paare“: Schnitt über den drei Paaren von {01, 10, 11}.

| Kernindex | dim W₀ | F₂-Paare | Schnitt über F₄ | Schnitt über F₁₆ | Schnitt über F₆₄ |
|---|---|---|---|---|---|
| 0 | 11 | 3 | 2 | 2 | 2 |
| 1 | 11 | 3 | 2 | 2 | 2 |
| 2 | 11 | 3 | 2 | 2 | 2 |
| 3 | 11 | 3 | 2 | 2 | 2 |
| 4 | 11 | 3 | 2 | 2 | 2 |
| 5 | 11 | 3 | 2 | 2 | 2 |
| 6 | 11 | 3 | 2 | 2 | 2 |
| 7 | 11 | 3 | 2 | 2 | 2 |
| 8 | 11 | 3 | 2 | 2 | 2 |
| 9 | 11 | 3 | 2 | 2 | 2 |
| 10 | 11 | 3 | 2 | 2 | 2 |
| 11 | 11 | 3 | 2 | 2 | 2 |
| 12 | 11 | 3 | 2 | 2 | 2 |
| 13 | 11 | 3 | 2 | 2 | 2 |
| 14 | 11 | 3 | 2 | 2 | 2 |
| 15 | 11 | 3 | 2 | 2 | 2 |
| 16 | 11 | 3 | 2 | 2 | 2 |
| 17 | 11 | 3 | 2 | 2 | 2 |
| 18 | 11 | 3 | 2 | 2 | 2 |
| 19 | 11 | 3 | 2 | 2 | 2 |
| 20 | 11 | 3 | 2 | 2 | 2 |
| 21 | 11 | 3 | 2 | 2 | 2 |
| 22 | 11 | 3 | 2 | 2 | 2 |
| 23 | 11 | 3 | 2 | 2 | 2 |
| 24 | 11 | 3 | 2 | 2 | 2 |
| 25 | 11 | 3 | 2 | 2 | 2 |
| 26 | 11 | 3 | 2 | 2 | 2 |
| 27 | 11 | 3 | 2 | 2 | 2 |
| 28 | 11 | 3 | 2 | 2 | 2 |
| 29 | 11 | 3 | 2 | 2 | 2 |

- Häufigkeit: (F₄, F₁₆, F₆₄) = (2, 2, 2) bei allen 30 Kernen.
- Kein Sechserkern hat Schnitt 0, weder über F₄ noch über F₁₆ noch über F₆₄.

**hergeleitet (Prosa)** — Damit liegt der Schnitt nicht an der Wahl des Sechserkerns: Jeder der dreißig Kerne hat einen Schnitt der Dimension 2, der sich von F₄ über F₁₆ bis F₆₄ nicht verkleinert.

**offen** — Ein strukturelles Argument dafür, warum alle dreißig Kerne denselben Schnittwert haben und warum er über größeren Körpern stehen bleibt, habe ich nicht gesucht. Ob die dreißig Kerne untereinander äquivalent sind, habe ich nicht geprüft. Ob der Schnitt über jedem Körper K ⊃ F₂ nicht null ist, folgt aus drei Körpern nicht; die Gegenlesung §4 weist zu Recht darauf hin, dass neue Paare den Schnitt verkleinern können.

## 3. Kontrollen HK4 und HK5

**hergeleitet (Prosa)** — Rohausgabe Block `[s3]`. Beide über `FR.hk`, das den bekannten Rahmen aus `split_hk_f2` abspaltet (16 bzw. 20 Terme, Δ_A = 0). Dass alle B_s dieser Rahmen Rang eins haben, ist für HK5 in `claudecode-paartest-f4.md` §1 gezählt, für HK4 habe ich es hier nicht gezählt.

| Kontrolle | m = ℓ | dim W_y (01, 10, 11, 12, 13) | Schnitt über P¹(F₄) | Schnitt über P¹(F₁₆) |
|---|---|---|---|---|
| HK4 | 4 | 2, 2, 4, 4, 4 | 0 | 0 |
| HK5 | 5 | 3, 3, 4, 5, 5 | 0 | 0 |

- Beide Kontrollen geben über F₄ Schnitt 0, wie verlangt. Die HK5-Ränge stimmen Zeile für Zeile mit `claudecode-paartest-f4.md` §7, Block `[hk5-F4]`, überein.
- HK4 steht nicht in `claudecode-paartest-f4.md`; dort ist nur HK5 über F₄ gerechnet. Den HK4-Wert gibt es erst hier.
- Der F₁₆-Wert ist hier vom vollen Raum aus gerechnet (ohne Startraum), also mit der neuen Arithmetik allein.

## 4. Schritt 4

**hergeleitet (Prosa)** — Kein Sechserkern hat über F₄ Schnitt 0 (§2). Die Bedingung für Schritt 4 ist nicht erfüllt, er entfällt (Rohausgabe Block `[s4]`).

**hergeleitet (Prosa)** — Zusatz, nicht verlangt, Rohausgabe Block `[ext]`: Am Kern 24 aus Sechserkern 0 ist der Schnitt über allen 136 Paaren von P¹(F₁₆) ebenfalls 8. Das schließt die Lücke, die `claudecode-paartest-f4.md` §5 für F₁₆ offengelassen hat.

## 5. Kontrollen der neuen Arithmetik

**hergeleitet (Prosa)** — Rohausgabe Block `[chk]`:
- GF(2^k) mit k = 2 (Kodierung 2 = ω wie im F₄-Code): dieselben Ränge an allen zehn Paarmatrizen von Kern 0 und derselbe Schnitt 2 wie `claudecode-kern-24-f4_gf4.py`.
- F₄ in F₁₆ eingebettet (ω = α⁵): Schnitt an den fünf eingebetteten F₄-Punkten 2.
- k = 6 gegen den F₆₄-Code von `claudecode-paartest-f4.py`: dieselben Ränge an den 64 Paaren ((0,1), (1,a)), derselbe Schnitt 2 über allen Paaren von P¹(F₆₄).
- F₁₆ ohne Startraum: Schnitt 2 an Kern 0, also derselbe Wert wie der schrittweise Weg vom F₄-Schnitt aus.

## 6. Einordnung

**übernommen (Quelle)** — Gegenlesung §4: Ein nicht verschwindender Schnitt über allen verfügbaren Paaren schließt Rahmen mit lauter Rang-eins-B_s für jede Auswahl benutzter Paare aus; das gilt nur, wenn Lemma C und (P1) zutreffen.

**offen** — Trifft das zu, dann trägt über F₄, F₁₆ und F₆₄ keiner der dreißig Sechserkerne selbst einen Rahmen mit lauter Rang-eins-B_s, und auch kein Kern 24 aus Sechserkern 0. Für die Kerne 24 aus den anderen 29 Sechserkernen habe ich den Schnitt nicht gerechnet; §1 legt nahe, dass er dort jeweils 4·2 = 8 ist, weil jede Spaltengruppe einen gedrehten Sechserkern trägt, aber das ist hier nicht nachgerechnet. Lemma C und (P1) habe ich nicht gegengelesen. Über Rahmen mit Rang-zwei-B_s sagt die Rechnung nichts.

## 7. Aufruf, Laufzeit, Verbrauch

**hergeleitet (Prosa)** — Umgebung: Python 3.13.18, numpy 2.5.3, ein Prozess. Aufruf im Verzeichnis `erkundung/steigung-fuenf/`:

```
python3 claudecode-paartest-sechserkerne.py all
```

Endlauf Start 23:36:29, Laufzeit 19,4 s (real 19,6 s). Teilaufrufe `check`, `s1`, `s2`, `s3`, `s4`, `extra` geben die Blöcke einzeln aus. Vorläufe: `check` und `s1` um 23:36:00 mit denselben Zahlen; ein Lauf `all` um 23:36:05 brach in Schritt 3 an einem Typfehler meiner Umwandlung der HK-Matrizen ab, nach den Blöcken `[chk]`, `[s1]`, `[s2]` (gleiche Zahlen) und der HK4-Zeile über F₄ (Schnitt 0). Danach habe ich nur diese Umwandlung berichtigt.

**hergeleitet (Prosa)** — Verbrauch: ein Rechenblock, 23:36 bis 23:37. Keine Subagenten, keine Fremdmodell-Anfragen.

SHA-256:

```
6226f8d64de9862fdf4f1e86f597a2f7339bb68308a57e4b82093070334195ab  claudecode-paartest-sechserkerne.py
```

**übernommen (Quelle)** — Mitbenutzt und unverändert: `claudecode-paartest-f4.py`, `claudecode-kern-24-f4_gf4.py`, `claudecode-kern-24-f4_rahmen.py`, `claudecode-kern-24.py`, `claudecode-kern-24_lib.py`, `claudecode-kern-24-schritt3.py`, `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`, `erkundung/abflachung-bloecke/allgemein/positivkontrollen.py` (HK4 über `load_hk`), `verfahren/3x2x5-*-hk71.json` (HK5).

## 8. Rohausgabe (`python3 claudecode-paartest-sechserkerne.py all`)

```
=== self-check of the new GF(2^k) code
[chk] GF(4) code (k = 2, same encoding 2 = w) vs claudecode-kern-24-f4_gf4.py: pair ranks equal: True
[chk] GF(4) code: cut over the ten F_4-pairs = 2 | old code: 2
[chk] F_16 code at the five F_4-points embedded (w = a^5): cut = 2
[chk] GF(64) code (k = 6) vs F_64 code of claudecode-paartest-f4.py, ranks at pairs ((0,1),(1,a)): True
[chk] six-core 0, cut over all pairs of P^1(F_64): old code 2, new code 2
[chk] six-core 0, cut over all pairs of P^1(F_16) without start space: 2
=== S1: six-core index 0
[s1] core 0 here == FR.sechserkern(0): True
[s1] cut over the 10 pairs of P^1(F_4): 2
[s1] cut over the 136 pairs of P^1(F_16): 2
[s1] cut over the 2080 pairs of P^1(F_64): 2
[s1] F_4-cut basis (3x6 row-major, 2 = w): [[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0], [1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1]]
[s1] F_4-cut is Frobenius-stable: True
[s1] kernel m = 24 (core 0): cut over F_4 = 8
[s1]   column group 0: dim(cut cap group) = 2, equal to g_0 * (six-core cut) placed in group 0: True
[s1]   column group 1: dim(cut cap group) = 2, equal to g_1 * (six-core cut) placed in group 1: True
[s1]   column group 2: dim(cut cap group) = 2, equal to g_2 * (six-core cut) placed in group 2: True
[s1]   column group 3: dim(cut cap group) = 2, equal to g_3 * (six-core cut) placed in group 3: True
=== S2: all thirty six-cores
[s2] number of cores read: 30
[s2] core  0: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  1: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  2: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  3: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  4: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  5: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  6: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  7: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  8: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core  9: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 10: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 11: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 12: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 13: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 14: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 15: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 16: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 17: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 18: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 19: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 20: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 21: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 22: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 23: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 24: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 25: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 26: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 27: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 28: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] core 29: block eqs True, dim W_0 = 11, cut F_2-pairs = 3, cut F_4 = 2, cut F_16 = 2, cut F_64 = 2
[s2] (cut F_4, cut F_16, cut F_64) -> number of cores: {(2, 2, 2): 30}
[s2] cores with cut 0 over F_4: []
[s2] cores with cut 0 over F_16: []
[s2] time 17.2s
=== S3: controls HK4, HK5
[hk4] dim W_y: {'01': 2, '10': 2, '11': 4, '12': 4, '13': 4}
[hk4] pair 01,10: matrix 8x12, rank r = 4, s = 2l - r = 4
[hk4] pair 01,11: matrix 8x12, rank r = 6, s = 2l - r = 2
[hk4] pair 01,12: matrix 8x12, rank r = 6, s = 2l - r = 2
[hk4] pair 01,13: matrix 8x12, rank r = 6, s = 2l - r = 2
[hk4] pair 10,11: matrix 8x12, rank r = 6, s = 2l - r = 2
[hk4] pair 10,12: matrix 8x12, rank r = 6, s = 2l - r = 2
[hk4] pair 10,13: matrix 8x12, rank r = 6, s = 2l - r = 2
[hk4] pair 11,12: matrix 8x12, rank r = 7, s = 2l - r = 1
[hk4] pair 11,13: matrix 8x12, rank r = 7, s = 2l - r = 1
[hk4] pair 12,13: matrix 8x12, rank r = 7, s = 2l - r = 1
[s3] HK4: m = 4, l = 4, rank-one frame terms 16, cut over the ten pairs of P^1(F_4) = 0
[s3] HK4: cut over all pairs of P^1(F_16) (new code, from scratch) = 0
[hk5] dim W_y: {'01': 3, '10': 3, '11': 4, '12': 5, '13': 5}
[hk5] pair 01,10: matrix 10x15, rank r = 6, s = 2l - r = 4
[hk5] pair 01,11: matrix 10x15, rank r = 7, s = 2l - r = 3
[hk5] pair 01,12: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5] pair 01,13: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5] pair 10,11: matrix 10x15, rank r = 7, s = 2l - r = 3
[hk5] pair 10,12: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5] pair 10,13: matrix 10x15, rank r = 8, s = 2l - r = 2
[hk5] pair 11,12: matrix 10x15, rank r = 9, s = 2l - r = 1
[hk5] pair 11,13: matrix 10x15, rank r = 9, s = 2l - r = 1
[hk5] pair 12,13: matrix 10x15, rank r = 9, s = 2l - r = 1
[s3] HK5: m = 5, l = 5, rank-one frame terms 20, cut over the ten pairs of P^1(F_4) = 0
[s3] HK5: cut over all pairs of P^1(F_16) (new code, from scratch) = 0
=== S4: kernel m = 24 from six-cores with cut 0 over F_4
[s4] no six-core has cut 0 over F_4; step 4 not run
=== extra: kernel m = 24 (core 0), cut over all pairs of P^1(F_16)
[ext] kernel cut over F_4 = 8, over all 136 pairs of P^1(F_16) = 8 (0.4s)
runtime 19.4s
```
