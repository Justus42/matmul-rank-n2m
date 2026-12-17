# S17-01: Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration

Bericht zum Auftrag `erkundung/stufe17/s17-01-auftrag-portierung.md` (Stufe 17, Protokoll 0.21). Kein Status. Den Status setzt Justus.

Ausgangsstand: Sammelzweig `stufe17` bei `485181f`. Eigener Zweig `s17-01-portierung` aus `stufe17`, Pull Request 1438 an `stufe17`. Die Auftragsdatei liegt auf `main` (Merge von #1437, `8cf7d60`), nicht auf `stufe17`. Ich habe sie dort gelesen und auf `stufe17` nichts davon übernommen.

Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufen 16 und 17; Abschnitt 4 mit „Rollen in Stufe 16“ und „Rollen in Stufe 17“; Abschnitt 5), `STATUS.md` und der Eintrag zum Start der Stufe 17 in `LOG.md` (beide auf `main`), `erkundung/stufe17-vorbereitung/bericht-aufraeumrunde.md` (Anfang), das Paket `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` mit Bauliste, die Vorbilder der Stufe 16 aus dem Auftrag und `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md` (nur für die Quellen im Entwurf von `formalization.yaml`). `erkundung/palomar-formalien.md` habe ich nicht eigens gelesen. Die Palomar-Regeln aus Schritt 5 prüft der Schritt der Stufe 16 unverändert. Keine Subagenten, keine Fremdmodell-Anfragen.

## 1. Workflows (Schritt 1)

`stufe17` steht jetzt in den Push-Zweigen von `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml` und `comparator.yml`. Die `pull_request`-Auslöser haben keinen Zweigfilter. Alle vier Workflows liefen deshalb schon beim Pull Request an `stufe17` an (Abschnitt 7). Ein vorgezogener eigener Pull Request war nicht nötig.

## 2. Importabschluss (Schritt 2)

### Wurzeln

Die Lösungsdatei `lean/MatMulRank/SolutionPlusOne.lean` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und sieben `YangBounds`-Module: `Gleich444`, `RectEnd`, `N4Small`, `C425End`, `PlusOneEnd`, `ThreeThreeDichotomy` und `Upper4x2x5`. Das sind genau die Importe von `PlusOneFamilySolution.lean` aus dem Paket. Das Programm liest die Wurzeln aus der Lösungsdatei selbst, also alle `import YangBounds.*`-Zeilen. `YangBounds.Gleich444` und die beiden `MatMulRank`-Module liegen schon unter `lean/`.

### Programm

Quelle ist allein das Paketverzeichnis aus Protokoll 0.21, Stufe 17, „Ausgangslage“. Unter `erkundung/` gibt es zu den Paketdateien gleichnamige Dateien mit anderem Inhalt in den Quellpaketen (`paket-n4`, `paket-stapleton` und andere). Das Programm zählt sie, benutzt sie aber nie. Anders als das Programm der Stufe 16 sucht es deshalb nicht über ganz `erkundung/`. Es gibt keine F108-Prüfung, dafür einen Abgleich mit der Bauliste.

Aufruf aus dem Wurzelverzeichnis des Repos auf `stufe17` bei `485181f` (vor der Portierung), mit der neuen Lösungsdatei als Argument:

```sh
python3 importabschluss.py lean/MatMulRank/SolutionPlusOne.lean \
  erkundung/stufe17-vorbereitung/lean/paket-plus-eins \
  erkundung/stufe17-vorbereitung/lean/paket-plus-eins-module.txt
```

```python
#!/usr/bin/env python3
"""S17-01: transitive import closure of the stage-17 solution file over erkundung/.

Usage (from the repository root):
    python3 importabschluss.py SOLUTION_FILE PACKAGE_DIR [BUILD_LIST]

SOLUTION_FILE is the solution file (lean/MatMulRank/SolutionPlusOne.lean). Its
`import YangBounds.*` lines are the roots. PACKAGE_DIR is the package directory under
erkundung/ that the stage ports (protocol 0.21, stage 17, "Ausgangslage").

The program follows the `import YangBounds.*` lines (also `public import`, `meta import`)
transitively.

* A module YangBounds.X whose file lean/YangBounds/X.lean exists is already in the main tree.
  Its imports are followed from that file; it is not listed.
* Otherwise the source is PACKAGE_DIR/X.lean. If it is missing, that is an error. Files of the
  same name elsewhere under erkundung/ are counted (same content / different content) and
  reported, but never used.
* `import MatMulRank.*` lines are followed in lean/MatMulRank/ (they must exist there).
* Mathlib, Lean, Std and other imports end the search.

Output: one line per listed file in a valid build order (dependencies first), with path,
SHA-256 and line count; then the main-tree modules reached, a comparison with BUILD_LIST (if
given; lines with a path, comments and blank lines ignored) and a summary. Exit code 1 on any
error.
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


def main(solution: str, package: str, build_list: str | None) -> int:
    errors = []
    pkg = (ROOT / package).resolve()
    sol = (ROOT / solution).resolve()
    erk_index: dict[str, list[Path]] = {}
    for p in sorted(ERK.rglob("*.lean")):
        erk_index.setdefault(p.name, []).append(p)

    roots = [d for d in imports(sol) if d.split(".")[0] == "YangBounds"]
    resolved: dict[str, tuple[str, Path]] = {}   # module -> (kind, path)
    order: list[str] = []                         # post-order (dependencies first)
    state: dict[str, int] = {}                    # 1 = on stack, 2 = done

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
        src = pkg / (parts[-1] + ".lean")
        if len(parts) != 2 or not src.is_file():
            errors.append(f"{mod}: neither in lean/ nor in {pkg.relative_to(ROOT)}")
            return None
        return ("erkundung", src)

    def visit(mod: str):
        if state.get(mod) == 2:
            return
        if state.get(mod) == 1:
            errors.append(f"import cycle at {mod}")
            return
        r = resolve(mod)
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

    for r in roots:
        visit(r)

    listed = [m for m in order if resolved[m][0] == "erkundung"]
    print(f"ROOTS|{' '.join(roots)}")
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
            if q.resolve() != p.resolve():
                if sha256(q) == sha256(p):
                    same += 1
                else:
                    diff += 1
    print(f"NAMESAKES|elsewhere under erkundung/: {same} identical, {diff} different (not used)")
    if build_list:
        bl = []
        for line in (ROOT / build_list).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                bl.append((ERK / line).resolve())
        mine = [resolved[m][1].resolve() for m in listed]
        only_bl = [p.name for p in bl if p not in mine]
        only_me = [p.name for p in mine if p not in bl]
        print(f"BUILD-LIST|{len(bl)} entries|only in build list: {' '.join(only_bl) or '-'}"
              f"|only in closure: {' '.join(only_me) or '-'}")
    pkg_files = sorted(p.name for p in pkg.glob("*.lean"))
    not_needed = [n for n in pkg_files if n not in {resolved[m][1].name for m in listed}]
    print(f"PACKAGE|{len(pkg_files)} .lean files|not in closure: {' '.join(not_needed) or '-'}")
    print(f"CLOSURE|roots={len(roots)}|from erkundung={len(listed)}|already in lean/={len(main_tree)}"
          f"|lines={sum(lines(resolved[m][1]) for m in listed)}")
    for e in errors:
        print(f"ERROR|{e}")
    return 1 if errors else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main(a[0], a[1], a[2] if len(a) > 2 else None))
```

Ausgabe (Exit 0, kein `ERROR`):

```text
ROOTS|YangBounds.Gleich444 YangBounds.RectEnd YangBounds.N4Small YangBounds.C425End YangBounds.PlusOneEnd YangBounds.ThreeThreeDichotomy YangBounds.Upper4x2x5
NAMESAKES|elsewhere under erkundung/: 0 identical, 62 different (not used)
BUILD-LIST|63 entries|only in build list: PlusOneFamilySolution.lean|only in closure: -
PACKAGE|64 .lean files|not in closure: PlusOneFamilySolution.lean PlusOneFamilyStatements.lean
CLOSURE|roots=7|from erkundung=62|already in lean/=28|lines=22067
```

Die 28 Module des Hauptbaums im Abschluss (Zeile `MAIN-TREE`):
`YangBounds.Basic`, `YangBounds.Upper4x2x4`, `YangBounds.CeilBound`, `YangBounds.YangN3Teil1`, `YangBounds.YangN3Teil2`, `YangBounds.YangN3Teil3`, `YangBounds.YangN3`, `YangBounds.Upper3x2x6`, `YangBounds.YangN4Lemma13`, `YangBounds.YangN4Haupt`, `YangBounds.Statements`, `YangBounds.Lemma13Prime`, `YangBounds.SatzA444`, `YangBounds.SatzB444Poly`, `YangBounds.SatzB444`, `YangBounds.SatzB444Final`, `YangBounds.SatzE444`, `YangBounds.SatzE444Buendel`, `YangBounds.LemmaP444`, `YangBounds.SatzC444Kern`, `YangBounds.SatzC444Generisch`, `YangBounds.Endsatz444`, `YangBounds.Bruecke444`, `YangBounds.SatzF444`, `YangBounds.LemmaK444`, `YangBounds.LemmaZ444`, `YangBounds.Transponiert444`, `YangBounds.Gleich444`.


### Tabelle

Die Reihenfolge ist eine gültige Bau-Reihenfolge, Abhängigkeiten zuerst. Sie stimmt mit der Reihenfolge der Bauliste überein. Gezählt sind physische Zeilen.

| # | module | source under erkundung/ | SHA-256 | lines |
|---|---|---|---|---|
| 1 | `YangBounds.SquareEquality` | `stufe17-vorbereitung/lean/paket-plus-eins/SquareEquality.lean` | `68b171a7540024fb1d982ce7aa0bd96bfa51217f7c362b874a3a8a60ef189b1a` | 112 |
| 2 | `YangBounds.SquareSymm` | `stufe17-vorbereitung/lean/paket-plus-eins/SquareSymm.lean` | `4112804d1928d246604f2ced3e2b8a3b04bf2f41d75ca772f388a4e68476a9ad` | 170 |
| 3 | `YangBounds.SquareKern` | `stufe17-vorbereitung/lean/paket-plus-eins/SquareKern.lean` | `04a446bda7fd8c9336c36ce976d5be9ff6ef40b2475a1f114ffecb00fcdba453` | 410 |
| 4 | `YangBounds.SquareGeneric` | `stufe17-vorbereitung/lean/paket-plus-eins/SquareGeneric.lean` | `dd586740571e4194c7920e77a9c3866d8d0230414e32b5ef6e83944c9b41696b` | 581 |
| 5 | `YangBounds.RectKern` | `stufe17-vorbereitung/lean/paket-plus-eins/RectKern.lean` | `3a3b3bd3eceb3575d54e3a8a6f201a83f448f3e635871f5728c208ecd573aa49` | 187 |
| 6 | `YangBounds.RectEquality` | `stufe17-vorbereitung/lean/paket-plus-eins/RectEquality.lean` | `ae9ba2dd4d40a8f0ceadbf10403000fabb639578313829697b62a89e3798b991` | 128 |
| 7 | `YangBounds.RectChain` | `stufe17-vorbereitung/lean/paket-plus-eins/RectChain.lean` | `9ddc6114866674305e65f7238dcfa2e170d22466898b21172d255161154464c6` | 213 |
| 8 | `YangBounds.RectFamily` | `stufe17-vorbereitung/lean/paket-plus-eins/RectFamily.lean` | `4b98bcadf164cd37a946e6a052b3feae0804f1e69881886e6c0eefc73d190b64` | 330 |
| 9 | `YangBounds.RectGeneric` | `stufe17-vorbereitung/lean/paket-plus-eins/RectGeneric.lean` | `e3e61517af6330ffd6953fa3e22ac79fa5cc7a5969ec84777db2657c276969f6` | 316 |
| 10 | `YangBounds.SquareEnd` | `stufe17-vorbereitung/lean/paket-plus-eins/SquareEnd.lean` | `d80fa56cda9e19326638abd47978e310d4c415578a66532482696b7b3229d1a3` | 80 |
| 11 | `YangBounds.RectEnd` | `stufe17-vorbereitung/lean/paket-plus-eins/RectEnd.lean` | `aae3a9ca4d63853ef923d9ee4b1de63a571440312675ab042d2d1ff8735e34b6` | 106 |
| 12 | `YangBounds.N4Quadric` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Quadric.lean` | `a1f089d04e0fec22eef3385cdd620a55093b21fb728b4018f18f3ed7cf922da3` | 375 |
| 13 | `YangBounds.N4Barrier` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Barrier.lean` | `8fa252d78ddd00e93c3232caae4d9adcc92865428b32bc813b7cd60ce1ed7883` | 463 |
| 14 | `YangBounds.N4Basis` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Basis.lean` | `ca78270ef2a6823026b764fbaacf20e8254f330bdd4a5e81a282fbfded9e0d1e` | 381 |
| 15 | `YangBounds.N4Quotient` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Quotient.lean` | `5b12282fc2ac3360c1da32197c9e30fc997f632c55f26bb5b26691ea1ee42d59` | 537 |
| 16 | `YangBounds.N4Coupling` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Coupling.lean` | `4bde345f850b92fc7fa8a0c18baa2cf2c68dcbdbb1921e28a83cc660bf781b2b` | 347 |
| 17 | `YangBounds.N4Pencil` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Pencil.lean` | `1b4107bb1ba0f781253a10749b4104f8e5a7cda76094d7ccaf76b2d40740930e` | 304 |
| 18 | `YangBounds.N4Defect` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Defect.lean` | `945018425aa3c0df395e60ae0397625edbe96dc5eea830ffd4e0cecd4dea1b9f` | 463 |
| 19 | `YangBounds.N4Short` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Short.lean` | `9bd27815c12aa79d7bd4c4e02bb16be82df5caf9e81d1857aac9593edc4c992d` | 523 |
| 20 | `YangBounds.N4Relation` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Relation.lean` | `db5ee310368cb88fe4f7f63a96a239ae1f982da5504e7aaf44f55e390af527bc` | 538 |
| 21 | `YangBounds.N4Branch` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Branch.lean` | `ec0b9911ee4aaf63225b9503be57da03956f10ca709ecc6656f37111bd65a540` | 868 |
| 22 | `YangBounds.N4Large` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Large.lean` | `3f7343ec0509ddbc25e9a73c0cfa14f86a2337c2e369f237922da0000c351d42` | 254 |
| 23 | `YangBounds.N4Small` | `stufe17-vorbereitung/lean/paket-plus-eins/N4Small.lean` | `5eeb1c0ddedbdcd21bafef4c9f1eae80458dceffbd69031f67528830ff51ae80` | 266 |
| 24 | `YangBounds.E425Profile` | `stufe17-vorbereitung/lean/paket-plus-eins/E425Profile.lean` | `fd564557c28fdfd7d4701d8d835dc669586e740fde6d8991eb57c13c276f8c04` | 206 |
| 25 | `YangBounds.E425End` | `stufe17-vorbereitung/lean/paket-plus-eins/E425End.lean` | `7af2b8a973cdc8d47095aacb5c30678e94b76ba8fcf68f180f7f1e864b4f1032` | 249 |
| 26 | `YangBounds.T425Rebase` | `stufe17-vorbereitung/lean/paket-plus-eins/T425Rebase.lean` | `9b0018cad10f38987d929ce218088e61daf3f551a8011904ad26afd881fabff2` | 298 |
| 27 | `YangBounds.T425Transporter` | `stufe17-vorbereitung/lean/paket-plus-eins/T425Transporter.lean` | `29fda6b05e0463f98d014955fe1c902a466470574e5202592a58e55bee4ea27b` | 472 |
| 28 | `YangBounds.T425Transfer` | `stufe17-vorbereitung/lean/paket-plus-eins/T425Transfer.lean` | `b07834f60e9334c6f274763c1109e346606cc52292de6eeb7ce8c141f9e4d23a` | 257 |
| 29 | `YangBounds.T425Generic` | `stufe17-vorbereitung/lean/paket-plus-eins/T425Generic.lean` | `a96f89db79b216a401c0abbe82d703d5643bc3d0b361f4b9fad77e15deaca1f1` | 441 |
| 30 | `YangBounds.Bilinear425` | `stufe17-vorbereitung/lean/paket-plus-eins/Bilinear425.lean` | `b099d15f86e32187a18efe787ce49219bdb571e034910680359106d8fb7940f4` | 350 |
| 31 | `YangBounds.Z425` | `stufe17-vorbereitung/lean/paket-plus-eins/Z425.lean` | `b42901b58240621b600e9af341c71e2f52b8f7e7901d5a1c56026e61a8a4aadf` | 662 |
| 32 | `YangBounds.Z425Alg` | `stufe17-vorbereitung/lean/paket-plus-eins/Z425Alg.lean` | `999295e6efbabee2f64aafd19023d0c89900eb2131c1ceac1b6a652b68cb7f59` | 95 |
| 33 | `YangBounds.A425` | `stufe17-vorbereitung/lean/paket-plus-eins/A425.lean` | `20f32da483757969d7041185ad400d9fb5aac819014409c0c5ded4f3d67675fe` | 347 |
| 34 | `YangBounds.C425Koszul` | `stufe17-vorbereitung/lean/paket-plus-eins/C425Koszul.lean` | `7c7a476c0e7a64af2e59dbc3527d7ab082f6321901a9617288c72a51ebdad0a5` | 374 |
| 35 | `YangBounds.C425Satz` | `stufe17-vorbereitung/lean/paket-plus-eins/C425Satz.lean` | `0eb0b1c86b6ba004df91f5b010bd0dcc0393dffeb87734f68105a2dea9df3f7a` | 639 |
| 36 | `YangBounds.C425End` | `stufe17-vorbereitung/lean/paket-plus-eins/C425End.lean` | `26d02e38df16edf18752fd837ddff79a4f45e74f0b3c9ab32c1cdba5b7e41d16` | 41 |
| 37 | `YangBounds.PlusOneBudget` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneBudget.lean` | `1af03aec59dddd5aaf6d4d25f7acc23fc6e97ed048c887abe5335b6f811df8e8` | 245 |
| 38 | `YangBounds.PlusOneFrame` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneFrame.lean` | `8eb041b16d1d29edf5deb39bc6b6edc70cc9cbbe23e9fc5376d2f952d70bcd29` | 407 |
| 39 | `YangBounds.PlusOneDual` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneDual.lean` | `f1f8a8965093630fc46d867b61837a58d5707517ebea5acb96bade8a6c54fc19` | 494 |
| 40 | `YangBounds.PlusOneQuadric` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneQuadric.lean` | `3a3403029fa5bd188d9c7f8b3d848a2e45cf87a5b900ef80975d58e1d3898228` | 373 |
| 41 | `YangBounds.PlusOneNormal` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneNormal.lean` | `fba1c9e53efa2fe0b0d75269970338530725e1582d9f6bd919540209ed9a2205` | 120 |
| 42 | `YangBounds.PlusOneGeneric` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneGeneric.lean` | `84edcb2cedd964dc5dc28c44c9e8081fc44a08602d56c5e0ae8bb624f127f205` | 596 |
| 43 | `YangBounds.PlusOneBarrier` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneBarrier.lean` | `7b1c727b58de446ba794ec9f75b2f2b18fcb3b4bc191660971a96a3371b04590` | 506 |
| 44 | `YangBounds.PlusOneBasis` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneBasis.lean` | `f457baaef0a492f2a170479f86104c308a9f97a36372a2cb260f7aaded0282d8` | 162 |
| 45 | `YangBounds.PlusOneSlice` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneSlice.lean` | `7ea2559ff1d4eb78b612713334fc8d0b98747edd5e41da8424076d8c574cfb40` | 381 |
| 46 | `YangBounds.PlusOneExclusion` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneExclusion.lean` | `25548a00bad1f5404dd9d7868fc752180c9502b614da93370c5516afb1927d0c` | 211 |
| 47 | `YangBounds.PlusOneLast` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneLast.lean` | `aabdf5d247c252028720ad89a481396915c68a2c533a749a08b4b199b779a61d` | 559 |
| 48 | `YangBounds.PlusOneEnd` | `stufe17-vorbereitung/lean/paket-plus-eins/PlusOneEnd.lean` | `26cb3b0681ead2ca6a73e4c511a2d781308599e9ba1602bbc50e22382ea02ea0` | 146 |
| 49 | `YangBounds.ThreeThreeChain` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeChain.lean` | `c6f3ee95270b83250cf26a7bf132df6d07ddf220a438b0ef8b2545066b0c4517` | 526 |
| 50 | `YangBounds.ThreeThreeBalance` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeBalance.lean` | `ee8b3698b24f43e04025a87555467fadd3576789afd6a4cdc8845b1899158310` | 290 |
| 51 | `YangBounds.ThreeThreeHalf` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeHalf.lean` | `7aa4d90e6a79da88f0e1a5669a00502fe80bd02973ac25c3bbc32bce890d4b73` | 163 |
| 52 | `YangBounds.ThreeThreeClosure` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeClosure.lean` | `09a060ecc912863efcbed57c9abe02645c55e7f95ec6e9c9a193a5f4f1fc324f` | 654 |
| 53 | `YangBounds.ThreeThreeEquality` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeEquality.lean` | `77bb4c5a8adb46591f87cacd5e4ec88fb671d796cc9fee4b9febef18e1f1eba8` | 411 |
| 54 | `YangBounds.ThreeThreeLemmaA` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeLemmaA.lean` | `29bb05ec89bcc6e87bde4c683965de6a1c39853bf75b1fd357d3f44491aaa067` | 493 |
| 55 | `YangBounds.ThreeThreeLinkA` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeLinkA.lean` | `fc029df20f2e73c305cce7637ad4fa2023f6511d0a8ac7895350fdb444c30ade` | 231 |
| 56 | `YangBounds.ThreeThreeLinkB` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeLinkB.lean` | `4b607683f8aee88a8255cc588b359c04963fed6dd08aa996f306d387d6e2569d` | 117 |
| 57 | `YangBounds.ThreeThreeLemmaB` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeLemmaB.lean` | `4024f02e0794a4180074813b68c8351e2bfc44b091f6b75d98de1ede960d2035` | 587 |
| 58 | `YangBounds.ThreeThreeLinkC` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeLinkC.lean` | `fef62254a4115d2dbf43b028858d81553a1f5b905a0daccb47ceadddbdd69a00` | 476 |
| 59 | `YangBounds.ThreeThreeSmall` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeSmall.lean` | `d42bd22b385bd1b1ea24103276cf6fc2e39da8d8eae843dbfbc02e28e7a3e57b` | 270 |
| 60 | `YangBounds.ThreeThreeRowsOne` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeRowsOne.lean` | `c8204e922eb47edfea01b75890c38fbc9f155a426c81db8ccdf11e5750f25697` | 449 |
| 61 | `YangBounds.ThreeThreeDichotomy` | `stufe17-vorbereitung/lean/paket-plus-eins/ThreeThreeDichotomy.lean` | `a00643b641364f2e1d371155f6a255dbccf17b570efe4c135359693a0df09dea` | 554 |
| 62 | `YangBounds.Upper4x2x5` | `stufe17-vorbereitung/lean/paket-plus-eins/Upper4x2x5.lean` | `f2d16ab381d820fa7beacb4ffeb050b0b721c89b410058ed317cbeb1ac67e34c` | 263 |

### Abgleich mit dem Hinweis des Begleitchats

Der Hinweis nennt 64 Lean-Dateien einschließlich Aussagen- und Lösungsdatei des Pakets. Das Programm liefert 62. Es fehlen genau `PlusOneFamilyStatements.lean` und `PlusOneFamilySolution.lean`. Keine der beiden wird von der Lösungsdatei importiert. Portiert sind sie nicht, aus zwei Gründen:

- Beide deklarieren die fünf Namen `MatMulRank.yang_plus_one_all` usw. Unter `lean/YangBounds/` stünden sie neben `ChallengePlusOne` und `SolutionPlusOne` mit denselben Namen. Die Hauptprüfdatei importiert jedes Modul unter `lean/YangBounds/`.
- Die Aussagen-Datei enthält `sorry`. Die Bauliste schließt sie aus demselben Grund aus.

An ihre Stelle treten die neuen Dateien aus Schritt 4. Die Aussagen stehen wortgleich in `ChallengePlusOne.lean`, die Beweise zeichengleich in `SolutionPlusOne.lean` (Abschnitt 4).

Keiner der 62 Dateinamen lag vorher unter `lean/YangBounds/`. Das Programm hätte sonst die Datei des Hauptbaums genommen, und die Zeile `from erkundung` wäre kleiner. Das Abhängigkeitsprogramm (Abschnitt 6) zeigt bei einem lokalen Lauf: Jede der 62 Dateien enthält eine Deklaration, die mindestens einer der fünf Sätze über Konstanten erreicht. Keine Datei ist also nur über Importe im Abschluss.

## 3. Portierung (Schritt 3)

Die 62 Dateien liegen zeichengleich unter `lean/YangBounds/`, mit dem Dateinamen der Quelle. Keine Datei wurde gekürzt, umbenannt oder überarbeitet. Alle übrigen Dateien unter `lean/` sind unverändert. Der neue Schritt „The 62 files of stage 17 are identical to their sources under erkundung/ (S17-01)“ in `lean-project.yml` vergleicht jedes Paar mit `cmp` und SHA-256. Der Bau verlangte keine Änderung.

In den 62 Dateien steht außerhalb von Kommentaren kein `sorry`, kein `native_decide` und keine `axiom`-Deklaration. `decide +kernel` steht in einer Zeile, in `Upper4x2x5.lean`.

## 4. Neue und geänderte Dateien

Neu:

- `lean/YangBounds/*.lean`: die 62 Dateien aus Abschnitt 2
- `lean/MatMulRank/ChallengePlusOne.lean` (128 Zeilen, 6078 Bytes, SHA-256 `948fe942150184bd5b6b5220ff8ea253e04165508137e85b69583ca9771300bc`)
- `lean/MatMulRank/SolutionPlusOne.lean` (105 Zeilen, SHA-256 `6df782fd73b3fe3bc26d60b4b0b237ccc327604416c8195e5da54c0a08065367`)
- `lean/comparatorPlusOne.json` (SHA-256 `ed55d91d2eb7d0bee939e2cfbe115c794b30b9a323518eb523c2d84d8d9e6c94`)
- `lean/palomarPlusOne/formalization.yaml` (Entwurf)
- `.github/scripts/s17_probe.lean.txt` (SHA-256 `0caeef046d98c5b4c19569c58629a5a6223d07bce595bd1145c126adb093806c`)
- `.github/scripts/s17_dependencies.lean.txt` (SHA-256 `358d028ad12cb826a07439bd6ad9b8b041d2de3083ee94962c818c6ac44db4c8`)
- `lean/prosa/s17_01_portierung.md` (dieser Bericht)

Geändert:

- `.github/workflows/lean-project.yml`, `.github/workflows/zweitlauf.yml`, `.github/workflows/zweitlauf-b016.yml`, `.github/workflows/comparator.yml`
- `.github/scripts/lean_report.py`

Nicht geändert: alles unter `erkundung/`, `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `LOG.md`, alle übrigen Dateien unter `lean/`, `.github/workflows/erkundung-n2n.yml`. `lean/palomarPlusOne/OVERVIEW.md` ist nicht angelegt, sie entsteht nach dem Schlusslauf.

### Aussagen-Datei

`ChallengePlusOne.lean` ist `PlusOneFamilyStatements.lean` mit zwei Änderungen. Der Rest ist zeichengleich: Kopf mit Importen, der Block der gemeinsamen Definitionen, die Abschnitte „The notion“, „The claims“ und „Limitations of the statements“ der Moduldokumentation und die fünf Sätze mit Namen, Wortlaut, Docstrings und `sorry`.

1. **Kopf.** Die Zeile `-- Außerhalb der Stufen, ungeprüft, kein Status.` nach `module` ist gestrichen. Der Kopfvergleich verlangt das: Der Kopf bis `@[expose] public section` muss dem Kopf von `MatMulRank/Definitions.lean` gleich sein. Die vier Importe von `PlusOneFamilyStatements.lean` sind schon genau die Importe von `Definitions.lean`. Weitere Abweichungen im Kopf oder in den Importen gibt es nicht. Anders als in Stufe 16 braucht die Datei keine zusätzliche Importzeile.
2. **Moduldokumentation.** Die beiden Absätze über das Paket („Package …“, „Role in this package …“) und die Herkunft („Origin …“) sind ersetzt. An ihrer Stelle steht ein Absatz: Die Datei ist eine Aussagen-Datei im Format von `ChallengePappus.lean`, sie importiert nur Mathlib, ihr Block ist der von `Definitions.lean`, Namen und Wortlaut kommen aus `PlusOneFamilyStatements.lean` des Pakets, und die Beweise stehen in `SolutionPlusOne.lean`. Diese Änderung verlangt nicht der Kopfvergleich. Ich nenne sie, weil sie vom Paket abweicht. Der Text „not checked, no status“ des Pakets passt nicht in den Hauptbaum.

Der Block der gemeinsamen Definitionen ist zeichengleich mit dem aus `Definitions.lean` und `Challenge.lean`. Der Block in `PlusOneFamilyStatements.lean` ist es ebenfalls. Die fünf Sätze im Namensraum `MatMulRank` (R ist `tensorRank`):

| Name | Hypothesen | Aussage in Lean |
|---|---|---|
| `yang_plus_one_all` | `hn : 4 ≤ n`, `hm : n ≤ m` | `(n + 2) * m + n - 2 ≤ tensorRank K n 2 m` |
| `stapleton_plus_one_all` | `hn : 4 ≤ n`, `hp : 3 ≤ p`, `hm : n ≤ m` | `(n + p) * m + n - 1 ≤ tensorRank K n p m` |
| `plus_one_bundle` | `hn : 4 ≤ n`, `hp : 2 ≤ p`, `hm : n ≤ m` | `(n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m` |
| `three_three_plus_one_ge_five` | `hm : 5 ≤ m` | `6 * m + 2 ≤ tensorRank K 3 3 m` |
| `rank_four_two_five_eq_32` | `h2 : (2 : K) ≠ 0` | `tensorRank K 4 2 5 = 32` |

Jeder Satz hat `(K : Type u) [Field K]` und sonst keine Instanz. Die einzige Körperbedingung, (2 : K) ≠ 0 in Satz 5, ist eine Hypothese. Die Datei hat 128 Zeilen, also unter 300.

### Lösungsdatei

`SolutionPlusOne.lean` hat genau die Importe von `PlusOneFamilySolution.lean`. Der Teil von `namespace MatMulRank` bis `end MatMulRank` ist zeichengleich übernommen, mit den fünf Beweisen. Neu ist die Moduldokumentation, nach dem Vorbild von `SolutionPappus.lean`. Sie nennt die benutzten Sätze und die Brücke. Weggelassen sind die fünf Zeilen `#print axioms` am Ende der Paketdatei. Die Axiome prüft der eigene Schritt (Abschnitt 6).

Die Beweise setzen nur vorhandene Sätze zusammen, alle über `YangBounds.tensorRank` und mit `MatMulRank.tensorRank_eq_yangBounds` übertragen:

- `yang_plus_one_all`: für n = m = 4 `YangBounds.Gleich444.rank_four_two_four_eq_26` (Hauptbaum, B-034), für n = 4, m = 5 `YangBounds.C425.n425_rank_ge_final`, für n = 4, m ≥ 6 `YangBounds.N4.n4_rank_ge_six`, für 5 ≤ n ≤ m `YangBounds.Rect.rectangle_rank_ge`
- `stapleton_plus_one_all`: `YangBounds.PlusOne.stapleton_rank_ge`
- `plus_one_bundle`: die beiden Sätze davor, mit `split_ifs` und `omega`
- `three_three_plus_one_ge_five`: `YangBounds.ThreeThree.three_three_rank_ge_five`
- `rank_four_two_five_eq_32`: `YangBounds.Upper4x2x5.rank_four_two_five_le_32` (unter `h2`) und `YangBounds.C425.n425_rank_ge_final`

Die Lösungsdatei importiert weder `MatMulRank.ChallengePlusOne` noch eine andere Aussagen- oder Lösungsdatei. Einzige Ausnahme ist `MatMulRank.Solution` für die Brücke, wie in den Stufen 14 bis 16.

### Comparator-Konfiguration

`lean/comparatorPlusOne.json` nennt `MatMulRank.ChallengePlusOne` und `MatMulRank.SolutionPlusOne`, alle fünf Namen in `theorem_names` und die drei Standard-Axiome. Sie folgt `comparatorPappus.json`. Die Paketdatei `comparatorPlusOneFamily.json` nennt die Module des Pakets und ist nicht übernommen.

### `formalization.yaml`

Der Entwurf folgt `lean/palomarPappus/formalization.yaml`. `project.description` ist ein Platzhalter. Er nennt die fünf Aussagen der Aussagen-Datei und die Herkunft des späteren Textes, `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`. Offene Angaben sind mit „TO BE COMPLETED“ markiert: Titel, Quellen und Beiträge, Neuheitsabgrenzung, weitere Einträge, Läufe, Aussagen-Abgleich, zweites Prüfprogramm, Literaturwache und Red-Team-Runden. Ausgefüllt sind Autoren und Betreuer, Lizenz und Klassifikation (zwei arXiv-Kategorien wie im Vorbild, MSC ohne 14N07). Unter `sources` stehen Yang (arXiv:2609.14393) und die Quelle der Zerlegung für Satz 5, mit Herkunft, Prüfsumme und Lizenzangabe aus dem Kopf von `Upper4x2x5.lean`: AlphaEvolve, arXiv:2506.13131, Notebook `decomposition_245`, `scheme-2x4x5-r32.json` mit SHA-256 `0cf6a9cb…7d0fa`. Unter `related_formalizations` steht der Eintrag zu ⟨4,2,4⟩, `PALOMAR-2026-11-26-000064`. Er liefert die Brücke und den Fall n = m = 4. Eingereicht wird nichts.

## 5. Palomar-Regeln (Schritt 5)

Der Schritt „Palomar rules for every .lean file of the repository (S16-01)“ (`lean_report.py palomar-rules`) läuft unverändert. Er prüft jede `.lean`-Datei des Repos auf `module`-Kopf und höchstens 10 000 physische Zeilen, und unter `lean/` auf `native_decide` und `axiom`-Deklarationen außerhalb von Kommentaren. In Actions: `PALOMAR-RULES|OK|589 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`. Die längste der 62 portierten Dateien ist `N4Branch.lean` mit 868 Zeilen. In den 62 Dateien und den beiden neuen Lean-Dateien steht kein `native_decide` und keine `axiom`-Deklaration. Die Axiome der fünf Sätze stehen in Abschnitt 7.

## 6. Prüfungen im Workflow (Schritt 6)

In `lean-project.yml`:

- **Kopf und Block der Aussagen-Datei:** ein eigener Schritt „Shared definitions and imports of the stage 17 statement file (S17-01)“. Er prüft Block und Kopf gegen `Definitions.lean`, beide müssen gleich sein. Dazu prüft er höchstens 300 Zeilen und 32 KiB. Die bisherigen Schritte bleiben unverändert.
- **Vergleich der 62 portierten Dateien** mit ihren Quellen (Abschnitt 3).
- **Palomar-Regeln** (Abschnitt 5).
- **Bau ohne `sorry` außerhalb der Aussagen-Dateien:** `sorry-strict` wie in Stufe 16. `ChallengePlusOne.lean` steht neu in `CHALLENGE_FILES`.
- **Axiom-Bericht der fünf Sätze:** eigene Datei (`gen-check . … s17`). Sie importiert nur `MatMulRank.Definitions` und `MatMulRank.SolutionPlusOne`. `axiom-report-s17` scheitert, wenn ein Satz nicht nur Standard-Axiome hat. In `lean_report.py` ist das dieselbe Funktion wie `axiom-report-s16`, mit der Stufe als Parameter. Der Hauptbericht führt zusätzlich sechs Sätze der portierten Dateien als Zwischenaussagen, ohne eigenen Status. Einer davon, `rank_four_two_five_le_32`, gilt nur unter 2 ≠ 0.
- **Import-Sperre:** `EXCLUSIVE_IMPORTS` verbietet `MatMulRank.SolutionPlusOne` zusammen mit `MatMulRank.ChallengePlusOne`, mit `MatMulRank.SolutionPappus` und mit jeder anderen Aussagen- oder Lösungsdatei der Liste der Stufe 16. Neu ist auch das Paar `MatMulRank.SolutionPappus` und `MatMulRank.ChallengePlusOne`. Ausgenommen sind wie in Stufe 16 nur `MatMulRank.Definitions`, `MatMulRank.Solution` und `MatMulRank.YangPlusOneBundle`. Der bestehende Schritt prüft die Hauptprüfdatei, alle `.lean.txt`-Programme und alle Lean-Dateien unter `lean/`. Zusätzlich gilt: Die Hauptprüfdatei importiert `MatMulRank.SolutionPlusOne` nicht.
- **Probe:** `.github/scripts/s17_probe.lean.txt`, siehe Abschnitt 9.

In `comparator.yml` ist das Paar `plusone:comparatorPlusOne.json` ein dritter Eintrag der Matrix („stage 17 pair“). Es hat dieselben Schritte wie alle Paare: Lauf A mit NanoDa, Lauf B, con-ron, die Gegenprobe ohne `Classical.choice` und die Prüfung, dass jeder Name aus `theorem_names` unter den Exportzielen von Lauf A steht. Die Konfiguration steht in den `pull_request`-Pfaden.

In `zweitlauf.yml` kommen drei Schritte dazu, nach dem Muster der Stufe 16:

- `#print axioms` der fünf Sätze und der sechs Zwischenaussagen in einer eigenen Datei, die nur `MatMulRank.SolutionPlusOne` importiert
- `leanchecker --fresh` auf `MatMulRank.SolutionPlusOne`
- das Abhängigkeitsprogramm `s17_dependencies.lean.txt`, mit Ausgabe als Artefakt `s17-dependencies`

`leanchecker` über alle Projektmodule erfasst die 62 portierten Module von selbst.

**Erzeugerdatei der Abhängigkeitsliste.** `.github/scripts/s17_dependencies.lean.txt` ist das Programm der Stufe 16 mit neuem Import, den fünf Startkonstanten und angepasstem Kopfkommentar. Hülle und Zählung sind gleich. Die Liste `lean/prosa/s17_abhaengigkeiten.md` entsteht erst im Schlusslauf. Lokal lief das Programm in 17 s durch, mit `DEPS-ALL-END`. Je Satz erreichte Projektmodule (von 93 geladenen): `yang_plus_one_all` 64, `stapleton_plus_one_all` 30, `plus_one_bundle` 76, `three_three_plus_one_ge_five` 33, `rank_four_two_five_eq_32` 41.

## 7. Läufe in Actions

Alle Läufe der Tabelle gehören zum Kopf `de32433` des Pull Requests 1438 (Basis `stufe17`). Lean build und Comparator prüften den Merge-Commit des Pull Requests, `d188769`. Der Second run prüfte den Kopf `de32433` selbst.

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build | 49983977086 | 154071545409 | Erfolg |
| Comparator, Gruppe „stage 17 pair“ | 49983977184 | 154071545692 | Erfolg |
| Comparator, Gruppe „earlier pairs“ | 49983977184 | 154071545922 | Erfolg |
| Comparator, Gruppe „stage 16 pair“ | 49983977184 | 154071546231 | Erfolg |
| Second run B-016 | 49983977187 | 154071545302 | Erfolg |
| Second run | 49983977071 | 154071545327 | Erfolg |

**Lean build (Job 154071545409).**

- Aussagen-Datei: `S17-STATEMENT|MatMulRank/ChallengePlusOne.lean|lines=128|bytes=6078|sorry tokens=6`. Block und Kopf sind gleich denen aus `Definitions.lean`. Die Zahl 6 zählt Zeilen mit dem Wort `sorry`, also die fünf Beweise und eine Zeile der Moduldokumentation.
- Palomar-Regeln: `PALOMAR-RULES|OK` über 589 Dateien.
- Vergleich der Portierung: 62 Zeilen `PORT-COMPARE-S17 … IDENTICAL`, keine Abweichung. Die Vergleiche der Stufen 13 bis 16 (19, 13, 6 und 42 Dateien) sind unverändert ohne Abweichung.
- Bau: `Build completed successfully (6355 jobs)`.
- `sorry`: `SORRY 0` und `SORRY-STRICT|OK`. Die 24 beabsichtigten `sorry` liegen in den Aussagen-Dateien, fünf davon in `ChallengePlusOne.lean`.
- Hauptbericht: `TOTAL STANDARD=205`. Das sind 199 wie in Stufe 16 und die sechs Zwischenaussagen aus Abschnitt 6, alle `STANDARD`.
- `IMPORT-GUARD-RESULT|OK`. Die Stufen 15 und 16 sind unverändert: `S15-TOTAL: STANDARD=4`, `S16-TOTAL: STANDARD=9`. Ihre Proben sind `OK`.

Axiom-Bericht der fünf Sätze, aus einer eigenen Datei, die nur `MatMulRank.Definitions` und `MatMulRank.SolutionPlusOne` importiert:

| Satz | Axiome |
|---|---|
| `MatMulRank.yang_plus_one_all` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.stapleton_plus_one_all` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.plus_one_bundle` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.three_three_plus_one_ge_five` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.rank_four_two_five_eq_32` | `STANDARD`: `Classical.choice, Quot.sound, propext` |

Ergebnis: `S17-TOTAL: STANDARD=5`.

**Comparator, Paar der Stufe 17 (Job 154071545692, 05:28 bis 05:38 UTC).**

- Export von Aussage und Lösung mit Exit 0. SHA-256 der Exporte: `9c0ad11d…80d6e` (7 718 008 Bytes) und `208c25d5…cdb632` (356 516 240 Bytes).
- Alle fünf Namen stehen als `COMPARATOR-TARGET … EXPORTED` unter den Exportzielen.
- Lauf A mit NanoDa: Exit 0, „Your solution is okay!“, 4 min 40 s.
- Lauf B: Exit 0. `con-ron`: Exit 0.
- Kontrolllauf ohne `Classical.choice`: Exit 1, wie erwartet.
- Ergebnis: `COMPARATOR-SUMMARY|plusone|MatMulRank.ChallengePlusOne|MatMulRank.SolutionPlusOne|OK`.

**Comparator, übrige Gruppen.** Die acht früheren Paare (Job 154071545922) und das Paar der Stufe 16 (Job 154071546231) laufen unverändert durch, je mit `COMPARATOR-SUMMARY … OK`.

**Second run (Job 154071545327, 05:28 bis 07:40 UTC, `CHECKED COMMIT: de3243397a61acbfdafc49cc6d29635982492a3f`).**

- Frischer Bau: `Build completed successfully (6355 jobs)`, 236 Quelldateien unter `lean/YangBounds/`.
- `leanchecker` über alle Projektmodule: `L4C-SUMMARY|checked=260|ok=260|failed=0`. Darunter sind die 62 portierten Module, `MatMulRank.ChallengePlusOne` und `MatMulRank.SolutionPlusOne`.
- `leanchecker --fresh` auf `MatMulRank.SolutionPlusOne`: Exit 0. Die neun früheren frischen Prüfungen enden ebenfalls mit Exit 0.
- `#print axioms` in der eigenen Datei, die nur `MatMulRank.SolutionPlusOne` importiert: die fünf Sätze und die sechs Zwischenaussagen je `S17-SECOND-RUN-AXIOMS … STANDARD`.
- Abhängigkeitsprogramm: `DEPS-ALL-END`, Artefakt `s17-dependencies`. Je Satz erreichte Projektmodule (von 93 geladenen), wie lokal: 64, 30, 76, 33, 41.

**Läufe auf dem Berichts-Commit.** Nach dem Commit dieses Berichts (`e4a865c`, nur `lean/prosa/`) liefen die Workflows erneut. Lean build (Lauf 49991225589), Comparator (Lauf 49991225568) und Second run B-016 (Lauf 49991225538) waren erfolgreich. Der Second run (Lauf 49991225539) lief beim Nachtrag noch. Für den Schlusslauf sind diese Läufe nicht maßgeblich.

## 8. Abweichungen und Auslegungen

Eine Abweichung nach dem Protokoll liegt nicht vor. Alle 62 Dateien sind zeichengleich, und der Bau verlangte keine Änderung. Lean build, Comparator in allen drei Gruppen, Second run und Second run B-016 sind grün (Abschnitt 7).

Auslegungen, die der Begleitchat prüfen sollte:

1. **Wurzeln und Zahl der Dateien.** Die Wurzeln sind die Importe der neuen Lösungsdatei. Sie sind gleich den Importen von `PlusOneFamilySolution.lean`. Das ergibt 62 statt 64 Dateien, ohne Aussagen- und Lösungsdatei des Pakets (Abschnitt 2).
2. **Quelle nur das Paketverzeichnis.** Das Programm nimmt jede Datei aus `paket-plus-eins/`. Gleichnamige Dateien anderer Pakete unter `erkundung/` benutzt es nicht. Das Programm der Stufe 16 hätte bei verschiedenem Inhalt abgebrochen.
3. **Aussagen-Datei.** Gestrichen ist die Kommentarzeile im Kopf, wie der Kopfvergleich verlangt. Ersetzt sind die Paket- und Herkunftsabsätze der Moduldokumentation (Abschnitt 4). Namen, Wortlaut und Block sind unverändert.
4. **Lösungsdatei.** Die Beweise sind zeichengleich, die Moduldokumentation ist neu. Die `#print axioms`-Zeilen der Paketdatei sind weggelassen (Abschnitt 4).
5. **Import-Sperre.** `MatMulRank.Solution`, `MatMulRank.Definitions` und `MatMulRank.YangPlusOneBundle` sind wie in Stufe 16 ausgenommen. Alle anderen Aussagen- und Lösungsdateien sind gegen `SolutionPlusOne` gesperrt, auch die der Stufe 16.
6. **Probe.** Sie deklariert wie in Stufe 16 eine Instanz `Fact (Nat.Prime 5)`. `RatFunc (ZMod 2)` nimmt sie nicht auf, weil kein Satz der Stufe 17 die Hypothese `∃ a, a ≠ 0 ∧ a ≠ 1` hat.
7. **Zweig.** Der Zweig heißt `s17-01-portierung` und ist aus `stufe17` angelegt, wie der Auftrag verlangt. Der Sitzungszweig der Plattform lag auf `main` und hätte im Pull Request an `stufe17` Änderungen an `LOG.md` und `STATUS.md` mitgebracht. Ich habe ihn nicht benutzt.

## 9. Probe über kleine Körper

`.github/scripts/s17_probe.lean.txt` importiert `MatMulRank.SolutionPlusOne`, `Mathlib.Algebra.Field.ZMod` und `Mathlib.Tactic.NormNum.Prime`. Für jeden Körper prüft sie zuerst die Hypothese aus Satz 5:

| Körper | 2 = 0 |
|---|---|
| `ZMod 2` | ja (`rfl`) |
| `ZMod 3` | nein (`decide`) |
| `ZMod 5` | nein (`decide`) |

Sie wendet jeden Satz auf jeden Körper an, auf dem seine Hypothesen gelten:

- `yang_plus_one_all`, `stapleton_plus_one_all`, `plus_one_bundle` und `three_three_plus_one_ge_five` allgemein in n, p, m auf `ZMod 2`, `ZMod 3` und `ZMod 5`
- `rank_four_two_five_eq_32` nur auf `ZMod 3` und `ZMod 5`, mit `(2 : K) ≠ 0` durch `decide`

Dazu kommen Zahlenfolgerungen:

- R(⟨4,2,4⟩) ≥ 26 und R(⟨4,2,5⟩) ≥ 32 über `ZMod 2`
- R(⟨4,3,4⟩) ≥ 31 über `ZMod 2`, einmal aus `stapleton_plus_one_all` und einmal aus `plus_one_bundle`
- R(⟨5,2,5⟩) ≥ 38 über `ZMod 3` aus `plus_one_bundle` mit p = 2
- R(⟨3,3,5⟩) ≥ 32 über `ZMod 2`
- (4 + 2)·5 + 4 − 2 = R(⟨4,2,5⟩) über `ZMod 5`

Am Ende stehen `#check` und `#print axioms` der fünf Sätze.

In Actions (Lauf 49983977086, Job 154071545409, Schritt „Probe of the five stage 17 theorems over ZMod 2, ZMod 3 and ZMod 5 (S17-01)“):

- `PROBE17-EXIT|0`, keine Zeile mit `error`, `warning` oder `sorry`
- alle fünf Zeilen `PROBE17-AXIOMS` mit `STANDARD`, also `[propext, Classical.choice, Quot.sound]`
- `PROBE17-RESULT|OK`

## 10. Lokale Läufe

Lean 4.36.0 kam als Release-Archiv von GitHub, weil `release.lean-lang.org` im Netz dieser Sitzung gesperrt ist. Mathlib kam über `lake exe cache get`, wie in `lake-manifest.json` festgelegt. Gebaut wurde in einer Kopie von `lean/`, ohne Rückwirkung auf das Repo:

- `lake build`: Erfolg
- `sorry-strict`: OK
- Hauptprüfung: Exit 0, `TOTAL: STANDARD=205`, keine Namenskollision der 62 neuen Module mit dem übrigen Baum
- getrennte Prüfung der Stufe 17: `S17-TOTAL: STANDARD=5`
- Probe: Exit 0, keine Zeile mit `error`, `warning` oder `sorry`
- Abhängigkeitsprogramm: Exit 0, `DEPS-ALL-END`, 17 s

Maßgeblich sind die Läufe in Actions (Abschnitt 7).

## 11. Verbrauch

Eine Claude-Code-Sitzung, diese. Keine Subagenten, keine Fremdmodell-Anfragen. Kein lokaler Rechenblock dauerte länger als 30 Minuten.
