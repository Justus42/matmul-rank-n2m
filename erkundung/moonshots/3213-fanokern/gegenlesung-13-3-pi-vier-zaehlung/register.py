"""Register assignment: every width signature of the registers must belong to exactly one
of Fable's 14 classes (multiset of (beta, w)); counts per class for each register."""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schluessel as S  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [
    "fable-13-3-rest/rest-nach-farbquotient.jsonl",
    "chatgpt-13-3-klasse-siebensiebensieben/ref/rest.jsonl",
    "chatgpt-13-3-klassen-elf-bis-dreizehn/ref/rest.jsonl",
    "chatgpt-13-3-klasse-dreizehn-schnitt/ref/rest-new.jsonl",
]


def main():
    cls_of = {tuple(sorted((b, w) for b, w, _ in spec)): c for c, spec in S.TABLE.items()}
    for f in FILES:
        path = os.path.join(HERE, "..", f)
        cnt = collections.Counter()
        rows = 0
        for line in open(path):
            rows += 1
            for sig in json.loads(line)["width_signatures"]:
                cnt[cls_of.get(tuple(sorted(zip(sig[1], sig[2]))), "outside")] += 1
        print(f, "rows", rows, "signatures", sum(cnt.values()),
              "per class", [(k, cnt[k]) for k in sorted(cnt, key=str)])


if __name__ == "__main__":
    main()
