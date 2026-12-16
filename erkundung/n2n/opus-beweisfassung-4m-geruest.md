Außerhalb der Stufen, ungeprüft, kein Status.

# Gerüst einer Beweisfassung R(⟨4,2,m⟩) ≥ 6m + 3 für m ≥ 8

Auftrag: `erkundung/n2n/auftrag-opus-beweisfassung-4m-geruest.md`.

## 0. Lesestand und Grenzen

**Lesestand.** Der erste Commit auf `main` mit dem Auftrag ist `d620ba4` („Eintrag Werkzeuge allgemeines n; Auftraege Reste m = 6, 7 und Geruest Beweisfassung“, 16.12.2026). Gelesen habe ich bei `171eda9` (Merge #1349). Zwischen beiden Commits hat sich an den unten genannten Quellen nichts geändert, soweit ich sie benutze.

**Gelesen.** `PROTOKOLL.md`, `CLAUDE.md`, `erkundung/werkzeugregister.md` §A, `erkundung/LANDKARTE.md` (Strang 5), `opus-kette-4210-63.md` und die darin genannten Glieder, soweit unten zitiert, der Familienbericht mit Gegenlesung, die Berichte zu m = 11–15 mit Gegenlesungen, `opus-restlisten-4m-klein.md` mit Programm, die acht Paketberichte A8-1 bis A9-4, die beiden Opus-Lesungen #1317/#1318, die Restberichte der Runden 1–3 (Opus, Antigravity, Astra) und ihre Kreuzlesungen #1329, #1332, #1333, #1336, #1337 und #1340.

**Nicht gelesen.** `pruefvermerke/`. Ich setze keinen Status, und kein Satz hier ist ein Prüfurteil. Wo ich schreibe, dass ein Leser etwas „trägt“, gebe ich nur sein eigenes Urteil wieder.

**Marken.** Wie im Auftrag. **übernommen**: steht so in der genannten Quelle. **hergeleitet**: von mir gerechnet oder nachgeprüft, mit Angabe wie. **vermutet**: nicht gerechnet. Die Programme in §4 liefen gegen `opus-restlisten-4m-klein-programme/restlisten.py`, ohne dass ich daran etwas geändert habe. Die Skripte liegen nur im Notizordner dieser Sitzung. Jeder Aufruf steht in §4 so, dass man ihn nachfahren kann.

**Leser.** „nur Claude“ heißt hier: Alle Gegenleser sind Claude-Modelle (Opus, Fable, Begleitchat). Antigravity (Neon, Hydrogen) zählt nicht als Claude. Astra (Codex) ist ein Modell von OpenAI, also vom selben Anbieter wie die ChatGPT-Autoren. Eine Lesung durch Astra ist darum unabhängig von Claude, aber nicht unabhängig vom Anbieter des Autors. Das steht bei den Einträgen jeweils dabei.

**Projektgedächtnis.** In dieser Sitzung wurden mir keine Prüfurteile und keine Zwischenstände aus einem Projektgedächtnis eingeblendet.

---

## 1. Satz und Aufbau

### 1.1 Satz

**Satz (Ziel der Beweisfassung).** Für jeden Körper K und jedes m ≥ 8 gilt
R_K(⟨4,2,m⟩) ≥ 6m + 3.

**Folgerung.** Die Lille-Tabelle gibt R(⟨4,2,8⟩) ≤ 51. Trägt der Satz, ist er bei m = 8 scharf: R_K(⟨4,2,8⟩) = 51. Die obere Schranke ist **übernommen** (LANDKARTE, Strang 5; Lille-Katalog 39, 45, 51, 58 für m = 6–9). Ob die Lille-Zerlegung für m = 8 über jedem Körper gilt, habe ich nicht geprüft. Die Gleichheit ist darum nur für die Körper behauptet, über denen die Zerlegung existiert. Das muss die Fassung festlegen (§5, Punkt L13).

### 1.2 Aufbau (Gliederung der künftigen Fassung)

| Teil | Inhalt | Quelle der Bausteine |
|---|---|---|
| A | Basis: R ≥ 6m + 2 (Lean). Länge ≤ 6m + 1 ist ausgeschlossen, bei Länge 6m + 2 gibt es keine Nullterme | `lean/paket-n4/N4Small.lean:241` (`n4_rank_ge_six`, m ≥ 6), `N4Large.lean:231` (`n4_rank_ge`, m ≥ 10) |
| B | Normalform über F = k(z), k algebraisch abgeschlossen: Büschel a_i = A_i + zC_i, b_i = B_i + zJ_i, konstantes W, (B4), (SN), 𝒦 = ker Ŵ (dim 2m + 2), Q = 𝒦/B (dim m + 2) | Kette G2–G4 |
| C | Profil (ρ, l, h, δ, s) mit k = m − s, j = k − ρ, q₀ = l − ρ, t. Zahlenbedingungen (S_t), (B+), (C+), Mehrkernschranke, (HK)/(QS)/(P-sub), (ZB), Lemma 1, (Lmin) | G6–G10, Familie §2, 4215 |
| D | Dualspalt und Schlupfbilanz: υ = l + 6 − h, (SB) Δ + η₁ + η₂ = υ, Zustände (Δ, γ, ε), Konstanz bei Δ = 0 | G15, Familie §3.1 |
| E | Allgemeine Scheiben- und Hüllenwerkzeuge: (RH), (PZ+), BLOCK, Lemma 2, ENV | Familie §3 |
| F | m ≥ 16: (FAM) 2m ≤ 32 − 5δ + υ | Familie §4 |
| G | m = 11–15: HK-Filter, danach Musterlemmata (Kette, P5, SL, Bildebene, Schlupf-eins-Werkzeuge) | 4211–4215 |
| H | m = 10: Kette G1–G22 (heute) oder Teil G mit Zusatzlemmata (Vorschlag S1) | `opus-kette-4210-63.md` |
| I | m = 8, 9: Pakete A8/A9, dann Hüllenwerkzeuge der Restrunden, zuletzt Astra | Pakete, Restberichte |

### 1.3 Fallunterscheidungen

**Länge.** Nach Teil A ist nur Länge 6m + 2 ohne Nullterme zu widerlegen. Das gilt für jedes m ≥ 8, weil `n4_rank_ge_six` schon ab m = 6 greift. Für m ≥ 10 liefert `n4_rank_ge` dasselbe. Den Wortlaut der beiden Lean-Sätze habe ich nur an den genannten Zeilen gelesen. Dass Länge 6m + 2 ohne Nullterme die einzige Restlage ist, setzt die Kette (G1, §2.1) voraus. Die Fassung muss es für m = 8, 9 eigens aus `n4_rank_ge_six` ableiten (§5, L1).

**Normalform.** Ein Fall: generische Wahl von x₀ und Basiswechsel (G2, G3). Über einem endlichen Körper geht man zum algebraischen Abschluss. Die Charakteristik bleibt beliebig (Kette §2.1, Antigravity #1256 §1.3).

**Profile, Schlupf, Zustände, Restfälle je m.** Die Zahlen sind **übernommen** aus den genannten Berichten. Die Zeile m = 10 (HK) ist **hergeleitet** mit `restlisten.residue(10)` (§4).

| m | Profile nach dem Grundfilter | nach (HK) | Schlupf υ | offene Zustände, Verlauf | letzte Schlüsse |
|---|---|---|---|---|---|
| ≥ 16 | — | — | υ ≤ 2 (Lemma 1, s ≥ 2) | keine | (FAM); m = 17 über (C+) 20 ≤ 19; m = 16 in drei Fällen (υ = 2: C+; υ = 1: ε = 0 ⇒ l ≤ 13; υ = 0: strikte RH 30 < 30 oder 4s ≤ m) |
| 15 | 1 | 0 | — | (8,17,21,0,7) | HK (d₀ ≥ 4) und P-sub auf D₀: 9 ≤ 7 |
| 14 | 4 | 2 | 1, 2 | 2 Profile | Kette 15, 9, 7, 5, 3 + K7 + Koordinate; FR 20 > 14 |
| 13 | 8 | 4 | 0, 1, 2 | 4 Profile | A, C: Kette bis E₄ + K7; B: FR; D: CS-Z + konstante volle Rückkehr |
| 12 | 19 | 13 | 0, 1, 2 | 13 Profile | Tabelle in 4212: KL/SAT/PW/KQ/K7, SL, κ = 0 + P5, Bildebene δ = 2 Kodim 2, CS/FR/RP/EXT, SV; Kurzschluss (W) 11 > 10 |
| 11 | 32 | 24 | 0, 1, 2 | 24 Profile | Tabelle in 4211 §2: FR, SV, CS, VZ, RP/EXT, KL/DM/PW/K7, SL, P5, Bildebene Rangblock 5 |
| 10 | 238 (139/75/24 nach υ = 0/1/2) | — (G11–G13 geben h ≤ 4k − 10) | 0, 1, 2 | υ = 0: G17; υ = 1: G18 → 2 Profile → G19; υ = 2: 24 → 14 → 6 → 0 | G17 (Q20 + Koszul), G19 (rho7), G20–G22 (Peng–Wu, Kneser, K7) |
| 9 | 38 | (QS ⇒ d₀ = 0) | 0, 1, 2 | Pakete A9-1..4; #1317: 5 Zustände mit Δ = 1; Opus-Rest m = 9: (7,11,16,0,2), q = 5, 6; Runde 2: q = 5 fällt; Runde 3: Lagen (a), (b) | Astra §3 (und §2.1 für den stabilen Zweig mit dim S = 2) |
| 8 | 49 | (QS ⇒ d₀ = 0) | 0, 1, 2 | Pakete A8-1..4; #1318: 9 Zustände; Antigravity-Runden und #1333: 6 | Astra §2.2 (drei Profile mit s = 2), §4.2 (zwei mit δ = 1), §5 ((7,10,16,0,1)) |

Die sechs Zustände bei m = 8 und der eine bei m = 9, die Astra schließt (**übernommen**, `auftrag-codex-astra-rest-4m.md` Z. 13–19):

| m | Profil | Lage |
|---|---|---|
| 9 | (7,11,16,0,2) | Δ = 1, q = 6. Lage (a): γ = 1, dim S = 1, e ≥ 3. Lage (b): X*⊗K ⊆ R^c |
| 8 | (7,10,16,0,1) | Δ = 0, R konstant |
| 8 | (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2) | Δ = 1, γ = 0, stabil |
| 8 | (6,10,15,1,0), (6,10,15,1,1) | Δ = 1, q = 5 |

---

## 2. Lemmaverzeichnis

Jedes Lemma steht einmal da, in der allgemeinsten Form, die eine Quelle hergeleitet hat. Spalten: Aussage mit Voraussetzungen; Quelle; Gegenlesungen mit Urteil des Lesers; Reparatur; Kennzeichen **[nur Claude]**, wenn alle Gegenleser Claude-Modelle sind. Alles in dieser Tabelle ist **übernommen**. Meine eigenen Beobachtungen stehen in der letzten Spalte als „Anm.“.

### L-A Basis und Normalform

| Nr. | Aussage | Quelle | gegengelesen | Reparatur | Kennz. / Anm. |
|---|---|---|---|---|---|
| A1 | R_K(⟨4,2,m⟩) ≥ 6m + 2 für m ≥ 6 (`n4_rank_ge_six`) bzw. m ≥ 10 (`n4_rank_ge`), jeder Körper | `lean/paket-n4/N4Small.lean:241`, `N4Large.lean:231` | Lean-Build; Aussagen-Abgleich des Bündels durch ChatGPT und Antigravity (#1253) | — | Abnahme über Lean, nicht über Prosa |
| A2 | Normalform über F = k(z): x₀ konstant, u Einheit, (B4), (SN), W surjektiv, dim 𝒦 = 2m + 2, dim Q = m + 2 | Kette G2; Beweisfassung §2.1; Moonshot 4210 §2 | Fable #1183; Neon #1167; Antigravity #1256 §1.2 ((SN) aus (B4)); Opus (DS §1) | — | Quelle in m = 10 formuliert; Anm.: die Dimensionen sind m-allgemein |
| A3 | Profilgrößen ρ, l, h, δ, s, k, j, q, t generisch; h basisinvariant | G3 | Fable #1183; Opus | — | **[nur Claude]** |
| A4 | Budget 3m + h ≤ l + 3 dim Q, also h ≤ l + 6 | G4; `antigravity-gegenlesung-gleichheitsfamilie.md` §1 | Neon #1171 (ohne Längenannahme) | — | folgt auch aus (DS) |
| A5 | (S_t): h ≥ 2ρ + δ + t, q ≤ 2t; (Zahl) j ≤ 2δ | G6 | Fable #1183; (S) auch Neon #1171 | — | (Zahl) **[nur Claude]** |
| A6 | (MP), (MPmix), (Line): δ = 1 ⇒ T ⊆ K_C, t ≤ ρ − 1 | G7; Moonshot alle m §4.1 | Fable #1183, #1187; Antigravity #1278/#1279 (Kettenlesung) | — | — |
| A7 | δ ≤ 3; (B+) l ≤ 3ρ − max(δ, j), t ≤ ρ − max(0, j − δ); Bildgeradeninvarianz δ = 1, s ≥ 2 ⇒ q ≤ 2ρ − 4; (C+) p ≤ 3(k − t) | G8; Länge 62 §2 | Opus (Kette §4: trägt); Antigravity teil2 (#1278) | — | — |
| A8 | (C+) erste Ungleichung 2q ≤ 3t + k − p | G10; Moonshot alle m Lemma 1 | Fable #1187; Antigravity #1256 §3.2 | — | — |
| A9 | Mehrkernschranke: s ≥ 2 ⇒ p ≥ 5 und s ≤ 5 (bei m = 10); s = 1 ⇒ p = 3; Formen (P5), (P7), (I1) | G9; Beweisfassung §§3.1–3.4; `N4Barrier.lean`, `N4Coupling.lean` | Antigravity #1256, #1260; Fable #1183 | — | teils in Lean |

### L-B Zahlenbedingungen

| Nr. | Aussage | Quelle | gegengelesen | Reparatur | Kennz. / Anm. |
|---|---|---|---|---|---|
| B1 | (ZB) Zahlenbedingungen; Lemma 1: s ≥ 2 ⇒ υ ≤ 2; für m ≥ 15 ist s ≥ 2; (Lmin) l ≥ 3ρ + 2δ − 12 + 2υ; (AB) | Familie §2 | Opus #1295 (trägt, 7 Präzisierungen) | — | **[nur Claude]**. Anm.: Präzisierung 6 gibt υ ≤ 2 schon für 11 ≤ m ≤ 40 |
| B2 | (HK) s − d₀ ≤ 3k − h | Kette G11; Beweisfassung §3.5 | Antigravity #1256 §1.2; Begleitchat | — | — |
| B3 | (QS): d₀ ≥ 1 ⇒ d₀ + 9 ≤ m (aus dem höheren Abschluss (AS), mit Frobenius-Abstieg in jeder Charakteristik) | `fable-grundfragen.md` §3.3; Moonshot Steigung §4.1 | Opus #1232 | — | **[nur Claude]**. Anm.: für m ≤ 9 erzwingt (QS) d₀ = 0 |
| B4 | (P-sub): d₀ ≥ 2 ⇒ d₀ + 5 ≤ s (Mehrkernschranke auf dem inneren Kern) | `chatgpt-4215-letztes-profil.md` | Opus #1301 (trägt) | — | **[nur Claude]** |
| B5 | m = 10: D₀ ≠ 0 ist unmöglich (Astras Veronese-Modell), also h ≤ 4k − 10, k ≥ 5 | G11–G13; `grad-zwei-astra/bericht.md` | Antigravity #1256, #1260; Opus #1208 | — | nur für m = 10 nötig (S1) |

### L-C Dualspalt, Schlupf, Scheiben

| Nr. | Aussage | Quelle | gegengelesen | Reparatur | Kennz. / Anm. |
|---|---|---|---|---|---|
| C1 | (KW), (AK), (N), (DS) Δ ≤ υ, (SB) Δ + η₁ + η₂ = υ, bei jeder Länge 6m + e | G15; Moonshot 4210 §§3–4.3 | Opus #1226 (trägt); Antigravity #1278/#1279 | — | Punktklassenlemma und stabiles (ZS) aus G15 werden nicht gebraucht (Familie §5; #1295 Präz. 4) |
| C2 | (RH) mit Striktheit | Familie §3.2 | Opus #1295 | — | **[nur Claude]** |
| C3 | (PZ+-a), (PZ+_m): Verlust höchstens 4ε | Familie §3.3–3.4 | Opus #1295 | — | **[nur Claude]** |
| C4 | BLOCK (Blockzerlegung über den linearen Kneser-Satz), RP links, statische Restriktion | Familie §3.4; Mirandola–Zémor arXiv:1501.06419 Thm. 3.3 | Opus #1295; Opus #1251 (Schlupf zwei) | — | **[nur Claude]**; Kneser-Satz fremd übernommen |
| C5 | Lemma 2 (Scheibenwahl) ε ≤ Δ − γ, ENV | Familie §3.4 | Opus #1295 | — | **[nur Claude]**; ersetzt die Dualklassifikation G16 |
| C6 | (FAM) 2m ≤ 32 − 5δ + υ; daraus l ≤ 5ρ − 2m + 4υ | Familie §4 | Opus #1295 | — | **[nur Claude]**; schließt m ≥ 16 |

### L-D Musterlemmata (gesättigte und fast gesättigte Lagen)

| Nr. | Aussage | Quelle | gegengelesen | Reparatur | Kennz. / Anm. |
|---|---|---|---|---|---|
| D1 | Konduktorkette in m-Form: KL, SL, H′, R3, SAT, DM_m, PW_m (PW*), c = 1, KR/KQ, W, W2, K7 (linearer Kneser) und Koordinatenschluss; Kettenende bis E₄ | `chatgpt-4210-rest6-kopplung.md` (m = 10); 4211–4214 je §§ „Kette“ | rest6: Opus #1267 (trägt, 10 Präz.), Astra #1271 (DM, PW*/E0/E1, K7 tragen); m = 13, 14: Opus #1306; m = 12: Opus #1309; m = 11: Opus #1311; neues Kettenende 9, 5, 3: A8-3, Opus #1318 | — | KL, SL, H′, R3, SAT, KR/KQ, W, W2 **[nur Claude]**. DM, PW*, K7 auch Astra, aber nur bei m = 10. Anm.: das Register nennt die m-Form „nur Prosa“, obwohl #1306 sie gelesen hat |
| D2 | κ = 0 (h = 3ρ) mit (P5) | 4211, 4212; A9-3 | Opus #1309, #1311, #1317 | — | **[nur Claude]** |
| D3 | Bildebene bei δ = 2: c = 2, (INV); Kodimension 2 (4212); Rangblock 5 (4211); kleine Rangblöcke (A9-4) | 4211, 4212, A9-4 | Opus #1309, #1311, #1317 | — | **[nur Claude]** |
| D4 | (BR2): bei δ = 2, j = 2 gilt l − ρ ≤ 2(ρ − 2) | A9-4 | Opus #1317 | — | **[nur Claude]** |
| D5 | (RK7)/(RK+): Teilkern-(P7) bei t mit kleinem Rest | A9-4 | Opus #1317 | — | **[nur Claude]**. Anm.: bei m ≤ 9 setzt es d₀ = 0 voraus (QS). Für m ≥ 10 ist es nicht nachgeprüft |
| D6 | Schlupf-eins-Werkzeuge: (CS)/(CS-Z), (FR-V), (VAR), (VZ), (DC), (RP), (SLICE), (EXT), (FR-proj), (ANN), Trägerbilanz | `chatgpt-4210-schlupf-eins.md` §§2–3; `chatgpt-4210-rho7.md`; 4211 §8 | Opus #1238 (Schlupf eins), #1244 (rho7), #1311; Antigravity #1278/#1279 (G18, G19) | — | VZ und FR-proj nur in Opus-Lesungen: **[nur Claude]** |
| D7 | G19: die Profile (7,11,16,0,3) und (7,12,17,0,3) bei m = 10, Δ = 1 fallen | `chatgpt-4210-rho7.md` | Opus #1244; Antigravity #1278/#1279 | — | in m = 10 formuliert |

### L-E Konstanter Zustand (Δ = 0)

| Nr. | Aussage | Quelle | gegengelesen | Reparatur | Kennz. / Anm. |
|---|---|---|---|---|---|
| E1 | (KON), (ROOT), (FR) 4s ≤ m, (SV) 3m − l ≤ 3(ρ − δ), (STR) 3m − l < 3ρ, alle bei konstantem R | `chatgpt-4210-gesaettigt.md` §2 | Opus #1229; Antigravity #1278/#1279 | — | — |
| E2 | Wurzel-Starrheit WS1–WS3: dim T + 3(m − ρ) ≤ m; ρ − δ ≥ 3(m − ρ) + [j > 0]; nur bei konstantem R | A9-1 §3; A8-1 §3.2 | Opus #1317, #1318 | — | **[nur Claude]** |
| E3 | Q20/Q10 ohne Sättigung: 10s ≤ m + l; WEDGE in Charakteristik 2; m-freier Transfer | A9-1 §4.1; A8-1 §4 | Opus #1317, #1318 | — | **[nur Claude]** |
| E4 | (CDIM) dim 𝒞 = 3m + h; C40; BEXT; Kern ohne zerlegbaren Bivektor (Klein-Quadrik, nur n = 4) | A9-1 §4.2 | Opus #1317 | — | **[nur Claude]** |
| E5 | (SC), (ROW): n_S ≥ 2(m + l), Überschuss λ | A8-1 §6 | Opus #1318 | — | **[nur Claude]**; allein kein Ausschluss |
| E6 | G17 §3: (8,12,18,0,2) bei m = 10 fällt über Q20 und Koszul (Fälle a = 0, 1) | `chatgpt-4210-gesaettigt.md` §3 | Opus #1229 | — | **[nur Claude]**? Antigravity #1278/#1279 nennt G17; den Abschnitt §3 dort habe ich nicht nachgeschlagen |

### L-F Hüllenwerkzeuge und Restschlüsse (m = 8, 9)

| Nr. | Aussage | Quelle | gegengelesen | Reparatur | Kennz. / Anm. |
|---|---|---|---|---|---|
| F1 | Konstante Hülle (HH, HH9), Gleichheitsfall (GL), kein konstanter Zweikern (KZ), AG9, Container (CT) e ≤ dim 𝔊 − g | A8-2 §5.1; `opus-rest-4m-m9.md` §§2–4 | Opus #1318; Neon #1340 (trägt); Hydrogen #1332 (trägt mit Reparatur) | KZ §4.7 braucht Skalarerweiterung F → F̄ (#1332) | — |
| F2 | (QZ) quadratische Injektivität auf konstanter Scheibe unter (AZ); Zweierscheibe gibt q ≥ 6 | A8-2 §5.2 | Opus #1318 | — | **[nur Claude]** |
| F3 | Ankertransport (TR) bei j = 0; Q20-Hülle dim R⁺ ≥ 20; (HULL) dim R⁺ ≤ dim R^c + 3 | A9-2 §§5.2–5.3; `antigravity-rest-4m-m8.md` §1 (TR8) | Opus #1317, #1333 | — | **[nur Claude]** |
| F4 | Rang-eins-Scheibenlemma | A9-2 | Opus #1317 | — | **[nur Claude]** |
| F5 | SPEC-t: dim(R_z ∩ W⊗K) ≥ l − ρ für jede Ebene W; Gleichheit ⇒ W⊗K ⊆ R_z | `antigravity-rest-4m-m8.md` §1 | Opus #1324 (nachgerechnet), Neon #1329, Opus #1333 | — | Autor Antigravity |
| F6 | (SJ) t ≤ 2q − m; (PR) 2 dim J ≤ l − ρ im Gleichheitsfall l − ρ = 2t | `opus-rest-4m-runde2.md` §3 | Neon #1329, #1340; Hydrogen #1332 | — | Autor Opus, Leser Antigravity |
| F7 | Eigenwerttechnik und Wurzelzählung (WZ), BT; bei Δ = 0, s = 1, l − ρ = 2t | `antigravity-rest-4m-m8-konstant.md` §2; `opus-rest-4m-runde3.md` §2 | Opus #1328, #1333; Neon #1340 | BT: „mindestens eins“ statt „genau eins“ (#1332) | auf der Hülle nicht übertragbar (`versuche/V-R4M-runde3-eigenwert.md`) |
| F8 | Bewegte Zusatzzeile: dim ker(E: X⊗T → Y) ≤ 2 (stabiler Fall, dim S = 2, dim T = 3, s = 2) | `codex-astra-rest-4m.md` §2.1 | Opus #1336, Neon #1337 | — | Autor Astra |
| F9 | Zähllemma: gemischte Klassen tragen höchstens d bzw. 2d bei, wenn die Auswertung höchstens eine Kerndimension hat | Astra §4.1 | Opus #1336, Neon #1337: beide „trägt mit Reparatur“ | Zwischenbehauptung g ≤ 2d falsch; Fallunterscheidung nach Kerndimension (beide Leser unabhängig, gleiche Lücke) | — |
| F10 | Generische Faser vom Grad ≤ 1 (linearer Faktor oder feste rechte Gerade) bei (7,10,16,0,1) | Astra §5 | Opus #1336, Neon #1337 | — | — |
| F11 | Brücke e ≤ 1 bei m = 9 über B_z ⊆ J₀ und (CT) | Neon #1340 (Einzeiler) | nur der Urheber | — | Anm.: Astra (`codex-astra-4m-m6-m7-paket-a.md`) nennt die allgemeine Schranke e ≤ 1 bei γ = 1, dim S = 2 „unbegründet“. Die Brücke gilt nur bei m = 9 |
| F12 | `antigravity-rest-4m-m8.md` §4 (Q-Komm-2 und die Lage, die Astra §2.2 übernimmt) | ebenda | Opus #1333 | — | Neon #1337 sagt ausdrücklich, dass es §4 nicht geprüft hat. **[nur Claude]** |

### L-G Nur in der heutigen m = 10-Fassung

| Nr. | Aussage | Quelle | gegengelesen | Kennz. / Anm. |
|---|---|---|---|---|
| G-14 | 238er-Filter (139/75/24) | Moonshot 4210 §5; Länge 62 §5 | Skript vom Begleitchat und von Opus nachgerechnet | **[nur Claude]**; entfällt bei S1 |
| G-16 | Dualklassifikation bei Δ ≤ 1, nichtstabil | Moonshot 4210 §4.2 | Opus | **[nur Claude]**; durch C5 ersetzt (S3) |
| G-18 | υ = 1 ⇒ Δ = 1 und eines von zwei Profilen | Schlupf eins | Opus #1238; Antigravity | allgemeine Teile in D6 |
| G-20, G-21 | Schlupf zwei 24 → 14 → 6 | Schlupf zwei, rest14 | Opus #1251, #1261; Antigravity (G20, G21) | entfällt bei S1 |
| G-5 | ρ ≥ 3 | Beweisfassung §2.2 | Fable | nicht nötig (Kette §2.6) |

---

## 3. Abhängigkeitsgraph

### 3.1 Lemma ⇒ Lemma

**übernommen** aus den §§ „Eingänge“ der Quellen. Die Kanten bei D6/E1 hat Opus #1311 §8 zusammengestellt.

```mermaid
graph TD
  A1[A1 Lean 6m+2] --> A2[A2 Normalform]
  A2 --> A3[A3 Profil] --> A4[A4 h ≤ l+6]
  A3 --> A5[A5 S_t] --> A7[A7 B+ C+ δ≤3]
  A3 --> A6[A6 MP Line] --> A7
  A3 --> A9[A9 Mehrkern P5 P7]
  A7 --> A8[A8 C+ erste]
  A9 --> B2[B2 HK]
  B3[B3 QS] --> B2
  B4[B4 P-sub] --> B2
  A4 --> C1[C1 DS SB N]
  A8 --> B1[B1 ZB Lemma1 Lmin]
  C1 --> B1
  C1 --> C2[C2 RH]
  C1 --> C3[C3 PZ+]
  C3 --> C4[C4 BLOCK Kneser]
  C1 --> C5[C5 Lemma 2 ENV]
  C2 --> C6[C6 FAM]
  C4 --> C6
  C5 --> C6
  B1 --> C6
  C1 --> E1[E1 KON ROOT FR SV STR]
  E1 --> E2[E2 WS]
  E1 --> E3[E3 Q20]
  E3 --> E6[E6 G17 §3]
  E1 --> E4[E4 CDIM]
  E1 --> E5[E5 ROW SC]
  C1 --> D6[D6 Schlupf-eins CS FR-V VAR VZ RP EXT]
  E1 --> D6
  D6 --> D7[D7 rho7]
  C4 --> D1[D1 Konduktorkette K7]
  A9 --> D2[D2 κ=0 P5]
  A7 --> D3[D3 Bildebene]
  D3 --> D4[D4 BR2]
  A9 --> D5[D5 RK+]
  C1 --> F1[F1 HH GL KZ CT]
  E3 --> F3[F3 TR Q20-Hülle HULL]
  F1 --> F3
  F1 --> F2[F2 QZ]
  F1 --> F5[F5 SPEC-t]
  F5 --> F6[F6 SJ PR]
  E1 --> F7[F7 WZ BT]
  F1 --> F8[F8 Zusatzzeile]
  F7 --> F9[F9 Zähllemma]
  F7 --> F10[F10 Faser]
  F1 --> F11[F11 Brücke e≤1]
```

### 3.2 Restfall ⇒ Lemmata

| m | Restfall | braucht |
|---|---|---|
| ≥ 16 | alle | A1–A9, B1, C1–C6 |
| 17 | Randfall | zusätzlich A8 (C+) |
| 16 | υ = 0 | C2 strikt oder E1 (FR 4s ≤ m; Opus #1295 Präz. 5) |
| 15 | (8,17,21,0,7) | B2, B3, B4 |
| 14 | (7,15,19,1,5) | D1 (Kette 15, 9, 7, 5, 3; K7; Koordinate) |
| 14 | (9,16,22,0,5) | E1 (FR) |
| 13 | A (7,15,19,1,4), C (6,12,16,1,5) | D1 bis E₄ |
| 13 | B (9,15,21,0,4) | E1 (FR) |
| 13 | D (8,14,19,0,5) | D6 (CS-Z), E1 (konstante volle Rückkehr) |
| 12 | 13 Profile | D1, D2, D3 (Kodim 2), D6, E1 (SV); Kurzschluss (W) |
| 11 | 24 Profile | D1, D2, D3 (Rangblock 5), D6 (VZ, RP, EXT), E1 (FR, SV); Nr. 9 mit γ ∈ {0, 1} |
| 10 | υ = 0 | E1, E6 |
| 10 | υ = 1 | D6, D7 |
| 10 | υ = 2 | C4, G-20, G-21, D1 |
| 9 | A9-1 (6 Profile) | E2, E3, E4 |
| 9 | A9-2 (12; 7 fallen) | F3, F4 |
| 9 | A9-3 (12) | D1, D2 |
| 9 | A9-4 (9) | D3, D4, D5 |
| 9 | 5 Zustände Δ = 1 | F1 (HH9, GL, KZ, AG9, CT), dann F6 (q = 5) |
| 9 | (7,11,16,0,2), q = 6, Lagen (a), (b) | F7 (Runde 3), F8, F11, Astra §3 |
| 8 | A8-1 (15; 13 fallen) | E2, E3, E5 |
| 8 | A8-2 (18; 11 fallen) | F1 (HH), F2 |
| 8 | A8-3 (12) | D1 mit Kettenende 9, 5, 3 |
| 8 | A8-4 (9) | D3, D4, D5 |
| 8 | Nr. 3, 4 aus #1318 | F5, F3 (TR8, Q20-Hülle) |
| 8 | (7,9,15,0,1) | F7 |
| 8 | (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2) | F8, F12 (Astra §2.2) |
| 8 | (6,10,15,1,0), (6,10,15,1,1) | F9 (mit Reparatur) |
| 8 | (7,10,16,0,1) | F7 (WZ), F10 |

---

## 4. Vereinfachungen

**Rechnungen.** Kleine Skripte im Notizordner importieren `restlisten.py` mit `sys.argv = ['x', 'none']` und rufen `residue(m)` und `classify(m, row)` auf. Dazu kommen die Zahlentests WS3, BR2 und RK+ in den Formen aus E2, D4 und D5. Die Laufzeit liegt unter einer Sekunde.

### S1. m = 10 in das Schema von m = 11–15

**hergeleitet (Zahlen).** `residue(10)` gibt 41 Profile nach dem Familienfilter, davon 34 nach (HK) mit d₀ ∈ {0, 1}. Setzt man B5 voraus (d₀ = 0 bei m = 10), bleiben 30. Davon fallen 6 schon an den Tests des konstanten Zustands (FR, SV, STR). 18 ordnet `classify` den Mustern aus 4211–4214 zu: 6 Kette + K7, 5 Schlupf-eins-Werkzeuge, 4 Bildebene, 2 κ = 0 + P5, 1 SL. Sechs bleiben ohne Muster. Die Tabelle nennt sie, dazu als siebtes (6,11,15,0,4), das es nur ohne B5 gibt:

| Profil | υ | Δ | Schluss | Herkunft |
|---|---|---|---|---|
| (5,12,16,2,3) | 2 | 2 | BR2: l − ρ = 7 > 6 = 2(ρ − 2) | D4 |
| (6,11,15,0,4) | 2 | 2 | fällt schon bei d₀ = 0 durch (HK); bei d₀ = 1 nur t = 3 und RK+ verlangt 7 ≥ 8 | B5 oder D5 |
| (7,11,16,0,3), (7,12,17,0,3) | 1 | 1 | G19 | D7 |
| (7,12,18,1,1), (7,12,18,1,2) | 0 | 0 | WS3: 6 ≥ 9 + 1 falsch | E2 |
| (8,12,18,0,2) | 0 | 0 | WS3 reicht nicht (8 ≥ 6); Q20 10s = 20 ≤ 22 reicht nicht; G17 §3 (Q20 + Koszul) | E6 |

**hergeleitet (Hand).** Q20-Hülle (dim R⁺ ≥ 20, mit dim D′ ≤ 2 aus konstantem FR) gegen HULL (m + l + 2 = 23) schließt (7,11,16,0,3) bei m = 10 nicht aus. G19 bleibt also nötig.

**hergeleitet (Zahlen).** Vier Profile bei m = 10 bestehen (HK) nur mit d₀ ≥ 1: (4,7,11,1,5), (5,11,15,1,4), (6,10,15,0,4), (6,11,15,0,4). Ebenso bei m = 11 (5,10,14,1,5) und (7,13,18,0,4) sowie bei m = 12 (6,13,17,1,5). Ab m = 13 gibt es keines mehr. Die Muster aus 4211/4212 sind laut Opus #1309/#1311 ohne D₀ = 0 geführt. Die Werkzeuge aus A8/A9 (WS3, BR2, RK+) stammen dagegen aus m ≤ 9, wo (QS) d₀ = 0 erzwingt. **vermutet:** Benutzt man sie bei m = 10, braucht man B5. Deshalb bleibt B5 im Vorschlag.

**Vorschlag (vermutet).** m = 10 führt man wie m = 11–14: B5, dann (HK) mit d₀ = 0, die Muster aus Teil G, dazu D4, D7, E2 und E6. Es entfallen G-14 (238er-Filter), G-16, die Fallbuchhaltung von G-18 und G-20/G-21 (Schlupf zwei, rest14). **Einsparung (geschätzt):** Schlupf zwei und rest14 haben zusammen gut 10 000 Wörter, der 238er-Filter mit Abgleich etwa 2 000. Hinzu kommen eine Tabelle mit 30 Zeilen und Verweise auf Teil G, etwa 1 500 Wörter. Netto sind das rund 10 000 Wörter.

**Prüfpunkt.** Ob G17 §3 und G19 bei m = 10 B5 voraussetzen, steht nicht in den Quellen. Die Kette G1–G22 legt nur die Reihenfolge fest (Kette §2.4).

### S2. Muster statt Einzelberichte für m = 8–15

**hergeleitet (Zahlen).** `classify(m, ·)` ordnet für m = 11 alle 16 Profile nach den Zahlentests einem Muster zu, für m = 12 alle 9, für m = 13 alle 3 und für m = 14 das eine. Bei m = 15 und 16 bleibt keines. Die Einzelberichte folgen also festen Mustern.

**Vorschlag (vermutet).** Die Beweisfassung führt die Musterlemmata D1–D6 und E1–E2 einmal in m-Form. Für m = 8–15 kommt dazu eine Tabelle „Profil, Zustand, Muster, eingesetzte Zahlen“ mit Programm. Einzelargumente bleiben nur für die Lagen, die kein Muster deckt: die Astra-Fälle, (7,11,16,0,2) bei m = 9, D7 und E6. **Einsparung (geschätzt):** Die Berichte 4211–4214 umfassen etwa 17 800 Wörter, A8-1 bis A9-4 etwa 32 000. Davon sind schätzungsweise 60 % Wiederholung der Muster. Ersetzt man sie durch einmalige Lemmata (etwa 8 000 Wörter) und eine Tabelle, sinkt der Umfang um etwa 25 000 Wörter.

**Risiko.** Die m-Form von D1 ist in den Quellen nur am Profil durchgerechnet. Die Kettenlängen und das Kettenende (E₄ bei m = 13, 14; 9, 5, 3 bei m = 8) unterscheiden sich. Eine einheitliche Kettenformel ist **vermutet**, nicht hergeleitet.

### S3. Lemma 2 statt Dualklassifikation

**übernommen** (Familie §5; Opus #1295). C5 (ε ≤ Δ − γ) ersetzt G-16. Die Fassung sollte G-16 nicht mehr führen. **Einsparung:** etwa 1 500 Wörter.

### S4. Überflüssige Lemmata

**übernommen.** G-5 (ρ ≥ 3), das Punktklassenlemma und stabiles (ZS) aus G15 sowie die Filterbedingungen E und L der Kette werden nicht gebraucht (Kette §2.6; Familie §5; Opus #1295 Präz. 4). Ebenso entfallen (Vel) und Lemma 1 aus `chatgpt-grad-zwei.md` (Kette §4.7).

### S5. Kürzere Endschritte aus den Gegenlesungen

**übernommen.** (W) 11 > 10 statt Blocklemma bei m = 12 (Opus #1309). Bei m = 16, υ = 0 genügt 4s ≤ m statt der strikten RH (Opus #1295 Präz. 5). Die strikte Wurzelschranke 3m − l < 3ρ macht einige Δ = 0-Zweige in 4211–4214 trivial (Präzisierungen in den Opus-Gegenlesungen zu m = 11–14; die genaue Stelle muss die Fassung nachtragen).

**hergeleitet (Zahlen).** Gezählt sind die Profile, die (HK) bestehen und einen Zustand mit Δ = 0 haben (bei m = 10 mit d₀ ∈ {0, 1}). Bei m ≥ 11 schließt WS3 allein jeden dieser Zustände, FR und SV sind dafür nicht nötig. STR schließt in keiner Zeile etwas, das WS3 nicht schon schließt. Zählung je m:

| m | Profile mit Δ = 0-Zustand | WS3 schließt | auch FR oder SV schließt | keiner schließt |
|---|---|---|---|---|
| 8 | 19 | 10 | 4 (SV) | 9 |
| 9 | 22 | 18 | 16 | 4 |
| 10 | 10 | 9 | 7 | 1 = (8,12,18,0,2) |
| 11 | 11 | 11 | 11 | 0 |
| 12 | 5 | 5 | 5 | 0 |
| 13 | 1 | 1 | 1 | 0 |
| 14 | 1 | 1 | 1 | 0 |

**Vorschlag (vermutet):** Den konstanten Zustand bei m ≥ 10 führt man einheitlich über E2 (WS3) und für (8,12,18,0,2) über E6. FR und SV braucht man dann nur noch als Eingang von WS3 (WS3 folgt aus SV, Opus #1317). **Einsparung:** etwa 1 000 Wörter in 4211–4214. Der Preis: E2 (nur Claude gelesen) wird tragend für m ≥ 11, wo heute FR/SV tragen.

### S6. HK/P-sub als Vorfilter

**hergeleitet (Zahlen, aus dem Programm).** (HK) mit (QS) und (P-sub) verkürzt die Restlisten m = 11–15 von 32, 19, 8, 4, 1 auf 24, 13, 4, 2, 0. Die Berichte 4211–4214 sind vor diesem Filter entstanden. **Vorschlag:** Filter vor die Muster stellen. Damit entfallen 8 + 6 + 4 + 2 Profilbehandlungen. **Einsparung:** etwa 3 000 Wörter.

### S7. Lemma 1 für alle m

**übernommen** (Opus #1295 Präz. 6; Familie §2). s ≥ 2 ⇒ υ ≤ 2 gilt für jedes m. Für 11 ≤ m ≤ 40 folgt υ ≤ 2 sogar ohne s ≥ 2. **Vorschlag:** Lemma 1 einmal in Teil C formulieren, nicht je m.

### S8. Reihenfolge

**vermutet.** Teil C (HK) kann vor Teil D (Dualspalt) stehen, denn (HK) braucht nur A9 und B3/B4. Ebenso kann der konstante Zustand (E1–E6) vor den Hüllenwerkzeugen stehen. Die Kette G1–G22 legt das nicht fest.

### S9. Nicht ersetzbar

**vermutet.** Die Konduktorketten (Δ = 2, gesättigt) lassen sich durch die Wurzel- und Hüllenwerkzeuge nicht ersetzen. Diese brauchen konstantes oder fast konstantes R_z. Die Lücke zwischen R_z und R⁺ verhindert den Transfer (`opus-rest-4m-runde3.md` §3.4; `versuche/V-R4M-runde3-eigenwert.md`). Für Sättigungsmuster gibt es keinen Ersatz durch SPEC-t/SJ: Beide greifen nur im Gleichheitsfall l − ρ = 2t.

---

## 5. Lesebedarf

Diese Glieder brauchen vor einer Abnahme noch eine Lesung außerhalb von Claude. Bei Gliedern mit Autor ChatGPT zählt Astra als Leser außerhalb von Claude, aber nicht als Leser außerhalb des Anbieters.

| Nr. | Glied | heutige Leser | was fehlt |
|---|---|---|---|
| L1 | Ableitung „nur Länge 6m + 2 ohne Nullterme“ für m = 8, 9 aus `n4_rank_ge_six` | — | Abgleich Lean-Aussage gegen Prosa-Normalform bei m = 8, 9 |
| L2 | Familie: B1, C2–C6 | Opus #1295 | Leser außerhalb von Claude für den ganzen Bericht; Kneser-Satz als Fremdzitat abgleichen |
| L3 | B3 (QS), B4 (P-sub) | Opus #1232, #1301 | ein Leser außerhalb von Claude; Zählung `hk_teilraum.py` außerhalb nachfahren |
| L4 | D1 in m-Form (KL, SL, H′, R3, SAT, KR/KQ, W, W2; Kettenenden E₄ und 9, 5, 3) | Opus #1306, #1309, #1311, #1318 | Astra hat nur DM, PW*, K7 bei m = 10 gelesen; m-Form und Kettenenden fehlen. Außerdem das Register auf #1306 nachführen |
| L5 | D2, D3 (Kodim 2, Rangblock 5, kleine Rangblöcke), D4, D5 | Opus | Leser außerhalb von Claude; bei D5 klären, ob d₀ = 0 vorausgesetzt ist |
| L6 | D6: VZ, FR-proj | Opus #1311 | ein Leser außerhalb von Claude |
| L7 | E2–E5 (WS, Q20-Transfer, CDIM/C40/BEXT, ROW/SC) | Opus #1317, #1318 | ein Leser außerhalb von Claude; wird bei S5 tragend für m ≥ 11 |
| L8 | E6 (G17 §3) | Opus #1229 | nachschlagen, ob Antigravity #1278/#1279 §3 gelesen hat |
| L9 | F2 (QZ), F3 (TR, Q20-Hülle, HULL), F4 | Opus #1317, #1318, #1333 | ein Leser außerhalb von Claude |
| L10 | F12: `antigravity-rest-4m-m8.md` §4 | Opus #1333 | ein Leser außerhalb von Claude (Neon #1337 hat §4 ausgelassen); Astra §2.2 hängt daran |
| L11 | F11 (Brücke e ≤ 1 bei m = 9) | nur Neon (Urheber) | ein zweiter Leser; Abgrenzung zur „unbegründeten“ allgemeinen Schranke |
| L12 | A3, A5 (Zahl), G-14 | Fable, Opus, Begleitchat | ein Leser außerhalb von Claude; bei S1 entfällt G-14 |
| L13 | Lille-Zerlegung für m = 8 (51) | — | Körper prüfen, über denen sie gilt, bevor „scharf über jedem Körper“ dasteht |
| L14 | Vollständigkeit der Restlisten (`zaehlung.py`, `hk_teilraum.py`, `restlisten.py`) | Opus (nachprogrammiert), Begleitchat | unabhängige Nachrechnung außerhalb von Claude |
| L15 | Kneser-Satz (Mirandola–Zémor Thm. 3.3), Peng–Wu | übernommen | Wortlaut der Voraussetzungen gegen die Anwendung in C4 und D1 abgleichen |
| L16 | Falls S1 übernommen wird: G17 §3 und G19 unter B5 | — | Prüfpunkt aus S1 |

---

## Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: sechs kurze Python-Läufe gegen `restlisten.py`, jeder unter einer Sekunde.
