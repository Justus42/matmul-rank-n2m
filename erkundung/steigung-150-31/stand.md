Außerhalb der Stufen, ungeprüft, kein Status.

# Landkarte der Erkundung: Länge ⌈(24m+2)/5⌉ und Steigung für ⟨3,2,m⟩

Die Datei beruht auf `main` bei `541f4fedafe5d326961731061ce8b685e7a14ee4` (Merge von PR 427; enthält auch PR 424 und 425) und auf den Dateien aus PR 423 vom Zweig `origin/codex/astra-lage-gegenlesung` (Kopf `d09dac69843601cbc180c114768faa664b6f9bc1`). Sie sammelt und ordnet, sie bewertet keine Mathematik. Widersprechen sich zwei Dateien, stehen beide Stellen da (Abschnitt 7), ohne Entscheidung.

**Kürzel.** Alle Pfade liegen unter `erkundung/steigung-150-31/`, sofern nicht anders angegeben. `Q/` = `quadratisch/`, `L/` = `lean/`, `pr-X` = `quadratisch/pruefung-X.md`, `Z.` = Zeile, `§` = Abschnitt der genannten Datei. „Chat" = Begleitchat außerhalb des Projekts, der die `pruefung-*.md` geschrieben hat (eigene Angabe der Dateien: von Hand gelesen oder nachgerechnet, kein Lean-Lauf). `AL4/` = `erkundung/astra-lage-4/` (nicht auf `main`, siehe unten), `AR/` = `erkundung/astra-rangschranke/`, `Q/chatgpt-18` = `Q/chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, `pr-m10-korrektur` = `Q/pruefung-m10-korrektur.md`.

**Quellen nicht auf `main`.** `erkundung/astra-lage-4/` (`bericht.md`, `gegenlesen.md`, `geruest.md`, `schluss.md`) liegt noch nicht auf `main`: PR 423 ist offen (REST-Abfrage zum Zeitpunkt der Aktualisierung). Der Auftrag nannte PR 423 als in `main` enthalten; das Verzeichnis fehlt dort. Die vier Dateien wurden vom Zweig `origin/codex/astra-lage-gegenlesen` gelesen (`git show origin/codex/astra-lage-gegenlesen:<Pfad>`). Ihre Kopfzeilen nennen kein Modell; `Q/chatgpt-18` und `pr-m10-korrektur` bezeichnen `AL4/gegenlesen.md` und `AL4/schluss.md` als Astras Gegenlesung bzw. Schluss. `erkundung/astra-rangschranke/` (`pruefung.md`, `openrouter/antwort.md`) liegt seit PR 424 auf `main`. Zusätzlich wurden `Q/gegenlesen-astra.md` (zu 606/125) und `gegenlesen-astra.md` (zu 150/31, bewegter Rahmen) herangezogen, nur Überschriften und Ergebnisabsätze; beide stehen nicht in der Quellenliste des Auftrags, ihre Kopfzeilen nennen kein Modell, der Dateiname nennt Astra.

**Gelesen.** `restliste/aufzaehlung.txt`, `restliste/bericht.md`; alle 13 `Q/pruefung-*.md`, `Q/pruefnotiz.md`, `pruefnotiz.md`; `Q/antigravity-gegenlesen-m16.md` (Tabellen, §3, Ausgabe), beide `gegenlesen-astra.md`; von den Antworten nur Überschriften, Ergebnis-/Statusabsätze und die Definitionsstellen der Kennzeichen (grep) in `uebergabe-chatgpt.md`, `Q/chatgpt-1…17`, `Q/gemini-9…16`, `../astra-lage-3/antwort.md` (+ `zwischenstand.md`); `L/bericht*.md`, `L/paket-*/bericht-*.md`, Satzköpfe der Lean-Dateien; README „Exploratory results". Neu gelesen: `AL4/gegenlesen.md` (alle Urteilszeilen „hält" / „Lücke" / „Fehler"), `AL4/schluss.md` (ganz), `AL4/geruest.md` (Überschriften, Anfang), `AL4/bericht.md` (Überschriften); `AR/pruefung.md` (ganz), `AR/openrouter/antwort.md` (Ergebnis, Definitionsstellen, Abschnitt „offen"); `Q/chatgpt-18` (Überschriften, §0, A3, Teil B), `pr-m10-korrektur` (ganz).

## 1. Ziel

| | Aussage | Quelle |
|---|---|---|
| (a) | Für alle m soll R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ + 1 gelten („Yang + 1"). Yang: R ≥ ⌈(24m+2)/5⌉ für m ≥ 3 über jedem Körper (arXiv:2609.14393 v3, Steigung 24/5 = 4,800). In Lean (Charakteristik ≠ 2): `24 * m + 7 ≤ 5 * tensorRank K 3 2 m` für 17 ≤ m (Paket 9). | `Q/pr-invariant-m9.md` §3; `L/paket-9/SolutionYangPlusOne.lean`; README |
| (b) | Bei m = 10, 11 ist Yang = 49, 54; „Yang + 1" hieße R = 50 = 5m bzw. 55 = 5m. (Angabe aus dem Auftrag; in den gelesenen Dateien steht die Obergrenze 5m nur für m = 9 (45, `L/paket-8/Upper3x2x9.lean`) und m = 14, 20 (Hopcroft–Kerr 70, 100, `Q/pr-k45-m10.md` Nebenbefund).) | `restliste/aufzaehlung.txt` |
| (c) | Steigung = Quotient R/m für m → ∞. In Lean (2 ≠ 0): 606m ≤ 125R, Steigung 606/125 = 4,848 (Paket 8). Ziel: 39/8 = 4,875 aus der ersten Zeile von (7) in `../astra-lage-3/antwort.md` (Z. 105–125), unter der Bedingung 4(t_λ − d_Y) ≤ d + 3g; sie folgt „sobald (9) für generisch gerahmte Zerlegungen gezeigt ist". (9) (Rangschranke) steht dort als „Vermutung · offen"; `Q/chatgpt-8-rangschranke.md` (Z. 590): „(9) bleibt offen". Bedingte Steigung im Stratum „beitragende Blöcke auf höchstens L Geraden": 606/125 + 54/(125(16 + 50L)), also 267/55 ≈ 4,8545 bei L = 1 und 1407/290 ≈ 4,8517 bei L = 2 (Formeln (G), (S) in `AR/openrouter/antwort.md`; exakt rational nachgerechnet in `AR/pruefung.md`). Laut dieser Lesung ist (9) dadurch nicht hergeleitet und es gibt keine neue allgemeine Steigung; über L ist bei echten Verfahren nichts bekannt. | `L/paket-8/SolutionQuadraticSlope.lean`; `../astra-lage-3/antwort.md`; `AR/openrouter/antwort.md`; `AR/pruefung.md` |

Steigungen in den Dateien, geordnet: 24/5 = 4,800 · 130/27 ≈ 4,815 (Charakteristik 2, bedingt, `../astra-lage-3/zwischenstand.md`) · 150/31 ≈ 4,839 (`uebergabe-chatgpt.md` §7, Verzeichnisname) · 339/70 ≈ 4,843 (`Q/chatgpt-1`) · 606/125 = 4,848 (`Q/chatgpt-2`) · 558/115 ≈ 4,852 (bedingt, `Q/chatgpt-8` Teil C) · 39/8 = 4,875 (bedingt auf (9)) · 161/33 ≈ 4,879 (bedingt auf t_λ ≤ d_Y) · 93/19 ≈ 4,895 (nur im Stratum d_Ω = 0 bei FE) · 313/64 ≈ 4,891 (bedingt aus Astras (A), `Q/pruefnotiz.md`). Hinzu kommen, bedingt auf beschränkte Geradenzahl L (Geradenstratum), 267/55 ≈ 4,8545 (L = 1), 1407/290 ≈ 4,8517 (L = 2), 2013/415 ≈ 4,8506 (L = 3) aus Formel (S) in `AR/openrouter/antwort.md`; sie liegen zwischen 606/125 und 39/8 und streben für L → ∞ gegen 606/125.

## 2. Fälle

Länge r = ⌈(24m+2)/5⌉, k = r − 3m, x = 5r − 24m. Tupel (v, g, d, e, h*, n, s) laut `restliste/aufzaehlung.txt` (Voraussetzungen von `no_short_profile`, Paket 9, ohne 17 ≤ m; zweite direkte Aufzählung ergab dieselben Listen, `restliste/bericht.md`). „Stand" gibt nur wieder, was die Quelle selbst sagt.

### 2.1 Tabelle

| m | r | Tupel / Fall | Char. | Stand | Herleitung | Lesung / Gegenlesung |
|---:|---:|---|---|---|---|---|
| 7 | 34 | `[]` | alle | Lean (Repo-Wurzel): `lean/MatMulRank/Solution327.lean` (`rank_three_two_seven_eq_35`) | `restliste/bericht.md` | — |
| 8 | 39 | `[]` | alle | Lean (Repo-Wurzel): `lean/MatMulRank/Solution328.lean` (`rank_three_two_eight_eq_40`) | `restliste/bericht.md` | — |
| 9 | 44 | `[]` (neun Tupel vor K39, zwei nach K39: (3,0,0,0,1,3,0), (3,1,0,0,0,4,1); K52 schließt beide laut `Q/chatgpt-7` C.5: 18 ≤ 17 bzw. 24 ≤ 16) | ≠ 2 | Lean: `L/paket-8/Solution329.lean` (`rank_three_two_nine_eq_45`), Untergrenze `L/paket-7/SmallRanksNine.lean` (`rank_3_2_9`), Obergrenze `L/paket-8/Upper3x2x9.lean` | K43-Weg: `Q/chatgpt-5-m9.md`; K52-Weg: `Q/chatgpt-7-k52.md` §C.4–C.5; neun Tupel: `Q/pr-invariant-m9.md` §2 | `pr-m9-restfall`, `pr-k52`, `pr-k45-m10`, `pr-invariant-m9` (alle „kein Fehler gefunden") |
| 9 | 44 | Fall A (3,0,0,0,1,3,0): dim S = 17, U = 0, H·P₂ = S, dim K₂(H) = 1 | 2 | offen. Zwei Zweige. **Zweig mit (V1)** (Suchfrage (S1)–(S10) aus `Q/gemini-15`): rk M = 10 entfällt, T ist invertierbar (`AL4/schluss.md`, „Ein einzelner Faserblock"); **offen bleibt rk M = 9** (`AL4/schluss.md`, „Die verbleibende Koordinate": rk M = 9 ⇔ χM = 0; es fehlt ein Block P, auf dem Σ χ_ω m_{ω,P} im Dualraum von W_P nicht null ist). **Zweig ohne (V1)** („(V1) scheitert", `Q/gemini-16` §4, Z. 183–192): nur bei r₀ = 7, dim J₀ = 2, Gleichungsliste (R1)–(R9), dort (R8a) rk M = 10 / (R8b) rk M = 9; `AL4/schluss.md` sagt über diesen Zweig nichts | `Q/gemini-12` (Schritt 1), `-13` (2a–2c, Fünf-Typen-Klassifikation), `-14` (Fragmente), `-15` ((V1), (V2), (D)), `-16` (Restfall r₀ = 7); Zweig mit (V1): `AL4/schluss.md`, `AL4/geruest.md` | `pr-char2-m9-kopplung` (zu -14), `pr-char2-m9-v1-v2` (zu -15), `pr-char2-m9-v1-restfall` (zu -16); `AL4/gegenlesen.md` (zu G15, G16): „hält" u. a. G15 2.1, 3b, 4B(1)–(5), G16 3.2(1)–(3), (R1)–(R9) als notwendige Gleichungen (Rückkonstruktion aus einer Lösung offen); „Fehler" bei G16 §3.3 (Zahlentabelle, siehe Abschnitt 6); `AL4/schluss.md`, `AL4/geruest.md` selbst: keine Lesung |
| 9 | 44 | Fall B (3,1,0,0,0,4,1): dim S = 16, dim U ≤ 1 | 2 | offen; nur Schritt 1 (`Q/gemini-12`: Auftragsziel dim K₂(H) ≤ 7 falsch gesetzt, dim U = 1 erzwungen) und die Ankündigung „Schritt 3 — Fall B" (`Q/gemini-13` Z. 578); keine Ausarbeitung gefunden | `Q/gemini-12` | `pr-char2-m14` (Abschnitt Gemini d = 0: „für m = 9 bleiben beide Tupel (s ≤ 2g greift nicht)") |
| 10 | 49 | Fall 1: (3,0,0,0,2,3,0) | ≠ 2 | offen. Haushalte t = dim(J\|Ω + π(J)\|Ω) ∈ {8, 9}; t = 8 mit dim H_K′ = 11 entfällt; drei Haushalte (t = 9 / t = 8 gut / t = 8 mit einer fehlenden good-Dimension) offen, `Q/chatgpt-17` §6. Neu: T ist bei 2 ≠ 0 im generischen Rahmen invertierbar ((18.10), `Q/chatgpt-18` Teil B); laut Datei liefert das keinen Ausschluss, die Beziehung zwischen (18.12), (18.13), der Konikenbedingung und der einen kubischen Relation ist offen | `Q/chatgpt-6` §3, `chatgpt-7` (Fall-1-Teil), `chatgpt-13` B1–B3, `chatgpt-16`, `chatgpt-17`, `chatgpt-18` B1–B2 | `pr-m16-m10-restfaelle` (B1, B2; B3 nicht), `pr-m10-y-transfer`, `pr-m10-inzidenzen`; `pr-m10-korrektur`: (18.10) nachgerechnet (Fall mit Nullstellen von B nur gelesen), „Bei Fall 1 ist T invertierbar; einen Ausschluss liefert das nicht"; (18.12), (18.13) nicht nachgerechnet; `AL4/gegenlesen.md`: C16 §4, §4.1, C17 §3.2–§5.4 „hält", C17 §5.2 „Fehler" (Formulierung, siehe Abschnitt 6) |
| 10 | 49 | Fall 2: (3,0,1,0,0,4,1) | ≠ 2 | offen. t_λ = 0 laut `Q/chatgpt-11` §3 in Prosa ausgeschlossen (unter den bisherigen Herleitungen), t_λ = 1: ε = 1 laut `Q/chatgpt-15` A1 ausgeschlossen. ε = 2: `Q/chatgpt-18` A3 streicht (ν, ω) = (0, 0); **fünf Zweige offen**: (0,1), (0,2), (1,0), (1,1), (2,0) (Tabelle A3: „notwendige Bedingungen, nicht fünf konstruierte Brent-Verfahren"). Für alle fünf dim HP₁ = 8 und dim HP₂ = 13 (`Q/chatgpt-18` (18.2), (18.3); `Q/chatgpt-15` A2 hatte dim HP₁ ∈ {8, 9}, dim HP₂ ∈ {13, 16}) | `Q/chatgpt-6` §4, `-9`, `-10`, `-11`, `-12` §4, `-14` §4, `-15` A1–A3, `-18` A1–A3 | `pr-k45-m10` (nur die damaligen Fälle 3, 4), `pr-m10-m11-fehlerkerne` (A1 nachgerechnet; A2, A3 nicht), chatgpt-9 bis -11 in keiner Lesung einzeln nachgerechnet (`pr-char2-m14` letzter Abschnitt: chatgpt-9 „nicht im Einzelnen nachgerechnet"); `AL4/gegenlesen.md` zu C15: „Fehler" A2.1 (zweimal), „Lücke" A2.2 und A3 (Zusatzspalte (0,2), (1,1)); `pr-m10-korrektur`: (18.1), (18.2) mit dim HP₁ = 8, (18.9) mit Ausschluss von (0, 0) nachgerechnet; A1.1, (18.4), (18.6), die Zweige (0,1) und (1,1) im Einzelnen, (18.12), (18.13) nicht |
| 11 | 54 | (3,0,0,0,3,3,0) | ≠ 2 | offen; in `chatgpt-12` §4 kein Eintrag, §5 nennt ihn über d = s = 0 und „18 ≤ 21" (`restliste/bericht.md`) | `Q/chatgpt-16` §6 (p = 0, \|Y\| = 42, 8 ≤ t ≤ 10), `Q/chatgpt-17` §7 | `pr-m10-y-transfer` (§6 nachgerechnet), `pr-m10-inzidenzen` (§7 nicht); `AL4/gegenlesen.md`: C17 §7 „hält", C17 §5.2 „Fehler" (Formulierung) |
| 11 | 54 | (3,0,1,0,1,4,1) | ≠ 2 | offen; t_all = 0 laut `chatgpt-15` B1 ausgeschlossen | `Q/chatgpt-12` §4, `-15` B1 | `pr-m10-m11-fehlerkerne` (B1 nicht nachgerechnet); `AL4/gegenlesen.md`: C15 B1 „hält" bis auf eine „Lücke" (Übergang von v₀P₁ ⊆ E zu E = v₀P₁); `Q/chatgpt-18` §0 übernimmt den Befund |
| 11 | 54 | (3,1,1,0,0,5,2) | ≠ 2 | offen, t_λ ≥ 1 | `Q/chatgpt-12` §4, `-15` B2 | `pr-m10-m11-fehlerkerne` (B2 gelesen, nicht nachgerechnet) |
| 11 | 54 | (4,0,1,0,0,4,0) | ≠ 2 | offen | `Q/chatgpt-12` §4, `-15` B3 | `pr-m10-m11-fehlerkerne` (B3 nicht nachgerechnet); `AL4/gegenlesen.md`: C15 B3 überwiegend „hält", „Fehler" beim offenen Absatz („nur … ε_H = 2" als Grenze von (A-K)); `Q/chatgpt-18` §0 übernimmt den Befund |
| 12 | 58 | `[]` | ≠ 2 | Lean: `L/paket-10/Solution3212.lean` (`rank_three_two_twelve_ge_59`); Prosa/README: Familie 5k+2, k = 2 | `L/paket-10/bericht-10.md`; `restliste/bericht.md` | — |
| 13 | 63 | `[]` | ≠ 2 | Lean: `L/paket-10/Solution3213.lean` (`rank_three_two_thirteen_ge_64`); README: Familie 5k+3, k = 2 | `L/paket-10/bericht-10.md` | — |
| 14 | 68 | `[]` | ≠ 2 und alle | Lean: `L/paket-7/SmallRanksAnyChar.lean` (`rank_3_2_14_any`, jeder Körper), `L/paket-8/Solution3214.lean` | ≠ 2: `Q/chatgpt-7` Teil B.2; Charakteristik 2: `Q/gemini-11`; Lean-Bericht `L/bericht-6.md` | `pr-k52` (B1, K39a nachgerechnet), `pr-k45-m10` (Nebenbefund), `pr-char2-m14` (Gemini d = 0 ⇒ s ≤ 2g nachgerechnet) |
| 15 | 73 | (3,0,1,0,0,7,4) | ≠ 2 | in Prosa ausgeschlossen (D1c: 5s + 3Δ_H ≥ 29 > 24) | `Q/chatgpt-12` §4 | D1c: `Q/antigravity-gegenlesen-m16.md` „hält"; die Zeile m = 15 selbst in keiner Lesung genannt |
| 16 | 78 | (3,0,1,0,1,7,4) | ≠ 2 | in Prosa ausgeschlossen (D1c) | `Q/chatgpt-12` §4 | `Q/antigravity-…` „hält" (Zeile m = 16) |
| 16 | 78 | (3,1,1,0,0,8,5) | ≠ 2 | in Prosa ausgeschlossen (D1e) | `Q/chatgpt-12` §4 | `Q/antigravity-…` „hält" |
| 16 | 78 | (4,0,1,0,0,7,3) | ≠ 2 | in Prosa ausgeschlossen (A0–A5, `chatgpt-14` §1–§3, A-K) | `Q/chatgpt-13` Teil A, `-14` §1–§3 | `pr-m16-m10-restfaelle`, `pr-m16-abschluss` (§1–§3 kein Fehler gefunden), `Q/antigravity-…` (alle Schritte „hält") |
| ≥ 17 | ⌈(24m+2)/5⌉ | Arithmetik ohne Tupel (`no_short_profile`) | ≠ 2 | Lean: `L/paket-9/SolutionYangPlusOne.lean` (24m+7 ≤ 5R); m = 20: `L/paket-8/Solution3220.lean` (R ≥ 98) | `L/paket-9/bericht-9.md`; m = 20: `Q/chatgpt-7` B.2 | m = 20: `pr-k52`; m ≥ 17 allgemein: in 2./3. nicht gelesen |
| ≥ 17 | | | 2 | nicht behandelt; nur `../astra-lage-3/zwischenstand.md` (Kronecker-Blöcke, bedingt, fehlender Satz b ≤ x) | | keine Lesung |

Für m = 7…16 nur ≠ 2 in der Aufzählung; Charakteristik 2 ist außer m = 9 (Fälle A, B) und m = 14 nirgends behandelt.

### 2.2 Kleinste fehlende Aussage (offene Fälle)

| Fall | Kleinste fehlende Aussage | Fundstelle |
|---|---|---|
| m = 9, Char. 2, Fall A, Zweig mit (V1) | rk M = 9: einen Block P mit Σ_{ω: P ∈ L_ω} χ_ω m_{ω,P} ≠ 0 zeigen (ein einziges w ∈ W_P mit nichtverschwindendem Wert genügt), gleichwertig χM = 0 widerlegen; ein Block mit einer Zeile χ_ω ≠ 0 braucht mindestens d_P + 1 aktive Zeilen, „die Zahl der Geraden und die Injektivität auf Einzelblöcken reichen bisher nicht". Ältere Fassung: Inzidenzkonfiguration mit (S1)–(S10) (Punkte P_Y, Geraden L_ω, zehn Geraden mit je ≥ 3 Punkten, deren Koordinaten (c₂, c₁, Δ) nicht auf einer Kubik liegen) angeben oder ausschließen; eine Suche über feste GF(2^k) kann nicht „für alle Körper" ausschließen | `AL4/schluss.md` „Die verbleibende Koordinate"; `Q/gemini-15` Z. 210–223; `pr-char2-m9-v1-v2` Hinweise; `pr-char2-m9-kopplung` „Was daraus folgt" |
| m = 9, Char. 2, Fall A, Zweig ohne (V1) | Ausschluss von r₀ = 7 (dim J₀ = 2, K′_good = J + v(J), Φ̄ ≠ 0): Gleichungsliste (R1)–(R9); 3.2 und (R1)–(R9) nicht nachgerechnet | `Q/gemini-16` §4 Z. 183–222; `pr-char2-m9-v1-restfall` „Restfall r₀ = 7" |
| m = 9, Char. 2, Fall B | Ausarbeitung von „Schritt 3 — Fall B" mit korrigiertem Ziel; K52 gilt dort nicht (2 = 0), s ≤ 2·dim U gibt dim U = 1 | `Q/gemini-12` Z. 3–5, 43; `Q/gemini-13` Z. 578 |
| m = 10, Fall 1 | „Die in §4 beschriebene konstante kubische Ebenenrelation und der volle Θ-Rang sind mit der Graphkopplung (17.1) sowie den drei Alternativen (17.9)–(17.11) unverträglich"; als reine Rangzielgröße genügte t ≥ 10, K47 gibt t ≤ 9 | `Q/chatgpt-17` §6 Z. 363; `Q/chatgpt-18` Teil B2 („Ein Ausschluss des t = 9-Haushalts wird durch (18.10) allein nicht geliefert") |
| m = 10, Fall 2 | Nach `Q/chatgpt-18` A3 (Z. 245), für die fünf offenen Zweige: gesättigter Zweig (0, 2): Ausschluss von b₀L₀ ⊆ N (bei L₀ ⊆ U) oder von FP5 Grad 0 in diesem Haushalt; die beiden ω = 0-Zweige (1,0), (2,0): eine Verschärfung von Q17 auf dem gemeinsamen Fehlerkern; für alle fünf zugleich: zeigen, dass (18.1) mit den speziellen Richtungsquotienten, den Brent-Gruppen und (18.3) keinen zweidimensionalen Fehlerraum zulässt („aus den bisherigen skalaren Budgets folgt das nicht"). Zusätzlich Gegenlesen von chatgpt-9 bis -11 | `Q/chatgpt-18` A3 Z. 230–245; `Q/chatgpt-15` A3 Z. 163–179 (alte Fassung, sechs Zweige); `chatgpt-11` Ende („Offen: unabhängiges Gegenlesen") |
| m = 11, (3,0,0,0,3,3,0) | Übertragung von chatgpt-16/17: t ∈ {8, 9, 10}; für t = 10 gelten die guten Inzidenz- und Blockfilter, für kleinere t ist (17.2) nicht unmittelbar übertragbar | `Q/chatgpt-17` §7 Z. 365–367 |
| m = 11, (3,0,1,0,1,4,1) | Rest nach B1: „Was beim ersten Tupel verbleibt" (Nichtfaktorisierung, ε_H = 2) | `Q/chatgpt-15` Z. 195–201 |
| m = 11, (3,1,1,0,0,5,2) | t_λ = 1 mit ε = 2 oder t_λ = 2 mit ε ∈ {2,3}; (A-K) nicht direkt anwendbar | `Q/chatgpt-15` Z. 227–231 |
| m = 11, (4,0,1,0,0,4,0) | „Fehlende Kette": R-Zweige 0 und 1; ε_H = 1 ohne Gegenstück | `Q/chatgpt-15` Z. 255–259 |
| Rangschranke (9) / Steigung 39/8 | 4·rk(f ↦ B₀Δf mod Q) ≤ 4d_Y + d + 3g auf dem Definitionsraum von (6); laut `AR/openrouter/antwort.md` („offen – Kleinste fehlende Aussage") für (9) eine gemeinsame Rangbelastung der nicht durch (G1) erfassten Blockbilder; für irgendeine feste allgemeine Verbesserung genügt: keine Folge mit d > 0, auf der (v + g + e + h* + ν + d_Y + D_verl)/d → 0 (D_verl = d_Ω + g − t_λ); kleinste geometrische Lücke auf der δ_B = 1-Route: viele verschiedene beitragende Geraden bei v + h* = o(d) | `../astra-lage-3/antwort.md` Z. 147; `AR/openrouter/antwort.md` (Abschnitt „offen"), `AR/pruefung.md` („Kleinste fehlende Aussage"); `Q/chatgpt-8` Z. 103 (Form 4t_λ ≤ 4d_Y + d + 3g), Z. 590; B.6: Zahlenhaushalt m = 10, r = 49 mit verletztem (9), kein Verfahren |
| Steigung im Geradenstratum (267/55 bei L = 1) | Eine Schranke für die Zahl L der Geraden, die die beitragenden Blöcke überdecken: δ_B = 1 liefert die Geraden blockweise (lokale Fassung von D1a), aber keine feste Schranke für L; für Blöcke mit δ_B > 1 fehlt zusätzlich ein Ersatz für den lokalen Geradenschluss | `AR/openrouter/antwort.md` Ergebnis und „offen"; `AR/pruefung.md` „Reichweite" |
| m = 10, 11, 15, 16 mit „Yang + 1" | README: „Work in progress" für diese m (Charakteristik ≠ 2; für 15, 16 nur Prosa) | README „Exploratory results" |

## 3. Bausteinkatalog

Prüfstandsformeln (nur aus 2. und 3.): **nachgerechnet** = „vom Chat nachgerechnet" (`Q/pruefung-*.md`, `Q/pruefnotiz.md`, `pruefnotiz.md`); **Anti: hält** = von Antigravity (Modellangabe der Datei: Gemini 4 Neon) gegengelesen, `Q/antigravity-gegenlesen-m16.md`; **Astra (Q/)** = `Q/gegenlesen-astra.md` (zu 606/125: Q17–Q21), **Astra** = `gegenlesen-astra.md` (zu 150/31: bewegter Rahmen, L1–L7, S2), jeweils „hält"; **gelesen** = „nur gelesen" (als gegeben genommen, nicht neu nachgerechnet). **AL4 „hält" / „Lücke" / „Fehler"** = Urteilszeile in `AL4/gegenlesen.md` (Astras Gegenlesung, PR 423, nicht auf `main`); **AR-Lesung** = `AR/pruefung.md` (Chat, zu `AR/openrouter/antwort.md`); **pr-m10-korrektur** = `Q/pruefung-m10-korrektur.md` (Chat, zu `Q/chatgpt-18`, nimmt AL4 als gegeben). Das ist keine Bewertung, nur Wiedergabe.

### 3.1 Kette, Wachstum, Fallfilter

| Kennz. | Kurzaussage | definiert in | Prüfstand |
|---|---|---|---|
| K30 | L_j = {h ∈ H : P_j h ⊆ H} (Kettenglieder) | `Q/chatgpt-4` Z. 31 | gelesen (Anti §3 Eingangssatz) |
| K33 | dim(V₀/V₁) ≤ Δ_H | `Q/chatgpt-4` Z. 129 | gelesen (`pr-m16-abschluss`, `pr-m16-m10-restfaelle`, `pr-m9-restfall`); Anti §3 Eingangssatz |
| K35 | h ≠ 0, hP_{D−1} ⊆ J ⇒ dim hP_D = binom(D+2,2) (jede Charakteristik) | `Q/chatgpt-4` Z. 152–168 | gelesen; Lücke gemeldet: Gegenbeispiel zur Ω-Lokalisierung (HK, m = 5) „nicht gegengelesen" (`pr-k52`); Char. 2: Frobenius-Minor-Vorschlag, nicht nachgerechnet (`pr-char2-m14`); Audit durch Gemini laut `Q/chatgpt-7` Z. 942 (`Q/gemini-10`, kein Prüfstand) |
| K35a | h ∈ J, h ≠ 0 ⇒ dim hP₁ = 3 | `Q/chatgpt-7` Z. 955 | gelesen; als Baustein benutzt in `pr-k52` (m = 14, 20), `pr-m10-*`; Lean: `degree_one_independent` |
| K35b | h ∈ H, h ≠ 0 ⇒ dim hP₂ = 6 | `Q/chatgpt-7` Z. 959 | Anti §2 (A4, D1e: „hält", K35 mit D = 4 benutzt); Lean T-60 `degree_two_independent` |
| K36 | L_j ≠ 0 ⇒ n ≥ binom(j+2,2), m ≥ binom(j+3,2), dim S ≥ binom(j+4,2) | `Q/chatgpt-4` Z. 266 | nachgerechnet: Fundstelle (K36 gibt n ≥ 6 aus V₁ ≠ 0), `pr-m16-m10-restfaelle` |
| K37 | m ≤ 9 ⇒ V₁ = 0 | `Q/chatgpt-4` Z. 285 | gelesen (`pr-m9-restfall` A.2 benutzt es) |
| K39a/b | s > 0 ⇒ v ≥ 2; s ≥ 2 ⇒ v ≥ 3 | `Q/chatgpt-4` Z. 343 | nachgerechnet in Anwendung (`pr-k52`: Tupel m = 14, 20 „fallen durch K39a"); `pr-char2-m14`: K39b braucht K35 Grad 2 in jeder Charakteristik |
| K42 | s ≤ 2v − 3 (m ≤ 9, n ≥ 2) | `Q/chatgpt-5` Z. 229 | nachgerechnet (`pr-m9-restfall` A.2) |
| K43 | dim U = 1, D = U², s > 0 ⇒ b_e ≤ 1 | `Q/chatgpt-5` Z. 733 | nachgerechnet (`pr-m9-restfall` B.2) |
| K45 | d = 0 ⇒ b_e ≤ 2g − p, q_Y ≤ 2g − p (2 ≠ 0) | `Q/chatgpt-6` Z. 12 | nachgerechnet (`pr-k45-m10`); L1, L2, L4, L5 darin „nicht nachgeprüft" |
| K47 | dim(J\|Ω + π(J)\|Ω) ≤ k − m | `Q/chatgpt-6` Z. 380 | nachgerechnet: „10 + t ≤ 19, das ist K47" (`pr-m10-y-transfer` §3); Übereinstimmung bei Char. 2 (`pr-char2-m9-v1-v2`) |
| K48 | dim HP₂ ≤ 10 + 6 = 16 (m = 10, Fall 2) | `Q/chatgpt-6` Z. 483 | in keiner Lesung genannt |
| K52 | d = 0 ⇒ 6n ≤ k − g (2 ≠ 0, bewegter Rahmen, SC, FE); Folge s = 0 bei d = 0, r ≥ (93/19)m im Stratum d = 0 | `Q/chatgpt-7` Z. 116 | nachgerechnet (`pr-k52`); Lean T-73 `zero_d_quadratic_bound` |
| Wachstumslemma I/II | 0 ≠ W ⊆ J ⇒ dim WP₁ ≥ dim W + 2; W ⊆ H, dim W ≥ 2 ⇒ ≥ dim W + 3 | `Q/chatgpt-5` A.1 | nachgerechnet (`pr-m9-restfall` A.1); Anti: D1c benutzt II |
| Faserinklusion | d = 0, FE ⇒ K^Ω ⊆ K″ | `../defektklassifikation/buendel.md` §2 (nicht gelesen), `Q/chatgpt-7` | nachgerechnet im Gebrauch (`pr-k52`, `pr-m9-restfall` A.3) |
| Satz invariante Räume | v = 0 ⇒ n = 0 (kein invarianter Unterraum mit a₁W, a₂W ⊆ W) | `Q/chatgpt-3` §1 | nachgerechnet (`pr-invariant-m9` §1); S ⊆ K′, K′ ∩ Z = 0, Θ-Injektivität übernommen |
| E2 | 6n ≤ dim S + 12g + 24d + h* − 2ν (korrigiert) | `Q/chatgpt-5` Teil C | Lücke gemeldet: Teil C nicht nachgeprüft (`pr-m9-restfall` „Nicht nachgeprüft" 3) |

### 3.2 Brent-Fehler, Rahmen, Rangschranken

| Kennz. | Kurzaussage | definiert in | Prüfstand |
|---|---|---|---|
| T7 | F^r = K′ ⊕ Θ(J³), Θ injektiv auf J³ | `uebergabe-chatgpt.md` §1.1 (Z. 55ff) | Astra (bewegter Rahmen) hält; Lean `brent_groups_gen` |
| T8 | K^r = K″ + b₀K′ | `uebergabe-chatgpt.md` §1.1; `Q/chatgpt-7` Z. 984 | gelesen (`pr-k52`, `pr-m9-restfall`) |
| T17 | (a_l b_i − a_i b_l)J ⊆ K″ | `uebergabe-chatgpt.md` Z. 71, 259 | Astra hält; Lean T-02 `minor_mul_mem_Kpp` |
| L1 | dim(S ∩ L₀) = d | `uebergabe-chatgpt.md` §4.3 | nachgerechnet (`pruefnotiz.md`, „von zwei Chats unabhängig"); Astra hält; Lean T-05 |
| L2 | u(J³₀) ⊆ S (generischer Rahmen) | `uebergabe-chatgpt.md` §5.2 | nachgerechnet (`pruefnotiz.md`); Astra hält; Lean T-14 |
| L3a/b | dim E ≤ 2g + 3d; ε_λ ≤ g + 2d | `uebergabe-chatgpt.md` §5.3 | Astra (§5.3) hält; Anti: A0 eigenständige Herleitung hält; Lean T-15, T-16 |
| L4 | Zweiter Fehler auf dem Kern des ersten liegt in E_λ ∩ U (2 ≠ 0) | `uebergabe-chatgpt.md` §5.4 | nachgerechnet (`pruefnotiz.md`); Astra hält; in `pr-m16-abschluss` „aus chatgpt-3 R1 und L4 übernommen"; Lean T-17, T-18 |
| L5 | b_e + r_e = rk(F_λ\|H) ≤ 2ε_λ | `uebergabe-chatgpt.md` §6.1 | nachgerechnet (`pruefnotiz.md`); Astra hält; Lean T-43 |
| L6 | 2 dim W ≤ b_e + dim E_e ≤ b_e + min(d, 2r_e), W = V₀ ∩ H_e | `uebergabe-chatgpt.md` §6.2 | nachgerechnet (`pruefnotiz.md`) |
| L7 | 2s ≤ 3b_e + min(d, 2r_e); Arithmetik S1 → S2 → 150m ≤ 31r | `uebergabe-chatgpt.md` §6.3, §7 | nachgerechnet (`pruefnotiz.md`); Astra §Schluss hält; 150/31 durch 606/125 abgelöst |
| P1, P2 | Erster Fehler: projizierte Schranke g + d (gerichtet) | `uebergabe-chatgpt.md` §4.1–4.2 | Lean T-06, T-07 |
| D2* | b₀u_λ(h) − w_λ(h) = c_λ(π(h) + b₀h) | `uebergabe-chatgpt.md` Z. 158 | gelesen (`pr-m16-abschluss`, `pr-m10-m11-fehlerkerne`, `pr-m9-restfall`); Astra hält; Lean T-10 |
| D2*-Fortsetzung bei d = 0 | w_i(H) ⊆ U, c-Unabhängigkeit auf H (L1, L2 in `Q/gemini-11`) | `Q/gemini-11` Z. 157–170 | nachgerechnet (`pr-char2-m14`: „kein Fehler gefunden") |
| Q14 | dim K₂(H) = 3ρ_H − s + χ, 0 ≤ χ ≤ h* (2 ≠ 0) | `Q/chatgpt-1` Z. 269 | Lücke gemeldet: „Q14 … nicht nachgesehen" (`Q/pruefnotiz.md`); Anti §3 Eingangssatz |
| Q17 | M ↦ (𝒜(M), u(j)\|_Y) injektiv auf K₂(H) | `Q/chatgpt-2` Z. 53 | nachgerechnet (`Q/pruefnotiz.md`); Astra (Q/) hält; Lean T-41 |
| Q18 | dim K₂(H_e) ≤ q_Y + 3 dim E_e | `Q/chatgpt-2` Z. 94 | nachgerechnet (`Q/pruefnotiz.md`); Astra (Q/) hält; Lean T-42 |
| Q19 | dim(E_λ ∩ U) = ε_λ − ν_λ; b_e + r_e ≤ 2g + 4d − ν_λ | `Q/chatgpt-2` Z. 129 | nachgerechnet (`Q/pruefnotiz.md`); Astra (Q/) hält; Lean T-44, T-45 |
| Q20 | q_Y ≤ 4ν_λ + h* | `Q/chatgpt-2` Z. 170 | nachgerechnet (`Q/pruefnotiz.md`); Astra (Q/) hält; Lean T-47 |
| Q21 | 6m + 9v + 5g + 48e + 17h* + 4ν_λ ≤ 25x ⇒ 606m ≤ 125r | `Q/chatgpt-2` Z. 242 | nachgerechnet (`Q/pruefnotiz.md`); Astra (Q/) hält; Lean `quadratic_rank_lower_bound` |
| Q22–Q26 | Verfeinerungen; Q23, Q25 Master-Ungleichungen; Q26 x ≥ 29m/64 (bedingt) | `Q/chatgpt-2` Z. 324–394 | Lücke gemeldet: „Q22, Q23, Q25, Q26 im Einzelnen nicht nachgesehen" (`Q/pruefnotiz.md`) |
| Q27 | Ausrichtungsdefekt ζ, Verlust θ (bedingt) | `Q/chatgpt-3` Z. 325 | Lücke gemeldet: alles in chatgpt-3 nicht nachgesehen (`Q/pruefnotiz.md`) |
| Q46 (= T-46, „(E-e)") | dim E_e ≤ 2r_e | in `Q/chatgpt-12` als „Q46" zitiert; Anti §3: `uebergabe-chatgpt.md` Z. 427 | Anti: in A0 eigenständig hergeleitet, hält; Lean T-46 `rank_EE_le` |
| R1 | Simultane Ableitung auf K_c = ker(u₁, u₂)\|_H: x′ ∈ H, 2w_i(x) = −u_i(x′) | `Q/chatgpt-3` Z. 160–171 | gelesen: „hier nicht neu hergeleitet" (`pr-m16-abschluss`); Anti §3 Eingangssatz |
| R3 | Büschelrang: rk(M₁, M₂) + dim(im M₁ + im M₂) ≤ 3r | `Q/chatgpt-3` Z. 214 | nachgerechnet (`pr-m16-abschluss` §2.2); Anti hält (Schurkomplement, 400 Büschel über F₁₇) |
| FP1–FP7 | lokale Bezeichnungen: FP1 P_raw(B₀v) = −P_raw(Dv̇); FP2 t_λ ≤ t_all ≤ min(τ, κ_p); FP3 Stabilisatorblöcke; FP4 d_Ω = 1, t_λ > g_λ ⇒ ein Ausnahmeblock; FP5 Rang-2-Rohbüschel; FP6/FP7 Budgets | `Q/chatgpt-8` Z. 16, 148, 196, 244, 276, 297, 334, 341 | gelesen: FP3–FP5 als Eingangssätze (`pr-m16-m10-restfaelle`, Anti §3); FP1, FP2, FP6, FP7 in keiner Lesung genannt |
| Astra (2)–(5), (1) | (1) 6n ≤ dim S + 12(d_Ω + t_λ) + h* − 2ν; (3) Zerlegung; (4a) d_Ω = 0 ⇒ K52; (4c) gerichtete Projektion | `../astra-lage-3/antwort.md` | Anti §3: Eingangssätze, nicht neu nachgerechnet; sonst in 2./3. nicht gelesen (ChatGPTs Teil A in `Q/chatgpt-8` Z. 9–12 liegt außerhalb des Prüfstands) |
| (9) | Rangschranke 4·rk(…) ≤ 4d_Y + d + 3g | `../astra-lage-3/antwort.md` Z. 147 | offen (siehe 2.2) |
| D1a | d = 1, t_all > 0 ⇒ d_Ω = 1, R = 1, ein kollinearer Ausnahmeblock; R = 2 ⇒ g ≥ 3 | `Q/chatgpt-12` Z. 40 | Anti hält (+ ergänzende Prüfung); `pr-m16-m10-restfaelle`: als gegeben |
| D1b | max(6n − (k−g), 5s + 3Δ_H) ≤ min(12(g+2) + h* − 2ν, 13g + 25 − 5ν) | `Q/chatgpt-12` Z. 66 | Anti hält |
| D1c | d = 1 ⇒ s ≤ max(3, ⌊(13g+16)/5⌋) | `Q/chatgpt-12` Z. 73 | Anti hält |
| D1d | d = 1, t_all = 0 ⇒ max(…) ≤ 12 | `Q/chatgpt-12` Z. 81 | Anti hält |
| D1e | n ≤ 8 ⇒ dim V₁ ≤ 1 ⇒ Δ_H ≥ s − 1 | `Q/chatgpt-12` Z. 95 | Anti hält; `pr-m16-m10-restfaelle`: als gegeben |
| (A-K) | u_μ faktorisiert nicht durch u_λ ⇒ v₀P₁ ⊆ E, dim E = 2 | `Q/chatgpt-13` Z. 289 | nachgerechnet (`pr-m16-m10-restfaelle` A2); Anti hält; Fassung als Unterraumaussage: `AR/openrouter/antwort.md` Abschnitt „Was von (A-K) …" Nr. 1 und `Q/chatgpt-18` (18.1) (nachgerechnet, `pr-m10-korrektur`), Unterraumfassung in `AR/pruefung.md` nicht nachgerechnet; AL4 „Fehler": C15 B3, „nur … ε_H = 2" als Grenze von (A-K) |
| A15.2 | n = 4, s = 1, dim E ≤ 2: gemeinsames erstes Fehlerfunktional von Rang eins auf H unmöglich | `Q/chatgpt-15` Z. 98 | nachgerechnet (`pr-m10-m11-fehlerkerne` A1.1–A1.3); Reichweite: braucht dim E ≤ 2 und Faktorisierung; Fassung für s > 0 ohne n = 4 und dim E ≤ 2: `AR/openrouter/antwort.md` Nr. 3, nicht nachgerechnet (`AR/pruefung.md`) |

### 3.3 m = 10, 11 (Charakteristik ≠ 2) und m = 9 (Charakteristik 2)

| Kennz. | Kurzaussage | definiert in | Prüfstand |
|---|---|---|---|
| (16.1) | ℓ(a+Xb)(j* − Xπ(j*)) = F₂(a+Xb) auf Ω | `Q/chatgpt-16` Z. 42 | nachgerechnet (`pr-m10-y-transfer` §1) |
| (16.2) | F₂(c) = −ℓ(c)v* | Z. 58 | nachgerechnet (B3, ebenda) |
| (16.3) | F^Y = W ⊕ βW (D = 0, \|Y\| = 2k) | Z. 72 | nachgerechnet (§2) |
| (16.4) | Σf_l(A)j_{l,Y} = 0 ⇒ Σf_l(A)π(j_l)_Y = 0 (Transfer über Y) | Z. 88 | nachgerechnet (§2, jeder Grad) |
| (16.5) | Γ(S₀f(A)h_Y) = −f(b)h\|Ω | Z. 113 | nachgerechnet in `pr-m10-inzidenzen` §1; in `pr-m10-y-transfer` „nicht im Einzelnen" |
| (16.6), (16.7) | 10 + t ≤ dim H_K′ + t ≤ dim K′_good ≤ 19; 3t ≥ 22 ⇒ t ≥ 8 | Z. 142, 166 | nachgerechnet (§3, §3.1) |
| (16.8) | dim{q ∈ F^Ω : Δq, c₂q, c₁q ∈ V} = 3t − 22 ∈ {2, 5} | Z. 185 | nachgerechnet (§3.2) |
| (17.1) | = (16.5) in chatgpt-17 | `Q/chatgpt-17` Z. 59 | nachgerechnet (`pr-m10-inzidenzen` §1) |
| (17.2) | H_K′ = {x ∈ K′ : a₁x, a₂x ∈ K′} = J (auch bei t = 8) | Z. 118 | nachgerechnet (§2.1–2.3) |
| (17.3) | Konikenbedingung: f ∈ P₂ verschwindet auf den aktiven Punkten ⇒ f enthält die Gerade L_ω | Z. 141 | nachgerechnet (§3.1) |
| (17.4)–(17.7) | (17.4) m_ω-Gleichung bei drei aktiven Punkten; (17.5) polarisierte Identität je Rohgerade; (17.6) \|I_L\| ≤ 2; (17.7) gemeinsamer Teiler von κ₀ liegt nicht in Λ | Z. 157, 217, 241, 264 | gelesen; „nicht nachgerechnet" (`pr-m10-inzidenzen` §3.2–§4); AL4 „hält": C17 §3.2 ((17.4)), §4.2 ((17.5), (17.6)), §4.3 (Teilerargumente) |
| (17.8)–(17.11) | konstante Hyperebene C_J, Rohraumformen, dim C_J = 10 + t | Z. 291–328 | gelesen; „nicht nachgerechnet" (§5); AL4 „hält": (17.8), (17.9), (17.10), (17.11); AL4 „Fehler": C17 §5.2, Formulierung „gemeinsamer Kern auf V" (Dimension fünf gilt für den Urbildraum der drei Produkte, (16.8) bleibt) |
| (V1) | m_ω(W_p) = 0 für p ∉ L_ω („m_ω ist auf den Fasern über L_ω getragen") | `Q/gemini-15` Z. 25 | nachgerechnet (Schritt 2): nur bedingt, Restfall r₀ = 7 (`pr-char2-m9-v1-v2`, `pr-char2-m9-v1-restfall`); Lücke gemeldet; AL4: G15 2.1 „hält" (Trägeräquivalenz: die Obstruktion verschwindet auf K′ genau bei (V1)) |
| (V2) | T(W_p) ⊆ W_p (T blockdiagonal) | Z. 26 | `pr-char2-m9-kopplung`: Lücke gemeldet („ohne Herleitung"); `pr-char2-m9-v1-v2` (später): Schritt 3 nachgerechnet, „gilt bedingungslos" |
| (D) | Auf jeder Geraden L_ω liegen ≥ 3 verschiedene Punkte von Y | Z. 27, 176–178 | nachgerechnet (Schritt 4A) aus (V1) + (V2); gleichwertig mit (17.3) bei 2 ≠ 0 (Hinweis in `pr-m10-inzidenzen`) |
| (S1)–(S10) | Suchfrage: (S1) 17×18-Matrix Rang 17, (S2) K35 Grad 2, (S3) rk Sym³(c₂, c₁, Δ) = 10, (S4) Inzidenz (D), (S5) M, L, (S6) Träger (V1), (S7) Blockdiagonalität (V2), (S8)–(S10) Konsistenz, b₀-Hebung, vierte Brent-Gleichung | `Q/gemini-15` Z. 210–221 | gelesen („betrifft nur den Zweig, in dem (V1) gilt") |
| (R1)–(R9) | Gleichungsliste des Restfalls r₀ = 7 (Grundraum, Ω-Daten, M, L, N, Dimensionen, Invarianz, W_good, (V2)-Kopplung, rk-M-Aufspaltung, b₀-Hebung) | `Q/gemini-16` Z. 193–222 | Lücke gemeldet: „Gleichungsliste (R1)–(R9) nicht nachgerechnet" (`pr-char2-m9-v1-restfall`); AL4: (R1)–(R9) „hält" als notwendige Gleichungen, „eine Rückkonstruktion sämtlicher Brent-Daten aus einer Lösung dieser Liste ist offen" |
| H_K′ = J (Char. 2) | charakteristikfrei, dim 9 | `Q/gemini-16` §1 | nachgerechnet (`pr-char2-m9-v1-restfall`) |
| r₀ ≥ 7 | dim J₀ ≤ 2, dim J\|Ω ≥ 7 | `Q/gemini-16` §3.1 | nachgerechnet (ebenda); Gegenprobe mit `chatgpt-16` §3.1 |

### 3.4 Kennzeichen aus PR 424 und 427 sowie aus PR 423

(K), (G1), (G2), (G), (S), (Q): `AR/openrouter/antwort.md` („Z." = Zeile dieser Datei), Prüfstand `AR/pruefung.md`. (18.x) und „T invertierbar": `Q/chatgpt-18`, Prüfstand `pr-m10-korrektur`. Der Auftrag nennt die Kennzeichen (K), (G), (S); (G1), (G2), (Q) stehen im selben Abschnitt.

| Kennz. | Kurzaussage | definiert in | Prüfstand |
|---|---|---|---|
| (K) | dim D_ℓ(J)/H ≤ h* + dim D_ℓ(H)/V₀; dim D_ℓ(K′)/J ≤ e + dim D_ℓ(J)/H (Richtungsabschluss mit Rest, ℓ = a_λ) | `AR/openrouter/antwort.md` Z. 72–79 | nachgerechnet (`AR/pruefung.md`) |
| (G1) | dim H_λ − dim D_ℓ(H) ≤ v + h* für eine Gerade P = a_μ − t; der Rest aus (K) kürzt sich heraus | Z. 93 | nachgerechnet, kein Fehler gefunden |
| (G) | t_λ ≤ L·(v + h*), wenn die zum projizierten Gesamtfehler beitragenden Blöcke durch L affine Geraden in der a-Ebene überdeckt sind | Z. 22 (Ergebnis), Herleitung Z. 93–95 | nachgerechnet; Reichweite: nur Strata mit beschränktem L |
| (G2) | t_λ ≤ L(v + h*) + g_λ + Σ_{B ∈ R} δ_B (Kriterium für (9)) | Z. 99 | nicht nachgerechnet |
| (S) | r/m ≥ 24/5 + 6(1 + 2L)/(5(16 + 50L)) = 606/125 + 54/(125(16 + 50L)); 267/55 (L = 1), 1407/290 (L = 2), 2013/415 (L = 3) | Z. 29 (Ergebnis), Abschnitt „Rationale Steigungsrechnung" | nachgerechnet, exakt rational; Steigung nur im Stratum mit beschränktem L |
| (Q) | 6 dim C − dim CP₂ ≤ dim K₂(C) ≤ q_Y + 6p − k (C gemeinsamer erster Fehlerkern, p = dim ψ(C)) | Z. 125 | nicht nachgerechnet (`AR/pruefung.md`) |
| (18.1) | u_μ = A·u_λ mit A: E → L₀ und (a_μ − ℓA)E ⊆ E (Unterraumfassung von (A-K)) | `Q/chatgpt-18` Z. 34 | nachgerechnet (`pr-m10-korrektur`) |
| (18.2) | a_μE ⊆ E + ℓFv₀; ohne Ausnahmerichtungen Widerspruch zu dim E = 2; dim HP₁ = 9 entfällt | Z. 91 | nachgerechnet, einschließlich dim HP₁ = 8 |
| (18.3) | dim HP₁ = 8, ρ_H = 4, dim HP₂ = 13, dim K₂(H) = 11 | Z. 99 | nachgerechnet (im Schluss zu (18.2)) |
| (18.4) | bedingtes Hilfslemma: 0 ≠ v ∈ L₀ ∩ U, (a_γ − t)v = 0 ⇒ ([b₀v] ≠ 0 in M/N ⇒ γ ∥ μ; sonst b₀v ∈ N) | Z. 116–120 | nicht nachgerechnet |
| (18.5) | A(w) = (c_μ/c_λ)w auf W_err, ψ(C) = −W_err/c_λ, ω ≤ 2 − ν | Z. 140–142 | in keiner Lesung genannt |
| (18.6) | (ν, ω) = (0, 2) ⇒ FP5 Grad 0 und b₀L₀ ⊆ N (kein Ausschluss) | Z. 163 | nicht nachgerechnet; das Zurücknehmen des angekündigten Ausschlusses von (0, 2) „richtig so" (`pr-m10-korrektur`) |
| (18.7) | 6(4 − b_e) ≤ dim H_eP₂ + ν + 3r_e ≤ 13 + ν + 3r_e (aus Q18) | Z. 193 | in keiner Lesung genannt |
| (18.8) | dim K₂(C) = 12 − dim CP₂ ≤ ν + 6ω − k (Astras (Q)) | Z. 199 | in (18.9) benutzt, nicht einzeln nachgerechnet |
| (18.9) | dim K₂(C) = 3 bei C ⊆ h₀P₁ und bei C ⊄ h₀P₁ mit f \| Q + Lg, sonst 1; entfällt (ν, ω) = (0, 0) | Z. 221 | nachgerechnet |
| (18.10) | T invertierbar auf W (2 ≠ 0, generisches z, ohne Frobenius, auch ohne (V1)) | Z. 278 | nachgerechnet; Fall mit Nullstellen von B nur gelesen; die Rohkonstanz (chatgpt-17 §5.1) hat nur Astra als „hält" markiert |
| (18.11) | W_P ∩ ker(ΓT) = 0, im ΓT = im Γ, rk ΓT = rk Γ | Z. 291 | in keiner Lesung genannt |
| (18.12) | r_Γ − 1 ≤ rk(M₁ + 2zM₂) ≤ r_Γ (r_Γ = rk Γ) | Z. 305 | nicht nachgerechnet |
| (18.13) | r_Γ = rk [A₀q, B₀q − A₀p_β, B₀p_β]\|Ω (im t = 9-Haushalt) | Z. 311 | nicht nachgerechnet |
| „T invertierbar" | Charakteristik 2: unter (V1) ist T auf jedem Block W_P injektiv, also invertierbar; damit rk M = rk(MT) = 9 und rk M = 10 entfällt. 2 ≠ 0: (18.10) | `AL4/schluss.md`, „Ein einzelner Faserblock"; 2 ≠ 0: `Q/chatgpt-18` B1 | Charakteristik 2: keine Lesung (Datei nicht auf `main`); `Q/chatgpt-18` B1: (18.10) ersetzt das Frobeniusargument in Charakteristik 2 nicht (der Faktor 2^{d_P − q} verschwindet); 2 ≠ 0: siehe (18.10) |

## 4. Gemeinsame Struktur: Charakteristik 2 (m = 9) und 2 ≠ 0 (m = 10, 11)

Hinweise stehen in `Q/pr-char2-m9-v1-restfall` (Absatz „Parallele zu m = 10"), `Q/pr-m10-y-transfer` („Verbindung zu gemini-15"), `Q/pr-m10-inzidenzen` („Weiteres Vorgehen"); `AL4/geruest.md` (nicht auf `main`) behandelt den charakteristikfreien Transfer über die Fasern von Y (Überschriften: Räume und Voraussetzungen; Direkte Summe und Transfer; Koeffizienten am Graphen; Gute Lifte und Geradenträger; Wann der Kern genau der Eingaberaum ist; Koniken und Rang). Seine Fall-Tabelle (dim J, dim H, dim K′ / Anzahl Y, Anzahl Ω / dim HP₁, dim HP₂): m = 9 Fall A (9, 3, 17 / 34, 10 / 9, 17), m = 10 Fall 1 (10, 3, 19 / 38, 11 / 9, 18), m = 11 (3,0,0,0,3,3,0) (11, 3, 21 / 42, 12 / 9, 18); keine Lesung dazu.

| Baustein | m = 9, Char. 2 (Fall A) | m = 10, 11 (2 ≠ 0) |
|---|---|---|
| Operatoren S₀, T auf W mit β²w = S₀w + βTw; F^Y = W ⊕ βW bei D = 0 | `Q/gemini-15` Schritt 3 (Z. 150ff), (V2); charakteristikfrei: `AL4/geruest.md` „Direkte Summe und Transfer" | `Q/chatgpt-16` §2 Z. 72–88, (16.3), (16.4); `Q/chatgpt-17` §1 |
| T_p ≠ 0 auf jeder Faser | `Q/gemini-15` Schritt 3 Zusätze (Char. 2: b₀² und b₀ haben dieselben Eigenräume); `AL4/schluss.md`: unter (V1) ist T auf jedem W_P injektiv, hier mit Frobeniusquadraten auf den Geraden | `Q/chatgpt-16` §2.1: bei 2 ≠ 0 lokal falsch (β = (t, −t)), wird nicht gebraucht (`pr-m10-inzidenzen` §3.1); Neufassung: (18.10) (`Q/chatgpt-18` B1), T_P invertierbar bei 2 ≠ 0 im generischen Rahmen |
| Graphformel auf Ω | `Q/gemini-14`/-15: L(f(A)h_Y) = (D_c f)(a^Ω)h_Ω, D_c = c₁∂_X + c₂∂_Y | `Q/chatgpt-16` (16.5) / `Q/chatgpt-17` (17.1): Γ(S₀f(A)h_Y) = −f(b)h\|Ω; Euler-Gleichung Σb_i∂_if(a) = 2b₀f(a) + D_cf(a) (`pr-m10-inzidenzen` §1) |
| Vierte Brent-Gleichung b_iπ(j) ∈ K′ ⇒ dim(J\|Ω + π(J)\|Ω) ≤ k − m | `Q/gemini-15` Schritt 2 (≤ 8) | K47 (`Q/chatgpt-6` Z. 380), (16.6) |
| Untere Schranke für t = dim(J\|Ω + π(J)\|Ω) über Surjektivität (3t ≥ 2\|Ω\|) | `Q/gemini-16` §3.1 (t ≥ 7, \|Ω\| = 10) | `Q/chatgpt-16` §3.1 (16.7) (t ≥ 8, \|Ω\| = 11) |
| H_K′ = J | `Q/gemini-16` §1 (jede Charakteristik) | `Q/chatgpt-17` §2 (auch bei t = 8) |
| (V1) (Trägerbedingung) gilt bei kleinem Defekt der guten Dimension | `Q/gemini-15` §2: bei dim J₀ = 1; `Q/gemini-16`: Restfall r₀ = 7 | `Q/chatgpt-16` §3 Hinweis: „Bei t = 9 gilt (V1) samt H_K′ = J" (`pr-m10-y-transfer`) |
| Drei-Punkte-/Konikenbedingung auf den Geraden L_ω | (D), `Q/gemini-15` Schritt 4A (Char. 2, D_c(t²) = 0) | (17.3), `Q/chatgpt-17` §3.1 — „zwei Fassungen derselben Aussage" (`pr-m10-inzidenzen` Hinweise) |
| Gerade-L_ω-Gleichungen ℓ_ω (c₂X + c₁Y + Δ = 0) und Sym³(c₂, c₁, Δ) | (S3) Rang 10 auf Ω | (16.8), a × b = (Δ, −c₂, c₁) (`pr-m10-y-transfer` §3.2) |
| Koszul-Kette D_ℓ(H) ⇒ D_ℓ(J) ⇒ D_ℓ(K′) = J | — (stattdessen κ: J³ → Syz(K′) surjektiv, `Q/gemini-16` §1.1) | `Q/chatgpt-14` §3, `Q/chatgpt-17` §2.3 |
| Sym²-/K35-Auswertung auf Y (K35 Grad 2) | (S2); Frobenius-Vorschlag `pr-char2-m14` | K35, K35a/b in `Q/chatgpt-13`–`-17` |
| d = 0 ⇒ Fehler verschwinden; s ≤ 2·dim U ≤ 2g | `Q/gemini-11` (ohne 2 ≠ 0); `pr-char2-m14` | K52 (2 ≠ 0) |
| Rang der Graphabbildung (Graph M bzw. Γ auf Ω) | rk M ∈ {9, 10}; unter (V1) rk M = 9, offen ist χM = 0 (`AL4/schluss.md`); rk M = rk(MT) | r_Γ = rk Γ, (18.12), (18.13); „die Rangzahl neun aus Astras Schluss" folgt aus t = 9 nicht (`Q/chatgpt-18` B2) |
| Suchfrage nur über feste Körper (kann nichts „für alle Körper" ausschließen) | `pr-char2-m9-v1-v2` Hinweise | `pr-m10-y-transfer`: Ausschluss muss t = 8 und t = 9 getrennt treffen |

Empfehlung der Lesungen: „Ein Gegenlesen und Vereinfachen beider Stränge zusammen liegt nahe" (`pr-char2-m9-v1-restfall`); „Kandidat für das gemeinsame Gegenlesen durch Astra zusammen mit gemini-16" (`pr-m10-inzidenzen`).

## 5. Lean-Stand (explorativ, unter `L/`)

Alle Berichte: Lean 4.36.0, Mathlib v4.36.0, `#print axioms` = `[propext, Classical.choice, Quot.sound]`, keine `sorry` außer in Challenge-Köpfen (Angaben der Berichte; README: „no status", Läufe nicht unabhängig wiederholt).

| Paket | Satzname(n) | Aussage | Char. | Bericht |
|---|---|---|---|---|
| 1 `SlopeBrentFixed.lean` | `xi_range_ker`, `minor_mul_mem_Kpp` (T17), `a_mul_Z_le`, `xi_map_Kpp`, `finrank_S_inf_L0` (L1), `projected_direction_bound` (P2), `brent_pair_mem`, `directional_factor`, `directional_d2` (D2*), `directional_projected` (T-01…T-13) | Brent-Fehler im festen Rahmen | frei (kein `hTwo`) | `L/bericht.md` |
| 2 `SlopeBrentMoving.lean` | `moving_brent_range` (L2), `moving_brent_bound` (L3a), `moving_direction_bound` (L3b), `moving_second_brent_range` (L4), `moving_second_direction_range` (T-14…T-18) | Brent-Fehler im bewegten Rahmen | 2 ≠ 0 | `L/bericht-2.md` |
| 3 `SlopeQuadratic.lean` | `quadratic_target_bound` (Q12), `quadratic_witness_injective` (Q17), `quadratic_kernel_bound` (Q18), `rank_directional_H_eq` (L5), `directional_omega_rank`/`moving_joint_budget` (Q19), `rank_EE_le` (Q46), `Y_error_bound` (Q20), `exists_good_direction` (T-40…T-48) | quadratische Kopplung | 2 ≠ 0 | `L/bericht-3.md` |
| 4 `SlopeQuadraticBound.lean` | `quadratic_dimension_budget` (T-49), `quadratic_dim_three` (DIM3, T-50), `quadratic_kernel_inequality`; T-51…T-56 nur als Typ elaboriert | Kernungleichung 5s ≤ 12g + 24d + h* − 2ν | 2 ≠ 0 | `L/bericht-4.md`, `L/bericht-3.md` (T-49…T-56 als Köpfe) |
| 5 `SlopeGrowth.lean`, `SmallRanks.lean` | `degree_one_independent` (K35a), `degree_one_growth` (Wachstumslemma I), `positive_s_defect` (K39a); `rank_3_2_14`, `rank_3_2_20` | m = 14: 69, m = 20: 98 | Wachstum frei; Ränge 2 ≠ 0 | `L/bericht-4.md` (Satzköpfe), kein eigener Bericht |
| 6 `SlopeFiberK52.lean`, `SlopeGrowthTwo.lean` | T-60 `degree_two_independent` (K35b), T-61, T-62 `degree_two_growth`, T-63 `large_s_defect` (K39b), T-64…T-72, T-73 `zero_d_quadratic_bound` (K52), T-74…T-77 `YangBounds.rank_3_2_9`, T-78 `usp_le_g`, T-79…T-81 `zero_d_s_bound` | K52, m = 9 | T-60…T-63 ohne `hTwo`; Rest 2 ≠ 0 | `L/bericht-6.md` |
| 7 `SmallRanksAnyChar.lean`, `SmallRanksNine.lean` | `rank_3_2_14_any` (69 ≤ R, jeder Körper); `nine_short_profiles`, `exclude_nine_short_scaled`, `nine_algorithm_length_bound`, `rank_3_2_9` | m = 14 (jede Char.), m = 9 (45) | 14: alle; 9: 2 ≠ 0 | kein eigener Bericht (`L/bericht-6.md` verweist) |
| 8 | `Upper3x2x9.lean`: `rank_three_two_nine_le_45`; `Solution329`: `rank_three_two_nine_eq_45`; `Solution3214`: `rank_three_two_fourteen_ge_69`; `Solution3220`: `rank_three_two_twenty_ge_98`; `SolutionQuadraticSlope`: `rank_three_two_quadratic_slope_lower_bound` (606m ≤ 125R); `SlopeQuadraticRank.lean` (T-51…T-56) | öffentliche Sätze | 9: 2 ≠ 0 (Obergrenze jeder Körper); 14: alle; 20, 606/125: 2 ≠ 0 | `L/paket-8/bericht-8.md` |
| 9 `YangPlusOne.lean` | `no_short_profile` (privat, Arithmetik), `exclude_yang_short_scaled`, `yang_plus_one_algorithm_length`, `lower_bound_yang_plus_one`; `SolutionYangPlusOne`: `rank_three_two_yang_plus_one` (24m + 7 ≤ 5R, 17 ≤ m) | Yang + 1 für m ≥ 17 | 2 ≠ 0 | `L/paket-9/bericht-9.md` |
| 10 `YangPlusOneSmall.lean` | `lower_bound_yang_plus_one_small`; `Solution3212`: `rank_three_two_twelve_ge_59`; `Solution3213`: `rank_three_two_thirteen_ge_64` | m = 12, 13 (Yang + 1) | 2 ≠ 0 | `L/paket-10/bericht-10.md` |

Pläne: `L/bauplan.md` (Pakete 1–2), `L/bauplan-606.md` (Pakete 3–4, 8), `L/bauplan-k52-m9.md` (Pakete 6–7). README „Exploratory results" (Tabelle): m = 9 (R = 45, ≠ 2), m = 14 (≥ 69, alle), m = 20 (≥ 98, ≠ 2), 606/125 (≠ 2), m ≥ 17 (Yang + 1, ≠ 2).

## 6. Gemeldete Lücken, nicht behoben

„Behoben" nur, wenn eine spätere Lesung es sagt. Fehler: die Lesungen des Begleitchats (`Q/pruefung-*.md`, `AR/pruefung.md`, `pr-m10-korrektur`) melden „kein Fehler gefunden" und sonst Lücken und Nicht-Nachgerechnetes; `AL4/gegenlesen.md` (Astras Gegenlesung, PR 423) meldet Fehler und Lücken, sie stehen in den ersten acht Zeilen der Tabelle. Hinweis (Quelle 4, kein Prüfstand): `Q/gemini-12` Z. 5 meldet „Fehler: Ja" für das im Auftrag gesetzte Ziel dim K₂(H) ≤ 7 bei Fall B; das betrifft den Auftrag, nicht eine Herleitung.

| Datei | Stelle | Gemeldet von | Stand |
|---|---|---|---|
| `Q/chatgpt-15-m10-m11-fehlerkerne.md` | A2.1: „Falls L konstant ist, gibt es gar keine Ausnahme" | `AL4/gegenlesen.md`: Fehler (Gegenrechnung: bei L = 1 und h′ = h₀Q mit echtem Quadratgrad kann b = 0, t ≠ 0 sein) | `Q/chatgpt-18` §0: bestätigt und korrigiert (Ausnahmerichtungen); Korrektur (18.1), (18.2) mit dim HP₁ = 8 in `pr-m10-korrektur` nachgerechnet |
| `Q/chatgpt-15-m10-m11-fehlerkerne.md` | A2.1: dieselbe Ausnahme erreicht die nächste Koszul-Stufe (Beispiel H = ⟨1, X, Y, XY⟩, J = HP₁ + ⟨X⁸, Y⁸⟩, K′ = JP₁) | `AL4/gegenlesen.md`: Fehler | wie oben (`Q/chatgpt-18` §0, A1.2) |
| `Q/chatgpt-15-m10-m11-fehlerkerne.md` | A2.2: „Also f₁ = f₂" ohne Zusatz (konstantes L, zwei verschiedene Faktoren von Q₂) | `AL4/gegenlesen.md`: Lücke | `Q/chatgpt-18` §0: Schluss nicht allgemein gerechtfertigt, A = 0 im gesättigten Zweig neu hergeleitet (A2.2, A2.3); davon (18.4), (18.6) nicht nachgerechnet (`pr-m10-korrektur`) |
| `Q/chatgpt-15-m10-m11-fehlerkerne.md` | A3: Zusatzspalte für (0, 2) und (1, 1) (Eindeutigkeit der speziellen Richtung, unbedingter Zusatz A = 0 bei (0, 2)) | `AL4/gegenlesen.md`: Lücke | `Q/chatgpt-18` A3: Tabelle neu, fünf Zweige offen (siehe 2.1) |
| `Q/chatgpt-15-m10-m11-fehlerkerne.md` | B1: Übergang von v₀P₁ ⊆ E zu „E = v₀P₁" (bei h* = 1 kann eine zusätzliche Syzygie ein zweites Fehlerbild liefern) | `AL4/gegenlesen.md`: Lücke | `Q/chatgpt-18` §0 übernimmt den Befund, verwendet ihn nicht als zusätzlichen Ausschluss; sonst offen |
| `Q/chatgpt-15-m10-m11-fehlerkerne.md` | B3, offener Absatz: „nur … ε_H = 2" als Grenze von (A-K) | `AL4/gegenlesen.md`: Fehler (zwei Funktionale mit derselben Bildgeraden geben v₀P₁ ⊆ E schon bei ε_H = 1) | `Q/chatgpt-18` §0 übernimmt den Befund; sonst offen |
| `Q/chatgpt-17-m10-inzidenzen-richtungsabschluss.md` | §5.2: Formulierung „gemeinsamer Kern … auf V" (Dimension fünf gilt für den Urbildraum der drei Produkte, nicht für den gemeinsamen Nullkern) | `AL4/gegenlesen.md`: Fehler (Rechnung (16.8) bleibt gültig) | `Q/chatgpt-18` §0: übernommen |
| `Q/gemini-16-char2-m9-v1-restfall.md` | §3.3: Zahlentabelle der Stapelränge über GF(64) (Gegenprobe zu 3.2(2)); gedruckte Werte durchgehend um sieben kleiner als die Neurechnung (14, 15, 17 mit 3, 183, 3846 bzw. 14, 16 mit 3, 61); die 186 Paare mit t ≠ 0 und nichttrivialem Kern liegen dennoch auf den drei angegebenen Geraden | `AL4/gegenlesen.md`: Fehler | offen (keine Lesung des Begleitchats dazu) |
| `AR/openrouter/antwort.md` | (G2), g-Aussage zu D1a, Unterraumfassung von (A-K), Schranke (Q), Verallgemeinerung von A15.2 auf s > 0, B.7-Rechnung zur Mindestzahl der Geraden: nicht nachgerechnet | Chat (`AR/pruefung.md`) | offen |
| `Q/chatgpt-18-m10-korrektur-fehlerzweige-graph.md` | A1.1 (L₁ \| Q₂ im nichtkonstanten Fall), A2.2 ((18.4), „fester Block FP5 Grad 0"), (18.6), Zweige (0, 1) und (1, 1) im Einzelnen, (18.12), (18.13); bei (18.10) der Fall mit Nullstellen von B nur gelesen | Chat (`pr-m10-korrektur`) | offen |
| `AL4/schluss.md`, `AL4/geruest.md` | „Die verbleibende Koordinate" (rk M = 9) ist als „offen" überschrieben; keine Lesung des Begleitchats | `AL4/schluss.md` selbst | offen |
| `Q/pr-char2-m9-kopplung.md` | „Ohne Herleitung": T blockdiagonal; „m_ω getragen"; dim J₀ ≥ 1 + e_K, rk Ψ ≤ … | Chat | (V2) später bedingungslos (`pr-char2-m9-v1-v2`); (V1) nur bedingt; dim-J₀-Teil durch Schritt 2 gezählt |
| `Q/pr-char2-m9-v1-v2.md` | (V1) nur bei dim J₀ = 1 oder dim H_K′ + dim(J\|Ω + π(J)\|Ω) = 17; Restfall ≤ 7; 2.1 (ρ, Eindeutigkeit), T = S₁, Liste 4B nicht nachgerechnet; GF(64)/GF(16)-Läufe nicht wiederholt (kein Skript) | Chat | offen |
| `Q/pr-char2-m9-v1-restfall.md` | r₀ = 7 nicht ausgeschlossen; 3.2, (R1)–(R9), GF(64)-Analyse nicht nachgerechnet; Schritt 2 nur gelesen | Chat | offen |
| `Q/pr-m10-y-transfer.md` | (16.5) einzeln, §4, §4.1 nicht nachgerechnet; t ∈ {8, 9} braucht zwei getrennte Widersprüche | Chat | (16.5) später in `pr-m10-inzidenzen` §1 nachgerechnet; Rest offen |
| `Q/pr-m10-inzidenzen.md` | §3.2 (Spektralbedingung), §3.3, §4, §5, §7 nicht nachgerechnet; drei Haushalte offen | Chat | offen |
| `Q/pr-m10-m11-fehlerkerne.md` | A2, A2.1, A2.2, A3-Tabelle, B1, B3 nicht nachgerechnet; A15.2 braucht dim E ≤ 2 und Faktorisierung; ohne H_λ = H ist rk(u_λ\|H) = 1 ≠ ε = 1 (B1) | Chat | offen |
| `Q/pr-m16-m10-restfaelle.md` | B3 (polarisierte Identität, Ebenenteilbarkeit) nicht nachgerechnet; A0-Gleichheit „nur knapp" begründet (für den Ausschluss nicht nötig) | Chat | B3 später in `pr-m10-y-transfer` §1 nachgerechnet |
| `Q/pr-m16-abschluss.md` | R1, L4 (chatgpt-3) in §1 nicht neu hergeleitet; §4 (m = 10) nur gelesen; Gültigkeit „nur unter der nicht neu aufgezählten Restliste und der ungeprüften Prosakette" | Chat | R1, L4 offen; Restliste später durch `restliste/` neu aufgezählt |
| `Q/pr-m9-restfall.md` | A.0 (Rahmenwahl, Nachtrag: von Hand gegen die Lean-Definitionen abgeglichen, „Nicht in Lean"); übernommene Bausteine ohne Lean (Kernungleichung, Satz invariante Räume, K33, K35, K37, Faseridentität, D1, D2*, Φ_D(J³₀) ⊆ D); Teil C nicht nachgeprüft; Yang Lemma 9 nicht gelesen | Chat | teils durch Pakete 3–6 (Kernungleichung, K35a/b) überholt, Rest offen |
| `Q/pr-k52.md` | Gegenbeispiel zur Ω-Lokalisierung von K35 (HK, m = 5) und Lean-Abhängigkeitsliste „nicht gegengelesen" | Chat | offen |
| `Q/pr-k45-m10.md` | L1, L2, L4, L5 selbst; Fälle 1, 2, 5 (alte Zählung) nicht gegengelesen; Hinweis: `Q/gemini-9` Schritt 3 definiert L₀ mit K′ statt K″ | Chat | Fall 5 laut `chatgpt-7` durch K52, Rest offen |
| `Q/pr-char2-m14.md` | „Zu prüfen, ob die Lean-Fassungen von T-05, T-08, T-09, T-10 und der Dimensionsidentitäten ohne 2 ≠ 0 auskommen (T-14 tut es)"; chatgpt-9 (m = 10, Fall 2, t_λ = 0) nicht im Einzelnen nachgerechnet | Chat | m = 14 durch `rank_3_2_14_any` (Paket 7) in Lean; chatgpt-9 offen |
| `Q/pr-invariant-m9.md` | S ⊆ K′, K′ ∩ Z = 0, Θ-Injektivität übernommen; Proportionalität (Schritt 2) nur Skizze; Rahmengleichheit mit Q21 nicht nachgesehen; Abgleich mit Tsyganov u. a. steht aus | Chat | offen |
| `Q/pruefnotiz.md` | Q14, Q22, Q23, Q25, Q26; alles in `chatgpt-3` (Q27, R6, R8, R9); Geminis Charakteristik-2-Teile; Neuheit | Chat | offen |
| `pruefnotiz.md` | bewegter Rahmen liefert Verfahren (PR 370, nur Dateilauf), §9 (Char. 2), Geminis Teile §§2–3, Neuheit | Chat | offen |
| `Q/antigravity-gegenlesen-m16.md` | Alle Urteile „hält" bedingt auf §3 (Eingangssätze, vorgegebene Restliste m = 16, 2 ≠ 0); Python-Skript prüft Identitäten über F₃, F₅, F₁₀₁ | Gemini 4 Neon (Datei) | Eingangssätze: siehe 3.1/3.2 |
| `Q/gegenlesen-astra.md`, `gegenlesen-astra.md` | „Kein eigener Lean-Lauf"; „keine Neuheitsbehauptung" | Astra (Dateiname) | — |
| `restliste/bericht.md` | Sechs Tupel ohne Ausschlussstelle: m = 10 (2), m = 11 (4) | Codex (PR 415) | offen (= Zeilen m = 10, 11 in 2.1) |
| `../astra-lage-3/antwort.md` | 39/8 „Herleitung mit Lücke"; (9) „Vermutung · offen"; `zwischenstand.md`: fehlender Satz b ≤ x (Char. 2) | Astra | offen |
| `Q/chatgpt-7-k52.md` | m = 10, Fall 1: „Offen; echte Gegenprobe gegen unveränderte Ω-Lokalisierung"; Obergrenze 3×2×9 „nicht im Repository gefunden" | ChatGPT | Obergrenze durch `L/paket-8/Upper3x2x9.lean` erledigt; Fall 1 offen |

## 7. Widersprüche und Namenskollisionen

Beide Stellen genannt, nicht entschieden.

### 7.1 Widersprüche und Abweichungen

| # | Gegenstand | Stelle A | Stelle B |
|---|---|---|---|
| W1 | m = 10, Fall 2, Unterfall t_λ = 0 | `Q/chatgpt-12` §4 (Z. 107): „t_λ = 0 nach chatgpt-9–11 ausgeschlossen"; `Q/chatgpt-11` Z. 9: „gesamte Unterfall t_λ = 0 … ausgeschlossen. Offen: unabhängiges Gegenlesen" | `Q/chatgpt-10` Z. 5 (Ergebnis): „Kein vollständiger Ausschluss …"; `Q/pr-char2-m14` letzter Abschnitt: „Offen bleibt genau ein Haushalt (dim HP₂ = 16, b_e = 2 …)" (bezieht sich auf chatgpt-9, nicht auf -10/-11) |
| W2 | Zahl der m = 11-Tupel in chatgpt-12 §4 | `Q/pr-m16-abschluss` „Stand der Länge" (Z. 27ff): „die vier Tupel aus chatgpt-12 §4"; `Q/pr-m10-m11-fehlerkerne` „Stand der Länge" (Z. 36ff): „m = 11: vier Tupel offen" | `Q/chatgpt-12` §4 Tabelle: drei Zeilen für m = 11; `restliste/bericht.md`: das vierte Tupel (3,0,0,0,3,3,0) ist nur über §5 zuordenbar |
| W3 | Tupelliste m = 14, r = 68 | `Q/chatgpt-7` B.2: (0,0,2,0,0,8,8), (0,2,1,0,0,9,9), (1,1,1,0,0,8,7) (mit B1; d ≥ 1); bestätigt durch `Q/pr-k52` und `pr-k45-m10` | `Q/gemini-11` Z. 33: (3,0,0,0,1,6,3), (3,1,0,0,0,7,4), (4,0,0,0,0,6,2) (d = 0), bestätigt durch `pr-char2-m14`; dort „ohne K39b bleibt (2,0,1,0,0,7,5)"; `restliste/aufzaehlung.txt`: `[]` — verschiedene Filtermengen |
| W4 | Definition L₀ | `Q/chatgpt-6` §2.1 / Übergabe §1.2: L₀ = {u ∈ K′ : b₀u ∈ K″} | `Q/gemini-9` Schritt 3: L₀ mit K′ statt K″ (Hinweis in `Q/pr-k45-m10`) |
| W5 | Wortlaut der Rangschranke (9) | `../astra-lage-3/antwort.md` Z. 147: 4·rk(f ↦ B₀Δf mod Q) ≤ 4d_Y + d + 3g | `Q/chatgpt-8` Z. 103: 4t_λ ≤ 4d_Y + d + 3g |
| W6 | Fallzählung m = 10 | `Q/chatgpt-6`, `pr-k45-m10`: Fälle 1–5 (alte Zählung, u. a. (3,1,0,0,1,4,1), (3,2,0,0,0,5,2)); Fall 5 durch K52 (`Q/chatgpt-7` Z. 1104) | `restliste/`, `Q/chatgpt-13`: Fall 1 (3,0,0,0,2,3,0), Fall 2 (3,0,1,0,0,4,1) |
| W7 | (V2) in Charakteristik 2 | `Q/pr-char2-m9-kopplung`: T blockdiagonal „ohne Herleitung" | `Q/pr-char2-m9-v1-v2`: (V2) „gilt bedingungslos" (spätere Lesung) |
| W8 | Länge für m = 16 und Paket 9 | `Q/pr-m16-abschluss`: „Die Länge 78 tritt nicht auf" (Prosa, unter Voraussetzungen) | README „Work in progress": m = 16 nur Prosa; `L/paket-9` verlangt 17 ≤ m (Aufzählung `restliste/` lässt die Bedingung fallen) |
| W9 | m = 12, 13: Art des Belegs | `restliste/bericht.md`: „Prosa" (README-Familienzeile) | `L/paket-10/bericht-10.md`: Lean-Dateien (`rank_three_two_twelve_ge_59`, `…thirteen_ge_64`), später |
| W10 | m = 10, Fall 2: Zahl der offenen Zweige und dim HP₁ | `Q/chatgpt-15` A2/A3, `pr-m10-m11-fehlerkerne`: sechs Zweige (ν, ω), dim HP₁ ∈ {8, 9}, dim HP₂ ∈ {13, 16} | `Q/chatgpt-18` A3: fünf Zweige ((0,0) entfällt), für alle dim HP₁ = 8, dim HP₂ = 13; ältere Stelle durch chatgpt-18 §0 ausdrücklich korrigiert |
| W11 | Bedeutung der Rangzahl neun | `AL4/schluss.md`: im Zweig mit (V1) rk M = 9, offen ist χM = 0 (Charakteristik 2, Frobeniusquadrate) | `Q/chatgpt-18` B2: „Die im Auftrag gemeinte Rangzahl neun aus Astras Schluss stammt dagegen aus dem speziellen neun-dimensionalen Ableitungsbild der char-2-Relation"; bei 2 ≠ 0 folgt aus t = 9 nicht r_Γ = 9 |
| W12 | Stapelränge GF(64), Charakteristik 2, m = 9 | `Q/gemini-16` §3.3: gedruckte Zahlentabelle | `AL4/gegenlesen.md` („Fehler" zu G16 §3.3): Neurechnung ergibt um sieben größere Ränge |

### 7.2 Namenskollisionen (für künftige Aufträge)

| Name | Bedeutungen |
|---|---|
| L1 | Quotientenkern-Lemma dim(S ∩ L₀) = d (`uebergabe-chatgpt.md` §4.3) · „L₁ in chatgpt-4 Z. 26 ausdrücklich nicht" · Lemma L1 „c-Unabhängigkeit auf H" (`Q/gemini-11` Z. 157) |
| L2, L3 | Übergabe: u(J³₀) ⊆ S, Fehlerränge · `Q/gemini-11`: L2 = b_e ≤ dim U, L3 = c_ic_kh-Formel |
| R1…R9 | `Q/chatgpt-3`: R1 (Ableitung), R2…R7, R8/R9 (fester Minorenraum) · `Q/gemini-16`: (R1)–(R9) Gleichungsliste |
| (D) / D / D1…D1e | Inzidenzaussage (`gemini-15`) · Raum D ⊆ K′ × K′ (Faseridentität, D1 = Brent-Gleichung p + \|Y\| = 2k) · D1a–D1e (`chatgpt-12`) |
| S, (S1)–(S10), S1/S2 | S = JP₁ · Suchfrage (`gemini-15`) · Arithmetikschritte (`uebergabe-chatgpt.md` §7) |
| Fall A/B, Fall 1–5, Fall 1/2, Fall 8, Fall 1a/1b | m = 9 Char. 2 · m = 10 alt · m = 10 neu · m = 9 (`chatgpt-5` A.3) · m = 10 Fall 1 (`chatgpt-6` §3) |
| (K), (G1), (G2), (G), (S), (Q) | `AR/openrouter/antwort.md` (Richtungsabschluss, Geradenschranken, Steigung, Zeuge) · K30–K52 (Kette) · (S) auch Suchfrage (S1)–(S10) und S = JP₁ · „G" auch Gruppen und die Gemini-Dateien (in `AL4/gegenlesen.md` bezeichnen C und G die Dateien chatgpt-N bzw. gemini-N) · Q14…Q27 · (18.8) = Astras (Q) |
| T | Operator auf W mit β²w = S₀w + βTw · transzendenter Richtungsparameter, λ = (1, T) (`AR/openrouter/antwort.md`) · T7, T8, T17 (`uebergabe-chatgpt.md`) · T-nn (Lean-Nummern) · T_μ, T_γ: Multiplikator auf einem Block (`Q/chatgpt-18`) |
| K-/Q-/T-Nummern | Q14 in `chatgpt-1` (Zerlegung) und in Lean-Berichten T-xx; Q46 = T-46 = (E-e) |
