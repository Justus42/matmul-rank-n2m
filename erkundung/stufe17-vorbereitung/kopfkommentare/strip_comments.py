#!/usr/bin/env python3
"""Remove all Lean comments and docstrings from a file and print the rest.

Handles `--` line comments and nested `/- ... -/` block comments (this covers
`/-- ... -/` docstrings and `/-! ... -/` module docs). String literals "..." are
copied unchanged, so a `--` or `/-` inside a string is not taken as a comment.
After removal, trailing whitespace is cut and empty lines are dropped, so the
output contains only code tokens and their line layout.
"""
import sys


def strip(src: str) -> str:
    out = []
    i, n = 0, len(src)
    depth = 0
    in_str = False
    while i < n:
        c = src[i]
        two = src[i:i + 2]
        if depth > 0:
            if two == "/-":
                depth += 1
                i += 2
            elif two == "-/":
                depth -= 1
                i += 2
            else:
                if c == "\n":
                    out.append("\n")
                i += 1
            continue
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(src[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if two == "/-":
            depth = 1
            i += 2
            continue
        if two == "--":
            j = src.find("\n", i)
            i = n if j == -1 else j
            continue
        if c == '"':
            in_str = True
        out.append(c)
        i += 1
    if depth or in_str:
        raise SystemExit("unterminated comment or string")
    lines = [l.rstrip() for l in "".join(out).split("\n")]
    return "\n".join(l for l in lines if l) + "\n"


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        sys.stdout.write(strip(f.read()))
