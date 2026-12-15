#!/usr/bin/env python3
"""Validate erkundung/stand.yml.

Checks, in this order:
  * the first line is exactly FIRST_LINE;
  * the file is YAML without duplicate mapping keys;
  * the document matches erkundung/stand.schema.json (JSON Schema 2020-12);
  * checks the schema cannot express:
      - every `marke` (and `unten_marke`, `oben_marke` in `raenge`) is a key of `marken`;
      - in `raenge`: `unten` ≤ `oben` where both are given, `n` ≤ `m`;
      - marke `geprueft` and `behauptet` only with `b` (results and chain links;
        strands carry no `b` in format version 1);
      - `id` is unique within each list (results, strands, chains, the links of
        each chain, assignments, Palomar entries other than null);
      - every `strang` and every `bezug` names an existing strand `id`;
      - every path in `datei` (and in `quellen`) exists in the repository; only the
        part before " (" counts, a path ending in "/" must be a directory;
      - `stand` is ISO 8601 date and time with a time zone.

Errors are printed as a list, each with its location in the file (line and path).
Exit status: 0 if valid, 1 if errors were found, 2 on usage errors.
Only reads files; writes nothing.

Requires: pyyaml, jsonschema.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath

import yaml
from jsonschema import Draft202012Validator

FIRST_LINE = "# Außerhalb der Stufen, ungeprüft, kein Status."

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parent
DEFAULT_FILE = HERE / "stand.yml"
DEFAULT_SCHEMA = HERE / "stand.schema.json"

MARKS_NEEDING_B = ("geprueft", "behauptet")

# ISO 8601 extended format with date, time and an explicit zone (Z or +hh:mm).
STAND_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})$"
)


class Error:
    def __init__(self, path: tuple, message: str, line: int | None = None):
        self.path = path
        self.message = message
        self.line = line


def format_path(path: tuple) -> str:
    out = ""
    for part in path:
        if isinstance(part, int):
            out += f"[{part}]"
        else:
            out += ("." if out else "") + str(part)
    return out or "(document)"


# --- YAML loading -----------------------------------------------------------


class DuplicateKeyError(Exception):
    def __init__(self, key, line):
        super().__init__(f"duplicate key {key!r}")
        self.key = key
        self.line = line


class StrictLoader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate keys in a mapping."""


def _construct_mapping(loader, node, deep=False):
    loader.flatten_mapping(node)
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            hashed = key in seen
        except TypeError:
            hashed = False
        if hashed:
            raise DuplicateKeyError(key, key_node.start_mark.line + 1)
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


StrictLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping
)


def line_of(root_node, path: tuple) -> int | None:
    """1-based line of the node at `path`, or of its deepest existing ancestor."""
    node = root_node
    line = node.start_mark.line + 1 if node is not None else None
    for part in path:
        nxt = None
        if isinstance(node, yaml.MappingNode):
            for key_node, value_node in node.value:
                if isinstance(key_node, yaml.ScalarNode) and key_node.value == str(part):
                    nxt = value_node
                    line = key_node.start_mark.line + 1
                    break
        elif isinstance(node, yaml.SequenceNode) and isinstance(part, int):
            if 0 <= part < len(node.value):
                nxt = node.value[part]
                line = nxt.start_mark.line + 1
        if nxt is None:
            break
        node = nxt
    return line


# --- checks beyond the schema -------------------------------------------------


def check_first_line(text: str, errors: list[Error]) -> None:
    first = text.split("\n", 1)[0]
    if first != FIRST_LINE:
        errors.append(
            Error((), f"first line must be exactly {FIRST_LINE!r}, found {first!r}", 1)
        )


def check_schema(data, schema: dict, errors: list[Error]) -> None:
    validator = Draft202012Validator(
        schema, format_checker=Draft202012Validator.FORMAT_CHECKER
    )
    for err in sorted(validator.iter_errors(data), key=lambda e: list(map(str, e.absolute_path))):
        # Prefer the description of the failing subschema (e.g. the gelesen_von rule)
        # over the generic message for `not`.
        text = err.message
        if err.validator == "not" and isinstance(err.schema, dict) and err.schema.get("description"):
            text = err.schema["description"]
        errors.append(Error(tuple(err.absolute_path), f"schema: {text}"))


def iter_list(data, key):
    value = data.get(key) if isinstance(data, dict) else None
    if isinstance(value, list):
        for i, item in enumerate(value):
            if isinstance(item, dict):
                yield (key, i), item


def iter_links(data):
    for path, chain in iter_list(data, "ketten"):
        links = chain.get("glieder")
        if isinstance(links, list):
            for j, link in enumerate(links):
                if isinstance(link, dict):
                    yield path + ("glieder", j), link


def check_marks(data, errors: list[Error]) -> None:
    marks = data.get("marken")
    known = set(marks) if isinstance(marks, dict) else set()
    with_mark = (
        list(iter_list(data, "ergebnisse"))
        + list(iter_list(data, "straenge"))
        + list(iter_links(data))
    )
    for path, item in with_mark:
        mark = item.get("marke")
        if mark is None:
            continue
        if mark not in known:
            errors.append(Error(path + ("marke",), f"marke {mark!r} is not a key of marken"))
    for path, item in iter_list(data, "raenge"):
        for key in ("unten_marke", "oben_marke"):
            mark = item.get(key)
            if mark is not None and mark not in known:
                errors.append(Error(path + (key,), f"{key} {mark!r} is not a key of marken"))
    needs_b = list(iter_list(data, "ergebnisse")) + list(iter_links(data))
    for path, item in needs_b:
        if item.get("marke") in MARKS_NEEDING_B and "b" not in item:
            errors.append(
                Error(path + ("marke",), f"marke {item['marke']!r} requires a B-number in b")
            )


def check_ranges(data, errors: list[Error]) -> None:
    for path, item in iter_list(data, "raenge"):
        lo, hi = item.get("unten"), item.get("oben")
        if isinstance(lo, int) and isinstance(hi, int) and lo > hi:
            errors.append(Error(path + ("unten",), f"unten {lo} > oben {hi}"))
        n, m = item.get("n"), item.get("m")
        if isinstance(n, int) and isinstance(m, int) and n > m:
            errors.append(Error(path + ("n",), f"n {n} > m {m}; use the form with n <= m"))


def check_unique_ids(data, errors: list[Error]) -> None:
    lists = [
        (("ergebnisse",), [item for _, item in iter_list(data, "ergebnisse")]),
        (("straenge",), [item for _, item in iter_list(data, "straenge")]),
        (("ketten",), [item for _, item in iter_list(data, "ketten")]),
        (("auftraege",), [item for _, item in iter_list(data, "auftraege")]),
        (("raenge",), [item for _, item in iter_list(data, "raenge")]),
    ]
    for path, chain in iter_list(data, "ketten"):
        links = chain.get("glieder")
        if isinstance(links, list):
            lists.append((path + ("glieder",), links))
    palomar = data.get("palomar")
    if isinstance(palomar, dict) and isinstance(palomar.get("eintraege"), list):
        lists.append((("palomar", "eintraege"), palomar["eintraege"]))

    for base, items in lists:
        first_index: dict = {}
        for i, item in enumerate(items):
            if not isinstance(item, dict) or item.get("id") is None:
                continue
            ident = item["id"]
            try:
                hash(ident)
            except TypeError:
                continue
            if ident in first_index:
                errors.append(
                    Error(
                        base + (i, "id"),
                        f"id {ident!r} already used at {format_path(base + (first_index[ident],))}",
                    )
                )
            else:
                first_index[ident] = i


def check_strand_refs(data, errors: list[Error]) -> None:
    strands = {item.get("id") for _, item in iter_list(data, "straenge")}
    for path, item in iter_list(data, "ergebnisse"):
        if "strang" in item and item["strang"] not in strands:
            errors.append(
                Error(path + ("strang",), f"strang {item['strang']!r} is not an id in straenge")
            )
    for path, item in iter_list(data, "straenge"):
        refs = item.get("bezug")
        if isinstance(refs, list):
            for k, ref in enumerate(refs):
                if ref not in strands:
                    errors.append(
                        Error(path + ("bezug", k), f"bezug {ref!r} is not an id in straenge")
                    )


def repo_path(value: str) -> str:
    """The path part of a `datei` value: everything before ' ('."""
    return value.split(" (", 1)[0].strip()


def check_one_path(value, path: tuple, root: Path, errors: list[Error]) -> None:
    if not isinstance(value, str):
        return
    rel = repo_path(value)
    if not rel:
        errors.append(Error(path, f"no path in {value!r}"))
        return
    pure = PurePosixPath(rel)
    if pure.is_absolute() or ".." in pure.parts or "\\" in rel:
        errors.append(Error(path, f"path {rel!r} must be relative to the repository root"))
        return
    target = root / rel
    if rel.endswith("/"):
        if not target.is_dir():
            errors.append(Error(path, f"directory {rel!r} does not exist in the repository"))
    elif not target.exists():
        errors.append(Error(path, f"path {rel!r} does not exist in the repository"))


def check_paths(data, root: Path, errors: list[Error]) -> None:
    for list_key in ("ergebnisse", "auftraege"):
        for path, item in iter_list(data, list_key):
            if "datei" in item:
                check_one_path(item["datei"], path + ("datei",), root, errors)
    for path, link in iter_links(data):
        if "datei" in link:
            check_one_path(link["datei"], path + ("datei",), root, errors)
    sources = data.get("quellen")
    if isinstance(sources, list):
        for k, value in enumerate(sources):
            check_one_path(value, ("quellen", k), root, errors)


def check_stand(data, errors: list[Error]) -> None:
    value = data.get("stand")
    if not isinstance(value, str):
        return  # reported by the schema
    if not STAND_RE.match(value):
        errors.append(
            Error(
                ("stand",),
                f"stand {value!r} is not ISO 8601 date and time with a time zone "
                "(YYYY-MM-DDThh:mm[:ss], then Z or ±hh:mm)",
            )
        )
        return
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        errors.append(Error(("stand",), f"stand {value!r} is not a valid date and time: {exc}"))
        return
    if parsed.tzinfo is None:
        errors.append(Error(("stand",), f"stand {value!r} has no time zone"))


# --- main ----------------------------------------------------------------------


def run(file: Path, schema_file: Path, root: Path) -> list[Error]:
    errors: list[Error] = []
    raw = file.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [Error((), f"file is not UTF-8: {exc}")]

    check_first_line(text, errors)

    try:
        node = yaml.compose(text, Loader=yaml.SafeLoader)
        data = yaml.load(text, Loader=StrictLoader)
    except DuplicateKeyError as exc:
        errors.append(Error((), str(exc), exc.line))
        return errors
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        errors.append(Error((), f"YAML: {exc}", mark.line + 1 if mark else None))
        return errors

    if not isinstance(data, dict):
        errors.append(Error((), "top level must be a mapping"))
        return errors

    schema = json.loads(schema_file.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    check_schema(data, schema, errors)
    check_marks(data, errors)
    check_ranges(data, errors)
    check_unique_ids(data, errors)
    check_strand_refs(data, errors)
    check_paths(data, root, errors)
    check_stand(data, errors)

    for err in errors:
        if err.line is None:
            err.line = line_of(node, err.path)
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate erkundung/stand.yml.")
    parser.add_argument("file", nargs="?", type=Path, default=DEFAULT_FILE,
                        help="YAML file to check (default: erkundung/stand.yml)")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA,
                        help="JSON Schema (default: erkundung/stand.schema.json)")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT,
                        help="repository root for the paths in datei (default: parent of erkundung/)")
    args = parser.parse_args(argv)

    for p in (args.file, args.schema):
        if not p.is_file():
            print(f"error: {p} not found", file=sys.stderr)
            return 2
    if not args.root.is_dir():
        print(f"error: {args.root} is not a directory", file=sys.stderr)
        return 2

    errors = run(args.file, args.schema, args.root)
    shown = args.file
    try:
        shown = args.file.resolve().relative_to(args.root.resolve())
    except ValueError:
        pass

    if not errors:
        print(f"{shown}: OK")
        return 0

    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    print(f"{shown}: {len(errors)} error(s)")
    for err in sorted(errors, key=lambda e: (e.line or 0)):
        where = f"{shown}:{err.line}" if err.line else str(shown)
        print(f"- {where}: {format_path(err.path)}: {err.message}")
        if in_actions:
            loc = f"file={shown},line={err.line}" if err.line else f"file={shown}"
            msg = f"{format_path(err.path)}: {err.message}".replace("%", "%25").replace("\n", "%0A")
            print(f"::error {loc}::{msg}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
