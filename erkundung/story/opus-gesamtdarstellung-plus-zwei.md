Außerhalb der Stufen, ungeprüft, kein Status.

# Gesamtdarstellung „plus zwei“: Beweiskette, Quellen, Lean-Aufwand

Auftrag: `erkundung/story/auftrag-opus-gesamtdarstellung-plus-zwei.md`. Autor: Claude Code (Opus), Sitzung vom 18.12.2026.

**Lesestand.** Kopf von `main` beim Start: `4862177ccfc647327d321785c45d9b870fe18c0d` (Merge von Pull Request #1562, der den Auftrag enthält). Für den Lean-Bestand habe ich zusätzlich `origin/stufe17` bei `8b2ee0288343be4470f21c7d3177c7a513337194` gelesen. (hergeleitet)

**Gelesen.** `CLAUDE.md` (eingeblendet) und der Auftrag. Aus `STATUS.md` nur die Zeilen zu B-044 und Stufe 17. `erkundung/stand.yml` (Einträge `plus-zwei-*`, `n43m-*`, `n333-*`, `n44m-*`, `stapleton-*`, `b044-*`). Die Lesenotiz `erkundung/format-npm/begleitchat-lesenotiz-stapleton-buendelung-potential.md` habe ich ganz gelesen. `erkundung/format-npm/opus-plus-zwei-ueberall.md` ganz. Von den folgenden Dateien in `erkundung/format-npm/` habe ich nur Kopf, Gliederung und die tragenden Abschnitte gelesen, die hier zitiert sind: S1 (`chatgpt-stapleton-plus-eins.md`), S2 (`chatgpt-stapleton-plus-zwei.md`), `antigravity-stapleton-potential.md` §2.1, `opus-gegenlesung-stapleton-kdg.md` (Stellen zu Thm 3.3), `sol-drittlesung-stapleton-plus-zwei.md` (Kopf, §1), `opus-gegenlesung-stapleton-plus-zwei.md` §§0–1, `fable-delta-positiv.md` §6, `opus-ch-luecken.md` (Ergebnis, §§1–2, Anhang A), `fable-critical-pairs.md` §5 und Anhang B, `chatgpt-schwellenrand.md`, `chatgpt-rt-verschaerfung-l5-l6.md`, `chatgpt-333-schwelle-16.md` §3 und `chatgpt-333-unter-28.md` §§1–2 (Stellen zu Lemma B). Dazu `erkundung/moonshots/opus-gegenlesung-buendel-hulle.md` (Tabelle) und `erkundung/opus-machbarkeit-plus-eins-paket.md` (Stellen zu Segre, Kneser und Zeilenzahlen). Zum Lean-Bestand: `erkundung/format-npm/lean/paket-stapleton/bericht.md` §§0–3, `bericht-333.md` (Gliederung, Dateitabellen), Zeilenzahlen aller `.lean`-Dateien dort, `lean/MatMulRank/ChallengePlusOne.lean` auf `stufe17`, die Dateiliste unter `lean/` auf `stufe17`. In `lit/WACHE.md` habe ich nur die Stellen zu Peng–Wu gelesen. `PROTOKOLL.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. Den Auftrag kann ich ohne sie erfüllen. Die Gegenlesungen außer den genannten Stellen habe ich nicht selbst gelesen. Ihre Urteile übernehme ich aus der Lesenotiz und aus `stand.yml`. (hergeleitet)

**Verbrauch.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Lauf. Ein Rechenblock unter zehn Minuten (§4.3), Skripte nur im Arbeitsverzeichnis der Sitzung. (hergeleitet)

**Was diese Datei nicht ist.** Sie enthält keinen neuen Beweis und keine Prüfung nach Abschnitt 5 des Protokolls, und sie setzt keinen Status. Mit „gelesen von“ und „trägt“ gebe ich die Gegenlesungen wieder. Außer B-044 hat kein Baustein einen Status. (hergeleitet)

## Zusammenfassung

1. Die Aussage „plus zwei“ zerfällt in die Umorientierung p > n (B-044, in Lean), sieben Prosa-Bereiche im Kern 3 ≤ p ≤ n ≤ m (S2-Familie, (KD), (K-DG), ⟨4,4,5⟩, die kleinen Lücken L1–L4 und den Schwellenrand L5/L6) und den Zusatz ⟨3,3,m⟩ ≥ 6m + 3 ab m = 16. Nach den Gegenlesungen ist jeder Bereich zu, relativ zu einem gemeinsamen Rahmen. (übernommen)
2. Zwei Stellen verlangen vor einer Einreichung eine Entscheidung: ⟨4,3,4⟩ ≥ 32 kommt im Projekt nur aus Peng–Wu, ist also fremd und nicht in Lean. Mehrere Eingänge hat bisher nur ein Leser gesehen, darunter S2 selbst, Sols Reparaturen an (KD)/(K-DG) und die Schwellen 18 und 16 bei ⟨3,3,m⟩. (hergeleitet)
3. In Lean liegt der Rahmen S1 fast vollständig vor (Paket `stapleton`, etwa 4 900 Zeilen) und dazu der Unterbau für ⟨3,3,m⟩ ≥ 6m + 2 (etwa 5 600 Zeilen). Neu zu bauen wären vor allem drei Dinge: eine Segre-Bibliothek mit dem projektiven Dimensionssatz und determinantiellen Orten für S1 (7), (DG), (KD) und (K-DG), dann Kneser linear (Mirandola–Zémor Satz 3.3), dann die Profil-Buchhaltung samt Restlisten. (hergeleitet, Zahlen teils übernommen)
4. Meine grobe Schätzung für die ganze Aussage liegt bei 12 000 bis 27 000 neuen Lean-Zeilen, also beim Zwei- bis Fünffachen von B-044. Am teuersten und unsichersten sind die Segre- und Determinantenbibliothek, die Profilmaschine und die Δ-Kette bei ⟨3,3,m⟩. (hergeleitet, Schätzung)
5. Deutlich billiger wäre wohl eine Teilaussage ohne algebraische Geometrie: ⟨4,3,m⟩ ≥ 7m + 4 für m ≥ 5, ⟨4,4,m⟩ ≥ 8m + 4 und ⟨5,3,m⟩ ≥ 8m + 5 für m ≥ 6 (bei ⟨5,3,5⟩ fehlt nur ein Einzelfall). Eine Abzählprobe zeigt, dass (RT)/(RI) die Restprofile auch ohne die Segre-Filter leeren, bis auf zwei Profile, die anders fallen. Geschätzt sind 4 000 bis 8 000 Zeilen, die Probe ist aber kein Beweis. (Rechnung, Schätzung)

## Tabelle der Bausteine

Aufwand: **klein** heißt unter 400 Zeilen und höchstens ein Lauf, **mittel** 400 bis 1 500 Zeilen in 1 bis 3 Läufen, **groß** mehr als 1 500 Zeilen oder ein hohes Risiko, dass Mathlib-Grundlagen fehlen. Ein „Lauf“ ist wie in `opus-machbarkeit-plus-eins-paket.md` ein Auftrag, der mit grünem Actions-Bau endet. Spalte „gelesen von“: Leser einer Gegenlesung mit Pull Request; „Begleitchat“ heißt nachgerechnet, nicht gegengelesen.

| Nr. | Baustein | Quelle (Autor) | gelesen von | Lean vorhanden | Aufwand neu |
|---|---|---|---|---|---|
| R0 | B-044 Satz 2: (n+p)m + n − 1, 4 ≤ n ≤ m, p ≥ 3; dazu Transposition | `ChallengePlusOne.lean` auf `stufe17` | Status geprüft (Justus, 17.12.) | ja (`stapleton_plus_one_all`, `tensorRank_transpose`, `stapleton_plus_one_symmetric`) | klein (nur Zusammensetzen) |
| R1 | Rahmen S1: Normalform (SN), (1)–(6), (8)–(14), Quadrikeninjektivität, §7.3/§7.4 | S1 §§3–7 (ChatGPT) | Opus #1298, Antigravity Hydrogen #1303 | ja, bis auf (7) und die Länge e = d (s. §3) | klein bis mittel (Länge e = d) |
| R2 | S1 (7) = (G1)/(G+): l ≥ d + a − 1 + (a−1)w (trilinearer Segre-Schnitt) | S1 §4.4 (ChatGPT) | wie R1 | nein; in Lean nur die schwächere (7w) | groß (Segre-Bibliothek) |
| R3 | (DG): determinantieller Mehrschnitt l ≥ d + (a−v)(w+v); daraus (W), (P+) | S2 §2.2–2.3 (ChatGPT) | Opus #1307 | nein | groß, sehr hohes Risiko |
| R4 | (12+), Schur-Filter, (Q-sub)/(Q-out): s > 0 ⇒ k + l ≥ Q_n − 1 | S2 §§2.1, 3.1 (ChatGPT) | Opus #1307 | Vorlage `PlusOneQuadric`, (12), (13) | mittel |
| R5 | (HK+), (P-sub), (Q-inner) | S2 §3.2 (ChatGPT) | Opus #1307 | Teile (`multi_kernel_bound`) | mittel |
| R6 | S2-Familie: m ≥ n ≥ 6, ⌊(n−1)/2⌋ + 3 ≤ p ≤ n; n = p = 5 | S2 §4 (ChatGPT) | Opus #1307 | nein | mittel (Familienarithmetik) |
| R7 | (BLOCK): Mirandola–Zémor Lemma 2.7/2.10 und Satz 3.3 (Kneser linear), Σ(d_ν − 1) ≤ Δ ≤ σ_w | arXiv:1501.06419v2; Anwendung AG §2.1.1 (Antigravity Neon) | Opus #1370, Sol #1385 | nein | groß (Satz 3.3), klein (Lemma 2.7) |
| R8 | (KD) (Δ = 0) und (K-DG), (K-DG-Kette), (K-P+) | AG §2.1.1–2.1.2 (Neon), Reparaturen Opus #1370 und Sol #1385 | Opus #1370, Sol #1385 | nein | mittel (auf R2, R7) |
| R9 | Bereiche von (KD) und (K-DG) mit m₀(n,p) | AG §2.1.3 Punkte 1–3 | Opus #1370, Sol #1385 (mit Reparatur) | nein | mittel bis groß (Familien) |
| R10 | ⟨4,4,5⟩ ≥ 44 | AG §2.1.3 Punkt 4 und S1 §7.3 bei a = 3 | Opus #1370, Sol #1385 | §7.3 nur für (d,a) = (3,2) | klein bis mittel |
| R11 | Lückenkarte L1–L6, Umorientierung, m₀ | `opus-plus-zwei-ueberall.md` §1 (Opus) | Begleitchat (Skript); Abdeckung nicht eigens gegengelesen | – | klein |
| R12 | (KZ) Kanalzerlegung, (KZ) 5, (DK), (KS), (CH) | `fable-delta-positiv.md` §§2–5, 7 (Fable) | Opus #1483, Neon #1484 (Kern) | nein | mittel bis groß |
| R13 | (CH*), Restlisten L1–L3 (Skript), L4: ⟨6,3,m⟩ ≥ 9m + 6 | `opus-ch-luecken.md` §§1–3, Anhang A (Opus) | L4: Opus #1497, Neon #1501; Restlisten: Begleitchat (Skript neu gelaufen), Opus #1497 teilweise | nein | mittel (L4), groß (Restlisten als Lean) |
| R14 | (RT), (RI), Trägerschranke §5.3 (G1)–(G3) | `fable-critical-pairs.md` §§5.1–5.3 (Fable) | Sol (`openrouter/sol-gegenlesung-rt-ri.md`), Neon #1540 | nein | mittel |
| R15 | L1, L3 für m ≥ 5, L2 für m ≥ 6 aus (RT)/(RI); Profil u = 3 in L1 | Fable §5.4; Ergänzung Neon #1540 | Sol, Neon #1540; Ergänzung: Opus #1551 | nein | mittel |
| R16 | L2 alternativ: (MS4); L1/L3 ab 13/14 alternativ: (MM)/(M) | `chatgpt-l2-restprofile.md`, `chatgpt-mehrschnitt-delta-eins.md` (Dot) | (MS4): Opus #1497, Neon #1498; (MM): Opus #1507, Neon #1506 | nein | entbehrlich für L1–L3; (MM) wird für ⟨3,3,m⟩ gebraucht |
| R17 | Reduktion im Schwellenrand: (u,q,l,s) = (0,0,d,0) | `opus-plus-zwei-ueberall.md` §3 (Opus), Reihenfolge nach #1513/#1514 | Opus #1513 (gleiches Modell), Neon #1514 (L5), Neon #1540 (L6) | nein | klein bis mittel |
| R18 | Schwellenrand L5/L6, Weg A: (Z), Teilrückkehrraum, (Q) gewichteter Preis, Verkürzung | `chatgpt-schwellenrand.md` (Dot); (Q) in Char. 2: `chatgpt-quadratischer-preis-hasse.md` | Opus #1513, Neon #1514; (Q) Char. 2: Neon #1540 | Vorlage `PlusOneQuadric` | mittel |
| R19 | Schwellenrand L5/L6, Weg B: lineare Verschärfung von (RT)/(RI) | `chatgpt-rt-verschaerfung-l5-l6.md` (Dot) | Opus #1551 | nein | klein (auf R14) |
| R20 | ⟨4,3,4⟩ ≥ 32 und ⟨4,4,4⟩ ≥ 37 | Peng–Wu, Theorem 1.1 (fremd, Eingang Yang R(⟨2,3,4⟩) = 20) | Literaturwache S17-05, `lit/WACHE.md` | nein | unbekannt; Vorschlag: aus der Aussage nehmen (§4.4) |
| R21 | ⟨3,3,m⟩ ≥ 6m + 2 und Unterbau: Bilanz (Bil), (AS), (MAC2), Lemma A, Lemma B, Hälfte g ≤ 2 | `erkundung/fable-333-plus-eins.md` (Fable) | Neon #1396 | ja (`three_three_plus_one_ge_five`, B-044) | – |
| R22 | ⟨3,3,m⟩, Δ = 0 ab 16: Kürzung eines gewöhnlichen Blocks, (MM) | `chatgpt-333-schwelle-16.md` §1 (Dot) | Neon #1540 | nein | mittel |
| R23 | ⟨3,3,m⟩, Δ = 1: Blockschranke V*⊗U* (Schwelle 28), Determinante auf der Ebene durch die Nullrichtung (18), Rückkehrbilanz (R) (16) | `chatgpt-333-schwelle.md` §3 (Dot), `chatgpt-333-unter-28.md` §2, `chatgpt-333-schwelle-16.md` §2 | 28: Opus #1518; 18 und 16: Neon #1540 | nein | groß |
| R24 | ⟨3,3,m⟩, Δ = 2: (KS) mit Ein-Kanal-(DK) ab 11 | `fable-delta-positiv.md` §§4–5, `chatgpt-333-unter-28.md` §3 | (KS): Opus #1483, Neon #1484; Ein-Kanal: Neon #1540 | nein | mittel bis groß |
| R25 | Zusammensetzung, Aussagen- und Lösungsdatei | – | – | Muster `ChallengePlusOne.lean` | klein |

## 1. Die Aussage und ihre Zerlegung

**Ziel.** T(n,p,m) := (n+p)m + n ≤ R_K(⟨n,p,m⟩) für n ≥ 4, p ≥ 3, m ≥ n, über jedem Körper K. Dazu ⟨3,3,m⟩ ≥ 6m + 3 für m ≥ 16. Es genügt jeweils, Zerlegungen der Länge T − 1 = (n+p)m + d auszuschließen (d = n − 1, a = p − 1, Länge mit e = d). Kürzere schließt B-044 aus. (übernommen, `opus-ch-luecken.md` §1)

**Abdeckung.** Nach `opus-plus-zwei-ueberall.md` §1, ergänzt um die späteren Schließungen:

| Bereich | Abdeckung | Bausteine |
|---|---|---|
| p > n | B-044 Satz 2 in der Orientierung (p,n,m) bzw. (m,n,p) gibt T + (p − 1 − n) ≥ T bzw. mehr | R0 |
| 3 ≤ p ≤ n ≤ m, n ≥ 6, p ≥ ⌊(n−1)/2⌋ + 3; n = p = 5 | S2 §4 | R1–R6 |
| m ≥ n ≥ 5, p ≥ ⌊(n−1)/2⌋ + 2 | (KD) | R1–R5, R7, R8, R9 |
| p ≥ 4, n ≥ 5 bzw. p = 3, n ≥ 7, jeweils m ≥ m₀(n,p) | (K-DG) | R1–R5, R7–R9 |
| L1: ⟨4,3,m⟩, m ≥ 5 | (RT)/(RI) auf den Restlisten, Profil u = 3 nach Neon | R1, R4, R5, R7, R12–R15 |
| L1, m = 4: ⟨4,3,4⟩ | nur Peng–Wu | R20 |
| L2: ⟨4,4,m⟩, m = 4 | (K-DG) nach AG §2.1.3 (Randbemerkung) oder Peng–Wu | R10 bzw. R20 |
| L2, m = 5 | ⟨4,4,5⟩ ≥ 44 | R10 |
| L2, m ≥ 6 | (RT)/(RI) oder (MS4) | R15 bzw. R16 |
| L3: ⟨5,3,m⟩, m ≥ 5 | (RT)/(RI) | wie L1 |
| L4: ⟨6,3,m⟩, m ≥ 6 | (CH*) und §3 der L4-Herleitung | R12, R13 |
| L5/L6: n ≥ 7, 3 ≤ p ≤ ⌊(n−1)/2⌋ + 1, n ≤ m < m₀ | Reduktion, dann Weg A oder Weg B | R17, R18 oder R19 |
| ⟨3,3,m⟩, m ≥ 16 | g ≤ 2 und Bilanz (Lean), Δ = 0, 1, 2 einzeln | R21–R24 |

(übernommen aus den genannten Quellen; Zusammenstellung hergeleitet)

**Umorientierung, nachgerechnet.** Für n < p ≤ m verlangt Satz 2 in der Orientierung (p, n, m) nur 4 ≤ p ≤ m und n ≥ 3, beides gilt. Für p > m verlangt die Orientierung (m, n, p) nur 4 ≤ m ≤ p und n ≥ 3. In Lean braucht man dafür `tensorRank_transpose` bzw. die Permutationsinvarianz in allen drei Richtungen. Die symmetrische Fassung `stapleton_plus_one_symmetric` aus dem Paket deckt nach ihrem Namen genau das ab. Ihren Wortlaut habe ich nicht gelesen. (hergeleitet)

**Lücke in der Aussage bei m = n = 4.** In der Formulierung „n ≥ 4, m ≥ n“ steckt ⟨4,3,4⟩ ≥ 32. Dafür gibt es im Projekt keinen eigenen Weg: Fables (RI) braucht a(m − ψ) ≥ d, also m ≥ 5 (`fable-critical-pairs.md` §5.4), und die Restlisten beginnen bei m = 5. Bei ⟨4,4,4⟩ ≥ 36 gibt AG §2.1.3 Punkt 4 einen Satz in Klammern („derselbe Schluss liefert für m = 4 auch …“), den nach meinem Lesen niemand eigens gegengelesen hat. (hergeleitet)

## 2. Die Kette als gerichteter Graph

Pfeil A → B heißt „B benutzt A“. Der Graph zeigt den kürzesten vollständigen Weg. Ersatzwege stehen gestrichelt da: (MS4) und (MM) für L1–L3 sowie Weg A beim Schwellenrand.

```mermaid
graph TD
  R0[R0 B-044 Satz 2, Lean]
  R1[R1 S1-Rahmen, Lean]
  R2[R2 S1 7 / G+, Segre]
  R3[R3 DG, W, P+]
  R4[R4 12+, Schur, Q-out]
  R5[R5 HK+, P-sub, Q-inner]
  R6[R6 S2-Familie]
  R7[R7 BLOCK: Kneser linear]
  R8[R8 KD, K-DG, K-P+]
  R9[R9 Bereiche KD, K-DG]
  R10[R10 4,4,5 >= 44]
  R11[R11 Lückenkarte]
  R12[R12 KZ, KZ5, DK, KS, CH]
  R13[R13 CH*, Restlisten, L4]
  R14[R14 RT, RI, G1-G3]
  R15[R15 L1, L3, L2 ab 6]
  R16[R16 MS4, MM]
  R17[R17 Reduktion Schwellenrand]
  R18[R18 Weg A: Z, Q]
  R19[R19 Weg B: lineare Verschärfung]
  R20[R20 Peng-Wu, fremd]
  R21[R21 3,3,m plus eins, Lean]
  R22[R22 3,3,m Delta 0]
  R23[R23 3,3,m Delta 1]
  R24[R24 3,3,m Delta 2]
  END[Plus zwei]
  R1 --> R2 --> R3
  R1 --> R4 --> R5
  R3 --> R6
  R4 --> R6
  R5 --> R6
  R2 --> R8
  R3 --> R8
  R7 --> R8 --> R9
  R4 --> R9
  R8 --> R10
  R1 --> R10
  R1 --> R12
  R7 --> R12
  R12 --> R13
  R3 --> R13
  R5 --> R13
  R8 --> R13
  R13 --> R14
  R7 --> R14 --> R15
  R12 --> R15
  R13 -.-> R16 -.-> R15
  R8 --> R17
  R4 --> R17
  R17 --> R19
  R14 --> R19
  R17 -.-> R18
  R21 --> R22
  R16 --> R22
  R16 --> R23
  R7 --> R23
  R21 --> R23
  R12 --> R24
  R0 --> END
  R6 --> END
  R9 --> END
  R10 --> END
  R11 --> END
  R13 --> END
  R15 --> END
  R19 --> END
  R20 --> END
  R22 --> END
  R23 --> END
  R24 --> END
```

**Der gemeinsame Rahmen.** Alle Bereiche hängen an R1 und, außer der S2-Familie, an R7. Fast alle hängen an der Segre-Schicht R2/R3 über die Filter (7), (DG) und (K-DG). Ein Fehler im Rahmen träfe alle Bereiche zugleich. Darauf weist die Lesenotiz im Nachtrag vom 17.12., 19:15 hin. Der Prüfstand (`opus-pruefstand-lemmata.md`, 4 949 Einzelprüfungen ohne Verletzung) stützt S1 (5), (KD)/(BLOCK), (MS4) und (Q). Für (Z) und Δ ≥ 2 sagt er nichts. (übernommen)

### 2.1 Bausteine im Einzelnen

Je Baustein: Aussage, Datei, Autor, Leser, offene Vorbehalte. Die Urteile der Leser übernehme ich aus der Lesenotiz und aus `stand.yml`.

**R0, B-044 Satz 2.** (n+p)m + n − 1 ≤ R_K(⟨n,p,m⟩) für 4 ≤ n ≤ m, p ≥ 3. `ChallengePlusOne.lean`, `SolutionPlusOne.lean` auf `stufe17`. Status geprüft, gesetzt von Justus am 17.12.2026; liegt noch nicht auf `main`. Vorbehalt: keiner für „plus zwei“, außer dass der Merge nach `main` aussteht. (übernommen, `STATUS.md`)

**R1, Rahmen S1.** Normalform mit q_x = A_x/u, Stern, Multiplikationsbudget (3), Dualraum (4), Dualinklusion (5), Hauptungleichung (6), Zweikernbarriere (9)–(11), Gleichheitsfall, (12), (13), Büschel-Normalform §7. `chatgpt-stapleton-plus-eins.md` §§3–7, Autor ChatGPT. Gegengelesen von Opus (#1298, „trägt“) und Antigravity Hydrogen (#1303, „A–D tragen“), dazu in Lean bis auf (7). Vorbehalt: Lean beweist die Ausschlüsse für die Länge (n+p)m + n − 2 (e = d − 1). Für „plus zwei“ braucht man e = d. Welche Lean-Sätze schon in e parametrisiert sind, habe ich nicht im Einzelnen nachgesehen (§3). (übernommen; Vorbehalt hergeleitet)

**R2, S1 (7) bzw. (G1)/(G+).** Für w ≤ d − 1 gilt l ≥ d + a − 1 + (a − 1)w. Das ist (DG) mit v = 1. S1 §4.4 beweist es über einen gemeinsamen Nullpunkt gemischter Formen auf einer Multi-Segre-Varietät über K̄. Autor ChatGPT, Leser wie R1. Vorbehalt für Lean: Opus hat (7) in Stufe 17 durch (7w) und `coupling_bound` umgangen, Neon hat diese Abkürzung gegengelesen (#1369). Für „plus zwei“ wird die volle Form gebraucht: in (G+), (K-P+), den Restlisten und in L3 bei m = 5 (§4.3). (übernommen)

**R3, (DG), (W), (P+).** In der S1-Normalform gilt für 1 ≤ v ≤ m, w + v ≥ 0, v(w+v) ≤ d die Ungleichung l ≥ d + (a − v)(w + v). S2 §2.2, Autor ChatGPT. Gegengelesen nur von Opus (#1307): „trägt, nur Präzisierungen“. Opus fand dort auch, dass (DG) und (Q-out) für die S2-Familie beide nötig sind. Vorbehalt: Der Beweis benutzt die Kodimension determinantieller Orte und ein Vektorbündel über einer dichten offenen Teilmenge einer Komponente. In der Prosa ist das knapp skizziert (§5.1). (übernommen)

**R4, (12+), Schur-Filter, (Q-out).** (12+): verschärftes Restbudget bei e = d. (Q-out): Bei s > 0 gilt k + l ≥ d(d+3)/2 = Q_n − 1, über den äußeren quadratischen Preis. S2 §§2.1, 3.1, Autor ChatGPT, gelesen von Opus (#1307). Vorbehalt: nur ein Leser für S2 als Ganzes. Sol hat (12+), (DG) und (Q-out) als Eingänge benutzt, sie aber nicht eigens gegengelesen. (übernommen)

**R5, (HK+), (P-sub), (Q-inner).** Mehrkernschranken auf Teilräumen, S2 §3.2. Leser wie R4. Sie gehen als Filter in die Restlisten ein (`ch_luecken.py`, `hk_ok`). (übernommen)

**R6, S2-Familie.** (n+p)m + n für m ≥ n ≥ 6, ⌊(n−1)/2⌋ + 3 ≤ p ≤ n, und n = p = 5, m ≥ 5. S2 §4. Gelesen von Opus (#1307). Vorbehalt: nur ein Leser. Der Bereich liegt aber ganz in dem von (KD), das zwei Leser hat. Wer (KD) formalisiert, braucht R6 nicht gesondert. Die Fallrechnung von (KD) zitiert für a > ⌊d/2⌋ + 1 allerdings S2 §4 („Größere a ≤ d sind durch S2 §4 abgedeckt“, Sol §1). R6 bleibt also Eingang, als Familienrechnung. (hergeleitet)

**R7, (BLOCK).** Mirandola–Zémor, Lemma 2.7/2.10: Eine Unteralgebra von F^N hat eine Basis aus disjunkten 0/1-Projektoren. Satz 3.3: dim ST ≥ dim S + dim T − dim St(ST), ohne Bedingung an den Körper. Daraus folgt das Blockbudget Σ(d_ν − 1) ≤ Δ ≤ σ_w. Opus (#1370) hat den Wortlaut am Original nachgelesen, Sol (#1385) ebenfalls. Vorbehalt: fremder Satz, in Mathlib nicht vorhanden. Bei Δ = 0 genügt nach AG §2.1.1 Lagrange-Interpolation. (übernommen)

**R8, (KD) und (K-DG).** (K-DG): Bei 0 ≤ Δ ≤ d − 1 und w < d − Δ gilt l ≥ min(a(d − Δ), d − Δ + (a − 1)j), ebenso mit σ_w statt Δ. Daraus folgen (K-DG-Kette) σ_w ≥ d − l/a und der Filter (K-P+). `antigravity-stapleton-potential.md` §§2.1.1–2.1.2, Autor Antigravity Neon (#1365). Gegengelesen von Opus (#1370, „Kern trägt“, Reparatur des ungeraden Falls von (KD)) und Sol (#1385, „trägt mit Reparatur“: d = 5 Zweig u = 1, Ersatz bei d = 4, (G+) für a > d, Zweigwahl bei d = 4, Teilfall d = 4, a ≥ 4). Vorbehalt: Sols Reparaturen hat nur Sol gesehen (Lesenotiz, Nachtrag 16.12., 18:10). Schritt 4 benutzt dieselbe Segre-Inzidenz wie R2/R3. (übernommen)

**R9, Bereiche von (KD) und (K-DG).** AG §2.1.3 Punkte 1–3 mit m₀(n,p). Leser wie R8. Opus (#1370): „Die Formel für m₀ stimmt, die Schwellen sind scharf.“ Vorbehalt: Die Familienrechnung in (d, a) arbeitet mit rationalen Koeffizienten und Abrundungen. Sie ist für Lean gut geeignet, aber lang. (übernommen)

**R10, ⟨4,4,5⟩ ≥ 44.** AG §2.1.3 Punkt 4: Es bleibt ein einziges Profil (u, δ, q, l, k, h, w) = (0, 1, 4, 7, 5, 9, 1), das S1 §7.3 ausschließt. Leser Opus (#1370; nach ihm braucht der Schluss Satz 3.3) und Sol (#1385, „trägt“). Vorbehalt: `opus-machbarkeit-plus-eins-paket.md` beschreibt einen Weg ohne Kneser, über `delta_one_false`. Das ist ungeprüft und widerspricht der Gegenlesung #1370. Die Übertragung von §7.3 auf a = 3 steht in der Kdg-Gegenlesung §4.1 und bei Sol §3, in Lean gibt es §7.3 nur für (d, a) = (3, 2). (übernommen)

**R11, Lückenkarte.** Alle Lücken liegen bei 3 ≤ p ≤ n ≤ m, und zwar L1 bis L6, wie in der Tabelle in §1. `opus-plus-zwei-ueberall.md` §1 (Opus, #1474), Skript bis Dimension 60, nicht abgelegt. Vorbehalt: Die Abdeckung ist durch das Skript gestützt und vom Begleitchat an Einzelfällen nachgerechnet, aber nicht eigens gegengelesen. Für Lean ist sie die Zusammensetzung (R25) und ergibt sich dort von selbst. (übernommen)

**R12, (KZ), (DK), (KS), (CH).** (KZ): Zerlegung des Punktschnitts in a Kanäle über den Dualrest B_*, mit (KZ) 5: Bei B_* = 0 sind ρ, l, k, δ, q, h durch a teilbar. (CH): (a − 1)B_* ≥ ad − ρ. (KS) für ⟨3,3,m⟩. `fable-delta-positiv.md` §§2–5, 7, Autor Fable (#1478). Gegengelesen von Opus (#1483, alle sieben Punkte tragen) und Neon (#1484, nur der Kern; zwei Anmerkungen zur Formulierung von (KZ) 5, eine Darstellungslücke im asymptotischen Abschluss von (DK)). (übernommen)

**R13, (CH*), Restlisten, L4.** (CH*) δ + σ_w + (d − 1 − 1/(a−1))u + ((d−2)/2 − 1/a)q ≤ d. Die Restprofile von L1, L2, L3 für alle m, mit Stabilisierung ab M*. L4: R_K(⟨6,3,m⟩) ≥ 9m + 6 für m ≥ 6. `opus-ch-luecken.md`, Autor Opus (#1492). L4 gegengelesen von Opus (#1497, gleiches Modell wie der Autor) und Neon (#1501). Die Restlisten hat der Begleitchat durch erneutes Ausführen der Skripte bestätigt. Opus #1497 hat sie nur teilweise nachgerechnet: Der Ausschluss für k = 5 und S1 §7.3/§7.4 blieben offen. Vorbehalt: Die Restlisten sind Programmausgaben. Eine Prosafassung der Aufzählung gibt es nur für die Stabilisierung (§2 dort). (übernommen)

**R14, (RT) und (RI).** (RT): a·k(I) ≤ rk pr_I(B) ≤ rk F_x ≤ ρ für Koordinatenmengen I, auf denen q_x verschwindet. (RI): B_* ≥ a(m − ψ) + min(d, a(m − ψ)). §5.3: Schranken für den rechten Träger ψ aus den Blöcken. `fable-critical-pairs.md` §§5.1–5.3, Autor Fable (#1535). Gegengelesen von Sol (OpenRouter, Punkte 1–4 und 6 tragen) und Neon (#1540). Vorbehalt Sol: Die Fallaufzählung aus (BLOCK) schließt bei Δ > 0 die leere Blockliste nicht aus. Den Fall deckt (G1) ab. (übernommen)

**R15, L1, L3, L2 durch (RT)/(RI).** R_K(⟨4,3,m⟩) ≥ 7m + 4 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für m ≥ 5, R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6. Fable §5.4. Sol: trägt, eine Darstellungslücke. Neon (#1540): trägt mit Lücke. Das L1-Profil (3, 0, 0, 6, 6, 12, 3) mit u = 3 erfüllt κ ≤ d − 1 nicht. Neon schließt es über (KZ) 5 und S1 (10): m ≥ m + 2. Diese Ergänzung hat Opus gegengelesen (#1551). Vorbehalt: Die Literaturwache für 7m + 4 und 8m + 5 ist nach `stand.yml` offen. (übernommen)

**R16, (MS4) und (MM).** (MS4): Bei Δ = 0 gilt a·m − j ≤ a·B_*. (MM): Mehrschnitt mit Quotient nach der Wahl zweier generischer Schnitte. Dot. Gegengelesen von Opus (#1497, #1507) und Neon (#1498, #1506). Für L1–L3 ist das ein zweiter Weg, für ⟨3,3,m⟩ wird (MM) gebraucht. (übernommen)

**R17, Reduktion im Schwellenrand.** In L5/L6 bleibt nur (u, q, l, s) = (0, 0, d, 0), k = am, ⌈(am − d)/(d − 1)⌉ ≤ δ ≤ δ_max. `opus-plus-zwei-ueberall.md` §3. Die Reihenfolge ist (K-P+) → u = 0 → (Q-out) → s = 0 → (1) → δ ≥ a → (K-P+) → q = 0. Opus' erste Fassung hatte s = 0 ohne (K-P+) begründet. Leser: Opus #1513 (dasselbe Modell wie der Autor), Neon #1514 für L5 und #1540 für L6. (übernommen)

**R18, Weg A.** Zielhyperebene D', Pool (Z), Teilrückkehrraum H_η mit dim ≥ d + 2 − δ, (Q) gewichteter quadratischer Preis, Verkürzung. Der Widerspruch ist C(⌈d/2⌉ + 4, 2) > 3d. `chatgpt-schwellenrand.md` (Dot). Gegengelesen von Opus (#1513) und Neon (#1514). (Q) in Charakteristik 2 über die Hasse-Schmidt-Ableitung hat nur Neon gelesen (#1540). (übernommen)

**R19, Weg B.** Bei ρ = d < am gilt a·k_ν ≤ d_ν, also ψ ≤ ⌊j/a⌋. Dann gibt (RI) (a − 1)(m + w) ≤ 0, ein Widerspruch. `chatgpt-rt-verschaerfung-l5-l6.md` (Dot). Gegengelesen nur von Opus (#1551, „trägt“). Vorbehalt: nur ein Leser. Tragende Eingänge sind w ≤ 1 − a aus S2 (G+), Δ ≤ σ_w < d und j_ν ≥ d_ν. (übernommen)

**R20, Peng–Wu.** R(⟨3,4,4⟩) ≥ 32 und R(⟨4,4,4⟩) ≥ 37 über jedem Körper, Theorem 1.1, mit Yangs R(⟨2,3,4⟩) = 20 als Eingang. Fremd, vom Projekt nicht gegengelesen, nicht in Lean. (übernommen, `lit/WACHE.md`)

**R21, ⟨3,3,m⟩ plus eins.** 6m + 2 ≤ R_K(⟨3,3,m⟩) für m ≥ 5, mit Bilanz g + 2ε₁ + 2Δ + t₁ = 8 (bei Länge 6m + 2), dünner Rückkehr (AS), (MAC2), Lemma A und Lemma B. `erkundung/fable-333-plus-eins.md` (Fable, #1392), gegengelesen von Neon (#1396), in Lean auf `stufe17` (B-044). (übernommen)

**R22, ⟨3,3,m⟩, Δ = 0.** Kürzung eines gewöhnlichen Blocks auf einer Ebene in seinem Annullator, dann (MM): m ≤ 3t ≤ 15. `chatgpt-333-schwelle-16.md` §1 (Dot). Gelesen nur von Neon (#1540). (übernommen)

**R23, ⟨3,3,m⟩, Δ = 1.** Drei Schritte von Dot: die Blockschranke, nach der die rechten Faktoren auf dem Block V*⊗U* aufspannen (Schwelle 28, §3); die Determinante auf einer Ebene durch die Nullrichtung, mit einem Büschel von 8 × 8-Matrizen, das über K̄ singulär wird (Schwelle 18, §2); die Rückkehrbilanz (R) 2k ≤ rk F_x ≤ h (Schwelle 16, §2). Leser: 28 Opus (#1518, „trägt“, Lücke bei der Zwischenschwelle 19: Parität und Rundung), 18 und 16 nur Neon (#1540). Nach `chatgpt-333-unter-28.md` §2 fällt Δ = 1 ab 18 „ohne Lemma B erneut zu brauchen“. Ob die Hüllenfassung von Lemma B im Weg ab 16 noch irgendwo eingeht, habe ich nicht bis ins Letzte verfolgt. (übernommen; Vorbehalt hergeleitet)

**R24, ⟨3,3,m⟩, Δ = 2.** (KS): Es gibt keinen Punktschnitt mit (t′ = 0, g ≤ 4) oder (t′ = 1, g ≤ 3). Mit der Ein-Kanal-Zählung in (DK) gilt das ab m = 11. Fable §§4–5 (Opus #1483, Neon #1484), Ein-Kanal-Fassung von Dot (`chatgpt-333-unter-28.md` §3), gelesen von Neon (#1540). (übernommen)

**Zusammensetzung ⟨3,3,m⟩ ab 16.** g ≤ 2 fällt ab m = 7 (Lean). Δ ≥ 3 erzwingt g ≤ 2 über die Bilanz. Für g ≥ 3 fallen Δ = 0 (R22), Δ = 1 (R23) und Δ = 2 (R24) jeweils ab 16 oder früher. (übernommen, `fable-delta-positiv.md` §6.1, `chatgpt-333-schwelle-16.md` §3)

## 3. Was schon in Lean liegt und was sich wiederverwenden lässt

**Bestand.** Auf `stufe17` liegen unter `lean/YangBounds/` die Module `PlusOne*` (Rahmen S1) und `ThreeThree*` (⟨3,3,m⟩ plus eins), dazu `ChallengePlusOne.lean`, `SolutionPlusOne.lean` und `comparatorPlusOne.json`. In der Erkundung umfasst `erkundung/format-npm/lean/paket-stapleton/` 10 487 Zeilen, davon `PlusOne*` 4 863 und `ThreeThree*` 5 624. Alles baut ohne `sorry`, nur mit den Standardaxiomen (`bericht.md`, `bericht-333.md`). Auf `main` liegt nichts davon. (hergeleitet aus Dateiliste und `wc -l`; übernommen aus den Berichten)

| Lean (Paket `stapleton`) | Inhalt | Nutzen für „plus zwei“ |
|---|---|---|
| `PlusOneFrame`, `PlusOneNormal`, `PlusOneBasis` | Objekte, (SN), Lemma 8, Lemma 14, Stern, Basisinvarianz | direkt |
| `PlusOneBudget`, `PlusOneDual` | (3), (4), (5), B_* ≥ 0, (6) | direkt, (6) mit e = d neu ansetzen |
| `PlusOneGeneric`, `PlusOneQuadric`, `PlusOneBarrier` | generischer Punkt, (9), gewichtete Quadriken, Zweikernbarriere, (10), (11) | direkt; Vorlage für (Q-out), (Q) und die Rückkehrbilanz |
| `PlusOneSlice`, `PlusOneExclusion` | (7w), (8), (12), (13), Ausschluss (d,a) ≠ (3,2) | (12), (13) für (12+); der Ausschluss selbst gilt für e = d − 1 |
| `PlusOneLast` | §7 Büschel-Normalform, ⟨4,3,m⟩ | §7.3/§7.4 bei (d,a) = (3,2) direkt; für ⟨4,4,5⟩ auf a = 3 übertragen |
| `PlusOneEnd`, `PlusOneConsequences` | Übergang zum unendlichen Körper, Auffüllen auf r ≥ (n+p)m, Transposition, symmetrische Fassung | direkt für die Umorientierung und den Endsatz |
| `ThreeThreeChain`, `ThreeThreeBalance`, `ThreeThreeClosure`, `ThreeThreeHalf` | (MAC2), (L12), (K), Bilanz, (AS), Hälfte g ≤ 2 | direkt für ⟨3,3,m⟩, Bilanz mit Länge 6m + 2 |
| `ThreeThreeLemmaA`, `ThreeThreeLemmaB`, `ThreeThreeLink*` | Lemma A, Lemma B, Zeilenraumschranke, Karte P = p/p₀ | Muster für (MM) und für Schnitte an zwei generischen Punkten |

**Was fehlt, grundsätzlich.**

- **Länge e = d.** Die Ausschlusssätze sind für die Länge (n+p)m + n − 2 gebaut. Viele Aussagen (Stern, (4), (5), (9)–(11)) hängen nach S1 nicht von e ab. (6), (8), (12), (13) enthalten e ausdrücklich (Opus #1307, §0). Wie weit die Lean-Fassungen schon in r bzw. e parametrisiert sind, habe ich nicht nachgesehen. Ich schätze die Anpassung auf mittel. (hergeleitet, Schätzung)
- **Mathlib.** Nach `opus-machbarkeit-plus-eins-paket.md` §2 hat Mathlib keinen linearen Kneser, keinen projektiven oder multiprojektiven Dimensionssatz und keine Segre-Varietät als Objekt mit Dimensionstheorie. (übernommen)

## 4. Aufwand

### 4.1 Je Baustein

Die Zeilenzahlen sind grobe Schätzungen. Wo `opus-machbarkeit-plus-eins-paket.md` eine Zahl hat, übernehme ich sie und kennzeichne das.

| Nr. | Aufwand | Zeilen (grob) | Begründung |
|---|---|---|---|
| R1′ (Länge e = d) | mittel | 300–800 | Neuansatz von (6), (8), (12), (13) mit e = d; Arithmetik mit `omega`/`nlinarith` |
| R2 | groß | 1 500–3 000 (übernommen, Segre bi- und trilinear) | Segre-Teilring, 2 × 2-Minoren als Kern, projektiver Dimensionssatz über K̄; Mathlib hat dafür Krull-Dimension und Noethersches, aber keinen fertigen Satz |
| R3 | groß, sehr hohes Risiko | zusätzlich 1 500–3 000 (übernommen) | Kodimension determinantieller Orte, Vektorbündel auf einer offenen Menge; (W) und (P+) danach klein |
| R4 | mittel | 400–700 | (Q-out) 250–400 (übernommen), Vorlage `quadric_injective`; (12+) klein aus (12), (13); Schur-Filter klein |
| R5 | mittel | 400–900 | Mehrkernschranken, Vorlage `multi_kernel_bound`; Fallunterscheidung über d₀ |
| R6 | mittel | 500–1 500 je Familie (übernommen) | Ungleichungen in d, a mit Abrundung; zwei Familien |
| R7 | groß | 800–1 500 Satz 3.3 (übernommen); 150–300 Lemma 2.7 (übernommen) | e-Transformation, Endlichkeit von Unteralgebren, Behandlung endlicher Körper über K(t) |
| R8 | mittel | 400–900 | Blockzerlegung, greedy Blockauswahl, Inzidenz (aus R2), (K-DG-Kette), (K-P+) |
| R9 | mittel bis groß | 800–2 000 | drei Bereiche mit m₀(n,p), Abrundungen, viele Randfälle (d = 4, a > d) |
| R10 | klein bis mittel | 200–400 (übernommen) | §7.3 auf a = 3 übertragen, ein Profil |
| R12 | mittel bis groß | 800–1 500 | Kanalmoduln, Teilbarkeit (KZ) 5, (CH); (DK) und (KS) mit Polynombildräumen |
| R13 | groß | 1 000–2 500 | L4 allein klein (300–500); Restlisten verlangen alle Filter als Lean-Sätze, eine endliche Aufzählung (`decide`) bis M* (41, 21, 13) und die Stabilisierung für m ≥ M* |
| R14 | mittel | 600–1 200 | Brent-Gleichung an Koordinatenmengen, Projektionsränge, Block-Kombinatorik (G1)–(G3) über (BLOCK) |
| R15 | klein bis mittel | 200–500 | Tabelle §5.4 als Ungleichungen; Profil u = 3 über (KZ) 5 und (10) |
| R16 | (MM) mittel | 500–1 000 | nur für ⟨3,3,m⟩ nötig; Vorlage `ThreeThreeLink*` |
| R17 | klein bis mittel | 300–600 | Ungleichungskette mit rationalen Koeffizienten, auf R8 und R4 |
| R18 | mittel | 600–1 200 | (Z), Teilrückkehrraum, (Q) über Hasse-Schmidt in Char. 2, Verkürzung; nur nötig, wenn R19 nicht trägt |
| R19 | klein | 200–400 | auf R14; zwei Ungleichungen und ein ganzzahliger Widerspruch |
| R20 | unbekannt | – | Peng–Wu ist rechnergestützt und hängt an Yang R(⟨2,3,4⟩) = 20; ich empfehle, die Fälle aus der Lean-Aussage zu nehmen |
| R22 | mittel | 400–800 | Kürzung eines Blocks, (MM) mit zwei Schnitten |
| R23 | groß | 1 500–3 000 | Blockschranke über rohe Faktoren, Ebene durch die Nullrichtung, Einbettung in K̄ mit zwei generischen Schnitten, Determinante eines 8 × 8-Büschels, (R); viele ganzzahlige Grenzfälle (19, 20, 27, 28) |
| R24 | mittel bis groß | 800–1 500 | (KS) mit (INV) und Ein-Kanal-(DK) |
| R25 | klein | 200–500 | Fallverteilung nach Orientierung, Aussagen- und Lösungsdatei nach dem Muster von Stufe 17 |

**Summe, ganze Aussage.** Etwa 12 000 bis 27 000 neue Zeilen, ohne R18 und ohne R20. Zum Vergleich: B-044 brauchte für Stapleton plus eins etwa 4 900 und für ⟨3,3,m⟩ plus eins etwa 5 600 Zeilen, verteilt auf rund zehn Läufe. Bei 300 bis 600 Zeilen je Lauf wären das 25 bis 60 Läufe. Davon entfallen 3 000 bis 6 000 Zeilen auf die Segre- und Determinantenschicht, bei der ich nicht sicher bin, dass sie in vertretbarer Zeit überhaupt gelingt. (hergeleitet, Schätzung)

### 4.2 Die teuersten Bausteine

1. **Segre-Schicht R2 und R3** (projektiver Dimensionssatz, Segre-Inzidenz, Kodimension determinantieller Orte). Sie trägt (7), (G+), (DG), (W), (P+), (KD) und (K-DG) und damit die S2-Familie, alle (KD)/(K-DG)-Bereiche, ⟨4,4,5⟩, die Reduktion des Schwellenrands und die Restlisten. Opus hat schon für Stufe 17 davon abgeraten (`opus-machbarkeit-plus-eins-paket.md` §2.2). (übernommen, hergeleitet)
2. **Profilmaschine R13** (Restlisten). In der Prosa sind sie ein Skript mit etwa 20 Filtern. In Lean muss jeder Filter ein Satz sein, und die Aufzählung muss für alle m gelten. Dafür braucht es eine Stabilisierung ab M* und einen endlichen Nachweis darunter. (hergeleitet)
3. **Δ-Kette bei ⟨3,3,m⟩, R22 bis R24.** Viele kurze, geometrische Schritte über K̄ und an zwei generischen Punkten. Dazu kommen ganzzahlige Grenzfälle, bei denen die Prosa schon einmal eine Lücke hatte (Schwelle 19, Opus #1518). (hergeleitet)

### 4.3 Abzählprobe: Gehen L1 bis L3 ohne Segre?

**Frage.** (RT) und (RI) sind lineare Algebra mit der Brent-Gleichung und (BLOCK). Sie brauchen keine Segre-Inzidenz. Die Restlisten, auf die Fable sie anwendet, stammen aber aus Filtern, unter denen (7)/(G1), (DG), (W), (P+) und (K-DG) sind. Fallen die Restprofile auch dann, wenn man diese fünf Filter weglässt? (hergeleitet)

**Rechnung.** Ich habe `ch_luecken.py` aus `opus-ch-luecken.md` Anhang A unverändert übernommen. Dazu habe ich eine Aufzählung geschrieben, die dieselbe Schleife ohne (7)/(G1), (DG), (W), (P+) und (K-DG) durchläuft. Behalten sind S1 (1), (2), (4), (6), (10), (12+), (Q-out), Schur, (HK+)/(P-sub)/(Q-inner), dann (CH), (KZ) 5 und S1 §7.3/§7.4. (KZ-Q) habe ich nicht verwendet. Auf das Ergebnis habe ich die Prüfung aus `fable-critical-pairs.md` Anhang B angewandt (κ ≤ d − 1, Blöcke mit Σ(d_ν − 1) ≤ Δ ≤ σ_w, Schranke für ψ, (RI)). Bereich: L1 und L3 für 5 ≤ m ≤ 45, L2 für 6 ≤ m ≤ 45, also über M*. Ein Lauf ließ alle fünf Filter weg, ein zweiter behielt (W). Beide gaben dasselbe Ergebnis:

| Lücke | was ohne die Segre-Filter übrig bleibt | wie es fällt |
|---|---|---|
| L1 ⟨4,3,m⟩ | nur das Profil (3, 0, 0, 6, 6, 12, 3) mit κ = 3 > d − 1, für jedes m | Neons Ergänzung über (KZ) 5 und S1 (10) (#1540, gelesen von Opus #1551), ohne Segre |
| L3 ⟨5,3,m⟩ | nur (0, 2, 0, 4, 10, 14, 0) bei m = 5; (RI) schließt es nicht (σ_w = 2, B_* = 4) | im vollen Filter durch S1 (7); ohne Segre ein offener Einzelfall |
| L2 ⟨4,4,m⟩, m ≥ 6 | nichts | – |

Lässt man zusätzlich (HK+)/(P-sub)/(Q-inner) weg (Lauf mit (W)), kommen in L1 drei weitere Profile mit u = 3 und B_* = 0 hinzu: (3, 0, 4, 10, 6, 14, 5), (3, 0, 8, 14, 6, 16, 7), (3, 0, 12, 18, 6, 18, 9). Ob Neons Argument sie ebenso trifft, habe ich nicht nachgerechnet. Es benutzt k = 6, B_* = 0 und (KZ) 5, und diese drei Werte stimmen hier auch. (Rechnung)

**Lesart.** Die Probe deutet darauf hin, dass ⟨4,3,m⟩ ≥ 7m + 4 (m ≥ 5), ⟨5,3,m⟩ ≥ 8m + 5 (m ≥ 6) und ⟨4,4,m⟩ ≥ 8m + 4 (m ≥ 6) ohne die Segre-Schicht auskommen. Benutzt würden dann nur R1, R1′, R4, R5, R7, R12 (nur (KZ) 5 und (CH)), R14 und R15. Das ist eine Abzählung auf ganzzahligen Profilen und kein Beweis. Sie hängt daran, dass alle übrigen Filter selbst ohne Segre beweisbar sind. Bei (Q-out), dem Schur-Filter und (KZ) habe ich das nicht im Einzelnen nachgesehen. Vor einer Lean-Planung sollte jemand die Probe mit abgelegtem Skript wiederholen und die Abhängigkeiten der verbliebenen Filter einzeln nachlesen. (hergeleitet, offen)

### 4.4 Teilaussagen mit deutlich weniger Aufwand

| Variante | Inhalt | braucht | Schätzung | Bemerkung |
|---|---|---|---|---|
| A | ⟨4,3,m⟩ ≥ 7m + 4 für m ≥ 5; ⟨4,4,m⟩ ≥ 8m + 4 und ⟨5,3,m⟩ ≥ 8m + 5 für m ≥ 6 | R1, R1′, R4, R5, R7, R12 (Teil), R13 (nur Aufzählung für drei Formate), R14, R15, R25 | 4 000–8 000 Zeilen | ohne Segre nach §4.3; Kneser bleibt (R7), solange (BLOCK) nicht für Δ ≤ 2 elementar zu haben ist; ⟨5,3,5⟩ bräuchte S1 (7) oder ein eigenes Argument |
| A′ | wie A, nur L1 und L3 | wie A ohne a = 3 | 3 500–7 000 Zeilen | L2 kostet wenig zusätzlich |
| B | ⟨3,3,m⟩ ≥ 6m + 3 für m ≥ 16 | R21 (vorhanden), R7, R12 (KZ, DK, KS), R16 (MM), R22–R24 | 4 000–8 000 Zeilen | keine Segre-Schicht nach den Quellen; aber zwei Schwellen (18, 16) mit nur einem Leser |
| C | „plus zwei“ nur für große m | – | kaum billiger | große m sparen den Schwellenrand und die kleinen m in L1/L3, aber nicht die Segre-Schicht für (K-DG) und die Familien |
| D | ganze Aussage | alles | 12 000–27 000 Zeilen | siehe §4.1 |

Am meisten verspricht nach meiner Einschätzung Variante A, wenn die Probe aus §4.3 hält. Sie ist ein eigenständiger Satz mit drei kleinen Formaten über jedem Körper, jeweils zwei über B-044. Zu ⟨4,4,m⟩ ≥ 8m + 4 fand die Literaturwache keinen externen Treffer (`chatgpt-literaturwache-plus-zwei.md`). Für 7m + 4 und 8m + 5 ist die Wache offen. Variante B ist von der Mathematik her unabhängig von A, braucht aber dieselben Teile R7 und R12. Zusammen kämen A und B wohl auf 6 000 bis 12 000 Zeilen, weil sie sich R7 und R12 teilen. (hergeleitet, Schätzung)

**Zu m = n = 4.** Für jede Lean-Fassung empfehle ich, (n, p, m) = (4, 3, 4) und (4, 4, 4) aus der Aussage zu nehmen. Das geht etwa mit m ≥ max(n, 5), oder man nennt die beiden Fälle als Ausnahme. Sonst hängt der Satz an Peng–Wu (R20). (hergeleitet)

## 5. Risiken

### 5.1 Stellen, an denen die Prosa für eine Formalisierung zu dünn ist

- **(DG), S2 §2.2, und (K-DG) Schritt 4.** Die Kodimension determinantieller Orte wird über eine Parametrisierung des Rangstratums begründet. Danach folgen „über einer dichten offenen Menge einer Komponente … ein Vektorbündel“ und der projektive Dimensionssatz. Für Lean fehlt jeder dieser Schritte als Satz. Zu klären ist auch, über welchem Körper die Inzidenz lebt: F = K(z), dann F̄. (hergeleitet)
- **S1 §4.4, Multi-Segre-Fassung von (7).** Wie bei (DG). In Stufe 17 wurde (7) umgangen, nicht formalisiert. (übernommen)
- **Restlisten (R13).** Die Prosa begründet nur die Stabilisierung ab M*. Die Aufzählung darunter ist Programmausgabe. Teile der Filter, zum Beispiel `hk_ok` mit der Wahl von d₀, sind nur im Code genau festgelegt. (hergeleitet)
- **(KZ) 5 und (DK).** Neon (#1484) nennt zwei Formulierungsanmerkungen zu (KZ) 5 und eine Darstellungslücke im asymptotischen Abschluss von (DK). (übernommen)
- **Fable §5.4.** Darstellungslücke bei Δ > 0 ohne Ausnahmeblock (Sol), dazu das L1-Profil mit u = 3, das erst Neon geschlossen hat. (übernommen)
- **Reduktion R17.** Die Reihenfolge der Schlüsse wurde erst in den Gegenlesungen festgelegt. Die Ungleichungen haben rationale Koeffizienten, die Fallgrenzen hängen von a ab (a = 2 gegen a ≥ 3). (übernommen)
- **⟨3,3,m⟩, Schwellen 28, 18, 16.** Die Zwischenschwelle 19 folgte nicht aus der angezeigten stetigen Ungleichung (Opus #1518). Die Schritte „dieselbe konstante Hülle beider Kopien“, „(P) über K̄“ und „(R) mit C₀ ⊆ ker F_x“ hat der Begleitchat nur gelesen, nicht gegengelesen. Neon hat sie gegengelesen (#1540). (übernommen)
- **Generische Punkte und Spezialisierung.** Viele Schritte arbeiten an „generischen“ Schnitten über K(z₁, z₂) und schließen dann über das Verschwinden von Minoren als Polynome. Das hat Lean für S1 schon geleistet (E3). Für zwei generische Schnitte und Einbettungen in K̄ ist es neu. (hergeleitet)

### 5.2 Eingänge, die nur ein Leser gesehen hat

| Eingang | Leser | Gebraucht in |
|---|---|---|
| S2 als Ganzes ((12+), (DG), (Q-out), (HK+), S2-Familie) | Opus #1307 | fast überall |
| Sols Reparaturen an (KD)/(K-DG) (d = 5, u = 1; d = 4; (G+) für a > d; d = 4, a ≥ 4) | Sol #1385 | R8, R9 |
| Opus' Reparatur des ungeraden Falls von (KD) | Opus #1370; Sol liefert für (KD) eigene Ergänzungen | R8, R9 |
| Weg ohne Kneser für ⟨4,4,5⟩ (`delta_one_false`) | niemand | nur falls R10 ohne R7 gebaut werden soll |
| Restlisten #1492 als Aufzählung | Begleitchat (Skript), Opus #1497 teilweise | R13, R15 |
| (CH*) und L4 | Autor Opus; Leser Opus #1497 und Neon #1501 | R13 |
| Reduktion L6 | Autor Opus; Leser Opus #1513 und Neon #1540 | R17 |
| Lineare Verschärfung L5/L6 (Weg B) | Opus #1551 | R19 |
| (Q) in Charakteristik 2 | Neon #1540 | R18 |
| ⟨3,3,m⟩ Schwelle 28 | Opus #1518 | R23 |
| ⟨3,3,m⟩ Schwellen 18 und 16, Ein-Kanal-(DK) | Neon #1540 | R22–R24 |
| Lückenkarte als Abdeckung | Begleitchat (Skript) | R11 |
| ⟨4,4,4⟩ ≥ 36 aus (K-DG) | niemand eigens | nur ohne Peng–Wu |

Bei R13 und R17 hat dasselbe Modell geschrieben und einmal gelesen. Der zweite Leser kam von einem anderen Anbieter. (übernommen)

### 5.3 Weitere Risiken

- **Gemeinsamer Rahmen.** Ein Fehler in S1, S2, (BLOCK) oder in der Profilreduktion träfe alle Bereiche zugleich. Obergrenzen aus Katalogen können das nicht aufdecken, weil sie weit über den Schranken liegen. Lean würde es aufdecken. (übernommen)
- **Neuheit.** Die Literaturwache für 7m + 4, 8m + 5 und den Schwellenrand ist offen. In den S2- und (KD)-Bereichen überdecken Bläser 1999 (quadratisch, mit Substitution) und, nur in Charakteristik 0, Landsberg Teile (`opus-plus-zwei-ueberall.md` §2). Eine Einreichung müsste die Neuheit bereichsweise formulieren. (übernommen)
- **Lean-Plan nach Stufe 17.** Der Rahmen liegt auf `stufe17`, nicht auf `main`. Eine neue Formalisierung baut sinnvollerweise auf dem portierten Stand auf, also nach dem Merge. (hergeleitet)

## 6. Offenlegung

- Geändert habe ich nur diese Datei. Die Skripte aus §4.3 liegen nur im Arbeitsverzeichnis der Sitzung, weil der Auftrag eine Datei vorsieht. Kern der Änderung gegenüber `ch_luecken.py`: In `profiles` fehlen die Zeilen zu (7)/(G1), (DG), (W), (P+) und (K-DG). Auf die Überlebenden nach `level` (ohne die Stufen CH, KZ5, S1par7) wird die Schleife aus `fable-critical-pairs.md` Anhang B angewandt. (hergeleitet)
- Unter `versuche/` habe ich nichts abgelegt. Ich habe keinen Ansatz verfolgt, der gescheitert wäre. (hergeleitet)
- Die Zeilenschätzungen sind Schätzungen. Wo sie aus `opus-machbarkeit-plus-eins-paket.md` stammen, steht „übernommen“. Diese Datei ist ebenfalls ungeprüft. (hergeleitet)
- Aus dem Projektgedächtnis wurde mir nichts zu Prüfurteilen oder Befunden eingeblendet. (hergeleitet)
