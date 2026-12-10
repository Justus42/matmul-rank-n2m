Außerhalb der Stufen, ungeprüft, kein Status.

# Netzkorang an weiteren Kernen

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-netzkorang-daten.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rechenzeit insgesamt unter zehn Minuten in einem Block, der Schlusslauf gut zwei Minuten. Skript: `erkundung/steigung-fuenf/claudecode-netzkorang-daten.py`.

## Ergebnis in Kürze

**übernommen (Quelle: eigene Rechnung)** — Schritt 1: Alle direkten Summen haben ν = Zahl der Summanden. HK4 ⊕ HK5, HK5 ⊕ S0 und S0 ⊕ S1 haben ν = 2, der Zusatz HK4 ⊕ HK5 ⊕ S0 hat ν = 3.

**übernommen (Quelle: eigene Rechnung)** — Schritt 2: Die Teilkerne von HK5 haben in allen 25 Wahlen ν = m − ℓ′, also vollen Spaltenrang. Bei S0 ist ν = m − ℓ′ oder m − ℓ′ + 1, je nachdem, ob die gestrichenen Tripel den Träger des generischen Rechtskerns von D(x) treffen. Am Kern 24 bleibt ν ≥ 5 bei jeder Streichung, weit über m − ℓ′. Das Streichen des angebauten Blocks 25 hebt ν von 5 auf 6.

**übernommen (Quelle: eigene Rechnung)** — Schritt 3 gelingt: Nach der Bauweise aus Fable §3.1/§3.2 gibt es exakte Kerne mit ℓ − m = 2 (m = 48 und m = 54) und ℓ − m = 3 (m = 72). Aus Kopien von S0 gilt an allen elf gebauten Kernen ν = c + (ℓ − m). Aus Kopien von S3 gilt dagegen ν = c für ℓ − m = 1, 2, 3, ebenso aus der Mischung S0, S1, S2, S3. Baut man den Kern 24 mit `K24.build` aus jedem der dreißig Sechserkerne, so haben 12 davon ν = 5 und 18 ν = 4. **Das vermutete Muster ν = c + (ℓ − m) ist damit gebrochen.** ν hängt nicht nur von c und ℓ − m ab. In allen gebauten Kernen liegt ν bei c oder bei c + (ℓ − m).

**übernommen (Quelle: eigene Rechnung)** — Schritt 4: Der kleinste Grad eines polynomialen Linkskernvektors ist e = 2 bei HK4, e = 3 bei HK5 und e = 3 bei allen dreißig Sechserkernen, über F₂ und bei HK4, HK5 auch über ℚ. Im Grad e ist der Lösungsraum jeweils eindimensional. Die Vektoren stehen in §5.

## 0. Gelesen, Abgrenzung

**übernommen (Quelle: eigene Rechnung)** — Gelesen habe ich `CLAUDE.md`, den Auftrag und die Liste „Lies“:
- `claudecode-netzkorang.md` ganz, `claudecode-netzkorang.py` ganz;
- `claudecode-kern-24.md` bis zum ersten Absatz von §3.1, `claudecode-kern-24.py` bis zum Anfang von `linear_tests`;
- aus `claudecode-kern-24_lib.py` die Teile `Basis`, `solve`, `block_equations_ok`, `trace_space`, `solve_C`;
- `claude/fable-rang-zwei-kosten.md` §1 bis §3.

Dazu Kopf und Hilfsfunktionen von `claudecode-paartest-sechserkerne.py` sowie `load_hk` und `split_hk_f2` aus `claudecode-kern-24-schritt3.py`. `versuche/` habe ich aufgelistet, `README.md` gelesen und nach „Netzkorang“, „Anbau“, „Kern 24“, „Teilkern“ und „N_x“ durchsucht, ohne Treffer. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nach der Sitzungsanweisung (zuerst `CLAUDE.md`, dann der Auftrag) nicht gelesen. Nicht geöffnet habe ich `pruefvermerke/`, `pruefung-*.md`, `archiv/` und die Übergaben. Eingeblendet wurde mir nichts davon.

**übernommen (Quelle: eigene Rechnung)** — Daten und Bausteine kommen unverändert aus den vorhandenen Skripten:
- Sechserkerne S0 bis S29 über `PS.core_abc` (Dateireihenfolge von `w0_m6_f2.txt`);
- HK4, HK5 über `FR.hk`, die ganzzahligen HK-Daten über `load_hk`;
- der Kern 24 über `K24.build`;
- `GFq.rank`, `net_matrix`, `rank_q` und `four_copies_core` aus `claudecode-netzkorang.py`.

Neu sind die Körper GF(8), GF(64) und GF(128), Summen und Teilkerne, der allgemeine Anbau `build_multi`, die Variation der C_t und die polynomialen Kernvektoren. Fremder Code: keiner außer numpy und der Python-Standardbibliothek.

## 1. Rechenweg

**hergeleitet (Prosa)** — ν ist wie im ersten Bericht der generische Wert von dim N_x = m − Rang D(x), D(x) = [C_t x]_t ∈ K^{m×ℓ}. Ein r-Minor ist eine Form vom Grad r über F₂. Eine von null verschiedene Form vom Grad < q verschwindet nicht auf ganz P²(F_q). Also ist ν = min über P²(F_q) von m − Rang D(x), sobald q > min(m, ℓ). Das Skript wählt das kleinste q = 2^k ≥ 16 mit q > min(m, ℓ):
- F₁₆ für m ≤ 15;
- F₃₂ für m = 24, 30;
- F₆₄ für m = 36 bis 54;
- F₁₂₈ für m = 72 (16513 Punkte).

Alle Werte sind so entschieden, keiner durch Zufallsauswertung.

**hergeleitet (Prosa)** — Frühes Abbrechen in Schritt 2 am Kern 24. Streicht man Spalten von D(x), sinkt der Rang an keinem Punkt. Also gilt dim N_x ≥ 5 an jedem Punkt für jeden Teilkern des Kerns 24. Erreicht ein Punkt den Wert 5, ist das Minimum über P²(F₃₂) gleich 5, und der Durchlauf bricht ab. Sonst läuft er über alle 1057 Punkte.

**hergeleitet (Prosa)** — Rechtskern und Teilkerne. Über dem Funktionenkörper F₂(x₀, x₁, x₂) sei R der Rechtskern von D(x), dim R = ℓ − (m − ν). Für eine Spaltenmenge S ist Rang D_S = |S| − dim(R ∩ K^S). Also gilt ν(Teilkern) = m − ℓ′ + dim(R ∩ K^S) mit ℓ′ = |S|. Ist dim R = 1 mit Träger σ, ist ν(Teilkern) = m − ℓ′ + [σ ⊆ S]. Das Skript bestimmt σ als Menge der Spalten t, deren Streichung ν nicht ändert.

**hergeleitet (Prosa)** — Anbau (Schritt 3), verallgemeinert aus `K24.build`:
- c gedrehte Kopien von Sechserkernen auf den Spaltengruppen 6i … 6i+5. Kopie i wird mit g_i gedreht, ρ_i g_i⁻¹ = e₁ᵀ (Zeile 0) oder e₂ᵀ (Zeile 1), g_i aus `K24.complete_gl3`.
- p neue Paare A_p = [e₁ e₂], B_p^{(i)} = v_{p,i} e_{k₀,i}ᵀ mit v_{p,i} ∈ F₂² (auch 0).
- Fable §3.2 auf p Paare übertragen: F^⊥ wird von Φ₁, …, Φ_c aufgespannt. T₁ + … + T_p + F ist genau dann direkt, wenn die Abbildung (Z_p)_p ↦ (Σ_p tr(B_p^{(i)} Φ_i g_i⁻¹ A Z_p))_i auf M₂^p injektiv ist. Das Skript rechnet das auf zwei Wegen nach: Rang dieser c × 4p-Matrix und Rang von F + ΣT_p.
- Dann werden alle C_t neu aus B_u C_t A_u = δ_{tu} I₂ bestimmt (`L.solve_C`). Nachgerechnet werden die Blockgleichungen, die Unabhängigkeit der M_u modulo W₀ und dim X = 3m − ℓ.
- Nötig ist 4p ≤ c, denn jede Kopie trägt Kodimension 1 zu F bei.
- Wo die Abbildung für das zweite oder dritte Paar nicht von Hand gewählt ist, nimmt das Skript das lexikographisch erste v ∈ (F₂² ∖ 0)^c mit Injektivität.

**hergeleitet (Prosa)** — Bei 3m > dim F sind die C_t nicht eindeutig. Das Skript nimmt die Lösung von `L.solve_C` und rechnet ν zusätzlich für vier andere Lösungen C_t + N_t mit B_u N_t A_u = 0 für alle u (Zufall mit festem Startwert).

**hergeleitet (Prosa)** — Schritt 4. Unbekannt sind die Koeffizienten von b_k(x), k = 1 … m, homogen vom Grad e. Die Gleichungen sind die Koeffizienten von Σ_k b_k(x)(C_t x)_k vom Grad e + 1 für jedes t, als formales Polynom. Das ist ein lineares System über F₂ bzw. ℚ (exakt mit Brüchen); e steigt von 0 an. Die Suche endet spätestens bei e = m − 1: Bei ν = 1 ist adj D(x) ≠ 0, und wegen adj D · D = det D · I = 0 ist jede Zeile von adj D ein Linkskernvektor vom Grad m − 1. Jede gefundene Lösung wird durch Polynommultiplikation nachgerechnet.

## 2. Schritt 1: Direkte Summen

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe `[s1]`. Die Summanden liegen auf getrennten Spaltengruppen ohne Drehung. Die Blockgleichungen rechnet das Skript nach. ν ist über P²(F₁₆) voll durchlaufen.

| Summe | m = ℓ | ν | Verteilung von dim N_x über P²(F₁₆) |
|---|---|---|---|
| HK4 ⊕ HK5 | 9 | 2 | {2: 270, 3: 1, 4: 2} |
| HK5 ⊕ S0 | 11 | 2 | {2: 253, 3: 17, 4: 3} |
| S0 ⊕ S1 | 12 | 2 | {2: 239, 3: 30, 4: 3, 6: 1} |
| HK4 ⊕ HK5 ⊕ S0 (Zusatz) | 15 | 3 | {3: 253, 4: 17, 5: 1, 6: 2} |

**hergeleitet (Prosa)** — Bei getrennten Spaltengruppen ist D(x) blockdiagonal, und dim N_x ist an jedem Punkt die Summe der Werte der Summanden. Additivität ist hier also kein Befund, sondern Bauart. Die Rechnung bestätigt nur, dass Daten und Code das wiedergeben. Die Verteilungen passen dazu. Bei HK4 ⊕ HK5 etwa heißt {2: 270, 3: 1, 4: 2}, dass die zwei Sprungpunkte von HK4 unter den drei von HK5 liegen (Sprungpunktzahlen aus dem ersten Bericht).

## 3. Schritt 2: Teilkerne

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe `[s2]`. Gestrichen werden j Tripel (A_t, B_t, C_t); die übrigen Blockgleichungen rechnet das Skript nach. Bei HK5 und S0 sind alle Wahlen gerechnet, jeweils voll über P²(F₁₆). Beim Kern 24 sind für j = 1 und j = 2 alle Wahlen gerechnet (25 und 300). Für j = 3 sind es 196 verschiedene Wahlen: 200 Ziehungen mit `random.Random(2026)` und fünf feste Wahlen. Gerechnet ist über P²(F₃₂) mit Abbruch an der Schranke 5 (§1). Die Blöcke sind unten 1-basiert gezählt (das Skript gibt sie bei HK5 und S0 0-basiert aus).

| Kern | j | ℓ′ | m − ℓ′ | ν: Zahl der Wahlen |
|---|---|---|---|---|
| HK5 (m = 5) | 1 | 4 | 1 | 1: 5 |
| HK5 | 2 | 3 | 2 | 2: 10 |
| HK5 | 3 | 2 | 3 | 3: 10 |
| S0 (m = 6) | 1 | 5 | 1 | 1: 4, 2: 2 (Block 1 oder 2 gestrichen) |
| S0 | 2 | 4 | 2 | 2: 14, 3: 1 (Blöcke 1 und 2 gestrichen) |
| S0 | 3 | 3 | 3 | 3: 20 |
| Kern 24 (m = 24) | 1 | 24 | 0 | 5: 24, 6: 1 (Block 25 gestrichen) |
| Kern 24 | 2 | 23 | 1 | 5: 256, 6: 44 |
| Kern 24 | 3 | 22 | 2 | 5: 128, 6: 64, 7: 4 (196 Wahlen) |

**übernommen (Quelle: eigene Rechnung)** — Generischer Rechtskern von D(x):
- HK5: Rang 4, dim R = 1, Träger alle fünf Spalten.
- S0: Rang 5, dim R = 1, Träger Spalten 3 bis 6.
- Kern 24: Rang 19, dim R = 6, Vereinigung der Träger die Spalten 1 bis 24. Spalte 25 liegt in keinem Träger.

**übernommen (Quelle: eigene Rechnung)** — HK5 über ℚ (Gitter {0, …, 5}³, Minoren vom Grad ≤ 5): In allen 25 Wahlen ist ν = j, wie über F₂.

**hergeleitet (Prosa)** — Einordnung gegen die Formel aus §1:
- HK5: Der Träger ist voll. Jede Streichung trifft ihn, also ν = m − ℓ′ = j. Die Teilkerne haben vollen Spaltenrang; „m − ℓ + 1“ tritt bei HK5 nie ein.
- S0: ν = j + 1 genau dann, wenn nur Blöcke außerhalb des Trägers {3, 4, 5, 6} gestrichen werden, also bei {1}, {2} und {1, 2}. Sonst ist ν = j. Das sind genau die gemessenen Zahlen 2, 1 und 0 Wahlen mit ν = j + 1.
- Kern 24: Hier ist m − ℓ′ ≤ 2 und ν ≥ 5. Die Schranke m − ℓ′ ist weit entfernt. Der Abstand ν − (m − ℓ′) = dim(R ∩ K^S) ist 5 oder 6 bei j = 1, 4 oder 5 bei j = 2 und 3, 4 oder 5 bei j = 3.

**übernommen (Quelle: eigene Rechnung)** — Die 44 Paare mit ν = 6 bei j = 2 sind:
- alle 24 Paare (t, 25);
- in jeder Kopie drei Paare: (1, 2), (3, 6), (4, 5) und ihre Verschiebungen um 6, 12, 18;
- die acht Paare zwischen {1, 2} und {13, 14} sowie zwischen {7, 8} und {19, 20}.

Die Liste steht vollständig in der Rohausgabe. Die vier Tripel mit ν = 7 sind {1, 2, 25}, {1, 13, 25}, {1, 14, 25} und {7, 8, 20}.

**übernommen (Quelle: eigene Rechnung)** — Kern 24 ohne Block 25 gegen K24-4: Beide haben dieselben A_t und B_t. Die C_t sind verschieden, denn `K24.build` löst nach dem Anbau alle C_t neu. Der Kern 24 ohne Block 25 hat ν = 6, K24-4 mit seinen ursprünglichen C_t hat ν = 4. Die homogenen Lösungen N mit B_u N A_u = 0 bilden bei K24-4 einen Raum der Dimension 4. Vier zufällige andere Lösungen C_t + N_t (`random.Random(11)`) geben jeweils ν = 4.

**hergeleitet (Prosa)** — Daraus folgt: Bei nicht gesättigtem Kern (dim F < 3m) ist ν keine Funktion von (A_t, B_t) allein. Er hängt von der Wahl der C_t ab, und die Wahl aus dem Kern 24 liegt über dem Wert bei zufälliger Wahl.

## 4. Schritt 3: Mehr angebaute Paare

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe `[s3]`. c ist die Zahl der Sechserkern-Kopien, p die Zahl der angebauten Paare, also ℓ = 6c + p und m = 6c. „Zeilen“ gibt an, ob ρ g_i⁻¹ = e₁ᵀ (0) oder e₂ᵀ (1) ist. Die Vektoren v_{p,i} stehen in der Rohausgabe. Bei jedem Kern in der Tabelle gilt:
- T + F ist direkt;
- die Blockgleichungen gelten für alle ℓ² Blockpaare;
- alle M_u sind modulo W₀ unabhängig;
- dim X = 3m − ℓ.

ν ist über dem angegebenen Körper voll durchlaufen.

| Kern | Kopien | m | ℓ | dim F (3m) | C eindeutig | ν | c + (ℓ − m) | Verteilung |
|---|---|---|---|---|---|---|---|---|
| K(4,1) = Kern 24 | S0 ×4 | 24 | 25 | 72 (72) | ja | 5 | 5 | F₃₂ {5: 1051, 7: 4, 8: 1, 9: 1} |
| K(5,1), Paar auf allen 5 | S0 ×5 | 30 | 31 | 89 (90) | nein, 1 | 6 | 6 | F₃₂ {6: 1021, 7: 30, 8: 1, 9: 2, 10: 2, 11: 1} |
| K(6,1), Paar auf allen 6 | S0 ×6 | 36 | 37 | 106 (108) | nein, 2 | 7 | 7 | F₆₄ {7: 4093, 9: 63, 11: 2, 12: 1, 13: 2} |
| K(7,1), Paar auf allen 7 | S0 ×7 | 42 | 43 | 123 (126) | nein, 3 | 8 | 8 | F₆₄ {8: 4031, 9: 62, 10: 62, 12: 1, 13: 2, 14: 2, 15: 1} |
| K(8,1), Paar auf allen 8 | S0 ×8 | 48 | 49 | 140 (144) | nein, 4 | 9 | 9 | F₆₄ {9: 4031, 11: 124, 15: 4, 16: 1, 17: 1} |
| Paar auf 4 von 5 Kopien | S0 ×5 | 30 | 31 | 89 (90) | nein, 1 | 6 | 6 | F₃₂ wie K(5,1) |
| K(8,2), Paare getrennt (Kern 24 ⊕ Kern 24) | S0 ×8 | 48 | 50 | 144 (144) | ja | 10 | 10 | F₆₄ {10: 4155, 14: 4, 16: 1, 18: 1} |
| K(8,2), Paar 1 auf 8, Paar 2 auf 4 | S0 ×8 | 48 | 50 | 144 (144) | ja | 10 | 10 | F₆₄ wie oben |
| K(8,2), beide Paare auf allen 8 | S0 ×8 | 48 | 50 | 144 (144) | ja | 10 | 10 | F₆₄ wie oben |
| K(9,2), beide Paare auf allen 9 | S0 ×9 | 54 | 56 | 161 (162) | nein, 1 | 11 | 11 | F₆₄ {11: 4093, 12: 62, 15: 1, 16: 2, 17: 1, 18: 1, 20: 1} |
| K(12,3), alle Paare auf allen 12 | S0 ×12 | 72 | 75 | 216 (216) | ja | 15 | 15 | F₁₂₈ {15: 16507, 21: 4, 24: 1, 27: 1} |
| K(4,1) | S0, S1, S2, S3 | 24 | 25 | 72 (72) | ja | **4** | 5 | F₃₂ {4: 961, 5: 90, 7: 4, 8: 1, 9: 1} |
| K(4,1) | S3 ×4 | 24 | 25 | 72 (72) | ja | **4** | 5 | F₃₂ {4: 991, 5: 60, 6: 2, 7: 2, 8: 1, 9: 1} |
| K(8,1), Paar auf allen 8 | S3 ×8 | 48 | 49 | 140 (144) | nein, 4 | **8** | 9 | F₆₄ {8: 3907, 9: 124, 10: 124, 12: 2, 15: 2, 17: 1, 20: 1} |
| K(8,2), beide Paare auf allen 8 | S3 ×8 | 48 | 50 | 144 (144) | ja | **8** | 10 | F₆₄ {8: 4031, 10: 124, 12: 2, 14: 2, 16: 1, 18: 1} |
| K(12,3), alle Paare auf allen 12 | S3 ×12 | 72 | 75 | 216 (216) | ja | **12** | 15 | F₁₂₈ {12: 16255, 15: 252, 18: 2, 21: 2, 24: 1, 27: 1} |

„nein, d“ heißt: Die homogenen C-Lösungen haben Dimension d. In allen sieben solchen Fällen geben vier andere Lösungen C_t + N_t (`random.Random(7)`) denselben Wert ν wie die Lösung von `L.solve_C`.

**übernommen (Quelle: eigene Rechnung)** — `K24.build` aus jedem der dreißig Sechserkerne (Index wie in `w0_m6_f2.txt`):
- ν = 5 bei den Kernen 0, 1, 2, 4, 8, 10, 18, 21, 23, 24, 27, 29;
- ν = 4 bei den Kernen 3, 5, 6, 7, 9, 11, 12, 13, 14, 15, 16, 17, 19, 20, 22, 25, 26, 28.

Die Wahl (k₀, ρ) trennt die beiden Gruppen nicht. ρ = (0, 0, 1) ist es überall, k₀ = 1 oder 0 kommt in beiden Gruppen vor.

**übernommen (Quelle: eigene Rechnung)** — Zwei Paare über dieselben vier Kopien: Die Abbildung ist nicht injektiv (Rang ≤ 4 < 8), für die C_t gibt es keine Lösung. **Hindernis in einem Satz:** Jede Kopie eines Sechserkerns trägt genau Kodimension 1 zu F bei; nach dem ersten Paar ist dim F = 72 = 3m, und ein zweites Paar bräuchte nach Fable §3.1 noch 3m − dim F ≥ 4.

**hergeleitet (Prosa)** — Einordnung:
- Aus S0 gebaut gilt ν = c + (ℓ − m) an allen elf Kernen mit p = 1, 2, 3. Das gilt auch, wenn die Paare alle Kopien berühren.
- Aus S3 gebaut gilt ν = c an allen vier Kernen. Die angebauten Paare erhöhen ν dort nicht.
- Das vermutete Muster ν = c + (ℓ − m) gilt also nicht allgemein. Schon bei m = 24, ℓ = 25 hängt ν vom Sechserkern ab.
- An allen gebauten Kernen aus Schritt 1 und 3 gilt c ≤ ν ≤ c + (ℓ − m). Für Teilkerne gilt die obere Schranke nicht: Der Kern 24 ohne Block 25 hat ℓ = m, vier Kopien und ν = 6 (§3).
- Die Zählung c (Zahl der Kopien) übernehme ich aus dem Auftrag. Ob ein K(c, p) mit verschränkten Paaren unzerlegbar ist, habe ich nicht untersucht.

**offen** — Was die 12 Sechserkerne mit ν(Kern 24) = 5 von den 18 mit ν = 4 unterscheidet, habe ich nicht untersucht. Mögliche Kandidaten sind die Lage von ρ g⁻¹ zu den A_u der Kopie oder der Träger des Rechtskerns von D(x) des Sechserkerns (bei S0 die Spalten 3 bis 6). Ebenfalls offen: ob ν ≥ c für alle Anbauten gilt und ob die Schranke ν ≤ c + (ℓ − m) allgemein hält. Andere Drehungen g, andere A_p und andere Sechserkerne in K(c, p) mit p ≥ 2 sind nicht gerechnet, außer S3.

## 5. Schritt 4: Polynomialer Kernvektor bei ℓ = m

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe `[s4]`. Für e = 0, 1, … ist die Dimension der Lösungen vom Grad e angegeben; die Suche endet beim ersten e mit Lösung.

| Kern | Körper | (e, dim) | kleinstes e | dim im Grad e |
|---|---|---|---|---|
| HK4 | F₂ | (0,0), (1,0), (2,1) | 2 | 1 |
| HK4 | ℚ | (0,0), (1,0), (2,1) | 2 | 1 |
| HK5 | F₂ | (0,0), (1,0), (2,0), (3,1) | 3 | 1 |
| HK5 | ℚ | (0,0), (1,0), (2,0), (3,1) | 3 | 1 |
| S0 bis S29 (je) | F₂ | (0,0), (1,0), (2,0), (3,1) | 3 | 1 |

**übernommen (Quelle: eigene Rechnung)** — Explizite Vektoren, Komponenten k = 1 … m durch „;“ getrennt. Jede Lösung ist nachgerechnet: b(x)ᵀ C_t x ≡ 0 für alle t.

HK5 über F₂ (e = 3):
```
b(x) = ( x0^3 + x0^2*x2 + x0*x1^2 + x0*x1*x2 ;
         x0^2*x1 + x0^2*x2 + x0*x1*x2 + x0*x2^2 + x1^3 + x1*x2^2 ;
         x0*x1*x2 + x0*x2^2 + x1^2*x2 + x2^3 ;
         x0*x1*x2 + x0*x2^2 ;
         x0^2*x2 + x0*x1*x2 )
```

HK5 über ℚ (e = 3, ganzzahlig normiert):
```
b(x) = ( -x0^3 + 2*x0^2*x1 - x0^2*x2 - x0*x1^2 + x0*x1*x2 ;
         x0^2*x1 - x0^2*x2 - 2*x0*x1^2 + 3*x0*x1*x2 - x0*x2^2 + x1^3 - 2*x1^2*x2 + x1*x2^2 ;
         -x0*x1*x2 + x0*x2^2 + x1^2*x2 - 2*x1*x2^2 + x2^3 ;
         x0*x1*x2 - x0*x2^2 ;
         -x0^2*x2 + x0*x1*x2 )
```

S0 über F₂ (e = 3):
```
b(x) = ( x0^3 + x0^2*x1 + x0^2*x2 + x0*x1*x2 ;
         x0^2*x1 + x0*x1^2 ;
         x0^2*x2 + x0*x2^2 ;
         x0*x1*x2 + x1*x2^2 ;
         x0*x1*x2 + x1^2*x2 ;
         x0*x1*x2 )
```

HK4 über F₂ (e = 2): (x0² + x0x1; x0x1 + x0x2 + x1² + x1x2; x1x2 + x2²; x0x2). Über ℚ: (x0² − x0x1; −x0x1 + x0x2 + x1² − x1x2; x1x2 − x2²; x0x2).

**hergeleitet (Prosa)** — Die ℚ-Vektoren von HK4 und HK5 reduzieren modulo 2 Komponente für Komponente auf die F₂-Vektoren; das habe ich von Hand abgeglichen. Weil der Lösungsraum im Grad e eindimensional ist, ist b(x) bis auf einen Skalar eindeutig. Er hat keinen gemeinsamen Faktor in allen Komponenten, sonst gäbe es eine Lösung kleineren Grades. Weil der Linkskern über F₂(x) bzw. ℚ(x) eindimensional ist und b(x) keinen gemeinsamen Faktor hat, ist jeder polynomiale Linkskernvektor ein polynomiales Vielfaches h(x)·b(x). Für die von null verschiedenen Zeilen von adj D(x), Grad m − 1, hat h den Grad m − 1 − e. Das ist 1 bei HK4 und HK5 und 2 bei den Sechserkernen. Die Faktoren h selbst habe ich nicht berechnet.

**übernommen (Quelle: eigene Rechnung)** — Nullstellen von b(x) auf P²(F₁₆): Bei HK4 ist b(x) ≠ 0 an 271 von 273 Punkten, bei HK5 an 270, bei S0 an 269. Bei HK4 und HK5 stimmt die Zahl der Nullstellen (2 bzw. 3) mit der Zahl der Sprungpunkte dim N_x > 1 aus dem ersten Bericht überein. Bei S0 sind es 4 Nullstellen gegen 19 Sprungpunkte. Ob die Mengen bei HK gleich sind, habe ich nicht verglichen.

## 6. Gesamttabelle

**übernommen (Quelle: eigene Rechnung)** — „Bausteine“ ist die Zahl der Summanden (Schritt 1) bzw. der Sechserkern-Kopien (Kern 24 und Schritt 3), wie im Auftrag gezählt. Bei Teilkernen zähle ich die Bausteine des Ausgangskerns. Mehrere Werte von ν bei Teilkernen stehen mit der Zahl der Wahlen.

| Kern | m | ℓ | ℓ − m | Bausteine | ν |
|---|---|---|---|---|---|
| HK4 ⊕ HK5 | 9 | 9 | 0 | 2 | 2 |
| HK5 ⊕ S0 | 11 | 11 | 0 | 2 | 2 |
| S0 ⊕ S1 | 12 | 12 | 0 | 2 | 2 |
| HK4 ⊕ HK5 ⊕ S0 | 15 | 15 | 0 | 3 | 3 |
| HK5, ein Tripel gestrichen | 5 | 4 | −1 | 1 | 1 (5 von 5) |
| HK5, zwei gestrichen | 5 | 3 | −2 | 1 | 2 (10 von 10) |
| HK5, drei gestrichen | 5 | 2 | −3 | 1 | 3 (10 von 10) |
| S0, ein Tripel gestrichen | 6 | 5 | −1 | 1 | 1 (4), 2 (2) |
| S0, zwei gestrichen | 6 | 4 | −2 | 1 | 2 (14), 3 (1) |
| S0, drei gestrichen | 6 | 3 | −3 | 1 | 3 (20 von 20) |
| Kern 24, ein Tripel gestrichen | 24 | 24 | 0 | 4 | 5 (24), 6 (1) |
| Kern 24, zwei gestrichen | 24 | 23 | −1 | 4 | 5 (256), 6 (44) |
| Kern 24, drei gestrichen (196 Wahlen) | 24 | 22 | −2 | 4 | 5 (128), 6 (64), 7 (4) |
| K24-4 (aus dem ersten Bericht, Zusatz) | 24 | 24 | 0 | 4 | 4 |
| K(4,1) = Kern 24 aus S0 | 24 | 25 | 1 | 4 | 5 |
| K(5,1) aus S0 | 30 | 31 | 1 | 5 | 6 |
| K(6,1) aus S0 | 36 | 37 | 1 | 6 | 7 |
| K(7,1) aus S0 | 42 | 43 | 1 | 7 | 8 |
| K(8,1) aus S0 | 48 | 49 | 1 | 8 | 9 |
| Paar auf 4 von 5 Kopien S0 | 30 | 31 | 1 | 5 | 6 |
| K(8,2) aus S0, drei Varianten | 48 | 50 | 2 | 8 | 10 |
| K(9,2) aus S0 | 54 | 56 | 2 | 9 | 11 |
| K(12,3) aus S0 | 72 | 75 | 3 | 12 | 15 |
| K(4,1) aus S0, S1, S2, S3 | 24 | 25 | 1 | 4 | 4 |
| K(4,1) aus S3 | 24 | 25 | 1 | 4 | 4 |
| K(8,1) aus S3 | 48 | 49 | 1 | 8 | 8 |
| K(8,2) aus S3 | 48 | 50 | 2 | 8 | 8 |
| K(12,3) aus S3 | 72 | 75 | 3 | 12 | 12 |
| `K24.build` aus Sechserkern i, 12 der 30 | 24 | 25 | 1 | 4 | 5 |
| `K24.build` aus Sechserkern i, 18 der 30 | 24 | 25 | 1 | 4 | 4 |

## 7. Selbstprüfungen

**übernommen (Quelle: eigene Rechnung)** — Rohausgabe `[chk]`:
- GF(4) bis GF(128) bestehen Stichproben zu Inversen, Assoziativität und Distributivität; die Punktzahl von P² ist q² + q + 1.
- Die Tabellen GF(4), GF(16), GF(32) sind identisch mit denen aus `claudecode-netzkorang.py`.
- Der Kern 24 gibt neu gerechnet ν = 5 mit derselben Verteilung wie im ersten Bericht.
- An den sieben F₂-Punkten sind die Ränge über allen sechs Körpern gleich und gleich dem F₂-Bitrang.

Außerdem:
- Jeder Teilkern und jede direkte Summe besteht die Blockgleichungen (`assert`).
- Jeder Anbau ist exakt nachgerechnet (§4).
- Jede Variation der C_t besteht die Blockgleichungen.
- Jeder polynomiale Kernvektor ist nachgerechnet.
- Die Reproduktion K(4,1) aus S0 gibt dieselben Werte wie `K24.build` (ν = 5, gleiche Verteilung).

## 8. Aufruf und Laufzeit

**übernommen (Quelle: eigene Rechnung)** — Aufruf aus `erkundung/steigung-fuenf/`:

```
python3 claudecode-netzkorang-daten.py all
```

Teilaufrufe `check`, `s1`, `s2`, `s3`, `s4`. Zufall nur mit festem Startwert (Stichprobe der Tripel in s2, Variation der C_t). Laufzeit des vollen Aufrufs: 127,6 s laut Skript (`time`: real 2m7.746s, user 2m7.700s, sys 0m0.008s), Python 3.13, numpy 2.5. Davon entfallen 29,8 s auf s2 und 97,0 s auf s3. Die Werte der früheren Teilläufe während der Entwicklung (s1, s2, s3, s4 einzeln) stimmen mit dem Schlusslauf überein.

## Anhang: Rohausgabe

**übernommen (Quelle: eigene Rechnung)** — Vollständige Ausgabe von `python3 claudecode-netzkorang-daten.py all`:

```
=== check
[chk] GF(4): inverses True, associativity True, distributivity True, points of P^2 21 (= q^2+q+1: True)
[chk] GF(8): inverses True, associativity True, distributivity True, points of P^2 73 (= q^2+q+1: True)
[chk] GF(16): inverses True, associativity True, distributivity True, points of P^2 273 (= q^2+q+1: True)
[chk] GF(32): inverses True, associativity True, distributivity True, points of P^2 1057 (= q^2+q+1: True)
[chk] GF(64): inverses True, associativity True, distributivity True, points of P^2 4161 (= q^2+q+1: True)
[chk] GF(128): inverses True, associativity True, distributivity True, points of P^2 16513 (= q^2+q+1: True)
[chk] GF(4) table identical to claudecode-netzkorang.py: True
[chk] GF(16) table identical to claudecode-netzkorang.py: True
[chk] GF(32) table identical to claudecode-netzkorang.py: True
[chk] K24 recomputed: nu = 5 over P^2(F_32), distribution {5: 1051, 7: 4, 8: 1, 9: 1} (previous report: 5, {5: 1051, 7: 4, 8: 1, 9: 1})
[chk] K24: ranks at the seven F_2-points equal over GF(4) ... GF(128): True
[chk] K24: GF(128) rank == F_2 bit rank at the seven F_2-points: True
=== S1: direct sums in separate column groups
[s1] HK4+HK5: m = 9, l = 9, l - m = 0, block equations True, nu = 2 over P^2(F_16) (full scan, 273 points), distribution {2: 270, 3: 1, 4: 2}; nu of the parts [1, 1]
[s1] HK5+S0: m = 11, l = 11, l - m = 0, block equations True, nu = 2 over P^2(F_16) (full scan, 273 points), distribution {2: 253, 3: 17, 4: 3}; nu of the parts [1, 1]
[s1] S0+S1: m = 12, l = 12, l - m = 0, block equations True, nu = 2 over P^2(F_16) (full scan, 273 points), distribution {2: 239, 3: 30, 4: 3, 6: 1}; nu of the parts [1, 1]
[s1] HK4+HK5+S0: m = 15, l = 15, l - m = 0, block equations True, nu = 3 over P^2(F_16) (full scan, 273 points), distribution {3: 253, 4: 17, 5: 1, 6: 2}; nu of the parts [1, 1, 1]
[s1] time 0.2s
=== S2: sub-cores (j core triples deleted)
[s2] HK5 (nu = 1, m = 5, l = 5): j = 1, l' = 4, l' - m = -1, m - l' = 1: nu over P^2(F_16) (full scans) -> number of choices {1: 5}
[s2]    nu = 1: dropped triples (0-based) [(0,), (1,), (2,), (3,), (4,)]
[s2] HK5 (nu = 1, m = 5, l = 5): j = 2, l' = 3, l' - m = -2, m - l' = 2: nu over P^2(F_16) (full scans) -> number of choices {2: 10}
[s2]    nu = 2: dropped triples (0-based) [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
[s2] HK5 (nu = 1, m = 5, l = 5): j = 3, l' = 2, l' - m = -3, m - l' = 3: nu over P^2(F_16) (full scans) -> number of choices {3: 10}
[s2]    nu = 3: dropped triples (0-based) [(0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 2, 3), (0, 2, 4), (0, 3, 4), (1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)]
[s2] S0 (nu = 1, m = 6, l = 6): j = 1, l' = 5, l' - m = -1, m - l' = 1: nu over P^2(F_16) (full scans) -> number of choices {1: 4, 2: 2}
[s2]    nu = 1: dropped triples (0-based) [(2,), (3,), (4,), (5,)]
[s2]    nu = 2: dropped triples (0-based) [(0,), (1,)]
[s2] S0 (nu = 1, m = 6, l = 6): j = 2, l' = 4, l' - m = -2, m - l' = 2: nu over P^2(F_16) (full scans) -> number of choices {2: 14, 3: 1}
[s2]    nu = 2: dropped triples (0-based) [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)]
[s2]    nu = 3: dropped triples (0-based) [(0, 1)]
[s2] S0 (nu = 1, m = 6, l = 6): j = 3, l' = 3, l' - m = -3, m - l' = 3: nu over P^2(F_16) (full scans) -> number of choices {3: 20}
[s2]    nu = 3: dropped triples (0-based) [(0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 1, 5), (0, 2, 3), (0, 2, 4), (0, 2, 5), (0, 3, 4), (0, 3, 5), (0, 4, 5), (1, 2, 3), (1, 2, 4), (1, 2, 5), (1, 3, 4), (1, 3, 5), (1, 4, 5), (2, 3, 4), (2, 3, 5), (2, 4, 5), (3, 4, 5)]
[s2] K24 (nu = 5, m = 24, l = 25): j = 1, l' = 24, l' - m = 0: all; nu over P^2(F_32) (scan stopped at the bound 5 where attained; full scans: 1) -> {5: 24, 6: 1}
[s2]    nu = 6: dropped blocks (1-based as in kern-24 report) [(25,)]
[s2] K24 (nu = 5, m = 24, l = 25): j = 2, l' = 23, l' - m = -1: all; nu over P^2(F_32) (scan stopped at the bound 5 where attained; full scans: 44) -> {5: 256, 6: 44}
[s2]    nu = 6: dropped blocks (1-based as in kern-24 report) [(1, 2), (1, 13), (1, 14), (1, 25), (2, 13), (2, 14), (2, 25), (3, 6), (3, 25), (4, 5), (4, 25), (5, 25), (6, 25), (7, 8), (7, 19), (7, 20), (7, 25), (8, 19), (8, 20), (8, 25), (9, 12), (9, 25), (10, 11), (10, 25), (11, 25), (12, 25), (13, 14), (13, 25), (14, 25), (15, 18), (15, 25), (16, 17), (16, 25), (17, 25), (18, 25), (19, 20), (19, 25), (20, 25), (21, 24), (21, 25), (22, 23), (22, 25), (23, 25), (24, 25)]
[s2] K24 (nu = 5, m = 24, l = 25): j = 3, l' = 22, l' - m = -2: 196 choices (fixed-seed sample of 200 draws plus 5 structured); nu over P^2(F_32) (scan stopped at the bound 5 where attained; full scans: 68) -> {5: 128, 6: 64, 7: 4}
[s2]    nu = 6: dropped blocks (1-based as in kern-24 report) [(1, 2, 3), (1, 7, 8), (1, 7, 13), (1, 7, 25), (1, 8, 20), (1, 9, 14), (1, 12, 25), (1, 16, 17), (1, 22, 23), (2, 4, 5), (2, 11, 13), (2, 12, 25), (2, 13, 18), (2, 15, 25), (3, 4, 13), (3, 6, 9), (3, 6, 19), (3, 10, 11), (3, 13, 14), (3, 22, 23), (4, 5, 18), (4, 7, 20), (4, 10, 25), (4, 22, 23), (5, 6, 25), (5, 8, 25), (5, 19, 20), (6, 21, 24), (7, 10, 19), (7, 13, 14), (7, 15, 20), (7, 17, 19), (7, 19, 22), (7, 19, 23), (8, 13, 25), (8, 15, 20), (8, 18, 20), (9, 11, 19), (9, 18, 25), (10, 11, 22), (10, 11, 24), (10, 15, 18), (11, 12, 19), (11, 14, 25), (11, 16, 17), (12, 13, 14), (12, 18, 25), (13, 17, 18), (14, 16, 18), (14, 16, 25), (14, 17, 25), (15, 17, 25), (15, 18, 21), (15, 19, 25), (15, 20, 25), (16, 17, 19), (16, 17, 23), (16, 19, 25), (16, 24, 25), (17, 21, 25), (18, 22, 23), (19, 24, 25), (20, 21, 23), (21, 22, 25)]
[s2]    nu = 7: dropped blocks (1-based as in kern-24 report) [(1, 2, 25), (1, 13, 25), (1, 14, 25), (7, 8, 20)]
[s2] K24 without block 25 vs K24-4: A equal True, B equal True, C equal False; nu(K24 without block 25) = 6, nu(K24-4) = 4; homogeneous C-solutions of K24-4: dim 4; nu for four other solutions C_t + N_t (random.Random(11)): [4, 4, 4, 4]
[s2] generic right kernel of D(x) (columns t with sum_t a_t C_t x = 0), over F_2(x0, x1, x2):
[s2]   HK5: generic rank 4, dim right kernel 1; columns in the support of the right kernel (dropping keeps the rank; 1-based): [1, 2, 3, 4, 5]
[s2]   S0: generic rank 5, dim right kernel 1; columns in the support of the right kernel (dropping keeps the rank; 1-based): [3, 4, 5, 6]
[s2]   K24: generic rank 19, dim right kernel 6; columns in the support of the right kernel (dropping keeps the rank; 1-based): [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
[s2] HK5 over Q (grid {0..5}^3 decides, minors have degree <= 5): j -> {nu: number of choices} {1: {1: 5}, 2: {2: 10}, 3: {3: 10}}
[s2] table rows (core, m, l', l' - m, nu, number of choices):
[s2]   ('HK5', 5, 4, -1, 1, 5)
[s2]   ('HK5', 5, 3, -2, 2, 10)
[s2]   ('HK5', 5, 2, -3, 3, 10)
[s2]   ('S0', 6, 5, -1, 2, 2)
[s2]   ('S0', 6, 5, -1, 1, 4)
[s2]   ('S0', 6, 4, -2, 3, 1)
[s2]   ('S0', 6, 4, -2, 2, 14)
[s2]   ('S0', 6, 3, -3, 3, 20)
[s2]   ('K24', 24, 24, 0, 5, 24)
[s2]   ('K24', 24, 24, 0, 6, 1)
[s2]   ('K24', 24, 23, -1, 6, 44)
[s2]   ('K24', 24, 23, -1, 5, 256)
[s2]   ('K24', 24, 22, -2, 6, 64)
[s2]   ('K24', 24, 22, -2, 7, 4)
[s2]   ('K24', 24, 22, -2, 5, 128)
[s2] time 29.8s
=== S3: more attached pairs (Fable 3.1/3.2 construction)
[s3] K(4,1) = K24: copies [0, 0, 0, 0], rows [0, 0, 1, 1], V = [['10', '01', '10', '01']]; m = 24, l = 25, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 47, M_u indep mod W0 25 of 25, dim F = 72 (3m = 72), dim X = 47 (3m - l = 47), pair p touches [4] copies; nu = 5 over P^2(F_32) (full scan 1057 points), distribution {5: 1051, 7: 4, 8: 1, 9: 1}; c + (l - m) = 5; time 0.2s
[s3] K(5,1) pair on all 5 copies: copies [0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0], V = [['10', '01', '10', '01', '10']]; m = 30, l = 31, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 58, M_u indep mod W0 31 of 31, dim F = 89 (3m = 90), dim X = 59 (3m - l = 59), pair p touches [5] copies; nu = 6 over P^2(F_32) (full scan 1057 points), distribution {6: 1021, 7: 30, 8: 1, 9: 2, 10: 2, 11: 1}; c + (l - m) = 6; time 0.3s; C not unique: homogeneous solutions of dim 1; nu for four other solutions C_t + N_t (random.Random(7)): [6, 6, 6, 6]
[s3] K(6,1) pair on all 6 copies: copies [0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0], V = [['10', '01', '10', '01', '10', '01']]; m = 36, l = 37, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 69, M_u indep mod W0 37 of 37, dim F = 106 (3m = 108), dim X = 71 (3m - l = 71), pair p touches [6] copies; nu = 7 over P^2(F_64) (full scan 4161 points), distribution {7: 4093, 9: 63, 11: 2, 12: 1, 13: 2}; c + (l - m) = 7; time 1.4s; C not unique: homogeneous solutions of dim 2; nu for four other solutions C_t + N_t (random.Random(7)): [7, 7, 7, 7]
[s3] K(7,1) pair on all 7 copies: copies [0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1], V = [['10', '01', '10', '01', '10', '01', '10']]; m = 42, l = 43, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 80, M_u indep mod W0 43 of 43, dim F = 123 (3m = 126), dim X = 83 (3m - l = 83), pair p touches [7] copies; nu = 8 over P^2(F_64) (full scan 4161 points), distribution {8: 4031, 9: 62, 10: 62, 12: 1, 13: 2, 14: 2, 15: 1}; c + (l - m) = 8; time 1.7s; C not unique: homogeneous solutions of dim 3; nu for four other solutions C_t + N_t (random.Random(7)): [8, 8, 8, 8]
[s3] K(8,1) pair on all 8 copies: copies [0, 0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01']]; m = 48, l = 49, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 91, M_u indep mod W0 49 of 49, dim F = 140 (3m = 144), dim X = 95 (3m - l = 95), pair p touches [8] copies; nu = 9 over P^2(F_64) (full scan 4161 points), distribution {9: 4031, 11: 124, 15: 4, 16: 1, 17: 1}; c + (l - m) = 9; time 2.0s; C not unique: homogeneous solutions of dim 4; nu for four other solutions C_t + N_t (random.Random(7)): [9, 9, 9, 9]
[s3] K24 + S0 (pair on 4 of 5 copies): copies [0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0], V = [['10', '01', '10', '01', '00']]; m = 30, l = 31, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 58, M_u indep mod W0 31 of 31, dim F = 89 (3m = 90), dim X = 59 (3m - l = 59), pair p touches [4] copies; nu = 6 over P^2(F_32) (full scan 1057 points), distribution {6: 1021, 7: 30, 8: 1, 9: 2, 10: 2, 11: 1}; c + (l - m) = 6; time 0.3s; C not unique: homogeneous solutions of dim 1; nu for four other solutions C_t + N_t (random.Random(7)): [6, 6, 6, 6]
[s3] K(4,1) copies S0,S1,S2,S3: copies [0, 1, 2, 3], rows [0, 0, 1, 1], V = [['10', '01', '10', '01']]; m = 24, l = 25, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 47, M_u indep mod W0 25 of 25, dim F = 72 (3m = 72), dim X = 47 (3m - l = 47), pair p touches [4] copies; nu = 4 over P^2(F_32) (full scan 1057 points), distribution {4: 961, 5: 90, 7: 4, 8: 1, 9: 1}; c + (l - m) = 5; time 0.3s
[s3] two pairs over the same 4 copies: copies [0, 0, 0, 0], rows [0, 0, 1, 1], V = [['10', '01', '10', '01'], ['01', '10', '01', '10']]; m = 24, l = 26, map injective (T + F direct): False / False, C solvable: False; exact: False
[s3] K(8,2) disjoint = K24 + K24: copies [0, 0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '00', '00', '00', '00'], ['00', '00', '00', '00', '10', '01', '10', '01']]; m = 48, l = 50, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 94, M_u indep mod W0 50 of 50, dim F = 144 (3m = 144), dim X = 94 (3m - l = 94), pair p touches [4, 4] copies; nu = 10 over P^2(F_64) (full scan 4161 points), distribution {10: 4155, 14: 4, 16: 1, 18: 1}; c + (l - m) = 10; time 2.0s
[s3] K(8,2) pair 1 on 8, pair 2 on 4: copies [0, 0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01'], ['00', '00', '00', '00', '10', '01', '10', '01']]; m = 48, l = 50, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 94, M_u indep mod W0 50 of 50, dim F = 144 (3m = 144), dim X = 94 (3m - l = 94), pair p touches [8, 4] copies; nu = 10 over P^2(F_64) (full scan 4161 points), distribution {10: 4155, 14: 4, 16: 1, 18: 1}; c + (l - m) = 10; time 2.0s
[s3] K(8,2) both pairs on all 8: copies [0, 0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01'], ['10', '10', '10', '10', '01', '11', '01', '11']]; m = 48, l = 50, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 94, M_u indep mod W0 50 of 50, dim F = 144 (3m = 144), dim X = 94 (3m - l = 94), pair p touches [8, 8] copies; nu = 10 over P^2(F_64) (full scan 4161 points), distribution {10: 4155, 14: 4, 16: 1, 18: 1}; c + (l - m) = 10; time 2.0s
[s3] K(12,3) all pairs on all 12: copies [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01', '10', '01', '10', '01'], ['10', '10', '10', '10', '10', '10', '10', '10', '01', '11', '01', '11'], ['10', '10', '10', '10', '01', '11', '01', '11', '10', '10', '10', '10']]; m = 72, l = 75, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 141, M_u indep mod W0 75 of 75, dim F = 216 (3m = 216), dim X = 141 (3m - l = 141), pair p touches [12, 12, 12] copies; nu = 15 over P^2(F_128) (full scan 16513 points), distribution {15: 16507, 21: 4, 24: 1, 27: 1}; c + (l - m) = 15; time 12.8s
[s3] K(9,2) both pairs on all 9: copies [0, 0, 0, 0, 0, 0, 0, 0, 0], rows [0, 0, 1, 1, 0, 0, 1, 1, 0], V = [['10', '01', '10', '01', '10', '01', '10', '01', '10'], ['10', '10', '10', '10', '10', '01', '01', '11', '11']]; m = 54, l = 56, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 105, M_u indep mod W0 56 of 56, dim F = 161 (3m = 162), dim X = 106 (3m - l = 106), pair p touches [9, 9] copies; nu = 11 over P^2(F_64) (full scan 4161 points), distribution {11: 4093, 12: 62, 15: 1, 16: 2, 17: 1, 18: 1, 20: 1}; c + (l - m) = 11; time 2.3s; C not unique: homogeneous solutions of dim 1; nu for four other solutions C_t + N_t (random.Random(7)): [11, 11, 11, 11]
[s3] K(4,1) copies S3: copies [3, 3, 3, 3], rows [0, 0, 1, 1], V = [['10', '01', '10', '01']]; m = 24, l = 25, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 47, M_u indep mod W0 25 of 25, dim F = 72 (3m = 72), dim X = 47 (3m - l = 47), pair p touches [4] copies; nu = 4 over P^2(F_32) (full scan 1057 points), distribution {4: 991, 5: 60, 6: 2, 7: 2, 8: 1, 9: 1}; c + (l - m) = 5; time 0.3s
[s3] K(8,1) copies S3, pair on all 8: copies [3, 3, 3, 3, 3, 3, 3, 3], rows [0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01']]; m = 48, l = 49, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique False, dim W0 = 91, M_u indep mod W0 49 of 49, dim F = 140 (3m = 144), dim X = 95 (3m - l = 95), pair p touches [8] copies; nu = 8 over P^2(F_64) (full scan 4161 points), distribution {8: 3907, 9: 124, 10: 124, 12: 2, 15: 2, 17: 1, 20: 1}; c + (l - m) = 9; time 2.1s; C not unique: homogeneous solutions of dim 4; nu for four other solutions C_t + N_t (random.Random(7)): [8, 8, 8, 8]
[s3] K(8,2) copies S3, both pairs on all 8: copies [3, 3, 3, 3, 3, 3, 3, 3], rows [0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01'], ['10', '10', '10', '10', '01', '11', '01', '11']]; m = 48, l = 50, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 94, M_u indep mod W0 50 of 50, dim F = 144 (3m = 144), dim X = 94 (3m - l = 94), pair p touches [8, 8] copies; nu = 8 over P^2(F_64) (full scan 4161 points), distribution {8: 4031, 10: 124, 12: 2, 14: 2, 16: 1, 18: 1}; c + (l - m) = 10; time 2.2s
[s3] K(12,3) copies S3, all pairs on all 12: copies [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3], rows [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1], V = [['10', '01', '10', '01', '10', '01', '10', '01', '10', '01', '10', '01'], ['10', '10', '10', '10', '10', '10', '10', '10', '01', '11', '01', '11'], ['10', '10', '10', '10', '01', '11', '01', '11', '10', '10', '10', '10']]; m = 72, l = 75, map injective (T + F direct): True / True, C solvable: True; block equations True, C unique True, dim W0 = 141, M_u indep mod W0 75 of 75, dim F = 216 (3m = 216), dim X = 141 (3m - l = 141), pair p touches [12, 12, 12] copies; nu = 12 over P^2(F_128) (full scan 16513 points), distribution {12: 16255, 15: 252, 18: 2, 21: 2, 24: 1, 27: 1}; c + (l - m) = 15; time 14.9s
[s3] K24 built by K24.build from each of the thirty six-cores: nu -> cores {5: [0, 1, 2, 4, 8, 10, 18, 21, 23, 24, 27, 29], 4: [3, 5, 6, 7, 9, 11, 12, 13, 14, 15, 16, 17, 19, 20, 22, 25, 26, 28]}
[s3]   nu = 4: (k0, rho) of the core -> cores {(1, (0, 0, 1)): [3, 5, 6, 7, 9, 11, 12, 13, 14, 15, 16, 17, 19, 22, 25, 28], (0, (0, 0, 1)): [20, 26]}
[s3]   nu = 5: (k0, rho) of the core -> cores {(1, (0, 0, 1)): [0, 1, 2, 4, 21, 23, 27, 29], (0, (0, 0, 1)): [8, 10, 18, 24]}
[s3] table rows (name, m, l, l - m, copies c, nu):
[s3]   ('K(4,1) = K24', 24, 25, 1, 4, 5)
[s3]   ('K(5,1) pair on all 5 copies', 30, 31, 1, 5, 6)
[s3]   ('K(6,1) pair on all 6 copies', 36, 37, 1, 6, 7)
[s3]   ('K(7,1) pair on all 7 copies', 42, 43, 1, 7, 8)
[s3]   ('K(8,1) pair on all 8 copies', 48, 49, 1, 8, 9)
[s3]   ('K24 + S0 (pair on 4 of 5 copies)', 30, 31, 1, 5, 6)
[s3]   ('K(4,1) copies S0,S1,S2,S3', 24, 25, 1, 4, 4)
[s3]   ('K(8,2) disjoint = K24 + K24', 48, 50, 2, 8, 10)
[s3]   ('K(8,2) pair 1 on 8, pair 2 on 4', 48, 50, 2, 8, 10)
[s3]   ('K(8,2) both pairs on all 8', 48, 50, 2, 8, 10)
[s3]   ('K(12,3) all pairs on all 12', 72, 75, 3, 12, 15)
[s3]   ('K(9,2) both pairs on all 9', 54, 56, 2, 9, 11)
[s3]   ('K(4,1) copies S3', 24, 25, 1, 4, 4)
[s3]   ('K(8,1) copies S3, pair on all 8', 48, 49, 1, 8, 8)
[s3]   ('K(8,2) copies S3, both pairs on all 8', 48, 50, 2, 8, 8)
[s3]   ('K(12,3) copies S3, all pairs on all 12', 72, 75, 3, 12, 12)
[s3] time 97.0s
=== S4: polynomial left kernel vector b(x) at l = m
[s4] HK4 over F_2: (degree e, dim of solutions of degree e) [(0, 0), (1, 0), (2, 1)]; smallest e = 2
[s4]   HK4 b^(1)(x) = (x0^2 + x0*x1; x0*x1 + x0*x2 + x1^2 + x1*x2; x1*x2 + x2^2; x0*x2)  [recheck b^T C_t x == 0: True]
[s4]   HK4: b^(1)(x) != 0 at 271 of 273 points of P^2(F_16)
[s4] HK5 over F_2: (degree e, dim of solutions of degree e) [(0, 0), (1, 0), (2, 0), (3, 1)]; smallest e = 3
[s4]   HK5 b^(1)(x) = (x0^3 + x0^2*x2 + x0*x1^2 + x0*x1*x2; x0^2*x1 + x0^2*x2 + x0*x1*x2 + x0*x2^2 + x1^3 + x1*x2^2; x0*x1*x2 + x0*x2^2 + x1^2*x2 + x2^3; x0*x1*x2 + x0*x2^2; x0^2*x2 + x0*x1*x2)  [recheck b^T C_t x == 0: True]
[s4]   HK5: b^(1)(x) != 0 at 270 of 273 points of P^2(F_16)
[s4] S0 over F_2: (degree e, dim of solutions of degree e) [(0, 0), (1, 0), (2, 0), (3, 1)]; smallest e = 3
[s4]   S0 b^(1)(x) = (x0^3 + x0^2*x1 + x0^2*x2 + x0*x1*x2; x0^2*x1 + x0*x1^2; x0^2*x2 + x0*x2^2; x0*x1*x2 + x1*x2^2; x0*x1*x2 + x1^2*x2; x0*x1*x2)  [recheck b^T C_t x == 0: True]
[s4]   S0: b^(1)(x) != 0 at 269 of 273 points of P^2(F_16)
[s4] over F_2: (smallest e, dim at e) -> cores:
[s4]   (2, 1): 1 cores: ['HK4']
[s4]   (3, 1): 31 cores: ['HK5', 'S0', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'S11', 'S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S18', 'S19', 'S20', 'S21', 'S22', 'S23', 'S24', 'S25', 'S26', 'S27', 'S28', 'S29']
[s4] HK4 over Q: (degree e, dim of solutions of degree e) [(0, 0), (1, 0), (2, 1)]; smallest e = 2
[s4]   HK4 b^(1)(x) over Q = (x0^2 - x0*x1; -x0*x1 + x0*x2 + x1^2 - x1*x2; x1*x2 - x2^2; x0*x2)  [recheck b^T C_t x == 0: True]; reduction mod 2 nonzero: True
[s4] HK5 over Q: (degree e, dim of solutions of degree e) [(0, 0), (1, 0), (2, 0), (3, 1)]; smallest e = 3
[s4]   HK5 b^(1)(x) over Q = (-x0^3 + 2*x0^2*x1 - x0^2*x2 - x0*x1^2 + x0*x1*x2; x0^2*x1 - x0^2*x2 - 2*x0*x1^2 + 3*x0*x1*x2 - x0*x2^2 + x1^3 - 2*x1^2*x2 + x1*x2^2; -x0*x1*x2 + x0*x2^2 + x1^2*x2 - 2*x1*x2^2 + x2^3; x0*x1*x2 - x0*x2^2; -x0^2*x2 + x0*x1*x2)  [recheck b^T C_t x == 0: True]; reduction mod 2 nonzero: True
[s4] time 0.1s
runtime 127.6s

real	2m7.746s
user	2m7.700s
sys	0m0.008s
```
