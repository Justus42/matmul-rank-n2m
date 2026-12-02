"""Aufzaehlung der Defekt-Tupel fuer m = 9..20 und r = ceil((24m+2)/5)..HK-1."""

import argparse
from csv import DictWriter
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
M_RANGE = range(9, 21)

CONDITIONS_TEXT = (
    "DIM1: x = v + g + 2d + 2e + h* mit x = 5r - 24m und v, g, d, e, h* >= 0",
    "DIM3: 5n = 3m - 3x + 5(g + d + e) mit s = n - v und n, s >= 0",
    "Kernungleichung: 5s <= 12g + 24d + h*",
    "v = 0 => n = 0",
    "K39: s > 0 => v >= 2 und s >= 2 => v >= 3",
    "K42 (falls 2 <= n < 6): s <= 2v - 3",
    "E2 (falls g = d = 0): 6n <= r - 3m",
)


def r_min_for(m):
    r_min = (24 * m + 6) // 5
    if not (5 * r_min >= 24 * m + 2 and 5 * (r_min - 1) < 24 * m + 2):
        raise ValueError(f"Ungueltiges r_min fuer m={m}")
    return r_min


def hk_for(m):
    return 5 * m


def enumerate_pair(m, r):
    """Zaehlt Defekt-Tupel fuer festes (m, r) stufenweise auf."""
    hk = hk_for(m)
    x = 5 * r - 24 * m
    k = r - 3 * m
    if x < 0 or r >= hk:
        raise ValueError(f"Unzulaessiges Paar (m={m}, r={r})")
    if (3 * m - 3 * x) % 5 != 0:
        raise ValueError(f"DIM3 nicht ganzzahlig fuer (m={m}, r={r})")
    n0 = (3 * m - 3 * x) // 5

    c_base = 0
    c_k39 = 0
    c_k42 = 0
    c_e2 = 0
    survivors = []

    for g in range(x + 1):
        rem_g = x - g
        for d in range(rem_g // 2 + 1):
            rem_d = rem_g - 2 * d
            for e in range(rem_d // 2 + 1):
                rem_e = rem_d - 2 * e
                for h_star in range(rem_e + 1):
                    v = rem_e - h_star
                    n = n0 + g + d + e
                    s = n - v
                    if n < 0 or s < 0:
                        continue
                    # Exakte Kontrollpruefung DIM1 und DIM3
                    assert x == v + g + 2 * d + 2 * e + h_star
                    assert 5 * n == 3 * m - 3 * x + 5 * (g + d + e)
                    # Basisbedingungen: Kernungleichung und v = 0 => n = 0
                    if 5 * s > 12 * g + 24 * d + h_star:
                        continue
                    if v == 0 and n != 0:
                        continue
                    # Grundlegende Raumschranken pruefen (automatisch erfuellt)
                    assert n <= m and g <= k - m and 3 * m + g + d <= r
                    c_base += 1

                    # K39: s > 0 => v >= 2; s >= 2 => v >= 3
                    if s > 0 and v < 2:
                        continue
                    if s >= 2 and v < 3:
                        continue
                    c_k39 += 1

                    # K42 fuer 2 <= n < 6: s <= 2v - 3
                    if 2 <= n < 6 and s > 2 * v - 3:
                        continue
                    c_k42 += 1

                    # E2 fuer g = d = 0: 6n <= r - 3m
                    if g == 0 and d == 0 and 6 * n > k:
                        continue
                    c_e2 += 1

                    survivors.append(dict(
                        m=m,
                        r=r,
                        HK=hk,
                        x=x,
                        k=k,
                        v=v,
                        g=g,
                        d=d,
                        e=e,
                        h_star=h_star,
                        n=n,
                        s=s,
                    ))

    survivors.sort(key=lambda row: (row["v"], row["g"], row["d"], row["e"], row["h_star"]))
    summary = dict(
        m=m,
        r=r,
        HK=hk,
        x=x,
        Basis=c_base,
        Nach_K39=c_k39,
        Nach_K42=c_k42,
        Nach_E2=c_e2,
        Davon_d0=sum(row["d"] == 0 for row in survivors),
        Davon_e0=sum(row["e"] == 0 for row in survivors),
        Min_s=min((row["s"] for row in survivors), default="—"),
        Max_s=max((row["s"] for row in survivors), default="—"),
    )
    return summary, survivors


def enumerate_all(m_range=M_RANGE):
    summaries = []
    all_survivors = []
    for m in m_range:
        r_min = r_min_for(m)
        r_max = hk_for(m) - 1
        for r in range(r_min, r_max + 1):
            summary, survivors = enumerate_pair(m, r)
            summaries.append(summary)
            all_survivors.extend(survivors)
    return summaries, all_survivors


def md_table(headers, rows, empty="—"):
    def line(cells):
        return "| " + " | ".join(str(cell).replace("|", r"\|") for cell in cells) + " |"

    body = rows if rows else [(empty, *(["—"] * (len(headers) - 1)))]
    return "\n".join([line(headers), line(["---"] * len(headers)), *(line(row) for row in body)])


def format_summary_table(summaries):
    headers = ("m", "r", "HK", "x", "Basis", "+K39", "+K42", "+E2",
               "davon d=0", "davon e=0", "min s", "max s")
    rows = [
        (
            row["m"], row["r"], row["HK"], row["x"],
            row["Basis"], row["Nach_K39"], row["Nach_K42"], row["Nach_E2"],
            row["Davon_d0"], row["Davon_e0"], row["Min_s"], row["Max_s"],
        )
        for row in summaries
    ]
    rows.append((
        "Gesamt", "—", "—", "—",
        sum(row["Basis"] for row in summaries),
        sum(row["Nach_K39"] for row in summaries),
        sum(row["Nach_K42"] for row in summaries),
        sum(row["Nach_E2"] for row in summaries),
        sum(row["Davon_d0"] for row in summaries),
        sum(row["Davon_e0"] for row in summaries),
        "—", "—",
    ))
    return md_table(headers, rows)


def format_tuples_table(tuples_list):
    headers = ("m", "r", "x", "k", "v", "g", "d", "e", "h*", "n", "s")
    rows = [
        (
            row["m"], row["r"], row["x"], row["k"],
            row["v"], row["g"], row["d"], row["e"], row["h_star"],
            row["n"], row["s"],
        )
        for row in tuples_list
    ]
    return md_table(headers, rows, "Keine")


def write_tsv(path, survivors):
    fieldnames = ("m", "r", "HK", "x", "k", "v", "g", "d", "e", "h_star", "n", "s")
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = DictWriter(stream, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(survivors)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alle", action="store_true",
                        help="Alle verbleibenden Defekt-Tupel als Markdown-Tabelle ausgeben")
    parser.add_argument("--keine-datei", action="store_true",
                        help="Keine TSV-Datei defekttupel.txt schreiben")
    args = parser.parse_args(argv)

    summaries, all_survivors = enumerate_all()
    if not args.keine_datei:
        write_tsv(HERE / "defekttupel.txt", all_survivors)

    print(format_summary_table(summaries))
    if args.alle:
        print()
        print(format_tuples_table(all_survivors))
    else:
        small_pairs = {(s["m"], s["r"]) for s in summaries if 1 <= s["Nach_E2"] <= 15}
        small_tuples = [row for row in all_survivors if (row["m"], row["r"]) in small_pairs]
        print()
        print("Verbleibende Tupel für Paare (m, r) mit 1 bis 15 Tupeln:")
        print()
        print(format_tuples_table(small_tuples))
    return 0


if __name__ == "__main__":
    sys.exit(main())
