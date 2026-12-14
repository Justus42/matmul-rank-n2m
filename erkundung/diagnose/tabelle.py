# Außerhalb der Stufen, ungeprüft, kein Status.
"""Build the comparison tables of bericht.md from ausgabe/diagnose.json and
ausgabe/normalform.json. Writes ausgabe/tabellen.md.

Usage: python3 tabelle.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verfahren import HINWEIS  # noqa: E402


def load(name):
    with open(os.path.join(HERE, "ausgabe", name), encoding="utf-8") as f:
        return json.load(f)


def sets(Us, n_all, limit=4):
    if len(Us) == n_all:
        return "alle %d" % n_all
    s = "; ".join("{" + ",".join(U) + "}" for U in Us[:limit])
    return s + (" (+%d)" % (len(Us) - limit) if len(Us) > limit else "")


def main():
    D = load("diagnose.json")["verfahren"]
    N = {v["name"]: v for v in load("normalform.json")["verfahren"]}
    L = [HINWEIS, ""]

    L.append("Tabelle 1: linke Pencils")
    L.append("")
    L.append("| Verfahren | K | m | r | Rang 1 | Rang 2 | Rang 2 − m | Richtungen | annihilierte Koordinaten je Richtung (min … max) | Richtung(en) mit den wenigsten |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---|---|")
    for v in D:
        a = v["annihilated_per_direction"]
        mn, mx = min(a.values()), max(a.values())
        L.append("| %s | GF(%d) | %d | %d | %d | %d | %d | %d | %d … %d | %s |"
                 % (v["name"], v["p"], v["m"], v["r"], v["left_rank_count"].get("1", 0),
                    v["left_rank_count"].get("2", 0), v["left_rank_count"].get("2", 0) - v["m"],
                    len(a), mn, mx, ", ".join(k for k, x in a.items() if x == mn)))
    L.append("")

    L.append("Tabelle 2: Restträgerränge λ_U (exakt über K(z))")
    L.append("")
    L.append("| Verfahren | K | m | min λ, Zweiermengen | λ/m | minimierende Zweiermengen | min λ, Dreiermengen | λ/m | minimierende Dreiermengen | \\|R_U\\| dort | Dreier-Minimierer kollinear | Anteil λ_U = m (Zweier / Dreier) |")
    L.append("|---|---|---:|---:|---:|---|---:|---:|---|---|---|---|")
    for v in D:
        s2, s3 = v["summary"]["2"], v["summary"]["3"]
        coll = "ja" if s3["min_lambda_collinear"] == s3["min_lambda"] and \
            (s3["min_lambda_not_collinear"] is None or s3["min_lambda_not_collinear"] > s3["min_lambda"]) \
            else ("nein" if s3["min_lambda_collinear"] is None or s3["min_lambda_collinear"] > s3["min_lambda"]
                  else "teils")
        L.append("| %s | GF(%d) | %d | %d | %s = %.3f | %s | %d | %s = %.3f | %s | %s | %s | %d/%d / %d/%d |"
                 % (v["name"], v["p"], v["m"], s2["min_lambda"], s2["min_lambda_over_m"],
                    s2["min_lambda_over_m_float"], sets(s2["minimising_sets"], s2["n_sets"]),
                    s3["min_lambda"], s3["min_lambda_over_m"], s3["min_lambda_over_m_float"],
                    sets(s3["minimising_sets"], s3["n_sets"]),
                    ", ".join(map(str, s3["R_U_at_minimisers"])), coll,
                    s2["lambda_equals_m"], s2["n_sets"], s3["lambda_equals_m"], s3["n_sets"]))
    L.append("")

    L.append("Tabelle 3: Verteilung von λ_U")
    L.append("")
    L.append("| Verfahren | K | m | Zweiermengen λ:Anzahl | Dreiermengen λ:Anzahl |")
    L.append("|---|---|---:|---|---|")
    for v in D:
        f = lambda k: ", ".join("%s:%d" % kv for kv in v["summary"][k]["lambda_distribution"].items())
        L.append("| %s | GF(%d) | %d | %s | %s |" % (v["name"], v["p"], v["m"], f("2"), f("3")))
    L.append("")

    L.append("Tabelle 4 (Zusatz): Einer- und Vierermengen, kollineare Mengen")
    L.append("")
    L.append("| Verfahren | K | min λ Einer | min λ Vierer | λ/m | min λ Dreier kollinear / nicht kollinear | min λ Vierer kollinear (= ganze Gerade über GF(3)) / nicht kollinear |")
    L.append("|---|---|---:|---:|---:|---|---|")
    for v in D:
        s1, s3, s4 = v["summary"]["1"], v["summary"]["3"], v["summary"]["4"]
        fmt = lambda x: "–" if x is None else str(x)
        L.append("| %s | GF(%d) | %d | %d | %s = %.3f | %s / %s | %s / %s |"
                 % (v["name"], v["p"], s1["min_lambda"], s4["min_lambda"], s4["min_lambda_over_m"],
                    s4["min_lambda_over_m_float"], fmt(s3["min_lambda_collinear"]),
                    fmt(s3["min_lambda_not_collinear"]), fmt(s4["min_lambda_collinear"]),
                    fmt(s4["min_lambda_not_collinear"])))
    L.append("")

    L.append("Tabelle 5 (optional): Normalform und Schlupf in (9)")
    L.append("")
    L.append("| Verfahren | K | m | r | M = r − 4m | l | h | d = m − h | Δ = 2h − l | ρ (Schätzung) | min Schlupf (9), k = 2 | min Schlupf (9), k = 3 | gleich bei allen x0 | Zufallsstellen gleich |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
    for v in D:
        n = N.get(v["name"])
        if n is None:
            continue
        e0 = n["exact"][0]
        key = lambda e: (e["l"], e["h"], e["d"], e["Delta"], e["slack"]["2"]["min"], e["slack"]["3"]["min"])
        same = all(key(e) == key(e0) for e in n["exact"])
        rsame = all((q["l"], q["h"], q["d"]) == (e0["l"], e0["h"], e0["d"]) for q in n["random"])
        rhos = sorted(set(q["rho_est"] for q in n["random"]))
        L.append("| %s | GF(%d) | %d | %d | %d | %d | %d | %d | %d | %s | %d | %d | %s | %s |"
                 % (n["name"], n["p"], n["m"], n["r"], n["M"], e0["l"], e0["h"], e0["d"], e0["Delta"],
                    "/".join(map(str, rhos)), e0["slack"]["2"]["min"], e0["slack"]["3"]["min"],
                    "ja" if same else "nein", "ja" if rsame else "nein"))
    L.append("")
    with open(os.path.join(HERE, "ausgabe", "tabellen.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
