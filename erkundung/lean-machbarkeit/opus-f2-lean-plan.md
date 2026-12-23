Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Plan für den F₂-Eintrag: die Werte 60, 65, 70 und 75

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-f2-lean-plan.md` (opus-f2-lean-plan)
- **Autor:** Opus-Sitzung im Auftrag des Begleitchats
- **Lesestand:** `main` bei `45eab05`
- **Gegenstand:** R₂(⟨3,2,m⟩) ≥ 5m für m = 12, 13, 14, 15, also die Werte 60, 65, 70 und 75.
- **Belegarten:**
  - **[H]** hergeleitet, hier von Hand
  - **[N]** nachgerechnet, hier mit einem Programm, `grep` oder `wc` über den Lesestand oder einer Lean-Probe
  - **[Ü]** übernommen, mit Quelle
  - **[V]** vermutet. Alle Sitzungs- und Zeilenschätzungen sind [V], auch wo das nicht eigens dabeisteht.
- Diese Datei enthält kein neues Lean im Repo. Die Kernprobe aus §3.1 lag nur im Scratchpad und ist nicht Teil der Lieferung.

## Kurzantwort

1. **Reihenfolge.** In Lean lassen sich die Werte nur in der Reihenfolge 55 → 60 → 65 → 70 → 75 beweisen, aber die Pakete müssen nicht in dieser Reihenfolge entstehen. Der Grund: `lemmaS` (K5Restrict) gibt f_j ≤ r − 3j − R(m−j). Bei m = 13, 14, 15 braucht der Beweis deshalb die *exakten* kleineren Ränge 55, 60 und 65. [H, mit `lemmaS` nachgelesen] Formuliert man jeden Profilausschluss mit den Rangeingängen als Hypothesen, laufen die Pakete zu 65, 70 und 75 parallel zu denen für 60. Die Induktion am Ende ist dann kurz (§4.2). [H]
2. **Einsparung bei 65 und 70.** Stehen 55 und 60 in Lean, braucht die 65 weder Satz P noch Dots Atlas für S1. Lemma S gibt direkt f₁ ≤ 64 − 3 − 60 = 1. Bei 70 folgt genauso f₁ ≤ 1, f₂ ≤ 3, f₃ ≤ 5. [H] Das ist die größte Einsparung gegenüber #1983.
3. **A₁₂ ist billig geworden.** Fables Weg (a) über Satz 3 läuft in Lean analog zu `eleven_not_A11`. Die Defektarithmetik bei m = 12 erzwingt e = 0 ohne Ausnahmefall [N, Abzählung in §4.3, Auftrag L2]. Geschätzt 1–2 Sitzungen. [V]
4. **C₁₂ trägt die Kosten der 60.** Dots (G3) streicht die Fälle Nr. 6 und Nr. 7 samt ihren Programmen. [Ü #1994, H] Die übrigen sechs Fälle kosten zusammen 17–30 Sitzungen. [V]
5. **Die Pakete e11 und m19 sind weniger wiederverwendbar, als ihr Umfang vermuten lässt.** Rund 8 000 der 18 333 Zeilen in e11 hängen fest an (m, r) = (11, 54). [N, §2.1] Die m19-Module und die kleinen Pakete (Rahmenbrücke, Lemma F, Kopplungspreis, A₁₀) sind dagegen fast ganz generisch. [N] Den größten Hebel hat deshalb ein Paket, das die e11-Rahmenmodule auf (m, r) parametrisiert (I4). Sein Pilot ist Auftrag L5.
6. **Programme.** Die Kernprobe misst etwa 17 ms für eine F₂-Rangprüfung 12 × 12 mit `decide +kernel`. Das ist etwa 10⁵-mal langsamer als C und etwa 10³-mal langsamer als Python. [N, §3.1]
   - Programme der Klasse I gehen direkt.
   - Für Klasse II braucht es Zertifikate. Den Zertifikatskern gibt es schon in E11EndtestDrei (`detF`, `indepCert`, `indep_of_sig`). [N]
   - Klasse III (10⁸ Versuche und mehr) braucht Umbau in Prosa oder eine Orbit-Reduktion.
7. **Neue Schätzung** [V]:

   | Wert | Sitzungen | Bemerkung |
   |---|---|---|
   | 60 | 25–45 | Infrastruktur eingerechnet |
   | 65 | 30–65 | |
   | 70 | 20–40 | für den Teil, den es als Prosa gibt; die offenen Fälle sind nicht schätzbar |
   | 75 | grob 30–70 | nicht planbar, solange 15.1, 15.3, 15.9 und 15.10 offen sind |

   Gegenüber #1983 (60: 20–55, 65: weitere 50–120) wird der obere Rand vor allem bei 65 kleiner.
8. **Fünf sofort startbare, parallele Aufträge** (§5):

   | Auftrag | Inhalt |
   |---|---|
   | L1 | Hülle 12–15 |
   | L2 | A₁₂ |
   | L3 | SK |
   | L4 | (G3) |
   | L5 | Pilot: E11Festigkeit auf (m, r) parametrisiert |

   Nachrücker: L6 Zertifikatskern, L7 Rahmen und Paarliste für C₁₂.

---

## §1 Abhängigkeitskarte

### 1.1 Tafel der Werte von 44/9 bis 94

Abkürzungen: R(k) := R₂(⟨3,2,k⟩), r = 5m − 1. „Lean“ heißt: ein Endsatz ohne `sorry` liegt unter `erkundung/char2-allgemein/lean/` oder im Hauptbaum. Als Beleg zählt hier nur der Lesestand, nicht ein Prüfvermerk.

| Wert | m | Endsatz | Stand | braucht wesentlich | Stand der Bausteine |
|---|---|---|---|---|---|
| 44/9 | – | `lower_bound_slope_44_9_zmod_two` (paket-kopplungspreis) | Lean [Ü #1984] | Kopplungspreis K | Lean, generisch [N] |
| 50 | 10 | `ten_rank_ge_50` (paket-k6-k7/K7Rel.lean:164) | Lean [N] | Rahmenbrücke, `ten_omega_rval`, Lemma S, `ten_s1`, A₁₀-Ausschluss (paket-a10, k5–k7) | Lean [N] |
| 55 | 11 | `E11DotSchluss.eleven_rank` | Lean [Ü #2022, N Bauliste] | 50, `binary_eleven_rank_ge_54`, A₁₁ (`eleven_not_A11`, paket-m11 und m11-rest, 1 877 Zeilen), E₁₁ (22 Dateien, 18 333 Zeilen) | Lean [N] |
| **60** | 12 | – | Prosa und Programme | R(11) = 55 (für A₁₂), R(9) ≥ 45, R(1) = 6, B-040, B-043 [Ü #1974 K0–K5g]; R(2) = 11 nur in C₁₂ Nr. 1 [Ü #1974]; A₁₂ über Fable Satz 3; C₁₂ in acht Fällen; (G3) für Nr. 6 und 7 | A₁₂: Prosa (Fable §7) [Ü]. C₁₂: Prosa und Programme, gegengelesen ohne E₁₁ (#1974), V2: Projektionsprogramme nur nachgelaufen [Ü] |
| **65** | 13 | – | Prosa und Programme | R(12) = 60 (f₁ ≤ 1), R(11) = 55, R(10) = 50 [H]; SK (für 13.5 und 13.7); 13.1 und 13.2 straff (AS + OA + RF oder B₀ + Bildraum); 13.3 (Satz I/(H5), π′ = 1 bis 5, K13) | Prosa und Programme [Ü #1983, stand.yml] |
| **70** | 14 | – | Prosa teilweise, Rest offen | R(13), R(12), R(11) [H, Ü #1963]; SK (14.5, 14.9); 14.1 und 14.2 (Typ 3000/4001, Schnittstabilität); 14.3 (θ = 0 über die 13.3-Bilanzen, θ ≥ 1 offen); 14.7 (Büschel, F₄; #2010); 14.8 (offen: (2,2,1), (2,2,2), (2,2,3)) | teils Prosa, teils offen [Ü stand.yml] |
| **75** | 15 | – | überwiegend offen | R(14) bis R(12); SK (15.6, 15.12, 15.17); 15.1 (62 Datensätze offen), 15.2 (Vierstellenlift, nicht gegengelesen), 15.3, 15.9, 15.10 offen | offen [Ü stand.yml] |
| 79 | 16 | – | nach Auftrag nicht in Lean, B-043 über jedem Körper | – | [Ü Auftrag] |
| 84 | 17 | `binary_seventeen_rank_zmod_two` (paket-kubik) | Lean [Ü #1811] | – | – |
| 89 | 18 | `binary_eighteen_rank_zmod_two` (paket-lemma-f) | Lean [Ü #1805] | – | – |
| 94 | 19 | `rank_m19` | Lean [Ü #2021] | BinaryCouplingPlus, BinaryFrameBeta, BinaryDescentM19 | Lean, fast generisch [N] |

Die Restlisten unter SK [Ü opus-m14-f2-lage, stand.yml]:

| m | Profile |
|---|---|
| 12 | A₁₂ = (3,0,0,0,4,3,0), C₁₂ = (4,0,1,0,1,4,0) |
| 13 | 13.1, 13.2, 13.3 |
| 14 | 14.1, 14.2, 14.3, 14.7, 14.8 |
| 15 | 15.1, 15.2, 15.3, 15.9, 15.10 |

In Lean (`BinaryRestProfiles.lean`, `binary_rest_profile_{twelve,…,fifteen}`) stehen die Listen *ohne* SK. Dort stehen zusätzlich 13.5, 13.7, 14.5, 14.9, 15.6, 15.12 und 15.17. [N] Bei m = 12 ist die Lean-Liste schon {A₁₂, C₁₂}, SK ist für die 60 also unnötig. [N]

### 1.2 Tafel der Werkzeuge

| Werkzeug | gebraucht für | Lean | Prosa | Programm |
|---|---|---|---|---|
| DIM, Lemma F (s = 0), Q0, K, K+ | alle Werte | generisch: paket-lemma-f, paket-kopplungspreis, `BinaryCouplingPlus` [N] | – | – |
| Restlisten ohne SK | 12–15 | `binary_rest_profile*` [N] | – | – |
| SK (2g ≤ d + e) | 13, 14, 15 | nur Baustein `koszul_bound` (paket-e11/MovingSpaces.lean:449) [N] | chatgpt-m15-frobenius-koszul [Ü] | – |
| (G)–(G3), Paare (k_H, L) | C₁₂, 13.3, 14.3, 14.7, 14.8, 15.x | nur Budgets `c12_E1` (11,20) und `c12_E2` (11,21) in MovingBudget [N] | Dot, gegengelesen #1994 [Ü] | – |
| Lemma S | 12–15 | `lemmaS`, generisch [N] | – | – |
| Rahmenbrücke, `*_omega_rval` | 12–15 | `rahmenbruecke` generisch, `ten_`/`eleven_omega_rval` fest [N] | – | – |
| BinaryFrameAB (binärer α- und β-Rahmen) | alle Profilausschlüsse | generisch (paket-m19) [N] | – | – |
| Fable Satz 2/3 (≥ 9 Stellen) | A₁₂ | ≥ 8 Stellen und „Fall mit 8 fällt“: M11Eight und `EightCore` generisch [N]; `no_two_relations_eleven` mit \|Ω\| ≤ 12 fest [N] | fable-beweisarchitektur §5–§7 [Ü] | – |
| Defektarithmetik | A₁₁, A₁₂ | `defect_arith` fest auf (12, 21) [N] | Fable [Ü] | – |
| B₀ (partieller Quadriklift), Festigkeit, Bildraum | C₁₂, 13.x, 14.x | nur an (11,54) gebunden: E11Quadrik, E11Festigkeit, E11BinaerPunkt [N] | Dot-Architektur [Ü] | Bildraumtests |
| Matroid-Farbtest, A₁₀-Weg | 13.2 | A10-Module generisch [N] | [Ü] | – |
| Hebel §3 | C₁₂ | – | Zwilling zu E11 §§3–5 [Ü #1974 V1] | – |
| Satz I/(H5), Satz P, P′, Paarzahl | 13.3, 14.3 | – | [Ü] | teils |
| AS, OA + RF | 13.1, 13.2 | – | [Ü] | `marked.cpp`, `rahmen-audit.cpp` |
| Typ 3000/4001, Schnittstabilität | 14.1, 14.2 | – | [Ü] | – |
| R(2) = 11 | C₁₂ Nr. 1 | **fehlt**; nirgends in Lean, Literatur Alekseyev 1985 [N grep, Ü ergebnisse/einzelheiten-lean.md] | Literatur | – |
| F₂-Zertifikatskern | Klasse II | `detF`, `indepCert`, `indep_of_sig` in E11EndtestDrei [N] | – | – |

---

## §2 Wiederverwendung

### 2.1 Messung: generisch gegen fest an (11,54)

Gezählt sind Zeilen, deren Aussage oder Beweis die Zahlen 11, 54, 55, 66 oder 12 als Breite, Länge oder \|Ω\| benutzt. Dazu kommen Zeilen in Sätzen, die solche Sätze aufrufen. Die Zählung ist grob, denn sie kann Ziffern in Indizes und Fallnummern mitzählen. [N, eigenes Skript]

| Modul (e11) | Zeilen | davon fest | Anteil |
|---|---|---|---|
| E11Quadrik | 1 856 | 624 | 34 % |
| E11RangDrei | 1 679 | 743 | 44 % |
| E11UEins | 1 614 | 1 158 | 72 % |
| E11Elf | 1 405 | 1 229 | 87 % |
| E11DotSchluss | 1 337 | 1 163 | 87 % |
| E11RangEins | 1 209 | 352 | 29 % |
| E11Schluss | 1 202 | 787 | 65 % |
| E11Festigkeit | 921 | 819 | 89 % |
| E11Anschluss | 832 | 360 | 43 % |
| E11BinaerPunkt | 465 | 255 | 55 % |
| Moving* (Budget, Spaces, …) | 1 161 | ≈ 0 | generisch |
| E11Cubic, E11EndtestZwei, E11EndtestDrei (`sec2_core`, `sec3_core`) | 1 536 | ≈ 0 | generisch |

Summe fest in e11: etwa 8 000 Zeilen. [N] In paket-m19 hängen fast überall nur wenige Dutzend Zeilen je Modul an 19, am meisten in BinaryTightRank mit 223. [N] Ganz generisch sind M11Eight, M11Tail (bis auf den Endsatz), die A10-Module, RBCount, RBFrame, lemma-f und kopplungspreis. [N]

„Fest“ heißt oft nur, dass ein Zahlwert in einem `omega`-Schritt steht. Wie viel davon beim Parametrisieren nur ersetzt werden muss und wie viel umgeschrieben, ist offen. [V] Genau das soll der Pilot L5 an E11Festigkeit messen, dem Modul mit dem größten festen Anteil.

### 2.2 Welche Module tragen für 60–75

| Baustein | trägt für | wie | Beleg |
|---|---|---|---|
| `rahmenbruecke`, RBCount, RBFrame | 12–15 | direkt | [N] |
| `eleven_omega_rval` | 12–15 | wörtliche Abschrift mit `binary_slope`, je Wert 1 Satz | [Ü #1974, N] |
| `lemmaS`, `five_mul_le_rank` | 12–15 | direkt; `five_mul_le_rank` bis k ≤ 9, danach die exakten Ränge als Hypothese | [N] |
| `eleven_s1`-Muster (`s1_of_tight'`) | S1 bei 12–15 | Abschrift mit R(m−1) = 5(m−1) | [N, H] |
| `BinaryFrameAB`, `NoProfile11AB` | alle Profilausschlüsse | auf (m, r) verallgemeinern (L1) | [N]; Lehre aus V-E11R: über RatFunc ohne α/β-Binarität nicht gangbar [Ü versuche/] |
| BinaryCouplingPlus (K+, `saturated_relKer_eq_bot`), `frameData_of_moves`, `binary_basis_H` | 12–15 | direkt | [N] |
| Moving* einschließlich `koszul_bound` | SK, Budgets | direkt | [N] |
| M11Eight, `EightCore`, M11Tail-Kern | A₁₂ | direkt; nur der Endsatz für \|Ω\| ≤ 13 ist neu | [N, H] |
| `defect_arith` | A₁₂ | Abschrift mit (13, 23) | [N, §4.3] |
| E11Quadrik, E11Festigkeit, E11BinaerPunkt | B₀, Festigkeit bei C₁₂ und 13.x | erst nach I4 | [N, V] |
| E11RangEins, E11RangDrei, E11UEins | Hebel §3 bei C₁₂ (Zwilling zu E11 §§3–5) | nach I4 als Vorlage, die Fallstruktur ist neu | [Ü #1974 V1, V] |
| `sec2_core`, `sec3_core`, Endtests | Endtests in den C₁₂-Fällen | direkt | [N] |
| E11Elf, E11DotSchluss, E11Schluss | – | an E₁₁ gebunden, für 60–75 kaum nutzbar | [N, V] |
| `detF`, `indepCert`, `indep_of_sig` | alle Zertifikate der Klasse II | in ein eigenes Modul heben (L6) | [N] |
| A10-Module (Bildraum, Matroid-Farbtest) | 13.2 (138 Bilder) | direkt | [N, Ü] |

### 2.3 Wo Dots kürzere Wege Lean-Arbeit sparen

1. **(G3) allgemein (L4).** Es streicht C₁₂ Nr. 6 und Nr. 7, also die beiden (11,20)-Fälle. Damit entfallen `iia_normalformen` (37 s C, Klasse II bis III) und die Opus-Programme zu Nr. 7. Bei 14.8 und 15.10 entfallen außerdem k_H = 12 und 13. [Ü #1994, H] Ersparnis bei der 60: etwa 4–8 Sitzungen. [V]
2. **Partieller Quadriklift B₀ mit dim = h\*.** Bei C₁₂ ist h\* = 1, das macht B₀ einfach. Ein Lift statt Fallaufzählung ersetzt Teile der Projektionsprogramme. [Ü Dot, V]
3. **`IsConstMat` nur als Existenzaussage.** Das spart den Umweg über eine Instanz; #1986 schließt so kürzer. [Ü opus-gegenlesung-f2-architektur]
4. **Dots Modulreihenfolge 1–8** (Arithmetik, (G3), K/NS, BinaryFrame β/B₀, Festigkeit, Bildraum, straffer Farbraum, positiver Klassenraum). Sie passt fast eins zu eins auf die Infrastrukturpakete I1–I5 hier. Ich übernehme sie als Gliederung. [Ü]
5. **Exakte Ränge statt Satz P** (Kurzantwort Punkt 2). Das ist kein Dot-Weg, sondern folgt aus der Lean-Reihenfolge. Ersparnis bei 65 und 70: Satz P und P′ entfallen für S1, bei 14.1 und 14.2 auch der abstrakte Ausschluss straffer 59er und 54er. [H]

---

## §3 Programme

### 3.1 Kernprobe

Aufgabe: N Seeds. Je Seed werden 12 Zufallsvektoren der Breite 12 über F₂ erzeugt (LCG). Gezählt werden die Seeds mit vollem Rang. Alle Implementierungen liefern dasselbe Ergebnis, 287 von 1 000 Seeds. [N]

| Implementierung | N | Zeit | je Seed |
|---|---|---|---|
| C, `-O2` | 10⁷ | 1,78 s | 0,18 µs |
| Python 3 | 10⁵ | 1,57 s | 15,7 µs |
| Lean 4.36, `decide +kernel`, Bitmasken-Gauß | 100 | 2,1 s | – |
| Lean, wie oben | 1 000 | 18,6 s | ≈ 17 ms |
| Lean, Basis als Paarliste (Pivot, Vektor) | 1 000 | 13,5 s | ≈ 13 ms |

Die Erzeugung allein kostet 1,25 s; die Elimination dominiert. [N] Der Kern ist damit etwa 10⁵-mal langsamer als C und etwa 10³-mal langsamer als Python. [N] #1983 hatte 10³–10⁴ gegen C geschätzt; die Probe liegt ein bis zwei Größenordnungen darüber.

**Folgerung** [H aus N]: Ein Actions-Job von 6 h trägt rund 10⁶ solcher Elementarprüfungen. Das entspricht etwa 0,2 s C-Arbeit oder 20 s Python-Arbeit. Mit Zertifikaten ändert sich die Rechnung: Ein Zertifikat ersetzt die Suche durch eine einzige Prüfung je Fall.

### 3.2 Drei Wege nach Lean

- **(a) `decide +kernel` direkt.** Für Programme der Klasse I, also höchstens etwa 10⁵ Elementarprüfungen. `native_decide` ist verboten. [Ü #1983]
- **(b) Zertifikat.** Das Programm schreibt je Fall einen Zeugen (Basiswahl, Minor, lineare Kombination), Lean prüft nur den Zeugen. Der Kern dafür steht schon: `detF` mit `detF_correct` und `indepCert` mit `indep_of_sig` in E11EndtestDrei. [N] Abhängigkeitszertifikate (explizite Kombination = 0) sind noch einfacher. [H]
- **(c) Umbau.** Der Suchschritt wird durch ein Prosa-Argument ersetzt (Orbit-Reduktion, Symmetrie, Lift). Das braucht eine neue Gegenlesung.

### 3.3 Empfehlung je Programm

Die Größen sind aus #1983 übernommen [Ü], die Kernkosten sind hochgerechnet [H aus N], die Empfehlung ist [V].

| Fall | Programm | Größe | Kern direkt | Empfehlung |
|---|---|---|---|---|
| C₁₂ Nr. 1 | `projection` | 1,7·10⁶ Versuche, 10,3 s C | ≈ 10⁶ s, nein | (c), und R(2) = 11 durch Umbau vermeiden, sonst R(2) ≥ 11 formalisieren (Risiko R1) |
| C₁₂ Nr. 2 | `tl_fast` | 126 Seeds | ja, wenn je Seed ≤ 10³ Prüfungen | (b): 126 Liftzeugen |
| C₁₂ Nr. 3 | `codex-astra-c12-rest3` search | 476 595 Versuche, 9,1 s | ≈ 10⁴ s, grenzwertig | (b) oder zerlegen in 8–16 Teilaufgaben |
| C₁₂ Nr. 4 | `search4orb-j1` | 1,09·10⁸ Versuche | nein | (c): Orbit-Reduktion in Prosa, danach (b) |
| C₁₂ Nr. 5, 8 | – | nach #1983 ohne teure Suche | – | Prosa nach Lean; Größe hier nicht erneut nachgesehen [V] |
| C₁₂ Nr. 6, 7 | `iia_normalformen` u. a. | 37 s | – | **entfällt** über (G3) |
| 13.3, π′ = 3 (1,1,1) | Formen | 5,5·10⁸ | nein | (c) |
| 13.3, π′ = 1 | Rahmenmultimengen | 2,4·10⁶ | nein | (c) oder Orbit-Reduktion und dann (b) |
| 13.3, π′ = 4 | Signaturen | 3 955 | ja | (a) oder (b) |
| K13 | Formen | 262 143 | ≈ 1,2 h, ja, geteilt in 4–8 Jobs | (a) mit Bitmasken |
| 13.1, 13.2 | `marked.cpp`, `rahmen-audit.cpp` | Größe nicht erhoben | ? | B₀ + Bildraumtest vorziehen (138 Bilder bei 13.2, (a)) |

**Technikregel** [H aus N]: Jede `decide`-Prüfung läuft über Bitmasken in `Nat` mit einem Brückensatz zu `ZMod 2`, nie über Mathlib-Matrizen über `ZMod 2`. Das Vorbild ist `bpE_xor` und `bpE_clmul` in E11EndtestDrei.

---

## §4 Arbeitspakete

### 4.1 Pakete

Je Paket gilt Umfang 1–3 Sitzungen. Größere Teile sind in Teilpakete zerlegt. Die Sitzungszahlen sind [V].

**Infrastruktur**

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| I1 | Hülle: `NoProfileAB K m r P` generisch (mit `NoProfile11AB K P = NoProfileAB K 11 54 P` per `rfl`), `twelve_omega_rval` bis `fifteen_omega_rval`, `rank_of_rest` generisch | – | 1–2 |
| I2 | SK generisch (`sk_bound`), dazu `binary_rest_profile_sk_{thirteen,fourteen,fifteen}` mit den kurzen Listen | – | 2–3 |
| I3 | (G)–(G3) allgemein: Paarliste (k_H, L) als Lean-Satz | – | 2–3 |
| I4a | E11Festigkeit auf (m, r) (Pilot) | – | 1–2 |
| I4b | E11Quadrik und E11BinaerPunkt (B₀) auf (m, r) | I4a | 2–3 |
| I4c | E11RangEins und E11RangDrei (Gerüst) auf (m, r) | I4b | 2–3 |
| I5 | Zertifikatskern als eigenes Modul: Bitmasken-Gauß, Unabhängigkeits- und Abhängigkeitszertifikat | – | 1–2 |
| I6 | Bildraum und Matroid-Farbtest aus A10 auf straffe 13er | – | 1–2 |

**Wert 60**

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| P60-A | A₁₂ über Fable Satz 3 | 50, 55 als Hypothesen | 1–2 |
| P60-C0 | C₁₂ Rahmen und Paarliste nach (G3): (11,21), (12,23) | I1, I3 | 2–3 |
| P60-C1 | Hebel §3 und Helium-Reste | I4c, C0 | 3–5 |
| P60-C2 | (11,21), u = 1, Nr. 8 | C0, I4b | 2–3 |
| P60-C3 | (11,21), u = 2, Nr. 4 und 5 (Nr. 4 erst nach Umbau) | C0, I5 | 3–6 |
| P60-C4 | (12,23), u = 2, Nr. 3 | C0, I5 | 2–4 |
| P60-C5 | (12,23), u = 0, Nr. 1 (Risiko R1) | C0, I5 | 2–4 |
| P60-C6 | (12,23), u = 1, Nr. 2, Lifts | C0, I5 | 2–4 |
| P60-Z | Zusammenbau `twelve_rank : 60 ≤ tensorRank (ZMod 2) 3 2 12` | alle P60, I1 | 1 |

**Wert 65**

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| P65-S | 13.1 und 13.2 straff, über B₀ und Bildraum, sonst AS + OA + RF | I4b, I6 | 4–8 |
| P65-G | 13.3, Gerüst, Satz I/(H5), Lemma S mit f₁ ≤ 1 | I1, I3 | 3–5 |
| P65-π1 bis P65-π5 | die π′-Fälle von 13.3 | P65-G; π′ = 1 und 3 erst nach Umbau | 12–30 |
| P65-K | K13 | I5 | 2–4 |
| P65-Z | Zusammenbau | | 1 |

**Wert 70**

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| P70-12 | 14.1 und 14.2, Typ 3000/4001, Schnittstabilität | I1 | 4–8 |
| P70-3 | 14.3, θ = 0 über die Bausteine von 13.3 | P65-G, P65-π | 3–6 |
| P70-7 | 14.7, Büschel und F₄-Spezialisierung | I1 | 4–8 |
| P70-8 | 14.8 (nur Bekanntes) | I3 | 4–8 |
| P70-Z | Zusammenbau | | 1 |

14.3 mit θ ≥ 1 und der Rest von 14.8 sind erst planbar, wenn es Prosa gibt.

**Wert 75:** Erst planbar, wenn es Prosa für 15.1, 15.3, 15.9 und 15.10 gibt und 15.2 gegengelesen ist.

### 4.2 Abhängigkeiten und Parallelität

```
I1 ─┬─ P60-C0 ─┬─ C2 ─┐
    │          ├─ C3 ─┤
I3 ─┘          ├─ C4 ─┤
I5 ────────────┼─ C5 ─┼─ P60-Z ── (Induktion) ── P65-Z ── P70-Z
I4a ─ I4b ─ I4c┴─ C1 ─┤              ▲             ▲
                 C6 ──┘              │             │
P60-A ────────────────┘              │             │
I2 ───────────────────────────── P65-*            P70-*
I4b, I6 ─────────────────────── P65-S
```

- **Hypothesenform** [H]: Jeder Profilausschluss nimmt die Ränge, die er braucht, als Hypothesen, zum Beispiel `(h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11)`. Er importiert nicht das Paket, das den Rang beweist. Das hält die Bauzeit klein (die Bauliste der 55 hat 52 Module) und erlaubt, P65 und P70 parallel zu P60 zu bauen. Erst die Zusammenbaupakete setzen die Endsätze ein.
- **Kritischer Pfad** für die 60: I4a → I4b → I4c → C1 → Z, etwa 9–14 Sitzungen nacheinander. [V] Alles andere lässt sich mit 3–5 parallelen Strängen daneben legen. [V]
- **Wand-Zeit** [V]: Bei 4 parallelen Strängen dauert die 60 etwa 8–12 Runden, 60 und 65 zusammen etwa 15–25 Runden.

### 4.3 Begründung für P60-A (A₁₂)

Die Rechnung [H, die Abzählung N] folgt der Vorlage `defect_arith` bei m = 11 mit den Bedingungen 12 + r_c ≤ 3w_c, 3e_c + 2w_c ≤ 2r_c und Σ r_c ≤ 21.

- **Übertragene Bedingungen** [V]: Die Analoga bei m = 12 lauten 13 + r_c ≤ 3w_c, 3e_c + 2w_c ≤ 2r_c und Σ r_c ≤ 23. Abgeleitet sind sie aus \|Ω\| = 6·12 − 59 = 13 und aus `card_add_finrank_S_le` mit R(11) = 55 statt 54.
- **Abzählung** [N, Python über alle r, w, e ≤ 30]:
  - Jedes r_c ist mindestens 7. Also ist max r_c ≤ 9.
  - Bei r_c = 9 gilt w_c ≥ 8 und damit e_c = 0.
  - Ergebnis: e = 0 für alle c. Es gibt keinen Ausnahmefall wie r = (9,6,6) bei m = 11.
- **Relationsteil:**
  - Nötig ist `no_two_relations_twelve` für \|Ω\| ≤ 13 (Vorlage `no_two_relations_eleven`, \|Ω\| ≤ 12).
  - Nach M11Eight hat jede minimale Relation ≥ 8 Stellen, und der Fall mit genau 8 fällt.
  - Zwei verschiedene Relationen erzeugen drei minimale Teilrelationen mit Summe ≥ 27 > 26 = 2·13. [H nach Fable Satz 3, Ü fable-beweisarchitektur §6]

### 4.4 Neue Schätzung je Wert

| Wert | Sitzungen [V] | Zeilen [V] | Annahmen |
|---|---|---|---|
| 60 | 25–45 | 18–35 k | I1, I3, I4a–c, I5: 7–13; A₁₂: 1–2; C₁₂: 17–30. Umbau-Prosa für Nr. 1 und Nr. 4 gelingt in je 1–2 Sitzungen und besteht die Gegenlesung. |
| 65 | 30–65 | 25–50 k | π′ = 1 und 3 gelingen als Umbau. Ohne Umbau nicht planbar. |
| 70 | 20–40 | 15–30 k | nur für 14.1, 14.2, 14.3 mit θ = 0, 14.7, 14.8 (bekannt); offene Fälle nicht geschätzt |
| 75 | grob 30–70 | – | nicht planbar |

Zum Vergleich #1983: 60 in 20–55 Sitzungen, 65 in weiteren 50–120. Die Spanne wird enger, weil 50 und 55 jetzt stehen und A₁₂ billig ist, weil (G3) zwei C₁₂-Fälle streicht und weil Lemma S mit exakten Rängen Satz P für S1 ersetzt. Der Maßstab bleibt: 50 in 7 Sitzungen mit 5 721 Zeilen, A₁₁ in 2 Sitzungen mit 1 877 Zeilen, E₁₁ in etwa 18 Sitzungen mit 18 333 Zeilen. [Ü #1983, N]

### 4.5 Risiken

- **R1:** R(2) ≥ 11 fehlt in Lean, wo nur ≥ 10 steht. Gebraucht wird es nur bei C₁₂ Nr. 1 mit 19 Paaren. [Ü #1974] Abhilfe: Umbau. Eine Formalisierung von R(⟨3,2,2⟩) ≥ 11 ist eigenes Neuland. [V]
- **R2:** Die Projektionsschritte sind nur nachgelaufen, nicht unabhängig nachgebaut (#1974 V2). In Lean werden sie über Zertifikate ohnehin unabhängig. [Ü, H]
- **R3:** Ob sich I4 lohnt, hängt am Pilot L5. Wenn Parametrisieren ein Umschreiben bedeutet, steigen C1 und P65-S um je 2–4 Sitzungen. [V]
- **R4:** Bei 13.3 π′ = 3 gibt es keinen bekannten Umbau. Bleibt es dabei, ist die 65 in Lean nicht planbar. [V]

---

## §5 Erste Aufträge

Die Aufträge L1–L5 starten sofort und parallel. Keiner braucht das Ergebnis eines anderen: Wo Namen zusammenkommen, verbindet sie später das Zusammenbaupaket per `rfl`. Jeder Auftrag liefert genau eine Lean-Datei in einem neuen Paketordner unter `erkundung/char2-allgemein/lean/`, dazu einen kurzen Bericht im selben Ordner. Gemeinsame Regeln für alle fünf:

- `sorry`, `admit`, `native_decide` und neue Axiome sind verboten. Am Ende steht `#print axioms` für den Endsatz, erlaubt sind nur die Standardachsen.
- Bestehende Dateien werden nicht geändert. Die Datei importiert nur die genannten Pakete.
- Gemeinsame Abbruchregel: Ist der Endsatz nach der Sitzungszahl des Auftrags nicht ohne `sorry` erreicht, wird mit dem erreichten Zwischenstand abgegeben. Dazu kommt eine Datei unter `versuche/` mit dem Grund, an dem es hing.

### L1: Hülle für m = 12–15

- **Ziel:** einheitlicher Rahmen, in dem jeder Profilausschluss für m = 12–15 und das Zusammenbaupaket formuliert werden.
- **Lesen:** `paket-rahmenbruecke/RBBridge.lean` (`eleven_omega_rval`, `eleven_rank_of_rest`), `paket-e11-rang-drei/E11Anschluss.lean:212–270` (`NoProfile11AB`, `eleven_rank_of_noE11AB`), `paket-m19/BinaryFrameBeta.lean:81` (`BinaryFrameAB`), `paket-f2-rest/BinaryRestProfiles.lean`.
- **Datei:** `erkundung/char2-allgemein/lean/paket-f2-huelle/F2Huelle.lean`, dazu der Bericht `paket-f2-huelle/bericht.md`.
- **Endsätze:**
  1. `def NoProfileAB (K) (m r : ℕ) (P : ℤ × … × ℤ) : Prop` mit genau dem Rumpf von `NoProfile11AB`, (11, 54) ersetzt durch (m, r). Dazu `noProfileAB_eleven : NoProfile11AB K P ↔ NoProfileAB K 11 54 P := Iff.rfl`.
  2. `twelve_omega_rval`, `thirteen_omega_rval`, `fourteen_omega_rval`, `fifteen_omega_rval`, je als Abschrift von `eleven_omega_rval` mit `binary_slope`.
  3. Ein generischer Satz `rank_of_rest (m : ℕ) (hm : 12 ≤ m ∧ m ≤ 15) (hlow : ∀ k, k < m → 10 ≤ k → 5 * k ≤ tensorRank (ZMod 2) 3 2 k) (hrest : ∀ P ∈ restList m, NoProfileAB (ZMod 2) m (5*m-1) P) : 5 * m ≤ tensorRank (ZMod 2) 3 2 m`. Dabei ist `restList m` die Lean-Liste aus `binary_rest_profile_*`, also ohne SK. Falls A₁₂ wie A₁₁ auf Algorithmenebene ausgeschlossen wird, enthält die Liste für m = 12 die Hypothese stattdessen in der Form aus L2.
- **Umfang:** 1–2 Sitzungen.
- **Abbruch:** Gelingt Endsatz 3 nicht generisch, dann je Wert einzeln (`twelve_rank_of_rest` usw.). Das ist kein Abbruchgrund.

### L2: A₁₂ in Lean

- **Ziel:** das Profil A₁₂ = (3,0,0,0,4,3,0) bei m = 12 ausschließen, über Fables Weg (a), Vorlage `eleven_not_A11`.
- **Lesen:** `paket-m11/M11Reduce.lean`, `paket-m11/M11Eight.lean`, `paket-m11/M11Tail.lean` (`no_two_relations_eleven`), `paket-m11-rest/M11Defect.lean`, `paket-m11-rest/M11Rest.lean` (`defect_arith`, `eleven_not_A11`), `erkundung/a10-a12/fable-beweisarchitektur.md` §5–§7, diese Datei §4.3.
- **Datei:** `erkundung/char2-allgemein/lean/paket-a12/A12Rest.lean`, dazu der Bericht `paket-a12/bericht.md`.
- **Zwischensätze:**
  - `no_two_relations_twelve` mit Voraussetzung `Fintype.card Ω ≤ 13`, sonst Signatur wie bei `no_two_relations_eleven`.
  - `defect_arith_twelve (r w e : Fin 3 → ℕ) (hA : ∀ c, 13 + r c ≤ 3 * w c) (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 23) : ∀ c, e c = 0`.
- **Endsatz:** `twelve_not_A12 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10) (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (alg : BilinearAlgorithm (ZMod 2) 3 2 12 59) (hA : ‹Fallhypothese›) : False`. Die Fallhypothese ist das Analogon zu `card (OmegaT alg) = 12` aus M11Reduce. Der Auftrag bestimmt sie in der ersten Sitzung und schreibt sie in den Bericht. Ein Satz `twelve_A12_of_profile` verbindet sie mit dem Profil.
- **Ränge nur als Hypothesen:** Das Paket importiert *nicht* paket-e11 und nicht K7Rel.
- **Umfang:** 1–2 Sitzungen.
- **Abbruch:** Lässt sich eine der drei übertragenen Ungleichungen aus §4.3 nicht aus den Lean-Bausteinen gewinnen, wird abgegeben, mit der fehlenden Ungleichung als Befund.

### L3: SK (Frobenius-Koszul)

- **Ziel:** 2g ≤ d + e als generischer Lean-Satz für binäre Rahmen, dazu die verkürzten Restlisten für m = 13, 14, 15.
- **Lesen:** `paket-e11/MovingSpaces.lean` (`koszul_bound`, Zeile 449, mit Kopfkommentar), `paket-e11/MovingBudget.lean`, `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §1–§2, `paket-f2-rest/BinaryRestProfiles.lean`.
- **Datei:** `erkundung/char2-allgemein/lean/paket-sk/SKBound.lean`, dazu der Bericht `paket-sk/bericht.md`.
- **Endsätze:**
  1. `sk_bound {m r} (alg M) (hb : BinaryFrameAB alg) (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) : 2 * g M ≤ d M + e M`, für allgemeines m und r, mit den Voraussetzungen, die die Prosa braucht (im Bericht nennen).
  2. `binary_rest_profile_sk_thirteen`, `_fourteen`, `_fifteen`: Die Listen aus `binary_rest_profile_*` ohne 13.5, 13.7, 14.5, 14.9, 15.6, 15.12, 15.17.
- **Umfang:** 2–3 Sitzungen.
- **Abbruch:** Braucht die Prosa eine Voraussetzung, die in den Lean-Bausteinen nicht vorhanden ist, wird abgegeben mit `koszul_bound` → Ungleichung als Teilstand und der Lücke als Befund.

### L4: (G)–(G3) allgemein

- **Ziel:** Dots H-Quadrikpreis als Lean-Satz. Daraus soll die Paarliste (k_H, L) folgen, mindestens für C₁₂: nur (11,21) und (12,23). Damit fallen Nr. 6 und Nr. 7.
- **Lesen:** `erkundung/char2-allgemein/chatgpt-f2-architektur.md` (Abschnitt (G)–(G3)), `erkundung/char2-allgemein/opus-gegenlesung-f2-architektur.md`, `paket-e11/MovingBudget.lean` (`c12_E1`, `c12_E2`), `erkundung/a10-a12/opus-moonshot-c12.md` (Tafel der C₁₂-Reste).
- **Datei:** `erkundung/char2-allgemein/lean/paket-g3/G3Quadrik.lean`, dazu der Bericht `paket-g3/bericht.md`.
- **Endsätze:**
  1. `quadric_price` mit ρ_H ≤ 1 bei k = 1 und d + e ≤ 2, für allgemeines (m, r), in der Form der Prosa.
  2. `c12_pairs : (k_H, L) = (11,21) ∨ (k_H, L) = (12,23)` unter den C₁₂-Voraussetzungen.
  3. Falls die Zeit reicht, die Listen für 13.3, 14.7, 14.8, 15.9, 15.10 wie in Kurzantwort Punkt 4 und in §1.2.
- **Umfang:** 2–3 Sitzungen.
- **Abbruch:** Ist (G3) nur für m = 12 erreichbar, wird mit `c12_pairs` allein abgegeben.

### L5: Pilot zur Parametrisierung (E11Festigkeit auf (m, r))

- **Ziel:** messen, ob die e11-Rahmenmodule durch Ersetzen oder nur durch Umschreiben auf allgemeines (m, r) kommen. Das Festigkeitslemma ist der erste Baustein für C₁₂ und 13.x.
- **Lesen:** `paket-e11-rang-drei/E11Festigkeit.lean` mit seinen Importen, `paket-m19/BinaryFrameBeta.lean`, diese Datei §2.1.
- **Datei:** `erkundung/char2-allgemein/lean/paket-rahmen-mr/FestigkeitMR.lean`, dazu der Bericht `paket-rahmen-mr/bericht.md` mit der Messung: Zeilen ersetzt, Zeilen umgeschrieben, neue Zeilen, Zeit.
- **Endsatz:** Der Hauptsatz von E11Festigkeit mit (11, 54) durch Variablen (m, r) ersetzt. Die Voraussetzungen, die dabei neu entstehen, stehen als Hypothesen im Satz (etwa r = 5m − 1, 10 ≤ m). Dazu ein Satz `festigkeit_eleven`, der die alte Fassung per Einsetzen zurückgewinnt.
- **Umfang:** 1–2 Sitzungen.
- **Abbruch:** Ist nach einer Sitzung weniger als die Hälfte der festen Zeilen generisch, wird abgegeben. Der Bericht ist dann der Befund für R3.

### Nachrücker

- **L6, Zertifikatskern** (1–2 Sitzungen): `detF`, `indepCert` und `indep_of_sig` aus E11EndtestDrei in ein eigenes Modul `paket-zertifikat/F2Cert.lean`. Dazu kommen Bitmasken-Gauß mit Korrektheitssatz und ein Abhängigkeitszertifikat. Der Endsatz ist ein Testfall, der die Zeitmessung aus §3.1 in Lean wiederholt.
- **L7, Rahmen und Paarliste für C₁₂** (2–3 Sitzungen): nach L1 und L4.

---

## Gelesen

- `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 1–2, 5 und 11.1
- `erkundung/lean-machbarkeit/auftrag-opus-f2-lean-plan.md`, `opus-machbarkeit-f2-eintrag.md`
- `erkundung/char2-allgemein/chatgpt-f2-architektur.md`, `opus-gegenlesung-f2-architektur.md`, `opus-m14-f2-lage.md`
- `erkundung/a10-a12/opus-gegenlesung-m12-ohne-e11.md`, `fable-beweisarchitektur.md`, `opus-moonshot-c12.md`
- `erkundung/lage-n2m.md`, `erkundung/stand.yml`, `erkundung/begleitchat-uebergabe.md` (Eintrag vom 23.12.)
- `versuche/` (Liste und die Lean-V-Dateien, darunter V-E11R)
- **Lean-Pakete unter `erkundung/char2-allgemein/lean/`:**
  - paket-f2-rest, paket-rahmenbruecke, paket-k5-k7, paket-k6-k7, paket-m11, paket-m11-rest, paket-kopplungspreis
  - paket-e11\* mit Bauliste (bei E11Anschluss, E11EndtestDrei und MovingSpaces gezielt gelesen)
  - paket-m19
- `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag verlangt es nicht.

## Offenlegung

Aus dem Projektgedächtnis wurde nichts eingeblendet. Fremdmodelle habe ich nicht befragt, Subagenten nicht vergeben. Im Repo steht kein Lean-Code von mir. Die Kernprobe (vier kleine Lean-Dateien, ein C- und ein Python-Programm) und das Messskript lagen nur im Scratchpad der Sitzung.

## Verbrauch

- Fünf Rechenblöcke, jeder unter 30 Minuten: Messung des generischen Anteils, Installation von Lean 4.36 ohne Mathlib, zwei Läufe der Kernprobe, die Abzählung zu §4.3.
- Gesamtdauer etwa zwei Stunden.
- Keine Subagenten, keine Fremdmodell-Anfragen.
