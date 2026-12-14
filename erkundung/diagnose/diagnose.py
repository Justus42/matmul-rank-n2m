# Außerhalb der Stufen, ungeprüft, kein Status.
"""Support-rank diagnosis (test (9) of erkundung/n2n/chatgpt-spektralprinzip-n3.md,
section 4) on existing decompositions of <3,2,m> over GF(2) and GF(3).

For a decomposition A*B = sum_t <alpha_t, A> <beta_t, B> w_t (alpha_t 3x2,
beta_t 2xm) over K = GF(p), with F = K(z):

  left pencil   a_t(x) = sum_i x_i (alpha_t(i,0) + z alpha_t(i,1)),
                coefficient vectors A_t = alpha_t(.,0), C_t = alpha_t(.,1) in K^3;
  right matrix  B_t(y) = sum_k (beta_t(1,k) - z beta_t(0,k)) y_k,
                B = r x m matrix over K[z].

Step 1: rank of (A_t, C_t) and the set of projective directions u in P^2(K)
        with a_t(u) = 0 in F (i.e. A_t.u = C_t.u = 0).
Step 2: for every set U of 2 or 3 directions: R_U = {t : a_t(u) != 0 for all
        u in U}, lambda_U = rank over F of the rows R_U of B (exact,
        fraction-free elimination over K[z]); control: rank at random
        z in GF(p^k) (two independent points), deviations reported.
Step 3: minimum, minimising sets, distribution.
Additionally (for comparison only): sets of 1 and 4 directions.

Additional controls: sum_t a_t(x) B_t(y) w_t = 0 identically (convention
check), rank of the full B, singletons U = {u} (for context).

Usage: python3 diagnose.py   (writes ausgabe/<name>.txt, ausgabe/diagnose.json)
"""

import itertools
import json
import os
import random
import sys
import time
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gfpoly import POLY, ZechField, rank_bareiss  # noqa: E402
from verfahren import HINWEIS, all_verfahren  # noqa: E402

AUSGABE = os.path.join(HERE, "ausgabe")
EXT_DEGREE = {2: 20, 3: 13}
CONTROL_POINTS = 2
# 2 and 3 are the sizes of the task; 1 and 4 are added for comparison only
SET_SIZES = (1, 2, 3, 4)
SEED = 20261214


def directions(p):
    """Projective points of P^2(GF(p)), first nonzero coordinate 1."""
    out = []
    for v in itertools.product(range(p), repeat=3):
        nz = [c for c in v if c]
        if nz and nz[0] == 1:
            out.append(v)
    return out


def dlabel(u):
    return "".join(str(c) for c in u)


def rank_mod_p(rows, p):
    M = [list(r) for r in rows]
    rank = 0
    ncols = len(M[0]) if M else 0
    for c in range(ncols):
        piv = next((i for i in range(rank, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][c], -1, p)
        for i in range(len(M)):
            if i != rank and M[i][c] % p:
                f = M[i][c] * inv % p
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rank])]
        rank += 1
    return rank


def dot(a, b, p):
    return sum(x * y for x, y in zip(a, b)) % p


def left_classes(V, dirs):
    """Per summand: (rank of (A_t,C_t), frozenset of annihilating direction indices)."""
    p = V["p"]
    out = []
    for (al, be, w) in V["terms"]:
        A = [al[i][0] for i in range(3)]
        C = [al[i][1] for i in range(3)]
        rk = rank_mod_p([A, C], p)
        ann = frozenset(j for j, u in enumerate(dirs)
                        if dot(A, u, p) == 0 and dot(C, u, p) == 0)
        out.append((rk, ann))
    return out


def b_matrix(V, R):
    m = V["m"]
    return [[R.linear(be[1][k], -be[0][k]) for k in range(m)] for (al, be, w) in V["terms"]]


def b_matrix_ext(V, F, zlog):
    m = V["m"]
    rows = []
    for (al, be, w) in V["terms"]:
        rows.append([F.add(F.from_int(be[1][k]), F.mul(zlog, F.from_int(-be[0][k])))
                     for k in range(m)])
    return rows


def convention_check(V, R):
    """sum_t a_t(e_i) B_t(e_k) w_t[i2][l] must vanish in K[z] for all i, k, i2, l."""
    p, m = V["p"], V["m"]
    bad = 0
    for i in range(3):
        for k in range(m):
            acc = [[R.zero] * m for _ in range(3)]
            for (al, be, w) in V["terms"]:
                a = R.linear(al[i][0], al[i][1])
                b = R.linear(be[1][k], -be[0][k])
                ab = R.mul(a, b)
                if R.iszero(ab):
                    continue
                for i2 in range(3):
                    for l in range(m):
                        if w[i2][l]:
                            acc[i2][l] = R.add(acc[i2][l], R.mul(ab, R.const(w[i2][l])))
            bad += sum(1 for row in acc for x in row if not R.iszero(x))
    return bad


def analyse(V, field):
    p, m, r = V["p"], V["m"], V["r"]
    R = POLY[p]
    dirs = directions(p)
    cls = left_classes(V, dirs)
    B = b_matrix(V, R)
    rng = random.Random(SEED + m * 10 + p)
    zs = [field.random_element(rng) for _ in range(CONTROL_POINTS)]
    Bext = [b_matrix_ext(V, field, z) for z in zs]

    res = {"name": V["name"], "p": p, "m": m, "r": r, "quelle": V["quelle"],
           "brent_check": V["check"][1],
           "directions": [dlabel(u) for u in dirs]}
    res["convention_violations"] = convention_check(V, R)
    res["rank_B"] = rank_bareiss(B, R)
    res["rank_B_control"] = [field.rank(Bz) for Bz in Bext]

    # step 1
    rank_count = Counter(rk for rk, _ in cls)
    class_count = Counter((rk, tuple(sorted(dlabel(dirs[j]) for j in ann))) for rk, ann in cls)
    ann_per_dir = [sum(1 for _, ann in cls if j in ann) for j in range(len(dirs))]
    res["left_rank_count"] = {str(k): v for k, v in sorted(rank_count.items())}
    res["left_classes"] = [{"rank": k[0], "annihilating": list(k[1]), "count": v}
                           for k, v in sorted(class_count.items())]
    res["annihilated_per_direction"] = {dlabel(u): ann_per_dir[j] for j, u in enumerate(dirs)}

    # step 2
    sets = {}
    deviations = []
    for k in SET_SIZES:
        rows_k = []
        for U in itertools.combinations(range(len(dirs)), k):
            Us = set(U)
            RU = [t for t in range(r) if not (cls[t][1] & Us)]
            lam = rank_bareiss([B[t] for t in RU], R)
            ctrl = [field.rank([Bz[t] for t in RU]) for Bz in Bext]
            if any(c != lam for c in ctrl):
                deviations.append({"U": [dlabel(dirs[j]) for j in U], "exact": lam, "control": ctrl})
            coll = k >= 3 and rank_mod_p([list(dirs[j]) for j in U], p) <= 2
            rows_k.append({"U": [dlabel(dirs[j]) for j in U], "R_U": len(RU), "lambda": lam,
                           "control": ctrl, "collinear": coll})
        sets[k] = rows_k
    res["sets"] = {str(k): v for k, v in sets.items()}
    res["control_deviations"] = deviations
    summary = {}
    for k in SET_SIZES:
        lams = [s["lambda"] for s in sets[k]]
        mn = min(lams)
        summary[str(k)] = {
            "n_sets": len(lams),
            "min_lambda": mn,
            "min_lambda_over_m": str(Fraction(mn, m)),
            "min_lambda_over_m_float": round(mn / m, 4),
            "minimising_sets": [s["U"] for s in sets[k] if s["lambda"] == mn],
            "R_U_at_minimisers": sorted(set(s["R_U"] for s in sets[k] if s["lambda"] == mn)),
            "min_R_U": min(s["R_U"] for s in sets[k]),
            "lambda_distribution": {str(a): b for a, b in sorted(Counter(lams).items())},
            "R_U_distribution": {str(a): b for a, b in
                                 sorted(Counter(s["R_U"] for s in sets[k]).items())},
            "lambda_equals_m": sum(1 for x in lams if x == m),
        }
        if k >= 3:
            for flag, key in ((True, "collinear"), (False, "not_collinear")):
                sub = [s["lambda"] for s in sets[k] if s["collinear"] == flag]
                summary[str(k)]["min_lambda_" + key] = min(sub) if sub else None
                summary[str(k)]["n_" + key] = len(sub)
    res["summary"] = summary
    return res


def report_text(res):
    L = [HINWEIS, ""]
    m, r, p = res["m"], res["r"], res["p"]
    L.append("Verfahren %s  über GF(%d), m = %d, r = %d, Quelle %s" % (res["name"], p, m, r, res["quelle"]))
    L.append("Brent-Prüfung (pruefe.check_json_data): " + res["brent_check"])
    L.append("Kontrolle Konvention sum_t a_t(x) B_t(y) w_t = 0 in K[z]: verletzte Einträge %d"
             % res["convention_violations"])
    L.append("Rang von B über K(z): exakt %d, Kontrolle an Zufallsstellen %s"
             % (res["rank_B"], res["rank_B_control"]))
    L.append("")
    L.append("Schritt 1: linke Pencils")
    L.append("  Rang (A_t,C_t): " + ", ".join("Rang %s: %d" % kv for kv in res["left_rank_count"].items()))
    L.append("  Klassen (Rang, annihilierende Richtungen): Anzahl")
    for c in res["left_classes"]:
        L.append("    Rang %d  {%s}: %d" % (c["rank"], ", ".join(c["annihilating"]), c["count"]))
    L.append("  annihilierte Koordinaten je Richtung: " +
             ", ".join("%s:%d" % kv for kv in res["annihilated_per_direction"].items()))
    L.append("")
    names = {"1": "Einermengen (Zusatz, nur zum Vergleich)", "2": "Zweiermengen",
             "3": "Dreiermengen", "4": "Vierermengen (Zusatz, nur zum Vergleich)"}
    for k in ("2", "3", "1", "4"):
        s = res["summary"][k]
        L.append("Schritt 2/3: %s, %d Mengen" % (names[k], s["n_sets"]))
        L.append("  min lambda_U = %d, lambda/m = %s = %.4f" % (s["min_lambda"], s["min_lambda_over_m"],
                                                             s["min_lambda_over_m_float"]))
        if len(s["minimising_sets"]) == s["n_sets"]:
            L.append("  minimierende Mengen: alle %d" % s["n_sets"])
        else:
            L.append("  minimierende Mengen (%d): %s" % (len(s["minimising_sets"]),
                     "; ".join("{" + ",".join(U) + "}" for U in s["minimising_sets"])))
        L.append("  |R_U| an den Minimierern: %s; min |R_U| über alle Mengen: %d"
                 % (s["R_U_at_minimisers"], s["min_R_U"]))
        L.append("  Verteilung lambda_U: " + ", ".join("%s:%d" % kv for kv in s["lambda_distribution"].items()))
        L.append("  Verteilung |R_U|:    " + ", ".join("%s:%d" % kv for kv in s["R_U_distribution"].items()))
        if "n_collinear" in s:
            L.append("  kollineare Mengen: %d, min lambda dort %s; nicht kollinear: %d, min lambda dort %s"
                     % (s["n_collinear"], s["min_lambda_collinear"], s["n_not_collinear"],
                        s["min_lambda_not_collinear"]))
        L.append("")
    L.append("Kontrollrang an %d Zufallsstellen z in GF(%d^%d): Abweichungen %d"
             % (CONTROL_POINTS, p, EXT_DEGREE[p], len(res["control_deviations"])))
    for d in res["control_deviations"]:
        L.append("  " + json.dumps(d))
    L.append("")
    L.append("Alle Mengen: U, |R_U|, lambda_U (exakt), Kontrollränge")
    for k in ("1", "2", "3", "4"):
        for s in res["sets"][k]:
            L.append("  {%s}  |R_U|=%3d  lambda=%2d  Kontrolle=%s%s"
                     % (",".join(s["U"]), s["R_U"], s["lambda"], s["control"],
                        "  kollinear" if s["collinear"] else ""))
    return "\n".join(L) + "\n"


def write_json_with_note(path, data):
    """JSON file whose first line carries the note (JSON has no comments)."""
    body = json.dumps(data, ensure_ascii=False, indent=1)
    assert body.startswith("{\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write('{"hinweis": ' + json.dumps(HINWEIS, ensure_ascii=False) + ",\n" + body[2:] + "\n")


def main():
    os.makedirs(AUSGABE, exist_ok=True)
    print(HINWEIS, flush=True)
    t0 = time.time()
    fields = {}
    for p, k in EXT_DEGREE.items():
        fields[p] = ZechField(p, k)
        print("GF(%d^%d) gebaut, Modulus x^%d + %s (niedrigste Koeffizienten zuerst)"
              % (p, k, k, fields[p].modulus_low), flush=True)
    results = []
    for V in all_verfahren():
        t = time.time()
        res = analyse(V, fields[V["p"]])
        res["seconds"] = round(time.time() - t, 2)
        results.append(res)
        fn = os.path.join(AUSGABE, V["name"].replace(" ", "-") + ".txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(report_text(res))
        s2, s3, s4 = res["summary"]["2"], res["summary"]["3"], res["summary"]["4"]
        print("%-14s GF(%d) m=%2d r=%3d  min lambda Zweier %2d (%s)  Dreier %2d (%s)  Vierer %2d (%s)"
              "  Abweichungen %d  %.1fs"
              % (res["name"], res["p"], res["m"], res["r"], s2["min_lambda"], s2["min_lambda_over_m"],
                 s3["min_lambda"], s3["min_lambda_over_m"], s4["min_lambda"], s4["min_lambda_over_m"],
                 len(res["control_deviations"]), res["seconds"]), flush=True)
    meta = {"extension_fields": {str(p): {"k": k, "modulus_low": fields[p].modulus_low}
                                 for p, k in EXT_DEGREE.items()},
            "control_points": CONTROL_POINTS, "seed": SEED,
            "seconds_total": round(time.time() - t0, 1)}
    write_json_with_note(os.path.join(AUSGABE, "diagnose.json"),
                         {"meta": meta,
                          "verfahren": [{k: v for k, v in res.items() if k != "sets"}
                                        for res in results]})
    print("Gesamt %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
