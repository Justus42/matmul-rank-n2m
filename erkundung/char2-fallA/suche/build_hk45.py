"""Build a scheme of length 45 for <3,2,9> as <3,2,6> (30, HK71 file) + <3,2,3> (15, restriction
of the same file to columns 0..2), and a perturbed copy. Writes hk45.json, hk45_perturbed.json."""
import json, os
root = os.path.join(os.path.dirname(__file__), "..", "..", "..", "verfahren")
src = json.load(open(os.path.join(root, "3x2x6-r30-hk71.json")))
prods = []
for p in src["products"]:
    prods.append({"u": p["u"], "v": [r + ["0"] * 3 for r in p["v"]], "w": [r + ["0"] * 3 for r in p["w"]]})
for p in src["products"]:
    v3 = [r[:3] for r in p["v"]]
    if all(int(x) == 0 for r in v3 for x in r):
        continue
    prods.append({"u": p["u"], "v": [["0"] * 6 + r for r in v3], "w": [["0"] * 6 + r[:3] for r in p["w"]]})
sc = {"n": 3, "k": 2, "m": 9, "rank": len(prods), "products": prods,
      "origin": "verfahren/3x2x6-r30-hk71.json: all 30 products on columns 0-5, plus its restriction to columns 0-2 shifted to 6-8"}
print("products:", len(prods))
here = os.path.dirname(os.path.abspath(__file__))
json.dump(sc, open(os.path.join(here, "hk45.json"), "w"))
pert = json.loads(json.dumps(sc))
x = pert["products"][17]["v"][1][4]
pert["products"][17]["v"][1][4] = "0" if int(x) % 2 else "1"
json.dump(pert, open(os.path.join(here, "hk45_perturbed.json"), "w"))
