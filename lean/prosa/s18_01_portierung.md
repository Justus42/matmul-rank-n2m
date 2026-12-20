# S18-01: Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration

Bericht zum Auftrag S18-01 (Stufe 18, Protokoll 0.22, Auftraggeber: Begleitchat). Kein Status. Den Status setzt Justus.

Ausgangsstand: Sammelzweig `stufe18` bei `38f765f` (gleich `main`). Eigener Zweig `claude/confident-galileo-3ewtur`, aus `38f765f` angelegt, Pull Request 1751 an `stufe18`.

Gelesen: `CLAUDE.md`; `PROTOKOLL.md` 0.22 (Abschnitt 3 „Stufe 18“ und als Vorbild „Stufe 17“, Abschnitt 4 mit „Rollen in Stufe 18“, Abschnitt 5); `STATUS.md`; `LOG.md` ab dem Entwurf der Stufe 18. Einen Eintrag zum Start der Stufe 18 gibt es in `LOG.md` auf `38f765f` noch nicht; der jüngste Eintrag ist der achthundertzweiundzwanzigste Teil (README-Neufassung). Dazu `erkundung/palomar-formalien.md`, das Paket mit `RankNineAllO.lean`, `bericht-a9-o.md` und Bauliste `paket-a9-module.txt`, die Vorbilder der Stufe 17 (Aussagen- und Lösungsdatei, Comparator-Konfiguration, `lean/palomarPlusOne/`, Skripte, Workflows, `lean/prosa/s17_01_portierung.md`). Die Machbarkeit `opus-machbarkeit-a9-plus-zwei.md` §A habe ich nur als Hinweis für die Zahl der Dateien benutzt. Keine Subagenten, keine Fremdmodell-Anfragen.

## 1. Workflows (Schritt 1)

`stufe18` steht jetzt in den Push-Zweigen von `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml` und `comparator.yml`. Die `pull_request`-Auslöser haben keinen Zweigfilter. Alle vier Workflows liefen deshalb schon beim Pull Request 1751 an `stufe18` an (Abschnitt 7). Ein vorgezogener eigener Pull Request war nicht nötig.

## 2. Importabschluss (Schritt 2)

### Programm

Wurzel ist `RankNineAllO.lean`. Das Programm folgt den `import YangBounds.*`- und `import MatMulRank.*`-Zeilen transitiv. Ein Modul, dessen Datei schon unter `lean/` liegt, gilt als Hauptbaum; seinen Importen folgt es dort. Für jedes andere Modul `YangBounds.X` ist die Quelle der einzige Eintrag `…/X.lean` der Bauliste `paket-a9-module.txt`. Fehlt er oder steht er mehrfach dort, ist das ein Fehler. Gleichnamige Dateien anderswo unter `erkundung/` zählt das Programm, benutzt sie aber nie. Anders als in Stufe 17 gibt es kein einzelnes Paketverzeichnis; die Bauliste ordnet jedem Modulnamen genau eine Datei zu.

Aufruf aus dem Wurzelverzeichnis des Repos auf `38f765f` (vor der Portierung):

```sh
python3 importabschluss.py erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean \
  erkundung/steigung-150-31/lean/paket-a9-module.txt
```

```python
#!/usr/bin/env python3
"""S18-01: transitive import closure of RankNineAllO.lean over erkundung/.

Usage (from the repository root):
    python3 importabschluss.py ROOT_FILE BUILD_LIST

ROOT_FILE is erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean. Its
`import YangBounds.*` lines are the roots. BUILD_LIST is
erkundung/steigung-150-31/lean/paket-a9-module.txt (one source path under erkundung/ per
line; comments and blank lines ignored). The build list maps a module name YangBounds.X to
its source file .../X.lean; it is the only source of files.

The program follows the `import YangBounds.*` and `import MatMulRank.*` lines (also
`public import`, `meta import`) transitively.

* A module YangBounds.X whose file lean/YangBounds/X.lean exists is already in the main tree.
  Its imports are followed from that file; it is not listed.
* Otherwise the source is the unique build-list entry with file name X.lean. A missing or
  ambiguous entry is an error. Files of the same name elsewhere under erkundung/ are counted
  (same content / different content) and reported, but never used.
* `import MatMulRank.*` lines are followed in lean/MatMulRank/ (they must exist there).
* Mathlib, Lean, Std and other imports end the search.

Output: one line per listed file in a valid build order (dependencies first), with module,
path, SHA-256 and physical line count; then the main-tree modules reached and a summary.
Exit code 1 on any error.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(".").resolve()
LEAN = ROOT / "lean"
ERK = ROOT / "erkundung"
IMPORT_RE = re.compile(r"^\s*(?:public\s+)?(?:meta\s+)?import\s+(.+?)\s*$")


def imports(path: Path) -> list[str]:
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = IMPORT_RE.match(line)
        if m:
            out += m.group(1).split()
    return out


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lines(path: Path) -> int:
    return len(path.read_bytes().splitlines())


def main(root_file: str, build_list: str) -> int:
    errors = []
    rootp = (ROOT / root_file).resolve()
    bl: dict[str, list[Path]] = {}
    for line in (ROOT / build_list).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            p = (ERK / line).resolve()
            bl.setdefault(p.name, []).append(p)
    erk_index: dict[str, list[Path]] = {}
    for p in sorted(ERK.rglob("*.lean")):
        erk_index.setdefault(p.name, []).append(p.resolve())

    resolved: dict[str, tuple[str, Path]] = {}
    order: list[str] = []
    state: dict[str, int] = {}

    def resolve(mod: str):
        parts = mod.split(".")
        if parts[0] == "MatMulRank":
            p = LEAN.joinpath(*parts).with_suffix(".lean")
            if not p.is_file():
                errors.append(f"{mod}: lean/{'/'.join(parts)}.lean missing")
                return None
            return ("main", p)
        if parts[0] != "YangBounds":
            return None
        p = LEAN.joinpath(*parts).with_suffix(".lean")
        if p.is_file():
            return ("main", p)
        cands = bl.get(parts[-1] + ".lean", []) if len(parts) == 2 else []
        if len(cands) != 1 or not cands[0].is_file():
            errors.append(f"{mod}: not in lean/, build-list entries: {len(cands)}")
            return None
        return ("erkundung", cands[0])

    def visit(mod: str, path: Path | None = None):
        if state.get(mod) == 2:
            return
        if state.get(mod) == 1:
            errors.append(f"import cycle at {mod}")
            return
        r = ("erkundung", path) if path else resolve(mod)
        if r is None:
            state[mod] = 2
            return
        state[mod] = 1
        resolved[mod] = r
        for dep in imports(r[1]):
            if dep.split(".")[0] in ("YangBounds", "MatMulRank"):
                visit(dep)
        state[mod] = 2
        order.append(mod)

    rootmod = "YangBounds." + rootp.stem
    if (LEAN / "YangBounds" / rootp.name).exists():
        errors.append(f"{rootp.name} already under lean/YangBounds/")
    visit(rootmod, rootp)

    listed = [m for m in order if resolved[m][0] == "erkundung"]
    print(f"ROOT|{rootp.relative_to(ROOT).as_posix()}")
    print("| # | module | source under erkundung/ | SHA-256 | lines |")
    print("|---|---|---|---|---|")
    for i, m in enumerate(listed, 1):
        p = resolved[m][1]
        print(f"| {i} | `{m}` | `{p.relative_to(ERK).as_posix()}` | `{sha256(p)}` | {lines(p)} |")
    main_tree = [m for m in order if resolved[m][0] == "main"]
    print()
    print("MAIN-TREE|" + " ".join(main_tree))
    same = diff = 0
    for m in listed:
        p = resolved[m][1]
        for q in erk_index.get(p.name, []):
            if q != p:
                if sha256(q) == sha256(p):
                    same += 1
                else:
                    diff += 1
    print(f"NAMESAKES|elsewhere under erkundung/: {same} identical, {diff} different (not used)")
    for name in sorted(bl):
        if len(bl[name]) > 1:
            print(f"BUILD-LIST-DUPLICATE|{name}|{len(bl[name])}")
    print(f"CLOSURE|from erkundung={len(listed)}|already in lean/={len(main_tree)}"
          f"|lines={sum(lines(resolved[m][1]) for m in listed)}")
    for e in errors:
        print(f"ERROR|{e}")
    return 1 if errors else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main(a[0], a[1]))
```

Ausgabe (Exit 0, kein `ERROR`), ohne die Tabelle und ohne die Zeile `MAIN-TREE`:

```text
ROOT|erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean
NAMESAKES|elsewhere under erkundung/: 0 identical, 0 different (not used)
CLOSURE|from erkundung=31|already in lean/=98|lines=13469
```

Keine Zeile `BUILD-LIST-DUPLICATE`: Jeder Dateiname steht in der Bauliste höchstens einmal.

Die Zeile `MAIN-TREE` nennt 98 Module des Hauptbaums, die der Abschluss erreicht: `MatMulRank.Definitions`, `MatMulRank.Solution` und 96 Module unter `YangBounds`, darunter `YangBounds.Upper3x2x9` und `YangBounds.Upper3x2x6`. Die Bauliste nennt 42 Dateien, die schon unter `lean/YangBounds/` liegen (darunter `paket-8/Upper3x2x9.lean`). Alle 42 sind zeichengleich mit ihrer Datei im Hauptbaum (`cmp`). Der Bau unter `erkundung/` und der Bau hier benutzen also dieselben Dateien.

### Tabelle

Die Reihenfolge ist eine gültige Bau-Reihenfolge, Abhängigkeiten zuerst. Gezählt sind physische Zeilen.

| # | module | source under erkundung/ | SHA-256 | lines |
|---|---|---|---|---|
| 1 | `YangBounds.NineShortAnyChar` | `steigung-150-31/lean/paket-11/NineShortAnyChar.lean` | `ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe` | 117 |
| 2 | `YangBounds.SmallRanks` | `steigung-150-31/lean/paket-5/SmallRanks.lean` | `14fba478f6aae23d7c6b773aa40e9088e98e57e5f8aa3b9daa58ed5cbe619519` | 98 |
| 3 | `YangBounds.SmallRanksNine` | `steigung-150-31/lean/paket-7/SmallRanksNine.lean` | `3358b287e87d24586e532a96244a3a3e808392bf3de059a21b41c5558e4d867e` | 119 |
| 4 | `YangBounds.RigidFrameA` | `steigung-150-31/lean/paket-a9-a/RigidFrameA.lean` | `d9ee57c93f3881ea53b64aa183ebf33c3ffe79feb3d91768ecf7f4ca290ed82b` | 386 |
| 5 | `YangBounds.RigidWitnessB` | `steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean` | `f09d6c7fd0a27d2ff0d1a6a2402492818ee822925f86e14bd9550aa4c50068d6` | 577 |
| 6 | `YangBounds.RigidNormalC` | `steigung-150-31/lean/paket-a9-c/RigidNormalC.lean` | `2f7fd545c5892dcb97ef2d3bdf27ef9b763faa9468e225955275193550fc3562` | 775 |
| 7 | `YangBounds.RigidRowD` | `steigung-150-31/lean/paket-a9-d/RigidRowD.lean` | `382282cbc70ece6918b076f431604ba5f62f342470a65cfa18ff77ea584da602` | 838 |
| 8 | `YangBounds.RigidBlockD` | `steigung-150-31/lean/paket-a9-d/RigidBlockD.lean` | `247524986eda9da06e076b231f14708d76e43928e867fa6943242ea426807938` | 654 |
| 9 | `YangBounds.RigidContractE` | `steigung-150-31/lean/paket-a9-e/RigidContractE.lean` | `42bdd2ed2775c9a45d5cb03d31d35704f5cf7d4f9ba510185ba882c91760ec49` | 421 |
| 10 | `YangBounds.RigidCubicE` | `steigung-150-31/lean/paket-a9-e/RigidCubicE.lean` | `9e4e6eb0489024e501b6cfd980ff7f3185db1079cd3275181faae2a34bced421` | 259 |
| 11 | `YangBounds.RigidLiftE` | `steigung-150-31/lean/paket-a9-e/RigidLiftE.lean` | `92a4c542356d515065e3dba2872e301e304b809606de68dffc5cbfa421693db1` | 178 |
| 12 | `YangBounds.RigidQuotF2` | `steigung-150-31/lean/paket-a9-f2/RigidQuotF2.lean` | `0a6494b3324dde5e926d0357c2913c3fe40d7692e88e3d5792aa4dcd620233b3` | 498 |
| 13 | `YangBounds.RigidQuarticG` | `steigung-150-31/lean/paket-a9-g/RigidQuarticG.lean` | `5504607e31d662a9d35e9e507ba70b0f11cefa253436252bd409381e3876a4c8` | 1140 |
| 14 | `YangBounds.RigidIncidenceG` | `steigung-150-31/lean/paket-a9-g/RigidIncidenceG.lean` | `ab3e6ac384d61846d8f3311feeb1a924148c9607f02b18262534448bde3288f8` | 541 |
| 15 | `YangBounds.RigidDefectG` | `steigung-150-31/lean/paket-a9-g/RigidDefectG.lean` | `182385c585c6ae83fb368a43e91e30a2ac569fbf583fcb05840893b5c618cdad` | 359 |
| 16 | `YangBounds.RigidG0H` | `steigung-150-31/lean/paket-a9-h/RigidG0H.lean` | `85f8a1ad685f075066e61f73dfaccda88e43000b7779518dcc6a1b936430f725` | 475 |
| 17 | `YangBounds.RigidRanksI` | `steigung-150-31/lean/paket-a9-i/RigidRanksI.lean` | `c507ed7695a3f54787cda4c05352891e58e9e4e10de73fed0bbbeba5c4218506` | 493 |
| 18 | `YangBounds.RigidSingularI` | `steigung-150-31/lean/paket-a9-i/RigidSingularI.lean` | `4109eff48079098ae0b5364c0f32fb295addcb008577221c9cf81afaef194c89` | 537 |
| 19 | `YangBounds.RigidSupportI` | `steigung-150-31/lean/paket-a9-i/RigidSupportI.lean` | `606b3a6b60e6e35543844734dc1e0b452d966196c1d1f31072c39f79e00ce48a` | 364 |
| 20 | `YangBounds.RigidLineJ` | `steigung-150-31/lean/paket-a9-j/RigidLineJ.lean` | `f5a8f45cff3abad39248ed0a282dcd7c7d7eab6305f62e1a565ee38642f53da2` | 326 |
| 21 | `YangBounds.RigidCountJ` | `steigung-150-31/lean/paket-a9-j/RigidCountJ.lean` | `b356b72acc989346538ec03ab95a954508400a84b5322c7113e8ff583eeb11b8` | 173 |
| 22 | `YangBounds.RigidMeetJ` | `steigung-150-31/lean/paket-a9-j/RigidMeetJ.lean` | `0be7a7e4dc996b7348e22ba6c2f20bc3b1e44e8a000ad06d622cdd1ed99ba849` | 302 |
| 23 | `YangBounds.RigidSliceK` | `steigung-150-31/lean/paket-a9-k/RigidSliceK.lean` | `148e9305afcaf4a9a6b0e320349b9500699b79b10c2a594caf4413922b700756` | 761 |
| 24 | `YangBounds.RigidOrbitK` | `steigung-150-31/lean/paket-a9-k/RigidOrbitK.lean` | `ed8ec404530dbc64965b15e510a18bb80f8c4ea1a38b10187066934437179b14` | 223 |
| 25 | `YangBounds.RigidPlanesL` | `steigung-150-31/lean/paket-a9-l/RigidPlanesL.lean` | `e23453d8aa484d4cafc9a36834b783509b597f6f1620f0ceea5932b048c1544d` | 929 |
| 26 | `YangBounds.RigidOuterL` | `steigung-150-31/lean/paket-a9-l/RigidOuterL.lean` | `56cfcaec0ffd046d534bcad0b0b75aac6a52800237d60fa8ba08d86de4c9a65a` | 395 |
| 27 | `YangBounds.RigidCubicsM` | `steigung-150-31/lean/paket-a9-m/RigidCubicsM.lean` | `9f754eecdd17a38a03cf41bbb78dccaf0e34e31ae49e81a6c85dcdf7933eb976` | 690 |
| 28 | `YangBounds.RigidQuadricM` | `steigung-150-31/lean/paket-a9-m/RigidQuadricM.lean` | `39d15a41e40d2eda4df453f8e676744f77a7577b19db23a62b0403d8b499e769` | 244 |
| 29 | `YangBounds.TorusCoreN` | `steigung-150-31/lean/paket-a9-n/TorusCoreN.lean` | `7f862efae802d1b8adb0afef0c545b243ae270f3f1f60017070e020af9aa8269` | 299 |
| 30 | `YangBounds.TorusBoundN` | `steigung-150-31/lean/paket-a9-n/TorusBoundN.lean` | `0fb07a485ee9c8d70cd6e96e926b02775c10aa811368045d17dd93eb8e628ed5` | 238 |
| 31 | `YangBounds.RankNineAllO` | `steigung-150-31/lean/paket-a9-o/RankNineAllO.lean` | `6623c125b3ee3775ff2a3bb3f3637d194cef187aeb500268c2a1d1472dc60d7e` | 60 |

Die übrigen 21 Einträge der Bauliste liegen weder im Hauptbaum noch im Abschluss und sind nicht portiert: `PappusData25`, `PappusEleven`, `Slope1722`, `SlopeMw`, `PappusSummary`, `PappusAsymptoticUpper`, `PappusHeadline`, `PappusSplit`, `PappusSigned`, `PappusPolyMod`, `PappusData99Q`, `PappusData99Two`, `PappusData99Three`, `PappusCheck99Q`, `PappusCheck99Two`, `PappusCheck99Three`, `PappusLift99`, `PappusData99Gf3`, `PappusCheck99Gf3`, `PappusLift99Three`, `Upper5411`.

### Abgleich mit dem Hinweis

Der Hinweis aus der Machbarkeit nennt 31 Dateien mit 13 469 Zeilen. Das Programm liefert dieselben Zahlen. Keiner der 31 Dateinamen lag vorher unter `lean/YangBounds/`; sonst hätte das Programm die Datei des Hauptbaums genommen und `from erkundung` wäre kleiner.

Das Abhängigkeitsprogramm (Abschnitt 6) zeigt bei einem lokalen Lauf: 30 der 31 Dateien enthalten eine Deklaration, die der Satz über Konstanten erreicht. Die Ausnahme ist `SmallRanks.lean` (98 Zeilen). Sie liegt nur über Importe im Abschluss: `SmallRanksNine.lean` importiert sie, benutzt aber keine ihrer Deklarationen in dem Teil, den der Satz erreicht. Sie ist trotzdem portiert, weil der Bau von `SmallRanksNine.lean` sie braucht und nichts gekürzt oder überarbeitet wird.

## 3. Portierung (Schritt 3)

Die 31 Dateien liegen zeichengleich unter `lean/YangBounds/`, mit dem Dateinamen der Quelle. Keine Datei wurde gekürzt, umbenannt oder überarbeitet. Keine Datei gleichen Namens lag dort schon. Alle übrigen Dateien unter `lean/` sind unverändert. Der neue Schritt „The 31 files of stage 18 are identical to their sources under erkundung/ (S18-01)“ in `lean-project.yml` vergleicht jedes Paar mit `cmp` und SHA-256 und verlangt genau 31 Paare. Der Bau verlangte keine Änderung.

In den 31 Dateien steht außerhalb von Kommentaren kein `sorry`, kein `native_decide` und keine `axiom`-Deklaration. Jede beginnt mit `module`. Die längste ist `RigidQuarticG.lean` mit 1140 Zeilen. `RankNineAllO.lean` endet mit drei Zeilen `#print axioms`; sie sind unverändert übernommen und erzeugen beim Bau nur Info-Meldungen.

`RankNineAllO.lean` deklariert `MatMulRank.rank_three_two_nine_eq_all` und importiert `MatMulRank.Solution`. Den Namen deklariert sonst keine Datei unter `lean/`. Die Hauptprüfdatei, die jedes Modul unter `lean/YangBounds/` importiert, baut deshalb ohne Namenskollision.

## 4. Neue und geänderte Dateien

Neu:

- `lean/YangBounds/*.lean`: die 31 Dateien aus Abschnitt 2
- `lean/MatMulRank/ChallengeRankNine.lean` (95 Zeilen, 4016 Bytes, SHA-256 `138f0a641819f5a5d28b9e368e58586fff84a1773bf8c5bd49d6c905f8c8ca63`)
- `lean/MatMulRank/SolutionRankNine.lean` (51 Zeilen, SHA-256 `1ab8e8512924495e0b618e5f3164d3b1d22c4aa978ff20bd112fe5749d047fc6`)
- `lean/comparatorRankNine.json` (SHA-256 `720e34dee60ff19db608817dbe4cda51c96ffe73ca411f123e4c9de896ebb664`)
- `lean/palomarRankNine/formalization.yaml` (Entwurf, SHA-256 `a2cfb6d1ad219f3d6b852c359e3297d8e397f0e728ba1b73edf734ba5f00e38c`)
- `.github/scripts/s18_probe.lean.txt` (SHA-256 `b927948cb001029ffca86db04fa6b66a9b351d84845e22d38100d9e1f3886129`)
- `.github/scripts/s18_dependencies.lean.txt` (SHA-256 `fa9441700fb774654d1de9f8c2f7e0a2bebeceb12ea0aee91088dabcfd624556`)
- `lean/prosa/s18_01_portierung.md` (dieser Bericht)

Geändert:

- `.github/workflows/lean-project.yml`, `.github/workflows/zweitlauf.yml`, `.github/workflows/zweitlauf-b016.yml`, `.github/workflows/comparator.yml`
- `.github/scripts/lean_report.py`

Nicht geändert: alles unter `erkundung/`, `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `LOG.md`, alle übrigen Dateien unter `lean/`, die übrigen Workflows. `lean/palomarRankNine/OVERVIEW.md` ist nicht angelegt; sie gehört nicht zu diesem Auftrag.

### Aussagen-Datei

`ChallengeRankNine.lean` folgt `ChallengePlusOne.lean`:

- Kopf bis `@[expose] public section` gleich dem Kopf von `MatMulRank/Definitions.lean`, also nur die vier Mathlib-Importe; nur Lean-Kern und Mathlib.
- Der Block der gemeinsamen Definitionen (`-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`) zeichengleich aus `ChallengePlusOne.lean`; er ist gleich dem Block von `Definitions.lean`.
- Moduldokumentation nach dem Muster der Stufe 17 („The notion“, „The claim“, „Limitations of the statement“), angepasst auf den einen Satz.
- Der Satz:

```lean
theorem rank_three_two_nine_eq_45_all (K : Type u) [Field K] :
    tensorRank K 3 2 9 = 45 := by
  sorry
```

Name nach dem Vorschlag des Auftrags. Er unterscheidet sich von `MatMulRank.rank_three_two_nine_eq_all` aus `RankNineAllO.lean`. Es gibt keine Hypothese und keine Instanz außer `[Field K]`.

Ein Hinweis zum Namen: `erkundung/steigung-150-31/lean/paket-8/Challenge329.lean` deklariert einen Satz `MatMulRank.rank_three_two_nine_eq_45`, dort mit der Hypothese `(2 : K) ≠ 0`. Er liegt nicht unter `lean/` und wird nicht gebaut. Der neue Name hat das Suffix `_all` und kollidiert nicht.

### Lösungsdatei

`SolutionRankNine.lean` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` (für die Brücke `MatMulRank.tensorRank_eq_yangBounds`), `YangBounds.Upper3x2x9` und `YangBounds.RankNineAllO`. Der Beweis ist der Beweis von `MatMulRank.rank_three_two_nine_eq_all` aus `RankNineAllO.lean`, zeichengleich, unter dem Namen der Aussagen-Datei:

```lean
  rw [tensorRank_eq_yangBounds]
  exact le_antisymm (YangBounds.Upper3x2x9.rank_three_two_nine_le_45 K)
    (YangBounds.rank_3_2_9_all K)
```

Die Moduldokumentation nennt beide Sätze und die Fallunterscheidung nach `(2 : K) = 0` in `YangBounds.rank_3_2_9_all`. Die Datei importiert weder `MatMulRank.ChallengeRankNine` noch eine andere Aussagen- oder Lösungsdatei, außer `MatMulRank.Solution` wie in den Stufen 14 bis 17.

### Comparator-Konfiguration

`lean/comparatorRankNine.json` nennt `MatMulRank.ChallengeRankNine` und `MatMulRank.SolutionRankNine`, in `theorem_names` den Namen `MatMulRank.rank_three_two_nine_eq_45_all` und die drei Standard-Axiome. Sie folgt `comparatorPlusOne.json`.

### `formalization.yaml`

Der Entwurf folgt der ersten Fassung von `lean/palomarPlusOne/formalization.yaml` (S17-01). `project.description` ist ein Platzhalter; er nennt den Satz der Aussagen-Datei und sagt, dass der Text vom Begleitchat nach dem Schlusslauf kommt. Offene Angaben sind mit „TO BE COMPLETED“ markiert: Titel, Quellen und Beiträge, Stand der Literatur, weitere Einträge, Läufe, Aussagen-Abgleich, Prüfprogramme nach 5.2, Literaturwache und Red-Team. Ausgefüllt sind Autoren und Betreuer, Lizenz und Klassifikation wie im Vorbild. Unter `sources` stehen Yang (arXiv:2609.14393, 44 ≤ R) und Hopcroft–Kerr 1971 als Herkunft der Konstruktion hinter der Obergrenze. Unter `related_formalizations` stehen der Eintrag zu ⟨4,2,4⟩ (`PALOMAR-2026-11-26-000064`, Brücke) und der Eintrag der Stufe 16 (`PALOMAR-2026-12-16-000056`, gemeinsame Bibliothek), dazu ein offener Eintrag. Eingereicht wird nichts.

## 5. Verfahren nach 5.2 (Schritt 5)

Ich habe kein Prüfprogramm geschrieben. Befund:

**Die Zerlegung hinter `Upper3x2x9.lean`.** `YangBounds.Upper3x2x9.algorithm` ist der Spaltenanschluss (`BilinearAlgorithm.appendColumns`) zweier Verfahren:

1. `Upper3x2x6.algorithm`, das Verfahren der Länge 30 für ⟨3,2,6⟩ aus `verfahren/3x2x6-r30-hk71.json` (SHA-256 `6c8fb92da3a05092040def6619c09798ee3352b65b6b869c1efe37622dd7ba16`, nach dem Kopf von `Upper3x2x6.lean` mechanisch aus dieser Datei erzeugt);
2. `algorithmThree`, ein Verfahren der Länge 15 für ⟨3,2,3⟩: die ersten 15 Produkte desselben Verfahrens, eingeschränkt auf die ersten drei Spalten von `B` und `C`. Seine Tensoridentität (`tensor_identity_three`) prüft der Lean-Kern mit `decide +kernel` über ℤ.

Zusammen sind das 45 Produkte, mit Koeffizienten in {−1, 0, 1} über ℤ und damit über jedem Körper.

**Belege für zwei Prüfprogramme bei der Zerlegung der Länge 30:**

- `pruefvermerke/README.md`, Zeile 80: „Rang von ⟨3,2,6⟩ ist höchstens 30, über ℤ (also über jedem Körper) | geprüft | `verfahren/3x2x6-r30-hk71.json`, A-10, beide Prüfprogramme ANGENOMMEN (Runde 3 der Stufe 0)“.
- `pruefer/abgleich/ergebnis.md`, Fall 1: `verfahren/3x2x6-r30-hk71.json`, Python `ANGENOMMEN 0`, Rust `ANGENOMMEN 0`; Fall 61: eine gestörte Kopie wird von beiden abgelehnt.
- `pruefer/python/README.md` (Test `TestProjectSchemes`) und `pruefer/rust/README.md` (Test `verfahren_files_of_the_project_accepted`, Beispielaufruf mit Ausgabe `ANGENOMMEN 3x2x6-r30-hk71 3x2x6 rank=30 ring=Z`).

Dazu kommt Lean (`Upper3x2x6.tensor_identity`, `decide +kernel`).

**Für die Zerlegung der Länge 45 selbst** fand ich keinen Beleg eines Prüfprogramms außer Lean:

- Unter `verfahren/` gibt es keine Datei für ⟨3,2,9⟩ und keine für ⟨3,2,3⟩.
- `pruefvermerke/`, `behauptungen/` und `pruefer/` nennen weder `3x2x9`, `3x2x3` noch `Upper3x2x9`.
- Die beiden Prüfprogramme der Stufe 0 prüfen die Summe aller 30 Produkte. Dass die ersten 15 Produkte für sich ein Verfahren für die ersten drei Spalten sind, steht in `notes` der JSON-Datei („Produkte 1 bis 15 rechnen die Spalten 0 bis 2 von C“). Geprüft hat diese Teilaussage nach meinem Befund nur der Lean-Kern (`tensor_identity_three`).

**Ergebnis:** Für die Zerlegung der Länge 30 sind zwei Prüfprogramme nach 5.2 gelaufen, dazu Lean. Für die Zerlegung der Länge 45, die `Upper3x2x9.lean` benutzt, ist Lean das einzige Prüfprogramm; es **fehlt** ein zweites nach 5.2. Ob dafür die Prüfung der Länge 30 ausreicht oder eine frische Sitzung ein Prüfprogramm für die 45 Produkte (oder den Block der Länge 15) schreibt, entscheiden der Begleitchat und Justus. Die Lean-Datei `Upper3x2x9.lean` liegt seit Stufe 16 auf `main` und ist hier nicht geändert.

## 6. Palomar-Regeln und Prüfungen im Workflow (Schritte 6 und 7)

**Palomar-Regeln.** Der Schritt „Palomar rules for every .lean file of the repository (S16-01)“ (`lean_report.py palomar-rules`) läuft unverändert. Er prüft jede `.lean`-Datei des Repos auf `module`-Kopf und höchstens 10 000 physische Zeilen, und unter `lean/` auf `native_decide` und `axiom`-Deklarationen außerhalb von Kommentaren. Lokal: `PALOMAR-RULES|OK|623 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`. Die Axiome des Satzes stehen in Abschnitt 7.

**In `lean-project.yml`:**

- **Kopf und Block der Aussagen-Datei:** neuer Schritt „Shared definitions and imports of the stage 18 statement file (S18-01)“, wie der der Stufe 17: Block und Kopf gleich denen von `Definitions.lean`, höchstens 300 Zeilen und 32 KiB.
- **Vergleich der 31 portierten Dateien** mit ihren Quellen (Abschnitt 3).
- **Bau ohne `sorry` außerhalb der Aussagen-Dateien:** `sorry-strict` wie bisher; `ChallengeRankNine.lean` steht neu in `CHALLENGE_FILES`.
- **Axiom-Bericht des Satzes:** eigener Schritt mit eigener Datei (`gen-check . … s18`), die nur `MatMulRank.Definitions` und `MatMulRank.SolutionRankNine` importiert; `axiom-report-s18` scheitert, wenn der Satz nicht nur Standard-Axiome hat. In `lean_report.py` ist das dieselbe Funktion wie für die Stufen 16 und 17, mit der Stufe als Parameter. Der Hauptbericht führt zusätzlich sechs Sätze als Zwischenaussagen ohne eigenen Status: `Upper3x2x9.rank_three_two_nine_le_45`, `rank_3_2_9` (nur unter 2 ≠ 0), `rank_3_2_9_of_noCaseA` (nur unter `NoCaseA (RatFunc K)`), `noCaseA_charTwo`, `rank_3_2_9_all` und `MatMulRank.rank_three_two_nine_eq_all`.
- **Import-Sperre:** `EXCLUSIVE_IMPORTS` verbietet `MatMulRank.SolutionRankNine` zusammen mit `MatMulRank.ChallengeRankNine`, mit den Lösungsdateien der Stufen 16 und 17 (`SolutionPappus`, `SolutionPlusOne`), mit `ChallengePlusOne` und mit jeder anderen Aussagen- oder Lösungsdatei der Liste der Stufe 16. Neu sind auch die Paare `SolutionPappus`/`ChallengeRankNine` und `SolutionPlusOne`/`ChallengeRankNine`. Ausgenommen sind wie bisher nur `MatMulRank.Definitions`, `MatMulRank.Solution` und `MatMulRank.YangPlusOneBundle`. Der bestehende Schritt prüft die Hauptprüfdatei, alle `.lean.txt`-Programme und alle Lean-Dateien unter `lean/`; zusätzlich gilt: Die Hauptprüfdatei importiert `MatMulRank.SolutionRankNine` nicht.
- **Probe:** `.github/scripts/s18_probe.lean.txt`, siehe Abschnitt 9.

**In `comparator.yml`** ist das Paar `ranknine:comparatorRankNine.json` ein vierter Eintrag der Matrix („stage 18 pair“), mit denselben Schritten wie alle Paare: Lauf A mit NanoDa, Lauf B, con-ron, die Gegenprobe ohne `Classical.choice` und die Prüfung, dass der Satzname unter den Exportzielen von Lauf A steht. Die Konfiguration steht in den `pull_request`-Pfaden.

**In `zweitlauf.yml`** kommen drei Schritte dazu, nach dem Muster der Stufe 17: `#print axioms` des Satzes und der sechs Zwischenaussagen in einer eigenen Datei, die nur `MatMulRank.SolutionRankNine` importiert; `leanchecker --fresh` auf `MatMulRank.SolutionRankNine`; das Abhängigkeitsprogramm `s18_dependencies.lean.txt`, mit Ausgabe als Artefakt `s18-dependencies`. `leanchecker` über alle Projektmodule erfasst die 31 portierten Module von selbst.

**Erzeugerdatei der Abhängigkeitsliste.** `.github/scripts/s18_dependencies.lean.txt` ist das Programm der Stufe 17 mit neuem Import (`MatMulRank.SolutionRankNine`), der einen Startkonstante `MatMulRank.rank_three_two_nine_eq_45_all` und angepasstem Kopfkommentar. Hülle und Zählung sind gleich. Die Liste `lean/prosa/s18_abhaengigkeiten.md` entsteht erst im Schlusslauf. Lokal lief das Programm in 10 s durch, mit `DEPS-ALL-END`: 2492 Projektkonstanten erreicht, davon 2052 Sätze; 92 von 130 geladenen Projektmodulen erreicht.

## 7. Läufe in Actions

Maßgeblich sind die Läufe zum Kopf `f6c95e1` des Pull Requests 1751 (Basis `stufe18` bei `38f765f`). Lean build und Comparator prüften den Merge-Commit des Pull Requests, `fac2fea`. Der Second run prüft den Kopf `f6c95e1` selbst.

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build | 50679020972 | 156380146626 | Erfolg |
| Comparator, Gruppe „stage 18 pair“ | 50679020999 | 156380147099 | Erfolg |
| Comparator, Gruppe „stage 17 pair“ | 50679020999 | 156380147077 | Erfolg |
| Comparator, Gruppe „stage 16 pair“ | 50679020999 | 156380146853 | Erfolg |
| Comparator, Gruppe „earlier pairs“ | 50679020999 | 156380147024 | Erfolg |
| Second run B-016 | 50679020935 | 156380146552 | Erfolg |
| Second run | 50679020968 | 156380146650 | Erfolg |

**Lean build (Job 156380146626, 20:58 bis 21:13 UTC, `commit: fac2fea2ba54512d75ba03f4b7ed8868fc928d30`).**

- Aussagen-Datei: `S18-STATEMENT|MatMulRank/ChallengeRankNine.lean|lines=95|bytes=4016|sorry tokens=2`. Block und Kopf sind gleich denen aus `Definitions.lean`. Die Zahl 2 zählt Zeilen mit dem Wort `sorry`: den Beweis und eine Zeile der Moduldokumentation.
- Palomar-Regeln: `PALOMAR-RULES|OK|623 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`.
- Vergleich der Portierung: 31 Zeilen `PORT-COMPARE-S18 … IDENTICAL`, `compared 31 files`, keine Abweichung. Die Vergleiche der Stufen 13 bis 17 (19, 13, 6, 42 und 62 Dateien) sind unverändert ohne Abweichung.
- Bau: `Build completed successfully (18837 jobs)`.
- `sorry`: `SORRY-STRICT|OK|0 occurrence(s) outside the statement files`. Die 25 beabsichtigten `sorry` liegen in den elf Aussagen-Dateien, eines davon in `ChallengeRankNine.lean`.
- Hauptbericht: `TOTAL: STANDARD=211`. Das sind 205 wie in Stufe 17 und die sechs Zwischenaussagen aus Abschnitt 6, alle `STANDARD`.
- `IMPORT-GUARD-RESULT|OK`. Die getrennten Prüfungen der Stufen 15 bis 17 sind unverändert: `S15-TOTAL: STANDARD=4`, `S16-TOTAL: STANDARD=9`, `S17-TOTAL: STANDARD=5`. Ihre Proben sind `OK`.

**Comparator, Paar der Stufe 18 (Job 156380147099, 20:58 bis 21:16 UTC, `CHECKED COMMIT: fac2fea2ba54512d75ba03f4b7ed8868fc928d30`).**

- Lauf A mit NanoDa: Exit 0, „Your solution is okay!“, 12 min 16 s einschließlich Bau.
- `COMPARATOR-TARGET|ranknine|MatMulRank.rank_three_two_nine_eq_45_all|EXPORTED`.
- Export von Aussage und Lösung mit Exit 0. SHA-256 der Exporte: `4d0bc61b…7269c2` (7 621 207 Bytes) und `c9bd37a5…ed1eab0` (374 144 827 Bytes).
- Lauf B: Exit 0, 2 min 23 s. `con-ron`: Exit 0, 1 min 11 s.
- Kontrolllauf ohne `Classical.choice`: Exit 1, wie erwartet.
- Ergebnis: `COMPARATOR-SUMMARY|ranknine|MatMulRank.ChallengeRankNine|MatMulRank.SolutionRankNine|OK`.

**Comparator, übrige Gruppen.** Die acht früheren Paare (Job 156380147024), das Paar der Stufe 16 (Job 156380146853) und das Paar der Stufe 17 (Job 156380147077) laufen unverändert durch, je mit `COMPARATOR-SUMMARY … OK`.

**Second run (Job 156380146650, 20:58 bis 23:06 UTC, `CHECKED COMMIT: f6c95e1bd334e41434ad4465030bfd8396ddf0ee`).**

- Frischer Bau: `Build completed successfully (18837 jobs)`, 267 Quelldateien unter `lean/YangBounds/`.
- `leanchecker` über alle Projektmodule: `L4C-SUMMARY|checked=293|ok=293|failed=0`. Darunter sind die 31 portierten Module, `MatMulRank.ChallengeRankNine` und `MatMulRank.SolutionRankNine`.
- `leanchecker --fresh` auf `MatMulRank.SolutionRankNine`: `L4C-FRESH|MatMulRank.SolutionRankNine|exit=0`, 24 min 31 s (Schrittgrenze 30 min). Die zehn früheren frischen Prüfungen enden ebenfalls mit Exit 0. Die Schritte haben `continue-on-error`; die Exit-Codes habe ich deshalb im Log nachgelesen.
- `#print axioms` in der eigenen Datei, die nur `MatMulRank.SolutionRankNine` importiert: der Satz und die sechs Zwischenaussagen je `S18-SECOND-RUN-AXIOMS … STANDARD`. Die Zeilen der Stufe 17 sind unverändert `STANDARD`.
- Abhängigkeitsprogramm: `DEPS-ALL-END`, Artefakt `s18-dependencies`. `DEPS-CLOSURE|MatMulRank.rank_three_two_nine_eq_45_all|project constants reached=2492|theorems among them=2052`, `DEPS-MODULES|…|project modules loaded=130|reached=92|not reached=38`, wie lokal.
- Gesamtdauer des Jobs 128 Minuten, unter dem neuen Zeitlimit von 210 Minuten.

**Erster Satz Läufe auf `6427320` (Merge-Commit `b08dc1f`).** Lean build (Lauf 50662488349, Job 156328170503), Comparator (Lauf 50662487838, alle vier Gruppen) und Second run B-016 (Lauf 50662487809) waren erfolgreich, mit denselben Kennzeilen wie oben. Der Second run (Lauf 50662487900, Job 156328169257) wurde nach 150 Minuten am Zeitlimit des Jobs abgebrochen (`cancelled`). Bis dahin waren alle Schritte grün, darunter der frische Bau, `leanchecker` über alle Projektmodule (`L4C-SUMMARY|checked=293|ok=293|failed=0`), die Axiome des Satzes und der sechs Zwischenaussagen (je `S18-SECOND-RUN-AXIOMS … STANDARD`), das Abhängigkeitsprogramm der Stufe 18 und `leanchecker --fresh` auf den zehn bisherigen Lösungsmodulen. Abgebrochen wurde der neue Schritt `leanchecker --fresh` auf `MatMulRank.SolutionRankNine`, nach 13 Minuten. Daraufhin habe ich das Zeitlimit des Jobs in `zweitlauf.yml` von 150 auf 210 Minuten gesetzt (Commit `f6c95e1`, Abschnitt 8).

## 8. Abweichungen und Auslegungen

Eine Abweichung nach dem Protokoll liegt nicht vor. Alle 31 Dateien sind zeichengleich, und der Bau verlangte keine Änderung.

Auslegungen und Änderungen, die der Begleitchat prüfen sollte:

1. **Quelle über die Bauliste.** Das Programm nimmt jede Datei über ihren eindeutigen Eintrag in `paket-a9-module.txt`. Gleichnamige Dateien anderswo unter `erkundung/` gibt es für die 31 Dateien nicht (`NAMESAKES … 0 identical, 0 different`).
2. **`SmallRanks.lean` nur über Importe im Abschluss** (Abschnitt 2). Portiert, weil der Bau sie braucht.
3. **Aussagen-Datei.** Moduldokumentation neu nach dem Muster der Stufe 17. Kopf und Block zeichengleich.
4. **Lösungsdatei.** Der Beweis ist zeichengleich der von `rank_three_two_nine_eq_all`, unter neuem Namen. Die Moduldokumentation ist neu. Die drei `#print axioms`-Zeilen von `RankNineAllO.lean` stehen dort weiter (die Datei ist zeichengleich portiert); die Lösungsdatei hat keine.
5. **Import-Sperre.** Wie in Stufe 17: ausgenommen sind `MatMulRank.Definitions`, `MatMulRank.Solution` und `MatMulRank.YangPlusOneBundle`. `YangBounds.RankNineAllO` importiert `MatMulRank.Solution`; das ist dieselbe Ausnahme.
6. **Zeitlimit des Second run.** Von 150 auf 210 Minuten (Abschnitt 7). Das betrifft nur den Workflow, keine Lean-Datei. Der Schritt `leanchecker --fresh` auf `SolutionRankNine` hat wie die übrigen seine eigene Grenze von 30 Minuten.
7. **Probe.** Sie deklariert wie in Stufe 17 eine Instanz `Fact (Nat.Prime 5)` und dazu im eigenen Namensraum `S18Probe` zwei Hilfssätze (Abschnitt 9). Beide stehen nur in der Probe, nicht unter `lean/`.
8. **Zweig.** Der Sitzungszweig `claude/confident-galileo-3ewtur` lag bei Beginn auf `38f765f`, dem Stand von `stufe18`. Ich habe ihn als eigenen Zweig aus `stufe18` benutzt.

## 9. Probe über kleine Körper

`.github/scripts/s18_probe.lean.txt` importiert `MatMulRank.SolutionRankNine`, `Mathlib.Algebra.Field.ZMod` und `Mathlib.Tactic.NormNum.Prime`. Für jeden Körper hält sie zuerst fest, ob 2 = 0 ist; der Beweis unterscheidet innen nach diesem Fall:

| Körper | 2 = 0 |
|---|---|
| `ZMod 2` | ja (`rfl`) |
| `ZMod 3` | nein (`decide`) |
| `ZMod 5` | nein (`decide`) |

Dann wendet sie den Satz auf alle drei Körper an: `tensorRank (ZMod p) 3 2 9 = 45` für p = 2, 3, 5. Dazu zwei Folgerungen aus der Definition von `tensorRank` als Infimum, als Hilfssätze für jeden Körper und angewandt auf die drei Körper:

- `S18Probe.exists_45`: Es gibt ein bilineares Verfahren der Länge 45 (`Nonempty (BilinearAlgorithm K 3 2 9 45)`);
- `S18Probe.not_exists_44`: Es gibt keines der Länge 44.

Am Ende stehen `#check` des Satzes und `#print axioms` des Satzes und der beiden Hilfssätze.

In Actions (Lauf 50679020972, Job 156380146626, Schritt „Probe of the stage 18 theorem over ZMod 2, ZMod 3 and ZMod 5 (S18-01)“):

```text
program: .github/scripts/s18_probe.lean.txt sha256 b927948cb001029ffca86db04fa6b66a9b351d84845e22d38100d9e1f3886129
IMPORT-GUARD|../.github/scripts/s18_probe.lean.txt|OK
rank_three_two_nine_eq_45_all : ∀ (K : Type u_1) [inst : Field K], tensorRank K 3 2 9 = 45
'MatMulRank.rank_three_two_nine_eq_45_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'S18Probe.exists_45' depends on axioms: [propext, Classical.choice, Quot.sound]
'S18Probe.not_exists_44' depends on axioms: [propext, Classical.choice, Quot.sound]
PROBE18-EXIT|0
PROBE18-AXIOMS|MatMulRank.rank_three_two_nine_eq_45_all|STANDARD
PROBE18-RESULT|OK
```

Keine Zeile mit `error`, `warning` oder `sorry`.

## 10. Axiom-Bericht des Satzes

Aus der eigenen Datei, die nur `MatMulRank.Definitions` und `MatMulRank.SolutionRankNine` importiert (Lean build, Job 156380146626):

| Satz | Axiome |
|---|---|
| `MatMulRank.rank_three_two_nine_eq_45_all` | `STANDARD`: `Classical.choice, Quot.sound, propext` |

Ergebnis: `S18-TOTAL: STANDARD=1`. Die sechs Zwischenaussagen (Abschnitt 6) sind im Hauptbericht je `STANDARD`. Kein `sorryAx`, kein `Lean.ofReduceBool`, kein eigenes Axiom.

## 11. Lokale Läufe

Lean 4.36.0 kam als Release-Archiv von GitHub, Mathlib über `lake exe cache get` (`cache.mathlib.org`), wie in `lake-manifest.json` festgelegt. Gebaut wurde in einer Kopie von `lean/`, ohne Rückwirkung auf das Repo:

- `lake build`: Erfolg, 18 837 Jobs, 10 min 49 s
- `sorry-strict`: OK
- Hauptprüfung: Exit 0, `TOTAL: STANDARD=211`, keine Namenskollision der 31 neuen Module mit dem übrigen Baum
- getrennte Prüfung der Stufe 18: `S18-TOTAL: STANDARD=1`
- Probe: Exit 0, keine Zeile mit `error`, `warning` oder `sorry`
- Abhängigkeitsprogramm: Exit 0, `DEPS-ALL-END`, 10 s

Maßgeblich sind die Läufe in Actions (Abschnitt 7).

## 12. Verbrauch

Eine Claude-Code-Sitzung, diese. Keine Subagenten, keine Fremdmodell-Anfragen. Kein lokaler Rechenblock dauerte länger als 30 Minuten.
