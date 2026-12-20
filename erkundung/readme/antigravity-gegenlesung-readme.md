Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der neuen README (Pull Request 1744)

Auftragsnummer: `antigravity-gegenlesung-readme` (Modell: Gemini 4 Helium, Antigravity).
Gegenstand: Pull Request 1744 (`claude/cool-lovelace-hihasq`, Commit `8023146ec282a618b88811e4446740a3cca69251`, Auftrag `opus-readme-neu`): `README.md` (108 Zeilen) und `ergebnisse/einzelheiten-lean.md` (49 Zeilen).
Vergleichsstand: `main` bei `38f765f` (alte `README.md`, 255 Zeilen); außerdem eingesehen: `main` bei `86fdc60` (nur zum Abgleich des nachgeführten `STATUS.md`-Kopfes und des Auftrags).
Regeln: `CLAUDE.md` (Regeln 3, 5, 6, 9, 11). Die README selbst und alle anderen Dateien bleiben unverändert.

Geprüfte Quellen: `lean/MatMulRank/Challenge*.lean`, `lean/MatMulRank/Solution*.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Gleich444.lean`, `Transponiert444.lean`, `Upper4x2x4.lean`, `K327Endsatz.lean`, `R328Endsatz.lean`, `FamEndsatz.lean`, `Fam3Endsatz.lean`, `SlopeSixtyThreeFinal.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `pruefvermerke/README.md`, `lean/palomarPappus/formalization.yaml`, `lean/palomarPlusOne/OVERVIEW.md`, `lean/palomarPlusOne/formalization.yaml`, `STATUS.md` (bei `38f765f` und `86fdc60`), `LOG.md`, `PROTOKOLL.md` (Version 0.22, Abschnitt 3, insbesondere Stufe 18), `.github/workflows/*.yml`, `lean/README.md`, `lit/QUELLEN.md`, `lit/WACHE.md`, `ergebnisse/*.md`, `palomar/BELEGE.md`, `palomar/nacharbeit/n-01-laeufe-53e9608.md`, `erkundung/stufe16/eintragstext-pappus.md`, `erkundung/LANDKARTE.md`, `erkundung/stand.yml`, `erkundung/opus-grenzverschiebung.md` und `erkundung/literatur/`.

---

## Teil 1: Urteil

| Frage | Urteil |
|---|---|
| 1. Richtigkeit | **trägt mit Korrektur** |
| 2. Keine Überdehnung | **trägt mit Korrektur** |
| 3. Verständlichkeit für Außenstehende | **trägt mit Korrektur** |
| 4. Links | **trägt** |
| 5. Nichts verloren | **trägt mit Korrektur** |

### 1. Richtigkeit — **trägt mit Korrektur**

**Abweichungen und Ungenauigkeiten:**

1. **`README.md` Z. 35 — fehlende Bereichsangaben bei Yangs Schranken (nachgeprüft):**
   Der Text schreibt: `formalizations of Yang's bounds R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ and R(⟨n,2,m⟩) ≥ (n+2)m + n − 3, of R(⟨3,2,6⟩) = 30 and of the lower bound of Tsyganov et al. for ⟨3,2,5⟩ (B-001, B-002, B-003, B-006 ...)`.
   - Quelle: `pruefvermerke/README.md` Z. 25–26 und `lean/YangBounds/Statements.lean` Z. 41–42 (`hm : 3 ≤ m`) und Z. 49–50 (`hn : 4 ≤ n`, `hnm : n ≤ m`). Ohne diese Schranken ist die erste Aussage bei `m = 0` falsch (`⌈2/5⌉ = 1 > 0`), die zweite bei kleinen `n, m` ebenfalls.
   - Zudem beschreibt B-001 in `pruefvermerke/README.md` Z. 24 den exakten Rang `R(⟨3,2,5⟩) = 25` (untere Schranke Tsyganov u. a., obere `verfahren/3x2x5-r25-hk71.json`), nicht nur die untere Schranke.
   - **Vorschlag:** `R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ (m ≥ 3) and R(⟨n,2,m⟩) ≥ (n+2)m + n − 3 (4 ≤ n ≤ m), of R(⟨3,2,6⟩) = 30 and of R(⟨3,2,5⟩) = 25 (lower bound of Tsyganov et al., upper bound checked over ℤ)`.

2. **`README.md` Z. 102 — fehlende Körperbedingung bei AlphaEvolve (nachgeprüft):**
   Unter *Credit* steht: `the decomposition with 32 products behind R(⟨4,2,5⟩) ≤ 32`.
   - Quelle: `lean/palomarPlusOne/formalization.yaml` Z. 89–94 und Z. 236–244. Die Zerlegung stammt von `⟨2,4,5⟩` mit Koeffizienten in `ℤ[1/2]` und gilt erst nach Dimensionsvertauschung und unter `2 ≠ 0` (Charakteristik ≠ 2). In `README.md` Z. 29 und Z. 53 wird die Bedingung korrekt genannt, in Z. 102 fehlt sie.
   - **Vorschlag:** `behind R(⟨4,2,5⟩) ≤ 32 for 2 ≠ 0 (permuted from ⟨2,4,5⟩, coefficients in ℤ[1/2])`.

3. **`README.md` Z. 69 — Werkzeuge als Modellnamen eingeordnet und Modellangabe bis Stufe 15 leicht vereinfacht (nachgeprüft):**
   - `other OpenAI and Google models (ChatGPT, Codex, Gemini, Antigravity)`: `Codex` und `Antigravity` sind Coding-Agenten/Plattformen, keine Modellfamilien bzw. -namen (vgl. `lean/palomarPlusOne/formalization.yaml` Z. 355–404, `lean/palomarPappus/formalization.yaml` Z. 269–294, `ergebnisse/einzelheiten-lean.md` Z. 47).
   - `Up to stage 15 an orchestrating Claude session assigned single tasks to further Claude sessions (Claude Opus 5.5, Anthropic)`: laut `ergebnisse/rang-444.md` Z. 122–123 ist das Modell der Orchestrator-Sitzung im Logbuch nicht festgehalten, und in Commit-Trailern bis `676cdf5` steht neben `Claude Opus 5.5` auch `Claude Fable 5.2` (8 Commits).
   - **Vorschlag:** Plattformen und Modelle sauber trennen, z. B. `other OpenAI and Google models (ChatGPT, GPT 6.3 Astra via Codex, Gemini models via the Gemini app and Antigravity)`, und für die Sitzungen bis Stufe 15 vorsichtiger formulieren (`mostly Claude Opus 5.5 in the logged task sessions; orchestrator model not recorded in LOG.md`).

4. **Kleinere Hinweise (kein Fehler in PR 1744):**
   - `README.md` Z. 100 (Wang, `arXiv:2603.07280`): nennt `Automated Lower Bounds for Bilinear Complexity over Finite Fields`. Laut `lit/WACHE.md` Z. 34 ist das der Titel der aktuellen Fassung v11; `lit/QUELLEN.md` Z. 18 und `PROTOKOLL.md` Z. 53 führen noch den älteren Titel mit `Tensor Rank` (nachgeprüft).
   - `ergebnisse/einzelheiten-lean.md` Z. 20: sagt `Die Commits stehen auch in STATUS.md und LOG.md.` — präzise: bei B-034, B-035, B-036, B-038, B-040/B-042 stehen die Einreichungscommits auch in `pruefvermerke/README.md` / `STATUS.md` (Z. 45–53), bei B-037 (`f67037c`) und B-044 (`8b2ee02`) in `LOG.md` (Z. 1646, Z. 9110) bzw. für B-044 ab `86fdc60` noch nicht in `STATUS.md` Z. 55 (dort noch der alte Stand „liegt auf `stufe17`, noch nicht auf `main`; nicht eingereicht“; bei `38f765f` ebenso in Z. 54). Die README folgt zutreffend `LOG.md` Z. 9894 und dem Merge von PR 1738 (nachgeprüft).
   - `ergebnisse/einzelheiten-lean.md` Z. 47: übernimmt aus der alten README `Antigravity (Gemini 4 Neon und Hydrogen, Google)` unverändert; für Stufe 18 nennt `PROTOKOLL.md` Z. 906 zusätzlich `Gemini 4 Helium` (nachgeprüft).

**Positiv nachgeprüft (ohne Abweichung):**
- **Alle Challenge-Satznamen, Zeilennummern, Aussagen und Körperbedingungen** (nachgeprüft in `lean/MatMulRank/Challenge*.lean` auf `8023146`):
  - `Challenge.lean:94`: `rank_four_two_four_eq_26` (`[Field K]`).
  - `Challenge327.lean:95`: `rank_three_two_seven_eq_35` (`[Field K]`).
  - `Challenge328.lean:97`: `rank_three_two_eight_eq_40` (`[Field K]`).
  - `ChallengeFamily.lean:97`: `lower_bound_family` (`1 ≤ k`, `24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)`).
  - `ChallengeFamily3.lean:99`: `lower_bound_family3` (`2 ≤ k`, `24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)`).
  - `ChallengeBundle6313.lean:100, 107`: `rank_three_two_yang_plus_one` (`12 ≤ m`, `24 * m + 7 ≤ 5 * tensorRank K 3 2 m`) und `rank_three_two_slope_63_13` (`63 * m ≤ 13 * tensorRank K 3 2 m`).
  - `ChallengePappus.lean:111–156`: alle neun Sätze (`rank_16` Z. 111, `ranks_13_to_15` Z. 116, `upper_floor16` Z. 121, `upper_floor25` Z. 127, `lower_all` Z. 132, `lower_ne_two` Z. 137, `rank_25_bounds` Z. 143, `rank_99_bounds` Z. 149, `limit_bounds` Z. 156); SHA-256 `d4e7ece3…51bd8` stimmt mit `pruefvermerke/README.md` Z. 66 und `lean/palomarPappus/formalization.yaml` Z. 354 überein.
  - `ChallengePlusOne.lean:97–124`: alle fünf Sätze (`yang_plus_one_all` Z. 97, `stapleton_plus_one_all` Z. 103, `plus_one_bundle` Z. 111 mit `2 ≤ p`, `three_three_plus_one_ge_five` Z. 118, `rank_four_two_five_eq_32` Z. 124 mit `(2 : K) ≠ 0`); SHA-256 `948fe942…71300bc` stimmt mit `pruefvermerke/README.md` Z. 67 und `lean/palomarPlusOne/formalization.yaml` Z. 478 überein.
- **Übertragene Projektsätze in `ergebnisse/einzelheiten-lean.md` §1** (nachgeprüft in `lean/MatMulRank/Solution*.lean` und den genannten `lean/YangBounds/*.lean`-Dateien): alle Namen in Z. 11–16 stimmen exakt.
- **Alle acht Palomar-IDs und Einreichungscommits** (nachgeprüft gegen `LOG.md`, `STATUS.md`, `ergebnisse/*.md`, `pruefvermerke/README.md`): `000064` (`53e9608`), `000120` (`5880fa6`), `000032` (`f67037c`), `000043` (`34e45d2`), `000060` (`f67037c`), `000009` (`4578e6e`), `000056` (`0599b77`, `LOG.md` Z. 8332), `000180` (`8b2ee02`, `LOG.md` Z. 9110 und Z. 9894).
- **Alle nachgerechneten Zahlen und Tabellenwerte** (nachgeprüft per Python):
  - `⟨3,2,m⟩`-Tabelle `README.md` Z. 41–42 (`m = 2` bis `16`): sämtliche Werte stimmen. Positiv: Bei `m = 11` ist der Fehler der alten README Z. 40 (`here`) stillschweigend korrigiert; `54 = ⌈(24·11+2)/5⌉` stammt bereits von Yang (`README.md` Z. 44).
  - Vorab-Schranken `m = 25` (`122–125`) und `m = 99` (`480–495`), neue Schranken (`122–123`, `481–486`), sowie `486/99 = 54/11`.
  - Steigungsvergleiche in `ergebnisse/einzelheiten-lean.md` Z. 28–30: `402/83 < 1647/340 < 63/13 < 165/34 < 1626/335 < 54/11 < 79/16`; `63/13 − 24/5 = 3/65`; `⌈63m/13⌉ > ⌈(24m+7)/5⌉` erstmals bei `m = 32` und dann für alle `m ≥ 47` (Ausnahmen dazwischen: `33–36, 39–41, 46`).
  - `⟨2,6,6⟩`: Hopcroft–Kerr-Formel liefert `⌈(3·6·6 + 6)/2⌉ = 57`, Kauers–Moosbauer (`arXiv:2306.00882`) liefern `56` (nachgeprüft in `erkundung/n2n/chatgpt-literaturwache-n4.md` Z. 63).
  - Stufe-18-Angaben (`README.md` Z. 48): stimmen mit `PROTOKOLL.md` Version 0.22, Abschnitt 3 (Z. 860–866) überein.
  - Stapleton-Titel und DOI (`README.md` Z. 98): stimmen mit `lean/palomarPlusOne/formalization.yaml` Z. 215–218 überein.
  - Quellen in `ergebnisse/einzelheiten-lean.md` §3: Alekseyev 1985 (`m = 2`) und Burichenko 2024 (`m = 3`) decken sich mit `erkundung/literatur/gemini-literatur-32m-notiz.md` Z. 14–15 und `erkundung/literatur/literatur-nachpruefung.md` Z. 14–16.

---

### 2. Keine Überdehnung — **trägt mit Korrektur**

- **Statuswörter und „proved“/„solved“ (nachgeprüft gegen `README.md` und `ergebnisse/einzelheiten-lean.md`):**
  Alle fünf Statuswörter nach `CLAUDE.md` Regel 6 stehen korrekt in `README.md` Z. 77–83. Die Wörter `proved` und `solved` kommen in `README.md` ausschließlich in der Regeldefinition (Z. 85) vor; `bewiesen` und `gelöst` kommen in `einzelheiten-lean.md` nicht vor. Alle Zeilen der Ergebnistabelle in `README.md` Z. 13–29 haben laut `pruefvermerke/README.md` Status **geprüft** und eine registrierte Palomar-ID.
- **Keine Erkundungszahlen (nachgeprüft):**
  Es werden keine Zahlen aus der laufenden Erkundung als Ergebnis genannt. `R(⟨3,2,9⟩) = 45` steht in `README.md` Z. 48 eindeutig als Ziel von Stufe 18 mit `Until then it has no status; the checked range is 44 ≤ R(⟨3,2,9⟩) ≤ 45`. Die offenen Fragen Z. 50–55 enthalten keine Erkundungsergebnisse.
- **Einschränkungen zur Neuheit und zu Palomar (nachgeprüft):**
  `README.md` Z. 27, Z. 31, Z. 33 sowie `ergebnisse/einzelheiten-lean.md` Z. 27, Z. 28, Z. 31 kennzeichnen Literaturwachen ausdrücklich als nicht erschöpfend, Neuheit nur als „to our knowledge“ und Palomar als Registrierung ohne menschliches Gutachten oder Neuheitszertifikat.
- **Zwei kleine Präzisierungen (Korrekturvorschläge):**
  1. `README.md` Z. 29 (Spalte `Fields` zu `rank_four_two_five_eq_32`): `2 ≠ 0 (R ≥ 32 over every field)`. Der Zusatz `R ≥ 32 over every field` folgt nicht aus `rank_four_two_five_eq_32` selbst (das `h2 : (2 : K) ≠ 0` voraussetzt), sondern aus `yang_plus_one_all` (Z. 26). **Vorschlag:** `2 ≠ 0 (R ≥ 32 over every field via yang_plus_one_all)`.
  2. `README.md` Z. 72: `An algorithm counts only if two independently written exact-arithmetic checkers accept it.` Bei B-043 weist `lean/palomarPappus/formalization.yaml` Z. 366–367 ausdrücklich darauf hin, dass der Python-Zweitprüfer die JSON-Quelldateien unabhängig vom Lean-Beweis geprüft hat, die Übereinstimmung zwischen JSON-Dateien und Lean-Koeffizientenlisten dort aber nicht gesondert geprüft wurde (anders als bei B-044, wo `pruefer/zweitpruefung-s17/` auch die Lean-Tabellen abglich). Kein Verstoß gegen die Regel, aber eine sinnvolle Einschränkung.

---

### 3. Verständlichkeit für Außenstehende — **trägt mit Korrektur**

*(Bewertung dieses Abschnitts: überwiegend **Einschätzung**; Dateibefunde mit Quellenangabe **nachgeprüft**.)*

Alle fünf Zielfragen (woran gearbeitet wird, was erreicht ist, wo das Projekt steht, wie man nachprüft, wie gearbeitet wird inklusive klarem Hinweis „no human mathematician was involved“) lassen sich in etwa zwei Minuten beantworten. Die Reduktion von 255 auf 108 Zeilen und die Bündelung in einer einzigen Ergebnistabelle verbessern die Übersichtlichkeit deutlich.

**Stolperstellen:**

1. **`README.md` Z. 44 — irreführender Germanismus (Einschätzung):** `"up to the rows above"` wirkt wie eine wörtliche Übersetzung von „bis auf die Zeilen darüber“ und kann im Englischen als „bis hoch zu den Zeilen darüber“ missverstanden werden. **Vorschlag:** `"except as improved in the table above"` oder `"apart from the rows above"`.
2. **`README.md` Z. 20 — Sprung aus der Tabelle der geprüften Ergebnisse in einen „ungeprüft“-Entwurf (nachgeprüft + Einschätzung):** Der Link `[entry text]` zeigt auf `erkundung/stufe16/eintragstext-pappus.md`, eine deutsche Datei mit der Kopfzeile `Außerhalb der Stufen, ungeprüft, kein Status.` Ein Außenstehender erwartet dort keine Warnung dieser Art. **Vorschlag:** Für B-043 auf `lean/palomarPappus/formalization.yaml` (englisch, Teil des Einreichungspakets) verlinken oder `(German draft, entry text)` dazuschreiben.
3. **`README.md` Z. 61 — Verweis auf veraltetes `lean/README.md` (nachgeprüft + Einschätzung):** `lean/README.md` beschreibt noch allein `⟨4,2,4⟩` („The entry is prepared, not submitted“, Z. 134; nur `Challenge.lean:94` als `sorry`, Z. 106–108; `TOTAL: STANDARD=65`, Z. 110). Wer danach lokal baut, sieht unerwartet mehrere `Challenge*.lean`-`sorry`-Warnungen und deutlich mehr Axiome/Module. **Vorschlag:** Kurzer Hinweis `(layout and commands; the text there reflects the first entry ⟨4,2,4⟩)`.
4. **Notation und Begriffsreihenfolge (Einschätzung):**
   - `≥ 3 elements` und `2 ≠ 0` stehen in der Tabelle (Z. 21–29), werden aber erst unterhalb (Z. 31) als konkrete Lean-Hypothesen erklärt.
   - `R(m)` (Z. 24–25, Z. 54) wird als Kurzform für `R_K(⟨3,2,m⟩)` nicht ausdrücklich eingeführt.
   - `B-001`, `B-002`, `B-003`, `B-006` (Z. 35) tauchen als interne Kennungen ohne kurze Erklärung („claim IDs in ...“) auf.
   - In Z. 55 steht `the "plus one" bounds` (mit Anführungszeichen), für Erstleser klarer wäre der Zusatz `(exceeding Yang's and Stapleton's bounds by one)`.
   - In Z. 41–42 (`⟨3,2,m⟩ at a glance`) ist bei `m = 12` (`**59**–60`) nicht auf einen Blick sichtbar, aus welcher Tabellenzeile `59` folgt (tatsächlich liefern `lower_bound_family` für `k = 2`, `rank_three_two_yang_plus_one`, `rank_three_two_slope_63_13` und `lower_all` alle `59`).
5. **Sprachkennzeichnung (nachgeprüft):** In Z. 31, Z. 57 (`LANDKARTE.md`, `stand.yml`) und Z. 69 steht `(German)`, bei `eintragstext-pappus.md` (Z. 20) sowie `STATUS.md`/`LOG.md` (Z. 57) fehlt der Hinweis.
6. **`README.md` Z. 62 — `lean/comparator*.json` (nachgeprüft):** Im Ordner liegen auch `comparatorSlope40283.json` und `comparatorBundle.json` (Stufen 13/14, nicht eingereicht, vom Workflow aber mitgeprüft). Ein kurzer Einschub `(including two earlier non-submitted pairs)` würde Irritation vermeiden.
7. **`README.md` Z. 72 — „two independent readers“ (nachgeprüft + Einschätzung):** Dass die „fresh reviewing session“ dasselbe Modell wie die Autorensitzung sein kann (vgl. `lean/palomarPappus/formalization.yaml` Z. 356–357, `lean/palomarPlusOne/formalization.yaml` Z. 480–481), wird nicht gesagt. Ein kurzer Hinweis `(same model without prior history, and a model of another family)` wäre transparenter.

---

### 4. Links — **trägt**

**Nachgeprüft** gegen den Baum von `origin/claude/cool-lovelace-hihasq` (`8023146`) per `git cat-file -e` und `git cat-file -t`:
- Alle 28 relativen Datei-/Ordner-Links in `README.md` existieren mit passendem Objekttyp (`blob`/`tree`).
- Der interne Anker `[How the work is done](#how-the-work-is-done)` (`README.md` Z. 5) passt exakt zur Überschrift `## How the work is done` (Z. 65).
- Alle 9 relativen Markdown-Links in `ergebnisse/einzelheiten-lean.md` existieren (`rang-444.md`, `rang-327.md`, `rang-328.md`, `schranke-familie.md`, `schranke-familie-3.md`, `schranken-32m.md`, `../erkundung/stufe16/eintragstext-pappus.md`, `../lean/palomarPlusOne/OVERVIEW.md`).
- Alle Backtick-Pfade mit Verzeichnisangabe existieren. Die drei Workflow-Namen in `README.md` Z. 62 (`lean-project.yml`, `zweitlauf.yml`, `comparator.yml`) existieren unter `.github/workflows/`; alle Dateinamen ohne Ordner in `ergebnisse/einzelheiten-lean.md` Z. 11–18 existieren wie in Z. 20 angegeben unter `lean/MatMulRank/`.
- Nicht geprüft (außerhalb des Auftragsumfangs): externe URLs (`palomar-registry.org`, `doi.org`, `orcid.org`).

---

### 5. Nichts verloren — **trägt mit Korrektur**

**Nachgeprüft** Zeile für Zeile anhand der Zuordnungstabelle in Pull Request 1744 gegen die alte `README.md` (`38f765f`):

- **Vollständig erhalten am Zielort:**
  - *Results, Anmerkungen* und *Hinweis zu Palomar*: `ergebnisse/einzelheiten-lean.md` §2 (inklusive „test phase“, die in der neuen README gekürzt wurde).
  - *⟨3,2,m⟩ at a glance* (Quellen und Fußnote Alekseyev/Burichenko): `ergebnisse/einzelheiten-lean.md` §3.
  - *Other formats*: `⟨4,2,5⟩` in der Ergebnistabelle und den offenen Fragen; `⟨3,2,6⟩` in `README.md` Z. 35; Literaturverweis `lit/QUELLEN.md` liegt im Repo.
  - *Machine checks and later runs for ⟨4,2,4⟩*: sämtliche Lauf-, Job-Nummern und Commits (`45886015262`, `45886019141`, `45869038515`, `45869043624`, `45888679340`, `45888693104`, `45900126739`, `45900130936`, `a1e0deb`, `676cdf5`, `18556a7`, `53e9608`) stehen in `ergebnisse/rang-444.md` §2.1, `palomar/BELEGE.md` und `palomar/nacharbeit/n-01-laeufe-53e9608.md`.
  - *Files of the first Palomar entry*: `ergebnisse/einzelheiten-lean.md` §1 (Z. 22) und `lean/README.md`.
  - *Earlier state (Lean 4.19.0)*: sämtliche Details, Commits (`71240f81988…`, `c3c3884`, `ce94c42`, `62c3dc6`, `667df45`, `c44e0c8`), `fallnlove/mm325_proof` und Lauf-/Job-Nummern (`45699204903`, `45706606136`, `45708303302`, `45833618872`) stehen in `ergebnisse/rang-444.md` §2.2 und `lean/README.md`.
  - *Exploratory results*: wie beauftragt in der README entfernt; Übersicht liegt in `erkundung/LANDKARTE.md`, `erkundung/stand.yml`, `erkundung/opus-grenzverschiebung.md` bzw. als B-044.
  - *Stages (0 bis 16)*: alle Überschriften und Inhalte liegen in `PROTOKOLL.md` Abschnitt 3 (Z. 66–776).
  - *How this project works*, *Status words*, *Maintainer and citation*, *Credit*, *License*: inhaltlich erhalten; Erkundungsorganisation in `ergebnisse/einzelheiten-lean.md` §4.

- **Kleine Lücken gegenüber der alten README / PR-Tabelle:**
  1. Alte `README.md` Z. 24 (`limit_bounds`, Spalte *Previously proved*): `63/13 ≤ R/m ≤ 5 for m ≥ 3 (convergence not shown before)`. In der neuen `README.md` Z. 25 steht nur noch `convergence not shown`, und `ergebnisse/einzelheiten-lean.md` nennt die explizite Vorab-Einschließung `63/13 ≤ R/m ≤ 5` nicht mehr (sie folgt zwar noch rechnerisch aus den Zeilen darüber, ist aber als expliziter Vergleichswert entfallen).
  2. Die PR-1744-Tabelle verweist für die Einzelheiten je Satz auf `ergebnisse/einzelheiten-lean.md` §1 und bei B-043 auf `erkundung/stufe16/eintragstext-pappus.md` und `lean/palomarPappus/formalization.yaml`. Der Prüfcommit `bebced2` (bzw. `1a47909` in der YAML) steht dort allerdings nicht in §1 selbst (dort nur der Einreichungscommit `0599b77`), sondern in `pruefvermerke/README.md` Z. 66 bzw. `lean/palomarPappus/formalization.yaml` Z. 319.
  3. Alte `README.md` Z. 212 verwies unter *How this project works* direkt auf `ergebnisse/rang-444.md` §8 (vollständige AI-Disclosure für `⟨4,2,4⟩`, u. a. `gemini-4-carbon`). Aus dem Abschnitt *How the work is done* der neuen README führt kein direkter Link mehr dorthin.

---

## Teil 2: Was sich ergibt (alle Punkte vermutet)

1. **(vermutet)** **Aktualisierung von `lean/README.md`:** Ein Außenstehender, der aus `README.md` Z. 61 zum Nachprüfen weiterklickt, stößt in `lean/README.md` noch auf den Stand von `⟨4,2,4⟩` („not submitted“, `TOTAL: STANDARD=65`, nur ein `sorry`). Eine spätere Überarbeitung von `lean/README.md` auf den aktuellen Gesamtstand mit allen neun Comparator-Paaren und den aktuellen Erwartungswerten beim Bau würde das Nachprüfen für Dritte erheblich erleichtern.
2. **(vermutet)** **Englische Übersichtsdatei auch für Palomar-Eintrag B-043:** Während B-044 bereits die englische `lean/palomarPlusOne/OVERVIEW.md` bietet, führt der Tabellenlink für B-043 (`PALOMAR-2026-12-16-000056`) auf den deutschen Entwurf `erkundung/stufe16/eintragstext-pappus.md` mit „ungeprüft, kein Status“. Ein kurzes englisches Gegenstück unter `lean/palomarPappus/` (oder ein direkter Verweis auf `formalization.yaml`) würde den beiden großen Einträgen einen einheitlichen Außenauftritt geben.
3. **(vermutet)** **Nachführung der Tabelleneinträge in `STATUS.md` und `pruefvermerke/README.md`:** Wer von `README.md` aus auf `STATUS.md` oder `pruefvermerke/README.md` weiterklickt, trifft bei B-037, B-043 und B-044 auf überholte Angaben zu Registrierung bzw. Merge-Stand (z. B. `pruefvermerke/README.md` Z. 60 „bei keinem Register eingereicht“, `STATUS.md` Z. 54–55). Ein kleiner Nachführungs-PR würde diese Reibung zwischen README, Status und Prüfvermerken beseitigen.
