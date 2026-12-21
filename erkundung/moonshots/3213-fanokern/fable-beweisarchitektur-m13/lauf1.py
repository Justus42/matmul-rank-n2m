"""Block 1: invariants and frame profiles of the binary algorithms at hand."""
import random
from kern import (load_json, load_txt, binary_invariants, pure_part, profile,
                  generic_ranks, brent_ok, OMEGA)
from gf2 import rank

CASES = [
    ("HK m=5", "json", "verfahren/3x2x5-r25-hk71.json"),
    ("HK m=8", "json", "verfahren/3x2x8-r40-hk71.json"),
    ("65er m=13 (HK-Bloecke)", "txt", "erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt"),
    ("69er m=13", "json", "erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json"),
    ("79er m=16", "json", "erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json"),
    ("84er m=17", "json", "erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json"),
    ("89er m=18", "json", "erkundung/steigung-fuenf/pappus/3x2x18-r89-gf2.json"),
]

for label, kind, name in CASES:
    try:
        m, terms = (load_json if kind == "json" else load_txt)(name)
    except Exception as exc:                      # noqa
        print(label, "LOAD FAILED", repr(exc)[:200])
        continue
    ok = brent_ok(m, terms)
    res, zs, full, om, ys = binary_invariants(m, terms)
    pp = pure_part(m, full)
    prof = profile(m, terms)
    rng = random.Random(7)
    sw = generic_ranks(m, terms, rng, point=(1, OMEGA), outer=True)
    print(f"{label}: Brent={ok} m={m} r={res['r']} rk_prod={res['rk_prod']} dimV={res['dimV']}"
          f" D={res['D']} dimV0={res['dimV0']} theta={res['theta']} pure={pp}"
          f" |Omega|={res['Omega']} u={res['u']} l0={res['l0']}")
    print(f"    Profil (v,g,d,e,h*,n,s)=({prof['v']},{prof['g']},{prof['d']},{prof['e']},"
          f"{prof['h*']},{prof['n']},{prof['s']})  dimS={prof['dimS']} dimC={prof['dimC']}"
          f"  bei omega: dimS={sw[0]} dimC={sw[1]}")
