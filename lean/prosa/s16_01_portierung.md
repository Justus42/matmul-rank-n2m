# S16-01: Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration

Bericht zum Auftrag `erkundung/stufe16/s16-01-auftrag-portierung.md` (Stufe 16, Protokoll 0.20). Kein Status. Den Status setzt Justus.

Ausgangsstand: Sammelzweig `stufe16` bei `9375494`. Eigener Zweig `claude/zealous-ritchie-ir876x`, Pull Request 1072 an `stufe16`.

Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufen 15 und 16; Abschnitt 4 mit „Rollen in Stufe 16“; Abschnitt 5), `STATUS.md`, der Eintrag zum Start der Stufe 16 in `LOG.md`, `erkundung/palomar-formalien.md`, `erkundung/codex-durchsicht-einreichungsplan.md` und die Vorbilder der Stufe 15 aus dem Auftrag. Keine Subagenten, keine Fremdmodell-Anfragen.

## 1. Workflows (Schritt 1)

`stufe16` steht jetzt in den Push-Zweigen von `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml` und `comparator.yml`. Die `pull_request`-Auslöser haben keinen Zweigfilter. Alle vier Workflows liefen deshalb schon beim Pull Request an `stufe16` an (Abschnitt 7). Ein vorgezogener eigener Pull Request war nicht nötig.

## 2. Importabschluss (Schritt 2)

### Wurzeln

Die Lösungsdatei `lean/MatMulRank/SolutionPappus.lean` importiert `MatMulRank.Definitions`, `MatMulRank.Solution`, `YangBounds.KernsatzEnd`, `YangBounds.Slope165`, `YangBounds.PappusAsymptotic` und `YangBounds.PappusFloor16`. Wurzeln des Programms sind die vier `YangBounds`-Module. Die beiden `MatMulRank`-Module liegen schon unter `lean/`.

### Programm

Aufruf aus dem Wurzelverzeichnis des Repos:

```sh
python3 importabschluss.py YangBounds.KernsatzEnd YangBounds.Slope165 YangBounds.PappusAsymptotic YangBounds.PappusFloor16
```

```python
#!/usr/bin/env python3
"""S16-01: transitive import closure of the stage-16 solution file over erkundung/.

Usage (from the repository root):
    python3 importabschluss.py ROOT_MODULE...

Each ROOT_MODULE is a module name such as YangBounds.Slope165. The program follows the
`import YangBounds.*` lines (also `public import`, `meta import`) transitively.

* A module YangBounds.X whose file lean/YangBounds/X.lean exists is already in the main tree.
  Its imports are followed from that file; it is not listed.
* Otherwise the program searches every file named X.lean below erkundung/. If there is none,
  that is an error. If there are several with different contents, that is an error
  (ambiguous source). Otherwise the file is listed and its imports are followed.
* `import MatMulRank.*` lines are followed in lean/MatMulRank/ (they must exist there).
* Mathlib, Lean, Std and other imports end the search.

Output: one line per listed file in a valid build order (dependencies first), with path,
SHA-256 and line count; then the F108 check and a summary. Exit code 1 on any error or if an
F108 file is in the closure.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(".").resolve()
LEAN = ROOT / "lean"
ERK = ROOT / "erkundung"
F108_PREFIXES = ("PappusData99", "PappusCheck99")
F108_NAMES = {"PappusLift99", "PappusLift99Three", "PappusSplit", "PappusSigned", "PappusPolyMod"}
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


def main(roots: list[str]) -> int:
    errors = []
    erk_index: dict[str, list[Path]] = {}
    for p in sorted(ERK.rglob("*.lean")):
        erk_index.setdefault(p.name, []).append(p)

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
        cands = erk_index.get(parts[-1] + ".lean", [])
        if len(parts) != 2 or not cands:
            errors.append(f"{mod}: neither in lean/ nor under erkundung/")
            return None
        if len({sha256(c) for c in cands}) > 1:
            errors.append(f"{mod}: ambiguous, differing files: "
                          + ", ".join(str(c.relative_to(ROOT)) for c in cands))
            return None
        return ("erkundung", cands[0])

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
    print("| # | module | source under erkundung/ | SHA-256 | lines |")
    print("|---|---|---|---|---|")
    for i, m in enumerate(listed, 1):
        p = resolved[m][1]
        print(f"| {i} | `{m}` | `{p.relative_to(ERK).as_posix()}` | `{sha256(p)}` | {lines(p)} |")
    f108 = [m for m in listed
            if m.split(".")[-1].startswith(F108_PREFIXES) or m.split(".")[-1] in F108_NAMES]
    main_tree = [m for m in order if resolved[m][0] == "main"]
    print()
    print(f"CLOSURE|roots={len(roots)}|from erkundung={len(listed)}|already in lean/={len(main_tree)}")
    print(f"F108|{'NONE' if not f108 else ','.join(f108)}")
    for e in errors:
        print(f"ERROR|{e}")
    return 1 if errors or f108 else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

Ausgabe auf `stufe16` bei `9375494` (vor der Portierung): `CLOSURE|roots=4|from erkundung=42|already in lean/=119`, `F108|NONE`, kein `ERROR`. Keine Datei des Abschlusses kommt unter `erkundung/` mehrfach vor.

### Tabelle

Reihenfolge ist eine gültige Bau-Reihenfolge (Abhängigkeiten zuerst). Zeilen sind physische Zeilen.

| # | module | source under erkundung/ | SHA-256 | lines |
|---|---|---|---|---|
| 1 | `YangBounds.KernsatzAlgebra` | `steigung-150-31/lean/paket-kernsatz/KernsatzAlgebra.lean` | `69d7690932addd9bca52a3958a49eceff18bef36fdf015b3bff809ab4975376f` | 492 |
| 2 | `YangBounds.KernsatzB` | `steigung-150-31/lean/paket-kernsatz/KernsatzB.lean` | `d8c7fa6a98aef7d1ebd5ba9027b64f4a7d4223beebbf1f35ed29b4473ecffdc6` | 578 |
| 3 | `YangBounds.KernsatzNet` | `steigung-150-31/lean/paket-kernsatz/KernsatzNet.lean` | `04bc23e9664a2af917f0b6ff71e279cf913bf7254f458e9b7e2bb72874c8912c` | 209 |
| 4 | `YangBounds.KernsatzF` | `steigung-150-31/lean/paket-kernsatz/KernsatzF.lean` | `be8c9b8030e7cd4784a446f5cc442c3180ab28c3da549e2d74dd1dbd1bac6e37` | 897 |
| 5 | `YangBounds.KernsatzEnd` | `steigung-150-31/lean/paket-kernsatz/KernsatzEnd.lean` | `11d4323a1286e9cdca618e4656294ed1732a6a45c97bd524f99b43cada82355b` | 190 |
| 6 | `YangBounds.SlopePairSpacePlus` | `steigung-150-31/lean/paket-354-73/SlopePairSpacePlus.lean` | `2d93c1d98c4643c174be77494d66747eabf25b3f32e3610c38c99f78fa727b85` | 492 |
| 7 | `YangBounds.SlopeBrentImage` | `steigung-150-31/lean/paket-558-115/SlopeBrentImage.lean` | `e7222807eedc900e35c30dd1e7a3544232af44fe4491e58c5b58981566e90c23` | 187 |
| 8 | `YangBounds.SlopeBrentLift` | `steigung-150-31/lean/paket-558-115/SlopeBrentLift.lean` | `3e58242c0abde79122e6dcabd5de72ea938737f56bdba32978c7452f1cb141b9` | 239 |
| 9 | `YangBounds.Slope558` | `steigung-150-31/lean/paket-558-115/Slope558.lean` | `ce9342c7cbee63b8805d33e3d762899b4ed4e4410932e5a3a8f80a49ca50b127` | 129 |
| 10 | `YangBounds.SlopePureReturn` | `steigung-150-31/lean/paket-626-129/SlopePureReturn.lean` | `44d37224ba583f760223ca98cf1a28fcaf8ab9ab442dc47969052c3718553eeb` | 147 |
| 11 | `YangBounds.SlopePureLift` | `steigung-150-31/lean/paket-626-129/SlopePureLift.lean` | `82ac53a15bec5826635dac8da95f39a2050e6c32a064d45e5858e48f9264b34b` | 182 |
| 12 | `YangBounds.Slope626` | `steigung-150-31/lean/paket-626-129/Slope626.lean` | `aa182c175be4c897899ef2769e806d70b3218c0692583030307eed541a8d7bca` | 110 |
| 13 | `YangBounds.Slope165` | `steigung-150-31/lean/paket-165-34/Slope165.lean` | `f9491a70e84bc571ee84a8ce10ec4a20c028e7e7924705f9b803f9b0ebb33158` | 82 |
| 14 | `YangBounds.PappusCheck` | `steigung-150-31/lean/paket-pappus/PappusCheck.lean` | `7b73bd999515fde1a69d3638709f5dbb02bb6d4389b16f30116c5691fc942f3d` | 124 |
| 15 | `YangBounds.Upper3x2x9` | `steigung-150-31/lean/paket-8/Upper3x2x9.lean` | `6cab3f21fc72953abb9a648d64672ed34b200b9b3b7dfc27fa92b7a3d89b96c7` | 121 |
| 16 | `YangBounds.PappusHopcroftKerr` | `steigung-150-31/lean/paket-pappus/PappusHopcroftKerr.lean` | `d44f9a89ff875a0a3b75c173c8723566106bb9f2e699bf7413a069cded798f47` | 133 |
| 17 | `YangBounds.PappusThreeSmall` | `steigung-150-31/lean/paket-pappus/PappusThreeSmall.lean` | `f3adec5a043f8a7a478b96a9a8c3cd1805e8b5a4a550dc42cf90a6796c34af8b` | 88 |
| 18 | `YangBounds.PappusThreeLarge` | `steigung-150-31/lean/paket-pappus/PappusThreeLarge.lean` | `84750d8d327e243abd3a0d43c52403d7a4fe28a7a536684642ae45b5c48f8d7b` | 93 |
| 19 | `YangBounds.PappusThree` | `steigung-150-31/lean/paket-pappus/PappusThree.lean` | `18c8bf268b9928b1c3595fc47c555fc17184fadddeca227b2fe86d1596cf3a65` | 46 |
| 20 | `YangBounds.PappusDyadic` | `steigung-150-31/lean/paket-pappus/PappusDyadic.lean` | `486a87be24c4b2c84f6aae1aca4a9402c0ae7fc396ff244020207258eb2cb7b5` | 210 |
| 21 | `YangBounds.PappusFour` | `steigung-150-31/lean/paket-pappus/PappusFour.lean` | `7a400f3a88f2321edcc688063c6d5a5d35a47c6efa2dbbb000f0c4ed7b5a3abe` | 208 |
| 22 | `YangBounds.PappusRank` | `steigung-150-31/lean/paket-pappus/PappusRank.lean` | `7ecd719c77b1740baba1310a624ae4ce1ce28d09f8b34cb3f712116d9a1764c0` | 48 |
| 23 | `YangBounds.PappusPolynomial` | `steigung-150-31/lean/paket-pappus/PappusPolynomial.lean` | `8d344b17de0f86e501ce95ab200dc81aabe134af6b37c5cce0abdd3d208f425a` | 132 |
| 24 | `YangBounds.PappusData15` | `steigung-150-31/lean/paket-pappus/PappusData15.lean` | `f2de816ce8510623b0e83a7560f97613182175e4db80e822c53584edbc58e076` | 91 |
| 25 | `YangBounds.PappusData16` | `steigung-150-31/lean/paket-pappus/PappusData16.lean` | `1b6f69de04199617ccae39df113372e947d1983d5f464420ffa6a1ecb6414534` | 96 |
| 26 | `YangBounds.PappusData17` | `steigung-150-31/lean/paket-pappus/PappusData17.lean` | `6e1f0a783fbb42fc262e199d8f1b0c8f0ab6046f81b4528da2d2476334c58f6f` | 101 |
| 27 | `YangBounds.PappusParameter` | `steigung-150-31/lean/paket-pappus/PappusParameter.lean` | `9092588068e01890f185ba9562b1de133b4531b0eb110a0cf5aa306a0931dfb6` | 68 |
| 28 | `YangBounds.PappusData14` | `steigung-150-31/lean/paket-pappus/PappusData14.lean` | `d77aba790a30a5429fbf9e75d48fe65760f842f95b7b459ad3f0526f3edaa287` | 165 |
| 29 | `YangBounds.PappusRank14` | `steigung-150-31/lean/paket-pappus/PappusRank14.lean` | `4168adb7de0195d8ee1b3a1a999ebee3d0795d3c28f0598746cd9884f6fda4c6` | 35 |
| 30 | `YangBounds.PappusFloor` | `steigung-150-31/lean/paket-pappus/PappusFloor.lean` | `802a9ae6de255a4ed5ef400b5a7f7b891220508ffcf1e7d8a14f1e8cfc64e31a` | 29 |
| 31 | `YangBounds.PappusData13` | `steigung-150-31/lean/paket-pappus/PappusData13.lean` | `9de853db8a1a571dccea49831a269b7313f5a1437e545edb054103b5263df58c` | 193 |
| 32 | `YangBounds.PappusRank13` | `steigung-150-31/lean/paket-pappus/PappusRank13.lean` | `b2114391175f83ec1d6b655a2d711d0ced4b3b3f4aaaa04d7221c2b586386d84` | 41 |
| 33 | `YangBounds.PappusFloor13` | `steigung-150-31/lean/paket-pappus/PappusFloor13.lean` | `ac564193c10797174d9224132e1fb5feec5ecee0dd9f3ac096ff657b28e5071a` | 30 |
| 34 | `YangBounds.PappusData25Q` | `steigung-150-31/lean/paket-pappus/PappusData25Q.lean` | `510aec342e88f03abfbcc794af9dc08897062d5c5238d7e1c7dacdba508df5c6` | 135 |
| 35 | `YangBounds.PappusData25Poly` | `steigung-150-31/lean/paket-pappus/PappusData25Poly.lean` | `9cdedb3bdf3b0ae698aeb1fedc2698eef1bac457fb236399a2988f66e3403b09` | 135 |
| 36 | `YangBounds.PappusData25Three` | `steigung-150-31/lean/paket-pappus/PappusData25Three.lean` | `6741d185aaa8e7498bcd9c600619ca15daff663d6fef70faeaa33e9ace35d595` | 135 |
| 37 | `YangBounds.PappusLift25` | `steigung-150-31/lean/paket-pappus/PappusLift25.lean` | `7de5a50268097867a43e9e5ec5633625783450acc562b116e696d6a181880477` | 91 |
| 38 | `YangBounds.PappusAsymptotic` | `steigung-150-31/lean/paket-pappus/PappusAsymptotic.lean` | `b509a2befb1c6e8841bfe4c34f4dfd005da2ce76d5b0dc6d09f99901175a1edb` | 113 |
| 39 | `YangBounds.PappusBinary16` | `steigung-150-31/lean/paket-pappus/PappusBinary16.lean` | `bfe45a929956ee0dc7f7930d796e579bd6b71cd3c522655a6b6dd7a8130bbf9d` | 112 |
| 40 | `YangBounds.PappusData18` | `steigung-150-31/lean/paket-pappus/PappusData18.lean` | `47654f7886f8241c8144719174994fcc9a4ae8c73fa2f9f8c839f2056b5196d8` | 101 |
| 41 | `YangBounds.PappusBinary18` | `steigung-150-31/lean/paket-pappus/PappusBinary18.lean` | `8277c273c870e8bd341e8dc1d87d85448533ac5d7639ea105a0fd039f7cdf890` | 25 |
| 42 | `YangBounds.PappusFloor16` | `steigung-150-31/lean/paket-pappus/PappusFloor16.lean` | `62b3cc3fb1110d7fbb03a70e0c4749cf41893b0989da2a977394d457c52b3005` | 50 |

### Abgleich mit dem Hinweis des Begleitchats

Mit den acht Wurzeln aus dem Auftrag liefert dasselbe Programm 44 Dateien, ebenfalls ohne F108. Die beiden zusätzlichen Dateien sind `paket-pappus/PappusAsymptoticUpper.lean` und `paket-pappus/PappusHeadline.lean`. Die Lösungsdatei braucht beide nicht und importiert sie nicht. Sie sind deshalb nicht portiert. `PappusRank13`, `PappusRank14` und `PappusFloor` liegen über `PappusAsymptotic` ohnehin im Abschluss.

Vier portierte Dateien erreicht keiner der neun Sätze über Konstanten, nur über Importe: `PappusThreeSmall`, `PappusThreeLarge`, `PappusFour` und `PappusFloor`. Das ergab das Abhängigkeitsprogramm (Abschnitt 6) bei einem lokalen Lauf. Sie bleiben im Abschluss, weil andere portierte Dateien sie importieren.

## 3. Portierung (Schritt 3)

Die 42 Dateien liegen zeichengleich unter `lean/YangBounds/` mit dem Dateinamen der Quelle. Keine Datei gleichen Namens lag dort schon. Keine Datei wurde gekürzt, umbenannt oder überarbeitet. Alle übrigen Dateien unter `lean/` sind unverändert. Der neue Schritt „The 42 files of stage 16 are identical to their sources under erkundung/ (S16-01)“ in `lean-project.yml` vergleicht jedes Paar mit `cmp` und SHA-256. Der Bau verlangte keine Änderung.

In den 42 Dateien steht kein `sorry`, kein `native_decide` und keine `axiom`-Deklaration. `decide +kernel` steht in 22 Zeilen dieser Dateien.

## 4. Neue und geänderte Dateien

Neu:

- `lean/YangBounds/*.lean`: die 42 Dateien aus Abschnitt 2
- `lean/MatMulRank/ChallengePappus.lean` (163 Zeilen, 7943 Bytes, SHA-256 `d4e7ece30c3afd5ee46348b7af9115152e5a39e401fd008f8e03546e68251bd8`)
- `lean/MatMulRank/SolutionPappus.lean` (SHA-256 `78f3856a9e739d7b1ed3113a644fbcc46755333d1d9f091399271d566cad112f`)
- `lean/comparatorPappus.json` (SHA-256 `01a7c42a04d3a69976cd08027c77f99eba58a673d6335026b9224615e5edec6d`)
- `lean/palomarPappus/formalization.yaml` (Entwurf)
- `.github/scripts/s16_probe.lean.txt`
- `.github/scripts/s16_dependencies.lean.txt`
- `lean/prosa/s16_01_portierung.md` (dieser Bericht)

Geändert:

- `.github/workflows/lean-project.yml`, `.github/workflows/zweitlauf.yml`, `.github/workflows/zweitlauf-b016.yml`, `.github/workflows/comparator.yml`
- `.github/scripts/lean_report.py`

Nicht geändert: alles unter `erkundung/`, `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `LOG.md`, alle übrigen Dateien unter `lean/`.

### Aussagen-Datei

Der Block der gemeinsamen Definitionen kommt zeichengleich aus `MatMulRank/Definitions.lean`. Der Kopf ist der Kopf von `Definitions.lean` mit genau einer weiteren Zeile, `public import Mathlib.Analysis.Subadditive`. Sie liefert ℝ, `Filter.Tendsto` und `𝓝` für `limit_bounds`. Es ist derselbe Import, mit dem `PappusAsymptotic.lean` den Grenzwert bildet. Die Datei importiert nur Mathlib.

Die neun Sätze stehen im Namensraum `MatMulRank` mit `sorry`. Namen und Wortlaut folgen Protokoll Abschnitt 3, Stufe 16, „Ziel“. R(m) ist `tensorRank K 3 2 m` und H ist `∃ a : K, a ≠ 0 ∧ a ≠ 1`:

| Name | Hypothesen | Aussage in Lean |
|---|---|---|
| `rank_16` | keine | `tensorRank K 3 2 16 = 79` |
| `ranks_13_to_15` | `h : H` | `tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧ tensorRank K 3 2 15 = 74` |
| `upper_floor16` | `hm : 3 ≤ m` | `tensorRank K 3 2 m ≤ 5 * m - m / 16` |
| `upper_floor25` | `h : H`, `hm : 3 ≤ m` | `tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25` |
| `lower_all` | keine | `165 * m ≤ 34 * tensorRank K 3 2 m` |
| `lower_ne_two` | `h2 : (2 : K) ≠ 0` | `1626 * m ≤ 335 * tensorRank K 3 2 m` |
| `rank_25_bounds` | `h : H` | `122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123` |
| `rank_99_bounds` | `h : H` | `481 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486` |
| `limit_bounds` | keine; die Zusätze mit `(2 : K) ≠ 0 →` und `H →` | `∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧ (165 : ℝ) / 34 ≤ L ∧ L ≤ (79 : ℝ) / 16 ∧ ((2 : K) ≠ 0 → (1626 : ℝ) / 335 ≤ L) ∧ ((∃ a : K, a ≠ 0 ∧ a ≠ 1) → L ≤ (54 : ℝ) / 11)` |

Jeder Satz hat `(K : Type u) [Field K]` und sonst keine Instanz. Jede Körperbedingung ist eine Hypothese. Für `lower_all` gilt die Variante 165/34 aus der Startnachricht. Es gibt keine eigene Steigungsdefinition.

### Lösungsdatei

Die Lösungsdatei setzt nur vorhandene Sätze zusammen:

- `rank_16`: `Pappus.rank16`
- `ranks_13_to_15`: `Pappus.rank13_of_third`, `Pappus.rank14_of_third` und der erste Teil von `Pappus.ranks_of_third`
- `upper_floor16`: `Pappus.upper_bound_floor16`
- `upper_floor25`: `Pappus.upper_bound_floor25`
- `lower_all`: `YangBounds.lower_bound_slope_165_34_all`, übertragen mit `tensorRank_eq_yangBounds`
- `lower_ne_two`: `YangBounds.lower_bound_slope_1626_335`, ebenso übertragen
- `rank_25_bounds`: untere Hälfte aus `lower_all` bei 25 (`omega`), obere Hälfte `Pappus.rank25_upper_of_third`
- `rank_99_bounds`: untere Hälfte aus `lower_all` bei 99, obere Hälfte `Kernsatz.tensorRank_3_2_99_le` (Konstruktionssatz, kein F108-Zertifikat)
- `limit_bounds`: Zeuge `Pappus.rankSlope K` mit `Pappus.tendsto_rankSlope`. Die unteren Schranken kommen über einen privaten Hilfssatz `slope_ge` aus `lower_all` und `lower_ne_two`. Die oberen Schranken kommen über einen privaten Hilfssatz `slope_le` aus `rank_16` (79/16) und aus `rank_99_bounds` (486/99 = 54/11). Beide Hilfssätze sind Nachbauten der privaten Sätze `slope_ge` und `slope_le` aus `PappusHeadline.lean`. Diese Datei ist nicht portiert.

Die Lösungsdatei importiert weder `MatMulRank.ChallengePappus` noch eine andere Aussagen- oder Lösungsdatei. Einzige Ausnahme ist `MatMulRank.Solution` für die Brücke `tensorRank_eq_yangBounds`, wie in den Stufen 14 und 15 (siehe Abschnitt 8, Punkt 2).

### Comparator-Konfiguration

`lean/comparatorPappus.json` nennt `MatMulRank.ChallengePappus` und `MatMulRank.SolutionPappus`, alle neun Namen in `theorem_names` und die drei Standard-Axiome.

### `formalization.yaml`

Der Entwurf folgt `lean/palomarBundle6313/formalization.yaml`. Offene Angaben sind mit „TO BE COMPLETED“ markiert: Schlusslauf, Aussagen-Abgleich, zweites Prüfprogramm, Red-Team-Runden, Literaturwache und Rolle der Modelle. Er nennt die neun Aussagen, Hypothesen als Hypothesen und keinen Prüfstand. Abweichend vom Vorbild hat er zwei arXiv-Kategorien statt drei, weil die Palomar-Formalien „ein oder zwei“ verlangen. Eingereicht wird nichts.

## 5. Palomar-Regeln (Schritt 5)

Der neue Schritt „Palomar rules for every .lean file of the repository (S16-01)“ (`lean_report.py palomar-rules`) prüft jede reguläre `.lean`-Datei des Repos, ohne `.git` und `.lake`. Die erste Zeile muss `module` sein, und die Datei darf höchstens 10.000 physische Zeilen haben. Unter `lean/` darf außerhalb von Kommentaren kein `native_decide` und keine `axiom`-Deklaration stehen. Lokal ergab das auf dem Stand des Pull Requests: 372 Dateien, alle mit `module`-Kopf, die längste mit 3764 Zeilen (`erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean`), kein Verstoß. Die Axiome der neun Sätze stehen in Abschnitt 7.

## 6. Prüfungen im Workflow (Schritt 6)

In `lean-project.yml`:

- **Kopf und Block der Aussagen-Datei:** ein eigener Schritt. Er prüft den Block gegen `Definitions.lean` und den Kopf gegen den Kopf von `Definitions.lean` plus genau die Zeile `public import Mathlib.Analysis.Subadditive`. Er prüft auch höchstens 300 Zeilen und 32 KiB. Die Schleife der acht bisherigen Aussagen-Dateien bleibt unverändert.
- **Vergleich der 42 portierten Dateien** mit ihren Quellen (Abschnitt 3).
- **Palomar-Regeln** (Abschnitt 5).
- **Bau ohne `sorry` außerhalb der Aussagen-Dateien:** `lean_report.py sorry-strict`. Der Schritt scheitert an jeder Warnung `declaration uses 'sorry'` und an jedem `sorry` im Quelltext außerhalb der Aussagen-Dateien. `ChallengePappus.lean` steht in `CHALLENGE_FILES`, ihre neun `sorry` sind gewollt.
- **Axiom-Bericht der neun Sätze:** eigene Datei (`gen-check . … s16`). Sie importiert nur `MatMulRank.Definitions` und `MatMulRank.SolutionPappus`. `axiom-report-s16` scheitert, wenn ein Satz nicht nur Standard-Axiome hat. Der Hauptbericht führt zusätzlich zwölf Sätze der portierten Dateien als Zwischenaussagen. Dazu gehören `YangBounds.lower_bound_slope_165_34_all` und `MatMulRank.Kernsatz.tensorRank_3_2_99_le`.
- **Import-Sperre:** `EXCLUSIVE_IMPORTS` in `lean_report.py` verbietet `MatMulRank.SolutionPappus` zusammen mit jeder anderen Aussagen- oder Lösungsdatei. Der bestehende Schritt prüft die Hauptprüfdatei, alle `.lean.txt`-Programme und alle Lean-Dateien unter `lean/`. Zusätzlich gilt: Die Hauptprüfdatei importiert `MatMulRank.SolutionPappus` nicht.
- **Probe:** `.github/scripts/s16_probe.lean.txt`, siehe Abschnitt 9.

In `comparator.yml` steht das Paar `pappus:comparatorPappus.json` in derselben Schleife mit Lauf A (NanoDa), Lauf B, con-ron und Gegenprobe. Der Job ist jetzt eine Matrix aus zwei Einträgen: die acht bisherigen Paare wie bisher und das Pappus-Paar allein. So hat das neue Paar ein eigenes Zeitlimit. Das Limit je Job steigt von 120 auf 180 Minuten. Neu für alle Paare: Jeder Name aus `theorem_names` muss unter den Exportzielen aus dem Log von Lauf A stehen.

In `zweitlauf.yml` kommen drei Schritte dazu: `#print axioms` der neun Sätze und von fünf Sätzen der portierten Dateien in einer eigenen Datei, die nur `MatMulRank.SolutionPappus` importiert, `leanchecker --fresh` auf `MatMulRank.SolutionPappus` und das Abhängigkeitsprogramm `s16_dependencies.lean.txt` mit Ausgabe als Artefakt `s16-dependencies`. `leanchecker` über alle Projektmodule erfasst die 42 portierten Module von selbst.

## 7. Läufe in Actions

Alle Läufe gehören zum Kopf `be22c61` des Pull Requests #1072 (Basis `stufe16`). Als Vergleich diente der Lauf auf `stufe16` vor dieser Arbeit (Lauf 49107792522, Kopf `9375494`): Erfolg, `SORRY 0`, `TOTAL STANDARD=187`.

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build | 49110483288 | 151068848995 | Erfolg |
| Comparator, Gruppe „earlier pairs“ | 49110483281 | 151068848988 | Erfolg |
| Comparator, Gruppe „stage 16 pair“ | 49110483281 | 151068849249 | Erfolg |
| Second run B-016 | 49110483335 | 151068849246 | Erfolg |
| Second run | 49110483286 | 151068848975 | läuft noch |

**Lean build (Job 151068848995).** Kopfzeilen- und Blockabgleich der Aussagen-Datei: `S16-STATEMENT lines=163 bytes=7943 sorry tokens=9`, Block gleich dem aus `Definitions.lean`. `PALOMAR-RULES OK` über 372 Dateien. Vergleich der Portierung: 42 Zeilen `PORT-COMPARE-S16 … IDENTICAL`, keine Abweichung. Bau: `Build completed` (6169 Jobs). `SORRY 0`, 19 beabsichtigte `sorry` in den Aussagen-Dateien, `SORRY-STRICT OK`. Hauptbericht `TOTAL STANDARD=199` (bisher 187, dazu die zwölf Zwischensätze aus Abschnitt 4). `IMPORT-GUARD-RESULT OK`. Stufe 15 unverändert: `S15-TOTAL STANDARD=4`.

Axiom-Bericht der neun Sätze (eigene Datei, die nur `MatMulRank.Definitions` und `MatMulRank.SolutionPappus` importiert):

| Satz | Axiome |
|---|---|
| `MatMulRank.rank_16` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.ranks_13_to_15` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.upper_floor16` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.upper_floor25` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.lower_all` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.lower_ne_two` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.rank_25_bounds` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.rank_99_bounds` | `STANDARD`: `Classical.choice, Quot.sound, propext` |
| `MatMulRank.limit_bounds` | `STANDARD`: `Classical.choice, Quot.sound, propext` |

Ergebnis: `S16-TOTAL: STANDARD=9`. Die zwölf Zwischensätze im Hauptbericht stehen ebenfalls alle auf `STANDARD`.

**Comparator, Paar der Stufe 16 (Job 151068849249, 12:38 bis 13:08 UTC).** Export von Aussage und Lösung mit Exit 0 (SHA-256 `2e98ab59…4da935` und `5ead6038…bf34804`). Alle neun Namen stehen als `COMPARATOR-TARGET … EXPORTED` in den Exportzielen. Lauf A (NanoDa) Exit 0, Lauf B Exit 0, `con-ron` Exit 0, Kontrolllauf ohne `Classical.choice` Exit 1 wie erwartet, `SUMMARY OK`.

**Comparator, frühere Paare (Job 151068848988).** Die acht bisherigen Paare (444, 327, fam, fam3, 328, slope, bundle, bundle6313) laufen unverändert durch, jeweils mit allen Namen in den Exportzielen.

**Second run (Job 151068848975).** Der Lauf war beim Schreiben dieses Abschnitts noch nicht beendet (Bau der Bibliothek erfolgreich, leanchecker über alle Projektmodule läuft). Sein Ergebnis wird nachgetragen.

## 8. Abweichungen und Auslegungen

Eine Abweichung nach dem Protokoll liegt nicht vor: Alle 42 Dateien sind zeichengleich, und der Bau verlangte keine Änderung. Lean build, Comparator (beide Gruppen) und Second run B-016 sind grün; der Second run steht in Abschnitt 7.

Auslegungen, die der Begleitchat prüfen sollte:

1. **Wurzeln.** Das Programm nimmt die Importe der Lösungsdatei als Wurzeln (Auftrag, Schritt 2). Das ergibt 42 statt 44 Dateien, ohne `PappusHeadline` und `PappusAsymptoticUpper` (Abschnitt 2).
2. **Import-Sperre und `MatMulRank.Solution`.** Die Lösungsdatei importiert `MatMulRank.Solution`, die Lösungsdatei des Eintrags zu ⟨4,2,4⟩, wegen der Brücke `tensorRank_eq_yangBounds`. Die portierten Pappus-Dateien importieren sie ohnehin. Die Sperre nimmt deshalb `MatMulRank.Solution`, `MatMulRank.Definitions` und `MatMulRank.YangPlusOneBundle` aus. Alle anderen Aussagen- und Lösungsdateien sind gesperrt.
3. **Probe.** Sie deklariert eine Instanz `Fact (Nat.Prime 5)`, damit `ZMod 5` ein Körper ist, und zwei Hilfssätze über `RatFunc (ZMod 2)`. Die Probe der Stufe 15 deklarierte nichts.
4. **Abhängigkeitsprogramm.** `s16_dependencies.lean.txt` ist das Programm der Stufe 15 mit neuem Import und neun Startkonstanten. Neu ist `set_option maxHeartbeats 0 in` vor dem `#eval`: Mit neun Startkonstanten brach der Lauf lokal sonst nach dem vierten Satz am Heartbeat-Limit ab.

## 9. Probe über kleine Körper

`.github/scripts/s16_probe.lean.txt` importiert `MatMulRank.SolutionPappus`, `Mathlib.Algebra.Field.ZMod`, `Mathlib.FieldTheory.RatFunc.Basic` und `Mathlib.Tactic.NormNum.Prime`. Für jeden Körper prüft sie zuerst die Hypothesen:

| Körper | 2 = 0 | H | weitere Prüfung |
|---|---|---|---|
| `ZMod 2` | ja (`rfl`) | nein (`decide`) | |
| `ZMod 3` | nein | ja, a = 2 | jedes Element ist 0, 1 oder −1 (`decide`) |
| `ZMod 5` | nein | ja, a = 2 | |
| `RatFunc (ZMod 2)` | ja | ja, das Bild von `X` | |

Sie wendet jeden Satz auf jeden Körper an, auf dem seine Hypothesen gelten:

- `rank_16`, `upper_floor16`, `lower_all` auf allen vier Körpern, `limit_bounds` mit Grundteil auf `ZMod 2`
- `lower_ne_two` auf `ZMod 3` und `ZMod 5`
- `ranks_13_to_15`, `upper_floor25`, `rank_25_bounds`, `rank_99_bounds` auf `ZMod 3`, `ZMod 5` und `RatFunc (ZMod 2)`
- `limit_bounds` mit [1626/335, 54/11] auf `ZMod 3` und `ZMod 5`, mit [165/34, 54/11] auf `RatFunc (ZMod 2)`

Dazu kommen Zahlenfolgerungen: R(32) ≤ 158 über `ZMod 2`, R(50) ≤ 246 über `ZMod 3`, R(34) ≥ 165 über `ZMod 2` und `RatFunc (ZMod 2)`. Am Ende stehen `#print axioms` der neun Sätze und der beiden Hilfssätze. `RatFunc (ZMod 2)` ist der einzige der vier Körper, auf dem H und 2 = 0 zusammen gelten (Punkt aus der Durchsicht).

Lokaler Lauf (Lean 4.36.0, Mathlib wie in `lake-manifest.json`): Exit 0, keine Zeile mit `error`, `warning` oder `sorry`, alle elf `#print axioms` mit `[propext, Classical.choice, Quot.sound]`. Ergebnis in Actions (Lauf 49110483288, Job 151068848995, Schritt „Probe of the nine stage 16 theorems …“): `PROBE16-EXIT 0`, keine Zeile mit `error`, `warning` oder `sorry`, alle neun Zeilen `PROBE16-AXIOMS` mit `[Classical.choice, Quot.sound, propext]`, `PROBE16-RESULT OK`.

## 10. Organisatorische Punkte aus der Durchsicht (Schritt 7)

- **Import-Kopf der Challenge gegen den Kopfvergleich:** umgesetzt mit eigenem Schritt (Abschnitt 6). Die bisherige Schleife bleibt unverändert.
- **Import für `Tendsto`:** umgesetzt, `public import Mathlib.Analysis.Subadditive`. Dass Aussagen- und Lösungsdatei trotz der größeren Umgebung der Lösung dieselben Terme ergeben, zeigte lokal `lake comparator` mit NanoDa: „Your solution is okay!“ nach 9 min 34 s, alle neun Namen unter den Exportzielen. Maßgeblich ist der Lauf in Actions (Abschnitt 7).
- **GF(4) oder `RatFunc (ZMod 2)` in der Probe:** umgesetzt mit `RatFunc (ZMod 2)` (Abschnitt 9).
- **Fehlende `four.json` für hk4:** nicht umgesetzt. Die Datei gehört nicht unter `lean/` oder `.github/`, und nur dort darf dieser Auftrag Dateien ändern. Dem Rezept nach gehört sie zu den Verfahrensdaten unter `verfahren/`. Gebraucht wird sie für das zweite Prüfprogramm nach 5.2. Ich habe sie nur lokal mit dem Rezept aus `paket-pappus/bericht-pappus-summe.md` erzeugt: `PYTHONPATH=lean/prosa python3 -B -c 'import s12_03_erzeuger as g; g.MM = 4; g.main("four.json")'`. Der SHA-256 ist `b35d055163061a3c3aab483b462dd810a9eb9cfaaa9988de2c00b4ac2c335208` und stimmt mit dem Sollwert im Bericht überein. Einchecken kann ein Auftrag, der `verfahren/` nennt.
- **Anpassung von `lean_report.py`:** umgesetzt (`CHALLENGE_FILES`, Zwischenaussagen im Hauptbericht, `gen-check … s16`, `axiom-report-s16`, `sorry-strict`, `palomar-rules`, Import-Sperre).
- **Erzeugerdatei für die Abhängigkeitsliste:** umgesetzt, `.github/scripts/s16_dependencies.lean.txt` mit Schritt und Artefakt im Zweitlauf. Die Liste `lean/prosa/s16_abhaengigkeiten.md` entsteht erst im Schlusslauf. Lokal lief das Programm durch (41 s, `DEPS-ALL-END`). Danach erreicht `rank_99_bounds` 73 von 162 Projektmodulen, darunter die fünf `Kernsatz`-Module. Keine F108-Datei ist geladen.

Weitere Punkte der Durchsicht, nicht umgesetzt, weil sie über diese Dateien hinausgehen oder offen bleiben sollten:

- Die Gegenprobe im Comparator prüft weiter nur einen Exit-Code ungleich null, nicht den Grund der Ablehnung.
- `.github/scripts/HINWEIS-lean-txt.txt` nennt die beiden neuen `.lean.txt`-Dateien nicht. Ihr Inhalt gilt für sie sinngemäß, und ihre Kopfkommentare beschreiben den Aufruf über eine Kopie.
- Zum Datenbezug nach 5.2 (Hash, Ausschnitt, Produktreihenfolge, Skalierung je Liste) und zu Eintragstext und Redaktion habe ich nichts geändert. Das gehört zum zweiten Prüfprogramm und zu den Red-Team-Runden.

## 11. Verbrauch

Eine Claude-Code-Sitzung (diese). Keine Subagenten, keine Fremdmodell-Anfragen. Lokale Rechenblöcke: Bau der Abhängigkeiten (unter 30 Minuten), Comparator-Lauf A (9 min 34 s), Probe und Abhängigkeitsprogramm (je unter einer Minute).
