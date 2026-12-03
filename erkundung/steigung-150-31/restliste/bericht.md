Außerhalb der Stufen, ungeprüft, kein Status.

# Aufzählung und Abgleich der Restliste

Grundlage ist `main` bei `9b2f8c38182b15cf64fa872834b960985acf4b0e`. Die [Ausgabe](aufzaehlung.txt) enthält zehn Tupel für die Länge `r = ⌈(24m+2)/5⌉` bei `m = 7,…,16`. Eine zweite Aufzählung mit direkten Tests aller Bedingungen ergab dieselben zehn Listen.

## Voraussetzungen und Aufzählung

Aus [YangPlusOne.lean, Zeilen 19–26](../lean/paket-9/YangPlusOne.lean#L19-L26) sind die Voraussetzungen von `no_short_profile` wörtlich übernommen. Die Voraussetzung `(hm : 17 ≤ m)` entfällt. Alle Größen sind ganze Zahlen ≥ 0. `hStar` entspricht `h*` in der Ausgabe.

```lean
                  (hx : x = 5 * r - 24 * m) (hxRange : 2 ≤ x ∧ x ≤ 6)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM3 : 5 * n = 3 * m - 3 * x + 5 * (g + d + e))
    (hKernel : 5 * s ≤ 12 * g + 24 * d + hStar)
    (hK39a : 0 < s → 2 ≤ v) (hK39b : 2 ≤ s → 3 ≤ v)
    (hK52 : d = 0 → 6 * n ≤ r - 3 * m - g)
```

Wegen DIM1 liegen `v` und `g` zwischen `0` und `x` sowie `d` und `e` zwischen `0` und `⌊x/2⌋`. Für jede Wahl bestimmen DIM1, DIM3 und `v = n - s` eindeutig `h*`, `n` und `s`. Das [Skript](aufzaehlung.py) prüft dabei insbesondere die Teilbarkeit durch fünf in DIM3 und alle übrigen Bedingungen.

## Ausschlussstellen

Die Fundstellen beziehen sich auf das ganze Tupel. Für `m = 10`, Fall 2, verzeichnet §4 von chatgpt-12 einen Ausschluss des Unterfalls `t_λ = 0` und führt `t_λ = 1` offen. [chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md)

| m | Tupel `(v, g, d, e, h*, n, s)` | Fundstelle | Art |
|---:|---|---|---|
| 10 | `(3, 0, 0, 0, 2, 3, 0)` | nicht gefunden | — |
| 10 | `(3, 0, 1, 0, 0, 4, 1)` | nicht gefunden | — |
| 11 | `(3, 0, 0, 0, 3, 3, 0)` | nicht gefunden | — |
| 11 | `(3, 0, 1, 0, 1, 4, 1)` | nicht gefunden | — |
| 11 | `(3, 1, 1, 0, 0, 5, 2)` | nicht gefunden | — |
| 11 | `(4, 0, 1, 0, 0, 4, 0)` | nicht gefunden | — |
| 15 | `(3, 0, 1, 0, 0, 7, 4)` | §4, Tabellenzeile für `m = 15` ([chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md)) | Prosa |
| 16 | `(3, 0, 1, 0, 1, 7, 4)` | §4, erste Tabellenzeile für `m = 16` ([chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md)) | Prosa |
| 16 | `(3, 1, 1, 0, 0, 8, 5)` | §4, zweite Tabellenzeile für `m = 16` ([chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md)) | Prosa |
| 16 | `(4, 0, 1, 0, 0, 7, 3)` | §3, Absatz „Folge“ ([chatgpt-14-m16-abschluss-m10-kopplung.md](../quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md)), und „Ergebnis der Lesung“ ([pruefung-m16-abschluss.md](../quadratisch/pruefung-m16-abschluss.md)) | Prosa |

Die Längen für `m = 7, 8, 9, 12, 13, 14` haben leere Ausgabelisten. Die Fundstellen für die ganze Länge sind:

| m | r | Fundstelle | Art |
|---:|---:|---|---|
| 7 | 34 | `rank_three_two_seven_eq_35` ([lean/MatMulRank/Solution327.lean](../../../lean/MatMulRank/Solution327.lean#L33)) | Lean-Datei |
| 8 | 39 | `rank_three_two_eight_eq_40` ([lean/MatMulRank/Solution328.lean](../../../lean/MatMulRank/Solution328.lean#L32)) | Lean-Datei |
| 9 | 44 | `rank_three_two_nine_eq_45` mit `2 ≠ 0` ([lean/paket-8/Solution329.lean](../lean/paket-8/Solution329.lean#L16)) | Lean-Datei |
| 12 | 58 | „Results“, Familienzeile `5k+2` und Aufzählungspunkt mit `k = 2` ([README.md](../../../README.md#results)) | Prosa |
| 13 | 63 | „Results“, Familienzeile `5k+3` und Aufzählungspunkt mit `k = 2` ([README.md](../../../README.md#results)) | Prosa |
| 14 | 68 | `rank_3_2_14_any` ([lean/paket-7/SmallRanksAnyChar.lean](../lean/paket-7/SmallRanksAnyChar.lean#L59)) | Lean-Datei |
| 20 | 97 | Außerhalb des Aufzählungsbereichs. `rank_three_two_twenty_ge_98` mit `2 ≠ 0` ([lean/paket-8/Solution3220.lean](../lean/paket-8/Solution3220.lean#L15)) | Lean-Datei |

Für `m = 7, 8` stehen die Ranggleichheiten im Lean-Hauptverzeichnis. Die explorativen Lean-Pakete enthalten Verweise auf `K327` und `R328`. [Suchbereich der Lean-Pakete](../lean/)

## Vergleich mit den Restlisten

- **Gegenüber der Tabelle in §4** kommen genau zwei Tupel hinzu: `m = 10`, `(3, 0, 0, 0, 2, 3, 0)`, und `m = 11`, `(3, 0, 0, 0, 3, 3, 0)`. Alle acht Tabellenzeilen erscheinen in der neuen Ausgabe. §5 erwähnt die beiden zusätzlichen Fälle über `d = 0`, `s = 0` und die K52-Vergleiche. Dort wird für beide ein zusätzlicher struktureller Ausschluss als erforderlich bezeichnet. [chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md)
- **Bei `m = 10`** führt die Abschlussnotiz Fall 1 und Fall 2 weiter. Die Tupelschreibweise für beide Fälle steht im Abschnitt „Stand der Länge“ der vorigen Lesung. Damit ist das zusätzliche Tupel für `m = 10` als Fall 1 zugeordnet. [pruefung-m16-abschluss.md](../quadratisch/pruefung-m16-abschluss.md), [pruefung-m16-m10-restfaelle.md](../quadratisch/pruefung-m16-m10-restfaelle.md)
- **Bei `m = 11`** verweist die Abschlussnotiz auf „die vier Tupel aus chatgpt-12 §4“. §4 führt drei Tupel für `m = 11` ausdrücklich als offen. Das vierte, `(3, 0, 0, 0, 3, 3, 0)`, lässt sich über §5 zuordnen. Dort ist es der `m = 11`-Fall mit `d = s = 0` und `18 ≤ 21`. Bei wörtlicher Lesung der in der Abschlussnotiz genannten Fundstelle ist dies das einzige Tupel ohne Ausschlussstelle und ohne offenen Eintrag. Mit dem Verweis auf §5 sind alle sechs Tupel ohne Ausschlussstelle als offen zuordenbar. [pruefung-m16-abschluss.md](../quadratisch/pruefung-m16-abschluss.md), [chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md)
- **Bei `m = 16`** wechselt `(4, 0, 1, 0, 0, 7, 3)` vom offenen Eintrag in §4 zum Ausschluss in der Abschlussnotiz. Die anderen beiden Tupel sind schon in §4 als ausgeschlossen verzeichnet. Die Abschlussnotiz führt für `m = 16` kein offenes Tupel. [chatgpt-12-d1-vier-luecken.md](../quadratisch/chatgpt-12-d1-vier-luecken.md), [pruefung-m16-abschluss.md](../quadratisch/pruefung-m16-abschluss.md)

## Laufdaten

Python 3.12.14. Der Wiederholungslauf ergab eine bytegleiche Ausgabe und dauerte 0,012 Sekunden. Beide Läufe hatten das Zeitlimit von 1 800 Sekunden.

| Datei | SHA-256 |
|---|---|
| `aufzaehlung.py` | `44879c5a1d883570e4effc7c56c7790229b87bc2229e218869f1728a7f592806` |
| `aufzaehlung.txt` | `8b01f9c1615fb9289d98db2ca936eaab8c6b15a2866306ed97d0cc5ac39cdd25` |

## Befehlsprotokoll

Die Befehle für Aufzählung, Suche und Abgleich liefen aus der Repo-Wurzel. Exitcode 1 bei `rg` steht für eine Suche ohne Treffer.

<details>
<summary>Befehle und Exitcodes</summary>

Die ersten fünf Befehle liefen aus `/workspace`. Der Checkout war nach dem erneuten Zugriff über den Cloud-Proxy verfügbar.

Exitcode `0`

```bash
ls -a
```

Exitcode `128`

```bash
git status --short --branch && git remote -v && rg --files --hidden -g AGENTS.md -g '!.git' -g '!.aws' -g '!.codex' -g '!.agents' && true
```

Exitcode `128`

```bash
git ls-remote https://github.com/Justus42/matmul-rank-n2m.git refs/heads/main
```

Exitcode `128`

```bash
ls -la /workspace/.git /workspace/shared /workspace/scratch && env -u HTTPS_PROXY -u HTTP_PROXY -u ALL_PROXY git ls-remote https://github.com/Justus42/matmul-rank-n2m.git refs/heads/main
```

Exitcode `0`

```bash
git clone --branch main --single-branch https://github.com/Justus42/matmul-rank-n2m.git /workspace/matmul-rank-n2m
```

Exitcode `0`

```bash
git status --short --branch && git rev-parse HEAD && git branch -r
```

Exitcode `1`

```bash
rg --files --hidden -g AGENTS.md -g '!.git' /workspace/matmul-rank-n2m /workspace/.agents && true
```

Exitcode `0`

```bash
rg --files erkundung/steigung-150-31 | rg 'chatgpt-12-d1-vier-luecken|pruefung-m16-abschluss|restliste|quadratisch/|/lean/.+\.lean$'
```

Exitcode `0`

```bash
nl -ba erkundung/steigung-150-31/lean/paket-9/YangPlusOne.lean | sed -n '17,27p'
```

Exitcode `0`

```bash
rg -n '^#{1,6} |Restliste' erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md && rg -n '^#{1,6} |offen|[Tt]upel' erkundung/steigung-150-31/quadratisch/pruefung-m16-abschluss.md
```

Exitcode `0`

```bash
rg -n '^#{1,6} |\b(12|13)\b' README.md
```

Exitcode `0`

```bash
rg -n -i '^(theorem|lemma|private theorem|public theorem)|m *[=:] *(7|8|9|14|20)\b' erkundung/steigung-150-31/lean -g '*.lean' | rg -i 'rank|quadratic|\b(7|8|9|14|20)\b' | head -150
```

Exitcode `0`

```bash
git switch -c codex/restliste-abgleich && mkdir -p erkundung/steigung-150-31/restliste
```

Exitcode `0`

```bash
sed -n '101,124p' erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md && sed -n '3,45p' erkundung/steigung-150-31/quadratisch/pruefung-m16-abschluss.md
```

Exitcode `0`

```bash
sed -n '7,22p;84,105p' README.md && sed -n '13,24p' erkundung/steigung-150-31/lean/paket-8/Solution329.lean && sed -n '57,64p' erkundung/steigung-150-31/lean/paket-7/SmallRanksAnyChar.lean && sed -n '12,21p' erkundung/steigung-150-31/lean/paket-8/Solution3220.lean
```

Exitcode `0`

```bash
timeout 1800s python3 -I -B erkundung/steigung-150-31/restliste/aufzaehlung.py > erkundung/steigung-150-31/restliste/aufzaehlung.txt
```

Exitcode `0`

```bash
python3 -I -B --version
```

Exitcode `1`

```bash
rg -n -i 'rank_3_2_(7|8)\b|three_two_(seven|eight)|⟨3, *2, *(7|8)⟩' erkundung/steigung-150-31/lean
```

Exitcode `0`

```bash
cat erkundung/steigung-150-31/restliste/aufzaehlung.txt && sha256sum erkundung/steigung-150-31/restliste/aufzaehlung.{py,txt}
```

Exitcode `0`

```bash
rg -n 'theorem rank_three_two_(seven|eight)_eq_|theorem lower_bound_32[78]' lean -g '*.lean'
```

Exitcode `0`

```bash
rg -n '^#{1,6} |[Tt]upel|Fall [12]' erkundung/steigung-150-31/quadratisch/{pruefung-m16-m10-restfaelle,pruefung-k45-m10,chatgpt-13-m16-m10-restfaelle,chatgpt-14-m16-abschluss-m10-kopplung}.md
```

Exitcode `0`

```bash
python3 -I -B -c 'import ast, sys; from pathlib import Path; rows = Path(sys.argv[1]).read_text().splitlines(); tuples = sorted({t for line in rows if line.startswith("[") for t in ast.literal_eval(line)}); print("\n".join(form for t in tuples for form in (str(t), str(t).replace(" ", ""))))' erkundung/steigung-150-31/restliste/aufzaehlung.txt | rg -n -F -f - erkundung/steigung-150-31/quadratisch erkundung/steigung-150-31/lean README.md
```

Exitcode `0`

```bash
rg -n '^(#|.*\(3, *0, *0, *0, *3, *3, *0\))' erkundung/steigung-150-31/quadratisch/chatgpt-13-m16-m10-restfaelle.md | tail -20
```

Exitcode `0`

```bash
sed -n '5,10p;657,660p;737,767p' erkundung/steigung-150-31/quadratisch/chatgpt-13-m16-m10-restfaelle.md
```

Exitcode `0`

```bash
rg -n 'm\s*=\s*11|d=0-Tupel|\(\s*3\s*,\s*0\s*,\s*0\s*,\s*0\s*,\s*3\s*,\s*3\s*,\s*0\s*\)' erkundung/steigung-150-31/quadratisch erkundung/steigung-150-31/lean README.md
```

Exitcode `0`

```bash
sed -n '23,30p;80,91p' erkundung/steigung-150-31/lean/paket-5/SmallRanks.lean && sed -n '29,40p' lean/MatMulRank/Solution327.lean && sed -n '28,40p' lean/MatMulRank/Solution328.lean
```

Exitcode `0`

```bash
set -o pipefail
python3 -I -B - <<'PY'
from ast import literal_eval
from itertools import product
from pathlib import Path

lines = Path("erkundung/steigung-150-31/restliste/aufzaehlung.txt").read_text().splitlines()
assert len(lines) == 21
for m, header, row in zip(range(7, 17), lines[1::2], lines[2::2], strict=True):
    r = next(r for r in range(5 * m + 1) if 5 * r >= 24 * m + 2)
    x = 5 * r - 24 * m
    k = r - 3 * m
    assert header == f"m={m}, r={r}, k={k}, x={x}"
    assert 2 <= x <= 6
    expected = []
    for v, g, d, e, h in product(range(7), repeat=5):
        if v + g + 2*d + 2*e + h != x:
            continue
        # DIM1 gives g+d+e <= x. DIM3 then gives 5*n <= 3*m+2*x <= 60.
        for n, s in product(range(13), repeat=2):
            if (v == n - s and 5*n == 3*m - 3*x + 5*(g+d+e)
                and 5*s <= 12*g + 24*d + h
                and (s == 0 or v >= 2) and (s < 2 or v >= 3)
                and (d > 0 or 6*n <= k-g)):
                expected.append((v, g, d, e, h, n, s))
    found = literal_eval(row)
    assert sorted(found) == sorted(expected), m
print("Alle zehn Ausgabelisten stimmen mit der direkten Aufzählung überein.")
PY
```

Exitcode `0`

```bash
set -o pipefail
python3 -I -B -c 'import ast, sys; from pathlib import Path; rows = Path(sys.argv[1]).read_text().splitlines(); tuples = sorted({t for line in rows if line.startswith("[") for t in ast.literal_eval(line)}); print("\n".join(r"\(\s*" + r"\s*,\s*".join(map(str, t)) + r"\s*\)" for t in tuples))' erkundung/steigung-150-31/restliste/aufzaehlung.txt | rg -n -f - erkundung/steigung-150-31/quadratisch erkundung/steigung-150-31/lean README.md
```

Exitcode `0`

```bash
set -o pipefail
{ time timeout 1800s python3 -I -B erkundung/steigung-150-31/restliste/aufzaehlung.py; } | cmp - erkundung/steigung-150-31/restliste/aufzaehlung.txt
```

Exitcode `0`

```bash
rg -n 'K327|R328|35.*tensorRank|40.*tensorRank' erkundung/steigung-150-31/lean -g '*.lean'
```

Exitcode `0`

```bash
git ls-remote origin refs/heads/main refs/heads/codex/restliste-abgleich
```

Exitcode `0`

```bash
git status --short --untracked-files=all && git diff --check
```

</details>
