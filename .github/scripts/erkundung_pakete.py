#!/usr/bin/env python3
"""Helper for .github/workflows/erkundung-pakete.yml.

Builds the Lean packages under erkundung/steigung-150-31/lean/paket-a9-*/ in a
throw-away copy of the checkout. Nothing is written back to the repository.

Subcommands:
  stage MODULE_LIST REPO_ROOT MODULES_OUT
      Read MODULE_LIST (one source path below erkundung/ per line, in build
      order; blank lines and lines starting with '#' are ignored). Copy each
      file to lean/YangBounds/<basename>. A file that already exists there is
      never overwritten: if it is byte-identical the line is accepted,
      otherwise the run fails. Write the module names (YangBounds.<stem>), one
      per line, to MODULES_OUT.
  sorry-check MODULES BUILD_LOG
      Fail on every "declaration uses 'sorry'" warning that belongs to one of
      the listed modules.
  gen-axioms MODULES OUT_FILE
      Write a Lean file that imports the listed modules and prints, for every
      theorem declared in them, one line
      `AXIOM-LINE|<module>|<theorem>|<comma-separated axioms>`.
  axiom-report MODULES CHECK_LOG
      Parse the output of the generated file, write a table to the job summary
      and fail if a theorem uses an axiom other than propext, Classical.choice
      and Quot.sound, or if a listed module produced no output.
"""
import filecmp
import os
import re
import shutil
import sys
from pathlib import Path

STANDARD = {"propext", "Classical.choice", "Quot.sound"}
SORRY_RE = re.compile(r"declaration uses ['`]sorry['`]")


def summary(text):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


def read_list(list_file):
    entries = []
    for lineno, raw in enumerate(Path(list_file).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        entries.append((lineno, line))
    return entries


def read_modules(modules_file):
    return [m for m in Path(modules_file).read_text(encoding="utf-8").split() if m]


def cmd_stage(list_file, repo_root, modules_out):
    root = Path(repo_root).resolve()
    dest_dir = root / "lean" / "YangBounds"
    try:
        list_name = Path(list_file).resolve().relative_to(root).as_posix()
    except ValueError:
        list_name = list_file
    fail = False
    modules = []
    seen = {}
    for lineno, rel in read_list(list_file):
        src = (root / "erkundung" / rel).resolve()
        where = f"{list_name}:{lineno}"
        if not str(src).startswith(str(root / "erkundung") + os.sep):
            print(f"::error file={list_name},line={lineno}::path leaves erkundung/: {rel}")
            fail = True
            continue
        if src.suffix != ".lean" or not src.is_file():
            print(f"::error file={list_name},line={lineno}::source missing or not a .lean file: erkundung/{rel}")
            fail = True
            continue
        name = src.name
        if name in seen:
            print(f"::error file={list_name},line={lineno}::target YangBounds/{name} already listed at line {seen[name]}")
            fail = True
            continue
        seen[name] = lineno
        dest = dest_dir / name
        if dest.exists():
            if filecmp.cmp(src, dest, shallow=False):
                print(f"STAGE|{where}|erkundung/{rel}|lean/YangBounds/{name}|IDENTICAL, kept")
            else:
                print(f"::error file={list_name},line={lineno}::lean/YangBounds/{name} exists and differs from erkundung/{rel}")
                print(f"STAGE|{where}|erkundung/{rel}|lean/YangBounds/{name}|DIFFERS")
                fail = True
                continue
        else:
            shutil.copyfile(src, dest)
            print(f"STAGE|{where}|erkundung/{rel}|lean/YangBounds/{name}|COPIED")
        modules.append("YangBounds." + src.stem)
    if not modules and not fail:
        print(f"::error file={list_name}::module list is empty")
        fail = True
    Path(modules_out).write_text("\n".join(modules) + "\n", encoding="utf-8")
    print(f"modules: {' '.join(modules)}")
    return 1 if fail else 0


def cmd_sorry_check(modules_file, build_log):
    modules = read_modules(modules_file)
    files = {m.replace(".", "/") + ".lean" for m in modules}
    hits = []
    for line in Path(build_log).read_text(encoding="utf-8", errors="replace").splitlines():
        if not SORRY_RE.search(line):
            continue
        m = re.search(r"(YangBounds/[A-Za-z0-9_/]+\.lean):(\d+):(\d+)", line)
        if m and m.group(1) in files:
            hits.append((m.group(1), m.group(2), line.strip()))
    for path, ln, text in hits:
        print(f"::error file=lean/{path},line={ln}::{text}")
        print(f"SORRY|lean/{path}:{ln}")
    print(f"SORRY-COUNT|{len(hits)}")
    if hits:
        summary(f"- sorry: {len(hits)} warning(s) in the listed modules (see log)\n")
        return 1
    summary("- sorry: no warning in the listed modules\n")
    return 0


LEAN_TEMPLATE = """{imports}
import Lean

open Lean Elab Command in
elab "#erkundung_axiom_scan " ms:ident* : command => do
  let env ← getEnv
  for m in ms do
    let mod := m.getId
    let some idx := env.getModuleIdx? mod | throwError "module {{mod}} not imported"
    let mut names : Array Name := #[]
    for n in env.header.moduleData[idx.toNat]!.constNames do
      if let some (.thmInfo _) := env.find? n then
        names := names.push n
    names := names.qsort Name.lt
    IO.println s!"AXIOM-MODULE|{{mod}}|{{names.size}}"
    for n in names do
      let axs ← liftCoreM (collectAxioms n)
      IO.println s!"AXIOM-LINE|{{mod}}|{{n}}|{{",".intercalate (axs.toList.map toString)}}"

#erkundung_axiom_scan {mods}
"""


def cmd_gen_axioms(modules_file, out_file):
    modules = read_modules(modules_file)
    text = LEAN_TEMPLATE.format(
        imports="\n".join(f"import {m}" for m in modules),
        mods=" ".join(modules),
    )
    Path(out_file).write_text(text, encoding="utf-8")
    print(text)
    return 0


def cmd_axiom_report(modules_file, check_log):
    modules = read_modules(modules_file)
    counts = {}
    rows = []
    for line in Path(check_log).read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("AXIOM-MODULE|"):
            _, mod, cnt = line.split("|", 2)
            counts[mod] = int(cnt)
        elif line.startswith("AXIOM-LINE|"):
            _, mod, name, axs = line.split("|", 3)
            ax = [a for a in axs.split(",") if a]
            rows.append((mod, name, ax))
    fail = False
    for mod in modules:
        if mod not in counts:
            print(f"::error::no axiom output for module {mod}")
            fail = True
    out = ["", "### Axioms of the theorems in the listed modules", "",
           "| module | theorem | axioms | result |", "| --- | --- | --- | --- |"]
    bad = 0
    for mod, name, ax in rows:
        extra = sorted(set(ax) - STANDARD)
        if extra:
            bad += 1
            res = "SORRY" if "sorryAx" in extra else "OTHER"
            print(f"::error::{name} depends on {', '.join(extra)}")
        else:
            res = "STANDARD"
        print(f"AXIOM-RESULT|{mod}|{name}|{','.join(ax) or '-'}|{res}")
        axtxt = ", ".join(f"`{a}`" for a in ax) or "none"
        out.append(f"| `{mod}` | `{name}` | {axtxt} | {res} |")
    out.append("")
    head = (f"- axioms: {len(rows)} theorem(s) in {len(counts)} module(s), "
            f"{bad} with an axiom beyond propext, Classical.choice, Quot.sound\n")
    summary(head + "\n".join(out) + "\n")
    print(f"AXIOM-SUMMARY|theorems={len(rows)}|nonstandard={bad}")
    if not rows:
        print("::error::no theorem found in the listed modules")
        fail = True
    return 1 if (fail or bad) else 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, args = argv[1], argv[2:]
    table = {
        "stage": (cmd_stage, 3),
        "sorry-check": (cmd_sorry_check, 2),
        "gen-axioms": (cmd_gen_axioms, 2),
        "axiom-report": (cmd_axiom_report, 2),
    }
    if cmd not in table or len(args) != table[cmd][1]:
        print(__doc__)
        return 2
    fn, _ = table[cmd]
    return fn(*args)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
