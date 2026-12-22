Bericht zum Auftrag S18-13 (Stufe 18). Er setzt keinen Status.

# Bericht zu Auftrag S18-13: Yang, Stapleton und die Datensuche in formalization.yaml

- **Auftrag:** `erkundung/stufe18/s18-13-auftrag-quellen-und-herkunft.md` (auf `main`).
- **Ausgangsstand:** `stufe18` bei `65c5d38936dc7db51dd75dde4158c3c715158893` (nach S18-12).
- **Geändert:** `lean/palomarRankNine/formalization.yaml`, eine Zeile in `lean/palomarRankNine/OVERVIEW.md`, dazu dieser Bericht.
- **Gelesen:** `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 1, 3 Stufe 18, 4, 5), Kopf von `STATUS.md`, Ende von `LOG.md`, die YAML ganz, die Probedurchsicht `erkundung/stufe18/s18-probedurchsicht-erste.md` (auf `main`) ganz, `verfahren/3x2x6-r30-hk71.json` (Feld `origin`), `lit/WACHE.md` (Einträge vom 17.12. und 20.12.2026 zu Stapleton), `erkundung/stufe18/eintragstext-a9-fassung4.md`, `lean/prosa/s18_abhaengigkeiten.md`, die Fundstellen zu A-10 in `archiv/`, `versuche/` und `LOG.md`, Pull Request 11 und Commit `97f98a20`.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfrage, keine Einreichung.

## 1. Änderungen, Vorher/Nachher

### 1.1 Yang (`arXiv:2609.14393`), Schritt 1

Vorher:

```yaml
    location: "version 3 of 12 October 2026; Theorem 1"
    relationship: background
```

Nachher:

```yaml
    location: "version 3 of 12 October 2026; Theorem 1"
    relationship: other
```

Die Notiz bleibt unverändert. Sie nennt alle vier geforderten Punkte schon:
- die Schranke („which is 44 at m = 9“);
- die Normalform („starts from this bound and Yang's normal form“);
- die im Repo formalisierten Lemmata („Yang's normalisation and lemmas are formalised in this repository (lean/YangBounds/)“);
- dass keine Datei von Yang benutzt wird („No file of that work is used.“).

### 1.2 Stapleton (`doi:10.5281/zenodo.24732045`), Schritt 3

Vorher:

```yaml
    location: "1 December 2026"
    relationship: background
    note: "Its general bounds do not apply to an orientation of <3,2,9>."
```

Nachher:

```yaml
    location: "1 December 2026; Theorems A and B"
    relationship: background
    note: >-
      Theorem A: R_K(<3,3,m>) >= 6m + 1 for every field K and every m >= 1. Theorem B:
      R_K(<n,l,m>) >= (n+l)m + n - 2 for every field K and all n >= 4, l >= 3, m >= 1 with
      n - 1 <= (l - 1)m, where l is the middle dimension. Neither applies to an orientation of
      <3,2,9>. Theorem A concerns formats with two dimensions equal to 3. Theorem B needs
      n >= 4 and l >= 3, which among the orientations of <3,2,9> leaves only (n,l,m) =
      (9,3,2), and there n - 1 = 8 > 4 = (l - 1)m. Without these hypotheses the formula of
      Theorem B would give 46 at (n,l,m) = (3,2,9). The hypotheses are quoted from the TeX
      source of the paper in the author's repository on interplane.io (commit
      f7d9f356c8f9c26343098b96ca6c73c1c2800d04, same DOI), as recorded in lit/WACHE.md
      (literature checks of 17 and 20 December 2026); the Zenodo record itself was not
      reachable there.
```

Titel unverändert. `relationship: background` bleibt, weil Stapleton nur zum Vergleich genannt wird (Abschnitt 2).

**Beleg der Voraussetzung.** `lit/WACHE.md`, Eintrag vom 17.12.2026 (Auftrag S17-05), Abschnitt „Suchprotokoll“: Der TeX-Text `paper/matmul_universal_lb.tex` im Git-Repo des Autors auf interplane.io (Commit `f7d9f356…`, SHA-256 der TeX-Datei `5653a585…`) wurde im Original gelesen. Dort steht wörtlich:
- Theorem A: „For every field K (finite or infinite, arbitrary characteristic) and every integer m ≥ 1, R_K(⟨3,3,m⟩) ≥ 6m + 1.“
- Theorem B: „For every field K, every n ≥ 4, every l ≥ 3, and every m ≥ 1 satisfying n − 1 ≤ (l − 1)m, R_K(⟨n,l,m⟩) ≥ (n + l)m + n − 2.“

Dazu der Vermerk, dass l die mittlere Dimension ist. Zenodo antwortete damals mit 403. Der Eintrag vom 20.12.2026 (S18-02, Tabelle der Zusatzfrage) nennt dieselben Voraussetzungen nach der Autor-Zusammenfassung und denselben Ausschluss: „bei der zweiten wäre nur n=9,l=3,m=2 in Betracht zu ziehen, aber 8≤4 ist falsch“.

**Nachrechnung der Orientierungen.**
- Theorem B braucht n ≥ 4 und l ≥ 3. Unter den sechs Anordnungen von {3, 2, 9} erfüllt das nur (n,l,m) = (9,3,2). Dort ist n − 1 = 8 und (l − 1)m = 4, die Bedingung n − 1 ≤ (l − 1)m gilt also nicht.
- Theorem A betrifft ⟨3,3,m⟩. In {3, 2, 9} kommt die 3 nur einmal vor.
- Ohne Einschränkung ergäbe (n+l)m + n − 2 bei (3,2,9) den Wert 5·9 + 1 = 46.

**Eigener Abruf der Quelle:** nicht möglich. interplane.io scheiterte am TLS-Handschlag, zenodo.org lief in eine Zeitüberschreitung. Die Notiz stützt sich daher allein auf die Lesung in `lit/WACHE.md`, und die Notiz sagt das.

**Beschreibung:** unverändert. Der Satz „Stapleton's general bounds (Zenodo 24732045) do not apply to this format.“ ist durch die Lesung belegt, eine Rücknahme war nicht nötig. Die Beschreibung hatte vorher 9 983 Zeichen, für einen Zusatz war kein Platz.

### 1.3 Datensuche (`verfahren/3x2x6-r30-hk71.json`, `origin`), Schritt 4

Das Feld `origin`, unverändert:
- `created_by`: „Verfahrenssucher, A-10“;
- `method`: „Diagonalverfahren 1 bis 3 wörtlich aus Lacelle26 7.1 (i); die drei Paarprodukte je Methodenpaar (HK Lemma 2) durch eigene erschöpfende Suche über Linearformen mit Koeffizienten -1, 0, 1 neu bestimmt; Ergänzungsmatrix selbst gewählt; w durch exakte Gauß-Elimination über Q bestimmt. Wegwerf-Skript, nicht im Repo“.

**a) `sources[0].contributors`.** Vorher gab es keinen Eintrag für A-10. Nachher steht nach dem Codex-Eintrag:

```yaml
      - name: "Verfahrenssucher, A-10 (a Claude Code session of task A-10; model unknown)"
        role: >-
          Data search behind the upper bound (verfahren/3x2x6-r30-hk71.json): the 18 products
          for pairs of rows by exhaustive search over linear forms with coefficients -1, 0, 1,
          the choice of the completion matrix and the exact solution for the output
          coefficients over Q. The 12 products of the diagonal methods are verbatim from
          Lacelle. The search script was not kept in the repository.
```

**b) `automation.methods`.** Vorher gab es keinen Eintrag für A-10. Nachher steht nach dem Codex-Eintrag ein neuer:

```yaml
    - method: agent
      models: ["unknown"]
      framework: "Claude Code"
      tool_setup: >-
        Task A-10 of stage 0 of the project, in the role Verfahrenssucher, is the creator
        recorded in the origin field of verfahren/3x2x6-r30-hk71.json ("Verfahrenssucher,
        A-10"). It was a Claude Code session of 25 November 2026 (pull request 11). It built
        the 30-product decomposition of <3,2,6> after the construction of Hopcroft and Kerr:
        the three diagonal methods of each block are taken verbatim from Lacelle, Section
        7.1(i) (12 of the 30 products); the three products for each pair of rows (Lemma 2 of
        Hopcroft and Kerr; 18 of the 30 products) were found by an exhaustive search over
        linear forms with coefficients -1, 0, 1; the completion matrix was chosen by this
        session; the output coefficients were solved exactly over Q by Gaussian elimination.
        The search script was a throwaway script and was not kept in the repository. The
        research log (LOG.md and archiv/) and versuche/ do not record which model ran this
        session, hence "unknown"; the commit that added the file (97f98a20) carries the
        attribution line "Co-Authored-By: Claude Opus 5.5", which the log does not confirm.
        The project's two checking programs (Python and Rust), written by other sessions,
        accepted the file.
```

**Suche nach dem Modell:** Das Modell ist in `archiv/`, `versuche/` und `LOG.md` nicht feststellbar, deshalb steht „unknown“ im Feld. Was die Stellen sagen:
- `archiv/LOG-bis-stufe-6.md`, Stufe 0, Runde 3: Auftrag, Dateien, PR 11, Bauweg. Ein Modell steht dort nicht.
- `archiv/STATUS-bis-stufe-6.md`, Zeile 589: Rolle „Verfahrenssucher“. Ein Modell steht dort nicht.
- `archiv/gedaechtnis/stufe01/hk-verfahren-a10*.md`: Bauweg, Ergänzungsmatrix M = [e0; e1; e2; e0+e1; e1+e2], „aus der Cloud nicht abrufbar“. Ein Modell steht dort nicht.
- `versuche/s2-blind-r*.md` und `versuche/s4-blind-r*.md` enthalten nur eingeblendete Gedächtniseinträge, ebenfalls ohne Modell.
- `LOG.md` hat keine Fundstelle zu A-10.

**Außerhalb dieser drei Orte gefunden:**
- Der Commit `97f98a2075d685576b59c31d314233849f70c255` trägt die Zeile „Co-Authored-By: Claude Opus 5.5“.
- PR 11 kommt vom Zweig `claude/project-thread-uy0qd1` und verweist auf einen Claude-Code-Projektthread. Darauf stützt sich „Claude Code“ als `framework`.

Die Commit-Zeile ist eine Zuschreibung von git und kein Logbucheintrag. Sie steht deshalb nur als Hinweis neben „unknown“.

**Unterscheidung 12/18:** bleibt erhalten, in der Notiz zu Hopcroft–Kerr (unverändert), in der Notiz zu Lacelle (unverändert) und in den beiden neuen Einträgen.

**AI PROVENANCE in `project.description`:** unverändert, weil kein Widerspruch besteht. Der Abschnitt zählt die beteiligten Systeme auf: „Claude (Opus 5.5 in Claude Code; Fable 5.2)“, ChatGPT und Codex. Er verweist für die Beiträge nach Teilen auf „sources and automation“. Einem Claude-Code-Lauf ohne bekanntes Modell widerspricht er nicht. Für einen Zusatz war ohnehin kein Platz (9 983 Zeichen).

### 1.4 OVERVIEW.md, Schritt 5

Vorher (Zeile 61): „The runs on the final-run commit, the axiom report of the statement and the Comparator result are listed in …“

Nachher: „The runs on the final-run commit, the axiom report for the Solution theorem and the Comparator result are listed in …“

Sonst ist an OVERVIEW nichts geändert. „The dependency list of the statement“ im selben Absatz bleibt; der Auftrag nennt nur den Axiom-Bericht.

### 1.5 Kopfkommentar der YAML, Schritt 6

Vorher: Der Kommentar endete den Absatz mit „… are in erkundung/stufe18/redteam/antworten.md.“

Nachher steht direkt danach die neue Zeile:

```yaml
# Revised by task S18-13 after a probe review (Yang, Stapleton, credit for the data search).
```

### 1.6 Folgeänderung in `automation.methods` (Claude Code)

Vorher: „… later revisions of this file (S18-10, S18-11).“

Nachher: „… later revisions of this file (S18-10 to S18-13).“

Grund: Der Kopfkommentar nennt jetzt S18-13, und S18-12 hat die Datei ebenfalls geändert. Ohne die Anpassung wäre die Liste der Überarbeitungen lückenhaft.

## 2. Quellenprüfung (Schritt 2)

Maßstab: `background` nur, wo die Quelle allein zum Vergleich genannt wird.

Zum Beitrag zum Beweis habe ich die 130 geladenen Projektmodule aus `lean/prosa/s18_abhaengigkeiten.md` nach den Namen Bläser/Blaser, Shitov, Ivanov, Tsyganov/2609.22054, Nazarov, Stapleton und Sedoglavic durchsucht. Kein Treffer.

| Nr. | Quelle | `relationship` vorher | nachher | Begründung |
|---|---|---|---|---|
| 0 | eigener Beweis (`original-proof`) | other | other | Vorgabe für `original-proof` (`erkundung/palomar-formalien.md`, Zeile 39); passt zur Notiz. |
| 1 | Yang, arXiv:2609.14393 | background | **other** | Schranke 44, Normalform und Lemmata tragen den Beweis (im Repo formalisiert); die Notiz sagt das. |
| 2 | Hopcroft–Kerr, doi:10.1137/0120004 | other | other | Bauplan der oberen Schranke; die Notiz sagt das. |
| 3 | Lacelle, arXiv:2606.13408 | other | other | 12 der 30 Produkte wörtlich übernommen; die Notiz sagt das. |
| 4 | Bläser, doi:10.1007/s000370050028 | background | background | nur Vergleich (Werte höchstens 38); nicht im Beweis. |
| 5 | Shitov, doi:10.13140/RG.2.2.29432.61441 | background | background | nur Vergleich (32, mit Substitution 41); nicht im Beweis. |
| 6 | Ivanov, PALOMAR-2026-12-19-000146 | background | background | nur Vergleich (43 über GF(2)); nicht im Beweis. |
| 7 | Tsyganov, Parkina, Samsonov, Rakhuba, arXiv:2609.22054 | background | background | nur Vergleich (44); der Beweis stützt sich auf Yangs Schranke, nicht auf diese. |
| 8 | Nazarov, doi:10.3103/S0278641923040155 | background | background | nur Vergleich (höchstens 41); nicht im Beweis. |
| 9 | Stapleton, doi:10.5281/zenodo.24732045 | background | background | nur Vergleich; Voraussetzungen jetzt in der Notiz (1.2). |
| 10 | Sedoglavic, fmm.univ-lille.fr | background | background | nur Vergleich (listet eine Zerlegung mit 45 Produkten); die Tabellen stammen nicht daher (Feld `origin`). |

`related_formalizations` gehören nicht zu `sources:` und sind nicht Gegenstand von Schritt 2. Alle acht stehen auf `other`.

## 3. Prüfungen vor dem Pull Request

- **YAML:** `yaml.safe_load` (PyYAML) lädt die Datei ohne Fehler. 11 Quellen, 4 Einträge unter `automation.methods`, 9 Beitragende unter `sources[0].contributors`.
- **Länge von `project.description`:** 9 983 Zeichen, unverändert und höchstens 10 000.
- **Diff gegen `stufe18`:** `git diff origin/stufe18 --stat` zeigt nur drei Dateien:
  - `lean/palomarRankNine/formalization.yaml`;
  - `lean/palomarRankNine/OVERVIEW.md`;
  - `erkundung/stufe18/s18-13-bericht.md`.

  Keine `.lean`-Datei, keine Comparator-Konfiguration, kein Workflow, nichts unter `verfahren/`, `eintragstext-a9-fassung4.md` unverändert.
- **SHA-256 nach der Änderung:**
  - `formalization.yaml`: `dda57eed2231529dc7f7519a3a93555af790ef75bd05d389e2ea018224f02b13`;
  - `OVERVIEW.md`: `1e7650d9e7ea24196c2bedf30d4093a4796369fa1a7e50e1eecab3ba3441425d`.

### Widerspruchssuche

Gesucht wurde in YAML, OVERVIEW und `eintragstext-a9-fassung4.md`.

- **„Yang“:**
  - YAML: Beschreibung (Abstract, METHODS „formalized here, not assumed“, RELATION, OPEN QUESTIONS), Notiz von `sources[0]` („builds on Yang's normal form and bound“), Yang-Quelle und `related_formalizations` (Stapleton/Yang plus eins). Alle sagen, dass Yangs Schranke und Normalform den Beweis tragen. Das passt zu `other`.
  - OVERVIEW: nur Lean-Namen `YangBounds…`.
  - Fassung 4: I.3 nennt Yangs Schranke als im Repo formalisiert, I.4 nennt sie als stärkste bekannte untere Schranke.
  - Kein Widerspruch.
- **„Stapleton“:**
  - YAML-Beschreibung: „do not apply to this format“. Neue Notiz: Voraussetzungen und Ausschluss in jeder Orientierung. `related_formalizations`: PALOMAR-2026-12-19-000180 übertrifft „the general bounds of Yang and Stapleton by one“; das betrifft andere Formate.
  - Fassung 4: I.4 wörtlich wie die Beschreibung, I.8 der Titel.
  - OVERVIEW: kein Treffer.
  - Kein Widerspruch.
- **„A-10“ und „Verfahrenssucher“:** nur in den zwei neuen Einträgen der YAML. Kein Treffer in OVERVIEW und Fassung 4.
  - Fassung 4, I.6, sagt „products for pairs of rows found in this repository by an exhaustive search“, ohne Urheber.
  - Die Beschreibung (METHODS) sagt „were found here by exhaustive search“.
  - `review.notes` sagt „had already been accepted by two independent checking programs earlier in the project“.
  - Alle drei passen zu den neuen Einträgen. Kein Widerspruch.
- **„background“:**
  - YAML: genau die sieben Vergleichsquellen aus Abschnitt 2 (Nr. 4 bis 10).
  - OVERVIEW und Fassung 4: kein Treffer.
  - Kein Widerspruch.
- **OVERVIEW, Zeile 61:** „axiom report for the Solution theorem“ passt zu `review.notes` („the axiom report lists only propext, Classical.choice and Quot.sound for the theorem“). Die Challenge-Datei enthält absichtlich `sorry`.

## 4. Offen

- Ob die Commit-Zeile „Co-Authored-By: Claude Opus 5.5“ das Modell hinter A-10 sicher nennt, kann ich nicht feststellen. Der Begleitchat kann entscheiden, ob „unknown“ mit diesem Hinweis so bleibt.
- Die übrigen Hinweise der Probedurchsicht (Docstring „at most one“, Hopcroft–Kerr-Bericht von 1969, JaJa–Takche, OPEN QUESTIONS, Sol in `models`, Einreichungscommit) sind nach Auftrag nicht umgesetzt.
