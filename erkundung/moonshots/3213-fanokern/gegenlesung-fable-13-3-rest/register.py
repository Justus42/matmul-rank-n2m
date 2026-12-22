"""Own recount of section 5.2 on the rest register of pi' = 4."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "chatgpt-13-3-pi-vier-rest" / "ref" / "rest-general.jsonl"
FABLE = HERE.parent / "fable-13-3-rest" / "rest-nach-farbquotient.jsonl"


def key(beta, w):
    return tuple(sorted(zip(beta, w)))


def main():
    rows = [json.loads(l) for l in SRC.read_text().splitlines() if l.strip()]
    total = 0
    hit = Counter()
    sigs551 = Counter()
    classes, kept_classes = set(), set()
    kept = []
    for row in rows:
        keep = []
        for sig in row["width_signatures"]:
            beta, w = sig[1], sig[2]
            total += 1
            classes.add((tuple(beta), tuple(w)))
            if sorted(beta) == [5, 5, 11]:
                big = beta.index(11)
                sigs551[(w[big], tuple(sorted(x for i, x in enumerate(w) if i != big)))] += 1
                if w[big] <= 9:
                    hit[row["kappa0"]] += 1
                    continue
            keep.append(sig)
            kept_classes.add((tuple(beta), tuple(w)))
        kept.append(keep)
    print(f"rows {len(rows)}, width signatures {total}, classes (beta, w) {len(classes)}")
    print("signatures with beta = (5,5,11) up to order, by (w of the 11-colour, other w):",
          dict(sorted(sigs551.items())))
    print(f"removed (w of the 11-colour <= 9): {sum(hit.values())}, by kappa0: {dict(sorted(hit.items()))}")
    print(f"remaining signatures {total - sum(hit.values())}, classes {len(kept_classes)},"
          f" rows left empty {sum(1 for k in kept if not k)}")
    up = {key(b, w) for b, w in kept_classes}
    print(f"classes up to colour order: {len(up)}")
    for k in sorted(up):
        print("   ", k)
    # compare with the report's output file
    frows = [json.loads(l) for l in FABLE.read_text().splitlines() if l.strip()]
    same = all(json.dumps(a["width_signatures"]) == json.dumps(b) for a, b in zip(frows, kept))
    print(f"report's file rest-nach-farbquotient.jsonl equals own filter: {same and len(frows) == len(kept)}")
    k0 = {r["kappa0"] for r, k in zip(rows, kept) if any(key(s[1], s[2]) for s in k)}
    z = [key(s[1], s[2]) for r, k in zip(rows, kept) if r["kappa0"] == 0 for s in k]
    print(f"classes up to order in the kappa0 = 0 rows: {len(set(z))}")


if __name__ == "__main__":
    main()
