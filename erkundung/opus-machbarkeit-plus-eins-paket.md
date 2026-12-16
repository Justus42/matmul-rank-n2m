Außerhalb der Stufen, ungeprüft, kein Status.

# Machbarkeit des erweiterten Plus-eins-Pakets in Lean (Schätzung, ohne Lean-Beweis)

Auftrag: `erkundung/auftrag-opus-machbarkeit-plus-eins-paket.md`.

## 0. Lesestand und Vorgehen

- **Lesestand:** `78c8a48f477da747e40b572bb0596b96b91c8b77` („Vorbereitung erweitertes Plus-eins-Paket: Entwurf Stufe 17, Auftraege Fable und Opus“). Das ist der erste Commit mit der Auftragsdatei. Auf `main` kam er mit dem Merge `5cb3f8d` (#1387). Gelesen wurde auf `5cb3f8d`.
- **Außerhalb von `main` gelesen:**
  - der offene Pull Request #1384, Zweig `claude/stapleton-e5`, mit E5 (`PlusOneLast.lean`);
  - der Actions-Lauf 49849472239 zu diesem Zweig.

  Beides liegt nicht auf `main`. Die Zahlen zu E5 unten stammen von dort.
- **Gelesen:**
  - der Entwurf `erkundung/stufe17-protokollentwurf.md`;
  - `erkundung/format-npm/lean/paket-stapleton/` mit `bericht.md` (§E4.6) und den Lean-Dateien; daraus `PlusOneSlice`, `PlusOneBarrier`, `PlusOneDual`, `PlusOneExclusion`, `PlusOneFrame` und `PlusOneQuadric`, soweit für die Schätzung nötig;
  - `erkundung/n2n/lean/paket-n4/`, vor allem `N4Short`, `N4Relation.delta_one_false`, `N4Large` und `N4Small`;
  - `erkundung/n2n/lean/paket-425-obergrenze/` (`Upper425Solution.lean`, `bericht.md`, `check.txt`) und der Endsatz in `paket-425/C425End.lean`;
  - `lean/MatMulRank/Solution.lean` (`tensorRank_eq_yangBounds`) und `lean/YangBounds/Basic.lean`;
  - aus `erkundung/format-npm/`: `chatgpt-stapleton-plus-zwei.md` (S2), `antigravity-stapleton-potential.md` §2.1 und `opus-gegenlesung-stapleton-kdg.md`;
  - aus `erkundung/n2n/`: `opus-beweisfassung-4m-geruest.md` (Lesebedarf L1–L16), `chatgpt-familie-4m-einheitlich.md`, `antigravity-rest-525.md` §4 und `opus-gegenlesung-525-rest.md`.
- **Nicht gelesen:**
  - der übrige Prosa-Korpus zu ⟨4,2,m⟩ ab m = 8, etwa 129 000 Wörter; nur Gerüst und Familie wurden gelesen;
  - die Literaturquellen selbst (Mirandola–Zémor, Peng–Wu und andere), nur ihre Wiedergabe in den Repo-Texten.
- **Mathlib:** flacher Klon des angehefteten Stands `fc4f59e…`, mit grep durchsucht. Es wurde keine Lean-Probe gebaut. Die Aussagen zu Mathlib unten beruhen auf Namenssuche und Lesen der Dateiköpfe. Was nicht gefunden wurde, kann unter anderem Namen vorhanden sein.
- **Profilrechnung:** kleine Python-Aufzählung im Scratchpad, nicht im Repo. Sie zählt die Profile der Stapleton-Größen zu ⟨4,4,5⟩, r = 43, unter wechselnden Filtern (§2.3). Laufzeit wenige Sekunden.
- **Verbrauch:** keine Fremdmodelle, keine Subagenten, kein Rechenblock über eine Minute.

Alle Zahlen zu Zeilen und Läufen sind Schätzungen. Sie gehen von den bisherigen Paketen aus: etwa 300–600 Zeilen pro Lauf bei bekanntem Weg. Ein „Lauf“ ist ein Arbeitsauftrag, der mit grünem Actions-Bau endet.

## 1. Kern

### 1.1 Stapleton + 1: E5 und E6

Die Schätzung in `paket-stapleton/bericht.md` §E4.6 lautete:
- E5: 700–1300 Zeilen, 1–2 Läufe;
- E6: 200–450 Zeilen, unter einem Lauf;
- zusammen 900–1750 Zeilen in 2–3 Läufen.

**Korrektur.** E5 liegt als Pull Request #1384 vor, aber noch nicht auf `main`.
- `PlusOneLast.lean` hat 555 Zeilen. Davon sind etwa 250 aus `paket-n4` übernommen.
- Der Actions-Lauf 49849472239 ist grün: Sorry-Zähler 0, 877 Sätze, keine Nichtstandard-Axiome.
- E5 kostete also einen Lauf und lag unter der unteren Schätzgrenze.

Die meisten verwendeten Bausteine sind allgemein in d und a formuliert:
- `quotient_ranks`, `exists_maxRank_completion`, `retMap`, `Gmap`, `coupling` und `iSup_range_Gmap_eq_top`;
- dazu `gen_last_exclusion` und `gen_exclusion`, jeweils mit d ≥ 3, a ≥ 2 und e + 1 ≤ d ⇒ False;
- `fourteen` und `last_exclusion` sind dagegen für (n, p) = (4, 3) formuliert.

Das ist für §2 wichtig.

**E6** ist die Endmontage zu `stapleton_plus_one_all`.
- Schätzung: 200–400 Zeilen in einem Lauf, Risiko niedrig.
- Unsicher ist nur die Behandlung von Längen unter (n+p)m: entweder Auffüllen mit Gliedern α ≠ 0, β = 0, oder vorab `removeZeroAlpha`.
- Beides ist reine Buchhaltung, neue Mathematik braucht es nicht. Mathlib fehlt nichts.

**Die Schätzung in §E4.6 wird damit nach unten korrigiert:** E5 und E6 zusammen etwa 750–950 Zeilen in 2 Läufen, davon einer schon erledigt.

### 1.2 Schärfe: ⟨4,2,4⟩ = 26 und ⟨4,2,5⟩ = 32

- **⟨4,2,4⟩ = 26** steht im Hauptbaum als `rank_four_two_four_eq_26` in `lean/MatMulRank/Solution.lean` (B-034, geprüft). Hier ist nichts zu tun außer dem Verweis in der Aussagen-Datei.
- **⟨4,2,5⟩ = 32:** `paket-425-obergrenze/Upper425Solution.lean` enthält `MatMulRank.rank_four_two_five_le_32` und `MatMulRank.rank_four_two_five_eq_32`, Letzteres mit Hypothese `(2 : K) ≠ 0`.
  - Die Untergrenze kommt aus `YangBounds.C425.n425_rank_ge_final` (`paket-425/C425End.lean`).
  - Die Obergrenze kommt aus `Upper4x2x5.lean`: 253 Zeilen, `decide +kernel`, AlphaEvolve-Daten. Die Lizenzzeile steht in `lit/LIZENZEN.md`, Zeile 12.

**Passen die Definitionen zusammen? Ja.** Die Brücke ist der Hauptbaum-Satz `MatMulRank.tensorRank_eq_yangBounds` in `lean/MatMulRank/Solution.lean`.
- Er setzt `tensorRank` (sInf) mit `YangBounds.tensorRank` (Nat.find) gleich, für alle K, n, l und m.
- `rank_four_two_five_eq_32` benutzt genau diese Brücke: Die Untergrenze geht über `tensorRank_eq_yangBounds` und `le_tensorRank_iff` auf die `MatMulRank`-Seite, die Obergrenze über `tensorRank_le`.
- Der Definitionsblock in `PlusOneStatements.lean` und in `paket-buendel/BundleStatements.lean` ist zeilengleich mit dem in `lean/MatMulRank/Definitions.lean`. Verglichen wurde der Text zwischen den Markierungen BEGIN/END SHARED DEFINITIONS.

Zwei Punkte für die Portierung:

1. `Upper425Solution.lean` liegt als Modul unter `YangBounds`, deklariert aber im Namensraum `MatMulRank` und importiert `MatMulRank.Solution`. Bei der zeichengleichen Portierung ist das eine Frage des Ablageorts. Am einfachsten wird die Datei als Modul neben die Lösungsdatei gestellt. Eine Änderung am Inhalt braucht es nicht.
2. **Die Schärfe trägt die Last von `paket-425`.** Das sind 19 Dateien mit etwa 10 000 Zeilen, nach dem Bauvermerk ungeprüft. Sie kommen ohnehin über Yang + 1 in die Stufe, siehe Ausgangslage im Entwurf. Für die Schärfe kommt nur die Obergrenze hinzu, 253 + etwa 60 Zeilen.

**Aufwand:** Portierung, 0–100 neue Zeilen, kein eigener Lauf. Risiko niedrig, abgesehen von der Prüfung von `paket-425`, die die Stufe sowieso leisten muss.

## 2. Stapleton + 2

### 2.1 Was die Ungleichungen in Lean brauchen

In der Notation von S1 und S2 gilt d = n − 1, a = p − 1, r = (n+p)m + e, b = am. Die weiteren Größen sind ρ, δ, k, s, l, h, j = m + w, q, u, σ_w und Δ.

| Ungleichung | Mathematischer Kern | Schon in Lean | Fehlt |
|---|---|---|---|
| (1), (2), (4), (6), (8), (10), (12), l ≤ m + e | lineare Algebra über K | `PlusOneSlice`, `PlusOneBarrier`, `PlusOneDual` (`master_inequality`, `AJ_le_ker`, `finrank_ker_W`), `PlusOneExclusion.star_budget` | nichts |
| Q-out: s > 0 ⇒ k + l ≥ d(d+3)/2 | gewichtete Quadrik-Injektivität und Koordinatenkürzung | `PlusOneQuadric.quadric_injective`, Vorlage `N4Short.quad_short`, `multi_kernel_bound` | Übertragung, 250–400 Zeilen |
| (7) aus S1 | gemeinsame Nullstelle gemischter Formen über K̄ (trilineare Fassung des Segre-Dimensionssatzes) | nichts | Segre-Dimensionssatz |
| (DG) | Kodimension determinantieller Orte, Inzidenzvarietät, projektiver Dimensionssatz über K̄ (S2) | nichts | Dimension determinantieller Varietäten und Segre-Dimensionssatz |
| (KD) | Lemma 2.7 von Mirandola–Zémor (disjunkte Idempotente) und eine bilineare Inzidenz über K̄ | nichts | Lemma 2.7, etwa 150–300 Zeilen; bilinearer Segre-Satz |
| (K-DG) | (KD) und Kneser linear (Mirandola–Zémor Satz 3.3) | nichts | Satz 3.3 und alles von (KD) |

**Der gemeinsame Engpass ist nicht Kneser, sondern der Segre- bzw. projektive Dimensionssatz.** (7), (DG), (KD) und (K-DG) brauchen alle eine gemeinsame nichttriviale Nullstelle über dem algebraischen Abschluss. Die bilineare Fassung lautet:

> c Bilinearformen auf V × W mit c ≤ dim V + dim W − 2 haben über einem algebraisch abgeschlossenen Körper eine gemeinsame Nullstelle (x, y) mit x ≠ 0 und y ≠ 0.

Über nicht abgeschlossenen Körpern ist das falsch. Einen elementaren Beweis, etwa durch Induktion mit linearer Algebra, habe ich nicht gefunden. Jeder mir bekannte Weg geht über Dimensionstheorie.

### 2.2 Mathlib-Lage

**Vorhanden am angehefteten Stand:**
- Krulls Höhensatz: `Ideal.height_le_spanFinrank`, `height_le_ringKrullDim_quotient_add_spanFinrank`, `ringKrullDim_le_ringKrullDim_quotient_add_card`.
- `ringKrullDim (MvPolynomial ι R) = ringKrullDim R + Nat.card ι` (`RingTheory/KrullDimension/Polynomial.lean`).
- Noether-Normalisierung: `RingTheory/NoetherNormalization.lean`, `exists_finite_inj_algHom_of_fg`.
- Nullstellensatz: `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`.
- Cauchy–Davenport (`Combinatorics/Additive/CauchyDavenport.lean`) und die Dyson-e-Transformation (`ETransform.lean`).
- Produkte von Untermoduln: `Submodule.span_mul_span`, `Submodule.mul_def`.
- `RingTheory/Grassmannian.lean`.

**Nicht gefunden:**
- der Satz von Kneser, weder für Gruppen noch linear; es gibt nur einen Literaturverweis in `VerySmallDoubling.lean`;
- ein projektiver oder multiprojektiver Dimensionssatz;
- dim = Transzendenzgrad;
- die Invarianz der Krull-Dimension unter ganzen Erweiterungen als fertiges Lemma;
- jede Kurven- oder Flächentheorie: Geschlecht, Riemann–Roch, Hilbert-Polynom, Flächen minimalen Grades.

**Skizze für den bilinearen Segre-Satz aus diesen Bausteinen:**
1. Man nimmt den Segre-Teilring S = K̄[x_i y_j] ⊂ K̄[x, y]. Er ist endlich erzeugt und noethersch.
2. Eine explizite Primidealkette gibt ht(m_S) ≥ n₁ + n₂ − 1.
3. Das Ideal I der c Formen erfüllt c ≤ n₁ + n₂ − 2. Nach Krull gibt es dann ein Primideal P ⊇ I mit P ⊊ m_S. Mathlib hat dafür eine passende Fassung, etwa `height_le_height_add_spanFinrank_of_le`.
4. Jacobson-Eigenschaft und Nullstellensatz liefern ein maximales Ideal M ⊇ P mit M ≠ m_S.
5. Die Punkte von S sind Matrizen z = x yᵀ vom Rang ≤ 1. M ≠ m_S gibt z ≠ 0, also x ≠ 0 und y ≠ 0.

Schritt 5 braucht, dass Spec von S genau die Rang-≤1-Matrizen sind, also die 2×2-Minoren als Erzeuger des Kerns. Das ist für sich eine Arbeit von mehreren hundert Zeilen. Die trilineare Fassung für (7) geht genauso, mit mehr Buchhaltung. (DG) braucht zusätzlich die Kodimension determinantieller Orte. Ich rate davon ab.

**Schätzung Segre-Bibliothek, bilinear und trilinear:** 1500–3000 Zeilen in 3–6 Läufen, Risiko hoch.
- Für jeden einzelnen Schritt gibt es Bausteine.
- Das Risiko liegt im Zusammensetzen: Höhe gegen Dimension, Teilring gegen Polynomring, Gradierung. Erfahrungswerte aus dem Repo gibt es dafür nicht.

**Schätzung Kneser linear (Satz 3.3):** 800–1500 Zeilen in 2–4 Läufen, Risiko mittel bis hoch.
- Der Satz umfasst etwa zwei Seiten.
- Er braucht die e-Transformation für Untermoduln, eine Endlichkeitsaussage über Teilalgebren und für endliche Körper den Übergang über K(t).
- Die Gruppenfassung der e-Transformation liegt in Mathlib, die lineare nicht.
- Ein Baustein des linearen Kneser ist nicht vorhanden. Vorhanden ist nur das Werkzeug, aus dem man ihn bauen würde: Untermodul-Produkte, Cauchy–Davenport, `ETransform`.

### 2.3 R(⟨4,4,5⟩) ≥ 44: kürzester Weg

Die Profilaufzählung für d = a = 3, m = 5, e = 3 (r = 43) reproduziert die Zahlen der Opus-Gegenlesung:
- 15 Profile ohne Kneser;
- 2 Profile mit (KD);
- 1 Profil mit allen Filtern.

Aufgeschlüsselt:

| Filter | Profile übrig | davon außerhalb der Form von `delta_one_false` (ρ = 3, δ = 1, k = 5, h ≤ l + 3) |
|---|---:|---:|
| nur in Lean Verfügbares, ohne Q-out | 80 | 67 |
| + (7) | 17 | 10 |
| + (7) + (DG) | 15 | 8 |
| nur (KD) | 17 | 10 |
| **(7) + (KD)** (mit Q-out) | **2** | **0** |
| (7) + (KD), ohne Q-out | 3 | 1 (h = 7 > l + 3) |
| (7) + (DG) + (K-DG) | 1 | 0 |
| nur (K-DG) | 9 | 3 |

Die zwei Profile nach (7) + (KD) sind (ρ, δ, k, l, h, j, s) = (3,1,5,5,8,5,10) und (3,1,5,7,9,6,10). Lässt man l ≤ m + e weg, kippt das Ergebnis. Diese Schranke ist aber in Lean vorhanden: `AJ_le_ker`, `finrank_ker_W`, `finrank_P`.

**Folgerung.** ⟨4,4,5⟩ ≥ 44 braucht Kneser Satz 3.3 nicht.
- (7), (KD) bei Δ = 0 und Q-out lassen nur zwei Profile übrig.
- Beide haben ρ = 3, δ = 1, k = 5 = 2d − 1, s = 10 und h ≤ l + 3.
- Wegen s + 2d = am + 1 greifen `kernel_equality` und die Rückkehr-Spannung.
- Beide Profile fallen damit unter `N4Relation.delta_one_false`. Das ist das abstrakte Büschelargument aus S1 §7, allgemein in a.
- E5 hat diese Maschine schon angeschlossen: allgemein in a über `gen_last_exclusion` und `gen_exclusion`, für (n, p) = (4, 3) über `fourteen` und `last_exclusion`.

Die Opus-Gegenlesung kam zu einem anderen Schluss („Der Satz braucht also Theorem 3.3“). Sie zählte das Profil u = 0, δ = 1, q = 2, l = 5, k = 5, w = 0, σ_w = 1 als offen. Nach meiner Rechnung fällt dieses Profil unter `delta_one_false`. Das ist ungeprüft und vor einem Lean-Lauf von einem zweiten Leser nachzurechnen. Der Weg ohne Kneser hängt daran.

Meine Rechnung prüft nur die Profilgrößen. Die Nebenbedingungen von `delta_one_false` habe ich für a = 3 nicht im Einzelnen nachgerechnet: `kerD f = ⊥`, `sCore f = 1`, 5 ≤ finrank ⨆ range G und die Maximalrang-Hypothese über einem unendlichen Körper. In E5 liefert sie `fourteen`, und zwar nur für (n, p) = (4, 3), also a = 2. Für a = 3 ist das Gegenstück neu (Schritt 4 unten).

**Was es dafür braucht:**
1. die Segre-Bibliothek aus §2.2, bilinear für (KD) und trilinear für (7): 1500–3000 Zeilen;
2. Lemma 2.7 und die Block- bzw. Rang-eins-Struktur für (KD): 450–800 Zeilen;
3. Q-out: 250–400 Zeilen;
4. ein `fourteen`-Gegenstück für (d, a) = (3, 3), m = 5, und den Anschluss an `delta_one_false`: 200–400 Zeilen;
5. die Profil-Fallunterscheidung als Lean-Buchhaltung mit `omega`/`decide` über endlich viele Profile: 200–500 Zeilen.

**Zusammen etwa 2600–5100 Zeilen in 6–10 Läufen**, davon mehr als die Hälfte in Schritt 1. Ohne Schritt 1 gibt es keinen Weg.
- Eine elementare Fassung mit Δ = 1 hilft nicht: Der Engpass ist die Inzidenz, nicht Kneser.
- (KD) bei Δ = 0 ist bis auf die Inzidenz elementar, nämlich Lagrange.

### 2.4 (DG) und (KD) allgemein auf `paket-stapleton`

- **(KD) allgemein:** Schritte 1 und 2 aus §2.3, also etwa 2000–3800 Zeilen. Danach stehen die Größen aus `paket-stapleton` direkt zur Verfügung.
- **(DG):** zusätzlich die Dimensionstheorie determinantieller Varietäten, nach meiner Schätzung noch einmal 1500–3000 Zeilen, Risiko sehr hoch. Für ⟨4,4,5⟩ ist (DG) entbehrlich, wie die Tabelle zeigt.
- **(K-DG):** (KD) plus Kneser, also etwa 3000–5000 Zeilen. Es lohnt sich nur, wenn Bereiche mit Δ ≥ 1 in den Eintrag sollen.

**Stapleton + 2 in Bereichen** setzt zusätzlich eine Bereichsrechnung wie in S2 §4 voraus (Familien, Rand-Profil): etwa 500–1500 Zeilen je Familie. Das ist in 1–3 Wochen nicht realistisch. Realistisch wäre höchstens der Unterbau, also die Segre-Bibliothek, und vielleicht ⟨4,4,5⟩ ≥ 44 am Ende des Zeitraums. Ich halte auch das für unwahrscheinlich.

## 3. ⟨4,2,m⟩ ≥ 6m + 3 ab m = 8

Ich schätze grob nach dem Gerüst `opus-beweisfassung-4m-geruest.md`, nach seinem Lesebedarf L1–L16 und nach `chatgpt-familie-4m-einheitlich.md`.

**Was auf `paket-n4` aufbaut:**
- Stern S_t, MP-/Linienbüschel, B+, C+ und Mehrfachkern (`multi_kernel_bound`) aus (ZB);
- die Kürzungen aus `N4Short`;
- `delta_one_false`;
- die Rahmenlemmas A1–A9 und B1–B5, soweit sie Größen aus `N4Large` umformulieren.

Ich schätze diesen Anteil auf ein Viertel bis ein Drittel des Bedarfs.

**Was neu ist:**
- **Kneser linear** wird zweimal gebraucht: in C4 (BLOCK) und in D1 (Leiterkette, K7). Ohne Kneser bleibt C4 offen. Kosten wie in §2.2.
- **Die Hüllenrückkehr (RH) über k(z) mit k algebraisch abgeschlossen:** Wurzeln von Büscheln, Partialbrüche, keine endlichen Pole (RP).
  - Mathlib hat rationale Funktionen und Partialbrüche nur in Ansätzen.
  - Dazu kommt der algebraische Abschluss mit Basiswechsel der ganzen Konfiguration.
  - Geschätzt 1500–3000 Zeilen, Risiko hoch.
- **Die Dualbilanz G15/(SB), Δ + η₁ + η₂ = υ:** analog zur Stapleton-Dualinklusion, 400–800 Zeilen, Risiko mittel.
- **PZ+, ENV/Lemma 2 und FAM:** je einige hundert Zeilen.
- **Die Fallarbeit für m = 8 bis 15:** Die Tabellen des Gerüsts haben je m eigene Ketten, bei m = 10 G1–G22. G22 benutzt Peng–Wu und Kneser. Peng–Wu lässt sich nach dem Gerüst über S1 und B5 vermeiden.
  - Geschätzt 500–1500 Zeilen je m.
  - Die kleinen m sind die schwierigsten.

**Grobe Summe:**

| Teil | Zeilen |
|---|---|
| Familie m ≥ 16 allein | 5000–9000, plus Kneser (800–1500) |
| m = 8 bis 15 zusätzlich | 4000–12 000 |

Das ist nicht in 1–3 Wochen zu schaffen. Hinzu kommt der Prosa-Stand: Der Korpus hat etwa 129 000 Wörter, und nach dem Gerüst sind noch Lesebedarfe offen. Ein Lean-Weg setzt eine stabile Prosa voraus. **Risiko hoch, für diesen Zeitraum nicht empfohlen.**

## 4. ⟨5,2,5⟩ ≥ 39

**Wo Lean realistisch ist.**
- Die Basis 38 = Yang + 1 für ⟨5,2,5⟩ kommt aus `paket-buendel` bzw. `paket-quadrat` und kommt mit dem Kern ohnehin.
- Realistisch sind außerdem:
  - die Zustandsaufzählung aus `codex-astra-werkzeug-s0/states.py`, als `decide`-Tabelle oder als Fallunterscheidung;
  - der lineare Teil der Zustandsausschlüsse;
  - der letzte Schritt in Zustand 71: Ein konstantes U der Dimension 3 oder 4, auf dem alle Zeilen statisch sind, gibt über W(CB) = I dim R⁺ ≥ 15 > 14.
- Diese Teile schätze ich auf 1500–3000 Zeilen.

**Wo Lean nicht realistisch ist.** Zustand 71 benutzt laut `antigravity-rest-525.md` §4 und der Opus-Gegenlesung:
- simultane Triangulierung mit Eigentlichkeit der Fahnenvarietät;
- Grad ≤ 5 von Γ_z;
- das Hilbert-Polynom mit p_a ≤ 1;
- Riemann–Roch auf elliptischen, nodalen und kuspidalen Quintiken;
- Bézout;
- die Klassifikation der Flächen minimalen Grades in ℙ⁴ (F₁ bzw. Kegel);
- Schnittzahlen auf F₁ und F₃.

Die Zustände 75 und 82 brauchen ebenfalls algebraische Geometrie: Gauß-Abbildung, Faserdimension, Gr(3,5). Die Kette benutzt außerdem Kneser (`chatgpt-525-werkzeuge.md`). Für die Flächen- und Kurventheorie hat Mathlib nichts. Ein Aufbau wäre ein Projekt von Monaten, nicht von Wochen. Die Literaturblöcke L1–L3 der Gegenlesung sind ebenfalls offen.

**Ein elementarer Ersatz für Zustand 71: Skizze, nicht ausgearbeitet.** Gebraucht wird am Ende nur ein konstantes U, das die Zeilen ruhen lässt. Die Rolle der Flächenklassifikation ist, diesen gemeinsamen Ort zu erzwingen. Eine rein linear-algebraische Fassung könnte so aussehen:

1. R⁺ ist konstant und hat Dimension 14. Für jede bewegliche Zeile enthält es eine rationale Kurve von Rang-eins-Tensoren der Form x(t) ⊗ y(t).
2. Dazu kommen die acht festen Punkte p_i ⊗ w_i.
3. Für die Geraden ℙ(S_t) ist ein gemeinsamer Schnittpunkt oder eine gemeinsame Transversale zu suchen, und zwar aus der Lage der Rang-eins-Orte von R⁺ allein. Dabei wird gezählt, wie viele linear unabhängige Rang-eins-Elemente ein 14-dimensionaler Raum mit dieser Struktur höchstens tragen kann.
4. Daraus folgt dim R⁺ ≥ 5 · dim U ≥ 15.

Schritt 3 ist der schwierige. Ob er ohne Gradargumente geht, ist offen. Ein solcher Ansatz müsste erst als Prosa stehen und gegengelesen werden, bevor ein Lean-Weg geschätzt werden kann. **Für diesen Zeitraum: Prosa, nicht im Eintrag.**

## 5. Ergebnistabelle

| Satz | Lean-Aufwand (Zeilen, Läufe) | Fehlende Mathlib-Teile | Risiko | Reihenfolge |
|---|---|---|---|---|
| Stapleton + 1, E5 | liegt vor (#1384): 555 Zeilen, 1 Lauf | keine | niedrig | 1 |
| Stapleton + 1, E6 (Endmontage, `stapleton_plus_one_all`) | 200–400, 1 Lauf | keine | niedrig | 1 |
| Schärfe ⟨4,2,4⟩ = 26, ⟨4,2,5⟩ = 32 (2 ≠ 0) | Portierung, 0–100 neue Zeilen, kein eigener Lauf | keine (Brücke `tensorRank_eq_yangBounds` liegt vor) | niedrig; hängt an der Prüfung von `paket-425`, die über Yang + 1 ohnehin nötig ist | 2 |
| Q-out (Stapleton + 2, Baustein) | 250–400, 1 Lauf | keine | mittel | 3 |
| Segre-Dimensionssatz, bilinear und trilinear (Unterbau für (7), (KD), (DG)) | 1500–3000, 3–6 Läufe | der Satz selbst; Bausteine vorhanden (Krull-Höhe, Noether-Normalisierung, Nullstellensatz, Dimension von Polynomringen) | hoch | 4 |
| (KD), Δ = 0 (Lemma 2.7, Rang-eins-Struktur) | 450–800 zusätzlich zum Segre-Satz, 1–2 Läufe | Mirandola–Zémor Lemma 2.7 | mittel (auf dem Segre-Satz) | 5 |
| R(⟨4,4,5⟩) ≥ 44 über (7) + (KD) + Q-out + `delta_one_false`, ohne Kneser | gesamt 2600–5100, 6–10 Läufe, davon Segre 1500–3000 | wie Segre-Satz | hoch; vorher Profilrechnung von zweitem Leser nachrechnen lassen | 6 |
| (DG) | zusätzlich 1500–3000 | Dimension determinantieller Varietäten | sehr hoch | nicht empfohlen (für ⟨4,4,5⟩ entbehrlich) |
| Kneser linear (Mirandola–Zémor Satz 3.3) | 800–1500, 2–4 Läufe | der Satz (weder Gruppen- noch lineare Fassung); Werkzeug vorhanden (`ETransform`, Cauchy–Davenport, Untermodul-Produkte) | mittel–hoch | erst, wenn (K-DG)-Bereiche oder ⟨4,2,m⟩ anstehen |
| (K-DG) und Stapleton + 2 in Bereichen | (KD) + Kneser + Bereichsrechnung: 3500–6500 | Segre-Satz, Kneser | hoch | nach 6 |
| ⟨4,2,m⟩ ≥ 6m + 3, m ≥ 8 | m ≥ 16 allein 5000–9000 plus Kneser; m = 8–15 zusätzlich 4000–12 000 | Kneser, Hüllenrückkehr über k(z) (algebraischer Abschluss, rationale Funktionen), mehr | hoch | nicht in 1–3 Wochen |
| ⟨5,2,5⟩ ≥ 39 | linearer Teil 1500–3000; Zustand 71/75/82 nicht absehbar | Kurven- und Flächentheorie (Riemann–Roch, Hilbert-Polynom, Flächen minimalen Grades), Kneser | hoch | Prosa |

**Zum Zeitraum von 1–3 Wochen:** Sicher erreichbar sind die Zeilen mit Reihenfolge 1 und 2.
- Q-out ist bei gutem Verlauf ebenfalls erreichbar, aber für sich allein im Eintrag ohne Wert.
- Für den Segre-Satz reicht der Zeitraum bei gutem Verlauf, wenn er der einzige Strang ist.
- ⟨4,4,5⟩ ≥ 44 halte ich in drei Wochen für möglich, aber nicht für wahrscheinlich.

## 6. Vorschlag: gemeinsamer Eintrag und zweiter Eintrag

**Gemeinsamer Eintrag (Stufe 17 nach Entwurf):**
- Yang + 1 (`yang_plus_one_all`);
- Stapleton + 1 (`stapleton_plus_one_all`, nach E5 und E6);
- die Schärfe 26 und 32 (mit `(2 : K) ≠ 0`);
- wahlweise die Transpositionsbrücke, die symmetrische Fassung und `plus_one_bundle`.

Gemeinsam haben diese Sätze:
- alle sind ohne neue Mathlib-Teile;
- alle benutzen denselben Definitionsblock;
- die Brücke zum Hauptbaum liegt vor.

Die Aussagen-Datei bleibt so deutlich unter 300 Zeilen: Die vorhandenen Aussagen-Dateien haben je etwa 100 Zeilen, der Definitionsblock eingerechnet. Der Ausbau sollte hier nicht hinein. Kein Satz aus Teil 2–4 erreicht sein Tor im Zeitraum mit vertretbarer Sicherheit. Würde man auf ihn warten, verschöbe das den Kern.

**Zweiter Eintrag, später:** ⟨4,4,5⟩ ≥ 44, falls der Segre-Satz steht. Zuerst müsste die Profilrechnung aus §2.3 von einem zweiten Leser nachgerechnet sein. Mit Kneser kämen Stapleton + 2 in Bereichen und (K-DG) dazu.
- Der zweite Eintrag hätte einen eigenen, wiederverwendbaren Unterbau: Segre-Dimensionssatz, Lemma 2.7, Q-out.
- Er sollte als eigene Stufe mit eigenem Tor laufen.

**Vorerst Prosa:**
- ⟨4,2,m⟩ ≥ 6m + 3 ab m = 8: Kneser und eine Hüllenrückkehr über k(z) sind nötig, die Fallarbeit für m = 8 bis 15 ist groß und die Prosa nicht stabil.
- ⟨5,2,5⟩ ≥ 39: Es braucht Flächentheorie, und es ist kein elementarer Ersatz gefunden.

Beide kann der Eintragstext als Ausblick nennen, aber nicht als Lean-Sätze.
