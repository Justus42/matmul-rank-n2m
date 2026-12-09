Außerhalb der Stufen, ungeprüft, kein Status.

# Netzkorang und Produktrelationen an HK-, Sechser- und Kern 24

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-netzkorang.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, ein Rechenblock (Laufzeit des Skripts gut zwei Sekunden). Skript: `erkundung/steigung-fuenf/claudecode-netzkorang.py`.

## Ergebnis in Kürze

**übernommen (Quelle: eigene Rechnung)** — Schritt 1: Der generische Netzkorang ν ist bei HK4, HK5 und allen dreißig Sechserkernen gleich 1, am Kern m = 24, ℓ = 25 gleich 5. Bei ℓ = m ist det D(x) in allen 32 Fällen das Nullpolynom über F₂. Bei HK4 und HK5 gilt das auch über ℚ (Zusatzrechnung mit den ganzzahligen HK-Daten). Am Kern 24 ist dim N_x an jedem Punkt von P²(F₄), P²(F₁₆) und P²(F₃₂) mindestens 5. Die vier gedrehten Kopien ohne das angebaute Paar (m = ℓ = 24) haben ν = 4.

**übernommen (Quelle: eigene Rechnung)** — Schritt 2: HK4 und HK5 haben ker D_I = 0. Jeder der dreißig Sechserkerne hat dim ker D_I = 1, und zwar mit der Relation Σ_u A_u B_u = 0 über alle sechs Blöcke. Dort ist rang [D₊L | D₋L] = 2, und T^rel = F(ker D_I ⊗ sl₂) stimmt über F₄ mit dem gemessenen Schnitt T₆ überein. Am Kern 24 (Zusatz) ist dim ker D_I = 4 mit je einer Relation pro Kopie, und T^rel ist der gemessene Schnitt der Dimension 8.

**übernommen (Quelle: eigene Rechnung)** — Schritt 3 entfällt: Seine Bedingung „ν = 0 bei HK5“ trifft nicht zu (ν = 1).

## 0. Gelesen, Abgrenzung

**übernommen (Quelle: eigene Rechnung)** — Gelesen habe ich: `CLAUDE.md` und den Auftrag. Aus der Liste „Lies“: `begleitdatei-konik-rahmen.md` ganz, `claude/fable-gemeinsame-groesse.md` ganz, `openrouter/astra-defekt-b-seite.md` ganz, die Skripte `claudecode-paartest-sechserkerne.py`, `claudecode-kern-24-f4_rahmen.py` und `claudecode-kern-24_lib.py` ganz, die Rahmendatei `claudecode-kern-24-f4_rahmen-hk5-F2.txt`; die Rahmendatei `-hk4-F2.txt` habe ich nicht geöffnet, weil die Rechnung keine Rahmen braucht. Dazu habe ich Teile der Skripte gelesen, die diese laden: aus `claudecode-kern-24.py` Kopf und `build`, aus `claudecode-kern-24-f4_gf4.py` die Funktionen, aus `claudecode-kern-24-schritt3.py` `load_hk` und `split_hk_f2`, aus `claudecode-paartest-f4.py` den Anfang bis `step_hk5`. Aus `claudecode-paartest-sechserkerne.md` habe ich den Anfang bis zum Kopf der Tabelle in §2 gesehen. `versuche/` habe ich nur aufgelistet und nach „Netzkorang“ und „Produktrelation“ durchsucht, ohne Treffer. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nach der Sitzungsanweisung (zuerst `CLAUDE.md`, dann der Auftrag) nicht gelesen. Nicht geöffnet habe ich `pruefvermerke/`, `pruefung-*.md`, `archiv/` und die Übergaben. Eingeblendet wurde mir nichts davon.

**übernommen (Quelle: eigene Rechnung)** — Die Kerne kommen unverändert aus den vorhandenen Skripten:
- Sechserkerne über `load_w0_cores` aus `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt` (Indizes 0 bis 29 in Dateireihenfolge, hier S0 bis S29).
- HK4 und HK5 über `FR.hk`, also die F₂-Reduktion der ganzzahligen HK-Verfahren mit Δ_A = 0.
- Kern 24 über `K24.build` aus Sechserkern 0.

Den Schnitt T₆ (Durchschnitt aller Paarsummen W_{y_i} + W_{y_k} über P¹(F₄)) berechnet unverändert `cut_f4` aus `claudecode-paartest-sechserkerne.py`. Neu im Skript sind eine numpy-Arithmetik für GF(2^k) (k = 2, 4, 5), eine kleine Determinante über F₂[x₀, x₁, x₂], die Relationsmatrizen von Schritt 2 und ein exakter Rang über ℚ mit Brüchen. Fremder Code: keiner außer numpy und der Python-Standardbibliothek.

## 1. Rechenweg

**hergeleitet (Prosa)** — Netzmatrix und Linkskern. D(x) ∈ K^{m×ℓ} hat die Spalten C_t x. Ihr Linkskern ist N_x = {b ∈ K^m : bᵀ C_t x = 0 für alle t}. Wegen tr(C_t x bᵀ) = bᵀ C_t x ist das genau {b : x bᵀ ∈ X}. Das Skript prüft diese Gleichheit an allen 21 Punkten von P²(F₄) am Kern 24 gegen die Räume E′_x aus `FR.Frame` (Rohausgabe `[chk]`). Gemessen wird dim N_x = m − Rang D(x).

**hergeleitet (Prosa)** — Warum die Punktmengen den generischen Wert entscheiden. Ein r-Minor von D(x) ist eine Form vom Grad r in x mit Koeffizienten in F₂. Eine Form vom Grad d < q, die auf ganz P²(F_q) verschwindet, verschwindet auf F_q³. Weil jede Variable darin Grad < q hat, ist sie dann das Nullpolynom. Also ist der generische Rang über dem algebraischen Abschluss gleich dem größten Rang über P²(F_q), sobald q > min(m, ℓ) ist.
- Für m ≤ 6 entscheidet P²(F₁₆).
- Für m = 24 entscheidet P²(F₃₂) mit 1057 Punkten. Diese Menge habe ich deshalb über den Auftrag hinaus dazugenommen.
- P²(F₄) allein entscheidet in keinem Fall.

ν bezeichnet unten diesen generischen Wert m − Rang, also das Minimum von dim N_x über dem entscheidenden Körper.

**hergeleitet (Prosa)** — Zusätze in Schritt 1:
- (a) Bei ℓ = m ≤ 6 wird det D(x) als Polynom über F₂ nach Leibniz ausgerechnet.
- (b) Der Sprungort {x : dim N_x > ν} wird mit der Vereinigung der Ebenen ν_t = 0 verglichen. Dabei ist ν_t die Linearform mit Kern im A_t, berechnet als Kreuzprodukt der Spalten von A_t.
- (c) Die Dimension des gemeinsamen Linkskerns aller C_t, also der in x konstanten Lösungen b, wird gemeldet.
- (d) K24-4: die vier gedrehten Kopien von Sechserkern 0 in getrennten Spaltengruppen ohne das angebaute Paar (m = ℓ = 24), gebaut wie im ersten Teil von `K24.build`. Die Blockgleichungen werden geprüft.

**hergeleitet (Prosa)** — Schritt 2 rechnet über F₂ mit den Bitvektoren aus `claudecode-kern-24_lib.py`.
- D_M hat die Spalten vec(A_u M B_u) (3×m zeilenweise), M ∈ {I₂, E₁₂, E₂₁}.
- L ist eine Basis von ker D_I ⊂ F₂^ℓ.
- T^rel ist der Spaltenraum von [D₊L | D₋L]. Wegen D_I L = 0 ist das F(ker D_I ⊗ sl₂) im Sinn von Astra §1, denn I₂, E₁₂, E₂₁ spannen sl₂ in Charakteristik 2 auf.
- Der Vergleich mit T₆ läuft über F₄: Enthaltensein (Rang der Vereinigung gleich dim T₆) und Dimensionsgleichheit.

## 2. Schritt 1: Netzkorang

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe Blöcke `[s1]`. Verteilung = Anzahl der Punkte je Wert von dim N_x. Die dreißig Sechserkerne liefern Zeile für Zeile dieselben Zahlen; sie stehen in einer Zeile.

| Kern | m | ℓ | min P²(F₄) | Verteilung P²(F₄) (21 Punkte) | min P²(F₁₆) | Verteilung P²(F₁₆) (273 Punkte) | ν | det D(x) bei ℓ = m |
|---|---|---|---|---|---|---|---|---|
| HK4 | 4 | 4 | 1 | {1: 19, 2: 2} | 1 | {1: 271, 2: 2} | 1 | ≡ 0 |
| HK5 | 5 | 5 | 1 | {1: 18, 2: 3} | 1 | {1: 270, 2: 3} | 1 | ≡ 0 |
| S0 bis S29 (je) | 6 | 6 | 1 | {1: 14, 2: 6, 3: 1} | 1 | {1: 254, 2: 18, 3: 1} | 1 | ≡ 0 |
| Kern 24 | 24 | 25 | 5 | {5: 15, 7: 4, 8: 1, 9: 1} | 5 | {5: 267, 7: 4, 8: 1, 9: 1} | 5 | — |
| K24-4 (Zusatz) | 24 | 24 | 4 | {4: 11, 6: 4, 8: 6} | 4 | {4: 239, 6: 28, 8: 6} | 4 | ≡ 0 (aus ν ≥ 1) |

**übernommen (Quelle: eigene Rechnung)** — Über P²(F₃₂) (1057 Punkte): Kern 24 hat {5: 1051, 7: 4, 8: 1, 9: 1}, K24-4 hat {4: 991, 6: 60, 8: 6}. Damit ist ν = 5 beziehungsweise ν = 4 entschieden (§1). Bei HK4, HK5 und den Sechserkernen entscheidet P²(F₁₆). Bei ℓ = m ≤ 6 bestätigt die Leibniz-Rechnung det D(x) = 0 in F₂[x₀, x₁, x₂] direkt.

**übernommen (Quelle: eigene Rechnung)** — Gemeinsamer Linkskern aller C_t: Dimension 0 in allen Fällen. Der Korang kommt also nicht von einem in x konstanten b.

**übernommen (Quelle: eigene Rechnung)** — Sprungort gegen Ebenen:

| Kern | Sprungpunkte P²(F₄) | Ebenenpunkte P²(F₄) | Sprungpunkte P²(F₁₆) | Ebenenpunkte P²(F₁₆) | Sprung ⊂ Ebenen | verschiedene Ebenen |
|---|---|---|---|---|---|---|
| HK4 | 2 | 14 | 2 | 62 | ja | 4 von 4 |
| HK5 | 3 | 17 | 3 | 77 | ja | 5 von 5 |
| S0 bis S29 (je) | 7 | 19 | 19 | 91 | ja | 6 von 6 |
| Kern 24 | 6 | 21 | 6 | 105 | ja | — |
| K24-4 | 10 | 21 | 34 | 105 | ja | — |

In keinem Fall ist umgekehrt jeder Ebenenpunkt ein Sprungpunkt.

**übernommen (Quelle: eigene Rechnung)** — Zusatz über ℚ (Rohausgabe `[q]`). Aus den ganzzahligen Daten von `load_hk` wird nach dem Rang von α über ℚ getrennt:
- HK4 und HK5 haben ℓ = m und Δ_A = 0 auch über ℚ.
- Die Blockgleichungen gelten über ℤ.
- Die Blöcke reduzieren modulo 2 genau auf die von `FR.hk`.

Der größte Rang von D(x) über dem Gitter {0, …, m}³ ist 3 bei HK4 und 4 bei HK5. Jeder Minor hat Grad ≤ m, also entscheidet dieses Gitter den generischen Rang über ℚ. Damit ist ν = 1 und det D(x) ≡ 0 auch über ℚ. Bei HK ist das kein Effekt der Charakteristik 2.

**hergeleitet (Prosa)** — Einordnung gegen Fable §5 und §8, nur als Abgleich der Messung mit den dort genannten Fallunterscheidungen:
- (★) verlangt ν ≥ 1 am Kern 24. Gemessen ist ν = 5 und dim N_x ≥ 5 an allen Punkten.
- Fables zweiter Fall „ℓ = m und det D(x) ≢ 0, also ν = 0“ tritt an keinem der gemessenen Kerne mit ℓ = m ein, auch nicht an HK.
- ν trennt die Sechserkerne nicht von HK: beide haben ν = 1.
- ν(K24-4) = 4 = 4·ν(Sechserkern) passt zur Additivität über direkte Summen in getrennten Spaltengruppen (Fable §5). Das angebaute Paar erhöht ν von 4 auf 5, um genau ℓ − m = 1. Ob das allgemein so ist, ist eine einzelne Beobachtung.

**offen** — Warum det D(x) bei allen gemessenen exakten Kernen mit ℓ = m identisch verschwindet (über F₂, bei HK auch über ℚ), habe ich nicht untersucht. Die Dimensionszählung (x ⊗ K^m schneidet X in Dimension ≥ m − ℓ) erklärt es nicht. Ob ν − ν₀ für eine geeignete Grundgröße ν₀ eine brauchbare Größe ist, ist offen. Eine Möglichkeit wäre ν₀ = Zahl der unzerlegbaren Bausteine; das ist nicht hergeleitet.

## 3. Schritt 2: Produktrelationen (Astra (1))

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe Blöcke `[s2]`. „Schnitt“ ist der gemessene Durchschnitt aller Paarsummen über P¹(F₄) (`cut_f4`).

| Kern | m | ℓ | Rang D_I | dim ker D_I | Basis von ker D_I | Rang D₊L | Rang D₋L | Rang [D₊L \| D₋L] | dim Schnitt | T^rel ⊂ Schnitt | T^rel = Schnitt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HK4 | 4 | 4 | 4 | 0 | — | 0 | 0 | 0 | 0 | ja | ja |
| HK5 | 5 | 5 | 5 | 0 | — | 0 | 0 | 0 | 0 | ja | ja |
| S0 bis S29 (je) | 6 | 6 | 5 | 1 | 111111 | 1 | 1 | 2 | 2 | ja | ja |
| Kern 24 (Zusatz) | 24 | 25 | 21 | 4 | je 111111 auf den Blöcken einer Kopie | 4 | 4 | 8 | 8 | ja | ja |

**übernommen (Quelle: eigene Rechnung)** — Bei jedem Sechserkern ist die einzige Relation Σ_{u=1}^{6} A_u B_u = 0 über F₂. Am Kern 24 sind es die vier entsprechenden Relationen der Kopien; der 25. Block kommt in keiner vor. T^rel liegt jeweils in X. Basis von T^rel bei S0 (3×6, Zeilen durch „|“ getrennt, Spalte k an Stelle k): `111011|000000|111111` und `000000|000110|000010`.

**hergeleitet (Prosa)** — Damit greift Astras Kriterium (1) an allen dreißig Sechserkernen: Der Rang ist 2. Nach Astra §1 (übernommen, nicht nachgeprüft) folgt T^rel ⊂ J_Y für jede Punktmenge mit mindestens zwei Punkten. Zusammen mit der gemessenen Gleichheit über F₄ ist T₆ = T^rel ⊗ F₄. Nach Astras Argument ist der Vollschnitt dann über jedem K ⊇ F₄ die Skalarerweiterung dieser Ebene. Am Kern 24 ist der gemessene Schnitt der Dimension 8, die vier gedrehten Kopien von T₆, genau T^rel der vier Kopienrelationen. Bei HK4 und HK5 gibt es keine Relation, passend zum Schnitt 0.

## 4. Schritt 3

**übernommen (Quelle: eigene Rechnung)** — Nicht ausgeführt. Der Auftrag verlangt ihn nur, wenn ν = 0 bei HK5 und ν ≥ 1 am Kern 24 ist. Gemessen ist ν = 1 bei HK5 (über F₂ und über ℚ) und ν = 5 am Kern 24 (Rohausgabe `[s3]`). Das Skript enthält für Schritt 3 nur diese Abfrage, keine Rechnung.

**offen** — Der kleinste Grad eines polynomialen b(x) mit b(x)ᵀ C_t x ≡ 0 und der Spann der x b(x)ᵀ sind damit an keinem Kern bestimmt. Das gilt für HK5, die Sechserkerne und den Kern 24.

## 5. Selbstprüfungen

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe `[chk]`:
- Die neue GF(4)-Tabelle ist identisch mit der aus `claudecode-kern-24-f4_gf4.py`.
- Die Ränge von D(x) über F₄ stimmen an allen 21 Punkten mit dessen Rangfunktion überein (Kern 24).
- An den sieben F₂-Punkten sind die Ränge über F₄, F₁₆ und F₃₂ gleich.
- GF(4), GF(16) und GF(32) bestehen Stichproben zu Inversen, Assoziativität und Distributivität.
- m − Rang D(x) ist an allen F₄-Punkten gleich dim E′_x aus `FR.Frame` (Kern 24).

In Schritt 2 wird jede Basis von ker D_I nachgerechnet (Σ h_u vec(A_u B_u) = 0). Im Zusatz K24-4 werden die Blockgleichungen geprüft.

## 6. Aufruf und Laufzeit

**übernommen (Quelle: eigene Rechnung)** — Aufruf aus `erkundung/steigung-fuenf/`:

```
python3 claudecode-netzkorang.py all
```

Teilaufrufe `check`, `s1`, `s2`, `q`, `s3`. Kein Zufall. Laufzeit des vollen Aufrufs: 2,2 s Wandzeit (`time`: real 0m2.243s, user 0m2.572s), Python 3.13, numpy, vier Kerne. Der Abgleich zweier voller Läufe ergab dieselbe Ausgabe bis auf die Zeitangaben.

## Anhang: Rohausgabe

**übernommen (Quelle: eigene Rechnung)** — Vollständige Ausgabe von `python3 claudecode-netzkorang.py all`:

```
=== check: GF(2^k) code
[chk] K24: rank D(x) over F_4 (new code, k = 2) == claudecode-kern-24-f4_gf4.py at all 21 points: True
[chk] K24: ranks at the seven F_2-points equal over F_4, F_16, F_32: True
[chk] GF(4): inverses True, associativity True, distributivity True
[chk] GF(16): inverses True, associativity True, distributivity True
[chk] GF(32): inverses True, associativity True, distributivity True
[chk] GF(4) table == claudecode-kern-24-f4_gf4.MUL: True
[chk] K24: m - rank D(x) == dim E'_x of FR.Frame (b with x b^T in X) at all F_4-points: True
=== S1: net corank dim N_x = m - rank D(x)
[s1] HK4: m = 4, l = 4, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 19, 2: 2} | F16: min 1, distribution {1: 271, 2: 2}
[s1] HK4 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 2 points, union of the planes nu_t = 0 14 points, jump within planes: True, planes within jump: False
[s1] HK4 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 2 points, union of the planes nu_t = 0 62 points, jump within planes: True, planes within jump: False
[s1] HK4: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 4 monomials; distinct planes 4 of 4
[s1] HK5: m = 5, l = 5, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 18, 2: 3} | F16: min 1, distribution {1: 270, 2: 3}
[s1] HK5 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 3 points, union of the planes nu_t = 0 17 points, jump within planes: True, planes within jump: False
[s1] HK5 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 3 points, union of the planes nu_t = 0 77 points, jump within planes: True, planes within jump: False
[s1] HK5: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 5 of 5
[s1] S0: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S0 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S0 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S0: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S1: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S1 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S1 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S1: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S2: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S2 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S2 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S2: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S3: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S3 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S3 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S3: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S4: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S4 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S4 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S4: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S5: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S5 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S5 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S5: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S6: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S6 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S6 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S6: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S7: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S7 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S7 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S7: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S8: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S8 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S8 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S8: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S9: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S9 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S9 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S9: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S10: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S10 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S10 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S10: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S11: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S11 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S11 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S11: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S12: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S12 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S12 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S12: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S13: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S13 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S13 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S13: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S14: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S14 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S14 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S14: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S15: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S15 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S15 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S15: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S16: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S16 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S16 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S16: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S17: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S17 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S17 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S17: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S18: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S18 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S18 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S18: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S19: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S19 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S19 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S19: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S20: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S20 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S20 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S20: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S21: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S21 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S21 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S21: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S22: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S22 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S22 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S22: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S23: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S23 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S23 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S23: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S24: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S24 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S24 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S24: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S25: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S25 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S25 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S25: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S26: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S26 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S26 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S26: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S27: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S27 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S27 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S27: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S28: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S28 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S28 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S28: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] S29: m = 6, l = 6, common left kernel of all C_t: 0 | F4: min 1, distribution {1: 14, 2: 6, 3: 1} | F16: min 1, distribution {1: 254, 2: 18, 3: 1}
[s1] S29 F4: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 7 points, union of the planes nu_t = 0 19 points, jump within planes: True, planes within jump: False
[s1] S29 F16: generic corank 1 (decided over F16); jump locus (dim N_x > 1) 19 points, union of the planes nu_t = 0 91 points, jump within planes: True, planes within jump: False
[s1] S29: det D(x) over F_2[x] has 0 monomials (det == 0: True); prod_t nu_t has 6 monomials; distinct planes 6 of 6
[s1] K24: m = 24, l = 25, common left kernel of all C_t: 0 | F4: min 5, distribution {5: 15, 7: 4, 8: 1, 9: 1} | F16: min 5, distribution {5: 267, 7: 4, 8: 1, 9: 1} | F32: min 5, distribution {5: 1051, 7: 4, 8: 1, 9: 1}
[s1] K24 F4: generic corank 5 (decided over F32); jump locus (dim N_x > 5) 6 points, union of the planes nu_t = 0 21 points, jump within planes: True, planes within jump: False
[s1] K24 F16: generic corank 5 (decided over F32); jump locus (dim N_x > 5) 6 points, union of the planes nu_t = 0 105 points, jump within planes: True, planes within jump: False
[s1] K24-4: m = 24, l = 24, common left kernel of all C_t: 0 | F4: min 4, distribution {4: 11, 6: 4, 8: 6} | F16: min 4, distribution {4: 239, 6: 28, 8: 6} | F32: min 4, distribution {4: 991, 6: 60, 8: 6}
[s1] K24-4 F4: generic corank 4 (decided over F32); jump locus (dim N_x > 4) 10 points, union of the planes nu_t = 0 21 points, jump within planes: True, planes within jump: False
[s1] K24-4 F16: generic corank 4 (decided over F32); jump locus (dim N_x > 4) 34 points, union of the planes nu_t = 0 105 points, jump within planes: True, planes within jump: False
[s1] summary (name, m, l, min F_4, min F_16, min F_32, generic corank, det == 0 for l = m):
[s1]   ('HK4', 4, 4, 1, 1, None, 1, True)
[s1]   ('HK5', 5, 5, 1, 1, None, 1, True)
[s1]   ('S0', 6, 6, 1, 1, None, 1, True)
[s1]   ('S1', 6, 6, 1, 1, None, 1, True)
[s1]   ('S2', 6, 6, 1, 1, None, 1, True)
[s1]   ('S3', 6, 6, 1, 1, None, 1, True)
[s1]   ('S4', 6, 6, 1, 1, None, 1, True)
[s1]   ('S5', 6, 6, 1, 1, None, 1, True)
[s1]   ('S6', 6, 6, 1, 1, None, 1, True)
[s1]   ('S7', 6, 6, 1, 1, None, 1, True)
[s1]   ('S8', 6, 6, 1, 1, None, 1, True)
[s1]   ('S9', 6, 6, 1, 1, None, 1, True)
[s1]   ('S10', 6, 6, 1, 1, None, 1, True)
[s1]   ('S11', 6, 6, 1, 1, None, 1, True)
[s1]   ('S12', 6, 6, 1, 1, None, 1, True)
[s1]   ('S13', 6, 6, 1, 1, None, 1, True)
[s1]   ('S14', 6, 6, 1, 1, None, 1, True)
[s1]   ('S15', 6, 6, 1, 1, None, 1, True)
[s1]   ('S16', 6, 6, 1, 1, None, 1, True)
[s1]   ('S17', 6, 6, 1, 1, None, 1, True)
[s1]   ('S18', 6, 6, 1, 1, None, 1, True)
[s1]   ('S19', 6, 6, 1, 1, None, 1, True)
[s1]   ('S20', 6, 6, 1, 1, None, 1, True)
[s1]   ('S21', 6, 6, 1, 1, None, 1, True)
[s1]   ('S22', 6, 6, 1, 1, None, 1, True)
[s1]   ('S23', 6, 6, 1, 1, None, 1, True)
[s1]   ('S24', 6, 6, 1, 1, None, 1, True)
[s1]   ('S25', 6, 6, 1, 1, None, 1, True)
[s1]   ('S26', 6, 6, 1, 1, None, 1, True)
[s1]   ('S27', 6, 6, 1, 1, None, 1, True)
[s1]   ('S28', 6, 6, 1, 1, None, 1, True)
[s1]   ('S29', 6, 6, 1, 1, None, 1, True)
[s1]   ('K24', 24, 25, 5, 5, 5, 5, None)
[s1]   ('K24-4', 24, 24, 4, 4, 4, 4, True)
[s1] time 1.4s
=== S2: product relations over F_2
[s2] HK4: m = 4, l = 4, rank D_I = 4, dim ker D_I = 0, rank D_+L = 0, rank D_-L = 0, rank [D_+L | D_-L] = 0, cut over P^1(F_4) = 0, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): []
[s2] HK5: m = 5, l = 5, rank D_I = 5, dim ker D_I = 0, rank D_+L = 0, rank D_-L = 0, rank [D_+L | D_-L] = 0, cut over P^1(F_4) = 0, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): []
[s2] S0: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S0: basis of T_rel as 3 x m matrices (rows separated by '|'): ['111011|000000|111111', '000000|000110|000010']
[s2] S1: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S2: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S3: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S4: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S5: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S6: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S7: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S8: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S9: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S10: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S11: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S12: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S13: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S14: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S15: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S16: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S17: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S18: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S19: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S20: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S21: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S22: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S23: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S24: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S25: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S26: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S27: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S28: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] S29: m = 6, l = 6, rank D_I = 5, dim ker D_I = 1, rank D_+L = 1, rank D_-L = 1, rank [D_+L | D_-L] = 2, cut over P^1(F_4) = 2, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['111111']
[s2] K24: m = 24, l = 25, rank D_I = 21, dim ker D_I = 4, rank D_+L = 4, rank D_-L = 4, rank [D_+L | D_-L] = 8, cut over P^1(F_4) = 8, T_rel in cut: True, T_rel == cut: True, T_rel in X: True, ker D_I basis (bit u = block u): ['1111110000000000000000000', '0000001111110000000000000', '0000000000001111110000000', '0000000000000000001111110']
[s2] K24: basis of T_rel as 3 x m matrices (rows separated by '|'): ['111111000000000000000000|111011000000000000000000|000000000000000000000000', '000000111111000000000000|000000111011000000000000|000000000000000000000000', '000000000000111011000000|000000000000111111000000|000000000000000000000000', '000000000000000000111011|000000000000000000111111|000000000000000000000000', '000010000000000000000000|000000000000000000000000|000110000000000000000000', '000000000010000000000000|000000000000000000000000|000000000110000000000000', '000000000000000000000000|000000000000000010000000|000000000000000110000000', '000000000000000000000000|000000000000000000000010|000000000000000000000110']
[s2] (dim ker D_I, rank [D_+L|D_-L], cut F_4, T_rel == cut) -> cores:
[s2]   (0, 0, 0, True): 2 cores: ['HK4', 'HK5']
[s2]   (1, 2, 2, True): 30 cores: ['S0', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'S11', 'S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S18', 'S19', 'S20', 'S21', 'S22', 'S23', 'S24', 'S25', 'S26', 'S27', 'S28', 'S29']
[s2] time 0.2s
=== Q: HK4 and HK5 over Q (addition)
[q] HK4: 20 terms, l over Q = 4, Delta_A over Q = 0, block equations over Z: True, blocks reduce mod 2 to those of FR.hk: True
[q] HK4: max rank D(x) over the grid {0..4}^3 = 3, generic corank over Q = 1, det D(x) == 0 over Q: True; corank distribution on the grid {1: 116, 2: 8}
[q] HK5: 25 terms, l over Q = 5, Delta_A over Q = 0, block equations over Z: True, blocks reduce mod 2 to those of FR.hk: True
[q] HK5: max rank D(x) over the grid {0..5}^3 = 4, generic corank over Q = 1, det D(x) == 0 over Q: True; corank distribution on the grid {1: 200, 2: 15}
=== S3: gate
[s3] HK5: generic corank nu = 1
[s3] K24: generic corank nu = 5
[s3] condition of the task (nu = 0 at HK5 and nu >= 1 at K24) is checked against these values; the syzygy computation of step 3 is not part of this script
runtime 2.1s
```
