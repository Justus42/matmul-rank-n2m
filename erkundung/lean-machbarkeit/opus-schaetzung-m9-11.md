Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Schätzung für das Bündel m = 9 bis 11

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/a10-a12/auftrag-opus-lean-schaetzung-m9-11.md` (Auftragsnummer `opus-lean-schaetzung-m9-11`).

**Lesestand:** `main` bei `e3c0dc710b09ab6e6bb253f65ea8620325da0117` (Merge von Pull Request #1716). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Datei selbst entstand in `52123e642e0ee396abccc51e624eb3af7e8952e3` auf dem Seitenzweig. Ich habe keine Lean-Datei geschrieben oder gebaut und nichts unter `lean/` geändert.

**Belegarten.** *hergeleitet*: eigener Schluss oder eigene Schätzung in diesem Text. *nachgerechnet*: am Quelltext oder mit eigenem Lauf selbst geprüft. *übernommen*: aus der genannten Quelle, nicht nachgeprüft. Eine Kennzeichnung gilt bis zur nächsten. „Lean“ heißt: ein Satz im Quelltext auf `main`, mit Fundstelle. Dass er baut, übernehme ich davon, dass er im Hauptbaum `lean/` liegt. Maßstab wie in `opus-machbarkeit-f2-kette.md` §2: 500 bis 900 neue Zeilen je Formalisierungssitzung.

---

## Kurzantwort

1. **Ja, Astras Abstieg ersetzt die A₁₀-Kette** (übernommen und nachgerechnet). Der Bericht `codex-astra-a11-a12-f2.md` §6 schließt die Induktion „zuerst für m = 10 mit der ersten Zeile“ (S = 14, 0 Belegungen). Die Gegenlesung `antigravity-gegenlesung-a11-a12.md` (§6-Zeile) schreibt: „Damit sind unter §1 A₁₀, A₁₁ und A₁₂ über F₂ abgedeckt.“ Mein eigener Lauf von `test.py` gibt `run.log` zeichengleich wieder. Ein einziger Lean-Weg genügt also für alle drei A-Profile.
   **Ersparnis (hergeleitet):** Bei m = 10 allein spart der neue Weg an Kosten kaum etwas, etwa 9–17 statt 9–18 Sitzungen. Er senkt aber das Risiko deutlich. Der A-Rahmen mit AF (6), (9), (11), (20), (21), (26), T8, Normalform und h_ω ≠ 0 entfällt. Das war bisher der größte und unsicherste Baustein (3–7 Sitzungen). Ebenso entfällt der Diagonalschritt L = 18. Der große Gewinn liegt bei m = 11: A₁₁ kostet danach nur noch etwa ½–1 Sitzung statt ⅓–½ der ganzen m = 10-Arbeit. Außerdem entfallen die offenen Eingänge AF (9) und h_ω ≠ 0.
2. **E₁₁ kostet etwa 8–15 Sitzungen, wenn die A-Kette schon steht 7–14** (hergeleitet). Die erste Stufe (Dot, Fano-Gram-Filter) braucht man in Lean nicht: Astra nennt ihre Tupelfilter ausdrücklich „keine Voraussetzungen“ (`codex-astra-e11-c12-f2.md` §1, übernommen). Am teuersten ist Astras Stufe (5,5–10 Sitzungen), dann folgen der Schlussschritt (1,5–3) und der Rahmen für d = 1 (1–2). E₁₁ teilt mit der A-Kette die Binarität im Rahmen, Lemma F, die Farbzerlegung auf Y, die Fano-Auswertungslemmata und das F₂-Rangwerkzeug. E₁₁ hat noch keine Gegenlesung (Auftrag `auftrag-opus-gegenlesung-m11.md` offen).
3. **Gesamt** (hergeleitet, Formalisierung und Stufenablauf zusammen):
   - (a) A9 allein: **4–6** (übernommen), Risiko niedrig.
   - (b) A9 + m = 10: **etwa 14–25**, Risiko mittel.
   - (c) A9 + m = 10 + m = 11: **etwa 23–42**, Mitte um 30, Risiko hoch, solange E₁₁ nicht gegengelesen ist.
4. **C₁₂** passt hinter E₁₁, wenn man E₁₁ mit (m, k_H, L) als Parametern baut. Astras Kubikbudget und der Ausschluss von k_H = 10 gelten schon für beide Profile. Neu kämen dazu: die Rahmenaussagen bei m = 12 (Defektreduktion), B₁₂ über den Diagonalschritt (L = 24 > 23), A₁₂ (½–1) und der eigentliche C₁₂-Abschluss, den es in Prosa noch nicht gibt. Grob 6–13 weitere Sitzungen, sehr unsicher (hergeleitet).

---

## 1. Frage 1: Ersetzt Astras Abstieg die A₁₀-Kette?

### 1.1 Reichweite

**Übernommen** (`codex-astra-a11-a12-f2.md` §3, §6). Die Induktion läuft über 8 ≤ m ≤ 12 und Kodimensionen m + 1 ≤ k ≤ 13. Sie endet für m = 10 mit der Zeile S = 14 (keine Belegung), für A₁₁ mit S ≤ 15 und für A₁₂ mit S ≤ 16. Die Verankerung bei m = 8 und 9 ist rein kombinatorisch (k ≤ 10 < 11). Sie braucht keine Profilklassifikation bei kleinerem m.

**Übernommen** (`antigravity-gegenlesung-a11-a12.md`, Gesamteindruck und Zeile zu §1). Die Verzichte in §1 sind echt. Es gibt keinen Wert von L, kein AF (9), kein AF (26), keine rationale Unabhängigkeit, kein h_ω ≠ 0, keine X_P-Blockzerlegung und keinen kleineren Rangsatz. Alle Schritte in §§2–6 „tragen“, bedingt auf §1.

**Nachgerechnet.** `python3 -I test.py` in `codex-astra-a11-a12-f2/` gibt `run.log` zeichengleich aus (Lauf unter einer Minute).

### 1.2 Was der neue Weg in Lean braucht

**Hergeleitet** aus Astras §1 und den Satzköpfen auf `main`. Die Eingänge in §1 sind fast alle Rahmenaussagen für allgemeines m. Lean hat davon schon viel:

| Eingang (Astra §1) | Lean auf `main` (nachgerechnet am Satzkopf) | fehlt |
|---|---|---|
| Profil A: g = d = e = s = 0, n = 3, h* = m − 8 | `slope_dimension_identities`, Profilsätze aus Paket 11; s = 0 über F₂ nur mit Lemma F | Profilliste m = 10 und m = 11 über F₂ |
| S = JP₁ = K′, dim 2m − 1; C = K′P₁ | `S8.finrank_Jspace`, `decomp_gen`, `SlopeFrame.lean` | Zusammenbau für A mit m als Parameter |
| Θ injektiv auf dem Kern J³ → S, Z auf Ω, Z ∩ K′ = 0 | `syzygy_zero_of_Theta_mem` (`SlopeFifteen.lean`, Z. 433), `theta_zero_on_Y` (`SlopeConstantInputs.lean`, Z. 636) | |Ω| = m + 1, C = K′ ⊕ Z, Z = F^Ω |
| q_Def ≤ g + d | `qOm_le` (`SlopePairSpace.lean`, Z. 642) | – |
| dim ker(π b₀ \| K′) = g + d | nichts mit diesem Wortlaut gefunden. Nahe liegt `aS` in `SlopePairSpace.lean`. | ein Satz, 100–300 Zeilen (Schätzung) |
| Rückführung auf binäre Argumente (A₁₀-Bericht §2) | nichts | **die Binarität im Rahmen**, wie schon in `opus-machbarkeit-f2-kette.md` §2.0 |

Bei A₉ sind diese Teile im Erkundungspaket nur in fester Größe vorhanden (`RigidFrameA`, `Fin 44`, nachgerechnet am Dateikopf). Für m = 10 und 11 muss man sie neu und mit m als Parameter schreiben.

### 1.3 Neue Kostentafel für die A-Profile

Zeilen und Sitzungen sind Schätzungen (hergeleitet).

| Baustein | Inhalt | Zeilen | Sitzungen |
|---|---|---|---|
| H Hülle | Binarität im Rahmen, Profilliste m = 10, Obergrenze 50, Endsatz (wie bisher 2.0) | 510–1 120 | 1–2 |
| F Lemma F bis s = 0 | F1–F3. F4 (D_H = 0) wird für m ≤ 11 nicht mehr gebraucht. | 350–800 | 1–1½ |
| C C₁₀ | K₁(H) = 0 ⇒ 3n ≤ m (wie bisher 2.2) | 100–250 | ¼–½ |
| R A-Rahmen, leicht | Astra §1 und §2 erster Absatz: Z = F^Ω, \|Ω\| = m + 1, B ⊕ b₀B = F^Y | 300–700 | 1–1½ |
| A2 Abstieg §2 | V, Pfadkoeffizienten in V, Basis von E/V über Θ, V über F₂ definiert, drei Farben, globale Farbzerlegung | 800–1 600 | 1½–3 |
| A3 Abstieg §3 | abstrakte Daten über F₂, Induktion über m und k, Projektion modulo u, Schranken für e_c | 1 000–2 000 | 2–4 |
| A4 Abstieg §4 | Relationsdimension b, Auslassung höchstens einer Geraden, Quadrik auf sechs Punkten ⇒ null, Zählschranke Σ(2^{b′−s_n} − 1) ≤ 2^{b′} − 1 | 500–1 000 | 1–2 |
| A5 Abstieg §5 | lokale Relationsräume, 42 Rahmen, N ≥ S − 3 | 300–600 | ½–1 |
| A6 Endlicher Test | Zeile S = 14 per `decide +kernel` über die Masken 0, 1, 2, 4, 7 | 300–800 | ½–1 |
| **Summe m = 10** | | **etwa 4 200–8 900** | **etwa 9–17** |

**Vergleich mit der alten Schätzung** (`opus-machbarkeit-f2-kette.md` §2.7: 5 400–11 200 Zeilen, 9–18 Sitzungen; hergeleitet):

- Es entfallen der A-Rahmen 2.4 (3–7 Sitzungen, Risiko hoch), Astra A₁₀ §§2–4 (3–5), der Diagonalschritt 2.3 (≤ ½) und F4 aus Lemma F.
- Neu dazu kommen der leichte Rahmen R (1–1½) und der Abstieg A2–A6 (5½–11).
- An Kosten spart das höchstens eine bis zwei Sitzungen. Der Abstieg ist länger als Astras A₁₀-§§2–4, weil er eine Induktion mit Hilfsfällen k > m + 1 und einem Ausnahmefall trägt.
- **Viel mehr spart er an Risiko.** Alle verbleibenden Eingänge sind Rahmenaussagen, die Lean zum großen Teil schon für allgemeines m hat (§1.2). Die halb übernommenen AF-Eingänge (Gegenlesung A.4, A.6–A.8, A.10) entfallen ganz. Ab A2 ist alles lineare Algebra über `ZMod 2`. Rationale Funktionen kommen dort nicht mehr vor.

### 1.4 Grenzkosten von A₁₁

**Hergeleitet.** Wer A2–A6 mit m als Parameter baut, hat die Induktion für 8 ≤ m ≤ 12 schon fertig, denn sie steigt von m = 10 über m = 9 auf m = 8 ab. Für A₁₁ kommen nur dazu:

- der Ausnahmefall m = 11, k = 12, r_c = 9 (e_c ≤ 1 in §3, Widerspruch in §4): 150–350 Zeilen;
- die Zeile S = 15 des endlichen Tests (24 Belegungen, M = 11 < 12, übernommen aus `run.log`, nachgerechnet durch den Lauf): 50–150 Zeilen;
- der Rahmen R bei h* = 3: wenige Zeilen, wenn er parametrisch ist.

Zusammen etwa **½–1 Sitzung**. Bisher hätte A₁₁ zusätzlich AF (9) und h_ω ≠ 0 (j = 2) gebraucht, und beides war offen.

**Vermutet** (übernommen als Anregung aus `antigravity-gegenlesung-a11-a12.md`, Teil 2, Punkt 1): Alle 232 überlebenden Belegungen haben M = 11 und `missing = 7`. Gelingt ein kurzes Fano-Argument für M ≤ 11, fällt A6 auf ein Lemma ohne Aufzählung zusammen. Das würde etwa ½ Sitzung und das Zeitrisiko im Kern sparen.

---

## 2. Frage 2: Was kostet E₁₁?

### 2.1 Welche Stufen tragen

**Übernommen.**
- `codex-astra-e11-c12-f2.md` §1: „Die Tupelfilter, der Kreuzverhältnistest und die früheren Gram-Ausschlüsse sind keine Voraussetzungen.“ Von Dot übernimmt Astra nur Ideen (Kubik, Momentmatrix, Farbschnitte), und die leitet er neu ab.
- `chatgpt-e11-f2-letzter-datensatz.md` §1: Diese Stufe übernimmt Astra §§1, 4, 6, 7, Restprofile §§0, 3 und Opus §1. Sie benutzt den Momenttest auf der Annullatorgeraden nicht und auch nicht die Dimensionsaussage über die ersten Fehler aus Astra §6.

**Hergeleitet.** Der logische Weg in Lean ist also: E-Rahmen → Astra §§2–6 (ohne den Teil mit vier bis sechs Faktoren auf einer Geraden) → Schlussschritt. Die erste Stufe (Dot) kostet in Lean **nichts**. Von Astra §6 braucht man den Ausschluss von u = 0 (Momenttest über die 651 Zweierflachs) und die Folgerung d_Ω = q_Ω = 1. Den Trägertest über die 1 834 Dreierflachs braucht man nicht.

**Nachgerechnet.** `test.py` in `codex-astra-e11-c12-f2/` gibt `run.log` zeichengleich aus (3 s). Der Prüfer in `chatgpt-e11-f2-letzter-datensatz/` liefert dieselben Zeilen wie `begleitchat-lauf.txt` (87/96/33, keine überlebenden Spanne, Fano-Ränge 6 und 7).

### 2.2 Kosten je Stufe

Zeilen und Sitzungen geschätzt (hergeleitet).

| Stufe | Inhalt | Lean-Vorrat (nachgerechnet am Satzkopf) | Zeilen | Sitzungen |
|---|---|---|---|---|
| E0 Rahmen d = 1 | dim C = 3m + 1, dim H = 4, V₀ = 0, U, d_Ω, q_Ω ≤ 1, Annullatorverbot; formale Kerne in Grad 2 und 3 sind Vielfache der Relation R | `H M`, `V0`, `uU`, `qOm`, `qOm_le`, `dS_le` (`SlopePairSpace.lean`); K35a als `degree_one_independent` (`SlopeGrowth.lean`, Z. 51); `uOnH`, `wOnH`, `mixSyz` | 600–1 200 | 1–2 |
| E1 Dot (Stufe 1) | – | – | 0 | 0 |
| E2a Astra §2 | Kubikbudget: Kreuzprodukt auf H³ injektiv, Fano-Kubik-Identität, Kern T⊗P₁ → J⊗P₂, Tafel (k_H, L, u) | – | 600–1 200 | 1–2 |
| E2b Astra §3 | k_H = 10 fällt: Kubiken trennen die sieben Punkte, b ≤ 2, Rang-13-Test, Fehlertripel u(h), w(h) | `uOnH_eq`, `wOnH_eq`, `mixed_identity` | 600–1 200 | 1–2 |
| E2c Astra §4 | u = 2: feste binäre Räume W_P, dim D = 5, endliche Liste der Richtungen d, symmetrische Matrix M, Rangfälle 1–3 | Farbzerlegung aus A2 | 800–1 600 | 1½–3 |
| E2d Astra §5 | Sonderfall u = 2, Projektion auf fünf Koordinaten, endlicher Test (117 Paare, 48 Ebenen) | Rangwerkzeug aus A6 | 500–1 000 | 1–1½ |
| E2e Astra §6, Teil | u = 0 fällt (Momentspalten über 651 Flachs, generischer Rang über F₂(z)), d_Ω = q_Ω = 1 | – | 400–1 000 | 1–1½ |
| E3 Schlussschritt | R(X^{[2]}) erzeugt U; Rang drei fällt (XY(X+Y) usw.); drei binäre Rechtsformen; Projektion auf ⟨2,2,3⟩; 216 Tripel | Fano-Auswertungen aus A4 und E2b | 800–1 800 | 1½–3 |
| **Summe E₁₁** | | | **etwa 4 300–9 000** | **etwa 8–15** |

**Hergeleitet, Risiken:**
- **E2c ist der schwierigste Teil.** Dort stehen mehrere Schlüsse der Form „unendlicher Körper ⇒ endliche Vereinigung von Unterräumen ⇒ eine Richtung“. Sie sind kurz geschrieben, kosten in Lean aber viel. Dazu kommt die Fallunterscheidung nach dem Rang von M.
- **E2e:** Der „generische Rang“ wird im Programm an einem Element von GF(2¹⁰) gemessen (Minoren vom Grad ≤ 9). In Lean muss man je Flach einen Minor als Polynom über `ZMod 2` angeben und mit `decide +kernel` als ungleich null zeigen. Das sind 651 Fälle. Das Zeitbudget im Kern ist unsicher. `native_decide` scheidet aus, weil es ein Axiom hinzufügt.
- **Inhalt:** Keine der drei E₁₁-Stufen ist bisher gegengelesen. Die Gegenlesung von m = 11 ist beauftragt, ein Bericht liegt nicht vor. Lücken, die beim Formalisieren auftauchen, können die Spanne sprengen.

### 2.3 Geteilte Bausteine mit der A-Kette

| Baustein | in der A-Kette | in E₁₁ | Ersparnis für E₁₁ (hergeleitet) |
|---|---|---|---|
| Binarität im Rahmen, innerer Wechsel D J₂ Dᵀ = det(D) J₂ | H, A2 | E2c (feste Räume W_P), E3 §4–5 | ½–1 Sitzung |
| Lemma F (s = 0) | F | Profilliste m = 11: B₁₁ und C₁₁ fallen über s ≠ 0 | ganz |
| C₁₀-Argument K₁(H) = 0 | C | D₁₁ und F₁₁ fallen über 3n = 12 > 11 | ganz |
| Farbzerlegung auf Y (drei paarweise Schnitte, Interpolation) | A2 | E2c, wörtlich dasselbe Argument | ½ Sitzung |
| Fano-Auswertung: Quadriken haben nur die Relation „Summe aller sieben“, Kubiken trennen | A4 (Quadrik null auf sechs Punkten) | E2b, E3 | klein |
| F₂-Rang, Bitkodierung, `decide`-Muster | A6 | E2d, E2e, E3 | klein |
| Rahmen: H, U, q_Ω, Fehlertripel | teilweise R | E0, E2b | wenig, der d = 1-Rahmen ist eigen |

Ist die A-Kette fertig, spart E₁₁ grob 1 bis 2 Sitzungen. Dann liegt es bei **etwa 7–14**.

---

## 3. Frage 3: Gesamtschätzung

Der Stufenablauf (Portierung, Aussagen-Abgleich, Literaturwache, Schlusslauf, Nacharbeit) kostet bei A₉ 4–6 Sitzungen (übernommen, `opus-machbarkeit-a9-plus-zwei.md`). Für jede weitere Aussage in derselben Aussagen-Datei rechne ich 1–2 Sitzungen dazu (hergeleitet).

| Bündel | Formalisierung | Ablauf | **Gesamt** | Risiko |
|---|---|---|---|---|
| (a) A9 allein | 0 (Paket baut heute ohne `sorry`, übernommen) | 4–6 | **4–6** | niedrig beim Bau. Die Kette A–N hat keinen Status. |
| (b) A9 + m = 10 | 9–17 (§1.3) | 4–6 + 1–2 | **etwa 14–25** | mittel. Die Binarität im Rahmen (H, A2) ist neu und ohne Vorlage. Der Abstieg ist einmal gegengelesen (Antigravity), die Gegenlesung der m = 10-Kette (Opus) betraf den alten Weg. |
| (c) A9 + m = 10 + m = 11 | (b) + A₁₁ ½–1 + Profilliste und Obergrenze 55 ½ + E₁₁ 7–14 | (b) + 1 | **etwa 23–42**, Mitte um 30 | hoch, solange E₁₁ nicht gegengelesen ist. Der Kernlauf in E2e ist ein Zeitrisiko. |

(alles hergeleitet, die A₉-Zahlen übernommen)

**Reihenfolge (hergeleitet).**

1. **A₉ vorziehen.** Die Portierung wartet auf nichts. Sie kann als eigene Einreichung laufen oder liegen bleiben, bis das Bündel fertig ist.
2. **Etappe 1, gemeinsames Fundament (3–6 Sitzungen):** H (Binarität im Rahmen) → F (Lemma F) → C (C₁₀) → R (leichter A-Rahmen), alles mit m als Parameter. **Tor 1:** Ein Lean-Satz „über F₂ ist jeder 49er für ⟨3,2,10⟩ ein A₁₀ mit den Daten aus Astra §2“ baut ohne `sorry`. Parallel und unabhängig davon kann A6 laufen (endlicher Test als reines `ZMod 2`-Prädikat).
3. **Etappe 2, Abstieg (5–10 Sitzungen):** A2 → A3 → A4 → A5, mit der Ausnahme m = 11 gleich dabei. **Tor 2:** `tensorRank (ZMod 2) 3 2 10 = 50` baut. A₁₁ ist damit bis auf E₁₁ erledigt.
4. **Gegenlesung von m = 11 abwarten**, bevor E₁₁ beginnt. Fällt sie negativ aus, endet das Bündel bei (b).
5. **Etappe 3, E₁₁ (7–14 Sitzungen):** E0 → E2a → E2b → E2c → E2d → E2e → E3. E2a und E2b gleich mit (m, k_H, L) als Parametern bauen (siehe §4). **Tor 3:** `tensorRank (ZMod 2) 3 2 11 = 55` baut.
6. **Stufenablauf** für die gemeinsame Aussagen-Datei, nach dem Muster von Stufe 15.

**Hergeleitet, Hinweis zum Zuschnitt.** A₉ gilt über jedem Körper, die beiden anderen Aussagen nur über F₂. Wartet A₉ auf (c), verzögert es sich um etwa 19 bis 36 Sitzungen. Die Entscheidung trifft Justus.

---

## 4. Frage 4: Wie passt C₁₂ hinein?

**Übernommen** (`opus-binaerer-schritt-m10-12.md`, Tabelle; `codex-astra-e11-c12-f2.md` §§2, 3, 7; `opus-c12-resttest.md`, Kurzantwort). Über F₂ bleiben bei m = 12 A₁₂ und C₁₂. B₁₂ fällt über L = 24 > dim S = 23, D₁₂–J₁₂ fallen über s ≠ 0. Für C₁₂ bleiben (k_H, L) ∈ {(11,20), (11,21), (12,23)}. Ein Abschluss in Prosa fehlt. Der volle binäre Resttest ist nicht rechenbar.

**Hergeleitet.** Fällt C₁₂ später, dann kommt Folgendes dazu:

| Baustein | geteilt mit | neu | Sitzungen (Schätzung) |
|---|---|---|---|
| Rahmenaussagen bei m = 12 (b₀, q aus Restprofile §0, Defektreduktion §§2–3, 7) | R, E0, falls parametrisch | Prüfung, dass die Lean-Sätze bei m = 12 ohne AF gelten | ½–1 |
| Profilliste m = 12, Obergrenze 60 | H, F | B₁₂: **Diagonalschritt kehrt zurück** (Verbindungssatz und F4 aus Lemma F, D_H = 0) | ½–1 |
| A₁₂ | A2–A6 | Zeilen S = 16 (24 + 184 Belegungen) | ½–1 |
| C₁₂, gemeinsamer Teil | E2a (Kubikbudget), E2b (k_H = 10 fällt) gelten schon für beide Profile | – | 0, wenn parametrisch gebaut |
| C₁₂-Abschluss | Muster aus E2c–E3, falls der Prosaweg ähnlich ist | drei (k_H, L)-Fälle, die dreizehnte Syzygie | 3–8, sehr unsicher |
| Ablauf | – | dritte Aussage in der Datei | 1–2 |
| **Summe** | | | **etwa 6–13** |

**Folgerung (hergeleitet).** Wer heute nur bis m = 11 plant, sollte trotzdem drei Dinge parametrisch bauen: den leichten Rahmen R und E0 in m, die E₁₁-Teile E2a und E2b in (m, k_H, L) und den endlichen Test A6 in S. Der Mehraufwand liegt bei etwa 10–20 %. C₁₂ ließe sich dann als eigene Etappe 4 anhängen, ohne Umbau. Den Diagonalschritt (2.3 der alten Schätzung, ½ Sitzung) würde man erst dann schreiben.

---

## Gelesen, Läufe, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag. Ganz gelesen: `opus-machbarkeit-f2-kette.md`, `codex-astra-a11-a12-f2.md`, `antigravity-gegenlesung-a11-a12.md`, `codex-astra-e11-c12-f2.md`. In Teilen: `chatgpt-e11-f2-fano-gram-filtern.md` (§§0–5), `chatgpt-e11-f2-letzter-datensatz.md` (§§1–6), `opus-binaerer-schritt-m10-12.md` (Kurzantwort, Tabelle), `opus-c12-resttest.md` (Kurzantwort), `opus-machbarkeit-a9-plus-zwei.md` (Kurztabelle, A.1–A.2), `auftrag-opus-gegenlesung-m11.md`. Lean, nur Satzköpfe: `SlopePairSpace.lean` (ganz die Kopfliste), `SlopeGrowth.lean` (Z. 45–60), `SlopeRestProfiles.lean` (Kopfliste), dazu eine Textsuche nach Θ-Sätzen in `lean/YangBounds/` und die Kopfliste von `paket-a9-a/RigidFrameA.lean`. `versuche/` habe ich nicht durchsucht: Der Auftrag ist eine Schätzung, kein Ansatz. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen.

**Läufe (nachgerechnet).** Drei Programme aus dem Repo, unverändert, mit `python3 -I`:
- `codex-astra-a11-a12-f2/test.py`: Ausgabe gleich `run.log` (per `diff`);
- `codex-astra-e11-c12-f2/test.py`: Ausgabe gleich `run.log` (per `diff`), 3 s;
- `chatgpt-e11-f2-letzter-datensatz/e11-letzter-datensatz-pruefer.py`: Ausgabe gleich `begleitchat-lauf.txt`.

Jeder Lauf dauerte unter einer Minute. Eigene Programme habe ich nicht geschrieben.

**Offenlegung.** Die alte Schätzung, die Gegenlesung der m = 10-Kette, der binäre Schritt, die A₉-Machbarkeit und der C₁₂-Resttest stammen vom selben Modell wie ich. Ihre Zahlen habe ich als übernommen gekennzeichnet und ihre Urteile nicht als Beleg benutzt. Ob der Inhalt der Prosa trägt, habe ich nicht geprüft. Ich schätze nur die Kosten unter der Annahme, dass er trägt. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Drei Python-Läufe, jeder unter einer Minute.
