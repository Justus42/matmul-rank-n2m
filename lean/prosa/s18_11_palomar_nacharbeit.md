# S18-11: Nacharbeit nach Palomars automatischer Durchsicht

Auftrag: `erkundung/stufe18/s18-11-auftrag-palomar-nacharbeit.md` (auf `main`). Bearbeitet am 22.12.2026 in einer Claude-Code-Sitzung. Kein Status, kein Prüfurteil. Nichts eingereicht.

## Ausgangsstand

- Kopf von `origin/stufe18` beim Start: `6f2dd9929d565bb002b6d7248a71e795a0ed6cbe`. Das ist der eingereichte Commit aus dem Auftrag.
- Kopf von `origin/main`, von dem die Dateien stammen: `2b921ef73682f4f6a1351d5f5e9df16d3a162aaa`.
- Eigener Zweig `claude/eager-carson-41zyg4`, von `origin/stufe18` abgezweigt.

## Teil A: Schnappschuss

### Vorprüfung von `lit/WACHE.md`

`lit/WACHE.md` auf `stufe18`: 1996 Zeilen, 254 285 Bytes. Auf `main`: 2162 Zeilen, 284 052 Bytes. Die Datei auf `main` beginnt byteweise mit der ganzen Datei von `stufe18` (Python: `b.startswith(a)` ist wahr, die alte Datei endet mit einem Zeilenumbruch). `git diff --stat` zeigt 166 Einfügungen und keine Löschung. Der Unterschied besteht also nur aus angehängten Zeilen. Sie beginnen mit dem Abschnitt `## 20.12.2026 (Stufe 18, Auftrag S18-02)` und enden mit dem „Suchprotokoll der unfiltrierten Registry-Liste (Ergänzung zu 2.5)“.

### Übernommene Dateien

Jede Datei wurde mit `git show 2b921ef7…:<Pfad>` geschrieben. Danach wurde `git hash-object` der Arbeitskopie mit `git rev-parse 2b921ef7…:<Pfad>` verglichen. Alle stimmen überein.

| Pfad | Blob (gleich auf `main` und im neuen Stand) |
|---|---|
| `erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md` | `235697b4b5ba50ff611be9c763c6248108c6bd5c` |
| `erkundung/stufe18/eintragstext-a9-fassung3.md` | `3458ae00164563eb0d5cb2b9c31abcb0f67be1a0` |
| `erkundung/stufe18/redteam/antworten.md` | `8416dc95caafaa676acd9f35afea19ea49b29786` |
| `erkundung/stufe18/redteam/claude/redteam-fable.md` | `4617f74fa80770a66ce7023c7b814d8330e9b56d` |
| `erkundung/stufe18/redteam/gemini/redteam-helium.md` | `e637b5e43c2c1226b505a9edfed170f9eb37be3c` |
| `erkundung/stufe18/redteam/openrouter/redteam-sol.md` | `b6f2f1e097f368a23238b118e85b2ca9ec03ef38` |
| `pruefvermerke/openrouter/s18-aussagenabgleich-sol.md` | `1c87183d27a31c0b48c49009af1c2826d9a6f900` |
| `pruefvermerke/s18-aussagenabgleich-pruefer.md` | `9562b6c9ad553ddc15a7a0496d27daa31dc3f26f` |
| `lit/WACHE.md` | `6280c3ef5782149de375d5e59ebb37bbd0d6989e` |
| `pruefer/zweitpruefung-s18/bericht.md` | `51c1f6a3f02129ab8c4e00ab266ffb3378c19c88` |
| `pruefer/zweitpruefung-s18/pruefe.py` | `cd10ca654500a02a57226753471744b1554fc03b` |

**Abweichung vom Auftrag, offen genannt.** Die Pfadprüfung fand zwei weitere Pfade, die `formalization.yaml` nennt und die es beim eingereichten Commit nicht gibt: `pruefer/zweitpruefung-s18/` (in `automation`) und `pruefer/zweitpruefung-s18/bericht.md` (in `review.notes`, DECOMPOSITION). Beide liegen nur auf `main`. Die Liste des Begleitchats nennt sie nicht. Ich habe das Verzeichnis mit beiden Dateien, `bericht.md` und das darin beschriebene Programm `pruefe.py`, ebenfalls byte-gleich von `2b921ef7` übernommen, nach derselben Regel wie die acht Dateien. Ohne diese Übernahme wäre die Pfadprüfung nicht bestanden. Wenn der Begleitchat das nicht will, lassen sich die beiden Dateien ohne weitere Folgen aus dem Pull Request nehmen. Dann muss der Text in `formalization.yaml` auf sie fest verlinken.

Keine Datei unter `lean/` außer `lean/palomarRankNine/formalization.yaml`, `lean/palomarRankNine/OVERVIEW.md` und diesem Bericht wurde geändert. Keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration wurden geändert.

### Pfadprüfung

Das Skript (unten) sammelt mit einem regulären Ausdruck jeden Repo-Pfad in `formalization.yaml` und `OVERVIEW.md`, auch die Kurzformen `MatMulRank/…`, `YangBounds/…` und `OVERVIEW.md`. Dazu kommen die Kurznamen, die die Datei relativ zu einem vorher genannten Verzeichnis verwendet. Das Skript prüft dann, ob jeder Pfad im neuen Stand existiert. Ergebnis auf dem neuen Stand: **alle vorhanden**.

```
ja   LOG.md (formalization.yaml)
ja   lean/MatMulRank/ChallengeRankNine.lean (formalization.yaml)
ja   lean/MatMulRank/Definitions.lean (OVERVIEW.md,formalization.yaml)
ja   lean/MatMulRank/Solution.lean (formalization.yaml)
ja   lean/palomarRankNine/OVERVIEW.md (formalization.yaml)
ja   PROTOKOLL.md (formalization.yaml)
ja   lean/YangBounds/RankNineAllO.lean (formalization.yaml)
ja   archiv/ (formalization.yaml)
ja   erkundung/char2-allgemein/ (formalization.yaml)
ja   erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md (formalization.yaml)
ja   erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md (formalization.yaml)
ja   erkundung/fable-char2/fable-char2-k52-antwort.md (formalization.yaml)
ja   erkundung/steigung-150-31/ (formalization.yaml)
ja   erkundung/steigung-150-31/lean/ (formalization.yaml)
ja   erkundung/steigung-150-31/lean/bauplan-k52-m9.md (formalization.yaml)
ja   erkundung/steigung-150-31/lean/paket-11/ (formalization.yaml)
ja   erkundung/steigung-150-31/lean/paket-5/ (formalization.yaml)
ja   erkundung/steigung-150-31/quadratisch/chatgpt-7-k52.md (formalization.yaml)
ja   erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md (formalization.yaml)
ja   erkundung/stufe18/eintragstext-a9-fassung3.md (formalization.yaml)
ja   erkundung/stufe18/redteam/antworten.md (formalization.yaml)
ja   erkundung/stufe18/redteam/claude/redteam-fable.md (formalization.yaml)
ja   erkundung/stufe18/redteam/gemini/redteam-helium.md (formalization.yaml)
ja   erkundung/stufe18/redteam/openrouter/redteam-sol.md (formalization.yaml)
ja   lean/MatMulRank/ChallengeRankNine.lean (OVERVIEW.md,formalization.yaml)
ja   lean/MatMulRank/SolutionRankNine.lean (OVERVIEW.md,formalization.yaml)
ja   lean/YangBounds/ (formalization.yaml)
ja   lean/YangBounds/Upper3x2x6.lean (formalization.yaml)
ja   lean/YangBounds/Upper3x2x9.lean (formalization.yaml)
ja   lean/comparatorRankNine.json (formalization.yaml)
ja   lean/palomarPlusOne/formalization.yaml (formalization.yaml)
ja   lean/palomarRankNine/OVERVIEW.md (formalization.yaml)
ja   lean/palomarRankNine/formalization.yaml (formalization.yaml)
ja   lean/prosa/ (OVERVIEW.md,formalization.yaml)
ja   lean/prosa/s18_01_portierung.md (formalization.yaml)
ja   lean/prosa/s18_06_schlusslauf.md (OVERVIEW.md,formalization.yaml)
ja   lean/prosa/s18_abhaengigkeiten.md (OVERVIEW.md,formalization.yaml)
ja   lit/WACHE.md (formalization.yaml)
ja   pruefer/zweitpruefung-s18/ (formalization.yaml)
ja   pruefer/zweitpruefung-s18/bericht.md (formalization.yaml)
ja   pruefvermerke/openrouter/s18-aussagenabgleich-sol.md (formalization.yaml)
ja   pruefvermerke/s18-aussagenabgleich-pruefer.md (formalization.yaml)
ja   verfahren/3x2x6-r30-hk71.json (formalization.yaml)
ja   versuche/ (formalization.yaml)
ja   erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md (Kurzname 3578b6e8-chatgpt-a9-wegdatei-starrheit.md)
ja   erkundung/char2-allgemein/claude/chatgpt-a9-nr31-ohne-bezout.md (Kurzname chatgpt-a9-nr31-ohne-bezout.md)
ja   erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md (Kurzname codex-astra-a9-lean-bauplan.md)
ja   erkundung/steigung-150-31/lean/paket-5 (Kurzname paket-5)
ja   erkundung/steigung-150-31/lean/paket-7 (Kurzname paket-7)
ja   erkundung/steigung-150-31/lean/paket-11 (Kurzname paket-11)
ja   erkundung/steigung-150-31/lean/paket-a9-a (Kurzname paket-a9-a)
ja   erkundung/steigung-150-31/lean/paket-a9-o (Kurzname paket-a9-o)
--   eintragstext-oeffentlich.md (nur auf Zweig redteam18-lesestand genannt, kein Pfad des Stands)
ALLE VORHANDEN
```

Zur letzten Zeile: `review.notes` nennt `eintragstext-oeffentlich.md` ausdrücklich als Datei des Lesestands `3cd27a04f9de68ae5753d6f437bbe7e503349e3f` (Zweig `redteam18-lesestand`). Dort liegt sie an der Wurzel. Das wurde mit `git cat-file -e` geprüft. Es ist kein Pfad des eingereichten Stands und wird dort auch nicht als solcher behauptet.

Vor der Übernahme fehlten im Stand `6f2dd992` mit demselben Skript diese Pfade: die acht des Auftrags und `pruefer/zweitpruefung-s18/` mit `bericht.md`. Der Abschnitt vom 20.12. in `lit/WACHE.md` fehlte ebenfalls. Das Skript sieht ihn nicht, weil es nur Pfade prüft.

Zusätzlich prüfte ich die 18 verschiedenen GitHub-Links in `OVERVIEW.md`, die auf `9a61d1eb…` zeigen. Jeder verlinkte Pfad existiert in diesem Commit.

Skript `pfade.py` (aufgerufen aus der Repo-Wurzel mit `python3 pfade.py .`):

```python
import re, os, sys
root = sys.argv[1]
files = ['lean/palomarRankNine/formalization.yaml', 'lean/palomarRankNine/OVERVIEW.md']
pat = re.compile(r'(?<![\w/.-])((?:erkundung|lean|lit|pruefvermerke|pruefer|verfahren|versuche|archiv|behauptungen|ergebnisse|\.github)/[A-Za-z0-9_./-]*|[A-Z]+\.md|MatMulRank/[A-Za-z0-9_]+\.lean|YangBounds/[A-Za-z0-9_]+\.lean)')
found = {}
for f in files:
    txt = open(os.path.join(root, f), encoding='utf-8').read()
    for m in pat.finditer(txt):
        p = m.group(1).rstrip('.,;:)')
        found.setdefault(p, set()).add(os.path.basename(f))
extra = {
 '3578b6e8-chatgpt-a9-wegdatei-starrheit.md': 'erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md',
 'chatgpt-a9-nr31-ohne-bezout.md': 'erkundung/char2-allgemein/claude/chatgpt-a9-nr31-ohne-bezout.md',
 'codex-astra-a9-lean-bauplan.md': 'erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md',
 'paket-5': 'erkundung/steigung-150-31/lean/paket-5', 'paket-7': 'erkundung/steigung-150-31/lean/paket-7',
 'paket-11': 'erkundung/steigung-150-31/lean/paket-11', 'paket-a9-a': 'erkundung/steigung-150-31/lean/paket-a9-a',
 'paket-a9-o': 'erkundung/steigung-150-31/lean/paket-a9-o',
 'eintragstext-oeffentlich.md': None,
}
ok = True
for p in sorted(found):
    q = p
    if p == 'OVERVIEW.md': q = 'lean/palomarRankNine/OVERVIEW.md'
    if p.startswith('MatMulRank/') or p.startswith('YangBounds/'):
        q = 'lean/' + p
    ex = os.path.exists(os.path.join(root, q))
    ok &= ex
    print(('ja  ' if ex else 'NEIN'), q, '(' + ','.join(sorted(found[p])) + ')')
for k, v in extra.items():
    if v is None:
        print('--  ', k, '(nur auf Zweig redteam18-lesestand genannt, kein Pfad des Stands)'); continue
    ex = os.path.exists(os.path.join(root, v)); ok &= ex
    print(('ja  ' if ex else 'NEIN'), v, '(Kurzname ' + k + ')')
print('ALLE VORHANDEN' if ok else 'FEHLT ETWAS')
```

## Teil B: geänderte Stellen

Der Wortlaut ist aus der YAML-Datei entnommen, die Zeilenumbrüche des gefalteten Blocks sind zu Leerzeichen zusammengezogen.

### B.1 Zusammenfassung (`project.description`, Abstract)

Alt:
> The upper bound 45 comes from an algorithm with 45 products that was built in this repository, modeled on the construction of Hopcroft and Kerr (1971); its integer tables were computed here, not copied from their paper.

Neu:
> The upper bound 45 follows the construction of Hopcroft and Kerr (1971); part of its tables is taken verbatim from Lacelle (arXiv:2606.13408v3), the rest was found in this repository (METHODS).

Der Abstract hält sich kurz und verweist auf METHODS. Dort steht die Aufteilung genau wie im Feld `origin`.

### B.2 METHODS, obere Schranke (`project.description`)

Alt:
> Upper bound: a 30-product algorithm for <3,2,6> and its first 15 products restricted to three columns, a 15-product algorithm for <3,2,3>, on disjoint column blocks; the tables follow the construction of Hopcroft and Kerr as reproduced by Lacelle (arXiv:2606.13408v3), partly found again by search. Lean checks both identities over Z …

Neu:
> Upper bound: a 30-product algorithm for <3,2,6> and its first 15 products restricted to three columns, a 15-product algorithm for <3,2,3>, on disjoint column blocks. The 30 products follow Hopcroft and Kerr in two blocks of three columns. The three diagonal methods of each block, two products each (12 of the 30), are taken verbatim from Lacelle's reproduction of their construction (Section 7.1(i)); the three products for each pair of rows (Hopcroft-Kerr Lemma 2; 18 of the 30) were found here by an exhaustive search over linear forms with coefficients -1, 0, 1; the completion matrix was chosen here, the output coefficients solved exactly over Q. Lean checks both identities over Z …

Abgleich mit `verfahren/3x2x6-r30-hk71.json`:
- Feld `origin.method`: „Diagonalverfahren 1 bis 3 wörtlich aus Lacelle26 7.1 (i); die drei Paarprodukte je Methodenpaar (HK Lemma 2) durch eigene erschöpfende Suche über Linearformen mit Koeffizienten -1, 0, 1 neu bestimmt; Ergänzungsmatrix selbst gewählt; w durch exakte Gauß-Elimination über Q bestimmt.“
- Feld `notes`, Zählung: zwei Blöcke zu je 15 Produkten. Je Block bekommen die Zeilen 0, 1 und 2 je ein Diagonalverfahren mit 2 Produkten, zusammen 6 Produkte. Die Zeilenpaare bekommen je 3 Produkte, zusammen 9. Insgesamt sind das 12 Diagonal- und 18 Paarprodukte. Der Block für ⟨3,2,3⟩ besteht aus den Produkten 1 bis 15.

### B.3 Quelle Hopcroft–Kerr (`sources[2].note`)

Alt (zweiter Teil der Notiz):
> No file or table of that work is copied: following their construction as reproduced by B. Lacelle (A catalog of fast matrix multiplication algorithms with exhaustive derivations, arXiv:2606.13408v3, Section 7.1), the 30 products were determined in this repository, the products for pairs of rows by an exhaustive search (origin field of the data file).

Neu:
> The paper itself was read only as publisher abstract; no table is copied from it. The building blocks follow its reproduction by B. Lacelle (next source, Section 7.1, parts (i) to (v)). By the origin field of the data file: the three diagonal methods of each of the two blocks, two products each (12 of the 30 products), are taken verbatim from Lacelle, Section 7.1(i); the three products for each pair of rows (Lemma 2 of Hopcroft and Kerr; 18 of the 30 products) were found in this repository by an exhaustive search over linear forms with coefficients -1, 0, 1; the completion matrix was chosen in this repository, and the output coefficients were solved exactly over Q.

Woher die Angaben stammen: Nach `origin.source` wurde HK71 nicht gelesen. `project.description` sagt dazu, Hopcroft–Kerr 1971 sei nur als Verlagsabstract gelesen worden. Laut `origin.source` übernimmt Lacelle die Bausteine aus Abschnitt 7.1, Teile (i) bis (v).

### B.4 Neuer Quelleneintrag Lacelle (`sources[3]`, neu)

```yaml
  - title: "A catalog of fast matrix multiplication algorithms with exhaustive derivations"
    authors: ["B. Lacelle"]
    type: paper
    id: "arXiv:2606.13408"
    location: "version 3 of 14 August 2026; Section 7.1(i), building blocks in Section 7.1 (i) to (v)"
    relationship: background
    note: >-
      Reproduces the construction of Hopcroft and Kerr. The three diagonal methods of
      Section 7.1(i), two products each, are taken verbatim into the data file
      verfahren/3x2x6-r30-hk71.json, once in each of its two blocks of three columns: 12 of
      the 30 products of the <3,2,6> algorithm in lean/YangBounds/Upper3x2x6.lean. The
      15-product block for <3,2,3> in lean/YangBounds/Upper3x2x9.lean is the first 15 of
      these products and contains six of them. The products for pairs of rows are not taken
      from this work; they were found in this repository (see the entry of Hopcroft and
      Kerr).
```

Herkunft der Angaben:
- Titel: aus der bisherigen Notiz der Quelle Hopcroft–Kerr.
- Autor „B. Lacelle“: aus dieser Notiz und aus `origin.source`.
- Kennung `arXiv:2606.13408` und Version 3: aus beiden.
- Datum der Version, 14. August 2026: aus Abschnitt I.8 von `eintragstext-a9-fassung3.md`, Zeile 99 („arXiv:2606.13408 (v3, 14 Aug 2026), Section 7.1“).
- Dass die Tabellen in `Upper3x2x6.lean` dieselben 30 Produkte beschreiben wie die Datendatei, steht in `review.notes` (DECOMPOSITION) und in `pruefer/zweitpruefung-s18/bericht.md`.

**Wahl von `relationship: background`.** Das v0.4-Schema erlaubt `formalizes`, `adapts`, `independently-proves`, `background` und `other`. Der Eintrag hat eine Quelle `type: original-proof`. Damit gilt die Herkunftsalternative „Original“: Jede Quelle muss dann `background` oder `other` sein (`palomar/ANFORDERUNGEN.md`, P-38 und P-39). `adapts` würde diese Alternative brechen und die Herkunft mehrdeutig machen. Das Übernommene betrifft nur die obere Schranke, die der Eintrag nicht als seinen Beitrag nennt. Wie Hopcroft–Kerr steht Lacelle deshalb unter `background`. Was übernommen ist, sagt die `note`.

### B.5 Erste Quelle (`sources[0].note`)

Alt:
> … and, for the upper bound, on the construction of Hopcroft and Kerr, all identified separately below.

Neu:
> … and, for the upper bound, on the construction of Hopcroft and Kerr as reproduced by Lacelle, all identified separately below.

### B.6 „on main“

- Kopfkommentar: „section I of erkundung/stufe18/eintragstext-a9-fassung3.md (on main; version 3 of 21 December 2026)“ wird zu „section I of erkundung/stufe18/eintragstext-a9-fassung3.md (version 3 of 21 December 2026)“.
- Kopfkommentar: „are in erkundung/stufe18/redteam/antworten.md (on main).“ wird zu „are in erkundung/stufe18/redteam/antworten.md.“
- `review.notes`, LITERATURE: „(erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md, on main)“ wird zu „(erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md)“.

Die Daten 20. und 21.12.2026 bleiben überall stehen. Danach kommt „on main“ in keiner der beiden Dateien mehr als Ortsangabe vor. Der Kopfkommentar nennt es nur noch in Anführungszeichen, wo er die Änderung beschreibt.

### B.7 `review.notes`, FINAL RUN

Alt:
> The submission state is a commit of the branch stufe18 at or after the merge of the red-team corrections at which the same holds compared with 9a61d1eb2b9d934271d58f07184fea7539b8a1ef; the repository owner chooses the commit.

Neu:
> Task S18-11 also took over, unchanged from the branch main, files outside lean/ that this file names (lit/WACHE.md with the check of 20 December 2026, the entry text, the red-team readings and answers, the statement checks and the second checking program). The submission state is a commit of the branch stufe18 at or after the merge of task S18-11 at which no .lean file, workflow or Comparator configuration differs from 9a61d1eb2b9d934271d58f07184fea7539b8a1ef; the repository owner chooses the commit.

Grund: Der alte Satz bezog „the same“ auf „change only this file, OVERVIEW.md and reports under lean/prosa/“. Mit Teil A stimmt das nicht mehr. Die eigentliche Bedingung, dass sich keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration ändert, gilt weiter.

### B.8 `automation`, Claude Code

Alt: „… the answers to the red-team findings and the corrections of this file, the overview and the entry text (S18-08). A Claude companion …“

Neu: „… the answers to the red-team findings and the corrections of this file, the overview and the entry text (S18-08); later revisions of this file (S18-10, S18-11). A Claude companion …“

### B.9 Kopfkommentar

Alt:
```
# Written in stage 18 of the project: first version by task S18-01, entry text transferred by
# task S18-06, corrected after the red-team readings by task S18-08. The text of record is
# section I of erkundung/stufe18/eintragstext-a9-fassung3.md (on main; version 3 of
# 21 December 2026). project.description contains its abstract and
…
# Modelled on lean/palomarPlusOne/formalization.yaml, which stays unchanged. Not submitted; no
# agent submits. Whether and when this entry is submitted is decided by the repository owner,
# who alone submits.
```

Neu:
```
# Written in stage 18 of the project: first version by task S18-01, entry text transferred by
# task S18-06, corrected after the red-team readings by task S18-08, roles shortened by task
# S18-10, revised by task S18-11 after Palomar's automated review of the submission at commit
# 6f2dd9929d565bb002b6d7248a71e795a0ed6cbe. The text of record is section I of
# erkundung/stufe18/eintragstext-a9-fassung3.md (version 3 of 21 December 2026). Task S18-11
# deviates from version 3 in one point: the abstract and the METHODS summary in
# project.description and the note of the source Hopcroft-Kerr now describe the provenance of
# the upper bound as the origin field of verfahren/3x2x6-r30-hk71.json does (diagonal methods
# verbatim from Lacelle, Section 7.1(i); products for pairs of rows found in this repository),
# and Lacelle has a source entry of its own. Reason: version 3 says that the integer tables
# were computed here and not copied, and the note said that the 30 products were determined
# here, which the origin field contradicts for the diagonal methods. Task S18-11 also took
# over, unchanged from main, the files that this file names and that the submitted commit
# lacked (the literature checks of 20 and 21 December 2026, the entry text, the red-team
# readings and answers, the statement checks, the second checking program); the references
# no longer say "on main". To stay under 10,000 characters, S18-11 shortened wording in
# SETTING and METHODS and dropped there repetitions and names that stand elsewhere in this
# file or in OVERVIEW.md. project.description contains its abstract and
…
# Modelled on lean/palomarPlusOne/formalization.yaml, which stays unchanged. No agent submits.
# Whether and when this entry is submitted is decided by the repository owner, who alone
# submits.
```

„Not submitted“ ist gestrichen, weil Justus den Eintrag inzwischen einmal eingereicht hat.

### B.10 `OVERVIEW.md`

Satz zum Commit, alt:
> … later commits change only `formalization.yaml`, this overview and reports under `lean/prosa/`. If the submission commit …

Neu:
> … later commits change only `formalization.yaml`, this overview and reports under `lean/prosa/`, and, with task S18-11, add files outside `lean/` that `formalization.yaml` names, unchanged from `main`. If the submission commit …

Obere Schranke, alt: „(Hopcroft–Kerr; its identity over `ℤ`, …“

Neu: „(construction of Hopcroft–Kerr, tables in part from Lacelle, arXiv:2606.13408v3; provenance under `sources` in `formalization.yaml`; its identity over `ℤ`, …“

Sonst bleibt die Übersicht unverändert. Sie verweist für die Herkunft auf die YAML-Datei und behauptet darüber hinaus nichts Neues.

### Weitere Stellen durchsucht

Gesucht habe ich in beiden Dateien nach `Lacelle`, `computed`, `determined`, `copied`, `search`, `tables`, `built in` und `30 products`. Die übrigen Treffer betreffen die Lean-Dateien der oberen Schranke (`contributors`, Codex: „Lean proofs … of the upper bound“; `automation`: „wrote the Lean files … of the upper bound“) oder die Prüfung der Tabellen (`review.notes`, DECOMPOSITION). Keine dieser Stellen sagt, die Produkte seien im Repo bestimmt worden. Sie bleiben unverändert.

## Kürzungen in `project.description`

Länge vorher 9 993 Zeichen, nach den Ergänzungen B.1 und B.2 zunächst 10 509 Zeichen, am Ende **9 985 Zeichen**. Gekürzt habe ich nur Wiederholungen und Verweise, die anderswo in der Datei oder in `OVERVIEW.md` stehen:

1. SETTING, alt: „The definition block of the statement file is identical to the one in MatMulRank/Definitions.lean, which the Solution imports (compared in every CI build); the earlier entries of this repository use the same definitions. There is no restriction on K beyond [Field K].“ Neu: „The Solution imports the same definition block from MatMulRank/Definitions.lean (compared in every CI build).“ Die früheren Einträge mit denselben Definitionen nennt `related_formalizations` („Same definitions“). Dass K keiner Bedingung außer `[Field K]` unterliegt, sagen schon der Abstract („for every field K, with no condition on the characteristic“) und SETTING („over [Field K]“).
2. Alt: „An overview of the statement, with links to the proof and to the lemmas that carry it, is in lean/palomarRankNine/OVERVIEW.md.“ Neu: „Overview with links to the proof and its lemmas: lean/palomarRankNine/OVERVIEW.md.“
3. METHODS, alt: „Yang's bound (formalized in this repository, YangN3.yang_theorem_one_proof) leaves exactly 44 products“. Neu: „Yang's bound leaves exactly 44 products“. Dass Yangs Normalisierung und Lemmata im Repo formalisiert sind, steht in der Notiz der Quelle Yang. Den Lean-Namen nennt `OVERVIEW.md`.
4. METHODS, alt: „formalized in fifteen Lean packages, the last of which also contains the combination (frame dimensions …“. Neu: „formalized in fifteen Lean packages (frame dimensions …“. Dass die Pakete auch die Fälle zusammenführen, steht in `automation` („the fifteen packages that exclude case A in characteristic 2 and combine the cases“).
5. METHODS, alt: „Combination: the proof distinguishes (2 : K) = 0 from (2 : K) != 0 inside; with the upper bound …“. Neu: „Combination: the proof splits on (2 : K) = 0 inside; with the upper bound …“. Der Inhalt ist derselbe.

Nicht angetastet habe ich die mathematischen Aussagen, die Einschränkungen der Literaturwache (Bläser und HK71 nur als Verlagsabstract, JaJa–Takche und Nazarov aus zweiter Hand, Suche nicht erschöpfend) und den Abschnitt AI PROVENANCE AND HUMAN INVOLVEMENT. Unverändert bleiben auch die Sätze des Abstracts zur Rolle von KI und Mensch.

## Prüfskript zur YAML-Datei

Ergebnis auf dem neuen Stand:

```
Größe Bytes: 40591 (Grenze 262144) True
ok   eine Abbildung oben, ohne doppelte Schlüssel und Merge-Schlüssel
ok   version: v0.4
ok   project.name (74 Zeichen)
ok   project.description (9985 Zeichen)
ok   project.authors
ok   project.responsible_maintainers
ok   project.license Apache-2.0
ok   classification.arxiv
ok   classification.msc2020
ok   sources nicht leer
ok   source 'The tensor rank of 3x2 by 2x9 matrix multiplicatio': relationship=other, type=original-proof
ok     role 187 Zeichen: Claude Code (Claude Opus 5.5, Anthropic, claude-opus-5-5)
ok     role 189 Zeichen: OpenAI ChatGPT (dot assistant; exact model version not verified)
ok     role 156 Zeichen: Claude Fable (Anthropic, claude-fable-5-2)
ok     role  77 Zeichen: GPT 6.2 Astra (OpenAI, in Codex)
ok     role 159 Zeichen: Codex (OpenAI; the research log names the model Sol, without version)
ok     role  40 Zeichen: Gemini 4 Neon (Google, gemini-4-neon, in the Gemini app)
ok     role  72 Zeichen: Claude companion session (Claude Opus 5.5, Anthropic, in the Claude app)
ok     role  51 Zeichen: Justus Jeserigk
ok   source 'New lower bounds on tensor rank of (n,2,m) matrix ': relationship=background, type=paper
ok   source 'On minimizing the number of multiplications necess': relationship=background, type=paper
ok   source 'A catalog of fast matrix multiplication algorithms': relationship=background, type=paper
ok   source 'Lower bounds for the multiplicative complexity of ': relationship=background, type=paper
ok   source 'Determining the tensor rank of 2x2xm matrix multip': relationship=background, type=other
ok   source 'Distinguishing fields by matrix multiplication ran': relationship=background, type=other
ok   source 'A lower bound for <3,2,m> matrix multiplication': relationship=background, type=paper
ok   source 'On a lower bound for the bilinear complexity of ma': relationship=background, type=paper
ok   source 'Universal Arbitrary-Field Matrix Multiplication Te': relationship=background, type=other
ok   source 'Collection of fast matrix multiplication algorithm': relationship=background, type=other
ok   Herkunft eindeutig: Alternative original
ok   keine Quelle formalizes/adapts/independently-proves
ok   automation.methods
ok   review.status = agent-reviewed
ok   kein Feld repository
ok   related_formalizations[].id
ALLES BESTANDEN
```

Die geprüften Pflichtfelder folgen `palomar/ANFORDERUNGEN.md`, P-29 bis P-41: Datei und Version, `project.name`, `project.description`, `project.authors`, `project.license`, `classification`, `automation.methods`, `review.status`, `project.responsible_maintainers`, `sources` mit `title`, `relationship` und gültigem `type` sowie `role` mit höchstens 200 Zeichen. Dazu kommen die eindeutige Herkunftsalternative, das fehlende Feld `repository` und `related_formalizations[].id`. S18-10 hatte das Laden, die Rollen und die Länge geprüft. Die übrigen Felder kommen hier dazu.

Skript `pruefe_yaml.py` (Aufruf `python3 pruefe_yaml.py lean/palomarRankNine/formalization.yaml`, PyYAML):

```python
import sys, yaml
p = sys.argv[1]
raw = open(p, 'rb').read()
raw.decode('utf-8')
print('Größe Bytes:', len(raw), '(Grenze 262144)', len(raw) <= 262144)
class NoDup(yaml.SafeLoader): pass
def cm(loader, node, deep=False):
    keys = [loader.construct_object(k, deep=deep) for k, _ in node.value]
    if len(keys) != len(set(keys)): raise ValueError('doppelter Schlüssel')
    if any(k == '<<' for k in keys): raise ValueError('Merge-Schlüssel')
    return yaml.SafeLoader.construct_mapping(loader, node, deep)
NoDup.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, cm)
d = yaml.load(raw, Loader=NoDup)
ok = True
def chk(c, msg):
    global ok; ok &= bool(c); print(('ok   ' if c else 'FEHL ') + msg)
chk(isinstance(d, dict), 'eine Abbildung oben, ohne doppelte Schlüssel und Merge-Schlüssel')
chk(d.get('version') == 'v0.4', 'version: v0.4')
pr = d['project']
chk(isinstance(pr.get('name'), str) and 0 < len(pr['name']) <= 300, f"project.name ({len(pr['name'])} Zeichen)")
L = len(pr['description'])
chk(isinstance(pr.get('description'), str) and 0 < L <= 10000, f'project.description ({L} Zeichen)')
for f in ('authors', 'responsible_maintainers'):
    v = pr.get(f); chk(isinstance(v, list) and v and all((a.get('name') if isinstance(a, dict) else a) for a in v), f'project.{f}')
chk(pr.get('license') == 'Apache-2.0', 'project.license Apache-2.0')
c = d['classification']
chk(1 <= len(c['arxiv']) <= 8 and len(set(c['arxiv'])) == len(c['arxiv']), 'classification.arxiv')
chk(len(c.get('msc2020', [])) <= 8, 'classification.msc2020')
S = d['sources']
REL = {'formalizes', 'adapts', 'independently-proves', 'background', 'other'}
TYP = {'paper', 'book', 'web discussion', 'folklore', 'original-proof', 'other'}
chk(isinstance(S, list) and S, 'sources nicht leer')
for s in S:
    chk(s.get('title') and s.get('relationship') in REL and s.get('type', 'other') in TYP,
        f"source {s['title'][:50]!r}: relationship={s['relationship']}, type={s.get('type')}")
    for ct in s.get('contributors', []):
        chk(ct.get('name') and ct.get('role') and len(ct['role']) <= 200, f"  role {len(ct['role']):3d} Zeichen: {ct['name']}")
orig = [s for s in S if s.get('type') == 'original-proof']
chk(orig and all(s['relationship'] == 'other' for s in orig) and all(s['relationship'] in ('background', 'other') for s in S),
    'Herkunft eindeutig: Alternative original')
chk(not any(s['relationship'] in ('formalizes', 'adapts', 'independently-proves') for s in S), 'keine Quelle formalizes/adapts/independently-proves')
m = d['automation']['methods']
chk(isinstance(m, list) and m and all(x.get('method') for x in m), 'automation.methods')
chk(isinstance(d['review'].get('status'), str) and d['review']['status'], f"review.status = {d['review']['status']}")
chk('repository' not in d, 'kein Feld repository')
chk(all(r.get('id') for r in d.get('related_formalizations', [])), 'related_formalizations[].id')
print('ALLES BESTANDEN' if ok else 'NICHT BESTANDEN')
```

## Offen und für den Begleitchat

- Die Übernahme von `pruefer/zweitpruefung-s18/` (zwei Dateien) geht über die Liste des Auftrags hinaus, siehe Teil A.
- Die Fassung 3 des Eintragstexts (`eintragstext-a9-fassung3.md`, byte-gleich übernommen) hat im Abstract und in I.3 noch den alten Wortlaut zur Herkunft der oberen Schranke. Das ist der Grund für den Hinweis im Kopfkommentar. Eine Fassung 4 gehört nicht zu diesem Auftrag.
- Die Läufe in Actions auf dem neuen Kopf habe ich nicht abgewartet und nicht ausgewertet. Keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration hat sich geändert.

## Nachtrag

Nachtrag des Begleitchats zu S18-11 vom 22.12.2026, nach seiner Prüfung von Pull Request 1904. Bearbeitet auf demselben Zweig `claude/eager-carson-41zyg4` im selben Pull Request, ohne Force-Push. Nach der Nachricht steht der Nachtrag auch am Ende des Auftrags auf `main`. Bei der Bearbeitung war `origin/main` aber noch `2b921ef7`, und der Auftrag dort endete ohne Nachtrag. Gearbeitet wurde nach dem Wortlaut der Nachricht. Wo dieser Nachtrag den Abschnitten oben widerspricht, gilt der Nachtrag. Das betrifft die Liste der Kürzungen, die Länge und den Kopfkommentar.

### N.1 Fassung 4 des Eintragstexts

Neue Datei `erkundung/stufe18/eintragstext-a9-fassung4.md`: eine Kopie von Fassung 3 mit diesen Änderungen:
- **Titelzeile:** „(Fassung 4)“ statt „(Fassung 3)“.
- **Kopfteil:** eine neue Zeile „Fassung 4: …“ nach der Zeile zu Fassung 3.
- **Abstract:** der Satz zur oberen Schranke.
- **I.3:** der Absatz „Upper bound“. Neu sind nur die Sätze zur Herkunft. Der Rest bleibt, von „All coefficients lie in …“ an.
- **I.6:** die Zeile „Upper bound“. Neu ist nur der Teil zur Herkunft, der Rest der Zeile bleibt.
- **Teil II:** am Ende ein Abschnitt „Fassung 4“ mit Liste und Grund.

Titelzeile und Kopfteil liegen außerhalb von Teil I. Sie sind nur geändert, damit die Datei sich selbst richtig benennt. `diff` gegen Fassung 3 zeigt genau diese sechs Stellen. Fassung 3 ist unverändert und gleich `main`, geprüft mit `git diff origin/main --`.

Neuer Wortlaut:
- **Abstract:** „The upper bound 45 follows Hopcroft and Kerr (1971); its tables are partly verbatim from Lacelle (arXiv:2606.13408v3), partly found in this repository (Section I.3).“
- **I.3:** „… placed on disjoint column blocks. The 30 products follow the construction of Hopcroft and Kerr, in two blocks of 15 products for three columns each. In each block, the three diagonal methods (two products each; 12 of the 30 products) are taken verbatim from Lacelle's reproduction of that construction (arXiv:2606.13408v3, Section 7.1(i)). The three products for each pair of rows (Lemma 2 of Hopcroft and Kerr; 18 of the 30 products) were found in this repository by an exhaustive search over linear forms with coefficients −1, 0, 1; the completion matrix was chosen in this repository, and the output coefficients were solved exactly over ℚ. All coefficients lie in {−1, 0, 1}. …“
- **I.6:** „Upper bound: after the construction of Hopcroft and Kerr; diagonal methods taken verbatim from Lacelle's reproduction (arXiv:2606.13408v3, Section 7.1(i)), products for pairs of rows found in this repository by an exhaustive search (Section I.3); Lean proof written with Codex …“

Inhaltlich stimmt das mit `project.description` (Abstract, METHODS) und der Notiz zu Hopcroft–Kerr in der YAML überein. Die YAML ist wegen der Längengrenze knapper gefasst.

### N.2 Verweise auf Fassung 4 und Folgestellen

- **`project.description`:** „Details: section I.3 of erkundung/stufe18/eintragstext-a9-fassung3.md.“ wird zu „… eintragstext-a9-fassung4.md.“
- **Kopfkommentar:** Die maßgebliche Fassung ist jetzt Fassung 4 (22.12.2026, von S18-11). Fassung 3 bleibt daneben unverändert. Der Kommentar spricht nicht mehr von einer Abweichung. Er nennt die Herkunft nach dem Feld `origin`, die eigene Quelle Lacelle und den Grund. Unter den übernommenen Dateien steht jetzt ausdrücklich „version 3 of the entry text“. Zu den Kürzungen sagt er: „S18-11 shortened wording in project.description outside the passages corrected after the red-team readings.“
- **`review.notes`, FINAL RUN:** Ergänzt ist „…, and added version 4 of the entry text (erkundung/stufe18/eintragstext-a9-fassung4.md) as a new file.“ Bei den übernommenen Dateien heißt es jetzt „version 3 of the entry text“ statt „the entry text“.
- **`OVERVIEW.md`:** Aus „… add files outside `lean/` that `formalization.yaml` names, unchanged from `main`.“ wird „… add files outside `lean/` that `formalization.yaml` names: unchanged from `main`, except version 4 of the entry text (`erkundung/stufe18/eintragstext-a9-fassung4.md`), which is new.“

### N.3 Abgleich der Kürzungen mit Nr. 1 bis 38

Grundlage ist `erkundung/stufe18/redteam/antworten.md`, Tabelle Nr. 1 bis 38. Verglichen wird `project.description` beim eingereichten Commit `6f2dd992` mit dem neuen Stand, Satz für Satz per Skript (`difflib` über die an `.`, `;` und `:` getrennten Sätze).

**Kürzungen der ersten Runde und was mit ihnen geschah:**

| Kürzung (erste Runde) | berührte Nr. | jetzt |
|---|---|---|
| Satz zum Definitionsblock gekürzt, „the earlier entries of this repository use the same definitions“ gestrichen | **21** | **zurückgenommen**, Wortlaut wie bei `6f2dd992` |
| „There is no restriction on K beyond [Field K].“ gestrichen | keine | bleibt gestrichen. Gleiches sagen der Abstract („for every field K, with no condition on the characteristic“), der Satz zu `tensorRank` („over [Field K]“) und die Aussage („for every field K“). |
| „An overview of the statement, with links to the proof and to the lemmas that carry it, is in …“ umformuliert | **7** | **zurückgenommen**, Wortlaut wie bei `6f2dd992` |
| „(formalized in this repository, YangN3.yang_theorem_one_proof)“ gestrichen | **5** | **ersetzt** durch „Yang's bound (formalized here, not assumed)“. Der Kern von Nr. 5 steht damit wieder da, sogar mit „not assumed“, das vorher in der Beschreibung fehlte. Der Lean-Name `YangN3.yang_theorem_one_proof` steht in `OVERVIEW.md` und in I.3 von Fassung 4. |
| „, the last of which also contains the combination“ gestrichen | **8** | **zurückgenommen**, Wortlaut wie bei `6f2dd992` |
| „Combination: the proof distinguishes (2 : K) = 0 from (2 : K) != 0 inside; …“ umformuliert | keine (Nr. 39 betrifft „Combination“ in `OVERVIEW.md`, nicht hier) | jetzt „Combination: the proof splits on (2 : K) = 0; with the upper bound this gives the registered equality.“ |

**Neue Kürzungen in diesem Nachtrag:**

| Kürzung | berührte Nr. |
|---|---|
| „THE REGISTERED STATEMENT, stated in … and proved in …:“ wird zu „THE REGISTERED STATEMENT (in …, proof in …):“ | keine |
| „METHODS (summary; Lean checks the proofs, not this summary). Only the statement above is registered and compared; the lemmas named in OVERVIEW.md are kernel-checked in the build but not registered.“ wird zu „METHODS (summary, not checked by Lean). The lemmas in OVERVIEW.md are kernel-checked but not registered.“ Dass nur ⟨3,2,9⟩ registriert ist, sagt der Satz aus Nr. 9 in SETTING („Only <3,2,9> is registered.“), der unverändert bleibt. | keine |
| Eigener Text von S18-11, Abstract: „… follows Hopcroft and Kerr (1971), with tables partly taken verbatim from Lacelle … and partly found here (METHODS).“ wird zu „… follows Hopcroft and Kerr (1971); its tables are partly verbatim from Lacelle (arXiv:2606.13408v3), partly found here (METHODS).“ | 2 (siehe unten) |
| Eigener Text von S18-11, METHODS: Der Aufbau der oberen Schranke ist knapper gefasst: „a 30-product algorithm for <3,2,6> after Hopcroft and Kerr (two blocks of 15 products, three columns each) and its first block as a 15-product algorithm for <3,2,3>, on disjoint columns“. Die Angaben zu Lacelle, Suche, Ergänzungsmatrix und ℚ sind vollständig. | 2 (siehe unten) |

**Zu Nr. 2.** Die Stellen zur oberen Schranke im Abstract und in METHODS sind die Stellen, die Nr. 2 korrigiert hat und die Palomar jetzt beanstandet. S18-11 ersetzt sie, nimmt Nr. 2 aber nicht zurück. Nr. 2 wollte drei Dinge: nicht „the classical construction“, Lacelle nennen und die eigene Suche nennen. Das steht weiter da, nach dem Feld `origin` genauer als vorher.

**Unverändert** bleiben in `project.description` die übrigen korrigierten Stellen. Am Satzvergleich nachgesehen: Nr. 3, 4, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 25, 26, 27, 28, 29, 30, 35, 37 und 38. Nr. 1, 6, 23, 31 bis 34 und 36 betreffen `review`, I.5, I.8 oder Stellen außerhalb der Beschreibung. Dort hat S18-11 nur den FINAL-RUN-Satz zu Nr. 34 geändert (oben B.7 und N.2): Er nennt jetzt den Stand nach S18-11. Die Bedingung „no .lean file … differs from 9a61d1eb…“ bleibt.

### N.4 Prüfungen auf dem neuen Stand

Skripte wie oben. `pruefe_yaml.py` hat zusätzlich eine Prüfung auf Nicht-ASCII:

```python
D = d['project']['description']
fremd = sorted({w for w in __import__('re').findall(r'\S*[^\x00-\x7f]\S*', D)})
print(('ok   ' if fremd == ['Bläser'] or all(w.startswith('Bläser') for w in fremd) else 'FEHL ') + 'Nicht-ASCII in project.description nur in: ' + ', '.join(fremd))
```

Ergebnisse:
- **YAML:** lädt ohne doppelte Schlüssel und ohne Merge-Schlüssel, 40 652 Bytes. Alle Prüfungen von oben sind bestanden.
- **`project.description`:** **9 983 Zeichen** (bei `6f2dd992`: 9 993).
- **Nicht-ASCII in der Beschreibung:** nur im Wort „Bläser's“.
- **Rollen:** 187, 189, 156, 77, 159, 40, 72 und 51 Zeichen, alle ≤ 200.
- **Pflichtfelder nach v0.4 und eindeutige Herkunft (Alternative original):** bestanden.
- **Pfade:** `pfade.py` meldet „ALLE VORHANDEN“, 53 Pfade und Kurznamen mit „ja“. Gegenüber der Liste oben ist eine Zeile anders: `erkundung/stufe18/eintragstext-a9-fassung4.md (OVERVIEW.md,formalization.yaml)` steht statt `erkundung/stufe18/eintragstext-a9-fassung3.md (formalization.yaml)`. Fassung 3 nennt die YAML nur noch als „version 3“ ohne Pfad. Die Datei liegt trotzdem im Stand. `eintragstext-oeffentlich.md` bleibt wie oben ein Pfad des Lesestands `3cd27a04`.
- **`.lean`, Workflows, Comparator:** `git diff --name-only 9a61d1eb2b9d934271d58f07184fea7539b8a1ef` gegen die Arbeitskopie, gefiltert auf `\.lean$`, `^\.github/` und `comparator`, gibt nichts aus. Gegenüber `9a61d1eb` ist keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration geändert.
