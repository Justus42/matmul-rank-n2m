Außerhalb der Stufen, ungeprüft, kein Status.

# Bestandsaufnahme ⟨3,2,10⟩, ⟨3,2,11⟩, ⟨3,2,12⟩: Wie weit ist ein exakter Wert?

Autor: Claude Code (Opus). Datum: 20.12.2026. Lesestand: `main` bei `64340dfff30ccab52b55bd3cff2e610f0061ad0e`. Keine Subagenten, keine Fremdmodell-Anfragen, keine Änderung außer dieser Datei. Eigene Rechnungen: vier Blöcke, jeder unter 30 Minuten (Anhang A).

**Belegarten.** *hergeleitet* (eigene Herleitung in diesem Text), *übernommen (Quelle)* (mit Dateipfad), *gerechnet* (eigenes Programm, Anhang A), *offen*. „Lean“ heißt: ein Satz im Lean-Quelltext, Fundstelle angegeben. „Gegengelesen“ heißt: Es gibt eine Gegenlesung im Repo, Fundstelle angegeben. Alles andere ist Prosa.

## Kurztabelle

| m | Bewiesen (nur Lean mit Prüfvermerk) | Offen | Distanz (meine Schätzung) | Bester nächster Schritt |
|---|---|---|---|---|
| 10 | 49 ≤ R ≤ 50 über jedem Körper (B-043). Von den Restprofilen bei Länge 49 nichts in Lean. | Länge 49. Bei 2 ≠ 0 nur A₁₀ (B₁₀ in Prosa ausgeschlossen, gegengelesen). In Charakteristik 2 A₁₀ mit L = 17 und L = 18, dazu B₁₀ (Prosa, nicht gegengelesen). | Ein Profil, aber mit 8–10 offenen Blättern im Kartenbaum bei 2 ≠ 0 und zwei offenen Zweigen in Charakteristik 2. Kalibrierung an A₉: grob 5–15 Arbeitsrunden bis Prosa ohne Lücke, danach Lean. | **F₂ zuerst.** Den binären Frobenius-Schritt der ⟨3,2,13⟩-Kette auf m = 10 übertragen und gegenlesen lassen: B₁₀ fällt über F₂ damit unabhängig von Astras Prosa. Danach A₁₀ über F₂ allein (§8.2, §9). |
| 11 | 54 ≤ R ≤ 55 über jedem Körper (B-043). | Länge 54. Bei 2 ≠ 0 A₁₁ und E₁₁; in Charakteristik 2 zusätzlich B₁₁, C₁₁. | Zwei bis vier Profile, jedes mit eigenem offenen Rest; A₁₁ hängt an derselben Bauart wie A₁₀, liegt aber eine Stufe tiefer (h* = 3). Deutlich weiter als m = 10. | Erst nach A₁₀. Über F₂ blieben nach dem binären Schritt nur A₁₁ und E₁₁. |
| 12 | 59 ≤ R ≤ 60 über jedem Körper (B-036, B-040; Lean). | Länge 59. Neun Profile in Charakteristik 2, acht sonst. | Am weitesten. Die Aussage R = 60 wäre „Yang + 2“ bei m ≡ 2 (mod 5); die Schlupfzahl x = 7 ist bei m = 7 realisiert. | Ruhen lassen; nur der F₂-Filter (bleiben A₁₂, B₁₂, C₁₂) als billiges Zwischenergebnis. |

**Seite.** Bei allen drei m spricht das Material für die **Untergrenze** (50, 55, 60). Für 49, 54, 59 gibt es keine Konstruktion, und die bekannten Bauarten scheitern strukturell. Die Flip-Graph-Negativbefunde tragen dazu aber fast nichts bei: In meiner Kontrolle fand dasselbe Programm von HK-Starts aus den bekannten 64er bei m = 13 über GF(3) in 12 Mrd. Flips nicht (§7.1, §8.3).

**Ehrlich zusammengefasst.** Keiner der drei Fälle ist in Reichweite einer einzelnen Runde. A₁₀ ist der einzige, bei dem ich einen Abschluss in absehbarer Zeit für möglich halte, und dann am ehesten zuerst über F₂. A₁₁ und m = 12 sehe ich derzeit nicht als lösbar ohne einen neuen Mechanismus; aussichtslos nenne ich sie nicht, weil die A-Familie bei m = 9 in Lean gefallen ist.

## 1. Gemeinsamer Rahmen

### 1.1 Warum gerade m = 10, 11, 12 offen sind

**Übernommen (Quelle).** `ergebnisse/schranken-32m.md`, Claim A, und `lean/MatMulRank/YangPlusOneBundle.lean`, `yang_plus_one_from_twelve`: 24m + 7 ≤ 5R über jedem Körper für m ≥ 12. Für m ≡ 0, 1 (mod 5) beginnt der Lean-Beweis bei m = 15 und m = 16 mit eigenen Sätzen (`lower_bound_yang_plus_one_fifteen`, `lower_bound_yang_plus_one_sixteen_any`).

**Übernommen (Quelle).** `erkundung/fable-musteranalyse.md`, Z. 30: Aus den bekannten Rängen gilt 5R ≥ 24m + 7 auch für m = 7, 8, 9. Es fehlen genau m = 10 und m = 11. Dort ist die Ungleichung gleichwertig zu R(10) = 50 und R(11) = 55.

**Hergeleitet.** Für die Länge r = 5m − 1 ist der Schlupf x = 5r − 24m = m − 5, also 5, 6, 7 für m = 10, 11, 12.
- Bei m = 10 und 11 ist der fehlende Schritt genau „Yang + 1“ an zwei Stellen unterhalb des Lean-Bereichs.
- Bei m = 12 ist B-040 bereits scharf: 5 · 59 = 24 · 12 + 7. Der Wert 60 wäre „Yang + 2“.
- Der Schlupf x = 7 kommt bei m = 7 tatsächlich vor (R(7) = 35, 5 · 35 = 24 · 7 + 7). Der Schlupf allein trägt bei m = 12 also nichts. Die Rechnung muss die Größe von m benutzen.

### 1.2 Profilgleichungen bei Länge 5m − 1

**Übernommen (Quelle).** `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0, (1) und (3):
- n = dim H mit H = J ∩ a₁⁻¹J ∩ a₂⁻¹J.
- s = dim W mit W = V₀.
- v = n − s.
- x = v + g + 2d + 2e + h*.
- 5s = 3m − 8x + 10g + 15d + 15e + 5h*.

**Hergeleitet.** Mit x = m − 5 folgen n = 3 + g + d + e und s = 3 − v + g + d + e. Das m steckt nur in h* = m − 5 − v − g − 2d − 2e. Mit wachsendem m wächst der Raum für h*, die Liste wird länger:
- 1 Profil bei m = 9;
- 2 bei m = 10 (Charakteristik 2);
- 4 bei m = 11;
- 9 bei m = 12.

Das ist der strukturelle Grund, warum die Distanz mit m wächst.

**Hergeleitet (Abgleich mit Lean).** Die Größen n und s dieser Profile sind dieselben wie in Yangs Bilanz in Lean:
- `S8.kpp_dim_bound_alg` benutzt `f0N = J ∩ a₁⁻¹J ∩ a₂⁻¹J` mit dim f0N = dim N (`lean/YangBounds/Fam3Spaces.lean`, Z. 45).
- `V0` hat die Dimension dim Ŝ (ebenda, Z. 46).

Dadurch lässt sich die ⟨3,2,13⟩-Kette auf die Profillisten abbilden (§7.2, §8.2).

### 1.3 Die A-Familie ist kein Kleinheitseffekt

**Übernommen (Quelle).** `erkundung/char2-allgemein/opus-roentgen-pappus.md`, §§1–2: Der Pappus-64er für m = 13 über |K| ≥ 3 ist ein A-Profil mit
- L = 18,
- h* = 5,
- s = 0,
- n_H = 3,
- k = 9,
- 14 Linksfaktoren vom Rang zwei (|Ω| = m + 1).

**Hergeleitet.** Die A-Familie (n = 3, s = 0, g = d = e = 0) ist also bei m = 13 realisiert und bei m = 9 ausgeschlossen. Jede Untergrenze für A₁₀, A₁₁, A₁₂ muss eine Abzählung benutzen, die bei m = 13 über |K| ≥ 3 versagt. Das macht die Fälle grundsätzlich schwer. Allgemeine Rahmenargumente, die nicht auf m und auf den Körper schauen, reichen nicht. Über F₂ gilt diese Sperre nicht: Dort ist ⟨3,2,13⟩ mit 64 ≤ R ≤ 65 offen (`stand.yml`, Z. 480), ein binärer 64er ist nicht bekannt. Auch deshalb ist F₂ der leichtere Einstieg.

## 2. Lagebild m = 10 (Länge 49)

### 2.1 Tabelle

| Aussage | Belegart | Quelle | Lücken früherer Gegenlesungen |
|---|---|---|---|
| 49 ≤ R ≤ 50 über jedem Körper | Lean, Prüfvermerk B-043 | `erkundung/stand.yml`, Z. 477 | – |
| Restprofile bei 49: A₁₀ (3,0,0,0,2,3,0), B₁₀ (3,0,1,0,0,4,1), C₁₀ (4,1,0,0,0,4,0) | Prosa + Skript; DIM1/DIM2 und s ≤ 3g + 6d sind in Lean, die Aufzählung bei m = 10 nicht | `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §1, §9; `lean/YangBounds/SlopeRestProfiles.lean` | Die Fable-Gegenlesung nennt drei Lücken in §2 („T8“, „β auf W injektiv“, „ohne FE“), alle als schließbar beschrieben: `erkundung/char2-allgemein/claude/fable-gegenlesung-restprofile-9-11.md`, Z. 36–40 |
| Hilfstupel: A₁₀ 2 (Charakteristik 2) / 1 (2 ≠ 0); B₁₀ 140 / 102; C₁₀ 0 | gerechnet (Nachbau, Anhang A1, identisch mit der Datei) | wie oben, §9 | – |
| C₁₀ leer | hergeleitet aus d = 0 ⇒ HP₁ direkt ⇒ k_H = 3n = 12 > m | `chatgpt-restprofile-9-11.md`, §2 und Skript `growth` | Kernlemma §2 nur Prosa mit Fable-Gegenlesung |
| 2 ≠ 0: B₁₀ („Fall 2“) ausgeschlossen | Prosa, gegengelesen (Astra: „kein Zweig offen“) | `erkundung/steigung-150-31/stand.md`, §2; `erkundung/astra-lage-5/gegenlesung-m10-fall2.md` | – |
| Charakteristik 2: B₁₀ fällt | Prosa, nicht gegengelesen | `erkundung/char2-allgemein/codex-astra-a10-a11.md`, §1 (Astra #1418); dazu B₁₀ bei Δ_A = 2 in `chatgpt-b10-b11-deltaA-zwei-gram.md` | Steht im Register als „nicht gegengelesen“ (`stand.yml`, Z. 477) |
| A₁₀ bei 2 ≠ 0 (L = 18): \|Ω\| = 11, \|Y\| = 38, k_H = 9, Haushalte (u_Ω, dim D) ∈ {(9,0), (8,1)} | Prosa | `chatgpt-restprofile-9-11.md`, §10, Z. 490; `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`, §§0–3 | – |
| A₁₀, 2 ≠ 0: reguläre Dreipunktfamilie R3-0 ausgeschlossen | Prosa, gegengelesen (XG) | `chatgpt-a10-chart-landkarte.md`, §3 und §3.1 | Landkarte am Lesestand 14.12.; spätere Dateien nicht eingearbeitet |
| A₁₀, 2 ≠ 0: R3-1 | Prosa (U9), nicht gegengelesen | ebenda | – |
| A₁₀, 2 ≠ 0: R3-2 (zwei einfache Sondergeraden) | Prosa (NEU) mit endlicher Enumeration; die Enumeration ist unabhängig nachgebaut, die Prosa nicht gegengelesen | ebenda; `erkundung/char2-allgemein/chatgpt-a10-zwei-sondergeraden-global.md`; Nachbau `claude/a10-zwei-sondergeraden-modell-bericht.md` (PR #1112), Lesenotiz `begleitchat-lesenotiz-a10-nachbau-landkarte.md`; T1/T2 von Gemini gegengelesen (`gemini-gegenlesung-a10-t1-zwei-sondergeraden.md`) | Übertragung auf den Haushalt (8,1) nur als Brücke (Landkarte §5) |
| A₁₀, 2 ≠ 0: R3-3+, R3-mult*, R3-K*, größere Träger (a)/(h), singuläre Punkte (c)/(d), Nichtinzidenz (f), nicht primitives κ (i), Übertragung auf U8 | offen | ebenda, §3 und §4 | – |
| A₁₀ „Fall 1“, Teilausschluss über Rohsteigungen (≥ 15 tötet t = 8, ≥ 17 tötet t = 9) | Prosa | `erkundung/astra-lage-8/m10-fall1.md` | – |
| A₁₀, L = 18: direkter Quotientenabstieg unmöglich, auch mit schiefer Ergänzung | Prosa | `erkundung/char2-allgemein/chatgpt-m10-12-quotientenangriff.md`, §0, Punkt 2 | schließt keinen Zweig, verbietet nur ein Werkzeug |
| A₁₀, Charakteristik 2, L = 17: Kette Gemini Teilschritt 1 → Dot Wurzeltest → Opus #1452, #1461, #1468, #1477, #1494 → Lesecheck #1559 | Prosa, teilweise gegengelesen | `erkundung/char2-allgemein/gemini-a10-frobenius-teil1.md`, `chatgpt-a10-frobenius-dreipunkt-wurzeltest.md`, `opus-gegenlesung-a10-frobenius.md`, `opus-a10-dreipunkt-q4.md`, `opus-a10-i1.md`, `opus-a10-querstellen.md`, `opus-a10-g1.md`, `claude/opus-lesecheck-a11-3-fuer-a10.md` | Siehe Zeilen darunter |
| L = 17, Lücke 1 | offen | #1452 | Satz 1.1 und Korollar 1.2 mit Lücken |
| L = 17, Lücke 2 | offen | `gemini-a10-frobenius-teil1.md` | angezeigte Formeln fehlen in der Datei |
| L = 17, Lücke 3: (G1*), also Querstelle zusammen mit nicht ρ-injektivem Block oder Stelle auf L₀ | offen | #1494 | – |
| L = 17, unberührt: Träger mit 4 oder 5 Punkten (Gemini Teilschritt 2), E = L₀, nicht kleine Rohgeraden, T1-Annahmen V1, V3, V4 | offen | #1494, #1559 | – |
| L = 17, gescheiterter Ansatz | gescheitert | `versuche/V-A10-Q4-wurzelwerte.md` | Q4 ist eine reine Ω-Bedingung, die Wurzelbedingung ist dort leer |
| A₁₀, Charakteristik 2, L = 18 | Prosa, nicht gegengelesen | `codex-astra-a10-a11.md`, §1, §8 | Teilbereich fällt; Ausnahmen und Nichtinzidenz offen |
| Obere Seite: kein 49er | – | §6 | – |

### 2.2 Einschätzung

**Hergeleitet (Zählung der offenen Stellen).** Mindestens:
- bei 2 ≠ 0 acht offene Blätter im Kartenbaum und zwei nicht gegengelesene (R3-1, R3-2);
- in Charakteristik 2 bei L = 17 ein benannter Restfall (G1*) und vier unberührte Zweige;
- bei L = 18 die Ausnahmen und die Nichtinzidenz;
- B₁₀ in Charakteristik 2 ohne Gegenlesung.

**Wo alle Ansätze feststecken.** Die Nichtinzidenz (f): mindestens ein s_ω ≠ 0 bei D = Fk, also im Haushalt (8,1). Dreipunktträger können nicht nichtinzident sein; offen ist der ganze Zweig mit mindestens einem größeren Träger (`chatgpt-a10-chart-landkarte.md`, §4, Z. 165). Sie ist bei 2 ≠ 0 als (f) offen und bei L = 17 und L = 18 in Charakteristik 2 jeweils der Rest. Kein vorhandenes Werkzeug greift dort. Der Quotientenabstieg ist bei L = 18 nachweislich verbaut, der Q4-Wurzeltest bei L = 17 ist strukturell leer.

## 3. Lagebild m = 11 (Länge 54)

### 3.1 Tabelle

| Aussage | Belegart | Quelle | Lücken |
|---|---|---|---|
| 54 ≤ R ≤ 55 über jedem Körper | Lean, Prüfvermerk B-043 | `erkundung/stand.yml`, Z. 478 | – |
| Restprofile: A₁₁ (3,0,0,0,3,3,0), B₁₁ (3,0,1,0,1,4,1), C₁₁ (3,1,1,0,0,5,2), E₁₁ (4,0,1,0,0,4,0); D₁₁, F₁₁ leer | Prosa + Skript | `chatgpt-restprofile-9-11.md`, §1, §9 | wie m = 10 |
| Hilfstupel (Charakteristik 2 / 2 ≠ 0): A₁₁ 2/1, B₁₁ 384/286, C₁₁ 2163/1260, E₁₁ 397/228 | gerechnet (Anhang A1) | ebenda | – |
| Bei 2 ≠ 0 mit älteren Prosaausschlüssen bleiben A₁₁ und E₁₁ | Prosa | ebenda, Z. 9; `erkundung/steigung-150-31/stand.md`, §2, Z. 38–41, 63–66 | Die alte Kette führt B₁₁ und C₁₁ mit Restzweigen; C15 B1 hat eine Lücke (`AL4/gegenlesen.md` laut stand.md Z. 39) |
| A₁₁, Nullüberschuss-Zweig auf das ungeteilte (11,14) reduziert; braucht rk ρ ≥ 3 bei u = 3 | Prosa, gegengelesen | `erkundung/astra-lage-9/`, Lesenotiz und `pruefung-astra-m11-nullueberschuss.md` | – |
| Rang 3 ist scharf (Instanz) | gerechnet von Fable | `erkundung/fable-m11/fable-m11-rho-antwort.md`, `pruefung-instanz.py` | – |
| Kegelschnitt-Teilergebnisse | Prosa | `erkundung/astra-lage-10/chatgpt-m11-kegelschnitt.md` | t = 9, 10 und ε_C = 1 offen |
| A₁₁, Charakteristik 2, Rang-eins-Zweig A11-R1 ausgeschlossen | Prosa, gegengelesen (Neon) | `erkundung/char2-allgemein/claude/neon-gegenlesung-a11-operatorstarrheit.md` | – |
| A₁₁, Rang zwei mit gleichem Faktor (R2.1) | Prosa, gegengelesen (Fable) | `claude/fable-gegenlesung-a11-rang2.md` | – |
| A₁₁, Rang zwei mit zwei verschiedenen Determinantenfaktoren | offen; der Bézout-Mechanismus bricht schon im diagonalen Untertyp | `claude/chatgpt-a11-rang2-reduzibel.md` | – |
| E₁₁, Δ_A ≤ 1 ausgeschlossen | Prosa, gegengelesen (Antigravity) | `chatgpt-e11-deltaA-eins-gram.md`; `gegenlesung-e11-astra-antigravity.md` | – |
| E₁₁, Δ_A = 2: 66 Hilfstupel, 6 fallen, 60 bleiben | Prosa + Skript | `chatgpt-b10-b11-deltaA-zwei-gram.md`, §0 | Δ_A ≥ 3 nicht behandelt |
| E₁₁ bei 2 ≠ 0: vier Profile (R, t_all, t_λ, ε_H, ρ) = (1, 1, {0,1}, 1, {1,2}) | Prosa | `erkundung/sol-m11-zwei/bericht.md` | wartet auf Lesung |
| B₁₁, Charakteristik 2: Rest u = 1, k = 8, L_H = 12 mit spaltender Quartik | Prosa, nicht gegengelesen | `codex-astra-a10-a11.md` (Astra #1418) | – |
| B₁₁: Mischrang-Folgeangriff | Prosa | `chatgpt-b11-mischrang-folgeangriff.md`, §0 | Konstante Konik, Trägergrenze \|supp v\| ≥ 12; kein Ausschluss; der lineare Paarfehler allein reicht nachweislich nicht |
| B₁₁: gescheiterter Ansatz | gescheitert | `versuche/V-A10-A11-parameterbueschel.md` | Normale am Basispunkt variiert |
| B₁₀, B₁₁, C₁₁, E₁₁: Diagonalkern durch konstanten Rang drei | gescheitert | `versuche/V-Q1-diagonalkern-rang-drei.md` | – |
| C₁₁, Charakteristik 2 | offen (2163 Hilfstupel) | – | – |
| Obere Seite: schlupffreie Ceva-Kerne mit T = 2 bei (m, r) = (11, 54) geometrisch unmöglich | Prosa | `erkundung/moonshots/claude/fable-ceva-kerne.md`, Z. 145 | schließt nur die Klasse aus |

### 3.2 Einschätzung

**Hergeleitet.** A₁₁ ist A₁₀ mit einer Stufe mehr h*. Dazu kommt E₁₁ mit einem eigenen, breiten Rest (60 Hilfstupel bei Δ_A = 2, Δ_A ≥ 3 unbehandelt). In Charakteristik 2 kommen B₁₁ und C₁₁ hinzu.

Feststecken sehe ich zwei Stellen:
- A₁₁ mit reduziblem Rang zwei, wo die Bézout-Kopplung nachweislich bricht;
- der freie Ergänzungskanal bei B₁₁, C₁₁ (und F₁₂, J₁₂), wo nur notwendige Bedingungen bekannt sind.

## 4. Lagebild m = 12 (Länge 59)

### 4.1 Tabelle

| Aussage | Belegart | Quelle | Lücken |
|---|---|---|---|
| 59 ≤ R ≤ 60 über jedem Körper | Lean (B-036 mit k = 2; B-040), Prüfvermerk | `erkundung/stand.yml`, Z. 479; `ergebnisse/schranken-32m.md` | – |
| Restprofile A–J (g,d,e,h*,v,n,s): A (0,0,0,4,3,3,0), B (0,0,1,1,4,4,0) nur Charakteristik 2, C (0,1,0,1,4,4,0), D (0,1,0,2,3,4,1), E (0,1,1,0,3,5,2), F (0,2,0,0,3,5,2), G (1,1,0,0,4,5,1), H (1,1,0,1,3,5,2), J (2,1,0,0,3,6,3) | Prosa + Skript | `erkundung/chatgpt-m12-defektreduktion.md`, §7, Anhang | nicht gegengelesen |
| Hilfstupel je Profil (Charakteristik 2 / 2 ≠ 0), z. B. A 2/1, B 1/–, C 583/322, J 237/96 (starr) | gerechnet (Anhang A2, zeichengleich mit der Datei) | ebenda | – |
| A₁₂, B₁₂: nur ein eng klassifizierter Sondertyp des Quotienten; im Frobenius-A₁₂-Zweig auch dieser ausgeschlossen | Prosa | `chatgpt-m10-12-quotientenangriff.md`, §0, Punkt 4 | Invarianz offen |
| J₁₂: zusätzliche Prolongationsbarriere | Prosa | ebenda, §7 | – |
| Kernsatz F erzwingt n_T = n_S = 1 und scheitert an der Paarung gleichfarbiger Umleitungen | Prosa | `chatgpt-m12-defektreduktion.md`, §8.1 | nur diese Netzfamilie |
| Pappus-64er: Schnitt auf 12 Spalten minimal 60 (δ(L) ≤ 1) | gerechnet (Dot) | `erkundung/moonshots/pappus64-schnitte/chatgpt-pappus64er-schnitte-49er.md`, §1 | voller Produktspann |
| Kein Abstieg 64er → 59 über Quotienten (Linien d_G ≤ 1 über GF(3), GF(4); 69er, 74er ebenso) | gerechnet | `versuche/V-QA1-pappus-quotientenabstieg.md` | – |
| Begleitchat parkt m = 12 hinter A₁₀ | Entscheidung | `erkundung/begleitchat-lesenotiz-a10-m12.md` | – |

### 4.2 Einschätzung

**Hergeleitet.** Neun Profile, davon sechs mit s ≥ 1 und positivem Defekt. Für keines gibt es eine Gegenlesung.

Hinzu kommt §1.1: Die Zielaussage ist Yang + 2. Gleichheit in B-040 ist nur bei m ≡ 2 (mod 5) möglich (übernommen, `erkundung/fable-musteranalyse.md`, Z. 30), und dort ist der Schlupf x = 7 bei m = 7 realisiert. Ich halte m = 12 derzeit für den am weitesten entfernten der drei Fälle.

## 5. Ehrliche Distanz

| | m = 10 | m = 11 | m = 12 |
|---|---|---|---|
| Profile offen, 2 ≠ 0 | 1 (A₁₀) | 2 (A₁₁, E₁₁) | 8 |
| Profile offen, Charakteristik 2 | 1 + B₁₀ ohne Gegenlesung | 4 | 9 |
| Profile offen über F₂, falls der binäre Schritt überträgt (§8.2) | 1 (A₁₀) | 2 (A₁₁, E₁₁) | 3 (A, B, C) |
| Benannte offene Blätter | ≥ 14 (§2.2) | ≥ 10, grob, ohne C₁₁-Aufschlüsselung | nicht aufgeschlüsselt |
| Stelle, an der alle Ansätze feststecken | Nichtinzidenz (f) und (G1*) | reduzibler Rang zwei bei A₁₁; freier Kanal bei B₁₁, C₁₁ | alle sechs Defektprofile |
| Kalibrierung | A₉ (ein Profil, h* = 1): in `char2-allgemein/claude/` 50 Chat-Berichte, 92 Dateien zu Gegenlesungen (Aufträge, Gegenlesungen, Prüfnotizen) und 25 Dateien zu Lean-Paketen, bis Lean in der Erkundung (gerechnet: Zählung der Dateinamen) | – | – |

**Hergeleitet (Kalibrierung).** A₁₀ ist ein Profil mit h* = 2, also eine Stufe über A₉. Schon jetzt tragen 45 Dateien in `char2-allgemein/` und 20 in `char2-allgemein/claude/` „a10“ im Namen, und der Baum ist noch nicht zu.

Ich schätze 5–15 weitere Arbeitsrunden (Bericht plus Gegenlesung) bis zu einer Prosa ohne bekannte Lücke für A₁₀ über allen Körpern. Danach kommt Lean; die A₉-Portierung ist mit 4–6 Sitzungen veranschlagt (`erkundung/begleitchat-uebergabe.md`, Eintrag 20.12., 08:20). Das ist eine Schätzung, kein Befund.

## 6. Untere oder obere Seite

### 6.1 Konstruktionen

| Konstruktion | Ergebnis bei m = 10/11/12 | Quelle |
|---|---|---|
| Hopcroft–Kerr | 50/55/60 | `stand.yml`, Z. 477–479 |
| Pappus-64er, Spaltenschnitte | voller Schnittspann minimal 60/55/50 über F₃; kein 49er in den fünf 50er-Schnitträumen, auch mit bis zu vier Außenprodukten | `moonshots/pappus64-schnitte/chatgpt-pappus64er-schnitte-49er.md` |
| Pappus-64er, Quotienten | kein Abstieg auf 59 | `versuche/V-QA1-pappus-quotientenabstieg.md` |
| GF(3)-Suche vom 64er-Kern | 50 Nahkandidaten mit (D, rkΨ) = (16, 24), kein Treffer | `chatgpt-m12-defektreduktion.md`, §8.2 |
| Reye-Konfiguration | 64 bei m = 10, 70 bei m = 11 | `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md`, Z. 16 |
| Fable Kernsatz F | m = 12 scheitert an der Farbpaarung | `chatgpt-m12-defektreduktion.md`, §8.1 |
| Ceva-Kerne | (11, 54) schlupffrei geometrisch unmöglich; 54/11 ist starre Grenze der Klasse | `moonshots/claude/fable-ceva-kerne.md`, Z. 143–145 |

### 6.2 Körperabhängigkeit

**Übernommen (Quelle).** ⟨3,2,13⟩ hat 64 über |K| ≥ 3 und 64 ≤ R ≤ 65 über F₂ (`stand.yml`, Z. 480–481). Die Obergrenze 5m − ⌊m/16⌋ gilt über jedem Körper, 5m − ⌊2m/25⌋ und die Steigung 54/11 nur mit einem Element außer 0 und 1 (`erkundung/LANDKARTE.md`, Z. 238).

**Hergeleitet.** Für m = 10–12 gibt es keinen Hinweis auf eine Körperabhängigkeit des Wertes. Wohl aber ist die Untergrenze über F₂ leichter: weniger Profile (§8.2), und der Pappus-64er samt seinen Schnitten fällt dort weg. Unterhalb von m = 16 ist über F₂ kein Verfahren unter 5m bekannt (hergeleitet aus den genannten Registerzeilen). Eine Untergrenze über F₂ ist ein echtes Zwischenergebnis: R_{F₂}(⟨3,2,10⟩) = 50 würde eine Zelle des Atlas schließen (`erkundung/atlas/chatgpt-schrankenatlas-geruest.md`, §1, Körperklassen).

### 6.3 Urteil

**Hergeleitet.** Für die Untergrenze sprechen drei Befunde:
- Alle Bauarten unter 5m beginnen erst bei m ≥ 13 (Pappus) oder 16 (B-043 oben) zu greifen.
- Schnitte und Quotienten der vorhandenen Verfahren landen genau bei 5m.
- Die Restlisten schrumpfen, kein Zweig hat sich als realisierbar erwiesen.

Dagegen spricht nur, dass die A-Familie bei m = 13 tatsächlich vorkommt (§1.3). Die Suche nach 49/54/59 empfehle ich nicht als Hauptweg.

## 7. Werkzeuge und Methoden

### 7.1 Angewandt

| Werkzeug | Ergebnis | Quelle |
|---|---|---|
| Profilabzählung (DIM1/DIM2, Wachstum, Hilfstupel) | Listen 2/4/9 in Charakteristik 2 | `chatgpt-restprofile-9-11.md`, `chatgpt-m12-defektreduktion.md` |
| Kartenbaum und Haushalte (A₁₀, 2 ≠ 0) | R3-0 zu, Rest offen | `chatgpt-a10-chart-landkarte.md` |
| Frobenius-Ketten (A₁₀, L = 17) | bis (G1*) | Opus #1452–#1494 |
| Quotienten-/Mischrang-Angriff | Abstieg bei A₁₀, L = 18 verbaut; notwendige Budgets für B₁₁, C₁₁, J₁₂ | `chatgpt-m10-12-quotientenangriff.md` |
| Gram-Defekt (Tomar) | E₁₁ Δ_A ≤ 1, B₁₀/B₁₁ Δ_A = 2 | `chatgpt-e11-deltaA-eins-gram.md`, `chatgpt-b10-b11-deltaA-zwei-gram.md` |
| Flip-Graph GF(2)/GF(3) | m = 10, 12 ohne Treffer, nur Block 1 vollständig | `erkundung/flipgraph-m10/bericht.md` |
| Schnitte und Quotienten bekannter Verfahren | nur 5m | §6.1 |

**Zum Flip-Graphen (hergeleitet aus den Quellen).** Die Kontrollen in `erkundung/flipgraph-m10/bericht.md`, „Kontrollen“, prüfen nur zwei Dinge:
- den Rückweg ⟨3,2,3⟩ von 18 auf 15;
- das Entfernen eines künstlich eingefügten Summanden.

Selbst das scheiterte bei m = 12 über GF(3) für einen Seed. Eine Positivkontrolle der eigentlichen Frage fehlt: Findet die Suche von einem HK-Start aus ein bekanntes Verfahren unter 5m? Das einzige bekannte solche Verfahren in der Nähe ist der 64er bei m = 13 über GF(3). Kauers–Wood durchsuchen alle Formate mit n + m + p ≤ 19, also ⟨2,3,m⟩ bis m = 14, und melden dort keine Verbesserung; ihre Suchen über ℤ₃ und ℤ₅ brachten keine einzige Verbesserung (`erkundung/flipgraph/bericht.md`, Literatur). Der 64er über GF(3) existiert trotzdem. Ob ihre ℤ₃-Suchen ⟨2,3,13⟩ einschlossen, geht aus der Quelle nicht hervor. Meine Probe §8.3 prüft genau diese Positivkontrolle.

### 7.2 Bewertung der verlangten Methoden

| Methode | Passt? | Kosten | Was könnte sie schließen? |
|---|---|---|---|
| **Profilbilanz K1–K3, J30, Kpp aus dem ⟨3,2,13⟩-Paket** | Ja, die Lean-Sätze sind in {m r} parametrisch (`erkundung/moonshots/3213-fanokern/opus-gegenlesung-fanokette.md`, Punkt 1). Ich habe die Bilanz bei r = 5m − 1 ausgewertet (§8.2). | Gering: Lean-Sätze vorhanden, die Anwendung ist lineare Arithmetik (`omega`). | **Allein nichts:** Bei m = 8, r = 39 bleiben 2 Tupel, obwohl R(8) = 40 feststeht. Mit dem binären Frobenius-Schritt aber über F₂ deutliche Kürzung: m = 10 nur noch A₁₀ und C₁₀, und C₁₀ ist leer. Zusätzlich liefert der Modulfall starre Zahlen (A₁₀: \|Y\| = 38, \|Ω\| = 11, V₀ = 0 aus K2/K3), unabhängig von der Prosa in `chatgpt-restprofile-9-11.md`. |
| **Wang-Substitution mit Linksunterraum-Klassen** (Tomar–Rousseau–Rudich, arXiv:2612.19539) | Über F₂ ja, als Zusatzfilter. Übernommen: Die Arbeit bestimmt R(⟨3,3,3⟩) = 23 über F₂ und ℤ durch substitutionstheoretische Quotientenklassifikation, Suche und Lean-Zertifikate (`erkundung/format-npm/chatgpt-literaturwache-445.md`, Z. 80). Die Zahl 2.825 ist die Zahl aller Unterräume des sechsdimensionalen Raums der 3×2-Linksfaktoren über F₂, mit der Gewichtsbedingung Σ_{A∈L∖0} w_A ≤ r − ρ_m(L) je Unterraum L (`erkundung/literatur/chatgpt-nazarov-lesung.md`, §4). Die 31 Klassen habe ich im Repo nicht gefunden und nicht nachgeprüft. Die Arbeit selbst habe ich nicht gelesen. Die Gram-Form wird im Repo schon benutzt (E₁₁, B₁₀/B₁₁). | Mittel: je Klasse ein ρ_m(L) bestimmen, das ist selbst ein Rangproblem kleinerer Tensoren. | Allein keine Schranke 5m: Die A-Familie bei m = 13 zeigt, dass etwas Lokales nötig ist. **Hergeleitet:** Über F₂ gibt es nur 21 binäre 3×2-Matrizen vom Rang eins (7 · 3). Im A₁₀-Modulfall hat Y genau 38 Stellen mit Linksfaktor vom Rang eins (§8.2). Also kommen Linksfaktoren zwangsläufig mehrfach vor. Nach der Nazarov-Lesung ist genau das die Lage, in der Gewichtsbedingungen greifen können. Ob sie hier greifen, ist offen. |
| **SAT/SMT oder Gröbnerbasen über F₂** | Ganzer Tensor: nein. Eine Zerlegung mit 49 Termen hat über F₂ 49 · (6 + 20 + 30) = 2744 Unbekannte und 6 · 20 · 30 = 3600 kubische Gleichungen (gerechnet). Zum Vergleich: ⟨3,3,3⟩ über F₂ hat 27 Unbekannte je Term und brauchte für 23 eine eigene Klassifikation mit Lean-Zertifikaten (Zeile darüber). Lokal: ja. Die A₉-Arbeit zeigt, dass Gröbner auf benannten Restsystemen geht (`erkundung/char2-allgemein/claude/claudecode-a9-groebner.md`). | Lokal klein, global aussichtslos (meine Einschätzung). | Einzelne Blätter des A₁₀-Baums über F₂ entscheiden, etwa (G1*) mit festen Trägergrößen. |
| **Symmetrie- und Bahnklassifikation** | Ja, als Hilfe: GL₃ × GL₂ × GL_m wirkt, nach Normierung (SC/FE) bleiben endliche Daten (Ω-Punkte, Haushalte). | Mittel. | Die Träger und Punktkonfigurationen in A₁₀ (11 Ω-Stellen mit je drei markierten Punkten) über F₂ oder F₄ endlich aufzählen. Ohne Algebra schließt sie nichts. |
| **Border-Rang und Flattening** | Nein für den Wert. **Hergeleitet:** Klassische Flattenings von ⟨3,2,m⟩ haben Rang höchstens 3m, die größte Faktordimension. Yangs 24m/5 liegt schon darüber. Grenzrangschranken können zudem höchstens den Grenzrang sehen, der kleiner als der Rang sein kann. Eine Koszul-Flattening-Schranke nahe 5m für dieses Format kenne ich nicht (im Repo nicht nachgesehen). | – | Nichts für 49/54/59; höchstens lokale Rangbedingungen, die in K35a/K35b schon stecken. |
| **Lean als Suchhilfe (decide)** | Eingeschränkt. `decide` über F₂ geht nur für sehr kleine endliche Teilprobleme (z. B. Unabhängigkeit fester Matrizen, Rang von Auswertungsmatrizen). | Gering pro Teilproblem. | Endliche Kernsätze absichern, wie bei A₉. Kein Suchwerkzeug für 49er. |

### 7.3 Nicht versucht (soweit ich sehe)

**Hergeleitet aus der Durchsicht.**
1. Der binäre Frobenius-Schritt (s = 0) bei m = 10–12. Er steht nur für m = 13 (`opus-gegenlesung-fanokette.md`, Punkt 2). In keinem Dokument zu A₁₀–A₁₂ fand ich eine F₂-spezifische Kürzung; die grep-Suche nach „2n ≤“, „binär“ und „F₂“ brachte dort nur Treffer, in denen F₂ eine Quadrik bezeichnet oder „binär“ binäre Formen meint.
2. Eine Positivkontrolle des Flip-Graphen am 64er (§8.3).
3. Eine endliche Aufzählung der A₁₀-Ω-Konfigurationen über F₂ oder F₄ mit anschließendem linearem Test, wie bei den Pappus-Schnitten.
4. Die Lean-Ausdehnung von `yang_plus_one` auf m = 10, 11. Das ist genau die Zielaussage, aber es fehlt eine Liste, an welcher Stelle der m = 15/16-Beweis (`lean/YangBounds/SlopeFifteen.lean`) die Größe von m benutzt. Bei m = 15, x = 5 ist s = 1 + 2g + 3d + 3e + h* ≥ 1 erzwungen (hergeleitet aus §1.2 mit 5s = 3m − 8x + …). Bei m = 10 dagegen ist s = 0 möglich. Das erklärt mindestens zum Teil, warum die m = 15-Technik die A-Familie nicht behandeln musste.

## 8. Eigene Proben

### 8.1 Nachbau der Profilaufzählungen (Anhang A1, A2)

**Gerechnet.**
- Das Skript aus `chatgpt-restprofile-9-11.md` §9 und das Skript aus `chatgpt-m12-defektreduktion.md` (Anhang) liefen unverändert durch.
- Ausgabe m = 9–11: wie in der Datei (A₉ 1/0; A₁₀ 2/1, B₁₀ 140/102, C₁₀ 0; A₁₁ 2/1, B₁₁ 384/286, C₁₁ 2163/1260, E₁₁ 397/228; D₁₁, F₁₁ 0).
- Ausgabe m = 12: zeichengleich mit der dokumentierten Rohausgabe, bis auf eine Leerzeile am Ende.

Das bestätigt nur die Reproduzierbarkeit, nicht die Herleitung der Filter.

### 8.2 Yangs Profilbilanz bei r = 5m − 1, mit und ohne binären Schritt (Anhang A3)

**Gerechnet.** Bedingungen genau wie in der ⟨3,2,13⟩-Kette, parametrisch aus den Lean-Signaturen:

| Bedingung | Lean-Satz |
|---|---|
| q = r − 4m, ℓ ≤ q | `finrank_Kbar`, `rank_L_le_q` |
| 2m + h ≤ ℓ + 2q | `ineq_G` |
| ℓ + min(2, n) ≤ 2h | `lemma_I` |
| n + ℓ ≤ s + 2h | `lemma_H` |
| s > 0 ⇒ s + 2 ≤ n | `restfall_Ssub_add_two_le` |
| k ≥ (r − 3m) + (2m − ℓ) | K1, J30, `decomp_finrank_Kprime` |
| k ≤ 3(r − 3m) + n − 3m | `kpp_dim_bound_alg` |
| bei Gleichheit unten: s + 12m ≤ 4k | `satzK` |
| binär: s = 0 und 2n ≤ m | Frobenius-Schritt, `opus-gegenlesung-fanokette.md`, Punkt 2 |

Kontrolle: Bei m = 13, r = 64 ergeben sich 60 Tupel und binär genau die sieben aus `opus-gegenlesung-fanokette.md`, Anhang A. Die Parametrisierung stimmt also.

| m, r | Tupel (ℓ, h, n, s, k) allgemein | binär | binär übrig (h, n, s) |
|---|---|---|---|
| 8, 39 | 2 | 1 | (5, 3, 0) |
| 9, 44 | 5 | 1 | (6, 3, 0) |
| 10, 49 | 11 | 2 | (7, 3, 0), (6, 4, 0) |
| 11, 54 | 22 | 4 | (8, 3, 0), (7, 4, 0) |
| 12, 59 | 37 | 5 | (9, 3, 0), (8, 4, 0), (7, 5, 0) |

**Hergeleitet (Folgerungen).**
1. Die Bilanz allein schließt nichts. Schon bei m = 8 (R = 40, B-038) und m = 9 (R = 45, Lean in der Erkundung) bleiben Tupel. Die Bilanz ist ein Eingangsfilter, nicht mehr.
2. Der binäre Schritt erzwingt s = 0. Auf die Profillisten angewandt (Anhang A4):
   - m = 10: B₁₀ fällt, es bleibt A₁₀. Das Tupel (6,4,0) wäre C₁₀ und ist schon leer.
   - m = 11: B₁₁ und C₁₁ fallen, es bleiben A₁₁ und E₁₁.
   - m = 12: D, E, F, G, H, J fallen, es bleiben A, B, C.
3. Im Modulfall sind die Zahlen starr. Für das A₁₀-Tupel (9, 7, 3, 0, 30) gilt k = k_min = 30 und Satz K mit Gleichheit 120 ≤ 120. K2 und K3 geben |Y| = 38, also |Ω| = 11 und dim V₀ = 0. Das deckt sich mit der Prosa (`chatgpt-restprofile-9-11.md`, Z. 490) und kommt hier nur aus Lean-Sätzen. Zu beachten: K2 braucht zusätzlich `FiberProp`.

**Offen (wichtig).** Die Übertragung des Frobenius-Schritts auf m = 10–12 ist nicht gegengelesen. Nach meiner Lesung (Punkt 2 der Fano-Gegenlesung) benutzt er m nur über dim U = m, also in „2n ≤ m“. Er braucht:
- die ursprünglichen α_t binär;
- Charakteristik 2;
- einen Rahmen mit (v^{[2]})ᵀw ≠ 0. Dafür ist eine unendliche Erweiterung nötig, und der Rahmen sollte über `K327.lemmaA_with_factor` gewählt werden, nicht über `frame_gen` (ebenda, Punkt 1, „Reparatur“).

Für die Voraussetzung „keine Nullform“ (α_t ≠ 0, verlangt von `frame_gen`) genügt die untere Schranke 49 (bzw. 54, 59) über jedem Körper, denn ein Nullterm gäbe eine kürzere Zerlegung; die Schranke steht in Lean. Ich sehe keinen Schritt, der an m = 13 hängt. Das ist eine Prüfaufgabe, kein Ergebnis.

### 8.3 Flip-Graph-Positivkontrolle bei m = 13 über GF(3) (Anhang A5)

**Gerechnet.**
- Programm: `erkundung/flipgraph/flipgraph.c`, unverändert, mit -DP=3 übersetzt.
- Startpunkte: aus den HK-Blöcken hk4 + hk4 + hk5, hk5 + hk4 + hk4 und hk4 + hk5 + hk4 (je 65 Summanden), gebaut wie in `erkundung/flipgraph-m10/startpunkte.py` und mit `brent.py` geprüft (alle drei in Ordnung).
- Vier Läufe parallel auf 4 Kernen, je 1500 s, Ziel 64, Einstellungen wie Blöcke 2–6 in `erkundung/flipgraph-m10/alle.sh`.

Ergebnis: **Keiner der vier Läufe kam unter 65.** Zusammen 12,44 Mrd. Flips in 4 × 1500 s, etwa 2,0–2,2 Mio. Flips/s je Lauf, 52 bis 559 Neustarts je Lauf, keine verletzte Brent-Gleichung. Das Zielverfahren mit 64 Termen über GF(3) existiert (`erkundung/stand.yml`, Z. 481).

| Lauf | Start | Einstellungen | Flips | Bestwert |
|---|---|---|---|---|
| a, Seed 1 | hk4+hk4+hk5 | R = 2·10⁸ | 2,93 Mrd. | 65 |
| b, Seed 2 | hk5+hk4+hk4 | R = 2·10⁸, E = 6 | 3,34 Mrd. | 65 |
| c, Seed 3 | hk4+hk5+hk4 | R = 2·10⁷ | 3,16 Mrd. | 65 |
| d, Seed 4 | hk4+hk4+hk5 | R = 2·10⁷, E = 6 | 3,02 Mrd. | 65 |

**Hergeleitet (Folgerung).** Mit diesem Programm und diesem Aufwand je Lauf findet die Suche ein bekanntes Verfahren eine Stufe unter Hopcroft–Kerr nicht. Die Läufe bei m = 10 und 12 (`erkundung/flipgraph-m10/bericht.md`: Block 1 mit etwa 4,5 Mrd. Flips je Lauf) haben dieselbe Größenordnung. Ihr Negativbefund sagt deshalb über die Existenz eines 49ers oder 59ers praktisch nichts. Das gilt für dieses Programm und diese Einstellungen. Andere Züge, etwa der Meta-Flip-Graph von Kauers–Wood oder Starts aus Pappus-Kernen, sind nicht geprüft.

## 9. Empfehlung

### 9.1 Reihenfolge

1. **m = 10 zuerst, Untergrenze 50.** m = 11 und 12 erst danach; m = 12 bleibt geparkt.
2. **Über F₂ beginnen.** Ziel ist das Zwischenergebnis R_{F₂}(⟨3,2,10⟩) = 50. Gründe:
   - Der binäre Schritt würde B₁₀ mit einem schon einmal gegengelesenen Argument beseitigen.
   - Der Pappus-64er und seine Schnitte spielen über F₂ keine Rolle.
   - Es bleibt nur A₁₀ in Charakteristik 2 mit L ∈ {17, 18}, und zwar mit binären α_t. Das ist eine zusätzliche Starrheit, die bisher in keinem A₁₀-Zweig benutzt wurde.
3. **Danach 2 ≠ 0.** Hier ist A₁₀ bei L = 18 das einzige Profil. Den Kartenbaum gezielt an der Nichtinzidenz (f) angreifen, nicht weitere reguläre Familien.

### 9.2 Konkrete Aufträge und Agenten

| Nr. | Auftrag | Agent | Lohnt auch ohne Abschluss? |
|---|---|---|---|
| 1 | Gegenlesung: Gilt der binäre Frobenius-Schritt (`opus-gegenlesung-fanokette.md`, Punkt 2) wörtlich bei m = 10, 11, 12? Ergebnis: s = 0 über F₂ bei Länge 5m − 1. | Opus (kurz, eine Sitzung) | Ja: Damit schrumpfen die F₂-Restlisten auf 1/2/3 Profile. |
| 2 | Lean: Profilbilanz plus binärer Schritt als Satz bei r = 49 (zwei Tupel), analog zur ⟨3,2,13⟩-Kette; die starren Zahlen \|Y\| = 38, \|Ω\| = 11, V₀ = 0 im Modulfall. | Claude Code (Opus) mit Lean | Ja: erste A₁₀-Aussage in Lean. |
| 3 | A₁₀ über F₂ mit binären α_t, L = 17 und L = 18: Welche Zweige des Kartenbaums und der L = 17-Kette überleben, wenn alle ursprünglichen α_t binär sind? Die Rahmendaten (a-Punkte, b₀) sind dann Bilder binärer Daten unter einem generischen Rahmen. Endlicher Teil: die 11 binären Linksfaktoren vom Rang zwei (aus 42) und die 38 vom Rang eins (aus 21, also mit Wiederholung) modulo GL₃(F₂) × GL₂(F₂) aufzählen. | Dot/ChatGPT für die Algebra, Claude Code für die Aufzählung | Ja: Selbst ohne Abschluss klärt das, ob (G1*) und die Nichtinzidenz über F₂ überhaupt vorkommen. |
| 4 | Gegenlesung von Astra #1418 (B₁₀ in Charakteristik 2) | Fable | Nur falls Auftrag 1 scheitert. |
| 5 | Für 2 ≠ 0: Nichtinzidenz (f) bei A₁₀, L = 18, mit der Trägerschranke aus `chatgpt-b11-mischrang-folgeangriff.md` als Vorbild | Dot/ChatGPT, Gegenlesung Opus | Ja, weil (f) auch in Charakteristik 2 der Rest ist. |
| 6 | Flip-Graph vorerst nicht weiter für 49/54/59. Falls doch: zuerst ein Verfahren finden, das von HK-65 aus den 64er über GF(3) erreicht (§8.3 scheiterte). | Antigravity oder Sonnet (Rechenzeit) | Nur als Werkzeugtest. |

**Nicht empfehlen** würde ich:
- weitere Rundläufe über A₁₁ oder m = 12 vor dem Abschluss von A₁₀;
- SAT über den ganzen Tensor;
- Border-Rang-Argumente;
- eine neue Flip-Graph-Suche nach 49ern, solange die Positivkontrolle am 64er nicht besteht (§8.3).

### 9.3 Klartext

A₁₀ ist nicht hoffnungslos, aber weit: Der Baum hat mindestens 14 benannte offene Stellen (§2.2), und für den harten Kern, die Nichtinzidenz, ist kein Werkzeug in Sicht. A₁₁ und m = 12 halte ich mit den vorhandenen Mitteln derzeit für nicht abschließbar. Der F₂-Weg ist der eine Hebel, den ich sehe, der wenig kostet und die Lage sofort verkleinert.

## Anhang A: Programme

Alle Programme nur mit Python-Standardbibliothek bzw. dem unveränderten C-Programm des Repos. Laufzeiten jeweils unter 30 Minuten.

### A1. Profilaufzählung m = 9, 10, 11

Das Skript ist wörtlich §9 von `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (Codeblock ausgeschnitten, Aufruf `python3 rp911.py`). Laufzeit wenige Sekunden. Ausgabe der Profilzeilen:

```
m 10 r 49
 profile (3, 0, 0, 0, 2, 3, 0)   char 2 before 3 after 2    char 0 before 1 after 1
 profile (3, 0, 1, 0, 0, 4, 1)   char 2 before 594 after 140 char 0 before 382 after 102
 profile (4, 1, 0, 0, 0, 4, 0)   char 2 before 0 after 0    char 0 before 0 after 0
m 11 r 54
 profile (3, 0, 0, 0, 3, 3, 0)   char 2 before 4 after 2    char 0 before 1 after 1
 profile (3, 0, 1, 0, 1, 4, 1)   char 2 before 1188 after 384 char 0 before 754 after 286
 profile (3, 1, 1, 0, 0, 5, 2)   char 2 before 7534 after 2163 char 0 before 3624 after 1260
 profile (4, 0, 0, 1, 0, 4, 0)   0 / 0
 profile (4, 0, 1, 0, 0, 4, 0)   char 2 before 1006 after 397 char 0 before 640 after 228
 profile (4, 1, 0, 0, 1, 4, 0)   0 / 0
```

(Zeilen zusammengezogen; m = 9 wie in der Datei: (3,0,0,0,1,3,0), 1/0.)

### A2. Profilaufzählung m = 12

Wörtlich der Codeblock aus dem Anhang von `erkundung/chatgpt-m12-defektreduktion.md` (Zeilen 285–338 am Lesestand). `diff` gegen die dokumentierte Rohausgabe (Zeilen 343–424): nur die letzte Leerzeile verschieden.

### A3. Yangs Profilbilanz

```python
# Profilbilanz nach Yang (Lean-Lemmata, parametrisch in m, r), wie in der
# <3,2,13>-Fano-Kette. l = rk L, h = rk H, n = dim N = m - h, s = dim S^, k = dim K''.
def tuples(m, r, binary=False):
    q = r - 4*m                      # finrank_Kbar
    out = []
    for l in range(q + 1):           # rank_L_le_q
        for h in range(m + 1):
            n = m - h                # Rang-Nullitaet fuer H
            for s in range(n + 1):
                if 2*m + h > l + 2*q: continue            # ineq_G
                if l + min(2, n) > 2*h: continue          # lemma_I
                if n + l > s + 2*h: continue              # lemma_H
                if s > 0 and s + 2 > n: continue          # restfall_Ssub_add_two_le
                kmin = (r - 3*m) + (2*m - l)              # K1 + J30 + decomp_finrank_Kprime
                kmax = 3*(r - 3*m) + n - 3*m              # kpp_dim_bound_alg, dim f0N = n
                for k in range(kmin, kmax + 1):
                    if k == kmin and s + 12*m > 4*k: continue        # satzK (Modulfall)
                    if binary and not (s == 0 and 2*n <= m): continue  # Frobenius-Schritt
                    out.append((l, h, n, s, k))
    return out

for m, r in [(13, 64), (10, 49), (11, 54), (12, 59), (9, 44), (8, 39)]:
    a = tuples(m, r); b = tuples(m, r, True)
    print(f"m={m} r={r}: alle {len(a)}, binaer {len(b)}", b)

# Modulfall: K2 (2r <= 2k + |Y|) und K3 (s + 2|Y| <= 4(r - 3m))
for m in (10, 11, 12, 13):
    r = 5*m - 1 if m < 13 else 64
    for (l, h, n, s, k) in tuples(m, r, True):
        if k == r - m - l:
            print(m, (l, h, n, s, k), "|Y| in", [2*r - 2*k, (4*(r - 3*m) - s)//2])
```

Ausgabe (gekürzt):

```
m=13 r=64: alle 60, binaer 7 [(10,8,5,0,41), (11,8,5,0,40), (11,8,5,0,41), (11,9,4,0,40), (12,9,4,0,39), (12,9,4,0,40), (12,10,3,0,39)]
m=10 r=49: alle 11, binaer 2 [(8,6,4,0,31), (9,7,3,0,30)]
m=11 r=54: alle 22, binaer 4 [(9,7,4,0,34), (10,7,4,0,33), (10,7,4,0,34), (10,8,3,0,33)]
m=12 r=59: alle 37, binaer 5 [(9,7,5,0,38), (10,8,4,0,37), (11,8,4,0,36), (11,8,4,0,37), (11,9,3,0,36)]
m=9 r=44: alle 5, binaer 1 [(8,6,3,0,27)]
m=8 r=39: alle 2, binaer 1 [(7,5,3,0,24)]
10 (8,6,4,0,31) |Y| in [36,38]
10 (9,7,3,0,30) |Y| in [38,38]
11 (9,7,4,0,34) |Y| in [40,42]
11 (10,7,4,0,33) |Y| in [42,42]
11 (10,8,3,0,33) |Y| in [42,42]
12 (9,7,5,0,38) |Y| in [42,46]
12 (10,8,4,0,37) |Y| in [44,46]
12 (11,8,4,0,36) |Y| in [46,46]
12 (11,9,3,0,36) |Y| in [46,46]
13 (10,8,5,0,41) |Y| in [46,50]
13 (11,8,5,0,40) |Y| in [48,50]
13 (11,9,4,0,40) |Y| in [48,50]
13 (12,9,4,0,39) |Y| in [50,50]
13 (12,10,3,0,39) |Y| in [50,50]
```

### A4. Binärer Filter auf den Profillisten

```python
L = {
 10: {"A10": (3,0,0,0,2,3,0), "B10": (3,0,1,0,0,4,1)},
 11: {"A11": (3,0,0,0,3,3,0), "B11": (3,0,1,0,1,4,1), "C11": (3,1,1,0,0,5,2), "E11": (4,0,1,0,0,4,0)},
 12: {k: (t[4], t[0], t[1], t[2], t[3], t[5], t[6]) for k, t in {   # Datei: (g,d,e,h,v,n,s)
      "A12": (0,0,0,4,3,3,0), "B12": (0,0,1,1,4,4,0), "C12": (0,1,0,1,4,4,0), "D12": (0,1,0,2,3,4,1),
      "E12": (0,1,1,0,3,5,2), "F12": (0,2,0,0,3,5,2), "G12": (1,1,0,0,4,5,1), "H12": (1,1,0,1,3,5,2),
      "J12": (2,1,0,0,3,6,3)}.items()},
}
for m, d in L.items():
    keep = [k for k, (v,g,dd,e,h,n,s) in d.items() if s == 0 and 2*n <= m]
    print(m, "bleibt", keep, "faellt", [k for k in d if k not in keep])
```

Ausgabe:

```
10 bleibt ['A10'] faellt ['B10']
11 bleibt ['A11', 'E11'] faellt ['B11', 'C11']
12 bleibt ['A12', 'B12', 'C12'] faellt ['D12', 'E12', 'F12', 'G12', 'H12', 'J12']
```

### A5. Flip-Graph-Positivkontrolle

Startpunkte (Python, benutzt `erkundung/katalog-export/baue.py` und `erkundung/flipgraph-m10/brent.py`, `startpunkte.py` nur für `to_text`):

```python
import os, sys
R = "erkundung"
sys.path.insert(0, R + "/katalog-export"); sys.path.insert(0, R + "/flipgraph-m10")
import baue, brent
from startpunkte import to_text
out = sys.argv[1]
for nm, bl in {"4p4p5": ["hk4","hk4","hk5"], "5p4p4": ["hk5","hk4","hk4"], "4p5p4": ["hk4","hk5","hk4"]}.items():
    for ring, p in (("GF(3)", 3), ("GF(2)", 2)):
        d = baue.assemble(bl, ring)
        path = os.path.join(out, "m13-gf%d-%s.txt" % (p, nm))
        open(path, "w").write(to_text(d, p))
        ok, msg = brent.check_file(path)
        print(path, d["rang"], "OK" if ok else "FEHLER " + msg)
```

Läufe:

```bash
gcc -O3 -march=native -DP=3 -o fg3 erkundung/flipgraph/flipgraph.c
./fg3 start/m13-gf3-4p4p5.txt out/a-s1 -s 1 -t 1500 -T 64 -R 200000000
./fg3 start/m13-gf3-5p4p4.txt out/b-s2 -s 2 -t 1500 -T 64 -R 200000000 -E 6
./fg3 start/m13-gf3-4p5p4.txt out/c-s3 -s 3 -t 1500 -T 64 -R 20000000
./fg3 start/m13-gf3-4p4p5.txt out/d-s4 -s 4 -t 1500 -T 64 -R 20000000 -E 6
```

```
a-s1: end: start=65 best=65 flips=2929324629 plus=1446 reductions=1287 restarts=52 time=1500.0s rate=1952879/s
b-s2: end: start=65 best=65 flips=3336880966 plus=3110 reductions=2750 restarts=59 time=1500.1s rate=2224498/s
c-s3: end: start=65 best=65 flips=3157389551 plus=13906 reductions=12233 restarts=559 time=1500.1s rate=2104818/s
d-s4: end: start=65 best=65 flips=3016252234 plus=24599 reductions=21405 restarts=536 time=1500.1s rate=2010732/s
```

Hardware: 4 Kerne des Sitzungscontainers, ein Lauf je Kern. Startpunkte: alle sechs (GF(2) und GF(3)) mit `brent.py` in Ordnung, Rang 65.

## Anhang B: Kleine Herleitungen

**B1. Profilgleichungen bei x = m − 5.** Aus x = v + g + 2d + 2e + h* folgt h* = m − 5 − v − g − 2d − 2e. Einsetzen in 5s = 3m − 8x + 10g + 15d + 15e + 5h* mit x = m − 5:

5s = 3m − 8m + 40 + 10g + 15d + 15e + 5m − 25 − 5v − 5g − 10d − 10e = 15 − 5v + 5g + 5d + 5e.

Also s = 3 − v + g + d + e und n = s + v = 3 + g + d + e. Das m steht nur in h*.

**B2. m = 15 gegen m = 10 bei gleichem Schlupf.** Bei m = 15, r = 73 ist x = 5. Die gleiche Rechnung ergibt 5s = 45 − 40 + 10g + 15d + 15e + 5h*, also s = 1 + 2g + 3d + 3e + h* ≥ 1. Die A-Familie (s = 0) kommt dort nicht vor. Bei m = 10, x = 5 ist s = −2 + 2g + 3d + 3e + h*, und s = 0 ist mit h* = 2 erreicht (A₁₀).

**B3. C₁₀ leer.** Mit d = 0 ist HP₁ direkt (Kernlemma §2 in `chatgpt-restprofile-9-11.md`), also k_H = 3n = 12. Aber k_H = dim HP₁ ≤ dim J = m = 10.

**B4. Yang + 2 bei m = 12.** 5 · 59 = 295 = 24 · 12 + 7. B-040 erlaubt also 59; R = 60 hieße 5R ≥ 24m + 12 an dieser Stelle.
