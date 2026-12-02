"""Run the original block search at (m, q) = (5, 3) or (6, 2)."""

import argparse
import runpy
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int, choices=(5, 6))
    parser.add_argument("q", type=int, choices=(2, 3))
    parser.add_argument("--sekunden", type=int, default=1790)
    args = parser.parse_args()
    if (args.m, args.q) not in ((5, 3), (6, 2)):
        parser.error("supported pairs are (5, 3) and (6, 2)")
    if not 1 <= args.sekunden <= 1790:
        parser.error("--sekunden must be between 1 and 1790")
    original = runpy.run_path(str(Path(__file__).resolve().parents[1] / "blocksuche.py"))
    original["search"](args.m, args.q, args.sekunden)
